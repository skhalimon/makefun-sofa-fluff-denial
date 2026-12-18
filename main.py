#!/usr/bin/env python3
"""Sofa Fluff Denial entry: writes the 1024x1024 picture to /output/entry.png.

The picture (entry.jpg, JPEG bytes) shows a golden retriever sitting
proudly amid exploded sofa cushion fluff, pretending nothing happened.
The gate accepts a whole PNG or JPEG at /output/entry.png.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1024 * 1024, size
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
