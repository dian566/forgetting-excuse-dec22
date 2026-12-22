#!/usr/bin/env python3
"""Write the one-line excuse for forgetting to reply, for make.fun."""

import os

ENTRY = (
    "Sorry, your text landed while I was teaching my dad emojis, so he "
    "proudly sent my reply to himself twice — each time with a thumbs-up."
)


MAX_CHARS = 200  # the gate caps entry.txt at 1 to 200 characters
# The excuse must keep its scene and its twist: the dad learning emojis,
# the reply sent to himself twice, and the thumbs-up sign-off.
REQUIRED_ANCHORS = (
    "teaching my dad emojis",
    "sent my reply to himself twice",
    "thumbs-up",
)


def validate(entry: str) -> str:
    """Fail loudly if the excuse breaks the brief, instead of junk."""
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
    if not entry.endswith("."):
        raise ValueError("entry must read as one finished sentence")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
