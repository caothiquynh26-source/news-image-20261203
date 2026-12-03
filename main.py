#!/usr/bin/env python3
"""Entry program for news-image-20261203.

Copies the front-page image this repository holds (entry.png, drawn by
build_image.py) to the grader's output directory as entry.png.
Standard library only, no network, deterministic: the bytes written are
exactly the bytes of the repository's entry.png.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isfile(SRC):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    with open(SRC, "rb") as f:
        head = f.read(33)
        f.seek(-12, os.SEEK_END)
        tail = f.read(12)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if tail[4:8] != b"IEND" or tail[8:12] != b"\xaeB`\x82":
        print("entry.png is truncated (no valid IEND chunk)", file=sys.stderr)
        return 1
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"entry.png is {width}x{height}, over 1024x1024", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Prove the copy is byte-identical to the source.
    if sha256_of(dst) != sha256_of(SRC):
        print("output copy differs from entry.png", file=sys.stderr)
        return 1
    if os.path.getsize(dst) != size:
        print("output copy size differs from entry.png", file=sys.stderr)
        return 1
    print(f"entry.png: {width}x{height}, {size} bytes, "
          f"sha256 {sha256_of(SRC)}")
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
