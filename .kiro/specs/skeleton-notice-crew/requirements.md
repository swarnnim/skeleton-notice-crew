# Requirements — Skeleton Notice Crew

## Introduction

Skeleton Notice Crew is a reusable skeleton that turns plain-text notices
(college circulars, hackathon emails, club messages) into a sorted action
board: every notice becomes a card with a deadline in IST, a category, an
urgency band and one concrete next action. The skeleton is proven by two
distinct applications built on it without changing the core:

1. **Haunted Deadline Board** — for students (exams, assignments,
   hackathons, registrations, fees).
2. **Graveyard Shift Board** — for clubs and event crews (shifts, venues,
   RSVPs, equipment, events).

This spec follows Kiro's spec-driven workflow: requirements first (this
file), then design, then tasks. Acceptance criteria use EARS notation
(WHEN / IF … THE SYSTEM SHALL …) so each one maps to a test.

## Glossary

- **Notice** — one plain-text announcement (email body, circular, message).
- **Board** — the sorted set of notice cards, rendered as Markdown, JSON
  or a self-contained HTML page.
- **Skeleton** — the shared pipeline: extract → find deadline → score
  urgency → render. Apps supply vocabulary only.
- **IST** — Asia/Kolkata, UTC+05:30. All deadlines are normalised to IST.

## Requirement 1 — Notice ingestion and field extraction

**User story:** As a student drowning in circulars, I want each notice
turned into a card with a title, source and category, so I can scan my
obligations in seconds.

### Acceptance criteria

1. WHEN a notice contains a `Subject:` line, THE SYSTEM SHALL use it as
   the card title.
2. WHEN a notice has no `Subject:` line, THE SYSTEM SHALL use its first
   non-empty line as the title.
3. WHEN a notice contains a `From:` / `Source:` / `Organiser:` line, THE
   SYSTEM SHALL record it as the source; otherwise the source SHALL be
   "Unknown source".
4. THE SYSTEM SHALL classify each notice into exactly one category from
   the app's keyword map, choosing the category with the most keyword
   hits, or "general" when nothing matches.
5. THE SYSTEM SHALL skip empty notices instead of emitting blank cards.
6. THE SYSTEM SHALL match category keywords as whole words, never as
   substrings: "latest" SHALL NOT count as "test", "example" SHALL
   NOT count as "exam", and "AutoPay" SHALL NOT count as "pay".
   *(Added in the 2 Dec judge-fix pass — see BUILD-LOG.md.)*

## Requirement 2 — Deadline extraction and IST normalisation

**User story:** As a student in India entering global hackathons, I want
every deadline converted to IST, so "2:00 PM PT" never tricks me into
missing a submission.

### Acceptance criteria

1. THE SYSTEM SHALL parse ISO dates, `5 Dec 2026`, `December 5, 2026`,
   Indian `DD/MM/YYYY`, ordinal dates (`5th December 2026`), and
   time-first forms (`12:00 PM PT on 1 Dec 2026`).
2. WHEN a deadline carries a timezone token (IST, UTC, GMT, PT, ET and
   variants), THE SYSTEM SHALL convert it to IST; `4 Dec 2026 2:00 PM PT`
   SHALL become `5 Dec 2026 03:30 IST`.
3. WHEN a date has no time, THE SYSTEM SHALL treat it as 23:59 IST that day.
4. WHEN a notice contains several dates, THE SYSTEM SHALL prefer the date
   nearest a deadline keyword (due, closes, submit by, last date, …) and
   SHALL penalise dates near distractor words (issued, published, valid
   from, begins, …).
5. THE SYSTEM SHALL resolve relative phrases (`today`, `tomorrow`, `day
   after tomorrow`, `in N days`, `next <weekday>`) against an injectable
   current time.
6. WHEN no date can be found, THE SYSTEM SHALL mark the card
   `unknown` and flag it for manual verification rather than guessing.
7. WHEN a date omits the year (`close 6 Dec, 11:55 PM IST`), THE
   SYSTEM SHALL infer the year from the current time, rolling to
   next year when the date would otherwise be more than ~6 months
   in the past; a recent past date SHALL stay past. *(Added in the
   1 Dec build session after Swarnnim's real notices exposed the
   gap — see BUILD-LOG.md.)*
