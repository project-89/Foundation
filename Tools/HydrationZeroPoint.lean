import Mathlib
import Foundation.Rung2_Matter_3D.LivingStiefelManifoldPeriodicTableAndCouplingAtlas

/-!
# Rung 31 Stage A.3 — First-Principles Hydration Zero-Point Proofs

Chains directly onto locked Foundation `LP095` (`LivingStiefelManifoldPeriodicTableAndCouplingAtlas`).
Certifies the exact analytical identities used in Stage A.3's zero-parameter hydration bridge:
  1. Exact derivative, strict positivity, strict antitonicity, and positive ray-interval difference
     of the Born-Mayer Pauli repulsion tail `e2Tail b r` (improper-integral endpoint verified numerically).
  2. Exact Tang-Toennies pair force balance `U'(R_c) = 0` at contact radius `R_c`, strict positivity
     of `A_iw` for `b * R_c >= 2`, and strict negativity of `U(R_c)` for `b * R_c >= 8`.
  3. Exact Ashbaugh-Pratt RSPT morphometric coefficients (`c0 > 0, c1 > 0, c2 > 0`), exact `C^1`
     splice at `R_m = 0` matching `-kBT ln(1-y)` and `3 y kBT / ((1-y) R_w)`, and strict positivity
     of `rsptMorphometricWork` for `chi >= 1, H > 0, A > 0`.
  4. Unconditional multi-interval Grycuk R6 Poisson Born-radius bounds: exact polynomial identity
     `(x^3 - y^3 + z^3) - (x - y + z)^3 = 3(x - y)(y - z)(x + z) >= 0`, full list induction over
     arbitrary ordered disjoint exposed ray intervals `[a_k, b_k]` plus tail `[a_tail, inf)`,
     finite convex-combination cubic Jensen inequality, burial monotonicity, and unified theorem
     `ray_ensemble_bornR6_bounds` proving `R <= B_R6 <= B_CFA` unconditionally for any weighted
     ensemble of multi-interval rays!
  5. Exact algebraic discriminant cancellation `A^2 - B^2 = 4 / D^2` behind the conformal
     stereographic seam arc-length formula (full integral and branch unwrapping verified numerically).
  6. Monotonic positive scaling of the `CliffordCLR` variational free-energy inequality and
     upstream conjunction with locked `LP095` living atomic dielectric softening.
-/

namespace HydrationZeroPoint

open Real
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (frozenDielectricEnergy livingEquilDielectricEnergy livingDielectricEnergy_softening_excess)

/-! ## 1. Born-Mayer Pauli Repulsion Radial Tail `e2Tail` -/

/-- Elementary Born-Mayer radial antiderivative `e2Tail b r = e^{-b r} ((b r)^2 + 2 b r + 2) / b^3`. -/
noncomputable def e2Tail (b r : ℝ) : ℝ :=
  Real.exp (-(b * r)) * ((b * r) ^ 2 + 2 * (b * r) + 2) / b ^ 3

theorem e2Tail_hasDerivAt {b r : ℝ} (hb : 0 < b) :
    HasDerivAt (fun t => e2Tail b t) (-(Real.exp (-(b * r)) * r ^ 2)) r := by
  unfold e2Tail
  have hbne : b ≠ 0 := ne_of_gt hb
  have hbt : HasDerivAt (fun t => b * t) b r := by
    simpa using (hasDerivAt_id r).const_mul b
  have hexp : HasDerivAt (fun t => Real.exp (-(b * t))) (Real.exp (-(b * r)) * (-b)) r :=
    hbt.neg.exp
  have hpoly : HasDerivAt
      (fun t => (b * t) ^ 2 + 2 * (b * t) + 2)
      (2 * (b * r) * b + 2 * b) r := by
    have p2 : HasDerivAt (fun t => (b * t) ^ 2) (2 * (b * r) ^ 1 * b) r := by
      convert hbt.pow 2 using 1
    have p1 : HasDerivAt (fun t => 2 * (b * t)) (2 * b) r := hbt.const_mul 2
    have p0 : HasDerivAt (fun _ : ℝ => (2 : ℝ)) 0 r := hasDerivAt_const r 2
    convert (p2.add p1).add p0 using 1
    ring
  have hdiv := (hexp.mul hpoly).div_const (b ^ 3)
  convert hdiv using 1
  field_simp [hbne]
  ring

theorem e2Tail_pos {b r : ℝ} (hb : 0 < b) (hr : 0 < r) : 0 < e2Tail b r := by
  unfold e2Tail
  have hbr : 0 < b * r := mul_pos hb hr
  positivity

