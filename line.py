#!/usr/bin/env python3
"""Print the one line to the boss, and verify it fits the 200-char limit."""
from pathlib import Path

line = Path(__file__).with_name("line.txt").read_text(encoding="utf-8").strip()

assert "\n" not in line, "the entry must be exactly one line"
assert len(line) <= 200, f"line is {len(line)} characters, over the 200 limit"

print(line)
print(f"({len(line)}/200 characters)")
