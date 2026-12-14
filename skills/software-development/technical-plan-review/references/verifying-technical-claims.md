# Verifying technical claims

classification: [ATTN-PUBLIC]

A plan's code samples and API claims are never compiled, so they are exactly where a plausible guess
survives. Pick the source by the kind of question you are answering, and fetch it — do not assert
from memory, and do not trust the popular summary.

## 1. Does the package exist, and at what version?

Check the exact package ID and source using the official version endpoint. Quote URLs in shell commands and do not treat zero search results alone as proof that a package never shipped.

Analyzer rules are the classic trap: they usually ship inside the platform analyzer assembly that
accompanies the SDK, not as a separately installable package. A plausible-sounding
`<Framework>.Analyzers` package may simply not exist. Verify before it goes in a baseline table.

Multi-targeting pitfalls to check in the same pass: per-TFM package versions must be conditioned per
target framework (`Condition="'$(TargetFramework)'=='net8.0'"`) with per-package values — a single
flat pinned version silently pins the newer TFM to the older package. And a version mapping that routes
several TFMs to one older version is the same bug wearing a condition: check every TFM branch, not just
that a condition exists. A library can also carry far more TFMs than the plan assumes — read the shared
props file for the target-framework list rather than inferring it from the project files, which are
often empty because the list lives in the imported props.

### Does the API exist in the target framework you build against?

Inspect the appropriate target framework reference metadata for the exact type and member. A comparison of sampled packs establishes availability in those packs, not the exact introduction version.

## 2. What does the runtime actually do?

The platform splits OS-specific behaviour into suffix-named source files, which is where a "works on
Windows only" claim is proven or refuted — the prose docs gloss it.

```bash
curl -sL https://raw.githubusercontent.com/dotnet/runtime/main/src/libraries/System.Private.CoreLib/src/System/Threading/<Type>.Unix.cs | grep -n "PlatformNotSupported"
curl -sL https://raw.githubusercontent.com/dotnet/runtime/main/src/libraries/System.Private.CoreLib/src/System/Threading/<Type>.Windows.cs
```

The grep for `PlatformNotSupported` is the fast signal: it is where a cross-platform capability is
gated off. Core library types live under `src/libraries/System.Private.CoreLib/src/System/`; the
ASP.NET Core surface under `src/libraries/Microsoft.AspNetCore.*/`.

When the question is about *behaviour* rather than source shape, and the answer is cheap to observe, a
short throwaway probe beats both the docs and the source read — and it is the only thing that settles
what happens on the runtime you are actually building against. Keep the probe in the scratch tree, make
it print the discriminating values, and cite the result in the plan.

## 3. What does the framework or hosting layer do?

Framework docs are authoritative for hosting, middleware ordering, options, and asset serving. Use
`web_extract` — for pages over the budget it returns head+tail and names a saved full-text path in
the footer, so page the omitted middle with `read_file` rather than re-fetching. When a page is large,
the authoritative prose often lives in the docs repository's markdown, which greps far better than the
rendered page:

```bash
curl -sL https://raw.githubusercontent.com/dotnet/AspNetCore.Docs/main/aspnetcore/fundamentals/servers/kestrel/endpoints.md -o kestrel.md \
  && grep -n -i "override\|ignored" kestrel.md
```

- static assets, fingerprinting, `MapStaticAssets` vs `UseStaticFiles`: web root static-files guidance
- hosted services, startup ordering, readiness: generic-host guidance
- options binding and change notification: configuration/options guidance
- command-line parsing API shape: the parser package's own release notes

## 4. What does the build or the test setup actually do?

An objection about your own build plumbing is settled by **running it**, not by reading config files.
Reading the project file is where the wrong answer comes from, because MSBuild's configuration does
not all live there:

```bash
dotnet build <path/to/project.csproj> -c Debug --nologo
dotnet build <solution-or-slnx> -c Release --nologo     # builds every project the solution lists
dotnet test "path/to/tests.csproj"     # add runner-specific flags only when supported
```

