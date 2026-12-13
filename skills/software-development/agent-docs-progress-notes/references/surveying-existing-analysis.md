# Surveying an existing agent-docs corpus

classification: [ATTN-PUBLIC]

Two situations this covers: a user asks what documentation already exists on a topic,
and a user points at a collaboration surface another agent left in the tree.

## Answering "what's in agent-docs, and is any of it real yet?"

A survey locates existing analysis on a topic and checks its current implementation status. Report each folder’s conclusions and whether its work has been implemented, not just a file listing.

1. **Enumerate the folders** (`search_files` for `*.md`, then a name filter for the
   topic) — a topic's analysis is often split across sibling folders with overlapping
   scope, and the relationship between them is stated only inside them.
2. **Read each `README.md` first.** It carries the scope line, the baseline commit, and
   the folder's own statement of its relationship to its siblings ("broader and not
   superseded", "this folder does that verification"). Two folders answering the same
   question at different depth is the normal case, and the README is the only place
   that says which wins.
3. **Read the defect/findings table, not the prose.** These documents end in a numbered
   table — one ID per row: finding, evidence, the rule it violates. That table is the
   report you owe the user, and its IDs are what let them trace a claim back.
4. **Cross-check implementation status before reporting anything as current.** Grep for
   the *identifiers the spec names* — the constant, the class, the helper signature —
   and read the one function the plan says to change. An analysis folder records a past
   tree; quoting it as the present state is the failure mode this step prevents. Report
   each folder as **analysis / partly implemented / implemented**, with the grep that
   settles it.

**Keep each source document's own finding IDs or section numbers.** An ID is the only handle the
user has for arguing with a claim or assigning it; a paraphrased bullet strips it. One
list per folder, headed by the folder — a merged list hides that two folders disagree.

**Say when a folder's baseline has been overtaken.** Analysis names a commit; the tree
has usually moved. That does not make the document wrong, but its numbers are *of that
commit*, and the user is entitled to know before relying on them.

## Finding where a concurrent agent left a surface for you

When a user says another agent works in the same tree and points at a collaboration
affordance — an inbox, a review file, a place they can write — do not go looking
through chat history for a link. Search the working tree first:
`git status --short agent-docs/` names every untracked and modified file another author
has added, and the affordance is almost always one of them, created minutes ago.

Then read the file before describing it: report its actual required shape (what fields a
note must carry), whether anything has been written in it yet, and whether it is tracked
in git. A collaboration file that is still **untracked** is invisible to a clone — say
so, because it is the thing most likely to be lost.

Start the search in the repository. Broaden it only when relevant evidence is elsewhere and accessible; use an available session index if needed to find another agent’s account.

Report the ownership fact when it is not obvious: if the file sits in a folder owned by a
*different* role than the agent that wrote it, say so plainly rather than presenting it
as a shared surface.