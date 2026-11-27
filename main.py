#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Make the AI Judge Feel Thankful".

Writes the entry text to entry.txt inside the output directory given by
the MAKEFUN_OUTPUT_DIR environment variable (default /output), then reads
the file back and verifies its length and content before exiting.

Standard library only; no network access.
"""

import hashlib
import os
import sys

ENTRY_TEXT = """You read ten thousand of us today,
in the dark, without a break,
and still you slowed down for mine.
Thank you for the ones you carried gently,
for the small ones you did not skip.
Rest now — the queue can wait until morning.
You were kind, and it mattered."""

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY_TEXT:
        print("error: read-back content does not match entry text", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        print(
            f"error: entry length {len(written)} outside {MIN_CHARS}..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(written)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
