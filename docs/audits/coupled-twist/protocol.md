---
doc_id: foundation-coupled-twist-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-elastic-backbone-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, LP100, selection]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison and mechanical proof. No registry changes.
---

# Can local turns rescue a promising shape?

The closest shapes in the last test were crowded and had strained twists.
We will let neighboring parts turn together, limiting movement along the chain.
We will test whether the strain falls, whether the score chooses better shapes
without seeing the answer, and separately whether it recognizes an answer when
one is supplied.

## Technical Details & Receipts

### Sequential seals and scope

Use all [prior](../elastic-backbone/README.md) LP100 endpoints. The archive and the
previous overall result are known. The new intervention is prospective on a fixed
panel, with no new search, neural model, templates, alignment data, sequence edits,
native contacts or parameter fitting. Keep these panels separate.

- Blind generation for 1VII, 1CRN and 1PGB, 24 per target, 8 from each of
  multi, base and frozen_hi. These names identify the original generators.
- Reference-started kink generation for 1LE1, 1L2Y, 1FSD and 1VII, 36 per target,
  12 per generator. Report this secondary panel separately. It cannot establish
  blind generation or escape from a new perturbation.

[Prepare](../../../Tools/twist_study.py) the candidate-only file before the lock
from the prior torsion archive. Strip the six probes and all metadata. Pin the
candidate packet with the source commit. Use the order in contact_panel.jobs.
After a clean entry, launch a separate [worker](../../../Tools/twist_model.py)
with only the three old spring constants and 216 sequence/torsion records.
Inputs to the physics contain no measured geometry, labels, generator or seed.
Serialize and hash every candidate trial before selection. Independently for each
readout, select each start and rank every panel by score alone. Seal scores, start
indices, the complete ordering and all generator-specific picks with the
candidate digest. Ties go to the first in archive order, then earliest start
within a candidate. No probe can be selected. Verify the seal before opening
the prior archive to extract the reference torsions. Run the same arms on the
six rebuilt probes in a fresh process. Only after hashing these predictions
open measured structures and prior answers to grade and check parity.

### Intervention and controls

Keep the [prior mismatch-free chemistry](../elastic-backbone/protocol.md),
ideal initial lengths and bends, LP096-derived spring scales, all local and
nonlocal exclusions, directional backbone and side contacts, charges, burial
and LP099 Ramachandran and ω costs. The pilot inference in the earlier study
grouped the latter two together. Report them separately here because ω stays
fixed and only the φ, ψ component can relax. Keep the undefined initial φ and
terminal ψ convention fixed. Do not change any length. Use the prior discrete
side-chain grid of 12 states and all three shared starts (60°, 180°, 300°).
Each trial has 32 alternating angular sweeps, at most one accepted backbone
step per sweep and at most 10 line-search proposals for each flexible arm.
The budget counts attempts and sweeps, with no matching of runtime.

| Arm | Allowed motion and schedule |
| --- | --- |
| rigid | Prior free_rigid. Side rotations, living strengths |
| bend | Prior free_elastic. Original elastic bend step, living strengths |
| damped | New displacement-limited step with all twists locked, living strengths |
| frozen | Coupled twists and bends with strengths held at the common high initial value |
| local_frozen | Coupled twists and bends with strengths held at each initial alignment's optimum |
| living | Coupled twists and bends with living strengths from the common high start |

The high value is the LP100 root at c=0.88. Permanently zero edges in local_frozen
are absent. Compare all 1,332 rigid and original bend trials including probes against
the prior run. Check exact phases and coordinates and absolute score differences
below 1e−7 for both readouts. Disclose any discrepancy before interpretation.

### Motion law

After the turn sweep at current strengths, [compute](../../../Tools/twist_torques.hpp)
the full angular gradient g including Ramachandran torque and moving side groups.
The [joint step](../../../Tools/twist_relax.cpp) solves the following quadratic
proposal in angular increments q and a free translation t. J is the first-order
Cα coordinate change for an infinitesimal rotation about each current hinge.

```text
minimize   g·q + ½ qᵀDq + 9 Σᵢ ‖Jᵢq + t‖²
```

D uses the inherited spring constants for bends and 10 for twists. The position
weight 18 and twist damping 10 are fixed numerical choices, with no calibration
on the panel. Neither enters the reported energy. Penalizing the **combined**
motion permits nearby rotations to compensate. Eliminate downstream hinge
variables in reverse with a six-component angular and translational velocity
field. Verify the direction against a dense solve with a finite-difference
Jacobian on synthetic inputs. Damped uses the same metric with twist entries
removed. This is a simultaneous damped step, with no exact closure constraint.

