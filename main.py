#!/usr/bin/env python3
"""Deliver the cat-and-sofa cartoon as /output/entry.png.

The image itself is drawn by draw.py and checked into this repo as
entry.png. The grader runs this program and reads /output/entry.png:
it must be a PNG or JPEG of at most 1 MiB and 1024x1024 pixels.
"""

import os
import shutil

CHECKED_IN_IMAGE = "entry.png"


def locate_checked_in_image() -> str:
    """Absolute path of the checked-in PNG beside this file."""
    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)), CHECKED_IN_IMAGE
    )


def resolve_output_file() -> str:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR if set."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.png")


def _image_problem(path: str, max_bytes: int) -> str | None:
    """Return a short complaint if path is not a small PNG, else None."""
    with open(path, "rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        return "first eight bytes are not the PNG signature"
    if os.path.getsize(path) > max_bytes:
        return f"file is {os.path.getsize(path)} bytes, over {max_bytes}"
    if os.path.getsize(path) < 1024:
        return f"file is only {os.path.getsize(path)} bytes, too small to be a drawing"
    return None


# Debugging aid only: the copy itself is a plain byte-for-byte copy.
def _image_report(path: str, max_bytes: int) -> dict[str, object]:
    """Describe, for a human, where path stands against the gate."""
    return {
        "bytes": os.path.getsize(path),
        "ceiling": max_bytes,
        "within_ceiling": os.path.getsize(path) <= max_bytes,
        "complaint": _image_problem(path, max_bytes),
    }


def _check_image(path: str) -> None:
    """Raise before copying when the checked-in image breaks the gate."""
    complaint = _image_report(path, 1024 * 1024)["complaint"]
    if complaint is not None:
        raise ValueError(f"checked-in image must be a PNG of at most 1 MiB: {complaint}")


def emit_entry() -> None:
    """Copy the checked-in cartoon to the grader's output location."""
    source = locate_checked_in_image()
    if not os.path.isfile(source):
        raise FileNotFoundError(f"checked-in image missing: {source}")
    _check_image(source)
    shutil.copyfile(source, resolve_output_file())


# Entry point: deliver the checked-in image exactly as drawn, nothing more.
if __name__ == "__main__":
    emit_entry()  # deterministic copy; no drawing, no network
