/-
Rung 0 (substrate) — MULTI-STEP ACTIVE QUESTIONING HORIZON, SPINOR VS. QUOTIENT QUESTIONING
OBSTRUCTION, AND HORIZON-DERIVED CURIOSITY GAIN
(cross-program bridge uniting `ActiveQuestioningAgency`, `SpinorPolarityDoubleCover`, and
`SemanticManifoldBridge`).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `ActiveQuestioningAgency`
+ `SemanticManifoldBridge` + `SpinorPolarityDoubleCover`):
1. SPINOR VS. QUOTIENT QUESTIONING OBSTRUCTION:
   * Given two competing world-hypotheses differing by a hidden central-sign flip
     (`f₁ a x := ρ a *ᵥ x`, `f₂ a x := ρ (z * a) *ᵥ x`):
     - `quotient_zero_polarity_questionDiv`: under ANY matrix representation `φ` killing `z`
       (`φ z = 1`), `questionDiv = 0` for EVERY action `a` and state `x`. Directly instantiated on
       `BinaryTetrahedral →* SO(3)` (`binaryTetrahedral_so3_zero_polarity_questionDiv`) and
       `Extraspecial32Minus →* M_n(ℝ)` for `n < 8`
       (`extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv`).
     - `spinor_maximal_polarity_questionDiv`: under ANY representation `ρ` with `ρ z = -1` and
       orthogonal `ρ a`, `questionDiv = 4 * ∑ i, (x i) ^ 2` (`4 ‖x‖²`), which is the exact sphere
       maximum among all norm-preserving hypothesis pairs, certifying single-probe identification
       for every observation with `euclidDist obs (ρ a *ᵥ x) < euclidNorm x`. Directly
       instantiated on `binaryTetrahedralLeftOrth` (`2T` on `ℝ⁴`) and `rhoMinusSO8Mat`
       (`2^{1+4}_-` on `ℝ⁸`).
2. TWO-SIDED MULTI-STEP NOISY-EMBEDDING PROBE HORIZON (`Z_math` + ACTIVE QUESTIONING):
   * `multihop_question_identifies_with_approx_transport_local` &
     `multihop_question_identifies_with_approx_transport` (one-sided) and
     `multihop_question_two_sided_identifies_local` (two-sided): given two competing
     world-hypotheses `(step₁, R₁)` and `(step₂, R₂)` with orthogonal 1-hop transport operators
     having 1-hop error `≤ ε`, true outcome separation
     `Δ := euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c))`, and readout noise
     bound `η`: whenever **`η + (w.length : ℝ) * ε < Δ / 2`**, nearest-predicted-basin
     classification uniquely identifies Hypothesis 1 under any `η`-noisy H1 observation AND
     uniquely identifies Hypothesis 2 under any `η`-noisy H2 observation, each with margin at least
     `Δ - 2 * (η + (w.length : ℝ) * ε) > 0`.
   * `multihop_question_identifies_from_predicted_sep`: agent-checkable companion using ONLY the
     predicted separation `Δ_hat := euclidDist pred₁ pred₂` (computable prior to probing) and
     `hR₁, hloc₁` alone: `η + (w.length : ℝ) * ε < Δ_hat / 2` guarantees exact H1 identification
     with margin `≥ Δ_hat - 2 * (η + (w.length : ℝ) * ε)`.
   * `multihop_question_horizon_sharp`: exact boundary tightness witness at `η + L * ε = Δ / 2`
     (exact distance tie) AND strict misclassification witness inside the same theorem for every
     observation-noise overshoot `δ > 0` beyond `Δ / 2` whenever `0 < η + L * ε`
     (`euclidDist obs_fail pred₂ < euclidDist obs_fail pred₁`).
3. HORIZON-DERIVED CURIOSITY GAIN (CONNECTING PART 2 TO `ActiveQuestioningAgency.waitUtility`):
   * `classifyHyp pred₁ pred₂ obs`: concrete nearest-predicted-basin binary classifier.
   * `probeSuccessProb μ h obs pred₁ pred₂`: exact post-probe identification success probability
     under any finite observation distribution `(μ, h, obs)`.
   * `multihop_horizon_forces_unit_probe_success`: whenever `η + (w.length : ℝ) * ε < Δ / 2` and
     every positively weighted observation lies in the `η`-ball of the true hypothesis's outcome,
     the two-sided horizon mathematically **derives** `probeSuccessProb μ h obs pred₁ pred₂ = 1`.
   * `curiosityUtility` is an explicit `abbrev` alias of `ActiveQuestioningAgency.waitUtility`
     (no duplicated upstream utility law).
   * `multihop_probe_horizon_drives_curiosity_gain`: using the **derived** post-probe success
     probability `p_post := probeSuccessProb μ h obs pred₁ pred₂` and per-hop probe cost
     `(w.length : ℝ) * c_step`, proves directly from the two-sided horizon
     `η + (w.length : ℝ) * ε < Δ / 2` and the budget condition
     `(w.length : ℝ) * c_step < (1 - p0) * (R + pen)` that `p_post = 1` AND
     `waitUtility p_post R pen ((w.length : ℝ) * c_step) > actUtility p0 R pen`.

SCOPE (honest; do not round up):
- Pure Euclidean (`ℓ²`) geometry, orthogonal matrix algebra, finite weighted sums, and reduced-form
  real decision utility over `ℝ`.
- `curiosityUtility`, `curiosity_probe_optimal_iff`, and `high_hazard_makes_curiosity_optimal` are
  aliases/corollaries of `ActiveQuestioningAgency.waitUtility` / `wait_beats_act_iff` /
  `high_penalty_favors_waiting` and are NOT registered as duplicate nodes; the genuinely new
  registered results in Part 3 are `multihop_horizon_forces_unit_probe_success` and
  `multihop_probe_horizon_drives_curiosity_gain`, which derive `p_post = 1` from the geometric
  two-sided horizon `η + (w.length : ℝ) * ε < Δ / 2`.
- Does not model multi-round Bayesian belief-state POMDPs or stochastic RL exploration schedules.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ActiveQuestioningAgency
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.SpinorPolarityDoubleCover

namespace Foundation.Rung0.ActiveQuestioningHorizon

open Foundation.Meta
open Foundation.Rung0.ActiveQuestioningAgency
  (sqDist euclidDist euclidDist_nonneg euclidDist_comm euclidDist_sq euclidDist_triangle
   questionDiv single_question_identifies_under_noise actUtility waitUtility wait_beats_act_iff
   high_penalty_favors_waiting)
open Foundation.Rung0.SemanticManifoldBridge
  (euclidNorm euclidNorm_nonneg euclidNorm_sq euclidNorm_zero euclidNorm_smul
   relChain applyChain PathLocalErr orth_preserves_euclidNorm
   semantic_multihop_linear_error_bound_local)
open Foundation.Rung0.SpinorPolarityDoubleCover
  (euclidDist_eq_euclidNorm_sub euclidDist_neg_self euclidNorm_pos_of_ne_zero
   euclidDist_le_two_mul_norm_of_eq_norm binaryTetrahedralLeftOrth
   binaryTetrahedralLeftOrth_orth binaryTetrahedralLeftOrth_zElem
   rhoMinusSO8Mat rhoMinusSO8Mat_orth rhoMinusSO8Mat_zElem)
open Foundation.Rung0.BinaryTetrahedralObstruction
  (BinaryTetrahedral binaryTetrahedral_no_faithful_so3)
