---
doc_id: foundation-oscillator-closure-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-oscillator-closure-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, coarse-graining, hidden-state, memory]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry, program or folding changes.
---

# What survives when an oscillator's internal phase is hidden?

## Story Emerging from the Data

We asked whether we could hide the inside of an oscillator and still predict what
its connections would do. **The answer was mixed.** The same rule for strengthening
and weakening a connection survived averaging. But the visible strengths alone left
out information the rule needed.

Imagine a central oscillator that can face in different directions. Turning toward
some neighbors turns it away from others. Each connection affects which direction
the center prefers. When we hid that shared choice, even a model allowed to describe
every pair of connections separately missed part of the energy. When we gave each
connection its own independent choice, that discrepancy disappeared.

The effect on motion was especially clear. From the same visible starting point a
connection could strengthen or weaken, depending on which way the center leaned
inside. Watching the most recent change revealed that preference. In this example,
that observation supplied enough information to predict the rest of the motion.

We also found a limitation. We found different ways to weight the hidden choices
that agree whenever we know the alignment. After averaging they could predict opposite
directions. The next test should keep the inner oscillator visible long enough to
measure what it actually prefers and how fast that preference changes. That would
give us an independent way to choose between the rules.

## Technical Details & Receipts

This is a constructed, dimensionless example with a discrete update. The
[prior work search](PRIOR_ART.md) informed the [protocol](protocol.md) before the full run.
The examples were chosen to expose the mathematical distinctions. They cannot tell us how
common the effects are or which model is physically correct for a molecule. No protein
data, force model changes or new folding runs enter these results.

### The part that survives

