# Crew scripts

classification: [ATTN-PUBLIC]

- **Scope:** Which scripts ship in `crew/`, how do they relate to the live copy, and where is each documented?
- **Keywords:** crew scripts, sync, sanitised copy, crew_send, hook, tests
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/` and `tools/sync_crew.py` in this repository.

Last verified on Hermes v1.0.2 (2026-12-13).

The scripts in `crew/` are **synced, sanitised copies** of the scripts that run the live crew. The live `<HERMES_HOME>/crew/` directory stays canonical; `tools/sync_crew.py` copies an explicit file list through the sanitiser, applies a short list of declared edits, and runs the public gate ([syncing](90-syncing.md)). Nothing in `crew/` is edited by hand. Where a copy differs from the live script, the script's page says so.

What the scripts do, for a reader who wants behaviour rather than code, is in [crew communication](../30-crew-communication/00-crew-communication-index.md). These pages cover purpose, usage, configuration and differences from the live copy; they do not repeat that behaviour.

| Page | Script | Role |
| --- | --- | --- |
| [10-crew-send.md](10-crew-send.md) | `crew/crew_send.py` | Sends a crew message to a role's thread. |
| [20-crew-status.md](20-crew-status.md) | `crew/crew_status.py` | Reports per-thread state; the pre-restart check. |
| [30-crew-presence.md](30-crew-presence.md) | `crew/crew_presence.py` | Library: background work that would wake an agent. |
| [40-crew-stalled.md](40-crew-stalled.md) | `crew/crew_stalled.py` | Finds tasks open past a threshold with an idle agent. |
| [50-hook-handler.md](50-hook-handler.md) | `crew/hook/handler.py`, `HOOK.yaml` | The turn-end hook. |
| [60-install-crew-rules.md](60-install-crew-rules.md) | `crew/install_crew_rules.py` | Installs rules and hook into profiles. |
| [80-tests.md](80-tests.md) | `crew/tests/run_all.py` | Runs the crew tests. |
| [90-syncing.md](90-syncing.md) | `tools/sync_crew.py`, `tools/sync_skills.py` | Refreshes `crew/` and `skills/` from the live copy. |

Setup of the profiles and bots the scripts rely on: [multi-profile crew](../10-setup/40-multi-profile-crew.md). Without Discord none of the scripts work: [Hermes only](../10-setup/20-hermes-only.md).

## Environment variables

| Variable | Read by | Meaning |
| --- | --- | --- |
| `CREW_HOME` | `crew_send`, `crew_stalled`, `crew_status` | Hermes home containing `crew/`; overrides the script's own location. |
| `HERMES_HOME` | `crew_status`, `install_crew_rules` (copy only) | Hermes home when `CREW_HOME` is unset. |
| `CREW_PROJECT_MAP` | `crew_status` | Project map file (channel to folders). |
| `CREW_HOOK_HOME`, `CREW_HOOK_PROFILE`, `CREW_HOOK_DRYRUN` | hook handler | Hook overrides, mainly for tests. |
| `CREW_ADDRESSES` | `tests/test_handler.py` (copy only) | Address book used by the handler test. |
