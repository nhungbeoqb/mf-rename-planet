#!/usr/bin/env python3
"""Rename the Planet — one line: Mars becomes "The Anxious Parent".

Why this line: Mars's only two moons are literally named Phobos (Fear)
and Deimos (Panic). No other planet's moons hand you a parenting joke
for free — the why earns the name and fits no other planet.
"""
import os
from pathlib import Path

LINE = (
    'Mars is now "The Anxious Parent" \u2014 it named its only two moons '
    "Fear and Panic, then spent 4.5 billion years worrying about them."
)


def main() -> None:
    candidates = [
        Path(os.environ.get("ENTRY_OUT", "/output/entry.txt")),
        Path("/tmp/rename-planet/entry.txt"),
    ]
    last_error = None
    for out in candidates:
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError as exc:  # e.g. /output missing locally
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
