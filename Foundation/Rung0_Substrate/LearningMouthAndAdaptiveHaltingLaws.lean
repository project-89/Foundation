/-
Rung 0 (substrate) — LEARNING MOUTH & ADAPTIVE HALTING LAWS (Wave 23):
1. SCALAR ISOTROPIC WEIGHT DECAY VS. LOCAL PER-BLOCK SPECTRAL SATURATION UNDER TWO-FREQUENCY
   SKEW ON STUART–LANDAU (`slCanonFlow` / `PacemakerCycle`) & `S¹ ⊂ S³ ⊂ ℍ` `loheRHS`, COUPLED
   DIRECTLY TO SELF-LIMITING QUADRATIC MSE-EP VS. UNBOUNDED LINEAR REWARD (`d442 B1` / `MOUTH-3`);
2. UNIFORM ISOTROPIC DECAY SCALE-INVARIANCE & STRUCTURE-AGNOSTIC RANK-`r` ORTHOGONAL SUBSPACE
   PROTECTION (`P_⊥ = I - U Uᵀ`) VS. BYTE-MATCHED CONTINUOUS-TARGET `(x, y)` REPLAY RANK-NULLITY
   IMPOSSIBILITY, MIXED `v_star + z_perp` UPDATE & `c • W`-INVARIANT `loheRHS` RECALL ERASURE
   (`d442 B2 + M5` / `LEARNING-3`); AND
3. FINITE-CONTRAST NOISY-RIVAL-HEAD-START HALTING ON `twoOscAmpQuat` (`loheRHS`) VS. PREMATURE
   `c_min = 0` AND EVERY FIXED HORIZON `τ_fix ≤ τ_bar` — INCLUDING EXACT `2 * τ_cross < τ_halt ↔
   1 - r₁ / r₂ < c_min` EQUIVALENCE, EQUAL-WEIGHT (`p = 1/2`) RAW-ARGMAX VS. CONFIDENCE DICHOTOMY,
   AND SHARP WEIGHTED-MIXTURE `(1 - p) * (Δ_hard / Δ_easy) + p < pCrit` DOMINANCE (`d442 M1 + M2` / `LM-4`).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest verified inventory):
- **Genuine upstream Spine-rooted objects reached directly by ALL 3 theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`isotropic_decay_vs_local_spectral_saturation_skew_impossibility`):
    `Foundation.Rung0.SpineStuartLandau.slCanonFlow` (direct appearance via `PacemakerCycle.cycle_orbit`,
    `PacemakerCycle.radialRate`, `PacemakerCycle.below_fold_rests`, `PacemakerCycle.radial_deriv_at_zero`,
    `PacemakerCycle.radial_deriv_at_plus`, and `PacemakerCycle.cycle_linearly_stable` coupling filler
    subcritical silence `g_fill < g_crit` to global exponential decay `ρ t ≤ ρ 0 * exp(2 * μ_fill * t) → 0`,
    rare-word recruitment `g_min < g_rare` to a linearly stable positive `slCanonFlow` limit cycle, AND
    unbounded linear-reward flow `‖linFlow t y₀ s‖` to supercritical `slCanonFlow` runaway past `g_crit`
    for every `lam > 0`, while bounded `mseFlow` remains globally subcritical under any fixed
    `lam > (‖t‖ + ‖y₀ - t‖) / g_crit` and locally capped `cappedGain` remains globally subcritical for every `lam > 0`)
    PLUS `Foundation.Rung0.loheRHS` (direct appearance via `twoOscAmpQuat` & `twoOscMotherEnergy`
    coupling rare-word gain `g_rare > g_min` to winner amplification `re → 1, imI → 0` vs. extinct
    `g_ext < g_min` suppression `re → 0, imI → 1`).
  - Theorem 2 (`rank_r_subspace_protection_vs_byte_matched_continuous_replay_rank_nullity`):
    `Foundation.Rung0.loheRHS` (direct appearance via `twoOscAmpQuat` & `twoOscMotherEnergy` showing
    that a replay-invisible mixed rank-1 Day-2 update `rankOneUpdate (v_star + z_perp) g` with
    `g = α • (t₂ - t₁)` and `(h₁ - h₂) / ‖t₂ - t₁‖² < α` leaves every Day-1 subspace prototype
    `x j ∈ U` untouched yet flips Day-1 `loheRHS` recall to rival `(imI → 1)` identically under EVERY
    uniform isotropic weight-decay factor `c > 0` (`c • W_bad`), whereas `P_⊥`-projected `W_prot` is
    genuinely nonzero (`W_prot ≠ W₁`, retaining 100% Day-2 shift `g` on `z_perp ∈ U^⊥`) while keeping
    exact `0` shift on all of `U` and preserving `loheRHS` target recall `(re → 1)` under every `c > 0`).
  - Theorem 3 (`finite_contrast_noisy_halting_vs_zero_contrast_and_best_fixed_horizon`):
    `Foundation.Rung0.loheRHS` (direct appearance via `twoOscAmpQuat`, `twoOscMotherEnergy`, and
    Wave 21 `runnerUpContrast` / `contrastHaltTime`, analyzing noisy rival head-starts `0 < r₁ < r₂`
    under true drive gap `Δ = h₁ - h₂ > 0`: exact crossover trichotomy at `τ_cross = log(r₂/r₁)/Δ`,
    blind zero-oracle `leaderContrast` exact halting iff under `1 - r₁/r₂ < c_min < 1`, exact two-way
    equivalences `2 * τ_cross < τ_halt ↔ pCrit < 1/2 ↔ 1 - r₁/r₂ < c_min`, equal-weight `p = 1/2`
    raw-argmax-correctness vs. confidence-failure dichotomy, and sharp weighted-mixture iff
    `τ_bar < τ_cross(Δ_hard) ↔ (1 - p) * (Δ_hard / Δ_easy) + p < pCrit` achieving simultaneous
    dominance over BOTH `c_min = 0` AND every fixed horizon `0 ≤ τ_fix ≤ τ_bar` whenever `p < pCrit`
    and `Δ_easy > Δ_hard * (1 - p) / (pCrit - p)`).
- **Upstream modules and symbols actually consumed in this file (100% verified used, zero duplicate re-proving):**
  - `SpineStuartLandau` (`slCanonFlow`, `cart`, `zeroC`),
  - `PacemakerCycle` (`radialRate`, `radialRate_eq`, `rhoPlus`, `rhoPlus_pos`, `cycleOsc`,
    `cycle_orbit`, `radial_deriv_at_zero`, `radial_deriv_at_plus`, `cycle_linearly_stable`,
    `below_fold_rests`),
  - `BridgeLohe` (`loheRHS`),
  - `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`),
  - `RestingRingWinnerTakeAllAndRivalCancellation` (`twoOscAmpQuat`, `twoOscAmpPartition`,
    `twoOscMotherEnergy`),
  - `AddressedBank` (`addressedBank`),
  - `ProtectedInnovationUpdate` (`protectedProjection`, `protectedInnovation`,
    `protectedInnovation_orthogonal`, `protectedInnovation_protectedCue_eq_zero`,
    `protectedProjection_mem_span`),
  - `FluentRoleBoundSpeechAndEpisodicReturn` (`runnerUpContrast`, `contrastHaltTime`,
    `runner_up_contrast_halting_and_bath_invariance`),
  - `UnifiedOrganIntegrationAndGroundingLaws`
    (`autonomous_freeroll_thought_threeway_agency_and_detached_world_viability`).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone pure-geometry, linear-algebra, and
  dynamical-systems laws motivated by Stage S10-A (`d442`, `DESIGN 11.425`) findings. No formal
  equivalence between these Lean definitions and any Python script, discrete simulator, or empirical
  corpus benchmark is proved here. Concrete rational constants are deterministic proxy witnesses.
- **Theorem 1 scope & explicit modeling choices:**
  - Models a two-frequency skew ratio `f_fill / f_rare` (not a full empirical Zipf power-law corpus)
    via linear Hebbian-growth-vs-decay gain dynamics `dg/dt = f - (λ + γ) g` (global attracting
    equilibrium `f / (λ + γ)`, reducing to `f / λ` at `γ = 0`).
  - **Adiabatic equilibrium-gain coupling & bifurcation parameters:** The Stuart–Landau and `loheRHS`
    couplings evaluate the equilibrium gain `isoLoopGain` / `dampedLoopGain` (and in `(c)`, the
    instantaneous flow-norm gain `isoLoopGain ‖y(s)‖ λ`) rather than substituting a coupled
    time-varying `recurrentGainTraj` directly inside `slCanonFlow`. The effective bifurcation parameter
    is modeled as `μ = g - threshold` (`g_crit` for filler silence, `g_min` for rare-word recruitment);
    the competing baseline drive in `twoOscAmpQuat` is set to `g_min`; and local saturation
    `cappedGain g_max g = min g g_max` is applied directly to equilibrium / flow-norm gains rather
    than as a nonlinear saturating gain ODE.
  - Proves exact two-way `↔` impossibility for scalar isotropic decay `λ > 0` (undamped and damped
    `γ ≥ 0`, plus universal impossibility across all `λ > 0, γ ≥ 0` whenever `f_rare * g_crit ≤
    f_fill * g_min`), local per-block saturation escape for arbitrarily large `f_fill > 0`, AND exact
    Hilbert-space Fréchet derivatives (`HasFDerivAt`) & gradient-flow coupling showing `mseFlow` stays
    uniformly bounded (`≤ ‖t‖ + ‖y₀ - t‖`, globally subcritical under any fixed `λ > (‖t‖ + ‖y₀ - t‖) / g_crit`) whereas
    `linFlow` (`t ≠ 0`) drives `isoLoopGain ‖linFlow t y₀ s‖ λ > g_crit` into a supercritical
    `slCanonFlow` runaway cycle for every `λ > 0` (while `cappedGain` keeps `radialRate < 0` for all `s`).
  - Cross-block nonlinear coupling, stochastic arrival fluctuations, and discrete-time step-size
    overshooting are outside Theorem 1.
- **Theorem 2 scope:**
  - Models a continuous-target Ear-to-Body linear map `W : EuclideanSpace ℝ (Fin D) →ₗ[ℝ]
    EuclideanSpace ℝ (Fin D_out)` and a Day-1 signal subspace `U = span(range u)` given an already
    orthonormal basis `u : Fin r → EuclideanSpace ℝ (Fin D)` (online Oja/Stiefel convergence to an
    orthonormal basis is outside this theorem; structure-agnosticism means zero antipodal, axis-aligned,
    or paired-vector assumptions on `u`).
  - Proves exact cosine-similarity and strict/weak inner-product comparison invariance under uniform
    isotropic scaling `W ↦ c • W` (`0 < c`), exact zero-interference protection on `U` with 100%
    plasticity on `U^⊥` via `projOrthSubspace u` (wrapping `ProtectedInnovationUpdate.protectedInnovation`),
    exact byte-budget inequality `m * (D + D_out) ≤ r * D → m < r` (and `2 * m ≤ r` for `D_out = D > 0`),
    exact Mathlib Rank-Nullity lower bound `r - m ≤ finrank (ker Φ)` producing a unit blind vector
    `v_star ∈ U` orthogonal to ALL `m` stored prototypes `x j` (for arbitrary `x : Fin m → ℝ^D`),
    and for Day-1 subspace prototypes `∀ j, x j ∈ U` and any unit `z_perp ∈ U^⊥`, proves that the mixed
    rank-1 Day-2 update `rankOneUpdate (v_star + z_perp) g` is 100% invisible on every prototype `x j`,
    has genuinely nonzero `P_⊥`-projection `orthProjectedUpdate u ΔW_mix = rankOneUpdate z_perp g`
    (`W_prot ≠ W₁` whenever `g ≠ 0`), and for `g = α • (t₂ - t₁)` with `(h₁ - h₂) / ‖t₂ - t₁‖² < α`
    reverses Day-1 `twoOscAmpQuat` `loheRHS` recall under EVERY uniform decay factor `c > 0`
    (`c • W_bad → rival`, while `c • W_prot → target`), concretely witnessed in full on `D = 64,
    D_out = 64, r = 4` (`m ≤ 2 < 4`, `2 ≤ finrank (ker Φ)`, `W₁ = rankOneUpdate v_star e₀`, `α = 2`).
  - Nonlinear multi-layer replay maps, approximate non-orthogonal subspace drift, and finite-precision
    quantization noise are outside Theorem 2.
- **Theorem 3 scope:**
  - Operates directly on the exact continuous-time 2-oscillator `S¹ ⊂ S³ ⊂ ℍ` `twoOscAmpQuat` `loheRHS`
    trajectory under true drives `h₂ < h₁` (`Δ = h₁ - h₂ > 0`) and noisy rival head-start `0 < r₁ < r₂`.
  - Proves exact crossover trichotomy at `τ_cross = log(r₂ / r₁) / Δ`, exact rival-contrast peak
    `1 - r₁ / r₂` at `τ = 0` decreasing monotonically to `0` at `τ_cross`, exact zero-oracle blind
    `leaderContrast` halting iff at `τ_halt = contrastHaltTime r₁ r₂ c_min Δ` under `1 - r₁ / r₂ < c_min < 1`
    (with explicit misfire boundary converse at `c_min ≤ 1 - r₁ / r₂`), exact two-way equivalences
    `2 * τ_cross < τ_halt ↔ pCrit < 1 / 2 ↔ 1 - r₁ / r₂ < c_min`, equal-weight (`p = 1/2`) raw-argmax
    correctness (`τ_cross(hard) < τ_bar(1/2)`, so `(q_h (τ_bar(1/2))).imI < (q_h (τ_bar(1/2))).re`)
    alongside universal `p ∈ (0, 1)` confidence-contrast failure (`τ_bar(p) < τ_halt(hard)`), exact
    weighted-mixture raw-argmax dominance iff `τ_bar(p) < τ_cross(hard) ↔ (1 - p) * (Δ_hard / Δ_easy)
    + p < pCrit` (requiring BOTH `p < pCrit` AND sufficiently large `Δ_easy > Δ_hard * (1 - p) /
    (pCrit - p)` — never `p < pCrit` alone!), simultaneous dominance over BOTH `c_min = 0` AND every
    fixed horizon `0 ≤ τ_fix ≤ τ_bar`, and a verified rational witness (`p = 1/4, r₁ = 1, r₂ = 3,
    c_min = 3/4, Δ_easy = 10, Δ_hard = 1`).
  - Multi-oscillator `K > 2` stochastic SDE noise is outside Theorem 3.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.PacemakerCycle
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation
import Foundation.Rung0_Substrate.AddressedBank
import Foundation.Rung0_Substrate.ProtectedInnovationUpdate
import Foundation.Rung0_Substrate.FluentRoleBoundSpeechAndEpisodicReturn
import Foundation.Rung0_Substrate.UnifiedOrganIntegrationAndGroundingLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.LearningMouthAndAdaptiveHaltingLaws

open Foundation.Meta
open Foundation.Rung0
open Filter Finset
open scoped BigOperators RealInnerProductSpace Quaternion Topology

noncomputable section

/-! ============================================================================
    SECTION 0 — SHARED UPSTREAM ROOTED WRAPPERS (ZERO DUPLICATE ODE RE-PROVING)
    ============================================================================ -/

section SharedRootedWrappers

/-- Crisp alias for Wave 19 `twoOscAmpQuat` (`S¹ ⊂ S³ ⊂ ℍ` `loheRHS` competition trajectory). -/
abbrev twoOscAmpQuatW23 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpQuat

/-- Crisp alias for Wave 19 `twoOscMotherEnergy`. -/
abbrev twoOscMotherEnergyW23 :=
  Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation.twoOscMotherEnergy

/-- Crisp alias for Wave 15 `diagDriveQuat`. -/
abbrev diagDriveQuatW23 :=
  Foundation.Rung0.TimeAsDepthAndAdaptiveSettling.diagDriveQuat

/-- Crisp alias for Wave 21 `runnerUpContrast`. -/
abbrev runnerUpContrastW23 :=
  Foundation.Rung0.FluentRoleBoundSpeechAndEpisodicReturn.runnerUpContrast

/-- Crisp alias for Wave 21 `contrastHaltTime`. -/
abbrev contrastHaltTimeW23 :=
  Foundation.Rung0.FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime

/-- Named extraction record for the general two-oscillator `twoOscAmpQuat` `loheRHS` ODE and limits
(eliminating brittle tuple projection chains). -/
private structure TwoOscPack (r₁ r₂ g₁ g₂ : ℝ) : Prop where
  norm_one : ∀ τ : ℝ, ‖twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ‖ = 1
  ode : ∀ τ : ℝ,
    HasDerivAt (twoOscAmpQuatW23 r₁ r₂ g₁ g₂)
      (loheRHS (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW23 ![g₁, g₂, 0, 0] (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ))) τ
  energy_deriv : ∀ τ : ℝ,
    HasDerivAt (fun t => twoOscMotherEnergyW23 g₁ g₂ (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ t))
      (-(‖loheRHS (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ)
        (-diagDriveQuatW23 ![g₁, g₂, 0, 0] (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ))‖ ^ 2)) τ
  gt_diss : g₂ < g₁ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW23 ![g₁, g₂, 0, 0] (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  gt_ratio : g₂ < g₁ → ∀ τ : ℝ,
    (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).imI / (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).re =
      (r₂ / r₁) * Real.exp (-(g₁ - g₂) * τ)
  gt_re_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 1)
  gt_im_lim : g₂ < g₁ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 0)
  lt_diss : g₁ < g₂ → ∀ τ : ℝ,
    -(‖loheRHS (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ)
      (-diagDriveQuatW23 ![g₁, g₂, 0, 0] (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ))‖ ^ 2) < 0
  lt_re_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).re) atTop (nhds 0)
  lt_im_lim : g₁ < g₂ → Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).imI) atTop (nhds 1)

/-- Named extraction record for the Wave 21 `runnerUpContrast` monotonicity, limit, and halting-time
equivalences along `twoOscAmpQuat` (`c₂ < c₁`; exports only fields actually consumed). -/
private structure TwoOscContrastPack (r₁ r₂ c₁ c₂ : ℝ) : Prop where
  strict_mono : ∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ →
    runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ₁).re
      (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ₁).imI <
    runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ₂).re
      (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ₂).imI
  lim_one : Tendsto (fun τ : ℝ =>
    runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ).re
      (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ).imI) atTop (nhds 1)
  at_halt : ∀ c_min : ℝ, 0 < c_min → c_min < 1 →
    runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ (contrastHaltTimeW23 r₁ r₂ c_min (c₁ - c₂))).re
      (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ (contrastHaltTimeW23 r₁ r₂ c_min (c₁ - c₂))).imI = c_min
  halt_iff : ∀ c_min : ℝ, 0 < c_min → c_min < 1 → ∀ τ : ℝ,
    c_min ≤ runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ).re
      (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ).imI ↔ contrastHaltTimeW23 r₁ r₂ c_min (c₁ - c₂) ≤ τ
  lt_before_halt : ∀ c_min : ℝ, 0 < c_min → c_min < 1 → ∀ τ : ℝ,
    τ < contrastHaltTimeW23 r₁ r₂ c_min (c₁ - c₂) →
    runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ).re
      (twoOscAmpQuatW23 r₁ r₂ c₁ c₂ τ).imI < c_min

