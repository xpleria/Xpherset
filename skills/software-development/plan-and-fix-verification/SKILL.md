---
classification: [ATTN-PUBLIC]
name: plan-and-fix-verification
description: "Use when verifying a reported fix or phase against its plan."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [verification, review, probes, fixes, plan, regression]
    related_skills: [codebase-assessment, technical-plan-review, systematic-debugging]
---

# Plan and Fix Verification

Prove that a fix, a migration diff, or a claimed-complete phase does what its report or plan says, by running your own probe rather than trusting the claim.

## When to Use

- You are handed a **completed** migration/refactor diff and asked to validate or sanity-check it.
- A phase is claimed complete and you must check it against its plan's gate rows.
- You are given a reviewer's defect list to fix, or an implementer's (or another agent's) fix report to verify.
- You are revising an assessment on review feedback.
- A "did this exist before?" or "my work was lost" question comes up during such a review.

## Core procedure

1. Pick the matching reference from the Pitfalls index below and read it before you start.
2. Reproduce each claim with a throwaway probe; do not assert a defect or a fix from reading alone.
3. Re-run the report's own reproduction after any fix.
4. Label what you could not verify, and say so in the report.

## Hard rules

These are the verification hard rules. Other parts of this family point here and do not repeat them.

- Never hand over a suggested fix you have not run against your own probe: a snippet that reads as the obvious remedy can still fail the exact scenario you diagnosed.
- In a read-only inspection, running the tests is allowed and fixing the bug is not: the defect is the deliverable, and repairing it destroys the evidence.
- Keep unverified items labelled unverified; an unverified result is not a clean one.

## Pitfalls index

- Validating a migration or refactor diff: see references/change-validation-by-probe.md
- Auditing a whole multi-phase modernization branch into `agent-docs`: see references/plan-claim-validation.md
- Validating a claimed-complete phase against its plan: see references/plan-claim-validation.md
- Fixing a reviewer's defect list: see references/reviewer-feedback-and-fix-verification.md
- When the list is a folder of reports rather than one file: see references/reviewer-feedback-and-fix-verification.md
- Verifying an implementer's (or another agent's) fix report: see references/reviewer-feedback-and-fix-verification.md
- Revising an assessment on review feedback: see references/reviewer-feedback-and-fix-verification.md
- 21. Never hand over a suggested fix you have not run against your own probe.: see references/pitfalls-probes-and-fixes.md
- 22. A fix that satisfies every existing test can still be a regression — read what the tests do not assert.: see references/pitfalls-probes-and-fixes.md
- 23. A changelog line describing a mechanism is checkable against the source — verify it.: see references/pitfalls-probes-and-fixes.md
- 24. Reverting a fix to test a claim can fail to compile, and that is a result, not a dead end.: see references/pitfalls-probes-and-fixes.md
- 25. In a read-only inspection, running the tests is allowed and fixing the bug is not.: see references/pitfalls-probes-and-fixes.md
- 26. A test asserting on a derived flag instead of the underlying state is not a discriminator.: see references/pitfalls-probes-and-fixes.md
- 33. A test that asserts on a derived accessor cannot tell you its own derivation is wrong.: see references/pitfalls-probes-and-fixes.md
- 34. A defect of the same class sitting next to the one you were asked about belongs in the report, labelled as adjacent.: see references/pitfalls-probes-and-fixes.md
- 35. Do not derive the corrected behaviour from the diff's own prose.: see references/pitfalls-probes-and-fixes.md
- 36. Unverified is not clean.: see references/pitfalls-probes-and-fixes.md
- 39. A probe that reports a defect in a small, pure, heavily unit-tested function is usually the probe's own fixture.: see references/pitfalls-probes-and-fixes.md
- 47. Probe drivers fail silently when the system under test has no automated actors, and when their stop condition fires on the wrong iteration.: see references/pitfalls-probes-and-fixes.md
- 49. A passing test can pass for the wrong reason, and an early return makes it vacuous.: see references/pitfalls-probes-and-fixes.md
- 50. A re-validation round is a re-run of the probes plus a re-anchor of the citations, not a re-read of the report.: see references/pitfalls-probes-and-fixes.md
- 51. An empty result from a parsing helper is a broken path far more often than a clean result.: see references/pitfalls-probes-and-fixes.md
- 53. Fixing the cause a report names does not close the finding.: see references/pitfalls-probes-and-fixes.md
- 54. A test that reads an expected value after the call that mutates it asserts nothing.: see references/pitfalls-probes-and-fixes.md
- 56. When a file you were asked for does not arrive, stop guessing at path variants.: see references/pitfalls-history-and-edits.md
- 57. A deterministic generator that varies only its inputs, not its composition, passes every "different seeds differ" test.: see references/pitfalls-history-and-edits.md
- 58. A repair applied to one class of object and not its neighbour is a finding, not a finish.: see references/pitfalls-history-and-edits.md
- 59. The project's own iteration log is a claim set about the code, and a later commit silently reverted one of its rules.: see references/pitfalls-history-and-edits.md
- 60. A passing label/position test can assert a proxy for the thing that is visibly wrong.: see references/pitfalls-history-and-edits.md
- 61. "My work was lost" is a hypothesis; check whether it was orphaned before re-doing it.: see references/pitfalls-history-and-edits.md
- 62. A mechanically restored function that parses is not verified — compare parsed bodies against the source.: see references/pitfalls-history-and-edits.md
- 63. When two authors' work meets, their helpers can disagree on units and the tests will still go green.: see references/pitfalls-history-and-edits.md
- 64. A test that slices source text between two function names is order-dependent, and reordering silently inverts it. src.find(a) .. src.find(b): see references/pitfalls-history-and-edits.md
- 65. A dormant implementation fails at *load*, and the classes it depends on fail that way too — so a green suite proves nothing about it.: see references/pitfalls-history-and-edits.md
- 66. "Did this exist before?" is a history question, and a confident memory is not the answer.: see references/pitfalls-history-and-edits.md
- 67. Scripted multi-line edits must be rebuilt from the committed file, not healed in place.: see references/pitfalls-history-and-edits.md

## References

- `references/change-validation-by-probe.md` — proving a suspected defect with a throwaway test instead of asserting it from reading. Read before asserting any defect.
- `references/plan-claim-validation.md` — re-executing a phase plan's gate rows: clean-tree rebuild, revert-to-prove, generated-asset probes, import-casing check. Read before checking a phase against its plan.
- `references/reviewer-feedback-and-fix-verification.md` — fixing a reviewer defect list, verifying an implementer fix report, revising an assessment on review feedback. Read when handed any of those.
- `references/pitfalls-probes-and-fixes.md` — pitfalls 21-26, 33-36, 39, 47, 49-51, 53, 54. Read before handing back a fix or a probe result.
- `references/pitfalls-history-and-edits.md` — pitfalls 56-67: history questions, restores, scripted edits. Read when the question is about history, restored code or scripted multi-line edits.

## Related skills and cross-references

- For the general assessment procedure and the .NET references named inside these files (`architecture-patterns.md`, `version-and-lifecycle-verification.md`), load skill `codebase-assessment`.
- For measuring a whole implementation or its tests against a rules spec (including the `spec-conformance-audit.md` file named in these references), load skill `spec-conformance-audit`.
- For "how far along is it?" on an in-flight tree (the "how far along" subsection that pitfall 25 refers to), load skill `implementation-progress-check`.
- For reviewing a plan document before anything is built, load skill `technical-plan-review`.
