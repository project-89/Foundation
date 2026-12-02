/-
Rung 0 (substrate) — CORRELATED-BIAS BYZANTINE POOLING PARETO FRONTIER, GRAM-LOCKSTEP &
GROUNDED-ANCHOR ESCAPES, AND MICHAELIS–MENTEN HEADROOM TRAPPING VS. CONTINUOUS-TIME
BOUNDED-TARGET HOMEOSTATIC OSCILLATOR STABILITY ON `S³ ⊂ ℍ`
(Wave 20 formalization motivated by the Stage S5 `d436` discoveries `M2`, `M3`, and `D6`,
together with their Stage `S6` pure-geometry resolutions).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted objects reached directly by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape`):
    `Foundation.Rung0.loheRHS` and `MotherPrimitive.motherEnergy` (direct appearance in Part `(c)`
    via Wave 19's `loheFourTargetCurve` and `quatBondEnergy`: exact global continuous-time **full
    4-target** `S³ ⊂ ℍ` Lohe ODE `HasDerivAt q (loheRHS (q t) (-D)) t` tracing a great-circle arc
    in `span{unbiasedMidQuat4, D}` under the full 4-target quaternion drive `D = fourTargetDrive s`,
    paired with the flat-ambient bilinear `MotherPrimitive.motherEnergy` representation
    `quatBondEnergy (q t) D` for global Lyapunov dissipation `-‖loheRHS (q t) (-D)‖² < 0` and
    initial true-target probe alignment `quatBondEnergy (q t) (qBasis 0)`).
  - Theorem 2 (`headroom_trapping_dichotomy_and_continuous_hbar_oscillator_stability`):
    `Foundation.Rung0.loheRHS` and `MotherPrimitive.motherEnergy` (direct appearance in Part `(c)`
    via Wave 19's `twoOscAmpQuat` and `twoOscMotherEnergy`: exact global continuous-time
    two-oscillator competition ODE on the positive abelian `S¹` quarter-circle slice
    `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`,
    `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))) τ`, paired with the
    flat-ambient bilinear identical-site non-unitary-diagonal `MotherPrimitive.motherEnergy`
    representation `twoOscMotherEnergy (c - h) 0 (q s)` dissipating at exact rate
    `-‖loheRHS (q τ) (-diagDriveQuat ![c - h, 0, 0, 0] (q τ))‖²`).
- **Upstream Rung-0 modules compositionally reused:**
  - Wave 18 (`EquivarianceBlindSpotAndHomeostaticTailStability`): `smoothDampedBgHbarStep`,
    `smoothDampedBgHbarTraj`.
  - Wave 19 (`RestingRingWinnerTakeAllAndRivalCancellation`): `qBasis`, `quatBondEnergy`,
    `twoOscMotherEnergy`, `twoOscAmpQuat`, `twoOscAmp1`, `twoOscAmp2`, `twoOscAmpPartition`,
    `sectorScore3`, `sectorScoreByz6`, `pooledScore`, `maxRivalScore4`, `topMargin4`, `constErr3`,
    `equalWeights3`, `equalWeights6`, `hybridWeights6`, `powerWeights`, `binaryGateIndicator`,
    `binaryGateWeights`, `unbiasedMidQuat4`, `fourTargetDrive`, `loheFourTargetCurve`,
    `resting_ring_wta_fidelity_and_ratio_upset_elimination`, and
    `cross_sector_covariance_rival_cancellation_and_hybrid_pooling`.
  - Underlying Rung-0 substrate: `MotherPrimitive.motherEnergy`, `BridgeLohe` (`loheRHS`,
    `loheRHS_eq_neg_tangentProj`), `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`), and
    `ChiralStrategyAndGaugeComposition` (`procrustesBondCoupling`, `procrustesConn`, `colVec`,
    `embedRectToComplex`, `procrustes_gauge_transport_exact_optimality_and_noncommutativity`).

WHAT THIS MODULE PROVES (2 kernel-checked Rung-0 `NodeMeta` theorems; both genuinely `.rooted`
onto `Foundation.Rung0.loheRHS` and `MotherPrimitive.motherEnergy`; zero `sorry`, zero custom
axioms, zero existential witness erasure):

1. **Correlated-Bias Byzantine Pooling Pareto Frontier, Universal Monotone Single-Sector
   Impossibility, Linear Gram-Lockstep Repulsion & Grounded-Anchor Majority Law on Full 4-Target
   `S³ ⊂ ℍ` `loheRHS` (`correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape`,
   `.rooted` via `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`):**
   - **(a) Exact 2-Donor (`2/3`) vs. 3-Donor (`3/4`) Thresholds & Universal Monotone Single-Sector
     Impossibility (`d436 M2`):**
     - Proves `twoDonorWeights3 = ![1/2, 1/2, 0]` is a valid probability simplex vector yielding
       exact `topMargin4 = 1 - (3/2) * ε` for `0 ≤ ε`, positive iff `ε < 2 / 3` (`0` at `ε = 2/3`,
       `< 0` for `ε > 2/3`), strictly tighter than 3-donor `equalWeights3`'s sharp threshold
       `ε < 3 / 4`; hence on the entire super-majority band `ε ∈ (2/3, 3/4)` (instantiated at
       `ε = 7/10`: `+1/15 > 0` vs. `-1/20 < 0`), 3-donor equal pooling strictly succeeds while
       2-donor equal pooling strictly fails.
     - **Universal Monotone Single-Sector No-Go Theorem:** Defines general monotone single-sector
       pooling `monoScoreWeights f τ k = f (τ k) / ∑ j, f (τ j)`. For **EVERY** `ε > 2 / 3`,
       **EVERY** 6-donor self-consistency profile `τ : Fin 6 → ℝ` whose 3 Byzantine donors share a
       common score `τ_b` that beats or ties at least one non-colliding honest donor
       (`τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b`), and **EVERY** nonnegative monotone weighting function
       `f : ℝ → ℝ` (`Monotone f`, `∀ x, 0 ≤ f x`) with `0 < ∑ j, f (τ j)`:
       `monoScoreWeights f τ` lies on the probability simplex AND
       `topMargin4 (pooledScore (sectorScoreByz6 (constErr3 ε)) (monoScoreWeights f τ)) < 0`
       strictly — simultaneously covering every threshold gate, power law `τ^p`, sigmoid, smoothstep,
       and exponential softmax. Also proves sharpness of `ε = 2/3` via the explicit boundary tie `0`
       on `overlapTau6 = ![1, 1, 2/5, 1/2, 1/2, 1/2]` under the threshold `1_{x ≥ 3/4}`.
     - **Concrete Specialization on `overlapTau6` at `ε = 7 / 10`:**
       Proves every binary threshold `τ_min ≤ 1` (`binaryGateWeights overlapTau6 τ_min`) and every
       power exponent `p : ℕ` (`powerWeights overlapTau6 p`) is simplex-valid yet yields
       `topMargin4 < 0` on `sectorScoreByz6 (constErr3 (7/10))` (with `equalWeights6` giving
       `-7/15 < 0`), while on the clean 3-donor profile `cohOverlapTau3 = ![1, 1, 2/5]`, every
       threshold `1/2 < τ_min ≤ 1` reduces to `twoDonorWeights3` and fails with `-1/20 < 0`.
   - **(b) Two Exact Pure-Geometry Escapes Beyond Single-Sector Self-Consistency + Exact Converses:**
     - **(b1) Escape 1 — Zero-Verifier, Zero-Anchor Linear Gram-Lockstep Repulsion & `ε = 0`
       Symmetry Converse:**
       Defines the pairwise score Gram matrix `donorGram scores j k = ∑ y, scores j y * scores k y`,
       off-diagonal lockstep row sum `lockstepRowSum scores k = ∑ j ∈ univ.erase k, donorGram scores k j`,
       and upper-bounded anti-collusion gate `gramAntiCollusionWeights scores γ_lock`.
       Proves exact closed-form row sums on `sectorScoreByz6 (constErr3 ε)` for ALL `ε : ℝ`:
       honest `k = 0` equals `2 * (1 - ε)^2 + 3 * ε`, honest `k = 1, 2` equal `2 * (1 - ε)^2`,
       and Byzantine `k = 3, 4, 5` equal `2 + ε`, with exact gaps `2 * ε * (1 - ε)` and
       `ε * (5 - 2 * ε)` and canonical midpoint `2 + ε^2` equidistant by `ε * (1 - ε)` from both
       sides. For EVERY `ε, γ_lock : ℝ` with `2*(1 - ε)^2 + 3*ε < γ_lock < 2 + ε` (which itself
       forces `0 < ε < 1`, with canonical midpoint `2 + ε^2` lying inside for every `ε ∈ (0, 1)`),
       proves denominator `= 3 > 0`, full probability simplex membership, exact recovery
       `gramAntiCollusionWeights = hybridWeights6`, reduction to `equalWeights3`, and exact margin
       `1 - (4/3) * ε` (strictly `> 0` across `(0, 3/4)`, rescuing the entire Pareto wall
       `(2/3, 3/4)` completely independent of `τ`). Proves the **honest `ε = 0` symmetry converse**:
       at `ε = 0`, `lockstepRowSum = 2` identically for all 6 donors, so EVERY `γ_lock : ℝ` yields
       exact `topMargin4 = 0` (`equalWeights6` for `2 < γ_lock`, zero vector for `γ_lock ≤ 2`).
     - **(b2) Escape 2 — Minimal Grounded-Anchor Residual & Exact Byzantine-Anchor Majority Law
       (`d436 D6`):**
       Defines `meanAnchorScore scores m_good m_bad k = (m_good * scores k 0 + m_bad * scores k 1) / (m_good + m_bad)`
       and reuses Wave 19's `binaryGateWeights`. Proves:
       1. For clean anchors (`m_bad = 0, 1 ≤ m_good`) and ALL `ε, γ_anc : ℝ` with `0 < γ_anc ≤ 1 - ε`
          (including `ε = 0`, breaking the lockstep symmetry converse!), `binaryGateWeights` recovers
          `hybridWeights6` with exact margin `1 - (4/3) * ε` (`1 > 0` at `ε = 0`).
       2. **Exact Parametric Majority Law:** For ALL `ε ≥ 0` and `0 < m_good + m_bad`, all 3
          honest donors strictly beat all 3 Byzantine donors in `meanAnchorScore` **iff**
          `(m_bad : ℝ) < (m_good : ℝ) * (1 - ε)`, in which case every
          `γ_anc ∈ (m_bad / (m_good + m_bad), m_good * (1 - ε) / (m_good + m_bad)]` yields
          denominator `= 3`, full simplex membership, `binaryGateWeights = hybridWeights6`, and
          margin `1 - (4/3) * ε` (`> 0` whenever `ε < 3/4`).
       3. **Exact `m = 2` (`m_good = 1, m_bad = 1`) Collapse Converse:** For EVERY `ε > 0`, honest
          `1, 2` score `(1 - ε) / 2 < 1 / 2` strictly below Byzantine `3, 4, 5` (and honest `0`
          ties at `1/2`); hence for EVERY `ε > 2 / 3` and EVERY nonnegative `Monotone f` with
          positive denominator, `monoScoreWeights f (meanAnchorScore ... 1 1)` yields `topMargin4 < 0`.
       4. **Explicit Instantiations (`ε = 1/2` vs `ε = 7/10`):** At `ε = 1/2`, `m = 2` (`1, 1`)
          fails separation (`1/4 < 1/2`), whereas `m = 4` (`3, 1`) succeeds (`1/4 < 3/8 < 1/2`,
          `γ_anc = 5/16` recovers `hybridWeights6` with `+1/3 > 0`). At `ε = 7/10`, `m = 4` (`3, 1`)
          still fails (`9/40 < 1/4`, so EVERY nonnegative `Monotone f` gives `topMargin4 < 0`),
          whereas `m = 5` (`4, 1`) yields `1/5 < 6/25 < 19/50` (`γ_anc = 11/50` recovers
          `hybridWeights6` with `+1/15 > 0`).
   - **(c) Full 4-Target Drive `S³ ⊂ ℍ` `loheRHS` & Global Lyapunov `MotherPrimitive.motherEnergy`
     Coupling at `ε = 7 / 10`:**
     - For EVERY nonnegative `Monotone f` on `overlapTau6` with `0 < ∑ j, f (overlapTau6 j)`:
       proves `∑ y, s_mono y = 1 > 0`, exact `S³ ⊂ ℍ` `loheRHS` ODE + strict global Lyapunov
       dissipation `d/dt quatBondEnergy (q_mono t) D_mono = -‖loheRHS (q_mono t) (-D_mono)‖² < 0`,
       and exact failure of target-`0` steady-state dominance
       `¬ (∀ r : Fin 3, s_mono r.succ / ‖D_mono‖ < s_mono 0 / ‖D_mono‖)`.
     - Under BOTH Gram-lockstep repulsion (`γ_lock = 5/2`, zero anchors, independent of `τ`) AND
       grounded anchors (`m_good = 4, m_bad = 1, γ_anc = 11/50`), proves exact coincidence with
       `hybridWeights6`, score vector `![3/10, 7/30, 7/30, 7/30]`, exact `loheRHS` ODE + strict
       global Lyapunov dissipation `-‖loheRHS‖² < 0`, exact `t = 0` velocities (`+1/20` true,
       `-1/60` every rival, `+1/15 > 0` true-vs-rival velocity margins against all 3 rivals,
       probe energy rate `-1/20`), and exact steady-state limits `9 / √228` vs `7 / √228` satisfying
       `7 / √228 < 1/2 < 9 / √228`.

2. **Michaelis–Menten Headroom Trapping Envelope, Continuous-Time Bounded-Target Homeostatic
   Oscillator ODE & Differential vs. Common-Mode-Blind `S³ ⊂ ℍ` `loheRHS` Recruitment Dichotomy
   (`headroom_trapping_dichotomy_and_continuous_hbar_oscillator_stability`,
   `.rooted` via `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`):**
   - **(a) Exact Michaelis–Menten Headroom Trapping Envelope (`d436 M3` Seed `43616` Autopsy):**
     Reuses Wave 18's `smoothDampedBgHbarStep` and `smoothDampedBgHbarTraj` directly alongside
     uncapped linear EMA `linearEmaBgHbarStep` / `linearEmaBgHbarTraj` and `headroomFactor`:
     - Proves exact recurrence of `linearEmaBgHbarTraj`, exact per-step attenuation
       `0 < headroomFactor h bg hCap < 1` and
       `smoothDampedBgHbarStep h α bg hCap - h = headroomFactor h bg hCap * (linearEmaBgHbarStep h α bg - h)`
       (strict per-step lag), and ceiling-approach stagnation
       `Tendsto (fun h => headroomFactor h (h + Δ) hCap) (nhdsWithin hCap (Set.Iio hCap)) (nhds 0)`.
     - Proves the **uniform `bg`-independent finite-horizon trapping envelope** for EVERY arbitrary
       stream `bg : ℕ → ℝ` (unbounded above!) and every `n ≥ 1` (`h0 < hCap, 0 < α < 1`):
       `smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α)^n`,
       strict separation across any `h_sep ∈ [hCap - (hCap - h0)*(1 - α)^n, linearEmaBgHbarTraj h0 α bg n)`
       when `hCap < bg`, and explicit rational proxy instantiation motivated by `d436` seed `43616`
       (`h0 = 4/5, hCap = 17/20, α = 1/10, bg = 1, h_sep = 83/100, n = 2`:
       `headroomFactor (4/5) 1 (17/20) = 1/5`,
       `smoothDampedBgHbarTraj ... 1 = 201/250`,
       `smoothDampedBgHbarTraj ... 2 < 1619/2000 < 83/100 < 419/500 = linearEmaBgHbarTraj ... 2`).
   - **(b) Continuous-Time Bounded-Target Homeostatic Oscillator ODE (Stage `S6` Cure) & Exact
     Velocity Advantage:**
     - Defines `smoothBoundedTarget hFloor hCap bg c` and proves global safety in `[hFloor, hCap)`
       for ALL `bg : ℝ`, strict monotonicity on `[hFloor, ∞)`, and `Tendsto → hCap` as `bg → +∞`.
     - Defines `contHbarOsc h0 hTgt κ t = hTgt + (h0 - hTgt) * exp(-κ * t)` and proves exact ODE
       `HasDerivAt (contHbarOsc h0 hTgt κ) (κ * (hTgt - contHbarOsc h0 hTgt κ t)) t`, global safety
       `h0 ≤ contHbarOsc ... t < hTgt ≤ hCap` for all `t ≥ 0` (zero overshoot), strict monotonicity,
       `Tendsto → hTgt`, explicit crossing time `hbarCrossTime h0 hTgt h_sep κ = (1/κ) * log((hTgt - h0)/(hTgt - h_sep)) > 0`
       with exact crossing, earliest-entry necessity (`t < t_cross → h(t) < h_sep`), and permanent
       clearance (`t_cross < t → h_sep < h(t) < hTgt ≤ hCap`).
     - Proves instantaneous velocity dominance of `velBoundedTarget h hCap κ = κ * (hCap - h)` over
       `velHeadroomMM h bg hCap κ = κ * (bg - h) * (hCap - h) / ((hCap - h) + (bg - h))` for all
       `h < hCap < bg, κ > 0`, with exact ratio `1 + (hCap - h)/(bg - h) ∈ (1, 2)` and right-limit
       `Tendsto → 2` as `bg → hCap⁺`.
   - **(c) Exact Differential `S³ ⊂ ℍ` `loheRHS` Recruitment vs. Common-Mode Blindness Dichotomy
     & Combined Separation-Window Certificate:**
     - **Active-vs-Active Common-Mode Cancellation:** Proves for ALL `r1, r2, c1, c2, h, τ : ℝ`,
       `twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) τ = twoOscAmpQuat r1 r2 c1 c2 τ` identically.
     - **Stored-Register vs. Unshifted Spare-Oscillator Differential Coupling (`g_reg = c - h, g_spare = 0`):**
       Reuses `twoOscAmpQuat 1 1 (c - h) 0` on the positive abelian `S¹` quarter-circle slice
       `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`, proving for EVERY `c, h : ℝ`: unit norm `‖q τ‖ = 1`,
       `(q τ).imJ = 0 ∧ (q τ).imK = 0`, exact upstream `loheRHS` ODE, exact flat-ambient bilinear
       `twoOscMotherEnergy` dissipation rate `-‖loheRHS ...‖²` (strictly `< 0` when `c ≠ h`,
       identically `0` with static equilibrium at `h = c`), exact `t = 0` stored-register velocity
       `(c - h) / (2 * √2)`, AND exact phase-flip equivalences for EVERY `τ > 0`:
       `(q τ).imI^2 < (q τ).re^2 ↔ h < c` (false merge / stored wins),
       `(q τ).re^2 = (q τ).imI^2 ↔ h = c` (neutrality),
       `(q τ).re^2 < (q τ).imI^2 ↔ c < h` (clean spare recruitment).
     - **Combined Separation-Window Certificate (`c_cluster < h_sep < hTgt < c_true`):**
       Proves that for ALL `t > hbarCrossTime h0 hTgt h_sep κ`, `contHbarOsc` holds `h_t` inside
       `(c_cluster, c_true)` forever — simultaneously enforcing clean spare recruitment on
       `c_cluster` (zero cluster collapse) AND stored-register retention on `c_true` (zero duplicate
       hub recruitment) in `loheRHS` — whereas any `h_mm` trapped by Part `(a)`'s envelope below
       `c_cluster` (regardless of `bg`) suffers guaranteed false merge in `loheRHS`; instantiated
       explicitly on the Seed-`43616`-motivated rational proxy
       `h0 = 4/5, c_cluster = 41/50, h_sep = 83/100, hTgt = hCap = 17/20, c_true = 9/10` with exact
       crossing time `(1 / κ) * Real.log (5 / 2)`.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone pure-geometry mathematical laws
  motivated by the Stage S5 `d436` forensic findings (`M2`, `M3`, `D6`) and Stage `S6` cures. No
  formal equivalence between these Lean definitions and any Python simulator or empirical trace is
  proved here. Concrete rational constants (`ε = 7/10`, `overlapTau6`, `h0 = 4/5`, `hCap = 17/20`,
  `α = 1/10`, `bg = 1`, `c_cluster = 41/50`, `h_sep = 83/100`, `c_true = 9/10`) are deterministic
  rational proxy parameters motivated by `d436`.
- **Theorem 1 scope:**
  - Parts `(a)–(b)` are finite-dimensional algebra and analysis and never touch `loheRHS`. Part `(c)`
    couples pooled scores into Wave 19's exact constant-drive `S³ ⊂ ℍ` great-circle arc
    `loheFourTargetCurve` in `span{unbiasedMidQuat4, D}` under the full 4-target quaternion drive
    `D = fourTargetDrive s` with flat-ambient bilinear `MotherPrimitive.motherEnergy` representation
    `quatBondEnergy (q t) D = -⟪q t, D⟫` (not a unitary `SU(2)` gauge transport); its steady-state
    limit `s y / ‖D‖` preserves the score order verbatim (`s y / ‖D‖ < s 0 / ‖D‖ ↔ s y < s 0`).
  - Part `(a)`'s universal no-go theorem requires `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b` (at least one
    non-Byzantine-colliding honest donor beaten or tied by the common Byzantine self-consistency
    `τ_b`). In `sectorScoreByz6`, honest donor `0` shares rival `1` with the Byzantine cluster, so
    if ONLY `τ 0 ≤ τ_b` while `τ 1, τ 2` strictly exceed `τ_b`, downweighting donor `0` can rescue
    for `ε` just above `2/3` (arithmetic; not kernel-stated); Part `(a)` therefore states the exact
    hypothesis `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b`.
  - Part `(b1)`'s zero-verifier linear Gram-lockstep repulsion exploits the geometric asymmetry
    between decorrelated noisy honest donors (`0 < ε < 1`) and identical colluding Byzantine clones
    (`sectorScoreByz6`). Non-colluding Byzantine distributions or the exact `ε = 0` symmetric limit
    (explicitly proved in `(b1)` to yield `lockstepRowSum = 2` identically and `topMargin4 = 0` for
    every `γ_lock : ℝ`) cannot be separated by lockstep alone, motivating the complementary minimal
    grounded-anchor mechanism in `(b2)`.
  - Part `(b2)` models `m_good` truthful target-`0` anchors and `m_bad` Byzantine rival-`1` anchors
    via `meanAnchorScore`, assuming known threshold placement `γ_anc` in the separation window
    `(m_bad / m, m_good * (1 - ε) / m]` when `(m_bad : ℝ) < (m_good : ℝ) * (1 - ε)`.
- **Theorem 2 scope:**
  - Parts `(a)–(b)` analyze deterministic scalar discrete-time (`smoothDampedBgHbarTraj`,
    `linearEmaBgHbarTraj`) and continuous-time (`contHbarOsc`, `smoothBoundedTarget`) familiarity
    baseline dynamics without stochastic cue jitter or online estimation of `hFloor`/`hCap`.
  - In Part `(b)`, `velBoundedTarget h hCap κ = κ * (hCap - h)` compares the asymptotic ceiling
    target `hTgt = hCap` against `velHeadroomMM h bg hCap κ` for `h < hCap < bg`; when targeting a
    finite saturating `hTgt = smoothBoundedTarget hFloor hCap bg c < hCap`, the oscillator velocity
    is `κ * (hTgt - h)` and reaches any `h_sep ∈ (h0, hTgt)` in exact finite time
    `hbarCrossTime h0 hTgt h_sep κ`.
  - Part `(c)` analyzes deterministic continuous-time two-oscillator competition on the positive
    abelian `S¹` quarter-circle slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ` governed by
    `Foundation.Rung0.loheRHS`, paired with the flat-ambient bilinear identical-site
    non-unitary-diagonal `MotherPrimitive.motherEnergy` representation `twoOscMotherEnergy` (not a
    unitary `SU(2)` gauge transport), holding the homeostatic baseline `h` frozen over the fast
    competition interval `τ` (adiabatic time-scale separation between slow `t` and fast `τ`; full
    coupled non-autonomous `(h(τ), q(τ))` ODEs and `n > 2` multi-oscillator banks are outside
    Part `(c)`).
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
`w_k = f(τ_k) / ∑_j f(τ_j)` across `K` donors. -/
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
  open Classical in
  if lockstepRowSum scores k < γ_lock then 1 else 0

