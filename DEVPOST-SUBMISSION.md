# Devpost submission draft — Skeleton Notice Crew (Kiroween 2026)

> **How to use this file:** paste each block below into the matching
> Devpost field. The GitHub repo and Pages links below are live
> (verify each signed-out before pasting); the public video is live at
> https://youtu.be/YC9H_F_tiig (published 2 Dec 2026). One block in "How I built it" is marked
> **[UPDATE AFTER KIRO SESSION]** — swap in the bracketed sentences
> (and the "Built with" line) only after Swarnnim's hands-on Kiro
> session has actually happened; until then the draft states
> plainly that it is pending. Video re-narration items are listed
> in `VIDEO-FIXES.md`. Nothing in this draft claims work that has
> not been done.
> Deadline: **5 Dec 2026, 03:30 IST** (4 Dec 2026, 2:00 PM PT).

---

## Title

Skeleton Notice Crew

## Tagline (elevator pitch, one line)

One skeleton. Two haunted apps. Zero missed deadlines.

## Inspiration

I am a solo engineering diploma student in Ahmedabad, and my December
2026 is a wall of overlapping hackathon deadlines — Innodata, Homingo,
Kiroween itself, a Groww SIP — every one announced in a plain-text
notice or email where the real deadline hides among decoys: the date
the notice was *issued*, the date registration *opened*, a redeem-by
date after the request-by date. Worse, the deadlines arrive in other
people's timezones. Kiroween's own deadline is the perfect trap:
"4 Dec 2026, 2:00 PM PT" is really **5 Dec 2026, 03:30 IST** — read it
carelessly and you submit a day late, or give up a day early.

The notices also write dates the way humans do: "submissions close
6 Dec, 11:55 PM IST" (no year), "submission window 4-6 Dec" (a range),
"01:30 IST on 2 Dec" (time first). A tool that cannot read those
cannot be trusted with the one date that matters. So I built the tool
I needed: paste in notices, get back a sorted action board where every
deadline is normalised to IST, every card carries a category, an
urgency band and one concrete next action — and where the Halloween
layer is functional, not decorative: the spooky tag on a card due
within 24 hours reads "THE CLOCK STRIKES MIDNIGHT", which is exactly
the feeling that gets a procrastinator moving.

## What it does

> **In 30 seconds:** paste plain-text notices in; get a sorted action
> board out — every deadline normalised to IST, categorised,
> urgency-banded with a spooky tag, with one concrete next action
> and a one-click calendar export. One tested skeleton powers two
> distinct apps (students; club/event crews) that differ only in
> configuration. Offline, zero-cost, Python stdlib only. 81 tests
> green from a clean clone.
>
> Try it: open https://swarnnim.github.io/skeleton-notice-crew/ for
> both live boards and `.ics` downloads, or run `python3 demo.py`
> from https://github.com/swarnnim/skeleton-notice-crew and drop
> your own `.txt` notice into `apps/haunted-deadline-board/samples/`.

Skeleton Notice Crew turns plain-text notices — college circulars,
hackathon emails, club messages — into a sorted action board. The
skeleton is a four-stage pipeline:

```
notice text ──► extract ──► find deadline ──► score urgency ──► render
                (title,      (IST-normalised,  (bands,          (Markdown /
                 source,      keyword-scored)   spooky tag)      JSON / HTML /
                 category)                                       .ics)
```

**Deadline intelligence** is the core. The skeleton parses ISO dates,
`5 Dec 2026`, `December 5, 2026`, Indian `DD/MM/YYYY`, ordinal dates
(`5th December 2026`), time-first forms (`12:00 PM PT on 1 Dec 2026`),
**year-less dates** (`close 6 Dec, 11:55 PM IST` — the year is inferred
from today, with January deadlines rolling forward), **date ranges**
(`4-6 Dec` resolves to the 6th) and relative phrases (`tomorrow`,
`in 3 days`, `next Friday`). Timezone tokens (IST, UTC, GMT, PT, ET
and variants) are converted to IST with real DST rules — Kiroween's
`4 Dec 2:00 PM PT` correctly becomes `5 Dec 03:30 IST`. When a notice
contains several dates, the one nearest a deadline keyword ("closes",
"submit by", "last date") wins, and dates near distractor words
("issued on", "registered on", "opens") are penalised — the board
never shows you the registration date dressed up as the deadline.
Notices with two deadlines show both: the operative deadline on the
card, secondary dates under "Also in this notice" — the board never
hides a date it found. Every card also shows the raw text its
deadline was parsed from, so any conversion can be audited at a
glance. If no date can be found, the card is flagged `unknown` for
manual verification rather than guessed.