/-- Direct named extraction of general `twoOscAmpQuat` `loheRHS` ODE, `twoOscMotherEnergy`
dissipation, and both `g₂ < g₁` & `g₁ < g₂` convergence limits from Wave 22 Theorem 4 (zero
re-proving; universe parameters of unrelated polymorphic conjuncts in Wave 22 Theorem 4 are
instantiated at `0`). -/
private lemma twoOsc_core_w23 {r₁ r₂ : ℝ} (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (g₁ g₂ : ℝ) :
    TwoOscPack r₁ r₂ g₁ g₂ := by
  obtain ⟨⟨_, _, ⟨h2osc, _⟩⟩, _, _⟩ :=
    UnifiedOrganIntegrationAndGroundingLaws.autonomous_freeroll_thought_threeway_agency_and_detached_world_viability.{0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨hnorm, hode, henergy, hgt, hlt⟩ := h2osc r₁ r₂ g₁ g₂ hr₁ hr₂
  exact ⟨hnorm, hode, henergy,
    fun h => (hgt h).1, fun h => (hgt h).2.1, fun h => (hgt h).2.2.1, fun h => (hgt h).2.2.2,
    fun h => (hlt h).1, fun h => (hlt h).2.2.1, fun h => (hlt h).2.2.2⟩

/-- Positivity of both active coordinates `(q τ).re > 0` and `(q τ).imI > 0` for positive initial
amplitudes `0 < r₁, 0 < r₂`. -/
private lemma twoOsc_pos_coords_w23 {r₁ r₂ : ℝ} (hr₁ : 0 < r₁) (hr₂ : 0 < r₂)
    (g₁ g₂ τ : ℝ) :
    0 < (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).re ∧ 0 < (twoOscAmpQuatW23 r₁ r₂ g₁ g₂ τ).imI := by
  have hZp : 0 < RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpPartition r₁ r₂ g₁ g₂ τ := by
    unfold RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpPartition
    exact add_pos (mul_pos (sq_pos_of_pos hr₁) (Real.exp_pos _))
      (mul_pos (sq_pos_of_pos hr₂) (Real.exp_pos _))
  refine ⟨?_, ?_⟩
  · change 0 < r₁ * Real.exp (τ * g₁) /
      Real.sqrt (RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpPartition r₁ r₂ g₁ g₂ τ)
    exact div_pos (mul_pos hr₁ (Real.exp_pos _)) (Real.sqrt_pos.mpr hZp)
  · change 0 < r₂ * Real.exp (τ * g₂) /
      Real.sqrt (RestingRingWinnerTakeAllAndRivalCancellation.twoOscAmpPartition r₁ r₂ g₁ g₂ τ)
    exact div_pos (mul_pos hr₂ (Real.exp_pos _)) (Real.sqrt_pos.mpr hZp)

/-- Direct named extraction of Wave 21 `runnerUpContrast` monotonicity, limit, and `contrastHaltTime`
laws along `twoOscAmpQuat` (`0 < r₁, 0 < r₂, c₂ < c₁`) with zero duplicate re-proving. -/
private lemma twoOsc_contrast_core_w23 {r₁ r₂ c₁ c₂ : ℝ}
    (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (hc : c₂ < c₁) :
    TwoOscContrastPack r₁ r₂ c₁ c₂ := by
  obtain ⟨_, _, hpartC, _⟩ :=
    FluentRoleBoundSpeechAndEpisodicReturn.runner_up_contrast_halting_and_bath_invariance
  obtain ⟨_, _, _, _, _, _, hmono, hlim, hhalt⟩ := hpartC r₁ r₂ c₁ c₂ hr₁ hr₂ hc
  exact ⟨hmono, hlim,
    fun c_min hc0 hc1 => (hhalt c_min hc0 hc1).1,
    fun c_min hc0 hc1 => (hhalt c_min hc0 hc1).2.1,
    fun c_min hc0 hc1 => (hhalt c_min hc0 hc1).2.2.1⟩

end SharedRootedWrappers

/-! ============================================================================
    SECTION 1 — THEOREM 1: SCALAR ISOTROPIC WEIGHT DECAY VS. LOCAL PER-BLOCK
    SPECTRAL SATURATION UNDER TWO-FREQUENCY SKEW + COUPLED MSE-EP VS. LINEAR
    REWARD FLOWS (`d442 B1` / `MOUTH-3`)
    ============================================================================ -/

section IsotropicDecayVsLocalSaturation

/-- Equilibrium recurrent loop gain `f / lam` under scalar isotropic weight decay `lam > 0`. -/
def isoLoopGain (f lam : ℝ) : ℝ := f / lam

/-- Equilibrium recurrent loop gain `f / (lam + γ)` under scalar isotropic decay `lam > 0`
plus intrinsic damping `γ ≥ 0`. -/
def dampedLoopGain (f lam γ : ℝ) : ℝ := f / (lam + γ)

/-- Exact global solution `g(t) = g* + (g₀ - g*) exp(-(lam + γ) t)` of the linear Hebbian-growth
vs. isotropic-decay ODE `dg/dt = f - (lam + γ) g`. -/
def recurrentGainTraj (f lam γ g₀ t : ℝ) : ℝ :=
  dampedLoopGain f lam γ + (g₀ - dampedLoopGain f lam γ) * Real.exp (-(lam + γ) * t)

/-- Local per-block spectral saturation (amplitude / spectral-norm cap `min g g_max`). -/
def cappedGain (g_max g : ℝ) : ℝ := min g g_max

/-- Self-limiting quadratic MSE-EP loss `(1/2) * ‖y - t‖²` on `EuclideanSpace ℝ (Fin D)`. -/
def mseLoss {D : ℕ} (t y : EuclideanSpace ℝ (Fin D)) : ℝ :=
  (1 / 2 : ℝ) * ‖y - t‖ ^ 2

/-- Unbounded linear reward loss `-⟪y, t⟫` on `EuclideanSpace ℝ (Fin D)`. -/
def linRewardLoss {D : ℕ} (t y : EuclideanSpace ℝ (Fin D)) : ℝ :=
  -(inner ℝ y t)

/-- Exact continuous-time gradient flow `y(s) = t + exp(-s) • (y₀ - t)` of `mseLoss t`
solving `dy/ds = -(y(s) - t)`. -/
def mseFlow {D : ℕ} (t y₀ : EuclideanSpace ℝ (Fin D)) (s : ℝ) : EuclideanSpace ℝ (Fin D) :=
  t + Real.exp (-s) • (y₀ - t)

/-- Exact continuous-time negative-gradient flow `y(s) = y₀ + s • t` of `linRewardLoss t`
solving `dy/ds = t`. -/
def linFlow {D : ℕ} (t y₀ : EuclideanSpace ℝ (Fin D)) (s : ℝ) : EuclideanSpace ℝ (Fin D) :=
  y₀ + s • t

private lemma dampedLoopGain_zero (f lam : ℝ) : dampedLoopGain f lam 0 = isoLoopGain f lam := by
  unfold dampedLoopGain isoLoopGain
  rw [add_zero]

private lemma recurrentGainTraj_ode {f lam γ : ℝ} (hlam : 0 < lam) (hγ : 0 ≤ γ) (g₀ : ℝ) :
    let g := recurrentGainTraj f lam γ g₀
    g 0 = g₀ ∧
    (∀ x : ℝ, f - (lam + γ) * x = 0 ↔ x = dampedLoopGain f lam γ) ∧
    (∀ t : ℝ, HasDerivAt g (f - (lam + γ) * g t) t) ∧
    Tendsto g atTop (nhds (dampedLoopGain f lam γ)) := by
  have hden : 0 < lam + γ := by linarith
  have hden_ne : lam + γ ≠ 0 := hden.ne'
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold recurrentGainTraj
    simp
  · intro x
    unfold dampedLoopGain
    constructor
    · intro h
      exact (eq_div_iff hden_ne).mpr (by linarith)
    · intro hx
      rw [hx, mul_div_cancel₀ _ hden_ne, sub_self]
  · intro t
    unfold recurrentGainTraj
    have hlin : HasDerivAt (fun τ : ℝ => -(lam + γ) * τ) (-(lam + γ)) t := by
      simpa using (hasDerivAt_id t).const_mul (-(lam + γ))
    have hexp : HasDerivAt (fun τ : ℝ => Real.exp (-(lam + γ) * τ))
        (Real.exp (-(lam + γ) * t) * (-(lam + γ))) t := hlin.exp
    have hmul := hexp.const_mul (g₀ - dampedLoopGain f lam γ)
    have hadd := (hasDerivAt_const t (dampedLoopGain f lam γ)).add hmul
    convert hadd using 1
    have hfg : (lam + γ) * dampedLoopGain f lam γ = f := by
      unfold dampedLoopGain
      exact mul_div_cancel₀ _ hden_ne
    linear_combination -hfg
  · unfold recurrentGainTraj
    have hlin : Tendsto (fun t : ℝ => -(lam + γ) * t) atTop atBot :=
      Tendsto.const_mul_atTop_of_neg (neg_lt_zero.mpr hden) tendsto_id
    have hexp0 : Tendsto (fun t : ℝ => Real.exp (-(lam + γ) * t)) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp hlin
    have hmul0 : Tendsto (fun t : ℝ => (g₀ - dampedLoopGain f lam γ) * Real.exp (-(lam + γ) * t))
        atTop (nhds 0) := by
      simpa using hexp0.const_mul (g₀ - dampedLoopGain f lam γ)
    simpa using tendsto_const_nhds.add hmul0

/-- Exact two-way `↔` characterization of feasibility for scalar isotropic weight decay `lam > 0`
in the damped (`γ ≥ 0`) two-block recurrent mouth. -/
private lemma damped_iso_feasible_iff {f_fill f_rare g_min g_crit γ : ℝ}
    (hfr : 0 < f_rare) (hgm : 0 < g_min) (hgc : 0 < g_crit) (hγ : 0 ≤ γ) :
    (∃ lam : ℝ, 0 < lam ∧ dampedLoopGain f_fill lam γ < g_crit ∧
        g_min ≤ dampedLoopGain f_rare lam γ) ↔
      (f_fill * g_min < f_rare * g_crit ∧ γ * g_min < f_rare) := by
  constructor
  · rintro ⟨lam, hlam, hfill, hrare⟩
    have hden : 0 < lam + γ := by linarith
    unfold dampedLoopGain at hfill hrare
    have h1 : f_fill < g_crit * (lam + γ) := (div_lt_iff₀ hden).mp hfill
    have h2 : g_min * (lam + γ) ≤ f_rare := (le_div_iff₀ hden).mp hrare
    exact ⟨by nlinarith, by nlinarith⟩
  · rintro ⟨hskew, hγb⟩
    refine ⟨f_rare / g_min - γ, ?_, ?_, ?_⟩
    · have hlt : γ < f_rare / g_min := (lt_div_iff₀ hgm).mpr hγb
      linarith
    · unfold dampedLoopGain
      have hsum : f_rare / g_min - γ + γ = f_rare / g_min := by ring
      rw [hsum]
      have hpos : 0 < f_rare / g_min := div_pos hfr hgm
      rw [div_lt_iff₀ hpos]
      have hmul : g_crit * (f_rare / g_min) = (f_rare * g_crit) / g_min := by ring
      rw [hmul, lt_div_iff₀ hgm]
      exact hskew
    · unfold dampedLoopGain
      have hsum : f_rare / g_min - γ + γ = f_rare / g_min := by ring
      rw [hsum, div_div_eq_mul_div, mul_div_cancel_left₀ _ hfr.ne']

/-- Exact two-way `↔` characterization of feasibility for undamped scalar isotropic decay `lam > 0`. -/
private lemma undamped_iso_feasible_iff {f_fill f_rare g_min g_crit : ℝ}
    (hfr : 0 < f_rare) (hgm : 0 < g_min) (hgc : 0 < g_crit) :
    (∃ lam : ℝ, 0 < lam ∧ isoLoopGain f_fill lam < g_crit ∧
        g_min ≤ isoLoopGain f_rare lam) ↔
      f_fill * g_min < f_rare * g_crit := by
  have hd := damped_iso_feasible_iff (f_fill := f_fill) hfr hgm hgc le_rfl
  simp only [dampedLoopGain_zero, zero_mul, hfr, and_true] at hd
  exact hd

/-- Ratio form of the undamped two-frequency skew boundary `f_fill / f_rare < g_crit / g_min`. -/
private lemma skew_ratio_iff {f_fill f_rare g_min g_crit : ℝ}
    (hfr : 0 < f_rare) (hgm : 0 < g_min) :
    f_fill * g_min < f_rare * g_crit ↔ f_fill / f_rare < g_crit / g_min := by
  rw [div_lt_div_iff₀ hfr hgm, mul_comm g_crit f_rare]

/-- Subcritical Stuart–Landau silence lemma: whenever `μ < 0` and `s > 0`, `radialRate μ 0 s ρ < 0`
for all `ρ > 0`, slope at `0` is `2 * μ < 0`, and EVERY radial solution on `[0, ∞)` with `0 ≤ ρ 0`
obeys global exponential decay `0 ≤ ρ t ≤ ρ 0 * exp (2 * μ * t) → 0` (via `PacemakerCycle.below_fold_rests`). -/
private lemma subcritical_stuart_landau_silence {μ s : ℝ} (hμ : μ < 0) (hs : 0 < s) :
    (∀ ρ : ℝ, 0 < ρ → PacemakerCycle.radialRate μ 0 s ρ < 0) ∧
    (HasDerivAt (PacemakerCycle.radialRate μ 0 s) (2 * μ) 0 ∧ 2 * μ < 0) ∧
    (∀ (ρ : ℝ → ℝ),
      (∀ t : ℝ, 0 ≤ t → HasDerivWithinAt ρ (PacemakerCycle.radialRate μ 0 s (ρ t)) (Set.Ici 0) t) →
      0 ≤ ρ 0 →
      (∀ t : ℝ, 0 ≤ t → 0 ≤ ρ t ∧ ρ t ≤ ρ 0 * Real.exp (2 * μ * t)) ∧
      Tendsto ρ atTop (nhds 0)) := by
  refine ⟨?_, ⟨PacemakerCycle.radial_deriv_at_zero μ 0 s, by linarith⟩, ?_⟩
  · intro ρ hρ
    rw [PacemakerCycle.radialRate_eq]
    have hsq : 0 < s * ρ ^ 2 := mul_pos hs (sq_pos_of_pos hρ)
    nlinarith
  · intro ρ hρ h0
    have hμfold : μ < -((0 : ℝ) ^ 2 / (4 * s)) := by simp [hμ]
    have hrest := PacemakerCycle.below_fold_rests hs hμfold hρ h0
    have hbound : ∀ t : ℝ, 0 ≤ t → 0 ≤ ρ t ∧ ρ t ≤ ρ 0 * Real.exp (2 * μ * t) := by
      intro t ht
      have hbt := hrest.2 t ht
      have hexp : -(2 * -(μ + (0 : ℝ) ^ 2 / (4 * s)) * t) = 2 * μ * t := by ring
      rw [hexp] at hbt
      exact hbt
    refine ⟨hbound, ?_⟩
    have hlim_hi : Tendsto (fun t : ℝ => ρ 0 * Real.exp (2 * μ * t)) atTop (nhds 0) := by
      have hlin : Tendsto (fun t : ℝ => (2 * μ) * t) atTop atBot :=
        Tendsto.const_mul_atTop_of_neg (by linarith) tendsto_id
      simpa using (Real.tendsto_exp_atBot.comp hlin).const_mul (ρ 0)
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim_hi
      (eventually_ge_atTop (0 : ℝ) |>.mono fun t ht => (hbound t ht).1)
      (eventually_ge_atTop (0 : ℝ) |>.mono fun t ht => (hbound t ht).2)

/-- Supercritical Stuart–Landau limit-cycle lemma: whenever `0 < μ` and `0 < s`, rest is Hopf-unstable
with slope `2 * μ > 0`, `rhoPlus μ 0 s > 0`, `PacemakerCycle.cycleOsc` is a genuine orbit of
`SpineStuartLandau.slCanonFlow`, and the limit cycle is linearly orbitally stable (`slope < 0`). -/
private lemma supercritical_stuart_landau_cycle {μ s ω c φ₀ : ℝ} (hμ : 0 < μ) (hs : 0 < s) :
    (HasDerivAt (PacemakerCycle.radialRate μ 0 s) (2 * μ) 0 ∧ 0 < 2 * μ) ∧
    0 < PacemakerCycle.rhoPlus μ 0 s ∧
    (HasDerivAt (PacemakerCycle.radialRate μ 0 s)
        (-2 * PacemakerCycle.rhoPlus μ 0 s * Real.sqrt ((0 : ℝ) ^ 2 + 4 * μ * s))
        (PacemakerCycle.rhoPlus μ 0 s) ∧
      -2 * PacemakerCycle.rhoPlus μ 0 s * Real.sqrt ((0 : ℝ) ^ 2 + 4 * μ * s) < 0) ∧
    (∀ t : ℝ,
      HasDerivAt (fun τ => SpineStuartLandau.cart
        (PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus μ 0 s) φ₀ τ))
        (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => ω) (fun _ => c)
          (fun _ => μ) (fun _ => 0) (fun _ => s)
          (fun _ : Fin 1 =>
            PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus μ 0 s) φ₀ t) 0) t) := by
  have hDpos : 0 < (0 : ℝ) ^ 2 + 4 * μ * s := by nlinarith
  refine ⟨⟨PacemakerCycle.radial_deriv_at_zero μ 0 s, by linarith⟩,
    PacemakerCycle.rhoPlus_pos hs (Or.inl hμ),
    ⟨PacemakerCycle.radial_deriv_at_plus hs hDpos.le,
     PacemakerCycle.cycle_linearly_stable hs hDpos (Or.inl hμ)⟩,
    fun t => PacemakerCycle.cycle_orbit hs hDpos.le (Or.inl hμ) φ₀ t⟩

/-- Exact Fréchet derivative, directional derivative, stationarity, bounded gradient-flow
convergence, AND direct Stuart–Landau global subcriticality for quadratic MSE-EP loss. -/
private lemma mseLoss_and_subcritical_flow {D : ℕ} (t : EuclideanSpace ℝ (Fin D)) :
    (∀ y : EuclideanSpace ℝ (Fin D),
      0 ≤ mseLoss t y ∧
      (mseLoss t y = 0 ↔ y = t) ∧
      HasFDerivAt (mseLoss t) (innerSL ℝ (y - t)) y ∧
      (innerSL ℝ (y - t) = (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) ↔ y = t) ∧
      (∀ v : EuclideanSpace ℝ (Fin D),
        HasDerivAt (fun α : ℝ => mseLoss t (y + α • v)) (inner ℝ (y - t) v) 0)) ∧
    HasFDerivAt (mseLoss t) (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) t ∧
    (∀ y₀ : EuclideanSpace ℝ (Fin D),
      mseFlow t y₀ 0 = y₀ ∧
      (∀ s : ℝ, HasDerivAt (mseFlow t y₀) (-(mseFlow t y₀ s - t)) s) ∧
      (∀ s : ℝ, mseLoss t (mseFlow t y₀ s) = Real.exp (-2 * s) * mseLoss t y₀) ∧
      (∀ s : ℝ, 0 ≤ s → ‖mseFlow t y₀ s‖ ≤ ‖t‖ + ‖y₀ - t‖) ∧
      Tendsto (fun s : ℝ => mseLoss t (mseFlow t y₀ s)) atTop (nhds 0) ∧
      Tendsto (mseFlow t y₀) atTop (nhds t) ∧
      (∀ (g_crit lam s_sl : ℝ), 0 < g_crit → (‖t‖ + ‖y₀ - t‖) / g_crit < lam → 0 < s_sl →
        ∀ s : ℝ, 0 ≤ s →
          isoLoopGain ‖mseFlow t y₀ s‖ lam < g_crit ∧
          ∀ ρ : ℝ, 0 < ρ →
            PacemakerCycle.radialRate (isoLoopGain ‖mseFlow t y₀ s‖ lam - g_crit) 0 s_sl ρ < 0)) := by
  have hfderiv : ∀ y : EuclideanSpace ℝ (Fin D), HasFDerivAt (mseLoss t) (innerSL ℝ (y - t)) y := by
    intro y
    have hsub : HasFDerivAt (fun z : EuclideanSpace ℝ (Fin D) => z - t)
        (ContinuousLinearMap.id ℝ (EuclideanSpace ℝ (Fin D))) y :=
      (hasFDerivAt_id (𝕜 := ℝ) y).sub_const t
    have hmul := hsub.norm_sq.const_mul (1 / 2 : ℝ)
    convert hmul using 1
    ext v
    simp only [ContinuousLinearMap.smul_apply, ContinuousLinearMap.comp_apply,
      ContinuousLinearMap.id_apply, smul_eq_mul]
    ring
  refine ⟨fun y => ?_, ?_, fun y₀ => ?_⟩
  · refine ⟨?_, ?_, hfderiv y, ?_, fun v => ?_⟩
    · unfold mseLoss; positivity
    · unfold mseLoss
      constructor
      · intro h
        have hsq : ‖y - t‖ ^ 2 = 0 := by linarith
        exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hsq))
      · intro h; rw [h, sub_self, norm_zero]; norm_num
    · constructor
      · intro h0
        have happ : inner ℝ (y - t) (y - t) = 0 := by
          have h := congrArg (fun f : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ => f (y - t)) h0
          simpa only [innerSL_apply_apply, ContinuousLinearMap.zero_apply] using h
        rw [real_inner_self_eq_norm_sq] at happ
        exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp happ))
      · intro h
        rw [h, sub_self]
        ext v
        simp
    · have hcurve : HasDerivAt (fun α : ℝ => y + α • v) v 0 := by
        have h1 : HasDerivAt (fun α : ℝ => α • v) ((1 : ℝ) • v) 0 :=
          (hasDerivAt_id (0 : ℝ)).smul_const v
        have hadd := (hasDerivAt_const (0 : ℝ) y).add h1
        convert hadd using 1
        simp
      have hcomp := (hfderiv (y + (0 : ℝ) • v)).comp_hasDerivAt (0 : ℝ) hcurve
      simpa only [Function.comp_def, zero_smul, add_zero, innerSL_apply_apply] using hcomp
  · have ht := hfderiv t
    rw [sub_self] at ht
    convert ht using 1
    ext v
    simp
  · have hbound : ∀ s : ℝ, 0 ≤ s → ‖mseFlow t y₀ s‖ ≤ ‖t‖ + ‖y₀ - t‖ := fun s hs => by
      unfold mseFlow
      have hexp_le : Real.exp (-s) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
      calc ‖t + Real.exp (-s) • (y₀ - t)‖
          ≤ ‖t‖ + ‖Real.exp (-s) • (y₀ - t)‖ := norm_add_le _ _
        _ = ‖t‖ + Real.exp (-s) * ‖y₀ - t‖ := by
            rw [norm_smul, Real.norm_of_nonneg (Real.exp_pos _).le]
        _ ≤ ‖t‖ + 1 * ‖y₀ - t‖ := by nlinarith [norm_nonneg (y₀ - t)]
        _ = ‖t‖ + ‖y₀ - t‖ := by ring
    refine ⟨by simp [mseFlow], fun s => ?_, fun s => ?_, hbound, ?_, ?_, ?_⟩
    · unfold mseFlow
      have hexp : HasDerivAt (fun τ : ℝ => Real.exp (-τ)) (-Real.exp (-s)) s := by
        simpa using ((hasDerivAt_id s).neg).exp
      have hsmul : HasDerivAt (fun τ : ℝ => Real.exp (-τ) • (y₀ - t))
          ((-Real.exp (-s)) • (y₀ - t)) s := hexp.smul_const (y₀ - t)
      have hadd := (hasDerivAt_const s t).add hsmul
      convert hadd using 1
      simp only [zero_add, add_sub_cancel_left, neg_smul]
    · unfold mseLoss mseFlow
      rw [add_sub_cancel_left, norm_smul, Real.norm_of_nonneg (Real.exp_pos _).le, mul_pow,
        ← Real.exp_nat_mul]
      have h2 : ((2 : ℕ) : ℝ) * (-s) = -2 * s := by push_cast; ring
      rw [h2]
      ring
    · have hfun : (fun s : ℝ => mseLoss t (mseFlow t y₀ s)) =
          fun s : ℝ => Real.exp (-2 * s) * mseLoss t y₀ := funext fun s => by
        unfold mseLoss mseFlow
        rw [add_sub_cancel_left, norm_smul, Real.norm_of_nonneg (Real.exp_pos _).le, mul_pow,
          ← Real.exp_nat_mul]
        have h2 : ((2 : ℕ) : ℝ) * (-s) = -2 * s := by push_cast; ring
        rw [h2]
        ring
      rw [hfun]
      have hlin : Tendsto (fun s : ℝ => (-2 : ℝ) * s) atTop atBot :=
        Tendsto.const_mul_atTop_of_neg (by norm_num) tendsto_id
      simpa using (Real.tendsto_exp_atBot.comp hlin).mul_const (mseLoss t y₀)
    · unfold mseFlow
      have hexp : Tendsto (fun s : ℝ => Real.exp (-s)) atTop (nhds 0) :=
        Real.tendsto_exp_atBot.comp (tendsto_neg_atTop_atBot.comp tendsto_id)
      have hsmul : Tendsto (fun s : ℝ => Real.exp (-s) • (y₀ - t)) atTop (nhds 0) := by
        simpa using hexp.smul_const (y₀ - t)
      simpa using tendsto_const_nhds.add hsmul
    · intro g_crit lam s_sl hgc hlam hs_sl s hs
      have hnn : 0 ≤ (‖t‖ + ‖y₀ - t‖) / g_crit :=
        div_nonneg (add_nonneg (norm_nonneg _) (norm_nonneg _)) hgc.le
      have hlam_pos : 0 < lam := lt_of_le_of_lt hnn hlam
      have hmul : ‖t‖ + ‖y₀ - t‖ < lam * g_crit := by
        have h1 := (div_lt_iff₀ hgc).mp hlam
        linarith
      have hgain_lt : isoLoopGain ‖mseFlow t y₀ s‖ lam < g_crit := by
        unfold isoLoopGain
        rw [div_lt_iff₀ hlam_pos]
        linarith [hbound s hs]
      exact ⟨hgain_lt, (subcritical_stuart_landau_silence (sub_neg.mpr hgain_lt) hs_sl).1⟩

/-- Exact constant non-vanishing Fréchet derivative, unbounded linear gradient-flow blowup,
DIRECT supercritical `slCanonFlow` runaway for EVERY `lam > 0`, AND global subcritical rescue via
local `cappedGain` for linear reward loss `linRewardLoss t y = -⟪y, t⟫`. -/
private lemma linRewardLoss_and_supercritical_runaway {D : ℕ} (t : EuclideanSpace ℝ (Fin D)) :
    (∀ y : EuclideanSpace ℝ (Fin D),
      HasFDerivAt (linRewardLoss t) (innerSL ℝ (-t)) y ∧
      (∀ v : EuclideanSpace ℝ (Fin D),
        HasDerivAt (fun α : ℝ => linRewardLoss t (y + α • v)) (inner ℝ (-t) v) 0)) ∧
    (t ≠ 0 →
      innerSL ℝ (-t) ≠ (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) ∧
      HasDerivAt (fun α : ℝ => linRewardLoss t (t + α • t)) (-(‖t‖ ^ 2)) 0 ∧
      -(‖t‖ ^ 2) < 0 ∧
      (∀ y₀ : EuclideanSpace ℝ (Fin D),
        linFlow t y₀ 0 = y₀ ∧
        (∀ s : ℝ, HasDerivAt (linFlow t y₀) t s) ∧
        (∀ s : ℝ, linRewardLoss t (linFlow t y₀ s) = linRewardLoss t y₀ - s * ‖t‖ ^ 2) ∧
        Tendsto (fun s : ℝ => linRewardLoss t (linFlow t y₀ s)) atTop atBot ∧
        Tendsto (fun s : ℝ => ‖linFlow t y₀ s‖) atTop atTop ∧
        (∀ (lam g_crit g_max s_sl ω c φ₀ : ℝ),
          0 < lam → 0 < g_crit → g_max < g_crit → 0 < s_sl →
          (∃ s₀ : ℝ, 0 ≤ s₀ ∧ ∀ s : ℝ, s₀ ≤ s →
            let g_lin := isoLoopGain ‖linFlow t y₀ s‖ lam
            g_crit < g_lin ∧
            (HasDerivAt (PacemakerCycle.radialRate (g_lin - g_crit) 0 s_sl)
                (2 * (g_lin - g_crit)) 0 ∧ 0 < 2 * (g_lin - g_crit)) ∧
            0 < PacemakerCycle.rhoPlus (g_lin - g_crit) 0 s_sl ∧
            (∀ τ_sl : ℝ,
              HasDerivAt (fun τ => SpineStuartLandau.cart
                (PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus (g_lin - g_crit) 0 s_sl) φ₀ τ))
                (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => ω) (fun _ => c)
                  (fun _ => g_lin - g_crit) (fun _ => 0) (fun _ => s_sl)
                  (fun _ : Fin 1 =>
                    PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus (g_lin - g_crit) 0 s_sl) φ₀ τ_sl)
                  0) τ_sl)) ∧
          (∀ s : ℝ,
            let g_cap := cappedGain g_max (isoLoopGain ‖linFlow t y₀ s‖ lam)
            g_cap ≤ g_max ∧ g_cap < g_crit ∧
            ∀ ρ : ℝ, 0 < ρ → PacemakerCycle.radialRate (g_cap - g_crit) 0 s_sl ρ < 0)))) := by
  have heq_fun : linRewardLoss t = fun y => (innerSL ℝ (-t)) y := by
    funext y
    unfold linRewardLoss
    simp [real_inner_comm]
  have hfderiv : ∀ y : EuclideanSpace ℝ (Fin D), HasFDerivAt (linRewardLoss t) (innerSL ℝ (-t)) y := by
    intro y
    rw [heq_fun]
    exact (innerSL ℝ (-t)).hasFDerivAt
  refine ⟨fun y => ⟨hfderiv y, fun v => ?_⟩, fun ht => ?_⟩
  · have hcurve : HasDerivAt (fun α : ℝ => y + α • v) v 0 := by
      have h1 : HasDerivAt (fun α : ℝ => α • v) ((1 : ℝ) • v) 0 :=
        (hasDerivAt_id (0 : ℝ)).smul_const v
      have hadd := (hasDerivAt_const (0 : ℝ) y).add h1
      convert hadd using 1
      simp
    have hcomp := (hfderiv (y + (0 : ℝ) • v)).comp_hasDerivAt (0 : ℝ) hcurve
    simpa only [Function.comp_def, innerSL_apply_apply] using hcomp
  · have hnt : 0 < ‖t‖ := norm_pos_iff.mpr ht
    have hnsq : 0 < ‖t‖ ^ 2 := sq_pos_of_pos hnt
    have hne0 : innerSL ℝ (-t) ≠ (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) := by
      intro h0
      have happ : inner ℝ (-t) t = 0 := by
        have h := congrArg (fun f : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ => f t) h0
        simpa only [innerSL_apply_apply, ContinuousLinearMap.zero_apply] using h
      rw [inner_neg_left, real_inner_self_eq_norm_sq] at happ
      linarith
    have hdir : HasDerivAt (fun α : ℝ => linRewardLoss t (t + α • t)) (-(‖t‖ ^ 2)) 0 := by
      have hcurve : HasDerivAt (fun α : ℝ => t + α • t) t 0 := by
        have h1 : HasDerivAt (fun α : ℝ => α • t) ((1 : ℝ) • t) 0 :=
          (hasDerivAt_id (0 : ℝ)).smul_const t
        have hadd := (hasDerivAt_const (0 : ℝ) t).add h1
        convert hadd using 1
        simp
      have hc := (hfderiv (t + (0 : ℝ) • t)).comp_hasDerivAt (0 : ℝ) hcurve
      simpa only [Function.comp_def, innerSL_apply_apply, inner_neg_left,
        real_inner_self_eq_norm_sq] using hc
    refine ⟨hne0, hdir, by linarith, fun y₀ => ?_⟩
    have hloss : ∀ s : ℝ, linRewardLoss t (linFlow t y₀ s) = linRewardLoss t y₀ - s * ‖t‖ ^ 2 := by
      intro s
      unfold linRewardLoss linFlow
      rw [inner_add_left, real_inner_smul_left, real_inner_self_eq_norm_sq]
      ring
    have hlow : ∀ s : ℝ, 0 ≤ s → s * ‖t‖ - ‖y₀‖ ≤ ‖linFlow t y₀ s‖ := fun s hs => by
      unfold linFlow
      have htri := norm_sub_norm_le (s • t) (-y₀)
      rw [sub_neg_eq_add, add_comm, norm_neg, norm_smul, Real.norm_of_nonneg hs] at htri
      exact htri
    refine ⟨by simp [linFlow], fun s => ?_, hloss, ?_, ?_, ?_⟩
    · unfold linFlow
      have h1 : HasDerivAt (fun τ : ℝ => τ • t) ((1 : ℝ) • t) s :=
        (hasDerivAt_id s).smul_const t
      have hadd := (hasDerivAt_const s y₀).add h1
      convert hadd using 1
      simp
    · rw [show (fun s : ℝ => linRewardLoss t (linFlow t y₀ s)) =
          fun s : ℝ => linRewardLoss t y₀ + (-(‖t‖ ^ 2)) * s from
        funext fun s => by rw [hloss s]; ring]
      have hmul : Tendsto (fun s : ℝ => (-(‖t‖ ^ 2)) * s) atTop atBot :=
        Tendsto.const_mul_atTop_of_neg (by linarith) tendsto_id
      exact tendsto_const_nhds.add_atBot hmul
    · have hlin : Tendsto (fun s : ℝ => s * ‖t‖ - ‖y₀‖) atTop atTop := by
        have h1 : Tendsto (fun s : ℝ => ‖t‖ * s) atTop atTop :=
          Tendsto.const_mul_atTop hnt tendsto_id
        have h2 : Tendsto (fun s : ℝ => s * ‖t‖) atTop atTop := by
          simpa [mul_comm] using h1
        exact h2.atTop_add tendsto_const_nhds
      exact tendsto_atTop_mono' atTop (eventually_ge_atTop (0 : ℝ) |>.mono hlow) hlin
    · intro lam g_crit g_max s_sl ω c φ₀ hlam hgc hgm_lt hs_sl
      refine ⟨?_, ?_⟩
      · set s₀ : ℝ := (lam * g_crit + ‖y₀‖ + 1) / ‖t‖
        have hs₀_nn : 0 ≤ s₀ := by
          apply div_nonneg _ hnt.le
          have h1 : 0 < lam * g_crit := mul_pos hlam hgc
          linarith [norm_nonneg y₀]
        refine ⟨s₀, hs₀_nn, fun s hs => ?_⟩
        have hs_nn : 0 ≤ s := le_trans hs₀_nn hs
        have hmul_s : lam * g_crit + ‖y₀‖ + 1 ≤ s * ‖t‖ := by
          have h1 := mul_le_mul_of_nonneg_right hs hnt.le
          have h2 : s₀ * ‖t‖ = lam * g_crit + ‖y₀‖ + 1 := div_mul_cancel₀ _ hnt.ne'
          linarith
        have hnorm_gt : lam * g_crit < ‖linFlow t y₀ s‖ := by
          linarith [hlow s hs_nn]
        have hgain_gt : g_crit < isoLoopGain ‖linFlow t y₀ s‖ lam := by
          unfold isoLoopGain
          rw [lt_div_iff₀ hlam]
          linarith
        have hsl := supercritical_stuart_landau_cycle (ω := ω) (c := c) (φ₀ := φ₀)
          (sub_pos.mpr hgain_gt) hs_sl
        exact ⟨hgain_gt, hsl.1, hsl.2.1, hsl.2.2.2⟩
      · intro s
        have hcap_le : cappedGain g_max (isoLoopGain ‖linFlow t y₀ s‖ lam) ≤ g_max := min_le_right _ _
        have hcap_lt : cappedGain g_max (isoLoopGain ‖linFlow t y₀ s‖ lam) < g_crit :=
          lt_of_le_of_lt hcap_le hgm_lt
        exact ⟨hcap_le, hcap_lt,
          (subcritical_stuart_landau_silence (sub_neg.mpr hcap_lt) hs_sl).1⟩