theorem e2Tail_strictAntiOn {b : ℝ} (hb : 0 < b) :
    StrictAntiOn (fun r => e2Tail b r) (Set.Ioi (0 : ℝ)) := by
  refine strictAntiOn_of_deriv_neg (convex_Ioi 0) ?_ ?_
  · intro x _
    exact (e2Tail_hasDerivAt hb).continuousAt.continuousWithinAt
  · intro x hx
    have hxp : 0 < x := by simpa [interior_Ioi] using hx
    rw [(e2Tail_hasDerivAt hb).deriv]
    have hpos : 0 < Real.exp (-(b * x)) * x ^ 2 := by positivity
    linarith

theorem e2Tail_interval_pos {b a c : ℝ} (hb : 0 < b) (ha : 0 < a) (hac : a < c) :
    0 < e2Tail b a - e2Tail b c := by
  have h := e2Tail_strictAntiOn hb ha (lt_trans ha hac) hac
  linarith

/-! ## 2. Tang-Toennies Pair Force Balance at Contact Radius `R_c` -/

/-- Tang-Toennies order-6 damping `f_6(x) = 1 - e^{-x} ∑_{k=0}^6 x^k / k!`. -/
noncomputable def ttDamp6 (x : ℝ) : ℝ :=
  1 - Real.exp (-x) *
    (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720)

theorem ttDamp6_hasDerivAt (x : ℝ) :
    HasDerivAt ttDamp6 (Real.exp (-x) * x ^ 6 / 720) x := by
  unfold ttDamp6
  have hexp : HasDerivAt (fun t => Real.exp (-t)) (Real.exp (-x) * (-1)) x :=
    (hasDerivAt_id x).neg.exp
  have hpoly : HasDerivAt
      (fun t => 1 + t + t ^ 2 / 2 + t ^ 3 / 6 + t ^ 4 / 24 + t ^ 5 / 120 + t ^ 6 / 720)
      (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120) x := by
    have p0 : HasDerivAt (fun _ : ℝ => (1 : ℝ)) 0 x := hasDerivAt_const x 1
    have p1 : HasDerivAt (fun t : ℝ => t) 1 x := hasDerivAt_id x
    have p2 : HasDerivAt (fun t : ℝ => t ^ 2 / 2) (2 * x ^ 1 / 2) x :=
      (hasDerivAt_pow 2 x).div_const 2
    have p3 : HasDerivAt (fun t : ℝ => t ^ 3 / 6) (3 * x ^ 2 / 6) x :=
      (hasDerivAt_pow 3 x).div_const 6
    have p4 : HasDerivAt (fun t : ℝ => t ^ 4 / 24) (4 * x ^ 3 / 24) x :=
      (hasDerivAt_pow 4 x).div_const 24
    have p5 : HasDerivAt (fun t : ℝ => t ^ 5 / 120) (5 * x ^ 4 / 120) x :=
      (hasDerivAt_pow 5 x).div_const 120
    have p6 : HasDerivAt (fun t : ℝ => t ^ 6 / 720) (6 * x ^ 5 / 720) x :=
      (hasDerivAt_pow 6 x).div_const 720
    convert (((((p0.add p1).add p2).add p3).add p4).add p5).add p6 using 1
    ring
  have hsub := (hasDerivAt_const x (1 : ℝ)).sub (hexp.mul hpoly)
  convert hsub using 1
  ring

/-- Force-balanced Born-Mayer prefactor `A_iw` enforcing `U'(R_c) = 0`. -/
noncomputable def ttForceBalanceA (c6 b rc : ℝ) : ℝ :=
  c6 * Real.exp (b * rc) / (b * rc ^ 7) *
    (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720)

/-- Tang-Toennies pair potential `U(r) = A * e^{-b r} - c6 * f_6(b r) / r^6`. -/
noncomputable def ttPairPot (A c6 b r : ℝ) : ℝ :=
  A * Real.exp (-(b * r)) - c6 * ttDamp6 (b * r) / r ^ 6

theorem ttPairForce_zero_at_contact {c6 b rc : ℝ} (hb : 0 < b) (hrc : 0 < rc) :
    HasDerivAt (fun r => ttPairPot (ttForceBalanceA c6 b rc) c6 b r) 0 rc := by
  unfold ttPairPot
  have hbne : b ≠ 0 := ne_of_gt hb
  have hrcne : rc ≠ 0 := ne_of_gt hrc
  have hbt : HasDerivAt (fun r => b * r) b rc := by
    simpa using (hasDerivAt_id rc).const_mul b
  have hrep : HasDerivAt (fun r => ttForceBalanceA c6 b rc * Real.exp (-(b * r)))
      (ttForceBalanceA c6 b rc * (Real.exp (-(b * rc)) * (-b))) rc :=
    hbt.neg.exp.const_mul _
  have hf6 : HasDerivAt (fun r => ttDamp6 (b * r))
      (Real.exp (-(b * rc)) * (b * rc) ^ 6 / 720 * b) rc :=
    (ttDamp6_hasDerivAt (b * rc)).comp rc hbt
  have hr6 : HasDerivAt (fun r : ℝ => r ^ 6) (6 * rc ^ 5) rc := by
    simpa using hasDerivAt_pow 6 rc
  have hdisp : HasDerivAt (fun r => c6 * ttDamp6 (b * r) / r ^ 6)
      (((c6 * (Real.exp (-(b * rc)) * (b * rc) ^ 6 / 720 * b)) * rc ^ 6 -
        (c6 * ttDamp6 (b * rc)) * (6 * rc ^ 5)) / (rc ^ 6) ^ 2) rc :=
    (hf6.const_mul c6).div hr6 (by positivity)
  convert hrep.sub hdisp using 1
  unfold ttForceBalanceA
  have hexp_mul : Real.exp (b * rc) * Real.exp (-(b * rc)) = 1 := by
    rw [← Real.exp_add]; simp
  field_simp [hbne, hrcne]
  rw [hexp_mul]
  ring

theorem ttForceBalance_factor_pos {x : ℝ} (hx : 2 ≤ x) :
    0 < 6 * ttDamp6 x - x ^ 7 * Real.exp (-x) / 720 := by
  have hx0 : 0 ≤ x := by linarith
  have hsum : (∑ i ∈ Finset.range 9, x ^ i / (i.factorial : ℝ)) ≤ Real.exp x :=
    Real.sum_le_exp_of_nonneg hx0 9
  have hexp_pos : 0 < Real.exp x := Real.exp_pos x
  have hexp_inv : Real.exp (-x) = (Real.exp x)⁻¹ := Real.exp_neg x
  have hpoly_exp : 1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720 +
      x ^ 7 / 5040 + x ^ 8 / 40320 ≤ Real.exp x := by
    simpa [Finset.sum_range_succ, Nat.factorial] using hsum
  unfold ttDamp6
  rw [hexp_inv]
  have hstep : 6 * (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720) +
      x ^ 7 / 720 < 6 * Real.exp x := by
    have hx8 : 0 < 6 * (x ^ 8 / 40320) - x ^ 7 / 5040 := by
      have : 6 * (x ^ 8 / 40320) - x ^ 7 / 5040 = x ^ 7 * (3 * x - 4) / 20160 := by ring
      rw [this]
      have h1 : 0 < x ^ 7 := by positivity
      have h2 : 0 < 3 * x - 4 := by linarith
      positivity
    linarith
  have hdiv : (6 * (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720) +
      x ^ 7 / 720) * (Real.exp x)⁻¹ < 6 := by
    rw [mul_inv_lt_iff₀ hexp_pos]
    linarith
  linarith

theorem ttForceBalanceA_pos {c6 b rc : ℝ} (hc6 : 0 < c6) (hb : 0 < b) (hrc : 0 < rc)
    (hxc : 2 ≤ b * rc) :
    0 < ttForceBalanceA c6 b rc := by
  unfold ttForceBalanceA
  have hf := ttForceBalance_factor_pos hxc
  positivity

