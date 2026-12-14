# Review procedure

classification: [ATTN-PUBLIC]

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

