#!/usr/bin/env python3
"""Entrypoint for the news-image-20261206 entry.

Writes the front page image to the grader's output directory as
entry.png. The image itself is built by build_image.py and shipped
in this repository as entry.png; this script copies it to the
output directory the grader provides.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = (
        argv[0]
        if argv
        else (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    )
    src = os.path.join(HERE, "entry.png")
    if not os.path.exists(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
