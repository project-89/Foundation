/-
Rung 0 (substrate) — RESTING-RING WINNER-TAKE-ALL FIDELITY & RAYLEIGH UPSET ELIMINATION, AND
CROSS-SECTOR COVARIANCE RIVAL-OPERATOR CANCELLATION & SOFT-GATED HYBRID POOLING
(Wave 19 formalization motivated by the Stage S4 `d435` discoveries `M1` and `M3`).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted objects reached directly by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`resting_ring_wta_fidelity_and_rayleigh_upset_elimination`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (a1): exact global continuous-time
    `S³ ⊂ ℍ ≅ SU(2)` two-oscillator competition ODE
    `HasDerivAt (twoOscAmpQuat r1 r2 g1 g2) (loheRHS (twoOscAmpQuat r1 r2 g1 g2 τ) (-diagDriveQuat ![g1, g2, 0, 0] (twoOscAmpQuat r1 r2 g1 g2 τ))) τ`
    starting from `(r1 / √(r1² + r2²), r2 / √(r1² + r2²))`, coupled directly to
    `MotherPrimitive.motherEnergy` via `twoOscMotherEnergy`, and combined with Part (b)'s
    continuous resting-ring gap ODE `restingGapRadius` in Part (b2)).
  - Theorem 2 (`cross_sector_covariance_rival_cancellation_and_hybrid_pooling`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (c2)–(c3): exact global continuous-time
    `S³ ⊂ ℍ ≅ SU(2)` Lohe ODE `HasDerivAt q (loheRHS (q t) (-D)) t` built directly from the defined
    score functions `sectorScore3`, `sectorScoreByz6`, `pooledScore`, `equalWeights6`, `aggWeights6`,
    `powerWeights`, and `softGateWeights`, coupled directly to `MotherPrimitive.motherEnergy` via
    `quatBondEnergy`, comparing best single donor, Byzantine `EqualPooled`, aggressive concentration
    `aggWeights6`, exact `tau^4` `powerWeights`, and Soft-Gated Hybrid Pooling).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed:**
  `MotherPrimitive.motherEnergy` (flat-ambient bilinear `procrustesBondCoupling` polarization in
  `quatBondEnergy` and `twoOscMotherEnergy`), `BridgeLohe` (`loheRHS`, `loheRHS_eq_neg_tangentProj`),
  `SpineSU2` (`qI`), `ChiralStrategyAndGaugeComposition` (`procrustesBondCoupling`, `procrustesConn`,
  `colVec`, `embedRectToComplex`, `procrustes_gauge_transport_exact_optimality_and_noncommutativity`),
  and `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`).

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; both genuinely `.rooted` onto
`Foundation.Rung0.loheRHS` and coupled directly to `MotherPrimitive.motherEnergy`; zero `sorry`,
zero custom axioms, zero existential witness erasure):

1. **Resting-Ring Winner-Take-All Fidelity, Finite-Horizon Upset Characterization & Exponential
   Prior-Winner Erasure (`resting_ring_wta_fidelity_and_rayleigh_upset_elimination`,
   `.rooted` via `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`):**
   - **(a) Exact Finite-Horizon Initial-Ratio Upset Equivalence in Continuous-Time `S³ ⊂ ℍ` `loheRHS`:**
     - **(a1) Global ODE, `MotherPrimitive.motherEnergy` Dissipation & Exact Upset Equivalence:**
       Defines `twoOscAmpQuat r1 r2 g1 g2 τ` starting at
       `⟨r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0⟩` for arbitrary positive initial amplitudes
       `r1 > 0, r2 > 0`, proving unit norm `‖q τ‖ = 1` for all `τ : ℝ`, exact upstream ODE
       `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ`, exact speed
       `‖loheRHS ...‖ = (g1 - g2) * (q τ).re * (q τ).imI`, exact `MotherPrimitive.motherEnergy`
       (`twoOscMotherEnergy`) dissipation rate
       `-(g1 - g2)^2 * (q τ).re^2 * (q τ).imI^2 = -‖loheRHS ...‖^2 < 0` (`g2 < g1`), AND the
       exact finite-horizon victory/upset equivalences for EVERY `T > 0`:
       `(q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T) ↔
         Real.log (r2 / r1) < (g1 - g2) * T ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2`,
       and `(q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1`.
     - **(a2) Zero-Upset Resting-Ring Band Law & Vanishing Threshold Limit:**
       Whenever `0 < δ < r_rest` (`η = δ / r_rest ∈ (0, 1)`) and both `r1, r2 ∈ [r_rest - δ, r_rest + δ]`,
       both ordered ratios satisfy `r2 / r1 ≤ (r_rest + δ) / (r_rest - δ) = (1 + η) / (1 - η)` and
       `r1 / r2 ≤ (r_rest + δ) / (r_rest - δ)`. Hence for EVERY drive gap
       `g1 - g2 > ringUpsetThreshold η T := (1 / T) * Real.log ((1 + η) / (1 - η)) > 0`, EVERY
       pair `(r1, r2)` in the ring strictly converges to the true winner at horizon `T` and stays
       winning permanently for all `τ ≥ T` in both orders `(r1, r2)` and `(r2, r1)` (zero upsets!).
       Moreover, for every `T > 0`, `Tendsto (fun η => ringUpsetThreshold η T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0)`.
     - **(a3) Sharp `r_rest = 0` Singularity Converse (Explicit Witness `upsetR1`, ZERO `∃`):**
       Defines `upsetR1 r2 Δ T := r2 / (2 * Real.exp (Δ * T))` (`0 < upsetR1 < r2 / 2 < r2` for all
       `r2 > 0, g2 < g1, T > 0`), proving that for ANY arbitrarily large drive gap `Δ = g1 - g2 > 0`
       and ANY finite horizon `T > 0`, starting from `(upsetR1 r2 Δ T, r2)` yields exact
       `(q T).re ^ 2 = 1 / 5 < 4 / 5 = (q T).imI ^ 2` — the inferior runner-up strictly wins at `T`.
     - **(a4) Concrete `d435` vs. `d434` Dispersion Ratio Instantiation:**
       Proves exact threshold separations for BOTH the `η = 1/5` ring (`(1 + 1/5)/(1 - 1/5) = 3/2`,
       strictly `> 6×` lower gap threshold than `OldGap`'s `15`-to-`1` ratio:
       `6 * ringUpsetThreshold (1/5) T < (1 / T) * Real.log 15`) AND the `d435` `1σ` band
       `r_rest = 1/40, δ = 1/100` (`η = 2/5`, ratio `7/3`, strictly `> 3×` lower threshold:
       `3 * ringUpsetThreshold (2/5) T < (1 / T) * Real.log 15`), and exhibits the separating drive
       `(g1, g2) = (1 / T, 0)` where EVERY pair in either resting ring wins at horizon `T` while the
       `15`-to-`1` `OldGap` pair `(r_rest / 15, r_rest)` strictly loses (`(q T).re ^ 2 < (q T).imI ^ 2`).
   - **(b) Exact Continuous Resting-Ring Gap ODE & Exponential Prior-Winner Erasure:**
     - **(b1) Global Radial Relaxation Law:**
       Defines `restingGapRadius r_rest lam r0 t := r_rest + (r0 - r_rest) * Real.exp (-lam * t)`
       for `r_rest > 0, lam > 0, r0 > 0`, proving `restingGapRadius ... 0 = r0`, exact linear ODE
       `HasDerivAt (restingGapRadius r_rest lam r0) (-lam * (restingGapRadius r_rest lam r0 t - r_rest)) t`,
       strict positivity and `[min r_rest r0, max r_rest r0]` invariance for all `t ≥ 0` (never hits
       the `r = 0` phase singularity), unique global fixed point `r_rest`, global convergence
       `Tendsto ... atTop (nhds r_rest)`, and exact exponential residual decay
       `|restingGapRadius r_rest lam r0 t - r_rest| = |r0 - r_rest| * Real.exp (-lam * t)`.
     - **(b2) Closed-Form Prior-Winner Clearance Time `gapClearTime` Coupled Into Part (a) `loheRHS`:**
       Defines `gapClearTime r_rest lam r_win δ := max 0 (Real.log (|r_win - r_rest| / δ) / lam)`
       (ZERO `∃`), proving for EVERY prior winner `r_win > r_rest`, resting competitor `r_bg = r_rest`,
       ring half-width `0 < δ < r_rest`, decay rate `lam > 0`, horizon `T > 0`, and drive gap
       `g1 - g2 > ringUpsetThreshold (δ / r_rest) T`: `restingGapRadius r_rest lam r_rest t = r_rest`,
       `restingGapRadius r_rest lam r_win t - r_rest = (r_win - r_rest) * Real.exp (-lam * t) > 0`,
       and for ALL gap durations `t ≥ gapClearTime r_rest lam r_win δ`, `restingGapRadius r_rest lam r_win t`
       permanently resides in `[r_rest - δ, r_rest + δ]`, guaranteeing upset-free `S³ ⊂ ℍ` `loheRHS`
       winner-take-all victory for ALL `τ ≥ T` from BOTH `(r_bg_post, r_win_post)` (prior winner
       demoted to runner-up) AND `(r_win_post, r_bg_post)`.

2. **Cross-Sector Covariance Rival-Operator Cancellation, Over-Concentration Penalty & Soft-Gated
   Hybrid Byzantine Escape (`cross_sector_covariance_rival_cancellation_and_hybrid_pooling`,
   `.rooted` via `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`):**
   - **(a) Exact Rival-Operator Cancellation Under Cross-Sector Decorrelation (`K = 3` Super-Majority Error Rescue):**
     - Defines `sectorScore3 ε k : Fin 4 → ℝ` (`1 - ε k` on true target `0`, `ε k` on distinct wrong
       rival `k.succ`, `0` elsewhere), `pooledScore`, `maxRivalScore4`, and `topMargin4`.
     - Proves for symmetric error `ε` that equal pooling `equalWeights3 = ![1/3, 1/3, 1/3]` gives
       true score `1 - ε`, every wrong rival `ε / 3`, and exact margin `1 - (4/3) * ε`, with sharp
       threshold `0 < topMargin4 ↔ ε < 3 / 4` (`0` at `ε = 3/4`, `< 0` for `ε > 3/4`).
     - Proves **Super-Majority Error Rescue**: for EVERY `ε ∈ (1/2, 3/4)`, ALL THREE individual donors
       strictly fail (`topMargin4 = 1 - 2 * ε < 0` on `0/3` donors), yet equal pooling strictly
       succeeds (`topMargin4 = 1 - (4/3) * ε > 0`). Instantiated concretely at `ε = 3/5` (`60%`
       error: every donor `2/5 < 3/5`, margin `-1/5`; equal pooling `2/5 > 1/5`, margin `+1/5`).
   - **(b) Exact Weight-Concentration Threshold & Penalty on Heterogeneous Noisy Donors:**
     - Proves for EVERY `ε, w : Fin 3 → ℝ`: `0 < topMargin4 (pooledScore (sectorScore3 ε) w) ↔
       ∀ k : Fin 3, w k * ε k < ∑ j : Fin 3, w j * (1 - ε j)`, and for unit-sum weights
       `∑ j, w j = 1` with `0 < ε k`, proves the exact concentration ceiling
       `w k < (1 - ∑ j, w j * ε j) / ε k` (violating it makes `topMargin4 ≤ 0` and strictly exceeding
       it forces `topMargin4 < 0`).
     - On `heteroErr3 = ![11/20, 3/5, 13/20]` (`55% / 60% / 65%` errors, ALL `3` donors strictly
       failing with margins `-1/10, -1/5, -3/10 < 0`):
       - `equalWeights3 = ![1/3, 1/3, 1/3]` achieves true score `2/5`, max rival `13/60`, strict
         positive margin `+11/60 > 0`;
       - Aggressive concentration `aggWeights3 = ![9/10, 1/20, 1/20]` achieves true score `177/400`
         vs. rival `1` score `99/200`, strict negative margin `-21/400 < 0` (LOSES);
       - Exact `p = 4` power weighting `powerWeights ![1, 1/2, 1/2] 4 = ![8/9, 1/18, 1/18]` achieves
         true score `53/120` vs. rival `1` score `22/45`, strict negative margin `-17/360 < 0` (LOSES).
   - **(c) Exact Byzantine Converse (`Soft-Gated Hybrid > EqualPooled, Aggressive & tau^4`) Directly
     Rooted in `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`:**
     - Defines the `6`-donor mixed ensemble `sectorScoreByz6 heteroErr3` (`3` noisy decorrelated
       coherent donors + `3` colluding Byzantine adversaries pushing rival `1` with error `1` and
       coherence `0` in `byzTau6 = ![1, 1/2, 1/2, 0, 0, 0]`):
       - `equalWeights6 = ![1/6, ..., 1/6]` COLLAPSES: true `1/5`, rival `1` `71/120`, margin `-47/120 < 0`;
       - `aggWeights6 = ![9/10, 1/20, 1/20, 0, 0, 0]` STILL FAILS: true `177/400`, rival `1` `99/200`,
         margin `-21/400 < 0`;
       - `powerWeights byzTau6 4` (`= ![8/9, 1/18, 1/18, 0, 0, 0]`) STILL FAILS: true `53/120`,
         rival `1` `22/45`, margin `-17/360 < 0`;
       - `softGateWeights byzTau6 (1 / 4)` (`= hybridWeights6 = ![1/3, 1/3, 1/3, 0, 0, 0]`) UNIQUELY
         SUCCEEDS: true `2/5`, max rival `13/60`, margin `+11/60 > 0`.
     - **Direct `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy` ODE Coupling:**
       Constructs the five exact global `S³ ⊂ ℍ` Lohe curves `loheTwoTargetCurve (qBasis 1) (qBasis 2)
       (s 0) (maxRivalScore4 s)` directly from the score functions (`s_single`, `s_eq_byz`, `s_agg`,
       `s_pow4`, `s_hybrid`), proving exact `HasDerivAt ... (loheRHS ... (-twoTargetDrive ...)) t`
       for all `t : ℝ`, strictly negative initial true-target velocity (`-1/20, -47/240, -21/800,
       -17/720 < 0`), positive `quatBondEnergy` rate (`> 0`), and asymptotic limit `< 1 / √2`
       (`9/√202, 24/√5617, 59/√7837, 159/√56257`) for ALL FOUR failing rules, vs. strictly positive
       initial velocity (`+11/120 > 0`), strictly negative `quatBondEnergy` dissipation (`-11/120 < 0`),
       and asymptotic limit `24/√745 > 1 / √2` for Soft-Gated Hybrid Pooling!

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by the
  Stage S4 `d435` forensic discoveries (`M1` and `M3`). No formal equivalence between these Lean
  definitions and any Python script, simulator, or empirical trace is proved here.
