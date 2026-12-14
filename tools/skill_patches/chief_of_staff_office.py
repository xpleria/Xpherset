"""Generalise the office coordination skill for public distribution."""

PATCHES = {
    'chief-of-staff-office/SKILL.md': [
        ('related_skills: [agent-crew, weekly-review-planning]', 'related_skills: [agent-crew]'),
        ('SPAN', '# Running the owner\'s Office (Chief of Staff)', '## Coordinating machine use and Orchestrators', '''# Running an office (Chief of Staff)

## When to use

Use this workflow for session continuity, project registers, machine coordination and status reporting. Use `agent-crew` for messaging; any local crew scripts mentioned below are optional helpers, not shipped dependencies.

## Office layout and sessions

An example office root (`<office-root>`) has `docs/` for verified facts, `agent-docs/` for tasks and coordination, and `staff-notes/` for working notes and the session register. Adapt this layout to the team's conventions. Move notes into the appropriate authoritative location when they become facts or tasks; avoid duplicate copies.

1. Read the office instructions and session register. Follow pointers to earlier decisions when a topic overlaps.
2. Record decisions and changes in the current session entry, with links to their results; cross-reference affected sessions. Route misplaced messages to the session that owns the topic.
3. Record the owner's working preferences with their context. Commit logical changes early when the office is version-controlled.
4. Before editing shared files, re-read them and merge concurrent changes. Check status and history before committing; stage only your own paths and review the diff.
5. If a request arrives in the wrong session, recover it from an authorized source, confirm its context, act on the request and repair the routing.

## Coordinating machine use and Orchestrators'''),
        ('SPAN', 'Rules from the owner, which always apply:', '## Building or refreshing the project register', '''Agree coordination rules with the owner. Maintain a configurable register of project threads and sessions. Protect project confidentiality: use each project's designated thread and avoid sharing other projects' details.

1. Use `scripts/session_threads.py <session-database> <session-ids...>` with the configured Orchestrator profile's database to find candidate threads; confirm each thread in the messaging system. Route messages using configured sender and recipient keys, for example `--from <sender-key> --to <recipient-key>` when using an optional local helper. Reply directly to implementers in their registered project threads.
2. Reserve exclusive slots only for documented interference. Ask each team for heavy workloads, estimated duration, start checks, latest useful start and fallback. The owner gives any required approval; do not grant it on their behalf.
3. Record planned, running and completed states on the board, with evidence and outstanding relays. Notify every agent that can launch a workload, including export, test and capture workers. Relay holds promptly and send a release when the machine is free.
4. For quiet-machine bookings, apply the team's documented interference checks, reported start time and configured load threshold. Use timestamps from crew messages or tool output; do not estimate clock times. Verify process ownership before requesting action and never terminate another team's process yourself.
5. For conflicts, tell affected teams the limits and trade-offs, allow owners to decide whether to stop their work, and inform timing-sensitive teams of potentially noisy results. Check current job output before relaying status and correct stale reports.
6. File undesigned requirements as proposals, distinguish verified causes from hypotheses, and obtain owner approval before modifying shared tooling or syncing skills. Follow [the tooling change procedure](references/crew-tooling-changes.md).

## Building or refreshing the project register'''),
        ('SPAN', '1. Scan for projects with', '## Owner decisions: from proposal to docs', '''1. Run `python scripts/scan_projects.py <out.json> <workspace-root>` from the skill directory. The root must exist. Runtime varies; the scan skips common build folders and groups Git worktrees by common directory, not folder naming.
2. Count repositories rather than worktrees; flag backup clones and idea-only folders for review. Record purpose, recent activity, thread and responsible Orchestrator, marking unverified facts.
3. Check release and merge status against the remote and tags, not only the local checkout. Present candidates to the owner, who decides what to retain.

## Sizing a project's crew

Example tiers range from a full team to an Orchestrator working alone. Choose the smallest set of roles that covers the work rather than treating a tier as mandatory.

1. Confirm the configured Orchestrator's project thread using `scripts/session_threads.py` and the messaging system.
2. Use `python scripts/complexity.py <out.json> <repo...>` and `python scripts/open_work.py <repo...>` for tracked-file, activity and open-work signals. Adjust for bundled code, stale local branches and domain difficulty.
3. Match engineering, research, implementation and maintenance roles to the actual work; explain omissions. Check available roles, registered projects, routing requirements and shared usage limits before expanding.
4. Write an editable proposal with evidence and open decisions for the owner.

## Owner decisions: from proposal to docs'''),
        ('SPAN', '1. **Draft as a forge file', '## Rolling out crew to more projects', '''1. Draft an editable proposal with options, reasons, dependencies and open questions; label judgement as judgement.
2. On acceptance, update the authoritative docs and indexes, cite the decision, and record the closure. Keep approved build work open until its phases are complete; distinguish partial acceptance from completed setup.

## Priorities

Record baseline and time-limited situational priorities, including reasons and dates. Record and relay any constraints attached to a priority change. Use the active priority order for crew time and machine slots.

When the operator pauses work to stay within a usage budget, record the resume order and notify active projects only; account for outstanding relays.

## Rolling out crew to more projects'''),
        ('SPAN', 'Follow [references/crew-rollout.md]', '## Pitfall: editing other profiles\' settings', '''Follow [the crew rollout procedure](references/crew-rollout.md) for threads, routing, bindings and the first brief. Audit delegated office updates against their sources before accepting them. Before a restart, check affected sessions and running jobs, obtain safe points, schedule around heavy work and ensure job owners relaunch interrupted jobs. Record the runbook where the session receiving the trigger can find it.

## Model scouting

Track approved baseline and candidate model routes. Recheck candidate pricing and require approval before changing routes. See [model scouting](references/model-scouting.md) for configurable research, monitoring and benchmark procedures.

Use isolated research runs, label their output unreviewed and verify claims. Book local benchmarks like other heavy workloads, check for conflicts, release resources afterwards and use a configured maintenance window with a hard cutoff and follow-up report. Score the final answer fairly and provide the complete specification when delegating.

## Pitfall: editing other profiles' settings'''),
        ('SPAN', "<CHIEF_OF_STAFF_BOT>'s sessions run", '## Reporting to the owner', '''An active profile's `HERMES_HOME` may differ from the target profile. Specify `-p <target-profile>`, back up each target configuration to its configured backup location such as `profiles/<profile>/backups/config/`, and verify the actual target and resulting value. Treat the root profile separately from named profiles.

## Reporting to the owner'''),
        ('SPAN', '- The first time you use an internal term', 'Free keyed tiers (Tavily, Brave, Exa ~1k/month) are too small for the Researcher\'s measured few thousand calls a month.', '''- Define internal terms on first use. Lead with the outcome, evidence and any decision needed, with a recommendation.
- Group candidates by activity and explain likely cuts; use bullets where tables do not render. Mention unexpected risks and concurrent changes.
- For service advice, verify current vendor terms and account limits and compare them with measured demand. Distinguish consumer plans from API access; do not assume an account or purchase.'''),
    ],
    'chief-of-staff-office/references/crew-rollout.md': [
        ('SPAN', 'Use this once the owner', 'and the thread register in the same commit.', '''Use this after the owner approves a project's crew. Work in priority order. Any crew messaging or status scripts are optional local helpers and must be configured for the installation.

## Before setup

Determine whether the planned changes actually require a gateway restart. If so, notify affected sessions, request safe points, record background jobs that must be relaunched and track acknowledgements. Never disclose another project's details in a project-specific message.

## Setup

1. Create and register the required project and role threads. Record their identifiers and configured reply thread.
2. Back up the routing registry and add the project, member threads and `<coordinator-key>` reply route. Validate the result.
3. Back up each affected profile's configuration and update its bindings using the supported configuration interface. Use a Python environment with PyYAML if YAML parsing is required. Verify each target and resulting binding; do not open credential files.
4. Update the configured project map and verify each new route with a dry run where the helper supports it. Use `<orchestrator-profile>` for the configured profile, not an assumed default.

## Release and first brief

After any restart, notify affected teams and verify that owners relaunch interrupted jobs. Send the Orchestrator a self-contained brief: scope, authorized repositories, team roles, thread IDs, routing key, approved provider or budget constraints, expected report and open questions. Assign roles by workload and use the smallest crew that covers it.

Check shared repositories for pre-existing changes and treat unrelated work as off-limits. For public repositories specify the privacy and review requirements. Track acknowledgements, setup progress and open decisions in the coordination tracker and update the thread register.'''),
    ],
    'chief-of-staff-office/references/crew-tooling-changes.md': [
        ('SPAN', 'The crew tooling in', 'safe` is a snapshot, not proof.', '''Shared crew tooling and profile copies are live infrastructure. Obtain owner approval before changing them. Local crew scripts and hooks are optional helpers; inspect the actual installation rather than assuming they are shipped.

## Stage and review

1. Copy the relevant live files to `<profile-root>/cache/scratch/` and delegate changes only in staging. Specify scope, test cases and a prohibition on real sends, commits and restarts. Do not read credentials.
2. Review the report for omissions and compare the diff to the approved design. Test all affected suites in isolation, including fixtures covering current data formats and error handling. Check root-profile and named-profile path derivation separately.
3. Check that live files have not changed since staging. Merge genuine lessons from skill copies, resolve conflicts with the responsible owner, and verify all intended copies after installation.
4. For profile settings or model routes, back up each target and use supported configuration tools. Require PyYAML explicitly when parsing YAML. Keep approved baseline routes; re-evaluate candidates when terms change. Research model capabilities, pricing and privacy; smoke-test in an isolated profile and verify claims before filing findings in the coordination tracker.

## Install and verify

Enumerate actual hook and profile targets using the configured repository map. Back up every target to the configured backup location, install with a reproducible script, and retain tests somewhere durable. Verify each installed copy, run dry-run checks and compare hooks with the intended canonical version. Confirm real behavior after the first real event; report a hook as loaded but not yet verified until it runs.

For hooks requiring a restart, obtain safe points and owner approval; account for background jobs that may be interrupted. Record backups, tests, installation and remaining restart work in the tracker. Presence and process checks are snapshots, not proof that a session will remain safe. Use the configured project map when checking worktrees; investigate unknown mappings rather than guessing.'''),
    ],
    'chief-of-staff-office/references/model-scouting.md': [
        ('SPAN', '## Ember one-shot research', 'check for the run\'s log before rebooking.', '''## Isolated research

Write a task file under `<profile-root>/cache/scratch/` naming the candidate and baseline, evaluation criteria, output location and date. Require citations for claims and mark unverified figures. Run the selected `<candidate-model>` with `<isolated-profile>` and the tools appropriate to the task. Review the output and verify key claims against sources before recording it in `<coordination-tracker>`.

## Configurable model watch

Choose providers and watch frequency. Fetch their current model lists and pricing, record a baseline, then compare subsequent results against it. Alert on relevant additions, removals or changes to terms for the `<baseline-model>`. Measure requests per run and check them against the active limit. Schedule and configure delivery using the scheduler available to the installation; avoid claiming alerts are free without checking current terms.

## Local-model benchmark

Choose a weights directory with sufficient free space and select a consistent runtime for comparisons. Supply benchmark, conflict-check and cleanup commands for that runtime; local drivers are not included. Use seeded tasks with known answers across retrieval, structured data and reasoning. Read failures as well as scores and distinguish output-budget exhaustion from incorrect answers. Check that the process exits and GPU memory is released after each run.

## Long maintenance jobs

Book a configured maintenance window with a hard cutoff and a follow-up report. Check for conflicting workloads before starting. Ensure the chosen scheduler's timeout and process-lifecycle behavior support the run; if a detached hand-off is necessary, use a tested launcher and verify it started. Record completion, exit status and logs; investigate a missing completion marker before rebooking.'''),
    ],
    'chief-of-staff-office/scripts/scan_projects.py': [
        ('Find project repositories under <WORKSPACE> that contain an AGENTS.md.', 'Find project repositories under a supplied workspace root that contain an AGENTS.md.'),
        ('Usage: python scan_projects.py <out.json> [root]', 'Usage: python scan_projects.py <out.json> <workspace-root>'),
        ('ROOT = sys.argv[2] if len(sys.argv) > 2 else "<WORKSPACE>"', 'if len(sys.argv) != 3:\n    sys.exit("Usage: python scan_projects.py <out.json> <workspace-root>")\nROOT = os.path.abspath(sys.argv[2]).replace("\\\\", "/")\nif not os.path.isdir(ROOT):\n    sys.exit(f"Workspace root is not a directory: {ROOT}")'),
    ],
}

