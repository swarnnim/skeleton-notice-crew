# Concept choice — Skeleton Crew: "Skeleton Notice Crew"

**Decision: enter Skeleton Crew with Skeleton Notice Crew** — a
spec-driven skeleton that turns plain-text notices into a sorted action
board, proven by two distinct apps: **Haunted Deadline Board** (students)
and **Graveyard Shift Board** (club/event crews). Also opt into **Best
Student Project: Skeleton Crew** ($1,500 + 1-year Kiro Pro Max) and Best
Demo (automatic), plus the Bonus Blog Prize if time allows.

## Why this wins for Swarnnim, solo, by 5 Dec 03:30 IST

- **It is literally the category brief.** Skeleton Crew asks for "a
  skeleton code template lean enough to be clear but flexible enough to
  support various use cases" proven by two distinct applications. Our
  skeleton (extract → deadline → urgency → render) is lean (~700 lines),
  and the two apps differ in domain, vocabulary, actions, tags and
  visual identity while sharing zero app-level code. Versatility is
  demonstrable by diffing two config files.
- **It plays to Swarnnim's proven strengths.** Notice/deadline triage is the
  exact problem he has already built and tested twice this month
  (Homingo deadline agent, 46/46 tests; Innodata task factory). The
  parser edge cases — PT→IST conversion, distractor issue-dates,
  relative dates — are solved problems for him, so the remaining time
  goes into Kiro workflow evidence and presentation, where the judging
  points are.
- **Spec-driven development is the product, not decoration.** The
  skeleton/app split maps 1:1 onto Kiro specs: one spec defines the
  skeleton contract (REQ-5), steering files pin the "apps change
  vocabulary only" rule, and the test-on-save hook + property checks
  give the Technological Implementation criterion concrete material.
- **The horror layer is functional.** Urgency bands get spooky tags
  ("THE CLOCK STRIKES MIDNIGHT" = due within 24h) that make dangerous
  deadlines memorable while the plain band stays visible — Halloween
  theme serving usability, which is also what Costume Contest judges
  reward, without betting the entry on frontend polish alone.
- **Finishable.** The core is built and tested tonight (33 unit tests).
  Remaining work is bounded: one Kiro-built feature (`.ics` export),
  hook/PBT evidence, video, submission text. No hosting, no accounts,
  no paid anything.

## Alternative 1 — Costume Contest: single haunted deadline app, maximal UI polish

A single Haunted Deadline Board with a heavily art-directed spooky web
UI. *For:* one app is less code; Swarnnim's DARKLINE palette (void black,
ghost teal, warning red) gives a ready visual identity. *Against:* the
category is judged against frontend specialists; Design is only one of
five criteria, and a solo backend-strong builder risks spending the
whole window on CSS while the Kiro-usage story stays thin (one app, one
spec). The chosen Skeleton Crew entry keeps a polished HTML board
anyway — it captures most of the design value without making polish
the whole bet.

## Alternative 2 — Frankenstein: notice parser + calendar + voice narration chimera

Stitch the notice parser to `.ics` calendar export, a Kokoro-narrated
"deadline séance" audio briefing, and a static board. *For:* genuinely
incompatible-feeling parts; Swarnnim owns a working Kokoro pipeline from
DARKLINE. *Against:* three integrations in three days invites demo
fragility (audio generation time, file handling), and "incompatible
technologies" reads weaker when all parts are Python files in one repo.
The `.ics` export survives as the planned Kiro-built feature inside the
Skeleton Crew entry, where it strengthens both apps at once.

## Also considered and rejected

- **Resurrection** (revive dead tech, e.g. an RSS/Atom notice reader):
  no credible dead-tech story in Swarnnim's stack, and the deadline-triage
  core would be wasted.
- **Resubmitting the Homingo agent as-is:** ineligible in spirit and
  letter — Kiroween requires a new project built in the window and
  built *with Kiro*. This pack is a fresh build (1 Dec) with a new
  skeleton contract; Swarnnim's Kiro session then extends it for real.

## Prize lanes

Primary: Best Skeleton Crew ($5,000) / overall placement. Parallel:
Best Student Project: Skeleton Crew ($1,500 + Pro Max year) — Swarnnim
qualifies solo (PDEU diploma student); prepare LinkedIn, student email,
year/degree, school name, and be ready to show enrollment proof.
Automatic: Best Demo ($1,000). Optional, cheap: Bonus Blog Prize
(2,000 credits) and Social Blitz (#KiroweenHackathon26 post).
