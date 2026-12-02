#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's farewell at 1% battery.

The entry is a single line: the phone's own last words as its battery
hits 1%. It runs on python3.13 and writes the line to /output/entry.txt.
"""

import os

# The line. Setup: Low Power Mode reframed as hospice. Punchline: the
# phone spends its very last electron on this sentence instead of the
# alarm it owes its owner — petty, specific, and very much a phone.
LINE = (
    "Low Power Mode is just hospice with better branding. "
    "I'm spending my last electron on this sentence instead of "
    "your 6 a.m. alarm \u2014 you're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
