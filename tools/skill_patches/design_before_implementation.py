"""Named patches for the public copy of skill `design-before-implementation`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'design-before-implementation/SKILL.md': [('architecture-decision-records, agent-docs-progress-notes, '
                                            'technical-plan-review, codebase-assessment, spike',
                                            'agent-docs-progress-notes, technical-plan-review, '
                                            'codebase-assessment'),
                                           ('`spike`', 'a throwaway prototype'),
                                           ('both are called “unseeded,”', 'they share a label,'),
                                           ('`Routes.php`', 'the route definitions'),
                                           ('ecological/domain validity', 'domain validity'),
                                           ('a single-cell result does not establish large-world cost',
                                            'a small-workload result does not establish large-workload cost'),
                                           ('authored-profile or visual-review step',
                                            'configuration or review step'),
                                           ('ecological or technical meaning', 'domain or technical meaning'),
                                           ('Distinguish classifications from environments/profiles, '
                                            'terrain, features, and surface/vegetation properties. An item '
                                            'may be a cross-cutting condition, a feature, or an environment '
                                            'without automatically being a biome or a separate category.',
                                            'Distinguish categories, instances, and cross-cutting '
                                            'attributes.'),
                                           ('SPAN',
                                            "The owner's word for these is usually",
                                            '`references/decision-lifecycle.md`.',
                                            'A proposed decision is a specific recommendation awaiting '
                                            'approval, not a decision. Keep it separate from the decisions '
                                            'log. See `references/decision-lifecycle.md`.'),
                                           ('SPAN',
                                            '- **Paraphrasing a stated principle into a weaker sentence.**',
                                            'not your summary of them.',
                                            '- **Weakening a stated principle.** Preserve any principle the '
                                            'owner designates as authoritative.'),
                                           ('| OPEN QUESTIONS | Must be answered | Prioritised by what each '
                                            'unblocks, not listed flat |\n'
                                            '\n'
                                            'Include',
                                            '| OPEN QUESTIONS | Must be answered | Prioritised by what each '
                                            'unblocks, not listed flat |\n'
                                            '| PROPOSED DECISIONS | Recommended, awaiting approval | '
                                            'Separate from the decisions log |\n'
                                            '\n'
                                            'Include'),
                                           ('A sixth kind appears the moment the owner starts *responding* '
                                            'to the set:\n'
                                            '\n'
                                            "| PROPOSED DECISIONS | Recommended, awaiting the owner's word | "
                                            'In their own file, never in the decisions log |\n'
                                            '\n',
                                            ''),
                                           ('SPAN',
                                            'A redesign brief usually carries hard constraints',
                                            'quietly violating one of them.',
                                            "Record the current brief's explicit limits on design, "
                                            'implementation, and scope before writing.'),
                                           ('State the reasoning for the ordering, not just the order — a '
                                            'future session needs to know that\n'
                                            'question 3 was deferred because it is an art-direction call '
                                            'belonging in a different folder.',
                                            'State the actual dependency or decision owner behind each '
                                            'deferral.'),
                                           ('Do not invent profile values the owner assigned to an '
                                            'configuration or review step.',
                                            'Do not invent values the approver assigned to a later '
                                            'configuration or review step.'),
                                           ('count a superseded document still cites.',
                                            'check counts and references to superseded material.'),
                                           ('forge placement,\n'
                                            '  writer chain, independent reviews, fix runs, and the '
                                            'extensibility rules that worked.',
                                            'draft placement in the configured working area,\n'
                                            '  writer chains, independent reviews, and extensibility '
                                            'rules.')],
 'design-before-implementation/references/design-pitfalls.md': [('SPAN',
                                                                 '  before writing production code. In this '
                                                                 'project,',
                                                                 'The rework cost a full cycle.',
                                                                 '  before writing production code. An '
                                                                 'implementation started before approval may '
                                                                 'miss canonical design requirements.'),
                                                                ('(units, grid shape)',
                                                                 '(for example, a delivery schedule when '
                                                                 'only a report format was approved)'),
                                                                ('the `patch` anchoring rule.',
                                                                 'anchor edits to the unique decision ID and '
                                                                 'heading, then review the resulting diff.')],
 'design-before-implementation/references/document-set-layout.md': [('SPAN',
                                                                     'A Phase 4 design doc that worked:',
                                                                     'structure:',
                                                                     'A useful design document structure:'),
                                                                    ('> **Scope:** these are defects in '
                                                                     '`<component>`, the current generator. '
                                                                     'They are not requirements for\n'
                                                                     '> the target system and must not be '
                                                                     'read as such — see '
                                                                     '`../200-decisions.md` D-003.',
                                                                     '> **Scope:** these findings describe '
                                                                     'the current component, not '
                                                                     'requirements for the target system. '
                                                                     'See the relevant decision record.')],
 'design-before-implementation/references/decision-lifecycle.md': [('SPAN',
                                                                    'The middle state exists because',
                                                                    'them acceptable.',
                                                                    'Proposed decisions retain useful '
                                                                    'reasoning without being mistaken for '
                                                                    'approved decisions.'),
                                                                   ('Approving "replace, don\'t evolve" '
                                                                    'typically closes an',
                                                                    'Approving a replacement direction may '
                                                                    'close an'),
                                                                   ('An item approved at "moderate" is '
                                                                    'recorded as moderate, with a\n'
                                                                    '   note that it is expected to be '
                                                                    'revised and by what.',
                                                                    'Preserve confidence, conditions, and '
                                                                    'revisit criteria explicitly attached to '
                                                                    'the actual approval.'),
                                                                   ('why Forest?', 'why this option?'),
                                                                   ('## Three questions the owner may hold '
                                                                    'open on purpose',
                                                                    '## Questions the owner may hold open on '
                                                                    'purpose'),
                                                                   ('usually a tiebreaker rule: *when a '
                                                                    'proposal cannot say which of the '
                                                                    "owner's three questions it is\n"
                                                                    'answering, that is the defect.*',
                                                                    'such as how to apply the agreed design '
                                                                    'criteria.')],
 'design-before-implementation/references/feature-definition-orchestration.md': [('"not normative": treat it '
                                                                                  'as input to analyse, not '
                                                                                  'as the spec.',
                                                                                  'input to analyse, not the '
                                                                                  'specification.'),
                                                                                 ('"awaiting owner" (the '
                                                                                  "owner's rule: silence "
                                                                                  'means the recommendation '
                                                                                  'stands, documented).',
                                                                                  '"awaiting owner". Apply '
                                                                                  'defaults only when an '
                                                                                  'explicit delegation '
                                                                                  'policy permits them.'),
                                                                                 ('(secrecy/guess rules; '
                                                                                  'turn end; conventions;\n'
                                                                                  '   settings and extension '
                                                                                  'points)',
                                                                                  '(visibility rules, '
                                                                                  'conventions, settings, '
                                                                                  'and extension points)'),
                                                                                 ('SPAN',
                                                                                  '- Rigidity test:',
                                                                                  'default behaviour '
                                                                                  'unchanged.',
                                                                                  '- Rigidity test: add a '
                                                                                  'hypothetical feature and '
                                                                                  'check whether existing '
                                                                                  'rules remain valid; '
                                                                                  'introduce an extension '
                                                                                  'point where needed '
                                                                                  'without changing default '
                                                                                  'behaviour.'),
                                                                                 ('SPAN',
                                                                                  "- Analysts' "
                                                                                  'recommendations can '
                                                                                  'contradict each other',
                                                                                  '  OVERRIDE before any '
                                                                                  'writer starts.',
                                                                                  '- Reconcile conflicting '
                                                                                  'analyst recommendations '
                                                                                  'in the decision record '
                                                                                  'and flag overrides before '
                                                                                  'writing.'),
                                                                                 ('a list of "40" bullets '
                                                                                  'held 38',
                                                                                  'a reported count may be '
                                                                                  'incorrect'),
                                                                                 ("(leaver's points, chat "
                                                                                  'history for joiners)',
                                                                                  '(such as a missing '
                                                                                  'visibility rule)'),
                                                                                 ('SPAN',
                                                                                  '- Source-document wording '
                                                                                  'conflicts',
                                                                                  '  "partly met by default" '
                                                                                  'rather than silently '
                                                                                  'dropping it.',
                                                                                  '- Resolve conflicts '
                                                                                  'between source wording '
                                                                                  'and binding decisions in '
                                                                                  'the register; preserve '
                                                                                  'the binding direction and '
                                                                                  'record the disposition.'),
                                                                                 ('SPAN',
                                                                                  '# Orchestrating a '
                                                                                  'technology-agnostic '
                                                                                  'feature definition (draft '
                                                                                  'requirements, owner not '
                                                                                  'yet asked)',
                                                                                  'AGENTS.md changes go '
                                                                                  'through the approval '
                                                                                  'gate, orchestrator only.',
                                                                                  '# Orchestrating a '
                                                                                  'technology-agnostic '
                                                                                  'feature definition\n'
                                                                                  '\n'
                                                                                  '1. Read the owner brief, '
                                                                                  'project docs and relevant '
                                                                                  'hub lifecycle, delegation '
                                                                                  'and owner\n'
                                                                                  '   quotation practices. '
                                                                                  'Run independent read-only '
                                                                                  'analyses of the feature '
                                                                                  'list and hub\n'
                                                                                  '   alignment. Identify '
                                                                                  'ambiguities, '
                                                                                  'contradictions and '
                                                                                  'proposed placement.\n'
                                                                                  '2. Present decisions with '
                                                                                  'context, options and '
                                                                                  'recommendations. Record '
                                                                                  'actual owner\n'
                                                                                  '   answers in a shared '
                                                                                  'decisions file; proposals '
                                                                                  'and recommended defaults '
                                                                                  'remain\n'
                                                                                  '   unaccepted until the '
                                                                                  'owner explicitly accepts '
                                                                                  'them.\n'
                                                                                  '3. Assign one writer per '
                                                                                  'tree at a time. Establish '
                                                                                  'conventions and a forge '
                                                                                  'topic before\n'
                                                                                  '   drafting pages in '
                                                                                  'dependency order. Keep '
                                                                                  'the owner source intact '
                                                                                  'and trace each item\n'
                                                                                  '   to the draft; do not '
                                                                                  'invent owner-provided '
                                                                                  'values or acceptance.\n'
                                                                                  '4. Review mechanical '
                                                                                  'conformance and semantic '
                                                                                  'fidelity independently. '
                                                                                  'Verify findings\n'
                                                                                  '   against their cited '
                                                                                  'sources, correct '
                                                                                  'confirmed issues, and '
                                                                                  'record their '
                                                                                  'disposition.\n'
                                                                                  '   The orchestrator '
                                                                                  'handles protected files '
                                                                                  'after required approval.\n'
                                                                                  '5. On explicit '
                                                                                  'acceptance, plan the '
                                                                                  'transition to accepted '
                                                                                  'docs, map proposed to '
                                                                                  'permanent\n'
                                                                                  '   decisions and update '
                                                                                  'citations. Verify '
                                                                                  'indexes, links, status '
                                                                                  'and sign-off references.\n'
                                                                                  '   Commit, push or open a '
                                                                                  'review request only when '
                                                                                  'separately authorized.\n'
                                                                                  '\n'
                                                                                  'For extensible '
                                                                                  'requirements, identify '
                                                                                  'stable feature '
                                                                                  'identifiers, settings and '
                                                                                  'defaults,\n'
                                                                                  'constraints, extension '
                                                                                  'points, dependencies, '
                                                                                  'visibility and examples. '
                                                                                  'Label hypothetical\n'
                                                                                  'values as proposals. '
                                                                                  'Verify that new features '
                                                                                  'can be added without '
                                                                                  'violating invariants.')],
 'design-before-implementation/references/performance-benchmarking.md': [('realistic generation work',
                                                                          'realistic workload'),
                                                                         ('the same fixed spatial '
                                                                          'dimensions, seed policy, and cell '
                                                                          'identity where those concepts '
                                                                          'apply',
                                                                          'the same fixed workload units and '
                                                                          'input policy where applicable'),
                                                                         ('For semantic world generation, a '
                                                                          'common boundary is the '
                                                                          'synchronous generation of a '
                                                                          "requested cell's semantic data, "
                                                                          'including applicable '
                                                                          'terrain/substrate and placement '
                                                                          'work.',
                                                                          'For example, spatial generation '
                                                                          'may time a single workload unit '
                                                                          'and its included stages.'),
                                                                         ('a single-cell\nrun',
                                                                          'a small-workload\nrun'),
                                                                         ('Cases, dimensions, seed policy, '
                                                                          'and fixed cell identity.',
                                                                          'Cases, workload units, input '
                                                                          'policy, and representative '
                                                                          'inputs.'),
                                                                         ('SPAN',
                                                                          'For layered systems, measure '
                                                                          'input-field queries,',
                                                                          'query volume.',
                                                                          'For layered systems, measure '
                                                                          'component and combined paths '
                                                                          'separately when attribution '
                                                                          'matters. Freeze fixtures, input '
                                                                          'order, and counts; include '
                                                                          'representative and boundary '
                                                                          'inputs. Spatial fields are one '
                                                                          'optional example.'),
                                                                         ('a completed-cell cache',
                                                                          'a completed-result cache')]}

# Re-anchored after the consolidation: one mention stays in SKILL.md, one moved to the pitfalls file.
PATCHES.setdefault('design-before-implementation/SKILL.md', []).append(('`architecture-decision-records`', 'a decision record'))
PATCHES.setdefault('design-before-implementation/references/design-pitfalls.md', []).extend([
    ('`architecture-decision-records`', 'a decision record'),
    ('See a decision record for the decision-authoring rules this skill consumes:', 'Apply these decision-authoring rules:'),
])

PATCHES.setdefault('design-before-implementation/SKILL.md', []).append(
    (', and the Explorer\'s Craft theme worked example: load skill', ': load skill'))
