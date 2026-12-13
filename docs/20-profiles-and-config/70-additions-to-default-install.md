# Additions to the default install

classification: [ATTN-PUBLIC]

- **Scope:** Which integrations and automation were added beyond a default Hermes install?
- **Keywords:** MCP, plugins, hook, scripts, cron
- **Status:** current; gaps marked to verify
- **Updated:** 2026-12-13
- **Sources:** live setup inventory I1, sections 3–4; Hermes facts R1; live config values I2; linked guides and plugin manifests.

Last verified on Hermes v1.0.2 (2026-12-13).

For built-in tools, see the [Hermes documentation](https://hermesagent.com/docs/). The inventory records server names, not their enabled state, transport or actual use by individual roles. Keep keys in the profile `.env` or reference them as `${VAR}`; never put key or token values in URLs. Sources: I1 sections 3–4; [secrets and environment](50-secrets-and-env.md); [Hermes MCP](https://hermesagent.com/docs/user-guide/features/mcp).

## MCP servers

Add entries under `mcp_servers.<name>` in the profile configuration. Hermes supports local stdio and remote HTTP. The transport and auth kind below come from the live configuration (key kinds only, read 2026-12-13; see evidence I2). Role-specific usage is not recorded. The purposes describe capabilities, not verified crew usage. Sources: I1 section 4; I2; R1 MCP; linked vendor guides.

| Config section | Purpose | Transport and auth (live) | Public setup reference |
| --- | --- | --- | --- |
| `mcp_servers.render` | Manage hosting resources, deployments and diagnostics. | Remote HTTP, vendor-hosted; API key in an `Authorization` header, which should reference `${VAR}` from `.env`; enabled. | [Render MCP](https://render.com/docs/mcp-server) |
| `mcp_servers.higgsfield` | Generate and manage creative media. | Remote HTTP, vendor-hosted; `auth: oauth`. | [Higgsfield integration](https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent) |
| `mcp_servers.blender` | Work with Blender scenes and assets. | Local stdio, launched with `uvx mcp-for-blender`; enabled. | [MCP for Blender](https://github.com/ahujasid/mcp-for-blender/) |
| `mcp_servers.tripo` | Generate, texture and rig 3D assets. | Remote HTTP, vendor-hosted; `auth: oauth`. | [Tripo Studio MCP](https://www.tripo3d.ai/help/mcp/getting-started-with-tripo-studio-mcp) |
| `mcp_servers.unreal-engine` | Work with Unreal Editor content. | HTTP to the editor on `127.0.0.1`; `enabled: false` in the live configuration. | [Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?lang=en-US) |

## Additional plugins

I1 section 3 records the following as enabled in at least one profile; installation and enablement are profile-specific. Configure plugins in the intended profile and follow the [Hermes plugin guide](https://hermesagent.com/docs/user-guide/features/plugins). The descriptions are from the respective plugin manifests or README, not a claim that every role uses every feature.

- **advanced-delegation:** named subagent model routes and profile routes; includes the `model-routing` skill. See [subagent routes](30-subagent-routes.md) and the [plugin](https://github.com/NousResearch/hermes-official-plugins/tree/main/advanced-delegation).
- **google:** Gemini model provider for Google AI Ultra and Gemini API access. Source: installed `google` plugin manifest; public setup page **to verify**.
- **hermes-mobile-app-connector:** mobile notifications and paired-device capabilities. Source: installed plugin manifest; public setup page **to verify**.
- **tavily-plugin:** web search, extraction, URL discovery, crawling and research through Tavily MCP. [Tavily MCP setup](https://docs.tavily.com/documentation/mcp); the installed plugin README describes profile-specific OAuth or API-key setup.

`homeassistant` is bundled, rather than one of these additions; I1 section 3 records it installed but not enabled. Bundled status: **to verify** against the distribution manifest.

## Hook and crew scripts

- **crew-turn-end:** see the [turn-end hook](../30-crew-communication/30-turn-end-hook.md) for purpose and wiring (I1 section 3).
- **Crew scripts:** see the [scripts index](../70-scripts/00-scripts-index.md) (I1 section 6).

## Scheduled script examples

- **Daily free-model watch:** a recurring daily, script-only `no_agent` job checks free-model availability. Its described report compares additions and removals and alerts if the current free route ceases to be free; it can be silent on no change. See [free-model lifecycle and daily watch](../50-cost-and-quota/50-free-model-lifecycle-and-daily-watch.md). I1 records the schedule and job type; the linked page distinguishes the described script from verified execution.
- **One-shot night job pattern:** schedule a `no_agent` script for a long local run during a night shift, detach it, then unload models afterwards. I1 section 3 records a one-shot night run and a separate report job; the detach and unload steps are a suggested pattern, **to verify** for the chosen runner. See [Hermes scheduled tasks](https://hermesagent.com/docs/user-guide/features/cron).
