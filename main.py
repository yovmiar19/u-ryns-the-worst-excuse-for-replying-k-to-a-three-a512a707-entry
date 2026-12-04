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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
