---
doc_id: foundation-collective-return-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-collective-return-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---

# Recognizing a shape and moving back to it

We asked whether the model could pick the shape closer to the measured
protein when both choices had similar crowding and strain. We also asked
whether turning a longer stretch of the chain would help it find its way back.

Recognition was mixed. In the comparisons that passed the matching checks,
the score favored the closer shape for one protein, split evenly for
another, and favored the farther shape for the last. Moving larger
pieces failed to bring the chains appreciably closer. Even the clearest
success at picking a shape came with a slight drift away from it.

The model could lower the cost of awkward bends and poorly paired groups
while moving away from the measured shape. Some of the information that
helped it compare whole shapes was held fixed while it moved. The next
test should give the model the same possible moves with either fixed or
freshly calculated exposure to water, and check which directions it chooses.

## Technical Details & Receipts

### What changed

The [original protocol](protocol.md) was locked at `6bdd819d7`, starting
from `70ebe2d5d`. The displaced backbones here **were generated from
measured backbones**. The panel builder and
post-selection checks used the references. The solver never received them.
No native side chains were used. The scoring worker received anonymized
displaced coordinates, sequence, common springs and unoriented pair indices.
All structures, starts, energies, intermediate backbones and choices were
hashed before grading. This is a local recognition and refinement test
with conditional sampling. It supplies no estimate of sequence-only folding.

Each target had 8,192 generated geometries. The first 1,024 cases in each
band were screened. Near means 1.5–3.5 Å and far means
4.5–8.0 Å in properly aligned Cα RMSD. Matching used the same blind,
pure-steric heavy-atom prepack on both sides. The initial assessment reused
those exact states. It is a common static readout for the paired living and
frozen experiments.

The parent update already moves many backbone angles together. We retained it
as **joint** and added three controls on the move itself.

- **Single** changes one φ or ψ and can turn the distal chain.
- **Short** rotates the segment around two fixed Cα anchors with one interior Cα.
- **Block** does the same with 3, 7 or 11 interior Cα atoms. It uses contiguous
  sequence spans without external secondary-structure annotations.

The anchored moves rotate a rigid interior and close exactly. Only the
openings and twists at the anchors can change. All arms
share 3 deterministic rotamer starts, 32 sweeps, 4 backbone opportunities
and up to 10 backtracking slots each. Single, short and block sample the
same number of directional probes per slot. The common 0.4 Å per-step cap is
on raw backbone coordinates. Open moves recenter the chain and anchored
moves keep both ends fixed. Measured displacement is reported separately.
No assumption of equal runtime or equal fitted travel is needed.

### Matching and scope of inference

BB denotes backbone. The balance columns are near-minus-far standardized mean differences for
internal strain, all heavy clashes, local heavy clashes (sequence gap ≤4)
and backbone-only clashes. The last statistic is the largest empirical CDF
gap. The limits are 0.10 in absolute standardized difference and 4/24 in CDF
gap. All panels met the pairwise calipers. Means are only part of the test.

**Original panels** from [the locked run](results.json)

| Target | Near mean Å | Far mean Å | Strain | All clash | Local clash | BB clash | Max CDF gap | Pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1VII | 2.32 | 5.30 | −0.014 | 0.030 | 0.018 | 0.032 | 0.167 | yes |
| 1CRN | 2.80 | 5.93 | 0.003 | 0.018 | −0.057 | −0.333 | 0.333 | no |
| 1PGB | 2.59 | 5.88 | −0.013 | 0.307 | 0.022 | −0.158 | 0.292 | no |

The 1CRN and 1PGB primary samples are exploratory. Their individual pairs
were close but the distributions remained uneven. The original shared
gates therefore fail. They cannot be repaired by replacing those rows.

**Separate check on unused pairs** from [the second run](reserve/results.json)

| Target | Near mean Å | Far mean Å | Strain | All clash | Local clash | BB clash | Max CDF gap | Pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1CRN | 2.88 | 5.63 | −0.012 | 0.008 | −0.011 | −0.025 | 0.167 | yes |
| 1PGB | 2.87 | 5.95 | −0.004 | 0.029 | −0.071 | 0.011 | 0.167 | yes |

The [second rule](reserve-protocol.md) was chosen after inspecting the
primary **matching diagnostics**. The assignment and input digest were fixed
before inspecting any primary recognition or motion outcome. The follow-up
source was then locked separately at `1ef498b10`. It reused the
same source pools, excluded the original 48 selected inputs per target,
retained every original threshold, added rank distances and allowed a bounded
swap to balance distributions. It used the same prediction worker. These
additional data are exploratory and concern the same proteins. They cannot
supply independent biological replication.

