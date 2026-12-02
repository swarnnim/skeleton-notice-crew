# Devpost submission checklist — Skeleton Notice Crew

Deadline: **4 Dec 2026, 2:00 PM PT = 5 Dec 2026, 03:30 IST.**
Submit early; submissions cannot change after the deadline.

## Repository (public GitHub)

- [ ] Repo is public on GitHub (not GitLab/Bitbucket).
- [ ] `/.kiro` directory at the repo root, committed — **not** in
      `.gitignore` (official page: gitignoring it "could disqualify").
- [ ] `LICENSE` (MIT) present and detectable in the repo About section.
- [ ] Two separate app folders: `apps/haunted-deadline-board/`,
      `apps/graveyard-shift-board/`, plus `skeleton/` and `tests/`.
- [ ] README run instructions verified from a clean clone:
      `python3 demo.py` and the test command both work.
- [ ] No credentials, tokens or ID details anywhere in the repo
      (secret-scan before pushing).
- [ ] Working-app URL ready: host the generated `board.html` files
      statically (e.g. GitHub Pages) or link the repo demo section;
      no login needed for judges.

## GitHub Pages (working-app URL) — exact steps

`docs/` is already generated and committed (landing page + both
boards + both `.ics` downloads; regenerate any time with
`python3 demo.py` — never hand-edit `docs/`).

1. Push the repo public (task 16), with `docs/` included.
2. On GitHub: repo **Settings → Pages**.
3. Under **Build and deployment → Source**, choose
   **Deploy from a branch**.
4. Branch: **main**, folder: **/docs** → **Save**.
5. Wait for the deployment to finish (watch the repo's **Actions**
   tab; usually under a minute). The site URL appears at the top of
   Settings → Pages: `https://swarnnim.github.io/<repo-name>/`
   (fill in the actual repo name chosen at push time).
6. Open the URL in a private/incognito window (signed out): click
   both boards, download both `.ics` files, and import one `.ics`
   into a calendar app to confirm the events land at the right IST
   times.
7. Paste that URL as the working-app URL on Devpost, then re-open
   it from the submitted Devpost page as the final check.

## Devpost form

- [ ] Category: **Skeleton Crew**.
- [ ] Bonus prizes opted in: **Best Student Project** (LinkedIn
      https://www.linkedin.com/in/swarnnim-agnihotri-91b1753aa/,
      student email samrock9589@gmail.com, Diploma in Computer
      Engineering, expected graduation April 2028, Pandit Deendayal
      Energy University;
      enrollment proof ready if asked), **Best Demo** (automatic).
      Optional: Bonus Blog Prize (blog URL), Social Blitz (post URL
      beginning with #KiroweenHackathon26).
- [ ] Do NOT claim Best Ghost of Kiroween Past unless Kiroween 2025
      registration is evidenced.
- [ ] Text description: problem (deadlines buried in notices, PT/IST
      traps), the skeleton, the two apps, deadline intelligence
      (formats incl. year-less dates + ranges, distractor rejection,
      IST normalisation), urgency bands + spooky tags, `.ics`
      calendar export, zero-cost/offline, test count (81).
- [ ] GitHub repo URL + working-app URL pasted and re-opened to verify.

## Kiro write-up (judges score this — be specific and truthful)

- [ ] Surfaces used (IDE/CLI/Web/Crew) and why.
- [ ] Spec-driven flow: how requirements → design → tasks were
      structured and reviewed; one concrete moment the spec prevented
      rework vs vibe coding.
- [ ] Steering: which steering rule changed Kiro's output most
      (candidate: "apps change vocabulary only").
- [ ] Agent hook: what it runs, when it fired, what it caught.
      (Build session: runner verified green/red outside Kiro;
      recreate via Kiro's Hooks UI and note any schema change.)
- [ ] Property-based testing: properties checked, anything caught.
      (Build session: seeded stdlib PBT; first run caught a wrong
      test oracle on DST — parser correct. Re-run in Kiro for the
      hands-on evidence and record the result.)
- [ ] MCP / powers / custom agents: only claim what was actually used.
- [ ] Honest split: starter skeleton (1 Dec) vs build-session work
      (`.ics` export, year-less dates, PBT, hook runner, real-notice
      samples) vs Swarnnim's Kiro session — `BUILD-LOG.md` has the
      exact split; judges reward candour over inflation.

## Demo video (< 3:00, public YouTube)

- [ ] Follows `demo-video-script.md` with `VIDEO-FIXES.md` applied
      (hook narration, 81 tests, Kiro hook clip); shows the project
      working end-to-end on this machine.
- [ ] No third-party trademarks/copyrighted music without permission.
- [ ] Uploaded public; link re-opened and verified before submitting.

## Final pass

- [ ] Re-read the Official Rules tab once.
- [ ] Submit, then re-open the submission page and click every link.
- [ ] Screenshot the submitted state for your records.
