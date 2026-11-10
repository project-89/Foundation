/-
Rung 0 (mathematics the program uses; DESIGN 11.219, 11.220) — THE TRIANGLE IS THE SEED OF THE COUPLING SPACE: ITS COLD
METRIC IS A LINE OF SCALE TIMES A PLANE OF SHAPE WITH THE HYPERBOLIC FORM; THE SHAPES FILL THE IDEAL TRIANGLE; A SIDE
IS A TREE, THE INSIDE IS THE CYCLE, A CORNER IS THE QUOTIENT; THE TRIANGLE IS EXACTLY A CHAIN OF TWO BONDS PLUS ONE
DIRECTION, AND THAT DIRECTION GOES DARK AT A CORNER; A FLUX BETWEEN BONDS SETS THE STRENGTH OF THE ONE BOND THEY FOLD
INTO, FROM THEIR SUM DOWN TO NOTHING.

WHY. Michael asked how many dimensions the memory space has at what scale, what shape learning turns it into, and for
a small seed of the whole structure. DESIGN 11.219 reads the space of couplings as a manifold whose metric is the
covariance of the bonds' coherences (`GibbsMetric.lean`), and finds the seed in three units: the triangle is the
smallest graph that holds a tree (a side), a cycle (the inside) and a quotient (a corner). This file proves the
triangle's exact algebra at low temperature, so that the three words have one checked meaning.

THE MODEL. Three units; couplings `a` (bond 1-3), `b` (bond 2-3), `c` (bond 1-2). `tau a b c = a b + b c + c a` is the
triangle's spanning-tree polynomial: one term for each way of keeping two bonds. `triMetric a b c da db dc` is the
squared length of a small change `(da, db, dc)` of the couplings at low temperature. A triangle's shape is the point
`(shapeX, sqrt shapeYsq)` of the upper half plane, `shapeX = -c / (b + c)`, `shapeYsq = tau / (b + c) ^ 2`. Taking unit
2 out leaves one bond `aEff = a + b c / (b + c)` (bond `a` beside the path through unit 2) and unit 2's own stiffness
`b + c`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `tri_split`, `tri_split_path` (SCALE TIMES SHAPE): the metric is `(d log tau) ^ 2 / 4 + (dx ^ 2 + dy ^ 2) / y ^ 2`,
  for every change of the couplings and along every differentiable path: a flat line times the hyperbolic form.
* `triMetric_eq_neg_half_hess` (THE POTENTIAL): along every straight line of couplings the metric is minus half the
  second derivative of `log tau`.
* `shapeX_gt`, `shapeX_lt`, `shape_circle`, `shape_circle_pos`, `shape_onto`, `shape_scale`, `shape_determines`,
  `shape_centre` (THE IDEAL TRIANGLE): shapes lie between the lines `x = -1` and `x = 0` and above the half circle on
  them; every such point is a shape; scaling the couplings keeps the shape; two triangles with one shape differ by
  scale only; equal couplings sit at `(-1/2, sqrt 3 / 2)`.
* `tri_tree_face`, `shape_on_side`, `tri_cross` (A SIDE IS A TREE, THE INSIDE IS THE CYCLE): with one bond dead the
  metric is that of two bonds that do not see each other, and the shape sits on a side; with all three alive the
  entry between two bonds is the square of the third bond over `2 tau ^ 2`.
* `tau_eq_mul_aEff`, `shapeYsq_eq`, `tri_chain_split`, `tri_chain_path` (A CHAIN PLUS ONE DIRECTION): `tau` is unit 2's
  stiffness times the bond left when it is taken out, and the metric is the metric of that chain of two bonds,
  `(d log aEff) ^ 2 / 2 + (d log (b + c)) ^ 2 / 2`, plus `(b + c) / aEff` times `dx ^ 2`, where `x` is the share of
  unit 2's stiffness on each of its two bonds. The height of the shape is the ratio of the chain's two bonds.
* `le_aEff`, `aEff_le`, `fold_weight_le`, `tri_fold_pure`, `tri_fold_plain`, `tri_fold_pure_le` (A CORNER IS THE
  QUOTIENT): `a <= aEff <= a + (b + c) / 4`; the weight of the direction `x` is at most `(b + c) / a`; moving strength
  `t` between unit 2's two bonds with the chain held fixed costs exactly `t ^ 2 / tau`, at most `t ^ 2 / (a (b + c))`.
  When bond `a` is far the strongest, which of unit 2's bonds holds the strength stops mattering.
* `flux_fold`, `flux_strength_range`, `flux_equal_bonds`, `flux_open`, `flux_closed` (THE FLUX GATE): two bonds whose
  preferred phases differ by `F` act as one bond of squared strength `a ^ 2 + b ^ 2 + 2 a b cos F`, between
  `(a - b) ^ 2` and `(a + b) ^ 2`; equal bonds give `(2 a cos (F / 2)) ^ 2`; no flux adds them; half a turn with equal
  bonds cancels them at every phase.
* `fold_many`, `fold_many_le`, `fold_many_aligned` (ANY NUMBER OF BONDS): bonds to units held at fixed phases act as
  one bond whose strength is the length of the sum of their phasors, never more than the strengths added up, and
  equal to their sum when the phases agree.
* `series_along_line`, `series_bend` (THE SERIES LAW ALONG A WRITE): along a straight write of the couplings the
  bond a unit leaves between two of its neighbours, `p q / s`, moves along a straight line plus one bent term,
  `t ^ 2 u v / (s + t c)`; the bend `u v / s` is the unit's stiffness times the rates of its two shares. A write
  that leaves the unit's shares alone moves the bond in a straight line.

