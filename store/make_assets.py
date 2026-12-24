#!/usr/bin/env python3
"""Render the tile assets an MSIX package needs from a single square logo.

MSIX validates every image referenced by AppxManifest.xml: the file must be a real
PNG, use the exact pixel size, and stay within a size budget. Deriving all of them
from one high-resolution source keeps the package consistent and avoids the
"image format is not supported" failures that appear during Partner Center
validation.

Usage:
    python store/make_assets.py --logo config/launcher/hpcl-logo-512.png --out build/store/layout/Assets
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

#: Required by AppxManifest.xml (name, width, height).
REQUIRED_TILES: tuple[tuple[str, int, int], ...] = (
    ("StoreLogo.png", 50, 50),
    ("Square44x44Logo.png", 44, 44),
    ("Square150x150Logo.png", 150, 150),
    ("Wide310x150Logo.png", 310, 150),
    ("LargeTile.png", 310, 310),
    ("SmallTile.png", 71, 71),
    ("SplashScreen.png", 620, 300),
)

#: Taskbar / start-menu variants Windows picks by DPI; without them Windows scales
#: the 44x44 asset and the icon looks soft on high-DPI displays.
SCALED_LOGOS: tuple[int, ...] = (16, 20, 24, 30, 32, 36, 40, 48, 60, 64, 72, 80, 96, 256)


def render(source: Image.Image, width: int, height: int, background: tuple[int, int, int, int] | None) -> Image.Image:
    """Scale the logo to fit inside a canvas without distorting its aspect ratio."""
    canvas = Image.new("RGBA", (width, height), background or (0, 0, 0, 0))

    # Keep a margin so the artwork does not touch the tile edge: the Store trims
    # a few pixels on some surfaces and an edge-to-edge logo looks clipped.
    margin = 0.12 if min(width, height) >= 71 else 0.04
    box_w = max(1, int(width * (1 - margin * 2)))
    box_h = max(1, int(height * (1 - margin * 2)))

    copy = source.copy()
    copy.thumbnail((box_w, box_h), Image.LANCZOS)

    canvas.alpha_composite(copy, ((width - copy.width) // 2, (height - copy.height) // 2))
    return canvas


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logo", required=True, type=Path, help="square source logo, 256px or larger")
    parser.add_argument("--out", required=True, type=Path, help="destination Assets directory")
    parser.add_argument(
        "--background",
        default="",
        help="optional solid background as RRGGBB; omit for transparency",
    )
    args = parser.parse_args()

    if not args.logo.is_file():
        raise SystemExit(f"logo not found: {args.logo}")

    background: tuple[int, int, int, int] | None = None
    if args.background:
        value = args.background.lstrip("#")
        if len(value) != 6:
            raise SystemExit("--background must be a 6-digit hex color such as 1E1E1E")
        background = (int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16), 255)

    args.out.mkdir(parents=True, exist_ok=True)
    source = Image.open(args.logo).convert("RGBA")

    for name, width, height in REQUIRED_TILES:
        tile = render(source, width, height, background)
        tile.save(args.out / name, format="PNG", optimize=True)
        print(f"{name}: {width}x{height}")

    for size in SCALED_LOGOS:
        tile = render(source, size, size, background)
        tile.save(args.out / f"Square44x44Logo.targetsize-{size}.png", format="PNG", optimize=True)
    print(f"Square44x44Logo.targetsize-*: {len(SCALED_LOGOS)} sizes")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())