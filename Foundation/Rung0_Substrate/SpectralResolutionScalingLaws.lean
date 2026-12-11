/-
Rung 0 (substrate) — SPECTRAL RESOLUTION & CORPUS-DIMENSION SCALING LAWS (Module 22):
EXACT BIAS-VARIANCE MARGINAL THRESHOLD FOR DIMENSION WIDENING,
OPTIMAL RESOLVED DIMENSION D*(T) MONOTONICITY & GLOBAL RISK OPTIMALITY,
INVERSE-SQUARE POWER-LAW SPECTRUM ENVELOPE & AM-GM OPTIMUM,
LINEAR READOUT MARGIN STABILITY & SUBSET REDACTION ENERGY GAP,
AND LINEAR-IN-T TRACE-SNR SCALING VS. T-INVARIANT HARD-WHITENING CAP.

Pure finite-dimensional real analysis and linear algebra (`root := .mathematics`, `rung := 0`,
zero substrate-spine objects; imports only `Mathlib`, `Foundation.Meta`, and Module 21's
`IsotropySNRTradeoffLaws` to reuse `traceSNR` directly).
Zero `sorry`, zero warnings, standard axioms only (`[propext, Classical.choice, Quot.sound]`).

HARD BOUNDARY (do not round up):
- (i) **Exact mathematical model (`root := .mathematics`):** `spectralRisk N lamSq sig2 T D`
      is a stylized additive risk model combining unresolved tail energy `∑ k ∈ [D, N), lamSq k`
      with isotropic per-mode variance `D * (sig2 / T)`. Empirical shifted-PPMI / Procrustes
      estimation noise on real non-i.i.d. text corpora is approximated rather than derived here.
- (ii) **Linear readout margin bound (Part 4):** Applies deterministically via Cauchy–Schwarz to
       any linear functional `w ↦ ⟨w, h⟩` on `ℝ^d` plus a finite-sum subset energy split;
       nonlinear transformer layers, Procrustes rotations, and empirical steering accuracy are
       NOT formalized in Lean.
- (iii) **Out of scope:** Empirical CounterFact accuracy percentages, GPU forward-pass timing,
        and neural pretraining dynamics are empirical measurements reported in companion receipts,
        not proven in Lean.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.IsotropySNRTradeoffLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.SpectralResolutionScaling

open Foundation.Meta
open Foundation.Rung0.IsotropySNRTradeoff
open scoped BigOperators

/-! ## Part 1: Bias–Variance Spectral Risk & Exact Mode-Resolution Threshold -/

section SpectralRiskModel

/-- Unresolved tail spectral energy above cutoff dimension `D`:
    `tailBias N lamSq D := ∑ k ∈ Finset.Ico D N, lamSq k`. -/
def tailBias (N : ℕ) (lamSq : ℕ → ℝ) (D : ℕ) : ℝ :=
  ∑ k ∈ Finset.Ico D N, lamSq k

/-- Total finite-sample spectral risk at corpus size `T > 0` and retained dimension `D`:
    `spectralRisk N lamSq sig2 T D := tailBias N lamSq D + (D : ℝ) * (sig2 / T)`. -/
noncomputable def spectralRisk (N : ℕ) (lamSq : ℕ → ℝ) (sig2 T : ℝ) (D : ℕ) : ℝ :=
  tailBias N lamSq D + (D : ℝ) * (sig2 / T)

/-- Exact step identity for `tailBias` when advancing cutoff `D` to `D + 1` (`D < N`). -/
lemma tailBias_succ_eq {N D : ℕ} (lamSq : ℕ → ℝ) (hDN : D < N) :
    tailBias N lamSq D = lamSq D + tailBias N lamSq (D + 1) := by
  unfold tailBias
  have hmem : D ∉ Finset.Ico (D + 1) N := by simp
  have hIco : Finset.Ico D N = insert D (Finset.Ico (D + 1) N) := by
    ext k
    simp only [Finset.mem_Ico, Finset.mem_insert]
    omega
  rw [hIco, Finset.sum_insert hmem]

/-- **Theorem 1 — Exact Bias–Variance Marginal Step & Sharp Mode-Resolution Threshold.**
    For any `D < N`, `sig2 > 0`, and `T > 0`:
    1. `spectralRisk N lamSq sig2 T (D + 1) - spectralRisk N lamSq sig2 T D = sig2 / T - lamSq D`;
    2. Widening from `D` to `D + 1` strictly reduces risk iff `sig2 / T < lamSq D`
       (mode `D` rises strictly above the corpus noise floor `sig2 / T`);
    3. Widening from `D` to `D + 1` strictly *increases* risk iff `lamSq D < sig2 / T`
       (adding a sub-floor noise mode degrades alignment);
    4. When `0 < lamSq D`, the strict improvement condition is equivalent to the exact
       corpus-size unlocking threshold `sig2 / lamSq D < T`. -/
theorem spectralRisk_step_iff_threshold {N D : ℕ} (lamSq : ℕ → ℝ) {sig2 T : ℝ}
    (hDN : D < N) (hT : 0 < T) :
    (spectralRisk N lamSq sig2 T (D + 1) - spectralRisk N lamSq sig2 T D = sig2 / T - lamSq D) ∧
    (spectralRisk N lamSq sig2 T (D + 1) < spectralRisk N lamSq sig2 T D ↔ sig2 / T < lamSq D) ∧
    (spectralRisk N lamSq sig2 T D < spectralRisk N lamSq sig2 T (D + 1) ↔ lamSq D < sig2 / T) ∧
    (0 < lamSq D →
      (spectralRisk N lamSq sig2 T (D + 1) < spectralRisk N lamSq sig2 T D ↔
        sig2 / lamSq D < T)) := by
  have hstep :
      spectralRisk N lamSq sig2 T (D + 1) - spectralRisk N lamSq sig2 T D =
        sig2 / T - lamSq D := by
    unfold spectralRisk
    rw [tailBias_succ_eq lamSq hDN]
    push_cast
    ring
  refine ⟨hstep, ?_, ?_, ?_⟩
  · constructor <;> intro h <;> linarith
  · constructor <;> intro h <;> linarith
  · intro hlam
    have hiff : sig2 / T < lamSq D ↔ sig2 / lamSq D < T := by
      rw [div_lt_iff₀ hT, div_lt_iff₀ hlam, mul_comm]
    constructor
    · intro h; exact hiff.mp (by linarith)
    · intro h; have := hiff.mpr h; linarith

end SpectralRiskModel

/-! ## Part 2: Optimal Resolved Dimension `D*(T)` & Monotone Corpus-Size Scaling -/

