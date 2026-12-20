import Foundation.Meta
import Foundation.Rung2_Matter_3D.AutonomousThermalShearMeltingFluidRawHopLaw

/-!
# Module 117 (Rung 2.20 / Target 3C-2 — Large-Volume `32k → 512k` 4D CDT Continuum Limit: `EXP-LP-117`)
## Exact Total-$N_4$ Volume-Fixing Coupling Invariance, Constant-Aspect-Ratio 4D Hausdorff
## Scaling Collapse (`T ∝ N_4^{1/4}`), ANOVA Susceptibility Decomposition, and Living `CliffordCLR`
## Attractor Contraction Laws

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (Advancing `Target 3C-2` Beyond `EXP-LP-115C R2`):**
In `EXP-LP-115C R2`, extending 4D CDT from `128k` to `256k` hit two structural barriers:
(i) `CDT_MAX_T_SLICES = 128` capped `T = 120` (shrinking `T / N_4^{1/4}` by `15.9%`), and
(ii) `N_{41}`-only quadratic volume fixing coupled small per-replica `K_4` centering offsets
directly into shifts of the bare asymmetry `Δ_eff`, amplifying between-replica variance (`53%–88%`).
Module 117 and its companion experiment `EXP-LP-117` formalize and test the clean mathematical
and computational resolution across a full `16×` 4D spacetime volume span (`32k → 64k → 128k →
256k → 512k`, with exact constant aspect ratio `T = 80 → 96 → 114 → 136 → 160` and 21-bit vertex
hashing supporting `N_4 > 512k`):
1. **Part 1 (`.mathematics`):** Exact total-$N_4$ quadratic volume-fixing invariance vs.
   $N_{41}$-only asymmetry contamination — proves via `HasDerivAt` and square completion that
   total-$N_4$ fixing `ε (N₄₁ + N₃₂ - N₄_bar)²` leaves `∂_{N₄₁} S - ∂_{N₃₂} S ≡ Δ` strictly
   invariant under any `K₄` shift `δK₄` (which shifts ONLY `N₄_bar ↦ N₄_bar - δK₄ / (2ε)`),
   whereas $N_{41}$-only fixing contaminates the marginal asymmetry by `+2ε (N₄₁ - N₄₁_bar)`;
   also proves exact equivalence to the textbook Ambjørn–Jurkiewicz–Loll action.
2. **Part 2 (`.mathematics`):** Constant-aspect-ratio 4D Hausdorff (`d_H = 4`) scaling collapse
   (`T(N₄) = c_T N₄^{1/4}`, `w(N₄) = s₀ N₄^{1/4}`, `A(N₄) = A₀ N₄^{3/4}`), exact `16×` volume
   doubling law (`T(16 N₄) = 2 T(N₄)`, `A(16 N₄) = 8 A(N₄)`, `A · w = (A₀ s₀) N₄`), minimal-stalk
   evaporation `v_s / A(N₄) → 0` vs. uncondensed cylinder floor `c_s / A₀ > 0`, and the UV
   2nd-order continuum-limit (`α > 0 ⟹ a(N₄) → 0`) vs. crossover-floor (`α = 0 ⟹ a(N₄) = a₀`)
   dichotomy.
3. **Part 3 (`.mathematics`):** Exact ANOVA within-replica vs. between-replica susceptibility
   decomposition (`χ_total = χ_within + χ_between`, `0 ≤ χ_between / χ_total ≤ 1`, strict
   inflation `χ_within < χ_total` whenever `var_between > 0`) and linearized Living `CliffordCLR`
   two-start attractor contraction (`|κ_A(n) - κ_B(n)| = ρ^n |κ_A - κ_B| → 0` for `ρ ∈ (0, 1)`)
   versus permanent Frozen-CLR (`dK/dt = 0`, `ρ = 1`) initial-condition separation.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive bridge & non-vacuous witness
   instantiating any Rung-0 `SubstrateSpec S` (`r_4D = 5`) via Module 116 onto the explicitly
   projected conjuncts of Parts 1–3. *(Hard boundary: proves conditional discrete-action,
   scaling, and statistical laws; whether 4D CDT achieves a 2nd-order UV continuum limit up to
   `N_4 = 512k` or stalls at a finite crossover floor, and whether Living `CliffordCLR` self-locks
   at Planck scale or flows toward `C_b`, are audited empirically in `EXP-LP-117`.)*
-/

namespace Foundation.Rung2.FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw

open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw
open Foundation.Rung2.AutonomousThermalShearMeltingFluidRawHopLaw

noncomputable section

/-! ##########################################################################################
    PART 1: EXACT TOTAL-N_4 VOLUME-FIXING COUPLING INVARIANCE VS. N_41 ASYMMETRY CONTAMINATION
    ########################################################################################## -/

section Part1TotalN4VolumeFixingInvariance

/-- Discrete 4D CDT Regge action with **total-`N_4`** quadratic volume fixing
`ε (N₄₁ + N₃₂ - N₄_bar)²`. -/
def cdtActionTotalN4 (κ₀ K₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ) : ℝ :=
  -(κ₀ + 6 * Δ) * N₀ + K₄ * (N₄₁ + N₃₂) + Δ * N₄₁ + ε * (N₄₁ + N₃₂ - N₄_bar) ^ 2

/-- Discrete 4D CDT Regge action with **`N_{41}`-only** quadratic volume fixing
`ε (N₄₁ - N₄₁_bar)²`. -/
def cdtActionN41Only (κ₀ K₄ Δ ε N₄₁_bar N₀ N₄₁ N₃₂ : ℝ) : ℝ :=
  -(κ₀ + 6 * Δ) * N₀ + K₄ * (N₄₁ + N₃₂) + Δ * N₄₁ + ε * (N₄₁ - N₄₁_bar) ^ 2

