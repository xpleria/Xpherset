---
classification: [ATTN-PUBLIC]
name: legacy-app-documentation
description: "Document a live, hand-deployed legacy app."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [documentation, legacy, handover, agents-md, readme, deployment, grounding]
    related_skills: [codebase-assessment]
---

# Legacy application documentation

Produce the documentation set for an application that is **live**, is maintained by hand, and has
little or no documentation — the task where the deliverable is `AGENTS.md` + `README.md` + a small
`docs/` and every claim must be checkable. Ground claims in the running deployment and database as well as the source tree.

Division of labour with `codebase-assessment`: that skill *judges* a codebase (audits, verdicts,
progress). This one *writes its documentation* and ships the defect list as a by-product. The
defect table here is the same shape as an audit's findings, minus the verdicts nobody asked for.

## When to Use

- Document an unfamiliar legacy application and its operations.
- A hand-deployed application (FTP/panel-deployed, no pipeline) whose only documentation is the
  previous maintainer's memory.
- Before a rewrite or migration, so the legacy behaviour is written down while it still runs — and
  then, once the replacement's model exists, to write the legacy → new mapping itself
  (`references/legacy-data-mapping-docs.md`).
- When deployment credentials in the approved store have never been tested.
- Part of a multi-app system: document one app while its siblings and the replacement are named.

## Deliverable Shape

| File | Audience | Carries |
|---|---|---|
| `AGENTS.md` | an agent about to edit | rules and gates first, then numbered gotchas, then verification commands that actually run |
| `README.md` | its stated audience | approved routes, stack, request lifecycle, data layer and defect table |
| `docs/<operation>.md` | whoever performs it | one file per recurring operation: deploy, recurring maintenance, API reference, database reference |

Rules that make the set usable:

- **Write what the code cannot say.** The tree already shows the files; the docs carry the deployed
  reality (does production match this repo?), the ids that are magic numbers in the source, the
  relevant server-only files, and operational pitfalls. For public outputs redact private endpoints, sensitive server paths and account-linked IDs. Do not re-narrate the directory map
  beyond what a newcomer needs to navigate.
- **Every defect gets symptom → cause → `file:line`**, plus one line saying these were observed and
  not fixed. Documentation passes do not repair code; a fixed defect destroys the reader's ability
  to check the doc against the running system.
- **"Minimal docs" means few files, each complete** — not a short file per fact. Ask which operations
  recur and give each one file; fold everything else into the README.
- **Keep an explicit open-items section.** Facts you could not establish (a deploy process the user
  skipped, an unverifiable runtime version) belong in the doc as open questions, never as invented
  prose. If the reader cannot tell assumption from measurement, the whole set is worthless.

### The tree itself: numbered, one topic per file, retrieval-first

Once a `docs/` set grows past a few files, organise it for retrieval rather than for reading:

- Folders are `xx-topic-slug/`, pages are `xxxx-topic-slug.md`. The number is the reading order
  (foundation → surface → operations), the slug is what a retriever matches.
- **Every folder contains `README.md`, and that README is the folder's index** — one-line purpose,
  then a table of its pages each with "read it when". One hop from topic to page, no tree walking.
- Each page opens with a **Scope** line and a **Keywords** line carrying the synonyms a query will
  use (`dump`/`snapshot`, `nav`/`menu`), so matching works without polluting the prose.
- One topic per page, self-contained: a page must answer from itself alone, not via its neighbours.
- **One fact, one file.** Everything else links to it; two copies drift and the stale copy is worse
  than none. Keep sibling repos out of it — link across repositories instead of duplicating.
- State the path convention in the tree's root `README.md` (e.g. backticked paths are written from
  the repository root unless they begin with `../`) and check it mechanically with
  `scripts/check-doc-paths.py`. It checks supported backticked path patterns, not every reference; template tokens are excluded. Check ordinary Markdown links separately and report missing paths.
- **Re-run that check after a move, not only after writing.** Moving a file one folder deeper breaks
  references that nothing in the edit touched: a sibling-repository path (`../../../<sibling>/…`) that
  was written for the old depth now resolves to a directory that does not exist. Fix the depth for the
  file's *new* location, then grep the whole tree for the old pattern — the same wrong depth is
  usually in several files, and only the ones you happen to open get fixed otherwise.
