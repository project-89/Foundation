import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw

/-!
# Module 121 (Rung 2.24 / Paper 07F Closure — Inscribed Wall-Free Interior Sphere, Fixed-Wall
# Cohesive Even-Asymmetry & Compact `$C^2$` Octahedral Support, and Step-Doubling Eikonal
# Convergence & Sign-Preservation Law: `EXP-LP-121`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (Paper 07F Closure of Track B `Target 3C-1e`):**
Module 121 formalizes the exact geometric, variational, compact-support, and numerical-convergence
laws that close the two remaining caveats from `EXP-LP-120B R2` (fixed-wall corner contamination of
`eik_shap_cool` and Astra R2 `B11` coarse-step sign-flip of Block 10's cooling eikonal delay) inside
a wider symmetric isotropic fixed-wall autonomous pure-`E_tot(X)` 3D living fluid cavity
(`22 × 18 × 18`, `N = 14,256` in `EXP-LP-121`):

Structure of Module 121 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — Inscribed Wall-Free Interior Sphere & Ray-Chord Containment):**
   - **(1A)** Exact inscribed-sphere characterization for a rectangular fixed-wall cavity
     `[-H_x, H_x] × [-H_y, H_y] × [-H_z, H_z]` with wall-collar thickness `δ_w > 0`: every point in
     the closed ball `x^2 + y^2 + z^2 ≤ R^2` stays strictly inside the wall-free interior box
     `|x| ≤ H_x - δ_w ∧ |y| ≤ H_y - δ_w ∧ |z| ≤ H_z - δ_w` whenever
     `R ≤ min (H_x - δ_w) (min (H_y - δ_w) (H_z - δ_w))`; conversely, whenever `H_y - δ_w < R`,
     the axis point `(0, R, 0)` lies in the closed ball yet violates the wall-free bound (proving why
     outer radial bins `r > H_y - δ_w` necessarily sample the rigid fixed-wall collar);
   - **(1B)** Inscribed exterior ray-chord containment: whenever `0 ≤ R_tot < b_imp`, `0 ≤ X_c`, and
     `X_c^2 + b_imp^2 ≤ R_ins^2`, every point `(x, b_imp, 0)` on the chord `|x| ≤ X_c` stays
     strictly outside the compact source ball (`R_tot^2 < x^2 + b_imp^2`) and strictly inside the
     inscribed wall-free interior sphere (`x^2 + b_imp^2 ≤ R_ins^2`).
2. **Part 2 (`.mathematics` — Fixed-Wall Cohesive Even Excess & Compact `$C^2$` Octahedral Support):**
   - **(2A)** Exact algebraic positivity of the fixed-wall cohesive volume even excess
     `cohesiveEvenExcess u = (exp (3 u) + exp (-3 u)) / 2 - 1`: strictly positive (`> 0`) for every
     nonzero potential `u ≠ 0`, even under `u ↦ -u`, and zero at `u = 0` — proving why fixed-wall
     volume conservation imposes an even-sign `O(A^2)` exterior compression shift on BOTH `+A` and
     `-A` that shrinks relative to the linear `O(A)` signal as `|u| → 0`;
   - **(2B)** Compactly supported `$C^2$` radial bump `compactBumpC2 R_cut d = (1 - (d/R_cut)^2)_+^3`:
     vanishes together with its first and second radial derivatives (`w = w' = w'' = 0`) for all
     `d ≥ R_cut`, satisfies `0 < w(d) ≤ 1` on `[0, R_cut)`, and obeys the Euclidean triangle-inequality
     support bound: for any octahedral center `(±r_c, 0, 0), (0, ±r_c, 0), (0, 0, ±r_c)` with
     `0 ≤ r_c, 0 < R_cut`, every exterior point `‖x‖ ≥ r_c + R_cut = R_tot` has distance
     `‖x - c‖ ≥ R_cut`, certifying identically zero (`0`) exterior counter-source density outside `R_tot`.
