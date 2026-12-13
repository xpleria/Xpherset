# R1 — Hermes facts and upstream links

classification: [ATTN-PUBLIC]

- **Scope:** Which sources support the initial setup, Discord, and Google AI Studio pages?
- **Keywords:** Hermes, Discord, gateway, delegation, quotas, Google AI Studio
- **Status:** forge: active — research handoff, not a setup test
- **Updated:** 2026-12-13
- **Sources:** Official documentation, tagged source where noted, and the release API; see below.

Last verified on Hermes v1.0.2 (version checked with `hermes --version`; live documentation and tagged source checked on 2026-12-13; no setup walkthrough or configuration change performed).

## Hermes link targets

- **Install:** Use the official installation guide to choose a desktop bundle, source installer or another distribution for your OS — [Installation](https://hermesagent.com/docs/getting-started/installation) [1]; read 2026-12-13.
- **Profiles:** Separate Hermes profiles isolate configuration, memory and session state; they are not two writers sharing one home — [Profiles](https://hermesagent.com/docs/user-guide/profiles) [2]; read 2026-12-13.
- **Gateway:** The messaging gateway runs the agent for incoming chat events and sends replies back to the originating platform — [Messaging Gateway](https://hermesagent.com/docs/user-guide/messaging) [3]; read 2026-12-13.
- **Discord setup:** The gateway wizard validates the bot token, checks Message Content Intent and provides an invite link — [Discord setup](https://hermesagent.com/docs/user-guide/messaging/discord) [4]; read 2026-12-13.
- **Hooks:** Gateway lifecycle hooks load trusted code placed in the hooks directory; they are distinct from plugins and should be reviewed before placement — [Event Hooks](https://hermesagent.com/docs/user-guide/features/hooks) [5]; read 2026-12-13.
- **Scheduled jobs:** Hermes cron manages one-time and recurring jobs, including agent runs and script-only jobs (`no_agent`) — [Scheduled Tasks](https://hermesagent.com/docs/user-guide/features/cron) [6]; read 2026-12-13.
- **Approval modes:** `approvals.mode` supports `smart` (default risk assessment), `manual` (prompt for flagged commands) and `off` (skips the approval layer, not hard safety rules) — [Security](https://hermesagent.com/docs/user-guide/security#approval-modes) [7]; read 2026-12-13.
- **Busy input:** `display.busy_input_mode: steer` injects text into the active run at the next tool-result boundary; default `interrupt` redirects the active turn, while `queue` defers to another turn — [Messaging Gateway](https://hermesagent.com/docs/user-guide/messaging#queue-vs-interrupt-vs-steer-busy-input-mode), [tagged gateway source](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_busy.py) [3][21]; read 2026-12-13.
- **Bot intake and loop limit:** `discord.allow_bots: mentions` gates bot intake on a mention; independently, `gateway.bot_loop_guard.max_hops` defaults to four bot messages per exchange after a human message, and `bot_replies_expect_reply` defaults to false — [Discord](https://hermesagent.com/docs/user-guide/messaging/discord), [Messaging Gateway](https://hermesagent.com/docs/user-guide/messaging#other-bots-in-a-chat), [tagged loop guard](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/bot_loop_guard.py) [4][3][20]; read 2026-12-13.
- **Allowed/ignored channels:** `discord.allowed_channels` restricts guild response scope; `discord.ignored_channels` takes precedence even over mentions, and an ignored parent also suppresses its threads; confirm effective Discord and Hermes access separately — [Discord configuration](https://hermesagent.com/docs/user-guide/messaging/discord#configuration-reference), [tagged adapter](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py) [4][16]; read 2026-12-13.
- **Subagent routes:** Default delegation inherits the parent model unless overridden; the official advanced-delegation plugin adds named `model_map` routes and `profile_routes` for per-task selection — [Subagent Delegation](https://hermesagent.com/docs/user-guide/features/delegation) [8]; read 2026-12-13.
- **MCP servers:** Hermes discovers tools on local stdio or remote Streamable HTTP MCP servers; remote OAuth is supported — [MCP](https://hermesagent.com/docs/user-guide/features/mcp) [9]; read 2026-12-13.
- **Browser vault:** The vault fills saved logins in the browser without exposing passwords to the agent; the saved login is bound to the site's origin — [Passwords & Logins](https://hermesagent.com/docs/user-guide/features/credential-vault) [10]; read 2026-12-13.
- **Web search:** Exa is a supported backend for both web search and extraction; Hermes documents both a keyed route and a keyless option — [Web Search & Extract](https://hermesagent.com/docs/user-guide/features/web-search) [11]; read 2026-12-13.
- **Context compression:** Hermes summarizes older conversation material; `compression.threshold_tokens` optionally caps the calculated local compression trigger — [Context Compression and Caching](https://hermesagent.com/docs/developer-guide/context-compression-and-caching) [12]; read 2026-12-13.
- **Prompt caching:** On supported Claude routes, Hermes adds prefix-cache markers and `prompt_caching.cache_ttl` can be `auto`, `5m` or `1h`; changing the prefix can lose a cache hit — [Prompt Caching (Anthropic)](https://hermesagent.com/docs/developer-guide/context-compression-and-caching#prompt-caching-anthropic) [12]; read 2026-12-13.
- **Current stable release:** The GitHub latest-release API returned v1.0.2, neither draft nor prerelease; the same version was present in the CLI — [Latest release API](https://api.github.com/repos/NousResearch/hermes-agent/releases/latest) [13]; read 2026-12-13.

## Discord: intents and permissions

- **App installation:** Use the `bot` and `applications.commands` scopes for the server invite in Hermes's documented setup — [Hermes Discord](https://hermesagent.com/docs/user-guide/messaging/discord) [4]; read 2026-12-13.
- **Message Content Intent:** Enable it in Developer Portal → Bot → Privileged Gateway Intents; Hermes always requests it, and Discord closes the connection if a requested privileged intent is not enabled or approved — [Hermes Discord](https://hermesagent.com/docs/user-guide/messaging/discord), [Discord Gateway](https://docs.discord.com/developers/events/gateway#privileged-intents), [tagged adapter](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py) [4][14][16]; read 2026-12-13.
- **Server Members Intent:** The Hermes setup checklist says to enable it; the same page's troubleshooting section and the v1.0.2 adapter clarify that Hermes requests it for username-based allowlists or role allowlists, not for a numeric-user-only allowlist; Presence Intent is not required — [Hermes Discord](https://hermesagent.com/docs/user-guide/messaging/discord), [Discord Gateway](https://docs.discord.com/developers/events/gateway#privileged-intents), [tagged adapter](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py) [4][14][16]; read 2026-12-13.
- **Text baseline:** Hermes lists View Channels, Send Messages, Embed Links, Attach Files and Read Message History; check the bot's effective permissions in the destination channel as well as its server role — [Hermes Discord](https://hermesagent.com/docs/user-guide/messaging/discord#required-permissions), [Discord Permissions](https://discord.com/developers/docs/topics/permissions) [4][15]; read 2026-12-13.
- **Threaded crew:** Sending inside a thread requires Send Messages in Threads; grant Create Public Threads only if the bot needs to create them and Add Reactions if it should acknowledge with reactions; the voice invite additionally grants Connect and Speak — [Hermes Discord](https://hermesagent.com/docs/user-guide/messaging/discord#recommended-additional-permissions), [Discord Permissions](https://discord.com/developers/docs/topics/permissions) [4][15]; read 2026-12-13.

## Google AI Studio and Gemini Developer API free tier

- **What is free:** Google AI Studio access and free input/output tokens for eligible Gemini API models within quota; eg Gemini 4 Hydrogen has free input/output while Gemini 4 Carbon and Neon do not, and Hydrogen's free tier does not include Google Search or Maps grounding — [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) [17]; read 2026-12-13.
- **Rate limits:** Limits are per project, not per key, typically requests/minute, input tokens/minute and requests/day (daily reset at midnight Pacific); limits vary by model, account and tier, and AI Studio shows active limits rather than a universal free quota — [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) [18]; read 2026-12-13.
- **Published example, not a crew allowance:** Gemini Transcribe 1 free standard interactive limits are 30 requests/minute, 100,000 tokens/minute and 300 requests/day; the crew's active limits were not checked — [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) [18]; read 2026-12-13.
- **Unpaid data use:** Google may use submitted content and outputs to develop and improve services and may have humans review them; Google says not to send sensitive, confidential or personal information under the Unpaid Services terms — [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms) [19]; read 2026-12-13.
- **Regional and billing distinction:** For users in the EEA, Switzerland or the UK, the Paid Services data-use clauses apply even to free use, and API clients made available to users there must use Paid Services; Paid Services prompts/responses are not used to improve products but may be logged for limited safety/legal purposes, and the terms separately classify qualifying AI Studio access tied to active billing or Workspace enterprise as Paid Services — [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms) [19]; read 2026-12-13.

**Handoff:** Keep live profile settings, effective channel access and any active Google quota separate from upstream defaults. Those account- or deployment-specific checks are not part of this source review.

## Sources

[1] https://hermesagent.com/docs/getting-started/installation
[2] https://hermesagent.com/docs/user-guide/profiles
[3] https://hermesagent.com/docs/user-guide/messaging
[4] https://hermesagent.com/docs/user-guide/messaging/discord
[5] https://hermesagent.com/docs/user-guide/features/hooks
[6] https://hermesagent.com/docs/user-guide/features/cron
[7] https://hermesagent.com/docs/user-guide/security
[8] https://hermesagent.com/docs/user-guide/features/delegation
[9] https://hermesagent.com/docs/user-guide/features/mcp
[10] https://hermesagent.com/docs/user-guide/features/credential-vault
[11] https://hermesagent.com/docs/user-guide/features/web-search
[12] https://hermesagent.com/docs/developer-guide/context-compression-and-caching
[13] https://api.github.com/repos/NousResearch/hermes-agent/releases/latest
[14] https://docs.discord.com/developers/events/gateway
[15] https://discord.com/developers/docs/topics/permissions
[16] https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py
[17] https://ai.google.dev/gemini-api/docs/pricing
[18] https://ai.google.dev/gemini-api/docs/rate-limits
[19] https://ai.google.dev/gemini-api/terms
[20] https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/bot_loop_guard.py
[21] https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_busy.py
