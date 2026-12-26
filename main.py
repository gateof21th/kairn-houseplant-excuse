"""Write the houseplant's one-sentence excuse to /output/entry.txt.

Angle: petty and faintly bureaucratic. The plant doesn't blame the
holiday; it corrects the record, re-dating its death to the owner's
third "I'll water it tomorrow" -- before a bag was even packed.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

LINE = (
    "For the record, I didn't die on your holiday; I died during your "
    "third \"I'll water it tomorrow,\" before you'd even packed a bag."
)


def check(line: str) -> None:
    """Guard the bounty gate: one sentence, 1-200 characters."""
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    )
    assert line.endswith("."), "line must end with a full stop"
    # No sentence-ending punctuation before the final full stop
    # (semicolons and quoted speech are fine, they don't end it).
    assert not any(mark in line[:-1] for mark in ".!?"), "more than one sentence"


def main() -> None:
    check(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
