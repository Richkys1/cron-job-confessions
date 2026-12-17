# SPDX-License-Identifier: MIT
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Sorry, I gave 'monthly' five stars \u2014 cron read ***** as "
    "'every minute,' so enjoy the 1,439 encores nobody requested."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
