#!/usr/bin/env python3
"""The One Percent Excuse - make.fun bounty entry.

Deterministic, stdlib-only. Writes exactly one line - the excuse a laptop
gives as it dies at one percent battery - to /output/entry.txt.
"""

import os

LINE = "I've been sitting at one percent for twenty minutes - I wasn't dying, I was holding out for applause."

def main():
    os.makedirs("/output", exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert "\n" not in text, "must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