The center is restricted to the unit complex phases $i$ and $1$. Fixed terminal
phases are $1,1,i$. The [Clifford bond calculation](../../../Tools/OscillatorClosure.lean#L25)
gives the two rows $(0,0,1)$ and $(1,1,0)$ exactly. This is a restriction of the
[Mother Primitive](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L171).
The choice of allowed phases and how their population changes are additional inputs.

Let $p$ denote the mass on phase $1$ and $R=I_1/I_0$. All members of the ensemble
share a single vector of couplings. The update uses $\bar c=(p,p,1-p)$ and

$$
K'_j = K_j + h\eta [\bar c_j R(K_j)-2K_j/r].
$$

The [identity for the weighted step](../../../Tools/OscillatorClosure.lean#L112)
is exact for any occupancy because the rate is affine in alignment. This would
need further terms if individual members evolved different couplings. The model
propagates population masses deterministically. It does not follow individual
random paths and average their final couplings.

At equilibrium the [finite-sum derivative](../../../Tools/OscillatorClosure.lean#L67)
establishes a stronger statement. Write $u$ for the negative microscopic energy.
If the same mobility $m$ multiplies $\partial_K u$ in every hidden state to give
that state's living drift, then

$$
-m\,\partial_K F = \eta [R(K)\langle c\rangle_{\rm Gibbs} - 2K/r],
\qquad F=-\beta^{-1}\log\sum_s e^{\beta u_s}.
$$

The weights in the average matter. With $E=U(K)-cJ(K)$, the repository gives
[two representations](../../../Tools/OscillatorClosure.lean#L39) of the same
drift at prescribed $c$. Both satisfy $mJ'=\eta R$ and $mU'=2\eta K/r$.

| Representation | $J$ | $U$ | $m$ |
|---|---|---|---|
| [Linear](../../../Foundation/Rung0_Substrate/JointCoherenceAscent.lean#L170) | $K$ | $\int_1^K 2x/[rR(x)]\,dx$ | $\eta R(K)$ |
| [Bessel](../../../Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean#L218) | $\log I_0(K)$ | $K^2/r$ | $\eta$ |

The [strict field gap](../../../Tools/OscillatorClosure.lean#L55) follows from
$(K-\log I_0(K))'=1-R(K)>0$ and the value at zero. At unit inverse temperature,
the log odds of phase $1$ are $J(K_1)+J(K_2)-J(K_3)$. The signed sum has no
ordering implied by the single-edge inequality.

At $K=(1,1,1.25)$, $r=8$, $\eta=1$, $h=1/8$, starting each system at **its own**
equilibrium, the first edge changes by **+0.00664732** under the linear field and
**−0.00176449** under the Bessel field. They use different starting populations.
Giving them identical populations gives identical first steps. The sign reversal
shows that the living drift alone cannot select the equilibrium ensemble. Our
earlier [single-edge audit](../atomic-residue-transfer/README.md#L43) explicitly
assumed the Bessel energy. Its conditional identity still holds.

### Why pairs can fail even at equilibrium

Let $\Delta F$ be the sum over corners with an odd number of high coordinates
minus the sum over even corners. Each function of at most two coordinates cancels.
[Lean checks both directions](../../../Tools/ConnectedContrast.lean#L26) on the
binary grid. It also gives the [sharp uniform error](../../../Tools/ConnectedContrast.lean#L40)
of the best pairwise approximation, $|\Delta F|/8$. Subtracting an alternating
correction of that size attains the bound. The numerical comparator used all
seven lower-order sign modes and all eight true free energies.

For a shared binary phase the odds at corner $(i,j,k)$ have form $zx^iy^jw^k$.
The [factorization](../../../Tools/ConnectedContrast.lean#L77) of the difference
of the odd and even products of $1+\mathrm{odds}$ is

$$
z(x-1)(y-1)(w-1)(1-z^2xyw).
$$

For positive factors and pairwise reference energy this gives an
[exact exception list](../../../Tools/ConnectedContrast.lean#L132). A switch
can have no effect, or complementary corners can have reciprocal odds.

In the shared grid let $a=J(0.5)$ and $b=J(2.5)$. Then
$z=e^a,\ x=y=e^{b-a},\ w=e^{a-b}$. Both fields have $0<a<b$ by positivity
of the derivative for positive arguments and a zero value at the origin.
Thus $z^2xyw=e^{a+b}>1$ and none of the factors vanishes. Adding the
balanced bias $-(a+b)/2$ to the second log weight forces $z^2xyw=1$.
The other control instead uses independent phases, so the partition function
factors into single-edge terms.

| Field | Shared $\Delta F$ | Best pair error | Balanced error | Independent error |
|---|---:|---:|---:|---:|
| Linear | −0.5048037835 | 0.0631004729 | < 1e−15 | 0 |
| Bessel | −0.0771956451 | 0.0096494556 | < 1e−15 | < 1e−15 |

The last two columns show maximum absolute residuals of the computed fit.
The exact minima there are zero. A balanced grid can conceal the interaction
even with a shared phase. A nonzero grid contrast rules out exact pairwise
representation on every larger domain containing that grid. The claim concerns
functions of the **visible coupling coordinates**. Restoring a latent variable
changes the class of models.

### What memory buys

For the same $K$, let $S(K,p)$ be the visible step on an edge with alignments
$c_0,c_1$. Define $b_K=h\eta R(K)(c_1-c_0)$. The
[exact gap](../../../Tools/OscillatorClosure.lean#L120) is

$$
S(K,p)-S(K,\tilde p)=b_K(p-\tilde p).
$$

From the same starting couplings the first edge moved by −0.0256701 at
$p=0.1$ and +0.0189689 at $p=0.9$. These are distinct permitted initial
populations. We do not claim that both arise from the same past or from a
single equilibrium initialization. Even an arbitrary common prediction must
miss one of the two next vectors by at least **0.0263997880** in maximum
coordinate error. The triangle inequality gives the
[per-edge bound](../../../Tools/OscillatorClosure.lean#L136). Applying it on
the largest-gap edge and predicting the midpoint proves sharpness for the pair.

After moving the couplings, the reference retains the phase with probability
$\rho$ and otherwise redraws from the new equilibrium $q_{n+1}=Q(K_{n+1})$.
The [balance and mass identities](../../../Tools/OscillatorClosure.lean#L100)
give $p_{n+1}=\rho p_n+(1-\rho)q_{n+1}$. For any informative edge,

$$
p_n=\frac{K_{n+1}-S(K_n,0)}{b_{K_n}}.
$$

With its previous and current values and the current **whole** visible vector,
we can compute the new mass and predict the following visible step.
[Lean verifies the substitution](../../../Tools/OscillatorClosure.lean#L149)
for any output edge when $b_{K_n}\ne0$. Here $p$ stays in $[0,1]$ by convexity
and $K' \ge (1-2h\eta/r)K=(31/32)K>0$, so the first edge stays informative.
One real-valued mass suffices. Equivalently, retain the previous value of the
first edge in addition to the current vector. The delay method needs the model,
its retention setting and a second observation before forecasting. It cannot
forecast the ambiguous initial step from the first observation alone.

### Fast relaxation and its limits

[Eliminating the mass](../../../Tools/HiddenStateLag.lean#L25) yields an
exponentially weighted history of encountered targets. For $0\le\rho<1$ and
$|q_{j+1}-q_j|\le\delta$ through the observed prefix, the
[tracking bound](../../../Tools/HiddenStateLag.lean#L51) is

$$
|p_n-q_n|\le \rho^n |p_0-q_0|
  +\frac{\rho\delta(1-\rho^n)}{1-\rho}.
$$

Multiply by $|b_{K_n}|$ to bound the error of replacing $p_n$ with $q_n$ for
**one update at the same visible state**. This gives a sufficient tolerance
test if an independent drift bound is available. Here $\delta$ is measured on
each reference path. It is a retrospective check. The bound cannot be used
as a bound on the cumulative divergence of independently evolving paths.
Likewise the [initial-memory cancellation](../../../Tools/HiddenStateLag.lean#L44)
assumes identical target sequences.

The following are maximum absolute coupling errors over all edges and times
for an autonomous approximation that sets the mass to equilibrium at every
step. **All rows here start at equilibrium** so subsequent errors isolate lag
without an initial mismatch.

| Retained fraction $\rho$ | Linear | Bessel |
|---:|---:|---:|
| 0 | < 1e−15 | < 1e−15 |
| 0.25 | 0.009380 | 0.001033 |
| 0.75 | 0.079788 | 0.008279 |
| 0.9375 | 0.313224 | 0.027464 |

The supplied rule updates the edges before refreshing the population. At
$\rho=0$ a deliberately unsettled initial population still affects the first
step. An initially settled population stays at its instantaneous equilibrium
in this limit. Neither fact implies that trajectories converge to each other.

Across **all 24 paths**, including the two unsettled preparations, the delay
model's maximum error after its observed frames was $1.29\times10^{-14}$ over
63 predicted steps. It never read a later reference value. The largest
weighted-history error was $1.23\times10^{-15}$ or less. The largest apparent
excess over the occupancy and local step bounds was below $6\times10^{-16}$.
The [saved record](closure.json) includes every preparation, setting and path.

The exact reconstruction can become fragile. With the preceding value held
exact, an error $\epsilon$ in the new observation perturbs the inferred
mass by $\epsilon/b_K$. A weakly responsive edge can amplify even small errors.
We have established neither noise tolerance nor sufficiency of one past
observation for larger hidden systems. A continuous-time jumping process,
its rate, a molecular timescale and a general law for repeated changes of
scale remain open. The example uses evolving couplings with fixed terminal
phases, and assumes a binary phase population and refresh rule throughout.

### What to distinguish next

A discriminating test would evolve the inner phase by an independently
specified microscopic rule and retain its history for evaluation. Measure its
log odds and settling time while the couplings change, then predict on other
histories without selecting the field on those histories. If neither field
predicts the population, both should fail. The present example supplies the
candidate rules and their distinguishing consequences, without evidence that
either is realized in a particular material.

### Reproduction and scope of verification

- The [locked protocol](protocol.md), [driver](../../../Tools/oscillator_closure.py),
  [unit tests](../../../Tools/test_oscillator_closure.py), [independent checker](../../../Tools/check_oscillator_closure.py)
  and standalone proofs are in commit `906a32662dc4ef53b5b936ee3a396015704beb2f`.
  The pre-run source bundle SHA-256 is
  `bd13ea0793e2f6ba5ad4f1bed408ae219ba0c10a623063fce66e02be775c0b7f`.
- One bounded read-only pre-run science review reported no blockers.
  No settings were selected using the results. All nine numerical checks agreed
  with the constructed predictions. These are deterministic witnesses, without
  sampling uncertainty or a claim of independent physical validation.
- The [raw receipt](closure.json) and [sidecar](closure.json.sha256) were byte-identical
  across two processes at the clean lock. SHA-256 is
  `061658538a8ccc63b472989e681623a701aa17653696d94e44d7dab78ba6957a`.
  Each grid stores the ordered energies, free energies and fitted pair table.
  Each trajectory stores the reference vectors and masses, direct equilibrium
  rollout and delayed rollout. The driver recomputes summaries from those arrays.
- The 50-digit independent calculation used scalar partition products, the
  alternating correction and direct recursion of the mass. Maximum discrepancies
  against the saved values were $5.08\times10^{-16}$ for free energy,
  $1.01\times10^{-15}$ for the fitted pair tables, $1.56\times10^{-15}$ for
  reference couplings and $1.29\times10^{-14}$ for the delayed predictions.
- Four tests passed. The 24 standalone public Lean statements compiled with
  warnings as errors. Printed dependencies were limited to `propext`,
  `Classical.choice` and `Quot.sound`. The strict Foundation check passed.
  No new node was added to the 3,351-node registry.

With the pinned Lean project, Python 3.11.6, NumPy 2.3.4, SciPy 1.16.3 and
mpmath 1.3.0, run the following from the results checkout.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for name in OscillatorClosure HiddenStateLag ConnectedContrast; do
  lake env lean -DwarningAsError=true "Tools/$name.lean"
done
python3.11 Tools/test_oscillator_closure.py
audit=docs/audits/oscillator-closure
python3.11 Tools/oscillator_closure.py --verify "$audit/closure.json"
python3.11 Tools/check_oscillator_closure.py "$audit/closure.json"
./foundationctl check --strict
```

To reproduce the original bytes, use a separate clean checkout at the source
commit above, with the same software, hardware and environment variables. A
different commit is deliberately recorded as a different source.

```sh
set -eu
out=$(mktemp -d)
python3.11 Tools/oscillator_closure.py --out "$out/first"
python3.11 Tools/oscillator_closure.py --out "$out/replay"
cmp "$out/first/closure.json" "$out/replay/closure.json"
cmp "$out/first/closure.json.sha256" "$out/replay/closure.json.sha256"
shasum -a 256 "$out/first/closure.json"
```
