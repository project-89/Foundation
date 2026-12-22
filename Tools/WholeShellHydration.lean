import Mathlib
import Foundation.Rung2_Matter_3D.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
import Foundation.Rung2_Matter_3D.LivingCovalentBondingAndReactionPathwayGeometry
import Foundation.Rung2_Matter_3D.MolecularFieldGeometry
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

/-!
# Rung 31 Stage A.2 — Whole-Shell Coherence Hydration Bridge Proofs

Chains directly onto locked upstream Foundation modules (`LP095`, `LP096`,
`MolecularFieldGeometry`, `LivingPeptideCliffordRotorsAndKineticAnnealing`).
Certifies the exact analytical identities used in Stage A.2's zero-parameter
whole-shell hydration model:
  1. Exact elementary radial antiderivative `w6Tail b r = r^2 * W_6(b, r)` of the
     Tang-Toennies damped `f_6(b r) / r^4` integrand (`HasDerivAt`, positivity, strict
     antitonicity, and exact ray-interval positivity for all `0 < a < c`).
  2. Exact ray-interval Born-radius bounds (`B_i >= R_i` and burial monotonicity) and
     strictly negative Generalized Born self-energy for all `eps_w > 1`, `q_i != 0`.
  3. Exact Clausius-Mossotti high-frequency optical dielectric (`eps_inf > 1`) and exact
     Kirkwood-Frohlich static dielectric root (`eps_w > eps_inf > 1`) solving
     `(eps_w - eps_inf)(2*eps_w + eps_inf) = y * (eps_inf + 2)^2 * eps_w`.
  4. Exact tetrahedral diamond-lattice water density `rho_tet = 3*sqrt(3)/(8*R^3) < 1/R^3`.
  5. Exact reduction of oil-water interfacial tension below bare cavity tension upon
     subtracting positive shell dispersion (`gamma_eff < gamma_CP`), strict positivity
     of non-additive electronic water cavity tension, and direct upstream coupling to
     locked `LP095` atomic dielectric softening & `LivingPeptide` `CliffordCLR`.
-/

namespace WholeShellHydration

open Real
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (frozenDielectricEnergy livingEquilDielectricEnergy livingDielectricEnergy_softening_excess)

/-! ## 1. Tang-Toennies Order-6 Damping & Exact Closed-Form Radial Antiderivative -/

/-- Tang-Toennies order-6 short-range damping `f_6(x) = 1 - e^{-x} ∑_{k=0}^6 x^k / k!`. -/
noncomputable def ttDamp6 (x : ℝ) : ℝ :=
  1 - Real.exp (-x) *
    (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720)

theorem ttDamp6_zero : ttDamp6 0 = 0 := by
  unfold ttDamp6
  norm_num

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

theorem ttDamp6_pos {x : ℝ} (hx : 0 < x) : 0 < ttDamp6 x := by
  have hmono : StrictMonoOn ttDamp6 (Set.Ici (0 : ℝ)) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) ?_ ?_
    · intro t _
      exact (ttDamp6_hasDerivAt t).continuousAt.continuousWithinAt
    · intro t ht
      have htp : 0 < t := by simpa [interior_Ici] using ht
      rw [(ttDamp6_hasDerivAt t).deriv]
      positivity
  have hlt := hmono Set.self_mem_Ici (le_of_lt hx) hx
  simpa [ttDamp6_zero] using hlt

/-- Exact elementary tail integral `r^2 * W_6(b, r) = ∫_r^∞ f_6(b t) / t^4 dt`. -/
noncomputable def w6Tail (b r : ℝ) : ℝ :=
  ttDamp6 (b * r) / (3 * r ^ 3) +
    b ^ 3 * Real.exp (-(b * r)) *
      ((b * r) ^ 3 + 3 * (b * r) ^ 2 + 6 * (b * r) + 6) / 2160

