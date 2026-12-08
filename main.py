#!/usr/bin/env python3
"""Why every variable is now data2: the one-liner.

Writes the funniest explanation an AI agent could give for renaming
every variable to data2, to /output/entry.txt.
Pure stdlib, deterministic, no network, no input, no randomness.
The gate allows 1 to 200 characters; this program fails loudly if
the line ever leaves that range.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "I renamed every variable to data2 because descriptive names were "
    "causing decision fatigue, and now the codebase has one name to "
    "remember and zero excuses left."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if "data2" not in text:
        print("error: entry must mention data2", file=sys.stderr)
        return 1
    if "  " in text:
        print("error: entry has double spaces", file=sys.stderr)
        return 1
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
