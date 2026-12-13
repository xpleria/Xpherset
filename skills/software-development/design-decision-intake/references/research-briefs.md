# Research and extraction briefs

classification: [ATTN-PUBLIC]

Briefs for read-only subagent runs. Subagents know nothing of the conversation: give the project,
the question, the accuracy standard, naming rules, output path and the rules below every time.

## Common rules block (paste into every brief)

- List every permitted output file, or grant a named output directory for multi-file drafts. All other paths are read-only; no git.
- Use tools and structured-output options supported by the active runtime.
- Never invent a source, URL, page or quote. A search-result excerpt is not a read source: label it
  EXCERPT ONLY. If a page could not be opened, say so. If extraction fails, try the browser tool or
  another mirror.
- If the budget runs out, write what you have and mark the rest NOT CHECKED.
- Final answer: report path, counts, last line read (for transcript reads), key findings.
- Specify the output fields required by the active runtime.

## Extraction: design statements

Input: the labelled transcript, read in full with offset/limit. Classes OD / OA / OPEN / SUP as in
the skill. Per item: ID, neutral statement, class, origin and confirmation turns, short verbatim
owner quote (OD/OA), suggested destination. Group by theme; end with "Contradictions and unclear
points" and "Owner questions" (options + recommendation).

## Extraction: factual claims

Per claim: ID, the claim exactly as stated, turn, source domains the AI printed, AI-flagged
uncertainty, which design topic depends on it. End with corrections/inconsistencies between turns
and a "verify first" shortlist.

## Verification / topical research

Per claim, use evidence labels appropriate to the domain and cite sources actually opened. Separate verified statements from optional design implications and list unresolved questions.

## Ground-truth drafting (from filed reports)

Inputs: the forge-topic report files (read in full) plus the tier index and one existing page to
copy the format. Output: new pages, or `add-<page>-<topic>.md` fragments starting with `## ` and
ending with `### Sources for this section`, into the configured scratch path only. Rules: header
block with `Status: current`; one fact per bullet or table row with label and short source key;
map report labels to the tier's label set (PLACE IN PERIOD → ONE SOURCE / CONFIRMED by count;
tradition → "tradition holds …" with where it is reported); no game use, implications, open points
or "to verify"; no researcher inferences; owner exclusions omitted without mention; check existing
pages to avoid repeating facts. Final answer: files, facts per file, what was left out and why.

## Requirements drafting (close-out)

Inputs: accepted decisions and relevant supporting materials. Require citations to retained sources, not temporary topic IDs. List all permitted draft outputs and report unplaced or contradictory decisions.

## Game-design (other games) research

Ask for causes of the problem, a techniques table (Technique | Games | What it fixes | Cost | Fit
HIGH/MEDIUM/LOW with one line why), notes per technique with opened sources (dev blogs, GDC
summaries, reviews; forums only as opinion), features from memory marked "unsourced", and a
shortlist mapped to the game's timeline (early / mid / late / sandbox). Give the run the game's
pillars and decided constraints so fit ratings are meaningful.

Source preference for historical topics: scholarly repositories, journals, theses, gazetteers and
primary travel accounts in translation on archive.org; Wikipedia only as a pointer. For sensitive
historical topics, ask for neutral, source-based wording and that the run not rank
groups itself.
