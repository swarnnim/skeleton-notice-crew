"""Deadline extraction and timezone normalisation (IST-first).

Rules (see .kiro/specs/skeleton-notice-crew/requirements.md, REQ-2):
- Every deadline is normalised to Asia/Kolkata (IST, UTC+05:30).
- A date with no time means end of day, 23:59 IST.
- When a notice contains several dates, the one nearest a deadline
  keyword (due, closes, submit by, ...) wins; dates near distractor
  words (issued, published, valid from, ...) are penalised.
- Relative phrases (tomorrow, in 3 days, next Friday) resolve against
  an injectable "now" so tests are deterministic.
- Year-less dates ("close 6 Dec, 11:55 PM IST" — how real circulars
  actually write it) infer the year from "now": the current year,
  rolling to next year when the date would otherwise be more than
  ~6 months in the past (a January deadline seen in December).
- Date ranges ("4-6 Dec") resolve to the range end: the last day is
  the operative deadline.
- Secondary deadlines are surfaced, not hidden (REQ-2.9): a notice
  with two real deadlines ("team formation closes 6 Dec, 4:06 PM"
  and "submissions close 6 Dec, 11:55 PM") keeps the operative one
  as the card deadline and lists the others as other_dates. Dates
  introduced by a distractor word ("Issued on", "Registered on")
  are decoys and never surface.
- Explicit zone abbreviations mean what they say (REQ-2.10):
  PST/PDT/EST/EDT are fixed offsets; only PT/ET follow DST rules.
  "11:00 PM PST" in July is UTC-8, not PDT.
"""
from __future__ import annotations

import re
from datetime import datetime, time, timedelta, timezone

try:  # zoneinfo is stdlib; tzdata may be absent on minimal systems
    from zoneinfo import ZoneInfo

    _PT = ZoneInfo("America/Los_Angeles")
    _ET = ZoneInfo("America/New_York")
except Exception:  # pragma: no cover - fallback for tzdata-less hosts
    _PT = timezone(timedelta(hours=-8))  # PST; correct for December dates
    _ET = timezone(timedelta(hours=-5))  # EST

IST = timezone(timedelta(hours=5, minutes=30), name="IST")

_MONTHS = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10, "nov": 11, "november": 11, "dec": 12, "december": 12,
}
_WEEKDAYS = {
    "monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3,
    "friday": 4, "saturday": 5, "sunday": 6,
}
_TZ = {
    "IST": IST, "UTC": timezone.utc, "GMT": timezone.utc,
    # PT/ET are zone names: DST-aware via ZoneInfo. PST/PDT/EST/EDT
    # are explicit offset abbreviations: fixed, whatever the season.
    "PT": _PT, "PST": timezone(timedelta(hours=-8)),
    "PDT": timezone(timedelta(hours=-7)),
    "ET": _ET, "EST": timezone(timedelta(hours=-5)),
    "EDT": timezone(timedelta(hours=-4)),
}

_DEADLINE_WORDS = (
    "deadline", "due", "submit", "submission", "closes", "closing", "close",
    "last date", "register by", "registration closes", "apply by", "ends",
    "expiry", "expires", "before", "by ",
)
_DISTRACTOR_WORDS = (
    "issued", "published", "valid from", "starts", "starting", "begins",
    "dated", "announced", "posted", "released", "from ",
    "registered", "opens", "opening",
)

_TIME = r"(?P<h>\d{1,2})(?::(?P<min>\d{2}))?\s*(?P<ampm>am|pm)?"
_TZTOK = r"(?P<tz>IST|UTC|GMT|PST|PDT|PT|EST|EDT|ET)?"

