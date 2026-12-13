# .NET async-migration traps

classification: [ATTN-PUBLIC]

Semantic regressions that survive a mechanical async sweep. Every item here compiles
clean, passes every signature-conformance check, and is invisible to blocking-call greps.
Run this list against any sync→async rewrite. Verify each against the actual source and,
where the claim is behavioural, prove it with a probe (`references/change-validation-by-probe.md`).

## Mechanical sweep (do these first, exhaustively)

```bash
# Blocking / sync-over-async — exclude build output or bin/obj drowns the results
grep -rn "\.Result\b\|\.Wait(\|GetAwaiter()\.GetResult()\|async void\|Task\.Run(\|lock (\|Thread\.Sleep" \
  --include=*.cs src/ test/ | grep -v "/obj/\|/bin/"

# Confirm the analyzer guardrails are enabled AND actually firing
grep -rn "CA2007\|CA1849\|VSTHRD\|WarningsAsErrors\|TreatWarningsAsErrors" \
  --include=*.props --include=*.csproj --include=.editorconfig .
```

Every `Task.Run` hit needs one of: a justification, or removal. See trap 4.

## Trap 1 — `lock` → `SemaphoreSlim` silently loses reentrancy

The single highest-yield finding in an async migration, because it converts *working code*
into a *deadlock* with no compile error and no warning.

`Monitor` (what `lock` uses) is **reentrant**: the same thread may re-enter. `SemaphoreSlim`
is **not**. Any code path where a callback invoked inside the critical section calls back
into another gated method on the same object used to work and now blocks forever.

Typical shape: a provider method takes the gate, then calls a state-provider hook; a
consumer's override of that hook calls a public provider method. Nothing in the
abstraction signals the hazard, so consumers cannot see it coming.

When you find it, check whether the code *documents* the hazard — a comment warning
overriders not to call public methods usually means the author already hit this. The
finding is then not "this deadlocks" but "this is a breaking behavioural change shipped
without being declared as one." Check the changelog: a release listing only signature
changes, while silently changing locking semantics, is a defect in its own right.

Fixes, in order of preference:

- **An `AsyncLocal<bool>` reentrancy flag** restores the old semantics without dropping the
  async gate. Guard *every* gated entry point — the `void` and the `T`-returning overload
  both, or the unguarded one still deadlocks:

  ```csharp
  private readonly AsyncLocal<bool> gateHeld = new();

  public async Task ExecuteThreadSafeAsync(Func<Task> action, CancellationToken ct = default)
  {
      if (this.gateHeld.Value)                      // reentrant: same flow, already inside
      {
          if (action is not null) await action().ConfigureAwait(false);
          return;
      }

      await this.gate.WaitAsync(ct).ConfigureAwait(false);
      try
      {
          this.gateHeld.Value = true;               // flows into awaited children, so nested calls see it
          if (action is not null) await action().ConfigureAwait(false);
      }
      finally
      {
          this.gateHeld.Value = false;              // reset before Release
          this.gate.Release();
      }
  }
  ```

  The flag is an instance field, so it cannot leak across providers. Its one cost: a nested
  flow that escapes onto a new task inherits the flag and skips the gate, where `Monitor`
  would have blocked — strictly better than a hang, but fatal once a background worker is
  started from inside the gate (trap 9).
- Keeping `lock` for a genuinely sync fast path.
- If you change neither, documenting the hazard loudly is the minimum.

Whichever you pick, the changelog must declare the locking change as *behavioural*.

## Trap 2 — `Action<T>` overloads that cannot do what their name implies

An overload taking `Action<IEnumerable<T>>` invites the caller to filter by mutating the
collection it is handed. If the implementation passes a read-only view, LINQ deferred
execution, or a throwaway single-item list, the documented usage **throws or silently
does nothing** while the signature and XML docs advertise it as working.

The `Func<IEnumerable<T>, IEnumerable<T>>` sibling is almost always the only honest
encoding. When both exist, the `Action` overload is a trap: recommend deleting it and its
interface declarations rather than fixing the implementation, because the shape itself is
the defect.

Probe it with the caller's most natural usage and assert the item is actually gone.

Deleting one is a multi-file edit; do it all in one pass or the build breaks halfway:
the interface declaration, the abstract declaration in the base class, every `override` in
every implementation, any helper left reachable by nobody (an `ExecuteQueryInternal` that
only that overload called), and the mirror interface declaring the same shape. Grep the
*symbol* across `src/` and `test/` first — an unused interface with no implementers still
declares the method and still fails to compile against the trimmed contract.

## Trap 3 — overload explosion instead of an options record

