"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "For the record, I didn't die on your holiday; I died during your "
    "third \"I'll water it tomorrow,\" before you'd even packed a bag."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
