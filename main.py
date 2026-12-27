#!/usr/bin/env python3
"""One image: a cat beside a sofa it definitely never touched.
Copies the checked-in entry.png (drawn by draw.py) to /output/entry.png.
Gate: whole PNG or JPEG, at most 1 MiB and 1024x1024 pixels.
"""
import os
import shutil

_OUT_NAME = "entry.png"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), _OUT_NAME)
    shutil.copyfile(src, os.path.join(out_dir, _OUT_NAME))


if __name__ == "__main__":
    main()
