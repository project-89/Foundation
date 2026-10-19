/-
Rung 0 (substrate) — BETWEEN-MODULE INHIBITION AS AN ENERGY TERM (PROPOSED SPINE LAW A_inh).

THE ORGANISM PIECE (experiments/lm_core/nursery_gate_v0/w1/organism_w1.py `fast_drift`, inherited from v05 `drift`):
the hidden units are partitioned into modules (registers) m; with the module power `A_m = Σ_{k∈m} |w_k|²`, every hidden
unit k feels `−2λ (Σ_{m' ≠ m(k)} A_{m'}) w_k` (`f − 2λ((A.sum − A) @ onehot.T) w`). λ = 1 in training settles and 3 in
every read settle (knob audit B14, B15). No spine law covers this term (SpineGauge, SpineStuartLandau: NOT COVERED).

THE LAW (a definition, like every spine law; that a substrate obeys it is empirical):
  `inhEnergy λ mods w = λ Σ_{a<b} A_a(w) A_b(w)`  (pairwise amplitude competition between modules).

WHAT IS PROVEN (kernel-checked; Mathlib):
* `modPower_line`: along a line `w + t v`, a module's power is the quadratic `A + 2t D + t² A(v)`, with
  `D_m = Σ_{k∈m} Re(conj(w_k) v_k)`.
* `inhEnergy_hasDerivAt_line`: the directional derivative of `inhEnergy` at `w` along `v` is
  `2λ Σ_a D_a (Σ_{b≠a} A_b)`.
* `inhEnergy_grad_eq_organism`: that derivative is `−Σ_a Σ_{k∈mods a} Re(conj(v_k) F_k)` with
  `F_k = −2λ (Σ_{b≠a} A_b) w_k`, the organism's inhibition force on unit k of module a: THE ORGANISM'S INHIBITION DRIFT
  IS MINUS THE CARTESIAN GRADIENT OF `inhEnergy` (in the metric of SpineStuartLandau / SpineGauge's Cartesian chart).
* `inhEnergy_nonneg`: for λ ≥ 0 the term is bounded below by 0, so it never breaks the body's coercivity (TG4).

STATUS: PROPOSED. Adding `inhEnergy` to GenViews' `spineRootedObjects` (making it a spine law) is a canon decision
owed to Michael; until then its nodes are flagged `mathematics`.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SpineInhibition

open Foundation.Meta

variable {n M : ℕ}

/-- A module's power `A_m = Σ_{k∈m} |w_k|²`. -/
noncomputable def modPower (w : Fin n → ℂ) (m : Finset (Fin n)) : ℝ := ∑ k ∈ m, Complex.normSq (w k)

/-- The module's alignment with a direction `v`: `D_m = Σ_{k∈m} Re(conj(w_k) v_k)`. -/
noncomputable def modAlign (w v : Fin n → ℂ) (m : Finset (Fin n)) : ℝ :=
  ∑ k ∈ m, ((starRingEnd ℂ) (w k) * v k).re

/-- **A_inh.** `λ Σ_{a<b} A_a A_b` over modules indexed by `Fin M`. -/
noncomputable def inhEnergy (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w : Fin n → ℂ) : ℝ :=
  lam * ∑ a : Fin M, ∑ b : Fin M, if a < b then modPower w (mods a) * modPower w (mods b) else 0

theorem normSq_line (z v : ℂ) (t : ℝ) :
    Complex.normSq (z + (t : ℂ) * v) = Complex.normSq z + 2 * t * ((starRingEnd ℂ) z * v).re + t ^ 2 * Complex.normSq v := by
  simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.conj_re, Complex.conj_im]
  ring

/-- Along a line a module's power is a quadratic. -/
theorem modPower_line (w v : Fin n → ℂ) (m : Finset (Fin n)) (t : ℝ) :
    modPower (fun k => w k + (t : ℂ) * v k) m
      = modPower w m + 2 * t * modAlign w v m + t ^ 2 * modPower v m := by
  unfold modPower modAlign
  simp only [normSq_line, Finset.sum_add_distrib, Finset.mul_sum]

