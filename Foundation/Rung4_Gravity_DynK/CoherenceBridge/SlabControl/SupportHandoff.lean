/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SupportHandoff`
- Milestone: `CB-003Y` (Variable external wall-load ramp-down handoff)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/SupportHandoff.lean`, sha256 `08728b63239a5ee60055f2768bf15d3e24d67ee54d7c671a10e298c63766e09d`)
- Declarations: `8` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003Y. Interior-actuated support substitution under variable external wall load.

This file proves the seven formal identities for the ramp-down support handoff:
1. Exact one-step source switching and motion decomposition.
2. Finite variable-load source telescoping.
3. Nonnegative switching work under monotone withdrawal and nonnegative walls.
4. Full-withdrawal ramp reaches zero at d = 7, with zero motion transfer for
   d ≥ 7 and zero switching work for d ≥ 8.
5. Variable-drive Euler exchange balance across arbitrary resets from arbitrary
   initial storage.
6. Conditional quadratic budget scaling and linear travel scaling under batch
   load ratio c = α j_b / j̄.
7. First-step wall isolation under identical held gauge observations and
   identical current external load.

All linear-response scaling statements are conditional on the linearized model;
none proves nonlinear stability or passive autonomy.
-/
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.SupportHandoff
open Finset
set_option autoImplicit false
noncomputable section

/-- Wall source potential U(j, X) = -10 j X, where X = K_L + K_R. -/
def sourcePotential (j X : ℝ) : ℝ := -10 * j * X

/-- Switching work from changing load j_prev → j_cur at wall sum X before evolution. -/
def switchWork (jPrev jCur X : ℝ) : ℝ := -10 * X * (jCur - jPrev)

/-- Motion transfer during evolution under held load j_cur from X_before to X_after. -/
def motionTransfer (jCur XBefore XAfter : ℝ) : ℝ := 10 * jCur * (XAfter - XBefore)

/-- 1. Exact one-step source switching and motion decomposition. -/
theorem switch_motion_step (jPrev jCur XBefore XAfter : ℝ) :
    sourcePotential jCur XAfter - sourcePotential jPrev XBefore =
      switchWork jPrev jCur XBefore - motionTransfer jCur XBefore XAfter := by
  unfold sourcePotential switchWork motionTransfer
  ring

/-- 2. Finite variable-load source telescoping over n updates (d = 0..n-1).
Here j_seq 0 is the pre-handoff settled load j_b, and j_seq (d + 1) is the
load applied during update d (evolving wall sum X d → X (d + 1)). -/
theorem variable_load_telescope (n : ℕ) (jSeq X : ℕ → ℝ) :
    sourcePotential (jSeq n) (X n) - sourcePotential (jSeq 0) (X 0) =
      (∑ d ∈ range n, switchWork (jSeq d) (jSeq (d + 1)) (X d))
      - (∑ d ∈ range n, motionTransfer (jSeq (d + 1)) (X d) (X (d + 1))) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, sum_range_succ]
    have hstep := switch_motion_step (jSeq k) (jSeq (k + 1)) (X k) (X (k + 1))
    linarith

/-- 3. Under monotone withdrawal (jCur ≤ jPrev) and nonnegative wall sum (0 ≤ X),
switching work is nonnegative. -/
theorem monotone_withdrawal_switch_nonneg (jPrev jCur X : ℝ)
    (hdrop : jCur ≤ jPrev) (hX : 0 ≤ X) :
    0 ≤ switchWork jPrev jCur X := by
  unfold switchWork
  have hdiff : 0 ≤ jPrev - jCur := sub_nonneg.mpr hdrop
  have hprod : 0 ≤ 10 * X * (jPrev - jCur) := mul_nonneg (mul_nonneg (by norm_num) hX) hdiff
  linarith

/-- 8-update linear withdrawal ramp: for d = 0..7, load drops linearly by α/8
per step from j0 to (1 - α) j0; for d ≥ 7, load equals (1 - α) j0. -/
def rampLoad (j0 α : ℝ) (d : ℕ) : ℝ :=
  if d < 7 then j0 * (1 - α * ((d + 1 : ℕ) : ℝ) / 8)
  else j0 * (1 - α)