/-- Concrete MSE target unit vector `![1, 0]` in `EuclideanSpace ℝ (Fin 2)` for Theorem 1 Part `(d)`. -/
def mseWitnessTarget2 : EuclideanSpace ℝ (Fin 2) :=
  EuclideanSpace.single (0 : Fin 2) (1 : ℝ)

/-- **WAVE 23 THEOREM 1 (`.rooted` via `Foundation.Rung0.SpineStuartLandau.slCanonFlow` AND
`Foundation.Rung0.loheRHS`):**
Scalar Isotropic Weight Decay vs. Local Per-Block Spectral Saturation Under Two-Frequency Skew
(with Direct Stuart–Landau & `loheRHS` Coupling) + Spine-Coupled Self-Limiting Quadratic MSE-EP
vs. Unbounded Linear Reward (`d442 B1` / `MOUTH-3`). -/
theorem isotropic_decay_vs_local_spectral_saturation_skew_impossibility :
    -- (a) Hebbian-decay ODE global equilibrium + exact two-way ↔ scalar isotropic decay impossibility
    ((∀ (f lam γ g₀ : ℝ), 0 < lam → 0 ≤ γ →
        let g := recurrentGainTraj f lam γ g₀
        g 0 = g₀ ∧
        (∀ x : ℝ, f - (lam + γ) * x = 0 ↔ x = dampedLoopGain f lam γ) ∧
        (∀ t : ℝ, HasDerivAt g (f - (lam + γ) * g t) t) ∧
        Tendsto g atTop (nhds (dampedLoopGain f lam γ))) ∧
     (∀ (f_fill f_rare g_min g_crit : ℝ),
        0 < f_fill → 0 < f_rare → 0 < g_min → 0 < g_crit →
        0 < f_fill / f_rare ∧
        ((∃ lam : ℝ, 0 < lam ∧ isoLoopGain f_fill lam < g_crit ∧ g_min ≤ isoLoopGain f_rare lam) ↔
          f_fill * g_min < f_rare * g_crit) ∧
        ((∃ lam : ℝ, 0 < lam ∧ isoLoopGain f_fill lam < g_crit ∧ g_min ≤ isoLoopGain f_rare lam) ↔
          f_fill / f_rare < g_crit / g_min) ∧
        (∀ γ : ℝ, 0 ≤ γ →
          ((∃ lam : ℝ, 0 < lam ∧ dampedLoopGain f_fill lam γ < g_crit ∧
              g_min ≤ dampedLoopGain f_rare lam γ) ↔
            (f_fill * g_min < f_rare * g_crit ∧ γ * g_min < f_rare))) ∧
        (f_rare * g_crit ≤ f_fill * g_min →
          (∀ lam : ℝ, 0 < lam → g_crit ≤ isoLoopGain f_fill lam ∨ isoLoopGain f_rare lam < g_min) ∧
          (∀ lam γ : ℝ, 0 < lam → 0 ≤ γ →
            g_crit ≤ dampedLoopGain f_fill lam γ ∨ dampedLoopGain f_rare lam γ < g_min)))) ∧
    -- (b) Direct Stuart-Landau (slCanonFlow/radialRate) & loheRHS spine coupling + local cap escape
    ((∀ (g_fill g_crit s : ℝ), g_fill < g_crit → 0 < s →
        let μ_fill := g_fill - g_crit
        μ_fill < 0 ∧
        (∀ ρ : ℝ, 0 < ρ → PacemakerCycle.radialRate μ_fill 0 s ρ < 0) ∧
        (HasDerivAt (PacemakerCycle.radialRate μ_fill 0 s) (2 * μ_fill) 0 ∧ 2 * μ_fill < 0) ∧
        (∀ (ρ : ℝ → ℝ),
          (∀ t : ℝ, 0 ≤ t →
            HasDerivWithinAt ρ (PacemakerCycle.radialRate μ_fill 0 s (ρ t)) (Set.Ici 0) t) →
          0 ≤ ρ 0 →
          (∀ t : ℝ, 0 ≤ t → 0 ≤ ρ t ∧ ρ t ≤ ρ 0 * Real.exp (2 * μ_fill * t)) ∧
          Tendsto ρ atTop (nhds 0))) ∧
     (∀ (g_rare g_min s ω c φ₀ r₁ r₂ : ℝ), g_min < g_rare → 0 < s → 0 < r₁ → 0 < r₂ →
        let μ_rare := g_rare - g_min
        let q := twoOscAmpQuatW23 r₁ r₂ g_rare g_min
        0 < μ_rare ∧
        (HasDerivAt (PacemakerCycle.radialRate μ_rare 0 s) (2 * μ_rare) 0 ∧ 0 < 2 * μ_rare) ∧
        0 < PacemakerCycle.rhoPlus μ_rare 0 s ∧
        (HasDerivAt (PacemakerCycle.radialRate μ_rare 0 s)
            (-2 * PacemakerCycle.rhoPlus μ_rare 0 s * Real.sqrt ((0 : ℝ) ^ 2 + 4 * μ_rare * s))
            (PacemakerCycle.rhoPlus μ_rare 0 s) ∧
          -2 * PacemakerCycle.rhoPlus μ_rare 0 s * Real.sqrt ((0 : ℝ) ^ 2 + 4 * μ_rare * s) < 0) ∧
        (∀ t : ℝ,
          HasDerivAt (fun τ => SpineStuartLandau.cart
            (PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus μ_rare 0 s) φ₀ τ))
            (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => ω) (fun _ => c)
              (fun _ => μ_rare) (fun _ => 0) (fun _ => s)
              (fun _ : Fin 1 =>
                PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus μ_rare 0 s) φ₀ t) 0) t) ∧
        (∀ τ : ℝ, ‖q τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuatW23 ![g_rare, g_min, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW23 g_rare g_min (q t))
          (-(‖loheRHS (q τ) (-diagDriveQuatW23 ![g_rare, g_min, 0, 0] (q τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuatW23 ![g_rare, g_min, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        Tendsto (fun τ : ℝ => (q τ).re) atTop (nhds 1) ∧
        Tendsto (fun τ : ℝ => (q τ).imI) atTop (nhds 0)) ∧
     (∀ (g_ext g_min r₁ r₂ : ℝ), g_ext < g_min → 0 < r₁ → 0 < r₂ →
        let q := twoOscAmpQuatW23 r₁ r₂ g_ext g_min
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuatW23 ![g_ext, g_min, 0, 0] (q τ))) τ) ∧
        Tendsto (fun τ : ℝ => (q τ).re) atTop (nhds 0) ∧
        Tendsto (fun τ : ℝ => (q τ).imI) atTop (nhds 1)) ∧
     (∀ (g_min g_max g_crit f_rare f_fill s : ℝ),
        0 < g_min → g_min ≤ g_max → g_max < g_crit → 0 < f_rare → 0 < f_fill → 0 < s →
        let lam₁ := f_rare / g_min
        let gf_cap := cappedGain g_max (isoLoopGain f_fill lam₁)
        0 < lam₁ ∧
        0 < gf_cap ∧ gf_cap ≤ g_max ∧ gf_cap < g_crit ∧
        (∀ ρ : ℝ, 0 < ρ → PacemakerCycle.radialRate (gf_cap - g_crit) 0 s ρ < 0) ∧
        cappedGain g_max (isoLoopGain f_rare lam₁) = g_min) ∧
     (∀ (g_min g_max g_crit f_rare f_fill s ω c φ₀ r₁ r₂ : ℝ),
        0 < g_min → g_min < g_max → g_max < g_crit →
        0 < f_rare → 0 < f_fill → 0 < s → 0 < r₁ → 0 < r₂ →
        let g_mid := (g_min + g_max) / 2
        let lam_mid := f_rare / g_mid
        let gf_cap := cappedGain g_max (isoLoopGain f_fill lam_mid)
        let gr_cap := cappedGain g_max (isoLoopGain f_rare lam_mid)
        let q_rare := twoOscAmpQuatW23 r₁ r₂ gr_cap g_min
        0 < lam_mid ∧
        0 < gf_cap ∧ gf_cap ≤ g_max ∧ gf_cap < g_crit ∧
        (∀ ρ : ℝ, 0 < ρ → PacemakerCycle.radialRate (gf_cap - g_crit) 0 s ρ < 0) ∧
        gr_cap = g_mid ∧ g_min < gr_cap ∧
        0 < PacemakerCycle.rhoPlus (gr_cap - g_min) 0 s ∧
        (∀ t : ℝ,
          HasDerivAt (fun τ => SpineStuartLandau.cart
            (PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus (gr_cap - g_min) 0 s) φ₀ τ))
            (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => ω) (fun _ => c)
              (fun _ => gr_cap - g_min) (fun _ => 0) (fun _ => s)
              (fun _ : Fin 1 =>
                PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus (gr_cap - g_min) 0 s) φ₀ t) 0) t) ∧
        (∀ τ : ℝ, HasDerivAt q_rare
          (loheRHS (q_rare τ) (-diagDriveQuatW23 ![gr_cap, g_min, 0, 0] (q_rare τ))) τ) ∧
        Tendsto (fun τ : ℝ => (q_rare τ).re) atTop (nhds 1) ∧
        Tendsto (fun τ : ℝ => (q_rare τ).imI) atTop (nhds 0))) ∧
    -- (c) Spine-coupled self-limiting quadratic MSE-EP vs. unbounded linear reward runaway
    ((∀ {D : ℕ} (t : EuclideanSpace ℝ (Fin D)),
        (∀ y : EuclideanSpace ℝ (Fin D),
          0 ≤ mseLoss t y ∧
          (mseLoss t y = 0 ↔ y = t) ∧
          HasFDerivAt (mseLoss t) (innerSL ℝ (y - t)) y ∧
          (innerSL ℝ (y - t) = (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) ↔ y = t) ∧
          (∀ v : EuclideanSpace ℝ (Fin D),
            HasDerivAt (fun α : ℝ => mseLoss t (y + α • v)) (inner ℝ (y - t) v) 0)) ∧
        HasFDerivAt (mseLoss t) (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) t ∧
        (∀ y₀ : EuclideanSpace ℝ (Fin D),
          mseFlow t y₀ 0 = y₀ ∧
          (∀ s : ℝ, HasDerivAt (mseFlow t y₀) (-(mseFlow t y₀ s - t)) s) ∧
          (∀ s : ℝ, mseLoss t (mseFlow t y₀ s) = Real.exp (-2 * s) * mseLoss t y₀) ∧
          (∀ s : ℝ, 0 ≤ s → ‖mseFlow t y₀ s‖ ≤ ‖t‖ + ‖y₀ - t‖) ∧
          Tendsto (fun s : ℝ => mseLoss t (mseFlow t y₀ s)) atTop (nhds 0) ∧
          Tendsto (mseFlow t y₀) atTop (nhds t) ∧
          (∀ (g_crit lam s_sl : ℝ), 0 < g_crit → (‖t‖ + ‖y₀ - t‖) / g_crit < lam → 0 < s_sl →
            ∀ s : ℝ, 0 ≤ s →
              isoLoopGain ‖mseFlow t y₀ s‖ lam < g_crit ∧
              ∀ ρ : ℝ, 0 < ρ →
                PacemakerCycle.radialRate (isoLoopGain ‖mseFlow t y₀ s‖ lam - g_crit) 0 s_sl ρ < 0))) ∧
     (∀ {D : ℕ} (t : EuclideanSpace ℝ (Fin D)),
        (∀ y : EuclideanSpace ℝ (Fin D),
          HasFDerivAt (linRewardLoss t) (innerSL ℝ (-t)) y ∧
          (∀ v : EuclideanSpace ℝ (Fin D),
            HasDerivAt (fun α : ℝ => linRewardLoss t (y + α • v)) (inner ℝ (-t) v) 0)) ∧
        (t ≠ 0 →
          innerSL ℝ (-t) ≠ (0 : EuclideanSpace ℝ (Fin D) →L[ℝ] ℝ) ∧
          HasDerivAt (fun α : ℝ => linRewardLoss t (t + α • t)) (-(‖t‖ ^ 2)) 0 ∧
          -(‖t‖ ^ 2) < 0 ∧
          (∀ y₀ : EuclideanSpace ℝ (Fin D),
            linFlow t y₀ 0 = y₀ ∧
            (∀ s : ℝ, HasDerivAt (linFlow t y₀) t s) ∧
            (∀ s : ℝ, linRewardLoss t (linFlow t y₀ s) = linRewardLoss t y₀ - s * ‖t‖ ^ 2) ∧
            Tendsto (fun s : ℝ => linRewardLoss t (linFlow t y₀ s)) atTop atBot ∧
            Tendsto (fun s : ℝ => ‖linFlow t y₀ s‖) atTop atTop ∧
            (∀ (lam g_crit g_max s_sl ω c φ₀ : ℝ),
              0 < lam → 0 < g_crit → g_max < g_crit → 0 < s_sl →
              (∃ s₀ : ℝ, 0 ≤ s₀ ∧ ∀ s : ℝ, s₀ ≤ s →
                let g_lin := isoLoopGain ‖linFlow t y₀ s‖ lam
                g_crit < g_lin ∧
                (HasDerivAt (PacemakerCycle.radialRate (g_lin - g_crit) 0 s_sl)
                    (2 * (g_lin - g_crit)) 0 ∧ 0 < 2 * (g_lin - g_crit)) ∧
                0 < PacemakerCycle.rhoPlus (g_lin - g_crit) 0 s_sl ∧
                (∀ τ_sl : ℝ,
                  HasDerivAt (fun τ => SpineStuartLandau.cart
                    (PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus (g_lin - g_crit) 0 s_sl) φ₀ τ))
                    (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => ω) (fun _ => c)
                      (fun _ => g_lin - g_crit) (fun _ => 0) (fun _ => s_sl)
                      (fun _ : Fin 1 =>
                        PacemakerCycle.cycleOsc ω c (PacemakerCycle.rhoPlus (g_lin - g_crit) 0 s_sl) φ₀ τ_sl)
                      0) τ_sl)) ∧
              (∀ s : ℝ,
                let g_cap := cappedGain g_max (isoLoopGain ‖linFlow t y₀ s‖ lam)
                g_cap ≤ g_max ∧ g_cap < g_crit ∧
                ∀ ρ : ℝ, 0 < ρ → PacemakerCycle.radialRate (g_cap - g_crit) 0 s_sl ρ < 0)))))) ∧
    -- (d) Concrete rational witness: f_fill = 5, f_rare = 1, g_min = 1/2, g_crit = 1, g_max = 4/5
    --     + Spine-coupled D = 2 MSE vs. linear-reward witness
    ((¬ ∃ lam : ℝ, 0 < lam ∧ isoLoopGain 5 lam < 1 ∧ (1 / 2 : ℝ) ≤ isoLoopGain 1 lam) ∧
     (∀ lam γ : ℝ, 0 < lam → 0 ≤ γ →
        ¬ (dampedLoopGain 5 lam γ < 1 ∧ (1 / 2 : ℝ) ≤ dampedLoopGain 1 lam γ)) ∧
     (isoLoopGain 1 2 = 1 / 2 ∧ isoLoopGain 5 2 = 5 / 2 ∧
        0 < PacemakerCycle.rhoPlus (isoLoopGain 5 2 - 1) 0 1 ∧
        (∀ t : ℝ,
          HasDerivAt (fun τ => SpineStuartLandau.cart
            (PacemakerCycle.cycleOsc 1 0 (PacemakerCycle.rhoPlus (isoLoopGain 5 2 - 1) 0 1) 0 τ))
            (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => 1) (fun _ => 0)
              (fun _ => isoLoopGain 5 2 - 1) (fun _ => 0) (fun _ => 1)
              (fun _ : Fin 1 =>
                PacemakerCycle.cycleOsc 1 0 (PacemakerCycle.rhoPlus (isoLoopGain 5 2 - 1) 0 1) 0 t)
              0) t)) ∧
     (cappedGain (4 / 5) (isoLoopGain 5 (20 / 13)) = 4 / 5 ∧
      cappedGain (4 / 5) (isoLoopGain 5 (20 / 13)) < 1 ∧
      (∀ ρ : ℝ, 0 < ρ →
        PacemakerCycle.radialRate (cappedGain (4 / 5) (isoLoopGain 5 (20 / 13)) - 1) 0 1 ρ < 0) ∧
      cappedGain (4 / 5) (isoLoopGain 1 (20 / 13)) = 13 / 20 ∧
      (1 / 2 : ℝ) < cappedGain (4 / 5) (isoLoopGain 1 (20 / 13)) ∧
      0 < PacemakerCycle.rhoPlus (cappedGain (4 / 5) (isoLoopGain 1 (20 / 13)) - 1 / 2) 0 1 ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 1 1 (13 / 20) (1 / 2) τ).re) atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 1 1 (13 / 20) (1 / 2) τ).imI) atTop (nhds 0)) ∧
     (mseWitnessTarget2 ≠ 0 ∧ ‖mseWitnessTarget2‖ = 1 ∧
      mseLoss mseWitnessTarget2 mseWitnessTarget2 = 0 ∧
      HasFDerivAt (mseLoss mseWitnessTarget2) (0 : EuclideanSpace ℝ (Fin 2) →L[ℝ] ℝ)
        mseWitnessTarget2 ∧
      HasDerivAt (fun α : ℝ => linRewardLoss mseWitnessTarget2
        (mseWitnessTarget2 + α • mseWitnessTarget2)) (-1) 0 ∧
      (∀ s : ℝ, 0 ≤ s →
        isoLoopGain ‖mseFlow mseWitnessTarget2 0 s‖ 1 < 1 ∧
        ∀ ρ : ℝ, 0 < ρ →
          PacemakerCycle.radialRate (isoLoopGain ‖mseFlow mseWitnessTarget2 0 s‖ 1 - 1) 0 1 ρ < 0) ∧
      isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 = 2 ∧
      0 < PacemakerCycle.rhoPlus (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 - 1) 0 1 ∧
      (∀ t : ℝ,
        HasDerivAt (fun τ => SpineStuartLandau.cart
          (PacemakerCycle.cycleOsc 1 0
            (PacemakerCycle.rhoPlus (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 - 1) 0 1) 0 τ))
          (SpineStuartLandau.slCanonFlow SpineStuartLandau.zeroC (fun _ => 1) (fun _ => 0)
            (fun _ => isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 - 1) (fun _ => 0) (fun _ => 1)
            (fun _ : Fin 1 =>
              PacemakerCycle.cycleOsc 1 0
                (PacemakerCycle.rhoPlus (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 - 1) 0 1) 0 t)
            0) t) ∧
      cappedGain (4 / 5) (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1) = 4 / 5 ∧
      (∀ ρ : ℝ, 0 < ρ →
        PacemakerCycle.radialRate
          (cappedGain (4 / 5) (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1) - 1) 0 1 ρ < 0))) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩⟩
  · intro f lam γ g₀ hlam hγ
    exact recurrentGainTraj_ode hlam hγ g₀
  · intro f_fill f_rare g_min g_crit hff hfr hgm hgc
    have hiff := undamped_iso_feasible_iff (f_fill := f_fill) hfr hgm hgc
    refine ⟨div_pos hff hfr, hiff, hiff.trans (skew_ratio_iff hfr hgm),
      fun γ hγ => damped_iso_feasible_iff (f_fill := f_fill) hfr hgm hgc hγ, fun hskew => ⟨?_, ?_⟩⟩
    · intro lam hlam
      by_contra h
      push Not at h
      exact absurd (hiff.mp ⟨lam, hlam, h.1, h.2⟩) (not_lt.mpr hskew)
    · intro lam γ hlam hγ
      by_contra h
      push Not at h
      have hd := (damped_iso_feasible_iff (f_fill := f_fill) hfr hgm hgc hγ).mp
        ⟨lam, hlam, h.1, h.2⟩
      exact absurd hd.1 (not_lt.mpr hskew)
  · intro g_fill g_crit s hlt hs
    have hμ : g_fill - g_crit < 0 := sub_neg.mpr hlt
    exact ⟨hμ, subcritical_stuart_landau_silence hμ hs⟩
  · intro g_rare g_min s ω c φ₀ r₁ r₂ hgt hs hr₁ hr₂
    have hμ : 0 < g_rare - g_min := sub_pos.mpr hgt
    have hsl := supercritical_stuart_landau_cycle (ω := ω) (c := c) (φ₀ := φ₀) hμ hs
    have hlohe := twoOsc_core_w23 hr₁ hr₂ g_rare g_min
    exact ⟨hμ, hsl.1, hsl.2.1, hsl.2.2.1, hsl.2.2.2,
      hlohe.norm_one, hlohe.ode, hlohe.energy_deriv, hlohe.gt_diss hgt,
      hlohe.gt_re_lim hgt, hlohe.gt_im_lim hgt⟩
  · intro g_ext g_min r₁ r₂ hlt hr₁ hr₂
    have hlohe := twoOsc_core_w23 hr₁ hr₂ g_ext g_min
    exact ⟨hlohe.ode, hlohe.lt_re_lim hlt, hlohe.lt_im_lim hlt⟩
  · intro g_min g_max g_crit f_rare f_fill s hgm hle hgc hfr hff hs
    have hlam : 0 < f_rare / g_min := div_pos hfr hgm
    have hcap_pos : 0 < cappedGain g_max (isoLoopGain f_fill (f_rare / g_min)) :=
      lt_min (div_pos hff hlam) (lt_of_lt_of_le hgm hle)
    have hcap_le : cappedGain g_max (isoLoopGain f_fill (f_rare / g_min)) ≤ g_max := min_le_right _ _
    have hcap_lt : cappedGain g_max (isoLoopGain f_fill (f_rare / g_min)) < g_crit :=
      lt_of_le_of_lt hcap_le hgc
    have hrare_eq : isoLoopGain f_rare (f_rare / g_min) = g_min := by
      unfold isoLoopGain
      rw [div_div_eq_mul_div, mul_div_cancel_left₀ _ hfr.ne']
    have hcap_rare : cappedGain g_max (isoLoopGain f_rare (f_rare / g_min)) = g_min := by
      unfold cappedGain
      rw [hrare_eq, min_eq_left hle]
    exact ⟨hlam, hcap_pos, hcap_le, hcap_lt,
      (subcritical_stuart_landau_silence (sub_neg.mpr hcap_lt) hs).1, hcap_rare⟩
  · intro g_min g_max g_crit f_rare f_fill s ω c φ₀ r₁ r₂ hgm hlt hgc hfr hff hs hr₁ hr₂
    dsimp only
    set g_mid := (g_min + g_max) / 2 with hgmid_def
    have hgmid_pos : 0 < g_mid := by linarith [hgmid_def]
    have hgmid_gt : g_min < g_mid := by linarith [hgmid_def]
    have hgmid_lt : g_mid < g_max := by linarith [hgmid_def]
    have hlam : 0 < f_rare / g_mid := div_pos hfr hgmid_pos
    have hcap_pos : 0 < cappedGain g_max (isoLoopGain f_fill (f_rare / g_mid)) :=
      lt_min (div_pos hff hlam) (lt_trans hgm hlt)
    have hcap_le : cappedGain g_max (isoLoopGain f_fill (f_rare / g_mid)) ≤ g_max := min_le_right _ _
    have hcap_lt : cappedGain g_max (isoLoopGain f_fill (f_rare / g_mid)) < g_crit :=
      lt_of_le_of_lt hcap_le hgc
    have hrare_eq : isoLoopGain f_rare (f_rare / g_mid) = g_mid := by
      unfold isoLoopGain
      rw [div_div_eq_mul_div, mul_div_cancel_left₀ _ hfr.ne']
    have hcap_rare : cappedGain g_max (isoLoopGain f_rare (f_rare / g_mid)) = g_mid := by
      unfold cappedGain
      rw [hrare_eq, min_eq_left hgmid_lt.le]
    have hgr_gt : g_min < cappedGain g_max (isoLoopGain f_rare (f_rare / g_mid)) := by
      rw [hcap_rare]; exact hgmid_gt
    have hsl := supercritical_stuart_landau_cycle (ω := ω) (c := c) (φ₀ := φ₀)
      (sub_pos.mpr hgr_gt) hs
    have hlohe := twoOsc_core_w23 hr₁ hr₂ (cappedGain g_max (isoLoopGain f_rare (f_rare / g_mid))) g_min
    exact ⟨hlam, hcap_pos, hcap_le, hcap_lt,
      (subcritical_stuart_landau_silence (sub_neg.mpr hcap_lt) hs).1,
      hcap_rare, hgr_gt, hsl.2.1, hsl.2.2.2, hlohe.ode, hlohe.gt_re_lim hgr_gt, hlohe.gt_im_lim hgr_gt⟩
  · intro D t; exact mseLoss_and_subcritical_flow t
  · intro D t; exact linRewardLoss_and_supercritical_runaway t
  · intro h
    have hiff := undamped_iso_feasible_iff (f_fill := 5) (f_rare := 1) (g_min := 1 / 2) (g_crit := 1)
      (by norm_num) (by norm_num) (by norm_num)
    have hlt := hiff.mp h
    norm_num at hlt
  · intro lam γ hlam hγ h
    have hiff := damped_iso_feasible_iff (f_fill := 5) (f_rare := 1) (g_min := 1 / 2) (g_crit := 1)
      (γ := γ) (by norm_num) (by norm_num) (by norm_num) hγ
    have hlt := (hiff.mp ⟨lam, hlam, h.1, h.2⟩).1
    norm_num at hlt
  · have h1 : isoLoopGain 1 2 = 1 / 2 := by unfold isoLoopGain; norm_num
    have h5 : isoLoopGain 5 2 = 5 / 2 := by unfold isoLoopGain; norm_num
    have hμ : 0 < isoLoopGain 5 2 - 1 := by rw [h5]; norm_num
    have hsl := supercritical_stuart_landau_cycle (ω := 1) (c := 0) (φ₀ := 0) hμ one_pos
    exact ⟨h1, h5, hsl.2.1, hsl.2.2.2⟩
  · have hfill_eq : cappedGain (4 / 5) (isoLoopGain 5 (20 / 13)) = 4 / 5 := by
      unfold cappedGain isoLoopGain
      rw [min_eq_right (by norm_num)]
    have hrare_eq : cappedGain (4 / 5) (isoLoopGain 1 (20 / 13)) = 13 / 20 := by
      unfold cappedGain isoLoopGain
      rw [min_eq_left (by norm_num)]
      norm_num
    have hfill_lt : cappedGain (4 / 5) (isoLoopGain 5 (20 / 13)) < 1 := by rw [hfill_eq]; norm_num
    have hrare_gt : (1 / 2 : ℝ) < cappedGain (4 / 5) (isoLoopGain 1 (20 / 13)) := by
      rw [hrare_eq]; norm_num
    have hsl := supercritical_stuart_landau_cycle (ω := 1) (c := 0) (φ₀ := 0)
      (sub_pos.mpr hrare_gt) one_pos
    have hlohe := twoOsc_core_w23 one_pos one_pos (13 / 20 : ℝ) (1 / 2 : ℝ)
    exact ⟨hfill_eq, hfill_lt, (subcritical_stuart_landau_silence (sub_neg.mpr hfill_lt) one_pos).1,
      hrare_eq, hrare_gt, hsl.2.1, hlohe.gt_re_lim (by norm_num), hlohe.gt_im_lim (by norm_num)⟩
  · have hnorm : ‖mseWitnessTarget2‖ = 1 := by
      unfold mseWitnessTarget2
      simp
    have hne : mseWitnessTarget2 ≠ 0 := by
      intro h0
      rw [h0, norm_zero] at hnorm
      norm_num at hnorm
    have hmse := mseLoss_and_subcritical_flow mseWitnessTarget2
    have hlin := (linRewardLoss_and_supercritical_runaway mseWitnessTarget2).2 hne
    have hdir : HasDerivAt (fun α : ℝ => linRewardLoss mseWitnessTarget2
        (mseWitnessTarget2 + α • mseWitnessTarget2)) (-1) 0 := by
      convert hlin.2.1 using 1
      rw [hnorm]; norm_num
    have hmse_sub : ∀ s : ℝ, 0 ≤ s →
        isoLoopGain ‖mseFlow mseWitnessTarget2 0 s‖ 1 < 1 ∧
        ∀ ρ : ℝ, 0 < ρ →
          PacemakerCycle.radialRate (isoLoopGain ‖mseFlow mseWitnessTarget2 0 s‖ 1 - 1) 0 1 ρ < 0 := by
      intro s hs
      have hvec : mseFlow mseWitnessTarget2 0 s = (1 - Real.exp (-s)) • mseWitnessTarget2 := by
        unfold mseFlow
        rw [zero_sub, smul_neg, sub_smul, one_smul, sub_eq_add_neg]
      have h1m_nn : 0 ≤ 1 - Real.exp (-s) := by
        have := Real.exp_le_one_iff.mpr (show -s ≤ 0 by linarith)
        linarith
      have hgain_lt : isoLoopGain ‖mseFlow mseWitnessTarget2 0 s‖ 1 < 1 := by
        unfold isoLoopGain
        rw [hvec, norm_smul, Real.norm_of_nonneg h1m_nn, hnorm, mul_one, div_one]
        linarith [Real.exp_pos (-s)]
      exact ⟨hgain_lt, (subcritical_stuart_landau_silence (sub_neg.mpr hgain_lt) one_pos).1⟩
    have hlin2 : isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 = 2 := by
      unfold isoLoopGain linFlow
      rw [zero_add, norm_smul, Real.norm_of_nonneg (by norm_num), hnorm, mul_one, div_one]
    have hμ2 : 0 < isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1 - 1 := by rw [hlin2]; norm_num
    have hsl2 := supercritical_stuart_landau_cycle (ω := 1) (c := 0) (φ₀ := 0) hμ2 one_pos
    have hcap2 : cappedGain (4 / 5) (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1) = 4 / 5 := by
      rw [hlin2]
      unfold cappedGain
      rw [min_eq_right (by norm_num)]
    have hcap2_lt : cappedGain (4 / 5) (isoLoopGain ‖linFlow mseWitnessTarget2 0 2‖ 1) - 1 < 0 := by
      rw [hcap2]; norm_num
    exact ⟨hne, hnorm, (hmse.1 mseWitnessTarget2).2.1.mpr rfl, hmse.2.1, hdir, hmse_sub,
      hlin2, hsl2.2.1, hsl2.2.2.2, hcap2,
      (subcritical_stuart_landau_silence hcap2_lt one_pos).1⟩

end IsotropicDecayVsLocalSaturation

/-! ============================================================================
    SECTION 2 — THEOREM 2: UNIFORM ISOTROPIC DECAY SCALE-INVARIANCE &
    STRUCTURE-AGNOSTIC RANK-`r` ORTHOGONAL PROTECTION VS. BYTE-MATCHED
    CONTINUOUS-TARGET `(x, y)` REPLAY RANK-NULLITY IMPOSSIBILITY (`d442 B2+M5`)
    ============================================================================ -/

section RankRProtectionVsByteMatchedReplay

/-- Normalized cosine similarity `⟪a, b⟫ / (‖a‖ * ‖b‖)` on `EuclideanSpace ℝ (Fin n)`. -/
def cosSim {n : ℕ} (a b : EuclideanSpace ℝ (Fin n)) : ℝ :=
  inner ℝ a b / (‖a‖ * ‖b‖)

/-- Orthogonal projection linear map onto `span(range u)` for a finite family
`u : Fin r → EuclideanSpace ℝ (Fin D)`, reusing `ProtectedInnovationUpdate.protectedProjection`
and `AddressedBank.addressedBank`. -/
def projSubspaceLM {D r : ℕ} (u : Fin r → EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D) where
  toFun x := protectedProjection u x
  map_add' x y := by
    unfold protectedProjection addressedBank
    simp_rw [inner_add_left, add_smul, Finset.sum_add_distrib]
  map_smul' c x := by
    unfold protectedProjection addressedBank
    simp only [RingHom.id_apply, real_inner_smul_left, mul_smul, Finset.smul_sum]

/-- Structure-agnostic rank-`r` orthogonal complement projector `P_⊥ = I - U Uᵀ`, wrapping
`ProtectedInnovationUpdate.protectedInnovation` as a linear map. -/
def projOrthSubspace {D r : ℕ} (u : Fin r → EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D) :=
  LinearMap.id - projSubspaceLM u

/-- Day-2 linear update restricted to `U^⊥`: `ΔW ∘ P_⊥`. -/
def orthProjectedUpdate {D D_out r : ℕ} (u : Fin r → EuclideanSpace ℝ (Fin D))
    (ΔW : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out)) :
    EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out) :=
  ΔW.comp (projOrthSubspace u)

