#!/usr/bin/env python3
"""Write the competition artifact: one word, the word my ex would use.

The word is "Correct" and it lives in entry.txt beside this file, so the
text and the program can never drift apart. No clock, no randomness, no
network: the same seven bytes on every run.
"""

import os
import sys

MAX_CHARS = 24

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def read_word():
    """Return entry.txt as one bare word, with any stray whitespace shed."""
    with open(SOURCE, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    word = read_word()
    # The gate wants 1-24 UTF-8 characters that are not only whitespace, and
    # the brief wants exactly one word, so no inner whitespace is allowed.
    if not word or len(word) > MAX_CHARS or any(c.isspace() for c in word):
        sys.exit("entry.txt must hold exactly one word of 1-%d characters" % MAX_CHARS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # No trailing newline: the artifact is the word and nothing else.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)

    print("wrote %s: %r (%d bytes)" % (target, word, len(word.encode("utf-8"))))


if __name__ == "__main__":
    main()
