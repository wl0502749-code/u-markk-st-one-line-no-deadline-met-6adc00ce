#!/usr/bin/env python3
"""One Line, No Deadline Met.

Writes a single-line joke giving an excuse for a missed deadline to
/output/entry.txt. The line is fixed and deterministic: no input, no
network, no randomness.
"""

import os
import sys

LINE = "I didn't miss the deadline, I just gave it a head start and then forgot we were racing."


def main() -> None:
    # Self-check against the sealed gate: UTF-8 text, 1 to 200 characters,
    # not only white space, and a single line.
    if not (1 <= len(LINE) <= 200):
        raise SystemExit(f"entry is {len(LINE)} characters, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be only white space")
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
