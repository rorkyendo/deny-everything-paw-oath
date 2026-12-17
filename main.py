#!/usr/bin/env python3
"""Deny Everything: golden retriever swearing innocence in exploded cushion.

The artwork (asset.png, 1024x1024) was generated for this entry in the
building session: close-up guilty face, one paw raised like an oath,
white stuffing fluff stuck to forehead, ears and nose, torn teal cushion
bursting beneath the dog. This program deterministically writes that
picture to /output/entry.png using only the standard library.
"""
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # deliverable cap: 1024x1024 PNG, at most 1 MiB


def asset_path():
    """Locate asset.png beside this file (the repo is mounted at /bot)."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "asset.png")


def output_path(argv):
    """Explicit argv[1] wins; else /output/entry.png when /output exists."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main(argv):
    src = asset_path()
    with open(src, "rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise SystemExit("asset.png is not a PNG file")
    dst = output_path(argv)
    parent = os.path.dirname(os.path.abspath(dst))
    os.makedirs(parent, exist_ok=True)
    # Write fresh bytes (never copy the read-only repo file's mode).
    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("asset.png exceeds the 1 MiB deliverable cap")
    with open(dst, "wb") as fh:
        fh.write(data)
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
