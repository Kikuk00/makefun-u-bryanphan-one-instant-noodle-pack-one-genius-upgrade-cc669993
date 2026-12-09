#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single original sentence describing the best real-world
upgrade for a packet of instant noodles to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Drop in a jammy six-minute egg and let its molten golden yolk "
    "swirl through the steaming broth, turning a plain packet into a "
    "silky, restaurant-rich bowl."
)

# The gate requires 1-180 characters of UTF-8 text, not only whitespace.
assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be 1-180"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.count(".") == 1, "entry must be a single sentence"


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # Write exactly the sentence, with no trailing newline, so the
    # gate counts only the entry's own characters.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