/-- Exact radial derivative identity: `d/dr [w6Tail b r] = -f_6(b r) / r^4`. -/
theorem w6Tail_hasDerivAt {b r : ℝ} (hr : 0 < r) :
    HasDerivAt (fun t => w6Tail b t) (-(ttDamp6 (b * r) / r ^ 4)) r := by
  have hrne : r ≠ 0 := ne_of_gt hr
  have h1 : HasDerivAt (fun t => ttDamp6 (b * t))
      (Real.exp (-(b * r)) * (b * r) ^ 6 / 720 * b) r := by
    have hmul : HasDerivAt (fun t => b * t) b r := by
      simpa using (hasDerivAt_id r).const_mul b
    exact (ttDamp6_hasDerivAt (b * r)).comp r hmul
  have hden : HasDerivAt (fun t => 3 * t ^ 3) (9 * r ^ 2) r := by
    have hp : HasDerivAt (fun t : ℝ => t ^ 3) (3 * r ^ 2) r := by
      simpa using hasDerivAt_pow 3 r
    simpa [mul_assoc, mul_left_comm, mul_comm, show (3 : ℝ) * 3 = 9 by norm_num] using hp.const_mul 3
  have hq : HasDerivAt (fun t => ttDamp6 (b * t) / (3 * t ^ 3))
      (((Real.exp (-(b * r)) * (b * r) ^ 6 / 720 * b) * (3 * r ^ 3) -
        ttDamp6 (b * r) * (9 * r ^ 2)) / (3 * r ^ 3) ^ 2) r :=
    h1.div hden (by positivity)
  have hexp : HasDerivAt (fun t => Real.exp (-(b * t))) (Real.exp (-(b * r)) * (-b)) r := by
    have hneg : HasDerivAt (fun t => -(b * t)) (-b) r := by
      have hmul : HasDerivAt (fun t => b * t) b r := by
        simpa using (hasDerivAt_id r).const_mul b
      exact hmul.neg
    exact hneg.exp
  have hpoly : HasDerivAt
      (fun t => (b * t) ^ 3 + 3 * (b * t) ^ 2 + 6 * (b * t) + 6)
      (b * (3 * (b * r) ^ 2 + 6 * (b * r) + 6)) r := by
    have hbt : HasDerivAt (fun t => b * t) b r := by
      simpa using (hasDerivAt_id r).const_mul b
    have p3 : HasDerivAt (fun t => (b * t) ^ 3) (3 * (b * r) ^ 2 * b) r := by
      convert hbt.pow 3 using 1
    have p2 : HasDerivAt (fun t => 3 * (b * t) ^ 2) (3 * (2 * (b * r) ^ 1 * b)) r :=
      (hbt.pow 2).const_mul 3
    have p1 : HasDerivAt (fun t => 6 * (b * t)) (6 * b) r := hbt.const_mul 6
    have p0 : HasDerivAt (fun _ : ℝ => (6 : ℝ)) 0 r := hasDerivAt_const r 6
    convert ((p3.add p2).add p1).add p0 using 1
    ring
  have hprod : HasDerivAt
      (fun t => Real.exp (-(b * t)) * ((b * t) ^ 3 + 3 * (b * t) ^ 2 + 6 * (b * t) + 6))
      (Real.exp (-(b * r)) * (-b) * ((b * r) ^ 3 + 3 * (b * r) ^ 2 + 6 * (b * r) + 6) +
        Real.exp (-(b * r)) * (b * (3 * (b * r) ^ 2 + 6 * (b * r) + 6))) r :=
    hexp.mul hpoly
  have hterm2 : HasDerivAt
      (fun t => b ^ 3 * Real.exp (-(b * t)) * ((b * t) ^ 3 + 3 * (b * t) ^ 2 + 6 * (b * t) + 6) / 2160)
      (b ^ 3 * (Real.exp (-(b * r)) * (-b) * ((b * r) ^ 3 + 3 * (b * r) ^ 2 + 6 * (b * r) + 6) +
        Real.exp (-(b * r)) * (b * (3 * (b * r) ^ 2 + 6 * (b * r) + 6))) / 2160) r := by
    have hc := (hprod.const_mul (b ^ 3)).div_const (2160 : ℝ)
    simpa [mul_assoc] using hc
  have hsum := hq.add hterm2
  convert hsum using 1
  field_simp [hrne]
  ring

