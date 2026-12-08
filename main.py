#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, specific sentence to /output/entry.txt.
Pure stdlib, deterministic, no network, no input, no randomness.
The gate allows 1 to 280 characters; this program fails loudly if
the sentence ever leaves that range.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280

ENTRY = (
    "You look like the kind of person who waves at dogs from the car "
    "window, and I just wanted you to know the dogs notice, and so do "
    "the rest of us."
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
    if text.count(".") + text.count("!") + text.count("?") < 1:
        print("error: entry does not read as a sentence", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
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
