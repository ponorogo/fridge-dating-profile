"""Your Fridge Writes Your Dating Profile — one-line entry.

The fridge pitches its owner in earnest from what lives inside it:
batteries and superglue beside a slice of Mom's 2019 birthday cake.
The triad sets up blackouts and breakage, then twists to the day the
reader dumps him — the cake has been waiting for exactly that.
"""

import os

ENTRY = (
    "Date him: batteries, superglue, and a slice of Mom's 2019 birthday "
    "cake live in me, set for blackouts, breakage, and the day you dump him."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