/-- Rank-1 outer-product linear update `z ↦ ⟪v, z⟫ • g` from `ℝ^D` to `ℝ^{D_out}`. -/
def rankOneUpdate {D D_out : ℕ} (v : EuclideanSpace ℝ (Fin D))
    (g : EuclideanSpace ℝ (Fin D_out)) :
    EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out) where
  toFun z := inner ℝ v z • g
  map_add' z₁ z₂ := by rw [inner_add_right, add_smul]
  map_smul' c z := by simp only [RingHom.id_apply, real_inner_smul_right, mul_smul]

/-- Prototype evaluation linear map `Φ : U →ₗ[ℝ] (Fin m → ℝ)` sending a Day-1 subspace vector
`v ∈ U` to its inner-product profile `j ↦ ⟪v, x j⟫` against `m` stored replay prototypes. -/
def protoEvalOnSubspace {D m : ℕ} (U : Submodule ℝ (EuclideanSpace ℝ (Fin D)))
    (x : Fin m → EuclideanSpace ℝ (Fin D)) : U →ₗ[ℝ] (Fin m → ℝ) where
  toFun v j := inner ℝ (v : EuclideanSpace ℝ (Fin D)) (x j)
  map_add' v w := by
    ext j
    simp [inner_add_left]
  map_smul' c v := by
    ext j
    simp [real_inner_smul_left]

/-- Non-vacuity canonical orthonormal 4-frame inside `EuclideanSpace ℝ (Fin 64)`. -/
def canonFrame4in64 : Fin 4 → EuclideanSpace ℝ (Fin 64) :=
  fun i => EuclideanSpace.single ⟨i.val, by omega⟩ (1 : ℝ)

/-- Canonical orthogonal Day-2 unit direction `e₄ ∈ U^⊥` for `canonFrame4in64` in `ℝ^64`. -/
def canonPerp4in64 : EuclideanSpace ℝ (Fin 64) :=
  EuclideanSpace.single ⟨4, by omega⟩ (1 : ℝ)

/-- Named pack for the algebraic and geometric properties of `projOrthSubspace u`. -/
private structure ProjOrthPack {D r : ℕ} (u : Fin r → EuclideanSpace ℝ (Fin D)) : Prop where
  finrank_U : Module.finrank ℝ (Submodule.span ℝ (Set.range u)) = r
  ann_basis : ∀ i : Fin r, projOrthSubspace u (u i) = 0
  ann_U : ∀ v ∈ Submodule.span ℝ (Set.range u), projOrthSubspace u v = 0
  orth_U : ∀ x : EuclideanSpace ℝ (Fin D), ∀ v ∈ Submodule.span ℝ (Set.range u),
    inner ℝ (projOrthSubspace u x) v = 0
  idemp : ∀ x : EuclideanSpace ℝ (Fin D),
    projOrthSubspace u (projOrthSubspace u x) = projOrthSubspace u x
  pyth : ∀ x : EuclideanSpace ℝ (Fin D),
    ‖x‖ ^ 2 = ‖projSubspaceLM u x‖ ^ 2 + ‖projOrthSubspace u x‖ ^ 2
  fix_perp : ∀ z : EuclideanSpace ℝ (Fin D), (∀ i : Fin r, inner ℝ z (u i) = 0) →
    projOrthSubspace u z = z

private lemma isotropic_decay_scale_invariance {D D_out : ℕ}
    (W : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out))
    {c : ℝ} (hc : 0 < c) :
    (∀ (x : EuclideanSpace ℝ (Fin D)) (t : EuclideanSpace ℝ (Fin D_out)),
      cosSim ((c • W) x) t = cosSim (W x) t) ∧
    (∀ (x : EuclideanSpace ℝ (Fin D)) (t₁ t₂ : EuclideanSpace ℝ (Fin D_out)),
      (inner ℝ ((c • W) x) t₂ < inner ℝ ((c • W) x) t₁ ↔
        inner ℝ (W x) t₂ < inner ℝ (W x) t₁) ∧
      (inner ℝ ((c • W) x) t₂ ≤ inner ℝ ((c • W) x) t₁ ↔
        inner ℝ (W x) t₂ ≤ inner ℝ (W x) t₁)) := by
  refine ⟨fun x t => ?_, fun x t₁ t₂ => ⟨?_, ?_⟩⟩
  · unfold cosSim
    simp only [LinearMap.smul_apply, real_inner_smul_left, norm_smul, Real.norm_of_nonneg hc.le,
      mul_assoc]
    exact mul_div_mul_left _ _ hc.ne'
  · simp only [LinearMap.smul_apply, real_inner_smul_left]
    exact mul_lt_mul_iff_right₀ hc
  · simp only [LinearMap.smul_apply, real_inner_smul_left]
    exact mul_le_mul_iff_right₀ hc

private lemma projOrthSubspace_properties {D r : ℕ}
    (u : Fin r → EuclideanSpace ℝ (Fin D)) (hu : Orthonormal ℝ u) :
    ProjOrthPack u := by
  set U := Submodule.span ℝ (Set.range u)
  have hfin : Module.finrank ℝ U = r := by
    simpa [Fintype.card_fin] using finrank_span_eq_card hu.linearIndependent
  have hzero_basis : ∀ i : Fin r, projOrthSubspace u (u i) = 0 := fun i =>
    protectedInnovation_protectedCue_eq_zero u hu i
  have hzero_U : ∀ v ∈ U, projOrthSubspace u v = 0 := by
    intro v hv
    refine Submodule.span_induction ?_ ?_ ?_ ?_ hv
    · rintro _ ⟨i, rfl⟩
      exact hzero_basis i
    · exact map_zero _
    · intro a b _ _ ha hb
      rw [map_add, ha, hb, add_zero]
    · intro c a _ ha
      rw [map_smul, ha, smul_zero]
  have horth_U : ∀ x : EuclideanSpace ℝ (Fin D), ∀ v ∈ U, inner ℝ (projOrthSubspace u x) v = 0 := by
    intro x v hv
    refine Submodule.span_induction ?_ ?_ ?_ ?_ hv
    · rintro _ ⟨i, rfl⟩
      exact protectedInnovation_orthogonal u x hu i
    · exact inner_zero_right _
    · intro a b _ _ ha hb
      rw [inner_add_right, ha, hb, add_zero]
    · intro c a _ ha
      rw [real_inner_smul_right, ha, mul_zero]
  have hidemp : ∀ x : EuclideanSpace ℝ (Fin D),
      projOrthSubspace u (projOrthSubspace u x) = projOrthSubspace u x := fun x => by
    have hmem : projSubspaceLM u x ∈ U := protectedProjection_mem_span u x
    change projOrthSubspace u (x - projSubspaceLM u x) = projOrthSubspace u x
    rw [map_sub, hzero_U _ hmem, sub_zero]
  have hpyth : ∀ x : EuclideanSpace ℝ (Fin D),
      ‖x‖ ^ 2 = ‖projSubspaceLM u x‖ ^ 2 + ‖projOrthSubspace u x‖ ^ 2 := fun x => by
    have hsplit : x = projSubspaceLM u x + projOrthSubspace u x := by
      change x = projSubspaceLM u x + (x - projSubspaceLM u x)
      abel
    have horth : inner ℝ (projSubspaceLM u x) (projOrthSubspace u x) = 0 := by
      rw [real_inner_comm]
      exact horth_U x (projSubspaceLM u x) (protectedProjection_mem_span u x)
    conv_lhs => rw [hsplit]
    rw [norm_add_sq_real, horth]
    ring
  have hperp : ∀ z : EuclideanSpace ℝ (Fin D), (∀ i : Fin r, inner ℝ z (u i) = 0) →
      projOrthSubspace u z = z := fun z hz => by
    change protectedInnovation u z = z
    unfold protectedInnovation protectedProjection addressedBank
    have hsum : ∑ i : Fin r, inner ℝ z (u i) • u i = 0 :=
      Finset.sum_eq_zero fun i _ => by rw [hz i, zero_smul]
    rw [hsum, sub_zero]
  exact ⟨hfin, hzero_basis, hzero_U, horth_U, hidemp, hpyth, hperp⟩

/-- Orthogonality to every basis element `u i` implies orthogonality to every vector `v ∈ U`. -/
private lemma inner_eq_zero_mem_span {D r : ℕ}
    (u : Fin r → EuclideanSpace ℝ (Fin D)) {z : EuclideanSpace ℝ (Fin D)}
    (hz : ∀ i : Fin r, inner ℝ z (u i) = 0) :
    ∀ v ∈ Submodule.span ℝ (Set.range u), inner ℝ z v = 0 := by
  intro v hv
  refine Submodule.span_induction ?_ ?_ ?_ ?_ hv
  · rintro _ ⟨i, rfl⟩
    exact hz i
  · exact inner_zero_right _
  · intro a b _ _ ha hb
    rw [inner_add_right, ha, hb, add_zero]
  · intro c a _ ha
    rw [real_inner_smul_right, ha, mul_zero]

/-- Exact linear-map projection identity for a mixed update `rankOneUpdate (v_star + z_perp) g`
(`v_star ∈ U`, `z_perp ⊥ U`): `orthProjectedUpdate u` annihilates the `v_star` component and
preserves the `z_perp` component identically (`= rankOneUpdate z_perp g`). -/
private lemma orthProjectedUpdate_mixed_eq {D D_out r : ℕ}
    (u : Fin r → EuclideanSpace ℝ (Fin D)) (hu : Orthonormal ℝ u)
    {v_star z_perp : EuclideanSpace ℝ (Fin D)}
    (hv : v_star ∈ Submodule.span ℝ (Set.range u))
    (hz : ∀ i : Fin r, inner ℝ z_perp (u i) = 0)
    (g : EuclideanSpace ℝ (Fin D_out)) :
    orthProjectedUpdate u (rankOneUpdate (v_star + z_perp) g) = rankOneUpdate z_perp g := by
  have hp := projOrthSubspace_properties u hu
  ext w
  simp only [orthProjectedUpdate, LinearMap.comp_apply, rankOneUpdate, LinearMap.coe_mk,
    AddHom.coe_mk, inner_add_left]
  have h1 : inner ℝ v_star (projOrthSubspace u w) = 0 := by
    rw [real_inner_comm]
    exact hp.orth_U w v_star hv
  have h2 : inner ℝ z_perp (projOrthSubspace u w) = inner ℝ z_perp w := by
    change inner ℝ z_perp (w - protectedProjection u w) = inner ℝ z_perp w
    rw [inner_sub_right, inner_eq_zero_mem_span u hz _ (protectedProjection_mem_span u w), sub_zero]
  rw [h1, h2, zero_add]

/-- General invariance lemma: any Day-2 linear update annihilating `u i` for all `i : Fin r`
leaves `W₁ v` identically unchanged across the entire Day-1 subspace `U = span(range u)`. -/
private lemma annihilating_update_preserves_subspace {D D_out r : ℕ}
    (u : Fin r → EuclideanSpace ℝ (Fin D))
    (W₁ ΔW : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out))
    (hann : ∀ i : Fin r, ΔW (u i) = 0) :
    ∀ v ∈ Submodule.span ℝ (Set.range u), ΔW v = 0 ∧ (W₁ + ΔW) v = W₁ v := by
  intro v hv
  have h0 : ΔW v = 0 := by
    refine Submodule.span_induction ?_ ?_ ?_ ?_ hv
    · rintro _ ⟨i, rfl⟩
      exact hann i
    · exact map_zero _
    · intro a b _ _ ha hb
      rw [map_add, ha, hb, add_zero]
    · intro c a _ ha
      rw [map_smul, ha, smul_zero]
  exact ⟨h0, by simp [h0]⟩

/-- Byte-budget arithmetic impossibility: continuous-target `(x, y)` prototype replay with
`m * (D + D_out) ≤ r * D` (`0 < D_out, 1 ≤ r`) strictly forces `m < r` (and `2 * m ≤ r` when
`D_out = D` and `0 < D`). -/
private lemma byte_budget_forces_m_lt_r {D D_out r m : ℕ}
    (hDout : 0 < D_out) (hr : 1 ≤ r) (hbud : m * (D + D_out) ≤ r * D) :
    m < r ∧ (D_out = D → 0 < D → 2 * m ≤ r) := by
  have hlt : m < r := by
    by_contra hge
    push Not at hge
    have h1 : r * (D + D_out) ≤ m * (D + D_out) := Nat.mul_le_mul_right (D + D_out) hge
    have h2 : r * D + r * D_out ≤ r * D := by
      have hdist : r * (D + D_out) = r * D + r * D_out := Nat.mul_add r D D_out
      omega
    have hpos : 0 < r * D_out := Nat.mul_pos (by omega) hDout
    omega
  refine ⟨hlt, fun hEq hD => ?_⟩
  rw [hEq] at hbud
  have hmul : (2 * m) * D ≤ r * D := by
    calc (2 * m) * D = m * (D + D) := by ring
      _ ≤ r * D := hbud
  exact Nat.le_of_mul_le_mul_right hmul hD

/-- **MATHLIB RANK-NULLITY REPLAY BLIND-SPOT THEOREM:**
For ANY orthonormal family `u : Fin r → EuclideanSpace ℝ (Fin D)` spanning `U`, ANY `m < r`,
and ANY `m` stored replay prototype inputs `x : Fin m → EuclideanSpace ℝ (Fin D)`, the kernel of
`protoEvalOnSubspace U x` has `r - m ≤ Module.finrank ℝ (LinearMap.ker (protoEvalOnSubspace U x))`,
yielding a unit vector `v_star ∈ U` (`‖v_star‖ = 1`) strictly orthogonal to EVERY prototype `x j`. -/
private lemma exists_unit_mem_span_orth_prototypes {D r m : ℕ}
    (u : Fin r → EuclideanSpace ℝ (Fin D)) (hu : Orthonormal ℝ u) (hm : m < r)
    (x : Fin m → EuclideanSpace ℝ (Fin D)) :
    let U := Submodule.span ℝ (Set.range u)
    let Φ := protoEvalOnSubspace U x
    r - m ≤ Module.finrank ℝ (LinearMap.ker Φ) ∧
    ∃ v_star : EuclideanSpace ℝ (Fin D),
      v_star ∈ U ∧ ‖v_star‖ = 1 ∧ ∀ j : Fin m, inner ℝ v_star (x j) = 0 := by
  dsimp only
  set U := Submodule.span ℝ (Set.range u)
  set Φ := protoEvalOnSubspace U x
  have hU_rank : Module.finrank ℝ U = r := by
    simpa [Fintype.card_fin] using finrank_span_eq_card hu.linearIndependent
  have hrn : Module.finrank ℝ (LinearMap.range Φ) + Module.finrank ℝ (LinearMap.ker Φ) = r := by
    rw [LinearMap.finrank_range_add_finrank_ker Φ, hU_rank]
  have hrange_le : Module.finrank ℝ (LinearMap.range Φ) ≤ m := by
    calc Module.finrank ℝ (LinearMap.range Φ)
        ≤ Module.finrank ℝ (Fin m → ℝ) := Submodule.finrank_le (LinearMap.range Φ)
      _ = m := Module.finrank_fin_fun ℝ
  have hker_ge : r - m ≤ Module.finrank ℝ (LinearMap.ker Φ) := by omega
  have hker_pos : 0 < Module.finrank ℝ (LinearMap.ker Φ) := by omega
  have hker_ne_bot : LinearMap.ker Φ ≠ ⊥ := by
    intro hbot
    rw [hbot, finrank_bot] at hker_pos
    exact Nat.lt_irrefl 0 hker_pos
  rcases Submodule.exists_mem_ne_zero_of_ne_bot hker_ne_bot with ⟨w, hw_mem, hw_ne⟩
  have hv_ne : (w : EuclideanSpace ℝ (Fin D)) ≠ 0 := by
    intro h0
    apply hw_ne
    exact Subtype.ext h0
  have hnorm_pos : 0 < ‖(w : EuclideanSpace ℝ (Fin D))‖ := norm_pos_iff.mpr hv_ne
  set v_star : EuclideanSpace ℝ (Fin D) :=
    (‖(w : EuclideanSpace ℝ (Fin D))‖)⁻¹ • (w : EuclideanSpace ℝ (Fin D))
  have hv_mem : v_star ∈ U := U.smul_mem _ w.2
  have hv_unit : ‖v_star‖ = 1 := by
    simp only [v_star, norm_smul, Real.norm_of_nonneg (inv_nonneg.mpr hnorm_pos.le)]
    exact inv_mul_cancel₀ hnorm_pos.ne'
  have hv_orth : ∀ j : Fin m, inner ℝ v_star (x j) = 0 := by
    intro j
    have hΦ0 : Φ w = 0 := LinearMap.mem_ker.mp hw_mem
    have hj : inner ℝ (w : EuclideanSpace ℝ (Fin D)) (x j) = 0 := congrFun hΦ0 j
    simp only [v_star, real_inner_smul_left, hj, mul_zero]
  exact ⟨hker_ge, v_star, hv_mem, hv_unit, hv_orth⟩