_PATTERNS = [
    # 2026-12-05 [14:00] [IST]
    re.compile(
        r"(?P<y>\d{4})-(?P<m>\d{1,2})-(?P<d>\d{1,2})"
        r"(?:[ T]" + _TIME + r")?\s*" + _TZTOK, re.I),
    # 5 Dec 2026 [11:59 PM] [IST]  /  5th December 2026
    re.compile(
        r"(?P<d>\d{1,2})(?:st|nd|rd|th)?\s+(?P<mon>[A-Za-z]{3,9})\.?\s+(?P<y>\d{4})"
        r"(?:,?\s*(?:at\s*)?" + _TIME + r")?\s*" + _TZTOK, re.I),
    # Dec 5, 2026 / December 5 2026
    re.compile(
        r"(?P<mon>[A-Za-z]{3,9})\.?\s+(?P<d>\d{1,2})(?:st|nd|rd|th)?,?\s+(?P<y>\d{4})"
        r"(?:,?\s*(?:at\s*)?" + _TIME + r")?\s*" + _TZTOK, re.I),
    # 05/12/2026 — Indian DD/MM/YYYY
    re.compile(
        r"(?P<d>\d{1,2})/(?P<m>\d{1,2})/(?P<y>\d{4})"
        r"(?:,?\s*(?:at\s*)?" + _TIME + r")?\s*" + _TZTOK, re.I),
    # 12:00 PM PT on 1 Dec 2026 — time-first (credit-request style)
    re.compile(
        _TIME + r"\s+" + _TZTOK + r"\s+on\s+"
        r"(?P<d>\d{1,2})(?:st|nd|rd|th)?\s+(?P<mon>[A-Za-z]{3,9})\.?\s+(?P<y>\d{4})", re.I),
    # 4-6 Dec [2026] — date range; the range END is the deadline.
    # The optional year group is named y2 so find_deadline can tell a
    # year-less match (infer the year) from a full-date match.
    re.compile(
        r"(?P<d1>\d{1,2})\s*[-–—]\s*(?P<d>\d{1,2})(?:st|nd|rd|th)?\s+"
        r"(?P<mon>[A-Za-z]{3,9})\.?(?:\s+(?P<y2>\d{4}))?"
        r"(?:,?\s*(?:at\s*)?" + _TIME + r")?\s*" + _TZTOK, re.I),
    # Year-less forms — real circulars omit the year ("close 6 Dec").
    # The negative lookahead keeps these from re-matching full dates.
    re.compile(
        r"(?P<d>\d{1,2})(?:st|nd|rd|th)?\s+(?P<mon>[A-Za-z]{3,9})\.?"
        r"(?!\s*,?\s*\d{4})"
        r"(?:,?\s*(?:at\s*)?" + _TIME + r")?\s*" + _TZTOK, re.I),
    re.compile(
        r"(?P<mon>[A-Za-z]{3,9})\.?\s+(?P<d>\d{1,2})(?:st|nd|rd|th)?(?![\d:])"
        r"(?!\s*,?\s*\d{4})"
        r"(?:,?\s*(?:at\s*)?" + _TIME + r")?\s*" + _TZTOK, re.I),
    re.compile(
        _TIME + r"\s+" + _TZTOK + r"\s+on\s+"
        r"(?P<d>\d{1,2})(?:st|nd|rd|th)?\s+(?P<mon>[A-Za-z]{3,9})\.?"
        r"(?!\s*,?\s*\d{4})", re.I),
]

_RELATIVE = [
    (re.compile(r"\bday after tomorrow\b", re.I), 2),
    (re.compile(r"\btomorrow\b", re.I), 1),
    (re.compile(r"\btoday\b", re.I), 0),
    (re.compile(r"\bin\s+(\d{1,3})\s+days?\b", re.I), None),
    (re.compile(r"\bnext\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b", re.I), "weekday"),
]


def _build_dt(y, m, d, h, minute, ampm, tzname) -> datetime | None:
    try:
        hour = int(h) if h else 23
        mins = int(minute) if minute else (59 if not h else 0)
        if ampm:
            a = ampm.lower()
            if a == "pm" and hour != 12:
                hour += 12
            elif a == "am" and hour == 12:
                hour = 0
        tz = _TZ.get((tzname or "IST").upper(), IST)
        return datetime(int(y), int(m), int(d), hour, mins, tzinfo=tz).astimezone(IST)
    except (ValueError, TypeError):
        return None


def _score(text: str, start: int, end: int) -> int:
    window = text[max(0, start - 70): end + 30].lower()
    score = 0
    for w in _DEADLINE_WORDS:
        if w in window:
            score += 5
    for w in _DISTRACTOR_WORDS:
        if w in window:
            score -= 6
    return score


