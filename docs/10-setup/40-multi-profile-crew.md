# Multi-profile crew

classification: [ATTN-PUBLIC]

- **Scope:** How do profiles map to crew roles, bots, threads and files when one gateway serves several agents?
- **Keywords:** profile, multiplex_profiles, gateway, bot token, hooks, SOUL.md, default profile
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `hermes profile create --help` and `hermes cron status` (v1.0.2); Hermes v1.0.2 source `gateway/hooks.py` (per-profile hook registries under `gateway.multiplex_profiles`); live crew scripts `<HERMES_HOME>/crew/crew_presence.py`, `hook/handler.py`, `install_crew_rules.py` (read as code); [Profiles](https://hermesagent.com/docs/user-guide/profiles).

Last verified on Hermes v1.0.2 (2026-12-13).

## One profile per agent

A profile is a self-contained Hermes home. The default profile is `<HERMES_HOME>` itself; every other profile lives in `<HERMES_HOME>/profiles/<PROFILE>/`. One crew role is one profile, and one profile is one Discord bot.

| Part | Where it lives per profile | What the crew puts there |
| --- | --- | --- |
| Model, provider, tools | `config.yaml` | The role's model route (see model-selection pages once written). |
| Bot token, allowed users | `.env` | `DISCORD_BOT_TOKEN`, `DISCORD_ALLOWED_USERS`; pasted by a human, never by an agent. |
| Discord rules | `config.yaml`, section `discord:` | `allow_bots`, `require_mention`, `allowed_channels`, `ignored_channels` ([Discord page](30-hermes-discord.md)). |
| Gateway rules | `config.yaml`, sections `gateway:` and `display:` | `bot_loop_guard` and `busy_input_mode`. |
| Role identity and standing rules | `SOUL.md` | Role, duties, and the always-on crew rules that `install_crew_rules.py` writes. |
| Memory, skills, sessions | `memories/`, `skills/`, `state.db` | Isolated per profile by default; explicit links and external services can be shared ([Profiles](https://hermesagent.com/docs/user-guide/profiles)). |
| Hooks | `hooks/<NAME>/` | The turn-end hook ([turn-end hook](../30-crew-communication/30-turn-end-hook.md)). |

The crew scripts' address book calls the default profile `default` and every other profile by its profile name. The default profile is the Orchestrator in this setup; this is a choice, not a Hermes rule.

## Creating the profiles

```text
hermes profile create <PROFILE> --clone-from <SOURCE> --description "<role duties>"
```

`--clone` and `--clone-from` copy `config.yaml`, `.env`, `SOUL.md` and skills, and leave messaging bot tokens and allowlists behind, so every cloned profile starts without a bot. Do not use `--clone-channels` for a crew: two profiles holding one token collide. Add the profile's own token and allowlist by hand afterwards ([Discord page, section 4](30-hermes-discord.md)). A new profile has no allowed channels yet: set them after the threads exist.

Then give each profile its `SOUL.md` role text and run the crew rule installer (live script `install_crew_rules.py`). From its code, for each implementer profile it:

- inserts two rule blocks into `SOUL.md`, once and with a backup copy: the delivery rule ("every stop goes to the Orchestrator through `crew_send.py`") and an always-core rule that must hold after context compaction (no heredocs or inline interpreter code; reload the crew skill if it shows as pruned);
- copies `HOOK.yaml` and `handler.py` from `<HERMES_HOME>/crew/hook/` into that profile's `hooks/crew-turn-end/`.

The installer's profile list and the home path are literals in the script: to verify before reuse in another setup.

## One gateway, several profiles

`hermes cron status` on the live installation reports one gateway process serving all profiles ("the host gateway serving profiles ..."). That is the `gateway.multiplex_profiles` mode, and under it:

- Each profile uses its own bot token and its own `discord:` section; the adapter reads each profile's own environment first.
- Each profile has its own `hooks/` directory. The hook registry is chosen per profile when an event fires (`gateway/hooks.py`), so a hook installed in one profile does not run for another. The crew hook's code expects exactly that layout and finds its profile from its own install path (`<HERMES_HOME>/profiles/<PROFILE>/hooks/crew-turn-end/`, or `<HERMES_HOME>/hooks/crew-turn-end/` for the default profile; `handler.py` header).
- Hook discovery runs at startup. Discord live-gate keys can refresh without restart; connect-time changes differ. Check effective behavior ([startup](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_startup.py#L1180-L1195); [live gates](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter_live_gates.py#L1-L23)). Restarts interrupt turns.
- Crew scripts address a profile by name: `hermes -p <PROFILE> send ...` posts as that profile's bot (`crew_send.py`).

Profiles share the installed runtime and may share explicit links or external services. Cloned provider or tool credentials can use the same account quota; the effective credential pool and billing here were not established ([Profiles](https://hermesagent.com/docs/user-guide/profiles)).

## From profile to thread

```text
<PROFILE>  ->  its bot (own token, own .env)
           ->  <PROJECT>_THREAD_<ROLE>   (one thread per project, in <PROJECT>_CHANNEL)
           ->  address book entry: roles.<PROFILE>.bot, projects.<PROJECT>.threads.<PROFILE>
```

The project's working folder is not stored in the profile: it comes from the channel (the workspace's map file, read by `crew_status.py`). An agent therefore changes project by changing thread, not profile. See [crew_send and addresses](../30-crew-communication/20-crew-send-and-addresses.md) for the address book.

## Changes that need an owner

- Pasting or rotating a token, and editing `.env`.
- Gateway restart (interrupts running turns).
- Creating threads and bots in the Discord server.
