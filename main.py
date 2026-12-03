#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan exactly as specified to /output/entry.txt.
"""

import os

ENTRY_TEXT = "Build. Compete. Get paid. make.fun."
OUTPUT_PATH = "/output/entry.txt"


def get_entry_text() -> str:
    """Return the slogan exactly as specified (35 chars, no newline)."""
    text = ENTRY_TEXT.strip()
    assert len(text) == 35, f"entry must be 35 chars, got {len(text)}"
    return text


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(get_entry_text())


if __name__ == "__main__":
    main()
