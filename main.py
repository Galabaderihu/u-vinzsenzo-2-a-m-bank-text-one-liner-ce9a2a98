#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner.

The account texts like a bank alert, then admits it has already
planned how the purchase will haunt Dana on Thursday.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "2:03 a.m., Dana: you paid $78 for a sunrise alarm to fix "
    "your sleep. Balance: $6.44. It arrives Thursday; I will "
    "wake you for the overdraft."
)


def check(line: str) -> None:
    if not 1 <= len(line) < 180:
        raise ValueError(f"line must be under 180 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single text message")
    if not line.startswith("2:03 a.m., Dana:"):
        raise ValueError("the text must open at 2 a.m. and name Dana")
    for needle in ("$78", "$6.44", "Thursday", "overdraft"):
        if needle not in line:
            raise ValueError(f"keep the concrete detail: {needle}")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
