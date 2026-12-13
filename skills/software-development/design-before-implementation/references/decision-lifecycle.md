# Decision lifecycle

classification: [ATTN-PUBLIC]

How a design set moves between proposals, proposed decisions, and decisions — and how the owner's
answers get converted into recorded authority without over-reading them.

## The three states, and why they need separate files

| State | Who says so | Lives in | Citable as authority |
| --- | --- | --- | --- |
| Proposal | The agent | `3xx` | No |
| **Proposed decision** | The agent, ratified by the owner *as a proposal* | `2xx` (separate file) | No |
| **Decision** | The owner, explicitly | `200` | **Yes** |

Proposed decisions retain useful reasoning without being mistaken for approved decisions.

Give the middle state its own file, prefix it to sort next to the decisions log, and add a rule to
`200` saying a proposed decision is not a decision. Each entry notes what it **becomes** on approval,
so the numbering transition is mechanical rather than a re-derivation.

## Converting a block of answers into decisions

Owners often answer a batch of items together, with per-item confidence. Handling:

1. **One decision entry per approved item.** Each keeps the owner's wording for the substance,
   including qualifications the owner added that your proposal did not contain. An added constraint is
   the most valuable part of the approval — it is a decision you would not have made.
2. **Carry the confidence through.** Preserve confidence, conditions, and revisit criteria explicitly attached to the actual approval. Confidence that appears only in chat is lost
   the moment the chat ends.
3. **Record what the decision supersedes.** Approving a replacement direction may close an
   earlier decision that had hedged both ways. The hedge dies; the entry that replaces it must say so
   or the hedge gets cited.
4. **Keep the proposals.** The proposal entry is the reasoning behind the decision. Mark it approved,
   point it at the new D-number, and correct any "if approved becomes" line that predicted the wrong
   number — a stale predicted number is a trap for the next session.
5. **Sweep the whole set.** The recommendation document, the questions list, the README status table
   and any owner-facing summary all carry status claims about the same items.

### Approval is not transitive

Approving two of six items approves those two. An item the approved ones *imply* is still unapproved,
even when the implication is obvious and uncontested. Record it as **implied by D-0NN, pending formal
approval** and say why it was not counted. Inference here is the exact failure the whole skill guards
against, and "it was obviously implied" is the reasoning that produces it.

## The blocker-only document

When an open-questions list has grown long, the owner's attention goes to the few items that actually
stop progress. Write them into their own file, one section each, with four things per blocker:

- **what the decision is** — in plain terms, not the proposal's number;
- **what it is *for*** — the problem it solves, and what depends on it;
- **what it blocks** — the concrete downstream work that cannot start;
- **the options**, with a recommendation where one is defensible.

Then say what is **not** on the list and why: items held open by explicit direction, items merely
deferred, and independent items belonging to another folder. Without that section, every later
session re-raises held-open questions as if they were blockers.

Two things to get right:

- **Do not manufacture the number.** If a blocker is a magnitude with no derivable answer, say so and
  offer a value explicitly labelled a guess with reasoning attached. A number presented as derived is
  worse than no number, because it stops the owner thinking about it.
- **Close the file, do not delete it.** Once answered, rewrite each section from "proposal and
  options" to "decision and why", retitle the file CLEARED, and add a short "still open" section for
  what the answers did *not* settle. Someone asking "why this option?" months later gets the reasoning
  without re-deriving it.

## Questions the owner may hold open on purpose

When an owner says certain architectural questions must stay unresolved until an implementation
demonstrates what is actually required, that is a **deliberate** state, not an omission:

- give it its own section headed as held open, so it is never read as a gap;
- state the reasoning that makes holding it open correct, and the cost of holding it (the first
  implementation may need revisiting);
- name the event that resolves it.

Say the cost out loud. The reasoning for holding questions open is sound and the cost is real; both
belong in the record.

## Recording a principle in the owner's words

When the owner names a principle as the thing worth carrying forward, record their sentence verbatim
and give it a decision entry. Then add the one thing they did not say that makes it operational —
such as how to apply the agreed design criteria. Mark the addition as the agent's, because it is.

A principle recorded only as prose between two decisions is one a later session must re-infer. A
principle with its own entry is one it can cite.