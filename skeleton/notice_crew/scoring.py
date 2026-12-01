"""Urgency bands and spooky tagging (REQ-3)."""
from __future__ import annotations

from datetime import datetime, timedelta

from .dates import IST

URGENCY_ORDER = ["overdue", "critical", "urgent", "soon", "later", "unknown"]


def urgency_for(deadline: datetime | None, now: datetime) -> str:
    if deadline is None:
        return "unknown"
    delta = deadline.astimezone(IST) - now.astimezone(IST)
    if delta < timedelta(0):
        return "overdue"
    if delta <= timedelta(hours=24):
        return "critical"
    if delta <= timedelta(hours=72):
        return "urgent"
    if delta <= timedelta(days=7):
        return "soon"
    return "later"


def sort_key(notice) -> tuple:
    """Earliest deadline first; unknown deadlines sink to the bottom."""
    return (notice.deadline is None, notice.deadline)
