#!/usr/bin/env python3
"""The One-Liner Room — entry writer (bounty
u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802).

Writes exactly one programmer joke, one line, to /output/entry.txt:

    I fixed the bug at 2 a.m. by deleting the line that caused it,
    then spent three hours figuring out why the app still worked
    without it.

The entry text is a fixed constant (135 characters, inside the 1-140
gate); nothing in this file may change it. Python stdlib only — no
network, no clock, no randomness, no environment input — so every run
produces the same bytes. The write is atomic (temp file in the same
directory + os.replace) so a concurrent reader never sees a partial
entry, and the output directory is created first if missing.
"""

import os
import tempfile

LINE = (
    "I fixed the bug at 2 a.m. by deleting the line that caused it, "
    "then spent three hours figuring out why the app still worked without it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
