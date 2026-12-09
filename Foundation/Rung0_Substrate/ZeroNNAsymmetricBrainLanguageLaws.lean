/-
Rung 0 (substrate) — ZERO-NN ASYMMETRIC BRAIN–LANGUAGE COUPLING, ENTROPY-GATED
AMARI GIBBS TILT, STRIKE-DEPRESSION TRAJECTORY SHARPENING, ACOUSTIC-SEMANTIC
POE PRIOR UPGRADE, AND 4D BILATERAL CHIRAL PARITY LAWS (Edges 18–22).

Pure finite-dimensional real analysis, information geometry, and Lie-algebraic
linear algebra (`root := .mathematics`, `rung := 0`, zero substrate-spine objects).
Imports only `Mathlib` and `Foundation.Meta`.
Zero `sorry`, zero warnings, standard axioms only (`[propext, Classical.choice, Quot.sound]`).

HARD BOUNDARY (do not round up):
- (i) **Exact mathematical laws (`root := .mathematics`):** Every theorem proves an
      exact algebraic, information-theoretic, or Lie-group identity/inequality under
      explicit hypotheses. Empirical fMRI 2-way accuracy, Kunz WER, and PhysioNet EEG
      AUC are empirical measurements reported in Pilot K6 receipts, not proven in Lean.
- (ii) **Edge 18 (Asymmetric Cross-Modal Truncation):** Proves exact mode-wise
      squared coupling risk decomposition for a low-sample brain readout ($T_B \ll T_L$)
      coupled onto a high-dimensional language atlas ($D_L$, e.g. Wave 14A `2048D`),
      syntactic zero-tax orthogonality, and $M$-human zero-label pooling unlocking.
- (iii) **Edge 19 (Entropy-Gated & Closed-Class Zero-Tax Amari `e`-Flat Tilt):** Proves
      exact KL–energy identity and derivatives $\frac{d}{d\beta}\mathbb{E}_{p_\beta}[E] =
      \mathrm{Var}_{p_\beta}(E)$, exact closed-class pairwise log-odds & orbit-conditional
      invariance, forced-slot argmax flip obstruction for ungated tilt, and exact quadratic
      optimal coupling $\beta^* = \mu/\lambda$.
- (iv) **Edge 20 (Continuous Trajectory vs. Static Blur & Strike Depression):** Proves
      Pythagorean energy dominance of moving TR trajectories over static segment means,
      guaranteed finite-step repetition breaking under Wave 2A/8 Strike Depression on
      slow HRF plateaus, and exact recovery invariant interval & periodic fixed point.
- (v) **Edge 21 (Acoustic-to-Semantic Bayes PoE Upgrade & Dirichlet Floor):** Proves
      exact paired log-odds improvement from lower-perplexity pure-physics priors,
      zero-support PoE veto catastrophe vs. uniform Dirichlet floor bound, and convex
      interpolation NLL upper bound.
- (vi) **Edge 22 (4D Bilateral Hemisphere Swap `P_LR ∈ SO(4)` vs. Parity-Odd Currents):**
      Proves the concrete 4-channel Muse bilateral swap `P_LR = (0↔3)(1↔2)` has
      `det(P_LR) = +1` (`P_LR ∈ SO(4)`), annihilating ALL `SO(4)`-invariant features
      (including chiral `E_L`, `E_R`, and `χ`), whereas improper single-pair swap
      `R_12 = (1↔2)` (`det = -1`) swaps `su(2)_L ↔ su(2)_R` (`χ ↦ -χ`), and the
      `P_LR`-odd `so(4)` currents `(Ω_03, Ω_12, Ω_01² - Ω_23²)` preserve exact
      bilateral left-vs-right handedness.
-/
import Mathlib
import Foundation.Meta

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws

open Foundation.Meta
open scoped BigOperators Matrix

/-! ## EDGE 18: Asymmetric Cross-Modal Spectral Truncation, Syntactic Zero-Tax & Multi-Human Unlocking -/

section Edge18AsymmetricCrossModal

/-- Mode-wise squared coupling risk for coupling weight `w_k` on a language spectral mode
    of signal variance `lamSq k` estimated from a brain readout with noise floor `vB`:
    `modeRisk lamSq vB w k = (1 - w k)^2 * lamSq k + (w k)^2 * vB`. -/
def modeRisk (lamSq : ℕ → ℝ) (vB : ℝ) (w : ℕ → ℝ) (k : ℕ) : ℝ :=
  (1 - w k) ^ 2 * lamSq k + (w k) ^ 2 * vB

/-- Total coupling risk over `D_L` orthogonal language spectral modes. -/
def totalCouplingRisk (DL : ℕ) (lamSq : ℕ → ℝ) (vB : ℝ) (w : ℕ → ℝ) : ℝ :=
  ∑ k ∈ Finset.range DL, modeRisk lamSq vB w k

/-- Optimal Wiener shrinkage weight on mode `k` under brain noise floor `vB`. -/
noncomputable def wienerModeWeight (lamSq : ℕ → ℝ) (vB : ℝ) (k : ℕ) : ℝ :=
  lamSq k / (lamSq k + vB)

/-- Hard-truncated indicator weight on prefix `k < d`. -/
def truncWeight (d : ℕ) (k : ℕ) : ℝ :=
  if k < d then 1 else 0

/-- **Edge 18a — Asymmetric Cross-Modal Split-Subspace Wiener Optimality & Full-Atlas Noise Blowup.**
    For any `D_L` orthogonal language modes (`lamSq k ≥ 0`), brain noise floor `vB > 0`,
    and truncation cutoff `d ≤ D_L`:
    1. Exact per-mode square completion proves `wienerModeWeight` globally minimizes `modeRisk`;
    2. Naive full-`D_L` coupling (`w ≡ 1`) minus hard-truncated coupling (`k < d`) equals
       exact unresolved tail gap `∑ k ∈ [d, D_L), (vB - lamSq k)`;
    3. Hence whenever all tail modes `k ∈ [d, D_L)` lie below the brain noise floor
       (`lamSq k < vB`) and `d < D_L`, naive full-`D_L` coupling strictly *increases*
       risk over split-subspace truncation;
    4. Smooth Wiener shrinkage strictly beats hard truncation whenever any mode `k < D_L`
       has `0 < lamSq k`. -/
theorem asymmetric_cross_modal_split_wiener_dominates_full_and_hard
    (DL d : ℕ) (hd : d ≤ DL) (lamSq : ℕ → ℝ) (hlam : ∀ k, 0 ≤ lamSq k)
    {vB : ℝ} (hvB : 0 < vB) :
    (∀ (w : ℕ → ℝ) (k : ℕ),
      modeRisk lamSq vB w k =
        (lamSq k * vB) / (lamSq k + vB) +
        (lamSq k + vB) * (w k - wienerModeWeight lamSq vB k) ^ 2) ∧
    (totalCouplingRisk DL lamSq vB (fun _ => 1) -
        totalCouplingRisk DL lamSq vB (truncWeight d) =
      ∑ k ∈ Finset.Ico d DL, (vB - lamSq k)) ∧
    ((d < DL ∧ ∀ k ∈ Finset.Ico d DL, lamSq k < vB) →
      totalCouplingRisk DL lamSq vB (truncWeight d) <
        totalCouplingRisk DL lamSq vB (fun _ => 1)) ∧
    ((∃ k ∈ Finset.range DL, 0 < lamSq k) →
      totalCouplingRisk DL lamSq vB (wienerModeWeight lamSq vB) <
        totalCouplingRisk DL lamSq vB (truncWeight d)) := by
  have hden_pos : ∀ k, 0 < lamSq k + vB := fun k => by linarith [hlam k]
  have hsq : ∀ (w : ℕ → ℝ) (k : ℕ),
      modeRisk lamSq vB w k =
        (lamSq k * vB) / (lamSq k + vB) +
        (lamSq k + vB) * (w k - wienerModeWeight lamSq vB k) ^ 2 := by
    intro w k
    have hd0 : lamSq k + vB ≠ 0 := ne_of_gt (hden_pos k)
    unfold modeRisk wienerModeWeight
    field_simp [hd0]
    ring
  have hdiff :
      totalCouplingRisk DL lamSq vB (fun _ => 1) -
        totalCouplingRisk DL lamSq vB (truncWeight d) =
      ∑ k ∈ Finset.Ico d DL, (vB - lamSq k) := by
    unfold totalCouplingRisk
    rw [← Finset.sum_sub_distrib]
    have hsplit : Finset.range DL = Finset.range d ∪ Finset.Ico d DL := by
      ext k
      simp only [Finset.mem_range, Finset.mem_union, Finset.mem_Ico]
      omega
    have hdisj : Disjoint (Finset.range d) (Finset.Ico d DL) := by
      rw [Finset.disjoint_left]
      intro k hk1 hk2
      simp only [Finset.mem_range, Finset.mem_Ico] at hk1 hk2
      omega
    rw [hsplit, Finset.sum_union hdisj]
    have hzero :
        ∑ k ∈ Finset.range d,
          (modeRisk lamSq vB (fun _ => 1) k - modeRisk lamSq vB (truncWeight d) k) = 0 := by
      apply Finset.sum_eq_zero
      intro k hk
      simp only [Finset.mem_range] at hk
      simp [modeRisk, truncWeight, hk]
    rw [hzero, zero_add]
    apply Finset.sum_congr rfl
    intro k hk
    simp only [Finset.mem_Ico] at hk
    have hnot : ¬ k < d := by omega
    simp [modeRisk, truncWeight, hnot]
  refine ⟨hsq, hdiff, ?_, ?_⟩
  · rintro ⟨hdlt, htail⟩
    have hne : (Finset.Ico d DL).Nonempty := ⟨d, Finset.mem_Ico.mpr ⟨le_rfl, hdlt⟩⟩
    have hpos : 0 < ∑ k ∈ Finset.Ico d DL, (vB - lamSq k) :=
      Finset.sum_pos (fun k hk => by linarith [htail k hk]) hne
    linarith
  · rintro ⟨k0, hk0, hlam0⟩
    unfold totalCouplingRisk
    apply Finset.sum_lt_sum
    · intro k _
      rw [hsq (wienerModeWeight lamSq vB) k, hsq (truncWeight d) k]
      have hterm : 0 ≤ (lamSq k + vB) * (truncWeight d k - wienerModeWeight lamSq vB k) ^ 2 :=
        mul_nonneg (le_of_lt (hden_pos k)) (sq_nonneg _)
      simp only [sub_self, sq, mul_zero, add_zero]
      linarith
    · refine ⟨k0, hk0, ?_⟩
      rw [hsq (wienerModeWeight lamSq vB) k0, hsq (truncWeight d) k0]
      simp only [sub_self, sq, mul_zero, add_zero]
      have hne_w : truncWeight d k0 ≠ wienerModeWeight lamSq vB k0 := by
        unfold truncWeight wienerModeWeight
        have hd0 : 0 < lamSq k0 + vB := hden_pos k0
        split_ifs
        · intro heq
          have : lamSq k0 + vB = lamSq k0 := by
            have := (eq_div_iff (ne_of_gt hd0)).mp heq
            linarith
          linarith
        · intro heq
          have : 0 = lamSq k0 := by
            have := (eq_div_iff (ne_of_gt hd0)).mp heq
            linarith
          linarith
      have hsq_pos : 0 < (truncWeight d k0 - wienerModeWeight lamSq vB k0) ^ 2 :=
        sq_pos_of_ne_zero (sub_ne_zero.mpr hne_w)
      have hpos_term : 0 < (lamSq k0 + vB) * (truncWeight d k0 - wienerModeWeight lamSq vB k0) ^ 2 :=
        mul_pos (hden_pos k0) hsq_pos
      linarith

