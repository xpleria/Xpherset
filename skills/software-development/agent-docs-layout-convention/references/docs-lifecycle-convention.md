# The docs / agent-docs lifecycle convention (lore / forge / horizon)

classification: [ATTN-PUBLIC]

This file describes a self-contained documentation lifecycle for projects that adopt it.

## Boundary

| Tree | Holds | Never holds |
| --- | --- | --- |
| `docs/` | Settled facts: **normative** (rules, requirements, accepted decisions, settled even if unbuilt) and **descriptive** (what code/tests/tooling do now) | status, progress, plans, proposals, open questions, deploy records |
| `agent-docs/` | The work lifecycle | the only copy of a current fact |

- Implementation status of a requirement lives in agent-docs; the requirement stays in docs.
- A **Proposed** decision (incl. an ADR with status Proposed) lives in agent-docs until
  accepted, then takes the next free permanent ID in docs.
- A claim enters `docs/` only after verification against current code/tests/owner ruling.

## Naming and numbering (both trees)

- Lowercase-hyphen `NN-topic-slug.md` / `NN-topic-slug/`. Two digits, **local to the
  directory** (never `XXYY` parent-encoded — it caps depth and cascades renames), one
  sequence shared by files and folders, **numbers = suggested reading order** (dependency,
  then importance; never chronology). Allocate with gaps (10, 20, …).
- `00-<folder-slug>-index.md` in every subfolder; tree roots keep `README.md`; `AGENTS.md`,
  `CLAUDE.md`, root `README.md` keep conventional names. `99-<slug>-evidence/` is the appendix.
- The slug names the topic, never only the role (fictional example: `20-dependency-cleanup-plan.md`, not `20-plan.md`).
  Name minus number is unique within its tree.
- **No version/status/date suffixes** (`-v2`, `-r3`, `-superseded`, dates) — the lifecycle
  stage is the folder, and git history holds old versions.
- A file promoted to a folder **keeps its number and slug**; children are numbered fresh.
- Permanent IDs (ADR numbers, requirement IDs, rule section numbers) are never renumbered.
  When content leaves a cited subsection, keep its heading as a one-line stub pointing to the new home, so its citations still resolve. An ID whose
  content moves out (open decision → forge/horizon, a misfiled diagnosis → lore) stays
  **reserved**, and the decisions index says where it went — reusing it breaks old citations.
- Order top-level `docs/` tiers by **authority** (ground truth → requirements → architecture →
  development → testing → decisions → implementation notes): the lowest-authority tier gets the
  highest number so reading order and precedence agree.
- Many small permanent records (ADRs, D-NNN decisions) go one file per ID, keep their ID as the
  file prefix, and are exempt from the ~12-entry grouping trigger.
- **Code, test and tool comments cite a `docs/` fact, a decision ID or a commit SHA, never an
  `agent-docs/` path** — lifecycle paths move on every transition, so a comment pointing into
  agent-docs goes stale by design.

## Header on every file (except root entry files)

`Scope` (the one question it answers) · `Keywords` · `Status` (`current` / `lore` /
`forge: active|paused|blocked` / `horizon: deferred|idea`) · `Updated` · `Sources` ·
`Sign-off` (agent-docs topic indexes). A bulleted list under the H1 renders everywhere.
Omit `Status` only when it does not apply (for example, an empty tier-level index with no
lifecycle state); never invent an active status to satisfy a linter. `Sign-off` belongs on
topic indexes, not generic tier indexes.

## Split / promote / merge triggers (defaults)

Split: >1 separable question, ~300 lines, or mixed statement kinds. Promote file→folder:
split gives ≥3 sub-topics of one parent, or parts need own evidence. Group: folder >~12
entries. Collapse: folder with ≤1 content file. Merge: always read together and <~150 lines.
A folder needs ≥2 content children; depth is otherwise unlimited.

## agent-docs stages

- `01-lore/` — **living memory by enduring subject** (subsystem/practice), not by workstream
  or date. Weave: merge, dedupe, replace obsolete statements in place, delete dead ones. Keep a
  one-line "tried X, failed because Y" only when it prevents a repeat. Copy-pasting finished
  docs into lore defeats it — avoid byte-identical archiving here.
