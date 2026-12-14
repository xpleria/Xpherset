---
classification: [ATTN-PUBLIC]
name: design-before-implementation
description: "Use when redesigning a system: write its design set first."
version: 1.0.1
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [design-docs, architecture, proposals, decisions, phasing, redesign]
    category: software-development
    related_skills: [agent-docs-progress-notes, technical-plan-review, codebase-assessment]
---

# Design Before Implementation

A system is being redesigned or extended past the shape its current code assumes. The owner wants the
conceptual and architectural direction settled, documented, and agreed **before** anything is built.
The deliverable is a design set whose reader can tell, per document, whether it is describing
reality, describing a goal, describing a choice, or suggesting something nobody has decided yet.

The single failure this skill exists to prevent: a folder full of confident prose in which the
author's best guesses read exactly like the owner's settled decisions, so a later session builds on
invention.

## When to Use

- "We are going to evolve X into Y" / "start designing, not building".
- The current implementation is a real, working thing whose assumptions a new goal invalidates.
- The owner asks for the target shape, the decisions, the proposals, and the open questions to be
  kept visibly apart.
- Implementation is gated behind phases, each reviewed before the next.

Not this skill: auditing the existing code for defects (`codebase-assessment`), recording a decision
the owner has *already* made (a decision record), or validating an idea with a
throwaway build (a throwaway prototype). This skill produces the design set those later steps consume.

## The core discipline: status before content

Decide **what kind of statement each document makes** before writing any of them, then make the
status visible in the path itself — a numeric prefix, a directory, a filename convention. A reader
must be able to tell a proposal from a decision without reading prose to find out.

The five-way split that covers most redesigns:

| Kind | Means | Test |
| ---- | ----- | ---- |
| CURRENT STATE | What exists, measured | Every claim labelled verified / read / inferred |
| TARGET VISION | What it could become | Explicitly not requirements; a boundary section naming what is *not* implied |
| DECISIONS | Explicitly agreed | The **only** authority. Each entry records what it *rules out* |
| PROPOSALS | Suggested, not decided | Written confidently; still a proposal |
| OPEN QUESTIONS | Must be answered | Prioritised by what each unblocks, not listed flat |
| PROPOSED DECISIONS | Recommended, awaiting approval | Separate from the decisions log |

Include a **RECOMMENDATION** slot for the single next step — explicitly not an implementation plan.

A proposed decision is a specific recommendation awaiting approval, not a decision. Keep it separate from the decisions log. See `references/decision-lifecycle.md`.

See `references/document-set-layout.md` for the concrete layout, per-file contents, and the
reorganisation procedure.

## Procedure

### 1. Extract the brief's explicit prohibitions and requested deliverable first

Record the current brief's explicit limits on design, implementation, and scope before writing.

Classify the requested work before acting: **"plan and document this" requests a plan and record, not implementation**, even when the described change is phrased as something the owner wants changed. Record implementation as awaiting approval unless the owner also clearly authorizes building it. A later note about deploying at implementation milestones adds a deployment gate to the plan; it does not authorize starting implementation.

Where a prohibition is absolute, a future session will read your design set as licence to act. Turn
each one into a numbered decision entry so it is enforceable, not advisory.

**Check new design directions against the current model before editing normative docs.** Before calling a direction contradictory or compatible, trace the exact scope and quantifiers of each governing decision, linked decisions that define the affected modes or shared pipeline, and the actual code paths and callers for each mode. Read the authority, roadmap/proposal, and implementation; label what each proves and what remains unstated. Do not conflate a future mode with an already-implemented mode just because they share a label, and do not infer test-only or non-production status from the absence of a UI caller. Distinguish a direct contradiction from an unresolved applicability boundary. If an owner direction appears to contradict an existing hard invariant or accepted decision, stop before changing the model text. Quote the conflicting wording, explain the project impact, and ask whether the owner intends to supersede the invariant or is clarifying a compatible distinction; do not silently choose either interpretation. After the owner resolves it, record the ruling and update the affected canonical docs, decision authority, discrepancy status, and indexes together while preserving the prior rationale.

### 2. Establish the baseline as current state; do not re-derive it

If an assessment already exists, it is the baseline. Do not redo it, and do not let it decay into
opinion — re-verify findings *against code changes*, not from scratch.

Where a claim about today's behaviour is load-bearing for the design, **measure the running system
rather than reading the code that should produce it** — run the router's own listing, call each
candidate URL and record its status, size and body hash, compile a scratch tree to prove a build-path
claim. Reading the route definitions says what someone intended; the router's table and the responses say what
happens, and the disagreement between the two is usually the finding that reshapes the whole plan. Every
current-state claim then carries the command that measured it, in a closing evidence section.

Give each baseline file a scope line saying it describes today's system, and cross-reference it from
the new documents so a reader cannot mistake a current-state fact for a target requirement. See the
first pitfall below — this is the highest-value structural guard in the set.

