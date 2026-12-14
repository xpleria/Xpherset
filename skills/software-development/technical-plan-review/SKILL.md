---
classification: [ATTN-PUBLIC]
name: technical-plan-review
description: "Use when reviewing plans or phase gates. Check authority."
version: 1.0.0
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

## Procedure

### 1. Read the whole set and the whole feedback first

Consume the plan set (index plus every chapter) and the reviewer's list end to end before editing
anything. Number the objections. Expect the same set to come back across multiple rounds — check
whether an earlier round already resolved a point (look for the response table) before redoing it.

#### Phase readiness and authorization

When asked what comes next or whether a phase is ready, distinguish roadmap intent from an approved
scope and implementation authorization. Read the authoritative roadmap, current predecessor status
and acceptance record, decision authority, and relevant scope documents before recommending.

- Name the roadmap item exactly as documented. Do not equate milestone labels with phase numbers
  unless the docs explicitly map them; report a naming gap rather than inventing the mapping.
- Check whether the predecessor's owner review or acceptance gate is still pending. “Implemented and
  verified” does not itself satisfy a required owner gate or authorize the next phase.
- Trace the stated outcome to the documented production path and prerequisites. Keep optional components out of the prerequisite list unless the approved design explicitly requires them.
- Keep parallel tracks distinct: finishing or deferring a diagnostic does not approve the next
  implementation milestone, and completing a milestone does not close an unrelated diagnosis.
- If no dedicated approved scope exists, report the roadmap intent, material open decisions and
  dependencies, then recommend a written scope and explicit owner approval. Do not start implementation
  or revise the roadmap unless separately authorized.

### 2. Verify each objection against the real source

Open what the objection names and read it. Confirm:

- **Signatures and call order** — constructor parameters, which collection a registration lands in,
  what runs before what. A re-sequencing plan that ignores an existing dependency (a constructor
  that needs a container, a set populated by the very step you are moving) is not implementable.
- **Whether the doc's own claim is true of the code.** This is the defect reviewers miss: a check
  that compares a full path to a leaf name and so excludes nothing, a guard whose arithmetic can
  never fire, a heading the last patch removed, a filter that leaves the values it filtered.
- **API, package, and platform existence**, from an authoritative source rather than memory — see
  `references/verifying-technical-claims.md`.

For a versioned documentation fact-check, pin both the page under review and the implementation.
Split compound claims into separately cited verdicts. Trace policy from the actual caller through
its final outcome; a default, prompt instruction, scanner finding or guard name alone does not
establish what the caller enforces. Keep source-confirmed mechanisms separate from untested local
behavior and house policy. In findings-only mode, write the audit to the requested artifact without
editing the reviewed repositories. See `references/verifying-technical-claims.md`.

For a large set, delegate the file reads to parallel subagents but require signatures and file paths
in their reports, and treat a subagent summary as a claim to spot-check, not a fact.

### 3. Resolve ordering and lifecycle objections

When an objection exposes a real design flaw, the cheapest fix is usually to re-sequence existing
steps, not to invent a new interface. A new required hook or constructor parameter is a breaking
change for every consumer that already overrides the old one. State the rejected alternative and why,
so the next round does not re-raise it.

"X must happen at point Y" is the most common objection and rarely resolves in one move. Work down
this ladder and stop at the first rung that holds:

1. **Move the step** — valid only if every input it reads already exists at the new point. Check the
   constructor signatures and the call order in the code, not the prose. An object resolved from the
   container cannot be constructed before the container exists.
2. **Split the constraint, not the step** — if the *registration* must be early but the *content*
   arrives late, register early with deferred configuration (lazily configured options, a runtime
   manager for the parts added after the fact) and resolve the content later. This is the standard
   escape when a container-resolved object must influence services registered before the container.
3. **Weaken the rule to the tightest satisfiable form** — "known before `Build()`" may really be
   "known before the pipeline is built". Say which, and why: an over-strong rule propagates into every
   doc in the set and generates the next round of objections by itself.

**Startup hook example:** for an invented startup hook, verify ordering and input availability. Specify concurrent-call, failure and cancellation behavior, and check interface compatibility before proposing extraction. Describe guarantees rather than accidental implementation details.

### 4. Make every code sample real

Samples in plans are read as instructions and never compiled, so they rot silently. For each one you
write or keep, check that the types and members exist, that guards can fire, that a list you filtered
no longer carries the filtered values, and that the constructor you call really takes those
parameters. Where a sample depends on runtime or hosting behaviour, confirm the behaviour instead of
the popular summary.

