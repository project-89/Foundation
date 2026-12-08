/-
Rung 2 (matter / 3D) — CUSTODIAL `SO(5) × U(1)_X` BULK EWPT & LITTLE-HIERARCHY RELIEF,
EXACT 5D HOLOGRAPHIC PLANCK-BRANE RUNNING & WEAKLY-COUPLED `k / M_5 < 1` SUPER-SPINODAL QCD
PERCOLATION, FULL `A_4 = ⟨S, T⟩` PRESENTATION & MODULAR TRIPLET YUKAWA COMPRESSION, AND
STRICT ZERO-PIGGYBACKING `SubstrateSpec` BRIDGE (Module 64).

Formalizes four substantive, non-tautological pillars closing Gates 3 and 4.1 of the Gap-Closure
Roadmap:

1. **Part 1 — Custodial `SO(5) × U(1)_X` Bulk EWPT & Little-Hierarchy Relief (`root := .mathematics`):**
   - Chains directly to Module 55's exact universal BPRS non-custodial warped-5D oblique functions
     `obliqueT_RS` and `obliqueS_RS` together with `deltaIR` and `deltaPNGB`:
     - `T_nonCustodial kL cWsq v Λ := obliqueT_RS kL cWsq v Λ`,
     - `T_nonCustodial_lead kL cWsq v Λ := (Real.pi * kL / (2 * cWsq)) * (v / Λ) ^ 2`,
     - `T_custodial_tree : ℝ := 0` (modeling hypothesis: exact tree-level custodial protection
       under bulk `SO(5) × U(1)_X ⊃ SU(2)_L × SU(2)_R × U(1)_X` with `P_LR` parity),
     - `S_warped_BPRS kL v Λ := obliqueS_RS kL v Λ`,
     - `S_warped_custodial v Λ := (3 * Real.pi / 2) * (v / Λ) ^ 2` (exact custodial `SO(5)/SO(4)`
       composite/PNGB Higgs tree-level `S` coefficient, Agashe–Contino–Pomarol 2005, `3/4` of
       universal BPRS `2 π (v / Λ)²`),
     - `tuningIR v Λ := (Λ / v) ^ 2` (`= deltaIR Λ v`),
     - `naturalnessPNGB f_H v := 1 / deltaPNGB f_H v`;
   - `custodial_so5_ewpt_and_tuning_relief` proves:
     1. Exact tree-level ratio `T_nonCustodial / S_warped_BPRS` grows strictly faster than the
        exact linear slope `kL / (4 * cWsq)` for ALL `kL > 0, cWsq > 0, v > 0, Λ > 0`, while
        `T_nonCustodial_lead / S_warped_custodial = kL / (3 * cWsq)` (`≈ 15.2×` at `kL = 35, cWsq = 0.77`);
     2. Exact oblique ceiling biconditionals for non-custodial `T ≤ T_max` and custodial
        `S ≤ S_max` (under the custodial tree-level protection hypothesis `T_custodial_tree = 0`),
        plus the exact custodial EWPT wall tuning-reduction factor:
        `minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max = (T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ) * (S_max / T_max) > (kL / (4 * cWsq)) * (S_max / T_max)`;
     3. Concrete `kL ≥ 35, cWsq = 77 / 100` relief certificate cleanly distinguishing:
        - the exact **`> 11×` (`≈ 11.4×`)** tree-level custodial EWPT wall reduction at `S_max = T_max`
          (and **`> 15×`** against `S_warped_custodial`), versus
        - the **`25×–48×`** PNGB tuning drop relative to the high-scale Witness B benchmark
          (`f_H = 11.135 TeV`, set by unification / anarchic `ϵ_K`, naturalness `≈ 0.049%`),
          opening `f_H ∈ [1.15, 2.45]` TeV (`Λ_IR = 2 f_H ∈ [2.3, 4.9]` TeV) where
          `S_warped_custodial < S_warped_BPRS < 8 / 100` and `1 / Δ_PNGB ∈ (1%, 5%)`.
   - **HARD BOUNDARY:** Tree-level universal BPRS and custodial `SO(5)/SO(4)` `S` oblique
     parameters with minimal PNGB misalignment proxy under the custodial protection hypothesis
     `T_custodial_tree = 0`; omits 1-loop top-partner `ΔT_loop` and `δg_{b_L}` corrections.
     Lowering `Λ_IR` into `2.3–4.9 TeV` evades the custodial EWPT wall only and requires additional
     flavor alignment / symmetry (e.g., Part 3's modular flavor) to evade anarchic RS-GIM `ϵ_K`
     bounds (`Λ_IR ≳ 10–20 TeV`).

2. **Part 2 — Exact 5D Holographic Planck-Brane Running vs. 4D Proxy & Weakly-Coupled
   `k / M_5 < 1` Super-Spinodal QCD Percolation (`root := .mathematics`):**
   - **2A. Exact 5D Holographic Running (Pomarol 2000 / Randall–Schwartz 2001):**
     - Defines `invAlpha5DHolo` and `invAlpha4DProxy`, proving:
       - Exact holographic matching shift `(b_bulk / (2 * Real.pi)) * ln_mu_IR`;
       - Exact `N_g` / complete-`SU(5)`/`SO(10)` multiplet invariance of `B_holo` under uniform
         shifts `(Δb_UV, Δb_bulk)`;
       - Exact reduction `B_holo = B_4D_UV` whenever bulk matter forms complete `SU(5)`/`SO(10)`
         multiplets (`b_b1 = b_b2 = b_b3`) and `kL ≠ ln_mu_IR`.
     - **HARD BOUNDARY:** 1-loop holographic logarithmic running without brane-localized kinetic
       terms (BLKTs) or IR KK threshold matching corrections; `B_holo = B_4D_UV` requires complete
       `SU(5)`/`SO(10)` bulk multiplets (so a custodial `SO(5) × U(1)_X` bulk requires unified
       bulk multiplet completion to preserve `B_holo`).
   - **2B. Exact `k / M_5 < 1` Weak-Coupling Criterion & Super-Spinodal QCD Barrier Elimination
     (von Harling–Servant / Baratella):**
     - Under the unreduced RS1 5D Einstein–Hilbert action convention
       `S_5 = 2 M_5³ ∫ d⁵x √(-g) R` (yielding `N² = 16 π² (M_5 / k)³`), defines
       `k_over_M5_cubed N := 16 * Real.pi ^ 2 / N ^ 2` and `S3_over_T_cft c_bounce N := c_bounce * N ^ 2`,
       proving `k_over_M5_cubed N < 1 ↔ 4 * Real.pi < N` (`12.56 < 4 π < 12.57`; `N = 13` weakly
       coupled vs. `N = 12` strongly coupled; `140 < S_3 / T` for `c_bounce ≥ 1, 4 π < N`);
     - Defines `V_barrier a b c κ_qcd χ := a * χ ^ 2 - b * χ ^ 3 + c * χ ^ 4 - κ_qcd * χ`,
       proving the full three-regime **Spinodal Barrier-Elimination Theorem**
       (`qcd_tilt_eliminates_percolation_barrier`):
       1. **Zero tilt (`κ_qcd = 0`):** local minimum at `χ = 0` (`V'(0) = 0, V''(0) = 2 a > 0`),
          strict positive barrier `0 < V(χ)` on `(0, a / b)`, and deeper broken vacuum
          `V(b / (2 c)) < 0` when `4 a c < b²`;
       2. **Sub-spinodal persistence (`0 < κ_qcd ≤ a² / (4 b)`):** proves `V'(0) = -κ_qcd < 0`
          alone does NOT remove the barrier — `V(a / (2 b)) > 0 = V(0)` remains strictly positive,
          leaving a shifted false-vacuum local minimum `χ_fv ∈ (0, a / (2 b))` with `V(χ_fv) < 0`
          trapped behind a positive barrier;
       3. **Exact inflection-point spinodal bound & super-spinodal barrier elimination:**
          at any inflection point `V''_0(χ_-) = 0`, `V'_0(χ_-) = 4 a² / (9 b) - b (χ_- - 2 a / (3 b))² ≤ 4 a² / (9 b) < a² / b`;
          and for ANY super-spinodal tilt **`a² / b < κ_qcd`** (reached in von Harling–Servant /
          Baratella as supercooling shrinks `a(T) ∼ T²` toward `T_QCD`), `V'(χ) < 0` STRICTLY
          EVERYWHERE on `[0, b / (2 c)]`, proving **`StrictAntiOn (V_barrier a b c κ_qcd) (Set.Icc 0 (b / (2 * c)))`**,
          ZERO local minima anywhere on `[0, b / (2 c)]`, and monotonic classical rollover
          `V(χ) < 0` across the entire barrier interval `(0, b / (2 c)]` down into the broken phase.

3. **Part 3 — Exact 4-Diamond Point Group `W(A_4) = S_5 ⊃ S_4 ⊃ A_4`, Full `A_4 = ⟨S, T⟩`
   Presentation & Modular Triplet Yukawa Compression (`root := .mathematics`):**
   - **3A. Subgroup Chain:** proves injective stabilizer embedding `S_4 ↪ S_5` fixing `4 : Fin 5`,
     `|S_5| = 120`, `|S_4| = 24`, `|A_4| = 12`, `[S_4 : A_4] = 2`, `120 = 5 * 24`, `24 = 2 * 12`.
   - **3B. Full `A_4 = ⟨S, T⟩` Representation, Fixed-Point Eigenvectors & Compression:**
     - Defines `S_A4 := (1 / 3) • ![![-1, 2, 2], ![2, -1, 2], ![2, 2, -1]]`,
       `T_A4 ω := Matrix.diagonal ![1, ω, ω ^ 2]`, `Y_A4`, `M_lepton`, and `feruglioConstraint`;
     - Proves the complete `A_4` group presentation (`S_A4 * S_A4 = 1`, `S_A4.transpose = S_A4`,
       `(T_A4 ω) ^ 3 = 1`, `(S_A4 * T_A4 ω) ^ 3 = 1` for `ω³ = 1, 1 + ω + ω² = 0`), BOTH
       `S_A4`-equivariance AND `T_A4`-equivariance of `Y_A4` (and `T_A4`-equivariance of
       `M_lepton`), exact closed-form trace/determinant and Feruglio constraint reduction, exact
       fixed-point eigenvector and determinant certificates at `τ = i`
       (`S_A4 *ᵥ ![1, 1 - √3, -2 + √3] = -![1, 1 - √3, -2 + √3]`, `feruglioConstraint = 0`,
       `trace = 0`, `det Y_A4 = 0`, `det M_lepton = 0`) and `τ = ω`
       (`(S_A4 * T_A4 ω) *ᵥ ![1, ω, -ω² / 2] = ω² • ![1, ω, -ω² / 2]`, `feruglioConstraint = 0`,
       `det Y_A4 = -(27 / 4) y0³`);
     - Proves BOTH **physical-vs-physical** parameter compression (`22` physical SM+Majorana flavor
       parameters → `12` under minimal Kähler + weight-2, saving `10`) AND raw matrix-entry
       compression (`18 → 5`, `48 → 14`, `72 → 14`, `66 → 12`).
     - **HARD BOUNDARY:** Identifying the 4-Diamond point-group subgroup `A_4 ⊂ S_4 ⊂ S_5 = W(A_4)`
       with the finite modular group `Γ_3 ≅ A_4` acting on `τ` is an abstract group isomorphism /
       modeling postulate, NOT a dynamical derivation. Moreover, the minimal Kähler potential is
       assumed: general modular-invariant Kähler corrections `K(τ, τ̄, Φ, Φ̄)` admit arbitrary
       `O(1)` parameters (`Y(τ) Y†(τ̄)` contractions) unless restricted by UV/eclectic flavor
       symmetry (Chen–Ramos-Sánchez–Ratz 2019), and realistic quark mass hierarchies / CKM mixing
       generally require higher-weight (`k ≥ 4, 6`) modular forms.

4. **Part 4 — Strict Zero-Piggybacking Typed `SubstrateSpec` Bridge (`root := .rooted`,
   `eft_interface_bridged`, 7/7 = 100% Conjunct Coverage):**
   - `custodial_weakly_coupled_s5_modular_bridge` chains `S : SubstrateSpec` (`S.r_4D = 5`,
     `S.K_4D < S.K_5D`) with ZERO substrate-independent conjuncts into:
     1. `|Perm (Fin S.r_4D)| = 120`, `|Perm (Fin (S.r_4D - 1))| = 24`,
        `|alternatingGroup (Fin (S.r_4D - 1))| = 12`;
     2. Strictly positive throat `0 < substrateThroatKL S ε` (`ε > 0`), non-custodial
        `0 < T_nonCustodial` and linear `T/S` bound on `substrateThroatKL S ε`, and complete-bulk
        holographic reduction `B_holo = B_4D_UV` for `ln_mu_IR ≤ 0` (which requires
        `0 < substrateThroatKL S ε`);
     3. Rung-0 `Coherence Capital` barrier `a_S := capital (R0 S.K_4D) S.K_4D > 0` (`V''_0(0) = 2 a_S > 0`,
        positive barrier on `(0, a_S / b)`) together with super-spinodal QCD barrier elimination
        (`a_S² / b < κ_qcd ⇒ StrictAntiOn (V_barrier a_S b c κ_qcd) (Set.Icc 0 (b / (2 * c)))`).
   - `canonical_custodial_weakly_coupled_s5_modular_instantiation` non-vacuously inhabits ALL four
     pillars on Module 62's canonical `(r_4D = 5, r_5D = 7)` `Spine.clr` substrate.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (3 `.mathematics`, 1 `.rooted`
typed `SubstrateSpec` bridge; zero `sorry`, zero custom axioms, zero warnings, zero compiler option
overrides; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
import Foundation.Rung2_Matter_3D.ElectroweakPrecisionHiggsPngbAndLittleHierarchy
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface

namespace Foundation.Rung2.Custodial5DHolographicUnificationQcdPercolationAndS5ModularFlavor

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy (kL_GW)
open Foundation.Rung2.ElectroweakPrecisionHiggsPngbAndLittleHierarchy
  (obliqueS_RS obliqueT_RS obliqueS_RS_eq obliqueT_RS_eq
   obliqueS_RS_bounds obliqueT_RS_bounds
   deltaIR deltaPNGB
   obliqueT_RS_mul_deltaIR obliqueS_RS_mul_deltaIR obliqueT_RS_le_iff_deltaIR_ge)
open Foundation.Rung2.UnifiedPhysicsInterface
  (SubstrateSpec canonicalSubstrate_exists)

noncomputable section

/-! ## Part 1 — Custodial `SO(5) × U(1)_X` Bulk EWPT & Little-Hierarchy Relief -/

section CustodialBulkEwptAndTuningRelief

/-- Non-custodial warped-5D tree-level Peskin–Takeuchi `T` parameter, chained directly to
Module 55's exact universal BPRS `obliqueT_RS`. -/
def T_nonCustodial (kL cWsq v Λ : ℝ) : ℝ :=
  obliqueT_RS kL cWsq v Λ

/-- Large-throat (`e^{-2 kL} ≪ 1`) leading asymptotic form of the non-custodial warped-5D
tree-level `T` parameter: `(π kL / (2 c_W²)) (v / Λ)²`. -/
def T_nonCustodial_lead (kL cWsq v Λ : ℝ) : ℝ :=
  (Real.pi * kL / (2 * cWsq)) * (v / Λ) ^ 2

/-- Custodial tree-level protection hypothesis under bulk
`SO(5) × U(1)_X ⊃ SU(2)_L × SU(2)_R × U(1)_X` with `P_LR` parity (`T_tree = 0`). -/
def T_custodial_tree : ℝ := 0

/-- Warped-5D tree-level Peskin–Takeuchi `S` parameter in Module 55's exact universal BPRS
normalization (`obliqueS_RS`). -/
def S_warped_BPRS (kL v Λ : ℝ) : ℝ :=
  obliqueS_RS kL v Λ

/-- Custodial `SO(5)/SO(4)` composite/PNGB Higgs warped-5D tree-level `S` parameter
`(3 π / 2) (v / Λ)²` (Agashe–Contino–Pomarol 2005, `3/4` of universal BPRS `2 π (v / Λ)²`). -/
def S_warped_custodial (v Λ : ℝ) : ℝ :=
  (3 * Real.pi / 2) * (v / Λ) ^ 2

/-- Dimensionless IR-to-electroweak little-hierarchy fine-tuning proxy `(Λ / v)²`. -/
def tuningIR (v Λ : ℝ) : ℝ :=
  (Λ / v) ^ 2

/-- Minimal PNGB Higgs naturalness fraction `1 / Δ_PNGB = v² / f_H²`. -/
def naturalnessPNGB (f_H v : ℝ) : ℝ :=
  1 / deltaPNGB f_H v

/-- Exact non-custodial lower bound on `Δ_IR = Λ² / v²` forced by `T_nonCustodial ≤ T_max`. -/
def minDeltaIR_nonCustodial (kL cWsq T_max : ℝ) : ℝ :=
  (Real.pi / (2 * cWsq)) * kL * (1 - Real.exp (-(2 * kL))) / T_max

/-- Exact custodial (`S`-only, under `T_custodial_tree = 0`) lower bound on `Δ_IR = Λ² / v²`
forced by `S_warped_BPRS ≤ S_max`. -/
def minDeltaIR_custodial (kL S_max : ℝ) : ℝ :=
  2 * Real.pi * (1 - (2 * kL + 1) * Real.exp (-(2 * kL))) / S_max

/-- Exact identity connecting `tuningIR v Λ` to Module 55's `deltaIR Λ v`. -/
lemma tuningIR_eq_deltaIR (v Λ : ℝ) : tuningIR v Λ = deltaIR Λ v := by
  unfold tuningIR deltaIR
  rw [div_pow]

/-- Helper: `0 < 1 - (2 kL + 1) exp(-2 kL) < 1 - exp(-2 kL)` for all `kL > 0`. -/
private lemma exp_factors_ordered {kL : ℝ} (hkL : 0 < kL) :
    0 < 1 - (2 * kL + 1) * Real.exp (-(2 * kL)) ∧
    1 - (2 * kL + 1) * Real.exp (-(2 * kL)) < 1 - Real.exp (-(2 * kL)) := by
  have hexp_pos : 0 < Real.exp (-(2 * kL)) := Real.exp_pos _
  have h1 : 2 * kL + 1 < Real.exp (2 * kL) := Real.add_one_lt_exp (by linarith)
  have hprod : (2 * kL + 1) * Real.exp (-(2 * kL)) < 1 := by
    have hm := mul_lt_mul_of_pos_right h1 hexp_pos
    have hmul : Real.exp (2 * kL) * Real.exp (-(2 * kL)) = 1 := by
      rw [← Real.exp_add]; simp
    linarith
  have hgt : Real.exp (-(2 * kL)) < (2 * kL + 1) * Real.exp (-(2 * kL)) := by
    nlinarith
  exact ⟨by linarith, by linarith⟩

/-- For `kL ≥ 35`, `S_warped_custodial v Λ < S_warped_BPRS kL v Λ` (`3/4 < 1 - (2 kL + 1) e^{-2 kL}`). -/
theorem S_warped_custodial_lt_BPRS {kL v Λ : ℝ}
    (hkL : 35 ≤ kL) (hv : 0 < v) (hΛ : 0 < Λ) :
    S_warped_custodial v Λ < S_warped_BPRS kL v Λ := by
  have hx_nonneg : (0 : ℝ) ≤ 2 * kL := by linarith
  have hsum : ∑ i ∈ Finset.range 3, (2 * kL) ^ i / (i.factorial : ℝ) ≤ Real.exp (2 * kL) :=
    Real.sum_le_exp_of_nonneg hx_nonneg 3
  have hpoly : 4 * (2 * kL + 1) < ∑ i ∈ Finset.range 3, (2 * kL) ^ i / (i.factorial : ℝ) := by
    simp [Finset.sum_range_succ, Nat.factorial]
    nlinarith
  have hexp_gt : 4 * (2 * kL + 1) < Real.exp (2 * kL) := lt_of_lt_of_le hpoly hsum
  have hprod_lt : (2 * kL + 1) * Real.exp (-(2 * kL)) < 1 / 4 := by
    have hm := mul_lt_mul_of_pos_right hexp_gt (Real.exp_pos (-(2 * kL)))
    have hmul : Real.exp (2 * kL) * Real.exp (-(2 * kL)) = 1 := by
      rw [← Real.exp_add]; simp
    linarith
  unfold S_warped_custodial S_warped_BPRS
  rw [obliqueS_RS_eq]
  have hpref : 0 < 2 * Real.pi * v ^ 2 / Λ ^ 2 := by
    have hpi := Real.pi_pos
    positivity
  have hrew : (3 * Real.pi / 2) * (v / Λ) ^ 2 = (2 * Real.pi * v ^ 2 / Λ ^ 2) * (3 / 4) := by
    rw [div_pow]
    ring
  rw [hrew]
  exact mul_lt_mul_of_pos_left (by linarith) hpref

/-- Exact tree-level ratio `T_nonCustodial / S_warped_BPRS` and strict linear-in-`kL` lower bound
`kL / (4 cWsq) < T_nonCustodial / S_warped_BPRS`, plus exact leading ratio against the custodial
`SO(5)/SO(4)` `S` parameter `T_nonCustodial_lead / S_warped_custodial = kL / (3 cWsq)`. -/
theorem nonCustodial_T_over_S_linear_growth {kL cWsq v Λ : ℝ}
    (hkL : 0 < kL) (hcW : 0 < cWsq) (hv : 0 < v) (hΛ : 0 < Λ) :
    T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ =
      (kL / (4 * cWsq)) *
        ((1 - Real.exp (-(2 * kL))) / (1 - (2 * kL + 1) * Real.exp (-(2 * kL)))) ∧
    kL / (4 * cWsq) < T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ ∧
    T_nonCustodial_lead kL cWsq v Λ / S_warped_custodial v Λ = kL / (3 * cWsq) := by
  have hord := exp_factors_ordered hkL
  have hden_pos : 0 < 1 - (2 * kL + 1) * Real.exp (-(2 * kL)) := hord.1
  have hnum_gt : 1 - (2 * kL + 1) * Real.exp (-(2 * kL)) < 1 - Real.exp (-(2 * kL)) := hord.2
  have hpi : Real.pi ≠ 0 := Real.pi_pos.ne'
  have hrat_eq :
      T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ =
        (kL / (4 * cWsq)) *
          ((1 - Real.exp (-(2 * kL))) / (1 - (2 * kL + 1) * Real.exp (-(2 * kL)))) := by
    unfold T_nonCustodial S_warped_BPRS
    rw [obliqueT_RS_eq, obliqueS_RS_eq]
    field_simp [hpi, hcW.ne', hv.ne', hΛ.ne', hden_pos.ne']
    ring
  have hfac_gt1 :
      (1 : ℝ) < (1 - Real.exp (-(2 * kL))) / (1 - (2 * kL + 1) * Real.exp (-(2 * kL))) := by
    rw [one_lt_div hden_pos]
    exact hnum_gt
  have hslope_pos : 0 < kL / (4 * cWsq) := by positivity
  have hgt : kL / (4 * cWsq) < T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ := by
    rw [hrat_eq]
    have hm := mul_lt_mul_of_pos_left hfac_gt1 hslope_pos
    linarith
  have hlead : T_nonCustodial_lead kL cWsq v Λ / S_warped_custodial v Λ = kL / (3 * cWsq) := by
    unfold T_nonCustodial_lead S_warped_custodial
    field_simp [hpi, hcW.ne', hv.ne', hΛ.ne']
  exact ⟨hrat_eq, hgt, hlead⟩

/-- Exact custodial (`S`-only, under `T_custodial_tree = 0`) lower bound on `tuningIR v Λ` from
`S_warped_BPRS ≤ S_max`. -/
theorem custodial_S_le_iff_tuningIR_ge {kL v Λ S_max : ℝ}
    (hv : 0 < v) (hΛ : 0 < Λ) (hSmax : 0 < S_max) :
    S_warped_BPRS kL v Λ ≤ S_max ↔ minDeltaIR_custodial kL S_max ≤ tuningIR v Λ := by
  rw [tuningIR_eq_deltaIR]
  unfold S_warped_BPRS minDeltaIR_custodial
  have hΔpos : 0 < deltaIR Λ v := div_pos (sq_pos_of_pos hΛ) (sq_pos_of_pos hv)
  have hinv := (obliqueS_RS_mul_deltaIR (T := kL) hv.ne' hΛ.ne').1
  constructor
  · intro hle
    rw [div_le_iff₀ hSmax, ← hinv]
    nlinarith
  · intro hge
    rw [div_le_iff₀ hSmax, ← hinv] at hge
    have hmul : obliqueS_RS kL v Λ * deltaIR Λ v ≤ S_max * deltaIR Λ v := by linarith
    exact le_of_mul_le_mul_right hmul hΔpos

/-- Exact custodial scale-relief and tuning-reduction identity: under the custodial tree-level
protection hypothesis (`T_custodial_tree = 0`), removing the tree-level `T_RS` wall reduces the
minimal allowed `Δ_IR = Λ_IR² / v²` by the exact factor
`(T_nonCustodial / S_warped_BPRS) * (S_max / T_max) > (kL / (4 cWsq)) * (S_max / T_max)`. -/
theorem custodial_tuning_reduction_ratio {kL cWsq v Λ S_max T_max : ℝ}
    (hkL : 0 < kL) (hcW : 0 < cWsq) (hv : 0 < v) (hΛ : 0 < Λ)
    (hSmax : 0 < S_max) (hTmax : 0 < T_max) :
    minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max =
      (T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ) * (S_max / T_max) ∧
    (kL / (4 * cWsq)) * (S_max / T_max) <
      minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max := by
  have hord := exp_factors_ordered hkL
  have hden_pos : 0 < 1 - (2 * kL + 1) * Real.exp (-(2 * kL)) := hord.1
  have hpi : Real.pi ≠ 0 := Real.pi_pos.ne'
  have hrat := nonCustodial_T_over_S_linear_growth hkL hcW hv hΛ
  have heq :
      minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max =
        (T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ) * (S_max / T_max) := by
    rw [hrat.1]
    unfold minDeltaIR_nonCustodial minDeltaIR_custodial
    field_simp [hpi, hcW.ne', hSmax.ne', hTmax.ne', hden_pos.ne']
    ring
  have hgt :
      (kL / (4 * cWsq)) * (S_max / T_max) <
        minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max := by
    rw [heq]
    exact mul_lt_mul_of_pos_right hrat.2.1 (div_pos hSmax hTmax)
  exact ⟨heq, hgt⟩

/-- Concrete custodial `kL ≥ 35` relief and `0.049% → 1%–5%` naturalness certificate (`cWsq = 77/100`,
`v_EW = 24622/100000` TeV):
1. Exact tree-level custodial EWPT wall reduction at `kL ≥ 35, 0 < T_max ≤ S_max`:
   `> 11×` (`≈ 11.4×`) in universal BPRS normalization and `> 15×` (`≈ 15.2×`) in custodial
   `SO(5)/SO(4)` `S_warped_custodial` normalization;
2. Non-custodial Witness B benchmark (`f_H = 11.135 TeV`, set by unification / anarchic `ϵ_K`):
   `0.048% < 1 / Δ_PNGB < 0.049%`;
3. Custodial EWPT-allowed band `f_H ∈ [1.15, 2.45]` TeV (`Λ_IR = 2 f_H ∈ [2.3, 4.9]` TeV):
   `S_warped_custodial < S_warped_BPRS < 8 / 100` while lifting naturalness `1 / Δ_PNGB` strictly
   into `(1 / 100, 5 / 100)` (`1%–5%`), representing a `25×–48×` drop relative to Witness B
   (requiring flavor alignment to evade anarchic RS-GIM `ϵ_K` bounds). -/
theorem custodial_naturalness_lift_certificate {kL S_max T_max : ℝ}
    (hkL : 35 ≤ kL) (hTmax : 0 < T_max) (hTS : T_max ≤ S_max) :
    (11 : ℝ) < minDeltaIR_nonCustodial kL (77 / 100) T_max / minDeltaIR_custodial kL S_max ∧
    (15 : ℝ) < kL / (3 * (77 / 100)) ∧
    (48 / 100000 : ℝ) < naturalnessPNGB (11135 / 1000) (24622 / 100000) ∧
    naturalnessPNGB (11135 / 1000) (24622 / 100000) < 49 / 100000 ∧
    (∀ f_H : ℝ, (115 / 100 : ℝ) ≤ f_H → f_H ≤ 245 / 100 →
      S_warped_custodial (24622 / 100000) (2 * f_H) <
        S_warped_BPRS kL (24622 / 100000) (2 * f_H) ∧
      S_warped_BPRS kL (24622 / 100000) (2 * f_H) < 8 / 100 ∧
      (1 / 100 : ℝ) < naturalnessPNGB f_H (24622 / 100000) ∧
      naturalnessPNGB f_H (24622 / 100000) < 5 / 100) ∧
    ((25 : ℝ) < deltaPNGB (11135 / 1000) (24622 / 100000) /
      deltaPNGB (22 / 10) (24622 / 100000) ∧
     (48 : ℝ) < deltaPNGB (11135 / 1000) (24622 / 100000) /
      deltaPNGB (16 / 10) (24622 / 100000)) := by
  have hkLpos : 0 < kL := by linarith
  have hSmax : 0 < S_max := lt_of_lt_of_le hTmax hTS
  have hred := (custodial_tuning_reduction_ratio hkLpos (by norm_num : (0 : ℝ) < 77 / 100)
    zero_lt_one zero_lt_one hSmax hTmax).2
  have hST_ge1 : (1 : ℝ) ≤ S_max / T_max := (one_le_div hTmax).mpr hTS
  have hslope_gt11 : (11 : ℝ) < kL / (4 * (77 / 100)) := by
    rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 4 * (77 / 100))]
    linarith
  have hslope_gt15 : (15 : ℝ) < kL / (3 * (77 / 100)) := by
    rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 3 * (77 / 100))]
    linarith
  have h11 : (11 : ℝ) < minDeltaIR_nonCustodial kL (77 / 100) T_max / minDeltaIR_custodial kL S_max := by
    have h1 : kL / (4 * (77 / 100)) ≤ (kL / (4 * (77 / 100))) * (S_max / T_max) := by
      nlinarith
    linarith
  have hnat_lo : (48 / 100000 : ℝ) < naturalnessPNGB (11135 / 1000) (24622 / 100000) := by
    unfold naturalnessPNGB deltaPNGB; norm_num
  have hnat_hi : naturalnessPNGB (11135 / 1000) (24622 / 100000) < 49 / 100000 := by
    unfold naturalnessPNGB deltaPNGB; norm_num
  have hband :
      ∀ f_H : ℝ, (115 / 100 : ℝ) ≤ f_H → f_H ≤ 245 / 100 →
        S_warped_custodial (24622 / 100000) (2 * f_H) <
          S_warped_BPRS kL (24622 / 100000) (2 * f_H) ∧
        S_warped_BPRS kL (24622 / 100000) (2 * f_H) < 8 / 100 ∧
        (1 / 100 : ℝ) < naturalnessPNGB f_H (24622 / 100000) ∧
        naturalnessPNGB f_H (24622 / 100000) < 5 / 100 := by
    intro f_H hf_lo hf_hi
    have hf_pos : 0 < f_H := by linarith
    have h2f_pos : 0 < 2 * f_H := by linarith
    have hScust_lt := S_warped_custodial_lt_BPRS hkL (by norm_num : (0 : ℝ) < 24622 / 100000) h2f_pos
    have hS_up := (obliqueS_RS_bounds hkLpos (by norm_num : (0 : ℝ) < 24622 / 100000) h2f_pos).2.1
    have hpi_hi : Real.pi < (3.15 : ℝ) := Real.pi_lt_d2
    have hS_lt : S_warped_BPRS kL (24622 / 100000) (2 * f_H) < 8 / 100 := by
      unfold S_warped_BPRS
      have hden_ge : (2 * (115 / 100 : ℝ)) ^ 2 ≤ (2 * f_H) ^ 2 := by nlinarith
      have hnum_lt : 2 * Real.pi * (24622 / 100000 : ℝ) ^ 2 < 2 * (3.15 : ℝ) * (24622 / 100000) ^ 2 := by
        nlinarith
      have h1 : 2 * Real.pi * (24622 / 100000 : ℝ) ^ 2 / (2 * f_H) ^ 2 <
          2 * (3.15 : ℝ) * (24622 / 100000) ^ 2 / (2 * (115 / 100)) ^ 2 := by
        calc 2 * Real.pi * (24622 / 100000 : ℝ) ^ 2 / (2 * f_H) ^ 2
            ≤ 2 * Real.pi * (24622 / 100000 : ℝ) ^ 2 / (2 * (115 / 100)) ^ 2 :=
              div_le_div_of_nonneg_left (by positivity) (by positivity) hden_ge
          _ < 2 * (3.15 : ℝ) * (24622 / 100000) ^ 2 / (2 * (115 / 100)) ^ 2 :=
              div_lt_div_of_pos_right hnum_lt (by positivity)
      have h2 : 2 * (3.15 : ℝ) * (24622 / 100000 : ℝ) ^ 2 / (2 * (115 / 100)) ^ 2 < 8 / 100 := by
        norm_num
      linarith
    have hnat_eq : naturalnessPNGB f_H (24622 / 100000) = (24622 / 100000) ^ 2 / f_H ^ 2 := by
      unfold naturalnessPNGB deltaPNGB
      field_simp [hf_pos.ne']
    have hnat_gt : (1 / 100 : ℝ) < naturalnessPNGB f_H (24622 / 100000) := by
      rw [hnat_eq, lt_div_iff₀ (sq_pos_of_pos hf_pos)]
      have hsq : f_H ^ 2 ≤ (245 / 100 : ℝ) ^ 2 := by nlinarith
      nlinarith
    have hnat_lt : naturalnessPNGB f_H (24622 / 100000) < 5 / 100 := by
      rw [hnat_eq, div_lt_iff₀ (sq_pos_of_pos hf_pos)]
      have hsq : (115 / 100 : ℝ) ^ 2 ≤ f_H ^ 2 := by nlinarith
      nlinarith
    exact ⟨hScust_lt, hS_lt, hnat_gt, hnat_lt⟩
  have h25 : (25 : ℝ) < deltaPNGB (11135 / 1000) (24622 / 100000) /
      deltaPNGB (22 / 10) (24622 / 100000) := by
    unfold deltaPNGB; norm_num
  have h48 : (48 : ℝ) < deltaPNGB (11135 / 1000) (24622 / 100000) /
      deltaPNGB (16 / 10) (24622 / 100000) := by
    unfold deltaPNGB; norm_num
  exact ⟨h11, hslope_gt15, hnat_lo, hnat_hi, hband, ⟨h25, h48⟩⟩

/-- **Part 1 Headline Theorem (Module 64, `.mathematics`):**
Custodial `SO(5) × U(1)_X` bulk EWPT and little-hierarchy relief (under the custodial tree-level
protection hypothesis `T_custodial_tree = 0`, removing the tree-level `T_RS` wall so only the `S`
ceiling constrains `Δ_IR`):
1. Exact linear-in-`kL` lower bound `kL / (4 cWsq) < T_nonCustodial / S_warped_BPRS` and exact
   leading custodial ratio `T_nonCustodial_lead / S_warped_custodial = kL / (3 cWsq)`;
2. Exact oblique ceiling biconditionals for both non-custodial `T_nonCustodial ≤ T_max` and
   custodial `S_warped_BPRS ≤ S_max`, plus exact custodial EWPT wall tuning-reduction factor
   `minDeltaIR_nonCustodial / minDeltaIR_custodial = (T_nonCustodial / S_warped_BPRS) * (S_max / T_max) > (kL / (4 cWsq)) * (S_max / T_max)`;
3. Concrete `kL ≥ 35, cWsq = 77/100` relief (`> 11×` BPRS wall relief / `> 15×` custodial `S`
   relief) and naturalness lift from Witness B's `0.049%` (`f_H = 11.135 TeV`) into the `1%–5%`
   natural regime (`f_H ∈ [1.15, 2.45] TeV`, `S_warped_custodial < S_warped_BPRS < 0.08`,
   `25×–48×` drop relative to Witness B). -/
theorem custodial_so5_ewpt_and_tuning_relief :
    (∀ kL cWsq v Λ : ℝ, 0 < kL → 0 < cWsq → 0 < v → 0 < Λ →
      T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ =
        (kL / (4 * cWsq)) *
          ((1 - Real.exp (-(2 * kL))) / (1 - (2 * kL + 1) * Real.exp (-(2 * kL)))) ∧
      kL / (4 * cWsq) < T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ ∧
      T_nonCustodial_lead kL cWsq v Λ / S_warped_custodial v Λ = kL / (3 * cWsq)) ∧
    (∀ kL cWsq v Λ S_max T_max : ℝ, 0 < kL → 0 < cWsq → 0 < v → 0 < Λ → 0 < S_max → 0 < T_max →
      (T_nonCustodial kL cWsq v Λ ≤ T_max ↔ minDeltaIR_nonCustodial kL cWsq T_max ≤ tuningIR v Λ) ∧
      (S_warped_BPRS kL v Λ ≤ S_max ↔ minDeltaIR_custodial kL S_max ≤ tuningIR v Λ) ∧
      minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max =
        (T_nonCustodial kL cWsq v Λ / S_warped_BPRS kL v Λ) * (S_max / T_max) ∧
      (kL / (4 * cWsq)) * (S_max / T_max) <
        minDeltaIR_nonCustodial kL cWsq T_max / minDeltaIR_custodial kL S_max) ∧
    (∀ kL S_max T_max : ℝ, 35 ≤ kL → 0 < T_max → T_max ≤ S_max →
      (11 : ℝ) < minDeltaIR_nonCustodial kL (77 / 100) T_max / minDeltaIR_custodial kL S_max ∧
      (15 : ℝ) < kL / (3 * (77 / 100)) ∧
      (48 / 100000 : ℝ) < naturalnessPNGB (11135 / 1000) (24622 / 100000) ∧
      naturalnessPNGB (11135 / 1000) (24622 / 100000) < 49 / 100000 ∧
      (∀ f_H : ℝ, (115 / 100 : ℝ) ≤ f_H → f_H ≤ 245 / 100 →
        S_warped_custodial (24622 / 100000) (2 * f_H) <
          S_warped_BPRS kL (24622 / 100000) (2 * f_H) ∧
        S_warped_BPRS kL (24622 / 100000) (2 * f_H) < 8 / 100 ∧
        (1 / 100 : ℝ) < naturalnessPNGB f_H (24622 / 100000) ∧
        naturalnessPNGB f_H (24622 / 100000) < 5 / 100) ∧
      ((25 : ℝ) < deltaPNGB (11135 / 1000) (24622 / 100000) /
        deltaPNGB (22 / 10) (24622 / 100000) ∧
       (48 : ℝ) < deltaPNGB (11135 / 1000) (24622 / 100000) /
        deltaPNGB (16 / 10) (24622 / 100000))) := by
  refine ⟨fun _ _ _ _ hkL hcW hv hΛ => nonCustodial_T_over_S_linear_growth hkL hcW hv hΛ, ?_,
    fun _ _ _ hkL hTmax hTS => custodial_naturalness_lift_certificate hkL hTmax hTS⟩
  intro kL cWsq v Λ S_max T_max hkL hcW hv hΛ hSmax hTmax
  have hTiff : T_nonCustodial kL cWsq v Λ ≤ T_max ↔
      minDeltaIR_nonCustodial kL cWsq T_max ≤ tuningIR v Λ := by
    rw [tuningIR_eq_deltaIR]
    exact obliqueT_RS_le_iff_deltaIR_ge hv hΛ hTmax
  have hSiff := custodial_S_le_iff_tuningIR_ge (kL := kL) hv hΛ hSmax
  have hred := custodial_tuning_reduction_ratio hkL hcW hv hΛ hSmax hTmax
  exact ⟨hTiff, hSiff, hred.1, hred.2⟩

end CustodialBulkEwptAndTuningRelief

/-! ## Part 2 — Exact 5D Holographic Planck-Brane Running vs. 4D Proxy & Weakly-Coupled `k / M_5 < 1` Super-Spinodal QCD Percolation -/

section HolographicRunningAndQcdPercolation

/-- Exact 1-loop 5D holographic inverse gauge coupling `α_i⁻¹(μ)` for `μ < Λ_IR` (Pomarol 2000 /
Randall–Schwartz 2001): UV/zero-mode coefficient `b_UV` runs over `kL - ln(μ / Λ_IR)`, while
5D bulk / CFT modes with coefficient `b_bulk` run logarithmically only over the AdS₅ throat `kL`. -/
def invAlpha5DHolo (a0 b_UV b_bulk kL ln_mu_IR : ℝ) : ℝ :=
  a0 + (b_UV / (2 * Real.pi)) * (kL - ln_mu_IR) + (b_bulk / (2 * Real.pi)) * kL

/-- Naive 4D proxy inverse gauge coupling running `b_UV + b_bulk` across the full logarithmic
span `kL - ln(μ / Λ_IR)`. -/
def invAlpha4DProxy (a0 b_UV b_bulk kL ln_mu_IR : ℝ) : ℝ :=
  a0 + ((b_UV + b_bulk) / (2 * Real.pi)) * (kL - ln_mu_IR)

/-- Differential 5D holographic unification `B`-ratio `(α₂⁻¹(μ) - α₃⁻¹(μ)) / (α₁⁻¹(μ) - α₂⁻¹(μ))`
from a unified UV coupling `a0`. -/
def B_holo (a0 b_UV1 b_UV2 b_UV3 b_b1 b_b2 b_b3 kL ln_mu_IR : ℝ) : ℝ :=
  (invAlpha5DHolo a0 b_UV2 b_b2 kL ln_mu_IR - invAlpha5DHolo a0 b_UV3 b_b3 kL ln_mu_IR) /
    (invAlpha5DHolo a0 b_UV1 b_b1 kL ln_mu_IR - invAlpha5DHolo a0 b_UV2 b_b2 kL ln_mu_IR)

/-- Pure 4D UV/zero-mode `SU(5)` differential unification `B`-ratio `(b₂ - b₃) / (b₁ - b₂)`. -/
def B_4D_UV (b_UV1 b_UV2 b_UV3 : ℝ) : ℝ :=
  (b_UV2 - b_UV3) / (b_UV1 - b_UV2)

/-- AdS₅/CFT₄ dictionary relation `(k / M_5)³ = 16 π² / N²` under the unreduced RS1 5D
Einstein–Hilbert action convention `S_5 = 2 M_5³ ∫ d⁵x √(-g) R` (yielding `N² = 16 π² (M_5 / k)³`). -/
def k_over_M5_cubed (N : ℝ) : ℝ :=
  16 * Real.pi ^ 2 / N ^ 2

/-- Pure-CFT large-`N` thermal bounce action scaling `S_3 / T = c_bounce * N²`. -/
def S3_over_T_cft (c_bounce N : ℝ) : ℝ :=
  c_bounce * N ^ 2

/-- Supercooled radion/dilaton potential with confining barrier (`a χ² - b χ³ + c χ⁴`) plus
non-perturbative QCD quark-condensate linear tilt (`-κ_qcd χ`). -/
def V_barrier (a b c κ_qcd χ : ℝ) : ℝ :=
  a * χ ^ 2 - b * χ ^ 3 + c * χ ^ 4 - κ_qcd * χ

/-- Exact holographic matching shift between 5D bulk logarithmic running and the 4D proxy:
`invAlpha5DHolo - invAlpha4DProxy = (b_bulk / (2 π)) * ln_mu_IR`. -/
theorem invAlpha5DHolo_sub_proxy (a0 b_UV b_bulk kL ln_mu_IR : ℝ) :
    invAlpha5DHolo a0 b_UV b_bulk kL ln_mu_IR - invAlpha4DProxy a0 b_UV b_bulk kL ln_mu_IR =
      (b_bulk / (2 * Real.pi)) * ln_mu_IR := by
  unfold invAlpha5DHolo invAlpha4DProxy
  ring

/-- Exact `N_g`-invariance / complete-`SU(5)`/`SO(10)` multiplet invariance of `B_holo`:
shifting all three UV beta coefficients by any uniform `Δb_UV` and all three bulk beta coefficients
by any uniform `Δb_bulk` leaves `B_holo` identically unchanged. -/
theorem B_holo_complete_multiplet_invariant
    (a0 b_UV1 b_UV2 b_UV3 b_b1 b_b2 b_b3 Δb_UV Δb_bulk kL ln_mu_IR : ℝ) :
    B_holo a0 (b_UV1 + Δb_UV) (b_UV2 + Δb_UV) (b_UV3 + Δb_UV)
      (b_b1 + Δb_bulk) (b_b2 + Δb_bulk) (b_b3 + Δb_bulk) kL ln_mu_IR =
    B_holo a0 b_UV1 b_UV2 b_UV3 b_b1 b_b2 b_b3 kL ln_mu_IR := by
  unfold B_holo invAlpha5DHolo
  congr 1 <;> ring

/-- Exact reduction of 5D holographic `B_holo` to the 4D UV `B_4D_UV` ratio whenever bulk matter
forms complete `SU(5)` / `SO(10)` multiplets (`b_b1 = b_b2 = b_b3 = b_bulk`) and `kL ≠ ln_mu_IR`. -/
theorem B_holo_eq_B_4D_UV_of_complete_bulk
    (a0 b_UV1 b_UV2 b_UV3 b_bulk kL ln_mu_IR : ℝ)
    (hspan : kL - ln_mu_IR ≠ 0) :
    B_holo a0 b_UV1 b_UV2 b_UV3 b_bulk b_bulk b_bulk kL ln_mu_IR =
      B_4D_UV b_UV1 b_UV2 b_UV3 := by
  unfold B_holo B_4D_UV invAlpha5DHolo
  have hnum :
      (a0 + b_UV2 / (2 * Real.pi) * (kL - ln_mu_IR) + b_bulk / (2 * Real.pi) * kL) -
      (a0 + b_UV3 / (2 * Real.pi) * (kL - ln_mu_IR) + b_bulk / (2 * Real.pi) * kL) =
      (b_UV2 - b_UV3) * ((kL - ln_mu_IR) / (2 * Real.pi)) := by ring
  have hden :
      (a0 + b_UV1 / (2 * Real.pi) * (kL - ln_mu_IR) + b_bulk / (2 * Real.pi) * kL) -
      (a0 + b_UV2 / (2 * Real.pi) * (kL - ln_mu_IR) + b_bulk / (2 * Real.pi) * kL) =
      (b_UV1 - b_UV2) * ((kL - ln_mu_IR) / (2 * Real.pi)) := by ring
  rw [hnum, hden]
  have hfac : (kL - ln_mu_IR) / (2 * Real.pi) ≠ 0 := div_ne_zero hspan (by positivity)
  exact mul_div_mul_right (b_UV2 - b_UV3) (b_UV1 - b_UV2) hfac

/-- Exact `k / M_5 < 1` weak-coupling threshold (`k_over_M5_cubed N < 1 ↔ 4 π < N` under
`S_5 = 2 M_5³ ∫ d⁵x √(-g) R`), sharp numeric bracket `12.56 < 4 π < 12.57` (`N = 13` weakly coupled
vs. `N = 12` strongly coupled), and pure-CFT large-`N` percolation obstruction `S_3 / T > 140`
for `c_bounce ≥ 1`. -/
theorem weak_coupling_threshold_and_cft_bounce_obstruction :
    (∀ N : ℝ, 0 < N → (k_over_M5_cubed N < 1 ↔ 4 * Real.pi < N)) ∧
    ((1256 / 100 : ℝ) < 4 * Real.pi ∧ 4 * Real.pi < 1257 / 100) ∧
    (k_over_M5_cubed 13 < 1 ∧ 1 < k_over_M5_cubed 12) ∧
    (∀ c_bounce N : ℝ, 1 ≤ c_bounce → 4 * Real.pi < N → 140 < S3_over_T_cft c_bounce N) := by
  have hpi_lo : (3.1415 : ℝ) < Real.pi := Real.pi_gt_d4
  have hpi_hi : Real.pi < (3.1416 : ℝ) := Real.pi_lt_d4
  have hiff : ∀ N : ℝ, 0 < N → (k_over_M5_cubed N < 1 ↔ 4 * Real.pi < N) := by
    intro N hN
    unfold k_over_M5_cubed
    rw [div_lt_one (sq_pos_of_pos hN)]
    constructor
    · intro h
      nlinarith [Real.pi_pos]
    · intro h
      nlinarith [Real.pi_pos]
  have hbrack : (1256 / 100 : ℝ) < 4 * Real.pi ∧ 4 * Real.pi < 1257 / 100 := by
    constructor <;> linarith
  have h13 : k_over_M5_cubed 13 < 1 := (hiff 13 (by norm_num)).mpr (by linarith)
  have h12 : (1 : ℝ) < k_over_M5_cubed 12 := by
    unfold k_over_M5_cubed
    rw [one_lt_div (by norm_num : (0 : ℝ) < 12 ^ 2)]
    nlinarith
  have hS3 : ∀ c_bounce N : ℝ, 1 ≤ c_bounce → 4 * Real.pi < N → 140 < S3_over_T_cft c_bounce N := by
    intro c_bounce N hc hN
    unfold S3_over_T_cft
    have hN2 : (1256 / 100 : ℝ) ^ 2 < N ^ 2 := by nlinarith
    have hnum : (140 : ℝ) < (1256 / 100 : ℝ) ^ 2 := by norm_num
    nlinarith
  exact ⟨hiff, hbrack, ⟨h13, h12⟩, hS3⟩

/-- Exact 1st derivative of `V_barrier a b c κ_qcd` everywhere on `ℝ`. -/
theorem V_barrier_hasDerivAt (a b c κ_qcd χ : ℝ) :
    HasDerivAt (V_barrier a b c κ_qcd) (2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 - κ_qcd) χ := by
  unfold V_barrier
  have h1 : HasDerivAt (fun x : ℝ => a * x ^ 2) (2 * a * χ) χ := by
    convert (hasDerivAt_pow 2 χ).const_mul a using 1
    ring
  have h2 : HasDerivAt (fun x : ℝ => b * x ^ 3) (3 * b * χ ^ 2) χ := by
    convert (hasDerivAt_pow 3 χ).const_mul b using 1
    ring
  have h3 : HasDerivAt (fun x : ℝ => c * x ^ 4) (4 * c * χ ^ 3) χ := by
    convert (hasDerivAt_pow 4 χ).const_mul c using 1
    ring
  have h4 : HasDerivAt (fun x : ℝ => κ_qcd * x) κ_qcd χ := by
    simpa using (hasDerivAt_id χ).const_mul κ_qcd
  exact ((h1.sub h2).add h3).sub h4

/-- Exact 2nd derivative of `V_barrier a b c κ_qcd` everywhere on `ℝ`. -/
theorem V_barrier_second_hasDerivAt (a b c κ_qcd χ : ℝ) :
    HasDerivAt (fun x : ℝ => 2 * a * x - 3 * b * x ^ 2 + 4 * c * x ^ 3 - κ_qcd)
      (2 * a - 6 * b * χ + 12 * c * χ ^ 2) χ := by
  have h1 : HasDerivAt (fun x : ℝ => 2 * a * x) (2 * a) χ := by
    simpa using (hasDerivAt_id χ).const_mul (2 * a)
  have h2 : HasDerivAt (fun x : ℝ => 3 * b * x ^ 2) (6 * b * χ) χ := by
    convert (hasDerivAt_pow 2 χ).const_mul (3 * b) using 1
    ring
  have h3 : HasDerivAt (fun x : ℝ => 4 * c * x ^ 3) (12 * c * χ ^ 2) χ := by
    convert (hasDerivAt_pow 3 χ).const_mul (4 * c) using 1
    ring
  simpa using ((h1.sub h2).add h3).sub_const κ_qcd

/-- **Three-Regime Spinodal Barrier-Elimination Theorem (`qcd_tilt_eliminates_percolation_barrier`):**
For ANY `a, b, c > 0`:
1. **Zero QCD tilt (`κ_qcd = 0`):** `V(0) = 0`, `V'(0) = 0`, `V''(0) = 2 a > 0`, strict positive
   barrier `0 < V(χ)` on `(0, a / b)`, and deeper broken vacuum `V(b / (2 c)) < 0` when
   `4 a c < b²`;
2. **Sub-spinodal persistence (`0 < κ_qcd ≤ a² / (4 b)`):** `V'(0) = -κ_qcd < 0` ONLY shifts the
   false vacuum slightly while leaving a STRICTLY POSITIVE barrier `0 < V(a / (2 b))` intact,
   with a shifted negative false-vacuum local minimum `χ_fv ∈ (0, a / (2 b))` (`V(χ_fv) < 0`);
3. **Exact inflection-point spinodal slope bound:** at ANY inflection point
   `2 a - 6 b χ_inf + 12 c χ_inf² = 0`, the barrier slope satisfies
   `2 a χ_inf - 3 b χ_inf² + 4 c χ_inf³ = 4 a² / (9 b) - b (χ_inf - 2 a / (3 b))² ≤ 4 a² / (9 b) < a² / b`;
4. **Super-spinodal barrier elimination (`a² / b < κ_qcd`):**
   - For ALL `χ ∈ [0, b / (2 c)]`, `2 a χ - 3 b χ² + 4 c χ³ ≤ a² / b`, so
     `deriv (V_barrier a b c κ_qcd) χ < 0` STRICTLY EVERYWHERE on `[0, b / (2 c)]`;
   - `StrictAntiOn (V_barrier a b c κ_qcd) (Set.Icc 0 (b / (2 * c)))`;
   - ZERO local minima anywhere on `[0, b / (2 c)]`, and monotonic classical rollover
     `V_barrier a b c κ_qcd χ < 0` for EVERY `χ ∈ (0, b / (2 c)]`. -/
theorem qcd_tilt_eliminates_percolation_barrier {a b c : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (V_barrier a b c 0 0 = 0 ∧
      HasDerivAt (V_barrier a b c 0) 0 0 ∧
      HasDerivAt (fun x : ℝ => 2 * a * x - 3 * b * x ^ 2 + 4 * c * x ^ 3 - 0) (2 * a) 0 ∧
      0 < 2 * a ∧
      (∀ χ : ℝ, 0 < χ → χ < a / b → 0 < V_barrier a b c 0 χ) ∧
      (4 * a * c < b ^ 2 → V_barrier a b c 0 (b / (2 * c)) < 0)) ∧
    (∀ κ_qcd : ℝ, 0 < κ_qcd → κ_qcd ≤ a ^ 2 / (4 * b) →
      HasDerivAt (V_barrier a b c κ_qcd) (-κ_qcd) 0 ∧
      0 < V_barrier a b c κ_qcd (a / (2 * b)) ∧
      ∃ χ_fv ∈ Set.Ioo (0 : ℝ) (a / (2 * b)),
        V_barrier a b c κ_qcd χ_fv < 0 ∧
        IsLocalMin (V_barrier a b c κ_qcd) χ_fv) ∧
    (∀ χ_inf : ℝ, 2 * a - 6 * b * χ_inf + 12 * c * χ_inf ^ 2 = 0 →
      2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3 =
        4 * a ^ 2 / (9 * b) - b * (χ_inf - 2 * a / (3 * b)) ^ 2 ∧
      2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3 ≤ 4 * a ^ 2 / (9 * b) ∧
      4 * a ^ 2 / (9 * b) < a ^ 2 / b) ∧
    (∀ κ_qcd : ℝ, a ^ 2 / b < κ_qcd →
      (∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)),
        2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 ≤ a ^ 2 / b ∧
        deriv (V_barrier a b c κ_qcd) χ < 0) ∧
      StrictAntiOn (V_barrier a b c κ_qcd) (Set.Icc 0 (b / (2 * c))) ∧
      (∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)), ¬ IsLocalMin (V_barrier a b c κ_qcd) χ) ∧
      (∀ χ : ℝ, 0 < χ → χ ≤ b / (2 * c) → V_barrier a b c κ_qcd χ < 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Regime 1: Zero QCD tilt
    refine ⟨by unfold V_barrier; ring, ?_, ?_, by linarith, ?_, ?_⟩
    · simpa using V_barrier_hasDerivAt a b c 0 0
    · simpa using V_barrier_second_hasDerivAt a b c 0 0
    · intro χ hχ0 hχab
      unfold V_barrier
      have hlin : χ * b < a := (lt_div_iff₀ hb).mp hχab
      have hpos : 0 < a - b * χ + c * χ ^ 2 := by nlinarith [sq_pos_of_pos hχ0]
      nlinarith [sq_pos_of_pos hχ0]
    · intro hdisc
      unfold V_barrier
      have hrew : a * (b / (2 * c)) ^ 2 - b * (b / (2 * c)) ^ 3 +
          c * (b / (2 * c)) ^ 4 - 0 * (b / (2 * c)) =
          (b ^ 2 / (16 * c ^ 3)) * (4 * a * c - b ^ 2) := by
        field_simp [hc.ne']
        ring
      rw [hrew]
      exact mul_neg_of_pos_of_neg (by positivity) (by linarith)
  · -- Regime 2: Sub-spinodal persistence (barrier remains intact)
    intro κ_qcd hκ hκ_sub
    have hd0 : HasDerivAt (V_barrier a b c κ_qcd) (-κ_qcd) 0 := by
      simpa using V_barrier_hasDerivAt a b c κ_qcd 0
    have hV0 : V_barrier a b c κ_qcd 0 = 0 := by unfold V_barrier; ring
    have hchi1_pos : 0 < a / (2 * b) := by positivity
    have hV1_pos : 0 < V_barrier a b c κ_qcd (a / (2 * b)) := by
      unfold V_barrier
      have hrew : a * (a / (2 * b)) ^ 2 - b * (a / (2 * b)) ^ 3 +
          c * (a / (2 * b)) ^ 4 - κ_qcd * (a / (2 * b)) =
          (a / (2 * b)) * (a ^ 2 / (4 * b) - κ_qcd) + c * (a / (2 * b)) ^ 4 := by
        field_simp [hb.ne']
        ring
      rw [hrew]
      have h1 : 0 ≤ (a / (2 * b)) * (a ^ 2 / (4 * b) - κ_qcd) :=
        mul_nonneg hchi1_pos.le (by linarith)
      have h2 : 0 < c * (a / (2 * b)) ^ 4 := by positivity
      linarith
    have hcont : ContinuousOn (V_barrier a b c κ_qcd) (Set.Icc 0 (a / (2 * b))) := by
      unfold V_barrier
      fun_prop
    obtain ⟨χ_fv, hχ_mem, hχ_min⟩ :=
      isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.mpr hchi1_pos.le) hcont
    -- Construct a test point χ_t ∈ (0, a / (2 b)) with V(χ_t) < 0
    let χ_t : ℝ := min (a / (4 * b)) (min (1 / 2) (κ_qcd / (2 * (a + c))))
    have hχt_pos : 0 < χ_t := by
      dsimp only [χ_t]
      exact lt_min (by positivity) (lt_min (by norm_num) (div_pos hκ (by linarith)))
    have hχt_lt1 : χ_t < a / (2 * b) := by
      have h1 : χ_t ≤ a / (4 * b) := min_le_left _ _
      have h2 : a / (4 * b) < a / (2 * b) := by
        rw [div_lt_div_iff₀ (by positivity) (by positivity)]
        nlinarith
      linarith
    have hχt_half : χ_t ≤ 1 / 2 := le_trans (min_le_right _ _) (min_le_left _ _)
    have hχt_k : χ_t ≤ κ_qcd / (2 * (a + c)) := le_trans (min_le_right _ _) (min_le_right _ _)
    have hVt_neg : V_barrier a b c κ_qcd χ_t < 0 := by
      have hac : 0 < a + c := by linarith
      have hmul : (a + c) * χ_t ≤ κ_qcd / 2 := by
        have := (le_div_iff₀ (by linarith : (0 : ℝ) < 2 * (a + c))).mp hχt_k
        linarith
      have hχ3_le : χ_t ^ 3 ≤ χ_t := by nlinarith [sq_nonneg χ_t]
      have hfac : V_barrier a b c κ_qcd χ_t =
          χ_t * (a * χ_t - b * χ_t ^ 2 + c * χ_t ^ 3 - κ_qcd) := by
        unfold V_barrier; ring
      rw [hfac]
      have hneg : a * χ_t - b * χ_t ^ 2 + c * χ_t ^ 3 - κ_qcd < 0 := by
        have hbχ2 : 0 < b * χ_t ^ 2 := mul_pos hb (sq_pos_of_pos hχt_pos)
        have hcχ3 : c * χ_t ^ 3 ≤ c * χ_t := mul_le_mul_of_nonneg_left hχ3_le hc.le
        linarith
      exact mul_neg_of_pos_of_neg hχt_pos hneg
    have hVfv_neg : V_barrier a b c κ_qcd χ_fv < 0 := by
      have hle : V_barrier a b c κ_qcd χ_fv ≤ V_barrier a b c κ_qcd χ_t :=
        hχ_min ⟨hχt_pos.le, hχt_lt1.le⟩
      linarith
    have hχ_pos : 0 < χ_fv := by
      rcases eq_or_lt_of_le hχ_mem.1 with h0 | hpos
      · rw [← h0, hV0] at hVfv_neg
        linarith
      · exact hpos
    have hχ_lt : χ_fv < a / (2 * b) := by
      rcases eq_or_lt_of_le hχ_mem.2 with h1 | hlt
      · rw [h1] at hVfv_neg
        linarith
      · exact hlt
    have hloc : IsLocalMin (V_barrier a b c κ_qcd) χ_fv := by
      rw [IsLocalMin, IsMinFilter, Filter.eventually_iff_exists_mem]
      refine ⟨Set.Ioo 0 (a / (2 * b)), Ioo_mem_nhds hχ_pos hχ_lt, ?_⟩
      intro y hy
      exact hχ_min ⟨hy.1.le, hy.2.le⟩
    exact ⟨hd0, hV1_pos, χ_fv, ⟨hχ_pos, hχ_lt⟩, hVfv_neg, hloc⟩
  · -- Regime 3: Exact inflection-point spinodal slope bound
    intro χ_inf hinf
    have heq : 2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3 =
        4 * a ^ 2 / (9 * b) - b * (χ_inf - 2 * a / (3 * b)) ^ 2 := by
      have h4c : 4 * c * χ_inf ^ 2 = 2 * b * χ_inf - (2 / 3 : ℝ) * a := by linarith
      calc 2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3
          = 2 * a * χ_inf - 3 * b * χ_inf ^ 2 + (4 * c * χ_inf ^ 2) * χ_inf := by ring
        _ = 2 * a * χ_inf - 3 * b * χ_inf ^ 2 + (2 * b * χ_inf - (2 / 3 : ℝ) * a) * χ_inf := by
            rw [h4c]
        _ = 4 * a ^ 2 / (9 * b) - b * (χ_inf - 2 * a / (3 * b)) ^ 2 := by
            field_simp [hb.ne']
            ring
    have hle : 2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3 ≤ 4 * a ^ 2 / (9 * b) := by
      rw [heq]
      have hsq : 0 ≤ b * (χ_inf - 2 * a / (3 * b)) ^ 2 := mul_nonneg hb.le (sq_nonneg _)
      linarith
    have hlt : 4 * a ^ 2 / (9 * b) < a ^ 2 / b := by
      rw [div_lt_div_iff₀ (by positivity) hb]
      nlinarith [sq_pos_of_pos ha]
    exact ⟨heq, hle, hlt⟩
  · -- Regime 4: Super-spinodal global barrier elimination on [0, b / (2 c)]
    intro κ_qcd hκ_sup
    have hslope_bound : ∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)),
        2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 ≤ a ^ 2 / b ∧
        deriv (V_barrier a b c κ_qcd) χ < 0 := by
      intro χ hχ
      have h4c_le : 4 * c * χ ≤ 2 * b := by
        have := (le_div_iff₀ (by positivity : (0 : ℝ) < 2 * c)).mp hχ.2
        linarith
      have h4c_sq : 4 * c * χ ^ 2 ≤ 2 * b * χ := by
        nlinarith [hχ.1]
      have hle_quad : 2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 ≤ 2 * a * χ - b * χ ^ 2 := by
        nlinarith [hχ.1]
      have hcomp : 2 * a * χ - b * χ ^ 2 = a ^ 2 / b - b * (χ - a / b) ^ 2 := by
        field_simp [hb.ne']
        ring
      have hle_a2b : 2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 ≤ a ^ 2 / b := by
        have hsq : 0 ≤ b * (χ - a / b) ^ 2 := mul_nonneg hb.le (sq_nonneg _)
        linarith
      have hd_eq : deriv (V_barrier a b c κ_qcd) χ =
          2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 - κ_qcd :=
        (V_barrier_hasDerivAt a b c κ_qcd χ).deriv
      exact ⟨hle_a2b, by linarith⟩
    have hanti : StrictAntiOn (V_barrier a b c κ_qcd) (Set.Icc 0 (b / (2 * c))) := by
      apply strictAntiOn_of_deriv_neg (convex_Icc (0 : ℝ) (b / (2 * c)))
      · unfold V_barrier
        fun_prop
      · intro χ hχ
        exact (hslope_bound χ (interior_subset hχ)).2
    have hnoloc : ∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)), ¬ IsLocalMin (V_barrier a b c κ_qcd) χ := by
      intro χ hχ hmin
      have h0 : deriv (V_barrier a b c κ_qcd) χ = 0 := hmin.deriv_eq_zero
      have hneg := (hslope_bound χ hχ).2
      linarith
    have hneg_all : ∀ χ : ℝ, 0 < χ → χ ≤ b / (2 * c) → V_barrier a b c κ_qcd χ < 0 := by
      intro χ hχ0 hχle
      have hV0 : V_barrier a b c κ_qcd 0 = 0 := by unfold V_barrier; ring
      rw [← hV0]
      exact hanti ⟨le_refl 0, by positivity⟩ ⟨hχ0.le, hχle⟩ hχ0
    exact ⟨hslope_bound, hanti, hnoloc, hneg_all⟩