- **A reference into a sibling repository is written file-relative** (`../../../<sibling>/docs/...`),
  because root-relative stops at the repository boundary. Write full paths, never `.../` elisions and
  never a numeric range (`0004`–`0007`): an abbreviated or ranged path cannot be grepped and cannot be
  resolved by the checker, so write each filename or the first one plus the pattern.
- **Respect stale-write safeguards.** Re-read and reconcile the current file or apply a targeted patch with exactly one intended match. Preserve concurrent changes; never delete or script around a stale-write guard.
- **After splitting or moving a doc, prove nothing was lost mechanically** before declaring it done:
  diff the old file's non-trivial lines against the concatenation of the new pages, then re-check a
  short list of the load-bearing tokens (row counts, ids, column names) by searching the new set. The
  prose will differ by design, so a line diff raises false positives — the token check is what makes
  the result trustworthy, and the author is the last person who would notice a missing fact by reading.
- **Mark pages that do not exist yet as planned, in the index itself.** A topic list that reads like
  an index of real files makes a retriever cite a page nobody wrote. When a doc is to be split, land
  the tree first, get the split approved, then move the content — moving a whole file to `0001-...`
  and splitting it later is churn, so say which page will absorb what.
- Moving existing docs into the tree: `git mv` (rename detection survives the edit), then grep both
  repositories for the old filename and update every reference — `AGENTS.md`, `README.md`, and
  cross-references between the moved docs themselves. The rename is not done until that grep is
  empty.
- Keep process docs (phase plans, progress, scoring) in their own tree, separate from system facts.
  A progress log is history; a structure or mapping page is current. Mixing them makes both stale.
- **Track decided-but-undone work** in the repository’s configured backlog, following its retention and closeout policy. Distinguish approved decisions from observed defects; see `references/legacy-data-mapping-docs.md`.

## Procedure

### 1. Recon before reading code

`git status --short`, branch, remotes, recent log; the tree at two levels; the build files
(a missing manifest is itself a fact worth stating); `.gitignore`; and the **key names only** of any
approved credential store. Note the timestamp and size of anything large and untracked.

### 2. Establish what production actually runs

Never document the repo as if it were the deployment. Confirm the transfer account's scope, check
for drift, then find what exists only on the server. Procedure and commands:
`references/ftp-drift-verification.md`.

### 3. Derive the real URL surface from the router, the controllers and the live page

Conventional-mapping frameworks (controller/method/segment) have a surface you reconstruct, not one
you read off a route table:

1. The routing config (`default_controller`, dash/underscore translation, overrides).
2. Each controller's `_remap` (or equivalent) plus its public methods — that is the method surface.
3. The **navigation links the live page actually emits** — scrape `href` values out of the rendered
   header/nav and de-duplicate. This establishes linked routes only; derive additional authorized paths from router and controller behavior.
4. Probe every candidate with a status code and record the codes. A `200` for a redirect stub, a
   `404` for a page you believed existed, and a `500` where you expected `404` are all findings.

A fictional `/office-hours` link might fail while `/hours` works. Use the actual live link and route probe to establish the working URL; do not infer it from spelling.

### 4. Ground the data layer

If a schema dump exists, mine it; if not, say the schema was inferred from the code and label it.
The extraction recipes and the trap that misleads a first pass are in
`references/schema-from-sql-dump.md`.

Cross-check row counts and any count you publish against the running application (a counting
endpoint, a page that paginates) rather than trusting the dump's own figures — a dump is a
snapshot and may be from a different day than the site you are probing.

### 5. Write, then verify

