"""Standard-library tests for the Unseen Hunger production helpers."""
from __future__ import annotations

import struct
import tempfile
import unittest
import zlib
from pathlib import Path

from scripts.validate_project import validate_project
from scripts.verify_frames import inspect_frame, verify_frames
from scripts.verify_media import parse_rate


def make_jpeg(path: Path, width: int = 2, height: int = 2, include_eoi: bool = True) -> None:
    # Minimal marker sequence sufficient to exercise the structural parser.
    frame_data = bytes([8]) + struct.pack(">HH", height, width) + bytes([1, 1, 0x11, 0])
    data = b"\xff\xd8" + b"\xff\xc0" + struct.pack(">H", len(frame_data) + 2) + frame_data
    data += b"\xff\xda\x00\x02" + (b"\xff\xd9" if include_eoi else b"")
    path.write_bytes(data)


def make_png(path: Path, width: int = 2, height: int = 2) -> None:
    def chunk(kind: bytes, data: bytes) -> bytes:
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    # Two RGBA scanlines, each with filter byte 0.
    raw = b"\x00" + b"\xff\x00\x00\xff" * width
    raw = raw * height
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
    path.write_bytes(data)


class ProductionToolTests(unittest.TestCase):
    def test_project_validator_accepts_existing_folder(self):
        with tempfile.TemporaryDirectory() as temp:
            result = validate_project(Path(temp))
            self.assertTrue(result["ok"])
            self.assertTrue(result["warnings"])

    def test_project_validator_rejects_file_as_project(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "not-a-folder"
            path.write_text("x", encoding="utf-8")
            self.assertFalse(validate_project(path)["ok"])

    def test_png_frame_dimensions(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "frame0001.png"
            make_png(path, 4, 3)
            self.assertEqual(inspect_frame(path), (4, 3))

    def test_png_crc_corruption_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "frame0001.png"
            make_png(path)
            data = bytearray(path.read_bytes())
            data[-5] ^= 0x01
            path.write_bytes(data)
            with self.assertRaisesRegex(ValueError, "CRC mismatch"):
                inspect_frame(path)

    def test_jpeg_dimensions_and_end_marker(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "frame0001.jpg"
            make_jpeg(path, 640, 360)
            self.assertEqual(inspect_frame(path), (640, 360))

    def test_jpeg_without_end_marker_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "frame0001.jpg"
            make_jpeg(path, include_eoi=False)
            with self.assertRaisesRegex(ValueError, "missing JPEG EOI"):
                inspect_frame(path)

    def test_frame_sequence_detects_gap(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            make_png(folder / "shot_0001.png")
            make_png(folder / "shot_0003.png")
            result = verify_frames(folder)
            self.assertFalse(result["ok"])
            self.assertTrue(any("Missing frame numbers" in error for error in result["errors"]))

    def test_frame_sequence_passes_without_gap(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            make_png(folder / "shot_0001.png")
            make_png(folder / "shot_0002.png")
            result = verify_frames(folder)
            self.assertTrue(result["ok"])

    def test_rate_parser(self):
        self.assertAlmostEqual(parse_rate("30/1"), 30.0)
        self.assertIsNone(parse_rate("0/0"))
        self.assertIsNone(parse_rate("unknown"))


if __name__ == "__main__":
    unittest.main()
