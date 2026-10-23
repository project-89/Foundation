/-
Rung 0 (a substrate design, stated over its own representation) — A BANK OF FADING TRACES WITH LOG-SPACED TIMESCALES
REMEMBERS EVERY LAG UP TO ITS SLOWEST TIMESCALE WITH A MARGIN FALLING ONLY AS 1/LAG, WHICH NO SINGLE TRACE CAN BEAT;
A SINGLE TRACE FORGETS GEOMETRICALLY.

The resonant organism (v15/RESONANT_ORGANISM.md; DESIGN 11.54 section 5b) keeps its recent past in a bank of slow
units, each a fading trace of the input with its own rate. One unit with rate `r` holds the normalized trace
`(1 - r) ∑ₖ rᵏ x(lag k)`. Two histories that differ only `j` items back (by `Δ`) leave traces that differ by
`(1 - r) rʲ Δ`: the unit's SEPARATION at lag `j` is `sep r j = (1 - r) rʲ`.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `trace_sub_of_differ_at`: histories differing only at lag `j` leave normalized traces differing by `sep r j • Δ`
  (linearity; any real normed space of items).
* `sep_le_inv_succ` (THE CEILING): for `0 ≤ r ≤ 1`, `sep r j ≤ 1/(j+1)`. No single trace, whatever its rate, separates
  lag `j` by more than `1/(j+1)` of the item difference (the model's form of TraceInformation's 1/t ceiling).
* `sep_succ` (ONE TRACE FORGETS GEOMETRICALLY): `sep r (j+1) = r · sep r j`, so one rate's separation falls by a
  fixed factor per lag: exponential recency, a cliff past its timescale.
* `sep_ge_of_timescale`: a unit with timescale `τ ≥ j + 1` (rate `1 - 1/τ`) separates lag `j` by at least `e⁻¹/τ`.
* `logspaced_covers`, `logspaced_bank_sep_ge` (THE BANK): with timescales `bᵐ` (`m = 0..M`, `b > 1`), every lag with
  `j + 1 ≤ bᴹ` is separated by some unit by at least `e⁻¹ / (b (j+1))`. A power law in `j`, within the constant `e b`
  of the ceiling, at the cost of `M + 1 = 1 + log_b(slowest timescale)` units.

SCOPE: a linear leaky-integrator model of the read-in, the form of TMEM_CAPACITY's Part B bank (a power law as a
superposition of exponentials). It does NOT show that oscillators realize it. d236 found a critical medium's long
memory was of its own state, not of the input: the read-in must add each input, not reset the bank. No noise is
modelled (noise sets the slowest usable timescale). Reconstruction capacity stays bounded by the number of units
(TMEM_CAPACITY section 3.3); this is about telling histories apart lag by lag.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PowerLawTraceBank

open Foundation.Meta

/-- A unit's separation at lag `j`: how much of an item difference `j` items back survives in its normalized trace. -/
noncomputable def sep (r : ℝ) (j : ℕ) : ℝ := (1 - r) * r ^ j

/-- The normalized trace of a history `x` (lag `k ↦ x k`, `n` items) held by a unit of rate `r`. -/
noncomputable def trace {V : Type*} [AddCommGroup V] [Module ℝ V] (r : ℝ) (n : ℕ) (x : ℕ → V) : V :=
  (1 - r) • ∑ k ∈ Finset.range n, r ^ k • x k

/-- **LINEARITY.** Two histories that differ only at lag `j < n` leave traces differing by `sep r j • (x j - y j)`. -/
theorem trace_sub_of_differ_at {V : Type*} [AddCommGroup V] [Module ℝ V] (r : ℝ) {n j : ℕ} (hj : j < n)
    (x y : ℕ → V) (hsame : ∀ k, k ≠ j → x k = y k) :
    trace r n x - trace r n y = sep r j • (x j - y j) := by
  unfold trace sep
  rw [← smul_sub, ← Finset.sum_sub_distrib]
  have hsum : ∑ k ∈ Finset.range n, (r ^ k • x k - r ^ k • y k) = r ^ j • (x j - y j) := by
    rw [Finset.sum_eq_single j]
    · rw [smul_sub]
    · intro k _ hk
      rw [hsame k hk, sub_self]
    · intro h
      exact absurd (Finset.mem_range.mpr hj) h
  rw [hsum, smul_smul]

/-- **THE CEILING.** For `0 ≤ r ≤ 1`, no rate separates lag `j` by more than `1/(j+1)`. -/
theorem sep_le_inv_succ {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) (j : ℕ) : sep r j ≤ 1 / ((j : ℝ) + 1) := by
  unfold sep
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

/-- **ONE TRACE FORGETS GEOMETRICALLY.** Each further lag multiplies a unit's separation by its rate. -/
theorem sep_succ (r : ℝ) (j : ℕ) : sep r (j + 1) = r * sep r j := by
  unfold sep
  ring

/-- `(1 - 1/(j+1))^j ≥ e⁻¹`. -/
theorem pow_one_sub_inv_succ_ge (j : ℕ) : Real.exp (-1) ≤ (1 - 1 / ((j : ℝ) + 1)) ^ j := by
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