When a method family has many overloads that only vary by which optional argument is
supplied, collapsing them into one `sealed record` of optional members (e.g.
`QueryOptions<T>(int Count = 0, DateTime? LastUpdated = null, Func<,>? OrderBy = null, ...)`)
is the correct endpoint. Six async overloads that forward to each other is a migration that
made the API worse.

## Trap 4 — `Task.Run` around synchronous I/O is not async

`await Task.Run(() => File.Move(...))` adds a thread-pool hop and does **not** make the
syscall non-blocking — the work still occupies a thread. It is async-over-sync wearing a
cost. Either use the real async API (`File.ReadAllBytesAsync`, `await using` streams) or
leave the call honestly synchronous with a comment. `Directory.CreateDirectory`,
`Directory.Exists`, and `File.Move` have no async form; wrapping them in `Task.Run` is
worse than calling them directly.

Watch for the inconsistency where one call site in a file is `Task.Run`-wrapped and its
neighbour two lines away is left sync — that means the sweep was mechanical, not reasoned.

Removing the wrapper can leave a method with no `await`, which is `CS1998` (a warning, an
error under `TreatWarningsAsErrors`). Drop `async` and return `Task.FromResult(...)`,
keeping the `Task<T>` signature so callers and overrides are unaffected, and keep
`ThrowIfCancellationRequested()` at the top so the token is not swallowed.

## Trap 5 — suppression comments that are factually wrong

`#pragma warning disable CA1849` justified by "this API may not exist on all target
frameworks" is checkable: read `<TargetFrameworks>` and check the API's actual introduction
version. A suppression that is wrong hides a real API on some TFMs and misleads the next
reader. Prefer conditional compilation (`#if NET8_0_OR_GREATER`) over a blanket pragma.

Better still, check whether the call is needed at all: a `Cancel()` inside a dispose path
whose doc comment promises "in-flight batches are not lost" is usually the wrong mechanism
(see trap 7) — deleting it removes the suppression, the pragma, and the defect together.

## Trap 6 — unrequested behavioural inversions

Renaming a parameter while flipping its meaning (`excludeRelatedEntities` →
`includeRelatedEntities`) is a silent semantic change wearing a clarity fix. Correct as a
rename, dangerous as a *migration*: every call site keeps its old argument and now means
the opposite. It must be called out in the changelog, not slipped in as a rename.

## Trap 7 — silent drops in shutdown/drain paths

An unbounded `Channel<T>` whose writer is completed by a `Flush()`/`Dispose()` cannot be
written to again — every subsequent `TryWrite` returns false and the item is **silently
lost**, because `TryWrite`'s bool return is usually ignored. If drain-on-shutdown is a
requirement, the doc comment promising "in-flight batches are not lost" must be checked
against the actual ordering: cancelling the token source *before* draining discards exactly
what the comment claims to protect. Also confirm the consumer loop cannot die on a single
bad batch (it needs a catch-and-continue, not just a try/catch that exits).

Fixes:

- **Terminal `Flush` must be loud.** Track a `bool isCompleted`; make `Flush()` idempotent
  and have `EnqueueAdd` *throw* (`InvalidOperationException`) once completed, instead of
  letting `TryWrite`'s false return vanish. Update the interface doc to say so.
- **Dispose drains, it does not cancel — but "drain" must be BOUNDED.** Complete the writer
  and `await` the consumer task; do not cancel the token first. Cancelling first aborts the
  delay/read/write the doc comment promises to protect and loses exactly the in-flight batch.
  This also deletes the `Cancel()` and its suppression from trap 5.

  Deleting the `Cancel()` is necessary but **not sufficient**: it removes the only escape
  hatch, so a provider that does not observe its token (a blocked DB call, a dead socket, a
  `TaskCompletionSource` that never completes) makes `DisposeAsync` hang forever. Never
  propose `Cancel(); await task;` as the fix either — the final `await` is exactly as
  unbounded as before, and it fails against the same provider. The correct shape is a bounded
  three-stage shutdown:

  ```csharp
  this.Flush();                                   // terminal; consumer drains then exits

  // stage 1: give a well-behaved provider time to finish its in-flight batch
  if (await Task.WhenAny(this.queueProcessorTask, Task.Delay(this.DrainTimeout)) == this.queueProcessorTask)
  {
      await this.queueProcessorTask.ConfigureAwait(false);
      return;
  }

  // stage 2: cancel as a BACKSTOP, then allow it to observe that
  await this.cancellationTokenSource.CancelAsync();          // #if !NET8_0_OR_GREATER → .Cancel()
  if (await Task.WhenAny(this.queueProcessorTask, Task.Delay(this.DrainTimeout)) == this.queueProcessorTask)
  {
      await this.queueProcessorTask.ConfigureAwait(false);
      return;
  }

  // stage 3: it ignores cancellation — stop waiting, but keep watching for a late fault
  this.Logger.LogWarning("Consumer ignored cancellation; shutdown will not wait for it.");
  _ = this.queueProcessorTask.ContinueWith(
      t => this.Logger.LogError(t.Exception, "Consumer faulted after shutdown was abandoned."),
      CancellationToken.None, TaskContinuationOptions.OnlyOnFaulted, TaskScheduler.Default);
  ```

  Expose the grace period as a settable property (e.g. `TimeSpan DrainTimeout`) and document
  that shutdown waits *at most twice* it. The `OnlyOnFaulted` continuation is what keeps the
  abandon safe — without it the abandoned task's exception is unobserved.

  **Probe this with a provider that deliberately ignores its token.** A test using a
  well-behaved provider passes even when the hang is present, so it is not a discriminator
  for the bounded-shutdown property.
