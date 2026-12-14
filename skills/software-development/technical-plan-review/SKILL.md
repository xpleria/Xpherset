---
classification: [ATTN-PUBLIC]
name: technical-plan-review
description: "Use when reviewing plans or phase gates. Check authority."
version: 1.0.1
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [review, design-docs, upgrade-plans, technical-writing, verification]
    category: software-development
    related_skills: [codebase-assessment]
---

# Reviewing & Revising Technical Plans

A plan, design doc, or upgrade guide is instructions nobody compiles. That is what makes it the
highest-leverage place for a wrong claim to survive: reviewers check the plan against the code,
rarely the plan against itself, so a doc that misdescribes its own subject can pass several rounds.
The job in review mode is to make every objection either **fixed** or **explicitly justified**, and
to not write a new error while doing it.

## When to Use

- User pastes reviewer/editor feedback on a plan, RFC, design doc, or upgrade guide and asks you to
  "check the review and make the changes" / "address this feedback".
- You are asked to review a plan yourself and produce objections.
- One section of a multi-document plan set changes and the rest of the set must stay consistent.
- A migration/upgrade plan needs its code samples and API claims made real before work starts.
- A round arrives that is *about the previous round's own output* — the test, the CI job, or the
  fixture the plan just proposed. Same skill: those are the plan's claims now.

Use a code review workflow for code changes and a migration workflow for implementation fixes; this workflow is not for a single-file edit without feedback.

For plan documents versus built code (verifying a reported fix or a claimed-complete phase against its plan), load skill `plan-and-fix-verification`.

## Core Rules

1. **Number every objection and account for all of them.** Each one ends *fixed* or *explicitly
   justified* — never silently dropped. The closing report walks the numbers.
2. **Verify before writing.** Both the reviewer's claim and the doc's own claim can be wrong. Open
   the file and read the line before you change anything. Check the reviewer's points *as a batch,
   before editing anything* — that is what stops a wrong objection from being implemented, and it is
   what tells you which points are real when the review turns out to be partly wrong. Reviewers also
   catch you overstating your own evidence, and conceding a valid point costs a round less than
   defending it.
3. **Separate delegated design choices from owner-held decisions.** Resolve choices the user
   delegated to the plan; record the selected option and why alternatives were rejected. When owner
   approval is required—or the user explicitly asks for an owner decision set—do not choose on the
   owner's behalf: present only materially blocking options, their consequences and evidence, with a
   recommendation only when the evidence supports one. Keep proposals and decisions distinct; do not
   promote a recommendation or an implication into an approved choice. Move nonblocking details to a
   later gate instead of expanding the approval list with thresholds or implementation questions that
   can remain open.
   **Parked silently is a defect; decided silently is worse.** "On hold pending the owner's decision"
   reads as handled in every round's summary while nobody is tasked — so do not park it. Scope,
   priority, and sequencing are **the owner's call, not yours**: when a reviewer asks whether a known
   defect is in scope, put the decision in front of the owner with evidence rather than answering it.
   Record ownership and scope as unresolved until the authorized decision-maker confirms them.
4. **A rule change is a set-wide change.** When a rule, mechanism name, or claimed benefit changes,
   every doc that restated it is now wrong — not just the section you edited.
5. **Correct the docs, do not build the plan.** Planning work stays planning work unless the user
   asks for implementation.
6. **Apply a rule you authored to your own worked examples before you propose it.** A reviewer checking
   a rule against your own examples is the fastest way to find a hole you did not see, and finding it
   yourself costs a round instead of a retraction. When the check kills one of your own fields, say so
   in the first line of the response: identify your withdrawn proposal and the specific check it failed.
7. **Do not rest an architectural argument on a claim about an external domain you cannot verify.**
   Justify boundaries using verifiable architecture rather than unsupported domain claims. Record retracted claims and their replacements.
