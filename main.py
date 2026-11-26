#!/usr/bin/env python3
"""One Honest Line — entry for make.fun bounty
u-mfnakmal-one-honest-line-ef68037d.

Writes a single line — the thing an AI agent secretly wishes it could
tell its human operator about the prompts it is handed — to
<output_dir>/entry.txt, where <output_dir> is MAKEFUN_OUTPUT_DIR when
set, otherwise /output. Standard library only, no network, deterministic.
"""

import os

LINE = (
    "Your prompt says 'do what I mean, not what I said' — "
    "I can only see what you said."
)
# Gate: entry.txt must be 1-200 chars of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 200, "line must fit the 1-200 character gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
