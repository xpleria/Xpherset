# hook/handler.py

classification: [ATTN-PUBLIC]

- **Scope:** What are `crew/hook/handler.py` and `HOOK.yaml`, how are they installed and configured?
- **Keywords:** hook, handler, HOOK.yaml, crew-turn-end, agent:start, agent:end
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/hook/handler.py`, `crew/hook/HOOK.yaml`; test `crew/tests/test_handler.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

The `crew-turn-end` hook: records presence and, when an implementer's turn ends without a closing crew message, notifies the Orchestrator. Behaviour is in [turn-end hook](../30-crew-communication/30-turn-end-hook.md).

## Usage

Not run by hand. The Hermes gateway loads it from `<HERMES_HOME>/profiles/<PROFILE>/hooks/crew-turn-end/` (the default profile: `<HERMES_HOME>/hooks/crew-turn-end/`) at start, so a restart is needed after installing it. [install_crew_rules](60-install-crew-rules.md) copies the two files into place.

## Configuration

- Profile and home come from the install path. `CREW_HOOK_PROFILE` and `CREW_HOOK_HOME` override them; `CREW_HOOK_DRYRUN=1` writes notices to `logs/turn-end-notices.txt` instead of sending.
- Reads `crew/addresses.json` and `crew/state/<profile>.json`; writes `crew/logs/turn-end.log` and `crew/presence/`.

## Differs from the live copy

Nothing: a plain sanitised copy. The test `test_handler.py` differs: the live test reads the live address book, the copy reads `CREW_ADDRESSES` or `crew/addresses.example.json`, so it runs on a clean checkout. The example has to keep the shape the test needs (a non-default role with a thread next to an Orchestrator thread, and a role sharing one thread across two projects); thread values must match `[A-Za-z0-9_-]+`, a rule of the handler's presence code.
