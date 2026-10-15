/-
Rung 0 (substrate) — EVIDENCE-GATED MEMORY SCALING LAWS: do the v0.10 mechanisms survive scale?

Companion to `EvidenceGatedRevision` (the per-memory reset-CUSUM gate). The nursery organism has 16 memory registers;
the program's substrates run 10^8 simulated oscillators and target 10^12+ on hardware. This module asks what must grow
with the number of memories N.

WHAT IS PROVEN (kernel-checked; Mathlib only):

1. REVISION SCALES LOGARITHMICALLY.
   * `union_le_card_mul`: m events, each of probability ≤ c, have union probability ≤ m·c. This holds under ANY
     dependence between memories, since it is a plain union bound.
   * `population_threshold`, `population_gate_le_alpha`: if every one of m = N·T gate windows (N memories, T windows
     each) opens falsely with probability ≤ ε^k, the probability that ANY memory ever falsely reopens is ≤ α as soon as
     k ≥ log(N·T/α) / log(1/ε). The required evidence grows only like log(N·T).
   * `example_trillion_memories`: N·T = 10^18 (10^12 memories × 10^6 windows), α = ε = 1/100 gives k = 10
     consecutive remembered-action failures.

2. ADDRESSING CAPACITY SCALES LOGARITHMICALLY (real-part overlap model).
   * `overlap_tail`: if a key-presentation overlap is a sum of d independent mean-zero terms bounded in [-1, 1] (e.g.
     cos of independent uniform phase differences: the real part of the overlap of unrelated random-phase patterns),
     then P(sum ≥ d·t) ≤ exp(-d t² / 2). This is Hoeffding, via Mathlib's sub-Gaussian machinery.
   * `capacity_dimension`: P confusable pairs all stay below margin t with probability ≥ 1 - α as soon as
     d ≥ 2 log(P/α) / t². Key dimension grows only like log N.
   * `example_trillion_capacity`: P = 10^24 (all ordered pairs of 10^12 memories), α = 1/100, t = 1/2 gives d = 500
     sites per key.

3. THE LEAKY GATE (the gate as a physical slow variable).
   A per-memory integrator S ← λ·S + inc on a remembered-action failure, reset to 0 on success. Physically λ = e^{-Δt/τ}
   for a time constant τ.
   * `leaky_run`: after r consecutive failures from rest, S = inc · Σ_{i<r} λ^i.
   * `leaky_opens_implies_plain`: with 0 ≤ λ ≤ 1, a leak only SLOWS the gate. If the leaky gate opens after r failures,
     so does the ideal gate (h ≤ inc·r). So the leaky gate needs at least as long a run, and inherits the ε^k ≤ α
     safety bound of `EvidenceGatedRevision`.
   * `leaky_never_opens`: if inc/(1-λ) < h (the leak is too strong), the gate NEVER opens and the memory can never be
     revised.
   * `leaky_eventually_opens`: if h < inc/(1-λ), a long enough run opens it (liveness).
   * Design rule: the time constant must satisfy 1 - λ < inc/h, i.e. τ ≳ Δt·h/inc.

SCOPE (do not round up):
- The union bounds are dependence-free. The per-window ε^k and the overlap tail assume independence, as stated.
- The overlap model bounds the REAL part of the normalized overlap. The organism's match statistic is the modulus,
  whose tail needs a further union over two components (roughly a factor 4 and t²/4). This is not formalized here.
- Settling time, learning across depth, and whether the physical substrate realizes these variables are not addressed.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.EvidenceGatedScaling

open MeasureTheory ProbabilityTheory

/-! ## 1. Revision: the population union bound -/

/-- `m` events, each of probability at most `c`, have union probability at most `m · c` (any dependence). -/
theorem union_le_card_mul {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) {m : ℕ} (E : Fin m → Set Ω)
    {c : ENNReal} (hE : ∀ i, μ (E i) ≤ c) : μ (⋃ i, E i) ≤ (m : ENNReal) * c := by
  calc μ (⋃ i, E i) ≤ ∑ i, μ (E i) := measure_iUnion_fintype_le μ E
    _ ≤ ∑ _i : Fin m, c := Finset.sum_le_sum (fun i _ => hE i)
    _ = (m : ENNReal) * c := by simp [Finset.sum_const, nsmul_eq_mul]

