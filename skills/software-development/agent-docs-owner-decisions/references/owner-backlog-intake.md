# Owner backlog intake into horizon

classification: [ATTN-PUBLIC]

Use this when the owner supplies future work for the horizon or rules on items already parked there.

## Intake procedure

1. Read the horizon index and every topic index first. Map each item to an existing topic;
   create a new topic only for a related cluster with no existing home.
   Group items the owner would build together, and cross-link existing items rather than
   duplicating them.
2. Partition the topics across parallel subagents with **disjoint file ownership**. The
   orchestrator alone edits the top-level horizon index. Each agent reports the exact row text
   for its topic, and the orchestrator applies all the rows at the end in one edit.
3. Each entry has:
   - the owner's words verbatim;
   - the current state, verified **read-only** in the code with file:line;
   - related rules and decision references;
   - dependencies;
   - open owner questions;
   - `Status: not started, not authorised for implementation`.
4. Owner-directed rule changes are **amendments awaiting wording approval**. Draft the wording
   in the horizon item, list the code and test impact, and never edit the rules authority.
5. Flag conflicts with the rules or with decisions as owner questions, and do not resolve them.
   Distinguish presentation from underlying state before calling something a rules conflict.
6. When asked to consolidate backlog entries, compare dependencies and related work, explain the proposed grouping, and note which changes can ship independently.
7. Collect the cross-topic follow-ups that an agent could not edit (another topic's stale
   claim, a stale code comment) and either apply them or report them. Grep before acting on
   one: subagents flag false positives from keyword matches.
8. Report by owner item number:
   - where each item went (topic + ID), with a plain-language gloss, answer options and recommendation;
   - the conflicts needing a ruling;
   - any unconfirmed suspicion (labelled unverified, with the test that would settle it);
   - the commit question.

## Recording later rulings

- Quote each ruling in the item it settles, close the answered questions, and remove the
  blockers. Keep only the genuine remaining questions.
- If a ruling corrects, defers, or removes a concept, update the item and all dependent wording and links. Preserve approval and implementation as separate states. Re-read scripted edits and rerun link checks.

## Stage approval vs topic closure

The owner approving a stage does not close the forge topic. Closure needs explicit owner
acceptance of the whole topic. Report which acceptance items have no recorded outcome rather
than closing early.

## Closing an accepted forge topic

This is one delegable unit; the subagent may commit and push it when the owner says so. The
steps:

1. Read the lifecycle in `AGENTS.md` and `agent-docs/README.md`; it wins over this list.
2. Inventory every fact, lesson and open item in the topic files: plan, progress, open
   questions, defects and playbook.
3. **Facts:** grep `docs/` first and add only the durable facts that are missing, such as
   a method or a policy. Never copy progress logs or test totals.
4. **Lessons:** grep lore and weave in only the missing ones.
5. **Open items:** every one goes to a horizon topic with an ID. Typical homes:
   - flaky tests and scenario decisions go to test coverage;
   - device checks go to UI and device checks;
   - stale code comments and modularity go to code hygiene;
   - stale decision reasoning goes to documentation coverage.
   Report any placement that was a judgement call, so the owner can move it.
6. For tracked files, prefer path-scoped `git rm` when removal is authorized; follow the current environment’s approval rules for destructive operations.
7. Record the acceptance (date, thread, message ID and quote) in the forge index and the lore
   index sign-off.
8. Grep the whole repo for the folder name and retarget or remove every link.
9. Run a relative-link check over all of `agent-docs/` and `docs/`; it must report 0 broken.
10. Commit, push, and check `git status -sb` against origin.

The orchestrator then runs `git fetch` and confirms HEAD equals origin, and that the folder
and every grep hit for it are gone. Only then does it report the destination of each open
item by ID with a gloss.
