# Documenting a legacy → new data mapping

classification: [ATTN-PUBLIC]

Use when a live legacy app is being replaced and the replacement's model already exists (or is being
designed): the deliverable is a doc set that says, per legacy table, what it becomes.

## Where it lives

The mapping belongs in the **new** repository's `docs/`, not the legacy one's. The legacy repo
documents legacy facts (schema, row counts, reference ids, content inventory); the new repo
documents the mapping and the target structure. Each links to the other; neither copies the other's
facts. A mapping page that restates the legacy schema drifts within a week.

Folder shape inside the new repo (numbers are reading order):

```
docs/README.md                                   index, conventions, boundary vs process docs
01-mapping-legacy-to-new/                        this folder: one page per legacy surface
02-target-data-structure/                        what the mapping maps onto
03-legacy-sources/                               how the new app reads the legacy system
04-repository-coverage/                          which surface has a repository, and the gaps
```

Page numbering: `0001-<method and vocabulary>` first, then one page per legacy surface, then
`00NN-open-decisions.md` last. Process docs (phase plans, progress logs) stay in their own tree — a
progress entry is history, a mapping page is current.

## The fixed page shape

Every mapping page answers the same questions in the same order, so pages can be compared line by
line and a reader can find the gap:

> legacy table(s) + row count → target entity → cardinality → id strategy → carried fields →
> dropped/derived fields → open questions → evidence

Evidence means a command's real output, the legacy reference pages, or the defining source (a
migration for a column, a transformer for a field) — never this doc's own summary of another page.

### Before writing a field as "dropped" or "derivable", check every row

A field dropped as redundant is dropped on the strength of that claim, so a wrong one loses data
silently — and it is exactly the claim a page asserts from a sample, or from what the code looks like
it intends. Pull the whole family (a small reference table comes back in one request — `?limit=<count>`
or the snapshot) and count the disagreeing rows before writing it. Fields presumed duplicate may disagree; report the number of disagreeing rows out of the total as evidence.
Print the count of distinct combinations rather than eyeballing rows.

## Classification rule

Decide per legacy *thing*, not per table:

For example, in a fictional inventory migration, classify source items, categories and attachments against the approved target model. A source table may represent several concepts; document cardinality and the actual target choice.

## The check that caps the whole exercise: the id bridge

Before writing pages, ask **can a legacy id be resolved to a new id from stored data?**

- If the new tables have no `legacy_id` column and the mapping exists only as literal arrays in code,
  that is the finding: count the values the arrays hold against the values in the data, name the
  missing ones, and say what content they strand. A mapping that covers N of M values is a coverage
  cliff, not a detail — the uncovered rows lose their grouping silently.
- It also caps any write path back to the legacy system (dual-write, sync, re-run of a migration),
  because the reverse lookup has the same hole. Raise the storage decision explicitly; do not propose
  a naming convention instead of a column.
- Record which legacy ids are a *different* id space from the content row's own id (they are usually
  joined only by a slug and nothing enforces the pair), and flag 1:1 side tables that are an attribute
  of the parent rather than a child collection — they need a column or a decision, not a new table by
  default.

## Vocabulary rules

When the new model has a discriminator field (entry/target "type"), document it as a contract:

- Record the discriminator values actually used, where they arise, and the project’s approved extension policy; do not prescribe a default design.
- If the enum is not implemented (free `VARCHAR`, no default, plain `string` in the entity, published
  in a public API response), the doc set is the registry of valid values until it is — and it is an
  open decision, numbered, with "pending implementation".
- Watch for renames that left two names for one thing (a class and a table on the old name, the type
  on the new one): say which is the model's word and which is legacy vocabulary.
- Check proposed names against existing target vocabulary. For example, an inventory `status` may collide with account status. Document the target’s actual field-key and retirement rules, and preserve traceability to the source name.

## What to include that is easy to forget

- **Content that has no table.** Prose hardcoded in a view, a navigation built from literals: a
  migration item with no source data, and a row in the coverage ledger. Omitting it silently is how
  a migration ships with a hardcoded page still in it.
- **A coverage ledger** — everything absent from the per-surface pages, with the reason each is
  absent (dead table, no endpoint, reference data, target exists but nothing writes it).
- **New tables nothing maps into.** An unused scheduling/revision/metadata table is a finding about
  what the new model assumes versus what the legacy system actually provides.
- **Files that exist only on the server** (media pointed at by relative paths, generated
  derivatives): the model will reference them and the migration plan has to own them.

## Closing the set: decisions and proposals are two files

Finish with a **numbered decision register that is the authority for accepted decisions**, and keep proposals out of it.

**The authority file** carries two tables: *Settled* (number, question, outcome, date) and *Open*
(number, question, state, what it blocks). Rules that make it usable:

- Numbers are permanent. A settled item keeps its row and its number — never renumber, never reuse a
  number for a new question, and never delete the row, because other pages cite the number.