open Foundation.Rung0.FrobeniusSchurObstruction
  (Extraspecial32Minus extraspecial32Minus_no_nonabelian_real_lt_eight)
open scoped Matrix BigOperators

/-! ## Part 1: Spinor vs. Quotient Questioning Obstruction -/

/-- **QUOTIENT POLARITY QUESTIONING OBSTRUCTION:**
under ANY matrix representation `φ : G →* M_n(ℝ)` killing `z` (`φ z = 1`), two competing
world-hypotheses differing by a hidden central-sign flip (`φ a *ᵥ x` vs. `φ (z * a) *ᵥ x`) have
identically zero `questionDiv` for EVERY action `a : G` and state `x : Fin n → ℝ`. -/
theorem quotient_zero_polarity_questionDiv {G : Type*} [Monoid G] {n : ℕ}
    (φ : G →* Matrix (Fin n) (Fin n) ℝ) {z : G} (hker : φ z = 1)
    (a : G) (x : Fin n → ℝ) :
    questionDiv (fun g v => φ g *ᵥ v) (fun g v => φ (z * g) *ᵥ v) a x = 0 := by
  unfold questionDiv sqDist
  dsimp only
  rw [map_mul, hker, Matrix.one_mul]
  simp

/-- Direct `2T →* SO(3)` instantiation: every `SO(3)` representation of `BinaryTetrahedral` has
identically zero polarity `questionDiv` across all actions `a` and states `x ∈ ℝ³`. -/
theorem binaryTetrahedral_so3_zero_polarity_questionDiv
    (φ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ)
    (a : BinaryTetrahedral) (x : Fin 3 → ℝ) :
    questionDiv
      (fun g v => (φ g).1 *ᵥ v)
      (fun g v => (φ (BinaryTetrahedral.zElem * g)).1 *ᵥ v) a x = 0 := by
  let φM : BinaryTetrahedral →* Matrix (Fin 3) (Fin 3) ℝ :=
    (Matrix.specialOrthogonalGroup (Fin 3) ℝ).subtype.comp φ
  have hker : φM BinaryTetrahedral.zElem = 1 :=
    congrArg Subtype.val (binaryTetrahedral_no_faithful_so3 φ).1
  exact quotient_zero_polarity_questionDiv φM hker a x

/-- Direct `2^{1+4}_- →* M_n(ℝ)` (`n < 8`, including `SO(4)`) instantiation: every real
representation of `Extraspecial32Minus` in dimension `< 8` has identically zero polarity
`questionDiv`. -/
theorem extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv {n : ℕ} (hn : n < 8)
    (σ : Extraspecial32Minus →* Matrix (Fin n) (Fin n) ℝ)
    (a : Extraspecial32Minus) (x : Fin n → ℝ) :
    questionDiv (fun g v => σ g *ᵥ v) (fun g v => σ (Extraspecial32Minus.zElem * g) *ᵥ v) a x = 0 :=
  quotient_zero_polarity_questionDiv σ (extraspecial32Minus_no_nonabelian_real_lt_eight hn σ).1 a x

/-- **SPINOR MAXIMAL POLARITY QUESTIONING LAW:**
under ANY matrix representation `ρ : G →* M_n(ℝ)` with `ρ z = -1` and orthogonal `ρ a`
(`(ρ a)ᵀ * ρ a = 1`):
1. `questionDiv` between `ρ a *ᵥ x` and `ρ (z * a) *ᵥ x` equals `4 * ∑ i, (x i) ^ 2` (`4 ‖x‖²`);
2. `4 * ∑ i, (x i) ^ 2` is the exact sphere maximum over all norm-preserving hypothesis pairs;
3. Every observation `obs` with `euclidDist obs (ρ a *ᵥ x) < euclidNorm x` uniquely identifies
   Hypothesis 1 over Hypothesis 2. -/
theorem spinor_maximal_polarity_questionDiv {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) {z : G} (hz : ρ z = -1)
    (a : G) (horth : (ρ a)ᵀ * ρ a = 1) (x : Fin n → ℝ) :
    questionDiv (fun g v => ρ g *ᵥ v) (fun g v => ρ (z * g) *ᵥ v) a x =
      4 * ∑ i : Fin n, (x i) ^ 2 ∧
    (∀ (u₁ u₂ : Fin n → ℝ), euclidNorm u₁ = euclidNorm x → euclidNorm u₂ = euclidNorm x →
      sqDist u₁ u₂ ≤ 4 * ∑ i : Fin n, (x i) ^ 2) ∧
    (∀ obs : Fin n → ℝ, euclidDist obs (ρ a *ᵥ x) < euclidNorm x →
      euclidDist obs (ρ a *ᵥ x) < euclidDist obs (ρ (z * a) *ᵥ x)) := by
  have hsum : ∑ i : Fin n, (x i) ^ 2 = dotProduct x x := by
    unfold dotProduct
    refine Finset.sum_congr rfl fun i _ => by ring
  have hflip : ρ (z * a) *ᵥ x = -(ρ a *ᵥ x) := by
    rw [map_mul, hz, neg_mul, one_mul, Matrix.neg_mulVec]
  have hdist : euclidDist (ρ a *ᵥ x) (ρ (z * a) *ᵥ x) = 2 * euclidNorm x := by
    rw [hflip, euclidDist_comm, euclidDist_neg_self, orth_preserves_euclidNorm horth x]
  have hqdiv : questionDiv (fun g v => ρ g *ᵥ v) (fun g v => ρ (z * g) *ᵥ v) a x =
      4 * ∑ i : Fin n, (x i) ^ 2 := by
    unfold questionDiv
    rw [← euclidDist_sq, hdist, mul_pow, euclidNorm_sq, ← hsum]
    ring
  refine ⟨hqdiv, ?_, ?_⟩
  · intro u₁ u₂ hu₁ hu₂
    have hle : euclidDist u₁ u₂ ≤ 2 * euclidNorm x := by
      have h1 := euclidDist_le_two_mul_norm_of_eq_norm (hu₁.trans hu₂.symm)
      rwa [hu₂] at h1
    have hsq : euclidDist u₁ u₂ ^ 2 ≤ (2 * euclidNorm x) ^ 2 :=
      pow_le_pow_left₀ (euclidDist_nonneg u₁ u₂) hle 2
    rw [euclidDist_sq, mul_pow, euclidNorm_sq, ← hsum] at hsq
    linarith
  · intro obs hobs
    have hrad : euclidDist obs (ρ a *ᵥ x) < (1 / 2 : ℝ) * euclidDist (ρ a *ᵥ x) (ρ (z * a) *ᵥ x) := by
      rw [hdist]
      linarith
    exact (single_question_identifies_under_noise (fun g v => ρ g *ᵥ v)
      (fun g v => ρ (z * g) *ᵥ v) a x obs hrad).1

/-- Direct `2T` 4D spinor instantiation of `spinor_maximal_polarity_questionDiv` (contrast with
`binaryTetrahedral_so3_zero_polarity_questionDiv`). -/
theorem binaryTetrahedral_spinor_maximal_polarity_questionDiv
    (a : BinaryTetrahedral) (x : Fin 4 → ℝ) :
    questionDiv (fun g v => binaryTetrahedralLeftOrth g *ᵥ v)
      (fun g v => binaryTetrahedralLeftOrth (BinaryTetrahedral.zElem * g) *ᵥ v) a x =
        4 * ∑ i : Fin 4, (x i) ^ 2 :=
  (spinor_maximal_polarity_questionDiv binaryTetrahedralLeftOrth
    binaryTetrahedralLeftOrth_zElem a (binaryTetrahedralLeftOrth_orth a) x).1

