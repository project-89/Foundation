/-
Rung 0 (substrate) — ANCHOR-GATED DUAL-TIMESCALE REAL-TIME BRAIN <-> LIVING-MIND MANIFOLD SYNC,
SENTENCE-ANCHOR ORTHOGONAL PROCRUSTES IDENTIFIABILITY & A-OPTIMAL SNR SCALING, FIBER-GAUGE
STEERING EFFICIENCY UNDER MISALIGNMENT, AND CLOSED-LOOP CLAUSE-ANCHOR CONTRACTION LAWS (`Edge 25`).

WHAT IS PROVEN (kernel-checked; zero `sorry`, zero warnings, standard axioms
`[propext, Classical.choice, Quot.sound]` only):

Directly composes with `Foundation.Rung0_Substrate.CLR` (`Foundation.Rung0.clrDrift`, `dK/dt ≠ 0`),
`Foundation.Rung0_Substrate.ZeroNNPhaseSpaceBrainManifoldCouplingLaws` (`bessel_R0_pos_of_pos`,
`Edge 24`), and `Foundation.Rung0_Substrate.ZeroNNFiberGaugeFluencyLaws` (`Edge 23`) to formalize
**real-time synchronization and anchor-locked steering between an EEG phase-space manifold and
Living Mind's semantic fiber-gauge manifold**:

1. **`Edge 25a` (`anchor_gated_dual_timescale_sync_vs_dwell_erasure`):**
   Resolves the sustained single-state dwell collapse observed empirically under ungated online
   mean-centering (`Pilot K8` chronological `R01 → R02`) for a constant/piecewise-constant baseline
   offset `μ` and noiseless matched anchor targets:
   - **Ungated Fast-EMA Dwell Erasure & Ghost Rebound:** On a constant held thought `x_t = μ + s`
     starting from exact baseline `m_0 = μ` (`0 < λ < 1`), ungated EMA obeys exact exponential
     erasure `z_t = (1 - λ)^t s`, `|z_t| < |s|` for all `t ≥ 1` (`s ≠ 0`), `z_t → 0` as `t → ∞`,
     and produces an opposite-signed ghost rebound `μ - m_t = -(1 - (1 - λ)^t) s` (`s * rebound < 0`)
     upon release back to neutral `μ`;
   - **Anchor-Gated Dual-Timescale Preservation & Exact Drift Contraction:** Holding baseline `m_t`
     constant during unanchored steering (`gate = false`) and updating on noiseless anchor-corrected
     residuals `x_t - a_t` during matched anchor events (`gate = true`, `x_t = μ + a_t`) yields
     **0% dwell erasure** (`z_t = s` identically for all unanchored `t`, strictly beating ungated
     EMA for all `t ≥ 1`) AND **exact geometric drift contraction**
     `|m_t - μ| = (1 - λ_a)^{anchorCount(t)} |m_0 - μ|` independent of the anchor targets `a_k`,
     converging to `0` for ANY sparse interleaved stream with `anchorCount(t) → ∞`;
   - **Instantaneous Canonical `CLR` Survival Crossing (`Foundation.Rung0.clrDrift`):** At fixed
     coupling `K > 0`, whenever held-state SNR alignment `c_gate = s / √(s² + σ²)` lies above the
     canonical critical threshold `c_crit = 2 K / (r R₀(K))`, anchor-gated sync sustains
     supercritical instantaneous living coupling `0 < clrDrift η_K r c_gate K` for all unanchored
     `t`, whereas ungated dwell erasure crosses below `c_crit` after a finite horizon `T₀` and
     forces instantaneous canonical pruning `clrDrift η_K r c_ungated(t) K < 0` for all `t ≥ T₀`.

2. **`Edge 25b` (`sentence_anchor_procrustes_identifiability_and_a_optimal_snr_law`):**
   Formalizes the geometric difference between isolated short word anchors and contrasting
   multi-second sentence/trajectory anchors for locking `Q_* ∈ O(r)`:
   - **Exact Procrustes Error Identity & Global Optimality:** For all `Q, Q_* ∈ O(r)`,
     `∑_k ‖Q a_k - Q_* a_k‖² = 2 ∑_k ‖a_k‖² - 2 ∑_k ⟨Q a_k, Q_* a_k⟩ ≥ 0`, with maximum attained at `Q_*`;
   - **Exact `O(r)` Global Uniqueness Biconditional & 1D / 2D Blind-Spot Obstructions:**
     Proves the exact biconditional `FullSpanAnchors A ↔ (∀ Q ∈ O(r), J(Q) = E → Q = Q_*)` via the
     explicit 1D Householder reflection `Q_* H_u ∈ O(r)` on any orthogonal blind-spot direction `u`,
     plus the basis-free 2D two-reflection perturbation `Q' = Q_* (H_u H_v) ∈ O(r)` (`Q' ≠ Q_*`,
     `J(Q') = J(Q_*)`, applying a `180°` two-reflection rotation in `span(u, v)`) whenever a 2D
     orthonormal subspace `span(u, v)` is orthogonal to all anchors;
   - **Diagonalized A-Optimal Per-Axis Variance Model, `r²` Bottleneck & Sentence Duration Gain:**
     Under the diagonalized per-axis inverse-Gram-eigenvalue (A-optimality) variance model
     `anchorTraceMSE L σ² λ = (σ² / L) ∑_i λ_i⁻¹` for stationary `L`-frame coherent averaging with
     fixed Gram trace budget `B = ∑_i λ_i`, `r² / B ≤ ∑_i λ_i⁻¹` with equality iff `∀ i, λ_i = B / r`
     (isotropic balanced anchors); under balanced anchors, `anchorTraceMSE L σ² λ = σ² r² / (L B)`
     scales quadratically in `r` (motivating low-rank `r`-D alignment on noisy scalp EEG) and
     strictly decreases by factor `L_word / L_sent < 1` for longer coherent sentence anchors
     (`L_sent > L_word`).

3. **`Edge 25c` (`synced_fiber_gauge_steering_efficiency_and_misalignment_tax`):**
   Directly composes with `ZeroNNFiberGaugeFluencyLaws` (`Edge 23a–23b`) to quantify how real-time
   manifold alignment cosine `ρ` governs Living Mind's steering quality and local KL fluency cost:
   - **Zero Syntactic-Skeleton Tax for Arbitrary Real-Time EEG Steering:** For any misaligned EEG
     energy `E_mis`, `fiberGaugeDist π p E_mis β` remains a positive simplex conserving every
     syntactic fiber marginal identically (`fiberSkeletonKL = 0`);
   - **Exact First-Order Steering Covariance Law:**
     `HasDerivAt (steeredTrueMean π p E_mis E_*) (fiberTotalPriorCov π p E_mis E_*) 0`;
   - **Misalignment Decomposition & First-Order Drift-Waste Catastrophe (`ρ ≤ 0`):** For
     `E_mis = ρ E_* + η_orth E_⊥` with prior-uncorrelated nuisance (`fiberTotalPriorCov π p E_* E_⊥ = 0`),
     the initial steering slope at `β = 0` is exactly `ρ V_*` while the prior fiber variance
     (the local KL curvature `d²/dβ²|_0 KL` from `Edge 23c`) is `V_mis = ρ² V_* + η_orth² V_⊥`;
     when drift pushes `ρ ≤ 0`, steering gives non-positive **first-order** true semantic steering
     **slope at `β = 0`** (`< 0` if `ρ < 0, 0 < V_*`) while still burning strictly positive exact
     finite-`β` KL fluency tax `0 < finiteKL` for all `β ≠ 0` whenever `0 < V_mis`;
   - **Strict Local Efficiency & Matched-Lift Quadratic Fluency-Tax Dominance (`η_orth² = 1 - ρ²`):**
     Specializing Part 3 to the unit-norm spherical cosine constraint `η_orth² = 1 - ρ²`
     (`V_mis = ρ² V_s + (1 - ρ²) V_p`), improving alignment cosine `0 < ρ_frz < ρ_sync ≤ 1`
     strictly increases local semantic lift per unit `√(V_mis)` (`steerEff`) and strictly reduces
     the local quadratic KL fluency tax (`matchedLiftKLTax`, `(1/2) β² V_mis` at `β = Δ / (ρ V_s)`)
     for any matched target small semantic lift `Δ > 0` (by exact ratio `(ρ_frz / ρ_sync)² < 1`
     in the isotropic case `V_p = V_s`).

4. **`Edge 25d` (`closed_loop_clause_anchor_confirmation_contraction`):**
   Formalizes using Living Mind's own live generated clauses as sequential real-time sentence
   anchors probed via i.i.d. stationary `Bern(p)` match/mismatch brain feedback testing symmetric
   binary hypotheses `H_1 : Bern(p)^⊗T` vs. `H_0 : Bern(1 - p)^⊗T` (`Edge 24c–24d`):
   - **Exact Finite-Sample Normalization & Linear Log-Odds Growth:** Over `T` i.i.d. binary
     clause-anchor confirmation rounds (`p ∈ (0, 1)`), `∑_ω P_p(ω) = 1` and
     `𝔼[LLR_T] = T · (2p - 1) log(p / (1 - p))`;
   - **Exact Bhattacharyya MGF Identity & Exponential Error Contraction (`p ∈ (1/2, 1)`):**
     `𝔼[exp(-(1/2) LLR_T)] = (2 √(p (1 - p)))^T` with `0 < 2 √(p (1 - p)) < 1`, yielding the
     exact finite-sample tie-inclusive misclassification bound
     `P(LLR_T ≤ 0) ≤ (2 √(p (1 - p)))^T → 0` (showing arbitrarily small error is reachable over
     multi-clause i.i.d. confirmation whenever per-clause reliability strictly exceeds `1/2`);
   - **Zero-SNR Hard Boundary (`p = 1/2`):** At chance reliability `p = 1/2`, per-clause expected
     log-odds gain is `0`, `bhattacharyyaFactor (1/2) = 1`, and `LLR_T(ω) = 0` identically for all
     `T` and `ω` (closed-loop rounds cannot manufacture signal from a zero-SNR brain readout).

HARD BOUNDARY (do not round up):
- Proves pure finite-dimensional algebraic, dynamical, variational, and finite-sample probabilistic
  identities (`rung := 0`, `root := .mathematics` / `.rooted` via canonical `CLR.lean`). Does NOT
  claim that any specific human EEG headset automatically achieves `p > 1/2` or `ρ_sync > ρ_frz`
  without empirical measurement, nor does it bypass skull spatial blurring for isolated single words.
- **Scope of `Edge 25a`:** Parts 1–3 assume a constant/piecewise-constant baseline offset `μ` and
  noiseless matched anchors `x_k = μ + a_k` (continuously time-varying drift `μ_t` during unanchored
  holds accumulates lag `μ_t - μ_0`, and noisy anchors retain steady-state variance
  `λ_a / (2 - λ_a) · σ_ε²`). Part 4 evaluates the instantaneous canonical `CLR` drift sign at fixed
  `K > 0`, not an integrated coupled ODE trajectory `K(t)`.
- **Scope of `Edge 25b`:** `anchorTraceMSE L σ² λ = (σ² / L) ∑ λ_i⁻¹` is a diagonalized per-axis
  inverse-Gram-eigenvalue (A-optimality) variance model under stationary `L`-frame averaging — NOT
  the finite-sample nonlinear `O(r)` Procrustes perturbation distribution or full `r × r` matrix
  Frobenius MSE.
- **Scope of `Edge 25c`:** The `ρ ≤ 0` obstruction bounds the **first-order** steering slope at
  `β = 0` (at finite `β ≠ 0`, higher-order moments can produce nonzero lift when `E_⊥` has nonzero
  higher-order coupling to `E_*`), and `matchedLiftKLTax` is the local small-`β` quadratic KL
  approximation `(1/2) β² V_mis` under `η_orth² = 1 - ρ²`, not an exact global finite-`β` KL formula.
- **Scope of `Edge 25d`:** Assumes i.i.d. stationary `Bern(p)` rounds under symmetric binary
  hypotheses `H_1 : Bern(p)^⊗T` vs. `H_0 : Bern(1 - p)^⊗T`; real sequential EEG clauses may exhibit
  temporal autocorrelation or non-stationary fatigue drift `p_t → 1/2`.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.ZeroNNPhaseSpaceBrainManifoldCouplingLaws
import Foundation.Rung0_Substrate.ZeroNNFiberGaugeFluencyLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws
open Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws
open Filter Finset Matrix
open scoped BigOperators Topology

noncomputable section

/-! ## Section 1: Definitions & Helpers for `Edge 25a` (Anchor-Gated Dual-Timescale Sync) -/

/-- One step of ungated online EMA baseline tracking: `m_{t+1} = (1 - λ) m_t + λ x_t`. -/
def ungatedEmaStep (lam m x : ℝ) : ℝ :=
  (1 - lam) * m + lam * x

/-- Ungated EMA baseline trajectory driven by constant input `x` starting from `m0`. -/
def ungatedEmaConst (lam m0 x : ℝ) : ℕ → ℝ
  | 0 => m0
  | t + 1 => ungatedEmaStep lam (ungatedEmaConst lam m0 x t) x

/-- One step of anchor-gated dual-timescale baseline tracking:
    updates on the anchor-corrected residual `x - a` ONLY when `gate = true`;
    holds `m` frozen when `gate = false` so sustained thoughts are never absorbed. -/
def gatedBaselineStep (lam_a : ℝ) (gate : Bool) (m x a : ℝ) : ℝ :=
  if gate then (1 - lam_a) * m + lam_a * (x - a) else m

/-- Anchor-gated dual-timescale baseline trajectory driven by streams `(gate, x, a)`. -/
def gatedBaselineTraj (lam_a m0 : ℝ) (gate : ℕ → Bool) (x a : ℕ → ℝ) : ℕ → ℝ
  | 0 => m0
  | t + 1 => gatedBaselineStep lam_a (gate t) (gatedBaselineTraj lam_a m0 gate x a t) (x t) (a t)

/-- Number of active anchor-gate ticks strictly before time `t`. -/
def anchorCount (gate : ℕ → Bool) (t : ℕ) : ℕ :=
  ((Finset.range t).filter (fun k => gate k = true)).card

/-- Normalized scalar signal-to-noise cosine alignment `z / √(z² + σ²)`. -/
def snrCosAlign (z σ : ℝ) : ℝ :=
  z / Real.sqrt (z ^ 2 + σ ^ 2)

private lemma ungatedEmaConst_closed_form (lam μ s : ℝ) :
    ∀ t : ℕ, ungatedEmaConst lam μ (μ + s) t = μ + (1 - (1 - lam) ^ t) * s := by
  intro t
  induction t with
  | zero =>
    simp [ungatedEmaConst]
  | succ t ih =>
    simp only [ungatedEmaConst, ungatedEmaStep, ih, pow_succ]
    ring

private lemma anchorCount_succ_true (gate : ℕ → Bool) (t : ℕ) (h : gate t = true) :
    anchorCount gate (t + 1) = anchorCount gate t + 1 := by
  unfold anchorCount
  rw [Finset.range_add_one, Finset.filter_insert, if_pos h,
    Finset.card_insert_of_notMem]
  simp

private lemma anchorCount_succ_false (gate : ℕ → Bool) (t : ℕ) (h : gate t = false) :
    anchorCount gate (t + 1) = anchorCount gate t := by
  unfold anchorCount
  have hne : ¬ (gate t = true) := by simp [h]
  rw [Finset.range_add_one, Finset.filter_insert, if_neg hne]

private lemma gatedBaselineTraj_unanchored (lam_a m0 : ℝ) (gate : ℕ → Bool) (x a : ℕ → ℝ) :
    ∀ t : ℕ, (∀ k < t, gate k = false) → gatedBaselineTraj lam_a m0 gate x a t = m0 := by
  intro t
  induction t with
  | zero =>
    intro _
    rfl
  | succ t ih =>
    intro hfalse
    have hprev : gatedBaselineTraj lam_a m0 gate x a t = m0 :=
      ih (fun k hk => hfalse k (Nat.lt_succ_of_lt hk))
    have ht : gate t = false := hfalse t (Nat.lt_succ_self t)
    simp [gatedBaselineTraj, gatedBaselineStep, ht, hprev]