PATCHES['chief-of-staff-office/SKILL.md'].extend([
    ("Use when running the owner's Office. Notes, register.", 'Use when coordinating projects and shared resources.'),
    ('An example office root (`<office-root>`) has', 'First, create a session register (session, owner, topic, status), a project/thread entry (project, thread, coordinator), and a machine booking row (team, slot, workload, status). These records may share one tracker if access controls permit. An example office root (`<office-root>`) has'),
    ('1. Use `scripts/session_threads.py <session-database> <session-ids...>` with the configured Orchestrator profile\'s database to find candidate threads; confirm each thread in the messaging system.', '1. Use the registered project thread and confirm it in the team messaging system. For Hermes/Discord installations, `scripts/session_threads.py <session-database> <session-ids...>` is an optional SQLite lookup for candidate threads.'),
    ('Notify every agent that can launch a workload, including export, test and capture workers.', 'Notify agents whose work the hold or release affects; record standing constraints for everyone else.'),
    ("apply the team's documented interference checks, reported start time and configured load threshold.", "apply the team's process checks, reported start time and configured load threshold. On Windows, [machine process inspection](scripts/machine_procs.ps1) and [parent inspection](scripts/proc_owner.ps1) are optional diagnostics; they cover selected processes and parent chains only, not all interference or definitive ownership."),
    ('## Building or refreshing the project register', '## Building or refreshing the project register\n\nFor the optional Python helpers use Python 3.9+ and Git with `rev-parse --path-format` support. Resolve each `scripts/...` path relative to the installed skill directory.'),
    ("Confirm the configured Orchestrator's project thread using `scripts/session_threads.py` and the messaging system.", "Confirm the configured Orchestrator's registered project thread in the messaging system; the SQLite helper is optional."),
    ('Record the runbook where the session receiving the trigger can find it.', 'Record the runbook and assign a session to perform and verify post-restart follow-up.'),
])
PATCHES['chief-of-staff-office/references/crew-rollout.md'].append(('After any restart, notify affected teams', 'After applying bindings and any required restart, verify one authorized end-to-end message and reply before dispatching real work. Notify affected teams'))
PATCHES['chief-of-staff-office/references/crew-tooling-changes.md'].append(('Enumerate actual hook and profile targets using the configured repository map.', 'Enumerate gateway profiles and hooks from the active installation; use the project map only for project associations. Reconcile both against the approved target list.'))
PATCHES['chief-of-staff-office/references/model-scouting.md'].append(('Use seeded tasks with known answers across retrieval, structured data and reasoning.', 'Run the same seeded tasks with known answers on the baseline and candidate under matched hardware, settings and output budgets. Record quality, latency and resource use for both.'))