- State each settled outcome as a decision, not a history of preferences.
- **Split a decision that is only half decided, and say which half is missing.** An enum whose
  *mechanism* is settled but whose *value list* is not stays in the authority file as a settled row
  plus an explicit "still open under this" subsection listing the known, implied and undecided values
  — otherwise the next reader implements a vocabulary nobody agreed to, and the ids that depend on it
  (type values, taxonomy names) get invented page by page.
- Open items nobody has spoken to yet still get numbers, including non-design ones (an unauthenticated
  destructive route, a write path that cannot be built two ways at once), each with the fact that must
  be established first and what it blocks.
- Record deferred decisions with their trigger so they are not repeatedly rediscovered.

**The recommendation file** (`00NN-recommendations.md`) holds every proposal, and its shape is what
makes a proposal reviewable rather than a preference:

1. State the concrete recommendation.
2. Explain its mechanism and alternatives.
3. Record costs, constraints, and a condition that would reverse the recommendation.

A proposal **never** moves into the authority file by itself: the owner accepts it, and only then does
it become a settled row with a date. Mark the proposal file's header as not-authoritative so a
retriever cannot cite it as a decision.

**When a decision lands, propagate it in the same pass.** Grep both repositories for the decision id
(`D-0NN`) and rewrite every occurrence: the page that raised it, any page that still complains about
the gap, the folder README status line, the target-structure page that repeats the old state, and the
sibling repository's page if it documented the behaviour being replaced. A decision recorded in one
file and contradicted in four others is worse than no decision page. Two or three edits to the same
file in one pass are the normal case, not a sign you are over-editing.

Put structural decisions first (the type vocabulary, the id bridge, the missing target tables)
because the rest wait on them.

**Draft decision wording for approval.** Record the concrete mechanism and distinguish settled constraints from shorthand or assumptions.

## Deciding where generic data goes: a bag or a table

Compare generic data storage options using these tests and record reversal conditions:

1. **Is the value ever read alone, or always with its parent?** Read with the parent favours a bag
   (one column on the row already being loaded); queried, filtered or sorted alone favours columns.
2. **How heterogeneous are the values?** Dates, strings, HTML, ints and media references in one set
   make a typed table need a type column plus one nullable column per type, and an untyped table
   stringify everything — which is the exact trap being escaped (dates stored as untyped strings). A bag carries all of them without a schema decision per type.
3. **What is the scale, honestly?** Tens or hundreds of rows with an ordering need that the language's
   own sort handles is not a database-index problem. State the row count you checked.
4. **Distinguish current fields from configurable attributes.** If the latter are needed, document the migration and verify preservation of existing values and types.

Name the two flip conditions instead of defending the choice: a key that must be an SQL sort or filter
key at a scale the language cannot absorb (promote that one key), and the day a field must be
constrained by the database rather than by code.

Document where values live and how the choice affects existing content.

## When the bag grows a schema: the definitions layer

A definitions layer can describe allowed attribute keys and types when requirements justify it. Define key identity, validation, lifecycle, migration, and whether editing is needed. Keep retired values readable, and derive documentation from the authoritative definitions.

## The third home: the pending ledger

Two files hold what is decided and what is proposed; a third holds **what is decided and not yet
built**. Keep it separate from both: the authority file's status column describes questions, not
progress, and a question that is answered stays answered while the code is still missing.

```
0N-pending/README.md                            the ledger's own rule, stated first
  0001-pending-code-implementation.md           schema + code work, in dependency order
  0002-pending-data-and-content-migration.md    the content move, documented only
  0003-pending-documentation-chores.md          docs to regenerate, fold in or delete
```

### Implementation workflow for pending items

When implementation is authorized, plan dependency-ordered stages on a dedicated branch. Follow project-approved review, phase and deployment gates; run documented project schema checks if available, otherwise appropriate standard database migration tests, before committing. Remove completed ledger entries when work lands.

- **It is the only place in the tree allowed to say "not yet done".** Everywhere else must read as
  current state. The exception is a *schema delta* block on the target-structure page ("decided
  additions, not yet migrated") — a delta against the migrations rather than a task — and a doc-chore
  entry records that it folds into the schema description once the migrations run.
- **Delete an entry the moment its work lands, and delete the folder when it is empty.** The decisions
  and their reasoning stay behind in the authority and recommendation files; the ledger keeps no
  history, and that is what distinguishes it from the progress log, which keeps nothing else.
- **A pending entry is never an open decision.** Do not reopen a settled decision to track a TODO, and
  do not leave a pending item sitting in the open table "until it is done" — that re-argues a closed
  question and makes the open set useless for prioritisation.
- **Each entry names its reason and its current state:** a checkbox, the decision number that requires
  it, the `file:line` where today's behaviour is, and the concrete artefact (migration, interface,
  column) so the item is actionable without re-deriving it.
- **Split "required by a decision" from "observed defect nobody chose"** into separate sections. The
  first is committed work awaiting implementation; the second needs a decision before it is work, and
  merging them makes a deliberate deferral look like neglect.
- **Mark work that is not authorized to start.** Record the measured source rows and applicable approval gates.
- **Name the ledger in the tree's root README and in `AGENTS.md`**, with the removal rule. A ledger
  nobody is told about becomes a second, silently stale backlog.
