---
classification: [ATTN-PUBLIC]
name: orchestrated-handoff-completion
description: Use when told to orchestrate project work via subagents.
version: 1.1.0
---

# Orchestrated handoff completion

Class of task: the orchestrator analyses and delegates rather than implementing features directly; shared setup and fixtures are permitted within the agreed boundary.

## Orchestrator ownership rules

- Agree on delegation boundaries up front; delegate suitable work and retain oversight.
- Do the important reading yourself: the brief, requirements, decision records, AGENTS.md, and progress/unknowns pages. Never delegate understanding of the task.
- Audit periodically: read the subagents' code and docs yourself, not only their self-reports.
- Take over work when appropriate and within the agreed boundaries.
- A tool denial does not confer authorization. Obtain approval or report the block.
- If design is reserved for the orchestrator, delegate implementation against the approved design and verify deliverables against their configured formats and acceptance criteria.
- Capture lessons in the current repository’s documented lessons directory and format.
- Make delegated low-stakes decisions and record them; obtain approval for actions outside the authorized scope.
- When an owner steers a prototype in scoped phases, or a stage runs through parallel subagents on one checkout, load skill `owner-led-prototype-phases`.

## Readiness investigation (before an independent build-and-deploy run)

When asked to check readiness, verify external dependencies empirically and report blockers with options and recommendations. See `references/deploy-readiness-probes.md`.

1. Read the docs. Follow the project’s documented precedence where available; otherwise surface unresolved authority conflicts.
2. Check the git state: current branch, commits not on the remote (`git ls-remote origin` against local refs; a `remotes/origin/*` tracking ref can be stale), and whether the accepted work is merged into the branch a deployer would use.
3. Check the toolchain versions and free disk space.
4. Use approved read-only authenticated calls for private targets; separately test DNS and HTTPS for public endpoints.
5. Report: verdict first, then a numbered list of blockers (context, options, recommendation), then what you will decide yourself.

## Foundation audit (when the owner asks whether subagents laid a proper foundation)

Inspect tracked files, entry points, CI, deployment, secret handling, origin restrictions and cross-cutting requirements. Report gaps and planned remedies.

## Release-readiness assessment

Check the plan, open items, decisions, device coverage, legal requirements, hosting constraints and known defects. Separate launch blockers, owner decisions and polish.

**Owner sign-off:** identify implemented defaults and stale records; group decisions by feature area and mark approved only those explicitly approved.

**Accessibility pass:** agree on design constraints first, then test accessibility with automated tools and manual keyboard and browser checks.

## Research capability check

Probe the configured research backend with a real task and report fallbacks and evidence. Restore prior provider and model or route after temporary overrides; verify the child’s actual model in its completion header. See `references/subagent-model-selection.md`.

## Procedure

1. **Resolve the project.** Use documented repository mapping if available, otherwise use the supplied repository. Read the handoff, progress, requirements and repository instructions before dispatch.
2. **Parallel streams get separate worktrees.** Give each writer an authorized isolated worktree and disjoint file ownership. Use the project’s integration branch; obtain authorization before committing, pushing or merging shared setup. Agree on module APIs and shared fixtures before dispatch and test them against the contract.
   **Codegen waves:** require golden-file tests, compilation where toolchains are available, and override tests. Report skipped checks and add missing toolchains to CI.
   **A module agent reporting gaps:** verify the gaps, arrange focused fixes with failing-first tests, and pass the next wave only verified interface assumptions, integration requirements and known gaps with file references.
   **Extending a shared interface:** identify and update all implementations and adapters, then verify the contract before dispatch.
   **Merging a module wave:** review and merge each branch, run the integrated checks, and pass verified interface assumptions, integration requirements and known gaps with file references to the integrator.
   **Removing worktrees:** verify the branch is merged and choose a cleanup method supported by the current shell, permissions and timeout. Preserve unmerged work and report blocked cleanup.
   **Parallel UI agents:** agree on design tokens, component boundaries and service APIs before dispatch.
   **Process-boundary split:** agree on and test a shared interface before dispatch. Use the application’s documented smoke-test flag to exercise packaged behavior.
   Keep audit notes and worktree mappings in the documented handoff location or an agreed scratch file.
   **Library runs:** use the repository’s documented merge gate and integration branch for preauthorized work. Review each branch, run the combined gate, and exercise the real integration path.
