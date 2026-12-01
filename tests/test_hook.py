"""Tests for the test-on-save hook wiring (task 13).

The hook runner is exercised against one fast test only, so the suite
does not recursively run itself.
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK_JSON = ROOT / ".kiro" / "hooks" / "run-tests.json"
HOOK_RUNNER = ROOT / ".kiro" / "hooks" / "run-tests.py"


class TestHookWiring(unittest.TestCase):
    def test_hook_json_is_valid_and_points_at_real_paths(self):
        hook = json.loads(HOOK_JSON.read_text(encoding="utf-8"))
        self.assertEqual(hook["trigger"]["type"], "fileSave")
        for pattern in hook["trigger"]["patterns"]:
            folder = pattern.split("/")[0]
            self.assertTrue((ROOT / folder).is_dir(), pattern)
        self.assertIn("run-tests.py", hook["action"]["prompt"])

    def test_hook_runner_exists_and_reports_green(self):
        self.assertTrue(HOOK_RUNNER.exists())
        proc = subprocess.run(
            [sys.executable, str(HOOK_RUNNER),
             "tests.test_ics.TestPerCardExport.test_card_slug_is_filesystem_safe"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("tests green", proc.stdout)

    def test_hook_runner_reports_failures(self):
        proc = subprocess.run(
            [sys.executable, str(HOOK_RUNNER), "tests.test_ics.NoSuchTestClass"],
            cwd=ROOT, capture_output=True, text=True, timeout=120,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("TESTS FAILING", proc.stdout)


if __name__ == "__main__":
    unittest.main()
