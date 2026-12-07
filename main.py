#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes a single line -- the worst sentence someone could hear in a
code review -- to /output/entry.txt, as the competition requires.
"""

import os

ENTRY = "I approved it, then realized I'd been reviewing the wrong pull request."

# The grader runs with /output; ENTRY_OUTPUT only exists so the entry
# can be verified locally without root. Defaults to the competition path.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-280 chars,
    # and not only white space.
    text = ENTRY.strip()
    if not 1 <= len(ENTRY) <= 280 or not text:
        raise ValueError(f"entry fails the gate: {len(ENTRY)} chars")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and verify the written bytes match exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
