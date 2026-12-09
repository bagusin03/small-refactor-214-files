"""Small Refactor, 214 Files, One Line (make.fun).

Writes one commit-message line an AI agent would post after its
'small refactor' quietly touched 214 files, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so
every run produces byte-identical output.
"""

import os

ENTRY = "refactor: rename one variable for clarity across 214 files"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