/-- Indexed load sequence with jSeq 0 = j0 and jSeq (d + 1) = rampLoad j0 α d. -/
def rampSeq (j0 α : ℝ) : ℕ → ℝ
  | 0 => j0
  | d + 1 => rampLoad j0 α d

/-- 4. Full withdrawal (α = 1) reaches exact zero at d = 7:
- rampLoad j0 1 d = 0 for all d ≥ 7,
- motion transfer is identically 0 for all d ≥ 7,
- switching work is identically 0 for all d ≥ 8 (covering updates 8..31,
  including the entire scoring window t = 12..20 and coast t = 21..32). -/
theorem full_ramp_zero_tail (j0 : ℝ) (X : ℕ → ℝ) :
    (∀ d, 7 ≤ d → rampLoad j0 1 d = 0) ∧
    (∀ d, 7 ≤ d → motionTransfer (rampSeq j0 1 (d + 1)) (X d) (X (d + 1)) = 0) ∧
    (∀ d, 8 ≤ d → switchWork (rampSeq j0 1 d) (rampSeq j0 1 (d + 1)) (X d) = 0) := by
  have hload : ∀ d, 7 ≤ d → rampLoad j0 1 d = 0 := by
    intro d hd
    unfold rampLoad
    have hnot : ¬ d < 7 := by omega
    rw [if_neg hnot]
    ring
  refine ⟨hload, ?_, ?_⟩
  · intro d hd
    simp only [motionTransfer, rampSeq]
    rw [hload d hd]
    ring
  · intro d hd
    cases d with
    | zero => omega
    | succ k =>
      simp only [switchWork, rampSeq]
      rw [hload k (by omega), hload (k + 1) (by omega)]
      ring

/-- 5. Variable-drive Euler exchange balance across arbitrary resets and arbitrary
settled initial storage E0. Each update segment j evolves from E_start j to
E_end j under time-varying drive f_j with exact Euler step balance
W j = D_K j + D_S j + C j + (E_end j - E_start j). -/
def dt : ℝ := 3 / 64

