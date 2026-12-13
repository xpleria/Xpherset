# Performance Benchmarking in a Phase Scope

classification: [ATTN-PUBLIC]

A performance criterion is not operational until the scope defines its workload, timed boundary, statistical summary, and failure rule. The point is to compare realistic workload—not to choose easy inputs or tune the scenario until it passes.

## Define the case

For environments or implementations being compared:

- Benchmark each independently with the same fixed workload units and input policy where applicable.
- Specify the representative configuration, asset settings, and expected workload/counts for each case. Base them on the intended product density/profile, never on values selected to meet the performance limit.
- Freeze and record workload inputs before timing. Counts may differ between cases when their intended content differs; comparability does not require forcing identical content.
- Record runtime/build configuration and the reference execution environment so a result can be interpreted and reproduced.

## Bound the timed section

Name the exact operation and timer start/stop points. State each included stage. For example, spatial generation may time a single workload unit and its included stages.

Explicitly identify excluded costs, typically object/grid construction, initialization, file/resource loading, rendering, presentation, signatures, and post-generation processing. Do not claim "generation time" if the timer includes setup or display work without saying so.

## Handle warm-up and caches explicitly

Document whether process startup, resource loading, and runtime warm-up are measured or excluded. A defensible pattern is:

1. Load definitions/resources and construct the generator/grid outside the timer.
2. Run one unmeasured generation per case and report it separately to expose first-run effects.
3. For measured samples, use fresh generation state so a completed-result cache cannot turn generation into a cache lookup.
4. State which process-wide/resource caches intentionally persist between samples and which state is reset.

Do not label a result cold or warm without specifying what was cached. If first-run latency matters to the product, report it separately rather than hiding it in or mixing it with the steady-state distribution.

## Choose and report statistics

Set the repetition count before measurement; choose enough samples for the requested tail statistic to be meaningful. Report at least the median and maximum when the scope requires them, and report p95 when specified or useful. Name the percentile estimator (for example, nearest-rank) so results do not vary by library convention. Report first-run warm-up separately.

Apply the pass/fail threshold only to the statistic the owner selected. If the owner says the threshold applies to the median, maximum and p95 are supporting evidence, not additional gates. Keep a desired optimization target distinct from the hard test threshold; a target is not a pass criterion unless explicitly made one. Threshold changes require explicit owner approval against the measured scenario, not an automatic edit after a failing run.

## Avoid invalid extrapolation and define memory gates

A benchmark supports claims only about the operation, workload, and timed boundary it actually measures.
Do not transfer a threshold across different operations or infer large-world scalability from a small-workload
run. When an existing result is used to motivate a new budget, state the workload mismatch and label the
new number as proposed—not as a measured requirement. For layered systems, measure component and combined paths separately when attribution matters. Freeze fixtures, input order, and counts; include representative and boundary inputs. Spatial fields are one optional example.

Predeclare the number of independent process runs and the pass rule (each-run gate or aggregate). Report
every run and its range; never discard a slow sample because it is inconvenient. Rerun only for a documented
host or harness failure, retain the original result, and rerun only the failed stage when prior-stage artifacts
remain valid; do not tune the workload or relax a limit after seeing results without owner approval.

A memory gate must name the host, metric (peak versus retained), query count, spatial extent, warm-up,
repetition, and cache policy. For retained-memory deltas, take the baseline after setup but before the first
query, then specify the exact post-query snapshots; count persistent caches/results and distinguish released
transient allocations. Verify that the chosen engine monitor is available and updates at a suitable cadence.
For example, Godot 4.7 documents that some `Performance` monitors return zero in release mode and may lag by
up to one second ([reference](https://docs.godotengine.org/en/4.7/classes/class_performance.html)); do not use
such a monitor as the sole instrument for a short batch. Prefer a named, external process-level metric when
needed. Calibrate it in a separate process with a controlled retained allocation and verify process identity
and snapshot cadence before trusting a zero or small delta; zero at checkpoints means no net retained increase
at those snapshots, not absence of transient or peak allocations. If a parent waits for a child-written marker
while capturing stdout through a pipe, drain the pipe concurrently (or redirect it), because a full pipe can
block the child before it writes the marker. If no reliable measure is available, label the numeric cap unmeasured and offer structural evidence
of bounded/no retained state for owner review—never report that fallback as a numeric pass. If no comparable
memory baseline exists, treat any numeric cap as an owner-approved proposal, not an empirical fact; record the
measurement method before implementation.

## Scope review checklist

Before approving a benchmark gate, confirm the scope states:

- Cases, workload units, input policy, and representative inputs.
- Representative settings and counts, with their source/rationale.
- Exact timed operation, included stages, excluded setup/render costs.
- Warm-up, first-run reporting, cache behavior, repetition count, summary statistics, and percentile method.
- Which statistic has the threshold applied, the threshold value, the separate target value, and the failure/adjustment process.
- That workload inputs are not selected or changed to force a pass.

Owner-approved protocol decisions and agent-proposed operational assumptions must be labelled separately. An agent may recommend a concrete repetition count or fixed seed, but must keep it visibly proposed until the owner approves it.