### 5. Re-read each patched block, then sweep the whole set

Immediately after patching, re-read the region — a replacement can leave a duplicated heading behind
or eat a sibling heading. Then grep the doc set for what you just changed: the retracted term, the
old rule, the previous section number. Renumbering a section silently orphans every pointer to it,
so grep for the number too. Fix the sentence that misled; do **not** append an "UPDATE:" paragraph
beneath it, which leaves the wrong sentence in force.

Inserting a numbered section is where this bites: confirm the physical order matches the numbering (a
new section can land above the one it follows numerically), and prefer a scripted dedupe over
hand-matching long text when a patch duplicates a block instead of inserting one. For taxonomy edits,
distinguish organizational umbrellas from candidate entries and subtypes; do not present overlapping
classification levels as peer rows. When the user specifies an exact owner decision set, reconcile all
open-question sections to it, put trade-offs under the matching decision, and end with exactly that
set. Re-read the seams — the joins above and below the insertion — not just the inserted text.

**Retract in every artifact that repeats the claim.** Check the plan, evidence index and probe headers; add a warning to each affected artifact. For line-prefixed comments, prefix every banner line, then verify the tool still parses.

**When a round deletes or renames a tool, sweep for references to the old name.** Every "how to
reproduce this" block is a landmine: a regeneration command naming a deleted script sends the next
reader to a file that does not exist, and a README that lists it as evidence implies output nobody
can produce. List the surviving commands explicitly and say which scripts were removed and where
their output survives.

**Check that a correction did not leave the doc contradicting itself.** Retracting the *reasoning*
behind a claim while the *claim* survives elsewhere is worse than leaving both, because the stale
reasoning is what an implementer acts on: a doc that still says a defect "breaks the project's own
architecture rule" invites a fix that satisfies that rule and is one you already rejected. When a
round corrects why something is wrong, grep for the old rationale and confirm every surviving
occurrence is either updated or explicitly labelled a historical record.

### 6. Record the outcome in the docs, not just in chat

Keep one response table in the plan's index/README: a row per objection, its resolution, and a
pointer to the section that now carries the decision. When a later round supersedes an earlier one,
mark the old row *superseded by round N* rather than deleting it — that history is how a future
reader knows a decision was deliberate rather than accidental.

### 7. Report scope honestly

Close with: which docs changed, whether any source code changed (often none), and what remains
unimplemented. If a change alters behaviour for consumers while still compiling — a hook that now
runs at a different point in the lifecycle, a type that changes shape — say so as an explicit
consumer-facing change, because it will not show up as a compile error.

Report the change list from `git status --short` **and** both diffs: staged edits appear only under
`git diff --cached --stat`, so a plain `git diff --stat` reads as "nothing changed" even after a
successful edit, and invites the user to ask whether the write landed at all. If any source file
changed, name where its regression test is scheduled (Core Rule 8).

### 8. Run a consolidation pass when the review concludes

The last round of a review sequence is not another objection list — it is usually "apply the accepted
corrections and record the retractions". See `references/review-consolidation-passes.md` for the full
procedure. The essentials:

- **Apply every accepted correction to the proposal document itself**, not only to the chat summary. A
  correction that lives only in a response file leaves the stale field live in the example every future
  reader opens.
- **Give the settled rule set a numbered home** (a governance section) so the proposal defends itself
  without the reviewer having to be asked again. Examples should precede the rules that govern them,
  and the section must sit where its numbering says it does.
- **Supersede by renaming, never by overwriting — and re-verify each file by its own header.** When a
  round invalidates the plan, the superseded version is a deliverable (it is how a reader sees a decision
  was deliberate), so move it aside under a round-numbered name rather than editing it in place. After any rename or recovery, verify every document header against its filename and use consistent round-based names.
- **Rewrite the "open questions" section into an outcome table**, moving each resolved question to its
  resolution and keeping only what is genuinely open — and separating "open for the owner" from "open
  for the reviewer", because a reviewer's approval is often explicitly conditional on the former.
- **Grep the whole set for every retracted identifier and confirm each surviving hit is a historical
  record**, not live content. Under append-only policy these stay; verify they stay for the right reason.
- **Retractions are a deliverable.** A table of change → what it superseded, plus a plain sentence on
  the ones where your reasoning was wrong and the conclusion survived anyway.
