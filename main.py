#!/usr/bin/env python3
"""news-image-20261127 v2 — entrypoint (Python 3.13, standard library only).

Copies the pre-rendered entry.png (drawn by render.py with Pillow; all
artwork is flat vector drawn by that file) into the grader output
directory, and checks the file before and after the copy: PNG magic,
1024x1024 RGB, under 1 MiB, every chunk well-formed with a matching
CRC, and the destination bytes identical (sha256) to the source file in
this repository.

No network, no clock, no randomness: two runs write the same bytes.

Usage (outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output):
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")

MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1048576


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_png(data):
    """Check the PNG is whole: magic, IHDR 1024x1024 RGB, chunk CRCs, IEND."""
    if len(data) > LIMIT:
        raise ValueError("entry.png is %d bytes, over the 1 MiB limit"
                         % len(data))
    if data[:8] != MAGIC:
        raise ValueError("entry.png has no PNG magic")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one is expected")
    w, h = struct.unpack(">II", data[16:24])
    if (w, h) != (1024, 1024):
        raise ValueError("entry.png is %dx%d, expected 1024x1024" % (w, h))
    if data[24] != 8 or data[25] != 2:
        raise ValueError("entry.png bit depth %d / colour type %d, "
                         "expected 8 / 2" % (data[24], data[25]))
    pos = 8
    saw_end = False
    while pos + 8 <= len(data):
        size, kind = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 12 + size
        if end > len(data):
            raise ValueError("chunk %r overruns the file" % kind)
        want, = struct.unpack(">I", data[end - 4:end])
        got = zlib.crc32(kind + data[pos + 8:end - 4]) & 0xFFFFFFFF
        if want != got:
            raise ValueError("chunk %r has a bad CRC" % kind)
        if kind == b"IEND":
            saw_end = True
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
            break
        pos = end
    if not saw_end:
        raise ValueError("entry.png has no complete IEND chunk")


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    verify_png(data)
    source_hash = digest(data)
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    with open(DEST, "rb") as fh:
        copied = fh.read()
    if digest(copied) != source_hash:
        raise ValueError("copied entry.png does not match the source")
    print("entry.png: 1024x1024 RGB, %d bytes, sha256 %s"
          % (len(data), source_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