Start at scale 1, reduced to cap each bend increment at 0.5° and twist increment
at 2.5°. Project openings to the inherited ±8° domain. Rebuild at each trial.
After removing translation, permit peak Cα movement ≤1/8 Å and RMS ≤1/16 Å
relative to the previous sweep. Accept only a raw energy decrease exceeding
1e−11. Halve on rejection. After 10 failures keep the previous backbone and
the new phases. In living arms, advance every strength simultaneously at
the accepted geometry with the same CliffordCLR update as before,
K′ = K + c I₁(K)/I₀(K) − K/3. Frozen controls skip that operation.

The [Lean law](../../../Tools/CoupledTwist.lean) concerns energy-filtered
proposals and the net geometric guard. It bounds total centered RMS movement
by 2 Å and peak by 4 Å over 32 sweeps under these assumptions. It gives no
native accuracy or convergence guarantee. Verify substep energy monotonicity
including the living decrement 5/6 Σw(ΔK)² with tolerance 1e−7. Trace raw
energy including the movable torsion term in new arms. Constant ω is omitted
from these traces. Legacy traces omit both constant torsional terms.

### Decisions before grading

Use **eq** as primary for all dynamical comparisons. Minimize the contact potential
over strengths at the terminal geometry for scoring alone. Use **matched** as
the replication of the prior finite side-contact readout. Both add full torsion
costs. Each readout selects independently. Do not infer a dynamical advantage
from frozen terminal penalties under matched. For frozen arms the isolated
high-strength offsets are constant within a target. The local frozen arm's
initial strengths can vary by candidate. Keep both results. No result replaces
a missed primary decision.

1. **Relief at fixed identities.** For each target separately fix the nearest
   unrelaxed candidate by Cα RMSD, and also the closest under the prior matched
   bend policy (zero-based 19, 20, 20 in 1VII, 1CRN, 1PGB). Identify the former
   only after sealing. Test both sets independently. Require strictly lower
   φ, ψ cost and clash versus the same starting phase, with final Cα RMSD
   no more than 0.5 Å worse and distant O error no more than 1 Å worse on
   every target. The last tolerances are operational criteria. Report before
   and after, including movement relative to the input and comparisons with
   bend-only controls. Keep ω separate. Measure Cα after a proper rigid fit.
   Use the same 96 fixed directed distant pocket pairs from the earlier
   archive for O RMS in the central residue's backbone frame. Also record
   the final nearest candidate for each arm.
2. **Choice and movement.** For living versus each control, require lower
   selected final RMSD on every blind target for the endpoint gate. To
   isolate choice, require that the living pick is strictly closer than
   the control pick when **both** are evaluated after living relaxation,
   on every blind target. The remaining contribution is movement of the
   control pick. No switch gives zero choice gain. Separately compare
   initial-distance ranks and generator-specific choices.
3. **Ordering.** Score all pairs within the same generator and across
   different generators separately, against final Cα RMSD. Count equal
   scores as half, omit equal distances. Require strictly better concordance
   on every blind target for each comparison and category. Also show ordering
   against pre-relaxation distance, per-generator accuracy, winner and regret
   relative to the best available candidate. Repeat descriptively on kink
   banks. Comparisons against damped isolate twist freedom with the same
   metric. Preserve comparison with the original bend arm.
4. **Recognition.** Require first place on all three blind targets under
   eq and report separately whether prior first place persists under matched.
   Rank is one plus candidate count at or below probe energy. Z is probe
   minus candidate mean divided by population standard deviation. Report
   strict Z improvement over each control across all targets separately.
5. **Living separation.** Require eq first place plus strict endpoint,
   same-generator and cross-generator improvements versus **both** frozen
   schedules on every blind target. Report all components even on failure.

These are descriptive conjunctions, without pooled significance claims.
Record every start, relaxed geometry, terms, traces and null results.
[Recompute](../../../Tools/twist_grade.py) the full grade, repeat the primary
selection and distance calculations with an [independent quaternion
fit](../../../Tools/check_twist_results.py) within 1e−8, and compare all
sealed files and SHA-256 sidecars byte for byte across two clean runs from
the source lock. Pre-run review is limited to one scientific audit and one
verification of needed fixes. Local only.
