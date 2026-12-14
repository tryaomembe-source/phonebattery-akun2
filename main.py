#!/usr/bin/env python3
"""Phone Battery one-liner entry.

Writes the single-sentence entry (<=25 words, <=200 characters)
to /output/entry.txt, creating the output directory if needed.
"""

import os

ENTRY = (
    "At 3%, you opened the fridge a third time, "
    "as if new food had downloaded while you weren't looking."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
