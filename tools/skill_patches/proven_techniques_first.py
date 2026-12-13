PATCHES = {
    'proven-techniques-first/SKILL.md': [
        ('SPAN', '## Roles', '## 1 Frame the problem', '## Roles\n\nUse a researcher for breadth and an independent reviewer for fit where available. The task owner frames the problem, runs experiments, and records the result.\n\n## 1 Frame the problem'),
        ('Follow the crew\'s delegation rules: the researcher verifies findings and owns the synthesis; use a Librarian for pointers into large sources or an Engineer for scripted extraction, not as the authority for a claim.', 'The researcher verifies findings and owns the synthesis; delegate source location or extraction as appropriate, but verify claims.'),
        ('Analyst', 'reviewer', 3),
        ('people still choose jobs sensibly, goods still travel, a town still looks lived in', 'representative outcomes retain their intended meaning'),
        ('trips not counted, places not considered', 'events omitted or candidates not considered'),
        ('  cases (e.g. days with structural change) need a ruling from the coordinator or owner.', '  workloads miss it and need a ruling from the coordinator or owner.'),
        ('decisions file (which decision a change reverses, counts like ticks per day, whether savings are', 'decision records (applicable constraints and time units, whether savings are'),
        ('  log the share kept at each size beside the timing; a share that stays flat as the world grows\n  shows the loss is bounded, and that figure goes in the decision record.', '  report omitted count and fraction at each size beside the timing. A stable observed fraction does not prove a bound on absolute loss.'),
        ('- Lasting lessons (what worked at this scale, what did not) go to the project\'s lore.', '- Record results and linked evidence in the existing decision or task record, or in the handoff if none exists.'),
    ],
    'proven-techniques-first/references/rendering-and-placement.md': [
        ('under a free-or-own brief', 'under the current licensing constraints'),
        ('two adjacent trees with different runtime states', 'instances with distinct runtime states'),
        ('Keep an existing approved scoring preset as the control', 'Reuse an established baseline rubric as the control, if one exists'),
    ],
}

# Second-round review fixes after existing entries.
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('Use `git show <rev>:<path>` to read the pinned report, active terrain builder and camera replay without switching worktrees.', 'Use an available baseline report and replay, or specify an equivalent controlled comparison with the same inputs, camera paths and render settings.'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(("An existing static-mesh voxel check is a conversion precedent, not proof another asset's cards, materials or rig will convert.", 'Treat earlier conversions as evidence for their tested inputs only, and rank alternatives against current technical and licensing requirements.'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('Compare a dedicated fruit material with a per-tree value for tint, prebuilt with/without-part assets for actual removal without a runtime rebuild, and separate child instances for selective updates.', 'For an optional attachment such as a vehicle roof rack, compare material-only changes, baked variants and separately rendered attachments.'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('Use the same canopy and placement for fruiting and fruitless exports, instances with distinct runtime states, and a matched near/far view through the wind and representation cutoffs.', 'Compare the same vehicle with and without its roof rack in matched near and far views across representation cutoffs.'))
PATCHES['proven-techniques-first/SKILL.md'].append(('  the task\'s `references/` folder (each with a header: who made it, when, its caveats and what\n  was checked) and link them; scratch is pruned.', '  authorized project location or the handoff, with provenance, caveats, and verification.'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('a mixed view with a different near path cannot establish a proxy break-even even if far-only views suggest a gain', 'a comparison with different camera, asset, or render paths cannot isolate representation gains'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('retaining a paid entry as comparison evidence does not make it an eligible fallback under the current licensing constraints', 'mark excluded options ineligible under the current license and budget constraints'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('For larger trees, vary bole, forks and crown while holding leaf and fruit dimensions in believable bands; reserve instance scale for modest variation inside a class.', 'For authored size variants, preserve plausible component proportions; reserve instance scaling for modest variation inside a class.'))
PATCHES['proven-techniques-first/references/rendering-and-placement.md'].append(('Reuse the best measured colour variant first.', 'Start from the best verified colour baseline if available; otherwise document the current default as the control.'))
