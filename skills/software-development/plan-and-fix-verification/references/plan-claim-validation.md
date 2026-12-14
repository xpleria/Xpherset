# Re-executing a phase plan's gate rows

classification: [ATTN-PUBLIC]

For a plan/progress-doc pair that claims a phase is complete, record the complete current status and staged and unstaged diffs. Compare claims with the relevant commit range and inspect changed files; an absent path alone does not prove a behavior or constructor is unchanged. Use a disposable checkout for write-requiring probes.

## 1. Prepare safely

Use a disposable checkout for probes that write. Discover and preview build-output directories; remove only verified output paths with approval. Never bypass a deletion guard.

## 2. Build / test / pack rows

Run the project's documented build, test and pack commands in the appropriate configuration. Derive example target frameworks and package locations from the actual build. After packing, count the declared artifacts, including `.snupkg` when applicable, and check formats against the declared configuration.

## 3. Revert-to-prove (for "tests were shown failing against the old logic")

Use a disposable checkout and retain a quoted scratch backup variable pointing to a file in an existing scratch directory. Restore reliably even if a test is interrupted, and compare the full before-and-after diff. Verify that regression tests fail on old logic while unrelated control tests still pass.

## 4. Resolved versions, from the assets file

Discover `project.assets.json` files from the actual project graph after restore. Read each target's resolved dependencies and compare them with the declared per-target pins.

## 5. Import casing (Linux CI only, invisible locally)

```bash
git ls-files | grep -i 'directory'     # the index decides what CI checks out
```

The name must be exactly `Directory.Build.props` / `Directory.Build.targets` /
`Directory.Packages.props`. On a case-insensitive filesystem an in-place edit preserves the tracked
lowercase name, and MSBuild on Linux then walks past it to the ancestor file.

Check MSBuild import traces for the actual imported file, or reproduce in a case-sensitive disposable checkout.

## Auditing a whole multi-phase modernization branch into `agent-docs`

Use this when the ask is a complete modernization audit with findings written incrementally into a repository-local audit folder. This differs from a one-commit diff review: the scope is the entire branch against its phase plans, progress records, runtime source, test suite, packaging, and CI.

1. **Take a repository receipt before reading status docs.** Record branch, HEAD, porcelain status, upstream tracking branch, available remote default branch, and commit counts/ancestry against the actual target. Never assume the target is named `main`; if only `master` is present, state that comparison explicitly. Keep existing user changes intact.
2. **Create the audit index and core artifacts immediately.** Under the requested `agent-docs/<audit-folder>/`, make a README, append-only findings file, phase coverage matrix, and command/snapshot log. Mark scope and verdict as in progress; do not wait until the end to reconstruct findings. If the tree began clean, distinguish the audit's own documented writes from source/config changes in the final receipt.
3. **Treat phase plans and progress files as hypotheses.** Verify each gate and implementation claim against HEAD, the source, generated outputs, and a fresh run. Record doc drift separately from defects, and say plainly when an earlier progress claim is not reproducible.
4. **Run the real gate before semantic review.** Rebuild Release with the repository's documented clean procedure; execute tests for every TFM and inspect per-TFM counts/results. If the standard test command fails before discovery, classify that as a test/CI integration failure, not a red test suite. A direct test executable can establish that tests run, but it does not prove the checked-in CI command, coverage collection, or pipeline artifacts work. Inspect and, where feasible, execute the exact pipeline invocation before declaring CI green.
5. **Walk phase coverage in dependency order**, then perform cross-cutting sweeps for package/version resolution, analyzer exemptions, release/publish conditions, and untested changed subsystems. Keep **Verified**, **Read**, and **Unverified** claims distinct; a build pass is not proof of runtime behavior or test coverage.
6. **Append findings as they are proven.** Give each finding a stable ID, severity, exact file/line, impact, evidence/reproduction, and next action. Do not promote a source-reading suspicion as a verified defect; label it as a risk or open verification item.
7. **Close only after rechecking the receipt and artifact set.** Verify the source tree was not changed during a review-only audit, run `git diff --check`, and report the remaining unverified scope. Do not call an audit complete or merge-ready while a project-declared required pipeline gate is known to fail or a major phase remains unchecked. If CI is not properly set up or the owner says CI success is not a current requirement, report pipeline status as unverified/deferred rather than treating it as a blocker; distinguish local build/test evidence from CI evidence, and never claim CI green without a successful run.

For Microsoft.Testing.Platform projects, confirm the installed SDK's `dotnet test` integration mode from a real invocation and the project/pipeline configuration. Do not infer it from a successful build, a direct test-app run, a prior progress document, or the presence of a coverage package.

## Validating a claimed-complete phase against its plan

Treat the project’s plan and status log as hypotheses. Verify each claimed gate against current evidence.

1. **Re-run the gate on current HEAD in a disposable checkout.** Confirm the named commits exist and remove only confirmed generated outputs from the reviewed build graph before rebuilding.
2. **Validate regression claims in a disposable checkout.** Revert the fix only there, run the focused tests, and verify regression tests fail while controls pass. Use cleanup that runs on interruption; never alter the user’s working tree.
3. **"No behaviour change" is checked with a diff range, and the hunk decides.**
   `git diff <first-phase-commit>~1..<last-commit> -- <src dir>`: files the log calls untouched show
   no hunk at all (that is the cheap proof for "still static" / "ctor unchanged" claims), and a
   file that *does* show a large diff is usually parameter threading for a new seam rather than a
   behaviour change — read the hunk before believing either direction.
4. **Ask the generated assets, not the source file, what a pin resolved to.** The props file states
   intent; `obj/project.assets.json` under `targets.<tfm>` states the outcome. Inspect freshly generated assets in the disposable checkout.
5. **Count the artifacts the document claims.** Compare actual package counts and symbol formats against the declared inventory.
6. **Keep three lists separate in the report:** gate rows (row → command → result), defects, and doc
   drift. The user wants the verdict per item with the verifying command, not a replay of the run.
7. **Check deleted tracking documents.** Review unresolved entries in their prior revision and search for live pointers before accepting their removal.

Command recipes — clean-tree gate re-run, the revert-to-prove loop, the assets probe, and the
import-casing check — are in `references/plan-claim-validation.md`.
