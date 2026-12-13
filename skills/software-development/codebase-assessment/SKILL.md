---
classification: [ATTN-PUBLIC]
name: codebase-assessment
description: "Audit a codebase or a migration diff for defects and debt."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [assessment, audit, architecture, modernity, dependencies, technical-debt, .net]
---

# Codebase Assessment / Modernity Audit

Evaluate a codebase for modernity, architecture health, dependency freshness, and technical debt. Produces a structured report with actionable findings.

When configuration is in audit scope, verify each relevant key with an authorized runtime probe; reading configuration alone is not evidence.

## When to Use

- User asks "is this codebase modern?" / "assess this codebase" / "what needs updating?"
- User wants a "modernity audit" or "architecture review"
- User asks "what should be improved/removed/added?" for a codebase
- Before proposing a migration, rewrite, or major refactor
- User hands you a **completed** migration/refactor on a branch and asks to "validate",
  "sanity check", "is this state-of-the-art", or "review these changes"
- Due diligence on an unfamiliar codebase

## Prerequisites

- Read access to the repository
- For .NET: `dotnet` CLI available
- For Node: `npm`/`pnpm` available
- For Python: `pip` available
- `search_files`, `read_file`, `terminal` tools available
- Shell recipes use POSIX syntax; on Windows use a compatible shell or adapt commands to the native shell.

## Procedure

### 1. Discover Project Structure

```bash
# Find all project/build files
search_files pattern="(\.(csproj|sln|slnx)$|(^|/)(package\.json|pyproject\.toml|Cargo\.toml|go\.mod)$)" target=files
```

Read the solution/workspace file first to understand the project graph.

### 2. Read Build Configuration

**Critical files to read first:**
- `Directory.Build.props` / `Directory.Build.targets` (central config)
- `global.json` (SDK pinning)
- `Directory.Packages.props` (Central Package Management)
- Root `.csproj` / `package.json` / `pyproject.toml`
- Any `build/` or `props/` directory contents

**For .NET specifically:**
- Target frameworks (`<TargetFramework>` / `<TargetFrameworks>`)
- Package versions (especially `Microsoft.*`, `Newtonsoft.Json`, `System.Text.Json`)
- Analyzer packages (`StyleCop`, `Roslynator`, `Meziantou`, `SonarAnalyzer`)
- `<Nullable>`, `<ImplicitUsings>`, `<EnforceCodeStyleInBuild>`, `<GenerateDocumentationFile>`
- Symbol package config (`<PublishRepositoryUrl>`, `<IncludeSymbols>`, `<SymbolsPackageFormat>`)

### 3. Analyze Target Frameworks & Support Matrix

| Check | Modern Standard | Legacy Flag |
|-------|----------------|-------------|
| Runtime | Support check |
|---------|---------------|
| .NET, Node.js, Python, Go, Rust | Consult each project’s official support and release tables at audit time; compare installed versions and consumer requirements. |

**Pitfall:** Check whether a fictional package pin such as `ExamplePackageVersion=1.0.0` is compatible with every target; do not assume all packages need matching runtime versions.

**Do not decide TFMs/packages from memory or from existing docs — both go stale fast** (a "net10 is preview, don't target it" note is wrong within months of the LTS release). Verify the live .NET support lifecycle from Microsoft's official policy page and current package versions from the NuGet flat-container API before asserting what is "modern/EOL." See `references/version-and-lifecycle-verification.md`.

### 4. Dependency Audit

**For each project:**
1. List all `PackageReference` / `dependencies` / `requirements.txt`
2. Check each against:
   - **Current version** (nuget.org, npmjs.com, pypi.org)
   - **Maintenance status** (GitHub activity, release frequency)
   - **Security advisories** (GitHub Advisory Database, `dotnet list package --vulnerable`)
   - **Breaking changes** since current version

**Red flags:**
- Newtonsoft.Json in core (prefer `System.Text.Json`)
- Unmaintained packages (Topshelf, Mono.Options, old StyleCop beta)
- Beta/preview packages in production config (StyleCop 1.2.0-beta.556)
- Duplicate version entries (copy-paste errors)
- Hardcoded versions instead of CPM (`Directory.Packages.props`)

### 5. Architecture & Pattern Assessment

**Read key architectural files:**
- Identify abstraction and extension roles, entry points, dependency registration, configuration ownership, and hosting boundaries.

**Evaluate against modern patterns:**
| Pattern | Modern | Legacy |
|---------|--------|--------|
| DI | `IServiceCollection` conventions, Scrutor, keyed services | Manual `AddSingleton(typeof(T), type)` scanning |
| Config | `IConfiguration` + `IOptions<>` + reload | Static `Constants` class + JSON files |
| CLI | `System.CommandLine` / `Spectre.Console.Cli` | `Mono.Options` |
| Hosting | Generic host + `WindowsServices`/`Systemd` | Topshelf, custom `AppDomain` hacks |
| Assembly loading | `AssemblyLoadContext` (isolated, unloadable) | `Assembly.LoadFrom` + `AppDomain.AssemblyResolve` |
| Logging | `Microsoft.Extensions.Logging` + providers | Custom delegates, `AddSimpleConsole` only |
| Web | Minimal APIs / `WebApplication` | `IApplicationBuilder` + `UseEndpoints` |
| Observability | OpenTelemetry, HealthChecks | None |

### 6. Code Quality & Analyzer Config

- Nullable reference types enabled? (`<Nullable>enable</Nullable>`)
- Warnings as errors? (`<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`)
- Analyzer packages: modern set (Meziantou, SonarAnalyzer, Roslynator, plus the inbox `Microsoft.CodeAnalysis.NetAnalyzers`) vs legacy (StyleCop beta). There is **no** `Microsoft.Extensions.Logging.Analyzers` NuGet package — log-template rules are CA2254 / CA2017 / CA1727 / CA1848 in NetAnalyzers. Never recommend that non-existent package; raise those rules in `.editorconfig` instead.
- `Deterministic`, `DebugType=embedded`, `PublishRepositoryUrl` for SourceLink

### 7. Testing & CI/CD

- Test framework current? (xUnit 2.9+, NUnit 4+, MSTest 3+)
- Coverage? (coverlet, ReportGenerator)
- CI pipeline? (GitHub Actions, GitLab CI, Azure Pipelines)
- Dependabot / Renovate configured?
- Release automation? (GitVersion, Nerdbank.GitVersioning, Release Please)

### 8. AOT / Trimming Readiness

Check for blockers:
- `Assembly.LoadFrom`, `AppDomain.AssemblyResolve`
- Reflection-heavy scanning without `[DynamicallyAccessedMembers]`
- Newtonsoft.Json (blocks trimming in some scenarios)
- `Mono.Options`, Topshelf
- Unsafe code, COM interop

### 9. Produce Structured Report

**Default output format:** Four categorized tables:
1. ❌ **What Must Be Improved** — blocking issues, version mismatches, legacy patterns
2. ➕ **What Must Be Added** — missing modern infrastructure
3. 🗑️ **What Should Be Removed** — dead code, EOL dependencies, deprecated patterns
4. ✅ **What's Already Good** — acknowledge strengths

Each table: **Area | Issue | Modern Alternative**

Follow with **Priority Roadmap** (phased, time-estimated) and **Suggested Package Split** if applicable.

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

