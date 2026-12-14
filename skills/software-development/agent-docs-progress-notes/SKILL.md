---
classification: [ATTN-PUBLIC]
name: agent-docs-progress-notes
description: "Use when documenting work in a project's agent-docs folder."
version: 1.1.1
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, progress, analysis, agent-docs, handoff]
    related_skills: [codebase-assessment]
---

# Agent-docs progress notes

Running analysis notes in a repository's `agent-docs/` folder: the analysis itself,
a build log, and an open-defect write-up, kept current while the code moves.

## Active lore for adopted forge workflows

Where the lifecycle is adopted, keep an active-lore file for each active forge topic. Record lessons as they arise and weave durable lessons into the relevant subject at checkpoints or on request. Mark woven items, and reconcile the remainder at closeout.

For parking an owner backlog in the horizon tier, recording later rulings on parked items, and stage approval versus forge-topic closure, load skill `agent-docs-owner-decisions`.

## Implement the instruction as written; do not invent mechanism around it

Treat short requests as complete instructions. For example, adding a CSV export does not authorize changing the report layout.

When a short instruction is ambiguous about intent, **ask before building the whole
thing** — one question, then implement. Do not build the wrong reading and let a test
suite certify it: a suite written against an invented contract passes perfectly while the
requested behaviour is absent.

State the feature in one sentence before coding; if feedback indicates a mismatch, revisit that instruction rather than adding another layer.

## When to Use

- The user asks what progress exists, or whether work has been documented.
- A change is large enough that its reasoning will outlive the session.
- You work in a tree that another agent is changing concurrently.
- A feature is partly built and partly broken, and the split must be visible.
- **A staged implementation plan exists** (e.g., `Implementation-Plan.md` with checkboxes) and work progresses through its stages — update the tracker with evidence and the owner checkpoint for each stage; do not equate a stage with a commit unless that workflow explicitly requires it.
- **The user follows an owner-steered prototype workflow**: deliver one small visible slice, run only the smoke/build checks needed for the preview, deploy and verify it, then pause for visual feedback. Stage only when asked; add the fuller tests and documentation and commit/push only at the owner's requested closeout.

## Write the notes as you go, not at the end

A request for documentation status may reveal an existing expectation. Treat a substantive implementation session as producing notes before it ends.

Two rules make this cheap enough to never skip:

- **Create the folder at the start, not the end.** `README.md` with the question
  being answered and the scope is enough to be useful on day one.
- **Append to it as decisions are made,** while the reason for them is still
  known. A decision reconstructed afterwards reads as arbitrary, and the *why* is
  the part with value.

## Unverified work must be labelled, not folded into the summary

If an edit is in the tree but not shown to work, say that every time you state
status, and say what would confirm or remove it. Do not let a plausible-sounding
change ride on the strength of its comment. Equally, do not report a partial
session as finished work — split the status into what is verified done, what is
built but unproven, and what is broken.

## Answering "what's in agent-docs?" and finding another agent's inbox

A survey request is a question about whether work *exists*, not a file listing — read
each folder's `README.md` for its scope and its standing against its siblings, report
the numbered findings tables, and **grep for the identifiers the spec names before
calling anything current**. Same discipline when a user points at a collaboration file
another agent left: find it with `git status --short agent-docs/`, not by mining chat
history. Procedure and pitfalls: `references/surveying-existing-analysis.md`.
Read `references/surveying-existing-analysis.md` (now in skill `agent-docs-audit`) before surveying an existing agent-docs corpus: load that skill first.

## Owner-deferred defects stay open with a deferral record

If the owner defers an unresolved defect, record the reason, the deployed build fingerprint, and the condition for reopening. Keep the defect open and distinguish deferral from resolution.

## Grep a repeated identifier once — repetition manufactures false authority

A name cited across several documents reads as thrice-confirmed. **One `grep -rln` disproves or
confirms all of them.** Do it before the name enters a new document, and record a disproven citation
as an explicit correction rather than silently fixing it — where the decision record is append-only by
convention, silence looks like the error never happened. Say plainly whether it changes the decision
or only its supporting evidence.

## Look for the seam that already exists before proposing one

Before proposing an abstraction, inspect its consumers. Fictional CSV and PDF exporters may share input but implement different transformations; common input is a reason to investigate, not proof that a shared abstraction already exists. State the evidence and any remaining gap.

## Hard rules

- Implement a terse owner instruction as written, and ask one question first if it is ambiguous: each invented mechanism costs a full implement-test-deploy cycle and gets reverted.
- State unverified work as unverified every time you give status: a plausible change must not ride on the strength of its comment.
- Never close an owner-deferred defect: record the deferral and keep the defect open, so the evidence chain survives.
- Grep a repeated identifier once before it enters a new document: repetition across documents manufactures false authority.

## Pitfalls index

- When the baseline moves under you, re-verify before you commit: see references/commits-and-tracking.md
- Commit only your own paths, and re-read the diff before pushing: see references/commits-and-tracking.md
- If the notes are the deliverable, they must be tracked: see references/commits-and-tracking.md
- Staged implementation with pending tracking (core pattern, the rules, file conventions, per-stage workflow, commit message template, anti-patterns): see references/staged-implementation-workflow.md
- Recording a landed phase in the design set: see references/staged-implementation-workflow.md

## References

- `references/commits-and-tracking.md` — re-verifying when the baseline moves; committing only your own paths; tracking the notes. Read before committing or pushing notes.
- `references/staged-implementation-workflow.md` — phased landing: per-stage gating, the pending ledger, staging discipline, and the four edits that record a landed phase back into the design set. Read before landing a stage of a staged implementation plan (folded in from skill `design-before-implementation`).

## Related skills

Part of the agent-docs family; load the matching skill instead of improvising:

- Recording owner rulings, open items, decisions files, or parking an owner backlog: load skill `agent-docs-owner-decisions` (see also `design-decision-intake` and `owner-idea-capture`).
- Auditing or surveying docs against the code (including `references/surveying-existing-analysis.md`, named above): load skill `agent-docs-audit`.
- A doc going to a reviewer over several rounds: load skill `agent-docs-review-rounds`.
- Laying out or tidying `agent-docs/` and `docs/` (lifecycle convention, reference-docs structure, root-doc consolidation): load skill `agent-docs-layout-convention`.
- Writing a design set before any code: load skill `design-before-implementation`.
