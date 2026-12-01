#!/usr/bin/env python3
"""App 1 — Haunted Deadline Board (for students).

Built on the Skeleton Notice Crew skeleton: this file supplies only
student vocabulary (categories, actions, spooky tags, sections).
All parsing, scoring and rendering live in skeleton/notice_crew/.

Run:  PYTHONPATH=skeleton python3 apps/haunted-deadline-board/app.py
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skeleton"))

from notice_crew import (
    BoardConfig,
    build_board,
    card_slug,
    ics_for_notice,
    render_html,
    render_ics,
    render_json,
    render_markdown,
)
from notice_crew.dates import IST

CONFIG = BoardConfig(
    name="Haunted Deadline Board",
    tagline="Every assignment, exam and hackathon deadline — exorcised into one action board.",
    accent="#16A6A6",
    category_keywords={
        "exam": ["exam", "test", "quiz", "viva", "midterm", "end sem", "practical"],
        # "submission" was removed from assignment in the build session:
        # Sam's real hackathon notices say "submissions close", and the
        # generic word outvoted the hackathon signal (see BUILD-LOG.md).
        "assignment": ["assignment", "homework", "lab report", "project report"],
        "hackathon": ["hackathon", "devpost", "hack2skill", "coding challenge", "buildathon"],
        "registration": ["register", "registration", "enrol", "enroll", "apply", "application"],
        "fee": ["fee", "payment", "pay", "tuition", "fine"],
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
    parser = argparse.ArgumentParser(description=CONFIG.name)
    parser.add_argument("--samples", default=str(Path(__file__).parent / "samples"))
    parser.add_argument("--out", default="out/haunted-deadline-board")
    parser.add_argument("--now", default=None, help="ISO datetime for a deterministic demo")
    args = parser.parse_args(argv)

    now = datetime.fromisoformat(args.now).astimezone(IST) if args.now else datetime.now(IST)
    texts = [p.read_text(encoding="utf-8") for p in sorted(Path(args.samples).glob("*.txt"))]
    board = build_board(texts, CONFIG, now=now)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "board.md").write_text(render_markdown(board, CONFIG), encoding="utf-8")
    (out / "board.json").write_text(render_json(board, CONFIG), encoding="utf-8")
    (out / "board.html").write_text(render_html(board, CONFIG), encoding="utf-8")
    (out / "board.ics").write_text(render_ics(board, CONFIG, now=now), encoding="utf-8")
    cards = out / "cards"
    cards.mkdir(exist_ok=True)
    seen: dict[str, int] = {}
    dated = 0
    for n in board:
        if n.deadline is None:
            continue
        slug = card_slug(n.title)
        seen[slug] = seen.get(slug, 0) + 1
        if seen[slug] > 1:
            slug = f"{slug}-{seen[slug]}"
        (cards / f"{slug}.ics").write_text(ics_for_notice(n, CONFIG, now=now), encoding="utf-8")
        dated += 1
    print(f"{CONFIG.name}: {len(board)} notices -> {out}/board.md, board.json, board.html, "
          f"board.ics + {dated} card .ics files")
    for n in board:
        when = n.deadline.strftime("%d %b %H:%M IST") if n.deadline else "no deadline"
        print(f"  [{n.urgency:8}] {when:18} {n.title}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
