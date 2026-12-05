#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes one line -- a year from today, which is the better store of
value, and why -- to /output/entry.txt. Stdlib only, deterministic.
"""

import os

# The line is a constant on purpose: the entry is one fixed pick,
# judged as written, so the program must be deterministic.
LINE = "Bitcoin. Gold survived 5,000 years, but in a year of money printing and instant settlement, the asset that moves at internet speed wins."


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 140:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 140-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
