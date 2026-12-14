---
classification: [ATTN-PUBLIC]
name: owner-led-prototype-phases
description: "Use when an owner steers a prototype in scoped phases."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [workflow, prototype, phases, scope, subagents]
    related_skills: [orchestrated-handoff-completion, git-push-and-verify]
---

# Owner-led prototype phases

## When to use

- An owner steers a prototype loop in scoped phases and reviews each one.
- Remediating one reported scope and closing the phase out.
- Orchestrating a stage through parallel subagents on one checkout.

## Core procedure

- Read `references/owner-steered-prototype-loop.md` before starting or resuming an owner-steered rapid prototype loop.
- Read `references/scope-bound-remediation-and-closeout.md` before remediating a reported scope or closing a phase.
- Read `references/delegated-stage-implementation.md` before orchestrating a stage through subagents.
- Read `references/scope-discipline-pitfalls.md` before building a capability the owner only mentioned, or sizing an increment.

## Hard rules

- Acceptance of the current phase is not authorization for the next phase.
- A request to implement or deploy does not imply staging or committing (staging is a separate explicit gate).

## References

- `references/owner-steered-prototype-loop.md` — read before the first step of an owner-steered loop.
- `references/scope-bound-remediation-and-closeout.md` — read before remediating a scope or closing out a phase.
- `references/delegated-stage-implementation.md` — orchestrating a stage through parallel
  subagents on one checkout: branch/HEAD check, model pin, batched owner questions, baseline,
  file-ownership partition, waves, steering, verifying self-reports.
  Read before delegating a stage to parallel subagents.
- `references/scope-discipline-pitfalls.md` — read before acting on a capability the owner only mentioned.
