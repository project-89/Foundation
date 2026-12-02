/-
Rung 0 (substrate) — RESTING-RING WINNER-TAKE-ALL FIDELITY & INITIAL-RATIO UPSET ELIMINATION, AND
LINEAR-OPERATOR / SCORE-LEVEL RIVAL CANCELLATION & BINARY COHERENCE-GATED POOLING
(Wave 19 formalization motivated by the Stage S4 `d435` discoveries `M1` and `M3`).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted objects reached directly by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`resting_ring_wta_fidelity_and_ratio_upset_elimination`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (a1): exact global continuous-time
    two-oscillator competition ODE on the positive abelian `S¹` quarter-circle slice
    `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`,
    `HasDerivAt (twoOscAmpQuat r1 r2 g1 g2) (loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ) (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))) τ`
    starting from `(r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0)`, paired with a flat-ambient
    bilinear `MotherPrimitive.motherEnergy` representation via `twoOscMotherEnergy`, combined with
    Part (b)'s continuous resting-ring gap ODE `restingGapRadius` for arbitrary `0 < r_bg0` and
    `r_rest < r_win`, and paired with the exact `r_rest = 0` projective scale-invariance non-erasure
    converse and composed upset persistence).
  - Theorem 2 (`cross_sector_covariance_rival_cancellation_and_hybrid_pooling`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (c2)–(c3): exact global continuous-time
    **full 4-target** `S³ ⊂ ℍ` Lohe ODE `HasDerivAt q (loheRHS (q t) (-D)) t` starting from
    the unbiased 4-target uniform superposition `unbiasedMidQuat4 = (1/2) • ∑ y, qBasis y` under the
    full 4-target quaternion drive `fourTargetDrive s = ∑ y, s y • qBasis y` built directly from
    `sectorScore3`, `sectorScoreByz6`, `pooledScore`, `equalWeights6`, `aggWeights6`, `powerWeights`,
    and `binaryGateWeights`, paired with a flat-ambient bilinear `MotherPrimitive.motherEnergy`
    representation via `quatBondEnergy` for BOTH global `t`-universal Lohe Lyapunov driving-energy
    dissipation `d/dt quatBondEnergy (q t) D = -‖loheRHS (q t) (-D)‖² ≤ 0` AND initial (`t = 0`)
    true-target probe alignment energy `quatBondEnergy (q t) (qBasis 0)`).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed:**
  `MotherPrimitive.motherEnergy` (flat-ambient bilinear `procrustesBondCoupling` polarization in
  `quatBondEnergy` and `twoOscMotherEnergy`), `BridgeLohe` (`loheRHS`, `loheRHS_eq_neg_tangentProj`),
  `SpineSU2` (`qI`), `ChiralStrategyAndGaugeComposition` (`procrustesBondCoupling`, `procrustesConn`,
  `colVec`, `embedRectToComplex`, `procrustes_gauge_transport_exact_optimality_and_noncommutativity`),
  and `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`).

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; both genuinely `.rooted` onto
`Foundation.Rung0.loheRHS` with flat-ambient bilinear `MotherPrimitive.motherEnergy` representations;
zero `sorry`, zero custom axioms, zero existential witness erasure):

1. **Resting-Ring Winner-Take-All Fidelity, Sharp Finite-Horizon Upset Threshold & Exponential
   Prior-Winner Erasure vs. `r_rest = 0` Scale-Invariance Non-Erasure
   (`resting_ring_wta_fidelity_and_ratio_upset_elimination`,
   `.rooted` via `Foundation.Rung0.loheRHS`; deterministic, no Rayleigh probability measure):**
   - **(a) Exact Finite-Horizon Initial-Ratio Upset Equivalence in Continuous-Time `S¹ ⊂ S³ ⊂ ℍ` `loheRHS`:**
     - **(a1) Global ODE on Positive `S¹` Slice, Bilinear `motherEnergy` Dissipation & Exact Upset Equivalence:**
       Defines `twoOscAmpQuat r1 r2 g1 g2 τ` on the abelian positive `S¹` quarter-circle slice
       `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ` starting at
       `⟨r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0⟩` for arbitrary positive initial amplitudes
       `r1 > 0, r2 > 0`, proving `(q τ).imJ = 0 ∧ (q τ).imK = 0`, unit norm `‖q τ‖ = 1` for all
       `τ : ℝ`, exact upstream ODE
       `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ`, exact speed
       `‖loheRHS ...‖ = (g1 - g2) * a1(τ) * a2(τ)`, exact bilinear `twoOscMotherEnergy` dissipation
       rate `-(g1 - g2)^2 * (q τ).re^2 * (q τ).imI^2 = -‖loheRHS ...‖^2 < 0` (`g2 < g1`), AND the
       exact finite-horizon lead/upset equivalences for EVERY `T > 0`:
       `(q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T) ↔
         Real.log (r2 / r1) < (g1 - g2) * T ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2`,
       and `(q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1`.
     - **(a2) Tight Zero-Upset Resting-Ring Band Law, Boundary Tie/Sharpness Converse & Vanishing Limit:**
       Whenever `0 < δ < r_rest` (`η = δ / r_rest ∈ (0, 1)`) and both `r1, r2 ∈ [r_rest - δ, r_rest + δ]`,
       both ordered ratios satisfy `r2 / r1 ≤ (r_rest + δ) / (r_rest - δ) = (1 + η) / (1 - η)` and
       `r1 / r2 ≤ (r_rest + δ) / (r_rest - δ)`. Hence for EVERY drive gap
       `g1 - g2 > ringUpsetThreshold η T := (1 / T) * Real.log ((1 + η) / (1 - η)) > 0` (exact
       infimum upset-free gap), EVERY pair `(r1, r2)` in the ring strictly leads with the true winner
       at horizon `T` and keeps the lead permanently for all `τ ≥ T` in both orders `(r1, r2)` and
       `(r2, r1)` (zero upsets!). Conversely, `ringUpsetThreshold η T` is **strictly sharp** on
       `[r_rest - δ, r_rest + δ]`: at the boundary pair `(r_rest - δ, r_rest + δ)`, an upset occurs
       at `T` if and only if `g1 - g2 < ringUpsetThreshold η T`, and an exact tie
       `(q T).re ^ 2 = (q T).imI ^ 2` holds at `g1 = g2 + ringUpsetThreshold η T`. Moreover, for
       every `T > 0`, `Tendsto (fun η => ringUpsetThreshold η T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0)`.
     - **(a3) Explicit Unbounded-Ratio Upset Witness (`upsetR1`, ZERO `∃`):**
       Defines `upsetR1 r2 Δ T := r2 / (2 * Real.exp (Δ * T))` (`0 < upsetR1 < r2 / 2 < r2` for all
       `r2 > 0, g2 < g1, T > 0`, half of the exact tie amplitude `r2 * exp(-Δ * T)`), proving that
       for ANY arbitrarily large drive gap `Δ = g1 - g2 > 0` and ANY finite horizon `T > 0`, starting
       from `(upsetR1 r2 Δ T, r2)` yields exact `(q T).re ^ 2 = 1 / 5 < 4 / 5 = (q T).imI ^ 2` —
       the inferior runner-up strictly leads at `T`.
     - **(a4) Concrete Rational Proxy Dispersion Instantiation (motivated by `d435` vs. `OldGap`):**
       Proves exact threshold separations for BOTH the `η = 1/5` ring (`(1 + 1/5)/(1 - 1/5) = 3/2`,
       strictly `> 6×` lower gap threshold than the `15`-to-`1` proxy ratio:
       `6 * ringUpsetThreshold (1/5) T < (1 / T) * Real.log 15`) AND the concrete rational proxy band
       `r_rest = 1/40, δ = 1/100` (`η = 2/5`, ratio `7/3`, strictly `> 3×` lower threshold:
       `3 * ringUpsetThreshold (2/5) T < (1 / T) * Real.log 15`), and exhibits the separating drive
       `(g1, g2) = (1 / T, 0)` where EVERY pair in either resting ring wins at horizon `T` in both
       orders while for every `r_rest > 0` the `15`-to-`1` proxy pair `(r_rest / 15, r_rest)` strictly loses.
   - **(b) Exact Continuous Resting-Ring Gap ODE, General Two-Radius Prior-Winner Erasure &
     `r_rest = 0` Projective Scale-Invariance Non-Erasure Converse:**
     - **(b1) Global Radial Relaxation Law & Earliest-Entry Necessity of `gapClearTime`:**
       Defines `restingGapRadius r_rest lam r0 t := r_rest + (r0 - r_rest) * Real.exp (-lam * t)`
       for `r_rest > 0, lam > 0, r0 > 0`, proving `restingGapRadius ... 0 = r0`, exact linear ODE
       `HasDerivAt (restingGapRadius r_rest lam r0) (-lam * (restingGapRadius r_rest lam r0 t - r_rest)) t`,
       strict positivity and `[min r_rest r0, max r_rest r0]` invariance for all `t ≥ 0` (never hits
       the `r = 0` phase singularity), unique global fixed point `r_rest`, global convergence
       `Tendsto ... atTop (nhds r_rest)`, exact exponential residual decay
       `|restingGapRadius r_rest lam r0 t - r_rest| = |r0 - r_rest| * Real.exp (-lam * t)`, AND
       earliest-entry necessity: whenever `0 < δ < |r0 - r_rest|` and `t < gapClearTime r_rest lam r0 δ`,
       `δ < |restingGapRadius r_rest lam r0 t - r_rest|` (outside the band strictly before `gapClearTime`).
     - **(b2) General Two-Radius Clearance Time `max (gapClearTime ... r_win) (gapClearTime ... r_bg0)`
       Coupled Into Part (a) `loheRHS`:**
       Defines `gapClearTime r_rest lam r0 δ := max 0 (Real.log (|r0 - r_rest| / δ) / lam)` (ZERO `∃`),
       proving for EVERY prior winner `r_win > r_rest`, EVERY arbitrary positive background initial
       radius `r_bg0 > 0` (including suppressed `r_bg0 < r_rest - δ`, with `r_bg0 = r_rest` as an
       immediate specialization), ring half-width `0 < δ < r_rest`, decay rate `lam > 0`, horizon
       `T > 0`, and tight drive gap `g1 - g2 > ringUpsetThreshold (δ / r_rest) T`: both trajectories
       stay strictly positive for all `t ≥ 0`, `restingGapRadius r_rest lam r_rest t = r_rest`,
       `restingGapRadius r_rest lam r_win t - r_rest = (r_win - r_rest) * Real.exp (-lam * t) > 0`,
       and for ALL gap durations `t ≥ max (gapClearTime r_rest lam r_win δ) (gapClearTime r_rest lam r_bg0 δ)`,
       BOTH post-gap radii reside permanently in `[r_rest - δ, r_rest + δ]`, guaranteeing upset-free
       `S¹ ⊂ S³ ⊂ ℍ` `loheRHS` lead for ALL `τ ≥ T` in BOTH orderings `(r_bg_post, r_win_post)` and
       `(r_win_post, r_bg_post)` at the same tight threshold as `(a2)`.
     - **(b3) Exact `r_rest = 0` Projective Scale-Invariance Non-Erasure Converse & Upset Persistence:**
       Proves positive radial scale invariance `twoOscAmpQuat (c * r1) (c * r2) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ`
       for all `c > 0`, and consequently for `r_rest = 0` linear decay (`restingGapRadius 0 lam r t = r exp(-lam t)`),
       for ALL `r1 > 0, r2 > 0, lam, g1, g2, t, τ : ℝ`:
       `restingGapRadius 0 lam r2 t / restingGapRadius 0 lam r1 t = r2 / r1` and
       `twoOscAmpQuat (restingGapRadius 0 lam r1 t) (restingGapRadius 0 lam r2 t) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ`,
       AND composes directly with Part `(a3)`'s witness `upsetR1` to show that at `r_rest = 0`, for
       EVERY gap duration `t : ℝ`, the upset `(q T).re ^ 2 = 1 / 5, (q T).imI ^ 2 = 4 / 5` persists
       unchanged — proving why `r_rest > 0` is structurally required to break projective scale invariance
       and erase prior-winner ratio advantage.

