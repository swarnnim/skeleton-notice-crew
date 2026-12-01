"""Notice field extraction: title, source, category (REQ-1)."""
from __future__ import annotations

import re

_SUBJECT = re.compile(r"^\s*subject\s*:\s*(.+)$", re.I | re.M)
_SOURCE = re.compile(r"^\s*(?:from|source|organiser|organizer|sender)\s*:\s*(.+)$", re.I | re.M)


def extract_title(text: str) -> str:
    m = _SUBJECT.search(text)
    if m:
        return m.group(1).strip()[:110]
    for line in text.splitlines():
        line = line.strip().lstrip("#").strip()
        if line:
            return line[:110]
    return "Untitled notice"


def extract_source(text: str) -> str:
    m = _SOURCE.search(text)
    if m:
        return m.group(1).strip()[:80]
    return "Unknown source"


def extract_category(text: str, category_keywords: dict[str, list[str]]) -> str:
    """Most keyword hits wins; ties keep the app's declared order."""
    lowered = text.lower()
    best, best_hits = "general", 0
    for category, keywords in category_keywords.items():
        hits = sum(lowered.count(kw.lower()) for kw in keywords)
        if hits > best_hits:
            best, best_hits = category, hits
    return best


def excerpt(text: str, limit: int = 180) -> str:
    flat = " ".join(text.split())
    return flat[:limit] + ("…" if len(flat) > limit else "")