**Urgency bands** — overdue, critical (≤ 24h), urgent (≤ 72h), soon
(≤ 7 days), later, unknown — sort the board earliest-first, each with
a spooky tag from the app ("THE CLOCK STRIKES MIDNIGHT",
"TONIGHT'S HAUNT") while the plain urgency word and a human
countdown ("in 12h", "overdue by 5h") stay visible beside it, so the
theme never hides meaning.

**Outputs:** Markdown for notes, JSON for tools, a single
self-contained HTML board (inline CSS, no JavaScript, no external
assets — notice text is HTML-escaped, since notices are untrusted
input), and **iCalendar export**: one `board.ics` plus one `.ics` per
dated card, with RFC 5545 escaping and 75-octet line folding,
reminders one day and one hour before each deadline, verified by
parsing the generated files back.

**Two applications, one skeleton, configuration only** — the
Skeleton Crew proof. An app supplies only a `BoardConfig`: category
keywords, next-action templates, spooky tags, section titles and an
accent colour, plus a three-line entry point onto the skeleton's
single shared runner. Everything else — parsing, scoring,
rendering, CLI — lives in the skeleton, and a test enforces the
split: both apps call the same `run_app`, and neither app file
contains CLI logic.

| | Haunted Deadline Board | Graveyard Shift Board |
|---|---|---|
| For | Students | Club / event crews |
| Categories | exam, assignment, hackathon, registration, fee | shift, venue, rsvp, equipment, event |
| Voice | "THE CLOCK STRIKES MIDNIGHT" | "TONIGHT'S HAUNT" |
| Accent | Ghost teal `#16A6A6` | Candle amber `#E8A33D` |

Feed the same notice text to both apps and you get app-appropriate
categories, actions and tags. The student board ships with eight
sample notices, four of them my real December 2026 deadlines
(Innodata and Homingo submissions, the Kiroween credit request, a
monthly SIP instalment — amount/fund redacted for the public repo);
the crew board ships with four club-operations samples.

The whole system is **zero-cost and offline**: Python standard library
only, no network calls, no API keys, no accounts. It runs with
`python3 demo.py` and is testable without Kiro installed — Kiro is
the development environment, not a runtime dependency.

## How I built it

I built this following Kiro's spec-driven workflow, and the
repository shows the working: two specs, three steering files, an
agent-hook definition with its runner, and a build log
(`BUILD-LOG.md`) that records exactly what was built when. I am
deliberately specific below, including what I did *not* use and
what is still pending, because the honest split is the strongest
evidence that the workflow was real.

