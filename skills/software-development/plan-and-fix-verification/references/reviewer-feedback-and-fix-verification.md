# Reviewer feedback, defect lists and fix verification

classification: [ATTN-PUBLIC]

## Fixing a reviewer's defect list

When the user hands you a reviewer's findings and asks to "verify these and fix what's
necessary", the deliverable is a fixed, re-verified tree — not a report. The order matters:

1. **Confirm every claim before fixing it.** A reviewer's list is claims, not instructions.
   Reproduce each behavioural claim with a probe (`references/change-validation-by-probe.md`)
   and label it valid / invalid / already-fixed, exactly as for a doc review. Fixing an
   unverified claim wastes the edit and can introduce a defect.
2. **Fix the shape, not the symptom.** A broken overload is deleted, not re-implemented to
   match its doc comment; a non-reentrant gate gets a reentrancy guard, not a warning in the
   docs.
3. **Re-run the probe after the fix — red→green is the proof.** A fix without a green re-run
   is a hypothesis. Keep the before/after probe output. But note what red→green here does
   *not* prove, and step 4 is the one that closes the gap.
4. **Re-run the report's own reproduction, not just the suite, after fixing a documented
   finding.** A report states a symptom it measured (a monotone debt series, a counter that
   never moves, a feature that is never reachable). Fixing the mechanism the report *names*
   and re-running a green suite proves nothing, because the suite was green before the fix
   and stayed green after it. The finding stays open until the report's own reproduction is
   re-run and the symptom is gone. This bites hardest on a critical finding, where the
   report's stated cause is usually one step upstream of the real one: the caller's
   *inference* rather than the callee that was written correctly for it.
5. **Add a regression test to the real test project**, one per fixed defect, so it cannot
   silently return; then delete the throwaway probe. A test written after the fix asserts
   the new behaviour, not the defect — make it assert the *symptom the report cited*
   (a whole-game trace, a conservation invariant), because an assertion on the corrected
   expression passes against the broken version too.
6. **Build BOTH configurations and run the full suite.** Debug hides what Release treats as
   an error; a green Debug build is not a green build (pitfall 17).
7. **Declare behavioural changes in the changelog.** Removing an overload, changing locking
   semantics, or making a queue terminal are breaking changes even when no signature moved;
   a changelog that lists only signature changes is itself a finding.
8. **Report point-by-point with a resolution table** (claim → verified? → resolution → file),
   keeping the reviewer's wording so they can audit each row.

**Three claim classes this list routinely contains — recognize them before they cost a round:**

- **A component is thoroughly tested but never called by the framework.** Grep the production
  tree for its call sites before declaring it landed — a fully tested component with no wiring
  is the same defect as a missing one, and the review that names it is right even though every
  test is green.
- **The defect is that a piece reads the wrong source of truth** — a config/paths instance built
  twice, a value read before it is set, a root computed from a builder that never got the command
  line. The unit test proves the fixed unit, not the spine; the closing test must drive the real
  composition entry path (host builder, command line, environment). Expect that path to sweep
  every assembly in its output directory, so deliberately-broken test fixtures must not exist as
  scanned types (build exceptional-path fixtures at runtime, e.g. a `DispatchProxy` over the
  interface).
