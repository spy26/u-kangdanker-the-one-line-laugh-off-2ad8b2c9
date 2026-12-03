#!/usr/bin/env python3
"""The One-Line Laugh-Off — one-line competition entry.

Entry (V3, 104 chars): the funeral home's loyalty card meets
the subscription you can never cancel.
"""
import os

ENTRY = "The funeral home gave me a loyalty card, which is how I learned dying has a subscription I can't cancel."

# Gate from RULES.txt: entry must be 1-200 characters, exactly one line.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside gate 1-200"
assert "\n" not in ENTRY, "entry must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

