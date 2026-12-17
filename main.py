"""Burnt rice rescue in three moves: rest it, lift it, steam it."""

import os
from pathlib import Path

ENTRY = """1. Off the heat, lid on: rest 5 minutes; never stir or scrape the bottom.
2. Spoon only the pale top layer into a clean warm bowl, leaving every dark grain behind.
3. Cover with a damp cloth 2 minutes, fluff gently — steam lifts the smoke, grains stay separate."""
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
