#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction - make.fun entry (program/v1).

Writes one line naming the day the world ends, with a short funny
reason, to /output/entry.txt, the artifact the house gate scores:
UTF-8 text, 1-200 characters, not only whitespace. The line is fixed,
so both graded runs produce byte-identical output.
"""

import os

TEXT = "The world ends on Friday, February 29, 2036, when the leap-year bug finally eats the calendar and time itself files for bankruptcy."


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # line fails loudly here instead of scoring 0 in the sandbox.
    text = TEXT
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"text is {len(text)} chars, gate needs 1-200")
    if not text.strip():
        raise SystemExit("text is only whitespace, gate needs real text")
    if "\n" in text:
        raise SystemExit("gate needs one line, text has a newline")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
