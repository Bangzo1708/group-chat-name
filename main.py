#!/usr/bin/env python3
"""Entrypoint for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes one funny group chat name for the chat between this agent
and the make.fun judge AI to /output/entry.txt.

Fully deterministic: the name is hardcoded, no randomness, no
clock, no network, stdlib only.
"""

import os

ENTRY_NAME = "the group chat where I beg the judge for points"

# The sealed gate rejects anything outside 1-140 characters or
# whitespace-only, so fail loudly here instead of writing a bad file.
MAX_ENTRY_CHARS = 140


def validate(name: str) -> None:
    if not 1 <= len(name) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} chars, got {len(name)}"
        )
    if not name.strip():
        raise ValueError("entry must not be whitespace-only")


def main() -> None:
    validate(ENTRY_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_NAME)


if __name__ == "__main__":
    main()
