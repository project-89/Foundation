/-
Geometry of a two-center representation in a real inner product space.
The response is averaged over independent choices of the two sites.
This checks a representation and score margins. It supplies no force law,
atomic parameters, or direction of change for a nonlinear contact score.
-/
import Mathlib

set_option autoImplicit false
noncomputable section
namespace CenteredContact

def mix (p a b : ℝ) := p * a + (1 - p) * b

/-- Rows correspond to the first split, columns to the second. -/
def pairMean (p q a b c d : ℝ) := mix p (mix q a b) (mix q c d)

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def proximal (x v : E) (p : ℝ) := x - (1 - p) • v
def distal (x v : E) (p : ℝ) := x + p • v

/-- The directed separation and the original center are both preserved. -/
theorem centered (x v : E) (p : ℝ) :
    distal x v p - proximal x v p = v ∧
    p • proximal x v p + (1 - p) • distal x v p = x := by
  unfold proximal distal
  constructor <;> module

/-- The second moment about any test point gains the within-site variance. -/
theorem one_split (x v y : E) (p : ℝ) :
    mix p (‖proximal x v p - y‖ ^ 2) (‖distal x v p - y‖ ^ 2) =
      ‖x - y‖ ^ 2 + p * (1 - p) * ‖v‖ ^ 2 := by
  unfold mix proximal distal
  rw [sub_right_comm, add_sub_right_comm, norm_sub_sq_real (x - y),
    norm_add_sq_real (x - y)]
  simp only [real_inner_smul_right, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  ring

/-- With independent splits both variances add. No restriction on the angle
between v and w or the dimension of the ambient space is needed. -/
theorem pair_squared_distance (x y v w : E) (p q : ℝ) :
    pairMean p q
      (‖proximal x v p - proximal y w q‖ ^ 2)
      (‖proximal x v p - distal y w q‖ ^ 2)
      (‖distal x v p - proximal y w q‖ ^ 2)
      (‖distal x v p - distal y w q‖ ^ 2) =
    ‖x - y‖ ^ 2 + p * (1 - p) * ‖v‖ ^ 2 + q * (1 - q) * ‖w‖ ^ 2 := by
  unfold pairMean
  rw [norm_sub_rev (proximal x v p) (proximal y w q),
      norm_sub_rev (proximal x v p) (distal y w q),
      norm_sub_rev (distal x v p) (proximal y w q),
      norm_sub_rev (distal x v p) (distal y w q),
      one_split, one_split, norm_sub_rev y (proximal x v p), norm_sub_rev y (distal x v p),
      ← one_split x v y p]
  unfold mix
  ring

private theorem mix_interval {p a b lo hi : ℝ} (hp : p ∈ Set.Icc (0 : ℝ) 1)
    (ha : a ∈ Set.Icc lo hi) (hb : b ∈ Set.Icc lo hi) : mix p a b ∈ Set.Icc lo hi := by
  have h : 0 ≤ 1 - p := sub_nonneg.mpr hp.2
  unfold mix
  constructor
  · linarith only [mul_le_mul_of_nonneg_left ha.1 hp.1, mul_le_mul_of_nonneg_left hb.1 h]
  · linarith only [mul_le_mul_of_nonneg_left ha.2 hp.1, mul_le_mul_of_nonneg_left hb.2 h]

/-- In particular a contact response in [0,1] stays in [0,1]. -/
theorem pair_interval {p q a b c d lo hi : ℝ} (hp : p ∈ Set.Icc (0 : ℝ) 1)
    (hq : q ∈ Set.Icc (0 : ℝ) 1)
    (ha : a ∈ Set.Icc lo hi) (hb : b ∈ Set.Icc lo hi)
    (hc : c ∈ Set.Icc lo hi) (hd : d ∈ Set.Icc lo hi) :
    pairMean p q a b c d ∈ Set.Icc lo hi :=
  mix_interval hp (mix_interval hq ha hb) (mix_interval hq hc hd)

/-- For two fixed candidates, errors relative to a common score offset
cannot reverse a strict gap larger than the sum of their error bounds. -/
theorem stable_order {a b a' b' offset ε δ : ℝ}
    (ha : |a' - a - offset| ≤ ε) (hb : |b' - b - offset| ≤ δ)
    (gap : ε + δ < b - a) : a' < b' := by
  linarith only [(abs_le.mp ha).2, (abs_le.mp hb).1, gap]

#print axioms centered
#print axioms one_split
#print axioms pair_squared_distance
#print axioms pair_interval
#print axioms stable_order

end CenteredContact
