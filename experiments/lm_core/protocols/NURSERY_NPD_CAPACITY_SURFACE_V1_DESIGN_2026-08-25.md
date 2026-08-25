# Nursery NPD Capacity Surface V1 — frozen design

Status: frozen design for creditless mechanism calibration. No result existed when this text and
`LMHYP-0031` were committed. Calibration may select one scaffold gain; only a selected gain may enter
a later fresh-seed qualification. A null calibration terminates this mechanism without touching the
reserved qualification seeds.

## Question

At fixed physical size and coupling budget, does a deeper *nested coupling geometry* raise the number
of distinct associations that one reciprocal oscillator carrier can retain as robust, cue-withdrawn
phase-locked modes under sequential writes?

This is not the old deep-substrate horizon/routing experiment. That quenched 2-D-torus experiment
realized a structural depth ladder but found depth-neutral relaxation memory and decreasing routing
separation. This assay uses the newer Nursery shared-carrier vehicle and reads durable sequential
association capacity directly. A positive result here would be vehicle-specific evidence, not a
reversal of the older result or a theorem that NPD implies capacity.

## The distinction that must survive the run

`NestedAddressCount` gives a conditional representational ceiling: tier branching can multiply the
number of addresses. It does not say those addresses are reachable, distinct settled modes, robust to
noise, or retained after learning. Therefore the rig records two different things:

1. **Pre-write scaffold tier depth** — a frozen, label-free connected-component trace of the weighted
   coupling scaffold at two fixed thresholds. This is the treatment. It is named
   `scaffold_tier_depth`, not silently equated with canonical phase-state NPD.
2. **Robust sequential capacity** — the largest uninterrupted write prefix for which every stored
   association remains autonomously recallable and clears all gates below. This is the outcome.

No scalar depth, eigengap, spectral entropy, effective rank, or fingerprint count is itself storage
capacity.

## Fixed substrate and four matched arms

Every arm has 32 oscillators, the same 16-input/16-output boundary, exactly 128 undirected edges,
degree 8 at every node, three scaffold edges of weight `high`, three of weight `mid`, and two of weight
`low` at every node. Thus every arm has exactly the same edge-weight multiset, node-strength vector,
L1 mass, Frobenius mass, integration schedule, noise, write count, and readout. A seed-derived physical
relabeling is shared by all arms and is independent of the association codebook.

- `flat`: one connected high-weight ring, with no high-threshold component split.
- `shallow`: high and mid edges remain inside two 16-node halves; low edges join the halves. The
  threshold trace is `2 -> 2 -> 1`, collapsed to depth 2.
- `deep`: high edges form eight four-node blocks; high+mid edges form two 16-node halves; low edges join
  the halves. The trace is `8 -> 2 -> 1`, depth 3.
- `scrambled`: deterministic degree-preserving double-edge swaps are performed separately within each
  weight class, preserving degree and per-node strength exactly while destroying the nested placement.
  It must realize depth 1 or the calibration is invalid.

The weight ratios are fixed as `high:mid:low = 1.5:0.75:0.25`. A calibration gain multiplies all three
weights equally. The allowed gain grid is `[0.01, 0.025, 0.05, 0.1]`; every arm receives the same gain.

## Carrier, codes, writes, and readout

- The carrier is a finite reciprocal noisy phase system. Coupling is exactly symmetric with zero
  diagonal throughout.
- The scaffold is immutable. A symmetric plastic residual begins at zero and may update only the 128
  declared edges. A sparse substrate is never allowed to densify.
- Ten deterministic supplied source/target phase-code pairs are generated independently of topology.
  Candidate codes must pass the frozen pairwise circular-coherence ceiling `<= 0.45`.
- Associations are written once in the frozen ordinal order 0 through 9 using the same centered
  signed-nudge contrast, noise bank, learning rate, decay, and conflict-protection rule in every arm.
- After every committed write prefix, all stored associations are queried. The source drive is brief
  and then removed. Two ordinary and two perturbed release replicates are used; the perturbed family
  receives a frozen `0.35 rad` state perturbation immediately before autonomous release.
- The output is decoded only from the terminal physical output phase pattern against the frozen target
  codebook. The scaffold label, component membership, and association ordinal are unavailable to the
  decoder.

## Operational capacity gates

At prefix `p`, all of the following must hold. The robust capacity is the largest uninterrupted prefix
from 1 for which every earlier prefix also passed:

- pooled autonomous fidelity across all stored associations and both query families `>= 0.80`;
- worst-association fidelity `>= 0.50`;
- perturbed-family pooled fidelity `>= 0.75`;
- maximum loss from an association's first post-write fidelity `<= 0.25`;
- mean cue-withdrawn PLM phase-lock score `>= 0.85`;
- mean winning-code margin `>= 0.05`;
- queries leave scaffold and plastic residual byte-exact;
- the unwritten carrier's pooled decode fidelity is `<= chance + 0.10`;
- an association-shuffled target control is `<= chance + 0.10`.

The full prefix surface is always emitted. Later recovery cannot erase an earlier prefix failure.

## Calibration, selection, and untouched qualification seeds

Calibration seeds are exactly `2026082501` and `2026082502`. For each allowed gain the four arms run one
sequential trajectory per seed. A gain is selectable only if all construction/fairness/null gates pass
and, on both calibration seeds:

- `capacity(deep) >= 5`;
- `capacity(deep) >= capacity(flat) + 2`;
- `capacity(deep) >= capacity(shallow) + 1`;
- `capacity(deep) >= capacity(scrambled) + 2`.

If multiple gains qualify, choose the smallest. If none qualifies, emit `calibration_negative`, select
nothing, and stop. Reserved qualification seeds `2026082531..2026082534` must remain unused.

## Runtime and storage law

Each invocation has a hard 840-second internal alarm and must also be launched with an external
900-second ceiling. Only one compact JSON summary is written with create-exclusive, read-only mode.
No raw trajectories, per-step noise, matrices, checkpoints, archives, or bulk corpus enter Git. The
expected source plus summary footprint is below 1 MiB.

## Interpretation ceiling

A positive calibration licenses only: on this finite simulated reciprocal carrier, one frozen nested
degree/strength-matched scaffold arrangement increased preregistered robust sequential capacity relative
to the matched controls. It grants no exponential capacity, generic NPD causation, topology invariance,
biological memory, autonomous growth, slow-growth advantage, unlimited storage, Nursery-wide, Living
Mind, or capability credit.

A negative calibration means the claimed capacity advantage was not found under the frozen vehicle and
gain grid. It does not prove that all rich substrates or adiabatically grown substrates are capacity
neutral.

## Formal boundary

No Lean edit is part of V1. `NestedDepth` supplies structural depth bounds only. The reviewed off-main
`NestedAddressCount` candidate supplies a representational product ceiling only. A later theorem bridge
would require explicit injectivity into stable reachable modes; conservative split/restriction identities;
positive transverse curvature; and finite composition with a retention-drift bound. Those obligations
must not be inferred from this empirical run.