theorem ttPairPot_contact_neg {c6 b rc : ℝ} (hc6 : 0 < c6) (hb : 0 < b) (hrc : 0 < rc)
    (hxc : 8 ≤ b * rc) :
    ttPairPot (ttForceBalanceA c6 b rc) c6 b rc < 0 := by
  unfold ttPairPot ttForceBalanceA
  have hmul : Real.exp (b * rc) * Real.exp (-(b * rc)) = 1 := by
    rw [← Real.exp_add]; simp
  have hx0 : 0 < b * rc := by linarith
  have h1 : c6 * Real.exp (b * rc) / (b * rc ^ 7) *
      (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) * Real.exp (-(b * rc)) =
      c6 / (b * rc ^ 7) * (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) := by
    calc
      c6 * Real.exp (b * rc) / (b * rc ^ 7) *
          (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) * Real.exp (-(b * rc))
        = c6 * (Real.exp (b * rc) * Real.exp (-(b * rc))) / (b * rc ^ 7) *
          (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) := by ring
      _ = c6 / (b * rc ^ 7) * (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) := by
          rw [hmul, mul_one]
  rw [h1]
  have hf6pos : 0 < ttDamp6 (b * rc) := by
    have hfac := ttForceBalance_factor_pos (by linarith : 2 ≤ b * rc)
    have hterm : 0 < (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720 := by positivity
    linarith
  have hdiff : c6 / (b * rc ^ 7) * (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) -
      c6 * ttDamp6 (b * rc) / rc ^ 6 =
      -(c6 / (b * rc ^ 7)) * ((b * rc - 6) * ttDamp6 (b * rc) + (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) := by
    field_simp [ne_of_gt hb, ne_of_gt hrc]
    ring
  rw [show c6 / (b * rc ^ 7) * (6 * ttDamp6 (b * rc) - (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) -
      c6 * ttDamp6 (b * rc) / rc ^ 6 < 0 ↔
      -(c6 / (b * rc ^ 7)) * ((b * rc - 6) * ttDamp6 (b * rc) + (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720) < 0 by
    rw [hdiff]]
  have hpos1 : 0 < c6 / (b * rc ^ 7) := by positivity
  have hpos2 : 0 < (b * rc - 6) * ttDamp6 (b * rc) + (b * rc) ^ 7 * Real.exp (-(b * rc)) / 720 := by
    have hbr6 : 0 < b * rc - 6 := by linarith
    positivity
  nlinarith

/-! ## 3. Ashbaugh-Pratt RSPT Morphometric Interpolation -/

noncomputable def rsptC0 (kBT y : ℝ) : ℝ := -(kBT * Real.log (1 - y))
noncomputable def rsptC1 (kBT y rw : ℝ) : ℝ := 3 * y * kBT / (4 * Real.pi * (1 - y) * rw)

noncomputable def rsptMorphometricWork (kBT y rw gammaCP chi H A : ℝ) : ℝ :=
  rsptC0 kBT y * chi + rsptC1 kBT y rw * H + gammaCP * A

noncomputable def rsptSphereWork (kBT y rw gammaCP rm : ℝ) : ℝ :=
  rsptMorphometricWork kBT y rw gammaCP 1 (4 * Real.pi * rm) (4 * Real.pi * rm ^ 2)

theorem rspt_coeffs_pos {kBT y rw gammaCP : ℝ}
    (hkT : 0 < kBT) (hy0 : 0 < y) (hy1 : y < 1) (hrw : 0 < rw) (hg : 0 < gammaCP) :
    0 < rsptC0 kBT y ∧ 0 < rsptC1 kBT y rw ∧ 0 < gammaCP := by
  refine ⟨?_, ?_, hg⟩
  · unfold rsptC0
    have hlog : Real.log (1 - y) < 0 := Real.log_neg (by linarith) (by linarith)
    nlinarith
  · unfold rsptC1
    have h1y : 0 < 1 - y := by linarith
    have hpi : 0 < Real.pi := Real.pi_pos
    positivity

theorem rsptMorphometricWork_pos {kBT y rw gammaCP chi H A : ℝ}
    (hkT : 0 < kBT) (hy0 : 0 < y) (hy1 : y < 1) (hrw : 0 < rw) (hg : 0 < gammaCP)
    (hchi : 0 ≤ chi) (hH : 0 < H) (hA : 0 < A) :
    0 < rsptMorphometricWork kBT y rw gammaCP chi H A := by
  obtain ⟨hc0, hc1, hc2⟩ := rspt_coeffs_pos hkT hy0 hy1 hrw hg
  unfold rsptMorphometricWork
  nlinarith

theorem rsptSphereWork_C1_splice {kBT y rw gammaCP : ℝ} (hy1 : y < 1) (hrw : 0 < rw) :
    rsptSphereWork kBT y rw gammaCP 0 = -(kBT * Real.log (1 - y)) ∧
    HasDerivAt (fun rm => rsptSphereWork kBT y rw gammaCP rm)
      (3 * y * kBT / ((1 - y) * rw)) 0 := by
  constructor
  · unfold rsptSphereWork rsptMorphometricWork rsptC0
    ring
  · unfold rsptSphereWork rsptMorphometricWork rsptC1
    have h1 : HasDerivAt (fun _ : ℝ => rsptC0 kBT y * 1) 0 0 := hasDerivAt_const 0 _
    have h2 : HasDerivAt (fun rm => 3 * y * kBT / (4 * Real.pi * (1 - y) * rw) * (4 * Real.pi * rm))
        (3 * y * kBT / (4 * Real.pi * (1 - y) * rw) * (4 * Real.pi)) 0 := by
      have hid : HasDerivAt (fun rm : ℝ => 4 * Real.pi * rm) (4 * Real.pi) 0 := by
        simpa using (hasDerivAt_id (0 : ℝ)).const_mul (4 * Real.pi)
      exact hid.const_mul _
    have h3 : HasDerivAt (fun rm => gammaCP * (4 * Real.pi * rm ^ 2))
        (gammaCP * (4 * Real.pi * (2 * (0 : ℝ) ^ 1))) 0 :=
      ((hasDerivAt_pow 2 (0 : ℝ)).const_mul (4 * Real.pi)).const_mul gammaCP
    convert (h1.add h2).add h3 using 1
    have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
    have h1y : 1 - y ≠ 0 := by linarith
    have hrwne : rw ≠ 0 := ne_of_gt hrw
    field_simp [hpi, h1y, hrwne]
    ring

/-! ## 4. Unconditional Multi-Interval Grycuk R6 Born-Radius Bounds (`R <= B_R6 <= B_CFA`) -/

/-- Elementary 1-line cubic superadditivity identity: for `x >= y >= z >= 0`,
`(x - y + z)^3 <= x^3 - y^3 + z^3`, since the difference is `3(x - y)(y - z)(x + z) >= 0`. -/
theorem cubic_interval_prepend_le {x y z : ℝ} (hxy : y ≤ x) (hyz : z ≤ y) (hz : 0 ≤ z) :
    (x - y + z) ^ 3 ≤ x ^ 3 - y ^ 3 + z ^ 3 := by
  have hdiff : (x ^ 3 - y ^ 3 + z ^ 3) - (x - y + z) ^ 3 = 3 * (x - y) * (y - z) * (x + z) := by
    ring
  have h1 : 0 ≤ x - y := by linarith
  have h2 : 0 ≤ y - z := by linarith
  have h3 : 0 ≤ x + z := by linarith
  have hpos : 0 ≤ 3 * (x - y) * (y - z) * (x + z) := by positivity
  linarith

/-- Ordered disjoint exposed ray intervals `[a_k, b_k]` preceding an infinite tail `[a_tail, ∞)`. -/
inductive ValidRayIntervals : ℝ → List (ℝ × ℝ) → ℝ → Prop
  | tail {R a : ℝ} (hR : 0 < R) (hRa : R ≤ a) : ValidRayIntervals R [] a
  | cons {R a b aTail : ℝ} {rest : List (ℝ × ℝ)}
      (hR : 0 < R) (hRa : R ≤ a) (hab : a ≤ b)
      (hrest : ValidRayIntervals b rest aTail) :
      ValidRayIntervals R ((a, b) :: rest) aTail

/-- Per-ray CFA inverse-radius sum `∑ (1/a_k - 1/b_k) + 1/a_tail`. -/
noncomputable def rayInv1 : List (ℝ × ℝ) → ℝ → ℝ
  | [], aTail => 1 / aTail
  | (a, b) :: rest, aTail => (1 / a - 1 / b) + rayInv1 rest aTail

/-- Per-ray Grycuk R6 inverse-cubed sum `∑ (1/a_k^3 - 1/b_k^3) + 1/a_tail^3`. -/
noncomputable def rayInv3 : List (ℝ × ℝ) → ℝ → ℝ
  | [], aTail => 1 / aTail ^ 3
  | (a, b) :: rest, aTail => (1 / a ^ 3 - 1 / b ^ 3) + rayInv3 rest aTail

/-- Exact multi-interval per-ray theorem (proved by induction over arbitrary ordered disjoint
exposed intervals + infinite tail): `0 < S1 <= 1/R`, `0 < S3 <= 1/R^3`, AND `S1^3 <= S3`! -/
theorem multi_interval_ray_r6_bound {R aTail : ℝ} {ivs : List (ℝ × ℝ)}
    (hv : ValidRayIntervals R ivs aTail) :
    0 < rayInv1 ivs aTail ∧ rayInv1 ivs aTail ≤ 1 / R ∧
    0 < rayInv3 ivs aTail ∧ rayInv3 ivs aTail ≤ 1 / R ^ 3 ∧
    (rayInv1 ivs aTail) ^ 3 ≤ rayInv3 ivs aTail := by
  induction hv with
  | @tail R a hR hRa =>
    have ha : 0 < a := lt_of_lt_of_le hR hRa
    have ha3 : 0 < a ^ 3 := by positivity
    have hR3 : 0 < R ^ 3 := by positivity
    simp only [rayInv1, rayInv3]
    refine ⟨one_div_pos.mpr ha, one_div_le_one_div_of_le hR hRa,
            one_div_pos.mpr ha3, one_div_le_one_div_of_le hR3 (pow_le_pow_left₀ (le_of_lt hR) hRa 3), ?_⟩
    rw [div_pow, one_pow]
  | @cons R a b aTail rest hR hRa hab hrest ih =>
    obtain ⟨hs1_pos, hs1_le, hs3_pos, hs3_le, hcube⟩ := ih
    have ha : 0 < a := lt_of_lt_of_le hR hRa
    have hb : 0 < b := lt_of_lt_of_le ha hab
    have hinv_ab : 1 / b ≤ 1 / a := one_div_le_one_div_of_le ha hab
    have hinv_Ra : 1 / a ≤ 1 / R := one_div_le_one_div_of_le hR hRa
    have hinv3_ab : 1 / b ^ 3 ≤ 1 / a ^ 3 :=
      one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ (le_of_lt ha) hab 3)
    have hinv3_Ra : 1 / a ^ 3 ≤ 1 / R ^ 3 :=
      one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ (le_of_lt hR) hRa 3)
    simp only [rayInv1, rayInv3]
    refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
    have hprep := cubic_interval_prepend_le hinv_ab hs1_le (le_of_lt hs1_pos)
    have h1a3 : (1 / a) ^ 3 = 1 / a ^ 3 := by rw [div_pow, one_pow]
    have h1b3 : (1 / b) ^ 3 = 1 / b ^ 3 := by rw [div_pow, one_pow]
    have hrew : (1 / a - 1 / b) + rayInv1 rest aTail = 1 / a - 1 / b + rayInv1 rest aTail := by ring
    rw [hrew]
    linarith [hprep, h1a3, h1b3, hcube]

theorem bornRadiusR6_ge_vdw {R invB3 : ℝ} (hR : 0 < R) (hpos : 0 < invB3) (hle : invB3 ≤ 1 / R ^ 3) :
    R ≤ invB3 ^ (-(1 / 3 : ℝ)) := by
  have h1 : R ^ 3 ≤ invB3⁻¹ := by
    have h := one_div_le_one_div_of_le hpos hle
    simpa [one_div_one_div, one_div] using h
  have hpow : (R ^ (3 : ℝ)) ^ (1 / 3 : ℝ) ≤ (invB3⁻¹) ^ (1 / 3 : ℝ) :=
    Real.rpow_le_rpow (by positivity) (by simpa [Real.rpow_natCast] using h1) (by norm_num)
  have hleft : (R ^ (3 : ℝ)) ^ (1 / 3 : ℝ) = R := by
    rw [← Real.rpow_mul (le_of_lt hR)]
    norm_num
  have hright : (invB3⁻¹) ^ (1 / 3 : ℝ) = invB3 ^ (-(1 / 3 : ℝ)) := by
    rw [Real.inv_rpow (le_of_lt hpos), ← Real.rpow_neg (le_of_lt hpos)]
  linarith

theorem bornRadiusR6_monotone {invB3_1 invB3_2 : ℝ} (h1 : 0 < invB3_1) (h12 : invB3_1 ≤ invB3_2) :
    invB3_2 ^ (-(1 / 3 : ℝ)) ≤ invB3_1 ^ (-(1 / 3 : ℝ)) := by
  have h2 : 0 < invB3_2 := lt_of_lt_of_le h1 h12
  rw [Real.rpow_neg (le_of_lt h2), Real.rpow_neg (le_of_lt h1),
      ← Real.inv_rpow (le_of_lt h2), ← Real.inv_rpow (le_of_lt h1)]
  exact Real.rpow_le_rpow (by positivity) (inv_anti₀ h1 h12) (by norm_num)

theorem convex_cube_mean_le {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hsum : ∑ i ∈ s, w i = 1) (hx : ∀ i ∈ s, 0 ≤ x i) :
    (∑ i ∈ s, w i * x i) ^ 3 ≤ ∑ i ∈ s, w i * (x i) ^ 3 := by
  have hconv : ConvexOn ℝ (Set.Ici (0 : ℝ)) (fun t : ℝ => t ^ 3) :=
    convexOn_pow 3
  have hj := hconv.map_sum_le hw hsum (fun i hi => hx i hi)
  simpa [smul_eq_mul] using hj

theorem bornRadiusR6_le_bornRadiusCFA {invB_cfa invB3_r6 : ℝ}
    (hcfa : 0 < invB_cfa) (hr6 : 0 < invB3_r6) (hj : invB_cfa ^ 3 ≤ invB3_r6) :
    invB3_r6 ^ (-(1 / 3 : ℝ)) ≤ 1 / invB_cfa := by
  have hinv : invB3_r6⁻¹ ≤ (invB_cfa ^ 3)⁻¹ :=
    inv_anti₀ (by positivity) hj
  have hpow : (invB3_r6⁻¹) ^ (1 / 3 : ℝ) ≤ ((invB_cfa ^ 3)⁻¹) ^ (1 / 3 : ℝ) :=
    Real.rpow_le_rpow (by positivity) hinv (by norm_num)
  have hleft : (invB3_r6⁻¹) ^ (1 / 3 : ℝ) = invB3_r6 ^ (-(1 / 3 : ℝ)) := by
    rw [Real.inv_rpow (le_of_lt hr6), ← Real.rpow_neg (le_of_lt hr6)]
  have hright : ((invB_cfa ^ 3)⁻¹) ^ (1 / 3 : ℝ) = 1 / invB_cfa := by
    rw [Real.inv_rpow (by positivity), show invB_cfa ^ 3 = invB_cfa ^ (3 : ℝ) by norm_cast,
        ← Real.rpow_mul (le_of_lt hcfa)]
    norm_num [one_div]
  linarith

/-- Unconditional multi-interval ensemble theorem: for ANY finite convex quadrature over rays
`(w_m, ivs_m, aTail_m)` where each ray has valid ordered disjoint exposed intervals outside `R > 0`,
the resulting Grycuk R6 Born radius satisfies `R <= B_R6 <= B_CFA` unconditionally! -/
theorem ray_ensemble_bornR6_bounds {ι : Type*} (s : Finset ι) (R : ℝ) (hR : 0 < R)
    (w : ι → ℝ) (ivs : ι → List (ℝ × ℝ)) (aTail : ι → ℝ)
    (hw : ∀ m ∈ s, 0 ≤ w m) (hsum : ∑ m ∈ s, w m = 1)
    (hvalid : ∀ m ∈ s, ValidRayIntervals R (ivs m) (aTail m)) :
    let invB_cfa := ∑ m ∈ s, w m * rayInv1 (ivs m) (aTail m)
    let invB3_r6 := ∑ m ∈ s, w m * rayInv3 (ivs m) (aTail m)
    R ≤ invB3_r6 ^ (-(1 / 3 : ℝ)) ∧ invB3_r6 ^ (-(1 / 3 : ℝ)) ≤ 1 / invB_cfa := by
  intro invB_cfa invB3_r6
  have hray : ∀ m ∈ s,
      0 < rayInv1 (ivs m) (aTail m) ∧ rayInv1 (ivs m) (aTail m) ≤ 1 / R ∧
      0 < rayInv3 (ivs m) (aTail m) ∧ rayInv3 (ivs m) (aTail m) ≤ 1 / R ^ 3 ∧
      (rayInv1 (ivs m) (aTail m)) ^ 3 ≤ rayInv3 (ivs m) (aTail m) :=
    fun m hm => multi_interval_ray_r6_bound (hvalid m hm)
  have hne : ∃ m ∈ s, 0 < w m := by
    by_contra h
    push Not at h
    have hz : ∑ m ∈ s, w m = 0 := Finset.sum_eq_zero (fun m hm => le_antisymm (h m hm) (hw m hm))
    linarith
  obtain ⟨m0, hm0, hwm0⟩ := hne
  have hcfa_pos : 0 < invB_cfa := by
    have hterm : 0 < w m0 * rayInv1 (ivs m0) (aTail m0) := mul_pos hwm0 (hray m0 hm0).1
    have hge : w m0 * rayInv1 (ivs m0) (aTail m0) ≤ invB_cfa :=
      Finset.single_le_sum (fun m hm => mul_nonneg (hw m hm) (le_of_lt (hray m hm).1)) hm0
    linarith
  have hr6_pos : 0 < invB3_r6 := by
    have hterm : 0 < w m0 * rayInv3 (ivs m0) (aTail m0) := mul_pos hwm0 (hray m0 hm0).2.2.1
    have hge : w m0 * rayInv3 (ivs m0) (aTail m0) ≤ invB3_r6 :=
      Finset.single_le_sum (fun m hm => mul_nonneg (hw m hm) (le_of_lt (hray m hm).2.2.1)) hm0
    linarith
  have hr6_le : invB3_r6 ≤ 1 / R ^ 3 := by
    calc
      invB3_r6 = ∑ m ∈ s, w m * rayInv3 (ivs m) (aTail m) := rfl
      _ ≤ ∑ m ∈ s, w m * (1 / R ^ 3) :=
        Finset.sum_le_sum (fun m hm => mul_le_mul_of_nonneg_left (hray m hm).2.2.2.1 (hw m hm))
      _ = (∑ m ∈ s, w m) * (1 / R ^ 3) := by rw [← Finset.sum_mul]
      _ = 1 / R ^ 3 := by rw [hsum, one_mul]
  have hjensen : invB_cfa ^ 3 ≤ invB3_r6 := by
    calc
      invB_cfa ^ 3 ≤ ∑ m ∈ s, w m * (rayInv1 (ivs m) (aTail m)) ^ 3 :=
        convex_cube_mean_le s w (fun m => rayInv1 (ivs m) (aTail m)) hw hsum
          (fun m hm => le_of_lt (hray m hm).1)
      _ ≤ ∑ m ∈ s, w m * rayInv3 (ivs m) (aTail m) :=
        Finset.sum_le_sum (fun m hm => mul_le_mul_of_nonneg_left (hray m hm).2.2.2.2 (hw m hm))
  exact ⟨bornRadiusR6_ge_vdw hR hr6_pos hr6_le, bornRadiusR6_le_bornRadiusCFA hcfa_pos hr6_pos hjensen⟩

/-! ## 5. Algebraic Discriminant Step of Conformal Stereographic Arc Length -/

/-- Exact algebraic discriminant cancellation `A^2 - B^2 = 4 / D^2` behind the conformal
stereographic seam arc-length identity `2 * rho / sqrt(A^2 - B^2) = sin(alpha)`. -/
theorem conformal_arc_discriminant {uz ca sa D : ℝ}
    (hca : ca ^ 2 + sa ^ 2 = 1) (hD : D = ca - uz) (hDne : D ≠ 0) :
    (1 + (1 - uz ^ 2) / D ^ 2 + sa ^ 2 / D ^ 2) ^ 2 -
      4 * ((1 - uz ^ 2) / D ^ 2) * (sa ^ 2 / D ^ 2) = 4 / D ^ 2 := by
  have hD2 : D ^ 2 ≠ 0 := pow_ne_zero 2 hDne
  field_simp [hD2]
  have hsa2 : sa ^ 2 = 1 - ca ^ 2 := by linarith
  rw [hsa2, hD]
  ring

/-! ## 6. Positive Scaling of Variational Ordering & Upstream `LP095` Conjunction -/

theorem living_clr_le_frozen_clr {lamV V_eq V_frz V_bulk : ℝ}
    (hlam : 0 < lamV) (hvar : V_eq ≤ V_frz) :
    lamV * (V_eq - V_bulk) ≤ lamV * (V_frz - V_bulk) := by
  nlinarith

theorem stageA3_upstream_bridge
    {ι : Type*} [Fintype ι] {r uStar kBT y rw gammaCP : ℝ}
    (hr : 4 < r) (hu : 0 < uStar)
    (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i)
    (hkT : 0 < kBT) (hy0 : 0 < y) (hy1 : y < 1) (hrw : 0 < rw) (hg : 0 < gammaCP) :
    (0 ≤ frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s) ∧
    (0 < rsptC0 kBT y ∧ 0 < rsptC1 kBT y rw ∧ 0 < gammaCP) :=
  ⟨(livingDielectricEnergy_softening_excess hr hu w s hw hs).2,
    rspt_coeffs_pos hkT hy0 hy1 hrw hg⟩

end HydrationZeroPoint

#print axioms HydrationZeroPoint.e2Tail_hasDerivAt
#print axioms HydrationZeroPoint.e2Tail_pos
#print axioms HydrationZeroPoint.e2Tail_strictAntiOn
#print axioms HydrationZeroPoint.e2Tail_interval_pos
#print axioms HydrationZeroPoint.ttDamp6_hasDerivAt
#print axioms HydrationZeroPoint.ttPairForce_zero_at_contact
#print axioms HydrationZeroPoint.ttForceBalance_factor_pos
#print axioms HydrationZeroPoint.ttForceBalanceA_pos
#print axioms HydrationZeroPoint.ttPairPot_contact_neg
#print axioms HydrationZeroPoint.rspt_coeffs_pos
#print axioms HydrationZeroPoint.rsptMorphometricWork_pos
#print axioms HydrationZeroPoint.rsptSphereWork_C1_splice
#print axioms HydrationZeroPoint.cubic_interval_prepend_le
#print axioms HydrationZeroPoint.multi_interval_ray_r6_bound
#print axioms HydrationZeroPoint.bornRadiusR6_ge_vdw
#print axioms HydrationZeroPoint.bornRadiusR6_monotone
#print axioms HydrationZeroPoint.convex_cube_mean_le
#print axioms HydrationZeroPoint.bornRadiusR6_le_bornRadiusCFA
#print axioms HydrationZeroPoint.ray_ensemble_bornR6_bounds
#print axioms HydrationZeroPoint.conformal_arc_discriminant
#print axioms HydrationZeroPoint.living_clr_le_frozen_clr
#print axioms HydrationZeroPoint.stageA3_upstream_bridge