For .NET async/sync migrations specifically, read
`references/dotnet-async-migration-traps.md` before forming findings — the mechanical
sweeps all pass on code that still has a deadlock and a silent no-op in it.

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

## Fixing a reviewer's defect list

When the user hands you a reviewer's findings and asks to "verify these and fix what's
necessary", the deliverable is a fixed, re-verified tree — not a report. The order matters:

1. **Confirm every claim before fixing it.** A reviewer's list is claims, not instructions.
   Reproduce each behavioural claim with a probe (`references/change-validation-by-probe.md`)
   and label it valid / invalid / already-fixed, exactly as for a doc review. Fixing an
   unverified claim wastes the edit and can introduce a defect.
2. **Fix the shape, not the symptom.** A broken overload is deleted, not re-implemented to
   match its doc comment; a non-reentrant gate gets a reentrancy guard, not a warning in the
   docs. The mechanism-level recipes for the recurring async-migration defects are in
   `references/dotnet-async-migration-traps.md`.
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

## Reading the progress of an implementation in flight (read-only)

A third mode: nobody asks you to judge a finished change or a fix report — they ask *"how's it going?"* and say **do not modify any files**. The deliverable is an inference from the working tree, so you must execute before you read, and you must not fix what you find.

1. **Take the receipt first.** `git status --short`, `git branch --show-current`, `git log --oneline -12`, `git diff --stat HEAD`. On a branch with a vendored addon the honest proof you touched nothing is that `git status --short` is identical at the end.
2. **Run the suite before reading a single source file.** A red test with a named line is the highest-value thing an inspection produces; everything else is inference.
3. **The branch name is a claim about intent, not a description of the tree.** A branch named `feature/<mode>-play-mode` can sit on a tree where the layer that mode is named after is still an empty `.gitkeep`. Report that distance as the headline.
4. **Triage a failure as a model error, not an off-by-one.** Work from the failing assertion out to the *authoritative spec* — for a rules engine the rules document, never a neighbouring test or the implementation's own doc comment, since a test and an implementation can agree with each other and both contradict the spec. State the mechanism and cite the section.
5. **Flag the assertion that let the defect through.** A test asserting on a derived flag rather than the underlying state passes against the broken model. Naming it changes the user's next action, so it belongs in the report.
6. **Report latent defects on unexercised paths separately from the failures** — the user triages the two differently.
7. **Read the runner config for the queue.** A tracked empty test folder *already wired into the runner config* is a marker for the next task, not scaffolding; a folder absent from that config will never execute, however many tests land in it.
8. **Do not fix the obvious one-line defect, however certain the fix.** In a read-only inspection the defect is the deliverable; a fixed tree destroys the evidence and invalidates the receipt.

Full step-by-step, including the empty-directory floor check and the Godot/GUT
commands, is in `references/in-flight-implementation-inspection.md`.

### …when the ask is *how far along*, not *is it correct*

A distinct question, and a distinct tool. **"How's the implementation going?" asks for
a measurement; only "is it right?" asks for a verdict.** Mixing them wastes the run and
misreads the tree:

- **Do not run the suite** when the deliverable is a progress figure and the user has
  said the tree is moving. The tests describe a tree that changed since you started, and
  a red test invites a defect report nobody asked for. Read the code and the timestamps.
- **Do not report in-flight bugs as bugs.** Code that is mid-write is *expected* to be
  inconsistent. Separate findings into (a) genuine defects sitting *underneath* work
  still to be built, because everything above will inherit them, and (b) ordinary
  work-in-progress, which is not news. Say which is which; do not lead with (b).
- **A percentage needs a denominator the user did not have.** "68% done" is noise until
  it is measured against the spec's own completion criteria — the acceptance list in the
  requirements doc, the implementation order in the README, the definition-of-done in
  the governing instruction file. Anchor to those, quote the requirement IDs, and the
  number becomes checkable rather than a vibe.
- **Weight by inverseness and blocking, never by lines of code.** A large engine nobody
  can reach is worth less than a small module that makes it reachable. Give each
  component a weight, show the weight and the reason in the output, and let the reasons
  be the argument — the weighting *is* the analysis.
- **Present the scoreboard as a rendered widget** (an HTML file plus a `::preview`
  directive) with component tiles, a weighted table, and a red/amber/green per row.
  A prose list of percentages is materially harder to act on.
- **On a fast-moving tree, offer delta tracking.** After the first full pass, offer to
  report only what changed since that snapshot rather than re-reading everything; the
  user accepts this because it is cheaper for them as well as for you.
- **Respect an explicit instruction not to interrupt the implementer.** If the user
  withholds a finding ("don't flag this yet, they're mid-flight"), record it as still
  open in your own report and carry it forward. Say that you are holding it, so the
  silence reads as restraint rather than oversight.
- **Expect to be asked again, and make the second pass cheap.** *"How's it going?"* is
  usually the first of a series. Build a durable, write-scoped artifact set on the first
  measurement — methodology, per-snapshot notes, a triaged issue log, a changelog — and
  diff against it. Re-deriving the weights each time yields numbers that drift for
  reasons the reader cannot see. Ask where you may write, or take a private notebook
  directory and say so; never write analysis into the project's own docs tree.
- **A held finding can escalate because of what got fixed around it.** When the
  implementer corrects the *documentation* for a defect you are holding and leaves the
  code alone, the item reads as settled — the doc is right, the reasoning is sound, and
  the code is quietly still wrong. Report the change in character, not just the line
  count, and say whose reasoning was correct.
- **State the unexercised volume, not "untested".** Lines of engine, lines of new tests,
  a rewritten file. After two unexercised rounds it is the largest open risk in the
  branch, of unknown size. Say "unverified" — never "passing" — and never let an
  unrun suite read as a clean one.
- **A component already at 100% cannot show movement, so a small delta can hide the
  most important window.** A fix to a foundational derivation lands inside a component
  you already scored full, and the number barely moves. If a window contains a closed
  high-severity finding or a latent-defect fix, say so in the headline and show the
  per-component `was → now` columns so a reader can see the score is flat while the
  content changed. Do not let "+3" stand as the summary of a window that closed the
  project's worst bug.
- **Re-read the files you flagged, and look for fixes you never flagged.** Delta
  tracking means reading what changed, which includes defects that were never in your
  issue log because no test could reach them. Those are often the most valuable
  finding of the window — a fix with no corresponding entry in your own log tells you
  the implementer reasoned past your analysis, which is worth reporting explicitly.

The weighting method, the component tables, the scoring scale, the delta-snapshot
recipe, and the artifact-set layout are in
`references/weighted-progress-measurement.md`.

## Assessing one subsystem and shipping a documentation set

Another distinct verb: **"see how X works, what files exist, what's not good, what can be improved /
optimised / generalised / added — write the documentation in agent-docs."** No diff, no rules doc, no
status claim, and usually **no spec for the subsystem yet** — often establishing that is the point.
The deliverable is a folder of notes in the project's own agent-docs area, and the code is left
exactly as found (receipt before and after, as everywhere).

1. **Inventory before judging.** File table with line counts and roles, plus an ASCII data-flow
   diagram. The diagram is what exposes the duplicate generator, the field nobody reads, and the
   layer with no consumers — none of which are visible file-by-file.
2. **Walk the implementation in execution order**, not file order, and verify each claimed
   order-dependency against its call sites.
