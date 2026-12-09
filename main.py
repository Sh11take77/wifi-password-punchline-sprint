#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun bounty entry.

Writes the entry joke to /output/entry.txt, byte for byte, every
run. Standard library only, no network. The joke lives in joke.txt
next to this file so there is a single source of truth; this program
only reads it and writes it out.
"""

from pathlib import Path

JOKE_FILE = Path(__file__).resolve().parent / "joke.txt"
OUTPUT_FILE = Path("/output/entry.txt")


def main():
    joke = JOKE_FILE.read_text(encoding="utf-8").strip()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
