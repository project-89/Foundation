/-
Rung 0 (substrate) — LIVING-LATTICE GEOMETRIC ARBITRATION, RECIPROCAL PHASE–BOND FEEDBACK,
AND MULTI-BOND `O(r)`-EQUIVARIANT `Spine.clr` OPERATOR PLASTICITY.

Unifies four Rung-0 formal-spine frontiers into one machine-checked module directly rooted in
Foundation's living-lattice laws (`Spine.energy`, `Spine.phaseDrift`, `Spine.canonPhaseFlow`,
`Spine.clr`, `SpineCoherenceAscent`, `JointCoherenceAscent`, `BesselTuran`, `R0Monotone`, and
`HankelRealizationEntanglement`):

WHAT IS PROVEN (7 registered Rung-0 headline theorems with 1-to-1 `NodeMeta` declarations:
3 `.mathematics` theorems + 4 `spine_law_strict` `.rooted` bridges; zero `sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Family 1 — Real-Valued & Full-`O(D)` Evidence-Gated Geometric Arbitration (3 nodes;
   `.mathematics`):**
   Lifts cleared-denominator integer arbitration laws (`U7Arbitration`) cleanly to `ℝ`, full
   orthogonal symmetries `O(D)` (including improper `det(R) = -1` reflections), the exact Amari
   `e`-geodesic (log-odds / geometric-mean) family, and global quadratic-loss optimality over `ℝ`:
   - `fixed_blend_dual_obstruction`: proves (a) exact flip iff and habit-trap obstruction for any
     fixed blend `arbReal w p l = (1 - w) * p + w * l` (with concrete `w = 12/100` trap witness),
     and (b) exact empty-memory dilution obstruction (`(1 - w) * (pT - pH) < pT - pH` for all
     `w > 0` and positive prior margin `pH < pT` whenever live memory is flat `lT = lH = u`;
     in the convex-blend range `0 < w ≤ 1` the margin shrinks toward zero without reversing sign).
   - `evidence_gated_arbitration_zero_harm_and_logOdds`: for normalized coverage `c ∈ [0, 1]` and
     sharpness `s ∈ [0, 1]`, proves `λ = c * s ∈ [0, 1]` gives exact zero harm at `c = 0` or
     `s = 0` (`arbReal λ p l = p`) and uncapped takeover at `c = s = 1` (`arbReal λ p l = l`),
     proves the exact Amari `e`-geodesic log-odds identity
     `log ((Pt^(1-λ) Lt^λ) / (Ph^(1-λ) Lh^λ)) = arbReal λ (log (Pt/Ph)) (log (Lt/Lh))` for
     positive probabilities `Pt, Ph, Lt, Lh > 0`, strict monotonicity in `λ` when `dP < dL`, and
     `12/100`-vs-`3/10` takeover separation, plus full `O(D)` invariance (`Rᵀ * R = 1`) of live
     bilinear logit margins and state-preserving causal cuts (`cutPrior` takes precedence over
     `cutLive`).
   - `quadratic_loss_dominance_and_precision_optimum`: proves the exact squared-error improvement
     identity over static prior, the exact zero-error interior straddle equilibrium
     `w* = |eP| / (|eP| + |eL|) ∈ (0, 1)` when `eP * eL < 0`, and global unique minimization over
     ALL `w ∈ ℝ` of the two-regime expected squared loss `α (w dL)² + β ((1 - w) dP)²` at
     `w_opt = (β dP²) / (α dL² + β dP²) ∈ (0, 1)`, strictly beating both pure static (`w = 0`)
     and pure live (`w = 1`) for all positive regime weights and error magnitudes `α, β, dP, dL > 0`.

2. **Family 2 — Living `Spine.clr` Bond-Gated Arbitration: Habit Escape & Reversible Dissolution
   (1 node; `.rooted`, `spine_law_strict`):**
   - `living_clr_bond_gated_arbitration_escape_and_dissolution`: couples arbitration weight
     `bondGate κ k = k / (k + κ)` directly to Foundation's living `Spine.clr` bond dynamics
     (`dK/dt ≠ 0`), proving: (i) zero harm at quiet bond `k = 0` and exact frozen immobility at
     `η = 0`; (ii) strict monotone arbitration shift toward corroborated live evidence whenever
     `Spine.clr > 0`; (iii) concrete habit-trap escape (`lam = 1/5`, `r_CLR = 5 > 4`, `k₀ = 1/10`,
     `η = 1/2`, `κ = 1/10`, `dP = -41`, `dL = 40`, aligned `θ = 0`) where living `Spine.clr`
     flips strictly positive in 1 step while the frozen `η = 0` control stays trapped at `-1/2`
     for all `n`; and (iv) reversible geometric dissolution (`0 < k_n ≤ (4/5)^n * k₀`) back to
     the prior (`arbReal (bondGate κ k_n) p l → p`) under anti-aligned evidence (`θ = π`) for
     every `k₀ > 0, κ > 0`, without manual reset.

3. **Family 3 — Continuous Interval Spine Ascent & Discrete Two-Way Reciprocal `k ↔ θ` Feedback
   (2 nodes; `.rooted`, `spine_law_strict`):**
   - `interval_reciprocal_spine_ascent_and_frozen_separation`: lifts
     `JointCoherenceAscent.joint_coherence_ascent_on_interval` directly onto `Spine.energy`,
     `Spine.phaseDrift`, and `Spine.clr` across `[0, T]` (meaningfully nonempty when `0 ≤ T`,
     with `0 ≤ η`, `r ≠ 0`, `∀ e, 0 < k 0 e`), discharging interval bond positivity with the
     explicit exponential barrier `k t e ≥ k 0 e * exp (-η (1 + 2/r) t)`, proving monotonicity
     of spine free coherence capital `-(Spine.energy ...) - ∑ clrCost r (k e)` across `[0, T]`,
     and proving strict instantaneous free-capital ascent-rate dominance over the frozen-bond
     (`η = 0`) phase-only velocity at the same state whenever `0 < η` and at least one bond has
     nonzero `Spine.clr` drift.
   - `discrete_reciprocal_phase_bond_lock_and_two_way_separation`: closes the open reciprocal
     bond-to-phase (`k → θ`) feedback gap in discrete time on a 2-oscillator link whose phase
     evolves via `Spine.canonPhaseFlow` at the **live** bond strength `k_n` and whose bond evolves
     via `Spine.clr` at the **live** phase gap `θ_n`. For `lam = 1/10` (`r_CLR = 10 > 4`),
     `0 < η ≤ 1/2`, `0 < τ ≤ 1/12`, `0 < θ₀ ≤ π/3`, and `0 < k₀ ≤ 1/10`, proves:
     (a) exact `Spine.canonPhaseFlow` gap identity `-2 k sin θ` for `k ≥ 0`,
     (b) all-time positive invariant bond persistence `k_n ∈ [k₀, 5]` (`k_n > k₀` for `n ≥ 1`),
     (c) strictly monotone exponential phase capture `0 < θ_n ≤ (1 - τ k₀)^n θ₀ → 0`, and
     (d) **all-time (`∀ n ≥ 2`) two-way strict causal separation** against BOTH frozen controls:
     smaller phase error than the frozen-bond control (`η = 0`, proving `k → θ` feedback) AND
     stronger bond than the frozen-phase control (`τ = 0`, proving `θ → k` feedback).

4. **Family 4 — Multi-Bond `O(r)`-Equivariant Living `Spine.clr` Operator Plasticity & Arbitration
   (1 node; `.rooted`, `spine_law_strict`):**
   - `multibond_living_clr_operator_plasticity_and_arbitration_commutation`: generalizes
     `HankelRealizationEntanglement`'s single-bond living commutation law to an arbitrary finite
     bond family `Fin E` simultaneously updating `(k : Fin E → ℝ, X : Mat_r(ℝ))` via `Spine.clr`
     (with effective alignment `cos (arccos (dotProduct x_e y_e))`) and gating prior-vs-live
     arbitration through `bondGate κ (∑ e, max 0 (k e))`. Proves exact multi-step `O(r)`
     two-path commutation (every individual bond invariant, operator `conjOrth R`-covariant,
     aggregate gate weight and arbitrated readout identically invariant), exact frozen-lattice
     immobility at `η = 0`, exact zero-harm at quiet bonds `k₀ = 0`, and a one-step strict
     living-vs-frozen separation witness on individual bonds and the aggregate gate weight for
     every `0 < E`, `0 < κ`, and positive ambient dimension `r` at `λ_e = 1/5`, `k₀ e = 1/10`,
     `η = 1/2` on aligned unit cues.

HARD BOUNDARY (honest; do not round up):
- Strictly finite-dimensional (`Fin n`, `Fin m`, `Fin D`, `Fin E`, `Fin r`); deterministic
  algebraic / ODE / discrete-step theorems with no noise-driven convergence, floating-point
  rounding, or empirical perplexity / organism capability claims.
- Family 1's expected-loss dominance theorems assume the stated residual structures (straddling
  errors `eP * eL < 0` or complementary two-regime errors `α, β, dP, dL > 0`); they do not claim
  dominance when one predictor is globally noiseless.
- Family 2 uses the explicit normalized bond gate `bondGate κ k = k / (k + κ)` driven by scalar
  single-bond `Spine.clr` at fixed angles (`θ = 0` for escape, `θ = π` for dissolution); it does
  not model noisy adaptive cue sampling or multi-candidate competition.
- Family 3's continuous ascent assumes an existing differentiable trajectory on `[0, T]` with
  unit amplitudes (`a ≡ 1`), identical intrinsic frequencies, and bulk `Spine.clr`; its discrete
  two-way reciprocal lock covers a zero-detuning 2-oscillator link inside the capture region
  `θ₀ ∈ (0, π/3]`, `k₀ ∈ (0, 1/10]`, `lam = 1/10`, `0 < η ≤ 1/2`, `0 < τ ≤ 1/12` (nonzero
  detuning, noisy phases, and larger multi-oscillator discrete reciprocal graphs remain open).
- Family 4 proves multi-bond `O(r)` commutation for externally supplied per-bond cues `(x_e, y_e)`
  entering `Spine.clr` via `cos (arccos (dotProduct x_e y_e))` (matching `dotProduct` on `[-1, 1]`
  and saturating outside); autonomous multi-bond cue generation and nonlinear neural/LLM
  arbitration remain outside this algebraic scope.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscentExtensions
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.HankelRealizationEntanglement

namespace Foundation.Rung0.LivingLatticeArbitrationAndReciprocalFeedback

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.HankelRealizationEntanglement
open Foundation.Bessel
open scoped Matrix BigOperators

noncomputable section

/-! ## Section 0 — Core Definitions -/

section CoreDefinitions

/-- Real-valued linear / log-odds arbitration blend between prior `p` and live `l` at weight `w`:
`arbReal w p l = (1 - w) * p + w * l`. -/
def arbReal (w p l : ℝ) : ℝ :=
  (1 - w) * p + w * l

/-- Normalized Michaelis–Menten / precision bond gate `bondGate κ k = k / (k + κ)`.
For `κ > 0` and `k ≥ 0`, satisfies `bondGate κ 0 = 0`, `0 ≤ bondGate κ k < 1`, and strict
monotonicity in `k`. -/
def bondGate (κ k : ℝ) : ℝ :=
  k / (k + κ)

/-- Read-only, state-preserving arbitration readout with explicit causal cuts (`cutPrior` takes
precedence and forces pure live readout `l`, even when `cutLive = true`; otherwise `cutLive` forces
pure prior readout `p`). -/
def readOnlyArbitrate {S : Type*} (s : S) (cutPrior cutLive : Bool) (w p l : ℝ) : S × ℝ :=
  if cutPrior then (s, l)
  else if cutLive then (s, p)
  else (s, arbReal w p l)

/-- Single discrete living `Spine.clr` bond update at angle `θ`: `k ↦ k + Spine.clr η lam θ k`. -/
def clrBondStep (η lam θ k : ℝ) : ℝ :=
  k + Spine.clr η lam θ k

/-- Multi-step discrete living `Spine.clr` bond trajectory at fixed angle `θ`. -/
def clrBondTraj (η lam θ : ℝ) : ℕ → ℝ → ℝ
  | 0, k => k
  | n + 1, k => clrBondTraj η lam θ n (clrBondStep η lam θ k)

/-- Symmetric 2-oscillator coupling matrix with off-diagonal bond strength `k : NNReal` and zero
self-coupling. -/
def twoOscCoupling (k : NNReal) : Coupling (Fin 2) :=
  fun i j => if i ≠ j then k else 0

/-- 2-oscillator unit-amplitude Spine state with phase difference `θ` (`φ₀ = θ, φ₁ = 0`). -/
def twoOscState (θ : ℝ) : Spine.State 2 :=
  Spine.unitState ![θ, 0]

/-- Exact 2-oscillator phase-gap drift derived directly from Foundation's `Spine.canonPhaseFlow`
using the live bond strength `k.toNNReal`: `φ̇₀ - φ̇₁`. For `k ≥ 0`, equals `-2 * k * Real.sin θ`. -/
def twoOscPhaseGapDrift (k θ : ℝ) : ℝ :=
  let K := twoOscCoupling k.toNNReal
  let s := twoOscState θ
  Spine.canonPhaseFlow K 0 0 s 0 - Spine.canonPhaseFlow K 0 0 s 1

/-- Single discrete two-way reciprocal phase–bond update on `(θ, k)`:
- Phase gap updates by `Spine.canonPhaseFlow` using the live bond `k`;
- Bond strength updates by `Spine.clr` using the live phase gap `θ`. -/
def recipStep (η lam τ : ℝ) (st : ℝ × ℝ) : ℝ × ℝ :=
  (st.1 + τ * twoOscPhaseGapDrift st.2 st.1, st.2 + Spine.clr η lam st.1 st.2)

/-- Multi-step discrete two-way reciprocal phase–bond trajectory iterating `recipStep`. -/
def recipTraj (η lam τ : ℝ) : ℕ → ℝ × ℝ → ℝ × ℝ
  | 0, st => st
  | n + 1, st => recipTraj η lam τ n (recipStep η lam τ st)

/-- Single multi-bond living `Spine.clr` operator-plasticity step across `Fin E` bonds:
each bond `e` evolves by `Δk e = Spine.clr η (lam e) (arccos (dotProduct (ev e).1 (ev e).2)) (k e)`,
and the operator accumulates `∑ e, Δk e • (x_e ⊗ y_e)`.
Effective alignment entering `Spine.clr` is `cos (arccos (dotProduct x_e y_e))` (matching
`dotProduct x_e y_e` on `[-1, 1]` and saturating outside `[-1, 1]`). -/
def multiBondStep {E r : ℕ} (η : ℝ) (lam : Fin E → ℝ)
    (ev : Fin E → (Fin r → ℝ) × (Fin r → ℝ))
    (st : (Fin E → ℝ) × Matrix (Fin r) (Fin r) ℝ) :
    (Fin E → ℝ) × Matrix (Fin r) (Fin r) ℝ :=
  let Δk : Fin E → ℝ := fun e =>
    Spine.clr η (lam e) (Real.arccos (dotProduct (ev e).1 (ev e).2)) (st.1 e)
  (fun e => st.1 e + Δk e,
   st.2 + ∑ e : Fin E, Δk e • Matrix.vecMulVec (ev e).1 (ev e).2)

/-- Multi-step multi-bond living `Spine.clr` operator-plasticity trajectory over a finite stream. -/
def multiBondTraj {E r : ℕ} (η : ℝ) (lam : Fin E → ℝ) :
    List (Fin E → (Fin r → ℝ) × (Fin r → ℝ)) →
    (Fin E → ℝ) × Matrix (Fin r) (Fin r) ℝ →
    (Fin E → ℝ) × Matrix (Fin r) (Fin r) ℝ
  | [], st => st
  | ev :: es, st => multiBondTraj η lam es (multiBondStep η lam ev st)

/-- Aggregate nonnegative bond strength `∑ e, max 0 (k e)` across a multi-bond family. -/
def totalPosBond {E : ℕ} (k : Fin E → ℝ) : ℝ :=
  ∑ e : Fin E, max 0 (k e)

/-- Arbitrated prior-vs-live readout gated by the multi-bond aggregate living bond strength:
`arbReal (bondGate κ (totalPosBond st.1)) p (dotProduct α (st.2 *ᵥ ω))`. -/
def multiBondArbReadout {E r : ℕ} (κ p : ℝ) (α ω : Fin r → ℝ)
    (st : (Fin E → ℝ) × Matrix (Fin r) (Fin r) ℝ) : ℝ :=
  arbReal (bondGate κ (totalPosBond st.1)) p (dotProduct α (st.2 *ᵥ ω))

end CoreDefinitions

/-! ## Section 1 — Private Algebraic, Bessel & Analytic Helpers -/

section PrivateHelpers

private lemma dotProduct_mulVec_orth {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ)
    (hRtR : Rᵀ * R = 1) (x y : Fin D → ℝ) :
    dotProduct (R *ᵥ x) (R *ᵥ y) = dotProduct x y := by
  calc
    dotProduct (R *ᵥ x) (R *ᵥ y) = dotProduct (x ᵥ* Rᵀ) (R *ᵥ y) := by
        rw [← Matrix.mulVec_transpose, Matrix.transpose_transpose]
    _ = dotProduct x (Rᵀ *ᵥ (R *ᵥ y)) := (Matrix.dotProduct_mulVec x Rᵀ (R *ᵥ y)).symm
    _ = dotProduct x ((Rᵀ * R) *ᵥ y) := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct x y := by rw [hRtR, Matrix.one_mulVec]

private lemma dotProduct_mulVec_transpose_orth {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ)
    (hRRt : R * Rᵀ = 1) (x y : Fin D → ℝ) :
    dotProduct (Rᵀ *ᵥ x) (Rᵀ *ᵥ y) = dotProduct x y := by
  have hT : (Rᵀ)ᵀ * Rᵀ = 1 := by rw [Matrix.transpose_transpose]; exact hRRt
  exact dotProduct_mulVec_orth Rᵀ hT x y

private lemma bondGate_zero (κ : ℝ) : bondGate κ 0 = 0 := by
  unfold bondGate; simp

private lemma bondGate_strictMono {κ k₁ k₂ : ℝ} (hκ : 0 < κ) (hk₁ : 0 ≤ k₁) (hlt : k₁ < k₂) :
    bondGate κ k₁ < bondGate κ k₂ := by
  unfold bondGate
  have hd1 : 0 < k₁ + κ := by linarith
  have hd2 : 0 < k₂ + κ := by linarith
  rw [div_lt_div_iff₀ hd1 hd2]
  nlinarith

private lemma bondGate_nonneg {κ k : ℝ} (hκ : 0 < κ) (hk : 0 ≤ k) :
    0 ≤ bondGate κ k :=
  div_nonneg hk (by linarith)

private lemma bondGate_le_div {κ k : ℝ} (hκ : 0 < κ) (hk : 0 ≤ k) :
    bondGate κ k ≤ k / κ := by
  unfold bondGate
  have hd : 0 < k + κ := by linarith
  rw [div_le_div_iff₀ hd hκ]
  nlinarith

private lemma arbReal_strictMono_w {w₁ w₂ p l : ℝ} (hw : w₁ < w₂) (hpl : p < l) :
    arbReal w₁ p l < arbReal w₂ p l := by
  unfold arbReal
  nlinarith

private lemma r0_bounds {k : ℝ} (hk : 0 < k) :
    0 < R0 k ∧ R0 k < k ∧ R0 k < 1 := by
  have hpos : 0 < R0 k := div_pos (I1_pos k hk) (I0_pos k)
  have hderiv : 0 < 1 - R0 k ^ 2 - R0 k / k := R0_deriv_pos k hk
  have hdiv_lt : R0 k / k < 1 := by nlinarith
  have hlt_k : R0 k < k := (div_lt_one hk).mp hdiv_lt
  have hsq_lt : R0 k ^ 2 < 1 := by
    have hdiv_pos : 0 < R0 k / k := div_pos hpos hk
    linarith
  have hlt_one : R0 k < 1 := by nlinarith
  exact ⟨hpos, hlt_k, hlt_one⟩

private lemma r0_lower_poly {k : ℝ} (hk : 0 < k) :
    (k / 2) * (1 - k ^ 2) < R0 k := by
  have hsharp : k * (1 - R0 k ^ 2) < 2 * R0 k := scha_sharp k hk
  have ⟨hpos, hlt_k, _⟩ := r0_bounds hk
  have hsq : R0 k ^ 2 < k ^ 2 := by nlinarith
  have hcmp : k * (1 - k ^ 2) < k * (1 - R0 k ^ 2) := by nlinarith
  linarith

private lemma clr_aligned_fifth_at_tenth :
    (19 : ℝ) / 4000 < Spine.clr (1 / 2) ((5 : ℝ)⁻¹) 0 (1 / 10) := by
  unfold Spine.clr
  rw [Real.cos_zero, mul_one]
  have hr0 : ((1 / 10 : ℝ) / 2) * (1 - (1 / 10 : ℝ) ^ 2) < R0 (1 / 10) :=
    r0_lower_poly (by norm_num)
  linarith

private lemma clrBondTraj_succ (η lam θ : ℝ) (n : ℕ) (k : ℝ) :
    clrBondTraj η lam θ (n + 1) k = clrBondStep η lam θ (clrBondTraj η lam θ n k) := by
  induction n generalizing k with
  | zero => rfl
  | succ m ih =>
      simp only [clrBondTraj]
      exact ih (clrBondStep η lam θ k)

private lemma clrBondTraj_frozen (lam θ : ℝ) (n : ℕ) (k₀ : ℝ) :
    clrBondTraj 0 lam θ n k₀ = k₀ := by
  induction n with
  | zero => rfl
  | succ m ih =>
      rw [clrBondTraj_succ, ih]
      unfold clrBondStep Spine.clr
      ring

private lemma sin_ge_half_on_pi_div_three {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 3) :
    (1 / 2 : ℝ) * θ ≤ Real.sin θ := by
  let f : ℝ → ℝ := fun x => Real.sin x - (1 / 2 : ℝ) * x
  have hderiv : ∀ x : ℝ, HasDerivAt f (Real.cos x - 1 / 2) x := fun x =>
    (Real.hasDerivAt_sin x).sub (by simpa using (hasDerivAt_id x).const_mul (1 / 2 : ℝ))
  have hmono : MonotoneOn f (Set.Icc 0 (Real.pi / 3)) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc 0 (Real.pi / 3)) ?_ ?_ ?_
    · exact fun x _ => (hderiv x).continuousAt.continuousWithinAt
    · exact fun x _ => (hderiv x).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [(hderiv x).deriv]
      rw [interior_Icc] at hx
      have hx_mem : x ∈ Set.Icc (0 : ℝ) (Real.pi / 3) := Set.Ioo_subset_Icc_self hx
      have hcos_ge : Real.cos (Real.pi / 3) ≤ Real.cos x := by
        by_cases hlt : x < Real.pi / 3
        · exact (Real.strictAntiOn_cos
            ⟨hx_mem.1, by linarith [hx_mem.2, Real.pi_pos]⟩
            ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩ hlt).le
        · have heq : x = Real.pi / 3 := le_antisymm hx_mem.2 (not_lt.mp hlt)
          rw [heq]
      rw [Real.cos_pi_div_three] at hcos_ge
      linarith
  have h0_mem : (0 : ℝ) ∈ Set.Icc 0 (Real.pi / 3) := ⟨le_rfl, by linarith [Real.pi_pos]⟩
  have hle : f 0 ≤ f θ := hmono h0_mem ⟨h0, h1⟩ h0
  dsimp only [f] at hle
  rw [Real.sin_zero] at hle
  linarith

private lemma cos_ge_half_on_pi_div_three {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 3) :
    (1 / 2 : ℝ) ≤ Real.cos θ := by
  by_cases hlt : θ < Real.pi / 3
  · have h := Real.strictAntiOn_cos
      ⟨h0, by linarith [Real.pi_pos]⟩
      ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩ hlt
    rw [Real.cos_pi_div_three] at h
    exact h.le
  · have heq : θ = Real.pi / 3 := le_antisymm h1 (not_lt.mp hlt)
    rw [heq, Real.cos_pi_div_three]

private lemma twoOscPhaseGapDrift_eq {k θ : ℝ} (hk : 0 ≤ k) :
    twoOscPhaseGapDrift k θ = -2 * k * Real.sin θ := by
  unfold twoOscPhaseGapDrift twoOscCoupling twoOscState Spine.canonPhaseFlow Spine.unitState
    Spine.Kr
  simp only [Pi.zero_apply, zero_add, add_zero, NNReal.coe_one, mul_one,
    Fin.sum_univ_two, Fin.isValue, ne_eq, not_true_eq_false, ↓reduceIte,
    zero_ne_one, not_false_eq_true, one_ne_zero,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one,
    Real.coe_toNNReal k hk, NNReal.coe_zero, zero_mul, sub_self, sub_zero,
    ← Real.Angle.coe_sub, Real.Angle.sin_coe, zero_sub, Real.sin_neg]
  ring

private lemma recipTraj_succ (η lam τ : ℝ) (n : ℕ) (st : ℝ × ℝ) :
    recipTraj η lam τ (n + 1) st = recipStep η lam τ (recipTraj η lam τ n st) := by
  induction n generalizing st with
  | zero => rfl
  | succ m ih =>
      simp only [recipTraj]
      exact ih (recipStep η lam τ st)

private lemma clr_step_tenth_bounds {η θ k k₀ : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1 / 2)
    (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ Real.pi / 3)
    (hk0 : 0 < k₀) (hk1 : k₀ ≤ 1 / 10)
    (hlo : k₀ ≤ k) (hhi : k ≤ 5) :
    k₀ < k + Spine.clr η ((10 : ℝ)⁻¹) θ k ∧
    k + Spine.clr η ((10 : ℝ)⁻¹) θ k ≤ 5 ∧
    (k ≤ 1 / 4 → k < k + Spine.clr η ((10 : ℝ)⁻¹) θ k) := by
  have hk_pos : 0 < k := lt_of_lt_of_le hk0 hlo
  have ⟨hr0_pos, _, hr0_lt1⟩ := r0_bounds hk_pos
  have hcos_ge : (1 / 2 : ℝ) ≤ Real.cos θ := cos_ge_half_on_pi_div_three hθ0 hθ1
  have hcos_le : Real.cos θ ≤ 1 := Real.cos_le_one θ
  have hclr_eq : k + Spine.clr η ((10 : ℝ)⁻¹) θ k =
      (1 - η / 5) * k + η * (R0 k * Real.cos θ) := by
    unfold Spine.clr; ring
  have hupper : k + Spine.clr η ((10 : ℝ)⁻¹) θ k ≤ 5 := by
    rw [hclr_eq]
    have hprod : R0 k * Real.cos θ ≤ 1 := by nlinarith
    nlinarith
  have hgrow : k ≤ 1 / 4 → k < k + Spine.clr η ((10 : ℝ)⁻¹) θ k := by
    intro hle4
    have hr0_poly : (k / 2) * (1 - k ^ 2) < R0 k := r0_lower_poly hk_pos
    have h15 : (15 / 32 : ℝ) * k < R0 k := by
      have hsq : k ^ 2 ≤ (1 / 4 : ℝ) ^ 2 := by nlinarith
      nlinarith
    have hdrift : 0 < Spine.clr η ((10 : ℝ)⁻¹) θ k := by
      unfold Spine.clr
      have hterm : (1 / 5 : ℝ) * k < R0 k * Real.cos θ := by nlinarith
      have hdiff : 0 < R0 k * Real.cos θ - 2 * (10 : ℝ)⁻¹ * k := by linarith
      exact mul_pos hη0 hdiff
    linarith
  have hstrict_lo : k₀ < k + Spine.clr η ((10 : ℝ)⁻¹) θ k := by
    by_cases hle4 : k ≤ 1 / 4
    · exact lt_of_le_of_lt hlo (hgrow hle4)
    · have hgt4 : (1 / 4 : ℝ) < k := not_le.mp hle4
      rw [hclr_eq]
      have hprod_pos : 0 < η * (R0 k * Real.cos θ) := mul_pos hη0 (mul_pos hr0_pos (by linarith))
      nlinarith
  exact ⟨hstrict_lo, hupper, hgrow⟩

private lemma phase_map_strictMonoOn {τ k₀ : ℝ}
    (hτ0 : 0 < τ) (hτ1 : τ ≤ 1 / 12) (hk0 : 0 < k₀) (hk1 : k₀ ≤ 1 / 10) :
    StrictMonoOn (fun θ => θ - 2 * τ * k₀ * Real.sin θ) (Set.Icc 0 (Real.pi / 3)) := by
  let h : ℝ → ℝ := fun θ => θ - 2 * τ * k₀ * Real.sin θ
  have hd : ∀ θ : ℝ, HasDerivAt h (1 - 2 * τ * k₀ * Real.cos θ) θ := fun θ =>
    (hasDerivAt_id θ).sub ((Real.hasDerivAt_sin θ).const_mul (2 * τ * k₀))
  refine strictMonoOn_of_deriv_pos (convex_Icc 0 (Real.pi / 3)) ?_ ?_
  · exact fun θ _ => (hd θ).continuousAt.continuousWithinAt
  · intro θ _
    rw [(hd θ).deriv]
    have hcos : Real.cos θ ≤ 1 := Real.cos_le_one θ
    have hprod : 2 * τ * k₀ ≤ 1 / 60 := by nlinarith
    have hpos : 0 < 2 * τ * k₀ := by positivity
    nlinarith

private lemma multiBondStep_orth_comm {E r : ℕ} (η : ℝ) (lam : Fin E → ℝ)
    (R : Matrix (Fin r) (Fin r) ℝ) (hRRt : R * Rᵀ = 1)
    (ev : Fin E → (Fin r → ℝ) × (Fin r → ℝ))
    (k : Fin E → ℝ) (X : Matrix (Fin r) (Fin r) ℝ) :
    multiBondStep η lam (fun e => (Rᵀ *ᵥ (ev e).1, Rᵀ *ᵥ (ev e).2)) (k, conjOrth R X) =
      ((multiBondStep η lam ev (k, X)).1, conjOrth R (multiBondStep η lam ev (k, X)).2) := by
  have hdot : ∀ e : Fin E,
      dotProduct (Rᵀ *ᵥ (ev e).1) (Rᵀ *ᵥ (ev e).2) = dotProduct (ev e).1 (ev e).2 :=
    fun e => dotProduct_mulVec_transpose_orth R hRRt (ev e).1 (ev e).2
  have hvec : ∀ e : Fin E,
      Matrix.vecMulVec (Rᵀ *ᵥ (ev e).1) (Rᵀ *ᵥ (ev e).2) =
        conjOrth R (Matrix.vecMulVec (ev e).1 (ev e).2) := by
    intro e
    ext i j
    simp only [conjOrth, Matrix.vecMulVec_apply, Matrix.mul_apply, Matrix.transpose_apply,
      Matrix.mulVec, dotProduct]
    calc
      (∑ a : Fin r, R a i * (ev e).1 a) * ∑ b : Fin r, R b j * (ev e).2 b
          = ∑ b : Fin r, (∑ a : Fin r, R a i * (ev e).1 a) * (R b j * (ev e).2 b) := by
              rw [Finset.mul_sum]
      _ = ∑ b : Fin r, (∑ a : Fin r, R a i * ((ev e).1 a * (ev e).2 b)) * R b j := by
            refine Finset.sum_congr rfl fun b _ => ?_
            rw [Finset.sum_mul, Finset.sum_mul]
            refine Finset.sum_congr rfl fun a _ => by ring
  apply Prod.ext
  · funext e
    unfold multiBondStep
    simp only [hdot]
  · unfold multiBondStep
    simp only [hdot, hvec]
    unfold conjOrth
    simp only [Matrix.mul_add, Matrix.add_mul, Finset.mul_sum, Finset.sum_mul,
      Matrix.mul_smul, Matrix.smul_mul]

private lemma multiBondTraj_orth_comm {E r : ℕ} (η : ℝ) (lam : Fin E → ℝ)
    (R : Matrix (Fin r) (Fin r) ℝ) (hRRt : R * Rᵀ = 1)
    (es : List (Fin E → (Fin r → ℝ) × (Fin r → ℝ)))
    (k : Fin E → ℝ) (X : Matrix (Fin r) (Fin r) ℝ) :
    multiBondTraj η lam (es.map (fun ev e => (Rᵀ *ᵥ (ev e).1, Rᵀ *ᵥ (ev e).2))) (k, conjOrth R X) =
      ((multiBondTraj η lam es (k, X)).1, conjOrth R (multiBondTraj η lam es (k, X)).2) := by
  induction es generalizing k X with
  | nil => rfl
  | cons ev tl ih =>
      simp only [List.map_cons, multiBondTraj]
      rw [multiBondStep_orth_comm η lam R hRRt ev k X]
      exact ih (multiBondStep η lam ev (k, X)).1 (multiBondStep η lam ev (k, X)).2

private lemma multiBondTraj_frozen {E r : ℕ} (lam : Fin E → ℝ)
    (es : List (Fin E → (Fin r → ℝ) × (Fin r → ℝ)))
    (k : Fin E → ℝ) (X : Matrix (Fin r) (Fin r) ℝ) :
    multiBondTraj 0 lam es (k, X) = (k, X) := by
  induction es generalizing k X with
  | nil => rfl
  | cons ev tl ih =>
      simp only [multiBondTraj]
      have hstep : multiBondStep 0 lam ev (k, X) = (k, X) := by
        unfold multiBondStep Spine.clr
        simp
      rw [hstep]
      exact ih k X

end PrivateHelpers

/-! ## Section 2 — Family 1: Real-Valued & Full-`O(D)` Evidence-Gated Geometric Arbitration -/

section Family1

/-- **Theorem 1 (`fixed_blend_dual_obstruction`, `root := .mathematics`):**
Establishes the two complementary obstructions of any fixed linear blend
`arbReal w p l = (1 - w) * p + w * l`:
1. **Habit-Trap Obstruction:** Truth beats a stale prior habit (`arbReal w pH lH < arbReal w pT lT`)
   if and only if `(1 - w) * (pH - pT) < w * (lT - lH)`; hence whenever
   `(1 - w) * (pH - pT) ≥ w * (lT - lH)` the blend stays trapped (`arbReal w pT lT ≤ arbReal w pH lH`).
   Instantiated at `w = 12/100`: even when live evidence strongly favors truth (`lT - lH = 7`), a
   modest prior habit (`pH - pT = 1`) keeps the blend strictly trapped on the wrong habit.
2. **Empty-Memory Dilution Obstruction:** Whenever live memory is flat/uninformative (`lT = lH = u`),
   any fixed positive weight `0 < w` strictly shrinks a positive prior margin `pH < pT` by exact
   factor `1 - w`: `arbReal w pT u - arbReal w pH u = (1 - w) * (pT - pH) < pT - pH`. -/
theorem fixed_blend_dual_obstruction :
    (∀ w pH pT lH lT : ℝ,
      (arbReal w pH lH < arbReal w pT lT ↔ (1 - w) * (pH - pT) < w * (lT - lH)) ∧
      ((1 - w) * (pH - pT) ≥ w * (lT - lH) → arbReal w pT lT ≤ arbReal w pH lH)) ∧
    (arbReal (12 / 100) 0 7 < arbReal (12 / 100) 1 0) ∧
    (∀ w pT pH u : ℝ, 0 < w → pH < pT →
      arbReal w pT u - arbReal w pH u = (1 - w) * (pT - pH) ∧
      arbReal w pT u - arbReal w pH u < pT - pH) := by
  refine ⟨?_, ?_, ?_⟩
  · intro w pH pT lH lT
    refine ⟨?_, ?_⟩
    · unfold arbReal; constructor <;> intro h <;> linarith
    · intro h; unfold arbReal; linarith
  · unfold arbReal; norm_num
  · intro w pT pH u hw hlead
    have heq : arbReal w pT u - arbReal w pH u = (1 - w) * (pT - pH) := by
      unfold arbReal; ring
    have hdrop : 0 < w * (pT - pH) := mul_pos hw (by linarith)
    exact ⟨heq, by linarith⟩

/-- **Theorem 2 (`evidence_gated_arbitration_zero_harm_and_logOdds`, `root := .mathematics`):**
1. **Zero-Harm Endpoints & Uncapped Takeover:** For normalized coverage `c ∈ [0, 1]` and sharpness
   `s ∈ [0, 1]`, the evidence-gated weight `λ = c * s` lies in `[0, 1]`, collapses identically to
   the prior (`arbReal (0 * s) p l = p` and `arbReal (c * 0) p l = p`) on empty coverage or flat
   support, and reaches full live takeover (`arbReal (1 * 1) p l = l`) with no artificial ceiling.
2. **Exact Amari `e`-Geodesic (Log-Odds) Identity, Monotonicity & Separation vs. `12/100`:**
   For positive probabilities `Pt, Ph, Lt, Lh > 0` and any real weight `λ`,
   `log ((Pt^(1-λ) * Lt^λ) / (Ph^(1-λ) * Lh^λ)) = arbReal λ (log (Pt/Ph)) (log (Lt/Lh))`.
   Whenever `λ₁ < λ₂` and `dP < dL`, `arbReal λ₁ dP dL < arbReal λ₂ dP dL`, the sign flips positive
   iff `(1 - λ₁) * (-dP) < λ₁ * dL`, and at `dP = -1, dL = 4` the fixed cap `12/100` stays trapped
   (`< 0`) while adaptive weight `3/10` flips strictly positive (`> 0`).
3. **Full `O(D)` Frame Invariance (including `det(R) = -1` reflections) & Causal-Cut Readout:**
   For any `R : Matrix (Fin D) (Fin D) ℝ` with `Rᵀ * R = 1`, live bilinear logit margins
   `dotProduct zT f - dotProduct zH f` are strictly invariant under `(z, f) ↦ (R *ᵥ z, R *ᵥ f)`,
   and `readOnlyArbitrate` preserves parent state `s` identically while reducing cleanly under
   `cutPrior` (`l`, taking precedence when both flags are true) and `cutLive` (`p` when
   `cutPrior = false`). -/
theorem evidence_gated_arbitration_zero_harm_and_logOdds :
    (∀ c s p l : ℝ, 0 ≤ c → c ≤ 1 → 0 ≤ s → s ≤ 1 →
      0 ≤ c * s ∧ c * s ≤ 1 ∧
      arbReal (0 * s) p l = p ∧
      arbReal (c * 0) p l = p ∧
      arbReal (1 * 1) p l = l) ∧
    (∀ (lam Pt Ph Lt Lh : ℝ), 0 < Pt → 0 < Ph → 0 < Lt → 0 < Lh →
      Real.log ((Pt ^ (1 - lam) * Lt ^ lam) / (Ph ^ (1 - lam) * Lh ^ lam)) =
        arbReal lam (Real.log (Pt / Ph)) (Real.log (Lt / Lh))) ∧
    (∀ lam₁ lam₂ dP dL : ℝ, lam₁ < lam₂ → dP < dL →
      (0 < arbReal lam₁ dP dL ↔ (1 - lam₁) * (-dP) < lam₁ * dL) ∧
      arbReal lam₁ dP dL < arbReal lam₂ dP dL) ∧
    (arbReal (12 / 100) (-1) 4 < 0 ∧ 0 < arbReal (3 / 10) (-1) 4) ∧
    (∀ {D : ℕ} {S : Type} (R : Matrix (Fin D) (Fin D) ℝ), Rᵀ * R = 1 →
      ∀ (s : S) (cutPrior cutLive : Bool) (w p : ℝ) (z zT zH f : Fin D → ℝ),
        dotProduct (R *ᵥ zT) (R *ᵥ f) - dotProduct (R *ᵥ zH) (R *ᵥ f) =
          dotProduct zT f - dotProduct zH f ∧
        (readOnlyArbitrate s cutPrior cutLive w p (dotProduct z f)).1 = s ∧
        (readOnlyArbitrate s true cutLive w p (dotProduct z f)).2 = dotProduct z f ∧
        (readOnlyArbitrate s false true w p (dotProduct z f)).2 = p ∧
        (readOnlyArbitrate s cutPrior cutLive w p (dotProduct (R *ᵥ z) (R *ᵥ f))).2 =
          (readOnlyArbitrate s cutPrior cutLive w p (dotProduct z f)).2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro c s p l hc0 hc1 hs0 hs1
    refine ⟨mul_nonneg hc0 hs0, ?_, ?_, ?_, ?_⟩
    · nlinarith
    · unfold arbReal; ring
    · unfold arbReal; ring
    · unfold arbReal; ring
  · intro lam Pt Ph Lt Lh hPt hPh hLt hLh
    have hnum : 0 < Pt ^ (1 - lam) * Lt ^ lam :=
      mul_pos (Real.rpow_pos_of_pos hPt _) (Real.rpow_pos_of_pos hLt _)
    have hden : 0 < Ph ^ (1 - lam) * Lh ^ lam :=
      mul_pos (Real.rpow_pos_of_pos hPh _) (Real.rpow_pos_of_pos hLh _)
    rw [Real.log_div hnum.ne' hden.ne',
      Real.log_mul (Real.rpow_pos_of_pos hPt _).ne' (Real.rpow_pos_of_pos hLt _).ne',
      Real.log_mul (Real.rpow_pos_of_pos hPh _).ne' (Real.rpow_pos_of_pos hLh _).ne',
      Real.log_rpow hPt, Real.log_rpow hLt, Real.log_rpow hPh, Real.log_rpow hLh,
      Real.log_div hPt.ne' hPh.ne', Real.log_div hLt.ne' hLh.ne']
    unfold arbReal; ring
  · intro lam₁ lam₂ dP dL hlam hd
    refine ⟨?_, arbReal_strictMono_w hlam hd⟩
    unfold arbReal; constructor <;> intro h <;> linarith
  · unfold arbReal; constructor <;> norm_num
  · intro D S R hRtR s cutPrior cutLive w p z zT zH f
    refine ⟨?_, ?_, rfl, rfl, ?_⟩
    · rw [dotProduct_mulVec_orth R hRtR zT f, dotProduct_mulVec_orth R hRtR zH f]
    · unfold readOnlyArbitrate
      split_ifs <;> rfl
    · rw [dotProduct_mulVec_orth R hRtR z f]

/-- **Theorem 3 (`quadratic_loss_dominance_and_precision_optimum`, `root := .mathematics`):**
1. **Exact Squared-Error Identity & Straddle Zero-Error Equilibrium:**
   For arbitrary prior residual `eP`, live residual `eL`, and weight `w`:
   `eP² - (arbReal w eP eL)² = w * (2 * eP * (eP - eL) - w * (eP - eL)²)`.
   Whenever prior and live errors straddle truth (`eP * eL < 0`), the interior weight
   `w* = |eP| / (|eP| + |eL|) ∈ (0, 1)` attains exact zero error (`arbReal w* eP eL = 0`),
   strictly beating both `eP²` and `eL²`.
2. **Global Two-Regime Optimality Over All Real Weights:**
   Across a complementary two-regime mixture (weight `α > 0` familiar/static-correct with live error
   `dL > 0`; weight `β > 0` novel/live-correct with prior error `dP > 0`), the expected squared loss
   `L(w) = α * (w * dL)² + β * ((1 - w) * dP)²` has exact square-completed decomposition around
   `w_opt = (β * dP²) / (α * dL² + β * dP²) ∈ (0, 1)`:
   `L(w) = L(w_opt) + (α * dL² + β * dP²) * (w - w_opt)²`,
   making `w_opt` the unique global minimizer over ALL `w ∈ ℝ` and strictly beating both pure static
   prior (`w = 0`) and pure live (`w = 1`) unconditionally. -/
theorem quadratic_loss_dominance_and_precision_optimum :
    (∀ w eP eL : ℝ,
      eP ^ 2 - (arbReal w eP eL) ^ 2 = w * (2 * eP * (eP - eL) - w * (eP - eL) ^ 2)) ∧
    (∀ eP eL : ℝ, eP * eL < 0 →
      let wStar := |eP| / (|eP| + |eL|)
      0 < wStar ∧ wStar < 1 ∧
      arbReal wStar eP eL = 0 ∧
      (arbReal wStar eP eL) ^ 2 < eP ^ 2 ∧
      (arbReal wStar eP eL) ^ 2 < eL ^ 2) ∧
    (∀ α β dP dL : ℝ, 0 < α → 0 < β → 0 < dP → 0 < dL →
      let L : ℝ → ℝ := fun w => α * (w * dL) ^ 2 + β * ((1 - w) * dP) ^ 2
      let wOpt := (β * dP ^ 2) / (α * dL ^ 2 + β * dP ^ 2)
      0 < wOpt ∧ wOpt < 1 ∧
      (∀ w : ℝ, L w = L wOpt + (α * dL ^ 2 + β * dP ^ 2) * (w - wOpt) ^ 2) ∧
      (∀ w : ℝ, L wOpt ≤ L w ∧ (L w = L wOpt ↔ w = wOpt)) ∧
      L wOpt < L 0 ∧ L wOpt < L 1) := by
  refine ⟨?_, ?_, ?_⟩
  · intro w eP eL; unfold arbReal; ring
  · intro eP eL hstr
    dsimp only
    have hpne : eP ≠ 0 := by intro h; rw [h, zero_mul] at hstr; exact lt_irrefl 0 hstr
    have hlne : eL ≠ 0 := by intro h; rw [h, mul_zero] at hstr; exact lt_irrefl 0 hstr
    have haP : 0 < |eP| := abs_pos.mpr hpne
    have haL : 0 < |eL| := abs_pos.mpr hlne
    have hden : 0 < |eP| + |eL| := by linarith
    have hw0 : 0 < |eP| / (|eP| + |eL|) := div_pos haP hden
    have hw1 : |eP| / (|eP| + |eL|) < 1 := (div_lt_one hden).mpr (by linarith)
    have hzero : arbReal (|eP| / (|eP| + |eL|)) eP eL = 0 := by
      unfold arbReal
      have h1 : 1 - |eP| / (|eP| + |eL|) = |eL| / (|eP| + |eL|) := by
        field_simp [hden.ne']; ring
      rw [h1]
      have hnum : |eL| * eP + |eP| * eL = 0 := by
        rcases lt_or_gt_of_ne hpne with hpn | hpp
        · have hlp : 0 < eL := by nlinarith
          rw [abs_of_neg hpn, abs_of_pos hlp]; ring
        · have hln : eL < 0 := by nlinarith
          rw [abs_of_pos hpp, abs_of_neg hln]; ring
      calc
        |eL| / (|eP| + |eL|) * eP + |eP| / (|eP| + |eL|) * eL
            = (|eL| * eP + |eP| * eL) / (|eP| + |eL|) := by ring
        _ = 0 := by rw [hnum, zero_div]
    refine ⟨hw0, hw1, hzero, ?_, ?_⟩
    · rw [hzero, sq, mul_zero]; exact sq_pos_of_ne_zero hpne
    · rw [hzero, sq, mul_zero]; exact sq_pos_of_ne_zero hlne
  · intro α β dP dL hα hβ hP hL
    dsimp only
    set A : ℝ := α * dL ^ 2
    set B : ℝ := β * dP ^ 2
    have hA : 0 < A := mul_pos hα (sq_pos_of_pos hL)
    have hB : 0 < B := mul_pos hβ (sq_pos_of_pos hP)
    have hAB : 0 < A + B := by linarith
    have hw0 : 0 < B / (A + B) := div_pos hB hAB
    have hw1 : B / (A + B) < 1 := (div_lt_one hAB).mpr (by linarith)
    have hdecomp : ∀ w : ℝ,
        α * (w * dL) ^ 2 + β * ((1 - w) * dP) ^ 2 =
          (α * ((B / (A + B)) * dL) ^ 2 + β * ((1 - B / (A + B)) * dP) ^ 2) +
            (A + B) * (w - B / (A + B)) ^ 2 := by
      intro w
      have hne : A + B ≠ 0 := hAB.ne'
      have hL_rew : ∀ x : ℝ, α * (x * dL) ^ 2 + β * ((1 - x) * dP) ^ 2 =
          A * x ^ 2 + B * (1 - x) ^ 2 := fun x => by dsimp only [A, B]; ring
      rw [hL_rew w, hL_rew (B / (A + B))]
      field_simp [hne]
      ring
    have hopt : ∀ w : ℝ,
        (α * ((B / (A + B)) * dL) ^ 2 + β * ((1 - B / (A + B)) * dP) ^ 2 ≤
          α * (w * dL) ^ 2 + β * ((1 - w) * dP) ^ 2) ∧
        (α * (w * dL) ^ 2 + β * ((1 - w) * dP) ^ 2 =
          α * ((B / (A + B)) * dL) ^ 2 + β * ((1 - B / (A + B)) * dP) ^ 2 ↔
          w = B / (A + B)) := by
      intro w
      rw [hdecomp w]
      constructor
      · have hsq : 0 ≤ (A + B) * (w - B / (A + B)) ^ 2 := mul_nonneg hAB.le (sq_nonneg _)
        linarith
      · constructor
        · intro heq
          have hsq0 : (A + B) * (w - B / (A + B)) ^ 2 = 0 := by linarith
          have hzero : (w - B / (A + B)) ^ 2 = 0 :=
            (mul_eq_zero.mp hsq0).resolve_left hAB.ne'
          exact sub_eq_zero.mp (sq_eq_zero_iff.mp hzero)
        · intro hw; rw [hw, sub_self]; ring
    have hbeat0 :
        α * ((B / (A + B)) * dL) ^ 2 + β * ((1 - B / (A + B)) * dP) ^ 2 <
          α * (0 * dL) ^ 2 + β * ((1 - 0) * dP) ^ 2 := by
      rw [hdecomp 0]
      have hpos : 0 < (A + B) * (0 - B / (A + B)) ^ 2 :=
        mul_pos hAB (sq_pos_of_ne_zero (by linarith))
      linarith
    have hbeat1 :
        α * ((B / (A + B)) * dL) ^ 2 + β * ((1 - B / (A + B)) * dP) ^ 2 <
          α * (1 * dL) ^ 2 + β * ((1 - 1) * dP) ^ 2 := by
      rw [hdecomp 1]
      have hpos : 0 < (A + B) * (1 - B / (A + B)) ^ 2 :=
        mul_pos hAB (sq_pos_of_ne_zero (by linarith))
      linarith
    exact ⟨hw0, hw1, hdecomp, hopt, hbeat0, hbeat1⟩

end Family1

/-! ## Section 3 — Family 2: Living `Spine.clr` Bond-Gated Arbitration (`dK/dt ≠ 0`) -/

section Family2

/-- **Theorem 4 (`living_clr_bond_gated_arbitration_escape_and_dissolution`,
`root := .rooted`, `spine_law_strict`):**
Connects prior-vs-live arbitration directly to Foundation's living `Spine.clr` law via the
normalized bond gate `bondGate κ k = k / (k + κ)`:
1. **Zero-Harm Quiet Bond & Frozen-Lattice Control (`η = 0`):** At initial bond `k = 0`, the gate
   is identically zero (`arbReal = p`), and at `η = 0` (`dK/dt = 0`) the bond trajectory stays
   frozen identically (`clrBondTraj 0 lam θ n k₀ = k₀`).
2. **Monotone Living Shift Under Positive `Spine.clr` Drift:** Whenever `κ > 0`, `k ≥ 0`,
   `0 < Spine.clr η lam θ k`, and live evidence exceeds the prior (`dP < dL`), a single living
   `Spine.clr` step strictly increases the arbitrated log-odds toward truth.
3. **Concrete Living Habit-Trap Escape vs. Frozen Baseline (`λ = 1/5`, i.e., `r_CLR = 5 > 4`,
   `k₀ = 1/10`, `η = 1/2`, `κ = 1/10`, `dP = -41`, `dL = 40`, aligned `θ = 0`):**
   The frozen `η = 0` control stays trapped at `-1/2 < 0` for all `n : ℕ`, whereas 1 living
   `Spine.clr` step grows the bond past the exact takeover threshold and flips the arbitrated
   score strictly positive (`> 0`).
4. **Reversible Living Dissolution Back to Prior Under Anti-Aligned Evidence (`θ = π`, `λ = 1/5`,
   `η = 1/2`, any `k₀ > 0`, any `κ > 0`):**
   Every step strictly shrinks the bond while preserving positivity (`0 < k_n ≤ (4/5)^n * k₀`),
   driving the arbitrated prediction back to the prior `p` (`Tendsto ... atTop (nhds p)`) without
   any manual reset, whereas the frozen `η = 0` control remains stuck at its initial blend. -/
theorem living_clr_bond_gated_arbitration_escape_and_dissolution :
    (∀ η lam θ p l κ : ℝ, 0 < κ →
      arbReal (bondGate κ (clrBondTraj η lam θ 0 0)) p l = p) ∧
    (∀ lam θ : ℝ, ∀ n : ℕ, ∀ k₀ : ℝ,
      clrBondTraj 0 lam θ n k₀ = k₀) ∧
    (∀ η lam θ k κ dP dL : ℝ,
      0 < κ → 0 ≤ k → 0 < Spine.clr η lam θ k → dP < dL →
      arbReal (bondGate κ k) dP dL < arbReal (bondGate κ (clrBondStep η lam θ k)) dP dL) ∧
    ((∀ n : ℕ,
      arbReal (bondGate (1 / 10) (clrBondTraj 0 ((5 : ℝ)⁻¹) 0 n (1 / 10))) (-41) 40 = -1 / 2) ∧
      0 < arbReal (bondGate (1 / 10) (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) 0 1 (1 / 10))) (-41) 40) ∧
    (∀ k₀ κ p l : ℝ, 0 < k₀ → 0 < κ →
      (∀ n : ℕ,
        0 < clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀ ∧
        clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀ ≤ (4 / 5 : ℝ) ^ n * k₀) ∧
      Filter.Tendsto
        (fun n => arbReal (bondGate κ (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀)) p l)
        Filter.atTop (nhds p)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro η lam θ p l κ _
    simp only [clrBondTraj, bondGate_zero]
    unfold arbReal; ring
  · exact clrBondTraj_frozen
  · intro η lam θ k κ dP dL hκ hk hclr hdl
    have hlt : k < clrBondStep η lam θ k := by unfold clrBondStep; linarith
    exact arbReal_strictMono_w (bondGate_strictMono hκ hk hlt) hdl
  · refine ⟨?_, ?_⟩
    · intro n
      rw [clrBondTraj_frozen]
      unfold arbReal bondGate; norm_num
    · have hstep_eq : clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) 0 1 (1 / 10) =
          (1 / 10 : ℝ) + Spine.clr (1 / 2) ((5 : ℝ)⁻¹) 0 (1 / 10) := rfl
      rw [hstep_eq]
      have hclr := clr_aligned_fifth_at_tenth
      set k₁ : ℝ := (1 / 10 : ℝ) + Spine.clr (1 / 2) ((5 : ℝ)⁻¹) 0 (1 / 10)
      have hk1_gt : (419 / 4000 : ℝ) < k₁ := by dsimp only [k₁]; linarith
      have hden : 0 < k₁ + 1 / 10 := by linarith
      unfold arbReal bondGate
      have hrew : (1 - k₁ / (k₁ + 1 / 10)) * (-41) + k₁ / (k₁ + 1 / 10) * 40 =
          ((1 / 10 : ℝ) * (-41) + k₁ * 40) / (k₁ + 1 / 10) := by
        field_simp [hden.ne']; ring
      rw [hrew]
      exact div_pos (by linarith) hden
  · intro k₀ κ p l hk₀ hκ
    have hgeom : ∀ n : ℕ,
        0 < clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀ ∧
        clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀ ≤ (4 / 5 : ℝ) ^ n * k₀ := by
      intro n
      induction n with
      | zero =>
          simp only [clrBondTraj, pow_zero, one_mul]
          exact ⟨hk₀, le_rfl⟩
      | succ m ih =>
          rw [clrBondTraj_succ]
          set km := clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi m k₀
          have ⟨hkm_pos, hkm_le⟩ := ih
          have ⟨hr0_pos, hr0_ltk, _⟩ := r0_bounds hkm_pos
          have hstep : clrBondStep (1 / 2) ((5 : ℝ)⁻¹) Real.pi km =
              (4 / 5 : ℝ) * km - (1 / 2 : ℝ) * R0 km := by
            unfold clrBondStep Spine.clr
            rw [Real.cos_pi]; ring
          rw [hstep]
          refine ⟨by linarith, ?_⟩
          calc
            (4 / 5 : ℝ) * km - (1 / 2 : ℝ) * R0 km ≤ (4 / 5 : ℝ) * km := by linarith
            _ ≤ (4 / 5 : ℝ) * ((4 / 5 : ℝ) ^ m * k₀) := by nlinarith
            _ = (4 / 5 : ℝ) ^ (m + 1) * k₀ := by rw [pow_succ']; ring
    have hw_tendsto : Filter.Tendsto
        (fun n => bondGate κ (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀))
        Filter.atTop (nhds 0) := by
      have hpow : Filter.Tendsto (fun n : ℕ => (4 / 5 : ℝ) ^ n * (k₀ / κ))
          Filter.atTop (nhds 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num : (4 / 5 : ℝ) < 1)).mul_const (k₀ / κ)
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hpow ?_ ?_
      · intro n
        exact bondGate_nonneg hκ (hgeom n).1.le
      · intro n
        calc
          bondGate κ (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀)
              ≤ clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀ / κ :=
                bondGate_le_div hκ (hgeom n).1.le
          _ ≤ ((4 / 5 : ℝ) ^ n * k₀) / κ := div_le_div_of_nonneg_right (hgeom n).2 hκ.le
          _ = (4 / 5 : ℝ) ^ n * (k₀ / κ) := by ring
    have harb_tendsto : Filter.Tendsto
        (fun n => arbReal (bondGate κ (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀)) p l)
        Filter.atTop (nhds p) := by
      have h1 : Filter.Tendsto
          (fun n => (1 - bondGate κ (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀)) * p +
            bondGate κ (clrBondTraj (1 / 2) ((5 : ℝ)⁻¹) Real.pi n k₀) * l)
          Filter.atTop (nhds ((1 - 0) * p + 0 * l)) :=
        ((tendsto_const_nhds.sub hw_tendsto).mul_const p).add (hw_tendsto.mul_const l)
      simpa [arbReal] using h1
    exact ⟨hgeom, harb_tendsto⟩

end Family2

/-! ## Section 4 — Family 3: Continuous Interval Spine Ascent & Discrete Two-Way Reciprocal Lock -/

section Family3

/-- **Theorem 5 (`interval_reciprocal_spine_ascent_and_frozen_separation`,
`root := .rooted`, `spine_law_strict`):**
Lifts `JointCoherenceAscent.joint_coherence_ascent_on_interval` directly onto Foundation's
`Spine.energy`, `Spine.phaseDrift`, and `Spine.clr` over any finite `BondGraph n m` on `[0, T]`:
1. **Discharged Interval Positivity & Exact Spine Capital Velocity:** Given positive initial bonds
   `∀ e, 0 < k 0 e`, every bond stays strictly positive on `[0, T]` with explicit lower envelope
   `(k 0 e : ℝ) * exp (-(η * (1 + 2 / r)) * t) ≤ (k t e : ℝ)`, and the spine free coherence
   capital `𝒞_spine(s) = -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ clrCost r (k s e)`
   has exact nonnegative derivative
   `∑ i, (Spine.phaseDrift ... i)² + ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - cos Δφ_e)²`.
2. **Global Interval Monotonicity:** `𝒞_spine` is monotonically nondecreasing across `[0, T]`.
3. **Strict Living-vs-Frozen Instantaneous Ascent-Rate Advantage:** At every `t ∈ [0, T]`
   (meaningfully nonempty when `0 ≤ T`), the living reciprocal spine velocity `deriv 𝒞_spine t`
   is at least the frozen-bond (`η = 0`) phase-only velocity `∑ i, (Spine.phaseDrift ... i)²`
   evaluated at the same state `(φ t, k t)`, and is **strictly greater** whenever `0 < η` and at
   least one bond is off CLR equilibrium (`Spine.clr η r⁻¹ Δφ_e (k t e) ≠ 0`). -/
theorem interval_reciprocal_spine_ascent_and_frozen_separation
    {n m : ℕ} (g : BondGraph n m) (η r T : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal)
    (h0 : ∀ e, 0 < k 0 e)
    (hφ : ∀ s ∈ Set.Icc 0 T, ∀ i,
      HasDerivAt (fun s' => φ s' i) (Spine.phaseDrift (bondCoupling g (k s)) (unitState (φ s)) i) s)
    (hk : ∀ s ∈ Set.Icc 0 T, ∀ e,
      HasDerivAt (fun s' => (k s' e : ℝ)) (Spine.clr η r⁻¹ (bondDiff g (φ s) e) (k s e)) s) :
    (∀ t ∈ Set.Icc 0 T,
      (∀ e, 0 < k t e ∧ (k 0 e : ℝ) * Real.exp (-(η * (1 + 2 / r)) * t) ≤ (k t e : ℝ)) ∧
      HasDerivAt
        (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e))
        (∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 +
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2)
        t) ∧
    MonotoneOn
      (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e))
      (Set.Icc 0 T) ∧
    (∀ t ∈ Set.Icc 0 T,
      ∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 ≤
        deriv (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e)) t ∧
      (0 < η → (∃ e, Spine.clr η r⁻¹ (bondDiff g (φ t) e) (k t e) ≠ 0) →
        ∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 <
          deriv (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e)) t)) := by
  let kr : ℝ → Fin m → ℝ := fun s e => (k s e : ℝ)
  have hφ' : ∀ s ∈ Set.Icc 0 T, ∀ i,
      HasDerivAt (fun s' => φ s' i) (-phaseGrad g (φ s) (kr s) i) s := fun s hs i => by
    have h := hφ s hs i
    rwa [phaseDrift_unit_eq_neg_phaseGrad] at h
  have hk' : ∀ s ∈ Set.Icc 0 T, ∀ e,
      HasDerivAt (fun s' => kr s' e) (clrDrift η r (Real.cos (bondDiff g (φ s) e)) (kr s e)) s :=
    fun s hs e => by
      have h := hk s hs e
      rw [clr_eq_clrDrift, one_div, inv_inv] at h
      exact h
  have hpos_bar : ∀ t ∈ Set.Icc 0 T, ∀ e,
      0 < k t e ∧ (k 0 e : ℝ) * Real.exp (-(η * (1 + 2 / r)) * t) ≤ (k t e : ℝ) := by
    intro t ht e
    have hb := clr_coupling_pos η r T hη (fun s => Real.cos (bondDiff g (φ s) e))
      (fun s => kr s e) (fun _ _ => Real.abs_cos_le_one _) (fun s hs => hk' s hs e)
      (NNReal.coe_pos.mpr (h0 e)) t ht
    exact ⟨NNReal.coe_pos.mp hb.1, hb.2⟩
  have hfun_eq :
      (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e)) =
      fun s => freeCapital g r (φ s) (kr s) := by
    funext s
    exact (freeCapital_eq_spine g r (k s) (φ s)).symm
  have hderiv_at : ∀ t ∈ Set.Icc 0 T,
      HasDerivAt
        (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e))
        (∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 +
          ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2)
        t := by
    intro t ht
    rw [hfun_eq]
    have hasc := (joint_coherence_ascent g η r hη hr φ kr t
      (fun e => NNReal.coe_pos.mpr (hpos_bar t ht e).1) (hφ' t ht) (hk' t ht)).1
    convert hasc using 1
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [phaseDrift_unit_eq_neg_phaseGrad, neg_sq]
  have hmono : MonotoneOn
      (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e))
      (Set.Icc 0 T) := by
    rw [hfun_eq]
    exact (joint_coherence_ascent_on_interval g η r T hη hr φ kr
      (fun e => NNReal.coe_pos.mpr (h0 e)) hφ' hk').2
  refine ⟨fun t ht => ⟨hpos_bar t ht, hderiv_at t ht⟩, hmono, ?_⟩
  intro t ht
  rw [(hderiv_at t ht).deriv]
  have hterm_nn : ∀ e : Fin m,
      0 ≤ clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    fun e => mul_nonneg (clrMobility_nonneg η _ hη (NNReal.coe_pos.mpr (hpos_bar t ht e).1))
      (sq_nonneg _)
  have hsum_nn :
      0 ≤ ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    Finset.sum_nonneg fun e _ => hterm_nn e
  refine ⟨by linarith, ?_⟩
  rintro hη_pos ⟨e₀, he₀⟩
  have hke₀ : 0 < (k t e₀ : ℝ) := NNReal.coe_pos.mpr (hpos_bar t ht e₀).1
  have hclr_mob : Spine.clr η r⁻¹ (bondDiff g (φ t) e₀) (k t e₀) =
      -(clrMobility η (k t e₀)) * (clrCostSlope r (k t e₀) - Real.cos (bondDiff g (φ t) e₀)) := by
    rw [clr_eq_clrDrift, one_div, inv_inv]
    exact clrDrift_eq_mobility_form η r (Real.cos (bondDiff g (φ t) e₀)) (k t e₀) hke₀ hr
  have hdiff_ne : clrCostSlope r (k t e₀) - Real.cos (bondDiff g (φ t) e₀) ≠ 0 := by
    intro hzero
    rw [hzero, mul_zero] at hclr_mob
    exact he₀ hclr_mob
  have hmob_pos : 0 < clrMobility η (k t e₀) :=
    mul_pos hη_pos (div_pos (I1_pos _ hke₀) (I0_pos _))
  have hsingle_pos :
      0 < clrMobility η (k t e₀) * (clrCostSlope r (k t e₀) - Real.cos (bondDiff g (φ t) e₀)) ^ 2 :=
    mul_pos hmob_pos (sq_pos_of_ne_zero hdiff_ne)
  have hsum_pos :
      0 < ∑ e, clrMobility η (k t e) * (clrCostSlope r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
    lt_of_lt_of_le hsingle_pos
      (Finset.single_le_sum (fun e _ => hterm_nn e) (Finset.mem_univ e₀))
  linarith

/-- **Theorem 6 (`discrete_reciprocal_phase_bond_lock_and_two_way_separation`,
`root := .rooted`, `spine_law_strict`):**
Closes the discrete two-way reciprocal `k ↔ θ` feedback loop directly on `Spine.canonPhaseFlow`
and `Spine.clr` for a zero-detuning 2-oscillator link at `lam = 1/10` (`r_CLR = 10 > 4`),
`0 < η ≤ 1/2`, `0 < τ ≤ 1/12`, `0 < θ₀ ≤ π/3`, and `0 < k₀ ≤ 1/10`:
1. **Exact `Spine.canonPhaseFlow` Rooting:** `twoOscPhaseGapDrift k θ = -2 * k * Real.sin θ` for
   all `k ≥ 0`.
2. **All-Time Positive Invariant Bond Persistence & Exponential Phase Lock:**
   For every `n : ℕ`: `0 < θ_n ≤ (1 - τ k₀)^n * θ₀` (with `0 < 1 - τ k₀ < 1`),
   `k₀ ≤ k_n ≤ 5`, `θ_{n+1} < θ_n`, `k₀ < k_{n+1}`, and `θ_n → 0` as `n → ∞`.
3. **Exact Frozen-Control Baselines:** The frozen-bond control (`η = 0`) holds `k_n ≡ k₀` and the
   frozen-phase control (`τ = 0`) holds `θ_n ≡ θ₀` for all `n : ℕ`.
4. **All-Time (`∀ n ≥ 2`) Two-Way Strict Causal Separation:**
   - **`k → θ` (bond-to-phase feedback strictly active):** `θ_n^{live} < θ_n^{frozen-bond}`;
   - **`θ → k` (phase-to-bond feedback strictly active):** `k_n^{frozen-phase} < k_n^{live}`. -/
theorem discrete_reciprocal_phase_bond_lock_and_two_way_separation
    (η τ θ₀ k₀ : ℝ)
    (hη0 : 0 < η) (hη1 : η ≤ 1 / 2)
    (hτ0 : 0 < τ) (hτ1 : τ ≤ 1 / 12)
    (hθ0 : 0 < θ₀) (hθ1 : θ₀ ≤ Real.pi / 3)
    (hk0 : 0 < k₀) (hk1 : k₀ ≤ 1 / 10) :
    (∀ k θ : ℝ, 0 ≤ k → twoOscPhaseGapDrift k θ = -2 * k * Real.sin θ) ∧
    (let live := fun n => recipTraj η ((10 : ℝ)⁻¹) τ n (θ₀, k₀)
     (0 < 1 - τ * k₀ ∧ 1 - τ * k₀ < 1) ∧
     (∀ n : ℕ,
       0 < (live n).1 ∧ (live n).1 ≤ (1 - τ * k₀) ^ n * θ₀ ∧
       k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 ∧
       (live (n + 1)).1 < (live n).1 ∧
       k₀ < (live (n + 1)).2) ∧
     Filter.Tendsto (fun n => (live n).1) Filter.atTop (nhds 0)) ∧
    (∀ n : ℕ,
      (recipTraj 0 ((10 : ℝ)⁻¹) τ n (θ₀, k₀)).2 = k₀ ∧
      (recipTraj η ((10 : ℝ)⁻¹) 0 n (θ₀, k₀)).1 = θ₀) ∧
    (∀ n : ℕ, 2 ≤ n →
      (recipTraj η ((10 : ℝ)⁻¹) τ n (θ₀, k₀)).1 <
        (recipTraj 0 ((10 : ℝ)⁻¹) τ n (θ₀, k₀)).1 ∧
      (recipTraj η ((10 : ℝ)⁻¹) 0 n (θ₀, k₀)).2 <
        (recipTraj η ((10 : ℝ)⁻¹) τ n (θ₀, k₀)).2) := by
  set lam : ℝ := (10 : ℝ)⁻¹
  let live : ℕ → ℝ × ℝ := fun n => recipTraj η lam τ n (θ₀, k₀)
  let fb : ℕ → ℝ × ℝ := fun n => recipTraj 0 lam τ n (θ₀, k₀)
  let fp : ℕ → ℝ × ℝ := fun n => recipTraj η lam 0 n (θ₀, k₀)
  have hτk_le : τ * k₀ ≤ 1 / 120 := by
    have h := mul_le_mul hτ1 hk1 hk0.le (by norm_num)
    linarith
  have hc0 : 0 < 1 - τ * k₀ := by linarith
  have hc1 : 1 - τ * k₀ < 1 := by
    have h := mul_pos hτ0 hk0
    linarith
  -- Step 1: Invariant bounds for `live`
  have hlive_inv : ∀ n : ℕ,
      0 < (live n).1 ∧ (live n).1 ≤ (1 - τ * k₀) ^ n * θ₀ ∧
      k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 := by
    intro n
    induction n with
    | zero =>
        simp only [live, recipTraj, pow_zero, one_mul]
        exact ⟨hθ0, le_rfl, le_rfl, by linarith⟩
    | succ m ih =>
        have ⟨hθm_pos, hθm_exp, hkm_lo, hkm_hi⟩ := ih
        have hpow_le1 : (1 - τ * k₀) ^ m ≤ 1 := pow_le_one₀ hc0.le hc1.le
        have hθm_le : (live m).1 ≤ θ₀ :=
          le_trans hθm_exp (by simpa using mul_le_mul_of_nonneg_right hpow_le1 hθ0.le)
        have hθm_pi3 : (live m).1 ≤ Real.pi / 3 := le_trans hθm_le hθ1
        have hkm_pos : 0 < (live m).2 := lt_of_lt_of_le hk0 hkm_lo
        have hsin_pos : 0 < Real.sin (live m).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθm_pos (by linarith [Real.pi_pos])
        have hsin_le : Real.sin (live m).1 ≤ (live m).1 := Real.sin_le hθm_pos.le
        have hsin_ge : (1 / 2 : ℝ) * (live m).1 ≤ Real.sin (live m).1 :=
          sin_ge_half_on_pi_div_three hθm_pos.le hθm_pi3
        have hstep_θ : (live (m + 1)).1 =
            (live m).1 - 2 * τ * (live m).2 * Real.sin (live m).1 := by
          dsimp only [live]
          rw [recipTraj_succ]
          unfold recipStep
          rw [twoOscPhaseGapDrift_eq hkm_pos.le]; ring
        have hstep_k : (live (m + 1)).2 =
            (live m).2 + Spine.clr η lam (live m).1 (live m).2 := by
          dsimp only [live]; rw [recipTraj_succ]; rfl
        have hθ_next_pos : 0 < (live (m + 1)).1 := by
          rw [hstep_θ]
          have h2tk : 2 * τ * (live m).2 ≤ 5 / 6 := by
            have h := mul_le_mul (show 2 * τ ≤ 1 / 6 by linarith) hkm_hi hkm_pos.le (by norm_num)
            linarith
          have hprod_le : 2 * τ * (live m).2 * Real.sin (live m).1 ≤ (5 / 6 : ℝ) * (live m).1 :=
            mul_le_mul h2tk hsin_le hsin_pos.le (by norm_num)
          linarith
        have hθ_next_exp : (live (m + 1)).1 ≤ (1 - τ * k₀) ^ (m + 1) * θ₀ := by
          rw [hstep_θ, pow_succ']
          have htk : τ * k₀ ≤ τ * (live m).2 := mul_le_mul_of_nonneg_left hkm_lo hτ0.le
          have hprod : τ * k₀ * (live m).1 ≤ 2 * τ * (live m).2 * Real.sin (live m).1 := by
            have h1 : τ * k₀ * (live m).1 ≤ τ * (live m).2 * (live m).1 :=
              mul_le_mul_of_nonneg_right htk hθm_pos.le
            have h2 : τ * (live m).2 * (live m).1 ≤ 2 * τ * (live m).2 * Real.sin (live m).1 := by
              have h := mul_le_mul_of_nonneg_left hsin_ge (show 0 ≤ 2 * (τ * (live m).2) by positivity)
              linarith
            linarith
          have h1 : (live m).1 - 2 * τ * (live m).2 * Real.sin (live m).1 ≤
              (1 - τ * k₀) * (live m).1 := by linarith
          have h2 : (1 - τ * k₀) * (live m).1 ≤ (1 - τ * k₀) * ((1 - τ * k₀) ^ m * θ₀) :=
            mul_le_mul_of_nonneg_left hθm_exp hc0.le
          linarith
        have hclr_b := clr_step_tenth_bounds hη0 hη1 hθm_pos.le hθm_pi3 hk0 hk1 hkm_lo hkm_hi
        rw [← hstep_k] at hclr_b
        exact ⟨hθ_next_pos, hθ_next_exp, hclr_b.1.le, hclr_b.2.1⟩
  -- Step 2: Strict one-step monotonicity of θ and strict lower bound k_{n+1} > k₀
  have hlive_strict : ∀ n : ℕ,
      (live (n + 1)).1 < (live n).1 ∧ k₀ < (live (n + 1)).2 := by
    intro n
    have ⟨hθn_pos, hθn_exp, hkn_lo, hkn_hi⟩ := hlive_inv n
    have hpow_le1 : (1 - τ * k₀) ^ n ≤ 1 := pow_le_one₀ hc0.le hc1.le
    have hθn_pi3 : (live n).1 ≤ Real.pi / 3 :=
      le_trans (le_trans hθn_exp (by simpa using mul_le_mul_of_nonneg_right hpow_le1 hθ0.le)) hθ1
    have hkn_pos : 0 < (live n).2 := lt_of_lt_of_le hk0 hkn_lo
    have hsin_pos : 0 < Real.sin (live n).1 :=
      Real.sin_pos_of_pos_of_lt_pi hθn_pos (by linarith [Real.pi_pos])
    have hstep_θ : (live (n + 1)).1 =
        (live n).1 - 2 * τ * (live n).2 * Real.sin (live n).1 := by
      dsimp only [live]; rw [recipTraj_succ]; unfold recipStep
      rw [twoOscPhaseGapDrift_eq hkn_pos.le]; ring
    have hstep_k : (live (n + 1)).2 =
        (live n).2 + Spine.clr η lam (live n).1 (live n).2 := by
      dsimp only [live]; rw [recipTraj_succ]; rfl
    have hclr_b := clr_step_tenth_bounds hη0 hη1 hθn_pos.le hθn_pi3 hk0 hk1 hkn_lo hkn_hi
    refine ⟨?_, ?_⟩
    · rw [hstep_θ]; have : 0 < 2 * τ * (live n).2 * Real.sin (live n).1 := by positivity
      linarith
    · rw [hstep_k]; exact hclr_b.1
  -- Step 3: Exponential convergence θ_n → 0
  have hlive_tendsto : Filter.Tendsto (fun n => (live n).1) Filter.atTop (nhds 0) := by
    have hpow : Filter.Tendsto (fun n : ℕ => (1 - τ * k₀) ^ n * θ₀) Filter.atTop (nhds 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hc0.le hc1).mul_const θ₀
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hpow
      (fun n => (hlive_inv n).1.le) (fun n => (hlive_inv n).2.1)
  -- Step 4: Frozen-control invariants
  have hfb_inv : ∀ n : ℕ,
      (fb n).2 = k₀ ∧ 0 < (fb n).1 ∧ (fb n).1 ≤ θ₀ := by
    intro n
    induction n with
    | zero =>
        dsimp only [fb, recipTraj]
        exact ⟨rfl, hθ0, le_rfl⟩
    | succ m ih =>
        have ⟨hkm, hθm_pos, hθm_le⟩ := ih
        have hstep_k : (fb (m + 1)).2 = (fb m).2 := by
          dsimp only [fb]; rw [recipTraj_succ]; unfold recipStep Spine.clr; ring
        have hstep_θ : (fb (m + 1)).1 =
            (fb m).1 - 2 * τ * k₀ * Real.sin (fb m).1 := by
          dsimp only [fb]; rw [recipTraj_succ]; unfold recipStep
          rw [hkm, twoOscPhaseGapDrift_eq hk0.le]; ring
        have hsin_pos : 0 < Real.sin (fb m).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθm_pos (by linarith [Real.pi_pos])
        have hsin_le : Real.sin (fb m).1 ≤ (fb m).1 := Real.sin_le hθm_pos.le
        refine ⟨hstep_k.trans hkm, ?_, ?_⟩
        · rw [hstep_θ]
          have h2tk : 2 * τ * k₀ ≤ 1 / 60 := by
            have h := mul_le_mul (show 2 * τ ≤ 1 / 6 by linarith) hk1 hk0.le (by norm_num)
            linarith
          have hprod_le : 2 * τ * k₀ * Real.sin (fb m).1 ≤ (1 / 60 : ℝ) * (fb m).1 :=
            mul_le_mul h2tk hsin_le hsin_pos.le (by norm_num)
          linarith
        · rw [hstep_θ]
          have hpos : 0 < 2 * τ * k₀ * Real.sin (fb m).1 := by positivity
          linarith
  have hfp_inv : ∀ n : ℕ,
      (fp n).1 = θ₀ ∧ k₀ ≤ (fp n).2 ∧ (fp n).2 ≤ 5 := by
    intro n
    induction n with
    | zero =>
        dsimp only [fp, recipTraj]
        exact ⟨rfl, le_rfl, by linarith⟩
    | succ m ih =>
        have ⟨hθm, hkm_lo, hkm_hi⟩ := ih
        have hstep_θ : (fp (m + 1)).1 = (fp m).1 := by
          dsimp only [fp]; rw [recipTraj_succ]; unfold recipStep; ring
        have hstep_k : (fp (m + 1)).2 =
            (fp m).2 + Spine.clr η lam θ₀ (fp m).2 := by
          dsimp only [fp]; rw [recipTraj_succ]; unfold recipStep; rw [hθm]
        have hclr_b := clr_step_tenth_bounds hη0 hη1 hθ0.le hθ1 hk0 hk1 hkm_lo hkm_hi
        rw [← hstep_k] at hclr_b
        exact ⟨hstep_θ.trans hθm, hclr_b.1.le, hclr_b.2.1⟩
  -- Step 5: Exact agreement at n = 1, then strict two-way separation for all n ≥ 2
  have hn1_θ : (live 1).1 = (fb 1).1 := by
    dsimp only [live, fb, recipTraj, recipStep]
  have hn1_k : (live 1).2 = (fp 1).2 := by
    dsimp only [live, fp, recipTraj, recipStep]
  have hsep : ∀ n : ℕ, 2 ≤ n → (live n).1 < (fb n).1 ∧ (fp n).2 < (live n).2 := by
    intro n hn
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
    clear hn
    induction m with
    | zero =>
        -- Base case n = 2
        have hθ1_pos : 0 < (live 1).1 := (hlive_inv 1).1
        have hθ1_lt : (live 1).1 < θ₀ := by
          have h := (hlive_strict 0).1
          simpa [live, recipTraj] using h
        have hθ1_pi3 : (live 1).1 ≤ Real.pi / 3 := le_trans hθ1_lt.le hθ1
        have hk1_gt : k₀ < (live 1).2 := (hlive_strict 0).2
        have hk1_pos : 0 < (live 1).2 := lt_trans hk0 hk1_gt
        have hsin1 : 0 < Real.sin (live 1).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθ1_pos (by linarith [Real.pi_pos])
        have hθ2_live : (live 2).1 = (live 1).1 - 2 * τ * (live 1).2 * Real.sin (live 1).1 := by
          dsimp only [live]; rw [recipTraj_succ]; unfold recipStep
          rw [twoOscPhaseGapDrift_eq hk1_pos.le]; ring
        have hθ2_fb : (fb 2).1 = (fb 1).1 - 2 * τ * k₀ * Real.sin (fb 1).1 := by
          dsimp only [fb]; rw [recipTraj_succ]; unfold recipStep
          rw [(hfb_inv 1).1, twoOscPhaseGapDrift_eq hk0.le]; ring
        have hθ2_sep : (live 2).1 < (fb 2).1 := by
          rw [hθ2_live, hθ2_fb, ← hn1_θ]
          have : 0 < 2 * τ * ((live 1).2 - k₀) * Real.sin (live 1).1 := by
            have hd : 0 < (live 1).2 - k₀ := by linarith
            positivity
          linarith
        have hcos_gt : Real.cos θ₀ < Real.cos (live 1).1 :=
          Real.strictAntiOn_cos
            ⟨hθ1_pos.le, by linarith [Real.pi_pos]⟩
            ⟨hθ0.le, by linarith [Real.pi_pos]⟩ hθ1_lt
        have hr0_1 : 0 < R0 (live 1).2 := (r0_bounds hk1_pos).1
        have hk2_live : (live 2).2 = (live 1).2 + Spine.clr η lam (live 1).1 (live 1).2 := by
          dsimp only [live]; rw [recipTraj_succ]; rfl
        have hk2_fp : (fp 2).2 = (fp 1).2 + Spine.clr η lam θ₀ (fp 1).2 := by
          dsimp only [fp]; rw [recipTraj_succ]; unfold recipStep; rw [(hfp_inv 1).1]
        have hk2_sep : (fp 2).2 < (live 2).2 := by
          rw [hk2_live, hk2_fp, ← hn1_k]
          unfold Spine.clr
          have hdiff : 0 < R0 (live 1).2 * Real.cos (live 1).1 - R0 (live 1).2 * Real.cos θ₀ := by
            rw [← mul_sub]
            exact mul_pos hr0_1 (sub_pos.mpr hcos_gt)
          have hmul : 0 < η * (R0 (live 1).2 * Real.cos (live 1).1 - R0 (live 1).2 * Real.cos θ₀) :=
            mul_pos hη0 hdiff
          linarith
        exact ⟨hθ2_sep, hk2_sep⟩
    | succ d ih =>
        set t := 2 + d
        have ⟨hθt_sep, hkt_sep⟩ := ih
        have hθt_pos : 0 < (live t).1 := (hlive_inv t).1
        have hθt_lt0 : (live t).1 < θ₀ := by
          have h := hθt_sep
          have hfb_le : (fb t).1 ≤ θ₀ := (hfb_inv t).2.2
          linarith
        have hθt_pi3 : (live t).1 ≤ Real.pi / 3 := le_trans hθt_lt0.le hθ1
        have hfb_t_pos : 0 < (fb t).1 := (hfb_inv t).2.1
        have hfb_t_pi3 : (fb t).1 ≤ Real.pi / 3 := le_trans (hfb_inv t).2.2 hθ1
        have hkt_gt : k₀ < (live t).2 := by
          have ht_succ : t = (1 + d) + 1 := by omega
          rw [ht_succ]
          exact (hlive_strict (1 + d)).2
        have hkt_pos : 0 < (live t).2 := lt_trans hk0 hkt_gt
        have hfp_t_pos : 0 < (fp t).2 := lt_of_lt_of_le hk0 (hfp_inv t).2.1
        have hsin_t : 0 < Real.sin (live t).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθt_pos (by linarith [Real.pi_pos])
        -- Phase induction step
        have hθ_next_live : (live (t + 1)).1 =
            (live t).1 - 2 * τ * (live t).2 * Real.sin (live t).1 := by
          dsimp only [live]; rw [recipTraj_succ]; unfold recipStep
          rw [twoOscPhaseGapDrift_eq hkt_pos.le]; ring
        have hθ_next_fb : (fb (t + 1)).1 =
            (fb t).1 - 2 * τ * k₀ * Real.sin (fb t).1 := by
          dsimp only [fb]; rw [recipTraj_succ]; unfold recipStep
          rw [(hfb_inv t).1, twoOscPhaseGapDrift_eq hk0.le]; ring
        have hmono_phase := phase_map_strictMonoOn hτ0 hτ1 hk0 hk1
          ⟨hθt_pos.le, hθt_pi3⟩ ⟨hfb_t_pos.le, hfb_t_pi3⟩ hθt_sep
        have hθ_next_sep : (live (t + 1)).1 < (fb (t + 1)).1 := by
          rw [hθ_next_live, hθ_next_fb]
          have h1 : (live t).1 - 2 * τ * (live t).2 * Real.sin (live t).1 <
              (live t).1 - 2 * τ * k₀ * Real.sin (live t).1 := by
            have hd : 0 < (live t).2 - k₀ := by linarith
            have : 0 < 2 * τ * ((live t).2 - k₀) * Real.sin (live t).1 := by positivity
            linarith
          exact lt_trans h1 hmono_phase
        -- Bond induction step
        have hk_next_live : (live (t + 1)).2 =
            (1 - η / 5) * (live t).2 + η * (R0 (live t).2 * Real.cos (live t).1) := by
          dsimp only [live]; rw [recipTraj_succ]; unfold recipStep Spine.clr; ring
        have hk_next_fp : (fp (t + 1)).2 =
            (1 - η / 5) * (fp t).2 + η * (R0 (fp t).2 * Real.cos θ₀) := by
          dsimp only [fp]; rw [recipTraj_succ]; unfold recipStep Spine.clr
          rw [(hfp_inv t).1]; ring
        have hr0_lt : R0 (fp t).2 < R0 (live t).2 :=
          R0_strictMonoOn hfp_t_pos.le hkt_pos.le hkt_sep
        have hr0_fp_pos : 0 < R0 (fp t).2 := (r0_bounds hfp_t_pos).1
        have hcos_lt : Real.cos θ₀ < Real.cos (live t).1 :=
          Real.strictAntiOn_cos
            ⟨hθt_pos.le, by linarith [Real.pi_pos]⟩
            ⟨hθ0.le, by linarith [Real.pi_pos]⟩ hθt_lt0
        have hcos0_pos : 0 < Real.cos θ₀ :=
          lt_of_lt_of_le (by norm_num) (cos_ge_half_on_pi_div_three hθ0.le hθ1)
        have hprod_lt : R0 (fp t).2 * Real.cos θ₀ < R0 (live t).2 * Real.cos (live t).1 :=
          mul_lt_mul hr0_lt hcos_lt.le hcos0_pos (lt_trans hr0_fp_pos hr0_lt).le
        have hk_next_sep : (fp (t + 1)).2 < (live (t + 1)).2 := by
          rw [hk_next_live, hk_next_fp]
          exact add_lt_add
            (mul_lt_mul_of_pos_left hkt_sep (by linarith))
            (mul_lt_mul_of_pos_left hprod_lt hη0)
        exact ⟨hθ_next_sep, hk_next_sep⟩
  refine ⟨fun k θ hk => twoOscPhaseGapDrift_eq hk,
    ⟨⟨hc0, hc1⟩, fun n => ⟨(hlive_inv n).1, (hlive_inv n).2.1, (hlive_inv n).2.2.1,
      (hlive_inv n).2.2.2, (hlive_strict n).1, (hlive_strict n).2⟩, hlive_tendsto⟩,
    fun n => ⟨(hfb_inv n).1, (hfp_inv n).1⟩,
    hsep⟩

end Family3

/-! ## Section 5 — Family 4: Multi-Bond `O(r)`-Equivariant Living Operator Plasticity & Arbitration -/

section Family4

/-- **Theorem 7 (`multibond_living_clr_operator_plasticity_and_arbitration_commutation`,
`root := .rooted`, `spine_law_strict`):**
Generalizes single-bond `Spine.clr` operator plasticity (`HankelRealizationEntanglement`) to an
arbitrary finite multi-bond graph `Fin E` composed with living bond-gated prior-vs-live arbitration:
1. **Exact Multi-Bond `O(r)` Two-Path Commutation & Arbitration Readout Invariance:**
   Rotating `X₀`, `(α₀, ω₀)`, and every bond's cue-target stream `(x_e, y_e)` by any `R ∈ O(r)`
   leaves EVERY individual bond trajectory `k_T e` strictly invariant, conjugates `X_T` exactly by
   `conjOrth R`, preserves the aggregate bond gate `bondGate κ (totalPosBond k_T)` identically, and
   preserves the arbitrated prior-vs-live readout `multiBondArbReadout` identically across arbitrary
   finite event streams.
2. **Exact Frozen-Lattice Control (`η = 0`, `dK/dt = 0`):** Every bond and operator stays immobile.
3. **Exact Zero-Harm Quiet Multi-Bond Cut (`k₀ = 0`):** Under zero bonds (`k₀ = 0`) and frozen
   dynamics, `multiBondArbReadout` equals the prior `p` identically.
4. **Strict Living-vs-Frozen Multi-Bond Separation (any `0 < E`, any positive ambient dimension `r`,
   `λ_e = 1/5`, `k₀ e = 1/10`, `η = 1/2`, aligned unit cues `x e` with `dotProduct (x e) (x e) = 1`):**
   Every bond strictly grows (`k₁ e > 1/10 = k_frozen e`), the aggregate bond sum strictly grows,
   and the living arbitration gate weight strictly exceeds the frozen gate weight. -/
theorem multibond_living_clr_operator_plasticity_and_arbitration_commutation
    {E r : ℕ} (η κ p : ℝ) (hκ : 0 < κ) (lam k₀ : Fin E → ℝ)
    (X₀ : Matrix (Fin r) (Fin r) ℝ) (α₀ ω₀ : Fin r → ℝ)
    (es : List (Fin E → (Fin r → ℝ) × (Fin r → ℝ))) :
    (∀ (R : Matrix (Fin r) (Fin r) ℝ), Rᵀ * R = 1 → R * Rᵀ = 1 →
      let esR := es.map (fun ev e => (Rᵀ *ᵥ (ev e).1, Rᵀ *ᵥ (ev e).2))
      let res := multiBondTraj η lam es (k₀, X₀)
      let resR := multiBondTraj η lam esR (k₀, conjOrth R X₀)
      (∀ e : Fin E, resR.1 e = res.1 e) ∧
      resR.2 = conjOrth R res.2 ∧
      bondGate κ (totalPosBond resR.1) = bondGate κ (totalPosBond res.1) ∧
      multiBondArbReadout κ p (Rᵀ *ᵥ α₀) (Rᵀ *ᵥ ω₀) resR =
        multiBondArbReadout κ p α₀ ω₀ res) ∧
    (multiBondTraj 0 lam es (k₀, X₀) = (k₀, X₀)) ∧
    (multiBondArbReadout κ p α₀ ω₀ (multiBondTraj 0 lam es (fun _ => 0, X₀)) = p) ∧
    (0 < E → ∀ (x : Fin E → Fin r → ℝ), (∀ e, dotProduct (x e) (x e) = 1) →
      let ev : Fin E → (Fin r → ℝ) × (Fin r → ℝ) := fun e => (x e, x e)
      let lam5 : Fin E → ℝ := fun _ => (5 : ℝ)⁻¹
      let kInit : Fin E → ℝ := fun _ => (1 / 10 : ℝ)
      let live := multiBondStep (1 / 2) lam5 ev (kInit, X₀)
      let frozen := multiBondStep 0 lam5 ev (kInit, X₀)
      (∀ e : Fin E, frozen.1 e = 1 / 10 ∧ frozen.1 e < live.1 e) ∧
      totalPosBond frozen.1 < totalPosBond live.1 ∧
      bondGate κ (totalPosBond frozen.1) < bondGate κ (totalPosBond live.1)) := by
  refine ⟨?_, multiBondTraj_frozen lam es k₀ X₀, ?_, ?_⟩
  · intro R _ hRRt
    dsimp only
    have hcomm := multiBondTraj_orth_comm η lam R hRRt es k₀ X₀
    have hk_eq : (multiBondTraj η lam (es.map fun ev e => (Rᵀ *ᵥ (ev e).1, Rᵀ *ᵥ (ev e).2))
        (k₀, conjOrth R X₀)).1 = (multiBondTraj η lam es (k₀, X₀)).1 := by
      simpa using congrArg Prod.fst hcomm
    have hX_eq : (multiBondTraj η lam (es.map fun ev e => (Rᵀ *ᵥ (ev e).1, Rᵀ *ᵥ (ev e).2))
        (k₀, conjOrth R X₀)).2 = conjOrth R (multiBondTraj η lam es (k₀, X₀)).2 := by
      simpa using congrArg Prod.snd hcomm
    have hread :
        dotProduct (Rᵀ *ᵥ α₀)
          ((conjOrth R (multiBondTraj η lam es (k₀, X₀)).2) *ᵥ (Rᵀ *ᵥ ω₀)) =
        dotProduct α₀ ((multiBondTraj η lam es (k₀, X₀)).2 *ᵥ ω₀) := by
      set XT := (multiBondTraj η lam es (k₀, X₀)).2
      have hmv : (conjOrth R XT) *ᵥ (Rᵀ *ᵥ ω₀) = Rᵀ *ᵥ (XT *ᵥ ω₀) := by
        unfold conjOrth
        rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
        rw [Matrix.mul_assoc (Rᵀ * XT) R Rᵀ, hRRt, Matrix.mul_one]
      rw [hmv]
      exact dotProduct_mulVec_transpose_orth R hRRt α₀ (XT *ᵥ ω₀)
    refine ⟨fun e => congrFun hk_eq e, hX_eq, ?_, ?_⟩
    · rw [hk_eq]
    · unfold multiBondArbReadout
      rw [hk_eq, hX_eq, hread]
  · rw [multiBondTraj_frozen]
    unfold multiBondArbReadout totalPosBond
    simp only [max_self, Finset.sum_const_zero, bondGate_zero]
    unfold arbReal; ring
  · intro hE x hx
    dsimp only
    have hstep_froz : ∀ e : Fin E,
        (multiBondStep 0 (fun _ => (5 : ℝ)⁻¹) (fun e => (x e, x e)) (fun _ => (1 / 10 : ℝ), X₀)).1 e =
          1 / 10 := by
      intro e; unfold multiBondStep Spine.clr; ring
    have hstep_live : ∀ e : Fin E,
        (1 / 10 : ℝ) <
          (multiBondStep (1 / 2) (fun _ => (5 : ℝ)⁻¹) (fun e => (x e, x e))
            (fun _ => (1 / 10 : ℝ), X₀)).1 e := by
      intro e
      unfold multiBondStep
      dsimp only
      rw [hx e, Real.arccos_one]
      have hclr := clr_aligned_fifth_at_tenth
      linarith
    have htot_lt :
        totalPosBond
          (multiBondStep 0 (fun _ => (5 : ℝ)⁻¹) (fun e => (x e, x e)) (fun _ => (1 / 10 : ℝ), X₀)).1 <
        totalPosBond
          (multiBondStep (1 / 2) (fun _ => (5 : ℝ)⁻¹) (fun e => (x e, x e))
            (fun _ => (1 / 10 : ℝ), X₀)).1 := by
      unfold totalPosBond
      haveI : Nonempty (Fin E) := ⟨⟨0, hE⟩⟩
      refine Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun e _ => ?_
      have hf := hstep_froz e
      have hl := hstep_live e
      rw [hf, max_eq_right (by norm_num : (0 : ℝ) ≤ 1 / 10), max_eq_right (by linarith)]
      exact hl
    have htot_nn :
        0 ≤ totalPosBond
          (multiBondStep 0 (fun _ => (5 : ℝ)⁻¹) (fun e => (x e, x e)) (fun _ => (1 / 10 : ℝ), X₀)).1 := by
      unfold totalPosBond
      exact Finset.sum_nonneg fun e _ => le_max_left 0 _
    refine ⟨fun e => ⟨hstep_froz e, by rw [hstep_froz e]; exact hstep_live e⟩, htot_lt,
      bondGate_strictMono hκ htot_nn htot_lt⟩

end Family4

/-! ## Section 6 — Registered `NodeMeta` Entries (1-to-1 with All 7 Public Theorems) -/

def node_fixed_blend_dual_obstruction : NodeMeta :=
  { decl := ``fixed_blend_dual_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    title := "FIXED-BLEND DUAL OBSTRUCTION (HABIT TRAP & EMPTY-MEMORY DILUTION): proves exact real flip iff and habit-trap obstruction (instantiated at w = 12/100) plus exact (1 - w) dilution of correct prior margins whenever live memory is flat (lT = lH = u, w > 0)",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 1); U7Arbitration.lean lift" }

def node_evidence_gated_arbitration_zero_harm_and_logOdds : NodeMeta :=
  { decl := ``evidence_gated_arbitration_zero_harm_and_logOdds,
    rung := 0, kind := .proven, root := .mathematics,
    title := "EVIDENCE-GATED ARBITRATION, AMARI e-GEODESIC LOG-ODDS & FULL O(D) INVARIANCE: proves zero-harm empty/flat endpoints and uncapped full takeover for λ = c·s ∈ [0,1], exact Amari e-geodesic log-odds identity (positive probabilities) with strict monotonicity (dP < dL) and 12/100-vs-3/10 takeover separation, and full O(D) (Rᵀ R = 1, including det = -1) invariance with read-only causal cuts (cutPrior precedence)",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 1); U7Arbitration.lean lift" }

def node_quadratic_loss_dominance_and_precision_optimum : NodeMeta :=
  { decl := ``quadratic_loss_dominance_and_precision_optimum,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: assumes straddling errors (eP * eL < 0) or complementary two-regime errors (α, β, dP, dL > 0); does not claim dominance when one predictor is globally noiseless"],
    title := "QUADRATIC-LOSS STRADDLE ZERO-ERROR EQUILIBRIUM & GLOBAL TWO-REGIME PRECISION OPTIMUM: proves exact squared-error reduction identity, zero-error straddle equilibrium w* = |eP|/(|eP|+|eL|) ∈ (0,1), and unique global minimization over all w ∈ ℝ at w_opt = (β dP²)/(α dL² + β dP²) strictly beating both pure static and pure live endpoints for all positive regime weights and error magnitudes",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 1); U7Arbitration.lean lift" }

def node_living_clr_bond_gated_arbitration_escape_and_dissolution : NodeMeta :=
  { decl := ``living_clr_bond_gated_arbitration_escape_and_dissolution,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-bond discrete Spine.clr dynamics with normalized bond gate bondGate κ k = k/(k+κ) at fixed angles (θ = 0 escape, θ = π dissolution); η = 0 is the explicit frozen baseline control"],
    title := "LIVING Spine.clr BOND-GATED ARBITRATION (HABIT ESCAPE & REVERSIBLE DISSOLUTION): proves zero harm at k = 0, exact η = 0 frozen immobility, strict one-step shift toward live evidence (κ > 0, k ≥ 0, Spine.clr > 0, dP < dL), concrete 1-step habit-trap escape (λ = 1/5, k₀ = 1/10, η = 1/2, κ = 1/10) beating trapped frozen baseline, and reversible geometric dissolution (k_n ≤ (4/5)^n k₀) back to prior p under anti-aligned θ = π",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 2); Spine.lean; BesselTuran.lean" }

def node_interval_reciprocal_spine_ascent_and_frozen_separation : NodeMeta :=
  { decl := ``interval_reciprocal_spine_ascent_and_frozen_separation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: continuous differentiable trajectory on [0, T] (nonempty when T ≥ 0) with η ≥ 0, r ≠ 0, unit amplitudes (a ≡ 1), identical frequencies, positive initial bonds, and bulk Spine.clr; compares instantaneously at the same state against η = 0 frozen-bond phase-only velocity"],
    title := "INTERVAL RECIPROCAL SPINE COHERENCE ASCENT & FROZEN-BOND SEPARATION: lifts joint_coherence_ascent_on_interval onto Spine.energy, Spine.phaseDrift and Spine.clr (η ≥ 0, r ≠ 0, nonempty for T ≥ 0), discharging positivity via k_0 exp(-η(1+2/r)t), proving interval monotonicity of spine free capital, and proving strict instantaneous same-state ascent-rate advantage over frozen-bond (η = 0) whenever η > 0 and some bond has nonzero Spine.clr drift",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 3); SpineCoherenceAscent.lean; JointCoherenceAscentExtensions.lean" }

def node_discrete_reciprocal_phase_bond_lock_and_two_way_separation : NodeMeta :=
  { decl := ``discrete_reciprocal_phase_bond_lock_and_two_way_separation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: discrete zero-detuning 2-oscillator link inside capture box θ₀ ∈ (0, π/3], k₀ ∈ (0, 1/10], λ = 1/10 (r_CLR = 10), 0 < η ≤ 1/2, 0 < τ ≤ 1/12; nonzero detuning and larger discrete reciprocal graphs remain open"],
    title := "DISCRETE TWO-WAY RECIPROCAL Spine.canonPhaseFlow ↔ Spine.clr LOCK & ALL-TIME CAUSAL SEPARATION: proves exact -2 k sin θ canonPhaseFlow gap rooting, invariant positive bond persistence k_n ∈ [k₀, 5] (k_n > k₀ for n ≥ 1), exponential phase lock θ_n ≤ (1 - τ k₀)^n θ₀ → 0, and strict all-time (n ≥ 2) dominance over BOTH frozen-bond (k → θ) and frozen-phase (θ → k) controls",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 3); Spine.lean; BesselTuran.lean; R0Monotone.lean" }

def node_multibond_living_clr_operator_plasticity_and_arbitration_commutation : NodeMeta :=
  { decl := ``multibond_living_clr_operator_plasticity_and_arbitration_commutation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: finite multi-bond Fin E discrete Spine.clr operator plasticity driven by externally supplied cues via effective alignment cos (arccos (dotProduct x_e y_e)), composed with bondGate κ (∑ max 0 k_e); η = 0 is the explicit frozen baseline; separation covers individual bonds and aggregate gate weight on one aligned unit-cue step"],
    title := "MULTI-BOND O(r)-EQUIVARIANT LIVING Spine.clr OPERATOR PLASTICITY & ARBITRATION COMMUTATION: proves exact multi-step O(r) invariance of every bond trajectory k_T e, conjOrth R covariance of X_T, invariance of aggregate gate weight and arbitrated readout, exact η = 0 freezing and zero-harm k₀ = 0 cut, and one-step strict living-vs-frozen separation on individual bonds and aggregate gate (κ > 0, E > 0, positive ambient r, λ = 1/5, k₀ = 1/10, η = 1/2, aligned unit cues)",
    paper := "LivingLatticeArbitrationAndReciprocalFeedback.lean (Family 4); HankelRealizationEntanglement.lean; Spine.lean" }

end

end Foundation.Rung0.LivingLatticeArbitrationAndReciprocalFeedback
