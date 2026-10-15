/-
Rung 0 (substrate) — E1 DISCHARGE KERNEL: the clamped Kuramoto Hessian is the GROUNDED
WEIGHTED LAPLACIAN, and under the coherent-weights condition it is positive definite.

THE PHYSICS (docs/E1_DISCHARGE_2026-07-04.md; EP gap ledger Gap 3,
docs/EP_GAP_LEDGER_2026-07-03.md:64-75). Equilibrium propagation's silent precondition (E1)
asks that the free phase settle at an ISOLATED NONDEGENERATE local minimum of the clamped
Kuramoto energy. At a clamped critical point θ*, the free-block Hessian of
H(θ) = −∑_{i,j} K_ij cos(θ_i − θ_j) is the grounded weighted Laplacian with effective
weights w_ij := K_ij·cos(θ*_i − θ*_j): off-diagonal −w_ij on free–free pairs, diagonal
∑_{j~i} w_ij over ALL neighbours (clamped included — that is the grounding). Its quadratic
form is the grounded Dirichlet energy

  xᵀ(∇²_FF H)x = ∑_{free–free edges} w_ij (x_i − x_j)² + ∑_{free–clamped edges} w_ib x_i² ,

which in the all-vertices double-sum convention used here (x extended by 0 on the clamped
set) is literally ∑_i ∑_j w_ij (x_i − x_j)² — the grounding terms appear automatically
because x vanishes on clamped coordinates. This file proves, kernel-level:

  1. `grounded_quadform_posDef` — the abstract grounded-Laplacian quadratic form
     (edge part + boundary-weight part) is positive definite when the weights are
     nonnegative and every vertex reaches a positively-grounded vertex through
     positive-weight edges. Connectivity is encoded as `Relation.ReflTransGen` of the
     positive-weight step relation — reachability, not an assumed conclusion.
  2. `clamped_dirichlet_posDef` — the support form used by the Kuramoto instantiation:
     grounding realized by x ≡ 0 outside the free set F, positivity required only on
     F-incident pairs (both-clamped pairs contribute 0 regardless of their w sign).
  3. `kuramotoLine_secondDeriv` — on the ACTUAL certified energy (`kuramotoEnergy`,
     Kuramoto.lean): the second derivative of t ↦ H(θ + t·x) at 0 IS the weighted form
     ∑_i ∑_j K_ij cos(θ_i − θ_j)(x_i − x_j)². Proved by two `HasDerivAt` chains (cos → sin
     → cos on affine arguments); no matrix plumbing, no assumed Hessian.
  4. `kuramotoLine_deriv_zero_of_critical` — at a clamped critical point
     (∑_j (K_ij + K_ji) sin(θ_i − θ_j) = 0 on F), the first derivative of every admissible
     line vanishes: t = 0 is a critical point of each line restriction.
  5. `kuramoto_clamped_hessian_posdef` + capstone `kuramoto_coherent_critical_strict`:
     coherent weights + every free vertex grounded ⇒ along EVERY nonzero free-supported
     direction the line restriction has zero slope and strictly positive second derivative
     at θ*. That is the direction-wise statement of "the clamped Hessian is PD at θ*".

THE τ_PLM TIE (why "coherent ⇒ positive weight" is the program's own condition): the
decalibrated PLM threshold is τ* := R₀(K_BKT) = 0.30320246 (docs/LT03_DECALIBRATION_
2026-06-24.md §1, cert-enforced). A τ*-coherent bond has cos(θ_i − θ_j) ≥ 0.3032 > 0
(phase gap ≤ 72.35° < 90°), so w_ij = K_ij cos(θ_i − θ_j) > 0 whenever K_ij > 0:
PLM-coherence supplies the positivity hypothesis with margin. Instance check: the ep_toy
clamped Hessians have min-eigs 0.416–0.667 (EP_KURAMOTO_2026-07-02.md §3.2) — note that toy
has mixed-sign Gaussian couplings, so it passes by the direct eigencheck, not by the
sign certificate; the two are independent per-instance certificates (O(E) vs O(F³)).

HONEST SCOPE: this file proves the QUADRATIC-FORM layer: form = second directional
derivative (kernel), form positive definite under the checkable condition (kernel), line
restrictions strictly second-order minimal at coherent clamped critical points (kernel).
The textbook packaging "PD Hessian at a critical point ⇒ isolated nondegenerate strict
local minimum of the multivariate restriction" (second-order sufficiency + inverse function
theorem on ∇H) is carried at paper level in docs/E1_DISCHARGE_2026-07-04.md §5 — named,
not smuggled. Also NOT proven: that the dynamics REACHES a coherent critical point
(convergence-to-which-attractor; `kuramoto_converges_to_PLMs` gives the critical SET only).