8. WHEN a notice gives a date range (`4-6 Dec`), THE SYSTEM SHALL
   use the range end as the deadline. *(Added in the build session.)*
9. WHEN a notice contains more than one genuine deadline, THE SYSTEM
   SHALL keep the operative deadline on the card and SHALL surface
   the others as secondary dates ("Also in this notice: …") in
   every output format; dates introduced by a distractor word
   ("Issued on", "Registered on") SHALL NOT surface. *(Added in
   the 2 Dec judge-fix pass.)*
10. WHEN a deadline names an explicit offset abbreviation (PST, PDT,
    EST, EDT), THE SYSTEM SHALL apply that fixed offset in every
    season; only the zone names PT/ET SHALL follow DST rules.
    *(Added in the 2 Dec judge-fix pass.)*

## Requirement 3 — Urgency scoring and spooky tagging

**User story:** As a procrastinator with a Halloween streak, I want each
card banded by urgency with a memorable spooky tag, so the dangerous
deadlines are impossible to ignore.

### Acceptance criteria

1. THE SYSTEM SHALL band deadlines as: overdue (< now), critical
   (≤ 24h), urgent (≤ 72h), soon (≤ 7 days), later (> 7 days), unknown
   (no deadline).
2. THE SYSTEM SHALL sort the board earliest-deadline-first, with unknown
   deadlines last.
3. THE SYSTEM SHALL attach the app's spooky tag for the card's urgency
   band, and the plain urgency word with its meaning ("critical · due
   within 24h") SHALL be shown on the card beside the tag, together
   with a human countdown ("in 2 days", "overdue by 5h") — spooky
   must never hide meaning. *(Countdown + on-card plain band added
   in the 2 Dec judge-fix pass.)*

## Requirement 4 — Board rendering

**User story:** As a judge or teammate, I want the board as Markdown for
notes, JSON for tools, and an HTML page I can open anywhere.

### Acceptance criteria

1. THE SYSTEM SHALL render the board grouped by urgency band in Markdown,
   JSON and a single self-contained HTML file (inline CSS, no JavaScript,
   no external assets).
2. THE SYSTEM SHALL HTML-escape all notice text in the HTML board;
   notices are untrusted input.
3. WHEN the board is empty, THE SYSTEM SHALL render an explicit
   "no notices" message instead of a blank page.
4. THE SYSTEM SHALL show each card's audit trail: the raw text the
   deadline was parsed from ("Parsed from: …") and any secondary
   deadlines (REQ-2.9), in Markdown and HTML; the HTML board SHALL
   declare a mobile viewport. *(Added in the 2 Dec judge-fix pass.)*

## Requirement 5 — Skeleton reuse contract (Skeleton Crew proof)

**User story:** As a Skeleton Crew entrant, I want one tested skeleton to
power two visibly different apps, so versatility is demonstrated, not
claimed.

### Acceptance criteria

1. THE SYSTEM SHALL keep all parsing, scoring, rendering and CLI
   logic in the skeleton (one shared runner); an app SHALL configure
   only name, tagline, category keywords, next-action templates,
   spooky tags, section titles and accent colour, plus a minimal
   entry point onto the shared runner. *(Shared runner made literal
   in the 2 Dec judge-fix pass.)*
2. THE SYSTEM SHALL ship two distinct applications (student deadlines;
   club/event crew) in separate folders, both running on the unmodified
   skeleton.
3. WHEN the same notice text is fed to both apps, THE SYSTEM SHALL
   produce app-appropriate categories, actions and tags.

## Requirement 6 — Zero-cost, offline operation

**User story:** As a student with no budget, I want the whole system to
run offline with no API keys.

### Acceptance criteria

1. THE SYSTEM SHALL use only the Python standard library.
2. THE SYSTEM SHALL make no network calls and require no credentials.
3. THE SYSTEM SHALL be runnable and testable without Kiro installed
   (Kiro is the development environment, not a runtime dependency).