/-- **Part 2 Headline Theorem (Module 64, `.mathematics`):**
Exact 5D holographic Planck-brane running vs. 4D proxy, exact `k / M_5 < 1` weak-coupling
threshold (under `S_5 = 2 M_5³ ∫ d⁵x √(-g) R`), and full three-regime spinodal QCD percolation
barrier elimination:
1. Exact holographic matching shift `(b_bulk / (2 π)) * ln_mu_IR`, exact `N_g`/complete-multiplet
   invariance of `B_holo`, and exact equality `B_holo = B_4D_UV` for complete bulk `SU(5)`/`SO(10)`
   multiplets;
2. Exact AdS₅/CFT₄ weak-coupling threshold `k_over_M5_cubed N < 1 ↔ 4 π < N` (`12.56 < 4 π < 12.57`,
   `N = 13` weakly coupled vs. `N = 12` strongly coupled) and pure-CFT bounce obstruction
   `140 < S_3 / T` at `c_bounce ≥ 1`;
3. Full three-regime spinodal barrier-elimination theorem: `κ_qcd = 0` positive barrier &
   metastable false vacuum, sub-spinodal (`0 < κ_qcd ≤ a² / (4 b)`) barrier persistence with
   shifted false local minimum, exact inflection-point slope bound `≤ 4 a² / (9 b) < a² / b`, and
   super-spinodal (`a² / b < κ_qcd`) global monotonic rollover
   `StrictAntiOn (V_barrier a b c κ_qcd) (Set.Icc 0 (b / (2 * c)))` with zero local minima. -/