/-- Direct `2^{1+4}_-` `SO(8)` spinor instantiation of `spinor_maximal_polarity_questionDiv` (contrast
with `extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv`). -/
theorem extraspecial32Minus_so8_maximal_polarity_questionDiv
    (a : Extraspecial32Minus) (x : Fin 8 → ℝ) :
    questionDiv (fun g v => rhoMinusSO8Mat g *ᵥ v)
      (fun g v => rhoMinusSO8Mat (Extraspecial32Minus.zElem * g) *ᵥ v) a x =
        4 * ∑ i : Fin 8, (x i) ^ 2 :=
  (spinor_maximal_polarity_questionDiv rhoMinusSO8Mat
    rhoMinusSO8Mat_zElem a (rhoMinusSO8Mat_orth a) x).1

/-! ## Part 2: Two-Sided Multi-Step Noisy-Embedding Probe Horizon (`Z_math` + Active Questioning) -/

/-- **PATH-LOCAL MULTI-STEP NOISY-EMBEDDING PROBE HORIZON (H1 DIRECTION):**
suppose two competing world-hypotheses `(step₁, R₁)` and `(step₂, R₂)` have orthogonal 1-hop
transport operators with visited 1-hop transport errors `≤ ε` along probe word `w : List RelSym`
starting from `c : C`, true outcomes separated by
`Δ := euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c))`, and an observation `obs`
with readout noise `euclidDist obs (z (applyChain step₁ w c)) ≤ η`.
Whenever **`η + (w.length : ℝ) * ε < Δ / 2`**, nearest-predicted-basin classification uniquely
identifies Hypothesis 1 with zero error and margin at least
`Δ - 2 * (η + (w.length : ℝ) * ε) > 0`. -/
theorem multihop_question_identifies_with_approx_transport_local {RelSym C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ))
    (step₁ step₂ : RelSym → C → C)
    (R₁ R₂ : RelSym → Matrix (Fin n) (Fin n) ℝ)
    (ε η : ℝ)
    (hR₁ : ∀ r : RelSym, (R₁ r)ᵀ * R₁ r = 1)
    (hR₂ : ∀ r : RelSym, (R₂ r)ᵀ * R₂ r = 1)
    (w : List RelSym) (c : C)
    (hloc₁ : PathLocalErr z R₁ step₁ ε w c)
    (hloc₂ : PathLocalErr z R₂ step₂ ε w c)
    (obs : Fin n → ℝ)
    (hobs : euclidDist obs (z (applyChain step₁ w c)) ≤ η)
    (hhor : η + (w.length : ℝ) * ε <
      euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c)) / 2) :
    let pred₁ := relChain R₁ w *ᵥ z c
    let pred₂ := relChain R₂ w *ᵥ z c
    let Δ := euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c))
    euclidDist obs pred₁ < euclidDist obs pred₂ ∧
    sqDist obs pred₁ < sqDist obs pred₂ ∧
    Δ - 2 * (η + (w.length : ℝ) * ε) ≤ euclidDist obs pred₂ - euclidDist obs pred₁ := by
  dsimp only
  set y₁ := z (applyChain step₁ w c)
  set y₂ := z (applyChain step₂ w c)
  set pred₁ := relChain R₁ w *ᵥ z c
  set pred₂ := relChain R₂ w *ᵥ z c
  have herr₁ : euclidDist y₁ pred₁ ≤ (w.length : ℝ) * ε := by
    rw [euclidDist_comm, euclidDist_eq_euclidNorm_sub]
    exact semantic_multihop_linear_error_bound_local z R₁ step₁ ε hR₁ w c hloc₁
  have herr₂ : euclidDist pred₂ y₂ ≤ (w.length : ℝ) * ε := by
    rw [euclidDist_eq_euclidNorm_sub]
    exact semantic_multihop_linear_error_bound_local z R₂ step₂ ε hR₂ w c hloc₂
  have hupper : euclidDist obs pred₁ ≤ η + (w.length : ℝ) * ε := by
    have htri := euclidDist_triangle obs y₁ pred₁
    linarith
  have hlower : euclidDist y₁ y₂ - η - (w.length : ℝ) * ε ≤ euclidDist obs pred₂ := by
    have htri₁ := euclidDist_triangle y₁ obs y₂
    have htri₂ := euclidDist_triangle obs pred₂ y₂
    rw [euclidDist_comm y₁ obs] at htri₁
    linarith
  have hmargin : euclidDist y₁ y₂ - 2 * (η + (w.length : ℝ) * ε) ≤
      euclidDist obs pred₂ - euclidDist obs pred₁ := by
    linarith
  have hlt : euclidDist obs pred₁ < euclidDist obs pred₂ := by
    linarith
  have hsq : sqDist obs pred₁ < sqDist obs pred₂ := by
    rw [← euclidDist_sq, ← euclidDist_sq]
    exact sq_lt_sq' (by linarith [euclidDist_nonneg obs pred₁, euclidDist_nonneg obs pred₂]) hlt
  exact ⟨hlt, hsq, hmargin⟩

/-- **TWO-SIDED MULTI-STEP NOISY-EMBEDDING PROBE HORIZON:**
under `η + (w.length : ℝ) * ε < Δ / 2` and path-local orthogonal transport error `≤ ε` for both
hypotheses, nearest-predicted-basin classification is **decisive in BOTH directions**:
1. Every `η`-noisy observation under Hypothesis 1 is strictly closer to `pred₁` than `pred₂`
   (margin `≥ Δ - 2 * (η + w.length * ε) > 0`);
2. Every `η`-noisy observation under Hypothesis 2 is strictly closer to `pred₂` than `pred₁`
   (margin `≥ Δ - 2 * (η + w.length * ε) > 0`). -/
theorem multihop_question_two_sided_identifies_local {RelSym C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ))
    (step₁ step₂ : RelSym → C → C)
    (R₁ R₂ : RelSym → Matrix (Fin n) (Fin n) ℝ)
    (ε η : ℝ)
    (hR₁ : ∀ r : RelSym, (R₁ r)ᵀ * R₁ r = 1)
    (hR₂ : ∀ r : RelSym, (R₂ r)ᵀ * R₂ r = 1)
    (w : List RelSym) (c : C)
    (hloc₁ : PathLocalErr z R₁ step₁ ε w c)
    (hloc₂ : PathLocalErr z R₂ step₂ ε w c)
    (hhor : η + (w.length : ℝ) * ε <
      euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c)) / 2) :
    let pred₁ := relChain R₁ w *ᵥ z c
    let pred₂ := relChain R₂ w *ᵥ z c
    let Δ := euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c))
    (∀ obs : Fin n → ℝ, euclidDist obs (z (applyChain step₁ w c)) ≤ η →
      euclidDist obs pred₁ < euclidDist obs pred₂ ∧
      sqDist obs pred₁ < sqDist obs pred₂ ∧
      Δ - 2 * (η + (w.length : ℝ) * ε) ≤ euclidDist obs pred₂ - euclidDist obs pred₁) ∧
    (∀ obs : Fin n → ℝ, euclidDist obs (z (applyChain step₂ w c)) ≤ η →
      euclidDist obs pred₂ < euclidDist obs pred₁ ∧
      sqDist obs pred₂ < sqDist obs pred₁ ∧
      Δ - 2 * (η + (w.length : ℝ) * ε) ≤ euclidDist obs pred₁ - euclidDist obs pred₂) := by
  dsimp only
  refine ⟨fun obs hobs =>
    multihop_question_identifies_with_approx_transport_local z step₁ step₂ R₁ R₂ ε η
      hR₁ hR₂ w c hloc₁ hloc₂ obs hobs hhor, ?_⟩
  intro obs hobs
  have hhor_symm : η + (w.length : ℝ) * ε <
      euclidDist (z (applyChain step₂ w c)) (z (applyChain step₁ w c)) / 2 := by
    rwa [euclidDist_comm]
  have h := multihop_question_identifies_with_approx_transport_local z step₂ step₁ R₂ R₁ ε η
    hR₂ hR₁ w c hloc₂ hloc₁ obs hobs hhor_symm
  rw [euclidDist_comm (z (applyChain step₂ w c)) (z (applyChain step₁ w c))] at h
  exact h

