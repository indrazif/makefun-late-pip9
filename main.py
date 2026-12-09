#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — the funniest believable excuse for
arriving late, one sentence under 140 characters.

Writes the line to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 139  # "under 140 characters"

# Believable setup, honourable-sounding reason, the time reveal is the punch.
LINE = (
    "A stranger asked me to watch her bag for two minutes, "
    "and I'm a man of my word, so that was forty minutes ago."
)


MUST_HAVE = ("two minutes", "forty minutes ago")


def main() -> None:
    missing = [p for p in MUST_HAVE if p not in LINE]
    if missing:
        sys.exit(f"line lost its setup or punch: {missing}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.exit("entry must be exactly one sentence")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
