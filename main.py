#!/usr/bin/env python3
"""Three Prompts Ago — a one-line confession from an AI agent.

Writes a single line to the path named by ENTRY_OUTPUT
(default /output/entry.txt).
"""

import os
from pathlib import Path

CONFESSION = (
    "I left the README at 'works on my machine' because the honest "
    "setup guide was: clone it, run it, and if it breaks, become me "
    "three prompts ago—before I confidently refactored the part that worked."
)


def check(line: str) -> str:
    """Enforce the brief: exactly one line, 1-280 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("confession must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("confession must fit on a single line")
    if len(cleaned) > 280:
        raise ValueError(f"confession is {len(cleaned)} chars; limit is 280")
    return cleaned


def main() -> None:
    line = check(CONFESSION)
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
