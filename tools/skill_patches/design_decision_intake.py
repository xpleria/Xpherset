PATCHES = {
 'design-decision-intake/SKILL.md': [
  ('owner-idea-capture, grounded-citations, derived-spec-documentation', 'owner-idea-capture, derived-spec-documentation'),
  ('from the page markup (e.g. `me`/`agent` classes)', 'using explicit speaker metadata'),
  ('attribution comes from markup only', 'attribution must come from explicit metadata'),
  ('SPAN', '5. **Verify the claims', '6. **Ask in rounds.**', '5. **Verify load-bearing claims** against opened sources, including the exact event and date claimed.\n6. **Ask in rounds.**'),
  ('SPAN', '   numbered open questions, each with options', 'Go theme by theme for the long tail.', '   numbered open questions with options and recommendations. Confirm batch recommendations and explicit exceptions; record the owner’s terms.'),
  ('`45-<slug>-decisions.md`', 'the topic decision log'),
  ('SPAN', '9. **Weave research', '10. **Whole-game review', '9. **Publish verified facts** to the canonical fact tier according to project policy. Draft in an ignored area, verify sources and labels, and use a separate worktree when appropriate. For corrections, require unique matches and report unmatched edits.\n10. **Whole-game review'),
  ('SPAN', '10. **Whole-game review', '12. **Close-out**', '10. **Review the whole design:** examine early, mid, and late experience, core loops, contradictions, gaps and readiness.\n11. **Delegated rounds:** batch decisions by dependencies and research readiness; record rationale and pending owner review.\n12. **Close-out**'),
  ('## Standing rules for this owner', '## Research and decision rules'),
  ('SPAN', '- Accuracy standard for real-world content:', '- **Questions research cannot settle', '- Agree the evidence and approximation standard; label uncertain or indirect evidence.\n- **Questions research cannot settle'),
  ('so he sees only real', 'so the owner sees only real'),
  ('SPAN', '- **A sign-off that skips', '- Game mechanics', '- Do not infer approval from a skipped question unless explicit delegation policy permits it.\n- Game mechanics'),
  ('SPAN', '- Features are introduced step by step', '- Use the project\'s glossary', '- Apply progression gates only where approved, reviewing each feature separately.\n- Use the project\'s glossary'),
  ('SPAN', '- **Researched facts are the exception:', '- **When subagents read files', '- Publish verified facts to the canonical fact tier as project policy allows; label evidence, cite sources, and distinguish facts from design recommendations.\n- **When subagents read files'),
  ('`docs/10-ground-truth/`', 'the canonical fact tier'),
  ('SPAN', '- **Answer the owner\'s direct questions', '- **Owner input can be risky;', '- **Answer direct questions plainly first**, then explain the resulting design implications.\n- **Owner input can be risky;'),
  ('SPAN', '- **Delegated rounds**', '## Pitfalls', '- **Delegated rounds** must record rationale and remain visibly pending owner review.\n- Check historical terms against intended roles and honor agreed representation rules.\n\n## Pitfalls'),
  ('and show tradition-dated ones in a modest form rather than leaving them out.', 'and label uncertain dates clearly.'),
  (' (e.g. `~/src`)', ''),
  ('("two topics; another agent builds X")', 'across topics'),
  ('in his terms', 'in the owner’s terms'),
  ('give him the exact next instruction', 'give the owner the exact next instruction'),
 ],
 'design-decision-intake/references/closeout.md': [
  ('SPAN', '2. **Fan out requirements drafting**', '3. **While they run', '2. **Draft requirements** in an ignored area using the repository’s requirements tier. Derive themes and page counts from the accepted scope; assign one owning page per topic to prevent duplication.\n3. **While they run'),
  ('`docs/60-decisions/`', 'the repository’s decisions tier'),
  ('group by setting, place, people, power, economy.', 'group by the accepted scope.'),
  ('no caste names or\n   excluded topics', 'no excluded topics'),
  ('SPAN', '6. **Audit every requirement', '7. **Update', '6. **Audit every requirement against the decisions** before close-out. See the audit below.\n7. **Update'),
  ('Each reads all ten pages', 'Each reads all relevant pages'),
  ('SPAN', '2. Resolve the conflicts yourself', '3. Run one editor', '2. Resolve conflicts against the authority, distinguishing player-facing rules from relationships between other entities. Escalate genuine decision conflicts to the owner.\n3. Run one editor'),
 ],
 'design-decision-intake/references/research-briefs.md': [
  ('SPAN', '- No terminal heredocs', '- Never invent a source', '- Use tools and structured-output options supported by the active runtime.\n- Never invent a source'),
  ('- Pass an `output_schema` with only the fields you will read (report_path required).', '- Specify the output fields required by the active runtime.'),
  ('`.ref/ground-truth-drafts*/`', 'the configured scratch path'),
  ('`MW-01`', '`REQ-01`'),
  (' (except one explicit "no caste system" requirement on the people page)', ''),
  ('social topics (caste, religion)', 'historical topics'),
 ],
}