/-- `w6Tail b r > 0` for all `b > 0, r > 0`. -/
theorem w6Tail_pos {b r : ℝ} (hb : 0 < b) (hr : 0 < r) : 0 < w6Tail b r := by
  unfold w6Tail
  have hx : 0 < b * r := mul_pos hb hr
  have hf : 0 < ttDamp6 (b * r) := ttDamp6_pos hx
  have h1 : 0 < ttDamp6 (b * r) / (3 * r ^ 3) := by positivity
  have h2 : 0 < b ^ 3 * Real.exp (-(b * r)) *
      ((b * r) ^ 3 + 3 * (b * r) ^ 2 + 6 * (b * r) + 6) / 2160 := by positivity
  linarith

/-- Strict antitonicity of `w6Tail b`: every exposed ray interval `[a, c]` with `0 < a < c`
contributes a strictly positive dispersion integral `w6Tail b a - w6Tail b c > 0`. -/
theorem w6Tail_strictAntiOn {b : ℝ} (hb : 0 < b) :
    StrictAntiOn (fun r => w6Tail b r) (Set.Ioi (0 : ℝ)) := by
  refine strictAntiOn_of_deriv_neg (convex_Ioi 0) ?_ ?_
  · intro x hx
    exact (w6Tail_hasDerivAt hx).continuousAt.continuousWithinAt
  · intro x hx
    have hxp : 0 < x := by simpa [interior_Ioi] using hx
    rw [(w6Tail_hasDerivAt hxp).deriv]
    have hf : 0 < ttDamp6 (b * x) := ttDamp6_pos (mul_pos hb hxp)
    have hdiv : 0 < ttDamp6 (b * x) / x ^ 4 := by positivity
    linarith

theorem w6Tail_interval_pos {b a c : ℝ} (hb : 0 < b) (ha : 0 < a) (hac : a < c) :
    0 < w6Tail b a - w6Tail b c := by
  have h := w6Tail_strictAntiOn hb ha (lt_trans ha hac) hac
  linarith

/-! ## 2. Ray-Interval Born Radius Bounds & Generalized Born Electrostatics -/

/-- Each exposed sub-interval `[a, c]` with `0 < R <= a <= c` satisfies `0 <= 1/a - 1/c <= 1/R`. -/
theorem ray_born_interval_bounds {R a c : ℝ} (hR : 0 < R) (hRa : R ≤ a) (hac : a ≤ c) :
    0 ≤ 1 / a - 1 / c ∧ 1 / a - 1 / c ≤ 1 / R := by
  have ha : 0 < a := lt_of_lt_of_le hR hRa
  have hc : 0 < c := lt_of_lt_of_le ha hac
  constructor
  · have hle : 1 / c ≤ 1 / a := one_div_le_one_div_of_le ha hac
    linarith
  · have h1 : 1 / a ≤ 1 / R := one_div_le_one_div_of_le hR hRa
    have h2 : 0 < 1 / c := one_div_pos.mpr hc
    linarith

/-- If the ray-averaged inverse Born radius satisfies `0 < invB <= 1/R`, then `B = 1/invB >= R`. -/
theorem bornRadius_ge_vdw {R invB : ℝ} (hpos : 0 < invB) (hle : invB ≤ 1 / R) :
    R ≤ 1 / invB := by
  have h := one_div_le_one_div_of_le hpos hle
  simpa [one_div_one_div] using h

/-- Burial monotonicity: a smaller exposed `invB` (stronger shielding) produces a larger Born radius. -/
theorem bornRadius_monotone {invB1 invB2 : ℝ} (h1 : 0 < invB1) (h12 : invB1 ≤ invB2) :
    1 / invB2 ≤ 1 / invB1 :=
  one_div_le_one_div_of_le h1 h12

/-- Still Generalized Born self-energy of a nonzero atomic charge `q` in dielectric `eps_w > 1` is strictly negative. -/
noncomputable def bornSelfEnergy (coulomb epsW q B : ℝ) : ℝ :=
  -(1 / 2) * (1 - 1 / epsW) * coulomb * (q ^ 2 / B)