Label each claim **Verified** (a command's output) or **Read** (concluded from code). Then check the
publishing details: every internal link resolves to a real file, every count is one you re-derived,
and nothing you quote includes a secret value.

### 6. Ask only what the tree cannot answer

One short question set (a single form), and only for facts that change the documents and that
tooling cannot establish: how changes reach production, the host's runtime version, how much
`docs/` is wanted, and what to do with large local reference artefacts (dumps, backups). Record unanswered questions as open rather than guessing.

## Pitfalls

1. **Endpoint URLs in docblocks are claims, not evidence.** For example, a fictional inventory comment may differ from the implemented route. Inspect URI parsing and verify live before publishing the route.
2. **A `500` where you expected `404` is a defect, not a missing route.** An error path that runs
   before the not-found branch (a return type that cannot express "absent", an unguarded
   dependency) turns every unknown slug into an exception page. Record it as a finding and keep the
   "does this URL exist" question separate from "does this URL work".
3. **Do not `source` a credentials file.** Sourcing executes the file as shell, and its values
   commonly contain `!`, `;`, `{`, `^` and spaces that either break the shell or run something.
   Extract only the keys you need into variables, and keep secrets out of the process list. The
   safe pattern uses a mode-600 curl config passed via `--config`, removed on exit; never pass secrets in command arguments.
4. **Do not overwrite the server's `.htaccess` with the repo's.** A hand-managed host appends
   panel-generated blocks (PHP handler selection is the common one), so the deployed file is a
   superset of the repo's. Download the server copy and diff before any upload that includes it,
   and state in the deploy doc which copy is authoritative. Determine whether the host or repository manages it.
5. **Deployment is additive, so "not in the repo" is not "not live".** Uploads never delete;
   content directories, older copies of files and host-touched files persist. Enumerate the
   server-only paths and document them, because a later upload will not remove them and a reader
   will otherwise assume the repo is the site.
6. **Repo-vs-server comparisons need `diff --strip-trailing-cr`.** A mixed CRLF/LF tree (common
   with `core.autocrlf=true` on Windows) makes every uploaded file differ on line endings alone;
   without stripping, a whole tree "diverges" and the real drift hides in the noise.
7. **Inspect both `CREATE TABLE` and later `ALTER TABLE` statements** for indexes and constraints before asserting schema properties.
8. **Keep deployment and commit authorization separate.** Commit documentation only when asked.
9. **Never print a secret value.** Document only its location; verify deployed configuration before proposing a separate remediation.
10. **A large reference artefact is a workspace object, not repository content.** A multi-hundred-MB
    dump belongs gitignored with a one-line note saying what it is, and read with a streamer rather
    than opened.
11. **When captures disagree, re-fetch and compare timestamps and cache headers.** Record the observed differences without assuming why they occurred.
12. **Trace tenant dispatch through its lookup and implementation.** Document dependencies on stored IDs and generated runtime files.
13. **Validate response semantics**, not just HTTP status, including rejected requests.
14. **Identify the served directory** by comparing a fetched static asset with candidate copies.
15. **Inspect public upload areas for exposure** without reading or quoting file contents.
16. **Find relevant server logs** when application logging is insufficient.
17. **Inspect serializers and constructors** for derived fields and filesystem side effects; verify a live response.
18. **Document what is wired, not what exists.** A class declaring `implements <Interface>` while
    omitting one of its methods cannot be instantiated at all (a PHP fatal on load), and a service
    nothing references is dead code that reads like a live feature — neither is visible from a
    directory listing, and both produce a confident, wrong page. Grep for callers and for the
    container/DI registration before describing any behaviour, and check each implementation against
    its interface's method list; report the gap as a finding with `file:line` instead of describing
    the intended design as if it ran.

## Support Files

- `scripts/check-doc-paths.py` — checks supported backticked path patterns and folder indexes. Check ordinary Markdown links separately; exit code 1 indicates an unresolved supported path.
- `references/legacy-data-mapping-docs.md` — writing the legacy-table → new-structure mapping set:
  the fixed page shape, the classification rule, the legacy-id-bridge check that caps coverage, the
  decisions page that closes it, and the bag-or-definitions layer for per-family fields.
- `references/ftp-drift-verification.md` — the FTPS recon and drift-check procedure for a
  hand-deployed site: verify configured remote paths and distinguish FTPS drift checks from separately authorized deployment changes.
- `references/schema-from-sql-dump.md` — extracting tables, columns, engines, keys and reference
  data from a large SQL dump without loading it: the parsing traps, the accurate row-count method,
  and the dead-table check.