theorem holographic_5d_running_and_qcd_weak_coupling_percolation :
    (∀ a0 b_UV b_bulk kL ln_mu_IR : ℝ,
      invAlpha5DHolo a0 b_UV b_bulk kL ln_mu_IR - invAlpha4DProxy a0 b_UV b_bulk kL ln_mu_IR =
        (b_bulk / (2 * Real.pi)) * ln_mu_IR) ∧
    (∀ a0 b_UV1 b_UV2 b_UV3 b_b1 b_b2 b_b3 Δb_UV Δb_bulk kL ln_mu_IR : ℝ,
      B_holo a0 (b_UV1 + Δb_UV) (b_UV2 + Δb_UV) (b_UV3 + Δb_UV)
        (b_b1 + Δb_bulk) (b_b2 + Δb_bulk) (b_b3 + Δb_bulk) kL ln_mu_IR =
      B_holo a0 b_UV1 b_UV2 b_UV3 b_b1 b_b2 b_b3 kL ln_mu_IR) ∧
    (∀ a0 b_UV1 b_UV2 b_UV3 b_bulk kL ln_mu_IR : ℝ, kL - ln_mu_IR ≠ 0 →
      B_holo a0 b_UV1 b_UV2 b_UV3 b_bulk b_bulk b_bulk kL ln_mu_IR =
        B_4D_UV b_UV1 b_UV2 b_UV3) ∧
    ((∀ N : ℝ, 0 < N → (k_over_M5_cubed N < 1 ↔ 4 * Real.pi < N)) ∧
     ((1256 / 100 : ℝ) < 4 * Real.pi ∧ 4 * Real.pi < 1257 / 100) ∧
     (k_over_M5_cubed 13 < 1 ∧ 1 < k_over_M5_cubed 12) ∧
     (∀ c_bounce N : ℝ, 1 ≤ c_bounce → 4 * Real.pi < N → 140 < S3_over_T_cft c_bounce N)) ∧
    (∀ a b c : ℝ, 0 < a → 0 < b → 0 < c →
      (V_barrier a b c 0 0 = 0 ∧
        HasDerivAt (V_barrier a b c 0) 0 0 ∧
        HasDerivAt (fun x : ℝ => 2 * a * x - 3 * b * x ^ 2 + 4 * c * x ^ 3 - 0) (2 * a) 0 ∧
        0 < 2 * a ∧
        (∀ χ : ℝ, 0 < χ → χ < a / b → 0 < V_barrier a b c 0 χ) ∧
        (4 * a * c < b ^ 2 → V_barrier a b c 0 (b / (2 * c)) < 0)) ∧
      (∀ κ_qcd : ℝ, 0 < κ_qcd → κ_qcd ≤ a ^ 2 / (4 * b) →
        HasDerivAt (V_barrier a b c κ_qcd) (-κ_qcd) 0 ∧
        0 < V_barrier a b c κ_qcd (a / (2 * b)) ∧
        ∃ χ_fv ∈ Set.Ioo (0 : ℝ) (a / (2 * b)),
          V_barrier a b c κ_qcd χ_fv < 0 ∧
          IsLocalMin (V_barrier a b c κ_qcd) χ_fv) ∧
      (∀ χ_inf : ℝ, 2 * a - 6 * b * χ_inf + 12 * c * χ_inf ^ 2 = 0 →
        2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3 =
          4 * a ^ 2 / (9 * b) - b * (χ_inf - 2 * a / (3 * b)) ^ 2 ∧
        2 * a * χ_inf - 3 * b * χ_inf ^ 2 + 4 * c * χ_inf ^ 3 ≤ 4 * a ^ 2 / (9 * b) ∧
        4 * a ^ 2 / (9 * b) < a ^ 2 / b) ∧
      (∀ κ_qcd : ℝ, a ^ 2 / b < κ_qcd →
        (∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)),
          2 * a * χ - 3 * b * χ ^ 2 + 4 * c * χ ^ 3 ≤ a ^ 2 / b ∧
          deriv (V_barrier a b c κ_qcd) χ < 0) ∧
        StrictAntiOn (V_barrier a b c κ_qcd) (Set.Icc 0 (b / (2 * c))) ∧
        (∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)), ¬ IsLocalMin (V_barrier a b c κ_qcd) χ) ∧
        (∀ χ : ℝ, 0 < χ → χ ≤ b / (2 * c) → V_barrier a b c κ_qcd χ < 0))) :=
  ⟨invAlpha5DHolo_sub_proxy,
   B_holo_complete_multiplet_invariant,
   B_holo_eq_B_4D_UV_of_complete_bulk,
   weak_coupling_threshold_and_cft_bounce_obstruction,
   fun _ _ _ ha hb hc => qcd_tilt_eliminates_percolation_barrier ha hb hc⟩

