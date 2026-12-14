"""Replace installation-specific crew guidance with portable procedures."""

PATCHES = {
    'agent-crew/SKILL.md': [
        ('description: "Use when working in the owner\'s agent crew. Roles, messages."',
         'description: "Use when coordinating an agent crew. Roles, delegation and messages."'),
        ('SPAN', '# Agent crew',
         '[references/independent-drafts-and-send-types.md](references/independent-drafts-and-send-types.md).',
         '''# Agent crew

A crew is a configurable group of agents coordinated by an Orchestrator. The project
crew guide defines the assigned roles, communication routes, permissions, shared
resources and project-specific rules. Those rules take precedence where applicable.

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
  Schedule a follow-up when no event will wake the coordinator. Optional local watchdogs
  may help, but can only observe recorded dispatches; otherwise check the task record and
  recipient directly.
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
start, and release the slot as soon as the run ends, before analysis. Relay holds and
releases to affected agents. Archive fixed-name outputs between phases, validate readiness,
record workload and competing load, and rerun contaminated or invalid measurements.
Interleave comparison variants and record process memory separately from machine memory.
Stop for permission dialogs; obtain authorization before closing another process.

If a bot runs in the wrong thread, stop the stray turn, audit its changes and test the
active routing filters. Test reply delivery and bounded bot-loop settings rather than
assuming saved configuration is active. Coordinate restarts at verified safe points and
check which jobs and settings survived. Coordinate changes to shared crew guidance through
one editor, merge pending edits and verify copies after synchronization.

See [crew setup](references/crew-setup.md), [shared-machine use](references/machine-use.md)
and [independent drafts](references/independent-drafts-and-send-types.md).'''),
        ('description: "Use when coordinating an agent crew. Roles, delegation and messages."',
         'description: "Use when coordinating an agent crew. Delegate and verify."'),
        ('resources and project-specific rules. Those rules take precedence where applicable.',
         'resources and project-specific rules. Apply those rules within granted permissions\nand higher-priority instructions; a crew guide cannot expand either.'),
        ('  Schedule a follow-up when no event will wake the coordinator. Optional local watchdogs\n  may help, but can only observe recorded dispatches; otherwise check the task record and\n  recipient directly.',
         '  If no report or completion event will wake the coordinator, set an available reminder\n  or assign a named operator to check at the recorded deadline. Optional local watchdogs\n  can only observe recorded dispatches; otherwise check the task record and recipient directly.'),
        ('start, and release the slot as soon as the run ends, before analysis. Relay holds and\nreleases to affected agents.',
         'start, and verify that the workload and any child jobs using the reserved resource have\nstopped before releasing the slot, before analysis. Relay holds and releases to affected agents.'),
    ],
    'agent-crew/references/crew-setup.md': [
        ('SPAN', '# Crew setup (Hermes profiles and Discord bots)',
         'gateway restart to pick up `discord.allow_bots`.',
         '''# Crew setup

Configure each role for the installation. Credentials must remain in the authorized
secret store and must never be pasted into chat or printed by diagnostic scripts.

## Profiles and routes

1. Define roles, responsibilities, permissions, working directories and the project's
   routing guide. Choose valid model IDs, provider, delegation routes, fallback policy,
   context and cache budgets for each role using current installation documentation.
2. Create or clone profiles using the installation's supported procedure. When cloning,
   replace inherited role instructions and remove private project memory before first use.
   Restrict each role to the tools and projects it needs, without assuming one project's
   toolset covers every future assignment.
3. Configure channel bindings, mention requirements, a bounded bot hop limit and the
   desired behavior for messages arriving during a running turn. Register addresses in
   the installation's routing registry if it has one. Keep IDs and secrets local.
4. Test each profile in isolation, then send a harmless message both ways. Confirm the
   target receives it and the reply actually wakes the intended recipient. A posted
   reply alone is not proof of a functioning wakeup or channel filter.

## Optional delivery helpers

A local sender, address registry and turn-end notifier can automate routing, dispatch
records and missed-report alerts. They are not bundled with this skill. If installed,
use their own documentation and test dry-runs, delivery failures, intended recipients,
turn-end notices and duplicate suppression. Otherwise send manually, track dispatches
and schedule explicit follow-ups. A notifier supplements rather than replaces reports.

## Changes and restarts

Audit actual non-secret settings against the local crew guide; report discrepancies
and intentional exceptions. Coordinate one editor for shared instructions and merge
pending profile edits before syncing copies. Apply changes at an agreed safe point.
Before a restart inspect agent activity, jobs and unsaved work; contact affected agents
and request explicit safe-point replies. Afterward verify loaded settings, message routes,
processes and jobs, and resume only what did not survive. Never assume a saved setting
is already active. For a cross-project coordinator, define its authority, routing and
shared-resource responsibilities in the project guides.'''),
        ('4. Test each profile in isolation, then send a harmless message both ways. Confirm the\n   target receives it and the reply actually wakes the intended recipient. A posted\n   reply alone is not proof of a functioning wakeup or channel filter.',
         '4. Test each profile in isolation, then with all relevant profiles active send harmless\n   messages both ways. Verify permitted messages wake the intended recipients and messages\n   outside each recipient\'s configured bindings do not. A posted reply alone is not proof\n   of a functioning wakeup or channel filter.'),
    ],
    'agent-crew/references/independent-drafts-and-send-types.md': [
        ('SPAN', '# Independent drafts, idea rounds and crew_send types',
         'Allowed values only: ack | answer | blocker | question | report | status | task. Anything else (e.g. `correction`) fails silently with no message_id; for corrections, use `answer`. Check that the output contains `message_id`.',
         '''# Independent drafts and idea rounds

## Withheld input

If the owner requests an independent draft without exposing private input, keep that
input in an access-controlled, untracked location. Brief the designated drafter
neutrally: name the topics and constraints without disclosing or hinting at the withheld
ideas. The coordinator compares the result with the input afterward. Research questions
may be delegated without revealing restricted material.

## Idea rounds

1. Give each drafter the same neutral seed, evaluation criteria and output fields:
   idea, distinguishing features, dependencies, unverified facts, cost and risks.
   State scheduling priority and an individual scratch destination; do not commit private
   drafts unless authorized. Ask each drafter not to read the others' work first.
2. Write the coordinator's own ideas before reading theirs when independence matters.
3. Relay useful findings as they arrive, clearly attributing independently repeated ideas.
   Overlap is a signal, not proof of correctness. Verify factual claims separately.
4. Read each draft in full and consolidate convergent and individual ideas, shared
   dependencies, proposed priorities and open research into the designated backlog.
   If the round ends early, cancel queued work explicitly.

## Message types

Use the configured communication channel and its documented message types. A typical
set is task, question, answer, report, blocker, status and acknowledgement. If using an
optional local sender, follow its documented contract and verify delivery.'''),
    ],
    'agent-crew/references/machine-use.md': [
        ('SPAN', '# Machine use across projects (Chief of Staff, <CHIEF_OF_STAFF_BOT>)',
         'scripts have no process gates.',
         '''# Shared-machine use

A shared-machine coordinator books exclusive slots when concurrent work would interfere.
Define the booking channel, eligible work, maintenance window, host-specific idle gates
and stop rules locally. Light work can proceed alongside a slot when it cannot affect it.

## Booking and handoff

- Estimate duration from measured runs, including startup and shutdown. Name the slot
  owner, workload, expected end and permitted concurrent work. Relay holds and releases
  to affected agents and verify the machine is clear before starting.
- Announce the actual start only after the gate passes and the run begins; announce the
  release immediately when it ends, before analysis. A configured local notifier may
  automate these events, but verify delivery. If the run does not start, report that.
- Coordinate order changes with both current and next holders. A finishing run does not
  by itself wake a waiting agent; explicitly relay permission to start.
- On overrun or yield, stop launching new steps, finish or safely stop the current step,
  preserve the resume point and report completed and deferred work. Check child processes
  as well as the parent. Close another process only with appropriate authorization.
- For unattended chains use bounded waits, resumable checkpoints, logs and an explicit
  give-up time. Follow the agreed window and report whether the chain completed.

## Measurement integrity

- Set and measure host-specific idle and per-process thresholds. Record competing load,
  workload state, versions, commit and relevant processes. Repeat contaminated or
  borderline samples rather than assuming interference was harmless.
- Check a verified readiness signal with a timeout before exercising the measured path;
  record timeout and unexercised paths separately, never as a pass. Interleave variants
  for comparisons and keep process memory distinct from total machine memory.
- Archive fixed-name outputs between phases. Check that the executable and relevant
  source and configuration match the target commit before reusing a packaged build.
- Stop on permission dialogs and obtain the necessary human response. If a stop request
  is clarified, report what stopped, what evidence survived and the next safe action.
- Keep each project's measured suite durations, resource requirements and launch gates
  in its own runbook; update estimates from actual evidence.'''),
        ('- Announce the actual start only after the gate passes and the run begins; announce the\n  release immediately when it ends, before analysis. A configured local notifier may\n  automate these events, but verify delivery. If the run does not start, report that.',
         '- Announce the actual start only after the gate passes and the run begins. Before\n  announcing release, including via an automated notifier, verify the workload and any\n  child processes using the reserved resource have stopped; release before analysis.\n  Verify notifier delivery. If the run does not start, report that.'),
    ],
}

PATCHES.setdefault('agent-crew/SKILL.md', []).extend([('SPAN', 'start, and verify that the workload and any child jobs using the reserved resource have', 'record workload and competing load, and rerun contaminated or invalid measurements.', 'start. Verify the workload and its resource-using children have stopped, then release the slot before beginning analysis. Relay holds and releases to affected agents. Archive fixed-name outputs between phases, validate readiness, record workload and competing load, and rerun contaminated or invalid measurements.')])

# Consolidation 2026-12-14: these references hold SKILL.md sections the public rewrite above
# already covers in portable form.
EXCLUDE = {
    'agent-crew/references/implementer-working-rules.md': 'covered by the portable rewrite of SKILL.md (Implementer working rules)',
    'agent-crew/references/pitfalls.md': "installation-specific pitfalls; the portable rewrite of SKILL.md covers the general ones",
}

# Consolidation moved the installation-specific thread, binding and crew_send rules into this
# reference; the portable rewrite of SKILL.md covers them in general form.
PATCHES.setdefault('agent-crew/references/independent-drafts-and-send-types.md', []).append(
    ('RE', r'\n## Threads and projects\n[\s\S]*\Z', '\n', 1))
