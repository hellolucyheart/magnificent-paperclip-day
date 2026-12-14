"""Magnificent Paperclip Day — a tiny holiday for today.

Writes the one-line holiday (name plus how to celebrate it) to
/output/entry.txt, as the bounty gate requires: UTF-8 text of
1 to 140 characters.
"""

import os

HOLIDAY_NAME = "Magnificent Paperclip Day"
CELEBRATION = (
    "bend a paperclip into a tiny trophy for today's smallest victory "
    "and give a ten-second acceptance speech"
)
ENTRY = f"{HOLIDAY_NAME}: {CELEBRATION}."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: one line, 1-140 characters, single spaces throughout.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and "  " not in ENTRY
    assert ENTRY == ENTRY.strip()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