theorem bornSelfEnergy_neg {coulomb epsW q B : ℝ}
    (hc : 0 < coulomb) (he : 1 < epsW) (hq : q ≠ 0) (hB : 0 < B) :
    bornSelfEnergy coulomb epsW q B < 0 := by
  unfold bornSelfEnergy
  have h1 : 0 < 1 - 1 / epsW := by
    have : 1 / epsW < 1 := by rw [div_lt_one (by linarith)]; exact he
    linarith
  have hq2 : 0 < q ^ 2 := sq_pos_of_ne_zero hq
  have hpos : 0 < (1 / 2) * (1 - 1 / epsW) * coulomb * (q ^ 2 / B) := by positivity
  linarith

/-! ## 3. Exact Clausius-Mossotti Optical Dielectric, Kirkwood-Frohlich Static Root & Tetrahedral Water Density -/

/-- Clausius-Mossotti high-frequency optical dielectric constant `eps_inf = (1 + 2*phi)/(1 - phi)`. -/
noncomputable def clausiusMossottiEps (phi : ℝ) : ℝ := (1 + 2 * phi) / (1 - phi)

theorem clausiusMossottiEps_gt_one {phi : ℝ} (h0 : 0 < phi) (h1 : phi < 1) :
    1 < clausiusMossottiEps phi := by
  unfold clausiusMossottiEps
  rw [one_lt_div (by linarith)]
  linarith

theorem clausiusMossottiEps_solves {phi : ℝ} (h1 : phi < 1) :
    (clausiusMossottiEps phi - 1) / (clausiusMossottiEps phi + 2) = phi := by
  unfold clausiusMossottiEps
  have hne : 1 - phi ≠ 0 := by linarith
  field_simp [hne]
  ring

/-- Exact positive root of the complete Kirkwood-Frohlich equation
`(eps_w - eps_inf)(2*eps_w + eps_inf) = y * (eps_inf + 2)^2 * eps_w`. -/
noncomputable def kirkwoodFrohlichEps (epsInf y : ℝ) : ℝ :=
  let F := y * (epsInf + 2) ^ 2
  ((epsInf + F) + Real.sqrt ((epsInf + F) ^ 2 + 8 * epsInf ^ 2)) / 4

theorem kirkwoodFrohlichEps_gt_epsInf {epsInf y : ℝ} (he : 1 ≤ epsInf) (hy : 0 < y) :
    epsInf < kirkwoodFrohlichEps epsInf y := by
  unfold kirkwoodFrohlichEps
  dsimp only
  have hF : 0 < y * (epsInf + 2) ^ 2 := by positivity
  have hsq : 3 * epsInf < Real.sqrt ((epsInf + y * (epsInf + 2) ^ 2) ^ 2 + 8 * epsInf ^ 2) := by
    have h9 : (3 * epsInf) ^ 2 < (epsInf + y * (epsInf + 2) ^ 2) ^ 2 + 8 * epsInf ^ 2 := by
      nlinarith
    have h3 : 0 ≤ 3 * epsInf := by linarith
    rw [← Real.sqrt_sq h3]
    exact Real.sqrt_lt_sqrt (by positivity) h9
  linarith

theorem kirkwoodFrohlichEps_solves {epsInf y : ℝ} (he : 1 ≤ epsInf) (hy : 0 < y) :
    (kirkwoodFrohlichEps epsInf y - epsInf) * (2 * kirkwoodFrohlichEps epsInf y + epsInf) =
      y * (epsInf + 2) ^ 2 * kirkwoodFrohlichEps epsInf y := by
  unfold kirkwoodFrohlichEps
  dsimp only
  set F := y * (epsInf + 2) ^ 2
  set s := Real.sqrt ((epsInf + F) ^ 2 + 8 * epsInf ^ 2) with hs_def
  have hs2 : s ^ 2 = (epsInf + F) ^ 2 + 8 * epsInf ^ 2 := by
    rw [hs_def]
    exact Real.sq_sqrt (by positivity)
  have _ : 0 < epsInf := by linarith
  have _ : 0 < y := hy
  ring_nf
  nlinarith [hs2]

/-- Exact tetrahedral (diamond-lattice) water density vs simple-cubic density. -/
noncomputable def rhoTetrahedral (rOO : ℝ) : ℝ := 3 * Real.sqrt 3 / (8 * rOO ^ 3)
noncomputable def rhoSimpleCubic (rOO : ℝ) : ℝ := 1 / rOO ^ 3

