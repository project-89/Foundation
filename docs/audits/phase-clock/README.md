---
doc_id: foundation-phase-clock-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-phase-clock-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, phase, relaxation, observability]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry, program or folding changes.
---

# Which way does the inner oscillator turn, and how fast?

## Story Emerging from the Data

We asked whether the rule for an individual bond also tells us what a hidden
oscillator prefers and how quickly it gets there. **It answers only part of the
question.** The pull from the neighbors fixes the favored direction. Once we
specify how thermal motion works, we can calculate how strongly the oscillator
favors it. Even then, very different speeds can give the same balance of
directions. We need a timing observation to tell them apart.

The earlier example allowed the center to choose between fixed orientations.
This time we let it turn around the circle. Imagine a group split evenly
between left and right, and another split between up and down. Their average
directions both cancel. Their responses to the same pull differ, because the
pull acts at different angles to the members of each group.

In the simulations, the early visible changes could look identical before the
paths separated. With the correct motion rule and a limited family of starts,
another observation was enough to recover the difference. That reconstruction
could amplify small errors sharply. The useful next test is to ask what remains
predictable from imperfect observations when the initial arrangement can be
more complicated.

## Technical Details & Receipts

The [locked design](protocol.md) tests an abstract, dimensionless rotor with
living couplings. Its thermal law, speed, observation times and permitted
initial states are supplied. We compare solutions of specified models. This
cannot establish which energy, if any, describes a particular molecule.
No structure data, protein simulation, registry promotion or folding benchmark
enters this certificate.

### What follows from a direct bond

