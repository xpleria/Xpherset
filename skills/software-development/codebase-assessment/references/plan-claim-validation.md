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