- `02-forge/NN-topic/` — index (goal, scope, sign-off, one-line status, reading guide) always;
  `10-…-playbook` (method) if needed; `20-…-plan` once staged; `30-…-progress` once work
  happened (**the only status source**); optional 40+ decisions/open-questions/findings/defects.
  Paused work stays in forge marked paused.
- `03-horizon/NN-topic/` — index: what/why, origin link, constraints, what is needed to start.

## Bootstrap the required empty lifecycle tiers

When neither tree exists, create both root READMEs and the three agent-docs tier folders with indexes, even when empty. These required tiers are exceptions to the usual minimum; do not fabricate topics. Create docs tiers when they have content.

Tier indexes are not topic indexes: omit `Sign-off` on all three. Omit `Status` where no
lifecycle state applies; an empty forge/horizon tier is not an active/idea topic. The
lifecycle linter may report the empty-folder threshold and those omitted fields; inspect
each result and document only the documented exceptions. Its exit code alone is not
a pass/fail summary—read the emitted findings, because a zero exit can accompany warnings.

## Transitions follow the owner's sign-off on the WORK, not on the docs

The owner authorises commencement, accepts completion, defers,
or cancels — and the transition follows without further approval. Commencement → forge.
Acceptance → facts to docs (verified), lessons to lore, deferred remainder to horizon, process
noise shed, forge topic deleted. Partial acceptance weaves only the accepted part. Deferral →
horizon. Cancellation → lessons to lore, rest shed. Your own judgement, green tests, or a deploy
are never acceptance; record the sign-off reference in the receiving index.

## Evidence and helpers

Evidence sits in the topic it supports (`99-<slug>-evidence/`, exempt from reading-order
numbering, with an evidence index describing each file in text). Keep only what a live
statement cites. No runnable code in doc trees: reusable probes move to `tools/`, throwaways
are deleted with the command + commit recorded. Exclude doc trees from engine import (Godot
`.gdignore`) and ignore sidecars.

## Root agent file section

`AGENTS.md`/`CLAUDE.md` get one `## Documentation and work tracking` section (<~30 lines):
boundary with the project's real tiers, the three stages, before-a-task reads (docs README →
forge index → lore index), the update obligations, the sign-off transition rule, naming
summary. Placed in the file others import; verbatim copies only when files load independently;
updated in place on reruns. Full conventions live in `docs/README.md` (shared rules) and
`agent-docs/README.md` (lifecycle), linked, not copied.

## Running a migration

1. **Phase 0 (read-only):** `git status`/branch; classify the case (neither tree / docs only /
   agent-docs only / both) and list loose root docs (`IDEA.md`, `PLAN.md`, notes folders).
   Confirm no one is mid-work in the trees (a paused workstream is fine — its implementer
   resumes from the migrated docs, so its forge topic must be self-sufficient).
2. **Phase 1 inventory (read-only):** for a large tree, partition it among workers with disjoint scopes. Ask them to read this bundled convention, avoid repo edits, and produce uniform per-file records plus a scratch summary. Give them a candidate taxonomy and treat their reports as leads.
   Meanwhile census inbound references yourself (`grep -rnI --exclude-dir=.git … agent-docs`)
   and check export/CI filters that glob the trees. Subagent records are leads — spot-check the
   load-bearing ones before they reach the proposal.
