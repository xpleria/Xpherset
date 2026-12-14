"""Named patches for the public copy of skill `owner-led-prototype-phases`."""
PATCHES = {}

PATCHES['owner-led-prototype-phases/SKILL.md'] = [
    ('related_skills: [godot-game-engine, git-push-and-verify]', 'related_skills: [orchestrated-handoff-completion, git-push-and-verify]'),
]
PATCHES['owner-led-prototype-phases/references/delegated-stage-implementation.md'] = [
    # Anchor written as a pattern so this file carries no drive path itself.
    ('RE', r'\(`<HOME>/Desk/\.\.\.` for\n  `[A-Z]:/Desk/\.\.\.`\)', '(`<HOME>/<repo path>` for\n  `<drive>:/<repo path>`)', 1),
]
# Keep the general remediation order; the engine test-runner lessons after it are a standalone
# technology-specific block (owner policy: not shipped).
PATCHES['owner-led-prototype-phases/references/scope-bound-remediation-and-closeout.md'] = [
    ('4. Keep implementation,', '3. Keep implementation,'),
    ('5. Close out with', '4. Close out with'),
    ('RE', r'A test file with a parse error is \*\*silently not collected\*\*[\s\S]*\Z',
     'Engine-specific test-runner lessons that follow this section in the source skill are not shipped.\n', 1),
]
PATCHES['owner-led-prototype-phases/references/scope-discipline-pitfalls.md'] = [
    ('Reversing it afterwards costs a re-export *and* a host-side delete (above).', 'Reversing it afterwards costs a rebuild *and* a clean-up on the host.'),
]
