# Public-release review

classification: [ATTN-PUBLIC]

- **Scope:** What must be checked before the repository becomes public, and before each later public push?
- **Keywords:** public release, review, gate, secrets, identifiers, licence
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** owner rules for a public repository, 2026-12-13; [sanitise and gate](20-sanitise-and-gate.md); [versioning](30-versioning.md).

## Before the visibility switch (once)

1. The gate passes on every tracked file: `python tools/sanitize/check_public.py`, with the local denylist (`.local/sanitize-map.toml`) present. Every Markdown file must declare exactly the public classification in its header.
2. Run `python tools/sanitize/check_public.py --history` and resolve findings across every ref, including non-noreply author and committer emails. History mode checks content and forbidden names but not classifications, because older commits predate labels. A secret that was ever committed counts as leaked: rotate it. Do not rewrite history without owner approval.
3. A human reads every page once for identifiers the gate cannot recognise: names, project names, screenshots, quoted messages.
4. The open owner decisions on public material (work-tracking folder, names, scripts, skills) are answered.
5. `LICENSE` is present and matches the owner's decision.
6. Every Hermes-dependent page has a "last verified" line; stale pages are listed or fixed.
7. Owner sign-off on the review, recorded in the forge topic.

## Before each public push

1. The pre-push hook is installed (`python tools/sanitize/install_hook.py`) and the gate prints OK.
2. The GitHub Actions gate passed on the previous push.
3. New copies from the live setup went through `tools/sanitize/sanitize.py`, not a manual copy.
