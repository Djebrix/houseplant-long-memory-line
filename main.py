#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes a single line: the note a neglected houseplant leaves for the
person who forgot to water it. Stdlib only, deterministic.
"""

import os

LINE = (
    "No rush \u2014 my leaves have simply learned to droop a little lower "
    "each day, so you can tell at a glance exactly how long it's been."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
