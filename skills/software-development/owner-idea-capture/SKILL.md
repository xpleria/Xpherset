---
classification: [ATTN-PUBLIC]
name: owner-idea-capture
description: Use when capturing owner feature ideas into a grouped doc.
version: 1.1.0
---

# Owner idea capture

## When to Use

The owner dictates feature ideas, one or more per message, and wants them recorded for later triage rather than built now. Also use it when the owner asks to regroup or update an existing ideas document.

Class of task: the owner dictates ideas one at a time. Each becomes an entry in one grouped exchange document. This is capture, not triage and not implementation. The owner decides what happens next.

## Procedure

1. **Find the project.** Use a configured channel mapping if available; otherwise use the active project or ask for its location. Read its instructions before writing.
2. **Place the document.** Verify the repository’s handoff and ignore rules before writing. Use its approved handoff location, or an approved private scratch directory if no tracked handoff index is configured.



3. **Per idea, research read-only.** Consult applicable requirements, decision records and backlog items, plus relevant code. Do not change code or authoritative documents during capture; verify cited sections before proposing wording.
4. **Write the entry** using `templates/idea-entry.md`, in this order:
   - Owner's words verbatim in a blockquote. Never paraphrase inside the quote.
   - "Reading taken": a numbered restatement of what the idea means, including the trigger, the scope, and any term the owner used loosely.
   - "Current state (read-only)": file path plus symbol for each relevant piece of code, and a verdict per piece.
   - "Relation to existing docs": applicable requirements, decisions and backlog items, with links.
   - "Suggested approach (for triage, not decided)": optional, short.
   - "Open questions": each with a recommendation. Put the question that most changes scope first.
   - "Status": one value from the vocabulary below.
5. **Group, do not list.** Put the idea under an existing group when it shares a topic or can be built with an existing idea. Create a new group only when nothing fits. When the owner's idea repeats an earlier one, strengthen the existing entry rather than adding a second.
6. **Update the header** each time: `Updated`, `Keywords`, `Sources` (the owner's message link or ID, plus each doc and code path read).
7. **Reply briefly**: name the group the idea went into, the reading that is least certain, and the open question that matters most. Do not restate the idea back and do not start implementing.

## Variant: "document it so it can be planned later" (projects with a horizon tier)

When the owner explicitly asks to document ideas for later roadmap planning and the project has
a tracked backlog tier, write tracked horizon items instead of a `.ref/` exchange doc:

1. When requested, split ideas into separate backlog items; otherwise group related ideas. Preserve links when moving existing entries.
2. For each idea, use the configured backlog path, status, and index; record the idea, affected decisions, and open questions as undecided.
3. Keep verification read-only; commit, merge, or push only under the project’s authorization policy.
4. Do not research or implement them now; say in the reply which existing rules each would change.
5. Before committing: check every relative link resolves, grep the new files for secrets, then
   commit with explicit paths (never `git add .`; other agents' untracked folders sit in the tree).
   Commit a roadmap update with a captured idea only when authorized and both changes belong to the same atomic scope.

## Variant: idea board thread (owner asks for one)

Agree board ordering and attribution and link underlying records. Use a configured messaging integration only if available and authorized; otherwise prepare a board draft without posting.

## Status vocabulary

- `idea`: captured, not triaged.
- `reading to confirm`: the reading depends on the owner's answer.
- `reading clear, behavior checked by source review only`: the reading is settled, but any visual or layout claim is unverified on a device.
- `investigation open`: feasibility remains unverified; name the next read-only step or scratch test.
- `triaged`: moved to a tracked doc, named there. Only the owner or the triage step sets this.
- `owner decision recorded`: the owner answered an open question or ruled on the behaviour. Record it as "Owner decision (<date>): <answer>" under the question it answers. The status stays this value until the code or docs are changed by a later, separately approved step.
- `defect reported` / `not reproduced` / `reproduced`: for a reported defect; record the actual reproduction method and limits separately. Bugs go in their own group ("Bugs reported by the owner"), never in an ideas group, because a bug entry is a defect to fix and an idea entry is a feature to triage.

## Pitfalls

- **Label every code claim as code reading.** A file-and-symbol read cannot confirm what a screen looks like. Say "code reading only, not rendered" for any layout, position, or timing claim. Never write "works" or "is wrong" about visuals from source alone.
- **Verify a section number before citing it.** Open the doc and read the heading that contains the sentence you are citing. A wrong section reference sends the owner to the wrong rule. Code comments that cite a section are hypotheses too: check the cited heading against the doc, and if the code and the doc disagree, record both numbers as a finding. If you have not opened the heading, write "section not verified" instead of a number.
- **Respect rejected edits.** Safely undo only the unauthorized change, preserve unrelated work, and stay within the approved write boundary.
- **Keep the owner's wording exact.** Paraphrase belongs in "Reading taken", never in the quote. The quote is the record the owner checks against later.
- **Respect the selected workflow’s write boundary.** During capture, write only to the approved scratch area; in the authorized roadmap variant, write only to approved backlog paths. Put suggested authoritative text in the entry, labelled not applied; do not change code or authoritative documents during capture.
- **A probe that edits the repo is an edit.** Keep probe scripts under the scratch folder, and make sure the probe's stop condition matches what is being tested (a probe that stops at the wrong state reproduces a different bug). Record the probe file name and its stop condition in the entry.
- **Do not implement during capture, even if the fix is small.** The owner triages ideas as a batch; a fix made early can conflict with a later idea in the same group. A trial edit counts as implementation: reproduce with a probe kept under the scratch folder, never with an edit to the repo. If an edit was made anyway, revert it with the patch tool (not `git checkout`, which can drop uncommitted work), compare staged and unstaged state against the pre-edit baseline to verify only the unauthorized change was removed, and say so in the reply before the owner has to ask.
- **Check timer-driven features against relevant timing and state-transition rules.** Cite relevant rules without inferring new requirements.
- **Capture is the boundary, not a standing licence to implement.** Capture ends when the owner says something must be built now. That is a different task: follow the project's implementation rules, not this skill. If the spec has a gap (an unanswered question, a cut-off sentence), stop and ask in chat. A clarification prompt that times out is not an answer: do not pick a default branch and build it silently, because a guessed rule is hard to see later. If a default is built anyway, say so in the reply, name each guessed branch, and offer to change it.
- **Check the selected write boundary before editing.** Use only the approved scratch area for capture or approved backlog paths for the roadmap variant; verify the resulting diff before replying.
- **A reported bug is not an idea, even when the owner calls it one.** Record it with the owner's words, the observed symptom, the expected behaviour, what was checked read-only or by a headless probe, and what the owner must supply next (build, device, a debug snapshot). A failed reproduction is recorded as `not reproduced`, with the probe's limits named, never as the owner being wrong. Do not patch game code during capture, even to test a theory.
- **Feasibility requests are investigations, not ideas to settle.** When the owner asks whether something is possible (e.g. a load-time split, a renderer change), write the status as `investigation open`, name the next read-only step or scratch test, and never claim feasibility from docs or code reading alone.
- **Mark device-cause guesses as unverified.** A cause for a symptom seen only on a phone or browser stays "cause unverified" until a repro or snapshot confirms it.
- **Record conflicts with ADRs or persistence/architecture docs as a decision needed.** Name the doc and the sentence that conflicts; do not propose revising the ADR in the entry.
- **Expect the owner to correct readings mid-stream.** Update the entry in place: change the reading, drop the stale open question, and keep the status honest. Do not append a "correction" paragraph under the old text. When the owner answers an open question, mark that question resolved in the same entry with the owner’s answer and the date, and keep the question text so the record reads in order.