3. **Split by file ownership, not by step.** One writer per file; list the files each implementer may touch and forbid the rest (including `agent-docs/` and `docs/`, which a later docs agent owns). Concurrent writers on different files are fine if told to retry on `index.lock` and to commit with `git add -- <path>`.
4. **Run read-only reviewers in parallel with the implementers.** Tell them to read from git objects at a fixed commit (`git show <base>:<path>` vs `<after>:<path>`), because the working tree is moving; they return paste-ready tables and any new defects. Defects found are recorded (file:line, severity), not silently fixed beyond the step's scope.
5. **Owner decisions:** apply a fallback only if explicitly authorized; label defaults distinctly from approved decisions and update superseded records.
6. **Never cross reserved gates.** Before approving a Render Blueprint, inspect the exact current plan, workspace and resource actions, and obtain authorization for it. Treat Blueprint auto-sync and service auto-deploy as separate gates. After approval, read back state and verify deployment health.
   **Client-only changes:** follow the approved review and deploy gate. Verify the served asset fingerprint and behavior before requesting confirmation.
   **After a deploy-branch merge:** verify CI status, the release commit, live deployment and changed behavior. Coordinate client and server releases.
7. **Docs agent after the code lands.** It records commit hashes (verified with `git show --stat`), review verdicts, defaults, new findings and re-scored progress (labelled an estimate), without writing sign-off.
8. **Push + PR agent last.** Use documented tooling and approved secret storage. Verify remote HEAD and read back PR state and target; do not merge without authorization.
9. **Final report to the user:** what landed, defaults applied, what is still open. When asked for open decisions, give per item: context, options, recommendation, and what is already defaulted.

## Schema-dependent decisions

- Check an authorized schema or snapshot before defaulting a schema-dependent decision; report only necessary fields.
- Leave decisions open when required evidence is unavailable.

## Versioned release loop

**Release authorization:** deploy only when explicitly authorized. Verify the documented release marker or deployment record and separately test the live service.

Per version, use bounded briefs, reserve capacity for verification and record remaining scope. Then:
1. Audit the diff yourself (`git diff main..HEAD --stat`, read the key files); send scope gaps back to a subagent on the same branch, accept reasonable deviations explicitly.
2. Rerun the full suite at final HEAD and check the test count.
3. Export at final HEAD and exercise the end-user action in a real browser at representative viewport sizes. Measure from action to first visible result and compare timings under equivalent conditions.
4. Deploy and verify the deployed commit and version using the documented release marker, or the deployment record if no marker is served; verify a live load.
5. Follow the approved PR, merge and tagging process. Read back the remote refs and verify the release commit.
6. Keep a scratch `pending_edits` notes file for findings from live checks that belong to later versions; fold them into the next brief.
7. Record independent acceptance evidence, visual review and unmet targets before merge.
   **Visual review:** inspect representative captures and turn findings into measurable targets, with appropriate controls.
   **Measurement displays:** verify labels, units and representative outputs against source data.
   **Default screens:** inspect the first screen and record unmet visual targets against the agreed acceptance criteria.
   **Repeated artifacts:** diagnose their structural cause and compare candidate remedies.

8. **Conformance:** verify domain invariants, separate sourced thresholds from exploratory measurements, require positive controls and record unmet targets.

9. **Milestone close:** record exit criteria and unmet items; verify promoted documentation against source and check links.

Follow the authorized ordering of deployment, merge and tag.

**Owner decisions:** state visible trade-offs and clarify ambiguous approval. Use a timeout default only if preauthorized.

**Ambiguous answers:** clarify any interpretation that changes authorization or material scope.

**Architecture trade-offs:** explain user-visible benefits and costs, then document the decision.

**Design-heavy steps:** choose a model suited to design work, evaluate options against constraints, and distinguish recommendations from approved decisions.

