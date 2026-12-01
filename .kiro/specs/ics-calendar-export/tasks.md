# Tasks — .ics calendar export

Spec-mode feature (core spec task 12): requirements → design → tasks →
implement. Each task cites the requirement it satisfies.

- [x] 1. Write `requirements.md` with EARS acceptance criteria (ICS-1…ICS-5)
- [x] 2. Write `design.md`: UTC-on-the-wire, stable UIDs, round-trip parser
- [x] 3. Implement `escape_text` + `fold_line` (RFC 5545 §3.3.11, 75-octet folding) (ICS-3)
- [x] 4. Implement `render_ics` (board export, undated cards skipped + counted) (ICS-1, ICS-2)
- [x] 5. Implement `ics_for_notice` (per-card export, refuses undated cards) (ICS-2)
- [x] 6. Implement `parse_ics` round-trip parser (ICS-3)
- [x] 7. Wire both apps to write `board.ics` + `cards/<slug>.ics`; export from `notice_crew` package (ICS-5)
- [x] 8. Tests: structure, IST→UTC, escaping/folding round-trip, UID stability, empty board, app end-to-end (ICS-1…ICS-5)
- [x] 9. Demo + docs: `demo.py` regenerates boards and `docs/` Pages output including `.ics` downloads (ICS-1)
