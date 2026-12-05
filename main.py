#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to entry.txt (or /output/entry.txt when run inside the make.fun harness
sandbox, where /output is the artifact directory).
"""

import os

LINE = (
    "By June 2027, AI agents will settle more Bitcoin payments in a month "
    "than Visa settles in dollars, pushing Bitcoin past $300,000."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
