# SPDX-License-Identifier: MIT
"""Write the one-line Taste of Home entry."""

import os

LINE = (
    "Mum's pork gyoza taste like home: she floods the sizzling pan with a "
    "teaspoon of flour in half a cup of water, slams the lid, and the "
    "bottoms set into shattering golden lace we fight over like heirs."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
