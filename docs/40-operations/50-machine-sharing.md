# Machine sharing

classification: [ATTN-PUBLIC]

- **Scope:** How should local model runs share a machine with other work?
- **Keywords:** machine, GPU, CPU, night shift
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** owner content rules, 2026-12-13; live setup inventory I1, section 3.

Last verified on Hermes v1.0.2 (2026-12-13).

Sources: owner's crew skill and owner's office skill. The office coordinator books exclusive slots when heavy or timing-sensitive work could interfere across projects. Ordinary editing, documentation and git can run in parallel; a quiet-CPU slot may impose stricter restrictions, including on engine tests. Each project supplies its heavy-work list, durations and start gates.

Before starting, check processes and trace unexpected work to its owner; never stop another team's work yourself. Notify affected participants when the slot is taken and release them immediately when the run ends, before analysing results. Relay holds and releases to agents whose active work is affected. Record overlap and retake sensitive measurements where needed.

Unload local models after each run and verify resources were released. Offer long, non-urgent runs for the 00:00–07:00 night window; set a hard stop, check the machine is quiet and arrange a morning report. A gateway restart may kill even waiting jobs. See [local models](../80-model-selection/90-local-models.md).