3. **Part 3 (`.mathematics` — Step-Doubling Sign-Preservation & Ratio-Stability Law):**
   - **(3A)** Exact step-doubling sign preservation: if `|dt_c - dt_f| ≤ ε` and `ε < |dt_f|`
     (`0 ≤ ε`), then `0 < dt_c * dt_f` (ruling out coarse-step sign flips such as `B11`);
   - **(3B)** Explicit ratio-stability bound: under the same convergence margin `ε < |dt_f|`,
     `0 < |dt_f| - ε ≤ |dt_c|` and
     `|N / dt_c - N / dt_f| ≤ |N| * ε / ((|dt_f| - ε) * |dt_f|)`;
   - **(3C)** Conditional Living `CliffordCLR` positive-root ordering `K_liv < K_1` (explicitly
     conditional on both positive stationary equilibria existing above the `4 < c · r` death line)
     and symmetric algebraic susceptibility amplification (`Module 120` Part 3A).
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive bridge (`Part 4A`) and non-vacuous
   existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S` (`r_4D = 5`) via
   Module 120 Part 4A onto explicitly listed subsets of Parts 1–3.
*(Hard boundary: exact geometric, algebraic, compact-support, and step-doubling convergence laws;
3D autonomous Delaunay fluid equilibration, smooth cubic-spline RK4 eikonal traces, 16-beam
fixed-window wavepackets, and living thermal bath ratios are audited empirically in `EXP-LP-121`.)*
-/

namespace Foundation.Rung2.InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.AutonomousThermalShearMeltingFluidRawHopLaw
open Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw

noncomputable section

/-! ##########################################################################################
    PART 1: INSCRIBED WALL-FREE INTERIOR SPHERE & EXTERIOR RAY-CHORD CONTAINMENT
    ########################################################################################## -/

section Part1InscribedWallFreeInteriorSphere

/-- Wall-free interior rectangular box inside `[-H_x, H_x] × [-H_y, H_y] × [-H_z, H_z]` excluding
an outer fixed-wall boundary collar of thickness `δ_w`. -/
def inscribedInteriorBox (Hx Hy Hz δw x y z : ℝ) : Prop :=
  |x| ≤ Hx - δw ∧ |y| ≤ Hy - δw ∧ |z| ≤ Hz - δw

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Inscribed Wall-Free Sphere Characterization:** For `0 ≤ R` and `R ≤ min (Hx - δw) (min (Hy - δw) (Hz - δw))`,
  every point `(x, y, z)` in the closed sphere `x^2 + y^2 + z^2 ≤ R^2` satisfies
  `inscribedInteriorBox Hx Hy Hz δw x y z`; conversely, whenever `0 ≤ R` and `Hy - δw < R`, the
  axis witness `(0, R, 0)` lies in the closed sphere (`0^2 + R^2 + 0^2 ≤ R^2`) yet violates
  `inscribedInteriorBox Hx Hy Hz δw 0 R 0`;
- **(1B) Inscribed Wall-Free Exterior Ray-Chord Containment:** For `0 ≤ R_tot < b_imp`, `0 ≤ X_c`,
  and `X_c^2 + b_imp^2 ≤ R_ins^2`, every point `(x, b_imp, 0)` on the chord `|x| ≤ X_c` satisfies
  `R_tot^2 < x^2 + b_imp^2` and `x^2 + b_imp^2 ≤ R_ins^2`. -/
theorem inscribed_wall_free_sphere_and_ray_chord_containment_law :
    ((∀ Hx Hy Hz δw R x y z : ℝ,
        0 ≤ R →
        R ≤ Hx - δw → R ≤ Hy - δw → R ≤ Hz - δw →
        x ^ 2 + y ^ 2 + z ^ 2 ≤ R ^ 2 →
        inscribedInteriorBox Hx Hy Hz δw x y z) ∧
      (∀ Hx Hy Hz δw R : ℝ,
        0 ≤ R → Hy - δw < R →
        (0 : ℝ) ^ 2 + R ^ 2 + (0 : ℝ) ^ 2 ≤ R ^ 2 ∧
        ¬ inscribedInteriorBox Hx Hy Hz δw 0 R 0)) ∧
    (∀ R_tot b_imp X_c R_ins x : ℝ,
      0 ≤ R_tot → R_tot < b_imp → 0 ≤ X_c →
      X_c ^ 2 + b_imp ^ 2 ≤ R_ins ^ 2 →
      |x| ≤ X_c →
      R_tot ^ 2 < x ^ 2 + b_imp ^ 2 ∧ x ^ 2 + b_imp ^ 2 ≤ R_ins ^ 2) := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · intro Hx Hy Hz δw R x y z hR hRx hRy hRz hball
    have hx2 : x ^ 2 ≤ R ^ 2 := by nlinarith [sq_nonneg y, sq_nonneg z]
    have hy2 : y ^ 2 ≤ R ^ 2 := by nlinarith [sq_nonneg x, sq_nonneg z]
    have hz2 : z ^ 2 ≤ R ^ 2 := by nlinarith [sq_nonneg x, sq_nonneg y]
    have habs : ∀ a : ℝ, a ^ 2 ≤ R ^ 2 → |a| ≤ R := by
      intro a ha
      rw [abs_le]
      constructor <;> nlinarith
    exact ⟨le_trans (habs x hx2) hRx, le_trans (habs y hy2) hRy, le_trans (habs z hz2) hRz⟩
  · intro Hx Hy Hz δw R hR hgt
    refine ⟨by nlinarith, ?_⟩
    intro hbox
    have hy := hbox.2.1
    rw [abs_of_nonneg hR] at hy
    linarith
  · intro R_tot b_imp X_c R_ins x hRt hb hXc hRins hx
    have hx2 : x ^ 2 ≤ X_c ^ 2 := by
      have h1 : -X_c ≤ x ∧ x ≤ X_c := abs_le.mp hx
      nlinarith
    refine ⟨?_, ?_⟩
    · nlinarith [sq_nonneg x]
    · linarith

end Part1InscribedWallFreeInteriorSphere

/-! ##########################################################################################
    PART 2: FIXED-WALL COHESIVE EVEN EXCESS & COMPACT `C^2` OCTAHEDRAL SUPPORT LAW
    ########################################################################################## -/

section Part2CohesiveEvenExcessAndCompactSupport

/-- Even-order cohesive volume excess `(e^{3u} + e^{-3u}) / 2 - 1 = cosh(3u) - 1`. -/
def cohesiveEvenExcess (u : ℝ) : ℝ :=
  (Real.exp (3 * u) + Real.exp (-(3 * u))) / 2 - 1

/-- Strictly compactly supported `$C^2$` radial source bump `(1 - (d / R_cut)^2)_+^3`. -/
def compactBumpC2 (R_cut d : ℝ) : ℝ :=
  if d < R_cut then (1 - (d / R_cut) ^ 2) ^ 3 else 0

/-- First radial derivative of `compactBumpC2`: `-6 (d / R_cut^2) (1 - (d / R_cut)^2)_+^2`. -/
def compactBumpC2Deriv (R_cut d : ℝ) : ℝ :=
  if d < R_cut then -6 * (d / R_cut ^ 2) * (1 - (d / R_cut) ^ 2) ^ 2 else 0

/-- Second radial derivative of `compactBumpC2`:
`(6 / R_cut^2) (1 - (d / R_cut)^2)_+ (5 (d / R_cut)^2 - 1)`. -/
def compactBumpC2Second (R_cut d : ℝ) : ℝ :=
  if d < R_cut then (6 / R_cut ^ 2) * (1 - (d / R_cut) ^ 2) * (5 * (d / R_cut) ^ 2 - 1) else 0

/-- Euclidean norm `√(x^2 + y^2 + z^2)` on `ℝ^3`. -/
def norm3 (p : ℝ × ℝ × ℝ) : ℝ :=
  Real.sqrt (p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2)

/-- Euclidean distance `‖p - q‖_2` on `ℝ^3`. -/
def dist3 (p q : ℝ × ℝ × ℝ) : ℝ :=
  norm3 (p.1 - q.1, p.2.1 - q.2.1, p.2.2 - q.2.2)

private lemma norm3_octahedral_point (r_c : ℝ) (hr : 0 ≤ r_c) (i : Fin 6) :
    norm3 (octahedralShellPoints r_c i) = r_c := by
  fin_cases i <;>
    simp [octahedralShellPoints, norm3, Real.sqrt_sq hr]

private lemma reverse_triangle_dist3 (p q : ℝ × ℝ × ℝ) :
    norm3 p - norm3 q ≤ dist3 p q := by
  unfold dist3
  unfold norm3
  dsimp only
  set a := p.1 - q.1
  set b := p.2.1 - q.2.1
  set c := p.2.2 - q.2.2
  have hp_nonneg : 0 ≤ p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 := by positivity
  have hq_nonneg : 0 ≤ q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2 := by positivity
  have hd_nonneg : 0 ≤ a ^ 2 + b ^ 2 + c ^ 2 := by positivity
  have h_cs :
      (a * q.1 + b * q.2.1 + c * q.2.2) ^ 2 ≤
        (a ^ 2 + b ^ 2 + c ^ 2) * (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2) := by
    nlinarith [sq_nonneg (a * q.2.1 - b * q.1),
               sq_nonneg (a * q.2.2 - c * q.1),
               sq_nonneg (b * q.2.2 - c * q.2.1)]
  have h_dot :
      a * q.1 + b * q.2.1 + c * q.2.2 ≤
        Real.sqrt (a ^ 2 + b ^ 2 + c ^ 2) * Real.sqrt (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2) := by
    rw [← Real.sqrt_mul hd_nonneg]
    exact Real.le_sqrt_of_sq_le h_cs
  have h_sq_sum :
      p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 ≤
        (Real.sqrt (a ^ 2 + b ^ 2 + c ^ 2) + Real.sqrt (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2)) ^ 2 := by
    have h_expand :
        p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 =
          (a ^ 2 + b ^ 2 + c ^ 2) + (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2) +
            2 * (a * q.1 + b * q.2.1 + c * q.2.2) := by
      dsimp only [a, b, c]; ring
    rw [h_expand]
    have h1 : Real.sqrt (a ^ 2 + b ^ 2 + c ^ 2) ^ 2 = a ^ 2 + b ^ 2 + c ^ 2 :=
      Real.sq_sqrt hd_nonneg
    have h2 : Real.sqrt (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2) ^ 2 = q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2 :=
      Real.sq_sqrt hq_nonneg
    nlinarith
  have h_tri :
      Real.sqrt (p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2) ≤
        Real.sqrt (a ^ 2 + b ^ 2 + c ^ 2) + Real.sqrt (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2) := by
    have hrhs : 0 ≤ Real.sqrt (a ^ 2 + b ^ 2 + c ^ 2) + Real.sqrt (q.1 ^ 2 + q.2.1 ^ 2 + q.2.2 ^ 2) := by
      positivity
    exact (Real.sqrt_le_iff).mpr ⟨hrhs, h_sq_sum⟩
  linarith

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Strict Positivity & Parity of Fixed-Wall Cohesive Even Excess:**
  `cohesiveEvenExcess 0 = 0`, `cohesiveEvenExcess (-u) = cohesiveEvenExcess u`, and for every
  `u ≠ 0`, `0 < cohesiveEvenExcess u`;
- **(2B) Compactly Supported `$C^2$` Radial Bump & Octahedral Exterior Zero-Support Law:**
  (i) For all `R_cut > 0` and `R_cut ≤ d`, `compactBumpC2 R_cut d = 0`,
  `compactBumpC2Deriv R_cut d = 0`, and `compactBumpC2Second R_cut d = 0`;
  (ii) for `0 ≤ d < R_cut`, `0 < compactBumpC2 R_cut d ≤ 1`; and
  (iii) for any `0 ≤ r_c`, `0 < R_cut`, every octahedral counter-source `i : Fin 6`, and every
  exterior point `x : ℝ × ℝ × ℝ` with `r_c + R_cut ≤ norm3 x`,
  `R_cut ≤ dist3 x (octahedralShellPoints r_c i)` and
  `compactBumpC2 R_cut (dist3 x (octahedralShellPoints r_c i)) = 0`. -/
theorem fixed_wall_cohesive_even_excess_and_compact_c2_octahedral_support_law :
    (cohesiveEvenExcess 0 = 0 ∧
      (∀ u : ℝ, cohesiveEvenExcess (-u) = cohesiveEvenExcess u) ∧
      (∀ u : ℝ, u ≠ 0 → 0 < cohesiveEvenExcess u)) ∧
    ((∀ R_cut d : ℝ, R_cut ≤ d →
        compactBumpC2 R_cut d = 0 ∧
        compactBumpC2Deriv R_cut d = 0 ∧
        compactBumpC2Second R_cut d = 0) ∧
      (∀ R_cut d : ℝ, 0 < R_cut → 0 ≤ d → d < R_cut →
        0 < compactBumpC2 R_cut d ∧ compactBumpC2 R_cut d ≤ 1) ∧
      (∀ (r_c R_cut : ℝ) (x : ℝ × ℝ × ℝ) (i : Fin 6),
        0 ≤ r_c → 0 < R_cut → r_c + R_cut ≤ norm3 x →
        R_cut ≤ dist3 x (octahedralShellPoints r_c i) ∧
        compactBumpC2 R_cut (dist3 x (octahedralShellPoints r_c i)) = 0)) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · unfold cohesiveEvenExcess; norm_num
  · intro u; unfold cohesiveEvenExcess; ring_nf
  · intro u hu
    unfold cohesiveEvenExcess
    have hexp_pos : 0 < Real.exp (3 * u) := Real.exp_pos (3 * u)
    have hne : Real.exp (3 * u) ≠ 1 := by
      intro h1
      have h3u : 3 * u = 0 := Real.exp_injective (h1.trans Real.exp_zero.symm)
      exact hu (by linarith)
    have hsq : 0 < (Real.exp (3 * u) - 1) ^ 2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
    rw [Real.exp_neg]
    have hmul : 0 < (Real.exp (3 * u) + (Real.exp (3 * u))⁻¹ - 2) * Real.exp (3 * u) := by
      have hid : (Real.exp (3 * u) + (Real.exp (3 * u))⁻¹ - 2) * Real.exp (3 * u) =
          (Real.exp (3 * u) - 1) ^ 2 := by
        field_simp [ne_of_gt hexp_pos]
        ring
      rw [hid]; exact hsq
    have hsum : 0 < Real.exp (3 * u) + (Real.exp (3 * u))⁻¹ - 2 :=
      pos_of_mul_pos_left hmul (le_of_lt hexp_pos)
    linarith
  · intro R_cut d hle
    have hnot : ¬ (d < R_cut) := not_lt_of_ge hle
    simp [compactBumpC2, compactBumpC2Deriv, compactBumpC2Second, hnot]
  · intro R_cut d hR hd hlt
    have hfrac_nonneg : 0 ≤ d / R_cut := div_nonneg hd (le_of_lt hR)
    have hfrac_lt1 : d / R_cut < 1 := (div_lt_one hR).mpr hlt
    have hq_pos : 0 < 1 - (d / R_cut) ^ 2 := by nlinarith
    have hq_le1 : 1 - (d / R_cut) ^ 2 ≤ 1 := by nlinarith [sq_nonneg (d / R_cut)]
    simp only [compactBumpC2, hlt, ↓reduceIte]
    refine ⟨by positivity, ?_⟩
    nlinarith [sq_nonneg (1 - (d / R_cut) ^ 2)]
  · intro r_c R_cut x i hr hR hx
    have htri := reverse_triangle_dist3 x (octahedralShellPoints r_c i)
    rw [norm3_octahedral_point r_c hr i] at htri
    have hdist : R_cut ≤ dist3 x (octahedralShellPoints r_c i) := by linarith
    refine ⟨hdist, ?_⟩
    have hnot : ¬ (dist3 x (octahedralShellPoints r_c i) < R_cut) := not_lt_of_ge hdist
    simp [compactBumpC2, hnot]

end Part2CohesiveEvenExcessAndCompactSupport

/-! ##########################################################################################
    PART 3: STEP-DOUBLING SIGN-PRESERVATION & RATIO-STABILITY LAW + CONDITIONAL LIVING BATH
    ########################################################################################## -/

section Part3StepDoublingConvergenceAndLivingBath

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Step-Doubling Sign Preservation:** If `0 ≤ ε`, `|dt_c - dt_f| ≤ ε`, and `ε < |dt_f|`, then
  `0 < dt_c * dt_f` (ruling out coarse-step sign flips);
- **(3B) Explicit Ratio-Stability Bound:** Under `0 ≤ ε`, `|dt_c - dt_f| ≤ ε`, and `ε < |dt_f|`,
  we have `0 < |dt_f| - ε`, `|dt_f| - ε ≤ |dt_c|`, and for every numerator `N_num : ℝ`,
  `|N_num / dt_c - N_num / dt_f| ≤ |N_num| * ε / ((|dt_f| - ε) * |dt_f|)`;
- **(3C) Conditional Living `CliffordCLR` Ordering & Symmetric Susceptibility Amplification:**
  Re-exports `Module 120` Part 3A explicitly conditional on both positive stationary equilibria
  existing (`0 < K_liv`, `0 < K_1`, requiring `4 < c * r`). -/
theorem eikonal_step_doubling_sign_preservation_ratio_stability_and_living_bath_law :
    (∀ dt_c dt_f ε : ℝ, 0 ≤ ε → |dt_c - dt_f| ≤ ε → ε < |dt_f| →
      0 < dt_c * dt_f) ∧
    (∀ N_num dt_c dt_f ε : ℝ, 0 ≤ ε → |dt_c - dt_f| ≤ ε → ε < |dt_f| →
      0 < |dt_f| - ε ∧ |dt_f| - ε ≤ |dt_c| ∧
      |N_num / dt_c - N_num / dt_f| ≤ |N_num| * ε / ((|dt_f| - ε) * |dt_f|)) ∧
    ((∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1) ∧
      (∀ S_src K_liv K_1 : ℝ, S_src ≠ 0 → 0 < K_liv → K_liv < K_1 →
        bathSusceptibility S_src K_1 < bathSusceptibility S_src K_liv ∧
        bathSusceptibility (-S_src) K_liv = bathSusceptibility S_src K_liv)) := by
  refine ⟨?_, ?_, living_bath_symmetric_amplification_and_strict_continuum_gating_law.1⟩
  · intro dt_c dt_f ε hε hdiff hmargin
    have hbounds := abs_le.mp hdiff
    rcases lt_trichotomy dt_f 0 with hneg | hzero | hpos
    · rw [abs_of_neg hneg] at hmargin
      have hc_neg : dt_c < 0 := by linarith
      exact mul_pos_of_neg_of_neg hc_neg hneg
    · subst hzero; simp at hmargin; linarith
    · rw [abs_of_pos hpos] at hmargin
      have hc_pos : 0 < dt_c := by linarith
      exact mul_pos hc_pos hpos
  · intro N_num dt_c dt_f ε hε hdiff hmargin
    have hgap_pos : 0 < |dt_f| - ε := sub_pos.mpr hmargin
    have hf_pos : 0 < |dt_f| := lt_of_le_of_lt hε hmargin
    have hrev : |dt_f| - |dt_c| ≤ |dt_c - dt_f| := by
      have h1 := abs_sub_abs_le_abs_sub dt_f dt_c
      rw [abs_sub_comm] at h1
      exact h1
    have hc_ge : |dt_f| - ε ≤ |dt_c| := by linarith
    have hc_pos : 0 < |dt_c| := lt_of_lt_of_le hgap_pos hc_ge
    have hc_ne : dt_c ≠ 0 := abs_pos.mp hc_pos
    have hf_ne : dt_f ≠ 0 := abs_pos.mp hf_pos
    refine ⟨hgap_pos, hc_ge, ?_⟩
    have hsub : N_num / dt_c - N_num / dt_f = N_num * (dt_f - dt_c) / (dt_c * dt_f) := by
      field_simp [hc_ne, hf_ne]
    rw [hsub, abs_div, abs_mul, abs_mul, abs_sub_comm]
    have hnum_le : |N_num| * |dt_c - dt_f| ≤ |N_num| * ε :=
      mul_le_mul_of_nonneg_left hdiff (abs_nonneg N_num)
    have hden_ge : (|dt_f| - ε) * |dt_f| ≤ |dt_c| * |dt_f| :=
      mul_le_mul_of_nonneg_right hc_ge (le_of_lt hf_pos)
    have hden_pos : 0 < (|dt_f| - ε) * |dt_f| := mul_pos hgap_pos hf_pos
    calc
      |N_num| * |dt_c - dt_f| / (|dt_c| * |dt_f|)
          ≤ |N_num| * ε / (|dt_c| * |dt_f|) :=
            div_le_div_of_nonneg_right hnum_le (mul_nonneg (le_of_lt hc_pos) (le_of_lt hf_pos))
      _ ≤ |N_num| * ε / ((|dt_f| - ε) * |dt_f|) :=
            div_le_div_of_nonneg_left (mul_nonneg (abs_nonneg N_num) hε) hden_pos hden_ge

end Part3StepDoublingConvergenceAndLivingBath

/-! ##########################################################################################
    PART 4: `.rooted` MOTHER-PRIMITIVE BRIDGE & NON-VACUOUS WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
`Module 120` Part 4A, and conjoins **exactly** the following 12 projected conjuncts:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium at `(1, 0, 1)`;
2. Active-cooling linearized fixed-wall odd sign-reversal at `K_inf` and exact ideal-source
   blind-cloak monopole cancellation & vacuum speed `K_inf` at `α = 1` (`Module 120` Part 4A);
3. Part 1A/1B inscribed wall-free interior sphere containment and inscribed exterior ray-chord
   containment (`R_tot^2 < x^2 + b_imp^2 ≤ R_ins^2`);
4. Part 2A/2B strict positivity of fixed-wall cohesive even volume excess (`0 < cohesiveEvenExcess u`
   for `u ≠ 0`) and exact octahedral compact `$C^2$` exterior zero-support
   (`compactBumpC2 R_cut (dist3 x (octahedralShellPoints r_c i)) = 0` for `r_c + R_cut ≤ norm3 x`);
5. Part 3A/3C step-doubling sign preservation (`0 < dt_c * dt_f` whenever `|dt_c - dt_f| ≤ ε < |dt_f|`)
   and conditional Living `CliffordCLR` ordering `K_liv < K_1` when both positive stationary
   equilibria exist (`4 < c * r`). -/
theorem inscribed_wall_free_fluid_cloaking_and_spline_eikonal_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ Φ Ψ_bar α : ℝ,
      fixedWallUnweightedRawHopSpeedSq K_inf (2 * (-Φ)) (-Φ) (-Ψ_bar) 0 α - K_inf =
        -(fixedWallUnweightedRawHopSpeedSq K_inf (2 * Φ) Φ Ψ_bar 0 α - K_inf)) ∧
    (∀ s_mat r θ : ℝ, s_mat < 0 → 0 < r →
      monopoleExtPotential s_mat 1 r = 0 ∧
      fixedWallUnweightedRawHopSpeedSq K_inf 0 0 0 0 θ = K_inf) ∧
    (∀ Hx Hy Hz δw R x y z : ℝ,
      0 ≤ R → R ≤ Hx - δw → R ≤ Hy - δw → R ≤ Hz - δw →
      x ^ 2 + y ^ 2 + z ^ 2 ≤ R ^ 2 →
      inscribedInteriorBox Hx Hy Hz δw x y z) ∧
    (∀ R_tot b_imp X_c R_ins x : ℝ,
      0 ≤ R_tot → R_tot < b_imp → 0 ≤ X_c →
      X_c ^ 2 + b_imp ^ 2 ≤ R_ins ^ 2 → |x| ≤ X_c →
      R_tot ^ 2 < x ^ 2 + b_imp ^ 2 ∧ x ^ 2 + b_imp ^ 2 ≤ R_ins ^ 2) ∧
    (∀ u : ℝ, u ≠ 0 → 0 < cohesiveEvenExcess u) ∧
    (∀ (r_c R_cut : ℝ) (x : ℝ × ℝ × ℝ) (i : Fin 6),
      0 ≤ r_c → 0 < R_cut → r_c + R_cut ≤ norm3 x →
      R_cut ≤ dist3 x (octahedralShellPoints r_c i) ∧
      compactBumpC2 R_cut (dist3 x (octahedralShellPoints r_c i)) = 0) ∧
    ((∀ dt_c dt_f ε : ℝ, 0 ≤ ε → |dt_c - dt_f| ≤ ε → ε < |dt_f| →
        0 < dt_c * dt_f) ∧
      (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
        c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1)) := by
  have h120 := four_d_relaxed_nonwrapping_cdt_and_autonomous_fluid_active_control_bridge S hr4
  dsimp only at h120 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _, hcool, _, hcloak, ⟨hkliv, _, _, _⟩⟩ := h120
  have h1 := inscribed_wall_free_sphere_and_ray_chord_containment_law
  have h2 := fixed_wall_cohesive_even_excess_and_compact_c2_octahedral_support_law
  have h3 := eikonal_step_doubling_sign_preservation_ratio_stability_and_living_bath_law
  exact ⟨hvac, hKpos, hFpos, hgam1, hstab0, hcool, hcloak, h1.1.1, h1.2, h2.1.2.2, h2.2.2.2, ⟨h3.1, hkliv⟩⟩

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting **exactly**:
`r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR` equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`,
`γ_PPN = 1`, linearized fixed-wall active-cooling odd sign-reversal at `K_4D`, exact ideal-source
blind-cloak monopole cancellation & vacuum speed at `α = 1`, inscribed exterior ray-chord
containment, strict positivity of fixed-wall cohesive even volume excess for `u ≠ 0`, exact
octahedral compact `$C^2$` exterior zero-support, and step-doubling sign preservation paired with
conditional Living `K_liv < K_1` separation (when both positive stationary equilibria exist). -/
theorem inscribed_wall_free_fluid_cloaking_and_spline_eikonal_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ Φ Ψ_bar α : ℝ,
        fixedWallUnweightedRawHopSpeedSq S.K_4D (2 * (-Φ)) (-Φ) (-Ψ_bar) 0 α - S.K_4D =
          -(fixedWallUnweightedRawHopSpeedSq S.K_4D (2 * Φ) Φ Ψ_bar 0 α - S.K_4D)) ∧
      (∀ s_mat r θ : ℝ, s_mat < 0 → 0 < r →
        monopoleExtPotential s_mat 1 r = 0 ∧
        fixedWallUnweightedRawHopSpeedSq S.K_4D 0 0 0 0 θ = S.K_4D) ∧
      (∀ R_tot b_imp X_c R_ins x : ℝ,
        0 ≤ R_tot → R_tot < b_imp → 0 ≤ X_c →
        X_c ^ 2 + b_imp ^ 2 ≤ R_ins ^ 2 → |x| ≤ X_c →
        R_tot ^ 2 < x ^ 2 + b_imp ^ 2 ∧ x ^ 2 + b_imp ^ 2 ≤ R_ins ^ 2) ∧
      (∀ u : ℝ, u ≠ 0 → 0 < cohesiveEvenExcess u) ∧
      (∀ (r_c R_cut : ℝ) (x : ℝ × ℝ × ℝ) (i : Fin 6),
        0 ≤ r_c → 0 < R_cut → r_c + R_cut ≤ norm3 x →
        R_cut ≤ dist3 x (octahedralShellPoints r_c i) ∧
        compactBumpC2 R_cut (dist3 x (octahedralShellPoints r_c i)) = 0) ∧
      ((∀ dt_c dt_f ε : ℝ, 0 ≤ ε → |dt_c - dt_f| ≤ ε → ε < |dt_f| →
          0 < dt_c * dt_f) ∧
        (∀ c r K_liv K_1 : ℝ, 0 < c → c < 1 → 0 < r → 0 < K_liv → 0 < K_1 →
          c * R0 K_liv = 2 * K_liv / r → R0 K_1 = 2 * K_1 / r → K_liv < K_1)) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := inscribed_wall_free_fluid_cloaking_and_spline_eikonal_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, _, hcool, hcloak, _, hchord, heven, hsupp, hstep_liv⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hcool, hcloak, hchord, heven, hsupp, hstep_liv⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 121)
    ########################################################################################## -/