- **Do not commit on the reviewer's instruction to wait.** When a reviewer says the committed form should
  be post-consolidation, leave the tree uncommitted and say so; the owner may have already committed
  separately.
- Treat reviewer remarks directed at the decision-maker as context, not delegated authority.
- If a reviewer sees stale work, compare the exact reviewed artifact with current source using platform-appropriate checks. Rebuild and verify the artifact after the last edit.

## Pitfalls

- **A rule whose truth depends on an uncheckable claim will be challenged, and defending it costs two
  rounds.** See Core Rule 7. The tell is a rule justified by a word about the world ("closed", "finite",
  "there are only ever") rather than by something in the repository.
- **Trusting the objection.** Feedback is a strong hint, not ground truth; a point can be right,
  partly right, or wrong. Verify, then act.
- **Calling a check a proof when it cannot discriminate.** A verification that would have passed
  identically before the fix proves nothing about the fix — on a case-insensitive filesystem a local
  build and even a fresh clone both resolve either filename spelling, so a green run cannot show a
  casing bug is gone. Before reporting a fix as exercised, ask what the check would have printed with
  the defect still in place. If the answer is the same, the check is worthless, and the honest report
  is the narrower one: name the evidence that actually discriminates (an index entry, a
  case-sensitive run, a before/after value) and say plainly what was not reproduced locally. An
  overstated "verified" costs a round: the reviewer has to catch it, then you retract your own claim.

  **Apply that question to a fix you have only *proposed*, not just to a check you ran.**
    The cheapest way to learn whether a proposed change does anything is to apply it to the real function
    and read the value it claims to affect, immediately before and after. A mutation can be silently
    inert because the framework defers the work to a later phase — a reorder that reads a value not yet
    recomputed returns the identical number, so the proposed fix survives review while changing
    nothing. Also confirm the probe's mutation actually landed: a finder that missed its target leaves
    every row at baseline, which reads as "this lever has no effect" when it means "my harness never
    applied it." When a fix is inert, say so in the first line and re-plan around the real mechanism
    rather than the surface-ordering story.

    **Check that a probe can fail.** An invented retry counter must start from a realistic state and include a positive control distinguishing competing explanations. Mark claims unverified if the harness cannot discriminate.

    **Check reachability and convergence.** An invented callback may return early; verify the proposed insertion is reachable for the failing input. An output cache must compare like quantities and update state in the writer. Prove and test that repeated updates cannot oscillate or change their own inputs.
- **Reporting an "after" number without knowing which change produced it.** If the probe applies
  several changes before measuring, the figure belongs to none of them individually, and a table built
  that way cannot survive a reviewer asking which fix it evidences — they will reverse-engineer the
  formula and find the others folded in. When more than one change is in play, measure the full matrix
  (each change off/on) and report the cells, not a combined total. A matrix also exposes fixes that
  are individually insufficient: no single change clears the defect, which one combined "after" column
  hides. State the metric and its units, and measure each change under the production trigger. Reconcile every stated count and round range against the entries it summarizes.
- **Fixing one section and leaving the same error elsewhere in the file.** A corrected section does not
  correct the document: the trap phrase survived intact four sections away from the correction, in a
  summary that then contradicted the section it summarized. After any wording fix, grep for the
  **phrase itself**, not the section reference — the failure is a summary, a table, or a cross-reference
  that restated the old wording verbatim.
- **Preserve required wrappers.** An invented scheduling wrapper may be essential even when final state looks correct. Verify the actual call path and assert it in a test.
- **Writing a snippet against helpers that do not exist, then specifying them badly.** Naming a
  plausible helper is a claim to verify: the logic usually lives inline, and the plan must say to
  extract it *and to have the existing caller use the same extraction*, or there are two sources of
  truth. The specific trap in a recorded-output guard: assigning "the value currently applied" at the
  **call site** rather than inside the applier. That double-counts — it records a value even on frames
  where the guard decided to apply nothing, and it stays stale through the normal full pass, so the
  guard can wrongly conclude it is already current and suppress the very fix it exists to make.
  Record the applied value inside the function that writes it.

  **A claim of equivalence to an existing line is a claim you have to open.** "Carry the same input
  guard the surrounding function already uses" is the sentence most likely to be wrong, because it
  asserts something about a line you are not looking at: a one-axis size check where the real code
  tests both axes passes review unread, and an implementer copying the plan's narrower version
  silently drops the case the real guard exists for. When a snippet reuses a guard, condition, or
  early return, **copy the real expression rather than paraphrasing it, and cite the line** — a
  paraphrase is where the missing `or` disappears, and "same as the function uses" is precisely the
  claim a reviewer cannot check without opening the file too.

  **Compare like quantities.** An invented output cache must compare the same derived value on both sides and update its recorded state in the writer. Account for all inputs and outputs.
