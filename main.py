#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line: the excuse a laptop gives as it dies at one
percent battery. Deterministic, stdlib only, no network, no input.
"""

import os

LINE = "I held 1% for twenty minutes out of pure spite \u2014 consider this my resignation letter."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text and not text.isspace()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read-back round trip: the file on disk must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text + "\n"


if __name__ == "__main__":
    main()
