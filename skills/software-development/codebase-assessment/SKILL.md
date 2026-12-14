---
classification: [ATTN-PUBLIC]
name: codebase-assessment
description: "Use when assessing a codebase or subsystem for defects."
version: 1.1.1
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


## Hard rules

- Don't just scan: read the config files (props often import from `build/` directories).
- Verify every API/package claim against the actual package before citing it (names that read as obviously real may not exist).
- Build Release as well as Debug after any edit, and delete `obj/` before believing a clean build, a package version or a test count.
- The verification hard rules (never hand over a fix you have not run against your own probe; read-only means tests may run but nothing gets fixed; keep unverified items labelled) live in skill `plan-and-fix-verification`; load it and follow them there.

## Pitfalls index

- Assessing one subsystem and shipping a documentation set: see references/subsystem-assessment-and-doc-set.md
- Status + quality review, roadmap, then autonomous implementation by stage: see references/staged-autonomous-implementation.md
- 1. Don't just scan — read the config files.: see references/pitfalls-claims-and-build-hygiene.md
- 2. Version mismatches are silent.: see references/pitfalls-claims-and-build-hygiene.md
- 3. "Works" != modern.: see references/pitfalls-claims-and-build-hygiene.md
- 4. Scanner blindness.: see references/pitfalls-claims-and-build-hygiene.md
- 5. Beta analyzers in prod.: see references/pitfalls-claims-and-build-hygiene.md
- 6. Duplicate entries = maintenance debt.: see references/pitfalls-claims-and-build-hygiene.md
- 7. Output format matters.: see references/pitfalls-claims-and-build-hygiene.md
- 8. When rewriting or authoring modernization documentation, verify every API/package claim against the actual source.: see references/pitfalls-claims-and-build-hygiene.md
- 9. One version does not fit a whole package family.: see references/pitfalls-claims-and-build-hygiene.md
- 10. Confirm a package id and every API member exists before citing it.: see references/pitfalls-claims-and-build-hygiene.md
- 11. An assessment that comes back reviewed carries claims to verify, not instructions to apply.: see references/pitfalls-claims-and-build-hygiene.md
- 12. A "modern" pattern can still be wrong as written.: see references/pitfalls-claims-and-build-hygiene.md
- 13. An audit doc already in the repo is a claim, not a source.: see references/pitfalls-claims-and-build-hygiene.md
- 14. A passing suite is not coverage.: see references/pitfalls-claims-and-build-hygiene.md
- 15. When `write_file` refuses a rewrite as stale, route around the guard instead of re-reading.: see references/pitfalls-claims-and-build-hygiene.md
- 16. Names containing backticks and generic arity (e.g. `EntityTable\`3.cs`) break bare shell paths.: see references/pitfalls-claims-and-build-hygiene.md
- 17. Build Release as well as Debug after any edit.: see references/pitfalls-claims-and-build-hygiene.md
- 18. New members must respect the file's StyleCop access ordering (SA1202).: see references/pitfalls-claims-and-build-hygiene.md
- 19. A tracked filename's casing is part of the deliverable.: see references/pitfalls-claims-and-build-hygiene.md
- 20. `obj/` must be deleted before you believe a clean build, a package version, or a test count.: see references/pitfalls-claims-and-build-hygiene.md
- Pitfalls 21-67 (probes, fix verification, spec conformance, progress measurement, history and edits) moved to the related skills below; see the Related skills block.

## References

- `references/architecture-patterns.md` — the traps in each modern pattern (DI/isolation, config, hosting, lifecycle, assembly loading, CLI) — read before writing or reviewing any target-state code sample
- `references/report-template.md` — the four-table output format. Read before writing the report (step 9).
- `references/version-and-lifecycle-verification.md` — authoritative (live) .NET support + NuGet current-version verification. Read before asserting what is modern/EOL.
- `references/subsystem-assessment-and-doc-set.md` — assessing one subsystem ("how does X work, what's wrong with it") and shipping the agent-docs note set: work order, note shape, Verified/Read/Render labelling, the measured "not wrong" section, Godot/GDScript probe recipe. Read when the ask is one subsystem plus a doc set.
- `references/staged-autonomous-implementation.md` — status + quality review, roadmap, then autonomous implementation by stage. Read when the ask goes from review to implementing by stage.
- `references/pitfalls-claims-and-build-hygiene.md` — pitfalls 1-20: config, claim verification, build hygiene. Read before finishing any assessment.

## Related skills

Load the matching skill when the task is one of these, instead of improvising from this one:

- Verifying a reported fix, a migration diff, a claimed-complete phase, or a reviewer's defect list: load skill `plan-and-fix-verification` (also holds the verification hard rules and pitfalls 21-26, 33-36, 39, 47, 49-51, 53, 54, 56-67).
- Measuring an implementation, its tests, or the remaining work against a rules spec; spec-change impact analysis; adapter inventories: load skill `spec-conformance-audit` (pitfalls 27, 28, 30, 38, 40-46, 48, 52, 55).
- "How far along is it?" on an in-flight feature: load skill `implementation-progress-check` (pitfalls 29, 31, 32, 37).