- **Audit grouped failures by case.** Reconcile each explicit case ID and status with the evidence; split unrelated mechanisms and include passing cases. Do not assume the ordering of detail lines.
- **Believing an objection about your own build or test setup without running it.** A bare project
  file is not evidence that its settings are missing: the build auto-imports props/targets files from
  parent directories, so the configuration can arrive from a shim you never opened — and a csproj that
  looks unconfigured can be fully configured. When the objection is about how the build or the tests
  behave, run them; one test run settles what reading four config files only argues about. Related
  trap in the same area: an implicitly-discovered file whose name differs only in case
  (`Directory.build.props` vs `Directory.Build.props`) resolves on a case-insensitive filesystem and
  silently does not import on a case-sensitive one, so a project configured locally is unconfigured in
  CI. Record the refutation in the plan rather than the reviewer's claim — "the props file is missing"
  sends the next reader chasing a non-problem. Note that renaming one needs `git mv`: editing a
  file's content never changes its tracked name, and on a case-insensitive filesystem `ls` cannot
  detect the split — see the tracked filename in the index, then confirm the implicit import on a case-sensitive filesystem.
- **Trusting the doc's self-description.** A plan that says it excludes a folder, or rejects an
  update, may do neither. Read the code the doc describes.
- **Stamping a "verified" label on a claim softer than the output.** Marking a fact `[V]` in a document
  destined for someone else to forward is a stronger act than checking it for yourself: the reader
  cannot re-run your command, so the label is the only evidence they get. Re-read the raw output before
  writing the label, and match its wording exactly — "returns no matches" is a positive claim about a
  count, and it is the easiest to write when the command returned *something small and harmless* (a
  comment mentioning the term, an unrelated match) that you read past. The near-miss is invisible
  afterwards precisely because you did run the check. Prefer naming the location of the hits over
  summarising them as absent, and if the hits turn out to be comments rather than code, say *that* rather
  than "none" — the distinction is what the reader is relying on.
- **Correcting a number with a grep whose pattern you never validated.** A count is only evidence if
  the pattern that produced it can return every member of the set. A regex built from an assumed
  shape (`[0-9]{4}` for analyzer rule IDs) silently drops the entries that do not fit, so the count
  looks authoritative and is wrong — and it is worse than no count, because you ran a command. Parse
  the structure instead (read the `NoWarn` element, split it, count the entries), and when a
  reviewer disputes a number you reported, re-derive it from the source of truth rather than
  re-running the same grep with a different pattern. Replacing a true claim with a false one costs
  two rounds: the reviewer must catch it, then you must retract your own "verified".
- **Adding while fixing.** Appending a correction under a wrong sentence leaves the wrong sentence in
  force. Edit it in place.
- **Adding a guard the new flow itself trips.** Before adding a defensive throw to catch misuse, check
  whether the path the change introduces passes through the state it forbids — the guard that catches
  consumers catches your machinery too. Put it at the point of use (the data source, the element
  member) rather than on the collection accessor your own pipeline enumerates.
- **Overselling a guard's coverage.** A guard on a base class reaches only the members that base
  declares; the state a consumer reads usually lives on their own generic subclass, which no base guard
  can see. Say so where the guard is described, keep the changelog note alongside it rather than
  replacing it, and add a test that asserts the **uncaught** case — a gap asserted as a fact is a
  documented limitation, an unasserted one gets discovered by a consumer.
- **Treating a docs read as a test.** See `references/verifying-technical-claims.md` — a doc-quoted
  behaviour corrects the plan's description, but it is not verification of the plan's assumptions about
  your build. Schedule a bounded probe appropriate to the environment and mark the conclusion provisional until it runs.
- **Editing with a relative path after a `cd`.** A `cd` in the terminal changes the session working
  directory, so a later relative path passed to an edit/read tool resolves against the wrong directory
  and fails — even though the same relative path works in the shell. Pass absolute paths to edit tools.