When the owner requests a fresh design branch from the latest base, fetch that remote ref first and
create the branch from the fetched commit, not from the current feature branch. Inspect the dirty tree
and branch-name availability before switching; preserve intended in-flight decision/document edits as
uncommitted work when the owner says they will be committed later. Verify the new branch points at the
requested base and that intended edits survived. Do not stage, commit, stash, or discard ambiguous work
without authorization.

### 3. Write the target vision as shifts, not as a feature list

State what the system *is* now versus what it becomes, in terms of the fundamentals that change
(extent, units, position, lifecycle, ownership). A feature list invites feature-by-feature agreement
and hides the one structural change everything else depends on.

Then add a **boundary section**: name the things the vision deliberately does not include, and
carry forward the previous scope's out-of-scope list rather than letting it evaporate.

### 4. Write proposals with the weakest claim flagged

A proposal that does not say where it is weak reads as settled. For each substantial proposal,
identify its most load-bearing uncertain claim and flag it in place, plus a closing section naming
the proposals that would be dropped if a stated assumption turned out false.

Where you narrow or reshape the owner's stated direction, say so with the reason stated. Silently
implementing a smaller version of what was asked is the same failure as inventing mechanism.

**Match the proposal's length to the requested form.** For a concise but technically actionable plan,
include only load-bearing current-state findings, cite the source files/tests, link settled decisions
instead of restating their history, and group open choices by what they block. Keep milestone checks
measurable, but do not expand into a full design set or duplicate accepted rationale unless the user
asks for that depth or it is necessary to prevent a likely implementation mistake. End with the exact
next approval needed, not a second summary of the whole proposal.

**When production inputs or defensible domain rules are absent, prefer deterministic synthetic fixtures
to invented thresholds.** State which architecture properties the fixtures validate and that they do
not establish domain validity; keep production integration outside the approved slice unless
separately authorized.

**Quantify extensibility by exercised shared capabilities, not lines of code or vague reuse claims.**
List the concrete behaviors that must be shared, mark which examples exercise each, and report the
shared/applicable coverage with justified exceptions. Pair this with an extension-change matrix showing
which data/configuration and production-code files change when adding each concrete example; this
measures whether the intended seam works without rewarding arbitrary code factoring.

### 5. Build the decisions log only from what was actually agreed

Every entry: date, what was decided, why, and **what it rules out**. The "rules out" field is what
stops a decided thing being re-proposed in good faith by the next session — without it, a decisions
log reads as a list rather than a constraint set.

Distinguish carefully between what the owner stated, what you inferred, and what you merely
recommended. A recommendation recorded in a decisions log becomes indistinguishable from a ruling
within a week.

### 6. Order open questions by what they unblock

Group into tiers: the few that change the architecture, then those needed before implementation
starts, then those needed eventually. For each: the question, why it blocks, what depends on the
answer, the options, and a recommendation **where one is defensible**.

State the actual dependency or decision owner behind each deferral.

**Honor an explicitly requested question/answer/update cycle.** If the owner wants to answer questions
iteratively while the design docs are updated, present only the next material decision in each turn,
even when other independent questions could be batched. After each answer, classify what was decided
versus what remains open, update the canonical design text and its decision authority/index/discrepancy
records as applicable, verify those edits, and only then ask the next question. Treat a complete owner
attachment as an answer for every point it explicitly settles: extract its constraints and update the
docs without asking the owner to reconfirm them. Ask only about material ambiguity, and stop to clarify
if a requested direction may conflict with an existing hard invariant.

Then say what is deliberately *not* on the list, and why. An unbounded question list is the same
failure as a speculative one.

**Give a recommendation for every decision the owner must make.** Present the choice, why it matters,
viable options, and a clearly labelled recommendation; do not leave a bare question that forces the
owner to design the answer from scratch. Recommendations are guidance, not decisions, and must stay
out of the authority log until the owner accepts them.

**When a phase inherits a threshold or acceptance rule, reconcile its source before carrying it forward.**
Compare the prior scope's stated target, the executable test assertion, and any later owner decision or
review. If they differ, expose the discrepancy and recommend a specific interpretation; never call a
threshold "the same as before" without naming its value and benchmark scenario. A performance limit is not testable until its workload, configuration, measurement method, and failure handling are defined. Do not transfer a numeric limit or scaling claim from a benchmark with a different timed operation or workload; a small-workload result does not establish large-workload cost. Treat any new limit as a proposed owner decision until that workload is measured.
When the owner specifies both a **target** and a **threshold**, record them as separate contracts: the
threshold determines test pass/fail; the target guides optimization and is not a gate unless the owner
explicitly makes it one. State whether each optimization step must move toward the target, and require
explicit owner approval before changing the threshold. Never collapse the two values into one benchmark
number or treat an aspirational target as a mandatory acceptance criterion. For the complete workload,
measurement, warm-up, caching, and percentile procedure, see `references/performance-benchmarking.md`.

