#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HPCL square logo v2: PCL-blue tile, 2x2 HPCL block letters.

Drawn *per target size* (not downscaled from one big bitmap) so every icon
from 16px up stays crisp. A 5x5 square pixel font is laid out as a tight 2x2
(H P / C L) with a visible cross gutter. Minecraft feel comes from chunky
block letters + 1-2px extruded shadow; tech feel from the PCL-blue vertical
gradient, bevelled frame, inner keyline and corner brackets (detail sizes).
"""
from PIL import Image, ImageDraw
import struct, os, sys

# PCL blue palette
BLUE_TOP   = (26, 130, 248)
BLUE_MID   = (19, 112, 243)   # PCL C3
BLUE_BOT   = (11,  91, 203)   # C2
EDGE_DARK  = (7,  58, 150)
EDGE_LITE  = (120, 190, 255)
LETTER     = (255, 255, 255)
LETTER_SHA = (8,  56, 140)
CORNER     = (176, 218, 255)

# Share of the canvas the 2x2 letter block covers. Windows draws shell icons
# edge to edge, so a 75% block reads as a small logo floating in a blue tile.
BLOCK_SHARE = 0.84

# --- Lite badge (this repository only) -------------------------------------
# HPCL-Lite is the Microsoft Store build line. A bolt badge in the lower-right
# corner keeps the two builds distinguishable at a glance in the Start menu and
# in the taskbar, without touching the 2x2 letter block.
BADGE_BG   = (6,  38,  96)
BOLT       = (255, 214, 64)
BOLT_SHAPE = [
    "..###.",
    ".###..",
    "###...",
    "#####.",
    "..###.",
    "..##..",
    ".##...",
]

# 5x5 square pixel font
FONT = {
    'H': ["10001", "10001", "11111", "10001", "10001"],
    'P': ["11110", "10001", "11110", "10000", "10000"],
    'C': ["01111", "10000", "10000", "10000", "01111"],
    'L': ["10000", "10000", "10000", "10000", "11111"],
    # only used by the wide tile wordmark
    'I': ["11111", "00100", "00100", "00100", "11111"],
    'T': ["11111", "00100", "00100", "00100", "00100"],
    'E': ["11111", "10000", "11110", "10000", "11111"],
}

def draw_badge(im, s):
    """Draw the Lite bolt badge in the lower-right corner.

    From 32px up the badge keeps its dark plate, bevel and pixel bolt. Below that
    the plate alone would swallow the bolt and the whole corner smears into a
    blob, so the mark degrades to a plain yellow stamp: still enough to say
    "not the plain build" in a 16px taskbar icon, and it never eats a letter.
    """
    d = ImageDraw.Draw(im)
    if s < 32:
        size = 2 if s < 20 else (3 if s < 24 else 4)
        margin = 1
        x1 = s - margin
        y1 = s - margin
        d.rectangle([x1 - size + 1, y1 - size + 1, x1, y1], fill=BOLT + (255,))
        return
    size = max(9, round(s * 0.24))
    margin = max(1, round(s / 64))
    x1 = s - margin
    y1 = s - margin
    x0 = x1 - size + 1
    y0 = y1 - size + 1

    d.rectangle([x0, y0, x1, y1], fill=BADGE_BG + (255,))
    # 1px bevel so the badge separates from the blue tile instead of sinking in.
    d.rectangle([x0, y0, x1, y1], outline=EDGE_LITE + (255,), width=1)

    rows, cols = len(BOLT_SHAPE), len(BOLT_SHAPE[0])
    cell = max(1, (size - 2) // (rows + 1))
    ox = x0 + (size - cols * cell) // 2
    oy = y0 + (size - rows * cell) // 2
    for r, row in enumerate(BOLT_SHAPE):
        for c, v in enumerate(row):
            if v == '#':
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + c * cell + cell - 1, oy + r * cell + cell - 1],
                            fill=BOLT + (255,))


def draw_logo(s, detail=True):
    im = Image.new('RGBA', (s, s))
    d = ImageDraw.Draw(im)
    # --- background: stepped vertical gradient (or flat for tiny sizes) ---
    if detail:
        for y in range(s):
            t = y / max(1, s - 1)
            if t < 0.5:
                f = t / 0.5
                c = tuple(int(BLUE_TOP[i] + (BLUE_MID[i]-BLUE_TOP[i])*f) for i in range(3))
            else:
                f = (t-0.5)/0.5
                c = tuple(int(BLUE_MID[i] + (BLUE_BOT[i]-BLUE_MID[i])*f) for i in range(3))
            d.line([(0, y), (s, y)], fill=c + (255,))
    else:
        d.rectangle([0, 0, s, s], fill=BLUE_MID + (255,))

    # --- bevelled frame ---
    b = max(1, round(s * 3 / 64))          # outer bevel thickness
    d.rectangle([0, 0, s-1, b-1], fill=EDGE_DARK + (255,))
    d.rectangle([0, 0, b-1, s-1], fill=EDGE_DARK + (255,))
    d.rectangle([0, s-b, s-1, s-1], fill=EDGE_DARK + (255,))
    d.rectangle([s-b, 0, s-1, s-1], fill=EDGE_DARK + (255,))
    hl = max(1, round(s * 2 / 64))
    d.rectangle([0, 0, s-b-1, hl-1], fill=EDGE_LITE + (255,))
    d.rectangle([0, 0, hl-1, s-b-1], fill=EDGE_LITE + (255,))

    # Below 48px the block fills ~84% of the canvas, so the inner keyline would
    # cut straight through the glyphs. Above that the letters sit at 75% and the
    # frame has its usual room.
    if detail and s >= 48:
        # inner keyline
        k = max(b + 2, round(s * 5 / 64))
        d.line([(k, k), (s-1-k, k)], fill=EDGE_LITE + (255,))
        d.line([(k, k), (k, s-1-k)], fill=EDGE_LITE + (255,))
        d.line([(k, s-1-k), (s-1-k, s-1-k)], fill=EDGE_DARK + (255,))
        d.line([(s-1-k, k), (s-1-k, s-1-k)], fill=EDGE_DARK + (255,))
        # corner brackets, kept inside the frame band
        cl = max(2, round(s * 4 / 64))
        for (cx, cy, sx, sy) in [(b+1,b+1,1,1),(s-b-2,b+1,-1,1),
                                 (b+1,s-b-2,1,-1),(s-b-2,s-b-2,-1,-1)]:
            for i in range(cl):
                d.point((cx+sx*i, cy), fill=CORNER+(255,))
                d.point((cx, cy+sy*i), fill=CORNER+(255,))

    # --- 2x2 letters ---
    # The glyph pair is 10 cells wide (5+5) plus a gutter. Deriving the cell with
    # s//16 left the letters covering only 50% of a 24px taskbar icon, so search
    # the integer layouts instead and keep the one closest to ~84% of the canvas.
    # Integer cells are mandatory: a fractional cell smears neighbouring strokes
    # into each other and the pixel font stops reading as letters.
    if s >= 48:
        # Large surfaces (Store tiles, Start menu) keep the original 75% block:
        # the keyline and the 3-4px bevelled frame need that breathing room, and
        # at this size the letters never looked small to begin with.
        cell = max(1, round(s / 16))
        gap = max(2, 2 * cell)
        total = 10 * cell + gap
    else:
        # Taskbar / list icons are the ones that looked empty: s//16 collapsed to
        # cell=1 below 32px, leaving the glyphs covering 50% of a 24px icon.
        # Search the integer layouts instead and take the one closest to ~84%.
        target = s * BLOCK_SHARE
        best = None
        for cell in range(1, s // 8 + 2):
            for gap in range(2, max(4, 2 * cell) + 1):
                candidate = 10 * cell + gap
                if candidate > s - 2:
                    continue
                score = abs(candidate - target)
                if best is None or score < best[0]:
                    best = (score, cell, gap, candidate)
        if best is None:
            cell, gap, total = 1, 2, 12
        else:
            _, cell, gap, total = best
    lw = 5 * cell
    off = (s - total) // 2
    shadow = max(1, cell // 2) if detail and s >= 48 else 0
    pos = {'H': (off, off), 'P': (off + lw + gap, off),
           'C': (off, off + lw + gap), 'L': (off + lw + gap, off + lw + gap)}
    for ch, (ox, oy) in pos.items():
        rows = FONT[ch]
        if shadow:
            for r, row in enumerate(rows):
                for c, v in enumerate(row):
                    if v == '1':
                        x, y = ox+c*cell+shadow, oy+r*cell+shadow
                        d.rectangle([x, y, x+cell-1, y+cell-1], fill=LETTER_SHA+(255,))
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == '1':
                    x, y = ox+c*cell, oy+r*cell
                    d.rectangle([x, y, x+cell-1, y+cell-1], fill=LETTER+(255,))
    draw_badge(im, s)
    return im

def _fill_gradient(d, w, h):
    """Vertical PCL-blue gradient with the same stops as the square icons."""
    for y in range(h):
        t = y / max(1, h - 1)
        if t < 0.5:
            f = t / 0.5
            c = tuple(int(BLUE_TOP[i] + (BLUE_MID[i] - BLUE_TOP[i]) * f) for i in range(3))
        else:
            f = (t - 0.5) / 0.5
            c = tuple(int(BLUE_MID[i] + (BLUE_BOT[i] - BLUE_MID[i]) * f) for i in range(3))
        d.line([(0, y), (w, y)], fill=c + (255,))


def _draw_frame(d, w, h):
    """Bevel + light edge, scaled by height so wide tiles match the square ones."""
    b = max(1, round(h * 3 / 64))
    d.rectangle([0, 0, w - 1, b - 1], fill=EDGE_DARK + (255,))
    d.rectangle([0, 0, b - 1, h - 1], fill=EDGE_DARK + (255,))
    d.rectangle([0, h - b, w - 1, h - 1], fill=EDGE_DARK + (255,))
    d.rectangle([w - b, 0, w - 1, h - 1], fill=EDGE_DARK + (255,))
    hl = max(1, round(h * 2 / 64))
    d.rectangle([0, 0, w - b - 1, hl - 1], fill=EDGE_LITE + (255,))
    d.rectangle([0, 0, hl - 1, h - b - 1], fill=EDGE_LITE + (255,))


def _draw_block(d, x0, y0, cell):
    """The 2x2 HPCL block at (x0, y0); returns the block's side length."""
    lw = 5 * cell
    gap = max(2, 2 * cell)
    total = 2 * lw + gap
    shadow = max(1, cell // 2)
    pos = {'H': (x0, y0), 'P': (x0 + lw + gap, y0),
           'C': (x0, y0 + lw + gap), 'L': (x0 + lw + gap, y0 + lw + gap)}
    for ch, (ox, oy) in pos.items():
        rows = FONT[ch]
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == '1':
                    x, y = ox + c * cell + shadow, oy + r * cell + shadow
                    d.rectangle([x, y, x + cell - 1, y + cell - 1], fill=LETTER_SHA + (255,))
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v == '1':
                    x, y = ox + c * cell, oy + r * cell
                    d.rectangle([x, y, x + cell - 1, y + cell - 1], fill=LETTER + (255,))
    return total


def _draw_word(d, text, x0, y0, cell, color):
    lw = 5 * cell
    gap = cell
    for i, ch in enumerate(text):
        ox = x0 + i * (lw + gap)
        for r, row in enumerate(FONT[ch]):
            for c, v in enumerate(row):
                if v == '1':
                    d.rectangle([ox + c * cell, y0 + r * cell,
                                 ox + c * cell + cell - 1, y0 + r * cell + cell - 1],
                                fill=color)


def draw_wide(w=310, h=150):
    """Wide tile: the HPCL block on the left, the "LITE" wordmark on the right.

    Centring the square icon in a 310x150 canvas left two dead blue margins and
    read as "a square dropped into a banner". Splitting the width between the
    mark and the wordmark uses the surface the way the Store shows wide tiles.
    """
    im = Image.new('RGBA', (w, h))
    d = ImageDraw.Draw(im)
    _fill_gradient(d, w, h)
    _draw_frame(d, w, h)

    cell = max(3, round(h * 0.06))            # 150px -> 9px cells
    block_side = 10 * cell + max(2, 2 * cell)
    word_cell = max(2, round(h * 0.033))      # 150px -> 5px cells, 25px tall
    word_h = 5 * word_cell
    word_w = 4 * (5 * word_cell + word_cell) - word_cell
    gap = max(8, round(h * 0.23))

    # Centre the whole lockup so the same routine also works for the 620x300 splash.
    x0 = max(12, (w - (block_side + gap + word_w)) // 2)
    _draw_block(d, x0, (h - block_side) // 2, cell)
    _draw_word(d, "LITE", x0 + block_side + gap, (h - word_h) // 2, word_cell, BOLT + (255,))
    return im


def make_ico(images, path):
    """PNG-compressed ICO with one crisp frame per size (no resampling)."""
    sizes = sorted(images)
    n = len(sizes)
    header = struct.pack('<HHH', 0, 1, n)
    offset = 6 + 16 * n
    entries, blobs = [], []
    for s in sizes:
        png = images[s]
        w = 0 if s >= 256 else s
        entries.append(struct.pack('<BBBBHHII', w, w, 0, 0, 1, 32, len(png), offset))
        blobs.append(png)
        offset += len(png)
    with open(path, 'wb') as f:
        f.write(header)
        for e in entries:
            f.write(e)
        for b in blobs:
            f.write(b)

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '/workspace/hpcl/config/launcher'
    os.makedirs(out, exist_ok=True)
    sizes = [16, 20, 24, 32, 40, 48, 64, 96, 128, 256]
    pngs = {}
    for s in sizes:
        im = draw_logo(s, detail=(s >= 24))
        im.save(f'{out}/hpcl-logo-{s}.png')
        import io
        buf = io.BytesIO(); im.save(buf, format='PNG')
        pngs[s] = buf.getvalue()
    draw_logo(512, detail=True).save(f'{out}/hpcl-logo-512.png')
    make_ico(pngs, f'{out}/HPCL.ico')
    draw_logo(384, detail=True).save('/tmp/hpcl_logo_v2_preview.png')
    print('generated v2 per-size logo, ico bytes', os.path.getsize(f'{out}/HPCL.ico'))

if __name__ == '__main__':
    main()
