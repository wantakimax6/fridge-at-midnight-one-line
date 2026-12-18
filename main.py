#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Fridge at Midnight".

The gate accepts UTF-8 text of 1 to 280 characters, not only white
space, and the judge compares one-sentence lines about opening the
fridge at midnight two at a time. This program validates its single
sentence against those rules and writes it, deterministically, to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to /output, where
the grader collects it).
"""

import os
import sys

# One sentence, built for the exact scene: the fridge holds only
# ingredients at midnight, so the hoped-for snack turns into work
# that still has to be cooked and seasoned.
LINE = (
    "At midnight, opening the fridge to raw eggs, uncooked rice, and "
    "three sauces is unwrapping a present and finding homework that "
    "needs seasoning."
)

MAX_CHARACTERS = 280


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARACTERS} limit"
        )
    # Exactly one sentence: a single terminal full stop, at the end.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a full stop")
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return line


def output_path() -> str:
    """Where the grader expects the artifact, never inside the repo."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
