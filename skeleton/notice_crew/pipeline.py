"""Pipeline: raw notice text -> sorted board of Notice cards (REQ-1..4)."""
from __future__ import annotations

from datetime import datetime

from .dates import IST, find_deadlines
from .extract import excerpt, extract_category, extract_source, extract_title
from .models import BoardConfig, Notice
from .scoring import sort_key, urgency_for


def parse_notice(text: str, config: BoardConfig, now: datetime) -> Notice:
    found = find_deadlines(text, now)
    deadline, deadline_text = found[0] if found else (None, "")
    category = extract_category(text, config.category_keywords)
    urgency = urgency_for(deadline, now)
    return Notice(
        title=extract_title(text),
        source=extract_source(text),
        deadline=deadline,
        category=category,
        urgency=urgency,
        next_action=config.category_actions.get(category, config.default_action),
        spooky_tag=config.spooky_tags.get(urgency, urgency.title()),
        excerpt=excerpt(text),
        deadline_text=deadline_text,
        other_dates=found[1:],
    )


def parse_notices(texts: list[str], config: BoardConfig, now: datetime) -> list[Notice]:
    return [parse_notice(t, config, now) for t in texts if t.strip()]


def build_board(texts: list[str], config: BoardConfig,
                now: datetime | None = None) -> list[Notice]:
    """Parse every notice and return the board sorted for action."""
    now = now or datetime.now(IST)
    return sorted(parse_notices(texts, config, now), key=sort_key)
