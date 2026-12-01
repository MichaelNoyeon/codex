#!/usr/bin/env python3
"""Wrap a flat label image into a PDF at an exact physical size."""

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from PIL import Image
except ImportError as exc:  # pragma: no cover
    raise SystemExit("Pillow is required. Install with: python -m pip install pillow") from exc


MM_PER_INCH = 25.4


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create an exact-size PDF from a flat label image.")
    parser.add_argument("input_image", help="Path to PNG/JPG/TIFF label image")
    parser.add_argument("output_pdf", help="Path to output PDF")
    parser.add_argument("--width-mm", type=float, required=True, help="Label width in millimeters")
    parser.add_argument("--height-mm", type=float, required=True, help="Label height in millimeters")
    parser.add_argument("--dpi", type=int, default=300, help="Output raster DPI, default 300")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_image)
    output_path = Path(args.output_pdf)

    width_px = round(args.width_mm / MM_PER_INCH * args.dpi)
    height_px = round(args.height_mm / MM_PER_INCH * args.dpi)

    with Image.open(input_path) as image:
        image = image.convert("RGB")
        image = image.resize((width_px, height_px), Image.Resampling.LANCZOS)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        image.save(output_path, "PDF", resolution=args.dpi)


if __name__ == "__main__":
    main()
