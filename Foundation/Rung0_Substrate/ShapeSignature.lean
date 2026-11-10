/-
Rung 0 (mathematics the program uses; DESIGN 11.218, 11.220) — THE SHAPE OF FOUR CLASSES IS A POINT OF A TRIANGLE: THE
CENTRE IS A LOOKUP, AN EDGE IS A COMPOSITION OF TWO FACTORS, A CORNER IS A QUOTIENT, AND THE MINOR OF THE FOUR CLASSES
TELLS THEM APART.

WHY. DESIGN 11.218 measured the shape the organism's learning makes of its four context classes: three directions and
one overlap near `−1/3`. DESIGN 11.219 named what a different learner would show: a code that composes two factors has
fewer directions and more than one overlap. This file is the exact algebra behind that reading in the smallest case,
four classes laid out as a two by two table, so that a later stage can state a line about composition before it runs.

THE MODEL. Four class centres `a b` over `c d` in a real inner product space. The rows are the first factor and the
columns are the second. The three contrasts are `a + b − c − d` (the first factor), `a − b + c − d` (the second
factor) and the minor `a − b − c + d` (what the pair says beyond what each factor says alone).

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `additive_minor`, `additive_of_minors` (COMPOSITION IS CLOSED MINORS): a code that adds one vector for each factor
  closes every minor, and a code whose minors against one base class all close adds one vector for each factor. These
  two hold for tables of any size.
* `minor_normSq`, `equiangular_minor` (THE MINOR OF A LOOKUP): four unit classes that overlap by the same amount `s`
  have a minor of squared length `4 (1 − s)`. It does not close.
* `contrast_budget`, `centred_contrast`, `centred_contrast_snd`, `centred_minor`, `centred_budget` (THE TRIANGLE): for
  four unit classes that sum to zero, each contrast's squared length is `8 (1 + one overlap)` and the three sum to 16.
  The shape of four such classes is three numbers, none negative, with a fixed sum: a point of a triangle.
* `lookup_overlap`, `lookup_minor`, `equal_contrasts_lookup` (THE CENTRE): equal overlaps are `−1/3` and give each
  contrast a third of the budget, and three equal contrasts force every overlap to be `−1/3`.
* `additive_centred`, `minor_zero_iff` (AN EDGE): the minor closes exactly when the classes that share no factor are
  opposite. A composition of two factors is a rectangle, one dimension fewer than a lookup.
* `binding_corner` (A CORNER): when the two classes that share no factor are one class, both factors' contrasts vanish
  and the minor takes the whole budget. The code tells only whether the two factors agree: a quotient.
* `corner_inner`, `box_sum`, `corner_unit`, `shapes_fill` (EVERY POINT IS A SHAPE): every point of the triangle is the
  shape of four unit classes, the alternate corners of a box with right angles.
* `contrast_dist`, `contrast_dist_budget`, `contrast_shift`, `orthogonal_contrast` (MEASURED CLASSES): for any four
  classes, of any lengths and with any shared part, the contrasts come from the six squared distances alone and sum to
  them. Four classes at right angles to one another have three equal contrasts whatever their lengths.
* `contrast_inner`, `contrast_diff`, `equal_contrasts_iff`, `opposite_edges_third`, `perpendicular_contrasts_iff` (THE
  OPPOSITE EDGES): the inner product of two contrasts is the difference of two opposite edges' squared lengths, and
  their difference in squared length is four times the inner product of two opposite edges. So the contrasts are equal
  exactly when opposite edges are at right angles, and at right angles exactly when opposite edges are equal.

SCOPE.
* This is classical geometry of the tetrahedron, not new mathematics. Equal opposite edges is the tetrahedron cut from
  a box with right angles; opposite edges at right angles is the orthocentric tetrahedron. It is written here in the
  program's own terms so that a measured shape can be read against it.
* The mean overlap of any centred family is fixed by its size (`ProtectedShare.centered_pair_mean`). So a mean overlap
  of `−1/3` does not by itself show a lookup: a rectangle has the overlaps `p`, `−p` and `−1`, with the same mean. The
  three contrasts tell the shapes apart. `Simplex.equiangular_zero_sum_inner` and
  `CoherenceSelection.balanced_unit_tight_four_equiangular` (Rung 2) reach the value `−1/3` by other routes. They are
  cited here, not imported.
* The world of DESIGN 11.218 has no factors. Its four classes sit at the centre of the triangle, and nothing in this
  file is a measured composition.
* Tables larger than two by two are numbers in DESIGN 11.220, not theorems here, apart from the two minor lemmas.
-/
import Mathlib
import Foundation.Meta