def _is_decoy(text: str, start: int) -> bool:
    """True when a distractor word introduces this date ("Issued on
    28 Nov", "Registered on 1 Dec"). The distractor sits immediately
    before the date; a deadline word further away in the same notice
    does not rescue it. Decoy dates are excluded from other_dates so
    surfacing secondary deadlines never resurrects them."""
    prefix = text[max(0, start - 25):start].lower()
    return any(w in prefix for w in _DISTRACTOR_WORDS)


def find_deadlines(text: str, now: datetime) -> list[tuple[datetime, str]]:
    """All deadlines in a notice, operative one first (REQ-2.9).

    Returns [(deadline in IST, raw matched text), ...]: element 0 is
    the operative deadline (highest keyword score; ties: explicit
    time beats date-only, then the latest date wins), the rest are
    secondary deadlines in chronological order, deduped by instant.
    Decoy dates (distractor-introduced, or scored out entirely) are
    excluded. Relative phrases yield a single-element list. Returns
    [] when no deadline can be found.
    """
    candidates: list[tuple[int, bool, datetime, str, bool]] = []
    for pat in _PATTERNS:
        for match in pat.finditer(text):
            g = match.groupdict()
            month = int(g["m"]) if g.get("m") else _MONTHS.get((g.get("mon") or "").lower()[:9])
            if not month:
                month = _MONTHS.get((g.get("mon") or "").lower()[:3])
            if not month:
                continue
            year = g.get("y") or g.get("y2")
            if year:
                dt = _build_dt(year, month, g.get("d"), g.get("h"),
                               g.get("min"), g.get("ampm"), g.get("tz"))
            else:
                # Year-less date: infer from "now". A date more than
                # ~6 months in the past is read as next year's (a
                # January deadline announced in December); a recent
                # past date stays past so overdue cards stay overdue.
                dt = _build_dt(now.astimezone(IST).year, month, g.get("d"),
                               g.get("h"), g.get("min"), g.get("ampm"), g.get("tz"))
                if dt and dt < now.astimezone(IST) - timedelta(days=182):
                    dt = _build_dt(now.astimezone(IST).year + 1, month, g.get("d"),
                                   g.get("h"), g.get("min"), g.get("ampm"), g.get("tz"))
            if dt:
                candidates.append((_score(text, match.start(), match.end()),
                                   bool(g.get("h")), dt, match.group(0).strip(),
                                   _is_decoy(text, match.start())))
    if candidates:
        candidates.sort(key=lambda c: (c[0], c[1], c[2]), reverse=True)
        # Highest keyword score wins. Ties: a match carrying an explicit
        # time beats a date-only match ("01:30 IST on 2 Dec" over the
        # bare "2 Dec" inside it), then the latest date wins (a notice's
        # operative deadline is rarely its earliest date).
        best = candidates[0]
        if best[0] > -6:
            ranked = [(best[2], best[3])]
            seen = {best[2]}
            others = []
            for score, _has_time, dt, raw, decoy in candidates[1:]:
                if dt in seen or decoy or score <= -6:
                    continue
                seen.add(dt)
                others.append((dt, raw))
            others.sort(key=lambda item: item[0])
            return ranked + others

    for pat, offset in _RELATIVE:
        match = pat.search(text)
        if not match:
            continue
        base = now.astimezone(IST).date()
        if offset == "weekday":
            target = _WEEKDAYS[match.group(1).lower()]
            delta = (target - base.weekday()) % 7 or 7
            day = base + timedelta(days=delta)
        elif offset is None:
            day = base + timedelta(days=int(match.group(1)))
        else:
            day = base + timedelta(days=offset)
        return [(datetime.combine(day, time(23, 59), tzinfo=IST), match.group(0))]
    return []


def find_deadline(text: str, now: datetime) -> tuple[datetime | None, str]:
    """Return (operative deadline in IST, raw matched text) or (None, '')."""
    found = find_deadlines(text, now)
    return found[0] if found else (None, "")
