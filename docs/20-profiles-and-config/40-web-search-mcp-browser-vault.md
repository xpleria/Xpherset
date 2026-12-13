# Web search, MCP and browser vault

classification: [ATTN-PUBLIC]

- **Scope:** How are search, MCP and browser credentials connected?
- **Keywords:** Exa, MCP, browser, vault
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [web search](https://hermesagent.com/docs/user-guide/features/web-search), [MCP](https://hermesagent.com/docs/user-guide/features/mcp), [vault](https://hermesagent.com/docs/user-guide/features/credential-vault); inventory I1, section 4.

Last verified on Hermes v1.0.2 (2026-12-13).

Exa supports search and extraction, with keyed and keyless options. For the inventoried MCP additions and their setup references, see [additions to the default install](70-additions-to-default-install.md). Keep keys in `.env` or headers via `${VAR}`, not in committed URLs. The browser vault fills saved logins without exposing passwords to the agent and binds them to the site origin. Use the linked upstream guides for setup.
