/-
Rung 0 (a substrate design, stated over its own representation) — MORE OSCILLATORS, LONGER REACH: HOW FAR BACK A NOISY
MEDIUM CAN READ A CUE GROWS AT MOST LINEARLY IN ITS OSCILLATORS, AND COPIES OF A LOG-SPACED BANK REACH THAT LINEAR LAW.

TraceInformation: a cue of amplitude `u` coupled with strength `c` into a relaxation mode of rate `γ` for a time `τ`
and read `t` later at temperature `T` leaves Fisher information `traceInfo c γ τ t T = c² (1 − e^{−γτ})² e^{−2γt}/(γT)`
about `u`; independent modes add; whatever the spectrum the total is at most `(Σᵢ cᵢ²) τ²/(2 e T t)` (the 1/t law).
GatedWriteReading: once the predictable items stop writing, the deciding item's reading is no longer crowded by the
items in between, and only its own decay against the noise is left. This file asks how that remaining limit scales
with the size of the medium: the REACH at information level `I` is the longest delay `t` still read with at least `I`.

WHAT IS PROVEN (kernel-checked; Mathlib only, TraceInformation's model restated below; no new axiom, no sorry):
* `reach_le_power`: THE REACH IS AT MOST THE INPUT POWER. Whatever the spectrum, a medium that still reads the cue at
  delay `t` with information `I` has `t ≤ (Σᵢ cᵢ²) τ²/(2 e T I)`.
* `reach_le_count`: with each oscillator's coupling at most `c₀`, `t ≤ N c₀² τ²/(2 e T I)`: the reach grows AT MOST
  LINEARLY in the number `N` of oscillators (and in the write length squared, and falls with the temperature).
* `mul_exp_neg_le_one_sub_exp_neg`, `traceInfo_ge_resonant`: a mode whose timescale is at least twice the delay
  (`2γt ≤ 1`, the write no longer than the delay) carries at least `c² γ τ² e^{−2}/T`, within `2e` of the 1/t ceiling
  when `γ ≈ 1/(2t)`.
* `logspaced_covers_real`: timescales `bᵐ` (`m = 0..M`, `b > 1`) cover every `x ∈ [1, bᴹ]` within the factor `b`.
* `bankInfo_ge`: `n` independent copies of the log-spaced bank (`(M + 1)` rates `b^{−m}`, each coupled with `c`) read
  every delay `t` with `1 ≤ 2t ≤ bᴹ` (and `τ ≤ t`) with information at least `n c² τ² e^{−2}/(2 b T t)`.
* `bank_reads_of_le`: so every delay in the bank's range up to `n c² τ² e^{−2}/(2 b T I)` is read at level `I`: THE
  REACH GROWS LINEARLY IN THE COPIES.
* `bankInfo_le`, `bank_reach_le`: and no delay past `n (M + 1) c² τ²/(2 e T I)` is: the bank's reach is linear in its
  `N = n (M + 1)` oscillators within the factor `e b (M + 1)`, while the number of rates `M + 1` it needs grows only as
  the logarithm (base `b`) of the reach. Reach `~ N / log N`: more oscillators buy proportionally longer memory.

SCOPE (what is NOT shown): the bank's modes as independent with independent thermal noise (Fisher information adds); a
scalar cue amplitude read by an ideal (Fisher) reader, not the organism's learned rows (RowAveraging); no crowding by
the other items' writes (GatedWriteReading removes it; BankReadingHorizon is the crowded case, where the share, not the
power, sets the reach); the organism's bank as such a medium (its bells per slot are the copies, DESIGN 11.146).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.OscillatorReach

open Foundation.Meta
open Finset

/-! ## TraceInformation's model, restated

