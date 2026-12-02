# Demo video script — Skeleton Notice Crew (< 3:00)

Format: produced video 1280×720, captions burned in (sentence-timed),
Kokoro narration. Frames are programmatically rendered stills of
genuine captured output (real `demo.py` run, real board JSON, real
`.ics` parse-back, real hook-runner output) — no screen recording
and no Kiro IDE footage is implied. Show the project working
end-to-end; judges are not required to watch past 3:00.

> **Re-export note (2 Dec judge-fix pass):** this script is the
> re-render source. `VIDEO-FIXES.md` lists exactly which lines of
> the current cut must change (hook present-tense claim, 73 → 81
> test count, refreshed config-diff still, secondary-deadline
> shot). The "Say" lines below already carry the corrected wording.

## 0:00–0:20 — The haunting (problem)

**On screen:** a messy pile of notice texts (the sample files), then the
Kiroween deadline line highlighted: "4 Dec 2026 at 2:00 PM PT".

**Say:** "Deadlines hide inside notices — and the scariest ones are in
someone else's timezone. Kiroween closes at 2 PM Pacific. For a student
in India, that's 3:30 in the morning. Miss the conversion, miss the
hackathon."

## 0:20–0:50 — The skeleton (spec first)

**On screen:** `.kiro/specs/skeleton-notice-crew/` — flip through
requirements.md (EARS criteria), design.md, tasks.md. Then the pipeline
diagram from the README.

**Say:** "So I built Skeleton Notice Crew with Kiro's spec-driven
workflow. Requirements first — every acceptance criterion is testable.
The skeleton does four things: extract, find the deadline, score the
urgency, render the board. Apps only supply vocabulary."

## 0:50–1:35 — App 1: Haunted Deadline Board

**On screen:** run `python3 demo.py`; open
`out/haunted-deadline-board/board.html`. Zoom on: the Kiroween
credits card at the top (critical — "1 Dec 12:00 PM PT" became
02 Dec 01:30 IST, with the 4 Dec redeem-by date shown as a
secondary), the lab report card (issued 28 Nov, deadline
3 Dec — distractor rejected), the Innodata card (year-less
"6 Dec, 11:55 PM" parsed, registration date ignored, team-formation
close surfaced under "Also in this notice", "Parsed from" audit
line visible), urgency sections with spooky tags and plain bands.
Then click the `.ics` download on the Pages site (`docs/index.html`)
and show the events — with their one-day and one-hour reminders —
in a calendar app.

**Say:** "App one: the Haunted Deadline Board for students — running
on my real December deadlines. It ignores issue dates and finds the
real deadline, even when the notice forgets the year. Two deadlines
in one notice? Both show — the board never hides a date it found.
It converts Pacific time to IST. It bands everything by urgency —
'the clock strikes midnight' means due within 24 hours, and the
card says so in plain words. And one click exports the whole board
to your calendar, reminders included. The spooky tag makes it
memorable; the plain band keeps it honest."

## 1:35–2:10 — App 2: Graveyard Shift Board (the Skeleton Crew proof)

**On screen:** open `out/graveyard-shift-board/board.html` (amber
accent, shift/venue/RSVP cards). Then show the two `app.py` files
side by side — config blocks plus the same shared-runner import;
`git diff`-style: skeleton untouched, and a test enforces it.

**Say:** "Same skeleton, completely different job: the Graveyard Shift
Board for club crews — shifts, venues, RSVPs. The only thing that
changed is configuration — one shared runner, and a test proves
neither app carries logic of its own. That's the Skeleton Crew
contract: one tested core, two distinct applications."

## 2:10–2:40 — Kiro evidence (hook + tests)

**On screen:** the test-on-save hook runner executing in a terminal
(`python3 .kiro/hooks/run-tests.py` → `[hook] tests green (Ran 81
tests …)`), steering files, and the property-test file. NOTE: the
produced video shows the runner verified outside Kiro; it does not
show a Kiro session, which remains Swarnnim's hands-on step
(BUILD-LOG "What remains for Swarnnim's Kiro session", item 6) —
when Swarnnim records the hook firing in Kiro, swap that clip in
here before upload (see `VIDEO-FIXES.md` item 1).

**Say (after the Kiro session, with the hook-firing clip):**
"Steering files keep Kiro inside the contract — apps change
vocabulary only. And in Kiro, the agent hook runs all 81 tests on
every save — watch it fire. Unit, property-based, and calendar
round-trip tests, so the spec stays true while the code grows. The
property tests even caught a wrong test oracle on daylight-saving
time; the parser was right."

**Say (fallback if the session cannot happen — truthful runner
wording):** "Steering files pin the contract — apps change
vocabulary only. The test runner verifies all 81 tests; the Kiro
hook definition wraps it on save. The property tests even caught a
wrong test oracle on daylight-saving time; the parser was right."

## 2:40–2:55 — Close

**On screen:** both boards side by side; repo URL + "Skeleton Crew ·
Best Student Project" text.

**Say:** "Skeleton Notice Crew: one skeleton, two haunted apps, zero
missed deadlines. Built with Kiro for Kiroween 2026."
*(Fallback without the Kiro session: "…Built spec-first for
Kiroween 2026." — see `VIDEO-FIXES.md` item 5.)*

## Production notes

- Record the terminal at a readable font size; pre-run once so paths
  and output are warm.
- Use `demo.py` (fixed "now") so on-screen urgency bands match this
  script exactly.
- No copyrighted music; a free/licensed ambient loop or silence is fine.
- Export < 3:00, upload public to YouTube, verify the link opens
  signed-out before pasting it into Devpost.
