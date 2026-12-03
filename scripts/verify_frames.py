#!/usr/bin/env python3
"""Check numbered PNG/JPEG render sequences for corruption, gaps and size drift."""
from __future__ import annotations

import argparse
import json
import re
import struct
import sys
import zlib
from pathlib import Path

SEQUENCE_RE = re.compile(r"^(.*?)(\d+)$")
SUPPORTED = {".png", ".jpg", ".jpeg"}


def inspect_png(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        if handle.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("invalid PNG signature")
        width = height = None
        saw_idat = saw_iend = False
        while True:
            raw_len = handle.read(4)
            if len(raw_len) != 4:
                raise ValueError("truncated PNG before IEND")
            length = struct.unpack(">I", raw_len)[0]
            chunk_type = handle.read(4)
            if len(chunk_type) != 4:
                raise ValueError("truncated PNG chunk type")
            remaining = length
            crc = zlib.crc32(chunk_type)
            if chunk_type == b"IHDR":
                if length != 13 or width is not None:
                    raise ValueError("invalid or duplicate IHDR")
                data = handle.read(length)
                if len(data) != length:
                    raise ValueError("truncated IHDR")
                crc = zlib.crc32(data, crc)
                width, height = struct.unpack(">II", data[:8])
                if not width or not height:
                    raise ValueError("zero-sized PNG")
            else:
                while remaining:
                    chunk = handle.read(min(1024 * 1024, remaining))
                    if not chunk:
                        raise ValueError("truncated PNG chunk data")
                    crc = zlib.crc32(chunk, crc)
                    remaining -= len(chunk)
                if chunk_type == b"IDAT":
                    saw_idat = True
                if chunk_type == b"IEND":
                    if length != 0:
                        raise ValueError("invalid IEND length")
                    saw_iend = True
            stored_crc = handle.read(4)
            if len(stored_crc) != 4:
                raise ValueError("truncated PNG CRC")
            if struct.unpack(">I", stored_crc)[0] != (crc & 0xFFFFFFFF):
                raise ValueError(f"CRC mismatch in {chunk_type.decode('ascii', 'replace')}")
            if saw_iend:
                if handle.read(1):
                    raise ValueError("unexpected data after IEND")
                break
        if width is None or height is None or not saw_idat:
            raise ValueError("missing required PNG chunks")
        return width, height


def inspect_jpeg(path: Path) -> tuple[int, int]:
    dimensions = None
    with path.open("rb") as handle:
        if handle.read(2) != b"\xff\xd8":
            raise ValueError("invalid JPEG SOI")
        while True:
            byte = handle.read(1)
            if not byte:
                raise ValueError("JPEG ended before EOI")
            if byte != b"\xff":
                continue
            marker_byte = handle.read(1)
            while marker_byte == b"\xff":
                marker_byte = handle.read(1)
            if not marker_byte:
                raise ValueError("truncated JPEG marker")
            marker = marker_byte[0]
            if marker in (0xD9, 0xDA):
                if marker == 0xDA:
                    # Scan data: require the file to end with EOI.
                    handle.seek(0, 2)
                    end = handle.tell()
                    handle.seek(max(0, end - 2))
                    if handle.read(2) != b"\xff\xd9":
                        raise ValueError("missing JPEG EOI")
                break
            if marker in (0x01,) or 0xD0 <= marker <= 0xD7:
                continue
            raw_len = handle.read(2)
            if len(raw_len) != 2:
                raise ValueError("truncated JPEG segment")
            seg_len = struct.unpack(">H", raw_len)[0]
            if seg_len < 2:
                raise ValueError("invalid JPEG segment length")
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                data = handle.read(seg_len - 2)
                if len(data) != seg_len - 2 or len(data) < 5:
                    raise ValueError("truncated JPEG frame header")
                height, width = struct.unpack(">HH", data[1:5])
                if not width or not height:
                    raise ValueError("zero-sized JPEG")
                dimensions = (width, height)
            else:
                handle.seek(seg_len - 2, 1)
        if marker == 0xD9:
            if dimensions is None:
                raise ValueError("JPEG dimensions not found")
            return dimensions
    raise ValueError("JPEG dimensions not found")


def inspect_frame(path: Path) -> tuple[int, int]:
    if path.suffix.lower() == ".png":
        return inspect_png(path)
    return inspect_jpeg(path)


def verify_frames(folder: Path) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED)
    if not files:
        return {"ok": False, "folder": str(folder), "frame_count": 0, "errors": ["No PNG/JPEG frames found"], "warnings": []}

    dimensions = {}
    sequences: dict[tuple[str, str], list[tuple[int, str]]] = {}
    for path in files:
        if path.stat().st_size == 0:
            errors.append(f"{path.name}: zero-byte file")
            continue
        try:
            dimensions[path.name] = inspect_frame(path)
        except (OSError, ValueError, struct.error) as exc:
            errors.append(f"{path.name}: {exc}")
        match = SEQUENCE_RE.match(path.stem)
        if match:
            key = (match.group(1), path.suffix.lower())
            sequences.setdefault(key, []).append((int(match.group(2)), path.name))

    expected_size = None
    for name, size in dimensions.items():
        if expected_size is None:
            expected_size = size
        elif size != expected_size:
            errors.append(f"{name}: dimensions {size[0]}x{size[1]} differ from first valid frame {expected_size[0]}x{expected_size[1]}")

    for (prefix, extension), items in sequences.items():
        numbers = sorted(set(number for number, _ in items))
        if len(numbers) != len(items):
            errors.append(f"Duplicate frame numbers in sequence {prefix}*{extension}")
        if numbers:
            missing = sorted(set(range(numbers[0], numbers[-1] + 1)) - set(numbers))
            if missing:
                preview = ", ".join(str(n) for n in missing[:20])
                suffix = " ..." if len(missing) > 20 else ""
                errors.append(f"Missing frame numbers in {prefix}*{extension}: {preview}{suffix}")

    if len(files) == 1:
        warnings.append("Only one frame found; sequence-gap checks are limited.")
    return {
        "ok": not errors,
        "folder": str(folder.resolve()),
        "frame_count": len(files),
        "valid_frame_count": len(dimensions),
        "dimensions": (f"{expected_size[0]}x{expected_size[1]}" if expected_size else None),
        "errors": errors,
        "warnings": warnings,
        "note": "Checks file structure, PNG chunk CRCs, JPEG dimensions/EOI, sequence gaps and dimension consistency. It is not a visual-artifact detector.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path, help="Folder containing one rendered image sequence")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not args.frames.is_dir():
        print(f"ERROR: not a directory: {args.frames}", file=sys.stderr)
        return 2
    result = verify_frames(args.frames)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Frames: {result['frame_count']} (valid: {result['valid_frame_count']})")
        print(f"Dimensions: {result['dimensions'] or 'unknown'}")
        for warning in result["warnings"]:
            print(f"WARNING: {warning}")
        for error in result["errors"]:
            print(f"ERROR: {error}")
        print("RESULT: " + ("PASS" if result["ok"] else "FAIL"))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
