---
doc_id: foundation-equal-partners-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: preregistered
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-partner-choice-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, partner choice, noisy observation, coherence capital]
last_sync: 2026-12-16
sync_notes: Separate follow-up to the failed strongest-contact test.
---

# Remove the strongest contact shortcut

On the earlier panel, the strongest partner was always best when any
exchange was worth making. We now give all candidates the same starting
strength and change the hidden supports behind them. We want to know
whether predicting their motion helps choose between real alternatives.

## Technical Details & Receipts

This separate study was designed after the
[initial result](../partner-choice/README.md). The original failed gates
stand. Reuse the [entire scoring and physics protocol](../partner-choice/protocol.md),
including the nudge on the same state, complete structural C, coarser forecast,
horizon, tie convention, controls, numerical checks and every gate. No sweep,
calibration fit or adaptive selection. The earlier equal-strength subset had
no wins. This panel deliberately extends the common strength range and
covers mobile supports, including cases where moving fast comes with a
stronger pin. It is a designed test, not a representative population.

The [new driver](../../../Tools/equal_partners.py) changes the panel and
noise seeds and adds controls. Use all 162 cases from the factorial design
below with all 6 permutations per triple, yielding 27 groups. Set b equal
at all 3 sockets. Every strength and seed differs from the previous grid.

```text
common b  2.85, 3.45, 4.05
seed      1.25, 1.50, 1.75
(v,p) A   (.72,.015), (1.05,.05), (1.45,.14)
      B   (.65,.012), (1.1,.09), (1.55,.28)
      C   (1.2,.018), (1.2,.08), (1.2,.16)
PCG64     shuffle 86211, sensor 16361
```

The direct strength rule now ties and takes the first tip. Add lowest
inferred pin and greatest observed final tip displacement with and without
the same favorable hindsight veto. Score both added gates separately.

- Added shortcuts requires strictly less mean regret than both new rules.
- Local veto requires strictly less mean regret than each of first tip,
  fastest, combined drive, lowest pin and largest observed displacement
  when each is given perfect hindsight about whether to hold. This asks
  whether a projected trajectory adds beyond those local summaries.
- Keep the original partner gate, which additionally compares against
  single-objective long projections with hindsight vetoes. Apply 1e−9
  superiority tolerance throughout. No pooling with the previous study.

A performance claim about partner identity requires the original
opportunity and choice gates and the local-veto gate together. Retain all
outcomes. Group permutations are dependent. The model supplies the
alternatives and the same external actuator. The formal safety condition
still needs certified error bounds and does not follow from accuracy.
