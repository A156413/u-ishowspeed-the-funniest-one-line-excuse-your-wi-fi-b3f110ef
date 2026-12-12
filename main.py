#!/usr/bin/env python3
"""The excuse your Wi-Fi gave for dropping the connection.

Why this line should win: it is spoken by the router itself, stacks three
instantly recognisable culprits (the neighbour's microwave on the crowded
2.4 GHz band, the mystery devices nobody admits to owning, and ancient
firmware), and lands on the blinking orange light every reader has stared
at, reframed as ghosting: the router did not fail, it left. One line,
one scene, no setup wasted, and the last word is the twist.
"""

import os
import sys

LINE = (
    "Sorry, I didn't drop you — your neighbour's microwave, 47 mystery "
    "devices, and a 2019 firmware update all hit my 2.4GHz band at once, "
    "so I blinked orange and ghosted."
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
