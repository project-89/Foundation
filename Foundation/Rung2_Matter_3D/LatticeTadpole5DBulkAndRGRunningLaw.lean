/-
Rung 2 (matter / 3D) — LEPAGE–MACKENZIE PLAQUETTE TADPOLE DRESSING, 1-LOOP QED/GUT RG
VACUUM-POLARIZATION SCREENING & FLAT-CUTOFF OBSTRUCTION, AND 5D BULK DIMENSIONAL-REDUCTION
LIFTING ON `SubstrateSpec` (Module 74).

Three surgical analytical laws replacing legacy single-layer / flat-cutoff fine-structure
heuristics with lattice perturbation theory, active RG screening, and 5D bulk reduction:

1. **Part 1 — Lepage–Mackenzie Plaquette Tadpole Dressing & 1-Loop Lattice-to-`MS̄` Shift
   (`root := .mathematics`):**
   - `tadpoleCoupling alpha0 u0 := alpha0 / u0 ^ 4`,
     `tadpoleInvCoupling invAlpha0 u0 := invAlpha0 * u0 ^ 4` (`u_0 = P^{1/4} ∈ (0, 1)`),
     and 1-loop Dashen–Gross shift `msbarInvAlpha invAlpha0 c_shift := invAlpha0 - c_shift`.
   - Proves exact reciprocal consistency, strict anti-screening (`α_0 < α_V`, `1 / α_V < 1 / α_0`,
     exact ratio `u_0⁴ < 1`), multiplicative-to-additive equivalence, strict APE/gauge-smoothing
     monotonicity (`0 < u_raw < u_smear < 1`), and exact 1-loop perturbative validity
     `0 < msbarInvAlpha invAlpha0 c_shift ↔ c_shift < invAlpha0` with single-layer breakdown
     (`invAlpha0 ≤ 7.78 ∧ 8 < c_shift ⟹ msbarInvAlpha < 0`).
   - **HARD BOUNDARY:** Pure algebraic/order laws for tadpole resummation and 1-loop additive
     matching; does not compute Monte Carlo plaquettes `u_0⁴` or higher-loop lattice beta functions.

2. **Part 2 — 1-Loop RG Vacuum-Polarization Screening & Quantitative Flat-Cutoff Obstruction
   (`root := .mathematics`):**
   - `rgInvAlpha invAlphaHigh b_coeff Q_high Q_low := invAlphaHigh + (b_coeff / (2 * π)) * log (Q_high / Q_low)`
     and `rgFlatCutoffGap invAlphaHigh invAlphaLowTarget := invAlphaLowTarget - invAlphaHigh`.
   - Proves strict UV-to-IR screening (`b_coeff > 0`, `0 < Q_low < Q_high`), exact RG transitivity
     (`M_GUT → M_Z → m_e`, where 1-loop QED running freezes below the positive electron threshold
     `m_e > 0` to yield the Thomson limit `α(0)`) with strict three-scale ordering, exact
     logarithmic gap-matching equivalence, and formal flat-cutoff obstruction + active-screening
     necessity: freezing `b = 0` (`rgInvAlpha invA_0 0 M_Z Q_match = invA_0`) with
     `|invA_0 - 137.036| < 1` across `0 < Q_match < M_Z` misses `invA_MZ ∈ (127.9, 128.0)` by
     `8 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| < 11` (`> 880 σ` at `σ = 0.009`), and any
     1-loop matching `rgInvAlpha invA_MZ b M_Z Q_match = invA_0` forces strictly `0 < b`.
   - **HARD BOUNDARY:** Certifies 1-loop logarithmic running algebra and the numerical separation
     between `α⁻¹(0) ≈ 137.036` and `α⁻¹(M_Z) ∈ (127.9, 128.0)`; does not evaluate hadronic
     dispersion integrals `Δα_had^(5)(M_Z)` or multi-loop threshold corrections.

3. **Part 3 — 5D Bulk Dimensional-Reduction Lifting (`1 / g_{4D}² = N_5 / g_{5D}²`) Anchored to
   `SubstrateSpec` (`root := .rooted`, `eft_interface_bridged`, 100% `S`-Load-Bearing, ZERO
   Piggybacking):**
   - `bare4DiamondInvAlpha S normRatio := 4 * π * √5 * S.K_5D / normRatio` (`normRatio = 11` for
     `SO(11)`, `10` for `SU(5)`/`SO(10)`), `bulk4DInvAlpha S normRatio N_5 := N_5 * bare`,
     `bulk4DMSbarInvAlpha S normRatio c_shift N_5 := bulk4DInvAlpha - c_shift`, and constructive
     minimum layer threshold `bulkLiftLayers S normRatio target c_shift := ⌊(target + c_shift) / bare⌋ + 1`.
   - Over ANY `S : SubstrateSpec` (`S.r_4D = 5, S.r_5D = 7`, chaining Mod 71 `2.59 < S.K_5D < 2.88`),
     proves: (1) single-layer confining ceiling (`SO(11) ∈ (6, 8) < 24`, `SU(5) ∈ (7, 9) < 24`),
     tadpole ceiling `< 8`, and single-layer breakdown for all `c_shift ≥ 8`; (2) exact minimum
     lifting threshold `target < bulk4DMSbarInvAlpha ↔ bulkLiftLayers ≤ N_5` with exact bare
     `SO(11)` threshold `bulkLiftLayers S 11 24 0 = 4`; (3) concrete `SO(11)` GUT window
     (`N_5 = 5` bare in `(30, 40) ⊂ [24, 42]`, `N_5 = 7` with `c_shift = 12` in `(30, 42) ⊂ (30, 44)`);
     (4) exact `S`-coupled `K_5D` monotonicity; witnessed non-vacuously on `canonicalSubstrate_exists`.
   - **HARD BOUNDARY (`eft_interface_bridged`):** Identifying `bare4DiamondInvAlpha S normRatio`
     (`= 4 π √5 S.K_5D / normRatio`) with the physical bare 5D Wilson inverse gauge coupling
     `α_{0, 5D}^{-1}` and reducing across `N_5` layers (`1 / g_{4D}² = N_5 / g_{5D}²`) is a typed
     bridge postulate; `N_5` (5D slab thickness in lattice units), `normRatio` (gauge normalization
     ratio), and `c_shift` (1-loop Dashen–Gross shift) are external physical/scheme parameters,
     NOT a zero-knob prediction of 5-digit `α_EM(M_Z) = 1 / 127.951`.

