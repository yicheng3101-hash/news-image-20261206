#!/usr/bin/env python3
"""Sum up 6 December 2026's world news in one image.

The entry image is painted by draw.py and shipped in this repository
as entry.png. This program just copies it to the output directory,
using only the Python standard library, so it runs in the grader
sandbox (no network, no third-party packages, read-only repo).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