HONEST STATUS: `proven` (all nodes kernel-certified, no sorry; axiom basis = blessed three).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta

/-! ### The abstract grounded-Laplacian layer -/

section Abstract

variable {ι : Type*} [Fintype ι]

/-- **Grounded weighted-Laplacian quadratic form is positive definite** (the E1 core,
abstract form). On a finite vertex set with symmetric-role edge weights `w` (nonnegative
off-diagonal) and grounding weights `wb ≥ 0`, if every vertex reaches some positively
grounded vertex (`0 < wb b`) through a chain of positive-weight edges
(`Relation.ReflTransGen` of the step relation `0 < w a c`), then

  `0 < ∑ i, ∑ j, w i j (x i − x j)² + ∑ i, wb i (x i)²`   for every `x ≠ 0`.

Proof: every term is nonnegative; if the total vanishes, each term vanishes, so `x` is
constant across every positive-weight edge and zero at every positively grounded vertex;
reachability propagates the boundary zero back to every vertex, so `x = 0`. Connectivity
enters as genuine reachability — nothing about the conclusion is assumed. -/
theorem grounded_quadform_posDef (w : ι → ι → ℝ) (wb : ι → ℝ) (x : ι → ℝ)
    (hw : ∀ i j, i ≠ j → 0 ≤ w i j) (hwb : ∀ i, 0 ≤ wb i)
    (hconn : ∀ i, ∃ b, Relation.ReflTransGen (fun a c => 0 < w a c) i b ∧ 0 < wb b)
    (hx : x ≠ 0) :
    0 < (∑ i, ∑ j, w i j * (x i - x j) ^ 2) + ∑ i, wb i * x i ^ 2 := by
  have hterm : ∀ i j : ι, 0 ≤ w i j * (x i - x j) ^ 2 := by
    intro i j
    by_cases hij : i = j
    · subst hij; rw [sub_self]; simp
    · exact mul_nonneg (hw i j hij) (sq_nonneg _)
  have hA : 0 ≤ ∑ i, ∑ j, w i j * (x i - x j) ^ 2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => hterm i j
  have hB : 0 ≤ ∑ i, wb i * x i ^ 2 :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hwb i) (sq_nonneg _)
  rcases (add_nonneg hA hB).lt_or_eq with h | h
  · exact h
  exfalso
  -- both pieces vanish
  have hA0 : (∑ i, ∑ j, w i j * (x i - x j) ^ 2) = 0 := le_antisymm (by linarith) hA
  have hB0 : (∑ i, wb i * x i ^ 2) = 0 := le_antisymm (by linarith) hB
  -- edge terms vanish ⇒ x constant across positive-weight edges
  have hz : ∀ i j : ι, w i j * (x i - x j) ^ 2 = 0 := by
    intro i j
    have houter := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => Finset.sum_nonneg fun j _ => hterm i j)).mp hA0 i (Finset.mem_univ i)
    exact (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hterm i j)).mp houter j
      (Finset.mem_univ j)
  have hstep : ∀ a c : ι, 0 < w a c → x a = x c := by
    intro a c hac
    have h2 : (x a - x c) ^ 2 = 0 := by
      rcases mul_eq_zero.mp (hz a c) with h' | h'
      · exact absurd h' hac.ne'
      · exact h'
    exact sub_eq_zero.mp ((pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp h2)
  have hconst : ∀ {a c : ι},
      Relation.ReflTransGen (fun a c => 0 < w a c) a c → x a = x c := by
    intro a c h
    induction h with
    | refl => rfl
    | tail _ hedge ih => exact ih.trans (hstep _ _ hedge)
  -- boundary terms vanish ⇒ x zero at positively grounded vertices
  have hbdry : ∀ b : ι, 0 < wb b → x b = 0 := by
    intro b hb
    have hzb := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => mul_nonneg (hwb i) (sq_nonneg _))).mp hB0 b (Finset.mem_univ b)
    rcases mul_eq_zero.mp hzb with h' | h'
    · exact absurd h' hb.ne'
    · exact (pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp h'
  -- propagate: every vertex is zero
  obtain ⟨i0, hi0⟩ := Function.ne_iff.mp hx
  simp only [Pi.zero_apply] at hi0
  obtain ⟨b, hreach, hb⟩ := hconn i0
  exact hi0 ((hconst hreach).trans (hbdry b hb))

/-- **Clamped-support Dirichlet form is positive definite** — the form the Kuramoto
instantiation actually needs. Grounding is realized by SUPPORT: `x ≡ 0` outside the free
set `F` (the clamped coordinates do not move), and the all-vertices double sum
`∑ i, ∑ j, w i j (x i − x j)²` then contains the boundary terms `w i b · x i²`
automatically. Hypotheses: `w ≥ 0` on every F-incident off-diagonal pair (both-clamped
pairs contribute 0 whatever their sign — their endpoints carry `x = 0`), and every free
vertex reaches some clamped vertex through positive-weight edges (every free component
touches ground). Then the form is strictly positive for every `x ≠ 0` supported in `F`. -/
theorem clamped_dirichlet_posDef (w : ι → ι → ℝ) (F : Finset ι) (x : ι → ℝ)
    (hw : ∀ i j, i ≠ j → i ∈ F ∨ j ∈ F → 0 ≤ w i j)
    (hsupp : ∀ i, i ∉ F → x i = 0)
    (hconn : ∀ i ∈ F, ∃ b, b ∉ F ∧
      Relation.ReflTransGen (fun a c => 0 < w a c) i b)
    (hx : ∃ i, x i ≠ 0) :
    0 < ∑ i, ∑ j, w i j * (x i - x j) ^ 2 := by
  have hterm : ∀ i j : ι, 0 ≤ w i j * (x i - x j) ^ 2 := by
    intro i j
    by_cases hij : i = j
    · subst hij; rw [sub_self]; simp
    by_cases hmem : i ∈ F ∨ j ∈ F
    · exact mul_nonneg (hw i j hij hmem) (sq_nonneg _)
    · rw [not_or] at hmem
      rw [hsupp i hmem.1, hsupp j hmem.2, sub_self]
      simp
  have hQnn : 0 ≤ ∑ i, ∑ j, w i j * (x i - x j) ^ 2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => hterm i j
  rcases hQnn.lt_or_eq with hQ | hQ
  · exact hQ
  exfalso
  have hz : ∀ i j : ι, w i j * (x i - x j) ^ 2 = 0 := by
    intro i j
    have houter := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => Finset.sum_nonneg fun j _ => hterm i j)).mp hQ.symm i (Finset.mem_univ i)
    exact (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hterm i j)).mp houter j
      (Finset.mem_univ j)
  have hstep : ∀ a c : ι, 0 < w a c → x a = x c := by
    intro a c hac
    have h2 : (x a - x c) ^ 2 = 0 := by
      rcases mul_eq_zero.mp (hz a c) with h' | h'
      · exact absurd h' hac.ne'
      · exact h'
    exact sub_eq_zero.mp ((pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp h2)
  have hconst : ∀ {a c : ι},
      Relation.ReflTransGen (fun a c => 0 < w a c) a c → x a = x c := by
    intro a c h
    induction h with
    | refl => rfl
    | tail _ hedge ih => exact ih.trans (hstep _ _ hedge)
  obtain ⟨i0, hi0⟩ := hx
  apply hi0
  by_cases hiF : i0 ∈ F
  · obtain ⟨b, hbF, hreach⟩ := hconn i0 hiF
    exact (hconst hreach).trans (hsupp b hbF)
  · exact hsupp i0 hiF

end Abstract

/-! ### The Kuramoto instantiation: line restrictions of the certified energy -/

variable {n : ℕ}

/-- First derivative of the line restriction `t ↦ H(θ + t·x)` of the certified Kuramoto
energy: `d/dt H(θ + t·x) = ∑_i ∑_j K_ij (x_i − x_j) sin((θ_i − θ_j) + t(x_i − x_j))`.
Pure `HasDerivAt` chain — cos of affine arguments, summed. -/
theorem kuramotoLine_hasDerivAt (K : Fin n → Fin n → ℝ) (θ x : EuclideanSpace ℝ (Fin n))
    (t : ℝ) :
    HasDerivAt (fun s : ℝ => kuramotoEnergy K (θ + s • x))
      (∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * Real.sin ((θ i - θ j) + t * (x i - x j))) t := by
  have hfun : (fun s : ℝ => kuramotoEnergy K (θ + s • x))
      = fun s : ℝ => -∑ i : Fin n, ∑ j : Fin n,
          K i j * Real.cos ((θ i - θ j) + s * (x i - x j)) := by
    funext s
    unfold kuramotoEnergy
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    have harg : (θ + s • x) i - (θ + s • x) j = (θ i - θ j) + s * (x i - x j) := by
      simp only [PiLp.add_apply, PiLp.smul_apply, smul_eq_mul]
      ring
    rw [harg]
  rw [hfun]
  have hbuild : HasDerivAt
      (fun s : ℝ => -∑ i : Fin n, ∑ j : Fin n,
        K i j * Real.cos ((θ i - θ j) + s * (x i - x j)))
      (-∑ i : Fin n, ∑ j : Fin n,
        K i j * (-Real.sin ((θ i - θ j) + t * (x i - x j)) * (x i - x j))) t := by
    refine HasDerivAt.neg ?_
    refine HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => ?_
    exact (((hasDerivAt_mul_const (x i - x j)).const_add (θ i - θ j)).cos).const_mul (K i j)
  have hval : (-∑ i : Fin n, ∑ j : Fin n,
        K i j * (-Real.sin ((θ i - θ j) + t * (x i - x j)) * (x i - x j)))
      = ∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * Real.sin ((θ i - θ j) + t * (x i - x j)) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  exact hval ▸ hbuild

/-- The derivative of the line restriction, as a function of `t` (funext of the pointwise
`HasDerivAt`). Feeds the second-derivative computation. -/
theorem kuramotoLine_deriv_eq (K : Fin n → Fin n → ℝ) (θ x : EuclideanSpace ℝ (Fin n)) :
    deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x))
      = fun t : ℝ => ∑ i : Fin n, ∑ j : Fin n,
          K i j * (x i - x j) * Real.sin ((θ i - θ j) + t * (x i - x j)) :=
  funext fun t => (kuramotoLine_hasDerivAt K θ x t).deriv