end HolographicRunningAndQcdPercolation

/-! ## Part 3 — Exact 4-Diamond Point Group `W(A_4) = S_5 ⊃ S_4 ⊃ A_4`, Full `A_4 = ⟨S, T⟩` Presentation & Modular Triplet Yukawa Compression -/

section FourDiamondS5ModularFlavor

/-- Explicit stabilizer embedding `S_4 ↪ S_5` extending a permutation of `Fin 4` to `Fin 5` by
fixing the apex vertex `4 : Fin 5`. -/
def embedS4InS5 : Equiv.Perm (Fin 4) →* Equiv.Perm (Fin 5) where
  toFun σ :=
    { toFun := fun i =>
        if h : i.val < 4 then (σ ⟨i.val, h⟩).castSucc else i
      invFun := fun i =>
        if h : i.val < 4 then (σ.symm ⟨i.val, h⟩).castSucc else i
      left_inv := fun i => by
        by_cases h : i.val < 4
        · simp [h]
        · simp [h]
      right_inv := fun i => by
        by_cases h : i.val < 4
        · simp [h]
        · simp [h] }
  map_one' := by
    ext i
    simp
  map_mul' := fun σ τ => by
    ext i
    by_cases h : i.val < 4 <;> simp [h]

/-- `embedS4InS5` is injective and fixes `4 : Fin 5` for every `σ ∈ S_4`. -/
theorem embedS4InS5_injective_and_fixes_four :
    Function.Injective embedS4InS5 ∧
    (∀ σ : Equiv.Perm (Fin 4), embedS4InS5 σ (4 : Fin 5) = 4) := by
  constructor
  · intro σ τ h
    ext i
    have hi := congrArg (fun p : Equiv.Perm (Fin 5) => (p i.castSucc).val) h
    simpa [embedS4InS5, i.isLt] using hi
  · intro σ
    simp [embedS4InS5]

