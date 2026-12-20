#!/usr/bin/env python3
"""Write the alarm clock's one-line text after the fifth snooze."""

import os

ENTRY = (
    "Fifth snooze: I sent your 9am meeting a photo of you under the "
    "blanket, dodging the cold floor. Get up or I send the drool close-up."
)


MAX_CHARS = 139  # the gate accepts 1 to 139 characters
REQUIRED_ANCHORS = ("Fifth snooze", "9am meeting", "blanket", "cold floor")


def validate(entry: str) -> str:
    """Fail loudly if the text breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry wastes characters on double spaces")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
