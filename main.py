"""Write the one-line entry to /output/entry.txt (standard library only)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from line import LINE, MAX_CHARS, validate

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    entry = validate(LINE)
    # Gate re-check at write time: single line within the character cap,
    # so a future edit to LINE fails loudly instead of shipping invalid.
    assert len(entry) <= MAX_CHARS and entry == entry.strip()
    assert "\n" not in entry  # one line only, per the bounty gate
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