**Spec-driven development.** The core build is specified in
`.kiro/specs/skeleton-notice-crew/`: `requirements.md` (user stories
with EARS acceptance criteria — "WHEN a notice contains a `Subject:`
line, THE SYSTEM SHALL use it as the card title"), `design.md`
(architecture and correctness properties) and `tasks.md` (ordered,
requirement-cited tasks). Each stage was reviewed before the next
began, and every EARS criterion maps to a test. The `.ics` calendar
export was built the same way, spec-first, from a second spec
(`.kiro/specs/ics-calendar-export/`) — requirements → design → tasks
→ implementation. The spec earned its keep most visibly when reality
broke the parser (below): the fix landed as new requirement criteria
(REQ-2.7 year-less dates, REQ-2.8 ranges) *before* the code changed,
so the tests written from those criteria decided when the fix was
actually done. That is the moment spec-driven development prevented
rework versus vibe coding: without the criteria, "handle year-less
dates" would have been a regex tweak with no definition of correct
year inference; with them, the roll-forward rule (a date more than
~6 months in the past belongs to next year; a recent past date stays
past) was pinned down and testable before implementation.

**Steering.** `.kiro/steering/product.md`, `tech.md` and
`structure.md` pin the product promise, the stdlib-only / IST /
offline rules, and the contract that makes Skeleton Crew work:
**"apps change vocabulary only"** — all parsing, scoring and
rendering stay in the skeleton; an app configures only name, tagline,
category keywords, next-action templates, spooky tags, section
titles and accent colour. That single steering rule shaped every
app-level decision: when real hackathon notices were misclassified,
the fix was a keyword change in app config, not a parser change,
because steering forbade the shortcut. The steering files were
audited against the finished code in the build session and refreshed
(`.ics` recorded as shipped, property-based testing and the hook
runner added to tech rules, `docs/` marked generated-never-edited),
so they describe the repo as it is, not as first imagined.

**Agent hook.** A test-on-save hook (`.kiro/hooks/run-tests.json`
plus the cross-platform runner `.kiro/hooks/run-tests.py`) runs the
full unit suite whenever skeleton, app or test code changes, prints
the failing test names and mirrors the exit code. The runner is
verified: the full suite passes through it, and a deliberately bogus
target reports red; `tests/test_hook.py` pins the wiring (the JSON
parses, its patterns point at real folders, green/red behaviour is
correct). One honest caveat: the hook JSON schema was written before
it could be confirmed against Kiro's own generated format, so the
runner is verified outside Kiro and the hook definition is scheduled
for recreation through Kiro's Agent Hooks UI (see the pending step
below), replacing the JSON if Kiro's schema differs.

**Property-based testing.** `tests/test_properties.py` runs seeded
property-based tests (stdlib `random`, fixed seed 20261201 — no
third-party PBT library, keeping the zero-cost/offline rule): 10
properties × 50–300 generated cases each, covering format→truth
parsing in IST, year-less placement, determinism, board ordering,
category/urgency validity, JSON round-trip, HTML escaping, `.ics`
round-trip, urgency monotonicity and cross-app divergence.

**What I did not use.** No MCP servers, no Kiro powers, no custom
agents. This is a stdlib-only offline tool; external tool integrations
would have been decoration, and claiming them would be false. The
Kiro surface that mattered here was spec-driven development +
steering + the agent hook + property-based testing.

**The honest build split.** The repository began on 1 Dec 2026,
inside the Kiroween submission period, as a starter skeleton (commit
`187611a`): the pipeline (`models`, `dates`, `extract`, `scoring`,
`pipeline`, `board`), both apps with four sample notices each, the
core spec (tasks 1–10), steering files, the starter hook definition
and **33 tests**, all green including a clean-clone run. A build
session later the same day (commit `ceb8332`, tasks 11–15) extended
it through the spec workflow: my four real December notices as new
samples, year-less dates and date ranges (spec updated first),
spec-first `.ics` export, property-based tests, the hook runner, the
steering refresh and the generated `docs/` site — taking the suite
from **33 to 73 tests**. A strict-judge fix pass on 2 Dec (tasks
20–27) then attacked the shipped pack the way a judge would —
diffing the two apps, probing the flagship samples, testing a
summer PST string — and fixed what it found, tests-first: one
shared CLI runner so "configuration only" is literal, secondary
deadlines surfaced instead of hidden, whole-word category matching,
fixed offsets for explicit PST/PDT/EST/EDT, card audit trails,
calendar alarms — taking the suite from **73 to 81 tests**, green at
every step. `BUILD-LOG.md` records this split in full, including
the bugs the tests caught.