/-- Second `HasDerivAt` chain: the derivative of the first-derivative function. Value at
`t`: `∑_i ∑_j K_ij (x_i − x_j)² cos((θ_i − θ_j) + t(x_i − x_j))`. -/
theorem kuramotoLine_deriv2_hasDerivAt (K : Fin n → Fin n → ℝ)
    (θ x : EuclideanSpace ℝ (Fin n)) (t : ℝ) :
    HasDerivAt (fun t : ℝ => ∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * Real.sin ((θ i - θ j) + t * (x i - x j)))
      (∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) ^ 2 * Real.cos ((θ i - θ j) + t * (x i - x j))) t := by
  have hbuild : HasDerivAt
      (fun t : ℝ => ∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * Real.sin ((θ i - θ j) + t * (x i - x j)))
      (∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * (Real.cos ((θ i - θ j) + t * (x i - x j)) * (x i - x j))) t := by
    refine HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => ?_
    exact (((hasDerivAt_mul_const (x i - x j)).const_add (θ i - θ j)).sin).const_mul
      (K i j * (x i - x j))
  have hval : (∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * (Real.cos ((θ i - θ j) + t * (x i - x j)) * (x i - x j)))
      = ∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) ^ 2 * Real.cos ((θ i - θ j) + t * (x i - x j)) :=
    Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  exact hval ▸ hbuild