3. **Phase 2 proposal, then STOP:** target tree, per-file mapping table, transitions needing
   sign-off (finished work with no recorded acceptance), conflicts/owner decisions, reference
   update list, and the exact AGENTS.md section text. The owner's approval of transition rows is
   the sign-off. Shape that works:
   - Summarize the actual starting state and the finding that shapes the migration.
   - Target trees as annotated `text` trees; a "leaving docs/" table (what, why, destination).
   - A per-folder verdict table (verdict / lore / forge-horizon / shed) in the body, per-file
     rows in appendices.
   - Descriptive docs-vs-code corrections as a numbered table (where, wrong now, correction,
     code anchor), separate from conflicts that are only *recorded* for later.
   - Group sign-offs by disposition and assign IDs from the actual proposal. List decisions with recommendations and separately identify claims rechecked against HEAD, unverified claims and overstated claims.
   - Build appendices by script from the inventory files; if the proposal's numbering departs
     from the inventories', **rewrite the appendix programmatically** (placeholder-swap to avoid
     double replacement) — never tell the reader to translate numbers mentally.
   - Summarize the inventory, sign-off groups, decisions and recommendations. Save and share the proposal through the approved handoff channel.
   Flag in the decisions: deletions of **gitignored** content (irreversible — git cannot restore
   it); shipped data files (e.g. JSON assets) that embed doc paths (rewriting them changes export
   bytes, so the full suite and a re-export follow); any AGENTS.md text that is policy rather
   than a path (e.g. a stale approved-dependency list) — that is a meaning change needing a yes;
   whether loose root files like `IDEA.md` are auto-loaded (decides copy vs re-path only).

   **Approval is bounded by the proposal actually shown.** Do not treat approval of a summary or change list as approval of omitted file moves, new policy wording, or newly discovered decisions. For `AGENTS.md`, present the exact replacement section (or exact changed passage) in the proposal and leave it untouched until that wording is approved; if the audit later reveals another semantic change, return with a supplemental proposal before applying it. Keep the per-file mapping exhaustive, including unchanged files and explicit exceptions, so approval covers a complete target state rather than a paraphrase.

   **Merged/deployed is not accepted — ask per workstream rather than bundling sign-offs.** A
   feature that shipped (merged PR, live build) can still be the owner's work in progress; filing
   it as "accept as complete" sheds its open items into lore. For every shipped workstream with no
   recorded acceptance, offer it as its own row: finished → accept, or still in progress → forge.
   Expect these rulings, and map them as follows:
   - **Replacement:** retain a superseded design only until its replacement is approved, and plan its removal.
   - **Deferral:** record the reason and priority in the affected horizon index.
   - **Accepted ADR with follow-up work:** record acceptance and track the follow-up separately without implying it is built.
   - **Paused work:** record the commencement date and named resume condition.
4. **Phase 3:** skeleton → `git mv` (pure renames committed separately from content edits, if
   commits are authorised) → weave → relocate helpers → update every inbound reference → write
   conventions + AGENTS.md section. Normative text changes meaning only with explicit approval.

   **Fanning Phase 3 out to parallel workers** (lead keeps everything that touches git or
   shared files):
   1. Lead, first: create the branch, then do every mechanical move in one script (`git mv` list +
      splitting a multi-decision file into one file per ID) and emit an **old→new path map**
      (`path-map.md` in scratch) the workers re-path against. Move the live forge sources too.
   2. Write one shared **worker brief** in scratch (start from
      `templates/lifecycle-migration-worker-brief.md`): the lead supplies this bundled convention, the approved proposal, the generated path map and inventories as leads; include rulings in substance, the
      final topic-level tree with exact numbers/slugs (so cross-worker links agree), naming/header
      rules, and a report format (files + line counts, unverified claims, every passage removed
      from docs with its destination, owner questions) written to `report-<slug>.md`.
   3. Hard rules in the brief: **disjoint write areas** per worker; **no git writes at all**
      (workers `rm`/write files; the lead stages later); no tests/engine runs, no secrets;
      **read original sources with `git show <baseline-sha>:<old-path>`** because the working tree
      is being moved under them; verify every code claim; never infer rules from code.
   4. Partition workers by the actual tree and disjoint write ownership. Route reports of passages moved across boundaries through the lead.
   5. The lead handles only independent work in shared root files that actually exist. Defer deleting old sources and rewriting dependent references until workers report.
   6. Edit agent files by scripted exact replacement: `assert s.count(old) == 1` per pair, then
      grep the result for any remaining old path pattern and check `git diff --stat` — a
      silently-missed or double replacement in AGENTS.md misroutes every later session.
   7. **Get the pure-rename commit for free from the index.** `git mv` stages each rename with its
      *original* content; the workers' later edits stay unstaged. So once workers finish (or even
      before), `git diff --cached --name-status -M` should show only `R100` plus the split files —
      commit the index alone as the rename commit, then `git add -A` for the content commit.
      Confirm with `git log --follow --oneline -- <new path>` that history crosses both commits.
   8. **Integrate the worker reports as a checklist, not a read.** For every "handed to X" line,
      grep X for the item: parallel workers each assume the *other* owns a borderline item (forge
      says "tracked in horizon", horizon says "handed to forge"), and it lands nowhere. For every
      "§N moved to file F" map, rewrite the citations in other workers' files and in code. For
      every "link pending: another worker's file", re-run the link check after all finish. A
      worker that hit its iteration cap gets its area re-linted before its summary is trusted.
   9. **Re-path code comments in two greps.** Search old paths first, then bare filenames, section references and reserved decision IDs. Use baseline commit references for deleted sources. Do not perpetuate a known false claim when updating its citation:
      correct it if the approved scope permits, or clearly flag it as stale and keep the tracked
      follow-up; retaining a false claim makes an updated reference look like current authority.
   - Root `README.md`/`AGENTS.md` may link into `agent-docs/` (e.g. an open-questions topic);
     only `docs/` may not.
   - **Give workers the exact `Status` literal per tree** (`current` in docs, `lore` /
     `forge: active` / … in agent-docs). A brief that says `docs: current` while the docs README
     template says `current` yields a mixed tree; normalise with `sed` and count with
     `grep -rh '^- \*\*Status:\*\*' docs | sort | uniq -c`.
   - **Names must also be unique across overlapping topics in both trees.** Give related pages distinct, descriptive names.
   - **Implementation status belongs in forge, not an ADR’s Consequences.** Phrase commissioned work as a decision and track its implementation separately.
