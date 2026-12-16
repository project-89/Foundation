---
doc_id: foundation-port-return-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-prospective-dynamics-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, remote response, flexible contacts, refinement]
last_sync: 2026-12-16
sync_notes: Local exploration and deterministic replay only. No change to the proof registry.
---

# What came back after a small nudge?

## Story Emerging from the Data

A strong contact can give way if the structure behind it is flexible. We asked
whether a nudge could reveal that hidden support, and whether moving the part
that yields more would improve a protein's shape.

**The nudge found the flexible side. Choosing that side did not reliably help
the fold.** In the small test, we switched the supports at the distant ends
while leaving the nearby contacts alone. The earliest motion looked the same.
The difference appeared only after the disturbance had time to get there and
back. Reversing which returning motion reached our selector could reverse its
choice. We supplied the nudge and the selector.

We then built a network from each displaced protein backbone. The pulse was
excellent at predicting which part of that network would move more under a
longer push. Ordinary elasticity picked the very same places. The signal says
something useful about **where movement is easy**. It says little about
**which movement will replace a strained contact with a better one**.

We checked how far better selection alone could have taken us. Even choosing
with the measured structure in hand barely improved the close starting shapes.
Our proposed turns were small and all were already favorable at the start.
A better next test would give a crowded contact room to let go and a different
partner room to settle. First establish that those alternatives actually exist.
Then ask if the early motion distinguishes their consequences.

## Technical Details & Receipts

### What passed

The [locked protocol](protocol.md) and source at
`17d1e5e588315e2aa5318f3124f3c1ff50a602ee` define the decisions. This is a
development study of a synchronous oscillator model and an external physical
continuation assay on previously examined, reference-derived perturbations.
The original sequential folding optimizer was kept separate from the local
transmission test. No neural network, native-contact reward or reference
geometry entered predictions. No independent generalization, autonomous
planning, experimental flexibility or sequence-only folding is claimed.

| Preregistered decision | Result | Evidence |
| --- | --- | --- |
| Wide-contrast return and use | Pass | Winner reversed in 4/4 pairs. Living and sham 8/8, suffix swap 0/8, cut 4/8. |
| Smaller toy regret from living feedback | Fail | All 24 choices matched fixed, open-loop and static elasticity. |
| Panel compliance prediction | Pass | 144/144, lower regret than local stiffness and one-hop clamp. |
| Panel delayed energy | Fail | 68/144, below the required majority despite slightly lower mean regret than greedy. |
| Panel feedback advantage | Fail | Fixed, open-loop and static elasticity reproduced every living choice. |
| Panel structural restoration | Fail | No near target beat greedy on mean RMSD. |

### Distant support and delayed response

The [synchronous simulator](../../../Tools/port_lattice.py) evolves a scalar
phase per site and alignment-dependent bond strengths. A distinct driven phase
accumulates the difference in port motion. At each distance d = 1, 2, 3, 4,
a changed pin at the far end first affected the common pulse at step 2d+1.
A changed initial condition at the far end reached the port at d. All 96
channels, including reflected duplicates, exhibited each expected onset above
1e−12. The [independent scalar implementation](../../../Tools/port_audit.py)
found no earlier difference and matched the printed traces and audits to a
maximum absolute error of 4.00e−14. The numerical check concerns these discrete
chains. It does not extend the linear remote-return theorem to all nonlinear
systems, or imply a waiting interval in continuous time.

All 12 paired support exchanges reversed which arm yielded more during the
separate sustained-load assay. Each contrast contributes two worlds, with
reflections used only to check symmetry. Peak driven port angle was 1.742 rad.

| Choice rule | Correct of 24 | Mean compliance regret |
| --- | ---: | ---: |
| First local step or initial local stiffness | 12 | 1.00154 |
| One-hop clamp | 14 | 0.64569 |
| Living pulse | 20 | 0.00296 |
| Frozen pulse, aligned replay, or static elastic solve | 20 each | 0.00296 |
| Paired late signal swap | 4 | 2.02704 |

Paired-world substitution supplies the other world's input to a designed
selector. The early histories are identical, so reproducing the other choice
is built into that intervention. The informative comparison is with separately
loaded copies. A wrong choice can have tiny regret when the loads are similar.
Swapping a late trace demonstrates causal use in the installed readout only.

### The role of changing bonds

For an initially aligned edge, `cos(δ) = 1 − δ²/2 + O(δ⁴)`. The incremental
effect of the pulse on the CLR update starts at second order in phase
difference. The aligned trajectory can still change K substantially. Its
open-loop replay retains that drift while removing feedback from the pulse.
The extra change in K multiplies `sin(δ)` in the phase force. Thus for this
smooth finite-horizon setup the incremental phase effect starts at cubic
order near alignment. This local expansion explains why a living trajectory
can look very close to the open-loop trace. It is not a bound at arbitrary
amplitude or around a prestrained state.

The largest absolute pulse difference between living and replay was 2.18e−5
rad in the toy and 2.55e−5 rad on candidate graphs. No binary choice changed.
In a fixed linear pinned network the time integral of the free impulse
response and the static displacement under a constant force are related by
the inverse stiffness matrix. The pulse and load comparisons therefore share
a strong mechanical explanation. The static control has access to the whole
network. The pulse readout uses only the two port histories.

### Transfer to the protein panel

The [mechanical fork](../../../Tools/port_moves.cpp) starts from identical
packing histories. It supplies two disjoint width-4 crankshafts, with signed
0.5° turns chosen by instantaneous cost. The network receives one scalar
port at the center of each proposed turn, without a representation of the
actual turn direction, donor geometry or a future partner. The
[worker](../../../Tools/port_panel.py) seals its predictions. All approaches
are graded on the same pair of subsequent living, full-exchange relaxations.
A third branch holds still at the first opportunity. It continues to relax.

