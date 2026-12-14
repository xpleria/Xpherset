# Model scouting: recipes

classification: [ATTN-PUBLIC]

## Isolated research

Write the brief in the configured scratch directory, run the chosen candidate in an isolated profile, compare it with the approved baseline and record verified results in the team tracker.

## Configurable model watch

Choose providers and watch frequency. Fetch their current model lists and pricing, record a baseline, then compare subsequent results against it. Alert on relevant additions, removals or changes to terms for the `<baseline-model>`. Measure requests per run and check them against the active limit. Schedule and configure delivery using the scheduler available to the installation; avoid claiming alerts are free without checking current terms.

## Local-model benchmark

Choose a weights directory with sufficient free space and select a consistent runtime for comparisons. Supply benchmark, conflict-check and cleanup commands for that runtime; local drivers are not included. Run the same seeded tasks with known answers on the baseline and candidate under matched hardware, settings and output budgets. Record quality, latency and resource use for both. Read failures as well as scores and distinguish output-budget exhaustion from incorrect answers. Check that the process exits and GPU memory is released after each run.

## Long maintenance jobs

Book a configured maintenance window with a hard cutoff and a follow-up report. Check for conflicting workloads before starting. Ensure the chosen scheduler's timeout and process-lifecycle behavior support the run; if a detached hand-off is necessary, use a tested launcher and verify it started. Record completion, exit status and logs; investigate a missing completion marker before rebooking. Better: read the log a minute after the start and confirm the first results are there.