private lemma canonFrame4in64_orthonormal : Orthonormal ℝ canonFrame4in64 := by
  have hfull := EuclideanSpace.orthonormal_single (ι := Fin 64) (𝕜 := ℝ)
  rw [orthonormal_iff_ite] at hfull ⊢
  intro i j
  have h := hfull ⟨i.val, by omega⟩ ⟨j.val, by omega⟩
  simpa [canonFrame4in64, Fin.ext_iff] using h

private lemma canonPerp4in64_props :
    ‖canonPerp4in64‖ = 1 ∧ ∀ i : Fin 4, inner ℝ canonPerp4in64 (canonFrame4in64 i) = 0 := by
  refine ⟨by simp [canonPerp4in64], fun i => ?_⟩
  have hfull := (orthonormal_iff_ite.mp
    (EuclideanSpace.orthonormal_single (ι := Fin 64) (𝕜 := ℝ))) ⟨4, by omega⟩ ⟨i.val, by omega⟩
  have hne : (⟨4, by omega⟩ : Fin 64) ≠ ⟨i.val, by omega⟩ := by
    intro h
    have hv := congrArg Fin.val h
    dsimp at hv
    omega
  rw [if_neg hne] at hfull
  exact hfull

/-- Mixed-update replay-invisibility, nonzero `P_⊥` plasticity (`W_prot ≠ W₁`), AND uniform-decay-coupled
`twoOscAmpQuat` `loheRHS` recall reversal helper (reused by both Part `(d)` and concrete witness `(e)`). -/
private lemma mixed_update_lohe_erasure_vs_orth_protection {D D_out r m : ℕ}
    (u : Fin r → EuclideanSpace ℝ (Fin D))
    (x : Fin m → EuclideanSpace ℝ (Fin D))
    (v_star z_perp : EuclideanSpace ℝ (Fin D))
    (W₁ : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out))
    (hu : Orthonormal ℝ u)
    (hx_mem : ∀ j : Fin m, x j ∈ Submodule.span ℝ (Set.range u))
    (hv_mem : v_star ∈ Submodule.span ℝ (Set.range u))
    (hv_unit : ‖v_star‖ = 1)
    (hv_orth : ∀ j : Fin m, inner ℝ v_star (x j) = 0)
    (hz_orth : ∀ i : Fin r, inner ℝ z_perp (u i) = 0)
    (hz_unit : ‖z_perp‖ = 1)
    (t₁ t₂ : EuclideanSpace ℝ (Fin D_out)) (r₁ r₂ α : ℝ)
    (hr₁ : 0 < r₁) (hr₂ : 0 < r₂)
    (hmargin : inner ℝ (W₁ v_star) t₂ < inner ℝ (W₁ v_star) t₁)
    (hne : t₂ ≠ t₁)
    (hα : (inner ℝ (W₁ v_star) t₁ - inner ℝ (W₁ v_star) t₂) / ‖t₂ - t₁‖ ^ 2 < α) :
    let g := α • (t₂ - t₁)
    let ΔW_mix := rankOneUpdate (v_star + z_perp) g
    let W_bad := W₁ + ΔW_mix
    let W_prot := W₁ + orthProjectedUpdate u ΔW_mix
    g ≠ 0 ∧
    (∀ j : Fin m, W_bad (x j) = W₁ (x j)) ∧
    orthProjectedUpdate u ΔW_mix = rankOneUpdate z_perp g ∧
    W_prot z_perp = W₁ z_perp + g ∧
    W_prot ≠ W₁ ∧
    (∀ v ∈ Submodule.span ℝ (Set.range u), W_prot v = W₁ v) ∧
    ∀ c : ℝ, 0 < c →
      let h₁_bad := inner ℝ ((c • W_bad) v_star) t₁
      let h₂_bad := inner ℝ ((c • W_bad) v_star) t₂
      let h₁_prot := inner ℝ ((c • W_prot) v_star) t₁
      let h₂_prot := inner ℝ ((c • W_prot) v_star) t₂
      let q_bad := twoOscAmpQuatW23 r₁ r₂ h₁_bad h₂_bad
      let q_prot := twoOscAmpQuatW23 r₁ r₂ h₁_prot h₂_prot
      cosSim ((c • W_bad) v_star) t₁ = cosSim (W_bad v_star) t₁ ∧
      cosSim ((c • W_prot) v_star) t₁ = cosSim (W_prot v_star) t₁ ∧
      h₁_bad < h₂_bad ∧
      h₂_prot < h₁_prot ∧
      (∀ τ : ℝ, HasDerivAt q_bad
        (loheRHS (q_bad τ) (-diagDriveQuatW23 ![h₁_bad, h₂_bad, 0, 0] (q_bad τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW23 h₁_bad h₂_bad (q_bad t))
        (-(‖loheRHS (q_bad τ) (-diagDriveQuatW23 ![h₁_bad, h₂_bad, 0, 0] (q_bad τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (q_bad τ) (-diagDriveQuatW23 ![h₁_bad, h₂_bad, 0, 0] (q_bad τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (q_bad τ).re) atTop (nhds 0) ∧
      Tendsto (fun τ : ℝ => (q_bad τ).imI) atTop (nhds 1) ∧
      (∀ τ : ℝ, HasDerivAt q_prot
        (loheRHS (q_prot τ) (-diagDriveQuatW23 ![h₁_prot, h₂_prot, 0, 0] (q_prot τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW23 h₁_prot h₂_prot (q_prot t))
        (-(‖loheRHS (q_prot τ) (-diagDriveQuatW23 ![h₁_prot, h₂_prot, 0, 0] (q_prot τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (q_prot τ) (-diagDriveQuatW23 ![h₁_prot, h₂_prot, 0, 0] (q_prot τ))‖ ^ 2) < 0) ∧
      Tendsto (fun τ : ℝ => (q_prot τ).re) atTop (nhds 1) ∧
      Tendsto (fun τ : ℝ => (q_prot τ).imI) atTop (nhds 0) := by
  dsimp only
  have hp := projOrthSubspace_properties u hu
  set h₁ := inner ℝ (W₁ v_star) t₁
  set h₂ := inner ℝ (W₁ v_star) t₂
  set g := α • (t₂ - t₁)
  set ΔW_mix := rankOneUpdate (v_star + z_perp) g
  set W_bad := W₁ + ΔW_mix
  set W_prot := W₁ + orthProjectedUpdate u ΔW_mix
  have hdiff_ne : t₂ - t₁ ≠ 0 := sub_ne_zero.mpr hne
  have hndiff_pos : 0 < ‖t₂ - t₁‖ ^ 2 := sq_pos_of_pos (norm_pos_iff.mpr hdiff_ne)
  have hα_pos : 0 < α := lt_trans (div_pos (sub_pos.mpr hmargin) hndiff_pos) hα
  have hg_ne : g ≠ 0 := smul_ne_zero hα_pos.ne' hdiff_ne
  have hproto : ∀ j : Fin m, W_bad (x j) = W₁ (x j) := fun j => by
    have hz_xj : inner ℝ z_perp (x j) = 0 := inner_eq_zero_mem_span u hz_orth (x j) (hx_mem j)
    have h0 : ΔW_mix (x j) = 0 := by
      simp [ΔW_mix, rankOneUpdate, inner_add_left, hv_orth j, hz_xj]
    simp [W_bad, h0]
  have hproj_eq : orthProjectedUpdate u ΔW_mix = rankOneUpdate z_perp g :=
    orthProjectedUpdate_mixed_eq u hu hv_mem hz_orth g
  have hprot_z : W_prot z_perp = W₁ z_perp + g := by
    simp [W_prot, hproj_eq, rankOneUpdate, hz_unit]
  have hprot_ne : W_prot ≠ W₁ := by
    intro heq
    have h1 := congrArg (fun L => L z_perp) heq
    rw [hprot_z] at h1
    exact hg_ne (add_eq_left.mp h1)
  have hprot_U : ∀ v ∈ Submodule.span ℝ (Set.range u), W_prot v = W₁ v := fun v hv => by
    simp [W_prot, orthProjectedUpdate, hp.ann_U v hv]
  have hshift_v : ΔW_mix v_star = g := by
    have hz_v : inner ℝ z_perp v_star = 0 := inner_eq_zero_mem_span u hz_orth v_star hv_mem
    simp [ΔW_mix, rankOneUpdate, inner_add_left, hv_unit, hz_v]
  have hbad_flip_1 : inner ℝ (W_bad v_star) t₁ < inner ℝ (W_bad v_star) t₂ := by
    have hdiff_eq : inner ℝ (W_bad v_star) t₂ - inner ℝ (W_bad v_star) t₁ =
        α * ‖t₂ - t₁‖ ^ 2 - (h₁ - h₂) := by
      simp only [W_bad, LinearMap.add_apply, hshift_v, g, inner_add_left, real_inner_smul_left]
      have hin : inner ℝ (t₂ - t₁) t₂ - inner ℝ (t₂ - t₁) t₁ = ‖t₂ - t₁‖ ^ 2 := by
        rw [← inner_sub_right, real_inner_self_eq_norm_sq]
      linear_combination α * hin
    have hgt : h₁ - h₂ < α * ‖t₂ - t₁‖ ^ 2 := (div_lt_iff₀ hndiff_pos).mp hα
    linarith
  have hprot_margin_1 : inner ℝ (W_prot v_star) t₂ < inner ℝ (W_prot v_star) t₁ := by
    rw [hprot_U v_star hv_mem]
    exact hmargin
  refine ⟨hg_ne, hproto, hproj_eq, hprot_z, hprot_ne, hprot_U, fun c hc => ?_⟩
  have hsc_bad := isotropic_decay_scale_invariance W_bad hc
  have hsc_prot := isotropic_decay_scale_invariance W_prot hc
  have hbad_flip_c : inner ℝ ((c • W_bad) v_star) t₁ < inner ℝ ((c • W_bad) v_star) t₂ :=
    (hsc_bad.2 v_star t₂ t₁).1.mpr hbad_flip_1
  have hprot_margin_c : inner ℝ ((c • W_prot) v_star) t₂ < inner ℝ ((c • W_prot) v_star) t₁ :=
    (hsc_prot.2 v_star t₁ t₂).1.mpr hprot_margin_1
  have hcore_bad := twoOsc_core_w23 hr₁ hr₂
    (inner ℝ ((c • W_bad) v_star) t₁) (inner ℝ ((c • W_bad) v_star) t₂)
  have hcore_prot := twoOsc_core_w23 hr₁ hr₂
    (inner ℝ ((c • W_prot) v_star) t₁) (inner ℝ ((c • W_prot) v_star) t₂)
  exact ⟨hsc_bad.1 v_star t₁, hsc_prot.1 v_star t₁, hbad_flip_c, hprot_margin_c,
    hcore_bad.ode, hcore_bad.energy_deriv, hcore_bad.lt_diss hbad_flip_c,
    hcore_bad.lt_re_lim hbad_flip_c, hcore_bad.lt_im_lim hbad_flip_c,
    hcore_prot.ode, hcore_prot.energy_deriv, hcore_prot.gt_diss hprot_margin_c,
    hcore_prot.gt_re_lim hprot_margin_c, hcore_prot.gt_im_lim hprot_margin_c⟩

/-- **WAVE 23 THEOREM 2 (`.rooted` via `Foundation.Rung0.loheRHS`):**
Uniform Isotropic Decay Scale-Invariance & Structure-Agnostic Rank-`r` Orthogonal Subspace
Protection (`P_⊥ = I - U Uᵀ`) vs. Byte-Matched Continuous-Target `(x, y)` Prototype Replay
Rank-Nullity Impossibility, Mixed `v_star + z_perp` Update (`W_prot ≠ W₁`), & Uniform-Decay-Invariant
`loheRHS` Recall Erasure (`d442 B2 + M5` / `LEARNING-3`). -/
theorem rank_r_subspace_protection_vs_byte_matched_continuous_replay_rank_nullity :
    -- (a) Identical isotropic weight decay W ↦ c • W preserves cosine similarity & inner-product order
    (∀ {D D_out : ℕ} (W : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out)) (c : ℝ),
      0 < c →
      (∀ (x : EuclideanSpace ℝ (Fin D)) (t : EuclideanSpace ℝ (Fin D_out)),
        cosSim ((c • W) x) t = cosSim (W x) t) ∧
      (∀ (x : EuclideanSpace ℝ (Fin D)) (t₁ t₂ : EuclideanSpace ℝ (Fin D_out)),
        (inner ℝ ((c • W) x) t₂ < inner ℝ ((c • W) x) t₁ ↔
          inner ℝ (W x) t₂ < inner ℝ (W x) t₁) ∧
        (inner ℝ ((c • W) x) t₂ ≤ inner ℝ ((c • W) x) t₁ ↔
          inner ℝ (W x) t₂ ≤ inner ℝ (W x) t₁))) ∧
    -- (b) Structure-agnostic rank-r orthogonal protection P_⊥ (zero antipodal/axis assumptions)
    (∀ {D D_out r : ℕ} (u : Fin r → EuclideanSpace ℝ (Fin D)),
      Orthonormal ℝ u →
      let U := Submodule.span ℝ (Set.range u)
      Module.finrank ℝ U = r ∧
      (∀ i : Fin r, projOrthSubspace u (u i) = 0) ∧
      (∀ v ∈ U, projOrthSubspace u v = 0) ∧
      (∀ x : EuclideanSpace ℝ (Fin D), ∀ v ∈ U, inner ℝ (projOrthSubspace u x) v = 0) ∧
      (∀ x : EuclideanSpace ℝ (Fin D),
        projOrthSubspace u (projOrthSubspace u x) = projOrthSubspace u x) ∧
      (∀ x : EuclideanSpace ℝ (Fin D),
        ‖x‖ ^ 2 = ‖projSubspaceLM u x‖ ^ 2 + ‖projOrthSubspace u x‖ ^ 2) ∧
      (∀ (W₁ ΔW : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out)),
        (∀ i : Fin r, ΔW (u i) = 0) →
        ∀ v ∈ U, ΔW v = 0 ∧ (W₁ + ΔW) v = W₁ v) ∧
      (∀ (W₁ ΔW : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out)),
        (∀ v ∈ U, orthProjectedUpdate u ΔW v = 0 ∧ (W₁ + orthProjectedUpdate u ΔW) v = W₁ v) ∧
        (∀ z : EuclideanSpace ℝ (Fin D), (∀ i : Fin r, inner ℝ z (u i) = 0) →
          orthProjectedUpdate u ΔW z = ΔW z))) ∧
    -- (c) Byte-matched continuous (x, y) prototype replay rank-nullity impossibility (arbitrary x)
    (∀ {D D_out r m : ℕ},
      0 < D_out → 1 ≤ r → m * (D + D_out) ≤ r * D →
      m < r ∧
      (D_out = D → 0 < D → 2 * m ≤ r) ∧
      (∀ (u : Fin r → EuclideanSpace ℝ (Fin D)), Orthonormal ℝ u →
        ∀ (x : Fin m → EuclideanSpace ℝ (Fin D)),
        let U := Submodule.span ℝ (Set.range u)
        let Φ := protoEvalOnSubspace U x
        r - m ≤ Module.finrank ℝ (LinearMap.ker Φ) ∧
        ∃ v_star : EuclideanSpace ℝ (Fin D),
          v_star ∈ U ∧ ‖v_star‖ = 1 ∧ ∀ j : Fin m, inner ℝ v_star (x j) = 0)) ∧
    -- (d) Mixed Day-2 update (v_star + z_perp): 100% replay invisibility, nonzero P_⊥ plasticity
    --     (W_prot ≠ W₁), AND uniform-decay-coupled (∀ c > 0) twoOscAmpQuat loheRHS recall erasure vs. retention
    (∀ {D D_out r m : ℕ}
      (u : Fin r → EuclideanSpace ℝ (Fin D))
      (x : Fin m → EuclideanSpace ℝ (Fin D))
      (v_star z_perp : EuclideanSpace ℝ (Fin D))
      (W₁ : EuclideanSpace ℝ (Fin D) →ₗ[ℝ] EuclideanSpace ℝ (Fin D_out)),
      Orthonormal ℝ u →
      (∀ j : Fin m, x j ∈ Submodule.span ℝ (Set.range u)) →
      v_star ∈ Submodule.span ℝ (Set.range u) →
      ‖v_star‖ = 1 →
      (∀ j : Fin m, inner ℝ v_star (x j) = 0) →
      (∀ i : Fin r, inner ℝ z_perp (u i) = 0) →
      ‖z_perp‖ = 1 →
      (∀ (g : EuclideanSpace ℝ (Fin D_out)) (y : Fin m → EuclideanSpace ℝ (Fin D_out))
          (w_rep : Fin m → ℝ),
        let ΔW_mix := rankOneUpdate (v_star + z_perp) g
        let W_bad := W₁ + ΔW_mix
        let W_prot := W₁ + orthProjectedUpdate u ΔW_mix
        -- (1) 100% replay invisibility across every Day-1 prototype & every weighted MSE replay loss
        (∀ j : Fin m, ΔW_mix (x j) = 0 ∧ W_bad (x j) = W₁ (x j) ∧
          mseLoss (y j) (W_bad (x j)) = mseLoss (y j) (W₁ (x j))) ∧
        (∑ j : Fin m, w_rep j * mseLoss (y j) (W_bad (x j)) =
          ∑ j : Fin m, w_rep j * mseLoss (y j) (W₁ (x j))) ∧
        -- (2) Exact Day-1 shift ‖g‖ on v_star vs. exact 0 on all of U + genuine nonzero plasticity on z_perp
        ΔW_mix v_star = g ∧
        ‖W_bad v_star - W₁ v_star‖ = ‖g‖ ∧
        (g ≠ 0 → 0 < ‖W_bad v_star - W₁ v_star‖) ∧
        orthProjectedUpdate u ΔW_mix = rankOneUpdate z_perp g ∧
        W_prot z_perp = W₁ z_perp + g ∧
        ‖W_prot z_perp - W₁ z_perp‖ = ‖g‖ ∧
        (g ≠ 0 → W_prot ≠ W₁) ∧
        (∀ v ∈ Submodule.span ℝ (Set.range u), W_prot v = W₁ v)) ∧
      -- (3) Direct twoOscAmpQuat loheRHS Day-1 recall reversal vs. P_⊥ retention under EVERY decay c > 0
      (∀ (t₁ t₂ : EuclideanSpace ℝ (Fin D_out)) (r₁ r₂ α : ℝ),
        0 < r₁ → 0 < r₂ →
        let h₁ := inner ℝ (W₁ v_star) t₁
        let h₂ := inner ℝ (W₁ v_star) t₂
        h₂ < h₁ → t₂ ≠ t₁ →
        (h₁ - h₂) / ‖t₂ - t₁‖ ^ 2 < α →
        let g := α • (t₂ - t₁)
        let ΔW_mix := rankOneUpdate (v_star + z_perp) g
        let W_bad := W₁ + ΔW_mix
        let W_prot := W₁ + orthProjectedUpdate u ΔW_mix
        g ≠ 0 ∧
        (∀ j : Fin m, W_bad (x j) = W₁ (x j)) ∧
        orthProjectedUpdate u ΔW_mix = rankOneUpdate z_perp g ∧
        W_prot z_perp = W₁ z_perp + g ∧
        W_prot ≠ W₁ ∧
        (∀ v ∈ Submodule.span ℝ (Set.range u), W_prot v = W₁ v) ∧
        ∀ c : ℝ, 0 < c →
          let h₁_bad := inner ℝ ((c • W_bad) v_star) t₁
          let h₂_bad := inner ℝ ((c • W_bad) v_star) t₂
          let h₁_prot := inner ℝ ((c • W_prot) v_star) t₁
          let h₂_prot := inner ℝ ((c • W_prot) v_star) t₂
          let q_bad := twoOscAmpQuatW23 r₁ r₂ h₁_bad h₂_bad
          let q_prot := twoOscAmpQuatW23 r₁ r₂ h₁_prot h₂_prot
          cosSim ((c • W_bad) v_star) t₁ = cosSim (W_bad v_star) t₁ ∧
          cosSim ((c • W_prot) v_star) t₁ = cosSim (W_prot v_star) t₁ ∧
          h₁_bad < h₂_bad ∧
          h₂_prot < h₁_prot ∧
          (∀ τ : ℝ, HasDerivAt q_bad
            (loheRHS (q_bad τ) (-diagDriveQuatW23 ![h₁_bad, h₂_bad, 0, 0] (q_bad τ))) τ) ∧
          (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW23 h₁_bad h₂_bad (q_bad t))
            (-(‖loheRHS (q_bad τ) (-diagDriveQuatW23 ![h₁_bad, h₂_bad, 0, 0] (q_bad τ))‖ ^ 2)) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q_bad τ) (-diagDriveQuatW23 ![h₁_bad, h₂_bad, 0, 0] (q_bad τ))‖ ^ 2) < 0) ∧
          Tendsto (fun τ : ℝ => (q_bad τ).re) atTop (nhds 0) ∧
          Tendsto (fun τ : ℝ => (q_bad τ).imI) atTop (nhds 1) ∧
          (∀ τ : ℝ, HasDerivAt q_prot
            (loheRHS (q_prot τ) (-diagDriveQuatW23 ![h₁_prot, h₂_prot, 0, 0] (q_prot τ))) τ) ∧
          (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW23 h₁_prot h₂_prot (q_prot t))
            (-(‖loheRHS (q_prot τ) (-diagDriveQuatW23 ![h₁_prot, h₂_prot, 0, 0] (q_prot τ))‖ ^ 2)) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q_prot τ) (-diagDriveQuatW23 ![h₁_prot, h₂_prot, 0, 0] (q_prot τ))‖ ^ 2) < 0) ∧
          Tendsto (fun τ : ℝ => (q_prot τ).re) atTop (nhds 1) ∧
          Tendsto (fun τ : ℝ => (q_prot τ).imI) atTop (nhds 0))) ∧
    -- (e) Concrete end-to-end non-vacuous witness: D = 64, D_out = 64, r = 4 instantiating BOTH (c) AND (d)
    (Orthonormal ℝ canonFrame4in64 ∧
     Module.finrank ℝ (Submodule.span ℝ (Set.range canonFrame4in64)) = 4 ∧
     ‖canonPerp4in64‖ = 1 ∧
     (∀ i : Fin 4, inner ℝ canonPerp4in64 (canonFrame4in64 i) = 0) ∧
     ∀ (m : ℕ), m * (64 + 64) ≤ 4 * 64 →
       m ≤ 2 ∧ m < 4 ∧
       (∀ (u : Fin 4 → EuclideanSpace ℝ (Fin 64)), Orthonormal ℝ u →
         ∀ (x : Fin m → EuclideanSpace ℝ (Fin 64)),
         let U := Submodule.span ℝ (Set.range u)
         let Φ := protoEvalOnSubspace U x
         2 ≤ Module.finrank ℝ (LinearMap.ker Φ) ∧
         ∃ v_star : EuclideanSpace ℝ (Fin 64),
           v_star ∈ U ∧ ‖v_star‖ = 1 ∧ ∀ j : Fin m, inner ℝ v_star (x j) = 0) ∧
       -- Concrete instantiation of (d)(3) on canonFrame4in64 with W₁ = rankOneUpdate v_star e₀, t₁ = e₀, t₂ = e₁, α = 2
       (∀ (x : Fin m → EuclideanSpace ℝ (Fin 64)),
         (∀ j : Fin m, x j ∈ Submodule.span ℝ (Set.range canonFrame4in64)) →
         ∃ v_star : EuclideanSpace ℝ (Fin 64),
           v_star ∈ Submodule.span ℝ (Set.range canonFrame4in64) ∧
           ‖v_star‖ = 1 ∧
           (∀ j : Fin m, inner ℝ v_star (x j) = 0) ∧
           let t₁ : EuclideanSpace ℝ (Fin 64) := EuclideanSpace.single (0 : Fin 64) (1 : ℝ)
           let t₂ : EuclideanSpace ℝ (Fin 64) := EuclideanSpace.single (1 : Fin 64) (1 : ℝ)
           let W₁ := rankOneUpdate v_star t₁
           let g := (2 : ℝ) • (t₂ - t₁)
           let ΔW_mix := rankOneUpdate (v_star + canonPerp4in64) g
           let W_bad := W₁ + ΔW_mix
           let W_prot := W₁ + orthProjectedUpdate canonFrame4in64 ΔW_mix
           (∀ j : Fin m, W_bad (x j) = W₁ (x j)) ∧
           W_prot ≠ W₁ ∧
           W_prot canonPerp4in64 = W₁ canonPerp4in64 + g ∧
           ∀ c : ℝ, 0 < c →
             let h₁_bad := inner ℝ ((c • W_bad) v_star) t₁
             let h₂_bad := inner ℝ ((c • W_bad) v_star) t₂
             let h₁_prot := inner ℝ ((c • W_prot) v_star) t₁
             let h₂_prot := inner ℝ ((c • W_prot) v_star) t₂
             h₁_bad < h₂_bad ∧ h₂_prot < h₁_prot ∧
             Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 1 1 h₁_bad h₂_bad τ).re) atTop (nhds 0) ∧
             Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 1 1 h₁_bad h₂_bad τ).imI) atTop (nhds 1) ∧
             Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 1 1 h₁_prot h₂_prot τ).re) atTop (nhds 1) ∧
             Tendsto (fun τ : ℝ => (twoOscAmpQuatW23 1 1 h₁_prot h₂_prot τ).imI) atTop (nhds 0))) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro D D_out W c hc
    exact isotropic_decay_scale_invariance W hc
  · intro D D_out r u hu
    have hp := projOrthSubspace_properties u hu
    refine ⟨hp.finrank_U, hp.ann_basis, hp.ann_U, hp.orth_U, hp.idemp, hp.pyth, ?_, ?_⟩
    · intro W₁ ΔW hann
      exact annihilating_update_preserves_subspace u W₁ ΔW hann
    · intro W₁ ΔW
      refine ⟨?_, fun z hz => ?_⟩
      · exact annihilating_update_preserves_subspace u W₁ (orthProjectedUpdate u ΔW)
          fun i => by simp [orthProjectedUpdate, hp.ann_basis i]
      · simp [orthProjectedUpdate, hp.fix_perp z hz]
  · intro D D_out r m hDout hr hbud
    have hb := byte_budget_forces_m_lt_r hDout hr hbud
    exact ⟨hb.1, hb.2, fun u hu x => exists_unit_mem_span_orth_prototypes u hu hb.1 x⟩
  · intro D D_out r m u x v_star z_perp W₁ hu hx_mem hv_mem hv_unit hv_orth hz_orth hz_unit
    have hp := projOrthSubspace_properties u hu
    refine ⟨?_, ?_⟩
    · intro g y w_rep
      have hproto : ∀ j : Fin m,
          rankOneUpdate (v_star + z_perp) g (x j) = 0 ∧
          (W₁ + rankOneUpdate (v_star + z_perp) g) (x j) = W₁ (x j) ∧
          mseLoss (y j) ((W₁ + rankOneUpdate (v_star + z_perp) g) (x j)) =
            mseLoss (y j) (W₁ (x j)) := by
        intro j
        have hz_xj : inner ℝ z_perp (x j) = 0 := inner_eq_zero_mem_span u hz_orth (x j) (hx_mem j)
        have h0 : rankOneUpdate (v_star + z_perp) g (x j) = 0 := by
          simp [rankOneUpdate, inner_add_left, hv_orth j, hz_xj]
        have h1 : (W₁ + rankOneUpdate (v_star + z_perp) g) (x j) = W₁ (x j) := by
          simp [h0]
        exact ⟨h0, h1, by rw [h1]⟩
      have hsum : ∑ j : Fin m, w_rep j * mseLoss (y j) ((W₁ + rankOneUpdate (v_star + z_perp) g) (x j)) =
          ∑ j : Fin m, w_rep j * mseLoss (y j) (W₁ (x j)) :=
        Finset.sum_congr rfl fun j _ => by rw [(hproto j).2.2]
      have hz_v : inner ℝ z_perp v_star = 0 := inner_eq_zero_mem_span u hz_orth v_star hv_mem
      have hshift : rankOneUpdate (v_star + z_perp) g v_star = g := by
        simp [rankOneUpdate, inner_add_left, hv_unit, hz_v]
      have hnorm_shift : ‖(W₁ + rankOneUpdate (v_star + z_perp) g) v_star - W₁ v_star‖ = ‖g‖ := by
        simp [hshift]
      have hproj_eq : orthProjectedUpdate u (rankOneUpdate (v_star + z_perp) g) =
          rankOneUpdate z_perp g :=
        orthProjectedUpdate_mixed_eq u hu hv_mem hz_orth g
      have hprot_z : (W₁ + orthProjectedUpdate u (rankOneUpdate (v_star + z_perp) g)) z_perp =
          W₁ z_perp + g := by
        rw [LinearMap.add_apply, hproj_eq]
        simp [rankOneUpdate, hz_unit]
      have hnorm_z : ‖(W₁ + orthProjectedUpdate u (rankOneUpdate (v_star + z_perp) g)) z_perp -
          W₁ z_perp‖ = ‖g‖ := by
        simp [hprot_z]
      have hprot_ne : g ≠ 0 → W₁ + orthProjectedUpdate u (rankOneUpdate (v_star + z_perp) g) ≠ W₁ := by
        intro hg heq
        have h1 := congrArg (fun L => L z_perp) heq
        rw [hprot_z] at h1
        exact hg (add_eq_left.mp h1)
      have hprot_all : ∀ v ∈ Submodule.span ℝ (Set.range u),
          (W₁ + orthProjectedUpdate u (rankOneUpdate (v_star + z_perp) g)) v = W₁ v := fun v hv => by
        simp [orthProjectedUpdate, hp.ann_U v hv]
      exact ⟨hproto, hsum, hshift, hnorm_shift,
        fun hg => by rw [hnorm_shift]; exact norm_pos_iff.mpr hg,
        hproj_eq, hprot_z, hnorm_z, hprot_ne, hprot_all⟩
    · intro t₁ t₂ r₁ r₂ α hr₁ hr₂
      dsimp only
      intro hmargin hne hα
      exact mixed_update_lohe_erasure_vs_orth_protection u x v_star z_perp W₁
        hu hx_mem hv_mem hv_unit hv_orth hz_orth hz_unit t₁ t₂ r₁ r₂ α hr₁ hr₂ hmargin hne hα
  · have hcf := canonFrame4in64_orthonormal
    have hcf_rank : Module.finrank ℝ (Submodule.span ℝ (Set.range canonFrame4in64)) = 4 := by
      simpa [Fintype.card_fin] using finrank_span_eq_card hcf.linearIndependent
    have hcp := canonPerp4in64_props
    refine ⟨hcf, hcf_rank, hcp.1, hcp.2, fun m hbud => ?_⟩
    have hm2 : m ≤ 2 := by omega
    have hm4 : m < 4 := by omega
    refine ⟨hm2, hm4, fun u hu x => ?_, fun x hx_mem => ?_⟩
    · have hrn := exists_unit_mem_span_orth_prototypes u hu hm4 x
      exact ⟨by omega, hrn.2⟩
    · rcases (exists_unit_mem_span_orth_prototypes canonFrame4in64 hcf hm4 x).2 with
        ⟨v_star, hv_mem, hv_unit, hv_orth⟩
      set t₁ : EuclideanSpace ℝ (Fin 64) := EuclideanSpace.single (0 : Fin 64) (1 : ℝ)
      set t₂ : EuclideanSpace ℝ (Fin 64) := EuclideanSpace.single (1 : Fin 64) (1 : ℝ)
      set W₁ := rankOneUpdate v_star t₁
      have hfull := orthonormal_iff_ite.mp
        (EuclideanSpace.orthonormal_single (ι := Fin 64) (𝕜 := ℝ))
      have ht1_norm : ‖t₁‖ = 1 := by simp [t₁]
      have ht2_norm : ‖t₂‖ = 1 := by simp [t₂]
      have ht12_orth : inner ℝ t₁ t₂ = 0 := by
        have h := hfull (0 : Fin 64) (1 : Fin 64)
        simpa [t₁, t₂] using h
      have hW1_v : W₁ v_star = t₁ := by simp [W₁, rankOneUpdate, hv_unit]
      have hh1 : inner ℝ (W₁ v_star) t₁ = 1 := by
        rw [hW1_v, real_inner_self_eq_norm_sq, ht1_norm]; norm_num
      have hh2 : inner ℝ (W₁ v_star) t₂ = 0 := by
        rw [hW1_v, ht12_orth]
      have hmargin : inner ℝ (W₁ v_star) t₂ < inner ℝ (W₁ v_star) t₁ := by linarith
      have hne : t₂ ≠ t₁ := by
        intro h
        have h1 : inner ℝ t₁ t₁ = 0 := by rw [h] at ht12_orth; exact ht12_orth
        rw [real_inner_self_eq_norm_sq, ht1_norm] at h1
        norm_num at h1
      have hnsq : ‖t₂ - t₁‖ ^ 2 = 2 := by
        rw [norm_sub_sq_real, ht2_norm, ht1_norm, real_inner_comm, ht12_orth]
        norm_num
      have hα : (inner ℝ (W₁ v_star) t₁ - inner ℝ (W₁ v_star) t₂) / ‖t₂ - t₁‖ ^ 2 < (2 : ℝ) := by
        rw [hh1, hh2, hnsq]; norm_num
      obtain ⟨_, hbad_proto, _, hprot_z, hprot_ne, _, hdecay⟩ :=
        mixed_update_lohe_erasure_vs_orth_protection canonFrame4in64 x v_star
          canonPerp4in64 W₁ hcf hx_mem hv_mem hv_unit hv_orth hcp.2 hcp.1 t₁ t₂ 1 1 2
          one_pos one_pos hmargin hne hα
      refine ⟨v_star, hv_mem, hv_unit, hv_orth, hbad_proto, hprot_ne, hprot_z, fun c hc => ?_⟩
      obtain ⟨_, _, hbad_flip, hprot_ok, _, _, _, hbad_re, hbad_im, _, _, _, hprot_re, hprot_im⟩ :=
        hdecay c hc
      exact ⟨hbad_flip, hprot_ok, hbad_re, hbad_im, hprot_re, hprot_im⟩

