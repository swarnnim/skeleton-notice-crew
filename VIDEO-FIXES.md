# Demo video — fixes needed before upload

`demo-video.mp4` (2:19, 1280×720) was produced from
`demo-video-script.md` with Kokoro narration over programmatically
rendered stills of genuine output. It is **not** re-rendered by the
2 Dec judge-fix pass; the changes below are applied when the video
is re-exported after Swarnnim's hands-on Kiro session (the hook
clip depends on that session). Do not upload the current cut
unchanged: item 1 overclaims, item 2 is stale.

## 1. Hook narration — present tense for a hook that has not fired in Kiro (MUST FIX)

- **Segment:** 2:10–2:40 ("Kiro evidence"), narration sentence 2.
- **Current line:** "The agent hook runs all 73 tests on every save
  — unit, property-based, and calendar round-trip tests — so the
  spec stays true while the code grows."
- **Problem:** the hook runner is verified outside Kiro; the hook
  has never fired inside Kiro. Present tense claims an event that
  has not happened.
- **Fix (after the Kiro session recreates the hook via the Agent
  Hooks UI and it fires on save):** splice in the real hook-firing
  clip and re-narrate: "And in Kiro, the agent hook runs all 81
  tests on every save — watch it fire." If the session cannot
  happen, re-narrate truthfully instead: "The test runner verifies
  all 81 tests; the Kiro hook definition wraps it on save" — and
  keep the on-screen note that the runner was verified outside
  Kiro.

## 2. Test count 73 → 81 (MUST FIX)

- **Segments:** 2:10–2:40 on-screen terminal text (`[hook] tests
  green (Ran 73 tests …)`) and the narration line in item 1.
- **Fix:** re-capture the terminal still from a real
  `python3 .kiro/hooks/run-tests.py` run (now `Ran 81 tests`) and
  use 81 in narration.

## 3. "Only configuration changed" — now literally true; show the diff

- **Segment:** 1:35–2:10, narration: "The only thing that changed
  is configuration."
- **Status:** true after the judge-fix pass (one shared runner in
  `notice_crew/cli.py`; each app is config + a three-line entry
  point), but the current stills predate the refactor.
- **Fix:** re-capture the side-by-side still from the current
  `app.py` files (config blocks + shared `run_app` import) so the
  visual matches the claim.

## 4. New proof points worth 10 seconds (RECOMMENDED)

- **Segment:** 0:50–1:35 (App 1 zoom). Add the Innodata card's
  "Also in this notice: 06 Dec 2026, 04:06 PM IST" line and the
  "Parsed from" audit line to the zoom list; narration addition:
  "Two deadlines in one notice? Both show — the board never hides
  a date it found."
- **Segment:** 0:50–1:35 calendar beat: mention the imported
  events now carry reminders one day and one hour before.

## 5. Closing line

- **Segment:** 2:40–2:55, narration: "Built with Kiro for Kiroween
  2026."
- **Fix:** keep only if the Kiro session has happened; otherwise
  "Built spec-first for Kiroween 2026." (Matches the README/board
  footer wording.)

## Unchanged / verified fine

- 0:00–0:20 problem framing (PT→IST trap) — accurate.
- 0:20–0:50 spec walk — accurate; specs now also carry REQ-2.9 /
  REQ-2.10 from the judge-fix pass (optional still refresh).
- Distractor-rejection and year-less-date claims in 0:50–1:35 —
  still accurate; the credits card still lands at 02 Dec 01:30 IST
  and now also shows the 4 Dec redeem-by date as a secondary.
- Total runtime stays < 3:00; captions re-burned from the updated
  script.