open scoped RealInnerProductSpace

namespace Foundation.Rung0.ShapeSignature
open Foundation.Meta

/-! ## The minor of four classes -/

section Minor

variable {E : Type*} [AddCommGroup E]

/-- The minor of four class centres laid out as a two by two table (`a b` over `c d`): what the pair says beyond
what each factor says alone. -/
def minor (a b c d : E) : E := a - b - c + d

/-- **A code that adds one vector for each factor closes every minor.** -/
theorem additive_minor {I J : Type*} (u : I → E) (w : J → E) (i i' : I) (j j' : J) :
    minor (u i + w j) (u i + w j') (u i' + w j) (u i' + w j') = 0 := by
  simp only [minor]
  abel

/-- **A code whose minors all close adds one vector for each factor.** It is enough that the minors against one
base class close. -/
theorem additive_of_minors {I J : Type*} (v : I → J → E) (i₀ : I) (j₀ : J)
    (h : ∀ i j, minor (v i j) (v i j₀) (v i₀ j) (v i₀ j₀) = 0) (i : I) (j : J) :
    v i j = (v i j₀ - v i₀ j₀) + v i₀ j := by
  have h' := h i j
  simp only [minor] at h'
  rw [← sub_eq_zero]
  convert h' using 1
  abel

end Minor

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The squared length of a minor, in the six overlaps of its four classes. -/
theorem minor_normSq (a b c d : E) :
    ‖minor a b c d‖ ^ 2 = ‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2 + ‖d‖ ^ 2
      + 2 * (-inner ℝ a b - inner ℝ a c + inner ℝ a d + inner ℝ b c - inner ℝ b d - inner ℝ c d) := by
  simp only [minor, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right]
  rw [real_inner_comm a b, real_inner_comm a c, real_inner_comm a d, real_inner_comm b c, real_inner_comm b d,
    real_inner_comm c d]
  ring

/-- **The minor of a lookup.** Four unit classes that overlap by the same amount `s`, pair by pair, have a minor of
squared length `4 (1 − s)`: it does not close unless the four classes are one. -/
theorem equiangular_minor (a b c d : E) (s : ℝ) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hc : ‖c‖ = 1) (hd : ‖d‖ = 1)
    (hab : inner ℝ a b = s) (hac : inner ℝ a c = s) (had : inner ℝ a d = s) (hbc : inner ℝ b c = s)
    (hbd : inner ℝ b d = s) (hcd : inner ℝ c d = s) : ‖minor a b c d‖ ^ 2 = 4 * (1 - s) := by
  rw [minor_normSq, ha, hb, hc, hd, hab, hac, had, hbc, hbd, hcd]
  ring

/-! ## The three contrasts of four classes -/

/-- **The budget of four classes.** The squared lengths of the sum and of the three contrasts (the first factor,
the second factor and the minor) add up to four times the squared lengths of the classes. -/
theorem contrast_budget (a b c d : E) :
    ‖a + b + c + d‖ ^ 2 + ‖a + b - c - d‖ ^ 2 + ‖a - b + c - d‖ ^ 2 + ‖minor a b c d‖ ^ 2
      = 4 * (‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2 + ‖d‖ ^ 2) := by
  simp only [minor, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right]
  ring

/-- For four classes that sum to zero, the overlaps of a unit class with the other three sum to `−1`. -/
theorem centred_row (a b c d : E) (ha : ‖a‖ = 1) (h0 : a + b + c + d = 0) :
    inner ℝ a b + inner ℝ a c + inner ℝ a d = (-1 : ℝ) := by
  have h : inner ℝ a (a + b + c + d) = (0 : ℝ) := by rw [h0, inner_zero_right]
  simp only [inner_add_right] at h
  rw [real_inner_self_eq_norm_sq, ha] at h
  linarith

/-- **Opposite pairs agree.** For four unit classes that sum to zero, two classes overlap exactly as much as the
other two do. -/
theorem centred_opposite (a b c d : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hc : ‖c‖ = 1) (hd : ‖d‖ = 1)
    (h0 : a + b + c + d = 0) : (inner ℝ a b : ℝ) = inner ℝ c d := by
  have h1 := centred_row a b c d ha h0
  have h2 := centred_row b a c d hb (by rw [← h0]; abel)
  have h3 := centred_row c a b d hc (by rw [← h0]; abel)
  have h4 := centred_row d a b c hd (by rw [← h0]; abel)
  linarith [real_inner_comm a b, real_inner_comm a c, real_inner_comm a d, real_inner_comm b c,
    real_inner_comm b d, real_inner_comm c d]

