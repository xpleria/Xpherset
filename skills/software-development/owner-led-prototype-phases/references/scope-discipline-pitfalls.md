# Scope discipline: capabilities the owner mentioned

classification: [ATTN-PUBLIC]

## Pitfalls

- **Turning a capability on "because the owner mentioned it in passing" is a
  decision you did not get asked for.** An adjacent product choice folded
  silently into a scoped increment does not read as a bonus — it reads as an
  unrequested change the owner has to discover by asking, which is exactly how
  it happened here. Either make it its own increment, or state it at the top of
  the report as a change made and its consequence, before the owner has to ask.
  Reversing it afterwards costs a rebuild *and* a clean-up on the host.

  **A capability the owner names and then rules off is settled for the project,
  not for the increment.** "PWA should be turned on" scoped to an icon task was
  reverted with "PWA will remain off for now. During development it's easier if
  it's off" — a standing preference, not a one-off. After that, do not re-propose
  it, do not re-enable it while working nearby, and do not treat a later mention
  as reopening it; if it is genuinely needed, raise it once as its own increment
  with the reason, rather than as an assumption restored.

- **Scope the increment to the words used, and let the plan surface the rest.**
  The durable fix for the above is earlier: when a request bundles a capability
  with a task ("add the logo and link to the licence"), put the capability in the
  **plan** as a named open question before implementing either. The owner then
  rules on it in one line at the point where it is cheap, instead of the agent
  discovering the boundary by getting it wrong.