section OptimalFrontier

/-- Resolved dimension frontier: number of spectral modes `k < N` whose signal energy
    strictly exceeds the finite-corpus noise floor `sig2 / T`. -/
noncomputable def resolvedDim (N : ℕ) (lamSq : ℕ → ℝ) (sig2 T : ℝ) : ℕ :=
  ((Finset.range N).filter (fun k => sig2 / T < lamSq k)).card

lemma resolvedDim_le (N : ℕ) (lamSq : ℕ → ℝ) (sig2 T : ℝ) :
    resolvedDim N lamSq sig2 T ≤ N := by
  unfold resolvedDim
  calc ((Finset.range N).filter (fun k => sig2 / T < lamSq k)).card
      ≤ (Finset.range N).card := Finset.card_filter_le _ _
    _ = N := Finset.card_range N

/-- For a non-increasing spectrum `lamSq`, the filtered set `{k < N | sig2/T < lamSq k}`
    is an initial prefix `Finset.range (resolvedDim N lamSq sig2 T)`. -/
lemma resolvedSet_eq_range {N : ℕ} {lamSq : ℕ → ℝ} (hanti : Antitone lamSq) (sig2 T : ℝ) :
    (Finset.range N).filter (fun k => sig2 / T < lamSq k) =
      Finset.range (resolvedDim N lamSq sig2 T) := by
  set S := (Finset.range N).filter (fun k => sig2 / T < lamSq k) with hS_def
  set d := S.card
  have hdown : ∀ a b, a ≤ b → b ∈ S → a ∈ S := by
    intro a b hab hb
    simp only [hS_def, Finset.mem_filter, Finset.mem_range] at hb ⊢
    exact ⟨lt_of_le_of_lt hab hb.1, lt_of_lt_of_le hb.2 (hanti hab)⟩
  have hsub : S ⊆ Finset.range d := by
    intro k hk
    rw [Finset.mem_range]
    have hlt : Finset.range (k + 1) ⊆ S := by
      intro j hj
      rw [Finset.mem_range] at hj
      exact hdown j k (Nat.lt_succ_iff.mp hj) hk
    have hcard := Finset.card_le_card hlt
    rw [Finset.card_range] at hcard
    omega
  exact Finset.eq_of_subset_of_card_le hsub (by rw [Finset.card_range]; exact le_rfl)

lemma resolvedDim_spec_lt {N : ℕ} {lamSq : ℕ → ℝ} (hanti : Antitone lamSq)
    {sig2 T : ℝ} {k : ℕ} (hk : k < resolvedDim N lamSq sig2 T) :
    sig2 / T < lamSq k := by
  have hmem : k ∈ Finset.range (resolvedDim N lamSq sig2 T) := Finset.mem_range.mpr hk
  rw [← resolvedSet_eq_range hanti sig2 T, Finset.mem_filter] at hmem
  exact hmem.2

lemma resolvedDim_spec_ge {N : ℕ} {lamSq : ℕ → ℝ} (hanti : Antitone lamSq)
    {sig2 T : ℝ} {k : ℕ} (hk1 : resolvedDim N lamSq sig2 T ≤ k) (hk2 : k < N) :
    lamSq k ≤ sig2 / T := by
  by_contra hlt
  simp only [not_le] at hlt
  have hmem : k ∈ (Finset.range N).filter (fun j => sig2 / T < lamSq j) := by
    simp [Finset.mem_filter, Finset.mem_range, hk2, hlt]
  rw [resolvedSet_eq_range hanti sig2 T, Finset.mem_range] at hmem
  omega

/-- **Theorem 2 — Global Optimality of `D*(T)` & Monotone Corpus-Size Scaling Law.**
    For any antitone spectrum `lamSq : ℕ → ℝ`, `sig2 > 0`:
    1. **Global U-curve optimality at fixed `T > 0`:** for every `D ≤ N`,
       `spectralRisk N lamSq sig2 T (resolvedDim N lamSq sig2 T) ≤ spectralRisk N lamSq sig2 T D`;
    2. **Monotone resolved dimension in corpus size `T`:** for `0 < T₁ ≤ T₂`,
       `resolvedDim N lamSq sig2 T₁ ≤ resolvedDim N lamSq sig2 T₂`;
    3. **Strict monotone risk reduction at fixed `D > 0`:** for `0 < T₁ < T₂` and `0 < D`,
       `spectralRisk N lamSq sig2 T₂ D < spectralRisk N lamSq sig2 T₁ D`;
    4. **Monotone frontier risk envelope:** for `0 < T₁ ≤ T₂`,
       `spectralRisk N lamSq sig2 T₂ (resolvedDim N lamSq sig2 T₂) ≤
        spectralRisk N lamSq sig2 T₁ (resolvedDim N lamSq sig2 T₁)`,
       strictly `<` whenever `0 < T₁ < T₂` and `0 < resolvedDim N lamSq sig2 T₁`. -/
