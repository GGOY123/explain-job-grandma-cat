#!/usr/bin/env python3
"""Write the Explain Your Job to Grandma entry line to the output.

The line is one English sentence of 18 words (116 characters),
inside the competition gate of 1 to 200 UTF-8 characters and the
judge limit of at most 25 words. The program validates the line
before writing so the entry can never leave the format, and writes
it byte for byte on every run.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Grandma, I'm a machine-learning engineer: after ten thousand "
    "cat photos, my computer still calls your handbag a cat."
)
CHAR_LIMIT = 200
WORD_LIMIT = 25


def resolve_output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def validate(entry: str) -> None:
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > CHAR_LIMIT:
        raise ValueError("entry exceeds the character gate")
    if len(entry.split()) > WORD_LIMIT:
        raise ValueError("entry exceeds the word limit")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    output_dir = resolve_output_directory()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