- **Theorem 1 scope:**
  - Part (a) analyzes deterministic continuous-time two-oscillator competition on `S³ ⊂ ℍ` governed
    by `Foundation.Rung0.loheRHS` with constant diagonal drives `(g1, g2)` starting from arbitrary
    positive radial amplitudes `(r1, r2)` projected to `S³`. Multi-oscillator (`n > 2`) competition
    and explicit stochastic Rayleigh/Gaussian probability distributions are outside Part (a); the
    `r_rest = 0` vulnerability is formalized via the deterministic sharp converse witness `upsetR1`
    showing that arbitrarily large `Δ > 0` is defeated at any finite horizon `T > 0` when `r1`
    approaches `0⁺`.
  - Part (b) analyzes deterministic linear radial relaxation `dr/dt = -λ(r - r_rest)` (`r_rest > 0,
    λ > 0`) as external scalar amplitude dynamics separate from the unit-sphere `S³` `loheRHS` flow,
    and couples them explicitly by passing post-gap radii `restingGapRadius ... t` into Part (a)'s
    `S³` `loheRHS` competition. Nonlinear Stuart–Landau radial coupling and additive gap noise are
    outside Part (b).
- **Theorem 2 scope:**
  - Parts (a)–(b) analyze exact score-level pooling on `Fin 4` target space under exact cross-donor
    wrong-rival decorrelation (`sectorScore3`, where each donor `k` puts all error mass `ε k` on its
    own distinct rival `k.succ`). Partially overlapping wrong-rival distributions across coherent
    donors reduce cancellation proportionally and are outside Parts (a)–(b).
  - Part (c) analyzes a `6`-donor mixed ensemble (`3` noisy decorrelated coherent donors + `3`
    colluding Byzantine donors pushing rival `1` with error `1` and zero coherence `τ = 0`).
    Coherence-spoofing adversaries that evade the `τ ≥ τ_min` gate are outside Part (c). The `S³`
    `loheRHS` dynamics compare the pooled true score `s 0` against the top wrong-rival score
    `maxRivalScore4 s` on two orthogonal unit targets `(qBasis 1, qBasis 2)` starting from the
    unbiased midpoint `unbiasedMidQuat (qBasis 1) (qBasis 2)`.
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
`(g1, g2)` on `S³ ⊂ ℍ`, equal to `-(1/2) * (g1 * q.re^2 + g2 * q.imI^2)` identically. -/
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

private lemma norm_qBasis (i : Fin 4) : ‖qBasis i‖ = 1 := by
  have hsq : ‖qBasis i‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
    fin_cases i <;> simp [qBasis]
  nlinarith [norm_nonneg (qBasis i)]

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

end SharedHelpers

/-! ============================================================================
    SECTION 1 — THEOREM 1: RESTING-RING WINNER-TAKE-ALL FIDELITY, FINITE-HORIZON
    UPSET CHARACTERIZATION & EXPONENTIAL PRIOR-WINNER ERASURE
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

/-- Exact global continuous-time `S³ ⊂ ℍ ≅ SU(2)` two-oscillator competition trajectory
`⟨a1(τ), a2(τ), 0, 0⟩` starting at `(r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0)`. -/
noncomputable def twoOscAmpQuat (r1 r2 g1 g2 τ : ℝ) : ℍ :=
  ⟨twoOscAmp1 r1 r2 g1 g2 τ, twoOscAmp2 r1 r2 g1 g2 τ, 0, 0⟩

/-- Exact minimum drive gap `(1 / T) * log((1 + η) / (1 - η))` guaranteeing zero finite-horizon
upsets at horizon `T > 0` across every initial pair `(r1, r2)` inside a radial resting ring of
relative half-width `η = δ / r_rest ∈ (0, 1)`. -/
noncomputable def ringUpsetThreshold (η T : ℝ) : ℝ :=
  (1 / T) * Real.log ((1 + η) / (1 - η))

/-- Explicit `r_rest = 0` singularity upset witness `r1 = r2 / (2 * exp(Δ * T))` (`0 < r1 < r2 / 2`)
causing the inferior runner-up (`g2 < g1`) to strictly beat the true winner at horizon `T`
regardless of how large the drive gap `Δ = g1 - g2 > 0` is. -/
noncomputable def upsetR1 (r2 Δ T : ℝ) : ℝ :=
  r2 / (2 * Real.exp (Δ * T))

/-! ### Part (b) Definitions — Continuous Resting-Ring Gap ODE & Closed-Form Clearance Time -/

/-- Exact global solution `r(t) = r_rest + (r0 - r_rest) exp(-lam * t)` of the linear radial
resting-ring relaxation ODE `dr/dt = -lam * (r - r_rest)`. -/
noncomputable def restingGapRadius (r_rest lam r0 t : ℝ) : ℝ :=
  r_rest + (r0 - r_rest) * Real.exp (-lam * t)

/-- Explicit closed-form gap clearance time `max 0 (log(|r0 - r_rest| / δ) / lam)` after which
`restingGapRadius r_rest lam r0 t` enters and remains permanently inside `[r_rest - δ, r_rest + δ]`. -/
noncomputable def gapClearTime (r_rest lam r0 δ : ℝ) : ℝ :=
  max 0 (Real.log (|r0 - r_rest| / δ) / lam)

/-! ### Private Lemmas for Theorem 1 -/

private lemma twoOscAmpPartition_pos {r1 r2 : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) (g1 g2 τ : ℝ) :
    0 < twoOscAmpPartition r1 r2 g1 g2 τ := by
  unfold twoOscAmpPartition
  have h1 : 0 < r1 ^ 2 * Real.exp (2 * τ * g1) := mul_pos (sq_pos_of_pos hr1) (Real.exp_pos _)
  have h2 : 0 < r2 ^ 2 * Real.exp (2 * τ * g2) := mul_pos (sq_pos_of_pos hr2) (Real.exp_pos _)
  linarith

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

