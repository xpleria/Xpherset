# Regression-test fixtures and placement

classification: [ATTN-PUBLIC]

Depth for the source-fix regression rule. A review that schedules a regression test for a real fix has done the hard part;
the fixtures are where the test then quietly stops asserting anything.

## Inputs that collapse by identity

An invented identity-keyed loader can reuse an existing object when given different paths. Whether reuse occurs depends on the API and load context; verify those before applying this example to .NET. A test of path selection should assert the paths attempted, or use genuinely distinct fixture identities where needed.

## Each test must fail for its own reason

Demonstrating a test failing against the reverted fix is the proof it is a regression test, and the
demonstration itself has a failure mode: **one defect can mask another.** A test written to pin bug
1 may sit in a fixture layout where bug 2's early return fires first, so the code never reaches the
line bug 1 breaks — the test then passes against buggy code, for the wrong reason. Reverting both
fixes and seeing a green test is the tell.

So when one commit fixed several defects, give each its own test **and** its own fixture layout, and
require that reverting any single fix turns red the test that claims it. Build the layout so the
defects cannot mask each other, then rerun each red/green check.

Perform revert comparisons in a clean disposable checkout: demonstrate red and green, then compare the restored file directly with the intended fixed revision.

## Where fixtures live

Fixtures — both projects and data — belong under the **test tree**, never beside human-facing samples.
Two reasons, and the first is not tidiness:

- **A fixture is allowed to be wrong on purpose.** Migrating away from a legacy store needs a store in
  the legacy shape; testing failure isolation needs an input that fails to load. Sitting among
  examples, deliberately-stale data reads as a bug someone will "fix" — and the fix destroys the
  migration test's premise. A fixture may be intentionally stale; a sample may not.
- **A build that must stay green for readers cannot host a deliberately broken input.**

Being built by CI is *not* the reason to house fixtures with the samples: fixtures should still be
built — referenced from the test project, or part of the solution — so they cannot rot, but as test
content. If a fixture must be stale, say so in the fixture.

## Serializing tests that mutate shared state

A test that mutates process-wide static state — the giveaway is a reset hook plus settable paths or
roots — will race any other test class touching the same static. Test frameworks parallelize by default
at the class or collection level, so this flakes intermittently and looks like anything but the cause.

- Put every class touching that static state in **one shared parallelization collection**, and record
  it in the plan as the documented home for such tests until the refactor removes the static.
- A reset hook is what makes the test writable *today* (so it can land in the first scheduled commit
  rather than waiting for a refactor); the shared collection is what keeps it honest meanwhile. Use
  both — the hook for writability, the collection for isolation.
- Prefer an injectable seam as the target state, and say so, or the reset hook becomes permanent
  infrastructure nobody removes.

## What the plan must say about CI

- **A samples tree the pipeline does not build rots.** Require the job to build the **solution** — so
  every project the solution lists is covered — rather than a hand-picked project list, and require a
  broken sample to fail the build.
- **Building is not analysing.** A tree outside the shared props/analyzer umbrella, with its own target
  framework and no warnings-as-errors, builds green while carrying the warnings a gate would reject.
  Put the samples under the same umbrella as the shipping code, or the coverage claim is hollow.
- **A build gate must not publish.** A pack-on-build property turns every release build into a
  packaging step, plus whatever post-pack copy targets follow it; move packaging to an explicit pack
  step so the gate stays a gate.
- **Decide what is packable explicitly.** A solution-level pack emits a package for every packable
  project, so sample and example projects produce shipping-looking artefacts nobody intended to
  publish. Mark them `IsPackable=false` and check the emitted file list against the shipping set.
- **Empty solution folders and planned-but-absent projects are a decision**, not a detail: add the
  project or drop the folder, and record which.