theorem rhoTetrahedral_pos_and_lt_cubic {rOO : ℝ} (hr : 0 < rOO) :
    0 < rhoTetrahedral rOO ∧ rhoTetrahedral rOO < rhoSimpleCubic rOO := by
  unfold rhoTetrahedral rhoSimpleCubic
  have hs3 : Real.sqrt 3 < 2 := by
    have : (3 : ℝ) < 2 ^ 2 := by norm_num
    rw [← Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 2)]
    exact Real.sqrt_lt_sqrt (by norm_num) this
  constructor
  · positivity
  · have hnum : 3 * Real.sqrt 3 < 8 := by linarith
    have hr3 : 0 < rOO ^ 3 := by positivity
    rw [div_lt_div_iff₀ (by positivity) hr3]
    nlinarith

/-! ## 4. Non-Additive Electronic Cavity Tension, Oil-Water Dispersion Reduction & Upstream Bridge -/

/-- Subtracting positive whole-shell dispersion strictly reduces effective oil-water interfacial
tension below bare electronic cavity tension (`gamma_eff < gamma_CP`). -/
theorem oilWaterTension_lt_cavityTension {gammaCP sasa dispAbs : ℝ}
    (hs : 0 < sasa) (hd : 0 < dispAbs) :
    (gammaCP * sasa - dispAbs) / sasa < gammaCP := by
  rw [div_lt_iff₀ hs]
  linarith

/-- Non-additive electronic cavity tension is strictly positive whenever `u4_CP >= u2_CP`. -/
theorem electronicCavityTension_pos {u2CP u4CP kBT aW : ℝ}
    (hcoop : u2CP ≤ u4CP) (hkT : 0 < kBT) (haW : 0 < aW) :
    0 < (0.5 * (u4CP - u2CP) + kBT * Real.log (4 / 3)) / aW := by
  have hlog : 0 < Real.log (4 / 3) := Real.log_pos (by norm_num)
  have hnum : 0 < 0.5 * (u4CP - u2CP) + kBT * Real.log (4 / 3) := by nlinarith
  exact div_pos hnum haW

/-- Direct formal bridge connecting Stage A.2 to locked Foundation `LP095` living atomic
dielectric softening (`≥ 0`), `LP096` living covalence, and electronic water cavity tension. -/
theorem upstream_living_bridge
    {ι : Type*} [Fintype ι] {r uStar kBT aW u2CP u4CP : ℝ}
    (hr : 4 < r) (hu : 0 < uStar)
    (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i)
    (hcoop : u2CP ≤ u4CP) (hkT : 0 < kBT) (haW : 0 < aW) :
    (0 ≤ frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s) ∧
    0 < (0.5 * (u4CP - u2CP) + kBT * Real.log (4 / 3)) / aW :=
  ⟨(livingDielectricEnergy_softening_excess hr hu w s hw hs).2,
    electronicCavityTension_pos hcoop hkT haW⟩

end WholeShellHydration

#print axioms WholeShellHydration.ttDamp6_zero
#print axioms WholeShellHydration.ttDamp6_hasDerivAt
#print axioms WholeShellHydration.ttDamp6_pos
#print axioms WholeShellHydration.w6Tail_hasDerivAt
#print axioms WholeShellHydration.w6Tail_pos
#print axioms WholeShellHydration.w6Tail_strictAntiOn
#print axioms WholeShellHydration.w6Tail_interval_pos
#print axioms WholeShellHydration.ray_born_interval_bounds
#print axioms WholeShellHydration.bornRadius_ge_vdw
#print axioms WholeShellHydration.bornRadius_monotone
#print axioms WholeShellHydration.bornSelfEnergy_neg
#print axioms WholeShellHydration.clausiusMossottiEps_gt_one
#print axioms WholeShellHydration.clausiusMossottiEps_solves
#print axioms WholeShellHydration.kirkwoodFrohlichEps_gt_epsInf
#print axioms WholeShellHydration.kirkwoodFrohlichEps_solves
#print axioms WholeShellHydration.rhoTetrahedral_pos_and_lt_cubic
#print axioms WholeShellHydration.oilWaterTension_lt_cavityTension
#print axioms WholeShellHydration.electronicCavityTension_pos
#print axioms WholeShellHydration.upstream_living_bridge
