# crew_stalled.py

classification: [ATTN-PUBLIC]

- **Scope:** What is `crew/crew_stalled.py` for, how is it called and configured?
- **Keywords:** crew_stalled, stalled, open task, check-minutes
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/crew_stalled.py`; tests `test_stalled.py`, `test_turn_format.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

Lists tasks the Orchestrator sent that have no closing message while the agent's latest turn has ended. Rules (working, STALLED, waiting): [status, presence, stalled](../30-crew-communication/40-status-presence-stalled.md).

## Usage

```text
python3 crew/crew_stalled.py [--check-minutes 60] [--project <PROJECT>] [--all] [--json]
```

## Configuration

Reads `logs/sends.jsonl` and `logs/turn-end.log` under `crew/` of the script's own directory, or of `$CREW_HOME/crew/`. Also provides `find_open` and `turns`, used by `crew_send.py` and `crew_status.py`.

## Differs from the live copy

Nothing: a plain sanitised copy. `tests/test_stalled.py` and `test_turn_format.py` change only names, taken from the local map's `[names]` table ([syncing](90-syncing.md)): bot display names and a reviewer name in a docstring become neutral.