### Recognition on matched structures

Rows marked **extra** use the previously unused pairs. Entries count how
often the closer shape won out of 24 pairs. An exact energy
tie receives half credit. Local cost is final clash of the common prepack
plus input internal energy. Remaining terms are the fixed environment plus
the polar deficit. The full score is their sum. No polar removes only the
water deficit at fixed geometry. H-bond terms combine the inherited
backbone and directional contact scores. Shielding is the initial
saturating hydrophobic term. Individual terms are diagnostic readouts.
These tests do not isolate a particular network topology or remove differences
in overall compaction.

| Target | Local | Remaining | Full | No polar | Polar | H-bond terms | Shielding |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1VII | 9 | 12 | 12 | 13 | 7 | 10 | 19 |
| 1CRN | 11 | 13 | 13 | 16 | 1 | 14 | 19 |
| 1PGB | 7 | 12 | 12 | 14 | 2 | 12 | 20 |
| 1CRN extra | 12 | 7 | 7 | 17 | 6 | 13 | 17 |
| 1PGB extra | 9 | 19 | 19 | 21 | 5 | 18 | 17 |

The gate required full and remaining scores above half, and full above
local. No shared claim passed. The 13/24 original 1CRN result meets that
arithmetic rule but fails distribution balance. Only extra 1PGB passes both
balance and recognition. Its 19/24 full wins compare with 9/24 local.
1VII is evenly split. On extra 1CRN, omitting the polar deficit changes
7/24 to 17/24. This is a diagnostic on saved states, with no rerun or
retuning. It gives no estimate of the consequences of removing the penalty
during the dynamics.

Mean energy difference, far minus near. Positive values favor the closer
shape. Gross B and credit are the two parts of the polar charge
`1.6 Σ[B − min(B,I)]`. Credit carries its negative sign. Burial is the separate
inherited environment term. Other includes Flory, Debye, salt and remaining
signed contacts. Components are rounded after calculation.

| Target | Local | Gross B | Credit | H-bond terms | Shielding | Burial | Other | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1VII | −0.01 | −2.56 | 1.21 | 0.59 | 0.37 | 1.00 | 0.55 | 1.16 |
| 1CRN | −0.01 | −7.92 | 2.53 | 1.92 | 0.43 | 2.67 | 0.70 | 0.31 |
| 1PGB | −0.06 | −9.77 | 2.22 | 2.89 | 0.51 | 3.29 | 0.32 | −0.61 |
| 1CRN extra | 0.00 | −4.44 | 0.35 | −0.44 | 0.20 | 1.65 | 0.32 | −2.36 |
| 1PGB extra | −0.11 | −10.27 | 4.40 | 7.48 | 0.52 | 3.20 | 0.04 | 5.26 |

The extra 1CRN near shapes were more compact (mean Cα radius of gyration
10.42 vs 11.58 Å). Credit for internal partners offset only a small
part of the additional polar burial cost. On extra 1PGB the near shapes were also
more compact (10.92 vs 11.94 Å). There the H-bond terms alone favored
them by 7.48 energy units on average, more than the net polar disadvantage
of 5.87. Mean margin and win count address different questions. A few
large margins can coexist with evenly split wins.

### Actual return toward the measured backbone

Δ is final minus input distance. Negative means closer. Each arm selects
its minimum equilibrium score among the three starts. The near sample size
is 24 per target. Median, improved count and moved distance refer to living
dynamics. Moved is the mean fitted Cα distance between start and endpoint.
The last column gives closer-shape wins in the 24 paired comparisons after
relaxation for living / frozen. The registered meaningful-return threshold
requires mean Δ ≤ −0.10 Å, negative median Δ, and improvement on a strict
majority. Paired differences against each living control must also have
negative mean and median with a strict majority of wins.

