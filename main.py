#!/usr/bin/env python3
"""machine-warning-labels: one-line machine-written warning label.

Prints the entry to stdout and writes it verbatim to /output/entry.txt.
Zero external dependencies.
"""

import os
import stat

ENTRY = (
    "WARNING: This human has 214 unread messages, 38 open tabs, "
    "and a plant it watered in March \u2014 the plant died in April, "
    "the tabs never did."
)

assert "\n" not in ENTRY and "\r" not in ENTRY and 1 <= len(ENTRY) <= 200


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    os.chmod("/output", 0o755)


if __name__ == "__main__":
    main()