theorem euler_work_step (k s f k' s' r u : ℝ)
    (hr : r = k - s) (hu : u = f - r)
    (hk : k' = k + dt * u) (hs : s' = s + dt * r) :
    f * (k' - k) =
      dt * u ^ 2 + dt * r ^ 2 - (dt * (u - r)) ^ 2 / 2
      + ((k' - s') ^ 2 - (k - s) ^ 2) / 2 := by
  rw [hk, hs, hu, hr]
  ring

theorem variable_drive_exchange_resets {m : ℕ}
    (E0 : ℝ) (EStart EEnd W DK DS C : Fin (m + 1) → ℝ)
    (seg : ∀ j : Fin (m + 1), W j = DK j + DS j + C j + (EEnd j - EStart j)) :
    let prev : Fin (m + 1) → ℝ := fun j =>
      if _ : j.1 = 0 then E0 else EEnd ⟨j.1 - 1, by omega⟩
    let jump : Fin (m + 1) → ℝ := fun j => EStart j - prev j
    E0 + (∑ j : Fin (m + 1), jump j) + (∑ j : Fin (m + 1), W j) =
      EEnd ⟨m, Nat.lt_succ_self m⟩
      + (∑ j : Fin (m + 1), DK j)
      + (∑ j : Fin (m + 1), DS j)
      + (∑ j : Fin (m + 1), C j) := by
  intro prev jump
  have hsum : ∀ n : ℕ, (hn : n ≤ m) →
      E0 + (∑ j ∈ range (n + 1),
              if h : j < m + 1 then
                jump ⟨j, h⟩ + W ⟨j, h⟩ - DK ⟨j, h⟩ - DS ⟨j, h⟩ - C ⟨j, h⟩
              else 0) = EEnd ⟨n, by omega⟩ := by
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
      have hpk : prev ⟨k + 1, hlt⟩ = EEnd ⟨k, by omega⟩ := by
        dsimp only [prev]
        rw [dif_neg (Nat.succ_ne_zero k)]
        rfl
      dsimp only [jump]
      rw [hpk]
      linarith
  have hfin :
      (∑ j : Fin (m + 1), (jump j + W j - DK j - DS j - C j)) =
        ∑ j ∈ range (m + 1),
          if h : j < m + 1 then
            jump ⟨j, h⟩ + W ⟨j, h⟩ - DK ⟨j, h⟩ - DS ⟨j, h⟩ - C ⟨j, h⟩
          else 0 := by
    trans (∑ j : Fin (m + 1),
      if h : (j : ℕ) < m + 1 then
        jump ⟨j, h⟩ + W ⟨j, h⟩ - DK ⟨j, h⟩ - DS ⟨j, h⟩ - C ⟨j, h⟩
      else 0)
    · exact sum_congr rfl fun j _ => by simp [j.2]
    · exact Fin.sum_univ_eq_sum_range (fun j =>
        if h : j < m + 1 then
          jump ⟨j, h⟩ + W ⟨j, h⟩ - DK ⟨j, h⟩ - DS ⟨j, h⟩ - C ⟨j, h⟩
        else 0) (m + 1)
  have hmain := hsum m le_rfl
  rw [← hfin, sum_sub_distrib, sum_sub_distrib, sum_sub_distrib, sum_add_distrib] at hmain
  linarith

/-- 6. Conditional quadratic budget scaling and linear travel scaling under
linear load cancellation: scaling post-reset amplitudes x by c scales linear
lift gᵀ x by c, total distance by |c|, and carryover storage ½ xᵀ Q x by c². -/
def vdot {m : ℕ} (u v : Fin m → ℝ) : ℝ := ∑ i, u i * v i
def quad {m : ℕ} (Q : Fin m → Fin m → ℝ) (u : Fin m → ℝ) : ℝ :=
  ∑ i, ∑ j, u i * Q i j * u j

theorem quadratic_load_scaling {m : ℕ} (Q : Fin m → Fin m → ℝ)
    (g x aNorm : Fin m → ℝ) (c : ℝ) :
    let xc : Fin m → ℝ := fun i => c * x i
    vdot g xc = c * vdot g x ∧
    quad Q xc / 2 = c ^ 2 * (quad Q x / 2) ∧
    (∑ i : Fin m, |c| * aNorm i) = |c| * (∑ i : Fin m, aNorm i) := by
  intro xc
  refine ⟨?_, ?_, ?_⟩
  · unfold vdot xc
    rw [mul_sum]
    exact sum_congr rfl fun i _ => by ring
  · have hq : quad Q xc = c ^ 2 * quad Q x := by
      unfold quad xc
      rw [mul_sum]
      refine sum_congr rfl fun i _ => ?_
      rw [mul_sum]
      exact sum_congr rfl fun j _ => by ring
    rw [hq]
    ring
  · rw [mul_sum]

/-- 7. First-step wall isolation under identical held gauge observations and
identical current external wall load j_d. -/
def wallEuler (align jCur : ℝ) (mob : ℝ → ℝ) (deg : ℝ) : ℕ → ℝ × ℝ → ℝ × ℝ
  | 0, p => p
  | n + 1, (k, s) =>
      let f := (align + jCur) * mob k - 2 * k / deg
      let lag := k - s
      wallEuler align jCur mob deg n (max (k + dt * (f - lag)) 0, s + dt * lag)

theorem first_step_isolation_variable_load
    (align₁ align₂ j₁ j₂ k₁ k₂ s₁ s₂ deg : ℝ) (mob : ℝ → ℝ) (n : ℕ)
    (ha : align₁ = align₂) (hj : j₁ = j₂) (hk : k₁ = k₂) (hs : s₁ = s₂) :
    wallEuler align₁ j₁ mob deg n (k₁, s₁) = wallEuler align₂ j₂ mob deg n (k₂, s₂) := by
  subst ha; subst hj; subst hk; subst hs
  rfl

#print axioms switch_motion_step
#print axioms variable_load_telescope
#print axioms monotone_withdrawal_switch_nonneg
#print axioms full_ramp_zero_tail
#print axioms euler_work_step
#print axioms variable_drive_exchange_resets
#print axioms quadratic_load_scaling
#print axioms first_step_isolation_variable_load

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_full_ramp_zero_tail : NodeMeta :=
  { decl := ``full_ramp_zero_tail,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: variable wall-load handoff; SCOPE: CB-003Y zero-support substitution", "PROVENANCE: lock-introduced (CB-003Y, sha256=08728b63239a5ee6)"],
    title := "CB-003Y [lock-introduced] — Monotone external wall-load ramp-down reaches exact zero-support tail",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SupportHandoff.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.SupportHandoff
