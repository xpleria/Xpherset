# Shared brief for every migration worker (Phase 3)

classification: [ATTN-PUBLIC]

<!-- Copy to the scratch dir, fill the <...> slots, and point every worker's context at it.
     Keep project rulings and the final tree current before dispatch. -->

Read this whole file first, then:

- the convention at the exact installed path supplied by the lead: `<convention-path>`, or the attached convention;
- the approved proposal supplied by the lead: `<approved-proposal-path>`;
- the generated path map supplied by the lead: `<path-map-path>`.

The inventories (`inv-*.json`, `inv-*.md`) here are LEADS, not facts. Re-verify everything.

## Repository and state

- Repo `<repo>`, branch `<migration-branch>`, cut from `<baseline-sha>`; no code changed since.
- Mechanical renames and decision splits may already have moved old sources. Use the recorded baseline and path map to read originals; treat remaining sources as read-only.
- **Read original source docs from the commit:** `git -C <repo> show <baseline-sha>:<old path>`.
  Read code/tests/tools from the working tree.

## Hard rules

1. Write only the paths your task assigns you. No code, tests, AGENTS.md/README/IDEA, or another
   worker's area.
2. No git write operations (add, mv, rm, commit, stash, checkout, restore). Read-only git is fine.
3. Do not run the engine or the test suite. Never read `.env` or secrets.
4. Verify every claim against current code/tests/git; label what you cannot verify
   `(unverified)` or leave it out. Never copy a status line or number without checking it.
5. Never infer a domain rule from code; the ground-truth doc is authoritative. Normative docs
   do not change meaning; your task lists the allowed edits.
6. Do not invent owner decisions. Anything needing the owner becomes an open question in the
   topic your task names.

## Naming and format

<summarise the convention: NN-topic-slug, slug names the topic, 00-<slug>-index.md per folder,
99 evidence, header block (Scope/Keywords/Status/Updated/Sources/Sign-off), split triggers,
no versions/dates in names, no runnable code, relative links, docs/ never links into
agent-docs/, lore woven not dumped>

- Exact `Status` literals: docs/ `current` (decision records add their own decision-status field);
  agent-docs `lore` | `forge: active` | `forge: paused` | `forge: blocked` | `horizon: deferred` | `horizon: idea`.
- Tier indexes omit Sign-off; omit Status where no lifecycle state applies. Consult the bundled convention for details.
- Names minus their number are unique across BOTH trees; a lore file must not reuse a docs name.
- If you split a file whose `§N` sections are cited elsewhere, report the `§N → new file#anchor` map.
- Borderline item between your area and another worker's: write it in YOUR area and mark its
  origin, rather than reporting "handed to X" — two workers each deferring to the other loses it.
- Run the lead-supplied checker using its supplied path and invocation early and after the last edit; separately verify links outside its documented coverage.

## Owner rulings that apply to this migration

<each ruling in substance: approved decisions, sign-off transitions, which workstreams are
active/paused (with commencement date and pause condition), deferred areas and the stated
priority, accepted ADRs and any new work they commissioned>

## Final target tree (topic level)

<exact numbers and slugs for every stage/tier topic, so cross-worker links agree; state who
writes the stage indexes and READMEs (the lead)>

## Your final answer

Report, in at most 60 lines, and also write it to `<scratch>/report-<task-slug>.md`:

- every file written, with its line count;
- every claim you could not verify;
- every passage removed from a `docs/` file, with its new home (or "shed: <why>");
- every owner question you recorded.