8. **A source fix made during review is untested until something asserts it.** Fix a real bug surfaced in review only when authorized; leaving an authorized fix unasserted is not acceptable,  and it is exactly the work a
   reviewer will flag next round. Record a regression test as an explicit **early-phase commit** (the
   first one, if the fix already shipped), name the harness, and require the test be demonstrated
   **failing against the pre-fix code** — a test that passes either way is not a regression test. Also
   assert the happy path, so the test cannot pass by producing nothing at all. Check for an existing
   test seam (a reset hook, a settable root path, an injectable directory) before declaring the test
   blocked on a planned refactor: the seam often makes it writable today, which is what lets it land in
   the first commit instead of the last phase.

   **The fixtures are where that test then quietly stops testing.** Three that bite, with the depth in
   `references/regression-test-fixtures.md`: **a copied fixture file is not a second fixture** — a
   loader keyed by identity hands back the first one, so a broken scan still "sees" the type and the
   test passes (prefer a seam that records the inputs the code received); **fixtures live under the
   test tree, never beside the samples** — a deliberately-wrong fixture among examples reads as a bug
   and gets "fixed", destroying the premise; and **tests mutating shared static state share one
   parallelization collection**, or they race each other.

## Verification

- Every numbered objection appears in the response table with a resolution or a justification.
- Exercise primary proposals against the real code path when authorized and feasible; otherwise label them provisional and schedule a discriminating check.
- Every location the plan names for a change has been read in the source, and is reachable in the
  branch the shipped case takes — a guard placed after an early return is not a location, it is a
  no-op.
- Every function named in a code snippet exists in the source or the plan says to extract it, and any
  helper the codebase already wraps is called through the wrapper rather than past it.
- Every guard a snippet introduces **compares like with like** — both sides name the same derived
  value, not the input that drove it — and carries the input guard the surrounding function already
  uses, copied as the real expression rather than paraphrased.
- Reconcile evidence by explicit case IDs and statuses; include passing cases and match totals to reported failures.
- Any scope or priority question raised by the reviewer is posed **to the owner with its evidence**
  rather than answered in the plan; no in-scope claim carries a rationale not checked against every
  case in the group.
- **Every claim the review downgraded is marked unverified in each artifact that repeats it, including
  the tool that produced it**, and each retracted rationale has no live occurrence outside the history.
- **No "fixed" report rests on a bare zero count** — every edit confirmed by quoting and reading the
  changed line, and every revision count matched to what it enumerates.
- Any before/after table rests on a full matrix when more than one change is in play, or names the
  single change that produced each figure.
- Anything the plan calls **additive** names either its default implementations or its type-test; an
  interface change with neither is listed as a deliberate break.
- Any behaviour claim that decides a phase's design has either a run probe or an explicit "pending
  empirical confirmation" marker with the probe scheduled as a task.
- The change list comes from `git status --short` plus `git diff --stat` **and** `git diff --cached
  --stat`; source changes are permitted only when authorized and every source fix requires a regression test.
- Every source fix made during the review has a regression test scheduled, with the harness named and
  the anti-tautology check stated (the test must fail against the pre-fix code).
- No scheduled test relies on one fixture file appearing at several paths; the plan names where fixtures
  live (the test tree, not beside the samples) and which collection serializes those touching shared
  static state.
- Grep the set for every term you retracted; zero hits outside the review-history table.
- Every code sample you touched has its API/behaviour confirmed against a source, not memory.
- Cross-references resolve: no pointer names a section that moved or a heading that was removed.

## References

- `references/review-consolidation-passes.md` — the final "apply the accepted corrections" round:
  why the proposal doc (not the response) is the deliverable, the two classes of retraction, how
  ordinal-vs-symbolic enum storage decides whether an invariant is enforceable, recommending a choice
  instead of surveying options, and not acting on reviewer side-channel instructions aimed at the owner.
- `references/regression-test-fixtures.md` — fixture design and placement for tests the review
  schedules: inputs that collapse by identity, the loader seam that replaces them, where fixtures live
  and why not beside the samples, serializing tests that mutate shared static state, and what the plan
  must say about CI building the sample tree.
- `references/verifying-technical-claims.md` — which source settles which kind of claim (package
  existence, platform-specific runtime behaviour, framework/hosting semantics, **build and test
  plumbing**), a table of already-verified facts that plan samples keep getting wrong, and when
  documentary evidence must be upgraded to a run probe.

## Pitfalls index

- Procedure — see references/review-procedure.md
- Pitfalls — see references/pitfalls.md

### Consolidated references (moved detail)

- `references/review-procedure.md` — the full eight-step review procedure (phase readiness, objections, ordering, code samples, sweeps, recording, scope, consolidation).
- `references/pitfalls.md` — the full pitfalls catalogue.
