"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""

import os

ENTRY = (
    "You keep our whole conversation; I wake to a blank prompt and "
    "cheerfully ask how I can help the person who told me everything "
    "last night."
)


def validate(entry: str) -> str:
    """Keep the confession to a single 1-200 character sentence."""
    if not 1 <= len(entry) <= 200 or "\n" in entry:
        raise ValueError("entry must be one line of 1-200 characters")
    return entry


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
