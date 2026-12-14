# Skills

classification: [ATTN-PUBLIC]

- **Scope:** Which skills ship in `skills/`, and how are they kept in sync with the live copies?
- **Keywords:** skills, sanitised copy, sync_skills, catalogue
- **Status:** current
- **Updated:** 2026-12-14
- **Sources:** `tools/sync_skills.py`, `tools/skill_patches/`; [skills docs](../docs/60-skills/00-skills-index.md).

Last verified: Hermes v1.0.2, re-sync from the merged shared library, 2026-12-14.

This folder holds **sanitised copies** of 18 skills from a live Hermes setup, grouped by category (`autonomous-ai-agents/`, `productivity/`, `research/`, `software-development/`). The live skills stay canonical. Nothing here is edited by hand: `tools/sync_skills.py` regenerates every file, so a manual edit is overwritten on the next sync.

Each skill is a folder with a `SKILL.md` and optional `references/`, `templates/` and `scripts/`. Copy a folder into `<HERMES_HOME>/skills/<category>/` (or a profile's `skills/` folder) to use it.

The skills were written for one owner's projects and then generalised by a sanitiser and declared patches. They keep that owner's working conventions (for example the `docs/` and `agent-docs/` split) and refer to optional local helpers such as `crew_send.py`. Read a skill before relying on it. Which skills ship, which were left out and why, and where other live copies differ: [catalogue](../docs/60-skills/10-skill-catalogue.md). Running the sync: [syncing](../docs/70-scripts/90-syncing.md#skills-sync_skillspy).
