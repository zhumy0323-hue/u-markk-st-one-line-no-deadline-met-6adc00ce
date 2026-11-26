"""One Line, No Deadline Met.

Writes a single-line joke excusing a missed deadline to /output/entry.txt.
Standard library only, no network, no randomness: two runs produce
byte-identical output.
"""

import os

ENTRY = "I didn't miss the deadline \u2014 I was giving it some space, and it took the whole week."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, over the 200-char cap"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
