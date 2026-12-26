#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the 300x300 icon Partner Center asks for on the Store listing page.

Partner Center wants this file uploaded separately - it does not come from the
MSIX (the package only carries StoreLogo.png at 50x50). Drawing it with the very
same routine as the package icons is what keeps the Store tile and the Start-menu
tile from drifting apart: same gradient, same bevel, same pixel font, same bolt.

Run from anywhere:  python3 store/gen-store-icon.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "config" / "launcher"))

import gen_logo  # noqa: E402  (path must be set first)

SIZE = 300


def main() -> None:
    out = pathlib.Path(__file__).resolve().parent / f"HPCL-StoreIcon-{SIZE}.png"
    gen_logo.draw_logo(SIZE, detail=True).save(out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()