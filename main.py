#!/usr/bin/env python3
"""One-line slogan entry for the make.fun bounty
"One-Line Slogan for make.fun — Best Line Wins $2".

Writes a single slogan line to /output/entry.txt.
Standard library only; no network, no input files, no secrets.
"""

import os

SLOGAN = "Build. Compete. Get paid. make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
