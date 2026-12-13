# Pacing and Player-Flow Review

classification: [ATTN-PUBLIC]

Use this reference when authoring or reviewing a pacing specification, room lifecycle, or other player-facing flow derived from authoritative rules.

## Authoring sequence and presentation

Describe both the logical sequence and the player-facing presentation: what changes, what the player should notice, what visual cue or animation communicates it, and where the flow waits for input versus advances automatically. Use relative timing vocabulary with explicit comparisons while leaving numeric durations to the designated tunable configuration. Do not imply exact values or timing relationships the owner has not decided.

Preserve trigger boundaries precisely: distinguish an action happening immediately when a state is reached from a later phase-completion event. When the owner resolves a contested transition, state its trigger, eligible participants (including exclusions), available actions, automatic timeout, precedence, and no-action result; then trace any other declaration or interrupt that can occur before the transition closes. Consolidate repeated declaration or response logic in one canonical subsection; keep phase-specific bullets to their trigger and a cross-reference, because copied branches drift. Define actor groups explicitly (for example, eligible participants and excluded observers) instead of using undefined labels.

For a changed availability window, propagate its start/end boundary into each phase-local section where the action is unavailable, first appears, or remains available—not just the outline and central resolution section. Check setup/declaration, the first action, ongoing play, early-ending branches, result/Continue, and direct exceptions; name the exact event that enables the action and the event that closes it. If a timing or boundary distinction changes who may act or what options remain and the owner has not resolved it, ask rather than silently choosing one interpretation.

## Splitting choreography from policy

When a ground-truth pacing document mixes animation order, input/timeout policy, and room lifecycle, inventory each wait and interrupt **and identify its authority tier before moving prose**. Keep choreography, relative timing vocabulary, action-specific fallbacks, and the canonical complex response/challenge subsection in the ground-truth flow. Put room ownership, recovery timers, ownerless-room cleanup, and history contents/retention in requirements (or another owner-designated product-policy tier), not architecture. A short pacing architecture then derives a beat template, input/timeout index, interrupt map, and rules trace by citing the source and requirements; it must not become the source of those terms or policies. Compare the replacement timing-resource contract with the existing resource and label unimplemented deadline fields as proposed rather than live. A requirements document may point to the ground-truth flow; the ground-truth document must not link upward to requirements or architecture to complete its meaning.

For each removed or relocated section, search its old heading number, anchor, and prose pointers (including “above/below”) across authorized documents; retarget inbound citations and delete placeholder headings rather than leaving a second policy home. After patching a conditional paragraph, reread the complete branch: fuzzy/context-aware matching can remove a neighboring condition even when the diff looks localized. Validate relative links **and fragment anchors**, check the ground-truth document has no upward dependencies, and search for the retired path across the authorized tree.

## Room lifecycle and resume gates

For each disconnect, idle, resume, and closure path, specify eligible participants, timers, prompts, precedence, recovery, delivery, and data lifetime. Trace room-level gates against participant-level recovery; do not assume one path covers another. Leave unspecified defaults open.

## Authority, feature scope, and approved changes

Keep pacing choreography subordinate to the authoritative rules, and keep feature layers distinct: rules state gameplay obligations; a ground-truth pacing source describes the visible sequence and timing intent; requirements own non-rule session/UI obligations; architecture derives the implementation map. Do not add a recording, display, or storage requirement to game rules unless that source explicitly requires it. For a feature such as round history, put contents, access and retention in the designated product-policy tier, keep only result choreography in the pacing source, and leave unapproved layout details open. Do not add a link from ground truth to the policy document merely to explain a removed section; downstream documents can point back to the source.

When the owner supplies a gameplay behavior that conflicts with current rules, record the conflict in the project's designated agent-docs folder with exact rule references and owner direction; do not silently rewrite the rules or present the conflict as resolved. Record requested rule additions absent from the source as pending additions, distinct from contradictions. Follow the project's existing review-ledger convention; if none exists, create a small index and one topical entry per conflict or gap.

When the owner resolves a conflict or supplies a missing policy, reread the affected authoritative passages and dependent pacing text, then propagate the decision through every affected branch and exception—including other interrupting declarations, cancellation and fallback paths, summaries, and open questions. Confirm no branch still asserts the old outcome before removing stale issue references; respect the user's file boundary and report dependent artifacts outside scope as unverified. If the owner explicitly defers a balance decision while retaining the current rule, label the reminder non-normative, record it beside the affected rule and in the open-questions ledger, and state which behavior remains in force. When the owner later resolves it, update the normative outcome and remove the stale reminder from every authorized file.