theorem modPower_hasDerivAt (w v : Fin n → ℂ) (m : Finset (Fin n)) :
    HasDerivAt (fun t : ℝ => modPower (fun k => w k + (t : ℂ) * v k) m) (2 * modAlign w v m) 0 := by
  have h : (fun t : ℝ => modPower (fun k => w k + (t : ℂ) * v k) m)
      = fun t : ℝ => modPower w m + 2 * t * modAlign w v m + t ^ 2 * modPower v m := by
    funext t; exact modPower_line w v m t
  rw [h]
  have h1 : HasDerivAt (fun t : ℝ => 2 * t * modAlign w v m) (2 * modAlign w v m) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).const_mul 2).mul_const (modAlign w v m)
  have h2 : HasDerivAt (fun t : ℝ => t ^ 2 * modPower v m) 0 0 := by
    simpa using ((hasDerivAt_pow 2 (0 : ℝ)).mul_const (modPower v m))
  have h3 := ((hasDerivAt_const (0 : ℝ) (modPower w m)).fun_add h1).fun_add h2
  simpa using h3

/-- **THE DIRECTIONAL DERIVATIVE OF A_inh.** `d/dt inhEnergy(w + t v)|₀ = λ Σ_{a<b} (2 D_a A_b + 2 A_a D_b)`. -/
theorem inhEnergy_hasDerivAt_line (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w v : Fin n → ℂ) :
    HasDerivAt (fun t : ℝ => inhEnergy lam mods (fun k => w k + (t : ℂ) * v k))
      (lam * ∑ a : Fin M, ∑ b : Fin M, if a < b then
        (2 * modAlign w v (mods a) * modPower w (mods b) + modPower w (mods a) * (2 * modAlign w v (mods b))) else 0) 0 := by
  unfold inhEnergy
  apply HasDerivAt.const_mul
  apply HasDerivAt.fun_sum
  intro a _
  apply HasDerivAt.fun_sum
  intro b _
  by_cases hab : a < b
  · simp only [if_pos hab]
    have hmul := (modPower_hasDerivAt w v (mods a)).fun_mul (modPower_hasDerivAt w v (mods b))
    have e : ∀ m : Finset (Fin n), modPower (fun k => w k + ((0 : ℝ) : ℂ) * v k) m = modPower w m := by
      intro m; simp [modPower]
    simpa [e] using hmul
  · simp only [if_neg hab]
    exact hasDerivAt_const _ _

/-- Ordered-pair sums: `Σ_{a<b} (D_a A_b + A_a D_b) = Σ_a D_a Σ_{b≠a} A_b`. -/
theorem pair_sum_symm (D A : Fin M → ℝ) :
    ∑ a : Fin M, ∑ b : Fin M, (if a < b then D a * A b + A a * D b else 0)
      = ∑ a : Fin M, D a * ∑ b : Fin M, (if b ≠ a then A b else 0) := by
  have h1 : ∑ a : Fin M, ∑ b : Fin M, (if a < b then D a * A b + A a * D b else 0)
      = ∑ a : Fin M, ∑ b : Fin M, (if a < b then D a * A b else 0)
        + ∑ a : Fin M, ∑ b : Fin M, (if a < b then A a * D b else 0) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun a _ => ?_)
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun b _ => ?_)
    split_ifs <;> ring
  have h2 : ∑ a : Fin M, ∑ b : Fin M, (if a < b then A a * D b else 0)
      = ∑ a : Fin M, ∑ b : Fin M, (if b < a then D a * A b else 0) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun a _ => Finset.sum_congr rfl (fun b _ => ?_))
    split_ifs <;> ring
  rw [h1, h2, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun a _ => ?_)
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  rcases lt_trichotomy a b with h | h | h
  · have hne : b ≠ a := h.ne'
    have hnb : ¬ b < a := not_lt.mpr h.le
    simp only [if_pos h, if_neg hnb, if_pos hne]
    ring
  · subst h
    simp
  · have hne : b ≠ a := h.ne
    have hna : ¬ a < b := not_lt.mpr h.le
    simp only [if_neg hna, if_pos h, if_pos hne]
    ring

/-- The organism's inhibition force on unit `k` of module `a`: `F_k = −2λ (Σ_{b≠a} A_b) w_k` (`fast_drift`). -/
noncomputable def inhForce (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w : Fin n → ℂ) (a : Fin M) (k : Fin n) : ℂ :=
  ((-2 * lam * ∑ b : Fin M, (if b ≠ a then modPower w (mods b) else 0) : ℝ) : ℂ) * w k

