/-
Rung 0 (a substrate design, stated over its own representation) — HOW FAR BACK A BELL BANK CAN BE READ: THE READ
EXPONENT IS THE POWER-LAW EXPONENT OF FORGETTING, AND NORMALIZING THE WHOLE READING TRADES RETROACTIVE AGAINST
PROACTIVE INTERFERENCE, WITH a = 1/2 THE CRITICAL EXPONENT.

The organism keeps its recent past in a bank of slow units ("bells"; DESIGN 11.76): each memory slot has 6 bells with
log-spaced fading rates (1, 1/3, 1/9, 1/27, 1/81, 1/243 per presentation). An item strikes its slot's bells and the
strike fades as `ρ^lag` (`ρ = e^{-rate}`). At each item's onset the organism READS the bank: each bell is weighted by
its loss channel `(1 - ρ)` raised to the read exponent `a` (`read_exponent`; `a = 1` as built), and the whole reading
vector is normalized to unit length (a divisive broadcast) before memories match it. d369-d371: the history is in the
bank at every depth (a linear decoder reads the deciding item 8 back at 0.89-1.00) but the READING drowns it. In the
history world (context, then D - 1 shared fillers, then the target) the context's share of the reading's power fell
0.33 / 0.12 / 0.04 / 0.02 at D = 2 / 4 / 6 / 8 (a factor 16.5 ≈ 4^2 from D = 2 to 8, the a = 1 exponent below) and
the horizon was 4.

THE MODEL. A bell of rate `r` read at exponent `a` carries an item struck `j` presentations earlier at amplitude
`sepA a r j = (1 - r)^a r^j` (Part A). The item `t` back in the history (`t = 1` the most recent) is read at amplitude
`k t`; with one item per slot the normalized reading gives the oldest of `D` items the share
`share k D = k(D)² / ∑_{t=1}^{D} k(t)²` of its power (Part B). Parts B-D take the power-law kernel `k t = t^(-a)`;
the bridge shows the log-spaced bank's own kernel obeys the same laws within constants.

WHAT IS PROVEN (kernel-checked; Mathlib + PowerLawMemoryHorizon; no new axiom, no sorry):
Part A, the read exponent sets the forgetting law.
* `sepA_one`: at `a = 1` a bell's read is the canon's separation `(1 - r) r^j` (PowerLawTraceBank.sep).
* `sepA_le_inv_succ_rpow` (THE CEILING): for `0 ≤ r ≤ 1` and `0 ≤ a ≤ 1`, no bell read at exponent `a` carries lag `j`
  louder than `(1/(j+1))^a`.
* `logspaced_bank_sepA_ge` (THE BANK MEETS IT): with timescales `b^m` (`m = 0..M`, `b > 1`), every lag with
  `j + 1 ≤ b^M` is carried by some bell at least `e⁻¹ (1/(b (j+1)))^a`. Forgetting falls as `lag^(-a)`, within the
  constant `e b^a` of the ceiling: the read exponent IS the power-law exponent of forgetting.
Part B, the drowning law (whole-reading normalization).
* `share_le_inv_of_antitoneOn` (FLAT IS OPTIMAL): a kernel non-increasing over the `D` recent items gives the oldest at
  most `1/D`; `share_const`: the flat kernel attains `1/D`.
* `share_powerKernel_le` (THE DROWNING LAW): the kernel `t^(-a)` gives the oldest of `D` at most `D^(-2a)`.
* `share_powerKernel_ge` (BELOW CRITICAL): for `0 ≤ a < 1/2` the oldest keeps at least `(1 - 2a)/D`, within the factor
  `1 - 2a` of the flat optimum (via `sum_rpow_neg_le`: `∑_{t=1}^{D} t^(-p) ≤ D^(1-p)/(1-p)` for `0 ≤ p < 1`).
* `share_critical_ge`, `share_critical_le` (THE CRITICAL EXPONENT): at `a = 1/2` the oldest keeps between
  `1/(D (1 + log D))` and `1/(D log(D + 1))`: logarithmically below the flat optimum, both ways.
Part C, the proactive side: older items of the same kind at lags `P n` (`n = 1..N`, `P` the trial length).
* `proactive_sum_le`: for `a > 1/2` their total reading power is at most `P^(-2a) · 2a/(2a - 1)`, whatever `N`.
* `proactive_sum_tendsto_atTop`: for `a ≤ 1/2` and `P ≥ 1` it grows without bound in `N` (the canon's divergent
  power-law horizon, `PowerLawMemoryHorizon.powerLaw_memoryHorizon_tendsto_atTop`).
* `proactive_critical_log`: at `a = 1/2` it lies between `log(N + 1)/P` and `(1 + log N)/P`: logarithmic growth.
Part D, horizons at a readability line `B > 0` ("readable" = share ≥ B).
* `horizon_le_inv`: no non-increasing kernel reads deeper than `1/B`.
* `horizon_le_rpow`, `horizon_loss_channel`: the kernel `t^(-a)` (`a > 0`) reads no deeper than `B^(-1/(2a))`; as
  built (`a = 1`) that is `B^(-1/2) = 1/√B`.
* `readable_of_le`: for `0 ≤ a < 1/2` every depth `1 ≤ D ≤ (1 - 2a)/B` is readable; `readable_critical_of_le`: at
  `a = 1/2` every depth with `D (1 + log D) ≤ 1/B` is.
