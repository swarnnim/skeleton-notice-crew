# Design — .ics calendar export

## Overview

A new skeleton module, `skeleton/notice_crew/ics.py`, renders `Notice`
cards to RFC 5545 text and parses that text back for verification.
Apps call it exactly like the Markdown/JSON/HTML renderers; the only
app-visible change is two extra outputs in `main()`.

```
board (list[Notice]) ──► render_ics ──► board.ics        (all dated cards)
one Notice           ──► ics_for_notice ──► cards/<slug>.ics
board.ics            ──► parse_ics ──► [events]           (round-trip check)
```

## Components

| Piece | Responsibility |
|---|---|
| `escape_text` | RFC 5545 §3.3.11 escaping (backslash first, then `;`, `,`, newlines) |
| `fold_line` | Fold a content line to ≤75-octet physical lines, UTF-8 safe |
| `_uid` | `sha1(board|title|deadline)[:16]@skeleton-notice-crew` — stable across re-exports |
| `_event_lines` | One `VEVENT`: UID, DTSTAMP, DTSTART, DTEND (+30 min), SUMMARY, DESCRIPTION, CATEGORIES, STATUS |
| `render_ics` | Whole-board calendar; undated notices skipped, count in `X-SKELETON-SKIPPED-UNKNOWN` |
| `ics_for_notice` | Single-card calendar; `ValueError` when the notice has no deadline |
| `parse_ics` | Unfold + unescape + component split → event dicts (verification, not a general RFC parser) |
| `card_slug` | Filesystem-safe per-card filename stem, deduplicated by the caller |

## Key decisions

1. **UTC on the wire.** Deadlines are IST internally; `DTSTART` is
   emitted in UTC (`20261204T220000Z` for 5 Dec 03:30 IST) so every
   calendar app renders the correct local time. No `VTIMEZONE` needed.
2. **DTEND = DTSTART + 30 min.** A deadline is an instant; a short
   event block is how calendar apps display it usefully.
3. **Deterministic UID + injectable DTSTAMP.** Same board in → same
   file out (given the same `now`), which keeps the demo and tests
   stable and makes re-import idempotent. The UID seed includes
   source + raw deadline text so distinct notices sharing a title
   and deadline never merge (judge-fix pass).
6. **Alarms fire before the deadline.** Every event carries
   `VALARM`s at -1 day and -1 hour; an event that only fires at the
   deadline instant is a missed deadline with extra steps. The
   round-trip parser skips `VALARM` sub-components so alarm
   descriptions never overwrite event descriptions. (ICS-6,
   judge-fix pass.)
4. **Round-trip parser ships with the feature.** "Valid .ics" is
   claimed only because `parse_ics` reads the output back and tests
   compare deadlines, titles and descriptions field by field.
5. **Unknown deadlines never become fake events.** They are excluded
   and counted; inventing a date would break the product promise
   ("no deadline hides" cuts both ways — no invented deadlines).

## Error handling

- `ics_for_notice` on an undated notice → `ValueError` with the title.
- `parse_ics` on text without `VCALENDAR` → `ValueError`.
- Long titles/descriptions → folded, never truncated.

## Testing strategy

`tests/test_ics.py` (stdlib `unittest`): structure (one VEVENT per
dated card), IST→UTC conversion, DTEND offset, escaping round-trip
(commas, semicolons, backslashes, newlines, emoji), 75-octet folding,
UID stability/uniqueness, empty board, undated-card refusal, injected
DTSTAMP, and an end-to-end app run asserting `board.ics` + `cards/`
files exist and parse.