/-- **A contrast is one overlap.** For four classes that sum to zero, the contrast between the pair `a b` (unit
classes) and the pair `c d` has squared length `8 (1 + ⟨a, b⟩)`. -/
theorem centred_contrast (a b c d : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (h0 : a + b + c + d = 0) :
    ‖a + b - c - d‖ ^ 2 = 8 * (1 + inner ℝ a b) := by
  have h : a + b - c - d = (a + b) + (a + b) := by
    have h' : a + b - c - d = (a + b) + (a + b) - (a + b + c + d) := by abel
    rw [h', h0, sub_zero]
  rw [h, ← real_inner_self_eq_norm_sq]
  simp only [inner_add_left, inner_add_right]
  rw [real_inner_self_eq_norm_sq a, real_inner_self_eq_norm_sq b, ha, hb, real_inner_comm a b]
  ring

/-- The second factor's contrast, the same way: `8 (1 + ⟨a, c⟩)`. -/
theorem centred_contrast_snd (a b c d : E) (ha : ‖a‖ = 1) (hc : ‖c‖ = 1) (h0 : a + b + c + d = 0) :
    ‖a - b + c - d‖ ^ 2 = 8 * (1 + inner ℝ a c) := by
  have h := centred_contrast a c b d ha hc (by rw [← h0]; abel)
  have e : a - b + c - d = a + c - b - d := by abel
  rw [e, h]

/-- **The minor is the overlap of the diagonal.** For four classes that sum to zero, the minor has squared length
`8 (1 + ⟨a, d⟩)`, `a` and `d` the two unit classes that share no factor. -/
theorem centred_minor (a b c d : E) (ha : ‖a‖ = 1) (hd : ‖d‖ = 1) (h0 : a + b + c + d = 0) :
    ‖minor a b c d‖ ^ 2 = 8 * (1 + inner ℝ a d) := by
  have h := centred_contrast a d b c ha hd (by rw [← h0]; abel)
  have e : minor a b c d = a + d - b - c := by
    simp only [minor]
    abel
  rw [e, h]

/-- **The triangle of four-class shapes.** For four unit classes that sum to zero, the three contrasts' squared
lengths are three numbers, none negative, that sum to 16. -/
theorem centred_budget (a b c d : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hc : ‖c‖ = 1) (hd : ‖d‖ = 1)
    (h0 : a + b + c + d = 0) :
    ‖a + b - c - d‖ ^ 2 + ‖a - b + c - d‖ ^ 2 + ‖minor a b c d‖ ^ 2 = 16 := by
  have h := contrast_budget a b c d
  rw [h0, norm_zero, ha, hb, hc, hd] at h
  linarith

/-! ## The centre is the lookup, an edge is composition, a corner is a quotient -/

/-- **The lookup's overlap.** Four classes that sum to zero, one of them a unit class that overlaps the other three
by the same amount: the amount is `−1/3`. -/
theorem lookup_overlap (a b c d : E) (s : ℝ) (ha : ‖a‖ = 1) (h0 : a + b + c + d = 0)
    (hab : inner ℝ a b = s) (hac : inner ℝ a c = s) (had : inner ℝ a d = s) : s = -(1 / 3) := by
  have h := centred_row a b c d ha h0
  rw [hab, hac, had] at h
  linarith

/-- **The lookup's minor.** Its squared length is `16/3`: a third of the budget, the same as each factor. -/
theorem lookup_minor (a b c d : E) (s : ℝ) (ha : ‖a‖ = 1) (hd : ‖d‖ = 1) (h0 : a + b + c + d = 0)
    (hab : inner ℝ a b = s) (hac : inner ℝ a c = s) (had : inner ℝ a d = s) :
    ‖minor a b c d‖ ^ 2 = 16 / 3 := by
  rw [centred_minor a b c d ha hd h0, had, lookup_overlap a b c d s ha h0 hab hac had]
  norm_num

/-- **Equal contrasts are a lookup.** Four unit classes that sum to zero and whose three contrasts have the same
length overlap by `−1/3`: the centre of the triangle is one shape, the regular tetrahedron. -/
theorem equal_contrasts_lookup (a b c d : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hc : ‖c‖ = 1) (hd : ‖d‖ = 1)
    (h0 : a + b + c + d = 0) (h1 : ‖a + b - c - d‖ ^ 2 = ‖minor a b c d‖ ^ 2)
    (h2 : ‖a - b + c - d‖ ^ 2 = ‖minor a b c d‖ ^ 2) :
    inner ℝ a b = (-(1 / 3) : ℝ) ∧ inner ℝ a c = (-(1 / 3) : ℝ) ∧ inner ℝ a d = (-(1 / 3) : ℝ) := by
  rw [centred_contrast a b c d ha hb h0, centred_minor a b c d ha hd h0] at h1
  rw [centred_contrast_snd a b c d ha hc h0, centred_minor a b c d ha hd h0] at h2
  have h := centred_row a b c d ha h0
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- **Composition is a rectangle.** Four classes that sum to zero and whose minor closes are two opposite pairs:
the classes that share no factor are opposite, `d = −a` and `c = −b`. -/
theorem additive_centred (a b c d : E) (h0 : a + b + c + d = 0) (hm : minor a b c d = 0) :
    d = -a ∧ c = -b := by
  have h1 : (2 : ℝ) • (d + a) = 0 := by
    have e : (2 : ℝ) • (d + a) = (a + b + c + d) + minor a b c d := by
      simp only [minor, two_smul]
      abel
    rw [e, h0, hm, add_zero]
  have h2 : (2 : ℝ) • (c + b) = 0 := by
    have e : (2 : ℝ) • (c + b) = (a + b + c + d) - minor a b c d := by
      simp only [minor, two_smul]
      abel
    rw [e, h0, hm, sub_zero]
  exact ⟨eq_neg_iff_add_eq_zero.mpr ((smul_eq_zero.mp h1).resolve_left two_ne_zero),
    eq_neg_iff_add_eq_zero.mpr ((smul_eq_zero.mp h2).resolve_left two_ne_zero)⟩

/-- **The minor closes exactly when the diagonal is opposite.** -/
theorem minor_zero_iff (a b c d : E) (ha : ‖a‖ = 1) (hd : ‖d‖ = 1) (h0 : a + b + c + d = 0) :
    minor a b c d = 0 ↔ inner ℝ a d = (-1 : ℝ) := by
  have h := centred_minor a b c d ha hd h0
  constructor
  · intro hm
    rw [hm, norm_zero] at h
    norm_num at h
    linarith
  · intro had
    rw [had] at h
    have h' : ‖minor a b c d‖ ^ 2 = 0 := by
      rw [h]
      ring
    exact norm_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h')

/-- **A corner is a quotient.** If the two classes that share no factor are one class (`⟨a, d⟩ = 1`), both factors'
contrasts vanish and the minor takes the whole budget: the code tells only whether the two factors agree. -/
theorem binding_corner (a b c d : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hc : ‖c‖ = 1) (hd : ‖d‖ = 1)
    (h0 : a + b + c + d = 0) (had : inner ℝ a d = (1 : ℝ)) :
    a + b - c - d = 0 ∧ a - b + c - d = 0 ∧ ‖minor a b c d‖ ^ 2 = 16 := by
  have hbud := centred_budget a b c d ha hb hc hd h0
  have hmin : ‖minor a b c d‖ ^ 2 = 16 := by
    rw [centred_minor a b c d ha hd h0, had]
    norm_num
  have h1 : ‖a + b - c - d‖ ^ 2 = 0 := by nlinarith [sq_nonneg ‖a + b - c - d‖, sq_nonneg ‖a - b + c - d‖]
  have h2 : ‖a - b + c - d‖ ^ 2 = 0 := by nlinarith [sq_nonneg ‖a + b - c - d‖, sq_nonneg ‖a - b + c - d‖]
  exact ⟨norm_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h1), norm_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h2),
    hmin⟩

