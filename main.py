"""Funniest forecast for a city that isn't.

Writes one line (110 characters) to /output/entry.txt and prints it.
Pure Python standard library, no network.
"""

import os

LINE_PARTS = (
    "Nowhere City tomorrow: sunny with a 90% chance of buildings, ",
    "then scattered Tuesdays and a drizzle of Mondays.",
)
LINE = "".join(LINE_PARTS)

MAX_LEN = 120


def main():
    line = LINE
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be exactly one line"
    assert 1 <= len(line) <= MAX_LEN, "line must be 1 to 120 characters"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