HONEST STATUS: `proven`, 3 registered Rung-2 `NodeMeta` records (`Parts 1–2` `root := .mathematics`,
`Part 3` `root := .rooted` / `eft_interface_bridged`, 100% `S`-load-bearing, zero piggybacking;
zero `sorry`, zero custom axioms, zero `native_decide`, zero warnings, zero compiler option
overrides, zero global instances; strictly `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.Validated4DCDTDeSitterDropletQRCAndCovarianceRank

namespace Foundation.Rung2.LatticeTadpole5DBulkAndRGRunningLaw

open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.Validated4DCDTDeSitterDropletQRCAndCovarianceRank
  (validated_cdt_substrate_amos_phase_cds_bridge)

noncomputable section

/-! ## Part 1 — Lepage–Mackenzie Plaquette Tadpole Dressing & 1-Loop Lattice-to-`MS̄` Shift (`root := .mathematics`) -/

section PlaquetteTadpoleDressing

/-- Lepage–Mackenzie tadpole-improved coupling `α_V = α_0 / u_0⁴` (`u_0 = P^{1/4} ∈ (0, 1)`). -/
def tadpoleCoupling (alpha0 u0 : ℝ) : ℝ := alpha0 / u0 ^ 4

/-- Lepage–Mackenzie tadpole-improved inverse coupling `1 / α_V = (1 / α_0) * u_0⁴`. -/
def tadpoleInvCoupling (invAlpha0 u0 : ℝ) : ℝ := invAlpha0 * u0 ^ 4

/-- 1-loop Dashen–Gross lattice-to-`MS̄` shift: `1 / α_{MS̄} = 1 / α_0 - c_shift`. -/
def msbarInvAlpha (invAlpha0 c_shift : ℝ) : ℝ := invAlpha0 - c_shift

/-- For `u_0 ∈ (0, 1)`, the mean plaquette `u_0⁴` lies strictly in `(0, 1)`. -/
lemma pow_four_pos_lt_one {u0 : ℝ} (hu0 : 0 < u0) (hu1 : u0 < 1) :
    0 < u0 ^ 4 ∧ u0 ^ 4 < 1 := by
  refine ⟨pow_pos hu0 4, ?_⟩
  have h1 : u0 ^ 4 < 1 ^ 4 := pow_lt_pow_left₀ hu1 hu0.le (by norm_num)
  simpa using h1

/-- Exact reciprocal consistency: `tadpoleInvCoupling (1 / alpha0) u0 = 1 / tadpoleCoupling alpha0 u0`. -/
lemma tadpoleInvCoupling_reciprocal {alpha0 u0 : ℝ} (ha : alpha0 ≠ 0) (hu : u0 ≠ 0) :
    tadpoleInvCoupling (1 / alpha0) u0 = 1 / tadpoleCoupling alpha0 u0 := by
  unfold tadpoleInvCoupling tadpoleCoupling
  have hu4 : u0 ^ 4 ≠ 0 := pow_ne_zero 4 hu
  field_simp [ha, hu4]

/-- Strict anti-screening direction of Lepage–Mackenzie lattice tadpoles for `0 < u_0 < 1`. -/
lemma tadpole_anti_screening {alpha0 invAlpha0 u0 : ℝ}
    (ha : 0 < alpha0) (hinv : 0 < invAlpha0) (hu0 : 0 < u0) (hu1 : u0 < 1) :
    alpha0 < tadpoleCoupling alpha0 u0 ∧
    tadpoleInvCoupling (1 / alpha0) u0 < 1 / alpha0 ∧
    tadpoleInvCoupling (1 / alpha0) u0 / (1 / alpha0) = u0 ^ 4 ∧
    tadpoleInvCoupling invAlpha0 u0 < invAlpha0 ∧
    tadpoleInvCoupling invAlpha0 u0 =
      msbarInvAlpha invAlpha0 (invAlpha0 * (1 - u0 ^ 4)) := by
  obtain ⟨hu4_pos, hu4_lt1⟩ := pow_four_pos_lt_one hu0 hu1
  have hinv_a_pos : 0 < 1 / alpha0 := one_div_pos.mpr ha
  have h_gt : alpha0 < tadpoleCoupling alpha0 u0 := by
    unfold tadpoleCoupling
    rw [lt_div_iff₀ hu4_pos]
    nlinarith
  have h_lt_inv : tadpoleInvCoupling (1 / alpha0) u0 < 1 / alpha0 := by
    unfold tadpoleInvCoupling
    nlinarith
  have h_ratio : tadpoleInvCoupling (1 / alpha0) u0 / (1 / alpha0) = u0 ^ 4 := by
    unfold tadpoleInvCoupling
    exact mul_div_cancel_left₀ (u0 ^ 4) hinv_a_pos.ne'
  have h_lt_gen : tadpoleInvCoupling invAlpha0 u0 < invAlpha0 := by
    unfold tadpoleInvCoupling
    nlinarith
  have h_msbar : tadpoleInvCoupling invAlpha0 u0 =
      msbarInvAlpha invAlpha0 (invAlpha0 * (1 - u0 ^ 4)) := by
    unfold tadpoleInvCoupling msbarInvAlpha
    ring
  exact ⟨h_gt, h_lt_inv, h_ratio, h_lt_gen, h_msbar⟩

/-- Strict monotonicity under APE / gauge-link smoothing (`0 < u_raw < u_smear < 1`). -/
lemma tadpole_smearing_strictMono {alpha0 invAlpha0 u_raw u_smear : ℝ}
    (ha : 0 < alpha0) (hinv : 0 < invAlpha0)
    (hraw : 0 < u_raw) (hord : u_raw < u_smear) (hsmear : u_smear < 1) :
    u_raw ^ 4 < u_smear ^ 4 ∧
    alpha0 < tadpoleCoupling alpha0 u_smear ∧
    tadpoleCoupling alpha0 u_smear < tadpoleCoupling alpha0 u_raw ∧
    tadpoleInvCoupling invAlpha0 u_raw < tadpoleInvCoupling invAlpha0 u_smear ∧
    tadpoleInvCoupling invAlpha0 u_smear < invAlpha0 := by
  have hsm_pos : 0 < u_smear := lt_trans hraw hord
  have hp4 : u_raw ^ 4 < u_smear ^ 4 := pow_lt_pow_left₀ hord hraw.le (by norm_num)
  have hraw4_pos : 0 < u_raw ^ 4 := pow_pos hraw 4
  have hsm_anti := tadpole_anti_screening ha hinv hsm_pos hsmear
  have hc_lt : tadpoleCoupling alpha0 u_smear < tadpoleCoupling alpha0 u_raw := by
    unfold tadpoleCoupling
    exact div_lt_div_of_pos_left ha hraw4_pos hp4
  have hinv_lt : tadpoleInvCoupling invAlpha0 u_raw < tadpoleInvCoupling invAlpha0 u_smear := by
    unfold tadpoleInvCoupling
    exact mul_lt_mul_of_pos_left hp4 hinv
  exact ⟨hp4, hsm_anti.1, hc_lt, hinv_lt, hsm_anti.2.2.2.1⟩

/-- Exact 1-loop Dashen–Gross lattice-to-`MS̄` shift law and perturbative breakdown threshold. -/
lemma dashenGross_msbarInvAlpha_law (invAlpha0 c_shift : ℝ) :
    (0 < c_shift → msbarInvAlpha invAlpha0 c_shift < invAlpha0) ∧
    (0 < msbarInvAlpha invAlpha0 c_shift ↔ c_shift < invAlpha0) ∧
    (msbarInvAlpha invAlpha0 c_shift ≤ 0 ↔ invAlpha0 ≤ c_shift) ∧
    (invAlpha0 ≤ 778 / 100 → 8 < c_shift → msbarInvAlpha invAlpha0 c_shift < 0) := by
  unfold msbarInvAlpha
  refine ⟨fun hc => by linarith,
    ⟨fun h => by linarith, fun h => by linarith⟩,
    ⟨fun h => by linarith, fun h => by linarith⟩,
    fun hinv hc => by linarith⟩

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Certifies Lepage–Mackenzie plaquette tadpole dressing (exact reciprocity, strict anti-screening
with ratio `u_0⁴ < 1`, additive equivalence, and APE-smoothing monotonicity) together with the
exact 1-loop Dashen–Gross lattice-to-`MS̄` validity threshold (`0 < msbarInvAlpha ↔ c_shift < invAlpha0`)
and single-layer breakdown (`invAlpha0 ≤ 7.78 ∧ 8 < c_shift ⟹ msbarInvAlpha < 0`).

**HARD BOUNDARY:** Algebraic/order laws for tadpole resummation and 1-loop additive matching only;
does not compute Monte Carlo plaquettes `u_0⁴` or multi-loop lattice beta functions. -/
theorem lattice_tadpole_dressing_and_msbar_shift_law :
    (∀ alpha0 invAlpha0 u0 : ℝ, 0 < alpha0 → 0 < invAlpha0 → 0 < u0 → u0 < 1 →
      tadpoleInvCoupling (1 / alpha0) u0 = 1 / tadpoleCoupling alpha0 u0 ∧
      0 < u0 ^ 4 ∧ u0 ^ 4 < 1 ∧
      alpha0 < tadpoleCoupling alpha0 u0 ∧
      tadpoleInvCoupling (1 / alpha0) u0 < 1 / alpha0 ∧
      tadpoleInvCoupling (1 / alpha0) u0 / (1 / alpha0) = u0 ^ 4 ∧
      tadpoleInvCoupling invAlpha0 u0 < invAlpha0 ∧
      tadpoleInvCoupling invAlpha0 u0 =
        msbarInvAlpha invAlpha0 (invAlpha0 * (1 - u0 ^ 4))) ∧
    (∀ alpha0 invAlpha0 u_raw u_smear : ℝ,
      0 < alpha0 → 0 < invAlpha0 → 0 < u_raw → u_raw < u_smear → u_smear < 1 →
      alpha0 < tadpoleCoupling alpha0 u_smear ∧
      tadpoleCoupling alpha0 u_smear < tadpoleCoupling alpha0 u_raw ∧
      tadpoleInvCoupling invAlpha0 u_raw < tadpoleInvCoupling invAlpha0 u_smear ∧
      tadpoleInvCoupling invAlpha0 u_smear < invAlpha0) ∧
    (∀ invAlpha0 c_shift : ℝ,
      (0 < c_shift → msbarInvAlpha invAlpha0 c_shift < invAlpha0) ∧
      (0 < msbarInvAlpha invAlpha0 c_shift ↔ c_shift < invAlpha0) ∧
      (msbarInvAlpha invAlpha0 c_shift ≤ 0 ↔ invAlpha0 ≤ c_shift) ∧
      (invAlpha0 ≤ 778 / 100 → 8 < c_shift → msbarInvAlpha invAlpha0 c_shift < 0)) := by
  refine ⟨?_, ?_, dashenGross_msbarInvAlpha_law⟩
  · intro alpha0 invAlpha0 u0 ha hinv hu0 hu1
    have hrec := tadpoleInvCoupling_reciprocal ha.ne' hu0.ne'
    obtain ⟨hu4_pos, hu4_lt1⟩ := pow_four_pos_lt_one hu0 hu1
    obtain ⟨h1, h2, h3, h4, h5⟩ := tadpole_anti_screening ha hinv hu0 hu1
    exact ⟨hrec, hu4_pos, hu4_lt1, h1, h2, h3, h4, h5⟩
  · intro alpha0 invAlpha0 u_raw u_smear ha hinv hraw hord hsmear
    obtain ⟨_, h1, h2, h3, h4⟩ := tadpole_smearing_strictMono ha hinv hraw hord hsmear
    exact ⟨h1, h2, h3, h4⟩

end PlaquetteTadpoleDressing

/-! ## Part 2 — 1-Loop RG Vacuum-Polarization Screening & Quantitative Flat-Cutoff Obstruction (`root := .mathematics`) -/

section RGScreeningAndFlatCutoffObstruction

/-- 1-loop QED/abelian vacuum-polarization RG running from UV scale `Q_high` down to IR `Q_low`:
`1 / α(Q_low) = 1 / α(Q_high) + (b_coeff / (2 π)) * log (Q_high / Q_low)`. -/
def rgInvAlpha (invAlphaHigh b_coeff Q_high Q_low : ℝ) : ℝ :=
  invAlphaHigh + (b_coeff / (2 * Real.pi)) * Real.log (Q_high / Q_low)

/-- Flat-cutoff inverse-coupling discrepancy: `Δ(1 / α) = invAlphaLowTarget - invAlphaHigh`. -/
def rgFlatCutoffGap (invAlphaHigh invAlphaLowTarget : ℝ) : ℝ := invAlphaLowTarget - invAlphaHigh

/-- Flat-cutoff (`b = 0`) freezing identity: zero screening leaves `1 / α` frozen across scales. -/
lemma rgInvAlpha_flat_cutoff (invA Q_high Q_low : ℝ) :
    rgInvAlpha invA 0 Q_high Q_low = invA := by
  unfold rgInvAlpha
  ring

/-- Equal-scale RG identity (`rgInvAlpha invA b Q Q = invA` for `Q > 0`). -/
lemma rgInvAlpha_self (invAlphaHigh b_coeff Q : ℝ) (hQ : 0 < Q) :
    rgInvAlpha invAlphaHigh b_coeff Q Q = invAlphaHigh := by
  unfold rgInvAlpha
  rw [div_self hQ.ne', Real.log_one, mul_zero, add_zero]

/-- Strict UV-to-IR vacuum-polarization screening (`b_coeff > 0`, `0 < Q_low < Q_high`). -/
lemma rgInvAlpha_screening_strict {invAlphaHigh b_coeff Q_high Q_low : ℝ}
    (hb : 0 < b_coeff) (hQl : 0 < Q_low) (hord : Q_low < Q_high) :
    invAlphaHigh < rgInvAlpha invAlphaHigh b_coeff Q_high Q_low := by
  unfold rgInvAlpha
  have hrat : 1 < Q_high / Q_low := (one_lt_div hQl).mpr hord
  have hlog : 0 < Real.log (Q_high / Q_low) := Real.log_pos hrat
  have hcoef : 0 < b_coeff / (2 * Real.pi) :=
    div_pos hb (mul_pos (by norm_num) Real.pi_pos)
  linarith [mul_pos hcoef hlog]

/-- Exact 1-loop RG transitivity (group composition law across arbitrary positive scales
`Q_3 → Q_2 → Q_1`, e.g. `M_GUT → M_Z → m_e`, where 1-loop QED running freezes below the positive
electron threshold `m_e > 0` to yield the Thomson limit `α(0)`). -/
lemma rgInvAlpha_transitivity (invA b Q1 Q2 Q3 : ℝ)
    (hQ1 : 0 < Q1) (hQ2 : 0 < Q2) (hQ3 : 0 < Q3) :
    rgInvAlpha (rgInvAlpha invA b Q3 Q2) b Q2 Q1 = rgInvAlpha invA b Q3 Q1 := by
  unfold rgInvAlpha
  have h32 : Q3 / Q2 ≠ 0 := (div_pos hQ3 hQ2).ne'
  have h21 : Q2 / Q1 ≠ 0 := (div_pos hQ2 hQ1).ne'
  have hmul : (Q3 / Q2) * (Q2 / Q1) = Q3 / Q1 := by
    field_simp [hQ1.ne', hQ2.ne']
  have hlog : Real.log (Q3 / Q2) + Real.log (Q2 / Q1) = Real.log (Q3 / Q1) := by
    rw [← Real.log_mul h32 h21, hmul]
  calc
    invA + b / (2 * Real.pi) * Real.log (Q3 / Q2) +
        b / (2 * Real.pi) * Real.log (Q2 / Q1)
      = invA + b / (2 * Real.pi) * (Real.log (Q3 / Q2) + Real.log (Q2 / Q1)) := by ring
    _ = invA + b / (2 * Real.pi) * Real.log (Q3 / Q1) := by rw [hlog]

/-- Formal flat-cutoff (`b = 0`) obstruction and active-screening necessity: across any two
positive scales `0 < Q_match < M_Z`, freezing `b = 0` at `|invA_0 - 137.036| < 1` leaves
`rgInvAlpha invA_0 0 M_Z Q_match = invA_0`, missing `invA_MZ ∈ (127.9, 128.0)` by strictly
`8 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| < 11` (`> 880 σ` at `σ = 0.009`), and bridging
`invA_MZ` to `invA_0` via 1-loop running (`rgInvAlpha invA_MZ b M_Z Q_match = invA_0`) strictly
requires positive active vacuum-polarization screening (`0 < b`). -/
lemma rgFlatCutoff_electroweak_obstruction {invA_0 invA_MZ Q_match M_Z : ℝ}
    (hQm : 0 < Q_match) (hord : Q_match < M_Z)
    (h0 : |invA_0 - 137036 / 1000| < 1)
    (hMZ_lo : 1279 / 10 < invA_MZ) (hMZ_hi : invA_MZ < 128) :
    rgInvAlpha invA_0 0 M_Z Q_match = invA_0 ∧
    8 < rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ ∧
    rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ < 11 ∧
    8 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| ∧
    |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| < 11 ∧
    8 < rgFlatCutoffGap invA_MZ invA_0 ∧
    880 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| / (9 / 1000) ∧
    (∀ b : ℝ, rgInvAlpha invA_MZ b M_Z Q_match = invA_0 → 0 < b) := by
  have hflat : rgInvAlpha invA_0 0 M_Z Q_match = invA_0 :=
    rgInvAlpha_flat_cutoff invA_0 M_Z Q_match
  obtain ⟨h0_l, h0_r⟩ := abs_lt.mp h0
  have hdiff_lo : 8 < invA_0 - invA_MZ := by linarith
  have hdiff_hi : invA_0 - invA_MZ < 11 := by linarith
  have habs_eq : |invA_0 - invA_MZ| = invA_0 - invA_MZ := abs_of_pos (by linarith)
  have hsigma : 880 < |invA_0 - invA_MZ| / (9 / 1000) := by
    rw [habs_eq]
    linarith
  have hgap : 8 < rgFlatCutoffGap invA_MZ invA_0 := by
    unfold rgFlatCutoffGap
    exact hdiff_lo
  have hb_pos : ∀ b : ℝ, rgInvAlpha invA_MZ b M_Z Q_match = invA_0 → 0 < b := by
    intro b hbeq
    unfold rgInvAlpha at hbeq
    have hlog : 0 < Real.log (M_Z / Q_match) := Real.log_pos ((one_lt_div hQm).mpr hord)
    have h2pi : 0 < 2 * Real.pi := mul_pos (by norm_num) Real.pi_pos
    by_contra hle
    have hle' : b ≤ 0 := not_lt.mp hle
    have hterm : b / (2 * Real.pi) * Real.log (M_Z / Q_match) ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg (div_nonpos_of_nonpos_of_nonneg hle' h2pi.le) hlog.le
    linarith
  refine ⟨hflat, ?_, ?_, ?_, ?_, hgap, ?_, hb_pos⟩
  · rwa [hflat]
  · rwa [hflat]
  · rw [hflat, habs_eq]; exact hdiff_lo
  · rw [hflat, habs_eq]; exact hdiff_hi
  · rwa [hflat]

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Certifies 1-loop QED/GUT RG screening monotonicity, exact multi-scale transitivity
(`M_GUT → M_Z → m_e`, freezing below the positive electron threshold `m_e > 0` to yield the
Thomson limit `α(0)`), logarithmic gap-matching equivalence, and the formal flat-cutoff (`b = 0`)
obstruction (`8 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| < 11`, `> 880 σ` at `σ = 0.009`)
together with active positive screening necessity (`rgInvAlpha invA_MZ b M_Z Q_match = invA_0 ⇒ 0 < b`).

**HARD BOUNDARY:** Certifies 1-loop logarithmic running algebra and the numerical separation
between `α⁻¹(0) ≈ 137.036` and `α⁻¹(M_Z) ∈ (127.9, 128.0)`; does not evaluate hadronic
dispersion integrals `Δα_had^(5)(M_Z)` or multi-loop threshold corrections. -/
theorem qed_rg_screening_transitivity_and_flat_cutoff_obstruction :
    (∀ invA b Q_low Q_high : ℝ, 0 < b → 0 < Q_low → Q_low < Q_high →
      invA < rgInvAlpha invA b Q_high Q_low ∧
      rgInvAlpha invA b Q_high Q_high = invA) ∧
    (∀ invA b Q1 Q2 Q3 : ℝ, 0 < Q1 → 0 < Q2 → 0 < Q3 →
      rgInvAlpha (rgInvAlpha invA b Q3 Q2) b Q2 Q1 = rgInvAlpha invA b Q3 Q1 ∧
      (0 < b → Q1 < Q2 → Q2 < Q3 →
        invA < rgInvAlpha invA b Q3 Q2 ∧
        rgInvAlpha invA b Q3 Q2 < rgInvAlpha invA b Q3 Q1)) ∧
    (∀ invA b Q_low Q_high invTarget : ℝ,
      rgInvAlpha invA b Q_high Q_low = invTarget ↔
        (b / (2 * Real.pi)) * Real.log (Q_high / Q_low) = rgFlatCutoffGap invA invTarget) ∧
    (∀ invA_0 invA_MZ Q_match M_Z : ℝ,
      0 < Q_match → Q_match < M_Z →
      |invA_0 - 137036 / 1000| < 1 → 1279 / 10 < invA_MZ → invA_MZ < 128 →
      rgInvAlpha invA_0 0 M_Z Q_match = invA_0 ∧
      8 < rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ ∧
      rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ < 11 ∧
      8 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| ∧
      |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| < 11 ∧
      8 < rgFlatCutoffGap invA_MZ invA_0 ∧
      880 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| / (9 / 1000) ∧
      (∀ b : ℝ, rgInvAlpha invA_MZ b M_Z Q_match = invA_0 → 0 < b)) := by
  refine ⟨?_, ?_, ?_, fun _ _ _ _ hQm hord h0 hlo hhi =>
    rgFlatCutoff_electroweak_obstruction hQm hord h0 hlo hhi⟩
  · intro invA b Q_low Q_high hb hQl hord
    exact ⟨rgInvAlpha_screening_strict hb hQl hord,
      rgInvAlpha_self invA b Q_high (lt_trans hQl hord)⟩
  · intro invA b Q1 Q2 Q3 hQ1 hQ2 hQ3
    have htr := rgInvAlpha_transitivity invA b Q1 Q2 Q3 hQ1 hQ2 hQ3
    refine ⟨htr, fun hb h12 h23 => ?_⟩
    have hstep1 := rgInvAlpha_screening_strict (invAlphaHigh := invA) hb hQ2 h23
    have hstep2 := rgInvAlpha_screening_strict
      (invAlphaHigh := rgInvAlpha invA b Q3 Q2) hb hQ1 h12
    rw [htr] at hstep2
    exact ⟨hstep1, hstep2⟩
  · intro invA b Q_low Q_high invTarget
    unfold rgInvAlpha rgFlatCutoffGap
    constructor <;> intro h <;> linarith

end RGScreeningAndFlatCutoffObstruction

/-! ## Part 3 — 5D Bulk Dimensional-Reduction Lifting (`1 / g_{4D}² = N_5 / g_{5D}²`) Anchored to `SubstrateSpec` (`root := .rooted`, `eft_interface_bridged`, 100% `S`-Load-Bearing, ZERO Piggybacking) -/

section Bulk5DDimensionalReductionBridge

/-- Bare single-layer 4-Diamond Wilson inverse coupling anchored to `S.K_5D`:
`α_{0, 5D}^{-1}(S, normRatio) = 4 π √5 * S.K_5D / normRatio` (`normRatio = 11` for `SO(11)`,
`10` for `SU(5)`/`SO(10)`). -/
def bare4DiamondInvAlpha (S : SubstrateSpec) (normRatio : ℝ) : ℝ :=
  4 * Real.pi * Real.sqrt 5 * S.K_5D / normRatio

/-- 5D bulk dimensional reduction across `N_5 : ℕ` fifth-dimensional lattice layers
(`1 / g_{4D}² = N_5 / g_{5D}²`). -/
def bulk4DInvAlpha (S : SubstrateSpec) (normRatio : ℝ) (N_5 : ℕ) : ℝ :=
  (N_5 : ℝ) * bare4DiamondInvAlpha S normRatio

/-- 1-loop `MS̄`-shifted 4D GUT inverse coupling after 5D bulk reduction across `N_5` layers. -/
def bulk4DMSbarInvAlpha (S : SubstrateSpec) (normRatio c_shift : ℝ) (N_5 : ℕ) : ℝ := bulk4DInvAlpha S normRatio N_5 - c_shift

/-- Exact continuous 5D slab thickness threshold `(target + c_shift) / bare4DiamondInvAlpha S normRatio`. -/
def bulkLiftThresholdReal (S : SubstrateSpec) (normRatio target c_shift : ℝ) : ℝ := (target + c_shift) / bare4DiamondInvAlpha S normRatio

/-- Exact constructive minimum integer slab thickness `N_5^* ≥ 1` lifting `bulk4DMSbarInvAlpha`
strictly above `target`: `Nat.floor ((target + c_shift) / bare4DiamondInvAlpha S normRatio) + 1`. -/
def bulkLiftLayers (S : SubstrateSpec) (normRatio target c_shift : ℝ) : ℕ := Nat.floor (bulkLiftThresholdReal S normRatio target c_shift) + 1

/-- Tight rational bracket on `√5`: `2.236 < √5 < 2.237`. -/
lemma sqrt_five_bounds :
    (2236 / 1000 : ℝ) < Real.sqrt 5 ∧ Real.sqrt 5 < 2237 / 1000 := by
  have hsq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hpos : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  constructor <;> nlinarith

/-- Positivity of `bare4DiamondInvAlpha S normRatio` for every `S : SubstrateSpec`, `normRatio > 0`. -/
lemma bare4DiamondInvAlpha_pos (S : SubstrateSpec) {normRatio : ℝ} (hn : 0 < normRatio) :
    0 < bare4DiamondInvAlpha S normRatio := by
  unfold bare4DiamondInvAlpha
  have hs5 : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  exact div_pos (mul_pos (mul_pos (mul_pos (by norm_num) Real.pi_pos) hs5) S.h_K5_pos) hn

/-- Exact single-layer identity: `bulk4DInvAlpha S normRatio 1 = bare4DiamondInvAlpha S normRatio`. -/
lemma bulk4DInvAlpha_one (S : SubstrateSpec) (normRatio : ℝ) :
    bulk4DInvAlpha S normRatio 1 = bare4DiamondInvAlpha S normRatio := by
  unfold bulk4DInvAlpha
  simp

/-- Exact constructive 5D bulk lifting threshold & minimality biconditional on ANY `S : SubstrateSpec`:
`bulkLiftLayers S normRatio target c_shift ≥ 1` is the unique minimum integer layer count
achieving `target < bulk4DMSbarInvAlpha S normRatio c_shift N_5`. -/
lemma bulkLiftLayers_exact_iff (S : SubstrateSpec) {normRatio target c_shift : ℝ}
    (hn : 0 < normRatio) (ht : 0 < target) (hc : 0 ≤ c_shift) :
    1 ≤ bulkLiftLayers S normRatio target c_shift ∧
    target < bulk4DMSbarInvAlpha S normRatio c_shift
      (bulkLiftLayers S normRatio target c_shift) ∧
    (∀ N_5 : ℕ,
      target < bulk4DMSbarInvAlpha S normRatio c_shift N_5 ↔
        bulkLiftLayers S normRatio target c_shift ≤ N_5) := by
  have ha_pos : 0 < bare4DiamondInvAlpha S normRatio := bare4DiamondInvAlpha_pos S hn
  have hx_nonneg : 0 ≤ bulkLiftThresholdReal S normRatio target c_shift := by
    unfold bulkLiftThresholdReal
    exact div_nonneg (by linarith) ha_pos.le
  have hiff : ∀ N_5 : ℕ,
      target < bulk4DMSbarInvAlpha S normRatio c_shift N_5 ↔
        bulkLiftLayers S normRatio target c_shift ≤ N_5 := by
    intro N_5
    unfold bulk4DMSbarInvAlpha bulk4DInvAlpha bulkLiftLayers bulkLiftThresholdReal
    have hstep1 :
        target < (N_5 : ℝ) * bare4DiamondInvAlpha S normRatio - c_shift ↔
          (target + c_shift) / bare4DiamondInvAlpha S normRatio < (N_5 : ℝ) := by
      rw [div_lt_iff₀ ha_pos]
      constructor <;> intro h <;> linarith
    rw [hstep1]
    set x : ℝ := (target + c_shift) / bare4DiamondInvAlpha S normRatio
    constructor
    · intro hx_lt
      by_contra hnot
      have hle_nat : N_5 ≤ Nat.floor x := Nat.lt_succ_iff.mp (Nat.not_le.mp hnot)
      have hle_real : (N_5 : ℝ) ≤ (Nat.floor x : ℝ) := Nat.cast_le.mpr hle_nat
      have hfl_le : (Nat.floor x : ℝ) ≤ x := Nat.floor_le hx_nonneg
      linarith
    · intro hle
      have hlt_fl : x < (Nat.floor x : ℝ) + 1 := Nat.lt_floor_add_one x
      have hcast : ((Nat.floor x + 1 : ℕ) : ℝ) ≤ (N_5 : ℝ) := Nat.cast_le.mpr hle
      push_cast at hcast
      linarith
  have hge1 : 1 ≤ bulkLiftLayers S normRatio target c_shift := by
    unfold bulkLiftLayers
    omega
  exact ⟨hge1, (hiff _).mpr le_rfl, hiff⟩

/-- Exact `K_5D`-monotonicity across substrates: larger `S.K_5D` strictly raises
`bare4DiamondInvAlpha` and `bulk4DInvAlpha` (`1 ≤ N_5`), strictly lowers the continuous
threshold `bulkLiftThresholdReal`, and monotonically lowers the integer layer count `bulkLiftLayers`. -/
lemma bulk4DInvAlpha_strictMono_K5D {S₁ S₂ : SubstrateSpec}
    (hK : S₁.K_5D < S₂.K_5D) {normRatio : ℝ} (hn : 0 < normRatio) :
    bare4DiamondInvAlpha S₁ normRatio < bare4DiamondInvAlpha S₂ normRatio ∧
    (∀ N_5 : ℕ, 1 ≤ N_5 →
      bulk4DInvAlpha S₁ normRatio N_5 < bulk4DInvAlpha S₂ normRatio N_5) ∧
    (∀ target c_shift : ℝ, 0 < target → 0 ≤ c_shift →
      bulkLiftThresholdReal S₂ normRatio target c_shift <
        bulkLiftThresholdReal S₁ normRatio target c_shift ∧
      bulkLiftLayers S₂ normRatio target c_shift ≤
        bulkLiftLayers S₁ normRatio target c_shift) := by
  have hc_pos : 0 < 4 * Real.pi * Real.sqrt 5 :=
    mul_pos (mul_pos (by norm_num) Real.pi_pos) (Real.sqrt_pos.mpr (by norm_num))
  have hbare : bare4DiamondInvAlpha S₁ normRatio < bare4DiamondInvAlpha S₂ normRatio := by
    unfold bare4DiamondInvAlpha
    exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_left hK hc_pos) hn
  have hbulk : ∀ N_5 : ℕ, 1 ≤ N_5 →
      bulk4DInvAlpha S₁ normRatio N_5 < bulk4DInvAlpha S₂ normRatio N_5 := by
    intro N_5 hN
    unfold bulk4DInvAlpha
    have hNpos : (0 : ℝ) < (N_5 : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hN)
    exact mul_lt_mul_of_pos_left hbare hNpos
  have hthr : ∀ target c_shift : ℝ, 0 < target → 0 ≤ c_shift →
      bulkLiftThresholdReal S₂ normRatio target c_shift <
        bulkLiftThresholdReal S₁ normRatio target c_shift ∧
      bulkLiftLayers S₂ normRatio target c_shift ≤
        bulkLiftLayers S₁ normRatio target c_shift := by
    intro target c_shift ht hc
    have ha1 : 0 < bare4DiamondInvAlpha S₁ normRatio := bare4DiamondInvAlpha_pos S₁ hn
    have hreal : bulkLiftThresholdReal S₂ normRatio target c_shift <
        bulkLiftThresholdReal S₁ normRatio target c_shift := by
      unfold bulkLiftThresholdReal
      exact div_lt_div_of_pos_left (by linarith) ha1 hbare
    exact ⟨hreal, Nat.add_le_add_right (Nat.floor_mono hreal.le) 1⟩
  exact ⟨hbare, hbulk, hthr⟩

/-- **Part 3 Headline Bridge Theorem (`root := .rooted`, `eft_interface_bridged`, 100% Genuine
`S`-Load-Bearing Coverage, ZERO Piggybacking):**
Parametrically over ANY Rung-0 `S : SubstrateSpec` with `S.r_4D = 5` and `S.r_5D = 7`:
1. Mod 71 Amos–Riccati 5D equilibrium bracket `259 / 100 < S.K_5D < 288 / 100`;
2. Single-layer confining ceiling (`6 < bare4DiamondInvAlpha S 11 < 8 < 24`,
   `7 < bare4DiamondInvAlpha S 10 < 9 < 24`), tadpole ceiling `< 8`, and single-layer breakdown
   `bulk4DMSbarInvAlpha S 11 c_shift 1 < 0` for every 1-loop shift `c_shift ≥ 8`;
3. Constructive 5D bulk lifting threshold & minimality biconditional on `S`, pinning the exact
   bare `SO(11)` GUT threshold to `bulkLiftLayers S 11 24 0 = 4`;
4. Concrete `SO(11)` 5D bulk GUT window on `S`: bare `N_5 = 5` in `(30, 40) ⊂ [24, 42]`, and
   1-loop shifted `N_5 = 7` with `c_shift = 12` in `(30, 42) ⊂ (30, 44)`;
5. Exact `S`-coupled `K_5D` monotonicity raising `bulk4DInvAlpha` and lowering slab thickness.

**HARD BOUNDARY (`eft_interface_bridged`):** Identifying `bare4DiamondInvAlpha S normRatio`
(`= 4 π √5 S.K_5D / normRatio`) with the physical bare 5D Wilson inverse gauge coupling
`α_{0, 5D}^{-1}` and reducing across `N_5` layers (`1 / g_{4D}² = N_5 / g_{5D}²`) is a typed
bridge postulate; `N_5` (5D slab thickness in lattice units), `normRatio` (gauge normalization
ratio), and `c_shift` (1-loop Dashen–Gross shift) are external physical/scheme parameters,
NOT a zero-knob prediction of 5-digit `α_EM(M_Z) = 1 / 127.951`. -/
theorem lattice_5d_bulk_lifting_substrate_bridge
    (S : SubstrateSpec) (h_r4 : S.r_4D = 5) (h_r5 : S.r_5D = 7) :
    -- (1) Exact Mod 71 Amos–Riccati 5D equilibrium bracket on S
    ((259 / 100 : ℝ) < S.K_5D ∧ S.K_5D < 288 / 100) ∧
    -- (2) Single-layer confining ceiling & perturbative breakdown on S
    ((6 : ℝ) < bare4DiamondInvAlpha S 11 ∧ bare4DiamondInvAlpha S 11 < 8 ∧
      bare4DiamondInvAlpha S 11 < 24 ∧
      (7 : ℝ) < bare4DiamondInvAlpha S 10 ∧ bare4DiamondInvAlpha S 10 < 9 ∧
      bare4DiamondInvAlpha S 10 < 24 ∧
      (∀ u0 : ℝ, 0 < u0 → u0 < 1 →
        0 < tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 ∧
        tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 < bare4DiamondInvAlpha S 11 ∧
        tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 < 8) ∧
      (∀ c_shift : ℝ, 8 ≤ c_shift → bulk4DMSbarInvAlpha S 11 c_shift 1 < 0)) ∧
    -- (3) Exact constructive 5D bulk lifting threshold, minimality & bare SO(11) N_5* = 4
    ((∀ normRatio target c_shift : ℝ, 0 < normRatio → 0 < target → 0 ≤ c_shift →
        1 ≤ bulkLiftLayers S normRatio target c_shift ∧
        target < bulk4DMSbarInvAlpha S normRatio c_shift
          (bulkLiftLayers S normRatio target c_shift) ∧
        (∀ N_5 : ℕ,
          target < bulk4DMSbarInvAlpha S normRatio c_shift N_5 ↔
            bulkLiftLayers S normRatio target c_shift ≤ N_5)) ∧
      bulkLiftLayers S 11 24 0 = 4) ∧
    -- (4) Concrete SO(11) 5D bulk GUT window on S (N_5 = 5 bare; N_5 = 7, c_shift = 12)
    ((30 : ℝ) < bulk4DInvAlpha S 11 5 ∧ bulk4DInvAlpha S 11 5 < 40 ∧
      (30 : ℝ) < bulk4DMSbarInvAlpha S 11 12 7 ∧
      bulk4DMSbarInvAlpha S 11 12 7 < 42 ∧
      bulk4DMSbarInvAlpha S 11 12 7 < 44) ∧
    -- (5) Exact S-coupled K_5D monotonicity
    (∀ S' : SubstrateSpec, S.K_5D < S'.K_5D → ∀ normRatio : ℝ, 0 < normRatio →
      bare4DiamondInvAlpha S normRatio < bare4DiamondInvAlpha S' normRatio ∧
      (∀ N_5 : ℕ, 1 ≤ N_5 →
        bulk4DInvAlpha S normRatio N_5 < bulk4DInvAlpha S' normRatio N_5) ∧
      (∀ target c_shift : ℝ, 0 < target → 0 ≤ c_shift →
        bulkLiftThresholdReal S' normRatio target c_shift <
          bulkLiftThresholdReal S normRatio target c_shift ∧
        bulkLiftLayers S' normRatio target c_shift ≤
          bulkLiftLayers S normRatio target c_shift)) := by
  have hmod71 := validated_cdt_substrate_amos_phase_cds_bridge S h_r4 h_r5
  have hK5_lo : (259 / 100 : ℝ) < S.K_5D := hmod71.1.2.2.2.2.2.2.1
  have hK5_hi : S.K_5D < 288 / 100 := hmod71.1.2.2.2.2.2.2.2.1
  clear hmod71
  have hpi_lo : (314 / 100 : ℝ) < Real.pi := by linarith only [Real.pi_gt_d2]
  have hpi_hi : Real.pi < 315 / 100 := by linarith only [Real.pi_lt_d2]
  obtain ⟨hs5_lo, hs5_hi⟩ := sqrt_five_bounds
  have hprod_lo : (727 / 10 : ℝ) < 4 * Real.pi * Real.sqrt 5 * S.K_5D := by
    have h1 : (4 * (314 / 100) * (2236 / 1000) : ℝ) < 4 * Real.pi * Real.sqrt 5 := by
      nlinarith only [hpi_lo, hs5_lo]
    nlinarith only [h1, hK5_lo]
  have hprod_hi : 4 * Real.pi * Real.sqrt 5 * S.K_5D < 812 / 10 := by
    have h1 : 4 * Real.pi * Real.sqrt 5 < 4 * (315 / 100) * (2237 / 1000) := by
      nlinarith only [hpi_hi, hs5_hi, Real.pi_pos, hs5_lo]
    nlinarith only [h1, hK5_hi, S.h_K5_pos]
  have h11_lo_tight : (66 / 10 : ℝ) < bare4DiamondInvAlpha S 11 := by
    unfold bare4DiamondInvAlpha; linarith only [hprod_lo]
  have h11_hi_tight : bare4DiamondInvAlpha S 11 < 74 / 10 := by
    unfold bare4DiamondInvAlpha; linarith only [hprod_hi]
  have h11_lo : (6 : ℝ) < bare4DiamondInvAlpha S 11 := by linarith only [h11_lo_tight]
  have h11_hi : bare4DiamondInvAlpha S 11 < 8 := by linarith only [h11_hi_tight]
  have h11_lt24 : bare4DiamondInvAlpha S 11 < 24 := by linarith only [h11_hi]
  have h10_lo : (7 : ℝ) < bare4DiamondInvAlpha S 10 := by
    unfold bare4DiamondInvAlpha; linarith only [hprod_lo]
  have h10_hi : bare4DiamondInvAlpha S 10 < 9 := by
    unfold bare4DiamondInvAlpha; linarith only [hprod_hi]
  have h10_lt24 : bare4DiamondInvAlpha S 10 < 24 := by linarith only [h10_hi]
  have htad11 : ∀ u0 : ℝ, 0 < u0 → u0 < 1 →
      0 < tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 ∧
      tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 < bare4DiamondInvAlpha S 11 ∧
      tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 < 8 := by
    intro u0 hu0 hu1
    have hpos11 : 0 < bare4DiamondInvAlpha S 11 := by linarith only [h11_lo]
    have hlt := (tadpole_anti_screening one_pos hpos11 hu0 hu1).2.2.2.1
    have hpos_tad : 0 < tadpoleInvCoupling (bare4DiamondInvAlpha S 11) u0 := by
      unfold tadpoleInvCoupling
      exact mul_pos hpos11 (pow_pos hu0 4)
    exact ⟨hpos_tad, hlt, lt_trans hlt h11_hi⟩
  have hbreak11 : ∀ c_shift : ℝ, 8 ≤ c_shift → bulk4DMSbarInvAlpha S 11 c_shift 1 < 0 := by
    intro c_shift hc
    unfold bulk4DMSbarInvAlpha
    rw [bulk4DInvAlpha_one]
    linarith only [h11_hi, hc]
  have hN4 : bulkLiftLayers S 11 24 0 = 4 := by
    have hiff := (bulkLiftLayers_exact_iff S (normRatio := 11) (target := 24) (c_shift := 0)
      (by norm_num) (by norm_num) le_rfl).2.2
    have h4_ok : (24 : ℝ) < bulk4DMSbarInvAlpha S 11 0 4 := by
      unfold bulk4DMSbarInvAlpha bulk4DInvAlpha
      norm_num only
      linarith only [h11_lo_tight]
    have h3_no : ¬ ((24 : ℝ) < bulk4DMSbarInvAlpha S 11 0 3) := by
      unfold bulk4DMSbarInvAlpha bulk4DInvAlpha
      norm_num only
      linarith only [h11_hi_tight]
    have hle4 : bulkLiftLayers S 11 24 0 ≤ 4 := (hiff 4).mp h4_ok
    have hgt3 : ¬ (bulkLiftLayers S 11 24 0 ≤ 3) := fun h => h3_no ((hiff 3).mpr h)
    omega
  have h5_lo : (30 : ℝ) < bulk4DInvAlpha S 11 5 := by
    unfold bulk4DInvAlpha; norm_num only; linarith only [h11_lo]
  have h5_hi : bulk4DInvAlpha S 11 5 < 40 := by
    unfold bulk4DInvAlpha; norm_num only; linarith only [h11_hi]
  have h7_lo : (30 : ℝ) < bulk4DMSbarInvAlpha S 11 12 7 := by
    unfold bulk4DMSbarInvAlpha bulk4DInvAlpha; norm_num only; linarith only [h11_lo]
  have h7_hi42 : bulk4DMSbarInvAlpha S 11 12 7 < 42 := by
    unfold bulk4DMSbarInvAlpha bulk4DInvAlpha; norm_num only; linarith only [h11_hi_tight]
  have h7_hi44 : bulk4DMSbarInvAlpha S 11 12 7 < 44 := by linarith only [h7_hi42]
  exact ⟨⟨hK5_lo, hK5_hi⟩,
    ⟨h11_lo, h11_hi, h11_lt24, h10_lo, h10_hi, h10_lt24, htad11, hbreak11⟩,
    ⟨fun normRatio target c_shift hn ht hc => bulkLiftLayers_exact_iff S hn ht hc, hN4⟩,
    ⟨h5_lo, h5_hi, h7_lo, h7_hi42, h7_hi44⟩,
    fun S' hK normRatio hn => bulk4DInvAlpha_strictMono_K5D hK hn⟩

/-- **Non-Vacuous Canonical 5D Bulk Lifting Substrate Instantiation:**
Fires `lattice_5d_bulk_lifting_substrate_bridge` directly on Module 62's canonical
`(r_4D = 5, r_5D = 7)` Rung-0 `Spine.clr` substrate (`canonicalSubstrate_exists`). -/
theorem canonical_lattice_tadpole_5d_bulk_instantiation :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      (259 / 100 : ℝ) < S.K_5D ∧ S.K_5D < 288 / 100 ∧
      (6 : ℝ) < bare4DiamondInvAlpha S 11 ∧ bare4DiamondInvAlpha S 11 < 8 ∧
      (7 : ℝ) < bare4DiamondInvAlpha S 10 ∧ bare4DiamondInvAlpha S 10 < 9 ∧
      bulk4DMSbarInvAlpha S 11 12 1 < 0 ∧
      bulkLiftLayers S 11 24 0 = 4 ∧
      (30 : ℝ) < bulk4DInvAlpha S 11 5 ∧ bulk4DInvAlpha S 11 5 < 40 ∧
      (30 : ℝ) < bulk4DMSbarInvAlpha S 11 12 7 ∧
      bulk4DMSbarInvAlpha S 11 12 7 < 42 ∧
      (∀ normRatio target c_shift : ℝ, 0 < normRatio → 0 < target → 0 ≤ c_shift →
        1 ≤ bulkLiftLayers S normRatio target c_shift ∧
        target < bulk4DMSbarInvAlpha S normRatio c_shift
          (bulkLiftLayers S normRatio target c_shift)) := by
  obtain ⟨S, hr4, hr5, _, _, _, _, _, _, _⟩ := canonicalSubstrate_exists
  have hbr := lattice_5d_bulk_lifting_substrate_bridge S hr4 hr5
  exact ⟨S, hr4, hr5,
    hbr.1.1, hbr.1.2,
    hbr.2.1.1, hbr.2.1.2.1,
    hbr.2.1.2.2.2.1, hbr.2.1.2.2.2.2.1,
    hbr.2.1.2.2.2.2.2.2.2 12 (by norm_num),
    hbr.2.2.1.2,
    hbr.2.2.2.1.1, hbr.2.2.2.1.2.1,
    hbr.2.2.2.1.2.2.1, hbr.2.2.2.1.2.2.2.1,
    fun normRatio target c_shift hn ht hc =>
      let h := hbr.2.2.1.1 normRatio target c_shift hn ht hc
      ⟨h.1, h.2.1⟩⟩

end Bulk5DDimensionalReductionBridge

/-! ## Part 4 — Registered Rung-2 `NodeMeta` Entries (3 Cleanly Separated, Honestly Classified Nodes) -/

section RegisteredNodes

def node_lattice_tadpole_dressing_and_msbar_shift_law : NodeMeta :=
  { decl := ``lattice_tadpole_dressing_and_msbar_shift_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Lepage–Mackenzie plaquette tadpole dressing tadpoleCoupling alpha0 u0 = alpha0 / u0 ^ 4, tadpoleInvCoupling invAlpha0 u0 = invAlpha0 * u0 ^ 4 (u_0 = P^{1/4} ∈ (0, 1)), and 1-loop Dashen–Gross lattice-to-MS̄ shift msbarInvAlpha invAlpha0 c_shift = invAlpha0 - c_shift",
      "SCOPE: proves exact reciprocal consistency tadpoleInvCoupling (1 / alpha0) u0 = 1 / tadpoleCoupling alpha0 u0, strict anti-screening direction (alpha0 < alpha_V, 1/alpha_V < 1/alpha0, exact ratio u0^4 < 1, additive equivalence tadpoleInvCoupling invAlpha0 u0 = msbarInvAlpha invAlpha0 (invAlpha0 * (1 - u0^4))), strict APE/gauge-smoothing monotonicity (0 < u_raw < u_smear < 1), exact 1-loop validity biconditional (0 < msbarInvAlpha ↔ c_shift < invAlpha0), and single-layer breakdown (invAlpha0 ≤ 7.78 ∧ 8 < c_shift ⇒ msbarInvAlpha < 0). HARD BOUNDARY: algebraic/order laws for tadpole resummation and 1-loop additive scheme matching only; does not compute Monte Carlo plaquettes or multi-loop lattice beta functions"
    ],
    title := "PART 1 (MOD 74) — LEPAGE–MACKENZIE PLAQUETTE TADPOLE DRESSING (`α_V = α_0 / u_0⁴`), APE-SMEARING MONOTONICITY & 1-LOOP DASHEN–GROSS `MS̄` BREAKDOWN THRESHOLD",
    paper := "Foundation/Rung2_Matter_3D/LatticeTadpole5DBulkAndRGRunningLaw.lean (Module 74, Part 1)" }

def node_qed_rg_screening_transitivity_and_flat_cutoff_obstruction : NodeMeta :=
  { decl := ``qed_rg_screening_transitivity_and_flat_cutoff_obstruction,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 1-loop QED/abelian vacuum-polarization running rgInvAlpha invAlphaHigh b_coeff Q_high Q_low = invAlphaHigh + (b_coeff / (2 π)) * log (Q_high / Q_low) and flat-cutoff discrepancy rgFlatCutoffGap invAlphaHigh invAlphaLowTarget = invAlphaLowTarget - invAlphaHigh",
      "SCOPE: proves strict UV-to-IR vacuum-polarization screening (b > 0 ∧ 0 < Q_low < Q_high ⇒ invA < rgInvAlpha), exact 1-loop RG transitivity (group law across positive scales Q3 → Q2 → Q1, e.g. M_GUT → M_Z → m_e, freezing below the positive electron threshold m_e > 0 to yield the Thomson limit α(0), with strict three-scale ordering), exact logarithmic gap-matching equivalence, formal flat-cutoff freezing (rgInvAlpha invA_0 0 M_Z Q_match = invA_0 for 0 < Q_match < M_Z) violating invA_MZ ∈ (127.9, 128.0) by 8 < |rgInvAlpha invA_0 0 M_Z Q_match - invA_MZ| < 11 (> 880 σ at σ = 0.009) when |invA_0 - 137.036| < 1, AND formal active positive screening necessity (∀ b, rgInvAlpha invA_MZ b M_Z Q_match = invA_0 ⇒ 0 < b). HARD BOUNDARY: 1-loop logarithmic running algebra and numerical separation between α⁻¹(0) ≈ 137.036 and α⁻¹(M_Z) ∈ (127.9, 128.0) only; does not evaluate hadronic dispersion integrals Δα_had^(5)(M_Z) or multi-loop threshold corrections"
    ],
    title := "PART 2 (MOD 74) — 1-LOOP QED/GUT RG VACUUM-POLARIZATION SCREENING, EXACT SCALE TRANSITIVITY & QUANTITATIVE FLAT-CUTOFF OBSTRUCTION (`8 < Δ < 11`, `> 880 σ` AT `M_Z`)",
    paper := "Foundation/Rung2_Matter_3D/LatticeTadpole5DBulkAndRGRunningLaw.lean (Module 74, Part 2)" }

def node_lattice_5d_bulk_lifting_substrate_bridge : NodeMeta :=
  { decl := ``lattice_5d_bulk_lifting_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod71.{validated_cdt_substrate_amos_phase_cds_bridge}",
      "MODEL: bare single-layer 4-Diamond Wilson inverse coupling bare4DiamondInvAlpha S normRatio = 4 π √5 * S.K_5D / normRatio (normRatio = 11 for SO(11), 10 for SU(5)/SO(10)), 5D bulk dimensional reduction bulk4DInvAlpha S normRatio N_5 = N_5 * bare4DiamondInvAlpha S normRatio (1/g_4D² = N_5 / g_5D²), 1-loop MS̄-shifted bulk4DMSbarInvAlpha S normRatio c_shift N_5 = bulk4DInvAlpha - c_shift, and minimum integer layer count bulkLiftLayers S normRatio target c_shift = Nat.floor ((target + c_shift) / bare4DiamondInvAlpha S normRatio) + 1",
      "SCOPE: parametrically proves over ANY Rung-0 SubstrateSpec S with S.r_4D = 5 and S.r_5D = 7 (100% genuine S-load-bearing coverage, ZERO piggybacking; witnessed non-vacuously by canonical_lattice_tadpole_5d_bulk_instantiation on canonicalSubstrate_exists): (1) Mod 71 Amos–Riccati bound 2.59 < S.K_5D < 2.88; (2) single-layer confining ceiling 6 < bare4DiamondInvAlpha S 11 < 8 < 24 (SO(11)) and 7 < bare4DiamondInvAlpha S 10 < 9 < 24 (SU(5)/SO(10)), tadpole ceiling < 8, and single-layer breakdown bulk4DMSbarInvAlpha S 11 c_shift 1 < 0 for all c_shift ≥ 8; (3) exact constructive lifting threshold & minimality target < bulk4DMSbarInvAlpha ↔ bulkLiftLayers ≤ N_5 with exact bare SO(11) threshold bulkLiftLayers S 11 24 0 = 4; (4) concrete SO(11) 5D bulk GUT window: bare N_5 = 5 in (30, 40) ⊂ [24, 42] and 1-loop shifted N_5 = 7 with c_shift = 12 in (30, 42) ⊂ (30, 44); (5) exact S-coupled K_5D monotonicity raising bulk4DInvAlpha and lowering slab thickness. HARD BOUNDARY (eft_interface_bridged): identifying bare4DiamondInvAlpha S normRatio (= 4 π √5 S.K_5D / normRatio) with the physical bare 5D Wilson inverse gauge coupling α_{0, 5D}^{-1} and reducing across N_5 layers (1 / g_{4D}² = N_5 / g_{5D}²) is a typed bridge postulate; N_5 (5D slab thickness in lattice units), normRatio (gauge normalization ratio), and c_shift (1-loop Dashen–Gross shift) are external physical/scheme parameters, NOT a zero-knob prediction of 5-digit α_EM(M_Z) = 1 / 127.951"
    ],
    title := "PART 3 (MOD 74) — 5D BULK DIMENSIONAL-REDUCTION LIFTING (`1/g_{4D}² = N_5 / g_{5D}²`) ON `SubstrateSpec`: SINGLE-LAYER BREAKDOWN (`< 8`), EXACT `N_5* = 4` THRESHOLD & `SO(11)` GUT WINDOW (`N_5 = 5, 7`) (`.rooted`, `eft_interface_bridged`, ZERO PIGGYBACKING)",
    paper := "Foundation/Rung2_Matter_3D/LatticeTadpole5DBulkAndRGRunningLaw.lean (Module 74, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.LatticeTadpole5DBulkAndRGRunningLaw
