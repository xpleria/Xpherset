# Design-set review cycles: worked detail

classification: [ATTN-PUBLIC]

Depth for the design-set sections of `SKILL.md`. Read when adjudicating an owner's rulings on a design
set, or when writing a brief that hands a question to an external reviewer.

## Fictional review tier layout

For example, a design set can use these prefixes as navigation hints. Explicit status and governing decisions override the filename:

| Prefix | Tier | Status it asserts |
| --- | --- | --- |
| `current/` | measured state of the existing system | fact, with scope notes |
| `1xx` | target vision | destination, explicitly not requirements |
| `2xx` | **decisions — the authority** | agreed; each records what it rules out |
| `2xx`-proposed | ratified-as-proposal | **not agreed yet** |
| `2xx`-blockers | what stops the next phase | cleared → closed record |
| `2xx`-scope | one phase's requirements and acceptance criteria | draft, awaiting approval |
| `3xx` | architecture proposals | suggestions; mark superseded sections at top |
| `4xx` | open questions, held-open items, deferred | open, with the event that would reopen each |

Use prefixes for navigation, but consult the actual status and decision authority before treating a document as approved.

## The omissions audit that catches what decision-by-decision review misses

After the owner rules, offer a read-only comparison: what they supplied versus what you held, skipping
positions that were simply replaced, listing only outstanding ones.

The highest-value catch is **the owner's own principle or their own diagram being left unrecorded**
while every numbered answer landed correctly. Numbered items are easy to track; a principle stated in
prose at the end of their message is easy to miss because it does not arrive as a numbered answer. When
a decision's real content is one sentence the owner offered as *the* central idea, that sentence
deserves its own decision entry, not a footnote inside another.

Record omitted principles and diagrams explicitly, and reconcile superseded versions.

## Labels for a reviewer-facing brief

**A brief going to a reviewer who has no session context must be self-contained.** Re-establish every
fact inside the brief with its own command and output, rather than citing the decisions file or an
earlier brief by name — a cross-reference is a dead end for a new reader, and one unfound citation
makes them distrust the claims that *are* checkable. The supporting docs remain the record; the brief
carries its own evidence. Say which project/repo a command was run in when it is not obvious.

Label every claim by how it was established:

- **[V]** verified by command — include the command and its output
- **[D]** taken from a decision or document — cite the file
- **[I]** inference — yours, open to challenge

Keep the three visually distinct and never let [I] drift into [V] prose. The [I] tier is what lets the
brief be useful rather than merely authoritative: a reviewer who disagrees with an inference can
discard it without discarding the verified evidence underneath.

Put a short **load-bearing-facts table** near the top so the reviewer can see which claims the
conclusion actually rests on, and say which single fact is most decisive for judging feasibility.

## Finding that a proposal extends an existing seam

Inspect consumers as well as declarations. For example, fictional CSV and PDF exporters may share input while differing in transformations. Shared input is evidence to investigate, not proof of an existing abstraction; describe what the code actually shows.

## What to hand over when the reviewer asks to *see* the model

When a reviewer needs to see the model, provide contrasting worked examples in the real syntax:

- Two or more instances of the proposed format, written out in full and runnable-shaped.
- **Deliberately different in kind, not just in value.** If the two examples are the same shape with
  different numbers, they prove nothing about whether a schema is a schema.
- Each field annotated with its layer and which party authors it.
- An explicit list of what the schema **deliberately omits**, each with the reason.
- The open questions you want judged, separated from the parts you consider settled.

**Verify format claims across the relevant workspace.** Check actual usage and prefer formats with suitable validation where supported.

## Filing an owner-supplied normative spec without editing it

An owner may hand over a long, finished specification document — a model, a standard, a written
proposal — and ask only that it be filed. This is a distinct artefact from a brief to adjudicate:
**there is no verdict to return**, and the temptation is to start fixing it.

**Store the source verbatim, byte for byte, in its own file.** It is the owner's text, and every later
claim about what it says must be checkable against exactly what they wrote. Corrections, conflicts and
annotations go in **sibling documents**, never by editing the source — otherwise the reference copy and
the quoted copy drift apart, and there is no longer any way to check a claim against the original.

Two companions earn their place immediately:

- **`README.md`** — what the document is, which companion documents exist, and **what is not yet
  written**. A folder that names three documents and contains one is worse than one that names one,
  because it advertises work that does not exist.
- **`conflicts-with-existing-decisions.md`** — the analysis that would otherwise be done by editing.

