# Reading the progress of an implementation in flight (read-only)

classification: [ATTN-PUBLIC]

For when the deliverable is *"here's how it's going"* — no implementer report, no
reviewer's list, and an explicit instruction not to touch the tree.

## The shape of the job

You are inferring state from a working tree, not judging a finished change. Three
questions, in this order:

1. **What actually runs right now?** (execute it — do not infer)
2. **Which layer of the plan is the real gap?** (the named feature may not have started)
3. **What is queued next?** (scaffolding created ahead of the work is the tell)

## Step 1 — Baseline, as a receipt

```bash
git status --short
git branch --show-current
git log --oneline -12
git diff --stat HEAD
```

Save complete status, staged and unstaged diffs, and the untracked-file inventory. Compare the full receipt after inspection.

A branch name is a claim about intent, not the tree: a fictional `feature/export-csv` branch might contain only a `.gitkeep` in its implementation folder.

## Step 2 — Run the suite before reading a single source file

The single most valuable thing an inspection produces is a red test with a named line.
Everything else is inference. Execute first.

The floor of every layer is the empty-directory check — an empty tracked folder means
that layer has not started, however much prose exists about it:

Discover relevant source and test roots in the target repository and inspect their contents, including empty tracked folders.

## Step 3 — Triage a failure: typo, or model error?

When a test fails, the reportable finding is the *mechanism*, and it is usually a
modelling error rather than the off-by-one it looks like. Work outward from the test
assertion to the domain source of truth before naming a cause:

1. The exact assertion text and line number (from the runner, not from reading the test).
2. The implementation's state variable that the assertion contradicts.
3. **The authoritative spec** — for a rules engine this is the rules document, never
   the neighbouring tests or the implementation's own doc comment. A test and an
   implementation can agree with each other and both contradict the spec.
4. Which of the two is wrong, stated as a fact with a citation.

In a fictional N-worker rotation, assert the actual assigned worker against an independently computed expectation, not merely a status flag.

## Step 4 — Latent defects on unexercised paths

A function no test reaches can hold a defect the suite cannot see. Report it as
*latent*, separate from the failures — do not blend it into the same list, because the
user triages the two differently.

Language-specific: a reserved word used as an identifier parses in some scopes and not
others, so "it parsed here" is not evidence it is legal elsewhere. Grep for the keyword
rather than trusting the one call site that compiled.

## Step 5 — Name the gap in the layer the feature is *named* after

The report's headline is the distance between the branch's promise and the tree. Lead
with: rules layer built and covered / the engine layer the mode is named after is still
empty / UI is a layout prototype reading no state. Then the evidence: per-layer file
counts, test counts, and the folder that was pre-created for the next task.

## Step 6 — Separate scaffolding that anticipates work

A tracked empty test folder that is *already wired into the runner config* is a queue
marker, not scaffolding. Reading the runner config turns a guess about priority order
into a fact, and it is cheap:

```bash
cat .gutconfig.json 2>/dev/null || cat pytest.ini setup.cfg .rspec 2>/dev/null
```

The inverse is also reportable: a folder that exists but is absent from the runner
config will never execute, however many tests land in it.

## Later snapshots: what changed since the last look

For a follow-up, compare the present tree with the previous snapshot. Take the receipt again, then:

```bash
git status --porcelain=v1 -b               # branch + ahead/behind + modified + untracked
git log --oneline -8                       # what got committed since last time
git diff --stat HEAD                       # the uncommitted shape
git ls-files --others --exclude-standard   # untracked, including stray probes
```

Read the untracked new files whole (they *are* the feature; a diff only shows the
edits) and read each modified file's diff for what **changed**, not for what it
contains. Then report in three blocks — committed since last time / new in-flight
feature / modified surfaces — plus a separate **defects recorded, not raised** list.

**Re-check every finding you held from the previous round, by site and not by
line.** A file rewritten by the implementer moves every line number, so a held
defect cited at its old line reads as fixed when it is untouched. Grep the defect's
*identifying token* (the function name, the call site) and state plainly whether it
survived — "still the same defect, unfixed" is a finding the user cannot get any
other way, because they chose not to interrupt the implementer. Equally, name a
held defect the implementer *did* fix, with the file:line that changed, or the user
carries it forever.

## High-yield defect classes in an uncommitted diff

Four that cost one grep each and are invisible to a green suite:

- **A missing decision citation.** Look up a fictional key such as `ADR-0420` in the target project’s decision index.
- **A generated setting contradicts a source comment.** For example, check whether a fictional `enable_cache` default agrees with the documented behavior.
- **Harness and tool scripts sit outside the test suite, so a parse error there is
  invisible to green.** A diff that re-indents a control block in a screenshot tool,
  capture script, or CLI entry point breaks that whole file's parse and no test ever
  loads it. Read the diff's whitespace, not just its added lines.
- **Throwaway probes the ignore file does not cover.** A `probe_*.gd` left in the
  working tree is one `git add -A` from being committed, dragging its generated
  `.uid` sidecar with it. Check the ignore file instead of assuming the convention
  covers it.

## Read-only discipline

- Run tests only within the authorized write scope; use an isolated copy if they can generate files.
- Do **not** fix an obvious one-line defect you found, however certain the fix. In a
  read-only inspection the defect *is* the deliverable — a fixed tree destroys the
  evidence the user is asking for and the receipt you just took.
- Say plainly at the end what you did not touch.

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
