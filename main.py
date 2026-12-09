#!/usr/bin/env python3
"""The One-Sentence Debugging Rule - make.fun entry.

Writes one debugging rule (a single sentence, at most 200 characters)
to /output/entry.txt. Deterministic: no network, no randomness, no clock.
"""

import os

RULE = "When a call returns success but nothing changed, read the result back and prove the write actually landed before you trust the green status."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
