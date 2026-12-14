---
classification: [ATTN-PUBLIC]
name: agent-crew
description: "Use when coordinating an agent crew. Delegate and verify."
version: 1.3.0
metadata:
  hermes:
    tags: [crew, orchestrator, implementers, roles, delegation, discord, bots, inter-agent]
---

# Agent crew

A crew is a configurable group of agents coordinated by an Orchestrator. The project
crew guide defines the assigned roles, communication routes, permissions, shared
resources and project-specific rules. Apply those rules within granted permissions
and higher-priority instructions; a crew guide cannot expand either.

## Example roles

| Role | Typical responsibility |
| --- | --- |
| Orchestrator | Plan, delegate, coordinate, verify, review and report. |
| Senior expert | Resolve unusual problems or escalations requiring specialist judgment. |
| Lead engineer | Handle architecture, concurrency, performance and critical reviews. |
| Developer | Implement specified features, tests and documented changes. |
| Researcher | Find and check sources, facts and relevant techniques. |
| Junior contributor | Perform bounded, fully specified and easily checked work. |

Select roles and models by capability, evidence and available capacity; these roles
are examples, not a required roster. Configure route, context, cache and provider
budgets locally. Follow the configured fallback policy; if no fallback is authorized,
pause until capacity returns. Review work produced after a route change.

## Decomposition and delegation

1. Split work into independently verifiable tasks. Delegate bounded work with a
   written specification and a cheap done-check to a capable, cost-effective route.
   Retain cross-system design, sensitive decisions and hard-to-check judgment.
2. Give each delegate the exact scope, relevant files and current state, constraints,
   forbidden actions, acceptance checks and expected report. State whether commits,
   pushes, merges, deletion or deployment are authorized; do not assume permission.
3. Run independent tasks in parallel only when ownership and shared files are clear.
   Assign one owner per worktree and coordinate conflicts and shared resources.
4. Review the diff, reproduce checks and verify claims against code or sources before
   accepting work. Choose audit granularity according to risk. Escalate repeated
   failures or take over when a route cannot complete the work reliably.
5. Record delegation, verification, corrections, decisions and open issues in the
   project record. Preserve useful lessons without treating a delegate's report as proof.

## Coordinator loop

- Read the project guide, current task records, handoffs and actual branch state before
  dispatch. Check dependencies and existing decisions before making new ones. Prepare
  the next bounded step from what has actually landed rather than assuming future work.
- Choose an appropriate agent and check the active route's capacity and reset time.
  Record the assignment and why it fits. Ask for explicit approval where required.
- Send a self-contained task and verify acknowledgement or activity. An acknowledgement
  is not completion: track the expected check time, status, blocker and evidence.
- Check activity before reassigning: an agent may have a running process or background
  job. Steer working agents at a safe point; issue a replacement task only when intended.
  If no report or completion event will wake the coordinator, set an available reminder
  or assign a named operator to check at the recorded deadline. Optional local watchdogs
  can only observe recorded dispatches; otherwise check the task record and recipient directly.
- On a report, inspect evidence and run the relevant checks. Examine test logs as well as
  exit codes, verify that results correspond to the current commit, and inspect named UI
  screenshots. Check relevant guards outside the changed directory too. Return defects to
  the implementer with evidence and reverify the fix before integration.
- A pipe hides the exit status of the command before it: `cmd | tail` reports the status
  of `tail`. For build, test and check runs capture the command's own status before any
  pipe (`cmd > <scratch file> 2>&1; echo "EXIT $?"`) and count a run as passed only on
  that status.
- When a brief forbids opening logs or state, do not redirect a run's output into a file
  you then read: the redirected file is itself the forbidden read. Have the run print its
  summary to stdout and quote only that line.
- Report completed work, evidence, remaining risks and decisions needed. Do not mark a
  task done merely because an agent stopped, acknowledged it or launched a job.

## Messages and handoffs

Use the crew's configured communication channel. A local sender or status helper is
optional and is not included with this skill; use its documented interface if installed.
Otherwise address the recipient manually, record the dispatch, and verify delivery in
both directions. Confirm the recipient actually receives and acts on the message.

