"""news-image-20261129 — entrypoint (stdlib-only).

The grader runs this file with a bare Python: no Pillow, nothing
installed. So the entry image is NOT drawn here. It was drawn locally
by draw.py (the Pillow drawing source, kept in this repo), and the
finished entry.png sits next to this file. All this program does is
copy that entry.png, byte for byte, into the output directory
($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # competition cap: entry image at most 1 MiB


def fail(msg):
    print("news-image-20261129: error: " + msg, file=sys.stderr)
    return 1


def check_source(src):
    """Return an error string if src is not a usable entry.png."""
    if not os.path.isfile(src):
        return "entry.png not found next to main.py (expected at %s)" % src
    size = os.path.getsize(src)
    if size == 0:
        return "entry.png is empty"
    if size > MAX_BYTES:
        return "entry.png is %d bytes, over the 1 MiB cap" % size
    with open(src, "rb") as fh:
        head = fh.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        return "entry.png does not start with the PNG signature"
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    problem = check_source(src)
    if problem is not None:
        return fail(problem)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