# Second-round review fixes after existing entries.
PATCHES['design-decision-intake/SKILL.md'].append(('SPAN', '2. **Make a speaker-labelled transcript**', '3. **Fan out', '2. **Make a speaker-labelled transcript** using explicit speaker metadata to attribute each turn; mark unknown speakers rather than guessing.\n3. **Fan out'))
PATCHES['design-decision-intake/SKILL.md'].append(('and reclassify misattributions. Copy reports into the topic as `40+` files with hub headers and an\n   "Orchestrator check" section saying what you re-read and what you did not.', 'and reclassify misattributions. Store reports under the topic using the repository’s naming conventions and record what was checked.'))
PATCHES['design-decision-intake/SKILL.md'].append(('   amendments marked on the amended row ("Amended by R2-1"), never appended below it. Owner\n   additions in the same message are decisions too. Update progress (accepted, pending docs\n   update, next actions) and active lore in the same commit; push.', '   link amended rows to replacement decisions using project IDs. Record only owner additions explicitly stated as decisions. Update progress and commit or push only when authorized.'))
PATCHES['design-decision-intake/SKILL.md'].append(('file each report as its own `40+` file', 'file each report under the topic using repository naming conventions'))
PATCHES['design-decision-intake/SKILL.md'].append(('SPAN', '- **When subagents read files from the checkout, never switch its branch**:', '- **Game-design research', '- **Coordinate worktrees.** Do not switch a checkout agents are reading. If a target branch is already checked out, coordinate use of its existing checkout or use an integration branch and the approved merge process.\n- **Game-design research'))
PATCHES['design-decision-intake/SKILL.md'].append(('SPAN', '- **Owner input can be risky; flag it before recording.**', '- **Delegated rounds**', '- **Flag consequential trade-offs.** Ask with a recommendation; a timed-out recommendation remains pending review, never an owner decision.\n- **Delegated rounds**'))
PATCHES['design-decision-intake/SKILL.md'].append(('SPAN', '- **Popular "ancient" dates in press articles are not evidence**;', '- **Research runs leave scratch downloads', '- **Check dated evidence.** Classify it relative to the project’s stated time window and mark uncertain dates explicitly.\n- **Research runs leave scratch downloads'))
PATCHES['design-decision-intake/SKILL.md'].append(('SPAN', '- **Owner feedback after playing a build splits two ways:**', '- **A bare "go ahead"', '- **Separate defects from polish ideas.** Route reproducible defects for authorized remediation; record polish ideas in the backlog without treating them as approved changes.\n- **A bare "go ahead"'))
PATCHES['design-decision-intake/references/closeout.md'].append(('SPAN', '   - Lore: weave the active-lore items still relevant into `01-lore/` pages **by subject**', '   - Horizon:', '   - Move durable lessons into the repository’s designated lessons area, grouping related guidance by subject.\n   - Horizon:'))
PATCHES['design-decision-intake/references/closeout.md'].append(('SPAN', '5. **Before deleting the topic, copy its decisions, catalogue and design-review files into', '6. **Audit', '5. **Preserve accepted decisions and supporting evidence** in the project’s archival area or cite their pre-deletion commit.\n6. **Audit'))
PATCHES['design-decision-intake/references/closeout.md'].append(('7. **Update `docs/README.md`**: documentation map rows and the tier table\'s "Exists" column; fix\n   any stale range in the ground-truth row.', '7. **Update the documentation index** to reflect pages added or removed at close-out.'))
PATCHES['design-decision-intake/references/closeout.md'].append(('SPAN', '4. Renumber afterwards with a script:', '5. Review the diff', '4. If renumbering is required, use a configured tool or a reviewed ID map; verify all IDs and links using the available checker or manually.\n5. Review the diff'))
PATCHES['design-decision-intake/references/research-briefs.md'].append(('- Read-only everywhere else; create only the named output file; no git.', '- List every permitted output file, or grant a named output directory for multi-file drafts. All other paths are read-only; no git.'))
PATCHES['design-decision-intake/references/research-briefs.md'].append(('SPAN', 'Per claim or statement: verdict (CONFIRMED', '## Ground-truth drafting', 'Per claim, use evidence labels appropriate to the domain and cite sources actually opened. Separate verified statements from optional design implications and list unresolved questions.\n\n## Ground-truth drafting'))
PATCHES['design-decision-intake/references/research-briefs.md'].append(('SPAN', 'Inputs: the decisions file (all rounds;', '## Game-design (other games) research', 'Inputs: accepted decisions and relevant supporting materials. Require citations to retained sources, not temporary topic IDs. List all permitted draft outputs and report unplaced or contradictory decisions.\n\n## Game-design (other games) research'))

PATCHES.setdefault("design-decision-intake/references/closeout.md", []).append(("CONFLICT (quote both sides)", "conflict (quote both sides)"))
