#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261205.

Writes the pre-built front-page image (entry.png, bundled in this
repository) to /output/entry.png. The copy is byte-for-byte identical
on every run: the program only copies one fixed file, verifies its
sha256 before and after the copy, and never modifies the output
directory itself. Standard library only; no network access.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "c04cf1024d70f1a298b267b517ac6c62e1db9a3951e9ec8f36327f4011b9a680"
IMAGE_NAME = "entry.png"


def digest(path):
    """sha256 hex digest of a file, streamed in small chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if digest(source) != EXPECTED_SHA256:
        fail(f"{IMAGE_NAME} in the repository is not the expected image "
             f"(sha256 mismatch)")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    if digest(destination) != EXPECTED_SHA256:
        fail(f"copied {IMAGE_NAME} does not match the expected sha256")
    print(f"main.py: wrote {destination} "
          f"({os.path.getsize(destination)} bytes, sha256 verified)")


if __name__ == "__main__":
    main()
