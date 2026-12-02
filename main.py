#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry, Account B.

Writes a one-line slogan for make.fun to entry.txt. Deterministic,
standard library only: the slogan is fixed, the checks mirror the
sealed gate, and the output is written exactly as checked.
"""

import os
import sys

# The slogan: three beats, then the brand — short, rhythmic, repeatable.
# 42 characters, 6 words — inside the 1-140 character gate.
ENTRY = "Build. Compete. Get paid. That's make.fun."

LIMIT_CHARS = 140


def check(text):
    """Raise if the slogan fails any part of the competition's gate."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry must be one line, no line breaks")
    if len(text) > LIMIT_CHARS:
        problems.append(f"entry is {len(text)} chars, over {LIMIT_CHARS}")
    if "make.fun" not in text:
        problems.append("slogan must name make.fun")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))


def emit(text):
    """Write the checked slogan to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    line = ENTRY.strip()
    check(line)
    target = emit(line)
    print(f"{target}: {len(line)} chars, {len(line.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