The definition and the five lemmas below are TraceInformation's, restated word for word so that this module compiles
standalone (Mathlib + Foundation.Meta; TraceInformation also imports the spine's Landau potential for its Hopf floor).
On integration the import replaces this block. -/

/-- TraceInformation's `traceInfo`: the Fisher information about a cue coupled with strength `c` into one relaxation
mode of rate `γ`, held for `τ` and read `t` later at temperature `T`. -/
noncomputable def traceInfo (c γ τ t T : ℝ) : ℝ :=
  c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) / (γ * T)

theorem one_sub_exp_neg_le (x : ℝ) : 1 - Real.exp (-x) ≤ x := by
  have := Real.add_one_le_exp (-x)
  linarith

theorem one_sub_exp_neg_nonneg {x : ℝ} (hx : 0 ≤ x) : 0 ≤ 1 - Real.exp (-x) := by
  have : Real.exp (-x) ≤ 1 := Real.exp_le_one_iff.2 (by linarith)
  linarith

/-- `x e^{−x} ≤ e^{−1}`. -/
theorem mul_exp_neg_le_exp_neg_one (x : ℝ) : x * Real.exp (-x) ≤ Real.exp (-1) := by
  have h := Real.add_one_le_exp (x - 1)
  calc x * Real.exp (-x) ≤ Real.exp (x - 1) * Real.exp (-x) :=
        mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
    _ = Real.exp (-1) := by rw [← Real.exp_add]; ring_nf

theorem traceInfo_nonneg {c γ τ t T : ℝ} (hγ : 0 < γ) (hT : 0 < T) : 0 ≤ traceInfo c γ τ t T := by
  unfold traceInfo
  positivity

/-- TraceInformation's window bound. -/
theorem traceInfo_le_window {c γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (hT : 0 < T) :
    traceInfo c γ τ t T ≤ c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) / T := by
  unfold traceInfo
  have h0 : 0 ≤ 1 - Real.exp (-(γ * τ)) := one_sub_exp_neg_nonneg (by positivity)
  have h1 : 1 - Real.exp (-(γ * τ)) ≤ γ * τ := one_sub_exp_neg_le _
  have hsq : (1 - Real.exp (-(γ * τ))) ^ 2 ≤ (γ * τ) ^ 2 := pow_le_pow_left₀ h0 h1 2
  rw [div_le_div_iff₀ (by positivity) hT]
  calc c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) * T
      ≤ c ^ 2 * (γ * τ) ^ 2 * Real.exp (-(2 * γ * t)) * T := by gcongr
    _ = c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) * (γ * T) := by ring