/-- **THEOREM 1 (RESTING-RING WINNER-TAKE-ALL FIDELITY, FINITE-HORIZON UPSET CHARACTERIZATION &
EXPONENTIAL PRIOR-WINNER ERASURE — ROOTED ONTO `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`).**
Formalizes the exact mathematical laws underlying Stage S4 `d435 M1` (Resting-Ring WTA eliminating
`OldGap`'s `r_rest = 0` lottery upsets):
1. **(a) Exact Finite-Horizon Initial-Ratio Upset Equivalence in Continuous-Time `S³ ⊂ ℍ` `loheRHS`:**
   - **(a1)** For ALL positive initial amplitudes `r1 > 0, r2 > 0`, ALL `g2 < g1`, and ALL finite
     horizons `T > 0`: `twoOscAmpQuat r1 r2 g1 g2` starts at
     `⟨r1 / √(r1² + r2²), r2 / √(r1² + r2²), 0, 0⟩`, stays on `‖q τ‖ = 1` for all `τ : ℝ`, solves
     `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ`, has speed
     `‖loheRHS ...‖ = (g1 - g2) * a1(τ) * a2(τ)`, dissipates `MotherPrimitive.motherEnergy`
     (`twoOscMotherEnergy`) at exact rate
     `-(g1 - g2)^2 * (q τ).re^2 * (q τ).imI^2 = -‖loheRHS ...‖^2 < 0`, AND satisfies the exact
     finite-horizon victory/upset equivalences:
     `(q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T) ↔
       Real.log (r2 / r1) < (g1 - g2) * T ↔ (1 / T) * Real.log (r2 / r1) < g1 - g2`,
     and `(q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1`.
   - **(a2)** For ANY resting ring `[r_rest - δ, r_rest + δ]` (`0 < δ < r_rest`, `η = δ / r_rest ∈ (0, 1)`)
     and ANY horizon `T > 0`: `0 < ringUpsetThreshold η T`, both `r2 / r1` and `r1 / r2` are bounded
     by `(r_rest + δ) / (r_rest - δ) = (1 + η) / (1 - η)`, so for EVERY drive gap
     `g1 - g2 > ringUpsetThreshold η T`, EVERY initial pair `(r1, r2)` in the ring strictly converges
     to the true winner at horizon `T` and permanently for all `τ ≥ T` in both orders `(r1, r2)` and
     `(r2, r1)` (zero upsets!), with `Tendsto (fun η => ringUpsetThreshold η T) (nhdsWithin 0 (Set.Ioi 0)) (nhds 0)`.
   - **(a3)** Sharp `r_rest = 0` singularity converse (explicit witness `upsetR1 r2 (g1 - g2) T`, ZERO `∃`):
     for EVERY `r2 > 0`, ANY arbitrarily large drive gap `g2 < g1`, and ANY finite horizon `T > 0`,
     `0 < upsetR1 < r2 / 2 < r2` and starting from `(upsetR1, r2)` yields exact
     `(q T).re ^ 2 = 1 / 5 < 4 / 5 = (q T).imI ^ 2` (inferior runner-up strictly wins at `T`).
   - **(a4)** Concrete `d435` vs. `d434` dispersion ratio instantiation: proves exact `> 6×` threshold
     separation for `η = 1/5` (ratio `3/2`, `6 * ringUpsetThreshold (1/5) T < (1/T) * log 15`) AND
     exact `> 3×` separation for `r_rest = 1/40, δ = 1/100` (`η = 2/5`, ratio `7/3`,
     `3 * ringUpsetThreshold (2/5) T < (1/T) * log 15`), with separating drive `(g1, g2) = (1/T, 0)`
     where EVERY pair in either resting ring wins at horizon `T` while the `OldGap` `15`-to-`1` pair
     `(r_rest / 15, r_rest)` strictly loses.
2. **(b) Exact Continuous Resting-Ring Gap ODE & Exponential Prior-Winner Erasure:**
   - **(b1)** For ALL `r_rest > 0, lam > 0, r0 > 0`: `restingGapRadius r_rest lam r0` starts at `r0`,
     solves `HasDerivAt ... (-lam * (r(t) - r_rest)) t` for all `t : ℝ`, stays strictly positive and
     bracketed in `[min r_rest r0, max r_rest r0]` for all `t ≥ 0` (never hits `r = 0`), has unique
     global fixed point `r_rest`, converges globally to `r_rest`, and obeys exact exponential decay
     `|r(t) - r_rest| = |r0 - r_rest| * exp(-lam * t)`.
   - **(b2)** For EVERY prior winner `r_win > r_rest`, ring half-width `0 < δ < r_rest`, decay rate
     `lam > 0`, horizon `T > 0`, and drive gap `g1 - g2 > ringUpsetThreshold (δ / r_rest) T`: the
     resting competitor stays fixed at `r_rest`, the prior-winner excess decays as
     `(r_win - r_rest) * exp(-lam * t) > 0`, and for ALL gap durations `t ≥ gapClearTime r_rest lam r_win δ`,
     `restingGapRadius r_rest lam r_win t ∈ [r_rest - δ, r_rest + δ]` permanently, plugging directly
     into Part (a)'s `S³ ⊂ ℍ` `loheRHS` competition to guarantee strict true-winner victory for all
     `τ ≥ T` from BOTH `(r_bg_post, r_win_post)` and `(r_win_post, r_bg_post)`. -/
theorem resting_ring_wta_fidelity_and_rayleigh_upset_elimination :
    -- (a) Exact Finite-Horizon Initial-Ratio Upset Equivalence in Continuous-Time S³ ⊂ ℍ loheRHS
    ((∀ (r1 r2 g1 g2 T : ℝ), 0 < r1 → 0 < r2 → g2 < g1 → 0 < T →
        let q := twoOscAmpQuat r1 r2 g1 g2
        q 0 = ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ ∧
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
     (∀ (r_rest T : ℝ), 0 < r_rest → 0 < T →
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
          r_rest - (1 / 5) * r_rest ≤ r1 → r1 ≤ r_rest + (1 / 5) * r_rest →
          r_rest - (1 / 5) * r_rest ≤ r2 → r2 ≤ r_rest + (1 / 5) * r_rest →
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
        (∀ r1 r2 : ℝ,
          (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r1 → r1 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
          (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r2 → r2 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
            (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
        (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).re ^ 2 <
          (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).imI ^ 2)) ∧
    -- (b) Exact Continuous Resting-Ring Gap ODE & Exponential Prior-Winner Erasure
    ((∀ (r_rest lam r0 : ℝ), 0 < r_rest → 0 < lam → 0 < r0 →
        let r := restingGapRadius r_rest lam r0
        r 0 = r0 ∧
        (∀ t : ℝ, HasDerivAt r (-lam * (r t - r_rest)) t) ∧
        (∀ t : ℝ, 0 ≤ t → min r_rest r0 ≤ r t ∧ r t ≤ max r_rest r0 ∧ 0 < r t) ∧
        ((∀ t : ℝ, r t = r0) ↔ r0 = r_rest) ∧
        Tendsto r atTop (nhds r_rest) ∧
        (∀ t : ℝ, |r t - r_rest| = |r0 - r_rest| * Real.exp (-lam * t))) ∧
     (∀ (r_rest lam r_win δ T g1 g2 : ℝ),
        0 < lam → r_rest < r_win → 0 < δ → δ < r_rest → 0 < T →
        ringUpsetThreshold (δ / r_rest) T < g1 - g2 →
        0 ≤ gapClearTime r_rest lam r_win δ ∧
        (∀ t : ℝ, restingGapRadius r_rest lam r_rest t = r_rest) ∧
        (∀ t : ℝ, restingGapRadius r_rest lam r_win t - r_rest =
            (r_win - r_rest) * Real.exp (-lam * t) ∧
          0 < restingGapRadius r_rest lam r_win t - r_rest) ∧
        (∀ t : ℝ, gapClearTime r_rest lam r_win δ ≤ t →
          r_rest - δ ≤ restingGapRadius r_rest lam r_win t ∧
          restingGapRadius r_rest lam r_win t ≤ r_rest + δ ∧
          (∀ τ : ℝ, T ≤ τ →
            (twoOscAmpQuat (restingGapRadius r_rest lam r_rest t)
              (restingGapRadius r_rest lam r_win t) g1 g2 τ).imI ^ 2 <
            (twoOscAmpQuat (restingGapRadius r_rest lam r_rest t)
              (restingGapRadius r_rest lam r_win t) g1 g2 τ).re ^ 2) ∧
          (∀ τ : ℝ, T ≤ τ →
            (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
              (restingGapRadius r_rest lam r_rest t) g1 g2 τ).imI ^ 2 <
            (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
              (restingGapRadius r_rest lam r_rest t) g1 g2 τ).re ^ 2)))) := by
  -- Proof of Part (a1)
  have hPartA1 : ∀ (r1 r2 g1 g2 T : ℝ), 0 < r1 → 0 < r2 → g2 < g1 → 0 < T →
      let q := twoOscAmpQuat r1 r2 g1 g2
      q 0 = ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ ∧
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
    refine ⟨h0, hnorm, hode, hrhs_pos, fun τ => ⟨henergy τ, ?_, ?_⟩,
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
    have h1m_pos : 0 < 1 - δ / r_rest := by linarith
    have hrat_eq : (r_rest + δ) / (r_rest - δ) = (1 + δ / r_rest) / (1 - δ / r_rest) := by
      field_simp [hr_pos.ne', hsub_pos.ne']
    have hrat_gt1 : 1 < (1 + δ / r_rest) / (1 - δ / r_rest) := by
      rw [one_lt_div h1m_pos]; linarith
    have hth_pos : 0 < ringUpsetThreshold (δ / r_rest) T := by
      unfold ringUpsetThreshold
      exact mul_pos (one_div_pos.mpr hT) (Real.log_pos hrat_gt1)
    refine ⟨hη_pos, hη_lt1, hrat_eq, hth_pos, ringUpsetThreshold_tendsto_zero, ?_⟩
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
  have hPartA4 : ∀ (r_rest T : ℝ), 0 < r_rest → 0 < T →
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
        r_rest - (1 / 5) * r_rest ≤ r1 → r1 ≤ r_rest + (1 / 5) * r_rest →
        r_rest - (1 / 5) * r_rest ≤ r2 → r2 ≤ r_rest + (1 / 5) * r_rest →
        (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
        (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
      (∀ r1 r2 : ℝ,
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r1 → r1 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r2 → r2 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
        (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2) ∧
      (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).re ^ 2 <
        (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).imI ^ 2 := by
    intro r_rest T hr_pos hT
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
    have hwin15 : ∀ r1 r2 : ℝ,
        r_rest - (1 / 5) * r_rest ≤ r1 → r1 ≤ r_rest + (1 / 5) * r_rest →
        r_rest - (1 / 5) * r_rest ≤ r2 → r2 ≤ r_rest + (1 / 5) * r_rest →
        (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
        (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2 := by
      intro r1 r2 h1l h1u h2l h2u
      have hband := (hPartA2 r_rest ((1 / 5) * r_rest) T (by positivity) (by linarith) hT).2.2.2.2.2
        r1 r2 (1 / T) 0 h1l h1u h2l h2u
      have hη : (1 / 5) * r_rest / r_rest = 1 / 5 := by field_simp [hr_pos.ne']
      exact (hband.2.2.2.2 (by rw [hη, sub_zero]; exact hth15_lt)).2 T le_rfl
    have hwin25 : ∀ r1 r2 : ℝ,
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r1 → r1 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (1 / 40 : ℝ) - (1 / 100 : ℝ) ≤ r2 → r2 ≤ (1 / 40 : ℝ) + (1 / 100 : ℝ) →
        (twoOscAmpQuat r1 r2 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r1 r2 (1 / T) 0 T).re ^ 2 ∧
        (twoOscAmpQuat r2 r1 (1 / T) 0 T).imI ^ 2 <
          (twoOscAmpQuat r2 r1 (1 / T) 0 T).re ^ 2 := by
      intro r1 r2 h1l h1u h2l h2u
      have hband := (hPartA2 (1 / 40) (1 / 100) T (by norm_num) (by norm_num) hT).2.2.2.2.2
        r1 r2 (1 / T) 0 h1l h1u h2l h2u
      have hη : (1 / 100 : ℝ) / (1 / 40 : ℝ) = 2 / 5 := by norm_num
      exact (hband.2.2.2.2 (by rw [hη, sub_zero]; exact hth25_lt)).2 T le_rfl
    have hlose15 : (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).re ^ 2 <
        (twoOscAmpQuat (r_rest / 15) r_rest (1 / T) 0 T).imI ^ 2 := by
      rw [(twoOscAmpQuat_win_iff (by positivity) hr_pos (1 / T) 0 T).2]
      have harg : (1 / T - 0) * T = 1 := by field_simp [hT.ne']; ring
      have hrat : r_rest / (r_rest / 15) = 15 := by field_simp [hr_pos.ne']
      rw [harg, hrat]
      exact he_lt15
    exact ⟨h15_eq, hth15, hsep6, by norm_num, by norm_num, hth25, hsep3,
      hth15_lt, hth25_lt, h1T_lt, hwin15, hwin25, hlose15⟩
  -- Proof of Part (b1)
  have hPartB1 : ∀ (r_rest lam r0 : ℝ), 0 < r_rest → 0 < lam → 0 < r0 →
      let r := restingGapRadius r_rest lam r0
      r 0 = r0 ∧
      (∀ t : ℝ, HasDerivAt r (-lam * (r t - r_rest)) t) ∧
      (∀ t : ℝ, 0 ≤ t → min r_rest r0 ≤ r t ∧ r t ≤ max r_rest r0 ∧ 0 < r t) ∧
      ((∀ t : ℝ, r t = r0) ↔ r0 = r_rest) ∧
      Tendsto r atTop (nhds r_rest) ∧
      (∀ t : ℝ, |r t - r_rest| = |r0 - r_rest| * Real.exp (-lam * t)) := by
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
    exact ⟨h0, hode, hinv, hfix, htend, habs⟩
  -- Proof of Part (b2)
  have hPartB2 : ∀ (r_rest lam r_win δ T g1 g2 : ℝ),
      0 < lam → r_rest < r_win → 0 < δ → δ < r_rest → 0 < T →
      ringUpsetThreshold (δ / r_rest) T < g1 - g2 →
      0 ≤ gapClearTime r_rest lam r_win δ ∧
      (∀ t : ℝ, restingGapRadius r_rest lam r_rest t = r_rest) ∧
      (∀ t : ℝ, restingGapRadius r_rest lam r_win t - r_rest =
          (r_win - r_rest) * Real.exp (-lam * t) ∧
        0 < restingGapRadius r_rest lam r_win t - r_rest) ∧
      (∀ t : ℝ, gapClearTime r_rest lam r_win δ ≤ t →
        r_rest - δ ≤ restingGapRadius r_rest lam r_win t ∧
        restingGapRadius r_rest lam r_win t ≤ r_rest + δ ∧
        (∀ τ : ℝ, T ≤ τ →
          (twoOscAmpQuat (restingGapRadius r_rest lam r_rest t)
            (restingGapRadius r_rest lam r_win t) g1 g2 τ).imI ^ 2 <
          (twoOscAmpQuat (restingGapRadius r_rest lam r_rest t)
            (restingGapRadius r_rest lam r_win t) g1 g2 τ).re ^ 2) ∧
        (∀ τ : ℝ, T ≤ τ →
          (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
            (restingGapRadius r_rest lam r_rest t) g1 g2 τ).imI ^ 2 <
          (twoOscAmpQuat (restingGapRadius r_rest lam r_win t)
            (restingGapRadius r_rest lam r_rest t) g1 g2 τ).re ^ 2)) := by
    intro r_rest lam r_win δ T g1 g2 hlam hwin hδ hδr hT hgap
    have hbg : ∀ t : ℝ, restingGapRadius r_rest lam r_rest t = r_rest := fun t => by
      unfold restingGapRadius; ring
    have hexcess : ∀ t : ℝ, restingGapRadius r_rest lam r_win t - r_rest =
        (r_win - r_rest) * Real.exp (-lam * t) ∧
        0 < restingGapRadius r_rest lam r_win t - r_rest := fun t => by
      have heq : restingGapRadius r_rest lam r_win t - r_rest =
          (r_win - r_rest) * Real.exp (-lam * t) := by
        unfold restingGapRadius; ring
      exact ⟨heq, by rw [heq]; exact mul_pos (by linarith) (Real.exp_pos _)⟩
    refine ⟨le_max_left _ _, hbg, hexcess, fun t ht => ?_⟩
    obtain ⟨hlo, hhi⟩ := restingGapRadius_clears_band hlam hδ ht
    have hbg_lo : r_rest - δ ≤ restingGapRadius r_rest lam r_rest t := by rw [hbg]; linarith
    have hbg_hi : restingGapRadius r_rest lam r_rest t ≤ r_rest + δ := by rw [hbg]; linarith
    have hband := (hPartA2 r_rest δ T hδ hδr hT).2.2.2.2.2
    have hwin := (hband (restingGapRadius r_rest lam r_rest t)
      (restingGapRadius r_rest lam r_win t) g1 g2 hbg_lo hbg_hi hlo hhi).2.2.2.2 hgap
    exact ⟨hlo, hhi, fun τ hτ => (hwin.2 τ hτ).1, fun τ hτ => (hwin.2 τ hτ).2⟩
  exact ⟨⟨hPartA1, hPartA2, hPartA3, hPartA4⟩, ⟨hPartB1, hPartB2⟩⟩

end RestingRingWTA

/-! ============================================================================
    SECTION 2 — THEOREM 2: CROSS-SECTOR COVARIANCE RIVAL-OPERATOR CANCELLATION,
    OVER-CONCENTRATION PENALTY & SOFT-GATED HYBRID BYZANTINE ESCAPE
    ============================================================================ -/

section RivalCancellationAndHybridPooling

/-! ### Part (a)–(c) Definitions — Decorrelated Multi-Sector Scores, Pooling Rules & Exact `S³` Lohe ODE -/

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

/-- Soft-gated hybrid 6-donor weights `![1/3, 1/3, 1/3, 0, 0, 0]` (zeroing Byzantine donors while
preserving balanced equal pooling across coherent donors). -/
noncomputable def hybridWeights6 : Fin 6 → ℝ :=
  ![1 / 3, 1 / 3, 1 / 3, 0, 0, 0]

/-- Coherence vector `![1, 1/2, 1/2]` on the 3 coherent donors. -/
noncomputable def cohTau3 : Fin 3 → ℝ :=
  ![1, 1 / 2, 1 / 2]

/-- Coherence vector `![1, 1/2, 1/2, 0, 0, 0]` on the 6-donor Byzantine mixed ensemble (`τ_byz = 0`). -/
noncomputable def byzTau6 : Fin 6 → ℝ :=
  ![1, 1 / 2, 1 / 2, 0, 0, 0]

/-- Normalized `τ^p` power-sharpened simplex weights `τ_k^p / ∑_j τ_j^p`. -/
noncomputable def powerWeights {K : ℕ} (τ : Fin K → ℝ) (p : ℕ) : Fin K → ℝ :=
  fun k => (τ k) ^ p / ∑ j : Fin K, (τ j) ^ p

/-- Binary soft-gate pass indicator `1` if `τ_min ≤ τ k`, else `0`. -/
noncomputable def softGateIndicator {K : ℕ} (τ : Fin K → ℝ) (τ_min : ℝ) (k : Fin K) : ℝ :=
  if τ_min ≤ τ k then 1 else 0

/-- Soft-gated balanced simplex weights: zero out donors with `τ k < τ_min` and distribute uniform
weight across surviving coherent donors. -/
noncomputable def softGateWeights {K : ℕ} (τ : Fin K → ℝ) (τ_min : ℝ) : Fin K → ℝ :=
  fun k => softGateIndicator τ τ_min k / ∑ j : Fin K, softGateIndicator τ τ_min j

/-- Denominator `((1 + c₀)/2) exp(R t) + ((1 - c₀)/2) exp(-R t)` of the exact constant-drive
`S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheDenom (c₀ R t : ℝ) : ℝ :=
  ((1 + c₀) / 2) * Real.exp (R * t) + ((1 - c₀) / 2) * Real.exp (-(R * t))

/-- Exact parallel-to-drive coordinate of the constant-drive `S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheUCoeff (c₀ R t : ℝ) : ℝ :=
  (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) / loheDenom c₀ R t

/-- Exact orthogonal-to-drive coordinate of the constant-drive `S³ ⊂ ℍ` Lohe integral curve. -/
noncomputable def loheVCoeff (c₀ s₀ R t : ℝ) : ℝ :=
  s₀ / loheDenom c₀ R t

/-- Exact global continuous-time `S³ ⊂ ℍ` solution of `q̇ = loheRHS q (-(R • u))` starting at
`c₀ • u + s₀ • v` (`‖u‖ = ‖v‖ = 1, ⟪u, v⟫ = 0, c₀^2 + s₀^2 = 1`). -/
noncomputable def constDriveLoheCurve (u v : ℍ) (c₀ s₀ R t : ℝ) : ℍ :=
  loheUCoeff c₀ R t • u + loheVCoeff c₀ s₀ R t • v

/-- Symmetric unbiased midpoint `(1/√2) q_true + (1/√2) q_wrong` on `S³ ⊂ ℍ`. -/
noncomputable def unbiasedMidQuat (q_true q_wrong : ℍ) : ℍ :=
  (1 / Real.sqrt 2) • q_true + (1 / Real.sqrt 2) • q_wrong

/-- Two-target linear superposition drive `w_true • q_true + w_wrong • q_wrong` on `ℍ`. -/
noncomputable def twoTargetDrive (q_true q_wrong : ℍ) (w_true w_wrong : ℝ) : ℍ :=
  w_true • q_true + w_wrong • q_wrong

/-- Exact global continuous-time `S³ ⊂ ℍ` Lohe ODE curve driven by
`twoTargetDrive q_true q_wrong w_true w_wrong` starting from `unbiasedMidQuat q_true q_wrong`. -/
noncomputable def loheTwoTargetCurve (q_true q_wrong : ℍ) (w_true w_wrong t : ℝ) : ℍ :=
  let R := Real.sqrt (w_true ^ 2 + w_wrong ^ 2)
  let u := (w_true / R) • q_true + (w_wrong / R) • q_wrong
  let v := (w_wrong / R) • q_true - (w_true / R) • q_wrong
  let c₀ := (w_true + w_wrong) / (Real.sqrt 2 * R)
  let s₀ := (w_wrong - w_true) / (Real.sqrt 2 * R)
  constDriveLoheCurve u v c₀ s₀ R t

/-! ### Private Lemmas for Theorem 2 -/

private lemma fin_sum_univ_six {α : Type*} [AddCommMonoid α] (f : Fin 6 → α) :
    ∑ i : Fin 6, f i = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 := by
  rw [Fin.sum_univ_succ, Fin.sum_univ_five]
  simp [add_assoc]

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

private lemma loheCoeff_sq_sum {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R t : ℝ) :
    (loheUCoeff c₀ R t) ^ 2 + (loheVCoeff c₀ s₀ R t) ^ 2 = 1 := by
  have hden_pos : 0 < loheDenom c₀ R t := loheDenom_pos (by nlinarith [sq_nonneg s₀]) R t
  have hden_ne : loheDenom c₀ R t ≠ 0 := hden_pos.ne'
  unfold loheUCoeff loheVCoeff
  rw [div_pow, div_pow, ← add_div, div_eq_one_iff_eq (pow_ne_zero 2 hden_ne)]
  unfold loheDenom
  have hexp : Real.exp (R * t) * Real.exp (-(R * t)) = 1 := by
    rw [← Real.exp_add]; simp
  rw [show s₀ ^ 2 = 1 - c₀ ^ 2 by linarith]
  linear_combination -(1 - c₀ ^ 2) * hexp

private lemma loheUCoeff_hasDerivAt {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R t : ℝ) :
    HasDerivAt (loheUCoeff c₀ R) (R * (loheVCoeff c₀ s₀ R t) ^ 2) t := by
  have hden_pos : 0 < loheDenom c₀ R t := loheDenom_pos (by nlinarith [sq_nonneg s₀]) R t
  have hden_ne : loheDenom c₀ R t ≠ 0 := hden_pos.ne'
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
  have hE : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
  unfold loheVCoeff loheDenom at *
  rw [Real.exp_neg] at hden_ne ⊢
  field_simp [hden_ne, hE]
  rw [show s₀ ^ 2 = 1 - c₀ ^ 2 by linarith]
  ring

private lemma loheVCoeff_hasDerivAt {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R t : ℝ) :
    HasDerivAt (loheVCoeff c₀ s₀ R) (-R * loheUCoeff c₀ R t * loheVCoeff c₀ s₀ R t) t := by
  have hden_pos : 0 < loheDenom c₀ R t := loheDenom_pos (by nlinarith [sq_nonneg s₀]) R t
  have hden_ne : loheDenom c₀ R t ≠ 0 := hden_pos.ne'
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
  have hdiv : HasDerivAt (loheVCoeff c₀ s₀ R)
      ((0 * loheDenom c₀ R t -
        s₀ * (((1 + c₀) / 2) * (Real.exp (R * t) * R) + ((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R)))) /
        (loheDenom c₀ R t) ^ 2) t := (hasDerivAt_const t s₀).div hden hden_ne
  convert hdiv using 1
  unfold loheUCoeff loheVCoeff loheDenom at *
  field_simp [hden_ne]
  ring

private lemma constDriveLoheCurve_properties {u v : ℍ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (huv : inner ℝ u v = 0) {c₀ s₀ : ℝ} (hcs : c₀ ^ 2 + s₀ ^ 2 = 1) (R : ℝ) :
    constDriveLoheCurve u v c₀ s₀ R 0 = c₀ • u + s₀ • v ∧
    (∀ t : ℝ, ‖constDriveLoheCurve u v c₀ s₀ R t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt (constDriveLoheCurve u v c₀ s₀ R)
      (loheRHS (constDriveLoheCurve u v c₀ s₀ R t) (-(R • u))) t) := by
  have huu : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hvv : inner ℝ v v = 1 := by rw [real_inner_self_eq_norm_sq, hv]; norm_num
  have hvu : inner ℝ v u = 0 := by rw [real_inner_comm, huv]
  have h0 : constDriveLoheCurve u v c₀ s₀ R 0 = c₀ • u + s₀ • v := by
    unfold constDriveLoheCurve loheUCoeff loheVCoeff loheDenom
    simp only [mul_zero, neg_zero, Real.exp_zero, mul_one]
    have h1 : (1 + c₀) / 2 + (1 - c₀) / 2 = 1 := by ring
    have h2 : (1 + c₀) / 2 - (1 - c₀) / 2 = c₀ := by ring
    rw [h1, h2, div_one, div_one]
  have hnorm : ∀ t : ℝ, ‖constDriveLoheCurve u v c₀ s₀ R t‖ = 1 := fun t => by
    have hsq : ‖constDriveLoheCurve u v c₀ s₀ R t‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      unfold constDriveLoheCurve
      rw [inner_add_left, inner_add_right, inner_add_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        huu, hvv, huv, hvu]
      have hc := loheCoeff_sq_sum hcs R t
      nlinarith
    nlinarith [norm_nonneg (constDriveLoheCurve u v c₀ s₀ R t)]
  have hderiv : ∀ t : ℝ, HasDerivAt (constDriveLoheCurve u v c₀ s₀ R)
      (loheRHS (constDriveLoheCurve u v c₀ s₀ R t) (-(R • u))) t := fun t => by
    have hd := ((loheUCoeff_hasDerivAt hcs R t).smul_const u).add
      ((loheVCoeff_hasDerivAt hcs R t).smul_const v)
    have hrhs : loheRHS (constDriveLoheCurve u v c₀ s₀ R t) (-(R • u)) =
        (R * (loheVCoeff c₀ s₀ R t) ^ 2) • u +
          (-R * loheUCoeff c₀ R t * loheVCoeff c₀ s₀ R t) • v := by
      rw [loheRHS_neg_drive (hnorm t)]
      set uc := loheUCoeff c₀ R t
      set vc := loheVCoeff c₀ s₀ R t
      have hiu : inner ℝ (R • u) (uc • u + vc • v) = R * uc := by
        rw [real_inner_smul_left, inner_add_right, real_inner_smul_right, real_inner_smul_right,
          huu, huv]
        ring
      change R • u - inner ℝ (R • u) (uc • u + vc • v) • (uc • u + vc • v) =
        (R * vc ^ 2) • u + (-R * uc * vc) • v
      rw [hiu, smul_add, smul_smul, smul_smul, sub_add_eq_sub_sub, ← sub_smul,
        sub_eq_add_neg, ← neg_smul]
      have hsq : 1 - uc ^ 2 = vc ^ 2 := by
        have h := loheCoeff_sq_sum hcs R t; linarith
      rw [show R - R * uc * uc = R * (1 - uc ^ 2) by ring, hsq,
        show -(R * uc * vc) = -R * uc * vc by ring]
    rw [hrhs]
    exact hd
  exact ⟨h0, hnorm, hderiv⟩

private lemma loheLimit_cmp_inv_sqrt2 {w_true w_wrong : ℝ} (hwt : 0 < w_true) (hww : 0 < w_wrong) :
    (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2) < 1 / Real.sqrt 2 ↔ w_true < w_wrong) ∧
    (1 / Real.sqrt 2 < w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2) ↔ w_wrong < w_true) := by
  set R := Real.sqrt (w_true ^ 2 + w_wrong ^ 2)
  have hR2 : R ^ 2 = w_true ^ 2 + w_wrong ^ 2 := Real.sq_sqrt (by positivity)
  have hRpos : 0 < R := Real.sqrt_pos.mpr (by positivity)
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h2pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  refine ⟨?_, ?_⟩
  · rw [div_lt_div_iff₀ hRpos h2pos, one_mul]
    have hsq_iff : w_true * Real.sqrt 2 < R ↔ (w_true * Real.sqrt 2) ^ 2 < R ^ 2 := by
      constructor <;> intro h <;> nlinarith [mul_pos hwt h2pos, hRpos]
    rw [hsq_iff, mul_pow, h2, hR2]
    constructor <;> intro h <;> nlinarith [hwt, hww]
  · rw [div_lt_div_iff₀ h2pos hRpos, one_mul]
    have hsq_iff : R < w_true * Real.sqrt 2 ↔ R ^ 2 < (w_true * Real.sqrt 2) ^ 2 := by
      constructor <;> intro h <;> nlinarith [mul_pos hwt h2pos, hRpos]
    rw [hsq_iff, mul_pow, h2, hR2]
    constructor <;> intro h <;> nlinarith [hwt, hww]

private lemma loheTwoTargetCurve_properties {q_true q_wrong : ℍ}
    (ht : ‖q_true‖ = 1) (hw : ‖q_wrong‖ = 1) (htw : inner ℝ q_true q_wrong = 0)
    {w_true w_wrong : ℝ} (hwt : 0 < w_true) (hww : 0 < w_wrong) :
    let q := loheTwoTargetCurve q_true q_wrong w_true w_wrong
    let D := twoTargetDrive q_true q_wrong w_true w_wrong
    q 0 = unbiasedMidQuat q_true q_wrong ∧
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    HasDerivAt (fun t => inner ℝ (q t) q_true) ((w_true - w_wrong) / 2) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q t) q_true) (-((w_true - w_wrong) / 2)) 0 ∧
    Tendsto (fun t => inner ℝ (q t) q_true) atTop
      (nhds (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2))) := by
  dsimp only
  set R := Real.sqrt (w_true ^ 2 + w_wrong ^ 2)
  have hR2 : R ^ 2 = w_true ^ 2 + w_wrong ^ 2 := Real.sq_sqrt (by positivity)
  have hRpos : 0 < R := Real.sqrt_pos.mpr (by positivity)
  have hRne : R ≠ 0 := hRpos.ne'
  set u := (w_true / R) • q_true + (w_wrong / R) • q_wrong
  set v := (w_wrong / R) • q_true - (w_true / R) • q_wrong
  set c₀ := (w_true + w_wrong) / (Real.sqrt 2 * R)
  set s₀ := (w_wrong - w_true) / (Real.sqrt 2 * R)
  have htt : inner ℝ q_true q_true = 1 := by rw [real_inner_self_eq_norm_sq, ht]; norm_num
  have hww_in : inner ℝ q_wrong q_wrong = 1 := by rw [real_inner_self_eq_norm_sq, hw]; norm_num
  have hwt_in : inner ℝ q_wrong q_true = 0 := by rw [real_inner_comm, htw]
  have hu : ‖u‖ = 1 := by
    have hsq : ‖u‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [u, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        htt, hww_in, htw, hwt_in]
      field_simp [hRne]; nlinarith [hR2]
    nlinarith [norm_nonneg u]
  have hv : ‖v‖ = 1 := by
    have hsq : ‖v‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [v, inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
        htt, hww_in, htw, hwt_in]
      field_simp [hRne]; nlinarith [hR2]
    nlinarith [norm_nonneg v]
  have huv : inner ℝ u v = 0 := by
    simp only [u, v, inner_add_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
      htt, hww_in, htw, hwt_in]
    ring
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h2pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have h2ne : Real.sqrt 2 ≠ 0 := h2pos.ne'
  have hcs : c₀ ^ 2 + s₀ ^ 2 = 1 := by
    simp only [c₀, s₀]
    field_simp [h2ne, hRne]
    nlinarith [hR2, h2]
  have hRu : R • u = twoTargetDrive q_true q_wrong w_true w_wrong := by
    simp only [u, twoTargetDrive, smul_add, smul_smul]
    rw [mul_div_cancel₀ _ hRne, mul_div_cancel₀ _ hRne]
  have hbase := constDriveLoheCurve_properties hu hv huv hcs R
  have hq0 : loheTwoTargetCurve q_true q_wrong w_true w_wrong 0 = unbiasedMidQuat q_true q_wrong := by
    change constDriveLoheCurve u v c₀ s₀ R 0 = unbiasedMidQuat q_true q_wrong
    rw [hbase.1]
    simp only [u, v, c₀, s₀, unbiasedMidQuat, smul_add, smul_sub, smul_smul]
    have hc1 : (w_true + w_wrong) / (Real.sqrt 2 * R) * (w_true / R) +
        (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_wrong / R) = 1 / Real.sqrt 2 := by
      field_simp [h2ne, hRne]; nlinarith [hR2]
    have hc2 : (w_true + w_wrong) / (Real.sqrt 2 * R) * (w_wrong / R) -
        (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_true / R) = 1 / Real.sqrt 2 := by
      field_simp [h2ne, hRne]; nlinarith [hR2]
    rw [show ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_true / R)) • q_true +
          ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_wrong / R)) • q_wrong +
          (((w_wrong - w_true) / (Real.sqrt 2 * R) * (w_wrong / R)) • q_true -
            ((w_wrong - w_true) / (Real.sqrt 2 * R) * (w_true / R)) • q_wrong) =
        ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_true / R) +
          (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_wrong / R)) • q_true +
        ((w_true + w_wrong) / (Real.sqrt 2 * R) * (w_wrong / R) -
          (w_wrong - w_true) / (Real.sqrt 2 * R) * (w_true / R)) • q_wrong by module]
    rw [hc1, hc2]
  have hode : ∀ t : ℝ, HasDerivAt (loheTwoTargetCurve q_true q_wrong w_true w_wrong)
      (loheRHS (loheTwoTargetCurve q_true q_wrong w_true w_wrong t)
        (-twoTargetDrive q_true q_wrong w_true w_wrong)) t := fun t => by
    rw [← hRu]; exact hbase.2.2 t
  have hvel0 : HasDerivAt (fun t => inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true)
      ((w_true - w_wrong) / 2) 0 := by
    have hd := (hode 0).inner ℝ (hasDerivAt_const (0 : ℝ) q_true)
    simp only [inner_zero_right] at hd
    convert hd using 1
    rw [zero_add, hq0, loheRHS_neg_drive (by rw [← hq0]; exact hbase.2.1 0)]
    simp only [twoTargetDrive, unbiasedMidQuat, inner_sub_left, inner_add_left, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, htt, hww_in, htw, hwt_in]
    field_simp [h2ne]; nlinarith [h2]
  have henergy0 : HasDerivAt (fun t => quatBondEnergy (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true)
      (-((w_true - w_wrong) / 2)) 0 := by
    have hfun : (fun t => quatBondEnergy (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true) =
        fun t => -inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true :=
      funext fun t => quatBondEnergy_eq_neg_inner _ _
    rw [hfun]; exact hvel0.neg
  have hlim : Tendsto (fun t => inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true)
      atTop (nhds (w_true / R)) := by
    have hin_eq : ∀ t : ℝ, inner ℝ (loheTwoTargetCurve q_true q_wrong w_true w_wrong t) q_true =
        loheUCoeff c₀ R t * (w_true / R) + loheVCoeff c₀ s₀ R t * (w_wrong / R) := fun t => by
      change inner ℝ (loheUCoeff c₀ R t • u + loheVCoeff c₀ s₀ R t • v) q_true = _
      simp only [u, v, inner_add_left, inner_sub_left, real_inner_smul_left, htt, hwt_in]
      ring
    simp_rw [hin_eq]
    have hc_pos : 0 < (1 + c₀) / 2 := by
      have hc0_pos : 0 < c₀ := div_pos (by linarith) (mul_pos h2pos hRpos)
      linarith
    have hexp_neg : Tendsto (fun t : ℝ => Real.exp (-(R * t))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (Filter.tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop hRpos))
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
    have hv_rew : loheVCoeff c₀ s₀ R = fun t : ℝ =>
        (s₀ * Real.exp (-(R * t))) /
        ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := funext fun t => by
      unfold loheVCoeff loheDenom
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
    have hv_lim : Tendsto (loheVCoeff c₀ s₀ R) atTop (nhds 0) := by
      rw [hv_rew]
      simpa [Pi.div_def] using ((hexp_neg.const_mul s₀).div hden_lim hc_pos.ne')
    simpa using (hu_lim.mul_const (w_true / R)).add (hv_lim.mul_const (w_wrong / R))
  exact ⟨hq0, hbase.2.1, hode, hvel0, henergy0, hlim⟩

private lemma hetero_3sector_eval :
    let s_single := sectorScore3 heteroErr3 0
    let s_eq3 := pooledScore (sectorScore3 heteroErr3) equalWeights3
    let s_agg3 := pooledScore (sectorScore3 heteroErr3) aggWeights3
    let s_pow3 := pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)
    (∑ j : Fin 3, equalWeights3 j) = 1 ∧
    (∑ j : Fin 3, aggWeights3 j) = 1 ∧
    powerWeights cohTau3 4 = ![8 / 9, 1 / 18, 1 / 18] ∧
    (∑ j : Fin 3, powerWeights cohTau3 4 j) = 1 ∧
    s_single 0 = 9 / 20 ∧ maxRivalScore4 s_single = 11 / 20 ∧ topMargin4 s_single = -(1 / 10) ∧
    s_eq3 0 = 2 / 5 ∧ maxRivalScore4 s_eq3 = 13 / 60 ∧ topMargin4 s_eq3 = 11 / 60 ∧
    s_agg3 0 = 177 / 400 ∧ maxRivalScore4 s_agg3 = 99 / 200 ∧ topMargin4 s_agg3 = -(21 / 400) ∧
    s_pow3 0 = 53 / 120 ∧ maxRivalScore4 s_pow3 = 22 / 45 ∧ topMargin4 s_pow3 = -(17 / 360) := by
  dsimp only
  have hsum_eq3 : (∑ j : Fin 3, equalWeights3 j) = 1 := by
    rw [Fin.sum_univ_three]; simp [equalWeights3]; norm_num
  have hsum_agg3 : (∑ j : Fin 3, aggWeights3 j) = 1 := by
    rw [Fin.sum_univ_three]; simp [aggWeights3]; norm_num
  have hpow3_eq : powerWeights cohTau3 4 = ![8 / 9, 1 / 18, 1 / 18] := by
    funext k
    unfold powerWeights cohTau3
    rw [Fin.sum_univ_three]
    fin_cases k <;> simp <;> norm_num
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
  exact ⟨hsum_eq3, hsum_agg3, hpow3_eq, hsum_pow3, hsing0, hsingM, hsingT,
    heq3_0, heq3_M, heq3_T, hagg3_0, hagg3_M, hagg3_T, hpow3_0, hpow3_M, hpow3_T⟩

private lemma byzantine_6sector_eval :
    let s_eq_byz := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6
    let s_agg_byz := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6
    let s_pow_byz := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)
    let s_hyb_byz := pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4))
    (∑ j : Fin 6, equalWeights6 j) = 1 ∧
    (∑ j : Fin 6, aggWeights6 j) = 1 ∧
    powerWeights byzTau6 4 = ![8 / 9, 1 / 18, 1 / 18, 0, 0, 0] ∧
    (∑ j : Fin 6, powerWeights byzTau6 4 j) = 1 ∧
    softGateWeights byzTau6 (1 / 4) = hybridWeights6 ∧
    (∑ j : Fin 6, softGateWeights byzTau6 (1 / 4) j) = 1 ∧
    s_eq_byz 0 = 1 / 5 ∧ maxRivalScore4 s_eq_byz = 71 / 120 ∧ topMargin4 s_eq_byz = -(47 / 120) ∧
    s_agg_byz 0 = 177 / 400 ∧ maxRivalScore4 s_agg_byz = 99 / 200 ∧ topMargin4 s_agg_byz = -(21 / 400) ∧
    s_pow_byz 0 = 53 / 120 ∧ maxRivalScore4 s_pow_byz = 22 / 45 ∧ topMargin4 s_pow_byz = -(17 / 360) ∧
    s_hyb_byz 0 = 2 / 5 ∧ maxRivalScore4 s_hyb_byz = 13 / 60 ∧ topMargin4 s_hyb_byz = 11 / 60 := by
  dsimp only
  obtain ⟨_, _, hpow3_eq, _, _, _, _, heq3_0, heq3_M, heq3_T,
    hagg3_0, hagg3_M, hagg3_T, hpow3_0, hpow3_M, hpow3_T⟩ := hetero_3sector_eval
  have hsum_eq6 : (∑ j : Fin 6, equalWeights6 j) = 1 := by
    rw [fin_sum_univ_six]; simp [equalWeights6]; norm_num
  have hsum_agg6 : (∑ j : Fin 6, aggWeights6 j) = 1 := by
    rw [fin_sum_univ_six]; simp [aggWeights6]; norm_num
  have hpow6_eq : powerWeights byzTau6 4 = ![8 / 9, 1 / 18, 1 / 18, 0, 0, 0] := by
    funext k
    unfold powerWeights byzTau6
    rw [fin_sum_univ_six]
    fin_cases k <;> simp <;> norm_num
  have hsum_pow6 : (∑ j : Fin 6, powerWeights byzTau6 4 j) = 1 := by
    rw [hpow6_eq, fin_sum_univ_six]; simp; norm_num
  have hhyb6_eq : softGateWeights byzTau6 (1 / 4) = hybridWeights6 := by
    funext k
    unfold softGateWeights softGateIndicator byzTau6 hybridWeights6
    rw [fin_sum_univ_six]
    fin_cases k <;> simp <;> norm_num
  have hsum_hyb6 : (∑ j : Fin 6, softGateWeights byzTau6 (1 / 4) j) = 1 := by
    rw [hhyb6_eq, fin_sum_univ_six]; simp [hybridWeights6]; norm_num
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
  have hhyb6_score : pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4)) =
      pooledScore (sectorScore3 heteroErr3) equalWeights3 := by
    funext y
    rw [hhyb6_eq]
    unfold pooledScore hybridWeights6 equalWeights3
    rw [fin_sum_univ_six, Fin.sum_univ_three]
    simp [sectorScoreByz6]
  exact ⟨hsum_eq6, hsum_agg6, hpow6_eq, hsum_pow6, hhyb6_eq, hsum_hyb6,
    heq6_0, heq6_M, heq6_T,
    by rw [hagg6_eq]; exact hagg3_0, by rw [hagg6_eq]; exact hagg3_M, by rw [hagg6_eq]; exact hagg3_T,
    by rw [hpow6_score]; exact hpow3_0, by rw [hpow6_score]; exact hpow3_M, by rw [hpow6_score]; exact hpow3_T,
    by rw [hhyb6_score]; exact heq3_0, by rw [hhyb6_score]; exact heq3_M, by rw [hhyb6_score]; exact heq3_T⟩

private lemma lohe_byzantine_five_regime_instantiation :
    let s_single := sectorScore3 heteroErr3 0
    let s_eq_byz := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6
    let s_agg := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6
    let s_pow4 := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)
    let s_hybrid := pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4))
    let q_single := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_single 0) (maxRivalScore4 s_single)
    let D_single := twoTargetDrive (qBasis 1) (qBasis 2) (s_single 0) (maxRivalScore4 s_single)
    let q_eq_byz := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_eq_byz 0) (maxRivalScore4 s_eq_byz)
    let D_eq_byz := twoTargetDrive (qBasis 1) (qBasis 2) (s_eq_byz 0) (maxRivalScore4 s_eq_byz)
    let q_agg := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_agg 0) (maxRivalScore4 s_agg)
    let D_agg := twoTargetDrive (qBasis 1) (qBasis 2) (s_agg 0) (maxRivalScore4 s_agg)
    let q_pow4 := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_pow4 0) (maxRivalScore4 s_pow4)
    let D_pow4 := twoTargetDrive (qBasis 1) (qBasis 2) (s_pow4 0) (maxRivalScore4 s_pow4)
    let q_hybrid := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_hybrid 0) (maxRivalScore4 s_hybrid)
    let D_hybrid := twoTargetDrive (qBasis 1) (qBasis 2) (s_hybrid 0) (maxRivalScore4 s_hybrid)
    -- 1. Best single donor: negative velocity -1/20, rising energy +1/20, limit 9/√202 < 1/√2
    (∀ t : ℝ, HasDerivAt q_single (loheRHS (q_single t) (-D_single)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_single t) (qBasis 1)) (-(1 / 20 : ℝ)) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_single t) (qBasis 1)) (1 / 20 : ℝ) 0 ∧
    Tendsto (fun t => inner ℝ (q_single t) (qBasis 1)) atTop (nhds (9 / Real.sqrt 202)) ∧
    9 / Real.sqrt 202 < 1 / Real.sqrt 2 ∧
    -- 2. Byzantine EqualPooled: negative velocity -47/240, rising energy +47/240, limit 24/√5617 < 1/√2
    (∀ t : ℝ, HasDerivAt q_eq_byz (loheRHS (q_eq_byz t) (-D_eq_byz)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_eq_byz t) (qBasis 1)) (-(47 / 240 : ℝ)) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_eq_byz t) (qBasis 1)) (47 / 240 : ℝ) 0 ∧
    Tendsto (fun t => inner ℝ (q_eq_byz t) (qBasis 1)) atTop (nhds (24 / Real.sqrt 5617)) ∧
    24 / Real.sqrt 5617 < 1 / Real.sqrt 2 ∧
    -- 3. Aggressive concentration aggWeights6: negative velocity -21/800, rising energy +21/800, limit 59/√7837 < 1/√2
    (∀ t : ℝ, HasDerivAt q_agg (loheRHS (q_agg t) (-D_agg)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_agg t) (qBasis 1)) (-(21 / 800 : ℝ)) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_agg t) (qBasis 1)) (21 / 800 : ℝ) 0 ∧
    Tendsto (fun t => inner ℝ (q_agg t) (qBasis 1)) atTop (nhds (59 / Real.sqrt 7837)) ∧
    59 / Real.sqrt 7837 < 1 / Real.sqrt 2 ∧
    -- 4. Exact tau^4 powerWeights: negative velocity -17/720, rising energy +17/720, limit 159/√56257 < 1/√2
    (∀ t : ℝ, HasDerivAt q_pow4 (loheRHS (q_pow4 t) (-D_pow4)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_pow4 t) (qBasis 1)) (-(17 / 720 : ℝ)) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_pow4 t) (qBasis 1)) (17 / 720 : ℝ) 0 ∧
    Tendsto (fun t => inner ℝ (q_pow4 t) (qBasis 1)) atTop (nhds (159 / Real.sqrt 56257)) ∧
    159 / Real.sqrt 56257 < 1 / Real.sqrt 2 ∧
    -- 5. Soft-Gated Hybrid Pooling: positive velocity +11/120, dissipating energy -11/120, limit 24/√745 > 1/√2
    (∀ t : ℝ, HasDerivAt q_hybrid (loheRHS (q_hybrid t) (-D_hybrid)) t) ∧
    HasDerivAt (fun t => inner ℝ (q_hybrid t) (qBasis 1)) (11 / 120 : ℝ) 0 ∧
    HasDerivAt (fun t => quatBondEnergy (q_hybrid t) (qBasis 1)) (-(11 / 120 : ℝ)) 0 ∧
    Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 1)) atTop (nhds (24 / Real.sqrt 745)) ∧
    1 / Real.sqrt 2 < 24 / Real.sqrt 745 := by
  dsimp only
  have hqb1 : ‖qBasis 1‖ = 1 := norm_qBasis 1
  have hqb2 : ‖qBasis 2‖ = 1 := norm_qBasis 2
  have hqb12 : inner ℝ (qBasis 1) (qBasis 2) = 0 := by simpa using inner_qBasis 1 2
  obtain ⟨_, _, _, _, hs0, hsM, _, _, _, _, _, _, _, _, _, _⟩ := hetero_3sector_eval
  obtain ⟨_, _, _, _, _, _, heq0, heqM, _, hagg0, haggM, _, hpow0, hpowM, _, hhyb0, hhybM, _⟩ :=
    byzantine_6sector_eval
  have hL_s := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := sectorScore3 heteroErr3 0 0) (w_wrong := maxRivalScore4 (sectorScore3 heteroErr3 0))
    (by rw [hs0]; norm_num) (by rw [hsM]; norm_num)
  have hL_eq := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 0)
    (w_wrong := maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6))
    (by rw [heq0]; norm_num) (by rw [heqM]; norm_num)
  have hL_agg := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 0)
    (w_wrong := maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6))
    (by rw [hagg0]; norm_num) (by rw [haggM]; norm_num)
  have hL_pow := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) 0)
    (w_wrong := maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)))
    (by rw [hpow0]; norm_num) (by rw [hpowM]; norm_num)
  have hL_hyb := loheTwoTargetCurve_properties hqb1 hqb2 hqb12
    (w_true := pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4)) 0)
    (w_wrong := maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4))))
    (by rw [hhyb0]; norm_num) (by rw [hhybM]; norm_num)
  -- Helper to simplify exact rational limits
  have hlim_s : (sectorScore3 heteroErr3 0 0) /
      Real.sqrt ((sectorScore3 heteroErr3 0 0) ^ 2 +
        (maxRivalScore4 (sectorScore3 heteroErr3 0)) ^ 2) = 9 / Real.sqrt 202 := by
    rw [hs0, hsM, show (9 / 20 : ℝ) ^ 2 + (11 / 20) ^ 2 = 202 / 400 by norm_num,
      Real.sqrt_div (by norm_num), show Real.sqrt 400 = 20 by
        rw [show (400 : ℝ) = 20 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have hsq : Real.sqrt 202 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsq]
  have hlim_eq : (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 0) /
      Real.sqrt ((pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 0) ^ 2 +
        (maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6)) ^ 2) =
      24 / Real.sqrt 5617 := by
    rw [heq0, heqM, show (1 / 5 : ℝ) ^ 2 + (71 / 120) ^ 2 = 5617 / 14400 by norm_num,
      Real.sqrt_div (by norm_num), show Real.sqrt 14400 = 120 by
        rw [show (14400 : ℝ) = 120 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have hsq : Real.sqrt 5617 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsq]; ring
  have hlim_agg : (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 0) /
      Real.sqrt ((pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 0) ^ 2 +
        (maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6)) ^ 2) =
      59 / Real.sqrt 7837 := by
    rw [hagg0, haggM, show (177 / 400 : ℝ) ^ 2 + (99 / 200) ^ 2 = (9 * 7837) / 160000 by norm_num,
      Real.sqrt_div (by norm_num), Real.sqrt_mul (by norm_num),
      show Real.sqrt 9 = 3 by rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)],
      show Real.sqrt 160000 = 400 by
        rw [show (160000 : ℝ) = 400 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have hsq : Real.sqrt 7837 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsq]; ring
  have hlim_pow : (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) 0) /
      Real.sqrt ((pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) 0) ^ 2 +
        (maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4))) ^ 2) =
      159 / Real.sqrt 56257 := by
    rw [hpow0, hpowM, show (53 / 120 : ℝ) ^ 2 + (22 / 45) ^ 2 = 56257 / 129600 by norm_num,
      Real.sqrt_div (by norm_num), show Real.sqrt 129600 = 360 by
        rw [show (129600 : ℝ) = 360 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have hsq : Real.sqrt 56257 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsq]; ring
  have hlim_hyb : (pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4)) 0) /
      Real.sqrt ((pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4)) 0) ^ 2 +
        (maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4)))) ^ 2) =
      24 / Real.sqrt 745 := by
    rw [hhyb0, hhybM, show (2 / 5 : ℝ) ^ 2 + (13 / 60) ^ 2 = 745 / 3600 by norm_num,
      Real.sqrt_div (by norm_num), show Real.sqrt 3600 = 60 by
        rw [show (3600 : ℝ) = 60 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    have hsq : Real.sqrt 745 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsq]; ring
  refine ⟨hL_s.2.2.1, ?_, ?_, ?_, ?_,
    hL_eq.2.2.1, ?_, ?_, ?_, ?_,
    hL_agg.2.2.1, ?_, ?_, ?_, ?_,
    hL_pow.2.2.1, ?_, ?_, ?_, ?_,
    hL_hyb.2.2.1, ?_, ?_, ?_, ?_⟩
  · convert hL_s.2.2.2.1 using 1; rw [hs0, hsM]; norm_num
  · convert hL_s.2.2.2.2.1 using 1; rw [hs0, hsM]; norm_num
  · rw [← hlim_s]; exact hL_s.2.2.2.2.2
  · rw [← hlim_s]
    exact (loheLimit_cmp_inv_sqrt2 (by rw [hs0]; norm_num) (by rw [hsM]; norm_num)).1.mpr
      (by rw [hs0, hsM]; norm_num)
  · convert hL_eq.2.2.2.1 using 1; rw [heq0, heqM]; norm_num
  · convert hL_eq.2.2.2.2.1 using 1; rw [heq0, heqM]; norm_num
  · rw [← hlim_eq]; exact hL_eq.2.2.2.2.2
  · rw [← hlim_eq]
    exact (loheLimit_cmp_inv_sqrt2 (by rw [heq0]; norm_num) (by rw [heqM]; norm_num)).1.mpr
      (by rw [heq0, heqM]; norm_num)
  · convert hL_agg.2.2.2.1 using 1; rw [hagg0, haggM]; norm_num
  · convert hL_agg.2.2.2.2.1 using 1; rw [hagg0, haggM]; norm_num
  · rw [← hlim_agg]; exact hL_agg.2.2.2.2.2
  · rw [← hlim_agg]
    exact (loheLimit_cmp_inv_sqrt2 (by rw [hagg0]; norm_num) (by rw [haggM]; norm_num)).1.mpr
      (by rw [hagg0, haggM]; norm_num)
  · convert hL_pow.2.2.2.1 using 1; rw [hpow0, hpowM]; norm_num
  · convert hL_pow.2.2.2.2.1 using 1; rw [hpow0, hpowM]; norm_num
  · rw [← hlim_pow]; exact hL_pow.2.2.2.2.2
  · rw [← hlim_pow]
    exact (loheLimit_cmp_inv_sqrt2 (by rw [hpow0]; norm_num) (by rw [hpowM]; norm_num)).1.mpr
      (by rw [hpow0, hpowM]; norm_num)
  · convert hL_hyb.2.2.2.1 using 1; rw [hhyb0, hhybM]; norm_num
  · convert hL_hyb.2.2.2.2.1 using 1; rw [hhyb0, hhybM]; norm_num
  · rw [← hlim_hyb]; exact hL_hyb.2.2.2.2.2
  · rw [← hlim_hyb]
    exact (loheLimit_cmp_inv_sqrt2 (by rw [hhyb0]; norm_num) (by rw [hhybM]; norm_num)).2.mpr
      (by rw [hhyb0, hhybM]; norm_num)

/-- **THEOREM 2 (CROSS-SECTOR COVARIANCE RIVAL-OPERATOR CANCELLATION, OVER-CONCENTRATION PENALTY &
SOFT-GATED HYBRID BYZANTINE ESCAPE — ROOTED ONTO `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`).**
Formalizes the exact mathematical laws underlying Stage S4 `d435 M3` (Cross-Company Covariance
Pooling / Rival-Operator Cancellation & Byzantine Soft-Gated Hybrid Rescue):
1. **(a) Exact Rival-Operator Cancellation Under Cross-Sector Decorrelation (`K = 3` Super-Majority Error Rescue):**
   - For symmetric error `ε : ℝ` on the 3-donor decorrelated score model `sectorScore3 (constErr3 ε)`:
     equal pooling `equalWeights3 = ![1/3, 1/3, 1/3]` gives true score `1 - ε`, every rival score
     `ε / 3`, and exact margin `1 - (4/3) * ε`, with sharp threshold `0 < topMargin4 ↔ ε < 3/4`
     (`0` at `ε = 3/4`, `< 0` for `ε > 3/4`);
   - For EVERY `ε ∈ (1/2, 3/4)`: ALL THREE individual donors strictly fail (`topMargin4 = 1 - 2 * ε < 0`
     on `0/3` donors), YET equal pooling strictly succeeds (`topMargin4 = 1 - (4/3) * ε > 0`);
   - Concrete instantiation at `ε = 3/5` (`60%` error on every donor): every individual donor fails
     (`2/5 < 3/5`, margin `-1/5`), whereas equal pooling succeeds (`2/5 > 1/5`, margin `+1/5`).
2. **(b) Exact Weight-Concentration Threshold & Penalty on Heterogeneous Noisy Donors:**
   - Exact general characterization for EVERY `ε, w : Fin 3 → ℝ`:
     `0 < topMargin4 (pooledScore (sectorScore3 ε) w) ↔ ∀ k : Fin 3, w k * ε k < ∑ j, w j * (1 - ε j)`,
     and for unit-sum weights `∑ j, w j = 1` with `0 < ε k`, violating the ceiling
     `w k < (1 - ∑ j, w j * ε j) / ε k` destroys cross-donor cancellation (`topMargin4 ≤ 0`, and
     strictly `< 0` when `(1 - ∑ j, w j * ε j) / ε k < w k`);
   - On `heteroErr3 = ![11/20, 3/5, 13/20]` (`55% / 60% / 65%` errors, ALL `3` donors strictly
     failing with margins `-1/10, -1/5, -3/10 < 0`): `equalWeights3` yields strict positive margin
     `+11/60 > 0` (`2/5` vs `13/60`), whereas aggressive concentration `aggWeights3 = ![9/10, 1/20, 1/20]`
     fails with margin `-21/400 < 0` (`177/400` vs `99/200`) and exact `p = 4` sharpening
     `powerWeights cohTau3 4 = ![8/9, 1/18, 1/18]` fails with margin `-17/360 < 0` (`53/120` vs `22/45`).
3. **(c) Exact Byzantine Converse (`Soft-Gated Hybrid > EqualPooled, Aggressive & tau^4`) Directly
   Rooted in `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`:**
   - On the 6-donor Byzantine mixed ensemble `sectorScoreByz6 heteroErr3` with coherence profile
     `byzTau6 = ![1, 1/2, 1/2, 0, 0, 0]`: `equalWeights6` collapses (`1/5` vs `71/120`, margin
     `-47/120 < 0`), `aggWeights6` fails (`-21/400 < 0`), `powerWeights byzTau6 4` fails (`-17/360 < 0`),
     whereas `softGateWeights byzTau6 (1/4)` (`= hybridWeights6 = ![1/3, 1/3, 1/3, 0, 0, 0]`)
     uniquely succeeds (`2/5` vs `13/60`, margin `+11/60 > 0`);
   - Building all five exact global `S³ ⊂ ℍ` Lohe curves directly from the defined score functions
     (ZERO bare numeric literals), proves exact `HasDerivAt q (loheRHS (q t) (-D)) t` for all `t : ℝ`,
     strictly negative initial true-target velocity (`-1/20, -47/240, -21/800, -17/720 < 0`), positive
     `quatBondEnergy` rate (`> 0`), and asymptotic limit `< 1 / √2` for single donor, Byzantine
     `EqualPooled`, aggressive `aggWeights6`, and `tau^4` `powerWeights`, vs. strictly positive
     initial velocity (`+11/120 > 0`), strictly negative `quatBondEnergy` dissipation (`-11/120 < 0`),
     and asymptotic limit `24 / √745 > 1 / √2` for Soft-Gated Hybrid Pooling. -/
theorem cross_sector_covariance_rival_cancellation_and_hybrid_pooling :
    -- (a) Exact Rival-Operator Cancellation Under Cross-Sector Decorrelation (K = 3 Super-Majority Rescue)
    ((∀ ε : ℝ,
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
    -- (b) Exact Simplex Threshold & Over-Concentration Penalty on Heterogeneous Noisy Donors
    ((∀ (ε w : Fin 3 → ℝ),
        let s := pooledScore (sectorScore3 ε) w
        s 0 = ∑ j : Fin 3, w j * (1 - ε j) ∧
        (∀ k : Fin 3, s k.succ = w k * ε k) ∧
        (0 < topMargin4 s ↔ ∀ k : Fin 3, w k * ε k < ∑ j : Fin 3, w j * (1 - ε j)) ∧
        ((∑ j : Fin 3, w j) = 1 →
          s 0 = 1 - ∑ j : Fin 3, w j * ε j ∧
          (∀ k : Fin 3, 0 < ε k →
            ((1 - ∑ j : Fin 3, w j * ε j) / ε k ≤ w k → topMargin4 s ≤ 0) ∧
            ((1 - ∑ j : Fin 3, w j * ε j) / ε k < w k → topMargin4 s < 0)))) ∧
     ((∀ k : Fin 3, topMargin4 (sectorScore3 heteroErr3 k) < 0) ∧
      topMargin4 (sectorScore3 heteroErr3 0) = -(1 / 10) ∧
      topMargin4 (sectorScore3 heteroErr3 1) = -(1 / 5) ∧
      topMargin4 (sectorScore3 heteroErr3 2) = -(3 / 10) ∧
      (∑ j : Fin 3, equalWeights3 j) = 1 ∧
      (∑ j : Fin 3, aggWeights3 j) = 1 ∧
      powerWeights cohTau3 4 = ![8 / 9, 1 / 18, 1 / 18] ∧
      (∑ j : Fin 3, powerWeights cohTau3 4 j) = 1 ∧
      pooledScore (sectorScore3 heteroErr3) equalWeights3 0 = 2 / 5 ∧
      maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) equalWeights3) = 13 / 60 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) equalWeights3) = 11 / 60 ∧
      pooledScore (sectorScore3 heteroErr3) aggWeights3 0 = 177 / 400 ∧
      maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) aggWeights3) = 99 / 200 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) aggWeights3) = -(21 / 400) ∧
      pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4) 0 = 53 / 120 ∧
      maxRivalScore4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)) = 22 / 45 ∧
      topMargin4 (pooledScore (sectorScore3 heteroErr3) (powerWeights cohTau3 4)) = -(17 / 360))) ∧
    -- (c) Exact Byzantine Converse & Direct Foundation.Rung0.loheRHS / MotherPrimitive ODE Rooting
    (((∑ j : Fin 6, equalWeights6 j) = 1 ∧
      (∑ j : Fin 6, aggWeights6 j) = 1 ∧
      powerWeights byzTau6 4 = ![8 / 9, 1 / 18, 1 / 18, 0, 0, 0] ∧
      (∑ j : Fin 6, powerWeights byzTau6 4 j) = 1 ∧
      softGateWeights byzTau6 (1 / 4) = hybridWeights6 ∧
      (∑ j : Fin 6, softGateWeights byzTau6 (1 / 4) j) = 1 ∧
      pooledScore (sectorScoreByz6 heteroErr3) equalWeights6 0 = 1 / 5 ∧
      maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6) = 71 / 120 ∧
      topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) equalWeights6) = -(47 / 120) ∧
      pooledScore (sectorScoreByz6 heteroErr3) aggWeights6 0 = 177 / 400 ∧
      maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6) = 99 / 200 ∧
      topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) aggWeights6) = -(21 / 400) ∧
      pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4) 0 = 53 / 120 ∧
      maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)) = 22 / 45 ∧
      topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)) = -(17 / 360) ∧
      pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4)) 0 = 2 / 5 ∧
      maxRivalScore4 (pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4))) = 13 / 60 ∧
      topMargin4 (pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4))) = 11 / 60) ∧
     (∀ (w_true w_wrong : ℝ), 0 < w_true → 0 < w_wrong →
        let q := loheTwoTargetCurve (qBasis 1) (qBasis 2) w_true w_wrong
        let D := twoTargetDrive (qBasis 1) (qBasis 2) w_true w_wrong
        q 0 = unbiasedMidQuat (qBasis 1) (qBasis 2) ∧
        (∀ t : ℝ, ‖q t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
        HasDerivAt (fun t => inner ℝ (q t) (qBasis 1)) ((w_true - w_wrong) / 2) 0 ∧
        HasDerivAt (fun t => quatBondEnergy (q t) (qBasis 1)) (-((w_true - w_wrong) / 2)) 0 ∧
        Tendsto (fun t => inner ℝ (q t) (qBasis 1)) atTop
          (nhds (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2))) ∧
        (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2) < 1 / Real.sqrt 2 ↔ w_true < w_wrong) ∧
        (1 / Real.sqrt 2 < w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2) ↔ w_wrong < w_true)) ∧
     (let s_single := sectorScore3 heteroErr3 0
      let s_eq_byz := pooledScore (sectorScoreByz6 heteroErr3) equalWeights6
      let s_agg := pooledScore (sectorScoreByz6 heteroErr3) aggWeights6
      let s_pow4 := pooledScore (sectorScoreByz6 heteroErr3) (powerWeights byzTau6 4)
      let s_hybrid := pooledScore (sectorScoreByz6 heteroErr3) (softGateWeights byzTau6 (1 / 4))
      let q_single := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_single 0) (maxRivalScore4 s_single)
      let D_single := twoTargetDrive (qBasis 1) (qBasis 2) (s_single 0) (maxRivalScore4 s_single)
      let q_eq_byz := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_eq_byz 0) (maxRivalScore4 s_eq_byz)
      let D_eq_byz := twoTargetDrive (qBasis 1) (qBasis 2) (s_eq_byz 0) (maxRivalScore4 s_eq_byz)
      let q_agg := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_agg 0) (maxRivalScore4 s_agg)
      let D_agg := twoTargetDrive (qBasis 1) (qBasis 2) (s_agg 0) (maxRivalScore4 s_agg)
      let q_pow4 := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_pow4 0) (maxRivalScore4 s_pow4)
      let D_pow4 := twoTargetDrive (qBasis 1) (qBasis 2) (s_pow4 0) (maxRivalScore4 s_pow4)
      let q_hybrid := loheTwoTargetCurve (qBasis 1) (qBasis 2) (s_hybrid 0) (maxRivalScore4 s_hybrid)
      let D_hybrid := twoTargetDrive (qBasis 1) (qBasis 2) (s_hybrid 0) (maxRivalScore4 s_hybrid)
      (∀ t : ℝ, HasDerivAt q_single (loheRHS (q_single t) (-D_single)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_single t) (qBasis 1)) (-(1 / 20 : ℝ)) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_single t) (qBasis 1)) (1 / 20 : ℝ) 0 ∧
      Tendsto (fun t => inner ℝ (q_single t) (qBasis 1)) atTop (nhds (9 / Real.sqrt 202)) ∧
      9 / Real.sqrt 202 < 1 / Real.sqrt 2 ∧
      (∀ t : ℝ, HasDerivAt q_eq_byz (loheRHS (q_eq_byz t) (-D_eq_byz)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_eq_byz t) (qBasis 1)) (-(47 / 240 : ℝ)) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_eq_byz t) (qBasis 1)) (47 / 240 : ℝ) 0 ∧
      Tendsto (fun t => inner ℝ (q_eq_byz t) (qBasis 1)) atTop (nhds (24 / Real.sqrt 5617)) ∧
      24 / Real.sqrt 5617 < 1 / Real.sqrt 2 ∧
      (∀ t : ℝ, HasDerivAt q_agg (loheRHS (q_agg t) (-D_agg)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_agg t) (qBasis 1)) (-(21 / 800 : ℝ)) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_agg t) (qBasis 1)) (21 / 800 : ℝ) 0 ∧
      Tendsto (fun t => inner ℝ (q_agg t) (qBasis 1)) atTop (nhds (59 / Real.sqrt 7837)) ∧
      59 / Real.sqrt 7837 < 1 / Real.sqrt 2 ∧
      (∀ t : ℝ, HasDerivAt q_pow4 (loheRHS (q_pow4 t) (-D_pow4)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_pow4 t) (qBasis 1)) (-(17 / 720 : ℝ)) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_pow4 t) (qBasis 1)) (17 / 720 : ℝ) 0 ∧
      Tendsto (fun t => inner ℝ (q_pow4 t) (qBasis 1)) atTop (nhds (159 / Real.sqrt 56257)) ∧
      159 / Real.sqrt 56257 < 1 / Real.sqrt 2 ∧
      (∀ t : ℝ, HasDerivAt q_hybrid (loheRHS (q_hybrid t) (-D_hybrid)) t) ∧
      HasDerivAt (fun t => inner ℝ (q_hybrid t) (qBasis 1)) (11 / 120 : ℝ) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q_hybrid t) (qBasis 1)) (-(11 / 120 : ℝ)) 0 ∧
      Tendsto (fun t => inner ℝ (q_hybrid t) (qBasis 1)) atTop (nhds (24 / Real.sqrt 745)) ∧
      1 / Real.sqrt 2 < 24 / Real.sqrt 745)) := by
  -- Proof of Part (a)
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
    refine ⟨hSymm, ⟨?_, fun ε hε => ?_⟩, fun ε hε1 hε2 => ?_, ⟨fun k => ?_, ?_, ?_, ?_⟩⟩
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
          ((1 - ∑ j : Fin 3, w j * ε j) / ε k ≤ w k → topMargin4 s ≤ 0) ∧
          ((1 - ∑ j : Fin 3, w j * ε j) / ε k < w k → topMargin4 s < 0))) := by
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
    have hle_max : w k * ε k ≤ maxRivalScore4 (pooledScore (sectorScore3 ε) w) := by
      rw [← hk k]
      unfold maxRivalScore4
      fin_cases k
      · exact le_max_left _ _
      · exact le_trans (le_max_left _ _) (le_max_right _ _)
      · exact le_trans (le_max_right _ _) (le_max_right _ _)
    refine ⟨fun hge => ?_, fun hgt => ?_⟩
    · have hmul : 1 - ∑ j : Fin 3, w j * ε j ≤ w k * ε k := (div_le_iff₀ hεk).mp hge
      unfold topMargin4; rw [h0_simp]; linarith
    · have hmul : 1 - ∑ j : Fin 3, w j * ε j < w k * ε k := (div_lt_iff₀ hεk).mp hgt
      unfold topMargin4; rw [h0_simp]; linarith
  obtain ⟨hsum_eq3, hsum_agg3, hpow3_eq, hsum_pow3, _, _, hhetero_k0,
    heq3_0, heq3_M, heq3_T, hagg3_0, hagg3_M, hagg3_T, hpow3_0, hpow3_M, hpow3_T⟩ :=
    hetero_3sector_eval
  have hhetero_k1 : topMargin4 (sectorScore3 heteroErr3 1) = -(1 / 5) := by
    have h := (sectorScore3_single_margin heteroErr3 1 (by simp [heteroErr3]; norm_num)).2.2.2
    rw [h]; simp [heteroErr3]; norm_num
  have hhetero_k2 : topMargin4 (sectorScore3 heteroErr3 2) = -(3 / 10) := by
    have h := (sectorScore3_single_margin heteroErr3 2 (by simp [heteroErr3]; norm_num)).2.2.2
    rw [h]; simp [heteroErr3]; norm_num
  have hhetero_all : ∀ k : Fin 3, topMargin4 (sectorScore3 heteroErr3 k) < 0 := fun k => by
    fin_cases k <;> simp [hhetero_k0, hhetero_k1, hhetero_k2]
  -- Proof of Part (c)
  have hPartC1 := byzantine_6sector_eval
  have hqb1 : ‖qBasis 1‖ = 1 := norm_qBasis 1
  have hqb2 : ‖qBasis 2‖ = 1 := norm_qBasis 2
  have hqb12 : inner ℝ (qBasis 1) (qBasis 2) = 0 := by simpa using inner_qBasis 1 2
  have hPartC2 : ∀ (w_true w_wrong : ℝ), 0 < w_true → 0 < w_wrong →
      let q := loheTwoTargetCurve (qBasis 1) (qBasis 2) w_true w_wrong
      let D := twoTargetDrive (qBasis 1) (qBasis 2) w_true w_wrong
      q 0 = unbiasedMidQuat (qBasis 1) (qBasis 2) ∧
      (∀ t : ℝ, ‖q t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
      HasDerivAt (fun t => inner ℝ (q t) (qBasis 1)) ((w_true - w_wrong) / 2) 0 ∧
      HasDerivAt (fun t => quatBondEnergy (q t) (qBasis 1)) (-((w_true - w_wrong) / 2)) 0 ∧
      Tendsto (fun t => inner ℝ (q t) (qBasis 1)) atTop
        (nhds (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2))) ∧
      (w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2) < 1 / Real.sqrt 2 ↔ w_true < w_wrong) ∧
      (1 / Real.sqrt 2 < w_true / Real.sqrt (w_true ^ 2 + w_wrong ^ 2) ↔ w_wrong < w_true) := by
    intro w_true w_wrong hwt hww
    obtain ⟨h0, hn, hd, hv, he, hl⟩ := loheTwoTargetCurve_properties hqb1 hqb2 hqb12 hwt hww
    obtain ⟨hlt, hgt⟩ := loheLimit_cmp_inv_sqrt2 hwt hww
    exact ⟨h0, hn, hd, hv, he, hl, hlt, hgt⟩
  exact ⟨hPartA,
    ⟨hPartB1,
      ⟨hhetero_all, hhetero_k0, hhetero_k1, hhetero_k2,
        hsum_eq3, hsum_agg3, hpow3_eq, hsum_pow3,
        heq3_0, heq3_M, heq3_T, hagg3_0, hagg3_M, hagg3_T, hpow3_0, hpow3_M, hpow3_T⟩⟩,
    ⟨hPartC1, hPartC2, lohe_byzantine_five_regime_instantiation⟩⟩

