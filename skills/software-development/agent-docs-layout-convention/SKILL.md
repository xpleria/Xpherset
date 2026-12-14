---
classification: [ATTN-PUBLIC]
name: agent-docs-layout-convention
description: "Use when laying out or tidying agent-docs and docs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, layout, lifecycle, convention, agent-docs]
    related_skills: [agent-docs-progress-notes, docs-hub-alignment-migration, docs-new-project-bootstrap]
---

# Agent-docs layout convention

How `agent-docs/` and `docs/` are laid out and kept tidy: the lore / forge / horizon lifecycle convention, the structure of reference docs, and consolidating stray root markdown.

## When to Use

- Laying out a new document or folder in `agent-docs/` or `docs/`, or deciding where something goes.
- Matching an existing project's numbering and naming convention.
- Splitting documents by audience, or filing permanent reference docs and owner-supplied specs.
- Sweeping loose root-level `.md` planning docs into `agent-docs/`, or organising a private collaboration drop zone.

## Core procedure

1. Read `references/docs-lifecycle-convention.md` before creating, renaming or promoting any file.
2. Read `references/reference-docs-structure.md` before writing a permanent reference doc or design set.
3. Read `references/root-doc-consolidation.md` before moving stray root markdown.

## Hard rules

- Match the existing convention exactly: a second convention in one tree is a defect.
- Every doc file needs its own topic slug, because the folder name is not enough.
- An analysis folder is a record of what was true: never rewrite it to claim your work.
- A stub must never imply coverage in permanent reference docs.

## Pitfalls index

- Boundary: see references/docs-lifecycle-convention.md
- Naming and numbering (both trees): see references/docs-lifecycle-convention.md
- Header on every file (except root entry files): see references/docs-lifecycle-convention.md
- Split / promote / merge triggers (defaults): see references/docs-lifecycle-convention.md
- agent-docs stages: see references/docs-lifecycle-convention.md
- Case A: bootstrap the required empty lifecycle tiers: see references/docs-lifecycle-convention.md
- Transitions follow the owner's sign-off on the WORK, not on the docs: see references/docs-lifecycle-convention.md
- Evidence and helpers: see references/docs-lifecycle-convention.md
- Root agent file section: see references/docs-lifecycle-convention.md
- Running a migration: see references/docs-lifecycle-convention.md
- Match the existing convention exactly: see references/docs-lifecycle-convention.md
- The pending ledger: entries go as their work lands, the folder only when it is empty: see references/docs-lifecycle-convention.md
- An analysis folder is a record of what was true; never rewrite it to claim your work: see references/docs-lifecycle-convention.md
- Split the documents by audience question: see references/reference-docs-structure.md
- Permanent reference docs: split by topic, mark the gaps, and never let a stub imply coverage: see references/reference-docs-structure.md
- A design set is not a progress note: see references/reference-docs-structure.md
- An owner-supplied spec is filed verbatim, not edited: see references/reference-docs-structure.md
- Three-document separation: Model / Pipeline / Architecture: see references/reference-docs-structure.md
- 1. Scope the candidate set before touching anything: see references/root-doc-consolidation.md
- 2. Classify each candidate by grepping the CURRENT source, not by trusting the doc: see references/root-doc-consolidation.md
- 3. Move with `git mv`; archive verbatim only outside the lifecycle convention: see references/root-doc-consolidation.md
- 4. Write the folder's own README and the root agent-file section: see references/root-doc-consolidation.md
- 5. Check the sibling project before inventing a layout: see references/root-doc-consolidation.md
- 6. Every doc file needs its own topic slug — the folder name is not enough: see references/root-doc-consolidation.md
- 7. A docs-only branch based on an unmerged feature branch is not PR-ready by itself: see references/root-doc-consolidation.md
- Consolidating stray root-level markdown files into agent-docs: see references/root-doc-consolidation.md
- Organising a private collaboration drop zone: see references/root-doc-consolidation.md

## References

- `references/docs-lifecycle-convention.md` — matching the existing convention; the pending ledger; analysis folders as records. Read before creating, renaming, promoting or migrating docs.
- `references/reference-docs-structure.md` — splitting documents by audience; permanent reference docs; design sets; owner-supplied specs; Model/Pipeline/Architecture. Read before writing permanent reference docs.
- `references/root-doc-consolidation.md` — consolidating stray root markdown into agent-docs; private collaboration drop zones. Read before sweeping root-level markdown files.

## Related skills and cross-references

- `references/reference-docs-structure.md` ends a section with "Procedure and structure: `references/design-set-review-cycles.md`": that file lives in skill `agent-docs-review-rounds`; load it for design-set review cycles.
- For aligning a whole project to the hub, load skill `docs-hub-alignment-migration`; for a brand-new project, load skill `docs-new-project-bootstrap`.
- For the active-lore rule, commits and tracking, load skill `agent-docs-progress-notes`.
