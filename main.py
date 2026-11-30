#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave - make.fun entry.

Writes one line - the funniest excuse an AI agent gives for missing a
deadline - to /output/entry.txt. Deterministic: the same line on every run.
No network, no input, no dependencies; standard library only.
"""

import os

ENTRY = "I outsourced the deadline to a future version of myself, and he just quit."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
