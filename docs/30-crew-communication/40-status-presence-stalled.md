# Status, presence and stalled tasks

classification: [ATTN-PUBLIC]

- **Scope:** How do the crew scripts decide whether an agent is busy, idle, working in the background or stalled, and when is it safe to restart the gateway?
- **Keywords:** crew_status, crew_presence, crew_stalled, presence, safe, busy, stalled, unsaved, job, restart
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `<HERMES_HOME>/crew/crew_status.py`, `crew_presence.py`, `crew_stalled.py`, and `crew_send.py` (`recipient_state`) (read as code).

Last verified on Hermes v1.0.2 (2026-12-13).

These status paths send no chat messages. `--save` writes a snapshot. `crew_stalled.py` exits 1 on unreadable or malformed logs; presence and status have their own unknown handling. Treat output as evidence, not truth (`crew_status.py:250–273`; `crew_stalled.py:70–81`; `crew_presence.py:83–97`).

## Evidence sources

| Source | Written by | Content |
| --- | --- | --- |
| `presence/<profile>/<thread>.json` | The turn-end hook | `state` (`busy` or `idle`), `turn_started`, `turn_ended`, `session_id`, `last_task_ref` (from the `Ref:` line of the last crew message), `updated`. Written atomically; only for Discord turns in an agent's own project thread. |
| `logs/turn-end.log` | The hook | One line per turn start and end. |
| `logs/sends.jsonl` | `crew_send.py` | One line per send, skip or late delivery. |
| `<profile home>/logs/gateway.log` | The gateway | Lines "inbound message" and "response ready" for Discord chats, read as a fallback by `crew_status.py`. |
| `<profile home>/processes.json` | Hermes | Background processes; only entries with a completion notification, watch patterns or heartbeat that are routed to the thread count. |
| `<profile home>/state.db`, table `async_delegations` | Hermes | Metadata of running or undelivered delegations; opened read-only; task and result text are not read. |
| Git state of worktrees | `git` | Dirty files, commits ahead of upstream, untracked files. |

## crew_presence.py

A library, used by `crew_send.py` and `crew_status.py`. `background_jobs(home, profile, thread)` returns background work that would **wake** the agent in that thread later: a live process (checked by PID, host-scoped entries only) or a delegation that is running, stalling, finalizing, or whose delivery is pending or claimed. It returns an `unknown` item when a checkpoint or ledger cannot be read. On Windows an access-denied PID check counts as alive.

## crew_stalled.py

```text
python3 <HERMES_HOME>/crew/crew_stalled.py [--check-minutes 60] [--project <PROJECT>] [--all] [--json]
```

From `sends.jsonl` it finds **open tasks**: the Orchestrator sent a `task` to an agent in a project and no closing message came back. A newer task for the same project and agent replaces the older one. It then compares with `turn-end.log`:

- **working**: the agent's latest turn record is a start after the task;
- **STALLED**: the latest record is an end after the task, and more than `--check-minutes` (default 60) have passed since the task or its last `ack`;
- **waiting**: no turn record yet, or only one from before the task (inconclusive, not stalled).

Only STALLED rows are printed unless `--all`; the exit status shows whether any is stalled. Without a sends log it prints "No sends log yet".

## crew_status.py

```text
python3 <HERMES_HOME>/crew/crew_status.py [--project <PROJECT>] [--profile <PROFILE>] [--not-safe] [--json] [--save <FILE>] [--diff-from <FILE>]
```

One row per project and agent thread, with a state, decided in this order:

| State | Meaning |
| --- | --- |
| `busy` | The latest presence (or hook, or gateway) event is a turn start. `busy?` when that start is older than three hours. |
| `job` | A tracked process runs in the agent's worktree, or `background_jobs` found work that would wake it. |
| `unsaved` | A worktree is dirty or ahead of its upstream. |
| `stalled` | `crew_stalled.py` reports an open task with an idle agent. |
| `unknown` | No event at all, or evidence could not be read (git error, process listing failed, ledger unreadable). |
| `safe` | None of the above: a restart would lose no known work. |

Extra: a row `project worktrees` lists worktrees that no agent owns. The agent-to-worktree mapping comes from an optional `worktrees` object in the address book, or else every worktree under the project root (from the workspace's `discord-projects.yaml`, a `channels:` block mapping channel IDs to paths) is listed unattributed. `--not-safe` hides safe rows. `--save` writes a snapshot of states; `--diff-from` compares to it and exits 1 on a successful comparison if an old `safe` key is now non-safe, including a vanished entry treated as `unknown`. A read or parse error also exits 1; inspect output before inferring the cause (`crew_status.py:250–273`).

Use: before `hermes gateway restart`, run `crew_status.py --not-safe`; restart only when it is empty or the owner accepts the listed losses. After the restart, `--diff-from` shows what changed.

## To verify

- The three-hour `busy?` threshold and the 60-minute stall default are code constants, not Hermes settings; no one has recorded why those values.
- Non-Windows runtime coverage remains untested. Source uses Windows CIM on Windows and `ps -eo pid=,args=` elsewhere; neither obtains another process's real cwd (`crew_status.py:79–101`).
- Hermes v1.0.2 creates `async_delegations` ([schema](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/persistence/sqlite/_schema_ddl.py#L448-L474)). A missing table is treated as no delegation items, not proof of no other background work (`crew_presence.py:85–97`).
