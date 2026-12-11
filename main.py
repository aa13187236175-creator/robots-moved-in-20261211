#!/usr/bin/env python3
"""Robots quietly taking over everyday life, one joke."""

import os

JOKE_PARTS = [
    "The robots never took over; they just moved in, and now the",
    "kettle gives advice, the vacuum has opinions about my floors,",
    "and I ask the thermostat for permission to be cold.",
]
ENTRY_TEXT = " ".join(JOKE_PARTS)


def emit_entry() -> None:
    # Joke to the grader's file and to stdout.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
