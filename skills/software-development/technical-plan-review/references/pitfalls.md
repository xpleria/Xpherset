# Pitfalls

classification: [ATTN-PUBLIC]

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

