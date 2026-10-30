/-
Rung 0 (a substrate design, stated over its own representation) — THE CENTERED READING: WITH THE SHARED MIDDLE
REMOVED, A POWER-LAW READING IS SCALE-FREE IN DEPTH, AND THE HORIZON IS SET BY THE NOISE FLOOR.

The organism reads its bell bank at each item's onset and normalizes the whole reading (BankReadingHorizon.lean). In
the history world (a context, then the same D - 1 shared filler items in the same order on every trial, then the
target; DESIGN 11.139) the fillers' part of the reading is the same on every trial, yet it holds most of the reading's
power (d371: 0.18-0.20 / 0.26-0.49 / 0.73-0.76 / 0.83-0.84 at D = 2 / 4 / 6 / 8), so the deciding context drowns as
`D^(-2a)` (THE DROWNING LAW, BankReadingHorizon.share_powerKernel_le). `row_center` (DESIGN 11.143) has each memory's
row hear the reading relative to its own slow average over its cue's onsets (the covariance rule's presynaptic term):
the part common to every trial is subtracted before the reading is renormalized.

THE MODEL. A reading's power splits into a part `s` shared by every trial, the deciding item's part `c` and a part
`v` that varies from trial to trial (orthogonal parts; powers add). The deciding item's share of the normalized
reading is `share s c v = c / (s + c + v)`. Centering removes `s`. Parts B-C take the power-law reading of the history
world, amplitude `t^(-a)` for an item `t` back (power `pw a t = t^(-2a)`): the current trial's context at lag `D`, the
contexts of the `N` trials before at lags `D + n (D + 1)` (the trial is the context, the `D - 1` fillers and the
target), and a noise floor `ν ≥ 0`: the power the bells' thermal noise adds to the reading, in units of one item
read at lag 1.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
Part A, centering amplifies.
* `centered_share_eq` (THE AMPLIFICATION LAW): removing the shared part multiplies the deciding item's share by
  `1/(1 - σ)`, `σ = s/(s + c + v)` the shared part's share: `share 0 c v = share s c v / (1 - σ)`.
* `centered_share_ge`: centering never lowers the share.
Part B, the scale-free share.
* `lag_ge`: the context `n` trials back sits at lag `D + n (D + 1) ≥ D (n + 1)`: every lag scales with the depth.
* `sum_succ_rpow_neg_le`: for `p > 1`, `∑_{n<M} (n + 1)^(-p) ≤ p/(p - 1)` (the discrete integral bound).
* `contextPower_le`: for `a > 1/2` the contexts' total power is at most `D^(-2a) · 2a/(2a - 1)`, whatever `N`.
* `centered_context_share_ge` (THE SCALE-FREE SHARE): for `a > 1/2`, at EVERY depth `D ≥ 1` and any number of past
  trials, the deciding context keeps at least `(2a - 1)/(2a)` of the centered, noiseless reading (1/2 as built, `a = 1`).
  A power law has no scale: the older contexts sit at lags proportional to `D`, so their total, relative to the
  deciding one, does not grow with `D`.
Part C, the noise-limited horizon.
* `noisy_share_ge`: with a noise floor `ν ≥ 0` the share is at least `1/(2a/(2a - 1) + ν D^(2a))`.
* `noisy_readable` (READABLE): at a line `B > 0`, every depth with `ν D^(2a) ≤ 1/B - 2a/(2a - 1)` is readable.
* `noisy_horizon_le` (THE CEILING): a share of at least `B` forces `ν D^(2a) ≤ 1/B`: the horizon is at most
  `(B ν)^(-1/(2a))`, a power law in the noise floor with the reading's own exponent.