private lemma gatedBaselineTraj_matched_drift_err (lam_a m0 μ : ℝ) (gate : ℕ → Bool)
    (x a : ℕ → ℝ) :
    ∀ t : ℕ, (∀ k < t, gate k = true → x k = μ + a k) →
      gatedBaselineTraj lam_a m0 gate x a t - μ =
        (1 - lam_a) ^ (anchorCount gate t) * (m0 - μ) := by
  intro t
  induction t with
  | zero =>
    intro _
    simp [gatedBaselineTraj, anchorCount]
  | succ t ih =>
    intro hmatch
    have hprev := ih (fun k hk hg => hmatch k (Nat.lt_succ_of_lt hk) hg)
    cases hgt : gate t with
    | false =>
      rw [anchorCount_succ_false gate t hgt]
      simp only [gatedBaselineTraj, gatedBaselineStep, hgt, Bool.false_eq_true, ↓reduceIte]
      exact hprev
    | true =>
      rw [anchorCount_succ_true gate t hgt]
      have hx : x t = μ + a t := hmatch t (Nat.lt_succ_self t) hgt
      simp only [gatedBaselineTraj, gatedBaselineStep, hgt, ↓reduceIte, hx]
      calc
        (1 - lam_a) * gatedBaselineTraj lam_a m0 gate x a t + lam_a * (μ + a t - a t) - μ
            = (1 - lam_a) * (gatedBaselineTraj lam_a m0 gate x a t - μ) := by ring
        _ = (1 - lam_a) * ((1 - lam_a) ^ anchorCount gate t * (m0 - μ)) := by rw [hprev]
        _ = (1 - lam_a) ^ (anchorCount gate t + 1) * (m0 - μ) := by rw [pow_succ]; ring

private lemma snrCosAlign_le_div_sigma {z σ : ℝ} (hz : 0 ≤ z) (hσ : 0 < σ) :
    snrCosAlign z σ ≤ z / σ := by
  unfold snrCosAlign
  have hsq : σ ≤ Real.sqrt (z ^ 2 + σ ^ 2) :=
    calc
      σ = Real.sqrt (σ ^ 2) := (Real.sqrt_sq hσ.le).symm
      _ ≤ Real.sqrt (z ^ 2 + σ ^ 2) := Real.sqrt_le_sqrt (by nlinarith [sq_nonneg z])
  exact div_le_div_of_nonneg_left hz hσ hsq

/-- **Edge 25a — Anchor-Gated Dual-Timescale Sync vs. Ungated Fast-EMA Dwell Erasure & Canonical `CLR` Survival Crossing.**
    Under a constant/piecewise-constant baseline offset `μ` and noiseless matched anchors
    `x_k = μ + a_k`, proves why single-timescale ungated online centering erases sustained thoughts
    and crosses into instantaneous canonical `CLR` pruning (`Pilot K8` 56s dwell collapse), whereas
    anchor-gated dual-timescale sync achieves **zero dwell erasure**, **zero ghost rebound**,
    **exact geometric drift contraction independent of anchor content**, and **sustained
    supercritical instantaneous canonical `CLR` reinforcement (`dK/dt > 0`)**:
    1. **Ungated Dwell Erasure & Ghost Rebound:** On constant held state `x_t = μ + s` from exact
       `m_0 = μ` (`0 < λ < 1`), residual decays strictly as `(1 - λ)^t s → 0` (`|z_t| < |s|` for
       all `t ≥ 1`, `s ≠ 0`), and release back to neutral `μ` triggers opposite-signed ghost
       rebound `μ - m_t = -(1 - (1 - λ)^t) s` (`s * rebound < 0`);
    2. **Anchor-Gated Zero Erasure:** For any unanchored dwell (`∀ k < t, gate k = false`),
       `m_t = μ` and `z_t = s` identically (zero erasure, zero rebound, strictly beating ungated
       `|z_t^{ungated}| < |z_t^{gate}|` for all `t ≥ 1`, `s ≠ 0`);
    3. **Anchor-Gated Exact Drift Contraction (Arbitrary Interleaved Streams):** Across any mixed
       stream where matched anchor ticks satisfy `x_k = μ + a_k`, drift error contracts
       geometrically with anchor count `m_t - μ = (1 - λ_a)^{anchorCount(t)} (m_0 - μ)`, completely
       independent of `a_k`, and converges to `0` whenever `anchorCount gate t → ∞`;
    4. **Instantaneous Canonical `CLR` Survival Crossing (`Foundation.Rung0.clrDrift`, fixed `K > 0`):**
       When held-state SNR alignment `c_gate = s / √(s² + σ²)` exceeds `2 K / (r R₀(K))`,
       anchor-gated sync sustains `0 < Foundation.Rung0.clrDrift η_K r c_gate K`, whereas ungated
       dwell erasure crosses below criticality after a finite horizon `T₀` and forces strict
       instantaneous pruning `Foundation.Rung0.clrDrift η_K r (snrCosAlign ((1 - λ)^t s) σ) K < 0`
       for all `t ≥ T₀`. -/
theorem anchor_gated_dual_timescale_sync_vs_dwell_erasure :
    -- (1) Ungated EMA exact dwell erasure, asymptotic disappearance, and ghost rebound
    (∀ lam μ s : ℝ, 0 < lam → lam < 1 →
      (∀ t : ℕ,
        ungatedEmaConst lam μ (μ + s) t = μ + (1 - (1 - lam) ^ t) * s ∧
        (μ + s) - ungatedEmaConst lam μ (μ + s) t = (1 - lam) ^ t * s ∧
        μ - ungatedEmaConst lam μ (μ + s) t = -((1 - (1 - lam) ^ t) * s)) ∧
      (s ≠ 0 → ∀ t : ℕ, 1 ≤ t →
        |(μ + s) - ungatedEmaConst lam μ (μ + s) t| < |s| ∧
        s * (μ - ungatedEmaConst lam μ (μ + s) t) < 0) ∧
      Filter.Tendsto (fun t => (μ + s) - ungatedEmaConst lam μ (μ + s) t)
        Filter.atTop (nhds 0)) ∧
    -- (2) Anchor-gated exact zero dwell erasure & strict dominance over ungated EMA
    (∀ (lam lam_a μ s : ℝ) (gate : ℕ → Bool) (x a : ℕ → ℝ) (t : ℕ),
      0 < lam → lam < 1 →
      (∀ k < t, gate k = false) → x t = μ + s →
      gatedBaselineTraj lam_a μ gate x a t = μ ∧
      x t - gatedBaselineTraj lam_a μ gate x a t = s ∧
      μ - gatedBaselineTraj lam_a μ gate x a t = 0 ∧
      (s ≠ 0 → 1 ≤ t →
        |(μ + s) - ungatedEmaConst lam μ (μ + s) t| <
          |x t - gatedBaselineTraj lam_a μ gate x a t|)) ∧
    -- (3) Anchor-gated exact geometric drift contraction on arbitrary interleaved streams
    (∀ (lam_a m0 μ : ℝ) (gate : ℕ → Bool) (x a : ℕ → ℝ),
      0 < lam_a → lam_a < 1 →
      (∀ t : ℕ, (∀ k < t, gate k = true → x k = μ + a k) →
        gatedBaselineTraj lam_a m0 gate x a t - μ =
          (1 - lam_a) ^ (anchorCount gate t) * (m0 - μ) ∧
        |gatedBaselineTraj lam_a m0 gate x a t - μ| =
          (1 - lam_a) ^ (anchorCount gate t) * |m0 - μ|) ∧
      ((∀ k : ℕ, gate k = true → x k = μ + a k) →
        Filter.Tendsto (anchorCount gate) Filter.atTop Filter.atTop →
        Filter.Tendsto (fun t => gatedBaselineTraj lam_a m0 gate x a t - μ)
          Filter.atTop (nhds 0))) ∧
    -- (4) Instantaneous canonical CLR supercritical survival vs finite-horizon ungated pruning crossover
    (∀ lam s σ η_K r K : ℝ,
      0 < lam → lam < 1 → 0 < s → 0 < σ → 0 < η_K → 0 < r → 0 < K →
      2 * K / (r * Foundation.Bessel.R0 K) < snrCosAlign s σ →
      0 < Foundation.Rung0.clrDrift η_K r (snrCosAlign s σ) K ∧
      ∃ T₀ : ℕ, ∀ t : ℕ, T₀ ≤ t →
        Foundation.Rung0.clrDrift η_K r (snrCosAlign ((1 - lam) ^ t * s) σ) K < 0) := by
  have hpart1 :
      ∀ lam μ s : ℝ, 0 < lam → lam < 1 →
        (∀ t : ℕ,
          ungatedEmaConst lam μ (μ + s) t = μ + (1 - (1 - lam) ^ t) * s ∧
          (μ + s) - ungatedEmaConst lam μ (μ + s) t = (1 - lam) ^ t * s ∧
          μ - ungatedEmaConst lam μ (μ + s) t = -((1 - (1 - lam) ^ t) * s)) ∧
        (s ≠ 0 → ∀ t : ℕ, 1 ≤ t →
          |(μ + s) - ungatedEmaConst lam μ (μ + s) t| < |s| ∧
          s * (μ - ungatedEmaConst lam μ (μ + s) t) < 0) ∧
        Filter.Tendsto (fun t => (μ + s) - ungatedEmaConst lam μ (μ + s) t)
          Filter.atTop (nhds 0) := by
    intro lam μ s hlam0 hlam1
    have h1ml_pos : 0 < 1 - lam := by linarith
    have h1ml_lt : 1 - lam < 1 := by linarith
    have hclosed : ∀ t : ℕ,
        ungatedEmaConst lam μ (μ + s) t = μ + (1 - (1 - lam) ^ t) * s ∧
        (μ + s) - ungatedEmaConst lam μ (μ + s) t = (1 - lam) ^ t * s ∧
        μ - ungatedEmaConst lam μ (μ + s) t = -((1 - (1 - lam) ^ t) * s) := by
      intro t
      have hm := ungatedEmaConst_closed_form lam μ s t
      refine ⟨hm, ?_, ?_⟩ <;> rw [hm] <;> ring
    have hstrict : s ≠ 0 → ∀ t : ℕ, 1 ≤ t →
        |(μ + s) - ungatedEmaConst lam μ (μ + s) t| < |s| ∧
        s * (μ - ungatedEmaConst lam μ (μ + s) t) < 0 := by
      intro hs t ht
      have hpow_lt : (1 - lam) ^ t < 1 := pow_lt_one₀ h1ml_pos.le h1ml_lt (by omega)
      have hpow_pos : 0 < (1 - lam) ^ t := pow_pos h1ml_pos t
      rw [(hclosed t).2.1, (hclosed t).2.2, abs_mul, abs_of_pos hpow_pos]
      refine ⟨?_, ?_⟩
      · nlinarith [abs_pos.mpr hs]
      · have hs2 : 0 < s ^ 2 := sq_pos_of_ne_zero hs
        have h1mp : 0 < 1 - (1 - lam) ^ t := by linarith
        nlinarith [mul_pos h1mp hs2]
    have htend : Filter.Tendsto (fun t => (μ + s) - ungatedEmaConst lam μ (μ + s) t)
        Filter.atTop (nhds 0) := by
      have heq : (fun t => (μ + s) - ungatedEmaConst lam μ (μ + s) t) =
          (fun t => (1 - lam) ^ t * s) := funext fun t => (hclosed t).2.1
      rw [heq]
      have h0 : Filter.Tendsto (fun t : ℕ => (1 - lam) ^ t) Filter.atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one h1ml_pos.le h1ml_lt
      simpa using h0.mul_const s
    exact ⟨hclosed, hstrict, htend⟩
  have hpart2 :
      ∀ (lam lam_a μ s : ℝ) (gate : ℕ → Bool) (x a : ℕ → ℝ) (t : ℕ),
        0 < lam → lam < 1 →
        (∀ k < t, gate k = false) → x t = μ + s →
        gatedBaselineTraj lam_a μ gate x a t = μ ∧
        x t - gatedBaselineTraj lam_a μ gate x a t = s ∧
        μ - gatedBaselineTraj lam_a μ gate x a t = 0 ∧
        (s ≠ 0 → 1 ≤ t →
          |(μ + s) - ungatedEmaConst lam μ (μ + s) t| <
            |x t - gatedBaselineTraj lam_a μ gate x a t|) := by
    intro lam lam_a μ s gate x a t hlam0 hlam1 hfalse hxt
    have hm : gatedBaselineTraj lam_a μ gate x a t = μ :=
      gatedBaselineTraj_unanchored lam_a μ gate x a t hfalse
    refine ⟨hm, ?_, ?_, ?_⟩
    · rw [hm, hxt]; ring
    · rw [hm]; ring
    · intro hs ht
      rw [hm, hxt]
      have hres : μ + s - μ = s := by ring
      rw [hres]
      exact ((hpart1 lam μ s hlam0 hlam1).2.1 hs t ht).1
  have hpart3 :
      ∀ (lam_a m0 μ : ℝ) (gate : ℕ → Bool) (x a : ℕ → ℝ),
        0 < lam_a → lam_a < 1 →
        (∀ t : ℕ, (∀ k < t, gate k = true → x k = μ + a k) →
          gatedBaselineTraj lam_a m0 gate x a t - μ =
            (1 - lam_a) ^ (anchorCount gate t) * (m0 - μ) ∧
          |gatedBaselineTraj lam_a m0 gate x a t - μ| =
            (1 - lam_a) ^ (anchorCount gate t) * |m0 - μ|) ∧
        ((∀ k : ℕ, gate k = true → x k = μ + a k) →
          Filter.Tendsto (anchorCount gate) Filter.atTop Filter.atTop →
          Filter.Tendsto (fun t => gatedBaselineTraj lam_a m0 gate x a t - μ)
            Filter.atTop (nhds 0)) := by
    intro lam_a m0 μ gate x a hla0 hla1
    have h1m_pos : 0 < 1 - lam_a := by linarith
    have h1m_lt : 1 - lam_a < 1 := by linarith
    have herr : ∀ t : ℕ, (∀ k < t, gate k = true → x k = μ + a k) →
        gatedBaselineTraj lam_a m0 gate x a t - μ =
          (1 - lam_a) ^ (anchorCount gate t) * (m0 - μ) ∧
        |gatedBaselineTraj lam_a m0 gate x a t - μ| =
          (1 - lam_a) ^ (anchorCount gate t) * |m0 - μ| := by
      intro t hmatch
      have heq := gatedBaselineTraj_matched_drift_err lam_a m0 μ gate x a t hmatch
      refine ⟨heq, ?_⟩
      rw [heq, abs_mul, abs_of_pos (pow_pos h1m_pos _)]
    refine ⟨herr, fun hall hinf => ?_⟩
    have hfn : (fun t => gatedBaselineTraj lam_a m0 gate x a t - μ) =
        (fun t => (1 - lam_a) ^ (anchorCount gate t) * (m0 - μ)) := by
      funext t
      exact (herr t (fun k _ hg => hall k hg)).1
    rw [hfn]
    have h0 : Filter.Tendsto (fun n : ℕ => (1 - lam_a) ^ n) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one h1m_pos.le h1m_lt
    simpa using (h0.comp hinf).mul_const (m0 - μ)
  have hpart4 :
      ∀ lam s σ η_K r K : ℝ,
        0 < lam → lam < 1 → 0 < s → 0 < σ → 0 < η_K → 0 < r → 0 < K →
        2 * K / (r * Foundation.Bessel.R0 K) < snrCosAlign s σ →
        0 < Foundation.Rung0.clrDrift η_K r (snrCosAlign s σ) K ∧
        ∃ T₀ : ℕ, ∀ t : ℕ, T₀ ≤ t →
          Foundation.Rung0.clrDrift η_K r (snrCosAlign ((1 - lam) ^ t * s) σ) K < 0 := by
    intro lam s σ η_K r K hlam0 hlam1 hs hσ hη hr hK hsup
    have hR0 : 0 < Foundation.Bessel.R0 K := bessel_R0_pos_of_pos hK
    have hrR0 : 0 < r * Foundation.Bessel.R0 K := mul_pos hr hR0
    have hcrit_pos : 0 < 2 * K / (r * Foundation.Bessel.R0 K) := div_pos (by linarith) hrR0
    have hgate_pos : 0 < Foundation.Rung0.clrDrift η_K r (snrCosAlign s σ) K := by
      unfold Foundation.Rung0.clrDrift
      have hmul : 2 * K / r < snrCosAlign s σ * Foundation.Bessel.R0 K := by
        have h1 : 2 * K < snrCosAlign s σ * (r * Foundation.Bessel.R0 K) :=
          (div_lt_iff₀ hrR0).mp hsup
        rw [div_lt_iff₀ hr]
        nlinarith
      exact mul_pos hη (by linarith)
    have h1ml_pos : 0 < 1 - lam := by linarith
    have h1ml_lt : 1 - lam < 1 := by linarith
    have htend : Filter.Tendsto (fun t : ℕ => (1 - lam) ^ t * (s / σ)) Filter.atTop (nhds 0) := by
      have h0 : Filter.Tendsto (fun t : ℕ => (1 - lam) ^ t) Filter.atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one h1ml_pos.le h1ml_lt
      simpa using h0.mul_const (s / σ)
    have hev : ∀ᶠ t : ℕ in Filter.atTop,
        (1 - lam) ^ t * (s / σ) < 2 * K / (r * Foundation.Bessel.R0 K) :=
      (tendsto_order.mp htend).2 (2 * K / (r * Foundation.Bessel.R0 K)) hcrit_pos
    rcases Filter.eventually_atTop.mp hev with ⟨T₀, hT₀⟩
    refine ⟨hgate_pos, T₀, fun t ht => ?_⟩
    have hbound : snrCosAlign ((1 - lam) ^ t * s) σ ≤ (1 - lam) ^ t * s / σ :=
      snrCosAlign_le_div_sigma (mul_nonneg (pow_nonneg h1ml_pos.le t) hs.le) hσ
    have hsub : snrCosAlign ((1 - lam) ^ t * s) σ < 2 * K / (r * Foundation.Bessel.R0 K) := by
      have hlt := hT₀ t ht
      calc
        snrCosAlign ((1 - lam) ^ t * s) σ ≤ (1 - lam) ^ t * s / σ := hbound
        _ = (1 - lam) ^ t * (s / σ) := by ring
        _ < 2 * K / (r * Foundation.Bessel.R0 K) := hlt
    unfold Foundation.Rung0.clrDrift
    have h1 : snrCosAlign ((1 - lam) ^ t * s) σ * (r * Foundation.Bessel.R0 K) < 2 * K :=
      (lt_div_iff₀ hrR0).mp hsub
    have h2 : snrCosAlign ((1 - lam) ^ t * s) σ * Foundation.Bessel.R0 K < 2 * K / r := by
      rw [lt_div_iff₀ hr]
      nlinarith
    exact mul_neg_of_pos_of_neg hη (by linarith)
  exact ⟨hpart1, hpart2, hpart3, hpart4⟩