/-- **GLOBAL MULTI-STEP NOISY-EMBEDDING PROBE HORIZON (`Z_math` + ACTIVE QUESTIONING):**
uniform 1-hop error specialization of `multihop_question_identifies_with_approx_transport_local`. -/
theorem multihop_question_identifies_with_approx_transport {RelSym C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ))
    (step₁ step₂ : RelSym → C → C)
    (R₁ R₂ : RelSym → Matrix (Fin n) (Fin n) ℝ)
    (ε η : ℝ)
    (hR₁ : ∀ r : RelSym, (R₁ r)ᵀ * R₁ r = 1)
    (hR₂ : ∀ r : RelSym, (R₂ r)ᵀ * R₂ r = 1)
    (h1₁ : ∀ (r : RelSym) (c : C), euclidNorm (R₁ r *ᵥ z c - z (step₁ r c)) ≤ ε)
    (h1₂ : ∀ (r : RelSym) (c : C), euclidNorm (R₂ r *ᵥ z c - z (step₂ r c)) ≤ ε)
    (w : List RelSym) (c : C) (obs : Fin n → ℝ)
    (hobs : euclidDist obs (z (applyChain step₁ w c)) ≤ η)
    (hhor : η + (w.length : ℝ) * ε <
      euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c)) / 2) :
    let pred₁ := relChain R₁ w *ᵥ z c
    let pred₂ := relChain R₂ w *ᵥ z c
    let Δ := euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c))
    euclidDist obs pred₁ < euclidDist obs pred₂ ∧
    sqDist obs pred₁ < sqDist obs pred₂ ∧
    Δ - 2 * (η + (w.length : ℝ) * ε) ≤ euclidDist obs pred₂ - euclidDist obs pred₁ := by
  have hloc₁ : PathLocalErr z R₁ step₁ ε w c :=
    Foundation.Rung0.SemanticManifoldBridge.pathLocalErr_of_global z R₁ step₁ ε h1₁ w c
  have hloc₂ : PathLocalErr z R₂ step₂ ε w c :=
    Foundation.Rung0.SemanticManifoldBridge.pathLocalErr_of_global z R₂ step₂ ε h1₂ w c
  exact multihop_question_identifies_with_approx_transport_local z step₁ step₂ R₁ R₂ ε η
    hR₁ hR₂ w c hloc₁ hloc₂ obs hobs hhor

/-- **AGENT-CHECKABLE PREDICTED-SEPARATION PROBE HORIZON:**
using the *predicted* separation `Δ_hat := euclidDist (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c)`
(which an agent can evaluate before probing without knowing `y₁, y₂`), only orthogonality and
path-local transport error for Hypothesis 1 (`hR₁`, `hloc₁`) are needed: whenever
`η + (w.length : ℝ) * ε < Δ_hat / 2` and `euclidDist obs (z (applyChain step₁ w c)) ≤ η`,
nearest-predicted-basin classification uniquely identifies Hypothesis 1 with margin at least
`Δ_hat - 2 * (η + (w.length : ℝ) * ε) > 0`. -/
theorem multihop_question_identifies_from_predicted_sep {RelSym C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ))
    (step₁ : RelSym → C → C)
    (R₁ R₂ : RelSym → Matrix (Fin n) (Fin n) ℝ)
    (ε η : ℝ)
    (hR₁ : ∀ r : RelSym, (R₁ r)ᵀ * R₁ r = 1)
    (w : List RelSym) (c : C)
    (hloc₁ : PathLocalErr z R₁ step₁ ε w c)
    (obs : Fin n → ℝ)
    (hobs : euclidDist obs (z (applyChain step₁ w c)) ≤ η)
    (hhor : η + (w.length : ℝ) * ε <
      euclidDist (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c) / 2) :
    let pred₁ := relChain R₁ w *ᵥ z c
    let pred₂ := relChain R₂ w *ᵥ z c
    let Δ_hat := euclidDist pred₁ pred₂
    euclidDist obs pred₁ < euclidDist obs pred₂ ∧
    sqDist obs pred₁ < sqDist obs pred₂ ∧
    Δ_hat - 2 * (η + (w.length : ℝ) * ε) ≤ euclidDist obs pred₂ - euclidDist obs pred₁ := by
  dsimp only
  set y₁ := z (applyChain step₁ w c)
  set pred₁ := relChain R₁ w *ᵥ z c
  set pred₂ := relChain R₂ w *ᵥ z c
  have herr₁ : euclidDist y₁ pred₁ ≤ (w.length : ℝ) * ε := by
    rw [euclidDist_comm, euclidDist_eq_euclidNorm_sub]
    exact semantic_multihop_linear_error_bound_local z R₁ step₁ ε hR₁ w c hloc₁
  have hupper : euclidDist obs pred₁ ≤ η + (w.length : ℝ) * ε := by
    have htri := euclidDist_triangle obs y₁ pred₁
    linarith
  have hlower : euclidDist pred₁ pred₂ - (η + (w.length : ℝ) * ε) ≤ euclidDist obs pred₂ := by
    have htri := euclidDist_triangle pred₁ obs pred₂
    rw [euclidDist_comm pred₁ obs] at htri
    linarith
  have hmargin : euclidDist pred₁ pred₂ - 2 * (η + (w.length : ℝ) * ε) ≤
      euclidDist obs pred₂ - euclidDist obs pred₁ := by
    linarith
  have hlt : euclidDist obs pred₁ < euclidDist obs pred₂ := by
    linarith
  have hsq : sqDist obs pred₁ < sqDist obs pred₂ := by
    rw [← euclidDist_sq, ← euclidDist_sq]
    exact sq_lt_sq' (by linarith [euclidDist_nonneg obs pred₁, euclidDist_nonneg obs pred₂]) hlt
  exact ⟨hlt, hsq, hmargin⟩

private noncomputable def rot2 (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos θ, -Real.sin θ; Real.sin θ, Real.cos θ]

private lemma rot2_zero : rot2 0 = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [rot2]

private lemma rot2_pi : rot2 Real.pi = -1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [rot2]

private lemma rot2_orth (θ : ℝ) : (rot2 θ)ᵀ * rot2 θ = 1 := by
  ext i j; fin_cases i <;> fin_cases j
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two]
    linarith [Real.cos_sq_add_sin_sq θ]
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two]; ring
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two]; ring
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two]
    linarith [Real.sin_sq_add_cos_sq θ]

private lemma rot2_mul (α β : ℝ) : rot2 α * rot2 β = rot2 (α + β) := by
  ext i j; fin_cases i <;> fin_cases j
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add]; ring
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two, Real.sin_add]
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two, Real.sin_add]
  · simp [rot2, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add]; ring

