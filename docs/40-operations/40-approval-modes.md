# Approval modes

classification: [ATTN-PUBLIC]

- **Scope:** How do Hermes approval modes differ?
- **Keywords:** approvals, security, smart, manual, off
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes security](https://hermesagent.com/docs/user-guide/security#approval-modes), read 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

`approvals.mode` supports `smart` (default risk assessment), `manual` (prompt for flagged commands), and `off` (skips the approval layer, not hard safety rules). See [upstream](https://hermesagent.com/docs/user-guide/security#approval-modes) for details. Live config values, collected 2026-12-13 (I2), show the key unset in all seven profiles, so the documented `smart` default applies absent another override. This does not establish every invocation's effective mode. A refusal or timed-out approval is not permission to achieve the same action by another route.
