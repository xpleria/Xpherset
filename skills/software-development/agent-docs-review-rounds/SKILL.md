---
classification: [ATTN-PUBLIC]
name: agent-docs-review-rounds
description: "Use when a doc goes to a reviewer over several rounds."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, review, handoff, design-set, agent-docs]
    related_skills: [agent-docs-progress-notes, technical-plan-review, design-before-implementation]
---

# Agent-docs review rounds

A deliverable that goes out for repeated review rounds, and design sets that an owner or reviewer rules on over several cycles.

## When to Use

- The deliverable goes out for repeated review rounds and comes back with an outstanding list.
- The reviewer asks to *see* the model, or an owner rules on a design set.
- You must rewrite your own in-session document without losing its state.
- A folder accumulates superseded versions and the owner cannot tell which file is current.

## Core procedure

1. Read `references/multi-round-reviewer-handoff.md` before the first handoff: the failures are about *the sequence*.
2. Read `references/design-set-review-cycles.md` when the deliverable is a design set.
3. Verify edits by reading the line, and verify that a reviewer's confirmation is about the current artefact.

## Hard rules

- Do not decide scope or priority on the owner's behalf: it is the owner's call.
- Ask for the outstanding list; do not infer it from the decisions.
- Patch sections of your own in-session document, not the whole file: a rewrite loses state.

## Pitfalls index

- The artefact is a snapshot, and it goes stale on its own: see references/multi-round-reviewer-handoff.md
- Verify edits by reading the line, not by counting matches: see references/multi-round-reviewer-handoff.md
- A count is a claim about a list that must be present: see references/multi-round-reviewer-handoff.md
- An audit table listing only failures cannot be audited: see references/multi-round-reviewer-handoff.md
- A multi-version folder must name its current file, or the owner cannot hand it over: see references/multi-round-reviewer-handoff.md
- Preserved rounds are a deliverable, and they need a rule for what they assert: see references/multi-round-reviewer-handoff.md
- Don't decide scope or priority on the owner's behalf: see references/multi-round-reviewer-handoff.md
- Verify that a reviewer's confirmation is about the current artefact: see references/multi-round-reviewer-handoff.md
- When the deliverable goes out for repeated review rounds: see references/multi-round-reviewer-handoff.md
- Ask for the outstanding list, don't infer it from the decisions: see references/multi-round-reviewer-handoff.md
- "Implement per your recommendations" turns every listed item into a change or a decision: see references/multi-round-reviewer-handoff.md
- Tier layout that survived a full review cycle: see references/design-set-review-cycles.md
- The omissions audit that catches what decision-by-decision review misses: see references/design-set-review-cycles.md
- Labels for a reviewer-facing brief: see references/design-set-review-cycles.md
- Finding that a proposal extends an existing seam: see references/design-set-review-cycles.md
- What to hand over when the reviewer asks to *see* the model: see references/design-set-review-cycles.md
- Filing an owner-supplied normative spec without editing it: see references/design-set-review-cycles.md
- Rewriting your own in-session document: patch sections, not the file: see references/design-set-review-cycles.md

## References

- `references/multi-round-reviewer-handoff.md` — repeated review rounds, outstanding lists, implementing per recommendations. Read before handing a deliverable to a reviewer for a second round.
- `references/design-set-review-cycles.md` — design-set review cycles and rewriting your own in-session documents. Read when adjudicating an owner's rulings on a design set or handing over a model for review.

## Related skills and cross-references

- `references/design-set-review-cycles.md` and `references/multi-round-reviewer-handoff.md` mention "the design-set sections of `SKILL.md`" and "single-round adjudication in `SKILL.md`": that text was part of the former single `agent-docs-progress-notes` skill, and its detail now lives in these two references (owner rulings: skill `agent-docs-owner-decisions`).
- For filing an owner-supplied spec and the document layout (`reference-docs-structure.md`), load skill `agent-docs-layout-convention`.
- For writing the design set itself, load skill `design-before-implementation`; for reviewing a plan document, load skill `technical-plan-review`.
