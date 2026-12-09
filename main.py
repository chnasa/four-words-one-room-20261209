#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (one context sentence + one quoted line of speech said
out loud in a room and instantly regretted) to /output/entry.txt.

Deterministic: no clock, no randomness, no network, no input. The output
directory is created if missing; existing files in it are left alone.
"""

import os

ENTRY = (
    'Everyone went quiet. "I take it back, I mean the ninth printer, '
    "not your third divorce, the printer said sorry first, on page "
    'forty-seven."'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
