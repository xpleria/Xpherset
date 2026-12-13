# Config keys in use

classification: [ATTN-PUBLIC]

- **Scope:** Which configuration key families were inventoried and why inspect them?
- **Keywords:** config, keys, compression, delegation, gateway
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** live setup inventory I1, section 4, 2026-12-13; [Hermes profiles](https://hermesagent.com/docs/user-guide/profiles).

Last verified on Hermes v1.0.2 (2026-12-13).

The following values are from live config values, collected 2026-12-13 (I2), a seven-profile snapshot. Unset is not an explicit value.

| Setting | Collected value | Reason |
| --- | --- | --- |
| `compression.enabled`, `threshold`, `target_ratio` | `true`, `0.5`, `0.2` on all | Enables summarisation and bounds context. |
| `compression.protect_first_n`, `protect_last_n` | `3`, `20` on all | Preserves early and recent material. |
| `compression.threshold_tokens` | 200000 orchestrator, office, lead engineer, researcher; 160000 senior developer; 150000 senior expert; 80000 junior developer | Caps the calculated trigger by role. |
| `prompt_caching.cache_ttl` | `1h` except researcher unset | Reuses supported prefixes across pauses. |
| `display.busy_input_mode` | `steer` on all | Delivers mid-turn corrections at a tool-result boundary. |
| `discord.allow_bots` | `mentions` on all | Limits bot intake to addressed messages. |
| `discord.require_mention` | `true` five implementer roles; `false` office; unset orchestrator | Role-specific response gates. |
| `gateway.bot_loop_guard.enabled`, `max_hops` | `true` on all; `20` office, `40` others | Bounds bot exchanges while permitting crew replies. |
| `gateway.bot_loop_guard.window_seconds`, `max_events`, `cooldown_seconds` | `300`, `20`, `600` on all | Bounds repeated bot activity. |
| `gateway.bot_loop_guard.bot_replies_expect_reply` | `true` on all | Permits bot replies to elicit a turn. |
| `tool_loop_guardrails.warnings_enabled`, `hard_stop_enabled` | `true`, `false` on all | Warns without enabling the configured hard stop. |
| `agent.max_turns` | `500` on all | Limits tool-calling iterations. |
| `memory.memory_char_limit`, `memory.user_char_limit` | `2200`, `1375` on all | Bounds persistent memory text. |
| `delegation.backend` | `model_map` on all | Enables named routes. |
| `web.backend` | `exa` on all | Pins search and extraction backend. |
| `fallback_providers` | empty list on all | No automatic provider fallback is configured. |
| `approvals.mode` | unset on all | The documented default applies absent another override. |

I1 also records the union of key names; the following is not proof every profile uses each key.

| Key family | Reason to inspect |
| --- | --- |
| `_config_version`, `_default_plugins_installed`, `_left_core_installed`, `_left_core_scoped` | Configuration and installation bookkeeping. |
| `agent`, `auth`, `auxiliary` | Agent execution, authentication and auxiliary tasks. |
| `browser`, `code_execution` | Browser and code execution settings. |
| `compression`, `prompt_caching` | Context management and cache policy. |
| `cron`, `database`, `sessions` | Scheduling and persistence. |
| `delegation`, `moa` | Delegation and multi-model settings. |
| `discord`, `gateway`, `group_sessions_per_user`, `max_concurrent_sessions`, `platforms` | Messaging, routing and session controls. |
| `display`, `streaming` | User-facing presentation. |
| `fallback_providers` | Provider fallback configuration; see [rule](../50-cost-and-quota/40-no-fallback-rule.md). |
| `image_gen`, `stt`, `tts` | Media provider settings. |
| `kanban`, `onboarding`, `updates` | Workflow, onboarding and update settings. |
| `known_builtin_toolsets`, `known_plugin_toolsets`, `platform_toolsets`, `plugins` | Tool and plugin availability. |
| `mcp_servers`, `web` | External tools and search. |
| `memory`, `skills` | Memory and skills controls. |
| `model`, `runtime`, `terminal` | Model and execution environment. |
| `telemetry`, `tool_loop_guardrails` | Metrics and repeated-tool-call guardrails. |

The full key-name inventory is not a configuration template.