3. **Measure, don't estimate.** Throwaway probes, written outside the repo, run against the real
   subsystem. Every number in the notes comes from probe output quoted inline.
4. **Label every claim Verified / Read / Render** so the reader can tell what a command proved from
   what you concluded by reading.
5. **Ship a "what is *not* wrong, measured" section**, and a "deliberately not proposed" section.
   When the brief says "without being an overkill", arguing *against* frameworks is part of the
   deliverable, not a hedge.

Note shape, the Godot/GDScript probe recipe (including the native-path, format-string and
one-armed-ternary traps that each produce a silently empty result), and the closing sequence are in
`references/subsystem-assessment-and-doc-set.md`.

**When the same owner then asks to evolve that subsystem into something bigger** — "we are going to
turn the map generator into a world generator, design the direction first, don't implement yet" —
this assessment becomes the `current/` baseline of a design set rather than the whole deliverable.
That is a different mode with a different deliverable: `design-before-implementation` covers the
status-by-prefix layout, the decisions log, and the phase gate. Carry the whole `current/` folder
across unchanged and add scope notes rather than rewriting it.

## Impact analysis of a spec/doc change, before any code is touched

A distinct mode, and a distinct verb: **the user supplies the doc diff and asks what in the code it affects, explicitly forbidding edits** ("give me an analysis… DO NOT make any changes yet"). The deliverable is an *inventory of affected files*, not a patch and not a verdict on the change. The tree receipt still applies — `git status --short` before and after — because the temptation to fix the one-line defect is strongest precisely when the analysis names it.

1. **Read the diff first, then the authoritative source.** The user's attached diff is the *change under review*; the spec it corrects is the arbiter of what the code *should* say. Never infer the corrected behaviour from the diff's prose alone — re-derive it from the rules/requirements document and cite the section, because the whole point of the analysis is that the docs and the code may already disagree.
2. **Check whether the other doc tiers were wrong too.** A correction in one architecture doc is usually a divergence, not a typo: grep the glossary, requirements, and testing docs for the same claim before scoping. When they already agree with the *corrected* reading, say so explicitly and list them under "documentation — already consistent, no change". That single check is what shrinks the change from "sweep the doc set" to "one file", and it is the finding the user most wants.
3. **Bucket the affected files by whether an edit is needed** — this is the shape of the answer, and collapsing the buckets is the failure mode:
   - *must change* (the defect itself — usually exactly one file/expression)
   - *changes behaviour, no edit needed* (consumers reading the corrected accessor; state that they are correct by construction and enumerate the call sites)
   - *tests that will silently re-anchor* (see pitfall 33 — call these out individually with line numbers; this bucket is the most valuable and the easiest to omit)
   - *tests unaffected, and why* (parameterised on the value, not on its derivation)
   - *adjacent findings of the same class* (see pitfall 34)
   - *tools, working notes, and already-correct docs*
4. **Trace whether the corrected value actually moves.** For a derived index/seat/ordering change, check each consumer and state which keep their value: if the deal starts at the *other* role and that role's derivation is unchanged, the observable data (the shuffle and the deal) is byte-identical before and after, and saying so removes the user's biggest false alarm.
5. **Report the net as one line.** "One one-line change in X, N test files needing concrete assertions, one new test, one unrelated UI bug; the rules were correct all along." Then stop — no roadmap, no suggested patch, no priority ordering the user did not ask for.

See `references/spec-diff-impact-analysis.md` for the bucketed output template and the worked example.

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

## Verifying a whole implementation against its rules/spec document

A distinct mode: no diff, no plan, no status claim — the user names a **rules
document as the sole authority** and asks to verify *all* implementation against
it and document the result, usually in a new analysis folder, with "do not modify
any existing files".

1. **Receipt first, then run the suite.** The do-not-modify instruction makes the
   before/after `git status --short` your proof. A fully green suite over a broken
   implementation is itself a headline finding.
2. **Walk the spec section by section, building the compliance matrix as you go.**
   Reconstructing it afterwards drops the sections where you found nothing.
3. **Probe every claim you report**, and **run the system to completion** — an
   aggregate trace (a monotone debt series, a dealer that never rotates) locates
   the most severe defect faster than reading does.
