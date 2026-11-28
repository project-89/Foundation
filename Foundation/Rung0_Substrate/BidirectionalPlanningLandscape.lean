/-
Rung 0 (substrate) — SHARED-FRAME GAUGE ELIMINATION AND EXACT CONTINUOUS BIDIRECTIONAL
PLANNING ENERGY LANDSCAPE
(backing `d412_harness_free_projective_planning`: `HF1` shared-frame gauge elimination and
`HF3` continuous bidirectional resonance planning landscape).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib):
1. SHARED-FRAME GAUGE ELIMINATION FOR SQUARE ORTHOGONAL FRAMES (`d412` `HF1` LAW):
   * `twistedOp`: for a group/monoid representation `ρ : G →* Matrix (Fin n) (Fin n) ℝ` and square
     input/output frame matrices `P, Q : Matrix (Fin n) (Fin n) ℝ`, define the gauge-twisted
     operator `twistedOp ρ P Q g := Q * ρ g * Pᵀ`.
   * `twistedOp_one`: `twistedOp ρ P Q 1 = Q * Pᵀ`.
   * `twistedOp_mul_two`: exact 2-hop twist accumulation formula
     `twistedOp ρ P Q g₂ * twistedOp ρ P Q g₁ = Q * ρ g₂ * (Pᵀ * Q) * ρ g₁ * Pᵀ`.
   * `twistedOp_foldl_right_mul_Q` & `twistedOp_nonempty_foldl`: exact arbitrary-depth `List G`
     multi-hop twist accumulation formulas showing the cross-frame mismatch matrix `Pᵀ * Q` is
     inserted at every hop junction along `w : List G`.
   * `twistedOp_shared_frame_one`, `twistedOp_shared_frame_mul`, `twistedOp_shared_frame_foldl`,
     `twistedOp_shared_frame_foldl_left`, `twistedOp_shared_frame_vec_transport`: when input and
     output share the same square orthogonal frame (`P = Q`, `Pᵀ * P = 1`, hence `P * Pᵀ = 1`),
     `twistedOp ρ P P 1 = 1` automatically (no external `M(e)ᵀ` gauge correction needed),
     `twistedOp ρ P P` is a monoid homomorphism, and raw unnormalized composition `List.foldl`
     equals `P * ρ w.prod * Pᵀ` (right-multiplication) and `P * ρ w.reverse.prod * Pᵀ`
     (left-multiplication) for every word `w : List G`.
   * `twistedOp_untied_one_eq_one_iff`, `twistedOp_untied_one_ne_one`, and explicit 2×2 witness
     `untied_frame_rotation_witness`: for square orthogonal `P`, `twistedOp ρ P Q 1 = 1 ↔ Q = P`;
     whenever `P ≠ Q`, `twistedOp ρ P Q 1 ≠ 1` and `Pᵀ * Q ≠ 1`.
2. EXACT GLOBAL ENERGY-LANDSCAPE THEOREM FOR CONTINUOUS BIDIRECTIONAL PLANNING (`d412` `HF3` LAW):
   * `planEnergy`: exact continuous bidirectional planning energy over state trajectories
     `x : Fin (d + 1) → (Fin n → ℝ)`, simplex weights `α : Fin d → (Fin m → ℝ)`, orthogonal
     generator matrices `M : Fin m → Matrix (Fin n) (Fin n) ℝ`, target `y : Fin n → ℝ`, and
     goal coupling `lamGoal : ℝ`:
     `planEnergy x α M y lamGoal := -(∑ t : Fin d, dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc)) - lamGoal * dotProduct (x (Fin.last d)) y`.
     Note: `x 0` is unconstrained in `planEnergy`; start-to-goal planning is the clamped-start
     specialization `x 0 = s`, formalized explicitly in `clamped_start_global_min_iff_reachable`.
   * `planEnergy_gap_eq_sum_sq`: exact sum-of-squares decomposition of
     `planEnergy x α M y lamGoal - (-(d + lamGoal))` for unit trajectories, unit goal,
     sum-to-one weights, and orthogonal generators.
   * `bidirectional_plan_energy_lower_bound`: global lower bound
     `planEnergy x α M y lamGoal ≥ -((d : ℝ) + lamGoal)` for all unit trajectories, unit goals,
     simplex weights, orthogonal generators, and `lamGoal ≥ 0`.
   * `bidirectional_plan_global_min_iff`: for unit trajectories, unit goal, simplex weights,
     orthogonal generators, and `lamGoal > 0`, `planEnergy x α M y lamGoal = -(d + lamGoal)`
     if and only if:
     (1) every active generator `k` with `α t k > 0` at every hop `t` satisfies
         `M k *ᵥ x t.castSucc = x t.succ` (sharp action-latching, hence also
         `(blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ`), and
     (2) the endpoint equals the goal identically: `x (Fin.last d) = y`.
   * `bidirectional_plan_global_min_attained`: explicit non-vacuity witness showing any discrete
     generator sequence `a : Fin d → Fin m` and unit start `x₀` realizes the energy
     `-(d + lamGoal)` via one-hot simplex weights (which attains the global lower bound whenever
     `lamGoal ≥ 0`).
   * `clamped_start_global_min_iff_reachable`: with clamped unit start `x 0 = s`, unit goal `y`,
     orthogonal generators `M`, and `lamGoal > 0`, the global minimum `-(d + lamGoal)` is attained
     by some unit trajectory and simplex weights if and only if `y` is reachable from `s` in
     exactly `d` discrete generator hops (`∃ a : Fin d → Fin m, discreteRollout M a s (Fin.last d) = y`).
   * `goal_off_energy_indep_of_target` & `valid_path_strictly_beats_missed_goal`:
     - When `lamGoal = 0`, `planEnergy` is identically independent of `y`, and every valid
       unit-state forward walk achieves `-d`.
     - When `lamGoal > 0`, under unit states, unit goal, simplex weights, and orthogonal
       generators, any valid `d`-hop path reaching `y` strictly lowers `planEnergy` below any
       unit-state simplex-weighted trajectory ending at `x_d ≠ y` by at least
       `lamGoal * (1 - dotProduct x_d y) = (lamGoal / 2) * dotProduct (x_d - y) (x_d - y) > 0`.

SCOPE (honest; do not round up):
- Pure linear algebra, matrix representations, and real quadratic geometry over `ℝ`.
- Part 1 assumes square frames `P, Q : Matrix (Fin n) (Fin n) ℝ`, where `Pᵀ * P = 1 ↔ P * Pᵀ = 1`;
  rectangular `n × k` frames (`k < n`) produce a projector `P * Pᵀ ≠ 1` at `g = 1` even when
  shared (`P = Q`). The untied converse proves exact matrix inequality `Q * Pᵀ ≠ 1`, without
  norm lower bounds or sign-blind projective quotienting (where `Q = -P` introduces a `-1` sign
  factor per hop).
- Part 2 characterizes global energy minima and margins; it does not prove local-minimum avoidance,
  gradient-descent convergence rates, or empirical `d412` simulation trajectories.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.BidirectionalPlanningLandscape

open Foundation.Meta
open scoped Matrix BigOperators

/-! ## Part 1: Shared-Frame Gauge Elimination (`d412` `HF1` Law) -/