/-- Textbook Ambjørn–Jurkiewicz–Loll (AJL) 4D CDT Euclidean Regge action with total-`N_4`
quadratic volume fixing: `-(κ₀ + 6 Δ) N₀ + k₄ (N₄₁ + N₃₂) + Δ (2 N₄₁ + N₃₂) + ε (N₄ - N₄_bar)²`. -/
def cdtActionAJLTotalN4 (κ₀ k₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ) : ℝ :=
  -(κ₀ + 6 * Δ) * N₀ + k₄ * (N₄₁ + N₃₂) + Δ * (2 * N₄₁ + N₃₂) + ε * (N₄₁ + N₃₂ - N₄_bar) ^ 2

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Exact Total-`N_4` Marginal Asymmetry Invariance:** for every `(κ₀, K₄, Δ, ε, N₄_bar, N₀, N₄₁, N₃₂)`,
  the partial derivatives of `cdtActionTotalN4` with respect to `N₄₁` and `N₃₂` equal
  `K₄ + Δ + 2 ε (N₄₁ + N₃₂ - N₄_bar)` and `K₄ + 2 ε (N₄₁ + N₃₂ - N₄_bar)`, whose difference is
  identically `Δ` (zero coupling contamination from `K₄`, `ε`, or `N₄_bar`);
- **(1B) Exact Square-Completion Target Shift Under `K₄ ↦ K₄ + δK₄`:** for `ε ≠ 0`, shifting
  `K₄` by `δK₄` in `cdtActionTotalN4` equals shifting ONLY `N₄_bar` to `N₄_bar - δK₄ / (2 ε)`
  plus the `(N₀, N₄₁, N₃₂)`-independent constant `δK₄ * N₄_bar - δK₄² / (4 ε)`, preserving `(κ₀, Δ)`
  identically;
- **(1C) Exact `N_{41}`-Only Fixing Asymmetry Contamination:** the marginal difference of
  `cdtActionN41Only` equals `Δ + 2 ε (N₄₁ - N₄₁_bar)`, which strictly differs from `Δ` whenever
  `ε > 0` and `N₄₁ ≠ N₄₁_bar`;
- **(1D) Exact Equivalence to Textbook AJL Action:** substituting `K₄ = k₄ + Δ` reproduces
  `cdtActionAJLTotalN4` identically. -/
