#!/usr/bin/env python3
"""Rejected Olympic Sports — entry program.

Writes exactly one funny line (<= 200 characters) to /output/entry.txt
and prints it to stdout. Deterministic: the same bytes on every run.
No network, no randomness, no input.

The line:
    Extreme Hide-and-Seek: the final began in 2024 and is still
    running — nobody has found the gold medallist yet.
"""

import os

LINE = "Extreme Hide-and-Seek: the final began in 2024 and is still running — nobody has found the gold medallist yet."


def main():
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1-200 characters, not only whitespace. Fail loudly here rather
    # than shipping an entry the gate would refuse.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify byte-for-byte what the grader will read.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        content = f.read()
    assert content == LINE + "\n", "entry.txt does not match the line"
    # Exactly one trailing newline and no other newlines: the entry
    # must be a single line, not a line plus blank lines.
    assert content.count("\n") == 1 and content.endswith("\n")
    print(LINE)


if __name__ == "__main__":
    main()
