---
classification: [ATTN-PUBLIC]
name: orchestrator-roadmap-planning
description: Use when orchestrating a multi-release roadmap plan.
version: 1.1.0
---

# Orchestrator roadmap planning

Use this workflow for a versioned roadmap over a backlog and owner ideas. Delegate investigations where available; the Orchestrator evaluates their evidence and records decisions within authorized scope.

## Procedure

1. **Resolve the project** using a configured registry if available, otherwise the active repository or a requester-supplied path; read its authority files.
2. **Wave 1, parallel read-only investigators:** inventory ideas, tracking state, lessons and implementation; request a feature map, active decision paths and gaps, with cited evidence.
3. **Wave 2:** size backlog items through read-only investigation. Keep proposed new items in scratch until repository writes are approved.
4. **Draft the roadmap in scratch.** Order work by verified dependencies, user-visible value, maintenance cost and explicit decision gates.
5. **Audit rounds (repeat until confident):** dispatch 2-3 auditors with distinct lenses in one call: coverage matrix (every item/idea placed exactly once or excluded with reason) plus ordering claims confirmed/refuted with file:line; sizing/risk/shape/owner-gate adversary; a consistency verifier of what the writer produced. Next round: a fact-verifier for every contested ordering claim, plus a shape/gate auditor. Final round: single full re-audit of the latest draft.
6. **Critique each audit before accepting.** Write the draft's change list as ACCEPTED / PARTLY / REJECTED with the reason. Verify every auditor’s counts and factual premises against primary records.
7. **Present to the owner:** release list with gates, decisions, floating items, scope questions and audit dispositions. Obtain approval before writing backlog or roadmap items to the repository or committing.

## Roadmap refinements

- Record scope additions and deferrals. Size shared capabilities early when they affect downstream scope or cost.
- Present decisions as context, options, and recommendations; obtain approval before repository writes or commits.

## Revising an approved roadmap

- Start from the approved roadmap as the backbone; propose a short numbered change list instead
  of a new plan. Check what drifted first: which versions closed, which topic sits unclosed on
  its branch (`git log -1 origin/<topic-branch>`), and what the crew actually worked on since
  (unscheduled work pulled forward from a later milestone becomes a parallel track with
  checkpoints, not a silent reorder).
- Turn the owner's new pillars into concrete versions (a first form inside the current milestone,
  the full form in the next) and capacity and delivery risks into gates with the version they block.
- Do not put calendar dates on milestones until pace is measured over several versions; say why.
- Draft in approved scratch; on approval update the project’s planning and progress files where they exist.

## Owner-ruling iterations (after the first presentation)

- Obtain cited decision context, options and consequences from a read-only investigator; add recommendations. Investigate shared capabilities when added scope affects them.
- Record delegated rulings separately from open items; seek approval for normative wording when required.
- An approved change to milestone dependencies or ordering requires a fresh independent audit; label the revision unaudited until it is complete.
- Schedule design approval before building any artifact that needs it; reuse existing components where compatible with the approved design.
- Verify platform assumptions using primary sources or a minimal authorized probe; label untested behavior as inference.
- Resolve conflicting platform claims against primary sources or an authorized probe, cite the evidence and mark untested behavior as inference.
- For a delegated design choice, verify affected components and policy constraints, record the rationale, and request review if the delegation requires it.
- Schedule documentation and acceptance updates according to repository release policy and verify any affected test policy.
- Commit only if authorized and blocking questions are resolved, after verifying the exact staged change set. Do not push without authorization.
- Use an appropriate planning branch. Move a local branch pointer only after verifying the commit is unpushed and at the tip, saving a backup ref, and checking for subsequent commits.
- A writer subagent may be unable to unstage earlier files; tell it up front which paths to stage, and check `git diff --cached --stat` against the expected list.

## Publishing the planning branch

- When authorized, use the configured hosting integration or CLI to open and verify the pull request; keep credentials in that tool. Verify CI and deployment triggers from repository and hosting settings or observed runs; report unknown behavior as unverified. Verify any authorized merge and leave the source branch unless asked.

## Executing an authorized roadmap

For each authorized version, prepare an isolated branch, investigate dependencies and risks, implement with tests, review the diff, and verify deployment. Commit, push, merge, tag and release only within explicit authorization; follow repository release policy and `semver-release-prep`. Verify deployed version and commit, exercise changed features and affected settings, and distinguish correctness invariants from empirical fit. Record pending decisions, preserve test intent, and document conflicts before changing adjacent behavior.

## Open-ended projects (sandbox, framework, no natural end)

- Before any roadmap, ask the owner for the definition of done, phase-approval delegation, commit/push/merge rights, deploy cadence and subagent model, as one batch of context + options + recommendation. When the owner delegates scope, the orchestrator picks the cut-off version itself and records why in the roadmap.
- Agree an asset-sourcing order and paid-tool budget; estimate usage and record spend and licensing where applicable.
- **Record delegation before the roadmap cites it.** Update any superseded authority record alongside the new delegation so the roadmap cites current policy.
- **Model-first projects:** list evidence for each milestone’s applicable acceptance criteria, following the repository’s documentation lifecycle.
- Benchmark target devices before compute-heavy work; record generation and simulation boundaries when applicable.
- Investigate material unknowns by subsystem and cite findings in the existing plan or a linked evidence note.

## Game projects

Agree target input, persistence, performance, data format, and approval policy. Order work by accepted dependencies; agree reproducible capture conditions and visual acceptance criteria. Allocate preparation and close-out to designated agents.

## Pitfalls

- Scheduling a topic is not authorisation: mark each release's owner gates `[G: ...]`; deferred work starts only with authorization.
- Check for duplicate IDs across backlog folders and qualify collisions by path in the roadmap and its audit.
- Do not trust a size or line count from a sizing report; make the auditor re-count with grep.
- Mark unresolved items blocked and reorder them only if verified dependencies and approved release gates allow it.
- A change labelled presentation that adds an engine action is a rules change; split it out.
- Plan persistence changes against relevant state dependencies and require a compatibility or migration check when the schema changes.
- State active tool restrictions and provide every field required for delegation.
- Verify any writer's failed-edit warning with a separate read-only verifier rather than assuming consistency.
