#!/usr/bin/env python3
"""One text message from an empty desk mug at 3 PM, begging for a refill."""

from pathlib import Path

# Drafts considered (kept for the record, only MESSAGE ships):
# 1. Ring-stain angle: funny, but the plant punchline wanders off-desk.
# 2. Stapler-bonding angle: cute, no real threat, plea gets buried.
# 3. Pen-holder retirement: specific desk fate, clear beg, real punchline.
MESSAGE = (
    "3pm. empty since noon, running on ring stains and spite. "
    "refill me, i'm begging — or i retire as a pen holder, "
    "and those pens never come back"
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, len(MESSAGE)
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(MESSAGE, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