private lemma rot2_pow (θ : ℝ) (k : ℕ) : rot2 θ ^ k = rot2 ((k : ℝ) * θ) := by
  induction k with
  | zero => simp [rot2_zero]
  | succ k ih =>
    rw [pow_succ, ih, rot2_mul]
    congr 1
    push_cast
    ring

private lemma euclidNorm_fin2_axis0 (a : ℝ) : euclidNorm (![a, 0] : Fin 2 → ℝ) = |a| := by
  unfold euclidNorm
  simp [dotProduct, Fin.sum_univ_two, ← sq, Real.sqrt_sq_eq_abs]

/-- **SHARPNESS & STRICT FAILURE BEYOND THE `η + L * ε < Δ / 2` PROBE HORIZON:**
for every nonempty probe depth `L ≥ 1`, transport error `ε ≥ 0`, readout noise `η ≥ 0`, and any
overshoot `δ > 0`, there exist a 2D concept embedding `z := id` and two orthogonal hypotheses with
uniform 1-hop error `≤ ε` and true `L`-step separation `Δ = 2 * (η + L * ε)` such that:
1. At the exact horizon boundary (`obs_tie` at distance `η` from `y₁`, so `η + L * ε = Δ / 2`),
   nearest-predicted-basin classification ties identically:
   `euclidDist obs_tie pred₁ = euclidDist obs_tie pred₂`;
2. Shifting the observation by any `δ > 0` toward `pred₂` (`obs_fail` at distance `η + δ` from `y₁`,
   violating the horizon by `δ`: `(η + δ) + L * ε > Δ / 2`) causes strict misclassification:
   `euclidDist obs_fail pred₂ < euclidDist obs_fail pred₁` whenever `0 < η + L * ε`. -/