/-- Gauge-twisted representation operator `M_twist g := Q * ρ g * Pᵀ` with square input frame `P`
and square output frame `Q`. -/
def twistedOp {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    (P Q : Matrix (Fin n) (Fin n) ℝ) (g : G) : Matrix (Fin n) (Fin n) ℝ :=
  Q * ρ g * Pᵀ

/-- Inner twist-accumulated matrix product along a word `w : List G`, inserting the gauge-mismatch
matrix `C` between every pair of consecutive group elements. -/
def twistAccum {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    (C : Matrix (Fin n) (Fin n) ℝ) : List G → Matrix (Fin n) (Fin n) ℝ
  | [] => 1
  | [g] => ρ g
  | g :: h :: rest => ρ g * C * twistAccum ρ C (h :: rest)

/-- Evaluating the gauge-twisted operator at the monoid identity yields the cross-frame mismatch
matrix `Q * Pᵀ`. -/
theorem twistedOp_one {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    (P Q : Matrix (Fin n) (Fin n) ℝ) :
    twistedOp ρ P Q 1 = Q * Pᵀ := by
  simp [twistedOp]

/-- Exact 2-hop twist accumulation formula: composing two gauge-twisted operators inserts the
cross-frame mismatch `Pᵀ * Q` between `ρ g₂` and `ρ g₁`:
`M_twist g₂ * M_twist g₁ = Q * ρ g₂ * (Pᵀ * Q) * ρ g₁ * Pᵀ`. -/
theorem twistedOp_mul_two {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    (P Q : Matrix (Fin n) (Fin n) ℝ) (g₁ g₂ : G) :
    twistedOp ρ P Q g₂ * twistedOp ρ P Q g₁ =
      Q * ρ g₂ * (Pᵀ * Q) * ρ g₁ * Pᵀ := by
  simp only [twistedOp, Matrix.mul_assoc]

/-- Arbitrary-depth twist accumulation (right-multiplied by `Q`): for every word `w : List G`
(including empty) and arbitrary square frame matrices `P, Q`,
`(w.foldl (fun acc g => acc * M_twist g) 1) * Q = Q * w.foldl (fun acc g => acc * (ρ g * (Pᵀ * Q))) 1`. -/
theorem twistedOp_foldl_right_mul_Q {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    (P Q : Matrix (Fin n) (Fin n) ℝ) (w : List G) :
    w.foldl (fun acc g => acc * twistedOp ρ P Q g) 1 * Q =
      Q * w.foldl (fun acc g => acc * (ρ g * (Pᵀ * Q))) 1 := by
  have haux : ∀ (u : List G) (A B : Matrix (Fin n) (Fin n) ℝ),
      A * Q = Q * B →
      u.foldl (fun acc g => acc * twistedOp ρ P Q g) A * Q =
        Q * u.foldl (fun acc g => acc * (ρ g * (Pᵀ * Q))) B := by
    intro u
    induction u with
    | nil =>
      intro A B hAB
      simpa using hAB
    | cons g rest ih =>
      intro A B hAB
      simp only [List.foldl_cons]
      apply ih
      calc A * twistedOp ρ P Q g * Q
          = (A * Q) * (ρ g * (Pᵀ * Q)) := by simp only [twistedOp, Matrix.mul_assoc]
        _ = (Q * B) * (ρ g * (Pᵀ * Q)) := by rw [hAB]
        _ = Q * (B * (ρ g * (Pᵀ * Q))) := by simp only [Matrix.mul_assoc]
  exact haux w 1 1 (by simp)

/-- Arbitrary-depth multi-hop twist accumulation formula (`List G`): for every nonempty word
`g :: rest : List G`, raw unnormalized composition inserts `Pᵀ * Q` at every hop junction:
`(g :: rest).foldl (fun acc h => acc * M_twist h) 1 = Q * twistAccum ρ (Pᵀ * Q) (g :: rest) * Pᵀ`. -/
theorem twistedOp_nonempty_foldl {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    (P Q : Matrix (Fin n) (Fin n) ℝ) (g : G) (rest : List G) :
    (g :: rest).foldl (fun acc h => acc * twistedOp ρ P Q h) 1 =
      Q * twistAccum ρ (Pᵀ * Q) (g :: rest) * Pᵀ := by
  have haux : ∀ (u : List G) (A : Matrix (Fin n) (Fin n) ℝ),
      u.foldl (fun acc h => acc * twistedOp ρ P Q h) A =
        A * u.foldl (fun acc h => acc * twistedOp ρ P Q h) 1 := by
    intro u
    induction u with
    | nil => intro A; simp
    | cons x xs ih =>
      intro A
      simp only [List.foldl_cons, Matrix.one_mul]
      rw [ih (A * twistedOp ρ P Q x), ih (twistedOp ρ P Q x), Matrix.mul_assoc]
  induction rest generalizing g with
  | nil =>
    simp [twistAccum, twistedOp]
  | cons h tl ih =>
    simp only [List.foldl_cons, Matrix.one_mul]
    rw [haux tl (twistedOp ρ P Q g * twistedOp ρ P Q h)]
    have hstep : (h :: tl).foldl (fun acc x => acc * twistedOp ρ P Q x) 1 =
        twistedOp ρ P Q h * tl.foldl (fun acc x => acc * twistedOp ρ P Q x) 1 := by
      simp only [List.foldl_cons, Matrix.one_mul]
      exact haux tl (twistedOp ρ P Q h)
    calc twistedOp ρ P Q g * twistedOp ρ P Q h *
            tl.foldl (fun acc x => acc * twistedOp ρ P Q x) 1
        = twistedOp ρ P Q g * (h :: tl).foldl (fun acc x => acc * twistedOp ρ P Q x) 1 := by
          rw [hstep, Matrix.mul_assoc]
      _ = twistedOp ρ P Q g * (Q * twistAccum ρ (Pᵀ * Q) (h :: tl) * Pᵀ) := by
          rw [ih h]
      _ = Q * (ρ g * (Pᵀ * Q) * twistAccum ρ (Pᵀ * Q) (h :: tl)) * Pᵀ := by
          simp only [twistedOp, Matrix.mul_assoc]
      _ = Q * twistAccum ρ (Pᵀ * Q) (g :: h :: tl) * Pᵀ := rfl

/-- When the input and output share a square orthogonal frame (`P = Q`, `Pᵀ * P = 1`), the
identity operator equals the exact identity matrix `twistedOp ρ P P 1 = 1` automatically
(requiring no external `M(e)ᵀ` gauge correction). -/
theorem twistedOp_shared_frame_one {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1) :
    twistedOp ρ P P 1 = 1 := by
  rw [twistedOp_one]
  exact mul_eq_one_comm.mp hP

/-- When the input and output share a square orthogonal frame (`P = Q`, `Pᵀ * P = 1`),
`twistedOp ρ P P` composes multiplicatively with zero residual twist. -/
theorem twistedOp_shared_frame_mul {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1) (g₁ g₂ : G) :
    twistedOp ρ P P g₁ * twistedOp ρ P P g₂ = twistedOp ρ P P (g₁ * g₂) := by
  calc twistedOp ρ P P g₁ * twistedOp ρ P P g₂
      = P * ρ g₁ * (Pᵀ * P) * ρ g₂ * Pᵀ := twistedOp_mul_two ρ P P g₂ g₁
    _ = P * (ρ g₁ * ρ g₂) * Pᵀ := by rw [hP, Matrix.mul_one]; simp only [Matrix.mul_assoc]
    _ = twistedOp ρ P P (g₁ * g₂) := by rw [← map_mul]; unfold twistedOp; rfl

/-- Shared-frame gauge elimination (`d412` `HF1` — right-multiplication `foldl`): when `P = Q` is
square orthogonal (`Pᵀ * P = 1`), raw unnormalized composition `List.foldl` equals
`P * ρ w.prod * Pᵀ` for every word `w : List G` (including empty). -/
theorem twistedOp_shared_frame_foldl {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1) (w : List G) :
    w.foldl (fun acc g => acc * twistedOp ρ P P g) 1 = P * ρ w.prod * Pᵀ := by
  have hP' : P * Pᵀ = 1 := mul_eq_one_comm.mp hP
  have haux : ∀ (u : List G) (g₀ : G),
      u.foldl (fun acc g => acc * twistedOp ρ P P g) (twistedOp ρ P P g₀) =
        twistedOp ρ P P (g₀ * u.prod) := by
    intro u
    induction u with
    | nil => intro g₀; simp
    | cons g rest ih =>
      intro g₀
      simp only [List.foldl_cons, List.prod_cons, twistedOp_shared_frame_mul ρ hP, ih, mul_assoc]
  have h1 : twistedOp ρ P P 1 = 1 := twistedOp_shared_frame_one ρ hP
  simpa [h1, twistedOp, hP'] using haux w 1

/-- Shared-frame gauge elimination (sequential left-application `foldl`): when `P = Q` is square
orthogonal (`Pᵀ * P = 1`), sequential left-composition
`w.foldl (fun acc g => twistedOp ρ P P g * acc) 1` equals `P * ρ w.reverse.prod * Pᵀ` for every
word `w : List G`. -/
theorem twistedOp_shared_frame_foldl_left {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1) (w : List G) :
    w.foldl (fun acc g => twistedOp ρ P P g * acc) 1 = P * ρ w.reverse.prod * Pᵀ := by
  have haux : ∀ (u : List G) (g₀ : G),
      u.foldl (fun acc g => twistedOp ρ P P g * acc) (twistedOp ρ P P g₀) =
        twistedOp ρ P P (u.reverse.prod * g₀) := by
    intro u
    induction u with
    | nil => intro g₀; simp
    | cons g rest ih =>
      intro g₀
      simp only [List.foldl_cons, twistedOp_shared_frame_mul ρ hP, ih, List.reverse_cons,
        List.prod_append, List.prod_cons, List.prod_nil, mul_one, mul_assoc]
  have hP' : P * Pᵀ = 1 := mul_eq_one_comm.mp hP
  have h1 : twistedOp ρ P P 1 = 1 := twistedOp_shared_frame_one ρ hP
  simpa [h1, twistedOp, hP'] using haux w 1

/-- Shared-frame multi-hop vector transport: under a shared square orthogonal frame `P`, applying
`twistedOp ρ P P g` sequentially to any vector `v : Fin n → ℝ` along `w : List G` equals
`(P * ρ w.reverse.prod * Pᵀ) *ᵥ v`. -/
theorem twistedOp_shared_frame_vec_transport {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1)
    (v : Fin n → ℝ) (w : List G) :
    w.foldl (fun acc g => twistedOp ρ P P g *ᵥ acc) v =
      (P * ρ w.reverse.prod * Pᵀ) *ᵥ v := by
  have haux : ∀ (u : List G) (x : Fin n → ℝ),
      u.foldl (fun acc g => twistedOp ρ P P g *ᵥ acc) x =
        twistedOp ρ P P u.reverse.prod *ᵥ x := by
    intro u
    induction u with
    | nil =>
      intro x
      simp [twistedOp_shared_frame_one ρ hP]
    | cons g rest ih =>
      intro x
      simp only [List.foldl_cons, ih, Matrix.mulVec_mulVec, twistedOp_shared_frame_mul ρ hP,
        List.reverse_cons, List.prod_append, List.prod_cons, List.prod_nil, mul_one]
  exact haux w v

/-- Exact shared-frame necessity: for a square orthogonal input frame `P` (`Pᵀ * P = 1`), the
gauge-twisted identity operator equals `1` if and only if the output frame matches the input frame
(`Q = P`). -/
theorem twistedOp_untied_one_eq_one_iff {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P Q : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1) :
    twistedOp ρ P Q 1 = 1 ↔ Q = P := by
  constructor
  · intro h
    rw [twistedOp_one] at h
    calc Q = Q * (Pᵀ * P) := by rw [hP, Matrix.mul_one]
      _ = (Q * Pᵀ) * P := by rw [Matrix.mul_assoc]
      _ = P := by rw [h, Matrix.one_mul]
  · intro hQP
    subst hQP
    exact twistedOp_shared_frame_one ρ hP

/-- Converse gauge-failure theorem for untied square frames: whenever `Pᵀ * P = 1` and `P ≠ Q`,
both the identity operator `twistedOp ρ P Q 1 = Q * Pᵀ ≠ 1` and the hop-junction mismatch
`Pᵀ * Q ≠ 1` fail to equal the identity matrix. -/
theorem twistedOp_untied_one_ne_one {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ)
    {P Q : Matrix (Fin n) (Fin n) ℝ} (hP : Pᵀ * P = 1) (hne : P ≠ Q) :
    twistedOp ρ P Q 1 ≠ 1 ∧ Pᵀ * Q ≠ 1 := by
  refine ⟨?_, ?_⟩
  · intro h
    exact hne ((twistedOp_untied_one_eq_one_iff ρ hP).mp h).symm
  · intro h
    apply hne
    have hP' : P * Pᵀ = 1 := mul_eq_one_comm.mp hP
    calc P = P * (Pᵀ * Q) := by rw [h, Matrix.mul_one]
      _ = (P * Pᵀ) * Q := by rw [Matrix.mul_assoc]
      _ = Q := by rw [hP', Matrix.one_mul]

/-- Explicit 2×2 orthogonal untied-frame witness (`P = I`, `Q = 90°` rotation): `Pᵀ * P = 1` and
`Qᵀ * Q = 1`, yet evaluated at `g = 1` for any monoid homomorphism `ρ`, `twistedOp ρ P Q 1 ≠ 1`
and 2-hop composition accumulates a `180°` sign flip `twistedOp ρ P Q 1 * twistedOp ρ P Q 1 = -1`. -/
theorem untied_frame_rotation_witness {G : Type*} [Monoid G]
    (ρ : G →* Matrix (Fin 2) (Fin 2) ℝ) :
    let P : Matrix (Fin 2) (Fin 2) ℝ := 1
    let Q : Matrix (Fin 2) (Fin 2) ℝ := !![0, -1; 1, 0]
    Pᵀ * P = 1 ∧ Qᵀ * Q = 1 ∧ twistedOp ρ P Q 1 ≠ 1 ∧
      twistedOp ρ P Q 1 * twistedOp ρ P Q 1 = -1 := by
  dsimp only
  have hP : (1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * 1 = 1 := by simp
  have hQ : (!![0, -1; 1, 0] : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * !![0, -1; 1, 0] = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two]
  have hne : (1 : Matrix (Fin 2) (Fin 2) ℝ) ≠ !![0, -1; 1, 0] := by
    intro h
    have h00 := congrFun (congrFun h 0) 0
    norm_num at h00
  have htw_ne := (twistedOp_untied_one_ne_one ρ hP hne).1
  have hsq : twistedOp ρ 1 !![0, -1; 1, 0] 1 * twistedOp ρ 1 !![0, -1; 1, 0] 1 = -1 := by
    rw [twistedOp_one]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two]
  exact ⟨hP, hQ, htw_ne, hsq⟩

/-! ## Part 2: Exact Global Energy-Landscape Theorem for Continuous Bidirectional Planning (`d412` `HF3`) -/

/-- A weight vector `w : Fin m → ℝ` lies on the probability simplex (`w k ≥ 0`, `∑ k, w k = 1`). -/
def IsSimplex {m : ℕ} (w : Fin m → ℝ) : Prop :=
  (∀ k : Fin m, 0 ≤ w k) ∧ ∑ k : Fin m, w k = 1

/-- Unit-norm vector predicate `dotProduct v v = 1` in `ℝⁿ`. -/
def IsUnitVec {n : ℕ} (v : Fin n → ℝ) : Prop :=
  dotProduct v v = 1

/-- Orthogonal matrix predicate `Aᵀ * A = 1` in `M_n(ℝ)`. -/
def IsOrthogonal {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) : Prop :=
  Aᵀ * A = 1

/-- Simplex-blended generator operator `∑ k, α k • M k`. -/
def blendedOp {n m : ℕ} (α : Fin m → ℝ)
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  ∑ k : Fin m, α k • M k

/-- Continuous bidirectional resonance planning energy (`d412` `HF3`):
`E_plan x α M y λ_goal := -(∑ t : Fin d, ⟨x_{t+1}, (∑_k α_{t,k} M_k) x_t⟩) - λ_goal ⟨x_d, y⟩`. -/
def planEnergy {d n m : ℕ}
    (x : Fin (d + 1) → (Fin n → ℝ))
    (α : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y : Fin n → ℝ) (lamGoal : ℝ) : ℝ :=
  -(∑ t : Fin d, dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc)) -
    lamGoal * dotProduct (x (Fin.last d)) y

lemma dotProduct_self_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ dotProduct v v := by
  unfold dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

lemma dotProduct_self_eq_zero_iff {n : ℕ} (v : Fin n → ℝ) :
    dotProduct v v = 0 ↔ v = 0 := by
  constructor
  · intro h
    unfold dotProduct at h
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_self_nonneg (v i))).mp h
    ext i
    exact mul_self_eq_zero.mp (hall i (Finset.mem_univ i))
  · intro h
    subst h
    simp [dotProduct]

lemma dotProduct_sub_self {n : ℕ} (u v : Fin n → ℝ) :
    dotProduct (u - v) (u - v) = dotProduct u u - 2 * dotProduct u v + dotProduct v v := by
  simp only [dotProduct, Pi.sub_apply]
  have h1 : ∑ i : Fin n, (u i - v i) * (u i - v i) =
      ∑ i : Fin n, (u i * u i - 2 * (u i * v i) + v i * v i) := by
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]

lemma one_sub_dotProduct_eq_half_sq {n : ℕ} {u v : Fin n → ℝ}
    (hu : IsUnitVec u) (hv : IsUnitVec v) :
    1 - dotProduct u v = (1 / 2 : ℝ) * dotProduct (u - v) (u - v) := by
  have h := dotProduct_sub_self u v
  rw [hu, hv] at h
  linarith

lemma dotProduct_le_one_of_unit {n : ℕ} {u v : Fin n → ℝ}
    (hu : IsUnitVec u) (hv : IsUnitVec v) :
    dotProduct u v ≤ 1 := by
  have h := one_sub_dotProduct_eq_half_sq hu hv
  have hnn : 0 ≤ dotProduct (u - v) (u - v) := dotProduct_self_nonneg (u - v)
  linarith

lemma dotProduct_eq_one_iff_eq_of_unit {n : ℕ} {u v : Fin n → ℝ}
    (hu : IsUnitVec u) (hv : IsUnitVec v) :
    dotProduct u v = 1 ↔ u = v := by
  have h := one_sub_dotProduct_eq_half_sq hu hv
  constructor
  · intro h1
    have h0 : dotProduct (u - v) (u - v) = 0 := by linarith
    exact sub_eq_zero.mp ((dotProduct_self_eq_zero_iff (u - v)).mp h0)
  · intro huv
    subst huv
    exact hu

lemma orth_preserves_dotProduct {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ}
    (hA : IsOrthogonal A) (u v : Fin n → ℝ) :
    dotProduct (A *ᵥ u) (A *ᵥ v) = dotProduct u v := by
  calc dotProduct (A *ᵥ u) (A *ᵥ v)
      = (A *ᵥ u) ᵥ* A ⬝ᵥ v := Matrix.dotProduct_mulVec (A *ᵥ u) A v
    _ = (Aᵀ *ᵥ (A *ᵥ u)) ⬝ᵥ v := by rw [Matrix.mulVec_transpose]
    _ = ((Aᵀ * A) *ᵥ u) ⬝ᵥ v := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct u v := by rw [hA, Matrix.one_mulVec]

lemma orth_preserves_unit {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ}
    (hA : IsOrthogonal A) {u : Fin n → ℝ} (hu : IsUnitVec u) :
    IsUnitVec (A *ᵥ u) := by
  unfold IsUnitVec at hu ⊢
  rw [orth_preserves_dotProduct hA u u, hu]

lemma blendedOp_mulVec {n m : ℕ} (α : Fin m → ℝ)
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) :
    (blendedOp α M) *ᵥ v = ∑ k : Fin m, α k • (M k *ᵥ v) := by
  ext i
  simp only [blendedOp, Matrix.mulVec, dotProduct, Matrix.sum_apply, Matrix.smul_apply,
    smul_eq_mul, Finset.sum_apply, Pi.smul_apply, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun j _ => by ring

lemma dotProduct_blendedOp_mulVec {n m : ℕ} (u v : Fin n → ℝ) (α : Fin m → ℝ)
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) :
    dotProduct u ((blendedOp α M) *ᵥ v) = ∑ k : Fin m, α k * dotProduct u (M k *ᵥ v) := by
  rw [blendedOp_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [dotProduct_smul, smul_eq_mul]

/-- Exact energy-gap sum-of-squares decomposition: for any unit state trajectory `x`, unit goal
`y`, simplex weights `α`, and orthogonal generators `M`, the excess planning energy above
`-((d : ℝ) + lamGoal)` equals
`(1/2) ∑_t ∑_k α_{t,k} ‖x_{t+1} - M_k x_t‖² + (λ_goal / 2) ‖x_d - y‖²`. -/
theorem planEnergy_gap_eq_sum_sq {d n m : ℕ}
    (x : Fin (d + 1) → (Fin n → ℝ))
    (α : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y : Fin n → ℝ) (lamGoal : ℝ)
    (hx : ∀ t : Fin (d + 1), IsUnitVec (x t))
    (hy : IsUnitVec y)
    (hα : ∀ t : Fin d, IsSimplex (α t))
    (hM : ∀ k : Fin m, IsOrthogonal (M k)) :
    planEnergy x α M y lamGoal - (-((d : ℝ) + lamGoal)) =
      (1 / 2 : ℝ) * ∑ t : Fin d, ∑ k : Fin m,
        α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) +
      (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) := by
  have hd : (d : ℝ) = ∑ _t : Fin d, (1 : ℝ) := by simp
  have hgoal : lamGoal * (1 - dotProduct (x (Fin.last d)) y) =
      (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) := by
    rw [one_sub_dotProduct_eq_half_sq (hx (Fin.last d)) hy]
    ring
  have hhop : ∀ t : Fin d,
      1 - dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc) =
        (1 / 2 : ℝ) * ∑ k : Fin m,
          α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) := by
    intro t
    calc 1 - dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc)
        = (∑ k : Fin m, α t k) - ∑ k : Fin m, α t k * dotProduct (x t.succ) (M k *ᵥ x t.castSucc) := by
          rw [(hα t).2, dotProduct_blendedOp_mulVec]
      _ = ∑ k : Fin m, (α t k - α t k * dotProduct (x t.succ) (M k *ᵥ x t.castSucc)) := by
          rw [← Finset.sum_sub_distrib]
      _ = ∑ k : Fin m, (1 / 2 : ℝ) *
            (α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc)) := by
          refine Finset.sum_congr rfl fun k _ => ?_
          have hMk : IsUnitVec (M k *ᵥ x t.castSucc) := orth_preserves_unit (hM k) (hx t.castSucc)
          have hsq := one_sub_dotProduct_eq_half_sq (hx t.succ) hMk
          calc α t k - α t k * dotProduct (x t.succ) (M k *ᵥ x t.castSucc)
              = α t k * (1 - dotProduct (x t.succ) (M k *ᵥ x t.castSucc)) := by ring
            _ = α t k * ((1 / 2 : ℝ) *
                  dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc)) := by
                rw [hsq]
            _ = (1 / 2 : ℝ) *
                  (α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc)) := by
                ring
      _ = (1 / 2 : ℝ) * ∑ k : Fin m,
            α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) := by
          rw [Finset.mul_sum]
  unfold planEnergy
  have hsum : (d : ℝ) - ∑ t : Fin d, dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc) =
      (1 / 2 : ℝ) * ∑ t : Fin d, ∑ k : Fin m,
        α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) := by
    rw [hd, ← Finset.sum_sub_distrib, Finset.mul_sum]
    exact Finset.sum_congr rfl fun t _ => hhop t
  linarith