/-- TraceInformation's 1/t law: one mode carries at most `c² τ²/(2 e T t)`. -/
theorem traceInfo_le_inv_delay {c γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    traceInfo c γ τ t T ≤ c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
  refine (traceInfo_le_window hγ hτ hT).trans ?_
  have key : γ * Real.exp (-(2 * γ * t)) ≤ Real.exp (-1) / (2 * t) := by
    rw [le_div_iff₀ (by positivity)]
    have h := mul_exp_neg_le_exp_neg_one (2 * γ * t)
    calc γ * Real.exp (-(2 * γ * t)) * (2 * t) = 2 * γ * t * Real.exp (-(2 * γ * t)) := by ring
      _ ≤ Real.exp (-1) := h
  calc c ^ 2 * τ ^ 2 * γ * Real.exp (-(2 * γ * t)) / T
      = c ^ 2 * τ ^ 2 * (γ * Real.exp (-(2 * γ * t))) / T := by ring
    _ ≤ c ^ 2 * τ ^ 2 * (Real.exp (-1) / (2 * t)) / T := by gcongr
    _ = c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
        rw [Real.exp_neg]
        field_simp

/-- TraceInformation's ceiling over modes: `(Σᵢ cᵢ²) τ²/(2 e T t)`, whatever the spectrum. -/
theorem modes_traceInfo_le {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {τ t T : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) :
    ∑ i ∈ s, traceInfo (c i) (γ i) τ t T ≤ (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
  calc ∑ i ∈ s, traceInfo (c i) (γ i) τ t T ≤ ∑ i ∈ s, c i ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) :=
        Finset.sum_le_sum fun i hi => traceInfo_le_inv_delay (hγ i hi) hτ ht hT
    _ = (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * t) := by
        rw [Finset.sum_mul, Finset.sum_div]

/-! ## The reach -/

/-- **THE REACH IS AT MOST THE INPUT POWER.** A medium of independent modes that still reads a cue held for `τ` at
delay `t` with information at least `I > 0` has `t ≤ (Σᵢ cᵢ²) τ²/(2 e T I)`, whatever its spectrum. -/
theorem reach_le_power {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {τ t T I : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) (hI : 0 < I)
    (hread : I ≤ ∑ i ∈ s, traceInfo (c i) (γ i) τ t T) :
    t ≤ (∑ i ∈ s, c i ^ 2) * τ ^ 2 / (2 * Real.exp 1 * T * I) := by
  have h := hread.trans (modes_traceInfo_le s c γ hγ hτ ht hT)
  rw [le_div_iff₀ (by positivity)] at h
  rw [le_div_iff₀ (by positivity)]
  have e : t * (2 * Real.exp 1 * T * I) = I * (2 * Real.exp 1 * T * t) := by ring
  linarith

/-- **THE REACH GROWS AT MOST LINEARLY IN THE OSCILLATORS.** With every coupling at most `c₀` in size, a medium of `N`
modes reads no delay past `N c₀² τ²/(2 e T I)` at level `I`. -/
theorem reach_le_count {ι : Type*} (s : Finset ι) (c γ : ι → ℝ) {c₀ τ t T I : ℝ} (hγ : ∀ i ∈ s, 0 < γ i)
    (hc : ∀ i ∈ s, c i ^ 2 ≤ c₀ ^ 2) (hτ : 0 ≤ τ) (ht : 0 < t) (hT : 0 < T) (hI : 0 < I)
    (hread : I ≤ ∑ i ∈ s, traceInfo (c i) (γ i) τ t T) :
    t ≤ s.card * c₀ ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * I) := by
  refine (reach_le_power s c γ hγ hτ ht hT hI hread).trans ?_
  have hsum : ∑ i ∈ s, c i ^ 2 ≤ s.card * c₀ ^ 2 := by
    have h := Finset.sum_le_sum hc
    rw [Finset.sum_const, nsmul_eq_mul] at h
    exact h
  have hD : 0 < 2 * Real.exp 1 * T * I := by positivity
  apply div_le_div_of_nonneg_right _ hD.le
  exact mul_le_mul_of_nonneg_right hsum (sq_nonneg τ)

/-- `x e^{−x} ≤ 1 − e^{−x}` for every real `x` (from `e^x ≥ 1 + x`). -/
theorem mul_exp_neg_le_one_sub_exp_neg (x : ℝ) : x * Real.exp (-x) ≤ 1 - Real.exp (-x) := by
  have h := Real.add_one_le_exp x
  have hpos := Real.exp_pos (-x)
  have h2 : Real.exp (-x) * (x + 1) ≤ Real.exp (-x) * Real.exp x := mul_le_mul_of_nonneg_left h hpos.le
  have he : Real.exp (-x) * Real.exp x = 1 := by rw [← Real.exp_add]; simp
  rw [he] at h2
  have h3 : Real.exp (-x) * (x + 1) = x * Real.exp (-x) + Real.exp (-x) := by ring
  linarith

/-- **A RESONANT MODE CARRIES THE CUE.** A mode whose timescale is at least twice the delay (`2γt ≤ 1`), written for no
longer than the delay, carries at least `c² γ τ² e^{−2}/T` (within `2e` of the 1/t ceiling when `γ ≈ 1/(2t)`). -/
theorem traceInfo_ge_resonant {c γ τ t T : ℝ} (hγ : 0 < γ) (hτ : 0 ≤ τ) (hτt : τ ≤ t) (hT : 0 < T)
    (hres : 2 * γ * t ≤ 1) :
    c ^ 2 * γ * τ ^ 2 * Real.exp (-2) / T ≤ traceInfo c γ τ t T := by
  unfold traceInfo
  have h1 : γ * τ * Real.exp (-(γ * τ)) ≤ 1 - Real.exp (-(γ * τ)) := mul_exp_neg_le_one_sub_exp_neg (γ * τ)
  have hγτ : γ * τ ≤ γ * t := mul_le_mul_of_nonneg_left hτt hγ.le
  have hA : Real.exp (-1) ≤ Real.exp (-(γ * τ)) ^ 2 := by
    rw [sq, ← Real.exp_add]
    exact Real.exp_le_exp.2 (by linarith)
  have hB : Real.exp (-1) ≤ Real.exp (-(2 * γ * t)) := Real.exp_le_exp.2 (by linarith)
  have he2 : Real.exp (-2) = Real.exp (-1) * Real.exp (-1) := by rw [← Real.exp_add]; norm_num
  rw [div_le_div_iff₀ hT (by positivity)]
  calc c ^ 2 * γ * τ ^ 2 * Real.exp (-2) * (γ * T)
      = c ^ 2 * ((γ * τ) ^ 2 * Real.exp (-1)) * Real.exp (-1) * T := by rw [he2]; ring
    _ ≤ c ^ 2 * ((γ * τ) ^ 2 * Real.exp (-(γ * τ)) ^ 2) * Real.exp (-(2 * γ * t)) * T := by gcongr
    _ = c ^ 2 * (γ * τ * Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) * T := by ring
    _ ≤ c ^ 2 * (1 - Real.exp (-(γ * τ))) ^ 2 * Real.exp (-(2 * γ * t)) * T := by gcongr

/-- **LOG-SPACED TIMESCALES COVER EVERY DELAY.** With `b > 1` and `1 ≤ x ≤ bᴹ`, some `m ≤ M` has `x ≤ bᵐ ≤ b x`. -/
theorem logspaced_covers_real {b x : ℝ} (hb : 1 < b) {M : ℕ} (hx : 1 ≤ x) (hM : x ≤ b ^ M) :
    ∃ m ≤ M, x ≤ b ^ m ∧ b ^ m ≤ b * x := by
  classical
  have hex : ∃ m, x ≤ b ^ m := ⟨M, hM⟩
  let m := Nat.find hex
  have hm : x ≤ b ^ m := Nat.find_spec hex
  have hmM : m ≤ M := Nat.find_min' hex hM
  refine ⟨m, hmM, hm, ?_⟩
  rcases Nat.eq_zero_or_pos m with h0 | hpos
  · rw [h0, pow_zero]
    nlinarith
  · have hlt : ¬ (x ≤ b ^ (m - 1)) := Nat.find_min hex (Nat.sub_lt hpos one_pos)
    rw [not_le] at hlt
    have hsplit : b ^ m = b * b ^ (m - 1) := by
      rw [← pow_succ']
      congr 1
      omega
    rw [hsplit]
    exact mul_le_mul_of_nonneg_left hlt.le (by linarith)

/-- The information `n` independent copies of a bank with the log-spaced rates `b^{−m}` (`m = 0..M`), each coupled
with strength `c`, carry about a cue held for `τ` and read `t` later at temperature `T`. -/
noncomputable def bankInfo (n M : ℕ) (b c τ t T : ℝ) : ℝ :=
  n * ∑ m ∈ Finset.range (M + 1), traceInfo c (1 / b ^ m) τ t T

/-- **THE COPIED BANK READS EVERY DELAY IN ITS RANGE.** For `1 ≤ 2t ≤ bᴹ` and `τ ≤ t`, `n` copies of the log-spaced bank
carry at least `n c² τ² e^{−2}/(2 b T t)` about the cue. -/
theorem bankInfo_ge {n M : ℕ} {b c τ t T : ℝ} (hb : 1 < b) (hT : 0 < T) (hτ : 0 ≤ τ) (hτt : τ ≤ t)
    (h1 : 1 ≤ 2 * t) (hM : 2 * t ≤ b ^ M) :
    n * (c ^ 2 * τ ^ 2 * Real.exp (-2) / (2 * b * T * t)) ≤ bankInfo n M b c τ t T := by
  have hb0 : 0 < b := by linarith
  have ht0 : 0 < t := by linarith
  obtain ⟨m, hmM, hlo, hhi⟩ := logspaced_covers_real hb h1 hM
  have hbm : 0 < b ^ m := pow_pos hb0 m
  have hγ : 0 < 1 / b ^ m := by positivity
  have hres : 2 * (1 / b ^ m) * t ≤ 1 := by
    have e : 2 * (1 / b ^ m) * t = 2 * t / b ^ m := by ring
    rw [e, div_le_one hbm]
    exact hlo
  have hγlo : 1 / (b * (2 * t)) ≤ 1 / b ^ m := one_div_le_one_div_of_le hbm hhi
  have hterm : c ^ 2 * τ ^ 2 * Real.exp (-2) / (2 * b * T * t) ≤ traceInfo c (1 / b ^ m) τ t T := by
    refine le_trans ?_ (traceInfo_ge_resonant hγ hτ hτt hT hres)
    have hA : 0 ≤ c ^ 2 * τ ^ 2 * Real.exp (-2) / T := by positivity
    calc c ^ 2 * τ ^ 2 * Real.exp (-2) / (2 * b * T * t)
        = c ^ 2 * τ ^ 2 * Real.exp (-2) / T * (1 / (b * (2 * t))) := by field_simp
      _ ≤ c ^ 2 * τ ^ 2 * Real.exp (-2) / T * (1 / b ^ m) := mul_le_mul_of_nonneg_left hγlo hA
      _ = c ^ 2 * (1 / b ^ m) * τ ^ 2 * Real.exp (-2) / T := by ring
  have hsum : traceInfo c (1 / b ^ m) τ t T ≤ ∑ i ∈ Finset.range (M + 1), traceInfo c (1 / b ^ i) τ t T :=
    Finset.single_le_sum (f := fun i => traceInfo c (1 / b ^ i) τ t T)
      (fun i _ => traceInfo_nonneg (by positivity) hT) (Finset.mem_range.2 (by omega))
  unfold bankInfo
  exact mul_le_mul_of_nonneg_left (hterm.trans hsum) (Nat.cast_nonneg n)

/-- **THE REACH GROWS LINEARLY IN THE COPIES.** Every delay `t` in the bank's range (`1 ≤ 2t ≤ bᴹ`, `τ ≤ t`) with
`t ≤ n c² τ² e^{−2}/(2 b T I)` is read with information at least `I`. -/
theorem bank_reads_of_le {n M : ℕ} {b c τ t T I : ℝ} (hb : 1 < b) (hT : 0 < T) (hτ : 0 ≤ τ) (hτt : τ ≤ t)
    (h1 : 1 ≤ 2 * t) (hM : 2 * t ≤ b ^ M) (hI : 0 < I)
    (hreach : t ≤ n * c ^ 2 * τ ^ 2 * Real.exp (-2) / (2 * b * T * I)) :
    I ≤ bankInfo n M b c τ t T := by
  refine le_trans ?_ (bankInfo_ge hb hT hτ hτt h1 hM)
  have hb0 : 0 < b := by linarith
  have ht0 : 0 < t := by linarith
  rw [le_div_iff₀ (by positivity)] at hreach
  have e1 : (n : ℝ) * (c ^ 2 * τ ^ 2 * Real.exp (-2) / (2 * b * T * t))
      = n * c ^ 2 * τ ^ 2 * Real.exp (-2) / (2 * b * T * t) := by ring
  rw [e1, le_div_iff₀ (by positivity)]
  have e2 : I * (2 * b * T * t) = t * (2 * b * T * I) := by ring
  linarith

/-- The copied bank carries at most `n (M + 1)` times the single-mode 1/t ceiling. -/
theorem bankInfo_le {n M : ℕ} {b c τ t T : ℝ} (hb : 1 < b) (hT : 0 < T) (hτ : 0 ≤ τ) (ht : 0 < t) :
    bankInfo n M b c τ t T ≤ n * (M + 1) * (c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t)) := by
  have hb0 : 0 < b := by linarith
  have hs : ∑ m ∈ Finset.range (M + 1), traceInfo c (1 / b ^ m) τ t T
      ≤ (M + 1) * (c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t)) := by
    calc ∑ m ∈ Finset.range (M + 1), traceInfo c (1 / b ^ m) τ t T
        ≤ ∑ m ∈ Finset.range (M + 1), c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) :=
          Finset.sum_le_sum fun m _ => traceInfo_le_inv_delay (by positivity) hτ ht hT
      _ = (M + 1) * (c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t)) := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]
  unfold bankInfo
  calc (n : ℝ) * ∑ m ∈ Finset.range (M + 1), traceInfo c (1 / b ^ m) τ t T
      ≤ n * ((M + 1) * (c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t))) :=
        mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg n)
    _ = n * (M + 1) * (c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t)) := by ring