/-- Normalized upper-bounded Gram-lockstep anti-collusion pooling weights
`1_{L_k < γ_lock} / ∑_j 1_{L_j < γ_lock}` (zero verifiers, zero anchors). -/
noncomputable def gramAntiCollusionWeights {K : ℕ}
    (scores : Fin K → Fin 4 → ℝ) (γ_lock : ℝ) (k : Fin K) : ℝ :=
  gramAntiCollusionIndicator scores γ_lock k /
    ∑ j : Fin K, gramAntiCollusionIndicator scores γ_lock j

/-- Mean grounded-anchor alignment score under `m_good` truthful anchors probing true target `0`
and `m_bad` Byzantine-corrupted anchors aligned with rival `1`. -/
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
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (2 / 3)))
      (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) = 0 ∧
    topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) equalWeights6) = -(7 / 15) ∧
    (∀ τ_min : ℝ, τ_min ≤ 1 →
      0 < ∑ j : Fin 6, binaryGateIndicator overlapTau6 τ_min j ∧
      (∀ k : Fin 6, 0 ≤ binaryGateWeights overlapTau6 τ_min k) ∧
      (∑ k : Fin 6, binaryGateWeights overlapTau6 τ_min k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (binaryGateWeights overlapTau6 τ_min)) < 0) ∧
    (∀ τ_min : ℝ, 1 / 2 < τ_min → τ_min ≤ 1 →
      binaryGateWeights cohOverlapTau3 τ_min = twoDonorWeights3 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
        (binaryGateWeights cohOverlapTau3 τ_min)) = -(1 / 20)) ∧
    (∀ p : ℕ,
      0 < ∑ j : Fin 6, (overlapTau6 j) ^ p ∧
      (∀ k : Fin 6, 0 ≤ powerWeights overlapTau6 p k) ∧
      (∑ k : Fin 6, powerWeights overlapTau6 p k) = 1 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
        (powerWeights overlapTau6 p)) < 0) := by
  have hbd_tie :
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (2 / 3)))
        (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) = 0 := by
    let f0 : ℝ → ℝ := fun x => if (3 / 4 : ℝ) ≤ x then 1 else 0
    have hZ0 : (∑ j : Fin 6, f0 (overlapTau6 j)) = 2 := by
      rw [Fin.sum_univ_six]; simp [f0, overlapTau6]; norm_num
    have hw : monoScoreWeights f0 overlapTau6 = ![1 / 2, 1 / 2, 0, 0, 0, 0] := by
      funext k; unfold monoScoreWeights; rw [hZ0]
      fin_cases k <;> simp [f0, overlapTau6] <;> norm_num
    obtain ⟨h0, h1, h2, h3⟩ :=
      pooledScore_sectorScoreByz6_eval (2 / 3) (monoScoreWeights f0 overlapTau6)
    unfold topMargin4 maxRivalScore4
    rw [h0, h1, h2, h3, hw]
    simp
    norm_num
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
  have hclean3 : ∀ τ_min : ℝ, 1 / 2 < τ_min → τ_min ≤ 1 →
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
  exact ⟨hbd_tie, heq6, hbin_all, hclean3, hpow_all⟩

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
  exact ⟨hrows, hparam, hmid, hzero⟩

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
  have hinst :
      (meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 1 = 1 / 4 ∧
       meanAnchorScore (sectorScoreByz6 (constErr3 (1 / 2))) 1 1 3 = 1 / 2 ∧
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
    refine ⟨⟨by rw [h12_11.2.1]; norm_num, by rw [h12_11.2.2.2.1]; norm_num,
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
`S³ ⊂ ℍ` `loheRHS`** (Rung 0, `.rooted` via `Foundation.Rung0.loheRHS` and
`MotherPrimitive.motherEnergy`).

Proves:
- **(a)** Exact 2-donor (`2/3`) vs. 3-donor (`3/4`) cancellation thresholds; the universal monotone
  single-sector impossibility theorem over ALL nonnegative `Monotone f : ℝ → ℝ` whenever `ε > 2/3`
  and at least one non-colliding honest donor satisfies `τ 1 ≤ τ_b ∨ τ 2 ≤ τ_b`, with exact `ε = 2/3`
  sharpness tie; and concrete specialization on `overlapTau6` at `ε = 7/10` ruling out every binary
  threshold `τ_min ≤ 1` and every power law `p : ℕ` (plus clean 3-donor 2-survivor failure).
- **(b)** Two exact pure-geometry escapes beyond single-sector self-consistency:
  (b1) zero-verifier linear Gram-lockstep repulsion for `2*(1 - ε)^2 + 3*ε < γ_lock < 2 + ε`
  (implying `0 < ε < 1`, with exact canonical midpoint `2 + ε^2` covering `(0, 3/4)`), recovering
  `hybridWeights6` and `1 - (4/3)*ε > 0` across `(2/3, 3/4)` regardless of `τ`, paired with the
  exact `ε = 0` symmetry converse (`lockstepRowSum = 2`, `topMargin4 = 0` for all `γ_lock : ℝ`);
  (b2) minimal grounded-anchor residual `meanAnchorScore` breaking the `ε = 0` symmetry at
  `m_bad = 0`, satisfying the exact parametric majority law `(m_bad : ℝ) < (m_good : ℝ) * (1 - ε)`,
  with exact `m = 2` (`1, 1`) collapse converse for all `ε > 0` (and universal monotone failure for
  `ε > 2/3`) and explicit `ε = 1/2` (`m = 4` rescues `m = 2`) vs `ε = 7/10` (`m = 4` fails for all
  monotone rules; `m = 5` rescues) instantiations.
- **(c)** Full 4-target `S³ ⊂ ℍ` `loheRHS` + flat-ambient bilinear `MotherPrimitive.motherEnergy`
  (`quatBondEnergy`) coupling at `ε = 7/10`: every nonnegative `Monotone f` on `overlapTau6` drives a
  strictly dissipative `loheRHS` flow that fails target-`0` steady-state dominance, whereas BOTH
  Gram-lockstep repulsion (`γ_lock = 5/2`) and grounded anchors (`m_good = 4, m_bad = 1, γ_anc = 11/50`)
  recover `hybridWeights6`, strictly dissipate `quatBondEnergy (q t) D`, yield `+1/15 > 0` true-vs-rival
  `t = 0` velocity margins against all 3 rivals, and converge to `9 / √228 > 1/2 > 7 / √228`. -/
theorem correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape :
    -- (a) Exact 2-Donor (2/3) vs. 3-Donor (3/4) Thresholds & Universal Monotone Single-Sector No-Go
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
        (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) ↔ ε < 2 / 3)) ∧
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
     (topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (2 / 3)))
        (monoScoreWeights (fun x : ℝ => if (3 / 4 : ℝ) ≤ x then 1 else 0) overlapTau6)) = 0 ∧
      topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10))) equalWeights6) = -(7 / 15) ∧
      (∀ τ_min : ℝ, τ_min ≤ 1 →
        0 < ∑ j : Fin 6, binaryGateIndicator overlapTau6 τ_min j ∧
        (∀ k : Fin 6, 0 ≤ binaryGateWeights overlapTau6 τ_min k) ∧
        (∑ k : Fin 6, binaryGateWeights overlapTau6 τ_min k) = 1 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
          (binaryGateWeights overlapTau6 τ_min)) < 0) ∧
      (∀ τ_min : ℝ, 1 / 2 < τ_min → τ_min ≤ 1 →
        binaryGateWeights cohOverlapTau3 τ_min = twoDonorWeights3 ∧
        topMargin4 (pooledScore (sectorScore3 (constErr3 (7 / 10)))
          (binaryGateWeights cohOverlapTau3 τ_min)) = -(1 / 20)) ∧
      (∀ p : ℕ,
        0 < ∑ j : Fin 6, (overlapTau6 j) ^ p ∧
        (∀ k : Fin 6, 0 ≤ powerWeights overlapTau6 p k) ∧
        (∑ k : Fin 6, powerWeights overlapTau6 p k) = 1 ∧
        topMargin4 (pooledScore (sectorScoreByz6 (constErr3 (7 / 10)))
          (powerWeights overlapTau6 p)) < 0))) ∧
    -- (b) Pure-Geometry Escapes: Linear Gram-Lockstep Repulsion & Grounded-Anchor Majority Law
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
    -- (c) Full 4-Target S³ ⊂ ℍ loheRHS + Global Lyapunov MotherPrimitive.motherEnergy Coupling at ε = 7/10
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
        (0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) twoDonorWeights3) ↔ ε < 2 / 3)) ∧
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
    refine ⟨twoDonorWeights3_eval, ?_, fun ε hlo hhi => ?_, ?_, ?_⟩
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
    SECTION 2 — THEOREM 2: MICHAELIS–MENTEN HEADROOM TRAPPING ENVELOPE,
    CONTINUOUS-TIME BOUNDED-TARGET HOMEOSTATIC OSCILLATOR ODE & DIFFERENTIAL
    VS. COMMON-MODE-BLIND `S³ ⊂ ℍ` `loheRHS` RECRUITMENT DICHOTOMY
    ============================================================================ -/

