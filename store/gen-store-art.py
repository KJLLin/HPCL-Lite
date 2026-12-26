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
    """16:9 hero: the package's Wide310x150Logo lockup, re-laid for 1920x1080.

    draw_wide(1920, 1080) cannot simply be called: it derives every dimension
    from the height and assumes the 310x150 (~2.07:1) aspect, so at 1.78:1 the
    lockup comes out 1856px wide and starts at x=32 - straight through the
    frame. The block and wordmark are therefore drawn with the same helpers at
    cell sizes that fit the narrower aspect, and the pair is centred.
    """
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    g._fill_gradient(d, w, h)

    # Plain bevel only. _draw_frame also paints a highlight along the top and
    # left edge; it reads as a thin line at 310x150 but becomes a 34px pale band
    # once scaled to 1080 tall, so the hero gets the frame without it.
    b = max(1, round(h * 3 / 64))
    d.rectangle([0, 0, w - 1, b - 1], fill=g.EDGE_DARK + (255,))
    d.rectangle([0, 0, b - 1, h - 1], fill=g.EDGE_DARK + (255,))
    d.rectangle([0, h - b, w - 1, h - 1], fill=g.EDGE_DARK + (255,))
    d.rectangle([w - b, 0, w - 1, h - 1], fill=g.EDGE_DARK + (255,))

    cell = 58
    block = 12 * cell                      # 5+5 cells plus a 2-cell gap
    word_cell = 32
    word_h = 5 * word_cell
    word_w = 23 * word_cell                # four glyphs, 6-cell pitch, minus tail
    gap = 170

    total = block + gap + word_w
    x0 = (w - total) // 2
    g._draw_block(d, x0, (h - block) // 2, cell)
    g._draw_word(d, "LITE", x0 + block + gap, (h - word_h) // 2, word_cell,
                 g.BOLT + (255,))
    print(f"  hero: block {block}px, word {word_w}x{word_h}px, lockup {total}px "
          f"at x={x0}")
    return im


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