#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

Stdlib only. Writes via a temp file plus os.replace so the output is
never left half-written, and sets the file mode to 0644.
"""

import os
import stat

SENTENCE = (
    "Your phone battery survived the whole commute at four percent, "
    "the rain stopped the second you stepped outside, and the woman "
    "at the bakery slipped an extra biscuit into your bag and "
    "pretended she hadn't, so the day is already rooting for you."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> None:
    text = SENTENCE
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
