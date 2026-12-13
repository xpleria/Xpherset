---
classification: [ATTN-PUBLIC]
name: design-decision-intake
description: "Use when turning owner design input into decisions."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [design, decisions, owner, forge, research, verification, game-design, agent-docs]
    related_skills: [agent-docs-progress-notes, owner-idea-capture, derived-spec-documentation]
---

# Design decision intake

Turn an owner's design material (a saved AI-chat conversation, voice notes, idea dumps) into
confirmed decisions recorded in a forge topic, with any historical/real-world claims verified, and
only confirmed items woven into `docs/` at close-out. The owner's material is input, not authority.

## When to Use

- The owner hands over design material and asks how to document or settle it.
- A forge topic is collecting design decisions in rounds, or the owner asks for research that
  feeds a design choice (history, setting, real-world systems).
- Not for dictated feature ideas to park for triage (`owner-idea-capture`).

## Procedure

1. **Open a forge topic** on its own branch (`forge/<slug>`): index (with the commencement
   sign-off), progress file, active-lore file as soon as the first lesson appears. Keep the raw
   material and scratch reports in git-ignored `.ref/<slug>/`.
2. **Make a speaker-labelled transcript** using explicit speaker metadata to attribute each turn; mark unknown speakers rather than guessing.
3. **Fan out two read-only extraction runs** in parallel (brief shapes: `references/research-briefs.md`):
   - design statements classed OD (owner decided) / OA (AI proposal owner explicitly agreed to,
     with quote) / OPEN / SUP (superseded, with the superseding turn);
   - factual claims (history, geography…) with the sources the AI named and AI-flagged uncertainty.
4. **Check the reports yourself** against the transcript: spot-check the quotes behind every OD/OA
   and reclassify misattributions. Store reports under the topic using the repository’s naming conventions and record what was checked.
5. **Verify load-bearing claims** against opened sources, including the exact event and date claimed.
6. **Ask in rounds.** Each round: what the owner already decided (to confirm wholesale), then
   numbered open questions with options and recommendations. Confirm batch recommendations and explicit exceptions; record the owner’s terms.
7. **Record each round** in the topic decision log: round heading, sign-off message reference, a
   table `ID | question | decision | destination` (ground truth / requirements / decision / horizon),
   link amended rows to replacement decisions using project IDs. Record only owner additions explicitly stated as decisions. Update progress and commit or push only when authorized.
8. **Owner research requests** (new topics raised mid-round) go out as background runs at once;
   file each report under the topic using repository naming conventions and bring its consequences into the next round,
   including any that change an earlier decision.
9. **Publish verified facts** to the canonical fact tier according to project policy. Draft in an ignored area, verify sources and labels, and use a separate worktree when appropriate. For corrections, require unique matches and report unmatched edits.
10. **Review the whole design:** examine early, mid, and late experience, core loops, contradictions, gaps and readiness.
11. **Delegated rounds:** batch decisions by dependencies and research readiness; record rationale and pending owner review.
12. **Close-out** when every round is accepted: requirements drafted by runs (with one owning page
   per topic), decisions register, lore by subject, horizon, chronicle, a full requirement-by-
   requirement audit against the decisions, delete topic, one merge. Full order, the audit
   procedure and the renumbering step: `references/closeout.md`.

## Research and decision rules

- Agree the evidence and approximation standard; label uncertain or indirect evidence.
- **Questions research cannot settle go back to the owner as design choices**, one block each:
  context (what is and is not documented), options framed as documented vs plausible vs excluded,
  recommendation. Separately list the open points you can settle yourself, so the owner sees only real
  decisions.
- Do not infer approval from a skipped question unless explicit delegation policy permits it.
- Game mechanics (escalation ladders, unlocks by achievement, scores) are design: never send them
  for historical verification, never cite them as history.
- Apply progression gates only where approved, reviewing each feature separately.
- Use the project's glossary names in all prose (e.g. a city's current official name); keep other
  forms only inside verbatim quotes, source titles and URLs, and tell every research run so.
- Nothing enters `docs/` until confirmed; proposals stay in the forge topic.
- Publish verified facts to the canonical fact tier as project policy allows; label evidence, cite sources, and distinguish facts from design recommendations.
- **Coordinate worktrees.** Do not switch a checkout agents are reading. If a target branch is already checked out, coordinate use of its existing checkout or use an integration branch and the approved merge process.
- **Game-design research (how other games solve a problem) is not ground truth**: file it in the
  forge topic and cite it from decisions; only setting facts go to the canonical fact tier.
- **Answer direct questions plainly first**, then explain the resulting design implications.
- **Flag consequential trade-offs.** Ask with a recommendation; a timed-out recommendation remains pending review, never an owner decision.
- **Delegated rounds** must record rationale and remain visibly pending owner review.
- Check historical terms against intended roles and honor agreed representation rules.

## Pitfalls

- **A general "sounds good" after a multi-part AI answer confirms only what the owner responded
  to.** List the parts and ask.
- **Voice transcripts split one owner thought across turns.** Read consecutive owner turns together
  before classifying.
- **AI-chat history drifts** (dates, periods); treat every claim as a lead until a source you opened
  supports it. "Not found" means unsupported, not false.
- **Research runs over-count "opened" sources.** Require EXCERPT ONLY labels; any design-critical
  entry resting on excerpts stays "to verify" until re-read.
- **Check dated evidence.** Classify it relative to the project’s stated time window and mark uncertain dates explicitly.
- **Research runs leave scratch downloads in the working directory**. Check after
  each batch and move useful source texts into `.ref/<slug>/sources/` for later verification; tell
  every brief to save source copies there and nowhere else.
- **Full source texts overturn excerpt-based ground truth.** When a full text is available
  locally, re-check cited pages and dates of facts first taken from excerpts; fix the ground-truth
  sentence in place rather than adding a second, contradicting fact.
- **When the owner splits work between agents** across topics, commence
  both: put the other agent's topic on its own `forge/<slug>` branch as a stub (index, progress
  naming who works it and what it depends on), move its horizon item in, fix chronicle links to
  the old horizon path, push, and leave the branch for that agent; work yours on another branch.
- **Separate defects from polish ideas.** Route reproducible defects for authorized remediation; record polish ideas in the backlog without treating them as approved changes.
- **A bare "go ahead" after a report with several possible next steps is ambiguous.** Ask once
  with the candidate next steps as choices (recommended first) instead of guessing.
- **Drafters downgrade labels when only one source was opened** and drop facts the report marked as
  the researcher's inference; accept both. Check any contested wording they flag against the local
  source text before committing.
- **Bulk renames in reports:** replace only outside quotes, titles, URLs and code spans; protect
  italic titles with a regex that requires non-space after the opening `*` (a list bullet `* ` is
  not an italic span), then list every remaining occurrence for review.
