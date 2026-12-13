# .NET Modernity Checklist

classification: [ATTN-PUBLIC]

## Target Framework Decision Table

**Do not hardcode the values — they go stale within months.** Verify the live support lifecycle and
the per-package current version every time (`references/version-and-lifecycle-verification.md`). The
durable part is the *rule*:

| Release kind | Verdict | Why |
|--------------|---------|-----|
| Current even release (= active LTS) | ✅ **Primary target** | It is the support baseline; new features/AOT/C# level land here |
| Prior LTS, still in support | ✅ Keep as **compat** TFM (temporary) | Consumers are still on it |
| STS release | Evaluate | Retain only if supported and justified by the consumer support policy |
| Anything past its EOL date | ❌ Drop | Dead |

**Two rules that catch most mistakes here:**

1. **EOL date alone does not rank TFMs.** When a prior LTS and its following STS share the same EOL
   date, the reason to keep the LTS is **consumer reach**, not the date — say that, or the table
   looks arbitrary.
2. **A kept compat TFM is temporary.** If its EOL lands before the migration phases finish, plan the
   end state as single-TFM and schedule the drop; do not present it as a permanent baseline.

**Version rule:** each TFM uses the version matching that TFM, and the version is chosen **per
package** — `Microsoft.Extensions.*` diverge *within* a single TFM. A family-wide version in a table
or a CPM file is wrong by construction.

> A "net10 is preview / experiment only" or "net9 for new features" row is the signature of a stale
> document. Treat any TFM table you did not verify this session as suspect.

## Analyzer Package Recommendations

| Package | Version | Status | Replaces |
|---------|---------|--------|----------|
| `Meziantou.Analyzer` | Latest stable | ✅ Recommended | StyleCop.Analyzers |
| `SonarAnalyzer.CSharp` | Latest stable | ✅ Recommended | StyleCop.Analyzers |
| `Roslynator.Analyzers` | Latest stable | ✅ Recommended | StyleCop.Analyzers |
| `Microsoft.AspNetCore.Analyzers` | Matching TFM | ✅ Recommended | — |
| `Microsoft.Extensions.Logging.Analyzers` | — | ❌ **Does not exist** | Not a NuGet package. Log-template rules are CA2254 / CA2017 / CA1727 / CA1848 in `Microsoft.CodeAnalysis.NetAnalyzers`; raise them in `.editorconfig` instead. |
| `StyleCop.Analyzers` | 1.2.0-beta.556 | ❌ Legacy (beta from 2021) | Use Meziantou |
| `Microsoft.CodeAnalysis.NetAnalyzers` | Match SDK version | ✅ Built-in | — |

**Enable analyzers in central package management:** Query the package registry at audit time, choose exact compatible versions, and pin them in `Directory.Packages.props`.

## Required Project Properties (Modern Defaults)

```xml
<PropertyGroup>
  <LangVersion>latest</LangVersion>   <!-- or the newest C# the pinned SDK supports -->
  <Nullable>enable</Nullable>
  <ImplicitUsings>enable</ImplicitUsings>
  <EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>
  <GenerateDocumentationFile>true</GenerateDocumentationFile>
  <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
  <WarningsAsErrors>nullable</WarningsAsErrors>
  <Deterministic>true</Deterministic>
  <DebugType>embedded</DebugType>
  <PublishRepositoryUrl>true</PublishRepositoryUrl>
  <IncludeSymbols>true</IncludeSymbols>
  <SymbolsPackageFormat>snupkg</SymbolsPackageFormat>
</PropertyGroup>
```

## Central Package Management (CPM) Template

**Directory.Packages.props** (place at repo root):
```xml
<Project>
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
    <CentralPackageTransitivePinningEnabled>true</CentralPackageTransitivePinningEnabled>
  </PropertyGroup>
  <!-- Microsoft.Extensions.* MUST be split per TFM and pinned per PACKAGE — never one flat family
       version. Replace the placeholders with the live current version for each id/TFM; see
       references/version-and-lifecycle-verification.md. -->
  <ItemGroup Condition="'$(TargetFramework)' == '$PRIMARY_TFM'">
    <PackageVersion Include="Microsoft.Extensions.DependencyInjection" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Configuration" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Logging" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Hosting" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Options" Version="$VER" />
  </ItemGroup>

  <ItemGroup Condition="'$(TargetFramework)' == '$COMPAT_TFM'">
    <!-- Per-package versions differ even inside one TFM (e.g. on .NET 8, most sit at 8.0.0/8.0.1
         while Diagnostics.HealthChecks tracks the runtime at a much higher patch). -->
    <PackageVersion Include="Microsoft.Extensions.DependencyInjection" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Configuration" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Logging" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Hosting" Version="$VER" />
    <PackageVersion Include="Microsoft.Extensions.Options" Version="$VER" />
  </ItemGroup>

  <ItemGroup>
    <PackageVersion Include="Meziantou.Analyzer" Version="$VER" />
    <PackageVersion Include="SonarAnalyzer.CSharp" Version="$VER" />
    <PackageVersion Include="Roslynator.Analyzers" Version="$VER" />
    <PackageVersion Include="Microsoft.CodeAnalysis.NetAnalyzers" Version="$SDK_ALIGNED" />
    <PackageVersion Include="xunit.v3" Version="$VER" />
    <PackageVersion Include="Microsoft.NET.Test.Sdk" Version="$VER" />
    <PackageVersion Include="coverlet.collector" Version="$VER" />
    <PackageVersion Include="coverlet.msbuild" Version="$VER" />
  </ItemGroup>
</Project>
```

