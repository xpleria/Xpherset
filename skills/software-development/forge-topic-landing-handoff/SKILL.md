---
classification: [ATTN-PUBLIC]
name: forge-topic-landing-handoff
description: "Use when landing, tracking or handing off a forge topic."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, forge, handoff, worktree, dirty-tree, agent-docs]
    related_skills: [docs-hub-alignment-migration, orchestrated-handoff-completion, git-push-and-verify]
---

# Forge topic: tracking, landing and handoff

Tracking the owner's uncommitted work as a forge topic in a dirty tree, landing that code with its topic, and starting completion or handing the topic off.

## When to Use

- The owner has uncommitted code in the main tree and wants it documented as a forge topic (no edits to the main tree).
- The owner wants the PR to carry the code together with its forge topic.
- The analysis PR merged and the owner asks to complete the work, or asks for a handoff page.

## Tracking the owner's uncommitted work as a forge topic (dirty tree)

- After the docs PR merges: `git pull --ff-only` in the main tree (safe when the owner's changes touch no
  docs file; prove it with the `status --short | sort | md5sum` before/after), then `git worktree remove` the
  old docs worktree, delete its merged branch, and cut the topic branch in a NEW worktree from the merged tip.
  Topic files never go in the main tree.
- Phase order: (1) a read-only reverse-engineering run (real diff with `--ignore-space-at-eol`, per-hunk intent,
  half-done parts, references to deleted symbols by grep including dynamically built class names, `php -l`,
  read-only live read-back per file if it can be done without printing credentials); (2) one writer creates the
  topic (index, analysis, progress with weighted component scores, ordered remaining work with a definition of
  done each, owner questions with context/options/recommendation, pending `docs/` updates); (3) push the branch
  only (no PR unless asked); (4) a correctness audit split into parallel read-only runs by scope (add path,
  edit/list/model/views, deletions plus deploy order), each writing one scratch report; (5) one writer folds
  every finding into the topic as an audit page plus blockers and remaining-work steps.
- Headline audit findings are leads: read the cited lines yourself before they enter the topic. A claimed
  'call to an undefined method' sat inside a block comment (`/* ... */` spanning the calls) and HEAD had the same
  comment; the earlier run had scored it as a live defect. Check comment context and HEAD before calling code
  live, and fix such an error in a 'Corrections' section with the score recomputed, not silently.
- Findings that are not caused by the change set (present in `HEAD`) get their own group so the owner can tell
  regressions from inherited debt. Strict comparisons against database values (`!==` with mysqli strings) are
  'unverified' until the driver's type behaviour is observed.
- Deploy-order advice from an audit: additive files first (DTOs, then model, handlers, views), deletions last;
  when FTP cannot delete, state that the server copies of removed files stay and who removes them.
- Weighted scores are estimates: say so on the page and show the reasoning per component.
- Close verification gaps before the owner relies on them: repeat the read-only live read-back per file (server
  vs working copy vs `git show HEAD:`; for deleted files list the server folder), and settle audit assumptions
  with it. A read-back can overturn an audit (deleted models assumed present on the server were absent) and can
  show the change is already live, which turns a code defect into a production defect that needs a redeploy.
  Build the FTP config with a helper script file that never prints, delete it afterwards, and say what the
  runs could not settle (PHP version, driver int/string behaviour) as 'to verify'.

## Landing the owner's uncommitted code together with its forge topic

When the owner wants the PR to carry the code (docs about unmerged code make no sense):

1. Finish topic writers first; remove the clean topic worktree (a branch checked out in a worktree cannot be
   switched to in the main tree), then `git switch <topic branch>` in the main tree. The owner's uncommitted
   files carry over because the branch differs from `main` only in docs; prove it with the status md5.
2. Commit the code by concern with explicit `git add -- <paths>` (DTOs and model; handlers; views; deletions
   last), each message saying what and why. Read `git diff --cached --stat` before each commit: a large stat
   is either a real rewrite (compare line counts at HEAD and now, and `--ignore-space-at-eol`) or line-ending
   noise; commit only after telling which.
3. Do not fix known defects in that PR unless asked; list them in the PR body as tracked in the topic, state
   the live-deployment finding, and ask for a merge commit.
4. Then a docs-only pass in the same branch: reword the topic from 'uncommitted working copy' to 'committed in
   the PR' (name the shas, mark the commit step done, keep the topic `forge: active` while remaining work
   exists), and update every `docs/` fact the code made false (removed models, return conventions, handler
   behaviour), stating deployed state only as far as the read-back showed.
5. Asked whether to finish the topic in the same branch: recommend merging first when the code is already live,
   the remaining steps wait on owner decisions, or the diff is already large; continue in the same topic folder
   on a fresh branch cut from the merged `main`, one concern per commit.

## Starting completion and handing off a forge topic

After the analysis PR merges and the owner asks to complete the work:

1. Cut the completion branch from the merged `main` (fetch and `--ff-only` first; delete the merged
   branch). Reword the topic in the same step, not later: Goal becomes 'complete, deploy and close',
   Scope drops 'out: code edits', Status says completion started with no step committed yet, and any
   step text that says 'this topic does not edit code' or 'the owner commits the working copy' is
   corrected. Keep `forge: active`; commit and push that docs change alone.
2. A handoff request means one more page in the topic folder (`NN-handoff.md`, linked from the topic
   index map and reading guide), written by the orchestrator from what the session learned, with:
   read order; state at handoff (what is merged, what is live on the server per the last read-back,
   what has never been run); the proposed order as batches (no-decision work first; owner-gated steps
   next, each tied to its open question; local verification; deploy only on the owner's go-ahead per
   batch in additive-first order with a read-back per file; docs update and acceptance last); which
   steps edit the same file (one writer, one concern per commit); rules for every agent (secrets,
   FTP read-back procedure, line endings, commit hygiene, tooling denials seen); traps found so far
   (audit claims that a re-read overturned, dead code inside comments); definition of done for the
   topic. Cite line numbers with the commit they were read at and tell the next agent to re-read after
   any edit.
3. Run the structural checkers, commit, push, read the remote hash back. No PR while the branch holds
   docs only.

## Hard rules

- Topic files never go in the main tree: use a separate worktree, and never stage, stash, restore or switch there.
- Prove the main tree is untouched with the `git status --short | sort | md5sum` before and after.
- Commit by concern with explicit `git add -- <paths>`: a large diff stat is either a real rewrite or line-ending noise, and you must say which.
- Do not fix known defects in the landing PR unless asked: list them in the PR body as tracked in the topic.
- Headline audit findings are leads: read the cited lines yourself before they enter the topic.

## Related skills

- For orchestrated multi-step project work and handoffs through subagents, load skill `orchestrated-handoff-completion`.
- For the migration or re-alignment this work usually follows, load skill `docs-hub-alignment-migration`.
- For pushing, PRs and the author-identity check, load skill `git-push-and-verify`.
