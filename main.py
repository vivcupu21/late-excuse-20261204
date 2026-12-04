#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
$MAKEFUN_OUTPUT_DIR/entry.txt (the harness program/v1 output file).

Standard library only. No network, no randomness, no file reads besides
the output directory environment variable: the output is fully
deterministic, so repeated runs produce byte-identical files.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my GPS sent me through a stranger's wedding, "
    "and I spent eleven minutes as their legally binding best man."
)


def main() -> None:
    # Self-check the competition gate: 1-199 characters, not only whitespace.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 199, f"excuse is {len(text)} chars, gate is 1-199"
    assert text and not text.isspace()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