theorem multihop_question_horizon_sharp {L : ℕ} (hL : 0 < L) {ε η : ℝ} (hε : 0 ≤ ε) (hη : 0 ≤ η) :
    ∃ (z : (Fin 2 → ℝ) → (Fin 2 → ℝ))
      (step₁ step₂ : Unit → (Fin 2 → ℝ) → (Fin 2 → ℝ))
      (R₁ R₂ : Unit → Matrix (Fin 2) (Fin 2) ℝ)
      (c obs_tie : Fin 2 → ℝ),
      let w : List Unit := List.replicate L ()
      let y₁ := z (applyChain step₁ w c)
      let y₂ := z (applyChain step₂ w c)
      let pred₁ := relChain R₁ w *ᵥ z c
      let pred₂ := relChain R₂ w *ᵥ z c
      (∀ r : Unit, (R₁ r)ᵀ * R₁ r = 1) ∧
      (∀ r : Unit, (R₂ r)ᵀ * R₂ r = 1) ∧
      (∀ (r : Unit) (x : Fin 2 → ℝ), euclidNorm (R₁ r *ᵥ z x - z (step₁ r x)) ≤ ε) ∧
      (∀ (r : Unit) (x : Fin 2 → ℝ), euclidNorm (R₂ r *ᵥ z x - z (step₂ r x)) ≤ ε) ∧
      euclidDist obs_tie y₁ = η ∧
      η + (w.length : ℝ) * ε = euclidDist y₁ y₂ / 2 ∧
      euclidDist obs_tie pred₁ = euclidDist obs_tie pred₂ ∧
      (∀ δ : ℝ, 0 < δ → 0 < η + (L : ℝ) * ε →
        let obs_fail : Fin 2 → ℝ := ![-δ, 0]
        euclidDist obs_fail y₁ = η + δ ∧
        euclidDist y₁ y₂ / 2 < (η + δ) + (w.length : ℝ) * ε ∧
        euclidDist obs_fail pred₂ < euclidDist obs_fail pred₁) := by
  let θ : ℝ := Real.pi / (L : ℝ)
  let A : Matrix (Fin 2) (Fin 2) ℝ := rot2 θ
  let step₁ : Unit → (Fin 2 → ℝ) → (Fin 2 → ℝ) := fun _ x => x + ![-ε, 0]
  let step₂ : Unit → (Fin 2 → ℝ) → (Fin 2 → ℝ) := fun _ x =>
    if euclidNorm x = 0 then 0 else (1 + ε / euclidNorm x) • (A *ᵥ x)
  let c : Fin 2 → ℝ := ![η + (L : ℝ) * ε, 0]
  let obs_tie : Fin 2 → ℝ := ![0, 0]
  refine ⟨id, step₁, step₂, fun _ => 1, fun _ => A, c, obs_tie, ?_⟩
  dsimp only
  simp only [id_eq]
  have hL_ne : (L : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hL)
  have hA_orth : Aᵀ * A = 1 := rot2_orth θ
  have hAL : A ^ L = -1 := by
    change rot2 θ ^ L = -1
    rw [rot2_pow, show (L : ℝ) * θ = Real.pi by simp [θ, mul_div_cancel₀ _ hL_ne], rot2_pi]
  have hrel1 : ∀ k : ℕ, relChain (fun _ : Unit => (1 : Matrix (Fin 2) (Fin 2) ℝ))
      (List.replicate k ()) = 1 := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih => simp [List.replicate_succ, relChain, ih]
  have hrel2 : ∀ k : ℕ, relChain (fun _ : Unit => A) (List.replicate k ()) = A ^ k := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih => simp [List.replicate_succ, relChain, ih, pow_succ']
  have happ1 : ∀ k : ℕ, applyChain step₁ (List.replicate k ()) c =
      ![η + ((L : ℝ) - (k : ℝ)) * ε, 0] := by
    intro k
    induction k with
    | zero => simp [applyChain, c]
    | succ k ih =>
      simp only [List.replicate_succ, applyChain, ih, step₁]
      ext i; fin_cases i
      · simp; ring
      · simp
  have hpred1 : relChain (fun _ : Unit => (1 : Matrix (Fin 2) (Fin 2) ℝ))
      (List.replicate L ()) *ᵥ c = ![η + (L : ℝ) * ε, 0] := by
    rw [hrel1 L, Matrix.one_mulVec]
  have hpred2 : relChain (fun _ : Unit => A) (List.replicate L ()) *ᵥ c =
      ![-(η + (L : ℝ) * ε), 0] := by
    rw [hrel2 L, hAL, Matrix.neg_mulVec, Matrix.one_mulVec]
    ext i; fin_cases i <;> simp [c]
  have hy1 : applyChain step₁ (List.replicate L ()) c = ![η, 0] := by
    rw [happ1 L]
    ext i; fin_cases i <;> simp
  have hy2 : applyChain step₂ (List.replicate L ()) c = ![-(η + 2 * (L : ℝ) * ε), 0] := by
    by_cases hbase0 : η + (L : ℝ) * ε = 0
    · have hη0 : η = 0 := by nlinarith [mul_nonneg (Nat.cast_nonneg L) hε]
      have hLε0 : (L : ℝ) * ε = 0 := by linarith
      have hε0 : ε = 0 := (mul_eq_zero.mp hLε0).resolve_left hL_ne
      have hc0 : c = 0 := by ext i; fin_cases i <;> simp [c, hη0, hε0]
      have happ2_zero : ∀ k : ℕ, applyChain step₂ (List.replicate k ()) 0 = 0 := by
        intro k
        induction k with
        | zero => rfl
        | succ k ih =>
          rw [List.replicate_succ, applyChain, ih]
          simp [step₂, euclidNorm_zero]
      rw [hc0, happ2_zero L]
      ext i; fin_cases i <;> simp [hη0, hε0]
    · have hbase_pos : 0 < η + (L : ℝ) * ε :=
        lt_of_le_of_ne (add_nonneg hη (mul_nonneg (Nat.cast_nonneg L) hε)) (Ne.symm hbase0)
      have happ2_pos : ∀ k : ℕ, applyChain step₂ (List.replicate k ()) c =
          A ^ k *ᵥ ![η + ((L : ℝ) + (k : ℝ)) * ε, 0] := by
        intro k
        induction k with
        | zero => simp [applyChain, c]
        | succ k ih =>
          simp only [List.replicate_succ, applyChain, ih, step₂]
          have hr_pos : 0 < η + ((L : ℝ) + (k : ℝ)) * ε := by
            have hkε : 0 ≤ (k : ℝ) * ε := mul_nonneg (Nat.cast_nonneg k) hε
            linarith
          have hnorm : euclidNorm (A ^ k *ᵥ ![η + ((L : ℝ) + (k : ℝ)) * ε, 0]) =
              η + ((L : ℝ) + (k : ℝ)) * ε := by
            have hAk : (A ^ k)ᵀ * A ^ k = 1 :=
              Foundation.Rung0.SemanticManifoldBridge.orth_pow hA_orth k
            rw [orth_preserves_euclidNorm hAk, euclidNorm_fin2_axis0, abs_of_pos hr_pos]
          have hne0 : euclidNorm (A ^ k *ᵥ ![η + ((L : ℝ) + (k : ℝ)) * ε, 0]) ≠ 0 := by
            rw [hnorm]; exact ne_of_gt hr_pos
          rw [if_neg hne0, hnorm, Matrix.mulVec_mulVec, ← pow_succ', ← Matrix.mulVec_smul]
          congr 1
          have hfrac : (1 + ε / (η + ((L : ℝ) + (k : ℝ)) * ε)) *
              (η + ((L : ℝ) + (k : ℝ)) * ε) =
              η + ((L : ℝ) + ((k + 1 : ℕ) : ℝ)) * ε := by
            have hne_r : η + ((L : ℝ) + (k : ℝ)) * ε ≠ 0 := ne_of_gt hr_pos
            calc (1 + ε / (η + ((L : ℝ) + (k : ℝ)) * ε)) * (η + ((L : ℝ) + (k : ℝ)) * ε)
                = (η + ((L : ℝ) + (k : ℝ)) * ε) +
                    ε / (η + ((L : ℝ) + (k : ℝ)) * ε) * (η + ((L : ℝ) + (k : ℝ)) * ε) := by ring
              _ = (η + ((L : ℝ) + (k : ℝ)) * ε) + ε := by rw [div_mul_cancel₀ _ hne_r]
              _ = η + ((L : ℝ) + ((k + 1 : ℕ) : ℝ)) * ε := by push_cast; ring
          ext i; fin_cases i
          · simpa using hfrac
          · simp
      rw [happ2_pos L, hAL, Matrix.neg_mulVec, Matrix.one_mulVec]
      ext i; fin_cases i
      · simp only [Pi.neg_apply, Fin.zero_eta, Matrix.cons_val_zero]
        ring
      · simp
  have hΔ : euclidDist (applyChain step₁ (List.replicate L ()) c)
      (applyChain step₂ (List.replicate L ()) c) = 2 * (η + (L : ℝ) * ε) := by
    rw [hy1, hy2, euclidDist_eq_euclidNorm_sub]
    have hsub : (![η, 0] : Fin 2 → ℝ) - ![-(η + 2 * (L : ℝ) * ε), 0] =
        ![2 * (η + (L : ℝ) * ε), 0] := by
      ext i; fin_cases i
      · simp; ring
      · simp
    rw [hsub, euclidNorm_fin2_axis0,
      abs_of_nonneg (by nlinarith [mul_nonneg (Nat.cast_nonneg L) hε])]
  refine ⟨fun _ => by simp, fun _ => hA_orth, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro r x
    cases r
    have hsub : (1 : Matrix (Fin 2) (Fin 2) ℝ) *ᵥ x - step₁ () x = ![ε, 0] := by
      rw [Matrix.one_mulVec]
      ext i; fin_cases i
      · simp only [step₁, Pi.sub_apply, Pi.add_apply, Fin.zero_eta, Matrix.cons_val_zero]
        ring
      · simp only [step₁, Pi.sub_apply, Pi.add_apply, Fin.mk_one, Matrix.cons_val_one,
          Matrix.cons_val_zero]
        ring
    rw [hsub, euclidNorm_fin2_axis0, abs_of_nonneg hε]
  · intro r x
    cases r
    by_cases hx0 : euclidNorm x = 0
    · have hx : x = 0 := by
        by_contra hne
        exact (ne_of_gt (euclidNorm_pos_of_ne_zero hne)) hx0
      rw [hx]
      simp [step₂, euclidNorm_zero, hε]
    · have hsub : A *ᵥ x - step₂ () x = -(ε / euclidNorm x) • (A *ᵥ x) := by
        simp only [step₂, if_neg hx0]
        ext i
        simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
        ring
      rw [hsub, euclidNorm_smul,
        orth_preserves_euclidNorm hA_orth x, abs_neg,
        abs_of_nonneg (div_nonneg hε (euclidNorm_nonneg x)), div_mul_cancel₀ _ hx0]
  · rw [hy1, euclidDist_eq_euclidNorm_sub]
    have hsub : obs_tie - ![η, 0] = ![-η, 0] := by ext i; fin_cases i <;> simp [obs_tie]
    rw [hsub, euclidNorm_fin2_axis0, abs_neg, abs_of_nonneg hη]
  · rw [List.length_replicate, hΔ]
    ring
  · rw [hpred1, hpred2, euclidDist_eq_euclidNorm_sub, euclidDist_eq_euclidNorm_sub]
    have h1 : obs_tie - ![η + (L : ℝ) * ε, 0] = ![-(η + (L : ℝ) * ε), 0] := by
      ext i; fin_cases i <;> simp [obs_tie]
    have h2 : obs_tie - ![-(η + (L : ℝ) * ε), 0] = ![η + (L : ℝ) * ε, 0] := by
      ext i; fin_cases i <;> simp [obs_tie]
    rw [h1, h2, euclidNorm_fin2_axis0, euclidNorm_fin2_axis0, abs_neg]
  · intro δ hδ hRpos
    rw [hΔ, hy1, List.length_replicate, hpred1, hpred2]
    have hd_y1 : euclidDist (![-δ, 0] : Fin 2 → ℝ) ![η, 0] = η + δ := by
      rw [euclidDist_eq_euclidNorm_sub]
      have hsub : (![-δ, 0] : Fin 2 → ℝ) - ![η, 0] = ![-(η + δ), 0] := by
        ext i; fin_cases i
        · simp; ring
        · simp
      rw [hsub, euclidNorm_fin2_axis0, abs_neg, abs_of_nonneg (by linarith)]
    have hd_p1 : euclidDist (![-δ, 0] : Fin 2 → ℝ) ![η + (L : ℝ) * ε, 0] =
        (η + (L : ℝ) * ε) + δ := by
      rw [euclidDist_eq_euclidNorm_sub]
      have hsub : (![-δ, 0] : Fin 2 → ℝ) - ![η + (L : ℝ) * ε, 0] =
          ![-((η + (L : ℝ) * ε) + δ), 0] := by
        ext i; fin_cases i
        · simp; ring
        · simp
      rw [hsub, euclidNorm_fin2_axis0, abs_neg, abs_of_nonneg (by linarith)]
    have hd_p2 : euclidDist (![-δ, 0] : Fin 2 → ℝ) ![-(η + (L : ℝ) * ε), 0] =
        |(η + (L : ℝ) * ε) - δ| := by
      rw [euclidDist_eq_euclidNorm_sub]
      have hsub : (![-δ, 0] : Fin 2 → ℝ) - ![-(η + (L : ℝ) * ε), 0] =
          ![(η + (L : ℝ) * ε) - δ, 0] := by
        ext i; fin_cases i
        · simp; ring
        · simp
      rw [hsub, euclidNorm_fin2_axis0]
    have hlt_abs : |(η + (L : ℝ) * ε) - δ| < (η + (L : ℝ) * ε) + δ := by
      rw [abs_lt]
      constructor <;> linarith
    refine ⟨hd_y1, by linarith, by rw [hd_p1, hd_p2]; exact hlt_abs⟩

/-! ## Part 3: Horizon-Derived Post-Probe Identification & Curiosity Gain -/

/-- Alias of `ActiveQuestioningAgency.waitUtility` for zero-immediate-reward exploratory probing
at metabolic cost `c_probe`. (Not registered as a separate node.) -/
abbrev curiosityUtility (p1 R pen c_probe : ℝ) : ℝ :=
  waitUtility p1 R pen c_probe

/-- Alias corollary of `ActiveQuestioningAgency.wait_beats_act_iff`. -/
theorem curiosity_probe_optimal_iff (p0 p1 R pen c_probe : ℝ) :
    curiosityUtility p1 R pen c_probe > actUtility p0 R pen ↔
      (p1 - p0) * (R + pen) > c_probe :=
  wait_beats_act_iff p0 p1 R pen c_probe

/-- Decisive (`p1 = 1`) specialization of `curiosity_probe_optimal_iff`. -/
theorem decisive_curiosity_probe_optimal_iff (p0 R pen c_probe : ℝ) :
    curiosityUtility 1 R pen c_probe > actUtility p0 R pen ↔
      (1 - p0) * (R + pen) > c_probe :=
  curiosity_probe_optimal_iff p0 1 R pen c_probe

/-- Alias corollary of `ActiveQuestioningAgency.high_penalty_favors_waiting`. -/
theorem high_hazard_makes_curiosity_optimal {p0 p1 R c_probe : ℝ} (hgain : p0 < p1) :
    ∃ pen₀ : ℝ, 0 ≤ pen₀ ∧ ∀ pen > pen₀, curiosityUtility p1 R pen c_probe > actUtility p0 R pen :=
  high_penalty_favors_waiting hgain

/-- Nearest-predicted-basin binary hypothesis classifier: returns `true` (Hypothesis 1) iff
`obs` is strictly closer to `pred₁` than to `pred₂`, and `false` (Hypothesis 2) otherwise. -/
noncomputable def classifyHyp {n : ℕ} (pred₁ pred₂ obs : Fin n → ℝ) : Bool := by
  classical
  exact if euclidDist obs pred₁ < euclidDist obs pred₂ then true else false

/-- Exact post-probe identification success probability of `classifyHyp pred₁ pred₂` under a finite
weighted observation law `(μ, h, obs)` (`h k = true` for Hypothesis 1, `false` for Hypothesis 2). -/
noncomputable def probeSuccessProb {K n : ℕ}
    (μ : Fin K → ℝ) (h : Fin K → Bool) (obs : Fin K → (Fin n → ℝ))
    (pred₁ pred₂ : Fin n → ℝ) : ℝ :=
  ∑ k : Fin K, if classifyHyp pred₁ pred₂ (obs k) = h k then μ k else 0

/-- **TWO-SIDED PROBE HORIZON DERIVES EXACT UNIT POST-PROBE SUCCESS PROBABILITY:**
if probe `w` lies strictly inside the two-sided noisy-embedding horizon
`η + (w.length : ℝ) * ε < Δ / 2` and every positively weighted observation lies in the `η`-ball of
the true hypothesis's outcome, then `probeSuccessProb μ h obs pred₁ pred₂ = 1` identically. -/
theorem multihop_horizon_forces_unit_probe_success {RelSym C : Type*} {K n : ℕ}
    (z : C → (Fin n → ℝ))
    (step₁ step₂ : RelSym → C → C)
    (R₁ R₂ : RelSym → Matrix (Fin n) (Fin n) ℝ)
    (ε η : ℝ)
    (hR₁ : ∀ r : RelSym, (R₁ r)ᵀ * R₁ r = 1)
    (hR₂ : ∀ r : RelSym, (R₂ r)ᵀ * R₂ r = 1)
    (w : List RelSym) (c : C)
    (hloc₁ : PathLocalErr z R₁ step₁ ε w c)
    (hloc₂ : PathLocalErr z R₂ step₂ ε w c)
    (hhor : η + (w.length : ℝ) * ε <
      euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c)) / 2)
    (μ : Fin K → ℝ) (hμ_nn : ∀ k : Fin K, 0 ≤ μ k) (hμ_sum : ∑ k : Fin K, μ k = 1)
    (h : Fin K → Bool) (obs : Fin K → (Fin n → ℝ))
    (hsupp : ∀ k : Fin K, 0 < μ k →
      euclidDist (obs k)
        (if h k then z (applyChain step₁ w c) else z (applyChain step₂ w c)) ≤ η) :
    probeSuccessProb μ h obs (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c) = 1 := by
  obtain ⟨hH1, hH2⟩ := multihop_question_two_sided_identifies_local z step₁ step₂ R₁ R₂ ε η
    hR₁ hR₂ w c hloc₁ hloc₂ hhor
  unfold probeSuccessProb
  have hterm : ∀ k : Fin K,
      (if classifyHyp (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c) (obs k) = h k then μ k else 0) =
        μ k := by
    intro k
    rcases eq_or_lt_of_le (hμ_nn k) with h0 | hpos
    · rw [← h0]; simp
    · have hk := hsupp k hpos
      cases hbk : h k
      · rw [hbk] at hk
        simp only [Bool.false_eq_true, ↓reduceIte] at hk
        have hlt := (hH2 (obs k) hk).1
        have hcls : classifyHyp (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c) (obs k) = false := by
          unfold classifyHyp
          rw [if_neg (not_lt.mpr (le_of_lt hlt))]
        simp [hcls]
      · rw [hbk] at hk
        simp only [↓reduceIte] at hk
        have hlt := (hH1 (obs k) hk).1
        have hcls : classifyHyp (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c) (obs k) = true := by
          unfold classifyHyp
          rw [if_pos hlt]
        simp [hcls]
  rw [Finset.sum_congr rfl fun k _ => hterm k, hμ_sum]

