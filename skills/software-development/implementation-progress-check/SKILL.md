---
classification: [ATTN-PUBLIC]
name: implementation-progress-check
description: "Use when asked how far along an in-flight feature is."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [progress, in-flight, inspection, measurement, read-only]
    related_skills: [codebase-assessment, plan-and-fix-verification, spec-conformance-audit]
---

# Implementation Progress Check

Answer "how's it going / how far along is it?" for an implementation that is still being written, read-only.

## When to Use

- The ask is *how far along*, not *is it correct*.
- You are inspecting an implementation in flight, possibly more than once (snapshot-to-snapshot deltas).
- The tree is actively being written, so the suite should not be run for a progress figure.

## Core procedure

1. Read `references/in-flight-implementation-inspection.md` first: run-before-read, model-error triage, then the delta pass for later snapshots.
2. If a percentage is wanted, read `references/weighted-progress-measurement.md` and pin weights to the spec's own acceptance criteria.
3. Leave an artifact set behind (methodology, snapshots, issue log, changelog) in a folder you are allowed to write in.

## Hard rules

- The verification hard rules (read-only means tests may run on a verdict ask but nothing gets fixed; keep unverified items labelled) live in skill `plan-and-fix-verification`; load it and follow them here.

## Pitfalls index

- Reading the progress of an implementation in flight (read-only): see references/in-flight-implementation-inspection.md
- …when the ask is *how far along*, not *is it correct*: see references/weighted-progress-measurement.md
- 29. An unweighted progress percentage is a guess wearing a decimal point.: see references/pitfalls-progress.md
- 31. In a moving tree, a defect that everything downstream will inherit is worth naming now; one inside the layer being written right now is not.: see references/pitfalls-progress.md
- 32. The first "how far along?" pass should leave an artifact set behind, not just a number.: see references/pitfalls-progress.md
- 37. A flat percentage can be the window's most important finding.: see references/pitfalls-progress.md

## References

- `references/in-flight-implementation-inspection.md` — read-only "how's it going" inspection of an in-flight implementation: run-before-read, model-error triage, runner-config queue markers, and the later-snapshot delta pass with its four high-yield diff defect classes. Read before any in-flight inspection.
- `references/weighted-progress-measurement.md` — scoring an in-flight feature: anchoring weights to the spec's own acceptance criteria, the widget layout, delta tracking between snapshots. Read before giving a progress percentage.
- `references/pitfalls-progress.md` — pitfalls 29, 31, 32, 37. Read before reporting a progress figure.

## Related skills and cross-references

- For correctness verdicts, probes and fix verification, load skill `plan-and-fix-verification`.
- For measuring against a rules spec, load skill `spec-conformance-audit`.
- For the general assessment procedure, load skill `codebase-assessment`.
