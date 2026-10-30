/-
Rung 0 (a substrate design, stated over its own representation) — A QUIET BELL CAN BE ADVANCED n STEPS IN ONE
CLOSED-FORM DRAW, EXACTLY: THE n-STEP SOLUTION OF THE LINEAR NOISY RECURSION, ITS VARIANCE, ITS GAUSSIAN LAW, AND THE
COMPOSITION LAW THAT MAKES PIECEWISE LAZY UPDATES CONSISTENT.

The speed work (dynamics.py ACTIVE-SET RUNS, sparse_noise reduced; the scale/ prototype) advances a quiet bell lazily.
Instead of stepping `z_{k+1} = a z_k + s ξ_k` (`a = 1 - dt·rate`, `ξ_k` standard Gaussian) `n` times, it jumps
  `z ← aⁿ z + s · √((1 - a^(2n))/(1 - a²)) · ξ`
with a single standard Gaussian draw `ξ`. This file proves that the jump is exact.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `walk_eq` (THE n-STEP SOLUTION): for any noise sequence, `zₙ = aⁿ z₀ + s ∑_{k<n} a^(n-1-k) ξ_k`.
* `sum_sq_pow_eq_V`, `V_eq_of_sq_ne_one`, `V_eq_of_sq_eq_one`, `sum_sq_pow_closedForm`, `sum_sq_pow_of_sq_eq_one`
  (THE VARIANCE IDENTITY): `∑_{k<n} (a^(n-1-k))² = Vₙ = ∑_{j<n} (a²)ʲ`, which is `(1 - a^(2n))/(1 - a²)` when
  `a² ≠ 1` and `n` when `a² = 1`.
* `V_succ`, `V_add`, `mean_add` (THE COMPOSITION LAW): `V_{n+1} = a² Vₙ + 1`, `V_{n+m} = a^(2m) Vₙ + V_m`, and
  `a^m (aⁿ z) = a^(n+m) z`: the mean and variance of n steps followed by m steps are those of n + m steps.
* `walk_add` (PATHWISE COMPOSITION): `n + m` steps of the recursion are `m` steps (noise shifted by `n`) started from
  the state after `n` steps.
* `walk_indepFun_noise`: the state after `n` steps is independent of the `n`-th noise.
* `walk_hasLaw`, `walk_hasLaw_closedForm` (THE LAW OF THE STEPWISE RECURSION): if the `ξ_k` are mutually independent
  (`iIndepFun`) standard Gaussians (`gaussianReal 0 1`), then `zₙ` has law `gaussianReal (aⁿ z₀) (s² Vₙ)`, i.e.
  variance `s² (1 - a^(2n))/(1 - a²)` for `a² ≠ 1`.
* `lazyDraw_hasLaw`, `lazy_update_exact`, `lazy_update_exact_closedForm` (THE LAZY JUMP IS EXACT IN DISTRIBUTION): the
  single draw `aⁿ z₀ + s √Vₙ ζ` (`ζ` standard Gaussian) has the same law as the `n`-step recursion.
* `lazy_compose_hasLaw` (LAZY JUMPS COMPOSE): if `Z` has the `n`-step law and `ζ` is an independent standard Gaussian,
  `a^m Z + s √V_m ζ` has the `(n + m)`-step law.

SCOPE (what is NOT shown): exactness of the linear Gaussian update only. It holds while the bell is quiet, i.e. evolves
by this recursion with no input and no coupling; the active-set criterion for quietness, the coupling to other bells,
the discretization `a = 1 - dt·rate` against the continuous decay `e^{-dt·rate}`, and the quality of the pseudo-random
generator are not modelled. `a` is any real (no `|a| < 1` is needed for exactness).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.QuietBellClosedForm

open Foundation.Meta
open MeasureTheory ProbabilityTheory
open scoped NNReal

/-! ## The recursion and its n-step solution -/

/-- A quiet bell's recursion `z_{k+1} = a z_k + s ξ_k` from `z₀`, for a given noise sequence `ξ`. -/
noncomputable def walk (a s : ℝ) (ξ : ℕ → ℝ) (z₀ : ℝ) : ℕ → ℝ
  | 0 => z₀
  | n + 1 => a * walk a s ξ z₀ n + s * ξ n

/-- **THE n-STEP SOLUTION.** `zₙ = aⁿ z₀ + s ∑_{k<n} a^(n-1-k) ξ_k`. -/
theorem walk_eq (a s : ℝ) (ξ : ℕ → ℝ) (z₀ : ℝ) (n : ℕ) :
    walk a s ξ z₀ n = a ^ n * z₀ + s * ∑ k ∈ Finset.range n, a ^ (n - 1 - k) * ξ k := by
  induction n with
  | zero => simp [walk]
  | succ n ih =>
    simp only [walk]
    rw [ih, Finset.sum_range_succ]
    have hsum : ∑ k ∈ Finset.range n, a ^ (n + 1 - 1 - k) * ξ k =
        a * ∑ k ∈ Finset.range n, a ^ (n - 1 - k) * ξ k := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun k hk => ?_)
      have hk' := Finset.mem_range.mp hk
      rw [show n + 1 - 1 - k = (n - 1 - k) + 1 by omega, pow_succ]
      ring
    rw [hsum, show n + 1 - 1 - n = 0 by omega, pow_zero]
    ring

/-- **PATHWISE COMPOSITION.** `n + m` steps are `m` steps, with the noise shifted by `n`, from the state after `n`. -/
theorem walk_add (a s : ℝ) (ξ : ℕ → ℝ) (z₀ : ℝ) (n m : ℕ) :
    walk a s ξ z₀ (n + m) = walk a s (fun k => ξ (n + k)) (walk a s ξ z₀ n) m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    show walk a s ξ z₀ (n + m + 1) = walk a s (fun k => ξ (n + k)) (walk a s ξ z₀ n) (m + 1)
    simp only [walk]
    rw [ih]

/-! ## The variance identity and the composition law -/

/-- The variance factor of `n` quiet steps per unit noise variance: `Vₙ = ∑_{j<n} (a²)ʲ`. -/
noncomputable def V (a : ℝ) (n : ℕ) : ℝ := ∑ j ∈ Finset.range n, (a ^ 2) ^ j

theorem V_nonneg (a : ℝ) (n : ℕ) : 0 ≤ V a n :=
  Finset.sum_nonneg (fun j _ => pow_nonneg (sq_nonneg a) j)

/-- The noise weights' squares sum to `Vₙ`: `∑_{k<n} (a^(n-1-k))² = ∑_{j<n} (a²)ʲ`. -/
theorem sum_sq_pow_eq_V (a : ℝ) (n : ℕ) : ∑ k ∈ Finset.range n, (a ^ (n - 1 - k)) ^ 2 = V a n := by
  have h := Finset.sum_range_reflect (fun j => (a ^ 2) ^ j) n
  unfold V
  rw [← h]
  exact Finset.sum_congr rfl (fun k _ => by ring)

/-- **THE VARIANCE IDENTITY.** For `a² ≠ 1`, `Vₙ = (1 - a^(2n))/(1 - a²)`. -/
theorem V_eq_of_sq_ne_one {a : ℝ} (ha : a ^ 2 ≠ 1) (n : ℕ) : V a n = (1 - a ^ (2 * n)) / (1 - a ^ 2) := by
  unfold V
  rw [geom_sum_eq ha n, ← pow_mul, show (1 : ℝ) - a ^ (2 * n) = -(a ^ (2 * n) - 1) by ring,
    show (1 : ℝ) - a ^ 2 = -(a ^ 2 - 1) by ring, neg_div_neg_eq]

/-- For `a² = 1` (no decay), `Vₙ = n`. -/
theorem V_eq_of_sq_eq_one {a : ℝ} (ha : a ^ 2 = 1) (n : ℕ) : V a n = n := by
  unfold V
  simp [ha]

/-- **THE VARIANCE IDENTITY, AS USED BY THE LAZY UPDATE.**
`∑_{k<n} (a^(n-1-k))² = (1 - a^(2n))/(1 - a²)` for `a² ≠ 1`. -/
theorem sum_sq_pow_closedForm {a : ℝ} (ha : a ^ 2 ≠ 1) (n : ℕ) :
    ∑ k ∈ Finset.range n, (a ^ (n - 1 - k)) ^ 2 = (1 - a ^ (2 * n)) / (1 - a ^ 2) := by
  rw [sum_sq_pow_eq_V, V_eq_of_sq_ne_one ha]

/-- ... and `= n` for `a² = 1`. -/
theorem sum_sq_pow_of_sq_eq_one {a : ℝ} (ha : a ^ 2 = 1) (n : ℕ) :
    ∑ k ∈ Finset.range n, (a ^ (n - 1 - k)) ^ 2 = n := by
  rw [sum_sq_pow_eq_V, V_eq_of_sq_eq_one ha]

