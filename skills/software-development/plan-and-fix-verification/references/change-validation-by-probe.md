# Validating a change by runtime probe

classification: [ATTN-PUBLIC]

Reading code tells you what a method *looks* like it does. Only running it tells you what
it *does*. When you are auditing someone else's change, a defect you inferred from reading
is a hypothesis; a defect a throwaway test reproduced is a finding. Report the difference
honestly — never launder an inference as a verified result.

## The probe loop

1. **Record the baseline**, including full status, staged and unstaged diffs, and untracked files. State each claim as an assertion; for example, a filtered export omits a fixture record.
2. **Put the probe where it compiles against the real types and DI — usually the project's
   existing test project**, named so it is obviously disposable (`ZzProbeTests.cs`). When
   the claim is behavioural (a deadlock, a silent drop) and the working tree must be left
   untouched, an **out-of-repo console app that `ProjectReference`s the library** is the
   better host: same real types and container, never pollutes `git status`, and can race a
   hang against a timeout without involving the test runner. Either way, delete it and prove
   the tree is clean when you are done.
3. **Run only that test**, filtered, and read the actual failure output rather than the
   pass/fail line:

```bash
dotnet test test/<Proj>.csproj -f net10.0 --nologo --filter "FullyQualifiedName~ZzProbeTests"
```

   The exception type and stack trace are the evidence. `NotSupportedException: Collection
   is read-only` with a frame pointing into the library is a reportable finding; "this
   looks wrong" is not.
4. **After the fix, re-run the probe: red→green is the proof.** Keep both outputs, then
   delete the throwaway probe, add a permanent regression test, and prove the tree is clean
   (see pitfall below).

## Proving a guardrail bites

Configuration that claims enforcement is not enforcement. To verify a lint/analyzer rule
is live, deliberately violate it, confirm the build fails, then restore:

```bash
cp src/<File>.cs "$TMPDIR/backup"          # back up OUTSIDE the repo
# remove one .ConfigureAwait(false)
dotnet build <proj> -c Release -v q --nologo 2>&1 | grep -iE "CA[0-9]+|error"
cp "$TMPDIR/backup" src/<File>.cs          # always restore
```

A multi-targeted solution reports the diagnostic once per TFM — that repetition is
confirmation the rule is enforced across the whole matrix, not duplicated noise.

## Pitfalls

- **Back up probe-modified files outside the repo** (`$TMPDIR`, a system temp dir). A
  stray `.bak` inside the working tree shows up in `git status` and pollutes the baseline
  you promised to preserve.
- **Always restore after a deliberate violation**, and re-run the build to confirm you
  returned to a clean state. A half-restored probe leaves the audit reporting a defect you
  created.
- **Prove the cleanup.** Compare the complete before-and-after receipt, including status, diffs, and untracked files, before reporting.
- **Compile errors in a probe are not findings.** A probe that fails to build tells you
  about your probe — wrong constructor overload, an extension-method name collision
  shadowing `IEnumerable.Remove`, a DI container with no parameterless ctor. Read the
  `error CS####` lines, fix the probe, and only then interpret the result. Reporting a
  build error from your own throwaway test as a library defect is the worst outcome here.
- **An unexpectedly passing probe needs investigation.** Verify it exercised the target path and its fixture and assertions are valid before ruling the claim out.
- **Time-box deadlock probes.** A hang proves nothing if it hangs forever. Race the
  operation against a timeout and assert which task won:

```csharp
var completed = await Task.WhenAny(nested, Task.Delay(TimeSpan.FromSeconds(5)));
completed.ShouldBe(nested, "Nested call deadlocked.");
```

  A real deadlock shows up as the timeout winning, deterministically, in seconds.
- **Prefer `git show HEAD:<path>` over memory for "was this pre-existing?"** It is one
  command and it settles whether you are reporting a regression the change introduced or a
  defect it merely inherited — which changes the severity and the fix entirely.
- **One probe per claim.** Bundling assertions makes a failure ambiguous about which claim
  broke, and you end up re-running to isolate it anyway.

## Validating a migration or refactor diff

When the deliverable is *someone else's finished change* — usually uncommitted on a
feature branch — the job is to judge it and report, not to fix or commit it. Say so up
front and keep the working tree exactly as you found it. (If the user instead asks you to
*fix* the findings, that is a different mode — see "Fixing a reviewer's defect list" below.)

**1. Establish a baseline.** Save the complete status, staged and unstaged diffs, and untracked-file inventory before the review; compare the full receipt afterward. Run write-requiring probes in a disposable checkout.

**2. Prove the build and tests actually pass.** A green build is the first finding, not
the last. Run them before forming any opinion — on multi-targeted solutions, expect one
result line per TFM, and confirm every one passed rather than reading the last line.

**3. Never trust an audit or status document already sitting in the repo.** A prior
reviewer's markdown goes stale the moment the code moves on, and it is written in exactly
the confident register you are about to write in. Check each of its claims against the
source before repeating or contradicting it; expect some to be flatly false, and say
plainly in your report which ones, so the user stops trusting that file.

**4. Separate the mechanical sweep from the semantic hunt.** Mechanical checks —
blocking-call greps, analyzer configuration, naming/signature consistency — are cheap and
should be exhaustive. Semantic regressions are where the value is, and they come from
asking what the rewrite *changed about behaviour* rather than whether it compiles.

**5. Prove every defect you intend to report.** See `references/change-validation-by-probe.md`.
A defect you inferred from reading is a hypothesis; a defect a throwaway test reproduced
is a finding. Anything you cannot reproduce, report as suspicion with the reasoning shown
so the user can judge it.

**6. Check the guardrails actually bite.** Deliberately violate an analyzer rule only in an authorized disposable checkout. Confirm the expected failure and verify the tracked tree remains untouched. Check suppression justifications separately.

**7. Close by naming the coverage gap, not just the bugs.** Ask which of the changed
subsystems have zero direct tests. Defects cluster exactly there, and that framing is what
turns a list of bugs into a prioritized recommendation.
