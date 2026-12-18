#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture is a 1024x1024 JPEG (the gate accepts a whole PNG or JPEG
of at most 1 MiB at 1024x1024) shipped beside this file as entry.jpg:
a tiny flour-dusted kitchen robot proudly hoisting a hilariously
lopsided sourdough loaf bigger than itself, one foot slipping in the
flour. Copying the shipped bytes is deterministic: every run writes
exactly the same image. Standard library only, no network.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copyfile(src, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
