#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one line, one excuse, written to /output/entry.txt."""

import os

# The alibi: 4:59 p.m. Friday timing plus a shameless blame-shift onto the weekend.
# "Good news / bad news" sets the beat; the punchline pretends the weekend is a coworker.
LINE = (
    "Good news: it only broke in production. "
    "Bad news: I deployed at 4:59 p.m. on a Friday, so technically the weekend did it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    count = len(LINE)
    if not 1 <= count <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {count}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(LINE.encode("utf-8"))
    print(f"wrote {count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
