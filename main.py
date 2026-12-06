#!/usr/bin/env python3
"""Entrypoint for the ni32-r2-a front page.

Copies the pre-rendered 1024x1024 front page (entry.png, built by
build_entry.py from the AI-drawn scenes in assets/) into /output/entry.png.

Stdlib only: no network, no image libraries, nothing is deleted and the
output directory is only created, never emptied.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    with open(SOURCE, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    size = os.path.getsize(SOURCE)
    if size > 1048576:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit" % size)
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print("wrote %s (%d bytes)" % (TARGET, size))


if __name__ == "__main__":
    main()
