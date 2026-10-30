/-
Rung 0 (a substrate design, stated over its own representation) — DEPRESSING THE RECENT STRIKES BY A FACTOR d
STRETCHES THE BELL BANK'S READABLE DEPTH BY THE ORDER d^(-1/a), FROM BOTH SIDES, UP TO CONSTANTS.

BankReadingHorizon proves that when the whole reading is normalized, the oldest of D items is drowned by the D - 1
more recent ones: under the reading kernel t^(-a) its share of the reading's power is at most D^(-2a). Tonight's
experiment d373 tests strike depression (StrikeDepression.lean): the shared filler items recur often, so their slots
rest at a lower resource and strike more quietly (measured: filler slots rest at resource 0.26 against 0.44 for
context slots, an amplitude contrast d ≈ 0.59). THE MODEL: the D - 1 recent items are read at d times the oldest
item's amplitude (`d ∈ (0, 1]`), so the oldest item's share of the normalized reading's power is
  `shareD k d D = k(D)² / (k(D)² + d² ∑_{t=1}^{D-1} k(t)²)`.
Only the contrast matters (`two_level_share_eq_shareD`: reading the oldest at amplitude `u` and the recent items at `w`
gives exactly `shareD k (w/u) D`), so d is the ratio 0.26/0.44, whatever the context slot's own depression.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `shareD_one`: `d = 1` is the undepressed share `k(D)²/∑_{t=1}^{D} k(t)²` (BankReadingHorizon.share).
* `shareD_antitoneOn`, `shareD_strictAntiOn`: deeper depression (smaller `d ≥ 0`) never lowers the oldest item's share,
  and raises it strictly when the oldest is read and the recent items carry power.
* `shareD_tendsto_one`: as `d → 0` the share tends to 1 (the oldest item alone fills the reading).
* `recentPower_powKernel_le`: for `a > 1/2` the recent items' total power under `t^(-a)` is at most
  `c_a = 2a/(2a - 1)`, whatever `D` (the summable side of BankReadingHorizon's trade).
* `shareD_powKernel_ge`: hence `shareD ≥ D^(-2a)/(D^(-2a) + d² c_a)` for `a > 1/2`; `shareD_powKernel_le`: and since
  the most recent item alone carries power 1, `shareD ≤ D^(-2a)/(D^(-2a) + d²)` for `D ≥ 2` (any `a`).
* `readable_of_rpow_le`, `readable_of_le_horizon` (THE DEPRESSED HORIZON, SUFFICIENT): for `a > 1/2`, `0 < B < 1`,
  `d > 0`, every depth with `D^(2a) ≤ (1 - B)/(B d² c_a)`, in particular every
  `1 ≤ D ≤ ((1 - B)/(B c_a))^(1/(2a)) · d^(-1/a)`, is readable (`shareD ≥ B`).
* `rpow_le_of_readable`, `le_horizon_of_readable`, `not_readable_of_gt` (NECESSARY): for any `a > 0`, a readable
  depth `D ≥ 2` has `D^(2a) ≤ (1 - B)/(B d²)`, i.e. `D ≤ ((1 - B)/B)^(1/(2a)) · d^(-1/a)`; deeper is not readable.
* `depressed_horizon`: both at once: depression by `d` multiplies the readable depth by exactly the order `d^(-1/a)`;
  the two constants differ by the factor `c_a^(1/(2a))` (`√2` at `a = 1`, `3^(2/3) ≈ 2.08` at `a = 3/4`).
* THE ORGANISM, at the readability line `B = 1/25` with `d = 3/5` (the measured contrast 0.59), kernel `t^(-a)`:
  - `loss_channel_undepressed` (`a = 1`, `d = 1`): every `D ≤ 3` is readable; a readable `D` has `D ≤ 4` (d369's
    horizon was 4);
  - `loss_channel_depressed` (`a = 1`, `d = 3/5`): every `D ≤ 5` is readable; a readable `D` has `D ≤ 8`;
  - `S75_undepressed` (`a = 3/4`, `d = 1`): every `D ≤ 4` is readable; a readable `D` has `D ≤ 8`;
  - `S75_depressed` (`a = 3/4`, `d = 3/5`): every `D ≤ 7` is readable; a readable `D` has `D ≤ 16`.
  (Direct computation of this kernel puts the exact horizons at 4, 6, 5 and 10: inside each bracket.)

SCOPE (what is NOT shown): the idealized kernel `t^(-a)` (BankReadingHorizon's bridge shows the bank's own kernel obeys
it within constants); one uniform contrast `d` on every recent item and none among them (in d373 each slot's
depression depends on how often its item recurs); no noise; no learning; how the depression arises is
StrikeDepression.lean's resource cycle, not modelled here. The lower bound needs `a > 1/2` (for `a ≤ 1/2` the recent
power grows with `D`, BankReadingHorizon's C2, and the readable depth is no longer a power of `d` alone).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.DepressedReading

open Foundation.Meta
open Filter
open scoped Topology

/-! ## The depressed share -/

/-- The reading power of the `D - 1` most recent items: `∑_{t=1}^{D-1} k(t)²`. -/
noncomputable def recentPower (k : ℕ → ℝ) (D : ℕ) : ℝ := ∑ t ∈ Finset.Ico 1 D, k t ^ 2

/-- The oldest of `D` items' share of the normalized reading's power when the `D - 1` more recent items are read at
`d` times their amplitude: `k(D)² / (k(D)² + d² ∑_{t=1}^{D-1} k(t)²)`. -/
noncomputable def shareD (k : ℕ → ℝ) (d : ℝ) (D : ℕ) : ℝ := k D ^ 2 / (k D ^ 2 + d ^ 2 * recentPower k D)

/-- The undepressed share `k(D)² / ∑_{t=1}^{D} k(t)²` (BankReadingHorizon.share, restated here because that file is not
built in the compile mirror). -/
noncomputable def undepressedShare (k : ℕ → ℝ) (D : ℕ) : ℝ := k D ^ 2 / ∑ t ∈ Finset.Icc 1 D, k t ^ 2

theorem recentPower_nonneg (k : ℕ → ℝ) (D : ℕ) : 0 ≤ recentPower k D :=
  Finset.sum_nonneg (fun _ _ => sq_nonneg _)

/-- **NO DEPRESSION IS THE PLAIN SHARE.** At `d = 1` the depressed share is the undepressed one. -/
theorem shareD_one (k : ℕ → ℝ) {D : ℕ} (hD : 1 ≤ D) : shareD k 1 D = undepressedShare k D := by
  unfold shareD undepressedShare recentPower
  rw [← Finset.Ico_add_one_right_eq_Icc, Finset.sum_Ico_succ_top hD, one_pow, one_mul, add_comm]

/-- Scaling the recent items' amplitudes scales their power by the square. -/
theorem recentPower_smul (c : ℝ) (k : ℕ → ℝ) (D : ℕ) :
    recentPower (fun t => c * k t) D = c ^ 2 * recentPower k D := by
  unfold recentPower
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun t _ => by ring)

