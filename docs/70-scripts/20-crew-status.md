# crew_status.py

classification: [ATTN-PUBLIC]

- **Scope:** What is `crew/crew_status.py` for, how is it called and configured, and how does the copy differ from the live script?
- **Keywords:** crew_status, safe, busy, job, unsaved, restart check, snapshot
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/crew_status.py`; test `crew/tests/test_status.py`; `tools/sync_crew_patches.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

Read-only report of what each agent thread is doing, so a gateway restart loses no work. States, evidence and the restart procedure: [status, presence, stalled](../30-crew-communication/40-status-presence-stalled.md).

## Usage

```text
python3 crew/crew_status.py [--project <PROJECT>] [--profile <PROFILE>] [--not-safe] [--json] [--save <FILE>] [--diff-from <FILE>]
```

`--diff-from` exits 1 when a thread went from `safe` to another state.

## Configuration

- Hermes home: `CREW_HOME`, else `HERMES_HOME`, else the per-OS default (`%LOCALAPPDATA%/hermes` on Windows, `~/.hermes` elsewhere).
- Project map: `CREW_PROJECT_MAP`, else `discord-projects.yaml` inside the Hermes home. The file is optional: when it is absent or has no `channels:` block, no worktrees are listed from it. Its expected shape is read by `project_roots` (a `channels:` block with a numeric channel key and `path:` lines).
- Optional `worktrees` object in the address book maps roles to worktree paths.

## Differs from the live copy

Two lines, applied by `tools/sync_crew_patches.py`: the live script defaults to a fixed Hermes home and a fixed project-map file on the maintainer's machine. The copy takes both from the environment as above, with the per-OS default. Behaviour is otherwise identical. When the live default changes, the sync fails on an unmatched anchor instead of copying silently.

To verify: the process listing is Windows-specific in the live code; behaviour on Linux and macOS is not confirmed (the tests stub it).
