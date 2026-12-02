# Product steering — Skeleton Notice Crew

- Product: a reusable skeleton that converts plain-text notices into a
  sorted action board (deadline in IST, category, urgency, next action).
- Users: students (Haunted Deadline Board) and club/event crews
  (Graveyard Shift Board).
- Promise: no deadline hides. Every card shows a plain urgency band;
  spooky tags are memorable decoration on top, never a replacement.
- Non-goals: no accounts, no network calls, no LLM extraction, no
  two-way calendar sync. One-way `.ics` export shipped in the build
  session (board file + per-card files, spec in
  `.kiro/specs/ics-calendar-export/`); importing is the calendar
  app's job, syncing back is out of scope.
- Real notices are the test data that matters: Swarnnim's own
  December deadlines (hackathon submissions, SIP due dates) are
  samples 05–08 on the student board, and parser gaps they exposed
  (year-less dates) were fixed tests-first.
- Voice: Halloween-flavoured but always useful. A tag may say
  "THE CLOCK STRIKES MIDNIGHT"; the card must still say "due within 24h".
