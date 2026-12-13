# Crew tests (run_all.py)

classification: [ATTN-PUBLIC]

- **Scope:** How are the crew tests run, what do they cover, and what do they leave behind?
- **Keywords:** tests, run_all, fixtures, CI
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/tests/`; `.github/workflows/public-gate.yml`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Usage

```text
python crew/tests/run_all.py
```

Works from any directory. It sets `PYTHONPATH` to `crew/`, runs each `test_*.py` as its own process, prints one `ok`/`FAIL` line per file, deletes the temporary folders the tests create (`fake-*`, `tmp*`, `test-home-*`, `send-test-*`, `status-fixture-*`), and prints `ALL PASS` (exit 0) or `FAILED: <files>` (exit 1). The sanitiser tests are separate: `python -m unittest discover -s tools/sanitize/tests`.

## Coverage

| File | Covers |
| --- | --- |
| `test_handler.py` | Hook decisions (closing types, failures, skips) and presence records. |
| `test_send_d.py`, `test_recheck.py` | Multi-recipient send, `--if-active`, recheck, partial failure, status snapshots. |
| `test_stalled.py`, `test_turn_format.py` | Open and stalled tasks, log parsing, dry-run output. |
| `test_status.py` | State decisions against throwaway git fixtures. |

No test sends a real message: `hermes send` is stubbed.

## Needs

Python 3.11 or newer, and `git` for `test_status.py`. The tests use `crew/addresses.example.json`, not a live address book.

## CI

`public-gate.yml` runs the crew tests after the sanitiser tests and the gate, on Linux with Python 3.12. First run on CI: to verify (the tests were run locally on Windows only).

## Differs from the live copy

`run_all.py` and three test files are identical to the live ones after sanitising (the sanitiser turns a fixture e-mail address in `test_status.py` into `<EMAIL>`, which the test accepts as an opaque string); `test_handler.py`, `test_stalled.py` and `test_turn_format.py` are edited as described in the script pages ([hook handler](50-hook-handler.md), [crew_stalled](40-crew-stalled.md)).

## Known limit

On Windows the cleanup can leave one `status-fixture-*` folder behind: `run_all.py` removes folders with `ignore_errors`, and the fixture's Git object files are read-only. The live copy behaves the same. The folders are ignored by `.gitignore`; delete them by hand (clear the read-only flag first). Not fixed in the copy, because the copy must stay identical to the live script: to verify on the live side.
