---
classification: [ATTN-PUBLIC]
name: agent-docs-owner-decisions
description: "Use when recording owner rulings or open items in docs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, decisions, owner, backlog, agent-docs]
    related_skills: [agent-docs-progress-notes, design-decision-intake, owner-idea-capture]
---

# Agent-docs owner decisions and open items

Recording what the owner ruled, what is still open, and where an owner backlog is parked, in a repository's `agent-docs/`.

## When to Use

- The owner rules on a design set, answers a blocker list, or draws a boundary you had named loosely.
- A decisions file or open-item markers need sweeping, reconciling or closing.
- The owner hands over a backlog or list of future work to park in the horizon tier, or later rules on parked items.
- You must tell stage approval apart from forge-topic closure.

For parking an owner backlog in the horizon tier, recording later rulings on parked items, and stage approval versus forge-topic closure, see `references/owner-backlog-intake.md`.

## Core procedure

1. Read the matching reference below before touching the decisions file or the open-item markers.
2. Record only what the owner actually said; keep recommendations out of the decisions file until accepted.
3. Reconcile the docs you already wrote against each ruling.

## Hard rules

- Never let a "proposed decision" into the decisions file: it breaks that file's own rule and lets a later session cite it as authority.
- Check who answered an open item, not just that it was answered: a stale marker closed by the wrong party is still open.
- Honour the owner's wording when he draws a boundary: a loose paraphrase changes what was ruled.

## Pitfalls index

- Sweeping stale open-item markers: check *who* answered, not just *that* they were answered: see references/decisions-and-open-items.md
- When the owner rules on a design set, reconcile it against the docs you already wrote: see references/decisions-and-open-items.md
- Never let a "proposed decision" into the decisions file: see references/decisions-and-open-items.md
- An answered blocker list becomes a closed record, not a deleted file: see references/decisions-and-open-items.md
- When the owner draws a boundary you had named loosely, honour the wording: see references/decisions-and-open-items.md
- Intake procedure: see references/owner-backlog-intake.md
- Recording later rulings: see references/owner-backlog-intake.md
- Stage approval vs topic closure: see references/owner-backlog-intake.md
- Closing an accepted forge topic: see references/owner-backlog-intake.md

## References

- `references/decisions-and-open-items.md` — stale open-item markers, reconciling after owner rulings, the decisions file, closed blocker lists, owner boundaries. Read before sweeping markers, recording a ruling or closing a blocker list.
- `references/owner-backlog-intake.md` — parking an owner backlog in the horizon tier, later rulings on parked items, stage approval versus forge-topic closure. Read when an owner backlog arrives or a parked item is ruled on.

## Related skills

- For turning owner design input into decisions in the first place, load skill `design-decision-intake`.
- For capturing owner feature ideas into a grouped doc, load skill `owner-idea-capture`.
- For the active-lore rule, commits and staged plans, load skill `agent-docs-progress-notes`.
- For a doc going to a reviewer over several rounds, load skill `agent-docs-review-rounds`.
