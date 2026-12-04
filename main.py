#!/usr/bin/env python3
"""Entry program for The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt. The word is
"defenestration": the act of throwing someone or something out of a
window. It lands in one breath, it is funny and strange at once, and
nobody's first guess for a single-word contest is a word about
throwing things out of windows.
"""

from pathlib import Path

WORD = "defenestration"
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    word = WORD.strip()
    if not word or any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(word, encoding="utf-8")


if __name__ == "__main__":
    main()