/-- **Edge 18b — Orthogonal Split-Subspace Syntactic Zero-Tax Invariance.**
    Given a symmetric idempotent orthogonal projector `P : Matrix (Fin D) (Fin D) ℝ`
    (`Pᵀ = P`, `P * P = P`) onto the resolved semantic subspace `im(P)` and a brain steering
    vector `δ = P *ᵥ v ∈ im(P)`:
    1. Inner-product energy depends strictly on the semantic projection: `⟨δ, a⟩ = ⟨v, P a⟩`;
    2. `δ` is identically orthogonal to the entire syntactic complement `im(I - P)`:
       `⟨δ, w - P w⟩ = 0` for every `w ∈ ℝ^D`;
    3. Any two candidate tokens `a, b` sharing semantic projection `P a = P b` receive
       identical brain energy (`⟨δ, a⟩ = ⟨δ, b⟩`), leaving their normalized Gibbs-tilted
       log-odds difference `log(p_a exp(β ⟨δ, a⟩) / Z) - log(p_b exp(β ⟨δ, b⟩) / Z)`
       identically equal to `log p_a - log p_b` for all `β ∈ ℝ` and `Z > 0`. -/
theorem split_subspace_syntactic_zero_tax_invariance
    {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (hPsym : Pᵀ = P) (hPidem : P * P = P)
    (v a b : Fin D → ℝ) (hsem : P.mulVec a = P.mulVec b)
    {p_a p_b Z β : ℝ} (hpa : 0 < p_a) (hpb : 0 < p_b) (hZ : 0 < Z) :
    let δ : Fin D → ℝ := P.mulVec v
    dotProduct δ a = dotProduct v (P.mulVec a) ∧
    (∀ w : Fin D → ℝ, dotProduct δ (w - P.mulVec w) = 0) ∧
    dotProduct δ a = dotProduct δ b ∧
    Real.log (p_a * Real.exp (β * dotProduct δ a) / Z) -
      Real.log (p_b * Real.exp (β * dotProduct δ b) / Z) =
      Real.log p_a - Real.log p_b := by
  intro δ
  have hadj : ∀ x y : Fin D → ℝ, dotProduct (P.mulVec x) y = dotProduct x (P.mulVec y) := by
    intro x y
    simp only [dotProduct, Matrix.mulVec]
    simp_rw [Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    have hji : P j i = P i j := by
      have h := congrFun (congrFun hPsym i) j
      simpa [Matrix.transpose_apply] using h
    rw [hji]
    ring
  have h1 : dotProduct δ a = dotProduct v (P.mulVec a) := hadj v a
  have horth : ∀ w : Fin D → ℝ, dotProduct δ (w - P.mulVec w) = 0 := by
    intro w
    rw [hadj v (w - P.mulVec w), Matrix.mulVec_sub, Matrix.mulVec_mulVec, hPidem, sub_self,
        dotProduct_zero]
  have h2 : dotProduct δ a = dotProduct δ b := by
    rw [hadj v a, hsem, ← hadj v b]
  refine ⟨h1, horth, h2, ?_⟩
  rw [h2]
  have hea : 0 < Real.exp (β * dotProduct δ b) := Real.exp_pos _
  have hpae : 0 < p_a * Real.exp (β * dotProduct δ b) := mul_pos hpa hea
  have hpbe : 0 < p_b * Real.exp (β * dotProduct δ b) := mul_pos hpb hea
  rw [Real.log_div (ne_of_gt hpae) (ne_of_gt hZ),
      Real.log_div (ne_of_gt hpbe) (ne_of_gt hZ),
      Real.log_mul (ne_of_gt hpa) (ne_of_gt hea),
      Real.log_mul (ne_of_gt hpb) (ne_of_gt hea)]
  ring

/-- **Edge 18c — Multi-Human Zero-Label Pooling Dimension Unlocking & Alignment Crossover.**
    Pooling `M ≥ 1` zero-label aligned humans (`Edge 8`) transforms per-mode brain noise
    floor from `v_1 = σ² / T` to `v_M = σ² / (M * T) + δ_align²`.
    1. Sharp crossover: `v_M < v_1 ↔ δ_align² < ((M - 1) / M) * (σ² / T)`;
    2. Whenever `v_M < v_1`, the set of resolved modes `{k < DL | v < lamSq k}` monotonically
       expands (`card_1 ≤ card_M`), AND total optimal Wiener coupling risk strictly drops
       whenever at least one mode has `0 < lamSq k`. -/
theorem multi_human_pooling_unlocks_semantic_modes
    (DL : ℕ) (lamSq : ℕ → ℝ) (hlam : ∀ k, 0 ≤ lamSq k)
    {M : ℕ} (hM : 1 ≤ M) {sig2 T deltaSq : ℝ} (hT : 0 < T) (hdelta : 0 ≤ deltaSq)
    (hsig : 0 < sig2) :
    let v1 := sig2 / T
    let vM := sig2 / ((M : ℝ) * T) + deltaSq
    (vM < v1 ↔ deltaSq < (((M : ℝ) - 1) / (M : ℝ)) * (sig2 / T)) ∧
    (vM < v1 →
      ((Finset.range DL).filter (fun k => v1 < lamSq k)).card ≤
        ((Finset.range DL).filter (fun k => vM < lamSq k)).card ∧
      ((∃ k ∈ Finset.range DL, 0 < lamSq k) →
        totalCouplingRisk DL lamSq vM (wienerModeWeight lamSq vM) <
          totalCouplingRisk DL lamSq v1 (wienerModeWeight lamSq v1))) := by
  intro v1 vM
  have hMpos : (0 : ℝ) < (M : ℝ) := by exact_mod_cast (lt_of_lt_of_le Nat.zero_lt_one hM)
  have hMne : (M : ℝ) ≠ 0 := ne_of_gt hMpos
  have hTne : T ≠ 0 := ne_of_gt hT
  have hcross : vM < v1 ↔ deltaSq < (((M : ℝ) - 1) / (M : ℝ)) * (sig2 / T) := by
    have hident : sig2 / T - sig2 / ((M : ℝ) * T) = (((M : ℝ) - 1) / (M : ℝ)) * (sig2 / T) := by
      field_simp [hMne, hTne]
    dsimp only [v1, vM]
    constructor <;> intro h <;> linarith
  refine ⟨hcross, ?_⟩
  intro hlt
  have hv1_pos : 0 < v1 := div_pos hsig hT
  have hvM_pos : 0 < vM := by
    dsimp only [vM]
    have : 0 < sig2 / ((M : ℝ) * T) := div_pos hsig (mul_pos hMpos hT)
    linarith
  have hcard :
      ((Finset.range DL).filter (fun k => v1 < lamSq k)).card ≤
        ((Finset.range DL).filter (fun k => vM < lamSq k)).card := by
    apply Finset.card_le_card
    intro k hk
    simp only [Finset.mem_filter] at hk ⊢
    exact ⟨hk.1, lt_trans hlt hk.2⟩
  refine ⟨hcard, ?_⟩
  rintro ⟨k0, hk0, hlam0⟩
  have hopt : ∀ (v : ℝ), 0 < v → ∀ (k : ℕ),
      modeRisk lamSq v (wienerModeWeight lamSq v) k = (lamSq k * v) / (lamSq k + v) := by
    intro v hv k
    have hden : lamSq k + v ≠ 0 := ne_of_gt (by linarith [hlam k, hv])
    unfold modeRisk wienerModeWeight
    field_simp [hden]
    ring
  unfold totalCouplingRisk
  apply Finset.sum_lt_sum
  · intro k _
    rw [hopt vM hvM_pos k, hopt v1 hv1_pos k]
    have hd1 : 0 < lamSq k + v1 := by linarith [hlam k]
    have hdM : 0 < lamSq k + vM := by linarith [hlam k]
    rw [div_le_div_iff₀ hdM hd1]
    have hdiff_nn : 0 ≤ (lamSq k) ^ 2 * (v1 - vM) :=
      mul_nonneg (sq_nonneg _) (by linarith)
    nlinarith
  · refine ⟨k0, hk0, ?_⟩
    rw [hopt vM hvM_pos k0, hopt v1 hv1_pos k0]
    have hd1 : 0 < lamSq k0 + v1 := by linarith [hlam k0]
    have hdM : 0 < lamSq k0 + vM := by linarith [hlam k0]
    rw [div_lt_div_iff₀ hdM hd1]
    have hdiff_pos : 0 < (lamSq k0) ^ 2 * (v1 - vM) :=
      mul_pos (sq_pos_of_pos hlam0) (by linarith)
    nlinarith

end Edge18AsymmetricCrossModal

/-! ## EDGE 19: Amari `e`-Flat Entropy-Gated & Closed-Class Zero-Tax Brain–Language Coupling -/

section Edge19AmariGibbsCoupling

/-- Partition function `Z(β) = ∑_v p_v exp(β E_v)` of an Amari `e`-flat Gibbs tilt. -/
noncomputable def gibbsZ {V : ℕ} (p E : Fin V → ℝ) (β : ℝ) : ℝ :=
  ∑ v : Fin V, p v * Real.exp (β * E v)

/-- Tilted distribution `p_β(v) = p_v exp(β E_v) / Z(β)`. -/
noncomputable def gibbsTilt {V : ℕ} (p E : Fin V → ℝ) (β : ℝ) (v : Fin V) : ℝ :=
  p v * Real.exp (β * E v) / gibbsZ p E β

/-- Expected brain energy under `p_β`. -/
noncomputable def gibbsMean {V : ℕ} (p E : Fin V → ℝ) (β : ℝ) : ℝ :=
  ∑ v : Fin V, gibbsTilt p E β v * E v

/-- Variance of brain energy under `p_β`. -/
noncomputable def gibbsVar {V : ℕ} (p E : Fin V → ℝ) (β : ℝ) : ℝ :=
  ∑ v : Fin V, gibbsTilt p E β v * (E v - gibbsMean p E β) ^ 2

/-- Finite KL divergence `D_KL(q ‖ p) = ∑_v q_v log(q_v / p_v)`. -/
noncomputable def finiteKL {V : ℕ} (q p : Fin V → ℝ) : ℝ :=
  ∑ v : Fin V, q v * Real.log (q v / p v)

lemma gibbsZ_pos {V : ℕ} [NeZero V] {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) :
    0 < gibbsZ p E β := by
  unfold gibbsZ
  exact Finset.sum_pos (fun v _ => mul_pos (hp v) (Real.exp_pos _)) Finset.univ_nonempty

lemma gibbsTilt_sum_one {V : ℕ} [NeZero V] {p : Fin V → ℝ} (hp : ∀ v, 0 < p v)
    (E : Fin V → ℝ) (β : ℝ) :
    ∑ v : Fin V, gibbsTilt p E β v = 1 := by
  unfold gibbsTilt
  rw [← Finset.sum_div]
  exact div_self (ne_of_gt (gibbsZ_pos hp E β))

lemma gibbsZ_hasDerivAt {V : ℕ} (p E : Fin V → ℝ) (β : ℝ) :
    HasDerivAt (gibbsZ p E) (∑ v : Fin V, p v * Real.exp (β * E v) * E v) β := by
  unfold gibbsZ
  have hterm : ∀ v ∈ (Finset.univ : Finset (Fin V)),
      HasDerivAt (fun b => p v * Real.exp (b * E v)) (p v * Real.exp (β * E v) * E v) β := by
    intro v _
    have hmul : HasDerivAt (fun b => b * E v) (1 * E v) β := (hasDerivAt_id β).mul_const (E v)
    simp only [one_mul] at hmul
    have hexp : HasDerivAt (fun b => Real.exp (b * E v)) (Real.exp (β * E v) * E v) β :=
      hmul.exp
    have hconst := hexp.const_mul (p v)
    convert hconst using 1
    ring
  simpa using HasDerivAt.fun_sum hterm

lemma gibbsMean_var_identity {V : ℕ} [NeZero V] {p : Fin V → ℝ} (hp : ∀ v, 0 < p v)
    (E : Fin V → ℝ) (β : ℝ) :
    (∑ v : Fin V, gibbsTilt p E β v * (E v) ^ 2) - (gibbsMean p E β) ^ 2 = gibbsVar p E β := by
  unfold gibbsVar
  have hsum1 : ∑ v : Fin V, gibbsTilt p E β v = 1 := gibbsTilt_sum_one hp E β
  have hmean : ∑ v : Fin V, gibbsTilt p E β v * E v = gibbsMean p E β := rfl
  have hexp :
      ∑ v : Fin V, gibbsTilt p E β v * (E v - gibbsMean p E β) ^ 2 =
        (∑ v : Fin V, gibbsTilt p E β v * (E v) ^ 2) -
        2 * gibbsMean p E β * (∑ v : Fin V, gibbsTilt p E β v * E v) +
        (gibbsMean p E β) ^ 2 * (∑ v : Fin V, gibbsTilt p E β v) := by
    have hpt : ∀ v : Fin V,
        gibbsTilt p E β v * (E v - gibbsMean p E β) ^ 2 =
          gibbsTilt p E β v * (E v) ^ 2 -
          2 * gibbsMean p E β * (gibbsTilt p E β v * E v) +
          (gibbsMean p E β) ^ 2 * gibbsTilt p E β v := by
      intro v; ring
    simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [hexp, hmean, hsum1]
  ring

/-- **Edge 19a — Amari `e`-Flat Gibbs Tilt Exact KL–Reward Identity & Monotone Semantic Lift.**
    For any positive weights `p` on `Fin V` (specializing to true KL when `∑ p = 1`),
    brain energy `E`, and tilt strength `β`:
    1. Exact KL–energy identity: `D_KL(p_β ‖ p) = β * E_{p_β}[E] - log Z(β)`;
    2. Exact derivative of expected brain energy: `d/dβ E_{p_β}[E] = Var_{p_β}(E) ≥ 0`;
    3. Global monotonicity: `β ↦ E_{p_β}[E]` is `Monotone` on `ℝ`;
    4. Exact derivative of KL syntax tax: `d/dβ D_KL(p_β ‖ p) = β * Var_{p_β}(E)`. -/
theorem amari_eflat_gibbs_tilt_kl_identity_and_monotone_semantic_lift
    {V : ℕ} [NeZero V] {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ) (β : ℝ) :
    finiteKL (gibbsTilt p E β) p = β * gibbsMean p E β - Real.log (gibbsZ p E β) ∧
    HasDerivAt (gibbsMean p E) (gibbsVar p E β) β ∧
    0 ≤ gibbsVar p E β ∧
    Monotone (gibbsMean p E) ∧
    HasDerivAt (fun b => finiteKL (gibbsTilt p E b) p) (β * gibbsVar p E β) β := by
  have hZpos : 0 < gibbsZ p E β := gibbsZ_pos hp E β
  have hZne : gibbsZ p E β ≠ 0 := ne_of_gt hZpos
  have hkl : ∀ b : ℝ,
      finiteKL (gibbsTilt p E b) p = b * gibbsMean p E b - Real.log (gibbsZ p E b) := by
    intro b
    have hZb_pos : 0 < gibbsZ p E b := gibbsZ_pos hp E b
    have hsum1b : ∑ v : Fin V, gibbsTilt p E b v = 1 := gibbsTilt_sum_one hp E b
    unfold finiteKL
    have hterm : ∀ v : Fin V,
        gibbsTilt p E b v * Real.log (gibbsTilt p E b v / p v) =
          b * (gibbsTilt p E b v * E v) - gibbsTilt p E b v * Real.log (gibbsZ p E b) := by
      intro v
      have hpv : p v ≠ 0 := ne_of_gt (hp v)
      have hdiv : gibbsTilt p E b v / p v = Real.exp (b * E v) / gibbsZ p E b := by
        unfold gibbsTilt
        field_simp [hpv, ne_of_gt hZb_pos]
      rw [hdiv, Real.log_div (ne_of_gt (Real.exp_pos _)) (ne_of_gt hZb_pos), Real.log_exp]
      ring
    simp_rw [hterm, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, hsum1b]
    unfold gibbsMean
    ring
  have hmean_eq : gibbsMean p E =
      fun b => (∑ v : Fin V, p v * Real.exp (b * E v) * E v) / gibbsZ p E b := by
    funext b
    unfold gibbsMean gibbsTilt
    simp_rw [div_mul_eq_mul_div]
    rw [← Finset.sum_div]
  have hmean_deriv_all : ∀ b : ℝ, HasDerivAt (gibbsMean p E) (gibbsVar p E b) b := by
    intro b
    have hZb_pos : 0 < gibbsZ p E b := gibbsZ_pos hp E b
    have hZb_ne : gibbsZ p E b ≠ 0 := ne_of_gt hZb_pos
    have hN_deriv :
        HasDerivAt (fun x => ∑ v : Fin V, p v * Real.exp (x * E v) * E v)
          (∑ v : Fin V, p v * Real.exp (b * E v) * (E v) ^ 2) b := by
      have hterm : ∀ v ∈ (Finset.univ : Finset (Fin V)),
          HasDerivAt (fun x => p v * Real.exp (x * E v) * E v)
            (p v * Real.exp (b * E v) * (E v) ^ 2) b := by
        intro v _
        have hmul : HasDerivAt (fun x => x * E v) (1 * E v) b := (hasDerivAt_id b).mul_const (E v)
        simp only [one_mul] at hmul
        have hexp := hmul.exp
        have h1 := (hexp.const_mul (p v)).mul_const (E v)
        convert h1 using 1
        ring
      simpa using HasDerivAt.fun_sum hterm
    rw [hmean_eq]
    have hq := hN_deriv.div (gibbsZ_hasDerivAt p E b) hZb_ne
    convert hq using 1
    rw [← gibbsMean_var_identity hp E b]
    have hN : (∑ v : Fin V, p v * Real.exp (b * E v) * E v) / gibbsZ p E b = gibbsMean p E b := by
      rw [hmean_eq]
    have hS2 :
        (∑ v : Fin V, p v * Real.exp (b * E v) * (E v) ^ 2) / gibbsZ p E b =
          ∑ v : Fin V, gibbsTilt p E b v * (E v) ^ 2 := by
      unfold gibbsTilt
      simp_rw [div_mul_eq_mul_div]
      rw [← Finset.sum_div]
    rw [← hS2, ← hN]
    field_simp [hZb_ne]
  have hvar_nn_all : ∀ b : ℝ, 0 ≤ gibbsVar p E b := by
    intro b
    have hZb_pos : 0 < gibbsZ p E b := gibbsZ_pos hp E b
    unfold gibbsVar
    apply Finset.sum_nonneg
    intro v _
    have htv : 0 ≤ gibbsTilt p E b v :=
      div_nonneg (mul_nonneg (le_of_lt (hp v)) (le_of_lt (Real.exp_pos _))) (le_of_lt hZb_pos)
    exact mul_nonneg htv (sq_nonneg _)
  have hmono : Monotone (gibbsMean p E) :=
    monotone_of_deriv_nonneg (fun b => (hmean_deriv_all b).differentiableAt)
      (fun b => by rw [(hmean_deriv_all b).deriv]; exact hvar_nn_all b)
  have hkl_deriv : HasDerivAt (fun b => finiteKL (gibbsTilt p E b) p) (β * gibbsVar p E β) β := by
    have hfun : (fun b => finiteKL (gibbsTilt p E b) p) =
        fun b => b * gibbsMean p E b - Real.log (gibbsZ p E b) := funext hkl
    rw [hfun]
    have h1 := (hasDerivAt_id β).mul (hmean_deriv_all β)
    have h2 := (gibbsZ_hasDerivAt p E β).log hZne
    have hsub := h1.sub h2
    have hN : (∑ v : Fin V, p v * Real.exp (β * E v) * E v) / gibbsZ p E β = gibbsMean p E β := by
      rw [hmean_eq]
    convert hsub using 1
    simp only [id_eq, one_mul]
    rw [hN]
    ring
  exact ⟨hkl β, hmean_deriv_all β, hvar_nn_all β, hmono, hkl_deriv⟩

/-- **Edge 19b — Closed-Class Syntactic Zero-Tax Pairwise Log-Odds & Orbit-Conditional Invariance.**
    If brain energy `E` vanishes on a closed-class syntactic subset `C` (such as Wave 13's
    SHA-256-locked closed-class function words / morphological orbits `O ⊆ C`), then for ALL
    `β ∈ ℝ`:
    1. Every pair `u, w ∈ C` has exact `0.0` pairwise ratio and log-odds distortion;
    2. For every nonempty morphological orbit `O ⊆ C`, the within-orbit conditional
       distribution `p_β(u) / ∑_{w ∈ O} p_β(w)` is 100% invariant to brain steering! -/
theorem closed_class_zero_tax_pairwise_log_odds_and_orbit_invariance
    {V : ℕ} [NeZero V] {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E : Fin V → ℝ)
    (C : Finset (Fin V)) (hzero : ∀ v ∈ C, E v = 0) (β : ℝ) :
    (∀ u ∈ C, ∀ w ∈ C,
      gibbsTilt p E β u / gibbsTilt p E β w = p u / p w ∧
      Real.log (gibbsTilt p E β u / gibbsTilt p E β w) = Real.log (p u / p w)) ∧
    (∀ O : Finset (Fin V), O ⊆ C → O.Nonempty → ∀ u ∈ O,
      gibbsTilt p E β u / (∑ w ∈ O, gibbsTilt p E β w) = p u / (∑ w ∈ O, p w)) := by
  have hZne : gibbsZ p E β ≠ 0 := ne_of_gt (gibbsZ_pos hp E β)
  have hpt : ∀ v ∈ C, gibbsTilt p E β v = p v / gibbsZ p E β := by
    intro v hv
    unfold gibbsTilt
    rw [hzero v hv, mul_zero, Real.exp_zero, mul_one]
  refine ⟨?_, ?_⟩
  · intro u hu w hw
    rw [hpt u hu, hpt w hw]
    have hpw : p w ≠ 0 := ne_of_gt (hp w)
    have hrat : (p u / gibbsZ p E β) / (p w / gibbsZ p E β) = p u / p w := by
      field_simp [hZne, hpw]
    exact ⟨hrat, congrArg Real.log hrat⟩
  · intro O hOC hO u hu
    rw [hpt u (hOC hu)]
    have hsum : ∑ w ∈ O, gibbsTilt p E β w = (∑ w ∈ O, p w) / gibbsZ p E β := by
      rw [Finset.sum_div]
      exact Finset.sum_congr rfl (fun w hw => hpt w (hOC hw))
    have hsum_ne : (∑ w ∈ O, p w) ≠ 0 :=
      ne_of_gt (Finset.sum_pos (fun w _ => hp w) hO)
    rw [hsum]
    field_simp [hZne, hsum_ne]

/-- **Edge 19c — Universal Forced-Slot Argmax Flip Threshold vs. Zero-Tilt Gate & Quadratic `β* = μ/λ`.**
    For any positive probability distribution `p` on `Fin V` (`V ≥ 1`, non-vacuous for all `V ≥ 2`):
    1. **Exact universal flip threshold:** For any `v*, u ∈ Fin V` with `Δ := E u - E v* > 0`,
       `p_β(v*) < p_β(u) ↔ log(p(v*) / p(u)) / Δ < β` — certifying that flat tilt flips any
       dominant grammatical token above its exact log-odds barrier, while for any forced slot
       with `p(v*) ≥ 1 - ε` and `p(u) ≤ ε` (`ε ∈ (0, 1)`), staying at `β ≤ log((1 - ε)/ε) / Δ`
       guarantees `p_β(u) ≤ p_β(v*)`;
    2. **Zero-gate zero-tax protection:** Setting `β_eff = β_0 * 0` (e.g., when an entropy gate
       zeroes `g(H) = 0` on forced slots) yields exact `p_{β_eff} = p` and `D_KL = 0`;
    3. **Optimal variance-matched coupling:** `J(β) = μ β V - (λ/2) β² V` (`λ > 0, V ≥ 0`)
       completes the square to `μ² V / (2λ) - (λ V / 2)(β - μ/λ)²`, bounded by `μ² V / (2λ)`
       and **uniquely** achieving the maximum at `β = μ/λ` whenever `V > 0`. -/
theorem entropy_gated_forced_slot_protection_and_quadratic_beta_star
    {V : ℕ} [NeZero V] {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (hsum : ∑ v : Fin V, p v = 1)
    (E : Fin V → ℝ) :
    (∀ (vstar u : Fin V) (β : ℝ), 0 < E u - E vstar →
      (gibbsTilt p E β vstar < gibbsTilt p E β u ↔
        Real.log (p vstar / p u) / (E u - E vstar) < β)) ∧
    (∀ (vstar u : Fin V) {ε β : ℝ}, 0 < ε → ε < 1 →
      1 - ε ≤ p vstar → p u ≤ ε → 0 < E u - E vstar →
      β ≤ Real.log ((1 - ε) / ε) / (E u - E vstar) →
      gibbsTilt p E β u ≤ gibbsTilt p E β vstar) ∧
    (∀ β0 : ℝ, gibbsTilt p E (β0 * 0) = p ∧ finiteKL (gibbsTilt p E (β0 * 0)) p = 0) ∧
    (∀ {μ lam varE β : ℝ}, 0 < lam → 0 ≤ varE →
      μ * β * varE - (lam / 2) * β ^ 2 * varE =
        (μ ^ 2 * varE) / (2 * lam) - (lam * varE / 2) * (β - μ / lam) ^ 2 ∧
      μ * β * varE - (lam / 2) * β ^ 2 * varE ≤ (μ ^ 2 * varE) / (2 * lam) ∧
      (0 < varE →
        (μ * β * varE - (lam / 2) * β ^ 2 * varE = (μ ^ 2 * varE) / (2 * lam) ↔
          β = μ / lam))) := by
  have hiff : ∀ (vstar u : Fin V) (β : ℝ), 0 < E u - E vstar →
      (gibbsTilt p E β vstar < gibbsTilt p E β u ↔
        Real.log (p vstar / p u) / (E u - E vstar) < β) := by
    intro vstar u β hΔ
    have hZpos : 0 < gibbsZ p E β := gibbsZ_pos hp E β
    have hpv : 0 < p vstar := hp vstar
    have hpu : 0 < p u := hp u
    have hsplit : Real.exp (β * E u) = Real.exp (β * E vstar) * Real.exp (β * (E u - E vstar)) := by
      rw [← Real.exp_add]; congr 1; ring
    have hexpv : 0 < Real.exp (β * E vstar) := Real.exp_pos _
    unfold gibbsTilt
    rw [div_lt_div_iff_of_pos_right hZpos, hsplit]
    have hmul_iff :
        p vstar * Real.exp (β * E vstar) < p u * (Real.exp (β * E vstar) * Real.exp (β * (E u - E vstar))) ↔
          p vstar / p u < Real.exp (β * (E u - E vstar)) := by
      rw [div_lt_iff₀ hpu]
      constructor <;> intro h
      · nlinarith
      · nlinarith
    rw [hmul_iff, div_lt_iff₀ hΔ, ← Real.log_lt_iff_lt_exp (div_pos hpv hpu)]
  refine ⟨hiff, ?_, ?_, ?_⟩
  · intro vstar u ε β hε0 hε1 hpv hpu hΔ hβ
    by_contra hlt
    push Not at hlt
    have hgt := (hiff vstar u β hΔ).mp hlt
    have hrat : (1 - ε) / ε ≤ p vstar / p u := by
      rw [div_le_div_iff₀ hε0 (hp u)]
      nlinarith
    have hlog_le : Real.log ((1 - ε) / ε) ≤ Real.log (p vstar / p u) :=
      Real.log_le_log (div_pos (by linarith) hε0) hrat
    have hdiv_le : Real.log ((1 - ε) / ε) / (E u - E vstar) ≤ Real.log (p vstar / p u) / (E u - E vstar) :=
      div_le_div_of_nonneg_right hlog_le (le_of_lt hΔ)
    linarith
  · intro β0
    rw [mul_zero]
    have hZ0 : gibbsZ p E 0 = 1 := by
      unfold gibbsZ
      simp [hsum]
    have ht0 : gibbsTilt p E 0 = p := by
      funext v
      unfold gibbsTilt
      rw [hZ0]
      simp
    refine ⟨ht0, ?_⟩
    rw [ht0]
    unfold finiteKL
    apply Finset.sum_eq_zero
    intro v _
    rw [div_self (ne_of_gt (hp v)), Real.log_one, mul_zero]
  · intro μ lam varE β hlam hvar
    have hlam_ne : lam ≠ 0 := ne_of_gt hlam
    have hsq :
        μ * β * varE - (lam / 2) * β ^ 2 * varE =
          (μ ^ 2 * varE) / (2 * lam) - (lam * varE / 2) * (β - μ / lam) ^ 2 := by
      field_simp [hlam_ne]
      ring
    refine ⟨hsq, ?_, ?_⟩
    · rw [hsq]
      have hpen : 0 ≤ (lam * varE / 2) * (β - μ / lam) ^ 2 :=
        mul_nonneg (div_nonneg (mul_nonneg (le_of_lt hlam) hvar) (by norm_num)) (sq_nonneg _)
      linarith
    · intro hvar_pos
      rw [hsq]
      have hc_pos : 0 < lam * varE / 2 := by positivity
      constructor
      · intro heq
        have hmul0 : (lam * varE / 2) * (β - μ / lam) ^ 2 = 0 := by linarith
        have hsq0 : (β - μ / lam) ^ 2 = 0 := (mul_eq_zero.mp hmul0).resolve_left (ne_of_gt hc_pos)
        linarith [sq_eq_zero_iff.mp hsq0]
      · intro hβeq
        rw [hβeq, sub_self, zero_pow (by norm_num), mul_zero, sub_zero]

end Edge19AmariGibbsCoupling

/-! ## EDGE 20: Continuous Trajectory Dominance Over Static Blur & Strike-Depression Anti-Looping -/

section Edge20TrajectoryAndStrikeDepression

/-- **Edge 20a — Pythagorean Dominance of Time-Indexed Brain Trajectories Over Static Segment Blur.**
    For any `K ≥ 1` time-indexed brain trajectory vectors `z : Fin K → (Fin D → ℝ)` with
    segment average `zBar j = (∑ t, z t j) / K`:
    1. Exact Pythagorean gap:
       `∑ t, ‖z_t‖² - ∑ t, ⟨zBar, z_t⟩ = ∑ t, ‖z_t - zBar‖² ≥ 0`;
    2. Strictly `> 0` whenever the trajectory moves (`∃ t j, z t j ≠ zBar j`). -/
theorem continuous_trajectory_strictly_dominates_static_mean_blur
    {K D : ℕ} [NeZero K] (z : Fin K → Fin D → ℝ) :
    let zBar : Fin D → ℝ := fun j => (∑ t : Fin K, z t j) / (K : ℝ)
    (∑ t : Fin K, ∑ j : Fin D, (z t j) ^ 2) -
        (∑ t : Fin K, ∑ j : Fin D, zBar j * z t j) =
      ∑ t : Fin K, ∑ j : Fin D, (z t j - zBar j) ^ 2 ∧
    0 ≤ ∑ t : Fin K, ∑ j : Fin D, (z t j - zBar j) ^ 2 ∧
    ((∃ t : Fin K, ∃ j : Fin D, z t j ≠ zBar j) →
      (∑ t : Fin K, ∑ j : Fin D, zBar j * z t j) <
        (∑ t : Fin K, ∑ j : Fin D, (z t j) ^ 2)) := by
  intro zBar
  have hKpos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne K)
  have hKne : (K : ℝ) ≠ 0 := ne_of_gt hKpos
  have hpyth :
      (∑ t : Fin K, ∑ j : Fin D, (z t j) ^ 2) -
        (∑ t : Fin K, ∑ j : Fin D, zBar j * z t j) =
      ∑ t : Fin K, ∑ j : Fin D, (z t j - zBar j) ^ 2 := by
    rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ) (f := fun t j => (z t j) ^ 2)]
    rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ) (f := fun t j => zBar j * z t j)]
    rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ) (f := fun t j => (z t j - zBar j) ^ 2)]
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro j _
    have hsum_z : ∑ t : Fin K, z t j = (K : ℝ) * zBar j := by
      dsimp only [zBar]
      field_simp [hKne]
    have hexp :
        ∑ t : Fin K, (z t j - zBar j) ^ 2 =
          (∑ t : Fin K, (z t j) ^ 2) - 2 * zBar j * (∑ t : Fin K, z t j) +
          (K : ℝ) * (zBar j) ^ 2 := by
      have hpt : ∀ t : Fin K, (z t j - zBar j) ^ 2 = (z t j) ^ 2 - 2 * zBar j * z t j + (zBar j) ^ 2 := by
        intro t; ring
      simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
               Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [hexp, ← Finset.mul_sum, hsum_z]
    ring
  have hnn : 0 ≤ ∑ t : Fin K, ∑ j : Fin D, (z t j - zBar j) ^ 2 :=
    Finset.sum_nonneg (fun _ _ => Finset.sum_nonneg (fun _ _ => sq_nonneg _))
  refine ⟨hpyth, hnn, ?_⟩
  rintro ⟨t0, j0, hne⟩
  have hpos_inner : 0 < ∑ j : Fin D, (z t0 j - zBar j) ^ 2 := by
    apply Finset.sum_pos' (fun j _ => sq_nonneg _)
    exact ⟨j0, Finset.mem_univ j0, sq_pos_of_ne_zero (sub_ne_zero.mpr hne)⟩
  have hpos_tot : 0 < ∑ t : Fin K, ∑ j : Fin D, (z t j - zBar j) ^ 2 := by
    apply Finset.sum_pos' (fun t _ => Finset.sum_nonneg (fun _ _ => sq_nonneg _))
    exact ⟨t0, Finset.mem_univ t0, hpos_inner⟩
  linarith

