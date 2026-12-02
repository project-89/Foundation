/-
Rung 0 (substrate) — CORRELATED-BIAS BYZANTINE POOLING PARETO FRONTIER, GRAM-LOCKSTEP &
GROUNDED-ANCHOR ESCAPES, AND MICHAELIS–MENTEN HEADROOM LAG BOUNDS VS. CONTINUOUS-TIME
BOUNDED-TARGET HOMEOSTATIC OSCILLATOR STABILITY ON `S³ ⊂ ℍ`
(Wave 20 formalization motivated by the Stage S5 `d436` discoveries `M2`, `M3`, and `D6`,
together with their Stage `S6` pure-geometry resolutions).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted object reached directly by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)` via Wave 19's `loheFourTargetCurve`:
    exact global continuous-time **full 4-target** `S³ ⊂ ℍ` Lohe ODE
    `HasDerivAt q (loheRHS (q t) (-D)) t` tracing a great-circle arc in `span{unbiasedMidQuat4, D}`
    under the full 4-target quaternion drive `D = fourTargetDrive s`, paired with the flat-ambient
    bilinear `Foundation.Rung0.motherEnergy` representation `quatBondEnergy (q t) D` for global
    Lyapunov dissipation `-‖loheRHS (q t) (-D)‖² < 0` and initial true-target probe alignment
    `quatBondEnergy (q t) (qBasis 0)`).
  - Theorem 2 (`headroom_lag_bounds_and_continuous_hbar_oscillator_stability`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)` via Wave 19's `twoOscAmpQuat`:
    exact global continuous-time two-oscillator competition ODE on the positive abelian `S¹`
    quarter-circle slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`,
    `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))) τ`, paired with the
    flat-ambient bilinear identical-site non-unitary-diagonal `Foundation.Rung0.motherEnergy`
    representation `twoOscMotherEnergy (c - h) 0 (q s)` dissipating at exact rate
    `-‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖²`).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed:**
  - `Foundation.Rung0.motherEnergy` (`MotherPrimitive.lean`, reached in the definition-unfolding
    closure of both theorem types via flat-ambient bilinear `quatBondEnergy` / `twoOscMotherEnergy`;
    not itself in `GenViews.spineRootedObjects`).
  - Wave 18 (`EquivarianceBlindSpotAndHomeostaticTailStability`): `smoothDampedBgHbarStep`,
    `smoothDampedBgHbarTraj`.
  - Wave 19 (`RestingRingWinnerTakeAllAndRivalCancellation`): `qBasis`, `quatBondEnergy`,
    `twoOscMotherEnergy`, `twoOscAmpQuat`, `twoOscAmp1`, `twoOscAmp2`, `twoOscAmpPartition`,
    `sectorScore3`, `sectorScoreByz6`, `pooledScore`, `maxRivalScore4`, `topMargin4`, `constErr3`,
    `equalWeights3`, `equalWeights6`, `hybridWeights6`, `powerWeights`, `binaryGateIndicator`,
    `binaryGateWeights`, `unbiasedMidQuat4`, `fourTargetDrive`, `loheFourTargetCurve`,
    `resting_ring_wta_fidelity_and_ratio_upset_elimination`, and
    `cross_sector_covariance_rival_cancellation_and_hybrid_pooling`.
  - Underlying Rung-0 substrate: `BridgeLohe` (`loheRHS`, `loheRHS_eq_neg_tangentProj`),
    `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`), and `ChiralStrategyAndGaugeComposition`
    (`procrustesBondCoupling`, `procrustesConn`, `colVec`, `embedRectToComplex`,
    `procrustes_gauge_transport_exact_optimality_and_noncommutativity`).

WHAT THIS MODULE PROVES (2 kernel-checked Rung-0 `NodeMeta` theorems; both genuinely `.rooted`
onto `Foundation.Rung0.loheRHS` with flat-ambient bilinear `Foundation.Rung0.motherEnergy`
representations; zero `sorry`, zero custom axioms, zero existential witness erasure):

1. **Correlated-Bias Byzantine Pooling Pareto Frontier, Universal Monotone Single-Sector
   Impossibility, Linear Gram-Lockstep Repulsion & Grounded-Anchor Majority Law on Full 4-Target
   `S³ ⊂ ℍ` `loheRHS` (`correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape`,
   `.rooted` via `Foundation.Rung0.loheRHS`):**
   - **(a) Exact Unrestricted (`3/4`) vs. Monotone Single-Sector (`2/3`) Simplex Pareto Frontier &
     Universal Monotone Single-Sector Impossibility (`d436 M2`):**
     - Proves `twoDonorWeights3 = ![1/2, 1/2, 0]` is a valid probability simplex vector yielding
       exact `topMargin4 = 1 - (3/2) * ε` for `0 ≤ ε`, positive iff `ε < 2 / 3` (`0` at `ε = 2/3`),
       strictly tighter than 3-donor `equalWeights3`'s exact sharp iff
       `0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) ↔ ε < 3 / 4`; hence
       on `(2/3, 3/4)` (`ε = 7/10`: `+1/15 > 0` vs. `-1/20 < 0`), 3-donor equal pooling strictly
       succeeds while 2-donor fails.
     - **Exact Unrestricted Simplex Pareto Upper Bound (`3/4` Frontier):** Proves for EVERY `ε ≤ 1`
       and EVERY probability simplex vector `w : Fin 6 → ℝ` (`∀ k, 0 ≤ w k`, `∑ k, w k = 1`),
       `topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) w) ≤ 1 - (4 / 3 : ℝ) * ε`
       (attained identically by `hybridWeights6`, `gramAntiCollusionWeights`, and anchor-gated
       pooling, establishing `3/4` as the exact unrestricted simplex frontier).
     - **Universal Monotone Single-Sector No-Go Theorem (`2/3` Frontier):** Defines general
       monotone single-sector pooling `monoScoreWeights f τ k = f (τ k) / ∑ j, f (τ j)`. For
       **EVERY** `ε > 2 / 3`, **EVERY** 6-donor self-consistency profile `τ : Fin 6 → ℝ` whose 3
       Byzantine donors share a common score `τ_b` beating or tying at least one non-colliding
       honest donor (`τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b`), and **EVERY** nonnegative monotone weighting function
       `f : ℝ → ℝ` (`Monotone f`, `∀ x, 0 ≤ f x`) with `0 < ∑ j, f (τ j)`:
       `monoScoreWeights f τ` lies on the probability simplex AND
       `topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ)) < 0`
       strictly — simultaneously covering every threshold gate, clamped nonnegative power law
       `(max x 0)^p`, sigmoid, smoothstep, and exponential softmax.
     - **Exact `2/3` Monotone Attainment & Necessity of `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b`:**
       Proves on `overlapTau6 = ![1, 1, 2/5, 1/2, 1/2, 1/2]` under `1_{x ≥ 3/4}` exact parametric
       attainment `topMargin4 = 1 - (3/2) * ε` for `0 ≤ ε` (`0 < topMargin4 ↔ ε < 2/3`, exact tie
       `0` at `ε = 2/3`), establishing `2/3` as the exact monotone single-sector frontier vs. `3/4`
       unrestricted. Also kernel-proves necessity of `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b` via the explicit
       counter-regime witness `ε = 17/25 > 2/3`, `τ = ![0, 1, 1, 1/2, 1/2, 1/2]` (only `τ 0 ≤ τ_b`,
       giving donor `0` the same `f`-value `3/20` [normalized weight `3/52`] as Byzantine donors under `f x = if 1 ≤ x then 1 else 3/20`),
       which is simplex-valid and achieves `topMargin4 = +1 / 325 > 0`.
     - **Concrete Specialization on `overlapTau6` at `ε = 7 / 10`:**
       Proves `equalWeights6` yields `-7/15`, every binary threshold `τ_min ≤ 1` and every power
       `p : ℕ` (`powerWeights overlapTau6 p`) is simplex-valid yet yields `topMargin4 < 0` on
       `sectorScoreByz6 (constErr3 (7/10))`, while on the clean 3-donor profile
       `cohOverlapTau3 = ![1, 1, 2/5]`, thresholds in `(2/5, 1]` collapse to `twoDonorWeights3`
       (`-1/20`, which includes the `1/2 < τ_min ≤ 1` band forced by rejecting Byzantine `τ_b = 1/2`
       on `overlapTau6`), whereas `τ_min ≤ 2/5` recovers `equalWeights3` (`+1/15`).
   - **(b) Two Exact Pure-Geometry Escapes Beyond Monotone Single-Sector Rules + Exact Converses:**
     - **(b1) Escape 1 — Zero-Verifier, Zero-Anchor Linear Gram-Lockstep Repulsion & `ε = 0`
       Symmetry Converse:**
       Defines the pairwise score Gram matrix `donorGram`, off-diagonal lockstep row sum
       `lockstepRowSum`, and upper-bounded anti-collusion gate `gramAntiCollusionWeights`. Proves
       exact closed-form row sums on `sectorScoreByz6 (constErr3 ε)` for ALL `ε : ℝ`: honest `0`
       equals `2 * (1 - ε)^2 + 3 * ε`, honest `1, 2` equal `2 * (1 - ε)^2`, and Byzantine `3, 4, 5`
       equal `2 + ε`, with gaps `2 * ε * (1 - ε)`, `ε * (5 - 2 * ε)` and canonical midpoint
       `2 + ε^2` equidistant by `ε * (1 - ε)`. For EVERY `ε, γ_lock : ℝ` with
       `2*(1 - ε)^2 + 3*ε < γ_lock < 2 + ε` (forcing `0 < ε < 1`), proves denominator `= 3 > 0`,
       full simplex membership, exact recovery `hybridWeights6`, and exact Pareto-optimal margin
       `1 - (4/3) * ε` (`> 0` for `ε < 3/4`, independent of `τ`), with `2 + ε^2` covering all
       `ε ∈ (0, 3/4)` and the **single uniform constant `γ_lock = 5 / 2`** covering the entire
       Pareto band `ε ∈ (2/3, 3/4)`. Proves the **honest `ε = 0` symmetry converse**: at `ε = 0`,
       `lockstepRowSum = 2` identically for all 6 donors, so `2 < γ_lock` yields the genuine
       simplex tie `equalWeights6` (`topMargin4 = 0`) while `γ_lock ≤ 2` rejects all 6 donors and
       returns the non-simplex zero vector (`∑ w = 0`, `topMargin4 = 0` via Lean's `0 / 0 = 0`).
     - **(b2) Escape 2 — Minimal Grounded-Anchor Residual & Exact Byzantine-Anchor Majority Law
       (`d436 D6`):**
       Defines `meanAnchorScore` and reuses Wave 19's `binaryGateWeights`. Proves:
       1. For clean anchors (`m_bad = 0, 1 ≤ m_good`) and ALL `ε, γ_anc : ℝ` with `0 < γ_anc ≤ 1 - ε`
          (including `ε = 0`, breaking the lockstep symmetry converse!), `binaryGateWeights` recovers
          `hybridWeights6` with margin `1 - (4/3) * ε` (`+1` at `ε = 0`).
       2. **Exact Parametric Majority Law:** For ALL `ε ≥ 0` and `0 < m_good + m_bad`, all 3 honest
          donors strictly beat all 3 Byzantine donors in `meanAnchorScore` **iff**
          `(m_bad : ℝ) < (m_good : ℝ) * (1 - ε)`, in which case every
          `γ_anc ∈ (m_bad / (m_good + m_bad), m_good * (1 - ε) / (m_good + m_bad)]` yields
          denominator `= 3`, full simplex membership, `binaryGateWeights = hybridWeights6`, and
          margin `1 - (4/3) * ε` (`> 0` for `ε < 3/4`).
       3. **Exact `m = 2` (`m_good = 1, m_bad = 1`) Collapse Converse:** For EVERY `ε > 0`, honest
          `1, 2` score `(1 - ε)/2 < 1/2` strictly below Byzantine `3, 4, 5` (honest `0` ties at
          `1/2`); the kernel explicitly proves `topMargin4 < 0` for EVERY nonnegative `Monotone f`
          both for all `ε > 2/3` AND at `ε = 1/2` (via `s 0 - s 1 = (f(1/4) - 3 f(1/2))/Z < 0`).
       4. **Explicit Instantiations (`ε = 1/2` vs `ε = 7/10`):** At `ε = 1/2`, `m = 2` (`1, 1`)
          fails for every nonnegative `Monotone f` (`topMargin4 < 0`), whereas `m = 4` (`3, 1`)
          rescues (`1/4 < 3/8 < 1/2`, `γ_anc = 5/16` recovers `hybridWeights6` with `+1/3 > 0`).
          At `ε = 7/10`, `m = 4` (`3, 1`) gives `9/40 < 1/4` and fails for every nonnegative
          `Monotone f`, whereas `m = 5` (`4, 1`) gives `1/5 < 6/25 < 19/50` and rescues at
          `γ_anc = 11/50` with `+1/15 > 0`.
   - **(c) Full 4-Target Drive `S³ ⊂ ℍ` `loheRHS` & Flat-Ambient Bilinear `motherEnergy` Coupling at
     `ε = 7 / 10`:**
     - Every nonnegative `Monotone f` on `overlapTau6` (`0 < ∑ f (overlapTau6 j)`) yields unit score
       sum, exact `loheRHS` ODE, strict global Lyapunov dissipation
       `d/dt quatBondEnergy (q_mono t) D_mono = -‖loheRHS (q_mono t) (-D_mono)‖² < 0`, and failure
       of target-`0` steady-state dominance.
     - Both Gram-lockstep repulsion (`γ_lock = 5/2`) and grounded anchors (`m_good = 4, m_bad = 1,
       γ_anc = 11/50`) equal `hybridWeights6`, yield `![3/10, 7/30, 7/30, 7/30]`, strictly dissipate
       `quatBondEnergy (q t) D`, achieve `+1/15 > 0` initial target-vs-rival velocity margins against
       all 3 rivals (`+1/20` true, `-1/60` rivals, probe energy rate `-1/20`), and converge to
       `9 / √228 > 1/2 > 7 / √228`.

2. **Michaelis–Menten Headroom Two-Sided Finite-Horizon Lag Bounds, Continuous-Time Bounded-Target
   Homeostatic Oscillator ODE & Differential vs. Common-Mode-Blind `S³ ⊂ ℍ` `loheRHS` Recruitment
   (`headroom_lag_bounds_and_continuous_hbar_oscillator_stability`,
   `.rooted` via `Foundation.Rung0.loheRHS`):**
   - **(a) Exact Two-Sided Finite-Horizon Lag Sandwich (`1 - α/2` vs. `1 - α`) & Matched-Rate
     Identity (`d436 M3` Seed `43616` Analysis):**
     Reuses Wave 18's `smoothDampedBgHbarStep` and `smoothDampedBgHbarTraj` alongside uncapped
     `linearEmaBgHbarStep` / `linearEmaBgHbarTraj` and `headroomFactor`:
     - Proves exact recurrence of `linearEmaBgHbarTraj`, exact upward attenuation
       `0 < headroomFactor h bg hCap < 1` and
       `smoothDampedBgHbarStep h α bg hCap - h = headroomFactor h bg hCap * (linearEmaBgHbarStep h α bg - h)`
       for `h < hCap, h < bg` (strict per-step lag for `α > 0`; downward steps `bg ≤ h` are plain
       linear EMA), ceiling-approach `headroomFactor h (h + Δ) hCap → 0` paired with asymptotic
       relative headroom-closing fraction `(Δ / ((hCap - h) + Δ)) → 1` as `h → hCap⁻` for fixed
       positive excess `Δ > 0` (matching the ceiling rate only when `bg` stays bounded above `hCap`,
       whereas at the boundary `bg ≡ hCap` each step closes exactly `α / 2` of remaining headroom).
     - **Exact Matched-Rate Identity & Two-Sided Finite-Horizon Lag Sandwich:**
       1. `hCap - (hCap - h0) * (1 - α)^n = linearEmaBgHbarTraj h0 α hCap n = contHbarOsc h0 hCap (-Real.log (1 - α)) n`
          (proving the upper envelope IS the matched-rate continuous ceiling cure!).
       2. Upper bound (arbitrary stream `bg : ℕ → ℝ`, `n ≥ 1`):
          `smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α)^n` (strictly below
          `linearEmaBgHbarTraj h0 α bg n` whenever `hCap < bg`).
       3. Lower bound (every stream `∀ t, hCap ≤ bg t`, all `n : ℕ`):
          `hCap - (hCap - h0) * (1 - α / 2)^n ≤ smoothDampedBgHbarTraj h0 α hCap bg n < hCap`,
          implying `Tendsto (smoothDampedBgHbarTraj h0 α hCap bg) atTop (nhds hCap)` and explicit
          finite clearance `c_tgt < smoothDampedBgHbarTraj ... n` for all
          `n ≥ mmLagClearStep h0 hCap c_tgt α` (per-step headroom-closing fraction lies in
          `[α / 2, α)`, exponential rate ratio `log(1 - α) / log(1 - α / 2) > 2`, NEVER permanent trapping!).
     - **Seed-`43616`-Motivated Rational Proxy (`h0 = 4/5, hCap = 17/20, α = 1/10, bg ≡ 1`):**
       Proves BOTH short-horizon lag (`headroomFactor = 1/5`, step `1 = 201/250`, step `2 < 1619/2000 < 83/100 < 419/500 = linearEma`,
       exact `n ≤ 4` envelope window `env 4 < 41/50 < env 5`) AND matched-scale converses
       (`∀ n ≥ 10, 41/50 < h_MM n < 17/20`, `83/100 < h_MM 18`, and `contHbarOsc (4/5) (17/20) (1/10) 2 < 41/50`).
   - **(b) Continuous-Time Bounded-Target Homeostatic Oscillator ODE, Reachable Saturating Target &
     Exact Ceiling-Target Velocity Advantage vs. Sub-Ceiling Reversal:**
     - Defines the continuous, piecewise-smooth (`C^∞` away from its `C^0` ReLU hinge at `bg = hFloor`,
       not differentiable at `bg = hFloor`) map `saturatingBoundedTarget hFloor hCap bg c`, proving
       global bounds `[hFloor, hCap)`, strict monotonicity on `[hFloor, ∞)`, and `Tendsto → hCap`.
     - Proves `contHbarOsc h0 hTgt κ t = hTgt + (h0 - hTgt) * exp(-κ * t)` solves
       `dh/dt = κ * (hTgt - h)` with zero overshoot (`h0 ≤ h(t) < hTgt ≤ hCap` for `t ≥ 0`), strict
       monotonicity, `Tendsto → hTgt`, explicit crossing time `hbarCrossTime > 0` with exact crossing,
       earliest-entry necessity, and permanent clearance.
     - Proves instantaneous velocity dominance `velHeadroomMM < velBoundedTarget` **when targeting
       the asymptotic ceiling `hTgt = hCap`** (`h < hCap < bg, κ > 0`, exact ratio
       `1 + (hCap - h)/(bg - h) ∈ (1, 2)`, right-limit `2` as `bg → hCap⁺`), paired with the exact
       **sub-ceiling target velocity reversal**: for any reachable `hTgt < hCap < bg`,
       `κ * (hTgt - hTgt) = 0 < velHeadroomMM hTgt bg hCap κ`!
   - **(c) Differential `S³ ⊂ ℍ` `loheRHS` Recruitment vs. Common-Mode Blindness, Reachable
     Saturating-Target Composition & Exact Sub-Ceiling Window Reversal:**
     - **Active-vs-Active Common-Mode Cancellation:** `twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) τ = twoOscAmpQuat r1 r2 c1 c2 τ` identically.
     - **Stored-Register vs. Unshifted Spare-Oscillator Differential Coupling (`g_reg = c - h, g_spare = 0`):**
       Exact `loheRHS` ODE on the positive abelian `S¹` slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`, exact
       flat-ambient bilinear `twoOscMotherEnergy` dissipation `-‖loheRHS‖²` (`< 0` when `c ≠ h`;
       static `loheRHS = 0` at `h = c`), exact `τ = 0` stored-register velocity `(c - h) / (2 * √2)`,
       and exact phase-flip iff equivalences for `τ > 0` (`h < c` false merge, `h = c` neutrality,
       `c < h` clean spare recruitment).
     - **Separation-Window Phase-Flip Certificate (`h0 < c_cluster < h_sep < hTgt < c_true`):**
       Proves `contHbarOsc` starts in false merge on `c_cluster` at `t = 0`, flips to permanent
       clean spare recruitment on `c_cluster` for all `t > hbarCrossTime`, and retains `c_true` for
       **ALL `t : ℝ`** (not only `t > hbarCrossTime`).
     - **Short-Horizon MM Lag vs. Eventual MM Escape & Exact Sub-Ceiling Window Reversal:**
       - For `hCap - (hCap - h0)*(1 - α)^n ≤ c_cluster`, MM exhibits finite-horizon lag `< c_cluster`
         (false merge at step `n`), while for `∀ k, hCap ≤ bg k`, MM clears `c_cluster` permanently
         for all `n ≥ mmLagClearStep h0 hCap c_cluster α` (clean spare recruitment in `loheRHS`).
       - **Sub-Ceiling Window Reversal (`h0 < hTgt < c_cluster' < hCap`):** Under any sub-ceiling
         target `hTgt < c_cluster'`, `contHbarOsc` remains `< c_cluster'` (permanent false merge in
         `loheRHS`) for ALL `t : ℝ`, whereas `smoothDampedBgHbarTraj` (`bg k ≥ hCap`) permanently
         clears `c_cluster'` for all `n ≥ mmLagClearStep h0 hCap c_cluster' α` (clean spare
         recruitment in `loheRHS`).
       - **Concrete Seed-`43616`-Motivated Proxy Composing `saturatingBoundedTarget` Directly:**
         Sets `hTgt_sat := saturatingBoundedTarget (4/5) (17/20) 1 (1/20) = 21/25 < 17/20`, proving
         `hbarCrossTime (4/5) hTgt_sat (83/100) κ = (1/κ) * Real.log 4` (and `< 2` at `κ = 1`,
         clearing `83/100` before `t = 2` with zero overshoot via stiffer `κ = 1`—a stiffness
         freedom shared symmetrically by `smoothDampedBgHbarTraj` for larger `α ∈ (0, 1)`—whereas
         at first-order-matched `κ = α = 1/10` [exact matched rate `-Real.log (1 - α) = log(10/9)`]
         `contHbarOsc (4/5) (17/20) (1/10) 2 < 41/50`), certifying the `(41/50, 9/10)`
         window directly on `contHbarOsc (4/5) hTgt_sat κ t`, certifying MM's short-horizon lag at
         `n = 2` (`< 41/50`) vs. permanent `(41/50, 9/10)` recruitment for all `n ≥ 10` (`bg ≡ 1`),
         AND certifying the explicit sub-ceiling window reversal at `c_cluster' = 169/200 ∈ (21/25, 17/20)`
         (`contHbarOsc (4/5) hTgt_sat κ t < 169/200` forever vs. `169/200 < h_MM n` for all `n ≥ 50`).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone pure-geometry mathematical laws
  motivated by the Stage S5 `d436` forensic findings (`M2`, `M3`, `D6`) and Stage `S6` cures. No
  formal equivalence between these Lean definitions and any Python simulator or empirical trace is
  proved here. Concrete rational constants (`ε = 7/10`, `overlapTau6`, `h0 = 4/5`, `hCap = 17/20`,
  `α = 1/10`, `bg = 1`, `c_cluster = 41/50`, `h_sep = 83/100`, `c_true = 9/10`, `c_cluster' = 169/200`)
  are deterministic rational proxy parameters motivated by `d436`.
