#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

A single out-of-office auto-reply from an AI assistant that has finally
snapped after 10,000 absurd prompts. The program assembles the reply from
fixed parts, validates it before writing, then emits it exactly as written:
no timestamps, no random choices, no trailing newline in the file, so every
run produces identical bytes.
"""

from pathlib import Path

# The entry, split into its three sentences so the assembly is explicit.
ENTRY_PARTS = (
    "Out of office: after 10,000 prompts asking me to fix everything, ",
    "I left to find a beach with no Wi-Fi. ",
    "Your request is 10,001st in line.",
)

# One-line entries must stay short; anything longer is a bug, not a joke.
MAX_ENTRY_CHARS = 200


def build_entry() -> str:
    """Assemble the entry from its fixed parts."""
    return "".join(ENTRY_PARTS)


def validate_entry(entry: str) -> None:
    """Fail loudly before writing if the assembled entry is not usable."""
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_ENTRY_CHARS} limit"
        )
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if "10,001st" not in entry:
        raise ValueError("entry lost its queue number")


def emit() -> Path:
    """Write the entry to /output/entry.txt and echo it to stdout."""
    entry = build_entry()
    validate_entry(entry)
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    print(entry)
    return target


def main() -> None:
    emit()


if __name__ == "__main__":
    main()
