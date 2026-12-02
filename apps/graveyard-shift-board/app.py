#!/usr/bin/env python3
"""App 2 — Graveyard Shift Board (for clubs, events and volunteer crews).

Same Skeleton Notice Crew skeleton as the Haunted Deadline Board, a
completely different job: turning event/shift/venue notices into a
crew action board. Different vocabulary, different actions, different
visual accent — and the same shared runner
(notice_crew.cli.run_app). This file is configuration plus a
three-line entry point; that is the Skeleton Crew proof.

Run:  python3 apps/graveyard-shift-board/app.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skeleton"))

from notice_crew import BoardConfig
from notice_crew.cli import run_app

CONFIG = BoardConfig(
    name="Graveyard Shift Board",
    tagline="Club events, venue holds and volunteer shifts — marshalled before the moon rises.",
    accent="#E8A33D",
    category_keywords={
        "shift": ["shift", "volunteer", "duty", "roster", "crew"],
        "venue": ["venue", "hall", "booking", "auditorium", "room"],
        "rsvp": ["rsvp", "confirm attendance", "headcount", "guest list"],
        "equipment": ["equipment", "projector", "sound", "mic", "setup", "gear"],
        "event": ["event", "workshop", "meetup", "session", "talk", "fest"],
    },
    category_actions={
        "shift": "Confirm who is on duty and message the backup volunteer today.",
        "venue": "Confirm the venue hold in writing and note the entry time.",
        "rsvp": "Send the RSVP reminder and freeze the headcount.",
        "equipment": "Reserve the gear, test it once, and pack cables the night before.",
        "event": "Publish the run-of-show and assign an owner for each segment.",
    },
    spooky_tags={
        "overdue": "THE GATE ALREADY CLOSED",
        "critical": "TONIGHT'S HAUNT",
        "urgent": "THE MOON IS RISING",
        "soon": "FOG ON THE HORIZON",
        "later": "SLEEPING IN THE MAUSOLEUM",
        "unknown": "UNMARKED GRAVE — VERIFY MANUALLY",
    },
    section_titles={
        "overdue": "Gate Already Closed (overdue)",
        "critical": "Tonight's Haunts (within 24h)",
        "urgent": "Moon Rising (within 72h)",
        "soon": "Fog on the Horizon (within 7 days)",
        "later": "Sleeping in the Mausoleum (later)",
        "unknown": "Unmarked Graves (no deadline found)",
    },
)


def main(argv: list[str] | None = None) -> int:
    return run_app(CONFIG, "out/graveyard-shift-board", argv,
                   samples_dir=Path(__file__).parent / "samples")


if __name__ == "__main__":
    raise SystemExit(main())