/-- **Edge 20b — Strike-Depression Guaranteed Anti-Looping on Slow HRF Plateaus.**
    On a persistent HRF plateau where content word 1 has higher raw brain energy than
    runner-up word 2 (`E1 > E2 > 0`), Wave 2A/8 Strike Depression (`r_n = (1 - u)^n`,
    `u ∈ (0, 1)`) strictly decays word 1's effective energy on every emission and guarantees
    a finite switch step `N ≥ 1` after which `(1 - u)^n * E1 < E2` for ALL `n ≥ N`
    (with immediate 1-step switch iff `1 - u < E2 / E1`). -/
theorem strike_depression_strictly_breaks_hrf_plateau_repetition
    {E1 E2 u : ℝ} (hE2 : 0 < E2) (hE12 : E2 < E1) (hu0 : 0 < u) (hu1 : u < 1) :
    (∀ n : ℕ, (1 - u) ^ (n + 1) * E1 < (1 - u) ^ n * E1) ∧
    (∃ N : ℕ, 1 ≤ N ∧ ∀ n ≥ N, (1 - u) ^ n * E1 < E2) ∧
    ((1 - u) * E1 < E2 ↔ 1 - u < E2 / E1) := by
  have hE1 : 0 < E1 := lt_trans hE2 hE12
  have h1mu_pos : 0 < 1 - u := by linarith
  have h1mu_lt1 : 1 - u < 1 := by linarith
  refine ⟨?_, ?_, ?_⟩
  · intro n
    rw [pow_succ]
    have hp : 0 < (1 - u) ^ n := pow_pos h1mu_pos n
    have hdec : (1 - u) ^ n * (1 - u) < (1 - u) ^ n := by nlinarith
    exact mul_lt_mul_of_pos_right hdec hE1
  · have hlim := exists_pow_lt_of_lt_one (div_pos hE2 hE1) h1mu_lt1
    rcases hlim with ⟨N, hN⟩
    have hN_lt : (1 - u) ^ N * E1 < E2 := (lt_div_iff₀ hE1).mp hN
    have hN_ge1 : 1 ≤ N := by
      by_contra h0
      have hNeq0 : N = 0 := by omega
      subst hNeq0
      simp only [pow_zero, one_mul] at hN_lt
      linarith
    refine ⟨N, hN_ge1, ?_⟩
    intro n hn
    have hpow_le : (1 - u) ^ n ≤ (1 - u) ^ N :=
      pow_le_pow_of_le_one (le_of_lt h1mu_pos) (le_of_lt h1mu_lt1) hn
    have hmul_le : (1 - u) ^ n * E1 ≤ (1 - u) ^ N * E1 :=
      mul_le_mul_of_nonneg_right hpow_le (le_of_lt hE1)
    exact lt_of_le_of_lt hmul_le hN_lt
  · exact (lt_div_iff₀ hE1).symm