/-- **The second directional derivative of the Kuramoto energy IS the weighted Dirichlet
form**: `d²/dt²|₀ H(θ + t·x) = ∑_i ∑_j K_ij cos(θ_i − θ_j) (x_i − x_j)²`. This is the
grounded-Laplacian Hessian identity on the ACTUAL certified energy — with `x` supported on
the free set, the all-vertices double sum contains the free–free difference terms AND the
free–clamped grounding terms automatically. No matrix Hessian is assumed; the identity is
proved from two first-order `HasDerivAt` chains. -/
theorem kuramotoLine_secondDeriv (K : Fin n → Fin n → ℝ)
    (θ x : EuclideanSpace ℝ (Fin n)) :
    deriv (deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x))) 0
      = ∑ i : Fin n, ∑ j : Fin n, K i j * Real.cos (θ i - θ j) * (x i - x j) ^ 2 := by
  rw [kuramotoLine_deriv_eq K θ x, (kuramotoLine_deriv2_hasDerivAt K θ x 0).deriv]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [zero_mul, add_zero]
  ring

/-- Regrouping identity for the first derivative at `t = 0`: the double sum
`∑_i ∑_j K_ij (x_i − x_j) sin(θ_i − θ_j)` equals `∑_i x_i · (∇H)_i` with the physical
gradient field `(∇H)_i = ∑_j (K_ij + K_ji) sin(θ_i − θ_j)` (Kuramoto.lean's coordinate
field). Index swap + `sin` oddness. -/
theorem kuramotoLine_deriv_sum_regroup (K : Fin n → Fin n → ℝ)
    (θ x : EuclideanSpace ℝ (Fin n)) :
    (∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * Real.sin (θ i - θ j))
      = ∑ i : Fin n, x i * ∑ j : Fin n, (K i j + K j i) * Real.sin (θ i - θ j) := by
  have hswap : (∑ i : Fin n, ∑ j : Fin n, K i j * x j * Real.sin (θ i - θ j))
      = ∑ i : Fin n, ∑ j : Fin n, K j i * x i * Real.sin (θ j - θ i) := Finset.sum_comm
  have hflip : (∑ i : Fin n, ∑ j : Fin n, K j i * x i * Real.sin (θ j - θ i))
      = -∑ i : Fin n, ∑ j : Fin n, K j i * x i * Real.sin (θ i - θ j) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [show θ j - θ i = -(θ i - θ j) by ring, Real.sin_neg]
    ring
  calc ∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * Real.sin (θ i - θ j)
      = (∑ i : Fin n, ∑ j : Fin n, K i j * x i * Real.sin (θ i - θ j))
        - ∑ i : Fin n, ∑ j : Fin n, K i j * x j * Real.sin (θ i - θ j) := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
    _ = (∑ i : Fin n, ∑ j : Fin n, K i j * x i * Real.sin (θ i - θ j))
        + ∑ i : Fin n, ∑ j : Fin n, K j i * x i * Real.sin (θ i - θ j) := by
        rw [hswap, hflip]; ring
    _ = ∑ i : Fin n, x i * ∑ j : Fin n, (K i j + K j i) * Real.sin (θ i - θ j) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring

/-- **At a clamped critical point, every admissible line has zero slope.** If the physical
gradient `∑_j (K_ij + K_ji) sin(θ_i − θ_j)` vanishes at every FREE coordinate (clamped
criticality — nothing is required of the clamped coordinates, whose gradient is balanced by
the constraint) and the direction `x` is supported on the free set, then
`d/dt|₀ H(θ + t·x) = 0`. -/
theorem kuramotoLine_deriv_zero_of_critical (K : Fin n → Fin n → ℝ)
    (θ x : EuclideanSpace ℝ (Fin n)) (F : Finset (Fin n))
    (hcrit : ∀ i ∈ F, (∑ j : Fin n, (K i j + K j i) * Real.sin (θ i - θ j)) = 0)
    (hsupp : ∀ i, i ∉ F → x i = 0) :
    deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x)) 0 = 0 := by
  rw [(kuramotoLine_hasDerivAt K θ x 0).deriv]
  calc ∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * Real.sin ((θ i - θ j) + 0 * (x i - x j))
      = ∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * Real.sin (θ i - θ j) := by
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        rw [zero_mul, add_zero]
    _ = ∑ i : Fin n, x i * ∑ j : Fin n, (K i j + K j i) * Real.sin (θ i - θ j) :=
        kuramotoLine_deriv_sum_regroup K θ x
    _ = 0 := Finset.sum_eq_zero fun i _ => by
        by_cases hiF : i ∈ F
        · rw [hcrit i hiF, mul_zero]
        · rw [hsupp i hiF, zero_mul]

