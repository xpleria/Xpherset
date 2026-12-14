
# Owner workflow, scope-bound phases and pacing design

classification: [ATTN-PUBLIC]

## Owner-steered rapid prototype loop

For prototype work intended for visual review, deliver one small, visible slice quickly: implement it, run the real scene, deploy the preview to the agreed target, and verify the deployed result before asking the owner to inspect it. Report only what changed, what was actually verified, and the known limitations; then pause for visual steering before expanding or polishing the slice.

- An owner may explicitly lift one-at-a-time for a cross-screen style migration (typography, theme). Then do it in one pass, and give the owner per-screen before/after evidence instead of per-slice review cycles. Capture the BEFORE screenshots ahead of any edit, at a fixed size matrix: smallest supported portrait, phone portrait, phone landscape, tablet portrait, 16:9 desktop and full HD. Capture the AFTER screenshots with the same seed and steps. Build one comparison sheet per screen (a row per size, before on the left and after on the right), and send the sheets to the owner on Discord as `MEDIA:` attachments. The sheets are how the owner judges the change, so like-for-like states matter more than coverage of extra states.
- Keep each iteration narrow so the owner can attribute visual feedback to one change. Narrow means *scope you chose*: when the owner lists several refinements to one region in a single message, that list **is** one iteration — ship them together and report item by item, rather than serialising his own batch into four review cycles.
- Do not add a full test suite or documentation, or stage/commit/push, unless the owner asks; run the smoke/build checks needed to prove the prototype launches and the preview is real.
- Treat staging as a separate explicit gate; a request to implement or deploy does not imply staging or committing. Report implementation status, owner acceptance/visual review, and Git state (unstaged, staged, committed, pushed) separately; a phase can be implemented but unaccepted and uncommitted, and a commit alone does not establish phase acceptance.
- Acceptance of the current phase is not authorization for the next phase. Wait for its own scope and approval before starting implementation.
- Never call a prototype deployed or verified from a successful transfer/launch alone; inspect the target or capture the actual running render, and state if visual or device validation remains with the owner.
- First-run prompts and entry screens (owner preference): a "would you like X?" prompt recurs every time until the player ticks "Don't show this again" (save a `*_hidden` flag, default false), never a silent one-time "offered" flag, and it names where X lives otherwise (menu > section). An entry screen opens on its hub, never straight onto one sub-page (that hides everything else in it); welcome a newcomer with a card over the hub offering the sub-page. Build such cards on one shared popup base so they look alike.
