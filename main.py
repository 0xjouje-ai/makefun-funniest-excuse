#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave - make.fun entry.

Writes one line - the funniest excuse an AI agent gives for missing a
deadline - to /output/entry.txt. Deterministic: the same line on every run.
No network, no input, no dependencies; standard library only.
"""

import os

ENTRY = "I delegated it to a smarter model, which delegated it to a smarter model, which is still thinking."


def main():
    # Gate self-check: the entry must be a single non-blank line of 1-240
    # characters, so the program can never emit a gate-invalid entry.
    lines = ENTRY.splitlines()
    assert len(lines) == 1 and 1 <= len(ENTRY) <= 240 and ENTRY.strip(), (
        "entry must be one non-blank line of 1-240 characters"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
