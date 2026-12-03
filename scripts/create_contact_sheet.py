#!/usr/bin/env python3
"""Create a review contact sheet from a PNG/JPEG frame sequence.

Requires Pillow (PIL). The script is read-only except for the explicitly named
output image, and will not overwrite it unless --overwrite is supplied.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

SUPPORTED = {".png", ".jpg", ".jpeg"}


def select_frames(files: list[Path], limit: int) -> list[Path]:
    if limit <= 0 or len(files) <= limit:
        return files
    if limit == 1:
        return [files[0]]
    indexes = [round(i * (len(files) - 1) / (limit - 1)) for i in range(limit)]
    return [files[index] for index in indexes]


def create_contact_sheet(folder: Path, output: Path, columns: int = 5,
                         thumb_width: int = 240, limit: int = 120,
                         overwrite: bool = False) -> int:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as exc:
        raise RuntimeError("Pillow is required. Install it in this environment with: python -m pip install Pillow") from exc

    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED)
    if not files:
        raise ValueError(f"No PNG/JPEG frames found in {folder}")
    if output.exists() and not overwrite:
        raise FileExistsError(f"Output already exists: {output} (pass --overwrite to replace it)")
    chosen = select_frames(files, limit)
    cell_height = round(thumb_width * 9 / 16) + 42
    rows = math.ceil(len(chosen) / columns)
    sheet = Image.new("RGB", (columns * thumb_width, rows * cell_height), "#20242a")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for index, path in enumerate(chosen):
        with Image.open(path) as source:
            source = source.convert("RGB")
            source.thumbnail((thumb_width - 12, cell_height - 48))
            x = (index % columns) * thumb_width + (thumb_width - source.width) // 2
            y = (index // columns) * cell_height + 4
            sheet.paste(source, (x, y))
        label = path.name
        draw.text(((index % columns) * thumb_width + 6,
                   (index // columns) * cell_height + cell_height - 34),
                  label[:36], fill="#ffffff", font=font)
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output)
    return len(chosen)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--columns", type=int, default=5)
    parser.add_argument("--width", type=int, default=240, help="Thumbnail cell width in pixels")
    parser.add_argument("--limit", type=int, default=120, help="Maximum evenly sampled frames; 0 means all")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    if not args.frames.is_dir():
        parser.error(f"frames folder does not exist: {args.frames}")
    if args.columns < 1 or args.width < 80:
        parser.error("--columns must be positive and --width must be at least 80")
    try:
        count = create_contact_sheet(args.frames, args.output, args.columns, args.width, args.limit, args.overwrite)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Created contact sheet from {count} frames: {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
