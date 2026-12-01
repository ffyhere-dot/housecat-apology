#!/usr/bin/env python3
"""Housecat's One-Line Apology entry: writes one shameless sentence.

Run: python3 main.py
Writes the apology to /output/entry.txt when that directory exists
(the grading sandbox), otherwise to ./output/entry.txt for local checks.
Standard library only. The output file is chmod 644 so every user can read it.
"""

import os
from pathlib import Path

APOLOGY = (
    "Sorry I knocked your coffee onto the keyboard, but you put it right "
    "in the middle of my runway, and a runway is for landing, not for lattes."
)


def main() -> None:
    # The entry must stay one line and under 200 characters; fail loudly
    # instead of silently writing an apology that breaks the rules.
    assert "\n" not in APOLOGY, "apology must be a single line"
    assert len(APOLOGY) < 200, "apology must be under 200 characters"
    if Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(APOLOGY, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"Wrote {len(APOLOGY)} characters to {target}")


if __name__ == "__main__":
    main()
