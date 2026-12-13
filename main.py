#!/usr/bin/env python3
"""Write a one-line review of being human."""

import os

LINE = (
    "Millions of years of evolution gave me fight-or-flight, and I waste "
    "it panicking over emails that say 'per my last email': 2/5 stars."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
