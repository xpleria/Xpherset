# Pitfalls 29, 31, 32, 37: progress measurement traps

classification: [ATTN-PUBLIC]

## Pitfalls: progress measurement

29. **An unweighted progress percentage is a guess wearing a decimal point.** A bare "68% complete" invites agreement and supplies no way to check it. Every component needs a weight, a stated reason for that weight, and a citation to the requirement or plan line it is measured against; the argument lives in the weights.

31. **In a moving tree, a defect that everything downstream will inherit is worth naming now; one inside the layer being written right now is not.** The triage is by *position in the dependency graph*, not by severity. Foundational derivations (roles, identity, ordering) get flagged even mid-flight because every later layer bakes them in; the file currently being typed does not.

32. **The first "how far along?" pass should leave an artifact set behind, not just a number.** A single pass can answer from scratch; the second one cannot. Without pinned weights and a written scoring scale, each snapshot's percentage is re-derived and the drift between them is invisible to the reader — the figure moves because the method moved. Write methodology + snapshots + an issue log + a changelog into a folder you were told you may write in, and diff thereafter.

37. **A flat percentage can be the window's most important finding.** Components already scored 100% absorb fixes without moving the total, so "+3" may be reporting a closed high-severity defect and a latent-bug fix. Lead with what closed, show `was → now` per component, and treat the delta as a trend signal rather than a summary.