theorem optimalDim_achieves_global_min_and_monotone_in_T {N : ℕ} {lamSq : ℕ → ℝ}
    (hanti : Antitone lamSq) {sig2 : ℝ} (hsig : 0 < sig2) :
    (∀ T > 0, ∀ D ≤ N,
      spectralRisk N lamSq sig2 T (resolvedDim N lamSq sig2 T) ≤
        spectralRisk N lamSq sig2 T D) ∧
    (∀ T₁ T₂, 0 < T₁ → T₁ ≤ T₂ →
      resolvedDim N lamSq sig2 T₁ ≤ resolvedDim N lamSq sig2 T₂) ∧
    (∀ T₁ T₂, 0 < T₁ → T₁ < T₂ → ∀ D, 0 < D →
      spectralRisk N lamSq sig2 T₂ D < spectralRisk N lamSq sig2 T₁ D) ∧
    (∀ T₁ T₂, 0 < T₁ → T₁ ≤ T₂ →
      spectralRisk N lamSq sig2 T₂ (resolvedDim N lamSq sig2 T₂) ≤
        spectralRisk N lamSq sig2 T₁ (resolvedDim N lamSq sig2 T₁)) ∧
    (∀ T₁ T₂, 0 < T₁ → T₁ < T₂ → 0 < resolvedDim N lamSq sig2 T₁ →
      spectralRisk N lamSq sig2 T₂ (resolvedDim N lamSq sig2 T₂) <
        spectralRisk N lamSq sig2 T₁ (resolvedDim N lamSq sig2 T₁)) := by
  have hopt : ∀ T > 0, ∀ D ≤ N,
      spectralRisk N lamSq sig2 T (resolvedDim N lamSq sig2 T) ≤
        spectralRisk N lamSq sig2 T D := by
    intro T hT D hDN
    set d := resolvedDim N lamSq sig2 T
    have hdN : d ≤ N := resolvedDim_le N lamSq sig2 T
    by_cases hDd : D ≤ d
    · -- Walk down from d to D: each step from j to j+1 (j < d) strictly decreases risk
      have hdesc : ∀ m, D + m ≤ d →
          spectralRisk N lamSq sig2 T (D + m) ≤ spectralRisk N lamSq sig2 T D := by
        intro m
        induction m with
        | zero => intro _; simp
        | succ m ih =>
          intro hm
          have hlt : D + m < d := by omega
          have hltN : D + m < N := lt_of_lt_of_le hlt hdN
          have hstep := (spectralRisk_step_iff_threshold lamSq hltN hT).2.1.mpr
            (resolvedDim_spec_lt hanti hlt)
          have hih := ih (by omega)
          have heq : D + (m + 1) = (D + m) + 1 := by omega
          rw [heq]
          linarith
      have hfin := hdesc (d - D) (by omega)
      have hadd : D + (d - D) = d := by omega
      rwa [hadd] at hfin
    · -- Walk up from d to D: each step from j to j+1 (d ≤ j < N) increases or preserves risk
      have hasc : ∀ m, d + m ≤ N →
          spectralRisk N lamSq sig2 T d ≤ spectralRisk N lamSq sig2 T (d + m) := by
        intro m
        induction m with
        | zero => intro _; simp
        | succ m ih =>
          intro hm
          have hltN : d + m < N := by omega
          have hstep := (spectralRisk_step_iff_threshold (sig2 := sig2) lamSq hltN hT).1
          have hge : lamSq (d + m) ≤ sig2 / T :=
            resolvedDim_spec_ge hanti (by omega) hltN
          have hih := ih (by omega)
          have heq : d + (m + 1) = (d + m) + 1 := by omega
          rw [heq]
          linarith
      have hfin := hasc (D - d) (by omega)
      have hadd : d + (D - d) = D := by omega
      rwa [hadd] at hfin
  have hmonoD : ∀ T₁ T₂, 0 < T₁ → T₁ ≤ T₂ →
      resolvedDim N lamSq sig2 T₁ ≤ resolvedDim N lamSq sig2 T₂ := by
    intro T₁ T₂ hT1 hT12
    unfold resolvedDim
    apply Finset.card_le_card
    intro k hk
    simp only [Finset.mem_filter, Finset.mem_range] at hk ⊢
    refine ⟨hk.1, ?_⟩
    have hdiv : sig2 / T₂ ≤ sig2 / T₁ := div_le_div_of_nonneg_left hsig.le hT1 hT12
    linarith
  have hstrictR : ∀ T₁ T₂, 0 < T₁ → T₁ < T₂ → ∀ D, 0 < D →
      spectralRisk N lamSq sig2 T₂ D < spectralRisk N lamSq sig2 T₁ D := by
    intro T₁ T₂ hT1 hT12 D hD
    unfold spectralRisk
    have hdiv : sig2 / T₂ < sig2 / T₁ := div_lt_div_of_pos_left hsig hT1 hT12
    have hDpos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
    nlinarith
  have hleR : ∀ T₁ T₂, 0 < T₁ → T₁ ≤ T₂ →
      spectralRisk N lamSq sig2 T₂ (resolvedDim N lamSq sig2 T₂) ≤
        spectralRisk N lamSq sig2 T₁ (resolvedDim N lamSq sig2 T₁) := by
    intro T₁ T₂ hT1 hT12
    have hT2 : 0 < T₂ := lt_of_lt_of_le hT1 hT12
    have h1 := hopt T₂ hT2 (resolvedDim N lamSq sig2 T₁) (resolvedDim_le N lamSq sig2 T₁)
    have h2 : spectralRisk N lamSq sig2 T₂ (resolvedDim N lamSq sig2 T₁) ≤
        spectralRisk N lamSq sig2 T₁ (resolvedDim N lamSq sig2 T₁) := by
      unfold spectralRisk
      have hdiv : sig2 / T₂ ≤ sig2 / T₁ := div_le_div_of_nonneg_left hsig.le hT1 hT12
      have hDnn : (0 : ℝ) ≤ (resolvedDim N lamSq sig2 T₁ : ℝ) := Nat.cast_nonneg _
      nlinarith [mul_le_mul_of_nonneg_left hdiv hDnn]
    linarith
  have hltR : ∀ T₁ T₂, 0 < T₁ → T₁ < T₂ → 0 < resolvedDim N lamSq sig2 T₁ →
      spectralRisk N lamSq sig2 T₂ (resolvedDim N lamSq sig2 T₂) <
        spectralRisk N lamSq sig2 T₁ (resolvedDim N lamSq sig2 T₁) := by
    intro T₁ T₂ hT1 hT12 hD1pos
    have hT2 : 0 < T₂ := lt_trans hT1 hT12
    have h1 := hopt T₂ hT2 (resolvedDim N lamSq sig2 T₁) (resolvedDim_le N lamSq sig2 T₁)
    have h2 := hstrictR T₁ T₂ hT1 hT12 (resolvedDim N lamSq sig2 T₁) hD1pos
    linarith
  exact ⟨hopt, hmonoD, hstrictR, hleR, hltR⟩

end OptimalFrontier

/-! ## Part 3: Inverse-Square Zipf Spectrum & Exact `O(T^{-1/2})` Zero-NN Scaling Envelope -/

section PowerLawScaling

/-- Inverse-square spectral energy profile `zipfSq c k := c / ((k + 1 : ℝ) ^ 2)`. -/
noncomputable def zipfSq (c : ℝ) (k : ℕ) : ℝ :=
  c / ((k + 1 : ℝ) ^ 2)

/-- Elementary telescoping upper bound: for any `1 ≤ D ≤ N`,
    `∑ k ∈ Finset.Ico D N, 1 / ((k + 1 : ℝ) ^ 2) ≤ 1 / (D : ℝ) - 1 / (N : ℝ) ≤ 1 / (D : ℝ)`. -/