end RivalCancellationAndHybridPooling

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS — BOTH `.rooted`)
    ============================================================================ -/

def node_resting_ring_wta_fidelity_and_rayleigh_upset_elimination : NodeMeta :=
  { decl := ``resting_ring_wta_fidelity_and_rayleigh_upset_elimination,
    rung := 0, kind := .proven, root := .rooted,
    title := "RESTING-RING WINNER-TAKE-ALL FIDELITY, FINITE-HORIZON UPSET CHARACTERIZATION & EXPONENTIAL PRIOR-WINNER ERASURE (LOHERHS & MOTHERPRIMITIVE ROOTING) - proves: (a) for all r1 > 0, r2 > 0, g2 < g1, T > 0, the initial-amplitude-parametrized S^3 subset H trajectory twoOscAmpQuat r1 r2 g1 g2 starts at (r1/sqrt(r1^2+r2^2), r2/sqrt(r1^2+r2^2), 0, 0), satisfies unit norm and the exact upstream ODE HasDerivAt q (loheRHS (q tau) (-diagDriveQuat ![g1, g2, 0, 0] (q tau))) tau with speed (g1-g2)*a1*a2, dissipates MotherPrimitive twoOscMotherEnergy at exact rate -(g1-g2)^2*p1*p2 = -||loheRHS||^2 < 0, and obeys the exact finite-horizon upset equivalence (q T).imI^2 < (q T).re^2 iff r2/r1 < exp((g1-g2)*T) iff log(r2/r1) < (g1-g2)*T iff (1/T)*log(r2/r1) < g1-g2 (and reverse upset iff exp((g1-g2)*T) < r2/r1); for any radial resting ring [r_rest - delta, r_rest + delta] (0 < delta < r_rest, eta = delta/r_rest in (0, 1)) and T > 0, every pair (r1, r2) in the ring satisfies both r2/r1 <= (1+eta)/(1-eta) and r1/r2 <= (1+eta)/(1-eta) and strictly converges to the true winner for all tau >= T in both orders (r1, r2) and (r2, r1) whenever g1 - g2 > ringUpsetThreshold eta T = (1/T)*log((1+eta)/(1-eta)) > 0, with ringUpsetThreshold eta T -> 0 as eta -> 0+; conversely, for any r2 > 0, g2 < g1, T > 0, the explicit r_rest = 0 singularity witness upsetR1 r2 (g1-g2) T = r2/(2*exp((g1-g2)*T)) in (0, r2/2) forces exact (q T).re^2 = 1/5 < 4/5 = (q T).imI^2 (runner-up upset); concretely instantiates eta = 1/5 (ratio 3/2, > 6x lower threshold than OldGap 15-to-1) and d435 1-sigma r_rest = 1/40, delta = 1/100 (eta = 2/5, ratio 7/3, > 3x lower threshold) at separating drive (1/T, 0); and (b) for all r_rest > 0, lam > 0, r0 > 0, the external radial relaxation ODE restingGapRadius r_rest lam r0 t = r_rest + (r0 - r_rest)*exp(-lam*t) satisfies HasDerivAt r (-lam*(r t - r_rest)) t, stays strictly positive in [min r_rest r0, max r_rest r0] for t >= 0, has unique global fixed point r_rest with Tendsto to r_rest, and for all lam > 0, 0 < delta < r_rest < r_win, T > 0, g1 - g2 > ringUpsetThreshold (delta/r_rest) T erases r_win into [r_rest - delta, r_rest + delta] permanently for all t >= gapClearTime r_rest lam r_win delta, directly certifying upset-free S^3 loheRHS victory for all tau >= T from both (r_bg_post, r_win_post) and (r_win_post, r_bg_post)",
    paper := "RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; TimeAsDepthAndAdaptiveSettling.lean; d435 Stage S4 M1" }

