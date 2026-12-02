# Tech steering — Skeleton Notice Crew

- Python 3.11+, standard library only. No third-party packages, no
  network calls, no API keys, no credentials anywhere in the repo.
- All datetimes are timezone-aware and normalised to IST (UTC+05:30).
  Never compare naive and aware datetimes.
- Tests: stdlib `unittest`, run with
  `PYTHONPATH=skeleton python3 -m unittest discover -s tests`.
  Every behaviour change lands with a test; fixed `now` values keep
  tests deterministic. Property-based tests (`tests/test_properties.py`)
  use seeded `random.Random` — no third-party PBT library — and check
  the invariants in design.md plus the `.ics` round-trip.
- The test-on-save hook (`.kiro/hooks/run-tests.json`) runs
  `.kiro/hooks/run-tests.py`; a red suite blocks task completion.
- `.ics` output follows RFC 5545: UTC timestamps on the wire,
  §3.3.11 text escaping, 75-octet line folding, deterministic UIDs.
  Validity is proven by `parse_ics` round-trip tests, never assumed.
- Year-less dates ("close 6 Dec") infer the year from the injected
  `now`, rolling forward when the date is >~6 months past; date
  ranges resolve to the range end.
- Secondary deadlines surface ("Also in this notice"); decoy dates
  introduced by distractor words never do. Explicit PST/PDT/EST/EDT
  are fixed offsets; PT/ET follow DST. Category keywords match
  whole words only, never substrings.
- A naive `--now` means IST, never machine-local time.
- Notice text is untrusted input: always HTML-escape it in renderers.
- Keep the skeleton app-agnostic. If a change mentions "exam" or
  "shift", it belongs in an app config, not in `skeleton/`.
- Style: small pure functions, dataclasses for data, docstrings that
  cite the requirement ID they implement.