**When asked for all scope points and options, audit the current scope rather than summarising the discussion.**
Walk every acceptance criterion and open-question section, cross-check the decision authority and owner
answers, then classify each item as settled, still requiring an owner choice, an implementation-time
parameter, scope approval, or separate implementation authorization. For every unresolved owner choice,
list viable options and a recommendation. Do not present an already-settled choice as open, or make a
recommendation sound approved. Approval of assumptions or individual decisions is not approval of the
whole scope; scope approval and authorization to implement are distinct gates.

When the owner approves a **method** but leaves authored numeric values to profile design or visual
review, treat the method as settled and the values as implementation-time inputs—not as owner decisions
to re-ask. State when those values must be recorded or frozen (for example, before performance
measurement), and keep that parameter-work gate distinct from scope approval. Benchmark inputs must be
chosen from the intended workload, never tuned to make the test pass.

**On explicit scope approval, record the status transition immediately and keep it separate from implementation authorization.** Update the scope's status, decision authority, and index; if the owner withholds implementation permission, state that plainly and do not start code. Turn every promised prerequisite into a tracked checklist item with its completion evidence and deadline trigger (for example, profile documented before implementation authorization; representative counts frozen before measurement). Afterward, sweep the document set for stale "draft/awaiting scope approval" claims. Do not invent values the approver assigned to a later configuration or review step.

### Review an existing proposal against decisions and intended scope

When asked to assess a proposal or candidate catalog against accepted decisions, make the evidence chain explicit before judging fit:

1. **Read the authority first, then the proposal.** Locate the decision log and canonical model, plus the target vision, scope documents, and open-questions index. Search for the topic's terms across the relevant doc set so an unmentioned scope boundary is not mistaken for a decision. Cite the authoritative path and heading for every scope claim; include line references when practical.
2. **Separate decision status from subject-matter plausibility.** Tag each premise as decided, accepted scope, current-state fact, target-vision example, proposal, or unresolved. A real-world example in a model, a prototype, or an illustrative feature/environment list does not establish a project requirement; a missing example does not prove the subject is out of scope.
3. **Resolve scope before judging project usefulness.** State what the documents establish and what they leave open. Evaluate candidate distinctions for domain or technical meaning, but separately mark whether they are useful for this project's intended needs. When intended scope is unresolved, say project relevance cannot yet be determined and make recommendations conditional rather than treating broad plausibility as proof of fit.
4. **Assess every requested candidate consistently.** For each one, cover its defining distinction, relevant inputs/conditions, overlap with peers, project-scope evidence, and a clearly labelled retain/merge/defer/reconsider recommendation. Keep every candidate label explicitly proposed unless an authority document approves it.
5. **Check category boundaries and cross-cutting cases.** Distinguish categories, instances, and cross-cutting attributes. Preserve existing continuity and compositional decisions; do not prescribe representation where the authority leaves it open.
6. **Compare alternatives against the confirmed scope, not a target count.** Recommend the simplest grouping that covers established needs. If the scope is not settled, withhold a definitive catalog recommendation, then offer a conditional compact baseline and explain what it might collapse or omit. Identify the smallest owner decisions that unblock a defensible catalog choice.
7. **Honor review-only boundaries.** Do not edit the proposal, record a decision, or begin implementation when the request is an assessment only. Report the evidence, conditional recommendations, uncertainties, and untouched status, then stop at the requested review boundary.

### 7. Recommend one next step; do not plan implementation

The recommendation is a **design step** — the next thing to *define* — with the argument for why that
one, what it produces, and what it deliberately does not decide. Name the trigger that would make a
later step urgent, so the sequence is not mistaken for a queue to work through.

Do not write the phase plan unasked. It follows from an agreed architecture, and producing one early
commits to a shape the owner has not approved.

When the owner *does* ask for a plan, give them one — as a proposal, above the open questions rather
than instead of them, and **ordered so that its first phase holds under every answer to those
questions**. A first phase that needs no unanswered question (move what already exists behind the new
seam, leave every new build for later, no visual change) is deliverable now and survives any answer; a
first phase that assumes one of the answers makes those questions moot and burns the owner's decision.
State that a phase is worth doing whichever way the questions land, and why — it is the argument the
owner is actually weighing. A plan shaped that way is not the phase plan this step forbids: it commits
to nothing they have not read.

### 8. Record the owner's own artifacts verbatim

The owner's diagram, naming scheme, or one-line principle is a **deliverable**, not conversation. Record
it in their words and mark it authoritative over yours.

