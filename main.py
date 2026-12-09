#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one entry to /output/entry.txt: at most one sentence of context,
then a single line of direct speech a person said out loud to a room and
immediately regretted. Standard library only, no network.
"""

import os

ENTRY = (
    "My first week, the new hire stood up to say hello. "
    '"Oh \u2014 um, we had one of you before. She quit on day three."'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