* `loss_channel_noise_horizon` (AS BUILT, `a = 1`, at the data's line `B = 1/25`): readable whenever `ν D² ≤ 23`, and
  only if `ν D² ≤ 25`: the horizon lies between `√(23/ν)` and `5/√ν`.
Part D, the contrast.
* `uncentered_share_le`: with the shared fillers in the reading (the most recent at lag 1, power 1), the share is at
  most `D^(-2a)` however small the noise: the drowning law again.

THE RECEIPT (DESIGN 11.140's post hoc table, d371 traces; the amplification law's prediction `1/(1 - σ)` with σ the
fillers' measured share): D = 2: predicted ×1.22-1.25, measured ×1.21-1.22; D = 4: ×1.35-1.96, measured ×1.7-2.0;
D = 6: ×3.7-4.2, measured ×4.0-4.2; D = 8: ×5.9-6.3, measured ×5.7-6.2 (the class's share of the reading, "today,
centered" against "today"; the post hoc centering removed the mean target-onset reading).

SCOPE (what is NOT shown): the parts are assumed orthogonal and the shared part removed exactly (a slot's running
average estimates it; its error adds to `v`); older contexts are counted as varying power whatever their class (an
older context of the deciding class would help, not hurt); one item per slot, unit strikes, no strike depression; the
rows' learning and the race are not modelled. This is about the share of the reading the deciding item holds, not
about recall. The noise floor `ν` is a single number here; in the organism it grows with the number of quiet bells
(scale/REPORT.md, point 4).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.CenteredReading

open Foundation.Meta

/-! ## Part A: centering amplifies -/

/-- The deciding item's share of a normalized reading whose power is `s` (shared by every trial) + `c` (the deciding
item) + `v` (varying from trial to trial). -/
noncomputable def share (s c v : ℝ) : ℝ := c / (s + c + v)

/-- The shared part's share of the reading's power. -/
noncomputable def sharedShare (s c v : ℝ) : ℝ := s / (s + c + v)

theorem one_sub_sharedShare {s c v : ℝ} (h : 0 < s + c + v) :
    1 - sharedShare s c v = (c + v) / (s + c + v) := by
  unfold sharedShare
  field_simp
  ring

/-- **A1 (THE AMPLIFICATION LAW).** Removing the shared part multiplies the deciding item's share by `1/(1 - σ)`. -/
theorem centered_share_eq {s c v : ℝ} (hs : 0 ≤ s) (hc : 0 < c) (hv : 0 ≤ v) :
    share 0 c v = share s c v / (1 - sharedShare s c v) := by
  have h1 : 0 < s + c + v := by linarith
  have h2 : 0 < c + v := by linarith
  rw [one_sub_sharedShare h1]
  unfold share
  rw [zero_add]
  field_simp

/-- **A2.** Centering never lowers the deciding item's share. -/
theorem centered_share_ge {s c v : ℝ} (hs : 0 ≤ s) (hc : 0 ≤ c) (hcv : 0 < c + v) :
    share s c v ≤ share 0 c v := by
  unfold share
  rw [zero_add]
  exact div_le_div_of_nonneg_left hc hcv (by linarith)

/-! ## Part B: the scale-free share -/

/-- The reading power of an item `t` back under the power-law reading of amplitude `t^(-a)`. -/
noncomputable def pw (a : ℝ) (t : ℕ) : ℝ := (t : ℝ) ^ (-(2 * a))

/-- The varying power of the centered history-world reading: the current trial's context at lag `D` and the contexts
of the `N` trials before it at lags `D + n (D + 1)`. -/
noncomputable def contextPower (a : ℝ) (D N : ℕ) : ℝ := ∑ n ∈ Finset.range (N + 1), pw a (D + n * (D + 1))

theorem pw_nonneg (a : ℝ) (t : ℕ) : 0 ≤ pw a t := Real.rpow_nonneg (Nat.cast_nonneg t) _

theorem pw_pos (a : ℝ) {t : ℕ} (ht : 1 ≤ t) : 0 < pw a t := by
  unfold pw
  exact Real.rpow_pos_of_pos (by exact_mod_cast ht) _

/-- **B1.** The context `n` trials back sits at lag at least `D (n + 1)`. -/
theorem lag_ge (D n : ℕ) : (D : ℝ) * ((n : ℝ) + 1) ≤ ((D + n * (D + 1) : ℕ) : ℝ) := by
  push_cast
  have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  nlinarith

theorem one_add_mul_le_rpow_neg {x s : ℝ} (hx : 0 < x) (hs : 0 ≤ s) : 1 + s * (1 - x) ≤ x ^ (-s) := by
  rw [Real.rpow_def_of_pos hx]
  have h1 := Real.add_one_le_exp (Real.log x * -s)
  have h2 : s * Real.log x ≤ s * (x - 1) := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos hx) hs
  linarith

/-- The discrete step: for `p > 1` and `t > 1`, `(p - 1) t^(-p) ≤ (t - 1)^(1-p) - t^(1-p)`. -/
theorem rpow_neg_step_le {p t : ℝ} (hp : 1 < p) (ht : 1 < t) :
    (p - 1) * t ^ (-p) ≤ (t - 1) ^ (1 - p) - t ^ (1 - p) := by
  have ht0 : 0 < t := by linarith
  have htne : t ≠ 0 := ht0.ne'
  have hx : 0 < (t - 1) / t := div_pos (by linarith) ht0
  have hB := one_add_mul_le_rpow_neg hx (s := p - 1) (by linarith)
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

/-- The partial sums above critical: `(∑_{n<M} (n + 1)^(-p)) (p - 1) ≤ p - M^(1-p)` for `p > 1`. -/
theorem sum_succ_rpow_neg_mul_le {p : ℝ} (hp : 1 < p) (M : ℕ) :
    (∑ n ∈ Finset.range M, ((n : ℝ) + 1) ^ (-p)) * (p - 1) ≤ p - (M : ℝ) ^ (1 - p) := by
  have hq : (1 : ℝ) - p ≠ 0 := (by linarith : (1 : ℝ) - p < 0).ne
  induction M with
  | zero =>
    simp [Real.zero_rpow hq]
    linarith
  | succ m ih =>
    rw [Finset.sum_range_succ]
    rcases Nat.eq_zero_or_pos m with rfl | hm
    · simp
    · have ht : (1 : ℝ) < (m : ℝ) + 1 := by
        have : (1 : ℝ) ≤ m := by exact_mod_cast hm
        linarith
      have hstep := rpow_neg_step_le hp ht
      have hcast : (m : ℝ) + 1 - 1 = (m : ℝ) := by ring
      rw [hcast] at hstep
      push_cast
      linarith

/-- **B2.** For `p > 1`, `∑_{n<M} (n + 1)^(-p) ≤ p/(p - 1)`, whatever `M`. -/
theorem sum_succ_rpow_neg_le {p : ℝ} (hp : 1 < p) (M : ℕ) :
    ∑ n ∈ Finset.range M, ((n : ℝ) + 1) ^ (-p) ≤ p / (p - 1) := by
  have h := sum_succ_rpow_neg_mul_le hp M
  have hM : 0 ≤ (M : ℝ) ^ (1 - p) := Real.rpow_nonneg (Nat.cast_nonneg M) _
  rw [le_div_iff₀ (by linarith)]
  linarith

/-- **B3.** For `a > 1/2` the contexts' total power is at most `D^(-2a) · 2a/(2a - 1)`, whatever the number of past
trials. -/
theorem contextPower_le {a : ℝ} (ha : 1 / 2 < a) {D : ℕ} (hD : 1 ≤ D) (N : ℕ) :
    contextPower a D N ≤ (D : ℝ) ^ (-(2 * a)) * (2 * a / (2 * a - 1)) := by
  have hD0 : (0 : ℝ) < D := by exact_mod_cast hD
  have hterm : ∀ n ∈ Finset.range (N + 1),
      pw a (D + n * (D + 1)) ≤ (D : ℝ) ^ (-(2 * a)) * ((n : ℝ) + 1) ^ (-(2 * a)) := by
    intro n _
    unfold pw
    rw [← Real.mul_rpow hD0.le (by positivity)]
    exact Real.rpow_le_rpow_of_nonpos (by positivity) (lag_ge D n) (by linarith)
  calc contextPower a D N
      ≤ ∑ n ∈ Finset.range (N + 1), (D : ℝ) ^ (-(2 * a)) * ((n : ℝ) + 1) ^ (-(2 * a)) :=
        Finset.sum_le_sum hterm
    _ = (D : ℝ) ^ (-(2 * a)) * ∑ n ∈ Finset.range (N + 1), ((n : ℝ) + 1) ^ (-(2 * a)) := by
        rw [Finset.mul_sum]
    _ ≤ (D : ℝ) ^ (-(2 * a)) * (2 * a / (2 * a - 1)) :=
        mul_le_mul_of_nonneg_left (sum_succ_rpow_neg_le (by linarith) (N + 1)) (by positivity)

theorem pw_le_contextPower (a : ℝ) (D N : ℕ) : pw a D ≤ contextPower a D N := by
  unfold contextPower
  have h0 : (0 : ℕ) ∈ Finset.range (N + 1) := Finset.mem_range.mpr (Nat.succ_pos N)
  have := Finset.single_le_sum (f := fun n => pw a (D + n * (D + 1))) (fun n _ => pw_nonneg a _) h0
  simpa using this

theorem pw_eq (a : ℝ) (D : ℕ) : pw a D = (D : ℝ) ^ (-(2 * a)) := rfl

/-- **B4 (THE SCALE-FREE SHARE).** For `a > 1/2`, at every depth and whatever the number of past trials, the deciding
context keeps at least `(2a - 1)/(2a)` of the centered, noiseless reading. -/
theorem centered_context_share_ge {a : ℝ} (ha : 1 / 2 < a) {D : ℕ} (hD : 1 ≤ D) (N : ℕ) :
    (2 * a - 1) / (2 * a) ≤ pw a D / contextPower a D N := by
  have hp := pw_pos a hD
  have hV : 0 < contextPower a D N := lt_of_lt_of_le hp (pw_le_contextPower a D N)
  have hle := contextPower_le ha hD N
  rw [le_div_iff₀ hV, ← pw_eq] at *
  have h2a : 0 < 2 * a - 1 := by linarith
  have h2a' : 0 < 2 * a := by linarith
  calc (2 * a - 1) / (2 * a) * contextPower a D N
      ≤ (2 * a - 1) / (2 * a) * (pw a D * (2 * a / (2 * a - 1))) :=
        mul_le_mul_of_nonneg_left hle (by positivity)
    _ = pw a D := by field_simp

/-- As built (`a = 1`): the deciding context keeps at least half of the centered, noiseless reading at every depth. -/
theorem loss_channel_centered_share_ge {D : ℕ} (hD : 1 ≤ D) (N : ℕ) :
    (1 : ℝ) / 2 ≤ pw 1 D / contextPower 1 D N := by
  have h := centered_context_share_ge (a := 1) (by norm_num) hD N
  norm_num at h ⊢
  linarith

/-! ## Part C: the noise-limited horizon -/

/-- **C1.** With a noise floor `ν ≥ 0`, the deciding context's share of the centered reading is at least
`1/(2a/(2a - 1) + ν D^(2a))`. -/
theorem noisy_share_ge {a ν : ℝ} (ha : 1 / 2 < a) (hν : 0 ≤ ν) {D : ℕ} (hD : 1 ≤ D) (N : ℕ) :
    1 / (2 * a / (2 * a - 1) + ν * (D : ℝ) ^ (2 * a)) ≤ pw a D / (contextPower a D N + ν) := by
  have hD0 : (0 : ℝ) < D := by exact_mod_cast hD
  have hp := pw_pos a hD
  have hV : 0 < contextPower a D N := lt_of_lt_of_le hp (pw_le_contextPower a D N)
  have hle := contextPower_le ha hD N
  have hZ : 0 < 2 * a / (2 * a - 1) := div_pos (by linarith) (by linarith)
  have hX : 0 < (D : ℝ) ^ (2 * a) := Real.rpow_pos_of_pos hD0 _
  have hinv : (D : ℝ) ^ (-(2 * a)) * (D : ℝ) ^ (2 * a) = 1 := by
    rw [← Real.rpow_add hD0]
    simp
  rw [div_le_div_iff₀ (by positivity) (by linarith)]
  rw [pw_eq] at *
  -- 1 · (V + ν) ≤ D^(-2a) (Z + ν D^(2a)) = D^(-2a) Z + ν
  have : (D : ℝ) ^ (-(2 * a)) * (2 * a / (2 * a - 1) + ν * (D : ℝ) ^ (2 * a))
      = (D : ℝ) ^ (-(2 * a)) * (2 * a / (2 * a - 1)) + ν := by
    rw [mul_add, show (D : ℝ) ^ (-(2 * a)) * (ν * (D : ℝ) ^ (2 * a))
        = ν * ((D : ℝ) ^ (-(2 * a)) * (D : ℝ) ^ (2 * a)) by ring, hinv, mul_one]
  rw [this]
  linarith

/-- **C2 (READABLE).** At a line `B > 0`, every depth with `ν D^(2a) ≤ 1/B - 2a/(2a - 1)` is readable. -/
theorem noisy_readable {a ν B : ℝ} (ha : 1 / 2 < a) (hν : 0 ≤ ν) (hB : 0 < B) {D : ℕ} (hD : 1 ≤ D) (N : ℕ)
    (hdepth : ν * (D : ℝ) ^ (2 * a) ≤ 1 / B - 2 * a / (2 * a - 1)) :
    B ≤ pw a D / (contextPower a D N + ν) := by
  refine le_trans ?_ (noisy_share_ge ha hν hD N)
  have hZ : 0 < 2 * a / (2 * a - 1) := div_pos (by linarith) (by linarith)
  have hden : 0 < 2 * a / (2 * a - 1) + ν * (D : ℝ) ^ (2 * a) := by
    have : 0 ≤ ν * (D : ℝ) ^ (2 * a) := mul_nonneg hν (Real.rpow_nonneg (Nat.cast_nonneg D) _)
    linarith
  rw [le_div_iff₀ hden]
  have h1 : B * (1 / B) = 1 := by field_simp
  nlinarith

/-- **C3 (THE CEILING).** With noise `ν > 0`, a share of at least `B` forces `ν D^(2a) ≤ 1/B`: the horizon is at most
`(B ν)^(-1/(2a))`. -/
theorem noisy_horizon_le {a ν B : ℝ} (hν : 0 < ν) (hB : 0 < B) {D : ℕ} (hD : 1 ≤ D) (N : ℕ)
    (hread : B ≤ pw a D / (contextPower a D N + ν)) : ν * (D : ℝ) ^ (2 * a) ≤ 1 / B := by
  have hD0 : (0 : ℝ) < D := by exact_mod_cast hD
  have hp := pw_pos a hD
  have hV : 0 ≤ contextPower a D N := le_trans hp.le (pw_le_contextPower a D N)
  have h1 : pw a D / (contextPower a D N + ν) ≤ pw a D / ν :=
    div_le_div_of_nonneg_left hp.le hν (by linarith)
  have h2 : B ≤ pw a D / ν := le_trans hread h1
  rw [le_div_iff₀ hν, pw_eq] at h2
  have hX : 0 < (D : ℝ) ^ (2 * a) := Real.rpow_pos_of_pos hD0 _
  have hinv : (D : ℝ) ^ (-(2 * a)) * (D : ℝ) ^ (2 * a) = 1 := by
    rw [← Real.rpow_add hD0]
    simp
  rw [le_div_iff₀ hB]
  calc ν * (D : ℝ) ^ (2 * a) * B = B * ν * (D : ℝ) ^ (2 * a) := by ring
    _ ≤ (D : ℝ) ^ (-(2 * a)) * (D : ℝ) ^ (2 * a) := mul_le_mul_of_nonneg_right h2 hX.le
    _ = 1 := hinv

/-- **C4 (AS BUILT, AT THE DATA'S LINE).** With `a = 1` and the line `B = 1/25`: readable whenever `ν D² ≤ 23`, and
only if `ν D² ≤ 25`. -/
theorem loss_channel_noise_horizon {ν : ℝ} (hν : 0 < ν) {D : ℕ} (hD : 1 ≤ D) (N : ℕ) :
    (ν * (D : ℝ) ^ (2 : ℝ) ≤ 23 → (1 : ℝ) / 25 ≤ pw 1 D / (contextPower 1 D N + ν)) ∧
    ((1 : ℝ) / 25 ≤ pw 1 D / (contextPower 1 D N + ν) → ν * (D : ℝ) ^ (2 : ℝ) ≤ 25) := by
  constructor
  · intro h
    apply noisy_readable (a := 1) (B := 1 / 25) (by norm_num) hν.le (by norm_num) hD N
    norm_num at h ⊢
    linarith
  · intro h
    have := noisy_horizon_le (a := 1) (B := 1 / 25) hν (by norm_num) hD N h
    norm_num at this ⊢
    linarith

/-! ## Part D: the contrast -/

/-- **D1.** With the shared fillers left in the reading (the most recent at lag 1, power `pw a 1 = 1`), the deciding
context's share is at most `D^(-2a)` however small the noise and however many past trials: the drowning law. -/
theorem uncentered_share_le {a F ν : ℝ} (hF : 1 ≤ F) (hν : 0 ≤ ν) {D : ℕ} (N : ℕ) :
    pw a D / (F + contextPower a D N + ν) ≤ (D : ℝ) ^ (-(2 * a)) := by
  have hV : 0 ≤ contextPower a D N :=
    Finset.sum_nonneg (fun n _ => pw_nonneg a _)
  rw [div_le_iff₀ (by linarith), pw_eq]
  have hX : 0 ≤ (D : ℝ) ^ (-(2 * a)) := Real.rpow_nonneg (Nat.cast_nonneg D) _
  nlinarith

theorem pw_one (a : ℝ) : pw a 1 = 1 := by
  unfold pw
  simp

/-! ## Bounded theorem-graph surface -/

def node_centered_share_eq : NodeMeta :=
  { decl := ``centered_share_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "THE AMPLIFICATION LAW: removing the part of a normalized reading shared by every trial multiplies the deciding item's share by 1/(1 - sigma), sigma the shared part's share",
    paper := "CenteredReading.lean; DESIGN 11.140, 11.143 (d371 traces)",
    imports := ["receipt: d371, predicted x1.22-1.25 / x1.35-1.96 / x3.7-4.2 / x5.9-6.3 at D = 2/4/6/8 from the fillers' share; measured x1.21-1.22 / x1.7-2.0 / x4.0-4.2 / x5.7-6.2"] }

def node_centered_context_share_ge : NodeMeta :=
  { decl := ``centered_context_share_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SCALE-FREE SHARE: with the shared middle removed, a power-law reading (a > 1/2) leaves the deciding context at least (2a - 1)/(2a) of the reading at every depth, whatever the number of past trials",
    paper := "CenteredReading.lean; DESIGN 11.143" }

def node_contextPower_le : NodeMeta :=
  { decl := ``contextPower_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Above critical (a > 1/2) the contexts of all past trials, at lags D + n (D + 1), hold at most D^(-2a) 2a/(2a - 1) of reading power: the past scales with the depth",
    paper := "CenteredReading.lean; DESIGN 11.143" }

def node_noisy_share_ge : NodeMeta :=
  { decl := ``noisy_share_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "With a noise floor nu, the centered power-law reading leaves the deciding context at least 1/(2a/(2a - 1) + nu D^(2a))",
    paper := "CenteredReading.lean; DESIGN 11.143" }

def node_noisy_horizon_le : NodeMeta :=
  { decl := ``noisy_horizon_le, rung := 0, kind := .proven, root := .mathematics,
    title := "THE NOISE-LIMITED HORIZON: a centered power-law reading with noise floor nu reads depth D at share B only if nu D^(2a) <= 1/B, a horizon (B nu)^(-1/(2a))",
    paper := "CenteredReading.lean; DESIGN 11.143" }

def node_loss_channel_noise_horizon : NodeMeta :=
  { decl := ``loss_channel_noise_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "As built (a = 1) at the line 1/25, the centered reading is readable whenever nu D^2 <= 23 and only if nu D^2 <= 25: a horizon between sqrt(23/nu) and 5/sqrt(nu)",
    paper := "CenteredReading.lean; DESIGN 11.143" }

def node_uncentered_share_le : NodeMeta :=
  { decl := ``uncentered_share_le, rung := 0, kind := .proven, root := .mathematics,
    title := "With the shared fillers left in the reading, the deciding context's share is at most D^(-2a) however small the noise: centering is what removes the drowning",
    paper := "CenteredReading.lean; DESIGN 11.140, 11.143" }

end Foundation.Rung0.CenteredReading