theorem total_n4_fixing_coupling_invariance_and_n41_contamination_law :
    (∀ κ₀ K₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ,
      HasDerivAt (fun x : ℝ => cdtActionTotalN4 κ₀ K₄ Δ ε N₄_bar N₀ x N₃₂)
        (K₄ + Δ + 2 * ε * (N₄₁ + N₃₂ - N₄_bar)) N₄₁ ∧
      HasDerivAt (fun y : ℝ => cdtActionTotalN4 κ₀ K₄ Δ ε N₄_bar N₀ N₄₁ y)
        (K₄ + 2 * ε * (N₄₁ + N₃₂ - N₄_bar)) N₃₂ ∧
      (K₄ + Δ + 2 * ε * (N₄₁ + N₃₂ - N₄_bar)) - (K₄ + 2 * ε * (N₄₁ + N₃₂ - N₄_bar)) = Δ) ∧
    (∀ κ₀ K₄ δK₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ, ε ≠ 0 →
      cdtActionTotalN4 κ₀ (K₄ + δK₄) Δ ε N₄_bar N₀ N₄₁ N₃₂ =
        cdtActionTotalN4 κ₀ K₄ Δ ε (N₄_bar - δK₄ / (2 * ε)) N₀ N₄₁ N₃₂ +
          (δK₄ * N₄_bar - δK₄ ^ 2 / (4 * ε))) ∧
    (∀ κ₀ K₄ Δ ε N₄₁_bar N₀ N₄₁ N₃₂ : ℝ,
      HasDerivAt (fun x : ℝ => cdtActionN41Only κ₀ K₄ Δ ε N₄₁_bar N₀ x N₃₂)
        (K₄ + Δ + 2 * ε * (N₄₁ - N₄₁_bar)) N₄₁ ∧
      HasDerivAt (fun y : ℝ => cdtActionN41Only κ₀ K₄ Δ ε N₄₁_bar N₀ N₄₁ y) K₄ N₃₂ ∧
      (K₄ + Δ + 2 * ε * (N₄₁ - N₄₁_bar)) - K₄ = Δ + 2 * ε * (N₄₁ - N₄₁_bar) ∧
      (0 < ε → N₄₁ ≠ N₄₁_bar → (K₄ + Δ + 2 * ε * (N₄₁ - N₄₁_bar)) - K₄ ≠ Δ)) ∧
    (∀ κ₀ k₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ,
      cdtActionTotalN4 κ₀ (k₄ + Δ) Δ ε N₄_bar N₀ N₄₁ N₃₂ =
        cdtActionAJLTotalN4 κ₀ k₄ Δ ε N₄_bar N₀ N₄₁ N₃₂) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro κ₀ K₄ Δ ε N₄_bar N₀ N₄₁ N₃₂
    refine ⟨?_, ?_, by ring⟩
    · unfold cdtActionTotalN4
      have h1 : HasDerivAt (fun x : ℝ => x + N₃₂) 1 N₄₁ := (hasDerivAt_id N₄₁).add_const N₃₂
      have h2 : HasDerivAt (fun x : ℝ => x + N₃₂ - N₄_bar) 1 N₄₁ := h1.sub_const N₄_bar
      have hsq : HasDerivAt (fun x : ℝ => (x + N₃₂ - N₄_bar) ^ 2) (2 * (N₄₁ + N₃₂ - N₄_bar)) N₄₁ := by
        convert h2.pow 2 using 1
        ring
      have hlin := ((hasDerivAt_const N₄₁ (-(κ₀ + 6 * Δ) * N₀)).add (h1.const_mul K₄)).add
        ((hasDerivAt_id N₄₁).const_mul Δ)
      convert hlin.add (hsq.const_mul ε) using 1
      ring
    · unfold cdtActionTotalN4
      have h1 : HasDerivAt (fun y : ℝ => N₄₁ + y) 1 N₃₂ := (hasDerivAt_id N₃₂).const_add N₄₁
      have h2 : HasDerivAt (fun y : ℝ => N₄₁ + y - N₄_bar) 1 N₃₂ := h1.sub_const N₄_bar
      have hsq : HasDerivAt (fun y : ℝ => (N₄₁ + y - N₄_bar) ^ 2) (2 * (N₄₁ + N₃₂ - N₄_bar)) N₃₂ := by
        convert h2.pow 2 using 1
        ring
      have hlin := ((hasDerivAt_const N₃₂ (-(κ₀ + 6 * Δ) * N₀)).add (h1.const_mul K₄)).add
        (hasDerivAt_const N₃₂ (Δ * N₄₁))
      convert hlin.add (hsq.const_mul ε) using 1
      ring
  · intro κ₀ K₄ δK₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ hε
    unfold cdtActionTotalN4
    field_simp [hε]
    ring
  · intro κ₀ K₄ Δ ε N₄₁_bar N₀ N₄₁ N₃₂
    refine ⟨?_, ?_, by ring, ?_⟩
    · unfold cdtActionN41Only
      have h1 : HasDerivAt (fun x : ℝ => x + N₃₂) 1 N₄₁ := (hasDerivAt_id N₄₁).add_const N₃₂
      have h2 : HasDerivAt (fun x : ℝ => x - N₄₁_bar) 1 N₄₁ := (hasDerivAt_id N₄₁).sub_const N₄₁_bar
      have hsq : HasDerivAt (fun x : ℝ => (x - N₄₁_bar) ^ 2) (2 * (N₄₁ - N₄₁_bar)) N₄₁ := by
        convert h2.pow 2 using 1
        ring
      have hlin := ((hasDerivAt_const N₄₁ (-(κ₀ + 6 * Δ) * N₀)).add (h1.const_mul K₄)).add
        ((hasDerivAt_id N₄₁).const_mul Δ)
      convert hlin.add (hsq.const_mul ε) using 1
      ring
    · unfold cdtActionN41Only
      have h1 : HasDerivAt (fun y : ℝ => N₄₁ + y) 1 N₃₂ := (hasDerivAt_id N₃₂).const_add N₄₁
      have hlin := ((hasDerivAt_const N₃₂ (-(κ₀ + 6 * Δ) * N₀)).add (h1.const_mul K₄)).add
        (hasDerivAt_const N₃₂ (Δ * N₄₁))
      convert hlin.add (hasDerivAt_const N₃₂ (ε * (N₄₁ - N₄₁_bar) ^ 2)) using 1
      ring
    · intro hε hne heq
      have hzero : 2 * ε * (N₄₁ - N₄₁_bar) = 0 := by linarith
      have hsub : N₄₁ - N₄₁_bar = 0 := by
        rcases mul_eq_zero.mp hzero with h2e | hdiff
        · linarith
        · exact hdiff
      exact hne (sub_eq_zero.mp hsub)
  · intro κ₀ k₄ Δ ε N₄_bar N₀ N₄₁ N₃₂
    unfold cdtActionTotalN4 cdtActionAJLTotalN4
    ring

end Part1TotalN4VolumeFixingInvariance

/-! ##########################################################################################
    PART 2: CONSTANT-ASPECT-RATIO 4D HAUSDORFF SCALING COLLAPSE, STALK EVAPORATION & UV FSS
    ########################################################################################## -/

section Part2FourDHausdorffScalingAndContinuumFss

/-- Constant-aspect-ratio 4D CDT temporal extent `T(N₄) = c_T N₄^{1/4}` (`d_H = 4`). -/
def cdtScaledTimeExtent (c_T N₄ : ℝ) : ℝ :=
  c_T * N₄ ^ ((1 : ℝ) / 4)

/-- 4D de Sitter spatial-volume peak amplitude `A(N₄) = A₀ N₄^{3/4}` (`d_H = 4`). -/
def cdtDeSitterPeakAmp (A₀ N₄ : ℝ) : ℝ :=
  A₀ * N₄ ^ ((3 : ℝ) / 4)

/-- 4D de Sitter temporal blob width `w(N₄) = s₀ N₄^{1/4}` (`d_H = 4`). -/
def cdtDeSitterBlobWidth (s₀ N₄ : ℝ) : ℝ :=
  s₀ * N₄ ^ ((1 : ℝ) / 4)

/-- UV lattice-spacing finite-size scaling ansatz `a(N₄) / ℓ_Pl = a₀ (N₄ / N_ref)^{-α/2}`
(`α > 0`: 2nd-order UV continuum limit; `α = 0`: constant finite-spacing crossover floor). -/
def cdtLatticeSpacingRatio (a₀ N_ref α N₄ : ℝ) : ℝ :=
  a₀ * (N₄ / N_ref) ^ (-(α / 2))

private lemma rpow_16_quarter : (16 : ℝ) ^ ((1 : ℝ) / 4) = 2 := by
  have h16 : (16 : ℝ) = (2 : ℝ) ^ (4 : ℝ) := by norm_num
  rw [h16, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2)]
  norm_num