/-! ## Every point of the triangle is a shape: the classes are the alternate corners of a box -/

/-- A corner of the box with half-edges `x`, `y`, `z` along three directions. -/
def corner (e₁ e₂ e₃ : E) (x y z : ℝ) : E := x • e₁ + y • e₂ + z • e₃

/-- The overlap of two corners, for three unit directions at right angles. -/
theorem corner_inner {e₁ e₂ e₃ : E} (h1 : ‖e₁‖ = 1) (h2 : ‖e₂‖ = 1) (h3 : ‖e₃‖ = 1)
    (h12 : inner ℝ e₁ e₂ = (0 : ℝ)) (h13 : inner ℝ e₁ e₃ = (0 : ℝ)) (h23 : inner ℝ e₂ e₃ = (0 : ℝ))
    (x y z x' y' z' : ℝ) :
    inner ℝ (corner e₁ e₂ e₃ x y z) (corner e₁ e₂ e₃ x' y' z') = x * x' + y * y' + z * z' := by
  have h21 : inner ℝ e₂ e₁ = (0 : ℝ) := by rw [real_inner_comm, h12]
  have h31 : inner ℝ e₃ e₁ = (0 : ℝ) := by rw [real_inner_comm, h13]
  have h32 : inner ℝ e₃ e₂ = (0 : ℝ) := by rw [real_inner_comm, h23]
  simp only [corner, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_self_eq_norm_sq, h1, h2, h3, h12, h13, h23, h21, h31, h32]
  ring

/-- The four alternate corners of a box sum to zero. -/
theorem box_sum (e₁ e₂ e₃ : E) (x y z : ℝ) :
    corner e₁ e₂ e₃ x y z + corner e₁ e₂ e₃ x (-y) (-z) + corner e₁ e₂ e₃ (-x) y (-z)
      + corner e₁ e₂ e₃ (-x) (-y) z = 0 := by
  simp only [corner, neg_smul]
  abel

/-- A corner of a box whose half-edges have squares summing to 1 is a unit class. -/
theorem corner_unit {e₁ e₂ e₃ : E} (h1 : ‖e₁‖ = 1) (h2 : ‖e₂‖ = 1) (h3 : ‖e₃‖ = 1)
    (h12 : inner ℝ e₁ e₂ = (0 : ℝ)) (h13 : inner ℝ e₁ e₃ = (0 : ℝ)) (h23 : inner ℝ e₂ e₃ = (0 : ℝ))
    {x y z : ℝ} (hxyz : x ^ 2 + y ^ 2 + z ^ 2 = 1) : ‖corner e₁ e₂ e₃ x y z‖ = 1 := by
  have h : ‖corner e₁ e₂ e₃ x y z‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, corner_inner h1 h2 h3 h12 h13 h23]
    linear_combination hxyz
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero).mp h

