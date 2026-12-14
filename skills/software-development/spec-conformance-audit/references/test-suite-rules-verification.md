# Verifying a test suite against the rules/spec document

classification: [ATTN-PUBLIC]

Audit tests against a governing specification; write only to an authorized folder.

Neighbouring modes, and how to tell them apart:

- **conformance** (`spec-conformance-audit.md`) asks *is the implementation right?*
- **this mode** asks *is the suite right?* — the code under test is the **tests**
- **plan-claim validation** re-executes a plan's gate rows; **impact analysis** takes a doc diff

Treat the governing specification as normative, rather than assuming the implementation or test assertions are authoritative.

## Order of work

1. **Receipt, then run the suite.** `git status --short` before and after is the proof
   for the do-not-modify instruction. The run's pass/fail split is the headline — a
   **red** suite is as much a finding as a green one, and the two have opposite causes.
2. **Inventory every test, not just the failures.** One row per test: file, what it
   asserts, the spec section it maps to, and a verdict. `SHALLOW` (passes but proves
   less than its name) and `BLIND` (asserts nothing) are verdicts in their own right.
3. **Root-cause every failure to a line**, by execution — never by inference from the
   assertion text. See "Attributing a failure" below; this is the whole job.
4. **Group failures by cause, not by file.** A count of failing tests per file tells the
   user nothing about what to do next.
5. **Hunt the coverage gaps the suite is silent on.** Read each spec clause and ask what
   asserts it. Defects found here are the most valuable output, because the suite cannot
   surface them.
6. **Ship four artifacts**: `README.md` (method, scope, verdict, how to reproduce),
   `failing-tests.md` (each failure root-caused, with whose bug it is),
   `suite-inventory.md` (all tests mapped to rules), `coverage-gaps.md` (gaps + severity).

## The central lesson: split the red suite by *whose bug it is*

A red suite is rarely one problem. Before proposing any fix, partition every failure
into **test-side** (the test encodes a wrong assumption; the engine is right) and
**engine-side** (a real spec violation). These need opposite fixes, and a
"make the tests green" reflex applied to the wrong bucket buries a genuine defect.

These failure shapes can occur independently:

- A fictional shared fixture may set the wrong status for several tests; check and isolate that assumption.
- A stock transfer may lose one unit: verify conservation before and after the operation.

Then say which failures are **independent** of the big one. The tests driven by a correct
harness that still fail are the cleanest evidence that the engine defect is real; say so
explicitly, because it is what stops the user filing both buckets as one work item.

**State which failure the engine defect would survive.** If a conservation assertion
exists but sits in a test that fails earlier for an unrelated reason, say that — it is
why the suite is blind to a game-breaking bug, and it names the exact place the blind
spot lives.

## Attributing a failure

Work from the failing assertion outward to the spec clause. Never from the assertion to
the implementation — a test and an implementation agreeing proves nothing, since both can
contradict the spec.

Two attribution traps that cost real time:

- A fictional validator may reject malformed input before reaching the intended business rule. Assert the distinct reason code and verify the fixture reaches the intended rule.
- **An early `return` can make a test vacuous** — and `if x != null:` guarding the only
  assertion is the same defect wearing a disguise. GUT flags these as *"risky/did not
  assert"*, and they are the tests most worth fixing, because each was written to guard
  a real guarantee (a privileged actor, a bypassed entry point). Check reachability
  across seeds before claiming it is vacuous, though — an early return that never fires
  on any seed tried is still a latent problem, not a live one.

Also check the **test name against the body**: a test named for one rule that asserts
another is a documentation defect in the suite and hides which rule is actually covered.

## Coverage-gap entries that work

For each gap: the spec quote or close paraphrase, what exists instead, what the code
actually does, probe evidence, and a **concrete sketch of the test that would catch it**.
The sketch is what makes the entry actionable rather than a complaint.

Mark each gap **defect** or **missing coverage** — the user triages these differently, and
a place where the engine behaves correctly but nothing would notice if it stopped is a
different kind of news from a live violation. Say which. Where a spec term has no
implementation at all (a named concept with no code), say whether that is *deliberate*
(spec is descriptive, not prescriptive) and note that it is **unrecorded** — the absence
being unremarked is itself the small finding.

## Probes

Use the Godot/GDScript recipe and the fixture discipline in `spec-conformance-audit.md`.
Two additions specific to this mode:

- **A prior analysis folder in the repo may claim the suite is green.** Re-run before
  repeating or contradicting it, and if it is not reproducible, say so plainly and note
  that you left the folder untouched. Its reasoning describes an earlier tree.