| Predictor | Higher simulated compliance | Lower final energy | Lower final Cα RMSD |
| --- | ---: | ---: | ---: |
| Initial local stiffness | 124 | 68 | 61 |
| One-hop clamp | 130 | 70 | 63 |
| Living pulse | 144 | 68 | 67 |
| Frozen pulse, aligned replay or static solve | 144 | 68 | 67 |
| Immediate greedy gain | 73 | 71 | 78 |

Denominator 144 starts, half near and half far. The last pulse frame had
mean phase participation 30.88 sites, with 71.69% of squared amplitude
beyond the immediate neighborhood. This is spread on a modeled graph.
The more compliant port is defined by a separate force on the same graph.
There are no experimental mobility labels. The downstream energy and
structure comparisons are the tests of transfer.

The pulse and greedy rule differed on 71 starts. Of those, the pulse gave
30 closer and 41 farther endpoints. The immediate energy winner lost on
73 later energy comparisons. In that subset the pulse found 34 of the 73
better alternatives. Overall mean energy regret was 0.15238 for living,
0.15482 for local and 0.15947 for greedy, in inherited score units. The
living selector also picked the smaller size-normalized error on 66/144.

**Near starts.** Values are mean aligned Cα RMSD in Å. Each row uses 24
starts per target. A negative change means refinement.

| Target | Start | Hold first | Greedy | Pulse | Pulse Δ | Improved vs start |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | 2.32461 | 2.32095 | 2.32078 | 2.32194 | −0.00267 | 15 |
| 1CRN | 2.88241 | 2.88713 | 2.88716 | 2.88743 | +0.00502 | 9 |
| 1PGB | 2.86846 | 2.87601 | 2.87176 | 2.87462 | +0.00616 | 10 |
| Pooled near | 2.69183 | 2.69470 | 2.69323 | 2.69466 | +0.00284 | 34 |

The 72 far starts averaged 5.62838 Å initially and 5.63339 Å after the
pulse choice. Detailed band, size, per-target and failure-subset results
are in [results.json](results.json). Repeated starts on the same proteins
do not give independent protein-level replication.

### How much could any selector gain?

This [post-hoc ceiling audit](ceiling.json) uses reference answers exclusively
for analysis. It leaves the registered gates unchanged.

- On the 72 near starts the mean absolute difference between the final
  alternatives was 0.00557 Å. Choosing the closer endpoint with perfect
  hindsight would change mean RMSD by −0.00108 Å, or −0.00156 Å if allowed
  to choose hold as well. Across all 144 the better of the two turned
  endpoints still averaged +0.00073 Å relative to the start.
- Even the lower final energy picked the nearer endpoint on only 33/72 near
  and 67/144 total. The measured endpoint and the score can disagree.
- Across the panel 0/288 imposed turns were uphill, despite permission.
  Each pair was preselected by a downhill-biased scan. The trial cannot
  settle whether a temporary increase in cost enables escape.
- Among 144 selected outcomes 58 lost at least one initial group contact
  at the 0.5 threshold. Only 11 showed a lost contact with a new partner
  on a shared endpoint. The final thresholded contact sets differed between
  the alternatives on 61 starts. These are geometric events at sampled
  checkpoints. They confer no claim of kinetic barrier crossing.

**Next falsifier.** Find mechanically distinct routes before judging a
selector. Pair a contact-preserving motion with a concerted release and
replacement, matched for travel and local strain. Measure whether later
partners differ while immediate forces and strengths are matched. Use
prestrained, direction-sensitive probes, a full instantaneous geometry
control and aligned replay. A response that predicts only softness would
fail again. Establish the availability of better endpoints on separate
development data before locking a fresh test.

### Receipts and reproduction

- [Inputs and source manifest](source.json) with `pre_run_bundle_sha256`
  `db3b86e5e017e042c4cf14c56bdac12020ad81ea4219b6e46fc0778079a7fc56`.
- [Pulse traces](toy.json.gz), [independent load trials](loads.json.gz),
  [panel choices](choices.json.gz), [ungraded continuations](endpoints.json.gz),
  [post-seal geometry](geometry.json.gz) and [registered summaries](results.json).
  Every payload has a SHA-256 sidecar. Two clean runs at the lock matched
  byte for byte across all 14 original files, including sidecars.
- [Independent structural grader](../../../Tools/port_structure.py),
  [summary reconstruction](../../../Tools/port_results.py) and
  [hindsight calculation](../../../Tools/check_port_ceiling.py).
  No source or result was pushed. No program claim or Lean registry edit.

From the prepared Foundation checkout with Python 3.11.2, NumPy 2.3.5,
SciPy 1.17.0 and Apple Clang 17, verify the saved run at the results commit.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
p=docs/audits/port-return
python Tools/port_study.py check "$p"
python Tools/check_port_ceiling.py "$p" | cmp - "$p/ceiling.json"
(cd "$p" && shasum -a 256 -c ./*.sha256)
./foundationctl check --strict
```

For a full byte replay use the clean source commit above with the same
environment and a fresh ignored destination. Each run refuses to overwrite
an existing destination. Compare the original output files with those in the
results commit, excluding the post-hoc ceiling and narrative.

```sh
python Tools/port_study.py run .lake/verification/port-replay-a
python Tools/port_study.py run .lake/verification/port-replay-b
diff -qr .lake/verification/port-replay-a .lake/verification/port-replay-b
```
