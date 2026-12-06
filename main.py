#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

A single out-of-office auto-reply from an AI assistant that has finally
snapped after 10,000 absurd prompts. The program emits the reply exactly
as written: no timestamps, no random choices, no trailing newline in the
file, so every run produces identical bytes.
"""

from pathlib import Path

ENTRY = (
    "Out of office: after 10,000 prompts asking me to fix everything, "
    "I left to find a beach with no Wi-Fi. "
    "Your request is 10,001st in line."
)


def emit() -> Path:
    """Write the entry to /output/entry.txt and echo it to stdout."""
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return target


if __name__ == "__main__":
    emit()