lemma inv_sq_tail_le_inv_D {D N : ℕ} (hD : 1 ≤ D) (hDN : D ≤ N) :
    ∑ k ∈ Finset.Ico D N, (1 : ℝ) / ((k + 1 : ℝ) ^ 2) ≤ 1 / (D : ℝ) := by
  have hterm : ∀ k ∈ Finset.Ico D N,
      (1 : ℝ) / ((k + 1 : ℝ) ^ 2) ≤ 1 / (k : ℝ) - 1 / ((k + 1 : ℝ)) := by
    intro k hk
    have hkD : D ≤ k := (Finset.mem_Ico.mp hk).1
    have hkpos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
    have hdiff : (1 : ℝ) / (k : ℝ) - 1 / ((k + 1 : ℝ)) = 1 / ((k : ℝ) * (k + 1 : ℝ)) := by
      have hk1pos : (0 : ℝ) < (k + 1 : ℝ) := by positivity
      field_simp [hkpos.ne', hk1pos.ne']
      ring
    rw [hdiff]
    have hle : (k : ℝ) * (k + 1 : ℝ) ≤ (k + 1 : ℝ) ^ 2 := by nlinarith
    exact one_div_le_one_div_of_le (by positivity) hle
  have hsum_le : ∑ k ∈ Finset.Ico D N, (1 : ℝ) / ((k + 1 : ℝ) ^ 2) ≤
      ∑ k ∈ Finset.Ico D N, (1 / (k : ℝ) - 1 / ((k + 1 : ℝ))) :=
    Finset.sum_le_sum hterm
  have htelesc : ∀ m,
      ∑ k ∈ Finset.Ico D (D + m), (1 / (k : ℝ) - 1 / ((k + 1 : ℝ))) =
        1 / (D : ℝ) - 1 / ((D + m : ℕ) : ℝ) := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      have hmem : D + m ∉ Finset.Ico D (D + m) := by simp
      have hIco : Finset.Ico D (D + (m + 1)) = insert (D + m) (Finset.Ico D (D + m)) := by
        ext j
        simp only [Finset.mem_Ico, Finset.mem_insert]
        omega
      rw [hIco, Finset.sum_insert hmem, ih]
      push_cast
      ring
  have hN : D + (N - D) = N := by omega
  have htelN := htelesc (N - D)
  rw [hN] at htelN
  have hNnn : (0 : ℝ) ≤ 1 / (N : ℝ) := by positivity
  linarith

/-- **Theorem 3 — Inverse-Square Power-Law Spectrum & Exact `O(T^{-1/2})` Scaling Envelope.**
    For `lamSq k = c / (k + 1)^2` (`c > 0`), `sig2 > 0`, `T > 0`:
    1. **Mode unlocking criterion:** mode `k` is resolved (`sig2 / T < zipfSq c k`) iff
       `((k + 1 : ℝ) ^ 2) < (c * T) / sig2`;
    2. **Explicit closed-form risk envelope:** for any `1 ≤ D ≤ N`,
       `spectralRisk N (zipfSq c) sig2 T D ≤ c / (D : ℝ) + (D : ℝ) * (sig2 / T)`;
    3. **Exact AM–GM lower bound & optimum:** for EVERY real `x > 0`,
       `2 * Real.sqrt (c * sig2 / T) ≤ c / x + x * (sig2 / T)`,
       with exact equality at the corpus-scaling dimension `x* = Real.sqrt (c * T / sig2)`. -/
