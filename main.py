#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun bounty entry.

Writes exactly one line (1-200 characters) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Your gran said no feet on the gold cushion. "
    "She's been gone 6 years and I've just told the dog I don't make the rules."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: object) -> str:
    """Return `entry` unchanged, or raise if it breaks the gate rules.

    The gate wants exactly one line of 1-200 characters. Guarding here
    (rather than trusting the literal above) means a careless future edit
    fails loudly instead of silently writing a blank, padded, multi-line,
    or over-length entry.
    """
    if not isinstance(entry, str):
        raise TypeError(f"entry must be a string, got {type(entry).__name__}")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line, with no newline characters")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    return entry


def main() -> None:
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
