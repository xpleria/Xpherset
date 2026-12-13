# Syncing the copies (sync_crew.py)

classification: [ATTN-PUBLIC]

- **Scope:** How is `crew/` refreshed from the live crew directory?
- **Keywords:** sync_crew, sanitise, include list, patches, gate
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `tools/sync_crew.py`, `tools/sync_crew_patches.py`; [sanitise and gate](../90-development/20-sanitise-and-gate.md).

Last verified on Hermes v1.0.2 (2026-12-13).

## Usage

```text
python tools/sync_crew.py [--hermes-home <DIR>] [--map <FILE>] [--dry-run]
```

- `--hermes-home`: else `$HERMES_HOME`, else the per-OS location. The script reads `<HOME>/crew`.
- `--dry-run`: stages and compares, prints `new`, `changed` or `same` per file, writes nothing into `crew/`, runs no gate.
- Without it: writes the changed files into `crew/`, then runs the public gate on every synced path and returns its exit status.

## How it works

1. A fixed include list (`INCLUDE` in the script): five scripts, `hook/HOOK.yaml`, `hook/handler.py`, and the test files with `run_all.py`. Nothing else is read: no address book, logs, state, presence, backups or the live merge report.
2. Each file goes through `tools/sanitize/sanitize.py` into `.local/sync-stage/`, so the local map (`.local/sanitize-map.toml`) and the built-in rules apply.
3. The edits in `tools/sync_crew_patches.py` are applied. Each is an anchor in the sanitised text and its replacement, and each anchor must match exactly once, so a live change that moves an anchor stops the sync instead of passing unnoticed. Bot and reviewer names in two test files are replaced from the map's `[names]` table, not from the source. These edits are the only intended differences from the live scripts and are listed on the script pages.
4. Staged text is compared with `crew/`, changed files are copied, the stage is removed.

`crew/addresses.example.json` and `crew/README.md` exist only in the repository and are never overwritten.

## Requirements and limits

- The local sanitise map must have a `[names]` table: each key is a real bot or reviewer name (or a short phrase containing one) as it appears in `tests/test_stalled.py` and `tests/test_turn_format.py`, each value its neutral replacement (`OrchestratorBot`, `ResearcherBot`, ... for bot names; a key may be a whole phrase when the neutral text is not a plain substitution). Entries are literal text replacements applied to those two files after sanitising. `tools/sanitize/sanitize-map.example.toml` shows the format with placeholders only. Without a usable `[names]` table the sync stops with a message, as it does for an unmatched patch anchor. The real names live only in the local map (and its `[deny]` list, which makes the gate fail if one reaches the repository).
- The local sanitise map must map the live home to `<HERMES_HOME>` and the project-map folder to `<WORKSPACE>`; without it the patch anchors do not match and the sync stops with a message. Keep the map current when the live paths change.
- A new live file is not copied until it is added to `INCLUDE`; a removed live file stops the sync ("missing in live copy").
- The sync does not run the crew tests; run `python crew/tests/run_all.py` after it.
