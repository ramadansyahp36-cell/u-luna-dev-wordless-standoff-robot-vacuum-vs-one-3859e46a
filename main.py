#!/usr/bin/env python3
"""Wordless standoff: robot vacuum vs. one stubborn sock.

The picture (entry.png, 1024x1024, no text anywhere) was generated from
a prompt written for this bounty: a cowboy-hatted round robot vacuum in
a western high-noon duel with one smug upright striped sock on a
living-room rug, lint tumbleweed between them, long shadows.
This program copies that picture to /output/entry.png (gate: whole PNG,
at most 1 MiB, 1024x1024), or to a path given as the first argument.
Offline and deterministic, standard library only.
"""

import hashlib
import os
import shutil
import sys

MAX_BYTES = 1048576


def main(argv):
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    with open(source, "rb") as fh:
        payload = fh.read()
    if not payload.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG")
    width = int.from_bytes(payload[16:20], "big")
    height = int.from_bytes(payload[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, gate is 1024x1024")
    if len(payload) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(payload)} bytes, gate is {MAX_BYTES}")
    target = argv[1] if len(argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, target)
    with open(target, "rb") as fh:
        if fh.read() != payload:
            raise IOError("read-back mismatch")
    print(f"{len(payload)} bytes sha256={hashlib.sha256(payload).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