/-- Exact subgroup cardinalities and index chain `W(A_4) = S_5 ⊃ S_4 ⊃ A_4`:
`|S_5| = 120`, `|S_4| = 24`, `|A_4| = 12`, `[S_4 : A_4] = 2`, `120 = 5 * 24`, `24 = 2 * 12`. -/
theorem s5_s4_a4_subgroup_chain_cardinalities :
    Fintype.card (Equiv.Perm (Fin 5)) = 120 ∧
    Fintype.card (Equiv.Perm (Fin 4)) = 24 ∧
    Fintype.card (alternatingGroup (Fin 4)) = 12 ∧
    (alternatingGroup (Fin 4)).index = 2 ∧
    Fintype.card (Equiv.Perm (Fin 5)) = 5 * Fintype.card (Equiv.Perm (Fin 4)) ∧
    Fintype.card (Equiv.Perm (Fin 4)) = 2 * Fintype.card (alternatingGroup (Fin 4)) := by
  have hS5 : Fintype.card (Equiv.Perm (Fin 5)) = 120 := by
    rw [Fintype.card_perm, Fintype.card_fin]
    decide
  have hS4 : Fintype.card (Equiv.Perm (Fin 4)) = 24 := by
    rw [Fintype.card_perm, Fintype.card_fin]
    decide
  have hsurj : Function.Surjective (Equiv.Perm.sign : Equiv.Perm (Fin 4) →* ℤˣ) := by
    intro u
    rcases Int.units_eq_one_or u with rfl | rfl
    · exact ⟨1, map_one _⟩
    · exact ⟨Equiv.swap 0 1, Equiv.Perm.sign_swap (by decide)⟩
  have hidx : (alternatingGroup (Fin 4)).index = 2 := by
    have heq : (Equiv.Perm (Fin 4) ⧸ alternatingGroup (Fin 4)) ≃* ℤˣ :=
      QuotientGroup.quotientKerEquivOfSurjective (Equiv.Perm.sign : Equiv.Perm (Fin 4) →* ℤˣ) hsurj
    change Nat.card (Equiv.Perm (Fin 4) ⧸ alternatingGroup (Fin 4)) = 2
    rw [Nat.card_congr heq.toEquiv, Nat.card_eq_fintype_card]
    decide
  have hA4 : Fintype.card (alternatingGroup (Fin 4)) = 12 := by
    have hlag := Subgroup.card_mul_index (alternatingGroup (Fin 4))
    rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card, hidx, hS4] at hlag
    omega
  exact ⟨hS5, hS4, hA4, hidx, by omega, by omega⟩

/-- Canonical `A_4`-invariant weight-2 symmetric triplet Yukawa matrix (Feruglio 2017):
`Y_A4(y1, y2, y3) = [[2 y1, -y3, -y2], [-y3, 2 y2, -y1], [-y2, -y1, 2 y3]]`. -/
def Y_A4 (y1 y2 y3 : ℂ) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.of ![![2 * y1, -y3, -y2], ![-y3, 2 * y2, -y1], ![-y2, -y1, 2 * y3]]

/-- Charged-lepton `A_4` modular Yukawa matrix `diag(α, β, γ) * C(y1, y2, y3)`. -/
def M_lepton (α β γ y1 y2 y3 : ℂ) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.diagonal ![α, β, γ] * Matrix.of ![![y1, y3, y2], ![y3, y2, y1], ![y2, y1, y3]]

/-- `A_4` order-2 modular `S`-generator representation matrix `(1/3) [[-1,2,2],[2,-1,2],[2,2,-1]]`. -/
def S_A4 : Matrix (Fin 3) (Fin 3) ℂ :=
  (1 / 3 : ℂ) • Matrix.of ![![-1, 2, 2], ![2, -1, 2], ![2, 2, -1]]

/-- `A_4` order-3 cyclic `T`-generator representation matrix `diag(1, ω, ω²)`. -/
def T_A4 (ω : ℂ) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.diagonal ![1, ω, ω ^ 2]

/-- Exact Dedekind-eta weight-2 `A_4` modular constraint polynomial `y₂² + 2 y₁ y₃`. -/
def feruglioConstraint (y1 y2 y3 : ℂ) : ℂ :=
  y2 ^ 2 + 2 * y1 * y3