* `horizon_loss_channel_le_five`, `critical_reads_eight` (THE DATA'S LINE `B = 1/25`, between the working 0.065 and the
  failing 0.022): as built (`a = 1`) the readable depth is at most 5 (d369's horizon was 4); at `a = 1/2` depth 8 is
  readable (`share ≥ 1/(8 (1 + log 8)) > 1/25`).
The bridge, the bank's own kernel (from Part A to Parts B-D).
* `bankPower_le`, `bankPower_ge`: summed over the log-spaced bank's bells, the reading power of lag `j` lies between
  `(e⁻¹ (1/(b (j+1)))^a)²` (for `j + 1 ≤ b^M`) and `(M + 1) ((1/(j+1))^a)²` (for `a ≤ 1`).
* `share_le_of_bounds`, `share_ge_of_bounds`: the share is controlled by such power bounds alone.
* `bank_share_le`, `bank_share_ge`: the bank's own reading gives the oldest of `D` at most
  `(M + 1)(e b^a)² D^(-2a)`, and for `0 ≤ a < 1/2` with `D ≤ b^M` at least `(1 - 2a)/((M + 1)(e b^a)² D)`.
  The exponents of Parts B and D transfer to the bank; the constant `(M + 1)(e b^a)²` is loose (about 400 for the
  organism's bank at `a = 1`), so the numerical horizons of Part D are statements about the kernel `t^(-a)`.

THE TRADE (what the parts say together). The read exponent `a` is the forgetting exponent: read amplitude falls as
`lag^(-a)`, reading power as `lag^(-2a)`. ABOVE a = 1/2 the past is summable: all older items of a kind together hold
bounded power (C1), but the D - 1 more recent items drown the oldest as `D^(-2a)` (B3), a retroactive horizon
`B^(-1/(2a))` (D2). BELOW a = 1/2 the oldest of D stays within `1 - 2a` of the flat optimum `1/D` (B4, D3), but AT OR
BELOW a = 1/2 the past is not summable: every older item of a kind crowds the reading (C2), bounded only by the slowest
bell's timescale (a real bank's span is finite). a = 1/2 is the CRITICAL exponent: both sides are logarithmic there
(B5: the oldest of D keeps a share between `1/(D (1 + log D))` and `1/(D log(D + 1))`; C3: the past's power grows
between `log(N + 1)/P` and `(1 + log N)/P`).

SCOPE (what is NOT shown): no noise; one item per slot, each struck once with unit amplitude (strike depression and
the amp_mean adaptation are not modelled; StrikeDepression.lean treats the resource cycle separately); the rows'
learning and how memories match the normalized reading are not modelled: this is about the normalized reading's
share of power, not recall. The idealized kernel `t^(-a)` fixes the exponent, not the prefactor: the measured share at
D = 2 (0.33) is above that kernel's ceiling `2^(-2) = 1/4`, so the data agree with the a = 1 law in scaling, not in
level. The proactive count puts the older items at exact multiples of the trial length.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.PowerLawMemoryHorizon

namespace Foundation.Rung0.BankReadingHorizon

open Foundation.Meta
open Filter
open scoped Topology

/-! ## Part A: the read exponent sets the forgetting law -/

/-- A bell of rate `r` read at exponent `a`: its loss channel `(1 - r)` raised to `a` (a real power), times its fading
trace `rʲ` of an item struck `j` presentations before the read. `a = 1` is the bank as built (the canon's normalized
trace, `PowerLawTraceBank.sep`); `a = 0` reads every bell's raw trace. -/
noncomputable def sepA (a r : ℝ) (j : ℕ) : ℝ := (1 - r) ^ a * r ^ j

/-- **A3 (THE BRIDGE TO THE CANON).** At `a = 1` a bell's read is the canon's separation `(1 - r) rʲ`. -/
theorem sepA_one (r : ℝ) (j : ℕ) : sepA 1 r j = (1 - r) * r ^ j := by
  unfold sepA
  rw [Real.rpow_one]

/-- A bell's read is never negative. -/
theorem sepA_nonneg {a r : ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (j : ℕ) : 0 ≤ sepA a r j :=
  mul_nonneg (Real.rpow_nonneg (by linarith) a) (pow_nonneg hr0 j)

/-- The canon's ceiling (`PowerLawTraceBank.sep_le_inv_succ`, restated here since that file is not built in the
compile mirror): for `0 ≤ r ≤ 1`, `(1 - r) rʲ ≤ 1/(j+1)`. -/
theorem one_sub_mul_pow_le_inv_succ {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) (j : ℕ) :
    (1 - r) * r ^ j ≤ 1 / ((j : ℝ) + 1) := by
  -- (j+1) (1-r) r^j ≤ ∑_{k ≤ j} (1-r) r^k = 1 - r^(j+1) ≤ 1
  have hgeom : ∑ k ∈ Finset.range (j + 1), (1 - r) * r ^ k = 1 - r ^ (j + 1) := by
    rw [← Finset.mul_sum]
    have := geom_sum_mul r (j + 1)
    linarith [this]
  have hterm : ∀ k ∈ Finset.range (j + 1), (1 - r) * r ^ j ≤ (1 - r) * r ^ k := by
    intro k hk
    have hk' : k ≤ j := Nat.lt_succ_iff.mp (Finset.mem_range.mp hk)
    exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one h0 h1 hk') (by linarith)
  have hle : ((j : ℝ) + 1) * ((1 - r) * r ^ j) ≤ 1 - r ^ (j + 1) := by
    have := Finset.card_nsmul_le_sum (Finset.range (j + 1)) (fun k => (1 - r) * r ^ k) ((1 - r) * r ^ j) hterm
    rw [Finset.card_range, nsmul_eq_mul, hgeom] at this
    push_cast at this
    linarith
  have hpow : 0 ≤ r ^ (j + 1) := pow_nonneg h0 _
  have hpos : (0 : ℝ) < (j : ℝ) + 1 := by positivity
  rw [le_div_iff₀ hpos]
  linarith

/-- On `[0, 1]`, a power with exponent `a ∈ [0, 1]` can only raise a value: `x ≤ xᵃ`. -/
theorem le_rpow_of_le_one {x a : ℝ} (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (ha0 : 0 ≤ a) (ha1 : a ≤ 1) : x ≤ x ^ a := by
  have h := Real.rpow_le_rpow_of_exponent_ge' hx0 hx1 ha0 ha1
  rwa [Real.rpow_one] at h

/-- **A1 (THE CEILING AT READ EXPONENT a).** For `0 ≤ r ≤ 1` and `0 ≤ a ≤ 1`, no bell read at exponent `a` carries an
item `j` presentations back louder than `(1/(j+1))ᵃ`. -/
theorem sepA_le_inv_succ_rpow {a r : ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (j : ℕ) :
    sepA a r j ≤ (1 / ((j : ℝ) + 1)) ^ a := by
  unfold sepA
  have h1r : 0 ≤ 1 - r := by linarith
  have hpow0 : 0 ≤ r ^ j := pow_nonneg hr0 j
  have hpow1 : r ^ j ≤ 1 := pow_le_one₀ hr0 hr1
  calc (1 - r) ^ a * r ^ j ≤ (1 - r) ^ a * (r ^ j) ^ a :=
        mul_le_mul_of_nonneg_left (le_rpow_of_le_one hpow0 hpow1 ha0 ha1) (Real.rpow_nonneg h1r a)
    _ = ((1 - r) * r ^ j) ^ a := (Real.mul_rpow h1r hpow0).symm
    _ ≤ (1 / ((j : ℝ) + 1)) ^ a :=
        Real.rpow_le_rpow (mul_nonneg h1r hpow0) (one_sub_mul_pow_le_inv_succ hr0 hr1 j) ha0

/-- `(1 - 1/(j+1))ʲ ≥ e⁻¹` (the canon's `PowerLawTraceBank.pow_one_sub_inv_succ_ge`, restated). -/
theorem exp_neg_one_le_pow_one_sub_inv_succ (j : ℕ) : Real.exp (-1) ≤ (1 - 1 / ((j : ℝ) + 1)) ^ j := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp only [pow_zero]
    exact le_of_lt (Real.exp_lt_one_iff.mpr (by norm_num : (-1 : ℝ) < 0))
  · have hjr : (0 : ℝ) < j := by exact_mod_cast hj
    have hbase : 1 - 1 / ((j : ℝ) + 1) = ((1 : ℝ) + 1 / j)⁻¹ := by
      field_simp
      ring
    have hexp : ((1 : ℝ) + 1 / j) ^ j ≤ Real.exp 1 := by
      calc ((1 : ℝ) + 1 / j) ^ j ≤ (Real.exp (1 / j)) ^ j := by
            apply pow_le_pow_left₀ (by positivity)
            have := Real.add_one_le_exp (1 / (j : ℝ))
            linarith
        _ = Real.exp 1 := by
            rw [← Real.exp_nat_mul]
            congr 1
            field_simp
    rw [hbase, inv_pow, Real.exp_neg]
    exact inv_anti₀ (by positivity) hexp

/-- Log-spaced timescales cover every lag (the canon's `PowerLawTraceBank.logspaced_covers`, restated): with `b > 1`
and `j + 1 ≤ bᴹ`, some `m ≤ M` has `j + 1 ≤ bᵐ ≤ b (j + 1)`. -/
theorem logspaced_covers {b : ℝ} (hb : 1 < b) {M j : ℕ} (hM : (j : ℝ) + 1 ≤ b ^ M) :
    ∃ m ≤ M, (j : ℝ) + 1 ≤ b ^ m ∧ b ^ m ≤ b * ((j : ℝ) + 1) := by
  classical
  have hex : ∃ m, (j : ℝ) + 1 ≤ b ^ m := ⟨M, hM⟩
  let m := Nat.find hex
  have hm : (j : ℝ) + 1 ≤ b ^ m := Nat.find_spec hex
  have hmM : m ≤ M := Nat.find_min' hex hM
  refine ⟨m, hmM, hm, ?_⟩
  rcases Nat.eq_zero_or_pos m with h0 | hpos
  · rw [h0, pow_zero]
    have : (1 : ℝ) ≤ (j : ℝ) + 1 := by
      have : (0 : ℝ) ≤ j := Nat.cast_nonneg j
      linarith
    nlinarith
  · have hlt : ¬ ((j : ℝ) + 1 ≤ b ^ (m - 1)) := Nat.find_min hex (Nat.sub_lt hpos one_pos)
    rw [not_le] at hlt
    have hsplit : b ^ m = b * b ^ (m - 1) := by
      rw [← pow_succ']
      congr 1
      omega
    rw [hsplit]
    exact mul_le_mul_of_nonneg_left hlt.le (by linarith)

/-- **A2 (THE LOG-SPACED BANK MEETS THE CEILING).** With timescales `bᵐ` (`m = 0..M`, `b > 1`) and read exponent
`a ≥ 0`, every lag `j` with `j + 1 ≤ bᴹ` is carried by some bell at least `e⁻¹ (1/(b (j+1)))ᵃ`: forgetting falls as
`lag^(-a)`, within the constant `e bᵃ` of the ceiling `sepA_le_inv_succ_rpow`. -/
theorem logspaced_bank_sepA_ge {a b : ℝ} (hb : 1 < b) (ha : 0 ≤ a) {M j : ℕ} (hM : (j : ℝ) + 1 ≤ b ^ M) :
    ∃ m ≤ M, Real.exp (-1) * (1 / (b * ((j : ℝ) + 1))) ^ a ≤ sepA a (1 - 1 / b ^ m) j := by
  obtain ⟨m, hmM, hlo, hhi⟩ := logspaced_covers hb hM
  refine ⟨m, hmM, ?_⟩
  unfold sepA
  have hb0 : 0 < b := by linarith
  have hj1 : (0 : ℝ) < (j : ℝ) + 1 := by positivity
  have hτpos : (0 : ℝ) < b ^ m := lt_of_lt_of_le hj1 hlo
  have hfirst : 1 - (1 - 1 / b ^ m) = 1 / b ^ m := by ring
  rw [hfirst]
  -- the loss channel: (1/bᵐ)ᵃ ≥ (1/(b (j+1)))ᵃ
  have hchan : (1 / (b * ((j : ℝ) + 1))) ^ a ≤ (1 / b ^ m) ^ a :=
    Real.rpow_le_rpow (by positivity) (one_div_le_one_div_of_le hτpos hhi) ha
  -- the trace: (1 - 1/bᵐ)ʲ ≥ (1 - 1/(j+1))ʲ ≥ e⁻¹
  have hmono : (1 - 1 / ((j : ℝ) + 1)) ^ j ≤ (1 - 1 / b ^ m) ^ j := by
    apply pow_le_pow_left₀
    · rw [sub_nonneg, div_le_one hj1]
      have : (0 : ℝ) ≤ j := Nat.cast_nonneg j
      linarith
    · have : 1 / b ^ m ≤ 1 / ((j : ℝ) + 1) := one_div_le_one_div_of_le hj1 hlo
      linarith
  have htrace : Real.exp (-1) ≤ (1 - 1 / b ^ m) ^ j := (exp_neg_one_le_pow_one_sub_inv_succ j).trans hmono
  calc Real.exp (-1) * (1 / (b * ((j : ℝ) + 1))) ^ a
      = (1 / (b * ((j : ℝ) + 1))) ^ a * Real.exp (-1) := by ring
    _ ≤ (1 / b ^ m) ^ a * (1 - 1 / b ^ m) ^ j :=
        mul_le_mul hchan htrace (Real.exp_pos _).le (Real.rpow_nonneg (by positivity) a)

/-! ## Part B: the drowning law (whole-reading normalization) -/

/-- The share of the normalized reading's power held by the oldest of `D` items, when the item `t` presentations back
(`t = 1` the most recent) is read at amplitude `k t`: `k(D)² / ∑_{t=1}^{D} k(t)²`. -/
noncomputable def share (k : ℕ → ℝ) (D : ℕ) : ℝ := k D ^ 2 / ∑ t ∈ Finset.Icc 1 D, k t ^ 2

/-- **B1 (FLAT IS OPTIMAL).** For any reading kernel non-increasing over the `D` most recent items and not negative at
the oldest, the oldest item holds at most `1/D` of the normalized reading's power. -/
theorem share_le_inv_of_antitoneOn {k : ℕ → ℝ} {D : ℕ} (hanti : AntitoneOn k (Set.Icc 1 D)) (hD0 : 0 ≤ k D) :
    share k D ≤ 1 / (D : ℝ) := by
  unfold share
  rcases Nat.eq_zero_or_pos D with rfl | hDpos
  · simp
  have hDmem : D ∈ Set.Icc 1 D := ⟨hDpos, le_rfl⟩
  have hterm : ∀ t ∈ Finset.Icc 1 D, k D ^ 2 ≤ k t ^ 2 := by
    intro t ht
    have ht' := Finset.mem_Icc.mp ht
    have hle : k D ≤ k t := hanti ht' hDmem ht'.2
    exact pow_le_pow_left₀ hD0 hle 2
  have hsum : (D : ℝ) * k D ^ 2 ≤ ∑ t ∈ Finset.Icc 1 D, k t ^ 2 := by
    have := Finset.card_nsmul_le_sum (Finset.Icc 1 D) (fun t => k t ^ 2) (k D ^ 2) hterm
    rw [Nat.card_Icc, Nat.add_sub_cancel, nsmul_eq_mul] at this
    exact this
  rcases eq_or_lt_of_le hD0 with h0 | hpos
  · have hz : k D ^ 2 = 0 := by rw [← h0]; ring
    rw [hz, zero_div]
    positivity
  · have hDr : (0 : ℝ) < D := by exact_mod_cast hDpos
    have hS : 0 < ∑ t ∈ Finset.Icc 1 D, k t ^ 2 := lt_of_lt_of_le (by positivity) hsum
    rw [div_le_div_iff₀ hS hDr]
    linarith

/-- **B2 (THE FLAT READING ATTAINS IT).** A constant nonzero kernel gives the oldest of `D` items exactly `1/D`. -/
theorem share_const {c : ℝ} (hc : c ≠ 0) (D : ℕ) : share (fun _ => c) D = 1 / (D : ℝ) := by
  simp only [share]
  rw [Finset.sum_const, Nat.card_Icc, Nat.add_sub_cancel, nsmul_eq_mul, mul_comm, ← div_div,
    div_self (pow_ne_zero 2 hc)]

/-- The power-law reading kernel: the item `t` presentations back is read at amplitude `t^(-a)`. -/
noncomputable def powerKernel (a : ℝ) (t : ℕ) : ℝ := (t : ℝ) ^ (-a)

/-- The power-law kernel's reading power is `t^(-2a)`. -/
theorem powerKernel_sq (a : ℝ) (t : ℕ) : powerKernel a t ^ 2 = (t : ℝ) ^ (-(2 * a)) := by
  unfold powerKernel
  rw [← Real.rpow_mul_natCast (Nat.cast_nonneg t)]
  congr 1
  push_cast
  ring

/-- The most recent item alone already holds reading power `1`. -/
theorem one_le_sum_powerKernel_sq (a : ℝ) {D : ℕ} (hD : 1 ≤ D) :
    1 ≤ ∑ t ∈ Finset.Icc 1 D, powerKernel a t ^ 2 := by
  have h1 : (1 : ℕ) ∈ Finset.Icc 1 D := Finset.mem_Icc.mpr ⟨le_rfl, hD⟩
  have hf1 : powerKernel a 1 ^ 2 = 1 := by simp [powerKernel]
  calc (1 : ℝ) = powerKernel a 1 ^ 2 := hf1.symm
    _ ≤ ∑ t ∈ Finset.Icc 1 D, powerKernel a t ^ 2 :=
        Finset.single_le_sum (f := fun t => powerKernel a t ^ 2) (fun t _ => sq_nonneg _) h1

/-- **B3 (THE DROWNING LAW).** Read with the power-law kernel `t^(-a)`, the oldest of `D` items holds at most
`D^(-2a)` of the normalized reading's power (the most recent item alone holds power `1`). -/
theorem share_powerKernel_le (a : ℝ) {D : ℕ} (hD : 1 ≤ D) :
    share (powerKernel a) D ≤ (D : ℝ) ^ (-(2 * a)) := by
  unfold share
  rw [powerKernel_sq a D]
  have hS := one_le_sum_powerKernel_sq a hD
  have hnum : 0 ≤ (D : ℝ) ^ (-(2 * a)) := Real.rpow_nonneg (Nat.cast_nonneg D) _
  calc (D : ℝ) ^ (-(2 * a)) / ∑ t ∈ Finset.Icc 1 D, powerKernel a t ^ 2
      ≤ (D : ℝ) ^ (-(2 * a)) / 1 := div_le_div_of_nonneg_left hnum one_pos hS
    _ = (D : ℝ) ^ (-(2 * a)) := div_one _

/-- **THE DISCRETE STEP BELOW CRITICAL.** For `0 ≤ p < 1` and `t ≥ 1`, `(1 - p) t^(-p) ≤ t^(1-p) - (t-1)^(1-p)`: the
concavity of `x^(1-p)`, via Bernoulli's inequality for exponents in `[0, 1]`. -/
theorem rpow_neg_step_le {p t : ℝ} (hp0 : 0 ≤ p) (hp1 : p < 1) (ht : 1 ≤ t) :
    (1 - p) * t ^ (-p) ≤ t ^ (1 - p) - (t - 1) ^ (1 - p) := by
  have ht0 : 0 < t := by linarith
  have htne : t ≠ 0 := ht0.ne'
  have hs : -1 ≤ -(1 / t) := by
    have : 1 / t ≤ 1 := by rw [div_le_one ht0]; exact ht
    linarith
  have hB : (1 + -(1 / t)) ^ (1 - p) ≤ 1 + (1 - p) * -(1 / t) :=
    rpow_one_add_le_one_add_mul_self hs (by linarith) (by linarith)
  have htq : 0 < t ^ (1 - p) := Real.rpow_pos_of_pos ht0 _
  have hprod : t * (1 + -(1 / t)) = t - 1 := by
    rw [mul_add, mul_one, mul_neg, mul_one_div_cancel htne]
    ring
  have h1 : (t - 1) ^ (1 - p) = t ^ (1 - p) * (1 + -(1 / t)) ^ (1 - p) := by
    rw [← Real.mul_rpow ht0.le (by linarith), hprod]
  have h2 : t ^ (-p) = t ^ (1 - p) / t := by
    rw [← Real.rpow_sub_one htne]
    congr 1
    ring
  rw [h1, h2]
  have key := mul_le_mul_of_nonneg_left hB htq.le
  calc (1 - p) * (t ^ (1 - p) / t) = t ^ (1 - p) - t ^ (1 - p) * (1 + (1 - p) * -(1 / t)) := by ring
    _ ≤ t ^ (1 - p) - t ^ (1 - p) * (1 + -(1 / t)) ^ (1 - p) := sub_le_sub_left key _

/-- **THE SUM BOUND BELOW CRITICAL.** For `0 ≤ p < 1`, `∑_{t=1}^{D} t^(-p) ≤ D^(1-p)/(1-p)` (the integral comparison,
by telescoping the discrete step). -/
theorem sum_rpow_neg_le {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p < 1) (D : ℕ) :
    ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-p) ≤ (D : ℝ) ^ (1 - p) / (1 - p) := by
  have hq : 0 < 1 - p := by linarith
  induction D with
  | zero => simp [Real.zero_rpow hq.ne']
  | succ n ih =>
    rw [Finset.sum_Icc_succ_top (by omega)]
    have hstep := rpow_neg_step_le hp0 hp1 (t := ((n + 1 : ℕ) : ℝ)) (by exact_mod_cast Nat.le_add_left 1 n)
    have hcast : ((n + 1 : ℕ) : ℝ) - 1 = (n : ℝ) := by push_cast; ring
    rw [hcast] at hstep
    rw [le_div_iff₀ hq] at ih ⊢
    linarith

/-- **B4 (BELOW CRITICAL THE OLDEST STAYS READABLE AS 1/D).** For `0 ≤ a < 1/2`, the power-law reading gives the
oldest of `D` items at least `(1 - 2a)/D` of the normalized reading's power: within the factor `1 - 2a` of the flat
optimum `share_le_inv_of_antitoneOn`. -/
theorem share_powerKernel_ge {a : ℝ} (ha0 : 0 ≤ a) (ha1 : a < 1 / 2) {D : ℕ} (hD : 1 ≤ D) :
    (1 - 2 * a) / (D : ℝ) ≤ share (powerKernel a) D := by
  unfold share
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hDne : (D : ℝ) ≠ 0 := hDr.ne'
  have hq : 0 < 1 - 2 * a := by linarith
  have hqne : 1 - 2 * a ≠ 0 := hq.ne'
  have hsum_eq : ∑ t ∈ Finset.Icc 1 D, powerKernel a t ^ 2 = ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-(2 * a)) :=
    Finset.sum_congr rfl (fun t _ => powerKernel_sq a t)
  have h1 := one_le_sum_powerKernel_sq a hD
  rw [hsum_eq] at h1
  rw [hsum_eq, powerKernel_sq a D]
  have hS := sum_rpow_neg_le (p := 2 * a) (by linarith) (by linarith) D
  have hSpos : 0 < ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-(2 * a)) := by linarith
  rw [le_div_iff₀ hSpos]
  have hDq : (D : ℝ) ^ (1 - 2 * a) = (D : ℝ) * (D : ℝ) ^ (-(2 * a)) := by
    rw [show (1 : ℝ) - 2 * a = 1 + -(2 * a) by ring, Real.rpow_add hDr, Real.rpow_one]
  calc (1 - 2 * a) / (D : ℝ) * ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-(2 * a))
      ≤ (1 - 2 * a) / (D : ℝ) * ((D : ℝ) ^ (1 - 2 * a) / (1 - 2 * a)) :=
        mul_le_mul_of_nonneg_left hS (div_nonneg hq.le hDr.le)
    _ = (D : ℝ) ^ (-(2 * a)) := by
        rw [hDq, div_mul_div_comm, mul_comm (D : ℝ) (1 - 2 * a), mul_div_mul_left _ _ hqne,
          mul_div_assoc, mul_div_cancel₀ _ hDne]

/-- At the critical exponent the reading power is `1/t`. -/
theorem powerKernel_half_sq (t : ℕ) : powerKernel (1 / 2) t ^ 2 = (t : ℝ)⁻¹ := by
  rw [powerKernel_sq, show -(2 * (1 / 2 : ℝ)) = -1 by norm_num, Real.rpow_neg_one]

/-- **B5 (THE CRITICAL EXPONENT a = 1/2).** Read with `t^(-1/2)`, the oldest of `D` items keeps at least
`1/(D (1 + log D))` of the normalized reading's power: only logarithmically below the flat optimum. -/
theorem share_critical_ge {D : ℕ} (hD : 1 ≤ D) :
    1 / ((D : ℝ) * (1 + Real.log D)) ≤ share (powerKernel (1 / 2)) D := by
  unfold share
  simp_rw [powerKernel_half_sq]
  have hH : ∑ t ∈ Finset.Icc 1 D, (t : ℝ)⁻¹ ≤ 1 + Real.log D := by
    have h := harmonic_le_one_add_log D
    rw [harmonic_eq_sum_Icc] at h
    push_cast at h
    exact h
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hlog : 0 ≤ Real.log D := Real.log_nonneg (by exact_mod_cast hD)
  have h1mem : (1 : ℕ) ∈ Finset.Icc 1 D := Finset.mem_Icc.mpr ⟨le_rfl, hD⟩
  have hHge : (1 : ℝ) ≤ ∑ t ∈ Finset.Icc 1 D, (t : ℝ)⁻¹ := by
    have h := Finset.single_le_sum (f := fun t : ℕ => (t : ℝ)⁻¹)
      (fun t _ => inv_nonneg.mpr (Nat.cast_nonneg t)) h1mem
    simpa using h
  have hHpos : 0 < ∑ t ∈ Finset.Icc 1 D, (t : ℝ)⁻¹ := by linarith
  rw [div_le_div_iff₀ (mul_pos hDr (by linarith)) hHpos, inv_mul_cancel_left₀ hDr.ne']
  linarith

/-- **B5′ (THE CRITICAL SHARE IS LOGARITHMIC BOTH WAYS).** Read with `t^(-1/2)`, the oldest of `D` items holds at most
`1/(D log(D + 1))` of the normalized reading's power. -/
theorem share_critical_le {D : ℕ} (hD : 1 ≤ D) :
    share (powerKernel (1 / 2)) D ≤ 1 / ((D : ℝ) * Real.log (D + 1)) := by
  unfold share
  simp_rw [powerKernel_half_sq]
  have hH : Real.log (D + 1) ≤ ∑ t ∈ Finset.Icc 1 D, (t : ℝ)⁻¹ := by
    have h := log_add_one_le_harmonic D
    rw [harmonic_eq_sum_Icc] at h
    push_cast at h
    exact h
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hlogpos : 0 < Real.log ((D : ℝ) + 1) := Real.log_pos (by linarith)
  rw [div_le_div_iff₀ (by linarith) (mul_pos hDr hlogpos), one_mul, inv_mul_cancel_left₀ hDr.ne']
  exact hH

/-! ## Part C: the proactive side -/

/-- **THE STEP ABOVE CRITICAL (a tangent-line bound).** For `x > 0` and `s ≥ 0`, `1 + s (1 - x) ≤ x^(-s)`. -/
theorem one_add_mul_le_rpow_neg {x s : ℝ} (hx : 0 < x) (hs : 0 ≤ s) : 1 + s * (1 - x) ≤ x ^ (-s) := by
  rw [Real.rpow_def_of_pos hx]
  have h1 := Real.add_one_le_exp (Real.log x * -s)
  have h2 : s * Real.log x ≤ s * (x - 1) := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos hx) hs
  linarith

/-- **THE DISCRETE STEP ABOVE CRITICAL.** For `p > 1` and `t > 1`, `(p - 1) t^(-p) ≤ (t-1)^(1-p) - t^(1-p)`. -/
theorem rpow_neg_step_le_of_one_lt {p t : ℝ} (hp : 1 < p) (ht : 1 < t) :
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

/-- **THE SUM BOUND ABOVE CRITICAL.** For `p > 1`, `(∑_{n=1}^{N} n^(-p)) (p - 1) ≤ p - N^(1-p)`. -/
theorem sum_rpow_neg_mul_le {p : ℝ} (hp : 1 < p) (N : ℕ) :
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
      have hstep := rpow_neg_step_le_of_one_lt hp ht
      have hcast : ((n + 1 : ℕ) : ℝ) - 1 = (n : ℝ) := by push_cast; ring
      rw [hcast] at hstep
      linarith

/-- **C1 (ABOVE CRITICAL THE PAST STAYS BOUNDED).** For `a > 1/2`, the older items of one kind, at lags `P n`
(`n = 1..N`), hold a total reading power at most `P^(-2a) · 2a/(2a - 1)` under the kernel `t^(-a)`, whatever `N`. -/
theorem proactive_sum_le {a : ℝ} (ha : 1 / 2 < a) (P N : ℕ) :
    ∑ n ∈ Finset.Icc 1 N, powerKernel a (P * n) ^ 2 ≤ (P : ℝ) ^ (-(2 * a)) * (2 * a / (2 * a - 1)) := by
  have hp : 1 < 2 * a := by linarith
  have hsplit : ∀ n : ℕ, powerKernel a (P * n) ^ 2 = (P : ℝ) ^ (-(2 * a)) * (n : ℝ) ^ (-(2 * a)) := by
    intro n
    rw [powerKernel_sq, Nat.cast_mul, Real.mul_rpow (Nat.cast_nonneg P) (Nat.cast_nonneg n)]
  simp_rw [hsplit]
  rw [← Finset.mul_sum]
  refine mul_le_mul_of_nonneg_left ?_ (Real.rpow_nonneg (Nat.cast_nonneg P) _)
  have h := sum_rpow_neg_mul_le hp N
  have hN : 0 ≤ (N : ℝ) ^ (1 - 2 * a) := Real.rpow_nonneg (Nat.cast_nonneg N) _
  rw [le_div_iff₀ (by linarith)]
  linarith

/-- Re-indexing a sum over `t = 1..N` as a sum over `k = 0..N-1` of `f (k + 1)`. -/
theorem sum_Icc_one_eq_sum_range (f : ℕ → ℝ) (N : ℕ) :
    ∑ t ∈ Finset.Icc 1 N, f t = ∑ k ∈ Finset.range N, f (k + 1) := by
  induction N with
  | zero => simp
  | succ n ih => rw [Finset.sum_Icc_succ_top (by omega), ih, Finset.sum_range_succ]

/-- **C2 (AT OR BELOW CRITICAL THE PAST CROWDS IN).** For `a ≤ 1/2` and `P ≥ 1`, the older items of one kind, at lags
`P n`, hold a total reading power that grows without bound in `N`: it is the canon's divergent power-law horizon
(`PowerLawMemoryHorizon.powerLaw_memoryHorizon_tendsto_atTop`, amplitude `P^(-2a)`, exponent `2a ≤ 1`). -/
theorem proactive_sum_tendsto_atTop {a : ℝ} (ha : a ≤ 1 / 2) {P : ℕ} (hP : 1 ≤ P) :
    Tendsto (fun N => ∑ n ∈ Finset.Icc 1 N, powerKernel a (P * n) ^ 2) atTop atTop := by
  have hPpos : (0 : ℝ) < P := by exact_mod_cast hP
  have hA : 0 < (P : ℝ) ^ (-(2 * a)) := Real.rpow_pos_of_pos hPpos _
  have hcanon := PowerLawMemoryHorizon.powerLaw_memoryHorizon_tendsto_atTop (α := 2 * a) hA (by linarith)
  convert hcanon using 1
  funext N
  rw [sum_Icc_one_eq_sum_range]
  simp only [PowerLawMemoryHorizon.memoryHorizon, PowerLawMemoryHorizon.powerLawKernel]
  refine Finset.sum_congr rfl (fun k _ => ?_)
  have hk : (0 : ℝ) < (k : ℝ) + 1 := by positivity
  rw [powerKernel_sq, Nat.cast_mul, Real.mul_rpow (Nat.cast_nonneg P) (Nat.cast_nonneg _),
    Real.rpow_neg (Nat.cast_nonneg (k + 1)), abs_of_pos hk, div_eq_mul_inv]
  push_cast
  rfl

/-- **C3 (AT CRITICAL THE PAST CROWDS IN LOGARITHMICALLY).** At `a = 1/2` the older items of one kind at lags `P n`
(`n = 1..N`, `P ≥ 1`) hold a total reading power between `log(N + 1)/P` and `(1 + log N)/P`. -/
theorem proactive_critical_log {P : ℕ} (hP : 1 ≤ P) (N : ℕ) :
    Real.log (N + 1) / P ≤ ∑ n ∈ Finset.Icc 1 N, powerKernel (1 / 2) (P * n) ^ 2 ∧
      ∑ n ∈ Finset.Icc 1 N, powerKernel (1 / 2) (P * n) ^ 2 ≤ (1 + Real.log N) / P := by
  have hPr : (0 : ℝ) < P := by exact_mod_cast hP
  have hsum : ∑ n ∈ Finset.Icc 1 N, powerKernel (1 / 2) (P * n) ^ 2 =
      (∑ n ∈ Finset.Icc 1 N, (n : ℝ)⁻¹) / P := by
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl (fun n _ => ?_)
    rw [powerKernel_half_sq, Nat.cast_mul, div_eq_mul_inv, mul_inv, mul_comm]
  have hlo : Real.log (N + 1) ≤ ∑ n ∈ Finset.Icc 1 N, (n : ℝ)⁻¹ := by
    have h := log_add_one_le_harmonic N
    rw [harmonic_eq_sum_Icc] at h
    push_cast at h
    exact h
  have hhi : ∑ n ∈ Finset.Icc 1 N, (n : ℝ)⁻¹ ≤ 1 + Real.log N := by
    have h := harmonic_le_one_add_log N
    rw [harmonic_eq_sum_Icc] at h
    push_cast at h
    exact h
  rw [hsum]
  exact ⟨div_le_div_of_nonneg_right hlo hPr.le, div_le_div_of_nonneg_right hhi hPr.le⟩

/-! ## Part D: horizons at a readability line -/

/-- **D1 (NO READING SEES PAST 1/B).** For any kernel non-increasing over the `D` recent items and not negative at the
oldest, if the oldest of `D` items is readable (`share ≥ B > 0`) then `D ≤ 1/B`. -/
theorem horizon_le_inv {k : ℕ → ℝ} {D : ℕ} {B : ℝ} (hB : 0 < B) (hanti : AntitoneOn k (Set.Icc 1 D))
    (hD0 : 0 ≤ k D) (hread : B ≤ share k D) : (D : ℝ) ≤ 1 / B := by
  have h := hread.trans (share_le_inv_of_antitoneOn hanti hD0)
  rcases Nat.eq_zero_or_pos D with rfl | hDpos
  · rw [Nat.cast_zero]
    exact (one_div_pos.mpr hB).le
  · have hDr : (0 : ℝ) < D := by exact_mod_cast hDpos
    rw [le_div_iff₀ hB]
    rw [le_div_iff₀ hDr] at h
    linarith

/-- `x^(-(2a)) = ((xᵃ)²)⁻¹` for `x ≥ 0`. -/
theorem rpow_neg_two_mul {x : ℝ} (hx : 0 ≤ x) (a : ℝ) : x ^ (-(2 * a)) = ((x ^ a) ^ 2)⁻¹ := by
  rw [Real.rpow_neg hx, mul_comm (2 : ℝ) a, Real.rpow_mul hx, Real.rpow_two]

/-- **THE POWER-LAW HORIZON.** Read with `t^(-a)` (`a > 0`), the oldest of `D` items is readable (`share ≥ B > 0`)
only if `D ≤ B^(-1/(2a))`. -/
theorem horizon_le_rpow {a B : ℝ} (ha : 0 < a) (hB : 0 < B) {D : ℕ} (hread : B ≤ share (powerKernel a) D) :
    (D : ℝ) ≤ B ^ (-(1 / (2 * a))) := by
  rcases Nat.eq_zero_or_pos D with rfl | hD
  · rw [Nat.cast_zero]
    exact Real.rpow_nonneg hB.le _
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have h := hread.trans (share_powerKernel_le a hD)
  have hz : -(1 / (2 * a)) ≤ 0 := by
    have : 0 < 1 / (2 * a) := by positivity
    linarith
  have h2 := Real.rpow_le_rpow_of_nonpos hB h hz
  rw [← Real.rpow_mul hDr.le, neg_mul_neg, mul_one_div_cancel (by positivity), Real.rpow_one] at h2
  exact h2

/-- **D2 (THE LOSS CHANNEL AS BUILT, a = 1).** With `a = 1` the oldest of `D` items is readable at level `B > 0` only
if `D ≤ B^(-1/2) = 1/√B`. -/
theorem horizon_loss_channel {B : ℝ} (hB : 0 < B) {D : ℕ} (hread : B ≤ share (powerKernel 1) D) :
    (D : ℝ) ≤ B ^ (-(1 : ℝ) / 2) := by
  have h := horizon_le_rpow one_pos hB hread
  convert h using 2
  ring

/-- **D3 (BELOW CRITICAL THE HORIZON IS 1/B UP TO 1 - 2a).** For `0 ≤ a < 1/2` and `B > 0`, every depth
`1 ≤ D ≤ (1 - 2a)/B` is readable at level `B`. -/
theorem readable_of_le {a B : ℝ} (ha0 : 0 ≤ a) (ha1 : a < 1 / 2) (hB : 0 < B) {D : ℕ} (hD : 1 ≤ D)
    (hdepth : (D : ℝ) ≤ (1 - 2 * a) / B) : B ≤ share (powerKernel a) D := by
  refine le_trans ?_ (share_powerKernel_ge ha0 ha1 hD)
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  rw [le_div_iff₀ hDr]
  rw [le_div_iff₀ hB] at hdepth
  linarith

/-- **D3′ (AT CRITICAL THE HORIZON IS 1/B UP TO A LOGARITHM).** At `a = 1/2` and `B > 0`, every depth `D ≥ 1` with
`D (1 + log D) ≤ 1/B` is readable at level `B`. -/
theorem readable_critical_of_le {B : ℝ} (hB : 0 < B) {D : ℕ} (hD : 1 ≤ D)
    (hdepth : (D : ℝ) * (1 + Real.log D) ≤ 1 / B) : B ≤ share (powerKernel (1 / 2)) D := by
  refine le_trans ?_ (share_critical_ge hD)
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hlog : 0 ≤ Real.log D := Real.log_nonneg (by exact_mod_cast hD)
  have hX : 0 < (D : ℝ) * (1 + Real.log D) := mul_pos hDr (by linarith)
  rw [le_div_iff₀ hX]
  rw [le_div_iff₀ hB] at hdepth
  linarith

/-- **D4a (THE DATA, a = 1).** With the loss channel as built and the readability line `B = 1/25` (between the working
0.065 and the failing 0.022), the readable depth is at most `5` (d369's horizon was 4). -/
theorem horizon_loss_channel_le_five {D : ℕ} (hread : (1 : ℝ) / 25 ≤ share (powerKernel 1) D) : D ≤ 5 := by
  rcases Nat.eq_zero_or_pos D with rfl | hD
  · omega
  have h := hread.trans (share_powerKernel_le 1 hD)
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hpow : (D : ℝ) ^ (-(2 * (1 : ℝ))) = 1 / (D : ℝ) ^ 2 := by
    rw [show -(2 * (1 : ℝ)) = -((2 : ℕ) : ℝ) by norm_num, Real.rpow_neg hDr.le, Real.rpow_natCast, one_div]
  rw [hpow, div_le_div_iff₀ (by norm_num) (by positivity)] at h
  have hD5 : (D : ℝ) ≤ 5 := by nlinarith
  exact_mod_cast hD5

/-- **D4b (THE DATA, a = 1/2).** At the critical exponent the oldest of 8 items keeps more than `1/25` of the reading's
power: `share ≥ 1/(8 (1 + log 8)) > 1/25` (`8 (1 + log 8) ≈ 24.64`). -/
theorem critical_reads_eight :
    (1 : ℝ) / 25 < 1 / (8 * (1 + Real.log 8)) ∧ 1 / (8 * (1 + Real.log 8)) ≤ share (powerKernel (1 / 2)) 8 := by
  constructor
  · have hlog8 : Real.log 8 = 3 * Real.log 2 := by
      rw [show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow, Nat.cast_ofNat]
    have h2 := Real.log_two_lt_d9
    have hpos : 0 < Real.log 2 := Real.log_pos (by norm_num)
    rw [hlog8, div_lt_div_iff₀ (by norm_num) (by linarith)]
    linarith
  · have h := share_critical_ge (D := 8) (by norm_num)
    exact_mod_cast h

/-- **D4c (FIVE DEEP IS THE MOST THE LOSS CHANNEL CAN READ; THE CRITICAL READING CLEARS EIGHT).** The two exponents
at the line `B = 1/25`, side by side: as built (`a = 1`) a readable depth is at most 5, at `a = 1/2` depth 8 is
readable. -/
theorem loss_channel_vs_critical :
    (∀ D : ℕ, (1 : ℝ) / 25 ≤ share (powerKernel 1) D → D ≤ 5) ∧
      (1 : ℝ) / 25 ≤ share (powerKernel (1 / 2)) 8 :=
  ⟨fun _ h => horizon_loss_channel_le_five h,
    le_trans critical_reads_eight.1.le critical_reads_eight.2⟩

/-! ## The bridge: the bank's own kernel obeys the same laws, within constants -/

/-- The reading power a log-spaced bank (timescales `bᵐ`, `m = 0..M`) gives an item struck `j` presentations before the
read: the sum over its bells of their squared reads. -/
noncomputable def bankPower (a b : ℝ) (M j : ℕ) : ℝ :=
  ∑ m ∈ Finset.range (M + 1), sepA a (1 - 1 / b ^ m) j ^ 2

theorem bankPower_nonneg (a b : ℝ) (M j : ℕ) : 0 ≤ bankPower a b M j :=
  Finset.sum_nonneg (fun _ _ => sq_nonneg _)

/-- **THE BANK'S POWER CEILING.** For `0 ≤ a ≤ 1` and `b ≥ 1`, the bank reads lag `j` with power at most
`(M + 1) ((1/(j+1))ᵃ)²`. -/
theorem bankPower_le {a b : ℝ} (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb : 1 ≤ b) (M j : ℕ) :
    bankPower a b M j ≤ ((M : ℝ) + 1) * ((1 / ((j : ℝ) + 1)) ^ a) ^ 2 := by
  have hb0 : 0 < b := by linarith
  have hterm : ∀ m ∈ Finset.range (M + 1),
      sepA a (1 - 1 / b ^ m) j ^ 2 ≤ ((1 / ((j : ℝ) + 1)) ^ a) ^ 2 := by
    intro m _
    have hbm : 1 ≤ b ^ m := one_le_pow₀ hb
    have hbm0 : 0 < b ^ m := by positivity
    have hinv1 : 1 / b ^ m ≤ 1 := by rw [div_le_one hbm0]; exact hbm
    have hinv0 : 0 ≤ 1 / b ^ m := by positivity
    have hr0 : 0 ≤ 1 - 1 / b ^ m := by linarith
    have hr1 : 1 - 1 / b ^ m ≤ 1 := by linarith
    exact pow_le_pow_left₀ (sepA_nonneg hr0 hr1 j) (sepA_le_inv_succ_rpow hr0 hr1 ha0 ha1 j) 2
  unfold bankPower
  calc ∑ m ∈ Finset.range (M + 1), sepA a (1 - 1 / b ^ m) j ^ 2
      ≤ ∑ _m ∈ Finset.range (M + 1), ((1 / ((j : ℝ) + 1)) ^ a) ^ 2 := Finset.sum_le_sum hterm
    _ = ((M : ℝ) + 1) * ((1 / ((j : ℝ) + 1)) ^ a) ^ 2 := by
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]

/-- **THE BANK'S POWER FLOOR.** For `a ≥ 0`, `b > 1` and `j + 1 ≤ bᴹ`, the bank reads lag `j` with power at least
`(e⁻¹ (1/(b (j+1)))ᵃ)²` (the matched bell of `logspaced_bank_sepA_ge` alone). -/
theorem bankPower_ge {a b : ℝ} (ha : 0 ≤ a) (hb : 1 < b) {M j : ℕ} (hM : (j : ℝ) + 1 ≤ b ^ M) :
    (Real.exp (-1) * (1 / (b * ((j : ℝ) + 1))) ^ a) ^ 2 ≤ bankPower a b M j := by
  obtain ⟨m, hmM, hm⟩ := logspaced_bank_sepA_ge hb ha hM
  have hb0 : 0 < b := by linarith
  have hlow0 : 0 ≤ Real.exp (-1) * (1 / (b * ((j : ℝ) + 1))) ^ a := by positivity
  calc (Real.exp (-1) * (1 / (b * ((j : ℝ) + 1))) ^ a) ^ 2
      ≤ sepA a (1 - 1 / b ^ m) j ^ 2 := pow_le_pow_left₀ hlow0 hm 2
    _ ≤ bankPower a b M j :=
        Finset.single_le_sum (f := fun m => sepA a (1 - 1 / b ^ m) j ^ 2)
          (fun i _ => sq_nonneg _) (Finset.mem_range.mpr (by omega))

/-- The bank's read amplitude for the item `t` back in the history (`t = 1` the most recent, struck `t - 1`
presentations before the read): the root of its reading power. (Reading one presentation later shifts every lag by one,
which changes only the constants below.) -/
noncomputable def bankKernel (a b : ℝ) (M t : ℕ) : ℝ := Real.sqrt (bankPower a b M (t - 1))

theorem bankKernel_sq (a b : ℝ) (M t : ℕ) : bankKernel a b M t ^ 2 = bankPower a b M (t - 1) :=
  Real.sq_sqrt (bankPower_nonneg a b M (t - 1))

/-- **THE MOST RECENT ITEM ALONE DROWNS THE OLDEST.** If the most recent item is read with power at least `L₁ > 0` and
the oldest of `D` with power at most `U`, the oldest's share is at most `U / L₁`. -/
theorem share_le_of_bounds {k : ℕ → ℝ} {D : ℕ} (hD : 1 ≤ D) {L₁ U : ℝ} (hL₁ : 0 < L₁)
    (h1 : L₁ ≤ k 1 ^ 2) (hU : k D ^ 2 ≤ U) : share k D ≤ U / L₁ := by
  unfold share
  have hmem : (1 : ℕ) ∈ Finset.Icc 1 D := Finset.mem_Icc.mpr ⟨le_rfl, hD⟩
  have hS : k 1 ^ 2 ≤ ∑ t ∈ Finset.Icc 1 D, k t ^ 2 :=
    Finset.single_le_sum (f := fun t => k t ^ 2) (fun t _ => sq_nonneg (k t)) hmem
  have hSpos : 0 < ∑ t ∈ Finset.Icc 1 D, k t ^ 2 := by linarith
  calc k D ^ 2 / ∑ t ∈ Finset.Icc 1 D, k t ^ 2 ≤ U / ∑ t ∈ Finset.Icc 1 D, k t ^ 2 :=
        div_le_div_of_nonneg_right hU hSpos.le
    _ ≤ U / L₁ := div_le_div_of_nonneg_left (le_trans (sq_nonneg _) hU) hL₁ (le_trans h1 hS)

/-- **THE OLDEST KEEPS ITS SHARE WHEN EVERY ITEM IS BOUNDED.** If the oldest of `D` items is read with power at least
`L > 0` and every item `t ≤ D` with power at most `U t`, the oldest's share is at least `L / ∑ U`. -/
theorem share_ge_of_bounds {k U : ℕ → ℝ} {D : ℕ} (hD : 1 ≤ D) {L : ℝ} (hL : 0 < L) (hLD : L ≤ k D ^ 2)
    (hU : ∀ t ∈ Finset.Icc 1 D, k t ^ 2 ≤ U t) :
    L / ∑ t ∈ Finset.Icc 1 D, U t ≤ share k D := by
  unfold share
  have hmem : D ∈ Finset.Icc 1 D := Finset.mem_Icc.mpr ⟨hD, le_rfl⟩
  have hkS : k D ^ 2 ≤ ∑ t ∈ Finset.Icc 1 D, k t ^ 2 :=
    Finset.single_le_sum (f := fun t => k t ^ 2) (fun t _ => sq_nonneg (k t)) hmem
  have hSpos : 0 < ∑ t ∈ Finset.Icc 1 D, k t ^ 2 := by linarith
  have hS : ∑ t ∈ Finset.Icc 1 D, k t ^ 2 ≤ ∑ t ∈ Finset.Icc 1 D, U t := Finset.sum_le_sum hU
  calc L / ∑ t ∈ Finset.Icc 1 D, U t ≤ k D ^ 2 / ∑ t ∈ Finset.Icc 1 D, U t :=
        div_le_div_of_nonneg_right hLD (by linarith)
    _ ≤ k D ^ 2 / ∑ t ∈ Finset.Icc 1 D, k t ^ 2 :=
        div_le_div_of_nonneg_left (sq_nonneg _) hSpos hS

/-- **THE BANK DROWNS THE OLDEST AS D^(-2a) TOO.** For `0 ≤ a ≤ 1` and `b > 1`, the log-spaced bank's own reading gives
the oldest of `D` items at most `(M + 1)(e bᵃ)² D^(-2a)` of the reading's power: the drowning law
`share_powerKernel_le` within the constant `(M + 1)(e bᵃ)²`. -/
theorem bank_share_le {a b : ℝ} (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb : 1 < b) (M : ℕ) {D : ℕ} (hD : 1 ≤ D) :
    share (bankKernel a b M) D ≤ ((M : ℝ) + 1) * (Real.exp 1 * b ^ a) ^ 2 * (D : ℝ) ^ (-(2 * a)) := by
  have hb0 : 0 < b := by linarith
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hcast : ((D - 1 : ℕ) : ℝ) + 1 = D := by
    rw [Nat.cast_sub hD]
    push_cast
    ring
  have h1 : (Real.exp (-1) * (1 / b) ^ a) ^ 2 ≤ bankKernel a b M 1 ^ 2 := by
    have h := bankPower_ge ha0 hb (M := M) (j := 0) (by
      rw [Nat.cast_zero, zero_add]
      exact one_le_pow₀ hb.le)
    rw [Nat.cast_zero, zero_add, mul_one] at h
    rw [bankKernel_sq]
    exact h
  have hU : bankKernel a b M D ^ 2 ≤ ((M : ℝ) + 1) * ((1 / (D : ℝ)) ^ a) ^ 2 := by
    rw [bankKernel_sq]
    have h := bankPower_le ha0 ha1 hb.le M (D - 1)
    rw [hcast] at h
    exact h
  have hL1 : 0 < (Real.exp (-1) * (1 / b) ^ a) ^ 2 := by positivity
  refine (share_le_of_bounds hD hL1 h1 hU).trans (le_of_eq ?_)
  have hX : 0 < (D : ℝ) ^ a := Real.rpow_pos_of_pos hDr a
  have hY : 0 < b ^ a := Real.rpow_pos_of_pos hb0 a
  have hE : 0 < Real.exp 1 := Real.exp_pos 1
  have hXne := hX.ne'
  have hYne := hY.ne'
  have hEne := hE.ne'
  rw [Real.div_rpow zero_le_one hDr.le, Real.div_rpow zero_le_one hb0.le, Real.one_rpow,
    rpow_neg_two_mul hDr.le, Real.exp_neg]
  field_simp

/-- **BELOW CRITICAL THE BANK KEEPS THE OLDEST AS 1/D.** For `0 ≤ a < 1/2`, `b > 1` and `D ≤ bᴹ` (every lag inside the
bank's span), the bank's own reading gives the oldest of `D` items at least `(1 - 2a)/((M + 1)(e bᵃ)² D)`:
`share_powerKernel_ge` within the same constant. -/
theorem bank_share_ge {a b : ℝ} (ha0 : 0 ≤ a) (ha1 : a < 1 / 2) (hb : 1 < b) {M D : ℕ} (hD : 1 ≤ D)
    (hspan : (D : ℝ) ≤ b ^ M) :
    (1 - 2 * a) / (((M : ℝ) + 1) * (Real.exp 1 * b ^ a) ^ 2 * D) ≤ share (bankKernel a b M) D := by
  have hb0 : 0 < b := by linarith
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hcast : ((D - 1 : ℕ) : ℝ) + 1 = D := by
    rw [Nat.cast_sub hD]
    push_cast
    ring
  have hLD : (Real.exp (-1) * (1 / (b * (D : ℝ))) ^ a) ^ 2 ≤ bankKernel a b M D ^ 2 := by
    rw [bankKernel_sq]
    have h := bankPower_ge ha0 hb (M := M) (j := D - 1) (by rw [hcast]; exact hspan)
    rw [hcast] at h
    exact h
  have hU : ∀ t ∈ Finset.Icc 1 D, bankKernel a b M t ^ 2 ≤ ((M : ℝ) + 1) * (t : ℝ) ^ (-(2 * a)) := by
    intro t ht
    have ht1 : 1 ≤ t := (Finset.mem_Icc.mp ht).1
    have htr : (0 : ℝ) < t := by exact_mod_cast ht1
    have hcast' : ((t - 1 : ℕ) : ℝ) + 1 = t := by
      rw [Nat.cast_sub ht1]
      push_cast
      ring
    rw [bankKernel_sq]
    have h := bankPower_le ha0 (by linarith) hb.le M (t - 1)
    rw [hcast'] at h
    have he : ((1 / (t : ℝ)) ^ a) ^ 2 = (t : ℝ) ^ (-(2 * a)) := by
      rw [Real.div_rpow zero_le_one htr.le, Real.one_rpow, rpow_neg_two_mul htr.le, one_div, inv_pow]
    rw [he] at h
    exact h
  have hLpos : 0 < (Real.exp (-1) * (1 / (b * (D : ℝ))) ^ a) ^ 2 := by positivity
  refine le_trans ?_ (share_ge_of_bounds hD hLpos hLD hU)
  have hS := sum_rpow_neg_le (p := 2 * a) (by linarith) (by linarith) D
  have h1 : (1 : ℝ) ≤ ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-(2 * a)) := by
    have h := one_le_sum_powerKernel_sq a hD
    rwa [Finset.sum_congr rfl (fun t _ => powerKernel_sq a t)] at h
  have hSpos : 0 < ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-(2 * a)) := by linarith
  have hM1 : (0 : ℝ) < (M : ℝ) + 1 := by positivity
  have hq : 0 < 1 - 2 * a := by linarith
  rw [← Finset.mul_sum]
  calc (1 - 2 * a) / (((M : ℝ) + 1) * (Real.exp 1 * b ^ a) ^ 2 * D)
      = (Real.exp (-1) * (1 / (b * (D : ℝ))) ^ a) ^ 2 /
          (((M : ℝ) + 1) * ((D : ℝ) ^ (1 - 2 * a) / (1 - 2 * a))) := by
        have hX : 0 < (D : ℝ) ^ a := Real.rpow_pos_of_pos hDr a
        have hY : 0 < b ^ a := Real.rpow_pos_of_pos hb0 a
        have hE : 0 < Real.exp 1 := Real.exp_pos 1
        have hXne := hX.ne'
        have hYne := hY.ne'
        have hEne := hE.ne'
        have hqne := hq.ne'
        have hDne := hDr.ne'
        have hM1ne := hM1.ne'
        rw [Real.div_rpow zero_le_one (by positivity), Real.one_rpow, Real.mul_rpow hb0.le hDr.le,
          Real.exp_neg, show (1 : ℝ) - 2 * a = 1 + -(2 * a) by ring, Real.rpow_add hDr, Real.rpow_one,
          rpow_neg_two_mul hDr.le]
        field_simp
    _ ≤ (Real.exp (-1) * (1 / (b * (D : ℝ))) ^ a) ^ 2 /
          (((M : ℝ) + 1) * ∑ t ∈ Finset.Icc 1 D, (t : ℝ) ^ (-(2 * a))) :=
        div_le_div_of_nonneg_left hLpos.le (mul_pos hM1 hSpos) (mul_le_mul_of_nonneg_left hS hM1.le)

/-! ## Bounded theorem-graph surface -/

def node_sepA_le_inv_succ_rpow : NodeMeta :=
  { decl := ``sepA_le_inv_succ_rpow, rung := 0, kind := .proven, root := .mathematics,
    title := "A bell read at exponent a in [0, 1] carries an item j presentations back at most (1/(j+1))^a: the read exponent caps forgetting at lag^(-a)",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_logspaced_bank_sepA_ge : NodeMeta :=
  { decl := ``logspaced_bank_sepA_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "A log-spaced bell bank (timescales b^m) read at exponent a carries every lag j with j + 1 <= b^M at least e^-1 (1/(b (j+1)))^a: forgetting falls as lag^(-a), within e b^a of the ceiling",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_share_le_inv_of_antitoneOn : NodeMeta :=
  { decl := ``share_le_inv_of_antitoneOn, rung := 0, kind := .proven, root := .mathematics,
    title := "FLAT IS OPTIMAL: under whole-reading normalization, a non-increasing reading kernel gives the oldest of D items at most 1/D of the reading's power",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_share_powerKernel_le : NodeMeta :=
  { decl := ``share_powerKernel_le, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DROWNING LAW: read with the kernel t^(-a) and normalized, the oldest of D items holds at most D^(-2a) of the reading's power",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)",
    imports := ["receipt: d369-d371, the context's share of the reading's power fell 0.33/0.12/0.04/0.02 at D = 2/4/6/8 (about D^-2, the a = 1 exponent)"] }

def node_share_powerKernel_ge : NodeMeta :=
  { decl := ``share_powerKernel_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "BELOW CRITICAL: for 0 <= a < 1/2 the kernel t^(-a) leaves the oldest of D items at least (1 - 2a)/D of the normalized reading's power",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_share_critical_ge : NodeMeta :=
  { decl := ``share_critical_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "THE CRITICAL EXPONENT a = 1/2: the kernel t^(-1/2) leaves the oldest of D items at least 1/(D (1 + log D)) of the normalized reading's power (and at most 1/(D log(D + 1)), share_critical_le)",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_proactive_sum_le : NodeMeta :=
  { decl := ``proactive_sum_le, rung := 0, kind := .proven, root := .mathematics,
    title := "ABOVE CRITICAL THE PAST STAYS BOUNDED: for a > 1/2 the older items of a kind at lags P n hold total reading power at most P^(-2a) 2a/(2a - 1), whatever their number",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_proactive_sum_tendsto_atTop : NodeMeta :=
  { decl := ``proactive_sum_tendsto_atTop, rung := 0, kind := .proven, root := .mathematics,
    title := "AT OR BELOW CRITICAL THE PAST CROWDS IN: for a <= 1/2 the older items of a kind at lags P n hold a total reading power that diverges with their number",
    paper := "BankReadingHorizon.lean; PowerLawMemoryHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_proactive_critical_log : NodeMeta :=
  { decl := ``proactive_critical_log, rung := 0, kind := .proven, root := .mathematics,
    title := "AT CRITICAL THE PAST CROWDS IN LOGARITHMICALLY: at a = 1/2 the older items of a kind at lags P n (n = 1..N) hold total reading power between log(N + 1)/P and (1 + log N)/P",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_horizon_le_rpow : NodeMeta :=
  { decl := ``horizon_le_rpow, rung := 0, kind := .proven, root := .mathematics,
    title := "THE POWER-LAW HORIZON: read with t^(-a), a > 0, the oldest of D items is readable at share B only if D <= B^(-1/(2a)) (1/sqrt B as built, a = 1)",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_readable_of_le : NodeMeta :=
  { decl := ``readable_of_le, rung := 0, kind := .proven, root := .mathematics,
    title := "BELOW CRITICAL THE HORIZON IS 1/B: for 0 <= a < 1/2 every depth D <= (1 - 2a)/B is readable at share B",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_loss_channel_vs_critical : NodeMeta :=
  { decl := ``loss_channel_vs_critical, rung := 0, kind := .proven, root := .mathematics,
    title := "At the readability line 1/25, the loss channel as built (a = 1) reads at most 5 deep while the critical exponent a = 1/2 reads 8 deep",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)",
    imports := ["receipt: d369, the organism's horizon was 4 with a = 1; the line 1/25 sits between the working share 0.065 and the failing 0.022"] }

def node_bank_share_le : NodeMeta :=
  { decl := ``bank_share_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The log-spaced bank's own normalized reading gives the oldest of D items at most (M + 1)(e b^a)^2 D^(-2a): the drowning exponent transfers from t^(-a) to the bank",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

def node_bank_share_ge : NodeMeta :=
  { decl := ``bank_share_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Below critical (a < 1/2) the log-spaced bank's own normalized reading gives the oldest of D <= b^M items at least (1 - 2a)/((M + 1)(e b^a)^2 D)",
    paper := "BankReadingHorizon.lean; DESIGN 11.140-11.141 (d369-d372)" }

end Foundation.Rung0.BankReadingHorizon
