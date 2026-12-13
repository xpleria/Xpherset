# Architecture Pattern Pitfalls — .NET Modernization Targets

classification: [ATTN-PUBLIC]

Verified traps in the "modern" patterns an upgrade blueprint recommends. Each entry: the shape
people write, why it fails, and the shape that works. The mechanism is durable; exact member names
drift, so re-check them against the pinned version's docs before copying into a plan.

Use this when a target-state doc, migration guide, or code sample is about to be written or
reviewed — these are the samples that look right and are not.

## Single-instance enforcement

- **`new Mutex(initiallyOwned: true, name)` + `WaitOne(TimeSpan.Zero)` never detects a second
  instance** — the creating thread already owns the mutex, so `WaitOne(0)` re-enters and returns
  `true`. Use the `out bool createdNew` overload. A guard that always passes is worse than none, and
  it photographs as enforcement. `createdNew` is a *liveness* test only while a handle stays open for
  the process lifetime — a named kernel object is destroyed when the last handle closes — and the
  handle must not be released/reacquired on other threads.
- **`Mutex` is thread-affine.** Owning it on a thread that then `await`s is unsafe: the continuation
  can resume on another thread and the later `ReleaseMutex` throws `ApplicationException` ("does not
  own the mutex"). Never hold one across `await host.RunAsync()`.
- **Named `Semaphore` is Windows-only.** `new Semaphore(1, 1, name)` throws
  `PlatformNotSupportedException` on Linux/macOS — it is not the portable fallback it looks like.
- **A named `Mutex` is *not* Windows-only.** Modern .NET implements named mutexes on Unix, so do not
  justify the file lock by "portability" — that claim is wrong and a reviewer will catch it. The real
  reasons are: `Mutex` is thread-affine, `Global\` names need privilege on Windows, and a named
  handle is **session-scoped by default** (`CurrentUserOnly` / `CurrentSessionOnly` both default to
  `true`), so two instances under *different accounts or sessions* — exactly the service case — never
  see each other's name unless the options are overridden. Prefer the file lock for one code path
  with an obvious lifetime; use a mutex only on Windows if that is the chosen policy, not because the API is unsupported elsewhere.
- **Portable shape:** an exclusive **file lock** — `new FileStream(path, FileMode.OpenOrCreate,
  FileAccess.ReadWrite, FileShare.None, ...)`. `FileShare.None` is the atomic guard and works on
  Windows and Unix.
- **Never open the lock file with `FileOptions.DeleteOnClose`.** An exiting instance can unlink the
  file while another still holds a lock on that inode; a third then creates and locks a *fresh* file,
  and two instances run at once. Leave a stale, empty lock file instead: liveness comes from holding
  the lock, not from the file existing.
- **Only a *sharing violation* means "another instance".** A bare `catch (IOException)` reports a
  permission error, a bad path, or a read-only filesystem as "already running" and sends the user
  chasing a phantom. Filter on the specific error: `ex.HResult == unchecked((int)0x80070020)`
  (`ERROR_SHARING_VIOLATION`), or the runtime's "being used by another process" wording, which Unix
  advisory-lock contention produces too — **not** a loose substring such as `"locked"`, which matches
  unrelated I/O messages and routes a real failure into the contention branch. Log the real error
  and carry on without single-instance enforcement rather than misreporting it.
- **The lock path matters as much as the lock.** Key it by the application’s documented instance identifier, or a second
  instance under a different name is wrongly rejected. It must be **writable** —
  `AppContext.BaseDirectory` can be read-only for a Windows service — and genuinely
  **machine-scoped**. `Path.GetTempPath()` is **per-user on Windows** (as is `%LOCALAPPDATA%`), so
  instances running under different accounts never see each other's lock. Use a shared location
  (Windows: `SpecialFolder.CommonApplicationData`, i.e. `C:\ProgramData`; Unix: `/var/run` with the
  temp dir as fallback) and confirm every instance can *write* it — a low-privilege service account
  needs the ACL granted. Otherwise choose a per-user lock deliberately, and say that one machine then
  runs one instance per account.

## Assembly discovery

- **`MetadataLoadContext` is usually the wrong tool.** It reads metadata without executing, but:
  - `typeof(T).IsAssignableFrom(mlcType)` is **always false** across contexts — MLC types are not
    runtime types. Matching must be name-based, which is a heuristic, not interface identity.
  - `PathAssemblyResolver` given only a plugin folder throws: MLC needs the core assembly and the
    framework reference set (`typeof(object).Assembly.Location`) to resolve BCL references.
  - It only *pre-filters* — real runtime types are still required to register anything.
- **The real fix for "one bad assembly aborts the scan"** is one real load plus
  `ReflectionTypeLoadException` handling:
  `catch (ReflectionTypeLoadException ex) { return ex.Types.Where(t => t != null)!; }`. That also
  survives a single bad *type*, which a per-assembly `catch` does not. Log skipped assemblies — a
  silent `catch {}` is what hides the failure that caused it.

## AssemblyLoadContext overrides

- **Defer contract assemblies to the default context**, or an `IModule` / `IServiceCollection` coming
  from a plugin is a *different* `Type` from the host's and `IsAssignableFrom` fails silently. Keep a
  tight allow-list: the host assembly plus the `*.Abstractions` packages the host and plugin both
  implement against.
- **Do not blanket-route every `System.*` / `Microsoft.Extensions.*` to the default context.** A
  plugin that ships its own version of a package the host lacks then fails instead of using its own
  copy. Try the default context first
  (`try { return Default.LoadFromAssemblyName(name); } catch (FileNotFoundException) { }`), then fall
  back to the plugin folder.
- **`AssemblyDependencyResolver` needs a `.deps.json`** next to the entry assembly. In a fictional flat plugin folder without one, probe the folder explicitly or ship a `.deps.json` with the entry assembly.

## DI: isolation vs keyed services

- **Keyed services are not container isolation.** `AddKeyedSingleton` registers several
  implementations in the *same* `IServiceProvider`; it does not create a per-module child container.
  When per-module isolation is a real design strength, keep building the per-module provider and put
  the scanning library *inside* it — do not replace it with keys on a single root. If isolation is
  genuinely being dropped, record that as a deliberate trade-off, not an implementation detail.
- **Endpoint ownership determines DI scope.** In a hypothetical host-owned server, endpoints resolve from the host provider; in a plugin-owned server, they resolve from its provider. Choose deliberately and test service visibility and ownership.

## Config: discovery vs per-module DI isolation

- **Validate metadata across provider boundaries.** In a fictional plugin, register a metadata instance implementing `IExampleMetadata` before scanning descriptors. Type and factory descriptors may not expose an instance before provider construction; resolve them at the appropriate stage or reject them explicitly. Validate each resolved value for null before use, and decide which provider owns it.

## Config: file lifecycle

- **Repair configuration per section.** In a fictional multi-tenant file, preserve valid tenants when one section is invalid; distinguish absent sections from corrupt ones. Back up before repair, validate the merged document, and serialize atomic writes.

## Config: write-back / partial update

- **`System.Text.Json` has no `PopulateObject`.** The replacement must be specified, not implied:
  - `JsonNode` deep-merge — objects merge by property; an absent property keeps its current value.
  - **Arrays replace wholesale**, matching Newtonsoft's `PopulateObject` (it does not element-merge).
  - **`null` is a no-op** when the legacy serializer used `NullValueHandling.Ignore`; otherwise a
    client can never tell "clear" from "absent".
  - A type mismatch should reject the whole update rather than partially apply — enforced by
    re-validating the **merged** document against the settings type **before** writing it. "Rejects
    the update" is a claim about a check that has to exist somewhere; name where.
- **Every write is a read-modify-write and needs a lock held across the whole sequence** — read,
  merge, validate, atomic write. Otherwise two concurrent UI edits lose one another. Use a per-path
  in-process lock (one `SemaphoreSlim(1,1)` per resolved path) plus, when a second process can touch
  the same root, an OS file lock. Define the lock in the section that first needs it: a cross
  reference to "the write lock (see above)" that nothing above defines is itself a review finding.
- **Gate who may be written.** A UI write path must check an explicit opt-in flag defaulting to
  **off**; a unified metadata type otherwise lets a browser write dev/admin sections that were
  previously unreachable.

## Options binding by runtime `Type`

- **`AddOptions(Type)` is not an API** — `AddOptions` is generic. Binding a `Type` known only at
  runtime needs either a generic helper (`RegisterExampleSettings<TSettings>`) or reflection over
  `OptionsConfigurationServiceCollectionExtensions.Configure<TSettings>(IServiceCollection,
  IConfiguration)`. Prefer the helper; the reflection route is not trim-safe.
- **Do not call `BuildServiceProvider()` mid-startup** to read config — it builds a second container,
  duplicates singletons, and disposes independently of the host. Enumerate `IServiceCollection`
  descriptors instead and read the root from `builder.Configuration`.

## Hosting readiness

- **`BackgroundService.ExecuteAsync` does not block host startup.** Initialising there lets the host
  report ready before init has run. Use `IHostedService.StartAsync` as the readiness gate.
- **That ordering has a deadlock cost:** a module whose init awaits the server (self-call, SignalR
  callback, health probe) deadlocks the host. Cover it with a test, and split such a module into a
  pre-server and a post-server part rather than blocking `StartAsync`.

## Lifecycle: when each piece runs

Identify the actual lifecycle stages and dependencies in the target application. For example, a fictional host might register services, construct routes, then start workers. Verify when each input becomes available, how route conflicts are handled, whether disabled endpoints remain mapped, and who owns and disposes resources. Test readiness and deadlock risks for the chosen ownership model.

## CLI: System.CommandLine 2.0

- The beta-era API is gone. `SetHandler` → **`SetAction`**, `AddOption` → **`Options.Add`**,
  `GetValueForOption` / `GetValueForArgument` → **`ParseResult.GetValue(option)`**. A blueprint
  written against the betas will not compile against 2.0 stable.

## CPM and package versions

- **Version per package per TFM, never per family.** `Microsoft.Extensions.*` diverge *within* one
  TFM (on .NET 8 most sit at `8.0.0`/`8.0.1` while `Diagnostics.HealthChecks` tracks the runtime at
  `8.0.31`), and a NuGet package version is not the runtime/SDK servicing number.
- A multi-targeted project needs `PackageVersion` items split into
  `Condition="'$(TargetFramework)' == '<tfm>'"` groups, or one version is resolved for every TFM —
  the classic "net9/net10 both pinned to 8.0.0" bug.
- **AOT/trim:** reflection-based scanning (a scanning library, `Assembly.GetTypes()`) is **not**
  AOT-safe, whatever isolation context wraps it. Claim "AOT-safe" only for a fully source-generated
  registration path.
