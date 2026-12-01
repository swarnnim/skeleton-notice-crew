# Skeleton Notice Crew 🎃

**One skeleton. Two haunted apps. Zero missed deadlines.**

Skeleton Notice Crew turns plain-text notices — college circulars,
hackathon emails, club messages — into a sorted action board. Every
notice becomes a card with a deadline normalised to IST, a category, an
urgency band with a spooky tag, and one concrete next action.

Built for **Kiroween 2026, Skeleton Crew category**, with Kiro's
spec-driven workflow (see `.kiro/specs/skeleton-notice-crew/`).

## The skeleton

```
notice text ──► extract ──► find deadline ──► score urgency ──► render
                (title,      (IST-normalised,  (bands,          (Markdown /
                 source,      keyword-scored)   spooky tag)      JSON / HTML)
                 category)
```

The skeleton (`skeleton/notice_crew/`, Python standard library only)
owns all parsing, scoring and rendering. An application supplies only a
`BoardConfig`: category keywords, next-action templates, spooky tags,
section titles and an accent colour. Deadline handling covers ISO,
`5 Dec 2026`, `December 5, 2026`, Indian `DD/MM/YYYY`, ordinal,
year-less (`close 6 Dec, 11:55 PM IST` — year inferred, January
deadlines roll forward), date ranges (`4-6 Dec` → the 6th) and
relative dates (`tomorrow`, `in 3 days`, `next Friday`), timezone
conversion to IST (Kiroween's own `4 Dec 2:00 PM PT` correctly becomes
`5 Dec 03:30 IST`), and distractor rejection (an "issued on" or
"registered on" date never beats the real deadline). Boards export to
Markdown, JSON, a self-contained HTML page and **iCalendar (`.ics`)**
— one file for the whole board plus one per card, RFC 5545 escaping
and folding, verified by round-trip parsing
(`.kiro/specs/ics-calendar-export/`).

## The two applications

| | Haunted Deadline Board | Graveyard Shift Board |
|---|---|---|
| For | Students | Club / event crews |
| Categories | exam, assignment, hackathon, registration, fee | shift, venue, rsvp, equipment, event |
| Voice | "THE CLOCK STRIKES MIDNIGHT" | "TONIGHT'S HAUNT" |
| Accent | Ghost teal `#16A6A6` | Candle amber `#E8A33D` |

Same skeleton, zero shared app code — that is the Skeleton Crew proof.

## Run it

No dependencies beyond Python 3.11+. No network, no API keys.

```bash
# Both boards from the sample notices (deterministic demo)
python3 demo.py

# One app at a time
PYTHONPATH=skeleton python3 apps/haunted-deadline-board/app.py
PYTHONPATH=skeleton python3 apps/graveyard-shift-board/app.py

# Tests
PYTHONPATH=skeleton python3 -m unittest discover -s tests -v
```

Output lands in `out/<app>/board.md`, `board.json`, `board.html`
(a single self-contained page — open it in any browser), `board.ics`
(import into any calendar app) and `cards/<slug>.ics` (one file per
dated card). `python3 demo.py` also regenerates `docs/`, the GitHub
Pages site used as the working-app URL.

The student board's samples include four of Sam's real December 2026
deadlines (Innodata and Homingo submissions, the Kiroween credit
request, a Groww SIP) alongside the four starter samples — the
year-less-date support exists because those real notices exposed the
gap (see `BUILD-LOG.md`).

## How Kiro was used

- **Spec-driven development:** the build is specified in
  `.kiro/specs/skeleton-notice-crew/` — `requirements.md` (EARS
  acceptance criteria), `design.md` (architecture + correctness
  properties), `tasks.md` (ordered, requirement-cited tasks). Each
  stage was reviewed before implementation.
- **Steering:** `.kiro/steering/product.md`, `tech.md`, `structure.md`
  pin the product promise, the stdlib-only/IST rules and the
  "apps change vocabulary only" contract. Refreshed in the build
  session against the actual code (`.ics` rules, PBT, `docs/`).
- **Agent hooks:** a test-on-save hook (`.kiro/hooks/run-tests.json`
  + runner `.kiro/hooks/run-tests.py`) runs the unit suite whenever
  skeleton/app/test code changes and blocks on red.
- **Testing:** 73 tests cover every requirement: unit + end-to-end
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
> extended through the spec workflow above. `BUILD-LOG.md` records
> exactly what the starter contained, what the build session added
> (`.ics` export, year-less dates, property tests, hook runner, real
> sample notices), and what Sam's own Kiro IDE session verified. The
> Devpost write-up mirrors that split — no inflated claims.

## License

MIT — see `LICENSE`.