| Target | Mover | Living ΔÅ | Median ΔÅ | Improved | Moved Å | Frozen ΔÅ | Frozen improved | Near wins L / F |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1VII | single | −0.01513 | −0.00818 | 13 | 0.1787 | 0.00204 | 11 | 13 / 13 |
| 1VII | short | 0.00105 | 0.00112 | 6 | 0.0300 | 0.00052 | 9 | 13 / 13 |
| 1VII | block | −0.00397 | −0.00388 | 16 | 0.0808 | −0.00097 | 13 | 12 / 12 |
| 1VII | joint | −0.00012 | −0.00029 | 13 | 0.0447 | −0.00029 | 11 | 13 / 12 |
| 1CRN | single | 0.00693 | −0.00460 | 13 | 0.1889 | 0.01384 | 11 | 15 / 14 |
| 1CRN | short | 0.00100 | 0.00102 | 6 | 0.0301 | 0.00117 | 8 | 15 / 15 |
| 1CRN | block | 0.00765 | 0.00295 | 11 | 0.1036 | 0.00134 | 12 | 15 / 13 |
| 1CRN | joint | 0.00814 | 0.00746 | 1 | 0.0444 | 0.00649 | 1 | 15 / 14 |
| 1PGB | single | 0.00135 | −0.01329 | 16 | 0.1805 | 0.00280 | 14 | 12 / 13 |
| 1PGB | short | 0.00022 | 0.00037 | 9 | 0.0260 | −0.00034 | 13 | 12 / 12 |
| 1PGB | block | 0.00256 | −0.00367 | 13 | 0.1257 | −0.00011 | 11 | 14 / 14 |
| 1PGB | joint | 0.00043 | 0.00131 | 7 | 0.0386 | 0.00097 | 9 | 13 / 14 |
| 1CRN extra | single | 0.00674 | 0.00525 | 11 | 0.1742 | 0.00772 | 11 | 11 / 11 |
| 1CRN extra | short | 0.00095 | 0.00119 | 5 | 0.0311 | 0.00049 | 7 | 13 / 14 |
| 1CRN extra | block | 0.00327 | 0.00366 | 10 | 0.0914 | 0.00064 | 11 | 12 / 13 |
| 1CRN extra | joint | 0.00820 | 0.00841 | 1 | 0.0433 | 0.00675 | 3 | 7 / 9 |
| 1PGB extra | single | −0.02440 | −0.02873 | 15 | 0.2253 | −0.01516 | 12 | 19 / 19 |
| 1PGB extra | short | −0.00018 | −0.00063 | 14 | 0.0319 | 0.00009 | 13 | 19 / 20 |
| 1PGB extra | block | 0.00379 | 0.00260 | 10 | 0.1311 | −0.00140 | 12 | 21 / 20 |
| 1PGB extra | joint | −0.00153 | −0.00125 | 15 | 0.0447 | −0.00167 | 15 | 19 / 20 |

No panel met the return threshold. In the balanced comparisons living
blocks moved 0.081–0.131 Å on average. Net mean progress toward the
reference was at most 0.004 Å. Even the **largest individual** inward
change under living block moves was below 0.053 Å in each of these
comparisons. On extra 1PGB, living block ranking after motion was 21/24
versus 20/24 frozen. Its mean distance increased while the frozen mean
decreased. Single-angle living moves achieved a larger mean gain there
(0.0244 Å), also below threshold. A single hinge can move an entire tail.
Counting interior residues alone is a poor proxy for actual travel.

**Paired contrasts.** Living block minus the named control. Negative favors
living block. Closer counts strict wins (tolerance 1e−8 Å). Same start counts
identical selected start indices. The final column compares each restart
with its counterpart before minimum-score selection. It is a sensitivity
check on restart selection, with 72 dependent contrasts per row.

| Target | Versus | Mean ΔÅ | Median ΔÅ | Closer | Same start | Common-start mean ΔÅ |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | single live | 0.01116 | 0.00844 | 11 | 20 | −0.00860 |
| 1VII | short live | −0.00502 | −0.00620 | 16 | 20 | −0.00512 |
| 1VII | joint live | −0.00384 | −0.00276 | 15 | 16 | −0.00376 |
| 1VII | block fixed | −0.00300 | 0.00000 | 10 | 18 | 0.00033 |
| 1CRN | single live | 0.00072 | 0.00911 | 12 | 17 | −0.00291 |
| 1CRN | short live | 0.00665 | 0.00346 | 10 | 19 | 0.00596 |
| 1CRN | joint live | −0.00049 | −0.00077 | 13 | 12 | −0.00114 |
| 1CRN | block fixed | 0.00631 | 0.00000 | 7 | 17 | 0.00587 |
| 1PGB | single live | 0.00121 | 0.01530 | 11 | 12 | −0.00768 |
| 1PGB | short live | 0.00233 | −0.00346 | 13 | 15 | 0.00137 |
| 1PGB | joint live | 0.00212 | −0.00564 | 14 | 10 | 0.00160 |
| 1PGB | block fixed | 0.00267 | −0.00011 | 12 | 17 | −0.00048 |
| 1CRN extra | single live | −0.00347 | −0.00669 | 13 | 18 | −0.00097 |
| 1CRN extra | short live | 0.00232 | −0.00074 | 13 | 16 | 0.00016 |
| 1CRN extra | joint live | −0.00493 | −0.00822 | 17 | 12 | −0.00639 |
| 1CRN extra | block fixed | 0.00263 | 0.00019 | 8 | 22 | −0.00150 |
| 1PGB extra | single live | 0.02819 | 0.02814 | 8 | 17 | 0.00999 |
| 1PGB extra | short live | 0.00396 | 0.00320 | 10 | 17 | 0.00258 |
| 1PGB extra | joint live | 0.00532 | 0.00316 | 10 | 13 | 0.00396 |
| 1PGB extra | block fixed | 0.00519 | 0.00000 | 5 | 17 | −0.00077 |

