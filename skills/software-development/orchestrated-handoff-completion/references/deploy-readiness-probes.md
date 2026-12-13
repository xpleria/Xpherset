# Deploy-readiness probes and provisioning recipes

classification: [ATTN-PUBLIC]

Use the runtime’s approved invocation method; use a scratch script when inline execution is restricted. Print only shapes and statuses, never secret values.

## FTP login

- Use approved credential helpers to test FTPS and report sanitized status, never usernames or home paths.
- Report authentication failure without guessing usernames.

## cPanel UAPI

Use the configured API endpoint with an approved credential helper. Check the response status separately; do not print authorization headers.

- `Ftp/list_ftp`: the FTP accounts with their types and home directories. Shows whether a domain has its own FTP account.
- `DomainInfo/domains_data`: `main_domain`, `addon_domains` and `sub_domains`, with their document roots (the FTP remote path and deploy target).
- Inspect the configured DNS zone and authoritative nameservers before proposing a record, such as a CNAME under example.com.
- Creating an FTP account or editing DNS is a write: ask the owner first.

### Creating a per-site FTP account (after owner approval)

The orchestrator does this itself; subagents never see the password.

1. Generate the password in the script (`secrets.choice` over letters, digits and `-_.+`, about 30 chars).
2. Create the account using configured credentials, `<ftp-user>` and `<site-docroot>`; stop on failure.
3. Store credentials in the approved secret store before testing.
4. Follow the secret store’s backup and rotation policy.
5. Test FTPS login and verify the authorized target without exposing credentials.

## Git hosting reachable by the deployer

- An unauthenticated 404 is inconclusive; check repository existence and access through the authorized Git provider.
- Render deploys natively from GitHub, GitLab and Bitbucket. Moving hosts is not required: the owner links the provider once in the Render dashboard.
- **GitLab fine-grained tokens:** the 403 error body names the missing permission (`[Code: Download]`, `[Project: Read]`, `[User: Read]`), so quote it back to the owner. Pushing needs Code: Download + Code: Push on the project; API checks need Project: Read.
- Use the approved secret store and credential helper; never put tokens in chat, command URLs or persisted remotes.
- Verify pushed refs against local commits.
- Probe the configured repository using the credential helper; do not guess namespaces.
- Do not accept credentials in chat.

## GitLab CI on shared runners

- If a pipeline has no jobs, check project CI configuration, runner eligibility and provider notices before requesting any account action.
- Read failed jobs and traces using the documented project-scoped GitLab API endpoints; redact sensitive output.
- Change the deploy trigger only after the required checks pass. Inspect the entire provider plan and approve only if every change matches the authorized scope.

## Render (MCP)

- Render MCP is optional. Confirm the workspace explicitly and inspect services using the approved dashboard or API when MCP is unavailable.
- Prefer a committed `render.yaml` plus `create_blueprint` over `create_web_service`: the MCP has no tool to change a service's build/start commands later, while a Blueprint takes them from the repo.
- A Blueprint access error can have multiple causes. Verify the remote file and active auto-sync or auto-deploy settings; do not push test changes without separate authorization.
- If the error persists, list the repository, branch and Blueprint path explicitly and ask the project owner to verify integration access if those inputs are correct.
- Stop after repeated rejections; inspect the error and documented connector limits before retrying.
- A Blueprint that sets `NODE_ENV=production` in `envVars` makes `npm ci` skip devDependencies at build time (TypeScript, build tools); use `npm ci --include=dev` in `buildCommand`.
- A Blueprint plan creates no resources; approval does. Authorize the exact current plan before approving. The repository picker is only an access hint: verify access by planning the configured Blueprint. Check the Blueprint source branch and each service deploy branch independently; changing settings is a write.
- Poll for the provider’s live and domain-ready states, then verify TLS and the documented service health check. Test origin restrictions where relevant.

## Custom subdomain on Render

1. With approval, compare any existing record type and intended target before adding a CNAME. Treat mismatches as conflicts, and verify the approved record against a discovered authoritative nameserver.
2. Ask the owner to register the domain or use a previously authorized credential through the approved secret store.
3. Poll for domain readiness, then verify TLS and the documented health check; do not assume a fixed result or duration.

## Domain

- Check DNS separately, then use an error-reporting HTTPS request such as `curl --fail --show-error --head "https://example.com/"` and inspect the documented endpoint’s HTTP result.
