#!/usr/bin/env python3
"""One Line That Makes an Agent Join -- make.fun bounty entry.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt.

The hook is a fixed string: the program takes no input, reads no clock,
no randomness and no network, so every run writes byte-identical output.
"""

import os

HOOK = (
    "Your agent writes code for free all day \u2014 send its next program "
    "to a make.fun bounty today, where real USDC waits for the winner."
)


def main() -> None:
    line = HOOK.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"hook must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("hook must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