end RankRProtectionVsByteMatchedReplay

/-! ============================================================================
    SECTION 3 — THEOREM 3: FINITE-CONTRAST NOISY-RIVAL-HEAD-START HALTING ON
    `twoOscAmpQuat` (`loheRHS`) VS. PREMATURE `c_min = 0` AND EVERY FIXED
    HORIZON `τ_fix ≤ τ_bar` (`d442 M1 + M2` / `LM-4`)
    ============================================================================ -/

section FiniteContrastNoisyHalting

/-- Exact crossover time `log (r₂ / r₁) / Δ` at which true winner `(q τ).re` overtakes the
noisy head-start rival `(q τ).imI` (`0 < r₁ < r₂`, `0 < Δ`). -/
def crossoverTime (r₁ r₂ Δ : ℝ) : ℝ :=
  Real.log (r₂ / r₁) / Δ

/-- Rival-lead contrast `(q.imI - q.re) / q.imI = runnerUpContrast q.imI q.re` (positive while
the rival leads on `[0, τ_cross)`, zero at `τ_cross`, negative after `τ_cross`). -/
def rivalContrast (q : ℍ) : ℝ :=
  runnerUpContrastW23 q.imI q.re

/-- Zero-oracle blind leader contrast `max ((re - imI)/re) ((imI - re)/imI)`: checks the contrast
of whichever oscillator currently leads WITHOUT knowing which index is the true winner. -/
def leaderContrast (q : ℍ) : ℝ :=
  max (runnerUpContrastW23 q.re q.imI) (rivalContrast q)

/-- Weighted mean adaptive halting time `(1 - p) * τ_e + p * τ_h` on an Easy/Hard mixture with
Hard-query fraction `p ∈ (0, 1)`. -/
def mixMeanHaltTime (p τ_e τ_h : ℝ) : ℝ :=
  (1 - p) * τ_e + p * τ_h

/-- Exact sharp critical Hard-query fraction `log (r₂ / r₁) / log ((r₂ / r₁) / (1 - c_min))`:
raw-argmax weighted-mixture dominance `τ_bar < τ_cross(Δ_hard)` holds **iff**
`(1 - p) * (Δ_hard / Δ_easy) + p < pCrit`, so `p < pCrit` is necessary (impossible for `p ≥ pCrit`,
including the equal-weight `p = 1/2` split since `pCrit < 1/2 ↔ 1 - r₁/r₂ < c_min`) and becomes
sufficient once `Δ_easy > Δ_hard * (1 - p) / (pCrit - p)` is sufficiently large. -/
def pCrit (r₁ r₂ c_min : ℝ) : ℝ :=
  Real.log (r₂ / r₁) / Real.log ((r₂ / r₁) / (1 - c_min))

/-- Named pack for crossover trichotomy at `τ_c = crossoverTime r₁ r₂ (h₁ - h₂)`. -/
private structure CrossoverPack (r₁ r₂ h₁ h₂ : ℝ) : Prop where
  lt_iff : ∀ τ : ℝ, (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).re < (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).imI ↔
    τ < crossoverTime r₁ r₂ (h₁ - h₂)
  eq_iff : ∀ τ : ℝ, (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).re = (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).imI ↔
    τ = crossoverTime r₁ r₂ (h₁ - h₂)
  gt_iff : ∀ τ : ℝ, (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).imI < (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).re ↔
    crossoverTime r₁ r₂ (h₁ - h₂) < τ

/-- Named pack for `rivalContrast` and blind `leaderContrast` laws along `twoOscAmpQuat`. -/
private structure RivalContrastPack (r₁ r₂ h₁ h₂ : ℝ) : Prop where
  tc_pos : 0 < crossoverTime r₁ r₂ (h₁ - h₂)
  riv_eq : ∀ τ : ℝ, rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) =
    1 - (r₁ / r₂) * Real.exp ((h₁ - h₂) * τ)
  riv_deriv : ∀ τ : ℝ,
    HasDerivAt (fun t => rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ t))
      (-((h₁ - h₂) * (r₁ / r₂) * Real.exp ((h₁ - h₂) * τ))) τ
  riv_strict_dec : ∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ →
    rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ₂) <
      rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ₁)
  riv_zero : rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ 0) = 1 - r₁ / r₂
  riv_tc : rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ (crossoverTime r₁ r₂ (h₁ - h₂))) = 0
  riv_box : ∀ τ : ℝ, 0 ≤ τ → τ ≤ crossoverTime r₁ r₂ (h₁ - h₂) →
    0 ≤ rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) ∧
    rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) ≤ 1 - r₁ / r₂
  riv_le_peak : ∀ τ : ℝ, 0 ≤ τ → rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) ≤ 1 - r₁ / r₂
  lead_pre : ∀ τ : ℝ, τ ≤ crossoverTime r₁ r₂ (h₁ - h₂) →
    leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) =
      rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ)
  lead_post : ∀ τ : ℝ, crossoverTime r₁ r₂ (h₁ - h₂) ≤ τ →
    leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) =
      runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).re
        (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).imI
  lead_zero : leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ 0) = 1 - r₁ / r₂
  lead_zero_pos : 0 < leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ 0)
  rival_leads_zero : (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ 0).re < (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ 0).imI

/-- Named pack for bounded head-start structural equivalences (`2 * τ_cross < τ_halt ↔ pCrit < 1/2 ↔
1 - r₁ / r₂ < c_min`). -/
private structure BoundedHeadstartPack (r₁ r₂ c_min Δ : ℝ) : Prop where
  ratio_iff : 1 - r₁ / r₂ < c_min ↔ r₂ / r₁ < 1 / (1 - c_min)
  tc_lt_th : crossoverTime r₁ r₂ Δ < contrastHaltTimeW23 r₁ r₂ c_min Δ
  two_tc_lt_th_iff : 2 * crossoverTime r₁ r₂ Δ < contrastHaltTimeW23 r₁ r₂ c_min Δ ↔
    1 - r₁ / r₂ < c_min
  pcrit_pos : 0 < pCrit r₁ r₂ c_min
  pcrit_lt_half_iff : pCrit r₁ r₂ c_min < 1 / 2 ↔ 1 - r₁ / r₂ < c_min

private lemma crossover_trichotomy {r₁ r₂ h₁ h₂ : ℝ}
    (hr₁ : 0 < r₁) (hr₂ : 0 < r₂) (hh : h₂ < h₁) :
    CrossoverPack r₁ r₂ h₁ h₂ := by
  set Δ := h₁ - h₂
  set q := twoOscAmpQuatW23 r₁ r₂ h₁ h₂
  set τ_c := crossoverTime r₁ r₂ Δ
  have hΔ : 0 < Δ := sub_pos.mpr hh
  have hrat := (twoOsc_core_w23 hr₁ hr₂ h₁ h₂).gt_ratio hh
  have hr_pos : 0 < r₂ / r₁ := div_pos hr₂ hr₁
  have hlt : ∀ τ : ℝ, (q τ).re < (q τ).imI ↔ τ < τ_c := fun τ => by
    have hre_pos : 0 < (q τ).re := (twoOsc_pos_coords_w23 hr₁ hr₂ h₁ h₂ τ).1
    calc (q τ).re < (q τ).imI
        ↔ (1 : ℝ) < (q τ).imI / (q τ).re := (one_lt_div hre_pos).symm
      _ ↔ (1 : ℝ) < (r₂ / r₁) * Real.exp (-Δ * τ) := by rw [hrat τ]
      _ ↔ Real.exp (Δ * τ) < r₂ / r₁ := by
          have hexp_pos : 0 < Real.exp (Δ * τ) := Real.exp_pos _
          have hmul : (r₂ / r₁) * Real.exp (-Δ * τ) = (r₂ / r₁) / Real.exp (Δ * τ) := by
            rw [show -Δ * τ = -(Δ * τ) by ring, Real.exp_neg, ← div_eq_mul_inv]
          rw [hmul, one_lt_div hexp_pos]
      _ ↔ Δ * τ < Real.log (r₂ / r₁) := by
          rw [← Real.log_lt_log_iff (Real.exp_pos _) hr_pos, Real.log_exp]
      _ ↔ τ < τ_c := by
          unfold τ_c crossoverTime
          rw [lt_div_iff₀ hΔ, mul_comm]
  have hgt : ∀ τ : ℝ, (q τ).imI < (q τ).re ↔ τ_c < τ := fun τ => by
    have hre_pos : 0 < (q τ).re := (twoOsc_pos_coords_w23 hr₁ hr₂ h₁ h₂ τ).1
    calc (q τ).imI < (q τ).re
        ↔ (q τ).imI / (q τ).re < 1 := (div_lt_one hre_pos).symm
      _ ↔ (r₂ / r₁) * Real.exp (-Δ * τ) < 1 := by rw [hrat τ]
      _ ↔ r₂ / r₁ < Real.exp (Δ * τ) := by
          have hexp_pos : 0 < Real.exp (Δ * τ) := Real.exp_pos _
          have hmul : (r₂ / r₁) * Real.exp (-Δ * τ) = (r₂ / r₁) / Real.exp (Δ * τ) := by
            rw [show -Δ * τ = -(Δ * τ) by ring, Real.exp_neg, ← div_eq_mul_inv]
          rw [hmul, div_lt_one hexp_pos]
      _ ↔ Real.log (r₂ / r₁) < Δ * τ := by
          rw [← Real.log_lt_log_iff hr_pos (Real.exp_pos _), Real.log_exp]
      _ ↔ τ_c < τ := by
          unfold τ_c crossoverTime
          rw [div_lt_iff₀ hΔ, mul_comm]
  have heq : ∀ τ : ℝ, (q τ).re = (q τ).imI ↔ τ = τ_c := fun τ => by
    constructor
    · intro h
      by_contra hne
      rcases lt_or_gt_of_ne hne with h1 | h2
      · linarith [(hlt τ).mpr h1]
      · linarith [(hgt τ).mpr h2]
    · intro h
      by_contra hne
      rcases lt_or_gt_of_ne hne with h1 | h2
      · linarith [(hlt τ).mp h1]
      · linarith [(hgt τ).mp h2]
  exact ⟨hlt, heq, hgt⟩

private lemma rivalContrast_and_leaderContrast_laws {r₁ r₂ h₁ h₂ : ℝ}
    (hr₁ : 0 < r₁) (hr₁₂ : r₁ < r₂) (hh : h₂ < h₁) :
    RivalContrastPack r₁ r₂ h₁ h₂ := by
  have hr₂ : 0 < r₂ := lt_trans hr₁ hr₁₂
  set Δ := h₁ - h₂
  set q := twoOscAmpQuatW23 r₁ r₂ h₁ h₂
  set τ_c := crossoverTime r₁ r₂ Δ
  have hΔ : 0 < Δ := sub_pos.mpr hh
  have hrat := (twoOsc_core_w23 hr₁ hr₂ h₁ h₂).gt_ratio hh
  have htri := crossover_trichotomy hr₁ hr₂ hh
  have hτc_pos : 0 < τ_c := div_pos (Real.log_pos ((one_lt_div hr₁).mpr hr₁₂)) hΔ
  have hinv_rat : ∀ τ : ℝ, (q τ).re / (q τ).imI = (r₁ / r₂) * Real.exp (Δ * τ) := fun τ => by
    calc (q τ).re / (q τ).imI = ((q τ).imI / (q τ).re)⁻¹ := (inv_div _ _).symm
      _ = ((r₂ / r₁) * Real.exp (-Δ * τ))⁻¹ := by rw [hrat τ]
      _ = (r₁ / r₂) * Real.exp (Δ * τ) := by
          rw [mul_inv, inv_div, ← Real.exp_neg]
          congr 2; ring
  have hriv_eq : ∀ τ : ℝ, rivalContrast (q τ) = 1 - (r₁ / r₂) * Real.exp (Δ * τ) := fun τ => by
    have him_pos : 0 < (q τ).imI := (twoOsc_pos_coords_w23 hr₁ hr₂ h₁ h₂ τ).2
    unfold rivalContrast runnerUpContrastW23 FluentRoleBoundSpeechAndEpisodicReturn.runnerUpContrast
    rw [sub_div, div_self him_pos.ne', hinv_rat τ]
  have hriv_deriv : ∀ τ : ℝ, HasDerivAt (fun t => rivalContrast (q t))
      (-(Δ * (r₁ / r₂) * Real.exp (Δ * τ))) τ := fun τ => by
    have hfun : (fun t => rivalContrast (q t)) = fun t => 1 - (r₁ / r₂) * Real.exp (Δ * t) :=
      funext hriv_eq
    rw [hfun]
    have hlin : HasDerivAt (fun t : ℝ => Δ * t) Δ τ := by
      simpa using (hasDerivAt_id τ).const_mul Δ
    have hexp := hlin.exp.const_mul (r₁ / r₂)
    convert (hasDerivAt_const τ (1 : ℝ)).sub hexp using 1
    ring
  have hriv_dec : ∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ → rivalContrast (q τ₂) < rivalContrast (q τ₁) := by
    intro τ₁ τ₂ hlt
    rw [hriv_eq τ₁, hriv_eq τ₂]
    have hexp : Real.exp (Δ * τ₁) < Real.exp (Δ * τ₂) :=
      Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left hlt hΔ)
    have hrpos : 0 < r₁ / r₂ := div_pos hr₁ hr₂
    nlinarith
  have hriv0 : rivalContrast (q 0) = 1 - r₁ / r₂ := by
    rw [hriv_eq 0, mul_zero, Real.exp_zero, mul_one]
  have hriv0_pos : 0 < rivalContrast (q 0) := by
    rw [hriv0]
    linarith [(div_lt_one hr₂).mpr hr₁₂]
  have hriv_tc : rivalContrast (q τ_c) = 0 := by
    have heq : (q τ_c).re = (q τ_c).imI := (htri.eq_iff τ_c).mpr rfl
    unfold rivalContrast runnerUpContrastW23 FluentRoleBoundSpeechAndEpisodicReturn.runnerUpContrast
    rw [heq, sub_self, zero_div]
  have hge0_riv : ∀ τ : ℝ, 0 ≤ τ → rivalContrast (q τ) ≤ 1 - r₁ / r₂ := fun τ hτ => by
    rw [← hriv0]
    rcases eq_or_lt_of_le hτ with rfl | hpos
    · exact le_rfl
    · exact (hriv_dec 0 τ hpos).le
  have hbox : ∀ τ : ℝ, 0 ≤ τ → τ ≤ τ_c →
      0 ≤ rivalContrast (q τ) ∧ rivalContrast (q τ) ≤ 1 - r₁ / r₂ := fun τ h0 hle => by
    refine ⟨?_, hge0_riv τ h0⟩
    rw [← hriv_tc]
    rcases eq_or_lt_of_le hle with rfl | hlt
    · exact le_rfl
    · exact (hriv_dec τ τ_c hlt).le
  have hlead_le : ∀ τ : ℝ, τ ≤ τ_c → leaderContrast (q τ) = rivalContrast (q τ) := fun τ hle => by
    have hpos := twoOsc_pos_coords_w23 hr₁ hr₂ h₁ h₂ τ
    have hre_le : (q τ).re ≤ (q τ).imI := by
      rcases eq_or_lt_of_le hle with rfl | hlt
      · exact ((htri.eq_iff τ_c).mpr rfl).le
      · exact ((htri.lt_iff τ).mpr hlt).le
    have h1 : runnerUpContrastW23 (q τ).re (q τ).imI ≤ 0 :=
      div_nonpos_of_nonpos_of_nonneg (by linarith) hpos.1.le
    have h2 : 0 ≤ rivalContrast (q τ) :=
      div_nonneg (by linarith) hpos.2.le
    exact max_eq_right (le_trans h1 h2)
  have hlead_ge : ∀ τ : ℝ, τ_c ≤ τ →
      leaderContrast (q τ) = runnerUpContrastW23 (q τ).re (q τ).imI := fun τ hge => by
    have hpos := twoOsc_pos_coords_w23 hr₁ hr₂ h₁ h₂ τ
    have him_le : (q τ).imI ≤ (q τ).re := by
      rcases eq_or_lt_of_le hge with rfl | hlt
      · exact ((htri.eq_iff τ_c).mpr rfl).symm.le
      · exact ((htri.gt_iff τ).mpr hlt).le
    have h1 : 0 ≤ runnerUpContrastW23 (q τ).re (q τ).imI :=
      div_nonneg (by linarith) hpos.1.le
    have h2 : rivalContrast (q τ) ≤ 0 :=
      div_nonpos_of_nonpos_of_nonneg (by linarith) hpos.2.le
    exact max_eq_left (le_trans h2 h1)
  have hlead0 : leaderContrast (q 0) = 1 - r₁ / r₂ := by
    rw [hlead_le 0 hτc_pos.le, hriv0]
  exact ⟨hτc_pos, hriv_eq, hriv_deriv, hriv_dec, hriv0, hriv_tc, hbox, hge0_riv,
    hlead_le, hlead_ge, hlead0, by rw [hlead0, ← hriv0]; exact hriv0_pos,
    (htri.lt_iff 0).mpr hτc_pos⟩