PATCHES.setdefault('chief-of-staff-office/SKILL.md', []).extend([('SPAN', '1. Use the registered project thread and confirm it in the team messaging system. For Hermes/Discord installations, `scripts/session_threads.py <session-database> <session-ids...>` is an optional SQLite lookup for candidate threads. Route messages using configured sender and recipient keys, for example `--from <sender-key> --to <recipient-key>` when using an optional local helper. Reply directly to implementers in their registered project threads.', "4. For quiet-machine bookings, apply the team's process checks, reported start time and configured load threshold. On Windows, [machine process inspection](scripts/machine_procs.ps1) and [parent inspection](scripts/proc_owner.ps1) are optional diagnostics; they cover selected processes and parent chains only, not all interference or definitive ownership. Use timestamps from crew messages or tool output; do not estimate clock times. Verify process ownership before requesting action and never terminate another team's process yourself.", "1. Confirm the registered project thread in the messaging system. The session lookup helper is not shipped.\n2. Reserve exclusive slots only for documented interference; obtain required approval.\n3. Record slot states and relay holds. Verify the workload and any resource-using children have stopped before announcing release.\n4. Use authorized process inspection to check interference and ownership; the process inspection helpers are not shipped. Never terminate another team's process yourself."), ('SPAN', 'For the optional Python helpers use Python 3.9+ and Git with `rev-parse --path-format` support. Resolve each `scripts/...` path relative to the installed skill directory.', '1. Run `python scripts/scan_projects.py <out.json> <workspace-root>` from the skill directory. The root must exist. Runtime varies; the scan skips common build folders and groups Git worktrees by common directory, not folder naming.', 'Inventory repositories manually using authorized project registers and Git inspection. The project scanning helper is not shipped.\n\n1. Inspect each authorized workspace and identify Git worktrees and common repositories.'), ('SPAN', "1. Confirm the configured Orchestrator's registered project thread in the messaging system; the SQLite helper is optional.", '2. Use `python scripts/complexity.py <out.json> <repo...>` and `python scripts/open_work.py <repo...>` for tracked-file, activity and open-work signals. Adjust for bundled code, stale local branches and domain difficulty.', "1. Confirm the configured Orchestrator's registered project thread in the messaging system.\n2. Inspect tracked files, Git history and approved backlog sources manually; the complexity and open-work helpers are not shipped. Adjust for bundled code, stale local branches and domain difficulty.")])