/-- **The shapes fill the triangle.** Any three overlaps `p`, `q`, `r`, each at least `−1` and summing to `−1`,
are the overlaps of four unit classes that sum to zero: the alternate corners of a box whose half-edges have the
squares `(1 + p)/2`, `(1 + q)/2`, `(1 + r)/2`, an eighth of each contrast's squared length. -/
theorem shapes_fill {e₁ e₂ e₃ : E} (h1 : ‖e₁‖ = 1) (h2 : ‖e₂‖ = 1) (h3 : ‖e₃‖ = 1)
    (h12 : inner ℝ e₁ e₂ = (0 : ℝ)) (h13 : inner ℝ e₁ e₃ = (0 : ℝ)) (h23 : inner ℝ e₂ e₃ = (0 : ℝ))
    {p q r : ℝ} (hp : -1 ≤ p) (hq : -1 ≤ q) (hr : -1 ≤ r) (hsum : p + q + r = -1) :
    ∃ a b c d : E, ‖a‖ = 1 ∧ ‖b‖ = 1 ∧ ‖c‖ = 1 ∧ ‖d‖ = 1 ∧ a + b + c + d = 0
      ∧ inner ℝ a b = p ∧ inner ℝ a c = q ∧ inner ℝ a d = r := by
  obtain ⟨x, hx⟩ : ∃ x : ℝ, x ^ 2 = (1 + p) / 2 := ⟨Real.sqrt ((1 + p) / 2), Real.sq_sqrt (by linarith)⟩
  obtain ⟨y, hy⟩ : ∃ y : ℝ, y ^ 2 = (1 + q) / 2 := ⟨Real.sqrt ((1 + q) / 2), Real.sq_sqrt (by linarith)⟩
  obtain ⟨z, hz⟩ : ∃ z : ℝ, z ^ 2 = (1 + r) / 2 := ⟨Real.sqrt ((1 + r) / 2), Real.sq_sqrt (by linarith)⟩
  have hxyz : x ^ 2 + y ^ 2 + z ^ 2 = 1 := by linear_combination hx + hy + hz + (1 / 2) * hsum
  refine ⟨corner e₁ e₂ e₃ x y z, corner e₁ e₂ e₃ x (-y) (-z), corner e₁ e₂ e₃ (-x) y (-z),
    corner e₁ e₂ e₃ (-x) (-y) z, corner_unit h1 h2 h3 h12 h13 h23 hxyz,
    corner_unit h1 h2 h3 h12 h13 h23 (by linear_combination hxyz),
    corner_unit h1 h2 h3 h12 h13 h23 (by linear_combination hxyz),
    corner_unit h1 h2 h3 h12 h13 h23 (by linear_combination hxyz), box_sum e₁ e₂ e₃ x y z, ?_, ?_, ?_⟩
  · rw [corner_inner h1 h2 h3 h12 h13 h23]
    linear_combination hx - hy - hz - (1 / 2) * hsum
  · rw [corner_inner h1 h2 h3 h12 h13 h23]
    linear_combination -hx + hy - hz - (1 / 2) * hsum
  · rw [corner_inner h1 h2 h3 h12 h13 h23]
    linear_combination -hx - hy + hz - (1 / 2) * hsum

