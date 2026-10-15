/-
Rung 0 (substrate) — THE PROTOTYPE CENTROID LAW: where the organism's S(n), θ_join and leave-one-out correction
come from.

The nursery organism keeps a running centroid (prototype) of the unit phasors of a stimulus's presentations. It
judges a new presentation by its normalized overlap with that centroid. Its thresholds use the "L1 law"
S(n) = c / √(1/n + (1 − 1/n)c), with c = f·R₀(κ)², the expected overlap of two presentations of the same stimulus.
Its identity and coherence tests (v0.12/v0.13) use LEAVE-ONE-OUT matches, because a member scored against a centroid
that contains it is biased upward. This file proves both, exactly, in the EQUICORRELATED model: n unit vectors with
pairwise inner product c, and a fresh unit vector with inner product c to each of them.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `norm_sq_sum`: ‖Σ uᵢ‖² = n (1 + (n − 1) c).
* `inner_sum_member`: ⟪Σ uⱼ, uᵢ⟫ = 1 + (n − 1) c (a member against the centroid that contains it).
* `inner_sum_fresh`: ⟪Σ uⱼ, v⟫ = n c (a fresh presentation).
* `fresh_match_sq` / `S_law_eq`: the fresh normalized match squared is n c² / (1 + (n − 1) c). Equivalently the
  fresh match is c / √(1/n + (1 − 1/n) c), the organism's S(n) exactly.
* `member_match_sq`: a member's in-sample normalized match squared is (1 + (n − 1) c) / n.
* `in_sample_bias_pos`: for 0 < c < 1 and n ≥ 1, the in-sample match squared EXCEEDS the fresh match squared. The
  difference is (1 − c)(1 + (2n − 1)c) / (n(1 + (n − 1)c)) > 0. This is the bias the leave-one-out correction
  removes. A leave-one-out match is itself a fresh match against the other n − 1 members, i.e. S(n − 1).
* `S_law_mono`: S(n)² = n c² / (1 + (n − 1)c) is nondecreasing in n for 0 ≤ c ≤ 1 (bigger prototypes match their
  own stimulus better), and `S_law_lt_sqrt_c`: it stays below c (its limit).

SCOPE (do not round up):
- EXACT statements in the equicorrelated model (all pairwise overlaps equal to c). Real presentations have random
  overlaps whose MEAN is c. The organism's S(n) is the model value plugged in at the mean (a mean-field
  approximation), not an expectation of the ratio.
- The value c = f·R₀(κ)² (masking fraction f, von Mises mean resultant R₀) is the organism's derivation for W1's noise
  model, not proven here.
- The organism uses the modulus of a complex overlap; this file works in a real inner-product space (the overlaps as
  real numbers).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PrototypeCentroidLaw

open Finset RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The equicorrelated Gram condition: unit vectors with pairwise inner product `c`. -/
def Equicorrelated {n : ℕ} (u : Fin n → E) (c : ℝ) : Prop :=
  ∀ i j, inner ℝ (u i) (u j) = if i = j then 1 else c

theorem sum_gram_row {n : ℕ} (c : ℝ) (i : Fin n) :
    ∑ j : Fin n, (if i = j then (1 : ℝ) else c) = 1 + (n - 1) * c := by
  have h : ∀ j : Fin n, (if i = j then (1 : ℝ) else c) = c + (if i = j then 1 - c else 0) := by
    intro j; split_ifs <;> ring
  rw [Finset.sum_congr rfl (fun j _ => h j), Finset.sum_add_distrib, Finset.sum_ite_eq]
  simp only [Finset.mem_univ, if_true, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

theorem inner_sum_member {n : ℕ} {u : Fin n → E} {c : ℝ} (h : Equicorrelated u c) (i : Fin n) :
    inner ℝ (∑ j, u j) (u i) = 1 + (n - 1) * c := by
  rw [sum_inner]
  have : ∀ j, inner ℝ (u j) (u i) = if i = j then (1 : ℝ) else c := by
    intro j; rw [h j i]; by_cases hij : i = j
    · subst hij; simp
    · simp [hij, Ne.symm hij]
  rw [Finset.sum_congr rfl (fun j _ => this j), sum_gram_row]

theorem norm_sq_sum {n : ℕ} {u : Fin n → E} {c : ℝ} (h : Equicorrelated u c) :
    ‖∑ j, u j‖ ^ 2 = n * (1 + (n - 1) * c) := by
  rw [← real_inner_self_eq_norm_sq, inner_sum]
  rw [Finset.sum_congr rfl (fun i _ => inner_sum_member h i)]
  simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

theorem inner_sum_fresh {n : ℕ} {u : Fin n → E} {v : E} {c : ℝ} (hv : ∀ j, inner ℝ (u j) v = c) :
    inner ℝ (∑ j, u j) v = n * c := by
  rw [sum_inner, Finset.sum_congr rfl (fun j _ => hv j)]
  simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]

/-- The fresh normalized match, squared: `⟪Σu, v⟫² / ‖Σu‖² = n c² / (1 + (n − 1) c)`. -/
theorem fresh_match_sq {n : ℕ} (hn : 0 < n) {u : Fin n → E} {v : E} {c : ℝ} (h : Equicorrelated u c)
    (hv : ∀ j, inner ℝ (u j) v = c) (_hpos : 0 < 1 + (n - 1) * c) :
    (inner ℝ (∑ j, u j) v) ^ 2 / ‖∑ j, u j‖ ^ 2 = n * c ^ 2 / (1 + (n - 1) * c) := by
  rw [inner_sum_fresh hv, norm_sq_sum h]
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  field_simp