PATCHES.setdefault('chief-of-staff-office/references/crew-rollout.md', []).extend([('SPAN', '2. Back up the routing registry and add the project, member threads and `<coordinator-key>` reply route. Validate the result.', '4. Update the configured project map and verify each new route with a dry run where the helper supports it. Use `<orchestrator-profile>` for the configured profile, not an assumed default.', '2. Back up the routing registry, register the configured coordinator reply route, and validate it.\n3. Back up affected profile configurations and update bindings using the supported interface; do not read credentials.\n4. Update the project map and validate routes using the explicitly selected orchestrator profile.')])

PATCHES.setdefault('chief-of-staff-office/references/crew-tooling-changes.md', []).extend([('1. Copy the relevant live files to `<profile-root>/cache/scratch/` and delegate changes only in staging. Specify scope, test cases and a prohibition on real sends, commits and restarts. Do not read credentials.', '1. Stage authorized copies in the installation’s configured scratch location. Delegate only staged changes; prohibit real sends, commits and restarts, and do not read credentials.')])

PATCHES.setdefault('chief-of-staff-office/references/model-scouting.md', []).extend([('Write a task file under `<profile-root>/cache/scratch/` naming the candidate and baseline, evaluation criteria, output location and date. Require citations for claims and mark unverified figures. Run the selected `<candidate-model>` with `<isolated-profile>` and the tools appropriate to the task. Review the output and verify key claims against sources before recording it in `<coordination-tracker>`.', 'Write the brief in the configured scratch directory, run the chosen candidate in an isolated profile, compare it with the approved baseline and record verified results in the team tracker.')])

