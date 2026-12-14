---
classification: [ATTN-PUBLIC]
name: git-push-and-verify
description: "Use when committing, pushing, or a push is rejected."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [git, push, commit, remote, authentication, verification]
    related_skills: [safe-code-revert]
---

# Commit, Push, Verify

Publishing is not finished when `git push` prints success. It is finished when the remote ref read
back equals local `HEAD`. A push into a mirror, a branch the user did not expect, and a credential
helper that silently used another account all look identical in the push output.

## When to Use

- "commit and push", "stage these changes", "push it up"
- A push was rejected: `Authentication failed`, `403`, `remote: … you may not have access`
- After any write to a remote — a push, tag or branch the user will rely on

## Procedure

1. **Stage deliberately, never with a blind `git add -A`.** Run `git status --short` first.
   - For a stage-only request, stop after verifying the index; do not commit or push. Review the complete tracked diff and read each untracked file (ordinary `git diff` omits untracked files). Run `git diff --check` before staging; use `git add -A` only when every current change has been reviewed and belongs to the authorized batch. After staging, verify the cached path list and `git diff --cached --check`, then compare remaining tracked and untracked changes with the authorized scope; unrelated work may legitimately remain. Refresh verification-status documentation before staging when tests or visual checks changed its truth.
   - **Generated outputs from superseded iterations are not deliverables.** Overlays, scratch masks,
     JSON and reports from an earlier method stay on disk after you replace them, and `git add <dir>`
     sweeps them in. Stage the paths the current deliverable names, then compare
     `git diff --cached --name-only` with that list before committing. Once committed, removing them
     costs a second commit.
   - Any tool that ran during the session may have left a cache/build directory — a linter's
     `.phplint.cache/`, `build/`, `.phpunit.cache/`, `coverage/`. `git add -A` stages it. Unstage
     (`git rm -r --cached <dir>`) and add a `.gitignore` line so it cannot recur. Running the repo's
     own Python scripts leaves `__pycache__/` beside them the same way.
   - **Ignore rules are per branch.** Generated data ignored by a line committed only on a spike
     branch becomes plain untracked files the moment the worktree switches to a branch cut from
     `main`, and `git add -A` stages all of it (hundreds of MB of maps, silently). After every branch
     switch, re-read `git status --short` before staging, and stage explicit paths. A scripted commit
     helper (`subprocess` running `git add -A`) is the same blind add: give it the path list.
   - **Read `git show --stat HEAD` before every push** — including inside a scripted commit helper,
     which should print the stat and stop rather than chain `commit && push`. If a wrong file already
     went out on a branch nobody else has fetched, `git rm --cached` it, `git commit --amend`, and push
     with a lease pinned to the bad commit (`--force-with-lease=<branch>:<bad sha>`); a force push needs
     the owner's approval, and the report must say the bad commit was briefly public.
   - **In an LFS repo a wrong push cannot be fully undone from git.** Files matching `.gitattributes`
     LFS patterns (`*.png` and the like) are uploaded to the host's LFS store on push; a force push
     removes the commit but the LFS objects stay on the storage quota until deleted in the host's
     repository settings (owner action). Say that in the report with the size uploaded
     (`git lfs ls-files -s <sha>` before the amend), and never rely on `.gitattributes` to keep
     generated binaries out — only an ignore line does.
   - If an intended path is `MM` (staged and also modified in the worktree), inspect both
     `git diff -- <path>` and `git diff --cached -- <path>` before staging it. `git add <path>`
     stages the full worktree version and can silently include unrelated or concurrent edits;
     leave unreviewed changes unstaged.
   - Inspect the complete staged diff, preserving other contributors’ staged hunks. Ignore rules do not untrack files; use authorized path-scoped changes or an isolated index. Restore a deleted file only when authorized and after checking that no replacement or unrelated changes will be overwritten.
   - Confirm what must *not* ship is absent — e.g. a dev-inclusive `vendor/` when the server runs a
     `--no-dev` build.
   - Inspect the staged path list including renames and deletions, and identify unrelated staged and unstaged work separately. Preserve it and do not commit an index whose scope is not authorized.
   - **Honor an explicit commit order across mixed changes one batch at a time.** Map each path and
     hunk to its requested commit, stage and inspect only the earliest batch, commit it, then stage
     and inspect the next batch against the new `HEAD`. If one tracked file mixes batches, use
     `git add -p` or an index-only snapshot—never `git add <path>` for the whole file. For an exact
     snapshot, pass its bytes through `git hash-object -w --path=<path> --stdin` so path-specific
     clean filters (including line-ending normalization) apply, then update only that index entry
     with `git update-index --cacheinfo <mode>,<oid>,<path>`. Keep the worktree version untouched;
     inspect the cached diff and run `git diff --cached --check` before committing. This prevents
     later-phase changes from leaking into an earlier commit while preserving them for the next one.