def node_cross_sector_covariance_rival_cancellation_and_hybrid_pooling : NodeMeta :=
  { decl := ``cross_sector_covariance_rival_cancellation_and_hybrid_pooling,
    rung := 0, kind := .proven, root := .rooted,
    title := "CROSS-SECTOR COVARIANCE RIVAL-OPERATOR CANCELLATION, OVER-CONCENTRATION PENALTY & SOFT-GATED HYBRID BYZANTINE ESCAPE (LOHERHS & MOTHERPRIMITIVE ROOTING) - proves: (a) on 3 decorrelated donors sectorScore3 over Fin 4 (true target 0 with mass 1-eps, distinct wrong rivals 1,2,3 with mass eps), equal pooling equalWeights3 = ![1/3,1/3,1/3] yields true score 1-eps vs rival score eps/3 and exact margin 1-(4/3)*eps (positive iff eps < 3/4, zero at 3/4, negative for eps > 3/4), rescuing every super-majority error regime eps in (1/2, 3/4) where all 3 individual donors strictly fail (margin 1-2*eps < 0), instantiated at eps = 3/5 (all donors 2/5 < 3/5, margin -1/5; equal pooling 2/5 > 1/5, margin +1/5); (b) for any 3-donor errors eps and weights w, positive top-1 margin iff forall k, w k * eps k < sum_j w j * (1 - eps j), and for unit-sum weights sum w = 1 with eps k > 0 exceeding the ceiling (1 - sum_j w j * eps j)/eps k destroys rival cancellation (margin <= 0, strictly < 0 when exceeded); on heterogeneous noisy donors heteroErr3 = ![11/20, 3/5, 13/20] (all 3 failing with margins -1/10, -1/5, -3/10), equalWeights3 achieves +11/60 (2/5 vs 13/60) while aggressive aggWeights3 = ![9/10, 1/20, 1/20] fails at -21/400 (177/400 vs 99/200) and exact tau^4 powerWeights cohTau3 4 = ![8/9, 1/18, 1/18] fails at -17/360 (53/120 vs 22/45); and (c) on the 6-donor Byzantine mixed ensemble sectorScoreByz6 heteroErr3 with coherence byzTau6 = ![1, 1/2, 1/2, 0, 0, 0] (3 colluding adversaries on rival 1 with tau = 0), equalWeights6 collapses to -47/120 (1/5 vs 71/120), aggWeights6 fails at -21/400, and powerWeights byzTau6 4 fails at -17/360, whereas softGateWeights byzTau6 (1/4) = ![1/3,1/3,1/3,0,0,0] uniquely succeeds at +11/60; directly constructing all 5 global S^3 subset H Lohe trajectories loheTwoTargetCurve from unbiasedMidQuat (qBasis 1) (qBasis 2) and the score definitions proves HasDerivAt q (loheRHS (q t) (-D)) t and MotherPrimitive quatBondEnergy rates, certifying negative initial alignment velocity (-1/20, -47/240, -21/800, -17/720 < 0), rising bond energy, and asymptotic limits 9/sqrt(202), 24/sqrt(5617), 59/sqrt(7837), 159/sqrt(56257) < 1/sqrt(2) for single donor, Byzantine equal pooling, aggressive concentration, and tau^4 sharpening vs positive velocity (+11/120 > 0), dissipating bond energy (-11/120 < 0), and limit 24/sqrt(745) > 1/sqrt(2) for Soft-Gated Hybrid Pooling",
    paper := "RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean; d435 Stage S4 M3" }

end Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation
