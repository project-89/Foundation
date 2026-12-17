---
doc_id: foundation-continuous-choice-laws-001
version: 1.0.0
last_updated: 2026-12-17
status: verified-local
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-equal-partners-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, causal intervention, oscillator, first passage, coherence capital]
last_sync: 2026-12-17
sync_notes: Local proof handoff only. No registry or shared branch changes.
---

# When can disturbing an unchosen signal change a choice?

Weakening a losing signal cannot change the winner in a race where the
winner keeps exactly the same drive and everyone else receives no more
than before. A real disturbance can affect several participants through
feedback. We proved how to bound that effect and when the original lead
is large enough to survive it.

A change in choice alone does not establish foresight. The next question
is whether the signal conveys something useful about an alternative's later
outcome beyond what ordinary filtering can explain.

## Technical Details & Receipts

### Mode B intake for the Foundation Lean Steward

Local branch `exp/rung31-multiscale-protein-folding`, commit `8068c321242a6097df8c7fcdc1577a23c165e615`.
[EndogenousChoice.lean](../../../Tools/EndogenousChoice.lean) is an isolated
draft. Its namespace is `EndogenousChoice`. This is a conditional
mathematical analysis of already realized drives. It does not formalize
the full nonlinear simulation. No registry or shared trunk changes.

- `history` expands the difference of two traces starting together into
  a weighted sum of input differences. Each weight is the product of the
  shared retention factors after that sample. The retention may exceed 1.
- `common_shift` shows that adding an identical input to two traces
  preserves their simultaneous gap even when their initial states differ.
- `intervention_bound` and `attenuate` separate the intended intervention
  from subsequent feedback. With nonnegative retention a per-step
  residual bound propagates through the same recurrence.
- `upper_attained` and `lower_attained` construct the extreme traces for
  independent rectangular residual intervals.
- `contrast_bound` and `strict_order` give a differential feedback budget
  for a pair of alternatives under an arbitrary common input shift.
- `robust_first_iff` exactly certifies the original winner **and time** in
  a finite prefix under the specified rectangular residual model. All
  earlier upper endpoints must be below threshold. The winner's lower
  endpoint must reach it and all rivals' upper endpoints must be below it
  at the proposed event. The extremes need not be physically reachable
  in a coupled device. For a subset of the box the test remains sufficient.
- `suppression_null` requires the winning drive to remain unchanged and
  every other realized drive to decrease weakly through the event. The
  common input subtraction and nonlinear feedback in the latch invalidate
  any automatic application of this premise.

The [earlier bounds](../partner-choice/laws.md) address terminal scores,
uncertain observations and finite choices. This draft addresses a time
history and a unique first crossing. For a sampled motor trajectory one
can fix a common retention and treat the remaining increments, including
midpoint corrections, as the effective drive. A predictive certificate
would also need an a priori bound on that remainder under intervention.

### Verification

Run `lake env lean -DwarningAsError=true Tools/EndogenousChoice.lean`.
All 10 [axiom reports](axioms.txt) contain only `propext`,
`Classical.choice` and `Quot.sound`.

- Source SHA-256 `d2f49a10cecb7f8a4006b5af532fe2ee51520eab0eb09b11060f632ed9e31c43`
- Output SHA-256 `65e0003563cd8b23a24ddb9308e8338b605326f616517aaa37fe957f1531f547`


### Supplemental readout after grading

[ResistanceReadout.lean](../../../Tools/ResistanceReadout.lean) is a
separate exploratory draft, outside the preregistered bundle. Its
namespace is `ResistanceReadout`. The earlier
[HarmonicReadout](../../../Tools/HarmonicReadout.lean) contains the general
linear inversion. Here the extra parameter is a **ratio**.

- `gap` factors the instantaneous rate difference for the actual planar
  motor. An input common to all three directions drops out. The current
  difference drives the gap and the state multiplies the existing gap.
  This local identity makes no assertion about later performance.
- `recover` identifies the resistance p and speed v from integrated
  angle responses x = v(a − p b), y = v(c − p d) with nonzero speed
  and ad − bc ≠ 0. The capital score never enters.
- `resistance_error` bounds the ratio error by
  ((|c| + P|d|)e + (|a| + P|b|)f) / |dx − by|. It requires |p| ≤ P,
  a nonzero observed denominator, and bounds e and f on the two equation
  residuals. Any interpolation and reconstruction errors must already
  be covered by those bounds. This study measures errors retrospectively.
  It supplies no prospective noise guarantee.

`lake env lean -DwarningAsError=true Tools/ResistanceReadout.lean` passed.
All 3 [additional axiom reports](readout-axioms.txt) use the same allowlist.

- Source SHA-256 `bcc6e453776c1ce2585f63350c2c004db81ca220af367f9d11c57085a6a3f784`
- Output SHA-256 `f9e51cac22f5187dd5d25d7b0f8ee3f10693d839eb98f5d1581e4a2ad4e52da1`
