PATCHES = {
    'derived-spec-documentation/SKILL.md': [
        ('    related_skills: [architecture-decision-records, grounded-citations, dotnet-library-documentation]\n', ''),
        ('SPAN', 'Not this skill: recording decisions', 'actual API surface (`dotnet-library-documentation`).', 'For decision records or code-backed API documentation, use the appropriate workflow instead.'),
        ('RE', r'and the [A-Za-z]+-style "until X" windows', 'and explicit availability windows', 1),
        ('one-snapshot-per-grid lifecycle', 'specified snapshot lifetime'),
        ('01-core → 09-separation', 'source → derived pages'),
        ('`200-decisions.md`', 'the authoritative decision register'),
        ('## 8. Dealing', '## 8. Processing'),
        ('scaling challenge penalties does not automatically scale a separate direct penalty', 'changing one outcome does not automatically change a separate outcome'),
        ('cards in completed stacks, an incomplete hand, player hands, or a face-down card', 'completed work, pending work, participant state, or hidden data'),
        ('SPAN', '4b. **A permitted action', 'Say which of the two you changed and why.', '4b. **A permitted action is not a required one.** Treat automation as a proposed behavior change; verify choice, timing, disclosure, and outcomes before any explicitly authorized edit.'),
        ('SPAN', '### 2. Remove empty placeholder files before writing', '### 3. Write in dependency order, not alphabetically', '### 2. Handle empty placeholders safely\n\nConfirm the placeholder is empty, then use an authorized in-place edit. If a write guard refuses the edit, stop and report it; never bypass the guard by deleting or replacing the file.\n\n### 3. Write in dependency order, not alphabetically'),
        ('SPAN', '- **The stale-guard fires on empty files.**', '- **Citing a list item as a subsection.**', '- **A write guard may reject an empty placeholder.** Stop and report the refusal; do not delete or replace the file to bypass it.\n- **Citing a list item as a subsection.**'),
        ('### 8. Report inferences and check for foreign work', '### 7. Report inferences and check for foreign work'),
    ],
    'derived-spec-documentation/references/pacing-workflow.md': [
        ('all four players, eligible viewers, or non-declarers', 'eligible participants and excluded observers'),
        ('SPAN', '## Room lifecycle and resume gates', '## Authority, feature scope, and approved changes', '## Room lifecycle and resume gates\n\nFor each disconnect, idle, resume, and closure path, specify eligible participants, timers, prompts, precedence, recovery, delivery, and data lifetime. Trace room-level gates against participant-level recovery; do not assume one path covers another. Leave unspecified defaults open.\n\n## Authority, feature scope, and approved changes'),
    ],
    'derived-spec-documentation/scripts/verify_docs.py': [
        ('docs/01-rules/0101-rules.md', 'docs/source.md'),
        ('`0302-game-state.md`', '`0001-architecture.md`'),
        ('    A citation may legitimately belong to a *local* document instead of the', '    Local-citation detection assumes four-digit-prefixed filenames.\n    A citation may legitimately belong to a *local* document instead of the'),
    ],
}
