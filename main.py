#!/usr/bin/env python3
"""Sunday Globe entrypoint: copy the pre-rendered 1024x1024 news image
to the grading output directory. Nothing else runs at grade time: no
network, no other program, no writes outside the output directory.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
SRC = HERE / "news.png"


def check_png(path):
    """Read the PNG IHDR (stdlib only) and require 1024x1024."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("news.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"news.png is {width}x{height}, expected 1024x1024")


def main():
    check_png(SRC)
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / "entry.png"
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    # Post-write verification: the graded file must be byte-identical
    # to the rendered image; fail loudly instead of shipping a bad copy.
    if dst.read_bytes() != SRC.read_bytes():
        raise ValueError("entry.png differs from news.png after copy")


if __name__ == "__main__":
    main()
