#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single original one-liner about being lazy to /output/entry.txt.
Stdlib only. The line is 92 characters, well under the 200-character cap.
"""

import os

LINE = "I bought a standing desk, then paid someone to stand at it while I watched from the couch."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # One line, one joke, no trailing blank lines: the gate counts characters.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