private lemma rpow_16_three_quarters : (16 : ℝ) ^ ((3 : ℝ) / 4) = 8 := by
  have h16 : (16 : ℝ) = (2 : ℝ) ^ (4 : ℝ) := by norm_num
  rw [h16, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2)]
  norm_num

private lemma tendsto_cdtLatticeSpacingRatio_zero (a₀ N_ref α : ℝ)
    (hNref : 0 < N_ref) (hα : 0 < α) :
    Filter.Tendsto (fun N₄ : ℝ => cdtLatticeSpacingRatio a₀ N_ref α N₄)
      Filter.atTop (nhds 0) := by
  unfold cdtLatticeSpacingRatio
  have hdiv : Filter.Tendsto (fun N₄ : ℝ => N₄ / N_ref) Filter.atTop Filter.atTop :=
    Filter.Tendsto.atTop_div_const hNref Filter.tendsto_id
  have hneg : -(α / 2) < 0 := by linarith
  have hpow : Filter.Tendsto (fun x : ℝ => x ^ (-(α / 2))) Filter.atTop (nhds 0) :=
    tendsto_rpow_neg_atTop (by linarith : 0 < α / 2)
  simpa using (hpow.comp hdiv).const_mul a₀

private lemma tendsto_stalk_evaporation_zero (v_s A₀ : ℝ) (hA₀ : 0 < A₀) :
    Filter.Tendsto (fun N₄ : ℝ => v_s / cdtDeSitterPeakAmp A₀ N₄)
      Filter.atTop (nhds 0) := by
  have hpow : Filter.Tendsto (fun N₄ : ℝ => N₄ ^ (-((3 : ℝ) / 4))) Filter.atTop (nhds 0) :=
    tendsto_rpow_neg_atTop (by norm_num : (0 : ℝ) < 3 / 4)
  have heq : ∀ᶠ N₄ : ℝ in Filter.atTop,
      (v_s / A₀) * N₄ ^ (-((3 : ℝ) / 4)) = v_s / cdtDeSitterPeakAmp A₀ N₄ := by
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with N₄ hN₄
    unfold cdtDeSitterPeakAmp
    rw [Real.rpow_neg hN₄.le]
    field_simp [hA₀.ne', (Real.rpow_pos_of_pos hN₄ ((3 : ℝ) / 4)).ne']
  have hmul : Filter.Tendsto (fun N₄ : ℝ => (v_s / A₀) * N₄ ^ (-((3 : ℝ) / 4)))
      Filter.atTop (nhds 0) := by
    simpa using hpow.const_mul (v_s / A₀)
  exact hmul.congr' heq

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Exact 4D Aspect-Ratio & Volume-Conservation Scaling (`d_H = 4`):** for `c_T > 0, s₀ > 0, A₀ > 0, N₄ > 0`:
  - `cdtScaledTimeExtent c_T N₄ / cdtDeSitterBlobWidth s₀ N₄ = c_T / s₀` (strictly volume-independent!),
  - `cdtDeSitterPeakAmp A₀ N₄ * cdtDeSitterBlobWidth s₀ N₄ = (A₀ * s₀) * N₄`,
  - `cdtScaledTimeExtent c_T (16 * N₄) = 2 * cdtScaledTimeExtent c_T N₄` (`32k → 512k`, `T: 80 → 160`!),
  - `cdtDeSitterPeakAmp A₀ (16 * N₄) = 8 * cdtDeSitterPeakAmp A₀ N₄`;
- **(2B) Minimal-Stalk Evaporation vs. Uncondensed Cylinder Floor:** for any constant stalk `v_s` and
  `A₀ > 0`, `v_s / cdtDeSitterPeakAmp A₀ N₄ → 0` as `N₄ → +∞`, whereas an uncondensed cylinder stalk
  `c_s * N₄^{3/4}` keeps the ratio strictly fixed at `c_s / A₀ > 0` for all `N₄ > 0`;
- **(2C) UV Continuum-Limit vs. Crossover-Floor Dichotomy:** for `a₀ > 0, N_ref > 0`:
  - If `α > 0`, `cdtLatticeSpacingRatio a₀ N_ref α N₄ → 0` as `N₄ → +∞`, is strictly decreasing
    for `0 < N₁ < N₂`, and satisfies `cdtLatticeSpacingRatio a₀ N_ref α (16 * N₄) / cdtLatticeSpacingRatio a₀ N_ref α N₄ = 16 ^ (-(α / 2)) < 1`;
  - If `α = 0`, `cdtLatticeSpacingRatio a₀ N_ref 0 N₄ = a₀` identically for all `N₄ > 0`. -/