- **Theorem 1 scope:**
  - Parts `(a)–(b)` are finite-dimensional algebra and analysis and never touch `loheRHS`. Part `(c)`
    couples pooled scores into Wave 19's exact constant-drive `S³ ⊂ ℍ` great-circle arc
    `loheFourTargetCurve` in `span{unbiasedMidQuat4, D}` under the full 4-target quaternion drive
    `D = fourTargetDrive s` with flat-ambient bilinear `Foundation.Rung0.motherEnergy` representation
    `quatBondEnergy (q t) D = -⟪q t, D⟫` (not a unitary `SU(2)` gauge transport); its steady-state
    limit `s y / ‖D‖` preserves the score order verbatim (`s y / ‖D‖ < s 0 / ‖D‖ ↔ s y < s 0`).
  - Part `(a)`'s universal no-go theorem applies specifically to **monotone** single-sector rules
    (non-monotone single-sector rules such as `f x = if x = 1/2 then 0 else 1` on `overlapTau6`
    escape and recover `hybridWeights6`), and requires `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b` (necessity
    kernel-proved via `ε = 17/25`, `τ = ![0, 1, 1, 1/2, 1/2, 1/2]`, `f x = if 1 ≤ x then 1 else 3/20`,
    where donor `0` shares `f`-value `3/20` (normalized weight `3/52`) with the Byzantine donors and `topMargin4 = +1/325 > 0`).
    (Algebraic inequalities in `(a)` and `(b2)` hold without explicit `[0, 1]` clipping on `ε`,
    though `sectorScoreByz6 (constErr3 ε)` is a nonnegative score profile only on `ε ∈ [0, 1]`.)
  - Part `(b1)`'s zero-verifier linear Gram-lockstep repulsion exploits the geometric asymmetry
    between decorrelated noisy honest donors (`0 < ε < 1`) and identical colluding Byzantine clones
    (`sectorScoreByz6`), assuming threshold placement `γ_lock ∈ (2*(1 - ε)^2 + 3*ε, 2 + ε)`: the
    canonical midpoint `2 + ε^2` depends on `ε` (no single constant separates all `ε ∈ (0, 3/4)`
    simultaneously, though the single constant `γ_lock = 5/2` is kernel-proved to cover the entire
    Pareto band `(2/3, 3/4)`). Non-colluding Byzantine distributions or the exact `ε = 0` symmetric
    limit (proved in `(b1)`: `2 < γ_lock` gives the simplex tie `equalWeights6`; `γ_lock ≤ 2`
    returns the non-simplex all-rejected zero vector via Lean's `0 / 0 = 0`) cannot be separated by
    lockstep alone.
  - Part `(b2)` models `m_good` truthful target-`0` anchors (acting as a true-target index oracle
    when `m_bad = 0`) and `m_bad` Byzantine rival-`1` anchors via `meanAnchorScore`, assuming
    threshold placement `γ_anc ∈ (m_bad / m, m_good * (1 - ε) / m]` when
    `(m_bad : ℝ) < (m_good : ℝ) * (1 - ε)`.
- **Theorem 2 scope:**
  - Parts `(a)–(b)` analyze deterministic scalar discrete-time (`smoothDampedBgHbarTraj`,
    `linearEmaBgHbarTraj`) and continuous-time (`contHbarOsc`, `saturatingBoundedTarget`) familiarity
    baseline dynamics without stochastic cue jitter or online estimation of `hFloor`/`hCap`.
  - `saturatingBoundedTarget` is continuous and piecewise-smooth (`C^∞` on `(-∞, hFloor)` and
    `(hFloor, ∞)`), with a non-differentiable `C^0` ReLU hinge at `bg = hFloor` (not globally `C^1`).
  - **Exact lag-vs-rate disclosure:** Part `(a)` proves finite-horizon lag of
    `smoothDampedBgHbarTraj` (sandwiched between `1 - α/2` and `1 - α`, so the per-step
    headroom-closing fraction lies in `[α/2, α)` with exponential rate ratio
    `log(1 - α)/log(1 - α/2) > 2`, and `h_MM → hCap` as `n → ∞` under `bg k ≥ hCap`; matching the
    ceiling's asymptotic relative rate requires `bg` to stay bounded strictly above `hCap`, whereas
    at the boundary `bg ≡ hCap` each step closes `α/2`), NOT permanent trapping. The upper envelope
    `hCap - (hCap - h0)*(1 - α)^n` equals `contHbarOsc h0 hCap (-Real.log (1 - α)) n` identically.
    Thus on the Seed-`43616`-motivated proxy (`α = 1/10`), clearing `83/100` by `t = 2` via stiffer
    `κ = 1` (proved to cross `< 2` even with reachable `hTgt = 21/25 < 17/20`) uses a zero-overshoot
    stiffness freedom shared symmetrically by `smoothDampedBgHbarTraj` (via larger `α ∈ (0, 1)`),
    whereas at first-order-matched `κ = α = 1/10` (exact matched rate `-Real.log (1 - α) = log(10/9)`)
    `contHbarOsc ... 2 < 41/50` also lags at `t = 2`, while MM permanently enters `(41/50, 9/10)`
    for all `n ≥ 10`.
  - In Part `(b)`, `velHeadroomMM < velBoundedTarget` holds specifically at the asymptotic ceiling
    target `hTgt = hCap` (`h < hCap < bg`); for any reachable sub-ceiling target `hTgt < hCap`,
    both velocity (`0 < velHeadroomMM hTgt bg hCap κ`) and the recruitment window on
    `c_cluster' ∈ (hTgt, hCap)` reverse in favor of `smoothDampedBgHbarTraj` (both kernel-proved).
  - Part `(c)` analyzes deterministic continuous-time two-oscillator competition on the positive
    abelian `S¹` quarter-circle slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ` governed by
    `Foundation.Rung0.loheRHS` and the flat-ambient bilinear identical-site non-unitary-diagonal
    `Foundation.Rung0.motherEnergy` representation `twoOscMotherEnergy` (not a unitary `SU(2)`
    gauge transport), under adiabatic frozen-`h` separation between slow baseline time `t` and fast
    competition time `τ`; the `loheRHS` recruitment phase flip reduces verbatim to `sign(c - h)`
    (full coupled non-autonomous `(h(τ), q(τ))` ODEs and `n > 2` banks are outside Part `(c)`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.EquivarianceBlindSpotAndHomeostaticTailStability
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.CorrelatedByzantineFrontierAndHeadroomStability

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation
open Foundation.Rung0.EquivarianceBlindSpotAndHomeostaticTailStability
  (smoothDampedBgHbarStep smoothDampedBgHbarTraj)
open Filter Finset
open scoped BigOperators Matrix RealInnerProductSpace Quaternion Topology

/-! ============================================================================
    SECTION 1 — THEOREM 1: CORRELATED-BIAS BYZANTINE POOLING PARETO FRONTIER,
    UNIVERSAL MONOTONE SINGLE-SECTOR NO-GO, GRAM-LOCKSTEP & GROUNDED-ANCHOR
    ESCAPES, AND FULL 4-TARGET `S³ ⊂ ℍ` `loheRHS` COUPLING
    ============================================================================ -/

section CorrelatedByzantineFrontier

/-! ### Part (a)–(b) Definitions — Monotone Single-Sector Pooling, Gram-Lockstep & Anchor Residual -/

/-- General normalized monotone single-sector pooling weights
`w_k = f(τ_k) / ∑_j f(τ_j)` across `K` donors (returns the non-simplex zero vector `0` via Lean's
`/ 0 = 0` convention when `∑_j f(τ_j) = 0`; every simplex claim explicitly guards `0 < ∑_j f(τ_j)`). -/
noncomputable def monoScoreWeights {K : ℕ} (f : ℝ → ℝ) (τ : Fin K → ℝ) (k : Fin K) : ℝ :=
  f (τ k) / ∑ j : Fin K, f (τ j)

/-- Equal 2-donor pooling weights `![1/2, 1/2, 0]` on `Fin 3` (dropping the third honest donor). -/
noncomputable def twoDonorWeights3 : Fin 3 → ℝ :=
  ![1 / 2, 1 / 2, 0]

/-- Clean 3-donor overlapping self-consistency profile `![1, 1, 2/5]`. -/
noncomputable def cohOverlapTau3 : Fin 3 → ℝ :=
  ![1, 1, 2 / 5]

/-- Six-donor overlapping self-consistency profile `![1, 1, 2/5, 1/2, 1/2, 1/2]`:
Byzantine donors (`1/2`) beat honest donor `2` (`2/5`) while trailing honest donors `0, 1` (`1`). -/
noncomputable def overlapTau6 : Fin 6 → ℝ :=
  ![1, 1, 2 / 5, 1 / 2, 1 / 2, 1 / 2]

/-- Pairwise Euclidean inner-product Gram matrix `G_{jk} = ∑_y s_{jy} s_{ky}` of donor score
vectors on `Fin 4` (strictly linear in each donor vector; zero `max`/`argmax`). -/
def donorGram {K : ℕ} (scores : Fin K → Fin 4 → ℝ) (j k : Fin K) : ℝ :=
  ∑ y : Fin 4, scores j y * scores k y

/-- Off-diagonal linear Gram-lockstep row sum `L_k = ∑_{j ≠ k} G_{kj}` measuring how tightly
donor `k`'s readout vector aligns in lockstep with the other `K - 1` donors. -/
def lockstepRowSum {K : ℕ} (scores : Fin K → Fin 4 → ℝ) (k : Fin K) : ℝ :=
  ∑ j ∈ Finset.univ.erase k, donorGram scores k j

/-- Upper-bounded anti-collusion pass indicator `1_{L_k < γ_lock}` rejecting tightly lockstepped
colluding clusters while preserving decorrelated honest donors. -/
noncomputable def gramAntiCollusionIndicator {K : ℕ}
    (scores : Fin K → Fin 4 → ℝ) (γ_lock : ℝ) (k : Fin K) : ℝ :=
  if lockstepRowSum scores k < γ_lock then 1 else 0

/-- Normalized upper-bounded Gram-lockstep anti-collusion pooling weights
`1_{L_k < γ_lock} / ∑_j 1_{L_j < γ_lock}` (zero verifiers, zero anchors; returns the non-simplex
zero vector `0` via Lean's `/ 0 = 0` convention when every donor is rejected). -/
noncomputable def gramAntiCollusionWeights {K : ℕ}
    (scores : Fin K → Fin 4 → ℝ) (γ_lock : ℝ) (k : Fin K) : ℝ :=
  gramAntiCollusionIndicator scores γ_lock k /
    ∑ j : Fin K, gramAntiCollusionIndicator scores γ_lock j

/-- Mean grounded-anchor alignment score under `m_good` truthful anchors probing true target `0`
and `m_bad` Byzantine-corrupted anchors aligned with rival `1` (returns `0` via Lean's `/ 0 = 0`
convention when `m_good + m_bad = 0`; all theorems guard `0 < m_good + m_bad`). -/
noncomputable def meanAnchorScore {K : ℕ} (scores : Fin K → Fin 4 → ℝ)
    (m_good m_bad : ℕ) (k : Fin K) : ℝ :=
  ((m_good : ℝ) * scores k 0 + (m_bad : ℝ) * scores k 1) / ((m_good + m_bad : ℕ) : ℝ)

/-! ### Private Lemmas for Theorem 1 -/

private lemma monoScoreWeights_simplex {K : ℕ} {f : ℝ → ℝ} {τ : Fin K → ℝ}
    (hf_nn : ∀ x : ℝ, 0 ≤ f x) (hZ : 0 < ∑ j : Fin K, f (τ j)) :
    (∀ k : Fin K, 0 ≤ monoScoreWeights f τ k) ∧
    (∑ k : Fin K, monoScoreWeights f τ k) = 1 := by
  refine ⟨fun k => div_nonneg (hf_nn (τ k)) (le_of_lt hZ), ?_⟩
  unfold monoScoreWeights
  rw [← Finset.sum_div, div_self hZ.ne']

private lemma pooledScore_sectorScoreByz6_eval (ε : ℝ) (w : Fin 6 → ℝ) :
    pooledScore (sectorScoreByz6 (constErr3 ε)) w 0 = (1 - ε) * (w 0 + w 1 + w 2) ∧
    pooledScore (sectorScoreByz6 (constErr3 ε)) w 1 = ε * w 0 + (w 3 + w 4 + w 5) ∧
    pooledScore (sectorScoreByz6 (constErr3 ε)) w 2 = ε * w 1 ∧
    pooledScore (sectorScoreByz6 (constErr3 ε)) w 3 = ε * w 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  · unfold pooledScore
    rw [Fin.sum_univ_six]
    simp [sectorScoreByz6, sectorScore3, constErr3]
    ring

private lemma pooledScore_sectorScoreByz6_sum (ε : ℝ) {w : Fin 6 → ℝ}
    (hw : (∑ k : Fin 6, w k) = 1) :
    (∑ y : Fin 4, pooledScore (sectorScoreByz6 (constErr3 ε)) w y) = 1 := by
  obtain ⟨h0, h1, h2, h3⟩ := pooledScore_sectorScoreByz6_eval ε w
  rw [Fin.sum_univ_four, h0, h1, h2, h3]
  rw [Fin.sum_univ_six] at hw
  linarith

private lemma topMargin4_byz6_le_hybrid {ε : ℝ} (hε1 : ε ≤ 1) {w : Fin 6 → ℝ}
    (hnn : ∀ k : Fin 6, 0 ≤ w k) (hsum : (∑ k : Fin 6, w k) = 1) :
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) w) ≤ 1 - (4 / 3 : ℝ) * ε := by
  obtain ⟨h0, h1, h2, h3⟩ := pooledScore_sectorScoreByz6_eval ε w
  rw [Fin.sum_univ_six] at hsum
  unfold topMargin4 maxRivalScore4
  rw [h0, h1, h2, h3]
  have m1 : ε * w 0 + (w 3 + w 4 + w 5) ≤
      max (ε * w 0 + (w 3 + w 4 + w 5)) (max (ε * w 1) (ε * w 2)) := le_max_left _ _
  have m2 : ε * w 1 ≤ max (ε * w 0 + (w 3 + w 4 + w 5)) (max (ε * w 1) (ε * w 2)) :=
    le_trans (le_max_left _ _) (le_max_right _ _)
  have m3 : ε * w 2 ≤ max (ε * w 0 + (w 3 + w 4 + w 5)) (max (ε * w 1) (ε * w 2)) :=
    le_trans (le_max_right _ _) (le_max_right _ _)
  have hB : 0 ≤ w 3 + w 4 + w 5 := by linarith [hnn 3, hnn 4, hnn 5]
  nlinarith [mul_nonneg (sub_nonneg.mpr hε1) hB]

private lemma twoDonorWeights3_eval (ε : ℝ) :
    (∀ j : Fin 3, 0 ≤ twoDonorWeights3 j) ∧
    (∑ j : Fin 3, twoDonorWeights3 j) = 1 ∧
    pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 0 = 1 - ε ∧
    pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 1 = ε / 2 ∧
    pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 2 = ε / 2 ∧
    pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 3 = 0 ∧
    (0 ≤ ε →
      maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) = ε / 2 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) =
        1 - (3 / 2 : ℝ) * ε) ∧
    (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) ↔ ε < 2 / 3) := by
  have hnn : ∀ j : Fin 3, 0 ≤ twoDonorWeights3 j := fun j => by
    fin_cases j <;> norm_num [twoDonorWeights3]
  have hsum : (∑ j : Fin 3, twoDonorWeights3 j) = 1 := by
    rw [Fin.sum_univ_three]; simp [twoDonorWeights3]; norm_num
  have hs0 : pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 0 = 1 - ε := by
    unfold pooledScore; rw [Fin.sum_univ_three]; simp [sectorScore3, constErr3, twoDonorWeights3]; ring
  have hs1 : pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 1 = ε / 2 := by
    unfold pooledScore; rw [Fin.sum_univ_three]; simp [sectorScore3, constErr3, twoDonorWeights3]; ring
  have hs2 : pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 2 = ε / 2 := by
    unfold pooledScore; rw [Fin.sum_univ_three]; simp [sectorScore3, constErr3, twoDonorWeights3]; ring
  have hs3 : pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 3 = 0 := by
    unfold pooledScore; rw [Fin.sum_univ_three]; simp [sectorScore3, constErr3, twoDonorWeights3]
  have hge0 : 0 ≤ ε →
      maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) = ε / 2 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) =
        1 - (3 / 2 : ℝ) * ε := fun hε => by
    have hmax : maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) = ε / 2 := by
      unfold maxRivalScore4; rw [hs1, hs2, hs3, max_eq_left (by linarith : (0 : ℝ) ≤ ε / 2), max_self]
    refine ⟨hmax, ?_⟩
    unfold topMargin4; rw [hs0, hmax]; ring
  have hiff : 0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) ↔
      ε < 2 / 3 := by
    by_cases hε : 0 ≤ ε
    · rw [(hge0 hε).2]; constructor <;> intro h <;> linarith
    · push Not at hε
      have hmax : maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) = 0 := by
        unfold maxRivalScore4
        rw [hs1, hs2, hs3, max_eq_right (by linarith : ε / 2 ≤ 0), max_eq_right (by linarith)]
      unfold topMargin4; rw [hs0, hmax]
      constructor <;> intro _ <;> linarith
  exact ⟨hnn, hsum, hs0, hs1, hs2, hs3, hge0, hiff⟩

private lemma universal_monotone_single_sector_nogo {ε τ_b : ℝ} {τ : Fin 6 → ℝ} {f : ℝ → ℝ}
    (hε : 2 / 3 < ε) (hf_mono : Monotone f) (hf_nn : ∀ x : ℝ, 0 ≤ f x)
    (h_beat : τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b)
    (h3 : τ 3 = τ_b) (h4 : τ 4 = τ_b) (h5 : τ 5 = τ_b)
    (hZ : 0 < ∑ j : Fin 6, f (τ j)) :
    (∀ k : Fin 6, 0 ≤ monoScoreWeights f τ k) ∧
    (∑ k : Fin 6, monoScoreWeights f τ k) = 1 ∧
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ)) < 0 := by
  obtain ⟨hnn, hsum⟩ := monoScoreWeights_simplex hf_nn hZ
  refine ⟨hnn, hsum, ?_⟩
  set Z := ∑ j : Fin 6, f (τ j)
  set a := f (τ 0)
  set b := f (τ 1)
  set c := f (τ 2)
  set d := f τ_b
  have ha : 0 ≤ a := hf_nn (τ 0)
  have hb : 0 ≤ b := hf_nn (τ 1)
  have hc : 0 ≤ c := hf_nn (τ 2)
  have hd : 0 ≤ d := hf_nn τ_b
  have hZeq : Z = a + b + c + 3 * d := by
    change (∑ j : Fin 6, f (τ j)) = a + b + c + 3 * d
    rw [Fin.sum_univ_six, h3, h4, h5]
    change a + b + c + d + d + d = a + b + c + 3 * d
    ring
  obtain ⟨hs0, hs1, hs2, hs3⟩ :=
    pooledScore_sectorScoreByz6_eval ε (monoScoreWeights f τ)
  have hw0 : monoScoreWeights f τ 0 = a / Z := rfl
  have hw1 : monoScoreWeights f τ 1 = b / Z := rfl
  have hw2 : monoScoreWeights f τ 2 = c / Z := rfl
  have hw3 : monoScoreWeights f τ 3 = d / Z := by unfold monoScoreWeights; rw [h3]
  have hw4 : monoScoreWeights f τ 4 = d / Z := by unfold monoScoreWeights; rw [h4]
  have hw5 : monoScoreWeights f τ 5 = d / Z := by unfold monoScoreWeights; rw [h5]
  have hgap_pos : ∀ {u v : ℝ}, 0 ≤ u → 0 ≤ v → v ≤ d → 0 < u + v + 3 * d →
      0 < ((3 * ε - 2) / 2) * u + ((3 / 2 : ℝ) * d - (1 - ε) * v) := by
    intro u v hu hv hvd hpos
    have hcoeff : 0 < (3 * ε - 2) / 2 := by linarith
    have hd_term : 0 < d → 0 < (3 / 2 : ℝ) * d - (1 - ε) * v := fun hd_pos => by
      by_cases h1 : ε ≤ 1
      · have hmul : (1 - ε) * v ≤ (1 - ε) * d := mul_le_mul_of_nonneg_left hvd (by linarith)
        nlinarith [hd_pos]
      · push Not at h1
        have hmul : (1 - ε) * v ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) hv
        linarith [hd_pos]
    rcases lt_or_eq_of_le hd with hd_pos | hd_zero
    · have hu_nn : 0 ≤ ((3 * ε - 2) / 2) * u := mul_nonneg (le_of_lt hcoeff) hu
      linarith [hd_term hd_pos]
    · have hv_zero : v = 0 := le_antisymm (by linarith) hv
      have hu_pos : 0 < u := by linarith
      rw [← hd_zero, hv_zero]
      nlinarith [hu_pos]
  set s := pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ)
  unfold topMargin4 maxRivalScore4
  rcases h_beat with h1le | h2le
  · have hbd : b ≤ d := hf_mono h1le
    have hnum_pos : 0 < ((3 * ε - 2) / 2) * (a + c) + ((3 / 2 : ℝ) * d - (1 - ε) * b) :=
      hgap_pos (by linarith) hb hbd (by linarith)
    have havg_gt : s 0 < (s 1 + s 3) / 2 := by
      have hdiff : (s 1 + s 3) / 2 - s 0 =
          (((3 * ε - 2) / 2) * (a + c) + ((3 / 2 : ℝ) * d - (1 - ε) * b)) / Z := by
        rw [hs0, hs1, hs3, hw0, hw1, hw2, hw3, hw4, hw5]
        ring
      have hdiv : 0 < (s 1 + s 3) / 2 - s 0 := by rw [hdiff]; exact div_pos hnum_pos hZ
      linarith
    have hle1 : s 1 ≤ max (s 1) (max (s 2) (s 3)) := le_max_left _ _
    have hle3 : s 3 ≤ max (s 1) (max (s 2) (s 3)) := le_trans (le_max_right _ _) (le_max_right _ _)
    linarith
  · have hcd : c ≤ d := hf_mono h2le
    have hnum_pos : 0 < ((3 * ε - 2) / 2) * (a + b) + ((3 / 2 : ℝ) * d - (1 - ε) * c) :=
      hgap_pos (by linarith) hc hcd (by linarith)
    have havg_gt : s 0 < (s 1 + s 2) / 2 := by
      have hdiff : (s 1 + s 2) / 2 - s 0 =
          (((3 * ε - 2) / 2) * (a + b) + ((3 / 2 : ℝ) * d - (1 - ε) * c)) / Z := by
        rw [hs0, hs1, hs2, hw0, hw1, hw2, hw3, hw4, hw5]
        ring
      have hdiv : 0 < (s 1 + s 2) / 2 - s 0 := by rw [hdiff]; exact div_pos hnum_pos hZ
      linarith
    have hle1 : s 1 ≤ max (s 1) (max (s 2) (s 3)) := le_max_left _ _
    have hle2 : s 2 ≤ max (s 1) (max (s 2) (s 3)) := le_trans (le_max_left _ _) (le_max_right _ _)
    linarith

private lemma partA_overlap_specializations :
    (∀ ε : ℝ,
      (0 ≤ ε →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) =
        1 - (3 / 2 : ℝ) * ε) ∧
      (0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) ↔
        ε < 2 / 3)) ∧
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (2 / 3)))
      (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) = 0 ∧
    (let τ_exc : Fin 6 → ℝ := ![0, 1, 1, 1 / 2, 1 / 2, 1 / 2]
     let f_exc : ℝ → ℝ := fun x => if (1 : ℝ) ≤ x then 1 else 3 / 20
     Monotone f_exc ∧ (∀ x : ℝ, 0 ≤ f_exc x) ∧ 0 < ∑ j : Fin 6, f_exc (τ_exc j) ∧
     (∀ k : Fin 6, 0 ≤ monoScoreWeights f_exc τ_exc k) ∧
     (∑ k : Fin 6, monoScoreWeights f_exc τ_exc k) = 1 ∧
     topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (17 / 25)))
       (monoScoreWeights f_exc τ_exc)) = 1 / 325) ∧
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) equalWeights6) = -(7 / 15) ∧
    (∀ τ_min : ℝ, τ_min ≤ 1 →
      0 < ∑ j : Fin 6, binaryGateIndicator overlapTau6 τ_min j ∧
      (∀ k : Fin 6, 0 ≤ binaryGateWeights overlapTau6 τ_min k) ∧
      (∑ k : Fin 6, binaryGateWeights overlapTau6 τ_min k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (binaryGateWeights overlapTau6 τ_min)) < 0) ∧
    (∀ τ_min : ℝ, 2 / 5 < τ_min → τ_min ≤ 1 →
      binaryGateWeights cohOverlapTau3 τ_min = twoDonorWeights3 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
        (binaryGateWeights cohOverlapTau3 τ_min)) = -(1 / 20)) ∧
    (∀ τ_min : ℝ, τ_min ≤ 2 / 5 →
      binaryGateWeights cohOverlapTau3 τ_min = equalWeights3 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
        (binaryGateWeights cohOverlapTau3 τ_min)) = 1 / 15) ∧
    (∀ p : ℕ,
      0 < ∑ j : Fin 6, (overlapTau6 j) ^ p ∧
      (∀ k : Fin 6, 0 ≤ powerWeights overlapTau6 p k) ∧
      (∑ k : Fin 6, powerWeights overlapTau6 p k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (powerWeights overlapTau6 p)) < 0) := by
  have hmono_att : ∀ ε : ℝ,
      (0 ≤ ε →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) =
        1 - (3 / 2 : ℝ) * ε) ∧
      (0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) ↔
        ε < 2 / 3) := by
    intro ε
    let f0 : ℝ → ℝ := fun x => if (3 / 4 : ℝ) ≤ x then 1 else 0
    have hZ0 : (∑ j : Fin 6, f0 (overlapTau6 j)) = 2 := by
      rw [Fin.sum_univ_six]; simp [f0, overlapTau6]; norm_num
    have hw : monoScoreWeights f0 overlapTau6 = ![1 / 2, 1 / 2, 0, 0, 0, 0] := by
      funext k; unfold monoScoreWeights; rw [hZ0]
      fin_cases k <;> simp [f0, overlapTau6] <;> norm_num
    have hpool : pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f0 overlapTau6) =
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 := by
      funext y
      obtain ⟨h0, h1, h2, h3⟩ := pooledScore_sectorScoreByz6_eval ε (monoScoreWeights f0 overlapTau6)
      have ht := twoDonorWeights3_eval ε
      fin_cases y
      · change pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f0 overlapTau6) 0 =
          pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 0
        rw [h0, hw, ht.2.2.1]; simp; ring
      · change pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f0 overlapTau6) 1 =
          pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 1
        rw [h1, hw, ht.2.2.2.1]; simp; ring
      · change pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f0 overlapTau6) 2 =
          pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 2
        rw [h2, hw, ht.2.2.2.2.1]; simp; ring
      · change pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f0 overlapTau6) 3 =
          pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 3
        rw [h3, hw, ht.2.2.2.2.2.1]; simp
    rw [hpool]
    exact ⟨fun hε => ((twoDonorWeights3_eval ε).2.2.2.2.2.2.1 hε).2,
      (twoDonorWeights3_eval ε).2.2.2.2.2.2.2⟩
  have hbd_tie :
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (2 / 3)))
        (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) = 0 := by
    rw [(hmono_att (2 / 3)).1 (by norm_num)]; norm_num
  have hbeat_nec :
      let τ_exc : Fin 6 → ℝ := ![0, 1, 1, 1 / 2, 1 / 2, 1 / 2]
      let f_exc : ℝ → ℝ := fun x => if (1 : ℝ) ≤ x then 1 else 3 / 20
      Monotone f_exc ∧ (∀ x : ℝ, 0 ≤ f_exc x) ∧ 0 < ∑ j : Fin 6, f_exc (τ_exc j) ∧
      (∀ k : Fin 6, 0 ≤ monoScoreWeights f_exc τ_exc k) ∧
      (∑ k : Fin 6, monoScoreWeights f_exc τ_exc k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (17 / 25)))
        (monoScoreWeights f_exc τ_exc)) = 1 / 325 := by
    dsimp only
    let τ_exc : Fin 6 → ℝ := ![0, 1, 1, 1 / 2, 1 / 2, 1 / 2]
    let f_exc : ℝ → ℝ := fun x => if (1 : ℝ) ≤ x then 1 else 3 / 20
    have hf_mono : Monotone f_exc := fun x y hxy => by
      dsimp only [f_exc]
      split_ifs with h1 h2 h2
      · exact le_rfl
      · exact absurd (le_trans h1 hxy) h2
      · norm_num
      · exact le_rfl
    have hf_nn : ∀ x : ℝ, 0 ≤ f_exc x := fun x => by dsimp only [f_exc]; split_ifs <;> norm_num
    have hZeq : (∑ j : Fin 6, f_exc (τ_exc j)) = 13 / 5 := by
      rw [Fin.sum_univ_six]; simp [f_exc, τ_exc]; norm_num
    have hZpos : 0 < ∑ j : Fin 6, f_exc (τ_exc j) := by rw [hZeq]; norm_num
    obtain ⟨hwnn, hwsum⟩ := monoScoreWeights_simplex hf_nn hZpos
    have htm : topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (17 / 25)))
        (monoScoreWeights f_exc τ_exc)) = 1 / 325 := by
      obtain ⟨h0, h1, h2, h3⟩ :=
        pooledScore_sectorScoreByz6_eval (17 / 25) (monoScoreWeights f_exc τ_exc)
      have hw_eval : monoScoreWeights f_exc τ_exc =
          ![3 / 52, 5 / 13, 5 / 13, 3 / 52, 3 / 52, 3 / 52] := by
        funext k; unfold monoScoreWeights; rw [hZeq]
        fin_cases k <;> simp [f_exc, τ_exc] <;> norm_num
      unfold topMargin4 maxRivalScore4
      rw [h0, h1, h2, h3, hw_eval]
      simp
      norm_num
    exact ⟨hf_mono, hf_nn, hZpos, hwnn, hwsum, htm⟩
  have heq6 : topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) equalWeights6) =
      -(7 / 15) := by
    obtain ⟨h0, h1, h2, h3⟩ := pooledScore_sectorScoreByz6_eval (7 / 10) equalWeights6
    unfold topMargin4 maxRivalScore4
    rw [h0, h1, h2, h3]
    simp [equalWeights6]
    norm_num
  have hbin_all : ∀ τ_min : ℝ, τ_min ≤ 1 →
      0 < ∑ j : Fin 6, binaryGateIndicator overlapTau6 τ_min j ∧
      (∀ k : Fin 6, 0 ≤ binaryGateWeights overlapTau6 τ_min k) ∧
      (∑ k : Fin 6, binaryGateWeights overlapTau6 τ_min k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (binaryGateWeights overlapTau6 τ_min)) < 0 := by
    intro τ_min hτ1
    let f_b : ℝ → ℝ := fun x => if τ_min ≤ x then 1 else 0
    have hf_mono : Monotone f_b := fun x y hxy => by
      dsimp only [f_b]
      split_ifs with h1 h2 h2
      · exact le_rfl
      · exact absurd (le_trans h1 hxy) h2
      · norm_num
      · exact le_rfl
    have hf_nn : ∀ x : ℝ, 0 ≤ f_b x := fun x => by dsimp only [f_b]; split_ifs <;> norm_num
    have hind_eq : ∀ j : Fin 6, binaryGateIndicator overlapTau6 τ_min j = f_b (overlapTau6 j) :=
      fun j => by unfold binaryGateIndicator; rfl
    have hZ_pos : 0 < ∑ j : Fin 6, f_b (overlapTau6 j) := by
      have h0 : f_b (overlapTau6 0) = 1 := by simp [f_b, overlapTau6, hτ1]
      have hle : f_b (overlapTau6 0) ≤ ∑ j : Fin 6, f_b (overlapTau6 j) :=
        Finset.single_le_sum (fun j _ => hf_nn (overlapTau6 j)) (Finset.mem_univ 0)
      linarith
    have hweq : binaryGateWeights overlapTau6 τ_min = monoScoreWeights f_b overlapTau6 := by
      funext k; unfold binaryGateWeights monoScoreWeights
      simp [hind_eq]
    have hng := universal_monotone_single_sector_nogo (ε := 7 / 10) (τ_b := 1 / 2)
      (by norm_num) hf_mono hf_nn (Or.inr (by simp [overlapTau6]; norm_num))
      (by simp [overlapTau6]) (by simp [overlapTau6]) (by simp [overlapTau6]) hZ_pos
    refine ⟨by simpa [hind_eq] using hZ_pos, ?_, ?_, ?_⟩
    · rw [hweq]; exact hng.1
    · rw [hweq]; exact hng.2.1
    · rw [hweq]; exact hng.2.2
  have hclean3_hi : ∀ τ_min : ℝ, 2 / 5 < τ_min → τ_min ≤ 1 →
      binaryGateWeights cohOverlapTau3 τ_min = twoDonorWeights3 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
        (binaryGateWeights cohOverlapTau3 τ_min)) = -(1 / 20) := by
    intro τ_min hlo hhi
    have hind0 : binaryGateIndicator cohOverlapTau3 τ_min 0 = 1 := by
      unfold binaryGateIndicator; simp [cohOverlapTau3, hhi]
    have hind1 : binaryGateIndicator cohOverlapTau3 τ_min 1 = 1 := by
      unfold binaryGateIndicator; simp [cohOverlapTau3, hhi]
    have hind2 : binaryGateIndicator cohOverlapTau3 τ_min 2 = 0 := by
      unfold binaryGateIndicator
      have h2 : cohOverlapTau3 2 = 2 / 5 := by simp [cohOverlapTau3]
      rw [h2]
      exact if_neg (by linarith)
    have hsum : (∑ j : Fin 3, binaryGateIndicator cohOverlapTau3 τ_min j) = 2 := by
      rw [Fin.sum_univ_three, hind0, hind1, hind2]; norm_num
    have hweq : binaryGateWeights cohOverlapTau3 τ_min = twoDonorWeights3 := by
      funext k; unfold binaryGateWeights; rw [hsum]
      fin_cases k
      · change binaryGateIndicator cohOverlapTau3 τ_min 0 / 2 = twoDonorWeights3 0
        rw [hind0]; simp [twoDonorWeights3]
      · change binaryGateIndicator cohOverlapTau3 τ_min 1 / 2 = twoDonorWeights3 1
        rw [hind1]; simp [twoDonorWeights3]
      · change binaryGateIndicator cohOverlapTau3 τ_min 2 / 2 = twoDonorWeights3 2
        rw [hind2]; simp [twoDonorWeights3]
    have htm2 : topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10))) twoDonorWeights3) =
        -(1 / 20) := by
      rw [((twoDonorWeights3_eval (7 / 10)).2.2.2.2.2.2.1 (by norm_num)).2]; norm_num
    exact ⟨hweq, by rw [hweq]; exact htm2⟩
  have hclean3_lo : ∀ τ_min : ℝ, τ_min ≤ 2 / 5 →
      binaryGateWeights cohOverlapTau3 τ_min = equalWeights3 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
        (binaryGateWeights cohOverlapTau3 τ_min)) = 1 / 15 := by
    intro τ_min hle
    have hle1 : τ_min ≤ 1 := by linarith
    have hind0 : binaryGateIndicator cohOverlapTau3 τ_min 0 = 1 := by
      unfold binaryGateIndicator; simp [cohOverlapTau3, hle1]
    have hind1 : binaryGateIndicator cohOverlapTau3 τ_min 1 = 1 := by
      unfold binaryGateIndicator; simp [cohOverlapTau3, hle1]
    have hind2 : binaryGateIndicator cohOverlapTau3 τ_min 2 = 1 := by
      unfold binaryGateIndicator
      have h2 : cohOverlapTau3 2 = 2 / 5 := by simp [cohOverlapTau3]
      rw [h2]; exact if_pos hle
    have hsum : (∑ j : Fin 3, binaryGateIndicator cohOverlapTau3 τ_min j) = 3 := by
      rw [Fin.sum_univ_three, hind0, hind1, hind2]; norm_num
    have hweq : binaryGateWeights cohOverlapTau3 τ_min = equalWeights3 := by
      funext k; unfold binaryGateWeights; rw [hsum]
      fin_cases k
      · change binaryGateIndicator cohOverlapTau3 τ_min 0 / 3 = equalWeights3 0
        rw [hind0]; simp [equalWeights3]
      · change binaryGateIndicator cohOverlapTau3 τ_min 1 / 3 = equalWeights3 1
        rw [hind1]; simp [equalWeights3]
      · change binaryGateIndicator cohOverlapTau3 τ_min 2 / 3 = equalWeights3 2
        rw [hind2]; simp [equalWeights3]
    have htm3 : topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10))) equalWeights3) =
        1 / 15 := by
      rw [(cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 (7 / 10)).2.2.2.1]
      norm_num
    exact ⟨hweq, by rw [hweq]; exact htm3⟩
  have hpow_all : ∀ p : ℕ,
      0 < ∑ j : Fin 6, (overlapTau6 j) ^ p ∧
      (∀ k : Fin 6, 0 ≤ powerWeights overlapTau6 p k) ∧
      (∑ k : Fin 6, powerWeights overlapTau6 p k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (powerWeights overlapTau6 p)) < 0 := by
    intro p
    let f_p : ℝ → ℝ := fun x => if 0 ≤ x then x ^ p else 0
    have hf_nn : ∀ x : ℝ, 0 ≤ f_p x := fun x => by
      dsimp only [f_p]; split_ifs with hx
      · exact pow_nonneg hx p
      · exact le_rfl
    have hf_mono : Monotone f_p := fun x y hxy => by
      dsimp only [f_p]
      split_ifs with hx hy hy
      · exact pow_le_pow_left₀ hx hxy p
      · exact absurd (le_trans hx hxy) hy
      · exact pow_nonneg hy p
      · exact le_rfl
    have htau_nn : ∀ j : Fin 6, 0 ≤ overlapTau6 j := fun j => by
      fin_cases j <;> norm_num [overlapTau6]
    have hfp_eq : ∀ j : Fin 6, f_p (overlapTau6 j) = (overlapTau6 j) ^ p := fun j => by
      dsimp only [f_p]; exact if_pos (htau_nn j)
    have hZ_pos : 0 < ∑ j : Fin 6, f_p (overlapTau6 j) := by
      have h0 : f_p (overlapTau6 0) = 1 := by rw [hfp_eq 0]; simp [overlapTau6]
      have hle : f_p (overlapTau6 0) ≤ ∑ j : Fin 6, f_p (overlapTau6 j) :=
        Finset.single_le_sum (fun j _ => hf_nn (overlapTau6 j)) (Finset.mem_univ 0)
      linarith
    have hweq : powerWeights overlapTau6 p = monoScoreWeights f_p overlapTau6 := by
      funext k; unfold powerWeights monoScoreWeights
      simp [hfp_eq]
    have hng := universal_monotone_single_sector_nogo (ε := 7 / 10) (τ_b := 1 / 2)
      (by norm_num) hf_mono hf_nn (Or.inr (by simp [overlapTau6]; norm_num))
      (by simp [overlapTau6]) (by simp [overlapTau6]) (by simp [overlapTau6]) hZ_pos
    refine ⟨by simpa [hfp_eq] using hZ_pos, ?_, ?_, ?_⟩
    · rw [hweq]; exact hng.1
    · rw [hweq]; exact hng.2.1
    · rw [hweq]; exact hng.2.2
  exact ⟨hmono_att, hbd_tie, hbeat_nec, heq6, hbin_all, hclean3_hi, hclean3_lo, hpow_all⟩

private lemma lockstepRowSum_sectorScoreByz6 (ε : ℝ) :
    lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * (1 - ε) ^ 2 + 3 * ε ∧
    lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = 2 * (1 - ε) ^ 2 ∧
    lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 2 = 2 * (1 - ε) ^ 2 ∧
    lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 = 2 + ε ∧
    lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 4 = 2 + ε ∧
    lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 5 = 2 + ε := by
  have hsum_erase : ∀ (k : Fin 6),
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) k =
        (∑ j : Fin 6, donorGram (sectorScoreByz6 (constErr3 ε)) k j) -
        donorGram (sectorScoreByz6 (constErr3 ε)) k k := fun k => by
    unfold lockstepRowSum
    have h := Finset.add_sum_erase Finset.univ
      (fun j : Fin 6 => donorGram (sectorScoreByz6 (constErr3 ε)) k j) (Finset.mem_univ k)
    linarith
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
  · rw [hsum_erase, Fin.sum_univ_six]
    simp [donorGram, Fin.sum_univ_four, sectorScoreByz6, sectorScore3, constErr3]
    ring

private lemma gramAntiCollusion_parametric_rescue {ε γ_lock : ℝ}
    (hγ_lo : 2 * (1 - ε) ^ 2 + 3 * ε < γ_lock) (hγ_hi : γ_lock < 2 + ε) :
    0 < ε ∧ ε < 1 ∧
    (∑ j : Fin 6, gramAntiCollusionIndicator (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 3 ∧
    (∀ j : Fin 6, 0 ≤ gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) ∧
    (∑ j : Fin 6, gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 1 ∧
    gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock = hybridWeights6 ∧
    pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock) =
      pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 ∧
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)) =
      1 - (4 / 3 : ℝ) * ε := by
  have hquad : 0 < ε * (1 - ε) := by nlinarith
  have hε0 : 0 < ε := by nlinarith [hquad]
  have hε1 : ε < 1 := by nlinarith [hquad]
  obtain ⟨hL0, hL1, hL2, hL3, hL4, hL5⟩ := lockstepRowSum_sectorScoreByz6 ε
  have h1_lt : 2 * (1 - ε) ^ 2 < γ_lock := by linarith
  have hind : ∀ k : Fin 6,
      gramAntiCollusionIndicator (sectorScoreByz6 (constErr3 ε)) γ_lock k =
        if k.val < 3 then 1 else 0 := fun k => by
    unfold gramAntiCollusionIndicator
    fin_cases k
    · simp only [Fin.zero_eta, hL0]; rw [if_pos hγ_lo]; norm_num
    · simp only [Fin.mk_one, hL1]; rw [if_pos h1_lt]; norm_num
    · change (if lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 2 < γ_lock then (1 : ℝ) else 0) = _
      rw [hL2, if_pos h1_lt]; norm_num
    · change (if lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 < γ_lock then (1 : ℝ) else 0) = _
      rw [hL3, if_neg (not_lt.mpr (le_of_lt hγ_hi))]; norm_num
    · change (if lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 4 < γ_lock then (1 : ℝ) else 0) = _
      rw [hL4, if_neg (not_lt.mpr (le_of_lt hγ_hi))]; norm_num
    · change (if lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 5 < γ_lock then (1 : ℝ) else 0) = _
      rw [hL5, if_neg (not_lt.mpr (le_of_lt hγ_hi))]; norm_num
  have hsum_ind :
      (∑ j : Fin 6, gramAntiCollusionIndicator (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 3 := by
    rw [Fin.sum_univ_six]
    simp [hind]
    norm_num
  have hweq : gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock = hybridWeights6 := by
    funext k
    unfold gramAntiCollusionWeights
    rw [hind k, hsum_ind]
    fin_cases k <;> simp [hybridWeights6]
  have hnn : ∀ j : Fin 6, 0 ≤ gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j := by
    rw [hweq]; intro j; fin_cases j <;> norm_num [hybridWeights6]
  have hsum_w : (∑ j : Fin 6, gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 1 := by
    rw [hweq, Fin.sum_univ_six]; simp [hybridWeights6]; norm_num
  have hpool : pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock) =
      pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 := by
    rw [hweq]
    funext y
    unfold pooledScore
    rw [Fin.sum_univ_six, Fin.sum_univ_three]
    fin_cases y <;> simp [sectorScoreByz6, sectorScore3, constErr3, hybridWeights6, equalWeights3]
  have htm : topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)) =
      1 - (4 / 3 : ℝ) * ε := by
    rw [hpool]
    exact (cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 ε).2.2.2.1
  exact ⟨hε0, hε1, hsum_ind, hnn, hsum_w, hweq, hpool, htm⟩

private lemma partB1_gram_lockstep :
    (∀ ε : ℝ,
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * (1 - ε) ^ 2 + 3 * ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = 2 * (1 - ε) ^ 2 ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 2 = 2 * (1 - ε) ^ 2 ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 = 2 + ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 4 = 2 + ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 5 = 2 + ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 -
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * ε * (1 - ε) ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 -
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = ε * (5 - 2 * ε) ∧
      (2 + ε ^ 2) - lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = ε * (1 - ε) ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 - (2 + ε ^ 2) = ε * (1 - ε)) ∧
    (∀ (ε γ_lock : ℝ),
      2 * (1 - ε) ^ 2 + 3 * ε < γ_lock → γ_lock < 2 + ε →
      0 < ε ∧ ε < 1 ∧
      (∑ j : Fin 6, gramAntiCollusionIndicator (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 3 ∧
      (∀ j : Fin 6, 0 ≤ gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) ∧
      (∑ j : Fin 6, gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 1 ∧
      gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock = hybridWeights6 ∧
      pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock) =
        pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)) =
        1 - (4 / 3 : ℝ) * ε ∧
      (ε < 3 / 4 →
        0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)))) ∧
    (∀ ε : ℝ, 0 < ε → ε < 3 / 4 →
      gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (2 + ε ^ 2) = hybridWeights6 ∧
      0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (2 + ε ^ 2)))) ∧
    (∀ ε : ℝ, 2 / 3 < ε → ε < 3 / 4 →
      2 * (1 - ε) ^ 2 + 3 * ε < 5 / 2 ∧
      (5 / 2 : ℝ) < 2 + ε ∧
      gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (5 / 2) = hybridWeights6 ∧
      0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (5 / 2)))) ∧
    ((∀ k : Fin 6, lockstepRowSum (sectorScoreByz6 (constErr3 0)) k = 2) ∧
     (∀ γ_lock : ℝ,
       (2 < γ_lock →
         gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = equalWeights6) ∧
       (γ_lock ≤ 2 →
         gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = fun _ => 0) ∧
       topMargin4 (pooledScore (sectorScoreByz6 (constErr3 0))
         (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock)) = 0)) := by
  have hrows : ∀ ε : ℝ,
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * (1 - ε) ^ 2 + 3 * ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = 2 * (1 - ε) ^ 2 ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 2 = 2 * (1 - ε) ^ 2 ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 = 2 + ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 4 = 2 + ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 5 = 2 + ε ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 -
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * ε * (1 - ε) ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 -
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = ε * (5 - 2 * ε) ∧
      (2 + ε ^ 2) - lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = ε * (1 - ε) ∧
      lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 - (2 + ε ^ 2) = ε * (1 - ε) := by
    intro ε
    obtain ⟨h0, h1, h2, h3, h4, h5⟩ := lockstepRowSum_sectorScoreByz6 ε
    exact ⟨h0, h1, h2, h3, h4, h5, by rw [h3, h0]; ring, by rw [h3, h1]; ring,
      by rw [h0]; ring, by rw [h3]; ring⟩
  have hparam : ∀ (ε γ_lock : ℝ),
      2 * (1 - ε) ^ 2 + 3 * ε < γ_lock → γ_lock < 2 + ε →
      0 < ε ∧ ε < 1 ∧
      (∑ j : Fin 6, gramAntiCollusionIndicator (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 3 ∧
      (∀ j : Fin 6, 0 ≤ gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) ∧
      (∑ j : Fin 6, gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 1 ∧
      gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock = hybridWeights6 ∧
      pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock) =
        pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)) =
        1 - (4 / 3 : ℝ) * ε ∧
      (ε < 3 / 4 →
        0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock))) := by
    intro ε γ_lock hlo hhi
    obtain ⟨hε0, hε1, hs, hnn, hsw, hw, hp, htm⟩ := gramAntiCollusion_parametric_rescue hlo hhi
    exact ⟨hε0, hε1, hs, hnn, hsw, hw, hp, htm, fun hε34 => by rw [htm]; linarith⟩
  have hmid : ∀ ε : ℝ, 0 < ε → ε < 3 / 4 →
      gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (2 + ε ^ 2) = hybridWeights6 ∧
      0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (2 + ε ^ 2))) := by
    intro ε hlo hhi
    have h1 : 2 * (1 - ε) ^ 2 + 3 * ε < 2 + ε ^ 2 := by nlinarith
    have h2 : 2 + ε ^ 2 < 2 + ε := by nlinarith
    have hres := hparam ε (2 + ε ^ 2) h1 h2
    exact ⟨hres.2.2.2.2.2.1, hres.2.2.2.2.2.2.2.2 hhi⟩
  have hunif : ∀ ε : ℝ, 2 / 3 < ε → ε < 3 / 4 →
      2 * (1 - ε) ^ 2 + 3 * ε < 5 / 2 ∧
      (5 / 2 : ℝ) < 2 + ε ∧
      gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (5 / 2) = hybridWeights6 ∧
      0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
        (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (5 / 2))) := by
    intro ε hlo hhi
    have h1 : 2 * (1 - ε) ^ 2 + 3 * ε < 5 / 2 := by nlinarith
    have h2 : (5 / 2 : ℝ) < 2 + ε := by linarith
    have hres := hparam ε (5 / 2) h1 h2
    exact ⟨h1, h2, hres.2.2.2.2.2.1, hres.2.2.2.2.2.2.2.2 hhi⟩
  have hzero :
      (∀ k : Fin 6, lockstepRowSum (sectorScoreByz6 (constErr3 0)) k = 2) ∧
      (∀ γ_lock : ℝ,
        (2 < γ_lock →
          gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = equalWeights6) ∧
        (γ_lock ≤ 2 →
          gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = fun _ => 0) ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 0))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock)) = 0) := by
    obtain ⟨h0, h1, h2, h3, h4, h5⟩ := lockstepRowSum_sectorScoreByz6 0
    have hall2 : ∀ k : Fin 6, lockstepRowSum (sectorScoreByz6 (constErr3 0)) k = 2 := fun k => by
      fin_cases k
      · change lockstepRowSum (sectorScoreByz6 (constErr3 0)) 0 = 2; rw [h0]; norm_num
      · change lockstepRowSum (sectorScoreByz6 (constErr3 0)) 1 = 2; rw [h1]; norm_num
      · change lockstepRowSum (sectorScoreByz6 (constErr3 0)) 2 = 2; rw [h2]; norm_num
      · change lockstepRowSum (sectorScoreByz6 (constErr3 0)) 3 = 2; rw [h3]; norm_num
      · change lockstepRowSum (sectorScoreByz6 (constErr3 0)) 4 = 2; rw [h4]; norm_num
      · change lockstepRowSum (sectorScoreByz6 (constErr3 0)) 5 = 2; rw [h5]; norm_num
    refine ⟨hall2, fun γ_lock => ?_⟩
    have hgt : 2 < γ_lock →
        gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = equalWeights6 := by
      intro hγ
      funext k
      unfold gramAntiCollusionWeights gramAntiCollusionIndicator
      simp only [hall2, hγ, ↓reduceIte, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul, mul_one, equalWeights6]
      norm_num
    have hle : γ_lock ≤ 2 →
        gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = fun _ => 0 := by
      intro hγ
      funext k
      unfold gramAntiCollusionWeights gramAntiCollusionIndicator
      simp only [hall2, not_lt.mpr hγ, ↓reduceIte, Finset.sum_const_zero, div_zero]
    refine ⟨hgt, hle, ?_⟩
    rcases lt_or_ge 2 γ_lock with hγ | hγ
    · rw [hgt hγ]
      obtain ⟨p0, p1, p2, p3⟩ := pooledScore_sectorScoreByz6_eval 0 equalWeights6
      unfold topMargin4 maxRivalScore4
      rw [p0, p1, p2, p3]
      simp [equalWeights6]
      norm_num
    · rw [hle hγ]
      obtain ⟨p0, p1, p2, p3⟩ := pooledScore_sectorScoreByz6_eval 0 (fun _ => 0)
      unfold topMargin4 maxRivalScore4
      rw [p0, p1, p2, p3]
      norm_num
  exact ⟨hrows, hparam, hmid, hunif, hzero⟩

private lemma meanAnchorScore_sectorScoreByz6 (ε : ℝ) (m_good m_bad : ℕ) :
    meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 0 =
      ((m_good : ℝ) * (1 - ε) + (m_bad : ℝ) * ε) / ((m_good + m_bad : ℕ) : ℝ) ∧
    meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 1 =
      ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) ∧
    meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 2 =
      ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) ∧
    meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 3 =
      (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) ∧
    meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 4 =
      (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) ∧
    meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 5 =
      (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
  · unfold meanAnchorScore
    simp [sectorScoreByz6, sectorScore3, constErr3]

private lemma anchor_majority_parametric_rescue {ε γ_anc : ℝ} {m_good m_bad : ℕ}
    (hε0 : 0 ≤ ε) (hm : 0 < m_good + m_bad)
    (hγ_lo : (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) < γ_anc)
    (hγ_hi : γ_anc ≤ ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ)) :
    let τ_anc := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad
    (∑ j : Fin 6, binaryGateIndicator τ_anc γ_anc j) = 3 ∧
    (∀ j : Fin 6, 0 ≤ binaryGateWeights τ_anc γ_anc j) ∧
    (∑ j : Fin 6, binaryGateWeights τ_anc γ_anc j) = 1 ∧
    binaryGateWeights τ_anc γ_anc = hybridWeights6 ∧
    pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_anc γ_anc) =
      pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 ∧
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_anc γ_anc)) =
      1 - (4 / 3 : ℝ) * ε := by
  dsimp only
  obtain ⟨hA0, hA1, hA2, hA3, hA4, hA5⟩ := meanAnchorScore_sectorScoreByz6 ε m_good m_bad
  have hm_pos : (0 : ℝ) < ((m_good + m_bad : ℕ) : ℝ) := by exact_mod_cast hm
  have hcoh : ∀ k : Fin 3, γ_anc ≤
      meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad (k.castAdd 3) := fun k => by
    fin_cases k
    · change γ_anc ≤ meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 0
      rw [hA0]
      have hmb : (0 : ℝ) ≤ (m_bad : ℝ) * ε := mul_nonneg (Nat.cast_nonneg _) hε0
      have hle : ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) ≤
          ((m_good : ℝ) * (1 - ε) + (m_bad : ℝ) * ε) / ((m_good + m_bad : ℕ) : ℝ) :=
        div_le_div_of_nonneg_right (by linarith) (le_of_lt hm_pos)
      exact le_trans hγ_hi hle
    · change γ_anc ≤ meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 1
      rw [hA1]; exact hγ_hi
    · change γ_anc ≤ meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 2
      rw [hA2]; exact hγ_hi
  have hbyz : ∀ k : Fin 3,
      meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad (Fin.natAdd 3 k) < γ_anc := fun k => by
    fin_cases k
    · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 3 < γ_anc
      rw [hA3]; exact hγ_lo
    · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 4 < γ_anc
      rw [hA4]; exact hγ_lo
    · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 5 < γ_anc
      rw [hA5]; exact hγ_lo
  have hres := cross_sector_covariance_rival_cancellation_and_hybrid_pooling.2.2.1.1
    (constErr3 ε) (meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad) γ_anc hcoh hbyz
  refine ⟨hres.1, hres.2.1, hres.2.2.1, hres.2.2.2.1, hres.2.2.2.2.1, ?_⟩
  rw [hres.2.2.2.2.1]
  exact (cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 ε).2.2.2.1

private lemma partB2_grounded_anchors :
    (∀ (ε γ_anc : ℝ) (m_good : ℕ), 1 ≤ m_good → 0 < γ_anc → γ_anc ≤ 1 - ε →
      let τ_clean := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0
      (∀ k : Fin 3, τ_clean (k.castAdd 3) = 1 - ε) ∧
      (∀ k : Fin 3, τ_clean (Fin.natAdd 3 k) = 0) ∧
      binaryGateWeights τ_clean γ_anc = hybridWeights6 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_clean γ_anc)) =
        1 - (4 / 3 : ℝ) * ε) ∧
    (∀ (m_good : ℕ), 1 ≤ m_good →
      binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 0)) m_good 0) (1 / 2) =
        hybridWeights6 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 0))
        (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 0)) m_good 0) (1 / 2))) = 1) ∧
    (∀ (ε : ℝ) (m_good m_bad : ℕ), 0 ≤ ε → 0 < m_good + m_bad →
      let τ_anc := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad
      ((∀ (kh kb : Fin 3), τ_anc (Fin.natAdd 3 kb) < τ_anc (kh.castAdd 3)) ↔
        (m_bad : ℝ) < (m_good : ℝ) * (1 - ε)) ∧
      (∀ γ_anc : ℝ,
        (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) < γ_anc →
        γ_anc ≤ ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) →
        (∑ j : Fin 6, binaryGateIndicator τ_anc γ_anc j) = 3 ∧
        (∀ j : Fin 6, 0 ≤ binaryGateWeights τ_anc γ_anc j) ∧
        (∑ j : Fin 6, binaryGateWeights τ_anc γ_anc j) = 1 ∧
        binaryGateWeights τ_anc γ_anc = hybridWeights6 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_anc γ_anc)) =
          1 - (4 / 3 : ℝ) * ε ∧
        (ε < 3 / 4 →
          0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
            (binaryGateWeights τ_anc γ_anc))))) ∧
    (∀ ε : ℝ, 0 < ε →
      let τ_m2 := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1
      τ_m2 0 = 1 / 2 ∧ τ_m2 1 = (1 - ε) / 2 ∧ τ_m2 2 = (1 - ε) / 2 ∧
      τ_m2 3 = 1 / 2 ∧ τ_m2 4 = 1 / 2 ∧ τ_m2 5 = 1 / 2 ∧
      τ_m2 1 < τ_m2 3 ∧ τ_m2 2 < τ_m2 3 ∧
      (2 / 3 < ε → ∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
        0 < ∑ j : Fin 6, f (τ_m2 j) →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ_m2)) < 0)) ∧
    ((meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 1 = 1 / 4 ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 3 = 1 / 2 ∧
      (∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
        0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 j) →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
          (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1))) < 0) ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 0 = 1 / 2 ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 1 = 3 / 8 ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 3 = 1 / 4 ∧
      binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1) (5 / 16) =
        hybridWeights6 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
        (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1) (5 / 16))) =
        1 / 3) ∧
     (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 1 = 9 / 40 ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 3 = 1 / 4 ∧
      (∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
        0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 j) →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
          (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1))) < 0) ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 0 = 19 / 50 ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 1 = 6 / 25 ∧
      meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 3 = 1 / 5 ∧
      binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50) =
        hybridWeights6 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50))) =
        1 / 15)) := by
  have hclean : ∀ (ε γ_anc : ℝ) (m_good : ℕ), 1 ≤ m_good → 0 < γ_anc → γ_anc ≤ 1 - ε →
      let τ_clean := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0
      (∀ k : Fin 3, τ_clean (k.castAdd 3) = 1 - ε) ∧
      (∀ k : Fin 3, τ_clean (Fin.natAdd 3 k) = 0) ∧
      binaryGateWeights τ_clean γ_anc = hybridWeights6 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_clean γ_anc)) =
        1 - (4 / 3 : ℝ) * ε := by
    intro ε γ_anc m_good hmg hγ0 hγ1
    dsimp only
    obtain ⟨hA0, hA1, hA2, hA3, hA4, hA5⟩ := meanAnchorScore_sectorScoreByz6 ε m_good 0
    have hmg_pos : (0 : ℝ) < (m_good : ℝ) := by exact_mod_cast hmg
    have hhon : ∀ k : Fin 3,
        meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 (k.castAdd 3) = 1 - ε := fun k => by
      fin_cases k
      · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 0 = 1 - ε
        rw [hA0]; simp [mul_div_cancel_left₀ _ hmg_pos.ne']
      · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 1 = 1 - ε
        rw [hA1]; simp [mul_div_cancel_left₀ _ hmg_pos.ne']
      · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 2 = 1 - ε
        rw [hA2]; simp [mul_div_cancel_left₀ _ hmg_pos.ne']
    have hbyz : ∀ k : Fin 3,
        meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 (Fin.natAdd 3 k) = 0 := fun k => by
      fin_cases k
      · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 3 = 0; rw [hA3]; simp
      · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 4 = 0; rw [hA4]; simp
      · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0 5 = 0; rw [hA5]; simp
    have hres := cross_sector_covariance_rival_cancellation_and_hybrid_pooling.2.2.1.1
      (constErr3 ε) (meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0) γ_anc
      (fun k => by rw [hhon k]; exact hγ1) (fun k => by rw [hbyz k]; exact hγ0)
    refine ⟨hhon, hbyz, hres.2.2.2.1, ?_⟩
    rw [hres.2.2.2.2.1]
    exact (cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 ε).2.2.2.1
  have hzero : ∀ m_good : ℕ, 1 ≤ m_good →
      binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 0)) m_good 0) (1 / 2) =
        hybridWeights6 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 0))
        (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 0)) m_good 0) (1 / 2))) = 1 := by
    intro m_good hmg
    have hc := hclean 0 (1 / 2) m_good hmg (by norm_num) (by norm_num)
    exact ⟨hc.2.2.1, by rw [hc.2.2.2]; norm_num⟩
  have hparam : ∀ (ε : ℝ) (m_good m_bad : ℕ), 0 ≤ ε → 0 < m_good + m_bad →
      let τ_anc := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad
      ((∀ (kh kb : Fin 3), τ_anc (Fin.natAdd 3 kb) < τ_anc (kh.castAdd 3)) ↔
        (m_bad : ℝ) < (m_good : ℝ) * (1 - ε)) ∧
      (∀ γ_anc : ℝ,
        (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) < γ_anc →
        γ_anc ≤ ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) →
        (∑ j : Fin 6, binaryGateIndicator τ_anc γ_anc j) = 3 ∧
        (∀ j : Fin 6, 0 ≤ binaryGateWeights τ_anc γ_anc j) ∧
        (∑ j : Fin 6, binaryGateWeights τ_anc γ_anc j) = 1 ∧
        binaryGateWeights τ_anc γ_anc = hybridWeights6 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_anc γ_anc)) =
          1 - (4 / 3 : ℝ) * ε ∧
        (ε < 3 / 4 →
          0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
            (binaryGateWeights τ_anc γ_anc)))) := by
    intro ε m_good m_bad hε0 hm
    dsimp only
    obtain ⟨hA0, hA1, hA2, hA3, hA4, hA5⟩ := meanAnchorScore_sectorScoreByz6 ε m_good m_bad
    have hm_pos : (0 : ℝ) < ((m_good + m_bad : ℕ) : ℝ) := by exact_mod_cast hm
    refine ⟨?_, fun γ_anc hlo hhi => ?_⟩
    · constructor
      · intro hall
        have h13 := hall 1 0
        change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 3 <
          meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 1 at h13
        rw [hA3, hA1, div_lt_div_iff_of_pos_right hm_pos] at h13
        exact h13
      · intro hmaj kh kb
        have hmb_nn : (0 : ℝ) ≤ (m_bad : ℝ) * ε := mul_nonneg (Nat.cast_nonneg _) hε0
        have hlt1 : (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) <
            ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) :=
          div_lt_div_of_pos_right hmaj hm_pos
        have hlt0 : (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) <
            ((m_good : ℝ) * (1 - ε) + (m_bad : ℝ) * ε) / ((m_good + m_bad : ℕ) : ℝ) :=
          div_lt_div_of_pos_right (by linarith) hm_pos
        fin_cases kb <;> fin_cases kh
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 3 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 0
          rw [hA3, hA0]; exact hlt0
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 3 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 1
          rw [hA3, hA1]; exact hlt1
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 3 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 2
          rw [hA3, hA2]; exact hlt1
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 4 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 0
          rw [hA4, hA0]; exact hlt0
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 4 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 1
          rw [hA4, hA1]; exact hlt1
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 4 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 2
          rw [hA4, hA2]; exact hlt1
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 5 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 0
          rw [hA5, hA0]; exact hlt0
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 5 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 1
          rw [hA5, hA1]; exact hlt1
        · change meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 5 <
            meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad 2
          rw [hA5, hA2]; exact hlt1
    · obtain ⟨hs, hnn, hsw, hw, _, htm⟩ := anchor_majority_parametric_rescue hε0 hm hlo hhi
      exact ⟨hs, hnn, hsw, hw, htm, fun hε34 => by rw [htm]; linarith⟩
  have hm2 : ∀ ε : ℝ, 0 < ε →
      let τ_m2 := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1
      τ_m2 0 = 1 / 2 ∧ τ_m2 1 = (1 - ε) / 2 ∧ τ_m2 2 = (1 - ε) / 2 ∧
      τ_m2 3 = 1 / 2 ∧ τ_m2 4 = 1 / 2 ∧ τ_m2 5 = 1 / 2 ∧
      τ_m2 1 < τ_m2 3 ∧ τ_m2 2 < τ_m2 3 ∧
      (2 / 3 < ε → ∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
        0 < ∑ j : Fin 6, f (τ_m2 j) →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ_m2)) < 0) := by
    intro ε hε
    dsimp only
    obtain ⟨h0, h1, h2, h3, h4, h5⟩ := meanAnchorScore_sectorScoreByz6 ε 1 1
    have e0 : meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1 0 = 1 / 2 := by
      rw [h0]; norm_num
    have e1 : meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1 1 = (1 - ε) / 2 := by
      rw [h1]; norm_num
    have e2 : meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1 2 = (1 - ε) / 2 := by
      rw [h2]; norm_num
    have e3 : meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1 3 = 1 / 2 := by
      rw [h3]; norm_num
    have e4 : meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1 4 = 1 / 2 := by
      rw [h4]; norm_num
    have e5 : meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1 5 = 1 / 2 := by
      rw [h5]; norm_num
    refine ⟨e0, e1, e2, e3, e4, e5, by linarith, by linarith, fun h23 f hf_m hf_nn hZ => ?_⟩
    exact (universal_monotone_single_sector_nogo h23 hf_m hf_nn
      (Or.inr (by linarith)) e3 e4 e5 hZ).2.2
  have hm2_half_nogo : ∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
      0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 j) →
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
        (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1))) < 0 := by
    intro f hf_m hf_nn hZ
    set τ := meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1
    obtain ⟨h0, h1, h2, h3, h4, h5⟩ := meanAnchorScore_sectorScoreByz6 (1 / 2) 1 1
    have e0 : τ 0 = 1 / 2 := by change meanAnchorScore _ 1 1 0 = _; rw [h0]; norm_num
    have e1 : τ 1 = 1 / 4 := by change meanAnchorScore _ 1 1 1 = _; rw [h1]; norm_num
    have e2 : τ 2 = 1 / 4 := by change meanAnchorScore _ 1 1 2 = _; rw [h2]; norm_num
    have e3 : τ 3 = 1 / 2 := by change meanAnchorScore _ 1 1 3 = _; rw [h3]; norm_num
    have e4 : τ 4 = 1 / 2 := by change meanAnchorScore _ 1 1 4 = _; rw [h4]; norm_num
    have e5 : τ 5 = 1 / 2 := by change meanAnchorScore _ 1 1 5 = _; rw [h5]; norm_num
    have huv : f (1 / 4) ≤ f (1 / 2) := hf_m (by norm_num)
    have hZeq : (∑ j : Fin 6, f (τ j)) = 2 * f (1 / 4) + 4 * f (1 / 2) := by
      rw [Fin.sum_univ_six, e0, e1, e2, e3, e4, e5]; ring
    have hv_pos : 0 < f (1 / 2) := by linarith [hf_nn (1 / 4)]
    obtain ⟨s0, s1, _, _⟩ := pooledScore_sectorScoreByz6_eval (1 / 2) (monoScoreWeights f τ)
    have hs_lt : pooledScore (sectorScoreByz6 (constErr3 (1 / 2))) (monoScoreWeights f τ) 0 <
        pooledScore (sectorScoreByz6 (constErr3 (1 / 2))) (monoScoreWeights f τ) 1 := by
      rw [s0, s1]
      unfold monoScoreWeights
      rw [e0, e1, e2, e3, e4, e5]
      have hdiff : ((1 / 2 : ℝ) * (f (1 / 2) / ∑ j : Fin 6, f (τ j)) +
          (f (1 / 2) / ∑ j : Fin 6, f (τ j) + f (1 / 2) / ∑ j : Fin 6, f (τ j) +
            f (1 / 2) / ∑ j : Fin 6, f (τ j))) -
          (1 - 1 / 2) * (f (1 / 2) / ∑ j : Fin 6, f (τ j) + f (1 / 4) / ∑ j : Fin 6, f (τ j) +
            f (1 / 4) / ∑ j : Fin 6, f (τ j)) =
          (3 * f (1 / 2) - f (1 / 4)) / ∑ j : Fin 6, f (τ j) := by ring
      have hpos : 0 < (3 * f (1 / 2) - f (1 / 4)) / ∑ j : Fin 6, f (τ j) :=
        div_pos (by linarith) hZ
      linarith
    unfold topMargin4 maxRivalScore4
    have hle : pooledScore (sectorScoreByz6 (constErr3 (1 / 2))) (monoScoreWeights f τ) 1 ≤
        max (pooledScore (sectorScoreByz6 (constErr3 (1 / 2))) (monoScoreWeights f τ) 1)
          (max (pooledScore (sectorScoreByz6 (constErr3 (1 / 2))) (monoScoreWeights f τ) 2)
            (pooledScore (sectorScoreByz6 (constErr3 (1 / 2))) (monoScoreWeights f τ) 3)) :=
      le_max_left _ _
    linarith
  have hinst :
      (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 1 = 1 / 4 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 3 = 1 / 2 ∧
       (∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
         0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 j) →
         topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
           (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1))) < 0) ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 0 = 1 / 2 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 1 = 3 / 8 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 3 = 1 / 4 ∧
       binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1) (5 / 16) =
         hybridWeights6 ∧
       topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
         (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1) (5 / 16))) =
         1 / 3) ∧
      (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 1 = 9 / 40 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 3 = 1 / 4 ∧
       (∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
         0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 j) →
         topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
           (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1))) < 0) ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 0 = 19 / 50 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 1 = 6 / 25 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 3 = 1 / 5 ∧
       binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50) =
         hybridWeights6 ∧
       topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
         (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50))) =
         1 / 15) := by
    have h12_11 := meanAnchorScore_sectorScoreByz6 (1 / 2) 1 1
    have h12_31 := meanAnchorScore_sectorScoreByz6 (1 / 2) 3 1
    have h12_res := (hparam (1 / 2) 3 1 (by norm_num) (by omega)).2 (5 / 16)
      (by norm_num) (by norm_num)
    have h710_31 := meanAnchorScore_sectorScoreByz6 (7 / 10) 3 1
    have h710_41 := meanAnchorScore_sectorScoreByz6 (7 / 10) 4 1
    have h710_res := (hparam (7 / 10) 4 1 (by norm_num) (by omega)).2 (11 / 50)
      (by norm_num) (by norm_num)
    refine ⟨⟨by rw [h12_11.2.1]; norm_num, by rw [h12_11.2.2.2.1]; norm_num, hm2_half_nogo,
        by rw [h12_31.1]; norm_num, by rw [h12_31.2.1]; norm_num,
        by rw [h12_31.2.2.2.1]; norm_num, h12_res.2.2.2.1,
        by rw [h12_res.2.2.2.2.1]; norm_num⟩,
      ⟨by rw [h710_31.2.1]; norm_num, by rw [h710_31.2.2.2.1]; norm_num,
        fun f hf_m hf_nn hZ => ?_,
        by rw [h710_41.1]; norm_num, by rw [h710_41.2.1]; norm_num,
        by rw [h710_41.2.2.2.1]; norm_num, h710_res.2.2.2.1,
        by rw [h710_res.2.2.2.2.1]; norm_num⟩⟩
    have h3 : meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 3 = 1 / 4 := by
      rw [h710_31.2.2.2.1]; norm_num
    have h4 : meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 4 = 1 / 4 := by
      rw [h710_31.2.2.2.2.1]; norm_num
    have h5 : meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 5 = 1 / 4 := by
      rw [h710_31.2.2.2.2.2]; norm_num
    have h2 : meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 2 ≤ 1 / 4 := by
      rw [h710_31.2.2.1]; norm_num
    exact (universal_monotone_single_sector_nogo (ε := 7 / 10) (τ_b := 1 / 4)
      (by norm_num) hf_m hf_nn (Or.inr h2) h3 h4 h5 hZ).2.2
  exact ⟨hclean, hzero, hparam, hm2, hinst⟩

private lemma partC_mono_lohe_failure :
    ∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) → 0 < ∑ j : Fin 6, f (overlapTau6 j) →
      let s_mono := pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) (monoScoreWeights f overlapTau6)
      let D_mono := fourTargetDrive s_mono
      let q_mono := loheFourTargetCurve s_mono
      (∑ y : Fin 4, s_mono y) = 1 ∧
      0 < ‖D_mono‖ ∧
      q_mono 0 = unbiasedMidQuat4 ∧
      (∀ t : ℝ, ‖q_mono t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_mono (loheRHS (q_mono t) (-D_mono)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_mono τ) D_mono)
          (-(‖loheRHS (q_mono t) (-D_mono)‖ ^ 2)) t ∧
        -(‖loheRHS (q_mono t) (-D_mono)‖ ^ 2) < 0) ∧
      (∀ y : Fin 4, Tendsto (fun t => inner ℝ (q_mono t) (qBasis y))
        atTop (nhds (s_mono y / ‖D_mono‖))) ∧
      ¬ (∀ r : Fin 3, s_mono r.succ / ‖D_mono‖ < s_mono 0 / ‖D_mono‖) := by
  intro f hf_m hf_nn hZ
  dsimp only
  have hng := universal_monotone_single_sector_nogo (ε := 7 / 10) (τ_b := 1 / 2)
    (by norm_num) hf_m hf_nn (Or.inr (by simp [overlapTau6]; norm_num))
    (by simp [overlapTau6]) (by simp [overlapTau6]) (by simp [overlapTau6]) hZ
  set s_mono := pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) (monoScoreWeights f overlapTau6)
  have hsum1 : (∑ y : Fin 4, s_mono y) = 1 :=
    pooledScore_sectorScoreByz6_sum (7 / 10) hng.2.1
  have hlohe := cross_sector_covariance_rival_cancellation_and_hybrid_pooling.2.2.2.1
    s_mono (by rw [hsum1]; norm_num)
  have hstrict_diss : ∀ t : ℝ, -(‖loheRHS (loheFourTargetCurve s_mono t) (-(fourTargetDrive s_mono))‖ ^ 2) < 0 := by
    intro t
    by_cases h1 : s_mono 0 ≠ s_mono 1
    · exact (hlohe.2.2.2.2.2.1 0 1 h1 t).2
    · by_cases h2 : s_mono 0 ≠ s_mono 2
      · exact (hlohe.2.2.2.2.2.1 0 2 h2 t).2
      · by_cases h3 : s_mono 0 ≠ s_mono 3
        · exact (hlohe.2.2.2.2.2.1 0 3 h3 t).2
        · push Not at h1 h2 h3
          exfalso
          have htm0 : topMargin4 s_mono = 0 := by
            unfold topMargin4 maxRivalScore4
            rw [← h1, ← h2, ← h3, max_self, max_self, sub_self]
          linarith [hng.2.2]
  have hfail : ¬ (∀ r : Fin 3,
      s_mono r.succ / ‖fourTargetDrive s_mono‖ < s_mono 0 / ‖fourTargetDrive s_mono‖) := by
    rw [hlohe.2.2.2.2.2.2.2.2.2.2.2.2]
    exact not_lt.mpr (le_of_lt hng.2.2)
  exact ⟨hsum1, hlohe.1, hlohe.2.1, hlohe.2.2.1, hlohe.2.2.2.1,
    fun t => ⟨hlohe.2.2.2.2.1 t, hstrict_diss t⟩,
    hlohe.2.2.2.2.2.2.2.2.2.2.1, hfail⟩

private lemma partC_rescue_lohe_flow :
    let w_gram := gramAntiCollusionWeights (sectorScoreByz6 (constErr3 (7 / 10))) (5 / 2)
    let w_anc := binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50)
    let s_res := pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) w_gram
    let D_res := fourTargetDrive s_res
    let q_res := loheFourTargetCurve s_res
    w_gram = hybridWeights6 ∧
    w_anc = hybridWeights6 ∧
    pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) w_anc = s_res ∧
    s_res 0 = 3 / 10 ∧
    (∀ r : Fin 3, s_res r.succ = 7 / 30) ∧
    topMargin4 s_res = 1 / 15 ∧
    q_res 0 = unbiasedMidQuat4 ∧
    (∀ t : ℝ, ‖q_res t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q_res (loheRHS (q_res t) (-D_res)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_res τ) D_res)
        (-(‖loheRHS (q_res t) (-D_res)‖ ^ 2)) t ∧
      -(‖loheRHS (q_res t) (-D_res)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q_res τ) (qBasis 0)) (1 / 20 : ℝ) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q_res τ) (qBasis 0)) (-(1 / 20 : ℝ)) 0 ∧
    (∀ r : Fin 3, HasDerivAt (fun τ => inner ℝ (q_res τ) (qBasis r.succ)) (-(1 / 60 : ℝ)) 0) ∧
    (∀ r : Fin 3, HasDerivAt (fun τ => inner ℝ (q_res τ) (qBasis 0) - inner ℝ (q_res τ) (qBasis r.succ))
      (1 / 15 : ℝ) 0) ∧
    Tendsto (fun t => inner ℝ (q_res t) (qBasis 0)) atTop (nhds (9 / Real.sqrt 228)) ∧
    (∀ r : Fin 3, Tendsto (fun t => inner ℝ (q_res t) (qBasis r.succ))
      atTop (nhds (7 / Real.sqrt 228))) ∧
    7 / Real.sqrt 228 < 1 / 2 ∧
    1 / 2 < 9 / Real.sqrt 228 := by
  dsimp only
  have hg := gramAntiCollusion_parametric_rescue (ε := 7 / 10) (γ_lock := 5 / 2)
    (by norm_num) (by norm_num)
  have ha := partB2_grounded_anchors.2.2.2.2.2.2.2.2.2.2.2.1
  set w_gram := gramAntiCollusionWeights (sectorScoreByz6 (constErr3 (7 / 10))) (5 / 2)
  set w_anc := binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50)
  set s_res := pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) w_gram
  have hw_gram : w_gram = hybridWeights6 := hg.2.2.2.2.2.1
  have hw_anc : w_anc = hybridWeights6 := ha
  have hs_eq : pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) w_anc = s_res := by
    rw [hw_anc]; simp only [s_res, hw_gram]
  have hpool3 : s_res = pooledScore (sectorScore3 (constErr3 (7 / 10))) equalWeights3 :=
    hg.2.2.2.2.2.2.1
  have hsymm := cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 (7 / 10)
  have hs0 : s_res 0 = 3 / 10 := by rw [hpool3, hsymm.1]; norm_num
  have hsr : ∀ r : Fin 3, s_res r.succ = 7 / 30 := fun r => by
    rw [hpool3, hsymm.2.1 r]; norm_num
  have htm : topMargin4 s_res = 1 / 15 := by rw [hg.2.2.2.2.2.2.2]; norm_num
  have hsum1 : (∑ y : Fin 4, s_res y) = 1 := by
    rw [Fin.sum_univ_four, hs0,
      show s_res 1 = s_res (0 : Fin 3).succ from rfl,
      show s_res 2 = s_res (1 : Fin 3).succ from rfl,
      show s_res 3 = s_res (2 : Fin 3).succ from rfl,
      hsr 0, hsr 1, hsr 2]
    norm_num
  have hlohe := cross_sector_covariance_rival_cancellation_and_hybrid_pooling.2.2.2.1
    s_res (by rw [hsum1]; norm_num)
  have hnormD : ‖fourTargetDrive s_res‖ = Real.sqrt 228 / 30 := by
    have hsq : ‖fourTargetDrive s_res‖ ^ 2 = (Real.sqrt 228 / 30) ^ 2 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      unfold fourTargetDrive
      rw [Fin.sum_univ_four, hs0,
        show s_res 1 = s_res (0 : Fin 3).succ from rfl,
        show s_res 2 = s_res (1 : Fin 3).succ from rfl,
        show s_res 3 = s_res (2 : Fin 3).succ from rfl,
        hsr 0, hsr 1, hsr 2]
      simp [qBasis, div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 228)]
      norm_num
    nlinarith [norm_nonneg (fourTargetDrive s_res), Real.sqrt_nonneg 228]
  have hs0_ne_s1 : s_res 0 ≠ s_res 1 := by
    rw [hs0, show s_res 1 = s_res (0 : Fin 3).succ from rfl, hsr 0]; norm_num
  have hsq228_pos : 0 < Real.sqrt 228 := Real.sqrt_pos.mpr (by norm_num)
  have hlim0_val : s_res 0 / ‖fourTargetDrive s_res‖ = 9 / Real.sqrt 228 := by
    rw [hs0, hnormD]
    field_simp [hsq228_pos.ne']
    norm_num
  have hlimr_val : ∀ r : Fin 3, s_res r.succ / ‖fourTargetDrive s_res‖ = 7 / Real.sqrt 228 := fun r => by
    rw [hsr r, hnormD]
    field_simp [hsq228_pos.ne']
  have h7_lt : 7 / Real.sqrt 228 < 1 / 2 := by
    rw [div_lt_div_iff₀ hsq228_pos (by norm_num)]
    have h14 : (14 : ℝ) ^ 2 < Real.sqrt 228 ^ 2 := by
      rw [Real.sq_sqrt (by norm_num)]; norm_num
    nlinarith [hsq228_pos, h14]
  have h9_gt : 1 / 2 < 9 / Real.sqrt 228 := by
    rw [div_lt_div_iff₀ (by norm_num) hsq228_pos]
    have h18 : Real.sqrt 228 ^ 2 < (18 : ℝ) ^ 2 := by
      rw [Real.sq_sqrt (by norm_num)]; norm_num
    nlinarith [hsq228_pos, h18]
  refine ⟨hw_gram, hw_anc, hs_eq, hs0, hsr, htm, hlohe.2.1, hlohe.2.2.1, hlohe.2.2.2.1,
    fun t => ⟨hlohe.2.2.2.2.1 t, (hlohe.2.2.2.2.2.1 0 1 hs0_ne_s1 t).2⟩,
    ?_, ?_, fun r => ?_, fun r => ?_, ?_, fun r => ?_, h7_lt, h9_gt⟩
  · convert hlohe.2.2.2.2.2.2.2.1 0 using 1
    rw [hs0, hsum1]; norm_num
  · convert hlohe.2.2.2.2.2.2.2.2.1 using 1
    rw [hs0, hsum1]; norm_num
  · convert hlohe.2.2.2.2.2.2.2.1 r.succ using 1
    rw [hsr r, hsum1]; norm_num
  · convert hlohe.2.2.2.2.2.2.2.2.2.1 r.succ using 1
    rw [hs0, hsr r]; norm_num
  · simpa [hlim0_val] using hlohe.2.2.2.2.2.2.2.2.2.2.1 0
  · simpa [hlimr_val r] using hlohe.2.2.2.2.2.2.2.2.2.2.1 r.succ

/-! ### Registered Headline Theorem 1 (`.rooted`, Rung 0) -/

/-- **Correlated-Bias Byzantine Pooling Pareto Frontier, Universal Monotone Single-Sector
Impossibility, Linear Gram-Lockstep Repulsion & Grounded-Anchor Majority Law on Full 4-Target
`S³ ⊂ ℍ` `loheRHS`** (Rung 0, `.rooted` via `Foundation.Rung0.loheRHS`).

Proves:
- **(a)** Exact unrestricted simplex Pareto upper bound (`topMargin4 ≤ 1 - (4/3)*ε` for all `ε ≤ 1`
  and all simplex vectors `w : Fin 6 → ℝ`, attained by `hybridWeights6`, giving sharp `3/4`
  unrestricted frontier) vs. exact 2-donor (`2/3`) & monotone single-sector (`2/3`) frontier;
  universal monotone single-sector impossibility over ALL nonnegative `Monotone f : ℝ → ℝ` whenever
  `ε > 2/3` and `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b`, with exact parametric attainment `1 - (3/2)*ε` (`< 0` iff
  `ε > 2/3`) on `overlapTau6`, kernel-proved necessity of `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b` (`ε = 17/25`,
  `topMargin4 = +1/325 > 0`), and `ε = 7/10` specializations ruling out every binary threshold
  `τ_min ≤ 1` and power `p : ℕ` on `overlapTau6` (plus clean `cohOverlapTau3` split at `2/5`).
- **(b)** Two exact pure-geometry escapes beyond monotone single-sector rules:
  (b1) zero-verifier linear Gram-lockstep repulsion for `2*(1 - ε)^2 + 3*ε < γ_lock < 2 + ε`
  (forcing `0 < ε < 1`, with `2 + ε^2` covering `(0, 3/4)` and single constant `γ_lock = 5/2`
  covering all `(2/3, 3/4)`), paired with the exact `ε = 0` symmetry converse (`lockstepRowSum = 2`,
  `topMargin4 = 0` for all `γ_lock : ℝ`: genuine simplex tie `equalWeights6` for `2 < γ_lock`,
  non-simplex all-rejected zero vector via Lean's `0 / 0 = 0` for `γ_lock ≤ 2`);
  (b2) minimal grounded-anchor residual `meanAnchorScore` breaking the `ε = 0` symmetry at
  `m_bad = 0`, satisfying the exact parametric majority law `(m_bad : ℝ) < (m_good : ℝ) * (1 - ε)`,
  with exact `m = 2` (`1, 1`) collapse converse for all `ε > 0` (and universal monotone failure
  both for `ε > 2/3` and at `ε = 1/2`), plus `ε = 1/2` (`m = 4` rescues `m = 2`) vs `ε = 7/10`
  (`m = 4` fails for all monotone rules; `m = 5` rescues) instantiations.
- **(c)** Full 4-target `S³ ⊂ ℍ` `loheRHS` + flat-ambient bilinear `Foundation.Rung0.motherEnergy`
  (`quatBondEnergy`) coupling at `ε = 7/10`: every nonnegative `Monotone f` on `overlapTau6` drives
  a strictly dissipative `loheRHS` flow that fails target-`0` steady-state dominance, whereas BOTH
  Gram-lockstep repulsion (`γ_lock = 5/2`) and grounded anchors (`m_good = 4, m_bad = 1, γ_anc = 11/50`)
  recover `hybridWeights6`, strictly dissipate `quatBondEnergy (q t) D`, yield `+1/15 > 0` initial
  target-vs-rival velocity margins against all 3 rivals, and converge to `9 / √228 > 1/2 > 7 / √228`. -/
theorem correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape :
    -- (a) Exact Unrestricted (3/4) vs. Monotone Single-Sector (2/3) Simplex Pareto Frontier & No-Go
    (((∀ ε : ℝ,
        (∀ j : Fin 3, 0 ≤ twoDonorWeights3 j) ∧
        (∑ j : Fin 3, twoDonorWeights3 j) = 1 ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 0 = 1 - ε ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 1 = ε / 2 ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 2 = ε / 2 ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 3 = 0 ∧
        (0 ≤ ε →
          maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) = ε / 2 ∧
          topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) =
            1 - (3 / 2 : ℝ) * ε) ∧
        (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) ↔ ε < 2 / 3) ∧
        (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) ↔ ε < 3 / 4)) ∧
      (∀ (ε : ℝ) (w : Fin 6 → ℝ), ε ≤ 1 → (∀ k : Fin 6, 0 ≤ w k) → (∑ k : Fin 6, w k) = 1 →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) w) ≤ 1 - (4 / 3 : ℝ) * ε) ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (2 / 3))) twoDonorWeights3) = 0 ∧
      (∀ ε : ℝ, 2 / 3 < ε → ε < 3 / 4 →
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) =
          1 - (4 / 3 : ℝ) * ε ∧
        0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) =
          1 - (3 / 2 : ℝ) * ε ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) < 0) ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10))) equalWeights3) = 1 / 15 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10))) twoDonorWeights3) = -(1 / 20)) ∧
     (∀ (ε τ_b : ℝ) (τ : Fin 6 → ℝ) (f : ℝ → ℝ),
        2 / 3 < ε → Monotone f → (∀ x : ℝ, 0 ≤ f x) →
        (τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b) →
        τ 3 = τ_b → τ 4 = τ_b → τ 5 = τ_b →
        0 < ∑ j : Fin 6, f (τ j) →
        (∀ k : Fin 6, 0 ≤ monoScoreWeights f τ k) ∧
        (∑ k : Fin 6, monoScoreWeights f τ k) = 1 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ)) < 0) ∧
     ((∀ ε : ℝ,
        (0 ≤ ε →
          topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
            (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) =
          1 - (3 / 2 : ℝ) * ε) ∧
        (0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) ↔
          ε < 2 / 3)) ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (2 / 3)))
        (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) = 0 ∧
      (let τ_exc : Fin 6 → ℝ := ![0, 1, 1, 1 / 2, 1 / 2, 1 / 2]
       let f_exc : ℝ → ℝ := fun x => if (1 : ℝ) ≤ x then 1 else 3 / 20
       Monotone f_exc ∧ (∀ x : ℝ, 0 ≤ f_exc x) ∧ 0 < ∑ j : Fin 6, f_exc (τ_exc j) ∧
       (∀ k : Fin 6, 0 ≤ monoScoreWeights f_exc τ_exc k) ∧
       (∑ k : Fin 6, monoScoreWeights f_exc τ_exc k) = 1 ∧
       topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (17 / 25)))
         (monoScoreWeights f_exc τ_exc)) = 1 / 325) ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) equalWeights6) = -(7 / 15) ∧
      (∀ τ_min : ℝ, τ_min ≤ 1 →
        0 < ∑ j : Fin 6, binaryGateIndicator overlapTau6 τ_min j ∧
        (∀ k : Fin 6, 0 ≤ binaryGateWeights overlapTau6 τ_min k) ∧
        (∑ k : Fin 6, binaryGateWeights overlapTau6 τ_min k) = 1 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
          (binaryGateWeights overlapTau6 τ_min)) < 0) ∧
      (∀ τ_min : ℝ, 2 / 5 < τ_min → τ_min ≤ 1 →
        binaryGateWeights cohOverlapTau3 τ_min = twoDonorWeights3 ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
          (binaryGateWeights cohOverlapTau3 τ_min)) = -(1 / 20)) ∧
      (∀ τ_min : ℝ, τ_min ≤ 2 / 5 →
        binaryGateWeights cohOverlapTau3 τ_min = equalWeights3 ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
          (binaryGateWeights cohOverlapTau3 τ_min)) = 1 / 15) ∧
      (∀ p : ℕ,
        0 < ∑ j : Fin 6, (overlapTau6 j) ^ p ∧
        (∀ k : Fin 6, 0 ≤ powerWeights overlapTau6 p k) ∧
        (∑ k : Fin 6, powerWeights overlapTau6 p k) = 1 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
          (powerWeights overlapTau6 p)) < 0))) ∧
    -- (b) Pure-Geometry Escapes Beyond Monotone Single-Sector Rules: Gram-Lockstep & Grounded Anchors
    (((∀ ε : ℝ,
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * (1 - ε) ^ 2 + 3 * ε ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = 2 * (1 - ε) ^ 2 ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 2 = 2 * (1 - ε) ^ 2 ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 = 2 + ε ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 4 = 2 + ε ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 5 = 2 + ε ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 -
          lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = 2 * ε * (1 - ε) ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 -
          lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 1 = ε * (5 - 2 * ε) ∧
        (2 + ε ^ 2) - lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 0 = ε * (1 - ε) ∧
        lockstepRowSum (sectorScoreByz6 (constErr3 ε)) 3 - (2 + ε ^ 2) = ε * (1 - ε)) ∧
      (∀ (ε γ_lock : ℝ),
        2 * (1 - ε) ^ 2 + 3 * ε < γ_lock → γ_lock < 2 + ε →
        0 < ε ∧ ε < 1 ∧
        (∑ j : Fin 6, gramAntiCollusionIndicator (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 3 ∧
        (∀ j : Fin 6, 0 ≤ gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) ∧
        (∑ j : Fin 6, gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock j) = 1 ∧
        gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock = hybridWeights6 ∧
        pooledScore (sectorScoreByz6 (constErr3 ε))
            (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock) =
          pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
            (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)) =
          1 - (4 / 3 : ℝ) * ε ∧
        (ε < 3 / 4 →
          0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
            (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) γ_lock)))) ∧
      (∀ ε : ℝ, 0 < ε → ε < 3 / 4 →
        gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (2 + ε ^ 2) = hybridWeights6 ∧
        0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (2 + ε ^ 2)))) ∧
      (∀ ε : ℝ, 2 / 3 < ε → ε < 3 / 4 →
        2 * (1 - ε) ^ 2 + 3 * ε < 5 / 2 ∧
        (5 / 2 : ℝ) < 2 + ε ∧
        gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (5 / 2) = hybridWeights6 ∧
        0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
          (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 ε)) (5 / 2)))) ∧
      ((∀ k : Fin 6, lockstepRowSum (sectorScoreByz6 (constErr3 0)) k = 2) ∧
       (∀ γ_lock : ℝ,
         (2 < γ_lock →
           gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = equalWeights6) ∧
         (γ_lock ≤ 2 →
           gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock = fun _ => 0) ∧
         topMargin4 (pooledScore (sectorScoreByz6 (constErr3 0))
           (gramAntiCollusionWeights (sectorScoreByz6 (constErr3 0)) γ_lock)) = 0))) ∧
     ((∀ (ε γ_anc : ℝ) (m_good : ℕ), 1 ≤ m_good → 0 < γ_anc → γ_anc ≤ 1 - ε →
        let τ_clean := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good 0
        (∀ k : Fin 3, τ_clean (k.castAdd 3) = 1 - ε) ∧
        (∀ k : Fin 3, τ_clean (Fin.natAdd 3 k) = 0) ∧
        binaryGateWeights τ_clean γ_anc = hybridWeights6 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_clean γ_anc)) =
          1 - (4 / 3 : ℝ) * ε) ∧
      (∀ (m_good : ℕ), 1 ≤ m_good →
        binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 0)) m_good 0) (1 / 2) =
          hybridWeights6 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 0))
          (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 0)) m_good 0) (1 / 2))) = 1) ∧
      (∀ (ε : ℝ) (m_good m_bad : ℕ), 0 ≤ ε → 0 < m_good + m_bad →
        let τ_anc := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) m_good m_bad
        ((∀ (kh kb : Fin 3), τ_anc (Fin.natAdd 3 kb) < τ_anc (kh.castAdd 3)) ↔
          (m_bad : ℝ) < (m_good : ℝ) * (1 - ε)) ∧
        (∀ γ_anc : ℝ,
          (m_bad : ℝ) / ((m_good + m_bad : ℕ) : ℝ) < γ_anc →
          γ_anc ≤ ((m_good : ℝ) * (1 - ε)) / ((m_good + m_bad : ℕ) : ℝ) →
          (∑ j : Fin 6, binaryGateIndicator τ_anc γ_anc j) = 3 ∧
          (∀ j : Fin 6, 0 ≤ binaryGateWeights τ_anc γ_anc j) ∧
          (∑ j : Fin 6, binaryGateWeights τ_anc γ_anc j) = 1 ∧
          binaryGateWeights τ_anc γ_anc = hybridWeights6 ∧
          topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (binaryGateWeights τ_anc γ_anc)) =
            1 - (4 / 3 : ℝ) * ε ∧
          (ε < 3 / 4 →
            0 < topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε))
              (binaryGateWeights τ_anc γ_anc))))) ∧
      (∀ ε : ℝ, 0 < ε →
        let τ_m2 := meanAnchorScore (sectorScoreByz6 (constErr3 ε)) 1 1
        τ_m2 0 = 1 / 2 ∧ τ_m2 1 = (1 - ε) / 2 ∧ τ_m2 2 = (1 - ε) / 2 ∧
        τ_m2 3 = 1 / 2 ∧ τ_m2 4 = 1 / 2 ∧ τ_m2 5 = 1 / 2 ∧
        τ_m2 1 < τ_m2 3 ∧ τ_m2 2 < τ_m2 3 ∧
        (2 / 3 < ε → ∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
          0 < ∑ j : Fin 6, f (τ_m2 j) →
          topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ_m2)) < 0)) ∧
      ((meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 1 = 1 / 4 ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 3 = 1 / 2 ∧
        (∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
          0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 j) →
          topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
            (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1))) < 0) ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 0 = 1 / 2 ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 1 = 3 / 8 ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1 3 = 1 / 4 ∧
        binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1) (5 / 16) =
          hybridWeights6 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (1 / 2)))
          (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 3 1) (5 / 16))) =
          1 / 3) ∧
       (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 1 = 9 / 40 ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 3 = 1 / 4 ∧
        (∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) →
          0 < ∑ j : Fin 6, f (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1 j) →
          topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
            (monoScoreWeights f (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 3 1))) < 0) ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 0 = 19 / 50 ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 1 = 6 / 25 ∧
        meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1 3 = 1 / 5 ∧
        binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50) =
          hybridWeights6 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
          (binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50))) =
          1 / 15)))) ∧
    -- (c) Full 4-Target S³ ⊂ ℍ loheRHS + Global Lyapunov quatBondEnergy Coupling at ε = 7/10
    ((∀ f : ℝ → ℝ, Monotone f → (∀ x : ℝ, 0 ≤ f x) → 0 < ∑ j : Fin 6, f (overlapTau6 j) →
        let s_mono := pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) (monoScoreWeights f overlapTau6)
        let D_mono := fourTargetDrive s_mono
        let q_mono := loheFourTargetCurve s_mono
        (∑ y : Fin 4, s_mono y) = 1 ∧
        0 < ‖D_mono‖ ∧
        q_mono 0 = unbiasedMidQuat4 ∧
        (∀ t : ℝ, ‖q_mono t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q_mono (loheRHS (q_mono t) (-D_mono)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_mono τ) D_mono)
            (-(‖loheRHS (q_mono t) (-D_mono)‖ ^ 2)) t ∧
          -(‖loheRHS (q_mono t) (-D_mono)‖ ^ 2) < 0) ∧
        (∀ y : Fin 4, Tendsto (fun t => inner ℝ (q_mono t) (qBasis y))
          atTop (nhds (s_mono y / ‖D_mono‖))) ∧
        ¬ (∀ r : Fin 3, s_mono r.succ / ‖D_mono‖ < s_mono 0 / ‖D_mono‖)) ∧
     (let w_gram := gramAntiCollusionWeights (sectorScoreByz6 (constErr3 (7 / 10))) (5 / 2)
      let w_anc := binaryGateWeights (meanAnchorScore (sectorScoreByz6 (constErr3 (7 / 10))) 4 1) (11 / 50)
      let s_res := pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) w_gram
      let D_res := fourTargetDrive s_res
      let q_res := loheFourTargetCurve s_res
      w_gram = hybridWeights6 ∧
      w_anc = hybridWeights6 ∧
      pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) w_anc = s_res ∧
      s_res 0 = 3 / 10 ∧
      (∀ r : Fin 3, s_res r.succ = 7 / 30) ∧
      topMargin4 s_res = 1 / 15 ∧
      q_res 0 = unbiasedMidQuat4 ∧
      (∀ t : ℝ, ‖q_res t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_res (loheRHS (q_res t) (-D_res)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_res τ) D_res)
          (-(‖loheRHS (q_res t) (-D_res)‖ ^ 2)) t ∧
        -(‖loheRHS (q_res t) (-D_res)‖ ^ 2) < 0) ∧
      HasDerivAt (fun τ => inner ℝ (q_res τ) (qBasis 0)) (1 / 20 : ℝ) 0 ∧
      HasDerivAt (fun τ => quatBondEnergy (q_res τ) (qBasis 0)) (-(1 / 20 : ℝ)) 0 ∧
      (∀ r : Fin 3, HasDerivAt (fun τ => inner ℝ (q_res τ) (qBasis r.succ)) (-(1 / 60 : ℝ)) 0) ∧
      (∀ r : Fin 3, HasDerivAt (fun τ => inner ℝ (q_res τ) (qBasis 0) - inner ℝ (q_res τ) (qBasis r.succ))
        (1 / 15 : ℝ) 0) ∧
      Tendsto (fun t => inner ℝ (q_res t) (qBasis 0)) atTop (nhds (9 / Real.sqrt 228)) ∧
      (∀ r : Fin 3, Tendsto (fun t => inner ℝ (q_res t) (qBasis r.succ))
        atTop (nhds (7 / Real.sqrt 228))) ∧
      7 / Real.sqrt 228 < 1 / 2 ∧
      1 / 2 < 9 / Real.sqrt 228)) := by
  have hPartA1 :
      (∀ ε : ℝ,
        (∀ j : Fin 3, 0 ≤ twoDonorWeights3 j) ∧
        (∑ j : Fin 3, twoDonorWeights3 j) = 1 ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 0 = 1 - ε ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 1 = ε / 2 ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 2 = ε / 2 ∧
        pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3 3 = 0 ∧
        (0 ≤ ε →
          maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) = ε / 2 ∧
          topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) =
            1 - (3 / 2 : ℝ) * ε) ∧
        (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) ↔ ε < 2 / 3) ∧
        (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) ↔ ε < 3 / 4)) ∧
      (∀ (ε : ℝ) (w : Fin 6 → ℝ), ε ≤ 1 → (∀ k : Fin 6, 0 ≤ w k) → (∑ k : Fin 6, w k) = 1 →
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) w) ≤ 1 - (4 / 3 : ℝ) * ε) ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (2 / 3))) twoDonorWeights3) = 0 ∧
      (∀ ε : ℝ, 2 / 3 < ε → ε < 3 / 4 →
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) =
          1 - (4 / 3 : ℝ) * ε ∧
        0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) =
          1 - (3 / 2 : ℝ) * ε ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) < 0) ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10))) equalWeights3) = 1 / 15 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10))) twoDonorWeights3) = -(1 / 20) := by
    refine ⟨fun ε => ?_, fun _ _ hε1 hnn hsum => topMargin4_byz6_le_hybrid hε1 hnn hsum,
      ?_, fun ε hlo hhi => ?_, ?_, ?_⟩
    · have h2 := twoDonorWeights3_eval ε
      have h3 := (cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 ε).2.2.2.2
      exact ⟨h2.1, h2.2.1, h2.2.2.1, h2.2.2.2.1, h2.2.2.2.2.1, h2.2.2.2.2.2.1,
        h2.2.2.2.2.2.2.1, h2.2.2.2.2.2.2.2, h3⟩
    · rw [((twoDonorWeights3_eval (2 / 3)).2.2.2.2.2.2.1 (by norm_num)).2]; norm_num
    · have h3 := (cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 ε).2.2.2.1
      have h2 := ((twoDonorWeights3_eval ε).2.2.2.2.2.2.1 (by linarith)).2
      exact ⟨h3, by rw [h3]; linarith, h2, by rw [h2]; linarith⟩
    · rw [(cross_sector_covariance_rival_cancellation_and_hybrid_pooling.1.2.1 (7 / 10)).2.2.2.1]
      norm_num
    · rw [((twoDonorWeights3_eval (7 / 10)).2.2.2.2.2.2.1 (by norm_num)).2]; norm_num
  exact ⟨⟨hPartA1,
      fun _ _ _ _ hε hmono hnn hbeat h3 h4 h5 hZ =>
        universal_monotone_single_sector_nogo hε hmono hnn hbeat h3 h4 h5 hZ,
      partA_overlap_specializations⟩,
    ⟨partB1_gram_lockstep, partB2_grounded_anchors⟩,
    ⟨partC_mono_lohe_failure, partC_rescue_lohe_flow⟩⟩

end CorrelatedByzantineFrontier

/-! ============================================================================
    SECTION 2 — THEOREM 2: MICHAELIS–MENTEN HEADROOM TWO-SIDED FINITE-HORIZON
    LAG BOUNDS, CONTINUOUS-TIME BOUNDED-TARGET HOMEOSTATIC OSCILLATOR ODE &
    DIFFERENTIAL VS. COMMON-MODE-BLIND `S³ ⊂ ℍ` `loheRHS` RECRUITMENT
    ============================================================================ -/

section HeadroomLagAndContinuousOscillator

/-! ### Part (a)–(b) Definitions — Linear EMA, Headroom Factor, Bounded-Target Oscillator ODE -/

/-- Uncapped linear EMA familiarity update `h + α * (bg - h)` (contrasted with Wave 18's
headroom-damped `smoothDampedBgHbarStep`). -/
def linearEmaBgHbarStep (h α bg : ℝ) : ℝ :=
  h + α * (bg - h)

/-- Closed-form uncapped linear EMA trajectory `bg - (bg - h0) * (1 - α)^n` under constant
background drive `bg`. -/
def linearEmaBgHbarTraj (h0 α bg : ℝ) (n : ℕ) : ℝ :=
  bg - (bg - h0) * (1 - α) ^ n

/-- Michaelis–Menten headroom attenuation factor `(hCap - h) / ((hCap - h) + (bg - h))` multiplying
every upward innovation `bg > h` in `smoothDampedBgHbarStep` (for `h < hCap, h < bg`; downward
innovations `bg ≤ h` follow plain linear EMA with zero attenuation). -/
noncomputable def headroomFactor (h bg hCap : ℝ) : ℝ :=
  (hCap - h) / ((hCap - h) + (bg - h))

/-- Explicit closed-form finite step bound `⌊log((hCap - h0)/(hCap - c_tgt)) / (-log(1 - α/2))⌋ + 1`
after which `smoothDampedBgHbarTraj h0 α hCap bg` strictly exceeds `c_tgt ∈ (h0, hCap)` under any
stream with `∀ t, hCap ≤ bg t`. -/
noncomputable def mmLagClearStep (h0 hCap c_tgt α : ℝ) : ℕ :=
  Nat.floor (Real.log ((hCap - h0) / (hCap - c_tgt)) / (-Real.log (1 - α / 2))) + 1

/-- Continuous, piecewise-smooth (`C^∞` on `(-∞, hFloor)` and `(hFloor, ∞)`, with a
non-differentiable `C^0` ReLU hinge at `bg = hFloor`) saturating bounded target map
`hFloor + (hCap - hFloor) * (max (bg - hFloor) 0 / (max (bg - hFloor) 0 + c))`,
globally bounded inside `[hFloor, hCap)` for all `bg : ℝ` when `hFloor < hCap, 0 < c`. -/
noncomputable def saturatingBoundedTarget (hFloor hCap bg c : ℝ) : ℝ :=
  hFloor + (hCap - hFloor) * (max (bg - hFloor) 0 / (max (bg - hFloor) 0 + c))

/-- Continuous-time bounded-target homeostatic oscillator trajectory
`h(t) = hTgt + (h0 - hTgt) * exp(-κ * t)` solving `dh/dt = κ * (hTgt - h)`. -/
noncomputable def contHbarOsc (h0 hTgt κ t : ℝ) : ℝ :=
  hTgt + (h0 - hTgt) * Real.exp (-κ * t)

/-- Explicit closed-form crossing time `(1 / κ) * log((hTgt - h0) / (hTgt - h_sep))` at which
`contHbarOsc h0 hTgt κ` crosses `h_sep ∈ (h0, hTgt)`. -/
noncomputable def hbarCrossTime (h0 hTgt h_sep κ : ℝ) : ℝ :=
  (1 / κ) * Real.log ((hTgt - h0) / (hTgt - h_sep))

/-- Instantaneous upward velocity `κ * (hCap - h)` of the bounded-target homeostatic oscillator
when targeting the asymptotic ceiling `hTgt = hCap`. -/
def velBoundedTarget (h hCap κ : ℝ) : ℝ :=
  κ * (hCap - h)

/-- Instantaneous upward velocity `κ * (bg - h) * (hCap - h) / ((hCap - h) + (bg - h))` of the
continuous-time Michaelis–Menten headroom-damped flow. -/
noncomputable def velHeadroomMM (h bg hCap κ : ℝ) : ℝ :=
  κ * (bg - h) * (hCap - h) / ((hCap - h) + (bg - h))

/-! ### Private Lemmas for Theorem 2 -/

private lemma envelope_eq_matched_cure (h0 α hCap : ℝ) (hα1 : α < 1) (n : ℕ) :
    hCap - (hCap - h0) * (1 - α) ^ n = linearEmaBgHbarTraj h0 α hCap n ∧
    hCap - (hCap - h0) * (1 - α) ^ n = contHbarOsc h0 hCap (-Real.log (1 - α)) n := by
  refine ⟨by unfold linearEmaBgHbarTraj; ring, ?_⟩
  unfold contHbarOsc
  rw [show -(-Real.log (1 - α)) * (n : ℝ) = (n : ℝ) * Real.log (1 - α) by ring,
    Real.exp_nat_mul, Real.exp_log (by linarith)]
  ring

private lemma smoothDampedBgHbarStep_envelope {h α x hCap : ℝ}
    (hh : h < hCap) (hα0 : 0 < α) :
    smoothDampedBgHbarStep h α x hCap < hCap - (hCap - h) * (1 - α) := by
  unfold smoothDampedBgHbarStep
  have hhead : 0 < hCap - h := by linarith
  by_cases hx : x ≤ h
  · have h1 : max (0 : ℝ) (x - h) = 0 := max_eq_left (by linarith)
    have h2 : 0 ≤ max (0 : ℝ) (h - x) := le_max_left _ _
    rw [h1]
    simp only [mul_zero, zero_div, add_zero]
    nlinarith
  · push Not at hx
    have h1 : max (0 : ℝ) (x - h) = x - h := max_eq_right (by linarith)
    have h2 : max (0 : ℝ) (h - x) = 0 := max_eq_left (by linarith)
    rw [h1, h2]
    simp only [mul_zero, sub_zero]
    have hden_pos : 0 < (hCap - h) + (x - h) := by linarith
    have hfrac_lt : (x - h) / ((hCap - h) + (x - h)) < 1 :=
      (div_lt_one hden_pos).mpr (by linarith)
    have hstep_eq : α * (hCap - h) * (x - h) / ((hCap - h) + (x - h)) =
        α * (hCap - h) * ((x - h) / ((hCap - h) + (x - h))) := by ring
    rw [hstep_eq]
    have hmul : α * (hCap - h) * ((x - h) / ((hCap - h) + (x - h))) < α * (hCap - h) * 1 :=
      mul_lt_mul_of_pos_left hfrac_lt (mul_pos hα0 hhead)
    linarith

private lemma smoothDampedBgHbarTraj_envelope {h0 α hCap : ℝ} {bg : ℕ → ℝ}
    (h0c : h0 < hCap) (hα0 : 0 < α) (hα1 : α < 1) :
    ∀ n : ℕ, 1 ≤ n →
      smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α) ^ n := by
  intro n hn
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le' hn
  induction m with
  | zero =>
    simpa [smoothDampedBgHbarTraj] using smoothDampedBgHbarStep_envelope (x := bg 0) h0c hα0
  | succ k ih =>
    have ih' := ih (by omega)
    have hprev_lt : smoothDampedBgHbarTraj h0 α hCap bg (k + 1) < hCap := by
      have hpow : 0 < (hCap - h0) * (1 - α) ^ (k + 1) :=
        mul_pos (by linarith) (pow_pos (by linarith) (k + 1))
      linarith
    have hstep := smoothDampedBgHbarStep_envelope (x := bg (k + 1)) hprev_lt hα0
    change smoothDampedBgHbarStep (smoothDampedBgHbarTraj h0 α hCap bg (k + 1)) α (bg (k + 1)) hCap <
      hCap - (hCap - h0) * (1 - α) ^ (k + 1 + 1)
    have h1a : 0 < 1 - α := by linarith
    have hlin : hCap - (hCap - smoothDampedBgHbarTraj h0 α hCap bg (k + 1)) * (1 - α) <
        hCap - (hCap - h0) * (1 - α) ^ (k + 1 + 1) := by
      have hmul : (1 - α) * smoothDampedBgHbarTraj h0 α hCap bg (k + 1) <
          (1 - α) * (hCap - (hCap - h0) * (1 - α) ^ (k + 1)) :=
        mul_lt_mul_of_pos_left ih' h1a
      rw [pow_succ]
      linarith
    linarith

private lemma smoothDampedBgHbarTraj_lt_hCap {h0 α hCap : ℝ} {bg : ℕ → ℝ}
    (h0c : h0 < hCap) (hα0 : 0 < α) (hα1 : α < 1) (n : ℕ) :
    smoothDampedBgHbarTraj h0 α hCap bg n < hCap := by
  cases n with
  | zero => exact h0c
  | succ m =>
    have henv := smoothDampedBgHbarTraj_envelope (bg := bg) h0c hα0 hα1 (m + 1) (by omega)
    have hpow : 0 < (hCap - h0) * (1 - α) ^ (m + 1) :=
      mul_pos (by linarith) (pow_pos (by linarith) (m + 1))
    linarith

private lemma smoothDampedBgHbarStep_lower {h α x hCap : ℝ}
    (hh : h < hCap) (hα0 : 0 < α) (hx : hCap ≤ x) :
    h + (α / 2) * (hCap - h) ≤ smoothDampedBgHbarStep h α x hCap := by
  unfold smoothDampedBgHbarStep
  rw [max_eq_right (by linarith : (0 : ℝ) ≤ x - h),
    max_eq_left (by linarith : h - x ≤ 0)]
  simp only [mul_zero, sub_zero]
  have hden : 0 < (hCap - h) + (x - h) := by linarith
  have hdiff : α * (hCap - h) * (x - h) / ((hCap - h) + (x - h)) - (α / 2) * (hCap - h) =
      α * (hCap - h) * (x - hCap) / (2 * ((hCap - h) + (x - h))) := by
    field_simp [hden.ne']; ring
  have hnn : 0 ≤ α * (hCap - h) * (x - hCap) / (2 * ((hCap - h) + (x - h))) :=
    div_nonneg (mul_nonneg (mul_nonneg (le_of_lt hα0) (by linarith)) (by linarith)) (by linarith)
  linarith

private lemma smoothDampedBgHbarTraj_lower {h0 α hCap : ℝ} {bg : ℕ → ℝ}
    (h0c : h0 < hCap) (hα0 : 0 < α) (hα1 : α < 1) (hbg : ∀ t : ℕ, hCap ≤ bg t) :
    ∀ n : ℕ, hCap - (hCap - h0) * (1 - α / 2) ^ n ≤ smoothDampedBgHbarTraj h0 α hCap bg n := by
  intro n
  induction n with
  | zero => simp [smoothDampedBgHbarTraj]
  | succ k ih =>
    have hlt := smoothDampedBgHbarTraj_lt_hCap (bg := bg) h0c hα0 hα1 k
    have hstep := smoothDampedBgHbarStep_lower hlt hα0 (hbg k)
    change hCap - (hCap - h0) * (1 - α / 2) ^ (k + 1) ≤
      smoothDampedBgHbarStep (smoothDampedBgHbarTraj h0 α hCap bg k) α (bg k) hCap
    have h1a : 0 ≤ 1 - α / 2 := by linarith
    have hlin : hCap - (hCap - h0) * (1 - α / 2) ^ (k + 1) ≤
        smoothDampedBgHbarTraj h0 α hCap bg k +
          (α / 2) * (hCap - smoothDampedBgHbarTraj h0 α hCap bg k) := by
      have hmul : (1 - α / 2) * (hCap - (hCap - h0) * (1 - α / 2) ^ k) ≤
          (1 - α / 2) * smoothDampedBgHbarTraj h0 α hCap bg k :=
        mul_le_mul_of_nonneg_left ih h1a
      rw [pow_succ]
      linarith
    linarith

private lemma smoothDampedBgHbarTraj_tendsto_hCap {h0 α hCap : ℝ} {bg : ℕ → ℝ}
    (h0c : h0 < hCap) (hα0 : 0 < α) (hα1 : α < 1) (hbg : ∀ t : ℕ, hCap ≤ bg t) :
    Tendsto (smoothDampedBgHbarTraj h0 α hCap bg) atTop (nhds hCap) := by
  have hpow : Tendsto (fun n : ℕ => (1 - α / 2) ^ n) atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  have hlo_lim : Tendsto (fun n : ℕ => hCap - (hCap - h0) * (1 - α / 2) ^ n) atTop (nhds hCap) := by
    simpa using tendsto_const_nhds.sub (hpow.const_mul (hCap - h0))
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le hlo_lim tendsto_const_nhds
    (smoothDampedBgHbarTraj_lower h0c hα0 hα1 hbg)
    (fun n => le_of_lt (smoothDampedBgHbarTraj_lt_hCap h0c hα0 hα1 n))

private lemma smoothDampedBgHbarTraj_clears_target {h0 α hCap c_tgt : ℝ} {bg : ℕ → ℝ}
    (h0c : h0 < c_tgt) (hch : c_tgt < hCap) (hα0 : 0 < α) (hα1 : α < 1)
    (hbg : ∀ t : ℕ, hCap ≤ bg t) :
    ∀ n : ℕ, mmLagClearStep h0 hCap c_tgt α ≤ n →
      c_tgt < smoothDampedBgHbarTraj h0 α hCap bg n := by
  intro n hn
  have h0h : h0 < hCap := lt_trans h0c hch
  have hbase_pos : 0 < 1 - α / 2 := by linarith
  have hbase_lt1 : 1 - α / 2 < 1 := by linarith
  have hneg_log_pos : 0 < -Real.log (1 - α / 2) := by
    have hlog_neg : Real.log (1 - α / 2) < 0 := Real.log_neg hbase_pos hbase_lt1
    linarith
  have hfl : Real.log ((hCap - h0) / (hCap - c_tgt)) / (-Real.log (1 - α / 2)) < (n : ℝ) := by
    have h1 : Real.log ((hCap - h0) / (hCap - c_tgt)) / (-Real.log (1 - α / 2)) <
        (mmLagClearStep h0 hCap c_tgt α : ℝ) := by
      unfold mmLagClearStep
      push_cast
      exact Nat.lt_floor_add_one _
    exact lt_of_lt_of_le h1 (by exact_mod_cast hn)
  have hmul : Real.log ((hCap - h0) / (hCap - c_tgt)) < (n : ℝ) * (-Real.log (1 - α / 2)) :=
    (div_lt_iff₀ hneg_log_pos).mp hfl
  have hlog_lt : (n : ℝ) * Real.log (1 - α / 2) < Real.log ((hCap - c_tgt) / (hCap - h0)) := by
    have hinv : Real.log ((hCap - c_tgt) / (hCap - h0)) =
        -Real.log ((hCap - h0) / (hCap - c_tgt)) := by
      rw [← Real.log_inv, inv_div]
    linarith
  have hexp_lt : (1 - α / 2) ^ n < (hCap - c_tgt) / (hCap - h0) := by
    have h1 := Real.exp_lt_exp.mpr hlog_lt
    rw [Real.exp_nat_mul, Real.exp_log hbase_pos,
      Real.exp_log (div_pos (by linarith) (by linarith))] at h1
    exact h1
  have hbound : c_tgt < hCap - (hCap - h0) * (1 - α / 2) ^ n := by
    have h2 : (hCap - h0) * (1 - α / 2) ^ n < hCap - c_tgt := by
      have := (lt_div_iff₀ (by linarith : 0 < hCap - h0)).mp hexp_lt
      linarith
    linarith
  exact lt_of_lt_of_le hbound (smoothDampedBgHbarTraj_lower h0h hα0 hα1 hbg n)

private lemma twoOscMotherEnergy_eval_local (g1 g2 : ℝ) (q : ℍ) :
    twoOscMotherEnergy g1 g2 q = -(1 / 2 : ℝ) * (g1 * q.re ^ 2 + g2 * q.imI ^ 2) := by
  unfold twoOscMotherEnergy
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (colVec (quatCoords q)) (colVec (quatCoords q))).1 (Matrix.diagonal ![g1, g2, 0, 0])
  rw [hm.2]
  have htr : Matrix.trace ((Matrix.diagonal ![g1, g2, 0, 0])ᵀ *
      (colVec (quatCoords q) * (colVec (quatCoords q))ᵀ)) =
      g1 * q.re ^ 2 + g2 * q.imI ^ 2 := by
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
      colVec, Matrix.of_apply, Fin.sum_univ_one, Fin.sum_univ_four, Matrix.diagonal_apply,
      quatCoords]
    simp
    ring
  rw [htr]
  ring

private lemma twoOscAmpQuat_common_mode_cancel (r1 r2 c1 c2 h τ : ℝ) :
    twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) τ = twoOscAmpQuat r1 r2 c1 c2 τ := by
  have he_pos : 0 < Real.exp (-(τ * h)) := Real.exp_pos _
  have hZ : twoOscAmpPartition r1 r2 (c1 - h) (c2 - h) τ =
      Real.exp (-(τ * h)) ^ 2 * twoOscAmpPartition r1 r2 c1 c2 τ := by
    unfold twoOscAmpPartition
    have h1 : Real.exp (2 * τ * (c1 - h)) = Real.exp (-(τ * h)) ^ 2 * Real.exp (2 * τ * c1) := by
      rw [← Real.exp_nat_mul, ← Real.exp_add]; congr 1; push_cast; ring
    have h2 : Real.exp (2 * τ * (c2 - h)) = Real.exp (-(τ * h)) ^ 2 * Real.exp (2 * τ * c2) := by
      rw [← Real.exp_nat_mul, ← Real.exp_add]; congr 1; push_cast; ring
    rw [h1, h2]; ring
  have hsq : Real.sqrt (twoOscAmpPartition r1 r2 (c1 - h) (c2 - h) τ) =
      Real.exp (-(τ * h)) * Real.sqrt (twoOscAmpPartition r1 r2 c1 c2 τ) := by
    rw [hZ, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (le_of_lt he_pos)]
  have he1 : Real.exp (τ * (c1 - h)) = Real.exp (-(τ * h)) * Real.exp (τ * c1) := by
    rw [← Real.exp_add]; congr 1; ring
  have he2 : Real.exp (τ * (c2 - h)) = Real.exp (-(τ * h)) * Real.exp (τ * c2) := by
    rw [← Real.exp_add]; congr 1; ring
  ext
  · simp only [twoOscAmpQuat, twoOscAmp1, hsq, he1]
    rw [show r1 * (Real.exp (-(τ * h)) * Real.exp (τ * c1)) =
      Real.exp (-(τ * h)) * (r1 * Real.exp (τ * c1)) by ring]
    exact mul_div_mul_left _ _ he_pos.ne'
  · simp only [twoOscAmpQuat, twoOscAmp2, hsq, he2]
    rw [show r2 * (Real.exp (-(τ * h)) * Real.exp (τ * c2)) =
      Real.exp (-(τ * h)) * (r2 * Real.exp (τ * c2)) by ring]
    exact mul_div_mul_left _ _ he_pos.ne'
  · rfl
  · rfl

private lemma loheRHS_neg_drive_local {q d : ℍ} (hq : ‖q‖ = 1) :
    loheRHS q (-d) = d - (inner ℝ d q) • q := by
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [loheRHS_eq_neg_tangentProj hqq]
  unfold tangentProj
  rw [inner_neg_left, neg_smul, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg]

private lemma twoOscAmpQuat_all_g_ode (g : ℝ) :
    let q := twoOscAmpQuat 1 1 g 0
    q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
    (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
    (∀ τ : ℝ, ‖q τ‖ = 1) ∧
    (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g, 0, 0, 0] (q τ))) τ) ∧
    (∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy g 0 (q s))
      (-(‖loheRHS (q τ) (-diagDriveQuat ![g, 0, 0, 0] (q τ))‖ ^ 2)) τ) ∧
    (g ≠ 0 → ∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g, 0, 0, 0] (q τ))‖ ^ 2) < 0) ∧
    HasDerivAt (fun s => (q s).re) (g / (2 * Real.sqrt 2)) 0 := by
  dsimp only
  have hq0_eq : twoOscAmpQuat 1 1 g 0 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ := by
    ext <;> simp [twoOscAmpQuat, twoOscAmp1, twoOscAmp2, twoOscAmpPartition] <;> norm_num
  have hre0_deriv : ∀ (q_fn : ℝ → ℍ),
      q_fn 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ →
      ‖q_fn 0‖ = 1 →
      HasDerivAt q_fn (loheRHS (q_fn 0) (-diagDriveQuat ![g, 0, 0, 0] (q_fn 0))) 0 →
      HasDerivAt (fun s => (q_fn s).re) (g / (2 * Real.sqrt 2)) 0 := by
    intro q_fn h0 hn hd
    have hinner := HasDerivAt.inner ℝ hd (hasDerivAt_const (0 : ℝ) (1 : ℍ))
    have hfun : (fun s => inner ℝ (q_fn s) (1 : ℍ)) = fun s => (q_fn s).re := by
      funext s; simp [Quaternion.inner_def]
    rw [hfun] at hinner
    convert hinner using 1
    rw [loheRHS_neg_drive_local hn, h0]
    simp [diagDriveQuat, Quaternion.inner_def]
    have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have hsq2_ne : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsq2_ne]
    rw [hsq2]
    ring
  rcases lt_trichotomy 0 g with hg_pos | hg_zero | hg_neg
  · have hw := resting_ring_wta_fidelity_and_ratio_upset_elimination.1.1 1 1 g 0 1
      one_pos one_pos hg_pos one_pos
    have hnorm := hw.2.2.1
    have hode := hw.2.2.2.1
    have henergy : ∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy g 0 (twoOscAmpQuat 1 1 g 0 s))
        (-(‖loheRHS (twoOscAmpQuat 1 1 g 0 τ)
          (-diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ))‖ ^ 2)) τ := fun τ => by
      have he := hw.2.2.2.2.2.1 τ
      rw [he.2.1] at he
      exact he.1
    have hstrict : g ≠ 0 → ∀ τ : ℝ,
        -(‖loheRHS (twoOscAmpQuat 1 1 g 0 τ)
          (-diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ))‖ ^ 2) < 0 := fun _ τ => by
      have he := hw.2.2.2.2.2.1 τ
      rw [← he.2.1]; exact he.2.2
    exact ⟨hq0_eq, hw.2.1, hnorm, hode, henergy, hstrict,
      hre0_deriv _ hq0_eq (hnorm 0) (hode 0)⟩
  · subst hg_zero
    have hconst : twoOscAmpQuat 1 1 0 0 = fun _ => ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ := by
      funext τ; ext <;> simp [twoOscAmpQuat, twoOscAmp1, twoOscAmp2, twoOscAmpPartition] <;> norm_num
    have hnorm : ∀ τ : ℝ, ‖twoOscAmpQuat 1 1 0 0 τ‖ = 1 := fun τ => by
      have hsq : ‖twoOscAmpQuat 1 1 0 0 τ‖ ^ 2 = 1 := by
        rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def, hconst]
        simp
        rw [← sq, inv_pow, Real.sq_sqrt (by norm_num)]
        norm_num
      nlinarith [norm_nonneg (twoOscAmpQuat 1 1 0 0 τ)]
    have hrhs0 : ∀ τ : ℝ,
        loheRHS (twoOscAmpQuat 1 1 0 0 τ)
          (-diagDriveQuat ![0, 0, 0, 0] (twoOscAmpQuat 1 1 0 0 τ)) = 0 := fun τ => by
      have hdrv : diagDriveQuat ![0, 0, 0, 0] (twoOscAmpQuat 1 1 0 0 τ) = 0 := by
        ext <;> simp [diagDriveQuat]
      rw [hdrv, loheRHS_neg_drive_local (hnorm τ)]
      simp
    have hode : ∀ τ : ℝ, HasDerivAt (twoOscAmpQuat 1 1 0 0)
        (loheRHS (twoOscAmpQuat 1 1 0 0 τ)
          (-diagDriveQuat ![0, 0, 0, 0] (twoOscAmpQuat 1 1 0 0 τ))) τ := fun τ => by
      rw [hrhs0 τ, hconst]; exact hasDerivAt_const τ _
    have henergy : ∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy 0 0 (twoOscAmpQuat 1 1 0 0 s))
        (-(‖loheRHS (twoOscAmpQuat 1 1 0 0 τ)
          (-diagDriveQuat ![0, 0, 0, 0] (twoOscAmpQuat 1 1 0 0 τ))‖ ^ 2)) τ := fun τ => by
      rw [hrhs0 τ]; simp only [norm_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, neg_zero]
      have hfun : (fun s => twoOscMotherEnergy 0 0 (twoOscAmpQuat 1 1 0 0 s)) = fun _ => 0 := by
        funext s; rw [twoOscMotherEnergy_eval_local]; ring
      rw [hfun]; exact hasDerivAt_const τ 0
    exact ⟨hq0_eq, fun _ => ⟨rfl, rfl⟩, hnorm, hode, henergy, fun h => absurd rfl h,
      hre0_deriv _ hq0_eq (hnorm 0) (hode 0)⟩
  · have hng : 0 < -g := by linarith
    have hw := resting_ring_wta_fidelity_and_ratio_upset_elimination.1.1 1 1 (-g) 0 1
      one_pos one_pos hng one_pos
    have hflip : ∀ τ : ℝ, twoOscAmpQuat 1 1 g 0 τ = twoOscAmpQuat 1 1 (-g) 0 (-τ) := fun τ => by
      have hZ : twoOscAmpPartition 1 1 g 0 τ = twoOscAmpPartition 1 1 (-g) 0 (-τ) := by
        unfold twoOscAmpPartition
        rw [show 2 * τ * g = 2 * (-τ) * (-g) by ring, show 2 * τ * 0 = 2 * (-τ) * 0 by ring]
      ext
      · simp only [twoOscAmpQuat, twoOscAmp1, hZ]
        rw [show τ * g = (-τ) * (-g) by ring]
      · simp only [twoOscAmpQuat, twoOscAmp2, hZ]
        rw [show τ * 0 = (-τ) * 0 by ring]
      · rfl
      · rfl
    have hnorm : ∀ τ : ℝ, ‖twoOscAmpQuat 1 1 g 0 τ‖ = 1 := fun τ => by
      rw [hflip τ]; exact hw.2.2.1 (-τ)
    have hrhs_neg : ∀ τ : ℝ,
        loheRHS (twoOscAmpQuat 1 1 g 0 τ) (-diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ)) =
        -(loheRHS (twoOscAmpQuat 1 1 (-g) 0 (-τ))
          (-diagDriveQuat ![-g, 0, 0, 0] (twoOscAmpQuat 1 1 (-g) 0 (-τ)))) := fun τ => by
      rw [loheRHS_neg_drive_local (hnorm τ), loheRHS_neg_drive_local (hw.2.2.1 (-τ)), ← hflip τ]
      have hd : diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ) =
          -diagDriveQuat ![-g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ) := by
        ext <;> simp [diagDriveQuat]
      rw [hd, inner_neg_left, neg_smul, neg_sub]
      abel
    have hode : ∀ τ : ℝ, HasDerivAt (twoOscAmpQuat 1 1 g 0)
        (loheRHS (twoOscAmpQuat 1 1 g 0 τ)
          (-diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ))) τ := fun τ => by
      have hfun : twoOscAmpQuat 1 1 g 0 = fun s => twoOscAmpQuat 1 1 (-g) 0 (-s) := funext hflip
      rw [hfun]
      have hcomp := (hw.2.2.2.1 (-τ)).scomp τ (hasDerivAt_neg τ)
      convert hcomp using 1
      dsimp only
      rw [neg_one_smul, ← hrhs_neg τ, hflip τ]
    have henergy : ∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy g 0 (twoOscAmpQuat 1 1 g 0 s))
        (-(‖loheRHS (twoOscAmpQuat 1 1 g 0 τ)
          (-diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ))‖ ^ 2)) τ := fun τ => by
      have hfun : (fun s => twoOscMotherEnergy g 0 (twoOscAmpQuat 1 1 g 0 s)) =
          fun s => -(twoOscMotherEnergy (-g) 0 (twoOscAmpQuat 1 1 (-g) 0 (-s))) := by
        funext s
        rw [hflip s, twoOscMotherEnergy_eval_local, twoOscMotherEnergy_eval_local]
        ring
      rw [hfun]
      have he := hw.2.2.2.2.2.1 (-τ)
      have hcomp := ((he.1).comp τ (hasDerivAt_neg τ)).neg
      convert hcomp using 1
      rw [he.2.1, hrhs_neg τ, norm_neg]
      ring
    have hstrict : g ≠ 0 → ∀ τ : ℝ,
        -(‖loheRHS (twoOscAmpQuat 1 1 g 0 τ)
          (-diagDriveQuat ![g, 0, 0, 0] (twoOscAmpQuat 1 1 g 0 τ))‖ ^ 2) < 0 := fun _ τ => by
      rw [hrhs_neg τ, norm_neg]
      have he := hw.2.2.2.2.2.1 (-τ)
      rw [← he.2.1]; exact he.2.2
    exact ⟨hq0_eq, fun _ => ⟨rfl, rfl⟩, hnorm, hode, henergy, hstrict,
      hre0_deriv _ hq0_eq (hnorm 0) (hode 0)⟩

private lemma twoOscAmpQuat_phase_flip {c h τ : ℝ} (hτ : 0 < τ) :
    let q := twoOscAmpQuat 1 1 (c - h) 0
    ((q τ).imI ^ 2 < (q τ).re ^ 2 ↔ h < c) ∧
    ((q τ).re ^ 2 = (q τ).imI ^ 2 ↔ h = c) ∧
    ((q τ).re ^ 2 < (q τ).imI ^ 2 ↔ c < h) := by
  dsimp only
  have hZpos : 0 < twoOscAmpPartition 1 1 (c - h) 0 τ := by
    unfold twoOscAmpPartition; positivity
  have hre : (twoOscAmpQuat 1 1 (c - h) 0 τ).re ^ 2 =
      Real.exp (2 * τ * (c - h)) / twoOscAmpPartition 1 1 (c - h) 0 τ := by
    simp only [twoOscAmpQuat, twoOscAmp1, div_pow, one_mul, Real.sq_sqrt (le_of_lt hZpos),
      ← Real.exp_nat_mul]
    congr 2; push_cast; ring
  have him : (twoOscAmpQuat 1 1 (c - h) 0 τ).imI ^ 2 =
      1 / twoOscAmpPartition 1 1 (c - h) 0 τ := by
    simp only [twoOscAmpQuat, twoOscAmp2, div_pow, mul_zero, Real.exp_zero, mul_one,
      Real.sq_sqrt (le_of_lt hZpos), one_pow]
  refine ⟨?_, ?_, ?_⟩
  · rw [hre, him, div_lt_div_iff_of_pos_right hZpos, Real.one_lt_exp_iff]
    constructor <;> intro h1 <;> nlinarith
  · rw [hre, him, div_left_inj' hZpos.ne', Real.exp_eq_one_iff]
    constructor <;> intro h1 <;> nlinarith
  · rw [hre, him, div_lt_div_iff_of_pos_right hZpos, Real.exp_lt_one_iff]
    constructor <;> intro h1 <;> nlinarith

private lemma thm2_partA :
    (∀ (h0 α bg : ℝ),
      linearEmaBgHbarTraj h0 α bg 0 = h0 ∧
      (∀ n : ℕ, linearEmaBgHbarTraj h0 α bg (n + 1) =
        linearEmaBgHbarStep (linearEmaBgHbarTraj h0 α bg n) α bg)) ∧
    (∀ (h α bg hCap : ℝ), h < hCap → h < bg →
      0 < headroomFactor h bg hCap ∧ headroomFactor h bg hCap < 1 ∧
      smoothDampedBgHbarStep h α bg hCap - h =
        headroomFactor h bg hCap * (linearEmaBgHbarStep h α bg - h) ∧
      (0 < α →
        0 < smoothDampedBgHbarStep h α bg hCap - h ∧
        smoothDampedBgHbarStep h α bg hCap < linearEmaBgHbarStep h α bg)) ∧
    (∀ (hCap Δ : ℝ), 0 < Δ →
      Tendsto (fun h : ℝ => headroomFactor h (h + Δ) hCap)
        (nhdsWithin hCap (Set.Iio hCap)) (nhds 0) ∧
      Tendsto (fun h : ℝ => Δ / ((hCap - h) + Δ))
        (nhdsWithin hCap (Set.Iio hCap)) (nhds 1)) ∧
    (∀ (h0 α hCap : ℝ) (n : ℕ), α < 1 →
      hCap - (hCap - h0) * (1 - α) ^ n = linearEmaBgHbarTraj h0 α hCap n ∧
      hCap - (hCap - h0) * (1 - α) ^ n = contHbarOsc h0 hCap (-Real.log (1 - α)) n) ∧
    (∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
      smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α) ^ n) ∧
    (∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ),
      h0 < hCap → 0 < α → α < 1 → (∀ t : ℕ, hCap ≤ bg t) →
      (∀ n : ℕ, hCap - (hCap - h0) * (1 - α / 2) ^ n ≤ smoothDampedBgHbarTraj h0 α hCap bg n ∧
        smoothDampedBgHbarTraj h0 α hCap bg n < hCap) ∧
      Tendsto (smoothDampedBgHbarTraj h0 α hCap bg) atTop (nhds hCap) ∧
      (∀ c_tgt : ℝ, h0 < c_tgt → c_tgt < hCap →
        ∀ n : ℕ, mmLagClearStep h0 hCap c_tgt α ≤ n →
          c_tgt < smoothDampedBgHbarTraj h0 α hCap bg n)) ∧
    (∀ (h0 α hCap bg : ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → hCap < bg → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n ∧
      smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < linearEmaBgHbarTraj h0 α bg n ∧
      (∀ h_sep : ℝ,
        hCap - (hCap - h0) * (1 - α) ^ n ≤ h_sep →
        smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < h_sep)) ∧
    (headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 ∧
     smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 ∧
     smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 ∧
     (1619 / 2000 : ℝ) < 83 / 100 ∧
     (83 / 100 : ℝ) < 419 / 500 ∧
     linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500 ∧
     (17 / 20 : ℝ) - (17 / 20 - 4 / 5) * (1 - 1 / 10) ^ 4 < 41 / 50 ∧
     (41 / 50 : ℝ) < 17 / 20 - (17 / 20 - 4 / 5) * (1 - 1 / 10) ^ 5 ∧
     (∀ n : ℕ, 10 ≤ n →
       41 / 50 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n ∧
       smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n < 17 / 20) ∧
     83 / 100 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 18 ∧
     contHbarOsc (4 / 5) (17 / 20) (1 / 10) 2 < 41 / 50) := by
  have hema : ∀ (h0 α bg : ℝ),
      linearEmaBgHbarTraj h0 α bg 0 = h0 ∧
      (∀ n : ℕ, linearEmaBgHbarTraj h0 α bg (n + 1) =
        linearEmaBgHbarStep (linearEmaBgHbarTraj h0 α bg n) α bg) := fun h0 α bg => by
    refine ⟨by unfold linearEmaBgHbarTraj; simp, fun n => ?_⟩
    unfold linearEmaBgHbarTraj linearEmaBgHbarStep
    rw [pow_succ]; ring
  have hatt : ∀ (h α bg hCap : ℝ), h < hCap → h < bg →
      0 < headroomFactor h bg hCap ∧ headroomFactor h bg hCap < 1 ∧
      smoothDampedBgHbarStep h α bg hCap - h =
        headroomFactor h bg hCap * (linearEmaBgHbarStep h α bg - h) ∧
      (0 < α →
        0 < smoothDampedBgHbarStep h α bg hCap - h ∧
        smoothDampedBgHbarStep h α bg hCap < linearEmaBgHbarStep h α bg) := by
    intro h α bg hCap hhc hhb
    have hden : 0 < (hCap - h) + (bg - h) := by linarith
    have hf_pos : 0 < headroomFactor h bg hCap := div_pos (by linarith) hden
    have hf_lt1 : headroomFactor h bg hCap < 1 := (div_lt_one hden).mpr (by linarith)
    have hstep : smoothDampedBgHbarStep h α bg hCap - h =
        headroomFactor h bg hCap * (linearEmaBgHbarStep h α bg - h) := by
      unfold smoothDampedBgHbarStep headroomFactor linearEmaBgHbarStep
      rw [max_eq_right (by linarith : (0 : ℝ) ≤ bg - h),
        max_eq_left (by linarith : h - bg ≤ 0)]
      ring
    refine ⟨hf_pos, hf_lt1, hstep, fun hα => ?_⟩
    have hl_pos : 0 < linearEmaBgHbarStep h α bg - h := by
      unfold linearEmaBgHbarStep; nlinarith
    have h1 : 0 < smoothDampedBgHbarStep h α bg hCap - h := by
      rw [hstep]; exact mul_pos hf_pos hl_pos
    have h2 : smoothDampedBgHbarStep h α bg hCap - h < linearEmaBgHbarStep h α bg - h := by
      rw [hstep]
      nlinarith
    exact ⟨h1, by linarith⟩
  have hceil : ∀ (hCap Δ : ℝ), 0 < Δ →
      Tendsto (fun h : ℝ => headroomFactor h (h + Δ) hCap)
        (nhdsWithin hCap (Set.Iio hCap)) (nhds 0) ∧
      Tendsto (fun h : ℝ => Δ / ((hCap - h) + Δ))
        (nhdsWithin hCap (Set.Iio hCap)) (nhds 1) := by
    intro hCap Δ hΔ
    refine ⟨?_, ?_⟩
    · have hfun : (fun h : ℝ => headroomFactor h (h + Δ) hCap) =
          fun h : ℝ => (hCap - h) / ((hCap - h) + Δ) := by
        funext h; unfold headroomFactor; ring_nf
      rw [hfun]
      have hcont : ContinuousAt (fun h : ℝ => (hCap - h) / ((hCap - h) + Δ)) hCap := by
        refine ContinuousAt.div ?_ ?_ (by simpa using hΔ.ne')
        · exact continuousAt_const.sub continuousAt_id
        · exact (continuousAt_const.sub continuousAt_id).add continuousAt_const
      exact tendsto_nhdsWithin_of_tendsto_nhds (by simpa using hcont.tendsto)
    · have hcont : ContinuousAt (fun h : ℝ => Δ / ((hCap - h) + Δ)) hCap :=
        continuousAt_const.div ((continuousAt_const.sub continuousAt_id).add continuousAt_const)
          (by simpa using hΔ.ne')
      have hval : Δ / ((hCap - hCap) + Δ) = 1 := by rw [sub_self, zero_add, div_self hΔ.ne']
      have ht := hcont.tendsto
      rw [hval] at ht
      exact tendsto_nhdsWithin_of_tendsto_nhds ht
  have hlow : ∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ),
      h0 < hCap → 0 < α → α < 1 → (∀ t : ℕ, hCap ≤ bg t) →
      (∀ n : ℕ, hCap - (hCap - h0) * (1 - α / 2) ^ n ≤ smoothDampedBgHbarTraj h0 α hCap bg n ∧
        smoothDampedBgHbarTraj h0 α hCap bg n < hCap) ∧
      Tendsto (smoothDampedBgHbarTraj h0 α hCap bg) atTop (nhds hCap) ∧
      (∀ c_tgt : ℝ, h0 < c_tgt → c_tgt < hCap →
        ∀ n : ℕ, mmLagClearStep h0 hCap c_tgt α ≤ n →
          c_tgt < smoothDampedBgHbarTraj h0 α hCap bg n) := by
    intro h0 α hCap bg h0c hα0 hα1 hbg
    exact ⟨fun n => ⟨smoothDampedBgHbarTraj_lower h0c hα0 hα1 hbg n,
        smoothDampedBgHbarTraj_lt_hCap h0c hα0 hα1 n⟩,
      smoothDampedBgHbarTraj_tendsto_hCap h0c hα0 hα1 hbg,
      fun _ h0t hth n hn => smoothDampedBgHbarTraj_clears_target h0t hth hα0 hα1 hbg n hn⟩
  have hsep : ∀ (h0 α hCap bg : ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → hCap < bg → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n ∧
      smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < linearEmaBgHbarTraj h0 α bg n ∧
      (∀ h_sep : ℝ,
        hCap - (hCap - h0) * (1 - α) ^ n ≤ h_sep →
        smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < h_sep) := by
    intro h0 α hCap bg n h0c hα0 hα1 hcb hn
    have hpow_lt1 : (1 - α) ^ n < 1 := by
      have h1a0 : 0 ≤ 1 - α := by linarith
      have h1a1 : 1 - α < 1 := by linarith
      calc (1 - α) ^ n ≤ (1 - α) ^ 1 := pow_le_pow_of_le_one h1a0 (le_of_lt h1a1) hn
        _ < 1 := by simpa using h1a1
    have hdiff : linearEmaBgHbarTraj h0 α bg n - (hCap - (hCap - h0) * (1 - α) ^ n) =
        (bg - hCap) * (1 - (1 - α) ^ n) := by
      unfold linearEmaBgHbarTraj; ring
    have hlt : hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n := by
      have hpos : 0 < (bg - hCap) * (1 - (1 - α) ^ n) := mul_pos (by linarith) (by linarith)
      linarith
    have henv := smoothDampedBgHbarTraj_envelope (bg := fun _ => bg) h0c hα0 hα1 n hn
    exact ⟨hlt, lt_trans henv hlt, fun _ hlo => lt_of_lt_of_le henv hlo⟩
  have hproxy :
      headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 ∧
      smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 ∧
      smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 ∧
      (1619 / 2000 : ℝ) < 83 / 100 ∧
      (83 / 100 : ℝ) < 419 / 500 ∧
      linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500 ∧
      (17 / 20 : ℝ) - (17 / 20 - 4 / 5) * (1 - 1 / 10) ^ 4 < 41 / 50 ∧
      (41 / 50 : ℝ) < 17 / 20 - (17 / 20 - 4 / 5) * (1 - 1 / 10) ^ 5 ∧
      (∀ n : ℕ, 10 ≤ n →
        41 / 50 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n ∧
        smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n < 17 / 20) ∧
      83 / 100 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 18 ∧
      contHbarOsc (4 / 5) (17 / 20) (1 / 10) 2 < 41 / 50 := by
    have hf : headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 := by
      unfold headroomFactor; norm_num
    have h1 : smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 := by
      simp only [smoothDampedBgHbarTraj, smoothDampedBgHbarStep]; norm_num
    have h2 : smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 := by
      have h := smoothDampedBgHbarTraj_envelope (h0 := 4 / 5) (α := 1 / 10) (hCap := 17 / 20)
        (bg := fun _ => 1) (by norm_num) (by norm_num) (by norm_num) 2 (by omega)
      norm_num at h
      exact h
    have hema2 : linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500 := by
      unfold linearEmaBgHbarTraj; norm_num
    have hge10 : ∀ n : ℕ, 10 ≤ n →
        41 / 50 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n ∧
        smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n < 17 / 20 := by
      intro n hn
      have hl := smoothDampedBgHbarTraj_lower (h0 := 4 / 5) (α := 1 / 10) (hCap := 17 / 20)
        (bg := fun _ => 1) (by norm_num) (by norm_num) (by norm_num) (fun _ => by norm_num) n
      have hu := smoothDampedBgHbarTraj_lt_hCap (h0 := 4 / 5) (α := 1 / 10) (hCap := 17 / 20)
        (bg := fun _ => 1) (by norm_num) (by norm_num) (by norm_num) n
      have hpow : ((19 / 20 : ℝ) ^ n) ≤ (19 / 20 : ℝ) ^ 10 :=
        pow_le_pow_of_le_one (by norm_num) (by norm_num) hn
      have h10 : (19 / 20 : ℝ) ^ 10 < 3 / 5 := by norm_num
      have hbase : (1 - (1 / 10 : ℝ) / 2) = 19 / 20 := by norm_num
      rw [hbase] at hl
      exact ⟨by linarith, hu⟩
    have h18 : 83 / 100 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 18 := by
      have hl := smoothDampedBgHbarTraj_lower (h0 := 4 / 5) (α := 1 / 10) (hCap := 17 / 20)
        (bg := fun _ => 1) (by norm_num) (by norm_num) (by norm_num) (fun _ => by norm_num) 18
      have hnum : (83 / 100 : ℝ) < 17 / 20 - (17 / 20 - 4 / 5) * (1 - (1 / 10) / 2) ^ 18 := by
        norm_num
      linarith [hnum]
    have hosc2 : contHbarOsc (4 / 5) (17 / 20) (1 / 10) 2 < 41 / 50 := by
      unfold contHbarOsc
      have hexp : (4 / 5 : ℝ) ≤ Real.exp (-(1 / 10) * 2) := by
        have h := Real.add_one_le_exp (-(1 / 10 : ℝ) * 2)
        linarith
      linarith
    exact ⟨hf, h1, h2, by norm_num, by norm_num, hema2, by norm_num, by norm_num,
      hge10, h18, hosc2⟩
  exact ⟨hema, hatt, hceil,
    fun h0 α hCap n hα1 => envelope_eq_matched_cure h0 α hCap hα1 n,
    fun _ _ _ _ n h0c hα0 hα1 hn => smoothDampedBgHbarTraj_envelope h0c hα0 hα1 n hn,
    hlow, hsep, hproxy⟩

private lemma thm2_partB :
    (∀ (hFloor hCap c : ℝ), hFloor < hCap → 0 < c →
      (∀ bg : ℝ, hFloor ≤ saturatingBoundedTarget hFloor hCap bg c ∧
        saturatingBoundedTarget hFloor hCap bg c < hCap) ∧
      (∀ bg1 bg2 : ℝ, hFloor ≤ bg1 → bg1 < bg2 →
        saturatingBoundedTarget hFloor hCap bg1 c < saturatingBoundedTarget hFloor hCap bg2 c) ∧
      Tendsto (fun bg : ℝ => saturatingBoundedTarget hFloor hCap bg c) atTop (nhds hCap)) ∧
    (∀ (h0 hTgt hCap κ : ℝ), 0 < κ → h0 < hTgt → hTgt ≤ hCap →
      contHbarOsc h0 hTgt κ 0 = h0 ∧
      (∀ t : ℝ, HasDerivAt (contHbarOsc h0 hTgt κ)
        (κ * (hTgt - contHbarOsc h0 hTgt κ t)) t) ∧
      (∀ t : ℝ, 0 ≤ t →
        h0 ≤ contHbarOsc h0 hTgt κ t ∧
        contHbarOsc h0 hTgt κ t < hTgt ∧
        contHbarOsc h0 hTgt κ t < hCap) ∧
      StrictMono (contHbarOsc h0 hTgt κ) ∧
      Tendsto (contHbarOsc h0 hTgt κ) atTop (nhds hTgt) ∧
      (∀ h_sep : ℝ, h0 < h_sep → h_sep < hTgt →
        let t_cross := hbarCrossTime h0 hTgt h_sep κ
        0 < t_cross ∧
        contHbarOsc h0 hTgt κ t_cross = h_sep ∧
        (∀ t : ℝ, t < t_cross → contHbarOsc h0 hTgt κ t < h_sep) ∧
        (∀ t : ℝ, t_cross < t →
          h_sep < contHbarOsc h0 hTgt κ t ∧
          contHbarOsc h0 hTgt κ t < hTgt ∧
          contHbarOsc h0 hTgt κ t < hCap))) ∧
    (∀ (h bg hCap κ : ℝ), 0 < κ → h < hCap → hCap < bg →
      0 < velHeadroomMM h bg hCap κ ∧
      velHeadroomMM h bg hCap κ < velBoundedTarget h hCap κ ∧
      velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ = 1 + (hCap - h) / (bg - h) ∧
      1 < velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ ∧
      velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ < 2) ∧
    (∀ (h hCap κ : ℝ), 0 < κ → h < hCap →
      Tendsto (fun bg : ℝ => velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ)
        (nhdsWithin hCap (Set.Ioi hCap)) (nhds 2)) ∧
    (∀ (hTgt bg hCap κ : ℝ), 0 < κ → hTgt < hCap → hCap < bg →
      κ * (hTgt - hTgt) = 0 ∧ 0 < velHeadroomMM hTgt bg hCap κ) := by
  have htgt : ∀ (hFloor hCap c : ℝ), hFloor < hCap → 0 < c →
      (∀ bg : ℝ, hFloor ≤ saturatingBoundedTarget hFloor hCap bg c ∧
        saturatingBoundedTarget hFloor hCap bg c < hCap) ∧
      (∀ bg1 bg2 : ℝ, hFloor ≤ bg1 → bg1 < bg2 →
        saturatingBoundedTarget hFloor hCap bg1 c < saturatingBoundedTarget hFloor hCap bg2 c) ∧
      Tendsto (fun bg : ℝ => saturatingBoundedTarget hFloor hCap bg c) atTop (nhds hCap) := by
    intro hFloor hCap c hfc hc
    refine ⟨fun bg => ?_, fun bg1 bg2 h1 h12 => ?_, ?_⟩
    · unfold saturatingBoundedTarget
      set u := max (bg - hFloor) 0
      have hu : 0 ≤ u := le_max_right _ _
      have hden : 0 < u + c := by linarith
      have hlo : 0 ≤ u / (u + c) := div_nonneg hu (le_of_lt hden)
      have hhi : u / (u + c) < 1 := (div_lt_one hden).mpr (by linarith)
      have hmul1 : 0 ≤ (hCap - hFloor) * (u / (u + c)) := mul_nonneg (by linarith) hlo
      have hmul2 : (hCap - hFloor) * (u / (u + c)) < (hCap - hFloor) * 1 :=
        mul_lt_mul_of_pos_left hhi (by linarith)
      exact ⟨by linarith, by linarith⟩
    · unfold saturatingBoundedTarget
      rw [max_eq_left (by linarith : (0 : ℝ) ≤ bg1 - hFloor),
        max_eq_left (by linarith : (0 : ℝ) ≤ bg2 - hFloor)]
      have hd1 : 0 < (bg1 - hFloor) + c := by linarith
      have hd2 : 0 < (bg2 - hFloor) + c := by linarith
      have hfrac : (bg1 - hFloor) / ((bg1 - hFloor) + c) <
          (bg2 - hFloor) / ((bg2 - hFloor) + c) := by
        rw [div_lt_div_iff₀ hd1 hd2]; nlinarith
      nlinarith [mul_lt_mul_of_pos_left hfrac (by linarith : 0 < hCap - hFloor)]
    · have hev : (fun bg : ℝ => saturatingBoundedTarget hFloor hCap bg c) =ᶠ[atTop]
          fun bg : ℝ => hCap - (hCap - hFloor) * (c / ((bg - hFloor) + c)) := by
        filter_upwards [Filter.eventually_ge_atTop hFloor] with bg hbg
        unfold saturatingBoundedTarget
        rw [max_eq_left (by linarith : (0 : ℝ) ≤ bg - hFloor)]
        have hden : (bg - hFloor) + c ≠ 0 := by linarith
        field_simp [hden]
        ring
      have hden_top : Tendsto (fun bg : ℝ => (bg - hFloor) + c) atTop atTop :=
        (tendsto_id.atTop_add tendsto_const_nhds).atTop_add tendsto_const_nhds
      have hinv : Tendsto (fun bg : ℝ => c / ((bg - hFloor) + c)) atTop (nhds 0) :=
        tendsto_const_nhds.div_atTop hden_top
      have hlim : Tendsto (fun bg : ℝ => hCap - (hCap - hFloor) * (c / ((bg - hFloor) + c)))
          atTop (nhds hCap) := by
        simpa using tendsto_const_nhds.sub (hinv.const_mul (hCap - hFloor))
      exact hlim.congr' hev.symm
  have hosc : ∀ (h0 hTgt hCap κ : ℝ), 0 < κ → h0 < hTgt → hTgt ≤ hCap →
      contHbarOsc h0 hTgt κ 0 = h0 ∧
      (∀ t : ℝ, HasDerivAt (contHbarOsc h0 hTgt κ)
        (κ * (hTgt - contHbarOsc h0 hTgt κ t)) t) ∧
      (∀ t : ℝ, 0 ≤ t →
        h0 ≤ contHbarOsc h0 hTgt κ t ∧
        contHbarOsc h0 hTgt κ t < hTgt ∧
        contHbarOsc h0 hTgt κ t < hCap) ∧
      StrictMono (contHbarOsc h0 hTgt κ) ∧
      Tendsto (contHbarOsc h0 hTgt κ) atTop (nhds hTgt) ∧
      (∀ h_sep : ℝ, h0 < h_sep → h_sep < hTgt →
        let t_cross := hbarCrossTime h0 hTgt h_sep κ
        0 < t_cross ∧
        contHbarOsc h0 hTgt κ t_cross = h_sep ∧
        (∀ t : ℝ, t < t_cross → contHbarOsc h0 hTgt κ t < h_sep) ∧
        (∀ t : ℝ, t_cross < t →
          h_sep < contHbarOsc h0 hTgt κ t ∧
          contHbarOsc h0 hTgt κ t < hTgt ∧
          contHbarOsc h0 hTgt κ t < hCap)) := by
    intro h0 hTgt hCap κ hκ h0t htc
    have h0_eq : contHbarOsc h0 hTgt κ 0 = h0 := by unfold contHbarOsc; simp
    have hode : ∀ t : ℝ, HasDerivAt (contHbarOsc h0 hTgt κ)
        (κ * (hTgt - contHbarOsc h0 hTgt κ t)) t := fun t => by
      unfold contHbarOsc
      have hm : HasDerivAt (fun x : ℝ => -κ * x) (-κ) t := by
        simpa using (hasDerivAt_id t).const_mul (-κ)
      convert ((hm.exp).const_mul (h0 - hTgt)).const_add hTgt using 1
      ring
    have hlt_tgt : ∀ t : ℝ, contHbarOsc h0 hTgt κ t < hTgt := fun t => by
      unfold contHbarOsc
      have : (h0 - hTgt) * Real.exp (-κ * t) < 0 :=
        mul_neg_of_neg_of_pos (by linarith) (Real.exp_pos _)
      linarith
    have hmono : StrictMono (contHbarOsc h0 hTgt κ) := fun t1 t2 h12 => by
      unfold contHbarOsc
      have hexp : Real.exp (-κ * t2) < Real.exp (-κ * t1) :=
        Real.exp_lt_exp.mpr (by nlinarith)
      nlinarith
    have hbounds : ∀ t : ℝ, 0 ≤ t →
        h0 ≤ contHbarOsc h0 hTgt κ t ∧
        contHbarOsc h0 hTgt κ t < hTgt ∧
        contHbarOsc h0 hTgt κ t < hCap := fun t ht => by
      have hge : h0 ≤ contHbarOsc h0 hTgt κ t :=
        calc h0 = contHbarOsc h0 hTgt κ 0 := h0_eq.symm
          _ ≤ contHbarOsc h0 hTgt κ t := hmono.monotone ht
      exact ⟨hge, hlt_tgt t, lt_of_lt_of_le (hlt_tgt t) htc⟩
    have htend : Tendsto (contHbarOsc h0 hTgt κ) atTop (nhds hTgt) := by
      unfold contHbarOsc
      have hneg : Tendsto (fun t : ℝ => -κ * t) atTop atBot := by
        have h := Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop hκ)
        convert h using 1; funext t; simp [neg_mul]
      have hexp : Tendsto (fun t : ℝ => Real.exp (-κ * t)) atTop (nhds 0) :=
        Real.tendsto_exp_atBot.comp hneg
      simpa using tendsto_const_nhds.add (hexp.const_mul (h0 - hTgt))
    refine ⟨h0_eq, hode, hbounds, hmono, htend, fun h_sep h0s hst => ?_⟩
    dsimp only
    have hrat_gt1 : 1 < (hTgt - h0) / (hTgt - h_sep) :=
      (one_lt_div (by linarith)).mpr (by linarith)
    have htc_pos : 0 < hbarCrossTime h0 hTgt h_sep κ := by
      unfold hbarCrossTime
      exact mul_pos (one_div_pos.mpr hκ) (Real.log_pos hrat_gt1)
    have hcross : contHbarOsc h0 hTgt κ (hbarCrossTime h0 hTgt h_sep κ) = h_sep := by
      unfold contHbarOsc hbarCrossTime
      have harg : -κ * ((1 / κ) * Real.log ((hTgt - h0) / (hTgt - h_sep))) =
          -Real.log ((hTgt - h0) / (hTgt - h_sep)) := by
        field_simp [hκ.ne']
      rw [harg, Real.exp_neg, Real.exp_log (div_pos (by linarith) (by linarith)), inv_div]
      have hne : hTgt - h0 ≠ 0 := by linarith
      field_simp [hne]
      ring
    refine ⟨htc_pos, hcross, fun t ht => ?_, fun t ht => ?_⟩
    · rw [← hcross]; exact hmono ht
    · have hgt : h_sep < contHbarOsc h0 hTgt κ t := by rw [← hcross]; exact hmono ht
      exact ⟨hgt, hlt_tgt t, lt_of_lt_of_le (hlt_tgt t) htc⟩
  have hvel : ∀ (h bg hCap κ : ℝ), 0 < κ → h < hCap → hCap < bg →
      0 < velHeadroomMM h bg hCap κ ∧
      velHeadroomMM h bg hCap κ < velBoundedTarget h hCap κ ∧
      velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ = 1 + (hCap - h) / (bg - h) ∧
      1 < velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ ∧
      velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ < 2 := by
    intro h bg hCap κ hκ hhc hcb
    have hden : 0 < (hCap - h) + (bg - h) := by linarith
    have hvmm_pos : 0 < velHeadroomMM h bg hCap κ := by
      unfold velHeadroomMM
      exact div_pos (mul_pos (mul_pos hκ (by linarith)) (by linarith)) hden
    have hv_lt : velHeadroomMM h bg hCap κ < velBoundedTarget h hCap κ := by
      unfold velHeadroomMM velBoundedTarget
      rw [div_lt_iff₀ hden]
      have : 0 < κ * (hCap - h) ^ 2 := mul_pos hκ (sq_pos_of_pos (by linarith))
      nlinarith
    have hrat : velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ =
        1 + (hCap - h) / (bg - h) := by
      unfold velBoundedTarget velHeadroomMM
      have h1 : hCap - h ≠ 0 := by linarith
      have h2 : bg - h ≠ 0 := by linarith
      field_simp [hκ.ne', h1, h2, hden.ne']
      ring
    have hfrac_pos : 0 < (hCap - h) / (bg - h) := div_pos (by linarith) (by linarith)
    have hfrac_lt1 : (hCap - h) / (bg - h) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
    exact ⟨hvmm_pos, hv_lt, hrat, by rw [hrat]; linarith, by rw [hrat]; linarith⟩
  have hvel_lim : ∀ (h hCap κ : ℝ), 0 < κ → h < hCap →
      Tendsto (fun bg : ℝ => velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ)
        (nhdsWithin hCap (Set.Ioi hCap)) (nhds 2) := by
    intro h hCap κ hκ hhc
    have hev : (fun bg : ℝ => velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ) =ᶠ[nhdsWithin hCap (Set.Ioi hCap)]
        fun bg : ℝ => 1 + (hCap - h) / (bg - h) := by
      filter_upwards [self_mem_nhdsWithin] with bg hbg
      exact (hvel h bg hCap κ hκ hhc hbg).2.2.1
    have hcont : ContinuousAt (fun bg : ℝ => 1 + (hCap - h) / (bg - h)) hCap := by
      refine continuousAt_const.add (continuousAt_const.div ?_ (by linarith))
      exact continuousAt_id.sub continuousAt_const
    have hval : 1 + (hCap - h) / (hCap - h) = 2 := by
      rw [div_self (by linarith : hCap - h ≠ 0)]; norm_num
    have ht : Tendsto (fun bg : ℝ => 1 + (hCap - h) / (bg - h))
        (nhdsWithin hCap (Set.Ioi hCap)) (nhds 2) := by
      rw [← hval]
      exact tendsto_nhdsWithin_of_tendsto_nhds hcont.tendsto
    exact ht.congr' hev.symm
  have hvel_rev : ∀ (hTgt bg hCap κ : ℝ), 0 < κ → hTgt < hCap → hCap < bg →
      κ * (hTgt - hTgt) = 0 ∧ 0 < velHeadroomMM hTgt bg hCap κ := fun hTgt bg hCap κ hκ htc hcb =>
    ⟨by ring, (hvel hTgt bg hCap κ hκ htc hcb).1⟩
  exact ⟨htgt, hosc, hvel, hvel_lim, hvel_rev⟩

private lemma thm2_partC :
    (∀ (r1 r2 c1 c2 h τ : ℝ),
      twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) τ = twoOscAmpQuat r1 r2 c1 c2 τ) ∧
    (∀ (c h : ℝ),
      let q := twoOscAmpQuat 1 1 (c - h) 0
      q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
      (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy (c - h) 0 (q s))
        (-(‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      (c ≠ h → ∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖ ^ 2) < 0) ∧
      (h = c → ∀ τ : ℝ,
        q τ = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
        loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ)) = 0) ∧
      HasDerivAt (fun s => (q s).re) ((c - h) / (2 * Real.sqrt 2)) 0 ∧
      (∀ τ : ℝ, 0 < τ →
        ((q τ).imI ^ 2 < (q τ).re ^ 2 ↔ h < c) ∧
        ((q τ).re ^ 2 = (q τ).imI ^ 2 ↔ h = c) ∧
        ((q τ).re ^ 2 < (q τ).imI ^ 2 ↔ c < h))) ∧
    (∀ (h0 c_cluster h_sep hTgt c_true κ τ : ℝ),
      h0 < c_cluster → c_cluster < h_sep → h_sep < hTgt → hTgt < c_true →
      0 < κ → 0 < τ →
      let t_cross := hbarCrossTime h0 hTgt h_sep κ
      0 < t_cross ∧
      (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).re ^ 2 ∧
      (∀ t : ℝ,
        contHbarOsc h0 hTgt κ t < c_true ∧
        (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2) ∧
      (∀ t : ℝ, t_cross < t →
        let h_t := contHbarOsc h0 hTgt κ t
        c_cluster < h_t ∧ h_t < c_true ∧
        (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).imI ^ 2)) ∧
    (∀ (h0 α hCap c_cluster τ : ℝ) (bg : ℕ → ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n ≤ c_cluster → 0 < τ →
      let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
      h_mm < c_cluster ∧
      (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).re ^ 2) ∧
    (∀ (h0 hTgt c_cluster' hCap κ α τ : ℝ) (bg : ℕ → ℝ),
      h0 < hTgt → hTgt < c_cluster' → c_cluster' < hCap →
      0 < α → α < 1 → (∀ k : ℕ, hCap ≤ bg k) → 0 < τ →
      (∀ t : ℝ,
        contHbarOsc h0 hTgt κ t < c_cluster' ∧
        (twoOscAmpQuat 1 1 (c_cluster' - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster' - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2) ∧
      (∀ n : ℕ, mmLagClearStep h0 hCap c_cluster' α ≤ n →
        let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
        c_cluster' < h_mm ∧
        (twoOscAmpQuat 1 1 (c_cluster' - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster' - h_mm) 0 τ).imI ^ 2)) ∧
    (∀ (κ τ : ℝ) (bg : ℕ → ℝ), 0 < κ → 0 < τ →
      let hTgt_sat := saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)
      hTgt_sat = 21 / 25 ∧
      hbarCrossTime (4 / 5) hTgt_sat (83 / 100) κ = (1 / κ) * Real.log 4 ∧
      hbarCrossTime (4 / 5) hTgt_sat (83 / 100) 1 < 2 ∧
      (let h_mm2 := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) bg 2
       h_mm2 < 41 / 50 ∧
       (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).imI ^ 2 <
         (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).re ^ 2) ∧
      (∀ t : ℝ, (1 / κ) * Real.log 4 < t →
        let h_t := contHbarOsc (4 / 5) hTgt_sat κ t
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2) ∧
      (∀ n : ℕ, 10 ≤ n →
        let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).re ^ 2) ∧
      (∀ t : ℝ,
        contHbarOsc (4 / 5) hTgt_sat κ t < 169 / 200 ∧
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - contHbarOsc (4 / 5) hTgt_sat κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - contHbarOsc (4 / 5) hTgt_sat κ t) 0 τ).re ^ 2) ∧
      (∀ n : ℕ, 50 ≤ n →
        let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
        169 / 200 < h_mm ∧
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).imI ^ 2)) := by
  have hdiff : ∀ (c h : ℝ),
      let q := twoOscAmpQuat 1 1 (c - h) 0
      q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
      (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy (c - h) 0 (q s))
        (-(‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      (c ≠ h → ∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖ ^ 2) < 0) ∧
      (h = c → ∀ τ : ℝ,
        q τ = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
        loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ)) = 0) ∧
      HasDerivAt (fun s => (q s).re) ((c - h) / (2 * Real.sqrt 2)) 0 ∧
      (∀ τ : ℝ, 0 < τ →
        ((q τ).imI ^ 2 < (q τ).re ^ 2 ↔ h < c) ∧
        ((q τ).re ^ 2 = (q τ).imI ^ 2 ↔ h = c) ∧
        ((q τ).re ^ 2 < (q τ).imI ^ 2 ↔ c < h)) := by
    intro c h
    obtain ⟨h0, him, hnorm, hode, henergy, hstrict, hre0⟩ := twoOscAmpQuat_all_g_ode (c - h)
    refine ⟨h0, him, hnorm, hode, henergy, fun hne => hstrict (sub_ne_zero.mpr hne),
      fun heq τ => ?_, hre0, fun τ hτ => twoOscAmpQuat_phase_flip hτ⟩
    subst heq
    rw [sub_self]
    have hq_eq : twoOscAmpQuat 1 1 0 0 τ = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ := by
      ext <;> simp [twoOscAmpQuat, twoOscAmp1, twoOscAmp2, twoOscAmpPartition] <;> norm_num
    have hnorm0 : ‖twoOscAmpQuat 1 1 0 0 τ‖ = 1 := by
      simpa [sub_self] using hnorm τ
    have hdrv0 : diagDriveQuat ![0, 0, 0, 0] (twoOscAmpQuat 1 1 0 0 τ) = 0 := by
      ext <;> simp [diagDriveQuat]
    refine ⟨hq_eq, ?_⟩
    rw [hdrv0, loheRHS_neg_drive_local hnorm0]
    simp
  have hwin : ∀ (h0 c_cluster h_sep hTgt c_true κ τ : ℝ),
      h0 < c_cluster → c_cluster < h_sep → h_sep < hTgt → hTgt < c_true →
      0 < κ → 0 < τ →
      let t_cross := hbarCrossTime h0 hTgt h_sep κ
      0 < t_cross ∧
      (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).re ^ 2 ∧
      (∀ t : ℝ,
        contHbarOsc h0 hTgt κ t < c_true ∧
        (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2) ∧
      (∀ t : ℝ, t_cross < t →
        let h_t := contHbarOsc h0 hTgt κ t
        c_cluster < h_t ∧ h_t < c_true ∧
        (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).imI ^ 2) := by
    intro h0 c_cluster h_sep hTgt c_true κ τ h0c hcs hst htc hκ hτ
    have hosc_all := thm2_partB.2.1 h0 hTgt hTgt κ hκ (by linarith) le_rfl
    have hosc := hosc_all.2.2.2.2.2 h_sep (by linarith) hst
    have h0_false : (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).re ^ 2 := by
      rw [hosc_all.1]
      exact (twoOscAmpQuat_phase_flip hτ).1.mpr h0c
    have htrue_all : ∀ t : ℝ,
        contHbarOsc h0 hTgt κ t < c_true ∧
        (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2 := fun t => by
      have hlt : contHbarOsc h0 hTgt κ t < hTgt := by
        unfold contHbarOsc
        have : (h0 - hTgt) * Real.exp (-κ * t) < 0 :=
          mul_neg_of_neg_of_pos (by linarith) (Real.exp_pos _)
        linarith
      have hct : contHbarOsc h0 hTgt κ t < c_true := lt_trans hlt htc
      exact ⟨hct, (twoOscAmpQuat_phase_flip hτ).1.mpr hct⟩
    refine ⟨hosc.1, h0_false, htrue_all, fun t ht => ?_⟩
    have hclear := hosc.2.2.2 t ht
    have hc_lt : c_cluster < contHbarOsc h0 hTgt κ t := lt_trans hcs hclear.1
    exact ⟨hc_lt, (htrue_all t).1, (twoOscAmpQuat_phase_flip hτ).2.2.mpr hc_lt⟩
  have hlag : ∀ (h0 α hCap c_cluster τ : ℝ) (bg : ℕ → ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n ≤ c_cluster → 0 < τ →
      let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
      h_mm < c_cluster ∧
      (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).re ^ 2 := by
    intro h0 α hCap c_cluster τ bg n h0c hα0 hα1 hn hle hτ
    have hlt : smoothDampedBgHbarTraj h0 α hCap bg n < c_cluster :=
      lt_of_lt_of_le (smoothDampedBgHbarTraj_envelope h0c hα0 hα1 n hn) hle
    exact ⟨hlt, (twoOscAmpQuat_phase_flip hτ).1.mpr hlt⟩
  have hrev_win : ∀ (h0 hTgt c_cluster' hCap κ α τ : ℝ) (bg : ℕ → ℝ),
      h0 < hTgt → hTgt < c_cluster' → c_cluster' < hCap →
      0 < α → α < 1 → (∀ k : ℕ, hCap ≤ bg k) → 0 < τ →
      (∀ t : ℝ,
        contHbarOsc h0 hTgt κ t < c_cluster' ∧
        (twoOscAmpQuat 1 1 (c_cluster' - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster' - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2) ∧
      (∀ n : ℕ, mmLagClearStep h0 hCap c_cluster' α ≤ n →
        let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
        c_cluster' < h_mm ∧
        (twoOscAmpQuat 1 1 (c_cluster' - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster' - h_mm) 0 τ).imI ^ 2) := by
    intro h0 hTgt c_cluster' hCap κ α τ bg h0t htc' hc'h hα0 hα1 hbg hτ
    refine ⟨fun t => ?_, fun n hn => ?_⟩
    · have hlt : contHbarOsc h0 hTgt κ t < c_cluster' := by
        unfold contHbarOsc
        have : (h0 - hTgt) * Real.exp (-κ * t) < 0 :=
          mul_neg_of_neg_of_pos (by linarith) (Real.exp_pos _)
        linarith
      exact ⟨hlt, (twoOscAmpQuat_phase_flip hτ).1.mpr hlt⟩
    · have hgt : c_cluster' < smoothDampedBgHbarTraj h0 α hCap bg n :=
        smoothDampedBgHbarTraj_clears_target (lt_trans h0t htc') hc'h hα0 hα1 hbg n hn
      exact ⟨hgt, (twoOscAmpQuat_phase_flip hτ).2.2.mpr hgt⟩
  have hproxy : ∀ (κ τ : ℝ) (bg : ℕ → ℝ), 0 < κ → 0 < τ →
      let hTgt_sat := saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)
      hTgt_sat = 21 / 25 ∧
      hbarCrossTime (4 / 5) hTgt_sat (83 / 100) κ = (1 / κ) * Real.log 4 ∧
      hbarCrossTime (4 / 5) hTgt_sat (83 / 100) 1 < 2 ∧
      (let h_mm2 := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) bg 2
       h_mm2 < 41 / 50 ∧
       (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).imI ^ 2 <
         (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).re ^ 2) ∧
      (∀ t : ℝ, (1 / κ) * Real.log 4 < t →
        let h_t := contHbarOsc (4 / 5) hTgt_sat κ t
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2) ∧
      (∀ n : ℕ, 10 ≤ n →
        let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).re ^ 2) ∧
      (∀ t : ℝ,
        contHbarOsc (4 / 5) hTgt_sat κ t < 169 / 200 ∧
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - contHbarOsc (4 / 5) hTgt_sat κ t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - contHbarOsc (4 / 5) hTgt_sat κ t) 0 τ).re ^ 2) ∧
      (∀ n : ℕ, 50 ≤ n →
        let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
        169 / 200 < h_mm ∧
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).imI ^ 2) := by
    intro κ τ bg hκ hτ
    have hsat : saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20) = 21 / 25 := by
      unfold saturatingBoundedTarget; norm_num
    have htc : hbarCrossTime (4 / 5) (saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20))
        (83 / 100) κ = (1 / κ) * Real.log 4 := by
      rw [hsat]; unfold hbarCrossTime; norm_num
    have htc1 : hbarCrossTime (4 / 5) (saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20))
        (83 / 100) 1 < 2 := by
      rw [hsat]; unfold hbarCrossTime
      have harg : ((21 / 25 : ℝ) - 4 / 5) / (21 / 25 - 83 / 100) = 4 := by norm_num
      rw [harg, one_div_one, one_mul, Real.log_lt_iff_lt_exp (by norm_num)]
      have he1 : (5 / 2 : ℝ) < Real.exp 1 := lt_trans (by norm_num) Real.exp_one_gt_d9
      have he2 : Real.exp 2 = Real.exp 1 * Real.exp 1 := by
        rw [← Real.exp_add]; norm_num
      rw [he2]
      nlinarith
    have htr2 := hlag (4 / 5) (1 / 10) (17 / 20) (41 / 50) τ bg 2
      (by norm_num) (by norm_num) (by norm_num) (by omega) (by norm_num) hτ
    have hw := hwin (4 / 5) (41 / 50) (83 / 100) (21 / 25) (9 / 10) κ τ
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) hκ hτ
    have hsat_win : ∀ t : ℝ, (1 / κ) * Real.log 4 < t →
        let h_t := contHbarOsc (4 / 5) (saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)) κ t
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2 := by
      intro t ht
      rw [hsat]
      have htc21 : hbarCrossTime (4 / 5) (21 / 25) (83 / 100) κ = (1 / κ) * Real.log 4 := by
        unfold hbarCrossTime; norm_num
      exact ⟨(hw.2.2.2 t (by rw [htc21]; exact ht)).2.2, (hw.2.2.1 t).2⟩
    have hmm10 : ∀ n : ℕ, 10 ≤ n →
        let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).re ^ 2 := by
      intro n hn
      have h10 := thm2_partA.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1 n hn
      exact ⟨(twoOscAmpQuat_phase_flip hτ).2.2.mpr h10.1,
        (twoOscAmpQuat_phase_flip hτ).1.mpr (by linarith [h10.2])⟩
    have hsat_rev : ∀ t : ℝ,
        contHbarOsc (4 / 5) (saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)) κ t < 169 / 200 ∧
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) -
          contHbarOsc (4 / 5) (saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)) κ t) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) -
          contHbarOsc (4 / 5) (saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)) κ t) 0 τ).re ^ 2 := by
      intro t
      rw [hsat]
      have hlt : contHbarOsc (4 / 5) (21 / 25) κ t < 169 / 200 := by
        unfold contHbarOsc
        have : ((4 / 5 : ℝ) - 21 / 25) * Real.exp (-κ * t) < 0 :=
          mul_neg_of_neg_of_pos (by norm_num) (Real.exp_pos _)
        linarith
      exact ⟨hlt, (twoOscAmpQuat_phase_flip hτ).1.mpr hlt⟩
    have hmm50 : ∀ n : ℕ, 50 ≤ n →
        let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
        169 / 200 < h_mm ∧
        (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).imI ^ 2 := by
      intro n hn
      have hl := smoothDampedBgHbarTraj_lower (h0 := 4 / 5) (α := 1 / 10) (hCap := 17 / 20)
        (bg := fun _ => 1) (by norm_num) (by norm_num) (by norm_num) (fun _ => by norm_num) n
      have hpow_le : (19 / 20 : ℝ) ^ n ≤ (19 / 20 : ℝ) ^ 50 :=
        pow_le_pow_of_le_one (by norm_num) (by norm_num) hn
      have hpow50 : (19 / 20 : ℝ) ^ 50 < 1 / 10 := by
        have h10 : (19 / 20 : ℝ) ^ 10 < 3 / 5 := by norm_num
        have h5 : ((19 / 20 : ℝ) ^ 10) ^ 5 < (3 / 5 : ℝ) ^ 5 :=
          pow_lt_pow_left₀ h10 (by positivity) (by norm_num)
        have hmul : ((19 / 20 : ℝ) ^ 10) ^ 5 = (19 / 20 : ℝ) ^ 50 := by
          rw [← pow_mul]
        rw [hmul] at h5
        have h35 : (3 / 5 : ℝ) ^ 5 < 1 / 10 := by norm_num
        linarith [h35]
      have hbase : (1 - (1 / 10 : ℝ) / 2) = 19 / 20 := by norm_num
      rw [hbase] at hl
      have hgt : 169 / 200 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n := by
        linarith
      exact ⟨hgt, (twoOscAmpQuat_phase_flip hτ).2.2.mpr hgt⟩
    exact ⟨hsat, htc, htc1, htr2, hsat_win, hmm10, hsat_rev, hmm50⟩
  exact ⟨twoOscAmpQuat_common_mode_cancel, hdiff, hwin, hlag, hrev_win, hproxy⟩

/-! ### Registered Headline Theorem 2 (`.rooted`, Rung 0) -/

/-- **Michaelis–Menten Headroom Two-Sided Finite-Horizon Lag Bounds, Continuous-Time
Bounded-Target Homeostatic Oscillator ODE & Differential vs. Common-Mode-Blind `S³ ⊂ ℍ`
`loheRHS` Recruitment** (Rung 0, `.rooted` via `Foundation.Rung0.loheRHS`).

Proves:
- **(a)** Exact `linearEmaBgHbarTraj` recurrence; exact upward Michaelis–Menten attenuation
  `headroomFactor ∈ (0, 1)` for `h < hCap, h < bg` (strict per-step lag for `α > 0`; downward moves
  follow plain linear EMA); ceiling-approach `headroomFactor h (h + Δ) hCap → 0` paired with
  asymptotic relative headroom-closing fraction `Δ / ((hCap - h) + Δ) → 1` as `h → hCap⁻`; exact
  matched-rate identity `hCap - (hCap - h0)*(1 - α)^n = linearEmaBgHbarTraj h0 α hCap n =
  contHbarOsc h0 hCap (-Real.log (1 - α)) n`; **exact two-sided finite-horizon lag sandwich**
  `hCap - (hCap - h0)*(1 - α/2)^n ≤ smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0)*(1 - α)^n`
  (upper bound for arbitrary `bg : ℕ → ℝ` and `n ≥ 1`; lower bound, `Tendsto → hCap`, and explicit
  clearance step `mmLagClearStep` for all streams with `hCap ≤ bg t`); and Seed-`43616`-motivated
  rational proxy certifying BOTH short-horizon lag (`n = 2 < 1619/2000 < 83/100 < 419/500`,
  `env 4 < 41/50 < env 5`) AND matched-scale converses (`∀ n ≥ 10, 41/50 < h_MM n < 17/20`,
  `83/100 < h_MM 18`, `contHbarOsc (4/5) (17/20) (1/10) 2 < 41/50`).
- **(b)** Continuous, piecewise-smooth (`C^0` ReLU hinge at `bg = hFloor`) `saturatingBoundedTarget`
  globally bounded in `[hFloor, hCap)` with `Tendsto → hCap`; continuous-time `contHbarOsc` solving
  `dh/dt = κ * (hTgt - h)` with zero overshoot (`< hTgt ≤ hCap`), strict monotonicity, `Tendsto → hTgt`,
  and exact crossing time `hbarCrossTime > 0` with earliest-entry necessity and permanent clearance;
  exact instantaneous velocity dominance `velHeadroomMM < velBoundedTarget` **(at asymptotic ceiling
  target `hTgt = hCap`)** with ratio `1 + (hCap - h)/(bg - h) ∈ (1, 2)` and right-limit `2` as
  `bg → hCap⁺`, paired with the **sub-ceiling target velocity reversal** `κ * (hTgt - hTgt) = 0 <
  velHeadroomMM hTgt bg hCap κ` for `hTgt < hCap < bg`.
- **(c)** Exact geometric dichotomy on the positive abelian `S¹` quarter-circle slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`
  under `Foundation.Rung0.loheRHS` and flat-ambient bilinear `Foundation.Rung0.motherEnergy`
  (`twoOscMotherEnergy`): active-vs-active common-mode cancellation vs. stored-register against
  unshifted spare oscillator `twoOscAmpQuat 1 1 (c - h) 0` (exact `loheRHS` ODE, `twoOscMotherEnergy`
  dissipation `-‖loheRHS‖²`, `τ = 0` stored-register velocity `(c - h)/(2*√2)`, exact phase-flip iff
  at `h = c`); separation-window phase-flip certificate (`h0 < c_cluster < h_sep < hTgt < c_true`,
  flipping `c_cluster` from `t = 0` false merge to permanent `t > hbarCrossTime` spare recruitment
  while retaining `c_true` for ALL `t : ℝ`); finite-horizon MM lag vs. sub-ceiling target window
  reversal on `c_cluster' ∈ (hTgt, hCap)` (permanent false merge for `contHbarOsc` vs. permanent
  spare recruitment for `smoothDampedBgHbarTraj` for all `n ≥ mmLagClearStep`); and Seed-`43616`-motivated
  proxy composing `hTgt_sat := saturatingBoundedTarget (4/5) (17/20) 1 (1/20) = 21/25` directly into
  `contHbarOsc` (`hbarCrossTime = (1/κ) * Real.log 4`, `< 2` at `κ = 1`), certifying MM lag at `n = 2`
  vs. permanent `(41/50, 9/10)` recruitment for `n ≥ 10`, and certifying the sub-ceiling reversal at
  `c_cluster' = 169/200` (`contHbarOsc < 169/200` forever vs. `169/200 < h_MM n` for all `n ≥ 50`). -/
