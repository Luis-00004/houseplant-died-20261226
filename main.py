#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse — Luis make.fun entry.

Writes the locked one-sentence excuse to /output/entry.txt as UTF-8.
Deterministic, no network.
"""
import os

LINE = (
    "In my will I leave you the watering can, this dry soil, "
    "and the Sunday you promised to return three Sundays ago."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
