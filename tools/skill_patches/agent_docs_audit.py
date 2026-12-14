"""Named patches for the public copy of skill `agent-docs-audit`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'agent-docs-audit/references/surveying-existing-analysis.md': [("Project-specific traps, the legacy API's "
                                                                 'own quirks and the current shape of the '
                                                                 'invariant:\n'
                                                                 '`references/ci4-staged-development.md`.\n'
                                                                 '\n',
                                                                 ''),
                                                                ('SPAN',
                                                                 "**A brief's own stated prohibition is a "
                                                                 'binding budget',
                                                                 'adjudication, not at the end.',
                                                                 '**A brief’s stated constraints are '
                                                                 'binding.** Turn stylistic limits into '
                                                                 'measurable acceptance criteria and '
                                                                 'adjudicate dependent items accordingly.'),
                                                                ('A migration in flight usually has a '
                                                                 'legacy-source implementation and a '
                                                                 'new-store implementation behind\n'
                                                                 'one interface, switched by a hand-edit in '
                                                                 'a service locator rather than by '
                                                                 'configuration. Treat that\n'
                                                                 'switch as a **one-line change that must '
                                                                 'never become a rescue**:\n'
                                                                 '\n'
                                                                 '- **Land every interface change on both '
                                                                 'implementations, in the same commit**, and '
                                                                 'keep both\n'
                                                                 '  instantiable. A class that no longer '
                                                                 'satisfies its interface is a **fatal at '
                                                                 'instantiation**, not a\n'
                                                                 '  test failure, and a suite that mocks the '
                                                                 'interface never sees it. Guard it with a '
                                                                 'reflection test over\n'
                                                                 '  the whole class list '
                                                                 '(`assertFalse($reflection->isAbstract())`) '
                                                                 'plus a wiring test that resolves each\n'
                                                                 '  container key and asserts the expected '
                                                                 'class.\n'
                                                                 "- **Do not delete an implementation's "
                                                                 'method on the reasoning that the new path '
                                                                 'replaces it**, unless\n'
                                                                 '  the decision says exactly that and the '
                                                                 'owner has confirmed the switch is imminent '
                                                                 '— the removal ships\n'
                                                                 '  as a fatal on the day someone flips the '
                                                                 'line, and keeping it costs one map.\n'
                                                                 '- **Exercise the real class, not only its '
                                                                 'mock.** Add at least one test that feeds a '
                                                                 'payload shaped like\n'
                                                                 '  the live source through the real '
                                                                 'transformer/repository. For a render path, '
                                                                 'assert the negative:\n'
                                                                 '  mock the collaborator that must **not** '
                                                                 'be called so it fails, and render the '
                                                                 'page.\n'
                                                                 '- **A fixed mapping is knowledge, not data '
                                                                 'to fetch.** When old-system ids must '
                                                                 'resolve to new-system\n'
                                                                 '  ids, keep one table and use it in both '
                                                                 'directions, completed once from the source '
                                                                 'of record; do not\n'
                                                                 '  read the old system per request. Verify '
                                                                 "the rebuilt map against the project's own "
                                                                 'inventory\n'
                                                                 '  (per-term counts), not just against its '
                                                                 'own completeness.',
                                                                 'A fictional migration may have local and '
                                                                 'remote settings providers behind one '
                                                                 'interface. Keep each required '
                                                                 'implementation compatible with interface '
                                                                 'changes, test each concrete provider with '
                                                                 'realistic inputs, and test the actual '
                                                                 'wiring for both selections. Do not remove '
                                                                 'an implementation before the approved '
                                                                 'migration permits it.\n'
                                                                 '\n'
                                                                 'For a fictional inventory-code migration, '
                                                                 'maintain one mapping and reconcile its '
                                                                 'lookup results against independent '
                                                                 'inventory totals by category.'),
                                                                ('**Measure before adjudicating.** An '
                                                                 'external diagnosis is a claim about the\n'
                                                                 'product, so it gets measured like one. '
                                                                 'Measurement frequently *sharpens* the\n'
                                                                 'brief (a "looks detached" impression '
                                                                 'becomes a measured pixel gap) and\n'
                                                                 'frequently *contradicts* it (an "occupancy '
                                                                 'problem" that turns out to be present\n'
                                                                 'in landscape too, which changes the '
                                                                 'sequencing the brief asked for). Say so\n'
                                                                 "plainly when the brief's premise is wrong, "
                                                                 'and give the number that shows it.',
                                                                 '**Measure before adjudicating.** For '
                                                                 'example, a claim that search is slow '
                                                                 'should be checked with representative '
                                                                 'queries and timings; report the '
                                                                 'measurements and whether they confirm or '
                                                                 'narrow the claim.'),
                                                                ("**Keep each document's own IDs** (`V-9`, "
                                                                 '`F-14`, `3.2`).',
                                                                 "**Keep each source document's own finding "
                                                                 'IDs or section numbers.**'),
                                                                ('A survey request — *"look in agent-docs '
                                                                 'for anything about X, tell me if you find\n'
                                                                 'anything"* — is not a request for a file '
                                                                 'listing. It is a question about whether '
                                                                 'work\n'
                                                                 'exists that answers X. A folder-per-bullet '
                                                                 'answer makes the user do the joining; do\n'
                                                                 'the joining and report **what each folder '
                                                                 'concludes and whether it has been\n'
                                                                 'implemented**.',
                                                                 'A survey locates existing analysis on a '
                                                                 'topic and checks its current '
                                                                 'implementation status. Report each '
                                                                 'folder’s conclusions and whether its work '
                                                                 'has been implemented, not just a file '
                                                                 'listing.'),
                                                                ('**Scope every grep to the repository.** A '
                                                                 "recursive search of the agent's own state\n"
                                                                 'directory is orders of magnitude larger '
                                                                 'than the repo and will time out; the '
                                                                 "repo's\n"
                                                                 'untracked-file list answers the question '
                                                                 'in one command. Pair it with a\n'
                                                                 '`session_search` on the topic keyword when '
                                                                 "you need the other agent's own account of "
                                                                 'the\n'
                                                                 'work — the session index holds their '
                                                                 'reasoning, the repo only its conclusions.',
                                                                 'Start the search in the repository. '
                                                                 'Broaden it only when relevant evidence is '
                                                                 'elsewhere and accessible; use an available '
                                                                 'session index if needed to find another '
                                                                 'agent’s account.')],
 'agent-docs-audit/references/documentation-audits.md': [('SPAN',
                                                          'Asked to verify the docs for staged work',
                                                          'staged tree here, are:',
                                                          'Verify each factual documentation claim against '
                                                          'the code, including these common stale claims:'),
                                                         ('Named mechanism ("suppressing `is_running`")',
                                                          'Named mechanism'),
                                                         ('File/type of a resource ("a `.tres`, loaded onto '
                                                          'the ColorRect")',
                                                          'File/type of a resource'),
                                                         ('A **defect or symptom claim** ("the render path '
                                                          'calls `get_one`", "this class cannot be '
                                                          'instantiated")',
                                                          'A **defect or symptom claim**'),
                                                         ('When asked to "finish any pending '
                                                          'implementation/tests/docs" for a stage:',
                                                          'For a stage closeout request:'),
                                                         ('When asked "is the stage only waiting for my '
                                                          'approval?" or "are agent-docs aligned?" right '
                                                          'after a commit,',
                                                          'For an approval-status or documentation-alignment '
                                                          'request after a commit,'),
                                                         ('SPAN',
                                                          '**The scrim colour is a script resource',
                                                          '`.tres` but assumed the StyleBox kind. Reason for '
                                                          'the difference: ...',
                                                          '**The implementation uses a different resource '
                                                          'type.** The design anticipated another type. '
                                                          'Reason for the difference: ...'),
                                                         ('SPAN',
                                                          'Each entry names the section it contradicts',
                                                          'the next reader re-trying it.',
                                                          'Each entry names the affected section, the actual '
                                                          'mechanism, and why the original approach did not '
                                                          'survive.'),
                                                         ('SPAN',
                                                          '- **what is not there** — named concretely',
                                                          '  `duration = 0` case, which is correct for this '
                                                          'caller");',
                                                          '- **what is not there** — identify the missing '
                                                          'behavior concretely;\n'
                                                          '- **what the current behavior therefore is** — '
                                                          'explain its consequences;'),
                                                         ('SPAN',
                                                          'the test suite, and the deployed artefact. Asking '
                                                          'revealed',
                                                          'which were visible from memory.',
                                                          'the test suite, and the deployed artefact. Verify '
                                                          'each independently rather than relying on '
                                                          'memory.'),
                                                         ('  If the work exists because a synchronous loop '
                                                          'collapsed many events into one\n'
                                                          '  frame, that sentence is the document.',
                                                          '  For example, a retry job sent one notification '
                                                          'twice; lead with that finding.'),
                                                         ("For a stage closeout request: (1) read the plan's "
                                                          'acceptance paragraph for that stage and map every '
                                                          'named path to a test — a required user path '
                                                          'covered only in pieces gets one end-to-end test '
                                                          "through the real screen's buttons; (2) grep the "
                                                          'whole doc tree for stale status phrases (`remains '
                                                          'incomplete`, `not separately captured`, `remains '
                                                          'partial`, `not ready to close`) and fix each in '
                                                          'place, keeping dated historical checkpoints but '
                                                          'labelling them superseded; (3) record owner '
                                                          'reviews by message id as owner evidence, distinct '
                                                          'from automated and live-browser evidence; (4) if '
                                                          'only tests/docs changed since the last verified '
                                                          'deploy, do not redeploy — state that the live '
                                                          'hash carries the same game code; (5) leave '
                                                          'ground-truth wording drift as an explicit owner '
                                                          'question, never edit it to match; (6) report '
                                                          'stage status as implemented/tested/deployed with '
                                                          'owner acceptance pending, and list what the next '
                                                          'stage still owns.',
                                                          'For stage closeout, check each acceptance '
                                                          'criterion against current implementation and '
                                                          'evidence; reconcile stale status, distinguish '
                                                          'owner review from test results, and compare '
                                                          'current deployable inputs with the verified '
                                                          'release. Report whether any production artifact '
                                                          'changed and whether deployment or acceptance '
                                                          'remains pending.'),
                                                         ("   - The plan's stage status line reflects "
                                                          "follow-up work from the owner's review and names "
                                                          'the one remaining gate.',
                                                          '   - The plan reflects follow-up work and names '
                                                          'all remaining gates.'),
                                                         ('4. **Answer** with the single blocking gate, and '
                                                          'what the owner must check for it, first. List the '
                                                          'backlog items (open rules questions, polish, '
                                                          'deferred scenarios) separately as non-blocking.\n'
                                                          '\n'
                                                          'Delegate the doc fixes to one child that owns '
                                                          'only `01-lore/**` and `02-forge/**`, and steer it '
                                                          'with any fresh verification result (e.g. a '
                                                          'runtime check) instead of editing the same files '
                                                          'yourself.',
                                                          '4. **Answer** with all remaining gates, their '
                                                          'owners and evidence, separating non-blocking '
                                                          'backlog. Delegate fixes only if useful, within '
                                                          'the repository’s actual ownership boundaries.'),
                                                         ('The question means the user is about to rely on '
                                                          'the result, so verify the three claims\n'
                                                          'independently rather than restating the session: '
                                                          'the working tree state and recent commits,\n'
                                                          'the test suite, and the deployed artefact. Verify '
                                                          'each independently rather than relying on memory.',
                                                          'Verify the applicable claims independently: '
                                                          'worktree and commit state, tests, and deployment. '
                                                          'Do not claim checks that were not relevant or '
                                                          'performed.'),
                                                         ('Capture each required transient screen directly; '
                                                          'for a visible countdown, capture elapsed '
                                                          'timepoints\n'
                                                          'so both its progression and expiry are evidenced. '
                                                          'If hosted Browser Use cannot create a session, '
                                                          'do\n'
                                                          "not stop at hashes or close the user's locked "
                                                          'browser profile; when the project already has an '
                                                          'isolated\n'
                                                          'headless Chromium/CDP harness, use it on the '
                                                          'deployed URL, capture rendered state and '
                                                          'runtime/console\n'
                                                          'evidence plus a screenshot, inspect that image, '
                                                          'and report the narrow scope it proves. Keep '
                                                          'feature-flow and device checks\n'
                                                          'pending unless they were separately performed.',
                                                          'Capture each required transient state directly. '
                                                          'For example, capture a fictional confirmation '
                                                          'message while it is visible; if the normal '
                                                          'browser is unavailable, an approved isolated '
                                                          'browser may be used. Report only what was '
                                                          'actually observed, and leave unperformed checks '
                                                          'pending.')]}

# The CI4 rewrite reference does not ship; drop the cross-pointer to it.
PATCHES.setdefault('agent-docs-audit/SKILL.md', []).append(
    ('RE', r'- `references/surveying-existing-analysis\.md` points at `references/ci4-staged-development\.md`[^\n]*\n', '', 1))