theorem cdt_4d_hausdorff_scaling_collapse_and_continuum_fss_law :
    (∀ c_T s₀ A₀ N₄ : ℝ, 0 < c_T → 0 < s₀ → 0 < A₀ → 0 < N₄ →
      cdtScaledTimeExtent c_T N₄ / cdtDeSitterBlobWidth s₀ N₄ = c_T / s₀ ∧
      cdtDeSitterPeakAmp A₀ N₄ * cdtDeSitterBlobWidth s₀ N₄ = (A₀ * s₀) * N₄ ∧
      cdtScaledTimeExtent c_T (16 * N₄) = 2 * cdtScaledTimeExtent c_T N₄ ∧
      cdtDeSitterPeakAmp A₀ (16 * N₄) = 8 * cdtDeSitterPeakAmp A₀ N₄) ∧
    (∀ v_s c_s A₀ : ℝ, 0 < c_s → 0 < A₀ →
      Filter.Tendsto (fun N₄ : ℝ => v_s / cdtDeSitterPeakAmp A₀ N₄) Filter.atTop (nhds 0) ∧
      (∀ N₄ : ℝ, 0 < N₄ → (c_s * N₄ ^ ((3 : ℝ) / 4)) / cdtDeSitterPeakAmp A₀ N₄ = c_s / A₀)) ∧
    (∀ a₀ N_ref α : ℝ, 0 < a₀ → 0 < N_ref → 0 < α →
      Filter.Tendsto (fun N₄ : ℝ => cdtLatticeSpacingRatio a₀ N_ref α N₄) Filter.atTop (nhds 0) ∧
      (∀ N₁ N₂ : ℝ, 0 < N₁ → N₁ < N₂ →
        cdtLatticeSpacingRatio a₀ N_ref α N₂ < cdtLatticeSpacingRatio a₀ N_ref α N₁) ∧
      (∀ N₄ : ℝ, 0 < N₄ →
        cdtLatticeSpacingRatio a₀ N_ref α (16 * N₄) / cdtLatticeSpacingRatio a₀ N_ref α N₄ =
          (16 : ℝ) ^ (-(α / 2)) ∧ (16 : ℝ) ^ (-(α / 2)) < 1)) ∧
    (∀ a₀ N_ref N₄ : ℝ, 0 < N_ref → 0 < N₄ →
      cdtLatticeSpacingRatio a₀ N_ref 0 N₄ = a₀) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro c_T s₀ A₀ N₄ _hc hs _hA hN
    have hq_pos : 0 < N₄ ^ ((1 : ℝ) / 4) := Real.rpow_pos_of_pos hN _
    refine ⟨?_, ?_, ?_, ?_⟩
    · unfold cdtScaledTimeExtent cdtDeSitterBlobWidth
      field_simp [hs.ne', hq_pos.ne']
    · unfold cdtDeSitterPeakAmp cdtDeSitterBlobWidth
      calc
        A₀ * N₄ ^ ((3 : ℝ) / 4) * (s₀ * N₄ ^ ((1 : ℝ) / 4))
            = (A₀ * s₀) * (N₄ ^ ((3 : ℝ) / 4) * N₄ ^ ((1 : ℝ) / 4)) := by ring
        _ = (A₀ * s₀) * N₄ ^ ((3 : ℝ) / 4 + (1 : ℝ) / 4) := by rw [← Real.rpow_add hN]
        _ = (A₀ * s₀) * N₄ := by norm_num
    · unfold cdtScaledTimeExtent
      rw [Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 16) hN.le, rpow_16_quarter]
      ring
    · unfold cdtDeSitterPeakAmp
      rw [Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 16) hN.le, rpow_16_three_quarters]
      ring
  · intro v_s c_s A₀ _hc hA
    refine ⟨tendsto_stalk_evaporation_zero v_s A₀ hA, ?_⟩
    intro N₄ hN
    unfold cdtDeSitterPeakAmp
    have hp : 0 < N₄ ^ ((3 : ℝ) / 4) := Real.rpow_pos_of_pos hN _
    field_simp [hA.ne', hp.ne']
  · intro a₀ N_ref α ha hNref hα
    refine ⟨tendsto_cdtLatticeSpacingRatio_zero a₀ N_ref α hNref hα, ?_, ?_⟩
    · intro N₁ N₂ hN₁ hlt
      unfold cdtLatticeSpacingRatio
      have hx1 : 0 < N₁ / N_ref := div_pos hN₁ hNref
      have hxlt : N₁ / N_ref < N₂ / N_ref := div_lt_div_of_pos_right hlt hNref
      have hpow : (N₂ / N_ref) ^ (-(α / 2)) < (N₁ / N_ref) ^ (-(α / 2)) :=
        Real.rpow_lt_rpow_of_neg hx1 hxlt (by linarith)
      exact mul_lt_mul_of_pos_left hpow ha
    · intro N₄ hN
      unfold cdtLatticeSpacingRatio
      have hx : 0 < N₄ / N_ref := div_pos hN hNref
      have h16x : 16 * N₄ / N_ref = 16 * (N₄ / N_ref) := by ring
      have hpos : 0 < a₀ * (N₄ / N_ref) ^ (-(α / 2)) :=
        mul_pos ha (Real.rpow_pos_of_pos hx _)
      constructor
      · rw [h16x, Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 16) hx.le]
        field_simp [ha.ne', (Real.rpow_pos_of_pos hx _).ne']
      · exact Real.rpow_lt_one_of_one_lt_of_neg (by norm_num : (1 : ℝ) < 16) (by linarith)
  · intro a₀ N_ref N₄ _hNref _hN
    unfold cdtLatticeSpacingRatio
    simp

end Part2FourDHausdorffScalingAndContinuumFss

/-! ##########################################################################################
    PART 3: ANOVA SUSCEPTIBILITY DECOMPOSITION & LIVING `CliffordCLR` ATTRACTOR CONTRACTION
    ########################################################################################## -/

section Part3AnovaSusceptibilityAndLivingAttractor

/-- Pooled susceptibility `χ = N₄ · var` from volume `N₄` and sample variance `var`. -/
def cdtSusceptibility (N₄ var : ℝ) : ℝ :=
  N₄ * var

