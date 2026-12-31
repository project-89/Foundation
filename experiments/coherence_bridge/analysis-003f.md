---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-analysis-003f
version: 1.0.0
last_updated: 2026-12-15
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-003e
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, compact ensemble, wall tilt, drift]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Separate the wall turn, uniform exclusion and imposed tilt from the empirical bracket.
---

# CB-003F · Why a falling wall can look critical

## Story Emerging from the Data

The wall eventually loses its own restoring force. The gauge fluctuations
that act on it remain positive. Their ratio can become arbitrarily large,
even where a stationary wall is impossible. The last derivation below
shows how a pair of walls can pass the proposed 99% screen while continuing
to drift downhill. The argument depends on explicit assumptions about the
population means. The [measurements](result-003f.md) check those assumptions
at finite precision.

## Why very large feedback can be misleading

### A necessary condition for a stable wall

Write c for the alignment of an outer layer, K for its horizontal coupling
and R for the calibrated response. With both the layer and its one vertical
edge active, its degree is six. The [living law](interacting_clr.py) gives

    d(K) = 2K / (6 R(K)),        dK/dτ = R(K) [c − d(K)].

On [0.08, 6] the [spline calculation](receipts/cb-003f/checks.json) puts
the minimum of d at K★ = 0.786043812, with m = 0.609250978. The separate
determinant calculation gives 0.786044740 and 0.609250977. These numbers
are numerical calibrations. At the turn, d′ vanishes.

Whenever c < m the update points downhill. For the held block input
c = (12 P_h⁺ + P_v⁺)/13, even perfect vertical alignment cannot save
a block with P_h⁺ < (13m−1)/12 ≈ 0.576689. A finite exit follows if a
uniform deficit persists long enough with R bounded below by a positive
constant. [WallTurn.lean](WallTurn.lean) proves the drift, step bound
and conditional exit results. It also proves that a stationary wall
with strictly positive net diagonal curvature must have d′ > 0 and c > m.
One noisy block below m does not establish continued decline.

### A whole interval is excluded at each fixed finite geometry

This is a post-lock deduction. On the fixed graph write Q = B A P using
the **raw** loop means in the matched gauge action. For an outer wall w,

    Q_w = 10 (12 P_h,w + P_v,e) / 13,
    h = H_ww = 10 d′(K_w),        s = S_ww = V Var(Q_w).

The variance is strictly positive. At identity links Q_w = 10. Change
one horizontal link on that wall to diag(exp(iθ), exp(−iθ), 1, 1, 1)
with 0 < θ < π. An adjacent mixed plaquette contains it once. Its normalized
real trace falls to (3 + 2 cos θ)/5, while every loop remains at most one.
Thus Q_w takes different values. By continuity it has separated ranges on
two nonempty open sets. Each has positive product Haar measure, since
finitely many translates of a nonempty open set cover the compact group.
The normalized density exp(V KᵀQ)/Z is strictly positive at finite K.

The continuous integrands on compact link space give a continuous positive
partition function and continuous first and second moments. Keep the graph
fixed while extending the coefficients to the closed box [0.08, 6]^(2N−1).
This is a mathematical extension at the boundary. The live rule deletes
edges there. Compactness gives a **strictly positive minimum** of s over
that box at fixed N, L and T. As K_w approaches K★, h tends to zero.
Consequently, throughout some neighborhood of K★, h−s is negative
**for every choice of the other intact couplings**. A positive definite
net curvature D = H−S is impossible there. This conclusion applies to
the matched equilibrium gauge response on the unclipped branch. It gives
no numerical width or uniform control as volume grows.

[WallRatio.lean](WallRatio.lean) proves the positive integral, continuity,
compact exclusion and scalar crossing statements under their stated
hypotheses. The link witness, Gibbs identification and numerical spline
turn are supplied separately. The argument was also checked independently
against the action. The proof does not require convergence of the other
coordinates as the wall approaches its turn.

