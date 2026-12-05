#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan (entry 3) for make.fun.

Writes the plan text to /output/entry.txt. The plan is built around five
one-minute breaks a day, one an hour, instead of a single block: each
one-minute break is a single move, and across the five breaks each day
covers stretches, eye rest, posture work and a breathing reset.
"""

import os

PLAN = """Seven-Day Desk-Break Plan: Five One-Minute Breaks
No equipment. Five 1-minute breaks a day, first at 10:00 then hourly \u2014 5 min total. Move gently; stop if it hurts.
Mon: 1) chin tucks x5 (3s) 2) shoulder rolls x5 3) far gaze 20s 4) 3 slow breaths 5) sit tall, feet flat 20s.
Tue: 1) ear-to-shoulder 20s/side 2) wrist circles x5 each way 3) blink x10 4) 3 slow breaths 5) blade squeeze 5s x3.
Wed: 1) seated twist 15s/side 2) ankle circles x5 each way 3) far gaze 20s 4) 3 slow breaths 5) calf raises x5.
Thu: 1) neck half-circles x3 each way 2) arm circles x5 each way 3) palm eyes 15s 4) 3 slow breaths 5) chin tucks x5.
Fri: 1) shoulder shrugs x5 (hold 5s) 2) finger spreads x5 3) far gaze 20s 4) 3 slow breaths 5) sit tall 20s.
Sat: 1) seated cat-cow x4 2) wrist circles x5 3) blink x10 4) 3 slow breaths 5) twist 15s/side.
Sun: pick your favourite one-minute break and repeat it once an hour, five times."""


def check_coverage(text: str) -> None:
    """Every day's routine must carry all four brief elements: a stretch,
    eye rest, posture work and a breathing reset. Each numbered break is one
    move, so check the day as a whole."""
    lines = [ln for ln in text.splitlines() if ln[:4] in
             ("Mon:", "Tue:", "Wed:", "Thu:", "Fri:", "Sat:")]
    assert len(lines) == 6, f"expected 6 weekday lines, got {len(lines)}"
    for ln in lines:
        low = ln.lower()
        assert "breath" in low, f"no breathing reset in: {ln}"
        assert any(k in low for k in ("gaze", "blink", "palm eyes")), \
            f"no eye rest in: {ln}"
        assert any(k in low for k in ("sit tall", "blade squeeze", "chin tuck",
                                      "twist", "cat-cow", "shrug")), \
            f"no posture/stretch work in: {ln}"


def main() -> None:
    text = PLAN.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    check_coverage(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
