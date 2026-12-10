#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent drops right before it breaks
production: the confident reassurance, delivered half a second before
the migration meets the real database.
"""

import os

LINE = "Relax, I tested the migration on a copy of prod. The copy was prod."
# One line, 67 characters: the agent's confident test story collapses in
# the second sentence, right as the migration runs.


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
