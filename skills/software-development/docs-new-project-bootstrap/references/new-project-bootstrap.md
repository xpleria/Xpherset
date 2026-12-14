# Bootstrapping docs for a new project

classification: [ATTN-PUBLIC]

Read the public hub's `project-setup/40-bootstrap-checklist.md`, related setup pages,
`project-setup/templates/` and applicable `practices/`. Adapt the templates to the actual project;
an existing hub-aligned repo can illustrate conventions but is not authority.

- Write only verified facts; mark unbuilt tiers as planned instead of creating empty
  folders or presenting plans as facts. State the actual verification performed.
- Initialize the lifecycle tree and indexes from the hub templates. Do not invent
  owner decisions, sign-offs or work items. Preserve source attribution and quotations.
- The orchestrator handles protected instruction files with the required approval.
  Leave unrelated owner files and untracked input untouched; ask before changing them.
- For a public repository, establish a sanitiser, public-content gate, placeholder
  rules and history review before publication. Keep private maps and secrets local;
  verify gates with safe test fixtures, and do not bypass failures.
- Verify links, indexes, headers, one-way link rules and the relevant project tests.
  Commit and publish only when authorized.