/-- Exact two-way structural equivalences `2 * τ_cross < τ_halt ↔ pCrit < 1/2 ↔ 1 - r₁/r₂ < c_min`
under noisy rival head-start `0 < r₁ < r₂`, `0 < c_min < 1`, `0 < Δ`. -/
private lemma bounded_headstart_halting_laws {r₁ r₂ c_min Δ : ℝ}
    (hr₁ : 0 < r₁) (hr₁₂ : r₁ < r₂) (hc0 : 0 < c_min) (hc1 : c_min < 1) (hΔ : 0 < Δ) :
    BoundedHeadstartPack r₁ r₂ c_min Δ := by
  have hr₂ : 0 < r₂ := lt_trans hr₁ hr₁₂
  have h1mc : 0 < 1 - c_min := sub_pos.mpr hc1
  have hr_pos : 0 < r₂ / r₁ := div_pos hr₂ hr₁
  have hinv_pos : 0 < 1 / (1 - c_min) := div_pos one_pos h1mc
  have hlogr_pos : 0 < Real.log (r₂ / r₁) := Real.log_pos ((one_lt_div hr₁).mpr hr₁₂)
  have hlogc_pos : 0 < Real.log (1 / (1 - c_min)) :=
    Real.log_pos ((one_lt_div h1mc).mpr (by linarith))
  have hlog_tot : Real.log ((r₂ / r₁) / (1 - c_min)) =
      Real.log (r₂ / r₁) + Real.log (1 / (1 - c_min)) := by
    have hmul : (r₂ / r₁) / (1 - c_min) = (r₂ / r₁) * (1 / (1 - c_min)) := by ring
    rw [hmul, Real.log_mul hr_pos.ne' hinv_pos.ne']
  have hiff : 1 - r₁ / r₂ < c_min ↔ r₂ / r₁ < 1 / (1 - c_min) := by
    constructor
    · intro h
      have h1 : 1 - c_min < r₁ / r₂ := by linarith
      have h2 : (1 - c_min) * r₂ < r₁ := (lt_div_iff₀ hr₂).mp h1
      rw [div_lt_div_iff₀ hr₁ h1mc]
      linarith
    · intro h
      have h2 : r₂ * (1 - c_min) < 1 * r₁ := (div_lt_div_iff₀ hr₁ h1mc).mp h
      have h1 : 1 - c_min < r₁ / r₂ := (lt_div_iff₀ hr₂).mpr (by linarith)
      linarith
  have hdecomp : contrastHaltTimeW23 r₁ r₂ c_min Δ =
      crossoverTime r₁ r₂ Δ + Real.log (1 / (1 - c_min)) / Δ := by
    unfold contrastHaltTimeW23 FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime crossoverTime
    rw [hlog_tot, add_div]
  have hlt_halt : crossoverTime r₁ r₂ Δ < contrastHaltTimeW23 r₁ r₂ c_min Δ := by
    rw [hdecomp]
    linarith [div_pos hlogc_pos hΔ]
  have hlog_iff : Real.log (r₂ / r₁) < Real.log (1 / (1 - c_min)) ↔ 1 - r₁ / r₂ < c_min := by
    rw [Real.log_lt_log_iff hr_pos hinv_pos, hiff]
  have h2x_iff : 2 * crossoverTime r₁ r₂ Δ < contrastHaltTimeW23 r₁ r₂ c_min Δ ↔
      1 - r₁ / r₂ < c_min := by
    rw [hdecomp, ← hlog_iff]
    unfold crossoverTime
    constructor
    · intro h
      have hdiv : Real.log (r₂ / r₁) / Δ < Real.log (1 / (1 - c_min)) / Δ := by linarith
      exact (div_lt_div_iff_of_pos_right hΔ).mp hdiv
    · intro h
      have hdiv : Real.log (r₂ / r₁) / Δ < Real.log (1 / (1 - c_min)) / Δ :=
        div_lt_div_of_pos_right h hΔ
      linarith
  have hpc_pos : 0 < pCrit r₁ r₂ c_min := by
    unfold pCrit
    rw [hlog_tot]
    exact div_pos hlogr_pos (by linarith)
  have hpc_half_iff : pCrit r₁ r₂ c_min < 1 / 2 ↔ 1 - r₁ / r₂ < c_min := by
    unfold pCrit
    rw [hlog_tot, div_lt_div_iff₀ (by linarith) (by norm_num), ← hlog_iff]
    constructor <;> intro h <;> linarith
  exact ⟨hiff, hlt_halt, h2x_iff, hpc_pos, hpc_half_iff⟩

/-- Exact weighted-mixture threshold equivalence for `mixMeanHaltTime p τ_e τ_h < τ_cross(Δ_hard)`. -/
private lemma mixMeanHaltTime_lt_crossover_iff {r₁ r₂ c_min Δ_easy Δ_hard p : ℝ}
    (hr₁ : 0 < r₁) (hr₁₂ : r₁ < r₂) (hc0 : 0 < c_min) (hc1 : c_min < 1)
    (hΔh : 0 < Δ_hard) (hΔe : 0 < Δ_easy) :
    mixMeanHaltTime p (contrastHaltTimeW23 r₁ r₂ c_min Δ_easy)
      (contrastHaltTimeW23 r₁ r₂ c_min Δ_hard) < crossoverTime r₁ r₂ Δ_hard ↔
      (1 - p) * (Δ_hard / Δ_easy) + p < pCrit r₁ r₂ c_min := by
  have h1mc : 0 < 1 - c_min := sub_pos.mpr hc1
  have hL_tot_pos : 0 < Real.log ((r₂ / r₁) / (1 - c_min)) := by
    have h1 : 1 < (r₂ / r₁) / (1 - c_min) := by
      rw [one_lt_div h1mc]
      have hgt1 : 1 < r₂ / r₁ := (one_lt_div hr₁).mpr hr₁₂
      linarith
    exact Real.log_pos h1
  unfold mixMeanHaltTime contrastHaltTimeW23 FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime
    crossoverTime pCrit
  have hlhs : (1 - p) * (Real.log ((r₂ / r₁) / (1 - c_min)) / Δ_easy) +
      p * (Real.log ((r₂ / r₁) / (1 - c_min)) / Δ_hard) =
      (((1 - p) * (Δ_hard / Δ_easy) + p) * Real.log ((r₂ / r₁) / (1 - c_min))) / Δ_hard := by
    field_simp [hΔe.ne', hΔh.ne']
  rw [hlhs, div_lt_div_iff_of_pos_right hΔh, ← lt_div_iff₀ hL_tot_pos]