/-- **E1 kernel: the coherent clamped Hessian form is positive definite** (direction-wise).
If the effective weights `w_ij = K_ij cos(θ_i − θ_j)` are nonnegative on every F-incident
pair and every free vertex reaches some clamped vertex through positive-weight edges, then
along EVERY nonzero direction `x` supported on the free set,
`d²/dt²|₀ H(θ + t·x) > 0`. Since `x ↦ d²/dt²|₀ H(θ+t·x)` is exactly the quadratic form of
the clamped Hessian (`kuramotoLine_secondDeriv`), this IS positive definiteness of
`∇²_FF H(θ)`. The PLM tie: τ*-coherence gives `cos ≥ R₀(K_BKT) = 0.3032 > 0`, so on
positive couplings coherent bonds satisfy the weight hypothesis with margin. -/
theorem kuramoto_clamped_hessian_posdef (K : Fin n → Fin n → ℝ)
    (θ : EuclideanSpace ℝ (Fin n)) (F : Finset (Fin n)) (x : EuclideanSpace ℝ (Fin n))
    (hw : ∀ i j, i ≠ j → i ∈ F ∨ j ∈ F → 0 ≤ K i j * Real.cos (θ i - θ j))
    (hconn : ∀ i ∈ F, ∃ b, b ∉ F ∧
      Relation.ReflTransGen (fun a c => 0 < K a c * Real.cos (θ a - θ c)) i b)
    (hsupp : ∀ i, i ∉ F → x i = 0) (hx : x ≠ 0) :
    0 < deriv (deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x))) 0 := by
  rw [kuramotoLine_secondDeriv K θ x]
  have hx' : ∃ i, x i ≠ 0 := by
    by_contra hall
    simp only [not_exists, ne_eq, not_not] at hall
    exact hx (by ext i; simpa using hall i)
  exact clamped_dirichlet_posDef (fun i j => K i j * Real.cos (θ i - θ j)) F
    (fun i => x i) hw hsupp hconn hx'

/-- **E1 DISCHARGE CAPSTONE — coherent clamped critical points are strict second-order
minima along every admissible line.** At a clamped critical point `θ` of the certified
Kuramoto energy (free-coordinate gradient zero) whose effective weights
`w_ij = K_ij cos(θ_i − θ_j)` are nonnegative on F-incident pairs, with every free vertex
grounded through positive-weight edges: for EVERY nonzero free-supported direction `x`,

  `d/dt|₀ H(θ + t·x) = 0`   and   `0 < d²/dt²|₀ H(θ + t·x)` .

