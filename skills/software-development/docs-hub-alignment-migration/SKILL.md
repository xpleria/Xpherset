---
classification: [ATTN-PUBLIC]
name: docs-hub-alignment-migration
description: "Use when aligning an existing repo's docs to the hub."
version: 1.1.1
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, migration, orchestration, agent-docs, hub]
    related_skills: [agent-docs-progress-notes, derived-spec-documentation, git-push-and-verify, forge-topic-landing-handoff, docs-new-project-bootstrap]
---

# Docs hub-alignment migration (orchestrated)

Use the public [agent knowledge hub](https://github.com/xpleria/agent-knowledge-hub)
as the standard, or use a local clone of the hub. Read its `project-setup/` pages
10, 20, 30 and 40, including `40-bootstrap-checklist.md`, relevant `project-setup/templates/`,
and `practices/`, including `practices/owner-words-in-docs.md`.

## Procedure

1. **Scope first, no writes.** Read the relevant hub pages and sample the project:
   tracked file counts, branch, status, documentation and inbound references. Report
   scope, effort, risks and every difference between the project and hub as a numbered
   owner decision with context, options and a recommendation. Stop for approval;
   never silently settle a difference or infer sign-off.
2. **Branch safely.** Fetch the code host's default branch and confirm ancestry before
   creating a migration branch without tracking. Use an existing branch if directed.
3. **Inventory read-only in parallel.** Map each docs file to a proposed hub path;
   classify facts, statuses, proposals and pending work. Inventory the work-lifecycle
   tree, evidence, owner quotations, inbound citations, root files and CI dependencies.
   Store reports in a gitignored working area with its purpose and deletion condition.
4. **Record settled decisions.** Write a shared decisions file covering each owner
   answer, naming, headers, links, owner quotations, moves, preservation, authorization
   and verification. Point every delegate brief to it; keep unapproved proposals distinct.
5. **Delegate single-writer moves.** Assign one writer per tree at a time; parallelize
   independent repositories only. Create lifecycle destinations first, then move docs,
   fix references and finally update code comments and root files. Keep rename maps,
   preserve content and fix broken links in the same change. Commit only if authorized.
6. **Orchestrator handles protected files.** Delegates list exact proposed changes and
   locations; the orchestrator requests required approval and applies them. A denial or
   timeout is not consent: stop, report and do not route around the protection. Preserve
   project-specific rules and apply templates to actual project conditions.
7. **Cross-repository citations last.** Use completed rename maps and verify references
   in each affected repository. Verify links, status, old names, one-way link rules and
   any affected tests. Review each delegate's evidence rather than accepting a report
   as proof. Push or merge only when authorized.

## Re-aligning an already-migrated repo

Recheck previous findings against the current hub, then prepare a read-only proposal
with the target tree, mappings, transitions needing sign-off, reference counts, protected
file changes, commit plan and verification. Present all open decisions as context,
options and recommendation; execute only after owner answers. Verify quotations and
sign-off references from their sources and never invent dates or acceptance. Report hub
inconsistencies for an owner decision rather than silently working around them.

## Bootstrapping a new project

Follow `project-setup/40-bootstrap-checklist.md` and the hub templates; use an existing
hub-aligned repo as an example where helpful. Record verified facts only, mark planned
areas as planned and do not invent work or empty tiers. Read `references/new-project-bootstrap.md` in skill
`docs-new-project-bootstrap` before you start.

## Defining features before implementation

Apply the same read-only analysis, owner-decision gate, settled-decisions file and
single-writer sequence. Keep proposals separate from accepted facts and verify source
traceability. Read `references/feature-definition-orchestration.md` in skill
`design-before-implementation` before you start.

## Aligning a project with uncommitted work

If applicable, register it in the workspace's project registry. Protect the owner's dirty
working tree: inspect and record its full status and diffs, then use a separate worktree
from a clean commit for documentation. Never stage, stash, restore or switch the dirty
tree without authorization. Recheck the complete baseline afterward. Respect existing
line-ending rules and have the orchestrator handle protected-file link updates. Before
creating a review request on the code host, check for one already open on the branch.

## Tracking the owner's uncommitted work

Inventory the actual changes and their intent read-only, separating inherited debt from
regressions. Independently audit the changes by concern, verify claimed findings in
context against the baseline, and record uncertainty, remaining work, owner decisions
and verification evidence in a forge topic. Estimates must be identified as estimates.
Do not inspect credentials or claim deployment state without authorized evidence.

## Landing uncommitted code with its forge topic

When authorized, preserve the dirty-tree baseline and ensure a branch switch cannot
clobber changes. Commit code by concern using explicit paths, reviewing each staged
diff; distinguish genuine rewrites from line-ending noise. Update the topic and affected
facts to reflect the committed code and verified deployment state. Track defects rather
than fixing unrelated work without approval. Seek authorization before push or merge.

## Starting completion and handing off

After the relevant changes are merged and completion is authorized, branch from the
verified merged tip and update the topic's scope and status. A handoff records what is
merged, verified, deployed or untested; reading order; remaining work and owner gates;
safe sequencing, shared-file ownership, verification and the definition of done. Cite
sources at their revision and re-read after edits. Run structural checks and request any
required publication approval.

## Classification and pitfalls

- Keep open questions, proposals and unfinished work in forge or horizon; keep only
  accepted facts in docs. Do not invent acceptance or renumber permanent identifiers.
- Move runnable tools to an appropriate tools area; preserve cited evidence and remove
  personal information. Verify stale claims against the actual source.
- Never open or search credential-bearing files for values. Count tracked files rather
  than generated dependencies. Assign only one writer to a tree at a time.
- Verify link checks independently; a pipeline can hide a checker's failure. Audit
  citations, status vocabulary, sign-off references and index contents after each run.
- Report environmental test failures and the checks actually performed. A protected-file
  denial is a blocker, not permission to retry through another route.

## Related skills

- Landing, tracking or handing off a forge topic (including the owner's uncommitted work): load skill `forge-topic-landing-handoff`.
- Initializing docs for a brand-new project: load skill `docs-new-project-bootstrap`.
