---
classification: [ATTN-PUBLIC]
name: git-push-rejected-auth
description: "Use when a git push is rejected or auth/identity fails."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [git, push, authentication, credentials, identity]
---

# Git push rejected: auth and identity

## When to use

- A push was rejected: `Authentication failed`, `403`, `remote: … you may not have access`
- A host refuses a push for the author's private email.

## Hard rules

- Diagnose the credential store before asking for a secret; never print a token.

## Pitfalls index

- A rejected push: diagnose the credential store before asking for a secret: read `references/host-auth-error-strings.md` as soon as a push or API call is refused.
- Which helper actually answered: read `references/host-auth-error-strings.md` when the wrong account may have been used.
- Validating a token the user supplies: read `references/host-auth-error-strings.md` before using a token the user hands you.
- Host refusal strings and reading a token safely: read `references/host-auth-error-strings.md` when you need to read a token out of an env file or decode a Bitbucket error.
- Author identity is checked on push, not just credentials: read `references/author-identity-rewrite.md` when the host rejects commits for a private email.
- Rewrite unpublished commit authors: read `references/author-identity-rewrite.md` before rewriting authorship on unpublished commits.

## References

- `references/author-identity-rewrite.md` — rewrite unpublished commit authors after a host rejects a push
  for a private email (fast-export/sed/fast-import recipe that keeps merges and dates, rebase fallback,
  verification, Windows filter-branch failure). Read before rewriting authors.
- `references/host-auth-error-strings.md` — the exact refusal strings for Bitbucket HTTPS/API auth,
  what each one means, and the safe way to read a token out of an env file. Read when a push or API
  call is refused.

For committing, staging and read-back, load skill `git-push-and-verify`.
