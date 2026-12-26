#!/usr/bin/env python3
"""Battery at 12 Percent: the funniest one-line excuse."""
import os

LINE = "I was saving that 12% for an emergency \u2014 you spent it zooming in on your ex's new profile picture."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
