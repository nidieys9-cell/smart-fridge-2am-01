#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat message to the entry file.

The contest asks for exactly one short sentence: what a smart fridge would
send to the family group chat after its door is opened for the fourth time
at 2 AM. The line is fixed; this program validates it, writes it as UTF-8
with no trailing newline, then reads the file back and verifies the exact
bytes before reporting success.

Why this wording works: the clipped log header states the audience,
speaker, hour, and visit count before the colon, so the premise is locked
in before any joke begins. After the colon the sentence turns visual --
"returned" implies the earlier trips, the single sock supplies the
half-awake 2 AM detail, and "re-interview" reframes the repeat opening as
questioning rather than eating. Saving "lasagna" for the final word lets
the most specific, quotable noun carry the punchline.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Family chat, fridge log, 2 AM, fourth opening: "
    "suspect returned in one sock to re-interview the lasagna."
)
MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies every contest rule."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line contains consecutive spaces")
    for char in line:
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError(f"line contains control character U+{ord(char):04X}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    payload = LINE.encode("utf-8")

    destination = Path(os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)

    written = destination.read_bytes()
    if written != payload:
        print(
            f"error: read-back mismatch at {destination} "
            f"({len(written)} bytes on disk, expected {len(payload)})",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {destination}")
    print(f"line: {LINE}")
    print(f"chars: {len(LINE)} (limit {MAX_CHARS})")
    print(f"bytes: {len(payload)} (UTF-8, no trailing newline)")
    print("verified: read-back matches exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