5. **Phase 4 verify:** naming/numbering lint, index completeness, headers, every link resolves
   and no old path remains anywhere, no status language in docs, no code/sidecars in trees,
   triggers hold, suite passes if any code/test file changed, `git status` shows only intended
   paths. Then report with real command output.
   - Run `scripts/lint_docs_lifecycle.py <repo>` (names, indexes, headers, sign-off on agent-docs
     topic indexes, folder size, duplicate names, inline text links + anchors, no docs→agent-docs link; reference-style links and image paths require separate checks).
     Expected, explainable hits: horizon topics that are index-only folders (the owner's layout
     mandates topic folders there), and evidence-folder indexes without `Sign-off` (not a topic
     index). Classify every remaining hit or fix it.
   - Boundary grep over `docs/` (`TODO|TBD|not yet|open question|in progress|Stage [0-9]|NNN/NNN`)
     and classify each hit: product wording ("while a match is in progress"), kept policy text, a
     section stub, or status to remove.
   - Untracked non-markdown files anywhere (`git status --short --untracked-files=all | grep -v
     '\.md$'`): workers' scratch scripts must not have landed in the repo.
   - The migration's own forge topic (index/playbook/plan/progress) is written by the lead last,
     with the verification results; acceptance of it is the owner's review, after which its
     lessons are woven into lore and the topic deleted. On acceptance, check inbound references and
   update dependent workstreams whose pause condition was this migration; acceptance releases the
   pause but does not imply their later stages are complete.

## Match the existing convention exactly

Look at a sibling folder before creating one. The house style varies by project
type:

- **Multi-phase migrations:** follow the existing layout. An optional migration plan is retired according to the repository’s closeout rules.
- **Optional lifecycle convention, where documented and adopted:**
  `docs/` = settled facts only; `agent-docs/01-lore/` (living memory by subject),
  `02-forge/` (active topics), `03-horizon/` (future); per-directory `NN-topic-slug` in
  reading order, `00-<slug>-index.md`, no version suffixes, transitions triggered by the
  owner's sign-off on the work. Code comments cite `docs/` facts, decision IDs or commits,
  never `agent-docs/` paths (those move on every transition). Rules, migration procedure,
  Phase 2 proposal shape, mapping owner rulings (shipped ≠ accepted), the Phase 3 parallel-worker
  fan-out and integration checklist, AGENTS.md section: `references/docs-lifecycle-convention.md`;
  worker brief: `templates/lifecycle-migration-worker-brief.md`; Phase 4 lint + link checker:
  `scripts/lint_docs_lifecycle.py <repo>`. The same reference documents the required empty-tier scaffold and expected lint exceptions; inspect findings rather than treating a zero exit code as a clean result. Where a project uses this convention, it
  overrides the older rules below about byte-identical analysis folders, superseded-sibling
  banners and four-digit file prefixes.