## Legacy Package Red Flags

| Package | Problem | Modern Replacement |
|---------|---------|-------------------|
| `Newtonsoft.Json` | Blocks trimming, slower | `System.Text.Json` (built-in) |
| `Mono.Options` | Unmaintained, no DI | `System.CommandLine` |
| `Topshelf` | Unmaintained since 2022 | `Microsoft.Extensions.Hosting.WindowsServices` + `Systemd` |
| `StyleCop.Analyzers` (beta) | Beta from 2021 | `Meziantou.Analyzer` |
| `Microsoft.CodeAnalysis.NetAnalyzers` 10.x on net8 | Version mismatch | Match to SDK |

## Component-owned configuration

**Fictional example:** Each component owns a configuration section. Validate and repair only the invalid section, preserve other sections, and explicitly control write access. Decide which provider owns configuration and how isolated providers obtain it.

## Core and optional integration packages

For example, a small core package can expose configuration contracts while an optional adapter supplies a file format. Derive actual boundaries and dependencies from the target project; verify each package’s dependency graph.

## Modern MSBuild Convention

**Repo root files (auto-discovered, no explicit Import needed):**
- `Directory.Packages.props` — CPM versions
- `Directory.Build.props` — common props for ALL projects (dev/prod via `Condition="'$(Configuration)' == '...'"`)
- `Directory.Build.targets` — common targets
- `global.json` — SDK pinning

**Inspect build imports:** Remove only definitions proven obsolete after checking the actual import graph and obtaining authorization.

## Assembly Loading & DI Registration

| Legacy | Modern |
|--------|--------|
| `Assembly.LoadFrom` + `AppDomain.AssemblyResolve` | `AssemblyLoadContext` per plugin/module folder (collectible, unloadable) |
| Manual `assembly.GetTypes().Where(...)` + `AddSingleton(typeof(T), type)` | `Scrutor` `Scan()` with conventions, keyed services, decorators |
| Reflection without annotations | `[DynamicallyAccessedMembers]`, `[RequiresUnreferencedCode]`, `[RequiresDynamicCode]` |

**`AssemblyLoadContext` buys unloadability, not trimming.** Reflection-based scanning (a scanning
library, `Assembly.GetTypes()`, `MetadataLoadContext`) is *not* AOT/trim-safe in any isolation
context — claim "AOT-safe" only for a source-generated registration path. Likewise, keyed services
are **not** container isolation: a per-module provider is still what keeps registrations separate.
See `references/architecture-patterns.md` for the traps in each of these patterns.

## CLI Parsing

| Legacy | Modern |
|--------|--------|
| `Mono.Options` | `System.CommandLine` (Microsoft, source-gen, DI integration) |

## Logging

For example, a fictional core may expose a logging abstraction while an optional sink adapter supplies the implementation. Verify actual dependencies and registration in the target project.

## Vulnerability & Outdated Checks

```bash
# Outdated packages (include transitive)
dotnet list package --outdated --include-transitive

# Known vulnerabilities
dotnet list package --vulnerable --include-transitive

# Specific project
dotnet list MyProject.csproj package --outdated
```

## AOT/Trimming Blockers Checklist

- [ ] No `Assembly.LoadFrom` / `Assembly.LoadFile`
- [ ] No `AppDomain.AssemblyResolve` / `AppDomain.CurrentDomain.AssemblyResolve`
- [ ] No `Type.GetType(string)` with unqualified names
- [ ] No `Activator.CreateInstance` with non-public types
- [ ] Reflection uses `[DynamicallyAccessedMembers]` attributes
- [ ] No `Newtonsoft.Json` in core (or use `JsonSerializerOptions` with `JsonTypeInfo`)
- [ ] No `Mono.Options`, `Topshelf`
- [ ] No unsafe code blocks
- [ ] No COM interop
- [ ] Test with `dotnet publish -r linux-x64 -p:PublishTrimmed=true -p:PublishAot=true`
