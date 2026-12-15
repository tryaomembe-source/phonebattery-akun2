#!/usr/bin/env python3
"""Phone Battery one-liner entry.

Writes the single-sentence entry (<=25 words, <=200 characters)
to /output/entry.txt, creating the output directory if needed.

Victim and tool at once: the dying flashlight was spent hunting its
own charger, already plugged in beside the owner. One visual moment,
one personal grievance, verdict in the final two words: beside you.
"""

import os

ENTRY = (
    "I'm at 3% because you used my flashlight to find my charger, "
    "already plugged in beside you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