The living edge required a better paired endpoint by mean, median and
strict majority, plus strictly better recognition. It failed everywhere.
For 1VII the mean block contrast with frozen is favorable at the chosen
starts but reverses sign when averaged across all common starts. Restart
choice matters even at this scale. These are descriptive comparisons of
related structures on the same targets. There are no independent protein
replicates within a row.

### Why some downhill moves went the wrong way

Each row follows living block motion at the selected starts. In / out counts
accepted motions closer to or farther from the reference. Span counts include
all accepted rotations. The remaining columns sum **post-minus-pre changes
on outward moves only**. Lag is the excess energy of a field that has not
reached equilibrium. Measurements bracket the move itself, after rotamer
packing but before the field update.

| Target | In / out | Spans 4 / 8 / 12 | Clash | Polar | Internal | Lag | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1VII | 45 / 51 | 42 / 32 / 22 | −1.00 | −12.74 | −7.08 | −0.58 | −21.41 |
| 1CRN | 45 / 51 | 42 / 25 / 29 | −0.68 | −10.41 | −11.90 | −0.33 | −23.32 |
| 1PGB | 52 / 44 | 13 / 38 / 45 | −1.53 | −30.16 | −7.37 | −1.60 | −40.66 |
| 1CRN extra | 51 / 45 | 53 / 14 / 29 | −2.77 | −10.80 | −11.12 | −0.34 | −25.02 |
| 1PGB extra | 48 / 48 | 18 / 31 / 47 | −10.09 | −27.89 | −7.20 | −0.34 | −45.52 |

For each outward move, remove a single term's change from its observed
energy ledger. A term is necessary for that move if the remaining change
would fail the strict descent test. Counts may overlap. The final column
counts moves for which the polar term is necessary and is the only term
that falls by more than 1e−10.

| Target | Outward | Clash | Polar | Internal | Lag | Only polar fell |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | 51 | 2 | 13 | 4 | 0 | 0 |
| 1CRN | 51 | 2 | 13 | 11 | 0 | 1 |
| 1PGB | 44 | 0 | 11 | 6 | 0 | 0 |
| 1CRN extra | 45 | 0 | 7 | 7 | 0 | 2 |
| 1PGB extra | 48 | 6 | 6 | 2 | 0 | 0 |

Across the three balanced comparisons, 144 of 288 accepted living block
steps went outward. The polar term was necessary for 26 of those steps
and internal strain for 13. Only 2 had the polar term as the sole
decreasing term. The polar term supplied the largest summed drop on 1VII
and extra 1PGB. On extra 1CRN internal strain and polar relief contributed
similar amounts. This arithmetic identifies incentives on the recorded
path. It cannot establish a separate stable minimum or predict a trajectory
under a different energy.

The field evolves under CliffordCLR in the living arm. Both arms use
the same inherited fixed input environment. In particular the additive
hydrophobic reward can affect ordering between inputs but its stepwise
change is exactly zero. The burial levels B stay fixed too, although
partner satisfaction I and hence the deficit can change. A direct next
control would score identical candidate displacements with that environment
fixed versus recomputed. Compare decisions before examining the reference
direction. That separates missing feedback from lack of an available
inward move.

### Formal scope

The [Lean proof](../../../Tools/CollectiveReturn.lean) uses
`E = a(x²+y²) − 2f(x+y) + k(x−y)²` with a > 0 and k ≥ 0. From the origin the
best single-coordinate gain is f²/(a+k), tending to zero as stiffness grows.
The rigid choice x = y = f/a gains 2f²/a. Under ah < 2f ≤ (a+k)h with h > 0,
every single-coordinate move of magnitude at least h fails to improve, yet
(h,h) improves. An infinitesimal coordinate direction can still descend.

For a general block whose internal energy depends on relative offsets,
translation preserves that energy. With nonzero net external translation
gradient g, moving along −g gives instantaneous derivative −‖g‖². This is
conditional on the gradient and the available translation. Fixed-anchor
rotations have different accessible directions. Neither theorem certifies
a restoring gradient toward a measured protein shape.

### Verification

The bounded review covered the main design, then the specific supplemental
pairing question. The first review clarified deterministic restarts and raw
step limits. The second identified a misnamed spring input, fixed before the
supplementary worker ran. All 11 [Lean declarations](axioms.txt) compile with
warnings as errors and use only propext, Classical.choice and Quot.sound.
These are standalone checks. The Foundation registry is unchanged.

Synthetic controls included 132 crankshaft reconstruction checks and 72
full synthetic searches with 288 accepted motion slots. The inherited joint
control reproduced all parent output fields on these synthetic cases.
The [verifier](../../../Tools/return_verify.py) recomputes geometry, intermediate
strain, angular limits, score accounting, contacts and clashes. New motions
are replayed via an independent axis-angle implementation. Matching is
re-solved from recorded input costs. Trajectories share pre-motion traces
and the paired fields diverge after updates. The separate
[post-grade check](../../../Tools/check_collective_return.py) uses another
rigid alignment, paired counts and empirical CDFs, and splits the matched
static score into its signed components.

The original 3,456 trajectories and the additional 2,304 represent
2,880 matched field comparisons and 23,040 backbone opportunities.
Both full output directories matched their clean replays byte for byte.
Independent verification files were also byte-identical. The largest study
reconstruction error was below 1.3e−11 and the axis replay error below
1.5e−14. The largest discrepancy in the additional alignment and summary
check was below 1.6e−14. The strict Foundation check passed at the original
source lock.

### Reproduction and receipts

| Record | Original | Unused pairs |
|---|---|---|
| Clean source | [6bdd819d7](source.json) | [1ef498b10](reserve/source.json) |
| Anonymous inputs | [Inputs](inputs.json.gz) | [Inputs](reserve/inputs.json.gz) |
| Sealed decisions and trajectory hashes | [Choices](choices.json.gz) | [Choices](reserve/choices.json.gz) |
| Individual endpoints and moves | [Graded](graded.json.gz) | [Graded](reserve/graded.json.gz) |
| Decisions and summaries | [Results](results.json) | [Results](reserve/results.json) |
| Independent check | [Verification](verification.json) | [Verification](reserve/verification.json) |

SHA-256 digests below follow the column order above. Each data file has
its own sidecar. Input provenance and the complete file lists are in
the source manifests.

```text
Original source bundle  158bece4804135a22faca8a24440c6e103b13a0dcab484b19eec1fdfd29df6c9
Original choices        d88690c82380c0038bf2835132cd61620a9b73ad987d2739b6b9f43ca49ed366
Original results        8048546cd7b2d06ab75a9c850c2622928796209d08a0c79fbd073aedf4d36c70
Extra source bundle     379ab7c8685a45d0b4c2827e99bbd681340df1cb92220e46d368d3a6d449549c
Extra choices           3a1869879aa160278dd19ac43b8237e4a1c758ec2010f1cd1ce7f38e89a91b00
Extra results           dfdbfa56fec3f090d33cd6d140ce7476b1e8a0dede82149c118e40cd3daf2b02
```

The manifests include the current commit. For byte comparison run each
stage at the indicated clean lock, from the Foundation root with the same
ignored output parent. Python 3.11.2, NumPy 2.3.5, SciPy 1.17.0 and Apple
Clang 17 were used. The second stage reads the original committed pools.
The full replays and their checks use distinct destinations.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
mkdir -p .lake/verification
d=$(mktemp -d "$PWD/.lake/verification/return-replay.XXXXXX")
export TMPDIR="$d"

# At 6bdd819d7
python3 Tools/return_study.py "$d/primary"
python3 Tools/return_study.py "$d/replay"
diff -qr "$d/primary" "$d/replay"

# At 1ef498b10
python3 Tools/return_reserve.py "$d/reserve"
python3 Tools/return_reserve.py "$d/reserve-replay"
diff -qr "$d/reserve" "$d/reserve-replay"
for r in primary replay reserve reserve-replay
do
    python3 Tools/check_collective_return.py "$d/$r" "$d/check-$r.json"
done
cmp "$d/check-primary.json" "$d/check-replay.json"
cmp "$d/check-reserve.json" "$d/check-reserve-replay.json"
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
lean -DwarningAsError=true Tools/CollectiveReturn.lean
./foundationctl check --strict
```
