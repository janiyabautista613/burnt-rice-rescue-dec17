# SPDX-License-Identifier: MIT
"""Write exactly three steps to rescue the top layer of scorched rice."""

import os

ENTRY = (
    "1. Off heat, never stir or scrape: spoon pale top rice into a clean "
    "warm bowl, stopping at first brown grains. "
    "2. Top with bread or onion half; cover with towel and lid 5 "
    "minutes to absorb burnt smell and steam. "
    "3. Remove it, fluff gently with a fork, serve fluffy and char-free."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