/-- **HORIZON-DERIVED CURIOSITY OPTIMALITY BRIDGE (PER-STEP PROBE COST):**
for a fixed probe `w`, using the *derived* post-probe success probability
`p_post := probeSuccessProb μ h obs (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c)`:
1. The geometric two-sided horizon `η + (w.length : ℝ) * ε < Δ / 2` forces `p_post = 1`;
2. Combined with the metabolic budget `(w.length : ℝ) * c_step < (1 - p0) * (R + pen)`, these two
   sufficient conditions yield
   `waitUtility p_post R pen ((w.length : ℝ) * c_step) > actUtility p0 R pen`. -/
theorem multihop_probe_horizon_drives_curiosity_gain {RelSym C : Type*} {K n : ℕ}
    (z : C → (Fin n → ℝ))
    (step₁ step₂ : RelSym → C → C)
    (R₁ R₂ : RelSym → Matrix (Fin n) (Fin n) ℝ)
    (ε η p0 R pen c_step : ℝ)
    (hR₁ : ∀ r : RelSym, (R₁ r)ᵀ * R₁ r = 1)
    (hR₂ : ∀ r : RelSym, (R₂ r)ᵀ * R₂ r = 1)
    (w : List RelSym) (c : C)
    (hloc₁ : PathLocalErr z R₁ step₁ ε w c)
    (hloc₂ : PathLocalErr z R₂ step₂ ε w c)
    (hhor : η + (w.length : ℝ) * ε <
      euclidDist (z (applyChain step₁ w c)) (z (applyChain step₂ w c)) / 2)
    (μ : Fin K → ℝ) (hμ_nn : ∀ k : Fin K, 0 ≤ μ k) (hμ_sum : ∑ k : Fin K, μ k = 1)
    (h : Fin K → Bool) (obs : Fin K → (Fin n → ℝ))
    (hsupp : ∀ k : Fin K, 0 < μ k →
      euclidDist (obs k)
        (if h k then z (applyChain step₁ w c) else z (applyChain step₂ w c)) ≤ η)
    (hbudget : (w.length : ℝ) * c_step < (1 - p0) * (R + pen)) :
    let p_post := probeSuccessProb μ h obs (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c)
    p_post = 1 ∧
    waitUtility p_post R pen ((w.length : ℝ) * c_step) > actUtility p0 R pen := by
  dsimp only
  have hp1 : probeSuccessProb μ h obs (relChain R₁ w *ᵥ z c) (relChain R₂ w *ᵥ z c) = 1 :=
    multihop_horizon_forces_unit_probe_success z step₁ step₂ R₁ R₂ ε η hR₁ hR₂ w c hloc₁ hloc₂
      hhor μ hμ_nn hμ_sum h obs hsupp
  refine ⟨hp1, ?_⟩
  rw [hp1]
  exact (wait_beats_act_iff p0 1 R pen ((w.length : ℝ) * c_step)).mpr hbudget

