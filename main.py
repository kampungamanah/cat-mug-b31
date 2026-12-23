#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Entrypoint (stdlib only): copies the committed artwork.png — a square
cartoon scene of a large orange tabby sitting bolt upright beside a
tipped coffee mug, eyes sliding away, coffee paw prints leading from
the spill to the cat — to the output directory as entry.png.
The grader's stdlib python has no Pillow, so rendering happened
offline; this script only validates and emits the artwork.
"""
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def load_artwork():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "artwork.png")
    with open(path, "rb") as fh:
        return fh.read()


def validate(data):
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork.png is {len(data)} bytes, over 1 MiB")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork.png is not a PNG (bad signature)")
    # IHDR is the first chunk: 8-byte signature, 4-byte length, b"IHDR",
    # then width and height as big-endian uint32.
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("artwork.png missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"unexpected size {(width, height)}")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise OSError(f"{out_dir} not writable")
    except OSError:
        # Fallback for local runs where /output is unavailable.
        out_dir = os.path.join(".", "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    data = load_artwork()
    validate(data)
    dest = output_path()
    with open(dest, "wb") as fh:
        fh.write(data)
    print(f"wrote {dest} (1024, 1024) {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
