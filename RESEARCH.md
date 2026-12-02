# Kiroween 2026 — research notes (checked 1 Dec 2026, ~21:00 IST)

Primary source: the official Devpost event page and its credit-info page,
read in full on 1 Dec 2026. Secondary sources are marked. Anything not
confirmed on an official page is labelled **UNVERIFIED**.

## The event

- Kiroween 2026 is Kiro's (AWS) Halloween-themed online hackathon on
  Devpost. Submission period **30 Oct – 4 Dec 2026**; submissions close
  **Friday 4 Dec 2026, 2:00 PM PT = Saturday 5 Dec 2026, 03:30 IST**.
- **Only new projects are eligible** — the project must be built during
  the submission period. (This prep pack was built 1 Dec, inside the
  window.)
- Teams of up to 3; solo entry is fine. India is eligible (secondary
  summary; the official rules list excluded territories — Swarnnim is in
  India, not excluded).
- Source: https://kiroween.devpost.com/?ref_content=online-hackathons&ref_feature=challenge&ref_medium=artificial-intelligence-channel

## Categories (pick exactly one)

| Category | Official brief | Category prize |
|---|---|---|
| Resurrection | Bring a favourite dead technology back to life; reimagine obsolete tech with today's innovations | $5,000 |
| Frankenstein | Stitch a chimera of seemingly incompatible technologies into one unexpectedly powerful app | $5,000 |
| **Skeleton Crew** | A lean skeleton code template, flexible enough for various use cases; prove versatility with **two distinct applications** from the foundation. Repo must contain **2 separate folders** for the 2 apps | $5,000 |
| Costume Contest | Any app, but with a polished, haunting, unforgettable UI; spooky design must enhance function | $5,000 |

## Prizes ($100,000+ pool)

- Overall: 1st $30,000 · 2nd $20,000 · 3rd $10,000.
- Best in each category: $5,000. A project can win one Overall **or** one
  Category prize, plus any number of Bonus Prizes.
- **Best Student Project (per category): $1,500 + 1-year Kiro Pro Max.**
  All team members must be students at a recognised institution; per
  member: LinkedIn profile, student email, year + degree, school name;
  proof of enrollment may be requested. ← Swarnnim is eligible solo; this is
  a second, realistic prize lane inside Skeleton Crew.
- Best Startup Project $10,000 (founder confirmation + LinkedIn +
  startup website — not Swarnnim's lane).
- Best Ghost of Kiroween Past $2,000 (must have registered for
  Kiroween 2025 — **UNVERIFIED** for Swarnnim; do not claim without evidence).
- Best Kiro Crew App $1,000 · Best Demo $1,000 (all eligible submissions
  considered).
- Bonus Blog Prize: 2,000 Kiro credits × 100 winners (public blog post
  during the submission period, must state it is for Kiroween 2026).
- Social Blitz: 3-month Kiro Pro+ × 5 (post beginning with
  #KiroweenHackathon26; add the post URL to the submission).

## Judging criteria (official page, five criteria)

1. **Potential Impact** — real problem, real audience, would someone use it?
2. **Technological Implementation** — how thoroughly and skilfully Kiro
   was used; thoughtful AI-development strategy; variety of Kiro tools;
   experimentation.
3. **Design** — complete, coherent product experience; intuitive, polished.
4. **Innovation/Idea** — creativity, novelty, unusual combinations.
5. **Presentation** — video shows the project working end-to-end; pitch
   is clear and memorable.

Equal 20% weights are stated by a secondary summary
(https://potenue.com/2026/11/29/kiroween-hackathon-2026/) but not on the
official page text read — **UNVERIFIED**; treat all five as load-bearing.

## What to submit (official highlights)

- Category selection + any Bonus Prizes opted into.
- **Public GitHub repo URL** (GitHub only, not GitLab/Bitbucket):
  all source/assets/instructions to run the project; **open-source
  license file**, visible/detectable at the top of the repo;
  **`/.kiro` directory at the repo root** showing specs/hooks/steering —
  adding `/.kiro` to `.gitignore` "could disqualify your submission".
  Skeleton Crew: 2 separate folders for the 2 applications.
- **URL to the working app(s)**; login credentials (if any) go in the
  judges-only submission form fields, never in the repo.
- **Text description** of features and functionality.
- **Demo video < 3 minutes**, public on YouTube, showing the project
  working on the device it was built for; no third-party trademarks or
  copyrighted music without permission.
- **Kiro usage write-up**: which surfaces (IDE/CLI/Web/Crew), custom
  agents, agent hooks, spec-driven development (structure, vs vibe
  coding), steering docs, MCP, property-based testing, Kiro powers.
  Judges must be able to see *how effectively* Kiro was used.

## Kiro workflow expectations (what "using Kiro" means here)

- Spec-driven development: each feature gets
  `.kiro/specs/<feature>/requirements.md` (user stories + EARS acceptance
  criteria), `design.md` (architecture, data models, error handling,
  testing), `tasks.md` (ordered, requirement-cited tasks). The human
  reviews/approves each stage before the next.
- Steering: persistent project context in `.kiro/steering/`
  (conventionally `product.md`, `tech.md`, `structure.md`).
- Agent hooks: configured agent actions triggered by events such as file
  saves (e.g. run tests on save).
- MCP: `.kiro/settings/mcp.json` extends Kiro with external tools.
- Sources: https://builder.aws.com/content/3MomnLLzx05Np1kK9dV9ua9GI3G/kiro-explained-a-hands-on-guide-to-awss-spec-driven-agentic-ide ·
  https://builder.aws.com/content/3LVVkug9bMKuJ7A0HB9hFan8gY1/from-prompt-to-plan-a-practical-introduction-to-spec-driven-development-with-aws ·
  https://hackernoon.com/the-lean-kiro-setup-that-keeps-ai-coding-tasks-focused (secondary)
- **UNVERIFIED:** the exact on-disk JSON schema for hooks in the current
  Kiro build. The starter `.kiro/hooks/run-tests.json` in this pack must
  be recreated/confirmed via Kiro's Agent Hooks UI during the build
  session (task 13), and the write-up must describe what actually ran.
- The credit-info page states work done through another agent harness
  inside Kiro Crew "doesn't count as using Kiro" — build with Kiro's own
  agent for the Kiro-attributed work, and keep the write-up truthful
  about what was starter material vs Kiro-built.

## Free credits (summary — full steps in CREDITS-TONIGHT.md)

- 4,000 one-time Kiro credits for registered participants; request by
  **1 Dec 2026, 12:00 PM PT (2 Dec 01:30 IST)**; review within 48
  business hours; Didit ID check (selfie + government ID) required;
  code emailed after approval; **redeem by 4 Dec**; redeemed credits
  expire 31 Dec 2026, 11:59 PM PT. Credits are not required to build or
  submit.
- Source: https://kiroween.devpost.com/details/credit-info ·
  https://kiroween.devpost.com/resources

## Open items to verify in the build session

- Kiro hook file schema in the installed Kiro version (**UNVERIFIED**).
- Whether Swarnnim registered for Kiroween 2025 (Ghost of Kiroween Past) —
  **UNVERIFIED**, do not claim.
- Student-prize proof format if requested (enrollment proof) — prepare
  PDEU student details; exact document **UNVERIFIED**.
- Working-app URL expectation for a CLI/static project: the generated
  HTML boards can be hosted as static files (e.g. GitHub Pages) so the
  "working app" link opens the boards; confirm in the submission form
  that a repo + static board link is acceptable for a local-first tool.