SCOPE.
* The object is the form `triMetric`. That it is the low-temperature limit of the covariance metric of three coupled
  oscillators (the table of `GibbsMetric.lean` as the temperature falls) is DESIGN 11.219's derivation, checked by
  number; it is not a theorem here.
* The hyperbolic plane is named, not built. The theorems give the form of the metric and the region the shapes fill;
  geodesics, distances and the area of the region are not formalized.
* Taking a unit out of a larger graph (the star-mesh step) is standard mathematics; only the triangle is proven here,
  with the series law along a write for one pair of neighbours. The step on four units is a number in DESIGN 11.220.
* The metric at higher temperature and every curvature in DESIGN 11.219 are numbers, not theorems.
* `flux_fold`'s squared strength is the law of cosines the canon already has as `EPWriteGrowth.twoCue_normSq`; what
  is added here is the identity of the two energies at every phase, the range, and the case of any number of bonds.
  The canon's quotients of locked clusters (`ApproximateLockedQuotient.lean` and its neighbours) are the row with no
  flux.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.TriangleSeed
open Foundation.Meta

/-! ## The triangle's cold metric -/

/-- The spanning-tree polynomial of the triangle with couplings `a`, `b`, `c`: one term for each pair of bonds. -/
def tau (a b c : ℝ) : ℝ := a * b + b * c + c * a

/-- The change of `tau` along a direction `(da, db, dc)` of the couplings. -/
def dtau (a b c da db dc : ℝ) : ℝ := (b + c) * da + (a + c) * db + (a + b) * dc

/-- The cold metric of the triangle on a direction `(da, db, dc)` of its couplings. -/
noncomputable def triMetric (a b c da db dc : ℝ) : ℝ :=
  ((b + c) ^ 2 * da ^ 2 + (a + c) ^ 2 * db ^ 2 + (a + b) ^ 2 * dc ^ 2
    + 2 * c ^ 2 * da * db + 2 * b ^ 2 * da * dc + 2 * a ^ 2 * db * dc) / (2 * tau a b c ^ 2)

/-- The first shape coordinate: minus the share of `c` in the pair `b`, `c`. -/
noncomputable def shapeX (b c : ℝ) : ℝ := -c / (b + c)

/-- The square of the second shape coordinate. -/
noncomputable def shapeYsq (a b c : ℝ) : ℝ := tau a b c / (b + c) ^ 2

/-- The rate of the first shape coordinate along a direction `(db, dc)`. -/
noncomputable def dshapeX (b c db dc : ℝ) : ℝ := (c * db - b * dc) / (b + c) ^ 2

theorem tau_pos {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) : 0 < tau a b c := by
  unfold tau
  positivity

theorem shapeYsq_pos {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) : 0 < shapeYsq a b c :=
  div_pos (tau_pos ha hb hc) (pow_pos (add_pos hb hc) 2)

