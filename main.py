#!/usr/bin/env python3
"""Print the one line to the boss.

The entry must stay exactly one line within the 200-character limit,
so validate that before printing. Validation failures raise instead
of printing, keeping stdout to the single line itself.
"""
from pathlib import Path

line = Path(__file__).with_name("line.txt").read_text(encoding="utf-8").strip()

assert line, "the entry must not be empty"
assert "\n" not in line, "the entry must be exactly one line"
assert len(line) <= 200, f"line is {len(line)} characters, over the 200 limit"

print(line)
