---
doc_id: foundation-water-response-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-collective-return-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, solvent, recognition, refinement, gradients]
last_sync: 2026-12-16
sync_notes: Local fixed-archive study. No registry changes.
---

# Can a changing water environment bring the chain back?

A shape can score well in a comparison yet move away from the measured
shape when allowed to relax. We will check whether giving the moving
chain feedback about exposure to water helps it choose better directions.
We will also check whether a penalty for buried groups without partners
gets in the way. Either change could make the result worse.

## Technical Details & Receipts

### Sample and scope

Local follow-up to `166b7dbdd` on the exact 24 balanced pairs per target.
Use the original 1VII and the disjoint follow-up 1CRN and 1PGB samples from
[collective return](../collective-return/README.md). No rematching or new
draws. The configurations and prior outcomes are known. This comparison is
prospective for the new dynamics, exploratory on the same three proteins.
The initial geometries are reference-derived perturbations. This is no test
of folding from sequence. Raw files, failed runs and all controls stay local.

Shuffle the 144 candidates (PCG64 89310001) and randomize pair order and
orientation. Send only candidate backbone coordinates, sequence, common
springs and anonymous pair indices. No target IDs, labels, native contacts,
native coordinates or native side chains reach the worker. No neural model.
Verify the input pins. Hash all endpoints, scores, motion histories and
decisions in a separate process before grading or inspecting the old
trajectories. Keep the original recognition and motion panels unchanged.

### Matched intervention

Run all 16 combinations of single open torsion / two-anchor block,
held / fresh solvent, frozen-high / living CliffordCLR and full / omit.
**Full exchange is primary.** Omit is a separate prospective diagnostic
from the first rotamer sweep through selection. It drops just the explicit
1.60 Σ max(B−I,0) term, retaining the CLR credit min(B,I) and the
finite-field excess in search. Do not choose between variants by results.
Also show the initial matched prepack with and without that term, as
a static control. Solvent refresh alone cannot change the starting score.

Every combination shares the parent deterministic 3 starts, 32 alternating
heavy rotamer sweeps, 4 backbone opportunities, sampled directions,
angular limits, 0.4 Å raw step cap, up to 10 backtracking slots and
minimum equilibrium start selection omitting lag. Open moves turn one
φ or ψ. Closed rotations use Cα anchors separated by 4, 8 or 12 positions.
Keep the inherited C++ held full output exactly in both motions and field
laws. No time matching. Score gaps are within pairs, far minus near.
Positive favors near. Exact ties count half and export the first choice.

Use the same phase-averaged implicit solvent geometry (phases 2, 6, 10)
as the previous score. Refresh the site burial B, hydrophobic density
burial and saturating shielding, including its cooperative density. Keep
unrelated background components fixed at input in every arm to isolate
water. A heavy rotamer change at fixed backbone leaves this particular
solvent estimate unchanged. Its actual heavy partner satisfaction I and
clashes change. No explicit diffusion, individual water molecules or
heavy-side-chain-dependent solvent surface is modeled.

For fresh moves add the shell partial at current I,K with the same central
±1e−5 radian probes to the existing geometric slope. For each feasible
trial evaluate the complete active cost with both I and B refreshed,
including finite-field lag. Accept only if it falls by more than 1e−10.
Install the new shell for subsequent packing, field updates, movement
and the terminal equilibrium readout. No rejected proposal changes the
current state. Recompute the same shell for audit on the held path without
feeding it to the solver. Matched frozen K never changes. Living K updates
after each sweep with the current credit, Bessel response and −K/3 decay.

### Decisions fixed before the run

- Primary comparison is fresh versus held **living block** full. For each
  target report all arms' mean and median Δ in proper-fit Cα RMSD (final
  minus input), improved count below −1e−8 Å and fitted travel on the 24
  near starts. Keep paired and same-restart differences. Require negative
  mean and median with a strict majority improving for a directional
  advantage. Meaningful restoration requires that rule, mean ≤ −0.10 Å,
  and paired directional advantage over the held counterpart. Report
  single-angle controls and paired differences to detect motion dependence.
- Count wrong-way accepted backbone moves at the selected starts (step Δ
  above 1e−8 Å). Report accepted, rejected, inward, outward and tied. The
  historical aggregate is 144/288. Require fewer outward, a smaller outward
  fraction among accepted, and no loss of inward count for a reduction.
  Show pooled totals and individual targets. A shared claim requires all
  three targets to pass individually. No pooling of restarts as replicates.
- Recognition improvement needs strictly more wins after relaxation than
  the matched held arm and above half. A living edge needs strictly more
  recognition wins than fresh frozen plus a paired directional advantage
  over it. Report each criterion for both movers. Use the same definitions
  for the diagnostic with no transfer of credit to the primary.
- Mechanism checks compare first choices at identical starts, separating
  switched hinge, same-axis sign reversal and acceptance changes. Reprice
  each saved step at fixed conformers and K using (a) the original shell,
  (b) the shell frozen at that step's start and (c) both endpoints refreshed.
  Count losses of strict descent under refresh, especially on outward
  held moves. These are fixed-step diagnostics. Later paths may diverge.
  A sign change in energy has no necessary relation to reference RMSD.
- Check independent reconstruction of saved geometry, exposure and costs
  within 1e−6, matching, same-start traces, score choices, prior parity and
  independent summary calculations. Require clean source lock, byte-identical
  replay, standalone Lean with warnings as errors and allowlisted axioms,
  and strict Foundation validation. These are descriptive criteria without
  inferential p-values. Trials and steps are dependent.
