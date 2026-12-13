# Skills index

classification: [ATTN-PUBLIC]

- **Scope:** Where are the shipped skills documented?
- **Keywords:** skills, catalogue, installing, sync
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `skills/`, `tools/sync_skills.py`, `tools/skill_patches/`.

Last verified on Hermes v1.0.2 (2026-12-13).

`skills/` ships sanitised copies of 18 skills. They are generated from a live Hermes setup and never edited by hand.

| Page | Content |
| --- | --- |
| [10-skill-catalogue.md](10-skill-catalogue.md) | Every shipped skill, the files left out, skills not shipped, and where other live copies differ. |
| [Syncing skills](../70-scripts/90-syncing.md#skills-sync_skillspy) | How `skills/` is refreshed and checked. |
| [Memory, skills and SOUL](../20-profiles-and-config/60-memory-skills-soul.md) | How profiles hold skills. |

## Installing

A skill is a folder. Copy it into `<HERMES_HOME>/skills/<category>/<name>/` for the default profile, or into the same path under `<HERMES_HOME>/profiles/<PROFILE>/skills/` for one profile, then start a new session so it is listed. Skills that mention `crew_send.py` or an address book need the [crew scripts](../70-scripts/00-scripts-index.md) and a [multi-profile setup](../10-setup/40-multi-profile-crew.md); without them follow the skill's plain-text procedure.

## Keeping profile copies in sync

Hermes does not synchronise skills between profiles (to verify against the Hermes documentation). A skill copied into several profiles diverges as each copy is edited, and the live setup this repository was generated from has such divergence (see the catalogue). Pick one canonical copy per skill, edit only that, and copy it out; the sync described in [syncing](../70-scripts/90-syncing.md#skills-sync_skillspy) does the same for this repository.
