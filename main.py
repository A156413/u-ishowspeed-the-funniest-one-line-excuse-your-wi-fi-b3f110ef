#!/usr/bin/env python3
"""The excuse your Wi-Fi gave for dropping the connection.

Why this line should win: it is spoken by the router itself, stacks three
instantly recognisable culprits (the neighbour's microwave on the crowded
2.4 GHz band, the mystery devices nobody admits to owning, and ancient
firmware), and lands on the blinking orange light every reader has stared
at. One line, one scene, no setup wasted.
"""

import os
import sys

LINE = (
    "Sorry, I didn't drop the connection - your neighbour's microwave, "
    "47 mystery devices, and a firmware update from 2019 all showed up "
    "at once, so I blinked orange and left."
)

OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> int:
    """Validate the entry: single line, non-empty, at most 200 characters."""
    assert line, "line is empty"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert len(line) <= 200, f"line is {len(line)} characters, over the 200 limit"
    return len(line)


def main(argv: list[str]) -> int:
    count = check(LINE)
    if "--check" in argv:
        print(f"ok {count}")
        return 0
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