/-! ## Section 2: Definitions & Helpers for `Edge 25b` (Procrustes Anchor Identifiability & A-Optimal SNR) -/

/-- Orthogonal matrix predicate `Qᵀ Q = I_r` on `Fin r`. -/
def IsOrthMat {r : ℕ} (Q : Matrix (Fin r) (Fin r) ℝ) : Prop :=
  Qᵀ * Q = 1

/-- Standard Euclidean inner product on `Fin r → ℝ`. -/
def vecDot {r : ℕ} (u v : Fin r → ℝ) : ℝ :=
  ∑ i : Fin r, u i * v i

/-- Standard squared Euclidean norm on `Fin r → ℝ`. -/
def vecNormSq {r : ℕ} (u : Fin r → ℝ) : ℝ :=
  ∑ i : Fin r, (u i) ^ 2

/-- Orthogonal Procrustes alignment score `J(Q) = ∑_k ⟨Q a_k, Q_* a_k⟩`. -/
def anchorAlignObj {r M : ℕ} (A : Fin M → Fin r → ℝ)
    (Q Qstar : Matrix (Fin r) (Fin r) ℝ) : ℝ :=
  ∑ k : Fin M, vecDot (Q.mulVec (A k)) (Qstar.mulVec (A k))

/-- Orthogonal Procrustes squared alignment error `∑_k ‖Q a_k - Q_* a_k‖²`. -/
def anchorAlignErrSq {r M : ℕ} (A : Fin M → Fin r → ℝ)
    (Q Qstar : Matrix (Fin r) (Fin r) ℝ) : ℝ :=
  ∑ k : Fin M, vecNormSq (Q.mulVec (A k) - Qstar.mulVec (A k))

/-- Total anchor signal energy `∑_k ‖a_k‖²`. -/
def anchorEnergy {r M : ℕ} (A : Fin M → Fin r → ℝ) : ℝ :=
  ∑ k : Fin M, vecNormSq (A k)

/-- Full-span anchor condition (`rank(Σ_A) = r`): every nonzero vector has strictly positive
    projection energy onto the anchor set. -/
def FullSpanAnchors {r M : ℕ} (A : Fin M → Fin r → ℝ) : Prop :=
  ∀ u : Fin r → ℝ, u ≠ 0 → 0 < ∑ k : Fin M, (vecDot u (A k)) ^ 2

/-- Householder reflection matrix `H_u = I - 2 u uᵀ` along unit vector `u`. -/
def householderMat {r : ℕ} (u : Fin r → ℝ) : Matrix (Fin r) (Fin r) ℝ :=
  1 - (2 : ℝ) • Matrix.of (fun i j => u i * u j)

/-- Diagonalized per-axis inverse-Gram-eigenvalue (A-optimality) variance model
    `(σ² / L) ∑_i λ_i⁻¹` for positive Gram eigenvalues `λ : Fin r → ℝ` under stationary
    `L`-frame coherent averaging with per-frame noise variance `σ²` (abstract linear/Fisher
    variance model, not the finite-sample nonlinear `O(r)` Procrustes distribution). -/
def anchorTraceMSE {r : ℕ} (L σ2 : ℝ) (lam : Fin r → ℝ) : ℝ :=
  (σ2 / L) * ∑ i : Fin r, (lam i)⁻¹

private lemma vecDot_eq_dotProduct {r : ℕ} (u v : Fin r → ℝ) :
    vecDot u v = u ⬝ᵥ v := rfl

private lemma vecNormSq_eq_dotProduct {r : ℕ} (u : Fin r → ℝ) :
    vecNormSq u = u ⬝ᵥ u := by
  simp only [vecNormSq, dotProduct, sq]

private lemma vecNormSq_nonneg {r : ℕ} (u : Fin r → ℝ) : 0 ≤ vecNormSq u :=
  Finset.sum_nonneg fun i _ => sq_nonneg (u i)

private lemma vecNormSq_eq_zero_iff {r : ℕ} (u : Fin r → ℝ) :
    vecNormSq u = 0 ↔ u = 0 := by
  constructor
  · intro h
    funext i
    have hi : (u i) ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg (u j))).mp h i (Finset.mem_univ i)
    exact sq_eq_zero_iff.mp hi
  · intro h
    simp [vecNormSq, h]

private lemma orthMat_preserves_dot {r : ℕ} {Q : Matrix (Fin r) (Fin r) ℝ} (hQ : IsOrthMat Q)
    (u v : Fin r → ℝ) :
    vecDot (Q.mulVec u) (Q.mulVec v) = vecDot u v := by
  rw [vecDot_eq_dotProduct, vecDot_eq_dotProduct, Matrix.dotProduct_mulVec,
    Matrix.vecMul_mulVec, hQ, Matrix.vecMul_one]

private lemma orthMat_preserves_normSq {r : ℕ} {Q : Matrix (Fin r) (Fin r) ℝ} (hQ : IsOrthMat Q)
    (u : Fin r → ℝ) :
    vecNormSq (Q.mulVec u) = vecNormSq u := by
  rw [vecNormSq_eq_dotProduct, vecNormSq_eq_dotProduct]
  exact orthMat_preserves_dot hQ u u

private lemma orthMat_mul {r : ℕ} {A B : Matrix (Fin r) (Fin r) ℝ}
    (hA : IsOrthMat A) (hB : IsOrthMat B) :
    IsOrthMat (A * B) := by
  unfold IsOrthMat at *
  rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Aᵀ A B, hA, Matrix.one_mul, hB]

private lemma householderMat_mulVec {r : ℕ} (u x : Fin r → ℝ) :
    (householderMat u).mulVec x = x - (2 * vecDot u x) • u := by
  funext i
  simp only [householderMat, Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec,
    Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  have hmv : (Matrix.of (fun a b => u a * u b)).mulVec x i = u i * vecDot u x := by
    simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, vecDot, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hmv]
  ring

private lemma householderMat_transpose {r : ℕ} (u : Fin r → ℝ) :
    (householderMat u)ᵀ = householderMat u := by
  ext i j
  simp [householderMat, Matrix.transpose_apply, Matrix.one_apply, eq_comm, mul_comm]

