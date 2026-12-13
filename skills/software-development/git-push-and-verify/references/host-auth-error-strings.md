# Host auth error strings — what each one actually means

classification: [ATTN-PUBLIC]

Distilled so a future session reads the refusal instead of guessing. Add a row only for a string you
have actually seen returned.

## Bitbucket (HTTPS, Atlassian API token `ATAT…`)

| Response body | Meaning | Fix |
|---|---|---|
| `API token must be used with an atlassian registered email` | Username form wrong — a username or `x-token-auth` was sent instead of the Atlassian account email | Use the account's **email** as username, the token as password |
| `API Token provided has no Bitbucket scopes` | Token authenticates but holds no Bitbucket permissions | Edit the token at id.atlassian.com and add repository read (plus write, to push) scopes |
| `You may not have access to this repository or it no longer exists in this workspace` | Ambiguous repository, authentication or permission failure | Check repository identity, authentication and permissions separately |

REST and Git HTTPS authentication may differ. Test the interface relevant to the task using the documented token type and scopes.

## Reading a token safely

Retrieve credentials from an approved store without printing them. Supply them through a protected temporary curl config, remove it on exit, and report only the HTTP status and a redacted diagnostic. Do not put credentials in argv.

## Preferred paths, in order

1. A credential the OS already stores for the right helper — no secret handled at all.
2. A scoped token supplied to git through an env var or a credential helper, never inline in the URL
   (that puts it in argv and in process listings).
3. Asking the user.
