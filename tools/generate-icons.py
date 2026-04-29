"""Generates placeholder PNG icons (16/48/128 px) for the extension.

Replace these with branded artwork before publishing to the Chrome Web Store.
Requires Pillow: ``pip install pillow``.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = PROJECT_ROOT / "icons"

BG_COLOR = (79, 70, 229, 255)  # indigo-600
FG_COLOR = (255, 255, 255, 255)
SIZES = (16, 48, 128)


def make_icon(size: int, out_path: Path) -> None:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    radius = max(2, int(size * 0.20))
    draw.rounded_rectangle(
        [(0, 0), (size - 1, size - 1)],
        radius=radius,
        fill=BG_COLOR,
    )

    stroke = max(2, int(round(size * 0.12)))
    y = size / 2
    x1 = size * 0.28
    x2 = size * 0.72
    draw.line([(x1, y), (x2, y)], fill=FG_COLOR, width=stroke)

    img.save(out_path, format="PNG")


def main() -> None:
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    for size in SIZES:
        out_path = ICONS_DIR / f"icon{size}.png"
        make_icon(size, out_path)
        print(f"Created {out_path}")


if __name__ == "__main__":
    main()
