"""iCalendar (.ics) export and round-trip parsing (ICS-1…ICS-6).

Spec: .kiro/specs/ics-calendar-export/. Deadlines are stored in IST;
the wire format is UTC so every calendar app renders the right local
time. Text escaping and 75-octet line folding follow RFC 5545.
Standard library only; no network calls.
"""
from __future__ import annotations

import hashlib
import re
from datetime import datetime, timedelta, timezone

from .dates import IST
from .models import BoardConfig, Notice

_PRODID = "-//Skeleton Notice Crew//Kiroween 2026//EN"
_EVENT_LENGTH = timedelta(minutes=30)


def escape_text(value: str) -> str:
    """RFC 5545 §3.3.11 escaping. Backslash first, or escapes double up."""
    return (
        value.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\\n")
        .replace("\n", "\\n")
        .replace("\r", "\\n")
    )


def _unescape_text(value: str) -> str:
    out = []
    i = 0
    while i < len(value):
        ch = value[i]
        if ch == "\\" and i + 1 < len(value):
            nxt = value[i + 1]
            out.append("\n" if nxt in "nN" else nxt)
            i += 2
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def fold_line(line: str) -> str:
    """Fold one content line to physical lines of at most 75 octets.

    Continuation lines start with a single space (RFC 5545 §3.1).
    Folding works on UTF-8 bytes but never splits a multi-byte
    character: a fold point that would land inside a character moves
    back to the character boundary.
    """
    data = line.encode("utf-8")
    if len(data) <= 75:
        return line
    parts = []
    limit = 75
    while data:
        chunk = data[:limit]
        # Back off while the next byte is a UTF-8 continuation byte.
        while len(chunk) < len(data) and (data[len(chunk)] & 0xC0) == 0x80:
            chunk = chunk[:-1]
        parts.append(chunk.decode("utf-8"))
        data = data[len(chunk):]
        limit = 74  # continuation lines spend 1 octet on the leading space
    return "\r\n ".join(parts)


def _utc_stamp(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def _parse_stamp(value: str) -> datetime:
    return datetime.strptime(value, "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)


def _uid(notice: Notice, config: BoardConfig) -> str:
    # Seed includes source + raw deadline text so two distinct notices
    # that share a title and deadline instant do not merge into one
    # calendar event on re-import.
    seed = (f"{config.name}|{notice.title}|{notice.source}|"
            f"{notice.deadline_text}|{notice.deadline.isoformat()}")
    return hashlib.sha1(seed.encode("utf-8")).hexdigest()[:16] + "@skeleton-notice-crew"


def _alarm_lines(notice: Notice) -> list[str]:
    """Two reminders per event: 1 day and 1 hour before (ICS-6).

    Without alarms an imported deadline only "fires" at the deadline
    instant itself — too late to act on.
    """
    lines = []
    for trigger in ("-P1D", "-PT1H"):
        lines.extend([
            "BEGIN:VALARM",
            "ACTION:DISPLAY",
            f"TRIGGER:{trigger}",
            f"DESCRIPTION:{escape_text(notice.title)}",
            "END:VALARM",
        ])
    return lines


def card_slug(title: str) -> str:
    """Filesystem-safe filename stem for a per-card .ics file."""
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:48].strip("-")
    return slug or "notice"


def _event_lines(notice: Notice, config: BoardConfig, now: datetime) -> list[str]:
    description_lines = [
        f"Next action: {notice.next_action}",
        f"Source: {notice.source}",
        f"Category: {notice.category}",
        f"Urgency: {notice.urgency} ({notice.spooky_tag})",
        f"Deadline as written: {notice.deadline_text or 'n/a'}",
    ]
    if notice.other_dates:
        also = "; ".join(
            f'{dt.strftime("%d %b %Y, %I:%M %p IST")} ("{raw}")'
            for dt, raw in notice.other_dates)
        description_lines.append(f"Also in this notice: {also}")
    description_lines.append(
        f"Board: {config.name} — Skeleton Notice Crew (Kiroween 2026)")
    description = "\n".join(description_lines)
    return [
        "BEGIN:VEVENT",
        f"UID:{_uid(notice, config)}",
        f"DTSTAMP:{_utc_stamp(now)}",
        f"DTSTART:{_utc_stamp(notice.deadline)}",
        f"DTEND:{_utc_stamp(notice.deadline + _EVENT_LENGTH)}",
        f"SUMMARY:{escape_text(notice.title)}",
        f"DESCRIPTION:{escape_text(description)}",
        f"CATEGORIES:{escape_text(notice.category)}",
        "STATUS:CONFIRMED",
        *_alarm_lines(notice),
        "END:VEVENT",
    ]


def _calendar(event_blocks: list[list[str]], config: BoardConfig, skipped: int) -> str:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{_PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{escape_text(config.name)}",
    ]
    if skipped:
        lines.append(f"X-SKELETON-SKIPPED-UNKNOWN:{skipped}")
    for block in event_blocks:
        lines.extend(block)
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold_line(line) for line in lines) + "\r\n"


def render_ics(notices: list[Notice], config: BoardConfig,
               now: datetime | None = None) -> str:
    """Whole-board calendar: one VEVENT per dated notice (ICS-1)."""
    now = now or datetime.now(IST)
    dated = [n for n in notices if n.deadline is not None]
    blocks = [_event_lines(n, config, now) for n in dated]
    return _calendar(blocks, config, skipped=len(notices) - len(dated))


def ics_for_notice(notice: Notice, config: BoardConfig,
                   now: datetime | None = None) -> str:
    """Single-card calendar (ICS-2). Undated cards are refused."""
    if notice.deadline is None:
        raise ValueError(f"notice has no deadline to export: {notice.title!r}")
    now = now or datetime.now(IST)
    return _calendar([_event_lines(notice, config, now)], config, skipped=0)


def parse_ics(text: str) -> list[dict]:
    """Parse .ics text back into event dicts (ICS-3 round-trip check).

    Deliberately small: unfolds continuation lines, splits VEVENT
    components, unescapes text values. It verifies this module's own
    output; it is not a general-purpose RFC 5545 parser.
    """
    if "BEGIN:VCALENDAR" not in text:
        raise ValueError("not an iCalendar document: missing BEGIN:VCALENDAR")
    unfolded = text.replace("\r\n ", "").replace("\n ", "")
    events: list[dict] = []
    current: dict | None = None
    in_alarm = False
    for raw in unfolded.replace("\r\n", "\n").split("\n"):
        line = raw.strip()
        if line == "BEGIN:VEVENT":
            current = {}
            in_alarm = False
        elif line == "END:VEVENT":
            if current is not None:
                events.append(current)
            current = None
            in_alarm = False
        elif line == "BEGIN:VALARM":
            # Alarm sub-components carry their own DESCRIPTION; it must
            # not overwrite the event description during round-trip.
            in_alarm = True
        elif line == "END:VALARM":
            in_alarm = False
        elif current is not None and not in_alarm and ":" in line:
            name, value = line.split(":", 1)
            name = name.split(";", 1)[0].upper()
            if name == "UID":
                current["uid"] = value
            elif name == "SUMMARY":
                current["summary"] = _unescape_text(value)
            elif name == "DESCRIPTION":
                current["description"] = _unescape_text(value)
            elif name == "CATEGORIES":
                current["categories"] = _unescape_text(value)
            elif name in ("DTSTART", "DTEND", "DTSTAMP"):
                current[name.lower()] = _parse_stamp(value)
    return events