- **Deep analysis/debugging** (legacy layout):
  `agent-docs/<topic>-analysis/` or `agent-docs/<topic>/current/` with many files,
  numeric prefixes (1xx vision, 2xx decisions, 3xx proposals/catalog work, 4xx questions). Use the file's current status banner and decision authority rather than inferring approval from its prefix: an accepted proposal may remain in its original tier, so update the README/index to make its current status explicit.
- **Design sets under review**: `agent-docs/<topic>/` with `current/`, `1xx`–`4xx` tiers.

If no sibling exists in the workspace, consult a comparable migration in an approved repository. Conventions depend on project type; prefer flat layouts for phase-based work and subfolders for open-ended analysis.

**A generic role name is not a filename.** `Plan.md`, `Progress.md`, `00-index.md` describe
the document's *function*, not its *topic* — fine as long as the folder name alone carries the
topic, but a file moved, renamed, or cited elsewhere loses that context the moment it is read
outside its folder. When a numbered-topic convention is in play, every file name must carry an
explicit topic slug in addition to its role and number (`20-async-migration-progress.md`, not
`20-progress.md`), even when the slug is "implicitly" recoverable from the parent folder name.
Apply this at creation time, not as a rename pass after the user points it out. Index files
follow the same rule: `00-<folder-slug>-index.md`, never a bare `00-index.md`.

**When reviewing a proposed convention, ground the answer in the repository.** Verify any claimed match with the existing docs tree, then recommend a resolution for each open point.

**When the owner approves recommendations as recommended, apply them as a batch, not as a new
clarification round.** Map each approved recommendation to the relevant decision authority and
artifacts; record separate decisions when they settle distinct questions, distinguish decided
principles from drafted/unapproved mechanisms, and reconcile the current indexes and always-read
agent instructions. Do not silently turn an approved direction into a detailed technical rule the
owner did not approve.

For specification conflicts or requested additions, use the project’s existing discrepancy ledger. Record the direction, affected authority, evidence, and unresolved reconciliation; distinguish proposed work from settled rules. Recheck interacting subsections and exceptions before marking a discrepancy resolved, and change authoritative rules only when authorized.

## Maintain the configured backlog ledger

Use the project’s configured backlog location and lifecycle rules. Check each item against evidence before closing it. If the ledger is missing, inspect its history and references before deciding whether work was completed or the ledger was prematurely deleted. Restore only when authorized and compare raw bytes with the intended revision for byte identity; report a line-ending-normalized comparison separately as text equivalence. Repair affected links and avoid duplicating outstanding work across records.

## An analysis folder is a record of what was true; never rewrite it to claim your work

Treat a baseline report as a point-in-time record. Preserve its original findings and evidence rather than rewriting the past to claim later work; record subsequent status separately.

So when your work implements an analysis's recommendations, **write the progress
somewhere else** and leave the analysis byte-identical. (Under the lifecycle convention this
holds only while the topic is in forge; on the owner's acceptance the analysis is woven into
lore and shed, not archived verbatim.) The houses that have
this right already carry a tracker whose whole job is the join between the two —
a progress/status file with one row per analysis folder. That file is where the
"now closed, by this work" lives, and its status table is where a stale row in
*another* folder gets corrected (a finding your pass closed must not keep reading
as open).

The reasoning to record is the *rejected* option and why, not just what shipped.
When a recommendation was implemented one way and then deliberately changed —
a numerically valid fix that turned out to look wrong — that reversal is the
highest-value sentence in the whole document, because it is the only place the
next implementer can learn it. Record the numbers that made each option look
viable, and the property that disqualified it.

Where a genuine fork of *intent* was settled (not of mechanism), it also belongs
in the project's decision log if one exists, with the options and the reason.
That is a different artefact from the progress note: one records what happened
here, the other records what the project has decided.

