#!/usr/bin/env python3
"""Houseplant's One-Line Complaint.

Brief: one short funny line, the text message your houseplant
sends after you forgot to water it for a week - quiet guilt,
brittle dignity, sarcasm or menace in a single message.
Hand-written 2026-12-17; verified locally against the brief.
"""
import os
from pathlib import Path

TEXT = (
    "Day 7 without water: I have officially retired as a fern "
    "and now identify as a fire hazard with memories."
)


def main():
    assert len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    assert "Day 7" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # water me


if __name__ == "__main__":
    main()