private lemma householderMat_mul_self {r : ℕ} {u : Fin r → ℝ} (hu : vecNormSq u = 1) :
    householderMat u * householderMat u = 1 := by
  ext i j
  have h1 : (householderMat u * householderMat u).mulVec (Pi.single j 1) i =
      (1 : Matrix (Fin r) (Fin r) ℝ).mulVec (Pi.single j 1) i := by
    rw [← Matrix.mulVec_mulVec, householderMat_mulVec, householderMat_mulVec]
    set x : Fin r → ℝ := Pi.single j 1
    have hdot : vecDot u (x - (2 * vecDot u x) • u) = -vecDot u x := by
      unfold vecDot
      have hsplit : ∑ k : Fin r, u k * (x k - (2 * vecDot u x) * u k) =
          (∑ k : Fin r, u k * x k) - (2 * vecDot u x) * (∑ k : Fin r, (u k) ^ 2) := by
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun k _ => by ring
      change ∑ k : Fin r, u k * (x k - (2 * vecDot u x) * u k) = -vecDot u x
      rw [hsplit]
      change vecDot u x - 2 * vecDot u x * vecNormSq u = -vecDot u x
      rw [hu]
      ring
    rw [hdot]
    simp only [Matrix.one_mulVec, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  simpa [Matrix.mulVec_single] using h1

private lemma householderMat_isOrth {r : ℕ} {u : Fin r → ℝ} (hu : vecNormSq u = 1) :
    IsOrthMat (householderMat u) := by
  unfold IsOrthMat
  rw [householderMat_transpose, householderMat_mul_self hu]

private lemma am_hm_inv_sum_ge {r : ℕ} (hr : 0 < r) {lam : Fin r → ℝ}
    (hlam : ∀ i : Fin r, 0 < lam i) :
    (r : ℝ) ^ 2 / (∑ i : Fin r, lam i) ≤ ∑ i : Fin r, (lam i)⁻¹ ∧
    ((r : ℝ) ^ 2 / (∑ i : Fin r, lam i) = ∑ i : Fin r, (lam i)⁻¹ ↔
      ∀ i : Fin r, lam i = (∑ j : Fin r, lam j) / (r : ℝ)) := by
  have hB : 0 < ∑ i : Fin r, lam i := by
    haveI : Nonempty (Fin r) := ⟨⟨0, hr⟩⟩
    exact Finset.sum_pos (fun i _ => hlam i) Finset.univ_nonempty
  have hr_pos : (0 : ℝ) < (r : ℝ) := Nat.cast_pos.mpr hr
  -- Exact sum-of-squares algebraic witness:
  -- `(∑ lam) * (∑ lam⁻¹) - r² = ∑_i (√(B/r / lam_i) - √(lam_i / (B/r)))² ...`
  -- Even cleaner: `∑_i (lam_i / (B/r) + (B/r) / lam_i - 2) = (∑ lam)/(B/r) + (B/r)*(∑ lam⁻¹) - 2r`!
  set c : ℝ := (∑ j : Fin r, lam j) / (r : ℝ)
  have hc : 0 < c := div_pos hB hr_pos
  have hident :
      ∑ i : Fin r, (lam i - c) ^ 2 / (c * lam i) =
        c * (∑ i : Fin r, (lam i)⁻¹) - (r : ℝ) := by
    have hterm : ∀ i : Fin r,
        (lam i - c) ^ 2 / (c * lam i) = lam i / c + c * (lam i)⁻¹ - 2 := by
      intro i
      have hli := (hlam i).ne'
      field_simp [hc.ne', hli]
      ring
    calc
      ∑ i : Fin r, (lam i - c) ^ 2 / (c * lam i)
          = ∑ i : Fin r, (lam i / c + c * (lam i)⁻¹ - 2) :=
              Finset.sum_congr rfl fun i _ => hterm i
      _ = (∑ i : Fin r, lam i) / c + c * (∑ i : Fin r, (lam i)⁻¹) - 2 * (r : ℝ) := by
              rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.sum_div,
                ← Finset.mul_sum]
              simp [Finset.sum_const, nsmul_eq_mul]
              ring
      _ = c * (∑ i : Fin r, (lam i)⁻¹) - (r : ℝ) := by
              have hBc : (∑ i : Fin r, lam i) / c = (r : ℝ) := by
                dsimp only [c]
                field_simp [hB.ne', hr_pos.ne']
              rw [hBc]
              ring
  have hsum_nn : 0 ≤ ∑ i : Fin r, (lam i - c) ^ 2 / (c * lam i) :=
    Finset.sum_nonneg fun i _ => div_nonneg (sq_nonneg _) (mul_pos hc (hlam i)).le
  have hle : (r : ℝ) ^ 2 / (∑ i : Fin r, lam i) ≤ ∑ i : Fin r, (lam i)⁻¹ := by
    have h1 : (r : ℝ) ≤ c * ∑ i : Fin r, (lam i)⁻¹ := by linarith
    rw [div_le_iff₀ hB]
    have h2 : c * (r : ℝ) = ∑ i : Fin r, lam i := by
      dsimp only [c]
      field_simp [hr_pos.ne']
    nlinarith [mul_le_mul_of_nonneg_left h1 hr_pos.le]
  refine ⟨hle, ?_⟩
  constructor
  · intro heq i
    have hzero : c * (∑ j : Fin r, (lam j)⁻¹) - (r : ℝ) = 0 := by
      rw [← heq]
      dsimp only [c]
      field_simp [hB.ne', hr_pos.ne']
      ring
    rw [← hident] at hzero
    have hi : (lam i - c) ^ 2 / (c * lam i) = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg
        (fun j _ => div_nonneg (sq_nonneg _) (mul_pos hc (hlam j)).le)).mp
        hzero i (Finset.mem_univ i)
    have hnum : (lam i - c) ^ 2 = 0 :=
      (div_eq_zero_iff.mp hi).resolve_right (mul_pos hc (hlam i)).ne'
    linarith [sq_eq_zero_iff.mp hnum]
  · intro hall
    have hzero : ∑ i : Fin r, (lam i - c) ^ 2 / (c * lam i) = 0 :=
      Finset.sum_eq_zero fun i _ => by rw [hall i]; simp
    have _hcr : c * (∑ i : Fin r, (lam i)⁻¹) = (r : ℝ) := by linarith
    rw [div_eq_iff hB.ne']
    have h2 : c * (r : ℝ) = ∑ i : Fin r, lam i := by
      dsimp only [c]
      field_simp [hr_pos.ne']
    nlinarith [_hcr]

/-- **Edge 25b — Sentence-Anchor Orthogonal Procrustes Identifiability, 1D/2D Rank-Deficient Blind-Spot Obstructions, Diagonalized A-Optimal Design & Sentence-Duration SNR Law.**
    1. **Exact Procrustes Identity & Global Optimality:** For all `Q, Q_* ∈ O(r)`,
       `anchorAlignErrSq A Q Q_* = 2 anchorEnergy A - 2 anchorAlignObj A Q Q_*` and
       `anchorAlignObj A Q Q_* ≤ anchorEnergy A = anchorAlignObj A Q_* Q_*`;
    2. **Exact `O(r)` Global Uniqueness Biconditional:** For any `Q_* ∈ O(r)`,
       `FullSpanAnchors A ↔ (∀ Q ∈ O(r), anchorAlignObj A Q Q_* = anchorEnergy A → Q = Q_*)`,
       and under `FullSpanAnchors A` every `Q ≠ Q_*` in `O(r)` is strictly suboptimal;
    3. **Basis-Free 1D & 2D Rank-Deficient Blind-Spot Obstructions:**
       - For any unit vector `u` orthogonal to all anchors (`∀ k, ⟨u, a_k⟩ = 0`), the single
         Householder reflection perturbation `Q₁ = Q_* H_u ∈ O(r)` satisfies `Q₁ ≠ Q_*` and
         `anchorAlignObj A Q₁ Q_* = anchorEnergy A` (giving the exact `O(r)` codimension-1 converse);
       - Whenever orthonormal `u, v ∈ ℝ^r` are orthogonal to all anchors, the two-reflection
         perturbation `Q' = Q_* (H_u H_v) ∈ O(r)` (applying a `180°` two-reflection rotation in
         `span(u, v)`) satisfies `Q' ≠ Q_*` and `anchorAlignObj A Q' Q_* = anchorEnergy A`;
    4. **Diagonalized A-Optimal Per-Axis Variance Model, `r²` Subspace Scaling & Sentence-Over-Word
       Duration Gain:** Under the diagonalized per-axis inverse-Gram-eigenvalue variance model
       `anchorTraceMSE L σ² λ = (σ² / L) ∑_i λ_i⁻¹` for stationary `L`-frame averaging with trace
       budget `B = ∑_i λ_i`, `anchorTraceMSE L σ² λ ≥ σ² r² / (L B)` with equality iff
       `∀ i, λ_i = B / r` (isotropic orthogonal anchors); under balanced anchors, this variance
       grows strictly quadratically with subspace rank `r` and strictly shrinks by factor
       `L_word / L_sent < 1` for longer coherent sentence anchors (`L_sent > L_word`). -/
theorem sentence_anchor_procrustes_identifiability_and_a_optimal_snr_law :
    -- (1) Exact orthogonal Procrustes squared-error identity & global optimality
    (∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Q Qstar : Matrix (Fin r) (Fin r) ℝ),
      IsOrthMat Q → IsOrthMat Qstar →
      anchorAlignErrSq A Q Qstar = 2 * anchorEnergy A - 2 * anchorAlignObj A Q Qstar ∧
      anchorAlignObj A Q Qstar ≤ anchorEnergy A ∧
      anchorAlignObj A Qstar Qstar = anchorEnergy A) ∧
    -- (2) Exact O(r) global uniqueness biconditional + strict suboptimality under full-span anchors
    (∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Qstar : Matrix (Fin r) (Fin r) ℝ),
      IsOrthMat Qstar →
      (FullSpanAnchors A ↔
        ∀ Q : Matrix (Fin r) (Fin r) ℝ,
          IsOrthMat Q → anchorAlignObj A Q Qstar = anchorEnergy A → Q = Qstar) ∧
      (FullSpanAnchors A → ∀ Q : Matrix (Fin r) (Fin r) ℝ,
        IsOrthMat Q → Q ≠ Qstar → anchorAlignObj A Q Qstar < anchorAlignObj A Qstar Qstar)) ∧
    -- (3) Basis-free 1D reflection and 2D two-reflection orthogonal blind-spot obstructions
    (∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Qstar : Matrix (Fin r) (Fin r) ℝ) (u : Fin r → ℝ),
      IsOrthMat Qstar → vecNormSq u = 1 → (∀ k : Fin M, vecDot u (A k) = 0) →
      let Q1 := Qstar * householderMat u
      IsOrthMat Q1 ∧ Q1 ≠ Qstar ∧ anchorAlignObj A Q1 Qstar = anchorEnergy A) ∧
    (∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Qstar : Matrix (Fin r) (Fin r) ℝ) (u v : Fin r → ℝ),
      IsOrthMat Qstar → vecNormSq u = 1 → vecNormSq v = 1 → vecDot u v = 0 →
      (∀ k : Fin M, vecDot u (A k) = 0 ∧ vecDot v (A k) = 0) →
      let Q' := Qstar * (householderMat u * householderMat v)
      IsOrthMat Q' ∧ Q' ≠ Qstar ∧ anchorAlignObj A Q' Qstar = anchorEnergy A) ∧
    -- (4) Diagonalized A-optimal balanced orthogonal design, r² scaling & sentence duration gain
    (∀ {r : ℕ} (hr : 0 < r) (L σ2 : ℝ) (lam : Fin r → ℝ),
      0 < L → 0 < σ2 → (∀ i : Fin r, 0 < lam i) →
      let B := ∑ i : Fin r, lam i
      σ2 * (r : ℝ) ^ 2 / (L * B) ≤ anchorTraceMSE L σ2 lam ∧
      (σ2 * (r : ℝ) ^ 2 / (L * B) = anchorTraceMSE L σ2 lam ↔
        ∀ i : Fin r, lam i = B / (r : ℝ))) ∧
    (∀ (r1 r2 : ℕ) (L_word L_sent σ2 B : ℝ),
      0 < r1 → r1 < r2 → 0 < L_word → L_word < L_sent → 0 < σ2 → 0 < B →
      σ2 * (r1 : ℝ) ^ 2 / (L_sent * B) < σ2 * (r2 : ℝ) ^ 2 / (L_sent * B) ∧
      σ2 * (r1 : ℝ) ^ 2 / (L_sent * B) < σ2 * (r1 : ℝ) ^ 2 / (L_word * B) ∧
      (σ2 * (r1 : ℝ) ^ 2 / (L_sent * B)) / (σ2 * (r1 : ℝ) ^ 2 / (L_word * B)) =
        L_word / L_sent) := by
  have hpart1 :
      ∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Q Qstar : Matrix (Fin r) (Fin r) ℝ),
        IsOrthMat Q → IsOrthMat Qstar →
        anchorAlignErrSq A Q Qstar = 2 * anchorEnergy A - 2 * anchorAlignObj A Q Qstar ∧
        anchorAlignObj A Q Qstar ≤ anchorEnergy A ∧
        anchorAlignObj A Qstar Qstar = anchorEnergy A := by
    intro r M A Q Qstar hQ hQs
    have herr : anchorAlignErrSq A Q Qstar = 2 * anchorEnergy A - 2 * anchorAlignObj A Q Qstar := by
      unfold anchorAlignErrSq anchorEnergy anchorAlignObj
      have hterm : ∀ k : Fin M,
          vecNormSq (Q.mulVec (A k) - Qstar.mulVec (A k)) =
            2 * vecNormSq (A k) - 2 * vecDot (Q.mulVec (A k)) (Qstar.mulVec (A k)) := by
        intro k
        have hexp : vecNormSq (Q.mulVec (A k) - Qstar.mulVec (A k)) =
            vecNormSq (Q.mulVec (A k)) + vecNormSq (Qstar.mulVec (A k)) -
              2 * vecDot (Q.mulVec (A k)) (Qstar.mulVec (A k)) := by
          unfold vecNormSq vecDot
          rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun i _ => by simp only [Pi.sub_apply]; ring
        rw [hexp, orthMat_preserves_normSq hQ, orthMat_preserves_normSq hQs]
        ring
      calc
        ∑ k : Fin M, vecNormSq (Q.mulVec (A k) - Qstar.mulVec (A k))
            = ∑ k : Fin M, (2 * vecNormSq (A k) -
                2 * vecDot (Q.mulVec (A k)) (Qstar.mulVec (A k))) :=
              Finset.sum_congr rfl fun k _ => hterm k
        _ = 2 * ∑ k : Fin M, vecNormSq (A k) -
              2 * ∑ k : Fin M, vecDot (Q.mulVec (A k)) (Qstar.mulVec (A k)) := by
              rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
    have herr_nn : 0 ≤ anchorAlignErrSq A Q Qstar :=
      Finset.sum_nonneg fun k _ => vecNormSq_nonneg _
    have hmax : anchorAlignObj A Qstar Qstar = anchorEnergy A := by
      unfold anchorAlignObj anchorEnergy
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [orthMat_preserves_dot hQs, vecDot_eq_dotProduct, vecNormSq_eq_dotProduct]
    exact ⟨herr, by linarith, hmax⟩
  have hpart3a :
      ∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Qstar : Matrix (Fin r) (Fin r) ℝ) (u : Fin r → ℝ),
        IsOrthMat Qstar → vecNormSq u = 1 → (∀ k : Fin M, vecDot u (A k) = 0) →
        let Q1 := Qstar * householderMat u
        IsOrthMat Q1 ∧ Q1 ≠ Qstar ∧ anchorAlignObj A Q1 Qstar = anchorEnergy A := by
    intro r M A Qstar u hQs hu horth
    dsimp only
    set H := householderMat u
    set Q1 := Qstar * H
    have hQ1_orth : IsOrthMat Q1 := orthMat_mul hQs (householderMat_isOrth hu)
    have hHu : H.mulVec u = -u := by
      dsimp only [H]
      rw [householderMat_mulVec u u, vecDot_eq_dotProduct, ← vecNormSq_eq_dotProduct, hu]
      funext i
      simp only [Pi.sub_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul]
      ring
    have hne : Q1 ≠ Qstar := by
      intro heq
      have hmul : Q1.mulVec u = Qstar.mulVec u := by rw [heq]
      have hneg : Qstar.mulVec (-u) = Qstar.mulVec u := by
        calc
          Qstar.mulVec (-u) = Qstar.mulVec (H.mulVec u) := by rw [hHu]
          _ = Q1.mulVec u := by rw [Matrix.mulVec_mulVec]
          _ = Qstar.mulVec u := hmul
      have h2 : (2 : ℝ) • Qstar.mulVec u = 0 := by
        rw [Matrix.mulVec_neg] at hneg
        funext i
        have hi := congrFun hneg i
        simp only [Pi.neg_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hi ⊢
        linarith
      have hQu0 : Qstar.mulVec u = 0 := by
        funext i
        have hi := congrFun h2 i
        simp only [Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hi ⊢
        linarith
      have hns0 : vecNormSq u = 0 := by
        rw [← orthMat_preserves_normSq hQs u, hQu0]
        exact (vecNormSq_eq_zero_iff 0).mpr rfl
      linarith
    have hobj : anchorAlignObj A Q1 Qstar = anchorEnergy A := by
      unfold anchorAlignObj anchorEnergy
      refine Finset.sum_congr rfl fun k _ => ?_
      have hHA : H.mulVec (A k) = A k := by
        dsimp only [H]
        rw [householderMat_mulVec u (A k), horth k]
        simp only [mul_zero, zero_smul, sub_zero]
      change vecDot ((Qstar * H).mulVec (A k)) (Qstar.mulVec (A k)) = vecNormSq (A k)
      rw [← Matrix.mulVec_mulVec, hHA, orthMat_preserves_dot hQs,
        vecDot_eq_dotProduct, vecNormSq_eq_dotProduct]
    exact ⟨hQ1_orth, hne, hobj⟩
  have hpart2 :
      ∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Qstar : Matrix (Fin r) (Fin r) ℝ),
        IsOrthMat Qstar →
        (FullSpanAnchors A ↔
          ∀ Q : Matrix (Fin r) (Fin r) ℝ,
            IsOrthMat Q → anchorAlignObj A Q Qstar = anchorEnergy A → Q = Qstar) ∧
        (FullSpanAnchors A → ∀ Q : Matrix (Fin r) (Fin r) ℝ,
          IsOrthMat Q → Q ≠ Qstar → anchorAlignObj A Q Qstar < anchorAlignObj A Qstar Qstar) := by
    intro r M A Qstar hQs
    have hfwd : FullSpanAnchors A → ∀ Q : Matrix (Fin r) (Fin r) ℝ,
        IsOrthMat Q → anchorAlignObj A Q Qstar = anchorEnergy A → Q = Qstar := by
      intro hspan Q hQ heq
      have hp1 := hpart1 A Q Qstar hQ hQs
      have herr0 : anchorAlignErrSq A Q Qstar = 0 := by linarith [hp1.1]
      have hk0 : ∀ k : Fin M, Q.mulVec (A k) - Qstar.mulVec (A k) = 0 := by
        intro k
        have hns : vecNormSq (Q.mulVec (A k) - Qstar.mulVec (A k)) = 0 :=
          (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => vecNormSq_nonneg _)).mp
            herr0 k (Finset.mem_univ k)
        exact (vecNormSq_eq_zero_iff _).mp hns
      ext i j
      have hrow_zero : (fun m : Fin r => Q i m - Qstar i m) = 0 := by
        by_contra hne
        have hpos := hspan (fun m => Q i m - Qstar i m) hne
        have hsum0 : ∑ k : Fin M, (vecDot (fun m => Q i m - Qstar i m) (A k)) ^ 2 = 0 := by
          refine Finset.sum_eq_zero fun k _ => ?_
          have hki := congrFun (hk0 k) i
          have hdot : vecDot (fun m => Q i m - Qstar i m) (A k) = 0 := by
            unfold vecDot
            have : (Q.mulVec (A k) - Qstar.mulVec (A k)) i =
                ∑ m : Fin r, (Q i m - Qstar i m) * A k m := by
              simp only [Pi.sub_apply, Matrix.mulVec, dotProduct, ← Finset.sum_sub_distrib]
              refine Finset.sum_congr rfl fun m _ => by ring
            rw [← this, hki]
            rfl
          rw [hdot, zero_pow (by norm_num)]
        linarith
      have hij := congrFun hrow_zero j
      simp only [Pi.zero_apply] at hij
      linarith
    have hbwd : (∀ Q : Matrix (Fin r) (Fin r) ℝ,
        IsOrthMat Q → anchorAlignObj A Q Qstar = anchorEnergy A → Q = Qstar) →
        FullSpanAnchors A := by
      intro huniq u hu
      have hnn : 0 ≤ ∑ k : Fin M, (vecDot u (A k)) ^ 2 :=
        Finset.sum_nonneg fun k _ => sq_nonneg _
      by_contra hle
      have hsum0 : ∑ k : Fin M, (vecDot u (A k)) ^ 2 = 0 := by linarith
      have horth_u : ∀ k : Fin M, vecDot u (A k) = 0 := fun k =>
        sq_eq_zero_iff.mp ((Finset.sum_eq_zero_iff_of_nonneg
          (fun j _ => sq_nonneg _)).mp hsum0 k (Finset.mem_univ k))
      have hns_pos : 0 < vecNormSq u :=
        lt_of_le_of_ne (vecNormSq_nonneg u) (fun h => hu ((vecNormSq_eq_zero_iff u).mp h.symm))
      set nrm := Real.sqrt (vecNormSq u)
      set u_hat : Fin r → ℝ := (nrm⁻¹) • u
      have hu_unit : vecNormSq u_hat = 1 := by
        unfold vecNormSq
        have hterm : ∀ i : Fin r, (u_hat i) ^ 2 = (nrm ^ 2)⁻¹ * (u i) ^ 2 := by
          intro i
          simp only [u_hat, Pi.smul_apply, smul_eq_mul]
          ring
        calc
          ∑ i : Fin r, (u_hat i) ^ 2 = ∑ i : Fin r, (nrm ^ 2)⁻¹ * (u i) ^ 2 :=
            Finset.sum_congr rfl fun i _ => hterm i
          _ = (nrm ^ 2)⁻¹ * vecNormSq u := by rw [← Finset.mul_sum]; rfl
          _ = 1 := by
            have hsq : nrm ^ 2 = vecNormSq u := Real.sq_sqrt hns_pos.le
            rw [hsq]
            exact inv_mul_cancel₀ hns_pos.ne'
      have horth_hat : ∀ k : Fin M, vecDot u_hat (A k) = 0 := by
        intro k
        unfold vecDot
        calc
          ∑ i : Fin r, u_hat i * A k i = nrm⁻¹ * ∑ i : Fin r, u i * A k i := by
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun i _ => by
              simp only [u_hat, Pi.smul_apply, smul_eq_mul]; ring
          _ = nrm⁻¹ * vecDot u (A k) := rfl
          _ = 0 := by rw [horth_u k, mul_zero]
      have h1d := hpart3a A Qstar u_hat hQs hu_unit horth_hat
      exact h1d.2.1 (huniq (Qstar * householderMat u_hat) h1d.1 h1d.2.2)
    refine ⟨⟨hfwd, hbwd⟩, fun hspan Q hQ hne => ?_⟩
    have hp1 := hpart1 A Q Qstar hQ hQs
    rw [hp1.2.2]
    exact lt_of_le_of_ne hp1.2.1 (fun h => hne (hfwd hspan Q hQ h))
  have hpart3 :
      ∀ {r M : ℕ} (A : Fin M → Fin r → ℝ) (Qstar : Matrix (Fin r) (Fin r) ℝ) (u v : Fin r → ℝ),
        IsOrthMat Qstar → vecNormSq u = 1 → vecNormSq v = 1 → vecDot u v = 0 →
        (∀ k : Fin M, vecDot u (A k) = 0 ∧ vecDot v (A k) = 0) →
        let Q' := Qstar * (householderMat u * householderMat v)
        IsOrthMat Q' ∧ Q' ≠ Qstar ∧ anchorAlignObj A Q' Qstar = anchorEnergy A := by
    intro r M A Qstar u v hQs hu hv huv horth
    dsimp only
    set G := householderMat u * householderMat v
    set Q' := Qstar * G
    have hG_orth : IsOrthMat G := orthMat_mul (householderMat_isOrth hu) (householderMat_isOrth hv)
    have hQ'_orth : IsOrthMat Q' := orthMat_mul hQs hG_orth
    have hGu : G.mulVec u = -u := by
      dsimp only [G]
      rw [← Matrix.mulVec_mulVec, householderMat_mulVec v u,
        show vecDot v u = 0 by
          unfold vecDot at huv ⊢
          rw [← huv]
          exact Finset.sum_congr rfl fun i _ => mul_comm _ _]
      simp only [mul_zero, zero_smul, sub_zero]
      rw [householderMat_mulVec u u, vecDot_eq_dotProduct, ← vecNormSq_eq_dotProduct, hu]
      funext i
      simp only [Pi.sub_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul]
      ring
    have hne : Q' ≠ Qstar := by
      intro heq
      have hmul : Q'.mulVec u = Qstar.mulVec u := by rw [heq]
      have hneg : Qstar.mulVec (-u) = Qstar.mulVec u := by
        calc
          Qstar.mulVec (-u) = Qstar.mulVec (G.mulVec u) := by rw [hGu]
          _ = Q'.mulVec u := by rw [Matrix.mulVec_mulVec]
          _ = Qstar.mulVec u := hmul
      have h2 : (2 : ℝ) • Qstar.mulVec u = 0 := by
        rw [Matrix.mulVec_neg] at hneg
        funext i
        have hi := congrFun hneg i
        simp only [Pi.neg_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hi ⊢
        linarith
      have hQu0 : Qstar.mulVec u = 0 := by
        funext i
        have hi := congrFun h2 i
        simp only [Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hi ⊢
        linarith
      have hns0 : vecNormSq u = 0 := by
        rw [← orthMat_preserves_normSq hQs u, hQu0]
        exact (vecNormSq_eq_zero_iff 0).mpr rfl
      linarith
    have hobj : anchorAlignObj A Q' Qstar = anchorEnergy A := by
      unfold anchorAlignObj anchorEnergy
      refine Finset.sum_congr rfl fun k _ => ?_
      have hGA : G.mulVec (A k) = A k := by
        dsimp only [G]
        rw [← Matrix.mulVec_mulVec, householderMat_mulVec v (A k), (horth k).2]
        simp only [mul_zero, zero_smul, sub_zero]
        rw [householderMat_mulVec u (A k), (horth k).1]
        simp only [mul_zero, zero_smul, sub_zero]
      change vecDot ((Qstar * G).mulVec (A k)) (Qstar.mulVec (A k)) = vecNormSq (A k)
      rw [← Matrix.mulVec_mulVec, hGA, orthMat_preserves_dot hQs,
        vecDot_eq_dotProduct, vecNormSq_eq_dotProduct]
    exact ⟨hQ'_orth, hne, hobj⟩
  have hpart4 :
      ∀ {r : ℕ} (hr : 0 < r) (L σ2 : ℝ) (lam : Fin r → ℝ),
        0 < L → 0 < σ2 → (∀ i : Fin r, 0 < lam i) →
        let B := ∑ i : Fin r, lam i
        σ2 * (r : ℝ) ^ 2 / (L * B) ≤ anchorTraceMSE L σ2 lam ∧
        (σ2 * (r : ℝ) ^ 2 / (L * B) = anchorTraceMSE L σ2 lam ↔
          ∀ i : Fin r, lam i = B / (r : ℝ)) := by
    intro r hr L σ2 lam hL hσ hlam
    dsimp only
    have ham := am_hm_inv_sum_ge hr hlam
    have hfac : 0 < σ2 / L := div_pos hσ hL
    have hlhs : σ2 * (r : ℝ) ^ 2 / (L * ∑ i : Fin r, lam i) =
        (σ2 / L) * ((r : ℝ) ^ 2 / ∑ i : Fin r, lam i) := by ring
    unfold anchorTraceMSE
    rw [hlhs]
    refine ⟨mul_le_mul_of_nonneg_left ham.1 hfac.le, ?_⟩
    rw [mul_right_inj' hfac.ne']
    exact ham.2
  have hpart5 :
      ∀ (r1 r2 : ℕ) (L_word L_sent σ2 B : ℝ),
        0 < r1 → r1 < r2 → 0 < L_word → L_word < L_sent → 0 < σ2 → 0 < B →
        σ2 * (r1 : ℝ) ^ 2 / (L_sent * B) < σ2 * (r2 : ℝ) ^ 2 / (L_sent * B) ∧
        σ2 * (r1 : ℝ) ^ 2 / (L_sent * B) < σ2 * (r1 : ℝ) ^ 2 / (L_word * B) ∧
        (σ2 * (r1 : ℝ) ^ 2 / (L_sent * B)) / (σ2 * (r1 : ℝ) ^ 2 / (L_word * B)) =
          L_word / L_sent := by
    intro r1 r2 L_word L_sent σ2 B hr1 hr12 hLw hLws hσ hB
    have hr1_pos : (0 : ℝ) < (r1 : ℝ) := Nat.cast_pos.mpr hr1
    have hr12_r : (r1 : ℝ) < (r2 : ℝ) := Nat.cast_lt.mpr hr12
    have hLs_pos : 0 < L_sent := lt_trans hLw hLws
    have hnum_pos : 0 < σ2 * (r1 : ℝ) ^ 2 := mul_pos hσ (sq_pos_of_pos hr1_pos)
    refine ⟨?_, ?_, ?_⟩
    · apply div_lt_div_of_pos_right _ (mul_pos hLs_pos hB)
      exact mul_lt_mul_of_pos_left (sq_lt_sq' (by linarith) hr12_r) hσ
    · exact div_lt_div_of_pos_left hnum_pos (mul_pos hLw hB) (mul_lt_mul_of_pos_right hLws hB)
    · field_simp [hσ.ne', hr1_pos.ne', hLs_pos.ne', hLw.ne', hB.ne']
  exact ⟨hpart1, hpart2, hpart3a, hpart3, hpart4, hpart5⟩

/-! ## Section 3: Definitions & Helpers for `Edge 25c` (Fiber-Gauge Steering Efficiency Under Misalignment) -/

/-- Expected true semantic observable `E_*` under Living Mind's fiber-gauge distribution
    tilted by an aligned or misaligned EEG energy `E_mis`. -/
def steeredTrueMean {V R : ℕ} (π : Fin V → Fin R) (p E_mis E_star : Fin V → ℝ) (β : ℝ) : ℝ :=
  ∑ v : Fin V, fiberGaugeDist π p E_mis β v * E_star v

/-- Within-fiber prior conditional covariance of observables `F, G` under `p` (at `β = 0`). -/
def fiberPriorCov {V R : ℕ} (π : Fin V → Fin R) (p F G : Fin V → ℝ) (r : Fin R) : ℝ :=
  ∑ v ∈ fiberSet π r,
    fiberCondProb π p (fun _ => 0) 0 r v *
      (F v - fiberMean π p F 0 r) * (G v - fiberMean π p G 0 r)

/-- Total fiber-weighted prior conditional covariance `∑_r P_r Cov_{p|r}(F, G)`. -/
def fiberTotalPriorCov {V R : ℕ} (π : Fin V → Fin R) (p F G : Fin V → ℝ) : ℝ :=
  ∑ r : Fin R, fiberMass π p r * fiberPriorCov π p F G r

/-- Local semantic steering efficiency under the unit-norm spherical cosine constraint
    `η_orth² = 1 - ρ²` (`V_mis = ρ² V_s + (1 - ρ²) V_p`): first-order true semantic lift per
    unit `√(V_mis)`. -/
def steerEff (ρ V_s V_p : ℝ) : ℝ :=
  (ρ * V_s) / Real.sqrt (ρ ^ 2 * V_s + (1 - ρ ^ 2) * V_p)

/-- Local small-`β` quadratic KL fluency tax `(1/2) β² V_mis` at `β = Δ / (ρ V_s)` under
    the unit-norm spherical cosine constraint `η_orth² = 1 - ρ²` (`V_mis = ρ² V_s + (1 - ρ²) V_p`)
    needed to achieve a matched small first-order true semantic lift `Δ > 0`. -/
def matchedLiftKLTax (Δ ρ V_s V_p : ℝ) : ℝ :=
  (Δ ^ 2 / 2) * (ρ ^ 2 * V_s + (1 - ρ ^ 2) * V_p) / (ρ * V_s) ^ 2

private lemma sum_over_fibers_local {V R : ℕ} (π : Fin V → Fin R) (f : Fin V → ℝ) :
    ∑ v : Fin V, f v = ∑ r : Fin R, ∑ v ∈ fiberSet π r, f v := by
  classical
  exact (Finset.sum_fiberwise_of_maps_to
    (s := (Finset.univ : Finset (Fin V))) (t := (Finset.univ : Finset (Fin R)))
    (g := π) (f := f) (fun _ _ => Finset.mem_univ _)).symm

private lemma fiberZ_zero_eq_mass {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (r : Fin R) :
    fiberZ π p E 0 r = fiberMass π p r := by
  simp [fiberZ, fiberMass]

private lemma fiberCondProb_zero_eq {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ)
    (r : Fin R) (v : Fin V) :
    fiberCondProb π p E 0 r v = if π v = r then p v / fiberMass π p r else 0 := by
  simp only [fiberCondProb, zero_mul, Real.exp_zero, mul_one, fiberZ_zero_eq_mass]

private lemma fiberCondProb_zero_sum_one {V R : ℕ} (π : Fin V → Fin R)
    (p : Fin V → ℝ) {r : Fin R} (hr : 0 < fiberMass π p r) :
    ∑ v ∈ fiberSet π r, fiberCondProb π p (fun _ => 0) 0 r v = 1 := by
  have hcongr : ∑ v ∈ fiberSet π r, fiberCondProb π p (fun _ => 0) 0 r v =
      ∑ v ∈ fiberSet π r, p v / fiberMass π p r :=
    Finset.sum_congr rfl fun v hv => by
      rw [fiberCondProb_zero_eq, if_pos (Finset.mem_filter.mp hv).2]
  rw [hcongr, ← Finset.sum_div]
  exact div_self hr.ne'

private lemma fiberPriorCov_self_eq_var {V R : ℕ} (π : Fin V → Fin R) (p F : Fin V → ℝ)
    (r : Fin R) :
    fiberPriorCov π p F F r = fiberVar π p F 0 r := by
  unfold fiberPriorCov fiberVar
  refine Finset.sum_congr rfl fun v _ => ?_
  rw [fiberCondProb_zero_eq, fiberCondProb_zero_eq]
  ring

private lemma fiberTotalPriorCov_self_eq_var {V R : ℕ} (π : Fin V → Fin R) (p F : Fin V → ℝ) :
    fiberTotalPriorCov π p F F = fiberTotalVar π p F 0 := by
  unfold fiberTotalPriorCov fiberTotalVar
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [fiberPriorCov_self_eq_var]

private lemma fiberTotalPriorCov_comm {V R : ℕ} (π : Fin V → Fin R) (p F G : Fin V → ℝ) :
    fiberTotalPriorCov π p F G = fiberTotalPriorCov π p G F := by
  unfold fiberTotalPriorCov fiberPriorCov
  refine Finset.sum_congr rfl fun r _ => ?_
  congr 1
  refine Finset.sum_congr rfl fun v _ => by ring

private lemma fiberTotalPriorCov_add_left {V R : ℕ} (π : Fin V → Fin R)
    (p F1 F2 G : Fin V → ℝ) :
    fiberTotalPriorCov π p (fun v => F1 v + F2 v) G =
      fiberTotalPriorCov π p F1 G + fiberTotalPriorCov π p F2 G := by
  unfold fiberTotalPriorCov fiberPriorCov
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [← mul_add]
  congr 1
  have hmean : fiberMean π p (fun v => F1 v + F2 v) 0 r =
      fiberMean π p F1 0 r + fiberMean π p F2 0 r := by
    unfold fiberMean
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun v _ => ?_
    rw [fiberCondProb_zero_eq, fiberCondProb_zero_eq, fiberCondProb_zero_eq]
    ring
  rw [hmean, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun v _ => by ring

private lemma fiberTotalPriorCov_smul_left {V R : ℕ} (π : Fin V → Fin R)
    (p F G : Fin V → ℝ) (c : ℝ) :
    fiberTotalPriorCov π p (fun v => c * F v) G = c * fiberTotalPriorCov π p F G := by
  unfold fiberTotalPriorCov fiberPriorCov
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun r _ => ?_
  have hmean : fiberMean π p (fun v => c * F v) 0 r = c * fiberMean π p F 0 r := by
    unfold fiberMean
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun v _ => ?_
    rw [fiberCondProb_zero_eq, fiberCondProb_zero_eq]
    ring
  rw [hmean]
  have hinner :
      ∑ v ∈ fiberSet π r,
        fiberCondProb π p (fun _ => 0) 0 r v * (c * F v - c * fiberMean π p F 0 r) *
          (G v - fiberMean π p G 0 r) =
      c * ∑ v ∈ fiberSet π r,
        fiberCondProb π p (fun _ => 0) 0 r v * (F v - fiberMean π p F 0 r) *
          (G v - fiberMean π p G 0 r) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun v _ => by ring
  rw [hinner]
  ring

private lemma fiberZ_hasDerivAt_zero {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ) (r : Fin R) :
    HasDerivAt (fun β => fiberZ π p E β r) (∑ v ∈ fiberSet π r, p v * E v) 0 := by
  unfold fiberZ
  have hterm : ∀ v ∈ fiberSet π r,
      HasDerivAt (fun β => p v * Real.exp (β * E v)) (p v * E v) 0 := by
    intro v _
    have h1 : HasDerivAt (fun β : ℝ => β * E v) (E v) 0 := by
      simpa using (hasDerivAt_id (0 : ℝ)).mul_const (E v)
    have h2 : HasDerivAt (fun β : ℝ => Real.exp (β * E v)) (Real.exp (0 * E v) * E v) 0 :=
      h1.exp
    simpa [zero_mul, Real.exp_zero] using h2.const_mul (p v)
  simpa using HasDerivAt.fun_sum hterm

private lemma steeredTrueMean_hasDerivAt_zero {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : ∀ v, 0 < p v) (E_mis E_star : Fin V → ℝ) :
    HasDerivAt (steeredTrueMean π p E_mis E_star) (fiberTotalPriorCov π p E_mis E_star) 0 := by
  have hfun : steeredTrueMean π p E_mis E_star =
      fun β => ∑ r : Fin R,
        (fiberMass π p r * (∑ v ∈ fiberSet π r, p v * Real.exp (β * E_mis v) * E_star v)) /
          fiberZ π p E_mis β r := by
    funext β
    unfold steeredTrueMean
    rw [sum_over_fibers_local π]
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [Finset.mul_sum, Finset.sum_div]
    refine Finset.sum_congr rfl fun v hv => ?_
    have hπ : π v = r := (Finset.mem_filter.mp hv).2
    simp only [fiberGaugeDist, fiberCondProb, hπ, ↓reduceIte]
    ring
  rw [hfun]
  unfold fiberTotalPriorCov
  have hsum := HasDerivAt.fun_sum (u := (Finset.univ : Finset (Fin R)))
    (A := fun r β =>
      (fiberMass π p r * (∑ v ∈ fiberSet π r, p v * Real.exp (β * E_mis v) * E_star v)) /
        fiberZ π p E_mis β r)
    (A' := fun r => fiberMass π p r * fiberPriorCov π p E_mis E_star r)
    (x := (0 : ℝ))
    (fun r _ => by
      by_cases hne : (fiberSet π r).Nonempty
      · have hm : 0 < fiberMass π p r := Finset.sum_pos (fun v _ => hp v) hne
        have hZ0 : fiberZ π p E_mis 0 r = fiberMass π p r := fiberZ_zero_eq_mass π p E_mis r
        have hnum : HasDerivAt
            (fun β => fiberMass π p r *
              (∑ v ∈ fiberSet π r, p v * Real.exp (β * E_mis v) * E_star v))
            (fiberMass π p r * (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v)) 0 := by
          have hs : HasDerivAt
              (fun β => ∑ v ∈ fiberSet π r, p v * Real.exp (β * E_mis v) * E_star v)
              (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v) 0 := by
            refine HasDerivAt.fun_sum fun v _ => ?_
            have h1 : HasDerivAt (fun β : ℝ => β * E_mis v) (E_mis v) 0 := by
              simpa using (hasDerivAt_id (0 : ℝ)).mul_const (E_mis v)
            have h2 := ((h1.exp).const_mul (p v)).mul_const (E_star v)
            simpa [zero_mul, Real.exp_zero] using h2
          exact hs.const_mul (fiberMass π p r)
        have hden := fiberZ_hasDerivAt_zero π p E_mis r
        have hq := hnum.div hden (by rw [hZ0]; exact hm.ne')
        -- Show the quotient derivative equals `fiberMass π p r * fiberPriorCov π p E_mis E_star r`
        have hval_eq :
            ((fiberMass π p r * (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v)) *
                fiberZ π p E_mis 0 r -
              (fiberMass π p r * (∑ v ∈ fiberSet π r, p v * Real.exp (0 * E_mis v) * E_star v)) *
                (∑ v ∈ fiberSet π r, p v * E_mis v)) /
              (fiberZ π p E_mis 0 r) ^ 2 =
            fiberMass π p r * fiberPriorCov π p E_mis E_star r := by
          rw [hZ0]
          have hmean_mis : ∑ v ∈ fiberSet π r, p v * E_mis v =
              fiberMass π p r * fiberMean π p E_mis 0 r := by
            unfold fiberMean
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun v hv => ?_
            rw [fiberCondProb_zero_eq, if_pos (Finset.mem_filter.mp hv).2]
            field_simp [hm.ne']
          have hmean_star : ∑ v ∈ fiberSet π r, p v * Real.exp (0 * E_mis v) * E_star v =
              fiberMass π p r * fiberMean π p E_star 0 r := by
            unfold fiberMean
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun v hv => ?_
            rw [zero_mul, Real.exp_zero, mul_one, fiberCondProb_zero_eq,
              if_pos (Finset.mem_filter.mp hv).2]
            field_simp [hm.ne']
          have hcov_expand :
              fiberMass π p r * fiberPriorCov π p E_mis E_star r =
                (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v) -
                  fiberMass π p r * fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r := by
            unfold fiberPriorCov
            have h1 : fiberMass π p r *
                ∑ v ∈ fiberSet π r,
                  fiberCondProb π p (fun _ => 0) 0 r v *
                    (E_mis v - fiberMean π p E_mis 0 r) *
                    (E_star v - fiberMean π p E_star 0 r) =
                ∑ v ∈ fiberSet π r,
                  p v * ((E_mis v - fiberMean π p E_mis 0 r) *
                    (E_star v - fiberMean π p E_star 0 r)) := by
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun v hv => ?_
              rw [fiberCondProb_zero_eq, if_pos (Finset.mem_filter.mp hv).2]
              field_simp [hm.ne']
            rw [h1]
            have h2 : ∑ v ∈ fiberSet π r,
                p v * ((E_mis v - fiberMean π p E_mis 0 r) *
                  (E_star v - fiberMean π p E_star 0 r)) =
                (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v) -
                fiberMean π p E_star 0 r * (∑ v ∈ fiberSet π r, p v * E_mis v) -
                fiberMean π p E_mis 0 r * (∑ v ∈ fiberSet π r, p v * E_star v) +
                fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r *
                  (∑ v ∈ fiberSet π r, p v) := by
              have hsp : ∀ v : Fin V,
                  p v * ((E_mis v - fiberMean π p E_mis 0 r) *
                    (E_star v - fiberMean π p E_star 0 r)) =
                  p v * E_mis v * E_star v -
                  fiberMean π p E_star 0 r * (p v * E_mis v) -
                  fiberMean π p E_mis 0 r * (p v * E_star v) +
                  fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r * p v := fun v => by ring
              calc
                ∑ v ∈ fiberSet π r,
                    p v * ((E_mis v - fiberMean π p E_mis 0 r) *
                      (E_star v - fiberMean π p E_star 0 r))
                    = ∑ v ∈ fiberSet π r,
                        (p v * E_mis v * E_star v -
                          fiberMean π p E_star 0 r * (p v * E_mis v) -
                          fiberMean π p E_mis 0 r * (p v * E_star v) +
                          fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r * p v) :=
                      Finset.sum_congr rfl fun v _ => hsp v
                _ = (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v) -
                      fiberMean π p E_star 0 r * (∑ v ∈ fiberSet π r, p v * E_mis v) -
                      fiberMean π p E_mis 0 r * (∑ v ∈ fiberSet π r, p v * E_star v) +
                      fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r *
                        (∑ v ∈ fiberSet π r, p v) := by
                      simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
            have hmean_star' : ∑ v ∈ fiberSet π r, p v * E_star v =
                fiberMass π p r * fiberMean π p E_star 0 r := by
              simpa [zero_mul, Real.exp_zero, mul_one] using hmean_star
            rw [h2, hmean_mis, hmean_star']
            change (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v) -
                fiberMean π p E_star 0 r * (fiberMass π p r * fiberMean π p E_mis 0 r) -
                fiberMean π p E_mis 0 r * (fiberMass π p r * fiberMean π p E_star 0 r) +
                fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r * fiberMass π p r =
              (∑ v ∈ fiberSet π r, p v * E_mis v * E_star v) -
                fiberMass π p r * fiberMean π p E_mis 0 r * fiberMean π p E_star 0 r
            ring
          rw [hmean_mis, hmean_star, hcov_expand]
          field_simp [hm.ne']
        rwa [hval_eq] at hq
      · rw [Finset.not_nonempty_iff_eq_empty] at hne
        have hconst : (fun β =>
            (fiberMass π p r * (∑ v ∈ fiberSet π r, p v * Real.exp (β * E_mis v) * E_star v)) /
              fiberZ π p E_mis β r) = fun _ => 0 := by
          funext β
          simp [fiberMass, hne]
        rw [hconst]
        have hzero : fiberMass π p r * fiberPriorCov π p E_mis E_star r = 0 := by
          simp [fiberMass, hne]
        rw [hzero]
        exact hasDerivAt_const 0 (0 : ℝ))
  exact hsum

private lemma finiteKL_pos_of_ne {V : ℕ} {q p : Fin V → ℝ}
    (hq : IsPosSimplex q) (hp : IsPosSimplex p) (hne : q ≠ p) :
    0 < finiteKL q p := by
  have hdiff : ∃ v : Fin V, q v ≠ p v := by
    by_contra h
    push Not at h
    exact hne (funext h)
  rcases hdiff with ⟨v0, hv0⟩
  have hge : ∀ v : Fin V, q v - p v ≤ q v * Real.log (q v / p v) := by
    intro v
    have hqv := hq.1 v
    have hpv := hp.1 v
    have h1 : Real.log (p v / q v) ≤ p v / q v - 1 := by
      have h := Real.add_one_le_exp (Real.log (p v / q v))
      rw [Real.exp_log (div_pos hpv hqv)] at h
      linarith
    have hlog : Real.log (p v / q v) = -Real.log (q v / p v) := by
      rw [Real.log_div hpv.ne' hqv.ne', Real.log_div hqv.ne' hpv.ne']; ring
    rw [hlog] at h1
    have hmul := mul_le_mul_of_nonneg_left h1 hqv.le
    have hsimp : q v * (p v / q v - 1) = p v - q v := by field_simp [hqv.ne']
    linarith
  have hgt : q v0 - p v0 < q v0 * Real.log (q v0 / p v0) := by
    have hqv := hq.1 v0
    have hpv := hp.1 v0
    have hne_log : Real.log (p v0 / q v0) ≠ 0 := by
      intro h0
      have h1 : p v0 / q v0 = 1 := by
        have := congrArg Real.exp h0
        rwa [Real.exp_log (div_pos hpv hqv), Real.exp_zero] at this
      exact hv0 ((div_eq_one_iff_eq hqv.ne').mp h1).symm
    have h1 : Real.log (p v0 / q v0) < p v0 / q v0 - 1 := by
      have h := Real.add_one_lt_exp hne_log
      rw [Real.exp_log (div_pos hpv hqv)] at h
      linarith
    have hlog : Real.log (p v0 / q v0) = -Real.log (q v0 / p v0) := by
      rw [Real.log_div hpv.ne' hqv.ne', Real.log_div hqv.ne' hpv.ne']; ring
    rw [hlog] at h1
    have hmul := mul_lt_mul_of_pos_left h1 hqv
    have hsimp : q v0 * (p v0 / q v0 - 1) = p v0 - q v0 := by field_simp [hqv.ne']
    linarith
  have hsum_gt : ∑ v : Fin V, (q v - p v) < ∑ v : Fin V, q v * Real.log (q v / p v) :=
    Finset.sum_lt_sum (fun v _ => hge v) ⟨v0, Finset.mem_univ v0, hgt⟩
  have hzero : ∑ v : Fin V, (q v - p v) = 0 := by
    rw [Finset.sum_sub_distrib, hq.2, hp.2, sub_self]
  unfold finiteKL
  linarith

private lemma fiberGaugeDist_ne_prior_of_var_pos {V R : ℕ} (π : Fin V → Fin R)
    {p : Fin V → ℝ} (hp : IsPosSimplex p) (E : Fin V → ℝ) {β : ℝ} (hβ : β ≠ 0)
    (hvar : 0 < fiberTotalVar π p E 0) :
    fiberGaugeDist π p E β ≠ p := by
  intro heq
  -- If `q_β = p` everywhere, then `E` must be constant on every nonempty fiber, contradicting `hvar > 0`.
  have hconst_fib : ∀ r : Fin R, 0 < fiberMass π p r →
      ∀ u ∈ fiberSet π r, E u = fiberMean π p E 0 r := by
    intro r hr u hu
    -- First show `E u = E w` for any two `u, w ∈ fiberSet π r`
    have hpair : ∀ w ∈ fiberSet π r, E u = E w := by
      intro w hw
      have hπu : π u = r := (Finset.mem_filter.mp hu).2
      have hπw : π w = r := (Finset.mem_filter.mp hw).2
      have hqu := congrFun heq u
      have hqw := congrFun heq w
      simp only [fiberGaugeDist, fiberCondProb, hπu, hπw, ↓reduceIte] at hqu hqw
      have hZpos : 0 < fiberZ π p E β r :=
        Finset.sum_pos (fun x _ => mul_pos (hp.1 x) (Real.exp_pos _)) ⟨u, hu⟩
      have hexp_u : Real.exp (β * E u) = fiberZ π p E β r / fiberMass π p r := by
        have hpu := (hp.1 u).ne'
        have h1 : fiberMass π p r * (p u * Real.exp (β * E u)) = p u * fiberZ π p E β r := by
          have := (div_eq_iff hZpos.ne').mp (by
            have : fiberMass π p r * (p u * Real.exp (β * E u)) / fiberZ π p E β r = p u := by
              linarith [show fiberMass π p r * (p u * Real.exp (β * E u) / fiberZ π p E β r) =
                fiberMass π p r * (p u * Real.exp (β * E u)) / fiberZ π p E β r by ring]
            exact this)
          exact this
        field_simp [hr.ne']
        nlinarith [mul_left_cancel₀ hpu (by linarith : p u * (fiberMass π p r * Real.exp (β * E u)) = p u * fiberZ π p E β r)]
      have hexp_w : Real.exp (β * E w) = fiberZ π p E β r / fiberMass π p r := by
        have hpw := (hp.1 w).ne'
        have h1 : fiberMass π p r * (p w * Real.exp (β * E w)) = p w * fiberZ π p E β r := by
          have := (div_eq_iff hZpos.ne').mp (by
            have : fiberMass π p r * (p w * Real.exp (β * E w)) / fiberZ π p E β r = p w := by
              linarith [show fiberMass π p r * (p w * Real.exp (β * E w) / fiberZ π p E β r) =
                fiberMass π p r * (p w * Real.exp (β * E w)) / fiberZ π p E β r by ring]
            exact this)
          exact this
        field_simp [hr.ne']
        nlinarith [mul_left_cancel₀ hpw (by linarith : p w * (fiberMass π p r * Real.exp (β * E w)) = p w * fiberZ π p E β r)]
      have hmul_eq : β * E u = β * E w := Real.exp_injective (hexp_u.trans hexp_w.symm)
      exact mul_left_cancel₀ hβ hmul_eq
    unfold fiberMean
    calc
      E u = 1 * E u := (one_mul _).symm
      _ = (∑ w ∈ fiberSet π r, fiberCondProb π p (fun _ => 0) 0 r w) * E u := by
            rw [fiberCondProb_zero_sum_one π p hr]
      _ = ∑ w ∈ fiberSet π r, fiberCondProb π p E 0 r w * E w := by
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun w hw => ?_
            rw [fiberCondProb_zero_eq, fiberCondProb_zero_eq, hpair w hw]
  have hvar0 : fiberTotalVar π p E 0 = 0 := by
    unfold fiberTotalVar
    refine Finset.sum_eq_zero fun r _ => ?_
    by_cases hne : (fiberSet π r).Nonempty
    · have hr : 0 < fiberMass π p r := Finset.sum_pos (fun v _ => hp.1 v) hne
      have hv0 : fiberVar π p E 0 r = 0 := by
        unfold fiberVar
        refine Finset.sum_eq_zero fun u hu => ?_
        rw [hconst_fib r hr u hu, sub_self, zero_pow (by norm_num), mul_zero]
      rw [hv0, mul_zero]
    · rw [Finset.not_nonempty_iff_eq_empty] at hne
      simp [fiberMass, hne]
  linarith

/-- **Edge 25c — Manifold-Synced Fiber-Gauge Steering Efficiency & Local Fluency-Tax Dominance Under Misalignment.**
    Directly composes with `Edge 23a–23b` (`ZeroNNFiberGaugeFluencyLaws`) to prove how real-time
    EEG <-> Living-Mind alignment cosine `ρ` controls semantic steering quality vs. KL fluency cost:
    1. **Zero Syntactic-Skeleton Tax for Arbitrary Real-Time EEG Steering:** For any `E_mis` and
       `β`, `fiberGaugeDist π p E_mis β` is a positive simplex conserving every syntactic fiber
       marginal identically with `fiberSkeletonKL = 0`;
    2. **Exact First-Order Steering Covariance Law:**
       `HasDerivAt (steeredTrueMean π p E_mis E_*) (fiberTotalPriorCov π p E_mis E_*) 0`;
    3. **Misalignment Decomposition & First-Order Drift-Waste Catastrophe (`ρ ≤ 0`):** For
       `E_mis = ρ E_* + η_orth E_⊥` with prior-uncorrelated orthogonal nuisance
       (`fiberTotalPriorCov π p E_* E_⊥ = 0`), the initial semantic steering slope at `β = 0` is
       `ρ V_*` and the prior fiber variance (the local KL curvature `d²/dβ²|_0 KL` from `Edge 23c`)
       is `V_mis = ρ² V_* + η_orth² V_⊥`; whenever frozen drift degrades alignment to `ρ ≤ 0`,
       first-order true semantic steering slope at `β = 0` is `≤ 0` (`< 0` if `ρ < 0, 0 < V_*`)
       while ANY nonzero tilt `β ≠ 0` still burns strictly positive exact finite-`β` KL fluency tax
       `0 < finiteKL` whenever `0 < V_mis`;
    4. **Strict Local Efficiency & Matched-Lift Quadratic Fluency-Tax Dominance (`η_orth² = 1 - ρ²`):**
       Specializing Part 3 to the unit-norm spherical cosine constraint `η_orth² = 1 - ρ²`
       (`V_mis = ρ² V_s + (1 - ρ²) V_p`), for ANY `V_s > 0, V_p > 0` and target small semantic
       lift `Δ > 0`, improving alignment cosine `0 < ρ_frz < ρ_sync ≤ 1` strictly lifts local
       steering efficiency `steerEff ρ_frz V_s V_p < steerEff ρ_sync V_s V_p` and strictly lowers
       the local quadratic KL fluency tax `matchedLiftKLTax Δ ρ_sync V_s V_p < matchedLiftKLTax Δ ρ_frz V_s V_p`,
       with exact isotropic tax ratio `(ρ_frz / ρ_sync)² < 1` when `V_p = V_s`. -/
theorem synced_fiber_gauge_steering_efficiency_and_misalignment_tax :
    -- (1) Zero syntactic-skeleton tax for any real-time steering energy `E_mis`
    (∀ {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (_hp : IsPosSimplex p)
      (E_mis : Fin V → ℝ) (β : ℝ),
      IsPosSimplex (fiberGaugeDist π p E_mis β) ∧
      (∀ r : Fin R, fiberMass π (fiberGaugeDist π p E_mis β) r = fiberMass π p r) ∧
      fiberSkeletonKL π (fiberGaugeDist π p E_mis β) p = 0) ∧
    -- (2) Exact first-order semantic steering derivative = fiber-weighted prior covariance
    (∀ {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (_hp : IsPosSimplex p)
      (E_mis E_star : Fin V → ℝ),
      HasDerivAt (steeredTrueMean π p E_mis E_star) (fiberTotalPriorCov π p E_mis E_star) 0) ∧
    -- (3) Misalignment decomposition (`ρ E_* + η_orth E_⊥`) & first-order drift-waste catastrophe (`ρ ≤ 0`)
    (∀ {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (_hp : IsPosSimplex p)
      (E_star E_perp : Fin V → ℝ) (ρ η_orth : ℝ),
      fiberTotalPriorCov π p E_star E_perp = 0 →
      let E_mis := fun v => ρ * E_star v + η_orth * E_perp v
      fiberTotalPriorCov π p E_mis E_star = ρ * fiberTotalVar π p E_star 0 ∧
      fiberTotalVar π p E_mis 0 =
        ρ ^ 2 * fiberTotalVar π p E_star 0 + η_orth ^ 2 * fiberTotalVar π p E_perp 0 ∧
      (ρ ≤ 0 → fiberTotalPriorCov π p E_mis E_star ≤ 0) ∧
      (ρ < 0 → 0 < fiberTotalVar π p E_star 0 → fiberTotalPriorCov π p E_mis E_star < 0) ∧
      (0 < fiberTotalVar π p E_mis 0 → ∀ β : ℝ, β ≠ 0 →
        0 < finiteKL (fiberGaugeDist π p E_mis β) p)) ∧
    -- (4) Strict local efficiency lift & matched-lift quadratic fluency-tax reduction (`η_orth² = 1 - ρ²`)
    (∀ (ρ_frz ρ_sync V_s V_p Δ : ℝ),
      0 < ρ_frz → ρ_frz < ρ_sync → ρ_sync ≤ 1 → 0 < V_s → 0 < V_p → 0 < Δ →
      steerEff ρ_frz V_s V_p < steerEff ρ_sync V_s V_p ∧
      matchedLiftKLTax Δ ρ_sync V_s V_p < matchedLiftKLTax Δ ρ_frz V_s V_p ∧
      (V_p = V_s →
        matchedLiftKLTax Δ ρ_sync V_s V_p / matchedLiftKLTax Δ ρ_frz V_s V_p =
          (ρ_frz / ρ_sync) ^ 2)) := by
  have hpart1 :
      ∀ {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (_hp : IsPosSimplex p)
        (E_mis : Fin V → ℝ) (β : ℝ),
        IsPosSimplex (fiberGaugeDist π p E_mis β) ∧
        (∀ r : Fin R, fiberMass π (fiberGaugeDist π p E_mis β) r = fiberMass π p r) ∧
        fiberSkeletonKL π (fiberGaugeDist π p E_mis β) p = 0 := by
    intro V R π p hp E_mis β
    have h23a := multi_fiber_gauge_conservation_and_pointwise_frozen_identity π hp E_mis β
    have h23b := pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax π h23a.1 hp E_mis β
    exact ⟨h23a.1, h23a.2.1, h23b.2.2.2.2.2.2.1⟩
  have hpart2 :
      ∀ {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (_hp : IsPosSimplex p)
        (E_mis E_star : Fin V → ℝ),
        HasDerivAt (steeredTrueMean π p E_mis E_star) (fiberTotalPriorCov π p E_mis E_star) 0 :=
    fun {_ _} π {_} hp E_mis E_star => steeredTrueMean_hasDerivAt_zero π hp.1 E_mis E_star
  have hpart3 :
      ∀ {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ} (_hp : IsPosSimplex p)
        (E_star E_perp : Fin V → ℝ) (ρ η_orth : ℝ),
        fiberTotalPriorCov π p E_star E_perp = 0 →
        let E_mis := fun v => ρ * E_star v + η_orth * E_perp v
        fiberTotalPriorCov π p E_mis E_star = ρ * fiberTotalVar π p E_star 0 ∧
        fiberTotalVar π p E_mis 0 =
          ρ ^ 2 * fiberTotalVar π p E_star 0 + η_orth ^ 2 * fiberTotalVar π p E_perp 0 ∧
        (ρ ≤ 0 → fiberTotalPriorCov π p E_mis E_star ≤ 0) ∧
        (ρ < 0 → 0 < fiberTotalVar π p E_star 0 → fiberTotalPriorCov π p E_mis E_star < 0) ∧
        (0 < fiberTotalVar π p E_mis 0 → ∀ β : ℝ, β ≠ 0 →
          0 < finiteKL (fiberGaugeDist π p E_mis β) p) := by
    intro V R π p hp E_star E_perp ρ η_orth horth
    dsimp only
    set E_mis : Fin V → ℝ := fun v => ρ * E_star v + η_orth * E_perp v
    have hcov_ps : fiberTotalPriorCov π p E_perp E_star = 0 := by
      rw [fiberTotalPriorCov_comm, horth]
    have hslope : fiberTotalPriorCov π p E_mis E_star = ρ * fiberTotalVar π p E_star 0 := by
      dsimp only [E_mis]
      rw [fiberTotalPriorCov_add_left, fiberTotalPriorCov_smul_left, fiberTotalPriorCov_smul_left,
        fiberTotalPriorCov_self_eq_var, hcov_ps, mul_zero, add_zero]
    have hvar : fiberTotalVar π p E_mis 0 =
        ρ ^ 2 * fiberTotalVar π p E_star 0 + η_orth ^ 2 * fiberTotalVar π p E_perp 0 := by
      have hcov_mp : fiberTotalPriorCov π p E_mis E_perp = η_orth * fiberTotalVar π p E_perp 0 := by
        dsimp only [E_mis]
        rw [fiberTotalPriorCov_add_left, fiberTotalPriorCov_smul_left, fiberTotalPriorCov_smul_left,
          horth, mul_zero, zero_add, fiberTotalPriorCov_self_eq_var]
      rw [← fiberTotalPriorCov_self_eq_var]
      calc
        fiberTotalPriorCov π p E_mis E_mis
            = ρ * fiberTotalPriorCov π p E_star E_mis + η_orth * fiberTotalPriorCov π p E_perp E_mis := by
              conv_lhs => rw [show E_mis = fun v => ρ * E_star v + η_orth * E_perp v from rfl]
              rw [fiberTotalPriorCov_add_left, fiberTotalPriorCov_smul_left,
                fiberTotalPriorCov_smul_left]
        _ = ρ * fiberTotalPriorCov π p E_mis E_star + η_orth * fiberTotalPriorCov π p E_mis E_perp := by
              rw [fiberTotalPriorCov_comm π p E_star E_mis, fiberTotalPriorCov_comm π p E_perp E_mis]
        _ = ρ ^ 2 * fiberTotalVar π p E_star 0 + η_orth ^ 2 * fiberTotalVar π p E_perp 0 := by
              rw [hslope, hcov_mp]
              ring
    have hVstar_nn : 0 ≤ fiberTotalVar π p E_star 0 :=
      (multi_fiber_gauge_conservation_and_pointwise_frozen_identity π hp E_star 0).2.2.2.2.2.2.1
    refine ⟨hslope, hvar, ?_, ?_, ?_⟩
    · intro hρ; rw [hslope]; exact mul_nonpos_of_nonpos_of_nonneg hρ hVstar_nn
    · intro hρ hV; rw [hslope]; exact mul_neg_of_neg_of_pos hρ hV
    · intro hVpos β hβ
      have hq := (hpart1 π hp E_mis β).1
      have hne := fiberGaugeDist_ne_prior_of_var_pos π hp E_mis hβ hVpos
      exact finiteKL_pos_of_ne hq hp hne
  have hpart4 :
      ∀ (ρ_frz ρ_sync V_s V_p Δ : ℝ),
        0 < ρ_frz → ρ_frz < ρ_sync → ρ_sync ≤ 1 → 0 < V_s → 0 < V_p → 0 < Δ →
        steerEff ρ_frz V_s V_p < steerEff ρ_sync V_s V_p ∧
        matchedLiftKLTax Δ ρ_sync V_s V_p < matchedLiftKLTax Δ ρ_frz V_s V_p ∧
        (V_p = V_s →
          matchedLiftKLTax Δ ρ_sync V_s V_p / matchedLiftKLTax Δ ρ_frz V_s V_p =
            (ρ_frz / ρ_sync) ^ 2) := by
    intro ρ_frz ρ_sync V_s V_p Δ hfrz hlt hsync1 hVs hVp hΔ
    have hsync : 0 < ρ_sync := lt_trans hfrz hlt
    have hfrz_sq_lt : ρ_frz ^ 2 < ρ_sync ^ 2 := sq_lt_sq' (by linarith) hlt
    have hsync_sq_le : ρ_sync ^ 2 ≤ 1 := by nlinarith
    have hD_frz : 0 < ρ_frz ^ 2 * V_s + (1 - ρ_frz ^ 2) * V_p := by
      have h1 : 0 < (1 - ρ_frz ^ 2) * V_p := mul_pos (by linarith) hVp
      nlinarith [sq_pos_of_pos hfrz]
    have hD_sync : 0 < ρ_sync ^ 2 * V_s + (1 - ρ_sync ^ 2) * V_p := by
      have h1 : 0 ≤ (1 - ρ_sync ^ 2) * V_p := mul_nonneg (by linarith) hVp.le
      nlinarith [sq_pos_of_pos hsync]
    -- Key cross-multiplication identity:
    -- `ρ_sync² * D_frz - ρ_frz² * D_sync = (ρ_sync² - ρ_frz²) * V_p > 0`!
    have hcross : ρ_frz ^ 2 * (ρ_sync ^ 2 * V_s + (1 - ρ_sync ^ 2) * V_p) <
        ρ_sync ^ 2 * (ρ_frz ^ 2 * V_s + (1 - ρ_frz ^ 2) * V_p) := by
      have hpos : 0 < (ρ_sync ^ 2 - ρ_frz ^ 2) * V_p := mul_pos (by linarith) hVp
      nlinarith
    have heff : steerEff ρ_frz V_s V_p < steerEff ρ_sync V_s V_p := by
      unfold steerEff
      have h1 : 0 < ρ_frz * V_s / Real.sqrt (ρ_frz ^ 2 * V_s + (1 - ρ_frz ^ 2) * V_p) :=
        div_pos (mul_pos hfrz hVs) (Real.sqrt_pos.mpr hD_frz)
      have h2 : 0 < ρ_sync * V_s / Real.sqrt (ρ_sync ^ 2 * V_s + (1 - ρ_sync ^ 2) * V_p) :=
        div_pos (mul_pos hsync hVs) (Real.sqrt_pos.mpr hD_sync)
      have hsq : (ρ_frz * V_s / Real.sqrt (ρ_frz ^ 2 * V_s + (1 - ρ_frz ^ 2) * V_p)) ^ 2 <
          (ρ_sync * V_s / Real.sqrt (ρ_sync ^ 2 * V_s + (1 - ρ_sync ^ 2) * V_p)) ^ 2 := by
        rw [div_pow, div_pow, Real.sq_sqrt hD_frz.le, Real.sq_sqrt hD_sync.le,
          div_lt_div_iff₀ hD_frz hD_sync]
        have hVs2 : 0 < V_s ^ 2 := sq_pos_of_pos hVs
        nlinarith [mul_lt_mul_of_pos_right hcross hVs2]
      nlinarith
    have htax : matchedLiftKLTax Δ ρ_sync V_s V_p < matchedLiftKLTax Δ ρ_frz V_s V_p := by
      unfold matchedLiftKLTax
      have hfac : 0 < Δ ^ 2 / 2 := by positivity
      have hden_sync : 0 < (ρ_sync * V_s) ^ 2 := sq_pos_of_pos (mul_pos hsync hVs)
      have hden_frz : 0 < (ρ_frz * V_s) ^ 2 := sq_pos_of_pos (mul_pos hfrz hVs)
      rw [div_lt_div_iff₀ hden_sync hden_frz]
      have hVs2 : 0 < V_s ^ 2 := sq_pos_of_pos hVs
      have hsc : 0 < (Δ ^ 2 / 2) * V_s ^ 2 := mul_pos hfac hVs2
      nlinarith [mul_lt_mul_of_pos_left hcross hsc]
    have hiso : V_p = V_s →
        matchedLiftKLTax Δ ρ_sync V_s V_p / matchedLiftKLTax Δ ρ_frz V_s V_p =
          (ρ_frz / ρ_sync) ^ 2 := by
      intro hEq
      unfold matchedLiftKLTax
      rw [hEq]
      have hsimp1 : ρ_sync ^ 2 * V_s + (1 - ρ_sync ^ 2) * V_s = V_s := by ring
      have hsimp2 : ρ_frz ^ 2 * V_s + (1 - ρ_frz ^ 2) * V_s = V_s := by ring
      rw [hsimp1, hsimp2]
      field_simp [hΔ.ne', hVs.ne', hfrz.ne', hsync.ne']
    exact ⟨heff, htax, hiso⟩
  exact ⟨hpart1, hpart2, hpart3, hpart4⟩

/-! ## Section 4: Definitions & Helpers for `Edge 25d` (Closed-Loop Clause-Anchor Confirmation Contraction) -/

/-- Probability weight of a length-`T` binary match/mismatch confirmation sequence under
    per-clause reliability `p`. -/
def clauseSeqProb (p : ℝ) {T : ℕ} (ω : Fin T → Bool) : ℝ :=
  ∏ k : Fin T, if ω k then p else 1 - p

/-- Cumulative log-likelihood ratio over `T` closed-loop clause-anchor confirmation rounds. -/
def clauseSeqLLR (p : ℝ) {T : ℕ} (ω : Fin T → Bool) : ℝ :=
  ∑ k : Fin T, if ω k then Real.log (p / (1 - p)) else Real.log ((1 - p) / p)

/-- Per-clause expected log-likelihood gap `D_KL(Bern(p) ‖ Bern(1 - p))`. -/
def clauseExpectedLLRGap (p : ℝ) : ℝ :=
  (2 * p - 1) * Real.log (p / (1 - p))

/-- Per-clause Bhattacharyya contraction factor `2 √(p (1 - p))`. -/
def bhattacharyyaFactor (p : ℝ) : ℝ :=
  2 * Real.sqrt (p * (1 - p))

private lemma sum_prod_bool_seq {T : ℕ} (f : Fin T → Bool → ℝ) :
    ∑ ω : Fin T → Bool, ∏ k : Fin T, f k (ω k) =
      ∏ k : Fin T, (f k true + f k false) := by
  have h := (Fintype.prod_sum f).symm
  rw [h]
  refine Finset.prod_congr rfl fun k _ => ?_
  rw [Fintype.sum_bool]

private lemma clauseSeqProb_sum_one (p : ℝ) (T : ℕ) :
    ∑ ω : Fin T → Bool, clauseSeqProb p ω = 1 := by
  unfold clauseSeqProb
  rw [sum_prod_bool_seq (fun (_ : Fin T) (b : Bool) => if b then p else 1 - p)]
  simp only [↓reduceIte, Bool.false_eq_true, add_sub_cancel, Finset.prod_const_one]

private lemma clauseSeqProb_nonneg {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) {T : ℕ}
    (ω : Fin T → Bool) :
    0 ≤ clauseSeqProb p ω := by
  unfold clauseSeqProb
  refine Finset.prod_nonneg fun k _ => ?_
  cases ω k <;> simp <;> linarith

private lemma clauseSeqLLR_expect (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1) (T : ℕ) :
    ∑ ω : Fin T → Bool, clauseSeqProb p ω * clauseSeqLLR p ω =
      (T : ℝ) * clauseExpectedLLRGap p := by
  unfold clauseSeqLLR
  have hswap :
      ∑ ω : Fin T → Bool,
        clauseSeqProb p ω *
          (∑ k : Fin T, if ω k then Real.log (p / (1 - p)) else Real.log ((1 - p) / p)) =
      ∑ k : Fin T, ∑ ω : Fin T → Bool,
        clauseSeqProb p ω *
          (if ω k then Real.log (p / (1 - p)) else Real.log ((1 - p) / p)) := by
    simp_rw [Finset.mul_sum]
    exact Finset.sum_comm
  rw [hswap]
  have hcoord : ∀ k : Fin T,
      ∑ ω : Fin T → Bool,
        clauseSeqProb p ω *
          (if ω k then Real.log (p / (1 - p)) else Real.log ((1 - p) / p)) =
      clauseExpectedLLRGap p := by
    intro k
    let f : Fin T → Bool → ℝ := fun j b =>
      if j = k then
        (if b then p else 1 - p) *
          (if b then Real.log (p / (1 - p)) else Real.log ((1 - p) / p))
      else
        if b then p else 1 - p
    have hprod_eq : ∀ ω : Fin T → Bool,
        clauseSeqProb p ω *
          (if ω k then Real.log (p / (1 - p)) else Real.log ((1 - p) / p)) =
        ∏ j : Fin T, f j (ω j) := by
      intro ω
      unfold clauseSeqProb
      rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k),
        ← Finset.mul_prod_erase Finset.univ (fun j => f j (ω j)) (Finset.mem_univ k)]
      have hrest :
          ∏ j ∈ Finset.univ.erase k, f j (ω j) =
            ∏ j ∈ Finset.univ.erase k, if ω j then p else 1 - p := by
        refine Finset.prod_congr rfl fun j hj => ?_
        have hjk : j ≠ k := (Finset.mem_erase.mp hj).1
        simp only [f, if_neg hjk]
      rw [hrest]
      simp only [f, ↓reduceIte]
      ring
    simp_rw [hprod_eq]
    rw [sum_prod_bool_seq f]
    rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k)]
    have hrest1 : ∏ j ∈ Finset.univ.erase k, (f j true + f j false) = 1 := by
      refine Finset.prod_eq_one fun j hj => ?_
      have hjk : j ≠ k := (Finset.mem_erase.mp hj).1
      simp only [f, if_neg hjk, ↓reduceIte, Bool.false_eq_true, add_sub_cancel]
    rw [hrest1, mul_one]
    simp only [f, ↓reduceIte, Bool.false_eq_true]
    have h1mp : 0 < 1 - p := by linarith
    have hlog_inv : Real.log ((1 - p) / p) = -Real.log (p / (1 - p)) := by
      rw [Real.log_div h1mp.ne' hp0.ne', Real.log_div hp0.ne' h1mp.ne']
      ring
    rw [hlog_inv]
    unfold clauseExpectedLLRGap
    ring
  calc
    ∑ k : Fin T, ∑ ω : Fin T → Bool,
        clauseSeqProb p ω *
          (if ω k then Real.log (p / (1 - p)) else Real.log ((1 - p) / p))
        = ∑ _k : Fin T, clauseExpectedLLRGap p := Finset.sum_congr rfl fun k _ => hcoord k
    _ = (T : ℝ) * clauseExpectedLLRGap p := by simp [Finset.sum_const, nsmul_eq_mul]

private lemma clauseSeq_bhattacharyya_mgf (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1) (T : ℕ) :
    ∑ ω : Fin T → Bool,
      clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) =
    (bhattacharyyaFactor p) ^ T := by
  have h1mp : 0 < 1 - p := by linarith
  let g : Fin T → Bool → ℝ := fun _ b =>
    (if b then p else 1 - p) *
      Real.exp (-(1 / 2 : ℝ) * (if b then Real.log (p / (1 - p)) else Real.log ((1 - p) / p)))
  have hterm : ∀ ω : Fin T → Bool,
      clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) =
      ∏ k : Fin T, g k (ω k) := by
    intro ω
    unfold clauseSeqProb clauseSeqLLR
    rw [Finset.mul_sum, Real.exp_sum, ← Finset.prod_mul_distrib]
  simp_rw [hterm]
  rw [sum_prod_bool_seq g]
  have hpair : ∀ k : Fin T, g k true + g k false = bhattacharyyaFactor p := by
    intro k
    dsimp only [g]
    simp only [↓reduceIte, Bool.false_eq_true]
    have h1 : Real.exp (-(1 / 2 : ℝ) * Real.log (p / (1 - p))) =
        Real.sqrt ((1 - p) / p) := by
      have hlog : -(1 / 2 : ℝ) * Real.log (p / (1 - p)) =
          Real.log (Real.sqrt ((1 - p) / p)) := by
        rw [Real.log_sqrt (div_pos h1mp hp0).le,
          Real.log_div h1mp.ne' hp0.ne', Real.log_div hp0.ne' h1mp.ne']
        ring
      rw [hlog, Real.exp_log (Real.sqrt_pos.mpr (div_pos h1mp hp0))]
    have h2 : Real.exp (-(1 / 2 : ℝ) * Real.log ((1 - p) / p)) =
        Real.sqrt (p / (1 - p)) := by
      have hlog : -(1 / 2 : ℝ) * Real.log ((1 - p) / p) =
          Real.log (Real.sqrt (p / (1 - p))) := by
        rw [Real.log_sqrt (div_pos hp0 h1mp).le,
          Real.log_div hp0.ne' h1mp.ne', Real.log_div h1mp.ne' hp0.ne']
        ring
      rw [hlog, Real.exp_log (Real.sqrt_pos.mpr (div_pos hp0 h1mp))]
    rw [h1, h2]
    have ha : p * Real.sqrt ((1 - p) / p) = Real.sqrt (p * (1 - p)) := by
      rw [Real.sqrt_div h1mp.le]
      have hsq : p = Real.sqrt p * Real.sqrt p := (Real.mul_self_sqrt hp0.le).symm
      calc
        p * (Real.sqrt (1 - p) / Real.sqrt p)
            = (Real.sqrt p * Real.sqrt p) * (Real.sqrt (1 - p) / Real.sqrt p) := by rw [← hsq]
        _ = Real.sqrt p * Real.sqrt (1 - p) := by
            field_simp [(Real.sqrt_pos.mpr hp0).ne']
        _ = Real.sqrt (p * (1 - p)) := (Real.sqrt_mul hp0.le (1 - p)).symm
    have hb : (1 - p) * Real.sqrt (p / (1 - p)) = Real.sqrt (p * (1 - p)) := by
      rw [Real.sqrt_div hp0.le]
      have hsq : 1 - p = Real.sqrt (1 - p) * Real.sqrt (1 - p) :=
        (Real.mul_self_sqrt h1mp.le).symm
      calc
        (1 - p) * (Real.sqrt p / Real.sqrt (1 - p))
            = (Real.sqrt (1 - p) * Real.sqrt (1 - p)) * (Real.sqrt p / Real.sqrt (1 - p)) := by
              rw [← hsq]
        _ = Real.sqrt p * Real.sqrt (1 - p) := by
            field_simp [(Real.sqrt_pos.mpr h1mp).ne']
        _ = Real.sqrt (p * (1 - p)) := (Real.sqrt_mul hp0.le (1 - p)).symm
    rw [ha, hb]
    unfold bhattacharyyaFactor
    ring
  calc
    ∏ k : Fin T, (g k true + g k false)
        = ∏ _k : Fin T, bhattacharyyaFactor p := Finset.prod_congr rfl fun k _ => hpair k
    _ = (bhattacharyyaFactor p) ^ T := by simp [Finset.prod_const]

/-- **Edge 25d — Closed-Loop Clause-Anchor Confirmation Exponential Contraction & Zero-SNR Hard Boundary.**
    Formalizes sequential real-time closed-loop confirmation over `T` i.i.d. stationary `Bern(p)`
    rounds testing symmetric binary hypotheses `H_1 : Bern(p)^⊗T` vs. `H_0 : Bern(1 - p)^⊗T`,
    where Living Mind's own live generated clauses serve as continuous sentence anchors probed via
    match/mismatch brain feedback:
    1. **Exact Finite-Sample Normalization & Linear Log-Odds Growth:** For all `p ∈ (0, 1)` and
       `T : ℕ`, `∑_ω clauseSeqProb p ω = 1` and
       `∑_ω clauseSeqProb p ω * clauseSeqLLR p ω = T * clauseExpectedLLRGap p`;
    2. **Exact Bhattacharyya MGF Identity & Exponential Error Suppression (`p ∈ (1/2, 1)`):**
       `0 < clauseExpectedLLRGap p`, `0 < bhattacharyyaFactor p < 1`,
       `𝔼[exp(-(1/2) LLR_T)] = (bhattacharyyaFactor p)^T`,
       tie-inclusive misclassification bound `P(LLR_T ≤ 0) ≤ (bhattacharyyaFactor p)^T`, and for
       EVERY target error tolerance `ε > 0`, there exists `T₀ : ℕ` such that `P(LLR_T ≤ 0) < ε`
       for all `T ≥ T₀`;
    3. **Zero-SNR Hard Boundary (`p = 1/2`):** At chance per-clause reliability `p = 1/2`,
       `clauseExpectedLLRGap (1/2) = 0`, `bhattacharyyaFactor (1/2) = 1`, and
       `clauseSeqLLR (1/2) ω = 0` identically for all `T` and `ω`. -/
theorem closed_loop_clause_anchor_confirmation_contraction :
    -- (1) Exact normalization & exact linear expected log-odds growth
    (∀ (p : ℝ) (T : ℕ), 0 < p → p < 1 →
      ∑ ω : Fin T → Bool, clauseSeqProb p ω = 1 ∧
      ∑ ω : Fin T → Bool, clauseSeqProb p ω * clauseSeqLLR p ω =
        (T : ℝ) * clauseExpectedLLRGap p) ∧
    -- (2) Exact Bhattacharyya MGF, exponential error bound & arbitrary-tolerance reachability
    (∀ (p : ℝ), (1 / 2 : ℝ) < p → p < 1 →
      0 < clauseExpectedLLRGap p ∧
      0 < bhattacharyyaFactor p ∧
      bhattacharyyaFactor p < 1 ∧
      (∀ T : ℕ,
        ∑ ω : Fin T → Bool,
          clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) =
            (bhattacharyyaFactor p) ^ T ∧
        ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)),
          clauseSeqProb p ω ≤ (bhattacharyyaFactor p) ^ T) ∧
      (∀ ε : ℝ, 0 < ε → ∃ T₀ : ℕ, ∀ T : ℕ, T₀ ≤ T →
        ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)),
          clauseSeqProb p ω < ε)) ∧
    -- (3) Zero-SNR hard boundary at p = 1/2
    (clauseExpectedLLRGap (1 / 2) = 0 ∧
      bhattacharyyaFactor (1 / 2) = 1 ∧
      ∀ (T : ℕ) (ω : Fin T → Bool), clauseSeqLLR (1 / 2) ω = 0) := by
  have hpart1 :
      ∀ (p : ℝ) (T : ℕ), 0 < p → p < 1 →
        ∑ ω : Fin T → Bool, clauseSeqProb p ω = 1 ∧
        ∑ ω : Fin T → Bool, clauseSeqProb p ω * clauseSeqLLR p ω =
          (T : ℝ) * clauseExpectedLLRGap p :=
    fun p T hp0 hp1 => ⟨clauseSeqProb_sum_one p T, clauseSeqLLR_expect p hp0 hp1 T⟩
  have hpart2 :
      ∀ (p : ℝ), (1 / 2 : ℝ) < p → p < 1 →
        0 < clauseExpectedLLRGap p ∧
        0 < bhattacharyyaFactor p ∧
        bhattacharyyaFactor p < 1 ∧
        (∀ T : ℕ,
          ∑ ω : Fin T → Bool,
            clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) =
              (bhattacharyyaFactor p) ^ T ∧
          ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)),
            clauseSeqProb p ω ≤ (bhattacharyyaFactor p) ^ T) ∧
        (∀ ε : ℝ, 0 < ε → ∃ T₀ : ℕ, ∀ T : ℕ, T₀ ≤ T →
          ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)),
            clauseSeqProb p ω < ε) := by
    intro p hphalf hp1
    have hp0 : 0 < p := by linarith
    have h1mp : 0 < 1 - p := by linarith
    have hgap : 0 < clauseExpectedLLRGap p := by
      unfold clauseExpectedLLRGap
      have hrat : 1 < p / (1 - p) := (one_lt_div h1mp).mpr (by linarith)
      exact mul_pos (by linarith) (Real.log_pos hrat)
    have hbh_pos : 0 < bhattacharyyaFactor p := by
      unfold bhattacharyyaFactor
      exact mul_pos (by norm_num) (Real.sqrt_pos.mpr (mul_pos hp0 h1mp))
    have hbh_lt : bhattacharyyaFactor p < 1 := by
      unfold bhattacharyyaFactor
      have hsq : (2 * Real.sqrt (p * (1 - p))) ^ 2 < 1 ^ 2 := by
        rw [mul_pow, Real.sq_sqrt (mul_pos hp0 h1mp).le]
        have hpos : 0 < (2 * p - 1) ^ 2 := sq_pos_of_pos (by linarith)
        nlinarith
      nlinarith
    have hbound : ∀ T : ℕ,
        ∑ ω : Fin T → Bool,
          clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) =
            (bhattacharyyaFactor p) ^ T ∧
        ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)),
          clauseSeqProb p ω ≤ (bhattacharyyaFactor p) ^ T := by
      intro T
      have hmgf := clauseSeq_bhattacharyya_mgf p hp0 hp1 T
      refine ⟨hmgf, ?_⟩
      rw [← hmgf]
      set E_err := Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)
      calc
        ∑ ω ∈ E_err, clauseSeqProb p ω
            ≤ ∑ ω ∈ E_err,
                clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) := by
              refine Finset.sum_le_sum fun ω hω => ?_
              have hle0 : clauseSeqLLR p ω ≤ 0 := (Finset.mem_filter.mp hω).2
              have hexp1 : 1 ≤ Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) :=
                Real.one_le_exp (by linarith)
              have hpr := clauseSeqProb_nonneg hp0.le hp1.le ω
              nlinarith
        _ ≤ ∑ ω : Fin T → Bool,
              clauseSeqProb p ω * Real.exp (-(1 / 2 : ℝ) * clauseSeqLLR p ω) := by
              refine Finset.sum_le_univ_sum_of_nonneg fun ω => ?_
              exact mul_nonneg (clauseSeqProb_nonneg hp0.le hp1.le ω) (Real.exp_pos _).le
    have hreach : ∀ ε : ℝ, 0 < ε → ∃ T₀ : ℕ, ∀ T : ℕ, T₀ ≤ T →
        ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T → Bool => clauseSeqLLR p ω ≤ 0)),
          clauseSeqProb p ω < ε := by
      intro ε hε
      have htend : Filter.Tendsto (fun T : ℕ => (bhattacharyyaFactor p) ^ T)
          Filter.atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one hbh_pos.le hbh_lt
      have hev := (tendsto_order.mp htend).2 ε hε
      rcases Filter.eventually_atTop.mp hev with ⟨T₀, hT₀⟩
      exact ⟨T₀, fun T hT => lt_of_le_of_lt (hbound T).2 (hT₀ T hT)⟩
    exact ⟨hgap, hbh_pos, hbh_lt, hbound, hreach⟩
  have hpart3 :
      clauseExpectedLLRGap (1 / 2) = 0 ∧
      bhattacharyyaFactor (1 / 2) = 1 ∧
      ∀ (T : ℕ) (ω : Fin T → Bool), clauseSeqLLR (1 / 2) ω = 0 := by
    refine ⟨?_, ?_, ?_⟩
    · unfold clauseExpectedLLRGap
      norm_num
    · unfold bhattacharyyaFactor
      have h14 : (1 / 2 : ℝ) * (1 - 1 / 2) = (1 / 2 : ℝ) ^ 2 := by norm_num
      rw [h14, Real.sqrt_sq (by norm_num)]
      norm_num
    · intro T ω
      unfold clauseSeqLLR
      refine Finset.sum_eq_zero fun k _ => ?_
      cases ω k <;> norm_num
  exact ⟨hpart1, hpart2, hpart3⟩

end

/-! ## Registered `Foundation.Meta` Nodes (`rung := 0`, computable) -/

section RegisteredNodes

def node_anchor_gated_dual_timescale_sync_vs_dwell_erasure : NodeMeta :=
  { decl := ``anchor_gated_dual_timescale_sync_vs_dwell_erasure,
    rung := 0, kind := .proven, root := .rooted, imports := [],
    title := "EDGE 25A (ANCHOR-GATED DUAL-TIMESCALE SYNC VS UNGATED DWELL ERASURE): under constant offset μ and noiseless matched anchors, ungated fast-EMA exponentially erases held thoughts ((1-λ)^t s → 0) with ghost rebound and crosses into instantaneous canonical CLR pruning (dK/dt < 0 at fixed K), while anchor-gated dual-timescale tracking achieves 0% dwell erasure, exact geometric drift contraction (1-λ_a)^{anchorCount} → 0 on arbitrary interleaved streams, and sustained supercritical instantaneous CLR survival (dK/dt > 0)",
    paper := "Zero-NN Anchor-Gated Real-Time Brain <-> Living-Mind Manifold Sync & Closed-Loop Steering Laws (Edge 25)" }

def node_sentence_anchor_procrustes_identifiability_and_a_optimal_snr_law : NodeMeta :=
  { decl := ``sentence_anchor_procrustes_identifiability_and_a_optimal_snr_law,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 25B (SENTENCE-ANCHOR ORTHOGONAL PROCRUSTES IDENTIFIABILITY & DIAGONALIZED A-OPTIMAL SNR SCALING): exact O(r) Procrustes uniqueness biconditional via 1D Householder and 2D two-reflection blind-spot obstructions, diagonalized per-axis A-optimal variance bound σ² r² / (L B) under stationary L-frame averaging, quadratic r² dimensional scaling, and strict L_word / L_sent variance reduction for longer coherent sentence anchors",
    paper := "Zero-NN Anchor-Gated Real-Time Brain <-> Living-Mind Manifold Sync & Closed-Loop Steering Laws (Edge 25)" }

def node_synced_fiber_gauge_steering_efficiency_and_misalignment_tax : NodeMeta :=
  { decl := ``synced_fiber_gauge_steering_efficiency_and_misalignment_tax,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 25C (MANIFOLD-SYNCED FIBER-GAUGE STEERING EFFICIENCY & LOCAL FLUENCY-TAX DOMINANCE): arbitrary real-time EEG steering preserves Edge 23 zero syntactic-skeleton tax, obeys exact first-order covariance slope ρ V_* at β = 0 with ρ ≤ 0 first-order drift-waste KL catastrophe (0 < finiteKL whenever 0 < V_mis), and under η_orth² = 1 - ρ² strictly improves local steering efficiency while reducing matched-lift local quadratic KL fluency tax for ρ_sync > ρ_frz > 0 (exact isotropic ratio (ρ_frz / ρ_sync)²)",
    paper := "Zero-NN Anchor-Gated Real-Time Brain <-> Living-Mind Manifold Sync & Closed-Loop Steering Laws (Edge 25)" }

def node_closed_loop_clause_anchor_confirmation_contraction : NodeMeta :=
  { decl := ``closed_loop_clause_anchor_confirmation_contraction,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 25D (CLOSED-LOOP CLAUSE-ANCHOR CONFIRMATION CONTRACTION & ZERO-SNR HARD BOUNDARY): over T i.i.d. stationary Bern(p) rounds testing Bern(p)^⊗T vs Bern(1-p)^⊗T, sequential confirmation yields exact linear expected log-odds growth T (2p-1) log(p/(1-p)), exact Bhattacharyya MGF (2√(p(1-p)))^T, tie-inclusive exponential error bound P(LLR_T ≤ 0) ≤ (2√(p(1-p)))^T → 0 for any p ∈ (1/2, 1), and zero-information hard boundary at p = 1/2",
    paper := "Zero-NN Anchor-Gated Real-Time Brain <-> Living-Mind Manifold Sync & Closed-Loop Steering Laws (Edge 25)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws

/-! ## Complete Axiom Verification Checks (ALL 4 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws.anchor_gated_dual_timescale_sync_vs_dwell_erasure
#print axioms Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws.sentence_anchor_procrustes_identifiability_and_a_optimal_snr_law
#print axioms Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws.synced_fiber_gauge_steering_efficiency_and_misalignment_tax
#print axioms Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws.closed_loop_clause_anchor_confirmation_contraction
