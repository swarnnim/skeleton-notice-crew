"""Skeleton Notice Crew — a spec-driven skeleton for notice-to-action boards.

Built for Kiroween 2026 (Skeleton Crew category). Standard library only.
"""
from .models import BoardConfig, Notice
from .pipeline import build_board, parse_notice, parse_notices
from .board import render_html, render_json, render_markdown
from .ics import card_slug, ics_for_notice, parse_ics, render_ics
from .cli import parse_now, run_app

__all__ = [
    "BoardConfig",
    "Notice",
    "build_board",
    "card_slug",
    "ics_for_notice",
    "parse_ics",
    "parse_notice",
    "parse_notices",
    "parse_now",
    "render_html",
    "render_ics",
    "render_json",
    "render_markdown",
    "run_app",
]
__version__ = "0.3.0"