/-- A member's in-sample normalized match, squared: `(1 + (n − 1) c) / n`. -/
theorem member_match_sq {n : ℕ} (hn : 0 < n) {u : Fin n → E} {c : ℝ} (h : Equicorrelated u c) (i : Fin n)
    (hpos : 0 < 1 + (n - 1) * c) :
    (inner ℝ (∑ j, u j) (u i)) ^ 2 / ‖∑ j, u j‖ ^ 2 = (1 + (n - 1) * c) / n := by
  rw [inner_sum_member h i, norm_sq_sum h]
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  field_simp

/-- The organism's L1-law form: `n c² / (1 + (n − 1) c) = (c / √(1/n + (1 − 1/n) c))²`. -/
theorem S_law_eq {n : ℕ} (hn : 0 < n) {c : ℝ} (hpos : 0 < 1 + (n - 1) * c) :
    n * c ^ 2 / (1 + (n - 1) * c) = (c / Real.sqrt (1 / n + (1 - 1 / n) * c)) ^ 2 := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have harg : 0 < 1 / n + (1 - 1 / n) * c := by
    have e : 1 / (n : ℝ) + (1 - 1 / n) * c = (1 + (n - 1) * c) / n := by field_simp
    rw [e]; exact div_pos hpos hn'
  rw [div_pow, Real.sq_sqrt harg.le]
  have e : 1 / (n : ℝ) + (1 - 1 / n) * c = (1 + (n - 1) * c) / n := by field_simp
  rw [e]; field_simp

/-- IN-SAMPLE BIAS. For 0 < c < 1 a member scored against a centroid that contains it matches strictly better than
a fresh presentation of the same stimulus (member² − fresh² = (1 − c)(1 + (2n − 1)c) / (n(1 + (n − 1)c)) > 0). -/
theorem in_sample_bias_pos {n : ℕ} (hn : 0 < n) {c : ℝ} (hc0 : 0 < c) (hc1 : c < 1) :
    n * c ^ 2 / (1 + (n - 1) * c) < (1 + (n - 1) * c) / n := by
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hpos : 0 < 1 + (n - 1) * c := by nlinarith
  rw [div_lt_div_iff₀ hpos (by linarith)]
  -- n² c² < (1 + (n − 1)c)²  ⇔  n c < 1 + (n − 1) c  ⇔  c < 1
  have h1 : (n : ℝ) * c < 1 + (n - 1) * c := by nlinarith
  have h2 : 0 ≤ (n : ℝ) * c := by positivity
  nlinarith [mul_lt_mul'' h1 h1 h2 h2]

/-- S(n)² = n c² / (1 + (n − 1)c) is nondecreasing in n for 0 ≤ c ≤ 1. -/
theorem S_law_mono {c : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) {n m : ℕ} (hn : 0 < n) (hnm : n ≤ m) :
    n * c ^ 2 / (1 + (n - 1) * c) ≤ m * c ^ 2 / (1 + (m - 1) * c) := by
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hnm' : (n : ℝ) ≤ m := by exact_mod_cast hnm
  have hpn : 0 < 1 + (n - 1) * c := by nlinarith
  have hpm : 0 < 1 + (m - 1) * c := by nlinarith
  rw [div_le_div_iff₀ hpn hpm]
  -- n c²(1 + (m−1)c) ≤ m c²(1 + (n−1)c)  ⇔  c²(1 − c)(m − n) ≥ 0
  have : 0 ≤ c ^ 2 * (1 - c) * ((m : ℝ) - n) := by
    apply mul_nonneg (mul_nonneg (sq_nonneg c) (by linarith)) (by linarith)
  nlinarith

/-- S(n)² stays below its limit c (for 0 ≤ c < 1). -/
theorem S_law_lt_sqrt_c {c : ℝ} (hc0 : 0 < c) (hc1 : c < 1) {n : ℕ} (hn : 0 < n) :
    n * c ^ 2 / (1 + (n - 1) * c) < c := by
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hpos : 0 < 1 + (n - 1) * c := by nlinarith
  rw [div_lt_iff₀ hpos]
  nlinarith


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_S_law_eq : Foundation.Meta.NodeMeta :=
  { decl := ``S_law_eq, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: equicorrelated presentations (mean-field: real overlaps are random with mean c = f·R₀(κ)²)"],
    title := "The organism's S(n) = c/√(1/n+(1−1/n)c) is EXACTLY the fresh-presentation match in the equicorrelated model",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_fresh_match_sq : Foundation.Meta.NodeMeta :=
  { decl := ``fresh_match_sq, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "Equicorrelated centroid: fresh normalized match² = n c²/(1+(n−1)c)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_in_sample_bias_pos : Foundation.Meta.NodeMeta :=
  { decl := ``in_sample_bias_pos, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: equicorrelated presentations"],
    title := "IN-SAMPLE BIAS: a member matches its own centroid strictly better than a fresh presentation; the leave-one-out correction removes it",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_S_law_mono : Foundation.Meta.NodeMeta :=
  { decl := ``S_law_mono, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "S(n)² is nondecreasing in n for 0 ≤ c ≤ 1",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.PrototypeCentroidLaw
