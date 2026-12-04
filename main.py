#!/usr/bin/env python3
"""Entry for make.fun bounty
u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707:
"The Worst Excuse for Replying k to a Three-Paragraph Message".

Writes one funny one-line excuse to /output/entry.txt.
Deterministic, no network, no input.
"""

import os

LINE = (
    "I read all three paragraphs twice, felt every word, "
    "then panicked so hard my entire vocabulary collapsed "
    "into a single letter: k"
)


def validate_line(line: str) -> None:
    """Gate self-check: the entry must be a single line of 1-280
    non-whitespace characters (the bounty gate counts characters,
    LF and CRLF variants included). Fail loudly before writing."""
    if not isinstance(line, str) or not line.strip():
        raise SystemExit("ERROR: entry line is empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("ERROR: entry must be a single line, no newlines")
    if len(line) > 280:
        raise SystemExit(
            f"ERROR: entry is {len(line)} chars, over the 280-char cap"
        )


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back verification: the written file must match the line
    # plus exactly one trailing newline, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit(
            "ERROR: read-back mismatch in /output/entry.txt "
            f"(got {len(written)} chars, expected {len(LINE) + 1})"
        )


if __name__ == "__main__":
    main()
