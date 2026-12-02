# Tasks — Skeleton Notice Crew

Tasks are ordered by dependency. Each task cites the requirement it
satisfies. Work through them in Kiro (IDE/CLI/Web), reviewing each stage
before executing the next — that review loop is the spec-driven story
for the Kiro write-up.

## Skeleton core

- [x] 1. Create the project layout: `skeleton/`, `apps/`, `tests/`,
      `.kiro/` at the repo root (REQ-5, REQ-6)
- [x] 2. Define `Notice` and `BoardConfig` models (REQ-5)
- [x] 3. Implement deadline extraction: formats, IST conversion,
      keyword scoring, relative dates (REQ-2)
- [x] 4. Implement title/source/category extraction (REQ-1)
- [x] 5. Implement urgency bands and board sorting (REQ-3)
- [x] 6. Implement Markdown, JSON and HTML renderers with escaping (REQ-4)
- [x] 7. Write unit tests covering REQ-1…REQ-6; all green (REQ-1…REQ-6)

## Applications (Skeleton Crew proof)

- [x] 8. App 1 — Haunted Deadline Board: student config + 4 sample
      notices + CLI (REQ-5)
- [x] 9. App 2 — Graveyard Shift Board: crew config + 4 sample notices
      + CLI, zero skeleton changes (REQ-5)
- [x] 10. Deterministic demo script building both boards (REQ-4)

## Build session (1 Dec, outside Kiro) + Swarnnim's Kiro session

Tasks 11a–15 were completed in the 1 Dec build session, following
this spec's workflow with the artifacts in this repo; see
`BUILD-LOG.md` for the exact starter/build-session split. The
hands-on Kiro sub-items (11b–14b) are Swarnnim's own session in
Kiro (IDE/CLI/Web) and stay unchecked until that session happens —
they are checked only in that session's own commit.

- [x] 11a. Audit steering docs against the code and refresh
      `.kiro/steering/` (REQ-5) — build session, outside Kiro:
      `.ics` rules, PBT and `docs/` recorded as shipped.
- [ ] 11b. In Kiro, generate/refresh steering docs; diff against
      `.kiro/steering/`; keep the better wording; note one rule that
      changed Kiro's output (REQ-5) — Swarnnim, in Kiro.
- [x] 12a. Add ONE new feature spec-first: `.ics` calendar export —
      requirements → design → tasks → implement (REQ-2, REQ-4) —
      build session, outside Kiro: `.kiro/specs/ics-calendar-export/`
      + `skeleton/notice_crew/ics.py`, wired into both apps.
- [ ] 12b. In Kiro, review both specs stage by stage in spec mode;
      note one moment the spec prevented rework (REQ-2, REQ-4) —
      Swarnnim, in Kiro.
- [x] 13a. Build the test-on-save hook runner and verify it green/red
      (REQ-6) — build session, outside Kiro:
      `.kiro/hooks/run-tests.py` + wiring tests.
- [ ] 13b. Recreate the hook through Kiro's Agent Hooks UI (replace
      `.kiro/hooks/run-tests.json` if Kiro's schema differs); save a
      skeleton file and confirm the hook fires (REQ-6) — Swarnnim,
      in Kiro.
- [x] 14a. Write and run seeded property-based tests for the
      properties in design.md (REQ-2, REQ-3, REQ-4) — build session,
      outside Kiro: `tests/test_properties.py`; first run caught a
      wrong DST test oracle, parser correct (BUILD-LOG.md).
- [ ] 14b. Run the property tests from Kiro; record the result
      (REQ-2, REQ-3, REQ-4) — Swarnnim, in Kiro.
- [x] 15. Add 3–4 of your own real notices as samples; fix any parse
      misses with tests first (REQ-1, REQ-2)
      — samples 05–08 (Innodata, Homingo, Kiroween credits, Groww
      SIP); misses fixed tests-first: year-less dates, ranges,
      explicit-time tie-break, "submission" category tuning.

## Judge-fix pass (2 Dec, outside Kiro — strict-judge review fixes)

- [x] 20. One shared CLI runner (`notice_crew/cli.py`); both apps
      reduced to config + entry point, with an automated diff-proof
      test (REQ-5)
- [x] 21. Surface secondary deadlines ("Also in this notice") in
      Markdown/HTML/JSON/.ics; decoy dates excluded (REQ-2.9)
- [x] 22. Whole-word category matching (REQ-1.6) + "sip"/"instalment"
      fee vocabulary the substring bug had been masking
- [x] 23. Fixed offsets for PST/PDT/EST/EDT; PT/ET stay DST-aware
      (REQ-2.10)
- [x] 24. Card audit trail: plain urgency chip, countdown,
      "Parsed from", mobile viewport (REQ-3.3, REQ-4.4)
- [x] 25. `.ics` alarms (-1d, -1h), stronger UIDs, VALARM-safe
      round-trip parser (ICS-6)
- [x] 26. Naive `--now` means IST; `Z` suffix accepted on all
      supported Pythons (REQ-2.5 determinism)
- [x] 27. Public-name + privacy sweep: "Swarnnim" in generated
      pages; SIP sample amount/fund redacted; truthful Kiro framing
      in README/board footer (REQ-6 honesty)

## Ship

- [x] 16. Push to a public GitHub repo; confirm `/.kiro` is committed
      (not gitignored) and the MIT LICENSE shows in the About section
      — repo + GitHub Pages live (verified 2 Dec); judge-fix commits
      push after review.
- [ ] 17. Record the <3-minute demo video from `demo-video-script.md`;
      upload public on YouTube
      — video produced (2:19); re-narration items in `VIDEO-FIXES.md`
      land after the Kiro session, then upload.
- [ ] 18. Write the Devpost text description + honest Kiro write-up
      (what Kiro did, what was pre-built as starter, what the hook/PBT
      caught); select Skeleton Crew + Best Student Project
      — paste-ready draft in `DEVPOST-SUBMISSION.md`; the
      [UPDATE AFTER KIRO SESSION] block swaps in after 11b–14b.
- [ ] 19. Submit before 4 Dec 2026, 2:00 PM PT (5 Dec 03:30 IST);
      re-open the submission and verify every link
