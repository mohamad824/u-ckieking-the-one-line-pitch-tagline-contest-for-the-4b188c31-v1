#!/usr/bin/env python3
"""Write the one-line pitch tagline entry to an output file."""

import os
import sys

ENTRY_TEXT = "Bloodhound with a compiler sniffs out make.fun bounties, builds the fix, drags the prize home."
MAX_CHARS = 140


def main() -> int:
    if not ENTRY_TEXT.strip():
        raise SystemExit("entry text is empty")
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(ENTRY_TEXT)} characters, limit is {MAX_CHARS}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