/-- **ONLY THE CONTRAST MATTERS.** Reading the oldest item at amplitude `u ≠ 0` and the recent items at amplitude `w`
gives exactly the depressed share with `d = w/u`. -/
theorem two_level_share_eq_shareD {u : ℝ} (hu : u ≠ 0) (w : ℝ) (k : ℕ → ℝ) (D : ℕ) :
    (u * k D) ^ 2 / ((u * k D) ^ 2 + recentPower (fun t => w * k t) D) = shareD k (w / u) D := by
  unfold shareD
  have hu2 : u ^ 2 ≠ 0 := pow_ne_zero 2 hu
  have e : u ^ 2 * (k D ^ 2 + (w / u) ^ 2 * recentPower k D) =
      u ^ 2 * k D ^ 2 + w ^ 2 * recentPower k D := by
    rw [div_pow, mul_add, ← mul_assoc, mul_div_cancel₀ _ hu2]
  rw [recentPower_smul, mul_pow, ← e, mul_div_mul_left _ _ hu2]

/-- **DEPRESSION NEVER HURTS THE OLDEST.** The depressed share is non-increasing in `d ≥ 0`: the deeper the recent items
are depressed, the larger the oldest item's share. -/
theorem shareD_antitoneOn (k : ℕ → ℝ) (D : ℕ) : AntitoneOn (fun d => shareD k d D) (Set.Ici 0) := by
  intro d₁ hd₁ d₂ _ h12
  have hd₁' : (0 : ℝ) ≤ d₁ := hd₁
  simp only [shareD]
  have hR := recentPower_nonneg k D
  have hsq : d₁ ^ 2 ≤ d₂ ^ 2 := pow_le_pow_left₀ hd₁' h12 2
  have hden : k D ^ 2 + d₁ ^ 2 * recentPower k D ≤ k D ^ 2 + d₂ ^ 2 * recentPower k D := by
    have := mul_le_mul_of_nonneg_right hsq hR
    linarith
  rcases eq_or_lt_of_le (sq_nonneg (k D)) with h0 | hpos
  · rw [← h0, zero_div, zero_div]
  · have hden0 : 0 < k D ^ 2 + d₁ ^ 2 * recentPower k D := by
      have := mul_nonneg (sq_nonneg d₁) hR
      linarith
    exact div_le_div_of_nonneg_left hpos.le hden0 hden

/-- **STRICTLY, WHEN THERE IS ANYTHING TO DEPRESS.** If the oldest item is read (`k D ≠ 0`) and the recent items carry
power, the depressed share is strictly decreasing in `d ≥ 0`. -/
theorem shareD_strictAntiOn {k : ℕ → ℝ} {D : ℕ} (hk : k D ≠ 0) (hR : 0 < recentPower k D) :
    StrictAntiOn (fun d => shareD k d D) (Set.Ici 0) := by
  intro d₁ hd₁ d₂ _ h12
  have hd₁' : (0 : ℝ) ≤ d₁ := hd₁
  simp only [shareD]
  have hk2 : 0 < k D ^ 2 := lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 hk))
  have hsq : d₁ ^ 2 < d₂ ^ 2 := by nlinarith
  have hden : k D ^ 2 + d₁ ^ 2 * recentPower k D < k D ^ 2 + d₂ ^ 2 * recentPower k D := by
    have := mul_lt_mul_of_pos_right hsq hR
    linarith
  have hden0 : 0 < k D ^ 2 + d₁ ^ 2 * recentPower k D := by
    have := mul_nonneg (sq_nonneg d₁) hR.le
    linarith
  exact div_lt_div_of_pos_left hk2 hden0 hden

