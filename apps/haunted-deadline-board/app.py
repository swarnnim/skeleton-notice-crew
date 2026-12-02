#!/usr/bin/env python3
"""App 1 — Haunted Deadline Board (for students).

Built on the Skeleton Notice Crew skeleton: this file supplies only
student vocabulary (categories, actions, spooky tags, sections) and
a three-line entry point onto the skeleton's shared runner
(notice_crew.cli.run_app). All parsing, scoring, rendering and CLI
logic live in skeleton/notice_crew/ — diff this folder against the
Graveyard Shift Board and only configuration changes.

Run:  python3 apps/haunted-deadline-board/app.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skeleton"))

from notice_crew import BoardConfig
from notice_crew.cli import run_app

CONFIG = BoardConfig(
    name="Haunted Deadline Board",
    tagline="Every assignment, exam and hackathon deadline — exorcised into one action board.",
    accent="#16A6A6",
    category_keywords={
        "exam": ["exam", "test", "quiz", "viva", "midterm", "end sem", "practical"],
        # "submission" was removed from assignment in the build session:
        # Swarnnim's real hackathon notices say "submissions close", and
        # the generic word outvoted the hackathon signal (BUILD-LOG.md).
        "assignment": ["assignment", "homework", "lab report", "project report"],
        "hackathon": ["hackathon", "devpost", "hack2skill", "coding challenge", "buildathon"],
        "registration": ["register", "registration", "enrol", "enroll", "apply", "application"],
        # "sip"/"instalment" added in the judge-fix pass: word-boundary
        # matching (REQ-1.5) stopped "pay" firing inside "AutoPay", so
        # the SIP sample needs its real vocabulary named here.
        "fee": ["fee", "payment", "pay", "tuition", "fine", "sip", "instalment"],
    },
    category_actions={
        "exam": "Block revision time today; list topics and start with the weakest one.",
        "assignment": "Open the brief, draft the outline, and finish a first version before polishing.",
        "hackathon": "Confirm registration, pick the track, and protect build time before the deadline.",
        "registration": "Complete the registration form now — do not leave eligibility fields for later.",
        "fee": "Pay through the official portal and save the receipt screenshot.",
    },
    spooky_tags={
        "overdue": "RISEN FROM THE GRAVE",
        "critical": "THE CLOCK STRIKES MIDNIGHT",
        "urgent": "SOMETHING IS SCRATCHING AT THE DOOR",
        "soon": "A COLD DRAFT APPROACHES",
        "later": "RESTING IN THE CRYPT",
        "unknown": "DATELESS GHOST — VERIFY MANUALLY",
    },
    section_titles={
        "overdue": "Risen from the Grave (overdue)",
        "critical": "Midnight Approaches (due within 24h)",
        "urgent": "Scratching at the Door (due within 72h)",
        "soon": "Cold Drafts (due within 7 days)",
        "later": "Resting in the Crypt (later)",
        "unknown": "Dateless Ghosts (no deadline found)",
    },
)


def main(argv: list[str] | None = None) -> int:
    return run_app(CONFIG, "out/haunted-deadline-board", argv,
                   samples_dir=Path(__file__).parent / "samples")


if __name__ == "__main__":
    raise SystemExit(main())
