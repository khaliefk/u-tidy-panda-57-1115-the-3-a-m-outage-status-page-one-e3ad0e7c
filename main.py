#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one calm, funny, sharp status sentence (138 characters) to
/output/entry.txt, falling back to output/entry.txt when /output is
not writable.
"""

import os

ENTRY = (
    "Production's down at 3 A.M.; we're awake so you don't have to be, "
    "data safe, and the only ETA we'll invent is the next update: 15 minutes."
)


def validate_entry(entry: str) -> None:
    """Enforce the gate: 1-140 chars, one line, not whitespace only."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(path: str) -> str:
    """Write ENTRY as UTF-8 to path, creating its parent directory."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return path


def main() -> None:
    validate_entry(ENTRY)
    try:
        path = write_entry("/output/entry.txt")
    except OSError:
        path = write_entry("output/entry.txt")
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
