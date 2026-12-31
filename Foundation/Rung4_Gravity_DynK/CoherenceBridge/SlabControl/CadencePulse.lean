/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CadencePulse`
- Milestone: `CB-003X` (Quadratic-budget dense pacing travel & carryover laws)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/CadencePulse.lean`, sha256 `2bb636eb2c815616ac267fc4a2fbbde112b5b82f2ae0aafff5277549ab15cd24`)
- Declarations: `15` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003X. Sustained interior actuation under a fixed lag-storage budget versus
a fixed actuator-distance budget.

This file proves the finite-schedule storage accounting, the displacement
cross-term identity (including nonzero movement at zero net storage), the
telescoped Euler exchange work balance across arbitrary resets, the actuator-
distance impulse bound, the carryover-corrected quadratic storage bound, and
first-step wall isolation under a held gauge block. All bounds concerning
wall response are conditional on the specified linear impulse kernel and
positive semidefiniteness of the carryover form; they do not derive the
nonlinear gauge dynamics or autonomous stability.
-/
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.CadencePulse
open Finset
set_option autoImplicit false
noncomputable section

/-- Signed slow minus live values on the nine writable interior coordinates. -/
abbrev Lag := Fin 9 → ℝ

def dot (u v : Lag) : ℝ := ∑ i, u i * v i
def normSq (u : Lag) : ℝ := dot u u
def norm (u : Lag) : ℝ := Real.sqrt (normSq u)

theorem normSq_nonneg (u : Lag) : 0 ≤ normSq u := by
  unfold normSq dot
  exact sum_nonneg fun i _ => mul_self_nonneg (u i)

theorem norm_nonneg (u : Lag) : 0 ≤ norm u :=
  Real.sqrt_nonneg _

theorem sq_norm (u : Lag) : (norm u)^2 = normSq u :=
  Real.sq_sqrt (normSq_nonneg u)