/-- Threshold arithmetic: `k ≥ log(M/α) / log(1/ε)` forces `M · ε^k ≤ α`. -/
theorem population_threshold {ε α M : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (hα : 0 < α) (hM : 0 < M) (k : ℕ)
    (hk : Real.log (M / α) / Real.log (1 / ε) ≤ k) : M * ε ^ k ≤ α := by
  have hlogε : Real.log ε < 0 := Real.log_neg hε0 hε1
  have hL : 0 < Real.log (1 / ε) := by rw [one_div, Real.log_inv]; linarith
  have h1 : Real.log (M / α) ≤ k * Real.log (1 / ε) := by rwa [div_le_iff₀ hL] at hk
  rw [one_div, Real.log_inv, Real.log_div hM.ne' hα.ne'] at h1
  have h2 : Real.log (M * ε ^ k) ≤ Real.log α := by
    rw [Real.log_mul hM.ne' (pow_pos hε0 k).ne', Real.log_pow]; linarith
  exact (Real.log_le_log_iff (mul_pos hM (pow_pos hε0 k)) hα).mp h2

/-- POPULATION SAFETY: `m` gate windows (N memories × T windows), each falsely opened with probability at most
`ε^k`. The probability that ANY of them opens falsely is at most `α` once `k ≥ log(m/α)/log(1/ε)`. -/
theorem population_gate_le_alpha {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) {m : ℕ} (hm : 0 < m)
    (E : Fin m → Set Ω) {ε α : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (hα : 0 < α) (k : ℕ)
    (hE : ∀ i, μ (E i) ≤ ENNReal.ofReal (ε ^ k))
    (hk : Real.log ((m : ℝ) / α) / Real.log (1 / ε) ≤ k) :
    μ (⋃ i, E i) ≤ ENNReal.ofReal α := by
  have hM : (0 : ℝ) < m := by exact_mod_cast hm
  calc μ (⋃ i, E i) ≤ (m : ENNReal) * ENNReal.ofReal (ε ^ k) := union_le_card_mul μ E hE
    _ = ENNReal.ofReal ((m : ℝ) * ε ^ k) := by
        rw [ENNReal.ofReal_mul hM.le, ENNReal.ofReal_natCast]
    _ ≤ ENNReal.ofReal α := ENNReal.ofReal_le_ofReal (population_threshold hε0 hε1 hα hM k hk)

/-- 10^12 memories × 10^6 windows, α = ε = 1/100: 10 consecutive remembered-action failures suffice. -/
theorem example_trillion_memories :
    ⌈Real.log ((10 : ℝ) ^ 18 / (1 / 100)) / Real.log (1 / (1 / 100 : ℝ))⌉₊ = 10 := by
  have h10 : (0 : ℝ) < Real.log 10 := Real.log_pos (by norm_num)
  have e : Real.log ((10 : ℝ) ^ 18 / (1 / 100)) / Real.log (1 / (1 / 100 : ℝ)) = 10 := by
    rw [show (10 : ℝ) ^ 18 / (1 / 100) = 10 ^ 20 by norm_num, show (1 / (1 / 100 : ℝ)) = 10 ^ 2 by norm_num,
      Real.log_pow, Real.log_pow]
    push_cast
    field_simp
    norm_num
  rw [e]; norm_num

/-! ## 2. Addressing capacity: Hoeffding for the overlap of unrelated patterns -/

/-- The overlap of two unrelated patterns as a sum of `d` independent, mean-zero terms in `[-1, 1]`. It reaches `d·t`
with probability at most `exp(-d t² / 2)` (Hoeffding). -/
theorem overlap_tail {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {X : ℕ → Ω → ℝ} (hind : iIndepFun X μ) (hm : ∀ i, AEMeasurable (X i) μ)
    (hb : ∀ i, ∀ᵐ ω ∂μ, X i ω ∈ Set.Icc (-1 : ℝ) 1) (hc : ∀ i, μ[X i] = 0) (d : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    μ.real {ω | (d : ℝ) * t ≤ ∑ i ∈ Finset.range d, X i ω} ≤ Real.exp (-(d : ℝ) * t ^ 2 / 2) := by
  have hs : ∀ i < d, HasSubgaussianMGF (X i) 1 μ := by
    intro i _
    have h := hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero (hm i) (hb i) (hc i)
    have e : (‖(1 : ℝ) - (-1)‖₊ / 2) ^ 2 = (1 : NNReal) := by
      ext; simp; norm_num
    rwa [e] at h
  have h := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun hind hs
    (ε := (d : ℝ) * t) (mul_nonneg (Nat.cast_nonneg d) ht)
  refine h.trans (le_of_eq ?_)
  congr 1
  rcases Nat.eq_zero_or_pos d with hd | hd
  · subst hd; simp
  · have hd' : (0 : ℝ) < d := by exact_mod_cast hd
    push_cast
    field_simp

/-- CAPACITY: `P` confusable pairs, each crossing the margin `t` with probability at most `exp(-d t² / 2)`. All stay
below it except with probability at most `α`, as soon as `d ≥ 2 log(P/α) / t²`. -/
theorem capacity_dimension {P α t : ℝ} (hP : 0 < P) (hα : 0 < α) (ht : 0 < t) (d : ℕ)
    (hd : 2 * Real.log (P / α) / t ^ 2 ≤ d) : P * Real.exp (-(d : ℝ) * t ^ 2 / 2) ≤ α := by
  have ht2 : 0 < t ^ 2 := pow_pos ht 2
  have h1 : 2 * Real.log (P / α) ≤ d * t ^ 2 := by rwa [div_le_iff₀ ht2] at hd
  rw [Real.log_div hP.ne' hα.ne'] at h1
  have h2 : Real.log (P * Real.exp (-(d : ℝ) * t ^ 2 / 2)) ≤ Real.log α := by
    rw [Real.log_mul hP.ne' (Real.exp_pos _).ne', Real.log_exp]; nlinarith
  exact (Real.log_le_log_iff (mul_pos hP (Real.exp_pos _)) hα).mp h2

/-- 10^12 memories (10^24 ordered pairs), α = 1/100, margin t = 1/2: keys of d = 500 sites suffice. -/
theorem example_trillion_capacity :
    2 * Real.log ((10 : ℝ) ^ 24 / (1 / 100)) / (1 / 2 : ℝ) ^ 2 ≤ (500 : ℕ) := by
  have hl2 := Real.log_two_lt_d9
  have h125 : Real.log (5 / 4 : ℝ) ≤ 5 / 4 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have h10 : Real.log 10 = 3 * Real.log 2 + Real.log (5 / 4) := by
    rw [show (10 : ℝ) = 2 ^ 3 * (5 / 4) by norm_num, Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    push_cast; ring
  rw [show (10 : ℝ) ^ 24 / (1 / 100) = 10 ^ 26 by norm_num, Real.log_pow, h10,
    div_le_iff₀ (by norm_num : (0 : ℝ) < (1 / 2) ^ 2)]
  push_cast
  norm_num
  linarith

/-! ## 3. The leaky gate: the evidence gate as a physical slow variable -/

/-- One routed trial of a leaky integrator: a remembered-action failure decays the state by `lam` and adds `inc`; a
success discharges it. -/
def leakyStep (lam inc : ℝ) (S : ℝ) (fail : Bool) : ℝ := if fail then lam * S + inc else 0

theorem leaky_run_from (lam inc : ℝ) : ∀ (r : ℕ) (S0 : ℝ),
    (List.replicate r true).foldl (leakyStep lam inc) S0
      = lam ^ r * S0 + inc * ∑ i ∈ Finset.range r, lam ^ i := by
  intro r
  induction r with
  | zero => intro S0; simp
  | succ r ih =>
      intro S0
      rw [List.replicate_succ, List.foldl_cons]
      simp only [leakyStep, if_true]
      rw [ih, Finset.sum_range_succ]
      ring

theorem geom_sum_alt {lam : ℝ} (hl : lam ≠ 1) (r : ℕ) :
    ∑ i ∈ Finset.range r, lam ^ i = (1 - lam ^ r) / (1 - lam) := by
  rw [geom_sum_eq hl, show (1 : ℝ) - lam ^ r = -(lam ^ r - 1) by ring, show (1 : ℝ) - lam = -(lam - 1) by ring,
    neg_div_neg_eq]

/-- After `r` consecutive remembered-action failures from rest: `S = inc · Σ_{i<r} lam^i`. -/
theorem leaky_run (lam inc : ℝ) (r : ℕ) :
    (List.replicate r true).foldl (leakyStep lam inc) 0 = inc * ∑ i ∈ Finset.range r, lam ^ i := by
  rw [leaky_run_from]; simp

/-- A leak only SLOWS the gate: if the leaky gate (0 ≤ lam ≤ 1) opens after `r` failures, so does the ideal one. -/
theorem leaky_opens_implies_plain {lam inc h : ℝ} (hl0 : 0 ≤ lam) (hl1 : lam ≤ 1) (hinc : 0 ≤ inc) (r : ℕ)
    (hopen : h ≤ (List.replicate r true).foldl (leakyStep lam inc) 0) : h ≤ inc * r := by
  rw [leaky_run] at hopen
  have hs : ∑ i ∈ Finset.range r, lam ^ i ≤ r := by
    calc ∑ i ∈ Finset.range r, lam ^ i ≤ ∑ _i ∈ Finset.range r, (1 : ℝ) :=
          Finset.sum_le_sum (fun i _ => pow_le_one₀ hl0 hl1)
      _ = r := by simp
  nlinarith

/-- Too strong a leak: if `inc / (1 - lam) < h`, the gate never opens and the memory can never be revised. -/
theorem leaky_never_opens {lam inc h : ℝ} (hl0 : 0 ≤ lam) (hl1 : lam < 1) (hinc : 0 ≤ inc)
    (hh : inc / (1 - lam) < h) (r : ℕ) : (List.replicate r true).foldl (leakyStep lam inc) 0 < h := by
  rw [leaky_run]
  have h1l : 0 < 1 - lam := by linarith
  have hgeom : ∑ i ∈ Finset.range r, lam ^ i = (1 - lam ^ r) / (1 - lam) := geom_sum_alt (by linarith) r
  have hpow : 0 ≤ lam ^ r := pow_nonneg hl0 r
  have hle : inc * ((1 - lam ^ r) / (1 - lam)) ≤ inc / (1 - lam) := by
    rw [mul_div_assoc']
    apply div_le_div_of_nonneg_right _ h1l.le
    nlinarith
  rw [hgeom]; linarith

/-- Liveness: if `h < inc / (1 - lam)`, a long enough run of failures opens the leaky gate. -/
theorem leaky_eventually_opens {lam inc h : ℝ} (_hl0 : 0 ≤ lam) (hl1 : lam < 1) (hinc : 0 < inc)
    (hh : h < inc / (1 - lam)) : ∃ r : ℕ, h ≤ (List.replicate r true).foldl (leakyStep lam inc) 0 := by
  have h1l : 0 < 1 - lam := by linarith
  -- need lam^r ≤ δ with δ = 1 - h (1 - lam) / inc > 0
  have hδ : 0 < 1 - h * (1 - lam) / inc := by
    have : h * (1 - lam) < inc := by rwa [lt_div_iff₀ h1l] at hh
    have : h * (1 - lam) / inc < 1 := by rwa [div_lt_one hinc]
    linarith
  obtain ⟨r, hr⟩ := exists_pow_lt_of_lt_one hδ hl1
  refine ⟨r, ?_⟩
  rw [leaky_run, geom_sum_alt (by linarith) r]
  have key : h * (1 - lam) ≤ inc * (1 - lam ^ r) := by
    have : h * (1 - lam) / inc ≤ 1 - lam ^ r := by linarith
    rwa [div_le_iff₀ hinc, mul_comm (1 - lam ^ r)] at this
  rw [mul_div_assoc', le_div_iff₀ h1l]; linarith


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_population_gate_le_alpha : Foundation.Meta.NodeMeta :=
  { decl := ``population_gate_le_alpha, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: routed presentations of a STABLE memory fail independently at a KNOWN rate ε (iid Bernoulli)"],
    title := "Population safety: N·T windows all safe with probability ≥ 1−α once k ≥ log(N·T/α)/log(1/ε) (union bound, dependence-free across memories)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_overlap_tail : Foundation.Meta.NodeMeta :=
  { decl := ``overlap_tail, rung := 0, kind := .proven, root := .mathematics,
    imports := ["MODEL: overlap = sum of d independent mean-zero terms in [−1,1] (independent uniform random phases); REAL part only (the organism uses the modulus)"],
    title := "Hoeffding overlap tail: P(sum ≥ d·t) ≤ exp(−d t²/2)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_capacity_dimension : Foundation.Meta.NodeMeta :=
  { decl := ``capacity_dimension, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "P confusable pairs stay below margin t with probability ≥ 1−α once d ≥ 2 log(P/α)/t²",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_leaky_opens_implies_plain : Foundation.Meta.NodeMeta :=
  { decl := ``leaky_opens_implies_plain, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: CONSTANT leak factor λ (the organism's λ varies; see OrganismEvidenceGate.vopens_needs_run)"],
    title := "A constant leak only slows the gate: leaky opening implies plain opening, inheriting ε^k ≤ α",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_leaky_eventually_opens : Foundation.Meta.NodeMeta :=
  { decl := ``leaky_eventually_opens, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: CONSTANT leak factor λ"],
    title := "Leaky gate liveness when h < inc/(1−λ)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.EvidenceGatedScaling