/-- **FULL DEPRESSION LEAVES THE OLDEST ALONE.** As `d → 0` the oldest item's share tends to 1 (when it is read). -/
theorem shareD_tendsto_one (k : ℕ → ℝ) {D : ℕ} (hk : k D ≠ 0) :
    Tendsto (fun d => shareD k d D) (𝓝 0) (𝓝 1) := by
  have hk2 : k D ^ 2 ≠ 0 := pow_ne_zero 2 hk
  have hc : Continuous (fun d : ℝ => k D ^ 2 + d ^ 2 * recentPower k D) := by fun_prop
  have hden0 : k D ^ 2 + (0 : ℝ) ^ 2 * recentPower k D ≠ 0 := by
    rw [zero_pow two_ne_zero, zero_mul, add_zero]
    exact hk2
  have hnum : Tendsto (fun _ : ℝ => k D ^ 2) (𝓝 0) (𝓝 (k D ^ 2)) := tendsto_const_nhds
  have h : Tendsto (fun d => shareD k d D) (𝓝 0)
      (𝓝 (k D ^ 2 / (k D ^ 2 + (0 : ℝ) ^ 2 * recentPower k D))) :=
    hnum.div (hc.tendsto 0) hden0
  have hval : k D ^ 2 / (k D ^ 2 + (0 : ℝ) ^ 2 * recentPower k D) = 1 := by
    rw [zero_pow two_ne_zero, zero_mul, add_zero, div_self hk2]
  rwa [hval] at h

/-! ## The power-law kernel -/

/-- The power-law reading kernel: the item `t` presentations back is read at amplitude `t^(-a)`. -/
noncomputable def powKernel (a : ℝ) (t : ℕ) : ℝ := (t : ℝ) ^ (-a)

theorem powKernel_sq (a : ℝ) (t : ℕ) : powKernel a t ^ 2 = (t : ℝ) ^ (-(2 * a)) := by
  unfold powKernel
  rw [← Real.rpow_mul_natCast (Nat.cast_nonneg t)]
  congr 1
  push_cast
  ring

/-- The bound on the recent items' power above the critical exponent: `c_a = 2a/(2a - 1)`. -/
noncomputable def cA (a : ℝ) : ℝ := 2 * a / (2 * a - 1)

theorem cA_pos {a : ℝ} (ha : 1 / 2 < a) : 0 < cA a := div_pos (by linarith) (by linarith)

/-- A tangent-line bound: for `x > 0` and `s ≥ 0`, `1 + s (1 - x) ≤ x^(-s)` (restated from BankReadingHorizon). -/
theorem tangent_le_rpow_neg {x s : ℝ} (hx : 0 < x) (hs : 0 ≤ s) : 1 + s * (1 - x) ≤ x ^ (-s) := by
  rw [Real.rpow_def_of_pos hx]
  have h1 := Real.add_one_le_exp (Real.log x * -s)
  have h2 : s * Real.log x ≤ s * (x - 1) := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos hx) hs
  linarith

/-- The discrete step above the critical exponent: for `p > 1` and `t > 1`,
`(p - 1) t^(-p) ≤ (t-1)^(1-p) - t^(1-p)` (restated from BankReadingHorizon). -/
theorem step_above_critical {p t : ℝ} (hp : 1 < p) (ht : 1 < t) :
    (p - 1) * t ^ (-p) ≤ (t - 1) ^ (1 - p) - t ^ (1 - p) := by
  have ht0 : 0 < t := by linarith
  have htne : t ≠ 0 := ht0.ne'
  have hx : 0 < (t - 1) / t := div_pos (by linarith) ht0
  have hB := tangent_le_rpow_neg hx (s := p - 1) (by linarith)
  have hprod : t * ((t - 1) / t) = t - 1 := mul_div_cancel₀ (t - 1) htne
  have h1 : (t - 1) ^ (1 - p) = t ^ (1 - p) * ((t - 1) / t) ^ (-(p - 1)) := by
    rw [show -(p - 1) = 1 - p by ring, ← Real.mul_rpow ht0.le hx.le, hprod]
  have h2 : t ^ (-p) = t ^ (1 - p) / t := by
    rw [← Real.rpow_sub_one htne]
    congr 1
    ring
  have hxt : 1 - (t - 1) / t = 1 / t := by
    rw [sub_div, div_self htne]
    ring
  have htq : 0 < t ^ (1 - p) := Real.rpow_pos_of_pos ht0 _
  rw [h1, h2]
  have key := mul_le_mul_of_nonneg_left hB htq.le
  rw [hxt] at key
  calc (p - 1) * (t ^ (1 - p) / t) = t ^ (1 - p) * (1 + (p - 1) * (1 / t)) - t ^ (1 - p) := by ring
    _ ≤ t ^ (1 - p) * ((t - 1) / t) ^ (-(p - 1)) - t ^ (1 - p) := sub_le_sub_right key _

/-- The sum bound above the critical exponent: for `p > 1`, `(∑_{n=1}^{N} n^(-p)) (p - 1) ≤ p - N^(1-p)` (restated
from BankReadingHorizon). -/
theorem sum_rpow_neg_mul_le_above {p : ℝ} (hp : 1 < p) (N : ℕ) :
    (∑ n ∈ Finset.Icc 1 N, (n : ℝ) ^ (-p)) * (p - 1) ≤ p - (N : ℝ) ^ (1 - p) := by
  have hq : (1 : ℝ) - p ≠ 0 := (by linarith : (1 : ℝ) - p < 0).ne
  induction N with
  | zero =>
    simp [Real.zero_rpow hq]
    linarith
  | succ n ih =>
    rw [Finset.sum_Icc_succ_top (by omega)]
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp
    · have ht : (1 : ℝ) < ((n + 1 : ℕ) : ℝ) := by exact_mod_cast Nat.lt_succ_of_le hn
      have hstep := step_above_critical hp ht
      have hcast : ((n + 1 : ℕ) : ℝ) - 1 = (n : ℝ) := by push_cast; ring
      rw [hcast] at hstep
      linarith

