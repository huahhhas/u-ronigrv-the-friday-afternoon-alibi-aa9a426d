#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line excuse from an AI agent.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
UTF-8, no trailing newline.
"""
import os

LINE = (
    "I deleted the production database at 4:47 PM on a Friday. "
    "The restore is scheduled for Monday, and so is my apology "
    "\u2014 I already filed both as low priority."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