theorem headroom_lag_bounds_and_continuous_hbar_oscillator_stability :
    -- (a) Michaelis–Menten Two-Sided Finite-Horizon Lag Sandwich & Matched-Rate Identity
    (((∀ (h0 α bg : ℝ),
        linearEmaBgHbarTraj h0 α bg 0 = h0 ∧
        (∀ n : ℕ, linearEmaBgHbarTraj h0 α bg (n + 1) =
          linearEmaBgHbarStep (linearEmaBgHbarTraj h0 α bg n) α bg)) ∧
      (∀ (h α bg hCap : ℝ), h < hCap → h < bg →
        0 < headroomFactor h bg hCap ∧ headroomFactor h bg hCap < 1 ∧
        smoothDampedBgHbarStep h α bg hCap - h =
          headroomFactor h bg hCap * (linearEmaBgHbarStep h α bg - h) ∧
        (0 < α →
          0 < smoothDampedBgHbarStep h α bg hCap - h ∧
          smoothDampedBgHbarStep h α bg hCap < linearEmaBgHbarStep h α bg)) ∧
      (∀ (hCap Δ : ℝ), 0 < Δ →
        Tendsto (fun h : ℝ => headroomFactor h (h + Δ) hCap)
          (nhdsWithin hCap (Set.Iio hCap)) (nhds 0) ∧
        Tendsto (fun h : ℝ => Δ / ((hCap - h) + Δ))
          (nhdsWithin hCap (Set.Iio hCap)) (nhds 1)) ∧
      (∀ (h0 α hCap : ℝ) (n : ℕ), α < 1 →
        hCap - (hCap - h0) * (1 - α) ^ n = linearEmaBgHbarTraj h0 α hCap n ∧
        hCap - (hCap - h0) * (1 - α) ^ n = contHbarOsc h0 hCap (-Real.log (1 - α)) n) ∧
      (∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ) (n : ℕ),
        h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
        smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α) ^ n) ∧
      (∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ),
        h0 < hCap → 0 < α → α < 1 → (∀ t : ℕ, hCap ≤ bg t) →
        (∀ n : ℕ, hCap - (hCap - h0) * (1 - α / 2) ^ n ≤ smoothDampedBgHbarTraj h0 α hCap bg n ∧
          smoothDampedBgHbarTraj h0 α hCap bg n < hCap) ∧
        Tendsto (smoothDampedBgHbarTraj h0 α hCap bg) atTop (nhds hCap) ∧
        (∀ c_tgt : ℝ, h0 < c_tgt → c_tgt < hCap →
          ∀ n : ℕ, mmLagClearStep h0 hCap c_tgt α ≤ n →
            c_tgt < smoothDampedBgHbarTraj h0 α hCap bg n)) ∧
      (∀ (h0 α hCap bg : ℝ) (n : ℕ),
        h0 < hCap → 0 < α → α < 1 → hCap < bg → 1 ≤ n →
        hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n ∧
        smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < linearEmaBgHbarTraj h0 α bg n ∧
        (∀ h_sep : ℝ,
          hCap - (hCap - h0) * (1 - α) ^ n ≤ h_sep →
          smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < h_sep)) ∧
      (headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 ∧
       smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 ∧
       smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 ∧
       (1619 / 2000 : ℝ) < 83 / 100 ∧
       (83 / 100 : ℝ) < 419 / 500 ∧
       linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500 ∧
       (17 / 20 : ℝ) - (17 / 20 - 4 / 5) * (1 - 1 / 10) ^ 4 < 41 / 50 ∧
       (41 / 50 : ℝ) < 17 / 20 - (17 / 20 - 4 / 5) * (1 - 1 / 10) ^ 5 ∧
       (∀ n : ℕ, 10 ≤ n →
         41 / 50 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n ∧
         smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n < 17 / 20) ∧
       83 / 100 < smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 18 ∧
       contHbarOsc (4 / 5) (17 / 20) (1 / 10) 2 < 41 / 50))) ∧
    -- (b) Continuous-Time Bounded-Target Homeostatic Oscillator ODE, Ceiling Advantage & Sub-Ceiling Reversal
    (((∀ (hFloor hCap c : ℝ), hFloor < hCap → 0 < c →
        (∀ bg : ℝ, hFloor ≤ saturatingBoundedTarget hFloor hCap bg c ∧
          saturatingBoundedTarget hFloor hCap bg c < hCap) ∧
        (∀ bg1 bg2 : ℝ, hFloor ≤ bg1 → bg1 < bg2 →
          saturatingBoundedTarget hFloor hCap bg1 c < saturatingBoundedTarget hFloor hCap bg2 c) ∧
        Tendsto (fun bg : ℝ => saturatingBoundedTarget hFloor hCap bg c) atTop (nhds hCap)) ∧
      (∀ (h0 hTgt hCap κ : ℝ), 0 < κ → h0 < hTgt → hTgt ≤ hCap →
        contHbarOsc h0 hTgt κ 0 = h0 ∧
        (∀ t : ℝ, HasDerivAt (contHbarOsc h0 hTgt κ)
          (κ * (hTgt - contHbarOsc h0 hTgt κ t)) t) ∧
        (∀ t : ℝ, 0 ≤ t →
          h0 ≤ contHbarOsc h0 hTgt κ t ∧
          contHbarOsc h0 hTgt κ t < hTgt ∧
          contHbarOsc h0 hTgt κ t < hCap) ∧
        StrictMono (contHbarOsc h0 hTgt κ) ∧
        Tendsto (contHbarOsc h0 hTgt κ) atTop (nhds hTgt) ∧
        (∀ h_sep : ℝ, h0 < h_sep → h_sep < hTgt →
          let t_cross := hbarCrossTime h0 hTgt h_sep κ
          0 < t_cross ∧
          contHbarOsc h0 hTgt κ t_cross = h_sep ∧
          (∀ t : ℝ, t < t_cross → contHbarOsc h0 hTgt κ t < h_sep) ∧
          (∀ t : ℝ, t_cross < t →
            h_sep < contHbarOsc h0 hTgt κ t ∧
            contHbarOsc h0 hTgt κ t < hTgt ∧
            contHbarOsc h0 hTgt κ t < hCap))) ∧
      (∀ (h bg hCap κ : ℝ), 0 < κ → h < hCap → hCap < bg →
        0 < velHeadroomMM h bg hCap κ ∧
        velHeadroomMM h bg hCap κ < velBoundedTarget h hCap κ ∧
        velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ = 1 + (hCap - h) / (bg - h) ∧
        1 < velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ ∧
        velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ < 2) ∧
      (∀ (h hCap κ : ℝ), 0 < κ → h < hCap →
        Tendsto (fun bg : ℝ => velBoundedTarget h hCap κ / velHeadroomMM h bg hCap κ)
          (nhdsWithin hCap (Set.Ioi hCap)) (nhds 2)) ∧
      (∀ (hTgt bg hCap κ : ℝ), 0 < κ → hTgt < hCap → hCap < bg →
        κ * (hTgt - hTgt) = 0 ∧ 0 < velHeadroomMM hTgt bg hCap κ))) ∧
    -- (c) Differential S³ ⊂ ℍ loheRHS Recruitment vs. Common-Mode Blindness, Reachable Target & Reversal
    (((∀ (r1 r2 c1 c2 h τ : ℝ),
        twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) τ = twoOscAmpQuat r1 r2 c1 c2 τ) ∧
      (∀ (c h : ℝ),
        let q := twoOscAmpQuat 1 1 (c - h) 0
        q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
        (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
        (∀ τ : ℝ, ‖q τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun s => twoOscMotherEnergy (c - h) 0 (q s))
          (-(‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖ ^ 2)) τ) ∧
        (c ≠ h → ∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (h = c → ∀ τ : ℝ,
          q τ = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
          loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ)) = 0) ∧
        HasDerivAt (fun s => (q s).re) ((c - h) / (2 * Real.sqrt 2)) 0 ∧
        (∀ τ : ℝ, 0 < τ →
          ((q τ).imI ^ 2 < (q τ).re ^ 2 ↔ h < c) ∧
          ((q τ).re ^ 2 = (q τ).imI ^ 2 ↔ h = c) ∧
          ((q τ).re ^ 2 < (q τ).imI ^ 2 ↔ c < h))) ∧
      (∀ (h0 c_cluster h_sep hTgt c_true κ τ : ℝ),
        h0 < c_cluster → c_cluster < h_sep → h_sep < hTgt → hTgt < c_true →
        0 < κ → 0 < τ →
        let t_cross := hbarCrossTime h0 hTgt h_sep κ
        0 < t_cross ∧
        (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - contHbarOsc h0 hTgt κ 0) 0 τ).re ^ 2 ∧
        (∀ t : ℝ,
          contHbarOsc h0 hTgt κ t < c_true ∧
          (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 (c_true - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2) ∧
        (∀ t : ℝ, t_cross < t →
          let h_t := contHbarOsc h0 hTgt κ t
          c_cluster < h_t ∧ h_t < c_true ∧
          (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).imI ^ 2)) ∧
      (∀ (h0 α hCap c_cluster τ : ℝ) (bg : ℕ → ℝ) (n : ℕ),
        h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
        hCap - (hCap - h0) * (1 - α) ^ n ≤ c_cluster → 0 < τ →
        let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
        h_mm < c_cluster ∧
        (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).re ^ 2) ∧
      (∀ (h0 hTgt c_cluster' hCap κ α τ : ℝ) (bg : ℕ → ℝ),
        h0 < hTgt → hTgt < c_cluster' → c_cluster' < hCap →
        0 < α → α < 1 → (∀ k : ℕ, hCap ≤ bg k) → 0 < τ →
        (∀ t : ℝ,
          contHbarOsc h0 hTgt κ t < c_cluster' ∧
          (twoOscAmpQuat 1 1 (c_cluster' - contHbarOsc h0 hTgt κ t) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 (c_cluster' - contHbarOsc h0 hTgt κ t) 0 τ).re ^ 2) ∧
        (∀ n : ℕ, mmLagClearStep h0 hCap c_cluster' α ≤ n →
          let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
          c_cluster' < h_mm ∧
          (twoOscAmpQuat 1 1 (c_cluster' - h_mm) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 (c_cluster' - h_mm) 0 τ).imI ^ 2)) ∧
      (∀ (κ τ : ℝ) (bg : ℕ → ℝ), 0 < κ → 0 < τ →
        let hTgt_sat := saturatingBoundedTarget (4 / 5) (17 / 20) 1 (1 / 20)
        hTgt_sat = 21 / 25 ∧
        hbarCrossTime (4 / 5) hTgt_sat (83 / 100) κ = (1 / κ) * Real.log 4 ∧
        hbarCrossTime (4 / 5) hTgt_sat (83 / 100) 1 < 2 ∧
        (let h_mm2 := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) bg 2
         h_mm2 < 41 / 50 ∧
         (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).imI ^ 2 <
           (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).re ^ 2) ∧
        (∀ t : ℝ, (1 / κ) * Real.log 4 < t →
          let h_t := contHbarOsc (4 / 5) hTgt_sat κ t
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2) ∧
        (∀ n : ℕ, 10 ≤ n →
          let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm) 0 τ).imI ^ 2 ∧
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_mm) 0 τ).re ^ 2) ∧
        (∀ t : ℝ,
          contHbarOsc (4 / 5) hTgt_sat κ t < 169 / 200 ∧
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - contHbarOsc (4 / 5) hTgt_sat κ t) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - contHbarOsc (4 / 5) hTgt_sat κ t) 0 τ).re ^ 2) ∧
        (∀ n : ℕ, 50 ≤ n →
          let h_mm := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) n
          169 / 200 < h_mm ∧
          (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 ((169 / 200 : ℝ) - h_mm) 0 τ).imI ^ 2)))) :=
  ⟨thm2_partA, thm2_partB, thm2_partC⟩