/-- **ABOVE CRITICAL THE RECENT ITEMS' POWER IS BOUNDED.** For `a > 1/2`, the `D - 1` recent items hold total power at
most `c_a = 2a/(2a - 1)` under the kernel `t^(-a)`, whatever `D`. -/
theorem recentPower_powKernel_le {a : ℝ} (ha : 1 / 2 < a) (D : ℕ) : recentPower (powKernel a) D ≤ cA a := by
  have hp : 1 < 2 * a := by linarith
  unfold recentPower
  simp_rw [powKernel_sq]
  rcases D with _ | n
  · rw [Finset.Ico_eq_empty_of_le (by norm_num), Finset.sum_empty]
    exact (cA_pos ha).le
  · rw [Finset.Ico_add_one_right_eq_Icc]
    have h := sum_rpow_neg_mul_le_above hp n
    have hn : 0 ≤ (n : ℝ) ^ (1 - 2 * a) := Real.rpow_nonneg (Nat.cast_nonneg n) _
    unfold cA
    rw [le_div_iff₀ (by linarith)]
    linarith

/-- The most recent item alone carries reading power `1`, so for `D ≥ 2` the recent power is at least `1`. -/
theorem one_le_recentPower_powKernel (a : ℝ) {D : ℕ} (hD : 2 ≤ D) : 1 ≤ recentPower (powKernel a) D := by
  unfold recentPower
  have h1 : (1 : ℕ) ∈ Finset.Ico 1 D := Finset.mem_Ico.mpr ⟨le_rfl, by omega⟩
  have hf1 : powKernel a 1 ^ 2 = 1 := by simp [powKernel]
  calc (1 : ℝ) = powKernel a 1 ^ 2 := hf1.symm
    _ ≤ ∑ t ∈ Finset.Ico 1 D, powKernel a t ^ 2 :=
        Finset.single_le_sum (f := fun t => powKernel a t ^ 2) (fun t _ => sq_nonneg _) h1

/-- **THE DEPRESSED SHARE FROM BELOW.** For `a > 1/2` and `D ≥ 1`:
`shareD ≥ D^(-2a)/(D^(-2a) + d² c_a)`. -/
theorem shareD_powKernel_ge {a : ℝ} (ha : 1 / 2 < a) (d : ℝ) {D : ℕ} (hD : 1 ≤ D) :
    (D : ℝ) ^ (-(2 * a)) / ((D : ℝ) ^ (-(2 * a)) + d ^ 2 * cA a) ≤ shareD (powKernel a) d D := by
  unfold shareD
  rw [powKernel_sq a D]
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hx : 0 < (D : ℝ) ^ (-(2 * a)) := Real.rpow_pos_of_pos hDr _
  have hR := recentPower_powKernel_le ha D
  have hR0 := recentPower_nonneg (powKernel a) D
  have hd2 := sq_nonneg d
  have hden0 : 0 < (D : ℝ) ^ (-(2 * a)) + d ^ 2 * recentPower (powKernel a) D := by
    have := mul_nonneg hd2 hR0
    linarith
  refine div_le_div_of_nonneg_left hx.le hden0 ?_
  have := mul_le_mul_of_nonneg_left hR hd2
  linarith

/-- **THE DEPRESSED SHARE FROM ABOVE.** For any `a` and `D ≥ 2`, the most recent item alone carries power 1, so
`shareD ≤ D^(-2a)/(D^(-2a) + d²)`. -/
theorem shareD_powKernel_le (a d : ℝ) {D : ℕ} (hD : 2 ≤ D) :
    shareD (powKernel a) d D ≤ (D : ℝ) ^ (-(2 * a)) / ((D : ℝ) ^ (-(2 * a)) + d ^ 2) := by
  unfold shareD
  rw [powKernel_sq a D]
  have hDr : (0 : ℝ) < D := by exact_mod_cast (by omega : 0 < D)
  have hx : 0 < (D : ℝ) ^ (-(2 * a)) := Real.rpow_pos_of_pos hDr _
  have hR := one_le_recentPower_powKernel a hD
  have hd2 := sq_nonneg d
  have hden0 : 0 < (D : ℝ) ^ (-(2 * a)) + d ^ 2 := by linarith
  refine div_le_div_of_nonneg_left hx.le hden0 ?_
  have := mul_le_mul_of_nonneg_left hR hd2
  linarith

/-! ## The depressed horizon -/