section HeadroomTrappingAndContinuousOscillator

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
every upward innovation `bg > h` in `smoothDampedBgHbarStep`. -/
noncomputable def headroomFactor (h bg hCap : ℝ) : ℝ :=
  (hCap - h) / ((hCap - h) + (bg - h))

/-- Smooth saturating bounded target map
`hFloor + (hCap - hFloor) * (max (bg - hFloor) 0 / (max (bg - hFloor) 0 + c))`,
globally bounded inside `[hFloor, hCap)` for all `bg : ℝ` when `hFloor < hCap, 0 < c`. -/
noncomputable def smoothBoundedTarget (hFloor hCap bg c : ℝ) : ℝ :=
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
when targeting the ceiling `hCap`. -/
def velBoundedTarget (h hCap κ : ℝ) : ℝ :=
  κ * (hCap - h)

/-- Instantaneous upward velocity `κ * (bg - h) * (hCap - h) / ((hCap - h) + (bg - h))` of the
continuous-time Michaelis–Menten headroom-damped flow. -/
noncomputable def velHeadroomMM (h bg hCap κ : ℝ) : ℝ :=
  κ * (bg - h) * (hCap - h) / ((hCap - h) + (bg - h))

/-! ### Private Lemmas for Theorem 2 -/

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
        (nhdsWithin hCap (Set.Iio hCap)) (nhds 0)) ∧
    (∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
      smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α) ^ n) ∧
    (∀ (h0 α hCap bg : ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → hCap < bg → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n ∧
      (∀ h_sep : ℝ,
        hCap - (hCap - h0) * (1 - α) ^ n ≤ h_sep →
        h_sep < linearEmaBgHbarTraj h0 α bg n →
        smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < h_sep ∧
        h_sep < linearEmaBgHbarTraj h0 α bg n)) ∧
    (headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 ∧
     smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 ∧
     smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 ∧
     (1619 / 2000 : ℝ) < 83 / 100 ∧
     (83 / 100 : ℝ) < 419 / 500 ∧
     linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500) := by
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
  have hstag : ∀ (hCap Δ : ℝ), 0 < Δ →
      Tendsto (fun h : ℝ => headroomFactor h (h + Δ) hCap)
        (nhdsWithin hCap (Set.Iio hCap)) (nhds 0) := by
    intro hCap Δ hΔ
    have hfun : (fun h : ℝ => headroomFactor h (h + Δ) hCap) =
        fun h : ℝ => (hCap - h) / ((hCap - h) + Δ) := by
      funext h; unfold headroomFactor; ring_nf
    rw [hfun]
    have hcont : ContinuousAt (fun h : ℝ => (hCap - h) / ((hCap - h) + Δ)) hCap := by
      refine ContinuousAt.div ?_ ?_ (by simpa using hΔ.ne')
      · exact continuousAt_const.sub continuousAt_id
      · exact (continuousAt_const.sub continuousAt_id).add continuousAt_const
    have ht : Tendsto (fun h : ℝ => (hCap - h) / ((hCap - h) + Δ)) (nhds hCap) (nhds 0) := by
      simpa using hcont.tendsto
    exact tendsto_nhdsWithin_of_tendsto_nhds ht
  have hsep : ∀ (h0 α hCap bg : ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → hCap < bg → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n ∧
      (∀ h_sep : ℝ,
        hCap - (hCap - h0) * (1 - α) ^ n ≤ h_sep →
        h_sep < linearEmaBgHbarTraj h0 α bg n →
        smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < h_sep ∧
        h_sep < linearEmaBgHbarTraj h0 α bg n) := by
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
    refine ⟨hlt, fun h_sep hlo hhi => ?_⟩
    have henv := smoothDampedBgHbarTraj_envelope (bg := fun _ => bg) h0c hα0 hα1 n hn
    exact ⟨lt_of_lt_of_le henv hlo, hhi⟩
  have hproxy :
      headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 ∧
      smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 ∧
      smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 ∧
      (1619 / 2000 : ℝ) < 83 / 100 ∧
      (83 / 100 : ℝ) < 419 / 500 ∧
      linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500 := by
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
    exact ⟨hf, h1, h2, by norm_num, by norm_num, hema2⟩
  exact ⟨hema, hatt, hstag,
    fun _ _ _ _ n h0c hα0 hα1 hn => smoothDampedBgHbarTraj_envelope h0c hα0 hα1 n hn,
    hsep, hproxy⟩

private lemma thm2_partB :
    (∀ (hFloor hCap c : ℝ), hFloor < hCap → 0 < c →
      (∀ bg : ℝ, hFloor ≤ smoothBoundedTarget hFloor hCap bg c ∧
        smoothBoundedTarget hFloor hCap bg c < hCap) ∧
      (∀ bg1 bg2 : ℝ, hFloor ≤ bg1 → bg1 < bg2 →
        smoothBoundedTarget hFloor hCap bg1 c < smoothBoundedTarget hFloor hCap bg2 c) ∧
      Tendsto (fun bg : ℝ => smoothBoundedTarget hFloor hCap bg c) atTop (nhds hCap)) ∧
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
        (nhdsWithin hCap (Set.Ioi hCap)) (nhds 2)) := by
  have htgt : ∀ (hFloor hCap c : ℝ), hFloor < hCap → 0 < c →
      (∀ bg : ℝ, hFloor ≤ smoothBoundedTarget hFloor hCap bg c ∧
        smoothBoundedTarget hFloor hCap bg c < hCap) ∧
      (∀ bg1 bg2 : ℝ, hFloor ≤ bg1 → bg1 < bg2 →
        smoothBoundedTarget hFloor hCap bg1 c < smoothBoundedTarget hFloor hCap bg2 c) ∧
      Tendsto (fun bg : ℝ => smoothBoundedTarget hFloor hCap bg c) atTop (nhds hCap) := by
    intro hFloor hCap c hfc hc
    refine ⟨fun bg => ?_, fun bg1 bg2 h1 h12 => ?_, ?_⟩
    · unfold smoothBoundedTarget
      set u := max (bg - hFloor) 0
      have hu : 0 ≤ u := le_max_right _ _
      have hden : 0 < u + c := by linarith
      have hlo : 0 ≤ u / (u + c) := div_nonneg hu (le_of_lt hden)
      have hhi : u / (u + c) < 1 := (div_lt_one hden).mpr (by linarith)
      have hmul1 : 0 ≤ (hCap - hFloor) * (u / (u + c)) := mul_nonneg (by linarith) hlo
      have hmul2 : (hCap - hFloor) * (u / (u + c)) < (hCap - hFloor) * 1 :=
        mul_lt_mul_of_pos_left hhi (by linarith)
      exact ⟨by linarith, by linarith⟩
    · unfold smoothBoundedTarget
      rw [max_eq_left (by linarith : (0 : ℝ) ≤ bg1 - hFloor),
        max_eq_left (by linarith : (0 : ℝ) ≤ bg2 - hFloor)]
      have hd1 : 0 < (bg1 - hFloor) + c := by linarith
      have hd2 : 0 < (bg2 - hFloor) + c := by linarith
      have hfrac : (bg1 - hFloor) / ((bg1 - hFloor) + c) <
          (bg2 - hFloor) / ((bg2 - hFloor) + c) := by
        rw [div_lt_div_iff₀ hd1 hd2]; nlinarith
      nlinarith [mul_lt_mul_of_pos_left hfrac (by linarith : 0 < hCap - hFloor)]
    · have hev : (fun bg : ℝ => smoothBoundedTarget hFloor hCap bg c) =ᶠ[atTop]
          fun bg : ℝ => hCap - (hCap - hFloor) * (c / ((bg - hFloor) + c)) := by
        filter_upwards [Filter.eventually_ge_atTop hFloor] with bg hbg
        unfold smoothBoundedTarget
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
  exact ⟨htgt, hosc, hvel, hvel_lim⟩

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
      (∀ t : ℝ, t_cross < t →
        let h_t := contHbarOsc h0 hTgt κ t
        c_cluster < h_t ∧ h_t < c_true ∧
        (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 (c_true - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_true - h_t) 0 τ).re ^ 2) ∧
      (∀ h_trapped : ℝ, h_trapped < c_cluster →
        (twoOscAmpQuat 1 1 (c_cluster - h_trapped) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_trapped) 0 τ).re ^ 2)) ∧
    (∀ (h0 α hCap c_cluster τ : ℝ) (bg : ℕ → ℝ) (n : ℕ),
      h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
      hCap - (hCap - h0) * (1 - α) ^ n ≤ c_cluster → 0 < τ →
      let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
      h_mm < c_cluster ∧
      (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).imI ^ 2 <
        (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).re ^ 2) ∧
    (∀ (κ τ : ℝ) (bg : ℕ → ℝ), 0 < κ → 0 < τ →
      hbarCrossTime (4 / 5) (17 / 20) (83 / 100) κ = (1 / κ) * Real.log (5 / 2) ∧
      (let h_mm2 := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) bg 2
       h_mm2 < 41 / 50 ∧
       (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).imI ^ 2 <
         (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).re ^ 2) ∧
      (∀ t : ℝ, (1 / κ) * Real.log (5 / 2) < t →
        let h_t := contHbarOsc (4 / 5) (17 / 20) κ t
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2)) := by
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
      (∀ t : ℝ, t_cross < t →
        let h_t := contHbarOsc h0 hTgt κ t
        c_cluster < h_t ∧ h_t < c_true ∧
        (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 (c_true - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_true - h_t) 0 τ).re ^ 2) ∧
      (∀ h_trapped : ℝ, h_trapped < c_cluster →
        (twoOscAmpQuat 1 1 (c_cluster - h_trapped) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_trapped) 0 τ).re ^ 2) := by
    intro h0 c_cluster h_sep hTgt c_true κ τ h0c hcs hst htc hκ hτ
    have hosc := (thm2_partB.2.1 h0 hTgt hTgt κ hκ (by linarith) le_rfl).2.2.2.2.2
      h_sep (by linarith) hst
    refine ⟨hosc.1, fun t ht => ?_, fun h_trapped htr => (twoOscAmpQuat_phase_flip hτ).1.mpr htr⟩
    have hclear := hosc.2.2.2 t ht
    have hc_lt : c_cluster < contHbarOsc h0 hTgt κ t := lt_trans hcs hclear.1
    have ht_lt : contHbarOsc h0 hTgt κ t < c_true := lt_trans hclear.2.1 htc
    exact ⟨hc_lt, ht_lt,
      (twoOscAmpQuat_phase_flip hτ).2.2.mpr hc_lt,
      (twoOscAmpQuat_phase_flip hτ).1.mpr ht_lt⟩
  have htrap : ∀ (h0 α hCap c_cluster τ : ℝ) (bg : ℕ → ℝ) (n : ℕ),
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
  have hproxy : ∀ (κ τ : ℝ) (bg : ℕ → ℝ), 0 < κ → 0 < τ →
      hbarCrossTime (4 / 5) (17 / 20) (83 / 100) κ = (1 / κ) * Real.log (5 / 2) ∧
      (let h_mm2 := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) bg 2
       h_mm2 < 41 / 50 ∧
       (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).imI ^ 2 <
         (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).re ^ 2) ∧
      (∀ t : ℝ, (1 / κ) * Real.log (5 / 2) < t →
        let h_t := contHbarOsc (4 / 5) (17 / 20) κ t
        (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
        (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2) := by
    intro κ τ bg hκ hτ
    have htc : hbarCrossTime (4 / 5) (17 / 20) (83 / 100) κ = (1 / κ) * Real.log (5 / 2) := by
      unfold hbarCrossTime; norm_num
    have htr := htrap (4 / 5) (1 / 10) (17 / 20) (41 / 50) τ bg 2
      (by norm_num) (by norm_num) (by norm_num) (by omega) (by norm_num) hτ
    have hw := hwin (4 / 5) (41 / 50) (83 / 100) (17 / 20) (9 / 10) κ τ
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) hκ hτ
    refine ⟨htc, htr, fun t ht => ?_⟩
    have h := hw.2.1 t (by rw [htc]; exact ht)
    exact ⟨h.2.2.1, h.2.2.2⟩
  exact ⟨twoOscAmpQuat_common_mode_cancel, hdiff, hwin, htrap, hproxy⟩

/-! ### Registered Headline Theorem 2 (`.rooted`, Rung 0) -/

/-- **Michaelis–Menten Headroom Trapping Envelope, Continuous-Time Bounded-Target Homeostatic
Oscillator ODE & Differential vs. Common-Mode-Blind `S³ ⊂ ℍ` `loheRHS` Recruitment Dichotomy**
(Rung 0, `.rooted` via `Foundation.Rung0.loheRHS` and `MotherPrimitive.motherEnergy`).

Proves:
- **(a)** Exact per-step Michaelis–Menten headroom attenuation `headroomFactor ∈ (0, 1)`, ceiling
  stagnation `headroomFactor h (h + Δ) hCap → 0` as `h → hCap⁻`, uniform `bg`-independent
  finite-horizon trapping envelope
  `smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α)^n` for EVERY stream
  `bg : ℕ → ℝ` and every `n ≥ 1`, strict separation against `linearEmaBgHbarTraj` for `bg > hCap`,
  and rational proxy instantiation motivated by `d436` seed `43616` (`h0 = 4/5, hCap = 17/20,
  α = 1/10, bg = 1, h_sep = 83/100, n = 2`).
- **(b)** Smooth saturating bounded target `smoothBoundedTarget ∈ [hFloor, hCap)` globally with
  limit `hCap`; continuous-time bounded-target homeostatic oscillator `contHbarOsc` solving
  `dh/dt = κ * (hTgt - h)` with zero overshoot (`< hTgt ≤ hCap`), strict monotonicity, `Tendsto → hTgt`,
  exact explicit crossing time `hbarCrossTime > 0` with earliest-entry necessity and permanent
  clearance; and exact instantaneous velocity dominance `velHeadroomMM < velBoundedTarget` with
  ratio `1 + (hCap - h) / (bg - h) ∈ (1, 2)` and right-limit `2` as `bg → hCap⁺`.
- **(c)** Exact geometric dichotomy on the positive abelian `S¹` quarter-circle slice of `S³ ⊂ ℍ`
  under `Foundation.Rung0.loheRHS` and flat-ambient bilinear `MotherPrimitive.motherEnergy`
  (`twoOscMotherEnergy`): active-vs-active common-mode cancellation
  `twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) τ = twoOscAmpQuat r1 r2 c1 c2 τ` vs. stored-register
  against unshifted spare oscillator `twoOscAmpQuat 1 1 (c - h) 0` (exact `loheRHS` ODE, exact
  `twoOscMotherEnergy` dissipation `-‖loheRHS‖²`, `t = 0` velocity `(c - h) / (2 * √2)`, exact
  phase flip at `h = c` separating false merge `h < c`, static neutrality `h = c`, and clean spare
  recruitment `c < h`); combined separation-window certificate `c_cluster < h_sep < hTgt < c_true`
  coupling Part `(b)`'s oscillator into permanent zero-collapse / zero-duplicate recruitment vs.
  Part `(a)`'s trapping envelope forcing guaranteed false merge in `loheRHS`, instantiated at the
  Seed-`43616`-motivated rational proxy (`hbarCrossTime = (1 / κ) * log (5 / 2)`). -/
theorem headroom_trapping_dichotomy_and_continuous_hbar_oscillator_stability :
    -- (a) Michaelis–Menten Headroom Trapping Envelope (d436 M3 Seed 43616 Autopsy)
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
          (nhdsWithin hCap (Set.Iio hCap)) (nhds 0)) ∧
      (∀ (h0 α hCap : ℝ) (bg : ℕ → ℝ) (n : ℕ),
        h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
        smoothDampedBgHbarTraj h0 α hCap bg n < hCap - (hCap - h0) * (1 - α) ^ n) ∧
      (∀ (h0 α hCap bg : ℝ) (n : ℕ),
        h0 < hCap → 0 < α → α < 1 → hCap < bg → 1 ≤ n →
        hCap - (hCap - h0) * (1 - α) ^ n < linearEmaBgHbarTraj h0 α bg n ∧
        (∀ h_sep : ℝ,
          hCap - (hCap - h0) * (1 - α) ^ n ≤ h_sep →
          h_sep < linearEmaBgHbarTraj h0 α bg n →
          smoothDampedBgHbarTraj h0 α hCap (fun _ => bg) n < h_sep ∧
          h_sep < linearEmaBgHbarTraj h0 α bg n)) ∧
      (headroomFactor (4 / 5) 1 (17 / 20) = 1 / 5 ∧
       smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 1 = 201 / 250 ∧
       smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) (fun _ => 1) 2 < 1619 / 2000 ∧
       (1619 / 2000 : ℝ) < 83 / 100 ∧
       (83 / 100 : ℝ) < 419 / 500 ∧
       linearEmaBgHbarTraj (4 / 5) (1 / 10) 1 2 = 419 / 500))) ∧
    -- (b) Continuous-Time Bounded-Target Homeostatic Oscillator ODE (Stage S6 Cure) & Velocity Advantage
    (((∀ (hFloor hCap c : ℝ), hFloor < hCap → 0 < c →
        (∀ bg : ℝ, hFloor ≤ smoothBoundedTarget hFloor hCap bg c ∧
          smoothBoundedTarget hFloor hCap bg c < hCap) ∧
        (∀ bg1 bg2 : ℝ, hFloor ≤ bg1 → bg1 < bg2 →
          smoothBoundedTarget hFloor hCap bg1 c < smoothBoundedTarget hFloor hCap bg2 c) ∧
        Tendsto (fun bg : ℝ => smoothBoundedTarget hFloor hCap bg c) atTop (nhds hCap)) ∧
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
          (nhdsWithin hCap (Set.Ioi hCap)) (nhds 2)))) ∧
    -- (c) Differential S³ ⊂ ℍ loheRHS Recruitment vs. Common-Mode Blindness & Separation-Window Certificate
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
        (∀ t : ℝ, t_cross < t →
          let h_t := contHbarOsc h0 hTgt κ t
          c_cluster < h_t ∧ h_t < c_true ∧
          (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 (c_cluster - h_t) 0 τ).imI ^ 2 ∧
          (twoOscAmpQuat 1 1 (c_true - h_t) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 (c_true - h_t) 0 τ).re ^ 2) ∧
        (∀ h_trapped : ℝ, h_trapped < c_cluster →
          (twoOscAmpQuat 1 1 (c_cluster - h_trapped) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 (c_cluster - h_trapped) 0 τ).re ^ 2)) ∧
      (∀ (h0 α hCap c_cluster τ : ℝ) (bg : ℕ → ℝ) (n : ℕ),
        h0 < hCap → 0 < α → α < 1 → 1 ≤ n →
        hCap - (hCap - h0) * (1 - α) ^ n ≤ c_cluster → 0 < τ →
        let h_mm := smoothDampedBgHbarTraj h0 α hCap bg n
        h_mm < c_cluster ∧
        (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).imI ^ 2 <
          (twoOscAmpQuat 1 1 (c_cluster - h_mm) 0 τ).re ^ 2) ∧
      (∀ (κ τ : ℝ) (bg : ℕ → ℝ), 0 < κ → 0 < τ →
        hbarCrossTime (4 / 5) (17 / 20) (83 / 100) κ = (1 / κ) * Real.log (5 / 2) ∧
        (let h_mm2 := smoothDampedBgHbarTraj (4 / 5) (1 / 10) (17 / 20) bg 2
         h_mm2 < 41 / 50 ∧
         (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).imI ^ 2 <
           (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_mm2) 0 τ).re ^ 2) ∧
        (∀ t : ℝ, (1 / κ) * Real.log (5 / 2) < t →
          let h_t := contHbarOsc (4 / 5) (17 / 20) κ t
          (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).re ^ 2 <
            (twoOscAmpQuat 1 1 ((41 / 50 : ℝ) - h_t) 0 τ).imI ^ 2 ∧
          (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).imI ^ 2 <
            (twoOscAmpQuat 1 1 ((9 / 10 : ℝ) - h_t) 0 τ).re ^ 2)))) :=
  ⟨thm2_partA, thm2_partB, thm2_partC⟩

