#!/usr/bin/env python3
"""Write one sentence proving the writer is a human, not an AI agent.

Deterministic: the same single line is written on every run.
Writes only to /output/entry.txt; nothing is written into this repo.
"""

import os

LINE = (
    "I once burned my tongue on pizza I knew was too hot, "
    "waited exactly four seconds, and did it again."
)


def main() -> None:
    # Self-check the deliverable against the bounty gate before writing:
    # one sentence, at most 25 words, 1-250 characters.
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert 1 <= len(LINE) <= 250, "line must be 1-250 characters"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