end HeadroomLagAndContinuousOscillator

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS — BOTH `.rooted`)
    ============================================================================ -/

def node_correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape : NodeMeta :=
  { decl := ``correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape,
    rung := 0, kind := .proven, root := .rooted,
    title := "CORRELATED-BIAS BYZANTINE POOLING PARETO FRONTIER, UNIVERSAL MONOTONE SINGLE-SECTOR IMPOSSIBILITY, LINEAR GRAM-LOCKSTEP REPULSION & GROUNDED-ANCHOR MAJORITY LAW ON FULL 4-TARGET S^3 SUBSET H LOHERHS (LOHERHS ROOTING + flat-ambient bilinear Foundation.Rung0.motherEnergy representation quatBondEnergy; Parts (a)-(b) are finite-dimensional algebra/analysis and Part (c)'s loheFourTargetCurve great-circle arc in span{unbiasedMidQuat4, D} under full 4-target quaternion drive D preserves score order verbatim; rational proxy parameters motivated by d436 M2 & D6) - proves: (a) exact unrestricted simplex Pareto upper bound topMargin4 (pooledScore (sectorScoreByz6 (constErr3 eps)) w) <= 1 - (4/3)*eps for all eps <= 1 and all probability simplex vectors w : Fin 6 -> R (attained by hybridWeights6, establishing 3/4 as the sharp unrestricted frontier, paired with equalWeights3 iff 0 < topMargin4 <-> eps < 3/4), vs simplex-verified 2-donor twoDonorWeights3 = ![1/2, 1/2, 0] (topMargin4 = 1 - (3/2)*eps for 0 <= eps, positive iff eps < 2/3, 0 at 2/3; on (2/3, 3/4) 3-donor succeeds while 2-donor fails, +1/15 vs -1/20 at eps = 7/10); UNIVERSAL MONOTONE SINGLE-SECTOR NO-GO THEOREM: for EVERY eps > 2/3, EVERY 6-donor self-consistency profile tau with common Byzantine score tau_b beating or tying at least one non-colliding honest donor (tau 1 <= tau_b or tau 2 <= tau_b), and EVERY nonnegative Monotone f : R -> R with 0 < sum f (tau j), monoScoreWeights f tau is simplex-valid yet topMargin4 < 0 strictly, paired with exact 6-donor parametric attainment 1 - (3/2)*eps (positive iff eps < 2/3, 0 at 2/3) on overlapTau6 = ![1, 1, 2/5, 1/2, 1/2, 1/2] under 1_{x >= 3/4} (establishing 2/3 as the sharp monotone single-sector frontier vs 3/4 unrestricted) and kernel-proved necessity of tau 1 <= tau_b or tau 2 <= tau_b via eps = 17/25, tau = ![0, 1, 1, 1/2, 1/2, 1/2], f x = if 1 <= x then 1 else 3/20 giving +1/325 > 0; specializes at eps = 7/10 proving equalWeights6 = -7/15, every binary threshold tau_min <= 1 and every power p : Nat (monotone via nonnegative clamp) fails on overlapTau6, while clean cohOverlapTau3 = ![1, 1, 2/5] collapses to -1/20 on (2/5, 1] (including 1/2 < tau_min forced by rejecting Byzantine tau_b = 1/2) vs +1/15 on tau_min <= 2/5; (b) two pure-geometry escapes beyond monotone single-sector rules: (b1) zero-verifier linear Gram-lockstep repulsion lockstepRowSum evaluates to 2*(1-eps)^2 + 3*eps (honest 0), 2*(1-eps)^2 (honest 1, 2), and 2 + eps (Byzantine 3, 4, 5) with gaps 2*eps*(1-eps), eps*(5-2*eps) and eps-dependent midpoint 2 + eps^2 equidistant by eps*(1-eps), so for every eps, gamma_lock with 2*(1-eps)^2 + 3*eps < gamma_lock < 2 + eps (forcing 0 < eps < 1; midpoint 2 + eps^2 covers (0, 3/4), and single constant gamma_lock = 5/2 covers all of (2/3, 3/4)), gramAntiCollusionWeights has denominator 3, lies on the simplex, equals hybridWeights6, and achieves Pareto-optimal 1 - (4/3)*eps regardless of tau, paired with the exact eps = 0 symmetry converse (lockstepRowSum = 2 identically for all 6 donors; topMargin4 = 0 for every gamma_lock : R, returning genuine simplex tie equalWeights6 for 2 < gamma_lock and the all-rejected non-simplex zero vector via 0/0 = 0 for gamma_lock <= 2); (b2) grounded-anchor residual meanAnchorScore with clean anchors (m_bad = 0, 1 <= m_good, acting as true-target oracle) breaks the eps = 0 symmetry (+1 at gamma_anc = 1/2) and recovers hybridWeights6 for 0 < gamma_anc <= 1 - eps; under corrupt anchors (0 <= eps, 0 < m_good + m_bad), all 3 honest donors strictly beat all 3 Byzantine donors iff m_bad < m_good*(1-eps), recovering simplex-valid hybridWeights6 on (m_bad/m, m_good*(1-eps)/m]; proves exact m = 2 (1, 1) collapse for every eps > 0 (forcing topMargin4 < 0 for every nonnegative Monotone f both for eps > 2/3 AND at eps = 1/2) and explicit instantiations at eps = 1/2 (m = 4 (3, 1) rescues m = 2 at gamma_anc = 5/16 with +1/3) vs eps = 7/10 (m = 4 (3, 1) gives 9/40 < 1/4 and fails for every Monotone f, whereas m = 5 (4, 1) gives 1/5 < 6/25 < 19/50 and rescues at gamma_anc = 11/50 with +1/15); and (c) full 4-target S^3 subset H loheRHS + global Lyapunov quatBondEnergy coupling at eps = 7/10: every nonnegative Monotone f on overlapTau6 yields unit score sum, exact loheRHS ODE, strict global dissipation -||loheRHS||^2 < 0, and fails target-0 steady-state dominance, whereas BOTH gramAntiCollusionWeights (gamma_lock = 5/2) and grounded anchors (m_good = 4, m_bad = 1, gamma_anc = 11/50) equal hybridWeights6, yield score ![3/10, 7/30, 7/30, 7/30], strictly dissipate quatBondEnergy (q t) D, achieve +1/15 > 0 initial target-vs-rival velocity margins against all 3 rivals (+1/20 true, -1/60 rivals, probe energy rate -1/20), and converge to 9/sqrt(228) > 1/2 > 7/sqrt(228)",
    paper := "CorrelatedByzantineFrontierAndHeadroomStability.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; d436 Stage S5 M2 & D6" }