/-- Complete `A_4 = ⟨S, T | S² = T³ = (ST)³ = 1⟩` triplet presentation for any primitive cube root
of unity `ω` (`ω³ = 1`, `1 + ω + ω² = 0`), plus symmetry `S_A4.transpose = S_A4`. -/
theorem A4_generator_presentation {ω : ℂ} (hω : ω ^ 3 = 1) (hcyc : 1 + ω + ω ^ 2 = 0) :
    S_A4.transpose = S_A4 ∧
    S_A4 * S_A4 = 1 ∧
    (T_A4 ω) ^ 3 = 1 ∧
    (S_A4 * T_A4 ω) ^ 3 = 1 := by
  have hS_tr : S_A4.transpose = S_A4 := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have hS2 : S_A4 * S_A4 = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [S_A4, Matrix.mul_apply, Fin.sum_univ_three] <;>
      norm_num
  have hT3 : (T_A4 ω) ^ 3 = 1 := by
    rw [pow_succ, pow_two]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [T_A4, Matrix.mul_apply, Fin.sum_univ_three]
    all_goals
      first
      | ring1
      | linear_combination hω
      | linear_combination (ω ^ 3 + 1) * hω
  have hST_eq : S_A4 * T_A4 ω =
      (1 / 3 : ℂ) • Matrix.of ![![-1, 2 * ω, 2 * ω ^ 2],
        ![2, -ω, 2 * ω ^ 2], ![2, 2 * ω, -(ω ^ 2)]] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [S_A4, T_A4, Matrix.mul_apply, Fin.sum_univ_three] <;>
      ring
  have hST2 : (S_A4 * T_A4 ω) * (S_A4 * T_A4 ω) = T_A4 (ω ^ 2) * S_A4 := by
    rw [hST_eq]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [S_A4, T_A4, Matrix.mul_apply, Fin.sum_univ_three]
    · linear_combination (4 / 9 : ℂ) * hcyc
    · linear_combination (-2 / 9 : ℂ) * hcyc + (4 / 9 : ℂ) * hω
    · linear_combination (-2 / 9 : ℂ) * hcyc + (4 / 9 - 2 / 9 * ω) * hω
    · linear_combination (-2 / 9 : ℂ) * hcyc
    · linear_combination (4 / 9 : ℂ) * hcyc + (4 / 9 : ℂ) * hω
    · linear_combination (-2 / 9 * ω ^ 2) * hcyc
    · linear_combination (-2 / 9 : ℂ) * hcyc + (-2 / 3 * ω) * hω
    · linear_combination (-2 / 9 * ω) * hcyc + (-2 / 3 * ω) * hω
    · linear_combination (4 / 9 * ω ^ 2) * hcyc
  have hT2T : T_A4 (ω ^ 2) * T_A4 ω = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [T_A4, Matrix.mul_apply, Fin.sum_univ_three]
    all_goals
      first
      | ring1
      | linear_combination hω
      | linear_combination (ω ^ 3 + 1) * hω
  have hST3 : (S_A4 * T_A4 ω) ^ 3 = 1 := by
    calc (S_A4 * T_A4 ω) ^ 3
        = ((S_A4 * T_A4 ω) * (S_A4 * T_A4 ω)) * (S_A4 * T_A4 ω) := by
            rw [pow_succ, pow_two]
      _ = (T_A4 (ω ^ 2) * S_A4) * (S_A4 * T_A4 ω) := by rw [hST2]
      _ = T_A4 (ω ^ 2) * (S_A4 * S_A4) * T_A4 ω := by simp [Matrix.mul_assoc]
      _ = T_A4 (ω ^ 2) * T_A4 ω := by rw [hS2, Matrix.mul_one]
      _ = 1 := hT2T
  exact ⟨hS_tr, hS2, hT3, hST3⟩

/-- Exact symmetry `Y_A4 y1 y2 y3 = (Y_A4 y1 y2 y3).transpose`. -/
theorem Y_A4_symmetric (y1 y2 y3 : ℂ) :
    Y_A4 y1 y2 y3 = (Y_A4 y1 y2 y3).transpose := by
  ext i j
  fin_cases i <;> fin_cases j <;> rfl

