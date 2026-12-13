# Skill catalogue

classification: [ATTN-PUBLIC]

- **Scope:** Which skills ship, what was left out, and where do other live copies differ?
- **Keywords:** skills, catalogue, divergence, excluded, flagged
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `tools/sync_skills.py` (`SKILLS`, `FLAGGED`), `tools/skill_patches/` (`EXCLUDE`); comparison of the live default and profile skill folders on 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

## Shipped skills (18)

"Source" is the live profile whose copy was shipped: the most recently modified copy, except `agent-crew`, whose canonical copy is the default profile's. Files counts include `SKILL.md`, references, templates and scripts.

| Skill | Category | Files | Source | Use |
| --- | --- | --- | --- | --- |
| `agent-crew` | autonomous-ai-agents | 4 | default | Coordinating an agent crew: delegate and verify. |
| `chief-of-staff-office` | productivity | 4 | chief-of-staff | Coordinating projects and shared resources. |
| `reading-sources-for-model-docs` | research | 1 | researcher | Sourcing documentation values: fetch, read, mark each. |
| `agent-docs-progress-notes` | software-development | 9 | default | Documenting work in a project's work-lifecycle folder. |
| `codebase-assessment` | software-development | 13 | default | Auditing a codebase or migration diff for defects and debt. |
| `derived-spec-documentation` | software-development | 3 | senior-developer | Authoring derived docs while preserving source authority. |
| `design-before-implementation` | software-development | 6 | default | Writing a design set before redesigning a system. |
| `design-decision-intake` | software-development | 3 | default | Turning owner design input into decisions. |
| `git-push-and-verify` | software-development | 5 | default | Committing, pushing and recovering a rejected push. |
| `docs-hub-alignment-migration` | software-development | 3 | default | Bootstrapping or aligning documentation to the public hub. |
| `orchestrated-handoff-completion` | software-development | 3 | default | Orchestrating project work through subagents. |
| `orchestrator-roadmap-planning` | software-development | 1 | default | Planning a multi-release roadmap. |
| `owner-idea-capture` | software-development | 2 | default | Capturing owner feature ideas into a grouped document. |
| `project-wide-rename` | software-development | 1 | default | Renaming an identifier across code, UI and docs. |
| `proven-techniques-first` | software-development | 2 | researcher | Surveying proven techniques before optimising. |
| `safe-code-revert` | software-development | 1 | default | Reverting code without losing uncommitted work. |
| `semver-release-prep` | software-development | 1 | senior-developer | Preparing a semver release branch; no tag, no push. |
| `technical-plan-review` | software-development | 4 | default | Reviewing plans and phase gates against authority. |

Every `SKILL.md` and Markdown file carries `classification: [ATTN-PUBLIC]` (added by the sync). Skill files do not carry the header block that documentation pages need.

## Not shipped

Two requested skills are left out:

- `legacy-app-documentation`: owner decision 2026-12-13: not shipped.
- `legacy-site-replacement`: it prescribes one site's data schema, admin panel, hosting and approval workflow.

Skills that refer to these names use plain text instead of links.

## Files left out of shipped skills

| File | Reason |
| --- | --- |
| `agent-crew/references/subagent-routes.md` | One exact model-to-role assignment of the source account. |
| `orchestrator-roadmap-planning/references/game-projects.md` | Mechanics, approval rules and crew setup of private projects. |
| `orchestrated-handoff-completion/references/raster-to-svg-icon.md` | Geometry and asset pipeline of one emblem. |
| `orchestrated-handoff-completion/references/web-ui-redesign-implementation.md` | One UI redesign and its local test rig. |
| `agent-docs-progress-notes/references/ci4-staged-development.md` | One rewrite's legacy API, database, content model and deployment. |
| `docs-hub-alignment-migration/references/delegation-and-dirty-tree-lessons.md` | Mostly one private project's history and tooling restrictions; portable lessons are in the main skill. |
| `codebase-assessment/references/external-source-adapter-inventory.md` | Private migration details recur throughout. |
| `codebase-assessment/references/dotnet-async-migration-traps.md`, `dotnet-modernity-checklist.md` | Standalone .NET references; technology-specific (owner decision 2026-12-13). Inline .NET and Godot examples in the general skills stay. |
| `git-push-and-verify/scripts/pipeline-status.sh` | Credential handling and success reporting need a redesign. |
| `chief-of-staff-office/scripts/` (six helpers: `complexity.py`, `machine_procs.ps1`, `open_work.py`, `proc_owner.ps1`, `scan_projects.py`, `session_threads.py`) | Tied to one machine and one workspace layout. |

Where `SKILL.md` text pointed at an omitted file, the sync replaces it with a statement that the helper or reference is not shipped.

## Where other live copies differ

The live setup keeps copies of most skills in the default profile and in role profiles. The table records the comparison made on 2026-12-13 for the skills listed; the shipped copy is not merged with the others. Counts are distinct file sets with line endings ignored. The newly shipped `docs-hub-alignment-migration` uses the default copy; other copies have not been compared for this update.

| Skill | Versions | Other copies |
| --- | --- | --- |
| `agent-crew` | 5 | Older versions elsewhere. The senior-developer copy adds project-key selection and dry-run guidance for crew messages. The junior-developer copy adds rules on gate blockers outside the work tree, keeping command exit status, and not reading redirected output when logs are forbidden; its gate instruction conflicts with the shipped one. The chief-of-staff copy names a live-reload adapter and behavioural check. Restart guidance differs in the lead-engineer, researcher and senior-expert copies. |
| `orchestrated-handoff-completion` | 4 | Older copies; the junior-developer, lead-engineer, researcher and senior-developer copies carry a longer warning to check an alleged defect against the real source when a stand-in reproduces assumptions. |
| `orchestrator-roadmap-planning` | 3 | Older copies with superseded model-switch and direct-push instructions; nothing missing. |
| `owner-idea-capture` | 2 | Older copies use a shorter capture format; nothing missing. |
| `derived-spec-documentation` | 4 | The default and chief-of-staff copies add `references/executable-doc-audits.md` (replaying CLI and template examples against production source). The researcher copy adds `references/asset-catalogues.md` and rules for keeping a fixed data contract in research handoffs. |
| `agent-docs-progress-notes` | 2 | Older; nothing missing. |
| `reading-sources-for-model-docs` | 2 | Older; adds examples of alternative institutional PDF sources. |
| `git-push-and-verify` | 7 | The lead-engineer copy adds `references/snapshot-uncommitted-to-side-branch.md`, a snapshot procedure, and guidance on branch-specific ignores, pre-push review, LFS retention and lightweight docs branches. The junior-developer copy adds a warning to leave superseded generated artifacts out of staging. Other copies have an older author-rewrite recipe; nothing else missing. |
| `proven-techniques-first` | 5 | The default and chief-of-staff copies add benchmarking an unproven idea against alternatives with matched frames and metrics (this can conflict with the shipped research-only scope). The lead-engineer copy adds measuring engine overhead during sliced work and considering merged representations. The senior-developer copy adds profiling stages before choosing experiments, keeping rejected slow variants, escalating a measured performance floor and judging whole-cycle medians. |
| `codebase-assessment` | 2 | Older; lacks two asynchronous ordering and concurrency traps; nothing missing. |

Identical or single copies among the previously compared shipped skills: `chief-of-staff-office` (one copy), `semver-release-prep` (one copy), `design-decision-intake`, `technical-plan-review`, `design-before-implementation`, `safe-code-revert`, `project-wide-rename`.

Roles above are the live profile names. An older copy is not automatically wrong; some carry newer-looking rules that were later dropped on purpose (to verify with the owner).
