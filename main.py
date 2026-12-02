#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry (Account B).

Writes a one-line slogan for make.fun to entry.txt.
Stdlib only; deterministic output.
"""

import os
import sys

# The slogan: three beats, then the brand — short, rhythmic, repeatable.
# 6 words, 42 chars.
LINE = "Build. Compete. Get paid. That's make.fun."

MAX_CHARS = 140


def main() -> int:
    line = LINE.strip()

    # Verify step: the gate is 1-140 chars, a single line.
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "make.fun" not in line:
        raise SystemExit("slogan must name make.fun")

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"wrote {path}: {len(line)} chars, {len(line.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
