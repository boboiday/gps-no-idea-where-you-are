#!/usr/bin/env python3
"""Entry for the make.fun bounty "The GPS Has No Idea Where You Are".

Prints one GPS joke line to stdout and writes exactly that line to
/output/entry.txt.
"""

import os

LINE = "Relax \u2014 my satellite shows a road right here. It just happens to be a driveway, a barn, and one very surprised cow."


def main():
    if not 1 <= len(LINE) <= 200 or LINE.strip() == "" or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
