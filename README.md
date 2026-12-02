# Skeleton Notice Crew 🎃

**One skeleton. Two haunted apps. Zero missed deadlines.**

Skeleton Notice Crew turns plain-text notices — college circulars,
hackathon emails, club messages — into a sorted action board. Every
notice becomes a card with a deadline normalised to IST, a category, an
urgency band with a spooky tag, and one concrete next action.

Built for **Kiroween 2026, Skeleton Crew category**, following
Kiro's spec-driven workflow (see `.kiro/specs/skeleton-notice-crew/`);
Swarnnim's hands-on Kiro session reviews and extends it before
submission — `BUILD-LOG.md` records the exact split.

## The skeleton

```
notice text ──► extract ──► find deadline ──► score urgency ──► render
                (title,      (IST-normalised,  (bands,          (Markdown /
                 source,      keyword-scored)   spooky tag)      JSON / HTML)
                 category)
```

The skeleton (`skeleton/notice_crew/`, Python standard library only)
owns all parsing, scoring, rendering and the CLI runner. An
application supplies only a `BoardConfig`: category keywords,
next-action templates, spooky tags, section titles and an accent
colour. Deadline handling covers ISO, `5 Dec 2026`,
`December 5, 2026`, Indian `DD/MM/YYYY`, ordinal, year-less
(`close 6 Dec, 11:55 PM IST` — year inferred, January deadlines
roll forward), date ranges (`4-6 Dec` → the 6th) and relative
dates (`tomorrow`, `in 3 days`, `next Friday`), timezone conversion
to IST (Kiroween's own `4 Dec 2:00 PM PT` correctly becomes
`5 Dec 03:30 IST`; explicit `PST` stays UTC-8 even in July, while
`PT` follows DST), and distractor rejection (an "issued on" or
"registered on" date never beats the real deadline — and never
resurfaces as a secondary date either). A notice with two genuine
deadlines keeps the operative one on the card and lists the rest
under "Also in this notice": the board never hides a date it found.
Every card shows its plain urgency band ("critical · due within
24h"), a human countdown, and the raw text its deadline was parsed
from. Boards export to Markdown, JSON, a self-contained HTML page
and **iCalendar (`.ics`)** — one file for the whole board plus one
per card, RFC 5545 escaping and folding, reminders one day and one
hour before each deadline, verified by round-trip parsing
(`.kiro/specs/ics-calendar-export/`).

## The two applications

| | Haunted Deadline Board | Graveyard Shift Board |
|---|---|---|
| For | Students | Club / event crews |
| Categories | exam, assignment, hackathon, registration, fee | shift, venue, rsvp, equipment, event |
| Voice | "THE CLOCK STRIKES MIDNIGHT" | "TONIGHT'S HAUNT" |
| Accent | Ghost teal `#16A6A6` | Candle amber `#E8A33D` |

Same skeleton, one shared runner — each app is configuration only.
That is the Skeleton Crew proof, and a test enforces it: both apps
call the skeleton's single `run_app`, and neither app file carries
CLI logic of its own.

## Run it

No dependencies beyond Python 3.11+. No network, no API keys. The
app entry points locate the skeleton themselves, so no `PYTHONPATH`
setup is needed on macOS, Linux or Windows:

```bash
# Both boards from the sample notices (deterministic demo)
python3 demo.py

# One app at a time
python3 apps/haunted-deadline-board/app.py
python3 apps/graveyard-shift-board/app.py

# Tests
PYTHONPATH=skeleton python3 -m unittest discover -s tests -v
```

On Windows, use the `py` launcher instead (`py demo.py`,
`py apps\haunted-deadline-board\app.py`); for the test command set
`PYTHONPATH` first (`set PYTHONPATH=skeleton`). One platform note:
timezone conversion uses the standard `zoneinfo` database. Windows
Python without the `tzdata` package falls back to fixed PST/EST
offsets — December PT/ET conversions stay correct, summer ones need
`tzdata` (or any system tz database) for full DST accuracy.

Output lands in `out/<app>/board.md`, `board.json`, `board.html`
(a single self-contained page — open it in any browser), `board.ics`
(import into any calendar app) and `cards/<slug>.ics` (one file per
dated card). `python3 demo.py` also regenerates `docs/`, the GitHub
Pages site used as the working-app URL.

## Try your own notice

1. Save any notice as a `.txt` file in
   `apps/haunted-deadline-board/samples/` (a `Subject:` line becomes
   the card title; everything else is parsed from the body).
2. Run `python3 demo.py`.
3. Open `out/haunted-deadline-board/board.html` — your notice is on
   the board with its deadline in IST, the raw text it was parsed
   from, and any secondary dates the notice contained. A notice
   with no findable date becomes a "VERIFY MANUALLY" card instead
   of crashing or guessing.

The student board's samples include four of Swarnnim's real
December 2026 deadlines (Innodata and Homingo submissions, the
Kiroween credit request, a monthly SIP instalment — amount/fund
redacted for the public repo) alongside the four starter samples —
the year-less-date support exists because those real notices
exposed the gap (see `BUILD-LOG.md`).

## How the Kiro workflow was used

- **Spec-driven development:** the build is specified in
  `.kiro/specs/skeleton-notice-crew/` — `requirements.md` (EARS
  acceptance criteria), `design.md` (architecture + correctness
  properties), `tasks.md` (ordered, requirement-cited tasks). Each
  stage was checked against the previous one before implementation
  began, and every criterion maps to a test.
- **Steering:** `.kiro/steering/product.md`, `tech.md`, `structure.md`
  pin the product promise, the stdlib-only/IST rules and the
  "apps change vocabulary only" contract. Refreshed in the build
  session against the actual code (`.ics` rules, PBT, `docs/`).
- **Agent hooks:** a test-on-save hook definition
  (`.kiro/hooks/run-tests.json`) plus its runner
  (`.kiro/hooks/run-tests.py`) run the unit suite whenever
  skeleton/app/test code changes and block on red. The runner is
  verified green/red outside Kiro; recreating the hook through
  Kiro's Agent Hooks UI is part of Swarnnim's hands-on Kiro session
  (tasks 13b in `tasks.md`).
- **Testing:** 81 tests cover every requirement: unit + end-to-end
  (`test_notice_crew.py`), `.ics` structure/round-trip
  (`test_ics.py`), seeded property-based tests (`test_properties.py`
  — IST normalisation, sort order, HTML escaping, urgency
  monotonicity, cross-app divergence, `.ics` round-trip) and hook
  wiring (`test_hook.py`).
- **Second spec:** the `.ics` export was built spec-first from
  `.kiro/specs/ics-calendar-export/` (requirements → design → tasks
  → implementation), the same workflow as the core skeleton.

> Honesty note for judges: this repository began as a same-day starter
> skeleton (1 Dec 2026, inside the submission period) and was then
> extended through the spec workflow above, including a strict-judge
> fix pass on 2 Dec. `BUILD-LOG.md` records exactly what the starter
> contained, what each later pass added (`.ics` export, year-less
> dates, property tests, hook runner, real sample notices, the
> judge fixes), and what remains for Swarnnim's hands-on Kiro
> session (steering regeneration diff, hook recreation via the
> Agent Hooks UI, one spec-first in-Kiro change). The Devpost
> write-up mirrors that split — no inflated claims.

## License

MIT — see `LICENSE`.
