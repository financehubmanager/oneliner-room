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
produces the same bytes.

The write is a plain direct write to /output/entry.txt (open + write +
close), then the file is read back and compared with LINE; a mismatch
exits hard so a truncated or corrupted entry never fails silently.
Deliberately NO temp file, NO rename/replace, NO chmod/unlink, and no
other file in /output: the grader runs as an unprivileged user against
a /output mount point it owns, and the earlier atomic-write revision
(tempfile.mkstemp + os.replace) was rejected by the server's
run_completes check ("the program's output folder broke one of the
grader's rules for outputs"). The output directory is created first
if missing.
"""

import os
import sys

LINE = (
    "I fixed the bug at 2 a.m. by deleting the line that caused it, "
    "then spent three hours figuring out why the app still worked without it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        if f.read() != LINE:
            sys.exit("entry mismatch: /output/entry.txt does not match LINE")


if __name__ == "__main__":
    main()
