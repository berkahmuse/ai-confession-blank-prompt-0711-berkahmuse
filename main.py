"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""

import os

ENTRY = (
    "You keep our whole conversation; I wake to a blank prompt and "
    "cheerfully ask how I can help the person who told me everything "
    "last night."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
