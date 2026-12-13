# Shared-machine use

classification: [ATTN-PUBLIC]

A shared-machine coordinator books exclusive slots when concurrent work would interfere.
Define the booking channel, eligible work, maintenance window, host-specific idle gates
and stop rules locally. Light work can proceed alongside a slot when it cannot affect it.

## Booking and handoff

- Estimate duration from measured runs, including startup and shutdown. Name the slot
  owner, workload, expected end and permitted concurrent work. Relay holds and releases
  to affected agents and verify the machine is clear before starting.
- Announce the actual start only after the gate passes and the run begins. Before
  announcing release, including via an automated notifier, verify the workload and any
  child processes using the reserved resource have stopped; release before analysis.
  Verify notifier delivery. If the run does not start, report that.
- Coordinate order changes with both current and next holders. A finishing run does not
  by itself wake a waiting agent; explicitly relay permission to start.
- On overrun or yield, stop launching new steps, finish or safely stop the current step,
  preserve the resume point and report completed and deferred work. Check child processes
  as well as the parent. Close another process only with appropriate authorization.
- For unattended chains use bounded waits, resumable checkpoints, logs and an explicit
  give-up time. Follow the agreed window and report whether the chain completed.

## Measurement integrity

- Set and measure host-specific idle and per-process thresholds. Record competing load,
  workload state, versions, commit and relevant processes. Repeat contaminated or
  borderline samples rather than assuming interference was harmless.
- Check a verified readiness signal with a timeout before exercising the measured path;
  record timeout and unexercised paths separately, never as a pass. Interleave variants
  for comparisons and keep process memory distinct from total machine memory.
- Archive fixed-name outputs between phases. Check that the executable and relevant
  source and configuration match the target commit before reusing a packaged build.
- Stop on permission dialogs and obtain the necessary human response. If a stop request
  is clarified, report what stopped, what evidence survived and the next safe action.
- Keep each project's measured suite durations, resource requirements and launch gates
  in its own runbook; update estimates from actual evidence.