section RegisteredNodes

def node_inscribed_wall_free_sphere_and_ray_chord_containment_law : NodeMeta :=
  { decl := ``inscribed_wall_free_sphere_and_ray_chord_containment_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{abs_le, sq_nonneg, nlinarith}",
      "MODEL: rectangular fixed-wall cavity [-Hx, Hx] x [-Hy, Hy] x [-Hz, Hz] with collar thickness delta_w, inscribed interior box, and ray chord |x| <= X_c at impact parameter b_imp",
      "SCOPE: proves directly (1A) every point in the closed sphere x^2 + y^2 + z^2 <= R^2 stays inside inscribedInteriorBox when 0 <= R <= min(Hx - dw, Hy - dw, Hz - dw), while any R > Hy - dw admits the axis witness (0, R, 0) violating the wall-free interior box; and (1B) every point on the chord |x| <= X_c at b_imp > R_tot with X_c^2 + b_imp^2 <= R_ins^2 satisfies R_tot^2 < x^2 + b_imp^2 <= R_ins^2. HARD BOUNDARY: exact Euclidean box-and-sphere geometry; empirical 3D Delaunay wall-collar profiles are audited in EXP-LP-121"
    ],
    title := "PART 1 (MOD 121) — INSCRIBED WALL-FREE INTERIOR SPHERE & RAY-CHORD CONTAINMENT",
    paper := "Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean (Module 121, Part 1)" }

