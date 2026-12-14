"""Named patches for the public copy of skill `forge-topic-landing-handoff`."""
PATCHES = {}
EXCLUDE = {}

# The lessons reference is one private project's history and tooling restrictions; the
# portable lessons are already in SKILL.md (owner decision 2026-12-14 to ship this skill).
EXCLUDE['forge-topic-landing-handoff/references/delegation-and-dirty-tree-lessons.md'] = (
    "one private project's history and tooling restrictions; portable lessons are in SKILL.md")
PATCHES['forge-topic-landing-handoff/SKILL.md'] = [
    ('RE', r'## Pitfalls index\r?\n\r?\n- The lessons from aligning the panel[^\n]*\n\r?\n## References\r?\n\r?\n- `references/delegation-and-dirty-tree-lessons\.md`[^\n]*\n\r?\n', '', 1),
]
