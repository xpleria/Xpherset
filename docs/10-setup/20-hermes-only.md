# Hermes only

classification: [ATTN-PUBLIC]

- **Scope:** What works without a messaging gateway, and can crew messaging work without Discord?
- **Keywords:** Hermes only, CLI, cron, delegation, crew_send, not supported, no Discord
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** live crew scripts `<HERMES_HOME>/crew/crew_send.py`, `crew_status.py`, `hook/handler.py` (read as code); Hermes v1.0.2 source `cron/scheduler.py`; `hermes send --help`, `hermes cron --help`, `hermes cron create --help`, `hermes chat --help`; [Scheduled Tasks](https://hermesagent.com/docs/user-guide/features/cron); [Subagent Delegation](https://hermesagent.com/docs/user-guide/features/delegation).

Last verified on Hermes v1.0.2 (2026-12-13).

## What this variant is

One or more profiles used from the CLI or the desktop app. There are no Discord bots or per-agent Discord threads. The Discord crew scripts do not provide messaging here; Hermes still has local Bot Chat, Group Chat and [delegation](https://hermesagent.com/docs/user-guide/features/delegation). Profile creation is in [bootstrap](10-bootstrap.md) and the profile layout in [multi-profile crew](40-multi-profile-crew.md).

## Can crew_send work without Discord?

**No. Crew messaging through `crew_send.py` is not supported in this setup.** The code ties it to Discord in four places:

- **Delivery command.** `crew_send.py` builds `hermes [-p <sender>] send --to discord:<thread> --file <tmp> --json`. The `discord:` prefix is a literal in the script; no other platform is selectable.
- **Addressing.** `addresses.json` holds a Discord bot ID per role (`roles.<profile>.bot`) and a Discord thread ID per role and project (`projects.<key>.threads.<profile>`). The message starts with `<@BOT_ID>`, Discord's mention syntax.
- **The turn-end hook.** `hook/handler.py` skips a turn whose `platform` does not contain `discord` and posts its notice with `hermes send --to discord:<thread>`. Without Discord it does nothing (it logs "skip non-Discord").
- **Presence.** The hook writes presence records only for Discord turns, and `crew_status.py` reads Discord inbound and response events from `gateway.log` as a fallback. Without Discord the states `busy`, `idle` and `stalled` have no source.

`hermes send` itself accepts other platforms (`hermes send --list`), but it needs a configured messaging platform and runs no agent loop (its help text says "no LLM, no agent loop"). Whether the receiving side starts a turn depends on that platform's gateway adapter. Porting `crew_send.py` to another messaging platform is not documented here: **to verify**.

## What a Hermes-only crew uses instead

Only mechanisms that exist in v1.0.2 are listed. None is a drop-in replacement for crew messages; each is marked with what is confirmed and what is not.

| Need | Mechanism | Confirmed | To verify |
| --- | --- | --- | --- |
| A main agent hands a bounded subtask to a helper | Subagent delegation (`delegate_task`; routes and models per `delegation.*` config) | Documented in [Subagent Delegation](https://hermesagent.com/docs/user-guide/features/delegation); the helper returns its result to the calling agent | Delegation is parent-to-child only; there is no child-to-sibling message |
| Start work in another profile | `hermes -p <PROFILE> chat -q "<task>"` (single query) or `--query-file <path>` | Both options exist in `hermes chat --help`; `-p` selects the profile | Using this as a hand-off between agents is not tested here |
| Hand-over of state between sessions | Files in the repository: a handoff note and a progress file written at the end of a task, read at the start of the next | Practice from the crew rules (one session per task, handoff note at the end) | none; a plain file convention |
| Time-triggered work or a wake-up | `hermes cron create` (agent job, or `--no-agent` script job) | The commands exist in `hermes cron --help`; jobs are one-shot or recurring | A full gateway ticks without external messaging; sessions-only starts no ticker. External `hermes cron tick` runs one pass without a gateway: `no_agent` jobs can run bare, but agent jobs require a running gateway ([boot](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_bootstrap.py#L495-L520); [tick](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/hermes_cli/cron.py#L325-L335)) |
| Deliver a job's output into another local profile | `hermes cron create --deliver bot-chat[:<PROFILE>]` or `room:<ROOM_ID>[@<PROFILE>]` | Both targets appear in `hermes cron create --help` (described as injecting into a profile's Bot Chat, or posting into a Group Chat that wakes only the bots it mentions) | Neither needs an external messaging adapter. Bot Chat submits to the target profile's live authority and can park a delivery for retry; room delivery requires an existing accessible hosted room in the owning store. Posting and running a bot turn are distinct ([Bot Chat](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler_delivery.py#L793-L811); [room](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler_delivery_room.py#L102-L135)) |

`--deliver local` uses a local delivery lane, not a fallback to external chat. `bot-chat[:<PROFILE>]` and `room:<ROOM_ID>[@<PROFILE>]` are distinct local surfaces with the requirements above; `origin` is not a portable no-platform delivery target ([delivery branches](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler_delivery.py#L1934-L1970); [cron guide](https://hermesagent.com/docs/user-guide/features/cron)).

## Rules for this variant

- Every stop is still a written note: with no `crew_send`, the closing note goes into the repository (handoff note, progress file) so that the next session can read it. This is a convention; no hook enforces it here.
- Do not copy the crew scripts into a Hermes-only setup expecting them to run: `crew_send.py`, `crew_status.py` and the turn-end hook all depend on Discord as shown above.
- The crew-communication pages in [crew communication](../30-crew-communication/00-crew-communication-index.md) describe the Discord variant only.
