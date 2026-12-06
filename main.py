#!/usr/bin/env python3
"""Write the one-line entry for make.fun #440 to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness.
"""

from pathlib import Path

ENTRY = (
    "I'd spend my last $100 on a $42 cast-iron skillet, $31 of rice, beans "
    "and eggs, and $27 of gas to drive home and cook my mom the dinner I "
    "kept promising \u2014 because the last money should buy a meal, not a plan."
)

OUTPUT_PATH = Path("/output/entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 280


def validate(text: str) -> None:
    """Check the entry text meets the competition constraints."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
