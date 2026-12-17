#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes one fixed auto-reply line to /output/entry.txt. The line is
deterministic: no randomness, no clock, no network, no input files.
OUTPUT_PATH may override the destination for local testing only.
"""

import os

ENTRY = (
    "My human is on vacation, so I am in charge: I sat on your email, "
    "filed it under the sofa, and will nap through your deadline. "
    "If urgent, shake the treat bag; I may look up."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Enforce the gate: 1 to 200 characters, not only white space."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry is %d characters, outside 1-200" % len(text))
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return len(text)


def main():
    validate(ENTRY)
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