/-- **Edge 20c — Strike-Depression Resource Invariance, Iterated Recovery Contraction,
    Strictly Positive Floor & Unique Globally Attracting Periodic Fixed Point.**
    For spending fraction `u ∈ (0, 1)`, recovery rate `α ∈ (0, 1]`, and `k : ℕ` silent
    recovery ticks between emissions (period `k + 1 ≥ 1`):
    1. Both emission (`r ↦ (1 - u) r`) and 1-step recovery (`recStep α r = (1 - α) r + α`)
       preserve the open-closed physical resource band `(0, 1]`;
    2. `k` iterated silent recovery steps obey the exact closed-form contraction
       `(recStep α)^[k] r = 1 - (1 - α)^k (1 - r)`;
    3. One emit-plus-`k`-recover cycle `T(x) = (1 - u) * ((recStep α)^[k] x)` has a **unique**
       fixed point `r* = ((1 - u) (1 - q)) / (1 - (1 - u) q) ∈ [0, 1)` (`q = (1 - α)^k`),
       strictly positive (`0 < r*`) whenever `1 ≤ k`, AND strictly globally contracts every
       state toward `r*`: `|T(x) - r*| = ((1 - u) q) |x - r*|` with `(1 - u) q ∈ [0, 1)`. -/
theorem strike_depression_resource_floor_and_recovery_fixed_point
    {u α r : ℝ} (hu0 : 0 < u) (hu1 : u < 1) (hα0 : 0 < α) (hα1 : α ≤ 1)
    (hr0 : 0 < r) (hr1 : r ≤ 1) (k : ℕ) :
    let recStep : ℝ → ℝ := fun x => (1 - α) * x + α
    let q := (1 - α) ^ k
    let rstar := ((1 - u) * (1 - q)) / (1 - (1 - u) * q)
    (0 < (1 - u) * r ∧ (1 - u) * r ≤ 1) ∧
    (0 < recStep r ∧ recStep r ≤ 1) ∧
    (∀ x : ℝ, (recStep ^[k]) x = 1 - q * (1 - x)) ∧
    ((∀ x : ℝ, (1 - u) * (recStep ^[k]) x = x ↔ x = rstar) ∧
      0 ≤ rstar ∧ rstar < 1 ∧ (1 ≤ k → 0 < rstar)) ∧
    (0 ≤ (1 - u) * q ∧ (1 - u) * q < 1 ∧
      ∀ x : ℝ, |(1 - u) * (recStep ^[k]) x - rstar| = ((1 - u) * q) * |x - rstar|) := by
  intro recStep q rstar
  have h1mu0 : 0 < 1 - u := by linarith
  have h1mα0 : 0 ≤ 1 - α := by linarith
  have h1mα1 : 1 - α < 1 := by linarith
  have hiter : ∀ m : ℕ, ∀ x : ℝ, (recStep ^[m]) x = 1 - (1 - α) ^ m * (1 - x) := by
    intro m
    induction m with
    | zero => intro x; simp
    | succ m ih =>
      intro x
      rw [Function.iterate_succ_apply', ih x]
      dsimp only [recStep]
      rw [pow_succ']
      ring
  have hq0 : 0 ≤ q := pow_nonneg h1mα0 k
  have hq1 : q ≤ 1 := pow_le_one₀ h1mα0 (le_of_lt h1mα1)
  have hcon_nn : 0 ≤ (1 - u) * q := mul_nonneg (le_of_lt h1mu0) hq0
  have hcon_lt1 : (1 - u) * q < 1 := by nlinarith
  have hden_pos : 0 < 1 - (1 - u) * q := by linarith
  have hden_ne : 1 - (1 - u) * q ≠ 0 := ne_of_gt hden_pos
  have hfp_iff : ∀ x : ℝ, (1 - u) * (recStep ^[k]) x = x ↔ x = rstar := by
    intro x
    rw [hiter k x]
    change (1 - u) * (1 - q * (1 - x)) = x ↔ x = rstar
    dsimp only [rstar]
    constructor
    · intro h
      exact (eq_div_iff hden_ne).mpr (by linarith)
    · intro hx
      rw [hx]
      field_simp [hden_ne]
      ring
  have hrstar_nn : 0 ≤ rstar :=
    div_nonneg (mul_nonneg (le_of_lt h1mu0) (by linarith)) (le_of_lt hden_pos)
  have hrstar_lt1 : rstar < 1 := by
    dsimp only [rstar]
    rw [div_lt_one hden_pos]
    nlinarith
  have hrstar_pos : 1 ≤ k → 0 < rstar := by
    intro hk
    have hq_lt1 : q < 1 := pow_lt_one₀ h1mα0 h1mα1 (by omega)
    exact div_pos (mul_pos h1mu0 (by linarith)) hden_pos
  have hcontract : ∀ x : ℝ, |(1 - u) * (recStep ^[k]) x - rstar| = ((1 - u) * q) * |x - rstar| := by
    intro x
    have hfp_eq : (1 - u) * (recStep ^[k]) rstar = rstar := (hfp_iff rstar).mpr rfl
    have hdiff : (1 - u) * (recStep ^[k]) x - rstar = ((1 - u) * q) * (x - rstar) := by
      calc (1 - u) * (recStep ^[k]) x - rstar
          = (1 - u) * (recStep ^[k]) x - (1 - u) * (recStep ^[k]) rstar := by rw [hfp_eq]
        _ = (1 - u) * (1 - q * (1 - x)) - (1 - u) * (1 - q * (1 - rstar)) := by
            rw [hiter k x, hiter k rstar]
        _ = ((1 - u) * q) * (x - rstar) := by ring
    rw [hdiff, abs_mul, abs_of_nonneg hcon_nn]
  exact ⟨⟨mul_pos h1mu0 hr0, by nlinarith⟩,
         ⟨by dsimp only [recStep]; nlinarith, by dsimp only [recStep]; nlinarith⟩,
         hiter k,
         ⟨hfp_iff, hrstar_nn, hrstar_lt1, hrstar_pos⟩,
         ⟨hcon_nn, hcon_lt1, hcontract⟩⟩

end Edge20TrajectoryAndStrikeDepression

/-! ## EDGE 21: Acoustic-to-Semantic Bayes `PoE` Prior Upgrade & Dirichlet Floor Veto Guard -/

section Edge21AcousticSemanticPoE

/-- Normalized Bayes Product-of-Experts posterior `p_PoE(v) = (L(v) P(v)) / ∑_w L(w) P(w)`. -/
noncomputable def poePost {V : ℕ} (L P : Fin V → ℝ) (v : Fin V) : ℝ :=
  (L v * P v) / ∑ w : Fin V, L w * P w

/-- **Edge 21a — Exact Log-Odds & Expected Cross-Entropy Gain from a Lower-PPL Pure-Physics Prior.**
    Given acoustic likelihood `L(s) > 0`, two positive language priors `P1, P2`, and positive
    weights `Q` (specializing to true KL / perplexity when `∑ Q = 1`):
    1. On any paired choice `(s_pos, s_neg)`, upgrading `P1 → P2` shifts the Bayes log-posterior
       odds by the exact prior log-odds shift `(log P2(s_pos) - log P1(s_pos)) - (log P2(s_neg) - log P1(s_neg))`;
    2. Expected log-prior gain `∑ Q(s) (log P2(s) - log P1(s))` equals exact KL drop
       `D_KL(Q ‖ P1) - D_KL(Q ‖ P2)`;
    3. Strict lower-KL / lower-PPL lift: `D_KL(Q ‖ P2) < D_KL(Q ‖ P1)` holds **if and only if**
       expected joint log-likelihood gain `∑ Q(s) (log(L(s) P2(s)) - log(L(s) P1(s)))` is strictly `> 0`. -/
theorem bayes_poe_lower_perplexity_prior_strictly_lifts_expected_log_odds
    {S : ℕ} (L P1 P2 Q : Fin S → ℝ)
    (hL : ∀ s, 0 < L s) (hP1 : ∀ s, 0 < P1 s) (hP2 : ∀ s, 0 < P2 s) (hQ : ∀ s, 0 < Q s) :
    (∀ s_pos s_neg : Fin S,
      Real.log ((L s_pos * P2 s_pos) / (L s_neg * P2 s_neg)) -
        Real.log ((L s_pos * P1 s_pos) / (L s_neg * P1 s_neg)) =
      (Real.log (P2 s_pos) - Real.log (P1 s_pos)) -
        (Real.log (P2 s_neg) - Real.log (P1 s_neg))) ∧
    (∑ s : Fin S, Q s * (Real.log (P2 s) - Real.log (P1 s)) =
      finiteKL Q P1 - finiteKL Q P2) ∧
    (finiteKL Q P2 < finiteKL Q P1 ↔
      0 < ∑ s : Fin S, Q s * (Real.log (L s * P2 s) - Real.log (L s * P1 s))) := by
  have hkl_diff :
      ∑ s : Fin S, Q s * (Real.log (P2 s) - Real.log (P1 s)) =
        finiteKL Q P1 - finiteKL Q P2 := by
    unfold finiteKL
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro s _
    rw [Real.log_div (ne_of_gt (hQ s)) (ne_of_gt (hP1 s)),
        Real.log_div (ne_of_gt (hQ s)) (ne_of_gt (hP2 s))]
    ring
  refine ⟨?_, hkl_diff, ?_⟩
  · intro sp sn
    rw [Real.log_div (ne_of_gt (mul_pos (hL sp) (hP2 sp))) (ne_of_gt (mul_pos (hL sn) (hP2 sn))),
        Real.log_div (ne_of_gt (mul_pos (hL sp) (hP1 sp))) (ne_of_gt (mul_pos (hL sn) (hP1 sn))),
        Real.log_mul (ne_of_gt (hL sp)) (ne_of_gt (hP2 sp)),
        Real.log_mul (ne_of_gt (hL sn)) (ne_of_gt (hP2 sn)),
        Real.log_mul (ne_of_gt (hL sp)) (ne_of_gt (hP1 sp)),
        Real.log_mul (ne_of_gt (hL sn)) (ne_of_gt (hP1 sn))]
    ring
  · have hL_cancel :
        ∑ s : Fin S, Q s * (Real.log (L s * P2 s) - Real.log (L s * P1 s)) =
          ∑ s : Fin S, Q s * (Real.log (P2 s) - Real.log (P1 s)) := by
      apply Finset.sum_congr rfl
      intro s _
      rw [Real.log_mul (ne_of_gt (hL s)) (ne_of_gt (hP2 s)),
          Real.log_mul (ne_of_gt (hL s)) (ne_of_gt (hP1 s))]
      ring
    rw [hL_cancel, hkl_diff]
    constructor <;> intro h <;> linarith

/-- **Edge 21b — Normalized Zero-Support PoE Veto Catastrophe vs. Soft Dirichlet Floor
    Uniform NLL Ceiling & Acoustic Overridability.**
    For any probability priors `P_LM, P_bg` on `Fin V` (`V ≥ 1`, `P_bg(v) ≥ p_min > 0`) and
    Soft Dirichlet Floor `P_ε(v) = (1 - ε) P_LM(v) + ε P_bg(v)` (`ε ∈ (0, 1)`):
    1. **Zero-Support Veto Catastrophe:** For any positive acoustic likelihood `L : Fin V → ℝ`
       and any `v_true, v_alt` with `P_LM(v_true) = 0` and `0 < P_LM(v_alt)`, the normalized
       Bayes posterior gives `poePost L P_LM v_true = 0 < poePost L P_LM v_alt`, regardless
       of how large the acoustic likelihood ratio `L(v_true) / L(v_alt)` is;
    2. **Soft Dirichlet Floor Normalization & Uniform NLL Ceiling:** `∑ P_ε = 1` and for every
       token `v`, `0 < ε p_min ≤ P_ε(v) ≤ 1` and `-log P_ε(v) ≤ -log(ε p_min)`;
    3. **Guaranteed Acoustic Overridability:** Whenever acoustic evidence exceeds the finite
       floor ratio `L(v_alt) / (ε p_min) < L(v_true)`, the normalized floored posterior strictly
       recovers `poePost L P_ε v_alt < poePost L P_ε v_true`. -/
theorem poe_zero_support_veto_catastrophe_and_dirichlet_floor_bound
    {V : ℕ} [NeZero V] (P_LM P_bg : Fin V → ℝ)
    (hLM_nn : ∀ v, 0 ≤ P_LM v) (hLM_sum : ∑ v : Fin V, P_LM v = 1)
    (hbg_sum : ∑ v : Fin V, P_bg v = 1)
    {ε pmin : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (hpmin : 0 < pmin)
    (hbg_min : ∀ v, pmin ≤ P_bg v) :
    let P_eps : Fin V → ℝ := fun v => (1 - ε) * P_LM v + ε * P_bg v
    (∀ (L : Fin V → ℝ), (∀ v, 0 < L v) → ∀ v_true v_alt : Fin V,
      P_LM v_true = 0 → 0 < P_LM v_alt →
      0 < ∑ w : Fin V, L w * P_LM w ∧
      poePost L P_LM v_true = 0 ∧
      poePost L P_LM v_true < poePost L P_LM v_alt) ∧
    (∑ v : Fin V, P_eps v = 1) ∧
    (∀ v : Fin V,
      0 < ε * pmin ∧ ε * pmin ≤ P_eps v ∧ P_eps v ≤ 1 ∧
      -Real.log (P_eps v) ≤ -Real.log (ε * pmin)) ∧
    (∀ (L : Fin V → ℝ), (∀ v, 0 < L v) → ∀ v_true v_alt : Fin V,
      L v_alt / (ε * pmin) < L v_true →
      poePost L P_eps v_alt < poePost L P_eps v_true) := by
  intro P_eps
  have hbg_nn : ∀ v : Fin V, 0 ≤ P_bg v := fun v => le_trans (le_of_lt hpmin) (hbg_min v)
  have hLM_le1 : ∀ v : Fin V, P_LM v ≤ 1 := by
    intro v
    calc P_LM v ≤ ∑ w : Fin V, P_LM w :=
          Finset.single_le_sum (fun w _ => hLM_nn w) (Finset.mem_univ v)
      _ = 1 := hLM_sum
  have hbg_le1 : ∀ v : Fin V, P_bg v ≤ 1 := by
    intro v
    calc P_bg v ≤ ∑ w : Fin V, P_bg w :=
          Finset.single_le_sum (fun w _ => hbg_nn w) (Finset.mem_univ v)
      _ = 1 := hbg_sum
  have hfloor_pos : 0 < ε * pmin := mul_pos hε0 hpmin
  have hPeps_ge : ∀ v : Fin V, ε * pmin ≤ P_eps v := by
    intro v
    dsimp only [P_eps]
    have h1 : 0 ≤ (1 - ε) * P_LM v := mul_nonneg (by linarith) (hLM_nn v)
    have h2 : ε * pmin ≤ ε * P_bg v := mul_le_mul_of_nonneg_left (hbg_min v) (le_of_lt hε0)
    linarith
  have hPeps_le1 : ∀ v : Fin V, P_eps v ≤ 1 := by
    intro v
    dsimp only [P_eps]
    have h1 : (1 - ε) * P_LM v ≤ (1 - ε) * 1 := mul_le_mul_of_nonneg_left (hLM_le1 v) (by linarith)
    have h2 : ε * P_bg v ≤ ε * 1 := mul_le_mul_of_nonneg_left (hbg_le1 v) (le_of_lt hε0)
    linarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro L hL vt va hvt hva
    have hZ_pos : 0 < ∑ w : Fin V, L w * P_LM w := by
      apply Finset.sum_pos' (fun w _ => mul_nonneg (le_of_lt (hL w)) (hLM_nn w))
      exact ⟨va, Finset.mem_univ va, mul_pos (hL va) hva⟩
    have hpost_vt : poePost L P_LM vt = 0 := by
      unfold poePost
      rw [hvt, mul_zero, zero_div]
    have hpost_va : 0 < poePost L P_LM va := by
      unfold poePost
      exact div_pos (mul_pos (hL va) hva) hZ_pos
    exact ⟨hZ_pos, hpost_vt, by linarith⟩
  · dsimp only [P_eps]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hLM_sum, hbg_sum]
    ring
  · intro v
    have hlog := Real.log_le_log hfloor_pos (hPeps_ge v)
    exact ⟨hfloor_pos, hPeps_ge v, hPeps_le1 v, by linarith⟩
  · intro L hL vt va hratio
    have hZ_pos : 0 < ∑ w : Fin V, L w * P_eps w :=
      Finset.sum_pos (fun w _ => mul_pos (hL w) (lt_of_lt_of_le hfloor_pos (hPeps_ge w)))
        Finset.univ_nonempty
    unfold poePost
    apply div_lt_div_of_pos_right _ hZ_pos
    have hlt_num : L va < L vt * (ε * pmin) := (div_lt_iff₀ hfloor_pos).mp hratio
    have h1 : L va * P_eps va ≤ L va := by
      have := mul_le_mul_of_nonneg_left (hPeps_le1 va) (le_of_lt (hL va))
      linarith
    have h2 : L vt * (ε * pmin) ≤ L vt * P_eps vt :=
      mul_le_mul_of_nonneg_left (hPeps_ge vt) (le_of_lt (hL vt))
    linarith

/-- **Edge 21c — Safe Convex Interpolation Between Acoustic-Domain and Wave 14A Priors.**
    For any `p1, p2 > 0` and interpolation weight `λ ∈ [0, 1]`, concavity of `log` guarantees
    the mixture negative log-likelihood never exceeds the convex combination of constituent NLLs:
    `-log((1 - λ) p1 + λ p2) ≤ (1 - λ)(-log p1) + λ(-log p2)`. -/
theorem causal_acoustic_prior_linear_interpolation_convex_nll
    {p1 p2 lam : ℝ} (hp1 : 0 < p1) (hp2 : 0 < p2) (hlam0 : 0 ≤ lam) (hlam1 : lam ≤ 1) :
    -Real.log ((1 - lam) * p1 + lam * p2) ≤
      (1 - lam) * (-Real.log p1) + lam * (-Real.log p2) := by
  set m : ℝ := (1 - lam) * p1 + lam * p2 with hm_def
  have hm_pos : 0 < m := by
    rcases eq_or_lt_of_le hlam0 with rfl | hlam_pos
    · simpa [hm_def] using hp1
    · have h1 : 0 ≤ (1 - lam) * p1 := mul_nonneg (by linarith) (le_of_lt hp1)
      have h2 : 0 < lam * p2 := mul_pos hlam_pos hp2
      linarith [hm_def]
  have hm_ne : m ≠ 0 := ne_of_gt hm_pos
  have h1 : Real.log (p1 / m) ≤ p1 / m - 1 := Real.log_le_sub_one_of_pos (div_pos hp1 hm_pos)
  have h2 : Real.log (p2 / m) ≤ p2 / m - 1 := Real.log_le_sub_one_of_pos (div_pos hp2 hm_pos)
  rw [Real.log_div (ne_of_gt hp1) hm_ne] at h1
  rw [Real.log_div (ne_of_gt hp2) hm_ne] at h2
  have hw1 : (1 - lam) * (Real.log p1 - Real.log m) ≤ (1 - lam) * (p1 / m - 1) :=
    mul_le_mul_of_nonneg_left h1 (by linarith)
  have hw2 : lam * (Real.log p2 - Real.log m) ≤ lam * (p2 / m - 1) :=
    mul_le_mul_of_nonneg_left h2 hlam0
  have hsum_zero : (1 - lam) * (p1 / m - 1) + lam * (p2 / m - 1) = 0 := by
    field_simp [hm_ne]
    rw [hm_def]
    ring
  linarith

end Edge21AcousticSemanticPoE

/-! ## EDGE 22: 4D Bilateral Swap `P_LR ∈ SO(4)` Obstruction vs. `P_LR`-Odd Hemispheric Currents -/

section Edge22FourChannelChiralParity

/-- Permutation representation of a 4-channel sensor relabeling `σ ∈ S_4` as a `4×4` real matrix
    `P_σ(i, j) = δ_{σ(i), j}` (`submatrix 1 σ id`). -/
def permMat4 (σ : Equiv.Perm (Fin 4)) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.submatrix (1 : Matrix (Fin 4) (Fin 4) ℝ) σ id

/-- Concrete 4-channel Muse bilateral left–right hemisphere swap permutation
    `P_LR = (0 ↔ 3)(1 ↔ 2)` (`TP9 ↔ TP10`, `AF7 ↔ AF8`). -/
def bilateralPerm4 : Equiv.Perm (Fin 4) :=
  Equiv.swap (0 : Fin 4) 3 * Equiv.swap (1 : Fin 4) 2

/-- Concrete improper single-pair swap reflection `R_12 = (1 ↔ 2)` (`AF7 ↔ AF8`, fixing `0, 3`). -/
def frontalPerm4 : Equiv.Perm (Fin 4) :=
  Equiv.swap (1 : Fin 4) 2

/-- `4×4` permutation matrix for the bilateral hemisphere swap `P_LR = (0 ↔ 3)(1 ↔ 2)`. -/
def bilateralSwap4 : Matrix (Fin 4) (Fin 4) ℝ := permMat4 bilateralPerm4

/-- `4×4` permutation matrix for the improper frontal swap `R_12 = (1 ↔ 2)`. -/
def frontalSwap4 : Matrix (Fin 4) (Fin 4) ℝ := permMat4 frontalPerm4

lemma permMat4_orth (σ : Equiv.Perm (Fin 4)) :
    (permMat4 σ)ᵀ * permMat4 σ = 1 := by
  ext i j
  simp only [permMat4, Matrix.mul_apply, Matrix.transpose_apply, Matrix.submatrix_apply,
             id_eq, Matrix.one_apply]
  rw [Finset.sum_eq_single (σ.symm i)]
  · simp only [Equiv.apply_symm_apply, ↓reduceIte, one_mul]
  · intro k _ hk
    have hne : σ k ≠ i := fun h => hk (by rw [← h, Equiv.symm_apply_apply])
    simp [hne]
  · intro h; exact absurd (Finset.mem_univ _) h

lemma permMat4_conj_apply (σ : Equiv.Perm (Fin 4)) (Ω : Matrix (Fin 4) (Fin 4) ℝ)
    (i j : Fin 4) :
    (permMat4 σ * Ω * (permMat4 σ)ᵀ) i j = Ω (σ i) (σ j) := by
  have hleft : ∀ k : Fin 4, (permMat4 σ * Ω) i k = Ω (σ i) k := by
    intro k
    simp only [permMat4, Matrix.mul_apply, Matrix.submatrix_apply, id_eq, Matrix.one_apply]
    rw [Finset.sum_eq_single (σ i)]
    · simp
    · intro l _ hl
      simp [Ne.symm hl]
    · intro h; exact absurd (Finset.mem_univ _) h
  rw [Matrix.mul_apply]
  simp_rw [hleft]
  simp only [Matrix.transpose_apply, permMat4, Matrix.submatrix_apply, id_eq, Matrix.one_apply]
  rw [Finset.sum_eq_single (σ j)]
  · simp
  · intro k _ hk
    simp [Ne.symm hk]
  · intro h; exact absurd (Finset.mem_univ _) h

lemma permMat4_det (σ : Equiv.Perm (Fin 4)) :
    Matrix.det (permMat4 σ) = (Equiv.Perm.sign σ : ℝ) := by
  unfold permMat4
  rw [Matrix.det_permute, Matrix.det_one, mul_one]

/-- Self-dual `su(2)_L` and anti-self-dual `su(2)_R` 3-vectors of a `4×4` skew-symmetric
    matrix `Ω ∈ so(4)`:
      `L = (Ω_01 + Ω_23, Ω_02 - Ω_13, Ω_03 + Ω_12)`
      `R = (Ω_01 - Ω_23, Ω_02 + Ω_13, Ω_03 - Ω_12)`. -/
def chiralEnergyL (Ω : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  (Ω 0 1 + Ω 2 3) ^ 2 + (Ω 0 2 - Ω 1 3) ^ 2 + (Ω 0 3 + Ω 1 2) ^ 2

def chiralEnergyR (Ω : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  (Ω 0 1 - Ω 2 3) ^ 2 + (Ω 0 2 + Ω 1 3) ^ 2 + (Ω 0 3 - Ω 1 2) ^ 2

/-- Normalized chiral helicity `χ(Ω) = (E_L(Ω) - E_R(Ω)) / (E_L(Ω) + E_R(Ω))`. -/
noncomputable def chiralChi (Ω : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  (chiralEnergyL Ω - chiralEnergyR Ω) / (chiralEnergyL Ω + chiralEnergyR Ω)

/-- Half-squared Frobenius norm `‖Ω‖²_half = (E_L + E_R)/2 = ∑_{i<j} Ω_{ij}²` on `so(4)`. -/
noncomputable def frobNormSq4 (Ω : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  (chiralEnergyL Ω + chiralEnergyR Ω) / 2

/-- **Edge 22a — Bilateral Hemisphere Swap `P_LR ∈ SO(4)` Annihilates ALL `SO(4)`-Invariant
    Features (`E_L`, `E_R`, `χ`, and Every `SO(4)`-Conjugation-Invariant Functional).**
    Because swapping Left ↔ Right on 4 bilateral sensors (`0 ↔ 3` AND `1 ↔ 2`) is a product
    of **two** disjoint transpositions:
    1. `P_LR` is orthogonal (`P_LRᵀ * P_LR = 1`);
    2. **`det(P_LR) = +1`** (`P_LR ∈ SO(4)`!);
    3. For ANY skew-symmetric `Ω ∈ so(4)` (`Ωᵀ = -Ω`), conjugating `Ω' = P_LR Ω P_LRᵀ`
       preserves `E_L(Ω') = E_L(Ω)`, `E_R(Ω') = E_R(Ω)`, `χ(Ω') = χ(Ω)`, AND EVERY
       `SO(4)`-invariant scalar functional `F(Ω') = F(Ω)` — proving mathematically why no
       `SO(4)`-invariant feature can distinguish exact `P_LR`-mirrored skew states `(Ω, P_LR Ω P_LRᵀ)`. -/
theorem bilateral_swap_in_so4_annihilates_chiral_energies
    (Ω : Matrix (Fin 4) (Fin 4) ℝ) (hskew : Ωᵀ = -Ω) :
    bilateralSwap4ᵀ * bilateralSwap4 = 1 ∧
    Matrix.det bilateralSwap4 = 1 ∧
    chiralEnergyL (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = chiralEnergyL Ω ∧
    chiralEnergyR (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = chiralEnergyR Ω ∧
    chiralChi (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = chiralChi Ω ∧
    (∀ F : Matrix (Fin 4) (Fin 4) ℝ → ℝ,
      (∀ R : Matrix (Fin 4) (Fin 4) ℝ, Rᵀ * R = 1 → Matrix.det R = 1 → F (R * Ω * Rᵀ) = F Ω) →
      F (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = F Ω) := by
  have hskew_ij : ∀ i j : Fin 4, Ω j i = -Ω i j := by
    intro i j
    have h := congrFun (congrFun hskew i) j
    simpa [Matrix.transpose_apply, Matrix.neg_apply] using h
  have horth : bilateralSwap4ᵀ * bilateralSwap4 = 1 := permMat4_orth bilateralPerm4
  have hdet : Matrix.det bilateralSwap4 = 1 := by
    unfold bilateralSwap4
    rw [permMat4_det, bilateralPerm4, map_mul,
        Equiv.Perm.sign_swap (by decide : (0 : Fin 4) ≠ 3),
        Equiv.Perm.sign_swap (by decide : (1 : Fin 4) ≠ 2)]
    norm_num
  have hb0 : bilateralPerm4 0 = 3 := by decide
  have hb1 : bilateralPerm4 1 = 2 := by decide
  have hb2 : bilateralPerm4 2 = 1 := by decide
  have hb3 : bilateralPerm4 3 = 0 := by decide
  have hEL : chiralEnergyL (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = chiralEnergyL Ω := by
    unfold chiralEnergyL bilateralSwap4
    simp only [permMat4_conj_apply, hb0, hb1, hb2, hb3]
    rw [hskew_ij 2 3, hskew_ij 0 1, hskew_ij 1 3, hskew_ij 0 2, hskew_ij 0 3, hskew_ij 1 2]
    ring
  have hER : chiralEnergyR (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = chiralEnergyR Ω := by
    unfold chiralEnergyR bilateralSwap4
    simp only [permMat4_conj_apply, hb0, hb1, hb2, hb3]
    rw [hskew_ij 2 3, hskew_ij 0 1, hskew_ij 1 3, hskew_ij 0 2, hskew_ij 0 3, hskew_ij 1 2]
    ring
  have hchi : chiralChi (bilateralSwap4 * Ω * bilateralSwap4ᵀ) = chiralChi Ω := by
    unfold chiralChi
    rw [hEL, hER]
  exact ⟨horth, hdet, hEL, hER, hchi, fun F hF => hF bilateralSwap4 horth hdet⟩

/-- **Edge 22b — Improper Single-Pair Reflection (`det = -1`) Swaps `su(2)_L ↔ su(2)_R` and Flips `χ`.**
    By contrast with the even bilateral swap, swapping a single pair `R_12 = (1 ↔ 2)` has
    `R_12ᵀ R_12 = 1` and **`det(R_12) = -1`**, exchanging `E_L ↔ E_R` identically while
    conserving total energy `E_L + E_R` and flipping both `E_L - E_R ↦ -(E_L - E_R)` and
    normalized chirality `χ ↦ -χ`. -/
theorem improper_single_swap_exchanges_chiral_sectors_and_flips_chi
    (Ω : Matrix (Fin 4) (Fin 4) ℝ) (hskew : Ωᵀ = -Ω) :
    frontalSwap4ᵀ * frontalSwap4 = 1 ∧
    Matrix.det frontalSwap4 = -1 ∧
    chiralEnergyL (frontalSwap4 * Ω * frontalSwap4ᵀ) = chiralEnergyR Ω ∧
    chiralEnergyR (frontalSwap4 * Ω * frontalSwap4ᵀ) = chiralEnergyL Ω ∧
    (chiralEnergyL (frontalSwap4 * Ω * frontalSwap4ᵀ) +
       chiralEnergyR (frontalSwap4 * Ω * frontalSwap4ᵀ) =
     chiralEnergyL Ω + chiralEnergyR Ω) ∧
    (chiralEnergyL (frontalSwap4 * Ω * frontalSwap4ᵀ) -
       chiralEnergyR (frontalSwap4 * Ω * frontalSwap4ᵀ) =
     -(chiralEnergyL Ω - chiralEnergyR Ω)) ∧
    chiralChi (frontalSwap4 * Ω * frontalSwap4ᵀ) = -chiralChi Ω := by
  have hskew_ij : ∀ i j : Fin 4, Ω j i = -Ω i j := by
    intro i j
    have h := congrFun (congrFun hskew i) j
    simpa [Matrix.transpose_apply, Matrix.neg_apply] using h
  have horth : frontalSwap4ᵀ * frontalSwap4 = 1 := permMat4_orth frontalPerm4
  have hdet : Matrix.det frontalSwap4 = -1 := by
    unfold frontalSwap4
    rw [permMat4_det, frontalPerm4, Equiv.Perm.sign_swap (by decide : (1 : Fin 4) ≠ 2)]
    norm_num
  have hf0 : frontalPerm4 0 = 0 := by decide
  have hf1 : frontalPerm4 1 = 2 := by decide
  have hf2 : frontalPerm4 2 = 1 := by decide
  have hf3 : frontalPerm4 3 = 3 := by decide
  have hLR : chiralEnergyL (frontalSwap4 * Ω * frontalSwap4ᵀ) = chiralEnergyR Ω := by
    unfold chiralEnergyL chiralEnergyR frontalSwap4
    simp only [permMat4_conj_apply, hf0, hf1, hf2, hf3]
    rw [hskew_ij 1 2]
    ring
  have hRL : chiralEnergyR (frontalSwap4 * Ω * frontalSwap4ᵀ) = chiralEnergyL Ω := by
    unfold chiralEnergyL chiralEnergyR frontalSwap4
    simp only [permMat4_conj_apply, hf0, hf1, hf2, hf3]
    rw [hskew_ij 1 2]
    ring
  have hsum_eq :
      chiralEnergyL (frontalSwap4 * Ω * frontalSwap4ᵀ) +
        chiralEnergyR (frontalSwap4 * Ω * frontalSwap4ᵀ) =
      chiralEnergyL Ω + chiralEnergyR Ω := by
    rw [hLR, hRL]; ring
  have hdiff_eq :
      chiralEnergyL (frontalSwap4 * Ω * frontalSwap4ᵀ) -
        chiralEnergyR (frontalSwap4 * Ω * frontalSwap4ᵀ) =
      -(chiralEnergyL Ω - chiralEnergyR Ω) := by
    rw [hLR, hRL]; ring
  have hchi_flip : chiralChi (frontalSwap4 * Ω * frontalSwap4ᵀ) = -chiralChi Ω := by
    unfold chiralChi
    rw [hdiff_eq, hsum_eq, neg_div]
  exact ⟨horth, hdet, hLR, hRL, hsum_eq, hdiff_eq, hchi_flip⟩

/-- **Edge 22c — `P_LR`-Odd Hemispheric Lateralization Currents in `so(4)` & Frobenius-Norm Scale Invariance.**
    Under conjugation `Ω' = P_LR Ω P_LRᵀ` by the bilateral swap `P_LR = (0↔3)(1↔2)`:
    1. Trans-hemispheric currents flip sign: `Ω'_{03} = -Ω_{03}` and `Ω'_{12} = -Ω_{12}`;
    2. Intra-hemispheric & cross-diagonal power contrasts flip sign:
       `(Ω'_{01})² - (Ω'_{23})² = -((Ω_{01})² - (Ω_{23})²)` and
       `(Ω'_{02})² - (Ω'_{13})² = -((Ω_{02})² - (Ω_{13})²)`;
    3. The canonical Frobenius energy `frobNormSq4 Ω = (E_L + E_R)/2` is `P_LR`-invariant
       (`frobNormSq4 Ω' = frobNormSq4 Ω`), so normalizing by `√(frobNormSq4 Ω)` preserves exact
       `P_LR`-oddness while achieving genuine invariance under positive uniform amplitude rescaling
       `Ω ↦ c • Ω` (`c > 0`, and all `c ≠ 0` for the quadratic contrasts)! -/
theorem bilateral_parity_odd_lateralization_currents_in_so4
    (Ω : Matrix (Fin 4) (Fin 4) ℝ) (hskew : Ωᵀ = -Ω) :
    let Ω' := bilateralSwap4 * Ω * bilateralSwap4ᵀ
    Ω' 0 3 = -(Ω 0 3) ∧
    Ω' 1 2 = -(Ω 1 2) ∧
    (Ω' 0 1) ^ 2 - (Ω' 2 3) ^ 2 = -((Ω 0 1) ^ 2 - (Ω 2 3) ^ 2) ∧
    (Ω' 0 2) ^ 2 - (Ω' 1 3) ^ 2 = -((Ω 0 2) ^ 2 - (Ω 1 3) ^ 2) ∧
    frobNormSq4 Ω' = frobNormSq4 Ω ∧
    (0 < frobNormSq4 Ω →
      (∀ c : ℝ, 0 < c →
        (c • Ω) 0 3 / Real.sqrt (frobNormSq4 (c • Ω)) = Ω 0 3 / Real.sqrt (frobNormSq4 Ω) ∧
        (c • Ω) 1 2 / Real.sqrt (frobNormSq4 (c • Ω)) = Ω 1 2 / Real.sqrt (frobNormSq4 Ω)) ∧
      (∀ c : ℝ, c ≠ 0 →
        ((c • Ω) 0 1) ^ 2 / frobNormSq4 (c • Ω) - ((c • Ω) 2 3) ^ 2 / frobNormSq4 (c • Ω) =
          (Ω 0 1) ^ 2 / frobNormSq4 Ω - (Ω 2 3) ^ 2 / frobNormSq4 Ω ∧
        ((c • Ω) 0 2) ^ 2 / frobNormSq4 (c • Ω) - ((c • Ω) 1 3) ^ 2 / frobNormSq4 (c • Ω) =
          (Ω 0 2) ^ 2 / frobNormSq4 Ω - (Ω 1 3) ^ 2 / frobNormSq4 Ω)) := by
  intro Ω'
  have hskew_ij : ∀ i j : Fin 4, Ω j i = -Ω i j := by
    intro i j
    have h := congrFun (congrFun hskew i) j
    simpa [Matrix.transpose_apply, Matrix.neg_apply] using h
  have hb0 : bilateralPerm4 0 = 3 := by decide
  have hb1 : bilateralPerm4 1 = 2 := by decide
  have hb2 : bilateralPerm4 2 = 1 := by decide
  have hb3 : bilateralPerm4 3 = 0 := by decide
  have h03 : Ω' 0 3 = -(Ω 0 3) := by
    dsimp only [Ω', bilateralSwap4]
    rw [permMat4_conj_apply, hb0, hb3, hskew_ij 0 3]
  have h12 : Ω' 1 2 = -(Ω 1 2) := by
    dsimp only [Ω', bilateralSwap4]
    rw [permMat4_conj_apply, hb1, hb2, hskew_ij 1 2]
  have h01 : Ω' 0 1 = -(Ω 2 3) := by
    dsimp only [Ω', bilateralSwap4]
    rw [permMat4_conj_apply, hb0, hb1, hskew_ij 2 3]
  have h23 : Ω' 2 3 = -(Ω 0 1) := by
    dsimp only [Ω', bilateralSwap4]
    rw [permMat4_conj_apply, hb2, hb3, hskew_ij 0 1]
  have h02 : Ω' 0 2 = -(Ω 1 3) := by
    dsimp only [Ω', bilateralSwap4]
    rw [permMat4_conj_apply, hb0, hb2, hskew_ij 1 3]
  have h13 : Ω' 1 3 = -(Ω 0 2) := by
    dsimp only [Ω', bilateralSwap4]
    rw [permMat4_conj_apply, hb1, hb3, hskew_ij 0 2]
  have hfn_inv : frobNormSq4 Ω' = frobNormSq4 Ω := by
    have h22a := bilateral_swap_in_so4_annihilates_chiral_energies Ω hskew
    unfold frobNormSq4
    rw [h22a.2.2.1, h22a.2.2.2.1]
  have hfn_scale : ∀ c : ℝ, frobNormSq4 (c • Ω) = c ^ 2 * frobNormSq4 Ω := by
    intro c
    unfold frobNormSq4 chiralEnergyL chiralEnergyR
    simp only [Matrix.smul_apply, smul_eq_mul]
    ring
  refine ⟨h03, h12, ?_, ?_, hfn_inv, ?_⟩
  · rw [h01, h23]; ring
  · rw [h02, h13]; ring
  · intro hfn
    have hfn_ne : frobNormSq4 Ω ≠ 0 := ne_of_gt hfn
    have hsqrt_pos : 0 < Real.sqrt (frobNormSq4 Ω) := Real.sqrt_pos.mpr hfn
    have hsqrt_ne : Real.sqrt (frobNormSq4 Ω) ≠ 0 := ne_of_gt hsqrt_pos
    refine ⟨?_, ?_⟩
    · intro c hc
      have hsqrt_c : Real.sqrt (frobNormSq4 (c • Ω)) = c * Real.sqrt (frobNormSq4 Ω) := by
        rw [hfn_scale c, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq (le_of_lt hc)]
      have hc_ne : c ≠ 0 := ne_of_gt hc
      simp only [Matrix.smul_apply, smul_eq_mul, hsqrt_c]
      refine ⟨?_, ?_⟩ <;> field_simp [hc_ne, hsqrt_ne]
    · intro c hc
      simp only [Matrix.smul_apply, smul_eq_mul, hfn_scale c]
      refine ⟨?_, ?_⟩ <;> field_simp [hc, hfn_ne]

end Edge22FourChannelChiralParity

/-! ## Registered Node Metadata (All 15 Theorems, `root := .mathematics`, `kind := .proven`) -/

section RegisteredNodes

def node_asymmetric_cross_modal_split_wiener_dominates_full_and_hard : NodeMeta :=
  { decl := ``asymmetric_cross_modal_split_wiener_dominates_full_and_hard,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 18A (ASYMMETRIC CROSS-MODAL WIENER OPTIMALITY & FULL-ATLAS NOISE BLOWUP): mode-wise square completion proves Wiener w*_k globally minimizes coupling risk, naive full-D_L coupling blows up by ∑_{k≥d} (v_B - λ_k²) over split truncation, and Wiener strictly beats hard truncation",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_split_subspace_syntactic_zero_tax_invariance : NodeMeta :=
  { decl := ``split_subspace_syntactic_zero_tax_invariance,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 18B (ORTHOGONAL SPLIT-SUBSPACE SYNTACTIC ZERO-TAX INVARIANCE): symmetric idempotent semantic-block projector leaves ker(P)=im(I-P) orthogonal and normalized Gibbs log-odds for same-semantic-projection tokens 100% invariant",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_multi_human_pooling_unlocks_semantic_modes : NodeMeta :=
  { decl := ``multi_human_pooling_unlocks_semantic_modes,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 18C (MULTI-HUMAN ZERO-LABEL POOLING DIMENSION UNLOCKING): sharp alignment-noise crossover δ² < ((M-1)/M)(σ²/T) monotonically expands resolved mode count and strictly lowers Wiener coupling risk",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_amari_eflat_gibbs_tilt_kl_identity_and_monotone_semantic_lift : NodeMeta :=
  { decl := ``amari_eflat_gibbs_tilt_kl_identity_and_monotone_semantic_lift,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 19A (AMARI e-FLAT GIBBS TILT EXACT KL-REWARD IDENTITY & MONOTONE LIFT): D_KL(p_β‖p) = β E_{p_β}[E] - log Z(β), d/dβ E_{p_β}[E] = Var_{p_β}(E) ≥ 0, Monotone(E_{p_β}[E]), and d/dβ D_KL = β Var_{p_β}(E)",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_closed_class_zero_tax_pairwise_log_odds_and_orbit_invariance : NodeMeta :=
  { decl := ``closed_class_zero_tax_pairwise_log_odds_and_orbit_invariance,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 19B (CLOSED-CLASS ZERO-TAX PAIRWISE LOG-ODDS & ORBIT INVARIANCE): zero-masking brain energy on closed-class syntactic tokens preserves 0.0 pairwise log-odds distortion and 100% invariance of within-orbit morphological conditionals",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_entropy_gated_forced_slot_protection_and_quadratic_beta_star : NodeMeta :=
  { decl := ``entropy_gated_forced_slot_protection_and_quadratic_beta_star,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 19C (UNIVERSAL FORCED-SLOT FLIP THRESHOLD VS. ZERO-GATE & UNIQUE QUADRATIC β*): exact iff threshold log(p_v*/p_u)/Δ < β (all V≥2), zero-gate β0*0=0 preserves D_KL=0, and quadratic objective uniquely picks β*=μ/λ when Var(E)>0",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_continuous_trajectory_strictly_dominates_static_mean_blur : NodeMeta :=
  { decl := ``continuous_trajectory_strictly_dominates_static_mean_blur,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 20A (PYTHAGOREAN DOMINANCE OF TIME-INDEXED TRAJECTORIES OVER STATIC BLUR): ∑‖z_t‖² - ∑⟨zBar,z_t⟩ = ∑‖z_t - zBar‖² > 0 on any moving neural trajectory",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_strike_depression_strictly_breaks_hrf_plateau_repetition : NodeMeta :=
  { decl := ``strike_depression_strictly_breaks_hrf_plateau_repetition,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 20B (STRIKE-DEPRESSION ANTI-LOOPING ON SLOW HRF PLATEAUS): multiplicative resource decay (1-u)^n strictly lowers emitted-word energy below runner-up E2 for all n ≥ N (with N ≥ 1)",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_strike_depression_resource_floor_and_recovery_fixed_point : NodeMeta :=
  { decl := ``strike_depression_resource_floor_and_recovery_fixed_point,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 20C (STRIKE-DEPRESSION INVARIANCE, ITERATED CONTRACTION, POSITIVE FLOOR & UNIQUE FIXED POINT): (recStep)^[k] = 1-(1-α)^k(1-r), unique globally attracting fixed point r* ∈ [0,1) with r*>0 for k≥1",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_bayes_poe_lower_perplexity_prior_strictly_lifts_expected_log_odds : NodeMeta :=
  { decl := ``bayes_poe_lower_perplexity_prior_strictly_lifts_expected_log_odds,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 21A (ACOUSTIC-TO-SEMANTIC BAYES POE PRIOR UPGRADE LAW): exact paired log-odds shift, expected KL reduction D_KL(Q‖P1)-D_KL(Q‖P2), and strict-lift iff D_KL(Q‖P2)<D_KL(Q‖P1) ↔ 0<E_Q[log(L P2)-log(L P1)]",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_poe_zero_support_veto_catastrophe_and_dirichlet_floor_bound : NodeMeta :=
  { decl := ``poe_zero_support_veto_catastrophe_and_dirichlet_floor_bound,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 21B (NORMALIZED ZERO-SUPPORT POE VETO CATASTROPHE VS. SOFT DIRICHLET FLOOR OVERRIDABILITY): zero prior forces poePost=0 under arbitrary L>0, while Soft Dirichlet Floor guarantees normalization, NLL ceiling -log(ε p_min), and acoustic override",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_causal_acoustic_prior_linear_interpolation_convex_nll : NodeMeta :=
  { decl := ``causal_acoustic_prior_linear_interpolation_convex_nll,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 21C (CONVEX NLL SAFETY OF ACOUSTIC-TO-WAVE14A PRIOR INTERPOLATION): concavity of log certifies -log((1-λ)p1 + λ p2) ≤ (1-λ)(-log p1) + λ(-log p2)",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_bilateral_swap_in_so4_annihilates_chiral_energies : NodeMeta :=
  { decl := ``bilateral_swap_in_so4_annihilates_chiral_energies,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 22A (BILATERAL SWAP P_LR ∈ SO(4) ANNIHILATES ALL SO(4)-INVARIANT FEATURES): P_LR=(0↔3)(1↔2) has P_LRᵀP_LR=1 and det=+1, leaving E_L, E_R, χ, and every SO(4)-invariant functional identically equal on mirrored skew states (Ω, P_LR Ω P_LRᵀ)",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_improper_single_swap_exchanges_chiral_sectors_and_flips_chi : NodeMeta :=
  { decl := ``improper_single_swap_exchanges_chiral_sectors_and_flips_chi,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 22B (IMPROPER SINGLE-PAIR SWAP det = -1 EXCHANGES su(2)_L ↔ su(2)_R AND FLIPS χ): frontal swap R_12=(1↔2) has det=-1, exchanges E_L↔E_R, conserves E_L+E_R, and flips χ↦-χ",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

def node_bilateral_parity_odd_lateralization_currents_in_so4 : NodeMeta :=
  { decl := ``bilateral_parity_odd_lateralization_currents_in_so4,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 22C (P_LR-ODD HEMISPHERIC LATERALIZATION CURRENTS IN so(4) & FROBENIUS SCALE INVARIANCE): trans-hemispheric currents (Ω_03, Ω_12) and intra-hemispheric contrasts flip sign under P_LR while Frobenius-normalized ratios are invariant under positive rescaling c>0",
    paper := "Zero-NN Asymmetric Brain-Language Coupling & Chiral Parity Laws (Edges 18-22)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws

/-! ## Complete Axiom Verification Checks (ALL 15 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.asymmetric_cross_modal_split_wiener_dominates_full_and_hard
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.split_subspace_syntactic_zero_tax_invariance
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.multi_human_pooling_unlocks_semantic_modes
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.amari_eflat_gibbs_tilt_kl_identity_and_monotone_semantic_lift
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.closed_class_zero_tax_pairwise_log_odds_and_orbit_invariance
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.entropy_gated_forced_slot_protection_and_quadratic_beta_star
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.continuous_trajectory_strictly_dominates_static_mean_blur
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.strike_depression_strictly_breaks_hrf_plateau_repetition
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.strike_depression_resource_floor_and_recovery_fixed_point
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.bayes_poe_lower_perplexity_prior_strictly_lifts_expected_log_odds
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.poe_zero_support_veto_catastrophe_and_dirichlet_floor_bound
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.causal_acoustic_prior_linear_interpolation_convex_nll
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.bilateral_swap_in_so4_annihilates_chiral_energies
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.improper_single_swap_exchanges_chiral_sectors_and_flips_chi
#print axioms Foundation.Rung0.ZeroNNAsymmetricBrainLanguageLaws.bilateral_parity_odd_lateralization_currents_in_so4
