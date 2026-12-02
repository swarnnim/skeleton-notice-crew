"""Board rendering: Markdown, JSON and a self-contained HTML page (REQ-4).

The HTML board is a single static file with inline CSS — no JavaScript,
no external assets — so it can be opened anywhere and shown in the demo
video. All notice text is HTML-escaped; notices are untrusted input.
"""
from __future__ import annotations

import html
import json
from collections import OrderedDict
from datetime import datetime, timedelta

from .dates import IST
from .models import BoardConfig, Notice
from .scoring import URGENCY_ORDER

# The plain meaning of each urgency band, shown on every card beside
# the spooky tag so the theme never hides the urgency (REQ-3).
_PLAIN_BAND = {
    "overdue": "overdue",
    "critical": "due within 24h",
    "urgent": "due within 72h",
    "soon": "due within 7 days",
    "later": "due in over 7 days",
    "unknown": "no deadline found",
}


def _fmt_dt(dt: datetime) -> str:
    return dt.strftime("%d %b %Y, %I:%M %p IST")


def _fmt_deadline(notice: Notice) -> str:
    if notice.deadline is None:
        return "No deadline found — check the original notice"
    return _fmt_dt(notice.deadline)


def _countdown(notice: Notice, now: datetime | None) -> str:
    """Human distance to the deadline: "in 2 days", "overdue by 5h"."""
    if notice.deadline is None:
        return "no deadline"
    if now is None:
        return ""
    delta = notice.deadline.astimezone(IST) - now.astimezone(IST)
    overdue = delta < timedelta(0)
    span = abs(delta)
    if span >= timedelta(days=1):
        label = f"{span.days} day" + ("s" if span.days != 1 else "")
    elif span >= timedelta(hours=1):
        label = f"{span.seconds // 3600}h"
    else:
        label = "under an hour"
    return f"overdue by {label}" if overdue else f"in {label}"


def _also_line(notice: Notice) -> str:
    """Secondary deadlines (REQ-2.9): "Also in this notice: ..."."""
    if not notice.other_dates:
        return ""
    parts = [f'{_fmt_dt(dt)} ("{raw}")' for dt, raw in notice.other_dates]
    return "Also in this notice: " + "; ".join(parts)


def _grouped(notices: list[Notice]) -> "OrderedDict[str, list[Notice]]":
    groups: OrderedDict[str, list[Notice]] = OrderedDict()
    for urgency in URGENCY_ORDER:
        members = [n for n in notices if n.urgency == urgency]
        if members:
            groups[urgency] = members
    return groups


def render_markdown(notices: list[Notice], config: BoardConfig,
                    now: datetime | None = None) -> str:
    lines = [f"# {config.name}", "", f"_{config.tagline}_", ""]
    if not notices:
        lines.append("No notices on the board. The crypt is quiet… for now.")
        return "\n".join(lines) + "\n"
    for urgency, members in _grouped(notices).items():
        lines.append(f"## {config.section_title(urgency)} ({len(members)})")
        lines.append("")
        for n in members:
            lines.append(f"- **{n.title}** — {n.spooky_tag}")
            lines.append(f"  - Deadline: {_fmt_deadline(n)}")
            countdown = _countdown(n, now)
            urgency_line = f"  - Urgency: {n.urgency} · {_PLAIN_BAND[n.urgency]}"
            if countdown:
                urgency_line += f" · {countdown}"
            lines.append(urgency_line)
            if n.deadline_text:
                lines.append(f'  - Parsed from: "{n.deadline_text}"')
            also = _also_line(n)
            if also:
                lines.append(f"  - {also}")
            lines.append(f"  - Source: {n.source} · Category: {n.category}")
            lines.append(f"  - Next action: {n.next_action}")
        lines.append("")
    return "\n".join(lines)


def render_json(notices: list[Notice], config: BoardConfig) -> str:
    payload = {
        "board": config.name,
        "tagline": config.tagline,
        "count": len(notices),
        "notices": [n.to_dict() for n in notices],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


_CSS = """
body{background:#05090D;color:#DDE6E8;font-family:Georgia,serif;margin:0;padding:32px}
h1{color:ACCENT;letter-spacing:.04em;margin-bottom:4px}
.tagline{color:#8fb8b8;font-style:italic;margin-top:0}
h2{color:#DDE6E8;border-bottom:1px solid #123a42;padding-bottom:6px;margin-top:32px}
.card{background:#082B32;border:1px solid #123a42;border-left:4px solid ACCENT;
 border-radius:8px;padding:14px 18px;margin:12px 0}
.card h3{margin:0 0 6px 0;font-size:1.05rem}
.tag{display:inline-block;background:#05090D;color:ACCENT;border:1px solid ACCENT;
 border-radius:999px;padding:1px 10px;font-size:.78rem;letter-spacing:.06em}
.plain{display:inline-block;background:ACCENT;color:#05090D;border:1px solid ACCENT;
 border-radius:999px;padding:1px 10px;font-size:.78rem;font-weight:bold;margin-left:6px}
.meta{color:#9fc4c4;font-size:.9rem;margin:6px 0}
.audit{color:#7fa3a3;font-size:.82rem;margin:4px 0}
.action{color:#fff}
footer{color:#5f7d7d;font-size:.8rem;margin-top:40px}
@media (max-width:600px){body{padding:16px}.card{padding:12px 14px}}
"""


def render_html(notices: list[Notice], config: BoardConfig,
                now: datetime | None = None) -> str:
    css = _CSS.replace("ACCENT", config.accent)
    parts = [
        "<!DOCTYPE html>",
        '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{html.escape(config.name)}</title>",
        f"<style>{css}</style></head><body>",
        f"<h1>{html.escape(config.name)}</h1>",
        f'<p class="tagline">{html.escape(config.tagline)}</p>',
    ]
    if not notices:
        parts.append("<p>No notices on the board. The crypt is quiet… for now.</p>")
    for urgency, members in _grouped(notices).items():
        parts.append(f"<h2>{html.escape(config.section_title(urgency))} ({len(members)})</h2>")
        for n in members:
            parts.append('<div class="card">')
            parts.append(f"<h3>{html.escape(n.title)}</h3>")
            parts.append(
                f'<span class="tag">{html.escape(n.spooky_tag)}</span>'
                f'<span class="plain">{html.escape(n.urgency)} · '
                f'{html.escape(_PLAIN_BAND[n.urgency])}</span>')
            countdown = _countdown(n, now)
            meta = f"Deadline: {html.escape(_fmt_deadline(n))}"
            if countdown:
                meta += f" · {html.escape(countdown)}"
            meta += (f" · Source: {html.escape(n.source)} · "
                     f"Category: {html.escape(n.category)}")
            parts.append(f'<p class="meta">{meta}</p>')
            if n.deadline_text:
                parts.append(
                    f'<p class="audit">Parsed from: '
                    f'&ldquo;{html.escape(n.deadline_text)}&rdquo;</p>')
            also = _also_line(n)
            if also:
                parts.append(f'<p class="audit">{html.escape(also)}</p>')
            parts.append(f'<p class="action">Next action: {html.escape(n.next_action)}</p>')
            parts.append("</div>")
    parts.append("<footer>Generated by Skeleton Notice Crew — spec-driven for Kiroween 2026.</footer>")
    parts.append("</body></html>")
    return "\n".join(parts) + "\n"