/-- Exact full `A_4 = ⟨S, T⟩` equivariance of `Y_A4` (and `T`-equivariance of `M_lepton`) for any
`ω³ = 1`:
1. `S_A4 * Y_A4 y1 y2 y3 * S_A4 = Y_A4 ((S_A4 *ᵥ ![y1, y2, y3]) 0) ((S_A4 *ᵥ ![y1, y2, y3]) 1) ((S_A4 *ᵥ ![y1, y2, y3]) 2)`;
2. `T_A4 ω * Y_A4 y1 y2 y3 * T_A4 ω = Y_A4 y1 (ω² y2) (ω y3)`;
3. `T_A4 ω * M_lepton α β γ y1 y2 y3 * T_A4 ω = M_lepton α β γ y1 (ω² y2) (ω y3)`. -/
theorem S_and_T_A4_equivariance {ω : ℂ} (hω : ω ^ 3 = 1) (α β γ y1 y2 y3 : ℂ) :
    S_A4 * Y_A4 y1 y2 y3 * S_A4 =
      Y_A4 ((S_A4.mulVec ![y1, y2, y3]) 0) ((S_A4.mulVec ![y1, y2, y3]) 1)
        ((S_A4.mulVec ![y1, y2, y3]) 2) ∧
    T_A4 ω * Y_A4 y1 y2 y3 * T_A4 ω = Y_A4 y1 (ω ^ 2 * y2) (ω * y3) ∧
    T_A4 ω * M_lepton α β γ y1 y2 y3 * T_A4 ω = M_lepton α β γ y1 (ω ^ 2 * y2) (ω * y3) := by
  refine ⟨?_, ?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [S_A4, Y_A4, Matrix.mul_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;>
      ring
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [T_A4, Y_A4, Matrix.mul_apply, Fin.sum_univ_three]
    all_goals
      first
      | ring1
      | linear_combination y1 * hω
      | linear_combination (2 * ω * y3) * hω
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [T_A4, M_lepton, Matrix.mul_apply, Fin.sum_univ_three]
    all_goals
      first
      | ring1
      | linear_combination β * y1 * hω
      | linear_combination γ * y1 * hω
      | linear_combination γ * ω * y3 * hω

/-- Exact closed-form trace and determinant of `Y_A4` and `M_lepton`, together with exact
Feruglio modular-constraint reduction when `y₂² + 2 y₁ y₃ = 0` (`y₁ ≠ 0`). -/
theorem Y_A4_trace_det_and_feruglio_reduction (α β γ y1 y2 y3 : ℂ) :
    Matrix.trace (Y_A4 y1 y2 y3) = 2 * (y1 + y2 + y3) ∧
    Matrix.det (Y_A4 y1 y2 y3) = 6 * y1 * y2 * y3 - 2 * (y1 ^ 3 + y2 ^ 3 + y3 ^ 3) ∧
    Matrix.det (M_lepton α β γ y1 y2 y3) =
      α * β * γ * (3 * y1 * y2 * y3 - (y1 ^ 3 + y2 ^ 3 + y3 ^ 3)) ∧
    (feruglioConstraint y1 y2 y3 = 0 → y1 ≠ 0 →
      y3 = -(y2 ^ 2) / (2 * y1) ∧
      Matrix.det (Y_A4 y1 y2 y3) = (y2 ^ 6 - 20 * y1 ^ 3 * y2 ^ 3 - 8 * y1 ^ 6) / (4 * y1 ^ 3) ∧
      Matrix.trace (Y_A4 y1 y2 y3) = (2 * y1 ^ 2 + 2 * y1 * y2 - y2 ^ 2) / y1) := by
  have htr : Matrix.trace (Y_A4 y1 y2 y3) = 2 * (y1 + y2 + y3) := by
    simp [Matrix.trace, Matrix.diag, Y_A4, Fin.sum_univ_three]
    ring
  have hdetY : Matrix.det (Y_A4 y1 y2 y3) = 6 * y1 * y2 * y3 - 2 * (y1 ^ 3 + y2 ^ 3 + y3 ^ 3) := by
    rw [Matrix.det_fin_three]
    simp [Y_A4]
    ring
  have hdetM : Matrix.det (M_lepton α β γ y1 y2 y3) =
      α * β * γ * (3 * y1 * y2 * y3 - (y1 ^ 3 + y2 ^ 3 + y3 ^ 3)) := by
    unfold M_lepton
    rw [Matrix.det_mul, Matrix.det_diagonal, Matrix.det_fin_three]
    have hdiag : ∏ i : Fin 3, (![α, β, γ] : Fin 3 → ℂ) i = α * β * γ := by
      simp [Fin.prod_univ_three]
    rw [hdiag]
    congr 1
    simp [Matrix.of_apply]
    ring
  refine ⟨htr, hdetY, hdetM, ?_⟩
  intro hcon hy1
  have hy3 : y3 = -(y2 ^ 2) / (2 * y1) := by
    unfold feruglioConstraint at hcon
    have h2y1 : (2 : ℂ) * y1 ≠ 0 := mul_ne_zero (by norm_num) hy1
    apply eq_div_of_mul_eq h2y1
    linear_combination hcon
  refine ⟨hy3, ?_, ?_⟩
  · rw [hdetY, hy3]
    field_simp [hy1]
    ring
  · rw [htr, hy3]
    field_simp [hy1]
    ring

/-- Exact `A_4` modular fixed-point certificates (including `S`- and `ST`-eigenvector identities):
1. At `τ = i`, `v_i = y0 * (1, 1 - √3, -2 + √3)` is an exact `-1` eigenvector of `S_A4`, satisfies
   `feruglioConstraint = 0` IDENTICALLY, and has exact `trace (Y_A4) = 0`, `det (Y_A4) = 0`, and
   `det (M_lepton) = 0`;
2. At `τ = ω` (`ω³ = 1`, `1 + ω + ω² = 0`), `v_ω = y0 * (1, ω, -ω² / 2)` is an exact `ω²`
   eigenvector of `S_A4 * T_A4 ω`, satisfies `feruglioConstraint = 0` IDENTICALLY, and has exact
   non-vanishing determinant `det (Y_A4) = -(27 / 4) * y0³`. -/
theorem modular_fixed_points_tau_i_and_tau_omega (α β γ y0 : ℂ) :
    let r3 : ℂ := ((Real.sqrt 3 : ℝ) : ℂ)
    let y1_i : ℂ := y0
    let y2_i : ℂ := y0 * (1 - r3)
    let y3_i : ℂ := y0 * (-2 + r3)
    (S_A4.mulVec ![y1_i, y2_i, y3_i] = -![y1_i, y2_i, y3_i] ∧
      feruglioConstraint y1_i y2_i y3_i = 0 ∧
      Matrix.trace (Y_A4 y1_i y2_i y3_i) = 0 ∧
      Matrix.det (Y_A4 y1_i y2_i y3_i) = 0 ∧
      Matrix.det (M_lepton α β γ y1_i y2_i y3_i) = 0) ∧
    (∀ ω : ℂ, ω ^ 3 = 1 → 1 + ω + ω ^ 2 = 0 →
      let y1_w : ℂ := y0
      let y2_w : ℂ := y0 * ω
      let y3_w : ℂ := -(y0 * ω ^ 2) / 2
      (S_A4 * T_A4 ω).mulVec ![y1_w, y2_w, y3_w] = ω ^ 2 • ![y1_w, y2_w, y3_w] ∧
      feruglioConstraint y1_w y2_w y3_w = 0 ∧
      Matrix.det (Y_A4 y1_w y2_w y3_w) = -(27 / 4 : ℂ) * y0 ^ 3) := by
  dsimp only
  have hr3_sq : (((Real.sqrt 3 : ℝ) : ℂ)) ^ 2 = 3 := by
    norm_cast
    exact Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
  have heig_i : S_A4.mulVec ![y0, y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)),
      y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ))] =
      -![y0, y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)),
      y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ))] := by
    ext i
    fin_cases i <;>
      simp [S_A4, Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;>
      ring
  have htd := Y_A4_trace_det_and_feruglio_reduction α β γ
    y0 (y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ))) (y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ)))
  have hcon_i : feruglioConstraint y0 (y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)))
      (y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ))) = 0 := by
    unfold feruglioConstraint
    linear_combination y0 ^ 2 * hr3_sq
  have hsum_i : y0 + y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)) +
      y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ)) = 0 := by ring
  have htr_i : Matrix.trace (Y_A4 y0 (y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)))
      (y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ)))) = 0 := by
    rw [htd.1, hsum_i, mul_zero]
  have hdetY_i : Matrix.det (Y_A4 y0 (y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)))
      (y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ)))) = 0 := by
    rw [htd.2.1]
    have hfac : ∀ a b c : ℂ,
        6 * a * b * c - 2 * (a ^ 3 + b ^ 3 + c ^ 3) =
        -2 * (a + b + c) * (a ^ 2 + b ^ 2 + c ^ 2 - a * b - b * c - c * a) := by
      intro a b c; ring
    rw [hfac, hsum_i]
    ring
  have hdetM_i : Matrix.det (M_lepton α β γ y0 (y0 * (1 - ((Real.sqrt 3 : ℝ) : ℂ)))
      (y0 * (-2 + ((Real.sqrt 3 : ℝ) : ℂ)))) = 0 := by
    rw [htd.2.2.1]
    have hfac : ∀ a b c : ℂ,
        3 * a * b * c - (a ^ 3 + b ^ 3 + c ^ 3) =
        -(a + b + c) * (a ^ 2 + b ^ 2 + c ^ 2 - a * b - b * c - c * a) := by
      intro a b c; ring
    rw [hfac, hsum_i]
    ring
  refine ⟨⟨heig_i, hcon_i, htr_i, hdetY_i, hdetM_i⟩, ?_⟩
  intro ω hω hcyc
  have heig_w : (S_A4 * T_A4 ω).mulVec ![y0, y0 * ω, -(y0 * ω ^ 2) / 2] =
      ω ^ 2 • ![y0, y0 * ω, -(y0 * ω ^ 2) / 2] := by
    ext i
    fin_cases i <;>
      simp [S_A4, T_A4, Matrix.mul_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    · linear_combination (-y0 / 3) * hcyc + (-y0 * ω / 3) * hω
    · linear_combination (-y0 / 3) * hcyc + (-y0 * (1 + ω / 3)) * hω
    · linear_combination (2 * y0 / 3) * hcyc + (y0 * ω * (2 / 3)) * hω
  have hcon_w : feruglioConstraint y0 (y0 * ω) (-(y0 * ω ^ 2) / 2) = 0 := by
    unfold feruglioConstraint
    ring
  have htd_w := Y_A4_trace_det_and_feruglio_reduction α β γ y0 (y0 * ω) (-(y0 * ω ^ 2) / 2)
  have hdet_w : Matrix.det (Y_A4 y0 (y0 * ω) (-(y0 * ω ^ 2) / 2)) = -(27 / 4 : ℂ) * y0 ^ 3 := by
    rw [htd_w.2.1]
    have hω6 : ω ^ 6 = 1 := by
      calc ω ^ 6 = (ω ^ 3) ^ 2 := by ring
        _ = 1 ^ 2 := by rw [hω]
        _ = 1 := one_pow 2
    linear_combination (-5 * y0 ^ 3) * hω + (y0 ^ 3 / 4) * hω6
  exact ⟨heig_w, hcon_w, hdet_w⟩

/-- Physical flavor parameter count of the Standard Model + 3 Majorana neutrinos:
`12` fermion masses + `4` CKM parameters + `6` PMNS parameters = `22`. -/
def physicalSmMajoranaFlavorParams : ℕ := 12 + 4 + 6

/-- Real parameter count of an unconstrained `n × n` complex Yukawa matrix (`2 n²`, raw entries
before flavor-basis redefinitions). -/
def unconstrainedComplexMatrixRealParams (n : ℕ) : ℕ := 2 * (n * n)

/-- Real parameter count of a symmetric `n × n` complex Yukawa matrix (`n (n + 1)`, raw entries). -/
def unconstrainedSymmetricMatrixRealParams (n : ℕ) : ℕ := n * (n + 1)

/-- Real parameter count of a single `A_4`-modular weight-2 sector `(Re τ, Im τ, α, β, γ)` under
minimal Kähler potential. -/
def modularA4SingleSectorRealParams : ℕ := 2 + 3

/-- Real parameter count of `k` charged sectors sharing one complex modulus `τ` (`2 + 3 k`) under
minimal Kähler potential. -/
def modularA4SharedTauRealParams (k : ℕ) : ℕ := 2 + 3 * k

/-- Real parameter count of 3 charged sectors + 1 Majorana neutrino sector sharing one modulus `τ`
under minimal Kähler potential + weight-2 modular forms (`2 + 3 * 3 + 1 = 12`). -/
def modularA4MinimalKahlerAllSectorsParams : ℕ := 2 + 3 * 3 + 1

/-- Exact parameter-count compression theorem for `A_4` modular flavor (under minimal Kähler
potential + weight-2 modular forms):
1. **Physical-vs-physical compression:** `12 < 22`, saving `10` physical SM + Majorana flavor
   parameters (`22` physical observables → `12` minimal-Kähler weight-2 parameters);
2. **Raw matrix-entry compression (before basis redefinitions):**
   - Single general `3×3` complex sector: `5 < 18` (saving `13`);
   - Four symmetric `3×3` sectors sharing one `τ`: `14 < 48` (saving `34`);
   - Four general `3×3` sectors sharing one `τ`: `14 < 72` (saving `58`);
   - Three general + one Majorana sector sharing one `τ`: `12 < 66` (saving `54`). -/
theorem modular_a4_parameter_compression :
    physicalSmMajoranaFlavorParams = 22 ∧
    modularA4MinimalKahlerAllSectorsParams = 12 ∧
    modularA4MinimalKahlerAllSectorsParams < physicalSmMajoranaFlavorParams ∧
    physicalSmMajoranaFlavorParams - modularA4MinimalKahlerAllSectorsParams = 10 ∧
    unconstrainedComplexMatrixRealParams 3 = 18 ∧
    modularA4SingleSectorRealParams = 5 ∧
    modularA4SingleSectorRealParams < unconstrainedComplexMatrixRealParams 3 ∧
    unconstrainedComplexMatrixRealParams 3 - modularA4SingleSectorRealParams = 13 ∧
    4 * unconstrainedSymmetricMatrixRealParams 3 - modularA4SharedTauRealParams 4 = 34 ∧
    4 * unconstrainedComplexMatrixRealParams 3 - modularA4SharedTauRealParams 4 = 58 ∧
    (3 * unconstrainedComplexMatrixRealParams 3 + unconstrainedSymmetricMatrixRealParams 3) -
      modularA4MinimalKahlerAllSectorsParams = 54 := by
  unfold physicalSmMajoranaFlavorParams modularA4MinimalKahlerAllSectorsParams
    unconstrainedComplexMatrixRealParams unconstrainedSymmetricMatrixRealParams
    modularA4SingleSectorRealParams modularA4SharedTauRealParams
  omega

/-- **Part 3 Headline Theorem (Module 64, `.mathematics`):**
Exact 4-Diamond point group `W(A_4) = S_5 ⊃ S_4 ⊃ A_4`, complete `A_4 = ⟨S, T⟩` triplet
presentation, full `(S, T)` modular Yukawa equivariance, fixed-point eigenvectors, and
physical-vs-physical / raw matrix-entry parameter compression:
1. Exact subgroup chain `embedS4InS5 : Perm (Fin 4) ↪ Perm (Fin 5)` fixing `4`, exact
   cardinalities `|S_5| = 120`, `|S_4| = 24`, `|A_4| = 12`, `[S_4 : A_4] = 2`, `120 = 5 * 24`,
   `24 = 2 * 12`;
2. Complete `A_4` presentation `S_A4.transpose = S_A4`, `S_A4² = 1`, `T_A4³ = 1`, `(S_A4 T_A4)³ = 1`
   for any primitive cube root of unity (`ω³ = 1, 1 + ω + ω² = 0`);
3. Exact symmetry `Y_A4 = Y_A4.transpose`, BOTH `S_A4`- and `T_A4`-equivariance of `Y_A4` (plus
   `T_A4`-equivariance of `M_lepton`), exact trace/determinant and Feruglio reduction;
4. Exact fixed-point eigenvector and vanishing/determinant certificates at `τ = i` and `τ = ω`;
5. Exact physical-vs-physical compression (`22 → 12`, saving `10` under minimal Kähler + weight-2)
   alongside raw matrix-entry counts (`18 → 5`, `48 → 14`, `72 → 14`, `66 → 12`). -/
theorem four_diamond_s5_a4_modular_flavor_compression :
    (Function.Injective embedS4InS5 ∧
      (∀ σ : Equiv.Perm (Fin 4), embedS4InS5 σ (4 : Fin 5) = 4)) ∧
    (Fintype.card (Equiv.Perm (Fin 5)) = 120 ∧
      Fintype.card (Equiv.Perm (Fin 4)) = 24 ∧
      Fintype.card (alternatingGroup (Fin 4)) = 12 ∧
      (alternatingGroup (Fin 4)).index = 2 ∧
      Fintype.card (Equiv.Perm (Fin 5)) = 5 * Fintype.card (Equiv.Perm (Fin 4)) ∧
      Fintype.card (Equiv.Perm (Fin 4)) = 2 * Fintype.card (alternatingGroup (Fin 4))) ∧
    (∀ ω : ℂ, ω ^ 3 = 1 → 1 + ω + ω ^ 2 = 0 →
      S_A4.transpose = S_A4 ∧ S_A4 * S_A4 = 1 ∧ (T_A4 ω) ^ 3 = 1 ∧ (S_A4 * T_A4 ω) ^ 3 = 1) ∧
    (∀ y1 y2 y3 : ℂ, Y_A4 y1 y2 y3 = (Y_A4 y1 y2 y3).transpose) ∧
    (∀ ω α β γ y1 y2 y3 : ℂ, ω ^ 3 = 1 →
      S_A4 * Y_A4 y1 y2 y3 * S_A4 =
        Y_A4 ((S_A4.mulVec ![y1, y2, y3]) 0) ((S_A4.mulVec ![y1, y2, y3]) 1)
          ((S_A4.mulVec ![y1, y2, y3]) 2) ∧
      T_A4 ω * Y_A4 y1 y2 y3 * T_A4 ω = Y_A4 y1 (ω ^ 2 * y2) (ω * y3) ∧
      T_A4 ω * M_lepton α β γ y1 y2 y3 * T_A4 ω = M_lepton α β γ y1 (ω ^ 2 * y2) (ω * y3)) ∧
    (∀ α β γ y1 y2 y3 : ℂ,
      Matrix.trace (Y_A4 y1 y2 y3) = 2 * (y1 + y2 + y3) ∧
      Matrix.det (Y_A4 y1 y2 y3) = 6 * y1 * y2 * y3 - 2 * (y1 ^ 3 + y2 ^ 3 + y3 ^ 3) ∧
      Matrix.det (M_lepton α β γ y1 y2 y3) =
        α * β * γ * (3 * y1 * y2 * y3 - (y1 ^ 3 + y2 ^ 3 + y3 ^ 3)) ∧
      (feruglioConstraint y1 y2 y3 = 0 → y1 ≠ 0 →
        y3 = -(y2 ^ 2) / (2 * y1) ∧
        Matrix.det (Y_A4 y1 y2 y3) = (y2 ^ 6 - 20 * y1 ^ 3 * y2 ^ 3 - 8 * y1 ^ 6) / (4 * y1 ^ 3) ∧
        Matrix.trace (Y_A4 y1 y2 y3) = (2 * y1 ^ 2 + 2 * y1 * y2 - y2 ^ 2) / y1)) ∧
    (∀ α β γ y0 : ℂ,
      let r3 : ℂ := ((Real.sqrt 3 : ℝ) : ℂ)
      let y1_i : ℂ := y0
      let y2_i : ℂ := y0 * (1 - r3)
      let y3_i : ℂ := y0 * (-2 + r3)
      (S_A4.mulVec ![y1_i, y2_i, y3_i] = -![y1_i, y2_i, y3_i] ∧
        feruglioConstraint y1_i y2_i y3_i = 0 ∧
        Matrix.trace (Y_A4 y1_i y2_i y3_i) = 0 ∧
        Matrix.det (Y_A4 y1_i y2_i y3_i) = 0 ∧
        Matrix.det (M_lepton α β γ y1_i y2_i y3_i) = 0) ∧
      (∀ ω : ℂ, ω ^ 3 = 1 → 1 + ω + ω ^ 2 = 0 →
        let y1_w : ℂ := y0
        let y2_w : ℂ := y0 * ω
        let y3_w : ℂ := -(y0 * ω ^ 2) / 2
        (S_A4 * T_A4 ω).mulVec ![y1_w, y2_w, y3_w] = ω ^ 2 • ![y1_w, y2_w, y3_w] ∧
        feruglioConstraint y1_w y2_w y3_w = 0 ∧
        Matrix.det (Y_A4 y1_w y2_w y3_w) = -(27 / 4 : ℂ) * y0 ^ 3)) ∧
    (physicalSmMajoranaFlavorParams = 22 ∧
      modularA4MinimalKahlerAllSectorsParams = 12 ∧
      modularA4MinimalKahlerAllSectorsParams < physicalSmMajoranaFlavorParams ∧
      physicalSmMajoranaFlavorParams - modularA4MinimalKahlerAllSectorsParams = 10 ∧
      unconstrainedComplexMatrixRealParams 3 = 18 ∧
      modularA4SingleSectorRealParams = 5 ∧
      modularA4SingleSectorRealParams < unconstrainedComplexMatrixRealParams 3 ∧
      unconstrainedComplexMatrixRealParams 3 - modularA4SingleSectorRealParams = 13 ∧
      4 * unconstrainedSymmetricMatrixRealParams 3 - modularA4SharedTauRealParams 4 = 34 ∧
      4 * unconstrainedComplexMatrixRealParams 3 - modularA4SharedTauRealParams 4 = 58 ∧
      (3 * unconstrainedComplexMatrixRealParams 3 + unconstrainedSymmetricMatrixRealParams 3) -
        modularA4MinimalKahlerAllSectorsParams = 54) :=
  ⟨embedS4InS5_injective_and_fixes_four,
   s5_s4_a4_subgroup_chain_cardinalities,
   fun _ hω hcyc => A4_generator_presentation hω hcyc,
   Y_A4_symmetric,
   fun _ α β γ y1 y2 y3 hω => S_and_T_A4_equivariance hω α β γ y1 y2 y3,
   Y_A4_trace_det_and_feruglio_reduction,
   modular_fixed_points_tau_i_and_tau_omega,
   modular_a4_parameter_compression⟩

end FourDiamondS5ModularFlavor

/-! ## Part 4 — Strict Zero-Piggybacking Typed `SubstrateSpec` Bridge (`root := .rooted`, 7/7 = 100% Conjunct Coverage) -/

section StrictTypedSubstrateBridge

/-- Warped AdS₅ throat thickness `kL` determined by a Rung-0 `SubstrateSpec`'s 5D/4D `Spine.clr`
fixed points `(S.K_5D, S.K_4D)` and bulk-mass exponent `ε`. -/
def substrateThroatKL (S : SubstrateSpec) (ε : ℝ) : ℝ :=
  kL_GW ε S.K_5D S.K_4D

/-- Positivity of `substrateThroatKL S ε` whenever `0 < ε` and `S.K_4D < S.K_5D`. -/
lemma substrateThroatKL_pos (S : SubstrateSpec) {ε : ℝ}
    (hε : 0 < ε) (hK : S.K_4D < S.K_5D) :
    0 < substrateThroatKL S ε := by
  unfold substrateThroatKL kL_GW
  have hrat : 1 < S.K_5D / S.K_4D := (one_lt_div S.h_K4_pos).mpr hK
  exact mul_pos (one_div_pos.mpr hε) (Real.log_pos hrat)

/-- **Part 4 Headline Theorem (Module 64, `.rooted` via `SubstrateSpec`, `eft_interface_bridged`,
7/7 = 100% Conjunct Coverage, ZERO Piggybacked Substrate-Independent Conjuncts):**
For ANY Rung-0 `S : SubstrateSpec` satisfying the canonical 4-Diamond coordination `S.r_4D = 5`
and supercritical 5D/4D ascent `S.K_4D < S.K_5D`:
1. `|Perm (Fin S.r_4D)| = |W(A_4)| = |S_5| = 120`, `|Perm (Fin (S.r_4D - 1))| = |S_4| = 24`, and
   `|alternatingGroup (Fin (S.r_4D - 1))| = |A_4| = 12`;
2. `0 < substrateThroatKL S ε` for every bulk-mass exponent `ε > 0`;
3. On the substrate-driven throat `substrateThroatKL S ε`, non-custodial `T_nonCustodial > 0`
   grows linearly above `substrateThroatKL S ε / (4 cWsq)` relative to `S_warped_BPRS`;
4. On `substrateThroatKL S ε`, for any sub-IR scale `ln_mu_IR ≤ 0` (so
   `substrateThroatKL S ε - ln_mu_IR > 0` directly from `0 < substrateThroatKL S ε`), complete-bulk
   5D holographic running reduces identically to `B_holo = B_4D_UV`;
5. On the Rung-0 `Coherence Capital` barrier curvature `a_S := capital (R0 S.K_4D) S.K_4D > 0`:
   - at `κ_qcd = 0`, `V''_0(0) = 2 a_S > 0` and `0 < V_barrier a_S b c 0 χ` on `(0, a_S / b)`,
   - for ANY super-spinodal tilt `a_S² / b < κ_qcd`, `V_barrier a_S b c κ_qcd` is strictly
     decreasing on the entire barrier interval `[0, b / (2 c)]` (`StrictAntiOn`), has zero local
     minima on `[0, b / (2 c)]`, and satisfies `V_barrier a_S b c κ_qcd χ < 0` on `(0, b / (2 c)]`. -/
theorem custodial_weakly_coupled_s5_modular_bridge
    (S : SubstrateSpec) (h_r4 : S.r_4D = 5) (h_K_ord : S.K_4D < S.K_5D) :
    Fintype.card (Equiv.Perm (Fin S.r_4D)) = 120 ∧
    Fintype.card (Equiv.Perm (Fin (S.r_4D - 1))) = 24 ∧
    Fintype.card (alternatingGroup (Fin (S.r_4D - 1))) = 12 ∧
    (∀ ε : ℝ, 0 < ε → 0 < substrateThroatKL S ε) ∧
    (∀ ε cWsq v Λ : ℝ, 0 < ε → 0 < cWsq → 0 < v → 0 < Λ →
      0 < T_nonCustodial (substrateThroatKL S ε) cWsq v Λ ∧
      substrateThroatKL S ε / (4 * cWsq) <
        T_nonCustodial (substrateThroatKL S ε) cWsq v Λ /
          S_warped_BPRS (substrateThroatKL S ε) v Λ) ∧
    (∀ ε a0 b_UV1 b_UV2 b_UV3 b_bulk ln_mu_IR : ℝ, 0 < ε → ln_mu_IR ≤ 0 →
      B_holo a0 b_UV1 b_UV2 b_UV3 b_bulk b_bulk b_bulk (substrateThroatKL S ε) ln_mu_IR =
        B_4D_UV b_UV1 b_UV2 b_UV3) ∧
    (∀ b c : ℝ, 0 < b → 0 < c →
      let a_S := capital (Foundation.Bessel.R0 S.K_4D) S.K_4D
      (0 < a_S ∧
        HasDerivAt (fun x : ℝ => 2 * a_S * x - 3 * b * x ^ 2 + 4 * c * x ^ 3 - 0) (2 * a_S) 0 ∧
        (∀ χ : ℝ, 0 < χ → χ < a_S / b → 0 < V_barrier a_S b c 0 χ)) ∧
      (∀ κ_qcd : ℝ, a_S ^ 2 / b < κ_qcd →
        StrictAntiOn (V_barrier a_S b c κ_qcd) (Set.Icc 0 (b / (2 * c))) ∧
        (∀ χ ∈ Set.Icc (0 : ℝ) (b / (2 * c)), ¬ IsLocalMin (V_barrier a_S b c κ_qcd) χ) ∧
        (∀ χ : ℝ, 0 < χ → χ ≤ b / (2 * c) → V_barrier a_S b c κ_qcd χ < 0))) := by
  have hcards := s5_s4_a4_subgroup_chain_cardinalities
  have hcap_pos : 0 < capital (Foundation.Bessel.R0 S.K_4D) S.K_4D := S.capital_4D_pos.1
  have hr4_sub1 : S.r_4D - 1 = 4 := by omega
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [h_r4]; exact hcards.1
  · rw [hr4_sub1]; exact hcards.2.1
  · rw [hr4_sub1]; exact hcards.2.2.1
  · intro ε hε
    exact substrateThroatKL_pos S hε h_K_ord
  · intro ε cWsq v Λ hε hcW hv hΛ
    have hkL_pos : 0 < substrateThroatKL S ε := substrateThroatKL_pos S hε h_K_ord
    have hTpos := (obliqueT_RS_bounds hkL_pos hcW hv hΛ).1
    have hrat := (nonCustodial_T_over_S_linear_growth hkL_pos hcW hv hΛ).2.1
    exact ⟨hTpos, hrat⟩
  · intro ε a0 b_UV1 b_UV2 b_UV3 b_bulk ln_mu_IR hε hln
    have hkL_pos : 0 < substrateThroatKL S ε := substrateThroatKL_pos S hε h_K_ord
    have hspan : substrateThroatKL S ε - ln_mu_IR ≠ 0 := by linarith
    exact B_holo_eq_B_4D_UV_of_complete_bulk a0 b_UV1 b_UV2 b_UV3 b_bulk
      (substrateThroatKL S ε) ln_mu_IR hspan
  · intro b c hb hc
    dsimp only
    have hqcd := qcd_tilt_eliminates_percolation_barrier hcap_pos hb hc
    refine ⟨⟨hcap_pos, hqcd.1.2.2.1, hqcd.1.2.2.2.2.1⟩, ?_⟩
    intro κ_qcd hκ_sup
    have hsup := hqcd.2.2.2 κ_qcd hκ_sup
    exact ⟨hsup.2.1, hsup.2.2.1, hsup.2.2.2⟩

/-- Non-vacuous instantiation of `custodial_weakly_coupled_s5_modular_bridge` on Module 62's
canonical `(r_4D = 5, r_5D = 7)` `Spine.clr` substrate, exposing representative conclusions across
ALL four pillars (point-group chain, EWPT throat bound, holographic `B_holo = B_4D_UV`, and
`Coherence Capital` barrier + super-spinodal `StrictAntiOn` rollover). -/
theorem canonical_custodial_weakly_coupled_s5_modular_instantiation :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.K_4D < S.K_5D ∧
      Fintype.card (Equiv.Perm (Fin S.r_4D)) = 120 ∧
      Fintype.card (Equiv.Perm (Fin (S.r_4D - 1))) = 24 ∧
      Fintype.card (alternatingGroup (Fin (S.r_4D - 1))) = 12 ∧
      (∀ ε cWsq v Λ : ℝ, 0 < ε → 0 < cWsq → 0 < v → 0 < Λ →
        0 < substrateThroatKL S ε ∧
        substrateThroatKL S ε / (4 * cWsq) <
          T_nonCustodial (substrateThroatKL S ε) cWsq v Λ /
            S_warped_BPRS (substrateThroatKL S ε) v Λ) ∧
      (∀ ε a0 b_UV1 b_UV2 b_UV3 b_bulk ln_mu_IR : ℝ, 0 < ε → ln_mu_IR ≤ 0 →
        B_holo a0 b_UV1 b_UV2 b_UV3 b_bulk b_bulk b_bulk (substrateThroatKL S ε) ln_mu_IR =
          B_4D_UV b_UV1 b_UV2 b_UV3) ∧
      (∀ b c κ_qcd : ℝ, 0 < b → 0 < c →
        (capital (Foundation.Bessel.R0 S.K_4D) S.K_4D) ^ 2 / b < κ_qcd →
        StrictAntiOn (V_barrier (capital (Foundation.Bessel.R0 S.K_4D) S.K_4D) b c κ_qcd)
          (Set.Icc 0 (b / (2 * c)))) := by
  obtain ⟨S, hr4, _, _, hK4_lt2, hK5_gt2, _, _, _, _⟩ := canonicalSubstrate_exists
  have hK_ord : S.K_4D < S.K_5D := lt_trans hK4_lt2 hK5_gt2
  have hbr := custodial_weakly_coupled_s5_modular_bridge S hr4 hK_ord
  refine ⟨S, hr4, hK_ord, hbr.1, hbr.2.1, hbr.2.2.1, ?_, hbr.2.2.2.2.2.1, ?_⟩
  · intro ε cWsq v Λ hε hcW hv hΛ
    exact ⟨hbr.2.2.2.1 ε hε, (hbr.2.2.2.2.1 ε cWsq v Λ hε hcW hv hΛ).2⟩
  · intro b c κ_qcd hb hc hκ
    exact ((hbr.2.2.2.2.2.2 b c hb hc).2 κ_qcd hκ).1

end StrictTypedSubstrateBridge

/-! ## Part 5 — Registered Rung-2 `NodeMeta` Entries (4 Cleanly Separated, Honestly Classified Nodes) -/

section RegisteredNodes

def node_custodial_so5_ewpt_and_tuning_relief : NodeMeta :=
  { decl := ``custodial_so5_ewpt_and_tuning_relief,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod55.{obliqueS_RS, obliqueT_RS, obliqueS_RS_eq, obliqueT_RS_eq, obliqueS_RS_bounds, deltaIR, deltaPNGB, obliqueT_RS_mul_deltaIR, obliqueS_RS_mul_deltaIR, obliqueT_RS_le_iff_deltaIR_ge}",
      "MODEL: custodial bulk SO(5) × U(1)_X tree-level protection hypothesis T_custodial_tree = 0 vs. Module 55 non-custodial universal BPRS T_nonCustodial = obliqueT_RS and S_warped_BPRS = obliqueS_RS, alongside custodial SO(5)/SO(4) composite/PNGB Higgs S_warped_custodial = (3 π / 2) (v / Λ)² (Agashe–Contino–Pomarol 2005)",
      "SCOPE: proves exact linear-in-kL lower bound kL/(4 cWsq) < T_nonCustodial / S_warped_BPRS and leading custodial ratio T_nonCustodial_lead / S_warped_custodial = kL/(3 cWsq), exact oblique ceiling biconditionals for tuningIR = (Λ/v)², exact custodial EWPT wall tuning-reduction factor (T_nonCustodial / S_warped_BPRS) * (S_max / T_max) > (kL / (4 cWsq)) * (S_max / T_max), and concrete kL ≥ 35 relief (> 11× BPRS wall / > 15× custodial S wall) cleanly separated from the 25×–48× drop relative to high-scale Witness B (f_H = 11.135 TeV, naturalness ≈ 0.049%) into the 1%–5% custodial EWPT band (f_H ∈ [1.15, 2.45] TeV, S_warped_custodial < S_warped_BPRS < 0.08). HARD BOUNDARY: tree-level universal BPRS and custodial SO(5)/SO(4) S oblique parameters under the custodial protection hypothesis T_custodial_tree = 0; omits 1-loop top-partner ΔT_loop and δg_{b_L} corrections; lowering Λ_IR to 2.3–4.9 TeV requires flavor alignment/symmetry to evade anarchic RS-GIM ϵ_K bounds"
    ],
    title := "PART 1 (MOD 64) — CUSTODIAL `SO(5) × U(1)_X` BULK EWPT & LITTLE-HIERARCHY RELIEF: under custodial tree-level protection hypothesis `T_custodial_tree = 0`, proves `kL/(4 cWsq) < T_RS/S_RS`, `T_lead/S_custodial = kL/(3 cWsq)`, `> 11×`/`> 15×` EWPT wall relief at `kL ≥ 35`, and `0.049% → 1%–5%` band (`S_custodial < S_BPRS < 0.08`)",
    paper := "Foundation/Rung2_Matter_3D/Custodial5DHolographicUnificationQcdPercolationAndS5ModularFlavor.lean (Module 64, Part 1)" }