**Check which test runner the project is on before reading its result.** Under the .NET 10 SDK the
VSTest and Microsoft.Testing.Platform (MTP) worlds are mutually exclusive, and the CLI flags differ:

- `--nologo` is a **VSTest-only** option. Under MTP it is forwarded verbatim to the test app, which
  rejects it and exits before discovering anything, so the run reports `Zero tests ran` / `error: 1`
  with no explanation (dotnet/sdk#55309). Run `dotnet test` **without** it.
- An MTP test project must be an **executable** (`OutputType=Exe`); xunit.v3 states this itself.
- Referencing `Microsoft.NET.Test.Sdk`, `xunit.runner.visualstudio` or the `coverlet.*` collectors
  alongside `xunit.v3` fails the build outright.

When the summary looks empty, run the test binary directly (`<Assembly>.Tests.exe`) to separate
"no tests were discovered" from "the host never started the app" — that one command splits the two,
and points at the flag or the reference rather than at the tests.

- **Props and targets files are auto-imported from parent directories** (`Directory.Build.props`,
  `Directory.Build.targets`, and equivalents), so a project file that looks bare commonly gets its
  packages, TFMs and analyzer settings from a shim one or more levels up. Before repeating "the project
  is unconfigured" or "the props file is missing", search for the import chain
  (grep for the props filename) and then run the build or test.
- **A no-op test run answers it directly.** A pass count proves the framework resolved; a restore or
  compile error names the missing piece. Either beats an argument about which file should exist.
- **Implicitly-discovered filenames are case-sensitive where the filesystem is.** A props file whose
  name differs only in case resolves on Windows/macOS and is invisible to the implicit search on Linux,
  so the same commit is configured locally and unconfigured in CI. Rename to the documented casing
  rather than "fixing" the CI. **Renaming needs `git mv`**: editing the content never changes the
  tracked name, `git ls-files` is the only place the mismatch is visible, and `ls` cannot see it
  because both spellings resolve to one file locally. Verify the fix in the index, not through a
  build: `git clone` to a temp dir and confirm the checkout has the corrected name. **A build in that
  clone proves nothing here** — pre-fix it resolves either spelling to the same local file and goes
  green too, so it cannot discriminate. Only a case-sensitive filesystem (a Linux CI run) exercises
  the failure, so report the finding as the index entry plus the documented case-sensitivity of the
  implicit search, and do not describe a local clone build as having demonstrated the CI path.
- **A misspelled property can be ignored.** Check an invented misspelled setting against the effective property and generated artifact independently; reconcile any repeated claim in the plan.
- **A setting you add is not a setting that took effect.** A declared property, a `NoWarn` entry, or
  an ignore rule can all be inert. Confirm each against the artefact or the build's own answer
  (`-getProperty:`, the emitted package, `git check-ignore -v`) rather than against the file you
  edited. Watch for edits that corrupt their own target: appending a line to `.gitignore` without a
  leading newline concatenates onto the previous entry and silently voids that rule too.
- **Conditions on project names can silently fail.** Evaluate each predicate against the names the current build receives.
- **A build can have publishing side effects.** Grep the shared props/targets for pack-on-build and
  post-pack copy targets before assuming `dotnet build` is pure: a release build of a packable project
  may emit packages and copy them to an output folder, which changes what a CI gate does and which
  files appear afterwards.
- **A whole-solution build is how you prove a sample tree still compiles.** Building one project at a
  time hides the sample that no longer does; build the solution file and read the per-project lines.

## Verified facts

Checked against the sources above. Re-verify when the target framework budget moves.

| Claim | Reality |
|-------|---------|
| Named `Semaphore` works on every OS | **False** — the Unix source throws `PlatformNotSupportedException` for every named constructor |
| Named `Mutex` is Windows-only | **False** — the Unix source implements named mutexes. The real reasons to prefer a file lock: a `Mutex` is thread-affine (awkward across `await`), the `Global\` prefix needs privileges, and named handles are session-scoped by default (`CurrentUserOnly`/`CurrentSessionOnly` default `true`), so a service under another account or session will not see them |
| `new Mutex(initiallyOwned: true, name, out createdNew)` then `WaitOne(0)` detects a second instance | `WaitOne(0)` always re-succeeds on the creating thread — use `createdNew`. A named object also disappears when the last handle closes, which is what makes `createdNew` a liveness test |
| `FileOptions.DeleteOnClose` on a lock file is tidy | One process exiting can unlink a file another still holds; a third then creates and locks a fresh file, so two instances run. Leave the file — liveness is the held lock, not the file's existence |
| `catch (IOException)` around a lock acquire means "another instance" | Too broad — permissions, bad paths, and read-only filesystems also surface as `IOException`. Match the sharing violation specifically (the Windows `ERROR_SHARING_VIOLATION` HRESULT, or the `"being used by another process"` message) and report everything else as itself |
| `Path.GetTempPath()` is machine-scoped | It is per-user on Windows, so two instances under different accounts will not see each other's lock |
| `MapStaticAssets` serves embedded resources | **False** — it serves *build-time-discovered* static web assets from the SDK manifest (fingerprinted, compressed). Content behind an `EmbeddedFileProvider` is not in that manifest. Keep `UseStaticFiles` for embedded assets; `MapStaticAssets` is additive for the host app's own build output |
| A metadata-only load context is a cheap way to scan plugins | It needs a complete resolver including the core assembly, and returns types you cannot register — so you still do the real load. A real load wrapped in `try/catch` handling the reflection type-load exception, keeping the non-null types, is the smaller fix |
| `IsAssignableFrom` works across load contexts | Always false across contexts — compare by type **name** |
| Serializer update support | Name the serializers and versions under comparison; distinguish updating a member from updating an existing root object. |
| Building a service provider mid-startup to read a registration | Anti-pattern — it builds a second container with its own singleton lifetimes |
| A generic-typed registration overload exists for runtime types | Often it does not — options registration is generic; binding by a runtime `Type` needs a generic helper or reflection |
| `BackgroundService.ExecuteAsync` gates host readiness | It does not — it is fire-and-forget. Implement `IHostedService.StartAsync`, which the host awaits before reporting started |
| The command-line parser still uses its old handler/option methods | Renamed across major versions — verify the current shape (`SetAction`, `Options.Add`, reading values off the parse result) before writing a sample |
| One endpoint filter can gate every mapped endpoint | **False** — the endpoint-filter abstraction applies to minimal-API handlers only. MVC needs action filters, hubs need a hub filter, and static/embedded files are middleware, not endpoints: three mechanisms for one rule. For a uniform gate, tag each endpoint with its owner's metadata and check it in a middleware placed after routing |
| Forwarding a service to another container by re-registering the descriptor | Creates a **second instance** — the receiving container resolves a different object than the owning one holds. Forward with a factory that resolves from the owning provider instead; lazy resolution is safe when the consumer only runs after startup |
| Endpoint URLs and explicit `Listen` calls can both be configured, so a sample may write both | The `Listen` endpoints **override** the `UseUrls`/`app.Urls` values — documented precedence, so a code-level listen wins and the configured URL is ignored. State the precedence wherever a config-driven URL and a code-level listen can coexist |
| A project file with no settings of its own is unconfigured / its shared props file is missing | Props and targets files are **auto-imported from parent directories**, so the settings may arrive from a shim the project file never names. Run the build or the test before asserting either |
| A props/targets filename that differs only in case is equivalent | Only on a case-insensitive filesystem — the implicit search misses it on Linux, so local success coexists with a CI that never applied the settings. A content edit does not fix it; the tracked name needs `git mv` |
| Setting an MSBuild property to a value is the same as that value taking effect | Only if the name is spelled correctly — a nonexistent property is silently ignored and the default stands. Confirm with `-getProperty:<Name>` and against the emitted artefact |
| Loading the same assembly identity from two different paths yields two assemblies | **False** — the same instance comes back, and the second call even reports the *first* path in its location. Test fixtures that must be distinct have to differ in **identity**, not in location; a test asserting a per-path scan should assert the paths the code attempted instead. Applies to anything keyed by identity or name — registries, caches, "already registered" guards |
| The persisted-assembly-builder API is available wherever the emit namespace is | It is .NET 9+ — the ref packs for net6/7/8 do not contain it (grep the installed pack to date an API exactly, see section 1) |
| A test project may reference both VSTest and Microsoft.Testing.Platform packages | No — on the .NET 10 SDK the two are mutually exclusive and referencing both fails the build. xunit.v3 is MTP-based, so `Microsoft.NET.Test.Sdk`, `xunit.runner.visualstudio` and `coverlet.*` all come out |
| `dotnet test --nologo` failing means the tests are broken | `--nologo` is VSTest-only; under MTP it reaches the test app, which exits before discovery and reports zero tests with no diagnostic. Drop the flag |

## Read-only audit of versioned documentation

1. Fetch the exact public page or resolve its commit, then compare it with the local text before using
   local line numbers. Resolve the implementation with `git rev-parse <tag>^{commit}`. Use
   `git grep -n -E '<symbol-or-setting>' <tag> -- <paths>` to locate evidence and
   `git show <tag>:<path>` for context. Read the working-tree file for citations only after
   `git diff <tag> -- <path>` confirms it matches. Do not equate public `main`, local `HEAD`, and a
   product release tag.
2. For each page line, split claims where the verdicts differ. For a setting, inspect the shipped
   example, merged defaults, consumer fallback, and caller inputs; they can differ. For a guard,
   trace the actor and action, the trigger, policy mapping, and final effect (allow, prompt, stage,
   reject, or restore). Do not extrapolate a deletion guard to content writes, a prompt to a code
   restriction, or a detection to a denial. Read the actual strings for claims about prompt wording.
3. Record `page:line — verdict — correction or scope — source file:line`. Treat an untested live
   configuration, pilot, or house job as not source-verifiable, not wrong by default. For negative
   claims, name the paths examined and report what was not found there. Derive verdict counts from
   the findings and validate coverage against the page lines and citation bounds against the tag.

## Documentary evidence vs a test

A docs read is enough to correct a plan's *description* of framework behaviour, and it is the right
first move. It is not verification of the plan's *assumptions about this build*: what a build-time
manifest actually contains, what a container actually resolves, what a provider actually reads at
startup. When the answer decides a phase's design, convert it into a numbered task of that phase —
throwaway app and the exact scenario — and mark the conclusion **pending empirical confirmation** until a bounded runtime probe runs.

Scheduling the probe is not the same as running it: run it now when the environment allows, and fall
back to scheduling it only when it genuinely cannot be run in this session.

## Reading gotchas

- A page's *description* in search results supports only what it literally says; fetch the page when
  the claim needs the body.
- **An extractor can elide the section that matters.** API pages put the decisive behaviour in
  *Remarks*, which a head+tail extract of a long page drops — an absent remark is not evidence the
  behaviour does not exist. When a specific remark is the evidence, fetch the page's markdown source
  from the docs repository, or the runtime source, instead of the rendered extract.
- Platform-suffixed source files can be large; fetch to a scratch file and grep rather than assuming
  the extractor returned the whole thing.
- Pass forward-slash native paths to native tools; a shell-style temp path is not translated for
  non-shell binaries.
- Web search is a convenience, not a dependency: when it is unavailable, go straight to the source
  that owns the fact (the package index, the docs repository, the runtime source, the installed ref
  pack) rather than reporting the claim unverifiable.
