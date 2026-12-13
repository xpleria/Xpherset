# crew_presence.py

classification: [ATTN-PUBLIC]

- **Scope:** What is `crew/crew_presence.py` for and how is it used?
- **Keywords:** crew_presence, background_jobs, process, delegation, wake
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/crew_presence.py`; tests `test_status.py`, `test_send_d.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

A library with no command line. `background_jobs(home, profile, thread, alive=pid_alive)` returns the background work that would wake an agent in a thread later (live processes with completion notification, and Hermes delegations still running or awaiting delivery). `crew_send.py` (`--if-active`) and `crew_status.py` import it. Evidence and semantics: [status, presence, stalled](../30-crew-communication/40-status-presence-stalled.md).

## Usage

```python
import crew_presence
crew_presence.background_jobs(hermes_home, "<PROFILE>", "<THREAD_ID>")
```

Scripts importing it must sit in the same directory (or `PYTHONPATH` must include `crew/`; `tests/run_all.py` sets it).

## Configuration

None. It reads `<home>/profiles/<profile>/processes.json` and the profile's `state.db` (read-only, delegation metadata only) under the home it is given.

## Differs from the live copy

Nothing: a plain sanitised copy.