/-! ## Registered Rung-0 nodes -/

def node_quotient_zero_polarity_questionDiv : NodeMeta :=
  { decl := ``quotient_zero_polarity_questionDiv, rung := 0, kind := .proven, root := .mathematics,
    title := "QUOTIENT POLARITY QUESTIONING OBSTRUCTION: under any matrix representation φ killing z (φ z = 1), questionDiv between φ a *ᵥ x and φ (z * a) *ᵥ x is identically 0 for all actions and states",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_binaryTetrahedral_so3_zero_polarity_questionDiv : NodeMeta :=
  { decl := ``binaryTetrahedral_so3_zero_polarity_questionDiv, rung := 0, kind := .proven,
    root := .mathematics,
    title := "2T → SO(3) ZERO POLARITY QUESTION DIVERGENCE: every homomorphism φ : BinaryTetrahedral →* SO(3) has identically zero polarity questionDiv across all actions and states",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv : NodeMeta :=
  { decl := ``extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv, rung := 0, kind := .proven,
    root := .mathematics,
    title := "2^{1+4}_- DIMENSION-<8 ZERO POLARITY QUESTION DIVERGENCE: for every n < 8, every σ : Extraspecial32Minus →* Mₙ(ℝ) has identically zero polarity questionDiv",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_spinor_maximal_polarity_questionDiv : NodeMeta :=
  { decl := ``spinor_maximal_polarity_questionDiv, rung := 0, kind := .proven, root := .mathematics,
    title := "SPINOR MAXIMAL POLARITY QUESTIONING LAW: when ρ z = -1 and ρ a is orthogonal, polarity questionDiv attains the exact sphere maximum 4 ‖x‖²",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_binaryTetrahedral_spinor_maximal_polarity_questionDiv : NodeMeta :=
  { decl := ``binaryTetrahedral_spinor_maximal_polarity_questionDiv, rung := 0, kind := .proven,
    root := .mathematics,
    title := "2T 4D SPINOR MAXIMAL POLARITY QUESTION DIVERGENCE: under binaryTetrahedralLeftOrth, polarity questionDiv equals 4 ‖x‖² for every action and state",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_extraspecial32Minus_so8_maximal_polarity_questionDiv : NodeMeta :=
  { decl := ``extraspecial32Minus_so8_maximal_polarity_questionDiv, rung := 0, kind := .proven,
    root := .mathematics,
    title := "2^{1+4}_- SO(8) SPINOR MAXIMAL POLARITY QUESTION DIVERGENCE: under rhoMinusSO8Mat, polarity questionDiv equals 4 ‖x‖² for every action and state",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_multihop_question_two_sided_identifies_local : NodeMeta :=
  { decl := ``multihop_question_two_sided_identifies_local, rung := 0, kind := .proven,
    root := .mathematics,
    title := "TWO-SIDED MULTI-STEP NOISY-EMBEDDING PROBE HORIZON: when readout noise η and visited 1-hop orthogonal transport error ε satisfy η + w.length * ε < Δ / 2, nearest-predicted-basin classification uniquely identifies BOTH H1 and H2 with margin ≥ Δ - 2(η + w.length * ε)",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_multihop_question_identifies_from_predicted_sep : NodeMeta :=
  { decl := ``multihop_question_identifies_from_predicted_sep, rung := 0, kind := .proven,
    root := .mathematics,
    title := "AGENT-CHECKABLE PREDICTED-SEPARATION HORIZON: using predicted separation Δ_hat = euclidDist pred₁ pred₂ and H1 orthogonal transport error ≤ ε alone, η + w.length * ε < Δ_hat / 2 certifies zero-error H1 identification",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_multihop_question_horizon_sharp : NodeMeta :=
  { decl := ``multihop_question_horizon_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "SHARPNESS & STRICT FAILURE BEYOND PROBE HORIZON: for every L ≥ 1, ε ≥ 0, η ≥ 0, a 2D orthogonal witness ties exactly at η + L * ε = Δ / 2 and strictly misclassifies for every observation-noise overshoot δ > 0 when η + L * ε > 0",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_multihop_horizon_forces_unit_probe_success : NodeMeta :=
  { decl := ``multihop_horizon_forces_unit_probe_success, rung := 0, kind := .proven,
    root := .mathematics,
    title := "HORIZON DERIVES UNIT POST-PROBE SUCCESS: under η + w.length * ε < Δ / 2 and η-ball observation support, nearest-basin classification achieves exact post-probe success probability probeSuccessProb = 1",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

def node_multihop_probe_horizon_drives_curiosity_gain : NodeMeta :=
  { decl := ``multihop_probe_horizon_drives_curiosity_gain, rung := 0, kind := .proven,
    root := .mathematics,
    title := "HORIZON-DERIVED CURIOSITY OPTIMALITY BRIDGE: when probe w satisfies η + w.length * ε < Δ / 2 and w.length * c_step < (1 - p0)(R + pen), derived p_post = 1 and waitUtility p_post R pen (w.length * c_step) > actUtility p0 R pen",
    paper := "ActiveQuestioningHorizon.lean; Wave 8 Active Questioning Bridge" }

end Foundation.Rung0.ActiveQuestioningHorizon