2. **Commit with the why in the body** — one subject line, then the mechanism per file group.
   Prefer `git commit -F <file>` for multi-line messages so shell quoting cannot mangle them.
3. **Resolve the destination before an authorized push.** Resolve every actual push URL and use an explicit source and destination ref.
4. **Read back the exact destination ref from the same push URL.** Compare it with the intended source commit and report the result; a fetch URL or status cache is not proof.
5. **When asked to commit and push after each step, make the read-back a gate.** Prefer editing only the current batch, especially when successive steps append to the same file. Finish its checks, commit, push, and record the verified remote SHA before starting the next batch; a series of local commits pushed at the end does not protect against interruption. Report checkpoint SHAs in order.

## Safety snapshot of uncommitted work to a side branch

When the topic branch's commit order must stay as planned (red before green) but uncommitted work must
not be lost, push a snapshot without touching the index, worktree or branch:

```bash
IDX=<scratch>/wip.index; rm -f $IDX
cp "$(git rev-parse --git-path index)" $IDX        # never .git/index: in a worktree .git is a file
GIT_INDEX_FILE=$IDX git add -A <paths>
T=$(GIT_INDEX_FILE=$IDX git write-tree); C=$(git commit-tree $T -p HEAD -m "WIP ... not for merge")
git diff --stat HEAD $C | tail -3                   # must show only your changes
git push origin $C:refs/heads/wip/<name>; git ls-remote origin wip/<name>
```

Check the diff stat before pushing: a temp index that started empty yields a tree missing almost the
whole repo, and its commit looks fine in the push output. Keep the temp index in a native-path scratch
dir (`/tmp` paths are not translated for native git on Windows). For later snapshots of the same work,
pass `-p <previous snapshot sha>` instead of `-p HEAD`: the side branch then fast-forwards (no force
push) and `git diff --stat <previous> <new>` shows exactly what changed since the last safety copy.

See `references/snapshot-uncommitted-to-side-branch.md`. Snapshot publication requires authorization.

## Author identity is checked on push, not just credentials

Hosts can reject a push on commit metadata alone (GitHub `GH007: push would publish a private email
address`). A local repo's commits carry whatever `user.email` was set when they were made, so check
before the first push of any branch:

- Compare author and committer emails with the approved publishing identity locally for all intended commits and tags. Report only a redacted verdict.
- The standard identity rewrite recipe applies only to unpublished commits, and requires approval. A public-history rewrite is a separate migration requiring explicit authorization and impact assessment. See `references/author-identity-rewrite.md`.
- A force-push does not remove old commits from GitHub: they stay reachable by SHA, via `refs/pull/*`
  and via Actions runs. Only deleting and recreating the repository removes them, so never promise
  that a rewrite hides an address that was already published.
- Only rewrite authorship on commits that are not yet published, and only after the owner agrees —
  rewriting changes every hash in the range. Recipe and pitfalls (including the fast-export caution:
  the sed is line-oriented and does not parse data blocks): `references/author-identity-rewrite.md`.