PATCHES['chief-of-staff-office/references/crew-tooling-changes.md'].append(('# Changing the shared crew tooling (hook, crew_send, checkers, agent-crew skill)', '# Changing shared crew tooling'))

EXCLUDE = {'chief-of-staff-office/references/secrets-and-public-repos.md': 'Installation-specific: names profile script paths, crew bot placeholders, a specific repository re-creation script and denylist secret setup; needs a rewrite as a generic procedure first.', 'chief-of-staff-office/scripts/complexity.py': 'Owner-specific or unsafe helper; not suitable for public distribution without substantial redesign.', 'chief-of-staff-office/scripts/machine_procs.ps1': 'Owner-specific or unsafe helper; not suitable for public distribution without substantial redesign.', 'chief-of-staff-office/scripts/open_work.py': 'Owner-specific or unsafe helper; not suitable for public distribution without substantial redesign.', 'chief-of-staff-office/scripts/proc_owner.ps1': 'Owner-specific or unsafe helper; not suitable for public distribution without substantial redesign.', 'chief-of-staff-office/scripts/scan_projects.py': 'Owner-specific or unsafe helper; not suitable for public distribution without substantial redesign.', 'chief-of-staff-office/scripts/session_threads.py': 'Owner-specific or unsafe helper; not suitable for public distribution without substantial redesign.'}

# Added to the live skill on 2026-12-14: installation paths, staging folders and helper scripts
# of this setup. A generic version may follow; the procedure is described in the catalogue.
EXCLUDE['chief-of-staff-office/references/skill-library-maintenance.md'] = (
    'installation-specific: profile script paths, staging folders and helper scripts of this setup')
