# Hermes + Discord

classification: [ATTN-PUBLIC]

- **Scope:** How is a Discord server set up so that each crew agent has its own bot, its own project threads and the right listening rules?
- **Keywords:** Discord, bot, token, intents, permissions, invite, channel, thread, allowed_channels, ignored_channels, require_mention, allow_bots, bot loop guard, busy_input_mode, steer
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Discord setup](https://hermesagent.com/docs/user-guide/messaging/discord) (read 2026-12-13); [Messaging Gateway](https://hermesagent.com/docs/user-guide/messaging); Hermes v1.0.2 source: `plugins/platforms/discord/adapter.py`, `gateway/bot_loop_guard.py`, `gateway/run_busy.py`, `gateway/run_config_loaders.py`; [Discord Gateway intents](https://docs.discord.com/developers/events/gateway#privileged-intents); [Discord Permissions](https://discord.com/developers/docs/topics/permissions); live crew scripts `<HERMES_HOME>/crew/` (read as code).

Last verified on Hermes v1.0.2 (2026-12-13).

Discord basics (account, Developer Mode, server creation) are Discord's own documentation and are not repeated. Placeholders: `<GUILD_ID>`, `<PROFILE>`, `<PROJECT>`, `<PROJECT>_CHANNEL`, `<PROJECT>_THREAD_<ROLE>`, `<ORCHESTRATOR_BOT>`, `<OWNER_USER_ID>`. Real IDs never enter this repository.

## 1. Model: one bot per agent

Each agent is its own Hermes profile with its own Discord application and bot. One bot per agent is what lets a message carry a distinct author, lets a mention address one agent, and lets each profile keep its own allowlists. A single gateway process serves all profiles (see [multi-profile crew](40-multi-profile-crew.md)); each profile loads its own bot token.

Do not reuse one token in two profiles: two profiles holding one bot token collide (`hermes profile create --clone-channels` warns about this and refuses when the source is served by a live multiplexed gateway).

## 2. Create one application and bot per agent

Repeat for every profile. Steps are in the Hermes Discord guide; what a crew changes is marked.

1. Developer Portal, **New Application**, one per agent. Name the bot after the role so the author is readable in threads.
2. **Bot** page: Public Bot ON if you use the Discord-provided install link (OFF is possible with a manually built invite URL, below). Require OAuth2 Code Grant OFF.
3. **Privileged Gateway Intents** (Bot page), see section 3.
4. **Reset Token** and copy it once. The token goes into that profile's `.env`, section 4.
5. **Invite** the bot to the guild with the scopes and permissions in section 5.
6. Note the bot's user ID (Discord Developer Mode, copy ID) for `addresses.json` ([crew_send and addresses](../30-crew-communication/20-crew-send-and-addresses.md)).

First create the application and obtain its token in Discord. `hermes gateway setup` accepts and validates the token, reports intent status and prints an invite link; the operator installs the bot and separately records its bot user ID for crew routing ([setup](https://hermesagent.com/docs/user-guide/messaging/discord); [onboarding](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/onboarding.py)).

## 3. Privileged intents

| Intent | Needed by the crew? | Why |
| --- | --- | --- |
| Message Content | **Yes, always** | Hermes always requests it (`intents.message_content = True` in the adapter). If it is off, Discord closes the connection and the bot stays offline; `gateway.log` then says Discord rejected the connection because privileged intents are not enabled. |
| Server Members | Only for username or role allowlists | The adapter sets the members intent only when `DISCORD_ALLOWED_USERS` contains a non-numeric entry (a username) or `DISCORD_ALLOWED_ROLES` is set (`_needs_server_members_intent`). With numeric user IDs it is not requested. The Hermes setup checklist lists it as required; the adapter and the guide's troubleshooting section narrow that. Enabling it in the portal when it is not requested does no harm. |
| Presence | No | Not requested. |

REST access is endpoint-specific, not a general intent bypass: List Guild Members requires the intent enabled regardless of Identify intents. Copy a known numeric ID in Developer Mode if that is all setup requires ([HTTP restrictions](https://docs.discord.com/developers/events/gateway#http-restrictions)).

## 4. Token and `.env`

- The token is stored as `DISCORD_BOT_TOKEN` in the profile's own `.env`: `<HERMES_HOME>/.env` for the default profile, `<HERMES_HOME>/profiles/<PROFILE>/.env` for every other profile.
- A human pastes the token into the file. By crew rule agents never read, print, move or commit `.env` or handle credentials. A prompt depends on tool, effective approvals and policy, not a universal file-read guard ([security](https://hermesagent.com/docs/user-guide/security#approval-modes)). This page never shows a value.
- Next to it: `DISCORD_ALLOWED_USERS=<OWNER_USER_ID>` (numeric IDs; other effective channel, role, allow-all or pairing grants may also admit humans; see [configuration](https://hermesagent.com/docs/user-guide/messaging/discord#configuration-reference) and [admission](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L1649-L1664)). `hermes profile create --clone` leaves tokens and allowlists out of the copy, so each new profile needs these two lines added by hand.
- Environment variables take precedence over the same keys in `config.yaml` (Hermes Discord guide; the adapter's `_gate_raw` reads the environment first, then the config).

## 5. Invite scopes and permissions

Scopes: `bot` and `applications.commands`.

Permissions: the guide recommends `309237763136`, but this is not least privilege for sending text into existing threads. The optional permissions are identified below ([permissions](https://docs.discord.com/developers/topics/permissions); [thread permissions](https://docs.discord.com/developers/topics/threads#permissions)).

| Permission | Why the crew needs it |
| --- | --- |
| View Channels | See the project channel and its threads. |
| Send Messages | Reply in channels. |
| **Send Messages in Threads** | Every crew message and every reply goes into a thread: `crew_send` posts with `hermes send --to discord:<thread_id>`. Without this permission a send into a thread fails. |
| Embed Links, Attach Files | Reports and file outputs. |
| Read Message History | Conversation context. |
| Create Public Threads | Only if the bot is to create threads. The crew's threads are made by the owner; the permission also serves Hermes' auto-threading (section 6). |
| Add Reactions | Acknowledge a message with a reaction (for example when a task arrives). |

The minimal level (`117760`) omits the three thread and reaction permissions; the full level (`309240908864`) adds voice. Manual invite URL form (from the guide): `https://discord.com/oauth2/authorize?client_id=<APPLICATION_ID>&scope=bot+applications.commands&permissions=309237763136`. Update effective role/channel grants directly or via an install link, then check the destination. The full integer adds Connect and Speak; the recommended integer adds Add Reactions, Create Public Threads and Send Messages in Threads to the minimal base ([wizard mask](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/onboarding.py#L18-L51)).

Check the **effective** permissions in the destination channel as well as the server role. Channel overrides can remove what the role grants. Parent `VIEW_CHANNEL` is required. Private-thread access additionally requires invitation/membership or moderator `MANAGE_THREADS`; posting to accessible public threads needs no prior membership. Actual crew-thread visibility and membership remain unverified ([threads](https://docs.discord.com/developers/topics/threads#public--private-threads)).

## 6. Channels and threads

- **One channel per project** (`<PROJECT>_CHANNEL`). The project's working folder is looked up from the channel ID in a map file kept outside the repository (the Hermes workspace's `discord-projects.yaml`; `crew_status.py` reads its `channels:` block, a channel ID key with `path:` entries beneath it).
- **One thread per agent per project**, created in that channel (`<PROJECT>_THREAD_<ROLE>`). Hermes keeps each thread as its own session, isolated from the parent channel's history. Because agent and project give one thread, one agent works in several projects through several threads and sessions.
- A **cross-project role** with its own channel (for example a chief-of-staff role) gets its thread IDs entered in each project's `threads` map, or its own channel; messages to a topic thread are addressed with `crew_send --thread`.
- Threads are created by a human (or by Discord auto-threading); the IDs are entered in `addresses.json` afterwards. IDs come from Developer Mode (copy ID) or from `GET /guilds/<GUILD_ID>/threads/active` filtered by `parent_id`, using the bot token from a scratch script that prints results only.
- **Auto-threading.** `discord.auto_thread` (`DISCORD_AUTO_THREAD`) defaults to `true`: it applies only to eligible admitted messages outside existing threads and DMs; replies, excluded channels, voice-linked channels and ordinary free-response channels by default do not auto-thread, and creation can fail ([adapter](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L5911-L5951)). For a crew that works only in prepared threads, mention agents inside their thread, or decide whether to set it to `false` (to verify against the live setup; its value was not recorded).

## 7. Which messages a bot accepts

In the order the Discord adapter applies them for a message from a **human**:

1. Author check: `DISCORD_ALLOWED_USERS` or `DISCORD_ALLOWED_ROLES` (or `DISCORD_ALLOWED_CHANNELS`, or an allow-all flag). With none of these the gateway refuses.
2. Third-party mention filtering (`DISCORD_IGNORE_NO_MENTION`, default `true`): a human mention of someone else may pass in a tracked bot thread or free-response channel; an other-bot-only mention is vetoed.
3. `discord.allowed_channels`: if set, the message must come from a listed channel, or a thread whose **parent** is listed. A thread ID matches that thread only.
4. `discord.ignored_channels`: an ignored parent also silences its threads.
5. `discord.require_mention` (default `true`): exceptions include free-response channels and already joined threads; voice-linked text is also accounted for. For multi-bot threads consider `discord.thread_require_mention: true` (default `false`). Admission precedes channel gates ([admission](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L1649-L1711); [channel gates](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L5878-L5909)).

For a message from **another bot** the author allowlist is not applied; `discord.allow_bots` decides (`none` default, `mentions`, `all`), and `DISCORD_BOTS_REQUIRE_INLINE_MENTION` (default `true`) demands a literal `<@BOT_ID>` in the text. Channel and mention gates still apply; tagged debounce continuations can pass without repeating the tag. A message from another bot that mentions a different bot and not this one is not admitted either.

### allow_bots: mentions

Set `discord.allow_bots: mentions` in every crew profile. It is what makes a crew message work: `crew_send` places the target's literal mention first, which normally satisfies the mention gate but does not guarantee admission. Tagged debounce continuations can pass without repeating the tag. `all` bypasses the `mentions` mode check, not the independent inline-mention gate, channel gates or loop guard ([adapter](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L1618-L1674)); `none` (the default) makes bot-to-bot messaging impossible.

### allowed_channels and ignored_channels per bot: worked example

Placeholders: project `<PROJECT>`, channel `<PROJECT>_CHANNEL`, threads `<PROJECT>_THREAD_ORCHESTRATOR`, `..._SENIOR_DEVELOPER`, `..._LEAD_ENGINEER` and so on.

Design reasoning, from the adapter's matching rules:

- An implementer lists **only its own thread IDs** in `allowed_channels` (one per project). It would be wrong to list the channel: a listed parent admits every thread under it, including other agents' threads.
- The Orchestrator can also allowlist explicit thread IDs. This setup instead chose a default-profile denylist without an allowlist; it lists the **other roles' thread IDs** in `ignored_channels`. Listing a parent would admit its threads, so enumerate any other channels or listeners required by the role as design rationale, not a Hermes limitation ([channel matching](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L5878-L5891); I1 §5).
- `require_mention: true` on implementers, so that an unrelated message in a shared place does not start a turn.

Orchestrator (`hermes config set` against the default profile; values are comma-separated IDs):

```yaml
# <HERMES_HOME>/config.yaml (excerpt, placeholders)
discord:
  allow_bots: mentions
  ignored_channels: "<PROJECT>_THREAD_SENIOR_DEVELOPER,<PROJECT>_THREAD_LEAD_ENGINEER,<PROJECT>_THREAD_RESEARCHER,<PROJECT>_THREAD_JUNIOR_DEVELOPER,<OTHER_PROJECT>_THREAD_SENIOR_DEVELOPER"
```

Senior Developer (profile `senior-developer`), working in two projects:

```yaml
# <HERMES_HOME>/profiles/senior-developer/config.yaml (excerpt, placeholders)
discord:
  allow_bots: mentions
  require_mention: true
  allowed_channels: "<PROJECT>_THREAD_SENIOR_DEVELOPER,<OTHER_PROJECT>_THREAD_SENIOR_DEVELOPER"
```

From a shell: `hermes -p senior-developer config set discord.allowed_channels "<id>,<id>"`. Tagged ingress refreshes live gate keys on the owning profile config change, including `allowed_channels`, `ignored_channels` and `allow_bots`. Not all settings reload: Members Intent and username resolution remain connect-time. Test effective behavior ([live gates](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter_live_gates.py#L1-L23)).

Pitfall seen in the live crew (reported by the crew skill, not confirmed by the adapter code): with multiplexed profiles an owner message in an implementer's thread woke the Orchestrator although the thread was in its `ignored_channels`; the same list was then also set as `DISCORD_IGNORED_CHANNELS` in the default profile's `.env`. Confirm after a restart that an owner message in an implementer thread does not wake the Orchestrator. **To verify.**

## 8. Bot-to-bot loops: `gateway.bot_loop_guard`

Admitting bot messages (`allow_bots`) decides only whether they are accepted; two agents answering each other would never stop. The guard in `gateway/bot_loop_guard.py` limits that. Settings are re-read on every message, so a `config set` takes effect without a restart. Defaults from `BotLoopGuardSettings`:

| Key | Default | Meaning |
| --- | --- | --- |
| `enabled` | `true` | Guard on. |
| `max_hops` | `4` | After a human message starts a chain, at most this many bot messages are admitted; the next is dropped (state `max_hops`). A human message resets the chain. |
| `bot_replies_expect_reply` | `false` | With `false`, a bot answering the reply this bot just delivered to it is not answered again (state `reply_to_reply`). |
| `max_events` | `20` | Burst budget: the first 20 bot events in the default window can debit the budget, even if the subsequent chain gate rejects them; the next trips cooldown. |
| `window_seconds` | `300` | Length of that window. |
| `cooldown_seconds` | `600` | After a trip, bot messages in that conversation are dropped for this long; also the idle time after which a chain is forgotten. |

Also from the code: a repeated bot text can be rejected as `duplicate` after debiting burst budget, and after a turn fails on billing or authentication the conversation is held until a human message arrives or a turn succeeds (or the provider's reset time passes).

**Why the crew changes two defaults.** With `bot_replies_expect_reply: false`, the guard denies a subsequent message from the same bot this recipient last replied to in that tracked conversation; being a report or answering a task is not independently sufficient ([guard](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/bot_loop_guard.py#L171-L200); [conversation key](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/authz_mixin.py#L827-L869)). Every crew profile therefore sets `gateway.bot_loop_guard.bot_replies_expect_reply: true` and a higher `max_hops`: live config values collected 2026-12-13 show `max_hops: 40` in the six crew-agent profiles and `20` in the Chief of Staff profile, with `bot_replies_expect_reply: true` in all of them. The owner's next message resets the chain.

```text
hermes -p <PROFILE> config set gateway.bot_loop_guard.bot_replies_expect_reply true
hermes -p <PROFILE> config set gateway.bot_loop_guard.max_hops 40
```

Both caps apply: burst admission runs first in normal and busy ingress, then the chain gate. Duplicate, reply-to-reply and over-hop rejections may already have consumed burst budget. A human message clears the chain, not the burst counter or cooldown ([inbound](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_inbound.py#L250-L259); [busy](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_busy.py#L1095-L1103); [guard](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/bot_loop_guard.py#L149-L200)). If a report is missed, grep `gateway.log` for "Bot loop guard".

## 9. Messages that arrive during a turn: `display.busy_input_mode`

`display.busy_input_mode` decides what happens when a message reaches a session that is already running a turn. Values (gateway source `run_busy.py` and `run_config_loaders.py`; anything other than `queue` or `steer` means `interrupt`):

| Mode | Effect |
| --- | --- |
| `interrupt` (default) | The running turn is redirected or aborted and the new message is handled. Work in progress tends to end early. |
| `queue` | The message waits and becomes the next turn after the current one. |
| `steer` | The text is injected into the running turn at the next tool-result boundary; the turn carries on. It does not start a fresh task. |

**The recorded setup uses `steer`** on every profile, including the Orchestrator (I1; I2). A crew message arriving mid-task is a correction or an added fact, not a replacement; `interrupt` would cut the implementer's task off, and `queue` would delay the correction until the turn is over. `steer` and `queue` also keep messages across a gateway restart drain (`_queue_during_drain_enabled`); `interrupt` drops them. `interrupt` remains an option; older skill guidance describing it as the Orchestrator setting does not match the recorded snapshot.

An implementer that is idle simply starts a new turn on any admitted message. A message sent while an agent works should therefore say what to correct and to continue the existing plan at the next safe point.

## 10. Checklist

- [ ] One application per agent, Message Content Intent on, Server Members only if usernames or roles are allowlisted.
- [ ] Token pasted by a human into the profile's `.env`; `DISCORD_ALLOWED_USERS` set to numeric IDs.
- [ ] Invited with scopes `bot` and `applications.commands` and integer `309237763136` (or equivalent); effective permissions in each thread checked.
- [ ] Channel per project, thread per agent per project; IDs entered in the address book.
- [ ] Per profile: `allow_bots: mentions`; implementers `require_mention: true` and own threads in `allowed_channels`; Orchestrator's `ignored_channels` lists the others' threads.
- [ ] Per profile: loop guard `bot_replies_expect_reply: true`, `max_hops` raised; `busy_input_mode: steer` on all profiles in the recorded setup.
- [ ] Check whether each setting refreshes live or needs reconnect/restart; schedule necessary restarts at a safe moment.
- [ ] Live test: a crew message that mentions the target posted into its thread starts a turn; its reply starts a turn in the sender's session.
