#!/usr/bin/env python3
"""Phone at 1%: writes the final single-line entry to entry.txt."""

import os
from pathlib import Path

FINAL_EXCUSE = (
    "I survived 43 minutes of you zooming in on your ex's dog's tag "
    "at 2:14 AM hoping your number's still on it. I'm not at 1%. I'm at 17%."
)


def check_entry(line: str) -> str:
    trimmed = line.strip()
    if not trimmed:
        raise ValueError("Entry cannot be blank or whitespace-only.")
    if "\n" in trimmed or "\r" in trimmed:
        raise ValueError("Entry must contain exactly one line.")
    if len(trimmed) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(trimmed)}).")
    return trimmed


def get_output_path() -> Path:
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    base.mkdir(parents=True, exist_ok=True)
    return base / "entry.txt"


def main() -> None:
    text = check_entry(FINAL_EXCUSE)
    destination = get_output_path()
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{text}\n")
    print(f"Wrote {destination} | 1 line | {len(text)} chars")


if __name__ == "__main__":
    main()
