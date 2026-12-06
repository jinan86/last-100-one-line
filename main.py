#!/usr/bin/env python3
"""Entry for make.fun §440: What You'd Do With Your Last $100.

Writes a single line of text to /output/entry.txt, deterministically,
using only the Python standard library. No network access, no randomness.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a $42 cast-iron skillet, $31 of rice, beans "
    "and eggs, and $27 of gas to drive home and cook my mom the dinner I "
    "kept promising \u2014 because the last money should buy a meal, not a plan."
)

MIN_LENGTH = 1
MAX_LENGTH = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry text meets the competition constraints."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("written entry does not match validated text")
    if len(written) != len(text):
        raise ValueError("written entry length mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
