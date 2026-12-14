# Web search, MCP and browser vault

classification: [ATTN-PUBLIC]

- **Scope:** How are search, MCP and browser credentials connected?
- **Keywords:** Exa, MCP, browser, vault
- **Status:** current
- **Updated:** 2026-12-14
- **Sources:** `tools/mcp/transport.py`, `hermes_cli/mcp_config.py`; [web search](https://hermesagent.com/docs/user-guide/features/web-search), [MCP](https://hermesagent.com/docs/user-guide/features/mcp), [vault](https://hermesagent.com/docs/user-guide/features/credential-vault); inventory I1, section 4.

Last verified: Hermes v1.0.2 source, 2026-12-14.

Exa supports search and extraction, with keyed and keyless options. For the inventoried MCP additions and their setup references, see [additions to the default install](70-additions-to-default-install.md). Keep keys in `.env` or headers via `${VAR}`, not in committed URLs. The browser vault fills saved logins without exposing passwords to the agent and binds them to the site origin. Use the linked upstream guides for setup.

## Keeping MCP secrets out of the configuration

Put a header, URL or argument that carries a secret in `mcp_servers.<name>` as a `${VAR}` reference, and keep the value in the profile's `.env`:

```yaml
mcp_servers:
  <SERVER>:
    url: https://<HOST>/mcp
    headers:
      Authorization: "Bearer ${<SERVER>_API_KEY}"
```

```text
<SERVER>_API_KEY=<value, only in the profile .env>
```

How Hermes resolves it (v1.0.2):

- `${VAR}` placeholders in a server's `command`, `args`, `url` and `headers` are replaced when the server connects, from environment variables, which include the contents of the profile's `.env` ([MCP guide](https://hermesagent.com/docs/user-guide/features/mcp), section "Runtime `${ENV_VAR}` substitution"; `tools/mcp/transport.py` `_interpolate_env_vars`).
- The lookup uses the active profile's secret scope, so a routed profile gets its own value rather than another profile's (`_interpolate_env_vars`, `agent/secret_scope.py` `get_secret`).
- An unset or empty variable keeps the literal `${VAR}` text, so a missing value shows up as a failed connection (typically a 401), not as an empty header (`_interpolate_env_vars`).
- The `hermes mcp` commands write header templates as `Authorization: Bearer ${MCP_<NAME>_API_KEY}` and resolve them before a discovery probe (`hermes_cli/mcp_config.py`, `_resolve_mcp_server_config`). A token pasted into a header is the case to avoid.

Last verified: Hermes v1.0.2 source, 2026-12-14.