This is the direction-wise statement that θ is a nondegenerate (PD-Hessian) critical point
of the clamped problem — the checkable-condition form of hypothesis E1 (EP gap ledger
Gap 3). The multivariate packaging (PD Hessian ⇒ isolated strict local minimum) is standard
second-order sufficiency, carried at paper level in docs/E1_DISCHARGE_2026-07-04.md §5;
what is NOT claimed anywhere: that the dynamics reaches such a point. -/
theorem kuramoto_coherent_critical_strict (K : Fin n → Fin n → ℝ)
    (θ : EuclideanSpace ℝ (Fin n)) (F : Finset (Fin n)) (x : EuclideanSpace ℝ (Fin n))
    (hcrit : ∀ i ∈ F, (∑ j : Fin n, (K i j + K j i) * Real.sin (θ i - θ j)) = 0)
    (hw : ∀ i j, i ≠ j → i ∈ F ∨ j ∈ F → 0 ≤ K i j * Real.cos (θ i - θ j))
    (hconn : ∀ i ∈ F, ∃ b, b ∉ F ∧
      Relation.ReflTransGen (fun a c => 0 < K a c * Real.cos (θ a - θ c)) i b)
    (hsupp : ∀ i, i ∉ F → x i = 0) (hx : x ≠ 0) :
    deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x)) 0 = 0 ∧
      0 < deriv (deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x))) 0 :=
  ⟨kuramotoLine_deriv_zero_of_critical K θ x F hcrit hsupp,
    kuramoto_clamped_hessian_posdef K θ F x hw hconn hsupp hx⟩

/-! ### Node records (E1 discharge kernel; Rung 0) -/

/-- The abstract grounded-Laplacian positive-definiteness theorem. -/
def node_grounded_quadform_posDef : NodeMeta :=
  { decl := ``grounded_quadform_posDef, rung := 0, kind := .proven, root := .mathematics,
    title := "Grounded weighted-Laplacian quadratic form is positive definite: nonneg weights + every vertex reaches a positively grounded vertex through positive-weight edges (ReflTransGen reachability) ⇒ form > 0 for x ≠ 0",
    paper := "foundation/docs/E1_DISCHARGE_2026-07-04.md §3; EP gap ledger Gap 3 (EP_GAP_LEDGER_2026-07-03.md)" }

/-- The Hessian identity on the real energy: second directional derivative = weighted
Dirichlet form with w_ij = K_ij cos(θ_i − θ_j). -/
def node_kuramotoLine_secondDeriv : NodeMeta :=
  { decl := ``kuramotoLine_secondDeriv, rung := 0, kind := .proven, root := .rooted,
    title := "Second directional derivative of the certified Kuramoto energy = grounded Dirichlet form ∑ K_ij cos(θ_i−θ_j)(x_i−x_j)² (clamped-Hessian identity, proved by HasDerivAt chains — no matrix Hessian assumed)",
    paper := "foundation/docs/E1_DISCHARGE_2026-07-04.md §2; instantiates on Kuramoto.lean kuramotoEnergy" }

/-- The E1 capstone: coherent clamped critical points are strict second-order minima along
every admissible line (zero slope + strictly positive second derivative). -/
def node_kuramoto_coherent_critical_strict : NodeMeta :=
  { decl := ``kuramoto_coherent_critical_strict, rung := 0, kind := .proven, root := .rooted,
    title := "E1 discharge kernel: at a clamped critical point with coherent weights (w_ij = K_ij cos ≥ 0 on F-incident bonds, τ*-coherent ⇒ cos ≥ R₀(K_BKT)=0.3032 > 0) and grounded free components, every admissible line has zero slope and positive second derivative — the clamped Hessian is PD; E1 holds AT such points (reaching them stays open)",
    paper := "foundation/docs/E1_DISCHARGE_2026-07-04.md; EP_GAP_LEDGER_2026-07-03.md Gap 3; EP_KURAMOTO_2026-07-02.md §2.2 (E1), §3.2 (toy instance check min-eigs 0.416–0.667)" }

end Foundation.Rung0
