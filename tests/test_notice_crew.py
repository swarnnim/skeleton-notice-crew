"""Tests for the Skeleton Notice Crew skeleton and both apps.

Run:  PYTHONPATH=skeleton python3 -m unittest discover -s tests -v
Fixed "now" = 1 Dec 2026, 21:00 IST (the evening this pack was built).
"""
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skeleton"))
sys.path.insert(0, str(ROOT / "apps" / "haunted-deadline-board"))
sys.path.insert(0, str(ROOT / "apps" / "graveyard-shift-board"))

from notice_crew import build_board, parse_notice, render_html, render_json, render_markdown
from notice_crew.dates import IST, find_deadline
from notice_crew.scoring import urgency_for

import importlib.util


def _load_app(folder: str):
    spec = importlib.util.spec_from_file_location(f"app_{folder}", ROOT / "apps" / folder / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STUDENT = _load_app("haunted-deadline-board")
CREW = _load_app("graveyard-shift-board")
NOW = datetime(2026, 12, 1, 21, 0, tzinfo=IST)


class TestDates(unittest.TestCase):
    def test_day_month_year_with_time_ist(self):
        dt, _ = find_deadline("Submit by 3 Dec 2026, 11:59 PM IST.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 3, 23, 59, tzinfo=IST))

    def test_pt_converts_to_ist_next_morning(self):
        # Kiroween's own deadline: 4 Dec 2:00 PM PT = 5 Dec 03:30 IST.
        dt, _ = find_deadline("Deadline is 4 Dec 2026 at 2:00 PM PT.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 5, 3, 30, tzinfo=IST))

    def test_utc_converts_to_ist(self):
        dt, _ = find_deadline("Closes 2026-12-04 14:00 UTC.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 4, 19, 30, tzinfo=IST))

    def test_month_first_format(self):
        dt, _ = find_deadline("Apply by December 20, 2026.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-20")

    def test_indian_numeric_format(self):
        dt, _ = find_deadline("Reserve by 06/12/2026.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-06")

    def test_date_only_means_end_of_day(self):
        dt, _ = find_deadline("Last date: 5 Dec 2026.", NOW)
        self.assertEqual((dt.hour, dt.minute), (23, 59))

    def test_distractor_issued_date_rejected(self):
        text = "Issued on 28 Nov 2026. Submit the report by 3 Dec 2026, 11:59 PM IST."
        dt, _ = find_deadline(text, NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-03")

    def test_tomorrow_relative(self):
        dt, _ = find_deadline("The roster locks tomorrow.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-02")

    def test_in_n_days_relative(self):
        dt, _ = find_deadline("Headcount closes in 3 days.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-04")

    def test_next_weekday_relative(self):
        # 1 Dec 2026 is a Tuesday; next Friday = 4 Dec.
        dt, _ = find_deadline("Bring the form next Friday.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-04")

    def test_no_date_returns_none(self):
        dt, raw = find_deadline("Please read the attached circular carefully.", NOW)
        self.assertIsNone(dt)
        self.assertEqual(raw, "")

    def test_comma_before_time_is_parsed(self):
        dt, _ = find_deadline("Deadline 2 Dec 2026, 9:00 AM IST.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 2, 9, 0, tzinfo=IST))

    def test_ordinal_suffix(self):
        dt, _ = find_deadline("Submit by 5th December 2026.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-05")

    # --- Task 15 (build session): Swarnnim's real notices exposed year-less dates.
    # Real circulars write "close 6 Dec, 11:55 PM IST" with no year; the
    # starter parser returned None (or worse, picked a distractor date).

    def test_yearless_day_month_with_time(self):
        dt, _ = find_deadline("Prototype submissions close 6 Dec, 11:55 PM IST.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 6, 23, 55, tzinfo=IST))

    def test_yearless_date_only_means_end_of_day(self):
        dt, _ = find_deadline("Your monthly SIP instalment is due 4 Dec.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 4, 23, 59, tzinfo=IST))

    def test_yearless_pt_converts_to_ist(self):
        # Kiroween credit requests: 1 Dec 12:00 PM PT = 2 Dec 01:30 IST.
        dt, _ = find_deadline("Credit requests close 1 Dec 12:00 PM PT.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 2, 1, 30, tzinfo=IST))

    def test_yearless_time_first(self):
        dt, _ = find_deadline("Submit before 01:30 IST on 2 Dec.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 2, 1, 30, tzinfo=IST))

    def test_yearless_month_first(self):
        dt, _ = find_deadline("Apply by Dec 6, 11:55 PM.", NOW)
        self.assertEqual(dt, datetime(2026, 12, 6, 23, 55, tzinfo=IST))

    def test_yearless_january_rolls_to_next_year(self):
        dt, _ = find_deadline("Apply by 20 Jan.", NOW)  # NOW is 1 Dec 2026
        self.assertEqual(dt.date().isoformat(), "2027-01-20")

    def test_yearless_recent_past_stays_this_year(self):
        dt, _ = find_deadline("The fee was due 28 Nov.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-11-28")

    def test_date_range_uses_range_end(self):
        dt, _ = find_deadline("Submission window: 4-6 Dec 2026.", NOW)
        self.assertEqual(dt.date().isoformat(), "2026-12-06")
        dt, _ = find_deadline("Submission window: 4–6 Dec.", NOW)  # en dash, no year
        self.assertEqual(dt.date().isoformat(), "2026-12-06")

    def test_yearless_deadline_beats_full_date_distractor(self):
        # The dangerous starter miss: it returned the 1 Dec registration
        # date because the real (year-less) deadline was invisible.
        text = "Registered on 1 Dec 2026. Prototype submissions close 6 Dec, 11:55 PM IST."
        dt, _ = find_deadline(text, NOW)
        self.assertEqual(dt, datetime(2026, 12, 6, 23, 55, tzinfo=IST))

    def test_explicit_pst_is_fixed_offset_not_dst(self):
        # Judge-fix pass (REQ-2.10): PST names a fixed offset (UTC-8)
        # even in July; PT follows DST (PDT, UTC-7). The mirror image
        # of the oracle bug the property tests caught in the build
        # session — the parser had it this time.
        dt, _ = find_deadline("Submit by 18 Jul 2026, 11:00 PM PST.", NOW)
        self.assertEqual(dt, datetime(2026, 7, 19, 12, 30, tzinfo=IST))
        dt, _ = find_deadline("Submit by 18 Jul 2026, 11:00 PM PT.", NOW)
        self.assertEqual(dt, datetime(2026, 7, 19, 11, 30, tzinfo=IST))


class TestUrgency(unittest.TestCase):
    def test_overdue(self):
        self.assertEqual(urgency_for(NOW - timedelta(hours=1), NOW), "overdue")

    def test_critical_within_24h(self):
        self.assertEqual(urgency_for(NOW + timedelta(hours=24), NOW), "critical")

    def test_urgent_within_72h(self):
        self.assertEqual(urgency_for(NOW + timedelta(hours=25), NOW), "urgent")
        self.assertEqual(urgency_for(NOW + timedelta(hours=72), NOW), "urgent")

    def test_soon_within_7_days(self):
        self.assertEqual(urgency_for(NOW + timedelta(days=7), NOW), "soon")

    def test_later_beyond_7_days(self):
        self.assertEqual(urgency_for(NOW + timedelta(days=8), NOW), "later")

    def test_unknown_when_no_deadline(self):
        self.assertEqual(urgency_for(None, NOW), "unknown")


class TestExtraction(unittest.TestCase):
    def test_subject_becomes_title(self):
        n = parse_notice("Subject: Exam timetable\nFrom: Exam cell\nExam due 12 Dec 2026.", STUDENT.CONFIG, NOW)
        self.assertEqual(n.title, "Exam timetable")
        self.assertEqual(n.source, "Exam cell")

    def test_first_line_title_fallback(self):
        n = parse_notice("Lab report submission\nSubmit by 3 Dec 2026.", STUDENT.CONFIG, NOW)
        self.assertEqual(n.title, "Lab report submission")

    def test_student_category_exam(self):
        n = parse_notice("Midterm exam and viva schedule. Exam on 12 Dec 2026.", STUDENT.CONFIG, NOW)
        self.assertEqual(n.category, "exam")

    def test_crew_category_shift(self):
        n = parse_notice("Volunteer shift roster and duty list. Locks tomorrow.", CREW.CONFIG, NOW)
        self.assertEqual(n.category, "shift")

    def test_same_text_different_apps_different_actions(self):
        text = "Volunteer shift roster. Exam registration help desk. Locks tomorrow."
        a = parse_notice(text, STUDENT.CONFIG, NOW)
        b = parse_notice(text, CREW.CONFIG, NOW)
        self.assertNotEqual(a.next_action, b.next_action)
        self.assertNotEqual(a.spooky_tag, b.spooky_tag)

    def test_unknown_deadline_tagged_for_manual_check(self):
        n = parse_notice("General circular with no dates at all.", STUDENT.CONFIG, NOW)
        self.assertEqual(n.urgency, "unknown")
        self.assertIn("VERIFY", n.spooky_tag)

    def test_category_word_boundaries(self):
        # Judge-fix pass (REQ-1.5): substring counting read "latest"
        # as "test" and "example" as "exam". Whole-word matching only.
        n = parse_notice("Latest example circular. Due 3 Dec 2026.", STUDENT.CONFIG, NOW)
        self.assertEqual(n.category, "general")
        n = parse_notice("Contest results and latest test schedule. Due 3 Dec 2026.",
                         STUDENT.CONFIG, NOW)
        self.assertEqual(n.category, "exam")  # the standalone "test", once


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.texts = [
            "Later thing. Registration closes 20 Dec 2026.",
            "Soon thing. Submit by 3 Dec 2026, 11:59 PM IST.",
            "Dateless thing with no date.",
            "Critical thing. Deadline 2 Dec 2026, 9:00 AM IST.",
        ]
        self.board = build_board(self.texts, STUDENT.CONFIG, now=NOW)

    def test_sorted_earliest_first_unknown_last(self):
        titles = [n.title for n in self.board]
        self.assertEqual(titles[0], "Critical thing. Deadline 2 Dec 2026, 9:00 AM IST.")
        self.assertEqual(titles[-1], "Dateless thing with no date.")

    def test_markdown_has_sections_and_actions(self):
        md = render_markdown(self.board, STUDENT.CONFIG)
        self.assertIn("# Haunted Deadline Board", md)
        self.assertIn("Next action:", md)

    def test_json_round_trip(self):
        payload = json.loads(render_json(self.board, STUDENT.CONFIG))
        self.assertEqual(payload["count"], 4)
        self.assertEqual(payload["notices"][0]["urgency"], "critical")

    def test_html_escapes_untrusted_notice_text(self):
        board = build_board(["<script>alert(1)</script> due 3 Dec 2026."], STUDENT.CONFIG, now=NOW)
        page = render_html(board, STUDENT.CONFIG)
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_empty_board_renders(self):
        md = render_markdown([], STUDENT.CONFIG)
        self.assertIn("crypt is quiet", md)

    def test_card_audit_trail(self):
        # Judge-fix pass: every card shows the plain urgency band, a
        # human countdown, the raw text the deadline was parsed from,
        # and any secondary deadlines — the board never hides a date.
        page = render_html(self.board, STUDENT.CONFIG, now=NOW)
        self.assertIn('name="viewport"', page)
        self.assertIn("critical · due within 24h", page)
        self.assertIn("in 12h", page)  # 2 Dec 09:00 vs 1 Dec 21:00
        self.assertIn("Parsed from:", page)
        innodata_text = (ROOT / "apps" / "haunted-deadline-board" / "samples"
                         / "05-innodata-submission.txt").read_text(encoding="utf-8")
        board = build_board([innodata_text], STUDENT.CONFIG, now=NOW)
        md = render_markdown(board, STUDENT.CONFIG, now=NOW)
        self.assertIn("Also in this notice: 06 Dec 2026, 04:06 PM IST", md)


class TestAppsEndToEnd(unittest.TestCase):
    def _run_app(self, module, folder):
        samples = sorted((ROOT / "apps" / folder / "samples").glob("*.txt"))
        texts = [p.read_text(encoding="utf-8") for p in samples]
        return build_board(texts, module.CONFIG, now=NOW)

    def test_student_app_samples(self):
        board = self._run_app(STUDENT, "haunted-deadline-board")
        self.assertEqual(len(board), 8)
        kiroween = [n for n in board if "Kiroween 2026 hackathon" in n.title][0]
        self.assertEqual(kiroween.deadline, datetime(2026, 12, 5, 3, 30, tzinfo=IST))
        lab = [n for n in board if "lab report" in n.title.lower()][0]
        self.assertEqual(lab.deadline.date().isoformat(), "2026-12-03")  # not the 28 Nov issue date

    def test_student_app_real_notices(self):
        # Task 15: Swarnnim's own real December deadlines as samples.
        board = self._run_app(STUDENT, "haunted-deadline-board")
        by_title = {n.title: n for n in board}
        innodata = by_title["Innodata AI Hackathon — prototype submission"]
        # Year-less deadline beats the 1 Dec registration distractor;
        # the later of the two 6 Dec deadlines (submission) wins.
        self.assertEqual(innodata.deadline, datetime(2026, 12, 6, 23, 55, tzinfo=IST))
        self.assertEqual(innodata.category, "hackathon")
        homingo = by_title["Homingo Hack Days hackathon — submission window"]
        self.assertEqual(homingo.deadline, datetime(2026, 12, 6, 23, 59, tzinfo=IST))
        credits = by_title["Kiroween free credits — request closes tonight"]
        # Two genuine deadlines: the request close (1 Dec PT) is the
        # operative one tonight, not the 4 Dec redeem-by date.
        self.assertEqual(credits.deadline, datetime(2026, 12, 2, 1, 30, tzinfo=IST))
        self.assertEqual(credits.urgency, "critical")
        # Sample 08 is redacted for the public repo (amount/fund removed).
        sip = by_title["Monthly SIP due — instalment reminder"]
        self.assertEqual(sip.deadline, datetime(2026, 12, 4, 23, 59, tzinfo=IST))
        self.assertEqual(sip.category, "fee")

    def test_innodata_secondary_deadline_surfaced(self):
        # Judge-fix pass (REQ-2.9): team formation (16:06) must not be
        # hidden behind the submission close (23:55), and the 1 Dec
        # registration decoy must not resurface as a "deadline".
        board = self._run_app(STUDENT, "haunted-deadline-board")
        innodata = [n for n in board if "Innodata" in n.title][0]
        other = [dt for dt, _raw in innodata.other_dates]
        self.assertIn(datetime(2026, 12, 6, 16, 6, tzinfo=IST), other)
        self.assertNotIn(datetime(2026, 12, 1, 23, 59, tzinfo=IST), other)

    def test_credits_secondary_deadline_surfaced(self):
        board = self._run_app(STUDENT, "haunted-deadline-board")
        credits = [n for n in board if "credits" in n.title.lower()][0]
        other = [dt for dt, _raw in credits.other_dates]
        self.assertIn(datetime(2026, 12, 4, 23, 59, tzinfo=IST), other)

    def test_crew_app_samples(self):
        board = self._run_app(CREW, "graveyard-shift-board")
        self.assertEqual(len(board), 4)
        roster = [n for n in board if "roster" in n.title.lower()][0]
        self.assertEqual(roster.urgency, "urgent")  # tomorrow 23:59 is ~27h from 21:00
        gear = [n for n in board if "equipment" in n.title.lower()][0]
        self.assertEqual(gear.deadline.date().isoformat(), "2026-12-06")

    def test_apps_are_distinct(self):
        self.assertNotEqual(STUDENT.CONFIG.name, CREW.CONFIG.name)
        self.assertNotEqual(STUDENT.CONFIG.accent, CREW.CONFIG.accent)
        self.assertTrue(set(STUDENT.CONFIG.category_keywords).isdisjoint(CREW.CONFIG.category_keywords))

    def test_apps_share_one_runner(self):
        # Judge-fix pass: "apps are configuration only" is now literal.
        # Both apps call the skeleton's single run_app; neither app
        # file carries its own CLI logic. This test is the diff proof.
        self.assertIs(STUDENT.run_app, CREW.run_app)
        for folder in ("haunted-deadline-board", "graveyard-shift-board"):
            source = (ROOT / "apps" / folder / "app.py").read_text(encoding="utf-8")
            self.assertNotIn("argparse", source, folder)

    def test_naive_now_means_ist(self):
        # Judge-fix pass: --now without an offset is IST on any
        # machine (not machine-local); the Z form works too.
        boards = []
        for stamp in ("2026-12-01T21:00:00", "2026-12-01T21:00:00+05:30",
                      "2026-12-01T15:30:00Z"):
            with tempfile.TemporaryDirectory() as tmp:
                rc = STUDENT.main(["--now", stamp, "--out", tmp])
                self.assertEqual(rc, 0)
                boards.append((Path(tmp) / "board.json").read_text(encoding="utf-8"))
        self.assertEqual(boards[0], boards[1])
        self.assertEqual(boards[0], boards[2])


if __name__ == "__main__":
    unittest.main()
