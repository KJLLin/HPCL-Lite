#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draw the two Store-listing images Partner Center asks for separately.

Neither comes from the MSIX - the package's largest tile is 310x310, and the
Store page wants 1080x1080 and 1920x1080. Both are drawn here with the same
palette, 5x5 pixel font and bolt as the app icon, so the store page and the
installed app never look like two different products.

  store/HPCL-StoreArt-1080.png   1:1  "cool art", 1080x1080
  store/HPCL-StoreHero-1920.png  16:9 "hero art", 1920x1080

Run from anywhere:  python3 store/gen-store-art.py

Two deliberate differences from the shipped icon:

* The bolt badge is moved clear of the letter block. At 48px the badge can
  overlap the L unnoticed; at 1080 it eats half the letter.
* The frame is thinner (24px instead of round(s*3/64)) because the icon's frame
  is calibrated for a 512 canvas and turns into a heavy slab when scaled up.

On the hero art: Microsoft's rule for that field is "must not contain the product
name". The 2x2 letter block is the app mark rather than a typeset title, and the
Store overlays the real title itself - which is why the hero carries no slogan,
tagline or product-name line at all.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "config" / "launcher"))

import gen_logo as g  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

COOL = 1080
HERO_W, HERO_H = 1920, 1080


def _block(d, x0, y0, cell):
    """The 2x2 HPCL mark with the same extruded shadow the icon uses."""
    lw = 5 * cell
    gap = max(2, 2 * cell)
    shadow = max(1, cell // 2)
    pos = {"H": (x0, y0), "P": (x0 + lw + gap, y0),
           "C": (x0, y0 + lw + gap), "L": (x0 + lw + gap, y0 + lw + gap)}
    for ch, (ox, oy) in pos.items():
        rows = g.FONT[ch]
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == "1":
                    d.rectangle([ox + c * cell + shadow, oy + r * cell + shadow,
                                 ox + c * cell + shadow + cell - 1,
                                 oy + r * cell + shadow + cell - 1],
                                fill=g.LETTER_SHA + (255,))
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == "1":
                    d.rectangle([ox + c * cell, oy + r * cell,
                                 ox + c * cell + cell - 1, oy + r * cell + cell - 1],
                                fill=g.LETTER + (255,))
    return 2 * lw + gap


def _bolt(d, x0, y0, side):
    """The bolt mark inside the icon's dark corner plate."""
    d.rectangle([x0, y0, x0 + side - 1, y0 + side - 1], fill=g.BADGE_BG + (255,))
    d.rectangle([x0, y0, x0 + side - 1, y0 + side - 1],
                outline=g.EDGE_LITE + (255,), width=max(2, side // 90))
    rows, cols = len(g.BOLT_SHAPE), len(g.BOLT_SHAPE[0])
    cell = side // (rows + 2)
    ox = x0 + (side - cols * cell) // 2
    oy = y0 + (side - rows * cell) // 2
    for r, row in enumerate(g.BOLT_SHAPE):
        for c, v in enumerate(row):
            if v == "#":
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + c * cell + cell - 1, oy + r * cell + cell - 1],
                            fill=g.BOLT + (255,))


def _diag_gradient(w, h, glow_at=None):
    """Three-stop brand gradient along the top-left to bottom-right diagonal.

    A plain vertical ramp over 1080px of the same two blues reads as a flat
    fill, so the hero leans on a slightly wider diagonal and, when asked, a soft
    radial lift behind the mark that makes the mark sit in light.
    """
    import numpy as np

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / max(1, w - 1)) * 0.30 + (yy / max(1, h - 1)) * 0.70
    stops = [np.array((38, 142, 252), dtype=np.float32),
             np.array(g.BLUE_MID, dtype=np.float32),
             np.array((6, 68, 166), dtype=np.float32)]
    lo = t < 0.5
    f = np.where(lo, t / 0.5, (t - 0.5) / 0.5)[..., None]
    c0 = np.where(lo[..., None], stops[0], stops[1])
    c1 = np.where(lo[..., None], stops[1], stops[2])
    rgb = c0 + (c1 - c0) * f

    if glow_at is not None:
        cx, cy, radius, strength = glow_at
        dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        rgb = rgb + np.clip(1.0 - dist / radius, 0.0, 1.0)[..., None] ** 2 * strength

    return Image.fromarray(rgb.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")


def cool_art(size=COOL):
    """1:1 tile: gradient, thin frame, corner brackets, mark, bolt badge.

    draw_logo(size) was tried first and rejected: its badge is sized off the
    canvas (about 24% of the edge), so at 1080 it lands on 260px and swallows the
    L's lower arm. Its keyline also sits close enough to the frame that the two
    read as one thick border. Hence a hand-built variant at this size - the
    letters, colours, font and bolt are still the icon's, only the composition
    is scaled for a canvas this large.
    """
    im = Image.new("RGBA", (size, size))
    d = ImageDraw.Draw(im, "RGBA")
    g._fill_gradient(d, size, size)

    b = 28
    d.rectangle([0, 0, size - 1, size - 1], outline=g.EDGE_DARK + (255,), width=b)
    hl = 10
    d.rectangle([0, 0, size - b - 1, hl - 1], fill=g.EDGE_LITE + (255,))
    d.rectangle([0, 0, hl - 1, size - b - 1], fill=g.EDGE_LITE + (255,))

    cl, inset = 56, b + 22
    for (cx, cy, sx, sy) in [(inset, inset, 1, 1), (size - 1 - inset, inset, -1, 1),
                             (inset, size - 1 - inset, 1, -1),
                             (size - 1 - inset, size - 1 - inset, -1, -1)]:
        for i in range(cl):
            d.point((cx + sx * i, cy), fill=g.CORNER + (255,))
            d.point((cx, cy + sy * i), fill=g.CORNER + (255,))

    # Block plus badge is centred as one unit - centring the block alone pushes
    # the pair visibly right of centre.
    cell, badge, gap = 54, 112, 24
    total = 12 * cell
    x0 = (size - (total + gap + badge)) // 2
    y0 = (size - total) // 2
    _block(d, x0, y0, cell)
    _bolt(d, x0 + total + gap, y0 + total - badge, badge)
    print(f"  cool: block {total}px at ({x0}), badge {badge}px at "
          f"({x0 + total + gap},{x0 + total - badge})")
    return im


def hero(w=HERO_W, h=HERO_H):
    """16:9 banner: the mark with its bolt, parked left, top-right left empty.

    Scaling the icon up until the letters fill the frame turns the banner into a
    wall of type. Keeping the mark at roughly logo size - badge tucked against
    its lower-right corner exactly as on the icon - keeps it readable, and the
    open right half is where the Store puts its own title and buy button.
    """
    # A pixel lattice was tried here and rejected: even at alpha 9 over a two-
    # tone gradient the 60px cells read as JPEG blocking. The empty half stays
    # empty; the radial lift alone carries it.
    base = _diag_gradient(w, h, glow_at=(w // 2, h // 2, 1150, 46))
    d = ImageDraw.Draw(base, "RGBA")

    cell = 52
    total = 10 * cell + 2 * cell
    badge, gap = 140, 28
    mx = (w - (total + gap + badge)) // 2
    my = (h - total) // 2
    _block(d, mx, my, cell)

    _bolt(d, mx + total + gap, my + total - badge, badge)
    print(f"  hero: block {total}px at ({mx},{my}), badge {badge}px at "
          f"({mx + total + 26},{my + total - badge})")
    return base


def main() -> None:
    out = pathlib.Path(__file__).resolve().parent

    a = out / f"HPCL-StoreArt-{COOL}.png"
    print("cool art:")
    cool_art().save(a)
    print(f"wrote {a} ({a.stat().st_size} bytes)")

    b = out / f"HPCL-StoreHero-{HERO_W}.png"
    print("hero art:")
    hero().save(b)
    print(f"wrote {b} ({b.stat().st_size} bytes)")


if __name__ == "__main__":
    main()