- **Print conservation numbers.** For a resource the spec says is created, returned, or
  preserved, print the total before and after each operation. One number localises a
  whole defect class.

## Re-validating after the tree moves

For follow-up validation, rerun probes and re-anchor citations against the current snapshot.

1. Equal failure counts can hide different tests. Compare names and list newly failing, newly passing and still failing tests.
2. Compare the present tree with a saved snapshot, not merely HEAD. Timestamps are hints, not proof.
3. **Every `file:line` citation rots.** Re-anchor each one against the current tree with
   a fresh grep per anchor, then update the documents. A defect that is still real but
   cited at the wrong line reads as a defect that was fixed.
4. **A defect surviving untouched may simply have shifted lines.** Confirm the *code* is
   unchanged (`sed -n` the defect site) before reporting it as still open — and equally,
   do not report it as fixed just because a probe's output changed. The probes are the
   evidence; the diff is only a hint about where to look.

State the outcome as a **re-validation verdict**, not a fresh report: which findings
hold, which are fixed, which are new, and which citations moved. If nothing changed,
say that in one line — it is a useful result, and re-deriving the whole analysis to
reach it wastes the run.

## Harness traps when writing probes for this mode

- GDScript inference from an untyped list element may fail; annotate the result explicitly.
- **Check every probe function name against its definition before running.** A single
  mismatched name is a parse error for the *whole* script, so one typo silently voids
  every other section's evidence in that file.
- **Godot probes can generate `.uid` siblings.** Use an approved scratch checkout for probes and generated sidecars unless the user specifically authorizes those artifacts in the deliverable. Verify the review tree remains unchanged.
- **A parse that returns zero rows is a broken path, not a clean result.** Shell path
  separators and quoting differ between the terminal and a code-execution kernel; a
  `cat` that silently reads nothing makes every downstream set-comparison vacuously
  empty and reports "no failures, no change". Assert the file was actually read (row
  count or byte count) before believing an empty diff, and cross-check against the
  per-script tallies the runner prints, which must sum to the headline total.

## Verifying the test suite itself against the rules/spec document

A distinct mode: the code under test is the **tests**. The user names a rules document as
the authority and asks to verify *all unit tests* against it, into a new analysis folder.

**The job is not the pass/fail count — it is the split of the red suite by whose bug it
is.** A red suite is rarely one problem, and the buckets need opposite fixes: partition
every failure into test-side (the test encodes a wrong assumption, the engine is right)
and engine-side (a real spec violation). A "make the tests green" reflex applied to the
wrong bucket buries a genuine defect, so say which bucket each failure falls in and which
failures are independent of the big one.

1. **Run the suite first, then attribute every failure by execution**, never by inference
   from the assertion text. Work from the failing assertion outward to the spec clause.
2. **Many failures the same way is one bad shared helper.** Thirteen tests failing on a
   phase assertion is one helper with a wrong assumption, not thirteen bugs. Prove it by
   writing the corrected helper in a probe: if the same seeds reach the expected state,
   the engine is right.
3. **Find the engine defect that one resource invariant reveals.** Print the resource
   total before and after the operation that should have preserved it — a card discarded
   where the spec says returned surfaces as unrelated-looking stalls plus one number that
   localises it.
4. **Inventory every test, not just the failures** — file, assertion, spec section,
   verdict — with `SHALLOW` (passes but proves less than its name) and `BLIND` (asserts
   nothing) as first-class verdicts.
5. **Check whether a passing test passes for the wrong reason.** A test submitting an
   illegal action may be refused by a phase guard before the rules are consulted; read the
   refusal *reason*, not the boolean. Same for `if x != null:` around the only assertion,
   which GUT flags as risky — and those guard real guarantees, so they are the tests most
   worth fixing.
6. **Check each test's name against its body**, and mark every gap **defect** vs
   **missing coverage** — the user triages those differently.

Ship `README.md`, `failing-tests.md`, `suite-inventory.md`, `coverage-gaps.md`, each gap
carrying a concrete sketch of the test that would catch it.

**When the user returns with "some updates were made, validate your findings":** re-run
every probe and re-anchor every `file:line`, then deliver a **re-validation verdict**
(findings that hold / fixed / new / citations that moved) rather than re-deriving the
analysis. Diff failing test *names*, not counts — identical totals can hide a different
set of failures — and establish what actually moved with file mtimes, because a branch's
uncommitted diff against HEAD is usually pre-existing work, not a response to your report.

Worked procedure, attribution traps, the re-validation round, and the gap-entry shape are
in `references/test-suite-rules-verification.md`.