/-- One more step: `V_{n+1} = a² Vₙ + 1`. -/
theorem V_succ (a : ℝ) (n : ℕ) : V a (n + 1) = a ^ 2 * V a n + 1 := by
  unfold V
  rw [Finset.sum_range_succ', Finset.mul_sum, pow_zero]
  congr 1
  exact Finset.sum_congr rfl (fun i _ => pow_succ' (a ^ 2) i)

/-- **THE COMPOSITION LAW FOR THE VARIANCE.** `V_{n+m} = a^(2m) Vₙ + V_m`. -/
theorem V_add (a : ℝ) (n m : ℕ) : V a (n + m) = a ^ (2 * m) * V a n + V a m := by
  unfold V
  rw [add_comm n m, Finset.sum_range_add, Finset.mul_sum, add_comm (∑ x ∈ Finset.range m, (a ^ 2) ^ x)]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [pow_add, pow_mul]

/-- **THE COMPOSITION LAW FOR THE MEAN.** `a^m (aⁿ z) = a^(n+m) z`. -/
theorem mean_add (a z : ℝ) (n m : ℕ) : a ^ m * (a ^ n * z) = a ^ (n + m) * z := by
  ring

/-! ## The law of the stepwise recursion and of the lazy draw -/

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} {P : Measure Ω}

/-- The state after `n` steps is a function of the first `n` noises only, hence independent of the `n`-th noise. -/
theorem walk_indepFun_noise {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P) (hmeas : ∀ k, AEMeasurable (ξ k) P)
    (a s z₀ : ℝ) (n : ℕ) :
    IndepFun (fun ω => walk a s (fun k => ξ k ω) z₀ n) (ξ n) P := by
  have h := hind.indepFun_finset₀ (Finset.range n) {n} (by simp) hmeas
  have hφ : Measurable (fun x : Finset.range n → ℝ =>
      a ^ n * z₀ + s * ∑ i : Finset.range n, a ^ (n - 1 - (i : ℕ)) * x i) := by fun_prop
  have hψ : Measurable (fun x : ({n} : Finset ℕ) → ℝ => x ⟨n, Finset.mem_singleton_self n⟩) :=
    measurable_pi_apply _
  have e1 : (fun ω => walk a s (fun k => ξ k ω) z₀ n) =
      (fun x : Finset.range n → ℝ => a ^ n * z₀ + s * ∑ i : Finset.range n, a ^ (n - 1 - (i : ℕ)) * x i) ∘
        (fun ω (i : Finset.range n) => ξ i ω) := by
    funext ω
    simp only [Function.comp_apply]
    rw [walk_eq, ← Finset.sum_coe_sort (s := Finset.range n)]
  have e2 : ξ n = (fun x : ({n} : Finset ℕ) → ℝ => x ⟨n, Finset.mem_singleton_self n⟩) ∘
      (fun ω (i : ({n} : Finset ℕ)) => ξ i ω) := by
    funext ω
    rfl
  rw [e1, e2]
  exact h.comp hφ hψ

/-- **THE LAW OF THE STEPWISE RECURSION.** If the noises are mutually independent standard Gaussians, the state after
`n` steps has law `gaussianReal (aⁿ z₀) (s² Vₙ)`. -/
theorem walk_hasLaw {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P) (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P)
    (a s z₀ : ℝ) (n : ℕ) :
    HasLaw (fun ω => walk a s (fun k => ξ k ω) z₀ n) (gaussianReal (a ^ n * z₀) (s ^ 2 * V a n).toNNReal) P := by
  haveI := hind.isProbabilityMeasure
  induction n with
  | zero =>
    have hV : (s ^ 2 * V a 0).toNNReal = 0 := by simp [V]
    rw [hV, pow_zero, one_mul, gaussianReal_zero_var]
    show HasLaw (fun _ => z₀) (Measure.dirac z₀) P
    exact ⟨aemeasurable_const, by rw [Measure.map_const, measure_univ, one_smul]⟩
  | succ n ih =>
    have hX := gaussianReal_const_mul ih a
    have hY := gaussianReal_const_mul (hlaw n) s
    have hXY : IndepFun (fun ω => a * walk a s (fun k => ξ k ω) z₀ n) (fun ω => s * ξ n ω) P :=
      (walk_indepFun_noise hind (fun k => (hlaw k).aemeasurable) a s z₀ n).comp
        (by fun_prop : Measurable (fun x : ℝ => a * x)) (by fun_prop : Measurable (fun x : ℝ => s * x))
    have hsum := IndepFun.hasLaw_fun_add hX hY hXY
    rw [gaussianReal_conv_gaussianReal] at hsum
    refine ⟨hsum.aemeasurable, hsum.map_eq.trans ?_⟩
    congr 1
    · ring
    · apply NNReal.eq
      rw [NNReal.coe_add, NNReal.coe_mul, NNReal.coe_mul, NNReal.coe_mk, NNReal.coe_mk, NNReal.coe_one,
        Real.coe_toNNReal _ (mul_nonneg (sq_nonneg s) (V_nonneg a n)),
        Real.coe_toNNReal _ (mul_nonneg (sq_nonneg s) (V_nonneg a (n + 1))), V_succ]
      ring

/-- **THE LAW, IN THE CLOSED FORM THE LAZY UPDATE USES.** For `a² ≠ 1`, the state after `n` steps has law
`gaussianReal (aⁿ z₀) (s² (1 - a^(2n))/(1 - a²))`. -/
theorem walk_hasLaw_closedForm {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P)
    (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P) {a : ℝ} (ha : a ^ 2 ≠ 1) (s z₀ : ℝ) (n : ℕ) :
    HasLaw (fun ω => walk a s (fun k => ξ k ω) z₀ n)
      (gaussianReal (a ^ n * z₀) (s ^ 2 * ((1 - a ^ (2 * n)) / (1 - a ^ 2))).toNNReal) P := by
  rw [← V_eq_of_sq_ne_one ha n]
  exact walk_hasLaw hind hlaw a s z₀ n

/-- **THE LAZY DRAW'S LAW.** With one standard Gaussian draw `ζ`, `aⁿ z₀ + s √Vₙ ζ` has law
`gaussianReal (aⁿ z₀) (s² Vₙ)`. -/
theorem lazyDraw_hasLaw {ζ : Ω → ℝ} (hζ : HasLaw ζ (gaussianReal 0 1) P) (a s z₀ : ℝ) (n : ℕ) :
    HasLaw (fun ω => a ^ n * z₀ + s * Real.sqrt (V a n) * ζ ω)
      (gaussianReal (a ^ n * z₀) (s ^ 2 * V a n).toNNReal) P := by
  have h1 := gaussianReal_const_mul hζ (s * Real.sqrt (V a n))
  have h2 := gaussianReal_const_add h1 (a ^ n * z₀)
  refine ⟨h2.aemeasurable, h2.map_eq.trans ?_⟩
  congr 1
  · ring
  · apply NNReal.eq
    rw [NNReal.coe_mul, NNReal.coe_mk, NNReal.coe_one, mul_one,
      Real.coe_toNNReal _ (mul_nonneg (sq_nonneg s) (V_nonneg a n)), mul_pow, Real.sq_sqrt (V_nonneg a n)]

/-- **THE LAZY UPDATE IS EXACT IN DISTRIBUTION.** The `n`-step recursion driven by independent standard Gaussian noises
and the single closed-form draw `aⁿ z₀ + s √Vₙ ζ` have the same law. -/
theorem lazy_update_exact {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P) (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P)
    {ζ : Ω → ℝ} (hζ : HasLaw ζ (gaussianReal 0 1) P) (a s z₀ : ℝ) (n : ℕ) :
    P.map (fun ω => walk a s (fun k => ξ k ω) z₀ n) = P.map (fun ω => a ^ n * z₀ + s * Real.sqrt (V a n) * ζ ω) :=
  (walk_hasLaw hind hlaw a s z₀ n).map_eq.trans (lazyDraw_hasLaw hζ a s z₀ n).map_eq.symm

/-- **THE LAZY UPDATE OF dynamics.py IS EXACT.** For `a² ≠ 1`, the `n`-step recursion and the jump
`aⁿ z₀ + s √((1 - a^(2n))/(1 - a²)) ζ` have the same law. -/
theorem lazy_update_exact_closedForm {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P)
    (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P) {ζ : Ω → ℝ} (hζ : HasLaw ζ (gaussianReal 0 1) P) {a : ℝ}
    (ha : a ^ 2 ≠ 1) (s z₀ : ℝ) (n : ℕ) :
    P.map (fun ω => walk a s (fun k => ξ k ω) z₀ n) =
      P.map (fun ω => a ^ n * z₀ + s * Real.sqrt ((1 - a ^ (2 * n)) / (1 - a ^ 2)) * ζ ω) := by
  rw [← V_eq_of_sq_ne_one ha n]
  exact lazy_update_exact hind hlaw hζ a s z₀ n

/-- **LAZY JUMPS COMPOSE.** If `Z` has the `n`-step law and `ζ` is an independent standard Gaussian, then the jump
`a^m Z + s √V_m ζ` has the `(n + m)`-step law: advancing `n` then `m` steps lazily is advancing `n + m`. -/
theorem lazy_compose_hasLaw (a s z₀ : ℝ) (n m : ℕ) {Z ζ : Ω → ℝ}
    (hZ : HasLaw Z (gaussianReal (a ^ n * z₀) (s ^ 2 * V a n).toNNReal) P)
    (hζ : HasLaw ζ (gaussianReal 0 1) P) (hZζ : IndepFun Z ζ P) :
    HasLaw (fun ω => a ^ m * Z ω + s * Real.sqrt (V a m) * ζ ω)
      (gaussianReal (a ^ (n + m) * z₀) (s ^ 2 * V a (n + m)).toNNReal) P := by
  have hX := gaussianReal_const_mul hZ (a ^ m)
  have hY := gaussianReal_const_mul hζ (s * Real.sqrt (V a m))
  have hXY : IndepFun (fun ω => a ^ m * Z ω) (fun ω => s * Real.sqrt (V a m) * ζ ω) P :=
    hZζ.comp (by fun_prop : Measurable (fun x : ℝ => a ^ m * x))
      (by fun_prop : Measurable (fun x : ℝ => s * Real.sqrt (V a m) * x))
  have hsum := IndepFun.hasLaw_fun_add hX hY hXY
  rw [gaussianReal_conv_gaussianReal] at hsum
  refine ⟨hsum.aemeasurable, hsum.map_eq.trans ?_⟩
  congr 1
  · ring
  · apply NNReal.eq
    rw [NNReal.coe_add, NNReal.coe_mul, NNReal.coe_mul, NNReal.coe_mk, NNReal.coe_mk, NNReal.coe_one,
      Real.coe_toNNReal _ (mul_nonneg (sq_nonneg s) (V_nonneg a n)),
      Real.coe_toNNReal _ (mul_nonneg (sq_nonneg s) (V_nonneg a (n + m))), V_add, mul_pow,
      Real.sq_sqrt (V_nonneg a m)]
    ring

/-! ## Bounded theorem-graph surface -/

def node_walk_eq : NodeMeta :=
  { decl := ``walk_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "The quiet-bell recursion z_{k+1} = a z_k + s xi_k has the n-step solution z_n = a^n z_0 + s sum_{k<n} a^(n-1-k) xi_k",
    paper := "QuietBellClosedForm.lean; dynamics.py ACTIVE-SET RUNS (sparse_noise reduced); scale/ (the speed prototype)" }

def node_sum_sq_pow_closedForm : NodeMeta :=
  { decl := ``sum_sq_pow_closedForm, rung := 0, kind := .proven, root := .mathematics,
    title := "THE VARIANCE IDENTITY: sum_{k<n} (a^(n-1-k))^2 = (1 - a^(2n))/(1 - a^2) for a^2 != 1 (and n for a^2 = 1)",
    paper := "QuietBellClosedForm.lean; dynamics.py ACTIVE-SET RUNS (sparse_noise reduced); scale/ (the speed prototype)" }

def node_V_add : NodeMeta :=
  { decl := ``V_add, rung := 0, kind := .proven, root := .mathematics,
    title := "THE COMPOSITION LAW: the n-step variance factor obeys V_(n+m) = a^(2m) V_n + V_m (with means a^m (a^n z) = a^(n+m) z)",
    paper := "QuietBellClosedForm.lean; dynamics.py ACTIVE-SET RUNS (sparse_noise reduced); scale/ (the speed prototype)" }

def node_walk_hasLaw : NodeMeta :=
  { decl := ``walk_hasLaw, rung := 0, kind := .proven, root := .mathematics,
    title := "With independent standard Gaussian noises, the quiet bell after n steps has law N(a^n z_0, s^2 V_n), V_n = sum_{j<n} a^(2j)",
    paper := "QuietBellClosedForm.lean; dynamics.py ACTIVE-SET RUNS (sparse_noise reduced); scale/ (the speed prototype)" }

def node_lazy_update_exact_closedForm : NodeMeta :=
  { decl := ``lazy_update_exact_closedForm, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LAZY UPDATE IS EXACT: for a^2 != 1, n Gaussian steps and the single draw a^n z_0 + s sqrt((1 - a^(2n))/(1 - a^2)) zeta have the same law",
    paper := "QuietBellClosedForm.lean; dynamics.py ACTIVE-SET RUNS (sparse_noise reduced); scale/ (the speed prototype)" }

def node_lazy_compose_hasLaw : NodeMeta :=
  { decl := ``lazy_compose_hasLaw, rung := 0, kind := .proven, root := .mathematics,
    title := "LAZY JUMPS COMPOSE: an n-step lazy state advanced m more steps by an independent closed-form draw has the (n + m)-step law",
    paper := "QuietBellClosedForm.lean; dynamics.py ACTIVE-SET RUNS (sparse_noise reduced); scale/ (the speed prototype)" }

end Foundation.Rung0.QuietBellClosedForm