/-- Global planning energy lower bound (`d412` `HF3`): for all unit state trajectories `x`, unit
goals `y`, simplex weights `α`, orthogonal generators `M`, and `lamGoal ≥ 0`,
`planEnergy x α M y lamGoal ≥ -((d : ℝ) + lamGoal)`. -/
theorem bidirectional_plan_energy_lower_bound {d n m : ℕ}
    (x : Fin (d + 1) → (Fin n → ℝ))
    (α : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y : Fin n → ℝ) {lamGoal : ℝ} (hlam : 0 ≤ lamGoal)
    (hx : ∀ t : Fin (d + 1), IsUnitVec (x t))
    (hy : IsUnitVec y)
    (hα : ∀ t : Fin d, IsSimplex (α t))
    (hM : ∀ k : Fin m, IsOrthogonal (M k)) :
    -((d : ℝ) + lamGoal) ≤ planEnergy x α M y lamGoal := by
  have hgap := planEnergy_gap_eq_sum_sq x α M y lamGoal hx hy hα hM
  have hhop_nn : 0 ≤ ∑ t : Fin d, ∑ k : Fin m,
      α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) := by
    refine Finset.sum_nonneg fun t _ => Finset.sum_nonneg fun k _ => ?_
    exact mul_nonneg ((hα t).1 k) (dotProduct_self_nonneg _)
  have hgoal_nn : 0 ≤ (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) := by
    exact mul_nonneg (by linarith) (dotProduct_self_nonneg _)
  linarith

