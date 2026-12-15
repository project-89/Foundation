---
doc_id: foundation-exp-lp100-preregistration
version: 1.0.0
last_updated: 2026-12-15
status: frozen
author: Codex
contributors: []
parent_docs: []
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [Module-100, EXP-LP-100, benchmark, multiscale]
last_sync: 2026-12-15
sync_notes: Pre-run specification for the local Rung 3.1 benchmark.
---

# EXP-LP-100 · Does moving groups of residues help?

The prior benchmark distinguished the reference structure from a small comparison set.
Blind search still missed the reference, especially on longer chains. This test asks whether
collective motion improves the search under a fixed budget. Energy and geometric accuracy
have separate verdicts. A low model energy alone cannot establish a correct fold.

## Fixed scope

The local lock containing this specification, the driver, the C diff and the summary code
precedes the first multiscale run. Development checks use synthetic vectors and published
LP099 control paths only. Use the pinned offline LP099 R2 data and force field. No fitting,
native contacts, learned parameters, fragment libraries or tuning on outcomes. The six
primary targets are 1LE1, 1L2Y, 1FSD, 1VII, 1CRN and 1PGB. The last three form the long panel.
Score the same 1PGB predictions against 2GB1 as a secondary reference. These are familiar
targets, so the study measures this panel and does not estimate generalization.

## Interventions and controls

Living arms use the evolving CliffordCLR couplings of LP099. Frozen and zero-coupling
arms are baseline controls only. Keep the original gradient clipping, exchange rule,
coupling update, selection, temperature schedule and backtracking. Module 100 proves
a Cartesian chord identity and balance for symmetric proposals and replica swaps.
The implementation here uses torsion pivots. A pivot can move downstream residues.
The hybrid optimizer includes coupling equilibration and noisy steps. No equilibrium,
global folding-time guarantee or observed 6-fold or 216-fold speedup is assumed.

**Blind search.** The C search receives sequence indices and initializes an extended chain.
Use seeds 20000–20007 in every arm. Use eight replicas, the same two cold replicas for
candidate tracking and one final polish. The budgets below apply to each seed of each arm.
Backtracking can change the actual number of energy evaluations. Record rejections,
exhaustions and completed steps. No arm receives additional proposals, restarts or tuning.

| Length | Sweeps | Pivots per replica per sweep | Noisy steps per replica per sweep | Polish cap |
|---|---:|---:|---:|---:|
| 12–28 | 260 | 22 | 6 | 800 |
| 36 | 180 | 16 | 5 | 600 |
| 46–56 | 120 | 16 | 5 | 600 |

In multiscale arms replace every even-numbered pivot slot (zero-based) with a shared
Gaussian pair of increments to consecutive phi and psi angles. Use four sites in the
first third, two in the middle third and the original proposals in the last third.
Scale each increment by the inverse square root of the block length. Choose the start
uniformly among eligible offsets via the LP099 integer generator. Use the stage index
`floor(3 * sweep / sweeps)`. Record attempts and acceptances separately at each scale.

Run multiscale Living, matched K=0, matched Frozen-Hi, matched Frozen-DM (0.68) and
matched shuffled-sequence Living. Also rerun the original Living and K=0 schedules.
LP099 already had adjacent paired twists on the 35% branch. Include a stricter Living
single-site pivot control by dropping the second twist on that branch. Common energies
rescore every returned geometry with the original target sequence at living equilibrium,
including shuffles. Never use the common score or reference to steer a trajectory.
For each arm select the minimum internal final energy across seeds, breaking ties by
smaller seed. Report minima of common energy and of RMSD separately. The latter is an
oracle diagnostic. Use proper Kabsch Cα RMSD and the LP099 GDT proxy (mean fraction
within 1, 2, 4 and 8 Å under that one alignment). It is not independently optimized GDT-TS.

**Kink recovery.** Reproduce the LP099 five-residue perturbation of the reference for
the first four targets. All arms see the same initial torsions. Pair seeds 9000–9011
within target. Use 3,200 annealed steps and up to 700 polish steps per trial. The first
third uses mobility `I + P₂ + 2P₄`, the second `I + P₂` and the final third the identity.
Project phi (excluding its fixed first entry) and psi separately on disjoint groups of
four. Leave incomplete groups and omega unchanged. Apply the positive square root of
the mobility to Gaussian noise before adding it to the clipped drift step. Check both
operators on the coordinate basis. Run the five matched arms and the LP099 Living and
Frozen-Hi controls. Score recovery against the original reference. These starts use
reference information and supply no evidence of blind prediction.

**Decoy recognition.** Regenerate the LP099 panel of 32 trans-peptide decoys per primary
target. Give each decoy and the native structure the identical 300-step K=0 polish.
Score the same bank by living equilibrium, both frozen controls, K=0 and eight shuffled
sequences. Store the reference energy first, then the decoy energies. Use population
standard deviation with the LP099 floor of 1e-9. Rank equals one plus the number strictly
below the reference. All Living samplers share the identical equilibrium score. This is
a reproducibility check and cannot show an effect of the new search method.

## Seven fixed decisions

1. Repeat all LP099 G08 thresholds with multiscale Living against the original K=0
   schedule. On each primary target require lower minimum common energy, no accepted
   polish energy increases above 1e-12, and mean pooled annealed fraction above 0.95.
   This last diagnostic pools engagement across the two cold replicas and polish, then
   checks endpoint couplings. It cannot establish continuous suppression in a selected
   trajectory. As in LP099, empty pools score one. Also require 1LE1 best RMSD below
   3.8 Å and best GDT above 0.50, 1L2Y best RMSD below 4.5 Å and selected RMSD below 4.8 Å.
2. Repeat decision 1 with the matched multiscale K=0 control.
3. On every long target require strictly lower minimum common energy than both original
   Living and matched K=0.
4. On every long target require both lower energy-selected RMSD and higher energy-selected
   GDT than original Living.
5. On each kink target require at least seven of twelve paired RMSD wins against each of
   original Living and matched Frozen-Hi, and at least seven improvements exceeding 0.5 Å
   from the initial perturbation. Ties do not count.
6. Require rank one and a living Z-score strictly below −3, K=0 and the mean shuffled
   Z-score on every primary decoy panel.
7. Require zero polish violations across blind and kink trials in all arms.

Keep every failed decision. These are descriptive, conjunctive criteria. No inferential
p-values, independence of same-sequence references or aggregate success probability
are claimed. Require exact LP099 baseline parity on the recorded comparison fields,
recompute every summary from the rows and compare complete deterministic JSON bytes
in an independent run. Record the clean Git revision and input hashes in each result.