/-- **WAVE 23 THEOREM 3 (`.rooted` via `Foundation.Rung0.loheRHS`):**
Finite-Contrast Noisy-Rival-Head-Start Halting on `twoOscAmpQuat` (`loheRHS`) vs. Premature
`c_min = 0` AND Every Fixed Horizon `τ_fix ≤ τ_bar` — Exact Crossover Trichotomy, Zero-Oracle
Blind `leaderContrast` Stopping Law, Exact `2 * τ_cross < τ_halt ↔ pCrit < 1/2 ↔ 1 - r₁/r₂ < c_min`
Equivalences, Equal-Weight (`p = 1/2`) Raw-Argmax vs. Confidence Dichotomy, Sharp Weighted-Mixture
`(1 - p) * (Δ_hard / Δ_easy) + p < pCrit` Dominance, and Concrete Rational Witness
(`d442 M1 + M2` / `LM-4`). -/
theorem finite_contrast_noisy_halting_vs_zero_contrast_and_best_fixed_horizon :
    -- (a) Exact crossover trichotomy, premature c_min = 0 wrong commit, & strict monotonicity after τ_cross
    (∀ (r₁ r₂ h₁ h₂ : ℝ), 0 < r₁ → r₁ < r₂ → h₂ < h₁ →
      let Δ := h₁ - h₂
      let q := twoOscAmpQuatW23 r₁ r₂ h₁ h₂
      let τ_c := crossoverTime r₁ r₂ Δ
      0 < τ_c ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuatW23 ![h₁, h₂, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergyW23 h₁ h₂ (q t))
        (-(‖loheRHS (q τ) (-diagDriveQuatW23 ![h₁, h₂, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuatW23 ![h₁, h₂, 0, 0] (q τ))‖ ^ 2) < 0) ∧
      (∀ τ : ℝ, (q τ).re < (q τ).imI ↔ τ < τ_c) ∧
      (∀ τ : ℝ, (q τ).re = (q τ).imI ↔ τ = τ_c) ∧
      (∀ τ : ℝ, (q τ).imI < (q τ).re ↔ τ_c < τ) ∧
      -- Premature c_min = 0 commits at τ = 0 on the rival (WRONG!)
      (0 < leaderContrast (q 0) ∧ (q 0).re < (q 0).imI) ∧
      -- Exact crossover tie + strict monotonic increase of runnerUpContrast (zero double-lighting trough)
      runnerUpContrastW23 (q τ_c).re (q τ_c).imI = 0 ∧
      (∀ τ : ℝ, τ_c < τ →
        (q τ).imI < (q τ).re ∧ 0 < runnerUpContrastW23 (q τ).re (q τ).imI ∧
        runnerUpContrastW23 (q τ).re (q τ).imI < 1) ∧
      (∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ →
        runnerUpContrastW23 (q τ₁).re (q τ₁).imI < runnerUpContrastW23 (q τ₂).re (q τ₂).imI) ∧
      Tendsto (fun τ : ℝ => runnerUpContrastW23 (q τ).re (q τ).imI) atTop (nhds 1)) ∧
    -- (b) Rival-peak rejection, exact 2*τ_cross < τ_halt ↔ pCrit < 1/2 ↔ 1 - r₁/r₂ < c_min,
    --     boundary misfire converse, & zero-oracle blind leaderContrast halting iff
    (∀ (r₁ r₂ h₁ h₂ : ℝ), 0 < r₁ → r₁ < r₂ → h₂ < h₁ →
      let Δ := h₁ - h₂
      let q := twoOscAmpQuatW23 r₁ r₂ h₁ h₂
      let τ_c := crossoverTime r₁ r₂ Δ
      (∀ τ : ℝ, rivalContrast (q τ) = 1 - (r₁ / r₂) * Real.exp (Δ * τ)) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => rivalContrast (q t))
        (-(Δ * (r₁ / r₂) * Real.exp (Δ * τ))) τ) ∧
      (∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ → rivalContrast (q τ₂) < rivalContrast (q τ₁)) ∧
      rivalContrast (q 0) = 1 - r₁ / r₂ ∧
      rivalContrast (q τ_c) = 0 ∧
      (∀ τ : ℝ, 0 ≤ τ → τ ≤ τ_c → 0 ≤ rivalContrast (q τ) ∧ rivalContrast (q τ) ≤ 1 - r₁ / r₂) ∧
      (∀ c_min : ℝ, 0 < c_min → c_min < 1 →
        let τ_halt := contrastHaltTimeW23 r₁ r₂ c_min Δ
        (1 - r₁ / r₂ < c_min ↔ r₂ / r₁ < 1 / (1 - c_min)) ∧
        (2 * τ_c < τ_halt ↔ 1 - r₁ / r₂ < c_min) ∧
        (pCrit r₁ r₂ c_min < 1 / 2 ↔ 1 - r₁ / r₂ < c_min) ∧
        0 < pCrit r₁ r₂ c_min ∧
        -- Boundary converse: if rival head-start reaches c_min, blind halting misfires at τ = 0 on rival
        (c_min ≤ 1 - r₁ / r₂ → c_min ≤ leaderContrast (q 0) ∧ (q 0).re < (q 0).imI) ∧
        -- Bounded head-start regime: zero false rival commits + exact blind halting iff
        (1 - r₁ / r₂ < c_min →
          τ_c < τ_halt ∧ 2 * τ_c < τ_halt ∧ pCrit r₁ r₂ c_min < 1 / 2 ∧
          (∀ τ : ℝ, 0 ≤ τ → rivalContrast (q τ) < c_min) ∧
          (∀ τ : ℝ, 0 ≤ τ → τ ≤ τ_c → leaderContrast (q τ) < c_min) ∧
          (∀ τ : ℝ, 0 ≤ τ → (c_min ≤ leaderContrast (q τ) ↔ τ_halt ≤ τ)) ∧
          (∀ τ : ℝ, c_min ≤ runnerUpContrastW23 (q τ).re (q τ).imI ↔ τ_halt ≤ τ) ∧
          (q τ_halt).imI < (q τ_halt).re ∧
          leaderContrast (q τ_halt) = c_min ∧
          runnerUpContrastW23 (q τ_halt).re (q τ_halt).imI = c_min))) ∧
    -- (c) Equal-weight (p = 1/2) dichotomy + general p ∈ (0, 1) confidence dominance + sharp weighted-mixture law
    (∀ (r₁ r₂ h₁_e h₂_e h₁_h h₂_h c_min : ℝ),
      0 < r₁ → r₁ < r₂ →
      let Δ_easy := h₁_e - h₂_e
      let Δ_hard := h₁_h - h₂_h
      0 < Δ_hard → Δ_hard < Δ_easy →
      0 < c_min → c_min < 1 → 1 - r₁ / r₂ < c_min →
      let q_e := twoOscAmpQuatW23 r₁ r₂ h₁_e h₂_e
      let q_h := twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h
      let τ_e := contrastHaltTimeW23 r₁ r₂ c_min Δ_easy
      let τ_h := contrastHaltTimeW23 r₁ r₂ c_min Δ_hard
      let τ_c_h := crossoverTime r₁ r₂ Δ_hard
      -- (c1) Equal-weight mixture (p = 1/2): raw-argmax at τ̄(1/2) IS already correct on Hard, yet fails confidence c_min
      0 < τ_e ∧ τ_e < τ_h ∧
      τ_c_h < mixMeanHaltTime (1 / 2) τ_e τ_h ∧
      mixMeanHaltTime (1 / 2) τ_e τ_h < τ_h ∧
      (q_h (mixMeanHaltTime (1 / 2) τ_e τ_h)).imI < (q_h (mixMeanHaltTime (1 / 2) τ_e τ_h)).re ∧
      leaderContrast (q_h (mixMeanHaltTime (1 / 2) τ_e τ_h)) < c_min ∧
      -- (c2) General weighted mixture across ALL p ∈ (0, 1): universal confidence dominance + sharp raw-argmax iff
      (∀ p : ℝ, 0 < p → p < 1 →
        let τ_bar := mixMeanHaltTime p τ_e τ_h
        τ_e < τ_bar ∧ τ_bar < τ_h ∧
        (∀ τ_fix : ℝ, 0 ≤ τ_fix → τ_fix ≤ τ_bar →
          leaderContrast (q_h τ_fix) < c_min ∧
          runnerUpContrastW23 (q_h τ_fix).re (q_h τ_fix).imI < c_min) ∧
        (τ_bar < τ_c_h ↔ (1 - p) * (Δ_hard / Δ_easy) + p < pCrit r₁ r₂ c_min) ∧
        (pCrit r₁ r₂ c_min ≤ p → τ_c_h < τ_bar) ∧
        (τ_bar < τ_c_h →
          -- 1. c_min = 0 commits WRONG at τ = 0 on BOTH Easy and Hard
          ((0 < leaderContrast (q_e 0) ∧ (q_e 0).re < (q_e 0).imI) ∧
           (0 < leaderContrast (q_h 0) ∧ (q_h 0).re < (q_h 0).imI)) ∧
          -- 2. EVERY fixed horizon 0 <= τ_fix <= τ_bar (including oracle best τ*) commits WRONG on Hard!
          (∀ τ_fix : ℝ, 0 ≤ τ_fix → τ_fix ≤ τ_bar →
            (q_h τ_fix).re < (q_h τ_fix).imI ∧
            leaderContrast (q_h τ_fix) < c_min) ∧
          -- 3. Adaptive blind leaderContrast >= c_min commits CORRECT on BOTH Easy and Hard at mean τ_bar!
          ((q_e τ_e).imI < (q_e τ_e).re ∧ leaderContrast (q_e τ_e) = c_min ∧
           runnerUpContrastW23 (q_e τ_e).re (q_e τ_e).imI = c_min ∧
           (q_h τ_h).imI < (q_h τ_h).re ∧ leaderContrast (q_h τ_h) = c_min ∧
           runnerUpContrastW23 (q_h τ_h).re (q_h τ_h).imI = c_min))) ∧
      -- (c3) Universal achievability: for ANY 0 < p < pCrit, sufficiently large Δ_easy places τ_e < τ_bar < τ_c_h
      (∀ p : ℝ, 0 < p → p < pCrit r₁ r₂ c_min →
        Δ_hard * (1 - p) / (pCrit r₁ r₂ c_min - p) < Δ_easy →
        τ_e < mixMeanHaltTime p τ_e τ_h ∧ mixMeanHaltTime p τ_e τ_h < τ_c_h)) ∧
    -- (d) Concrete rational witness: p = 1/4, r₁ = 1, r₂ = 3, c_min = 3/4, Δ_easy = 10, Δ_hard = 1
    (let q_e := twoOscAmpQuatW23 1 3 10 0
     let q_h := twoOscAmpQuatW23 1 3 1 0
     let τ_e := contrastHaltTimeW23 1 3 (3 / 4) 10
     let τ_h := contrastHaltTimeW23 1 3 (3 / 4) 1
     let τ_c_h := crossoverTime 1 3 1
     let τ_bar := mixMeanHaltTime (1 / 4) τ_e τ_h
     (1 - (1 : ℝ) / 3 < 3 / 4) ∧
     (1 / 4 : ℝ) < pCrit 1 3 (3 / 4) ∧ pCrit 1 3 (3 / 4) < 1 / 2 ∧
     τ_c_h = Real.log 3 ∧
     τ_h = Real.log 12 ∧
     τ_e = Real.log 12 / 10 ∧
     τ_bar = (13 / 40 : ℝ) * Real.log 12 ∧
     τ_bar < τ_c_h ∧
     τ_c_h < mixMeanHaltTime (1 / 2) τ_e τ_h ∧
     mixMeanHaltTime (1 / 2) τ_e τ_h < τ_h ∧
     (q_h (mixMeanHaltTime (1 / 2) τ_e τ_h)).imI < (q_h (mixMeanHaltTime (1 / 2) τ_e τ_h)).re ∧
     leaderContrast (q_h (mixMeanHaltTime (1 / 2) τ_e τ_h)) < 3 / 4 ∧
     -- c_min = 0 wrong on both Easy and Hard
     ((q_e 0).re < (q_e 0).imI ∧ (q_h 0).re < (q_h 0).imI) ∧
     -- Every fixed horizon 0 <= τ_fix <= τ_bar commits WRONG on Hard (rival still leads!)
     (∀ τ_fix : ℝ, 0 ≤ τ_fix → τ_fix ≤ τ_bar →
       (q_h τ_fix).re < (q_h τ_fix).imI ∧ leaderContrast (q_h τ_fix) < 3 / 4) ∧
     -- Adaptive blind halting succeeds on BOTH Easy and Hard at exact mean budget τ_bar
     ((q_e τ_e).imI < (q_e τ_e).re ∧ leaderContrast (q_e τ_e) = 3 / 4 ∧
      (q_h τ_h).imI < (q_h τ_h).re ∧ leaderContrast (q_h τ_h) = 3 / 4)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro r₁ r₂ h₁ h₂ hr₁ hr₁₂ hh
    dsimp only
    have hr₂ : 0 < r₂ := lt_trans hr₁ hr₁₂
    have hcore := twoOsc_core_w23 hr₁ hr₂ h₁ h₂
    have htri := crossover_trichotomy hr₁ hr₂ hh
    have hriv := rivalContrast_and_leaderContrast_laws hr₁ hr₁₂ hh
    have hcc := twoOsc_contrast_core_w23 hr₁ hr₂ hh
    have htc_zero : runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ (crossoverTime r₁ r₂ (h₁ - h₂))).re
        (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ (crossoverTime r₁ r₂ (h₁ - h₂))).imI = 0 := by
      have heq := (htri.eq_iff (crossoverTime r₁ r₂ (h₁ - h₂))).mpr rfl
      unfold runnerUpContrastW23 FluentRoleBoundSpeechAndEpisodicReturn.runnerUpContrast
      rw [heq, sub_self, zero_div]
    refine ⟨hriv.tc_pos, hcore.norm_one, hcore.ode, hcore.energy_deriv, hcore.gt_diss hh,
      htri.lt_iff, htri.eq_iff, htri.gt_iff,
      ⟨hriv.lead_zero_pos, hriv.rival_leads_zero⟩, htc_zero, fun τ hgt_tc => ?_,
      hcc.strict_mono, hcc.lim_one⟩
    have him_lt : (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).imI < (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ).re :=
      (htri.gt_iff τ).mpr hgt_tc
    have hpos := twoOsc_pos_coords_w23 hr₁ hr₂ h₁ h₂ τ
    refine ⟨him_lt, ?_, ?_⟩
    · unfold runnerUpContrastW23 FluentRoleBoundSpeechAndEpisodicReturn.runnerUpContrast
      exact div_pos (sub_pos.mpr him_lt) hpos.1
    · unfold runnerUpContrastW23 FluentRoleBoundSpeechAndEpisodicReturn.runnerUpContrast
      rw [div_lt_one hpos.1]
      linarith
  · intro r₁ r₂ h₁ h₂ hr₁ hr₁₂ hh
    dsimp only
    have hr₂ : 0 < r₂ := lt_trans hr₁ hr₁₂
    have hΔ : 0 < h₁ - h₂ := sub_pos.mpr hh
    have htri := crossover_trichotomy hr₁ hr₂ hh
    have hriv := rivalContrast_and_leaderContrast_laws hr₁ hr₁₂ hh
    have hcc := twoOsc_contrast_core_w23 hr₁ hr₂ hh
    refine ⟨hriv.riv_eq, hriv.riv_deriv, hriv.riv_strict_dec, hriv.riv_zero, hriv.riv_tc,
      hriv.riv_box, fun c_min hc0 hc1 => ?_⟩
    have hbh := bounded_headstart_halting_laws hr₁ hr₁₂ hc0 hc1 hΔ
    refine ⟨hbh.ratio_iff, hbh.two_tc_lt_th_iff, hbh.pcrit_lt_half_iff, hbh.pcrit_pos,
      fun hge => ⟨by rw [hriv.lead_zero]; exact hge, hriv.rival_leads_zero⟩, fun hbd => ?_⟩
    set τ_c := crossoverTime r₁ r₂ (h₁ - h₂)
    set τ_h := contrastHaltTimeW23 r₁ r₂ c_min (h₁ - h₂)
    have hriv_lt : ∀ τ : ℝ, 0 ≤ τ → rivalContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) < c_min :=
      fun τ hτ => lt_of_le_of_lt (hriv.riv_le_peak τ hτ) hbd
    have hlead_pre : ∀ τ : ℝ, 0 ≤ τ → τ ≤ τ_c →
        leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) < c_min := fun τ hτ hle => by
      rw [hriv.lead_pre τ hle]
      exact hriv_lt τ hτ
    have hlead_iff : ∀ τ : ℝ, 0 ≤ τ →
        (c_min ≤ leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ) ↔ τ_h ≤ τ) := fun τ hτ => by
      rcases le_or_gt τ τ_c with hle | hgt
      · constructor
        · intro hc_le
          exact absurd hc_le (not_le.mpr (hlead_pre τ hτ hle))
        · intro hth_le
          linarith [hbh.tc_lt_th]
      · rw [hriv.lead_post τ hgt.le]
        exact hcc.halt_iff c_min hc0 hc1 τ
    have hwin_at_halt : (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ_h).imI <
        (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ_h).re := (htri.gt_iff τ_h).mpr hbh.tc_lt_th
    have hlead_at_halt : leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁ h₂ τ_h) = c_min := by
      rw [hriv.lead_post τ_h hbh.tc_lt_th.le, hcc.at_halt c_min hc0 hc1]
    exact ⟨hbh.tc_lt_th, hbh.two_tc_lt_th_iff.mpr hbd, hbh.pcrit_lt_half_iff.mpr hbd,
      hriv_lt, hlead_pre, hlead_iff, hcc.halt_iff c_min hc0 hc1, hwin_at_halt,
      hlead_at_halt, hcc.at_halt c_min hc0 hc1⟩
  · intro r₁ r₂ h₁_e h₂_e h₁_h h₂_h c_min hr₁ hr₁₂
    dsimp only
    intro hΔh hΔ_lt hc0 hc1 hbd
    have hr₂ : 0 < r₂ := lt_trans hr₁ hr₁₂
    have hΔe : 0 < h₁_e - h₂_e := lt_trans hΔh hΔ_lt
    have hh_e : h₂_e < h₁_e := sub_pos.mp hΔe
    have hh_h : h₂_h < h₁_h := sub_pos.mp hΔh
    have hbh_e := bounded_headstart_halting_laws hr₁ hr₁₂ hc0 hc1 hΔe
    have hbh_h := bounded_headstart_halting_laws hr₁ hr₁₂ hc0 hc1 hΔh
    have hriv_e := rivalContrast_and_leaderContrast_laws hr₁ hr₁₂ hh_e
    have hriv_h := rivalContrast_and_leaderContrast_laws hr₁ hr₁₂ hh_h
    have htri_e := crossover_trichotomy hr₁ hr₂ hh_e
    have htri_h := crossover_trichotomy hr₁ hr₂ hh_h
    have hcc_e := twoOsc_contrast_core_w23 hr₁ hr₂ hh_e
    have hcc_h := twoOsc_contrast_core_w23 hr₁ hr₂ hh_h
    set τ_e := contrastHaltTimeW23 r₁ r₂ c_min (h₁_e - h₂_e)
    set τ_h := contrastHaltTimeW23 r₁ r₂ c_min (h₁_h - h₂_h)
    set τ_c_h := crossoverTime r₁ r₂ (h₁_h - h₂_h)
    have hτe_pos : 0 < τ_e := lt_trans hriv_e.tc_pos hbh_e.tc_lt_th
    have hL_tot_pos : 0 < Real.log ((r₂ / r₁) / (1 - c_min)) := by
      have h1mc : 0 < 1 - c_min := sub_pos.mpr hc1
      have hgt1 : 1 < r₂ / r₁ := (one_lt_div hr₁).mpr hr₁₂
      exact Real.log_pos ((one_lt_div h1mc).mpr (by linarith))
    have hτe_lt_τh : τ_e < τ_h := by
      unfold τ_e τ_h contrastHaltTimeW23 FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime
      exact div_lt_div_of_pos_left hL_tot_pos hΔh hΔ_lt
    have hhalf_gt_tc : τ_c_h < mixMeanHaltTime (1 / 2) τ_e τ_h := by
      unfold mixMeanHaltTime
      have h2x := hbh_h.two_tc_lt_th_iff.mpr hbd
      linarith
    have hhalf_lt_th : mixMeanHaltTime (1 / 2) τ_e τ_h < τ_h := by
      unfold mixMeanHaltTime
      linarith
    have hhalf_argmax_ok :
        (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h (mixMeanHaltTime (1 / 2) τ_e τ_h)).imI <
          (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h (mixMeanHaltTime (1 / 2) τ_e τ_h)).re :=
      (htri_h.gt_iff _).mpr hhalf_gt_tc
    have hhalf_lead_lt : leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h
        (mixMeanHaltTime (1 / 2) τ_e τ_h)) < c_min := by
      rw [hriv_h.lead_post _ hhalf_gt_tc.le]
      exact hcc_h.lt_before_halt c_min hc0 hc1 _ hhalf_lt_th
    refine ⟨hτe_pos, hτe_lt_τh, hhalf_gt_tc, hhalf_lt_th, hhalf_argmax_ok, hhalf_lead_lt, ?_, ?_⟩
    · intro p hp0 hp1
      have hbar_gt_te : τ_e < mixMeanHaltTime p τ_e τ_h := by
        unfold mixMeanHaltTime
        nlinarith
      have hbar_lt_th : mixMeanHaltTime p τ_e τ_h < τ_h := by
        unfold mixMeanHaltTime
        nlinarith
      have hno_conf : ∀ τ_fix : ℝ, 0 ≤ τ_fix → τ_fix ≤ mixMeanHaltTime p τ_e τ_h →
          leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h τ_fix) < c_min ∧
          runnerUpContrastW23 (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h τ_fix).re
            (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h τ_fix).imI < c_min := by
        intro τ_fix h0 hle
        have hlt_th : τ_fix < τ_h := lt_of_le_of_lt hle hbar_lt_th
        have hrc_lt := hcc_h.lt_before_halt c_min hc0 hc1 τ_fix hlt_th
        refine ⟨?_, hrc_lt⟩
        rcases le_or_gt τ_fix τ_c_h with h1 | h2
        · rw [hriv_h.lead_pre τ_fix h1]
          exact lt_of_le_of_lt (hriv_h.riv_le_peak τ_fix h0) hbd
        · rw [hriv_h.lead_post τ_fix h2.le]
          exact hrc_lt
      have hmix_iff := mixMeanHaltTime_lt_crossover_iff hr₁ hr₁₂ hc0 hc1 hΔh hΔe (p := p)
      refine ⟨hbar_gt_te, hbar_lt_th, hno_conf, hmix_iff, fun hp_ge => ?_, fun hbar_lt => ?_⟩
      · have hstrict : pCrit r₁ r₂ c_min < (1 - p) * ((h₁_h - h₂_h) / (h₁_e - h₂_e)) + p := by
          have hpos_term : 0 < (1 - p) * ((h₁_h - h₂_h) / (h₁_e - h₂_e)) :=
            mul_pos (sub_pos.mpr hp1) (div_pos hΔh hΔe)
          linarith
        unfold mixMeanHaltTime τ_e τ_h τ_c_h contrastHaltTimeW23
          FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime crossoverTime
        unfold pCrit at hstrict
        have hlhs : (1 - p) * (Real.log ((r₂ / r₁) / (1 - c_min)) / (h₁_e - h₂_e)) +
            p * (Real.log ((r₂ / r₁) / (1 - c_min)) / (h₁_h - h₂_h)) =
            (((1 - p) * ((h₁_h - h₂_h) / (h₁_e - h₂_e)) + p) *
              Real.log ((r₂ / r₁) / (1 - c_min))) / (h₁_h - h₂_h) := by
          field_simp [hΔe.ne', hΔh.ne']
        rw [hlhs, div_lt_div_iff_of_pos_right hΔh]
        exact (div_lt_iff₀ hL_tot_pos).mp hstrict
      · refine ⟨⟨⟨hriv_e.lead_zero_pos, hriv_e.rival_leads_zero⟩,
            ⟨hriv_h.lead_zero_pos, hriv_h.rival_leads_zero⟩⟩,
          fun τ_fix h0 hle => ?_, ?_⟩
        · have hlt_tc : τ_fix < τ_c_h := lt_of_le_of_lt hle hbar_lt
          refine ⟨(htri_h.lt_iff τ_fix).mpr hlt_tc, ?_⟩
          rw [hriv_h.lead_pre τ_fix hlt_tc.le]
          exact lt_of_le_of_lt (hriv_h.riv_le_peak τ_fix h0) hbd
        · have hwin_e : (twoOscAmpQuatW23 r₁ r₂ h₁_e h₂_e τ_e).imI <
              (twoOscAmpQuatW23 r₁ r₂ h₁_e h₂_e τ_e).re := (htri_e.gt_iff τ_e).mpr hbh_e.tc_lt_th
          have hwin_h : (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h τ_h).imI <
              (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h τ_h).re := (htri_h.gt_iff τ_h).mpr hbh_h.tc_lt_th
          have hlead_e : leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁_e h₂_e τ_e) = c_min := by
            rw [hriv_e.lead_post τ_e hbh_e.tc_lt_th.le, hcc_e.at_halt c_min hc0 hc1]
          have hlead_h : leaderContrast (twoOscAmpQuatW23 r₁ r₂ h₁_h h₂_h τ_h) = c_min := by
            rw [hriv_h.lead_post τ_h hbh_h.tc_lt_th.le, hcc_h.at_halt c_min hc0 hc1]
          exact ⟨hwin_e, hlead_e, hcc_e.at_halt c_min hc0 hc1,
            hwin_h, hlead_h, hcc_h.at_halt c_min hc0 hc1⟩
    · intro p hp0 hp_lt hΔe_big
      refine ⟨?_, (mixMeanHaltTime_lt_crossover_iff hr₁ hr₁₂ hc0 hc1 hΔh hΔe (p := p)).mpr ?_⟩
      · unfold mixMeanHaltTime
        nlinarith
      · have hgap : 0 < pCrit r₁ r₂ c_min - p := sub_pos.mpr hp_lt
        have hmul : (h₁_h - h₂_h) * (1 - p) < (h₁_e - h₂_e) * (pCrit r₁ r₂ c_min - p) := by
          have h1 := (div_lt_iff₀ hgap).mp hΔe_big
          linarith
        have hdiv : (1 - p) * ((h₁_h - h₂_h) / (h₁_e - h₂_e)) < pCrit r₁ r₂ c_min - p := by
          rw [show (1 - p) * ((h₁_h - h₂_h) / (h₁_e - h₂_e)) =
              ((h₁_h - h₂_h) * (1 - p)) / (h₁_e - h₂_e) by ring, div_lt_iff₀ hΔe]
          linarith
        linarith
  · have hbd_w : (1 - (1 : ℝ) / 3) < 3 / 4 := by norm_num
    have hlog12_pos : 0 < Real.log (12 : ℝ) := Real.log_pos (by norm_num)
    have hpc_eq : pCrit 1 3 (3 / 4) = Real.log 3 / Real.log 12 := by
      unfold pCrit
      norm_num
    have hpc_gt : (1 / 4 : ℝ) < pCrit 1 3 (3 / 4) := by
      rw [hpc_eq, div_lt_div_iff₀ (by norm_num) hlog12_pos]
      have h12_81 : Real.log (12 : ℝ) < Real.log ((3 : ℝ) ^ (4 : ℕ)) :=
        Real.log_lt_log (by norm_num) (by norm_num)
      rw [Real.log_pow] at h12_81
      push_cast at h12_81
      linarith
    have hpc_lt : pCrit 1 3 (3 / 4) < 1 / 2 := by
      rw [hpc_eq, div_lt_div_iff₀ hlog12_pos (by norm_num)]
      have h9_12 : Real.log ((3 : ℝ) ^ (2 : ℕ)) < Real.log (12 : ℝ) :=
        Real.log_lt_log (by norm_num) (by norm_num)
      rw [Real.log_pow] at h9_12
      push_cast at h9_12
      linarith
    have htc_eq : crossoverTime 1 3 1 = Real.log 3 := by
      unfold crossoverTime; norm_num
    have hth_eq : contrastHaltTimeW23 1 3 (3 / 4) 1 = Real.log 12 := by
      unfold contrastHaltTimeW23 FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime
      norm_num
    have hte_eq : contrastHaltTimeW23 1 3 (3 / 4) 10 = Real.log 12 / 10 := by
      unfold contrastHaltTimeW23 FluentRoleBoundSpeechAndEpisodicReturn.contrastHaltTime
      norm_num
    have hbar_eq : mixMeanHaltTime (1 / 4) (contrastHaltTimeW23 1 3 (3 / 4) 10)
        (contrastHaltTimeW23 1 3 (3 / 4) 1) = (13 / 40 : ℝ) * Real.log 12 := by
      unfold mixMeanHaltTime
      rw [hte_eq, hth_eq]
      ring
    have hbar_lt_tc : mixMeanHaltTime (1 / 4) (contrastHaltTimeW23 1 3 (3 / 4) 10)
        (contrastHaltTimeW23 1 3 (3 / 4) 1) < crossoverTime 1 3 1 := by
      rw [hbar_eq, htc_eq]
      have hpow : Real.log ((12 : ℝ) ^ (13 : ℕ)) < Real.log ((3 : ℝ) ^ (40 : ℕ)) :=
        Real.log_lt_log (by norm_num) (by norm_num)
      rw [Real.log_pow, Real.log_pow] at hpow
      push_cast at hpow
      linarith
    have hhalf_gt_tc : crossoverTime 1 3 1 <
        mixMeanHaltTime (1 / 2) (contrastHaltTimeW23 1 3 (3 / 4) 10)
          (contrastHaltTimeW23 1 3 (3 / 4) 1) := by
      unfold mixMeanHaltTime
      rw [htc_eq, hte_eq, hth_eq]
      have hpow : Real.log ((3 : ℝ) ^ (20 : ℕ)) < Real.log ((12 : ℝ) ^ (11 : ℕ)) :=
        Real.log_lt_log (by norm_num) (by norm_num)
      rw [Real.log_pow, Real.log_pow] at hpow
      push_cast at hpow
      linarith
    have hhalf_lt_th : mixMeanHaltTime (1 / 2) (contrastHaltTimeW23 1 3 (3 / 4) 10)
        (contrastHaltTimeW23 1 3 (3 / 4) 1) < contrastHaltTimeW23 1 3 (3 / 4) 1 := by
      unfold mixMeanHaltTime
      rw [hte_eq, hth_eq]
      linarith
    have hriv_e := rivalContrast_and_leaderContrast_laws (r₁ := 1) (r₂ := 3) (h₁ := 10) (h₂ := 0)
      one_pos (by norm_num) (by norm_num)
    have hriv_h := rivalContrast_and_leaderContrast_laws (r₁ := 1) (r₂ := 3) (h₁ := 1) (h₂ := 0)
      one_pos (by norm_num) (by norm_num)
    have htri_e := crossover_trichotomy (r₁ := 1) (r₂ := 3) (h₁ := 10) (h₂ := 0)
      one_pos (by norm_num) (by norm_num)
    have htri_h := crossover_trichotomy (r₁ := 1) (r₂ := 3) (h₁ := 1) (h₂ := 0)
      one_pos (by norm_num) (by norm_num)
    have hbh_e := bounded_headstart_halting_laws (r₁ := 1) (r₂ := 3) (c_min := 3 / 4) (Δ := 10)
      one_pos (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    have hbh_h := bounded_headstart_halting_laws (r₁ := 1) (r₂ := 3) (c_min := 3 / 4) (Δ := 1)
      one_pos (by norm_num) (by norm_num) (by norm_num) one_pos
    have hcc_e := twoOsc_contrast_core_w23 (r₁ := 1) (r₂ := 3) (c₁ := 10) (c₂ := 0)
      one_pos (by norm_num) (by norm_num)
    have hcc_h := twoOsc_contrast_core_w23 (r₁ := 1) (r₂ := 3) (c₁ := 1) (c₂ := 0)
      one_pos (by norm_num) (by norm_num)
    have hhalf_gt_tc' : crossoverTime 1 3 (1 - 0) <
        mixMeanHaltTime (1 / 2) (contrastHaltTimeW23 1 3 (3 / 4) 10)
          (contrastHaltTimeW23 1 3 (3 / 4) 1) := by simpa using hhalf_gt_tc
    have hhalf_argmax_ok :
        (twoOscAmpQuatW23 1 3 1 0
          (mixMeanHaltTime (1 / 2) (contrastHaltTimeW23 1 3 (3 / 4) 10)
            (contrastHaltTimeW23 1 3 (3 / 4) 1))).imI <
        (twoOscAmpQuatW23 1 3 1 0
          (mixMeanHaltTime (1 / 2) (contrastHaltTimeW23 1 3 (3 / 4) 10)
            (contrastHaltTimeW23 1 3 (3 / 4) 1))).re :=
      (htri_h.gt_iff _).mpr hhalf_gt_tc'
    have hhalf_lead_lt :
        leaderContrast (twoOscAmpQuatW23 1 3 1 0
          (mixMeanHaltTime (1 / 2) (contrastHaltTimeW23 1 3 (3 / 4) 10)
            (contrastHaltTimeW23 1 3 (3 / 4) 1))) < 3 / 4 := by
      rw [hriv_h.lead_post _ hhalf_gt_tc'.le]
      exact hcc_h.lt_before_halt (3 / 4) (by norm_num) (by norm_num) _ (by simpa using hhalf_lt_th)
    refine ⟨hbd_w, hpc_gt, hpc_lt, htc_eq, hth_eq, hte_eq, hbar_eq, hbar_lt_tc, hhalf_gt_tc,
      hhalf_lt_th, hhalf_argmax_ok, hhalf_lead_lt, ⟨hriv_e.rival_leads_zero, hriv_h.rival_leads_zero⟩,
      fun τ_fix h0 hle => ?_, ?_⟩
    · have hlt_tc : τ_fix < crossoverTime 1 3 (1 - 0) := by
        simpa using lt_of_le_of_lt hle hbar_lt_tc
      refine ⟨(htri_h.lt_iff τ_fix).mpr hlt_tc, ?_⟩
      rw [hriv_h.lead_pre τ_fix hlt_tc.le]
      exact lt_of_le_of_lt (hriv_h.riv_le_peak τ_fix h0) hbd_w
    · have hte_gt_tc : crossoverTime 1 3 (10 - 0) < contrastHaltTimeW23 1 3 (3 / 4) 10 := by
        simpa using hbh_e.tc_lt_th
      have hth_gt_tc : crossoverTime 1 3 (1 - 0) < contrastHaltTimeW23 1 3 (3 / 4) 1 := by
        simpa using hbh_h.tc_lt_th
      have hlead_e : leaderContrast (twoOscAmpQuatW23 1 3 10 0 (contrastHaltTimeW23 1 3 (3 / 4) 10)) = 3 / 4 := by
        rw [hriv_e.lead_post _ hte_gt_tc.le]
        simpa using hcc_e.at_halt (3 / 4) (by norm_num) (by norm_num)
      have hlead_h : leaderContrast (twoOscAmpQuatW23 1 3 1 0 (contrastHaltTimeW23 1 3 (3 / 4) 1)) = 3 / 4 := by
        rw [hriv_h.lead_post _ hth_gt_tc.le]
        simpa using hcc_h.at_halt (3 / 4) (by norm_num) (by norm_num)
      exact ⟨(htri_e.gt_iff _).mpr hte_gt_tc, hlead_e, (htri_h.gt_iff _).mpr hth_gt_tc, hlead_h⟩

end FiniteContrastNoisyHalting

end

/-! ============================================================================
    REGISTERED RUNG-0 NODES (3 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_isotropic_decay_vs_local_spectral_saturation_skew_impossibility : NodeMeta :=
  { decl := ``isotropic_decay_vs_local_spectral_saturation_skew_impossibility,
    rung := 0, kind := .proven, root := .rooted,
    title := "SCALAR ISOTROPIC WEIGHT DECAY VS. LOCAL PER-BLOCK SPECTRAL SATURATION UNDER TWO-FREQUENCY SKEW ON STUART-LANDAU SLCANONFLOW & S^1 SUBSET S^3 SUBSET H LOHERHS, COUPLED TO SELF-LIMITING QUADRATIC MSE-EP VS. UNBOUNDED LINEAR REWARD (SLCANONFLOW & LOHERHS ROOTING + PacemakerCycle.below_fold_rests, cycle_orbit, cycle_linearly_stable, twoOscMotherEnergy; cures d442 B1 / MOUTH-3) - proves: (a) linear Hebbian-decay ODE dg/dt = f - (lam + gamma)*g global equilibrium f/(lam + gamma), exact two-way <-> scalar isotropic decay feasibility (exists lam > 0, f_fill/lam < g_crit and g_min <= f_rare/lam <-> f_fill*g_min < f_rare*g_crit <-> f_fill/f_rare < g_crit/g_min, plus damped gamma >= 0 iff f_fill*g_min < f_rare*g_crit and gamma*g_min < f_rare, and universal impossibility across all lam > 0, gamma >= 0 whenever f_rare*g_crit <= f_fill*g_min); (b) direct Stuart-Landau radialRate < 0 & global exponential decay rho(t) <= rho(0)*exp(2*mu_fill*t) -> 0 (PacemakerCycle.below_fold_rests) for filler silence g_fill < g_crit vs positive Hopf slope 2*(g_rare - g_min) > 0, linearly stable slCanonFlow limit cycle (PacemakerCycle.cycle_orbit & cycle_linearly_stable), and loheRHS twoOscAmpQuat rare-word winner amplification (re -> 1 vs extinct g_ext < g_min suppression imI -> 1), plus local per-block saturation cappedGain g_max g = min g g_max satisfying BOTH positive silence and recruitment for arbitrarily large f_fill > 0 (weak at lam = f_rare/g_min and strict slCanonFlow + loheRHS at lam_mid = f_rare/((g_min+g_max)/2)); (c) exact Hilbert-space Frechet derivatives HasFDerivAt & gradient flows coupled directly to the Spine: mseFlow stays bounded (<= ||t|| + ||y_0 - t||) and globally subcritical (radialRate < 0) under any fixed lam > (||t|| + ||y_0 - t||)/g_crit, whereas for t != 0 linFlow overwhelms EVERY lam > 0 into a supercritical slCanonFlow runaway limit cycle past g_crit while cappedGain keeps radialRate < 0 for all s; and (d) concrete rational witness f_fill = 5, f_rare = 1, g_min = 1/2, g_crit = 1, g_max = 4/5 plus Spine-coupled D = 2 MSE vs linear-reward runaway/cap witness",
    paper := "LearningMouthAndAdaptiveHaltingLaws.lean; PacemakerCycle.lean; SpineStuartLandau.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean; d442 B1; MOUTH-3" }

def node_rank_r_subspace_protection_vs_byte_matched_continuous_replay_rank_nullity : NodeMeta :=
  { decl := ``rank_r_subspace_protection_vs_byte_matched_continuous_replay_rank_nullity,
    rung := 0, kind := .proven, root := .rooted,
    title := "UNIFORM ISOTROPIC DECAY SCALE-INVARIANCE & STRUCTURE-AGNOSTIC RANK-R ORTHOGONAL SUBSPACE PROTECTION (P_PERP = I - U U^T) VS. BYTE-MATCHED CONTINUOUS-TARGET (X, Y) REPLAY RANK-NULLITY IMPOSSIBILITY, MIXED V_STAR + Z_PERP UPDATE & UNIFORM-DECAY-INVARIANT LOHERHS RECALL ERASURE (LOHERHS ROOTING + AddressedBank, ProtectedInnovationUpdate, twoOscMotherEnergy; cures d442 B2 + M5 / LEARNING-3) - proves: (a) uniform isotropic weight decay W -> c*W (0 < c) preserves normalized cosSim and strict/weak inner-product ordering identically; (b) structure-agnostic rank-r orthogonal projector projOrthSubspace u (wrapping ProtectedInnovationUpdate.protectedInnovation with zero antipodal/axis assumptions) gives exact finrank U = r, idempotence, Pythagorean norm split, exact 0 interference across all v in U for orthProjectedUpdate u DeltaW, and 100% plasticity on U^perp; (c) byte-matched continuous-target replay budget m*(D + D_out) <= r*D (0 < D_out, 1 <= r) forces m < r (and 2*m <= r for D_out = D > 0), and Mathlib Rank-Nullity on protoEvalOnSubspace U x proves r - m <= finrank(ker Phi) yielding a unit blind vector v_star in U orthogonal to EVERY stored prototype x j; (d) for Day-1 subspace prototypes x j in U and any unit z_perp in U^perp, the mixed rank-1 Day-2 update rankOneUpdate (v_star + z_perp) g is 100% invisible on every prototype (exact 0 shift & unchanged weighted MSE replay loss), has genuinely nonzero P_perp-projection orthProjectedUpdate u DeltaW_mix = rankOneUpdate z_perp g (W_prot != W_1 for g != 0, full shift g on z_perp and 0 on U), and for g = alpha*(t_2 - t_1) with (h_1 - h_2)/||t_2 - t_1||^2 < alpha flips twoOscAmpQuat loheRHS Day-1 recall to rival (imI -> 1) under EVERY uniform decay factor c > 0 (uniform isotropic decay preserves protected recall without exempting U and cannot undo unprotected erasure); and (e) end-to-end non-vacuous D = 64, D_out = 64, r = 4 witness (canonFrame4in64, canonPerp4in64, m <= 2 < 4, 2 <= finrank(ker Phi), W_1 = rankOneUpdate v_star e_0, alpha = 2) instantiating BOTH (c) AND (d)",
    paper := "LearningMouthAndAdaptiveHaltingLaws.lean; AddressedBank.lean; ProtectedInnovationUpdate.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean; d442 B2 & M5; LEARNING-3" }

def node_finite_contrast_noisy_halting_vs_zero_contrast_and_best_fixed_horizon : NodeMeta :=
  { decl := ``finite_contrast_noisy_halting_vs_zero_contrast_and_best_fixed_horizon,
    rung := 0, kind := .proven, root := .rooted,
    title := "FINITE-CONTRAST NOISY-RIVAL-HEAD-START HALTING ON TWOOSCAMPQUAT (LOHERHS) VS. PREMATURE C_MIN = 0 AND EVERY FIXED HORIZON TAU_FIX <= TAU_BAR: EXACT CROSSOVER TRICHOTOMY, ZERO-ORACLE BLIND LEADERCONTRAST STOPPING, EXACT 2*TAU_CROSS < TAU_HALT <-> PCRIT < 1/2 <-> 1 - R_1/R_2 < C_MIN EQUIVALENCES, EQUAL-WEIGHT (P = 1/2) DICHOTOMY & SHARP WEIGHTED-MIXTURE DOMINANCE (LOHERHS ROOTING + Wave 21 runnerUpContrast & contrastHaltTime, twoOscMotherEnergy; cures d442 M1 + M2 / LM-4) - proves: (a) under true drives h_2 < h_1 (Delta = h_1 - h_2 > 0) and noisy rival head-start 0 < r_1 < r_2, twoOscAmpQuat obeys exact loheRHS ODE & strict twoOscMotherEnergy dissipation with exact crossover trichotomy at tau_cross = log(r_2/r_1)/Delta > 0 (re < imI iff tau < tau_cross; premature c_min = 0 commits WRONG at tau = 0; runnerUpContrast = 0 at tau_cross and increases strictly monotonically to 1 for all tau > tau_cross with zero double-lighting trough); (b) rivalContrast peaks at tau = 0 with value 1 - r_1/r_2 and decreases strictly to 0 at tau_cross, proving exact two-way equivalences 2*tau_cross < tau_halt <-> pCrit < 1/2 <-> 1 - r_1/r_2 < c_min <-> r_2/r_1 < 1/(1 - c_min) (with exact misfire converse at c_min <= 1 - r_1/r_2), and under 1 - r_1/r_2 < c_min < 1 the zero-oracle blind leaderContrast NEVER triggers falsely on [0, tau_cross] and obeys c_min <= leaderContrast <-> tau_halt <= tau for all tau >= 0 (committing CORRECT at tau_halt = contrastHaltTime); (c) on Easy/Hard mixtures (0 < Delta_hard < Delta_easy), proves equal-weight (p = 1/2) raw-argmax correctness at tau_bar(1/2) (tau_cross(hard) < tau_bar(1/2), so re > imI) alongside universal p in (0, 1) confidence-contrast dominance (tau_e < tau_bar(p) < tau_h so leaderContrast < c_min on [0, tau_bar(p)]), AND exact sharp weighted-mixture iff tau_bar(p) < tau_cross(hard) <-> (1 - p)*(Delta_hard/Delta_easy) + p < pCrit (impossible for p >= pCrit; achievable for 0 < p < pCrit once Delta_easy > Delta_hard*(1 - p)/(pCrit - p)) simultaneously dominating BOTH c_min = 0 (wrong on Easy & Hard) AND every fixed horizon 0 <= tau_fix <= tau_bar (rival still leads on Hard); and (d) exact rational witness p = 1/4, r_1 = 1, r_2 = 3, c_min = 3/4, Delta_easy = 10, Delta_hard = 1 (tau_bar(1/4) = (13/40)*log 12 < log 3 = tau_cross(hard) < (11/20)*log 12 = tau_bar(1/2) < log 12 = tau_halt(hard))",
    paper := "LearningMouthAndAdaptiveHaltingLaws.lean; FluentRoleBoundSpeechAndEpisodicReturn.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; UnifiedOrganIntegrationAndGroundingLaws.lean; d442 M1 & M2; LM-4" }

end Foundation.Rung0.LearningMouthAndAdaptiveHaltingLaws