/-- **A MATCHED UNIT.** A unit with timescale `τ ≥ j + 1` (rate `1 - 1/τ`) separates lag `j` by at least `e⁻¹/τ`. -/
theorem sep_ge_of_timescale {τ : ℝ} {j : ℕ} (hτ : (j : ℝ) + 1 ≤ τ) :
    Real.exp (-1) / τ ≤ sep (1 - 1 / τ) j := by
  unfold sep
  have hτpos : 0 < τ := by
    have : (0 : ℝ) < (j : ℝ) + 1 := by positivity
    linarith
  have hj1 : (0 : ℝ) < (j : ℝ) + 1 := by positivity
  have hmono : (1 - 1 / ((j : ℝ) + 1)) ^ j ≤ (1 - 1 / τ) ^ j := by
    apply pow_le_pow_left₀
    · rw [sub_nonneg, div_le_one hj1]
      have : (0 : ℝ) ≤ j := Nat.cast_nonneg j
      linarith
    · have : 1 / τ ≤ 1 / ((j : ℝ) + 1) := one_div_le_one_div_of_le hj1 hτ
      linarith
  have hfirst : 1 - (1 - 1 / τ) = 1 / τ := by ring
  rw [hfirst]
  calc Real.exp (-1) / τ = 1 / τ * Real.exp (-1) := by ring
    _ ≤ 1 / τ * (1 - 1 / τ) ^ j :=
        mul_le_mul_of_nonneg_left ((pow_one_sub_inv_succ_ge j).trans hmono) (by positivity)

/-- **LOG-SPACED TIMESCALES COVER EVERY LAG.** With `b > 1` and `j + 1 ≤ bᴹ`, some `m ≤ M` has
`j + 1 ≤ bᵐ ≤ b (j + 1)`. -/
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

/-- **THE BANK: POWER-LAW RECENCY AT LOGARITHMIC COST.** With timescales `bᵐ` (`m = 0..M`, `b > 1`), every lag `j` with
`j + 1 ≤ bᴹ` is separated by some unit by at least `e⁻¹ / (b (j+1))`. -/
theorem logspaced_bank_sep_ge {b : ℝ} (hb : 1 < b) {M j : ℕ} (hM : (j : ℝ) + 1 ≤ b ^ M) :
    ∃ m ≤ M, Real.exp (-1) / (b * ((j : ℝ) + 1)) ≤ sep (1 - 1 / b ^ m) j := by
  obtain ⟨m, hmM, hlo, hhi⟩ := logspaced_covers hb hM
  refine ⟨m, hmM, le_trans ?_ (sep_ge_of_timescale hlo)⟩
  have hpos : (0 : ℝ) < b ^ m := lt_of_lt_of_le (by positivity) hlo
  exact div_le_div_of_nonneg_left (Real.exp_pos _).le hpos hhi

/-! ## Bounded theorem-graph surface -/

def node_trace_sub_of_differ_at : NodeMeta :=
  { decl := ``trace_sub_of_differ_at, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: TMEM_CAPACITY_2026-07-05 Part B, a leaky-integrator bank realizes a power-law kernel",
                "receipt: d236, a critical medium's long memory was of its own state, not of past inputs (the read-in must add)"],
    title := "Two histories differing only j items back leave normalized leaky traces differing by (1 - lambda) lambda^j times the item difference",
    paper := "PowerLawTraceBank.lean; v15/RESONANT_ORGANISM.md; DESIGN 11.54 section 5b" }

def node_sep_le_inv_succ : NodeMeta :=
  { decl := ``sep_le_inv_succ, rung := 0, kind := .proven, root := .mathematics,
    title := "No fading trace, whatever its rate in [0, 1], separates lag j by more than 1/(j+1) of the item difference",
    paper := "PowerLawTraceBank.lean" }

def node_sep_succ : NodeMeta :=
  { decl := ``sep_succ, rung := 0, kind := .proven, root := .mathematics,
    title := "One fading trace's separation falls by its rate per lag: exponential recency",
    paper := "PowerLawTraceBank.lean" }

def node_sep_ge_of_timescale : NodeMeta :=
  { decl := ``sep_ge_of_timescale, rung := 0, kind := .proven, root := .mathematics,
    title := "A trace with timescale tau >= j + 1 separates lag j by at least 1/(e tau)",
    paper := "PowerLawTraceBank.lean" }

def node_logspaced_bank_sep_ge : NodeMeta :=
  { decl := ``logspaced_bank_sep_ge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: EDGE_MEMORY_V2_VERDICT_2026-07-05, power-law persistence at the lattice's QLRO edge"],
    title := "A bank of traces with timescales b^m (m = 0..M) separates every lag j with j + 1 <= b^M by at least 1/(e b (j+1)): power-law recency within e b of the ceiling, with M + 1 units",
    paper := "PowerLawTraceBank.lean; v15/RESONANT_ORGANISM.md; DESIGN 11.54 section 5b" }

end Foundation.Rung0.PowerLawTraceBank
