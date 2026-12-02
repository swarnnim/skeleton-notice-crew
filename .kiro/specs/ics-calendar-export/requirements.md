# Requirements — .ics calendar export

## Introduction

Skeleton Notice Crew boards are only useful if the deadlines reach the
calendar the student actually checks. This feature adds iCalendar
(RFC 5545) export: one `.ics` file for the whole board (import once,
every dated card becomes a calendar event) and one `.ics` per card
(share or import a single deadline). It is the first feature added
through the spec workflow after the starter skeleton (see
`../skeleton-notice-crew/tasks.md`, task 12), and it must obey the
skeleton contract: rendering lives in `skeleton/`, apps change nothing
but configuration.

## Glossary

- **VEVENT** — one calendar event inside an `.ics` file.
- **DTSTART / DTEND** — event start/end, emitted in UTC (`Z` suffix).
- **DTSTAMP** — when the file was generated; injectable for tests.
- **UID** — stable event identity; re-importing the same board must
  update the same events, not duplicate them.

## Requirement ICS-1 — Board calendar export

**User story:** As a student, I want my whole board as one calendar
file, so every deadline lands in my calendar app in one import.

### Acceptance criteria

1. WHEN a board is exported, THE SYSTEM SHALL emit a valid
   `VCALENDAR` (`VERSION:2.0`, `PRODID`, `CALSCALE:GREGORIAN`) with
   exactly one `VEVENT` per notice that has a deadline.
2. THE SYSTEM SHALL emit each event's `DTSTART` as the notice deadline
   converted to UTC and `DTEND` 30 minutes later.
3. THE SYSTEM SHALL include the notice title as `SUMMARY` and the next
   action, source, category, urgency band and original deadline text
   in `DESCRIPTION`, with the category also as `CATEGORIES`.
4. WHEN the board is empty, THE SYSTEM SHALL still emit a valid
   calendar with zero events.

## Requirement ICS-2 — Per-card export

**User story:** As a student, I want one `.ics` file per card, so I can
share a single deadline (e.g. in a team chat) without the whole board.

### Acceptance criteria

1. WHEN a single dated notice is exported, THE SYSTEM SHALL emit a
   calendar containing exactly that notice's `VEVENT`.
2. WHEN a notice has no deadline, THE SYSTEM SHALL refuse per-card
   export (there is nothing to put on a calendar) and SHALL exclude
   the notice from board export while reporting the skipped count.

## Requirement ICS-3 — RFC 5545 text safety

**User story:** As a judge importing the file, I want it to parse in
real calendar apps even when notice text contains commas, semicolons
or very long titles.

### Acceptance criteria

1. THE SYSTEM SHALL escape backslash, semicolon, comma and newlines
   in all text values per RFC 5545 §3.3.11.
2. THE SYSTEM SHALL fold content lines so no physical line exceeds
   75 octets, without splitting a multi-byte UTF-8 character.
3. THE SYSTEM SHALL provide a parser that reads its own output back
   (unfolding + unescaping) so validity is testable by round-trip.

## Requirement ICS-4 — Determinism and stable identity

**User story:** As a student re-importing an updated board, I want the
same events updated, not duplicated.

### Acceptance criteria

1. THE SYSTEM SHALL derive each `UID` deterministically from board
   name, notice title, source, raw deadline text and deadline, so
   re-exporting an unchanged board yields identical UIDs while two
   distinct notices sharing a title and deadline stay distinct.
   *(Seed strengthened in the 2 Dec judge-fix pass.)*
2. THE SYSTEM SHALL accept an injectable generation time for
   `DTSTAMP`, so tests and the demo are deterministic.

## Requirement ICS-5 — Skeleton contract

1. THE SYSTEM SHALL implement export in the skeleton; both apps SHALL
   gain `.ics` output (board file + per-card files) with no app-code
   changes beyond calling the renderer.
2. THE SYSTEM SHALL use only the Python standard library and make no
   network calls (REQ-6 of the core spec still applies).

## Requirement ICS-6 — Reminders that arrive in time

**User story:** As a student importing the board, I want reminders
*before* each deadline, not an event that only fires at the deadline
instant itself.

### Acceptance criteria

1. THE SYSTEM SHALL attach two `VALARM` reminders to every `VEVENT`:
   `TRIGGER:-P1D` (one day before) and `TRIGGER:-PT1H` (one hour
   before), each `ACTION:DISPLAY` with the notice title as its
   description.
2. WHEN a notice has secondary deadlines (core REQ-2.9), THE SYSTEM
   SHALL list them in the event `DESCRIPTION` ("Also in this
   notice: …").
3. THE round-trip parser (ICS-3.3) SHALL skip `VALARM`
   sub-components so alarm descriptions never overwrite the event
   description.

*(Added in the 2 Dec judge-fix pass.)*
