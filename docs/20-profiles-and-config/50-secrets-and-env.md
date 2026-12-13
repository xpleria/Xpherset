# Secrets and environment

classification: [ATTN-PUBLIC]

- **Scope:** How are credentials kept out of this public repository?
- **Keywords:** secrets, environment, credentials, public
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [repository public rules](../../AGENTS.md); [Hermes MCP](https://hermesagent.com/docs/user-guide/features/mcp); [credential vault](https://hermesagent.com/docs/user-guide/features/credential-vault).

Last verified on Hermes v1.0.2 (2026-12-13).

Never commit `.env`, authentication files, tokens, keys or keyed MCP URLs. Use environment-variable references such as `${VAR}` and the browser vault where applicable; see [MCP](https://hermesagent.com/docs/user-guide/features/mcp) and [vault](https://hermesagent.com/docs/user-guide/features/credential-vault). Sanitise examples and run the [public gate](../90-development/20-sanitise-and-gate.md).
