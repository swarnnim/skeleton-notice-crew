"""Property-based tests (task 14) — stdlib only, seeded and deterministic.

Kiro's property-based testing generates inputs and checks invariants.
This suite does the same with `random.Random` under fixed seeds, so it
runs anywhere with no third-party packages (REQ-6) and fails
reproducibly. Properties come from design.md "Testing strategy" plus
the .ics round-trip from the ics-calendar-export spec.

Run:  PYTHONPATH=skeleton python3 -m unittest discover -s tests -v
"""
import json
import random
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skeleton"))

from notice_crew import build_board, parse_notice, render_html, render_json
from notice_crew.dates import IST, find_deadline
from notice_crew.ics import parse_ics, render_ics
from notice_crew.scoring import URGENCY_ORDER, urgency_for

import importlib.util


def _load_app(folder: str):
    spec = importlib.util.spec_from_file_location(f"app_{folder}", ROOT / "apps" / folder / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STUDENT = _load_app("haunted-deadline-board")
CREW = _load_app("graveyard-shift-board")
NOW = datetime(2026, 12, 1, 21, 0, tzinfo=IST)
RNG = random.Random(20261201)  # fixed seed: failures reproduce exactly
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def random_deadline_text(rng: random.Random) -> tuple[str, datetime]:
    """A deadline sentence in a random supported format + its truth."""
    day = rng.randint(1, 28)
    month = rng.randint(1, 12)
    year = rng.choice([2026, 2027])
    hour = rng.randint(0, 23)
    minute = rng.choice([0, 15, 30, 45, 59])
    # Truth must be DST-aware: July PT is PDT (-7), December PT is PST
    # (-8). The first PBT run caught this oracle using a fixed -8; the
    # parser (ZoneInfo) was right. See BUILD-LOG.md.
    try:
        from zoneinfo import ZoneInfo

        pt = ZoneInfo("America/Los_Angeles")
    except Exception:  # pragma: no cover - tzdata-less hosts
        pt = timezone(timedelta(hours=-8))
    tzname, tz = rng.choice([("IST", IST), ("UTC", timezone.utc), ("PT", pt)])
    truth = datetime(year, month, day, hour, minute, tzinfo=tz).astimezone(IST)
    mon = MONTHS[month - 1]
    h12 = hour % 12 or 12
    ampm = "AM" if hour < 12 else "PM"
    fmt = rng.randint(0, 3)
    if fmt == 0:
        text = f"Submit by {day} {mon} {year}, {h12}:{minute:02d} {ampm} {tzname}."
    elif fmt == 1:
        text = f"Deadline: {year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d} {tzname}."
    elif fmt == 2:
        text = f"Closes {h12}:{minute:02d} {ampm} {tzname} on {day} {mon} {year}."
    else:
        text = f"Last date {day:02d}/{month:02d}/{year} {h12}:{minute:02d} {ampm} {tzname}."
    return text, truth


class TestDeadlineProperties(unittest.TestCase):
    def test_random_formats_parse_to_truth_in_ist(self):
        for _ in range(300):
            text, truth = random_deadline_text(RNG)
            dt, _ = find_deadline(text, NOW)
            self.assertIsNotNone(dt, text)
            self.assertEqual(dt.utcoffset(), timedelta(hours=5, minutes=30), text)
            self.assertEqual(dt, truth, text)

    def test_yearless_dates_land_near_now_with_right_month_day(self):
        for _ in range(200):
            day = RNG.randint(1, 28)
            month = RNG.randint(1, 12)
            text = f"Apply by {day} {MONTHS[month - 1]}."
            dt, _ = find_deadline(text, NOW)
            self.assertIsNotNone(dt, text)
            self.assertEqual((dt.month, dt.day), (month, day), text)
            self.assertGreaterEqual(dt, NOW - timedelta(days=183), text)
            self.assertLessEqual(dt, NOW + timedelta(days=366), text)

    def test_find_deadline_is_deterministic(self):
        for _ in range(100):
            text, _ = random_deadline_text(RNG)
            self.assertEqual(find_deadline(text, NOW), find_deadline(text, NOW))


class TestBoardProperties(unittest.TestCase):
    def _random_texts(self, n: int) -> list[str]:
        texts = []
        for i in range(n):
            kind = RNG.randint(0, 2)
            if kind == 0:
                texts.append(f"Notice {i} with no date at all.")
            elif kind == 1:
                texts.append(f"Notice {i}. " + random_deadline_text(RNG)[0])
            else:
                texts.append(f"Notice {i}. Locks in {RNG.randint(0, 20)} days.")
        return texts

    def test_board_order_non_decreasing_unknowns_last(self):
        for _ in range(100):
            board = build_board(self._random_texts(RNG.randint(0, 12)), STUDENT.CONFIG, now=NOW)
            dated = [n.deadline for n in board if n.deadline is not None]
            self.assertEqual(dated, sorted(dated))
            seen_unknown = False
            for n in board:
                if n.deadline is None:
                    seen_unknown = True
                self.assertFalse(seen_unknown and n.deadline is not None)

    def test_every_card_has_valid_category_and_urgency(self):
        allowed = set(STUDENT.CONFIG.category_keywords) | {"general"}
        for _ in range(100):
            board = build_board(self._random_texts(6), STUDENT.CONFIG, now=NOW)
            for n in board:
                self.assertIn(n.category, allowed)
                self.assertIn(n.urgency, URGENCY_ORDER)
                self.assertTrue(n.next_action)
                self.assertTrue(n.spooky_tag)

    def test_json_round_trip_preserves_deadlines(self):
        for _ in range(50):
            board = build_board(self._random_texts(8), STUDENT.CONFIG, now=NOW)
            payload = json.loads(render_json(board, STUDENT.CONFIG))
            self.assertEqual(payload["count"], len(board))
            for notice, row in zip(board, payload["notices"]):
                if notice.deadline is None:
                    self.assertIsNone(row["deadline_ist"])
                else:
                    self.assertEqual(datetime.fromisoformat(row["deadline_ist"]), notice.deadline)


class TestRenderingProperties(unittest.TestCase):
    def test_html_never_emits_unescaped_notice_text(self):
        alphabet = "<>&\"'/=scriptalert() "
        for _ in range(200):
            payload = "".join(RNG.choice(alphabet) for _ in range(RNG.randint(5, 40)))
            board = build_board([f"Subject: {payload}\nDue 3 Dec 2026."], STUDENT.CONFIG, now=NOW)
            page = render_html(board, STUDENT.CONFIG)
            if "<" in payload or ">" in payload:
                self.assertNotIn(payload, page)
            self.assertNotIn("<script>", page)

    def test_ics_round_trip_preserves_events(self):
        for _ in range(50):
            texts = []
            for i in range(RNG.randint(1, 6)):
                texts.append(f"Subject: Event {i}, phase; {i}\n" + random_deadline_text(RNG)[0])
            board = build_board(texts, STUDENT.CONFIG, now=NOW)
            events = parse_ics(render_ics(board, STUDENT.CONFIG, now=NOW))
            dated = [n for n in board if n.deadline is not None]
            self.assertEqual(len(events), len(dated))
            for notice, event in zip(dated, events):
                self.assertEqual(event["summary"], notice.title)
                self.assertEqual(event["dtstart"], notice.deadline.astimezone(timezone.utc))


class TestScoringProperties(unittest.TestCase):
    def test_urgency_band_is_monotonic_in_deadline(self):
        offsets = sorted(RNG.randint(-240, 720) for _ in range(200))  # hours
        bands = [URGENCY_ORDER.index(urgency_for(NOW + timedelta(hours=h), NOW)) for h in offsets]
        self.assertEqual(bands, sorted(bands))

    def test_same_text_diverges_across_apps(self):
        student_words = ["exam", "assignment", "hackathon", "registration", "fee"]
        crew_words = ["shift", "venue", "rsvp", "equipment", "event"]
        for _ in range(50):
            text = (f"{RNG.choice(student_words)} {RNG.choice(crew_words)} "
                    f"notice. Due {RNG.randint(2, 20)} Dec 2026.")
            a = parse_notice(text, STUDENT.CONFIG, NOW)
            b = parse_notice(text, CREW.CONFIG, NOW)
            self.assertNotEqual(a.category, b.category, text)
            self.assertNotEqual(a.next_action, b.next_action, text)
            self.assertNotEqual(a.spooky_tag, b.spooky_tag, text)


if __name__ == "__main__":
    unittest.main()