2. **Linear-Operator / Score-Level Cross-Sector Rival Cancellation, Concentration Threshold & Power
   Instances, Binary Coherence-Gated Byzantine Exclusion & Full 4-Target Drive `S³` `loheRHS` Flow
   (`cross_sector_covariance_rival_cancellation_and_hybrid_pooling`,
   `.rooted` via `Foundation.Rung0.loheRHS`):**
   - **(a) Definitional Outer-Product Readout Bridge & Decorrelated Rival Cancellation (`K = 3` Super-Majority Rescue):**
     - Proves exact linear-operator pooling reduction
       `((∑ k, w k • M k) *ᵥ x) y = pooledScore (fun k => (M k) *ᵥ x) w y` for arbitrary
       `M : Fin K → Matrix (Fin 4) (Fin n) ℝ`, weights `w`, and query `x` (definitional linearity of
       `*ᵥ`), plus unit-query (`dotProduct x x = 1`) outer-product readout
       `(∑ k, w k • sectorReadoutOp scores x k) *ᵥ x = pooledScore scores w`.
     - Proves for symmetric error `ε` on `sectorScore3 (constErr3 ε)` that equal pooling
       `equalWeights3 = ![1/3, 1/3, 1/3]` gives true score `1 - ε`, every rival `ε / 3`, and exact
       margin `1 - (4/3) * ε`, with sharp threshold `0 < topMargin4 ↔ ε < 3/4` (`0` at `3/4`,
       `< 0` for `ε > 3/4`), rescuing every super-majority error regime `ε ∈ (1/2, 3/4)` where all
       `3` individual donors strictly fail (`topMargin4 = 1 - 2 * ε < 0`); instantiated at `ε = 3/5`.
   - **(b) Exact Unit-Sum Concentration Ceiling, Parametric `powerWeights` Collapse & Concentration Threshold (`w0* = 15/19`, real-exponent crossing `p* = log₂(15/2) ≈ 2.907`):**
     - Proves for EVERY `ε, w : Fin 3 → ℝ`: `0 < topMargin4 (pooledScore (sectorScore3 ε) w) ↔
       ∀ k : Fin 3, w k * ε k < ∑ j, w j * (1 - ε j)`, and for unit-sum weights `∑ j, w j = 1` with
       `0 < ε k`, proves BOTH the implicit ceiling `(1 - ∑ j, w j * ε j) / ε k` AND its exact
       `w k`-isolated equivalence `(1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k)`
       (`≤ w k → topMargin4 ≤ 0`, `< w k → topMargin4 < 0`).
     - Proves the **parametric `Fin 3` `powerWeights` simplex & asymptotic over-sharpening collapse law**:
       for arbitrary `τ : Fin 3 → ℝ` with `0 ≤ τ 1, 0 ≤ τ 2, τ 1 < τ 0, τ 2 < τ 0`: for every `p : ℕ`,
       `0 < ∑ j, (τ j)^p` and `powerWeights τ p` is a valid probability simplex vector (`∀ j, 0 ≤ w j`
       and `∑ j, w j = 1`), `powerWeights τ p 0 → 1` (`powerWeights τ p 1, 2 → 0`), and for EVERY
       `ε : Fin 3 → ℝ` with `1 / 2 < ε 0`, `topMargin4 (pooledScore (sectorScore3 ε) (powerWeights τ p))`
       converges as `p → ∞` to `1 - 2 * ε 0 < 0` (inevitably destroying cross-donor cancellation for
       sufficiently large `p`).
     - Instantiates on `heteroErr3 = ![11/20, 3/5, 13/20]` with explicit full simplex verification AND
       discloses the concentration threshold: for the symmetric concentration family
       `![w0, (1 - w0)/2, (1 - w0)/2]` (`0 ≤ w0`), margin is positive **iff `w0 < 15 / 19`**
       (`aggWeights3` at `w0 = 9/10 > 15/19` gives `-21/400`); on `cohTau3 = ![1, 1/2, 1/2]`, the
       continuous real-exponent crossing derived from the kernel-proved `w0 < 15/19` iff is
       `p* = log₂(15/2) ≈ 2.907`, with Lean verifying the exact discrete instances `p = 1` (`+11/80`),
       `p = 2` (`+7/120`), `p = 3` (`-1/200`), and `p = 4` (`-17/360`, weights `![8/9, 1/18, 1/18]`)
       plus the asymptotic `p → ∞` collapse law in `powerWeights_parametric_collapse`, while
       `equalWeights3` achieves `+11/60`.
   - **(c) Parametric Binary Coherence-Gated Byzantine Exclusion, Universal Power-Weight Separation on `byzTau6Soft`, & Full 4-Target Drive `S³ ⊂ ℍ` `loheRHS` Flow:**
     - **(c1) Parametric Binary-Gate Rescue, Exact `τ_byz = 0` Caveat, & Universal All-`p` Separation on `byzTau6Soft`:**
       For arbitrary `ε : Fin 3 → ℝ`, `τ : Fin 6 → ℝ`, `τ_min : ℝ` with coherent positions `0, 1, 2`
       passing (`∀ k : Fin 3, τ_min ≤ τ (k.castAdd 3)`) and Byzantine positions `3, 4, 5` rejected
       (`∀ k : Fin 3, τ (Fin.natAdd 3 k) < τ_min`): proves exact positive denominator
       `∑ j, binaryGateIndicator τ τ_min j = 3`, full simplex membership, exact weight recovery
       `binaryGateWeights τ τ_min = hybridWeights6`, exact score reduction
       `pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min) = pooledScore (sectorScore3 ε) equalWeights3`,
       and universal rescue across every error profile in `(1/2, 3/4)^3` (as well as every `ε` with
       `∀ k, ε k / 3 < 1 - (ε 0 + ε 1 + ε 2) / 3`).
       - On the `τ_byz = 0` profile `byzTau6 = ![1, 1/2, 1/2, 0, 0, 0]`, notes transparently that
         `p ∈ {1, 2}` already zeros out `τ_byz = 0` and rescues `sectorScoreByz6 heteroErr3` with
         `+11/80, +7/120` matching `cohTau3` (arithmetic; not kernel-stated for `Fin 6`), whereas
         `equalWeights6` (`-47/120`), `aggWeights6` (`-21/400`), and `powerWeights byzTau6 4`
         (`-17/360`) fail and `binaryGateWeights byzTau6 (1/4)` gives `+11/60`.
       - For the parametrized profile `![1, 1/2, 1/2, b, b, b]` (`b ≥ 0`) on `heteroErr3` with
         `τ_min = 1/4`, `p = 2` rescues iff `b² < 7/240`, `p = 1` rescues iff `b < 11/120`, and
         `p = 0` and every `p ≥ 3` fail for all `b ≥ 0` (arithmetic; not kernel-stated), so binary
         gating strictly beats every `p ∈ ℕ` on the sub-threshold window
         `b ∈ (√(7/240), 1/4) ≈ (0.171, 0.25)`. On `byzTau6Soft = ![1, 1/2, 1/2, 1/5, 1/5, 1/5]`
         (`b = 1/5` inside this window), Lean kernel-proves the **all-`p` separation**:
         `binaryGateWeights byzTau6Soft (1/4) = hybridWeights6` still achieves **`+11/60 > 0`**,
         whereas `powerWeights byzTau6Soft p` is a valid simplex vector for every `p : ℕ`, yields
         `-1/8` at `p = 1` and `-13/648` at `p = 2`, and has **strictly negative margin
         `topMargin4 < 0` for EVERY `p : ℕ`** (low `p ∈ {0, 1, 2}` leaks Byzantine mass; high
         `p ≥ 3` over-concentrates donor `0`'s coherent-renormalized share past `w0* = 15/19`).
     - **(c2) Universal Constant-Drive `S³ ⊂ ℍ` `loheRHS` Great-Circle Arc under Full 4-Target Drive, Global Lyapunov Dissipation & Equilibrium Converse:**
       For EVERY `s : Fin 4 → ℝ` with `0 < ∑ y : Fin 4, s y`: constructs `loheFourTargetCurve s`
       as a great-circle arc in `span{unbiasedMidQuat4, D}` starting at
       `unbiasedMidQuat4 = (1/2) • ∑ y, qBasis y` under the full 4-target quaternion drive
       `D = fourTargetDrive s = ∑ y, s y • qBasis y`, proving `0 < ‖D‖`, `∀ t, ‖q t‖ = 1`, exact
       `∀ t, HasDerivAt q (loheRHS (q t) (-D)) t`, **global `t`-universal Lohe Lyapunov driving-energy
       dissipation** `∀ t, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t`,
       complete equilibrium dichotomy (strict `< 0` for all `t` whenever any `s i ≠ s j`, and converse
       `q t = unbiasedMidQuat4 ∧ loheRHS (q t) (-D) = 0` for all `t` whenever `∀ i j, s i = s j`),
       exact `t = 0` alignment velocities `s y - (∑ j, s j) / 4`, initial (`t = 0`) true-target probe
       energy rate `-(s 0 - (∑ j, s j) / 4)`, initial velocity margin
       `HasDerivAt (fun τ => ⟪q τ, qBasis 0⟫ - ⟪q τ, qBasis y⟫) (s 0 - s y) 0`, and exact full
       4-target steady-state limits `Tendsto (fun t => ⟪q t, qBasis y⟫) atTop (nhds (s y / ‖D‖))`
       with `(∀ r : Fin 3, s r.succ / ‖D‖ < s 0 / ‖D‖) ↔ 0 < topMargin4 s`.
     - **(c3) Five-Regime Full 4-Target Drive `S³ ⊂ ℍ` `loheRHS` Instantiation:**
       Builds all 5 trajectories directly from the score functions (`s_single`, `s_eq_byz`,
       `s_agg`, `s_pow4`, `s_hybrid`; note `s_pow4` is the `p = 4` instance on `byzTau6`, past `p*`),
       proving for ALL FIVE global `loheRHS` ODE + strict global Lyapunov driving-energy dissipation
       `-‖loheRHS (q t) (-D)‖² < 0` for all `t : ℝ`.
       The **general discriminator**, proved in `(c2)` for every `s` with `0 < ∑ y, s y`, compares
       target vs. rival: the `t = 0` velocity margin `s 0 - s y` and the steady-state order, which
       is equivalent to `0 < topMargin4 s`. Target-`0` initial velocity and target-`0` overlap `> 1/2`
       are **NOT** discriminators (`+1/5, +77/400, +23/120` exceed gated `+3/20`, and `9/√202,
       177/√70846, 159/√56570 > 1/2`, arithmetic; not kernel-stated). On these five instances:
       - In **all 4 failing regimes**, the initial true-vs-rival-1 velocity margin is strictly
         negative (`-1/10`, `-47/120`, `-21/400`, `-17/360 < 0`) and rival `1` ends strictly above
         target `0` (`9/√202 < 11/√202`, `24/√5930 < 71/√5930`, `177/√70846 < 198/√70846`,
         `159/√56570 < 176/√56570`);
       - Under **Binary-Gated Pooling (`s_hybrid`)**, all three initial true-vs-rival velocity
         margins are strictly positive (`+13/60, +1/5, +11/60 > 0`) and target `0` ends strictly
         above every rival (`11/√1010, 12/√1010, 13/√1010 < 24/√1010`).
       The rival-versus-`1/2` facts (where `1/2 = ⟪unbiasedMidQuat4, qBasis y⟫`, proved as the 4th
       conjunct of private lemma `fourTargetDrive_basics` [local name `hmid_in`], not exported as a
       separate headline `(c2)` conjunct) hold on these five instances: rival `1` rising (`+3/10,
       +41/120, +49/200, +43/180 > 0`) and ending above `1/2` (`1/2 < 11/√202, 71/√5930, 198/√70846,
       176/√56570`) is automatic for any strictly top-scoring rival when scores are non-negative, as
       here (`4·max² ≥ ∑ s²`); every rival falling (`-1/15, -1/20, -1/30 < 0`) and ending below
       `1/2` (`11/√1010, 12/√1010, 13/√1010 < 1/2 < 24/√1010`) guarantees success (reached here by
       balanced binary gating) but is **NOT** required for success (`powerWeights cohTau3 1` and `2`
       succeed at `+11/80, +7/120` while rival `1` still rises `+1/40, +7/60` and ends above `1/2`
       at `22/√1886, 44/√4850` — arithmetic; not kernel-stated).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by the
  Stage S4 `d435` forensic discoveries (`M1` and `M3`). No formal equivalence between these Lean
  definitions and any Python script, simulator, or empirical trace is proved here. Concrete
  rational constants (`r_rest = 1/40, δ = 1/100`, `η = 1/5`, `15`-to-`1`, `heteroErr3`, `byzTau6`,
  `byzTau6Soft`) are deterministic rational proxy parameters motivated by `d435` / `OldGap`.
- **Theorem 1 scope:**
  - Part (a) analyzes deterministic continuous-time two-oscillator competition on the positive abelian
    `S¹` quarter-circle slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ` governed by `Foundation.Rung0.loheRHS`
    with constant diagonal drives `(g1, g2)` starting from arbitrary positive radial amplitudes
    `(r1, r2)` projected to `S¹ ⊂ S³`. Multi-oscillator (`n > 2`) competition and explicit stochastic
    Rayleigh/Gaussian probability measures are outside Part (a); Part (a3) exhibits an explicit
    deterministic unbounded-ratio upset witness `upsetR1` (at half the tie amplitude `r2 exp(-Δ T)`),
    and Part (b3) composes it with `r_rest = 0` linear decay to show exact upset persistence.
  - `twoOscMotherEnergy` is a flat-ambient bilinear representation via the 2-site `MotherPrimitive.motherEnergy`
    (`procrustesBondCoupling` + `embedRectToComplex` applied to identical sites `![q, q]` and the
    non-unitary rank-2 real-diagonal coupling `procrustesConn (Matrix.diagonal ![g1, g2, 0, 0])`,
    not a unitary `SU(2)` gauge transport); its exact time derivative along `twoOscAmpQuat` is
    `-‖loheRHS‖² < 0`.
  - Part (b) analyzes deterministic linear radial relaxation `dr/dt = -λ(r - r_rest)` as external
    scalar amplitude dynamics separate from the unit-sphere `loheRHS` flow, coupling them explicitly
    by passing post-gap radii into Part (a)'s `loheRHS` competition, and explicitly proving in
    Part (b3) that projective radial scale invariance causes `r_rest = 0` linear decay to achieve
    zero prior-winner erasure. Nonlinear Stuart–Landau radial coupling and additive gap noise are
    outside Part (b).
- **Theorem 2 scope:**
  - Parts (a)–(c1) are finite-dimensional linear algebra and never touch `loheRHS`; Part (c2)–(c3)'s
    steady-state limit `s y / ‖D‖` preserves the score order verbatim (`s y / ‖D‖ < s 0 / ‖D‖ ↔ s y < s 0`),
    so the `S³` Lohe layer dynamically tracks and reads off the pooled score ranking rather than
    altering it.
  - Linear-operator pooling and unit-query outer-product readout (`sectorReadoutOp`, which is a rank-1
    outer product `scores k ⊗ x`, not a symmetric PSD sample covariance) reduce definitionally via
    linearity of `*ᵥ` to `pooledScore` (proved in Part (a)); empirical sample-covariance estimation
    from finite noisy traces is abstracted to exact linear-operator / `Fin 4` readout score pooling.
  - Parts (a)–(b) analyze exact cross-donor wrong-rival decorrelation (`sectorScore3`, where each
    donor `k` puts all error mass `ε k` on its own distinct rival `k.succ`). Partially overlapping
    wrong-rival distributions across coherent donors reduce cancellation proportionally and are
    outside Parts (a)–(b).
  - `binaryGateWeights` formalizes a discontinuous binary coherence pass gate (`1_{τ_k ≥ τ_min}`)
    combined with uniform post-gate simplex averaging (continuous sigmoid/ramp gates are outside
    Part (c)). When *every* donor is rejected (`∑ binaryGateIndicator = 0`), Lean's `x / 0 = 0`
    convention returns the zero vector (other mixed gate patterns with at least one passing donor
    produce well-defined nonzero uniform weights on the survivors and are outside Part (c1)).
  - Part (c) analyzes a `6`-donor mixed ensemble (`Fin 6`: positions `0, 1, 2` are noisy decorrelated
    coherent donors; positions `3, 4, 5` are colluding Byzantine donors pushing rival `1` with error `1`
    and coherence `< τ_min`). Coherence-spoofing adversaries with `τ_min ≤ τ_byz` are outside Part (c).
  - Part (c2)–(c3) analyze the exact constant-drive `S³ ⊂ ℍ` `loheRHS` ODE tracing a great-circle
    arc in `span{unbiasedMidQuat4, D}` starting from `unbiasedMidQuat4 = (1/2) • ∑ y, qBasis y`
    under the full 4-target quaternion drive `D = fourTargetDrive s` (zero dropped rivals), paired
    with the flat-ambient 4-dimensional one-column bilinear `MotherPrimitive.motherEnergy`
    representation `quatBondEnergy (q t) p = -⟪q t, p⟫` (not the 2-dimensional `SU(2)` sector),
    explicitly distinguishing the global Lohe Lyapunov driving energy `quatBondEnergy (q t) D = -⟪q t, D⟫`
    (which dissipates as `-‖loheRHS (q t) (-D)‖² ≤ 0`, strictly `< 0` iff `s` is non-constant) from
    the initial (`t = 0`) true-target alignment probe energy `quatBondEnergy (q t) (qBasis 0)`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
open Filter Finset Matrix
open scoped BigOperators Matrix RealInnerProductSpace Quaternion Topology

/-! ============================================================================
    SECTION 0 — SHARED QUATERNION & `MotherPrimitive` CORE DEFINITIONS & HELPERS
    ============================================================================ -/

section SharedHelpers

/-- Coordinate vector `Fin 4 → ℝ` of a quaternion `q : ℍ`. -/
def quatCoords (q : ℍ) : Fin 4 → ℝ :=
  ![q.re, q.imI, q.imJ, q.imK]

/-- Orthonormal quaternion basis `qBasis 0 = 1`, `qBasis 1 = i`, `qBasis 2 = j`, `qBasis 3 = k`. -/
def qBasis : Fin 4 → ℍ
  | ⟨0, _⟩ => ⟨1, 0, 0, 0⟩
  | ⟨1, _⟩ => ⟨0, 1, 0, 0⟩
  | ⟨2, _⟩ => ⟨0, 0, 1, 0⟩
  | ⟨3, _⟩ => ⟨0, 0, 0, 1⟩

/-- Flat-ambient `MotherPrimitive.motherEnergy` bond energy between two quaternions `q, p : ℍ`,
equal to `-⟪q, p⟫` identically via `procrustesBondCoupling` and identity connection `procrustesConn 1`. -/
noncomputable def quatBondEnergy (q p : ℍ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (1 : Matrix (Fin 4) (Fin 4) ℝ))
    ![embedRectToComplex (colVec (quatCoords q)), embedRectToComplex (colVec (quatCoords p))]

/-- Flat-ambient `MotherPrimitive.motherEnergy` quadratic competition energy for two diagonal drives
`(g1, g2)` on `S³ ⊂ ℍ`, equal to `-(1/2) * (g1 * q.re^2 + g2 * q.imI^2)` identically. Uses the
2-site `procrustesBondCoupling` + `embedRectToComplex` embedding on identical sites `![q, q]` with
the reciprocal non-unitary real-diagonal coupling operator `procrustesConn (Matrix.diagonal ![g1, g2, 0, 0])`
(not a unitary gauge transport). -/
noncomputable def twoOscMotherEnergy (g1 g2 : ℝ) (q : ℍ) : ℝ :=
  (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (Matrix.diagonal ![g1, g2, 0, 0]))
    ![embedRectToComplex (colVec (quatCoords q)), embedRectToComplex (colVec (quatCoords q))]

private lemma trace_colVec_eq_dot_local {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Mᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (M *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq_local {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (M *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 M
  rw [hm.2, trace_colVec_eq_dot_local]

private lemma dotProduct_quatCoords_eq_inner (q p : ℍ) :
    dotProduct (quatCoords q) (quatCoords p) = inner ℝ q p := by
  simp [quatCoords, dotProduct, Fin.sum_univ_four, Quaternion.inner_def]

private lemma quatBondEnergy_eq_neg_inner (q p : ℍ) :
    quatBondEnergy q p = -inner ℝ q p := by
  unfold quatBondEnergy
  rw [motherEnergy_colVec_eq_local (quatCoords p) (quatCoords q) 1, Matrix.one_mulVec,
    dotProduct_quatCoords_eq_inner]

private lemma twoOscMotherEnergy_eq (g1 g2 : ℝ) (q : ℍ) :
    twoOscMotherEnergy g1 g2 q = -(1 / 2 : ℝ) * (g1 * q.re ^ 2 + g2 * q.imI ^ 2) := by
  unfold twoOscMotherEnergy
  rw [motherEnergy_colVec_eq_local (quatCoords q) (quatCoords q) (Matrix.diagonal ![g1, g2, 0, 0])]
  simp [quatCoords, dotProduct, Matrix.mulVec_diagonal, Fin.sum_univ_four]
  ring

private lemma inner_qBasis (i j : Fin 4) :
    inner ℝ (qBasis i) (qBasis j) = if i = j then 1 else 0 := by
  rw [Quaternion.inner_def]
  fin_cases i <;> fin_cases j <;> simp [qBasis]

private lemma loheRHS_neg_drive {q d : ℍ} (hq : ‖q‖ = 1) :
    loheRHS q (-d) = d - (inner ℝ d q) • q := by
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [loheRHS_eq_neg_tangentProj hqq]
  unfold tangentProj
  rw [inner_neg_left, neg_smul, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg]

private lemma inner_loheRHS_drive_eq_norm_sq {q d : ℍ} (hq : ‖q‖ = 1) :
    inner ℝ (loheRHS q (-d)) d = ‖loheRHS q (-d)‖ ^ 2 := by
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [loheRHS_neg_drive hq, ← real_inner_self_eq_norm_sq]
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right, hqq]
  rw [real_inner_comm q d]
  ring

end SharedHelpers

/-! ============================================================================
    SECTION 1 — THEOREM 1: RESTING-RING WINNER-TAKE-ALL FIDELITY, TIGHT FINITE-
    HORIZON UPSET THRESHOLD & EXPONENTIAL PRIOR-WINNER ERASURE VS. `r_rest = 0`
    ============================================================================ -/

section RestingRingWTA

/-! ### Part (a) Definitions — Initial-Amplitude-Parametrized `S³ ⊂ ℍ` Two-Oscillator `loheRHS` Flow -/

/-- Partition function `Z(τ) = r1^2 exp(2 τ g1) + r2^2 exp(2 τ g2)` for two-oscillator `S³ ⊂ ℍ`
competition starting from positive radial amplitudes `(r1, r2)`. -/
noncomputable def twoOscAmpPartition (r1 r2 g1 g2 τ : ℝ) : ℝ :=
  r1 ^ 2 * Real.exp (2 * τ * g1) + r2 ^ 2 * Real.exp (2 * τ * g2)

/-- Winner unit-sphere coordinate `a1(τ) = r1 exp(τ g1) / √Z(τ)` on `S³ ⊂ ℍ`. -/
noncomputable def twoOscAmp1 (r1 r2 g1 g2 τ : ℝ) : ℝ :=
  r1 * Real.exp (τ * g1) / Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ)

/-- Runner-up unit-sphere coordinate `a2(τ) = r2 exp(τ g2) / √Z(τ)` on `S³ ⊂ ℍ`. -/
noncomputable def twoOscAmp2 (r1 r2 g1 g2 τ : ℝ) : ℝ :=
  r2 * Real.exp (τ * g2) / Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ)

/-- Exact global continuous-time two-oscillator competition trajectory
`⟨a1(τ), a2(τ), 0, 0⟩` on the positive abelian `S¹` quarter-circle slice of `S³ ⊂ ℍ`,
starting at `(r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0)`. -/
noncomputable def twoOscAmpQuat (r1 r2 g1 g2 τ : ℝ) : ℍ :=
  ⟨twoOscAmp1 r1 r2 g1 g2 τ, twoOscAmp2 r1 r2 g1 g2 τ, 0, 0⟩

/-- Exact infimum upset-free drive gap `(1 / T) * log((1 + η) / (1 - η))` at horizon `T > 0`
across all initial pairs `(r1, r2)` inside a radial resting ring of relative half-width
`η = δ / r_rest ∈ (0, 1)` (strict lead above threshold; exact boundary tie at threshold;
boundary upset below threshold). -/
noncomputable def ringUpsetThreshold (η T : ℝ) : ℝ :=
  (1 / T) * Real.log ((1 + η) / (1 - η))

/-- Explicit unbounded-ratio upset witness `r1 = r2 / (2 * exp(Δ * T))` (`0 < r1 < r2 / 2`, half
of the exact tie amplitude `r2 * exp(-Δ * T)`) causing the inferior runner-up (`g2 < g1`) to
strictly lead at horizon `T` regardless of how large the drive gap `Δ = g1 - g2 > 0` is. -/
noncomputable def upsetR1 (r2 Δ T : ℝ) : ℝ :=
  r2 / (2 * Real.exp (Δ * T))

/-! ### Part (b) Definitions — Continuous Resting-Ring Gap ODE & Closed-Form Clearance Time -/

/-- Exact global solution `r(t) = r_rest + (r0 - r_rest) exp(-lam * t)` of the linear radial
resting-ring relaxation ODE `dr/dt = -lam * (r - r_rest)`. -/
noncomputable def restingGapRadius (r_rest lam r0 t : ℝ) : ℝ :=
  r_rest + (r0 - r_rest) * Real.exp (-lam * t)

/-- Explicit closed-form earliest-entry gap clearance time `max 0 (log(|r0 - r_rest| / δ) / lam)`:
for `t ≥ gapClearTime`, `restingGapRadius r_rest lam r0 t` remains permanently inside
`[r_rest - δ, r_rest + δ]`; when `δ < |r0 - r_rest|` and `t < gapClearTime`, it lies strictly outside. -/
noncomputable def gapClearTime (r_rest lam r0 δ : ℝ) : ℝ :=
  max 0 (Real.log (|r0 - r_rest| / δ) / lam)

/-! ### Private Lemmas for Theorem 1 -/

private lemma twoOscAmpPartition_pos {r1 r2 : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) (g1 g2 τ : ℝ) :
    0 < twoOscAmpPartition r1 r2 g1 g2 τ := by
  unfold twoOscAmpPartition
  have h1 : 0 < r1 ^ 2 * Real.exp (2 * τ * g1) := mul_pos (sq_pos_of_pos hr1) (Real.exp_pos _)
  have h2 : 0 < r2 ^ 2 * Real.exp (2 * τ * g2) := mul_pos (sq_pos_of_pos hr2) (Real.exp_pos _)
  linarith

private lemma twoOscAmpQuat_scale_invariance {c : ℝ} (hc : 0 < c) (r1 r2 g1 g2 τ : ℝ) :
    twoOscAmpQuat (c * r1) (c * r2) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ := by
  have hZ : twoOscAmpPartition (c * r1) (c * r2) g1 g2 τ =
      c ^ 2 * twoOscAmpPartition r1 r2 g1 g2 τ := by
    unfold twoOscAmpPartition; ring
  have hsq : Real.sqrt (twoOscAmpPartition (c * r1) (c * r2) g1 g2 τ) =
      c * Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) := by
    rw [hZ, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq (le_of_lt hc)]
  ext
  · simp only [twoOscAmpQuat, twoOscAmp1, hsq]
    rw [mul_assoc, mul_div_mul_left _ _ hc.ne']
  · simp only [twoOscAmpQuat, twoOscAmp2, hsq]
    rw [mul_assoc, mul_div_mul_left _ _ hc.ne']
  · rfl
  · rfl

private lemma twoOscAmpQuat_properties {r1 r2 : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) (g1 g2 : ℝ) :
    twoOscAmpQuat r1 r2 g1 g2 0 =
      ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ ∧
    (∀ τ : ℝ, ‖twoOscAmpQuat r1 r2 g1 g2 τ‖ = 1) ∧
    (∀ τ : ℝ,
      loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
        (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ)) =
      (g1 - g2) • ⟨twoOscAmp1 r1 r2 g1 g2 τ * (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2,
        -(twoOscAmp2 r1 r2 g1 g2 τ * (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2), 0, 0⟩) ∧
    (∀ τ : ℝ,
      ‖loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
        (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))‖ =
      |g1 - g2| * (twoOscAmp1 r1 r2 g1 g2 τ * twoOscAmp2 r1 r2 g1 g2 τ)) ∧
    (∀ τ : ℝ,
      HasDerivAt (twoOscAmpQuat r1 r2 g1 g2)
        (loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
          (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))) τ) ∧
    (∀ τ : ℝ,
      HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (twoOscAmpQuat r1 r2 g1 g2 t))
        (-((g1 - g2) ^ 2 * (twoOscAmpQuat r1 r2 g1 g2 τ).re ^ 2 *
          (twoOscAmpQuat r1 r2 g1 g2 τ).imI ^ 2)) τ) := by
  have hZpos : ∀ τ : ℝ, 0 < twoOscAmpPartition r1 r2 g1 g2 τ :=
    twoOscAmpPartition_pos hr1 hr2 g1 g2
  have hsq_sum : ∀ τ : ℝ, (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2 + (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2 = 1 :=
    fun τ => by
      unfold twoOscAmp1 twoOscAmp2
      have hZp := hZpos τ
      rw [div_pow, div_pow, mul_pow, mul_pow, Real.sq_sqrt (le_of_lt hZp),
        ← Real.exp_nat_mul, ← Real.exp_nat_mul]
      rw [show (2 : ℕ) * (τ * g1) = 2 * τ * g1 by push_cast; ring,
        show (2 : ℕ) * (τ * g2) = 2 * τ * g2 by push_cast; ring, ← add_div]
      exact div_self hZp.ne'
  have h0 : twoOscAmpQuat r1 r2 g1 g2 0 =
      ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ := by
    ext <;> simp [twoOscAmpQuat, twoOscAmp1, twoOscAmp2, twoOscAmpPartition]
  have hnorm : ∀ τ : ℝ, ‖twoOscAmpQuat r1 r2 g1 g2 τ‖ = 1 := fun τ => by
    have hsq : ‖twoOscAmpQuat r1 r2 g1 g2 τ‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [twoOscAmpQuat]
      have h := hsq_sum τ
      nlinarith
    nlinarith [norm_nonneg (twoOscAmpQuat r1 r2 g1 g2 τ)]
  have hrhs_eq : ∀ τ : ℝ,
      loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
        (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ)) =
      (g1 - g2) • ⟨twoOscAmp1 r1 r2 g1 g2 τ * (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2,
        -(twoOscAmp2 r1 r2 g1 g2 τ * (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2), 0, 0⟩ := fun τ => by
    rw [loheRHS_neg_drive (hnorm τ)]
    have hss := hsq_sum τ
    set a1 := twoOscAmp1 r1 r2 g1 g2 τ
    set a2 := twoOscAmp2 r1 r2 g1 g2 τ
    ext
    · simp [twoOscAmpQuat, diagDriveQuat, Quaternion.inner_def]
      change g1 * a1 - (g1 * a1 * a1 + g2 * a2 * a2) * a1 = (g1 - g2) * (a1 * a2 ^ 2)
      linear_combination -(g1 * a1) * hss
    · simp [twoOscAmpQuat, diagDriveQuat, Quaternion.inner_def]
      change g2 * a2 - (g1 * a1 * a1 + g2 * a2 * a2) * a2 = -((g1 - g2) * (a2 * a1 ^ 2))
      linear_combination -(g2 * a2) * hss
    · simp [twoOscAmpQuat, diagDriveQuat]
    · simp [twoOscAmpQuat, diagDriveQuat]
  have hrhs_norm : ∀ τ : ℝ,
      ‖loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
        (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))‖ =
      |g1 - g2| * (twoOscAmp1 r1 r2 g1 g2 τ * twoOscAmp2 r1 r2 g1 g2 τ) := fun τ => by
    rw [hrhs_eq τ, norm_smul, Real.norm_eq_abs]
    congr 1
    set a1 := twoOscAmp1 r1 r2 g1 g2 τ
    set a2 := twoOscAmp2 r1 r2 g1 g2 τ
    let w : ℍ := ⟨a1 * a2 ^ 2, -(a2 * a1 ^ 2), 0, 0⟩
    change ‖w‖ = a1 * a2
    have ha1_pos : 0 < a1 := div_pos (mul_pos hr1 (Real.exp_pos _)) (Real.sqrt_pos.mpr (hZpos τ))
    have ha2_pos : 0 < a2 := div_pos (mul_pos hr2 (Real.exp_pos _)) (Real.sqrt_pos.mpr (hZpos τ))
    have hsq : ‖w‖ ^ 2 = (a1 * a2) ^ 2 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [w]
      have hss := hsq_sum τ
      linear_combination (a1 ^ 2 * a2 ^ 2) * hss
    nlinarith [norm_nonneg w, mul_pos ha1_pos ha2_pos]
  have hZ_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmpPartition r1 r2 g1 g2)
      (2 * g1 * (r1 ^ 2 * Real.exp (2 * τ * g1)) +
        2 * g2 * (r2 ^ 2 * Real.exp (2 * τ * g2))) τ := fun τ => by
    unfold twoOscAmpPartition
    have h1 : HasDerivAt (fun t : ℝ => r1 ^ 2 * Real.exp (2 * t * g1))
        (r1 ^ 2 * (Real.exp (2 * τ * g1) * (2 * g1))) τ := by
      have hm : HasDerivAt (fun t : ℝ => 2 * t * g1) (2 * g1) τ := by
        simpa [mul_comm, mul_assoc] using ((hasDerivAt_id τ).const_mul 2).mul_const g1
      exact (hm.exp).const_mul (r1 ^ 2)
    have h2 : HasDerivAt (fun t : ℝ => r2 ^ 2 * Real.exp (2 * t * g2))
        (r2 ^ 2 * (Real.exp (2 * τ * g2) * (2 * g2))) τ := by
      have hm : HasDerivAt (fun t : ℝ => 2 * t * g2) (2 * g2) τ := by
        simpa [mul_comm, mul_assoc] using ((hasDerivAt_id τ).const_mul 2).mul_const g2
      exact (hm.exp).const_mul (r2 ^ 2)
    convert h1.add h2 using 1
    ring
  have ha1_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmp1 r1 r2 g1 g2)
      ((g1 - g2) * twoOscAmp1 r1 r2 g1 g2 τ * (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2) τ := fun τ => by
    have hZp := hZpos τ
    have hsqZ_pos : 0 < Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) := Real.sqrt_pos.mpr hZp
    have hnum : HasDerivAt (fun t : ℝ => r1 * Real.exp (t * g1))
        (r1 * (Real.exp (τ * g1) * g1)) τ := by
      have hm : HasDerivAt (fun t : ℝ => t * g1) g1 τ := by
        simpa using (hasDerivAt_id τ).mul_const g1
      exact (hm.exp).const_mul r1
    have hden : HasDerivAt (fun t : ℝ => Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 t))
        ((2 * g1 * (r1 ^ 2 * Real.exp (2 * τ * g1)) +
          2 * g2 * (r2 ^ 2 * Real.exp (2 * τ * g2))) /
          (2 * Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ))) τ :=
      (hZ_deriv τ).sqrt hZp.ne'
    have hdiv := hnum.div hden hsqZ_pos.ne'
    convert hdiv using 1
    unfold twoOscAmp1 twoOscAmp2
    have he1 : Real.exp (2 * τ * g1) = Real.exp (τ * g1) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have he2 : Real.exp (2 * τ * g2) = Real.exp (τ * g2) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have hsqZ : Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) ^ 2 = twoOscAmpPartition r1 r2 g1 g2 τ :=
      Real.sq_sqrt (le_of_lt hZp)
    have hZdef : twoOscAmpPartition r1 r2 g1 g2 τ =
        r1 ^ 2 * Real.exp (τ * g1) ^ 2 + r2 ^ 2 * Real.exp (τ * g2) ^ 2 := by
      unfold twoOscAmpPartition; rw [he1, he2]
    rw [he1, he2, div_pow, mul_pow, hsqZ]
    have hZne : twoOscAmpPartition r1 r2 g1 g2 τ ≠ 0 := hZp.ne'
    field_simp [hsqZ_pos.ne', hZne]
    rw [hsqZ, hZdef, show τ * g1 = g1 * τ by ring, show τ * g2 = g2 * τ by ring]
    ring
  have ha2_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmp2 r1 r2 g1 g2)
      (-((g1 - g2) * twoOscAmp2 r1 r2 g1 g2 τ * (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2)) τ := fun τ => by
    have hZp := hZpos τ
    have hsqZ_pos : 0 < Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) := Real.sqrt_pos.mpr hZp
    have hnum : HasDerivAt (fun t : ℝ => r2 * Real.exp (t * g2))
        (r2 * (Real.exp (τ * g2) * g2)) τ := by
      have hm : HasDerivAt (fun t : ℝ => t * g2) g2 τ := by
        simpa using (hasDerivAt_id τ).mul_const g2
      exact (hm.exp).const_mul r2
    have hden : HasDerivAt (fun t : ℝ => Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 t))
        ((2 * g1 * (r1 ^ 2 * Real.exp (2 * τ * g1)) +
          2 * g2 * (r2 ^ 2 * Real.exp (2 * τ * g2))) /
          (2 * Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ))) τ :=
      (hZ_deriv τ).sqrt hZp.ne'
    have hdiv := hnum.div hden hsqZ_pos.ne'
    convert hdiv using 1
    unfold twoOscAmp1 twoOscAmp2
    have he1 : Real.exp (2 * τ * g1) = Real.exp (τ * g1) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have he2 : Real.exp (2 * τ * g2) = Real.exp (τ * g2) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have hsqZ : Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) ^ 2 = twoOscAmpPartition r1 r2 g1 g2 τ :=
      Real.sq_sqrt (le_of_lt hZp)
    have hZdef : twoOscAmpPartition r1 r2 g1 g2 τ =
        r1 ^ 2 * Real.exp (τ * g1) ^ 2 + r2 ^ 2 * Real.exp (τ * g2) ^ 2 := by
      unfold twoOscAmpPartition; rw [he1, he2]
    rw [he1, he2, div_pow, mul_pow, hsqZ]
    have hZne : twoOscAmpPartition r1 r2 g1 g2 τ ≠ 0 := hZp.ne'
    field_simp [hsqZ_pos.ne', hZne]
    rw [hsqZ, hZdef, show τ * g1 = g1 * τ by ring, show τ * g2 = g2 * τ by ring]
    ring
  have hode : ∀ τ : ℝ, HasDerivAt (twoOscAmpQuat r1 r2 g1 g2)
      (loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
        (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))) τ := fun τ => by
    have hsum := ((ha1_deriv τ).smul_const (1 : ℍ)).add ((ha2_deriv τ).smul_const SpineSU2.qI)
    have hfun : ((fun t : ℝ => twoOscAmp1 r1 r2 g1 g2 t • (1 : ℍ)) +
        fun t : ℝ => twoOscAmp2 r1 r2 g1 g2 t • SpineSU2.qI) = twoOscAmpQuat r1 r2 g1 g2 := by
      funext t; ext <;> simp [twoOscAmpQuat, SpineSU2.qI]
    rw [hfun] at hsum
    rw [hrhs_eq τ]
    convert hsum using 1
    ext <;> simp [SpineSU2.qI] <;> ring
  have henergy_deriv : ∀ τ : ℝ,
      HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (twoOscAmpQuat r1 r2 g1 g2 t))
        (-((g1 - g2) ^ 2 * (twoOscAmpQuat r1 r2 g1 g2 τ).re ^ 2 *
          (twoOscAmpQuat r1 r2 g1 g2 τ).imI ^ 2)) τ := fun τ => by
    have hfun : (fun t => twoOscMotherEnergy g1 g2 (twoOscAmpQuat r1 r2 g1 g2 t)) =
        fun t => -(1 / 2 : ℝ) * (g1 * twoOscAmp1 r1 r2 g1 g2 t ^ 2 +
          g2 * twoOscAmp2 r1 r2 g1 g2 t ^ 2) :=
      funext fun t => by rw [twoOscMotherEnergy_eq]; rfl
    rw [hfun]
    have hd1p : HasDerivAt (fun t => twoOscAmp1 r1 r2 g1 g2 t ^ 2)
        (2 * twoOscAmp1 r1 r2 g1 g2 τ *
          ((g1 - g2) * twoOscAmp1 r1 r2 g1 g2 τ * (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2)) τ := by
      convert (ha1_deriv τ).pow 2 using 1
      norm_num
    have hd2p : HasDerivAt (fun t => twoOscAmp2 r1 r2 g1 g2 t ^ 2)
        (2 * twoOscAmp2 r1 r2 g1 g2 τ *
          (-((g1 - g2) * twoOscAmp2 r1 r2 g1 g2 τ * (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2))) τ := by
      convert (ha2_deriv τ).pow 2 using 1
      norm_num
    convert ((hd1p.const_mul g1).add (hd2p.const_mul g2)).const_mul (-(1 / 2 : ℝ)) using 1
    simp only [twoOscAmpQuat]
    ring
  exact ⟨h0, hnorm, hrhs_eq, hrhs_norm, hode, henergy_deriv⟩

private lemma twoOscAmpQuat_win_iff {r1 r2 : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) (g1 g2 T : ℝ) :
    ((twoOscAmpQuat r1 r2 g1 g2 T).imI ^ 2 < (twoOscAmpQuat r1 r2 g1 g2 T).re ^ 2 ↔
      r2 / r1 < Real.exp ((g1 - g2) * T)) ∧
    ((twoOscAmpQuat r1 r2 g1 g2 T).re ^ 2 < (twoOscAmpQuat r1 r2 g1 g2 T).imI ^ 2 ↔
      Real.exp ((g1 - g2) * T) < r2 / r1) := by
  have hZp := twoOscAmpPartition_pos hr1 hr2 g1 g2 T
  have hre_sq : (twoOscAmpQuat r1 r2 g1 g2 T).re ^ 2 =
      (r1 * Real.exp (T * g1)) ^ 2 / twoOscAmpPartition r1 r2 g1 g2 T := by
    simp only [twoOscAmpQuat, twoOscAmp1, div_pow, Real.sq_sqrt (le_of_lt hZp)]
  have him_sq : (twoOscAmpQuat r1 r2 g1 g2 T).imI ^ 2 =
      (r2 * Real.exp (T * g2)) ^ 2 / twoOscAmpPartition r1 r2 g1 g2 T := by
    simp only [twoOscAmpQuat, twoOscAmp2, div_pow, Real.sq_sqrt (le_of_lt hZp)]
  have hA : 0 < r1 * Real.exp (T * g1) := mul_pos hr1 (Real.exp_pos _)
  have hB : 0 < r2 * Real.exp (T * g2) := mul_pos hr2 (Real.exp_pos _)
  have hdiv_eq : (r1 * Real.exp (T * g1)) / (r1 * Real.exp (T * g2)) = Real.exp ((g1 - g2) * T) := by
    rw [mul_div_mul_left _ _ hr1.ne', ← Real.exp_sub]
    congr 1; ring
  have hdiv_r : r2 / r1 = (r2 * Real.exp (T * g2)) / (r1 * Real.exp (T * g2)) :=
    (mul_div_mul_right r2 r1 (Real.exp_pos (T * g2)).ne').symm
  have hden_pos : 0 < r1 * Real.exp (T * g2) := mul_pos hr1 (Real.exp_pos _)
  have hmul_eq : r2 * Real.exp (T * g2) < r1 * Real.exp (T * g1) ↔
      r2 / r1 < Real.exp ((g1 - g2) * T) := by
    rw [hdiv_r, ← hdiv_eq, div_lt_div_iff_of_pos_right hden_pos]
  have hmul_rev : r1 * Real.exp (T * g1) < r2 * Real.exp (T * g2) ↔
      Real.exp ((g1 - g2) * T) < r2 / r1 := by
    rw [hdiv_r, ← hdiv_eq, div_lt_div_iff_of_pos_right hden_pos]
  refine ⟨?_, ?_⟩
  · rw [hre_sq, him_sq, div_lt_div_iff_of_pos_right hZp, ← hmul_eq]
    constructor <;> intro h <;> nlinarith [hA, hB]
  · rw [hre_sq, him_sq, div_lt_div_iff_of_pos_right hZp, ← hmul_rev]
    constructor <;> intro h <;> nlinarith [hA, hB]

private lemma ringUpsetThreshold_tendsto_zero {T : ℝ} :
    Tendsto (fun η : ℝ => ringUpsetThreshold η T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) := by
  have hcont_num : ContinuousAt (fun η : ℝ => 1 + η) 0 :=
    continuousAt_const.add continuousAt_id
  have hcont_den : ContinuousAt (fun η : ℝ => 1 - η) 0 :=
    continuousAt_const.sub continuousAt_id
  have hcont_div : ContinuousAt (fun η : ℝ => (1 + η) / (1 - η)) 0 :=
    hcont_num.div hcont_den (by norm_num)
  have hcont_log : ContinuousAt (fun η : ℝ => Real.log ((1 + η) / (1 - η))) 0 :=
    hcont_div.log (by norm_num)
  have hcont : ContinuousAt (fun η : ℝ => ringUpsetThreshold η T) 0 :=
    continuousAt_const.mul hcont_log
  have hval : ringUpsetThreshold 0 T = 0 := by
    unfold ringUpsetThreshold; norm_num
  simpa [hval] using hcont.tendsto.mono_left nhdsWithin_le_nhds

private lemma restingGapRadius_clears_band {r_rest lam r0 δ : ℝ}
    (hlam : 0 < lam) (hδ : 0 < δ) {t : ℝ} (ht : gapClearTime r_rest lam r0 δ ≤ t) :
    r_rest - δ ≤ restingGapRadius r_rest lam r0 t ∧
    restingGapRadius r_rest lam r0 t ≤ r_rest + δ := by
  have ht0 : 0 ≤ t := le_trans (le_max_left _ _) ht
  have htlog : Real.log (|r0 - r_rest| / δ) / lam ≤ t := le_trans (le_max_right _ _) ht
  have habs_eq : |restingGapRadius r_rest lam r0 t - r_rest| =
      |r0 - r_rest| * Real.exp (-lam * t) := by
    unfold restingGapRadius
    rw [show r_rest + (r0 - r_rest) * Real.exp (-lam * t) - r_rest =
        (r0 - r_rest) * Real.exp (-lam * t) by ring, abs_mul,
      abs_of_pos (Real.exp_pos _)]
  have habs_le : |restingGapRadius r_rest lam r0 t - r_rest| ≤ δ := by
    rw [habs_eq]
    by_cases hsmall : |r0 - r_rest| ≤ δ
    · have hexp_le : Real.exp (-lam * t) ≤ 1 := by
        rw [Real.exp_le_one_iff]; nlinarith
      calc |r0 - r_rest| * Real.exp (-lam * t)
          ≤ |r0 - r_rest| * 1 := mul_le_mul_of_nonneg_left hexp_le (abs_nonneg _)
        _ ≤ δ := by linarith
    · have hgt : δ < |r0 - r_rest| := lt_of_not_ge hsmall
      have hpos_diff : 0 < |r0 - r_rest| := lt_trans hδ hgt
      have hmul_le : Real.log (|r0 - r_rest| / δ) ≤ lam * t := by
        have h := (div_le_iff₀ hlam).mp htlog
        linarith
      have hexp_le : Real.exp (-lam * t) ≤ δ / |r0 - r_rest| := by
        have hneg : -lam * t ≤ -Real.log (|r0 - r_rest| / δ) := by linarith
        calc Real.exp (-lam * t)
            ≤ Real.exp (-Real.log (|r0 - r_rest| / δ)) := Real.exp_le_exp.mpr hneg
          _ = (Real.exp (Real.log (|r0 - r_rest| / δ)))⁻¹ := Real.exp_neg _
          _ = (|r0 - r_rest| / δ)⁻¹ := by rw [Real.exp_log (div_pos hpos_diff hδ)]
          _ = δ / |r0 - r_rest| := inv_div _ _
      calc |r0 - r_rest| * Real.exp (-lam * t)
          ≤ |r0 - r_rest| * (δ / |r0 - r_rest|) :=
            mul_le_mul_of_nonneg_left hexp_le (le_of_lt hpos_diff)
        _ = δ := mul_div_cancel₀ δ hpos_diff.ne'
  rw [abs_le] at habs_le
  exact ⟨by linarith, by linarith⟩

/-- **THEOREM 1 (RESTING-RING WINNER-TAKE-ALL FIDELITY, TIGHT FINITE-HORIZON UPSET THRESHOLD &
EXPONENTIAL PRIOR-WINNER ERASURE VS. `r_rest = 0` SCALE-INVARIANCE NON-ERASURE — ROOTED ONTO
`Foundation.Rung0.loheRHS` WITH FLAT-AMBIENT BILINEAR `MotherPrimitive.motherEnergy` REPRESENTATION).**
Formalizes the exact deterministic laws motivated by Stage S4 `d435 M1` (no stochastic Rayleigh/Gaussian
probability measure is used; concrete rational constants are proxy parameters motivated by `d435` / `OldGap`):
1. **(a) Exact Finite-Horizon Initial-Ratio Upset Equivalence on the Positive `S¹` Slice of `S³ ⊂ ℍ`:**
   - **(a1)** For ALL positive initial amplitudes `r1 > 0, r2 > 0`, ALL `g2 < g1`, and ALL finite
     horizons `T > 0`: `twoOscAmpQuat r1 r2 g1 g2` lives on the positive abelian `S¹` quarter-circle
     slice (`(q τ).imJ = 0 ∧ (q τ).imK = 0`, `‖q τ‖ = 1`), starts at
     `⟨r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0⟩`, solves
     `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ`, has speed
     `‖loheRHS ...‖ = (g1 - g2) * a1(τ) * a2(τ)`, dissipates the flat-ambient bilinear
     `twoOscMotherEnergy` at exact rate
     `-(g1 - g2)^2 * (q τ).re^2 * (q τ).imI^2 = -‖loheRHS ...‖^2 < 0`, AND satisfies the exact
     finite-horizon lead/upset equivalences:
     `(q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T) ↔
       Real.log (r2 / r1) < (g1 - g2) * T ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2`,
     and `(q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1`.
   - **(a2)** For ANY resting ring `[r_rest - δ, r_rest + δ]` (`0 < δ < r_rest`, `η = δ / r_rest ∈ (0, 1)`)
     and ANY horizon `T > 0`: `0 < ringUpsetThreshold η T` (exact infimum upset-free gap), both
     `r2 / r1` and `r1 / r2` are bounded by `(r_rest + δ) / (r_rest - δ) = (1 + η) / (1 - η)`, so for
     EVERY drive gap `g1 - g2 > ringUpsetThreshold η T`, EVERY initial pair `(r1, r2)` in the ring
     strictly leads with the true winner at horizon `T` and keeps the lead permanently for all
     `τ ≥ T` in both orders `(r1, r2)` and `(r2, r1)` (zero upsets!). Conversely,
     `ringUpsetThreshold η T` is tight: at the ring boundary `(r_rest - δ, r_rest + δ)`,
     `(q T).re ^ 2 < (q T).imI ^ 2 ↔ g1 - g2 < ringUpsetThreshold η T`, and an exact tie
     `(q T).re ^ 2 = (q T).imI ^ 2` holds at `g1 = g2 + ringUpsetThreshold η T`.
     Moreover `Tendsto (fun η => ringUpsetThreshold η T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0)`.
   - **(a3)** Explicit Unbounded-Ratio Upset Witness (`upsetR1 r2 (g1 - g2) T`, ZERO `∃`): for EVERY
     `r2 > 0`, ANY arbitrarily large drive gap `g2 < g1`, and ANY finite horizon `T > 0`,
     `0 < upsetR1 < r2 / 2 < r2` (half the exact tie amplitude `r2 * exp(-(g1 - g2) * T)`) and starting
     from `(upsetR1, r2)` yields exact `(q T).re ^ 2 = 1 / 5 < 4 / 5 = (q T).imI ^ 2`.
   - **(a4)** Concrete rational proxy dispersion instantiation (motivated by `d435` vs. `OldGap`):
     for every `T > 0`, proves exact `> 6×` threshold separation for `η = 1/5` (ratio `3/2`,
     `6 * ringUpsetThreshold (1/5) T < (1/T) * log 15`), exact `> 3×` separation for
     `r_rest = 1/40, δ = 1/100` (`η = 2/5`, ratio `7/3`,
     `3 * ringUpsetThreshold (2/5) T < (1/T) * log 15`) with `(1/40, 1/100)` ring victory at
     `(g1, g2) = (1/T, 0)` in both orders, AND for every `r_rest > 0` proves `η = 1/5` ring victory
     in both orders while the `15`-to-`1` proxy pair `(r_rest / 15, r_rest)` strictly loses.
2. **(b) Exact Continuous Resting-Ring Gap ODE, General Two-Radius Prior-Winner Erasure &
   `r_rest = 0` Projective Scale-Invariance Non-Erasure Converse:**
   - **(b1)** For ALL `r_rest > 0, lam > 0, r0 > 0`: `restingGapRadius r_rest lam r0` starts at `r0`,
     solves `HasDerivAt ... (-lam * (r(t) - r_rest)) t` for all `t : ℝ`, stays strictly positive and
     bracketed in `[min r_rest r0, max r_rest r0]` for all `t ≥ 0` (never hits `r = 0`), has unique
     global fixed point `r_rest`, converges globally to `r_rest`, obeys exact exponential decay
     `|r(t) - r_rest| = |r0 - r_rest| * exp(-lam * t)`, AND satisfies earliest-entry necessity:
     whenever `0 < δ < |r0 - r_rest|` and `t < gapClearTime r_rest lam r0 δ`, `δ < |r(t) - r_rest|`.
   - **(b2)** For EVERY prior winner `r_win > r_rest`, EVERY arbitrary positive initial background
     radius `r_bg0 > 0` (retaining `r_bg0 = r_rest` as an explicit specialization), ring half-width
     `0 < δ < r_rest`, decay rate `lam > 0`, horizon `T > 0`, and tight drive gap
     `g1 - g2 > ringUpsetThreshold (δ / r_rest) T`: both post-gap radii enter and remain in
     `[r_rest - δ, r_rest + δ]` permanently for all
     `t ≥ max (gapClearTime r_rest lam r_win δ) (gapClearTime r_rest lam r_bg0 δ)`, plugging directly
     into Part (a)'s `S¹ ⊂ S³` `loheRHS` competition to guarantee strict true-winner lead for all
     `τ ≥ T` in BOTH orderings `(r_bg_post, r_win_post)` and `(r_win_post, r_bg_post)`.
   - **(b3)** Exact `r_rest = 0` projective scale-invariance, non-erasure converse & composed upset
     persistence: for all `c > 0`, `twoOscAmpQuat (c * r1) (c * r2) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ`;
     for all `r1 > 0, r2 > 0, lam, g1, g2, t, τ : ℝ`, `restingGapRadius 0 lam r2 t / restingGapRadius 0 lam r1 t = r2 / r1`
     and `twoOscAmpQuat (restingGapRadius 0 lam r1 t) (restingGapRadius 0 lam r2 t) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ`;
     and composing with `(a3)`'s witness `upsetR1` yields exact `(q T).re ^ 2 = 1 / 5, (q T).imI ^ 2 = 4 / 5`
     for every `r_rest = 0` gap duration `t : ℝ`. -/
theorem resting_ring_wta_fidelity_and_ratio_upset_elimination :
    -- (a) Exact Finite-Horizon Initial-Ratio Upset Equivalence on Positive S¹ ⊂ S³ ⊂ ℍ loheRHS
    ((∀ (r1 r2 g1 g2 T : ℝ), 0 < r1 → 0 < r2 → g2 < g1 → 0 < T →
        let q := twoOscAmpQuat r1 r2 g1 g2
        q 0 = ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ ∧
        (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
        (∀ τ : ℝ, ‖q τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, ‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ =
          (g1 - g2) * (twoOscAmp1 r1 r2 g1 g2 τ * twoOscAmp2 r1 r2 g1 g2 τ)) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
            (-((g1 - g2) ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2)) τ ∧
          -((g1 - g2) ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) =
            -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) ∧
          -((g1 - g2) ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) < 0) ∧
        ((q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T)) ∧
        ((q T).imI ^ 2 < (q T).re ^ 2 ↔ Real.log (r2 / r1) < (g1 - g2) * T) ∧
        ((q T).imI ^ 2 < (q T).re ^ 2 ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2) ∧
        ((q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1)) ∧
     (∀ (r_rest δ T : ℝ), 0 < δ → δ < r_rest → 0 < T →
        let η := δ / r_rest
        0 < η ∧ η < 1 ∧
        (r_rest + δ) / (r_rest - δ) = (1 + η) / (1 - η) ∧
        0 < ringUpsetThreshold η T ∧
        Tendsto (fun η' : ℝ => ringUpsetThreshold η' T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) ∧
        (∀ g1 g2 : ℝ,
          (twoOscAmpQuat (r_rest - δ) (r_rest + δ) g1 g2 T).re ^ 2 <
            (twoOscAmpQuat (r_rest - δ) (r_rest + δ) g1 g2 T).imI ^ 2 ↔
          g1 - g2 < ringUpsetThreshold η T) ∧
        (∀ g2 : ℝ,
          (twoOscAmpQuat (r_rest - δ) (r_rest + δ) (g2 + ringUpsetThreshold η T) g2 T).re ^ 2 =
            (twoOscAmpQuat (r_rest - δ) (r_rest + δ) (g2 + ringUpsetThreshold η T) g2 T).imI ^ 2) ∧
        (∀ (r1 r2 g1 g2 : ℝ),
          r_rest - δ ≤ r1 → r1 ≤ r_rest + δ →
          r_rest - δ ≤ r2 → r2 ≤ r_rest + δ →
          0 < r1 ∧ 0 < r2 ∧
          r2 / r1 ≤ (r_rest + δ) / (r_rest - δ) ∧
          r1 / r2 ≤ (r_rest + δ) / (r_rest - δ) ∧
          (ringUpsetThreshold η T < g1 - g2 →
            g2 < g1 ∧
            (∀ τ : ℝ, T ≤ τ →
              (twoOscAmpQuat r1 r2 g1 g2 τ).imI ^ 2 < (twoOscAmpQuat r1 r2 g1 g2 τ).re ^ 2 ∧
              (twoOscAmpQuat r2 r1 g1 g2 τ).imI ^ 2 < (twoOscAmpQuat r2 r1 g1 g2 τ).re ^ 2)))) ∧
     (∀ (r2 g1 g2 T : ℝ), 0 < r2 → g2 < g1 → 0 < T →
        let r1_u := upsetR1 r2 (g1 - g2) T
        let q_u := twoOscAmpQuat r1_u r2 g1 g2
        0 < r1_u ∧ r1_u < r2 / 2 ∧ r1_u < r2 ∧
        r2 / r1_u = 2 * Real.exp ((g1 - g2) * T) ∧
        (q_u T).re ^ 2 = 1 / 5 ∧
        (q_u T).imI ^ 2 = 4 / 5 ∧
        (q_u T).re ^ 2 < (q_u T).imI ^ 2) ∧
     (∀ (T : ℝ), 0 < T →
        (1 + (1 / 5 : ℝ)) / (1 - (1 / 5 : ℝ)) = 3 / 2 ∧
        ringUpsetThreshold (1 / 5) T = (1 / T) * Real.log (3 / 2) ∧
        6 * ringUpsetThreshold (1 / 5) T < (1 / T) * Real.log 15 ∧
        ((1 / 40 : ℝ) + (1 / 100 : ℝ)) / ((1 / 40 : ℝ) - (1 / 100 : ℝ)) = 7 / 3 ∧
        (1 / 100 : ℝ) / (1 / 40 : ℝ) = 2 / 5 ∧
        ringUpsetThreshold (2 / 5) T = (1 / T) * Real.log (7 / 3) ∧
        3 * ringUpsetThreshold (2 / 5) T < (1 / T) * Real.log 15 ∧
        ringUpsetThreshold (1 / 5) T < 1 / T ∧
        ringUpsetThreshold (2 / 5) T < 1 / T ∧
        1 / T < (1 / T) * Real.log 15 ∧
        (∀ r1 r2 : ℝ,
          (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r1 → r1 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
          (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r2 → r2 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
        (∀ r_rest : ℝ, 0 < r_rest →
          (∀ r1 r2 : ℝ,
            r_rest - (1 / 5) * r_rest ≤ r1 → r1 ≤ r_rest + (1 / 5) * r_rest →
            r_rest - (1 / 5) * r_rest ≤ r2 → r2 ≤ r_rest + (1 / 5) * r_rest →
            (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
              (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
            (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
              (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
          (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).re ^ 2 <
            (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).imI ^ 2))) ∧
    -- (b) Exact Continuous Resting-Ring Gap ODE, General Two-Radius Erasure & r_rest = 0 Converse
    ((∀ (r_rest lam r0 : ℝ), 0 < r_rest → 0 < lam → 0 < r0 →
        let r := restingGapRadius r_rest lam r0
        r 0 = r0 ∧
        (∀ t : ℝ, HasDerivAt r (-lam * (r t - r_rest)) t) ∧
        (∀ t : ℝ, 0 ≤ t → min r_rest r0 ≤ r t ∧ r t ≤ max r_rest r0 ∧ 0 < r t) ∧
        ((∀ t : ℝ, r t = r0) ↔ r0 = r_rest) ∧
        Tendsto r atTop (nhds r_rest) ∧
        (∀ t : ℝ, |r t - r_rest| = |r0 - r_rest| * Real.exp (-lam * t)) ∧
        (∀ δ : ℝ, 0 < δ → δ < |r0 - r_rest| → ∀ t : ℝ, t < gapClearTime r_rest lam r0 δ →
          δ < |r t - r_rest|)) ∧
     (∀ (r_rest lam r_win r_bg0 δ T g1 g2 : ℝ),
        0 < lam → r_rest < r_win → 0 < r_bg0 → 0 < δ → δ < r_rest → 0 < T →
        ringUpsetThreshold (δ / r_rest) T < g1 - g2 →
        let t_clear := max (gapClearTime r_rest lam r_win δ) (gapClearTime r_rest lam r_bg0 δ)
        0 ≤ t_clear ∧
        (∀ t : ℝ, 0 ≤ t → 0 < restingGapRadius r_rest lam r_bg0 t) ∧
        (∀ t : ℝ, restingGapRadius r_rest lam r_rest t = r_rest) ∧
        (∀ t : ℝ, restingGapRadius r_rest lam r_win t - r_rest =
            (r_win - r_rest) * Real.exp (-lam * t) ∧
          0 < restingGapRadius r_rest lam r_win t - r_rest) ∧
        (∀ t : ℝ, t_clear ≤ t →
          r_rest - δ ≤ restingGapRadius r_rest lam r_win t ∧
          restingGapRadius r_rest lam r_win t ≤ r_rest + δ ∧
          r_rest - δ ≤ restingGapRadius r_rest lam r_bg0 t ∧
          restingGapRadius r_rest lam r_bg0 t ≤ r_rest + δ ∧
          (∀ τ : ℝ, T ≤ τ →
            (twoOscAmpQuat (restingGapRadius r_rest lam r_bg0 t)
              (restingGapRadius r_rest lam r_win t) g1 g2 τ).imI ^ 2 <
            (twoOscAmpQuat (restingGapRadius r_rest lam r_bg0 t)
              (restingGapRadius r_rest lam r_win t) g1 g2 τ).re ^ 2) ∧
          (∀ τ : ℝ, T ≤ τ →
            (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
              (restingGapRadius r_rest lam r_bg0 t) g1 g2 τ).imI ^ 2 <
            (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
              (restingGapRadius r_rest lam r_bg0 t) g1 g2 τ).re ^ 2))) ∧
     ((∀ (c r1 r2 g1 g2 τ : ℝ), 0 < c →
        twoOscAmpQuat (c * r1) (c * r2) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ) ∧
      (∀ (r1 r2 lam g1 g2 t τ : ℝ), 0 < r1 → 0 < r2 →
        0 < restingGapRadius 0 lam r1 t ∧
        0 < restingGapRadius 0 lam r2 t ∧
        restingGapRadius 0 lam r2 t / restingGapRadius 0 lam r1 t = r2 / r1 ∧
        twoOscAmpQuat (restingGapRadius 0 lam r1 t) (restingGapRadius 0 lam r2 t) g1 g2 τ =
          twoOscAmpQuat r1 r2 g1 g2 τ) ∧
      (∀ (r2 lam g1 g2 T t : ℝ), 0 < r2 → g2 < g1 → 0 < T →
        (twoOscAmpQuat (restingGapRadius 0 lam (upsetR1 r2 (g1 - g2) T) t)
          (restingGapRadius 0 lam r2 t) g1 g2 T).re ^ 2 = 1 / 5 ∧
        (twoOscAmpQuat (restingGapRadius 0 lam (upsetR1 r2 (g1 - g2) T) t)
          (restingGapRadius 0 lam r2 t) g1 g2 T).imI ^ 2 = 4 / 5))) := by
  -- Proof of Part (a1)
  have hPartA1 : ∀ (r1 r2 g1 g2 T : ℝ), 0 < r1 → 0 < r2 → g2 < g1 → 0 < T →
      let q := twoOscAmpQuat r1 r2 g1 g2
      q 0 = ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ ∧
      (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, ‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ =
        (g1 - g2) * (twoOscAmp1 r1 r2 g1 g2 τ * twoOscAmp2 r1 r2 g1 g2 τ)) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
          (-((g1 - g2) ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2)) τ ∧
        -((g1 - g2) ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) =
          -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) ∧
        -((g1 - g2) ^ 2 * (q τ).re ^ 2 * (q τ).imI ^ 2) < 0) ∧
      ((q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T)) ∧
      ((q T).imI ^ 2 < (q T).re ^ 2 ↔ Real.log (r2 / r1) < (g1 - g2) * T) ∧
      ((q T).imI ^ 2 < (q T).re ^ 2 ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2) ∧
      ((q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1) := by
    intro r1 r2 g1 g2 T hr1 hr2 hg hT
    dsimp only
    obtain ⟨h0, hnorm, _, hrhs_norm, hode, henergy⟩ := twoOscAmpQuat_properties hr1 hr2 g1 g2
    have hΔ : 0 < g1 - g2 := by linarith
    have hrhs_pos : ∀ τ : ℝ,
        ‖loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ)
          (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))‖ =
        (g1 - g2) * (twoOscAmp1 r1 r2 g1 g2 τ * twoOscAmp2 r1 r2 g1 g2 τ) := fun τ => by
      rw [hrhs_norm τ, abs_of_pos hΔ]
    obtain ⟨hwin, hrev⟩ := twoOscAmpQuat_win_iff hr1 hr2 g1 g2 T
    have hlog_iff : r2 / r1 < Real.exp ((g1 - g2) * T) ↔ Real.log (r2 / r1) < (g1 - g2) * T :=
      (Real.log_lt_iff_lt_exp (div_pos hr2 hr1)).symm
    have hT_iff : Real.log (r2 / r1) < (g1 - g2) * T ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2 := by
      rw [one_div_mul_eq_div, div_lt_iff₀ hT]
    refine ⟨h0, fun _ => ⟨rfl, rfl⟩, hnorm, hode, hrhs_pos, fun τ => ⟨henergy τ, ?_, ?_⟩,
      hwin, hwin.trans hlog_iff, hwin.trans (hlog_iff.trans hT_iff), hrev⟩
    · rw [hrhs_pos τ]
      simp only [twoOscAmpQuat]
      ring
    · have hZp := twoOscAmpPartition_pos hr1 hr2 g1 g2 τ
      have ha1 : 0 < twoOscAmp1 r1 r2 g1 g2 τ :=
        div_pos (mul_pos hr1 (Real.exp_pos _)) (Real.sqrt_pos.mpr hZp)
      have ha2 : 0 < twoOscAmp2 r1 r2 g1 g2 τ :=
        div_pos (mul_pos hr2 (Real.exp_pos _)) (Real.sqrt_pos.mpr hZp)
      simp only [twoOscAmpQuat]
      have hpos : 0 < (g1 - g2) ^ 2 * twoOscAmp1 r1 r2 g1 g2 τ ^ 2 * twoOscAmp2 r1 r2 g1 g2 τ ^ 2 :=
        by positivity
      linarith
  -- Proof of Part (a2)
  have hPartA2 : ∀ (r_rest δ T : ℝ), 0 < δ → δ < r_rest → 0 < T →
      let η := δ / r_rest
      0 < η ∧ η < 1 ∧
      (r_rest + δ) / (r_rest - δ) = (1 + η) / (1 - η) ∧
      0 < ringUpsetThreshold η T ∧
      Tendsto (fun η' : ℝ => ringUpsetThreshold η' T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) ∧
      (∀ g1 g2 : ℝ,
        (twoOscAmpQuat (r_rest - δ) (r_rest + δ) g1 g2 T).re ^ 2 <
          (twoOscAmpQuat (r_rest - δ) (r_rest + δ) g1 g2 T).imI ^ 2 ↔
        g1 - g2 < ringUpsetThreshold η T) ∧
      (∀ g2 : ℝ,
        (twoOscAmpQuat (r_rest - δ) (r_rest + δ) (g2 + ringUpsetThreshold η T) g2 T).re ^ 2 =
          (twoOscAmpQuat (r_rest - δ) (r_rest + δ) (g2 + ringUpsetThreshold η T) g2 T).imI ^ 2) ∧
      (∀ (r1 r2 g1 g2 : ℝ),
        r_rest - δ ≤ r1 → r1 ≤ r_rest + δ →
        r_rest - δ ≤ r2 → r2 ≤ r_rest + δ →
        0 < r1 ∧ 0 < r2 ∧
        r2 / r1 ≤ (r_rest + δ) / (r_rest - δ) ∧
        r1 / r2 ≤ (r_rest + δ) / (r_rest - δ) ∧
        (ringUpsetThreshold η T < g1 - g2 →
          g2 < g1 ∧
          (∀ τ : ℝ, T ≤ τ →
            (twoOscAmpQuat r1 r2 g1 g2 τ).imI ^ 2 < (twoOscAmpQuat r1 r2 g1 g2 τ).re ^ 2 ∧
            (twoOscAmpQuat r2 r1 g1 g2 τ).imI ^ 2 < (twoOscAmpQuat r2 r1 g1 g2 τ).re ^ 2))) := by
    intro r_rest δ T hδ hδr hT
    dsimp only
    have hr_pos : 0 < r_rest := lt_trans hδ hδr
    have hη_pos : 0 < δ / r_rest := div_pos hδ hr_pos
    have hη_lt1 : δ / r_rest < 1 := (div_lt_one hr_pos).mpr hδr
    have hsub_pos : 0 < r_rest - δ := by linarith
    have hadd_pos : 0 < r_rest + δ := by linarith
    have h1m_pos : 0 < 1 - δ / r_rest := by linarith
    have hrat_eq : (r_rest + δ) / (r_rest - δ) = (1 + δ / r_rest) / (1 - δ / r_rest) := by
      field_simp [hr_pos.ne', hsub_pos.ne']
    have hrat_gt1 : 1 < (1 + δ / r_rest) / (1 - δ / r_rest) := by
      rw [one_lt_div h1m_pos]; linarith
    have hth_pos : 0 < ringUpsetThreshold (δ / r_rest) T := by
      unfold ringUpsetThreshold
      exact mul_pos (one_div_pos.mpr hT) (Real.log_pos hrat_gt1)
    have hsharp : ∀ g1 g2 : ℝ,
        (twoOscAmpQuat (r_rest - δ) (r_rest + δ) g1 g2 T).re ^ 2 <
          (twoOscAmpQuat (r_rest - δ) (r_rest + δ) g1 g2 T).imI ^ 2 ↔
        g1 - g2 < ringUpsetThreshold (δ / r_rest) T := fun g1 g2 => by
      rw [(twoOscAmpQuat_win_iff hsub_pos hadd_pos g1 g2 T).2, hrat_eq]
      rw [← Real.lt_log_iff_exp_lt (by positivity : 0 < (1 + δ / r_rest) / (1 - δ / r_rest))]
      unfold ringUpsetThreshold
      rw [one_div_mul_eq_div, lt_div_iff₀ hT]
    have htie : ∀ g2 : ℝ,
        (twoOscAmpQuat (r_rest - δ) (r_rest + δ) (g2 + ringUpsetThreshold (δ / r_rest) T) g2 T).re ^ 2 =
          (twoOscAmpQuat (r_rest - δ) (r_rest + δ) (g2 + ringUpsetThreshold (δ / r_rest) T) g2 T).imI ^ 2 := by
      intro g2
      have harg : T * (g2 + ringUpsetThreshold (δ / r_rest) T) =
          T * g2 + Real.log ((1 + δ / r_rest) / (1 - δ / r_rest)) := by
        unfold ringUpsetThreshold
        field_simp [hT.ne']
      have hexp_eq : Real.exp (T * (g2 + ringUpsetThreshold (δ / r_rest) T)) =
          Real.exp (T * g2) * ((r_rest + δ) / (r_rest - δ)) := by
        rw [harg, Real.exp_add, Real.exp_log (by positivity : 0 < (1 + δ / r_rest) / (1 - δ / r_rest)),
          ← hrat_eq]
      have hnum_eq : (r_rest - δ) * Real.exp (T * (g2 + ringUpsetThreshold (δ / r_rest) T)) =
          (r_rest + δ) * Real.exp (T * g2) := by
        rw [hexp_eq]
        field_simp [hsub_pos.ne']
      simp only [twoOscAmpQuat, twoOscAmp1, twoOscAmp2]
      rw [hnum_eq]
    refine ⟨hη_pos, hη_lt1, hrat_eq, hth_pos, ringUpsetThreshold_tendsto_zero, hsharp, htie, ?_⟩
    intro r1 r2 g1 g2 hr1_lo hr1_hi hr2_lo hr2_hi
    have hr1_pos : 0 < r1 := lt_of_lt_of_le hsub_pos hr1_lo
    have hr2_pos : 0 < r2 := lt_of_lt_of_le hsub_pos hr2_lo
    have hrat_le : r2 / r1 ≤ (r_rest + δ) / (r_rest - δ) := by
      calc r2 / r1 ≤ (r_rest + δ) / r1 := div_le_div_of_nonneg_right hr2_hi (le_of_lt hr1_pos)
        _ ≤ (r_rest + δ) / (r_rest - δ) :=
          div_le_div_of_nonneg_left (by linarith) hsub_pos hr1_lo
    have hrat_le_sym : r1 / r2 ≤ (r_rest + δ) / (r_rest - δ) := by
      calc r1 / r2 ≤ (r_rest + δ) / r2 := div_le_div_of_nonneg_right hr1_hi (le_of_lt hr2_pos)
        _ ≤ (r_rest + δ) / (r_rest - δ) :=
          div_le_div_of_nonneg_left (by linarith) hsub_pos hr2_lo
    refine ⟨hr1_pos, hr2_pos, hrat_le, hrat_le_sym, fun hgap => ?_⟩
    have hg : g2 < g1 := by linarith
    have hlog_lt : Real.log ((1 + δ / r_rest) / (1 - δ / r_rest)) < (g1 - g2) * T := by
      unfold ringUpsetThreshold at hgap
      rw [one_div_mul_eq_div, div_lt_iff₀ hT] at hgap
      exact hgap
    refine ⟨hg, fun τ hτ => ?_⟩
    have hT_le_τ : (g1 - g2) * T ≤ (g1 - g2) * τ :=
      mul_le_mul_of_nonneg_left hτ (by linarith)
    refine ⟨?_, ?_⟩
    · rw [(twoOscAmpQuat_win_iff hr1_pos hr2_pos g1 g2 τ).1]
      have hlog_le : Real.log (r2 / r1) ≤ Real.log ((1 + δ / r_rest) / (1 - δ / r_rest)) := by
        rw [← hrat_eq]
        exact Real.log_le_log (div_pos hr2_pos hr1_pos) hrat_le
      exact (Real.log_lt_iff_lt_exp (div_pos hr2_pos hr1_pos)).mp (by linarith)
    · rw [(twoOscAmpQuat_win_iff hr2_pos hr1_pos g1 g2 τ).1]
      have hlog_le : Real.log (r1 / r2) ≤ Real.log ((1 + δ / r_rest) / (1 - δ / r_rest)) := by
        rw [← hrat_eq]
        exact Real.log_le_log (div_pos hr1_pos hr2_pos) hrat_le_sym
      exact (Real.log_lt_iff_lt_exp (div_pos hr1_pos hr2_pos)).mp (by linarith)
  -- Proof of Part (a3)
  have hPartA3 : ∀ (r2 g1 g2 T : ℝ), 0 < r2 → g2 < g1 → 0 < T →
      let r1_u := upsetR1 r2 (g1 - g2) T
      let q_u := twoOscAmpQuat r1_u r2 g1 g2
      0 < r1_u ∧ r1_u < r2 / 2 ∧ r1_u < r2 ∧
      r2 / r1_u = 2 * Real.exp ((g1 - g2) * T) ∧
      (q_u T).re ^ 2 = 1 / 5 ∧
      (q_u T).imI ^ 2 = 4 / 5 ∧
      (q_u T).re ^ 2 < (q_u T).imI ^ 2 := by
    intro r2 g1 g2 T hr2 hg hT
    dsimp only
    have hΔT : 0 < (g1 - g2) * T := mul_pos (by linarith) hT
    have hexp_gt1 : 1 < Real.exp ((g1 - g2) * T) := Real.one_lt_exp_iff.mpr hΔT
    have hr1_pos : 0 < upsetR1 r2 (g1 - g2) T := by
      unfold upsetR1; positivity
    have hr1_lt_half : upsetR1 r2 (g1 - g2) T < r2 / 2 := by
      unfold upsetR1
      rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
      nlinarith
    have hr1_lt : upsetR1 r2 (g1 - g2) T < r2 := by linarith
    have hrat : r2 / upsetR1 r2 (g1 - g2) T = 2 * Real.exp ((g1 - g2) * T) := by
      unfold upsetR1
      have he : Real.exp ((g1 - g2) * T) ≠ 0 := (Real.exp_pos _).ne'
      field_simp [hr2.ne', he]
    have hterm1 : (upsetR1 r2 (g1 - g2) T) ^ 2 * Real.exp (2 * T * g1) =
        (1 / 4 : ℝ) * (r2 ^ 2 * Real.exp (2 * T * g2)) := by
      unfold upsetR1
      have he_sq : Real.exp ((g1 - g2) * T) ^ 2 = Real.exp (2 * T * g1 - 2 * T * g2) := by
        rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      have he_split : Real.exp (2 * T * g1) =
          Real.exp (2 * T * g1 - 2 * T * g2) * Real.exp (2 * T * g2) := by
        rw [← Real.exp_add]; congr 1; ring
      have he_ne : Real.exp (2 * T * g1 - 2 * T * g2) ≠ 0 := (Real.exp_pos _).ne'
      rw [div_pow, mul_pow, he_sq, he_split]
      field_simp [he_ne]
      ring
    have hZeq : twoOscAmpPartition (upsetR1 r2 (g1 - g2) T) r2 g1 g2 T =
        (5 / 4 : ℝ) * (r2 ^ 2 * Real.exp (2 * T * g2)) := by
      unfold twoOscAmpPartition
      rw [hterm1]
      ring
    have hbase_pos : 0 < r2 ^ 2 * Real.exp (2 * T * g2) :=
      mul_pos (sq_pos_of_pos hr2) (Real.exp_pos _)
    have hZp : 0 < twoOscAmpPartition (upsetR1 r2 (g1 - g2) T) r2 g1 g2 T := by
      rw [hZeq]; positivity
    have hre_sq : (twoOscAmpQuat (upsetR1 r2 (g1 - g2) T) r2 g1 g2 T).re ^ 2 = 1 / 5 := by
      simp only [twoOscAmpQuat, twoOscAmp1, div_pow, mul_pow, Real.sq_sqrt (le_of_lt hZp),
        ← Real.exp_nat_mul]
      rw [show (2 : ℕ) * (T * g1) = 2 * T * g1 by push_cast; ring, hterm1, hZeq]
      field_simp [hbase_pos.ne']
    have him_sq : (twoOscAmpQuat (upsetR1 r2 (g1 - g2) T) r2 g1 g2 T).imI ^ 2 = 4 / 5 := by
      simp only [twoOscAmpQuat, twoOscAmp2, div_pow, mul_pow, Real.sq_sqrt (le_of_lt hZp),
        ← Real.exp_nat_mul]
      rw [show (2 : ℕ) * (T * g2) = 2 * T * g2 by push_cast; ring, hZeq]
      field_simp [hbase_pos.ne']
    exact ⟨hr1_pos, hr1_lt_half, hr1_lt, hrat, hre_sq, him_sq, by linarith⟩
  -- Proof of Part (a4)
  have hPartA4 : ∀ (T : ℝ), 0 < T →
      (1 + (1 / 5 : ℝ)) / (1 - (1 / 5 : ℝ)) = 3 / 2 ∧
      ringUpsetThreshold (1 / 5) T = (1 / T) * Real.log (3 / 2) ∧
      6 * ringUpsetThreshold (1 / 5) T < (1 / T) * Real.log 15 ∧
      ((1 / 40 : ℝ) + (1 / 100 : ℝ)) / ((1 / 40 : ℝ) - (1 / 100 : ℝ)) = 7 / 3 ∧
      (1 / 100 : ℝ) / (1 / 40 : ℝ) = 2 / 5 ∧
      ringUpsetThreshold (2 / 5) T = (1 / T) * Real.log (7 / 3) ∧
      3 * ringUpsetThreshold (2 / 5) T < (1 / T) * Real.log 15 ∧
      ringUpsetThreshold (1 / 5) T < 1 / T ∧
      ringUpsetThreshold (2 / 5) T < 1 / T ∧
      1 / T < (1 / T) * Real.log 15 ∧
      (∀ r1 r2 : ℝ,
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r1 → r1 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r2 → r2 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
        (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
      (∀ r_rest : ℝ, 0 < r_rest →
        (∀ r1 r2 : ℝ,
          r_rest - (1 / 5) * r_rest ≤ r1 → r1 ≤ r_rest + (1 / 5) * r_rest →
          r_rest - (1 / 5) * r_rest ≤ r2 → r2 ≤ r_rest + (1 / 5) * r_rest →
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
        (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).re ^ 2 <
          (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).imI ^ 2) := by
    intro T hT
    have h15_eq : (1 + (1 / 5 : ℝ)) / (1 - (1 / 5 : ℝ)) = 3 / 2 := by norm_num
    have h25_eq : (1 + (2 / 5 : ℝ)) / (1 - (2 / 5 : ℝ)) = 7 / 3 := by norm_num
    have hth15 : ringUpsetThreshold (1 / 5) T = (1 / T) * Real.log (3 / 2) := by
      unfold ringUpsetThreshold; rw [h15_eq]
    have hth25 : ringUpsetThreshold (2 / 5) T = (1 / T) * Real.log (7 / 3) := by
      unfold ringUpsetThreshold; rw [h25_eq]
    have hlog6 : 6 * Real.log (3 / 2 : ℝ) < Real.log 15 := by
      have hpow : Real.log ((3 / 2 : ℝ) ^ 6) = 6 * Real.log (3 / 2 : ℝ) := by
        rw [Real.log_pow]; norm_num
      rw [← hpow]
      exact Real.log_lt_log (by positivity) (by norm_num)
    have hlog3 : 3 * Real.log (7 / 3 : ℝ) < Real.log 15 := by
      have hpow : Real.log ((7 / 3 : ℝ) ^ 3) = 3 * Real.log (7 / 3 : ℝ) := by
        rw [Real.log_pow]; norm_num
      rw [← hpow]
      exact Real.log_lt_log (by positivity) (by norm_num)
    have he_gt : (7 / 3 : ℝ) < Real.exp 1 := lt_trans (by norm_num) Real.exp_one_gt_d9
    have he_gt32 : (3 / 2 : ℝ) < Real.exp 1 := lt_trans (by norm_num) he_gt
    have he_lt15 : Real.exp 1 < 15 := lt_trans Real.exp_one_lt_d9 (by norm_num)
    have hlog32_lt1 : Real.log (3 / 2 : ℝ) < 1 :=
      (Real.log_lt_iff_lt_exp (by norm_num)).mpr he_gt32
    have hlog73_lt1 : Real.log (7 / 3 : ℝ) < 1 :=
      (Real.log_lt_iff_lt_exp (by norm_num)).mpr he_gt
    have h1_lt_log15 : 1 < Real.log 15 :=
      (Real.lt_log_iff_exp_lt (by norm_num)).mpr he_lt15
    have hinvT : 0 < 1 / T := one_div_pos.mpr hT
    have hsep6 : 6 * ringUpsetThreshold (1 / 5) T < (1 / T) * Real.log 15 := by
      rw [hth15, show 6 * ((1 / T) * Real.log (3 / 2)) = (1 / T) * (6 * Real.log (3 / 2)) by ring]
      exact mul_lt_mul_of_pos_left hlog6 hinvT
    have hsep3 : 3 * ringUpsetThreshold (2 / 5) T < (1 / T) * Real.log 15 := by
      rw [hth25, show 3 * ((1 / T) * Real.log (7 / 3)) = (1 / T) * (3 * Real.log (7 / 3)) by ring]
      exact mul_lt_mul_of_pos_left hlog3 hinvT
    have hth15_lt : ringUpsetThreshold (1 / 5) T < 1 / T := by
      rw [hth15]
      calc (1 / T) * Real.log (3 / 2) < (1 / T) * 1 := mul_lt_mul_of_pos_left hlog32_lt1 hinvT
        _ = 1 / T := mul_one _
    have hth25_lt : ringUpsetThreshold (2 / 5) T < 1 / T := by
      rw [hth25]
      calc (1 / T) * Real.log (7 / 3) < (1 / T) * 1 := mul_lt_mul_of_pos_left hlog73_lt1 hinvT
        _ = 1 / T := mul_one _
    have h1T_lt : 1 / T < (1 / T) * Real.log 15 := by
      calc 1 / T = (1 / T) * 1 := (mul_one _).symm
        _ < (1 / T) * Real.log 15 := mul_lt_mul_of_pos_left h1_lt_log15 hinvT
    have hwin25 : ∀ r1 r2 : ℝ,
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r1 → r1 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r2 → r2 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
        (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2 := by
      intro r1 r2 h1l h1u h2l h2u
      have hband := (hPartA2 (1 / 40) (1 / 100) T (by norm_num) (by norm_num) hT).2.2.2.2.2.2.2
        r1 r2 (1 / T) 0 h1l h1u h2l h2u
      have hη : (1 / 100 : ℝ) / (1 / 40 : ℝ) = 2 / 5 := by norm_num
      exact (hband.2.2.2.2 (by rw [hη, sub_zero]; exact hth25_lt)).2 T le_rfl
    have hr_dep : ∀ r_rest : ℝ, 0 < r_rest →
        (∀ r1 r2 : ℝ,
          r_rest - (1 / 5) * r_rest ≤ r1 → r1 ≤ r_rest + (1 / 5) * r_rest →
          r_rest - (1 / 5) * r_rest ≤ r2 → r2 ≤ r_rest + (1 / 5) * r_rest →
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
        (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).re ^ 2 <
          (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).imI ^ 2 := by
      intro r_rest hr_pos
      refine ⟨fun r1 r2 h1l h1u h2l h2u => ?_, ?_⟩
      · have hband := (hPartA2 r_rest ((1 / 5) * r_rest) T (by positivity) (by linarith) hT).2.2.2.2.2.2.2
          r1 r2 (1 / T) 0 h1l h1u h2l h2u
        have hη : (1 / 5) * r_rest / r_rest = 1 / 5 := by field_simp [hr_pos.ne']
        exact (hband.2.2.2.2 (by rw [hη, sub_zero]; exact hth15_lt)).2 T le_rfl
      · rw [(twoOscAmpQuat_win_iff (by positivity) hr_pos (1 / T) 0 T).2]
        have harg : (1 / T - 0) * T = 1 := by field_simp [hT.ne']; ring
        have hrat : r_rest / (r_rest / 15) = 15 := by field_simp [hr_pos.ne']
        rw [harg, hrat]
        exact he_lt15
    exact ⟨h15_eq, hth15, hsep6, by norm_num, by norm_num, hth25, hsep3,
      hth15_lt, hth25_lt, h1T_lt, hwin25, hr_dep⟩
  -- Proof of Part (b1)
  have hPartB1 : ∀ (r_rest lam r0 : ℝ), 0 < r_rest → 0 < lam → 0 < r0 →
      let r := restingGapRadius r_rest lam r0
      r 0 = r0 ∧
      (∀ t : ℝ, HasDerivAt r (-lam * (r t - r_rest)) t) ∧
      (∀ t : ℝ, 0 ≤ t → min r_rest r0 ≤ r t ∧ r t ≤ max r_rest r0 ∧ 0 < r t) ∧
      ((∀ t : ℝ, r t = r0) ↔ r0 = r_rest) ∧
      Tendsto r atTop (nhds r_rest) ∧
      (∀ t : ℝ, |r t - r_rest| = |r0 - r_rest| * Real.exp (-lam * t)) ∧
      (∀ δ : ℝ, 0 < δ → δ < |r0 - r_rest| → ∀ t : ℝ, t < gapClearTime r_rest lam r0 δ →
        δ < |r t - r_rest|) := by
    intro r_rest lam r0 hr_pos hlam hr0
    dsimp only
    have h0 : restingGapRadius r_rest lam r0 0 = r0 := by
      unfold restingGapRadius; simp
    have hode : ∀ t : ℝ, HasDerivAt (restingGapRadius r_rest lam r0)
        (-lam * (restingGapRadius r_rest lam r0 t - r_rest)) t := fun t => by
      unfold restingGapRadius
      have hm : HasDerivAt (fun x : ℝ => -lam * x) (-lam) t := by
        simpa using (hasDerivAt_id t).const_mul (-lam)
      have he := (hm.exp).const_mul (r0 - r_rest)
      convert he.const_add r_rest using 1
      ring
    have hinv : ∀ t : ℝ, 0 ≤ t →
        min r_rest r0 ≤ restingGapRadius r_rest lam r0 t ∧
        restingGapRadius r_rest lam r0 t ≤ max r_rest r0 ∧
        0 < restingGapRadius r_rest lam r0 t := fun t ht => by
      have he_pos : 0 < Real.exp (-lam * t) := Real.exp_pos _
      have he_le1 : Real.exp (-lam * t) ≤ 1 := by
        rw [Real.exp_le_one_iff]; nlinarith
      have hconv : restingGapRadius r_rest lam r0 t =
          (1 - Real.exp (-lam * t)) * r_rest + Real.exp (-lam * t) * r0 := by
        unfold restingGapRadius; ring
      have hlo : min r_rest r0 ≤ restingGapRadius r_rest lam r0 t := by
        rw [hconv]
        have h1 : (1 - Real.exp (-lam * t)) * min r_rest r0 ≤ (1 - Real.exp (-lam * t)) * r_rest :=
          mul_le_mul_of_nonneg_left (min_le_left _ _) (by linarith)
        have h2 : Real.exp (-lam * t) * min r_rest r0 ≤ Real.exp (-lam * t) * r0 :=
          mul_le_mul_of_nonneg_left (min_le_right _ _) (le_of_lt he_pos)
        linarith
      have hhi : restingGapRadius r_rest lam r0 t ≤ max r_rest r0 := by
        rw [hconv]
        have h1 : (1 - Real.exp (-lam * t)) * r_rest ≤ (1 - Real.exp (-lam * t)) * max r_rest r0 :=
          mul_le_mul_of_nonneg_left (le_max_left _ _) (by linarith)
        have h2 : Real.exp (-lam * t) * r0 ≤ Real.exp (-lam * t) * max r_rest r0 :=
          mul_le_mul_of_nonneg_left (le_max_right _ _) (le_of_lt he_pos)
        linarith
      exact ⟨hlo, hhi, lt_of_lt_of_le (lt_min hr_pos hr0) hlo⟩
    have hfix : (∀ t : ℝ, restingGapRadius r_rest lam r0 t = r0) ↔ r0 = r_rest := by
      constructor
      · intro h
        have h1 := h 1
        unfold restingGapRadius at h1
        have he_lt1 : Real.exp (-lam * 1) < 1 := by
          rw [Real.exp_lt_one_iff]; linarith
        nlinarith
      · intro h t
        unfold restingGapRadius
        rw [h]; ring
    have htend : Tendsto (restingGapRadius r_rest lam r0) atTop (nhds r_rest) := by
      unfold restingGapRadius
      have hneg : Tendsto (fun t : ℝ => -lam * t) atTop atBot := by
        have h := Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop hlam)
        convert h using 1
        funext t; simp [neg_mul]
      have hexp : Tendsto (fun t : ℝ => Real.exp (-lam * t)) atTop (nhds 0) :=
        Real.tendsto_exp_atBot.comp hneg
      simpa using tendsto_const_nhds.add (hexp.const_mul (r0 - r_rest))
    have habs : ∀ t : ℝ, |restingGapRadius r_rest lam r0 t - r_rest| =
        |r0 - r_rest| * Real.exp (-lam * t) := fun t => by
      unfold restingGapRadius
      rw [show r_rest + (r0 - r_rest) * Real.exp (-lam * t) - r_rest =
          (r0 - r_rest) * Real.exp (-lam * t) by ring, abs_mul,
        abs_of_pos (Real.exp_pos _)]
    have hearliest : ∀ δ : ℝ, 0 < δ → δ < |r0 - r_rest| → ∀ t : ℝ,
        t < gapClearTime r_rest lam r0 δ → δ < |restingGapRadius r_rest lam r0 t - r_rest| := by
      intro δ hδ hδ_lt t ht
      have hdiff_pos : 0 < |r0 - r_rest| := lt_trans hδ hδ_lt
      have hrat_gt1 : 1 < |r0 - r_rest| / δ := (one_lt_div hδ).mpr hδ_lt
      have hlog_pos : 0 < Real.log (|r0 - r_rest| / δ) := Real.log_pos hrat_gt1
      have hdiv_pos : 0 < Real.log (|r0 - r_rest| / δ) / lam := div_pos hlog_pos hlam
      have hgc : gapClearTime r_rest lam r0 δ = Real.log (|r0 - r_rest| / δ) / lam := by
        unfold gapClearTime; exact max_eq_right (le_of_lt hdiv_pos)
      rw [hgc] at ht
      have hlt_log : lam * t < Real.log (|r0 - r_rest| / δ) := by
        have h := (lt_div_iff₀ hlam).mp ht; linarith
      have hexp_gt : δ / |r0 - r_rest| < Real.exp (-lam * t) := by
        calc δ / |r0 - r_rest|
            = (|r0 - r_rest| / δ)⁻¹ := (inv_div _ _).symm
          _ = (Real.exp (Real.log (|r0 - r_rest| / δ)))⁻¹ := by
              rw [Real.exp_log (div_pos hdiff_pos hδ)]
          _ = Real.exp (-Real.log (|r0 - r_rest| / δ)) := (Real.exp_neg _).symm
          _ < Real.exp (-lam * t) := Real.exp_lt_exp.mpr (by linarith)
      rw [habs t]
      calc δ = |r0 - r_rest| * (δ / |r0 - r_rest|) := (mul_div_cancel₀ δ hdiff_pos.ne').symm
        _ < |r0 - r_rest| * Real.exp (-lam * t) := mul_lt_mul_of_pos_left hexp_gt hdiff_pos
    exact ⟨h0, hode, hinv, hfix, htend, habs, hearliest⟩
  -- Proof of Part (b2)
  have hPartB2 : ∀ (r_rest lam r_win r_bg0 δ T g1 g2 : ℝ),
      0 < lam → r_rest < r_win → 0 < r_bg0 → 0 < δ → δ < r_rest → 0 < T →
      ringUpsetThreshold (δ / r_rest) T < g1 - g2 →
      let t_clear := max (gapClearTime r_rest lam r_win δ) (gapClearTime r_rest lam r_bg0 δ)
      0 ≤ t_clear ∧
      (∀ t : ℝ, 0 ≤ t → 0 < restingGapRadius r_rest lam r_bg0 t) ∧
      (∀ t : ℝ, restingGapRadius r_rest lam r_rest t = r_rest) ∧
      (∀ t : ℝ, restingGapRadius r_rest lam r_win t - r_rest =
          (r_win - r_rest) * Real.exp (-lam * t) ∧
        0 < restingGapRadius r_rest lam r_win t - r_rest) ∧
      (∀ t : ℝ, t_clear ≤ t →
        r_rest - δ ≤ restingGapRadius r_rest lam r_win t ∧
        restingGapRadius r_rest lam r_win t ≤ r_rest + δ ∧
        r_rest - δ ≤ restingGapRadius r_rest lam r_bg0 t ∧
        restingGapRadius r_rest lam r_bg0 t ≤ r_rest + δ ∧
        (∀ τ : ℝ, T ≤ τ →
          (twoOscAmpQuat (restingGapRadius r_rest lam r_bg0 t)
            (restingGapRadius r_rest lam r_win t) g1 g2 τ).imI ^ 2 <
          (twoOscAmpQuat (restingGapRadius r_rest lam r_bg0 t)
            (restingGapRadius r_rest lam r_win t) g1 g2 τ).re ^ 2) ∧
        (∀ τ : ℝ, T ≤ τ →
          (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
            (restingGapRadius r_rest lam r_bg0 t) g1 g2 τ).imI ^ 2 <
          (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
            (restingGapRadius r_rest lam r_bg0 t) g1 g2 τ).re ^ 2)) := by
    intro r_rest lam r_win r_bg0 δ T g1 g2 hlam hwin hbg0 hδ hδr hT hgap
    dsimp only
    have hr_pos : 0 < r_rest := lt_trans hδ hδr
    have hbg_pos : ∀ t : ℝ, 0 ≤ t → 0 < restingGapRadius r_rest lam r_bg0 t := fun t ht =>
      ((hPartB1 r_rest lam r_bg0 hr_pos hlam hbg0).2.2.1 t ht).2.2
    have hbg_rest : ∀ t : ℝ, restingGapRadius r_rest lam r_rest t = r_rest := fun t => by
      unfold restingGapRadius; ring
    have hexcess : ∀ t : ℝ, restingGapRadius r_rest lam r_win t - r_rest =
        (r_win - r_rest) * Real.exp (-lam * t) ∧
        0 < restingGapRadius r_rest lam r_win t - r_rest := fun t => by
      have heq : restingGapRadius r_rest lam r_win t - r_rest =
          (r_win - r_rest) * Real.exp (-lam * t) := by
        unfold restingGapRadius; ring
      exact ⟨heq, by rw [heq]; exact mul_pos (by linarith) (Real.exp_pos _)⟩
    have ht0 : 0 ≤ max (gapClearTime r_rest lam r_win δ) (gapClearTime r_rest lam r_bg0 δ) :=
      le_trans (le_max_left _ _) (le_max_left _ _)
    refine ⟨ht0, hbg_pos, hbg_rest, hexcess, fun t ht => ?_⟩
    obtain ⟨hw_lo, hw_hi⟩ := restingGapRadius_clears_band hlam hδ (le_trans (le_max_left _ _) ht)
    obtain ⟨hb_lo, hb_hi⟩ := restingGapRadius_clears_band hlam hδ (le_trans (le_max_right _ _) ht)
    have hband := (hPartA2 r_rest δ T hδ hδr hT).2.2.2.2.2.2.2
    have hwin_both := (hband (restingGapRadius r_rest lam r_bg0 t)
      (restingGapRadius r_rest lam r_win t) g1 g2 hb_lo hb_hi hw_lo hw_hi).2.2.2.2 hgap
    exact ⟨hw_lo, hw_hi, hb_lo, hb_hi, fun τ hτ => (hwin_both.2 τ hτ).1,
      fun τ hτ => (hwin_both.2 τ hτ).2⟩
  -- Proof of Part (b3)
  have hPartB3 :
      (∀ (c r1 r2 g1 g2 τ : ℝ), 0 < c →
        twoOscAmpQuat (c * r1) (c * r2) g1 g2 τ = twoOscAmpQuat r1 r2 g1 g2 τ) ∧
      (∀ (r1 r2 lam g1 g2 t τ : ℝ), 0 < r1 → 0 < r2 →
        0 < restingGapRadius 0 lam r1 t ∧
        0 < restingGapRadius 0 lam r2 t ∧
        restingGapRadius 0 lam r2 t / restingGapRadius 0 lam r1 t = r2 / r1 ∧
        twoOscAmpQuat (restingGapRadius 0 lam r1 t) (restingGapRadius 0 lam r2 t) g1 g2 τ =
          twoOscAmpQuat r1 r2 g1 g2 τ) ∧
      (∀ (r2 lam g1 g2 T t : ℝ), 0 < r2 → g2 < g1 → 0 < T →
        (twoOscAmpQuat (restingGapRadius 0 lam (upsetR1 r2 (g1 - g2) T) t)
          (restingGapRadius 0 lam r2 t) g1 g2 T).re ^ 2 = 1 / 5 ∧
        (twoOscAmpQuat (restingGapRadius 0 lam (upsetR1 r2 (g1 - g2) T) t)
          (restingGapRadius 0 lam r2 t) g1 g2 T).imI ^ 2 = 4 / 5) := by
    have hnon_erase : ∀ (r1 r2 lam g1 g2 t τ : ℝ), 0 < r1 → 0 < r2 →
        0 < restingGapRadius 0 lam r1 t ∧
        0 < restingGapRadius 0 lam r2 t ∧
        restingGapRadius 0 lam r2 t / restingGapRadius 0 lam r1 t = r2 / r1 ∧
        twoOscAmpQuat (restingGapRadius 0 lam r1 t) (restingGapRadius 0 lam r2 t) g1 g2 τ =
          twoOscAmpQuat r1 r2 g1 g2 τ := by
      intro r1 r2 lam g1 g2 t τ hr1 hr2
      have he : 0 < Real.exp (-lam * t) := Real.exp_pos _
      have h1 : restingGapRadius 0 lam r1 t = Real.exp (-lam * t) * r1 := by
        unfold restingGapRadius; ring
      have h2 : restingGapRadius 0 lam r2 t = Real.exp (-lam * t) * r2 := by
        unfold restingGapRadius; ring
      refine ⟨by rw [h1]; exact mul_pos he hr1, by rw [h2]; exact mul_pos he hr2, ?_, ?_⟩
      · rw [h1, h2, mul_div_mul_left _ _ he.ne']
      · rw [h1, h2]
        exact twoOscAmpQuat_scale_invariance he r1 r2 g1 g2 τ
    refine ⟨fun c r1 r2 g1 g2 τ hc => twoOscAmpQuat_scale_invariance hc r1 r2 g1 g2 τ, hnon_erase, ?_⟩
    intro r2 lam g1 g2 T t hr2 hg hT
    have hA3 := hPartA3 r2 g1 g2 T hr2 hg hT
    have heq := (hnon_erase (upsetR1 r2 (g1 - g2) T) r2 lam g1 g2 t T hA3.1 hr2).2.2.2
    rw [heq]
    exact ⟨hA3.2.2.2.2.1, hA3.2.2.2.2.2.1⟩
  exact ⟨⟨hPartA1, hPartA2, hPartA3, hPartA4⟩, ⟨hPartB1, hPartB2, hPartB3⟩⟩

end RestingRingWTA

/-! ============================================================================
    SECTION 2 — THEOREM 2: LINEAR-OPERATOR / SCORE-LEVEL RIVAL CANCELLATION,
    PARAMETRIC OVER-SHARPENING COLLAPSE, BINARY COHERENCE-GATED BYZANTINE
    EXCLUSION & FULL 4-TARGET `S³ ⊂ ℍ` `loheRHS` FLOW
    ============================================================================ -/

section RivalCancellationAndHybridPooling

/-! ### Part (a)–(c) Definitions — Operators, Decorrelated Multi-Sector Scores, Pooling Rules & Full 4-Target `S³` Lohe ODE -/

/-- Three-sector (`Fin 3`) decorrelated target score vectors on `Fin 4`:
donor `k` assigns `1 - ε k` to true target `0`, `ε k` to its own distinct wrong rival `k.succ`,
and `0` to all other targets. -/
def sectorScore3 (ε : Fin 3 → ℝ) (k : Fin 3) (y : Fin 4) : ℝ :=
  if y = 0 then 1 - ε k
  else if y = k.succ then ε k
  else 0

/-- Six-donor (`Fin 6`) Byzantine mixed ensemble on `Fin 4`:
donors `0, 1, 2` are the three noisy decorrelated coherent sectors `sectorScore3 ε`;
donors `3, 4, 5` are colluding Byzantine adversaries assigning `0` to target `0` and `1` to rival `1`. -/
def sectorScoreByz6 (ε : Fin 3 → ℝ) (k : Fin 6) (y : Fin 4) : ℝ :=
  if h : k.val < 3 then sectorScore3 ε ⟨k.val, h⟩ y
  else if y = 1 then 1 else 0

/-- Weighted linear score pooling across `K` donors on `Fin 4`. -/
def pooledScore {K : ℕ} (scores : Fin K → Fin 4 → ℝ) (w : Fin K → ℝ) (y : Fin 4) : ℝ :=
  ∑ k : Fin K, w k * scores k y

/-- Rank-1 outer-product readout operator `scores k ⊗ x : Matrix (Fin 4) (Fin n) ℝ`
mapping a unit query vector `x` (`dotProduct x x = 1`) to donor `k`'s score vector `scores k`
(not a symmetric positive-semidefinite sample covariance matrix; its pooling bridge is definitional
linearity of `Matrix.mulVec`). -/
def sectorReadoutOp {K n : ℕ} (scores : Fin K → Fin 4 → ℝ) (x : Fin n → ℝ) (k : Fin K) :
    Matrix (Fin 4) (Fin n) ℝ :=
  Matrix.vecMulVec (scores k) x

/-- Maximum wrong-rival score over the three non-zero wrong targets `1, 2, 3 : Fin 4`. -/
def maxRivalScore4 (s : Fin 4 → ℝ) : ℝ :=
  max (s 1) (max (s 2) (s 3))

/-- Top-1 margin `s 0 - max_{r ∈ {1,2,3}} s r` of true target `0` over the strongest wrong rival. -/
def topMargin4 (s : Fin 4 → ℝ) : ℝ :=
  s 0 - maxRivalScore4 s

/-- Constant error profile `ε_0 = ε_1 = ε_2 = ε` across 3 decorrelated donors. -/
def constErr3 (ε : ℝ) : Fin 3 → ℝ :=
  fun _ => ε

/-- Equal unweighted 3-donor pooling weights `![1/3, 1/3, 1/3]`. -/
noncomputable def equalWeights3 : Fin 3 → ℝ :=
  ![1 / 3, 1 / 3, 1 / 3]

/-- Concrete heterogeneous noisy 3-donor error profile `![11/20, 3/5, 13/20]` (`55% / 60% / 65%`,
every single donor `< 50%` accurate). -/
noncomputable def heteroErr3 : Fin 3 → ℝ :=
  ![11 / 20, 3 / 5, 13 / 20]

/-- Aggressive single-winner-concentrated 3-donor weights `![9/10, 1/20, 1/20]`. -/
noncomputable def aggWeights3 : Fin 3 → ℝ :=
  ![9 / 10, 1 / 20, 1 / 20]

/-- Equal unweighted 6-donor pooling weights `![1/6, ..., 1/6]`. -/
noncomputable def equalWeights6 : Fin 6 → ℝ :=
  fun _ => 1 / 6

/-- Aggressive concentrated 6-donor weights `![9/10, 1/20, 1/20, 0, 0, 0]` (zeroing Byzantine
donors while over-concentrating on coherent donor `0`). -/
noncomputable def aggWeights6 : Fin 6 → ℝ :=
  ![9 / 10, 1 / 20, 1 / 20, 0, 0, 0]

/-- Coherence-gated hybrid 6-donor weights `![1/3, 1/3, 1/3, 0, 0, 0]` (zeroing Byzantine donors
while preserving balanced uniform pooling across coherent donors). -/
noncomputable def hybridWeights6 : Fin 6 → ℝ :=
  ![1 / 3, 1 / 3, 1 / 3, 0, 0, 0]

/-- Coherence vector `![1, 1/2, 1/2]` on the 3 coherent donors. -/
noncomputable def cohTau3 : Fin 3 → ℝ :=
  ![1, 1 / 2, 1 / 2]

/-- Coherence vector `![1, 1/2, 1/2, 0, 0, 0]` on the 6-donor Byzantine mixed ensemble (`τ_byz = 0`). -/
noncomputable def byzTau6 : Fin 6 → ℝ :=
  ![1, 1 / 2, 1 / 2, 0, 0, 0]

/-- Nonzero sub-threshold Byzantine coherence vector `![1, 1/2, 1/2, 1/5, 1/5, 1/5]`:
on `heteroErr3` with `τ_min = 1/4` and Byzantine coherence `b ≥ 0`, `p = 2` rescues iff
`b² < 7/240`, `p = 1` rescues iff `b < 11/120`, and `p = 0` and every `p ≥ 3` fail for all `b ≥ 0`
(arithmetic; not kernel-stated), so binary gating strictly beats every `p : ℕ` on
`b ∈ (√(7/240), 1/4) ≈ (0.171, 0.25)`, where `b = 1/5` sits (kernel-proved at `b = 1/5`: gating
gives `+11/60`, whereas every `p : ℕ` yields strictly negative margin). -/
noncomputable def byzTau6Soft : Fin 6 → ℝ :=
  ![1, 1 / 2, 1 / 2, 1 / 5, 1 / 5, 1 / 5]

/-- Normalized `τ^p` power-sharpened weights `τ_k^p / ∑_j τ_j^p` (proved in Theorem 2 to be a
valid probability simplex vector parametrically for `Fin 3` when `0 ≤ τ 1, 0 ≤ τ 2, τ 1 < τ 0, τ 2 < τ 0`,
for `byzTau6` at `p = 4`, and for `byzTau6Soft` for all `p : ℕ`). -/
noncomputable def powerWeights {K : ℕ} (τ : Fin K → ℝ) (p : ℕ) : Fin K → ℝ :=
  fun k => (τ k) ^ p / ∑ j : Fin K, (τ j) ^ p

/-- Discontinuous binary coherence pass-gate indicator `1` if `τ_min ≤ τ k`, else `0`. -/
noncomputable def binaryGateIndicator {K : ℕ} (τ : Fin K → ℝ) (τ_min : ℝ) (k : Fin K) : ℝ :=
  if τ_min ≤ τ k then 1 else 0

/-- Binary coherence-gated balanced weights: zero out donors with `τ k < τ_min` via the hard
threshold indicator `1_{τ_k ≥ τ_min}` and distribute uniform simplex weight across surviving
coherent donors (requires at least one passing donor for a positive denominator; by Lean's
`/ 0 = 0`, all-rejected profiles return `0`). -/
noncomputable def binaryGateWeights {K : ℕ} (τ : Fin K → ℝ) (τ_min : ℝ) : Fin K → ℝ :=
  fun k => binaryGateIndicator τ τ_min k / ∑ j : Fin K, binaryGateIndicator τ τ_min j

/-- Denominator `((1 + c₀)/2) exp(R t) + ((1 - c₀)/2) exp(-R t)` of the exact constant-drive
`S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheDenom (c₀ R t : ℝ) : ℝ :=
  ((1 + c₀) / 2) * Real.exp (R * t) + ((1 - c₀) / 2) * Real.exp (-(R * t))

/-- Exact parallel-to-drive coordinate of the constant-drive `S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheUCoeff (c₀ R t : ℝ) : ℝ :=
  (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) / loheDenom c₀ R t

/-- Symmetric 4-target unbiased midpoint `(1/2) • ∑ y : Fin 4, qBasis y = ⟨1/2, 1/2, 1/2, 1/2⟩` on
`S³ ⊂ ℍ`. -/
noncomputable def unbiasedMidQuat4 : ℍ :=
  (1 / 2 : ℝ) • ∑ y : Fin 4, qBasis y

/-- Full 4-target quaternion superposition drive `∑ y : Fin 4, s y • qBasis y = ⟨s 0, s 1, s 2, s 3⟩`
on `ℍ` (zero dropped rivals, zero target aliasing). -/
noncomputable def fourTargetDrive (s : Fin 4 → ℝ) : ℍ :=
  ∑ y : Fin 4, s y • qBasis y

/-- Exact global continuous-time `S³ ≅ SU(2) ⊂ ℍ` Lohe ODE great-circle arc in
`span{unbiasedMidQuat4, fourTargetDrive s}` driven by the full 4-target quaternion drive
`fourTargetDrive s` starting from the unbiased 4-target midpoint `unbiasedMidQuat4`:
`q(t) = loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • (unbiasedMidQuat4 - c₀ • u)`
where `R = ‖fourTargetDrive s‖`, `u = (1 / R) • fourTargetDrive s`, and `c₀ = ⟪unbiasedMidQuat4, u⟫`. -/
noncomputable def loheFourTargetCurve (s : Fin 4 → ℝ) (t : ℝ) : ℍ :=
  let D := fourTargetDrive s
  let R := ‖D‖
  let u := (1 / R) • D
  let c₀ := inner ℝ unbiasedMidQuat4 u
  let q_perp := unbiasedMidQuat4 - c₀ • u
  loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp

/-! ### Private Lemmas for Theorem 2 -/

private lemma fin_sum_univ_six {α : Type*} [AddCommMonoid α] (f : Fin 6 → α) :
    ∑ i : Fin 6, f i = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 := by
  rw [Fin.sum_univ_succ, Fin.sum_univ_five]
  simp [add_assoc]

private lemma linearOp_pooling_eq_pooledScore {K n : ℕ}
    (M : Fin K → Matrix (Fin 4) (Fin n) ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ) (y : Fin 4) :
    ((∑ k : Fin K, w k • M k) *ᵥ x) y = pooledScore (fun k => (M k) *ᵥ x) w y := by
  simp only [Matrix.mulVec, dotProduct, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul,
    pooledScore, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun j _ => by ring

private lemma sectorReadoutOp_unit_readout {K n : ℕ} (scores : Fin K → Fin 4 → ℝ) (w : Fin K → ℝ)
    {x : Fin n → ℝ} (hx : dotProduct x x = 1) :
    (∀ k : Fin K, (sectorReadoutOp scores x k) *ᵥ x = scores k) ∧
    ((∑ k : Fin K, w k • sectorReadoutOp scores x k) *ᵥ x) = pooledScore scores w := by
  have hsingle : ∀ k : Fin K, (sectorReadoutOp scores x k) *ᵥ x = scores k := fun k => by
    funext y
    simp only [sectorReadoutOp, Matrix.mulVec, dotProduct, Matrix.vecMulVec_apply]
    calc ∑ j : Fin n, scores k y * x j * x j
        = scores k y * ∑ j : Fin n, x j * x j := by
            rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => by ring
      _ = scores k y * dotProduct x x := rfl
      _ = scores k y := by rw [hx, mul_one]
  refine ⟨hsingle, ?_⟩
  funext y
  rw [linearOp_pooling_eq_pooledScore]
  simp_rw [hsingle]

private lemma topMargin4_pos_iff (s : Fin 4 → ℝ) :
    0 < topMargin4 s ↔ ∀ r : Fin 3, s r.succ < s 0 := by
  unfold topMargin4 maxRivalScore4
  constructor
  · intro h r
    have hlt : max (s 1) (max (s 2) (s 3)) < s 0 := by linarith
    fin_cases r
    · exact lt_of_le_of_lt (le_max_left _ _) hlt
    · exact lt_of_le_of_lt (le_trans (le_max_left _ _) (le_max_right _ _)) hlt
    · exact lt_of_le_of_lt (le_trans (le_max_right _ _) (le_max_right _ _)) hlt
  · intro h
    have h1 : s 1 < s 0 := h 0
    have h2 : s 2 < s 0 := h 1
    have h3 : s 3 < s 0 := h 2
    have hmax : max (s 1) (max (s 2) (s 3)) < s 0 := max_lt h1 (max_lt h2 h3)
    linarith

private lemma pooledScore_sectorScore3_eval (ε w : Fin 3 → ℝ) :
    pooledScore (sectorScore3 ε) w 0 = ∑ j : Fin 3, w j * (1 - ε j) ∧
    (∀ k : Fin 3, pooledScore (sectorScore3 ε) w k.succ = w k * ε k) := by
  refine ⟨?_, fun k => ?_⟩
  · unfold pooledScore sectorScore3
    simp
  · unfold pooledScore
    rw [Finset.sum_eq_single k]
    · unfold sectorScore3
      have hne : k.succ ≠ (0 : Fin 4) := Fin.succ_ne_zero k
      simp [hne]
    · intro j _ hjk
      unfold sectorScore3
      have hne0 : k.succ ≠ (0 : Fin 4) := Fin.succ_ne_zero k
      have hnej : k.succ ≠ j.succ := fun heq => hjk (Fin.succ_injective _ heq).symm
      simp [hne0, hnej]
    · intro hk; exact absurd (Finset.mem_univ k) hk

private lemma sectorScore3_single_margin (ε : Fin 3 → ℝ) (k : Fin 3) (hε : 0 ≤ ε k) :
    sectorScore3 ε k 0 = 1 - ε k ∧
    sectorScore3 ε k k.succ = ε k ∧
    maxRivalScore4 (sectorScore3 ε k) = ε k ∧
    topMargin4 (sectorScore3 ε k) = 1 - 2 * ε k := by
  have h0 : sectorScore3 ε k 0 = 1 - ε k := by unfold sectorScore3; simp
  have hs : sectorScore3 ε k k.succ = ε k := by
    unfold sectorScore3
    simp [Fin.succ_ne_zero k]
  have hmax : maxRivalScore4 (sectorScore3 ε k) = ε k := by
    unfold maxRivalScore4 sectorScore3
    fin_cases k <;> simpa using hε
  refine ⟨h0, hs, hmax, ?_⟩
  unfold topMargin4
  rw [h0, hmax]
  ring

private lemma powerWeights_parametric_collapse {τ : Fin 3 → ℝ}
    (h1nn : 0 ≤ τ 1) (h2nn : 0 ≤ τ 2) (h1lt : τ 1 < τ 0) (h2lt : τ 2 < τ 0) :
    (∀ p : ℕ, 0 < ∑ j : Fin 3, (τ j) ^ p ∧
      (∀ j : Fin 3, 0 ≤ powerWeights τ p j) ∧
      (∑ j : Fin 3, powerWeights τ p j) = 1) ∧
    Tendsto (fun p : ℕ => powerWeights τ p 0) atTop (nhds 1) ∧
    Tendsto (fun p : ℕ => powerWeights τ p 1) atTop (nhds 0) ∧
    Tendsto (fun p : ℕ => powerWeights τ p 2) atTop (nhds 0) ∧
    (∀ ε : Fin 3 → ℝ, 1 / 2 < ε 0 →
      Tendsto (fun p : ℕ => topMargin4 (pooledScore (sectorScore3 ε) (powerWeights τ p)))
        atTop (nhds (1 - 2 * ε 0)) ∧ 1 - 2 * ε 0 < 0) := by
  have h0pos : 0 < τ 0 := lt_of_le_of_lt h1nn h1lt
  have hτ_nn : ∀ j : Fin 3, 0 ≤ τ j := fun j => by
    fin_cases j
    · exact le_of_lt h0pos
    · exact h1nn
    · exact h2nn
  have hden_pos : ∀ p : ℕ, 0 < ∑ j : Fin 3, (τ j) ^ p := fun p => by
    rw [Fin.sum_univ_three]
    have h0p : 0 < (τ 0) ^ p := pow_pos h0pos p
    have h1p : 0 ≤ (τ 1) ^ p := pow_nonneg h1nn p
    have h2p : 0 ≤ (τ 2) ^ p := pow_nonneg h2nn p
    linarith
  have hsimplex : ∀ p : ℕ, 0 < ∑ j : Fin 3, (τ j) ^ p ∧
      (∀ j : Fin 3, 0 ≤ powerWeights τ p j) ∧
      (∑ j : Fin 3, powerWeights τ p j) = 1 := fun p => by
    have hdp := hden_pos p
    refine ⟨hdp, fun j => div_nonneg (pow_nonneg (hτ_nn j) p) (le_of_lt hdp), ?_⟩
    unfold powerWeights
    rw [← Finset.sum_div, div_self hdp.ne']
  have hr1_nn : 0 ≤ τ 1 / τ 0 := div_nonneg h1nn (le_of_lt h0pos)
  have hr1_lt : τ 1 / τ 0 < 1 := (div_lt_one h0pos).mpr h1lt
  have hr2_nn : 0 ≤ τ 2 / τ 0 := div_nonneg h2nn (le_of_lt h0pos)
  have hr2_lt : τ 2 / τ 0 < 1 := (div_lt_one h0pos).mpr h2lt
  have hlim1 : Tendsto (fun p : ℕ => (τ 1 / τ 0) ^ p) atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hr1_nn hr1_lt
  have hlim2 : Tendsto (fun p : ℕ => (τ 2 / τ 0) ^ p) atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hr2_nn hr2_lt
  have hden_lim : Tendsto (fun p : ℕ => 1 + (τ 1 / τ 0) ^ p + (τ 2 / τ 0) ^ p) atTop (nhds 1) := by
    simpa using (tendsto_const_nhds.add hlim1).add hlim2
  have hw_rew : ∀ (j : Fin 3) (p : ℕ), powerWeights τ p j =
      (τ j / τ 0) ^ p / (1 + (τ 1 / τ 0) ^ p + (τ 2 / τ 0) ^ p) := fun j p => by
    unfold powerWeights
    rw [Fin.sum_univ_three]
    have h0p : (τ 0) ^ p ≠ 0 := (pow_pos h0pos p).ne'
    have hdiv_pow : ∀ x : ℝ, (x / τ 0) ^ p = x ^ p / (τ 0) ^ p := fun x => div_pow x (τ 0) p
    rw [hdiv_pow, hdiv_pow, hdiv_pow]
    field_simp [h0p]
  have hw0 : Tendsto (fun p : ℕ => powerWeights τ p 0) atTop (nhds 1) := by
    have hfun : (fun p : ℕ => powerWeights τ p 0) =
        fun p : ℕ => 1 / (1 + (τ 1 / τ 0) ^ p + (τ 2 / τ 0) ^ p) := funext fun p => by
      rw [hw_rew 0 p, div_self h0pos.ne', one_pow]
    rw [hfun]
    simpa [Pi.div_def] using
      ((tendsto_const_nhds (x := (1 : ℝ))).div hden_lim (by norm_num : (1 : ℝ) ≠ 0))
  have hw1 : Tendsto (fun p : ℕ => powerWeights τ p 1) atTop (nhds 0) := by
    have hfun : (fun p : ℕ => powerWeights τ p 1) =
        fun p : ℕ => (τ 1 / τ 0) ^ p / (1 + (τ 1 / τ 0) ^ p + (τ 2 / τ 0) ^ p) :=
      funext fun p => hw_rew 1 p
    rw [hfun]
    simpa [Pi.div_def] using (hlim1.div hden_lim (by norm_num : (1 : ℝ) ≠ 0))
  have hw2 : Tendsto (fun p : ℕ => powerWeights τ p 2) atTop (nhds 0) := by
    have hfun : (fun p : ℕ => powerWeights τ p 2) =
        fun p : ℕ => (τ 2 / τ 0) ^ p / (1 + (τ 1 / τ 0) ^ p + (τ 2 / τ 0) ^ p) :=
      funext fun p => hw_rew 2 p
    rw [hfun]
    simpa [Pi.div_def] using (hlim2.div hden_lim (by norm_num : (1 : ℝ) ≠ 0))
  refine ⟨hsimplex, hw0, hw1, hw2, fun ε hε0 => ?_⟩
  have h0lim : Tendsto (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 0)
      atTop (nhds (1 - ε 0)) := by
    have hfun : (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 0) =
        fun p : ℕ => powerWeights τ p 0 * (1 - ε 0) + powerWeights τ p 1 * (1 - ε 1) +
          powerWeights τ p 2 * (1 - ε 2) := funext fun p => by
      rw [(pooledScore_sectorScore3_eval ε (powerWeights τ p)).1, Fin.sum_univ_three]
    rw [hfun]
    simpa using ((hw0.mul_const (1 - ε 0)).add (hw1.mul_const (1 - ε 1))).add (hw2.mul_const (1 - ε 2))
  have hr1lim : Tendsto (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 1)
      atTop (nhds (ε 0)) := by
    have hfun : (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 1) =
        fun p : ℕ => powerWeights τ p 0 * ε 0 := funext fun p =>
      (pooledScore_sectorScore3_eval ε (powerWeights τ p)).2 0
    rw [hfun]
    simpa using hw0.mul_const (ε 0)
  have hr2lim : Tendsto (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 2)
      atTop (nhds 0) := by
    have hfun : (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 2) =
        fun p : ℕ => powerWeights τ p 1 * ε 1 := funext fun p =>
      (pooledScore_sectorScore3_eval ε (powerWeights τ p)).2 1
    rw [hfun]
    simpa using hw1.mul_const (ε 1)
  have hr3lim : Tendsto (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 3)
      atTop (nhds 0) := by
    have hfun : (fun p : ℕ => pooledScore (sectorScore3 ε) (powerWeights τ p) 3) =
        fun p : ℕ => powerWeights τ p 2 * ε 2 := funext fun p =>
      (pooledScore_sectorScore3_eval ε (powerWeights τ p)).2 2
    rw [hfun]
    simpa using hw2.mul_const (ε 2)
  have hmax_lim : Tendsto (fun p : ℕ => maxRivalScore4 (pooledScore (sectorScore3 ε) (powerWeights τ p)))
      atTop (nhds (ε 0)) := by
    unfold maxRivalScore4
    have hm := hr1lim.max (hr2lim.max hr3lim)
    rwa [max_self, max_eq_left (by linarith : (0 : ℝ) ≤ ε 0)] at hm
  have htm_lim : Tendsto (fun p : ℕ => topMargin4 (pooledScore (sectorScore3 ε) (powerWeights τ p)))
      atTop (nhds (1 - 2 * ε 0)) := by
    unfold topMargin4
    have hsub := h0lim.sub hmax_lim
    rwa [show 1 - ε 0 - ε 0 = 1 - 2 * ε 0 by ring] at hsub
  exact ⟨htm_lim, by linarith⟩

private lemma binaryGateWeights_parametric_byzantine_rescue (ε : Fin 3 → ℝ) (τ : Fin 6 → ℝ) (τ_min : ℝ)
    (hcoh : ∀ k : Fin 3, τ_min ≤ τ (k.castAdd 3))
    (hbyz : ∀ k : Fin 3, τ (Fin.natAdd 3 k) < τ_min) :
    (∑ j : Fin 6, binaryGateIndicator τ τ_min j) = 3 ∧
    (∀ j : Fin 6, 0 ≤ binaryGateWeights τ τ_min j) ∧
    (∑ j : Fin 6, binaryGateWeights τ τ_min j) = 1 ∧
    binaryGateWeights τ τ_min = hybridWeights6 ∧
    pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min) =
      pooledScore (sectorScore3 ε) equalWeights3 ∧
    ((∀ k : Fin 3, ε k / 3 < 1 - (ε 0 + ε 1 + ε 2) / 3) →
      0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min))) ∧
    ((∀ k : Fin 3, 1 / 2 < ε k ∧ ε k < 3 / 4) →
      (∀ k : Fin 3, topMargin4 (sectorScore3 ε k) < 0) ∧
      0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min))) := by
  have hind0 : binaryGateIndicator τ τ_min 0 = 1 := by
    unfold binaryGateIndicator; exact if_pos (hcoh 0)
  have hind1 : binaryGateIndicator τ τ_min 1 = 1 := by
    unfold binaryGateIndicator; exact if_pos (hcoh 1)
  have hind2 : binaryGateIndicator τ τ_min 2 = 1 := by
    unfold binaryGateIndicator; exact if_pos (hcoh 2)
  have hind3 : binaryGateIndicator τ τ_min 3 = 0 := by
    unfold binaryGateIndicator; exact if_neg (not_le.mpr (hbyz 0))
  have hind4 : binaryGateIndicator τ τ_min 4 = 0 := by
    unfold binaryGateIndicator; exact if_neg (not_le.mpr (hbyz 1))
  have hind5 : binaryGateIndicator τ τ_min 5 = 0 := by
    unfold binaryGateIndicator; exact if_neg (not_le.mpr (hbyz 2))
  have hden : (∑ j : Fin 6, binaryGateIndicator τ τ_min j) = 3 := by
    rw [fin_sum_univ_six, hind0, hind1, hind2, hind3, hind4, hind5]; norm_num
  have hweq : binaryGateWeights τ τ_min = hybridWeights6 := by
    funext j
    unfold binaryGateWeights
    rw [hden]
    fin_cases j
    · change binaryGateIndicator τ τ_min 0 / 3 = hybridWeights6 0
      rw [hind0]; simp [hybridWeights6]
    · change binaryGateIndicator τ τ_min 1 / 3 = hybridWeights6 1
      rw [hind1]; simp [hybridWeights6]
    · change binaryGateIndicator τ τ_min 2 / 3 = hybridWeights6 2
      rw [hind2]; simp [hybridWeights6]
    · change binaryGateIndicator τ τ_min 3 / 3 = hybridWeights6 3
      rw [hind3]; simp [hybridWeights6]
    · change binaryGateIndicator τ τ_min 4 / 3 = hybridWeights6 4
      rw [hind4]; simp [hybridWeights6]
    · change binaryGateIndicator τ τ_min 5 / 3 = hybridWeights6 5
      rw [hind5]; simp [hybridWeights6]
  have hwnn : ∀ j : Fin 6, 0 ≤ binaryGateWeights τ τ_min j := fun j => by
    rw [hweq]; fin_cases j <;> simp [hybridWeights6]
  have hwsum : (∑ j : Fin 6, binaryGateWeights τ τ_min j) = 1 := by
    rw [hweq, fin_sum_univ_six]; simp [hybridWeights6]; norm_num
  have hscore_eq : pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min) =
      pooledScore (sectorScore3 ε) equalWeights3 := by
    funext y
    rw [hweq]
    unfold pooledScore hybridWeights6 equalWeights3
    rw [fin_sum_univ_six, Fin.sum_univ_three]
    simp [sectorScoreByz6]
  have hres_gen : (∀ k : Fin 3, ε k / 3 < 1 - (ε 0 + ε 1 + ε 2) / 3) →
      0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min)) := fun hcond => by
    rw [hscore_eq, topMargin4_pos_iff]
    obtain ⟨h0, hk⟩ := pooledScore_sectorScore3_eval ε equalWeights3
    have h0' : pooledScore (sectorScore3 ε) equalWeights3 0 = 1 - (ε 0 + ε 1 + ε 2) / 3 := by
      rw [h0, Fin.sum_univ_three]; simp [equalWeights3]; ring
    intro r
    rw [h0', hk r]
    have hr' : equalWeights3 r * ε r = ε r / 3 := by
      fin_cases r <;> simp [equalWeights3] <;> ring
    rw [hr']
    exact hcond r
  have hres_band : (∀ k : Fin 3, 1 / 2 < ε k ∧ ε k < 3 / 4) →
      (∀ k : Fin 3, topMargin4 (sectorScore3 ε k) < 0) ∧
      0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min)) := fun hband => by
    refine ⟨fun k => ?_, hres_gen fun k => ?_⟩
    · have hk := hband k
      have hm := (sectorScore3_single_margin ε k (by linarith)).2.2.2
      linarith
    · have h0 := (hband 0).2
      have h1 := (hband 1).2
      have h2 := (hband 2).2
      have hk := (hband k).2
      linarith
  exact ⟨hden, hwnn, hwsum, hweq, hscore_eq, hres_gen, hres_band⟩

private lemma loheDenom_pos {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    0 < loheDenom c₀ R t := by
  have hc_lo : -1 ≤ c₀ := by nlinarith
  have hc_hi : c₀ ≤ 1 := by nlinarith
  unfold loheDenom
  have ha : 0 ≤ (1 + c₀) / 2 := by linarith
  have hb : 0 ≤ (1 - c₀) / 2 := by linarith
  have he1 : 0 < Real.exp (R * t) := Real.exp_pos _
  have he2 : 0 < Real.exp (-(R * t)) := Real.exp_pos _
  rcases lt_or_eq_of_le ha with ha_pos | ha_zero
  · linarith [mul_pos ha_pos he1, mul_nonneg hb (le_of_lt he2)]
  · have hb_pos : 0 < (1 - c₀) / 2 := by linarith
    linarith [mul_nonneg ha (le_of_lt he1), mul_pos hb_pos he2]

private lemma loheDenom_sq_sub_num_sq (c₀ R t : ℝ) :
    (loheDenom c₀ R t) ^ 2 -
      (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) ^ 2 =
    1 - c₀ ^ 2 := by
  unfold loheDenom
  have hexp : Real.exp (R * t) * Real.exp (-(R * t)) = 1 := by
    rw [← Real.exp_add]; simp
  linear_combination (1 - c₀ ^ 2) * hexp

private lemma loheUCoeff_sq_add_inv_denom_sq {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    (loheUCoeff c₀ R t) ^ 2 + (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 = 1 := by
  have hden_ne : loheDenom c₀ R t ≠ 0 := (loheDenom_pos hc R t).ne'
  unfold loheUCoeff
  rw [div_pow, ← add_div, div_eq_one_iff_eq (pow_ne_zero 2 hden_ne)]
  have hdiff := loheDenom_sq_sub_num_sq c₀ R t
  linarith

private lemma loheUCoeff_hasDerivAt {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    HasDerivAt (loheUCoeff c₀ R) (R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) t := by
  have hden_ne : loheDenom c₀ R t ≠ 0 := (loheDenom_pos hc R t).ne'
  have hA : HasDerivAt (fun x : ℝ => ((1 + c₀) / 2) * Real.exp (R * x))
      (((1 + c₀) / 2) * (Real.exp (R * t) * R)) t := by
    have hmul : HasDerivAt (fun x : ℝ => R * x) R t := by
      simpa using (hasDerivAt_id t).const_mul R
    exact (hmul.exp).const_mul ((1 + c₀) / 2)
  have hB : HasDerivAt (fun x : ℝ => ((1 - c₀) / 2) * Real.exp (-(R * x)))
      (((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) t := by
    have hmul : HasDerivAt (fun x : ℝ => -(R * x)) (-R) t := by
      have h := ((hasDerivAt_id t).const_mul R).neg
      simpa [Pi.neg_def] using h
    exact (hmul.exp).const_mul ((1 - c₀) / 2)
  have hnum := hA.sub hB
  have hden := hA.add hB
  have hdiv : HasDerivAt (loheUCoeff c₀ R)
      (((((1 + c₀) / 2) * (Real.exp (R * t) * R) - ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) *
          loheDenom c₀ R t -
        (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) *
          (((1 + c₀) / 2) * (Real.exp (R * t) * R) + ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R)))) /
        (loheDenom c₀ R t) ^ 2) t := hnum.div hden hden_ne
  convert hdiv using 1
  congr 1
  have hdiff := loheDenom_sq_sub_num_sq c₀ R t
  unfold loheDenom at hdiff ⊢
  linear_combination -R * hdiff

private lemma loheInvDenom_hasDerivAt {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    HasDerivAt (fun x : ℝ => 1 / loheDenom c₀ R x)
      (-(R * loheUCoeff c₀ R t / loheDenom c₀ R t)) t := by
  have hden_ne : loheDenom c₀ R t ≠ 0 := (loheDenom_pos hc R t).ne'
  have hA : HasDerivAt (fun x : ℝ => ((1 + c₀) / 2) * Real.exp (R * x))
      (((1 + c₀) / 2) * (Real.exp (R * t) * R)) t := by
    have hmul : HasDerivAt (fun x : ℝ => R * x) R t := by
      simpa using (hasDerivAt_id t).const_mul R
    exact (hmul.exp).const_mul ((1 + c₀) / 2)
  have hB : HasDerivAt (fun x : ℝ => ((1 - c₀) / 2) * Real.exp (-(R * x)))
      (((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) t := by
    have hmul : HasDerivAt (fun x : ℝ => -(R * x)) (-R) t := by
      have h := ((hasDerivAt_id t).const_mul R).neg
      simpa [Pi.neg_def] using h
    exact (hmul.exp).const_mul ((1 - c₀) / 2)
  have hden := hA.add hB
  have hdiv : HasDerivAt (fun x : ℝ => 1 / loheDenom c₀ R x)
      ((0 * loheDenom c₀ R t -
        1 * (((1 + c₀) / 2) * (Real.exp (R * t) * R) + ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R)))) /
        (loheDenom c₀ R t) ^ 2) t := (hasDerivAt_const t (1 : ℝ)).div hden hden_ne
  convert hdiv using 1
  unfold loheUCoeff
  field_simp [hden_ne]
  ring

private lemma fourTargetDrive_basics (s : Fin 4 → ℝ) :
    (∀ y : Fin 4, inner ℝ (fourTargetDrive s) (qBasis y) = s y) ∧
    ‖fourTargetDrive s‖ ^ 2 = s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2 ∧
    ‖fourTargetDrive s‖ = Real.sqrt (s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2) ∧
    (∀ y : Fin 4, inner ℝ unbiasedMidQuat4 (qBasis y) = 1 / 2) ∧
    ‖unbiasedMidQuat4‖ = 1 ∧
    inner ℝ unbiasedMidQuat4 (fourTargetDrive s) = (∑ y : Fin 4, s y) / 2 := by
  have hD_in : ∀ y : Fin 4, inner ℝ (fourTargetDrive s) (qBasis y) = s y := fun y => by
    unfold fourTargetDrive
    rw [sum_inner]
    rw [Finset.sum_eq_single y]
    · rw [real_inner_smul_left, inner_qBasis]; simp
    · intro j _ hjy
      rw [real_inner_smul_left, inner_qBasis, if_neg hjy, mul_zero]
    · intro hy; exact absurd (Finset.mem_univ y) hy
  have hD_sq : ‖fourTargetDrive s‖ ^ 2 = s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2 := by
    rw [← real_inner_self_eq_norm_sq]
    have h2 : inner ℝ (fourTargetDrive s) (fourTargetDrive s) =
        inner ℝ (fourTargetDrive s) (∑ y : Fin 4, s y • qBasis y) := rfl
    rw [h2, inner_sum]
    simp_rw [real_inner_smul_right, hD_in]
    rw [Fin.sum_univ_four]
    ring
  have hD_norm : ‖fourTargetDrive s‖ = Real.sqrt (s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2) := by
    have hsq : ‖fourTargetDrive s‖ = Real.sqrt (‖fourTargetDrive s‖ ^ 2) :=
      (Real.sqrt_sq (norm_nonneg _)).symm
    rw [hsq, hD_sq]
  have hmid_in : ∀ y : Fin 4, inner ℝ unbiasedMidQuat4 (qBasis y) = 1 / 2 := fun y => by
    unfold unbiasedMidQuat4
    rw [real_inner_smul_left, sum_inner, Finset.sum_eq_single y]
    · rw [inner_qBasis]; simp
    · intro j _ hjy; rw [inner_qBasis, if_neg hjy]
    · intro hy; exact absurd (Finset.mem_univ y) hy
  have hmid_norm : ‖unbiasedMidQuat4‖ = 1 := by
    have hsq : ‖unbiasedMidQuat4‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      have h2 : inner ℝ unbiasedMidQuat4 unbiasedMidQuat4 =
          inner ℝ unbiasedMidQuat4 ((1 / 2 : ℝ) • ∑ y : Fin 4, qBasis y) := rfl
      rw [h2, real_inner_smul_right, inner_sum]
      simp_rw [hmid_in]
      rw [Fin.sum_univ_four]
      norm_num
    nlinarith [norm_nonneg unbiasedMidQuat4]
  have hmid_D : inner ℝ unbiasedMidQuat4 (fourTargetDrive s) = (∑ y : Fin 4, s y) / 2 := by
    have h2 : inner ℝ unbiasedMidQuat4 (fourTargetDrive s) =
        inner ℝ unbiasedMidQuat4 (∑ y : Fin 4, s y • qBasis y) := rfl
    rw [h2, inner_sum]
    simp_rw [real_inner_smul_right, hmid_in]
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun y _ => by ring
  exact ⟨hD_in, hD_sq, hD_norm, hmid_in, hmid_norm, hmid_D⟩

private lemma sum_six_sq_pos_of_ne (s : Fin 4 → ℝ) {i j : Fin 4} (hij : s i ≠ s j) :
    0 < (s 0 - s 1) ^ 2 + (s 0 - s 2) ^ 2 + (s 0 - s 3) ^ 2 +
      (s 1 - s 2) ^ 2 + (s 1 - s 3) ^ 2 + (s 2 - s 3) ^ 2 := by
  by_contra hle
  push Not at hle
  have h01 := sq_nonneg (s 0 - s 1)
  have h02 := sq_nonneg (s 0 - s 2)
  have h03 := sq_nonneg (s 0 - s 3)
  have h12 := sq_nonneg (s 1 - s 2)
  have h13 := sq_nonneg (s 1 - s 3)
  have h23 := sq_nonneg (s 2 - s 3)
  have e01 : s 0 = s 1 := sub_eq_zero.mp (sq_eq_zero_iff.mp (by linarith))
  have e02 : s 0 = s 2 := sub_eq_zero.mp (sq_eq_zero_iff.mp (by linarith))
  have e03 : s 0 = s 3 := sub_eq_zero.mp (sq_eq_zero_iff.mp (by linarith))
  have hall : ∀ k : Fin 4, s k = s 0 := fun k => by
    fin_cases k
    · rfl
    · exact e01.symm
    · exact e02.symm
    · exact e03.symm
  exact hij ((hall i).trans (hall j).symm)

private lemma lohe_plane_curve_ode {u q_perp D : ℍ} {c₀ R : ℝ}
    (huu : inner ℝ u u = 1) (hu_qp : inner ℝ u q_perp = 0)
    (hqp_sq : inner ℝ q_perp q_perp = 1 - c₀ ^ 2)
    (hRu : R • u = D) (hc₀_sq_le : c₀ ^ 2 ≤ 1) :
    let q : ℝ → ℍ := fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, inner ℝ D (q t) = R * loheUCoeff c₀ R t) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
    (∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) := by
  dsimp only
  set q : ℝ → ℍ := fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp
  have hqp_u : inner ℝ q_perp u = 0 := by rw [real_inner_comm, hu_qp]
  have hD_sq : ‖D‖ ^ 2 = R ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← hRu, real_inner_smul_left, real_inner_smul_right, huu]
    ring
  have hnorm : ∀ t : ℝ, ‖q t‖ = 1 := fun t => by
    have hsq : ‖q t‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [q, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        huu, hu_qp, hqp_u, hqp_sq]
      have hss := loheUCoeff_sq_add_inv_denom_sq hc₀_sq_le R t
      have hrw : loheUCoeff c₀ R t * (loheUCoeff c₀ R t * 1) +
          loheUCoeff c₀ R t * (1 / loheDenom c₀ R t * 0) +
          (1 / loheDenom c₀ R t * (loheUCoeff c₀ R t * 0) +
            1 / loheDenom c₀ R t * (1 / loheDenom c₀ R t * (1 - c₀ ^ 2))) =
          (loheUCoeff c₀ R t) ^ 2 + (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by ring
      rw [hrw, hss]
    nlinarith [norm_nonneg (q t)]
  have hinner_Dq : ∀ t : ℝ, inner ℝ D (q t) = R * loheUCoeff c₀ R t := fun t => by
    rw [← hRu]
    simp only [q, real_inner_smul_left, inner_add_right, real_inner_smul_right, huu, hu_qp]
    ring
  have hode : ∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t := fun t => by
    have hd : HasDerivAt q
        ((R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) • u +
          (-(R * loheUCoeff c₀ R t / loheDenom c₀ R t)) • q_perp) t :=
      ((loheUCoeff_hasDerivAt hc₀_sq_le R t).smul_const u).add
        ((loheInvDenom_hasDerivAt hc₀_sq_le R t).smul_const q_perp)
    have hrhs : loheRHS (q t) (-D) =
        (R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) • u +
          (-(R * loheUCoeff c₀ R t / loheDenom c₀ R t)) • q_perp := by
      rw [loheRHS_neg_drive (hnorm t), hinner_Dq t, ← hRu]
      simp only [q, smul_add, smul_smul]
      rw [sub_add_eq_sub_sub, ← sub_smul, sub_eq_add_neg, ← neg_smul]
      have hss := loheUCoeff_sq_add_inv_denom_sq hc₀_sq_le R t
      have hc1 : R - R * loheUCoeff c₀ R t * loheUCoeff c₀ R t =
          R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by
        have h1 : 1 - (loheUCoeff c₀ R t) ^ 2 = (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by linarith
        calc R - R * loheUCoeff c₀ R t * loheUCoeff c₀ R t
            = R * (1 - (loheUCoeff c₀ R t) ^ 2) := by ring
          _ = R * ((1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) := by rw [h1]
          _ = R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by ring
      have hc2 : -(R * loheUCoeff c₀ R t * (1 / loheDenom c₀ R t)) =
          -(R * loheUCoeff c₀ R t / loheDenom c₀ R t) := by ring
      rw [hc1, hc2]
    rw [hrhs]; exact hd
  have hlyap : ∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D)
      (-(‖loheRHS (q t) (-D)‖ ^ 2)) t := fun t => by
    have hfun : (fun τ => quatBondEnergy (q τ) D) = fun τ => -inner ℝ (q τ) D :=
      funext fun τ => quatBondEnergy_eq_neg_inner _ _
    rw [hfun]
    have hd := ((hode t).inner ℝ (hasDerivAt_const t D)).neg
    simp only [inner_zero_right, zero_add] at hd
    rw [inner_loheRHS_drive_eq_norm_sq (hnorm t)] at hd
    exact hd
  have hnorm_sq : ∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 =
      R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := fun t => by
    rw [← inner_loheRHS_drive_eq_norm_sq (hnorm t), loheRHS_neg_drive (hnorm t),
      inner_sub_left, real_inner_smul_left, real_inner_self_eq_norm_sq,
      real_inner_comm D (q t), hinner_Dq t, hD_sq]
    have hss := loheUCoeff_sq_add_inv_denom_sq hc₀_sq_le R t
    have h1 : 1 - (loheUCoeff c₀ R t) ^ 2 = (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by linarith
    calc R ^ 2 - R * loheUCoeff c₀ R t * (R * loheUCoeff c₀ R t)
        = R ^ 2 * (1 - (loheUCoeff c₀ R t) ^ 2) := by ring
      _ = R ^ 2 * ((1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) := by rw [h1]
      _ = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by ring
  exact ⟨hnorm, hinner_Dq, hode, hlyap, hnorm_sq⟩

private lemma loheFourTargetCurve_ode_and_lyapunov {s : Fin 4 → ℝ} (hsum : 0 < ∑ y : Fin 4, s y) :
    let D := fourTargetDrive s
    let q := loheFourTargetCurve s
    0 < ‖D‖ ∧
    q 0 = unbiasedMidQuat4 ∧
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
    (∀ i j : Fin 4, s i ≠ s j → ∀ t : ℝ, loheRHS (q t) (-D) ≠ 0 ∧ -(‖loheRHS (q t) (-D)‖ ^ 2) < 0) ∧
    ((∀ i j : Fin 4, s i = s j) → ∀ t : ℝ, q t = unbiasedMidQuat4 ∧ loheRHS (q t) (-D) = 0) := by
  dsimp only
  obtain ⟨_, hD_sq, _, _, hmid_norm, hmid_D⟩ := fourTargetDrive_basics s
  set D := fourTargetDrive s
  set R := ‖D‖
  have hlagrange : 4 * (s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2) - (∑ y : Fin 4, s y) ^ 2 =
      (s 0 - s 1) ^ 2 + (s 0 - s 2) ^ 2 + (s 0 - s 3) ^ 2 +
      (s 1 - s 2) ^ 2 + (s 1 - s 3) ^ 2 + (s 2 - s 3) ^ 2 := by
    rw [Fin.sum_univ_four]; ring
  have hR_pos : 0 < R := by
    have hsq_pos : 0 < R ^ 2 := by
      rw [show R ^ 2 = s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2 from hD_sq]
      nlinarith [sq_pos_of_pos hsum, sq_nonneg (s 0 - s 1), sq_nonneg (s 0 - s 2),
        sq_nonneg (s 0 - s 3), sq_nonneg (s 1 - s 2), sq_nonneg (s 1 - s 3), sq_nonneg (s 2 - s 3)]
    exact lt_of_le_of_ne (norm_nonneg D) (fun h => by rw [← h] at hsq_pos; norm_num at hsq_pos)
  have hR_ne : R ≠ 0 := hR_pos.ne'
  set u := (1 / R) • D
  set c₀ := inner ℝ unbiasedMidQuat4 u
  set q_perp := unbiasedMidQuat4 - c₀ • u
  have hu_norm : ‖u‖ = 1 := by
    simp only [u, norm_smul, Real.norm_eq_abs, one_div, abs_inv, abs_of_pos hR_pos]
    exact inv_mul_cancel₀ hR_ne
  have huu : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu_norm]; norm_num
  have hRu : R • u = D := by
    simp only [u, smul_smul]; rw [mul_one_div_cancel hR_ne, one_smul]
  have hc₀_eq : c₀ = (∑ y : Fin 4, s y) / (2 * R) := by
    simp only [c₀, u, real_inner_smul_right, hmid_D]; ring
  have h1mc2_eq : R ^ 2 * (1 - c₀ ^ 2) =
      (1 / 4 : ℝ) * ((s 0 - s 1) ^ 2 + (s 0 - s 2) ^ 2 + (s 0 - s 3) ^ 2 +
        (s 1 - s 2) ^ 2 + (s 1 - s 3) ^ 2 + (s 2 - s 3) ^ 2) := by
    rw [hc₀_eq]
    have h1 : R ^ 2 * (1 - ((∑ y : Fin 4, s y) / (2 * R)) ^ 2) =
        (4 * R ^ 2 - (∑ y : Fin 4, s y) ^ 2) / 4 := by
      field_simp [hR_ne]; ring
    rw [h1, show R ^ 2 = s 0 ^ 2 + s 1 ^ 2 + s 2 ^ 2 + s 3 ^ 2 from hD_sq, hlagrange]
    ring
  have hc₀_sq_le : c₀ ^ 2 ≤ 1 := by
    have hnn : 0 ≤ R ^ 2 * (1 - c₀ ^ 2) := by rw [h1mc2_eq]; positivity
    have h1mc2 : 0 ≤ 1 - c₀ ^ 2 := nonneg_of_mul_nonneg_right hnn (sq_pos_of_pos hR_pos)
    linarith
  have hu_mid : inner ℝ u unbiasedMidQuat4 = c₀ := (real_inner_comm u unbiasedMidQuat4).symm
  have hmid_u : inner ℝ unbiasedMidQuat4 u = c₀ := rfl
  have hu_qp : inner ℝ u q_perp = 0 := by
    simp only [q_perp, inner_sub_right, real_inner_smul_right, huu, hu_mid]; ring
  have hqp_sq : inner ℝ q_perp q_perp = 1 - c₀ ^ 2 := by
    have hmm : inner ℝ unbiasedMidQuat4 unbiasedMidQuat4 = 1 := by
      rw [real_inner_self_eq_norm_sq, hmid_norm]; norm_num
    simp only [q_perp, inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
      hmm, huu, hu_mid, hmid_u]; ring
  have hq0 : loheFourTargetCurve s 0 = unbiasedMidQuat4 := by
    change loheUCoeff c₀ R 0 • u + (1 / loheDenom c₀ R 0) • q_perp = unbiasedMidQuat4
    unfold loheUCoeff loheDenom
    simp only [mul_zero, neg_zero, Real.exp_zero, mul_one]
    rw [show (1 + c₀) / 2 + (1 - c₀) / 2 = 1 by ring,
      show (1 + c₀) / 2 - (1 - c₀) / 2 = c₀ by ring, div_one, div_one, one_smul]
    simp [q_perp]
  obtain ⟨hnorm, _, hode, hlyap, hnorm_sq⟩ := lohe_plane_curve_ode huu hu_qp hqp_sq hRu hc₀_sq_le
  have hstrict : ∀ i j : Fin 4, s i ≠ s j → ∀ t : ℝ,
      loheRHS (loheFourTargetCurve s t) (-D) ≠ 0 ∧
      -(‖loheRHS (loheFourTargetCurve s t) (-D)‖ ^ 2) < 0 := fun i j hij t => by
    have hdiff_pos : 0 < R ^ 2 * (1 - c₀ ^ 2) := by
      rw [h1mc2_eq]
      exact mul_pos (by norm_num) (sum_six_sq_pos_of_ne s hij)
    have hden_pos := loheDenom_pos hc₀_sq_le R t
    have hns_pos : 0 < ‖loheRHS (loheFourTargetCurve s t) (-D)‖ ^ 2 := by
      change 0 < ‖loheRHS ((fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp) t) (-D)‖ ^ 2
      rw [hnorm_sq t]; exact div_pos hdiff_pos (sq_pos_of_pos hden_pos)
    refine ⟨fun h0 => by rw [h0, norm_zero] at hns_pos; norm_num at hns_pos, by linarith⟩
  have hequil : (∀ i j : Fin 4, s i = s j) → ∀ t : ℝ,
      loheFourTargetCurve s t = unbiasedMidQuat4 ∧ loheRHS (loheFourTargetCurve s t) (-D) = 0 := by
    intro hconst t
    have h1mc2_zero : R ^ 2 * (1 - c₀ ^ 2) = 0 := by
      rw [h1mc2_eq, hconst 1 0, hconst 2 0, hconst 3 0]; ring
    have hc2_one : c₀ ^ 2 = 1 := by
      have h1 : 1 - c₀ ^ 2 = 0 := (mul_eq_zero.mp h1mc2_zero).resolve_left (pow_ne_zero 2 hR_ne)
      linarith
    have hc₀_pos : 0 < c₀ := by rw [hc₀_eq]; positivity
    have hc₀_one : c₀ = 1 := by nlinarith
    have hqp_zero : q_perp = 0 := by
      have h0 : inner ℝ q_perp q_perp = 0 := by rw [hqp_sq, hc2_one]; ring
      exact inner_self_eq_zero.mp h0
    have hmid_eq_u : unbiasedMidQuat4 = u := by
      have hsub : unbiasedMidQuat4 - c₀ • u = 0 := hqp_zero
      rw [hc₀_one, one_smul] at hsub
      exact sub_eq_zero.mp hsub
    have hU_one : loheUCoeff c₀ R t = 1 := by
      rw [hc₀_one]
      unfold loheUCoeff loheDenom
      have h1 : (1 + (1 : ℝ)) / 2 = 1 := by norm_num
      have h0 : (1 - (1 : ℝ)) / 2 = 0 := by norm_num
      rw [h1, h0]; simp
    have hqt : loheFourTargetCurve s t = unbiasedMidQuat4 := by
      change loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp = unbiasedMidQuat4
      rw [hU_one, hqp_zero, one_smul, smul_zero, add_zero, hmid_eq_u]
    have hrhs_zero : loheRHS (loheFourTargetCurve s t) (-D) = 0 := by
      have hns : ‖loheRHS (loheFourTargetCurve s t) (-D)‖ ^ 2 = 0 := by
        change ‖loheRHS ((fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp) t) (-D)‖ ^ 2 = 0
        rw [hnorm_sq t, h1mc2_zero, zero_div]
      exact norm_eq_zero.mp (sq_eq_zero_iff.mp hns)
    exact ⟨hqt, hrhs_zero⟩
  exact ⟨hR_pos, hq0, hnorm, hode, hlyap, hstrict, hequil⟩

private lemma loheFourTargetCurve_vel_and_limits {s : Fin 4 → ℝ} (hsum : 0 < ∑ y : Fin 4, s y) :
    let D := fourTargetDrive s
    let q := loheFourTargetCurve s
    (∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (q τ) (qBasis y)) (s y - (∑ j : Fin 4, s j) / 4) 0) ∧
    HasDerivAt (fun τ => quatBondEnergy (q τ) (qBasis 0)) (-(s 0 - (∑ j : Fin 4, s j) / 4)) 0 ∧
    (∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (q τ) (qBasis 0) - inner ℝ (q τ) (qBasis y))
      (s 0 - s y) 0) ∧
    (∀ y : Fin 4, Tendsto (fun t => inner ℝ (q t) (qBasis y)) atTop (nhds (s y / ‖D‖))) ∧
    (∀ y : Fin 4, (s y / ‖D‖ < s 0 / ‖D‖ ↔ s y < s 0)) ∧
    ((∀ r : Fin 3, s r.succ / ‖D‖ < s 0 / ‖D‖) ↔ 0 < topMargin4 s) := by
  dsimp only
  obtain ⟨hD_in, _, _, hmid_in, hmid_norm, hmid_D⟩ := fourTargetDrive_basics s
  obtain ⟨hR_pos, hq0, _, hode, _, _, _⟩ := loheFourTargetCurve_ode_and_lyapunov hsum
  set D := fourTargetDrive s
  set R := ‖D‖
  set u := (1 / R) • D
  set c₀ := inner ℝ unbiasedMidQuat4 u
  set q_perp := unbiasedMidQuat4 - c₀ • u
  have hvel : ∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (loheFourTargetCurve s τ) (qBasis y))
      (s y - (∑ j : Fin 4, s j) / 4) 0 := fun y => by
    have hd := (hode 0).inner ℝ (hasDerivAt_const (0 : ℝ) (qBasis y))
    simp only [inner_zero_right, zero_add] at hd
    convert hd using 1
    rw [hq0, loheRHS_neg_drive hmid_norm, inner_sub_left, real_inner_smul_left,
      hD_in y, hmid_in y, real_inner_comm unbiasedMidQuat4 D, hmid_D]
    ring
  have hprobe0 : HasDerivAt (fun τ => quatBondEnergy (loheFourTargetCurve s τ) (qBasis 0))
      (-(s 0 - (∑ j : Fin 4, s j) / 4)) 0 := by
    have hfun : (fun τ => quatBondEnergy (loheFourTargetCurve s τ) (qBasis 0)) =
        fun τ => -inner ℝ (loheFourTargetCurve s τ) (qBasis 0) :=
      funext fun τ => quatBondEnergy_eq_neg_inner _ _
    rw [hfun]; exact (hvel 0).neg
  have hmargin_vel : ∀ y : Fin 4,
      HasDerivAt (fun τ => inner ℝ (loheFourTargetCurve s τ) (qBasis 0) -
        inner ℝ (loheFourTargetCurve s τ) (qBasis y)) (s 0 - s y) 0 := fun y => by
    convert (hvel 0).sub (hvel y) using 1; ring
  have hlim : ∀ y : Fin 4, Tendsto (fun t => inner ℝ (loheFourTargetCurve s t) (qBasis y))
      atTop (nhds (s y / R)) := fun y => by
    have hc₀_pos : 0 < c₀ := by
      simp only [c₀, u, real_inner_smul_right, hmid_D]; positivity
    have hc_pos : 0 < (1 + c₀) / 2 := by linarith
    have hexp_neg : Tendsto (fun t : ℝ => Real.exp (-(R * t))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop hR_pos))
    have hexp_neg2 : Tendsto (fun t : ℝ => Real.exp (-(2 * R * t))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop (by positivity : 0 < 2 * R)))
    have hu_rew : loheUCoeff c₀ R = fun t : ℝ =>
        ((1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) /
        ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := funext fun t => by
      unfold loheUCoeff loheDenom
      have he_ne : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
      have he2 : Real.exp (-(R * t)) = Real.exp (R * t) * Real.exp (-(2 * R * t)) := by
        rw [← Real.exp_add]; congr 1; ring
      rw [he2]; field_simp [he_ne]
    have hinv_rew : (fun t : ℝ => 1 / loheDenom c₀ R t) = fun t : ℝ =>
        Real.exp (-(R * t)) /
        ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := funext fun t => by
      unfold loheDenom
      have he_ne : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
      rw [Real.exp_neg, show -(2 * R * t) = -(R * t) + -(R * t) by ring, Real.exp_add, Real.exp_neg]
      field_simp [he_ne]
    have hden_lim : Tendsto (fun t : ℝ => (1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
        atTop (nhds ((1 + c₀) / 2)) := by
      simpa using (tendsto_const_nhds.add (hexp_neg2.const_mul ((1 - c₀) / 2)))
    have hnum_u_lim : Tendsto (fun t : ℝ => (1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
        atTop (nhds ((1 + c₀) / 2)) := by
      simpa using (tendsto_const_nhds.sub (hexp_neg2.const_mul ((1 - c₀) / 2)))
    have hu_lim : Tendsto (loheUCoeff c₀ R) atTop (nhds 1) := by
      rw [hu_rew]
      simpa [Pi.div_def, div_self hc_pos.ne'] using hnum_u_lim.div hden_lim hc_pos.ne'
    have hinv_lim : Tendsto (fun t : ℝ => 1 / loheDenom c₀ R t) atTop (nhds 0) := by
      rw [hinv_rew]
      simpa [Pi.div_def] using hexp_neg.div hden_lim hc_pos.ne'
    have hin_eq : (fun t => inner ℝ (loheFourTargetCurve s t) (qBasis y)) = fun t =>
        loheUCoeff c₀ R t * (s y / R) + (1 / loheDenom c₀ R t) * inner ℝ q_perp (qBasis y) :=
      funext fun t => by
        change inner ℝ (loheUCoeff c₀ R t • ((1 / R) • D) +
          (1 / loheDenom c₀ R t) • q_perp) (qBasis y) = _
        rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, real_inner_smul_left, hD_in y]
        ring
    rw [hin_eq]
    simpa using (hu_lim.mul_const (s y / R)).add (hinv_lim.mul_const (inner ℝ q_perp (qBasis y)))
  have hcmp : ∀ y : Fin 4, s y / R < s 0 / R ↔ s y < s 0 := fun y =>
    div_lt_div_iff_of_pos_right hR_pos
  have hdom : (∀ r : Fin 3, s r.succ / R < s 0 / R) ↔ 0 < topMargin4 s := by
    rw [topMargin4_pos_iff]
    exact forall_congr' fun r => hcmp r.succ
  exact ⟨hvel, hprobe0, hmargin_vel, hlim, hcmp, hdom⟩

private lemma hetero_3sector_eval :
    let s_single := sectorScore3 heteroErr3 0
    let s_eq3 := pooledScore (sectorScore3 heteroErr3) equalWeights3
    let s_agg3 := pooledScore (sectorScore3 heteroErr3) aggWeights3
    let s_pow3 := pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)
    (∀ j : Fin 3, 0 ≤ equalWeights3 j) ∧ (∑ j : Fin 3, equalWeights3 j) = 1 ∧
    (∀ j : Fin 3, 0 ≤ aggWeights3 j) ∧ (∑ j : Fin 3, aggWeights3 j) = 1 ∧
    powerWeights cohTau3 4 = ![8 / 9, 1 / 18, 1 / 18] ∧
    (∀ j : Fin 3, 0 ≤ powerWeights cohTau3 4 j) ∧ (∑ j : Fin 3, powerWeights cohTau3 4 j) = 1 ∧
    s_single 0 = 9 / 20 ∧ maxRivalScore4 s_single = 11 / 20 ∧ topMargin4 s_single = -(1 / 10) ∧
    s_eq3 0 = 2 / 5 ∧ maxRivalScore4 s_eq3 = 13 / 60 ∧ topMargin4 s_eq3 = 11 / 60 ∧
    s_agg3 0 = 177 / 400 ∧ maxRivalScore4 s_agg3 = 99 / 200 ∧ topMargin4 s_agg3 = -(21 / 400) ∧
    s_pow3 0 = 53 / 120 ∧ maxRivalScore4 s_pow3 = 22 / 45 ∧ topMargin4 s_pow3 = -(17 / 360) := by
  dsimp only
  have hnn_eq3 : ∀ j : Fin 3, 0 ≤ equalWeights3 j := fun j => by
    fin_cases j <;> simp [equalWeights3]
  have hsum_eq3 : (∑ j : Fin 3, equalWeights3 j) = 1 := by
    rw [Fin.sum_univ_three]; simp [equalWeights3]; norm_num
  have hnn_agg3 : ∀ j : Fin 3, 0 ≤ aggWeights3 j := fun j => by
    (fin_cases j <;> simp [aggWeights3]); norm_num
  have hsum_agg3 : (∑ j : Fin 3, aggWeights3 j) = 1 := by
    rw [Fin.sum_univ_three]; simp [aggWeights3]; norm_num
  have hpow3_eq : powerWeights cohTau3 4 = ![8 / 9, 1 / 18, 1 / 18] := by
    funext k
    unfold powerWeights cohTau3
    rw [Fin.sum_univ_three]
    fin_cases k <;> simp <;> norm_num
  have hnn_pow3 : ∀ j : Fin 3, 0 ≤ powerWeights cohTau3 4 j := fun j => by
    rw [hpow3_eq]; (fin_cases j <;> simp); norm_num
  have hsum_pow3 : (∑ j : Fin 3, powerWeights cohTau3 4 j) = 1 := by
    rw [hpow3_eq, Fin.sum_univ_three]; simp; norm_num
  have hs0 := sectorScore3_single_margin heteroErr3 0 (by simp [heteroErr3]; norm_num)
  have hsing0 : sectorScore3 heteroErr3 0 0 = 9 / 20 := by
    rw [hs0.1]; simp [heteroErr3]; norm_num
  have hsingM : maxRivalScore4 (sectorScore3 heteroErr3 0) = 11 / 20 := by
    rw [hs0.2.2.1]; simp [heteroErr3]
  have hsingT : topMargin4 (sectorScore3 heteroErr3 0) = -(1 / 10) := by
    unfold topMargin4; rw [hsing0, hsingM]; norm_num
  have heq3_0 : pooledScore (sectorScore3 heteroErr3) equalWeights3 0 = 2 / 5 := by
    rw [(pooledScore_sectorScore3_eval heteroErr3 equalWeights3).1, Fin.sum_univ_three]
    simp [heteroErr3, equalWeights3]; norm_num
  have heq3_M : maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) equalWeights3) = 13 / 60 := by
    unfold maxRivalScore4
    have h1 := (pooledScore_sectorScore3_eval heteroErr3 equalWeights3).2 0
    have h2 := (pooledScore_sectorScore3_eval heteroErr3 equalWeights3).2 1
    have h3 := (pooledScore_sectorScore3_eval heteroErr3 equalWeights3).2 2
    change max (pooledScore (sectorScore3 heteroErr3) equalWeights3 (0 : Fin 3).succ)
      (max (pooledScore (sectorScore3 heteroErr3) equalWeights3 (1 : Fin 3).succ)
        (pooledScore (sectorScore3 heteroErr3) equalWeights3 (2 : Fin 3).succ)) = 13 / 60
    rw [h1, h2, h3]
    simp [heteroErr3, equalWeights3]; norm_num
  have heq3_T : topMargin4 (pooledScore (sectorScore3 heteroErr3) equalWeights3) = 11 / 60 := by
    unfold topMargin4; rw [heq3_0, heq3_M]; norm_num
  have hagg3_0 : pooledScore (sectorScore3 heteroErr3) aggWeights3 0 = 177 / 400 := by
    rw [(pooledScore_sectorScore3_eval heteroErr3 aggWeights3).1, Fin.sum_univ_three]
    simp [heteroErr3, aggWeights3]; norm_num
  have hagg3_M : maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) aggWeights3) = 99 / 200 := by
    unfold maxRivalScore4
    have h1 := (pooledScore_sectorScore3_eval heteroErr3 aggWeights3).2 0
    have h2 := (pooledScore_sectorScore3_eval heteroErr3 aggWeights3).2 1
    have h3 := (pooledScore_sectorScore3_eval heteroErr3 aggWeights3).2 2
    change max (pooledScore (sectorScore3 heteroErr3) aggWeights3 (0 : Fin 3).succ)
      (max (pooledScore (sectorScore3 heteroErr3) aggWeights3 (1 : Fin 3).succ)
        (pooledScore (sectorScore3 heteroErr3) aggWeights3 (2 : Fin 3).succ)) = 99 / 200
    rw [h1, h2, h3]
    simp [heteroErr3, aggWeights3]; norm_num
  have hagg3_T : topMargin4 (pooledScore (sectorScore3 heteroErr3) aggWeights3) = -(21 / 400) := by
    unfold topMargin4; rw [hagg3_0, hagg3_M]; norm_num
  have hpow3_0 : pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4) 0 = 53 / 120 := by
    rw [hpow3_eq, (pooledScore_sectorScore3_eval heteroErr3 _).1, Fin.sum_univ_three]
    simp [heteroErr3]; norm_num
  have hpow3_M : maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)) = 22 / 45 := by
    rw [hpow3_eq]
    unfold maxRivalScore4
    have h1 := (pooledScore_sectorScore3_eval heteroErr3 ![8 / 9, 1 / 18, 1 / 18]).2 0
    have h2 := (pooledScore_sectorScore3_eval heteroErr3 ![8 / 9, 1 / 18, 1 / 18]).2 1
    have h3 := (pooledScore_sectorScore3_eval heteroErr3 ![8 / 9, 1 / 18, 1 / 18]).2 2
    change max (pooledScore (sectorScore3 heteroErr3) ![8 / 9, 1 / 18, 1 / 18] (0 : Fin 3).succ)
      (max (pooledScore (sectorScore3 heteroErr3) ![8 / 9, 1 / 18, 1 / 18] (1 : Fin 3).succ)
        (pooledScore (sectorScore3 heteroErr3) ![8 / 9, 1 / 18, 1 / 18] (2 : Fin 3).succ)) = 22 / 45
    rw [h1, h2, h3]
    simp [heteroErr3]; norm_num
  have hpow3_T : topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)) = -(17 / 360) := by
    unfold topMargin4; rw [hpow3_0, hpow3_M]; norm_num
  exact ⟨hnn_eq3, hsum_eq3, hnn_agg3, hsum_agg3, hpow3_eq, hnn_pow3, hsum_pow3,
    hsing0, hsingM, hsingT, heq3_0, heq3_M, heq3_T, hagg3_0, hagg3_M, hagg3_T,
    hpow3_0, hpow3_M, hpow3_T⟩

private lemma hetero_3sector_turning_points :
    topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 1)) = 11 / 80 ∧
    topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 2)) = 7 / 120 ∧
    topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 3)) = -(1 / 200) ∧
    (∀ w0 : ℝ, 0 ≤ w0 →
      (0 < topMargin4 (pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2]) ↔
        w0 < 15 / 19)) := by
  have hp1_eq : powerWeights cohTau3 1 = ![1 / 2, 1 / 4, 1 / 4] := by
    funext k; unfold powerWeights cohTau3; rw [Fin.sum_univ_three]; fin_cases k <;> simp <;> norm_num
  have hp2_eq : powerWeights cohTau3 2 = ![2 / 3, 1 / 6, 1 / 6] := by
    funext k; unfold powerWeights cohTau3; rw [Fin.sum_univ_three]; fin_cases k <;> simp <;> norm_num
  have hp3_eq : powerWeights cohTau3 3 = ![4 / 5, 1 / 10, 1 / 10] := by
    funext k; unfold powerWeights cohTau3; rw [Fin.sum_univ_three]; fin_cases k <;> simp <;> norm_num
  have eval_tm : ∀ (w0 w1 w2 m : ℝ),
      (w0 * (9 / 20) + w1 * (2 / 5) + w2 * (7 / 20)) -
        max (w0 * (11 / 20)) (max (w1 * (3 / 5)) (w2 * (13 / 20))) = m →
      topMargin4 (pooledScore (sectorScore3 heteroErr3) ![w0, w1, w2]) = m := by
    intro w0 w1 w2 m hm
    unfold topMargin4 maxRivalScore4
    have h0 := (pooledScore_sectorScore3_eval heteroErr3 ![w0, w1, w2]).1
    have h1 := (pooledScore_sectorScore3_eval heteroErr3 ![w0, w1, w2]).2 0
    have h2 := (pooledScore_sectorScore3_eval heteroErr3 ![w0, w1, w2]).2 1
    have h3 := (pooledScore_sectorScore3_eval heteroErr3 ![w0, w1, w2]).2 2
    change pooledScore (sectorScore3 heteroErr3) ![w0, w1, w2] 0 -
      max (pooledScore (sectorScore3 heteroErr3) ![w0, w1, w2] (0 : Fin 3).succ)
        (max (pooledScore (sectorScore3 heteroErr3) ![w0, w1, w2] (1 : Fin 3).succ)
          (pooledScore (sectorScore3 heteroErr3) ![w0, w1, w2] (2 : Fin 3).succ)) = m
    rw [h0, h1, h2, h3, Fin.sum_univ_three]
    simp only [heteroErr3, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.tail_cons, Matrix.head_cons]
    convert hm using 1
    norm_num
  have hp1_T : topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 1)) = 11 / 80 := by
    rw [hp1_eq]; exact eval_tm (1 / 2) (1 / 4) (1 / 4) (11 / 80) (by norm_num)
  have hp2_T : topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 2)) = 7 / 120 := by
    rw [hp2_eq]; exact eval_tm (2 / 3) (1 / 6) (1 / 6) (7 / 120) (by norm_num)
  have hp3_T : topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 3)) = -(1 / 200) := by
    rw [hp3_eq]; exact eval_tm (4 / 5) (1 / 10) (1 / 10) (-(1 / 200)) (by norm_num)
  have hw0_iff : ∀ w0 : ℝ, 0 ≤ w0 →
      (0 < topMargin4 (pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2]) ↔
        w0 < 15 / 19) := by
    intro w0 hw0
    rw [topMargin4_pos_iff]
    obtain ⟨h0, hk⟩ := pooledScore_sectorScore3_eval heteroErr3 ![w0, (1 - w0) / 2, (1 - w0) / 2]
    have h0_val : pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] 0 =
        (15 + 3 * w0) / 40 := by
      rw [h0, Fin.sum_univ_three]; simp [heteroErr3]; ring
    have hr0_val : pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] (0 : Fin 3).succ =
        (22 * w0) / 40 := by
      rw [hk 0]; simp [heteroErr3]; ring
    have hr1_val : pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] (1 : Fin 3).succ =
        (12 - 12 * w0) / 40 := by
      rw [hk 1]; simp [heteroErr3]; ring
    have hr2_val : pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] (2 : Fin 3).succ =
        (13 - 13 * w0) / 40 := by
      rw [hk 2]; simp [heteroErr3]; ring
    constructor
    · intro h
      have h0' := h 0
      rw [h0_val, hr0_val] at h0'
      linarith
    · intro hlt r
      fin_cases r
      · change pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] (0 : Fin 3).succ < _
        rw [hr0_val, h0_val]; linarith
      · change pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] (1 : Fin 3).succ < _
        rw [hr1_val, h0_val]; linarith
      · change pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2] (2 : Fin 3).succ < _
        rw [hr2_val, h0_val]; linarith
  exact ⟨hp1_T, hp2_T, hp3_T, hw0_iff⟩

private lemma byzantine_6sector_eval :
    let s_eq_byz := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6
    let s_agg_byz := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6
    let s_pow_byz := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)
    let s_hyb_byz := pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4))
    (∀ j : Fin 6, 0 ≤ equalWeights6 j) ∧ (∑ j : Fin 6, equalWeights6 j) = 1 ∧
    (∀ j : Fin 6, 0 ≤ aggWeights6 j) ∧ (∑ j : Fin 6, aggWeights6 j) = 1 ∧
    powerWeights byzTau6 4 = ![8 / 9, 1 / 18, 1 / 18, 0, 0, 0] ∧
    (∀ j : Fin 6, 0 ≤ powerWeights byzTau6 4 j) ∧ (∑ j : Fin 6, powerWeights byzTau6 4 j) = 1 ∧
    binaryGateWeights byzTau6 (1 / 4) = hybridWeights6 ∧
    (∀ j : Fin 6, 0 ≤ binaryGateWeights byzTau6 (1 / 4) j) ∧
    (∑ j : Fin 6, binaryGateWeights byzTau6 (1 / 4) j) = 1 ∧
    s_eq_byz 0 = 1 / 5 ∧ maxRivalScore4 s_eq_byz = 71 / 120 ∧ topMargin4 s_eq_byz = -(47 / 120) ∧
    s_agg_byz 0 = 177 / 400 ∧ maxRivalScore4 s_agg_byz = 99 / 200 ∧ topMargin4 s_agg_byz = -(21 / 400) ∧
    s_pow_byz 0 = 53 / 120 ∧ maxRivalScore4 s_pow_byz = 22 / 45 ∧ topMargin4 s_pow_byz = -(17 / 360) ∧
    s_hyb_byz 0 = 2 / 5 ∧ maxRivalScore4 s_hyb_byz = 13 / 60 ∧ topMargin4 s_hyb_byz = 11 / 60 := by
  dsimp only
  obtain ⟨_, _, _, _, hpow3_eq, _, _, _, _, _, heq3_0, heq3_M, heq3_T,
    hagg3_0, hagg3_M, hagg3_T, hpow3_0, hpow3_M, hpow3_T⟩ := hetero_3sector_eval
  have hnn_eq6 : ∀ j : Fin 6, 0 ≤ equalWeights6 j := fun _ => by simp [equalWeights6]
  have hsum_eq6 : (∑ j : Fin 6, equalWeights6 j) = 1 := by
    rw [fin_sum_univ_six]; simp [equalWeights6]; norm_num
  have hnn_agg6 : ∀ j : Fin 6, 0 ≤ aggWeights6 j := fun j => by
    (fin_cases j <;> simp [aggWeights6]); norm_num
  have hsum_agg6 : (∑ j : Fin 6, aggWeights6 j) = 1 := by
    rw [fin_sum_univ_six]; simp [aggWeights6]; norm_num
  have hpow6_eq : powerWeights byzTau6 4 = ![8 / 9, 1 / 18, 1 / 18, 0, 0, 0] := by
    funext k
    unfold powerWeights byzTau6
    rw [fin_sum_univ_six]
    fin_cases k <;> simp <;> norm_num
  have hnn_pow6 : ∀ j : Fin 6, 0 ≤ powerWeights byzTau6 4 j := fun j => by
    rw [hpow6_eq]; (fin_cases j <;> simp); norm_num
  have hsum_pow6 : (∑ j : Fin 6, powerWeights byzTau6 4 j) = 1 := by
    rw [hpow6_eq, fin_sum_univ_six]; simp; norm_num
  have hhyb_param := binaryGateWeights_parametric_byzantine_rescue heteroErr3 byzTau6 (1 / 4)
    (fun k => by fin_cases k <;> simp [byzTau6] <;> norm_num)
    (fun k => by fin_cases k <;> simp [byzTau6])
  have hhyb6_eq : binaryGateWeights byzTau6 (1 / 4) = hybridWeights6 := hhyb_param.2.2.2.1
  have hnn_hyb6 : ∀ j : Fin 6, 0 ≤ binaryGateWeights byzTau6 (1 / 4) j := hhyb_param.2.1
  have hsum_hyb6 : (∑ j : Fin 6, binaryGateWeights byzTau6 (1 / 4) j) = 1 := hhyb_param.2.2.1
  have hhyb6_score : pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4)) =
      pooledScore (sectorScore3 heteroErr3) equalWeights3 := hhyb_param.2.2.2.2.1
  have heq6_0 : pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 0 = 1 / 5 := by
    unfold pooledScore equalWeights6
    rw [fin_sum_univ_six]
    simp [sectorScoreByz6, sectorScore3, heteroErr3]
    norm_num
  have heq6_M : maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6) = 71 / 120 := by
    unfold maxRivalScore4 pooledScore equalWeights6
    rw [fin_sum_univ_six, fin_sum_univ_six, fin_sum_univ_six]
    simp [sectorScoreByz6, sectorScore3, heteroErr3]
    norm_num
  have heq6_T : topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6) = -(47 / 120) := by
    unfold topMargin4; rw [heq6_0, heq6_M]; norm_num
  have hagg6_eq : pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 =
      pooledScore (sectorScore3 heteroErr3) aggWeights3 := by
    funext y
    unfold pooledScore aggWeights6 aggWeights3
    rw [fin_sum_univ_six, Fin.sum_univ_three]
    simp [sectorScoreByz6]
  have hpow6_score : pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) =
      pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4) := by
    funext y
    rw [hpow6_eq, hpow3_eq]
    unfold pooledScore
    rw [fin_sum_univ_six, Fin.sum_univ_three]
    simp [sectorScoreByz6]
  exact ⟨hnn_eq6, hsum_eq6, hnn_agg6, hsum_agg6, hpow6_eq, hnn_pow6, hsum_pow6,
    hhyb6_eq, hnn_hyb6, hsum_hyb6,
    heq6_0, heq6_M, heq6_T,
    by rw [hagg6_eq]; exact hagg3_0, by rw [hagg6_eq]; exact hagg3_M, by rw [hagg6_eq]; exact hagg3_T,
    by rw [hpow6_score]; exact hpow3_0, by rw [hpow6_score]; exact hpow3_M, by rw [hpow6_score]; exact hpow3_T,
    by rw [hhyb6_score]; exact heq3_0, by rw [hhyb6_score]; exact heq3_M, by rw [hhyb6_score]; exact heq3_T⟩

private lemma byzantine_soft_tau_separation :
    binaryGateWeights byzTau6Soft (1 / 4) = hybridWeights6 ∧
    topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6Soft (1 / 4))) = 11 / 60 ∧
    (∀ p : ℕ, 0 < ∑ j : Fin 6, (byzTau6Soft j) ^ p ∧
      (∀ j : Fin 6, 0 ≤ powerWeights byzTau6Soft p j) ∧
      (∑ j : Fin 6, powerWeights byzTau6Soft p j) = 1) ∧
    topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft 1)) = -(1 / 8) ∧
    topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft 2)) = -(13 / 648) ∧
    (∀ p : ℕ, topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft p)) < 0) := by
  obtain ⟨_, _, _, _, _, _, _, _, _, _, _, _, heq3_T, _, _, _, _, _, _⟩ := hetero_3sector_eval
  obtain ⟨_, _, _, _, _, _, _, _, _, _, _, _, heq6_T, _, _, _, _, _, _, _, _, _⟩ := byzantine_6sector_eval
  have hgate_param := binaryGateWeights_parametric_byzantine_rescue heteroErr3 byzTau6Soft (1 / 4)
    (fun k => by fin_cases k <;> simp [byzTau6Soft] <;> norm_num)
    (fun k => by fin_cases k <;> simp [byzTau6Soft] <;> norm_num)
  have hgate_eq : binaryGateWeights byzTau6Soft (1 / 4) = hybridWeights6 := hgate_param.2.2.2.1
  have hgate_T : topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6Soft (1 / 4))) =
      11 / 60 := by
    rw [hgate_param.2.2.2.2.1]; exact heq3_T
  have hZ_eq : ∀ p : ℕ, (∑ j : Fin 6, (byzTau6Soft j) ^ p) =
      1 + 2 * (1 / 2 : ℝ) ^ p + 3 * (1 / 5 : ℝ) ^ p := fun p => by
    rw [fin_sum_univ_six]; simp [byzTau6Soft]; ring
  have hZ_pos : ∀ p : ℕ, 0 < ∑ j : Fin 6, (byzTau6Soft j) ^ p := fun p => by
    rw [hZ_eq p]; positivity
  have hsimplex : ∀ p : ℕ, 0 < ∑ j : Fin 6, (byzTau6Soft j) ^ p ∧
      (∀ j : Fin 6, 0 ≤ powerWeights byzTau6Soft p j) ∧
      (∑ j : Fin 6, powerWeights byzTau6Soft p j) = 1 := fun p => by
    have hZp := hZ_pos p
    have hnn : ∀ j : Fin 6, 0 ≤ powerWeights byzTau6Soft p j := fun j => by
      unfold powerWeights
      refine div_nonneg (pow_nonneg ?_ p) (le_of_lt hZp)
      fin_cases j <;> simp [byzTau6Soft]
    have hsum1 : (∑ j : Fin 6, powerWeights byzTau6Soft p j) = 1 := by
      unfold powerWeights
      rw [← Finset.sum_div, div_self hZp.ne']
    exact ⟨hZp, hnn, hsum1⟩
  have hp0_eq : powerWeights byzTau6Soft 0 = equalWeights6 := by
    funext k; unfold powerWeights equalWeights6; rw [hZ_eq 0]; fin_cases k <;> simp [byzTau6Soft] <;> norm_num
  have hp1_eq : powerWeights byzTau6Soft 1 = ![5 / 13, 5 / 26, 5 / 26, 1 / 13, 1 / 13, 1 / 13] := by
    funext k; unfold powerWeights; rw [hZ_eq 1]; fin_cases k <;> simp [byzTau6Soft] <;> norm_num
  have hp2_eq : powerWeights byzTau6Soft 2 = ![50 / 81, 25 / 162, 25 / 162, 2 / 81, 2 / 81, 2 / 81] := by
    funext k; unfold powerWeights; rw [hZ_eq 2]; fin_cases k <;> simp [byzTau6Soft] <;> norm_num
  have hp1_T : topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft 1)) = -(1 / 8) := by
    rw [hp1_eq]
    unfold topMargin4 maxRivalScore4 pooledScore
    rw [fin_sum_univ_six, fin_sum_univ_six, fin_sum_univ_six, fin_sum_univ_six]
    simp [sectorScoreByz6, sectorScore3, heteroErr3]
    norm_num
  have hp2_T : topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft 2)) = -(13 / 648) := by
    rw [hp2_eq]
    unfold topMargin4 maxRivalScore4 pooledScore
    rw [fin_sum_univ_six, fin_sum_univ_six, fin_sum_univ_six, fin_sum_univ_six]
    simp [sectorScoreByz6, sectorScore3, heteroErr3]
    norm_num
  have hall_neg : ∀ p : ℕ,
      topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft p)) < 0 := fun p => by
    match p with
    | 0 => rw [hp0_eq, heq6_T]; norm_num
    | 1 => rw [hp1_T]; norm_num
    | 2 => rw [hp2_T]; norm_num
    | k + 3 =>
      set s := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft (k + 3))
      set Z := ∑ j : Fin 6, (byzTau6Soft j) ^ (k + 3)
      have hZp : 0 < Z := hZ_pos (k + 3)
      have hpull : ∀ y : Fin 4, s y =
          (∑ j : Fin 6, (byzTau6Soft j) ^ (k + 3) * sectorScoreByz6 heteroErr3 j y) / Z := fun y => by
        unfold s pooledScore powerWeights
        simp only [div_mul_eq_mul_div, ← Finset.sum_div]
        rfl
      have hs0 : s 0 = (9 / 20 + (3 / 4 : ℝ) * (1 / 2 : ℝ) ^ (k + 3)) / Z := by
        rw [hpull 0, fin_sum_univ_six]
        congr 1
        simp [sectorScoreByz6, sectorScore3, heteroErr3, byzTau6Soft]
        ring
      have hs1 : s 1 = (11 / 20 + 3 * (1 / 5 : ℝ) ^ (k + 3)) / Z := by
        rw [hpull 1, fin_sum_univ_six]
        congr 1
        simp [sectorScoreByz6, sectorScore3, heteroErr3, byzTau6Soft]
        ring
      have hpow2 : (1 / 2 : ℝ) ^ (k + 3) ≤ 1 / 8 := by
        rw [pow_add]
        have hk : (1 / 2 : ℝ) ^ k ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
        have h3 : (1 / 2 : ℝ) ^ 3 = 1 / 8 := by norm_num
        rw [h3]; linarith
      have hpow5 : 0 < (1 / 5 : ℝ) ^ (k + 3) := by positivity
      have hdiff_neg : s 0 - s 1 < 0 := by
        rw [hs0, hs1, ← sub_div]
        exact div_neg_of_neg_of_pos (by linarith) hZp
      have hle_max : s 1 ≤ maxRivalScore4 s := le_max_left _ _
      unfold topMargin4
      linarith
  exact ⟨hgate_eq, hgate_T, hsimplex, hp1_T, hp2_T, hall_neg⟩

private lemma five_regime_score_vectors :
    sectorScore3 heteroErr3 0 = ![9 / 20, 11 / 20, 0, 0] ∧
    pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 = ![1 / 5, 71 / 120, 1 / 10, 13 / 120] ∧
    pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 = ![177 / 400, 99 / 200, 3 / 100, 13 / 400] ∧
    pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) =
      ![53 / 120, 22 / 45, 1 / 30, 13 / 360] ∧
    pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4)) =
      ![2 / 5, 11 / 60, 1 / 5, 13 / 60] := by
  obtain ⟨_, _, _, _, hpow6_eq, _, _, hhyb6_eq, _, _, _, _, _, _, _, _, _, _, _, _, _, _⟩ :=
    byzantine_6sector_eval
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · funext y; (fin_cases y <;> simp [sectorScore3, heteroErr3]); norm_num
  · funext y
    unfold pooledScore equalWeights6
    rw [fin_sum_univ_six]
    fin_cases y <;> simp [sectorScoreByz6, sectorScore3, heteroErr3] <;> norm_num
  · funext y
    unfold pooledScore aggWeights6
    rw [fin_sum_univ_six]
    fin_cases y <;> simp [sectorScoreByz6, sectorScore3, heteroErr3] <;> norm_num
  · funext y
    rw [hpow6_eq]
    unfold pooledScore
    rw [fin_sum_univ_six]
    fin_cases y <;> simp [sectorScoreByz6, sectorScore3, heteroErr3] <;> norm_num
  · funext y
    rw [hhyb6_eq]
    unfold pooledScore hybridWeights6
    rw [fin_sum_univ_six]
    fin_cases y <;> simp [sectorScoreByz6, sectorScore3, heteroErr3] <;> norm_num

private lemma lohe_full4_regime_failing_helper {s : Fin 4 → ℝ}
    {v0 v1 v2 v3 d : ℝ} {n0 n1 rad : ℝ}
    (hs : s = ![v0, v1, v2, v3])
    (hsum1 : v0 + v1 + v2 + v3 = 1)
    (hd : 0 < d) (hrad : 0 < rad)
    (hsq : v0 ^ 2 + v1 ^ 2 + v2 ^ 2 + v3 ^ 2 = rad / d ^ 2)
    (hn0 : v0 * d = n0) (hn1 : v1 * d = n1) (h01 : v0 < v1)
    (hn1pos : 0 < n1) (hhalf : rad < 4 * n1 ^ 2) :
    let D := fourTargetDrive s
    let q := loheFourTargetCurve s
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t ∧
      -(‖loheRHS (q t) (-D)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q τ) (qBasis 0)) (v0 - 1 / 4) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q τ) (qBasis 0)) (-(v0 - 1 / 4)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q τ) (qBasis 1)) (v1 - 1 / 4) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q τ) (qBasis 0) - inner ℝ (q τ) (qBasis 1)) (v0 - v1) 0 ∧
    Tendsto (fun t => inner ℝ (q t) (qBasis 0)) atTop (nhds (n0 / Real.sqrt rad)) ∧
    Tendsto (fun t => inner ℝ (q t) (qBasis 1)) atTop (nhds (n1 / Real.sqrt rad)) ∧
    n0 / Real.sqrt rad < n1 / Real.sqrt rad ∧
    (1 / 2 : ℝ) < n1 / Real.sqrt rad := by
  dsimp only
  have hsum_val : (∑ y : Fin 4, s y) = 1 := by
    rw [hs, Fin.sum_univ_four]; simp; exact hsum1
  have hsum_pos : 0 < ∑ y : Fin 4, s y := by rw [hsum_val]; norm_num
  obtain ⟨_, _, hnorm, hode, hlyap, hstrict, _⟩ := loheFourTargetCurve_ode_and_lyapunov hsum_pos
  obtain ⟨hvel, hprobe, hmvel, hlim, _, _⟩ := loheFourTargetCurve_vel_and_limits hsum_pos
  have hs0 : s 0 = v0 := by rw [hs]; simp
  have hs1 : s 1 = v1 := by rw [hs]; simp
  have hs2 : s 2 = v2 := by rw [hs]; simp
  have hs3 : s 3 = v3 := by rw [hs]; simp
  have hne01 : s 0 ≠ s 1 := by rw [hs0, hs1]; linarith
  have hDnorm : ‖fourTargetDrive s‖ = Real.sqrt rad / d := by
    rw [(fourTargetDrive_basics s).2.2.1, hs0, hs1, hs2, hs3, hsq, Real.sqrt_div (le_of_lt hrad),
      Real.sqrt_sq (le_of_lt hd)]
  have hlim0 : s 0 / ‖fourTargetDrive s‖ = n0 / Real.sqrt rad := by
    rw [hs0, hDnorm]
    have hsr : Real.sqrt rad ≠ 0 := (Real.sqrt_pos.mpr hrad).ne'
    field_simp [hd.ne', hsr]
    linarith [hn0]
  have hlim1 : s 1 / ‖fourTargetDrive s‖ = n1 / Real.sqrt rad := by
    rw [hs1, hDnorm]
    have hsr : Real.sqrt rad ≠ 0 := (Real.sqrt_pos.mpr hrad).ne'
    field_simp [hd.ne', hsr]
    linarith [hn1]
  have hlt_lim : n0 / Real.sqrt rad < n1 / Real.sqrt rad := by
    rw [div_lt_div_iff_of_pos_right (Real.sqrt_pos.mpr hrad)]
    nlinarith [hn0, hn1, hd, h01]
  have hgt_half : (1 / 2 : ℝ) < n1 / Real.sqrt rad := by
    have hsr_pos : 0 < Real.sqrt rad := Real.sqrt_pos.mpr hrad
    have hsr_sq : Real.sqrt rad ^ 2 = rad := Real.sq_sqrt hrad.le
    rw [div_lt_div_iff₀ (by norm_num) hsr_pos]
    nlinarith [hsr_pos, hsr_sq, hn1pos, hhalf]
  refine ⟨hnorm, hode, fun t => ⟨hlyap t, (hstrict 0 1 hne01 t).2⟩, ?_, ?_, ?_, ?_, ?_, ?_,
    hlt_lim, hgt_half⟩
  · convert hvel 0 using 1; rw [hs0, hsum_val]
  · convert hprobe using 1; rw [hs0, hsum_val]
  · convert hvel 1 using 1; rw [hs1, hsum_val]
  · convert hmvel 1 using 1; rw [hs0, hs1]
  · rw [← hlim0]; exact hlim 0
  · rw [← hlim1]; exact hlim 1

private lemma lohe_byzantine_five_regime_full4_instantiation :
    let s_single := sectorScore3 heteroErr3 0
    let s_eq_byz := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6
    let s_agg := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6
    let s_pow4 := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)
    let s_hybrid := pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4))
    let q_single := loheFourTargetCurve s_single
    let D_single := fourTargetDrive s_single
    let q_eq_byz := loheFourTargetCurve s_eq_byz
    let D_eq_byz := fourTargetDrive s_eq_byz
    let q_agg := loheFourTargetCurve s_agg
    let D_agg := fourTargetDrive s_agg
    let q_pow4 := loheFourTargetCurve s_pow4
    let D_pow4 := fourTargetDrive s_pow4
    let q_hybrid := loheFourTargetCurve s_hybrid
    let D_hybrid := fourTargetDrive s_hybrid
    -- 1. Best single donor: rival 1 rises (+3/10), margin -1/10, 9/√202 < 11/√202 and 1/2 < 11/√202
    (∀ t : ℝ, ‖q_single t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q_single (loheRHS (q_single t) (-D_single)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_single τ) D_single)
        (-(‖loheRHS (q_single t) (-D_single)‖ ^ 2)) t ∧
      -(‖loheRHS (q_single t) (-D_single)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q_single τ) (qBasis 0)) (1 / 5 : ℝ) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q_single τ) (qBasis 0)) (-(1 / 5 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_single τ) (qBasis 1)) (3 / 10 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_single τ) (qBasis 0) - inner ℝ (q_single τ) (qBasis 1))
      (-(1 / 10 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_single t) (qBasis 0)) atTop (nhds (9 / Real.sqrt 202)) ∧
    Tendsto (fun t => inner ℝ (q_single t) (qBasis 1)) atTop (nhds (11 / Real.sqrt 202)) ∧
    9 / Real.sqrt 202 < 11 / Real.sqrt 202 ∧
    (1 / 2 : ℝ) < 11 / Real.sqrt 202 ∧
    -- 2. Byzantine EqualPooled: rival 1 rises (+41/120), margin -47/120, 24/√5930 < 71/√5930 and 1/2 < 71/√5930
    (∀ t : ℝ, ‖q_eq_byz t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q_eq_byz (loheRHS (q_eq_byz t) (-D_eq_byz)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_eq_byz τ) D_eq_byz)
        (-(‖loheRHS (q_eq_byz t) (-D_eq_byz)‖ ^ 2)) t ∧
      -(‖loheRHS (q_eq_byz t) (-D_eq_byz)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q_eq_byz τ) (qBasis 0)) (-(1 / 20 : ℝ)) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q_eq_byz τ) (qBasis 0)) (1 / 20 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_eq_byz τ) (qBasis 1)) (41 / 120 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_eq_byz τ) (qBasis 0) - inner ℝ (q_eq_byz τ) (qBasis 1))
      (-(47 / 120 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_eq_byz t) (qBasis 0)) atTop (nhds (24 / Real.sqrt 5930)) ∧
    Tendsto (fun t => inner ℝ (q_eq_byz t) (qBasis 1)) atTop (nhds (71 / Real.sqrt 5930)) ∧
    24 / Real.sqrt 5930 < 71 / Real.sqrt 5930 ∧
    (1 / 2 : ℝ) < 71 / Real.sqrt 5930 ∧
    -- 3. Aggressive concentration aggWeights6: rival 1 rises (+49/200), margin -21/400, 177/√70846 < 198/√70846 and 1/2 < 198/√70846
    (∀ t : ℝ, ‖q_agg t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q_agg (loheRHS (q_agg t) (-D_agg)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_agg τ) D_agg)
        (-(‖loheRHS (q_agg t) (-D_agg)‖ ^ 2)) t ∧
      -(‖loheRHS (q_agg t) (-D_agg)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q_agg τ) (qBasis 0)) (77 / 400 : ℝ) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q_agg τ) (qBasis 0)) (-(77 / 400 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_agg τ) (qBasis 1)) (49 / 200 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_agg τ) (qBasis 0) - inner ℝ (q_agg τ) (qBasis 1))
      (-(21 / 400 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_agg t) (qBasis 0)) atTop (nhds (177 / Real.sqrt 70846)) ∧
    Tendsto (fun t => inner ℝ (q_agg t) (qBasis 1)) atTop (nhds (198 / Real.sqrt 70846)) ∧
    177 / Real.sqrt 70846 < 198 / Real.sqrt 70846 ∧
    (1 / 2 : ℝ) < 198 / Real.sqrt 70846 ∧
    -- 4. Exact tau^4 powerWeights: rival 1 rises (+43/180), margin -17/360, 159/√56570 < 176/√56570 and 1/2 < 176/√56570
    (∀ t : ℝ, ‖q_pow4 t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q_pow4 (loheRHS (q_pow4 t) (-D_pow4)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_pow4 τ) D_pow4)
        (-(‖loheRHS (q_pow4 t) (-D_pow4)‖ ^ 2)) t ∧
      -(‖loheRHS (q_pow4 t) (-D_pow4)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q_pow4 τ) (qBasis 0)) (23 / 120 : ℝ) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q_pow4 τ) (qBasis 0)) (-(23 / 120 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_pow4 τ) (qBasis 1)) (43 / 180 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_pow4 τ) (qBasis 0) - inner ℝ (q_pow4 τ) (qBasis 1))
      (-(17 / 360 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_pow4 t) (qBasis 0)) atTop (nhds (159 / Real.sqrt 56570)) ∧
    Tendsto (fun t => inner ℝ (q_pow4 t) (qBasis 1)) atTop (nhds (176 / Real.sqrt 56570)) ∧
    159 / Real.sqrt 56570 < 176 / Real.sqrt 56570 ∧
    (1 / 2 : ℝ) < 176 / Real.sqrt 56570 ∧
    -- 5. Binary-Gated Pooling: positive margins vs all 3 rivals (+13/60, +1/5, +11/60) and target 0 ends above all 3;
    --    here all 3 rivals also fall at t = 0 (-1/15, -1/20, -1/30 < 0) and end < 1/2 < 24/√1010 (stronger than required for success)
    (∀ t : ℝ, ‖q_hybrid t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q_hybrid (loheRHS (q_hybrid t) (-D_hybrid)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_hybrid τ) D_hybrid)
        (-(‖loheRHS (q_hybrid t) (-D_hybrid)‖ ^ 2)) t ∧
      -(‖loheRHS (q_hybrid t) (-D_hybrid)‖ ^ 2) < 0) ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0)) (3 / 20 : ℝ) 0 ∧
    HasDerivAt (fun τ => quatBondEnergy (q_hybrid τ) (qBasis 0)) (-(3 / 20 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 1)) (-(1 / 15 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 2)) (-(1 / 20 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 3)) (-(1 / 30 : ℝ)) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0) - inner ℝ (q_hybrid τ) (qBasis 1))
      (13 / 60 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0) - inner ℝ (q_hybrid τ) (qBasis 2))
      (1 / 5 : ℝ) 0 ∧
    HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0) - inner ℝ (q_hybrid τ) (qBasis 3))
      (11 / 60 : ℝ) 0 ∧
    Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 0)) atTop (nhds (24 / Real.sqrt 1010)) ∧
    Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 1)) atTop (nhds (11 / Real.sqrt 1010)) ∧
    Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 2)) atTop (nhds (12 / Real.sqrt 1010)) ∧
    Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 3)) atTop (nhds (13 / Real.sqrt 1010)) ∧
    11 / Real.sqrt 1010 < 1 / 2 ∧
    12 / Real.sqrt 1010 < 1 / 2 ∧
    13 / Real.sqrt 1010 < 1 / 2 ∧
    1 / 2 < 24 / Real.sqrt 1010 := by
  dsimp only
  obtain ⟨hv_s, hv_eq, hv_agg, hv_pow, hv_hyb⟩ := five_regime_score_vectors
  have h1 := lohe_full4_regime_failing_helper (d := 20) (n0 := 9) (n1 := 11) (rad := 202)
    hv_s (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  have h2 := lohe_full4_regime_failing_helper (d := 120) (n0 := 24) (n1 := 71) (rad := 5930)
    hv_eq (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  have h3 := lohe_full4_regime_failing_helper (d := 400) (n0 := 177) (n1 := 198) (rad := 70846)
    hv_agg (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  have h4 := lohe_full4_regime_failing_helper (d := 360) (n0 := 159) (n1 := 176) (rad := 56570)
    hv_pow (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num)
  -- Binary-gated full 4-target regime
  set s_hyb := pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4))
  have hsum_hyb : (∑ y : Fin 4, s_hyb y) = 1 := by
    rw [hv_hyb, Fin.sum_univ_four]; simp; norm_num
  have hsum_hyb_pos : 0 < ∑ y : Fin 4, s_hyb y := by rw [hsum_hyb]; norm_num
  obtain ⟨_, _, hhyb_norm, hhyb_ode, hhyb_lyap, hhyb_strict, _⟩ :=
    loheFourTargetCurve_ode_and_lyapunov hsum_hyb_pos
  obtain ⟨hhyb_vel, hhyb_probe, hhyb_mvel, hhyb_lim, _, _⟩ :=
    loheFourTargetCurve_vel_and_limits hsum_hyb_pos
  have hh0 : s_hyb 0 = 2 / 5 := by rw [hv_hyb]; simp
  have hh1 : s_hyb 1 = 11 / 60 := by rw [hv_hyb]; simp
  have hh2 : s_hyb 2 = 1 / 5 := by rw [hv_hyb]; simp
  have hh3 : s_hyb 3 = 13 / 60 := by rw [hv_hyb]; simp
  have hne_hyb : s_hyb 0 ≠ s_hyb 1 := by rw [hh0, hh1]; norm_num
  have hDhyb_norm : ‖fourTargetDrive s_hyb‖ = Real.sqrt 1010 / 60 := by
    rw [(fourTargetDrive_basics s_hyb).2.2.1, hh0, hh1, hh2, hh3,
      show (2 / 5 : ℝ) ^ 2 + (11 / 60) ^ 2 + (1 / 5) ^ 2 + (13 / 60) ^ 2 = 1010 / 60 ^ 2 by norm_num,
      Real.sqrt_div (by norm_num), Real.sqrt_sq (by norm_num)]
  have hsr1010_pos : 0 < Real.sqrt 1010 := Real.sqrt_pos.mpr (by norm_num)
  have hsr1010_sq : Real.sqrt 1010 ^ 2 = 1010 := Real.sq_sqrt (by norm_num)
  have hhyb_l0 : s_hyb 0 / ‖fourTargetDrive s_hyb‖ = 24 / Real.sqrt 1010 := by
    rw [hh0, hDhyb_norm]; field_simp [hsr1010_pos.ne']; ring
  have hhyb_l1 : s_hyb 1 / ‖fourTargetDrive s_hyb‖ = 11 / Real.sqrt 1010 := by
    rw [hh1, hDhyb_norm]; field_simp [hsr1010_pos.ne']
  have hhyb_l2 : s_hyb 2 / ‖fourTargetDrive s_hyb‖ = 12 / Real.sqrt 1010 := by
    rw [hh2, hDhyb_norm]; field_simp [hsr1010_pos.ne']; ring
  have hhyb_l3 : s_hyb 3 / ‖fourTargetDrive s_hyb‖ = 13 / Real.sqrt 1010 := by
    rw [hh3, hDhyb_norm]; field_simp [hsr1010_pos.ne']
  have hlt13 : 13 / Real.sqrt 1010 < 1 / 2 := by
    rw [div_lt_div_iff₀ hsr1010_pos (by norm_num)]
    nlinarith [hsr1010_pos, hsr1010_sq]
  have hlt12 : 12 / Real.sqrt 1010 < 1 / 2 :=
    lt_trans (div_lt_div_of_pos_right (by norm_num) hsr1010_pos) hlt13
  have hlt11 : 11 / Real.sqrt 1010 < 1 / 2 :=
    lt_trans (div_lt_div_of_pos_right (by norm_num) hsr1010_pos) hlt12
  have hgt24 : 1 / 2 < 24 / Real.sqrt 1010 := by
    rw [div_lt_div_iff₀ (by norm_num) hsr1010_pos]
    nlinarith [hsr1010_pos, hsr1010_sq]
  refine ⟨h1.1, h1.2.1, h1.2.2.1, ?_, ?_, ?_, ?_,
      h1.2.2.2.2.2.2.2.1, h1.2.2.2.2.2.2.2.2.1, h1.2.2.2.2.2.2.2.2.2.1, h1.2.2.2.2.2.2.2.2.2.2,
    h2.1, h2.2.1, h2.2.2.1, ?_, ?_, ?_, ?_,
      h2.2.2.2.2.2.2.2.1, h2.2.2.2.2.2.2.2.2.1, h2.2.2.2.2.2.2.2.2.2.1, h2.2.2.2.2.2.2.2.2.2.2,
    h3.1, h3.2.1, h3.2.2.1, ?_, ?_, ?_, ?_,
      h3.2.2.2.2.2.2.2.1, h3.2.2.2.2.2.2.2.2.1, h3.2.2.2.2.2.2.2.2.2.1, h3.2.2.2.2.2.2.2.2.2.2,
    h4.1, h4.2.1, h4.2.2.1, ?_, ?_, ?_, ?_,
      h4.2.2.2.2.2.2.2.1, h4.2.2.2.2.2.2.2.2.1, h4.2.2.2.2.2.2.2.2.2.1, h4.2.2.2.2.2.2.2.2.2.2,
    hhyb_norm, hhyb_ode, fun t => ⟨hhyb_lyap t, (hhyb_strict 0 1 hne_hyb t).2⟩,
    ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, hlt11, hlt12, hlt13, hgt24⟩
  · convert h1.2.2.2.1 using 1; norm_num
  · convert h1.2.2.2.2.1 using 1; norm_num
  · convert h1.2.2.2.2.2.1 using 1; norm_num
  · convert h1.2.2.2.2.2.2.1 using 1; norm_num
  · convert h2.2.2.2.1 using 1; norm_num
  · convert h2.2.2.2.2.1 using 1; norm_num
  · convert h2.2.2.2.2.2.1 using 1; norm_num
  · convert h2.2.2.2.2.2.2.1 using 1; norm_num
  · convert h3.2.2.2.1 using 1; norm_num
  · convert h3.2.2.2.2.1 using 1; norm_num
  · convert h3.2.2.2.2.2.1 using 1; norm_num
  · convert h3.2.2.2.2.2.2.1 using 1; norm_num
  · convert h4.2.2.2.1 using 1; norm_num
  · convert h4.2.2.2.2.1 using 1; norm_num
  · convert h4.2.2.2.2.2.1 using 1; norm_num
  · convert h4.2.2.2.2.2.2.1 using 1; norm_num
  · convert hhyb_vel 0 using 1; rw [hh0, hsum_hyb]; norm_num
  · convert hhyb_probe using 1; rw [hh0, hsum_hyb]; norm_num
  · convert hhyb_vel 1 using 1; rw [hh1, hsum_hyb]; norm_num
  · convert hhyb_vel 2 using 1; rw [hh2, hsum_hyb]; norm_num
  · convert hhyb_vel 3 using 1; rw [hh3, hsum_hyb]; norm_num
  · convert hhyb_mvel 1 using 1; rw [hh0, hh1]; norm_num
  · convert hhyb_mvel 2 using 1; rw [hh0, hh2]; norm_num
  · convert hhyb_mvel 3 using 1; rw [hh0, hh3]; norm_num
  · rw [← hhyb_l0]; exact hhyb_lim 0
  · rw [← hhyb_l1]; exact hhyb_lim 1
  · rw [← hhyb_l2]; exact hhyb_lim 2
  · rw [← hhyb_l3]; exact hhyb_lim 3

/-- **THEOREM 2 (LINEAR-OPERATOR / SCORE-LEVEL CROSS-SECTOR RIVAL CANCELLATION, CONCENTRATION
THRESHOLD & POWER INSTANCES, BINARY COHERENCE-GATED BYZANTINE EXCLUSION & FULL 4-TARGET DRIVE `S³`
`loheRHS` FLOW — ROOTED ONTO `Foundation.Rung0.loheRHS` WITH FLAT-AMBIENT BILINEAR
`MotherPrimitive.motherEnergy` REPRESENTATION).**
Formalizes the exact mathematical laws motivated by Stage S4 `d435 M3` (empirical sample-covariance
estimation from finite traces is abstracted to exact linear-operator / `Fin 4` score pooling;
`sectorReadoutOp` is a rank-1 outer-product readout whose bridge is definitional linearity of `*ᵥ`;
`binaryGateWeights` formalizes a discontinuous binary pass gate `1_{τ_k ≥ τ_min}` with uniform
survivor averaging; Parts (a)–(c1) are finite linear algebra and Part (c2)–(c3)'s steady-state limit
`s y / ‖D‖` preserves the score order verbatim):
1. **(a) Definitional Outer-Product Readout Bridge & Decorrelated Rival Cancellation (`K = 3`):**
   - Exact linear-operator pooling `((∑ k, w k • M k) *ᵥ x) y = pooledScore (fun k => (M k) *ᵥ x) w y`
     and unit-query (`dotProduct x x = 1`) outer-product readout
     `(∑ k, w k • sectorReadoutOp scores x k) *ᵥ x = pooledScore scores w`;
   - Symmetric equal pooling `equalWeights3 = ![1/3, 1/3, 1/3]` on `sectorScore3 (constErr3 ε)`
     gives true score `1 - ε`, rivals `ε / 3`, and exact margin `1 - (4/3) * ε` (positive iff `ε < 3/4`,
     zero at `3/4`, negative for `ε > 3/4`), rescuing every `ε ∈ (1/2, 3/4)` where all `3` individual
     donors strictly fail (`margin = 1 - 2 * ε < 0`); instantiated at `ε = 3/5`.
2. **(b) Unit-Sum Concentration Ceiling, Parametric `powerWeights` Collapse & Concentration Threshold
   (`w0* = 15/19`, real-exponent crossing `p* = log₂(15/2) ≈ 2.907`):**
   - For EVERY `ε, w : Fin 3 → ℝ`: `0 < topMargin4 (pooledScore (sectorScore3 ε) w) ↔ ∀ k, w k * ε k < ∑ j, w j * (1 - ε j)`,
     and for unit-sum weights `∑ j, w j = 1` with `0 < ε k`, proves both `(1 - ∑ j, w j * ε j) / ε k`
     and the exact `w k`-isolated ceiling `(1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k)`
     (`≤ w k → topMargin4 ≤ 0`, `< w k → topMargin4 < 0`);
   - Parametric `Fin 3` `powerWeights` simplex & asymptotic collapse law: for every `τ : Fin 3 → ℝ` with
     `0 ≤ τ 1, 0 ≤ τ 2, τ 1 < τ 0, τ 2 < τ 0`, every `p : ℕ` has positive denominator and full
     simplex membership, `powerWeights τ p 0 → 1` (`1, 2 → 0`), and for every `ε` with `1/2 < ε 0`,
     `topMargin4 (pooledScore (sectorScore3 ε) (powerWeights τ p)) → 1 - 2 * ε 0 < 0`;
   - Instantiated on `heteroErr3 = ![11/20, 3/5, 13/20]` with full simplex verification AND concentration
     threshold: `![w0, (1 - w0)/2, (1 - w0)/2]` (`0 ≤ w0`) has positive margin **iff `w0 < 15 / 19`**
     (`aggWeights3` at `w0 = 9/10 > 15/19` fails at `-21/400`); on `cohTau3 = ![1, 1/2, 1/2]`,
     the continuous real-exponent crossing derived from `w0 < 15/19` is `p* = log₂(15/2) ≈ 2.907`,
     with Lean verifying exact discrete instances `p = 1` (`+11/80`), `p = 2` (`+7/120`), `p = 3`
     (`-1/200`), and `p = 4` (`-17/360`) plus the asymptotic `p → ∞` collapse law in
     `powerWeights_parametric_collapse`, while `equalWeights3` achieves `+11/60`.
3. **(c) Parametric Binary Coherence-Gated Byzantine Exclusion, All-`p` Separation on `byzTau6Soft`,
   & Full 4-Target Drive `S³ ⊂ ℍ` `loheRHS` Flow:**
   - **(c1)** Parametric binary-gate exclusion & simplex law for `Fin 6` (positions `0, 1, 2` coherent
     with `τ_min ≤ τ`, positions `3, 4, 5` Byzantine with `τ < τ_min`): denominator `= 3 > 0`, full
     simplex membership, `binaryGateWeights τ τ_min = hybridWeights6`, exact score reduction to
     `pooledScore (sectorScore3 ε) equalWeights3`, and universal rescue across `(1/2, 3/4)^3`;
     - On `byzTau6 = ![1, 1/2, 1/2, 0, 0, 0]`, notes openly that `p ∈ {1, 2}` already zeros `τ_byz = 0`
       and rescues the instance with `+11/80, +7/120` matching `cohTau3` (arithmetic; not kernel-stated
       for `Fin 6`), while `equalWeights6` (`-47/120`), `aggWeights6` (`-21/400`), and
       `powerWeights byzTau6 4` (`-17/360`) fail and `binaryGateWeights byzTau6 (1/4)` achieves `+11/60`;
     - For `![1, 1/2, 1/2, b, b, b]` (`b ≥ 0`) on `heteroErr3` with `τ_min = 1/4`, `p = 2` rescues
       iff `b² < 7/240`, `p = 1` rescues iff `b < 11/120`, and `p = 0` and every `p ≥ 3` fail for
       all `b ≥ 0` (arithmetic; not kernel-stated), so binary gating beats every `p ∈ ℕ` strictly on
       `b ∈ (√(7/240), 1/4) ≈ (0.171, 0.25)`. On `byzTau6Soft = ![1, 1/2, 1/2, 1/5, 1/5, 1/5]`
       (`b = 1/5` in this window), Lean kernel-proves strict separation over **ALL `p : ℕ`**:
       `binaryGateWeights byzTau6Soft (1/4) = hybridWeights6` achieves **`+11/60 > 0`**, whereas
       `powerWeights byzTau6Soft p` is a valid simplex vector for all `p : ℕ`, gives `-1/8` at
       `p = 1` and `-13/648` at `p = 2`, and has **`topMargin4 < 0` for EVERY `p : ℕ`**.
   - **(c2)** Universal constant-drive `S³ ⊂ ℍ` `loheRHS` ODE tracing a great-circle arc in
     `span{unbiasedMidQuat4, D}` for EVERY `s : Fin 4 → ℝ` with `0 < ∑ y, s y`: starting from
     `unbiasedMidQuat4 = (1/2) • ∑ y, qBasis y` under full 4-target quaternion drive
     `D = fourTargetDrive s = ∑ y, s y • qBasis y`, proves `‖q t‖ = 1`, exact
     `HasDerivAt q (loheRHS (q t) (-D)) t`, **global `t`-universal Lohe Lyapunov driving-energy
     dissipation** `HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-‖loheRHS (q t) (-D)‖²) t`,
     complete equilibrium dichotomy (strict `< 0` for all `t` whenever `s i ≠ s j`, and converse
     `q t = unbiasedMidQuat4 ∧ loheRHS (q t) (-D) = 0` for all `t` whenever `∀ i j, s i = s j`),
     exact `t = 0` alignment velocities `s y - (∑ j, s j) / 4`, initial (`t = 0`) true-target probe
     energy rate `-(s 0 - (∑ j, s j) / 4)`, initial velocity margin `s 0 - s y`, and exact full
     4-target steady-state limits `s y / ‖D‖` with `(∀ r, s r.succ / ‖D‖ < s 0 / ‖D‖) ↔ 0 < topMargin4 s`;
   - **(c3)** Five-regime full 4-target drive instantiation directly from the score functions (`s_pow4`
     is the `p = 4` instance on `byzTau6`, past `p*`): all 5 trajectories satisfy exact `loheRHS` ODE
     and strict global Lyapunov driving-energy dissipation `-‖loheRHS (q t) (-D)‖² < 0` for all `t : ℝ`.
     The **general discriminator**, proved in `(c2)` for every `s` with `0 < ∑ y, s y`, compares
     target vs. rival: the `t = 0` velocity margin `s 0 - s y` and the steady-state order, equivalent
     to `0 < topMargin4 s`. Target-`0` initial velocity and target-`0` overlap `> 1/2` are **NOT**
     discriminators (`+1/5, +77/400, +23/120` exceed gated `+3/20`, and `9/√202, 177/√70846,
     159/√56570 > 1/2`, arithmetic; not kernel-stated). On these five instances: in all 4 failing
     regimes the true-vs-rival-1 margin is negative (`-1/10, -47/120, -21/400, -17/360`) and rival `1`
     ends above target `0` (`9/√202 < 11/√202`, `24/√5930 < 71/√5930`, `177/√70846 < 198/√70846`,
     `159/√56570 < 176/√56570`); under binary gating all 3 margins are positive (`+13/60, +1/5,
     +11/60`) and target `0` ends above every rival (`11/√1010, 12/√1010, 13/√1010 < 24/√1010`). The
     rival-versus-`1/2` facts (where `1/2 = ⟪unbiasedMidQuat4, qBasis y⟫`, proved as the 4th conjunct
     of private lemma `fourTargetDrive_basics` [local name `hmid_in`], not exported as a separate
     headline `(c2)` conjunct) hold on these five instances: rival `1` rising (`+3/10, +41/120,
     +49/200, +43/180`) and ending above `1/2` (`1/2 < 11/√202, 71/√5930, 198/√70846, 176/√56570`) is
     automatic for any strictly top-scoring rival when scores are non-negative, as here
     (`4·max² ≥ ∑ s²`); every rival falling (`-1/15, -1/20, -1/30`) and ending below `1/2`
     (`11/√1010, 12/√1010, 13/√1010 < 1/2 < 24/√1010`) guarantees success (reached here by balanced
     binary gating) but is **NOT** required for success (`powerWeights cohTau3 1` and `2` succeed at
     `+11/80, +7/120` while rival `1` still rises `+1/40, +7/60` and ends above `1/2` at
     `22/√1886, 44/√4850` — arithmetic; not kernel-stated). -/
theorem cross_sector_covariance_rival_cancellation_and_hybrid_pooling :
    -- (a) Definitional Outer-Product Readout Bridge & Decorrelated Rival Cancellation (K = 3 Super-Majority Rescue)
    (((∀ {K n : ℕ} (M : Fin K → Matrix (Fin 4) (Fin n) ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ) (y : Fin 4),
        ((∑ k : Fin K, w k • M k) *ᵥ x) y = pooledScore (fun k => (M k) *ᵥ x) w y) ∧
      (∀ {K n : ℕ} (scores : Fin K → Fin 4 → ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ),
        dotProduct x x = 1 →
        (∀ k : Fin K, (sectorReadoutOp scores x k) *ᵥ x = scores k) ∧
        ((∑ k : Fin K, w k • sectorReadoutOp scores x k) *ᵥ x) = pooledScore scores w)) ∧
     (∀ ε : ℝ,
        let s_eq := pooledScore (sectorScore3 (constErr3 ε)) equalWeights3
        s_eq 0 = 1 - ε ∧
        (∀ r : Fin 3, s_eq r.succ = ε / 3) ∧
        maxRivalScore4 s_eq = ε / 3 ∧
        topMargin4 s_eq = 1 - (4 / 3 : ℝ) * ε ∧
        (0 < topMargin4 s_eq ↔ ε < 3 / 4)) ∧
     (topMargin4 (pooledScore (sectorScore3 (constErr3 (3 / 4))) equalWeights3) = 0 ∧
      (∀ ε : ℝ, 3 / 4 < ε →
        topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) < 0)) ∧
     (∀ ε : ℝ, 1 / 2 < ε → ε < 3 / 4 →
        (∀ k : Fin 3,
          sectorScore3 (constErr3 ε) k 0 < sectorScore3 (constErr3 ε) k k.succ ∧
          topMargin4 (sectorScore3 (constErr3 ε) k) = 1 - 2 * ε ∧
          topMargin4 (sectorScore3 (constErr3 ε) k) < 0) ∧
        (∀ r : Fin 3,
          pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 r.succ <
            pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 0) ∧
        0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3)) ∧
     ((∀ k : Fin 3,
        sectorScore3 (constErr3 (3 / 5)) k 0 = 2 / 5 ∧
        sectorScore3 (constErr3 (3 / 5)) k k.succ = 3 / 5 ∧
        topMargin4 (sectorScore3 (constErr3 (3 / 5)) k) = -(1 / 5)) ∧
      pooledScore (sectorScore3 (constErr3 (3 / 5))) equalWeights3 0 = 2 / 5 ∧
      maxRivalScore4 (pooledScore (sectorScore3 (constErr3 (3 / 5))) equalWeights3) = 1 / 5 ∧
      topMargin4 (pooledScore (sectorScore3 (constErr3 (3 / 5))) equalWeights3) = 1 / 5)) ∧
    -- (b) Unit-Sum Concentration Ceiling, Parametric powerWeights Collapse & Concentration Threshold / Power Instances
    ((∀ (ε w : Fin 3 → ℝ),
        let s := pooledScore (sectorScore3 ε) w
        s 0 = ∑ j : Fin 3, w j * (1 - ε j) ∧
        (∀ k : Fin 3, s k.succ = w k * ε k) ∧
        (0 < topMargin4 s ↔ ∀ k : Fin 3, w k * ε k < ∑ j : Fin 3, w j * (1 - ε j)) ∧
        ((∑ j : Fin 3, w j) = 1 →
          s 0 = 1 - ∑ j : Fin 3, w j * ε j ∧
          (∀ k : Fin 3, 0 < ε k →
            ((1 - ∑ j : Fin 3, w j * ε j) / ε k ≤ w k ↔
              (1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) ≤ w k) ∧
            ((1 - ∑ j : Fin 3, w j * ε j) / ε k < w k ↔
              (1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) < w k) ∧
            ((1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) ≤ w k → topMargin4 s ≤ 0) ∧
            ((1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) < w k → topMargin4 s < 0)))) ∧
     (∀ (τ : Fin 3 → ℝ), 0 ≤ τ 1 → 0 ≤ τ 2 → τ 1 < τ 0 → τ 2 < τ 0 →
        (∀ p : ℕ, 0 < ∑ j : Fin 3, (τ j) ^ p ∧
          (∀ j : Fin 3, 0 ≤ powerWeights τ p j) ∧
          (∑ j : Fin 3, powerWeights τ p j) = 1) ∧
        Tendsto (fun p : ℕ => powerWeights τ p 0) atTop (nhds 1) ∧
        Tendsto (fun p : ℕ => powerWeights τ p 1) atTop (nhds 0) ∧
        Tendsto (fun p : ℕ => powerWeights τ p 2) atTop (nhds 0) ∧
        (∀ ε : Fin 3 → ℝ, 1 / 2 < ε 0 →
          Tendsto (fun p : ℕ => topMargin4 (pooledScore (sectorScore3 ε) (powerWeights τ p)))
            atTop (nhds (1 - 2 * ε 0)) ∧ 1 - 2 * ε 0 < 0)) ∧
     ((∀ k : Fin 3, topMargin4 (sectorScore3 heteroErr3 k) < 0) ∧
      topMargin4 (sectorScore3 heteroErr3 0) = -(1 / 10) ∧
      topMargin4 (sectorScore3 heteroErr3 1) = -(1 / 5) ∧
      topMargin4 (sectorScore3 heteroErr3 2) = -(3 / 10) ∧
      (∀ j : Fin 3, 0 ≤ equalWeights3 j) ∧ (∑ j : Fin 3, equalWeights3 j) = 1 ∧
      (∀ j : Fin 3, 0 ≤ aggWeights3 j) ∧ (∑ j : Fin 3, aggWeights3 j) = 1 ∧
      powerWeights cohTau3 4 = ![8 / 9, 1 / 18, 1 / 18] ∧
      (∀ j : Fin 3, 0 ≤ powerWeights cohTau3 4 j) ∧ (∑ j : Fin 3, powerWeights cohTau3 4 j) = 1 ∧
      pooledScore (sectorScore3 heteroErr3) equalWeights3 0 = 2 / 5 ∧
      maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) equalWeights3) = 13 / 60 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) equalWeights3) = 11 / 60 ∧
      pooledScore (sectorScore3 heteroErr3) aggWeights3 0 = 177 / 400 ∧
      maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) aggWeights3) = 99 / 200 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) aggWeights3) = -(21 / 400) ∧
      pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4) 0 = 53 / 120 ∧
      maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)) = 22 / 45 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)) = -(17 / 360) ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 1)) = 11 / 80 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 2)) = 7 / 120 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 3)) = -(1 / 200) ∧
      (∀ w0 : ℝ, 0 ≤ w0 →
        (0 < topMargin4 (pooledScore (sectorScore3 heteroErr3) ![w0, (1 - w0) / 2, (1 - w0) / 2]) ↔
          w0 < 15 / 19)))) ∧
    -- (c) Parametric Byzantine Exclusion, All-p Separation on byzTau6Soft & Full 4-Target S³ loheRHS
    (((∀ (ε : Fin 3 → ℝ) (τ : Fin 6 → ℝ) (τ_min : ℝ),
        (∀ k : Fin 3, τ_min ≤ τ (k.castAdd 3)) →
        (∀ k : Fin 3, τ (Fin.natAdd 3 k) < τ_min) →
        (∑ j : Fin 6, binaryGateIndicator τ τ_min j) = 3 ∧
        (∀ j : Fin 6, 0 ≤ binaryGateWeights τ τ_min j) ∧
        (∑ j : Fin 6, binaryGateWeights τ τ_min j) = 1 ∧
        binaryGateWeights τ τ_min = hybridWeights6 ∧
        pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min) =
          pooledScore (sectorScore3 ε) equalWeights3 ∧
        ((∀ k : Fin 3, ε k / 3 < 1 - (ε 0 + ε 1 + ε 2) / 3) →
          0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min))) ∧
        ((∀ k : Fin 3, 1 / 2 < ε k ∧ ε k < 3 / 4) →
          (∀ k : Fin 3, topMargin4 (sectorScore3 ε k) < 0) ∧
          0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min)))) ∧
      ((∀ j : Fin 6, 0 ≤ equalWeights6 j) ∧ (∑ j : Fin 6, equalWeights6 j) = 1 ∧
       (∀ j : Fin 6, 0 ≤ aggWeights6 j) ∧ (∑ j : Fin 6, aggWeights6 j) = 1 ∧
       powerWeights byzTau6 4 = ![8 / 9, 1 / 18, 1 / 18, 0, 0, 0] ∧
       (∀ j : Fin 6, 0 ≤ powerWeights byzTau6 4 j) ∧ (∑ j : Fin 6, powerWeights byzTau6 4 j) = 1 ∧
       binaryGateWeights byzTau6 (1 / 4) = hybridWeights6 ∧
       (∀ j : Fin 6, 0 ≤ binaryGateWeights byzTau6 (1 / 4) j) ∧
       (∑ j : Fin 6, binaryGateWeights byzTau6 (1 / 4) j) = 1 ∧
       pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 0 = 1 / 5 ∧
       maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6) = 71 / 120 ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6) = -(47 / 120) ∧
       pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 0 = 177 / 400 ∧
       maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6) = 99 / 200 ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6) = -(21 / 400) ∧
       pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) 0 = 53 / 120 ∧
       maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)) = 22 / 45 ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)) = -(17 / 360) ∧
       pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4)) 0 = 2 / 5 ∧
       maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4))) = 13 / 60 ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4))) = 11 / 60) ∧
      (binaryGateWeights byzTau6Soft (1 / 4) = hybridWeights6 ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6Soft (1 / 4))) = 11 / 60 ∧
       (∀ p : ℕ, 0 < ∑ j : Fin 6, (byzTau6Soft j) ^ p ∧
         (∀ j : Fin 6, 0 ≤ powerWeights byzTau6Soft p j) ∧
         (∑ j : Fin 6, powerWeights byzTau6Soft p j) = 1) ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft 1)) = -(1 / 8) ∧
       topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft 2)) = -(13 / 648) ∧
       (∀ p : ℕ, topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6Soft p)) < 0))) ∧
     (∀ (s : Fin 4 → ℝ), 0 < ∑ y : Fin 4, s y →
        let D := fourTargetDrive s
        let q := loheFourTargetCurve s
        0 < ‖D‖ ∧
        q 0 = unbiasedMidQuat4 ∧
        (∀ t : ℝ, ‖q t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
        (∀ i j : Fin 4, s i ≠ s j → ∀ t : ℝ, loheRHS (q t) (-D) ≠ 0 ∧ -(‖loheRHS (q t) (-D)‖ ^ 2) < 0) ∧
        ((∀ i j : Fin 4, s i = s j) → ∀ t : ℝ, q t = unbiasedMidQuat4 ∧ loheRHS (q t) (-D) = 0) ∧
        (∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (q τ) (qBasis y)) (s y - (∑ j : Fin 4, s j) / 4) 0) ∧
        HasDerivAt (fun τ => quatBondEnergy (q τ) (qBasis 0)) (-(s 0 - (∑ j : Fin 4, s j) / 4)) 0 ∧
        (∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (q τ) (qBasis 0) - inner ℝ (q τ) (qBasis y))
          (s 0 - s y) 0) ∧
        (∀ y : Fin 4, Tendsto (fun t => inner ℝ (q t) (qBasis y)) atTop (nhds (s y / ‖D‖))) ∧
        (∀ y : Fin 4, (s y / ‖D‖ < s 0 / ‖D‖ ↔ s y < s 0)) ∧
        ((∀ r : Fin 3, s r.succ / ‖D‖ < s 0 / ‖D‖) ↔ 0 < topMargin4 s)) ∧
     (let s_single := sectorScore3 heteroErr3 0
      let s_eq_byz := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6
      let s_agg := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6
      let s_pow4 := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)
      let s_hybrid := pooledScore (sectorScoreByz6 heteroErr3) (binaryGateWeights byzTau6 (1 / 4))
      let q_single := loheFourTargetCurve s_single
      let D_single := fourTargetDrive s_single
      let q_eq_byz := loheFourTargetCurve s_eq_byz
      let D_eq_byz := fourTargetDrive s_eq_byz
      let q_agg := loheFourTargetCurve s_agg
      let D_agg := fourTargetDrive s_agg
      let q_pow4 := loheFourTargetCurve s_pow4
      let D_pow4 := fourTargetDrive s_pow4
      let q_hybrid := loheFourTargetCurve s_hybrid
      let D_hybrid := fourTargetDrive s_hybrid
      (∀ t : ℝ, ‖q_single t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_single (loheRHS (q_single t) (-D_single)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_single τ) D_single)
          (-(‖loheRHS (q_single t) (-D_single)‖ ^ 2)) t ∧
        -(‖loheRHS (q_single t) (-D_single)‖ ^ 2) < 0) ∧
      HasDerivAt (fun τ => inner ℝ (q_single τ) (qBasis 0)) (1 / 5 : ℝ) 0 ∧
      HasDerivAt (fun τ => quatBondEnergy (q_single τ) (qBasis 0)) (-(1 / 5 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_single τ) (qBasis 1)) (3 / 10 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_single τ) (qBasis 0) - inner ℝ (q_single τ) (qBasis 1))
        (-(1 / 10 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_single t) (qBasis 0)) atTop (nhds (9 / Real.sqrt 202)) ∧
      Tendsto (fun t => inner ℝ (q_single t) (qBasis 1)) atTop (nhds (11 / Real.sqrt 202)) ∧
      9 / Real.sqrt 202 < 11 / Real.sqrt 202 ∧
      (1 / 2 : ℝ) < 11 / Real.sqrt 202 ∧
      (∀ t : ℝ, ‖q_eq_byz t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_eq_byz (loheRHS (q_eq_byz t) (-D_eq_byz)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_eq_byz τ) D_eq_byz)
          (-(‖loheRHS (q_eq_byz t) (-D_eq_byz)‖ ^ 2)) t ∧
        -(‖loheRHS (q_eq_byz t) (-D_eq_byz)‖ ^ 2) < 0) ∧
      HasDerivAt (fun τ => inner ℝ (q_eq_byz τ) (qBasis 0)) (-(1 / 20 : ℝ)) 0 ∧
      HasDerivAt (fun τ => quatBondEnergy (q_eq_byz τ) (qBasis 0)) (1 / 20 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_eq_byz τ) (qBasis 1)) (41 / 120 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_eq_byz τ) (qBasis 0) - inner ℝ (q_eq_byz τ) (qBasis 1))
        (-(47 / 120 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_eq_byz t) (qBasis 0)) atTop (nhds (24 / Real.sqrt 5930)) ∧
      Tendsto (fun t => inner ℝ (q_eq_byz t) (qBasis 1)) atTop (nhds (71 / Real.sqrt 5930)) ∧
      24 / Real.sqrt 5930 < 71 / Real.sqrt 5930 ∧
      (1 / 2 : ℝ) < 71 / Real.sqrt 5930 ∧
      (∀ t : ℝ, ‖q_agg t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_agg (loheRHS (q_agg t) (-D_agg)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_agg τ) D_agg)
          (-(‖loheRHS (q_agg t) (-D_agg)‖ ^ 2)) t ∧
        -(‖loheRHS (q_agg t) (-D_agg)‖ ^ 2) < 0) ∧
      HasDerivAt (fun τ => inner ℝ (q_agg τ) (qBasis 0)) (77 / 400 : ℝ) 0 ∧
      HasDerivAt (fun τ => quatBondEnergy (q_agg τ) (qBasis 0)) (-(77 / 400 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_agg τ) (qBasis 1)) (49 / 200 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_agg τ) (qBasis 0) - inner ℝ (q_agg τ) (qBasis 1))
        (-(21 / 400 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_agg t) (qBasis 0)) atTop (nhds (177 / Real.sqrt 70846)) ∧
      Tendsto (fun t => inner ℝ (q_agg t) (qBasis 1)) atTop (nhds (198 / Real.sqrt 70846)) ∧
      177 / Real.sqrt 70846 < 198 / Real.sqrt 70846 ∧
      (1 / 2 : ℝ) < 198 / Real.sqrt 70846 ∧
      (∀ t : ℝ, ‖q_pow4 t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_pow4 (loheRHS (q_pow4 t) (-D_pow4)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_pow4 τ) D_pow4)
          (-(‖loheRHS (q_pow4 t) (-D_pow4)‖ ^ 2)) t ∧
        -(‖loheRHS (q_pow4 t) (-D_pow4)‖ ^ 2) < 0) ∧
      HasDerivAt (fun τ => inner ℝ (q_pow4 τ) (qBasis 0)) (23 / 120 : ℝ) 0 ∧
      HasDerivAt (fun τ => quatBondEnergy (q_pow4 τ) (qBasis 0)) (-(23 / 120 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_pow4 τ) (qBasis 1)) (43 / 180 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_pow4 τ) (qBasis 0) - inner ℝ (q_pow4 τ) (qBasis 1))
        (-(17 / 360 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_pow4 t) (qBasis 0)) atTop (nhds (159 / Real.sqrt 56570)) ∧
      Tendsto (fun t => inner ℝ (q_pow4 t) (qBasis 1)) atTop (nhds (176 / Real.sqrt 56570)) ∧
      159 / Real.sqrt 56570 < 176 / Real.sqrt 56570 ∧
      (1 / 2 : ℝ) < 176 / Real.sqrt 56570 ∧
      (∀ t : ℝ, ‖q_hybrid t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_hybrid (loheRHS (q_hybrid t) (-D_hybrid)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_hybrid τ) D_hybrid)
          (-(‖loheRHS (q_hybrid t) (-D_hybrid)‖ ^ 2)) t ∧
        -(‖loheRHS (q_hybrid t) (-D_hybrid)‖ ^ 2) < 0) ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0)) (3 / 20 : ℝ) 0 ∧
      HasDerivAt (fun τ => quatBondEnergy (q_hybrid τ) (qBasis 0)) (-(3 / 20 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 1)) (-(1 / 15 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 2)) (-(1 / 20 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 3)) (-(1 / 30 : ℝ)) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0) - inner ℝ (q_hybrid τ) (qBasis 1))
        (13 / 60 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0) - inner ℝ (q_hybrid τ) (qBasis 2))
        (1 / 5 : ℝ) 0 ∧
      HasDerivAt (fun τ => inner ℝ (q_hybrid τ) (qBasis 0) - inner ℝ (q_hybrid τ) (qBasis 3))
        (11 / 60 : ℝ) 0 ∧
      Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 0)) atTop (nhds (24 / Real.sqrt 1010)) ∧
      Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 1)) atTop (nhds (11 / Real.sqrt 1010)) ∧
      Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 2)) atTop (nhds (12 / Real.sqrt 1010)) ∧
      Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 3)) atTop (nhds (13 / Real.sqrt 1010)) ∧
      11 / Real.sqrt 1010 < 1 / 2 ∧
      12 / Real.sqrt 1010 < 1 / 2 ∧
      13 / Real.sqrt 1010 < 1 / 2 ∧
      1 / 2 < 24 / Real.sqrt 1010)) := by
  -- Proof of Part (a)
  have hOpBridge :
      (∀ {K n : ℕ} (M : Fin K → Matrix (Fin 4) (Fin n) ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ) (y : Fin 4),
        ((∑ k : Fin K, w k • M k) *ᵥ x) y = pooledScore (fun k => (M k) *ᵥ x) w y) ∧
      (∀ {K n : ℕ} (scores : Fin K → Fin 4 → ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ),
        dotProduct x x = 1 →
        (∀ k : Fin K, (sectorReadoutOp scores x k) *ᵥ x = scores k) ∧
        ((∑ k : Fin K, w k • sectorReadoutOp scores x k) *ᵥ x) = pooledScore scores w) :=
    ⟨fun M w x y => linearOp_pooling_eq_pooledScore M w x y,
     fun scores w _ hx => sectorReadoutOp_unit_readout scores w hx⟩
  have hSymm : ∀ ε : ℝ,
      let s_eq := pooledScore (sectorScore3 (constErr3 ε)) equalWeights3
      s_eq 0 = 1 - ε ∧
      (∀ r : Fin 3, s_eq r.succ = ε / 3) ∧
      maxRivalScore4 s_eq = ε / 3 ∧
      topMargin4 s_eq = 1 - (4 / 3 : ℝ) * ε ∧
      (0 < topMargin4 s_eq ↔ ε < 3 / 4) := fun ε => by
    dsimp only
    have h0 : pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 0 = 1 - ε := by
      rw [(pooledScore_sectorScore3_eval (constErr3 ε) equalWeights3).1, Fin.sum_univ_three]
      simp [constErr3, equalWeights3]; ring
    have hr : ∀ r : Fin 3, pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 r.succ = ε / 3 :=
      fun r => by
        rw [(pooledScore_sectorScore3_eval (constErr3 ε) equalWeights3).2 r]
        unfold constErr3 equalWeights3
        fin_cases r <;> simp <;> ring
    have hmax : maxRivalScore4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) = ε / 3 := by
      unfold maxRivalScore4
      change max (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 (0 : Fin 3).succ)
        (max (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 (1 : Fin 3).succ)
          (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 (2 : Fin 3).succ)) = ε / 3
      rw [hr 0, hr 1, hr 2, max_self, max_self]
    have htm : topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) =
        1 - (4 / 3 : ℝ) * ε := by
      unfold topMargin4; rw [h0, hmax]; ring
    refine ⟨h0, hr, hmax, htm, ?_⟩
    rw [htm]
    constructor <;> intro h <;> linarith
  have hPartA :
      ((∀ {K n : ℕ} (M : Fin K → Matrix (Fin 4) (Fin n) ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ) (y : Fin 4),
          ((∑ k : Fin K, w k • M k) *ᵥ x) y = pooledScore (fun k => (M k) *ᵥ x) w y) ∧
        (∀ {K n : ℕ} (scores : Fin K → Fin 4 → ℝ) (w : Fin K → ℝ) (x : Fin n → ℝ),
          dotProduct x x = 1 →
          (∀ k : Fin K, (sectorReadoutOp scores x k) *ᵥ x = scores k) ∧
          ((∑ k : Fin K, w k • sectorReadoutOp scores x k) *ᵥ x) = pooledScore scores w)) ∧
      (∀ ε : ℝ,
        let s_eq := pooledScore (sectorScore3 (constErr3 ε)) equalWeights3
        s_eq 0 = 1 - ε ∧
        (∀ r : Fin 3, s_eq r.succ = ε / 3) ∧
        maxRivalScore4 s_eq = ε / 3 ∧
        topMargin4 s_eq = 1 - (4 / 3 : ℝ) * ε ∧
        (0 < topMargin4 s_eq ↔ ε < 3 / 4)) ∧
      (topMargin4 (pooledScore (sectorScore3 (constErr3 (3 / 4))) equalWeights3) = 0 ∧
       (∀ ε : ℝ, 3 / 4 < ε →
         topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3) < 0)) ∧
      (∀ ε : ℝ, 1 / 2 < ε → ε < 3 / 4 →
        (∀ k : Fin 3,
          sectorScore3 (constErr3 ε) k 0 < sectorScore3 (constErr3 ε) k k.succ ∧
          topMargin4 (sectorScore3 (constErr3 ε) k) = 1 - 2 * ε ∧
          topMargin4 (sectorScore3 (constErr3 ε) k) < 0) ∧
        (∀ r : Fin 3,
          pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 r.succ <
            pooledScore (sectorScore3 (constErr3 ε)) equalWeights3 0) ∧
        0 < topMargin4 (pooledScore (sectorScore3 (constErr3 ε)) equalWeights3)) ∧
      ((∀ k : Fin 3,
        sectorScore3 (constErr3 (3 / 5)) k 0 = 2 / 5 ∧
        sectorScore3 (constErr3 (3 / 5)) k k.succ = 3 / 5 ∧
        topMargin4 (sectorScore3 (constErr3 (3 / 5)) k) = -(1 / 5)) ∧
       pooledScore (sectorScore3 (constErr3 (3 / 5))) equalWeights3 0 = 2 / 5 ∧
       maxRivalScore4 (pooledScore (sectorScore3 (constErr3 (3 / 5))) equalWeights3) = 1 / 5 ∧
       topMargin4 (pooledScore (sectorScore3 (constErr3 (3 / 5))) equalWeights3) = 1 / 5) := by
    refine ⟨hOpBridge, hSymm, ⟨?_, fun ε hε => ?_⟩, fun ε hε1 hε2 => ?_, ⟨fun k => ?_, ?_, ?_, ?_⟩⟩
    · rw [(hSymm (3 / 4)).2.2.2.1]; norm_num
    · rw [(hSymm ε).2.2.2.1]; linarith
    · have hε_nn : 0 ≤ ε := by linarith
      refine ⟨fun k => ?_, fun r => ?_, (hSymm ε).2.2.2.2.mpr hε2⟩
      · have hs := sectorScore3_single_margin (constErr3 ε) k hε_nn
        have hs1 : sectorScore3 (constErr3 ε) k 0 = 1 - ε := hs.1
        have hs2 : sectorScore3 (constErr3 ε) k k.succ = ε := hs.2.1
        have hsm : topMargin4 (sectorScore3 (constErr3 ε) k) = 1 - 2 * ε := hs.2.2.2
        exact ⟨by rw [hs1, hs2]; linarith, hsm, by rw [hsm]; linarith⟩
      · rw [(hSymm ε).1, (hSymm ε).2.1 r]; linarith
    · have hs := sectorScore3_single_margin (constErr3 (3 / 5)) k (by simp [constErr3]; norm_num)
      have hs1 : sectorScore3 (constErr3 (3 / 5)) k 0 = 1 - 3 / 5 := hs.1
      have hs2 : sectorScore3 (constErr3 (3 / 5)) k k.succ = 3 / 5 := hs.2.1
      have hsm : topMargin4 (sectorScore3 (constErr3 (3 / 5)) k) = 1 - 2 * (3 / 5) := hs.2.2.2
      exact ⟨by rw [hs1]; norm_num, hs2, by rw [hsm]; norm_num⟩
    · rw [(hSymm (3 / 5)).1]; norm_num
    · rw [(hSymm (3 / 5)).2.2.1]; norm_num
    · rw [(hSymm (3 / 5)).2.2.2.1]; norm_num
  -- Proof of Part (b)
  have hPartB1 : ∀ (ε w : Fin 3 → ℝ),
      let s := pooledScore (sectorScore3 ε) w
      s 0 = ∑ j : Fin 3, w j * (1 - ε j) ∧
      (∀ k : Fin 3, s k.succ = w k * ε k) ∧
      (0 < topMargin4 s ↔ ∀ k : Fin 3, w k * ε k < ∑ j : Fin 3, w j * (1 - ε j)) ∧
      ((∑ j : Fin 3, w j) = 1 →
        s 0 = 1 - ∑ j : Fin 3, w j * ε j ∧
        (∀ k : Fin 3, 0 < ε k →
          ((1 - ∑ j : Fin 3, w j * ε j) / ε k ≤ w k ↔
            (1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) ≤ w k) ∧
          ((1 - ∑ j : Fin 3, w j * ε j) / ε k < w k ↔
            (1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) < w k) ∧
          ((1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) ≤ w k → topMargin4 s ≤ 0) ∧
          ((1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) < w k → topMargin4 s < 0))) := by
    intro ε w
    dsimp only
    obtain ⟨h0, hk⟩ := pooledScore_sectorScore3_eval ε w
    have hiff : 0 < topMargin4 (pooledScore (sectorScore3 ε) w) ↔
        ∀ k : Fin 3, w k * ε k < ∑ j : Fin 3, w j * (1 - ε j) := by
      rw [topMargin4_pos_iff, h0]
      constructor <;> intro h k
      · rw [← hk k]; exact h k
      · rw [hk k]; exact h k
    refine ⟨h0, hk, hiff, fun hsum => ?_⟩
    have h0_simp : pooledScore (sectorScore3 ε) w 0 = 1 - ∑ j : Fin 3, w j * ε j := by
      rw [h0]
      have hsplit : ∑ j : Fin 3, w j * (1 - ε j) =
          (∑ j : Fin 3, w j) - ∑ j : Fin 3, w j * ε j := by
        rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
      rw [hsplit, hsum]
    refine ⟨h0_simp, fun k hεk => ?_⟩
    have herase : (∑ j : Fin 3, w j * ε j) =
        w k * ε k + ∑ j ∈ Finset.univ.erase k, w j * ε j :=
      (Finset.add_sum_erase Finset.univ (fun j => w j * ε j) (Finset.mem_univ k)).symm
    have h2εk : 0 < 2 * ε k := by linarith
    have heq_le : (1 - ∑ j : Fin 3, w j * ε j) / ε k ≤ w k ↔
        (1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) ≤ w k := by
      rw [div_le_iff₀ hεk, div_le_iff₀ h2εk, herase]
      constructor <;> intro h <;> linarith
    have heq_lt : (1 - ∑ j : Fin 3, w j * ε j) / ε k < w k ↔
        (1 - ∑ j ∈ Finset.univ.erase k, w j * ε j) / (2 * ε k) < w k := by
      rw [div_lt_iff₀ hεk, div_lt_iff₀ h2εk, herase]
      constructor <;> intro h <;> linarith
    have hle_max : w k * ε k ≤ maxRivalScore4 (pooledScore (sectorScore3 ε) w) := by
      rw [← hk k]
      unfold maxRivalScore4
      fin_cases k
      · exact le_max_left _ _
      · exact le_trans (le_max_left _ _) (le_max_right _ _)
      · exact le_trans (le_max_right _ _) (le_max_right _ _)
    refine ⟨heq_le, heq_lt, fun hge => ?_, fun hgt => ?_⟩
    · have hmul : 1 - ∑ j : Fin 3, w j * ε j ≤ w k * ε k := (div_le_iff₀ hεk).mp (heq_le.mpr hge)
      unfold topMargin4; rw [h0_simp]; linarith
    · have hmul : 1 - ∑ j : Fin 3, w j * ε j < w k * ε k := (div_lt_iff₀ hεk).mp (heq_lt.mpr hgt)
      unfold topMargin4; rw [h0_simp]; linarith
  have hPartB_pow : ∀ (τ : Fin 3 → ℝ), 0 ≤ τ 1 → 0 ≤ τ 2 → τ 1 < τ 0 → τ 2 < τ 0 →
      (∀ p : ℕ, 0 < ∑ j : Fin 3, (τ j) ^ p ∧
        (∀ j : Fin 3, 0 ≤ powerWeights τ p j) ∧
        (∑ j : Fin 3, powerWeights τ p j) = 1) ∧
      Tendsto (fun p : ℕ => powerWeights τ p 0) atTop (nhds 1) ∧
      Tendsto (fun p : ℕ => powerWeights τ p 1) atTop (nhds 0) ∧
      Tendsto (fun p : ℕ => powerWeights τ p 2) atTop (nhds 0) ∧
      (∀ ε : Fin 3 → ℝ, 1 / 2 < ε 0 →
        Tendsto (fun p : ℕ => topMargin4 (pooledScore (sectorScore3 ε) (powerWeights τ p)))
          atTop (nhds (1 - 2 * ε 0)) ∧ 1 - 2 * ε 0 < 0) :=
    fun _ h1nn h2nn h1lt h2lt => powerWeights_parametric_collapse h1nn h2nn h1lt h2lt
  obtain ⟨hnn_eq3, hsum_eq3, hnn_agg3, hsum_agg3, hpow3_eq, hnn_pow3, hsum_pow3,
    _, _, hhetero_k0, heq3_0, heq3_M, heq3_T, hagg3_0, hagg3_M, hagg3_T,
    hpow3_0, hpow3_M, hpow3_T⟩ := hetero_3sector_eval
  obtain ⟨hp1_T, hp2_T, hp3_T, hw0_iff⟩ := hetero_3sector_turning_points
  have hhetero_k1 : topMargin4 (sectorScore3 heteroErr3 1) = -(1 / 5) := by
    have h := (sectorScore3_single_margin heteroErr3 1 (by simp [heteroErr3]; norm_num)).2.2.2
    rw [h]; simp [heteroErr3]; norm_num
  have hhetero_k2 : topMargin4 (sectorScore3 heteroErr3 2) = -(3 / 10) := by
    have h := (sectorScore3_single_margin heteroErr3 2 (by simp [heteroErr3]; norm_num)).2.2.2
    rw [h]; simp [heteroErr3]; norm_num
  have hhetero_all : ∀ k : Fin 3, topMargin4 (sectorScore3 heteroErr3 k) < 0 := fun k => by
    fin_cases k <;> simp [hhetero_k0, hhetero_k1, hhetero_k2]
  -- Proof of Part (c)
  have hPartC1_param : ∀ (ε : Fin 3 → ℝ) (τ : Fin 6 → ℝ) (τ_min : ℝ),
      (∀ k : Fin 3, τ_min ≤ τ (k.castAdd 3)) →
      (∀ k : Fin 3, τ (Fin.natAdd 3 k) < τ_min) →
      (∑ j : Fin 6, binaryGateIndicator τ τ_min j) = 3 ∧
      (∀ j : Fin 6, 0 ≤ binaryGateWeights τ τ_min j) ∧
      (∑ j : Fin 6, binaryGateWeights τ τ_min j) = 1 ∧
      binaryGateWeights τ τ_min = hybridWeights6 ∧
      pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min) =
        pooledScore (sectorScore3 ε) equalWeights3 ∧
      ((∀ k : Fin 3, ε k / 3 < 1 - (ε 0 + ε 1 + ε 2) / 3) →
        0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min))) ∧
      ((∀ k : Fin 3, 1 / 2 < ε k ∧ ε k < 3 / 4) →
        (∀ k : Fin 3, topMargin4 (sectorScore3 ε k) < 0) ∧
        0 < topMargin4 (pooledScore (sectorScoreByz6 ε) (binaryGateWeights τ τ_min))) :=
    fun ε τ τ_min hcoh hbyz => binaryGateWeights_parametric_byzantine_rescue ε τ τ_min hcoh hbyz
  have hPartC2 : ∀ (s : Fin 4 → ℝ), 0 < ∑ y : Fin 4, s y →
      let D := fourTargetDrive s
      let q := loheFourTargetCurve s
      0 < ‖D‖ ∧
      q 0 = unbiasedMidQuat4 ∧
      (∀ t : ℝ, ‖q t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
      (∀ i j : Fin 4, s i ≠ s j → ∀ t : ℝ, loheRHS (q t) (-D) ≠ 0 ∧ -(‖loheRHS (q t) (-D)‖ ^ 2) < 0) ∧
      ((∀ i j : Fin 4, s i = s j) → ∀ t : ℝ, q t = unbiasedMidQuat4 ∧ loheRHS (q t) (-D) = 0) ∧
      (∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (q τ) (qBasis y)) (s y - (∑ j : Fin 4, s j) / 4) 0) ∧
      HasDerivAt (fun τ => quatBondEnergy (q τ) (qBasis 0)) (-(s 0 - (∑ j : Fin 4, s j) / 4)) 0 ∧
      (∀ y : Fin 4, HasDerivAt (fun τ => inner ℝ (q τ) (qBasis 0) - inner ℝ (q τ) (qBasis y))
        (s 0 - s y) 0) ∧
      (∀ y : Fin 4, Tendsto (fun t => inner ℝ (q t) (qBasis y)) atTop (nhds (s y / ‖D‖))) ∧
      (∀ y : Fin 4, (s y / ‖D‖ < s 0 / ‖D‖ ↔ s y < s 0)) ∧
      ((∀ r : Fin 3, s r.succ / ‖D‖ < s 0 / ‖D‖) ↔ 0 < topMargin4 s) := by
    intro s hsum
    obtain ⟨hR, hq0, hnorm, hode, hlyap, hstrict, hequil⟩ := loheFourTargetCurve_ode_and_lyapunov hsum
    obtain ⟨hvel, hprobe, hmvel, hlim, hcmp, hdom⟩ := loheFourTargetCurve_vel_and_limits hsum
    exact ⟨hR, hq0, hnorm, hode, hlyap, hstrict, hequil, hvel, hprobe, hmvel, hlim, hcmp, hdom⟩
  exact ⟨hPartA,
    ⟨hPartB1, hPartB_pow,
      ⟨hhetero_all, hhetero_k0, hhetero_k1, hhetero_k2,
        hnn_eq3, hsum_eq3, hnn_agg3, hsum_agg3, hpow3_eq, hnn_pow3, hsum_pow3,
        heq3_0, heq3_M, heq3_T, hagg3_0, hagg3_M, hagg3_T, hpow3_0, hpow3_M, hpow3_T,
        hp1_T, hp2_T, hp3_T, hw0_iff⟩⟩,
    ⟨⟨hPartC1_param, byzantine_6sector_eval, byzantine_soft_tau_separation⟩,
      hPartC2, lohe_byzantine_five_regime_full4_instantiation⟩⟩

end RivalCancellationAndHybridPooling

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS — BOTH `.rooted`)
    ============================================================================ -/

def node_resting_ring_wta_fidelity_and_ratio_upset_elimination : NodeMeta :=
  { decl := ``resting_ring_wta_fidelity_and_ratio_upset_elimination,
    rung := 0, kind := .proven, root := .rooted,
    title := "RESTING-RING WINNER-TAKE-ALL FIDELITY, TIGHT FINITE-HORIZON UPSET THRESHOLD & EXPONENTIAL PRIOR-WINNER ERASURE VS. R_REST = 0 SCALE-INVARIANCE NON-ERASURE (LOHERHS ROOTING + flat-ambient bilinear motherEnergy representation; deterministic, no Rayleigh measure; abelian positive S^1 quarter-circle slice of S^3 subset H; rational proxy parameters motivated by d435/OldGap) - proves: (a) for all r1 > 0, r2 > 0, g2 < g1, T > 0, the initial-amplitude-parametrized trajectory twoOscAmpQuat r1 r2 g1 g2 on the positive abelian S^1 quarter-circle slice ((q tau).imJ = 0, (q tau).imK = 0, ||q tau|| = 1) starts at (r1/sqrt(r1^2+r2^2), r2/sqrt(r1^2+r2^2), 0, 0), satisfies the exact upstream ODE HasDerivAt q (loheRHS (q tau) (-diagDriveQuat ![g1, g2, 0, 0] (q tau))) tau with speed (g1-g2)*a1*a2, dissipates the flat-ambient bilinear identical-site non-unitary-diagonal twoOscMotherEnergy at exact rate -(g1-g2)^2*(q tau).re^2*(q tau).imI^2 = -||loheRHS||^2 < 0, and obeys the exact finite-horizon lead/upset equivalences (q T).imI^2 < (q T).re^2 iff r2/r1 < exp((g1-g2)*T) iff log(r2/r1) < (g1-g2)*T iff (1/T)*log(r2/r1) < g1-g2 (and reverse upset iff exp((g1-g2)*T) < r2/r1); for any radial resting ring [r_rest - delta, r_rest + delta] (0 < delta < r_rest, eta = delta/r_rest in (0, 1)) and T > 0, every pair (r1, r2) in the ring satisfies r2/r1 <= (1+eta)/(1-eta) and r1/r2 <= (1+eta)/(1-eta) and strictly leads with the true winner for all tau >= T in both orders (r1, r2) and (r2, r1) whenever g1 - g2 > ringUpsetThreshold eta T = (1/T)*log((1+eta)/(1-eta)) > 0 (exact infimum upset-free gap), with exact boundary sharpness ((q_bd T).re^2 < (q_bd T).imI^2 iff g1 - g2 < ringUpsetThreshold eta T) and exact boundary tie ((q_bd T).re^2 = (q_bd T).imI^2 at g1 = g2 + ringUpsetThreshold eta T) at (r_rest - delta, r_rest + delta), plus ringUpsetThreshold eta T -> 0 as eta -> 0+; explicit unbounded-ratio upset witness upsetR1 r2 (g1-g2) T = r2/(2*exp((g1-g2)*T)) in (0, r2/2) (half the tie amplitude) forces exact (q T).re^2 = 1/5 < 4/5 = (q T).imI^2 for any r2 > 0, g2 < g1, T > 0; instantiates rational proxy parameters motivated by d435/OldGap (eta = 1/5 ratio 3/2 > 6x lower threshold than 15-to-1; r_rest = 1/40, delta = 1/100 eta = 2/5 ratio 7/3 > 3x lower threshold) at separating drive (1/T, 0); and (b) for all r_rest > 0, lam > 0, r0 > 0, the external radial relaxation ODE restingGapRadius r_rest lam r0 t = r_rest + (r0 - r_rest)*exp(-lam*t) satisfies HasDerivAt r (-lam*(r t - r_rest)) t, stays strictly positive in [min r_rest r0, max r_rest r0] for t >= 0, has unique global fixed point r_rest with Tendsto to r_rest, satisfies earliest-entry necessity (delta < |r0 - r_rest| and t < gapClearTime -> delta < |r t - r_rest|), and for all lam > 0, 0 < delta < r_rest < r_win, r_bg0 > 0, T > 0, g1 - g2 > ringUpsetThreshold (delta/r_rest) T erases both r_win and r_bg0 into [r_rest - delta, r_rest + delta] permanently for all t >= max (gapClearTime r_rest lam r_win delta) (gapClearTime r_rest lam r_bg0 delta) (certifying upset-free S^1 subset S^3 loheRHS lead for all tau >= T in both orderings), whereas at r_rest = 0 projective scale invariance yields restingGapRadius 0 lam r2 t / restingGapRadius 0 lam r1 t = r2/r1, identical twoOscAmpQuat trajectories for all t, and persistent (q T).re^2 = 1/5, (q T).imI^2 = 4/5 on upsetR1 for every gap duration t",
    paper := "RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; TimeAsDepthAndAdaptiveSettling.lean; d435 Stage S4 M1" }

def node_cross_sector_covariance_rival_cancellation_and_hybrid_pooling : NodeMeta :=
  { decl := ``cross_sector_covariance_rival_cancellation_and_hybrid_pooling,
    rung := 0, kind := .proven, root := .rooted,
    title := "LINEAR-OPERATOR / SCORE-LEVEL CROSS-SECTOR RIVAL CANCELLATION, CONCENTRATION THRESHOLD & POWER INSTANCES, BINARY COHERENCE-GATED BYZANTINE EXCLUSION & FULL 4-TARGET DRIVE S^3 LOHERHS FLOW (LOHERHS ROOTING + flat-ambient bilinear motherEnergy representation; empirical sample-covariance estimation abstracted to exact linear-operator / outer-product readout sectorReadoutOp and Fin 4 score pooling; binaryGateWeights formalizes binary pass gate 1_{tau_k >= tau_min} with uniform survivor averaging; Parts (a)-(c1) are finite linear algebra and (c2)-(c3) steady-state limits preserve score order verbatim) - proves: (a) definitional linearity of *v ((sum_k w k * M k) *v x) y = pooledScore (fun k => M k *v x) w y and unit-query outer-product readout (sum_k w k * sectorReadoutOp scores x k) *v x = pooledScore scores w, plus symmetric equal pooling equalWeights3 on 3 decorrelated donors sectorScore3 yielding true 1-eps vs rival eps/3 and exact margin 1-(4/3)*eps (positive iff eps < 3/4, rescuing all eps in (1/2, 3/4) where all 3 donors fail; instantiated at eps = 3/5); (b) general 3-donor threshold, unit-sum implicit and w_k-isolated concentration ceiling (1 - sum_{j != k} w j * eps j)/(2 * eps k), parametric Fin 3 powerWeights simplex validity and asymptotic collapse (0 <= tau 1, 0 <= tau 2, tau 1 < tau 0, tau 2 < tau 0 implies powerWeights tau p 0 -> 1 and topMargin4 -> 1 - 2*eps 0 < 0 whenever 1/2 < eps 0), and simplex-verified instantiation on heteroErr3 = ![11/20, 3/5, 13/20]: symmetric family ![w0, (1-w0)/2, (1-w0)/2] (0 <= w0) succeeds iff w0 < 15/19 (aggWeights3 w0 = 9/10 gives -21/400), and on cohTau3 the continuous real-exponent crossing derived from w0 < 15/19 is p* = log_2(15/2) (~2.907) with Lean verifying discrete instances p = 1 (+11/80), p = 2 (+7/120), p = 3 (-1/200), p = 4 (-17/360) plus the asymptotic p -> infinity collapse law, vs equalWeights3 (+11/60); and (c) parametric binary-gate rescue on Fin 6 (positions 0..2 coherent with tau >= tau_min, positions 3..5 Byzantine with tau < tau_min: denominator = 3 > 0, full simplex, exact recovery of hybridWeights6 and reduction to equalWeights3, rescuing (1/2, 3/4)^3); on byzTau6 (tau_byz = 0, where p in {1, 2} already zeros adversaries with +11/80, +7/120 matching cohTau3, arithmetic; not kernel-stated for Fin 6), evaluates equalWeights6 (-47/120), aggWeights6 (-21/400), powerWeights byzTau6 4 (-17/360), and binaryGateWeights byzTau6 (1/4) (+11/60); for ![1, 1/2, 1/2, b, b, b] (b >= 0) on heteroErr3 with tau_min = 1/4, p = 2 rescues iff b^2 < 7/240, p = 1 rescues iff b < 11/120, and p = 0 and every p >= 3 fail for all b >= 0 (arithmetic; not kernel-stated), so binary gating beats every p in Nat strictly on b in (sqrt(7/240), 1/4) (~(0.171, 0.25)), and on byzTau6Soft (b = 1/5 in this window) Lean kernel-proves binaryGateWeights byzTau6Soft (1/4) = hybridWeights6 yields +11/60 > 0 while powerWeights byzTau6Soft p is simplex-valid for all p, yields -1/8 (p = 1) and -13/648 (p = 2), and has strictly negative topMargin4 < 0 for EVERY p in Nat; and exact constant-drive S^3 subset H Lohe ODE great-circle arc loheFourTargetCurve in span{unbiasedMidQuat4, D} under full 4-target quaternion drive D = fourTargetDrive s (0 < sum s y): unit norm, HasDerivAt q (loheRHS (q t) (-D)) t, global Lyapunov dissipation HasDerivAt (fun tau => quatBondEnergy (q tau) D) (-||loheRHS (q t) (-D)||^2) t with complete equilibrium dichotomy (strict < 0 whenever s i != s j; static q t = unbiasedMidQuat4 and loheRHS = 0 whenever forall i j, s i = s j), exact t = 0 velocities s y - (sum s)/4, initial probe energy rate -(s 0 - (sum s)/4), velocity margins s 0 - s y, and steady-state limits s y / ||D|| with dominance iff 0 < topMargin4 s; the general discriminator proved in (c2) for every s with 0 < sum s compares target vs rival (t = 0 margin s 0 - s y and steady-state order, equivalent to 0 < topMargin4 s; target-0 initial velocity +1/5, +77/400, +23/120 exceeds gated +3/20 and failing target-0 overlaps 9/sqrt(202), 177/sqrt(70846), 159/sqrt(56570) > 1/2, arithmetic, not kernel-stated, are NOT discriminators); on the 5 instances (s_pow4 is p = 4 on byzTau6, past p*), all 4 failing rules have negative true-vs-rival-1 margin (-1/10, -47/120, -21/400, -17/360) and rival 1 ending above target 0 (9/sqrt(202) < 11/sqrt(202), 24/sqrt(5930) < 71/sqrt(5930), 177/sqrt(70846) < 198/sqrt(70846), 159/sqrt(56570) < 176/sqrt(56570)) whereas binary gating has positive margins (+13/60, +1/5, +11/60) and target 0 ending above every rival (11/sqrt(1010), 12/sqrt(1010), 13/sqrt(1010) < 24/sqrt(1010)); the rival-vs-1/2 facts (1/2 = <unbiasedMidQuat4, qBasis y>, proved as the 4th conjunct of private lemma fourTargetDrive_basics [local name hmid_in], not exported as a separate headline (c2) conjunct) hold on these 5 instances: rival 1 rising (+3/10, +41/120, +49/200, +43/180) and ending > 1/2 is automatic for any strictly top-scoring rival when scores are non-negative, as here (4*max^2 >= sum s^2), while every rival falling (-1/15, -1/20, -1/30) and ending < 1/2 guarantees success (reached by balanced gating) but is NOT required for success (powerWeights cohTau3 1 and 2 succeed at +11/80, +7/120 while rival 1 still rises +1/40, +7/60 and ends > 1/2 at 22/sqrt(1886), 44/sqrt(4850), arithmetic; not kernel-stated)",
    paper := "RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean; d435 Stage S4 M3" }

end Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation
