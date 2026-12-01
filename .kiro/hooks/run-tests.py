#!/usr/bin/env python3
"""Test-on-save hook runner (task 13).

The Kiro agent hook in run-tests.json invokes this script whenever a
Python file under skeleton/, apps/ or tests/ is saved. It runs the
unit suite and reports failing test names first, so a red suite is
impossible to miss. Exit code mirrors the suite (0 = green).

Usage:
    python3 .kiro/hooks/run-tests.py                 # full suite
    python3 .kiro/hooks/run-tests.py tests.test_ics  # one module

In Kiro, recreate the hook via the Agent Hooks UI (fileSave trigger,
same patterns) and point its action at this script; replace
run-tests.json with the Kiro-generated file if the schema differs.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main(argv: list[str]) -> int:
    targets = argv or ["discover", "-s", "tests"]
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "skeleton")
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", *targets],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    output = proc.stdout + proc.stderr
    if proc.returncode == 0:
        ran = next((ln for ln in output.splitlines() if ln.startswith("Ran ")), "")
        print(f"[hook] tests green ({ran.strip()})")
        return 0
    print("[hook] TESTS FAILING — do not mark the task complete:")
    for line in output.splitlines():
        if line.startswith(("FAIL:", "ERROR:")):
            print(f"  {line}")
    tail = output.strip().splitlines()[-1] if output.strip() else ""
    print(f"  {tail}")
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
