#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261129 (v2).

The graded program: copy the finished image this repository ships
(entry.png) to $MAKEFUN_OUTPUT_DIR/entry.png, byte for byte.

Standard library only. The grader runs with no network and nothing
installed, so this file imports nothing beyond os, shutil and sys, and
it never draws anything: the picture is drawn locally by draw.py
(Pillow) and shipped in the repository next to this file.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def check_source(path):
    """The shipped image must exist, be a whole PNG and fit the cap."""
    if not os.path.isfile(path):
        sys.stderr.write("entry.png missing next to main.py\n")
        return False
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        sys.stderr.write("entry.png size %d outside 1..1048576\n" % size)
        return False
    with open(path, "rb") as handle:
        head = handle.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        sys.stderr.write("entry.png is not a PNG\n")
        return False
    return True


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not check_source(source):
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        sys.stderr.write("copied entry.png size mismatch\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
