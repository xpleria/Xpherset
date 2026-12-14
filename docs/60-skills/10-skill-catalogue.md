# Skill catalogue

classification: [ATTN-PUBLIC]

- **Scope:** Which skills ship, from which source, and what was left out?
- **Keywords:** skills, catalogue, shared library, merged, excluded, flagged
- **Status:** current
- **Updated:** 2026-12-14
- **Sources:** `tools/sync_skills.py` (`SKILLS`, `FLAGGED`), `tools/skill_patches/` (`EXCLUDE`); the merged shared skill library of 2026-12-14; the live default and profile skill folders for skills the library does not hold.

Last verified: re-sync after the library consolidation, Hermes v1.0.2, 2026-12-14.

## Shipped skills (32)

"Source" is where the shipped copy comes from: the shared skill library where it holds the skill, otherwise the live profile named (the profile is the only one that has it). File counts include `SKILL.md`, references, templates and scripts. The library is described in the [shared skill library](20-shared-skill-library.md) page.

| Skill | Category | Files | Source | Use |
| --- | --- | --- | --- | --- |
| `agent-crew` | autonomous-ai-agents | 4 | shared library | Coordinating an agent crew: delegate and verify. |
| `chief-of-staff-office` | productivity | 4 | chief-of-staff | Coordinating projects and shared resources. |
| `reading-sources-for-model-docs` | research | 1 | shared library | Sourcing documentation values: fetch, read, mark each. |
| `agent-docs-audit` | software-development | 3 | shared library | Auditing or surveying docs against the code. |
| `agent-docs-layout-convention` | software-development | 4 | shared library | Laying out or tidying the work-lifecycle and docs folders. |
| `agent-docs-owner-decisions` | software-development | 3 | shared library | Recording owner rulings and open items. |
| `agent-docs-progress-notes` | software-development | 5 | shared library | Documenting work in a project's work-lifecycle folder. |
| `agent-docs-review-rounds` | software-development | 3 | shared library | Taking a document through several review rounds. |
| `codebase-assessment` | software-development | 7 | shared library | Assessing a codebase or subsystem for defects and debt. |
| `derived-spec-documentation` | software-development | 5 | shared library | Authoring derived docs while preserving source authority. |
| `design-before-implementation` | software-development | 6 | shared library | Writing a design set before redesigning a system. |
| `design-decision-intake` | software-development | 3 | shared library | Turning owner design input into decisions. |
| `docs-hub-alignment-migration` | software-development | 1 | shared library | Aligning an existing repository's docs to the public hub. |
| `docs-new-project-bootstrap` | software-development | 2 | shared library | Initializing docs for a brand-new project. |
| `git-branches-and-prs` | software-development | 4 | shared library | Branching, checking merges to main, opening PRs. |
| `git-ci-verification` | software-development | 3 | shared library | Verifying CI after a push. |
| `git-push-and-verify` | software-development | 4 | shared library | Committing and pushing; reading back the remote ref. |
| `git-push-rejected-auth` | software-development | 3 | shared library | Recovering a rejected push or an auth/identity failure. |
| `forge-topic-landing-handoff` | software-development | 1 | shared library | Landing, tracking or handing off a forge topic. |
| `git-remote-setup-migration` | software-development | 1 | shared library | Joining a remote with commits, or moving hosts. |
| `implementation-progress-check` | software-development | 4 | shared library | Measuring how far along an in-flight feature is. |
| `orchestrated-handoff-completion` | software-development | 3 | shared library | Orchestrating project work through subagents. |
| `orchestrator-roadmap-planning` | software-development | 1 | shared library | Planning a multi-release roadmap. |
| `owner-idea-capture` | software-development | 2 | shared library | Capturing owner feature ideas into a grouped document. |
| `owner-led-prototype-phases` | software-development | 5 | shared library | Steering a prototype in scoped, owner-reviewed phases. |
| `plan-and-fix-verification` | software-development | 6 | shared library | Verifying a reported fix or phase against its plan. |
| `project-wide-rename` | software-development | 1 | shared library | Renaming an identifier across code, UI and docs. |
| `proven-techniques-first` | software-development | 2 | shared library | Surveying proven techniques before optimising. |
| `safe-code-revert` | software-development | 1 | shared library | Reverting code without losing uncommitted work. |
| `semver-release-prep` | software-development | 1 | senior-developer | Preparing a semver release branch; no tag, no push. |
| `spec-conformance-audit` | software-development | 6 | shared library | Measuring code or tests against a rules spec. |
| `technical-plan-review` | software-development | 6 | shared library | Reviewing plans and phase gates against authority. |

Every `SKILL.md` and Markdown file carries `classification: [ATTN-PUBLIC]` (added by the sync). Skill files do not carry the header block that documentation pages need.

## Not shipped

Two requested skills are left out:

- `legacy-app-documentation`: owner decision 2026-12-13: not shipped.
- `legacy-site-replacement`: it prescribes one site's data schema, admin panel, hosting and approval workflow.

Parts split off in the library consolidation of 2026-12-14 that do not ship:

- Technology- and project-specific parts (game engines, one engine's web export and tests, one .NET library's build and release): owner decision 2026-12-14, never shipped here.
- `crew-orchestrator`: its text is specific to this installation (message tooling, threads, schedules); the portable `agent-crew` text covers orchestration in general form.

Skills that refer to these names use plain text instead of links, or the pointer is removed.

## Files left out of shipped skills