While H stays positive the wall Rayleigh quotient gives b ≥ s/h. Along
a continuous imposed path to the turn from above, b therefore exceeds
every finite threshold if H stays positive up to the endpoint. If b starts
below one, continuity forces b = 1 somewhere earlier. The weaker condition
h > s at the start only guarantees a zero of the wall diagonal, where
b ≥ 1. At h = 0 the normalization itself fails. A large b can thus be
produced without any stationary solution along that path. The divergence
concerns the ratio. The variance stays finite.

A soft **equilibrium** would need the mean drift to vanish while the
smallest net curvature approaches zero from above. A propagating mode
would further need dynamics beyond the instantaneous tangent studied in
[CB-003E](analysis-003e.md). Neither a passage through a coupling level
nor a singular static normalization supplies a physical clock.

### A controlled path can cross the screen while drifting downhill

This post-lock result connects the two obstructions. Start at the
eleven-layer transient control with equal outer couplings K₀ = 0.95.
Construct an **imposed** family with both outer horizontal coordinates
K₀−t. Hold every other coordinate at its value in that control. The three
lower transient probes are separate measurements with their own interiors.
They do not sample this mathematical family.

Let q(U) = (Q_L(U) + Q_R(U))/20 − m be the raw mean wall alignment of a
configuration minus the minimum required alignment. Under the matched
action, the density at t is proportional to

    w₀(U) exp(−20 V t q(U)),

where w₀ is the density at t = 0. The omitted factor exp(−20 V t m)
is independent of U and cancels in normalization. For every real q and
λ ≥ 0, q exp(−λq) ≤ q. Positive terms get smaller and negative terms
get more negative. Therefore if ⟨q⟩₀ < 0 the reweighted numerator
remains strictly negative for every t ≥ 0 on the intact slice. Its
normalization stays positive. Reflection gives equal expected alignment
at both walls, so each stays below m and therefore below d(K₀−t).
Even the sum of the two expected wall drifts suffices to exclude a joint
stationary point. This argument uses the raw equilibrium means. Clipping
a noisy four-sweep block before averaging would change the drift law.

Meanwhile the unit direction with both walls moving together has feedback
s₊ = V Var((Q_L+Q_R)/√2) > 0 by the same one-link witness. Its bare
curvature is h. As t increases toward K₀−K★, s₊/h diverges. If that ratio
starts below 0.99, it must attain 0.99 and 1 **while the alignment
deficit persists**. For the full maximum b the corresponding assertion
needs b₀ < 0.99 and positive H before the turn. Its continuity then gives
the crossings, possibly earlier. The Lean lemmas `negative_under_tilt`
and `crossing_with_deficit` prove the integral inequality and conditional
scalar crossing. The density substitution and full matrix argument are
given here.

There is a direct way to see the difference between a slope and a
zero. With V = 32 the tilt coefficient is 640t. Differentiating the
bounded finite-volume Gibbs integrals gives

    d⟨q⟩/dt = −20 V Var(q) = −s₊/10,
    d[⟨q⟩ + m − d(K₀−t)]/dt = (h−s₊)/10.

Here s₊ = 200 V Var(q). At an even wall ratio of one the slope of
the alignment residual vanishes. Under the deficit hypothesis the
residual itself is still negative. These equalities describe the
two-wall direction with the interior held fixed.

The [anchor measurements](receipts/blocks-003f.json) support those
premises. All eight chain means of the two-wall alignment lay between
0.60089 and 0.60371. Their average was 0.60213, below m by 0.00712.
The estimated even wall ratio was 0.36248, and the full maximum was
0.80084. The smallest remaining bare diagonal was 2.42190. The finite
estimates cannot certify the population inequalities. This derivation
gives a counterexample to inferring equilibrium from the ratio alone
under the stated premises. It says nothing about other interiors that
can change self-consistently along a stationary branch.
