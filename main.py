#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile — one-line entry.

The fridge writes the profile in earnest: the meal kit for two is the
green flag, both portions eaten standing in its light at 1 a.m. is the
red one, and the punchline reveals the fridge itself as the second
person at that dinner for two — one that does not even eat.
"""

import os
import sys

ENTRY = (
    "About him: buys meal kits for two, eats both portions standing "
    "in my light at 1 a.m., and calls it dinner for two — "
    "I'm the second one, and I don't even eat."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
