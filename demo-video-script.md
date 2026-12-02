# Demo video script — Skeleton Notice Crew (2:04, < 3:00)

Format: produced video 1280×720, H.264 + AAC, captions burned in
(sentence-timed), Kokoro narration (af_heart). Frames are
programmatically rendered stills of genuine captured output — a real
`demo.py` run's `board.json` boards, real sample/spec/test file
contents, the real `.ics` export, and real terminal captures of the
hook runner (green and red). No screen recording and no Kiro IDE
footage is implied: the hook runner is shown verified **outside**
Kiro, and recreating it through Kiro's Agent Hooks UI is named as a
pre-submission step (see `VIDEO-FIXES.md`). Total runtime 2:04;
judges are not required to watch past 3:00.

> **Re-render note (2 Dec judge-fix pass):** this script matches the
> re-rendered `demo-video.mp4` sentence for sentence. It carries the
> truthful fallback wording from `VIDEO-FIXES.md` item 1 (no claim
> that the hook fired inside Kiro) and the item 5 fallback closing
> ("Built spec-first for Kiroween 2026"). If Swarnnim's Kiro session
> records the hook firing, swap that clip into the 1:28–1:54 segment
> and switch to the item 1 post-session narration before upload.

## 0:00–0:14 — The haunting (problem)

**On screen:** the eight real sample notice files; then the Kiroween
deadline notice with its deadline line highlighted, and the skeleton
parser's captured output: `parsed "4 Dec 2026 at 2:00 PM PT" -> 05
Dec 2026, 03:30 AM IST`.

**Say:** "Deadlines hide inside notices — and the scariest ones are
in someone else's timezone. Kiroween closes at 2 PM Pacific. For a
student in India, that's 3:30 in the morning. Miss the conversion,
miss the hackathon."

## 0:14–0:31 — The skeleton (spec first)

**On screen:** `.kiro/specs/skeleton-notice-crew/requirements.md`
(EARS criteria) and `tasks.md` (checked tasks), then the four-step
pipeline: extract, find the deadline, score the urgency, render the
board — with both apps shown as vocabulary-only consumers.

**Say:** "So I built Skeleton Notice Crew with Kiro's spec-driven
workflow. Requirements first — every acceptance criterion is
testable. The skeleton does four things: extract, find the deadline,
score the urgency, render the board. Apps only supply vocabulary."

## 0:31–1:07 — App 1: Haunted Deadline Board

**On screen:** the board built from Swarnnim's real December
deadlines, by urgency section. Zooms: the lab report card (issued
28 Nov ignored, 3 Dec deadline found) and the Innodata card
(year-less "6 Dec, 11:55 PM" parsed, "Registered on 1 Dec" ignored,
team-formation close surfaced under "Also in this notice", "Parsed
from" audit line visible); the Kiroween credits card ("1 Dec 12:00
PM PT" → 02 Dec 01:30 IST, chip "critical · due within 24h · in
4h"); then the real `board.ics` — events carrying `TRIGGER:-P1D`
and `TRIGGER:-PT1H` reminders (16 in the file: 8 events × 2).

**Say:** "App one: the Haunted Deadline Board for students — running
on my real December deadlines. It ignores issue dates and finds the
real deadline, even when the notice forgets the year. Two deadlines
in one notice? Both show — the board never hides a date it found.
It converts Pacific time to IST. It bands everything by urgency —
'the clock strikes midnight' means due within 24 hours, and the
card says so in plain words. And one click exports the whole board
to your calendar, reminders included. The spooky tag makes it
memorable; the plain band keeps it honest."

## 1:07–1:28 — App 2: Graveyard Shift Board (the Skeleton Crew proof)

**On screen:** the Graveyard Shift Board (amber accent,
shift/venue/RSVP cards). Then the two `app.py` files side by side —
`BoardConfig` blocks plus the same shared-runner import
(`from notice_crew.cli import run_app`) and the three-line entry
point — with the enforcing test line
`self.assertIs(STUDENT.run_app, CREW.run_app)`.

**Say:** "Same skeleton, completely different job: the Graveyard
Shift Board for club crews — shifts, venues, RSVPs. The only thing
that changed is configuration — one shared runner, and a test proves
neither app carries logic of its own. That's the Skeleton Crew
contract: one tested core, two distinct applications."

## 1:28–1:54 — Kiro evidence (hook + tests)

**On screen:** the steering files; a real terminal capture of
`python3 .kiro/hooks/run-tests.py` → `[hook] tests green (Ran 81
tests …)` and the unittest run (`Ran 81 tests`, `OK`); a real red
capture (`[hook] TESTS FAILING — do not mark the task complete:`,
exit code 1) taken in a scratch copy with one assertion broken —
shipped code untouched, and the frame says so; the hook definition
`.kiro/hooks/run-tests.json` with its own note ("In Kiro, recreate
this hook via the Agent Hooks UI…"); the property-test oracle
comment from `tests/test_properties.py`.

**Say:** "Steering files pin the contract — apps change vocabulary
only. The test runner verifies all 81 tests; the Kiro hook
definition wraps it on save. Verified green — and red when a test
breaks. Recreating it through Kiro's Agent Hooks UI is my named
pre-submission step. The property tests even caught a wrong test
oracle on daylight-saving time; the parser was right."

## 1:54–2:04 — Close

**On screen:** both boards side by side; closing card with repo URL,
Pages URL, "Skeleton Crew · Best Student Project", "81 tests · MIT",
and the author credit.

**Say:** "Skeleton Notice Crew: one skeleton, two haunted apps, zero
missed deadlines. Built spec-first for Kiroween 2026, by Swarnnim
Agnihotri."

## Production notes

- Built only from captured runs of the fixed code (81 tests):
  `demo.py`, `.kiro/hooks/run-tests.py` (green; red in a scratch
  copy), `python3 -m unittest discover -s tests`, and the skeleton
  parser on `samples/01-kiroween-deadline.txt`. Build assets and
  captures live in the goal's `hidden_files/video-build-v2/`.
- `demo.py` uses a fixed "now" (1 Dec 21:00 IST) so on-screen
  urgency bands and countdowns match this script exactly.
- No copyrighted music, no third-party trademarks; narration is
  Kokoro af_heart.
- Export < 3:00 (this cut: 2:04), upload public to YouTube, verify
  the link opens signed-out before pasting it into Devpost.