end HeadroomTrappingAndContinuousOscillator

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS — BOTH `.rooted`)
    ============================================================================ -/

def node_correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape : NodeMeta :=
  { decl := ``correlated_byzantine_pooling_pareto_frontier_and_cross_agreement_escape,
    rung := 0, kind := .proven, root := .rooted,
    title := "CORRELATED-BIAS BYZANTINE POOLING PARETO FRONTIER, UNIVERSAL MONOTONE SINGLE-SECTOR IMPOSSIBILITY, LINEAR GRAM-LOCKSTEP REPULSION & GROUNDED-ANCHOR MAJORITY LAW ON FULL 4-TARGET S^3 SUBSET H LOHERHS (LOHERHS + flat-ambient bilinear MotherPrimitive.motherEnergy representation quatBondEnergy; Parts (a)-(b) are finite-dimensional algebra/analysis and Part (c)'s loheFourTargetCurve great-circle arc in span{unbiasedMidQuat4, D} under full 4-target quaternion drive D preserves score order verbatim; rational proxy parameters motivated by d436 M2 & D6) - proves: (a) simplex-verified 2-donor pooling twoDonorWeights3 = ![1/2, 1/2, 0] on sectorScore3 (constErr3 eps) has exact topMargin4 = 1 - (3/2)*eps for 0 <= eps (positive iff eps < 2/3, 0 at 2/3), strictly tighter than 3-donor equalWeights3 (eps < 3/4), so on the entire band eps in (2/3, 3/4) 3-donor equal pooling strictly succeeds while 2-donor fails (at eps = 7/10: +1/15 vs -1/20); UNIVERSAL MONOTONE SINGLE-SECTOR NO-GO THEOREM: for EVERY eps > 2/3, EVERY 6-donor self-consistency profile tau with common Byzantine score tau_b beating or tying at least one non-colliding honest donor (tau 1 <= tau_b or tau 2 <= tau_b), and EVERY nonnegative Monotone f : R -> R with 0 < sum f (tau j), monoScoreWeights f tau is simplex-valid yet topMargin4 (pooledScore (sectorScoreByz6 (constErr3 eps)) (monoScoreWeights f tau)) < 0 strictly (with exact sharpness tie 0 at eps = 2/3 on overlapTau6 = ![1, 1, 2/5, 1/2, 1/2, 1/2] under 1_{x >= 3/4}); specializes on overlapTau6 at eps = 7/10 proving equalWeights6 = -7/15, every binary threshold tau_min <= 1 and every power p : Nat is simplex-valid yet fails with topMargin4 < 0, and every threshold 1/2 < tau_min <= 1 on clean 3-donor cohOverlapTau3 = ![1, 1, 2/5] collapses to twoDonorWeights3 (-1/20); (b) two pure-geometry escapes beyond single-sector self-consistency: (b1) zero-verifier linear Gram-lockstep repulsion lockstepRowSum evaluates to 2*(1-eps)^2 + 3*eps (honest 0), 2*(1-eps)^2 (honest 1, 2), and 2 + eps (Byzantine 3, 4, 5) with gaps 2*eps*(1-eps), eps*(5-2*eps) and exact midpoint 2 + eps^2 equidistant by eps*(1-eps), so for every eps, gamma_lock with 2*(1-eps)^2 + 3*eps < gamma_lock < 2 + eps (forcing 0 < eps < 1, with midpoint 2 + eps^2 valid for all eps in (0, 3/4)), gramAntiCollusionWeights has denominator 3, lies on the simplex, equals hybridWeights6, reduces to equalWeights3, and achieves topMargin4 = 1 - (4/3)*eps (> 0 for eps < 3/4) regardless of tau, paired with the exact eps = 0 symmetry converse (lockstepRowSum = 2 identically for all 6 donors; topMargin4 = 0 for every gamma_lock : R, returning equalWeights6 for 2 < gamma_lock and 0 for gamma_lock <= 2); (b2) grounded-anchor residual meanAnchorScore with clean anchors (m_bad = 0, 1 <= m_good) breaks the eps = 0 symmetry (margin +1 at gamma_anc = 1/2) and recovers hybridWeights6 for all eps, gamma_anc with 0 < gamma_anc <= 1 - eps; under corrupt anchors (0 <= eps, 0 < m_good + m_bad), all 3 honest donors strictly beat all 3 Byzantine donors iff m_bad < m_good*(1-eps), with every gamma_anc in (m_bad/m, m_good*(1-eps)/m] recovering simplex-valid hybridWeights6 and margin 1 - (4/3)*eps; proves exact m = 2 (1, 1) collapse for every eps > 0 (honest 1, 2 score (1-eps)/2 < 1/2 Byzantine, forcing topMargin4 < 0 for every nonnegative Monotone f whenever eps > 2/3) and explicit instantiations at eps = 1/2 (m = 4 (3, 1) rescues m = 2 at gamma_anc = 5/16 with +1/3) vs eps = 7/10 (m = 4 (3, 1) gives 9/40 < 1/4 and fails for every Monotone f, whereas m = 5 (4, 1) gives 1/5 < 6/25 < 19/50 and rescues at gamma_anc = 11/50 with +1/15); and (c) full 4-target S^3 subset H loheRHS + global Lyapunov quatBondEnergy coupling at eps = 7/10: every nonnegative Monotone f on overlapTau6 yields unit score sum, exact loheRHS ODE, strict global dissipation -||loheRHS||^2 < 0, and fails target-0 steady-state dominance, whereas BOTH gramAntiCollusionWeights (gamma_lock = 5/2) and grounded anchors (m_good = 4, m_bad = 1, gamma_anc = 11/50) equal hybridWeights6, yield score ![3/10, 7/30, 7/30, 7/30], strictly dissipate quatBondEnergy (q t) D, achieve +1/15 > 0 initial target-vs-rival velocity margins against all 3 rivals (+1/20 true, -1/60 rivals, probe energy rate -1/20), and converge to 9/sqrt(228) > 1/2 > 7/sqrt(228)",
    paper := "CorrelatedByzantineFrontierAndHeadroomStability.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; d436 Stage S5 M2 & D6" }

