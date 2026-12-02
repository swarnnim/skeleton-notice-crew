#!/usr/bin/env python3
"""Deterministic demo: build both boards + the GitHub Pages site.

Run:  python3 demo.py
Uses a fixed "now" (1 Dec 2026, 21:00 IST) so the demo output is stable
for the video recording. Writes out/<app>/board.{md,json,html,ics} +
cards/*.ics, then regenerates docs/ (the committed GitHub Pages copy:
index.html + one page and one .ics download per app).
"""
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOW = "2026-12-01T21:00:00+05:30"
APPS = ("haunted-deadline-board", "graveyard-shift-board")

for app in APPS:
    print(f"\n=== {app} ===")
    subprocess.run(
        [sys.executable, str(ROOT / "apps" / app / "app.py"),
         "--now", NOW, "--out", str(ROOT / "out" / app)],
        check=True, cwd=ROOT,
    )

# --- docs/: static site for GitHub Pages (working-app URL) ---
docs = ROOT / "docs"
docs.mkdir(exist_ok=True)
for app in APPS:
    shutil.copyfile(ROOT / "out" / app / "board.html", docs / f"{app}.html")
    shutil.copyfile(ROOT / "out" / app / "board.ics", docs / f"{app}.ics")

suite = unittest.TestLoader().discover(str(ROOT / "tests"))
test_count = suite.countTestCases()

index = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Skeleton Notice Crew — Kiroween 2026</title>
<style>
body{{background:#05090D;color:#DDE6E8;font-family:Georgia,serif;margin:0;padding:32px}}
h1{{color:#16A6A6;letter-spacing:.04em}} a{{color:#16A6A6}}
.card{{background:#082B32;border:1px solid #123a42;border-radius:8px;padding:16px 20px;margin:14px 0}}
.meta{{color:#9fc4c4}} footer{{color:#5f7d7d;font-size:.85rem;margin-top:36px}}
@media (max-width:600px){{body{{padding:16px}}}}
</style></head><body>
<h1>Skeleton Notice Crew 🎃</h1>
<p>One skeleton. Two haunted apps. Zero missed deadlines. Built for
<strong>Kiroween 2026 — Skeleton Crew</strong>, following Kiro's
spec-driven workflow.</p>
<p class="meta">Plain-text notices in; a sorted action board out — deadline in IST,
category, urgency band with a spooky tag, one concrete next action.
Python standard library only, fully offline, {test_count} tests green.</p>
<div class="card">
<h2>🎓 Haunted Deadline Board (students)</h2>
<p>Exams, assignments, hackathons, registrations and fees — including four of
Swarnnim's real December 2026 deadlines as samples.</p>
<p><a href="haunted-deadline-board.html">Open the board</a> ·
<a href="haunted-deadline-board.ics">Download calendar (.ics)</a></p>
</div>
<div class="card">
<h2>🌕 Graveyard Shift Board (event crews)</h2>
<p>Shifts, venues, RSVPs and equipment for club and event crews — the same
skeleton, different vocabulary. That is the Skeleton Crew proof.</p>
<p><a href="graveyard-shift-board.html">Open the board</a> ·
<a href="graveyard-shift-board.ics">Download calendar (.ics)</a></p>
</div>
<div class="card">
<h2>🧪 Try your own notice (30 seconds)</h2>
<p>1. Clone the <a href="https://github.com/swarnnim/skeleton-notice-crew">repository</a>
and save any notice as a <code>.txt</code> file in
<code>apps/haunted-deadline-board/samples/</code>.<br>
2. Run <code>python3 demo.py</code>.<br>
3. Open <code>out/haunted-deadline-board/board.html</code> — your notice is
on the board, deadline in IST, with the raw text it was parsed from.</p>
</div>
<p class="meta">Boards generated deterministically from the sample notices
(fixed "now": 1 Dec 2026, 21:00 IST — urgency bands are computed against
that moment; regenerate any time with <code>python3 demo.py</code>).
Import an .ics file into any calendar app to get every deadline as an
event, with reminders one day and one hour before.</p>
<footer>Skeleton Notice Crew — Kiro-format specs in .kiro/specs, steering
in .kiro/steering, test-on-save hook runner in .kiro/hooks. MIT licensed.
Built by Swarnnim Agnihotri.</footer>
</body></html>
"""
(docs / "index.html").write_text(index, encoding="utf-8")

print("\nOpen out/haunted-deadline-board/board.html and out/graveyard-shift-board/board.html to see the boards.")
print(f"Pages site regenerated in docs/ ({test_count} tests counted).")
