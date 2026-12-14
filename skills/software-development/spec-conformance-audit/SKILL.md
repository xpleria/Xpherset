---
classification: [ATTN-PUBLIC]
name: spec-conformance-audit
description: "Use when measuring code or tests against a rules spec."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [audit, spec, conformance, tests, completeness, gap-analysis]
    related_skills: [codebase-assessment, plan-and-fix-verification, implementation-progress-check]
---

# Spec Conformance Audit

Measure an implementation, its test suite, or the work still left against an authoritative rules/spec document.

## When to Use

- "Verify ALL the implementation against the rules doc" (conformance).
- "Verify the tests against the rules doc", including a red suite to split into test-side and engine-side causes.
- "What is still to be done for a complete, polished product?" (completeness, not conformance).
- Impact analysis of a spec/doc change, before any code is touched.
- "Which implementations/adapters still need writing against an external source?"

## Core procedure

1. Pick the matching reference from the Pitfalls index below and follow its work order.
2. Treat the spec as the authority, never a sibling test or the diff's own prose.
3. Probe every claim you intend to report (see `change-validation-by-probe.md` in skill `plan-and-fix-verification`).
4. Write the artifact set the reference names.

## Hard rules

- The verification hard rules (run your own probe, read-only means tests may run but nothing gets fixed, keep unverified items labelled) live in skill `plan-and-fix-verification`; load it and follow them here.

## Pitfalls index

- Verifying a whole implementation against its rules/spec document: see references/spec-conformance-audit.md
- Verifying the test suite itself against the rules/spec document: see references/test-suite-rules-verification.md
- Measuring what is *left* against a spec (completeness, not conformance): see references/completeness-gap-analysis.md
- Impact analysis of a spec/doc change, before any code is touched: see references/spec-diff-impact-analysis.md
- Inventorying which implementations still need writing against an external source: see references/external-source-adapter-inventory.md
- 27. When triaging a failure, the spec outranks both neighbours.: see references/pitfalls-spec-conformance.md
- 28. A reserved word used as an identifier can parse in one scope and fail in another.: see references/pitfalls-spec-conformance.md
- 30. A stub whose docstring describes behaviour it does not implement is a finding, even with no red test.: see references/pitfalls-spec-conformance.md
- 38. An out-of-domain sentinel is a defect even where the type system tolerates it.: see references/pitfalls-spec-conformance.md
- 40. In a spec-conformance audit, a fully green suite is the first finding and must be reconciled defect by defect.: see references/pitfalls-spec-conformance.md
- 41. A state machine that drains its own advance loop makes every human-input window the spec opens unreachable.: see references/pitfalls-spec-conformance.md
- 42. A cumulative threshold reused as a per-event trigger makes the mode unwinnable.: see references/pitfalls-spec-conformance.md
- 43. Verify the caller passes the argument the rules-layer function was written to accept.: see references/pitfalls-spec-conformance.md
- 44. A guard on a state machine that names the wrong boundary inverts the spec's intent.: see references/pitfalls-spec-conformance.md
- 45. A correct verifier for an event nothing can produce is an unreachable subsystem, and it usually signals a contradiction between two project documents.: see references/pitfalls-spec-conformance.md
- 46. A reachability check that tests the wrong adjacent field disables a feature entirely.: see references/pitfalls-spec-conformance.md
- 48. A failing suite has more than one cause, and the buckets need opposite fixes.: see references/pitfalls-spec-conformance.md
- 52. An operator chosen for the exceptional case becomes a constant for the common one.: see references/pitfalls-spec-conformance.md
- 55. A feature that is always refused is indistinguishable from a feature the rules forbid — so prove reachability before believing either.: see references/pitfalls-spec-conformance.md

## References

- `references/spec-conformance-audit.md` — full "verify ALL implementation against the rules doc" audit: work order, four-artifact deliverable, high-yield defect classes, Godot/GDScript probe recipe, probe-fixture discipline. Read before a full conformance audit.
- `references/test-suite-rules-verification.md` — verifying the *tests* against the rules doc: splitting a red suite into test-side vs engine-side causes, attributing failures by execution, coverage-gap entries, vacuous-test traps. Read when the tests, not the engine, are under audit.
- `references/completeness-gap-analysis.md` — "what is still to be done for a complete, polished product": layer split, reachability sweeps, dependency-ordered backlog, decisions-as-gates, harness traps. Read when the ask is what is left.
- `references/spec-diff-impact-analysis.md` — read-only "which files does this doc change affect?" inventory: work order, bucketed output template, worked direction/ordering-derivation example. Read before touching any code for a spec change.
- `references/pitfalls-spec-conformance.md` — pitfalls 27, 28, 30, 38, 40-46, 48, 52, 55. Read before reporting any spec-conformance finding.

## Related skills and cross-references

- For the probe loop, fix verification and the hard rules, load skill `plan-and-fix-verification`.
- For the general assessment procedure and the one-subsystem documentation set (`subsystem-assessment-and-doc-set.md`, which contrasts itself with these references), load skill `codebase-assessment`.
- For the "how far along" measurement, load skill `implementation-progress-check`.
