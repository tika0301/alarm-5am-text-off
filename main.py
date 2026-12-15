#!/usr/bin/env python3
"""One-liner entry: the text an alarm clock sends its owner at 5 a.m.

The joke: last night's owner set the alarm full of confidence; this
morning's owner is a stranger to that person. No snooze-button material.
"""

from pathlib import Path

LINE = (
    "It's 5 a.m.: last night you set me with the confidence "
    "of someone who had never met you."
)
OUTPUT_PATH = Path("/output/entry.txt")


def emit() -> None:
    """Print the line and best-effort write it where the harness reads."""
    assert LINE.endswith(".") and "\n" not in LINE
    print(LINE)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    emit()
