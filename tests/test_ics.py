"""Tests for .ics calendar export (.kiro/specs/ics-calendar-export/).

Run:  PYTHONPATH=skeleton python3 -m unittest discover -s tests -v
Fixed "now" = 1 Dec 2026, 21:00 IST.
"""
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skeleton"))

from notice_crew import build_board
from notice_crew.dates import IST
from notice_crew.ics import (
    card_slug,
    escape_text,
    fold_line,
    ics_for_notice,
    parse_ics,
    render_ics,
)

import importlib.util


def _load_app(folder: str):
    spec = importlib.util.spec_from_file_location(f"app_{folder}", ROOT / "apps" / folder / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STUDENT = _load_app("haunted-deadline-board")
NOW = datetime(2026, 12, 1, 21, 0, tzinfo=IST)

TEXTS = [
    "Kiroween submission. Deadline is 4 Dec 2026 at 2:00 PM PT.",
    "Lab report. Submit by 3 Dec 2026, 11:59 PM IST.",
    "Dateless circular with no date at all.",
]


class TestIcsStructure(unittest.TestCase):
    def setUp(self):
        self.board = build_board(TEXTS, STUDENT.CONFIG, now=NOW)
        self.ics = render_ics(self.board, STUDENT.CONFIG, now=NOW)

    def test_calendar_skeleton(self):
        self.assertTrue(self.ics.startswith("BEGIN:VCALENDAR"))
        self.assertIn("VERSION:2.0", self.ics)
        self.assertIn("PRODID:", self.ics)
        self.assertTrue(self.ics.rstrip().endswith("END:VCALENDAR"))

    def test_one_event_per_dated_notice(self):
        events = parse_ics(self.ics)
        self.assertEqual(len(events), 2)  # dateless card excluded

    def test_skipped_unknown_counted(self):
        self.assertIn("X-SKELETON-SKIPPED-UNKNOWN:1", self.ics)

    def test_dtstart_converted_to_utc(self):
        events = parse_ics(self.ics)
        kiroween = [e for e in events if "Kiroween" in e["summary"]][0]
        # 5 Dec 03:30 IST == 4 Dec 22:00 UTC.
        self.assertEqual(kiroween["dtstart"], datetime(2026, 12, 4, 22, 0, tzinfo=timezone.utc))

    def test_dtend_is_30_minutes_after_start(self):
        for e in parse_ics(self.ics):
            self.assertEqual(e["dtend"] - e["dtstart"], timedelta(minutes=30))

    def test_dtstamp_uses_injected_now(self):
        self.assertIn("DTSTAMP:20261201T153000Z", self.ics)  # 21:00 IST

    def test_description_carries_action_and_audit_fields(self):
        events = parse_ics(self.ics)
        lab = [e for e in events if "Lab report" in e["summary"]][0]
        self.assertIn("Next action:", lab["description"])
        self.assertIn("Urgency:", lab["description"])
        self.assertIn("3 Dec 2026", lab["description"])  # raw deadline text

    def test_empty_board_is_valid_calendar(self):
        ics = render_ics([], STUDENT.CONFIG, now=NOW)
        self.assertEqual(parse_ics(ics), [])

    def test_uid_stable_and_unique(self):
        again = render_ics(self.board, STUDENT.CONFIG, now=NOW + timedelta(days=1))
        uids_a = [e["uid"] for e in parse_ics(self.ics)]
        uids_b = [e["uid"] for e in parse_ics(again)]
        self.assertEqual(uids_a, uids_b)  # DTSTAMP differs, UIDs do not
        self.assertEqual(len(set(uids_a)), len(uids_a))

    def test_alarms_and_uid_strength(self):
        # Judge-fix pass (ICS-6): every event carries -1d and -1h
        # alarms; round-trip parsing keeps the event description
        # intact (alarm DESCRIPTIONs must not overwrite it); and two
        # notices sharing title+deadline but differing in source get
        # distinct UIDs instead of merging on re-import.
        self.assertIn("TRIGGER:-P1D", self.ics)
        self.assertIn("TRIGGER:-PT1H", self.ics)
        lab = [e for e in parse_ics(self.ics) if "Lab report" in e["summary"]][0]
        self.assertIn("Next action:", lab["description"])
        twins = build_board([
            "Subject: Fee deadline\nFrom: Accounts office\nPay by 3 Dec 2026.",
            "Subject: Fee deadline\nFrom: Hostel office\nPay by 3 Dec 2026.",
        ], STUDENT.CONFIG, now=NOW)
        uids = [e["uid"] for e in parse_ics(render_ics(twins, STUDENT.CONFIG, now=NOW))]
        self.assertEqual(len(set(uids)), 2)


class TestIcsTextSafety(unittest.TestCase):
    def test_escape_round_trip(self):
        raw = "Fees, fines; bring \\ receipt\nsecond line"
        self.assertNotIn("\nsecond", escape_text(raw))
        board = build_board([f"Subject: {raw}\nDue 3 Dec 2026."], STUDENT.CONFIG, now=NOW)
        events = parse_ics(render_ics(board, STUDENT.CONFIG, now=NOW))
        self.assertEqual(events[0]["summary"], board[0].title)

    def test_physical_lines_within_75_octets(self):
        long_title = "Subject: " + ("Very long hackathon notice title " * 12) + "\nDue 3 Dec 2026."
        board = build_board([long_title], STUDENT.CONFIG, now=NOW)
        ics = render_ics(board, STUDENT.CONFIG, now=NOW)
        for line in ics.split("\r\n"):
            self.assertLessEqual(len(line.encode("utf-8")), 75, line)
        events = parse_ics(ics)
        self.assertEqual(events[0]["summary"], board[0].title)  # folding is lossless

    def test_fold_line_keeps_multibyte_characters_intact(self):
        line = "SUMMARY:" + "🎃" * 40
        folded = fold_line(line)
        for physical in folded.split("\r\n"):
            self.assertLessEqual(len(physical.encode("utf-8")), 75)
        self.assertEqual(folded.replace("\r\n ", ""), line)

    def test_parse_rejects_non_calendar(self):
        with self.assertRaises(ValueError):
            parse_ics("not a calendar at all")


class TestPerCardExport(unittest.TestCase):
    def test_single_card_calendar(self):
        board = build_board(TEXTS, STUDENT.CONFIG, now=NOW)
        dated = [n for n in board if n.deadline][0]
        events = parse_ics(ics_for_notice(dated, STUDENT.CONFIG, now=NOW))
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["summary"], dated.title)

    def test_undated_card_refused(self):
        board = build_board(["No date here."], STUDENT.CONFIG, now=NOW)
        with self.assertRaises(ValueError):
            ics_for_notice(board[0], STUDENT.CONFIG, now=NOW)

    def test_card_slug_is_filesystem_safe(self):
        self.assertEqual(card_slug("Exam: viva / viva (final)!"), "exam-viva-viva-final")
        self.assertTrue(card_slug("🎃🎃"))  # never empty


class TestAppsWriteIcs(unittest.TestCase):
    def test_app_main_writes_board_and_card_ics(self):
        with tempfile.TemporaryDirectory() as tmp:
            rc = STUDENT.main(["--now", NOW.isoformat(), "--out", tmp])
            self.assertEqual(rc, 0)
            board_ics = Path(tmp) / "board.ics"
            self.assertTrue(board_ics.exists())
            events = parse_ics(board_ics.read_text(encoding="utf-8"))
            self.assertEqual(len(events), 8)  # all 8 student samples are dated
            cards = sorted((Path(tmp) / "cards").glob("*.ics"))
            self.assertEqual(len(cards), 8)
            for card in cards:
                self.assertEqual(len(parse_ics(card.read_text(encoding="utf-8"))), 1)


if __name__ == "__main__":
    unittest.main()