### The distinction that makes the conflict document's scope obvious

State the two scopes side by side at the top and most conflicts become obvious rather than
embarrassing. A **general model** document asks *what a world/system consists of in the abstract*; a
project's decisions ask *how this project builds one*. **The conflicts are conflicts with the
project's decisions, never with the model** — the model is not wrong, the project's vocabulary may
simply predate it. Without that sentence the document reads as an accusation.

### Structure the conflict document so the reader can act

1. **What the model confirms — no action needed.** A table mapping its statements to existing
   decision IDs. This is usually most of the document, and without it the reader assumes every clause
   is a challenge.
2. **The real conflicts**, each as: what the model says (quoted, with section), what the decision says
   (quoted, with decision ID), why they are genuinely incompatible, and what it would take to resolve.
3. **What is NOT in conflict.** Pairs that look contradictory and are not — different referents,
   one a subset of the other. This section prevents the next reader re-raising settled non-issues.
4. **Proposals and decisions directly affected**, with the action each needs (withdraw / rewrite /
   no action). A conflict with no named action leaves the reader to guess.

### Two recurring conflict shapes worth checking for explicitly

- **One word meaning two things across the documents.** When the model defines a core term
  differently from the decision file, the conflict is not in any single clause — it is in the
  vocabulary, and it invalidates pending proposals that use the old sense. Say so, and check which
  unapproved proposals are affected rather than only which decisions are.
- **A mandatory requirement in the model against a deliberately-deferred question in the decisions.**
  This is not a contradiction the model wins by asserting itself: the deferral may have been
  deliberate and the real finding is that **it can no longer be deferred indefinitely**. Frame it as
  the deferral now needing an answer, not as the model overruling the owner.

**Mark inference as inference, and do not let it read as a resolution.** When the model appears to
answer a question the project holds open, say what in the model implies the answer, then say plainly
that the model itself defers that mechanism to another document — so it is a **candidate answer to
test**, not a resolution. Overstating a derived finding here is the one failure mode this document has;
the whole value of it is that the owner can discard your inference and keep the conflict analysis.

### Three-document separation: Model / Pipeline / Architecture
Moved to skill `agent-docs-layout-convention`: read `references/reference-docs-structure.md` there when splitting a specification into Model / Pipeline / Architecture.

### Terminology mapping as a formal deliverable

When adopting an external model that redefines core terms, create a dedicated mapping document:

- Map every old term to its new equivalent with evidence
- Record every evidenced ambiguity, or explicitly state that none was found
- State **no architecture changes** — identical implementation, corrected meaning
- Link from glossary, conflict doc, and any affected proposals

This prevents the vocabulary confusion that silently invalidates pending proposals.

### Expert reference vs project docs: two folders, one source
Moved to skill `agent-docs-layout-convention`: read `references/reference-docs-structure.md` there when filing an owner-supplied spec in `agent-docs/` and its adapted version in `docs/`.

### Do not write the companion documents

If the owner named one document, they supplied one document. The recommended decomposition into a model,
a pipeline and an architecture is worth **recording as a proposed structure** in the README, with the
unwritten ones marked as not yet written — not filling them with invented sections. Report actual file state; stage or commit only if authorized.

When verification contradicts something already recorded:

- Record the correction as a correction, citing the command that disproved it.
- State plainly whether it changes the decision or only its supporting evidence.
- List every document that repeated the wrong claim, since one grep collapses all of them and the
  others will still read as confirmed until swept.
- Do not silently edit the sentence that other documents cite.

## Rewriting your own in-session document: patch sections, not the file

Prefer targeted `patch` over full-file overwrite for substantial rewrites of anything you authored
this session — a document *or* a code file. Unrelated parts stay byte-identical, which matters when
other decisions cite them, and it avoids the whole-file guard and its workarounds entirely.

**Verify structure after any batch of section patches.** A patch whose anchor ends at a heading can
swallow the following heading and merge two sections; the document reads as fine and the numbering is
wrong. Grep the heading list (`grep -n "^## "`) after the batch and compare it against what you
intended — a duplicated or missing section is invisible in the prose.

**When a whole-file write is refused as stale**, do not bypass the safeguard by deleting, copying over or restoring the destination. Re-read and reconcile the current file, use a targeted patch, or stop for clarification. Preserve repository line endings and concurrent changes.

If a section list is cited elsewhere, verify the folder index afterwards.

Worked example and the label conventions for a reviewer-facing brief: `references/design-set-review-cycles.md`.

