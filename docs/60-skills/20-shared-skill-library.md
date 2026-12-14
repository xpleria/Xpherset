# Shared skill library

classification: [ATTN-PUBLIC]

- **Scope:** How can several Hermes profiles use one folder of skills, what does Hermes guarantee about it, and which guardrails does this setup add?
- **Keywords:** skills, external_dirs, shared library, precedence, curator, skills_sync, drift
- **Status:** current
- **Updated:** 2026-12-14
- **Sources:** a pilot of two profiles on one shared folder (tested in this setup, Hermes v1.0.2, 2026-12-14); Hermes v1.0.2 source: `agent/skill_utils.py` (`get_external_skills_dirs`, `get_skill_search_roots`, `resolve_skill_catalog`, `is_external_skill_path`), `hermes_cli/config_defaults.py` (`skills`, `curator`), `tools/skills_sync.py` (`_defer_to_external`), `tools/skill_usage.py`, `tools/skill_manager_guards.py` (`_background_review_delete_guard`), `tools/skill_manager_tool.py`, `tools/skill_ledger.py`, `agent/curator.py`; fact-checked against that source by the Researcher and the Orchestrator.

Last verified: Hermes v1.0.2 source and pilot test, 2026-12-14.

Profiles each have their own skills folder, so copies of one skill drift apart as each profile edits its own (see the [catalogue](10-skill-catalogue.md)). A shared library avoids that: one folder, read by every profile, edited in one place.

## How Hermes supports it

- **Setting:** `skills.external_dirs` is a list of folders. Each entry is expanded (`~`, `${VAR}`), resolved relative to the Hermes home when not absolute, de-duplicated and used only if the folder exists; the profile's own skills folder is skipped if listed (`get_external_skills_dirs`). The default is an empty list (`hermes_cli/config_defaults.py`, `skills.external_dirs`).
- **Precedence:** when the same skill name appears in more than one place, the first of these wins: trusted project folders, the profile's local skills, `skills.create_dir`, then the external folders (`TIER_PROJECT`, `TIER_LOCAL`, `TIER_CREATE_DIR`, `TIER_EXTERNAL` in `agent/skill_utils.py`). A local copy therefore shadows the shared one. The shadowed copy is hidden and a warning is logged once unless it is byte-identical or the same file (`resolve_skill_catalog`, `provably_same_skill`). Two different skills with one name inside the same tier are refused as ambiguous, not guessed (`pick_skill_candidate`).
- **New skills:** `skill_manage create` writes to the profile's local folder unless `skills.create_dir` redirects it (`get_skill_create_dir`); `external_dirs` alone never receives new skills. It is not a file-system permission: `create_dir` may point at the shared folder itself.
- **Curator and review:** the curator treats skills under external folders as externally owned. Archiving refuses them (`tools/skill_usage.py`, message "external skills are read-only to the curator"), the curator prompt says not to touch them (`agent/curator.py`), and the review fork's delete guard refuses to delete them (`_background_review_delete_guard`). That guard covers deletes only: content writes are not gated by ownership, so the post-turn learning review can patch a shared skill (subject to lock, read-before-write and scan). The shared folder is not a write boundary. Foreground edits are not blocked either: a `skill_manage` patch made from a second profile landed in the shared folder's copy, and a ledger entry was written to that profile's `.curator_ledger.jsonl` (tested in this setup, Hermes v1.0.2, 2026-12-14).
- **Bundled skills:** Hermes ships bundled skills and syncs them into the profile on update. When an external folder already provides a skill of the same name, `skills_sync` defers: it does not write the bundled copy. It removes the profile's local copy of that bundled skill only if its folder hash equals the hash of the current bundled version (runtime caches excluded), so a locally changed copy is never deleted (`tools/skills_sync.py` `_defer_to_external`).

## The trade-off

A shared copy does not receive upstream improvements to a bundled skill, because the sync defers to it. Hermes records only one hash per synced bundled skill (the origin hash in `.bundled_manifest`, `tools/skills_sync.py` module docstring), not its text, so it cannot show what changed. This setup therefore keeps its own check: after each Hermes update, compare every new bundled version with the base recorded when the shared copy was taken from the bundled one, and merge the difference by hand. This check is the setup's own practice, not a Hermes feature (to verify when the first update runs against the shared folder).

## Guardrails in this setup

- **Size budget:** a `SKILL.md` stays at about 400 lines; detail goes into `references/`. Hermes's `skill_manage` only limits a `SKILL.md` to 100,000 characters (characters, not lines) (see [how Hermes learns](30-how-hermes-learns.md)), so the budget is a house rule.
- **Monthly consolidation:** once a month a person reviews the library for overlap and drift and merges it. The curator's own LLM consolidation, `curator.consolidate`, stays off (its default in v1.0.2 is `False`).
- **Verification lines:** a skill that depends on a tool carries a line such as "last verified: `<tool>` `<version>` `<date>`", so a reader can judge its age. Hermes does not check skill content against reality.
- **Drift and growth report:** a nightly scheduled script (no LLM) lists shared skills over the size budget, skills that grew, new skills and profile-local copies that shadow a shared one, and commits any uncommitted edits in the shared folder as a nightly snapshot. It is this setup's own job, not part of Hermes (tested in this setup, first run 2026-12-14).
- **Reversibility:** the shared folder is a local git repository, so any committed state can be restored. The Hermes ledger records successful `skill_manage` changes, including those to shared skills, on a best-effort basis, and not direct file edits; git covers both once the changes are committed.

## Setting it up

1. Create a shared folder under the Hermes home, for example `<HERMES_HOME>/shared-skills/`. Hermes does not need git; this setup runs `git init` in it for reversibility.
2. Put the merged skills there, one folder per skill, with a `SKILL.md` each.
3. In each profile's `config.yaml`:

```yaml
skills:
  external_dirs:
    - <HERMES_HOME>/shared-skills
```

`<HERMES_HOME>` is a placeholder for the real absolute path, not a variable. A relative entry would resolve against each profile's own home, so use the absolute path.

4. Remove the profile-local copy of every skill that now lives in the shared folder; a leftover local copy shadows it.
5. Start a new session in each profile and check that the skill is listed once. A trusted project copy or a same-tier duplicate can still change which copy loads.
