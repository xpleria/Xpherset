---
classification: [ATTN-PUBLIC]
name: docs-new-project-bootstrap
description: "Use when initializing docs for a brand-new project."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, bootstrap, agent-docs, hub, new-project]
    related_skills: [docs-hub-alignment-migration, agent-docs-layout-convention]
---

# Docs bootstrap for a brand-new project

Initializing a project's documentation from the hub's templates when nothing exists to migrate.

## When to Use

- "Initialize the documentation as per the hub" for a project with no existing docs.
- A new repo needs `docs/`, `agent-docs/` and the root agent file set up from the hub's bootstrap checklist.
- A new office, records or information-store folder (non-software) needs its docs set up.
- A new repo that will go public needs its first-commit docs set up.

## Core procedure

Read `references/new-project-bootstrap.md` before the first write.

### Bootstrapping a brand-new project ("initialize the documentation as per the hub")

No migration gate: there is nothing to inventory. Follow the hub's `project-setup/40-bootstrap-checklist.md`
and copy from `templates/`; an existing hub-aligned repo's `docs/README.md` is a good
model for the conventions section. Recipe, page set and checker: `references/new-project-bootstrap.md`.

- Write only verified facts into `docs/`: usually just a development tier (engine/toolchain, build command
  you actually ran, repository layout). List the other tiers as "planned" in `docs/README.md`; never create
  empty tier folders or table rows saying "once created" (that is a not-yet-built note).
- `agent-docs/` starts with the README plus four empty stage indexes. Add no forge or horizon item the owner
  did not commit to, even if you suggested next steps in chat.
- Write each file with its own `write_file` call, `AGENTS.md` alone. One script writing `AGENTS.md` together
  with the other files is gated as a whole; on timeout none of it lands and nothing may be retried until the
  owner says so.
- Leave the root `README.md` alone unless asked; `write_file` refuses it without a full read anyway.
- Untracked folders that appear mid-session (`.ref/` with the owner's notes) are the owner's input: do not
  commit them; propose the `.ref/` ignore rule (hub shared-ref-area practice) and offer to read them.
- Commit in two groups when unrelated config changed too (e.g. `.gitattributes` first, then `docs:`).
- A repo that will go public needs a sanitiser, a gate and placeholder rules in the first commit; recipe
  and the audit probe are in `references/new-project-bootstrap.md` ("Repositories that will be public").
- Long writer briefs go in a scratch file: write it, confirm the write, and only then dispatch a run whose
  context says "read <file> first". Dispatching before the write wastes a whole run on a missing file.

## Hard rules

- Write only verified facts into `docs/`: a not-yet-built note is not documentation.
- Add no forge or horizon item the owner did not commit to, even if you suggested next steps in chat.
- Write `AGENTS.md` with its own `write_file` call, alone: a script that writes it with other files is gated as a whole and none of it lands on timeout.
- Do not commit untracked folders that appear mid-session (`.ref/`): they are the owner's input.

## Pitfalls index

- The bullets of the Core procedure above are this skill's pitfalls (verified facts only, no empty tier folders, one `write_file` per file, root `README.md`, untracked `.ref/`, commit grouping, long writer briefs).
- A repo that will go public needs a sanitiser, a gate and placeholder rules in the first commit: see references/new-project-bootstrap.md
- Non-software folders (an office, a records or information store): see references/new-project-bootstrap.md

## References

- `references/new-project-bootstrap.md` — recipe, page set and checker for a new project: read-first pages, the page set, non-software folders, repositories that will be public, and the scratch checker. Read before writing the first file of a new project's docs.

## Related skills

- For migrating or re-aligning an existing project's docs to the hub, load skill `docs-hub-alignment-migration`.
- For the lifecycle layout and naming of the tiers you are creating, load skill `agent-docs-layout-convention`.