/-- **The split into scale and shape.** The triangle's metric is a quarter of the squared rate of `log tau` (scale),
plus the squared rate of `log y` and the squared rate of `x` over `y ^ 2` (the hyperbolic plane's metric on the shape
`(x, y)`). -/
theorem tri_split {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (da db dc : ℝ) :
    triMetric a b c da db dc
      = (dtau a b c da db dc / tau a b c) ^ 2 / 4
        + (dtau a b c da db dc / (2 * tau a b c) - (db + dc) / (b + c)) ^ 2
        + dshapeX b c db dc ^ 2 / shapeYsq a b c := by
  have hτ : a * b + b * c + c * a ≠ 0 := (tau_pos ha hb hc).ne'
  have hbc : b + c ≠ 0 := (add_pos hb hc).ne'
  simp only [triMetric, dtau, tau, dshapeX, shapeYsq]
  field_simp
  ring

/-! ## The triangle is a chain of two bonds plus one direction -/

/-- The bond left between units 1 and 3 when unit 2 is taken out: bond `a` in parallel with `b` and `c` in series. -/
noncomputable def aEff (a b c : ℝ) : ℝ := a + b * c / (b + c)

/-- The rate of `aEff` along a direction `(da, db, dc)`. -/
noncomputable def daEff (b c da db dc : ℝ) : ℝ := da + (c ^ 2 * db + b ^ 2 * dc) / (b + c) ^ 2

/-- **Taking a unit out.** The tree polynomial is the unit's own stiffness `b + c` times the bond that is left. -/
theorem tau_eq_mul_aEff {a b c : ℝ} (hbc : b + c ≠ 0) : tau a b c = (b + c) * aEff a b c := by
  simp only [tau, aEff]
  field_simp
  ring

theorem aEff_pos {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) : 0 < aEff a b c := by
  unfold aEff
  positivity

/-- The second shape coordinate, squared, is the ratio of the chain's two bonds. -/
theorem shapeYsq_eq {a b c : ℝ} (hbc : b + c ≠ 0) : shapeYsq a b c = aEff a b c / (b + c) := by
  rw [shapeYsq, tau_eq_mul_aEff hbc]
  field_simp

/-- **The triangle is a chain of two bonds plus one direction.** Its metric is the tree metric of the two bonds
`aEff` and `b + c` (half the squared rate of each logarithm), plus the squared rate of the share `x` with weight
`(b + c) / aEff`. -/
theorem tri_chain_split {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (da db dc : ℝ) :
    triMetric a b c da db dc
      = (daEff b c da db dc / aEff a b c) ^ 2 / 2 + ((db + dc) / (b + c)) ^ 2 / 2
        + (b + c) / aEff a b c * dshapeX b c db dc ^ 2 := by
  have hτ : a * b + b * c + c * a ≠ 0 := (tau_pos ha hb hc).ne'
  have hbc : b + c ≠ 0 := (add_pos hb hc).ne'
  have hA : aEff a b c = (a * b + b * c + c * a) / (b + c) := by
    simp only [aEff]
    field_simp
    ring
  rw [hA]
  simp only [triMetric, tau, daEff, dshapeX]
  field_simp
  ring

/-! ## The coordinates along a path of couplings -/

section Path

variable {a b c : ℝ → ℝ} {da db dc t : ℝ}

/-- Along a path of couplings `tau` moves at `dtau`. -/
theorem tau_hasDerivAt (ha : HasDerivAt a da t) (hb : HasDerivAt b db t) (hc : HasDerivAt c dc t) :
    HasDerivAt (fun s => tau (a s) (b s) (c s)) (dtau (a t) (b t) (c t) da db dc) t := by
  have h : HasDerivAt (fun s => a s * b s + b s * c s + c s * a s)
      (da * b t + a t * db + (db * c t + b t * dc) + (dc * a t + c t * da)) t :=
    ((ha.mul hb).add (hb.mul hc)).add (hc.mul ha)
  simp only [tau, dtau]
  convert h using 1
  ring

/-- Along a path of couplings the share `x` moves at `dshapeX`. -/
theorem shapeX_hasDerivAt (hb : HasDerivAt b db t) (hc : HasDerivAt c dc t) (hbc : b t + c t ≠ 0) :
    HasDerivAt (fun s => shapeX (b s) (c s)) (dshapeX (b t) (c t) db dc) t := by
  have h : HasDerivAt (fun s => -c s / (b s + c s))
      ((-dc * (b t + c t) - -c t * (db + dc)) / (b t + c t) ^ 2) t :=
    hc.neg.fun_div (hb.add hc) hbc
  simp only [shapeX, dshapeX]
  convert h using 1
  ring

/-- Along a path of couplings the bond that is left, `aEff`, moves at `daEff`. -/
theorem aEff_hasDerivAt (ha : HasDerivAt a da t) (hb : HasDerivAt b db t) (hc : HasDerivAt c dc t)
    (hbc : b t + c t ≠ 0) :
    HasDerivAt (fun s => aEff (a s) (b s) (c s)) (daEff (b t) (c t) da db dc) t := by
  have h : HasDerivAt (fun s => a s + b s * c s / (b s + c s))
      (da + ((db * c t + b t * dc) * (b t + c t) - b t * c t * (db + dc)) / (b t + c t) ^ 2) t :=
    ha.add ((hb.mul hc).fun_div (hb.add hc) hbc)
  simp only [aEff, daEff]
  convert h using 1
  ring

/-- **The metric of a moving triangle, as a chain plus one direction.** Along a path of positive couplings, the
metric of the velocity is half the squared rate of `log aEff`, plus half the squared rate of `log (b + c)`, plus the
squared rate of the share `x` with weight `(b + c) / aEff`. -/
theorem tri_chain_path (ha : HasDerivAt a da t) (hb : HasDerivAt b db t) (hc : HasDerivAt c dc t)
    (ha0 : 0 < a t) (hb0 : 0 < b t) (hc0 : 0 < c t) :
    triMetric (a t) (b t) (c t) da db dc
      = deriv (fun s => Real.log (aEff (a s) (b s) (c s))) t ^ 2 / 2
        + deriv (fun s => Real.log (b s + c s)) t ^ 2 / 2
        + (b t + c t) / aEff (a t) (b t) (c t) * deriv (fun s => shapeX (b s) (c s)) t ^ 2 := by
  have hbc : b t + c t ≠ 0 := (add_pos hb0 hc0).ne'
  have hA : aEff (a t) (b t) (c t) ≠ 0 := (aEff_pos ha0 hb0 hc0).ne'
  have h1 : HasDerivAt (fun s => Real.log (aEff (a s) (b s) (c s)))
      (daEff (b t) (c t) da db dc / aEff (a t) (b t) (c t)) t := (aEff_hasDerivAt ha hb hc hbc).log hA
  have h2 : HasDerivAt (fun s => Real.log (b s + c s)) ((db + dc) / (b t + c t)) t := (hb.add hc).log hbc
  rw [h1.deriv, h2.deriv, (shapeX_hasDerivAt hb hc hbc).deriv]
  exact tri_chain_split ha0 hb0 hc0 da db dc

/-- **The metric of a moving triangle, as scale and shape.** Along a path of positive couplings, the metric of the
velocity is a quarter of the squared rate of `log tau`, plus the squared rate of `log y = (log tau) / 2 - log (b + c)`,
plus the squared rate of `x` over `y ^ 2`: the last two are the hyperbolic plane's metric on the point `(x, y)`. -/
theorem tri_split_path (ha : HasDerivAt a da t) (hb : HasDerivAt b db t) (hc : HasDerivAt c dc t)
    (ha0 : 0 < a t) (hb0 : 0 < b t) (hc0 : 0 < c t) :
    triMetric (a t) (b t) (c t) da db dc
      = deriv (fun s => Real.log (tau (a s) (b s) (c s))) t ^ 2 / 4
        + deriv (fun s => Real.log (tau (a s) (b s) (c s)) / 2 - Real.log (b s + c s)) t ^ 2
        + deriv (fun s => shapeX (b s) (c s)) t ^ 2 / shapeYsq (a t) (b t) (c t) := by
  have hbc : b t + c t ≠ 0 := (add_pos hb0 hc0).ne'
  have hτ : tau (a t) (b t) (c t) ≠ 0 := (tau_pos ha0 hb0 hc0).ne'
  have h1 : HasDerivAt (fun s => Real.log (tau (a s) (b s) (c s)))
      (dtau (a t) (b t) (c t) da db dc / tau (a t) (b t) (c t)) t := (tau_hasDerivAt ha hb hc).log hτ
  have h2 : HasDerivAt (fun s => Real.log (b s + c s)) ((db + dc) / (b t + c t)) t := (hb.add hc).log hbc
  have h3 : HasDerivAt (fun s => Real.log (tau (a s) (b s) (c s)) / 2 - Real.log (b s + c s))
      (dtau (a t) (b t) (c t) da db dc / tau (a t) (b t) (c t) / 2 - (db + dc) / (b t + c t)) t :=
    (h1.div_const 2).sub h2
  rw [h1.deriv, h3.deriv, (shapeX_hasDerivAt hb hc hbc).deriv, tri_split ha0 hb0 hc0 da db dc, div_div,
    mul_comm (tau (a t) (b t) (c t)) 2]

end Path

/-! ## The metric is minus half the second derivative of `log tau` -/

theorem line_hasDerivAt (p dp s : ℝ) : HasDerivAt (fun r : ℝ => p + r * dp) dp s := by
  simpa using ((hasDerivAt_id s).mul_const dp).const_add p

/-- Along the straight line through `(a, b, c)` in the direction `(da, db, dc)`, `log tau` moves at `dtau / tau`. -/
theorem logTau_line_hasDerivAt (a b c da db dc s : ℝ)
    (hτ : tau (a + s * da) (b + s * db) (c + s * dc) ≠ 0) :
    HasDerivAt (fun r => Real.log (tau (a + r * da) (b + r * db) (c + r * dc)))
      (dtau (a + s * da) (b + s * db) (c + s * dc) da db dc / tau (a + s * da) (b + s * db) (c + s * dc)) s :=
  (tau_hasDerivAt (line_hasDerivAt a da s) (line_hasDerivAt b db s) (line_hasDerivAt c dc s)).log hτ

/-- **The metric is minus half the second derivative of `log tau`.** The rate `dtau / tau` of `log tau` along a
straight line itself moves, at the line's starting point, at `-2` times the metric of the line's direction. -/
theorem triMetric_eq_neg_half_hess (a b c da db dc : ℝ) (hτ : tau a b c ≠ 0) :
    HasDerivAt (fun s => dtau (a + s * da) (b + s * db) (c + s * dc) da db dc
        / tau (a + s * da) (b + s * db) (c + s * dc)) (-2 * triMetric a b c da db dc) 0 := by
  have hA := line_hasDerivAt a da 0
  have hB := line_hasDerivAt b db 0
  have hC := line_hasDerivAt c dc 0
  have hT := tau_hasDerivAt hA hB hC
  have hD : HasDerivAt (fun s => dtau (a + s * da) (b + s * db) (c + s * dc) da db dc)
      ((db + dc) * da + (da + dc) * db + (da + db) * dc) 0 :=
    (((hB.add hC).mul_const da).add ((hA.add hC).mul_const db)).add ((hA.add hB).mul_const dc)
  have hτ0 : tau (a + 0 * da) (b + 0 * db) (c + 0 * dc) ≠ 0 := by simpa using hτ
  have h := hD.fun_div hT hτ0
  have hτ' : a * b + b * c + c * a ≠ 0 := hτ
  convert h using 1
  simp only [zero_mul, add_zero, triMetric, dtau, tau]
  field_simp
  ring

/-! ## The shapes of all triangles fill the ideal triangle -/

theorem shapeX_gt {b c : ℝ} (hb : 0 < b) (hc : 0 < c) : -1 < shapeX b c := by
  unfold shapeX
  rw [lt_div_iff₀ (add_pos hb hc)]
  linarith

theorem shapeX_lt {b c : ℝ} (hb : 0 < b) (hc : 0 < c) : shapeX b c < 0 := by
  unfold shapeX
  exact div_neg_of_neg_of_pos (neg_lt_zero.mpr hc) (add_pos hb hc)

/-- **The three sides.** The three quantities that are positive inside the ideal triangle are the three couplings,
each over `b + c`: `x ^ 2 + x + y ^ 2` is `a`, `1 + x` is `b`, and `-x` is `c`. -/
theorem shape_circle {a b c : ℝ} (hbc : b + c ≠ 0) :
    shapeX b c ^ 2 + shapeX b c + shapeYsq a b c = a / (b + c) := by
  simp only [shapeX, shapeYsq, tau]
  field_simp
  ring

theorem one_add_shapeX {b c : ℝ} (hbc : b + c ≠ 0) : 1 + shapeX b c = b / (b + c) := by
  simp only [shapeX]
  field_simp
  ring

theorem neg_shapeX (b c : ℝ) : -shapeX b c = c / (b + c) := by
  simp only [shapeX]
  ring

theorem shape_circle_pos {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    0 < shapeX b c ^ 2 + shapeX b c + shapeYsq a b c := by
  rw [shape_circle (add_pos hb hc).ne']
  exact div_pos ha (add_pos hb hc)

/-- **Every point of the ideal triangle is the shape of a triangle**, with couplings
`a : b : c = (x ^ 2 + x + y ^ 2) : (1 + x) : (-x)`. -/
theorem shape_onto {x ysq : ℝ} (hx1 : -1 < x) (hx0 : x < 0) (hy : 0 < x ^ 2 + x + ysq) :
    ∃ a b c : ℝ, 0 < a ∧ 0 < b ∧ 0 < c ∧ shapeX b c = x ∧ shapeYsq a b c = ysq := by
  refine ⟨x ^ 2 + x + ysq, 1 + x, -x, hy, by linarith, by linarith, ?_, ?_⟩
  · simp [shapeX]
  · have h1 : (1 + x + -x) = 1 := by ring
    simp only [shapeYsq, tau, h1]
    ring

/-- The shape does not change when every coupling is multiplied by the same number. -/
theorem shape_scale {a b c k : ℝ} (hk : k ≠ 0) :
    shapeX (k * b) (k * c) = shapeX b c ∧ shapeYsq (k * a) (k * b) (k * c) = shapeYsq a b c := by
  constructor
  · simp only [shapeX]
    rw [← mul_add, ← mul_neg, mul_div_mul_left _ _ hk]
  · simp only [shapeYsq, tau]
    have h : k * a * (k * b) + k * b * (k * c) + k * c * (k * a) = k ^ 2 * (a * b + b * c + c * a) := by ring
    rw [h, ← mul_add, mul_pow, mul_div_mul_left _ _ (pow_ne_zero 2 hk)]

/-- **Two triangles with the same shape differ by scale only.** -/
theorem shape_determines {a b c a' b' c' : ℝ} (hb : 0 < b) (hc : 0 < c) (hb' : 0 < b') (hc' : 0 < c')
    (hx : shapeX b' c' = shapeX b c) (hy : shapeYsq a' b' c' = shapeYsq a b c) :
    ∃ k : ℝ, 0 < k ∧ a' = k * a ∧ b' = k * b ∧ c' = k * c := by
  have hbc : b + c ≠ 0 := (add_pos hb hc).ne'
  have hbc' : b' + c' ≠ 0 := (add_pos hb' hc').ne'
  have hC : c' / (b' + c') = c / (b + c) := by rw [← neg_shapeX, ← neg_shapeX, hx]
  have hA : a' / (b' + c') = a / (b + c) := by rw [← shape_circle hbc', ← shape_circle hbc, hx, hy]
  have hc2 : c' = (b' + c') / (b + c) * c := by
    field_simp
    field_simp at hC
    linarith
  have ha2 : a' = (b' + c') / (b + c) * a := by
    field_simp
    field_simp at hA
    linarith
  refine ⟨(b' + c') / (b + c), div_pos (add_pos hb' hc') (add_pos hb hc), ha2, ?_, hc2⟩
  have h3 : b' + c' = (b' + c') / (b + c) * (b + c) := by field_simp
  linarith [mul_add ((b' + c') / (b + c)) b c]

/-- Equal couplings sit at the centre of the ideal triangle, `(-1/2, √3/2)`. -/
theorem shape_centre {k : ℝ} (hk : k ≠ 0) : shapeX k k = -1 / 2 ∧ shapeYsq k k k = 3 / 4 := by
  constructor
  · simp only [shapeX]
    field_simp
    ring
  · simp only [shapeYsq, tau]
    field_simp
    ring

/-! ## A side is a tree; the inside is the cycle -/

/-- **A side is a tree.** With one bond dead the metric is the two-bond tree's own: each bond's squared rate over
twice its squared strength, and no term between the bonds. -/
theorem tri_tree_face {a b : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) (da db : ℝ) :
    triMetric a b 0 da db 0 = da ^ 2 / (2 * a ^ 2) + db ^ 2 / (2 * b ^ 2) := by
  simp only [triMetric, tau]
  field_simp
  ring

/-- On the side `c = 0` the share `x` is zero and `y ^ 2` is the ratio of the two bonds that are left. -/
theorem shape_on_side {a b : ℝ} (hb : b ≠ 0) : shapeX b 0 = 0 ∧ shapeYsq a b 0 = a / b := by
  constructor
  · simp [shapeX]
  · simp only [shapeYsq, tau, mul_zero, zero_mul, add_zero]
    rw [div_eq_div_iff (pow_ne_zero 2 hb) hb]
    ring

/-- **The term between two bonds runs through the third.** The metric's entry between bonds `a` and `b` (read off by
polarization) is `c ^ 2 / (2 * tau ^ 2)`: it vanishes with the third bond, and only then. -/
theorem tri_cross (a b c : ℝ) :
    (triMetric a b c 1 1 0 - triMetric a b c 1 0 0 - triMetric a b c 0 1 0) / 2 = c ^ 2 / (2 * tau a b c ^ 2) := by
  simp only [triMetric]
  ring

/-! ## A corner is the quotient -/

theorem le_aEff {a b c : ℝ} (hb : 0 < b) (hc : 0 < c) : a ≤ aEff a b c := by
  unfold aEff
  have h : 0 < b * c / (b + c) := div_pos (mul_pos hb hc) (add_pos hb hc)
  linarith

/-- The bond that is left is the strong bond, raised by at most a quarter of the folded pair. -/
theorem aEff_le {a b c : ℝ} (hb : 0 < b) (hc : 0 < c) : aEff a b c ≤ a + (b + c) / 4 := by
  unfold aEff
  have h : b * c / (b + c) ≤ (b + c) / 4 := by
    rw [div_le_div_iff₀ (add_pos hb hc) (by norm_num : (0 : ℝ) < 4)]
    nlinarith [sq_nonneg (b - c)]
  linarith

/-- **The fold goes dark at a corner.** The weight of the direction "which of the two weak bonds holds it" is at
most the folded pair's strength over the strong bond's. -/
theorem fold_weight_le {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (b + c) / aEff a b c ≤ (b + c) / a :=
  div_le_div_of_nonneg_left (add_pos hb hc).le ha (le_aEff hb hc)

/-- **The dark direction, exactly.** Moving strength `t` from bond `c` to bond `b`, with bond `a` moved so that the
bond that is left (`aEff`) stays as it was, costs `t ^ 2 / tau`. -/
theorem tri_fold_pure {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (t : ℝ) :
    triMetric a b c ((b - c) * t / (b + c)) t (-t) = t ^ 2 / tau a b c := by
  have hτ : a * b + b * c + c * a ≠ 0 := (tau_pos ha hb hc).ne'
  have hbc : b + c ≠ 0 := (add_pos hb hc).ne'
  simp only [triMetric, tau]
  field_simp
  ring

/-- The same move with bond `a` left alone. -/
theorem tri_fold_plain (a b c t : ℝ) :
    triMetric a b c 0 t (-t) = (2 * a * (b + c) + b ^ 2 + c ^ 2) * t ^ 2 / (2 * tau a b c ^ 2) := by
  simp only [triMetric]
  ring

/-- At a corner the dark direction costs at most `t ^ 2` over the product of the strong bond and the folded pair. -/
theorem tri_fold_pure_le {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (t : ℝ) :
    triMetric a b c ((b - c) * t / (b + c)) t (-t) ≤ t ^ 2 / (a * (b + c)) := by
  rw [tri_fold_pure ha hb hc]
  apply div_le_div_of_nonneg_left (sq_nonneg t) (mul_pos ha (add_pos hb hc))
  unfold tau
  nlinarith [mul_pos hb hc]

/-! ## The flux of a cycle sets the bond one level up -/

/-- **Two bonds with a flux between them act as one bond.** A unit held by two bonds of strengths `a` and `b`, whose
preferred phases differ by the flux `F`, is held exactly as by one bond of strength `κ`, with
`κ ^ 2 = a ^ 2 + b ^ 2 + 2 a b cos F`, at a preferred phase `ψ`. -/
theorem flux_fold (a b F : ℝ) :
    ∃ κ ψ : ℝ, 0 ≤ κ ∧ κ ^ 2 = a ^ 2 + b ^ 2 + 2 * a * b * Real.cos F
      ∧ ∀ x : ℝ, a * Real.cos x + b * Real.cos (x - F) = κ * Real.cos (x - ψ) := by
  have hre : ‖(⟨a + b * Real.cos F, b * Real.sin F⟩ : ℂ)‖
      * Real.cos (Complex.arg ⟨a + b * Real.cos F, b * Real.sin F⟩) = a + b * Real.cos F :=
    Complex.norm_mul_cos_arg _
  have him : ‖(⟨a + b * Real.cos F, b * Real.sin F⟩ : ℂ)‖
      * Real.sin (Complex.arg ⟨a + b * Real.cos F, b * Real.sin F⟩) = b * Real.sin F :=
    Complex.norm_mul_sin_arg _
  have hsq : ‖(⟨a + b * Real.cos F, b * Real.sin F⟩ : ℂ)‖ ^ 2
      = (a + b * Real.cos F) * (a + b * Real.cos F) + b * Real.sin F * (b * Real.sin F) := by
    rw [Complex.sq_norm, Complex.normSq_mk]
  refine ⟨‖(⟨a + b * Real.cos F, b * Real.sin F⟩ : ℂ)‖, Complex.arg ⟨a + b * Real.cos F, b * Real.sin F⟩,
    norm_nonneg _, ?_, fun x => ?_⟩
  · rw [hsq]
    linear_combination b ^ 2 * Real.sin_sq_add_cos_sq F
  · rw [Real.cos_sub, Real.cos_sub]
    linear_combination (-Real.cos x) * hre + (-Real.sin x) * him

/-- **The gate's range.** As the flux turns, the squared strength one level up runs between `(a - b) ^ 2` and
`(a + b) ^ 2`. -/
theorem flux_strength_range {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (F : ℝ) :
    (a - b) ^ 2 ≤ a ^ 2 + b ^ 2 + 2 * a * b * Real.cos F
      ∧ a ^ 2 + b ^ 2 + 2 * a * b * Real.cos F ≤ (a + b) ^ 2 := by
  have hab := mul_nonneg ha hb
  have h1 : 0 ≤ a * b * (1 + Real.cos F) := mul_nonneg hab (by linarith [Real.neg_one_le_cos F])
  have h2 : 0 ≤ a * b * (1 - Real.cos F) := mul_nonneg hab (by linarith [Real.cos_le_one F])
  constructor <;> nlinarith

/-- With equal bonds the strength one level up is `2 a |cos (F / 2)|`: a valve from `2 a` down to nothing. -/
theorem flux_equal_bonds (a F : ℝ) :
    a ^ 2 + a ^ 2 + 2 * a * a * Real.cos F = (2 * a * Real.cos (F / 2)) ^ 2 := by
  have h := Real.cos_two_mul (F / 2)
  rw [show 2 * (F / 2) = F by ring] at h
  rw [h]
  ring

/-- **The open gate.** With no flux the two bonds add. -/
theorem flux_open (a b x : ℝ) : a * Real.cos x + b * Real.cos (x - 0) = (a + b) * Real.cos x := by
  rw [sub_zero]
  ring

/-- **The closed gate.** With equal bonds and half a turn of flux the unit is cut loose: the two bonds cancel at
every phase. -/
theorem flux_closed (a x : ℝ) : a * Real.cos x + a * Real.cos (x - Real.pi) = 0 := by
  rw [Real.cos_sub_pi]
  ring

/-- **Any number of bonds to held units act as one bond.** A unit tied by bonds of strengths `a i` to units held at
phases `φ i` feels exactly one bond: its strength `κ` is the length of the sum of the bonds' phasors, and its
preferred phase `ψ` is that sum's angle. -/
theorem fold_many {ι : Type*} [Fintype ι] (a φ : ι → ℝ) :
    ∃ κ ψ : ℝ, 0 ≤ κ ∧ κ ^ 2 = (∑ i, a i * Real.cos (φ i)) ^ 2 + (∑ i, a i * Real.sin (φ i)) ^ 2
      ∧ ∀ x : ℝ, ∑ i, a i * Real.cos (x - φ i) = κ * Real.cos (x - ψ) := by
  have hre : ‖(⟨∑ i, a i * Real.cos (φ i), ∑ i, a i * Real.sin (φ i)⟩ : ℂ)‖
      * Real.cos (Complex.arg ⟨∑ i, a i * Real.cos (φ i), ∑ i, a i * Real.sin (φ i)⟩)
      = ∑ i, a i * Real.cos (φ i) := Complex.norm_mul_cos_arg _
  have him : ‖(⟨∑ i, a i * Real.cos (φ i), ∑ i, a i * Real.sin (φ i)⟩ : ℂ)‖
      * Real.sin (Complex.arg ⟨∑ i, a i * Real.cos (φ i), ∑ i, a i * Real.sin (φ i)⟩)
      = ∑ i, a i * Real.sin (φ i) := Complex.norm_mul_sin_arg _
  refine ⟨‖(⟨∑ i, a i * Real.cos (φ i), ∑ i, a i * Real.sin (φ i)⟩ : ℂ)‖,
    Complex.arg ⟨∑ i, a i * Real.cos (φ i), ∑ i, a i * Real.sin (φ i)⟩, norm_nonneg _, ?_, fun x => ?_⟩
  · rw [Complex.sq_norm, Complex.normSq_mk]
    ring
  · have hsum : ∑ i, a i * Real.cos (x - φ i)
        = Real.cos x * ∑ i, a i * Real.cos (φ i) + Real.sin x * ∑ i, a i * Real.sin (φ i) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Real.cos_sub]
      ring
    rw [hsum, Real.cos_sub]
    linear_combination (-Real.cos x) * hre + (-Real.sin x) * him

/-- The folded bond is never stronger than the bonds' strengths added up. -/
theorem fold_many_le {ι : Type*} [Fintype ι] (a φ : ι → ℝ) {κ ψ : ℝ}
    (h : ∀ x : ℝ, ∑ i, a i * Real.cos (x - φ i) = κ * Real.cos (x - ψ)) : κ ≤ ∑ i, |a i| := by
  have hψ := h ψ
  rw [sub_self, Real.cos_zero, mul_one] at hψ
  rw [← hψ]
  refine Finset.sum_le_sum fun i _ => ?_
  calc a i * Real.cos (ψ - φ i) ≤ |a i * Real.cos (ψ - φ i)| := le_abs_self _
    _ = |a i| * |Real.cos (ψ - φ i)| := abs_mul _ _
    _ ≤ |a i| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg _)
    _ = |a i| := mul_one _

/-- **No flux: the strengths add.** When every bond prefers the same phase the fold is their sum (the canon's
quotients of locked clusters are this row). -/
theorem fold_many_aligned {ι : Type*} [Fintype ι] (a : ι → ℝ) (φ₀ x : ℝ) :
    ∑ i, a i * Real.cos (x - φ₀) = (∑ i, a i) * Real.cos (x - φ₀) := by
  rw [Finset.sum_mul]

/-! ## The series law along a straight write -/

/-- **The bond a unit leaves between two neighbours, along a straight write.** The unit's bonds to the two neighbours
are `p` and `q`, its stiffness is `s`, and a write moves them at the rates `a`, `b`, `c`. The bond `p q / s` moves
along a straight line plus one bent term. -/
theorem series_along_line {p q s a b c t : ℝ} (hs : s ≠ 0) (hst : s + t * c ≠ 0) :
    (p + t * a) * (q + t * b) / (s + t * c)
      = p * q / s + t * (p * q * c / s ^ 2 + (p * (b - q / s * c) + q * (a - p / s * c)) / s)
        + t ^ 2 * ((a - p / s * c) * (b - q / s * c)) / (s + t * c) := by
  field_simp
  ring

/-- **The bend is the stiffness times the two shares' rates.** `(a s - p c) / s ^ 2` is the rate of the share `p / s`
of the unit's stiffness that sits on the first neighbour. A write that leaves the shares alone moves the bond along a
straight line. -/
theorem series_bend {p q s a b c : ℝ} (hs : s ≠ 0) :
    (a - p / s * c) * (b - q / s * c) / s
      = s * (((a * s - p * c) / s ^ 2) * ((b * s - q * c) / s ^ 2)) := by
  field_simp

/-! ## Registry nodes -/

def node_tri_split : NodeMeta :=
  { decl := ``tri_split, rung := 0, kind := .proven, root := .mathematics,
    title := "The triangle's cold metric splits exactly into a flat line of scale and a plane of shape with the hyperbolic form",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_split_path : NodeMeta :=
  { decl := ``tri_split_path, rung := 0, kind := .proven, root := .mathematics,
    title := "Along any path of couplings the triangle's cold metric is a quarter of the squared rate of log tau plus the hyperbolic speed of the shape",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_triMetric_eq_neg_half_hess : NodeMeta :=
  { decl := ``triMetric_eq_neg_half_hess, rung := 0, kind := .proven, root := .mathematics,
    title := "The triangle's cold metric is minus half the second derivative of the logarithm of its spanning-tree polynomial, along every straight line",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_shape_onto : NodeMeta :=
  { decl := ``shape_onto, rung := 0, kind := .proven, root := .mathematics,
    title := "Every point of the ideal triangle is the shape of a triangle of positive couplings",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_shape_determines : NodeMeta :=
  { decl := ``shape_determines, rung := 0, kind := .proven, root := .mathematics,
    title := "Two triangles with the same shape differ by scale only",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_tree_face : NodeMeta :=
  { decl := ``tri_tree_face, rung := 0, kind := .proven, root := .mathematics,
    title := "A side of the ideal triangle is a tree: with one bond dead the metric is that of two bonds that do not see each other",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_cross : NodeMeta :=
  { decl := ``tri_cross, rung := 0, kind := .proven, root := .mathematics,
    title := "Inside the triangle the metric's entry between two bonds is the square of the third bond over twice tau squared: the cycle is what lets two bonds see each other",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tau_eq_mul_aEff : NodeMeta :=
  { decl := ``tau_eq_mul_aEff, rung := 0, kind := .proven, root := .mathematics,
    title := "Taking a unit out of the triangle: the spanning-tree polynomial is the unit's stiffness times the one bond that is left",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_chain_split : NodeMeta :=
  { decl := ``tri_chain_split, rung := 0, kind := .proven, root := .mathematics,
    title := "The triangle's cold metric is exactly a chain of two bonds plus one direction: the share of the removed unit's stiffness on each of its bonds",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_chain_path : NodeMeta :=
  { decl := ``tri_chain_path, rung := 0, kind := .proven, root := .mathematics,
    title := "Along any path of couplings the triangle moves as a chain of two bonds plus the share inside the removed unit, weighted by the ratio of the chain's bonds",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_aEff_le : NodeMeta :=
  { decl := ``aEff_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The bond left when a unit is taken out is at most the direct bond plus a quarter of the unit's stiffness",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_fold_weight_le : NodeMeta :=
  { decl := ``fold_weight_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The direction inside the removed unit weighs at most its stiffness over the direct bond: it goes dark at a corner of the ideal triangle",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_fold_pure : NodeMeta :=
  { decl := ``tri_fold_pure, rung := 0, kind := .proven, root := .mathematics,
    title := "Moving strength t between a unit's two bonds with the chain held fixed costs exactly t squared over tau",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tri_fold_pure_le : NodeMeta :=
  { decl := ``tri_fold_pure_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The cost of moving strength t between a unit's two bonds is at most t squared over the direct bond times the unit's stiffness",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_flux_fold : NodeMeta :=
  { decl := ``flux_fold, rung := 0, kind := .proven, root := .mathematics,
    title := "Two bonds whose preferred phases differ by a flux act as one bond, of squared strength a^2 + b^2 + 2 a b cos F",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_flux_strength_range : NodeMeta :=
  { decl := ``flux_strength_range, rung := 0, kind := .proven, root := .mathematics,
    title := "As the flux turns, the folded bond's strength runs between the difference and the sum of the two bonds",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_flux_closed : NodeMeta :=
  { decl := ``flux_closed, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal bonds with half a turn of flux cancel at every phase: the flux of a cycle can cut the unit loose",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_fold_many : NodeMeta :=
  { decl := ``fold_many, rung := 0, kind := .proven, root := .mathematics,
    title := "Any number of bonds to units held at fixed phases act as one bond whose strength is the length of the sum of their phasors",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_fold_many_le : NodeMeta :=
  { decl := ``fold_many_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The folded bond is never stronger than the bonds' strengths added up",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.219, 11.220" }

def node_series_along_line : NodeMeta :=
  { decl := ``series_along_line, rung := 0, kind := .proven, root := .mathematics,
    title := "Along a straight write the bond a unit leaves between two neighbours is a straight line plus one bent term",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.220" }

def node_series_bend : NodeMeta :=
  { decl := ``series_bend, rung := 0, kind := .proven, root := .mathematics,
    title := "The bend of the series law is the unit's stiffness times the rates of its two shares",
    paper := "TriangleSeed.lean; v15/DESIGN.md 11.220" }

end Foundation.Rung0.TriangleSeed

#print axioms Foundation.Rung0.TriangleSeed.tri_split
#print axioms Foundation.Rung0.TriangleSeed.triMetric_eq_neg_half_hess
#print axioms Foundation.Rung0.TriangleSeed.shape_onto
#print axioms Foundation.Rung0.TriangleSeed.shape_determines
#print axioms Foundation.Rung0.TriangleSeed.tri_tree_face
#print axioms Foundation.Rung0.TriangleSeed.tri_chain_split
#print axioms Foundation.Rung0.TriangleSeed.tri_chain_path
#print axioms Foundation.Rung0.TriangleSeed.tri_split_path
#print axioms Foundation.Rung0.TriangleSeed.tri_fold_pure_le
#print axioms Foundation.Rung0.TriangleSeed.flux_fold
#print axioms Foundation.Rung0.TriangleSeed.fold_many
#print axioms Foundation.Rung0.TriangleSeed.fold_many_le
#print axioms Foundation.Rung0.TriangleSeed.series_along_line
#print axioms Foundation.Rung0.TriangleSeed.series_bend