/-- Cauchy–Schwarz on the nine interior coordinates. -/
theorem abs_dot_le (u v : Lag) : |dot u v| ≤ norm u * norm v := by
  have hsq : (dot u v)^2 ≤ normSq u * normSq v := by
    have hsum : 0 ≤ ∑ i : Fin 9, ∑ j : Fin 9, (u i * v j - u j * v i)^2 :=
      sum_nonneg fun i _ => sum_nonneg fun j _ => sq_nonneg _
    have hexpand :
        ∑ i : Fin 9, ∑ j : Fin 9, (u i * v j - u j * v i)^2 =
          2 * (normSq u * normSq v - (dot u v)^2) := by
      unfold normSq dot
      have h1 : ∀ i : Fin 9,
          ∑ j : Fin 9, (u i * v j - u j * v i)^2 =
            (u i * u i) * (∑ j : Fin 9, v j * v j)
            - 2 * (u i * v i) * (∑ j : Fin 9, u j * v j)
            + (v i * v i) * (∑ j : Fin 9, u j * u j) := by
        intro i
        rw [mul_sum, mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
        exact sum_congr rfl fun j _ => by ring
      simp_rw [h1, sum_add_distrib, sum_sub_distrib, ← sum_mul, ← mul_sum]
      ring
    linarith
  have hr : 0 ≤ norm u * norm v := mul_nonneg (norm_nonneg u) (norm_nonneg v)
  have hsq' : (dot u v)^2 ≤ (norm u * norm v)^2 := by
    rw [mul_pow, sq_norm, sq_norm]
    exact hsq
  have habs : |dot u v| ≤ |norm u * norm v| := sq_le_sq.mp hsq'
  rwa [abs_of_nonneg hr] at habs

/-- Radius-corrected storage reset on the nine writable interior coordinates. -/
def reset (old direction : Lag) (fuel : ℝ) : Lag :=
  fun i => Real.sqrt (normSq old + 2 * fuel) * direction i

def added (old direction : Lag) (fuel : ℝ) : ℝ :=
  (normSq (reset old direction fuel) - normSq old) / 2

theorem pulse_input (old direction : Lag) (fuel : ℝ)
    (nonneg : 0 ≤ fuel) (unit : normSq direction = 1) :
    added old direction fuel = fuel := by
  have ho : 0 ≤ normSq old := normSq_nonneg old
  have hr : 0 ≤ normSq old + 2 * fuel := by linarith
  have hnorm : normSq (reset old direction fuel) = normSq old + 2 * fuel := by
    unfold normSq dot reset
    calc
      ∑ i : Fin 9, (Real.sqrt (normSq old + 2 * fuel) * direction i) *
          (Real.sqrt (normSq old + 2 * fuel) * direction i)
          = (Real.sqrt (normSq old + 2 * fuel))^2 * ∑ i : Fin 9, direction i * direction i := by
            rw [mul_sum]
            exact sum_congr rfl fun i _ => by ring
      _ = normSq old + 2 * fuel := by
            change (Real.sqrt (normSq old + 2 * fuel))^2 * normSq direction = _
            rw [Real.sq_sqrt hr, unit, mul_one]
  rw [added, hnorm]
  ring

/-- 1. Any finite nonnegative schedule using actual inherited lags and unit
directions exhausts exactly the sum of its prescribed storage increments. -/
theorem scheduled_storage_sum {m : ℕ} (old dir : Fin m → Lag) (fuel : Fin m → ℝ)
    (nonneg : ∀ k, 0 ≤ fuel k) (unit : ∀ k, normSq (dir k) = 1) :
    ∑ k : Fin m, added (old k) (dir k) (fuel k) = ∑ k : Fin m, fuel k :=
  sum_congr rfl fun k _ => pulse_input (old k) (dir k) (fuel k) (nonneg k) (unit k)

/-- 2. Exact cross-term identity for an additive actuator jump a = ΔS. -/
theorem reset_displacement_identity (L a : Lag) :
    (normSq (fun i => L i + a i) - normSq L) / 2 = dot L a + normSq a / 2 := by
  have h : normSq (fun i => L i + a i) = normSq L + 2 * dot L a + normSq a := by
    unfold normSq dot
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [h]
  ring

/-- Reflecting a nonzero lag moves the actuator strictly while adding zero net
elastic storage. -/
theorem zero_storage_nonzero_displacement (L : Lag) (hL : 0 < normSq L) :
    ∃ a : Lag, (normSq (fun i => L i + a i) - normSq L) / 2 = 0 ∧ 0 < normSq a := by
  refine ⟨fun i => -2 * L i, ?_, ?_⟩
  · rw [reset_displacement_identity]
    have hdot : dot L (fun i => -2 * L i) = -2 * normSq L := by
      unfold normSq dot
      rw [mul_sum]
      exact sum_congr rfl fun i _ => by ring
    have ha : normSq (fun i => -2 * L i) = 4 * normSq L := by
      unfold normSq dot
      rw [mul_sum]
      exact sum_congr rfl fun i _ => by ring
    rw [hdot, ha]
    ring
  · have ha : normSq (fun i => -2 * L i) = 4 * normSq L := by
      unfold normSq dot
      rw [mul_sum]
      exact sum_congr rfl fun i _ => by ring
    rw [ha]
    linarith

/-- 3. Telescoped exchange work balance across arbitrary slow-partner resets.
Each segment j evolves from storage E_start j to E_end j with net rate work W j
and net dissipation/correction D j satisfying W j = D j + (E_end j - E_start j).
Between segments, a reset injects Δ j = E_start j - E_prev j into storage. -/
theorem exchange_with_resets {m : ℕ} (E0 : ℝ) (E_start E_end W D : Fin (m + 1) → ℝ)
    (seg : ∀ j : Fin (m + 1), W j = D j + (E_end j - E_start j)) :
    let prev : Fin (m + 1) → ℝ := fun j =>
      if _ : j.1 = 0 then E0 else E_end ⟨j.1 - 1, by omega⟩
    let jump : Fin (m + 1) → ℝ := fun j => E_start j - prev j
    E0 + (∑ j : Fin (m + 1), jump j) + (∑ j : Fin (m + 1), W j) =
      E_end ⟨m, Nat.lt_succ_self m⟩ + ∑ j : Fin (m + 1), D j := by
  intro prev jump
  have hsum : ∀ n : ℕ, (hn : n ≤ m) →
      E0 + (∑ j ∈ range (n + 1),
              if h : j < m + 1 then jump ⟨j, h⟩ + W ⟨j, h⟩ - D ⟨j, h⟩ else 0) =
        E_end ⟨n, by omega⟩ := by
    intro n hn
    induction n with
    | zero =>
      rw [range_one, sum_singleton, dif_pos (Nat.zero_lt_succ m)]
      have h0 := seg ⟨0, Nat.zero_lt_succ m⟩
      have hp0 : prev ⟨0, Nat.zero_lt_succ m⟩ = E0 := by
        dsimp only [prev]
        rw [dif_pos rfl]
      dsimp only [jump]
      rw [hp0]
      linarith
    | succ k ih =>
      rw [sum_range_succ, ← add_assoc, ih (by omega)]
      have hlt : k + 1 < m + 1 := by omega
      rw [dif_pos hlt]
      have hk := seg ⟨k + 1, hlt⟩
      have hpk : prev ⟨k + 1, hlt⟩ = E_end ⟨k, by omega⟩ := by
        dsimp only [prev]
        rw [dif_neg (Nat.succ_ne_zero k)]
        rfl
      dsimp only [jump]
      rw [hpk]
      linarith
  have hfin :
      (∑ j : Fin (m + 1), (jump j + W j - D j)) =
        ∑ j ∈ range (m + 1),
          if h : j < m + 1 then jump ⟨j, h⟩ + W ⟨j, h⟩ - D ⟨j, h⟩ else 0 := by
    trans (∑ j : Fin (m + 1),
      if h : (j : ℕ) < m + 1 then jump ⟨j, h⟩ + W ⟨j, h⟩ - D ⟨j, h⟩ else 0)
    · exact sum_congr rfl fun j _ => by simp [j.2]
    · exact Fin.sum_univ_eq_sum_range (fun j =>
        if h : j < m + 1 then jump ⟨j, h⟩ + W ⟨j, h⟩ - D ⟨j, h⟩ else 0) (m + 1)
  have hmain := hsum m le_rfl
  rw [← hfin, sum_sub_distrib, sum_add_distrib] at hmain
  linarith

/-- 4. Actuator-distance impulse bound: for fixed total actuator travel
A = ∑ ‖a_d‖, linear response is bounded by A times the peak kernel norm. -/
theorem distance_response_bound {m : ℕ} (g a : Fin m → Lag) (G : ℝ)
    (hG : ∀ d, norm (g d) ≤ G) :
    |∑ d : Fin m, dot (g d) (a d)| ≤ (∑ d : Fin m, norm (a d)) * G := by
  calc
    |∑ d : Fin m, dot (g d) (a d)|
        ≤ ∑ d : Fin m, |dot (g d) (a d)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ d : Fin m, norm (g d) * norm (a d) :=
          sum_le_sum fun d _ => abs_dot_le (g d) (a d)
    _ ≤ ∑ d : Fin m, norm (a d) * G :=
          sum_le_sum fun d _ => by
            rw [mul_comm (norm (a d)) G]
            exact mul_le_mul_of_nonneg_right (hG d) (norm_nonneg (a d))
    _ = (∑ d : Fin m, norm (a d)) * G := (sum_mul _ _ _).symm

/-- Quadratic form and inner product on Fin m for the carryover matrix Q. -/
def vdot {m : ℕ} (u v : Fin m → ℝ) : ℝ := ∑ i, u i * v i
def bilin {m : ℕ} (Q : Fin m → Fin m → ℝ) (u v : Fin m → ℝ) : ℝ :=
  ∑ i, ∑ j, u i * Q i j * v j
def quad {m : ℕ} (Q : Fin m → Fin m → ℝ) (u : Fin m → ℝ) : ℝ := bilin Q u u

theorem bilin_symm {m : ℕ} (Q : Fin m → Fin m → ℝ)
    (hsym : ∀ i j, Q i j = Q j i) (u v : Fin m → ℝ) :
    bilin Q u v = bilin Q v u := by
  unfold bilin
  rw [sum_comm]
  exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => by rw [hsym i j]; ring

/-- 5a. Generalized Cauchy–Schwarz for the carryover-corrected storage form:
if Q is symmetric PSD and Q y = g, then (gᵀ x)² ≤ 2 B (gᵀ y) where B = ½ xᵀ Q x. -/
theorem quadratic_budget_bound {m : ℕ} (Q : Fin m → Fin m → ℝ)
    (hsym : ∀ i j, Q i j = Q j i)
    (hpsd : ∀ v, 0 ≤ quad Q v)
    (g x y : Fin m → ℝ)
    (hsol : ∀ i, ∑ j, Q i j * y j = g i) :
    (vdot g x)^2 ≤ (quad Q x) * (vdot g y) := by
  have hgx : vdot g x = bilin Q x y := by
    unfold vdot bilin
    refine sum_congr rfl fun i _ => ?_
    rw [← hsol i, sum_mul]
    exact sum_congr rfl fun j _ => by ring
  have hgy : vdot g y = quad Q y := by
    unfold vdot quad bilin
    refine sum_congr rfl fun i _ => ?_
    rw [← hsol i, sum_mul]
    exact sum_congr rfl fun j _ => by ring
  rw [hgx, hgy]
  have hscale : ∀ a b : ℝ,
      quad Q (fun i => a * x i - b * y i) =
        a^2 * quad Q x - 2 * a * b * bilin Q x y + b^2 * quad Q y := by
    intro a b
    unfold quad bilin
    have h1 : ∀ i : Fin m,
        ∑ j : Fin m, (a * x i - b * y i) * Q i j * (a * x j - b * y j) =
          a^2 * (∑ j, x i * Q i j * x j)
          - a * b * (∑ j, x i * Q i j * y j)
          - a * b * (∑ j, y i * Q i j * x j)
          + b^2 * (∑ j, y i * Q i j * y j) := by
      intro i
      rw [mul_sum, mul_sum, mul_sum, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib, ← sum_add_distrib]
      exact sum_congr rfl fun j _ => by ring
    simp_rw [h1, sum_add_distrib, sum_sub_distrib, ← mul_sum]
    have hsym_xy : ∑ i, ∑ j, y i * Q i j * x j = ∑ i, ∑ j, x i * Q i j * y j :=
      bilin_symm Q hsym y x
    rw [hsym_xy]
    ring
  have h0 := hpsd (fun i => quad Q y * x i - bilin Q x y * y i)
  rw [hscale] at h0
  by_cases hy : quad Q y = 0
  · have hxy0 : bilin Q x y = 0 := by
      by_contra hne
      have h1 := hpsd (fun i => 1 * x i - ((quad Q x + 1) / (2 * bilin Q x y)) * y i)
      rw [hscale, hy] at h1
      have hcancel :
          2 * 1 * ((quad Q x + 1) / (2 * bilin Q x y)) * bilin Q x y = quad Q x + 1 := by
        field_simp [hne]
      nlinarith
    rw [hxy0, hy]
    norm_num
  · have hypos : 0 < quad Q y := lt_of_le_of_ne (hpsd y) (Ne.symm hy)
    nlinarith

/-- 5b. Tightness: scaling y = Q⁻¹ g to budget B attains the exact ceiling. -/
theorem quadratic_budget_attained {m : ℕ} (Q : Fin m → Fin m → ℝ)
    (g y : Fin m → ℝ) (B : ℝ)
    (hsol : ∀ i, ∑ j, Q i j * y j = g i)
    (hB : 0 ≤ B) (hgy : 0 < vdot g y) :
    let c : ℝ := Real.sqrt (2 * B / vdot g y)
    let x : Fin m → ℝ := fun i => c * y i
    quad Q x / 2 = B ∧ vdot g x = Real.sqrt (2 * B * vdot g y) := by
  intro c x
  have hgy_eq : quad Q y = vdot g y := by
    unfold quad bilin vdot
    refine sum_congr rfl fun i _ => ?_
    rw [← hsol i, sum_mul]
    exact sum_congr rfl fun j _ => by ring
  have hc_nonneg : 0 ≤ 2 * B / vdot g y := div_nonneg (by linarith) hgy.le
  have hc_sq : c^2 = 2 * B / vdot g y := Real.sq_sqrt hc_nonneg
  have hqx : quad Q x = c^2 * quad Q y := by
    unfold quad bilin x
    rw [mul_sum]
    refine sum_congr rfl fun i _ => ?_
    rw [mul_sum]
    exact sum_congr rfl fun j _ => by ring
  have hgx : vdot g x = c * vdot g y := by
    unfold vdot x
    rw [mul_sum]
    exact sum_congr rfl fun i _ => by ring
  constructor
  · rw [hqx, hgy_eq, hc_sq]
    field_simp [hgy.ne']
  · rw [hgx]
    have hlhs_nn : 0 ≤ c * vdot g y := mul_nonneg (Real.sqrt_nonneg _) hgy.le
    have hrhs_nn : 0 ≤ 2 * B * vdot g y := mul_nonneg (by linarith) hgy.le
    have hsq : (c * vdot g y)^2 = (Real.sqrt (2 * B * vdot g y))^2 := by
      rw [mul_pow, hc_sq, Real.sq_sqrt hrhs_nn]
      field_simp [hgy.ne']
    nlinarith [Real.sqrt_nonneg (2 * B * vdot g y)]

/-- 5c. Exact link between Q = I - Hᵀ H and the sum of per-write lag storage
increments when H maps post-reset HIGH amplitudes x to pre-reset 9-vectors. -/
theorem carryover_quad_identity {m : ℕ} (H : Fin m → Fin 9 → Fin m → ℝ) (x : Fin m → ℝ) :
    let Q : Fin m → Fin m → ℝ := fun i j =>
      (if i = j then (1 : ℝ) else 0) - ∑ k : Fin m, ∑ r : Fin 9, H k r i * H k r j
    let Lpre : Fin m → Lag := fun k r => ∑ j : Fin m, H k r j * x j
    quad Q x / 2 = ∑ k : Fin m, ((x k)^2 - normSq (Lpre k)) / 2 := by
  intro Q Lpre
  have hQ : quad Q x = (∑ k : Fin m, (x k)^2) - ∑ k : Fin m, normSq (Lpre k) := by
    unfold quad bilin Q normSq dot Lpre
    have hsplit :
        (∑ i : Fin m, ∑ j : Fin m,
          x i * ((if i = j then (1 : ℝ) else 0) - ∑ k : Fin m, ∑ r : Fin 9, H k r i * H k r j) * x j)
        = (∑ i : Fin m, ∑ j : Fin m, x i * (if i = j then (1 : ℝ) else 0) * x j)
          - (∑ i : Fin m, ∑ j : Fin m,
              x i * (∑ k : Fin m, ∑ r : Fin 9, H k r i * H k r j) * x j) := by
      rw [← sum_sub_distrib]
      refine sum_congr rfl fun i _ => ?_
      rw [← sum_sub_distrib]
      exact sum_congr rfl fun j _ => by ring
    rw [hsplit]
    have hdiag :
        (∑ i : Fin m, ∑ j : Fin m, x i * (if i = j then (1 : ℝ) else 0) * x j) =
          ∑ k : Fin m, (x k)^2 := by
      refine sum_congr rfl fun i _ => ?_
      have : ∀ j : Fin m, x i * (if i = j then (1 : ℝ) else 0) * x j =
          if i = j then (x i)^2 else 0 := by
        intro j; split_ifs with h <;> subst_vars <;> ring
      simp_rw [this]
      simp
    have hcross :
        (∑ i : Fin m, ∑ j : Fin m,
            x i * (∑ k : Fin m, ∑ r : Fin 9, H k r i * H k r j) * x j) =
          ∑ k : Fin m, ∑ r : Fin 9, (∑ j : Fin m, H k r j * x j) * (∑ j : Fin m, H k r j * x j) := by
      have h1 : ∀ i j : Fin m,
          x i * (∑ k : Fin m, ∑ r : Fin 9, H k r i * H k r j) * x j =
            ∑ k : Fin m, ∑ r : Fin 9, (H k r i * x i) * (H k r j * x j) := by
        intro i j
        rw [mul_sum, sum_mul]
        refine sum_congr rfl fun k _ => ?_
        rw [mul_sum, sum_mul]
        exact sum_congr rfl fun r _ => by ring
      simp_rw [h1]
      trans (∑ k : Fin m, ∑ r : Fin 9, ∑ i : Fin m, ∑ j : Fin m, (H k r i * x i) * (H k r j * x j))
      · calc
          ∑ i : Fin m, ∑ j : Fin m, ∑ k : Fin m, ∑ r : Fin 9, (H k r i * x i) * (H k r j * x j)
              = ∑ i : Fin m, ∑ k : Fin m, ∑ j : Fin m, ∑ r : Fin 9, (H k r i * x i) * (H k r j * x j) :=
                  sum_congr rfl fun i _ => sum_comm
          _ = ∑ k : Fin m, ∑ i : Fin m, ∑ j : Fin m, ∑ r : Fin 9, (H k r i * x i) * (H k r j * x j) :=
                  sum_comm
          _ = ∑ k : Fin m, ∑ i : Fin m, ∑ r : Fin 9, ∑ j : Fin m, (H k r i * x i) * (H k r j * x j) :=
                  sum_congr rfl fun k _ => sum_congr rfl fun i _ => sum_comm
          _ = ∑ k : Fin m, ∑ r : Fin 9, ∑ i : Fin m, ∑ j : Fin m, (H k r i * x i) * (H k r j * x j) :=
                  sum_congr rfl fun k _ => sum_comm
      · refine sum_congr rfl fun k _ => sum_congr rfl fun r _ => ?_
        rw [sum_mul]
        refine sum_congr rfl fun i _ => ?_
        rw [mul_sum]
    rw [hdiag, hcross]
  rw [hQ, ← sum_sub_distrib, div_eq_mul_inv, sum_mul]
  exact sum_congr rfl fun k _ => by ring

/-- 6. First-step wall isolation under a held gauge block: a coordinate whose
initial live/slow values and held drive function coincide evolves identically
over any number of simultaneous Euler exchange substeps. -/
def dt : ℝ := 3 / 64

def eulerPair (drive : ℝ → ℝ) : ℕ → ℝ × ℝ → ℝ × ℝ
  | 0, p => p
  | n + 1, (k, s) =>
      let f := drive k
      let lag := k - s
      eulerPair drive n (max (k + dt * (f - lag)) 0, s + dt * lag)

theorem first_step_isolation (drive₁ drive₂ : ℝ → ℝ) (k₁ k₂ s₁ s₂ : ℝ) (n : ℕ)
    (hd : ∀ x, drive₁ x = drive₂ x) (hk : k₁ = k₂) (hs : s₁ = s₂) :
    eulerPair drive₁ n (k₁, s₁) = eulerPair drive₂ n (k₂, s₂) := by
  subst hk; subst hs
  have hfun : drive₁ = drive₂ := funext hd
  subst hfun
  rfl

#print axioms scheduled_storage_sum
#print axioms reset_displacement_identity
#print axioms zero_storage_nonzero_displacement
#print axioms exchange_with_resets
#print axioms distance_response_bound
#print axioms quadratic_budget_bound
#print axioms quadratic_budget_attained
#print axioms carryover_quad_identity
#print axioms first_step_isolation

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_quadratic_budget_attained : NodeMeta :=
  { decl := ``quadratic_budget_attained,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: quadratic storage budget with linear carryover; SCOPE: CB-003X sustained pacing mechanism", "PROVENANCE: lock-introduced (CB-003X, sha256=2bb636eb2c815616)"],
    title := "CB-003X [lock-introduced] — Carryover-optimal dense pacing attains quadratic-budget travel ceiling",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/CadencePulse.lean" }

def node_distance_response_bound : NodeMeta :=
  { decl := ``distance_response_bound,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: linear carryover impulse sum bounded by nominal actuator travel times peak kernel norm G; SCOPE: linear impulse ceiling (empirical pacing comparison is CB-003X result-003x)", "PROVENANCE: lock-introduced (CB-003X, sha256=2bb636eb2c815616)"],
    title := "CB-003X [lock-introduced] — Linear carryover response bounded by nominal actuator travel times peak kernel norm G",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/CadencePulse.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.CadencePulse