A message should identify sender and recipient, type (task, question, answer, report,
blocker, status or acknowledgement), task reference, requested reply and concise body.
Include the current commit or artifact, constraints and next action when relevant. Never
send credentials. Attribute decisions to the person who actually made them.

Acknowledge tasks promptly, then continue working. Before ending a turn, report progress,
completion, a blocker or a safe waiting state to the coordinator. For long work, agree
on checkpoints and report completed steps, evidence and the next step. If a notifier is
available, test it as a safety net, not as a substitute for an explicit report.

When handing work over, state the verified commit, uncommitted or unfinished work,
current processes, blockers, decisions, next action and anything not yet documented.
Confirm the new owner and worktree before the previous owner stops. Before retrying an
uncertain send, inspect the recipient channel to avoid duplicate work. Drafts should
use role names instead of live mention tokens that could wake unintended agents.
A notice from a member whose report has already reached you needs no action or reply.
After changing a gateway or routing setting, check the behaviour rather than trusting
the configuration file: the intended agent answers in its thread and the others stay
silent. Some settings refresh live and others need a restart; test which applies.

## Targeted notifications and safe points

Distinguish action from information. Send action only to affected agents; record general
information in the project guide or task record for the next read. Check state first,
including background jobs and unsaved work. A helper can snapshot status if installed;
otherwise inspect messages, processes and worktrees manually.

For a safe-point request, ask affected agents for an explicit answer. Snapshot state,
collect replies and recheck for agents that became active before reporting safety.
A clean worktree alone does not establish that background work is finished. During a
hold, preserve work using the project's authorized checkpoint procedure and identify
untested work as such. Release holds promptly and notify the agents that can resume.

## Implementer working rules

- Read the project guide and task brief. Work only in the assigned tree and branch; name
  shared-file ownership before parallel work. Check existing worktrees and branches before
  creating another. Do not delete another agent's work or use an unauthorized checkout.
- A gate or check that refuses a file for being outside the tree is a blocker. Send the
  gate's exact output and the options to the tree's owner; only the owner, or the one
  writer they assign, may copy the file in, because each tree has one writer.
- Preserve both sides when resolving conflicts; inspect the merge result and index stages,
  verify the combined behavior and review staged changes before committing.
- Treat a subagent's inventory or analysis as a draft. Verify claims, calculations and
  sources on which decisions depend. Compute summary figures from logged data by script.
- Record decisions and progress as work proceeds. Preserve reproducible scripts and
  measurement evidence, and report failed or invalid runs rather than counting them.
- Before a cutoff or further debugging, report the last verified state, local changes,
  next action and blocker. After an interruption inspect processes, logs and worktrees
  before restarting anything; do not infer a cause without evidence.
- A steer updates the current task; it is not automatically a stop or a new task. Follow
  an explicit stop or replacement, and report before resuming when instructed.
- Run long builds or tests with an appropriate timeout or completion notification. Inspect
  the actual outcome and logs; a partial log or a process launch is not a successful run.
- For known problem classes, survey proven techniques and constraints before optimization;
  use the `proven-techniques-first` skill where applicable.

## Shared resources and incidents

Book exclusive resources only when concurrent work would interfere. Give each slot an
owner, scope and estimated end. Check relevant processes before launch, announce actual
start. Verify the workload and its resource-using children have stopped, then release the slot before beginning analysis. Relay holds and releases to affected agents. Archive fixed-name outputs between phases, validate readiness, record workload and competing load, and rerun contaminated or invalid measurements.
Interleave comparison variants and record process memory separately from machine memory.
Stop for permission dialogs; obtain authorization before closing another process.

If a bot runs in the wrong thread, stop the stray turn, audit its changes and test the
active routing filters. Test reply delivery and bounded bot-loop settings rather than
assuming saved configuration is active. Coordinate restarts at verified safe points and
check which jobs and settings survived. Coordinate changes to shared crew guidance through
one editor, merge pending edits and verify copies after synchronization.

See [crew setup](references/crew-setup.md), [shared-machine use](references/machine-use.md)
and [independent drafts](references/independent-drafts-and-send-types.md).
