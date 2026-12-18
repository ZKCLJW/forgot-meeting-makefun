#!/usr/bin/env python3
"""Write the meeting excuse to the output directory.

The competition asks for one short English sentence, at most
twenty words, that an employee could say to a boss after
forgetting an important meeting entirely.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I rehearsed this meeting so thoroughly in my head "
    "that my brain filed it under already survived."
)


def check(text):
    words = text.split()
    if not 1 <= len(words) <= 20:
        raise ValueError("excuse must stay within twenty words")
    if not 1 <= len(text) <= 150:
        raise ValueError("excuse must fit the character gate")
    if "\n" in text or text.strip() != text:
        raise ValueError("excuse must be one clean line")
    if not text.endswith(".") or "  " in text:
        raise ValueError("excuse must read as one tidy sentence")
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    line = check(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
