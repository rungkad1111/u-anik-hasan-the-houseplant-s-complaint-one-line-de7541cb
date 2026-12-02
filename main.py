#!/usr/bin/env python3
"""Entry for make.fun competition:
"The Houseplant's Complaint, One Line"
(slug: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb).

Writes a single one-line complaint, voiced by a neglected houseplant,
to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3 standard library only. No network access. Deterministic:
the output is a fixed constant string, so every run produces the
exact same file.
"""

import os
import sys

# The winning line, chosen by mock-judging six candidates against the
# competition's judging criteria. Submitted verbatim — do not paraphrase,
# reword, or re-punctuate it; the grader compares the exact text.
ENTRY = "Seven days, no water. My leaves are filing for divorce and the soil has moved out."

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = ENTRY

    # Runtime validation: the competition requires 1-140 characters
    # and at most 20 words.
    if not (1 <= len(line) <= MAX_CHARS):
        print(
            f"ERROR: entry is {len(line)} characters; must be 1-{MAX_CHARS}.",
            file=sys.stderr,
        )
        return 1
    word_count = len(line.split())
    if word_count > MAX_WORDS:
        print(
            f"ERROR: entry is {word_count} words; must be at most {MAX_WORDS}.",
            file=sys.stderr,
        )
        return 1

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote {len(line)} characters ({word_count} words) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