/-- Sharp global-minimum and action-latching characterization (`d412` `HF3`): for unit trajectories
`x`, unit goal `y`, simplex weights `α`, orthogonal generators `M`, and `lamGoal > 0`, the
planning energy attains `-((d : ℝ) + lamGoal)` if and only if:
1. At every hop `t`, every generator `k` with positive weight `α t k > 0` maps `x t.castSucc`
   identically onto `x t.succ` (`M k *ᵥ x t.castSucc = x t.succ`) — and hence the blended operator
   also satisfies `(blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ`; and
2. The endpoint hits the target goal identically: `x (Fin.last d) = y`. -/
theorem bidirectional_plan_global_min_iff {d n m : ℕ}
    (x : Fin (d + 1) → (Fin n → ℝ))
    (α : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y : Fin n → ℝ) {lamGoal : ℝ} (hlam : 0 < lamGoal)
    (hx : ∀ t : Fin (d + 1), IsUnitVec (x t))
    (hy : IsUnitVec y)
    (hα : ∀ t : Fin d, IsSimplex (α t))
    (hM : ∀ k : Fin m, IsOrthogonal (M k)) :
    planEnergy x α M y lamGoal = -((d : ℝ) + lamGoal) ↔
      (∀ t : Fin d, (blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ) ∧
      (∀ t : Fin d, ∀ k : Fin m, 0 < α t k → M k *ᵥ x t.castSucc = x t.succ) ∧
      x (Fin.last d) = y := by
  have hgap := planEnergy_gap_eq_sum_sq x α M y lamGoal hx hy hα hM
  have hterm_nn : ∀ (t : Fin d) (k : Fin m),
      0 ≤ α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) :=
    fun t k => mul_nonneg ((hα t).1 k) (dotProduct_self_nonneg _)
  have hhop_nn : 0 ≤ ∑ t : Fin d, ∑ k : Fin m,
      α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) :=
    Finset.sum_nonneg fun t _ => Finset.sum_nonneg fun k _ => hterm_nn t k
  have hgoal_nn : 0 ≤ (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) :=
    mul_nonneg (by linarith) (dotProduct_self_nonneg _)
  constructor
  · intro hmin
    have hzero : (1 / 2 : ℝ) * ∑ t : Fin d, ∑ k : Fin m,
          α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) +
        (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) = 0 := by
      linarith
    have hhop0 : ∑ t : Fin d, ∑ k : Fin m,
        α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) = 0 := by
      linarith
    have hgoal0 : (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) = 0 := by
      linarith
    have hxy : x (Fin.last d) = y := by
      have hdot0 : dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) = 0 := by
        have hpos : (lamGoal / 2 : ℝ) ≠ 0 := by linarith
        exact (mul_eq_zero.mp hgoal0).resolve_left hpos
      exact sub_eq_zero.mp ((dotProduct_self_eq_zero_iff _).mp hdot0)
    have hlatch : ∀ t : Fin d, ∀ k : Fin m, 0 < α t k → M k *ᵥ x t.castSucc = x t.succ := by
      intro t k hpos
      have ht0 := (Finset.sum_eq_zero_iff_of_nonneg
        (fun s _ => Finset.sum_nonneg fun j _ => hterm_nn s j)).mp hhop0 t (Finset.mem_univ t)
      have hk0 := (Finset.sum_eq_zero_iff_of_nonneg
        (fun j _ => hterm_nn t j)).mp ht0 k (Finset.mem_univ k)
      have hdot0 : dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) = 0 :=
        (mul_eq_zero.mp hk0).resolve_left (ne_of_gt hpos)
      exact (sub_eq_zero.mp ((dotProduct_self_eq_zero_iff _).mp hdot0)).symm
    have hblend : ∀ t : Fin d, (blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ := by
      intro t
      rw [blendedOp_mulVec]
      have hcongr : ∑ k : Fin m, α t k • (M k *ᵥ x t.castSucc) =
          ∑ k : Fin m, α t k • x t.succ := by
        refine Finset.sum_congr rfl fun k _ => ?_
        rcases eq_or_lt_of_le ((hα t).1 k) with h0 | hpos
        · simp [← h0]
        · rw [hlatch t k hpos]
      rw [hcongr, ← Finset.sum_smul, (hα t).2, one_smul]
    exact ⟨hblend, hlatch, hxy⟩
  · rintro ⟨_, hlatch, hxy⟩
    have hhop0 : ∑ t : Fin d, ∑ k : Fin m,
        α t k * dotProduct (x t.succ - M k *ᵥ x t.castSucc) (x t.succ - M k *ᵥ x t.castSucc) = 0 := by
      refine Finset.sum_eq_zero fun t _ => Finset.sum_eq_zero fun k _ => ?_
      rcases eq_or_lt_of_le ((hα t).1 k) with h0 | hpos
      · simp [← h0]
      · rw [hlatch t k hpos, sub_self, dotProduct_zero, mul_zero]
    have hgoal0 : dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) = 0 := by
      rw [hxy, sub_self, dotProduct_zero]
    rw [hhop0, hgoal0] at hgap
    linarith