/-! ## Measured classes: the contrasts need no centring and no normalising -/

/-- **A contrast from the six distances.** The contrast between the pair `a b` and the pair `c d`, from the squared
distances alone: the four across the pairs less the two inside them. A part shared by all four classes drops out. -/
theorem contrast_dist (a b c d : E) :
    ‖a + b - c - d‖ ^ 2
      = ‖a - c‖ ^ 2 + ‖a - d‖ ^ 2 + ‖b - c‖ ^ 2 + ‖b - d‖ ^ 2 - ‖a - b‖ ^ 2 - ‖c - d‖ ^ 2 := by
  simp only [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right]
  ring

/-- **The contrasts' budget is the six distances.** For any four classes the three contrasts' squared lengths sum to
the six squared distances, so their shares are a point of the triangle whatever the classes' lengths. -/
theorem contrast_dist_budget (a b c d : E) :
    ‖a + b - c - d‖ ^ 2 + ‖a - b + c - d‖ ^ 2 + ‖minor a b c d‖ ^ 2
      = ‖a - b‖ ^ 2 + ‖a - c‖ ^ 2 + ‖a - d‖ ^ 2 + ‖b - c‖ ^ 2 + ‖b - d‖ ^ 2 + ‖c - d‖ ^ 2 := by
  simp only [minor, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right]
  ring

/-- **One set of homes for each class sits at the centre.** Four classes at right angles to one another, of any
lengths, have three equal contrasts: each has the squared length of the four classes together. -/
theorem orthogonal_contrast (a b c d : E) (hab : inner ℝ a b = (0 : ℝ)) (hac : inner ℝ a c = (0 : ℝ))
    (had : inner ℝ a d = (0 : ℝ)) (hbc : inner ℝ b c = (0 : ℝ)) (hbd : inner ℝ b d = (0 : ℝ))
    (hcd : inner ℝ c d = (0 : ℝ)) :
    ‖a + b - c - d‖ ^ 2 = ‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2 + ‖d‖ ^ 2
      ∧ ‖a - b + c - d‖ ^ 2 = ‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2 + ‖d‖ ^ 2
      ∧ ‖minor a b c d‖ ^ 2 = ‖a‖ ^ 2 + ‖b‖ ^ 2 + ‖c‖ ^ 2 + ‖d‖ ^ 2 := by
  have hba : inner ℝ b a = (0 : ℝ) := by rw [real_inner_comm, hab]
  have hca : inner ℝ c a = (0 : ℝ) := by rw [real_inner_comm, hac]
  have hda : inner ℝ d a = (0 : ℝ) := by rw [real_inner_comm, had]
  have hcb : inner ℝ c b = (0 : ℝ) := by rw [real_inner_comm, hbc]
  have hdb : inner ℝ d b = (0 : ℝ) := by rw [real_inner_comm, hbd]
  have hdc : inner ℝ d c = (0 : ℝ) := by rw [real_inner_comm, hcd]
  refine ⟨?_, ?_, ?_⟩ <;>
  · simp only [minor, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right,
      hab, hac, had, hbc, hbd, hcd, hba, hca, hda, hcb, hdb, hdc]
    ring

/-! ## How the contrasts lean on each other: the opposite edges -/

omit [InnerProductSpace ℝ E] in
/-- **A part shared by all four classes does not reach the contrasts.** -/
theorem contrast_shift (a b c d p : E) :
    (a + p) + (b + p) - (c + p) - (d + p) = a + b - c - d
      ∧ (a + p) - (b + p) + (c + p) - (d + p) = a - b + c - d
      ∧ minor (a + p) (b + p) (c + p) (d + p) = minor a b c d := by
  refine ⟨by abel, by abel, ?_⟩
  simp only [minor]
  abel