- **A fault before the first `try` is unobserved.** `Task.Run(consumer)` in a constructor is
  fire-and-forget: if the loop throws before its first `try`, the task faults with nobody
  watching until dispose. Wrap the whole consumer body in a `try/catch` that logs (the task
  then never faults), or give the caller an explicit `Start()` to own.
- A per-batch `catch` must *continue* the loop, not exit it.

## Trap 8 — an "advisory" external cancellation token that cancels nothing

A `SetCancellationToken(CancellationToken)` that only stores the token and polls
`IsCancellationRequested` at a loop boundary looks like cancellation but propagates nothing.
Worse, the loop still passes its **own** token source to the awaited work, so a host that
cancels expects the pending operation to be interrupted and instead observes nothing until the
current item finishes — exactly the responsiveness the API was added to provide.

Link it instead of polling, and dispose the previous registration so repeated calls don't leak:

```csharp
public void SetCancellationToken(CancellationToken cancellationToken)
{
    this.cancellationRegistration.Dispose();
    this.cancellationRegistration = cancellationToken.CanBeCanceled
        ? cancellationToken.Register(static state => ((CancellationTokenSource)state!).Cancel(), this.cancellationTokenSource)
        : default;
}
```

Once linked, the per-iteration poll becomes dead code — delete it. Dispose the registration
(`DisposeAsync`) before disposing the source, or a late host cancellation throws on a disposed
CTS.

**Probe it with a provider that blocks until its token is cancelled.** Measure the time from
external cancel to the blocked call returning; a stopwatch assertion is the discriminator.
Asserting only that "dispose eventually completes" passes without the link.

## Trap 9 — a background worker started inside the gate inherits the `AsyncLocal` flag

`Task.Run` captures the current `ExecutionContext`, so a worker first started from inside a
gated method (lazy start on the first enqueue of a notification queue) carries `gateHeld == true`
for its whole life. Every callback it runs that calls back into a gated method then skips the
gate and races the next writer: no deadlock, no exception, silently interleaved writes.

Start the worker under `using (ExecutionContext.SuppressFlow()) { worker = Task.Run(...); }`.
Probe: a receiver that writes back into the provider while many writers run concurrently, with
the gated hook counting concurrent entries (`Interlocked.Increment` > 1 = overlap). Remove the
`SuppressFlow` and confirm the probe fails — a version that passes either way proves nothing.

## Trap 10 — initial snapshot vs. ordered change events (real-time sync, change feeds)

A hub/feed that sends a new subscriber "the full list" on connect and broadcasts change events
from a separate queue has a lost-update window: a write lands after the snapshot is read, its
event reaches the client before the snapshot, and the stale snapshot then replaces the store.
The client contract "events before the initial list are applied, then the list replaces" does
not save it. Review every connect/subscribe path for this, especially subagent-written ones.

Fix on the server: read the snapshot inside the write gate and deliver it **through the same
ordered queue** as the events (e.g. an `IOrderedSnapshotSource<T>.DeliverSnapshotInOrderAsync`
that enqueues the send), and have the connect handler await that delivery. Every event before
the snapshot is then already in it, every later one comes after it. Probe deterministically:
block the queue with a hand-enqueued pending task, write, connect, assert nothing arrives, release,
assert the order `Added(1), InitialList[1], Added(2)`; then disable the fix and watch it fail.

## Coverage is the finding

After the mechanical sweep, ask **which changed subsystems have zero direct tests**. In a
typical migration the in-memory layer has a suite and the database layer, the entity table,
and the queue processor have none. Every defect above lives in that untested region. Naming
the gap converts a bug list into a prioritized recommendation, and it is the honest
explanation for why the suite stayed green.

Report the pre-existing test count and pass status as the verified baseline, and note when
the layers carrying the risk are the ones with no coverage at all.
