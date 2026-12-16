---
doc_id: foundation-collective-clock-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-collective-clock-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, collective-motion, relaxation, observability]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry or folding changes.
---

# How much can the rim tell us about a hidden center?

## Story Emerging from the Data

We asked whether we could learn how fast a hidden center responds by watching
its neighbors move and their connections change. **We could measure its speed
relative to the neighbors in a carefully arranged simulation.** The arrangement
alone left that speed open.

Imagine a wheel whose spokes initially pull equally in opposite directions.
The center has no reason to turn toward any particular neighbor. Its possible
directions still spread out, so the pull that the rim feels from the center
fades. We measured that fading from outside. The speed we recovered let us
predict how the wheel would move after a fresh start in a different arrangement.

There are limits. A few early observations can hide differences in how the
center started. And if everything moves faster while we take pictures more
often, we can get exactly the same pictures. We still need a time reference
to give the speed in physical units.

The result also depended on how we measured the motion. When everything moved
continuously, the center left a trace in how the neighbors accelerated.
With rounded readings, taking pictures too close together could bury that
trace. The next test should use a longer stretch of imperfect observations
and relax the requirement that the initial pulls cancel.

## Technical Details & Receipts

### What changes from the previous calculation

The [phase-clock study](../phase-clock/README.md) supplied internal transition
rates. The [locked primary test](protocol.md) withholds them, lets the neighbors
move and updates every rim link and spoke under alignment-dependent CliffordCLR.
The [direct bond calculation](../../../Tools/DirectPhaseField.lean#L27) gives
the angular dependence. The thermal law, its normalization and the mobility
parameters are modeling inputs. No theorem here selects their physical values.

This is a dimensionless simulation. Four exterior phases respond deterministically
to the mean of a probability distribution on 64 angular sites. The calculation
assumes reciprocal links, no intrinsic drive, unwrapped angles, unit temperature
and known evolution rules. It does not test a single noisy path, a molecular
system or a folding mechanism.

### What the outside can identify

Write $b=h\nu$, $a=h\eta$, $c=h\mu$ for the exterior, coupling and hidden
rate products over the same unknown interval $h$. The initial spoke strengths
are equal. The rim angles are quarter turns apart. The unequal rim links give
a known torque contrast even though the spokes exert zero net field on the center.

1. In the [first exterior update](../../../Tools/BalancedClock.lean#L23),
   $z=(1,-1,1,-1)$ cancels the hidden torque contribution and $z\cdot F=3$,
   where $F$ is the vector of rim torques. Thus $b=z\cdot\Delta u/3$.
   A quarter-turn rim link has zero initial alignment, so $a=4(1-L'_0/L_0)$.
2. Subtract the rim contribution. With $e(u)=(\cos u,\sin u)$,
   $t(u)=(-\sin u,\cos u)$ and $m=\mathbb E[e(\theta)]$, we obtain
   $(\Delta u_j/b-F_j)/K_j=t(u_j)\cdot m$. Two nonparallel directions
   [determine the mean](../../../Tools/BoundaryPhaseObserver.lean#L45).
   The [estimator](../../../Tools/collective_clock.py#L100) uses all four.
   It advances the links from the recovered initial mean before repeating
   the calculation. Its only new data are two exterior phase vectors and
   the first updated value of one rim link.
3. Each synchronous update uses the old state. Over the first thermal interval
   the initial spoke field cancels. The [first angular mode](../../../Tools/BalancedClock.lean#L42)
   obeys $m_1=\exp[-c\,g(d)]m_0$, with $d=2\pi/64$ and
   $g(d)=2(1-\cos d)/d^2$. The preparations have $\|m_0\|=0.3$.
   For nonzero signal, $\mu/\nu=-\log(\|m_1\|/\|m_0\|)/(b\,g(d))$.

A [rescaling proof](../../../Tools/LivingClockScale.lean#L41) covers deterministic
phase and living bond updates. For any $s>0$, replacing $h$ by $sh$ and
dividing every rate by $s$ leaves every product unchanged. In this thermal
model the transition matrix also depends on the speed through $h\mu$.
Even an entire noiseless record leaves this common time scale undetermined.

A complementary [deterministic block result](../../../Tools/CollectiveDrag.lean#L41)
shows that internal reciprocal torques cancel at arbitrary phases. Under the
overdamped law, the drag-weighted mean velocity is total boundary torque divided
by total drag. Equal microscopic mobility $\mu$ gives collective mobility
$\mu/|S|$ against **total** torque on a block $S$. Drag is supplied. Inferring
an unknown drag this way requires observed motion of that site. We do not apply
the deterministic displacement identity to the hidden thermal population.

### Primary results

All five prespecified checks passed. The six calibrations combine three
mobility ratios with two population shapes. Each supplies a forecast for both
`arc` and `split` over 32 updates without corrections. The 12 comparisons
share six distinct target histories. Each target begins with a known uniform
population and uses the same evolution law. This tests transfer across starts
within that law. It cannot establish recovery of an arbitrary hidden state.

Maximum absolute errors across the six calibrations and their forecasts follow.
Only the new readings are rounded. The phase column includes every exterior
node and frame. Link errors are in dimensionless strength units.

| Reading increment | Speed ratio | Phase (rad) | Rim link | Spoke |
|---|---:|---:|---:|---:|
| Unrounded | 3.08e−13 | 6.76e−14 | 2.35e−14 | 1.14e−13 |
| 1e−6 | 0.00003476 | 0.00001565 | 0.00000492 | 0.00000988 |
| 1e−4 | 0.005196 | 0.002160 | 0.000987 | 0.001240 |
| 1e−3 | 0.128551 | 0.252594 | 0.071438 | 0.184878 |

- **Equal speed.** Setting $\mu=\nu$ agrees in the matched case. With
  unrounded observations, the largest phase error was 0.486245 rad for the
  slow center on `split`. Forcing the speeds to agree changes no link rule.
- **Geometry alone.** A common forecast must miss at least one speed by
  0.078027 rad on `arc` and 0.364902 rad on `split`, to the precision shown.
  At each coordinate the midpoint of the largest and smallest outcomes attains
  the minimax absolute error. The sharp floor is half the largest range.
- **Hidden shape.** At each speed the paired starts agreed through exterior
  phase frame 2 to within 2.23e−16 rad. On frame 3 the gaps ranged from
  5.86e−5 to 1.54e−4 rad. The largest later gap was 0.027895 rad.
  Higher angular modes survive the calibration and matter once the field changes.
- **Update order.** Advancing the outside before the thermal update breaks
  the balanced first interval. With unrounded data the synchronous estimator
  underestimated all six rates. True ratios 0.25, 1 and 4 gave ranges
  0.1784–0.1855, 0.7069–0.7308 and 2.6923–2.7455 respectively.

### Continuous motion and the precision limit

The order bias prompted a [separately locked follow-up](continuous.md).
All phases, probabilities and links now change together. Balance is required
only at the observation instant. With $w_j=t(u_j)\cdot m$ and
$r_j=e(u_j)\cdot m$, the [local derivative identity](../../../Tools/ContinuousRimResponse.lean#L36) is

$$
\ddot u_j/\nu = \dot F_j+\dot K_j w_j-K_j\dot u_j r_j-\mu g(d)K_j w_j .
$$

If $\sum_j(K_jw_j)^2>0$, projecting onto the vector of spoke torques isolates
the decay rate from exact derivatives. The [numerical test](../../../Tools/continuous_rim.py#L35)
approximates derivatives from samples at $0,H,2H$, using one more rim reading
than the primary test. This introduces finite-spacing error. The second
difference also amplifies rounding errors in acceleration on the scale $1/H^2$.

| Spacing $H$ | Max ratio error, unrounded | Max ratio error, rounded to 1e−6 | Nonpositive rounded estimates |
|---|---:|---:|---:|
| 1/8 | 1.543925 | 1.543917 | 0/6 |
| 1/32 | 0.567084 | 0.568924 | 0/6 |
| 1/128 | 0.159692 | 0.135773 | 0/6 |
| 1/512 | 0.041208 | 0.333983 | 0/6 |
| 1/2048 | 0.010385 | 10.613521 | 4/6 |

At the shortest spacing, rounding produced −10.363521 for both slow starts and
−5.089396 for both matched starts. These are failed estimates, retained without
clipping. No spacing was selected as optimal. DOP853 and Radau shared the same
equations. Their maximum state difference was 1.55e−9 and their maximum ratio
discrepancy was 3.17e−7. This checks numerical agreement only.

### Verification and replay

- The [independent primary reconstruction](../../../Tools/check_collective_clock.py)
  used a forward matrix exponential and two probes in place of a symmetric
  eigensolver and four probes. All 12 histories agreed within 1.35e−13 per
  component. The six recovered ratios agreed within 3.33e−13.
- All five [unit tests](../../../Tools/test_collective_clock.py) passed.
  The five standalone Lean files compiled with warnings as errors. All 31
  printed axiom sets were within `propext`, `Classical.choice` and `Quot.sound`.
  The strict project check passed with 3,351 registered nodes. The proofs here
  are local to `Tools` and do not change the registry.
- Each run began at its own clean source commit. Repeating it on the same
  machine gave byte-identical JSON and SHA-256 sidecars. Python 3.11.6,
  NumPy 2.3.4 and SciPy 1.16.3 were used. These are deterministic cases with
  fixed rounding increments. They supply no statistical noise calibration.

| Record | Clean source commit | Pre-run source bundle SHA-256 |
|---|---|---|
| [Primary](collective-clock.json) · [digest](collective-clock.json.sha256) | `a1f50208c5efbedea235147e9b7ad11d97a98b09` | `3124d8c07a367657945020055722f837771289a6d7bb158aaf31e774bbe55e68` |
| [Continuous](continuous.json) · [digest](continuous.json.sha256) | `00df287ce33baa083cf55fb61b30f29064f4f043` | `0c9b0826c1e9a835a73b55e2dd7c91d785633508dd28ceecab4210fec9706f24` |

Run the following checks from the repository root to verify the saved hashes,
recompute the summaries and reconstruct the primary histories.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
a=docs/audits/collective-clock
python3.11 Tools/test_collective_clock.py
python3.11 Tools/collective_clock.py --verify "$a/collective-clock.json"
python3.11 Tools/check_collective_clock.py "$a/collective-clock.json"
python3.11 Tools/continuous_rim.py --verify "$a/continuous.json"
./foundationctl check --strict
```

For fresh byte comparisons, run each driver at its recorded clean source commit
using `--out` with a new off-tree directory. Compare both emitted files with
the corresponding saved record and digest above.