Where your proposal and the owner's version disagree on shape, keep yours with a supersession notice
listing the differences — do not delete it (the reasoning is the value) and do not leave it unmarked
(a reader will take the wrong one as current). Where the owner's version *omits* something yours had,
that omission is a finding: write down what was dropped and whether it is deliberate.

Two specific failures to avoid:

- **Weakening a stated principle.** Preserve any principle the owner designates as authoritative.
- **Leaving the owner's architecture diagram out because you documented its *implications*.**
  Recording that a decision exists is not the same as recording the decision's content.

### 9. Audit before declaring done

When asked "did you document everything?", do not answer from having written the files. Grep the set
for each of the owner's contributions and confirm each has a home; then check every cross-reference and
check counts and references to superseded material.

Expect to find gaps. The two likeliest are the owner's own artifacts (step 8) and stale downstream
documents — a recommendation that has now been decided, a README count, a proposal that still calls an
approved item "pending".

### 10. Stop

Report what now exists, what is decided, what is not, and what needs the owner's answer. If the deliverable requested was a plan, stop after the plan is documented and verified: do not treat a future deployment instruction as permission to implement or publish a build. Begin only the phase the owner authorizes. After an authorized phase, deploy at the requested milestone and stop for inspection where the plan says; a successful deploy is not approval for the next phase. Phase-gated work fails by one extra phase, never by stopping too early.

## Hard rules

- Decide what kind of statement each document makes before writing any of them, and make the status visible in the path itself.
- The decisions log contains only what the owner actually said, and every entry names what it rules out.
- Baseline findings are not requirements for the new system.
- Correct an append-only log with a new follow-up entry, never by editing the old one.
- No production code changes, nothing is implemented and no phase is begun.

## Pitfalls index

- Baseline findings silently becoming requirements.: see references/design-pitfalls.md
- Escalating a doc/code disagreement instead of resolving it.: see references/design-pitfalls.md
- Reversing an earlier rejection instead of suspending it.: see references/design-pitfalls.md
- Editing a past entry in an append-only log.: see references/design-pitfalls.md
- Creating one speculative document per layer, feature or subsystem.: see references/design-pitfalls.md
- Confidently proposing a composition while quietly ignoring the "do not over-design": see references/design-pitfalls.md
- Implementing before design approval.: see references/design-pitfalls.md
- Treating a gate as a rejection.: see references/design-pitfalls.md
- Letting an approved proposal leave its own file marked pending.: see references/design-pitfalls.md
- Rewriting a plan's steps to match what was actually built.: see references/design-pitfalls.md
- Promoting a proposal to a decision on inference.: see references/design-pitfalls.md
- Recreating a file the guard blocks instead of adapting.: see references/design-pitfalls.md
- A new topic with nowhere to record its decision.: see references/design-pitfalls.md
- Writing a doc set into a tree with CRLF line endings.: see references/design-pitfalls.md
- Design document template (proven structure): see references/document-set-layout.md
- Landing a built phase back into the design set: load skill `agent-docs-progress-notes` (`references/staged-implementation-workflow.md`) before landing a stage.

## Verification

- Every document's status is visible from its path alone — including the folder that holds a proposal
  and the tree's own index entry for it.
- Every current-state claim names the command or probe that measured it, and the measurements were taken
  against a running system in this session, not recalled from the code.
- The decisions log contains nothing the owner did not actually say, and every entry names what it
  rules out.
- Each baseline file carries a scope note, and the decisions log states that baseline findings are
  not requirements.
- Every superseded or suspended earlier conclusion is recorded as such, with the premise named.
- No production code changed; say so explicitly and show the working-tree state that proves it.
- The open-questions list is tiered by what it unblocks, states what is deliberately excluded, and
  carries a recommendation only where defensible.
- Each of the owner's own artifacts — diagram, principle, naming scheme — is recorded in their words
  and marked authoritative over the agent's version.
- Nothing superseded still reads as current: grep the set for the old status of every settled item.
- Nothing was implemented and no phase was begun.

## References

- `references/document-set-layout.md` — the concrete file layout, what belongs in each document, and
  the reorganisation procedure for growing a set from a flat assessment.
- `references/decision-lifecycle.md` — proposed vs decided vs approved, how a block of answers becomes
  decisions, and the blocker-only document.
- `references/feature-definition-orchestration.md` — orchestrating a technology-agnostic, extensible
  feature definition from a rough owner list: analysts, settled-decisions file, draft placement in the configured working area,
  writer chains, independent reviews, and extensibility rules. Read before defining features for a project with no code yet: it also holds the docs-hub variant of that flow (merged in from `docs-hub-alignment-migration`).
- `references/staged-implementation-workflow.md` — moved to skill `agent-docs-progress-notes`: load that skill before landing a phase.
- `references/design-pitfalls.md` — the pitfalls catalogue: baseline findings becoming requirements, doc/code disagreement, suspended rejections, append-only logs, speculative documents, CRLF trees.