| File | Reason |
| --- | --- |
| `agent-crew/references/subagent-routes.md` | One exact model-to-role assignment of the source account. |
| `orchestrator-roadmap-planning/references/game-projects.md` | Mechanics, approval rules and crew setup of private projects. |
| `orchestrated-handoff-completion/references/raster-to-svg-icon.md` | Geometry and asset pipeline of one emblem. |
| `orchestrated-handoff-completion/references/web-ui-redesign-implementation.md` | One UI redesign and its local test rig. |
| `agent-docs-progress-notes/references/ci4-staged-development.md` | One rewrite's legacy API, database, content model and deployment. |
| `forge-topic-landing-handoff/references/delegation-and-dirty-tree-lessons.md` | Mostly one private project's history and tooling restrictions; portable lessons are in the main skill. |
| `spec-conformance-audit/references/external-source-adapter-inventory.md` | Private migration details recur throughout. |
| `codebase-assessment/references/dotnet-async-migration-traps.md`, `dotnet-modernity-checklist.md` | Standalone .NET references; technology-specific (owner decision 2026-12-13). Inline .NET and Godot examples in the general skills stay. |
| `git-ci-verification/scripts/pipeline-status.sh` | Credential handling and success reporting need a redesign. |
| `agent-crew/references/pitfalls.md`, `implementer-working-rules.md` | Installation-specific; the portable `agent-crew` text covers the general rules. |
| `agent-crew/references/independent-drafts-and-send-types.md`, sections "Threads and projects" and "Crew messages" | Thread bindings, message-sender command line and hook paths of this installation. |
| `git-push-and-verify/references/commit-hygiene.md` | One project's commit protocol, deploy variables and owner rules. |
| `chief-of-staff-office/references/skill-library-maintenance.md` | Installation-specific: profile script paths, staging folders and helper scripts of this setup. |
| `owner-led-prototype-phases/references/scope-bound-remediation-and-closeout.md`, engine test-runner section | Standalone technology-specific block; the general remediation and closeout order ships. |
| `chief-of-staff-office/references/secrets-and-public-repos.md` | Installation-specific: profile script paths, crew bot placeholders, one repository's re-creation script and CI secret setup. Needs a rewrite as a generic procedure first. |
| `chief-of-staff-office/scripts/` (six helpers: `complexity.py`, `machine_procs.ps1`, `open_work.py`, `proc_owner.ps1`, `scan_projects.py`, `session_threads.py`) | Tied to one machine and one workspace layout. |

Where `SKILL.md` text pointed at an omitted file, the sync removes the pointer or replaces it with a statement that the helper or reference is not shipped. Read-pointers lose their `#heading` fragments, because public patches can change heading text.

## Library consolidation (2026-12-14)

The shared library split 15 oversize skills into 41, each with a `SKILL.md` of at most 400 lines and references for depth. The shipped set follows it: `agent-docs-progress-notes`, `codebase-assessment`, `git-push-and-verify` and `docs-hub-alignment-migration` keep their names and their main task, and their split-off general parts ship as the twelve new skills above. The public-safety patches were moved with the text they apply to. Lessons that the consolidation moved into a new file keep the same public handling as before.

`forge-topic-landing-handoff` and `owner-led-prototype-phases` were added on 2026-12-14 by owner decision; `docs-hub-alignment-migration` and `orchestrated-handoff-completion` now point to them.

Keeping the copy current: the shipped set is re-synced in the monthly skill clean-up. The Chief of Staff keeps a log of crew-infrastructure changes; each month its open lines are carried into this repository, and the Chief of Staff audits the result.

## Merged library: what the sync changes

The merged library keeps every lesson of the live copies, so a shipped skill can be longer than the earlier one. The sync still passes each file through the public-safety patches in `tools/skill_patches/`. Where a patch replaces a whole section with a portable restatement (`agent-crew`, `git-push-and-verify`), new text inside that section is not copied; the new lessons that are portable are added to the restatement. Merge notes are never shipped.

| Skill | Handling of the 2026-12-14 merged text |
| --- | --- |
| `agent-crew` | The portable rewrite stays. Added: exit status before a pipe, no redirected reads when logs are forbidden, no reply to a notice for an already-delivered report, checking behaviour after a routing change, files refused by a tree gate go to the tree owner. Left out: a message sender's command line and address keys, and the name of a gateway plugin file (installation-specific). |
| `owner-idea-capture` | The base wording kept in the merge for source accounting is not shipped. |
| `git-push-and-verify` | New lessons ship as written (generated artifacts, per-branch ignore rules, push read-back, LFS, side-branch snapshot, sparse docs worktree). The published-history rewrite paragraph stays the portable form. The second, duplicate rebase recipe in `references/author-identity-rewrite.md` (now in `git-push-rejected-auth`) is not shipped, in line with the earlier decision to ship only the history-aware recipe. |
| `proven-techniques-first` | Role and tier names are generalised as before; the new benchmarking and profiling lessons ship. |
| `reading-sources-for-model-docs` | New fetch fallbacks ship; the list of named host sites is replaced by a generic statement. |
| `derived-spec-documentation` | Two references (`executable-doc-audits.md`, `asset-catalogues.md`) ship as written. |
| `design-decision-intake` | One label in `references/closeout.md` is lower-cased so no merge marker text appears in shipped files. |

Skills not in the library (`chief-of-staff-office`, `semver-release-prep`) come from the live profile folders as before.