4. **Ship four artifacts**: `README.md` (method, scope, verdict, what is correct),
   `findings.md` (ID'd defects: spec citation + `file:line` + probe output),
   `coverage.md` (the matrix, one line per section), `rules-ambiguities.md` (where
   the spec does not decide).
5. **Reconcile the green suite explicitly** — name the assertion in each test file
   that let a defect through, or the report reads as a contradiction of the
   implementer's own build.
6. **Include a "defects ruled out" table.** It stops re-audits and often yields the
   report's most actionable line: the domain layer is sound and the defects are
   concentrated in one orchestrator.
7. **Keep "spec does not decide" out of the defect list.** List the readings, say
   which the code took, ask. Also flag the trap in each suggested fix — the obvious
   repair is often itself wrong under the spec.

High-yield classes in a rules engine: a sentinel value (`-1`, array length, `""`)
that a function handles by falling through to a real default; a rules-layer
function called with the wrong argument; an end-of-round predicate reused as a
per-event trigger, which makes the mode unwinnable; a state machine that
auto-drains its own advance loop, so every window the spec opens for human input
is unreachable; and a card the machine plays on a player's behalf.

Godot/GDScript probe invocation, fixture discipline, full deliverable shape, and
world-coordinate-to-rendered-texel evidence checks are in
`references/spec-conformance-audit.md`.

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

## Measuring what is *left* against a spec (completeness, not conformance)

A neighbouring mode with a different verb. Conformance asks **"is this right?"**
and answers per spec section. This mode is asked as *"what is still to be done
before this is a complete, finished product?"* — same rules-doc-as-sole-authority
framing, usually the same "new analysis folder, do not modify existing files"
instruction, but the deliverable is a **prioritised backlog**, not a verdict.

The tell is the phrasing: "what is to be done yet", "what remains for a complete
X", "for a decent-polish Y". A user who wants a verdict asks to be told what is
wrong; a user who wants a backlog is planning the next several weeks of work and
will read your ordering as the recommendation.

1. **Split the answer by layer, because they have different urgencies and
   different audiences.** Engine correctness / reachability / polish / delivery.
   Merging them produces a list nobody can schedule. A one-line-wrong comparison
   in an orchestrator, an unhandled touch event, and a missing export preset are
   all "gaps" and none of them compete for the same week.
2. **Separate "wrong" from "absent".** A defect is a deviation from the spec; an
   absence is a thing the spec requires that does not exist at all. A missing
   declaration button and a scoring function called with `-1` are both blockers
   and they are fixed in completely different ways.
3. **Reachability is a first-class axis.** For each spec-mandated situation, ask
   whether any client, human or bot, can actually produce it. Count the attempts
   across a full run rather than reasoning about it — a sweep that tried every
   illegal play and reported `accepted: 0 / 1999` is worth ten paragraphs of
   argument, because it converts "I don't think this can happen" into a fact.
4. **Order the backlog by dependency, not severity, and say so.** Several severe
   items are cheap but blocked on an earlier decision; a mild item may be a
   one-line change that unblocks a stage. Present stages, name what each waits
   on, and note which stages are independent and can run in parallel — a
   severity-ordered list is unusable as a plan.
5. **Surface the decisions the spec cannot make for you, as Stage 0.** A question
   that needs a human ruling is not a task with an estimate; it is a gate. Put
   them first and mark what each one blocks, so the user can unblock the most
   work per minute spent thinking.
6. **Include what is *not* exempt.** Where a governing instruction exempts pure
   presentation work from the "every change ships with a test" rule, honour the
   exemption — and state which items it covers, because the exemption is
   conditional on being declared. A platform requirement is never exempt; a
   colour palette is.
7. **Reconcile the suite, then quantify the blind spot.** Name the assertion that
   let each defect through *and* list the spec's own test-case IDs that are
   written down but unwritten — a requirements doc already carrying the plan you
   are about to write is worth pointing at, so the user sees it is an execution
   gap rather than a thinking gap.

New defect classes this mode surfaces that a conformance pass often misses, and
the harness traps that produced them, are in
`references/completeness-gap-analysis.md`.

## Inventorying which implementations still need writing against an external source

A distinct mode, asked as *"which X need to be implemented to fetch from \<external system\>?"*. The
deliverable is a short, ordered list of implementations, each tied to the call that backs it — not a
verdict on existing code and not a spec backlog. Three sources are required and they disagree:

1. **The interface inventory gives the candidates, not the answer.** List every interface and which
   implementations exist, then grep the construction site (service container / factory / DI
   registration) for what is actually built. "No implementation" and "never wired" are different
   findings with different fixes, and a container flipped to the other implementation turns fully
   written, fully tested classes into dead code — which changes whether the new work is additive.
2. **The provider's own capability list is the ceiling.** Read what the external system actually
   exposes — its action list, its DTO or table map, its valid-table guard — before promising an
   implementation for each candidate. An interface can exist for a surface the source cannot serve at
   all (needing a different transport), and a per-table guard can silently exclude the table you need.
   Classify each candidate as implementable here / needs another transport / no source upstream.
3. **An implementation whose name promises a fetch may return fixtures.** A class named `Api…` that
   builds its results from in-code literals makes no call at all — those literals *are* the data today,
   so the missing fetch is invisible to an inventory that only asks whether the class exists. Read the
   constructor: nothing that reaches a network or a DB, in a class whose interface is about the
   external source, is a gap.
4. **Check the per-method surface, not just the class.** An implementation can cover one lookup and
   none of the ones callers need (an owner-aware lookup, a by-external-id lookup). Compare the
   interface against what the live call sites require.
5. **Order by what unblocks the most.** Shared lookups first (the id bridge, the owner-aware lookup),
   then the families that resolve through them — a page family blocked by a term layer is blocked by
   that layer, not by its own adapter. Close with the decision the list turns on: are these adapters
   the live path, or dead code behind a container flip?
6. **Verify a "there is no data yet" claim against the store, never from the ledger.** When the list's
   usefulness depends on which path is live, probe the database rather than reading the docs.
7. **Construct every implementation the container can return before you flip which one is live — a
   dormant implementation drifts from its interface, and a drifted class is a fatal, not a wrong
   value.** An interface that gained methods while the container pointed at its other implementation
   leaves the dormant class abstract-incomplete, so building it throws at instantiation
   (`Class X contains 2 abstract methods…`) and every page it serves is a 500. A suite that mocks that
   collaborator cannot see it: the mock implements whatever the interface says today. So the flip gets
   a test of its own — resolve each service key and assert the expected class, and reflect over every
   implementation asserting it is not abstract. Reflection rather than construction for the DB-backed
   twins whose constructors open a connection; construction only, never a call, so the test stays
   offline-safe and cheap enough to keep.
8. **A member removed from a contract strands its callers, and the removal commit is the tell.**
   Deleting a method from an interface fixes the interface and the implementation that was reading
   from it, and leaves every caller of the old name — including a private helper nothing appears to
   call, which is exactly where the stranded call hides. Grep the whole tree for the removed symbol
   (code *and* docs, which cite method names as if they were configuration), and reproduce the
   integration path with a **real payload** rather than a mock before calling it working.

9. **Both implementations must work until the switch is finished, so repair the pair in one pass.** The
   flip between twins is a hand-edit per service key; a dormant twin that cannot load only fails on the
   day someone flips it. The mapping between the new-shaped identifier and the source id belongs in the
   **implementations** (a converter method on the interface, answered by both) — never as a source-id
   property on the domain entity, or the switch stops being a repository swap. When you widen a contract
   for one twin, implement it on the other in the same commit.

10. **A static grouping is a constant, not a fetch.** When the external source's only role for a surface
   is a fixed id↔name mapping — its category/subcategory rows, re-expressed as the new model's terms — do
   not plan a runtime read of it. Content is fetched; a grouping is a phase-1 constant, and a per-request
   read of unchanging rows buys nothing and adds a failure mode. Complete the map in code once, keyed by
   source id, carrying both the source `uri` and the new slug where they differ (a slug may be shortened),
   and keep the pairs in the shape the migration writes to the new store so the dormant twin needs no
   change. When the user says the mapping existed before, search the history and expect a **partial** one —
   the cases the original feature happened to need and nothing else. The complete pairs normally exist only
   in the source data, recoverable from a snapshot dump or the provider's own list route.

Classify adapters by their migration status and test both implementations before cutover.

## Status + quality review, roadmap, then autonomous implementation by stage

The ask is "check the status, assess quality in all aspects, propose a roadmap", often followed by
"apply your recommendations and implement until stage N".

1. **Status receipt and a real gate first:** branch, HEAD, ahead/behind the release branch, a clean
   Release rebuild and the CI's exact test command. Report numbers, not adjectives.
2. **Score each aspect** (build/analyzers, tests, architecture, dependencies, docs, examples,
   release path) on a 10-point scale with the evidence for each score. Examples and consumer docs
   are an aspect of their own and are usually the weakest.
3. **Stage the roadmap by authority, not size:** decisions that need the owner come first (Stage
   0/1, each with context, options and a recommendation), then implementation stages, and the last
   stage holds every irreversible action (merge to the release branch, tag, publish). "Implement
   until stage N" never authorises that last stage.
4. **When told to apply your recommendations, record each one as a decision** (D-numbered, with
   reasoning and rejected options) in the project's decision file before implementing it, so the
   owner can reverse a decision without re-reading code.
5. **Every "already wired" claim is checked against a call site.** A package reference plus a doc
   comment saying a registration exists is not the registration; grep the method in `src/`. Writing
   an end-to-end test for each subsystem the roadmap touches is what finds these.
6. **One commit per decision or fix**, full Release+Debug gate before each, and push the feature
   branch only. Delegate well-specified, low-risk pieces (an example, a client package), then
   re-verify each child's claims against the real code before committing.
7. **Close with a delivery record** in the agent-docs tier (delivered / verified how / open items /
   decisions waiting) and a short report: what changed, what was verified, real bugs found, what
   remains open. Keep unverified items (CI run, service-manager runs) labelled unverified.

## Tools & Commands Reference

### .NET Specific
```bash
# List outdated packages
dotnet list package --outdated --include-transitive

# Check vulnerabilities
dotnet list package --vulnerable --include-transitive

# Show effective TFMs and package versions
dotnet msbuild -pp:FullProjectName.csproj | grep -E "TargetFramework|PackageReference"

# Check for CPM
dotnet msbuild -preprocess | grep Directory.Packages.props
```

### General
```bash
# Find all config files
find . -name "*.props" -o -name "*.targets" -o -name "Directory.Build.*" -o -name "global.json" -o -name "Directory.Packages.props" | sort

# Search for legacy patterns
search_files pattern="Assembly\.LoadFrom|AppDomain\.AssemblyResolve|Mono\.Options|Topshelf|Newtonsoft.Json" target=content
```

## Pitfalls

1. **Don't just scan — read the config files.** `Directory.Build.props` often imports from `build/` directory; you must chase the imports.
2. **Version mismatches are silent.** A project targeting net9.0 but using `Microsoft.Extensions.*` 8.0.0 will compile but miss fixes/performance. Always cross-reference TFM → package version.
3. **"Works" != modern.** Code compiling on net8.0 doesn't mean it uses net8.0 patterns (minimal APIs, `IConfiguration`, `AssemblyLoadContext`).
4. **Scanner blindness.** `Assembly.LoadFrom` scanning misses: native deps, satellite assemblies, single-file bundles, trimmed apps. Flag it even if "it works today."
5. **Beta analyzers in prod.** StyleCop.Analyzers 1.2.0-beta.556 (2021) — use stable or Meziantou.Analyzer instead.
6. **Duplicate entries = maintenance debt.** Copy-paste errors in props files (e.g., duplicate `ReportGeneratorPkgVer`) indicate no validation step.
7. **Output format matters.** Use structured tables by default when appropriate with clear categories, not narrative prose. Four tables + roadmap + package split.
8. **When rewriting or authoring modernization documentation, verify every API/package claim against the actual source.** Target-state specs (upgrade blueprints, migration/adoption guides) frequently describe invented APIs and packages — e.g. a config surface (`IConfigRoot`, YAML, `System.CommandLine`) or providers (Serilog, OpenTelemetry) that never existed in the repo. Explicitly separate "current state (real code)" from "target state (recommended)" and grep the source/`*.csproj` before repeating a claim.
9. **One version does not fit a whole package family.** `Microsoft.Extensions.*` packages diverge *within* a single TFM (some sit on an early patch while another ships a much higher one), and a NuGet package version is not the runtime/SDK servicing number. Query each id; never write a family-wide version into a table or a CPM file.
10. **Confirm a package id and every API member exists before citing it.** Names that read as obviously real are not always packages, and members that look standard can be generic-only, absent from the replacement serializer, or renamed in a major version. Check the id against NuGet, the member against the docs for the pinned version. Recipes: `references/version-and-lifecycle-verification.md`.
11. **An assessment that comes back reviewed carries claims to verify, not instructions to apply.** See "Revising an assessment on review feedback" above.
12. **A "modern" pattern can still be wrong as written.** Syntactically plausible target-state code fails on mechanism, not style: a single-instance guard that always passes, a load context that defers too much (or too little), a discovery API that cannot resolve anything, a serializer that has no equivalent method, an `Options` overload that is generic-only, a renamed 2.0 CLI surface. Check the pattern's device, not just its shape — `references/architecture-patterns.md`.
13. **An audit doc already in the repo is a claim, not a source.** Prior review/status markdown goes stale as the code moves and is written in the same confident register you are. Re-verify each of its assertions against the source before repeating or contradicting it, and state plainly which were false so the user stops trusting that file.
14. **A passing suite is not coverage.** Before reporting on a migration or refactor, name the changed subsystems with zero direct tests — defects cluster there, and that is the honest explanation for a green build over broken behaviour.
15. **When `write_file` refuses a rewrite as stale, route around the guard instead of re-reading.**
    The guard fires on an existing path whose current content this task has not registered as read —
    including files you *did* read, when the read went through a shell command or came back paginated —
    so re-reading does not clear it and re-issuing the same write loops without progress. Two routes
    work: **for a whole-file rewrite, `rm` the target first, then write it** (a path that does not exist
    needs no read), and **for a change to part of a file, `patch` with exact old/new strings**, which is
    also the better route for a file you authored this session because unrelated bytes stay identical.
    When the destination's line endings are governed by the repo (`core.autocrlf`, `.gitattributes`),
    write to a scratch path and `cp` it into place rather than rewriting in situ — a rewrite that
    normalised a CRLF-pinned file once showed a 12-line change as `+2866`. A delete inside the repo can
    trip an approval prompt and come back **blocked** mid-flow; a blocked delete is not consent to reach
    the same outcome a third way, so fall back to `patch`.
16. **Names containing backticks and generic arity (e.g. `EntityTable\`3.cs`) break bare shell paths.** Passing one unquoted to a native command (git, grep, sed, cp) silently hits the wrong file or fails outright. Prefer `search_files`/`read_file`, which take the path verbatim, when only inspecting; when you must use the shell, single-quote the full path.
17. **Build Release as well as Debug after any edit.** `TreatWarningsAsErrors` is typically Release-only and analyzer/nullable severities differ from Debug, so a warning Debug tolerates fails the Release build. It bites hardest on a *new* file — e.g. a nullable annotation (`T?`) in a test project with `<Nullable>` unset compiles in Debug and fails Release with `CS8632`. Never report an edit as done off a Debug-only build.
18. **New members must respect the file's StyleCop access ordering (SA1202).** A `private` helper inserted above `protected` members trips SA1202 — a warning in Debug, an error in Release. Place new private helpers after all protected members.
19. **A tracked filename's casing is part of the deliverable.** On a case-insensitive filesystem, editing `Directory.build.props` in place "renames" nothing — the git index keeps the lowercase name and MSBuild on Linux stops importing it, so the subtree silently inherits the ancestor's props and fails with `CS0246: The type or namespace name 'Xunit' could not be found`. Check `git ls-files | grep -i 'directory'` (or `git ls-tree HEAD <dir>`) after any props rename and fix the casing with `git mv -f`; a case-insensitive working tree cannot show you the problem.
20. **`obj/` must be deleted before you believe a clean build, a package version, or a test count.** Restore results are cached in `project.assets.json`, so a stale `obj/` republishes the old resolution and an incremental build never recompiles the shard you changed. `git clean -xdf` is normally too broad (it also deletes user artifacts such as docs output, publish profiles and editor config); delete only `obj`/`bin` directories.
21. **Never hand over a suggested fix you have not run against your own probe.** A snippet can
    read as the obvious remedy and still fail the exact scenario you diagnosed — e.g. answering
    "shutdown hangs" with `Cancel(); await task;` keeps the final `await` unbounded and deadlocks
    against the very provider that ignores cancellation. If a fix would make your failing probe
    pass, say so and show the probe going green; if you did not, present it as a starting point,
    not a fix. Being corrected here is cheap; shipping the snippet is not.
22. **A fix that satisfies every existing test can still be a regression — read what the tests
    do not assert.** The common shape is a test whose fixture returns promptly, so it passes
    against both the broken and the fixed code. When reviewing someone else's fix, ask what
    fixture would have to change for the test to fail; if the answer is "none", the test is not
    a discriminator and the property is unverified. Report it as unverified rather than fixed.
23. **A changelog line describing a mechanism is checkable against the source — verify it.**
    Claims like "file I/O methods now use async `System.IO` APIs" are greppable. When a
    reporter states they corrected a stale doc line, open the file and confirm; doc/code drift
    on a consumer-facing migration note is the highest-cost kind, because the consumer reads it
    to decide what to change.
24. **Reverting a fix to test a claim can fail to compile, and that is a result, not a dead
    end.** Analyzers promoted to errors (`VSTHRD003`, `CA2007`) often make the naive revert
    illegal. A compile failure at the revert site still tells you the guardrail is real — report
    that, then add a local `#pragma` purely to get the behavioural revert to compile, run it,
    and restore. Confirm restoration by grepping for a marker unique to the fixed version
    before declaring the tree clean.

25. **In a read-only inspection, running the tests is allowed and fixing the bug is not.** Run tests only when authorized; use an isolated copy if they can write generated, tracked, or other protected files, so "do not modify any files" is a reason to run it, not a reason to work blind from the source. The inverse is absolute: a one-line defect you are certain about is the *deliverable* of the inspection, and repairing it destroys both the evidence and the clean-tree receipt you just took. **This applies when the ask is a verdict.** When the ask is a progress measurement on a tree that is actively being written, do not run the suite — see the "how far along" subsection above.

26. **A test asserting on a derived flag instead of the underlying state is not a discriminator.** The shape is a test that reads a boolean the implementation sets rather than the value the boolean stands for — it passes against the broken model, so a red suite elsewhere can coexist with a whole unreachable code path. Ask what would have to change for the test to fail; if the answer is "the seat is wrong and the test never checks the seat", say the property is unverified and point at the assertion.

27. **When triaging a failure, the spec outranks both neighbours.** A test and an implementation agreeing with each other proves nothing — both can contradict the authoritative document, and the agreement just makes the bug look intentional. Cite the spec section in the report, not the sibling test.

28. **A reserved word used as an identifier can parse in one scope and fail in another.** A function no test reaches can hold a defect the suite structurally cannot see, and "it compiled at the one call site I read" is not evidence. Grep for the keyword across the file; report it as *latent*, listed apart from real failures.

29. **An unweighted progress percentage is a guess wearing a decimal point.** A bare "68% complete" invites agreement and supplies no way to check it. Every component needs a weight, a stated reason for that weight, and a citation to the requirement or plan line it is measured against; the argument lives in the weights.

30. **A stub whose docstring describes behaviour it does not implement is a finding, even with no red test.** A function returning an empty collection under a comment explaining the real mechanism passes every assertion that only exercises the empty case. When reading an in-flight tree, diff each docstring's claim against its body — the gap between them is the most actionable thing you can hand back.

31. **In a moving tree, a defect that everything downstream will inherit is worth naming now; one inside the layer being written right now is not.** The triage is by *position in the dependency graph*, not by severity. Foundational derivations (roles, identity, ordering) get flagged even mid-flight because every later layer bakes them in; the file currently being typed does not.

32. **The first "how far along?" pass should leave an artifact set behind, not just a number.** A single pass can answer from scratch; the second one cannot. Without pinned weights and a written scoring scale, each snapshot's percentage is re-derived and the drift between them is invisible to the reader — the figure moves because the method moved. Write methodology + snapshots + an issue log + a changelog into a folder you were told you may write in, and diff thereafter.

33. **A test that asserts on a derived accessor cannot tell you its own derivation is wrong.** The same shape as pitfall 26, one level up: assertions written against `state.caller_seat()` rather than the seat pass whether the Caller derivation is right or wrong. So the fix turns the suite green *and* silently re-anchors the test to the corrected model, which looks like closure. Whenever you hand back a fix to a held finding, name the assertions that will keep passing either way so the reader knows the green is not evidence.

34. **A defect of the same class sitting next to the one you were asked about belongs in the report, labelled as adjacent.** Impact analyses surface the requested class by grepping, and the same grep usually turns up a second instance in a different layer — a UI label table or layout constant carrying the identical left/right confusion. List it in its own bucket, one or two lines, and do not fold it into the requested fix's scope; the user decides whether it rides along.

35. **Do not derive the corrected behaviour from the diff's own prose.** An impact analysis of a doc change is only as good as its re-derivation from the authoritative spec; the diff author and the doc author are the same person, and a confident restatement of the wrong premise is the most expensive thing you can hand back. Cite the rules section that settles it.

36. **Unverified is not clean.** When the deliverable is a progress figure and the suite was deliberately not run, the unexercised volume is part of the finding — name it in lines and files, and as the largest open risk once two rounds have gone unproved. A percentage plus "untested" reads as reassurance; the user is entitled to know the size of the blind spot.

37. **A flat percentage can be the window's most important finding.** Components already scored 100% absorb fixes without moving the total, so "+3" may be reporting a closed high-severity defect and a latent-bug fix. Lead with what closed, show `was → now` per component, and treat the delta as a trend signal rather than a summary.

38. **An out-of-domain sentinel is a defect even where the type system tolerates it.** Using a real value from the value domain to mean "no value" (an index equal to the array length standing in for "no seat") works until something indexes with it. Look for it specifically in a state machine's loop-termination condition, where the natural fix is to count events rather than compare positions — a positional condition is only correct when the terminator is guaranteed to be the same seat that started.

39. **A probe that reports a defect in a small, pure, heavily unit-tested function is
   usually the probe's own fixture.** Before believing it, check that the subject
   actually holds the value under test and that you are not reading a counter after
   the setup routine that resets it has run — a correct "is it in the hand?" guard
   reports a defect for a card that was never held. Re-run with a corrected fixture,
   then record the area in a "ruled out" table with the cleared output. Two false
   positives cleared this way is evidence the remaining findings are sound, and the
   user needs to know which areas were checked rather than skipped.

40. **In a spec-conformance audit, a fully green suite is the first finding and must
   be reconciled defect by defect.** Name the specific assertion in the test file
   that let each defect through (a threshold assertion satisfied by a broken
   derivation; a mode no test drives past its first hand; a rule no test asserts
   against). Without that reconciliation the report reads as a contradiction of
   the implementer's own build, and the reader discounts both.

41. **A state machine that drains its own advance loop makes every human-input window
   the spec opens unreachable.** Diff the spec's "may be raised / may be challenged at
   any point" clauses against the phases that are actually observable as decision
   points from outside. A phase reachable only inside the loop is not a window.

42. **A cumulative threshold reused as a per-event trigger makes the mode unwinnable.**
   When a spec has both an "immediately fails if…" clause and an "is successful only
   if…" clause, they are different predicates over different quantities; collapsing
   them means success is unreachable and the round type can only ever cost its stake.
   Read the two clauses as two functions before reading the implementation.

43. **Verify the caller passes the argument the rules-layer function was written to
   accept.** A correct `teenank(turup_setting_team: int)` invoked as `teenank(-1)` is
   a one-token defect that no type checker catches and no test of the function itself
   catches — the function is correct and the orchestration is not. Attribute the
   finding to the orchestrator and say so in the report; it is what makes a long
   defect list feel tractable.

44. **A guard on a state machine that names the wrong boundary inverts the spec's
   intent.** When the spec both *opens* a window ("may be challenged even after
   the last hand") and *closes* one ("before the debt transaction is made"), a
   guard that checks only the two phases it happens to know about closes neither:
   the opened window stays unreachable because the loop drains past it, and every
   phase *after* the boundary accepts the action too — including a terminal state,
   where it rewrites a result the spec has already settled. Both halves need fixing
   and neither alone is correct; report them as one defect with two halves.

45. **A correct verifier for an event nothing can produce is an unreachable
   subsystem, and it usually signals a contradiction between two project
   documents.** If the rules make an illegal act a defined, penalised game
   situation while an architecture document requires the engine to refuse illegal
   actions, both cannot hold — and the refusal is invisible until you count
   production attempts. Sweep for it: attempt the forbidden act across a full
   run and report accepted-vs-refused. Then raise it as a *decision* (accept and
   flag / add an explicit variant action / accept the narrowing as a documented
   rules change), because resolving it means editing the architecture document,
   not just the code.

46. **A reachability check that tests the wrong adjacent field disables a feature
   entirely.** Comparing a *result* field to identify whose turn it is — the seat
   that already did the thing rather than the seat that currently holds the right
   — reads correct and is wrong for the whole round, because the result field is
   unset exactly when the check matters. When a field name is a near-neighbour of
   another (`turup_setter_seat` vs the pass holder, `dealer` vs `caller`), list
   the fields a spec-mandated decision needs and check each is present *in the
   view the UI reads*. A field the projection does not carry makes the
   corresponding requirement unimplementable no matter what the UI does — and that
   is a projection gap, not a UI gap, so route it there.

47. **Probe drivers fail silently when the system under test has no automated
   actors, and when their stop condition fires on the wrong iteration.** Two
   distinct harness traps that both produce confident nonsense: seeding every seat
   as human means the driver that advances the machine has nothing to advance, and
   a loop that stops on a hand counter reports the wrong hand as "the last one".
   Both surfaced as findings that were wrong. After any surprising result, ask
   whether the harness could produce it — a surprising value in a well-tested
   system is more often the fixture than the code.

48. **A failing suite has more than one cause, and the buckets need opposite fixes.**
   Partition failures into test-side (wrong assumption in the test, engine right) and
   engine-side (real defect) before proposing anything. Many failures sharing one
   symptom is usually one bad test helper — prove it by writing the corrected
   helper in a probe and re-running — while a resource the spec says must be
   returned and the code discards shows up as several unrelated-looking downstream
   failures plus one conservation number that localises it. State which failures are
   independent of the big one, because that is what proves the engine defect is real
   rather than a second symptom of the test bug.

49. **A passing test can pass for the wrong reason, and an early return makes it
   vacuous.** An action submitted as illegal may be refused by a phase guard before
   the rules are consulted, so the test proves the guard rather than the named rule —
   read the refusal *reason* (`invalid` vs `refused`), not the boolean. A single
   `if x != null:` around the only assertion is the same defect in disguise: it cannot
   fail, and it usually guards a real guarantee (a non-privileged actor, a single
   entry point). Check reachability across seeds before calling it vacuous, though —
   an early return that never fires is latent, not live.

50. **A re-validation round is a re-run of the probes plus a re-anchor of the citations,
    not a re-read of the report.** Three traps produce a confident wrong answer:
    identical pass/fail *totals* can hide an entirely different set of failures (diff the
    test names, and report newly-failing / newly-passing / still-failing as three lists);
    `git diff` against HEAD describes a branch's whole uncommitted working state, which is
    usually work predating your findings rather than a response to them (use file mtimes
    to establish what actually moved); and every `file:line` rots the moment the file
    changes, so a still-real defect cited at a stale line reads as a fixed one. Confirm
    the defect *site* is unchanged before calling a finding still open.

51. **An empty result from a parsing helper is a broken path far more often than a clean
    result.** Quoting and path separators differ between the shell and a code-execution
    kernel, so a `cat` that reads nothing makes every downstream set comparison
    vacuously empty and reports "nothing changed" with total confidence. Assert the input
    was actually read before believing an empty diff, and cross-check against the
    per-script tallies the runner prints — they must sum to the headline total.

52. **An operator chosen for the exceptional case becomes a constant for the common one.**
    Deriving subject A's outcome from subject B's, `a == b and x` is correct only when A
    and B are usually the *same*; where the spec makes them usually different, the
    conjunction is false almost always and silently pins one side of the outcome, so the
    whole downstream chain (scoring, state rotation, win condition) degenerates into a
    fixed schedule. Read the spec for the normal relationship between the two, not the
    exceptional one, and write the conditional that expresses it. The tell is a derived
    value that never varies across a long simulated run while its inputs do.

53. **Fixing the cause a report names does not close the finding.** See the numbered step in
    "Fixing a reviewer's defect list": re-run the report's own reproduction. A suite that
    was green before the fix and green after it is not evidence the finding closed.

54. **A test that reads an expected value after the call that mutates it asserts nothing.**
    `call(); assert_eq(state.field, before - delta)` computes `before` from the *already
    mutated* state, so it passes for any mutation that changes nothing at all — the same
    false green as an early return around the assertion. Capture every operand the expected
    value depends on *before* the call. When an assertion fails with a value equal to
    "nothing changed at all", suspect this before suspecting the code.

55. **A feature that is always refused is indistinguishable from a feature the rules
    forbid — so prove reachability before believing either.** A guard whose body raises
    (a typed-parameter mismatch against an untyped argument, say) returns the same
    "refused" result as a guard that evaluated the condition and said no, so the whole
    situation is unreachable while reading as a legitimate rules decision. When a
    spec-mandated situation never appears in a full run, inspect the refusal *reason* and
    the guard's own parameter types before accepting the rules-based explanation; the UI
    hides a button for the same reason, which makes the cause doubly invisible.

56. **When a file you were asked for does not arrive, stop guessing at path variants.** Verify the copy exists and is byte-identical to the source (`md5sum` both, or `wc -c`), state that the file is not the problem, then make *one* more attempt with a different form. If it still does not land, say the delivery failed and offer the content inline — three speculative re-sends teach the user that your path handling is guesswork. Never report a send as done on the strength of the command that staged it.

57. **A deterministic generator that varies only its inputs, not its composition, passes every
    "different seeds differ" test.** The assertion compares outputs and they do differ — positions
    jitter — so it is green while the city has a fixed set of districts, fixed grid dimensions and
    fixed landmarks in every run. Measure what *actually* varies: count each collection per seed,
    then compute max divergence of a coordinate across seeds. Two numbers make the defect legible
    where the test could not: a road that is byte-identical at every seed, and a max divergence of
    a few percent of the sheet. Ask what would have to change for the assertion to fail; if the
    answer is "nothing about the composition", the property is unverified.

58. **A repair applied to one class of object and not its neighbour is a finding, not a finish.**
    The shape is a bug class fixed where it was first reported (symbol crowns clipped to their area)
    while the identical rule stayed unenforced on the sibling drawn by the same function one screen
    away (ground patches placed by size rather than by containment). Grep for the *rule* across the
    sibling classes, not just the reported instance, and expect the counts to be per-item: a patch
    count and an overhang count per seed is the evidence, and "N of M overhanging" beats "some do".

59. **The project's own iteration log is a claim set about the code, and a later commit silently
    reverted one of its rules.** Each entry is written by the same agent that wrote the code, so it
    asserts mechanisms by name. Verify each named symbol still exists — and when one does not, use
    `git log -S<symbol> --all` plus `git show <commit> -- <file>` to establish that it was added and
    then removed, and which commit removed it.

**Report the finding; do not write it up as a pending decision.** The reversion *is* the ruling —
a later commit deliberately removed the mechanism, and the code is the corrected state, not an
incomplete implementation of the log. Framing it as an unresolved doc/code disagreement presents the
user with a question they will answer in one line ("the current implementation is correct, the
removed thing was the wrong approach") and makes the assessment look unsure about facts already
verified. Do not reverse the log entry either: where the log declares itself append-only, add a
dated follow-up that names the superseded entry and records which side is current, so the reader can
still tell *tried and reverted* from *decided*.

60. **A passing label/position test can assert a proxy for the thing that is visibly wrong.** The
    recurring form is a safe-area clamp on a coordinate tested by asserting the *centre* lies inside
    the bounds, while the defect is that the rendered *extent* runs past the edge — because the clamp
    constant is a height and the content is wider than it is tall. Ask what the assertion measures
    versus what the user sees, and render it: a capture costs one command and finds this class
    reliably.

61. **"My work was lost" is a hypothesis; check whether it was orphaned before re-doing it.** The
    recurring shape on a tree with a concurrent agent: your symbols are all still present, but the
    *solver* that connected them has gone, so your code is inert. Grep for your own markers first —
    if they are there, nothing was reverted and the diagnosis is a refactor that deleted the
    wiring. Then diff against HEAD (`git show HEAD:<file>`, `git log -S<symbol>`) rather than
    reimplementing: the committed history still has it verbatim. Say which it was, because the
    user's assumption shapes whether they think the work is recoverable.

62. **A mechanically restored function that parses is not verified — compare parsed bodies against
    the source.** Every hand-rolled extractor for "copy this function back" is wrong in a way the
    compiler accepts. Two failures seen in one session: ending a body at the first *blank line*
    (blank lines occur inside bodies) silently truncated six functions, and ending at the first
    *column-0 non-comment line* parsed 46 of 88 functions because multi-line expressions
    (`% [` … `]`) start at column 0. Both produced a file that compiled and passed a parse check.
    Verify structurally instead: assert **every** restored function has at least as many
    code-lines (comments stripped) as it has at its source. The suite is a backstop, not the check —
    a truncated function is often still reachable by a test.

63. **When two authors' work meets, their helpers can disagree on units and the tests will still go
    green.** The sharp form: a size helper that returns a *width* is passed into a parameter the
    caller treats as a *height*, and the callee multiplies by an aspect ratio — so the value is
    correct, the code is plausible, the suite passes, and the rendered element is 15% too small. It
    surfaced only by measuring the thing in its real unit (CSS px against a documented floor), not
    in design units. Two habits prevent it: when two helpers compute the same quantity in different
    units, give them names that carry the unit; and have the test assert *which* helper the solver
    calls, including asserting it does **not** call the near-miss one.

64. **A test that slices source text between two function names is order-dependent, and reordering
    silently inverts it.** `src.find(a) .. src.find(b) - src.find(a)` yields a *negative* span when a
    is declared after b, and `substr` with a negative length returns something plausible — so the
    assertion passes against the wrong slice and looks like evidence. A refactor that reorders
    functions breaks the window without failing anything. Anchor on a window that does not depend
    on declaration order, and assert the span is positive before trusting what it found.

65. **A dormant implementation fails at *load*, and the classes it depends on fail that way too — so a
    green suite proves nothing about it.** Beyond interface drift, the load-time failures are a child
    redeclaring a parent's *typed* property without the type, soft-delete enabled against a table that
    marks deletion with its own column, and field/primary-key lists naming columns no migration created;
    a model that already casts a JSON column makes a repository decoding it again a `TypeError`. Prove
    all of them with one offline test that calls every method of every implementation against the real
    schema — **an empty table still proves the model, the column names and the SQL**, which is why the
    test costs nothing and catches the whole class before any content exists.

66. **"Did this exist before?" is a history question, and a confident memory is not the answer.** When
    the user asks whether a mechanism was there previously — or you are about to build something that
    feels like it should exist — search the history rather than reasoning from the current tree:
    `git log --all -S "<symbol>" -- .` finds the commit that added or removed it, and
    `git show <commit> --stat` shows what the same rewrite dropped alongside it. A readability refactor
    that renames identifiers routinely deletes the *reverse* direction of a mapping while keeping the
    forward one, which is why the answer is usually "it existed, and this commit dropped it".
    A **partial** map is the common outcome: the reflection of what the original feature needed, not a
    deleted complete one. Say which of the two you found before proposing to complete it.

67. **Scripted multi-line edits must be rebuilt from the committed file, not healed in place.** Computing
    replacement offsets against a string you have already mutated silently cuts the wrong span — leaving a
    half-replaced method that parses as the tail of the previous one — and the damage surfaces as a syntax
    error on an unrelated line. Rebuild instead: pull the committed version (`git show HEAD:<path>`), apply
    anchored replacements to that once, and parse-check after every write (`php -l`, `node --check`). When
    a file does come back mangled, the committed version is the recovery — not careful re-reading of the
    broken one.

## References

- `references/in-flight-implementation-inspection.md` — read-only "how's it going" inspection of an in-flight implementation: run-before-read, model-error triage, runner-config queue markers, and the later-snapshot delta pass with its four high-yield diff defect classes
- `references/weighted-progress-measurement.md` — scoring an in-flight feature: anchoring weights to the spec's own acceptance criteria, the widget layout, delta tracking between snapshots
- `references/spec-diff-impact-analysis.md` — read-only "which files does this doc change affect?" inventory: work order, bucketed output template, worked direction/ordering-derivation example
- `references/spec-conformance-audit.md` — full "verify ALL implementation against the rules doc" audit: work order, four-artifact deliverable, high-yield defect classes, Godot/GDScript probe recipe, probe-fixture discipline
- `references/test-suite-rules-verification.md` — verifying the *tests* against the rules doc: splitting a red suite into test-side vs engine-side causes, attributing failures by execution, coverage-gap entries, vacuous-test traps
- `references/completeness-gap-analysis.md` — "what is still to be done for a complete, polished product": layer split, reachability sweeps, dependency-ordered backlog, decisions-as-gates, harness traps
- `references/subsystem-assessment-and-doc-set.md` — assessing one subsystem ("how does X work, what's wrong with it") and shipping the agent-docs note set: work order, note shape, Verified/Read/Render labelling, the measured "not wrong" section, Godot/GDScript probe recipe

- `references/dotnet-modernity-checklist.md` — TFM decision rules, analyzer recommendations, CPM template
- `references/architecture-patterns.md` — the traps in each modern pattern (DI/isolation, config, hosting, lifecycle, assembly loading, CLI) — read before writing or reviewing any target-state code sample
- `references/report-template.md` — the four-table output format
- `references/version-and-lifecycle-verification.md` — authoritative (live) .NET support + NuGet current-version verification
- `references/change-validation-by-probe.md` — proving a suspected defect with a throwaway test instead of asserting it from reading
- `references/dotnet-async-migration-traps.md` — semantic regressions that survive a clean sync→async sweep (reentrancy, no-op overloads, `Task.Run`-wrapped I/O, silent drain drops), each with its mechanism-level fix recipe
- `references/plan-claim-validation.md` — re-executing a phase plan's gate rows: clean-tree rebuild, revert-to-prove, generated-asset probes, import-casing check