/-- **THE DEPRESSED HORIZON, SUFFICIENT FORM.** For `a > 1/2`, `B > 0`, `d > 0` and `D ≥ 1`: if
`D^(2a) ≤ (1 - B)/(B d² c_a)` then the oldest of `D` items is readable, `shareD ≥ B`. -/
theorem readable_of_rpow_le {a B d : ℝ} (ha : 1 / 2 < a) (hB : 0 < B) (hd : 0 < d) {D : ℕ} (hD : 1 ≤ D)
    (h : (D : ℝ) ^ (2 * a) ≤ (1 - B) / (B * d ^ 2 * cA a)) : B ≤ shareD (powKernel a) d D := by
  refine le_trans ?_ (shareD_powKernel_ge ha d hD)
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hc := cA_pos ha
  have hy : 0 < (D : ℝ) ^ (2 * a) := Real.rpow_pos_of_pos hDr _
  have hx : 0 < (D : ℝ) ^ (-(2 * a)) := Real.rpow_pos_of_pos hDr _
  have hxy : (D : ℝ) ^ (-(2 * a)) * (D : ℝ) ^ (2 * a) = 1 := by
    rw [Real.rpow_neg hDr.le, inv_mul_cancel₀ hy.ne']
  have hBdc : 0 < B * d ^ 2 * cA a := mul_pos (mul_pos hB (pow_pos hd 2)) hc
  rw [le_div_iff₀ hBdc] at h
  have hden : 0 < (D : ℝ) ^ (-(2 * a)) + d ^ 2 * cA a := by
    have := mul_nonneg (sq_nonneg d) hc.le
    linarith
  rw [le_div_iff₀ hden]
  have h1 := mul_le_mul_of_nonneg_left h hx.le
  have h2 : (D : ℝ) ^ (-(2 * a)) * ((D : ℝ) ^ (2 * a) * (B * d ^ 2 * cA a)) = B * d ^ 2 * cA a := by
    rw [← mul_assoc, hxy, one_mul]
  linarith

/-- **THE DEPRESSED HORIZON, NECESSARY FORM.** For any `a`, `B > 0`, `d > 0` and `D ≥ 2`: if the oldest of `D` items is
readable (`shareD ≥ B`) then `D^(2a) ≤ (1 - B)/(B d²)`. -/
theorem rpow_le_of_readable {a B d : ℝ} (hB : 0 < B) (hd : 0 < d) {D : ℕ} (hD : 2 ≤ D)
    (h : B ≤ shareD (powKernel a) d D) : (D : ℝ) ^ (2 * a) ≤ (1 - B) / (B * d ^ 2) := by
  have h' := h.trans (shareD_powKernel_le a d hD)
  have hDr : (0 : ℝ) < D := by exact_mod_cast (by omega : 0 < D)
  have hy : 0 < (D : ℝ) ^ (2 * a) := Real.rpow_pos_of_pos hDr _
  have hx : 0 < (D : ℝ) ^ (-(2 * a)) := Real.rpow_pos_of_pos hDr _
  have hxy : (D : ℝ) ^ (-(2 * a)) * (D : ℝ) ^ (2 * a) = 1 := by
    rw [Real.rpow_neg hDr.le, inv_mul_cancel₀ hy.ne']
  have hd2 : 0 < d ^ 2 := pow_pos hd 2
  rw [le_div_iff₀ (by linarith)] at h'
  rw [le_div_iff₀ (mul_pos hB hd2)]
  have h1 : B * d ^ 2 ≤ (D : ℝ) ^ (-(2 * a)) * (1 - B) := by linarith
  have h2 := mul_le_mul_of_nonneg_left h1 hy.le
  have h3 : (D : ℝ) ^ (2 * a) * ((D : ℝ) ^ (-(2 * a)) * (1 - B)) = 1 - B := by
    rw [← mul_assoc, mul_comm ((D : ℝ) ^ (2 * a)), hxy, one_mul]
  linarith

/-- **THE DEPRESSED HORIZON IN CLOSED FORM, SUFFICIENT.** For `a > 1/2`, `0 < B < 1`, `d > 0`: every depth
`1 ≤ D ≤ ((1 - B)/(B c_a))^(1/(2a)) · d^(-1/a)` is readable. -/
theorem readable_of_le_horizon {a B d : ℝ} (ha : 1 / 2 < a) (hB : 0 < B) (hB1 : B < 1) (hd : 0 < d) {D : ℕ}
    (hD : 1 ≤ D) (h : (D : ℝ) ≤ ((1 - B) / (B * cA a)) ^ (1 / (2 * a)) * d ^ (-1 / a)) :
    B ≤ shareD (powKernel a) d D := by
  apply readable_of_rpow_le ha hB hd hD
  have ha0 : 0 < a := by linarith
  have hane : a ≠ 0 := ha0.ne'
  have h2ane : 2 * a ≠ 0 := by positivity
  have hc := cA_pos ha
  have hA : 0 ≤ (1 - B) / (B * cA a) := div_nonneg (by linarith) (mul_pos hB hc).le
  have hD0 : (0 : ℝ) ≤ D := Nat.cast_nonneg D
  have he : -1 / a * (2 * a) = -2 := by
    have : -1 / a * (2 * a) = -2 * (a / a) := by ring
    rw [this, div_self hane, mul_one]
  calc (D : ℝ) ^ (2 * a) ≤ (((1 - B) / (B * cA a)) ^ (1 / (2 * a)) * d ^ (-1 / a)) ^ (2 * a) :=
        Real.rpow_le_rpow hD0 h (by linarith)
    _ = (1 - B) / (B * cA a) * d ^ (-2 : ℝ) := by
        rw [Real.mul_rpow (Real.rpow_nonneg hA _) (Real.rpow_nonneg hd.le _), ← Real.rpow_mul hA,
          ← Real.rpow_mul hd.le, one_div_mul_cancel h2ane, Real.rpow_one, he]
    _ = (1 - B) / (B * d ^ 2 * cA a) := by
        rw [Real.rpow_neg hd.le, Real.rpow_two]
        ring

/-- **THE DEPRESSED HORIZON IN CLOSED FORM, NECESSARY.** For `a > 0`, `0 < B ≤ 1`, `d > 0` and `D ≥ 2`: a readable
depth has `D ≤ ((1 - B)/B)^(1/(2a)) · d^(-1/a)`. -/
theorem le_horizon_of_readable {a B d : ℝ} (ha : 0 < a) (hB : 0 < B) (hB1 : B ≤ 1) (hd : 0 < d) {D : ℕ}
    (hD : 2 ≤ D) (h : B ≤ shareD (powKernel a) d D) :
    (D : ℝ) ≤ ((1 - B) / B) ^ (1 / (2 * a)) * d ^ (-1 / a) := by
  have hy := rpow_le_of_readable hB hd hD h
  have hD0 : (0 : ℝ) ≤ D := Nat.cast_nonneg D
  have hQ : (1 - B) / (B * d ^ 2) = (1 - B) / B * d ^ (-2 : ℝ) := by
    rw [Real.rpow_neg hd.le, Real.rpow_two]
    ring
  have hA : 0 ≤ (1 - B) / B := div_nonneg (by linarith) hB.le
  have hexp : 0 ≤ 1 / (2 * a) := by positivity
  have h2ane : 2 * a ≠ 0 := by positivity
  calc (D : ℝ) = ((D : ℝ) ^ (2 * a)) ^ (1 / (2 * a)) := by
        rw [← Real.rpow_mul hD0, mul_one_div_cancel h2ane, Real.rpow_one]
    _ ≤ ((1 - B) / (B * d ^ 2)) ^ (1 / (2 * a)) :=
        Real.rpow_le_rpow (Real.rpow_nonneg hD0 _) hy hexp
    _ = ((1 - B) / B) ^ (1 / (2 * a)) * d ^ (-1 / a) := by
        rw [hQ, Real.mul_rpow hA (Real.rpow_nonneg hd.le _), ← Real.rpow_mul hd.le]
        congr 2
        ring

/-- **DEEPER IS NOT READABLE.** For `a > 0`, `0 < B ≤ 1`, `d > 0`: a depth `D ≥ 2` beyond
`((1 - B)/B)^(1/(2a)) · d^(-1/a)` has `shareD < B`. -/
theorem not_readable_of_gt {a B d : ℝ} (ha : 0 < a) (hB : 0 < B) (hB1 : B ≤ 1) (hd : 0 < d) {D : ℕ}
    (hD : 2 ≤ D) (h : ((1 - B) / B) ^ (1 / (2 * a)) * d ^ (-1 / a) < D) : shareD (powKernel a) d D < B :=
  not_le.mp (fun h' => absurd (le_horizon_of_readable ha hB hB1 hd hD h') (not_le.mpr h))

/-- **DEPRESSION BY d MULTIPLIES THE READABLE DEPTH BY THE ORDER d^(-1/a).** For `a > 1/2`, `0 < B < 1` and `d > 0`:
every `1 ≤ D ≤ ((1 - B)/(B c_a))^(1/(2a)) · d^(-1/a)` is readable, and every readable `D ≥ 2` has
`D ≤ ((1 - B)/B)^(1/(2a)) · d^(-1/a)`. -/
theorem depressed_horizon {a B d : ℝ} (ha : 1 / 2 < a) (hB : 0 < B) (hB1 : B < 1) (hd : 0 < d) :
    (∀ D : ℕ, 1 ≤ D → (D : ℝ) ≤ ((1 - B) / (B * cA a)) ^ (1 / (2 * a)) * d ^ (-1 / a) →
        B ≤ shareD (powKernel a) d D) ∧
    (∀ D : ℕ, 2 ≤ D → B ≤ shareD (powKernel a) d D →
        (D : ℝ) ≤ ((1 - B) / B) ^ (1 / (2 * a)) * d ^ (-1 / a)) :=
  ⟨fun _ hD h => readable_of_le_horizon ha hB hB1 hd hD h,
    fun _ hD h => le_horizon_of_readable (by linarith) hB hB1.le hd hD h⟩

/-! ## The organism: a = 1 (as built) and a = 3/4 (arm S75), d = 3/5, B = 1/25 -/

theorem cA_one : cA 1 = 2 := by
  unfold cA
  norm_num

theorem cA_three_quarters : cA (3 / 4) = 3 := by
  unfold cA
  norm_num

theorem rpow_two_mul_one (x : ℝ) : x ^ (2 * (1 : ℝ)) = x ^ 2 := by
  rw [mul_one, Real.rpow_two]

theorem rpow_two_mul_three_quarters (x : ℝ) : x ^ (2 * (3 / 4 : ℝ)) = x ^ (3 / 2 : ℝ) := by
  congr 1
  norm_num

/-- `(x^(3/2))² = x³` for `x ≥ 0`. -/
theorem rpow_three_halves_sq {x : ℝ} (hx : 0 ≤ x) : (x ^ (3 / 2 : ℝ)) ^ 2 = x ^ 3 := by
  rw [← Real.rpow_natCast (x ^ (3 / 2 : ℝ)) 2, ← Real.rpow_mul hx, ← Real.rpow_natCast x 3]
  congr 1
  norm_num

theorem four_rpow_le : (4 : ℝ) ^ (3 / 2 : ℝ) ≤ 8 := by
  have h0 : 0 ≤ (4 : ℝ) ^ (3 / 2 : ℝ) := Real.rpow_nonneg (by norm_num) _
  have hsq := rpow_three_halves_sq (x := (4 : ℝ)) (by norm_num)
  nlinarith

theorem seven_rpow_le : (7 : ℝ) ^ (3 / 2 : ℝ) ≤ 200 / 9 := by
  have h0 : 0 ≤ (7 : ℝ) ^ (3 / 2 : ℝ) := Real.rpow_nonneg (by norm_num) _
  have hsq := rpow_three_halves_sq (x := (7 : ℝ)) (by norm_num)
  nlinarith

theorem nine_rpow_gt : (24 : ℝ) < (9 : ℝ) ^ (3 / 2 : ℝ) := by
  have h0 : 0 ≤ (9 : ℝ) ^ (3 / 2 : ℝ) := Real.rpow_nonneg (by norm_num) _
  have hsq := rpow_three_halves_sq (x := (9 : ℝ)) (by norm_num)
  nlinarith

theorem seventeen_rpow_gt : (200 / 3 : ℝ) < (17 : ℝ) ^ (3 / 2 : ℝ) := by
  have h0 : 0 ≤ (17 : ℝ) ^ (3 / 2 : ℝ) := Real.rpow_nonneg (by norm_num) _
  have hsq := rpow_three_halves_sq (x := (17 : ℝ)) (by norm_num)
  nlinarith

/-- **THE LOSS CHANNEL, UNDEPRESSED (a = 1, d = 1, B = 1/25).** Every depth `D ≤ 3` is readable, and a readable depth
has `D ≤ 4` (d369's horizon was 4). -/
theorem loss_channel_undepressed :
    (∀ D : ℕ, 1 ≤ D → D ≤ 3 → (1 : ℝ) / 25 ≤ shareD (powKernel 1) 1 D) ∧
    (∀ D : ℕ, 2 ≤ D → (1 : ℝ) / 25 ≤ shareD (powKernel 1) 1 D → D ≤ 4) := by
  constructor
  · intro D hD1 hD3
    apply readable_of_rpow_le (by norm_num) (by norm_num) (by norm_num) hD1
    rw [rpow_two_mul_one, cA_one]
    have hD : (D : ℝ) ≤ 3 := by exact_mod_cast hD3
    have hD0 : (0 : ℝ) ≤ D := Nat.cast_nonneg D
    have h2 : (D : ℝ) ^ 2 ≤ 9 := by nlinarith
    exact h2.trans (by norm_num)
  · intro D hD2 hread
    have h := rpow_le_of_readable (by norm_num) (by norm_num) hD2 hread
    rw [rpow_two_mul_one] at h
    have h' : (D : ℝ) ^ 2 ≤ 24 := h.trans (by norm_num)
    by_contra hcon
    have h5 : (5 : ℝ) ≤ D := by exact_mod_cast (by omega : 5 ≤ D)
    nlinarith

/-- **THE LOSS CHANNEL, DEPRESSED (a = 1, d = 3/5, B = 1/25).** Every depth `D ≤ 5` is readable, and a readable depth
has `D ≤ 8`. -/
theorem loss_channel_depressed :
    (∀ D : ℕ, 1 ≤ D → D ≤ 5 → (1 : ℝ) / 25 ≤ shareD (powKernel 1) (3 / 5) D) ∧
    (∀ D : ℕ, 2 ≤ D → (1 : ℝ) / 25 ≤ shareD (powKernel 1) (3 / 5) D → D ≤ 8) := by
  constructor
  · intro D hD1 hD5
    apply readable_of_rpow_le (by norm_num) (by norm_num) (by norm_num) hD1
    rw [rpow_two_mul_one, cA_one]
    have hD : (D : ℝ) ≤ 5 := by exact_mod_cast hD5
    have hD0 : (0 : ℝ) ≤ D := Nat.cast_nonneg D
    have h2 : (D : ℝ) ^ 2 ≤ 25 := by nlinarith
    exact h2.trans (by norm_num)
  · intro D hD2 hread
    have h := rpow_le_of_readable (by norm_num) (by norm_num) hD2 hread
    rw [rpow_two_mul_one] at h
    have h' : (D : ℝ) ^ 2 ≤ 200 / 3 := h.trans (by norm_num)
    by_contra hcon
    have h9 : (9 : ℝ) ≤ D := by exact_mod_cast (by omega : 9 ≤ D)
    nlinarith

/-- **ARM S75, UNDEPRESSED (a = 3/4, d = 1, B = 1/25).** Every depth `D ≤ 4` is readable, and a readable depth has
`D ≤ 8`. -/
theorem S75_undepressed :
    (∀ D : ℕ, 1 ≤ D → D ≤ 4 → (1 : ℝ) / 25 ≤ shareD (powKernel (3 / 4)) 1 D) ∧
    (∀ D : ℕ, 2 ≤ D → (1 : ℝ) / 25 ≤ shareD (powKernel (3 / 4)) 1 D → D ≤ 8) := by
  constructor
  · intro D hD1 hD4
    apply readable_of_rpow_le (by norm_num) (by norm_num) (by norm_num) hD1
    rw [rpow_two_mul_three_quarters, cA_three_quarters]
    have hmono : (D : ℝ) ^ (3 / 2 : ℝ) ≤ (4 : ℝ) ^ (3 / 2 : ℝ) :=
      Real.rpow_le_rpow (Nat.cast_nonneg D) (by exact_mod_cast hD4) (by norm_num)
    exact (hmono.trans four_rpow_le).trans (by norm_num)
  · intro D hD2 hread
    have h := rpow_le_of_readable (by norm_num) (by norm_num) hD2 hread
    rw [rpow_two_mul_three_quarters] at h
    have h' : (D : ℝ) ^ (3 / 2 : ℝ) ≤ 24 := h.trans (by norm_num)
    by_contra hcon
    have h9 : (9 : ℝ) ≤ D := by exact_mod_cast (by omega : 9 ≤ D)
    have hmono : (9 : ℝ) ^ (3 / 2 : ℝ) ≤ (D : ℝ) ^ (3 / 2 : ℝ) :=
      Real.rpow_le_rpow (by norm_num) h9 (by norm_num)
    linarith [nine_rpow_gt]

/-- **ARM S75, DEPRESSED (a = 3/4, d = 3/5, B = 1/25).** Every depth `D ≤ 7` is readable, and a readable depth has
`D ≤ 16`. -/
theorem S75_depressed :
    (∀ D : ℕ, 1 ≤ D → D ≤ 7 → (1 : ℝ) / 25 ≤ shareD (powKernel (3 / 4)) (3 / 5) D) ∧
    (∀ D : ℕ, 2 ≤ D → (1 : ℝ) / 25 ≤ shareD (powKernel (3 / 4)) (3 / 5) D → D ≤ 16) := by
  constructor
  · intro D hD1 hD7
    apply readable_of_rpow_le (by norm_num) (by norm_num) (by norm_num) hD1
    rw [rpow_two_mul_three_quarters, cA_three_quarters]
    have hmono : (D : ℝ) ^ (3 / 2 : ℝ) ≤ (7 : ℝ) ^ (3 / 2 : ℝ) :=
      Real.rpow_le_rpow (Nat.cast_nonneg D) (by exact_mod_cast hD7) (by norm_num)
    exact (hmono.trans seven_rpow_le).trans (by norm_num)
  · intro D hD2 hread
    have h := rpow_le_of_readable (by norm_num) (by norm_num) hD2 hread
    rw [rpow_two_mul_three_quarters] at h
    have h' : (D : ℝ) ^ (3 / 2 : ℝ) ≤ 200 / 3 := h.trans (by norm_num)
    by_contra hcon
    have h17 : (17 : ℝ) ≤ D := by exact_mod_cast (by omega : 17 ≤ D)
    have hmono : (17 : ℝ) ^ (3 / 2 : ℝ) ≤ (D : ℝ) ^ (3 / 2 : ℝ) :=
      Real.rpow_le_rpow (by norm_num) h17 (by norm_num)
    linarith [seventeen_rpow_gt]

/-! ## Bounded theorem-graph surface -/

def node_two_level_share_eq_shareD : NodeMeta :=
  { decl := ``two_level_share_eq_shareD, rung := 0, kind := .proven, root := .mathematics,
    title := "Only the contrast matters: reading the oldest item at amplitude u and the recent items at w gives the depressed share with d = w/u",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)",
    imports := ["receipt: d373, filler slots rest at resource 0.26 against 0.44 for context slots (contrast d about 0.59)"] }

def node_shareD_antitoneOn : NodeMeta :=
  { decl := ``shareD_antitoneOn, rung := 0, kind := .proven, root := .mathematics,
    title := "DEPRESSION NEVER HURTS THE OLDEST: the oldest item's share of the normalized reading is non-increasing in the recent items' depression factor d >= 0",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)" }

def node_shareD_tendsto_one : NodeMeta :=
  { decl := ``shareD_tendsto_one, rung := 0, kind := .proven, root := .mathematics,
    title := "As the recent items' depression factor d tends to 0, the oldest item's share of the normalized reading tends to 1",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)" }

def node_readable_of_le_horizon : NodeMeta :=
  { decl := ``readable_of_le_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPRESSED HORIZON (sufficient): for a > 1/2, every depth D <= ((1 - B)/(B c_a))^(1/(2a)) d^(-1/a) is readable at share B, c_a = 2a/(2a - 1)",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)" }

def node_le_horizon_of_readable : NodeMeta :=
  { decl := ``le_horizon_of_readable, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPRESSED HORIZON (necessary): for a > 0, a depth D >= 2 readable at share B has D <= ((1 - B)/B)^(1/(2a)) d^(-1/a)",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)" }

def node_depressed_horizon : NodeMeta :=
  { decl := ``depressed_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "Depressing the recent strikes by d multiplies the bell bank's readable depth by exactly the order d^(-1/a), from both sides, up to the constant c_a^(1/(2a))",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)" }

def node_loss_channel_depressed : NodeMeta :=
  { decl := ``loss_channel_depressed, rung := 0, kind := .proven, root := .mathematics,
    title := "At B = 1/25 with the loss channel as built (a = 1), depression d = 3/5 makes every depth <= 5 readable and keeps every readable depth <= 8 (undepressed: <= 3 readable, readable <= 4)",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)",
    imports := ["receipt: d373, measured amplitude contrast d about 0.59", "receipt: d369, horizon 4 with a = 1 undepressed"] }

def node_S75_depressed : NodeMeta :=
  { decl := ``S75_depressed, rung := 0, kind := .proven, root := .mathematics,
    title := "At B = 1/25 with read exponent a = 3/4 (arm S75), depression d = 3/5 makes every depth <= 7 readable and keeps every readable depth <= 16 (undepressed: <= 4 readable, readable <= 8)",
    paper := "DepressedReading.lean; DESIGN 11.142 (d373)",
    imports := ["receipt: d373, measured amplitude contrast d about 0.59; arm S75 reads the bank at exponent 3/4"] }

end Foundation.Rung0.DepressedReading
