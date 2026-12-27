#!/usr/bin/env python3
"""Write the fridge's one-line complaint to the make.fun output file.

The fridge has watched the same ritual for years: hope, stare, close,
reopen, hope harder. This program preserves its verdict exactly once,
deterministically, using only the Python standard library.
"""

import os
import stat
import sys
from pathlib import Path


# The fridge speaks for itself. One line, no sequel, no respawn.
COMPLAINT = (
    "You treat my door like a slot machine: pull, stare, close, pull again, "
    "then act betrayed the cheese didn't respawn as cake."
)


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the one-line gate."""
    if not isinstance(text, str):
        raise TypeError("complaint must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("complaint must be exactly one line")
    if text != text.strip():
        raise ValueError("complaint must not have surrounding whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"complaint length {len(text)} is outside 1..280")
    if not text.isprintable():
        raise ValueError("complaint must contain only printable characters")
    return text


def output_path() -> Path:
    """Resolve $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def write_entry() -> Path:
    """Write the validated complaint plus one trailing newline."""
    line = validate(COMPLAINT)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so encoding and newline stay deterministic.
    destination.write_bytes((line + "\n").encode("utf-8"))
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


def main() -> int:
    try:
        written = write_entry()
    except (OSError, TypeError, ValueError) as error:
        print(f"fridge complaint failed: {error}", file=sys.stderr)
        return 1
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
