# Verifying live .NET lifecycle + current package versions

classification: [ATTN-PUBLIC]

Existing docs and the hardcoded tables in this skill go stale within months. Before asserting what is "modern", "LTS", "EOL", or a package's current version in an audit or modernization document, verify from authoritative live sources.

## .NET runtime/SDK support lifecycle

Fetch the official policy page and read the **"Supported versions"** table (release date, release type LTS/STS, support phase, end-of-support):

```text
web_extract "https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core"
```

Decoding (from the policy page): even-numbered releases are LTS (3-year support), odd are STS/Standard-Term (2-year). **Active** support includes feature+security fixes; **Maintenance** is security-only for the final ~6 months before end-of-support. Treat anything past end-of-support as dead; the latest supported even release is the primary target.

## Current NuGet package version

NuGet's flat-container API returns the full version list for a package id. Filter out prereleases (any version containing `-`) and take the last stable:

Use a script that checks the HTTP response and JSON shape, filters prereleases, and explicitly reports when no stable versions exist. Treat transport and HTTP failures as errors rather than an empty result.

- The API is case-insensitive on the id; lowercasing is the reliable convention.
- A result of `NONE` or an error usually means a wrong package id or no stable release — re-check the id before concluding the version is unavailable. Don't reuse a version number from an older doc.
- Framework-inbox packages (`System.Text.Json`, `Microsoft.Extensions.*` on a matching TFM) need no separate NuGet version; only add one when the TFM and package version diverge.
- Batch multiple ids in one script/loop; a single curl per id is slow.

### Treat `dotnet list package --outdated` as candidate discovery

The CLI's `Latest` column can report a higher major than a project's TFM can use (for example, a `net8.0` package at `8.0.2` may be shown against `10.0.13`). Do not call that a compatible update or write it as a defect. For every direct pin, identify its intended compatibility train from the TFM and package policy, then query that package ID's flat-container index and compare the latest stable version in that train (e.g. latest `8.x` for a `net8.0` dependency, latest `10.x` for `net10.0`). Keep multi-targeted pins separate by TFM, and record security-scan results independently from version freshness. An update candidate is not a verified compatibility fix until the project is restored, built, and tested against it.

## Does the package exist at all?

The flat-container index returns **HTTP 404 when the id does not exist** — that is a hallucinated package, not a stale version. When you only half-remember a name, direction-search first and **read the returned ids**: the search is fuzzy and will happily return near-misses that are not the package you meant.

```bash
curl -s "https://azuresearch-usnc.nuget.org/query?q=microsoft.extensions.logging.analyzers&prerelease=true&take=5" \
  | python -c "import sys,json;[print(x['id'], x['version']) for x in json.load(sys.stdin)['data']]"
```

Never put a `PackageReference`, a baseline-table row, or an "add this analyzer package" instruction into a document for an id you have not resolved this way.

## Versions diverge per package within one TFM

Do not assume every package in a family has the same version. In a fictional example, `Example.Core` may have a stable release `2.0.1` while `Example.Logging` has `2.0.3`. Requery each real package and verify its supported target frameworks. Package versions are not runtime servicing numbers. For multi-targeted projects, use conditional pins when the verified compatibility requirements differ by target framework.

## API-shape claims in modernization docs

For every member a sample or migration step names, confirm it exists **in the pinned version with that signature**. Highest-frequency traps:

- **Generic-only APIs written as if they took a `Type`** — `AddOptions`/`Configure` are generic; binding by a runtime `Type` needs a generic helper or reflection, there is no `Type` overload.
- **APIs that exist in the legacy serializer but not its replacement** — Newtonsoft's populate/merge-into-existing-instance has no direct `System.Text.Json` equivalent; the patch semantics must be re-designed (a deep merge into a parsed node, or a documented full replace), not assumed.
- **Members renamed between versions** — a CLI library's handler-registration, option-adding, and value-lookup members can all change shape between betas and a 2.0 release. Check the docs for the version being pinned, not for "the library" in general.
- **Synchronization primitives with re-entrancy / thread-affinity semantics** — a mutex constructed as initially-owned by the current thread is already owned, so a zero-timeout wait succeeds and detects nothing; and a thread-affine primitive must not be held across `await`. Prefer a file lock or a semaphore when the lifetime spans asynchronous work.
- **Platform-support claims:** check official documentation and platform-specific implementation at the release tag or commit matching the tested runtime. Do not infer platform support from the current `main` branch.

Verification, cheapest first: the official docs page for the exact version, the runtime's platform-specific implementation source for support claims, the package's own README/XML docs, reflection over the installed reference assemblies, or compiling the snippet.

## Pitfalls

- A package version may compile for a target yet fail the project’s support or compatibility requirements. Verify each pin against each target framework and its documented support policy.
- A "don't target preview X" statement made during a preview cycle becomes wrong at that release's GA + a few months — the LTS/STS phase and EOL dates (not release status at write time) are what the final recommendation should hinge on.
- Family-wide version assumptions can be wrong: patch numbers differ per package, and package versions are not runtime servicing numbers.
- A package id or API member recalled from memory that "should exist" is the most common invented claim in generated docs. Resolve the id against NuGet and the member against the pinned version's docs before writing either.
