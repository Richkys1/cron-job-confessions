# SPDX-License-Identifier: MIT
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt. Standard library only.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
MAX_CHARS = 140

LINE = (
    "Sorry, I gave 'monthly' five stars \u2014 cron read ***** as "
    "'every minute,' so enjoy the 1,439 encores nobody requested."
)


def validate(line: str) -> None:
    """Fail loudly if the confession breaks the one-line rules."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read back so a truncated or mangled write cannot pass silently.
    written = OUTPUT_FILE.read_text(encoding="utf-8")
    if written != LINE:
        raise OSError(f"wrote {len(written)} chars, expected {len(LINE)}")


if __name__ == "__main__":
    main()
