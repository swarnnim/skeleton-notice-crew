# Build log — Skeleton Notice Crew

This file exists so the Devpost Kiro write-up can be exact. It records
what the starter contained, what the 1 Dec 2026 build session added,
what the 2 Dec judge-fix pass changed, what the tests caught, and
what remains for Swarnnim's own Kiro session. Nothing here is
inflated: if it says "verified", a command was run and its output
checked.

## The starter (commit `187611a`, 1 Dec 2026)

Built earlier the same day, inside the Kiroween submission period:

- Skeleton pipeline: `models`, `dates`, `extract`, `scoring`,
  `pipeline`, `board` (Markdown/JSON/HTML renderers).
- Two apps (Haunted Deadline Board, Graveyard Shift Board), 4 sample
  notices each, deterministic `demo.py`.
- Core spec in `.kiro/specs/skeleton-notice-crew/`
  (requirements/design/tasks 1–10 done), steering files, and a
  starter hook definition (`.kiro/hooks/run-tests.json`, schema
  unverified against Kiro at that point).
- **33 tests**, all green, including a clean-clone run. One starter
  bug was caught by its own tests (comma before a time dropped the
  time) and fixed then.

## The build session (1 Dec 2026, tasks 11–15)

Tests went **33 → 73**, all green at every step below. Every
behaviour change landed tests-first.

### Task 15 first (it drove the rest): Swarnnim's real notices

Added samples 05–08 to the student board from Swarnnim's actual December
deadlines: Innodata submission, Homingo submission window, Kiroween
credit request, Groww SIP. Probing the starter parser with them
exposed real misses, each fixed tests-first:

1. **Year-less dates were invisible.** "close 6 Dec, 11:55 PM IST"
   returned no deadline — and in the Innodata notice the parser
   returned the *registration* date (1 Dec) instead, the exact
   failure this product exists to prevent. Fix: year-less patterns
   with year inference from the injected `now` (roll forward past
   ~6 months; recent past stays past), plus "registered"/"opens"
   distractor words. Spec updated (REQ-2.7).
2. **Date ranges** ("4-6 Dec") now resolve to the range end
   explicitly, including year-less ranges (REQ-2.8).
3. **Two regex/tie-break bugs caught by the new tests:** the
   month-first pattern read the hour of "Dec 12:00" as the day
   (fixed with a lookahead), and a time-first match ("01:30 IST on
   2 Dec") lost to the bare "2 Dec" inside it (fixed: explicit-time
   matches win ties). The same tie-break makes the Kiroween credits
   notice pick the request-close (1 Dec PT → 2 Dec 01:30 IST) over
   the later redeem-by date.
4. **Category tuning (app config only):** "submission" was removed
   from the assignment keywords — real hackathon notices say
   "submissions close" and the generic word outvoted "hackathon".

### Task 12: `.ics` calendar export (spec-first)

New spec `.kiro/specs/ics-calendar-export/` (requirements → design →
tasks), then `skeleton/notice_crew/ics.py`: board export (one VEVENT
per dated card, undated cards skipped and counted), per-card export
(refuses undated cards), RFC 5545 escaping + 75-octet folding,
deterministic UIDs, UTC wire format, and a `parse_ics` round-trip
parser. Both apps now write `board.ics` + `cards/<slug>.ics` with
zero app-logic changes. 17 tests in `tests/test_ics.py`, including
parse-back verification of the generated files (8 student events,
4 crew events; 5 Dec 03:30 IST → `20261204T220000Z`).

### Task 14: property-based tests

`tests/test_properties.py` — seeded stdlib `random` (fixed seed
20261201, no third-party PBT library, keeping the zero-cost/offline
rule). 10 properties × 50–300 generated cases: format→truth parsing
in IST, year-less placement, determinism, board ordering, category/
urgency validity, JSON round-trip, HTML escaping, `.ics` round-trip,
urgency monotonicity, cross-app divergence.

**What PBT caught:** the first run failed on
"Submit by 18 Jul 2026, 11:00 PM PT" — the *test oracle* used a
fixed PST offset (−8) while July Pacific time is PDT (−7). The
parser (ZoneInfo) was correct; the oracle was fixed to be DST-aware.
Recorded honestly: PBT caught a test bug, and in doing so verified
the parser's DST handling across seasons.

### Task 13: test-on-save hook

`.kiro/hooks/run-tests.py` (cross-platform runner: runs the suite,
prints failing test names, mirrors the exit code) + refreshed
`run-tests.json` pointing at it. Verified outside Kiro: full suite
green via the runner; a deliberately bogus target reports red.
`tests/test_hook.py` pins the wiring (JSON parses, patterns point at
real folders, runner green/red behaviour).

### Task 11: steering refresh

Steering audited against the code; stale lines fixed: product
non-goals now record `.ics` export as shipped (sync still out of
scope) and real-notice samples as the test-data standard; tech adds
PBT, hook and RFC 5545 rules plus the year-less rule; structure adds
`ics.py`, the second spec, the four test files, `docs/` and this
log, and the rule that `docs/` is generated, never hand-edited.

### Static hosting prep (working-app URL)

`demo.py` now also regenerates `docs/`: landing page + both board
pages + both `.ics` downloads, with the live test count. Exact
GitHub Pages steps are in `DEVPOST-CHECKLIST.md`. `docs/` is
committed; the repo and Pages site went live on 2 Dec.

## The judge-fix pass (2 Dec 2026, tasks 20–27)

