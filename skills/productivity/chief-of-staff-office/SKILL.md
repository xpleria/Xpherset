---
classification: [ATTN-PUBLIC]
name: chief-of-staff-office
description: "Use when coordinating projects and shared resources."
version: 1.0.0
metadata:
  hermes:
    tags: [chief-of-staff, office, projects, register, sessions, notes, coordination]
    related_skills: [agent-crew]
---

# Running an office (Chief of Staff)

## When to use

Use this workflow for session continuity, project registers, machine coordination and status reporting. Use `agent-crew` for messaging; any local crew scripts mentioned below are optional helpers, not shipped dependencies.

## Office layout and sessions

First, create a session register (session, owner, topic, status), a project/thread entry (project, thread, coordinator), and a machine booking row (team, slot, workload, status). These records may share one tracker if access controls permit. An example office root (`<office-root>`) has `docs/` for verified facts, `agent-docs/` for tasks and coordination, and `staff-notes/` for working notes and the session register. Adapt this layout to the team's conventions. Move notes into the appropriate authoritative location when they become facts or tasks; avoid duplicate copies.

1. Read the office instructions and session register. Follow pointers to earlier decisions when a topic overlaps.
2. Record decisions and changes in the current session entry, with links to their results; cross-reference affected sessions. Route misplaced messages to the session that owns the topic.
3. Record the owner's working preferences with their context. Commit logical changes early when the office is version-controlled.
4. Before editing shared files, re-read them and merge concurrent changes. Check status and history before committing; stage only your own paths and review the diff.
5. If a request arrives in the wrong session, recover it from an authorized source, confirm its context, act on the request and repair the routing.

## Coordinating machine use and Orchestrators

Agree coordination rules with the owner. Maintain a configurable register of project threads and sessions. Protect project confidentiality: use each project's designated thread and avoid sharing other projects' details.

1. Confirm the registered project thread in the messaging system. The session lookup helper is not shipped.
2. Reserve exclusive slots only for documented interference; obtain required approval.
3. Record slot states and relay holds. Verify the workload and any resource-using children have stopped before announcing release.
4. Use authorized process inspection to check interference and ownership; the process inspection helpers are not shipped. Never terminate another team's process yourself.
5. For conflicts, tell affected teams the limits and trade-offs, allow owners to decide whether to stop their work, and inform timing-sensitive teams of potentially noisy results. Check current job output before relaying status and correct stale reports.
6. File undesigned requirements as proposals, distinguish verified causes from hypotheses, and obtain owner approval before modifying shared tooling or syncing skills. Follow [the tooling change procedure](references/crew-tooling-changes.md).

## Building or refreshing the project register

Inventory repositories manually using authorized project registers and Git inspection. The project scanning helper is not shipped.

1. Inspect each authorized workspace and identify Git worktrees and common repositories.
2. Count repositories rather than worktrees; flag backup clones and idea-only folders for review. Record purpose, recent activity, thread and responsible Orchestrator, marking unverified facts.
3. Check release and merge status against the remote and tags, not only the local checkout. Present candidates to the owner, who decides what to retain.

## Sizing a project's crew

Example tiers range from a full team to an Orchestrator working alone. Choose the smallest set of roles that covers the work rather than treating a tier as mandatory.

1. Confirm the configured Orchestrator's registered project thread in the messaging system.
2. Inspect tracked files, Git history and approved backlog sources manually; the complexity and open-work helpers are not shipped. Adjust for bundled code, stale local branches and domain difficulty.
3. Match engineering, research, implementation and maintenance roles to the actual work; explain omissions. Check available roles, registered projects, routing requirements and shared usage limits before expanding.
4. Write an editable proposal with evidence and open decisions for the owner.

## Owner decisions: from proposal to docs

1. Draft an editable proposal with options, reasons, dependencies and open questions; label judgement as judgement.
2. On acceptance, update the authoritative docs and indexes, cite the decision, and record the closure. Keep approved build work open until its phases are complete; distinguish partial acceptance from completed setup.

## Priorities

Record baseline and time-limited situational priorities, including reasons and dates. Record and relay any constraints attached to a priority change. Use the active priority order for crew time and machine slots.

When the operator pauses work to stay within a usage budget, record the resume order and notify active projects only; account for outstanding relays.

## Rolling out crew to more projects

Follow [the crew rollout procedure](references/crew-rollout.md) for threads, routing, bindings and the first brief. Audit delegated office updates against their sources before accepting them. Before a restart, check affected sessions and running jobs, obtain safe points, schedule around heavy work and ensure job owners relaunch interrupted jobs. Record the runbook and assign a session to perform and verify post-restart follow-up.

## Model scouting

Track approved baseline and candidate model routes. Recheck candidate pricing and require approval before changing routes. See [model scouting](references/model-scouting.md) for configurable research, monitoring and benchmark procedures.

Use isolated research runs, label their output unreviewed and verify claims. Book local benchmarks like other heavy workloads, check for conflicts, release resources afterwards and use a configured maintenance window with a hard cutoff and follow-up report. Score the final answer fairly and provide the complete specification when delegating.

## Pitfall: editing other profiles' settings

An active profile's `HERMES_HOME` may differ from the target profile. Specify `-p <target-profile>`, back up each target configuration to its configured backup location such as `profiles/<profile>/backups/config/`, and verify the actual target and resulting value. Treat the root profile separately from named profiles.

## Reporting to the owner

- Define internal terms on first use. Lead with the outcome, evidence and any decision needed, with a recommendation.
- Group candidates by activity and explain likely cuts; use bullets where tables do not render. Mention unexpected risks and concurrent changes.
- For service advice, verify current vendor terms and account limits and compare them with measured demand. Distinguish consumer plans from API access; do not assume an account or purchase.