**[UPDATE AFTER KIRO SESSION — pending as of this draft.]** The
build above followed Kiro's spec workflow with the artifacts in this
repo; my remaining hands-on step before submitting is a session
driving Kiro myself (IDE) with this repo open: regenerating steering
and diffing it against `.kiro/steering/`, walking both specs stage by
stage, recreating the test-on-save hook through the Agent Hooks UI
and confirming it fires green on a save, re-running the property
tests from Kiro, and making one small spec-first change in the IDE
(committed separately so the history shows it). **[After that
session, replace this paragraph with what actually happened: which
steering wording changed and what it changed in the output, whether
the hook schema differed and what the hook caught, and the in-IDE
change made — and delete this bracket.]**

## Challenges I ran into

**My own real notices broke the starter parser — in the worst way.**
Probing it with my actual Innodata notice ("submissions close 6 Dec,
11:55 PM IST"), the year-less date was invisible, and the parser
returned the *registration* date (1 Dec) as the deadline. That is the
exact failure this product exists to prevent, happening inside the
product. The fix — year-less patterns with year inference from an
injectable "now", plus "registered"/"opens" distractor words — landed
spec-first (REQ-2.7) and tests-first.

**Date ranges and regex traps.** "Submission window 4-6 Dec" needed
explicit range-end resolution, including year-less ranges (REQ-2.8).
The new tests then caught two subtler bugs: the month-first pattern
read the hour of "Dec 12:00" as the day (fixed with a lookahead),
and a time-first match ("01:30 IST on 2 Dec") lost to the bare
"2 Dec" inside it (fixed: explicit-time matches win ties). That same
tie-break is what makes the Kiroween credits notice pick the
request-close (1 Dec PT → 2 Dec 01:30 IST) over the later redeem-by
date.

**Vocabulary outvoting meaning.** Real hackathon notices say
"submissions close", and the generic keyword "submission" in the
assignment category outvoted "hackathon". The steering contract
("apps change vocabulary only") forced the right fix: remove
"submission" from the assignment keywords in app config — no parser
surgery.

**Property-based testing caught a bug — in my test.** The first PBT
run failed on "Submit by 18 Jul 2026, 11:00 PM PT": the test oracle
used a fixed PST offset (−8) while July Pacific time is PDT (−7).
The parser, using `ZoneInfo`, was correct; the oracle was fixed to be
DST-aware. PBT testing the tests is exactly what it is for, and the
episode verified the parser's DST handling across seasons.

**Unverified hook schema.** The starter hook JSON was written before
its schema could be confirmed against the installed Kiro build. I
kept the claim honest — runner verified green/red outside Kiro,
wiring pinned by tests — and scheduled recreation through Kiro's
Agent Hooks UI as a named pre-submission step rather than pretending
it was already Kiro-generated.

**Judging my own submission like a strict judge.** On 2 Dec I
attacked the finished pack the way a judge would: diff the two apps
(they duplicated a CLI `main()` — "configuration only" was not yet
literal), probe the flagship samples (the Innodata card hid its
team-formation deadline behind the submission close; "latest
example circular" classified as an exam via substring matching),
and test a summer PST string (explicit `PST` converted with DST
rules — the mirror image of the oracle bug PBT had caught, this
time in the parser). Each find became a spec criterion, a failing
test, then a fix — including the discovery that my SIP sample had
only ever classified as `fee` because "pay" fired inside
"AutoPay".

## Accomplishments I'm proud of

- **81 tests green**, verified from a clean clone (`python3 demo.py`
  and the full suite both run with zero dependencies): unit and
  end-to-end tests, `.ics` structure/round-trip tests, seeded
  property-based tests and hook-wiring tests. The suite grew
  33 → 73 → 81 across the starter, build session and judge-fix
  pass, with every behaviour change landed tests-first.
- **Real-notice fixes, each tests-first:** year-less dates with year
  inference; date ranges resolving to the range end; distractor
  rejection so "registered on" never beats "closes"; explicit-time
  tie-breaking; and exact PT→IST conversion — Kiroween's
  `4 Dec 2:00 PM PT` → `5 Dec 03:30 IST`, and in the exported
  calendar `5 Dec 03:30 IST` → `20261204T220000Z`.
- **Secondary-deadline surfacing:** multi-deadline notices
  (team-formation + submission closes) show every date found —
  operative deadline on the card, the rest under "Also in this
  notice", decoy dates excluded — added after judge-style probing
  of my own samples. Cards also carry their audit trail (plain
  urgency band, countdown, "Parsed from" raw text), and calendar
  events remind one day and one hour before each deadline.
- **PBT caught a DST bug in my own test oracle** (fixed PST offset vs
  July PDT) and thereby verified the parser's DST handling — a
  small, honest proof the property tests do real work.
- **Spec-first `.ics` export:** a second full spec produced RFC 5545
  output (escaping, 75-octet folding, deterministic UIDs, UTC wire
  format) with a `parse_ics` round-trip parser proving the generated
  files read back correctly — 8 student events, 4 crew events —
  and both apps gained calendar export with zero app-logic changes.
- **Versatility you can diff:** the two apps differ in domain,
  vocabulary, actions, tags and visual identity while sharing one
  skeleton runner; the Skeleton Crew claim is demonstrable by
  diffing two config files — and enforced by a test asserting both
  apps call the same `run_app` and carry no CLI logic of their own.
- **Zero-cost, offline, honest:** stdlib only, no network, no keys —
  and a build log that records the starter/build-session split and
  every bug the tests caught, including the ones in my own tests.

## What I learned

- **EARS criteria are a test oracle, not paperwork.** Writing
  "WHEN a date omits the year, THE SYSTEM SHALL infer the year…"
  before coding forced the roll-forward rule to be decided while it
  was still cheap, and gave every fix a definition of done.
- **Real data beats invented samples.** Four of my actual December
  notices found more parser bugs in one probing session than the
  starter's invented samples had in total — including the
  registration-date failure the product exists to prevent.
- **Property-based tests test the tests.** The first failure was my
  oracle's fixed PST offset, not the parser. A DST-naive oracle
  would have "verified" wrong conversions all winter.
- **A steering contract prevents architectural drift.** "Apps change
  vocabulary only" turned a misclassification bug into a one-line
  config fix and kept the skeleton/app boundary clean under time
  pressure.
- **Distractor rejection is the product.** Parsing dates is easy;
  choosing the *right* date among issued/registered/opens/redeem-by
  decoys is the whole value, and it deserves keyword scoring and
  tie-break rules, not a first-match regex.

## What's next

- Complete my hands-on Kiro session (steering regeneration diff,
  hook recreation via the Agent Hooks UI, one small spec-first
  in-Kiro change) and fold the evidence into the repo history and
  demo video before submitting.
- Ingestion beyond pasted text: read notices from a folder of
  `.eml`/`.txt` files and from exported chat logs, keeping the same
  offline guarantee.
- Recurring deadlines ("every Friday", "monthly on the 4th"), and
  multi-deadline notices promoted from "Also in this notice" lines
  to one card per obligation when a notice carries three or more
  deadlines.
- More app configs on the same skeleton — hostel mess menus, club
  recruitment drives, exam-cell circulars — each a new `BoardConfig`,
  no skeleton changes; that is the Skeleton Crew bet paying off.
- Optional, explicitly opt-in calendar sync later. Export is shipped;
  sync stays out of scope until it can be done without accounts or
  cost, because zero-cost/offline is a requirement (REQ-6), not a
  preference.

## Category and bonus prizes

- **Primary category: Skeleton Crew** — a lean skeleton template
  proven by two distinct applications in separate folders
  (`apps/haunted-deadline-board/`, `apps/graveyard-shift-board/`),
  exactly the category brief.
- **Bonus: Best Student Project (Skeleton Crew).** I am entering
  solo. I am Swarnnim Agnihotri, an engineering diploma student at
  Pandit Deendayal Energy University, Ahmedabad, India. Form
  fields: LinkedIn
  https://www.linkedin.com/in/swarnnim-agnihotri-91b1753aa/ ·
  student email samrock9589@gmail.com · year + degree: Diploma in
  Computer Engineering, expected graduation April 2028 · school:
  Pandit Deendayal Energy University, Ahmedabad, India. Proof of
  enrollment is ready if requested.
- **Bonus: Best Demo** — automatic consideration; the demo video
  shows the project working end-to-end on the machine it was built
  on.

## Built with

Kiro spec format (specs, steering, hooks authored to Kiro's
workflow) · Python 3.11+ standard library only · RFC 5545
(iCalendar) · GitHub Pages (static working-app hosting) · MIT
License

<!-- After the hands-on Kiro session, replace the first clause with:
Kiro (spec-driven development, steering, agent hooks,
property-based testing) -->

## Links

- **Public GitHub repository:** https://github.com/swarnnim/skeleton-notice-crew
- **Working app (both boards + `.ics` downloads, no login):**
  https://swarnnim.github.io/skeleton-notice-crew/
- **Demo video (< 3:00, public):** https://youtu.be/YC9H_F_tiig

Run it locally with no dependencies beyond Python 3.11+:

```bash
python3 demo.py
PYTHONPATH=skeleton python3 -m unittest discover -s tests -v
```

## Testing instructions (for judges)

No login anywhere. Open the working-app URL for both live boards
and `.ics` downloads (import one into any calendar app — events
land at the correct IST instants with -1d/-1h reminders). To run
locally: Python 3.11+, `python3 demo.py`, then
`PYTHONPATH=skeleton python3 -m unittest discover -s tests -v`
(expect `Ran 81 tests ... OK`). To probe the parser, drop your own
`.txt` notice into `apps/haunted-deadline-board/samples/` and
re-run `python3 demo.py`; a notice with no findable date renders as
a "VERIFY MANUALLY" card rather than failing. Dates are read as
Indian DD/MM/YYYY; explicit PST/PDT/EST/EDT are fixed offsets,
PT/ET follow DST.

---

## Submission checklist (internal — do not paste)

Complete in this order; submit before **5 Dec 2026, 03:30 IST**.

### 1. Swarnnim's Kiro session (hands-on evidence — still pending)

- [ ] Open the repo in Kiro (IDE). Run steering
      generation/refresh; diff against `.kiro/steering/`; keep the
      better wording; note one rule that changed Kiro's output
      (candidate: "apps change vocabulary only").
- [ ] Walk `.kiro/specs/skeleton-notice-crew/` and
      `.kiro/specs/ics-calendar-export/` stage by stage; note one
      moment the spec prevented rework vs vibe coding.
- [ ] Recreate the test-on-save hook via the Agent Hooks UI
      (fileSave; patterns `skeleton/**/*.py`, `tests/**/*.py`,
      `apps/**/*.py`; action: run
      `python3 .kiro/hooks/run-tests.py`). Replace
      `.kiro/hooks/run-tests.json` with the Kiro-generated file if
      the schema differs; save a skeleton file; confirm the hook
      fires and reports green; note what it caught, if anything.
- [ ] Run `tests/test_properties.py` from Kiro; optionally ask Kiro
      to add one more property (e.g. excerpt length bound) and
      record the result.
- [ ] Make one small Kiro-built change in Kiro (suggested: a
      `--format` flag on the shared runner in `notice_crew/cli.py`
      — the countdown line was already shipped by the judge-fix
      pass, so do not duplicate it) — spec it in Kiro first, keep
      the suite green, commit separately so the history shows it.
- [ ] Screenshot/record the hook firing for the demo video
      (`demo-video-script.md` 2:10–2:40 segment; re-narration list
      in `VIDEO-FIXES.md`).
- [ ] Update the **[UPDATE AFTER KIRO SESSION]** paragraph in
      "How I built it" above with what actually happened, swap the
      "Built with" first clause to the Kiro wording, and update the
      README honesty note if the session changes any claim.

### 2. GitHub public push

- [x] Secret-scan the repo: no credentials, tokens or ID details
      anywhere (the student email in this draft is the intended
      form field; the SIP sample is redacted).
- [x] Push the repo **public** on GitHub (GitHub only — not
      GitLab/Bitbucket), all commits included (`187611a`,
      `ceb8332`, `8ecccd2`, `e7875fc`). Judge-fix + Kiro-session
      commits push after review.
- [x] Confirm `/.kiro` is committed at the repo root and **not** in
      `.gitignore` (current `.gitignore` excludes only `out/` and
      Python caches; the official page warns gitignoring `/.kiro`
      "could disqualify").
- [x] Confirm `LICENSE` (MIT) is present and detected in the repo
      About section.
- [x] Confirm the two app folders, `skeleton/` and `tests/` are
      present; verify from a clean clone that `python3 demo.py` and
      `PYTHONPATH=skeleton python3 -m unittest discover -s tests -v`
      both work (81 tests green after the judge-fix pass).
- [x] Repo URL filled above:
      https://github.com/swarnnim/skeleton-notice-crew

### 3. GitHub Pages (working-app URL)

- [x] Repo **Settings → Pages → Build and deployment → Source:
      Deploy from a branch**; branch **main**, folder **/docs**
      (`docs/` is generated by `python3 demo.py` — never hand-edit
      it).
- [x] Site live: https://swarnnim.github.io/skeleton-notice-crew/
- [ ] Re-verify **signed out** after the judge-fix push (private
      window): both boards load (mobile viewport), both `.ics`
      files download, one `.ics` imports with correct IST times
      and -1d/-1h reminders; screenshot both boards + the Kiro
      hook firing for the Devpost gallery.

### 4. Demo video

- [x] `demo-video.mp4` produced (2:19, 1280×720, Kokoro narration +
      burned-in captions, built only from real run output; hook
      segment shows the runner verified outside Kiro — if step 1
      records the hook firing in Kiro, swap that clip in and
      re-export before upload). No third-party trademarks or
      copyrighted music.
- [ ] Apply `VIDEO-FIXES.md` (hook narration present-tense fix,
      73 → 81 test count, "configuration only" now literal,
      secondary-deadline + audit-trail shots) and re-export.
- [ ] Upload **public** on YouTube; re-open the link signed out and
      confirm it plays.
- [ ] Fill in `https://youtu.be/YC9H_F_tiig` above.

### 5. Devpost form

- [x] Draft FILLED + saved 2 Dec 16:27 IST (3 of 5 steps complete;
      Project details incomplete only because video + gallery are
      empty). All sections pasted under the standard headings;
      Built-with tags set; Try-it-out links verified. Two fields
      the form required were drafted from "How I built it" (main
      technology requirement; pre-existing code disclosure —
      starter commit 187611a on 1 Dec, 33→81 tests). Defaults set
      for Sam to verify: Kiroween 2025 registered = No, Submitter
      Type = Individual, AWS employee = No, survey answers
      "Significantly" / "Very likely". Gallery: upload 2 board
      frames extracted from the final re-rendered video.
- [ ] Category: **Skeleton Crew** (set in draft — verify).
- [ ] Bonus prizes: **Best Student Project** opted in — fill the
      student fields: LinkedIn
      https://www.linkedin.com/in/swarnnim-agnihotri-91b1753aa/ ·
      student email samrock9589@gmail.com · year + degree: Diploma
      in Computer Engineering, expected graduation April 2028 ·
      school: Pandit Deendayal Energy University, Ahmedabad, India;
      enrollment proof ready if asked. **Best Demo** is automatic.
- [ ] Do NOT claim Best Ghost of Kiroween Past — Kiroween 2025
      registration is unverified.
- [ ] Paste Title, Tagline, Inspiration, What it does, How I built
      it, Challenges, Accomplishments, What I learned, What's next
      from this file; add the Built-with list.
- [ ] Paste the repo URL, working-app URL and video URL (all
      placeholders replaced).
- [ ] Re-read the Official Rules tab once before submitting.

### 6. Submit and verify

- [ ] Submit before **5 Dec 2026, 03:30 IST** (4 Dec 2:00 PM PT) —
      aim early; submissions cannot change after the deadline.
- [ ] Re-open the submitted project page and click **every** link
      (repo, working app, video, LinkedIn), signed out where
      possible.
- [ ] Screenshot the submitted state for your records.