A strict-judge review of the shipped pack found eleven issues; all
were fixed tests-first. Tests went **73 → 81**, green before and
after (verified: `Ran 81 tests ... OK`, plus a clean-clone run).

1. **"Config-only apps" was not literally true.** Both apps carried
   a duplicated ~55-line `main()`. The runner moved into the
   skeleton (`notice_crew/cli.py`); each app is now config plus a
   three-line entry point, and a test asserts both apps share the
   one `run_app` and contain no CLI logic.
2. **Secondary deadlines were silently hidden.** The Innodata
   notice's team-formation close (6 Dec 16:06 IST) sat behind the
   submission close (23:55); the credits notice hid its 4 Dec
   redeem-by date. `find_deadlines` now returns every genuine
   deadline; cards render the extras as "Also in this notice: …"
   in Markdown, HTML, JSON and the `.ics` description. Decoy dates
   ("Issued on", "Registered on") are excluded by a
   distractor-prefix check, so surfacing never resurrects them
   (REQ-2.9).
3. **Category matching had substring false positives.** "latest
   example circular" classified as an exam ("test" in "latest",
   "exam" in "example"). Keywords now match whole words only
   (REQ-1.6). The fix exposed a masked vocabulary gap: the SIP
   sample had been classifying as `fee` only because "pay" fired
   inside "AutoPay"; "sip" and "instalment" are now explicit fee
   keywords in app config.
4. **Explicit PST converted with DST rules.** `PST` mapped to
   `ZoneInfo("America/Los_Angeles")`, so "11:00 PM PST" in July
   converted as PDT — one hour wrong. The mirror image of the
   oracle bug PBT caught in the build session; this time the parser
   had it. PST/PDT/EST/EDT are fixed offsets now; PT/ET stay
   DST-aware (REQ-2.10).
5. **Cards now carry their audit trail:** plain urgency chip
   ("critical · due within 24h"), a human countdown ("in 12h",
   "overdue by 5h"), "Parsed from: …" with the raw deadline text,
   secondary dates, and a mobile viewport on the HTML board.
6. **Calendar events remind in time:** two `VALARM`s per event
   (-1 day, -1 hour); UIDs seed on source + raw deadline text so
   same-title/same-deadline notices no longer merge on re-import;
   the round-trip parser skips `VALARM` blocks (ICS-6).
7. **Naive `--now` means IST** on any machine (it previously
   inherited the judge machine's local timezone); the `Z` suffix is
   accepted on all supported Pythons.
8. **Public-name and privacy sweep:** generated pages say
   "Swarnnim's" (the next `demo.py` run would have reverted the
   landing page to "Sam's"); the SIP sample's amount and fund are
   redacted, disclosed in the sample itself; board footer and
   README Kiro framing now state the pre-session truth (spec
   workflow followed, runner verified outside Kiro, hands-on
   session pending).
9. **Spec truthfulness:** tasks 11–14 split into done (build
   session, outside Kiro) and pending (Swarnnim, in Kiro)
   sub-items; new criteria REQ-1.6, REQ-2.9, REQ-2.10, REQ-4.4 and
   ICS-6 record the fixes.

## What remains for Swarnnim's Kiro session (hands-on evidence)

The sessions above were executed with the spec workflow and
verified by running everything, but the Devpost write-up should
also reflect Swarnnim driving Kiro himself. Concretely, in Kiro
(IDE, CLI or Web) with this repo open:

1. **Steering:** run steering generation/refresh; diff against
   `.kiro/steering/`; keep whichever wording is better and note one
   rule that changed Kiro's output (candidate: "apps change
   vocabulary only").
2. **Spec review:** walk `.kiro/specs/skeleton-notice-crew/` and
   `.kiro/specs/ics-calendar-export/` stage by stage; note one
   moment the spec prevented rework vs vibe coding.
3. **Hook:** recreate the test-on-save hook via the Agent Hooks UI
   (fileSave; patterns `skeleton/**/*.py`, `tests/**/*.py`,
   `apps/**/*.py`; action: run `python3 .kiro/hooks/run-tests.py`).
   Replace `.kiro/hooks/run-tests.json` with the Kiro-generated
   file if the schema differs, save a skeleton file, and confirm
   the hook fires and reports green. Note what it caught, if
   anything.
4. **PBT:** run `tests/test_properties.py` from Kiro; optionally
   ask Kiro to add one more property (e.g. excerpt length bound)
   and record the result.
5. **One small Kiro-built change** to have genuine in-IDE build
   evidence (suggested: a `--format` flag on the shared runner —
   the countdown line was already shipped by the judge-fix pass, so
   do not duplicate it) — spec it in Kiro first, keep the suite
   green, commit separately so the history shows it.
6. Screenshot/record the hook firing for the demo video
   (`demo-video-script.md` 2:10–2:40 segment).

## Remaining for submission (tasks 16–19)

- GitHub: public repo push (sign-in/2FA pending), confirm `/.kiro`
  committed and MIT LICENSE detected; enable Pages per
  `DEVPOST-CHECKLIST.md` and verify the URL signed-out.
- Demo video < 3:00 from `demo-video-script.md`, public on YouTube.
- Devpost: Skeleton Crew + Best Student Project (+ Best Demo
  automatic); Kiro write-up mirroring this log's split.
- Submit before **5 Dec 2026, 03:30 IST** (4 Dec 2:00 PM PT);
  re-open and verify every link.
