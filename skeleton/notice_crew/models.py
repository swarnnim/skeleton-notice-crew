"""Data models for the Skeleton Notice Crew skeleton."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Notice:
    """One notice turned into an actionable board card."""

    title: str
    source: str
    deadline: datetime | None  # timezone-aware, normalised to IST
    category: str
    urgency: str  # overdue | critical | urgent | soon | later | unknown
    next_action: str
    spooky_tag: str
    excerpt: str = ""
    deadline_text: str = ""  # the raw text the deadline was parsed from

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "source": self.source,
            "deadline_ist": self.deadline.isoformat() if self.deadline else None,
            "deadline_text": self.deadline_text,
            "category": self.category,
            "urgency": self.urgency,
            "spooky_tag": self.spooky_tag,
            "next_action": self.next_action,
            "excerpt": self.excerpt,
        }


@dataclass
class BoardConfig:
    """Everything an application built on the skeleton is allowed to change.

    The skeleton owns parsing, scoring and rendering. An app supplies only
    vocabulary: category keywords, next-action templates, spooky tags,
    section titles and a visual accent. That split is the Skeleton Crew
    contract — two visibly different apps, one tested core.
    """

    name: str
    tagline: str
    category_keywords: dict[str, list[str]]
    category_actions: dict[str, str]
    spooky_tags: dict[str, str]
    section_titles: dict[str, str] = field(default_factory=dict)
    accent: str = "#16A6A6"
    default_action: str = "Read the notice and act before the deadline."

    def section_title(self, urgency: str) -> str:
        return self.section_titles.get(urgency, urgency.title())