**Auditing a plan with an adversarial subagent:** record a verdict per finding (ACCEPTED / PARTLY / REJECTED / NOTED, with the reason or the change) in an audit-record page committed next to the plan; reject findings that ignore a later owner authorisation, citing the decision that records it.

## Working beside a separately run implementer agent

When another agent (its own session, which the owner briefs by hand) builds in the same repo:

- Keep your work in an authorized separate worktree; use the project’s integration branch and merge only with authorization. Never switch the other agent’s checkout.
- Put the handoff in the receiving task record, with settings, limits and reproduction steps.

- If the owner asks for a fix in that checkout by a subagent while the implementer is idle, check
  `git status` is clean and no editor/game process runs, dispatch in place, and tell the owner the
  implementer must not touch the tree until you report the fix landed.
- Provide a paste-ready handoff with the next action, excluded work and outstanding findings.



## Later rounds (owner answers arrive in pieces)

- Reassess open items against new evidence; apply unchanged recommendations only when authorized.
- Answer open questions using current audit IDs and evidence.
- When deploy and smoke tests are authorized, land required code first, back up targets, verify read-back and avoid destructive smoke tests.

## Pitfalls

- **Deploy drift:** verify the intended commit and production baseline before overwriting; preserve backups and report drift.
- If an audit exposes secrets, do not reproduce them; follow the project’s rotation procedure.
- Concurrent writers share one git index: `git commit -m` without a pathspec can sweep another agent's staged file into the wrong commit. Tell each implementer to commit with `git commit -m ... -- <their paths>` (or verify `git show --stat` after each commit).
- **Residual processes:** identify the child’s process, confirm cleanup authorization under the active policy and verify its port is released using host-appropriate tools.
- Test session transitions and any documented preview permissions using independent sessions.
- Pass native absolute scratch paths to native file tools.
- Distinguish pending approval from a timeout and retry only through the supported, authorized path. Never read whole credential stores; use approved status interfaces.
- After a provider-resolution error, check delegation configuration and validate it with a minimal task before redispatching.
- **Every entry in `tasks` needs its own `goal` key**, even when the `context` says everything; a missing one rejects the whole batch (`Task N is missing a 'goal'`) and nothing is dispatched. Write `goal` first in each task object.
- When a decision changes a shared formula, provide one canonical expression and a runnable contract test in the project’s existing harness.
- **Verify subagent self-reports:** compare reports with actual commits and rerun checks at final HEAD. Verify deployed commit and version using the documented release marker or deployment record.
- **Clean-checkout CI:** build every dependency and executable that the test suite imports or starts before running it; stale local outputs can mask missing build steps.
- Test the deployed interface in independent sessions at representative sizes; measure overlap and verify state changes.
- Check every settings allowlist when adding a setting.
- Check workspace dependency aliases and rerun integration tests against current source.
- **Assets located at runtime via `import.meta.url`/`__dirname` (template folders, fixtures, data files) break once the consumer is bundled** (Electron main via webpack, `pkg` binaries): the URL points into the bundle, not the package. When a wave packages such a consumer, the brief must name the fix: copy the asset folders into app resources (`extraResource` / copy step) and pass rewritten dirs in packaged mode. Require proof from the packaged build (list the resources, plus a smoke hook that exercises the assets), not from dev runs.
- **Monorepo builds:** use positive filters, respect configured timeouts and preserve exit status.
- Honor repository secret-handling rules and use approved credential helpers.
- Split push and CI polling into bounded operations; verify the result independently.
- Compare the served asset fingerprint with the local release before claiming deployment.
- **Rerun the child's checks at its final HEAD before accepting.** Completion notices append tails of background processes the child never read; those can predate its last fix (lint errors already fixed) or hide a real failure. Run build/typecheck/test/lint in its worktree yourself, then read the central logic. When the child is still mid-scope, state its unreported claims as its report ("the subagent's run shows N/N") until your own rerun lands.
- Measure a feature toggle matrix before attributing a regression.
- Compare timings under equivalent conditions on representative devices.
- Measure prerequisites and user-visible cost against the actual default path before switching.
- Reset relevant shared caches in cold-path tests rather than weakening assertions.
- Monitor scratch usage and clean up authorized temporary outputs.
- **Moving or renaming a function: grep `tools/` and other non-suite scripts too.** The suite only compiles what tests load, so a capture/measure tool still calling the old method stays broken while the suite is green; fix and commit the tool with the move.
- **CDP CPU throttling (`Emulation.setCPUThrottlingRate`) slows only the page's main thread, not Web workers.** For a load dominated by worker-thread solves it is not a phone emulation; label such numbers 'main-thread throttle' and keep phone timing listed as unmeasured.
- Label fitted parameters and state when they need recalibration.
- **Audit outgoing data:** check that outgoing data passes the same validation as stored data.
- **Review concurrency and real-time code:** derive race and coverage tests from the system’s actual contract and verify that regression tests detect the defect.
- **Dependency advisories:** triage findings, apply only authorized compatible updates, and verify the resulting lockfile, tests and remaining advisories.
- **Steering only reaches a running child.** Run `delegate_task(action='list')` first; a finished child returns "No live subagent". New owner input then goes into a fresh task on the same worktree/branch (tell it what the previous child already committed).
- After interruption, reconcile actual git state, deployment and in-flight work before continuing.
- **Interrupted runs:** reconcile Git state and preserve recovered work. Review it for unrelated or sensitive files and verify it before any separately authorized commit or push.
- **Rerunning a suite while a child works:** use a detached worktree, run the project’s documented initialization and full test suite, then clean up without disturbing the child.
- **Mid-run instructions supersede, not stack:** identify what a replacement instruction supersedes and tell the child how to handle already committed work.
- Snapshot pre-change outputs compactly and verify equality after refactoring.
- **Live-only failure:** compare origin and served responses using authorized, non-destructive requests. A proxy may alter a response; verify the cause before redispatching.
- **"Root cause not explained" from a subagent: check its measurement path against the user's.** Re-read its own numbers for the default mode/style the user actually hits before re-dispatching; a benchmark of a forced or simpler path often explains nothing while the default path's numbers already show the culprit. Name the real path and measured numbers in the follow-up brief.
- **Question your own premises:** require a baseline that distinguishes the proposed cause from alternatives before dispatching a fix.
- **Subagent corrections:** compare the net branch diff with the specification instead of assuming intermediate commits contribute a fix.
- **Slow integration tests:** measure slow cases in the merged suite and change the narrowest justified timeout only after identifying the bottleneck.
- Run the integrated suite and reconcile tests against the approved product rules.
- Check deploy side effects and read back hosting configuration after approved changes.
- Test terminal states and multi-session transitions against approved domain rules, including recovery if supported.
- Allocate disjoint decision IDs before parallel dispatch and reconcile references on merge.
- Include real-device testing and degenerate input cases.
- Verify retention, visibility and rejoin behavior against approved domain rules where supported.
- Base legal copy on verified product behavior and approved wording; test responsive layouts.
- **User-docs pass:** independently audit examples against source, rerun documented examples with the built tool, and use a bundled or explicitly created fixture for supported targets.
- Pass a resolved absolute path when a file tool’s working directory differs from the intended worktree.
- Use documented deploy tooling and approved secret storage; report blocked actions accurately.
- Brief agents on the active tool policy and assign each a unique scratch location.
- Honor repository secret-handling and line-ending rules in every brief.
- Ask reviewers to test each premise against the source rather than confirm the brief.
- Treat mock-host findings as hypotheses until verified against real source and behavior.
- If explicitly asked to retry, retry only named operations through the normal approval process.
- Respect stated exclusions when retrying approved operations and report each outcome.
- Run examples in an approved scratch location and report unexpected files and remaining processes.
- **Review findings can correct earlier audit rows**; fix the row in place instead of appending a contradicting note.
- Validate credentials against the intended target without exposing values.
- Record confirmed rules separately from defaults and obtain authorization before applying fallbacks.
- Record new requirements and queue implementation around existing file ownership.
- Diagnose cold starts and state loss for the deployed plan without assuming recovery or keep-alive preferences.
- Check suspicious wording against the authoritative brief before acting.
