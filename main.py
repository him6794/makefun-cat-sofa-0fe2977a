#!/usr/bin/env python3
"""One image: a cat beside a sofa it definitely never touched.
Copies the checked-in entry.png (drawn by draw.py) to /output/entry.png.
Gate: whole PNG or JPEG, at most 1 MiB and 1024x1024 pixels.
"""
import os
import shutil

_OUT_NAME = "entry.png"
# Source is the checked-in image next to this file (drawn by draw.py);
# the destination name happens to be the same, but keep the roles distinct.
_SOURCE_NAME = "entry.png"


def _source_path() -> str:
    """Absolute path of the checked-in entry image."""
    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)), _SOURCE_NAME
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(_source_path(), os.path.join(out_dir, _OUT_NAME))


if __name__ == "__main__":
    main()
