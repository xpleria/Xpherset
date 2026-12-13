# crew_send and the address book

classification: [ATTN-PUBLIC]

- **Scope:** How does `crew_send.py` choose a target and thread, what does `addresses.json` contain, and what do `--project`, `--thread` and `--if-active` do?
- **Keywords:** crew_send, addresses.json, roles, aliases, projects, threads, --project, --thread, --if-active, --dry-run
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `<HERMES_HOME>/crew/crew_send.py` (read as code); structure of `<HERMES_HOME>/crew/addresses.json` (keys and value types only; no values were read); `hermes send --help` on v1.0.2.

Last verified on Hermes v1.0.2 (2026-12-13).

## Call

```text
python3 <HERMES_HOME>/crew/crew_send.py --from <PROFILE> --to <ROLE> --type <TYPE> \
  --ref "<topic> @ <branch> <commit>" --reply "<need, or none>" --body <FILE> \
  [--project <PROJECT>] [--thread <THREAD_ID>] [--dry-run] [--if-active] [--recheck-after <SECONDS>]
```

The body file holds only the message text ([message format](10-message-format.md)). Use an absolute path and a new file name per message, so another task's text is not sent by mistake (crew skill rule). Run `--dry-run` first when unsure: it prints the target, thread and full text and sends nothing.

What the script does, in order:

1. Loads `addresses.json` from its own directory (or from `$CREW_HOME/crew/` when `CREW_HOME` is set).
2. Resolves `--from` and `--to` through `aliases`, then checks both are in `roles`. The same role as sender and target is refused.
3. Checks the type against the seven allowed values.
4. Picks the project (below), then the thread: `--thread` if given, else `projects.<PROJECT>.threads.<TARGET>`. A missing thread ends the call.
5. Reads the body, refuses an empty body or one starting with `<@` or `[CREW]`.
6. Builds the message and runs `hermes [-p <sender>] send --to discord:<thread> --file <tmp> --json`. A non-zero exit prints the output and ends with "the message was NOT delivered".
7. After a successful send it attempts a best-effort log append with `reply_needed` (not `reply`) and writes `state/<sender>.json` separately. The send may have landed even if the later state write fails (`crew_send.py:158–180`). The turn-end hook reads that state file ([turn-end hook](30-turn-end-hook.md)).

For the sender `default` the script omits `-p`. The sender's bot posts the message; the target's thread is where the target listens.

## The address book

`addresses.json` is the one registry the scripts share. Update it whenever a thread changes. Values are never published: IDs are placeholders here. Structure:

```json
{
  "_note": "free text",
  "guild": "<GUILD_ID>",
  "roles": {
    "default":          {"title": "Orchestrator",      "name": "<ORCHESTRATOR_BOT_NAME>", "bot": "<ORCHESTRATOR_BOT_ID>"},
    "senior-developer": {"title": "Senior Developer",  "name": "<SENIOR_DEVELOPER_BOT_NAME>", "bot": "<SENIOR_DEVELOPER_BOT_ID>"}
  },
  "aliases": {
    "orchestrator": "default",
    "<BOT_NAME_LOWERCASE>": "senior-developer"
  },
  "projects": {
    "<PROJECT>": {
      "channel": "<PROJECT>_CHANNEL",
      "threads": {
        "default": "<PROJECT>_THREAD_ORCHESTRATOR",
        "senior-developer": "<PROJECT>_THREAD_SENIOR_DEVELOPER"
      }
    }
  }
}
```

- **`roles`** is keyed by profile name. The default profile is `default`. Each entry has `title` (used in message headers), `name` (used in script output) and `bot` (the Discord user ID used in the mention).
- **`aliases`** maps lowercase alternative names to role keys, so `--to orchestrator` works (which names are in use is the installation's choice). Lookup lowercases the argument.
- **`projects`** is keyed by a project key. `channel` is the project's channel ID; `threads` maps each role key to that role's thread ID. The turn-end hook and the status scripts use the same `threads` map to recognise an agent's own thread.
- **Optional `worktrees`** (per project, mapping a role key to a list of paths) is read by `crew_status.py` when present ([status](40-status-presence-stalled.md)). Local paths are kept out of this repository.
- Thread IDs are strings. A role may be missing from a project; sending to it ends with "has no thread for role".

## `--project`

With one project in the book, it is the default. With several, `--project` is required and an unknown key lists the known ones. The crew skill tells agents to always pass it.

## `--thread`

Overrides the role's thread for one send: used for a topic thread of a cross-project role (the crew skill's example is a chief-of-staff topic thread). The project's `threads` entry is not consulted for the thread, but a project key is still needed for the log line. The override changes only the outbound destination. A send may succeed while inbound admission rejects a nonmatching guild destination when the target has a nonempty allowlist; check parent matches and wildcard too (`crew_send.py:96–108,144–148`; [channel gate](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L5878-L5891)).

## `--if-active` and `--recheck-after`

`--if-active` skips a recipient that is known to be idle, so a message that only matters while the target works (a steer) is not sent to an agent with no work. The script's states (`recipient_state`):

1. **active** if `crew_presence.background_jobs` finds a background process or delegation routed to that thread;
2. else from `presence/<target>/<thread>.json`: `idle` or active (`busy`);
3. else from the last hook line for the thread in `logs/turn-end.log`: an `end` means idle, a `start` active;
4. else `unknown`.

Only a known `idle` is skipped. `unknown` still sends. A skip prints `skipped <name>: idle` and logs a `skipped-idle` line to `sends.jsonl`.

With `--recheck-after <seconds>` (0 to 120), the script waits once after the first pass and re-checks each skipped target. If it became active, or its state is unknown, the message is sent as a *late delivery* (logged as `late-delivery`); if it is still idle nothing is sent. `--dry-run` prints what would happen.

## Several targets

`--to a,b` sends the same message to each role in turn. A failure for one is printed and the others still go; the exit code is 1 if any failed. A single failing target stops with its own error.

## Unjoined threads

The standalone REST sender posts directly without joining first. An accessible public thread needs parent access and `SEND_MESSAGES_IN_THREADS`, not prior membership; a private thread additionally needs membership or moderator access. Locks, archived state and effective permissions can affect sending. Receipt does not prove the recipient started a turn; live memberships were not checked ([REST sender](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L6730-L6804); [threads](https://docs.discord.com/developers/topics/threads)).
