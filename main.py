#!/usr/bin/env python3
"""Funniest Error Message for Real Life — make.fun entry.

Writes one original, single-sentence error message (at most 25 words)
to the grader output directory and prints it to stdout.
"""

import os
import sys

ENTRY = (
    "Error ERR_SOCK_404: Left sock not found; "
    "the dryer denies ever receiving it and has retained counsel."
)

MAX_WORDS = 25


def word_count(text):
    return len(text.split())


def check_entry(text):
    words = word_count(text)
    if words > MAX_WORDS:
        raise ValueError("entry is %d words, over the %d-word limit" % (words, MAX_WORDS))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "ERR_" not in text:
        raise ValueError("entry must include a realistic error code")
    return words


def main():
    words = check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print("words: %d (limit %d)" % (words, MAX_WORDS), file=sys.stderr)
    print("wrote: %s" % out_path, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
