#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse sent after
missing a 9 AM call. Deterministic: the same confession on
every run.

Drafting notes (judged believable first, then funny, then tight):
  - No alarm clock, no traffic, no oversleeping: the failure is
    preparation so complete it felt like attendance.
  - Everyone has rehearsed an update in the shower; the sting
    is realising the rehearsal quietly counted as the meeting.
  - One sendable line, punch inside it, no backstory bolted
    on — a real person could have lived exactly this morning.
"""

import os

LINE = (
    "Sorry \u2014 I rehearsed my update in the shower, nailed it, "
    "and apparently considered the 9 a.m. call handled."
)

MAX_CHARACTERS = 120
EXPECTED_CHARACTERS = 106


def main() -> None:
    assert len(LINE) == EXPECTED_CHARACTERS, len(LINE)
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    print(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
