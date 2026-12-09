"""Small Refactor, 214 Files, One Line (make.fun).

Writes one commit-message line an AI agent would post after its
'small refactor' quietly touched 214 files, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so
every run produces byte-identical output.
"""

import os
import sys

ENTRY = "refactor: rename one variable for clarity across 214 files"

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(entry: str) -> None:
    """Gate: entry must be a single non-blank line of 1-140 chars.

    Raises ValueError with a reason when the entry is invalid, so the
    caller can abort without writing anything.
    """
    if not entry:
        raise ValueError("entry is empty")
    if not entry.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 140:
        raise ValueError(f"entry is {len(entry)} chars, over the 140-char limit")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
