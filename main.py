#!/usr/bin/env python3
"""Generate and validate a portable, copy-paste-ready cold email formula."""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000

FORMULA = """\
SUBJECT VARIANTS (pick 1):
1. [Trigger] at [Company]
2. Quick question on [Pain], [Name]
3. [Metric] for [Company]'s [Team]

EMAIL:
Hi [Name],

Saw [Trigger] at [Company] — when [Team] hits that stage, [Pain] usually starts costing [Metric/Time].

We helped [Similar Company] cut [Pain] by [X%] in [Timeframe] without changing [Current Tool].

Worth a 2-line breakdown of how they did it, or off your radar right now?

— [Your Name]

DAY-3 BUMP (same thread):
Hi [Name], floating this once in case [Trigger] has your week packed. Happy to send the 2-line breakdown if [Pain] is a Q[X] priority — otherwise I'll close the loop.

DAY-7 BREAKUP (same thread):
Assuming [Pain] isn't a focus right now, so I'll step back. If [Trigger] shifts priorities later, reply "send" and I'll share the [Similar Company] notes."""


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("Entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} chars: {len(text)}")
    required = [
        "SUBJECT",
        "[Name]",
        "[Company]",
        "[Trigger]",
        "[Pain]",
        "DAY-3",
        "DAY-7",
    ]
    missing = [token for token in required if token not in text]
    if missing:
        raise ValueError(f"Missing required sections/placeholders: {missing}")


def main() -> int:
    validate(FORMULA)
    output_dir = OUTPUT_PATH.parent
    if output_dir.exists() and output_dir.is_dir() and os.access(output_dir, os.W_OK):
        try:
            OUTPUT_PATH.write_text(FORMULA, encoding="utf-8")
        except OSError:
            pass
    print(FORMULA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
