"""Shared command-line runner for every app built on the skeleton.

This is what makes "apps are configuration only" literally true: the
argument parsing, board building, file writing and console summary
live here, once. An app module supplies a BoardConfig, a default
output folder and its samples folder — nothing else. Diff the two
app folders and only configuration changes.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

from .board import render_html, render_json, render_markdown
from .dates import IST
from .ics import card_slug, ics_for_notice, render_ics
from .models import BoardConfig
from .pipeline import build_board


def parse_now(value: str | None) -> datetime:
    """Resolve --now: naive values are IST, never machine-local.

    A naive ISO string ("2026-12-01T21:00:00") means 21:00 IST on
    every machine; a trailing "Z" is accepted on all supported
    Python versions (fromisoformat rejects it before 3.11).
    """
    if not value:
        return datetime.now(IST)
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=IST)
    return parsed.astimezone(IST)


def run_app(config: BoardConfig, default_out: str,
            argv: list[str] | None = None,
            samples_dir: str | Path | None = None) -> int:
    """Build one app's board from its sample notices and write outputs."""
    parser = argparse.ArgumentParser(description=config.name)
    parser.add_argument("--samples", default=str(samples_dir) if samples_dir else "samples")
    parser.add_argument("--out", default=default_out)
    parser.add_argument("--now", default=None, help="ISO datetime for a deterministic demo")
    args = parser.parse_args(argv)

    now = parse_now(args.now)
    texts = [p.read_text(encoding="utf-8") for p in sorted(Path(args.samples).glob("*.txt"))]
    board = build_board(texts, config, now=now)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "board.md").write_text(render_markdown(board, config, now=now), encoding="utf-8")
    (out / "board.json").write_text(render_json(board, config), encoding="utf-8")
    (out / "board.html").write_text(render_html(board, config, now=now), encoding="utf-8")
    (out / "board.ics").write_text(render_ics(board, config, now=now), encoding="utf-8")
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
        (cards / f"{slug}.ics").write_text(ics_for_notice(n, config, now=now), encoding="utf-8")
        dated += 1
    print(f"{config.name}: {len(board)} notices -> {out}/board.md, board.json, board.html, "
          f"board.ics + {dated} card .ics files")
    for n in board:
        when = n.deadline.strftime("%d %b %H:%M IST") if n.deadline else "no deadline"
        print(f"  [{n.urgency:8}] {when:18} {n.title}")
    return 0
