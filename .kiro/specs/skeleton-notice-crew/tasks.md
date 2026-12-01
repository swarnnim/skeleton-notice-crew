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

## Kiro build session (Sam, in Kiro — keep the evidence honest)

Completed in the 1 Dec build session; see `BUILD-LOG.md` for the
exact starter/build-session split and the short list of hands-on
verifications Sam repeats in the Kiro IDE (steering regeneration
diff, hook recreation via the Hooks UI, PBT re-run).

- [x] 11. Open the repo in Kiro; generate/refresh steering docs and
      compare with `.kiro/steering/` (REQ-5)
      — steering audited against the code and refreshed (`.ics`
      rules, PBT, `docs/`); Sam re-runs steering generation in Kiro
      and diffs (BUILD-LOG.md).
- [x] 12. In Kiro, review this spec stage by stage; use spec mode to add
      ONE new feature (suggested: `.ics` calendar export per card) —
      requirements → design → tasks → implement (REQ-2, REQ-4)
      — done spec-first: `.kiro/specs/ics-calendar-export/` +
      `skeleton/notice_crew/ics.py`, wired into both apps.
- [x] 13. Create an agent hook in Kiro that runs the unit tests on save;
      replace `.kiro/hooks/run-tests.json` with the Kiro-generated file
      if the schema differs (REQ-6)
      — runner `.kiro/hooks/run-tests.py` built and verified green/red;
      Sam recreates the hook via Kiro's Hooks UI (BUILD-LOG.md).
- [x] 14. Run property-based tests in Kiro for the properties listed in
      design.md; record anything they catch (REQ-2, REQ-3, REQ-4)
      — `tests/test_properties.py` (seeded stdlib PBT); first run
      caught a wrong DST test oracle, parser correct (BUILD-LOG.md).
- [x] 15. Add 3–4 of your own real notices as samples; fix any parse
      misses with tests first (REQ-1, REQ-2)
      — samples 05–08 (Innodata, Homingo, Kiroween credits, Groww
      SIP); misses fixed tests-first: year-less dates, ranges,
      explicit-time tie-break, "submission" category tuning.

## Ship

- [ ] 16. Push to a public GitHub repo; confirm `/.kiro` is committed
      (not gitignored) and the MIT LICENSE shows in the About section
- [ ] 17. Record the <3-minute demo video from `demo-video-script.md`;
      upload public on YouTube
- [ ] 18. Write the Devpost text description + honest Kiro write-up
      (what Kiro did, what was pre-built as starter, what the hook/PBT
      caught); select Skeleton Crew + Best Student Project
- [ ] 19. Submit before 4 Dec 2026, 2:00 PM PT (5 Dec 03:30 IST);
      re-open the submission and verify every link
