---
classification: [ATTN-PUBLIC]
name: git-remote-setup-migration
description: "Use when joining a remote with commits or migrating hosts."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [git, remote, migration, hosting]
---

# Joining a remote with commits and migrating a repository to another host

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
