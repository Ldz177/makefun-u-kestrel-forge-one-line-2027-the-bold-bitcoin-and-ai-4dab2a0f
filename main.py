#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, falsifiable prediction to /output/entry.txt.
"""

import os

ENTRY = "In 2027, an autonomous AI agent will make the first $1 billion single on-chain Bitcoin purchase ever executed without a human signature."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