/-- One-way implication showing that for unit states, simplex weights, and orthogonal generators,
exact blended hop agreement `(blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ` forces every
positively weighted generator `α t k > 0` to satisfy `M k *ᵥ x t.castSucc = x t.succ`. -/
theorem blended_exact_forces_support_latch {d n m : ℕ}
    (x : Fin (d + 1) → (Fin n → ℝ))
    (α : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (hx : ∀ t : Fin (d + 1), IsUnitVec (x t))
    (hα : ∀ t : Fin d, IsSimplex (α t))
    (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (hblend : ∀ t : Fin d, (blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ) :
    ∀ t : Fin d, ∀ k : Fin m, 0 < α t k → M k *ᵥ x t.castSucc = x t.succ := by
  have hy : IsUnitVec (x (Fin.last d)) := hx (Fin.last d)
  have hE : planEnergy x α M (x (Fin.last d)) 1 = -((d : ℝ) + 1) := by
    unfold planEnergy
    have h1 : ∀ t : Fin d,
        dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc) = 1 := by
      intro t
      rw [hblend t, hx t.succ]
    have hlast : dotProduct (x (Fin.last d)) (x (Fin.last d)) = 1 := hy
    simp [h1, hlast]
    ring
  exact ((bidirectional_plan_global_min_iff x α M (x (Fin.last d)) zero_lt_one hx hy hα hM).mp hE).2.1

/-- Explicit forward rollout of a state `x₀` along a discrete generator sequence
`a : Fin d → Fin m`. -/
def discreteRollout {d n m : ℕ}
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (a : Fin d → Fin m) (x₀ : Fin n → ℝ) : Fin (d + 1) → (Fin n → ℝ) :=
  fun i => Fin.induction x₀ (fun t acc => M (a t) *ᵥ acc) i

/-- Non-vacuity attainment witness: for any discrete generator sequence `a : Fin d → Fin m`,
orthogonal generators `M`, unit start `x₀`, and `lamGoal ≥ 0`, the rollout trajectory paired with
one-hot simplex weights attains the global energy lower bound `-((d : ℝ) + lamGoal)` for target
`y := discreteRollout M a x₀ (Fin.last d)`. -/
theorem bidirectional_plan_global_min_attained {d n m : ℕ}
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (a : Fin d → Fin m) (x₀ : Fin n → ℝ) (hx₀ : IsUnitVec x₀)
    {lamGoal : ℝ} (_hlam : 0 ≤ lamGoal) :
    let x := discreteRollout M a x₀
    let α : Fin d → (Fin m → ℝ) := fun t => Pi.single (a t) 1
    (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
    (∀ t : Fin d, IsSimplex (α t)) ∧
    planEnergy x α M (x (Fin.last d)) lamGoal = -((d : ℝ) + lamGoal) := by
  dsimp only
  have hx : ∀ t : Fin (d + 1), IsUnitVec (discreteRollout M a x₀ t) := by
    intro t
    refine Fin.induction hx₀ (fun s ih => ?_) t
    simpa [discreteRollout] using orth_preserves_unit (hM (a s)) ih
  have hα : ∀ t : Fin d, IsSimplex (Pi.single (a t) (1 : ℝ)) := by
    intro t
    refine ⟨fun k => ?_, by simp⟩
    by_cases hk : k = a t
    · simp [hk]
    · simp [Pi.single_eq_of_ne hk]
  have hstep : ∀ t : Fin d,
      discreteRollout M a x₀ t.succ = M (a t) *ᵥ discreteRollout M a x₀ t.castSucc := by
    intro t
    simp [discreteRollout]
  have hE : planEnergy (discreteRollout M a x₀) (fun t => Pi.single (a t) 1) M
      (discreteRollout M a x₀ (Fin.last d)) lamGoal = -((d : ℝ) + lamGoal) := by
    unfold planEnergy
    have hhop : ∀ t : Fin d,
        dotProduct (discreteRollout M a x₀ t.succ)
          ((blendedOp (Pi.single (a t) (1 : ℝ)) M) *ᵥ discreteRollout M a x₀ t.castSucc) = 1 := by
      intro t
      rw [dotProduct_blendedOp_mulVec]
      have hsingle : ∑ k : Fin m,
          (Pi.single (a t) (1 : ℝ) : Fin m → ℝ) k *
            dotProduct (discreteRollout M a x₀ t.succ) (M k *ᵥ discreteRollout M a x₀ t.castSucc) =
          dotProduct (discreteRollout M a x₀ t.succ) (M (a t) *ᵥ discreteRollout M a x₀ t.castSucc) := by
        rw [Finset.sum_eq_single (a t)]
        · simp
        · intro k _ hne
          simp [Pi.single_eq_of_ne hne]
        · intro hmem
          exact absurd (Finset.mem_univ (a t)) hmem
      rw [hsingle, ← hstep t, hx t.succ]
    have hlast : dotProduct (discreteRollout M a x₀ (Fin.last d))
        (discreteRollout M a x₀ (Fin.last d)) = 1 := hx (Fin.last d)
    simp [hhop, hlast]
    ring
  exact ⟨hx, hα, hE⟩

/-- Clamped-start planning reachability characterization: for orthogonal generators `M`, unit
start `s`, unit goal `y`, and `lamGoal > 0`, the continuous bidirectional planning energy attains
its global minimum `-((d : ℝ) + lamGoal)` on a unit trajectory clamped at `x 0 = s` with simplex
weights if and only if `y` is reachable from `s` in exactly `d` discrete generator hops. -/
theorem clamped_start_global_min_iff_reachable {d n m : ℕ}
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (s y : Fin n → ℝ) (hs : IsUnitVec s) (hy : IsUnitVec y)
    {lamGoal : ℝ} (hlam : 0 < lamGoal) :
    (∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      x 0 = s ∧
      (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
      (∀ t : Fin d, IsSimplex (α t)) ∧
      planEnergy x α M y lamGoal = -((d : ℝ) + lamGoal)) ↔
    (∃ a : Fin d → Fin m, discreteRollout M a s (Fin.last d) = y) := by
  constructor
  · rintro ⟨x, α, hx0, hx, hα, hmin⟩
    have hlatch := ((bidirectional_plan_global_min_iff x α M y hlam hx hy hα hM).mp hmin).2.1
    have hreach := ((bidirectional_plan_global_min_iff x α M y hlam hx hy hα hM).mp hmin).2.2
    have hexPos : ∀ t : Fin d, ∃ k : Fin m, 0 < α t k := by
      intro t
      by_contra hnone
      have hall0 : ∀ k : Fin m, α t k = 0 := fun k =>
        le_antisymm (not_lt.mp fun hpos => hnone ⟨k, hpos⟩) ((hα t).1 k)
      have hsum0 : ∑ k : Fin m, α t k = 0 := Finset.sum_eq_zero fun k _ => hall0 k
      linarith [(hα t).2]
    choose a ha using hexPos
    refine ⟨a, ?_⟩
    have htraj : ∀ i : Fin (d + 1), discreteRollout M a s i = x i := by
      intro i
      refine Fin.induction ?_ (fun t ih => ?_) i
      · simp [discreteRollout, hx0]
      · simp only [discreteRollout, Fin.induction_succ] at ih ⊢
        rw [ih]
        exact hlatch t (a t) (ha t)
    rw [htraj (Fin.last d), hreach]
  · rintro ⟨a, ha⟩
    obtain ⟨hx, hα, hE⟩ :=
      bidirectional_plan_global_min_attained M hM a s hs (le_of_lt hlam)
    refine ⟨discreteRollout M a s, fun t => Pi.single (a t) 1, ?_, hx, hα, ?_⟩
    · simp [discreteRollout]
    · rwa [ha] at hE

/-- Goal-off blindness (`lamGoal = 0`): when goal coupling is turned off, `planEnergy` is
identically independent of the target vector `y`, and every valid unit-state forward walk
achieves `-d` regardless of `y`. -/
theorem goal_off_energy_indep_of_target {d n m : ℕ}
    (x : Fin (d + 1) → (Fin n → ℝ))
    (α : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y₁ y₂ : Fin n → ℝ) :
    planEnergy x α M y₁ 0 = planEnergy x α M y₂ 0 ∧
    ((∀ t : Fin (d + 1), IsUnitVec (x t)) →
     (∀ t : Fin d, (blendedOp (α t) M) *ᵥ x t.castSucc = x t.succ) →
     planEnergy x α M y₁ 0 = -(d : ℝ)) := by
  refine ⟨by simp [planEnergy], ?_⟩
  intro hx hvalid
  unfold planEnergy
  have h1 : ∀ t : Fin d, dotProduct (x t.succ) ((blendedOp (α t) M) *ᵥ x t.castSucc) = 1 := by
    intro t
    rw [hvalid t, hx t.succ]
  simp [h1]

/-- Goal-coupling margin theorem (`lamGoal > 0`): under unit states, unit goal `y`, simplex
weights, and orthogonal generators `M`, any valid `d`-hop trajectory `(x_valid, α_valid)` reaching
`y` strictly lowers `planEnergy` below any unit-state, simplex-weighted trajectory
`(x_miss, α_miss)` ending at `x_miss (Fin.last d) ≠ y`, by at least
`lamGoal * (1 - ⟨x_miss_d, y⟩) = (lamGoal / 2) * ‖x_miss_d - y‖² > 0`. -/
theorem valid_path_strictly_beats_missed_goal {d n m : ℕ}
    (x_valid x_miss : Fin (d + 1) → (Fin n → ℝ))
    (α_valid α_miss : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y : Fin n → ℝ) {lamGoal : ℝ} (hlam : 0 < lamGoal)
    (hx_v : ∀ t : Fin (d + 1), IsUnitVec (x_valid t))
    (hx_m : ∀ t : Fin (d + 1), IsUnitVec (x_miss t))
    (hy : IsUnitVec y)
    (hα_v : ∀ t : Fin d, IsSimplex (α_valid t))
    (hα_m : ∀ t : Fin d, IsSimplex (α_miss t))
    (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (hvalid : ∀ t : Fin d, (blendedOp (α_valid t) M) *ᵥ x_valid t.castSucc = x_valid t.succ)
    (hreach : x_valid (Fin.last d) = y)
    (hmiss : x_miss (Fin.last d) ≠ y) :
    lamGoal * (1 - dotProduct (x_miss (Fin.last d)) y) =
      (lamGoal / 2 : ℝ) * dotProduct (x_miss (Fin.last d) - y) (x_miss (Fin.last d) - y) ∧
    0 < (lamGoal / 2 : ℝ) * dotProduct (x_miss (Fin.last d) - y) (x_miss (Fin.last d) - y) ∧
    lamGoal * (1 - dotProduct (x_miss (Fin.last d)) y) ≤
      planEnergy x_miss α_miss M y lamGoal - planEnergy x_valid α_valid M y lamGoal ∧
    planEnergy x_valid α_valid M y lamGoal < planEnergy x_miss α_miss M y lamGoal := by
  have hEv : planEnergy x_valid α_valid M y lamGoal = -((d : ℝ) + lamGoal) := by
    have hlatch := blended_exact_forces_support_latch x_valid α_valid M hx_v hα_v hM hvalid
    exact (bidirectional_plan_global_min_iff x_valid α_valid M y hlam hx_v hy hα_v hM).mpr
      ⟨hvalid, hlatch, hreach⟩
  have hgap := planEnergy_gap_eq_sum_sq x_miss α_miss M y lamGoal hx_m hy hα_m hM
  have hhop_nn : 0 ≤ ∑ t : Fin d, ∑ k : Fin m,
      α_miss t k *
        dotProduct (x_miss t.succ - M k *ᵥ x_miss t.castSucc)
          (x_miss t.succ - M k *ᵥ x_miss t.castSucc) :=
    Finset.sum_nonneg fun t _ => Finset.sum_nonneg fun k _ =>
      mul_nonneg ((hα_m t).1 k) (dotProduct_self_nonneg _)
  have heq : lamGoal * (1 - dotProduct (x_miss (Fin.last d)) y) =
      (lamGoal / 2 : ℝ) * dotProduct (x_miss (Fin.last d) - y) (x_miss (Fin.last d) - y) := by
    rw [one_sub_dotProduct_eq_half_sq (hx_m (Fin.last d)) hy]
    ring
  have hsub_ne : x_miss (Fin.last d) - y ≠ 0 := sub_ne_zero.mpr hmiss
  have hsq_pos : 0 < dotProduct (x_miss (Fin.last d) - y) (x_miss (Fin.last d) - y) := by
    have hnn := dotProduct_self_nonneg (x_miss (Fin.last d) - y)
    have hne : dotProduct (x_miss (Fin.last d) - y) (x_miss (Fin.last d) - y) ≠ 0 := by
      intro h0
      exact hsub_ne ((dotProduct_self_eq_zero_iff _).mp h0)
    exact lt_of_le_of_ne hnn (Ne.symm hne)
  have hmargin_pos :
      0 < (lamGoal / 2 : ℝ) * dotProduct (x_miss (Fin.last d) - y) (x_miss (Fin.last d) - y) :=
    mul_pos (by linarith) hsq_pos
  have hge : lamGoal * (1 - dotProduct (x_miss (Fin.last d)) y) ≤
      planEnergy x_miss α_miss M y lamGoal - planEnergy x_valid α_valid M y lamGoal := by
    rw [hEv, hgap, heq]
    linarith
  exact ⟨heq, hmargin_pos, hge, by linarith⟩

/-! ## Registered Rung-0 nodes -/

def node_twistedOp_mul_two : NodeMeta :=
  { decl := ``twistedOp_mul_two, rung := 0, kind := .proven, root := .mathematics,
    title := "TWO-HOP GAUGE-TWIST ACCUMULATION: for square frames P, Q, M_twist g₂ * M_twist g₁ = Q * ρ g₂ * (Pᵀ * Q) * ρ g₁ * Pᵀ",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_twistedOp_nonempty_foldl : NodeMeta :=
  { decl := ``twistedOp_nonempty_foldl, rung := 0, kind := .proven, root := .mathematics,
    title := "ARBITRARY-DEPTH GAUGE-TWIST ACCUMULATION: for square frames P, Q and any nonempty word, List.foldl inserts cross-frame mismatch Pᵀ * Q at every hop junction",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_twistedOp_shared_frame_one : NodeMeta :=
  { decl := ``twistedOp_shared_frame_one, rung := 0, kind := .proven, root := .mathematics,
    title := "SHARED-FRAME IDENTITY PRESERVATION (d412 HF1): for a square orthogonal shared frame P (Pᵀ * P = 1), twistedOp ρ P P 1 = 1",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_twistedOp_shared_frame_foldl : NodeMeta :=
  { decl := ``twistedOp_shared_frame_foldl, rung := 0, kind := .proven, root := .mathematics,
    title := "SHARED-FRAME GAUGE ELIMINATION (d412 HF1): for a square orthogonal shared frame P (Pᵀ * P = 1), raw List.foldl right-multiplication equals P * ρ w.prod * Pᵀ for every word w",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_twistedOp_untied_one_eq_one_iff : NodeMeta :=
  { decl := ``twistedOp_untied_one_eq_one_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "SHARED-FRAME NECESSITY IFF (d412 HF1): for square orthogonal input frame P (Pᵀ * P = 1), twistedOp ρ P Q 1 = 1 iff Q = P",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_twistedOp_untied_one_ne_one : NodeMeta :=
  { decl := ``twistedOp_untied_one_ne_one, rung := 0, kind := .proven, root := .mathematics,
    title := "UNTIED-FRAME GAUGE FAILURE CONVERSE: for square frames with Pᵀ * P = 1 and P ≠ Q, twistedOp ρ P Q 1 ≠ 1 and Pᵀ * Q ≠ 1",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_untied_frame_rotation_witness : NodeMeta :=
  { decl := ``untied_frame_rotation_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "UNTIED-FRAME 2x2 ROTATION WITNESS: for P = I and Q = 90-degree rotation, both are orthogonal yet twistedOp ρ P Q 1 ≠ 1 and (twistedOp ρ P Q 1)² = -1",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF1" }

def node_planEnergy_gap_eq_sum_sq : NodeMeta :=
  { decl := ``planEnergy_gap_eq_sum_sq, rung := 0, kind := .proven, root := .mathematics,
    title := "PLANNING ENERGY GAP SUM-OF-SQUARES DECOMPOSITION (d412 HF3): for unit states, unit goal, simplex weights, and orthogonal generators, E_plan - (-(d + λ_goal)) equals (1/2) ∑_t ∑_k α_{t,k} ‖x_{t+1} - M_k x_t‖² + (λ_goal / 2) ‖x_d - y‖²",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

def node_bidirectional_plan_energy_lower_bound : NodeMeta :=
  { decl := ``bidirectional_plan_energy_lower_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "CONTINUOUS BIDIRECTIONAL PLANNING GLOBAL LOWER BOUND (d412 HF3): for unit trajectories, unit goals, simplex weights, orthogonal generators, and λ_goal ≥ 0, E_plan ≥ -(d + λ_goal)",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

def node_bidirectional_plan_global_min_iff : NodeMeta :=
  { decl := ``bidirectional_plan_global_min_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "SHARP GLOBAL-MINIMUM & ACTION-LATCHING CHARACTERIZATION (d412 HF3): for unit trajectories, unit goal, simplex weights, orthogonal generators, and λ_goal > 0, E_plan = -(d + λ_goal) iff every positively weighted generator at every hop maps x_t identically to x_{t+1} and x_d = y",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

def node_bidirectional_plan_global_min_attained : NodeMeta :=
  { decl := ``bidirectional_plan_global_min_attained, rung := 0, kind := .proven, root := .mathematics,
    title := "PLANNING GLOBAL-MINIMUM ATTAINMENT WITNESS (d412 HF3): for orthogonal generators, unit start x₀, discrete path a, and λ_goal ≥ 0, discreteRollout with one-hot simplex weights attains E_plan = -(d + λ_goal)",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

def node_clamped_start_global_min_iff_reachable : NodeMeta :=
  { decl := ``clamped_start_global_min_iff_reachable, rung := 0, kind := .proven, root := .mathematics,
    title := "CLAMPED-START REACHABILITY CHARACTERIZATION (d412 HF3): for orthogonal generators, unit start s, unit goal y, and λ_goal > 0, E_plan = -(d + λ_goal) is attainable with x 0 = s, unit states, and simplex weights iff y is reachable from s in d discrete hops",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

def node_goal_off_energy_indep_of_target : NodeMeta :=
  { decl := ``goal_off_energy_indep_of_target, rung := 0, kind := .proven, root := .mathematics,
    title := "GOAL-OFF BLINDNESS: when λ_goal = 0, E_plan is identically independent of target y, and every unit-state trajectory with exact blended hops achieves -d",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

def node_valid_path_strictly_beats_missed_goal : NodeMeta :=
  { decl := ``valid_path_strictly_beats_missed_goal, rung := 0, kind := .proven, root := .mathematics,
    title := "GOAL-COUPLING MARGIN THEOREM (d412 HF3): for unit goal y, orthogonal generators M, and λ_goal > 0, any valid unit-state simplex-weighted d-hop path reaching y strictly lowers E_plan below any unit-state simplex-weighted trajectory ending at x_d ≠ y by at least λ_goal (1 - ⟨x_d, y⟩) = (λ_goal / 2) ‖x_d - y‖² > 0",
    paper := "BidirectionalPlanningLandscape.lean; d412 HF3" }

end Foundation.Rung0.BidirectionalPlanningLandscape
