# Design — Skeleton Notice Crew

## Overview

A three-stage pipeline with a strict split between the **skeleton**
(shared, tested core) and **apps** (vocabulary + presentation identity).
The skeleton never imports app code; apps import the skeleton and pass a
`BoardConfig`. This is what makes the Skeleton Crew claim checkable: diff
the two app folders and only configuration changes.

```
notice text ──► extract ──► find deadline ──► score urgency ──► render
                (title,      (IST-normalised,  (bands,          (Markdown /
                 source,      keyword-scored)   spooky tag)      JSON / HTML)
                 category)
```

## Architecture

| Component | File | Responsibility |
|---|---|---|
| Models | `skeleton/notice_crew/models.py` | `Notice` card; `BoardConfig` (the app contract) |
| Dates | `skeleton/notice_crew/dates.py` | Date patterns, timezone conversion to IST, keyword scoring, relative dates |
| Extract | `skeleton/notice_crew/extract.py` | Title/source/category extraction, excerpts |
| Scoring | `skeleton/notice_crew/scoring.py` | Urgency bands, board sort order |
| Pipeline | `skeleton/notice_crew/pipeline.py` | `parse_notice`, `build_board` |
| Board | `skeleton/notice_crew/board.py` | Markdown / JSON / HTML renderers |
| CLI | `skeleton/notice_crew/cli.py` | One shared `run_app` runner for every app |
| Apps | `apps/<app>/app.py` | One `BoardConfig` + a minimal entry point per application |

## Data models

`Notice`: title, source, deadline (aware datetime in IST or `None`),
category, urgency, next_action, spooky_tag, excerpt, deadline_text (the
raw matched text, kept for auditability), other_dates (secondary
deadlines from the same notice, REQ-2.9).

`BoardConfig`: name, tagline, category_keywords, category_actions,
spooky_tags, section_titles, accent, default_action.

## Key design decisions

1. **Keyword-scored date selection.** Notices routinely contain an issue
   date *and* a deadline. Each candidate date is scored by words in a
   ±70-character window: deadline words add, distractor words subtract.
   Ties break toward a match carrying an explicit time, then toward
   the later date. *(Build session: the explicit-time tie-break was
   added after a time-first notice, "01:30 IST on 2 Dec", lost to the
   bare "2 Dec" inside it.)*
1b. **Year-less dates and ranges.** Real circulars write "close 6 Dec"
   with no year. The year is inferred from the injected `now`
   (rolling forward past ~6 months), and ranges ("4-6 Dec") resolve
   to the range end. *(Build session, tests-first from Swarnnim's
   real notices; see BUILD-LOG.md.)*
1c. **Secondary deadlines are surfaced.** `find_deadlines` returns the
   operative deadline plus every other genuine deadline in the
   notice; decoys (a distractor word immediately before the date —
   "Issued on", "Registered on") are excluded. Cards render the
   extras as "Also in this notice: …" so a team-formation close is
   never hidden behind a submission close. *(Judge-fix pass.)*
1d. **Explicit offsets vs zone names.** PST/PDT/EST/EDT are fixed
   offsets; PT/ET go through `ZoneInfo` DST rules. "11:00 PM PST"
   in July is UTC-8. *(Judge-fix pass.)*
2. **Date-only = 23:59 IST.** "Last date: 5 Dec" means the end of 5 Dec
   for an Indian student; documented and tested.
3. **Injectable `now`.** Every entry point accepts a fixed current time,
   so tests and the demo video are deterministic.
4. **Spooky tags are decoration, never replacement.** The plain urgency
   band with its meaning ("critical · due within 24h") and a human
   countdown sit on every card beside the tag, in Markdown and HTML
   as well as JSON; the tag adds the Halloween voice without hiding
   meaning. *(On-card plain band + countdown: judge-fix pass.)*
5. **HTML board is one static file.** Inline CSS, no JavaScript, all
   notice text escaped. It opens from disk and demos cleanly on video.

## Error handling

- Unparseable or missing dates → `urgency = unknown`, tag flags manual
  verification; the card still renders.
- Empty notices are skipped; an empty board renders an explicit message.
- Invalid calendar dates (e.g. `31/02/2026`) are rejected by the date
  builder and treated as no date.
- Missing `tzdata` falls back to fixed PST/EST offsets (correct for
  December deadlines) instead of crashing.

## Testing strategy

- **Unit tests** (`tests/test_notice_crew.py`, stdlib `unittest`):
  every date format, PT/UTC→IST conversion, distractor rejection,
  relative dates, urgency band boundaries, extraction, sorting,
  HTML escaping, JSON round-trip, and end-to-end runs of both apps on
  their sample notices.
- **Property-based tests** (`tests/test_properties.py`, seeded stdlib
  `random` — no third-party PBT library, keeping REQ-6): the four
  properties above, plus year-less-date placement, urgency-band
  monotonicity, JSON round-trip, determinism, and the `.ics`
  render→parse round-trip. First run caught a wrong test oracle
  (fixed PST offset vs DST-aware parser); the parser was correct —
  recorded in BUILD-LOG.md.
- **Hook tests** (`tests/test_hook.py`): the test-on-save hook
  definition parses, its patterns point at real folders, and the
  runner (`.kiro/hooks/run-tests.py`) reports green/red correctly.

## Alternatives considered

- **LLM-based extraction** — rejected: costs money/credits per notice,
  non-deterministic, untestable offline. Regex + scoring is free and
  auditable; an LLM polish step can be added later behind the same spec.
- **Single app with a theme switch** — rejected: Skeleton Crew requires
  two distinct applications in separate folders; two real domains
  (students vs event crews) prove more than a recolour.
- **Web framework backend** — rejected for the hackathon window: static
  HTML output demos identically and removes hosting/login risk.