- **New repo on GitHub: set the identity before the first commit**, so no rewrite is needed. Read the
  numeric id from `GET https://api.github.com/user` (`.id`) and run
  `git config user.email "<id>+<login>@users.noreply.github.com"` in that repo (repo-local, not global:
  other hosts' repos keep their address). If a commit already went in with the private address and
  is unpushed, `git commit --amend --reset-author --no-edit` fixes a single commit.

## Joining a remote that already has commits

`git remote add origin <url>` followed by a push fails or diverges when the host repo was created with
its own initial commit (a LICENSE or placeholder README). Before pushing:

1. `git fetch origin` then `git merge-base main origin/main` — exit 1 with no output means the histories
   are unrelated.
2. Join them with `git merge origin/main --allow-unrelated-histories` (never a force-push, which deletes
   the host's commit).
3. On add/add conflicts, decide which side is authoritative with the owner first. Take that side with
   `git checkout --ours|--theirs -- <path>` (ours = the local branch during a merge), then confirm the file
   equals the intended version (`git show <ref>:<path> | diff --strip-trailing-cr - <path>`) before `git add`;
   under `text=auto`/autocrlf a plain `diff` reports a difference that is only line endings.
   A host-generated generic `.gitignore` (Node/Java/Maven samples) loses to the project's own one; that
   choice needs no owner question, but say it in the report.
4. Run the author-identity check above before the push, not after the rejection.
5. "Add the remote and commit" is not a push request: merge and commit locally, report, and ask before pushing.

## Migrating a repository to another host

Separate read-only inspection from authorized migration actions: changing remotes, fetching refs, merging and updating CI all mutate local state.

1. **Re-point the old remote first if the old repo was renamed.** A renamed Bitbucket repo answers the
   old URL with "you may not have access", which looks like an auth failure: `git remote set-url` to the
   new slug, then `git fetch`.
2. **Merge to the default branch per the owner's instruction** before migrating, and confirm the
   target already contains nothing the source lacks (`git rev-list --left-right --count`).
3. **Inspect the new host repo through its API:** visibility (a *public* repo raises the bar for
   step 4), default branch name, and existing commits (fetch them into a probe ref:
   `git fetch <url> main:refs/remotes/gh-probe/main`). Join a host initial commit as described in “Joining a remote that already has commits” above, only when authorized.
4. **Scan all history for secrets before a public push:**
   `docker run --rm -v "<repo>:/repo:ro" -v "<scratch>:/out" zricethezav/gitleaks:latest git /repo --log-opts="--all" --redact -f json -r /out/r.json`
   (write the report to a mounted file; `-r /dev/stdout` mixes it with log lines). Also list every
   path ever tracked (`git log --all --name-only --format= | sort -u`) and grep for `.env`, keys, `.pfx`,
   `nuget.config`.
5. **Run the author-identity check over `--all`** (section above) before pushing, not after rejection.
6. **Make the new host `origin` and keep the old one under its host name**
   (`git remote rename origin bitbucket && git remote add origin <new-url>`): SourceLink and
   `PublishRepositoryUrl` stamp the package/PDB with `origin`'s URL, so a stale origin ships the old
   host's URL in every package. Verify by unzipping a packed `.nuspec` and reading `<repository url=…>`.
7. **Port CI on a feature branch and merge it:** translate the old pipeline job for job, swap
   host-specific build packages (e.g. `Microsoft.SourceLink.Bitbucket.Git` → `Microsoft.SourceLink.GitHub`),
   delete the old pipeline file, and fix docs/comments that name the old host. Look up current major
   versions of each action (`api.github.com/repos/actions/<name>/releases/latest`) rather than writing
   remembered ones.
8. Verify the source default branch and publish only explicitly approved branch and tag refs by name. Read back each ref. Change the host default or delete a placeholder only if separately authorized.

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

## Things that save a round trip

- **Authorized baseline commits:** preserve any backup in protected storage and inventory untracked files. Review the full staged content with a redacting secret scanner before committing; push only when authorized.
- Follow the latest explicit authorization for staging and committing. Stage later revisions only when they remain within the authorized batch; report the staged total.
- Tell the user that a push to a CI-wired branch triggers the pipeline (often including a deploy) so
  they can watch it — and when there is no pipeline config in the repo (`bitbucket-pipelines.yml`,
  `.github/workflows/`), say that plainly instead of leaving it implied, so "nothing happened" is
  never mistaken for a failed trigger.
- Before pushing a feature branch, fetch its upstream and inspect the ahead/behind count and commit range; a push publishes every commit ahead, not just the latest task's commit. When asked whether a branch is ready to merge, verify the requested target ref exists (`git ls-remote --heads origin <target>`); if it does not, inspect `origin/HEAD` and the available remote heads, report the likely target, and never silently equate `master` with `main`. Compare target and source with `git rev-list --left-right --count <target>...<source>`, inspect the full `git diff --stat <target>...<source>` and commit range, then run `git merge-tree --write-tree <target> <source>` as a read-only conflict check. A clean merge-tree says nothing about scope acceptance: separately check documented gates, test evidence, and applicable CI. Report conflict status separately from semantic readiness; this check does not authorize a merge or PR.
- When asked only to publish a review branch, stop after verifying the push; do not create, squash, merge, or approve a pull request unless the user explicitly asks. A URL printed by `git push` is only a creation link, not evidence a PR exists.
- When explicitly asked to create a PR, identify the source branch, target branch, and full diff against the target; verify authenticated PR access before making PR-dependent commits/pushes when practical. Create the PR through the host's authenticated API or UI, then read it back and verify source, target, title, and open state. If authentication is unavailable, state that the branch is pushed but no PR was created; provide the creation URL and the exact credential setup needed, and do not claim completion. Never merge or approve unless separately requested.
- **Read the branch's pipeline config before pushing, and say whether your files are even in the
  deployed set.** A packaging step copies a fixed list (`app/`, `public/`, `vendor/`, …), so a push can
  trigger a real deploy that ships none of what you committed — a docs-only change, for instance. State
  that, and read the trigger out of the config (`branches:` → the step list) rather than describing the
  pipeline in general terms: name the actual deploy step and its triggering branch, and distinguish steps that did not run.
- **Bitbucket pipeline specifics:** The `bitbucket-pipelines.yml` uses a `definitions.steps` map with
  step anchors (`&step_name`), then pipeline entries reference them (`*step_name`). Read the
  definitions and map each branch to its effective pipeline: a branch explicitly listed under
  `pipelines.branches` overrides `default`; every unlisted branch falls through to `default`. For
  “checks on all branches except deploy branches,” keep checks in `default` and list only deployment
  branches under `branches`; omit a duplicate `main` entry unless it needs different behavior. The
  `deployment:` key maps a step to a Bitbucket environment and controls variable scope.
  - Nest each anchor's `name`, `script`, `caches` and `artifacts` under the `step: &name` mapping:
    `- step: &test` followed by indented child fields. If those fields align with `step`, YAML anchors
    `null` and Bitbucket rejects the reference as an empty step even though YAML itself parses.
- **Verify Bitbucket CI after an authorized push.** Use the approved token-associated identity, paginate results, and match the exact intended ref and full commit SHA. Bound polling and report unverified on timeout. Check the overall result and all required steps. The pipeline polling helper is not shipped; see `references/bitbucket-pipeline-api.md`.
- **Verify GitHub Actions CI by head SHA and workflow.** Select the intended workflow, inspect its jobs and conclusions, and download logs without forwarding authorization across hosts.


- Treat pipeline steps as isolated containers: installing an extension or tool in dependency setup
  does not make it available to parallel test/lint steps; provision it in each step that needs it or
  use a shared custom image.
- **Several checkouts of one repository are separate pushes with separate evidence.** Worktrees or
  clones of the same remote on different branches (for example `feature-a` and `feature-b`) each need
  their own authorized stage/commit/push/read-back. Verify each destination ref and CI configuration separately. Report a hash per
  branch, not one hash for "the push", and never assume the first branch's success covers the second.
- Report: the commit hash, the remote ref read back, what you deliberately did not publish (docs,
  `.env`, `vendor/`), and any stale claim you noticed but did not rewrite.

## Verifying a branch is on `main`, and branching from a current one

"Is X merged to main?" and "make me a branch from main" are **ref comparisons, not working-tree
reads**. A stale local checkout answers both questions wrongly; a dirty worktree can also make a
merge appear to carry files that were never committed.

- **Verify the deliverable itself is in the target ref.** Run `git status --short`,
  `git diff --name-only`, `git diff --cached --name-only`, and `git ls-files --others
  --exclude-standard` before switching. For tracked paths, compare with `git diff <target> -- <path>`;
  for untracked paths, check `git cat-file -e <target>:<path>` and compare the target content from
  `git show <target>:<path>`. A merged branch includes only committed tree content—never assume an
  uncommitted package, draft, or navigation edit was included because related commits were merged.
  Report any requested deliverable that is still absent from the target ref.
- **Preserve in-flight work before checkout.** Dirty changes may block a switch or follow it onto the
  new branch and contaminate its scope. If they must be carried across, use a named stash that includes
  untracked files (`git stash push --include-untracked -m "<purpose>"`); inspect
  `git stash show --include-untracked --stat stash@{0}` and confirm the worktree is clean. Use
  `git stash apply`, not `pop`, when restoring; verify the restored paths/content, and keep the stash
  until the resulting commit is verified. Apply only the changes intended for the destination branch;
  do not automatically move planning documents onto an implementation branch. Never clear dirty work
  with a checkout/reset just to make switching convenient.
- **Branch creation is not scope or implementation approval.** Keep the project's authorization gate
  separate from the act of creating a branch, and do not start code merely because a feature branch
  exists.
- **A local `main` can be behind `origin/main`, and a merge that exists only on the remote then looks
  unmerged.** A feature branch merged by pull request on the host lands the merge commit on
  `origin/main` and leaves the local `main` exactly where it was. Fetch first (`git fetch --all`),
  then `git rev-list --left-right --count main...origin/main`: `0 8` means local main is 8 commits
  *behind* and contains none of them. `0 0` is the only "in sync"; a non-zero right-hand number is the
  proof the work is on the remote and the local branch is incomplete.
- **Remote branch lists come from `git ls-remote --heads origin`, not from a clone's remote-tracking
  refs.** A clone keeps `origin/*` refs for branches already deleted on the server until
  `git fetch --prune`, so a stale clone lists branches that no longer exist.
- **Branch deletion requires explicit authorization.** Verify merge evidence and the exact remote tip; preserve the ref if evidence is inconclusive. Reject deletion if the tip changed since review, and read back the ref after an authorized deletion.
- **Check that recorded patches are present in a ref.** Reverse-apply each patch against that ref in a
  temporary worktree: `git apply -R --check <patch>`. A pass means the change is in. When neither
  direction applies, a later commit probably rewrote the same lines; inspect that commit before calling
  the change missing.
- **Read the ref you were asked about, not the checkout.** The tree on disk may belong to an older
  feature branch that predates the merged work, so `git log`, a directory listing, and every file read
  describe the wrong commit. Ask git for the named ref: `git log --oneline origin/main`, `git ls-tree -r
  --name-only origin/main -- <dir>`, `git show origin/main:<path>`. A directory present on local `main`
  and absent from `origin/main` is then a stale-discovery artefact — not a deletion you should report.
- **Branch from a verified base.** Inspect divergence and confirm the checked-out base before an authorized fast-forward; use `git merge --ff-only` rather than inferring safety from one count. Prefer an isolated worktree when appropriate.
- **A docs-only branch off main in a large (LFS/game) repo, while your own worktree sits on another
  branch:** don't switch the busy tree. Add a sparse worktree that checks out only the docs:
  `git worktree add --no-checkout -b <branch> <path> origin/main`, then in it
  `git sparse-checkout set --no-cone /agent-docs/ /AGENTS.md` and `git checkout`. It takes seconds
  and pulls no LFS content. Publish with an explicit `git push -u origin <branch>`. After the merge,
  `git worktree remove <path>` and `git branch -d <branch>` (local only; ask before deleting the remote).
- **A branch created from a remote base may track that base.** A bare push in upstream-tracking modes can target the base branch; the default `simple` mode rejects mismatched branch names. Always name the destination explicitly, such as `git push -u origin <branch>`.
  The same happens with `git worktree add <dir> <branch>` for a branch another agent created:
  its local config may track `origin/main`. Run `git status -sb` in the new worktree first; if the
  upstream is not `origin/<branch>`, push with `git push -u origin <branch>` to reset it. (Git's
  default `push.default=simple` refuses the mismatched push, so nothing lands on main, but the
  refusal is easy to miss in a quiet `-q` push.)
- **Preserve existing work when changing bases.** Commits remain on their old branch even if absent from the new base. Prefer a separate worktree and never reset a dirty checkout for convenience. A deleted branch’s commits may be recoverable from a retained reflog or object before expiration and garbage collection; recovery is not guaranteed.
- **Pushing a detached HEAD to a new remote branch needs the full ref:**
  `git push origin HEAD:refs/heads/<branch>`; `HEAD:<branch>` fails with "not a full refname" when the
  remote branch does not exist yet. Read back the remote ref after pushing; merge only with separate authorization.
- **Re-verify every line number cited in a planning/progress document after moving it to a different
  base commit.** A file's content on the new base is not guaranteed to match what was read on the old
  one — the same file can carry a different diff history (more parameters, more comments) between
  branches, shifting every citation. Re-grep and re-cite rather than carrying forward numbers gathered
  on a different commit.
- **Map a ledger of "pending" items onto shipped commits one commit at a time** with
  `git show --stat --oneline <sha>` per commit — on a single commit `--stat` names every file it
  touched, which is what turns "stage 3 completed" from a claim into a check.
- **Landing two dependent pieces of work as separate PRs (e.g. code first, then docs that
  reference that code): merge the dependency first, then recreate — don't rebase — the second
  branch from the now-updated target.** Create the second branch fresh off `origin/<target>`
  after the first PR merges, `git cherry-pick` only the commits that are actually the second
  piece of work (not the whole old branch, which still carries the first piece), and diff the
  recreated branch's tree against the old branch's tree (`git diff <old-branch> <new-branch>`)
  to prove the content is identical before pushing and opening the second PR. This avoids a
  combined, unreviewable PR and avoids a docs PR whose base silently reintroduces code the first
  PR already shipped.

- **Choosing the merge method for a PR (based on branch dependencies): default to a merge commit when
  the branch is stacked under another or its history is meant to be read.** Squashing the base branch
  leaves the stacked branch carrying the original commits, so retargeting it to the default branch
  conflicts or duplicates changes (the recreate-and-cherry-pick recipe above is the repair); a merge
  commit lets the stacked PR retarget cleanly. Squash also folds pure-rename commits into content
  edits, which weakens `git log --follow`/blame, and drops per-change messages a project may rely on.
  Squash only a small single-purpose branch. Recommend, do not merge until asked.
- **A stacked PR's base is the branch it was cut from, not the default branch.** Open it against that
  branch so the diff shows only its own commits, and say in the body that it is stacked. With no `gh`
  CLI, create it through the host API with a script file that reads the token via
  `git credential fill` (never printed) and prints the returned URL, base and head; that read-back is
  the proof it exists.

Bitbucket PR creation, mergeability checks, and merge-via-API: `references/bitbucket-pr-api.md`.

## Files

- `references/author-identity-rewrite.md` — approved, scoped history-aware identity rewrite and verification.
- `references/host-auth-error-strings.md` — authentication diagnostics and approved-store guidance.
- `references/bitbucket-pipeline-api.md` — pipeline API verification.
- The pipeline polling helper is not shipped.