def node_fixed_wall_cohesive_even_excess_and_compact_c2_octahedral_support_law : NodeMeta :=
  { decl := ``fixed_wall_cohesive_even_excess_and_compact_c2_octahedral_support_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.octahedralShellPoints (Module 120 Part 2C)",
      "IMPORTED: Mathlib.{Real.exp_pos, Real.exp_neg, Real.exp_eq_one_iff, Real.sqrt_sq, Real.le_sqrt_of_sq_le, Real.sqrt_le_iff}",
      "MODEL: fixed-wall cohesive even volume excess (exp(3u) + exp(-3u))/2 - 1 and strictly compactly supported C^2 radial bump (1 - (d/R_cut)^2)_+^3 centered on the 6-point octahedral shell",
      "SCOPE: proves directly (2A) cohesiveEvenExcess 0 = 0, even parity under u -> -u, and strict positivity 0 < cohesiveEvenExcess u for every u != 0; and (2B) compactBumpC2 together with its first and second radial derivatives vanish identically for d >= R_cut, 0 < compactBumpC2 <= 1 on [0, R_cut), and every exterior point norm3 x >= r_c + R_cut has dist3 x (octahedralShellPoints r_c i) >= R_cut and zero counter-source weight identically. HARD BOUNDARY: exact algebraic & Euclidean support identities; discrete 3D autonomous Delaunay equilibration and exterior cloak suppression are audited in EXP-LP-121"
    ],
    title := "PART 2 (MOD 121) — FIXED-WALL COHESIVE EVEN EXCESS & COMPACT C^2 OCTAHEDRAL SUPPORT",
    paper := "Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean (Module 121, Part 2)" }

