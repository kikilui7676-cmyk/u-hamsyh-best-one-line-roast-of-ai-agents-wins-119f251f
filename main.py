#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun program/v1 harness contract:
one UTF-8 text, 1-160 characters, no second sentence).
"""

import os
import sys

LINE = "It's not AGI, it's a to-do list that charges rent."


def main() -> int:
    # Self-check the gate before writing: 1-160 chars, one sentence, not blank.
    text = LINE.strip()
    if not text or len(LINE) + 1 > 160 or text.count(".") > 1:
        print("entry line fails the 160-char / single-sentence gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
