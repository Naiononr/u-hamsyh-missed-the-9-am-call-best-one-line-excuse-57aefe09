#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Believable first, funny second: he did join, a minute early, and
the machine chose that exact minute to reinvent itself. Candidates
are ranked on plausibility, the 8:59 detail and brevity, then the
winner is written to the entry file with no trailing newline.
"""
import os as _os

ALIBIS = [
    "Sorry I missed the 9 a.m. call: I joined at 8:59, and my laptop picked that minute to restart its personality.",
    "Sorry I missed the 9 a.m. call — my calendar said 9, my alarm said 9, and my body filed an objection.",
    "I missed the 9 a.m. call because I was on it, muted, talking confidently to an empty room for ten minutes.",
    "Sorry, the 9 a.m. call and my coffee machine both demanded attention, and only one of them was screaming.",
    "Missed the 9 a.m. call: my dog sat on my laptop and joined a different meeting with better snacks.",
]
PROOF = ("9 a.m.", "8:59", "laptop", "restart", "joined")
LIMIT = 120


def believable(text):
    low = text.lower()
    value = 6 * sum(1 for p in PROOF if p in low)
    value += 4 if 95 <= len(text) <= LIMIT else 0
    value += 2 if "personality" in low else 0
    return value


def excuse():
    return sorted(ALIBIS, key=lambda t: (-believable(t), len(t)))[0]


def apologise():
    line = excuse()
    assert 1 <= len(line) <= LIMIT
    room = _os.environ.get("OUTPUT_DIR") or (
        "/output" if _os.path.isdir("/output") else _os.path.join(_os.getcwd(), "output"))
    _os.makedirs(room, exist_ok=True)
    note = _os.path.join(room, "entry.txt")
    ink = line.encode("utf-8")
    with open(note, "wb") as page:
        page.write(ink)
    with open(note, "rb") as page:
        assert page.read() == ink
    print(line)
    print(len(line), "chars, believable", believable(line))


if __name__ == "__main__":
    apologise()