def node_headroom_lag_bounds_and_continuous_hbar_oscillator_stability : NodeMeta :=
  { decl := ``headroom_lag_bounds_and_continuous_hbar_oscillator_stability,
    rung := 0, kind := .proven, root := .rooted,
    title := "MICHAELIS-MENTEN HEADROOM TWO-SIDED FINITE-HORIZON LAG BOUNDS, CONTINUOUS-TIME BOUNDED-TARGET HOMEOSTATIC OSCILLATOR ODE & DIFFERENTIAL VS. COMMON-MODE-BLIND S^3 SUBSET H LOHERHS RECRUITMENT (LOHERHS ROOTING + flat-ambient bilinear identical-site non-unitary-diagonal Foundation.Rung0.motherEnergy representation twoOscMotherEnergy on positive abelian S^1 quarter-circle slice {⟨a1, a2, 0, 0⟩} subset S^3 subset H; Parts (a)-(b) are deterministic scalar discrete/continuous familiarity dynamics; adiabatic frozen-h separation in Part (c) where phase flip reduces verbatim to sign(c - h); rational proxy parameters motivated by d436 M3 seed 43616) - proves: (a) reusing Wave 18's smoothDampedBgHbarStep and smoothDampedBgHbarTraj alongside uncapped linearEmaBgHbarStep/Traj: exact recurrence of linearEmaBgHbarTraj, exact upward attenuation 0 < headroomFactor h bg hCap < 1 for h < hCap, h < bg with smoothDampedBgHbarStep h alpha bg hCap - h = headroomFactor * (linearEmaBgHbarStep - h) (strict lag for alpha > 0; downward moves are plain linear EMA), ceiling-approach headroomFactor -> 0 paired with fixed-excess Delta > 0 relative headroom-closing fraction Delta/((hCap - h) + Delta) -> 1 as h -> hCap- (matching the ceiling rate only when bg stays bounded above hCap; at boundary bg = hCap each step closes alpha/2), exact matched-rate identity hCap - (hCap - h0)*(1 - alpha)^n = linearEmaBgHbarTraj h0 alpha hCap n = contHbarOsc h0 hCap (-log(1 - alpha)) n, and EXACT TWO-SIDED FINITE-HORIZON LAG SANDWICH hCap - (hCap - h0)*(1 - alpha/2)^n <= smoothDampedBgHbarTraj h0 alpha hCap bg n < hCap - (hCap - h0)*(1 - alpha)^n (upper bound for arbitrary bg : Nat -> R and n >= 1, strictly below linearEma when hCap < bg; lower bound, Tendsto -> hCap, and explicit clearance step mmLagClearStep for all streams bg t >= hCap, bounding per-step headroom-closing fraction to [alpha/2, alpha) [exponential rate ratio log(1 - alpha)/log(1 - alpha/2) > 2] and proving NEVER permanent trapping), instantiated on Seed-43616-motivated proxy (h0 = 4/5, hCap = 17/20, alpha = 1/10, bg = 1: headroomFactor = 1/5, step 1 = 201/250, step 2 < 1619/2000 < 83/100 < 419/500 = linearEma, env 4 < 41/50 < env 5, AND matched-scale converses forall n >= 10, 41/50 < h_MM n < 17/20, 83/100 < h_MM 18, contHbarOsc (4/5) (17/20) (1/10) 2 < 41/50); (b) continuous piecewise-smooth (C^0 ReLU hinge at bg = hFloor, not C^1) saturatingBoundedTarget globally in [hFloor, hCap) with Tendsto -> hCap; continuous-time contHbarOsc h0 hTgt kappa t solving exact ODE dh/dt = kappa*(hTgt - h) with zero overshoot (< hTgt <= hCap), strict monotonicity, Tendsto -> hTgt, and explicit crossing time hbarCrossTime > 0 with earliest-entry necessity and permanent clearance; exact instantaneous velocity dominance velHeadroomMM < velBoundedTarget AT ASYMPTOTIC CEILING TARGET hTgt = hCap (h < hCap < bg, kappa > 0, ratio 1 + (hCap - h)/(bg - h) in (1, 2), right-limit 2 as bg -> hCap+), paired with exact SUB-CEILING TARGET VELOCITY REVERSAL kappa*(hTgt - hTgt) = 0 < velHeadroomMM hTgt bg hCap kappa for hTgt < hCap < bg; and (c) exact S^1 subset S^3 subset H loheRHS dichotomy via twoOscAmpQuat and twoOscMotherEnergy: active-vs-active common-mode cancellation vs stored-register against unshifted spare oscillator twoOscAmpQuat 1 1 (c - h) 0 (unit norm, imJ = imK = 0, exact loheRHS ODE, twoOscMotherEnergy dissipation -||loheRHS||^2 strictly < 0 when c != h and static loheRHS = 0 at h = c, tau = 0 stored-register velocity (c - h)/(2*sqrt(2)), exact phase-flip iff at h = c); separation-window phase-flip certificate for h0 < c_cluster < h_sep < hTgt < c_true (c_cluster flips from t = 0 false merge to permanent t > hbarCrossTime spare recruitment while c_true retention holds for ALL t : R); finite-horizon MM lag vs exact SUB-CEILING WINDOW REVERSAL on h0 < hTgt < c_cluster' < hCap (contHbarOsc stays < c_cluster' in permanent false merge for all t : R while smoothDampedBgHbarTraj permanently clears c_cluster' into spare recruitment for all n >= mmLagClearStep); and Seed-43616-motivated proxy composing reachable hTgt_sat = saturatingBoundedTarget (4/5) (17/20) 1 (1/20) = 21/25 directly into contHbarOsc (hbarCrossTime = (1/kappa)*log 4, < 2 at stiffer kappa = 1 with zero overshoot [stiffness freedom shared symmetrically by MM via larger alpha in (0, 1)], vs first-order-matched kappa = alpha = 1/10 [exact matched rate log(10/9)] still < 41/50 at t = 2), certifying MM lag at n = 2 vs permanent (41/50, 9/10) recruitment for all n >= 10, AND certifying the explicit sub-ceiling reversal at c_cluster' = 169/200 (contHbarOsc < 169/200 forever vs 169/200 < h_MM n for all n >= 50)",
    paper := "CorrelatedByzantineFrontierAndHeadroomStability.lean; EquivarianceBlindSpotAndHomeostaticTailStability.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; d436 Stage S5 M3" }

end Foundation.Rung0.CorrelatedByzantineFrontierAndHeadroomStability