/-- **THE ORGANISM'S INHIBITION DRIFT IS MINUS THE CARTESIAN GRADIENT OF A_inh.** Along every direction `v`,
`d/dt inhEnergy(w + t v)|₀ = −Σ_a Σ_{k∈mods a} Re(conj(v_k) F_k)` with `F_k` the organism's inhibition force. -/
theorem inhEnergy_grad_eq_organism (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w v : Fin n → ℂ) :
    HasDerivAt (fun t : ℝ => inhEnergy lam mods (fun k => w k + (t : ℂ) * v k))
      (-∑ a : Fin M, ∑ k ∈ mods a, ((starRingEnd ℂ) (v k) * inhForce lam mods w a k).re) 0 := by
  refine (inhEnergy_hasDerivAt_line lam mods w v).congr_deriv ?_
  have hpair := pair_sum_symm (fun a => modAlign w v (mods a)) (fun a => modPower w (mods a))
  have hk : ∀ a k, ((starRingEnd ℂ) (v k) * inhForce lam mods w a k).re
      = (-2 * lam * ∑ b : Fin M, (if b ≠ a then modPower w (mods b) else 0)) * ((starRingEnd ℂ) (w k) * v k).re := by
    intro a k
    unfold inhForce
    simp only [Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.conj_re, Complex.conj_im]
    ring
  have hper : ∀ a : Fin M, -(∑ k ∈ mods a, ((starRingEnd ℂ) (v k) * inhForce lam mods w a k).re)
      = 2 * lam * (modAlign w v (mods a) * ∑ b : Fin M, (if b ≠ a then modPower w (mods b) else 0)) := by
    intro a
    rw [Finset.sum_congr rfl (fun k _ => hk a k), ← Finset.mul_sum]
    unfold modAlign
    ring
  have hrhs : -∑ a : Fin M, ∑ k ∈ mods a, ((starRingEnd ℂ) (v k) * inhForce lam mods w a k).re
      = 2 * lam * ∑ a : Fin M, modAlign w v (mods a) * ∑ b : Fin M, (if b ≠ a then modPower w (mods b) else 0) := by
    rw [← Finset.sum_neg_distrib, Finset.sum_congr rfl (fun a _ => hper a), ← Finset.mul_sum]
  rw [hrhs, ← hpair, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun a _ => ?_)
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  split_ifs <;> ring

/-- For `λ ≥ 0` the inhibition energy is nonnegative. -/
theorem inhEnergy_nonneg {lam : ℝ} (hlam : 0 ≤ lam) (mods : Fin M → Finset (Fin n)) (w : Fin n → ℂ) :
    0 ≤ inhEnergy lam mods w := by
  unfold inhEnergy
  apply mul_nonneg hlam
  apply Finset.sum_nonneg; intro a _
  apply Finset.sum_nonneg; intro b _
  split_ifs
  · apply mul_nonneg <;> (unfold modPower; exact Finset.sum_nonneg (fun k _ => Complex.normSq_nonneg _))
  · exact le_refl 0

/-! ## Registered nodes (flagged `mathematics` until `inhEnergy` is admitted as a spine law) -/

def node_modPower_line : NodeMeta :=
  { decl := ``modPower_line, rung := 0, kind := .proven, root := .mathematics,
    title := "Along a line w + t v a module's power is the quadratic A + 2t D + t^2 A(v)",
    paper := "SpineInhibition.lean" }

def node_inhEnergy_hasDerivAt_line : NodeMeta :=
  { decl := ``inhEnergy_hasDerivAt_line, rung := 0, kind := .proven, root := .mathematics,
    title := "The directional derivative of the between-module inhibition energy lambda sum_{a<b} A_a A_b",
    paper := "SpineInhibition.lean" }

def node_pair_sum_symm : NodeMeta :=
  { decl := ``pair_sum_symm, rung := 0, kind := .proven, root := .mathematics,
    title := "Ordered-pair sums: sum_{a<b} (D_a A_b + A_a D_b) = sum_a D_a sum_{b != a} A_b",
    paper := "SpineInhibition.lean" }

def node_inhEnergy_grad_eq_organism : NodeMeta :=
  { decl := ``inhEnergy_grad_eq_organism, rung := 0, kind := .proven, root := .mathematics,
    imports := ["PROPOSED SPINE LAW A_inh: admitting inhEnergy to spineRootedObjects is a canon decision owed to Michael"],
    title := "THE ORGANISM'S BETWEEN-MODULE INHIBITION DRIFT IS MINUS THE CARTESIAN GRADIENT OF lambda sum_{a<b} A_a A_b (fast_drift's -2 lambda (sum_{m' != m} A_m') w_k)",
    paper := "SpineInhibition.lean; w1/organism_w1.py fast_drift; knob audit B14/B15; AUDIT TG1" }

def node_inhEnergy_nonneg : NodeMeta :=
  { decl := ``inhEnergy_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "For lambda >= 0 the between-module inhibition energy is nonnegative (it cannot break the body's coercivity)",
    paper := "SpineInhibition.lean; AUDIT TG4" }

end Foundation.Rung0.SpineInhibition
