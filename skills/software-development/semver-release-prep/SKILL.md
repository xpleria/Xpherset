---
classification: [ATTN-PUBLIC]
name: semver-release-prep
description: Use when preparing a semver release branch. No tag, no push.
---

# Semver release prep (npm workspaces)

The release owner handles tagging and pushing; prepare the branch only.

## Procedure
1. Read the repository release instructions and Git guidance first. Create a dedicated worktree and branch (`git worktree add -b chore/release-X.Y.Z <dir> <base>`), then `npm install` in it.
2. Bump: `sed` the old version in every workspace package.json (root + apps + packages) together; run `npm install` to refresh package-lock.json; check `git diff package-lock.json` shows versions only. Grep `version` in app source (e.g. /health) to see whether anything reports a version; if not, add nothing.
3. CHANGELOG.md (Keep a Changelog; one `X.Y.Z - unreleased` section, date set at tagging). Draft from requirements, decision records and git log, grouped by player/user-facing feature, plus a short "Under the hood". Plain short lines, no marketing.
4. Fact-check every changelog claim against code and configuration, citing evidence. Delegate independent read-only review where available; report unconfirmed claims.
5. README: check commands against root package.json scripts, linked files exist (`[ -f ]` loop), CI jobs against the actual CI configuration. Fix stale doc lines you pass (e.g. CI job list) in the same docs commit.
6. If the repository maintains release guidance, update its versioning and tagging policy there within the authorized scope.
7. Verify from clean builds per the repository instructions (typecheck, lint, check scripts, test, build). Commit one concern per commit (version / changelog / docs). Report SHAs, files, verification lines, unconfirmed claims.

## Pitfalls
- If verification exceeds the configured foreground timeout, use a supported background job or run the checks separately.
- Use a targeted patch or obtain a full read before replacing a file; never delete it to work around an overwrite guard.
- Do not claim in the changelog what only the requirements doc promises; claim what a test or code path shows.
