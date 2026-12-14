---
classification: [ATTN-PUBLIC]
name: git-ci-verification
description: "Use when verifying CI after a push (Bitbucket/GitHub)."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [git, ci, bitbucket, github-actions, pipelines]
---

# Verify CI after a push

## When to use

- After a push to a CI-wired branch, to confirm the pipeline or workflow for that commit passed.
- Before a push, to read what the pipeline will actually deploy.

## Hard rules

- Verify CI by head sha and workflow, not "latest run".

## Pitfalls index

- Tell the user a push triggers a pipeline, or that none exists: read `references/push-and-ci-verification.md` before your report on a push to a CI-wired branch.
- Read the branch's pipeline config before pushing: read `references/push-and-ci-verification.md` before pushing to a branch that may deploy.
- Bitbucket pipeline specifics (anchors, default vs branch pipelines): read `references/push-and-ci-verification.md` when editing or reading `bitbucket-pipelines.yml`.
- Verify Bitbucket CI via the API: read `references/push-and-ci-verification.md` and `references/bitbucket-pipeline-api.md` after pushing to Bitbucket.
- Verify GitHub Actions CI by head sha and workflow: read `references/push-and-ci-verification.md` after pushing to GitHub.
- Pipeline steps are isolated containers: read `references/push-and-ci-verification.md` when a step lacks a tool another step installed.

## References

- `references/push-and-ci-verification.md`: pipeline triggers, config reading, Bitbucket and GitHub Actions verification. Read before and after a push to a CI-wired branch.
- `references/bitbucket-pipeline-api.md` — the pipeline endpoints, field names, state transitions and
  the request shapes that fail, plus how to read a failing step's log. Read before calling the
  Bitbucket pipelines API.
- The pipeline polling helper is not shipped.

For committing and read-back of the pushed ref, load skill `git-push-and-verify`.