def node_headroom_trapping_dichotomy_and_continuous_hbar_oscillator_stability : NodeMeta :=
  { decl := ``headroom_trapping_dichotomy_and_continuous_hbar_oscillator_stability,
    rung := 0, kind := .proven, root := .rooted,
    title := "MICHAELIS-MENTEN HEADROOM TRAPPING ENVELOPE, CONTINUOUS-TIME BOUNDED-TARGET HOMEOSTATIC OSCILLATOR ODE & DIFFERENTIAL VS. COMMON-MODE-BLIND S^3 SUBSET H LOHERHS RECRUITMENT DICHOTOMY (LOHERHS + flat-ambient bilinear identical-site non-unitary-diagonal MotherPrimitive.motherEnergy representation twoOscMotherEnergy on positive abelian S^1 quarter-circle slice {⟨a1, a2, 0, 0⟩} subset S^3 subset H; Parts (a)-(b) are deterministic scalar discrete/continuous familiarity dynamics; adiabatic frozen-h separation in Part (c); rational proxy parameters motivated by d436 M3 seed 43616) - proves: (a) reusing Wave 18's smoothDampedBgHbarStep and smoothDampedBgHbarTraj alongside uncapped linearEmaBgHbarStep/Traj: exact recurrence of linearEmaBgHbarTraj, exact per-step attenuation 0 < headroomFactor h bg hCap < 1 with smoothDampedBgHbarStep h alpha bg hCap - h = headroomFactor * (linearEmaBgHbarStep - h) (strict lag for alpha > 0), ceiling-approach stagnation headroomFactor h (h + Delta) hCap -> 0 as h -> hCap-, uniform bg-independent finite-horizon trapping envelope smoothDampedBgHbarTraj h0 alpha hCap bg n < hCap - (hCap - h0)*(1 - alpha)^n for EVERY stream bg : Nat -> R and every n >= 1 (h0 < hCap, 0 < alpha < 1), strict separation against linearEmaBgHbarTraj whenever hCap < bg across any h_sep in [envelope, linearEma), and Seed-43616-motivated rational proxy instantiation (h0 = 4/5, hCap = 17/20, alpha = 1/10, bg = 1, h_sep = 83/100, n = 2: headroomFactor = 1/5, step 1 = 201/250, step 2 < 1619/2000 < 83/100 < 419/500 = linearEma); (b) smooth saturating target smoothBoundedTarget in [hFloor, hCap) globally for all bg : R, strictly increasing on [hFloor, infinity), Tendsto -> hCap as bg -> +infinity; continuous-time bounded-target homeostatic oscillator contHbarOsc h0 hTgt kappa t = hTgt + (h0 - hTgt)*exp(-kappa*t) solving exact ODE HasDerivAt (contHbarOsc ...) (kappa*(hTgt - contHbarOsc ... t)) t with zero overshoot (h0 <= h(t) < hTgt <= hCap for t >= 0), strict monotonicity, Tendsto -> hTgt, explicit crossing time hbarCrossTime = (1/kappa)*log((hTgt - h0)/(hTgt - h_sep)) > 0 with exact crossing, earliest-entry necessity (t < t_cross -> h(t) < h_sep), and permanent clearance (t_cross < t -> h_sep < h(t) < hTgt <= hCap); instantaneous velocity dominance velHeadroomMM < velBoundedTarget for all h < hCap < bg, kappa > 0 with exact ratio 1 + (hCap - h)/(bg - h) in (1, 2) and right-limit Tendsto -> 2 as bg -> hCap+; and (c) exact S^1 subset S^3 subset H loheRHS geometric dichotomy via twoOscAmpQuat and twoOscMotherEnergy: active-vs-active common-mode cancellation twoOscAmpQuat r1 r2 (c1 - h) (c2 - h) tau = twoOscAmpQuat r1 r2 c1 c2 tau identically vs stored-register against unshifted spare oscillator twoOscAmpQuat 1 1 (c - h) 0 (unit norm, imJ = imK = 0, exact loheRHS ODE, exact twoOscMotherEnergy dissipation -||loheRHS||^2 strictly < 0 when c != h and static loheRHS = 0 at h = c, t = 0 stored-register velocity (c - h)/(2*sqrt(2)), and exact phase-flip iff equivalences for tau > 0: false merge h < c, neutrality h = c, clean spare recruitment c < h); combined separation-window certificate for h0 < c_cluster < h_sep < hTgt < c_true proving contHbarOsc holds h_t in (c_cluster, c_true) for all t > hbarCrossTime (simultaneous spare recruitment on c_cluster and stored retention on c_true in loheRHS) while any smoothDampedBgHbarTraj trapped by Part (a)'s envelope below c_cluster forces guaranteed false merge in loheRHS for arbitrary bg, instantiated at the Seed-43616-motivated proxy (h0 = 4/5, c_cluster = 41/50, h_sep = 83/100, hTgt = hCap = 17/20, c_true = 9/10, exact crossing time (1/kappa)*log(5/2))",
    paper := "CorrelatedByzantineFrontierAndHeadroomStability.lean; EquivarianceBlindSpotAndHomeostaticTailStability.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; d436 Stage S5 M3" }

end Foundation.Rung0.CorrelatedByzantineFrontierAndHeadroomStability