def node_eikonal_step_doubling_sign_preservation_ratio_stability_and_living_bath_law : NodeMeta :=
  { decl := ``eikonal_step_doubling_sign_preservation_ratio_stability_and_living_bath_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.living_bath_symmetric_amplification_and_strict_continuum_gating_law (Module 120 Part 3A)",
      "IMPORTED: Mathlib.{abs_le, abs_sub_abs_le_abs_sub, div_le_div_of_nonneg_left, div_le_div_of_nonneg_right}",
      "MODEL: step-doubled eikonal delays (dt_c, dt_f) with convergence bound |dt_c - dt_f| <= eps < |dt_f|, plus conditional Living CliffordCLR positive-root ordering",
      "SCOPE: proves directly (3A) strict sign preservation 0 < dt_c * dt_f whenever 0 <= eps, |dt_c - dt_f| <= eps, and eps < |dt_f|; (3B) explicit denominator lower bound |dt_f| - eps <= |dt_c| and ratio-stability bound |N/dt_c - N/dt_f| <= |N| * eps / ((|dt_f| - eps) * |dt_f|); and (3C) conditional Living CliffordCLR ordering K_liv < K_1 (whenever positive stationary equilibria K_liv > 0 and K_1 > 0 exist above 4 < c*r) with algebraic susceptibility amplification and sign symmetry. HARD BOUNDARY: algebraic error bounds & fixed-point laws; numerical cubic-spline RK4 convergence and empirical thermal-bath ratios are audited in EXP-LP-121"
    ],
    title := "PART 3 (MOD 121) — STEP-DOUBLING SIGN PRESERVATION, RATIO STABILITY & LIVING BATH",
    paper := "Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean (Module 121, Part 3)" }