- **The reviewer's demand contradicts a documented design policy.** That is a proposal, not a
  defect: fix the mechanism bug (e.g. a resolver handing out another module's private copy), pin
  the current policy with an explicit test, and record the stronger behaviour as awaiting a
  decision. Silently renaming the policy makes the next reviewer's "already settled" wrong.

### When the list is a folder of reports rather than one file

Reports commonly arrive as one directory per review pass, each with its own README, findings
and coverage files. Treat the folder as the unit of work and process it whole:

1. **Inventory the folders first, then pick the order.** Each README usually carries a
   headline verdict; read those, not the detail files, to sequence the passes.
2. **Re-verify every claim before implementing any of them**, and record the verdict per
   finding as you go. A stale report’s failing-test list is frequently false
   against the current tree, and implementing it literally means editing working code to
   match a measurement that no longer holds. Say plainly in the write-up which headline
   claims were not reproducible.
3. **Expect the biggest finding to be partly fixed already and still live**, and expect
   at least one to be *worse* than reported — re-probing the mechanism often reveals
   a different, larger defect behind the one described.
4. **Closing a finding in one folder invalidates the baseline another folder measured.**
   A visual/measurement report's "current state" numbers and its evidence captures
   are a snapshot of the tree it ran against. Once you implement a *different*
   folder's finding against the same screens, those numbers are stale even though
   nothing in the visual report changed — so re-check its findings against the new
   tree, and say in your write-up which of its captures are now an invalid baseline
   and must be re-taken before the next pass trusts them. Two folders measuring the
   same tree is the precondition for this, not a coincidence.
5. **A "visual/design roadmap" folder is not a defect list; take only its correctness
   items.** When a report's own framing says it is a design direction rather than a
   list of defects, working it item by item means unbounded churn on a programme
   whose phases have their own ordering. Separate its findings into two buckets and
   act only on the first: (a) items that contradict the spec, a requirement, or a
   layer invariant — a rendered face-down card in a slot where no card exists is a
   hidden-information defect wearing a costume, and a per-rank colour the rules do
   not distinguish is an invented distinction; (b) everything that is design
   preference. Fix (a) with tests and measurements, and hand (b) back to the
   roadmap's own phase order with a note that you left it. State the split and the
   reason in the write-up, so the untouched items read as a decision rather than an
   oversight.
6. **Leave the original report files as written and add a dated re-check alongside them**,
   with a pointer block at the top of the original README. Rewriting the report destroys
   the audit trail and makes the user's own earlier reading uncheckable.
7. **Commit only when authorized.** If requested, group changes so a reviewer can take or drop each report independently.
8. **Record accepted limitations as limitations**, with reasoning, in the same place as
   the closed findings — an item explicitly declined with a reason is a decision; the same item
   silently absent reads as an oversight and gets re-audited next pass.

## Verifying an implementer's (or another agent's) fix report

Distinct from the two modes above. Nobody asked you to write or fix anything: an implementer
reports "I fixed X, and my new test proves it", and the deliverable is a verdict per claim.
The reporter is a source of claims, not an authority — and the failure mode is rubber-stamping,
because their report is usually well-evidenced and mostly true.

**1. Capture the full baseline before reading the summary.** Record status, staged and unstaged diffs, and untracked-file inventory; compare the complete receipt after review. Use a disposable checkout for deliberate reverts.

**2. Check each claim against the source, and say which are false.** Enumerate their claims
one-to-one and confirm each by reading or grepping. A confident claim that turns out to be
simply untrue is the single most useful thing you can return — it is why the reporter needs you.
State the claimed edit and identify the unchanged location directly.

**3. A claim that a test "fails without the fix" is only satisfied by doing the revert.** This
is the one step most likely to be skipped and the one that carries the most weight. Back the
file up to scratch, revert the fix, run the focused suite, restore, then confirm restoration by
grepping for a marker unique to the fixed version. Expect the revert itself to hit analyzer
errors promoted to build failures — that compile failure is *itself* proof the guardrail is
real, and a local `#pragma` is a legitimate way to get the behavioural revert to compile.

```bash
cp <SourceFile> "$TMPDIR/<name>.bak"
# revert the fix (patch tool or a small scripted replacement)
dotnet test <proj> -f net10.0 --filter "FullyQualifiedName~<TestName>"
cp "$TMPDIR/<name>.bak" <SourceFile>
grep -c "<marker unique to the fixed version>" <SourceFile>   # expect >= 1 before continuing
```

**4. Judge the test's fixture, not its pass/fail colour.** A test whose fixture returns promptly
passes against both the broken and the fixed code, so "tests are green" can coexist with an
unfixed defect. Ask what fixture would have to change for the test to fail; if nothing, say the
property is unverified rather than fixed (pitfall 22).

**5. Verify the suppression/justification claims by count, not by reading the prose.** "One
`Task.Run` remains, two `Cancel()` sites, both intentional" is a greppable claim:
`grep -rn "Task\.Run(\|\.Cancel()" --include=*.cs src/ test/ | grep -v "/obj/\|/bin/"`. Also
check that no *new* `#pragma warning disable` appeared in the tests — a fix that silences the
analyzer it tripped is a regression wearing a fix.

**6. Watch for the fix that removes one hazard and creates another.** Deleting a `Cancel()` to
stop aborting in-flight work can leave disposal unbounded against a provider that ignores its
token; the reviewer/implementer on the previous round can be right about the diagnosis and still
land a fix that hangs. Re-probe the *new* code against the *original* failure mode, and expect
to catch something the reporter did not — say so plainly and without re-litigating what they got
right.

**7. Concede corrections explicitly and early.** When the implementer is right and you were
wrong, lead with that: "your correction to my snippet is correct — I was wrong, here's why it
fails". Then verify the rest on its merits. Answering a valid correction with a defence of your
earlier advice costs you the user's trust in every other claim you make.

**8. Close with the one item still open, not a summary of what passed.** Name the residual
action precisely (file, line, the sentence that should replace it) and say what it blocks.

## Revising an assessment on review feedback

When the review comes back on an assessment, plan, or modernization doc set ("here's the review of my plan — check it and make the changes"), order matters:

1. **Triage before editing.** For each item, open the source it is about and label it valid / invalid / already-fixed. Never bulk-apply: a reviewer's criticism can be wrong, and a real defect the reviewer missed usually sits next to a valid one.
2. **Treat the reviewer's stated limits as your checklist.** "I could not verify the package versions" / "the build and test folders were not attached" names exactly what you must check yourself — that is where an error most often survives.
3. **Sweep the whole doc set, not just the flagged lines.** The same wrong assumption (a version, an API shape, a compat promise) is normally repeated across several chapters; fixing one instance is a half-fix. When a decision is *reversed* — an option dropped, a mechanism replaced — grep the whole set for the **discarded option's name** and rewrite every passage that presumes it: phase summaries, end-of-chapter checklists, and "we no longer need X" arguments are the highest-yield targets, because deleting an option strands the prose written against it (a stray "even so it only pre-filters" left standing in a section that now argues against using the thing at all).
4. **Fix the code when the bug is cheap and real.** If a doc claims behavior the source lacks (an exclusion filter whose comparison can never match, an early `return` that skips a scan), fix the source and build it — do not soften the doc to describe the bug as intended behavior.
5. **Record a resolution table** (issue → resolution → location) in the doc set so the reviewer can audit the revision, and mark in-place corrections (`> **Correction.** <why the old text was wrong>`) rather than leaving the superseded claim standing. Keep the per-round tables append-only — a later round corrects an earlier round's *resolution* by adding a row, not by rewriting history. When a table goes into the docs, give it a header separator row (`|---|---|`) or it renders as literal pipe text.
6. **Re-verify your own corrections — they are new claims.** A replacement snippet, version table, or code sample you write during the revision is *not* vetted just because you wrote it in response to a review. Run each one through the same checks the reviewer's points got: does the API exist, is the version right **per package**, does the guard actually detect the condition it claims to. Expect and plan for a second review round that lands on your corrections rather than the original text.
7. **The review was written against an earlier snapshot.** A re-raised item may already be fixed — check the current text before re-fixing, and answer with the edit that fixed it rather than churning the file again. The inverse holds too: an item the reviewer calls settled ("this is already done") is still a claim, and the source is the arbiter.
8. **Review the plan's timing and ownership, not only its shapes.** For each capability the plan adds, ask *when* it runs relative to the container being built, and *who owns* each resource that outlives a phase. There are normally **three** moments, not two — compose, pipeline, start — so a revision you write that names only a pair is itself incomplete; re-check the count when a later round says you missed one. Individually-correct pieces still fail when one piece must both feed a later stage and run after it (settings that configure the web pipeline but only load during async init), or when a shared resource has two plausible owners and the plan never picks one. Two follow-ups every later round tends to surface: a statement that a thing is "declared" at stage X must name **what moves to make that true** — if the hook still runs in the later stage, the sentence was renamed, not fixed — and **an owner is also a scope**, so moving who owns a resource moves which container resolves everything built from it. See `references/architecture-patterns.md` §"Lifecycle: when each piece runs".
