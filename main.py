#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You.

Writes the pillow's one-sentence complaint to /output/entry.txt.
Stdlib only, no network, nothing read outside this repository.
"""

import os

# The pillow can forgive the drool and the tears; what it cannot
# forgive is the introduction. Punch word last, nothing wasted.
LINE = (
    "I catch your drool and your 2 a.m. tears, and you still "
    "introduce me to guests as 'the flat one.'"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