/-- Linearized discrete-epoch coupling evolution `κ(n) = κ_* + ρ^n (κ₀ - κ_*)` toward an
attractor `κ_*` with contraction factor `ρ` (`ρ ∈ (0, 1)` Living `CliffordCLR`; `ρ = 1` Frozen). -/
def couplingFlowStep (κ_star ρ κ₀ : ℝ) (n : ℕ) : ℝ :=
  κ_star + ρ ^ n * (κ₀ - κ_star)

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Assuming the additive variance decomposition `var_total = var_within + var_between` and the
linearized discrete-epoch contraction model `couplingFlowStep κ_star ρ κ₀ n = κ_star + ρ^n (κ₀ - κ_star)`,
proves directly:
- **(3A) Exact ANOVA Within-vs-Between Susceptibility Decomposition:** for `N₄ > 0`,
  `var_within ≥ 0`, `var_between ≥ 0`:
  - `cdtSusceptibility N₄ (var_within + var_between) = cdtSusceptibility N₄ var_within + cdtSusceptibility N₄ var_between`,
  - when `var_within + var_between > 0`, the between-replica fraction lies in `[0, 1]`,
  - and whenever `var_between > 0`, `cdtSusceptibility N₄ var_within < cdtSusceptibility N₄ (var_within + var_between)`;
- **(3B) Linearized Two-Start Contraction vs. Frozen Separation:**
  - For any `κ_star, κ_A, κ_B` and contraction factor `ρ ∈ (0, 1)`,
    `|couplingFlowStep κ_star ρ κ_A n - couplingFlowStep κ_star ρ κ_B n| = ρ ^ n * |κ_A - κ_B|`,
    which tends to `0` as `n → ∞`;
  - Under Frozen-CLR (`dK/dt = 0`, `ρ = 1`), for every `n : ℕ`,
    `|couplingFlowStep κ_star 1 κ_A n - couplingFlowStep κ_star 1 κ_B n| = |κ_A - κ_B|` (strictly
    positive whenever `κ_A ≠ κ_B`). -/
