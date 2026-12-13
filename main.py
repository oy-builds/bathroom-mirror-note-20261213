#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, love — I left you the last of the hot water and the good mug. "
    "Before coffee, that's basically a love letter. x"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