- **Believing a write landed because the tool reported success.** A bulk edit that reads a file,
  strips the reader's line-number prefixes, string-replaces, and writes back is a **no-op when the
  file's line endings differ from the search string's** — `\n` against a CRLF file matches nothing, the
  replace finds zero occurrences, and the write still succeeds because the content is otherwise
  identical. Verify by grepping for the thing you removed, and prefer `patch` for surgical removals.
  Stripping line-number prefixes by hand is fragile on its own: a prefix pattern that misfires writes
  the numbers into the file, which reads as corruption rather than a no-op.

  **A patch that succeeds is not a patch that matched — it can silently do nothing when an earlier
  edit in the same round already changed that text.** Fuzzy matching is not exact matching, and a search
  string you built from memory several edits ago may no longer be present, so the call reports success
  on a document it never touched. This is the same failure as an unverified check, wearing a success
  message: you then report a fix that is not there, and the reviewer has to catch it. After a round of
  several edits, **grep for a distinctive marker from each intended change** rather than trusting the
  tool's return value, and re-read the region when the count comes back zero — that is the signal you
  matched stale text, not that the change was unnecessary.

  **Confirm edits by reading the affected passage.** Zero search hits alone do not prove an edit landed or that every occurrence was corrected.
- **Only documenting a behaviour change that still compiles.** When a hook starts running at a
  different moment, a changelog note is not a fix: add a guard that throws on the old usage, so the
  consumer finds out immediately instead of shipping wrong values.
- **Assuming the inputs a test hands the code are the inputs the code sees.** Loading the same
  assembly identity from several paths returns the first one, so an input differing only by location
  collapses to a single input and the test asserts nothing. The trap generalizes to anything keyed by
  identity or name rather than by argument — module registries, caches, an "already registered" guard.
  Assert on what the code received, or give each input a distinct identity.
- **Grading a sample or example tree as covered because the solution lists it.** Listing is not
  building, and building is not analysing: a project in the solution with no build job rots, and a tree
  outside the props/analyzer umbrella builds green while carrying warnings a gate would reject. When
  the plan claims samples are protected, name the job that builds them and the umbrella they sit under.
- **Leaving a changed rule standing elsewhere.** Grep the term across the whole set, not the section.
- **Reporting the document's open markers as the outstanding decision set.** A draft's `[OWNER]`,
  `[TBD]` and "open questions" blocks are a snapshot from when they were written; a later review round
  can settle every one of them without the prose being updated. When asked what decisions remain, sweep
  each marker against what the review actually decided and close the answered ones in place — a stale
  marker sends the owner to re-decide something already settled, and inflates the apparent blocker
  count. Separate the residue into four buckets and report them as such: **genuinely open**,
  **answered-but-marked-stale**, **deliberately held open by owner direction** (not a gap, so do not
  surface it as a decision awaiting them), and **implied by an approved decision but never formally
  approved** (do not promote an implication into an approval, and do not silently bank it either).
  Precedence for deriving "what the review settled": the outcome table and consolidation notes, then the
  decision authority file, then the draft's own markers.

  **A stale marker may be stale because it was never decided, not because it was decided and forgotten
  — and the two need opposite handling.** Sweeping a set of `[OWNER]` / `[TBD]` markers is where this
  bites: the reflex is to close every marker the review touched, and a marker that was merely *adjacent*
  to something the review settled gets swept in with it. Then the doc states as fact a choice nobody
  made, and the next reader has no way to tell that from a real decision — which is the failure approval discipline prevents, because proximity to an approved decision does not itself settle an open marker. Classify each marker before closing it:
  **settled by a named decision** (close it, cite the number) · **implied by one** (leave open; do not
  promote an implication into an approval) · **un-asked, and it was your recommendation** (keep it
  marked open and label it as yours). The third is the one that reads as settled by the time you finish
  sweeping, because it sits next to text you legitimately closed. Sweep marker by marker and re-read
  each one's own surrounding text — not the review's summary of it — before writing a closing sentence,
  and never let a bulk edit stand in for that check.
- **Inventing a package or API to fit the narrative.** A plausible name is not a shipped one; an
  entire plan section can be built on a package that never existed.
- **Silent renumbering.** Renumbering a section breaks cross-references in sibling docs; grep for the
  old number after any structural edit.
- **Quietly dropping an objection you cannot fix.** If it is not worth fixing, justify it explicitly —
  that is an accepted outcome, silence is not.
- **Implementing when asked to review.** The deliverable is corrected docs plus a clear statement of
  what is still plan-only.
- **Writing the plan's narrative into the current-state section.** Target-state statements migrating
  into a "current state" block is the classic way a plan set starts lying about the code.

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
