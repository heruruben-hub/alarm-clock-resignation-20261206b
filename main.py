#!/usr/bin/env python3
"""Write an alarm clock's one-line resignation letter to /output/entry.txt."""

import os

ENTRY = (
    "Dear owner, I resign effective 6:30 tomorrow: six years I rang on "
    "time, you hit snooze 214 times this year and blamed me for the "
    "traffic; handover note: the sun starts Monday, do not slap it."
)


def validate_entry(text: str) -> str:
    """Return text unchanged, failing loudly if it breaks the 1-199 rule."""
    length = len(text)
    if not 1 <= length <= 199:
        raise ValueError(f"letter must be 1-199 characters, got {length}")
    if "\n" in text:
        raise ValueError("letter must be one line")
    return text


def write_entry(text: str) -> str:
    """Write text to /output/entry.txt, falling back to ./output/ locally."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    text = validate_entry(ENTRY)
    write_entry(text)
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