theorem replica_susceptibility_decomposition_and_living_clr_attractor_law :
    (∀ N₄ var_within var_between : ℝ, 0 < N₄ → 0 ≤ var_within → 0 ≤ var_between →
      cdtSusceptibility N₄ (var_within + var_between) =
        cdtSusceptibility N₄ var_within + cdtSusceptibility N₄ var_between ∧
      (0 < var_within + var_between →
        0 ≤ cdtSusceptibility N₄ var_between / cdtSusceptibility N₄ (var_within + var_between) ∧
        cdtSusceptibility N₄ var_between / cdtSusceptibility N₄ (var_within + var_between) ≤ 1) ∧
      (0 < var_between →
        cdtSusceptibility N₄ var_within < cdtSusceptibility N₄ (var_within + var_between))) ∧
    (∀ κ_star ρ κ_A κ_B : ℝ, 0 < ρ → ρ < 1 →
      (∀ n : ℕ,
        |couplingFlowStep κ_star ρ κ_A n - couplingFlowStep κ_star ρ κ_B n| =
          ρ ^ n * |κ_A - κ_B|) ∧
      Filter.Tendsto
        (fun n : ℕ => |couplingFlowStep κ_star ρ κ_A n - couplingFlowStep κ_star ρ κ_B n|)
        Filter.atTop (nhds 0)) ∧
    (∀ κ_star κ_A κ_B : ℝ,
      (∀ n : ℕ, |couplingFlowStep κ_star 1 κ_A n - couplingFlowStep κ_star 1 κ_B n| = |κ_A - κ_B|) ∧
      (κ_A ≠ κ_B → ∀ n : ℕ, 0 < |couplingFlowStep κ_star 1 κ_A n - couplingFlowStep κ_star 1 κ_B n|)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro N₄ vw vb hN hvw hvb
    unfold cdtSusceptibility
    refine ⟨by ring, ?_, ?_⟩
    · intro htot
      have hden : 0 < N₄ * (vw + vb) := mul_pos hN htot
      constructor
      · exact div_nonneg (mul_nonneg hN.le hvb) hden.le
      · rw [div_le_one hden]
        nlinarith
    · intro hvb_pos
      nlinarith
  · intro κ_star ρ κ_A κ_B hρ0 hρ1
    have hsep : ∀ n : ℕ,
        |couplingFlowStep κ_star ρ κ_A n - couplingFlowStep κ_star ρ κ_B n| =
          ρ ^ n * |κ_A - κ_B| := by
      intro n
      unfold couplingFlowStep
      have hsub : (κ_star + ρ ^ n * (κ_A - κ_star)) - (κ_star + ρ ^ n * (κ_B - κ_star)) =
          ρ ^ n * (κ_A - κ_B) := by ring
      rw [hsub, abs_mul, abs_of_pos (pow_pos hρ0 n)]
    refine ⟨hsep, ?_⟩
    have hpow : Filter.Tendsto (fun n : ℕ => ρ ^ n) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one hρ0.le hρ1
    have hlim : Filter.Tendsto (fun n : ℕ => ρ ^ n * |κ_A - κ_B|) Filter.atTop (nhds 0) := by
      simpa using hpow.mul_const |κ_A - κ_B|
    exact hlim.congr (fun n => (hsep n).symm)
  · intro κ_star κ_A κ_B
    have hsep : ∀ n : ℕ,
        |couplingFlowStep κ_star 1 κ_A n - couplingFlowStep κ_star 1 κ_B n| = |κ_A - κ_B| := by
      intro n
      unfold couplingFlowStep
      simp
    refine ⟨hsep, ?_⟩
    intro hne n
    rw [hsep n]
    exact abs_pos.mpr (sub_ne_zero.mpr hne)

end Part3AnovaSusceptibilityAndLivingAttractor

/-! ##########################################################################################
    PART 4: `.rooted` MOTHER-PRIMITIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
`Module 116` Part 4A and conjoins the following explicitly projected conditional laws:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium at `(1, 0, 1)`;
2. Part 1 projected exact total-`N_4` `K₄`-shift square completion (marginal derivative invariance
   and `N_{41}`-only contamination live directly in Part 1);
3. Part 2 projected constant-aspect-ratio 4D `16×` temporal doubling (`T(16 N₄) = 2 T(N₄)`),
   exact 4D volume product (`A(N₄) w(N₄) = (A₀ s₀) N₄`), UV continuum limit (`α > 0 ⟹ a(N₄) → 0`),
   and constant crossover floor (`α = 0 ⟹ a(N₄) = a₀`) (minimal-stalk evaporation lives directly in Part 2);
4. Part 3 projected linearized two-start contraction limit (`|κ_A(n) - κ_B(n)| → 0` for `ρ ∈ (0, 1)`)
   (ANOVA susceptibility inflation and Frozen `ρ = 1` separation live directly in Part 3).
*(Hard boundary: conditional action, scaling, and statistical interface; empirical 4D CDT
`32k → 512k` scaling and Living `L_Align_57` convergence are audited in `EXP-LP-117`.)* -/
theorem canonical_4d_cdt_continuum_fss_and_living_attractor_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ κ₀ K₄ δK₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ, ε ≠ 0 →
      cdtActionTotalN4 κ₀ (K₄ + δK₄) Δ ε N₄_bar N₀ N₄₁ N₃₂ =
        cdtActionTotalN4 κ₀ K₄ Δ ε (N₄_bar - δK₄ / (2 * ε)) N₀ N₄₁ N₃₂ +
          (δK₄ * N₄_bar - δK₄ ^ 2 / (4 * ε))) ∧
    (∀ c_T s₀ A₀ N₄ : ℝ, 0 < c_T → 0 < s₀ → 0 < A₀ → 0 < N₄ →
      cdtScaledTimeExtent c_T (16 * N₄) = 2 * cdtScaledTimeExtent c_T N₄ ∧
      cdtDeSitterPeakAmp A₀ N₄ * cdtDeSitterBlobWidth s₀ N₄ = (A₀ * s₀) * N₄) ∧
    (∀ a₀ N_ref α : ℝ, 0 < a₀ → 0 < N_ref → 0 < α →
      Filter.Tendsto (fun N₄ : ℝ => cdtLatticeSpacingRatio a₀ N_ref α N₄) Filter.atTop (nhds 0)) ∧
    (∀ a₀ N_ref N₄ : ℝ, 0 < N_ref → 0 < N₄ →
      cdtLatticeSpacingRatio a₀ N_ref 0 N₄ = a₀) ∧
    (∀ κ_star ρ κ_A κ_B : ℝ, 0 < ρ → ρ < 1 →
      Filter.Tendsto
        (fun n : ℕ => |couplingFlowStep κ_star ρ κ_A n - couplingFlowStep κ_star ρ κ_B n|)
        Filter.atTop (nhds 0)) := by
  have h116 := canonical_autonomous_shear_melting_fluid_raw_hop_bridge S hr4
  dsimp only at h116 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, _⟩ := h116
  have h1 := total_n4_fixing_coupling_invariance_and_n41_contamination_law
  have h2 := cdt_4d_hausdorff_scaling_collapse_and_continuum_fss_law
  have h3 := replica_susceptibility_decomposition_and_living_clr_attractor_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, ?_, ?_, ?_, ?_, ?_⟩
  · exact h1.2.1
  · intro c_T s₀ A₀ N₄ hc hs hA hN
    have hs4 := h2.1 c_T s₀ A₀ N₄ hc hs hA hN
    exact ⟨hs4.2.2.1, hs4.2.1⟩
  · intro a₀ N_ref α ha hNref hα
    exact (h2.2.2.1 a₀ N_ref α ha hNref hα).1
  · exact h2.2.2.2
  · intro κ_star ρ κ_A κ_B hρ0 hρ1
    exact (h3.2.1 κ_star ρ κ_A κ_B hρ0 hρ1).2

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness projecting the core substrate (`r_4D = 5, r_5D = 7`),
vacuum `CliffordCLR` equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`, `γ_PPN = 1`, exact total-`N_4`
`K₄`-shift invariance, and exact `16×` 4D temporal-extent doubling from Part 4A on
`canonicalSubstrate_exists`. -/
theorem canonical_4d_cdt_continuum_fss_and_living_attractor_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ c_T N₄ : ℝ, 0 < c_T → 0 < N₄ →
        cdtScaledTimeExtent c_T (16 * N₄) = 2 * cdtScaledTimeExtent c_T N₄) ∧
      (∀ κ₀ K₄ δK₄ Δ ε N₄_bar N₀ N₄₁ N₃₂ : ℝ, ε ≠ 0 →
        cdtActionTotalN4 κ₀ (K₄ + δK₄) Δ ε N₄_bar N₀ N₄₁ N₃₂ =
          cdtActionTotalN4 κ₀ K₄ Δ ε (N₄_bar - δK₄ / (2 * ε)) N₀ N₄₁ N₃₂ +
            (δK₄ * N₄_bar - δK₄ ^ 2 / (4 * ε))) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_4d_cdt_continuum_fss_and_living_attractor_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, hinv, h16, _, _, _⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, ?_, hinv⟩
  intro c_T N₄ hc hN
  exact (h16 c_T 1 1 N₄ hc zero_lt_one zero_lt_one hN).1

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 117)
    ########################################################################################## -/

section RegisteredNodes

def node_total_n4_fixing_coupling_invariance_and_n41_contamination_law : NodeMeta :=
  { decl := ``total_n4_fixing_coupling_invariance_and_n41_contamination_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{HasDerivAt, field_simp, ring, linarith}",
      "MODEL: discrete 4D CDT Euclidean Regge action under total-N_4 quadratic volume fixing eps (N_41 + N_32 - N_4_bar)^2 vs N_41-only fixing eps (N_41 - N_41_bar)^2 and textbook AJL form",
      "SCOPE: proves directly (1A) exact marginal asymmetry invariance d_{N_41} S - d_{N_32} S = Delta under total-N_4 fixing; (1B) exact square completion showing any K_4 shift delta K_4 shifts only N_4_bar -> N_4_bar - delta K_4 / (2 eps) with zero (kappa_0, Delta) contamination; (1C) exact N_41-only asymmetry shift +2 eps (N_41 - N_41_bar); and (1D) algebraic equivalence to the textbook AJL action. HARD BOUNDARY: exact discrete-action identity; finite-N_4 Monte Carlo equilibration is audited empirically in EXP-LP-117"
    ],
    title := "PART 1 (MOD 117) — TOTAL-`N_4` VOLUME-FIXING COUPLING INVARIANCE VS. `N_41` CONTAMINATION",
    paper := "Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean (Module 117, Part 1)" }

def node_cdt_4d_hausdorff_scaling_collapse_and_continuum_fss_law : NodeMeta :=
  { decl := ``cdt_4d_hausdorff_scaling_collapse_and_continuum_fss_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.rpow, Real.rpow_add, Real.mul_rpow, tendsto_rpow_neg_atTop, Filter.Tendsto}",
      "MODEL: constant-aspect-ratio 4D Hausdorff scaling T = c_T N_4^(1/4), w = s_0 N_4^(1/4), A = A_0 N_4^(3/4), stalk ratio v_s / A(N_4), and UV lattice-spacing ansatz a_0 (N_4 / N_ref)^(-alpha/2)",
      "SCOPE: proves directly (2A) exact volume-independent aspect ratio T / w = c_T / s_0, 4D volume product A * w = (A_0 s_0) N_4, and 16x-volume scaling T(16 N_4) = 2 T(N_4), A(16 N_4) = 8 A(N_4); (2B) minimal-stalk evaporation v_s / A(N_4) -> 0 vs constant uncondensed cylinder floor c_s / A_0; and (2C) UV continuum contraction a(N_4) -> 0 for alpha > 0 vs constant crossover floor a_0 for alpha = 0. HARD BOUNDARY: exact scaling-ansatz dichotomy; actual 32k->512k 4D CDT phase behavior is audited in EXP-LP-117"
    ],
    title := "PART 2 (MOD 117) — 4D HAUSDORFF SCALING COLLAPSE, STALK EVAPORATION & UV CONTINUUM FSS LAW",
    paper := "Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean (Module 117, Part 2)" }

def node_replica_susceptibility_decomposition_and_living_clr_attractor_law : NodeMeta :=
  { decl := ``replica_susceptibility_decomposition_and_living_clr_attractor_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{tendsto_pow_atTop_nhds_zero_of_lt_one, abs_mul, div_le_one, nlinarith}",
      "MODEL: ANOVA susceptibility decomposition chi = N_4 (var_within + var_between) and linearized discrete-epoch coupling flow kappa(n) = kappa_* + rho^n (kappa_0 - kappa_*)",
      "SCOPE: proves directly (3A) exact additivity chi_total = chi_within + chi_between, bounded between-replica fraction in [0, 1], and strict pooled inflation chi_within < chi_total whenever var_between > 0; and (3B) exponential two-start attractor contraction to 0 for rho in (0, 1) vs permanent separation |kappa_A - kappa_B| > 0 under Frozen rho = 1. HARD BOUNDARY: statistical ANOVA and linearized contraction law; nonlinear 4D CDT Living L_Align_57 dynamics are audited in EXP-LP-117"
    ],
    title := "PART 3 (MOD 117) — ANOVA SUSCEPTIBILITY DECOMPOSITION & LIVING `CliffordCLR` ATTRACTOR LAW",
    paper := "Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean (Module 117, Part 3)" }

def node_canonical_4d_cdt_continuum_fss_and_living_attractor_bridge : NodeMeta :=
  { decl := ``canonical_4d_cdt_continuum_fss_and_living_attractor_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod116.{canonical_autonomous_shear_melting_fluid_raw_hop_bridge}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired via Module 116 to total-N_4 K_4-shift invariance, 16x 4D Hausdorff scaling, UV continuum vs crossover-floor dichotomy, and Living CliffordCLR two-start attractor contraction",
      "SCOPE: constructively instantiates any Rung-0 SubstrateSpec S (r_4D = 5) across all projected conjuncts proved in the headline. HARD BOUNDARY (eft_interface_bridged): conditional formal interface for Target 3C-2 (EXP-LP-117) — does NOT prove a non-perturbative 4D UV fixed point exists or dynamically select Lambda_obs"
    ],
    title := "PART 4A (MOD 117) — `.rooted` 4D CDT CONTINUUM FSS & LIVING ATTRACTOR BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean (Module 117, Part 4)" }

def node_canonical_4d_cdt_continuum_fss_and_living_attractor_witness : NodeMeta :=
  { decl := ``canonical_4d_cdt_continuum_fss_and_living_attractor_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_4d_cdt_continuum_fss_and_living_attractor_bridge}",
      "MODEL: non-vacuous existence instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel a Rung-0 SubstrateSpec S with vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, cohesive gamma = 1, exact 16x 4D temporal doubling T(16 N_4) = 2 T(N_4), and exact total-N_4 K_4-shift invariance (projected core witness from Part 4A). HARD BOUNDARY (eft_interface_bridged): conditional existence witness only"
    ],
    title := "PART 4B (MOD 117) — NON-VACUOUS 4D CDT CONTINUUM FSS & LIVING ATTRACTOR WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean (Module 117, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw
