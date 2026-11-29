/-
Rung 0 (substrate) — GEOMETRIC ACTIVE QUESTIONING (POINTWISE DIVERGENCE LAW),
ACT-VS-WAIT PHASE BOUNDARY (`AGENCY-1`), AND INSTANT PROJECTIVE SUCCESSOR REVALUATION (`d411` `TC5`)
(first Lean 4 formalization for `LM-AGENCY-VIABILITY`).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib):
1. GEOMETRIC ACTIVE QUESTIONING (POINTWISE DIVERGENCE LAW):
   * `sqDist`, `euclidDist`, and `questionDiv f₁ f₂ a x := ∑ i, (f₁ a x i - f₂ a x i) ^ 2`:
     pointwise squared Euclidean post-action divergence between two competing world-hypotheses
     `f₁, f₂`.
   * `questionDiv_pos_iff_ne`: `0 < questionDiv f₁ f₂ a x ↔ f₁ a x ≠ f₂ a x`.
   * `uninformative_probe_zero_div`: whenever `f₁ a x = f₂ a x`, `questionDiv f₁ f₂ a x = 0`.
   * `euclidDist_triangle`: exact Euclidean triangle inequality on `Fin n → ℝ`.
   * `four_mul_sqDist_lt_iff`: exact equivalence
     `4 * sqDist obs (f₁ a x) < questionDiv f₁ f₂ a x ↔ euclidDist obs (f₁ a x) < (1 / 2) * euclidDist (f₁ a x) (f₂ a x)`.
   * `single_question_identifies_under_noise` & `single_question_identifies_under_noise_sq`:
     if an observed post-action state `obs` satisfies
     `euclidDist obs (f₁ a x) < (1 / 2) * euclidDist (f₁ a x) (f₂ a x)` (equivalently
     `4 * sqDist obs (f₁ a x) < questionDiv f₁ f₂ a x`), then
     `euclidDist obs (f₁ a x) < euclidDist obs (f₂ a x)` and
     `sqDist obs (f₁ a x) < sqDist obs (f₂ a x)` — certifying error-free single-question
     nearest-hypothesis identification under that noise bound.
   * `half_radius_sharp_at_midpoint`: tightness witness proving the `1/2` factor is sharp
     (at the midpoint `obs = (1/2) • (f₁ a x + f₂ a x)`, both distances equal exactly
     `(1 / 2) * euclidDist (f₁ a x) (f₂ a x)`).
   * `exists_max_divergence_action` & `max_divergence_maximizes_margin`: among any finite nonempty
     action set `A`, choosing `aStar` maximizing `questionDiv f₁ f₂ · x` simultaneously maximizes
     the certified single-question noise-identification radius `(1 / 2) * euclidDist`.
2. EXACT ACT-VS-WAIT PHASE BOUNDARY (`AGENCY-1`):
   * `actUtility p R L := p * R - (1 - p) * L` and
     `waitUtility pAfter R L cost := actUtility pAfter R L - cost`.
   * `wait_beats_act_iff` & `wait_eq_act_iff`: exact phase boundary
     `waitUtility pAfter R L cost > actUtility p0 R L ↔ (pAfter - p0) * (R + L) > cost`.
   * `saturated_confidence_acts_immediately`: when `0 ≤ R + L`, `pAfter ≤ 1`, and the maximum
     possible gain `(1 - p0) * (R + L)` satisfies `(1 - p0) * (R + L) ≤ cost`, acting immediately
     achieves utility `≥` waiting (and strictly `>` whenever `(1 - p0) * (R + L) < cost`).
   * `high_penalty_favors_waiting_iff` & `high_penalty_favors_waiting`: whenever `p0 < pAfter`,
     waiting strictly beats acting iff `L > cost / (pAfter - p0) - R`, yielding an explicit
     nonnegative hazard threshold `L₀ ≥ 0` above which waiting strictly beats acting immediately.
3. INSTANT PROJECTIVE SUCCESSOR REVALUATION (`d411` v4 `TC5` LAW):
   * `srValue M r := M *ᵥ r` for a real successor matrix `M : Matrix (Fin k) (Fin m) ℝ` and
     terminal reward vector `r : Fin m → ℝ`.
   * `srValue_neg_reward` & `srValue_linear`: linearity and exact sign inversion
     `srValue M (-r) = -srValue M r` without modifying `M`.
   * `TwoHopCache` & `mfHop2Update`: explicit two-hop model-free cache storing separate Hop-1
     and Hop-2 value tables where reward-only revaluation writes only Hop-2 terminal entries
     (`mfHop2Update_preserves_hop1`).
   * `sr_reverses_preference_on_reward_flip`: for a `TwoHopCache` initialized to match pre-flip
     Hop-1 values (`cache.hop1 = srValue M r`) with `srValue M r a₁ > srValue M r a₂`, flipping
     terminal rewards `r ↦ -r` immediately reverses the projected successor preference
     (`srValue M (-r) a₂ > srValue M (-r) a₁`), whereas Hop-2-only update `mfHop2Update cache (-r)`
     preserves the stale pre-flip Hop-1 preference (`hop1 a₁ > hop1 a₂`).
   * `srValue_flipAt`, `sr_revaluation_from_single_outcome_flip_iff`, and
     `sr_revaluation_from_single_outcome_flip`: exact shift identity and necessary-and-sufficient
     selective-devaluation preference-reversal threshold when only a single terminal outcome
     `kStar` flips sign (`r kStar ↦ -r kStar`) while all other outcomes keep arbitrary rewards,
     plus the concentrated single-outcome specialization (`∀ j ≠ kStar, r j = 0`).

SCOPE (honest; do not round up):
- Pure Euclidean geometry, real decision algebra, and linear matrix-vector projection over `ℝ`.
- Part 1 formalizes pointwise Euclidean separation between two fixed post-action prediction maps
  `f₁, f₂`; no dynamical basin/attractor structure or multi-step POMDP belief update is modeled.
- Part 2 treats `pAfter` as a reduced-form post-deliberation success probability (representing the
  net improvement from deliberation and resulting action selection, rather than Bayesian posterior
  re-evaluation of a single fixed action without an option to switch or abstain). The condition in
  `saturated_confidence_acts_immediately` is the gain-versus-cost inequality
  `(1 - p0) * (R + L) ≤ cost`.
- Part 3 formalizes exact linear successor projection `M *ᵥ r` for arbitrary real matrices `M` and
  a minimal Hop-2-only cache update model `mfHop2Update`; it does not formalize empirical `d411`
  training dynamics or stochastic TD convergence.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ActiveQuestioningAgency

open Foundation.Meta
open scoped Matrix BigOperators

/-! ## Part 1: Geometric Active Questioning (Pointwise Divergence Law) -/

/-- Squared Euclidean distance `∑ i, (u i - v i) ^ 2` on `Fin n → ℝ`. -/
def sqDist {n : ℕ} (u v : Fin n → ℝ) : ℝ :=
  ∑ i : Fin n, (u i - v i) ^ 2

/-- Euclidean (`ℓ²`) distance `√(∑ i, (u i - v i) ^ 2)` on `Fin n → ℝ`. -/
noncomputable def euclidDist {n : ℕ} (u v : Fin n → ℝ) : ℝ :=
  Real.sqrt (sqDist u v)

/-- Pointwise squared Euclidean divergence of probe action `a` from state `x` between competing
world-hypotheses `f₁, f₂ : A → X → (Fin n → ℝ)`. -/
def questionDiv {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) : ℝ :=
  sqDist (f₁ a x) (f₂ a x)

lemma sqDist_nonneg {n : ℕ} (u v : Fin n → ℝ) : 0 ≤ sqDist u v :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

lemma sqDist_comm {n : ℕ} (u v : Fin n → ℝ) : sqDist u v = sqDist v u := by
  unfold sqDist
  refine Finset.sum_congr rfl fun i _ => by ring

lemma euclidDist_nonneg {n : ℕ} (u v : Fin n → ℝ) : 0 ≤ euclidDist u v :=
  Real.sqrt_nonneg _

lemma euclidDist_comm {n : ℕ} (u v : Fin n → ℝ) : euclidDist u v = euclidDist v u := by
  simp [euclidDist, sqDist_comm]

lemma euclidDist_sq {n : ℕ} (u v : Fin n → ℝ) : euclidDist u v ^ 2 = sqDist u v :=
  Real.sq_sqrt (sqDist_nonneg u v)

lemma sqDist_eq_zero_iff {n : ℕ} (u v : Fin n → ℝ) : sqDist u v = 0 ↔ u = v := by
  constructor
  · intro h
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (u i - v i))).mp h
    ext i
    have hi : u i - v i = 0 := sq_eq_zero_iff.mp (hall i (Finset.mem_univ i))
    exact sub_eq_zero.mp hi
  · intro h
    subst h
    simp [sqDist]

/-- Nonnegativity of the question divergence. -/
theorem questionDiv_nonneg {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) :
    0 ≤ questionDiv f₁ f₂ a x :=
  sqDist_nonneg _ _

/-- Strict positivity characterization of question divergence: a probe action `a` at state `x` has
strictly positive divergence iff the two world-hypotheses predict distinct post-action states
(`f₁ a x ≠ f₂ a x`). -/
theorem questionDiv_pos_iff_ne {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) :
    0 < questionDiv f₁ f₂ a x ↔ f₁ a x ≠ f₂ a x := by
  unfold questionDiv
  constructor
  · intro hpos heq
    rw [heq, (sqDist_eq_zero_iff _ _).mpr rfl] at hpos
    exact lt_irrefl 0 hpos
  · intro hne
    have hnn := sqDist_nonneg (f₁ a x) (f₂ a x)
    have h0 : sqDist (f₁ a x) (f₂ a x) ≠ 0 := fun h => hne ((sqDist_eq_zero_iff _ _).mp h)
    exact lt_of_le_of_ne hnn (Ne.symm h0)

/-- An uninformative probe (`f₁ a x = f₂ a x`) has identically zero question divergence. -/
theorem uninformative_probe_zero_div {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) (h : f₁ a x = f₂ a x) :
    questionDiv f₁ f₂ a x = 0 := by
  unfold questionDiv
  exact (sqDist_eq_zero_iff _ _).mpr h

/-- Exact Euclidean (`ℓ²`) triangle inequality on `Fin n → ℝ`. -/
theorem euclidDist_triangle {n : ℕ} (u v w : Fin n → ℝ) :
    euclidDist u w ≤ euclidDist u v + euclidDist v w := by
  have hcs : (∑ i : Fin n, (u i - v i) * (v i - w i)) ^ 2 ≤
      sqDist u v * sqDist v w := by
    simpa [sqDist] using Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin n))
      (fun i => u i - v i) (fun i => v i - w i)
  have hprod_nn : 0 ≤ euclidDist u v * euclidDist v w :=
    mul_nonneg (euclidDist_nonneg u v) (euclidDist_nonneg v w)
  have hcross : ∑ i : Fin n, (u i - v i) * (v i - w i) ≤ euclidDist u v * euclidDist v w := by
    have hsq : (∑ i : Fin n, (u i - v i) * (v i - w i)) ^ 2 ≤
        (euclidDist u v * euclidDist v w) ^ 2 := by
      rw [mul_pow, euclidDist_sq, euclidDist_sq]
      exact hcs
    exact le_of_sq_le_sq hsq hprod_nn
  have hexpand : sqDist u w =
      sqDist u v + 2 * (∑ i : Fin n, (u i - v i) * (v i - w i)) + sqDist v w := by
    unfold sqDist
    have h1 : ∑ i : Fin n, (u i - w i) ^ 2 =
        ∑ i : Fin n, ((u i - v i) ^ 2 + 2 * ((u i - v i) * (v i - w i)) + (v i - w i) ^ 2) := by
      refine Finset.sum_congr rfl fun i _ => by ring
    rw [h1, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  have hsq_le : euclidDist u w ^ 2 ≤ (euclidDist u v + euclidDist v w) ^ 2 := by
    rw [euclidDist_sq, add_sq, euclidDist_sq, euclidDist_sq]
    linarith
  exact le_of_sq_le_sq hsq_le (add_nonneg (euclidDist_nonneg u v) (euclidDist_nonneg v w))

/-- Exact equivalence between the squared-divergence noise condition
`4 * sqDist obs (f₁ a x) < questionDiv f₁ f₂ a x` and the Euclidean half-separation radius
condition `euclidDist obs (f₁ a x) < (1 / 2) * euclidDist (f₁ a x) (f₂ a x)`. -/
theorem four_mul_sqDist_lt_iff {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) (obs : Fin n → ℝ) :
    4 * sqDist obs (f₁ a x) < questionDiv f₁ f₂ a x ↔
      euclidDist obs (f₁ a x) < (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x) := by
  have hnn1 := euclidDist_nonneg obs (f₁ a x)
  have hnn2 := euclidDist_nonneg (f₁ a x) (f₂ a x)
  constructor
  · intro hnoise
    have hsq : (2 * euclidDist obs (f₁ a x)) ^ 2 < euclidDist (f₁ a x) (f₂ a x) ^ 2 := by
      rw [mul_pow, euclidDist_sq, euclidDist_sq]
      unfold questionDiv at hnoise
      linarith
    have h1 : 2 * euclidDist obs (f₁ a x) < euclidDist (f₁ a x) (f₂ a x) := by
      nlinarith
    linarith
  · intro hlt
    have h1 : 2 * euclidDist obs (f₁ a x) < euclidDist (f₁ a x) (f₂ a x) := by linarith
    have hsq : (2 * euclidDist obs (f₁ a x)) ^ 2 < euclidDist (f₁ a x) (f₂ a x) ^ 2 := by
      nlinarith
    rw [mul_pow, euclidDist_sq, euclidDist_sq] at hsq
    unfold questionDiv
    linarith

/-- Single-question identification under noise (Euclidean radius form): if an observed post-action
state `obs` satisfies `euclidDist obs (f₁ a x) < (1 / 2) * euclidDist (f₁ a x) (f₂ a x)`, then
`obs` is strictly closer to `f₁ a x` than to `f₂ a x` in both `euclidDist` and `sqDist`. -/
theorem single_question_identifies_under_noise {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) (obs : Fin n → ℝ)
    (hnoise : euclidDist obs (f₁ a x) < (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x)) :
    euclidDist obs (f₁ a x) < euclidDist obs (f₂ a x) ∧
    sqDist obs (f₁ a x) < sqDist obs (f₂ a x) := by
  have htri : euclidDist (f₁ a x) (f₂ a x) ≤ euclidDist (f₁ a x) obs + euclidDist obs (f₂ a x) :=
    euclidDist_triangle (f₁ a x) obs (f₂ a x)
  rw [euclidDist_comm (f₁ a x) obs] at htri
  have hlt : euclidDist obs (f₁ a x) < euclidDist obs (f₂ a x) := by linarith
  have hsq : sqDist obs (f₁ a x) < sqDist obs (f₂ a x) := by
    rw [← euclidDist_sq, ← euclidDist_sq]
    exact sq_lt_sq' (by linarith [euclidDist_nonneg obs (f₁ a x), euclidDist_nonneg obs (f₂ a x)]) hlt
  exact ⟨hlt, hsq⟩

/-- Single-question identification under noise (squared-divergence form): if
`4 * sqDist obs (f₁ a x) < questionDiv f₁ f₂ a x`, then
`sqDist obs (f₁ a x) < sqDist obs (f₂ a x)`. -/
theorem single_question_identifies_under_noise_sq {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) (obs : Fin n → ℝ)
    (hnoise : 4 * sqDist obs (f₁ a x) < questionDiv f₁ f₂ a x) :
    sqDist obs (f₁ a x) < sqDist obs (f₂ a x) :=
  (single_question_identifies_under_noise f₁ f₂ a x obs
    ((four_mul_sqDist_lt_iff f₁ f₂ a x obs).mp hnoise)).2

/-- Sharpness of the `1/2` noise radius: at the midpoint
`obs := (1 / 2 : ℝ) • (f₁ a x + f₂ a x)`, both hypotheses are equidistant with exact Euclidean
distance `(1 / 2) * euclidDist (f₁ a x) (f₂ a x)`. -/
theorem half_radius_sharp_at_midpoint {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (a : A) (x : X) :
    let mid : Fin n → ℝ := (1 / 2 : ℝ) • (f₁ a x + f₂ a x)
    euclidDist mid (f₁ a x) = (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x) ∧
    euclidDist mid (f₂ a x) = (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x) := by
  dsimp only
  have hsq1 : sqDist ((1 / 2 : ℝ) • (f₁ a x + f₂ a x)) (f₁ a x) =
      (1 / 4 : ℝ) * sqDist (f₁ a x) (f₂ a x) := by
    unfold sqDist
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Pi.smul_apply, Pi.add_apply, smul_eq_mul]
    ring
  have hsq2 : sqDist ((1 / 2 : ℝ) • (f₁ a x + f₂ a x)) (f₂ a x) =
      (1 / 4 : ℝ) * sqDist (f₁ a x) (f₂ a x) := by
    unfold sqDist
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Pi.smul_apply, Pi.add_apply, smul_eq_mul]
    ring
  have hsqrt4 : Real.sqrt (1 / 4 : ℝ) = (1 / 2 : ℝ) := by
    rw [show (1 / 4 : ℝ) = (1 / 2 : ℝ) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  constructor <;> simp only [euclidDist, hsq1, hsq2, Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 1 / 4),
    hsqrt4]

/-- Existence of a divergence-maximizing probe action over any finite nonempty action set `A`. -/
theorem exists_max_divergence_action {A X : Type*} [Fintype A] [Nonempty A] {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (x : X) :
    ∃ aStar : A, ∀ a : A, questionDiv f₁ f₂ a x ≤ questionDiv f₁ f₂ aStar x := by
  obtain ⟨aStar, _, hmax⟩ := Finset.exists_max_image Finset.univ (fun a => questionDiv f₁ f₂ a x)
    Finset.univ_nonempty
  exact ⟨aStar, fun a => hmax a (Finset.mem_univ a)⟩

/-- Max-divergence maximizes certified identification radius: if probe `aStar` maximizes
`questionDiv f₁ f₂ · x` over `A`, then:
1. `aStar` maximizes the certified single-question noise-identification radius
   `(1 / 2) * euclidDist (f₁ a x) (f₂ a x)` across all `a : A`;
2. Any noise budget `r` certified by some probe `a : A`
   (`r < (1 / 2) * euclidDist (f₁ a x) (f₂ a x)`) is also certified by `aStar`, so every
   observation within noise `r` of `f₁ aStar x` is strictly closer to `f₁ aStar x` than to
   `f₂ aStar x`. -/
theorem max_divergence_maximizes_margin {A X : Type*} {n : ℕ}
    (f₁ f₂ : A → X → (Fin n → ℝ)) (x : X) (aStar : A)
    (hmax : ∀ a : A, questionDiv f₁ f₂ a x ≤ questionDiv f₁ f₂ aStar x) :
    (∀ a : A, (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x) ≤
      (1 / 2 : ℝ) * euclidDist (f₁ aStar x) (f₂ aStar x)) ∧
    (∀ (r : ℝ) (a : A),
      r < (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x) →
      ∀ obs : Fin n → ℝ, euclidDist obs (f₁ aStar x) ≤ r →
        euclidDist obs (f₁ aStar x) < euclidDist obs (f₂ aStar x)) := by
  have hrad : ∀ a : A,
      (1 / 2 : ℝ) * euclidDist (f₁ a x) (f₂ a x) ≤
        (1 / 2 : ℝ) * euclidDist (f₁ aStar x) (f₂ aStar x) := by
    intro a
    have hsqrt : Real.sqrt (questionDiv f₁ f₂ a x) ≤ Real.sqrt (questionDiv f₁ f₂ aStar x) :=
      Real.sqrt_le_sqrt (hmax a)
    simpa [euclidDist, questionDiv] using mul_le_mul_of_nonneg_left hsqrt (by norm_num : (0 : ℝ) ≤ 1 / 2)
  refine ⟨hrad, fun r a hr obs hobs => ?_⟩
  have hlt : euclidDist obs (f₁ aStar x) < (1 / 2 : ℝ) * euclidDist (f₁ aStar x) (f₂ aStar x) :=
    lt_of_le_of_lt hobs (lt_of_lt_of_le hr (hrad a))
  exact (single_question_identifies_under_noise f₁ f₂ aStar x obs hlt).1

/-! ## Part 2: Exact Act-vs-Wait Phase Boundary (`AGENCY-1`) -/

/-- Expected utility of acting immediately at confidence `p` with success reward `R` and failure
penalty `L`: `actUtility p R L := p * R - (1 - p) * L`. -/
def actUtility (p R L : ℝ) : ℝ :=
  p * R - (1 - p) * L

/-- Expected utility of waiting / deliberating to achieve reduced-form post-deliberation success
probability `pAfter` at deliberation cost `cost`:
`waitUtility pAfter R L cost := actUtility pAfter R L - cost`. -/
def waitUtility (pAfter R L cost : ℝ) : ℝ :=
  actUtility pAfter R L - cost

/-- Exact act-vs-wait phase boundary (`AGENCY-1`): waiting strictly beats acting immediately iff
the expected value of confidence gain `(pAfter - p0) * (R + L)` strictly exceeds `cost`. -/
theorem wait_beats_act_iff (p0 pAfter R L cost : ℝ) :
    waitUtility pAfter R L cost > actUtility p0 R L ↔
      (pAfter - p0) * (R + L) > cost := by
  unfold waitUtility actUtility
  constructor <;> intro h <;> linarith

/-- Exact indifference boundary between waiting and acting immediately. -/
theorem wait_eq_act_iff (p0 pAfter R L cost : ℝ) :
    waitUtility pAfter R L cost = actUtility p0 R L ↔
      (pAfter - p0) * (R + L) = cost := by
  unfold waitUtility actUtility
  constructor <;> intro h <;> linarith

/-- Immediate-action dominance when maximum remaining gain cannot cover deliberation cost
(`AGENCY-1`): whenever `0 ≤ R + L`, `pAfter ≤ 1`, and `(1 - p0) * (R + L) ≤ cost`, acting
immediately is at least as good as waiting (and strictly better whenever
`(1 - p0) * (R + L) < cost`). -/
theorem saturated_confidence_acts_immediately {p0 pAfter R L cost : ℝ}
    (hRL : 0 ≤ R + L) (hpAfter : pAfter ≤ 1) (hcost : (1 - p0) * (R + L) ≤ cost) :
    waitUtility pAfter R L cost ≤ actUtility p0 R L ∧
    ((1 - p0) * (R + L) < cost → waitUtility pAfter R L cost < actUtility p0 R L) := by
  have hgain : (pAfter - p0) * (R + L) ≤ (1 - p0) * (R + L) :=
    mul_le_mul_of_nonneg_right (by linarith) hRL
  unfold waitUtility actUtility
  exact ⟨by linarith, fun hlt => by linarith⟩

/-- Exact hazard-penalty threshold (`AGENCY-1`): whenever deliberation strictly increases success
probability (`p0 < pAfter`), waiting strictly beats acting immediately iff
`L > cost / (pAfter - p0) - R`. -/
theorem high_penalty_favors_waiting_iff {p0 pAfter R L cost : ℝ} (hgain : p0 < pAfter) :
    waitUtility pAfter R L cost > actUtility p0 R L ↔
      cost / (pAfter - p0) - R < L := by
  have hΔ : 0 < pAfter - p0 := sub_pos.mpr hgain
  rw [wait_beats_act_iff]
  constructor
  · intro h
    have h1 : cost / (pAfter - p0) < R + L := (div_lt_iff₀ hΔ).mpr (by linarith)
    linarith
  · intro h
    have h1 : cost / (pAfter - p0) < R + L := by linarith
    have h2 := (div_lt_iff₀ hΔ).mp h1
    linarith

/-- High-hazard penalty favors waiting (`AGENCY-1`): whenever `p0 < pAfter`, there exists a
finite nonnegative hazard threshold `L₀ ≥ 0` such that for all hazard penalties `L > L₀`,
waiting strictly beats acting immediately. -/
theorem high_penalty_favors_waiting {p0 pAfter R cost : ℝ} (hgain : p0 < pAfter) :
    ∃ L₀ : ℝ, 0 ≤ L₀ ∧ ∀ L > L₀, waitUtility pAfter R L cost > actUtility p0 R L := by
  refine ⟨max 0 (cost / (pAfter - p0) - R), le_max_left _ _, fun L hL => ?_⟩
  exact (high_penalty_favors_waiting_iff hgain).mpr (lt_of_le_of_lt (le_max_right _ _) hL)

/-! ## Part 3: Instant Projective Successor Revaluation (`d411` v4 `TC5` Law) -/

/-- Projective successor value `V = M *ᵥ r` mapping a terminal reward vector `r : Fin m → ℝ`
through a real successor matrix `M : Matrix (Fin k) (Fin m) ℝ`. -/
def srValue {k m : ℕ} (M : Matrix (Fin k) (Fin m) ℝ) (r : Fin m → ℝ) : Fin k → ℝ :=
  M *ᵥ r

/-- Flipping the sign of a single terminal outcome `kStar` while leaving all other outcomes intact. -/
def flipAt {m : ℕ} (r : Fin m → ℝ) (kStar : Fin m) : Fin m → ℝ :=
  Function.update r kStar (-r kStar)

/-- Minimal two-hop model-free value cache with separate Hop-1 and Hop-2 value tables. -/
structure TwoHopCache (k m : ℕ) where
  hop1 : Fin k → ℝ
  hop2 : Fin m → ℝ

/-- Hop-2-only model-free reward revaluation: updates terminal Hop-2 values to `rNew` without
re-experiencing Hop-1 transitions, leaving `hop1` unchanged. -/
def mfHop2Update {k m : ℕ} (cache : TwoHopCache k m) (rNew : Fin m → ℝ) : TwoHopCache k m :=
  { hop1 := cache.hop1, hop2 := rNew }

/-- Hop-2-only model-free revaluation leaves all Hop-1 cached values identically unchanged. -/
theorem mfHop2Update_preserves_hop1 {k m : ℕ} (cache : TwoHopCache k m) (rNew : Fin m → ℝ) :
    (mfHop2Update cache rNew).hop1 = cache.hop1 := rfl

/-- Exact linearity of projective successor value in the terminal reward vector `r`. -/
theorem srValue_linear {k m : ℕ} (M : Matrix (Fin k) (Fin m) ℝ)
    (c : ℝ) (r₁ r₂ : Fin m → ℝ) :
    srValue M (c • r₁ + r₂) = c • srValue M r₁ + srValue M r₂ := by
  simp [srValue, Matrix.mulVec_add, Matrix.mulVec_smul]

/-- Instant sign revaluation under reward flip (`d411` v4 `TC5`): negating terminal rewards
`r ↦ -r` immediately negates every Hop-1 projected value `srValue M (-r) = -srValue M r` without
modifying `M`. -/
theorem srValue_neg_reward {k m : ℕ} (M : Matrix (Fin k) (Fin m) ℝ) (r : Fin m → ℝ) :
    srValue M (-r) = -srValue M r := by
  simp [srValue, Matrix.mulVec_neg]

/-- Instant projective preference reversal vs. Hop-2-only model-free cache (`d411` v4 `TC5`):
given a `TwoHopCache` initialized to match pre-flip Hop-1 values (`cache.hop1 = srValue M r`)
with `srValue M r a₁ > srValue M r a₂`, flipping terminal rewards `r ↦ -r` strictly reverses the
projective successor preference (`srValue M (-r) a₂ > srValue M (-r) a₁`), whereas Hop-2-only
revaluation (`mfHop2Update cache (-r)`) preserves the stale pre-flip preference
`(mfHop2Update cache (-r)).hop1 a₁ > (mfHop2Update cache (-r)).hop1 a₂`. -/
theorem sr_reverses_preference_on_reward_flip {k m : ℕ}
    (M : Matrix (Fin k) (Fin m) ℝ) (r : Fin m → ℝ) (a₁ a₂ : Fin k)
    (hpref : srValue M r a₁ > srValue M r a₂)
    (cache : TwoHopCache k m) (hinit : cache.hop1 = srValue M r) :
    srValue M (-r) a₂ > srValue M (-r) a₁ ∧
    (mfHop2Update cache (-r)).hop1 a₁ > (mfHop2Update cache (-r)).hop1 a₂ := by
  refine ⟨?_, ?_⟩
  · rw [srValue_neg_reward]
    simp only [Pi.neg_apply]
    linarith
  · rw [mfHop2Update_preserves_hop1, hinit]
    exact hpref

/-- Exact entrywise revaluation shift when only a single terminal outcome `kStar` flips sign
while all other outcomes retain arbitrary rewards:
`srValue M (flipAt r kStar) a = srValue M r a - 2 * M a kStar * r kStar`. -/
theorem srValue_flipAt {k m : ℕ} (M : Matrix (Fin k) (Fin m) ℝ)
    (r : Fin m → ℝ) (kStar : Fin m) (a : Fin k) :
    srValue M (flipAt r kStar) a = srValue M r a - 2 * M a kStar * r kStar := by
  have hdiff : flipAt r kStar = r - (2 * r kStar) • Pi.single kStar (1 : ℝ) := by
    ext j
    by_cases hj : j = kStar
    · subst hj
      simp [flipAt]
      ring
    · simp [flipAt, Function.update_of_ne hj, Pi.single_eq_of_ne hj]
  have hmul : srValue M (flipAt r kStar) =
      srValue M r - (2 * r kStar) • (M *ᵥ Pi.single kStar (1 : ℝ)) := by
    rw [hdiff, srValue, Matrix.mulVec_sub, Matrix.mulVec_smul]
    rfl
  have ha := congrFun hmul a
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Matrix.mulVec_single,
    op_smul_eq_smul, one_smul, Matrix.col_apply] at ha
  linarith

/-- Exact selective-devaluation threshold (`d411` v4 `TC5`): when only a single terminal outcome
`kStar` flips sign (`r kStar ↦ -r kStar`) while all other outcomes keep arbitrary rewards, action
`a₂` strictly beats `a₁` after the flip iff
`2 * (M a₁ kStar - M a₂ kStar) * r kStar > srValue M r a₁ - srValue M r a₂`. -/
theorem sr_revaluation_from_single_outcome_flip_iff {k m : ℕ}
    (M : Matrix (Fin k) (Fin m) ℝ) (r : Fin m → ℝ) (kStar : Fin m) (a₁ a₂ : Fin k) :
    srValue M (flipAt r kStar) a₂ > srValue M (flipAt r kStar) a₁ ↔
      2 * (M a₁ kStar - M a₂ kStar) * r kStar > srValue M r a₁ - srValue M r a₂ := by
  rw [srValue_flipAt, srValue_flipAt]
  constructor <;> intro h <;> linarith

/-- Concentrated single-outcome revaluation specialization: for any real successor matrix `M`, if
terminal reward concentrates at a single rewarded outcome `kStar` (`r kStar > 0`,
`∀ j ≠ kStar, r j = 0`) and `M a₁ kStar > M a₂ kStar`, then pre-flip `srValue M r a₁ > srValue M r a₂`
and flipping `kStar` reverses the preference to
`srValue M (flipAt r kStar) a₂ > srValue M (flipAt r kStar) a₁`. -/
theorem sr_revaluation_from_single_outcome_flip {k m : ℕ}
    (M : Matrix (Fin k) (Fin m) ℝ) (r : Fin m → ℝ) (kStar : Fin m) (a₁ a₂ : Fin k)
    (hr_pos : 0 < r kStar)
    (hr_other : ∀ j : Fin m, j ≠ kStar → r j = 0)
    (hdom : M a₂ kStar < M a₁ kStar) :
    srValue M r a₁ > srValue M r a₂ ∧
    srValue M (flipAt r kStar) a₂ > srValue M (flipAt r kStar) a₁ := by
  have hval : ∀ a : Fin k, srValue M r a = M a kStar * r kStar := by
    intro a
    unfold srValue Matrix.mulVec dotProduct
    rw [Finset.sum_eq_single kStar]
    · intro j _ hne
      rw [hr_other j hne, mul_zero]
    · intro hmem
      exact absurd (Finset.mem_univ kStar) hmem
  have hpre : srValue M r a₁ > srValue M r a₂ := by
    rw [hval a₁, hval a₂]
    exact mul_lt_mul_of_pos_right hdom hr_pos
  have hpost : srValue M (flipAt r kStar) a₂ > srValue M (flipAt r kStar) a₁ := by
    rw [sr_revaluation_from_single_outcome_flip_iff, hval a₁, hval a₂]
    nlinarith
  exact ⟨hpre, hpost⟩

/-! ## Registered Rung-0 nodes -/

def node_questionDiv_pos_iff_ne : NodeMeta :=
  { decl := ``questionDiv_pos_iff_ne, rung := 0, kind := .proven, root := .mathematics,
    title := "POINTWISE QUESTION-DIVERGENCE POSITIVITY: questionDiv f₁ f₂ a x > 0 iff competing hypotheses predict distinct post-action states f₁ a x ≠ f₂ a x",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY" }

def node_single_question_identifies_under_noise : NodeMeta :=
  { decl := ``single_question_identifies_under_noise, rung := 0, kind := .proven, root := .mathematics,
    title := "SINGLE-QUESTION IDENTIFICATION UNDER NOISE: if euclidDist obs (f₁ a x) < (1/2) euclidDist (f₁ a x) (f₂ a x), then obs is strictly closer to f₁ a x than f₂ a x in both euclidDist and sqDist",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY" }

def node_half_radius_sharp_at_midpoint : NodeMeta :=
  { decl := ``half_radius_sharp_at_midpoint, rung := 0, kind := .proven, root := .mathematics,
    title := "HALF-RADIUS NOISE SHARPNESS WITNESS: at the midpoint (1/2) • (f₁ a x + f₂ a x), Euclidean distance to both hypotheses equals (1/2) euclidDist (f₁ a x) (f₂ a x)",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY" }

def node_max_divergence_maximizes_margin : NodeMeta :=
  { decl := ``max_divergence_maximizes_margin, rung := 0, kind := .proven, root := .mathematics,
    title := "MAX-DIVERGENCE PROBE OPTIMALITY: a probe aStar maximizing questionDiv maximizes the certified single-question noise-identification radius (1/2) euclidDist across all actions",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY" }

def node_wait_beats_act_iff : NodeMeta :=
  { decl := ``wait_beats_act_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT ACT-VS-WAIT PHASE BOUNDARY (AGENCY-1): waiting strictly beats acting immediately iff (pAfter - p0) * (R + L) > cost",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY; AGENCY-1" }

def node_saturated_confidence_acts_immediately : NodeMeta :=
  { decl := ``saturated_confidence_acts_immediately, rung := 0, kind := .proven, root := .mathematics,
    title := "IMMEDIATE-ACTION DOMINANCE WHEN GAIN CANNOT COVER COST (AGENCY-1): when R + L ≥ 0, pAfter ≤ 1, and (1 - p0)(R + L) ≤ cost, acting immediately achieves utility ≥ waiting (strictly > when <)",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY; AGENCY-1" }

def node_high_penalty_favors_waiting_iff : NodeMeta :=
  { decl := ``high_penalty_favors_waiting_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT HAZARD-PENALTY THRESHOLD IFF (AGENCY-1): when pAfter > p0, waiting strictly beats acting immediately iff L > cost / (pAfter - p0) - R",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY; AGENCY-1" }

def node_high_penalty_favors_waiting : NodeMeta :=
  { decl := ``high_penalty_favors_waiting, rung := 0, kind := .proven, root := .mathematics,
    title := "HIGH-PENALTY DELIBERATION THRESHOLD (AGENCY-1): when pAfter > p0, there exists L₀ ≥ 0 such that for all hazard penalties L > L₀ waiting strictly beats acting immediately",
    paper := "ActiveQuestioningAgency.lean; LM-AGENCY-VIABILITY; AGENCY-1" }

def node_srValue_neg_reward : NodeMeta :=
  { decl := ``srValue_neg_reward, rung := 0, kind := .proven, root := .mathematics,
    title := "INSTANT PROJECTIVE SUCCESSOR SIGN REVALUATION (d411 TC5): flipping terminal rewards r ↦ -r negates every Hop-1 projected value srValue M (-r) = -srValue M r without modifying M",
    paper := "ActiveQuestioningAgency.lean; d411 v4 TC5" }

def node_sr_reverses_preference_on_reward_flip : NodeMeta :=
  { decl := ``sr_reverses_preference_on_reward_flip, rung := 0, kind := .proven, root := .mathematics,
    title := "PROJECTIVE PREFERENCE REVERSAL VS. HOP-2-ONLY MODEL-FREE CACHE (d411 TC5): for a TwoHopCache initialized to srValue M r with srValue M r a₁ > srValue M r a₂, flipping r ↦ -r reverses srValue preference while mfHop2Update retains the stale pre-flip Hop-1 preference",
    paper := "ActiveQuestioningAgency.lean; d411 v4 TC5" }

def node_srValue_flipAt : NodeMeta :=
  { decl := ``srValue_flipAt, rung := 0, kind := .proven, root := .mathematics,
    title := "SINGLE-OUTCOME FLIP SHIFT IDENTITY (d411 TC5): flipping only outcome kStar shifts projected value by srValue M (flipAt r kStar) a = srValue M r a - 2 * M a kStar * r kStar",
    paper := "ActiveQuestioningAgency.lean; d411 v4 TC5" }

def node_sr_revaluation_from_single_outcome_flip_iff : NodeMeta :=
  { decl := ``sr_revaluation_from_single_outcome_flip_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT SELECTIVE-DEVALUATION THRESHOLD (d411 TC5): flipping only outcome kStar reverses preference to a₂ > a₁ iff 2 * (M a₁ kStar - M a₂ kStar) * r kStar > srValue M r a₁ - srValue M r a₂",
    paper := "ActiveQuestioningAgency.lean; d411 v4 TC5" }

def node_sr_revaluation_from_single_outcome_flip : NodeMeta :=
  { decl := ``sr_revaluation_from_single_outcome_flip, rung := 0, kind := .proven, root := .mathematics,
    title := "CONCENTRATED SINGLE-OUTCOME FLIP REVALUATION (d411 TC5): for any real M, if r kStar > 0, r j = 0 for j ≠ kStar, and M a₁ kStar > M a₂ kStar, flipping kStar strictly reverses the projected preference",
    paper := "ActiveQuestioningAgency.lean; d411 v4 TC5" }

end Foundation.Rung0.ActiveQuestioningAgency
