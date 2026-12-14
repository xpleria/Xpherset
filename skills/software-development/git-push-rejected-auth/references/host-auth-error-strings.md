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

## A rejected push: diagnose the credential store before asking for a secret

`fatal: Authentication failed` usually means the helper in play cannot see the token that already
exists, not that no credential exists. Work through it:

1. `which -a git` — a toolchain-managed or bundled git can shadow the system one, and each carries
   its own credential configuration.
2. `git config --list --show-origin | grep -i credential` — which helper each git uses. `wincred`
   reads only plain username/password entries; Git Credential Manager keeps its own OAuth
   `refresh_token` entries and reads them only for itself.
3. List what the OS store actually holds (`cmdkey /list` on Windows). Entries for that host mean a
   usable credential may already exist — under a *different* helper than the one that just failed.
4. **Try another discovered Git executable** with prompts disabled; a different helper may work without exposing a secret.
5. If authentication remains unavailable, ask the user to authenticate or provision a scoped credential through the approved store; never request a secret in chat.

**Fail fast, never hang:** Git Credential Manager falls back to an interactive (GUI) login, so a
plain `git push` with no usable credential blocks until the tool timeout. Always push with
`GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never timeout 60 git push …`.

**Check approved credential stores without printing values.** Configure an available credential helper for the host; if authentication remains unavailable, report the branch as committed but unpushed, with its hash.

## Which helper actually answered

Git uses the **first helper that returns a password** and then stops — a helper that returns a
password but no username still ends the chain. On Windows `wincred` matches stored targets by
prefix, so an entry for `git:https://host/<path>` or `git:https://host/refresh_token` can answer a
request for plain `git:https://host` and hand back junk. The consequence: **a push that fails — or
succeeds — may not have used the credential you configured.** Never treat a successful push as
proof that your own helper ran; isolate the helper before drawing conclusions.

Inspect only necessary, redacted helper metadata. If a credential lookup is authorized, verify its host and repository context, disable prompts, capture stdout without logging it, and report only a match or mismatch. Never print credential output.

## Validating a token the user supplies

Consult the host documentation for the exact token type, endpoint, username form and required scopes. Test the relevant Git or REST interface with credentials supplied by an approved store, using a protected temporary curl configuration rather than command arguments. Remove it on exit. Report only status and redacted diagnostics; a 401 alone does not distinguish invalid credentials from other authentication or permission issues.