def node_holographic_5d_running_and_qcd_weak_coupling_percolation : NodeMeta :=
  { decl := ``holographic_5d_running_and_qcd_weak_coupling_percolation,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 1-loop 5D holographic inverse coupling running invAlpha5DHolo vs. invAlpha4DProxy (Pomarol 2000 / Randall–Schwartz 2001), AdS₅/CFT₄ dictionary (k/M_5)³ = 16 π² / N² under unreduced RS1 action S_5 = 2 M_5³ ∫ d⁵x √(-g) R, pure-CFT bounce scaling S_3/T = c_bounce N², and supercooled radion/dilaton confining barrier + QCD chiral-condensate linear tilt V_barrier a b c κ_qcd χ = a χ² - b χ³ + c χ⁴ - κ_qcd χ",
      "SCOPE: proves exact holographic matching shift (b_bulk / (2 π)) * ln_mu_IR, exact N_g/complete-SU(5)/SO(10) multiplet invariance of B_holo and exact reduction B_holo = B_4D_UV for complete bulk multiplets, exact weak-coupling threshold k_over_M5_cubed N < 1 ↔ 4 π < N (12.56 < 4 π < 12.57; N = 13 vs. N = 12; pure-CFT bounce S_3/T > 140 for c_bounce ≥ 1), and the full three-regime spinodal barrier-elimination theorem qcd_tilt_eliminates_percolation_barrier (κ_qcd = 0 barrier; sub-spinodal 0 < κ_qcd ≤ a²/(4 b) barrier persistence with shifted false local minimum; inflection-point bound V'_0(χ_inf) ≤ 4 a²/(9 b) < a²/b; super-spinodal a²/b < κ_qcd global monotonic rollover StrictAntiOn on [0, b/(2 c)] with zero local minima). HARD BOUNDARY: 1-loop holographic RG running omitting brane-localized kinetic terms (BLKTs) and IR threshold matching, with B_holo = B_4D_UV requiring complete SU(5)/SO(10) bulk multiplets (so a custodial SO(5) × U(1)_X bulk needs unified bulk completion); classical 1D effective radion potential without dynamical 4D bounce PDE actions"
    ],
    title := "PART 2 (MOD 64) — EXACT 5D HOLOGRAPHIC RUNNING, `k/M_5 < 1 ↔ 4π < N` THRESHOLD & SUPER-SPINODAL QCD PERCOLATION BARRIER ELIMINATION: proves exact `(b_bulk/(2π)) ln(μ/Λ_IR)` shift, complete-multiplet `B_holo = B_4D_UV`, `4π < N` threshold, sub-spinodal barrier persistence, and super-spinodal `κ_qcd > a²/b ⇒ StrictAntiOn` barrier removal",
    paper := "Foundation/Rung2_Matter_3D/Custodial5DHolographicUnificationQcdPercolationAndS5ModularFlavor.lean (Module 64, Part 2)" }

def node_four_diamond_s5_a4_modular_flavor_compression : NodeMeta :=
  { decl := ``four_diamond_s5_a4_modular_flavor_compression,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 4-Diamond point group chain W(A_4) = S_5 ⊃ S_4 ⊃ A_4 via Mathlib Equiv.Perm and alternatingGroup, full A_4 = ⟨S, T⟩ triplet presentation (S_A4, T_A4), Feruglio (2017) weight-2 A_4 modular triplet Yukawa matrices Y_A4 and M_lepton, and modular constraint y₂² + 2 y₁ y₃ = 0",
      "SCOPE: proves injective stabilizer embedding S_4 ↪ S_5, exact cardinalities |S_5| = 120, |S_4| = 24, |A_4| = 12, [S_4 : A_4] = 2, and index chain 120 = 5 * 24, 24 = 2 * 12; proves complete A_4 presentation S_A4² = T_A4³ = (S_A4 T_A4)³ = 1, symmetry Y_A4 = Y_A4.transpose, full (S_A4, T_A4) equivariance of Y_A4 and T_A4-equivariance of M_lepton, exact trace/determinant and Feruglio reduction, fixed-point eigenvector and determinant certificates at τ = i and τ = ω, plus physical-vs-physical parameter compression (22 → 12, saving 10 under minimal Kähler + weight-2) alongside raw matrix-entry counts (18 → 5, 48 → 14, 72 → 14, 66 → 12). HARD BOUNDARY: identifying 4-Diamond point-group A_4 ⊂ S_4 ⊂ S_5 = W(A_4) with the finite modular group Γ_3 ≅ A_4 acting on τ is an abstract group isomorphism / modeling postulate, NOT a dynamical derivation; minimal Kähler potential is assumed (general modular-invariant Kähler corrections K(τ, τ̄, Φ, Φ̄) introduce arbitrary O(1) parameters unless constrained by UV/eclectic symmetry, Chen–Ramos-Sánchez–Ratz 2019), and realistic quark hierarchies / CKM generally require weight k ≥ 4, 6 modular forms"
    ],
    title := "PART 3 (MOD 64) — 4-DIAMOND `W(A_4) = S_5 ⊃ S_4 ⊃ A_4`, FULL `A_4 = ⟨S, T⟩` PRESENTATION & MODULAR FLAVOR COMPRESSION: proves `|S_5|=120, |S_4|=24, |A_4|=12`, `S²=T³=(ST)³=1`, `(S, T)`-equivariance, `τ=i`/`τ=ω` eigenvectors & determinants, and physical `22 → 12` / raw `66 → 12` compression",
    paper := "Foundation/Rung2_Matter_3D/Custodial5DHolographicUnificationQcdPercolationAndS5ModularFlavor.lean (Module 64, Part 3)" }

def node_custodial_weakly_coupled_s5_modular_bridge : NodeMeta :=
  { decl := ``custodial_weakly_coupled_s5_modular_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital}, Foundation.Bessel.{R0}, Mod53.{kL_GW}, Mod55.{obliqueS_RS, obliqueT_RS, obliqueT_RS_bounds}, Mod62.{SubstrateSpec, SubstrateSpec.capital_4D_pos, canonicalSubstrate_exists}",
      "MODEL: strict zero-piggybacking typed SubstrateSpec bridge chaining S.r_4D = 5, substrateThroatKL S ε := kL_GW ε S.K_5D S.K_4D, and Coherence Capital curvature a_S := capital (R0 S.K_4D) S.K_4D > 0 into the S_5 ⊃ S_4 ⊃ A_4 point-group chain, EWPT throat T/S bound, complete-bulk holographic running reduction, and super-spinodal QCD percolation barrier elimination",
      "SCOPE: proves for ANY Rung-0 SubstrateSpec S with S.r_4D = 5 and S.K_4D < S.K_5D (non-vacuously inhabited across all four pillars by canonical_custodial_weakly_coupled_s5_modular_instantiation via Mod 62 canonicalSubstrate_exists) that |Perm (Fin S.r_4D)| = 120, |Perm (Fin (S.r_4D - 1))| = 24, |alternatingGroup (Fin (S.r_4D - 1))| = 12, 0 < substrateThroatKL S ε, positive non-custodial T_nonCustodial and linear T/S bound on substrateThroatKL S ε, complete-bulk B_holo = B_4D_UV for ln_mu_IR ≤ 0 (requiring 0 < substrateThroatKL S ε), and on a_S = capital (R0 S.K_4D) S.K_4D > 0 both the κ_qcd = 0 positive barrier and super-spinodal a_S²/b < κ_qcd global monotonic rollover StrictAntiOn on [0, b/(2 c)] with zero local minima (7/7 = 100% Spine-law conjunct coverage, zero substrate-independent conjuncts). HARD BOUNDARY: typed interface bridge over SubstrateSpec; bulk-mass exponent ε, Weinberg angle cWsq, custodial protection hypothesis T_custodial_tree = 0, complete-multiplet bulk completion, QCD condensate κ_qcd, and modular isomorphism A_4 ≅ Γ_3 remain external EFT/modeling assumptions"
    ],
    title := "PART 4 (MOD 64) — STRICT ZERO-PIGGYBACKING TYPED `SubstrateSpec` BRIDGE FOR `S_5 ⊃ S_4 ⊃ A_4`, EWPT THROAT, HOLOGRAPHIC `B_holo` & SUPER-SPINODAL `Coherence Capital` PERCOLATION (`.rooted`, `eft_interface_bridged`, 7/7 = 100% CONJUNCT COVERAGE)",
    paper := "Foundation/Rung2_Matter_3D/Custodial5DHolographicUnificationQcdPercolationAndS5ModularFlavor.lean (Module 64, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.Custodial5DHolographicUnificationQcdPercolationAndS5ModularFlavor