/-- **Two contrasts' inner product is a difference of two opposite edges.** Two contrasts are at right angles exactly
when the two edges that face each other across them have the same length. -/
theorem contrast_inner (a b c d : E) :
    inner ℝ (a + b - c - d) (a - b + c - d) = ‖a - d‖ ^ 2 - ‖b - c‖ ^ 2
      ∧ inner ℝ (a + b - c - d) (minor a b c d) = ‖a - c‖ ^ 2 - ‖b - d‖ ^ 2
      ∧ inner ℝ (a - b + c - d) (minor a b c d) = ‖a - b‖ ^ 2 - ‖c - d‖ ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;>
  · simp only [minor, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right,
      real_inner_comm a b, real_inner_comm a c, real_inner_comm a d, real_inner_comm b c, real_inner_comm b d,
      real_inner_comm c d]
    ring

/-- **Two contrasts' difference in size is the angle between two opposite edges.** Two contrasts have the same length
exactly when the two edges that face each other across them are at right angles. The third line is the test of an
analogy: the step from `b` to `a` against the step from `d` to `c`. -/
theorem contrast_diff (a b c d : E) :
    ‖a + b - c - d‖ ^ 2 - ‖a - b + c - d‖ ^ 2 = 4 * inner ℝ (a - d) (b - c)
      ∧ ‖a + b - c - d‖ ^ 2 - ‖minor a b c d‖ ^ 2 = 4 * inner ℝ (a - c) (b - d)
      ∧ ‖a - b + c - d‖ ^ 2 - ‖minor a b c d‖ ^ 2 = 4 * inner ℝ (a - b) (c - d) := by
  refine ⟨?_, ?_, ?_⟩ <;>
  · simp only [minor, ← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right,
      real_inner_comm a b, real_inner_comm a c, real_inner_comm a d, real_inner_comm b c, real_inner_comm b d,
      real_inner_comm c d]
    ring

/-- **The centre of the triangle.** The three contrasts have the same length exactly when the opposite edges are at
right angles (two pairs are enough; the third follows). Four classes that leave a common point in four directions at
right angles are such a shape, whatever their lengths (`orthogonal_contrast`). -/
theorem equal_contrasts_iff (a b c d : E) :
    (‖a + b - c - d‖ ^ 2 = ‖a - b + c - d‖ ^ 2 ∧ ‖a - b + c - d‖ ^ 2 = ‖minor a b c d‖ ^ 2)
      ↔ (inner ℝ (a - d) (b - c) = (0 : ℝ) ∧ inner ℝ (a - b) (c - d) = (0 : ℝ)) := by
  obtain ⟨h1, -, h3⟩ := contrast_diff a b c d
  constructor
  · rintro ⟨e1, e2⟩
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨e1, e2⟩
    exact ⟨by linarith, by linarith⟩

/-- **The third pair follows.** When two pairs of opposite edges are at right angles, so is the third. -/
theorem opposite_edges_third (a b c d : E) (h1 : inner ℝ (a - d) (b - c) = (0 : ℝ))
    (h3 : inner ℝ (a - b) (c - d) = (0 : ℝ)) : inner ℝ (a - c) (b - d) = (0 : ℝ) := by
  obtain ⟨e1, e2, e3⟩ := contrast_diff a b c d
  linarith

/-- **The box.** The three contrasts are at right angles to one another exactly when each pair of opposite edges has
one length: the four classes are alternate corners of a box with right angles. -/
theorem perpendicular_contrasts_iff (a b c d : E) :
    (inner ℝ (a + b - c - d) (a - b + c - d) = (0 : ℝ) ∧ inner ℝ (a + b - c - d) (minor a b c d) = (0 : ℝ)
        ∧ inner ℝ (a - b + c - d) (minor a b c d) = (0 : ℝ))
      ↔ (‖a - d‖ ^ 2 = ‖b - c‖ ^ 2 ∧ ‖a - c‖ ^ 2 = ‖b - d‖ ^ 2 ∧ ‖a - b‖ ^ 2 = ‖c - d‖ ^ 2) := by
  obtain ⟨h1, h2, h3⟩ := contrast_inner a b c d
  rw [h1, h2, h3, sub_eq_zero, sub_eq_zero, sub_eq_zero]

/-! ## Registry nodes -/

