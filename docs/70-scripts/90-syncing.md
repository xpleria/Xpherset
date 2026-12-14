# Syncing the copies (sync_crew.py, sync_skills.py)

classification: [ATTN-PUBLIC]

- **Scope:** How are `crew/` and `skills/` refreshed from the live setup?
- **Keywords:** sync_crew, sync_skills, sanitise, include list, patches, gate
- **Status:** current
- **Updated:** 2026-12-14
- **Sources:** `tools/sync_crew.py`, `tools/sync_crew_patches.py`, `tools/sync_skills.py`, `tools/skill_patches/`; [sanitise and gate](../90-development/20-sanitise-and-gate.md).

Last verified: Hermes v1.0.2 source and a sync run, 2026-12-14.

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

## Skills (sync_skills.py)

`tools/sync_skills.py` refreshes `skills/` from the merged shared skill library, and from the live skill folders for a skill the library does not hold, the way `sync_crew.py` refreshes `crew/`. The library and the live skills stay canonical; nothing in `skills/` is edited by hand.

```text
python tools/sync_skills.py [--hermes-home <DIR>] [--library <DIR> | --no-library] [--map <FILE>] [--only <skill>] [--dry-run] [--stage-only]
```

- `--dry-run`: stages and compares, prints `new`, `changed`, `same` or `stale` per file, writes nothing, runs no gate. When the live skills have not changed since the last sync, every line is `same`.
- `--only <skill>` (repeatable): handles the named skill only; `--stage-only` leaves the result in `.local/skills-stage[-<skill>]` for reading.
- Without flags: writes changed files into `skills/`, removes stale ones, then runs the public gate on every synced path and returns its exit status.

How it works:

1. `SKILLS` in the script is an explicit list of (name, source profile, live category, shipped category). When the library (`--library`, default `LIBRARY_DEFAULT`, relative to the Hermes home) holds `<category>/<skill>/`, the skill is taken from there; otherwise from the source profile, the most recently modified live copy. Each run prints the source it used per skill. `MERGE-NOTES.md` is never copied. `LIBRARY_DEFAULT` is the shared library folder, `<hermes-home>/crew-skills`. Skills not on the list are never read.
2. Every file of a listed skill is copied except `__pycache__`, logs, state, hidden files, credential files and the files named in `EXCLUDED_FILES` or a patch module's `EXCLUDE`.
3. Each file passes through `tools/sanitize/sanitize.py` (local map and built-in rules), then the local map's `[skill_names]` and `[names]` tables replace project, person and account names with neutral text.
4. The named patches in `tools/skill_patches/<skill>.py` are applied: literal anchors, `SPAN` (drop or replace a passage between two anchors) and `RE` entries. Each declares how often it must match; a live change that moves an anchor stops the sync instead of passing unnoticed. These patches are the only intended differences from the live text. They were written after a human read of every file; a new or changed live skill needs the same read.
5. The classification line is added: after the opening front-matter line in `SKILL.md`, after the first heading in other Markdown.

Requirements: the local map needs `[names]` or `[skill_names]` entries for the real names that occur in the skills (the example map shows the format with placeholders only). The map's `[deny]` list makes the gate fail if one of them reaches the repository. A skill with a new live name or path needs a new patch before the gate passes. Tests: `tools/sanitize/tests/test_sync_skills.py` (patch forms, classification, file skipping, list consistency) runs with the sanitiser tests. Catalogue: [skills](../60-skills/00-skills-index.md).