The [Clifford calculation](../../../Tools/DirectPhaseField.lean#L27) uses the
repository's actual Mother Energy. The graph has a central phase $\theta$,
terminal phases $0,0,\pi/2$ and symmetric half-weights so each undirected
edge contributes once. Write $k,l,m$ for the current positive couplings.
At arbitrary strengths along a living trajectory,

$$
A=-H=(k+l)\cos\theta+m\sin\theta,\qquad
\partial_\theta A=-(k+l)\sin\theta+m\cos\theta .
$$

Setting $C=(k+l)+im$ gives $A=|C|\cos(\theta-\arg C)$, so $\arg C$ is the
favored angle. With uniform angular measure and a thermal law proportional
to $\exp(\beta A)$, [Lean gives](../../../Tools/DirectPhaseField.lean#L46)

$$
\log\frac{p_{\rm eq}(0\mid K)}{p_{\rm eq}(\pi/2\mid K)}=\beta(k+l-m).
$$

These are **density values** in the continuum or masses of equal cells on
the grid. The statement compares specified directions. A tilted maximum can
lie between them. The actual population need not be at this equilibrium.

The previous potential uses $J(x)=\log I_0(x)$. Treating $J(K)$ as the
coefficient of the angular energy gives a different log ratio,
$\beta[J(k)+J(l)-J(m)]$. [Strict superadditivity](../../../Tools/DirectPhaseField.lean#L55)
follows by comparing the derivative of $J(k+x)-J(x)$ to zero using strict
increase of $I_1/I_0$. For **any** $k,l>0$, continuity then gives an $m$
just below $k+l$ for which the two signs differ. This extends the earlier
numerical example. It also specifies the convention that matters. If $K$
is the coefficient in the bare bond, the direct field follows. If that
coefficient is itself a function of a recorded variable, the correspondence
must be established separately.

### What sets the speed

Use the project's [symmetric thermal rate](../../../Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean#L38)
at inverse temperature one on a periodic nearest-neighbor grid of spacing
$d$. For unit allowed-edge attempt weights the forward and reverse rates obey

$$
\log(r_{ij}/r_{ji})=A_j-A_i,\qquad
d^2\sqrt{r_{ij}r_{ji}}=\mu.
$$

The [rate identities](../../../Tools/PhaseClock.lean#L50) include the
correction for a known nonunit symmetric attempt weight. Unknown attempts
would confound the mobility. The ratio loses the time scale. Multiplying
all rates by a positive constant preserves [detailed balance](../../../Tools/PhaseClock.lean#L78)
and scales the [generator and every decay rate](../../../Tools/PhaseClock.lean#L97)
at that visible configuration. This is an explicit nonuniqueness argument.
When the couplings also evolve, changing only phase mobility changes their
relative speeds. It need not just reparameterize the whole trajectory.

For the direct x and y preparations the first update gives exactly
$K=(0.96875,0.96875,1.6953125)$. The local equilibrium log ratio is
$+0.2421875$ for all speeds. At that same configuration the transformed
alternative gives $-0.175422$. The table shows the direct reference at
the first angular update. Time is in internal model units.

| Mobility | Inverse spectral gap | Actual log ratio, x start | Actual log ratio, y start |
|---:|---:|---:|---:|
| 0.25 | 1.951794 | +1.729288 | −1.714686 |
| 1 | 0.487948 | +0.884915 | −0.818600 |
| 4 | 0.121987 | +0.034349 | +0.227014 |

These are instantaneous local relaxation times computed from the slowest
nonconstant eigenmode at the updated strengths. The actual ratio is measured
after the substep. Different distributions can still be on opposite sides
of zero with the same equilibrium preference. We use no fitted global
settling time.

### Forecasting on different histories

The [reference](../../../Tools/phase_clock.py#L95) uses positive angular masses
and an exact-in-time matrix exponential up to numerical precision during each
angular substep. All masses share the same three evolving couplings. The
couplings move first from the old distribution. The new strengths then set
the phase transition rates. This order defines the discrete test. Holding
coefficients constant within the angular substep is a splitting choice.
No time-step limit of the whole joint system is claimed.

The [separate forecasts](../../../Tools/phase_clock.py#L150) use the continuum
angular drift and diffusion. For $X+iY=C$, the torque is
$-X\sin\theta+Y\cos\theta$. Applying
$\mu[(\partial_\theta A)\partial_\theta+\partial_\theta^2]$ to
$e^{ij\theta}$ gives a closed equation at each level conditional on its two
neighbors,

$$
\dot z_j=\mu[-j^2z_j+(j/2)(Cz_{j-1}-\overline C z_{j+1})],
\qquad z_j=\langle e^{ij\theta}\rangle .
$$

The numerical hierarchy drops modes above the prescribed cutoff. Both
predictors receive the same known starting distribution and a forward and
reverse rate pair measured in a separate synthetic calibration. They use no
reference trajectories or subsequent corrections. Neither fits a field to
the results. Each forecast is scored against every reference.

The reference using the transformed field reverses the roles of the candidate
laws. The last reference adds $0.75\cos(2\theta)$ to the direct score, a
preference absent from both candidates. All simulations use the same living
coupling update and unit inverse temperature.

| Reference | Forecast | Strength error | Mean direction error | Log ratio error | Relative gap error | Agrees |
|---|---|---:|---:|---:|---:|---|
| Direct | Direct | 0.00007058 | 0.00009172 | 0.0005591 | 0.0501% | Yes |
| Direct | Transformed | 0.838749 | 0.641930 | 1.60219 | 48.28% | No |
| Transformed | Direct | 0.838757 | 0.641931 | 1.60221 | 93.48% | No |
| Transformed | Transformed | 0.00002535 | 0.00003177 | 0.0005306 | 0.0249% | Yes |
| Extra preference | Direct | 0.299159 | 0.217967 | 2.33732 | 120.03% | No |
| Extra preference | Transformed | 1.044407 | 0.788245 | 3.46994 | 88.76% | No |

Each value is a maximum across the 3 speeds, 3 starts, all times and relevant
components, against the 128-site reference. The locked test requires both
strength and mean direction errors below 0.005. The log ratios and local gaps
are diagnostics. The corresponding field agrees in both positive controls.
Both fail when a real term of the reference is missing. The direct field was
built into the direct reference. The evidence here is cross-method agreement
and the ability to distinguish specified alternatives.

### Why the binary memory result changes

The [earlier reconstruction](../oscillator-closure/README.md#L149) used the
fact that one number describes the entire binary population. On a circle many
populations have the same mean direction. The [generator calculation](../../../Tools/AngularMemory.lean#L36)
for $f=\cos\theta$ gives

$$
L f = \mu[-\cos\theta + X\sin^2\theta - Y\sin\theta\cos\theta].
$$

At equal masses on the two horizontal antipodes or the two vertical antipodes,
both mean directions vanish. The mean generator responses for cosine are
$0$ and $\mu X$. Even the best common prediction has worst-case error
$|\mu X|/2$. Assuming the generator gives the forward moment derivative, the
[initial derivatives of the visible velocities](../../../Tools/AngularMemory.lean#L91)
on a positive cosine edge differ by $\eta R(K)\mu X$. This is a local
continuum result about specified initial measures.

Separately, the finite runs used smooth initial weights proportional to
$1\pm0.8\cos(2\theta)$. Symmetry fixes their initial means to zero. The
driver enforces that exact zero after checking the roundoff residual. All
9 matched pairs have exactly the same first two visible vectors, $K_0,K_1$,
then distinct $K_2$. The smallest half-gap across all pairs was 0.0002866.
For the direct reference at unit mobility it was 0.0024244. Half the maximum
coordinate distance is the sharp worst-case error for any common next-vector
prediction on that pair. The evidence for these finite gaps is numerical.
The continuum derivative proof alone would not establish them.

### What a third visible observation buys

The [inverse test](../../../Tools/phase_clock.py#L183) knows the correct
generator, the calibrated mobility and initial support through harmonic
degree 2. It receives no starting label or mass array. In contrast, the
field comparison knows the starting distribution and tests different laws.
These solve different problems.

At $h=1/8$ and $r=8$, successive visible strengths reveal the preceding
mean alignment through $[(K'-K)/h+K/4]/R(K)$. Use the first and third
edges to obtain both components. From $K_0,K_1,K_2$ recover $z_1$ at
both initial times. Write the initial vector as a known base plus
$x u+y v$, with $u,v$ the normalized cosine and sine second modes. The
first phase transition is linear on masses at the known $K_1$. Observing
its two first moments gives a $2\times 2$ matrix $B$ acting on $(x,y)$.
[The recovery proof](../../../Tools/HarmonicReadout.lean#L42) requires
$\det B\ne 0$. The [null-space result](../../../Tools/HarmonicReadout.lean#L56)
explains why an admissible invisible perturbation would defeat uniqueness.

- All 27 fine-grid matrices were numerically invertible. The smallest
  singular values ranged from 0.00771627 to 0.150316.
- Maximum error in the recovered second moment was $1.44\times10^{-12}$
  or less. Starting again from those recovered masses, the worst coupling
  error across all 30 subsequent predicted frames was below $1.40\times10^{-12}$.
- The initial sine component of the second moment vanishes in all scored
  starts. A separate unit test exercises nonzero sine and cosine components
  together at a different setting. The main comparisons do not test
  arbitrary initial distributions.

**Sensitivity caveat.** The least responsive case used the transformed
field, mobility 0.25 and the tilted start. The inverse response norm is
about 129.6 even before converting strengths to moments. With $K_0,K_1$
held exact, the map from errors in the two observed components of $K_2$
to errors in the recovered pair is exactly

$$
B^{-1}\operatorname{diag}\left(
  [hR(K_{1,1})]^{-1}, [hR(K_{1,3})]^{-1}\right).
$$

A post-run conditioning calculation gives a largest singular value of
about 4,461. An error of Euclidean norm $10^{-5}$ along the most amplified
direction would give approximately 0.0446 error in that recovered pair.
This is an algebraic perturbation of the inverse, not an observed error
in the forecast or a stochastic noise benchmark. The numerical check can
be repeated from the saved data using the snippet below.

```python
import json
from pathlib import Path
import numpy as np
from scipy.special import i0, i1
from Tools import phase_clock as pc

r = json.loads(Path("docs/audits/phase-clock/phase-clock.json").read_bytes())
case = min(r["summary"]["recovered"], key=lambda row: row["min_singular"])
row = next(t for t in r["raw"]["references"] if t["n"] == pc.FINE
           and all(t[key] == case[key] for key in ("model", "mu", "start")))
k = np.array(row["K"][1])
t, basis = pc.circle(pc.FINE)
P = pc.propagator(pc.FINE, row["model"], k, row["mu"])[0]
modes = 2*np.column_stack([np.cos(2*t), np.sin(2*t)])/pc.FINE
B = basis.T @ P @ modes
D = np.diag((i0(k)/i1(k)/pc.DT)[[0, 2]])
print(np.linalg.svd(np.linalg.solve(B, D), compute_uv=False))
```

### Numerical resolution, review and provenance

| Refinement | Strength | Mean direction | Log ratio | Relative gap |
|---|---:|---:|---:|---:|
| 32 to 64 angles | 0.002655 | 0.001818 | 0.009567 | 0.006882 |
| 64 to 128 angles | 0.000669 | 0.000458 | 0.002438 | 0.001727 |
| 12 to 24 Fourier modes | 2.67e−15 | 1.13e−14 | 1.63e−9 | 1.38e−14 |

The first two rows compare neighboring grids for all references. The last
compares predictions under the two cutoffs. These are maximum discrepancies,
not rigorous continuum bounds. No settings were selected on test histories.

- A bounded read-only R1 science check found no blocking issues. The mixed
  second-mode unit test was added after its coverage note, before the lock.
- All 25 standalone public Lean statements compiled with warnings as errors.
  Axioms were limited to `propext`, `Classical.choice` and `Quot.sound`.
  All 5 unit tests and the strict Foundation check passed. The production
  registry remains at 3,351 nodes.
- Clean source commit `5e1d8407282f20ec0129fbc7f1a938369225b042`.
  The source bundle SHA-256 was
  `bec99a6a1cf8ac61fc920ad9e1dbeddb2c5ac739271ac54b009bb4b2a88ff5a8`.
- The [raw receipt](phase-clock.json) and [SHA-256 sidecar](phase-clock.json.sha256)
  matched byte for byte across separate processes. Receipt SHA-256 was
  `c2b99b21a45694db7dd8b9b676a2c8cdff2ba1cb7d119f9946a970fc72a19f21`.
  The driver recomputes the summary from the recorded paths.
- The [independent checker](../../../Tools/check_phase_clock.py) exponentiated
  the unsymmetrized forward matrix directly over all 864 fine-grid intervals.
  It used separate eigensolves for the gaps. Maximum discrepancies were
  $4.75\times10^{-13}$ in strengths, $3.50\times10^{-14}$ in mass,
  $6.52\times10^{-13}$ in moments, $9.18\times10^{-13}$ in log ratio and
  $7.09\times10^{-12}$ in gap or less. Both use the same numerical libraries.

With the pinned Lean dependencies, Python 3.11.6, NumPy 2.3.4 and SciPy
1.16.3, run from the results checkout.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for name in DirectPhaseField PhaseClock AngularMemory HarmonicReadout; do
  lake env lean -DwarningAsError=true "Tools/$name.lean"
done
python3.11 Tools/test_phase_clock.py
receipt=docs/audits/phase-clock/phase-clock.json
python3.11 Tools/phase_clock.py --verify "$receipt"
python3.11 Tools/check_phase_clock.py "$receipt"
./foundationctl check --strict
```

For byte replay, use a clean checkout at the source commit above on the
same installation, with the same thread settings. A different revision
writes a different source identity into the receipt.

```sh
set -eu
out=$(mktemp -d)
python3.11 Tools/phase_clock.py --out "$out/first"
python3.11 Tools/phase_clock.py --out "$out/replay"
cmp "$out/first/phase-clock.json" "$out/replay/phase-clock.json"
cmp "$out/first/phase-clock.json.sha256" "$out/replay/phase-clock.json.sha256"
shasum -a 256 "$out/first/phase-clock.json"
```
