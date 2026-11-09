/-
Rung 0 (the recall's read) — ANSWER HOMEOSTASIS. EACH HIDDEN UNIT HOLDS ITS COUPLING TO THE MOUTH UNDER ONE BOUND. THE
BOUND SURVIVES EVERY WRITE AND EVERY CUT, SO THE READ CERTIFICATE HOLDS AT EVERY TRAINING LENGTH AND AT EVERY DEPTH.

organism.py `answer_bound` κ (DESIGN 11.215): after every learning write (`_write`, after body.py's coupling rules), a
hidden unit `k` whose answer column `C[mouth, k]` has norm above `κ` scales that column, and its mirror row, by
`κ / ‖column‖`. The other changes a unit's answer column sees are the failure cuts and nothing else:
* `weaken_answer`, "directional": `A ← A - t c (c^H A)`, with `c` the produced action's unit code and
  `t = FAILURE_CUT (1 - confidence) h ≤ 1/2`, or `t = 1` where a gate clears;
* "whole": `A ← (1 - t) A`.
The key writes (dynamics.py, filing.py, keys.py) change only the sensory columns.

DESIGN 11.214: as built, each filler item comes (D - 1)/16 times per trial, so the filler slots' answer columns grow
without bound (3.6-8.3 at P208, against about 0.76 for target slots), and the mouth lights them in the recall
(MouthCapture's capture). C1, a scaffold cap of 3 on every slot's block from P160, took L16 106 from 0.810 to 0.997.

WHAT IS PROVEN (kernel-checked; Mathlib and MouthCapture):
* `bound_col_le`: after the bound, every column's norm is at most `κ`. `bound_eq_of_le`: a column already within the
  bound is left exactly as it was. `boundFactor_pos`, `boundFactor_le_one`: the bound only shrinks a column, by a
  positive real factor, so the stored action and its phase are kept.
* `cut_colSq` (exact): on a unit code, the directional cut takes `t (2 - t) |c^H a|²` from a column's squared norm.
  `cut_col_le`: so for `0 ≤ t ≤ 2` it never raises the column. `shrink_col_le`: neither does the whole cut, for
  `0 ≤ t ≤ 2`.
* `keeps_bound_write`, `keeps_bound_cut`, `keeps_bound_shrink`, `keeps_bound_id`: each of the organism's steps keeps
  every column within `κ`. `bounded_forever`: along ANY sequence of such steps, every column stays within `κ` at every
  step. `bounded_any_schedule`: whichever steps write and whichever do not. The number of steps never enters: not the
  training length, and not how often a unit is written per trial (a filler's (D - 1)/16), so not the depth.
* `held_out_every_step` (THE READ CERTIFICATE AT EVERY TRAINING LENGTH): at every step, every unit is held out of every
  recall whose key current, mouth norm and inhibition meet MouthCapture's budget `Hk + κ M ≤ r_th I`.
  `organism_held_out_every_step`: at the organism's measured inputs (κ = 2; winner power at least 7.35, mouth norm at
  most 12, key currents at most 4; `organism_held_out`), every unit of every slot, at every training length.
* `frobSq_le_of_cols`: a block of `n` units, each within `κ`, has squared Frobenius norm at most `n κ²` (two units at
  κ = 2: a block norm of at most 2.83).

SCOPE: the answer couplings' bookkeeping (exact), composed with MouthCapture's steady-state certificate (one unit, no
noise, no transient race). The winner's power, the mouth's norm and the key currents remain measured inputs. Whether
they stay in range at every depth is what the ladder measures (DESIGN 11.215).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MouthCapture

namespace Foundation.Rung0.AnswerHomeostasis

open Foundation.Meta Finset Foundation.Rung0.MouthCapture

variable {W n : ℕ}

/-- The squared norm of unit `k`'s answer column (its couplings to the `W` mouth units). -/
noncomputable def colSq (A : Fin W → Fin n → ℂ) (k : Fin n) : ℝ := ∑ j, ‖A j k‖ ^ 2

theorem colSq_nonneg (A : Fin W → Fin n → ℂ) (k : Fin n) : 0 ≤ colSq A k :=
  Finset.sum_nonneg fun _ _ => by positivity

/-- The factor unit `k` applies under the bound `κ`: 1 within it, `κ / ‖column‖` above it. -/
noncomputable def boundFactor (κ : ℝ) (A : Fin W → Fin n → ℂ) (k : Fin n) : ℝ :=
  if Real.sqrt (colSq A k) ≤ κ then 1 else κ / Real.sqrt (colSq A k)

/-- ANSWER HOMEOSTASIS (organism.py `answer_bound`): every unit scales its own answer column by its own factor. -/
noncomputable def bound (κ : ℝ) (A : Fin W → Fin n → ℂ) : Fin W → Fin n → ℂ :=
  fun j k => (boundFactor κ A k : ℂ) * A j k

/-- Scaling each column by a real factor scales its squared norm by the factor's square. -/
theorem colSq_smul (a : Fin n → ℝ) (A : Fin W → Fin n → ℂ) (k : Fin n) :
    colSq (fun j k => (a k : ℂ) * A j k) k = a k ^ 2 * colSq A k := by
  unfold colSq
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs]

theorem bound_colSq (κ : ℝ) (A : Fin W → Fin n → ℂ) (k : Fin n) :
    colSq (bound κ A) k = boundFactor κ A k ^ 2 * colSq A k :=
  colSq_smul (boundFactor κ A) A k

/-- **AFTER THE BOUND, EVERY COLUMN IS WITHIN `κ`.** -/
theorem bound_col_le {κ : ℝ} (hκ : 0 ≤ κ) (A : Fin W → Fin n → ℂ) (k : Fin n) :
    Real.sqrt (colSq (bound κ A) k) ≤ κ := by
  rw [bound_colSq]
  unfold boundFactor
  split_ifs with h
  · simpa using h
  · push Not at h
    have hs : 0 < Real.sqrt (colSq A k) := lt_of_le_of_lt hκ h
    have hc : 0 < colSq A k := Real.sqrt_pos.mp hs
    have hsq : Real.sqrt (colSq A k) ^ 2 = colSq A k := Real.sq_sqrt (colSq_nonneg A k)
    rw [div_pow, hsq, div_mul_cancel₀ _ hc.ne', Real.sqrt_sq hκ]

/-- A column already within the bound is left exactly as it was. -/
theorem bound_eq_of_le {κ : ℝ} (A : Fin W → Fin n → ℂ) (k : Fin n) (h : Real.sqrt (colSq A k) ≤ κ) (j : Fin W) :
    bound κ A j k = A j k := by
  simp [bound, boundFactor, h]

/-- The bound's factor is positive: it never flips or erases a column. -/
theorem boundFactor_pos {κ : ℝ} (hκ : 0 < κ) (A : Fin W → Fin n → ℂ) (k : Fin n) : 0 < boundFactor κ A k := by
  unfold boundFactor
  split_ifs with h
  · exact one_pos
  · push Not at h
    exact div_pos hκ (lt_trans hκ h)

/-- The bound's factor is at most 1: it only shrinks. -/
theorem boundFactor_le_one {κ : ℝ} (hκ : 0 ≤ κ) (A : Fin W → Fin n → ℂ) (k : Fin n) : boundFactor κ A k ≤ 1 := by
  unfold boundFactor
  split_ifs with h
  · exact le_rfl
  · push Not at h
    rw [div_le_one (lt_of_le_of_lt hκ h)]
    exact h.le

/-- The overlap of unit `k`'s answer column with an action code `c`: `c^H a`. -/
noncomputable def overlap (c : Fin W → ℂ) (A : Fin W → Fin n → ℂ) (k : Fin n) : ℂ := ∑ i, star (c i) * A i k

/-- THE DIRECTIONAL CUT (organism.py `weaken_answer`, failure_write "directional"): `A ← A - t c (c^H A)`. -/
noncomputable def cut (t : ℝ) (c : Fin W → ℂ) (A : Fin W → Fin n → ℂ) : Fin W → Fin n → ℂ :=
  fun j k => A j k - (t : ℂ) * c j * overlap c A k

/-- **THE CUT'S EXACT EFFECT ON A COLUMN.** On a unit code it takes `t (2 - t) |c^H a|²` from the squared norm. -/
theorem cut_colSq (t : ℝ) (c : Fin W → ℂ) (hc : ∑ j, ‖c j‖ ^ 2 = 1) (A : Fin W → Fin n → ℂ) (k : Fin n) :
    colSq (cut t c A) k = colSq A k - t * (2 - t) * ‖overlap c A k‖ ^ 2 := by
  set s := overlap c A k with hs
  have hterm : ∀ j, ‖A j k - (t : ℂ) * c j * s‖ ^ 2
      = ‖A j k‖ ^ 2 - 2 * t * (A j k * (starRingEnd ℂ) (c j) * (starRingEnd ℂ) s).re
        + t ^ 2 * (‖c j‖ ^ 2 * ‖s‖ ^ 2) := by
    intro j
    rw [← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq,
      ← Complex.normSq_eq_norm_sq, Complex.normSq_sub, Complex.normSq_mul, Complex.normSq_mul, Complex.normSq_ofReal]
    have hre : (A j k * (starRingEnd ℂ) ((t : ℂ) * c j * s)).re
        = t * (A j k * (starRingEnd ℂ) (c j) * (starRingEnd ℂ) s).re := by
      rw [map_mul, map_mul, Complex.conj_ofReal]
      have : A j k * ((t : ℂ) * (starRingEnd ℂ) (c j) * (starRingEnd ℂ) s)
          = (t : ℂ) * (A j k * (starRingEnd ℂ) (c j) * (starRingEnd ℂ) s) := by ring
      rw [this, Complex.re_ofReal_mul]
    rw [hre]
    ring
  have hsum : ∑ j, (A j k * (starRingEnd ℂ) (c j) * (starRingEnd ℂ) s).re = ‖s‖ ^ 2 := by
    rw [← Complex.re_sum]
    have h1 : ∑ j, A j k * (starRingEnd ℂ) (c j) * (starRingEnd ℂ) s = s * (starRingEnd ℂ) s := by
      rw [← Finset.sum_mul, hs]
      congr 1
      unfold overlap
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [Complex.star_def]
      ring
    rw [h1, Complex.mul_conj, Complex.ofReal_re, Complex.normSq_eq_norm_sq]
  have hcut : ∀ j, cut t c A j k = A j k - (t : ℂ) * c j * s := fun j => rfl
  unfold colSq
  simp_rw [hcut, hterm]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hsum, ← Finset.mul_sum, ← Finset.sum_mul, hc]
  ring

/-- **THE CUT NEVER RAISES A COLUMN** (for `0 ≤ t ≤ 2`; the organism's cuts have `t ≤ 1`). -/
theorem cut_col_le {t : ℝ} (ht0 : 0 ≤ t) (ht2 : t ≤ 2) (c : Fin W → ℂ) (hc : ∑ j, ‖c j‖ ^ 2 = 1)
    (A : Fin W → Fin n → ℂ) (k : Fin n) : Real.sqrt (colSq (cut t c A) k) ≤ Real.sqrt (colSq A k) := by
  apply Real.sqrt_le_sqrt
  rw [cut_colSq t c hc A k]
  have : 0 ≤ t * (2 - t) * ‖overlap c A k‖ ^ 2 :=
    mul_nonneg (mul_nonneg ht0 (by linarith)) (by positivity)
  linarith

/-- THE WHOLE CUT (organism.py `weaken_answer`, failure_write "whole"): `A ← (1 - t) A`. -/
noncomputable def shrink (t : ℝ) (A : Fin W → Fin n → ℂ) : Fin W → Fin n → ℂ :=
  fun j k => ((1 - t : ℝ) : ℂ) * A j k

theorem shrink_col_le {t : ℝ} (ht0 : 0 ≤ t) (ht2 : t ≤ 2) (A : Fin W → Fin n → ℂ) (k : Fin n) :
    Real.sqrt (colSq (shrink t A) k) ≤ Real.sqrt (colSq A k) := by
  apply Real.sqrt_le_sqrt
  have h := colSq_smul (fun _ => 1 - t) A k
  have hs : colSq (shrink t A) k = (1 - t) ^ 2 * colSq A k := h
  rw [hs]
  have h1 : (1 - t) ^ 2 ≤ 1 := by nlinarith
  nlinarith [colSq_nonneg A k]

/-- A step keeps the bound `κ` if it takes blocks whose columns are all within `κ` to blocks whose columns are all
within `κ`. -/
def KeepsBound (κ : ℝ) (f : (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ)) : Prop :=
  ∀ A, (∀ k, Real.sqrt (colSq A k) ≤ κ) → ∀ k, Real.sqrt (colSq (f A) k) ≤ κ

/-- A learning write `g` (any change at all), followed by the bound, keeps the bound. -/
theorem keeps_bound_write {κ : ℝ} (hκ : 0 ≤ κ) (g : (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ)) :
    KeepsBound κ (fun A => bound κ (g A)) :=
  fun A _ k => bound_col_le hκ (g A) k

/-- A directional cut keeps the bound. -/
theorem keeps_bound_cut {κ t : ℝ} (ht0 : 0 ≤ t) (ht2 : t ≤ 2) (c : Fin W → ℂ) (hc : ∑ j, ‖c j‖ ^ 2 = 1) :
    KeepsBound κ (cut (n := n) t c) :=
  fun A hA k => (cut_col_le ht0 ht2 c hc A k).trans (hA k)

/-- A whole cut keeps the bound. -/
theorem keeps_bound_shrink {κ t : ℝ} (ht0 : 0 ≤ t) (ht2 : t ≤ 2) : KeepsBound κ (shrink (W := W) (n := n) t) :=
  fun A hA k => (shrink_col_le ht0 ht2 A k).trans (hA k)

/-- A step that leaves the block alone (a write elsewhere, a key write) keeps the bound. -/
theorem keeps_bound_id {κ : ℝ} : KeepsBound κ (id : (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ)) :=
  fun _ hA k => hA k

/-- The block after `N` steps. -/
def traj (steps : ℕ → (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ)) (A0 : Fin W → Fin n → ℂ) :
    ℕ → (Fin W → Fin n → ℂ)
  | 0 => A0
  | N + 1 => steps N (traj steps A0 N)

/-- **BOUNDED FOREVER.** Along any sequence of steps that each keep the bound, every column stays within `κ` at every
step. -/
theorem bounded_forever {κ : ℝ} (steps : ℕ → (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ))
    (hsteps : ∀ i, KeepsBound κ (steps i)) (A0 : Fin W → Fin n → ℂ) (h0 : ∀ k, Real.sqrt (colSq A0 k) ≤ κ) :
    ∀ N k, Real.sqrt (colSq (traj steps A0 N) k) ≤ κ := by
  intro N
  induction N with
  | zero => exact h0
  | succ N ih => exact hsteps N _ ih

/-- **ANY SCHEDULE.** Whichever steps write (each write followed by the bound) and whichever leave the block alone,
every column stays within `κ`: how often a unit is written (per trial, or in all) never enters. -/
theorem bounded_any_schedule {κ : ℝ} (hκ : 0 ≤ κ) (σ : ℕ → Bool)
    (g : ℕ → (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ)) (A0 : Fin W → Fin n → ℂ)
    (h0 : ∀ k, Real.sqrt (colSq A0 k) ≤ κ) :
    ∀ N k, Real.sqrt (colSq (traj (fun i A => if σ i then bound κ (g i A) else A) A0 N) k) ≤ κ := by
  refine bounded_forever _ (fun i A hA k => ?_) A0 h0
  by_cases h : σ i
  · simp only [h, if_true]
    exact bound_col_le hκ _ k
  · simp only [h]
    exact hA k

/-- **THE READ CERTIFICATE AT EVERY TRAINING LENGTH.** At every step of any sequence that keeps the bound `κ`, every
unit is held out of every recall whose key current, mouth norm and inhibition meet `Hk + κ M ≤ r_th I`. -/
theorem held_out_every_step {κ I rt r M Hk : ℝ} (steps : ℕ → (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ))
    (hsteps : ∀ i, KeepsBound κ (steps i)) (A0 : Fin W → Fin n → ℂ) (h0 : ∀ k, Real.sqrt (colSq A0 k) ≤ κ)
    (N : ℕ) (k : Fin n) (m : Fin W → ℂ) (key : ℂ)
    (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive (traj steps A0 N) m k‖ = DrivenLighting.phi I r) (hκ : 0 ≤ κ)
    (hM : Real.sqrt (powerSq m) ≤ M) (hkey : ‖key‖ ≤ Hk) (hbudget : Hk + κ * M ≤ rt * I) : r ≤ rt :=
  column_capped_held_out (traj steps A0 N) m k key hI hrt0 hrt hr hss hκ (bounded_forever steps hsteps A0 h0 N k) hM
    hkey hbudget

/-- **THE ORGANISM'S READ, CERTIFIED AT EVERY TRAINING LENGTH.** With the bound at 2 (organism.py `answer_bound` 2.0)
and the organism's measured inputs (winner power at least 7.35, mouth norm at most 12, key currents at most 4), every
unit of every slot is held out of every such recall, at every step. -/
theorem organism_held_out_every_step {P r rt : ℝ} (steps : ℕ → (Fin W → Fin n → ℂ) → (Fin W → Fin n → ℂ))
    (hsteps : ∀ i, KeepsBound 2 (steps i)) (A0 : Fin W → Fin n → ℂ) (h0 : ∀ k, Real.sqrt (colSq A0 k) ≤ 2)
    (N : ℕ) (k : Fin n) (m : Fin W → ℂ) (key : ℂ)
    (hP : 735 / 100 ≤ P) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive (traj steps A0 N) m k‖ = DrivenLighting.phi (winnerInhibition P (2 * (526 / 1000) ^ 2)) r)
    (hM : Real.sqrt (powerSq m) ≤ 12) (hkey : ‖key‖ ≤ 4) : r ≤ rt :=
  organism_held_out (traj steps A0 N) m k key hP hrt0 hrt hr hss (bounded_forever steps hsteps A0 h0 N k) hM hkey

/-- A block of `n` units, each within `κ`, has squared Frobenius norm at most `n κ²`. -/
theorem frobSq_le_of_cols {κ : ℝ} (A : Fin W → Fin n → ℂ) (h : ∀ k, colSq A k ≤ κ ^ 2) : frobSq A ≤ n * κ ^ 2 := by
  unfold frobSq
  rw [Finset.sum_comm]
  calc ∑ k, ∑ j, ‖A j k‖ ^ 2 = ∑ k, colSq A k := rfl
    _ ≤ ∑ _k : Fin n, κ ^ 2 := Finset.sum_le_sum fun k _ => h k
    _ = n * κ ^ 2 := by simp

/-! ## Bounded theorem-graph surface -/

def node_bound_col_le : NodeMeta :=
  { decl := ``bound_col_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Answer homeostasis: after each unit scales its answer column down to kappa when above it, every column's norm is at most kappa",
    paper := "AnswerHomeostasis.lean" }

def node_cut_colSq : NodeMeta :=
  { decl := ``cut_colSq, rung := 0, kind := .proven, root := .mathematics,
    title := "The directional cut A - t c (c^H A) on a unit code takes exactly t (2 - t) |c^H a|^2 from a column's squared norm",
    paper := "AnswerHomeostasis.lean" }

def node_cut_col_le : NodeMeta :=
  { decl := ``cut_col_le, rung := 0, kind := .proven, root := .mathematics,
    title := "For 0 <= t <= 2 the directional cut never raises an answer column's norm",
    paper := "AnswerHomeostasis.lean" }

def node_bounded_forever : NodeMeta :=
  { decl := ``bounded_forever, rung := 0, kind := .proven, root := .mathematics,
    title := "Along any sequence of steps that each keep every column within kappa, every column stays within kappa at every step: the number of steps never enters",
    paper := "AnswerHomeostasis.lean" }

def node_bounded_any_schedule : NodeMeta :=
  { decl := ``bounded_any_schedule, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism.py answer_bound (DESIGN 11.215): the bound acts after every learning write (_write, after the coupling rules); weaken_answer's cuts have t <= 1; the key writes (dynamics.py, filing.py, keys.py) change only the sensory columns"],
    title := "With the bound after every learning write, every answer column stays within kappa whichever steps write: however often a unit is written per trial, so at every depth",
    paper := "AnswerHomeostasis.lean; v15/DESIGN.md 11.215" }

def node_held_out_every_step : NodeMeta :=
  { decl := ``held_out_every_step, rung := 0, kind := .proven, root := .mathematics,
    title := "The read certificate at every training length: at every step of a sequence that keeps the bound, every unit is held out of every recall meeting Hk + kappa M <= r_th I",
    paper := "AnswerHomeostasis.lean; MouthCapture.lean" }

def node_organism_held_out_every_step : NodeMeta :=
  { decl := ``organism_held_out_every_step, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism.py answer_bound 2.0 (DESIGN 11.215): the bound after every learning write; weaken_answer's cuts have t <= 1",
                "receipt: DESIGN 11.214 recall trace of C1's trained organism: winner power at least 7.35 through 95% of recalls, mouth norm at most 11.92; key_currents.py: filler key currents at most 4"],
    title := "With answer homeostasis at 2 and the organism's measured winner power, mouth norm and key currents, no slot unit can be lit by the mouth at any training length",
    paper := "AnswerHomeostasis.lean; MouthCapture.lean; v15/DESIGN.md 11.215" }

def node_frobSq_le_of_cols : NodeMeta :=
  { decl := ``frobSq_le_of_cols, rung := 0, kind := .proven, root := .mathematics,
    title := "A block of n units each within kappa has squared Frobenius norm at most n kappa^2",
    paper := "AnswerHomeostasis.lean" }

end Foundation.Rung0.AnswerHomeostasis