/-- **AND NO FURTHER THAN ITS OSCILLATORS ALLOW.** A delay read by the copied bank at level `I` satisfies
`t ≤ n (M + 1) c² τ²/(2 e T I)`: with `bank_reads_of_le`, the reach is linear in the `N = n (M + 1)` oscillators within
the factor `e b (M + 1)`. -/
theorem bank_reach_le {n M : ℕ} {b c τ t T I : ℝ} (hb : 1 < b) (hT : 0 < T) (hτ : 0 ≤ τ) (ht : 0 < t) (hI : 0 < I)
    (hread : I ≤ bankInfo n M b c τ t T) :
    t ≤ n * (M + 1) * c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * I) := by
  have h := hread.trans (bankInfo_le hb hT hτ ht)
  have e1 : (n : ℝ) * (M + 1) * (c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t))
      = n * (M + 1) * c ^ 2 * τ ^ 2 / (2 * Real.exp 1 * T * t) := by ring
  rw [e1, le_div_iff₀ (by positivity)] at h
  rw [le_div_iff₀ (by positivity)]
  have e2 : t * (2 * Real.exp 1 * T * I) = I * (2 * Real.exp 1 * T * t) := by ring
  linarith

/-! ## Bounded theorem-graph surface -/

def node_reach_le_count : NodeMeta :=
  { decl := ``reach_le_count, rung := 0, kind := .proven, root := .mathematics,
    title := "THE REACH IS AT MOST LINEAR IN THE OSCILLATORS: a medium of N independent modes (couplings at most c0) reads a cue at delay t with information I only if t <= N c0^2 tau^2/(2 e T I), whatever its spectrum",
    paper := "OscillatorReach.lean; TraceInformation.lean; DESIGN 11.146" }

def node_bank_reads_of_le : NodeMeta :=
  { decl := ``bank_reads_of_le, rung := 0, kind := .proven, root := .mathematics,
    title := "n copies of a log-spaced bank read every delay in its range up to n c^2 tau^2 e^-2/(2 b T I) at information I: the reach grows linearly in the copies, the rates needed only as its logarithm",
    paper := "OscillatorReach.lean; DESIGN 11.146" }

def node_bank_reach_le : NodeMeta :=
  { decl := ``bank_reach_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The copied bank reads no delay past n (M+1) c^2 tau^2/(2 e T I): its reach is linear in its oscillators within the factor e b (M+1)",
    paper := "OscillatorReach.lean; DESIGN 11.146" }

end Foundation.Rung0.OscillatorReach
