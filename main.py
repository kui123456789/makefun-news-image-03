#!/usr/bin/env python3
"""news-image-20261203 entry: copy the pre-rendered entry.png to the output dir.

Runs on the Python 3.13 standard library only, with no network. The image was
rendered beforehand by draw.py (Pillow, run locally) and is shipped in this
repository; this program just places the same bytes at /output/entry.png, so
two runs write identical bytes.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
