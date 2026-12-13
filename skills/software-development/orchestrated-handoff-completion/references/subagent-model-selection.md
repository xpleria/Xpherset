# Subagent model selection and bake-offs

classification: [ATTN-PUBLIC]

## Switching the child model

- Prefer a supported per-task model route when available. Otherwise use isolated approved profiles; verify effective routing through runtime metadata, not a child self-report.
- Probe routing with a trivial verifiable task. Restore prior settings after authorized temporary changes.
- Route bounded work to an authorized alternate when rate-limited.

## Model fit seen in practice

- Audit diffs and tests against the same acceptance criteria for every model.
- Divide large tasks into bounded slices and verify remaining work.

## Running a bake-off between models

1. Use a real roadmap task (not a toy) with measurable acceptance: defaults unchanged, tests added, full suite green, docs updated, local commit.
2. Write ONE brief file in the scratch dir with `{WT}`/`{BR}` placeholders, so every contestant gets byte-identical instructions; each task's context only names the substitutions.
3. Create isolated worktrees from the same verified local commit. Push only when independently authorized and necessary.
4. For a fresh Godot worktree, put `"$GODOT" --headless --path . --import` before the GUT run in the brief, or class_name lookups fail.
5. Dispatch using the supported routing mechanism and verify the effective route for each run.
6. Audit each result yourself: read the diff, rerun the full suite in its worktree, check output equivalence and the docs, and compare against the brief point by point.
7. Report per model: verdict, defects (file:line), wall time, API calls, tokens, estimated cost.

## Per-child time and token usage

Use the configured usage-reporting interface. Label estimates and distinguish unavailable cost data from zero cost.

## Comparison template

- Model: verdict, evidence, duration, usage, estimated cost or unavailable.
- Compare every run using the same acceptance criteria.
- Record deviations and incomplete work.
- Verify expected test counts and detect skipped or unparsed tests.
