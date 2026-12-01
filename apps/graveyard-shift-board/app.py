#!/usr/bin/env python3
"""App 2 — Graveyard Shift Board (for clubs, events and volunteer crews).

Same Skeleton Notice Crew skeleton as the Haunted Deadline Board, a
completely different job: turning event/shift/venue notices into a
crew action board. Different vocabulary, different actions, different
visual accent — zero changes to the skeleton. That is the Skeleton
Crew proof.

Run:  PYTHONPATH=skeleton python3 apps/graveyard-shift-board/app.py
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
    parser = argparse.ArgumentParser(description=CONFIG.name)
    parser.add_argument("--samples", default=str(Path(__file__).parent / "samples"))
    parser.add_argument("--out", default="out/graveyard-shift-board")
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