def node_inscribed_wall_free_fluid_cloaking_and_spline_eikonal_bridge : NodeMeta :=
  { decl := ``inscribed_wall_free_fluid_cloaking_and_spline_eikonal_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.four_d_relaxed_nonwrapping_cdt_and_autonomous_fluid_active_control_bridge (Module 120 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, stabilized cohesive equilibrium, linearized fixed-wall active-cooling odd sign-reversal at K_4D, ideal-source blind-cloak monopole cancellation & vacuum speed at alpha = 1, inscribed wall-free interior sphere containment, inscribed exterior ray-chord containment, strict positivity of fixed-wall cohesive even excess for u != 0, octahedral compact C^2 exterior zero-support, and step-doubling sign preservation paired with conditional Living K_liv < K_1 separation when both positive equilibria exist). Empirical 3D living-fluid, spline-eikonal, and thermal-bath measurements remain audited in EXP-LP-121"
    ],
    title := "PART 4A (MOD 121) — ROOTED INSCRIBED WALL-FREE FLUID CLOAKING & SPLINE-EIKONAL BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean (Module 121, Part 4A)" }

def node_inscribed_wall_free_fluid_cloaking_and_spline_eikonal_witness : NodeMeta :=
  { decl := ``inscribed_wall_free_fluid_cloaking_and_spline_eikonal_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: inscribed_wall_free_fluid_cloaking_and_spline_eikonal_bridge (Module 121 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR equilibrium, K_4D > 0, F_Bessel K_4D > 0, gamma_PPN = 1, linearized fixed-wall active-cooling odd sign-reversal at K_4D, ideal-source blind-cloak monopole cancellation & vacuum speed at alpha = 1, inscribed exterior ray-chord containment, strict positivity of fixed-wall cohesive even excess for u != 0, octahedral compact C^2 exterior zero-support, and step-doubling sign preservation paired with conditional Living K_liv < K_1 separation when both positive equilibria exist"
    ],
    title := "PART 4B (MOD 121) — NON-VACUOUS INSCRIBED WALL-FREE FLUID CLOAKING & SPLINE-EIKONAL WITNESS",
    paper := "Foundation/Rung2_Matter_3D/InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw.lean (Module 121, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.InscribedWallFreeFluidCloakingAndSplineEikonalConvergenceLaw