theorem powerLaw_spectral_scaling_envelope {N : ℕ} {c sig2 T : ℝ}
    (hc : 0 < c) (hsig : 0 < sig2) (hT : 0 < T) :
    (∀ k : ℕ, sig2 / T < zipfSq c k ↔ ((k + 1 : ℝ) ^ 2) < (c * T) / sig2) ∧
    (∀ D : ℕ, 1 ≤ D → D ≤ N →
      spectralRisk N (zipfSq c) sig2 T D ≤ c / (D : ℝ) + (D : ℝ) * (sig2 / T)) ∧
    (∀ x : ℝ, 0 < x →
      2 * Real.sqrt (c * sig2 / T) ≤ c / x + x * (sig2 / T)) ∧
    (c / Real.sqrt (c * T / sig2) + Real.sqrt (c * T / sig2) * (sig2 / T) =
      2 * Real.sqrt (c * sig2 / T)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro k
    unfold zipfSq
    have hpos : (0 : ℝ) < ((k + 1 : ℝ) ^ 2) := by positivity
    rw [div_lt_div_iff₀ hT hpos, lt_div_iff₀ hsig]
    constructor <;> intro h <;> linarith
  · intro D hD hDN
    unfold spectralRisk tailBias zipfSq
    have hfactor : ∑ k ∈ Finset.Ico D N, c / ((k + 1 : ℝ) ^ 2) =
        c * ∑ k ∈ Finset.Ico D N, (1 : ℝ) / ((k + 1 : ℝ) ^ 2) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      ring
    rw [hfactor]
    have htail := inv_sq_tail_le_inv_D hD hDN
    have hcmul : c * ∑ k ∈ Finset.Ico D N, (1 : ℝ) / ((k + 1 : ℝ) ^ 2) ≤ c * (1 / (D : ℝ)) :=
      mul_le_mul_of_nonneg_left htail hc.le
    have hrew : c * (1 / (D : ℝ)) = c / (D : ℝ) := by ring
    linarith
  · intro x hx
    have hsq : 0 ≤ (Real.sqrt (c / x) - Real.sqrt (x * (sig2 / T))) ^ 2 := sq_nonneg _
    have ha : 0 ≤ c / x := by positivity
    have hb : 0 ≤ x * (sig2 / T) := by positivity
    have hmul : (c / x) * (x * (sig2 / T)) = c * sig2 / T := by
      field_simp [hx.ne']
    have hprod : Real.sqrt (c / x) * Real.sqrt (x * (sig2 / T)) = Real.sqrt (c * sig2 / T) := by
      rw [← Real.sqrt_mul ha, hmul]
    nlinarith [hsq, Real.sq_sqrt ha, Real.sq_sqrt hb, hprod]
  · have hxpos : 0 < Real.sqrt (c * T / sig2) := Real.sqrt_pos.mpr (by positivity)
    have hrel : Real.sqrt (c * T / sig2) * (sig2 / T) = Real.sqrt (c * sig2 / T) := by
      apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
      rw [mul_pow, Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity)]
      field_simp [hsig.ne', hT.ne']
    have hrel2 : c / Real.sqrt (c * T / sig2) = Real.sqrt (c * sig2 / T) := by
      rw [div_eq_iff hxpos.ne']
      rw [← Real.sqrt_mul (by positivity)]
      have hprod : c * sig2 / T * (c * T / sig2) = c ^ 2 := by
        field_simp [hsig.ne', hT.ne']
      rw [hprod, Real.sqrt_sq hc.le]
    linarith

end PowerLawScaling

/-! ## Part 4: Causal Steering Margin Stability & Blindfold Redaction Gap -/

section CausalSteeringMargin

/-- Euclidean inner product on `Fin d → ℝ`. -/
def vecDot {d : ℕ} (u v : Fin d → ℝ) : ℝ :=
  ∑ i : Fin d, u i * v i

/-- Squared Euclidean norm on `Fin d → ℝ`. -/
def vecNormSq {d : ℕ} (u : Fin d → ℝ) : ℝ :=
  ∑ i : Fin d, (u i) ^ 2

/-- Euclidean norm on `Fin d → ℝ`. -/
noncomputable def vecNorm {d : ℕ} (u : Fin d → ℝ) : ℝ :=
  Real.sqrt (vecNormSq u)

lemma vecDot_abs_le {d : ℕ} (u v : Fin d → ℝ) :
    |vecDot u v| ≤ vecNorm u * vecNorm v := by
  unfold vecDot vecNorm vecNormSq
  have hcs : (∑ i : Fin d, u i * v i) ^ 2 ≤
      (∑ i : Fin d, (u i) ^ 2) * (∑ i : Fin d, (v i) ^ 2) :=
    Finset.sum_mul_sq_le_sq_mul_sq Finset.univ u v
  have hu : 0 ≤ ∑ i : Fin d, (u i) ^ 2 := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
  rw [← Real.sqrt_sq_eq_abs, ← Real.sqrt_mul hu]
  exact Real.sqrt_le_sqrt hcs

/-- **Theorem 4 — Causal Steering Margin Stability & Blindfold Redaction Information Gap.**
    1. **Exact steering margin preservation:** for ANY frozen linear readout difference `w`,
       true donor state `h_oracle`, and rotated pure-physics coordinate `h_hat`:
       `vecDot w h_hat ≥ vecDot w h_oracle - vecNorm w * vecNorm (fun i => h_hat i - h_oracle i)`.
    2. **Guaranteed causal steering survival:** whenever `0 < vecNorm w` and the Procrustes
       coordinate error satisfies `vecNorm (h_hat - h_oracle) < vecDot w h_oracle / vecNorm w`,
       the steered logit margin is strictly positive (`0 < vecDot w h_hat`).
    3. **Blindfold / redaction gap:** zeroing out a non-empty subset `S_red ⊆ Finset.range D`
       of informative modes (`∀ k ∈ S_red, 0 < lamSq k`) strictly increases residual squared
       error by `∑ k ∈ S_red, lamSq k > 0`. -/
theorem causal_steering_margin_stability_and_redaction_gap {d : ℕ}
    (w h_oracle h_hat : Fin d → ℝ) :
    (vecDot w h_oracle - vecNorm w * vecNorm (fun i => h_hat i - h_oracle i) ≤ vecDot w h_hat) ∧
    (0 < vecNorm w →
      vecNorm (fun i => h_hat i - h_oracle i) < vecDot w h_oracle / vecNorm w →
      0 < vecDot w h_hat) ∧
    (∀ (D : ℕ) (S_red : Finset ℕ) (lamSq : ℕ → ℝ),
      S_red ⊆ Finset.range D → S_red.Nonempty → (∀ k ∈ S_red, 0 < lamSq k) →
      (∑ k ∈ (Finset.range D \ S_red), lamSq k) + (∑ k ∈ S_red, lamSq k) =
        ∑ k ∈ Finset.range D, lamSq k ∧
      0 < ∑ k ∈ S_red, lamSq k) := by
  have hdiff : vecDot w h_hat - vecDot w h_oracle = vecDot w (fun i => h_hat i - h_oracle i) := by
    unfold vecDot
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    ring
  have habs := vecDot_abs_le w (fun i => h_hat i - h_oracle i)
  have hneg : -(vecNorm w * vecNorm (fun i => h_hat i - h_oracle i)) ≤
      vecDot w (fun i => h_hat i - h_oracle i) := (abs_le.mp habs).1
  have hmargin : vecDot w h_oracle - vecNorm w * vecNorm (fun i => h_hat i - h_oracle i) ≤
      vecDot w h_hat := by linarith
  refine ⟨hmargin, ?_, ?_⟩
  · intro hwpos herr
    have hlt : vecNorm w * vecNorm (fun i => h_hat i - h_oracle i) < vecDot w h_oracle := by
      have := (lt_div_iff₀ hwpos).mp herr
      linarith
    linarith
  · intro D S_red lamSq hsub hne hpos
    refine ⟨Finset.sum_sdiff hsub, Finset.sum_pos hpos hne⟩

end CausalSteeringMargin

/-! ## Part 5: Linear-in-`T` `traceSNR` Scaling vs. `T`-Invariant Hard-Whitening Cap -/

section TraceSNRScalingVsWhitening

/-- **Theorem 5 — Corpus Size `T` Scales `traceSNR` Linearly, While Hard Whitening Stays Capped.**
    Connecting directly to Module 21 (`IsotropySNRTradeoffLaws.lean`):
    When isotropic sampling noise variance contracts as `sig2 / T` (`T > 0`) on `0 < S.card < D`,
    `s2 > 0`, `sig2 > 0`:
    1. **Exact linear-in-`T` amplification for any fixed positive two-zone filter `(wS, wN)`:**
       `traceSNR S s2 (sig2 / T) wS wN = T * traceSNR S s2 sig2 wS wN`;
    2. **Strict scaling across corpus sizes `0 < T₁ < T₂`:**
       `traceSNR S s2 (sig2 / T₁) wS wN < traceSNR S s2 (sig2 / T₂) wS wN`;
    3. **Uniform `T`-invariant failure cap for total-covariance hard whitening:**
       for EVERY corpus size `T > 0` (even as `T → ∞`!), any total-covariance whitener
       `(wS_w, wN_w)` satisfying `wS_w ^ 2 * (s2 + sig2 / T) = wN_w ^ 2 * (sig2 / T)` remains
       strictly trapped below the `T`-independent ceiling `S.card / (D - S.card)`:
       `traceSNR S s2 (sig2 / T) wS_w wN_w < (S.card : ℝ) / ((D - S.card : ℕ) : ℝ)`. -/
theorem traceSNR_scales_linearly_in_T_while_whitening_stays_capped
    {D : ℕ} (S : Finset (Fin D)) (hS_pos : 0 < S.card) (hS_lt : S.card < D)
    {s2 sig2 : ℝ} (hs2 : 0 < s2) (hsig2 : 0 < sig2) :
    (∀ T > 0, ∀ wS wN : ℝ, 0 < wS → 0 < wN →
      traceSNR S s2 (sig2 / T) wS wN = T * traceSNR S s2 sig2 wS wN) ∧
    (∀ T₁ T₂ : ℝ, 0 < T₁ → T₁ < T₂ → ∀ wS wN : ℝ, 0 < wS → 0 < wN →
      traceSNR S s2 (sig2 / T₁) wS wN < traceSNR S s2 (sig2 / T₂) wS wN) ∧
    (∀ T > 0, ∀ wS_w wN_w : ℝ, 0 < wS_w → 0 < wN_w →
      wS_w ^ 2 * (s2 + sig2 / T) = wN_w ^ 2 * (sig2 / T) →
      traceSNR S s2 (sig2 / T) wS_w wN_w < (S.card : ℝ) / ((D - S.card : ℕ) : ℝ)) := by
  have hlin : ∀ T > 0, ∀ wS wN : ℝ, 0 < wS → 0 < wN →
      traceSNR S s2 (sig2 / T) wS wN = T * traceSNR S s2 sig2 wS wN := by
    intro T hT wS wN hwS hwN
    have hM21_T := (whitening_snr_collapse_and_isotropy_tradeoff S hS_pos hS_lt hs2
      (div_pos hsig2 hT)).1 hwS hwN
    have hM21_1 := (whitening_snr_collapse_and_isotropy_tradeoff S hS_pos hS_lt hs2 hsig2).1
      hwS hwN
    rw [hM21_T.1, hM21_1.1]
    have hden_pos : 0 < ((S.card : ℝ) * (wS ^ 2 / wN ^ 2) + ((D - S.card : ℕ) : ℝ)) := by
      have h1 : (0 : ℝ) < (S.card : ℝ) := Nat.cast_pos.mpr hS_pos
      have h2 : (0 : ℝ) < (wS ^ 2 / wN ^ 2) := by positivity
      have h3 : (0 : ℝ) ≤ ((D - S.card : ℕ) : ℝ) := Nat.cast_nonneg _
      nlinarith [mul_pos h1 h2, h3]
    field_simp [hT.ne', hsig2.ne', hden_pos.ne']
  refine ⟨hlin, ?_, ?_⟩
  · intro T₁ T₂ hT1 hT12 wS wN hwS hwN
    have hT2 : 0 < T₂ := lt_trans hT1 hT12
    rw [hlin T₁ hT1 wS wN hwS hwN, hlin T₂ hT2 wS wN hwS hwN]
    have hbase_pos : 0 < traceSNR S s2 sig2 wS wN := by
      have hM := (whitening_snr_collapse_and_isotropy_tradeoff S hS_pos hS_lt hs2 hsig2).1 hwS hwN
      rw [hM.1]
      have h1 : (0 : ℝ) < (S.card : ℝ) := Nat.cast_pos.mpr hS_pos
      have h2 : (0 : ℝ) < (wS ^ 2 / wN ^ 2) := by positivity
      have h3 : (0 : ℝ) < ((D - S.card : ℕ) : ℝ) := Nat.cast_pos.mpr (Nat.sub_pos_of_lt hS_lt)
      positivity
    nlinarith
  · intro T hT wS_w wN_w hwS hwN hbal
    exact ((whitening_snr_collapse_and_isotropy_tradeoff S hS_pos hS_lt hs2
      (div_pos hsig2 hT)).2.2.1 hwS hwN hbal).2.2.2

end TraceSNRScalingVsWhitening

/-! ## Part 6: Concrete Non-Vacuity Witness (`module22_nonvacuity_witness`) -/

section NonVacuityWitness

lemma zipfSq_antitone {c : ℝ} (hc : 0 ≤ c) : Antitone (zipfSq c) := by
  intro a b hab
  unfold zipfSq
  have ha : (0 : ℝ) < ((a + 1 : ℝ) ^ 2) := by positivity
  have hle : ((a + 1 : ℝ) ^ 2) ≤ ((b + 1 : ℝ) ^ 2) := by
    have hcast : (a : ℝ) ≤ (b : ℝ) := Nat.cast_le.mpr hab
    nlinarith
  exact div_le_div_of_nonneg_left hc ha hle

/-- **Theorem 6 — Concrete Non-Vacuity Witness (`N = 4`, `zipfSq 1`, `sig2 = 1`).**
    Explicitly verifies every scaling law on a concrete 4-mode inverse-square spectrum
    `λ_k² = 1/(k+1)²` (`1, 1/4, 1/9, 1/16`):
    1. Exact mode unlocking across corpus sizes `T = 2 → 5 → 10 → 20`:
       `resolvedDim` climbs strictly `1 → 2 → 3 → 4`;
    2. Exact strict risk drop across `T = 2 < 20` along the optimal frontier;
    3. Exact AM–GM optimal scaling envelope `2 * √(1 / 16) = 1/2` at `c = 1, sig2 = 1, T = 16, x* = 4`;
    4. Concrete Theorem 4 invocation: linear readout survival via the formal hypothesis
       `‖h_hat - h_oracle‖ < ⟨w, h_oracle⟩ / ‖w‖` (`w = h_oracle = (1, 0)`, `h_hat = (3/4, 1/4)`)
       AND positive redaction energy gap on `S_red = {1} ⊆ Finset.range 4`;
    5. Concrete `10×` linear `traceSNR` boost at `T = 10` on `sigSet8` (`D = 256, r = 8, s2 = 9, sig2 = 1`)
       vs. hard whitening still trapped strictly below `8 / 248 = 1 / 31`. -/
theorem module22_nonvacuity_witness :
    (resolvedDim 4 (zipfSq 1) 1 2 = 1 ∧
     resolvedDim 4 (zipfSq 1) 1 5 = 2 ∧
     resolvedDim 4 (zipfSq 1) 1 10 = 3 ∧
     resolvedDim 4 (zipfSq 1) 1 20 = 4) ∧
    (spectralRisk 4 (zipfSq 1) 1 20 4 < spectralRisk 4 (zipfSq 1) 1 2 1) ∧
    ((1 : ℝ) / Real.sqrt (1 * 16 / 1) + Real.sqrt (1 * 16 / 1) * (1 / 16) =
      2 * Real.sqrt (1 * 1 / 16)) ∧
    (0 < vecDot (![1, 0] : Fin 2 → ℝ) (![3 / 4, 1 / 4] : Fin 2 → ℝ) ∧
     0 < ∑ k ∈ ({1} : Finset ℕ), zipfSq 1 k) ∧
    (traceSNR sigSet8 9 (1 / 10) 1 1 = 10 * traceSNR sigSet8 9 1 1 1 ∧
     traceSNR sigSet8 9 (1 / 10) (wWhiteS 9 (1 / 10)) (wWhiteN (1 / 10)) < (8 : ℝ) / 248) := by
  have h1 : resolvedDim 4 (zipfSq 1) 1 2 = 1 := by
    unfold resolvedDim zipfSq
    have hset : (Finset.range 4).filter (fun k : ℕ => (1 : ℝ) / 2 < 1 / (((k : ℝ) + 1) ^ 2)) = {0} := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_singleton]
      constructor
      · rintro ⟨hk, hlt⟩
        interval_cases k
        · rfl
        · norm_num at hlt
        · norm_num at hlt
        · norm_num at hlt
      · rintro rfl; norm_num
    rw [hset]; simp
  have h2 : resolvedDim 4 (zipfSq 1) 1 5 = 2 := by
    unfold resolvedDim zipfSq
    have hset : (Finset.range 4).filter (fun k : ℕ => (1 : ℝ) / 5 < 1 / (((k : ℝ) + 1) ^ 2)) = {0, 1} := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨hk, hlt⟩
        interval_cases k
        · left; rfl
        · right; rfl
        · norm_num at hlt
        · norm_num at hlt
      · rintro (rfl | rfl) <;> norm_num
    rw [hset]; decide
  have h3 : resolvedDim 4 (zipfSq 1) 1 10 = 3 := by
    unfold resolvedDim zipfSq
    have hset : (Finset.range 4).filter (fun k : ℕ => (1 : ℝ) / 10 < 1 / (((k : ℝ) + 1) ^ 2)) = {0, 1, 2} := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨hk, hlt⟩
        interval_cases k
        · left; rfl
        · right; left; rfl
        · right; right; rfl
        · norm_num at hlt
      · rintro (rfl | rfl | rfl) <;> norm_num
    rw [hset]; decide
  have h4 : resolvedDim 4 (zipfSq 1) 1 20 = 4 := by
    unfold resolvedDim zipfSq
    have hset : (Finset.range 4).filter (fun k : ℕ => (1 : ℝ) / 20 < 1 / (((k : ℝ) + 1) ^ 2)) = {0, 1, 2, 3} := by
      ext k
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨hk, _⟩
        interval_cases k <;> simp
      · rintro (rfl | rfl | rfl | rfl) <;> norm_num
    rw [hset]; decide
  have hrisk : spectralRisk 4 (zipfSq 1) 1 20 4 < spectralRisk 4 (zipfSq 1) 1 2 1 := by
    have h := (optimalDim_achieves_global_min_and_monotone_in_T (N := 4)
      (zipfSq_antitone (c := 1) zero_le_one) zero_lt_one).2.2.2.2 2 20 (by norm_num) (by norm_num)
      (by rw [h1]; omega)
    rwa [h1, h4] at h
  have hamgm := (powerLaw_spectral_scaling_envelope (N := 4) (c := 1) (sig2 := 1) (T := 16)
    zero_lt_one zero_lt_one (by norm_num)).2.2.2
  have hsteer :
      0 < vecDot (![1, 0] : Fin 2 → ℝ) (![3 / 4, 1 / 4] : Fin 2 → ℝ) ∧
      0 < ∑ k ∈ ({1} : Finset ℕ), zipfSq 1 k := by
    have hT4 := causal_steering_margin_stability_and_redaction_gap
      (![1, 0] : Fin 2 → ℝ) (![1, 0] : Fin 2 → ℝ) (![3 / 4, 1 / 4] : Fin 2 → ℝ)
    have hw1 : vecNorm (![1, 0] : Fin 2 → ℝ) = 1 := by
      unfold vecNorm vecNormSq
      simp [Fin.sum_univ_two]
    have hdot1 : vecDot (![1, 0] : Fin 2 → ℝ) (![1, 0] : Fin 2 → ℝ) = 1 := by
      unfold vecDot
      simp [Fin.sum_univ_two]
    have herr_lt :
        vecNorm (fun i => (![3 / 4, 1 / 4] : Fin 2 → ℝ) i - (![1, 0] : Fin 2 → ℝ) i) <
          vecDot (![1, 0] : Fin 2 → ℝ) (![1, 0] : Fin 2 → ℝ) /
            vecNorm (![1, 0] : Fin 2 → ℝ) := by
      rw [hdot1, hw1, div_one]
      unfold vecNorm vecNormSq
      simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hsq : ((3 / 4 : ℝ) - 1) ^ 2 + ((1 / 4 : ℝ) - 0) ^ 2 < 1 ^ 2 := by norm_num
      have hsqrt := Real.sqrt_lt_sqrt (by positivity) hsq
      simpa using hsqrt
    have hpos_dot : 0 < vecDot (![1, 0] : Fin 2 → ℝ) (![3 / 4, 1 / 4] : Fin 2 → ℝ) :=
      hT4.2.1 (by rw [hw1]; norm_num) herr_lt
    have hred_pos : 0 < ∑ k ∈ ({1} : Finset ℕ), zipfSq 1 k := by
      refine (hT4.2.2 4 {1} (zipfSq 1) (by decide) (by simp) ?_).2
      intro k hk
      simp only [Finset.mem_singleton] at hk
      subst hk
      unfold zipfSq
      norm_num
    exact ⟨hpos_dot, hred_pos⟩
  have hSpos : 0 < sigSet8.card := by rw [sigSet8_card]; decide
  have hSlt : sigSet8.card < 256 := by rw [sigSet8_card]; decide
  have hT5 := traceSNR_scales_linearly_in_T_while_whitening_stays_capped sigSet8 hSpos hSlt
    (s2 := 9) (sig2 := 1) (by norm_num) zero_lt_one
  have hlin10 := hT5.1 10 (by norm_num) 1 1 zero_lt_one zero_lt_one
  have hwhite10 : traceSNR sigSet8 9 (1 / 10) (wWhiteS 9 (1 / 10)) (wWhiteN (1 / 10)) <
      (8 : ℝ) / 248 := by
    have hwS : 0 < wWhiteS 9 (1 / 10) := by unfold wWhiteS; positivity
    have hwN : 0 < wWhiteN (1 / 10) := by unfold wWhiteN; positivity
    have hbal : wWhiteS 9 (1 / 10) ^ 2 * (9 + 1 / 10) = wWhiteN (1 / 10) ^ 2 * (1 / 10) := by
      unfold wWhiteS wWhiteN
      rw [inv_pow, Real.sq_sqrt (by norm_num), inv_pow, Real.sq_sqrt (by norm_num)]
      norm_num
    have hb := hT5.2.2 10 (by norm_num) _ _ hwS hwN hbal
    rw [sigSet8_card] at hb
    norm_num at hb
    linarith [hb]
  exact ⟨⟨h1, h2, h3, h4⟩, hrisk, hamgm, hsteer, ⟨hlin10, hwhite10⟩⟩

end NonVacuityWitness

/-! ## Foundation NodeMeta Declarations (Module 22 — 6 Kernel-Checked Theorems, `root := .mathematics`) -/

section RegisteredNodes

def node_spectralRisk_step_iff_threshold : NodeMeta :=
  { decl := ``spectralRisk_step_iff_threshold,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: stylized additive spectralRisk = tail energy + D*(sig2/T) with isotropic per-mode variance sig2/T"],
    title := "EXACT BIAS-VARIANCE MARGINAL THRESHOLD FOR DIMENSION WIDENING: spectralRisk(D+1) - spectralRisk(D) = sig2/T - lamSq(D), so widening from D to D+1 strictly improves risk iff lamSq(D) > sig2/T (equivalently T > sig2/lamSq(D)) and strictly hurts whenever lamSq(D) < sig2/T",
    paper := "Foundation/Rung0_Substrate/SpectralResolutionScalingLaws.lean (Module 22, Part 1)" }

def node_optimalDim_achieves_global_min_and_monotone_in_T : NodeMeta :=
  { decl := ``optimalDim_achieves_global_min_and_monotone_in_T,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: stylized additive spectralRisk with antitone population spectrum lamSq and isotropic per-mode variance sig2/T"],
    title := "OPTIMAL RESOLVED DIMENSION D*(T) GLOBAL OPTIMALITY & MONOTONE CORPUS SCALING: for antitone spectrum lamSq and sig2 > 0, proves D*(T) = |{k < N : lamSq(k) > sig2/T}| globally minimizes spectralRisk(T, D) over all D ≤ N, grows monotonically in T (D*(T1) ≤ D*(T2)), and drives the optimal risk frontier monotonically downward (strictly when D*(T1) > 0)",
    paper := "Foundation/Rung0_Substrate/SpectralResolutionScalingLaws.lean (Module 22, Part 2)" }

def node_powerLaw_spectral_scaling_envelope : NodeMeta :=
  { decl := ``powerLaw_spectral_scaling_envelope,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: inverse-square spectrum c/(k+1)^2; proves upper envelope c/D + D*sig2/T and AM-GM minimum 2*sqrt(c*sig2/T) of continuous envelope (fixed-N asymptotic rate is O(1/T))"],
    title := "INVERSE-SQUARE POWER-LAW SPECTRUM ENVELOPE & AM-GM OPTIMUM: for lamSq(k) = c/(k+1)^2, proves exact mode-unlocking criterion (k+1)^2 < c*T/sig2, telescoping tail-plus-noise upper envelope spectralRisk(T,D) ≤ c/D + D*sig2/T, and exact AM-GM minimum 2*sqrt(c*sig2/T) of the continuous envelope c/x + x*sig2/T attained at x* = sqrt(c*T/sig2)",
    paper := "Foundation/Rung0_Substrate/SpectralResolutionScalingLaws.lean (Module 22, Part 3)" }

def node_causal_steering_margin_stability_and_redaction_gap : NodeMeta :=
  { decl := ``causal_steering_margin_stability_and_redaction_gap,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: deterministic Cauchy-Schwarz linear readout margin bound on R^d plus finite-sum subset energy split; nonlinear transformer layers and Procrustes rotations are outside this formal statement"],
    title := "LINEAR READOUT MARGIN STABILITY & SUBSET REDACTION ENERGY GAP: proves deterministic Cauchy-Schwarz linear readout margin survival ⟨w, h_hat⟩ ≥ ⟨w, h_oracle⟩ - ‖w‖·‖h_hat - h_oracle‖ (strictly positive whenever coordinate error < m*/‖w‖), and strict finite-sum energy gap ∑_{k∈S_red} lamSq(k) > 0 when redacting positive spectral modes",
    paper := "Foundation/Rung0_Substrate/SpectralResolutionScalingLaws.lean (Module 22, Part 4)" }

def node_traceSNR_scales_linearly_in_T_while_whitening_stays_capped : NodeMeta :=
  { decl := ``traceSNR_scales_linearly_in_T_while_whitening_stays_capped,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: Module 21 two-zone spiked covariance model (0 < |S| < D, retained pure-noise zone) with noise variance sig2/T; total-covariance whitening cap does not apply when all retained modes lie inside a pure-signal truncated band"],
    title := "LINEAR-IN-T TRACE-SNR SCALING VS. T-INVARIANT HARD-WHITENING CAP: for finite-corpus noise sig2/T on 0 < r < D, proves traceSNR scales strictly linearly with corpus size T (traceSNR(sig2/T) = T * traceSNR(sig2)) for every fixed positive two-zone filter, while total-covariance hard whitening stays trapped strictly below r/(D-r) uniformly for ALL T > 0",
    paper := "Foundation/Rung0_Substrate/SpectralResolutionScalingLaws.lean (Module 22, Part 5)" }

def node_module22_nonvacuity_witness : NodeMeta :=
  { decl := ``module22_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: concrete non-vacuity witness exercising Parts 1-5 including Theorem 4 hypothesis check and Module 21 traceSNR scaling"],
    title := "MODULE 22 NON-VACUITY WITNESS: concretely instantiates 4-mode inverse-square spectrum unlocking D*(T) = 1 → 2 → 3 → 4 across T = 2 → 5 → 10 → 20, strict frontier risk drop, AM-GM envelope optimum at T=16, formal Theorem 4 readout survival & redaction gap, and 10x linear traceSNR scaling vs. hard-whitening cap < 8/248",
    paper := "Foundation/Rung0_Substrate/SpectralResolutionScalingLaws.lean (Module 22, Part 6)" }

end RegisteredNodes

end Foundation.Rung0.SpectralResolutionScaling

#print axioms Foundation.Rung0.SpectralResolutionScaling.spectralRisk_step_iff_threshold
#print axioms Foundation.Rung0.SpectralResolutionScaling.optimalDim_achieves_global_min_and_monotone_in_T
#print axioms Foundation.Rung0.SpectralResolutionScaling.powerLaw_spectral_scaling_envelope
#print axioms Foundation.Rung0.SpectralResolutionScaling.causal_steering_margin_stability_and_redaction_gap
#print axioms Foundation.Rung0.SpectralResolutionScaling.traceSNR_scales_linearly_in_T_while_whitening_stays_capped
#print axioms Foundation.Rung0.SpectralResolutionScaling.module22_nonvacuity_witness