def node_additive_minor : NodeMeta :=
  { decl := ``additive_minor, rung := 0, kind := .proven, root := .mathematics,
    title := "A code that adds one vector for each factor closes every minor",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_additive_of_minors : NodeMeta :=
  { decl := ``additive_of_minors, rung := 0, kind := .proven, root := .mathematics,
    title := "A code whose minors against one base class all close adds one vector for each factor",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_equiangular_minor : NodeMeta :=
  { decl := ``equiangular_minor, rung := 0, kind := .proven, root := .mathematics,
    title := "The minor of a lookup: four unit classes with one overlap s have a minor of squared length 4 (1 - s)",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_contrast_budget : NodeMeta :=
  { decl := ``contrast_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "The budget of four classes: the sum and the three contrasts carry four times the classes' squared lengths",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_centred_contrast : NodeMeta :=
  { decl := ``centred_contrast, rung := 0, kind := .proven, root := .mathematics,
    title := "For four unit classes that sum to zero a contrast is one overlap: squared length 8 (1 + overlap)",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_centred_minor : NodeMeta :=
  { decl := ``centred_minor, rung := 0, kind := .proven, root := .mathematics,
    title := "For four unit classes that sum to zero the minor is the overlap of the diagonal: 8 (1 + overlap)",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_centred_budget : NodeMeta :=
  { decl := ``centred_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "The triangle of four-class shapes: the three contrasts' squared lengths sum to 16",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_lookup_overlap : NodeMeta :=
  { decl := ``lookup_overlap, rung := 0, kind := .proven, root := .mathematics,
    title := "The lookup's overlap: a unit class that overlaps the other three equally overlaps them by -1/3",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_lookup_minor : NodeMeta :=
  { decl := ``lookup_minor, rung := 0, kind := .proven, root := .mathematics,
    title := "The lookup's minor takes a third of the budget, the same as each factor",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_equal_contrasts_lookup : NodeMeta :=
  { decl := ``equal_contrasts_lookup, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal contrasts are a lookup: the centre of the triangle is one shape, every overlap -1/3",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_additive_centred : NodeMeta :=
  { decl := ``additive_centred, rung := 0, kind := .proven, root := .mathematics,
    title := "Composition is a rectangle: when the minor closes, the classes that share no factor are opposite",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_minor_zero_iff : NodeMeta :=
  { decl := ``minor_zero_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The minor closes exactly when the classes that share no factor are opposite",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_binding_corner : NodeMeta :=
  { decl := ``binding_corner, rung := 0, kind := .proven, root := .mathematics,
    title := "A corner is a quotient: both factors' contrasts vanish and the minor takes the whole budget",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_shapes_fill : NodeMeta :=
  { decl := ``shapes_fill, rung := 0, kind := .proven, root := .mathematics,
    title := "The shapes fill the triangle: every point is four unit classes at the alternate corners of a box",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_contrast_dist : NodeMeta :=
  { decl := ``contrast_dist, rung := 0, kind := .proven, root := .mathematics,
    title := "A contrast from the six squared distances alone: no centring and no normalising",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_contrast_dist_budget : NodeMeta :=
  { decl := ``contrast_dist_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "For any four classes the three contrasts' squared lengths sum to the six squared distances",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_orthogonal_contrast : NodeMeta :=
  { decl := ``orthogonal_contrast, rung := 0, kind := .proven, root := .mathematics,
    title := "Four classes at right angles to one another, of any lengths, have three equal contrasts",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_contrast_inner : NodeMeta :=
  { decl := ``contrast_inner, rung := 0, kind := .proven, root := .mathematics,
    title := "Two contrasts' inner product is the difference of two opposite edges' squared lengths",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_contrast_diff : NodeMeta :=
  { decl := ``contrast_diff, rung := 0, kind := .proven, root := .mathematics,
    title := "Two contrasts' difference in squared length is four times the inner product of two opposite edges",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_equal_contrasts_iff : NodeMeta :=
  { decl := ``equal_contrasts_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The centre of the triangle: the contrasts are equal exactly when opposite edges are at right angles",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

def node_perpendicular_contrasts_iff : NodeMeta :=
  { decl := ``perpendicular_contrasts_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The box: the contrasts are at right angles exactly when opposite edges are equal",
    paper := "ShapeSignature.lean; v15/DESIGN.md 11.218, 11.220" }

end Foundation.Rung0.ShapeSignature

#print axioms Foundation.Rung0.ShapeSignature.additive_of_minors
#print axioms Foundation.Rung0.ShapeSignature.centred_budget
#print axioms Foundation.Rung0.ShapeSignature.equal_contrasts_lookup
#print axioms Foundation.Rung0.ShapeSignature.minor_zero_iff
#print axioms Foundation.Rung0.ShapeSignature.binding_corner
#print axioms Foundation.Rung0.ShapeSignature.shapes_fill
#print axioms Foundation.Rung0.ShapeSignature.contrast_dist_budget
#print axioms Foundation.Rung0.ShapeSignature.orthogonal_contrast
#print axioms Foundation.Rung0.ShapeSignature.equal_contrasts_iff
#print axioms Foundation.Rung0.ShapeSignature.perpendicular_contrasts_iff
