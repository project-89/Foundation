/-
Rung 0 (substrate) — ZERO-NN CLOSED-LOOP PHASE-SPACE BRAIN <-> LIVING-MIND DIFFUSION,
ECHO-CHAMBER INSTABILITY VS. DRAFT-ANCHORED LYAPUNOV DAMPING, INTEGRATED LIVING CLR
CRYSTALLIZATION LATCH, AND FOLDCORE PERSONAL ADAPTATION LAWS (Edge 26):

1. **`Edge 26a` (`echo_chamber_instability_vs_draft_anchored_phase_damping`):**
   Formalizes the control-theoretic separation between raw unbuffered self-reading open-loop
   streaming and damped reading-as-writing phase-space diffusion (complementing `Edge 24c`'s
   reafferent loop-cut stability law):
   - **Open-Loop Self-Reading Echo-Chamber Instability (Larsen Amplification):** Under linear
     positive self-reading feedback `openLoopEchoStep g z_* x = x + g • (x - z_*)` (`g > 0`), any
     nonzero initial discrepancy `x₀ ≠ z_*` grows with amplification factor `1 + g > 1`:
     `‖x_t - z_*‖ = (1 + g)^t ‖x₀ - z_*‖ → +∞`;
   - **Iterated Draft-Anchored Euclidean Damping & Exact Orthogonal Privacy Invariance:**
     Projecting the **combined** ambient neural signal `(z_* - z) + v_priv(t)` onto the draft-intent
     gap (`draftGapFeedbackStep` / `draftGapFeedbackTraj`) annihilates any time-varying private
     inner-monologue stream satisfying `∀ t, ⟨z_* - z₀, v_priv(t)⟩ = 0` at every tick `t : ℕ`,
     matching `closedLoopDampedTraj` identically and contracting `‖z_t - z_*‖ = (1 - α)^t ‖z₀ - z_*‖ → 0`;
   - **Native Living Mind Filtered Spherical Geodesic Settling (`Wave 30` `sphereExpMapW30`):**
     Projecting the **combined** tangent drive `tangentProj z (z_* + v_priv(n))` onto the
     draft-target tangent ray `tangentProj z z_*` (`phaseLoopFilteredStep` / `phaseLoopFilteredTraj`,
     using `MotherPrimitive.tangentProj_idem`) guarantees for any private stream
     `∀ n, ⟨v_priv(n), z₀⟩ = 0 ∧ ⟨v_priv(n), z_*⟩ = 0`:
     (i) exact identity `phaseLoopFilteredTraj α z_* vSeq z₀ n = phaseLoopTraj α z_* z₀ n` (closing
     tangent leakage even when `v_priv(n)` is tangent to `S^{D-1}` at `z_n`),
     (ii) exact unit-sphere invariance `‖z_n‖ = 1` (`Wave 30` `norm_sphereExpMapW30`),
     (iii) exact orthogonal privacy `⟨v_priv(n), z_n⟩ = 0`,
     (iv) exact curved-manifold recurrence `φ(n+1) = φ(n) - α sin(φ(n))`, strict alignment
     monotonicity `⟨z_n, z_*⟩ < ⟨z_{n+1}, z_*⟩` when `⟨z_n, z_*⟩ < 1`, and geometric contraction
     `φ(n) ≤ (1 - 2α/π)^n φ(0) → 0` (`⟨z_n, z_*⟩ → 1`).

2. **`Edge 26b` (`two_timescale_phase_diffusion_convergence_and_readout_equivariance`):**
   Connects `LoheContinuousDepthLimit` on `S^{D-1}`, noisy Euclidean and multi-axis spherical
   reading-as-writing diffusion, and swappable `O(D)`-equivariant fiber-gauge readouts:
   - **Ambient Euler Escape, Retraction Defect & Depth Limit (`LoheContinuousDepthLimit`):**
     For any unit `z` and nonzero tangent `t ⊥ z`, an unnormalized ambient Euler step escapes the
     sphere (`‖z + h t‖ = √(1 + h² ‖t‖²) > 1`), `normalizedResidualUpdate` incurs quadratic
     retraction defect `≤ (1/2) h² ‖t‖²` (`normalizedResidualUpdate_geometricDefect_le`), and under
     `LoheContinuousDepthLimit`'s explicit stability/local-defect premises an `N`-layer discrete
     step family contracts at `O(1/N) → 0`, whereas native `phaseLoopTraj` stays identically on
     `S^{D-1}` (`‖phaseLoopTraj α z_* z₀ n‖ = 1` for every `n`);
   - **Euclidean Single-Step Noisy Directional Nudge & Global Step Optimality:**
     For unit probe `‖g‖ = 1` with `a = ⟨g, z_* - z⟩`, the exact Bernoulli expectation
     `p ‖(z + η g) - z_*‖² + (1 - p) ‖(z - η g) - z_*‖² = ‖z - z_*‖² - 2 η (2p - 1) a + η²`
     is globally minimized over all `η : ℝ` at `η_* = (2p - 1) a` with drop `-(2p - 1)² a²` (strict
     contraction for `1/2 < p ≤ 1`, `0 < a`, `0 < η < 2(2p - 1)a`), whereas at `p = 1/2` every
     `η > 0` strictly degrades expected squared error (`‖z - z_*‖² + η² > ‖z - z_*‖²`);
   - **Full `S^{r-1}` Product-Space Multi-Axis Recovery & Genuine Union Bound (`Edge 25d`):**
     On the genuine `r`-axis product space `Ω : Fin r → Fin T₀ → Bool` with product PMF
     `multiAxisProb r T₀ p Ω = ∏_j clauseSeqProb p (Ω j)` and hypercube-sphere vectors
     `hypercubeTarget r, hypercubeDecoded r T₀ p Ω ∈ S^{r-1}` (`‖·‖ = 1`), proves:
     (i) exact product normalization `∑_Ω multiAxisProb = 1`,
     (ii) exact linearity-of-expectation identity
     `∑_Ω multiAxisProb · ‖z_hat(Ω) - z_*‖² = 4 · axisMisclassProb p T₀ ≤ 4 · B(p)^{T₀} → 0`,
     (iii) genuine union bound on the actual event probability
     `P(∃ j, LLR_j ≤ 0) ≤ r · axisMisclassProb p T₀ ≤ r · B(p)^{T₀} → 0`, achieving `≤ δ` whenever
     `T₀ ≥ log(r / δ) / log(1 / B(p))`;
   - **Swappable `O(D)`-Equivariant `ReadoutAdapter` Invariance (Fixed `(π, p_tok)`):**
     Under ANY orthogonal chart rotation `Q ∈ O(D)` (`Qᵀ Q = 1`), `phaseLoopTraj` is strictly
     `O(D)`-equivariant (`Wave 30`), readout inner products `⟨Q u, Q z_n⟩` are preserved, and
     `Edge 23` `fiberGaugeDist` driven by inner-product energies is identically invariant.

3. **`Edge 26c` (`clr_crystallization_latch_false_commit_suppression_and_advance`, `root := .rooted`):**
   Upgrades `Edge 25a` to the **integrated non-autonomous canonical `CLR` trajectory**
   `clrTrajClamped` and explicit commit-and-advance state machine `clrAdvanceTraj` (`clauseIdx, K`)
   with live coupling gain `clrLiveGain K_floor K = max 0 (K - K_floor)`:
   - **Bessel Structural Laws:** Proves `0 < In 2 K`, `0 < R₀(K) < K / 2`, strict anti-monotonicity
     of `K ↦ R₀(K)/K` on `(0, ∞)` (`BesselDeriv.hasDerivAt_R0` + `BesselTuran.scha_sharp`), and
     strict monotonicity of `cCritAt r K = 2K / (r R₀(K)) > 4/r`;
   - **Subcritical Zero False Commits, Zero Spurious Advances & Fail-Closed `Edge 23` Restoration:**
     For `0 < η < r / 2`, `0 < K_floor ≤ K₀ < K_lock`, and ANY subcritical stream `c_t ≤ c_low < 4/r`,
     `clrTrajClamped` stays strictly `< K_lock` for ALL `t : ℕ`, `clrAdvanceTraj` records `0`
     commits for ALL `t`, `fiberSkeletonKL = 0` at every tick `t`, and in finite ticks `t ≥ T_prune`
     `K_t = K_floor`, `clrLiveGain = 0`, and `fiberGaugeDist` reduces pointwise to the uncorrupted
     prior `p` (`fiberGaugeDist π p E 0 v = p v`);
   - **Supercritical Resonant Ascent & Finite-Tick Commit-and-Advance Reset:**
     For ANY resonant stream `c_t ≥ c_high > cCritAt r K_lock` (requiring `r > 2 K_lock / R₀(K_lock) > 4`
     when `c_high ≤ 1`), `clrTrajClamped` rises by uniform margin `δ_lock > 0` below `K_lock`,
     `clrAdvanceTraj` executes its first commit-and-advance (`clauseIdx = 1, K = K₀`) within
     `T ≤ ⌈(K_lock - K₀) / δ_lock⌉` ticks, and `fiberSkeletonKL = 0` at every morph tick;
   - **Genuine `Edge 25a` Dwell Preservation vs. Ungated EMA Collapse Inside `clrTrajClamped`:**
     Feeding `Edge 25a`'s `gatedBaselineTraj` (`gate ≡ false`) via `snrCosAlign` into `clrTrajClamped`
     crystallizes in finite ticks whenever `cCritAt r K_lock < snrCosAlign s σ`, whereas feeding
     `Edge 25a`'s `ungatedEmaConst` decays `snrCosAlign` below `2/r < 4/r` after finite `T₀`,
     driving `clrTrajClamped` to the fail-closed floor `K_floor` (`clrLiveGain = 0`).

4. **`Edge 26d` (`foldcore_personal_adaptation_vs_stateless_frozen_readout`):**
   Quantifies the exact mathematical separation between Living Mind (`dK/dt ≠ 0` + `FoldCoreArchive`)
   and a stateless frozen readout (`dK/dt = 0`):
   - **Personal Basin Warm-Start Composed With `phaseLoopTraj`:** Proves (i) strict monotonicity of
     the actual curved angle map `φ ↦ φ - α sin φ` on `[0, π/2]` so a closer warm-start stays
     strictly closer at every tick `n : ℕ`, (ii) exact reachability `geodesicTicksToTol φ₀ (1 - 2α/π) ε ≤ n →
     phaseGeodesicAngle (phaseLoopTraj α z_* z₀ n) z_* ≤ ε`, and (iii) strict reduction of the
     continuous real upper-bound tick budget `geodesicTicksToTol` by `log(φ_frozen / φ_adapt) / log(1 / ρ_step) > 0`;
   - **Arbitrary-`D` Personal Anisotropic EEG Noise Whitening & Confirmation Acceleration:**
     For ANY channel count `D : ℕ` (`s, σ : Fin D → ℝ`, `∀ i, 0 < σ i`, `∑ s_i² > 0`), proves via
     the exact Lagrange identity `isoReadoutSNR_D s σ ≤ whitenedReadoutSNR_D s σ` with strict
     inequality whenever `∃ i j, s i ≠ 0 ∧ s j ≠ 0 ∧ σ i ≠ σ j` (equality iff all active channels
     share identical noise variance), and proves that any achieved accuracy lift
     `1/2 < p_stateless < p_adapt < 1` strictly shrinks `bhattacharyyaFactor` and strictly reduces
     the continuous confirmation tick budget `confirmTicksReq r p δ`;
   - **Full `Gate 18` `O(D)` Cross-Headset Vault Portability (`0.0` Distortion):** Under ANY
     orthogonal rotation `Q ∈ O(D)`, pure-geometric unit basin pages `pages k ∈ S^{D-1}` preserve
     unit norms, retrieval inner products `⟨Q q, Q (pages k)⟩`, geodesic angles, `geodesicTicksToTol`,
     and full `phaseLoopTraj` trajectories identically.

HARD BOUNDARY (do not round up):
- Proves pure finite-dimensional dynamical, Riemannian, analytic, and finite-sample probabilistic
  theorems (`rung := 0`; `Edge 26c` is `root := .rooted` via canonical `Foundation.Rung0.clrDrift`,
  while `Edge 26a`, `Edge 26b`, `Edge 26d` are `root := .mathematics` matching `MotherPrimitive.tangentProj_*`,
  `Edge 23`, and `Edge 25b–25d`).
- Does NOT claim any specific scalp EEG headset automatically achieves purely involuntary reading
  accuracy `p > 1/2` (that remains an empirical Phase-4 hardware hypothesis with explicit kill
  condition `p ≤ 0.55`).
- **Scope of `Edge 26a`:** Part 1 models linear positive self-reading echo feedback with scalar
  amplification factor `1 + g > 1`; Part 3 requires initial hemisphere overlap `0 ≤ ⟨z₀, z_*⟩`
  (antipodal `z₀ = -z_*` is an unstable stationary point where `tangentProj z₀ z_* = 0`).
- **Scope of `Edge 26b`:** Part 1 carries `LoheContinuousDepthLimit.lean`'s explicit bridge
  premises (Lipschitz stability and quadratic local defect of the depth-indexed family). Part 2a
  is Euclidean (not spherical) and evaluates the specific symmetric probe `z ± η g` (at `p < 1/2`,
  sign inversion carries signal; at `p = 1/2`, symmetric probes degrade by `+η²` and `Edge 25d`
  yields `LLR_T ≡ 0`). Part 2b assumes stationary i.i.d. `Bern(p)` rounds per axis. Part 3 proves
  `O(D)` equivariance for a **fixed `(π, p_tok)`** under joint rotation `(U_tok, z₀, z_*) ↦ (Q U_tok, Q z₀, Q z_*)`
  and does not prove cross-model `p_tok` agreement or zero Procrustes residual between distinct models.
- **Scope of `Edge 26c`:** Part 1 requires `c_t ≤ c_low < 4/r` (the global subcritical floor
  `inf_{K > 0} cCritAt r K = 4/r`) and `0 < η < r / 2`; intermediate streams `4/r ≤ c_t < cCritAt r K_lock`
  equilibrate at positive fixed points `K_*(c_t) < K_lock` under small steps. Part 2 requires
  uniform margin `c_t ≥ c_high > cCritAt r K_lock`, which for physical cosines `c_t ≤ 1` requires
  coordination `r > 2 K_lock / R₀(K_lock) > 4`.
- **Scope of `Edge 26d`:** `geodesicTicksToTol` and `confirmTicksReq` are continuous real upper-bound
  tick budgets (strict inequality on reals does not imply strict inequality of integer ceilings `⌈·⌉`
  when two values fall in the same unit interval), and Part 2b assumes an achieved reliability lift
  `p_adapt > p_stateless > 1/2` separately from Part 2a's SNR inequality.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.LoheContinuousDepthLimit
import Foundation.Rung0_Substrate.ArbitraryDepthLoheScopeStackAndMindLoopLaws
import Foundation.Rung0_Substrate.ZeroNNFiberGaugeFluencyLaws
import Foundation.Rung0_Substrate.ZeroNNPhaseSpaceBrainManifoldCouplingLaws
import Foundation.Rung0_Substrate.ZeroNNAnchorGatedRealtimeSyncLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Bessel
open Foundation.Rung0.ArbitraryDepthLoheScopeStackAndMindLoopLaws
open Foundation.Rung0.ZeroNNFiberGaugeFluencyLaws
open Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws
open Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws
open Filter Finset Matrix
open scoped BigOperators Topology

noncomputable section

/-! ## Section 1: Definitions & Helpers for `Edge 26a` (Echo Instability vs. Phase-Space Damping) -/

/-- One step of unbuffered self-reading open-loop streaming with positive echo gain `g`:
    `x_{t+1} = x_t + g • (x_t - z_*)`. -/
def openLoopEchoStep {D : ℕ} (g : ℝ) (z_star x : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  x + g • (x - z_star)

/-- `t`-step trajectory of unbuffered open-loop self-reading echo feedback. -/
def openLoopEchoTraj {D : ℕ} (g : ℝ) (z_star x0 : EuclideanSpace ℝ (Fin D)) (t : ℕ) :
    EuclideanSpace ℝ (Fin D) :=
  (openLoopEchoStep g z_star)^[t] x0

/-- Projection of vector `v` onto the 1D span of direction `d` (`0` when `d = 0`). -/
def projAlongDir {D : ℕ} (d v : EuclideanSpace ℝ (Fin D)) : EuclideanSpace ℝ (Fin D) :=
  if ‖d‖ = 0 then 0 else (inner ℝ d v / ‖d‖ ^ 2) • d

/-- Draft-anchored closed-loop damped step in `ℝ^D`: `z_{t+1} = (1 - α) • z_t + α • z_*`. -/
def closedLoopDampedStep {D : ℕ} (α : ℝ) (z_star z : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  (1 - α) • z + α • z_star

/-- `t`-step trajectory of clean draft-anchored Euclidean phase-space damping. -/
def closedLoopDampedTraj {D : ℕ} (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D)) (t : ℕ) :
    EuclideanSpace ℝ (Fin D) :=
  (closedLoopDampedStep α z_star)^[t] z0

/-- Draft-anchored step projecting the **combined** ambient neural signal `(z_* - z) + v_priv`
    onto the draft-intent gap `z_* - z`. -/
def draftGapFeedbackStep {D : ℕ} (α : ℝ) (z_star z v_priv : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  z + α • projAlongDir (z_star - z) ((z_star - z) + v_priv)

/-- Iterated perturbed Euclidean trajectory driven by a time-varying private-monologue stream `vSeq`. -/
def draftGapFeedbackTraj {D : ℕ} (α : ℝ) (z_star : EuclideanSpace ℝ (Fin D))
    (vSeq : ℕ → EuclideanSpace ℝ (Fin D)) (z0 : EuclideanSpace ℝ (Fin D)) :
    ℕ → EuclideanSpace ℝ (Fin D)
  | 0 => z0
  | t + 1 => draftGapFeedbackStep α z_star (draftGapFeedbackTraj α z_star vSeq z0 t) (vSeq t)

/-- One native Living Mind spherical geodesic step toward intent `z_*` via `Wave 30`
    `sphereExpMapW30 z (α • z_*)`. -/
def phaseLoopStep {D : ℕ} (α : ℝ) (z_star z : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  sphereExpMapW30 z (α • z_star)

/-- `n`-step native Living Mind internal phase-space looping trajectory on `S^{D-1}`. -/
def phaseLoopTraj {D : ℕ} (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D)) (n : ℕ) :
    EuclideanSpace ℝ (Fin D) :=
  (phaseLoopStep α z_star)^[n] z0

/-- Filtered spherical geodesic step projecting the **combined** tangent drive
    `tangentProj z (z_* + v_priv)` onto the draft-target tangent ray `tangentProj z z_*`. -/
def phaseLoopFilteredStep {D : ℕ} (α : ℝ) (z_star z v_priv : EuclideanSpace ℝ (Fin D)) :
    EuclideanSpace ℝ (Fin D) :=
  sphereExpMapW30 z (α • projAlongDir (tangentProj z z_star) (tangentProj z (z_star + v_priv)))

/-- Iterated filtered spherical geodesic trajectory driven by private-monologue stream `vSeq`. -/
def phaseLoopFilteredTraj {D : ℕ} (α : ℝ) (z_star : EuclideanSpace ℝ (Fin D))
    (vSeq : ℕ → EuclideanSpace ℝ (Fin D)) (z0 : EuclideanSpace ℝ (Fin D)) :
    ℕ → EuclideanSpace ℝ (Fin D)
  | 0 => z0
  | n + 1 => phaseLoopFilteredStep α z_star (phaseLoopFilteredTraj α z_star vSeq z0 n) (vSeq n)

/-- Exact geodesic angle `arccos ⟨z, z_*⟩` between unit vectors on `S^{D-1}`. -/
def phaseGeodesicAngle {D : ℕ} (z z_star : EuclideanSpace ℝ (Fin D)) : ℝ :=
  Real.arccos (inner ℝ z z_star)

lemma projAlongDir_self_add_orth {D : ℕ} {d v : EuclideanSpace ℝ (Fin D)}
    (horth : inner ℝ d v = 0) :
    projAlongDir d (d + v) = d := by
  unfold projAlongDir
  split_ifs with hd
  · exact (norm_eq_zero.mp hd).symm
  · have hdd : inner ℝ d d = ‖d‖ ^ 2 := real_inner_self_eq_norm_sq d
    have hsq_ne : ‖d‖ ^ 2 ≠ 0 := pow_ne_zero 2 hd
    rw [inner_add_right, horth, add_zero, hdd, div_self hsq_ne, one_smul]

lemma openLoopEchoTraj_sub {D : ℕ} (g : ℝ) (z_star x0 : EuclideanSpace ℝ (Fin D)) (t : ℕ) :
    openLoopEchoTraj g z_star x0 t - z_star = (1 + g) ^ t • (x0 - z_star) := by
  induction t with
  | zero =>
      simp [openLoopEchoTraj]
  | succ t ih =>
      have hiter : openLoopEchoTraj g z_star x0 (t + 1) =
          openLoopEchoStep g z_star (openLoopEchoTraj g z_star x0 t) := by
        unfold openLoopEchoTraj; rw [Function.iterate_succ_apply']
      rw [hiter]
      have hrew :
          openLoopEchoStep g z_star (openLoopEchoTraj g z_star x0 t) - z_star =
          (1 + g) • (openLoopEchoTraj g z_star x0 t - z_star) := by
        unfold openLoopEchoStep
        rw [add_smul, one_smul]
        abel
      rw [hrew, ih, smul_smul, pow_succ']

lemma openLoopEchoTraj_norm_err {D : ℕ} {g : ℝ} (hg : 0 ≤ 1 + g)
    (z_star x0 : EuclideanSpace ℝ (Fin D)) (t : ℕ) :
    ‖openLoopEchoTraj g z_star x0 t - z_star‖ = (1 + g) ^ t * ‖x0 - z_star‖ := by
  rw [openLoopEchoTraj_sub, norm_smul, Real.norm_eq_abs, abs_of_nonneg (pow_nonneg hg t)]

lemma closedLoopDampedTraj_sub {D : ℕ} (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D)) (t : ℕ) :
    closedLoopDampedTraj α z_star z0 t - z_star = (1 - α) ^ t • (z0 - z_star) := by
  induction t with
  | zero =>
      simp [closedLoopDampedTraj]
  | succ t ih =>
      have hiter : closedLoopDampedTraj α z_star z0 (t + 1) =
          closedLoopDampedStep α z_star (closedLoopDampedTraj α z_star z0 t) := by
        unfold closedLoopDampedTraj; rw [Function.iterate_succ_apply']
      rw [hiter]
      have hrew :
          closedLoopDampedStep α z_star (closedLoopDampedTraj α z_star z0 t) - z_star =
          (1 - α) • (closedLoopDampedTraj α z_star z0 t - z_star) := by
        unfold closedLoopDampedStep
        rw [smul_sub, sub_smul, sub_smul, one_smul, one_smul]
        abel
      rw [hrew, ih, smul_smul, pow_succ']

lemma closedLoopDampedTraj_norm_err {D : ℕ} {α : ℝ} (hα : α ≤ 1)
    (z_star z0 : EuclideanSpace ℝ (Fin D)) (t : ℕ) :
    ‖closedLoopDampedTraj α z_star z0 t - z_star‖ = (1 - α) ^ t * ‖z0 - z_star‖ := by
  rw [closedLoopDampedTraj_sub, norm_smul, Real.norm_eq_abs,
    abs_of_nonneg (pow_nonneg (by linarith) t)]

lemma draftGapFeedbackStep_orth_eq {D : ℕ} (α : ℝ) (z_star z v_priv : EuclideanSpace ℝ (Fin D))
    (horth : inner ℝ (z_star - z) v_priv = 0) :
    draftGapFeedbackStep α z_star z v_priv = closedLoopDampedStep α z_star z := by
  unfold draftGapFeedbackStep closedLoopDampedStep
  rw [projAlongDir_self_add_orth horth, smul_sub, sub_smul, one_smul]
  abel

lemma draftGapFeedbackTraj_orth_eq {D : ℕ} (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D))
    (vSeq : ℕ → EuclideanSpace ℝ (Fin D))
    (horth : ∀ t : ℕ, inner ℝ (z_star - z0) (vSeq t) = 0) :
    ∀ t : ℕ, draftGapFeedbackTraj α z_star vSeq z0 t = closedLoopDampedTraj α z_star z0 t := by
  intro t
  induction t with
  | zero =>
      simp [draftGapFeedbackTraj, closedLoopDampedTraj]
  | succ t ih =>
      unfold draftGapFeedbackTraj
      rw [ih]
      have hgap : z_star - closedLoopDampedTraj α z_star z0 t = (1 - α) ^ t • (z_star - z0) := by
        have h1 := closedLoopDampedTraj_sub α z_star z0 t
        have h2 : z_star - closedLoopDampedTraj α z_star z0 t =
            -(closedLoopDampedTraj α z_star z0 t - z_star) := by abel
        rw [h2, h1, ← smul_neg, neg_sub]
      have horth_t : inner ℝ (z_star - closedLoopDampedTraj α z_star z0 t) (vSeq t) = 0 := by
        rw [hgap, real_inner_smul_left, horth t, mul_zero]
      rw [draftGapFeedbackStep_orth_eq α z_star _ (vSeq t) horth_t]
      unfold closedLoopDampedTraj
      rw [Function.iterate_succ_apply']

lemma norm_phaseLoopTraj {D : ℕ} (α : ℝ) (z_star : EuclideanSpace ℝ (Fin D))
    {z0 : EuclideanSpace ℝ (Fin D)} (hz0 : ‖z0‖ = 1) (n : ℕ) :
    ‖phaseLoopTraj α z_star z0 n‖ = 1 := by
  induction n with
  | zero =>
      simpa [phaseLoopTraj] using hz0
  | succ n ih =>
      unfold phaseLoopTraj at ih ⊢
      rw [Function.iterate_succ_apply']
      exact norm_sphereExpMapW30 ih (α • z_star)

lemma inner_orth_phaseLoopStep {D : ℕ} (α : ℝ) {z_star z v_priv : EuclideanSpace ℝ (Fin D)}
    (hvz : inner ℝ v_priv z = 0) (hvzstar : inner ℝ v_priv z_star = 0) :
    inner ℝ v_priv (phaseLoopStep α z_star z) = 0 := by
  unfold phaseLoopStep sphereExpMapW30
  dsimp only
  split_ifs
  · exact hvz
  · have hvtan : inner ℝ v_priv (tangentProj z (α • z_star)) = 0 := by
      unfold tangentProj
      rw [inner_sub_right, inner_smul_right, inner_smul_right, hvzstar, hvz]
      ring
    rw [inner_add_right, inner_smul_right, inner_smul_right, inner_smul_right, hvz, hvtan]
    ring

lemma inner_orth_phaseLoopTraj {D : ℕ} (α : ℝ) {z_star z0 v_priv : EuclideanSpace ℝ (Fin D)}
    (hvz0 : inner ℝ v_priv z0 = 0) (hvzstar : inner ℝ v_priv z_star = 0) (n : ℕ) :
    inner ℝ v_priv (phaseLoopTraj α z_star z0 n) = 0 := by
  induction n with
  | zero =>
      simpa [phaseLoopTraj] using hvz0
  | succ n ih =>
      unfold phaseLoopTraj at ih ⊢
      rw [Function.iterate_succ_apply']
      exact inner_orth_phaseLoopStep α ih hvzstar

lemma tangentProj_add {D : ℕ} (z u v : EuclideanSpace ℝ (Fin D)) :
    tangentProj z (u + v) = tangentProj z u + tangentProj z v := by
  unfold tangentProj
  rw [inner_add_left, add_smul]
  abel

lemma tangentProj_smul {D : ℕ} (z : EuclideanSpace ℝ (Fin D)) (a : ℝ) (v : EuclideanSpace ℝ (Fin D)) :
    tangentProj z (a • v) = a • tangentProj z v := by
  unfold tangentProj
  rw [real_inner_smul_left, smul_sub, smul_smul]

/-- Filtering the combined tangent drive `tangentProj z (z_* + v_priv)` along `tangentProj z z_*`
    annihilates any private inner-monologue vector `v_priv ⊥ {z, z_*}` (even when `v_priv` is
    tangent to `S^{D-1}` at `z`!) via `MotherPrimitive.tangentProj_idem`. -/
lemma phaseLoopFilteredStep_orth_eq {D : ℕ} (α : ℝ) {z_star z v_priv : EuclideanSpace ℝ (Fin D)}
    (hz : ‖z‖ = 1) (hvz : inner ℝ v_priv z = 0) (hvzstar : inner ℝ v_priv z_star = 0) :
    phaseLoopFilteredStep α z_star z v_priv = phaseLoopStep α z_star z := by
  have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  have htan_orth : inner ℝ (tangentProj z z_star) (tangentProj z v_priv) = 0 := by
    unfold tangentProj
    rw [inner_sub_left, inner_sub_right, inner_sub_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      hzz, real_inner_comm v_priv z, real_inner_comm v_priv z_star, hvz, hvzstar]
    ring
  unfold phaseLoopFilteredStep phaseLoopStep
  rw [tangentProj_add, projAlongDir_self_add_orth htan_orth]
  unfold sphereExpMapW30
  dsimp only
  rw [tangentProj_smul, tangentProj_idem z z_star hzz, ← tangentProj_smul]

lemma phaseLoopFilteredTraj_orth_eq {D : ℕ} (α : ℝ) {z_star z0 : EuclideanSpace ℝ (Fin D)}
    (hz0 : ‖z0‖ = 1) (vSeq : ℕ → EuclideanSpace ℝ (Fin D))
    (horth : ∀ n : ℕ, inner ℝ (vSeq n) z0 = 0 ∧ inner ℝ (vSeq n) z_star = 0) :
    ∀ n : ℕ, phaseLoopFilteredTraj α z_star vSeq z0 n = phaseLoopTraj α z_star z0 n := by
  intro n
  induction n with
  | zero =>
      simp [phaseLoopFilteredTraj, phaseLoopTraj]
  | succ n ih =>
      unfold phaseLoopFilteredTraj
      rw [ih]
      have hzn : ‖phaseLoopTraj α z_star z0 n‖ = 1 := norm_phaseLoopTraj α z_star hz0 n
      have hv_zn : inner ℝ (vSeq n) (phaseLoopTraj α z_star z0 n) = 0 :=
        inner_orth_phaseLoopTraj α (horth n).1 (horth n).2 n
      rw [phaseLoopFilteredStep_orth_eq α hzn hv_zn (horth n).2]
      unfold phaseLoopTraj
      rw [Function.iterate_succ_apply']

/-- Exact one-step inner product & geodesic angle identity for `phaseLoopStep α z_* z` on `S^{D-1}`. -/
lemma phaseLoopStep_inner_and_angle {D : ℕ} {α : ℝ} (hα_pos : 0 < α) (hα_le : α ≤ 1)
    {z z_star : EuclideanSpace ℝ (Fin D)} (hz : ‖z‖ = 1) (hzs : ‖z_star‖ = 1)
    (hhemi : 0 ≤ inner ℝ z z_star) :
    let φ := phaseGeodesicAngle z z_star
    inner ℝ (phaseLoopStep α z_star z) z_star = Real.cos (φ - α * Real.sin φ) ∧
    0 ≤ inner ℝ (phaseLoopStep α z_star z) z_star ∧
    phaseGeodesicAngle (phaseLoopStep α z_star z) z_star = φ - α * Real.sin φ ∧
    phaseGeodesicAngle (phaseLoopStep α z_star z) z_star ≤ (1 - 2 * α / Real.pi) * φ := by
  dsimp only
  set c := inner ℝ z z_star
  set φ := Real.arccos c
  have hc_le_one : c ≤ 1 := by
    have hcs := real_inner_le_norm z z_star
    rw [hz, hzs, mul_one] at hcs
    exact hcs
  have hc_ge_neg : -1 ≤ c := by linarith
  have hcos_φ : Real.cos φ = c := Real.cos_arccos hc_ge_neg hc_le_one
  have hφ_nonneg : 0 ≤ φ := Real.arccos_nonneg c
  have hφ_le_pi2 : φ ≤ Real.pi / 2 := Real.arccos_le_pi_div_two.mpr hhemi
  have hsin_φ_nonneg : 0 ≤ Real.sin φ :=
    Real.sin_nonneg_of_nonneg_of_le_pi hφ_nonneg (by linarith [Real.pi_pos])
  have hsin_sq : Real.sin φ ^ 2 = 1 - c ^ 2 := by
    have h1 := Real.sin_sq_add_cos_sq φ
    rw [hcos_φ] at h1
    linarith
  have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  have hzs2 : inner ℝ z_star z_star = 1 := by rw [real_inner_self_eq_norm_sq, hzs]; norm_num
  set t := tangentProj z (α • z_star)
  have hcz : inner ℝ z_star z = c := real_inner_comm z z_star
  have ht_eq : t = α • (z_star - c • z) := by
    show tangentProj z (α • z_star) = α • (z_star - c • z)
    unfold tangentProj
    rw [real_inner_smul_left, hcz, smul_sub, smul_smul]
  have hinner_t_zs : inner ℝ t z_star = α * (1 - c ^ 2) := by
    rw [ht_eq, real_inner_smul_left, inner_sub_left, real_inner_smul_left, hzs2]
    ring
  have hnorm_t_sq : ‖t‖ ^ 2 = (α * Real.sin φ) ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ht_eq, real_inner_smul_left, real_inner_smul_right,
      inner_sub_left, inner_sub_right, inner_sub_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      hzs2, hzz, hcz]
    change α * (α * (1 - c * c - (c * c - c * (c * 1)))) = (α * Real.sin φ) ^ 2
    linear_combination -(α ^ 2) * hsin_sq
  have hnorm_t : ‖t‖ = α * Real.sin φ := by
    have h1 : 0 ≤ α * Real.sin φ := mul_nonneg hα_pos.le hsin_φ_nonneg
    nlinarith [norm_nonneg t, hnorm_t_sq]
  have hinner_step : inner ℝ (phaseLoopStep α z_star z) z_star = Real.cos (φ - α * Real.sin φ) := by
    unfold phaseLoopStep sphereExpMapW30
    dsimp only
    split_ifs with hθ
    · have hzero : α * Real.sin φ = 0 := hnorm_t.symm.trans hθ
      rw [hzero, sub_zero, hcos_φ]
    · have hθ_pos : 0 < α * Real.sin φ := by
        have htpos : 0 < ‖t‖ := lt_of_le_of_ne (norm_nonneg _) (Ne.symm hθ)
        simpa [hnorm_t] using htpos
      rw [inner_add_left, real_inner_smul_left, real_inner_smul_left, real_inner_smul_left]
      have h_t_val : inner ℝ (tangentProj z (α • z_star)) z_star = α * Real.sin φ ^ 2 := by
        simpa [t, hsin_sq] using hinner_t_zs
      rw [h_t_val, show ‖tangentProj z (α • z_star)‖ = α * Real.sin φ from hnorm_t,
        Real.cos_sub, hcos_φ]
      have hne : α * Real.sin φ ≠ 0 := hθ_pos.ne'
      change Real.cos (α * Real.sin φ) * c +
          Real.sin (α * Real.sin φ) * ((α * Real.sin φ)⁻¹ * (α * Real.sin φ ^ 2)) =
        c * Real.cos (α * Real.sin φ) + Real.sin φ * Real.sin (α * Real.sin φ)
      field_simp [hne]
  have hsin_le_φ : Real.sin φ ≤ φ := Real.sin_le hφ_nonneg
  have hφ_sub_nonneg : 0 ≤ φ - α * Real.sin φ := by nlinarith
  have hφ_sub_le_pi2 : φ - α * Real.sin φ ≤ Real.pi / 2 := by
    nlinarith [mul_nonneg hα_pos.le hsin_φ_nonneg]
  have hcos_nonneg : 0 ≤ Real.cos (φ - α * Real.sin φ) :=
    Real.cos_nonneg_of_mem_Icc ⟨by linarith [Real.pi_pos], hφ_sub_le_pi2⟩
  have hangle_eq : phaseGeodesicAngle (phaseLoopStep α z_star z) z_star = φ - α * Real.sin φ := by
    unfold phaseGeodesicAngle
    rw [hinner_step]
    exact Real.arccos_cos hφ_sub_nonneg (by linarith [Real.pi_pos])
  have hmul_le_sin : 2 / Real.pi * φ ≤ Real.sin φ := Real.mul_le_sin hφ_nonneg hφ_le_pi2
  have hcontract : φ - α * Real.sin φ ≤ (1 - 2 * α / Real.pi) * φ := by
    have h1 : α * (2 / Real.pi * φ) ≤ α * Real.sin φ :=
      mul_le_mul_of_nonneg_left hmul_le_sin hα_pos.le
    have h2 : α * (2 / Real.pi * φ) = 2 * α / Real.pi * φ := by ring
    linarith
  exact ⟨hinner_step, by rw [hinner_step]; exact hcos_nonneg, hangle_eq, by rw [hangle_eq]; exact hcontract⟩

/-- **EDGE 26A (`echo_chamber_instability_vs_draft_anchored_phase_damping`)**:
    Proves that unbuffered self-reading open-loop streaming diverges exponentially (`(1+g)^t → +∞`),
    whereas iterated draft-anchored closed-loop feedback projects combined ambient signals cleanly
    to annihilate orthogonal private commentary across all ticks in BOTH Euclidean (`draftGapFeedbackTraj`)
    and curved `Wave 30` spherical geodesic dynamics (`phaseLoopFilteredTraj`), contracting
    geometrically toward the intended basin `z_*`. -/
theorem echo_chamber_instability_vs_draft_anchored_phase_damping :
    -- Part 1: Open-loop self-reading echo-chamber instability (exponential blowup -> +∞)
    (∀ {D : ℕ} (g : ℝ) (z_star x0 : EuclideanSpace ℝ (Fin D)),
      0 < g → x0 ≠ z_star →
      (∀ t : ℕ, ‖openLoopEchoTraj g z_star x0 t - z_star‖ = (1 + g) ^ t * ‖x0 - z_star‖) ∧
      (∀ t : ℕ, ‖openLoopEchoTraj g z_star x0 t - z_star‖ <
        ‖openLoopEchoTraj g z_star x0 (t + 1) - z_star‖) ∧
      Tendsto (fun t => ‖openLoopEchoTraj g z_star x0 t - z_star‖) atTop atTop) ∧
    -- Part 2: Iterated draft-anchored Euclidean damping + exact orthogonal privacy across all ticks
    (∀ {D : ℕ} (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D))
      (vSeq : ℕ → EuclideanSpace ℝ (Fin D)),
      0 < α → α < 1 → (∀ t : ℕ, inner ℝ (z_star - z0) (vSeq t) = 0) →
      (∀ t : ℕ, draftGapFeedbackTraj α z_star vSeq z0 t = closedLoopDampedTraj α z_star z0 t) ∧
      (∀ t : ℕ, ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖ = (1 - α) ^ t * ‖z0 - z_star‖) ∧
      (z0 ≠ z_star → ∀ t : ℕ,
        ‖draftGapFeedbackTraj α z_star vSeq z0 (t + 1) - z_star‖ <
        ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖) ∧
      Tendsto (fun t => ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖) atTop (nhds 0)) ∧
    -- Part 3: Filtered native Living Mind spherical geodesic settling (`Wave 30`) + orthogonal privacy
    (∀ {D : ℕ} (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D))
      (vSeq : ℕ → EuclideanSpace ℝ (Fin D)),
      0 < α → α ≤ 1 → ‖z0‖ = 1 → ‖z_star‖ = 1 → 0 ≤ inner ℝ z0 z_star →
      (∀ n : ℕ, inner ℝ (vSeq n) z0 = 0 ∧ inner ℝ (vSeq n) z_star = 0) →
      (∀ n : ℕ, phaseLoopFilteredTraj α z_star vSeq z0 n = phaseLoopTraj α z_star z0 n) ∧
      (∀ n : ℕ, ‖phaseLoopFilteredTraj α z_star vSeq z0 n‖ = 1) ∧
      (∀ n : ℕ, inner ℝ (vSeq n) (phaseLoopFilteredTraj α z_star vSeq z0 n) = 0) ∧
      (∀ n : ℕ,
        phaseGeodesicAngle (phaseLoopFilteredTraj α z_star vSeq z0 (n + 1)) z_star =
          phaseGeodesicAngle (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star -
            α * Real.sin (phaseGeodesicAngle (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star)) ∧
      (∀ n : ℕ,
        phaseGeodesicAngle (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star ≤
          (1 - 2 * α / Real.pi) ^ n * phaseGeodesicAngle z0 z_star) ∧
      (∀ n : ℕ, inner ℝ (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star < 1 →
        inner ℝ (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star <
        inner ℝ (phaseLoopFilteredTraj α z_star vSeq z0 (n + 1)) z_star) ∧
      Tendsto (fun n => phaseGeodesicAngle (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star)
        atTop (nhds 0) ∧
      Tendsto (fun n => inner ℝ (phaseLoopFilteredTraj α z_star vSeq z0 n) z_star)
        atTop (nhds 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · -- Part 1
    intro D g z_star x0 hg hne
    have hnorm_pos : 0 < ‖x0 - z_star‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
    have h1g : 1 < 1 + g := by linarith
    have hnorm_eq : ∀ t, ‖openLoopEchoTraj g z_star x0 t - z_star‖ = (1 + g) ^ t * ‖x0 - z_star‖ :=
      fun t => openLoopEchoTraj_norm_err (by linarith) z_star x0 t
    have hstrict : ∀ t, ‖openLoopEchoTraj g z_star x0 t - z_star‖ <
        ‖openLoopEchoTraj g z_star x0 (t + 1) - z_star‖ := by
      intro t
      rw [hnorm_eq t, hnorm_eq (t + 1), pow_succ]
      have hp : 0 < (1 + g) ^ t := pow_pos (by linarith) t
      nlinarith [mul_pos hp hnorm_pos]
    have htend : Tendsto (fun t => ‖openLoopEchoTraj g z_star x0 t - z_star‖) atTop atTop := by
      have heq : (fun t => ‖openLoopEchoTraj g z_star x0 t - z_star‖) =
          (fun t => (1 + g) ^ t * ‖x0 - z_star‖) := funext hnorm_eq
      rw [heq]
      exact (tendsto_pow_atTop_atTop_of_one_lt h1g).atTop_mul_const hnorm_pos
    exact ⟨hnorm_eq, hstrict, htend⟩
  · -- Part 2
    intro D α z_star z0 vSeq hα_pos hα_lt horth
    have heq_traj : ∀ t, draftGapFeedbackTraj α z_star vSeq z0 t = closedLoopDampedTraj α z_star z0 t :=
      draftGapFeedbackTraj_orth_eq α z_star z0 vSeq horth
    have hnorm_eq : ∀ t, ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖ =
        (1 - α) ^ t * ‖z0 - z_star‖ := by
      intro t
      rw [heq_traj t]
      exact closedLoopDampedTraj_norm_err hα_lt.le z_star z0 t
    have hstrict : z0 ≠ z_star → ∀ t,
        ‖draftGapFeedbackTraj α z_star vSeq z0 (t + 1) - z_star‖ <
        ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖ := by
      intro hne t
      rw [hnorm_eq (t + 1), hnorm_eq t, pow_succ]
      have hp : 0 < (1 - α) ^ t := pow_pos (by linarith) t
      have hnp : 0 < ‖z0 - z_star‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
      nlinarith [mul_pos hp hnp]
    have htend : Tendsto (fun t => ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖) atTop (nhds 0) := by
      have heq : (fun t => ‖draftGapFeedbackTraj α z_star vSeq z0 t - z_star‖) =
          (fun t => (1 - α) ^ t * ‖z0 - z_star‖) := funext hnorm_eq
      rw [heq]
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)).mul_const ‖z0 - z_star‖
    exact ⟨heq_traj, hnorm_eq, hstrict, htend⟩
  · -- Part 3
    intro D α z_star z0 vSeq hα_pos hα_le hz0 hzs hhemi0 horth
    have heq_f : ∀ n, phaseLoopFilteredTraj α z_star vSeq z0 n = phaseLoopTraj α z_star z0 n :=
      phaseLoopFilteredTraj_orth_eq α hz0 vSeq horth
    have hnorm_all : ∀ n, ‖phaseLoopTraj α z_star z0 n‖ = 1 :=
      fun n => norm_phaseLoopTraj α z_star hz0 n
    have hpriv_all : ∀ n, inner ℝ (vSeq n) (phaseLoopTraj α z_star z0 n) = 0 :=
      fun n => inner_orth_phaseLoopTraj α (horth n).1 (horth n).2 n
    have hhemi_all : ∀ n, 0 ≤ inner ℝ (phaseLoopTraj α z_star z0 n) z_star := by
      intro n
      induction n with
      | zero => simpa [phaseLoopTraj] using hhemi0
      | succ n ih =>
          have hstep := phaseLoopStep_inner_and_angle hα_pos hα_le (hnorm_all n) hzs ih
          have hiter : phaseLoopTraj α z_star z0 (n + 1) =
              phaseLoopStep α z_star (phaseLoopTraj α z_star z0 n) := by
            unfold phaseLoopTraj; rw [Function.iterate_succ_apply']
          rw [hiter]
          exact hstep.2.1
    have hstep_all : ∀ n,
        inner ℝ (phaseLoopTraj α z_star z0 (n + 1)) z_star =
          Real.cos (phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star -
            α * Real.sin (phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star)) ∧
        phaseGeodesicAngle (phaseLoopTraj α z_star z0 (n + 1)) z_star =
          phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star -
            α * Real.sin (phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star) ∧
        phaseGeodesicAngle (phaseLoopTraj α z_star z0 (n + 1)) z_star ≤
          (1 - 2 * α / Real.pi) * phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star := by
      intro n
      have hiter : phaseLoopTraj α z_star z0 (n + 1) =
          phaseLoopStep α z_star (phaseLoopTraj α z_star z0 n) := by
        unfold phaseLoopTraj; rw [Function.iterate_succ_apply']
      rw [hiter]
      have hs := phaseLoopStep_inner_and_angle hα_pos hα_le (hnorm_all n) hzs (hhemi_all n)
      exact ⟨hs.1, hs.2.2.1, hs.2.2.2⟩
    have hrate_nonneg : 0 ≤ 1 - 2 * α / Real.pi := by
      have hpi : (2 : ℝ) < Real.pi := by linarith [Real.pi_gt_three]
      have h2a : 2 * α / Real.pi ≤ 2 / Real.pi :=
        div_le_div_of_nonneg_right (by linarith) Real.pi_pos.le
      have h2pi : 2 / Real.pi < 1 := (div_lt_one Real.pi_pos).mpr hpi
      linarith
    have hrate_lt_one : 1 - 2 * α / Real.pi < 1 := by
      have : 0 < 2 * α / Real.pi := by positivity
      linarith
    have hangle_bound : ∀ n,
        phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star ≤
          (1 - 2 * α / Real.pi) ^ n * phaseGeodesicAngle z0 z_star := by
      intro n
      induction n with
      | zero => simp [phaseLoopTraj]
      | succ n ih =>
          calc phaseGeodesicAngle (phaseLoopTraj α z_star z0 (n + 1)) z_star
              ≤ (1 - 2 * α / Real.pi) * phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star :=
                (hstep_all n).2.2
            _ ≤ (1 - 2 * α / Real.pi) * ((1 - 2 * α / Real.pi) ^ n * phaseGeodesicAngle z0 z_star) :=
                mul_le_mul_of_nonneg_left ih hrate_nonneg
            _ = (1 - 2 * α / Real.pi) ^ (n + 1) * phaseGeodesicAngle z0 z_star := by
                rw [pow_succ']; ring
    have hstrict_inner : ∀ n, inner ℝ (phaseLoopTraj α z_star z0 n) z_star < 1 →
        inner ℝ (phaseLoopTraj α z_star z0 n) z_star <
        inner ℝ (phaseLoopTraj α z_star z0 (n + 1)) z_star := by
      intro n hlt1
      set cn := inner ℝ (phaseLoopTraj α z_star z0 n) z_star
      set φn := phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star
      have hφ_pos : 0 < φn := by
        unfold φn phaseGeodesicAngle
        have h := Real.strictAntiOn_arccos
          (⟨by linarith [hhemi_all n], hlt1.le⟩ : cn ∈ Set.Icc (-1 : ℝ) 1)
          (⟨by norm_num, le_rfl⟩ : (1 : ℝ) ∈ Set.Icc (-1 : ℝ) 1) hlt1
        simpa [Real.arccos_one] using h
      have hφ_le_pi2 : φn ≤ Real.pi / 2 := Real.arccos_le_pi_div_two.mpr (hhemi_all n)
      have hsin_pos : 0 < Real.sin φn :=
        Real.sin_pos_of_pos_of_lt_pi hφ_pos (by linarith [Real.pi_pos])
      have hsub_nonneg : 0 ≤ φn - α * Real.sin φn := by
        have h1 : Real.sin φn ≤ φn := Real.sin_le hφ_pos.le
        nlinarith
      have hsub_lt : φn - α * Real.sin φn < φn := by nlinarith
      rw [(hstep_all n).1]
      have hcos_φn : Real.cos φn = cn :=
        Real.cos_arccos (by linarith [hhemi_all n]) hlt1.le
      rw [← hcos_φn]
      exact Real.strictAntiOn_cos
        ⟨hsub_nonneg, by linarith [Real.pi_pos]⟩
        ⟨hφ_pos.le, by linarith [Real.pi_pos]⟩
        hsub_lt
    have htend_angle : Tendsto (fun n => phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star)
        atTop (nhds 0) := by
      refine squeeze_zero (fun n => Real.arccos_nonneg _) hangle_bound ?_
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hrate_nonneg hrate_lt_one).mul_const
        (phaseGeodesicAngle z0 z_star)
    have htend_inner : Tendsto (fun n => inner ℝ (phaseLoopTraj α z_star z0 n) z_star)
        atTop (nhds 1) := by
      have hcos_eq : (fun n => inner ℝ (phaseLoopTraj α z_star z0 n) z_star) =
          fun n => Real.cos (phaseGeodesicAngle (phaseLoopTraj α z_star z0 n) z_star) := by
        funext n
        have hle1 : inner ℝ (phaseLoopTraj α z_star z0 n) z_star ≤ 1 := by
          have h := real_inner_le_norm (phaseLoopTraj α z_star z0 n) z_star
          rw [hnorm_all n, hzs, mul_one] at h
          exact h
        exact (Real.cos_arccos (by linarith [hhemi_all n]) hle1).symm
      rw [hcos_eq]
      have hcomp := (Real.continuous_cos.tendsto 0).comp htend_angle
      simpa [Function.comp_def, Real.cos_zero] using hcomp
    refine ⟨heq_f, fun n => by rw [heq_f]; exact hnorm_all n,
      fun n => by rw [heq_f]; exact hpriv_all n,
      fun n => by rw [heq_f, heq_f]; exact (hstep_all n).2.1,
      fun n => by rw [heq_f]; exact hangle_bound n,
      fun n h => by rw [heq_f, heq_f]; exact hstrict_inner n (by simpa [heq_f] using h), ?_, ?_⟩
    · simpa [heq_f] using htend_angle
    · simpa [heq_f] using htend_inner

/-! ## Section 2: Definitions & Helpers for `Edge 26b` (Two-Timescale Diffusion & Readout Equivariance) -/

/-- Exact Bernoulli expected squared distance to `z_*` after one Euclidean noisy reading-as-writing
    nudge `z ± η • g` along unit probe `g` with directional reliability `p`. -/
def noisyProbeExpectedSqErr {D : ℕ} (z z_star g : EuclideanSpace ℝ (Fin D)) (p η : ℝ) : ℝ :=
  p * ‖(z + η • g) - z_star‖ ^ 2 + (1 - p) * ‖(z - η • g) - z_star‖ ^ 2

/-- Tie-inclusive per-axis misclassification probability from `Edge 25d` (`LLR_T ≤ 0`). -/
def axisMisclassProb (p : ℝ) (T0 : ℕ) : ℝ :=
  ∑ ω ∈ (Finset.univ.filter (fun ω : Fin T0 → Bool => clauseSeqLLR p ω ≤ 0)),
    clauseSeqProb p ω

/-- Genuine product probability mass function on `r` independent semantic axes × `T₀` rounds. -/
def multiAxisProb (r T0 : ℕ) (p : ℝ) (Ω : Fin r → Fin T0 → Bool) : ℝ :=
  ∏ j : Fin r, clauseSeqProb p (Ω j)

/-- Target unit vector `(1/√r, ..., 1/√r)` on the hypercube-inscribed sphere `S^{r-1}`. -/
def hypercubeTarget (r : ℕ) : EuclideanSpace ℝ (Fin r) :=
  WithLp.toLp 2 (fun _ : Fin r => (1 : ℝ) / Real.sqrt (r : ℝ))

/-- Decoded unit vector on `S^{r-1}` from `r` axis LLR confirmation outcomes `Ω`. -/
def hypercubeDecoded (r T0 : ℕ) (p : ℝ) (Ω : Fin r → Fin T0 → Bool) : EuclideanSpace ℝ (Fin r) :=
  WithLp.toLp 2 (fun j : Fin r =>
    (if 0 < clauseSeqLLR p (Ω j) then (1 : ℝ) else -1) / Real.sqrt (r : ℝ))

/-- Actual full-product-space probability that at least one of the `r` axes mis-locks. -/
def multiAxisExactMisclassProb (r T0 : ℕ) (p : ℝ) : ℝ :=
  ∑ Ω ∈ (Finset.univ.filter (fun Ω : Fin r → Fin T0 → Bool =>
      ∃ j : Fin r, clauseSeqLLR p (Ω j) ≤ 0)),
    multiAxisProb r T0 p Ω

lemma clauseSeqProb_nonneg {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) {T0 : ℕ} (ω : Fin T0 → Bool) :
    0 ≤ clauseSeqProb p ω := by
  unfold clauseSeqProb
  refine Finset.prod_nonneg fun k _ => ?_
  cases ω k <;> simp <;> linarith

lemma multiAxisProb_nonneg {r T0 : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1)
    (Ω : Fin r → Fin T0 → Bool) :
    0 ≤ multiAxisProb r T0 p Ω :=
  Finset.prod_nonneg fun j _ => clauseSeqProb_nonneg hp0 hp1 (Ω j)

lemma multiAxisProb_sum_one (r T0 : ℕ) {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) :
    ∑ Ω : Fin r → Fin T0 → Bool, multiAxisProb r T0 p Ω = 1 := by
  unfold multiAxisProb
  rw [← Fintype.prod_sum]
  refine Finset.prod_eq_one fun j _ => ?_
  exact (closed_loop_clause_anchor_confirmation_contraction.1 p T0 hp0 hp1).1

/-- Marginalizing any single-coordinate observable `f (Ω j)` over the product space `Fin r → Fin T0 → Bool`
    collapses exactly to the 1-axis expectation `∑ ω, clauseSeqProb p ω * f ω`. -/
lemma multiAxis_marginal_expectation {r T0 : ℕ} {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1)
    (j : Fin r) (f : (Fin T0 → Bool) → ℝ) :
    ∑ Ω : Fin r → Fin T0 → Bool, multiAxisProb r T0 p Ω * f (Ω j) =
      ∑ ω : Fin T0 → Bool, clauseSeqProb p ω * f ω := by
  set g : Fin r → (Fin T0 → Bool) → ℝ :=
    fun k ω => if k = j then clauseSeqProb p ω * f ω else clauseSeqProb p ω
  have hterm : ∀ Ω : Fin r → Fin T0 → Bool,
      multiAxisProb r T0 p Ω * f (Ω j) = ∏ k : Fin r, g k (Ω k) := by
    intro Ω
    unfold multiAxisProb
    rw [← Finset.mul_prod_erase Finset.univ (fun k => clauseSeqProb p (Ω k)) (Finset.mem_univ j),
      ← Finset.mul_prod_erase Finset.univ (fun k => g k (Ω k)) (Finset.mem_univ j)]
    have hgj : g j (Ω j) = clauseSeqProb p (Ω j) * f (Ω j) := by simp [g]
    rw [hgj]
    have hrest :
        ∏ k ∈ Finset.univ.erase j, g k (Ω k) =
        ∏ k ∈ Finset.univ.erase j, clauseSeqProb p (Ω k) := by
      refine Finset.prod_congr rfl fun k hk => ?_
      have hne : k ≠ j := Finset.ne_of_mem_erase hk
      simp [g, hne]
    rw [hrest]
    ring
  simp_rw [hterm]
  rw [← Fintype.prod_sum g,
    ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ j)]
  have hsum_j : ∑ ω : Fin T0 → Bool, g j ω = ∑ ω : Fin T0 → Bool, clauseSeqProb p ω * f ω := by
    refine Finset.sum_congr rfl fun ω _ => by simp [g]
  rw [hsum_j]
  have hones : ∏ k ∈ Finset.univ.erase j, ∑ ω : Fin T0 → Bool, g k ω = 1 := by
    refine Finset.prod_eq_one fun k hk => ?_
    have hne : k ≠ j := Finset.ne_of_mem_erase hk
    have hgk : ∑ ω : Fin T0 → Bool, g k ω = ∑ ω : Fin T0 → Bool, clauseSeqProb p ω :=
      Finset.sum_congr rfl fun ω _ => by simp [g, hne]
    rw [hgk]
    exact (closed_loop_clause_anchor_confirmation_contraction.1 p T0 hp0 hp1).1
  rw [hones, mul_one]

lemma norm_hypercubeTarget {r : ℕ} (hr : 1 ≤ r) : ‖hypercubeTarget r‖ = 1 := by
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hr)
  have hsq : ‖hypercubeTarget r‖ ^ 2 = 1 ^ 2 := by
    rw [EuclideanSpace.norm_sq_eq]
    unfold hypercubeTarget
    simp only [Real.norm_eq_abs, sq_abs, div_pow, one_pow,
      Real.sq_sqrt hr_pos.le, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hr_pos.ne']
  nlinarith [norm_nonneg (hypercubeTarget r)]

lemma norm_hypercubeDecoded {r T0 : ℕ} (hr : 1 ≤ r) (p : ℝ) (Ω : Fin r → Fin T0 → Bool) :
    ‖hypercubeDecoded r T0 p Ω‖ = 1 := by
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hr)
  have hsq : ‖hypercubeDecoded r T0 p Ω‖ ^ 2 = 1 ^ 2 := by
    rw [EuclideanSpace.norm_sq_eq]
    unfold hypercubeDecoded
    simp only [Real.norm_eq_abs, sq_abs, div_pow, Real.sq_sqrt hr_pos.le]
    have h1 : ∀ j : Fin r, (if 0 < clauseSeqLLR p (Ω j) then (1 : ℝ) else -1) ^ 2 = 1 := by
      intro j; split_ifs <;> norm_num
    simp_rw [h1]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hr_pos.ne']
  nlinarith [norm_nonneg (hypercubeDecoded r T0 p Ω)]

lemma hypercubeDecoded_sub_target_norm_sq {r T0 : ℕ} (hr : 1 ≤ r) (p : ℝ)
    (Ω : Fin r → Fin T0 → Bool) :
    ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2 =
      ∑ j : Fin r, if clauseSeqLLR p (Ω j) ≤ 0 then (4 : ℝ) / (r : ℝ) else 0 := by
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hr)
  rw [EuclideanSpace.norm_sq_eq]
  refine Finset.sum_congr rfl fun j _ => ?_
  unfold hypercubeDecoded hypercubeTarget
  change ‖(if 0 < clauseSeqLLR p (Ω j) then (1 : ℝ) else -1) / Real.sqrt (r : ℝ) -
      1 / Real.sqrt (r : ℝ)‖ ^ 2 =
    if clauseSeqLLR p (Ω j) ≤ 0 then 4 / (r : ℝ) else 0
  by_cases hle : clauseSeqLLR p (Ω j) ≤ 0
  · have hnot : ¬ 0 < clauseSeqLLR p (Ω j) := not_lt.mpr hle
    simp only [hnot, hle, ↓reduceIte]
    have hrew : (-1 : ℝ) / Real.sqrt (r : ℝ) - 1 / Real.sqrt (r : ℝ) = -2 / Real.sqrt (r : ℝ) := by ring
    rw [hrew, Real.norm_eq_abs, sq_abs, div_pow, Real.sq_sqrt hr_pos.le]
    norm_num
  · have hpos : 0 < clauseSeqLLR p (Ω j) := lt_of_not_ge hle
    simp only [hpos, hle, ↓reduceIte, sub_self, norm_zero, ne_eq, OfNat.ofNat_ne_zero,
      not_false_eq_true, zero_pow]

lemma multiAxis_expected_sq_err_exact {r T0 : ℕ} (hr : 1 ≤ r) {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) :
    ∑ Ω : Fin r → Fin T0 → Bool,
        multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2 =
      4 * axisMisclassProb p T0 := by
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hr)
  simp_rw [hypercubeDecoded_sub_target_norm_sq hr p, Finset.mul_sum]
  rw [Finset.sum_comm]
  have hcoord : ∀ j : Fin r,
      ∑ Ω : Fin r → Fin T0 → Bool,
          multiAxisProb r T0 p Ω * (if clauseSeqLLR p (Ω j) ≤ 0 then (4 : ℝ) / (r : ℝ) else 0) =
        (4 / (r : ℝ)) * axisMisclassProb p T0 := by
    intro j
    rw [multiAxis_marginal_expectation hp0 hp1 j
      (fun ω => if clauseSeqLLR p ω ≤ 0 then (4 : ℝ) / (r : ℝ) else 0)]
    unfold axisMisclassProb
    rw [Finset.sum_filter, Finset.mul_sum]
    refine Finset.sum_congr rfl fun ω _ => ?_
    split_ifs <;> ring
  simp_rw [hcoord]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp [hr_pos.ne']

lemma multiAxis_union_bound {r T0 : ℕ} {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) :
    multiAxisExactMisclassProb r T0 p ≤ (r : ℝ) * axisMisclassProb p T0 := by
  unfold multiAxisExactMisclassProb
  rw [Finset.sum_filter]
  have hpoint : ∀ Ω : Fin r → Fin T0 → Bool,
      (if ∃ j : Fin r, clauseSeqLLR p (Ω j) ≤ 0 then multiAxisProb r T0 p Ω else 0) ≤
      ∑ j : Fin r, multiAxisProb r T0 p Ω * (if clauseSeqLLR p (Ω j) ≤ 0 then (1 : ℝ) else 0) := by
    intro Ω
    have hprob_nn : 0 ≤ multiAxisProb r T0 p Ω := multiAxisProb_nonneg hp0.le hp1.le Ω
    by_cases hex : ∃ j : Fin r, clauseSeqLLR p (Ω j) ≤ 0
    · rcases hex with ⟨j0, hj0⟩
      simp only [show ∃ j : Fin r, clauseSeqLLR p (Ω j) ≤ 0 from ⟨j0, hj0⟩, ↓reduceIte]
      have hterm : multiAxisProb r T0 p Ω =
          multiAxisProb r T0 p Ω * (if clauseSeqLLR p (Ω j0) ≤ 0 then (1 : ℝ) else 0) := by
        simp [hj0]
      conv_lhs => rw [hterm]
      exact Finset.single_le_sum (f := fun j =>
          multiAxisProb r T0 p Ω * (if clauseSeqLLR p (Ω j) ≤ 0 then (1 : ℝ) else 0))
        (fun j _ => mul_nonneg hprob_nn (by split_ifs <;> norm_num)) (Finset.mem_univ j0)
    · simp only [hex, ↓reduceIte]
      exact Finset.sum_nonneg fun j _ => mul_nonneg hprob_nn (by split_ifs <;> norm_num)
  calc ∑ Ω : Fin r → Fin T0 → Bool,
          (if ∃ j : Fin r, clauseSeqLLR p (Ω j) ≤ 0 then multiAxisProb r T0 p Ω else 0)
      ≤ ∑ Ω : Fin r → Fin T0 → Bool,
          ∑ j : Fin r, multiAxisProb r T0 p Ω * (if clauseSeqLLR p (Ω j) ≤ 0 then (1 : ℝ) else 0) :=
        Finset.sum_le_sum fun Ω _ => hpoint Ω
    _ = ∑ j : Fin r, ∑ Ω : Fin r → Fin T0 → Bool,
          multiAxisProb r T0 p Ω * (if clauseSeqLLR p (Ω j) ≤ 0 then (1 : ℝ) else 0) :=
        Finset.sum_comm
    _ = ∑ _j : Fin r, axisMisclassProb p T0 := by
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [multiAxis_marginal_expectation hp0 hp1 j
          (fun ω => if clauseSeqLLR p ω ≤ 0 then (1 : ℝ) else 0)]
        unfold axisMisclassProb
        rw [Finset.sum_filter]
        refine Finset.sum_congr rfl fun ω _ => ?_
        split_ifs <;> ring
    _ = (r : ℝ) * axisMisclassProb p T0 := by
        simp [Finset.sum_const, nsmul_eq_mul]

lemma noisyProbeExpectedSqErr_eq {D : ℕ} {z z_star g : EuclideanSpace ℝ (Fin D)}
    (hg : ‖g‖ = 1) (p η : ℝ) :
    noisyProbeExpectedSqErr z z_star g p η =
      ‖z - z_star‖ ^ 2 - 2 * η * (2 * p - 1) * inner ℝ g (z_star - z) + η ^ 2 := by
  unfold noisyProbeExpectedSqErr
  have hnorm_g : ‖η • g‖ ^ 2 = η ^ 2 := by
    rw [norm_smul, hg, mul_one, Real.norm_eq_abs, sq_abs]
  have hcross : inner ℝ (z - z_star) (η • g) = -(η * inner ℝ g (z_star - z)) := by
    rw [real_inner_smul_right, real_inner_comm g (z - z_star), ← neg_sub z_star z, inner_neg_right]
    ring
  have hplus : ‖(z + η • g) - z_star‖ ^ 2 =
      ‖z - z_star‖ ^ 2 - 2 * η * inner ℝ g (z_star - z) + η ^ 2 := by
    have hrew : (z + η • g) - z_star = (z - z_star) + η • g := by abel
    rw [hrew, norm_add_sq_real, hcross, hnorm_g]
    ring
  have hminus : ‖(z - η • g) - z_star‖ ^ 2 =
      ‖z - z_star‖ ^ 2 + 2 * η * inner ℝ g (z_star - z) + η ^ 2 := by
    have hrew : (z - η • g) - z_star = (z - z_star) - η • g := by abel
    rw [hrew, norm_sub_sq_real, hcross, hnorm_g]
    ring
  rw [hplus, hminus]
  ring

lemma phaseLoopTraj_orth {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (α : ℝ) (z_star z0 : EuclideanSpace ℝ (Fin D)) (n : ℕ) :
    phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q z0) n =
      matActW30 Q (phaseLoopTraj α z_star z0 n) := by
  induction n with
  | zero =>
      simp [phaseLoopTraj]
  | succ n ih =>
      unfold phaseLoopTraj at ih ⊢
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih]
      unfold phaseLoopStep
      rw [← matActW30_smul, sphereExpMapW30_orth hQ]

/-- **EDGE 26B (`two_timescale_phase_diffusion_convergence_and_readout_equivariance`)**:
    Bridges `LoheContinuousDepthLimit` on `S^{D-1}` to exact geodesic phase-space looping, proves
    exact Euclidean single-step noisy nudge optimality vs. `p = 1/2` degradation, proves exact
    product-space `S^{r-1}` multi-axis expected error and genuine union-bound recovery via `Edge 25d`,
    and proves exact `O(D)` equivariance of swappable fiber-gauge readout adapters. -/
theorem two_timescale_phase_diffusion_convergence_and_readout_equivariance :
    -- Part 1: Ambient Euler escape & `normalizedResidualUpdate` retraction defect on `S^{D-1}`
    --         vs. native exact `‖phaseLoopTraj‖ = 1` + `LoheContinuousDepthLimit` O(1/N) bound
    ((∀ {D : ℕ} (z z_star : EuclideanSpace ℝ (Fin D)) (F : EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D))
        (h α : ℝ),
      ‖z‖ = 1 → inner ℝ (F z) z = 0 → 0 < h →
      ‖z + h • F z‖ = Real.sqrt (1 + h ^ 2 * ‖F z‖ ^ 2) ∧
      (F z ≠ 0 → 1 < ‖z + h • F z‖) ∧
      ‖normalizedResidualUpdate h F z - (z + h • F z)‖ ≤ (1 / 2 : ℝ) * h ^ 2 * ‖F z‖ ^ 2 ∧
      (∀ n : ℕ, ‖phaseLoopTraj α z_star z n‖ = 1)) ∧
     (∀ (err : ℕ → ℕ → ℝ) (L τ : ℝ),
      0 ≤ L → 0 ≤ τ →
      (∀ N n, 0 ≤ err N n) →
      (∀ N, err N 0 = 0) →
      (∀ N, 1 ≤ N → ∀ n, err N (n + 1) ≤
        (1 + (1 / (N : ℝ)) * L) * err N n + τ * (1 / (N : ℝ)) ^ 2) →
      (∀ N, 1 ≤ N → err N N ≤ (τ * Real.exp L) / (N : ℝ)) ∧
      Tendsto (fun N => err N N) atTop (nhds 0))) ∧
    -- Part 2a: Exact Euclidean single-step noisy probe identity, global optimality & p = 1/2 boundary
    (∀ {D : ℕ} (z z_star g : EuclideanSpace ℝ (Fin D)) (p η : ℝ),
      ‖g‖ = 1 →
      noisyProbeExpectedSqErr z z_star g p η =
        ‖z - z_star‖ ^ 2 - 2 * η * (2 * p - 1) * inner ℝ g (z_star - z) + η ^ 2 ∧
      noisyProbeExpectedSqErr z z_star g p ((2 * p - 1) * inner ℝ g (z_star - z)) =
        ‖z - z_star‖ ^ 2 - ((2 * p - 1) * inner ℝ g (z_star - z)) ^ 2 ∧
      noisyProbeExpectedSqErr z z_star g p ((2 * p - 1) * inner ℝ g (z_star - z)) ≤
        noisyProbeExpectedSqErr z z_star g p η ∧
      (1 / 2 < p → p ≤ 1 → 0 < inner ℝ g (z_star - z) →
        0 < η → η < 2 * (2 * p - 1) * inner ℝ g (z_star - z) →
        noisyProbeExpectedSqErr z z_star g p η < ‖z - z_star‖ ^ 2) ∧
      (0 < η → noisyProbeExpectedSqErr z z_star g (1 / 2) η = ‖z - z_star‖ ^ 2 + η ^ 2 ∧
        ‖z - z_star‖ ^ 2 < noisyProbeExpectedSqErr z z_star g (1 / 2) η)) ∧
    -- Part 2b: Genuine `S^{r-1}` product-space expected error & real union bound via `Edge 25d`
    (∀ (r : ℕ) (p : ℝ), 1 ≤ r → 1 / 2 < p → p < 1 →
      ‖hypercubeTarget r‖ = 1 ∧
      (∀ T0 (Ω : Fin r → Fin T0 → Bool), ‖hypercubeDecoded r T0 p Ω‖ = 1) ∧
      (∀ T0 : ℕ,
        ∑ Ω : Fin r → Fin T0 → Bool, multiAxisProb r T0 p Ω = 1 ∧
        ∑ Ω : Fin r → Fin T0 → Bool,
          multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2 =
            4 * axisMisclassProb p T0 ∧
        ∑ Ω : Fin r → Fin T0 → Bool,
          multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2 ≤
            4 * bhattacharyyaFactor p ^ T0 ∧
        multiAxisExactMisclassProb r T0 p ≤ (r : ℝ) * axisMisclassProb p T0 ∧
        multiAxisExactMisclassProb r T0 p ≤ (r : ℝ) * bhattacharyyaFactor p ^ T0) ∧
      Tendsto (fun T0 => ∑ Ω : Fin r → Fin T0 → Bool,
        multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2) atTop (nhds 0) ∧
      Tendsto (fun T0 => multiAxisExactMisclassProb r T0 p) atTop (nhds 0) ∧
      (∀ (δ : ℝ) (T0 : ℕ), 0 < δ →
        Real.log ((r : ℝ) / δ) / Real.log (1 / bhattacharyyaFactor p) ≤ (T0 : ℝ) →
        multiAxisExactMisclassProb r T0 p ≤ δ)) ∧
    -- Part 3: Swappable `O(D)`-equivariant `ReadoutAdapter` invariance (fixed `(π, p_tok)`)
    (∀ {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}, Qᵀ * Q = 1 →
      ∀ (α : ℝ) (z_star z0 u : EuclideanSpace ℝ (Fin D)) (n : ℕ),
      phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q z0) n =
        matActW30 Q (phaseLoopTraj α z_star z0 n) ∧
      inner ℝ (matActW30 Q u) (phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q z0) n) =
        inner ℝ u (phaseLoopTraj α z_star z0 n) ∧
      ∀ {V R : ℕ} (π : Fin V → Fin R) (p_tok : Fin V → ℝ)
        (U_tok : Fin V → EuclideanSpace ℝ (Fin D)) (β : ℝ) (v : Fin V),
        fiberGaugeDist π p_tok
          (fun v' => inner ℝ (matActW30 Q (U_tok v'))
            (phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q z0) n)) β v =
        fiberGaugeDist π p_tok
          (fun v' => inner ℝ (U_tok v') (phaseLoopTraj α z_star z0 n)) β v) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part 1: Direct bridge to `LoheContinuousDepthLimit` on `S^{D-1}`
    refine ⟨?_, ?_⟩
    · intro D z z_star F h α hz hFz hh
      have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
      have hsq : ‖z + h • F z‖ ^ 2 = 1 + h ^ 2 * ‖F z‖ ^ 2 := by
        rw [norm_add_sq_real, hz, one_pow, real_inner_smul_right, real_inner_comm (F z) z, hFz,
          mul_zero, mul_zero, add_zero, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
      have hnorm_eq : ‖z + h • F z‖ = Real.sqrt (1 + h ^ 2 * ‖F z‖ ^ 2) := by
        rw [← hsq, Real.sqrt_sq (norm_nonneg _)]
      have hescape : F z ≠ 0 → 1 < ‖z + h • F z‖ := by
        intro hne
        have hpos : 0 < h ^ 2 * ‖F z‖ ^ 2 := mul_pos (pow_pos hh 2) (pow_pos (norm_pos_iff.mpr hne) 2)
        calc (1 : ℝ) = Real.sqrt 1 := Real.sqrt_one.symm
          _ < Real.sqrt (1 + h ^ 2 * ‖F z‖ ^ 2) := Real.sqrt_lt_sqrt (by norm_num) (by linarith)
          _ = ‖z + h • F z‖ := hnorm_eq.symm
      have hdef := normalizedResidualUpdate_geometricDefect_le h F z hzz hFz
      have hnat : ∀ n, ‖phaseLoopTraj α z_star z n‖ = 1 := fun n => norm_phaseLoopTraj α z_star hz n
      exact ⟨hnorm_eq, hescape, hdef, hnat⟩
    · intro err L τ hL hτ hnn h0 hstep
      exact ⟨fun N hN => endpointError_le_inv_depth (err N) L τ N (h0 N) (hstep N hN) hN hL hτ,
        residualDepth_terminalError_tendsto_zero err L τ hnn h0 hstep hL hτ⟩
  · -- Part 2a: Euclidean single-step noisy probe + global optimality + p = 1/2 degradation
    intro D z z_star g p η hg
    have hid := noisyProbeExpectedSqErr_eq (z := z) (z_star := z_star) hg p η
    have hid_opt := noisyProbeExpectedSqErr_eq (z := z) (z_star := z_star) hg p
      ((2 * p - 1) * inner ℝ g (z_star - z))
    have hopt_val :
        noisyProbeExpectedSqErr z z_star g p ((2 * p - 1) * inner ℝ g (z_star - z)) =
        ‖z - z_star‖ ^ 2 - ((2 * p - 1) * inner ℝ g (z_star - z)) ^ 2 := by
      rw [hid_opt]; ring
    have hopt_le :
        noisyProbeExpectedSqErr z z_star g p ((2 * p - 1) * inner ℝ g (z_star - z)) ≤
        noisyProbeExpectedSqErr z z_star g p η := by
      rw [hopt_val, hid]
      nlinarith [sq_nonneg (η - (2 * p - 1) * inner ℝ g (z_star - z))]
    refine ⟨hid, hopt_val, hopt_le, ?_, ?_⟩
    · intro _ _ _ hη_pos hη_lt
      rw [hid]
      have hmul : 0 < η * (2 * (2 * p - 1) * inner ℝ g (z_star - z) - η) :=
        mul_pos hη_pos (by linarith)
      nlinarith
    · intro hη_pos
      have hid_half := noisyProbeExpectedSqErr_eq (z := z) (z_star := z_star) hg (1 / 2) η
      have hsq_pos : 0 < η ^ 2 := pow_pos hη_pos 2
      have hsimp : noisyProbeExpectedSqErr z z_star g (1 / 2) η = ‖z - z_star‖ ^ 2 + η ^ 2 := by
        rw [hid_half]; ring
      exact ⟨hsimp, by linarith⟩
  · -- Part 2b: Full product-space `S^{r-1}` recovery & genuine union bound via `Edge 25d`
    intro r p hr hp_gt hp_lt
    have hp0 : 0 < p := by linarith
    have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hr)
    have hr_ne : (r : ℝ) ≠ 0 := hr_pos.ne'
    have h25d := closed_loop_clause_anchor_confirmation_contraction.2.1 p hp_gt hp_lt
    have hbh_pos : 0 < bhattacharyyaFactor p := h25d.2.1
    have hbh_lt : bhattacharyyaFactor p < 1 := h25d.2.2.1
    have haxis_le : ∀ T0, axisMisclassProb p T0 ≤ bhattacharyyaFactor p ^ T0 :=
      fun T0 => (h25d.2.2.2.1 T0).2
    have hT0_props : ∀ T0 : ℕ,
        ∑ Ω : Fin r → Fin T0 → Bool, multiAxisProb r T0 p Ω = 1 ∧
        ∑ Ω : Fin r → Fin T0 → Bool,
          multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2 =
            4 * axisMisclassProb p T0 ∧
        ∑ Ω : Fin r → Fin T0 → Bool,
          multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2 ≤
            4 * bhattacharyyaFactor p ^ T0 ∧
        multiAxisExactMisclassProb r T0 p ≤ (r : ℝ) * axisMisclassProb p T0 ∧
        multiAxisExactMisclassProb r T0 p ≤ (r : ℝ) * bhattacharyyaFactor p ^ T0 := by
      intro T0
      have hsum1 := multiAxisProb_sum_one r T0 hp0 hp_lt
      have hexact := multiAxis_expected_sq_err_exact (T0 := T0) hr hp0 hp_lt
      have hun := multiAxis_union_bound (r := r) (T0 := T0) hp0 hp_lt
      exact ⟨hsum1, hexact,
        by rw [hexact]; exact mul_le_mul_of_nonneg_left (haxis_le T0) (by norm_num),
        hun, le_trans hun (mul_le_mul_of_nonneg_left (haxis_le T0) hr_pos.le)⟩
    have htend_sq : Tendsto (fun T0 => ∑ Ω : Fin r → Fin T0 → Bool,
        multiAxisProb r T0 p Ω * ‖hypercubeDecoded r T0 p Ω - hypercubeTarget r‖ ^ 2) atTop (nhds 0) := by
      refine squeeze_zero
        (fun T0 => Finset.sum_nonneg fun Ω _ =>
          mul_nonneg (multiAxisProb_nonneg hp0.le hp_lt.le Ω) (sq_nonneg _))
        (fun T0 => (hT0_props T0).2.2.1) ?_
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hbh_pos.le hbh_lt).const_mul 4
    have htend_un : Tendsto (fun T0 => multiAxisExactMisclassProb r T0 p) atTop (nhds 0) := by
      refine squeeze_zero
        (fun T0 => Finset.sum_nonneg fun Ω _ => multiAxisProb_nonneg hp0.le hp_lt.le Ω)
        (fun T0 => (hT0_props T0).2.2.2.2) ?_
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hbh_pos.le hbh_lt).const_mul (r : ℝ)
    have hbudget : ∀ (δ : ℝ) (T0 : ℕ), 0 < δ →
        Real.log ((r : ℝ) / δ) / Real.log (1 / bhattacharyyaFactor p) ≤ (T0 : ℝ) →
        multiAxisExactMisclassProb r T0 p ≤ δ := by
      intro δ T0 hδ hT0
      have hinv_gt : 1 < 1 / bhattacharyyaFactor p := (one_lt_div hbh_pos).mpr hbh_lt
      have hlog_inv_pos : 0 < Real.log (1 / bhattacharyyaFactor p) := Real.log_pos hinv_gt
      have hlog_inv_eq : Real.log (1 / bhattacharyyaFactor p) = -Real.log (bhattacharyyaFactor p) := by
        rw [one_div, Real.log_inv]
      have hmul : Real.log ((r : ℝ) / δ) ≤ (T0 : ℝ) * Real.log (1 / bhattacharyyaFactor p) :=
        (div_le_iff₀ hlog_inv_pos).mp hT0
      have hneg_le : (T0 : ℝ) * Real.log (bhattacharyyaFactor p) ≤ Real.log (δ / (r : ℝ)) := by
        have h1 : Real.log ((r : ℝ) / δ) = -Real.log (δ / (r : ℝ)) := by
          rw [← Real.log_inv, inv_div]
        rw [h1, hlog_inv_eq] at hmul
        linarith
      have hexp_le : bhattacharyyaFactor p ^ T0 ≤ δ / (r : ℝ) := by
        have hpow : bhattacharyyaFactor p ^ T0 =
            Real.exp ((T0 : ℝ) * Real.log (bhattacharyyaFactor p)) := by
          rw [← Real.rpow_natCast, Real.rpow_def_of_pos hbh_pos, mul_comm]
        rw [hpow, ← Real.exp_log (div_pos hδ hr_pos)]
        exact Real.exp_le_exp.mpr hneg_le
      calc multiAxisExactMisclassProb r T0 p
          ≤ (r : ℝ) * bhattacharyyaFactor p ^ T0 := (hT0_props T0).2.2.2.2
        _ ≤ (r : ℝ) * (δ / (r : ℝ)) := mul_le_mul_of_nonneg_left hexp_le hr_pos.le
        _ = δ := by field_simp [hr_ne]
    exact ⟨norm_hypercubeTarget hr, fun T0 Ω => norm_hypercubeDecoded hr p Ω,
      hT0_props, htend_sq, htend_un, hbudget⟩
  · -- Part 3: Swappable `O(D)`-equivariant `ReadoutAdapter` invariance
    intro D Q hQ α z_star z0 u n
    have htraj := phaseLoopTraj_orth hQ α z_star z0 n
    have hscore :
        inner ℝ (matActW30 Q u) (phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q z0) n) =
        inner ℝ u (phaseLoopTraj α z_star z0 n) := by
      rw [htraj, inner_matActW30_orth hQ]
    refine ⟨htraj, hscore, ?_⟩
    intro V R π p_tok U_tok β v
    have hE_eq :
        (fun v' => inner ℝ (matActW30 Q (U_tok v'))
          (phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q z0) n)) =
        (fun v' => inner ℝ (U_tok v') (phaseLoopTraj α z_star z0 n)) := by
      funext v'
      rw [htraj, inner_matActW30_orth hQ]
    rw [hE_eq]

/-! ## Section 3: Bessel Structural Lemmas & Integrated Living `CLR` Latch (`Edge 26c`) -/

/-- Exact positivity `I₂(K) > 0` for `K > 0` via double-folding `[0, π] → [0, π/2] → [0, π/4]`. -/
lemma In2_pos_of_pos (K : ℝ) (hK : 0 < K) : 0 < In 2 K := by
  unfold In
  push_cast
  apply mul_pos (by positivity)
  have hf_cont : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos (2 * θ) := by fun_prop
  have hfold1 :
      (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) =
      ∫ u in (0 : ℝ)..(Real.pi / 2),
        (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u) := by
    have hsplit :
        (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) =
        (∫ θ in (0 : ℝ)..(Real.pi / 2), Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) +
        ∫ θ in (Real.pi / 2)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos (2 * θ) :=
      (intervalIntegral.integral_add_adjacent_intervals
        (hf_cont.intervalIntegrable _ _) (hf_cont.intervalIntegrable _ _)).symm
    have hupper :
        (∫ θ in (Real.pi / 2)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) =
        ∫ u in (0 : ℝ)..(Real.pi / 2), Real.exp (-(K * Real.cos u)) * Real.cos (2 * u) := by
      have h := intervalIntegral.integral_comp_sub_left (a := (0 : ℝ)) (b := Real.pi / 2)
        (fun θ => Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) Real.pi
      rw [show Real.pi - Real.pi / 2 = Real.pi / 2 by ring, sub_zero] at h
      rw [← h]
      refine intervalIntegral.integral_congr fun u _ => ?_
      have hc1 : Real.cos (Real.pi - u) = -Real.cos u := Real.cos_pi_sub u
      have hc2 : Real.cos (2 * (Real.pi - u)) = Real.cos (2 * u) := by
        rw [show 2 * (Real.pi - u) = -(2 * u) + 2 * Real.pi by ring,
          Real.cos_add_two_pi, Real.cos_neg]
      rw [hc1, hc2, show K * -Real.cos u = -(K * Real.cos u) by ring]
    have hg1 : Continuous fun u => Real.exp (-(K * Real.cos u)) * Real.cos (2 * u) := by fun_prop
    rw [hsplit, hupper, ← intervalIntegral.integral_add (hf_cont.intervalIntegrable _ _)
      (hg1.intervalIntegrable _ _)]
    exact intervalIntegral.integral_congr fun u _ => by ring
  rw [hfold1]
  have hmid_cont : Continuous fun u =>
      (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u) := by fun_prop
  have hfold2 :
      (∫ u in (0 : ℝ)..(Real.pi / 2),
        (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u)) =
      ∫ v in (0 : ℝ)..(Real.pi / 4),
        ((Real.exp (K * Real.cos v) + Real.exp (-(K * Real.cos v))) -
         (Real.exp (K * Real.sin v) + Real.exp (-(K * Real.sin v)))) * Real.cos (2 * v) := by
    have hsplit2 :
        (∫ u in (0 : ℝ)..(Real.pi / 2),
          (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u)) =
        (∫ u in (0 : ℝ)..(Real.pi / 4),
          (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u)) +
        ∫ u in (Real.pi / 4)..(Real.pi / 2),
          (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u) :=
      (intervalIntegral.integral_add_adjacent_intervals
        (hmid_cont.intervalIntegrable _ _) (hmid_cont.intervalIntegrable _ _)).symm
    have hupper2 :
        (∫ u in (Real.pi / 4)..(Real.pi / 2),
          (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u)) =
        ∫ v in (0 : ℝ)..(Real.pi / 4),
          -((Real.exp (K * Real.sin v) + Real.exp (-(K * Real.sin v))) * Real.cos (2 * v)) := by
      have h := intervalIntegral.integral_comp_sub_left (a := (0 : ℝ)) (b := Real.pi / 4)
        (fun u => (Real.exp (K * Real.cos u) + Real.exp (-(K * Real.cos u))) * Real.cos (2 * u))
        (Real.pi / 2)
      rw [show Real.pi / 2 - Real.pi / 4 = Real.pi / 4 by ring, sub_zero] at h
      rw [← h]
      refine intervalIntegral.integral_congr fun v _ => ?_
      have hc1 : Real.cos (Real.pi / 2 - v) = Real.sin v := Real.cos_pi_div_two_sub v
      have hc2 : Real.cos (2 * (Real.pi / 2 - v)) = -Real.cos (2 * v) := by
        rw [show 2 * (Real.pi / 2 - v) = Real.pi - 2 * v by ring, Real.cos_pi_sub]
      rw [hc1, hc2]
      ring
    have hg2 : Continuous fun v =>
        -((Real.exp (K * Real.sin v) + Real.exp (-(K * Real.sin v))) * Real.cos (2 * v)) := by
      fun_prop
    rw [hsplit2, hupper2, ← intervalIntegral.integral_add (hmid_cont.intervalIntegrable _ _)
      (hg2.intervalIntegrable _ _)]
    exact intervalIntegral.integral_congr fun v _ => by ring
  rw [hfold2]
  have hfin_cont : Continuous fun v =>
      ((Real.exp (K * Real.cos v) + Real.exp (-(K * Real.cos v))) -
       (Real.exp (K * Real.sin v) + Real.exp (-(K * Real.sin v)))) * Real.cos (2 * v) := by
    fun_prop
  refine intervalIntegral.intervalIntegral_pos_of_pos_on (hfin_cont.intervalIntegrable _ _)
    (fun v hv => ?_) (by positivity)
  have h2v_lt : 2 * v < Real.pi / 2 := by linarith [hv.2]
  have hcos2v : 0 < Real.cos (2 * v) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos, hv.1], h2v_lt⟩
  have hsinv_pos : 0 < Real.sin v :=
    Real.sin_pos_of_pos_of_lt_pi hv.1 (by linarith [Real.pi_pos, hv.2])
  have hcosv_pos : 0 < Real.cos v :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos, hv.1], by linarith [Real.pi_pos, hv.2]⟩
  have hcos_gt_sin : Real.sin v < Real.cos v := by
    have hdiff : Real.cos (2 * v) = (Real.cos v - Real.sin v) * (Real.cos v + Real.sin v) := by
      rw [Real.cos_two_mul']
      ring
    nlinarith
  set x := K * Real.cos v
  set y := K * Real.sin v
  have hy_pos : 0 < y := mul_pos hK hsinv_pos
  have hx_gt_y : y < x := mul_lt_mul_of_pos_left hcos_gt_sin hK
  have hcosh_diff :
      (Real.exp x + Real.exp (-x)) - (Real.exp y + Real.exp (-y)) =
      (Real.exp x - Real.exp y) * (1 - Real.exp (-(x + y))) := by
    have he1 : Real.exp x * Real.exp (-(x + y)) = Real.exp (-y) := by
      rw [← Real.exp_add]; congr 1; ring
    have he2 : Real.exp y * Real.exp (-(x + y)) = Real.exp (-x) := by
      rw [← Real.exp_add]; congr 1; ring
    linear_combination he1 - he2
  have hcosh_pos : 0 < (Real.exp x + Real.exp (-x)) - (Real.exp y + Real.exp (-y)) := by
    rw [hcosh_diff]
    have h1 : 0 < Real.exp x - Real.exp y := sub_pos.mpr (Real.exp_lt_exp.mpr hx_gt_y)
    have h2 : 0 < 1 - Real.exp (-(x + y)) := by
      have : Real.exp (-(x + y)) < Real.exp 0 := Real.exp_lt_exp.mpr (by linarith)
      simpa using sub_pos.mpr this
    exact mul_pos h1 h2
  exact mul_pos hcosh_pos hcos2v

/-- Strict upper bound `R₀(K) < K / 2` for all `K > 0` (from `In_recurrence 0` and `In 2 K > 0`). -/
lemma R0_lt_half_K (K : ℝ) (hK : 0 < K) : R0 K < K / 2 := by
  have hrec := In_recurrence 0 K
  simp only [Nat.cast_zero, zero_add] at hrec
  rw [In_zero, In_one, one_mul] at hrec
  have hI0 : 0 < I0 K := I0_pos K
  have hI2 : 0 < In 2 K := In2_pos_of_pos K hK
  have hI1_lt : I1 K < (K / 2) * I0 K := by nlinarith
  unfold R0
  exact (div_lt_iff₀ hI0).mpr hI1_lt

/-- Exact derivative of `K ↦ R₀(K) / K` is strictly negative for all `K > 0` via `scha_sharp`. -/
lemma R0_div_K_strictAntiOn_pos : StrictAntiOn (fun K => R0 K / K) (Set.Ioi (0 : ℝ)) := by
  have hderiv : ∀ K ∈ Set.Ioi (0 : ℝ),
      HasDerivAt (fun x => R0 x / x) ((K * (1 - R0 K ^ 2) - 2 * R0 K) / K ^ 2) K := by
    intro K hK
    have hKne : K ≠ 0 := hK.ne'
    have h := (hasDerivAt_R0 K hKne).div (hasDerivAt_id K) hKne
    have heq :
        ((1 - R0 K ^ 2 - R0 K / K) * K - R0 K * 1) / K ^ 2 =
        (K * (1 - R0 K ^ 2) - 2 * R0 K) / K ^ 2 := by
      field_simp [hKne]
      ring
    rw [← heq]
    exact h
  refine strictAntiOn_of_deriv_neg (convex_Ioi 0) ?_ ?_
  · intro K hK
    exact (hderiv K hK).continuousAt.continuousWithinAt
  · intro K hK
    have hKpos : 0 < K := by simpa [interior_Ioi] using hK
    rw [(hderiv K hKpos).deriv]
    exact div_neg_of_neg_of_pos (sub_neg.mpr (scha_sharp K hKpos)) (pow_pos hKpos 2)

/-- Exact critical alignment threshold `c_crit(r, K) = 2K / (r R₀(K))` at coupling `K > 0`. -/
def cCritAt (r K : ℝ) : ℝ :=
  (2 * K) / (r * R0 K)

lemma cCritAt_gt_four_div_r {r K : ℝ} (hr : 0 < r) (hK : 0 < K) :
    4 / r < cCritAt r K := by
  have hR0_pos : 0 < R0 K := bessel_R0_pos_of_pos hK
  have hR0_lt : R0 K < K / 2 := R0_lt_half_K K hK
  unfold cCritAt
  rw [div_lt_div_iff₀ hr (mul_pos hr hR0_pos)]
  nlinarith

lemma cCritAt_strictMonoOn_pos {r : ℝ} (hr : 0 < r) :
    StrictMonoOn (cCritAt r) (Set.Ioi (0 : ℝ)) := by
  intro K1 hK1 K2 hK2 hlt
  have h1 : 0 < K1 := hK1
  have h2 : 0 < K2 := hK2
  have hanti : R0 K2 / K2 < R0 K1 / K1 := R0_div_K_strictAntiOn_pos h1 h2 hlt
  have hR1 : 0 < R0 K1 := bessel_R0_pos_of_pos h1
  have hR2 : 0 < R0 K2 := bessel_R0_pos_of_pos h2
  have hcross : R0 K2 * K1 < R0 K1 * K2 := by
    have h := (div_lt_div_iff₀ h2 h1).mp hanti
    linarith
  unfold cCritAt
  rw [div_lt_div_iff₀ (mul_pos hr hR1) (mul_pos hr hR2)]
  nlinarith

/-- One step of the integrated canonical `CLR` crystallization latch (lower-clamped at `K_floor > 0`). -/
def clrStepClamped (K_floor η r c K : ℝ) : ℝ :=
  max K_floor (K + clrDrift η r c K)

/-- `t`-step non-autonomous integrated canonical `CLR` trajectory driven by alignment stream `cSeq`. -/
def clrTrajClamped (K_floor η r : ℝ) (cSeq : ℕ → ℝ) (K0 : ℝ) : ℕ → ℝ
  | 0 => K0
  | t + 1 => clrStepClamped K_floor η r (cSeq t) (clrTrajClamped K_floor η r cSeq K0 t)

/-- Fail-closed live steering gain `κ_eff(K) = max 0 (K - K_floor)` (vanishes identically when pruned). -/
def clrLiveGain (K_floor K : ℝ) : ℝ :=
  max 0 (K - K_floor)

/-- Explicit commit-and-advance state machine `(clauseIdx, K)`: crossing `K_lock ≤ K'` increments
    the committed clause index and resets coupling to `K₀`. -/
def clrAdvanceStep (K_floor K0 K_lock η r c : ℝ) (st : ℕ × ℝ) : ℕ × ℝ :=
  let K' := clrStepClamped K_floor η r c st.2
  if K_lock ≤ K' then (st.1 + 1, K0) else (st.1, K')

/-- `t`-step trajectory of the commit-and-advance `CLR` latch starting at `(0, K₀)`. -/
def clrAdvanceTraj (K_floor K0 K_lock η r : ℝ) (cSeq : ℕ → ℝ) : ℕ → ℕ × ℝ
  | 0 => (0, K0)
  | t + 1 => clrAdvanceStep K_floor K0 K_lock η r (cSeq t)
      (clrAdvanceTraj K_floor K0 K_lock η r cSeq t)

lemma clrTrajClamped_ge_floor {K_floor η r : ℝ} (cSeq : ℕ → ℝ) {K0 : ℝ} (h0 : K_floor ≤ K0) :
    ∀ t : ℕ, K_floor ≤ clrTrajClamped K_floor η r cSeq K0 t := by
  intro t
  cases t with
  | zero => exact h0
  | succ t => exact le_max_left _ _

/-- Pointwise fail-closed identity of `Edge 23` `fiberGaugeDist` at zero gain `β = 0`. -/
lemma fiberGaugeDist_beta_zero {V R : ℕ} (π : Fin V → Fin R) {p : Fin V → ℝ}
    (hp : IsPosSimplex p) (E : Fin V → ℝ) (v : Fin V) :
    fiberGaugeDist π p E 0 v = p v := by
  have hmass_pos : 0 < fiberMass π p (π v) := by
    unfold fiberMass
    exact Finset.sum_pos (fun u _ => hp.1 u) ⟨v, by simp [fiberSet]⟩
  unfold fiberGaugeDist fiberCondProb fiberZ
  simp only [↓reduceIte, zero_mul, Real.exp_zero, mul_one]
  change fiberMass π p (π v) * (p v / fiberMass π p (π v)) = p v
  exact mul_div_cancel₀ _ hmass_pos.ne'

/-- Helper: subcritical integrated `CLR` contraction & zero-false-commit lemma. -/
lemma clrTrajClamped_subcritical_props
    (K_floor K0 K_lock η r c_low : ℝ) (cSeq : ℕ → ℝ)
    (hr : 0 < r) (hη_pos : 0 < η) (hη_lt : η < r / 2)
    (hKf : 0 < K_floor) (hK0_ge : K_floor ≤ K0) (hK0_lt : K0 < K_lock)
    (hclow : c_low < 4 / r) (hcSeq : ∀ t, cSeq t ≤ c_low) :
    let γ := 1 - η * (2 / r - max c_low 0 / 2)
    0 < γ ∧ γ < 1 ∧
    (∀ t : ℕ, clrTrajClamped K_floor η r cSeq K0 t ≤ max K_floor (γ ^ t * K0)) ∧
    (∀ t : ℕ, clrTrajClamped K_floor η r cSeq K0 t < K_lock) ∧
    (∃ T_prune : ℕ, ∀ t ≥ T_prune, clrTrajClamped K_floor η r cSeq K0 t = K_floor) := by
  dsimp only
  set c_pos := max c_low 0
  have hcpos_nonneg : 0 ≤ c_pos := le_max_right _ _
  have hcpos_lt : c_pos < 4 / r := max_lt hclow (by positivity)
  set rate := 2 / r - c_pos / 2
  have hrate_pos : 0 < rate := by
    unfold rate
    have hdiv : (4 / r) / 2 = 2 / r := by ring
    linarith
  have hrate_le : rate ≤ 2 / r := by unfold rate; linarith
  set γ := 1 - η * rate
  have hγ_pos : 0 < γ := by
    have h1 : η * rate ≤ η * (2 / r) := mul_le_mul_of_nonneg_left hrate_le hη_pos.le
    have h2 : η * (2 / r) < 1 := by rw [mul_div_assoc', div_lt_one hr]; linarith
    linarith
  have hγ_lt : γ < 1 := by
    have : 0 < η * rate := mul_pos hη_pos hrate_pos
    linarith
  have hstep_le : ∀ t K, 0 < K → K + clrDrift η r (cSeq t) K ≤ γ * K := by
    intro t K hKpos
    have hR0_pos : 0 < R0 K := bessel_R0_pos_of_pos hKpos
    have hR0_lt : R0 K < K / 2 := R0_lt_half_K K hKpos
    have hc_le_cpos : cSeq t ≤ c_pos := le_trans (hcSeq t) (le_max_left _ _)
    have hcR0 : cSeq t * R0 K ≤ c_pos * (K / 2) := by
      calc cSeq t * R0 K ≤ c_pos * R0 K := mul_le_mul_of_nonneg_right hc_le_cpos hR0_pos.le
        _ ≤ c_pos * (K / 2) := mul_le_mul_of_nonneg_left hR0_lt.le hcpos_nonneg
    unfold clrDrift
    have hdrift : η * (cSeq t * R0 K - 2 * K / r) ≤ η * (c_pos * (K / 2) - 2 * K / r) :=
      mul_le_mul_of_nonneg_left (by linarith) hη_pos.le
    have halg : K + η * (c_pos * (K / 2) - 2 * K / r) = γ * K := by
      unfold γ rate; ring
    linarith
  have hbound : ∀ t, clrTrajClamped K_floor η r cSeq K0 t ≤ max K_floor (γ ^ t * K0) := by
    intro t
    induction t with
    | zero => simp [clrTrajClamped, hK0_ge]
    | succ t ih =>
        unfold clrTrajClamped clrStepClamped
        refine max_le (le_max_left _ _) ?_
        set Kt := clrTrajClamped K_floor η r cSeq K0 t
        have hKt_pos : 0 < Kt := lt_of_lt_of_le hKf (clrTrajClamped_ge_floor cSeq hK0_ge t)
        have h1 : Kt + clrDrift η r (cSeq t) Kt ≤ γ * Kt := hstep_le t Kt hKt_pos
        have h2 : γ * Kt ≤ γ * max K_floor (γ ^ t * K0) := mul_le_mul_of_nonneg_left ih hγ_pos.le
        have h3 : γ * max K_floor (γ ^ t * K0) = max (γ * K_floor) (γ ^ (t + 1) * K0) := by
          rw [mul_max_of_nonneg _ _ hγ_pos.le, pow_succ', mul_assoc]
        have h4 : γ * K_floor ≤ K_floor := by nlinarith
        have h5 : max (γ * K_floor) (γ ^ (t + 1) * K0) ≤ max K_floor (γ ^ (t + 1) * K0) :=
          max_le_max_right _ h4
        linarith
  have hno_false : ∀ t, clrTrajClamped K_floor η r cSeq K0 t < K_lock := by
    intro t
    have h1 := hbound t
    have hpow_le : γ ^ t ≤ 1 := pow_le_one₀ hγ_pos.le hγ_lt.le
    have h2 : γ ^ t * K0 ≤ K0 := by nlinarith
    have h3 : max K_floor (γ ^ t * K0) < K_lock :=
      max_lt (lt_of_le_of_lt hK0_ge hK0_lt) (lt_of_le_of_lt h2 hK0_lt)
    exact lt_of_le_of_lt h1 h3
  have hprune : ∃ T_prune : ℕ, ∀ t ≥ T_prune, clrTrajClamped K_floor η r cSeq K0 t = K_floor := by
    have htend : Tendsto (fun t => γ ^ t * K0) atTop (nhds 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hγ_pos.le hγ_lt).mul_const K0
    have hev := (tendsto_order.mp htend).2 K_floor hKf
    rcases Filter.eventually_atTop.mp hev with ⟨T_prune, hT⟩
    refine ⟨T_prune, fun t ht => ?_⟩
    have hle : clrTrajClamped K_floor η r cSeq K0 t ≤ K_floor := by
      have h1 := hbound t
      have h2 : γ ^ t * K0 ≤ K_floor := (hT t ht).le
      simpa [max_eq_left h2] using h1
    exact le_antisymm hle (clrTrajClamped_ge_floor cSeq hK0_ge t)
  exact ⟨hγ_pos, hγ_lt, hbound, hno_false, hprune⟩

/-- Helper: supercritical integrated `CLR` ascent & explicit finite-tick crystallization lemma. -/
lemma clrTrajClamped_supercritical_props
    (K_floor K0 K_lock η r c_high : ℝ) (cSeq : ℕ → ℝ)
    (hr : 0 < r) (hη_pos : 0 < η) (hKf : 0 < K_floor) (hK0_ge : K_floor ≤ K0) (hK0_lt : K0 < K_lock)
    (hchigh : cCritAt r K_lock < c_high) (hcSeq : ∀ t, c_high ≤ cSeq t) :
    let δ_lock := η * K_floor * (2 / r) * (c_high / cCritAt r K_lock - 1)
    0 < δ_lock ∧
    (∀ t : ℕ, clrTrajClamped K_floor η r cSeq K0 t < K_lock →
      clrTrajClamped K_floor η r cSeq K0 t + δ_lock ≤
        clrTrajClamped K_floor η r cSeq K0 (t + 1)) ∧
    (∃ T : ℕ, T ≤ Nat.ceil ((K_lock - K0) / δ_lock) ∧
      K_lock ≤ clrTrajClamped K_floor η r cSeq K0 T) := by
  dsimp only
  have hKlock_pos : 0 < K_lock := lt_of_lt_of_le hKf (le_trans hK0_ge hK0_lt.le)
  have hcCrit_pos : 0 < cCritAt r K_lock :=
    lt_trans (by positivity) (cCritAt_gt_four_div_r hr hKlock_pos)
  have hratio_gt : 1 < c_high / cCritAt r K_lock := (one_lt_div hcCrit_pos).mpr hchigh
  set δ_lock := η * K_floor * (2 / r) * (c_high / cCritAt r K_lock - 1)
  have hδ_pos : 0 < δ_lock := by
    unfold δ_lock
    exact mul_pos (mul_pos (mul_pos hη_pos hKf) (by positivity)) (by linarith)
  have hstep_lift : ∀ t, clrTrajClamped K_floor η r cSeq K0 t < K_lock →
      clrTrajClamped K_floor η r cSeq K0 t + δ_lock ≤
        clrTrajClamped K_floor η r cSeq K0 (t + 1) := by
    intro t hlt
    set Kt := clrTrajClamped K_floor η r cSeq K0 t
    have hKt_ge : K_floor ≤ Kt := clrTrajClamped_ge_floor cSeq hK0_ge t
    have hKt_pos : 0 < Kt := lt_of_lt_of_le hKf hKt_ge
    have hR0_Kt : 0 < R0 Kt := bessel_R0_pos_of_pos hKt_pos
    have hR0_Kl : 0 < R0 K_lock := bessel_R0_pos_of_pos hKlock_pos
    have hanti : R0 K_lock / K_lock ≤ R0 Kt / Kt :=
      (R0_div_K_strictAntiOn_pos hKt_pos hKlock_pos hlt).le
    have hR0_ge : Kt * (R0 K_lock / K_lock) ≤ R0 Kt :=
      (mul_comm Kt _).trans_le ((le_div_iff₀ hKt_pos).mp hanti)
    have hR0_identity : R0 K_lock / K_lock = (2 / r) / cCritAt r K_lock := by
      unfold cCritAt
      field_simp [hr.ne', hKlock_pos.ne', hR0_Kl.ne']
    have hc_nonneg : 0 ≤ c_high := le_trans hcCrit_pos.le hchigh.le
    have hdrift_ge : δ_lock ≤ clrDrift η r (cSeq t) Kt := by
      unfold clrDrift
      have hcR : c_high * (Kt * (R0 K_lock / K_lock)) ≤ cSeq t * R0 Kt := by
        calc c_high * (Kt * (R0 K_lock / K_lock))
            ≤ c_high * R0 Kt := mul_le_mul_of_nonneg_left hR0_ge hc_nonneg
          _ ≤ cSeq t * R0 Kt := mul_le_mul_of_nonneg_right (hcSeq t) hR0_Kt.le
      have hstep1 : η * (c_high * (Kt * ((2 / r) / cCritAt r K_lock)) - 2 * Kt / r) ≤
          η * (cSeq t * R0 Kt - 2 * Kt / r) := by
        rw [← hR0_identity]
        exact mul_le_mul_of_nonneg_left (by linarith) hη_pos.le
      have hstep2 : η * (c_high * (Kt * ((2 / r) / cCritAt r K_lock)) - 2 * Kt / r) =
          η * Kt * (2 / r) * (c_high / cCritAt r K_lock - 1) := by
        field_simp [hr.ne', hcCrit_pos.ne']
      have hstep3 : δ_lock ≤ η * Kt * (2 / r) * (c_high / cCritAt r K_lock - 1) := by
        unfold δ_lock
        have hfac_pos : 0 ≤ η * (2 / r) * (c_high / cCritAt r K_lock - 1) :=
          mul_nonneg (mul_nonneg hη_pos.le (by positivity)) (by linarith)
        have : K_floor * (η * (2 / r) * (c_high / cCritAt r K_lock - 1)) ≤
            Kt * (η * (2 / r) * (c_high / cCritAt r K_lock - 1)) :=
          mul_le_mul_of_nonneg_right hKt_ge hfac_pos
        linarith
      linarith
    show Kt + δ_lock ≤ clrStepClamped K_floor η r (cSeq t) Kt
    unfold clrStepClamped
    exact le_trans (by linarith) (le_max_right _ _)
  set T_max := Nat.ceil ((K_lock - K0) / δ_lock)
  have hreach : ∃ T : ℕ, T ≤ T_max ∧ K_lock ≤ clrTrajClamped K_floor η r cSeq K0 T := by
    by_contra hnone
    push Not at hnone
    have hlin : ∀ t ≤ T_max, K0 + (t : ℝ) * δ_lock ≤ clrTrajClamped K_floor η r cSeq K0 t := by
      intro t
      induction t with
      | zero => intro _; simp [clrTrajClamped]
      | succ t ih =>
          intro ht
          have ht_lt : t ≤ T_max := Nat.le_of_succ_le ht
          have hlt_lock : clrTrajClamped K_floor η r cSeq K0 t < K_lock := hnone t ht_lt
          have h1 := ih ht_lt
          have h2 := hstep_lift t hlt_lock
          push_cast
          linarith
    have hTmax := hlin T_max le_rfl
    have hceil : (K_lock - K0) / δ_lock ≤ (T_max : ℝ) := Nat.le_ceil _
    have hmul : K_lock - K0 ≤ (T_max : ℝ) * δ_lock := (div_le_iff₀ hδ_pos).mp hceil
    have hlt_end := hnone T_max le_rfl
    linarith
  exact ⟨hδ_pos, hstep_lift, hreach⟩

/-- **EDGE 26C (`clr_crystallization_latch_false_commit_suppression_and_advance`)**:
    Integrated non-autonomous canonical `CLR` crystallization & advance latch (`root := .rooted`):
    (1) Under any subcritical stream `c_t ≤ c_low < 4/r`, `clrTrajClamped` stays `< K_lock`,
    `clrAdvanceTraj` commits `0` clauses forever, `Edge 23` `fiberSkeletonKL = 0` at every tick,
    and in finite ticks `K_t = K_floor`, `clrLiveGain = 0`, and `fiberGaugeDist` restores `p` pointwise;
    (2) Under any resonant stream `c_t ≥ c_high > cCritAt r K_lock`, `clrAdvanceTraj` commits and
    resets `(1, K₀)` within `T ≤ ⌈(K_lock - K₀)/δ_lock⌉` ticks while preserving `fiberSkeletonKL = 0`;
    (3) Directly composes `Edge 25a`'s `gatedBaselineTraj` vs. `ungatedEmaConst` through `snrCosAlign`
    into `clrTrajClamped`, separating finite-tick anchor-gated crystallization from finite-time
    ungated dwell collapse to `K_floor`. -/
theorem clr_crystallization_latch_false_commit_suppression_and_advance :
    -- Part 1: Integrated subcritical zero-false-commit, zero-advance, & fail-closed Edge 23 gate
    (∀ (K_floor K0 K_lock η r c_low : ℝ) (cSeq : ℕ → ℝ),
      0 < r → 0 < η → η < r / 2 →
      0 < K_floor → K_floor ≤ K0 → K0 < K_lock →
      c_low < 4 / r → (∀ t, cSeq t ≤ c_low) →
      let γ := 1 - η * (2 / r - max c_low 0 / 2)
      0 < γ ∧ γ < 1 ∧
      (∀ t : ℕ, clrTrajClamped K_floor η r cSeq K0 t ≤ max K_floor (γ ^ t * K0)) ∧
      (∀ t : ℕ, clrTrajClamped K_floor η r cSeq K0 t < K_lock) ∧
      (∀ t : ℕ, (clrAdvanceTraj K_floor K0 K_lock η r cSeq t).1 = 0 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq t).2 = clrTrajClamped K_floor η r cSeq K0 t) ∧
      (∀ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ), IsPosSimplex p → ∀ t : ℕ,
        fiberSkeletonKL π (fiberGaugeDist π p E (clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t))) p = 0) ∧
      (∃ T_prune : ℕ, ∀ t ≥ T_prune,
        clrTrajClamped K_floor η r cSeq K0 t = K_floor ∧
        clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t) = 0 ∧
        ∀ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ), IsPosSimplex p → ∀ v : Fin V,
          fiberGaugeDist π p E (clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t)) v = p v)) ∧
    -- Part 2: Integrated supercritical ascent, finite-tick commit-and-advance & Edge 23 conservation
    (∀ (K_floor K0 K_lock η r c_high : ℝ) (cSeq : ℕ → ℝ),
      0 < r → 0 < η → 0 < K_floor → K_floor ≤ K0 → K0 < K_lock →
      cCritAt r K_lock < c_high → (∀ t, c_high ≤ cSeq t) →
      let δ_lock := η * K_floor * (2 / r) * (c_high / cCritAt r K_lock - 1)
      0 < δ_lock ∧
      (∀ t : ℕ, clrTrajClamped K_floor η r cSeq K0 t < K_lock →
        clrTrajClamped K_floor η r cSeq K0 t + δ_lock ≤
          clrTrajClamped K_floor η r cSeq K0 (t + 1)) ∧
      (∀ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ), IsPosSimplex p → ∀ t : ℕ,
        fiberSkeletonKL π (fiberGaugeDist π p E (clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t))) p = 0) ∧
      (∃ T : ℕ, 1 ≤ T ∧ T ≤ Nat.ceil ((K_lock - K0) / δ_lock) ∧
        K_lock ≤ clrTrajClamped K_floor η r cSeq K0 T ∧
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq T).1 = 1 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq T).2 = K0)) ∧
    -- Part 3: Genuine `Edge 25a` dwell-preservation vs. ungated-EMA pruning inside `clrTrajClamped`
    (∀ (K_floor K0 K_lock η r lam μ s σ : ℝ) (a : ℕ → ℝ),
      0 < r → 0 < η → η < r / 2 →
      0 < K_floor → K_floor ≤ K0 → K0 < K_lock →
      0 < lam → lam < 1 → 0 < s → 0 < σ →
      cCritAt r K_lock < snrCosAlign s σ →
      let c_gated : ℕ → ℝ := fun t =>
        snrCosAlign ((μ + s) - gatedBaselineTraj lam μ (fun _ => false) (fun _ => μ + s) a t) σ
      let c_ungated : ℕ → ℝ := fun t =>
        snrCosAlign ((μ + s) - ungatedEmaConst lam μ (μ + s) t) σ
      (∃ T_lock : ℕ, K_lock ≤ clrTrajClamped K_floor η r c_gated K0 T_lock) ∧
      (∃ T0 : ℕ, (∀ t ≥ T0, c_ungated t < 2 / r) ∧
        ∀ K_post : ℝ, K_floor ≤ K_post → K_post < K_lock →
          (∀ t : ℕ, clrTrajClamped K_floor η r (fun k => c_ungated (T0 + k)) K_post t < K_lock) ∧
          ∃ T_prune : ℕ, ∀ t ≥ T_prune,
            clrTrajClamped K_floor η r (fun k => c_ungated (T0 + k)) K_post t = K_floor ∧
            clrLiveGain K_floor (clrTrajClamped K_floor η r (fun k => c_ungated (T0 + k)) K_post t) = 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · -- Part 1
    intro K_floor K0 K_lock η r c_low cSeq hr hη_pos hη_lt hKf hK0_ge hK0_lt hclow hcSeq
    have hsub := clrTrajClamped_subcritical_props K_floor K0 K_lock η r c_low cSeq
      hr hη_pos hη_lt hKf hK0_ge hK0_lt hclow hcSeq
    have hadv : ∀ t : ℕ,
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq t).1 = 0 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq t).2 = clrTrajClamped K_floor η r cSeq K0 t := by
      intro t
      induction t with
      | zero => simp [clrAdvanceTraj, clrTrajClamped]
      | succ t ih =>
          unfold clrAdvanceTraj clrAdvanceStep
          rw [ih.2, ih.1]
          have hlt_next : clrStepClamped K_floor η r (cSeq t) (clrTrajClamped K_floor η r cSeq K0 t) < K_lock :=
            hsub.2.2.2.1 (t + 1)
          have hnot : ¬ K_lock ≤ clrStepClamped K_floor η r (cSeq t) (clrTrajClamped K_floor η r cSeq K0 t) :=
            not_le.mpr hlt_next
          simp [hnot, clrTrajClamped]
    have hskel : ∀ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ), IsPosSimplex p → ∀ t : ℕ,
        fiberSkeletonKL π (fiberGaugeDist π p E (clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t))) p = 0 := by
      intro V R π p E hp t
      exact (pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax π hp hp E _).2.2.2.2.2.2.1
    rcases hsub.2.2.2.2 with ⟨T_prune, hT⟩
    have hprune_full : ∃ T_prune : ℕ, ∀ t ≥ T_prune,
        clrTrajClamped K_floor η r cSeq K0 t = K_floor ∧
        clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t) = 0 ∧
        ∀ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ), IsPosSimplex p → ∀ v : Fin V,
          fiberGaugeDist π p E (clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t)) v = p v := by
      refine ⟨T_prune, fun t ht => ?_⟩
      have hKt : clrTrajClamped K_floor η r cSeq K0 t = K_floor := hT t ht
      have hgain : clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t) = 0 := by
        rw [hKt]; unfold clrLiveGain; simp
      refine ⟨hKt, hgain, fun π p E hp v => ?_⟩
      rw [hgain]
      exact fiberGaugeDist_beta_zero π hp E v
    exact ⟨hsub.1, hsub.2.1, hsub.2.2.1, hsub.2.2.2.1, hadv, hskel, hprune_full⟩
  · -- Part 2
    intro K_floor K0 K_lock η r c_high cSeq hr hη_pos hKf hK0_ge hK0_lt hchigh hcSeq
    have hsup := clrTrajClamped_supercritical_props K_floor K0 K_lock η r c_high cSeq
      hr hη_pos hKf hK0_ge hK0_lt hchigh hcSeq
    have hskel : ∀ {V R : ℕ} (π : Fin V → Fin R) (p E : Fin V → ℝ), IsPosSimplex p → ∀ t : ℕ,
        fiberSkeletonKL π (fiberGaugeDist π p E (clrLiveGain K_floor (clrTrajClamped K_floor η r cSeq K0 t))) p = 0 := by
      intro V R π p E hp t
      exact (pythagorean_multi_fiber_kl_chain_rule_and_zero_skeleton_tax π hp hp E _).2.2.2.2.2.2.1
    -- Construct the FIRST crossing time `T_first := Nat.find hex` so `clrAdvanceTraj` hits `(1, K0)`!
    have hex : ∃ t : ℕ, K_lock ≤ clrTrajClamped K_floor η r cSeq K0 t := by
      rcases hsup.2.2 with ⟨T, _, hTK⟩
      exact ⟨T, hTK⟩
    letI : DecidablePred (fun t => K_lock ≤ clrTrajClamped K_floor η r cSeq K0 t) :=
      Classical.decPred _
    set T_first := Nat.find hex
    have hT_cross : K_lock ≤ clrTrajClamped K_floor η r cSeq K0 T_first := Nat.find_spec hex
    have hT_le : T_first ≤ Nat.ceil ((K_lock - K0) / (η * K_floor * (2 / r) * (c_high / cCritAt r K_lock - 1))) := by
      rcases hsup.2.2 with ⟨T, hT_ceil, hTK⟩
      exact le_trans (Nat.find_min' hex hTK) hT_ceil
    have hT_ge1 : 1 ≤ T_first := by
      by_contra h0
      have hzero : T_first = 0 := by omega
      rw [hzero, clrTrajClamped] at hT_cross
      linarith
    have hbefore : ∀ t < T_first,
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq t).1 = 0 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq t).2 = clrTrajClamped K_floor η r cSeq K0 t := by
      intro t ht
      induction t with
      | zero => simp [clrAdvanceTraj, clrTrajClamped]
      | succ t ih =>
          have ih' := ih (Nat.lt_of_succ_lt ht)
          unfold clrAdvanceTraj clrAdvanceStep
          rw [ih'.2, ih'.1]
          have hlt_next : ¬ K_lock ≤ clrStepClamped K_floor η r (cSeq t)
              (clrTrajClamped K_floor η r cSeq K0 t) := Nat.find_min hex ht
          simp [hlt_next, clrTrajClamped]
    have hT_pred : T_first = (T_first - 1) + 1 := by omega
    have hprev := hbefore (T_first - 1) (by omega)
    have hcommit :
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq T_first).1 = 1 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r cSeq T_first).2 = K0 := by
      conv_lhs => rw [hT_pred]
      conv_rhs => skip
      have hst : clrAdvanceTraj K_floor K0 K_lock η r cSeq ((T_first - 1) + 1) = (1, K0) := by
        unfold clrAdvanceTraj clrAdvanceStep
        rw [hprev.2, hprev.1]
        have hcr : K_lock ≤ clrStepClamped K_floor η r (cSeq (T_first - 1))
            (clrTrajClamped K_floor η r cSeq K0 (T_first - 1)) := by
          rw [hT_pred] at hT_cross
          exact hT_cross
        simp only [hcr, ↓reduceIte, zero_add]
      have hst' : clrAdvanceTraj K_floor K0 K_lock η r cSeq T_first = (1, K0) := by
        rwa [← hT_pred] at hst
      rw [← hT_pred, hst']
      exact ⟨rfl, rfl⟩
    exact ⟨hsup.1, hsup.2.1, hskel, ⟨T_first, hT_ge1, hT_le, hT_cross, hcommit.1, hcommit.2⟩⟩
  · -- Part 3: Genuine `Edge 25a` gatedBaselineTraj vs. ungatedEmaConst composition into `clrTrajClamped`
    intro K_floor K0 K_lock η r lam μ s σ a hr hη_pos hη_lt hKf hK0_ge hK0_lt hlam0 hlam1 hs hσ hcs
    dsimp only
    -- (a) Gated trajectory holds `m_t = μ` identically (`Edge 25a` Part 2!) -> crystallizes in finite ticks
    have hc_gated_eq : ∀ t : ℕ,
        snrCosAlign ((μ + s) - gatedBaselineTraj lam μ (fun _ => false) (fun _ => μ + s) a t) σ =
        snrCosAlign s σ := by
      intro t
      have h25a_gate := anchor_gated_dual_timescale_sync_vs_dwell_erasure.2.1
        lam lam μ s (fun _ => false) (fun _ => μ + s) a t hlam0 hlam1 (fun _ _ => rfl) rfl
      rw [h25a_gate.1]
      congr 1; ring
    have hgated_cryst : ∃ T_lock : ℕ, K_lock ≤ clrTrajClamped K_floor η r
        (fun t => snrCosAlign ((μ + s) - gatedBaselineTraj lam μ (fun _ => false) (fun _ => μ + s) a t) σ)
        K0 T_lock := by
      have hsup := clrTrajClamped_supercritical_props K_floor K0 K_lock η r (snrCosAlign s σ)
        (fun t => snrCosAlign ((μ + s) - gatedBaselineTraj lam μ (fun _ => false) (fun _ => μ + s) a t) σ)
        hr hη_pos hKf hK0_ge hK0_lt hcs (fun t => (hc_gated_eq t).ge)
      rcases hsup.2.2 with ⟨T, _, hTK⟩
      exact ⟨T, hTK⟩
    -- (b) Ungated EMA decays residual `(1 - lam)^t s → 0` (`Edge 25a` Part 1!) -> drops below `2/r < 4/r` -> prunes!
    have h25a_ung := anchor_gated_dual_timescale_sync_vs_dwell_erasure.1 lam μ s hlam0 hlam1
    have hres_eq : ∀ t : ℕ, (μ + s) - ungatedEmaConst lam μ (μ + s) t = (1 - lam) ^ t * s :=
      fun t => (h25a_ung.1 t).2.1
    have hres_tend : Tendsto (fun t => (1 - lam) ^ t * s) atTop (nhds 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)).mul_const s
    have h2r_pos : 0 < 2 / r := by positivity
    have hthresh_pos : 0 < (2 / r) * σ := mul_pos h2r_pos hσ
    have hev := (tendsto_order.mp hres_tend).2 ((2 / r) * σ) hthresh_pos
    rcases Filter.eventually_atTop.mp hev with ⟨T0, hT0⟩
    have hung_below : ∀ t ≥ T0,
        snrCosAlign ((μ + s) - ungatedEmaConst lam μ (μ + s) t) σ < 2 / r := by
      intro t ht
      rw [hres_eq t]
      set z := (1 - lam) ^ t * s
      have hz_pos : 0 < z := mul_pos (pow_pos (by linarith) t) hs
      have hz_lt : z < (2 / r) * σ := hT0 t ht
      have hden_gt : σ < Real.sqrt (z ^ 2 + σ ^ 2) := by
        calc σ = Real.sqrt (σ ^ 2) := (Real.sqrt_sq hσ.le).symm
          _ < Real.sqrt (z ^ 2 + σ ^ 2) := Real.sqrt_lt_sqrt (sq_nonneg σ) (by nlinarith [pow_pos hz_pos 2])
      unfold snrCosAlign
      calc z / Real.sqrt (z ^ 2 + σ ^ 2)
          < z / σ := div_lt_div_of_pos_left hz_pos hσ hden_gt
        _ < ((2 / r) * σ) / σ := div_lt_div_of_pos_right hz_lt hσ
        _ = 2 / r := by field_simp [hσ.ne']
    have hung_prune : ∀ K_post : ℝ, K_floor ≤ K_post → K_post < K_lock →
        (∀ t : ℕ, clrTrajClamped K_floor η r
          (fun k => snrCosAlign ((μ + s) - ungatedEmaConst lam μ (μ + s) (T0 + k)) σ) K_post t < K_lock) ∧
        ∃ T_prune : ℕ, ∀ t ≥ T_prune,
          clrTrajClamped K_floor η r
            (fun k => snrCosAlign ((μ + s) - ungatedEmaConst lam μ (μ + s) (T0 + k)) σ) K_post t = K_floor ∧
          clrLiveGain K_floor (clrTrajClamped K_floor η r
            (fun k => snrCosAlign ((μ + s) - ungatedEmaConst lam μ (μ + s) (T0 + k)) σ) K_post t) = 0 := by
      intro K_post hKp_ge hKp_lt
      have h2r_lt_4r : 2 / r < 4 / r := div_lt_div_of_pos_right (by norm_num) hr
      have hsub := clrTrajClamped_subcritical_props K_floor K_post K_lock η r (2 / r)
        (fun k => snrCosAlign ((μ + s) - ungatedEmaConst lam μ (μ + s) (T0 + k)) σ)
        hr hη_pos hη_lt hKf hKp_ge hKp_lt h2r_lt_4r (fun k => (hung_below (T0 + k) (Nat.le_add_right T0 k)).le)
      refine ⟨hsub.2.2.2.1, ?_⟩
      rcases hsub.2.2.2.2 with ⟨Tp, hTp⟩
      refine ⟨Tp, fun t ht => ?_⟩
      have hKt := hTp t ht
      exact ⟨hKt, by rw [hKt]; unfold clrLiveGain; simp⟩
    exact ⟨hgated_cryst, ⟨T0, hung_below, hung_prune⟩⟩

/-! ## Section 4: Definitions & Theorem for `Edge 26d` (`FoldCoreArchive` Personal Adaptation) -/

/-- Exact continuous real upper-bound geodesic tick budget `log(φ / ε) / log(1 / ρ_step)`
    to contract angle `φ` down to tolerance `ε` at geometric rate `ρ_step ∈ (0, 1)`. -/
def geodesicTicksToTol (φ ρ_step ε : ℝ) : ℝ :=
  Real.log (φ / ε) / Real.log (1 / ρ_step)

/-- Exact continuous real confirmation tick budget `r · log(r / δ) / log(1 / B(p))` across `r`
    orthogonal axes at per-round accuracy `p`. -/
def confirmTicksReq (r : ℕ) (p δ : ℝ) : ℝ :=
  (r : ℝ) * (Real.log ((r : ℝ) / δ) / Real.log (1 / bhattacharyyaFactor p))

/-- Arbitrary-`D` SNR of an unadapted isotropic linear readout `w = s` under diagonal channel noise
    variances `σ_i²`. -/
def isoReadoutSNR_D {D : ℕ} (s σ : Fin D → ℝ) : ℝ :=
  (∑ i : Fin D, s i ^ 2) ^ 2 / (∑ i : Fin D, σ i ^ 2 * s i ^ 2)

/-- Arbitrary-`D` SNR of a personally noise-whitened Fisher/Mahalanobis readout `w_i = s_i / σ_i²`. -/
def whitenedReadoutSNR_D {D : ℕ} (s σ : Fin D → ℝ) : ℝ :=
  ∑ i : Fin D, s i ^ 2 / σ i ^ 2

/-- Strict monotonicity of the exact curved angle contraction map `φ ↦ φ - α sin φ` on `[0, π/2]`
    for `0 < α ≤ 1` (so a closer warm-start stays strictly closer at EVERY finite tick `n : ℕ`). -/
lemma geodesicAngleStep_strictMonoOn {α : ℝ} (hα_pos : 0 < α) (hα_le : α ≤ 1) :
    StrictMonoOn (fun φ => φ - α * Real.sin φ) (Set.Icc (0 : ℝ) (Real.pi / 2)) := by
  have hderiv : ∀ φ : ℝ, HasDerivAt (fun x => x - α * Real.sin x) (1 - α * Real.cos φ) φ := by
    intro φ
    exact (hasDerivAt_id φ).fun_sub ((Real.hasDerivAt_sin φ).const_mul α)
  refine strictMonoOn_of_deriv_pos (convex_Icc 0 (Real.pi / 2)) ?_ ?_
  · exact (continuous_id.sub (continuous_const.mul Real.continuous_sin)).continuousOn
  · intro φ hφ
    rw [interior_Icc] at hφ
    rw [(hderiv φ).deriv]
    have hcos_lt1 : Real.cos φ < 1 := by
      have h := Real.strictAntiOn_cos
        (⟨le_rfl, Real.pi_pos.le⟩ : (0 : ℝ) ∈ Set.Icc 0 Real.pi)
        (⟨hφ.1.le, by linarith [hφ.2, Real.pi_pos]⟩ : φ ∈ Set.Icc 0 Real.pi) hφ.1
      simpa [Real.cos_zero] using h
    nlinarith

/-- Exact Lagrange identity for arbitrary-`D` Cauchy–Schwarz gap between whitened and isotropic SNR. -/
lemma lagrange_cs_identity {D : ℕ} (a b : Fin D → ℝ) :
    2 * ((∑ i : Fin D, a i ^ 2) * (∑ j : Fin D, b j ^ 2) - (∑ i : Fin D, a i * b i) ^ 2) =
      ∑ i : Fin D, ∑ j : Fin D, (a i * b j - a j * b i) ^ 2 := by
  have hexp :
      ∑ i : Fin D, ∑ j : Fin D, (a i * b j - a j * b i) ^ 2 =
      ∑ i : Fin D, ∑ j : Fin D,
        (a i ^ 2 * b j ^ 2 + a j ^ 2 * b i ^ 2 - 2 * (a i * b i) * (a j * b j)) := by
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  rw [hexp]
  simp_rw [Finset.sum_sub_distrib, Finset.sum_add_distrib]
  have h1 : ∑ i : Fin D, ∑ j : Fin D, a i ^ 2 * b j ^ 2 =
      (∑ i : Fin D, a i ^ 2) * (∑ j : Fin D, b j ^ 2) := by
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => by rw [Finset.mul_sum]
  have h2 : ∑ i : Fin D, ∑ j : Fin D, a j ^ 2 * b i ^ 2 =
      (∑ i : Fin D, a i ^ 2) * (∑ j : Fin D, b j ^ 2) := by
    rw [Finset.sum_comm]
    have : ∀ j : Fin D, ∑ i : Fin D, a j ^ 2 * b i ^ 2 = a j ^ 2 * ∑ i : Fin D, b i ^ 2 :=
      fun j => by rw [Finset.mul_sum]
    simp_rw [this, ← Finset.sum_mul]
  have h3 : ∑ i : Fin D, ∑ j : Fin D, 2 * (a i * b i) * (a j * b j) =
      2 * (∑ i : Fin D, a i * b i) ^ 2 := by
    have : ∀ i : Fin D, ∑ j : Fin D, 2 * (a i * b i) * (a j * b j) =
        2 * (a i * b i) * ∑ j : Fin D, a j * b j := fun i => by rw [Finset.mul_sum]
    simp_rw [this, ← Finset.sum_mul, ← Finset.mul_sum]
    ring
  rw [h1, h2, h3]
  ring

/-- **EDGE 26D (`foldcore_personal_adaptation_vs_stateless_frozen_readout`)**:
    Proves the three quantitative advantages of Living Mind (`dK/dt ≠ 0` + `FoldCoreArchive`)
    over a stateless frozen readout (`dK/dt = 0`):
    (1) Personal basin warm-start composed directly with `phaseLoopTraj` stays strictly closer at
    every tick `n : ℕ`, achieves tolerance `ε` whenever `geodesicTicksToTol ≤ n`, and strictly
    reduces the continuous tick budget `geodesicTicksToTol` by `log(φ_frozen / φ_adapt) / log(1 / ρ_step)`;
    (2) Arbitrary-`D` personal anisotropic EEG noise whitening strictly lifts SNR whenever any two
    active channels have distinct noise variances `σ i ≠ σ j` (equality iff all active channels
    have identical variance), and any achieved reliability lift `1/2 < p_stateless < p_adapt < 1`
    strictly shrinks `bhattacharyyaFactor` and strictly cuts `confirmTicksReq`;
    (3) Pure-geometric `FoldCoreArchive` unit-sphere vaults satisfy exact `0.0`-distortion
    `Gate 18` `O(D)` cross-headset portability across norms, retrieval inner products, warm-start
    geodesic angles, `geodesicTicksToTol`, and full `phaseLoopTraj` trajectories. -/
theorem foldcore_personal_adaptation_vs_stateless_frozen_readout :
    -- Part 1: Personal FoldCore warm-start composed directly with `phaseLoopTraj`
    ((∀ {D : ℕ} (α ε : ℝ) (z_star z_adapt z_frozen : EuclideanSpace ℝ (Fin D)),
      0 < α → α ≤ 1 → ‖z_star‖ = 1 → ‖z_adapt‖ = 1 → ‖z_frozen‖ = 1 →
      0 ≤ inner ℝ z_adapt z_star → 0 ≤ inner ℝ z_frozen z_star →
      0 < ε → ε < phaseGeodesicAngle z_adapt z_star →
      phaseGeodesicAngle z_adapt z_star < phaseGeodesicAngle z_frozen z_star →
      (∀ n : ℕ, phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star <
        phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen n) z_star) ∧
      (∀ n : ℕ, geodesicTicksToTol (phaseGeodesicAngle z_adapt z_star) (1 - 2 * α / Real.pi) ε ≤ (n : ℝ) →
        phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star ≤ ε) ∧
      geodesicTicksToTol (phaseGeodesicAngle z_adapt z_star) (1 - 2 * α / Real.pi) ε <
        geodesicTicksToTol (phaseGeodesicAngle z_frozen z_star) (1 - 2 * α / Real.pi) ε ∧
      geodesicTicksToTol (phaseGeodesicAngle z_frozen z_star) (1 - 2 * α / Real.pi) ε -
        geodesicTicksToTol (phaseGeodesicAngle z_adapt z_star) (1 - 2 * α / Real.pi) ε =
        Real.log (phaseGeodesicAngle z_frozen z_star / phaseGeodesicAngle z_adapt z_star) /
          Real.log (1 / (1 - 2 * α / Real.pi)))) ∧
    -- Part 2a: Arbitrary-`D` personal anisotropic EEG noise whitening (strict iff active variances differ)
    (∀ {D : ℕ} (s σ : Fin D → ℝ),
      (∀ i, 0 < σ i) → (0 < ∑ i : Fin D, s i ^ 2) →
      isoReadoutSNR_D s σ ≤ whitenedReadoutSNR_D s σ ∧
      ((∃ i j : Fin D, s i ≠ 0 ∧ s j ≠ 0 ∧ σ i ≠ σ j) →
        isoReadoutSNR_D s σ < whitenedReadoutSNR_D s σ) ∧
      (isoReadoutSNR_D s σ = whitenedReadoutSNR_D s σ ↔
        ∀ i j : Fin D, s i ≠ 0 → s j ≠ 0 → σ i = σ j)) ∧
    -- Part 2b: Any achieved accuracy lift `1/2 < p_stateless < p_adapt < 1` strictly cuts tick budget
    (∀ (r : ℕ) (p_stateless p_adapt δ : ℝ),
      1 ≤ r → 1 / 2 < p_stateless → p_stateless < p_adapt → p_adapt < 1 → 0 < δ → δ < 1 →
      0 < bhattacharyyaFactor p_adapt ∧
      bhattacharyyaFactor p_adapt < bhattacharyyaFactor p_stateless ∧
      bhattacharyyaFactor p_stateless < 1 ∧
      confirmTicksReq r p_adapt δ < confirmTicksReq r p_stateless δ) ∧
    -- Part 3: Full `Gate 18` `O(D)` cross-headset vault portability (norms, sims, angles, ticks & trajectories)
    (∀ {D M : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}, Qᵀ * Q = 1 →
      ∀ (pages : Fin M → EuclideanSpace ℝ (Fin D)) (q z_star : EuclideanSpace ℝ (Fin D))
        (α ρ_step ε : ℝ),
      (∀ k, ‖pages k‖ = 1) →
      (∀ k, ‖matActW30 Q (pages k)‖ = 1) ∧
      (∀ k, inner ℝ (matActW30 Q q) (matActW30 Q (pages k)) = inner ℝ q (pages k)) ∧
      (∀ k, phaseGeodesicAngle (matActW30 Q (pages k)) (matActW30 Q z_star) =
        phaseGeodesicAngle (pages k) z_star) ∧
      (∀ k, geodesicTicksToTol (phaseGeodesicAngle (matActW30 Q (pages k)) (matActW30 Q z_star)) ρ_step ε =
        geodesicTicksToTol (phaseGeodesicAngle (pages k) z_star) ρ_step ε) ∧
      (∀ k (n : ℕ), phaseLoopTraj α (matActW30 Q z_star) (matActW30 Q (pages k)) n =
        matActW30 Q (phaseLoopTraj α z_star (pages k) n))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part 1: Personal FoldCore warm-start composed directly with `phaseLoopTraj`
    intro D α ε z_star z_adapt z_frozen hα_pos hα_le hzs hza hzf hha hhf hε hε_a ha_f
    have h26a_a := echo_chamber_instability_vs_draft_anchored_phase_damping.2.2 α z_star z_adapt
      (fun _ => 0) hα_pos hα_le hza hzs hha (fun _ => ⟨inner_zero_left _, inner_zero_left _⟩)
    have h26a_f := echo_chamber_instability_vs_draft_anchored_phase_damping.2.2 α z_star z_frozen
      (fun _ => 0) hα_pos hα_le hzf hzs hhf (fun _ => ⟨inner_zero_left _, inner_zero_left _⟩)
    have hrec_a : ∀ n, phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt (n + 1)) z_star =
        phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star -
          α * Real.sin (phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star) := by
      intro n
      have h := h26a_a.2.2.2.1 n
      rwa [h26a_a.1 (n + 1), h26a_a.1 n] at h
    have hrec_f : ∀ n, phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen (n + 1)) z_star =
        phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen n) z_star -
          α * Real.sin (phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen n) z_star) := by
      intro n
      have h := h26a_f.2.2.2.1 n
      rwa [h26a_f.1 (n + 1), h26a_f.1 n] at h
    have hbd_a : ∀ n, phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star ≤
        (1 - 2 * α / Real.pi) ^ n * phaseGeodesicAngle z_adapt z_star := by
      intro n
      have h := h26a_a.2.2.2.2.1 n
      rwa [h26a_a.1 n] at h
    have hrate_pos : 0 < 1 - 2 * α / Real.pi := by
      have hpi : (2 : ℝ) < Real.pi := by linarith [Real.pi_gt_three]
      have h2a : 2 * α / Real.pi ≤ 2 / Real.pi :=
        div_le_div_of_nonneg_right (by linarith) Real.pi_pos.le
      have h2pi : 2 / Real.pi < 1 := (div_lt_one Real.pi_pos).mpr hpi
      linarith
    have hrate_lt1 : 1 - 2 * α / Real.pi < 1 := by
      have : 0 < 2 * α / Real.pi := by positivity
      linarith
    have hpi2_a : ∀ n, phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star ∈
        Set.Icc (0 : ℝ) (Real.pi / 2) := by
      intro n
      refine ⟨Real.arccos_nonneg _, ?_⟩
      have hle0 := hbd_a n
      have hpow_le : (1 - 2 * α / Real.pi) ^ n ≤ 1 := pow_le_one₀ hrate_pos.le hrate_lt1.le
      have h0_le : phaseGeodesicAngle z_adapt z_star ≤ Real.pi / 2 :=
        Real.arccos_le_pi_div_two.mpr hha
      nlinarith [Real.arccos_nonneg (inner ℝ z_adapt z_star)]
    have hpi2_f : ∀ n, phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen n) z_star ∈
        Set.Icc (0 : ℝ) (Real.pi / 2) := by
      intro n
      refine ⟨Real.arccos_nonneg _, ?_⟩
      have hle0 : phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen n) z_star ≤
          (1 - 2 * α / Real.pi) ^ n * phaseGeodesicAngle z_frozen z_star := by
        have h := h26a_f.2.2.2.2.1 n
        rwa [h26a_f.1 n] at h
      have hpow_le : (1 - 2 * α / Real.pi) ^ n ≤ 1 := pow_le_one₀ hrate_pos.le hrate_lt1.le
      have h0_le : phaseGeodesicAngle z_frozen z_star ≤ Real.pi / 2 :=
        Real.arccos_le_pi_div_two.mpr hhf
      nlinarith [Real.arccos_nonneg (inner ℝ z_frozen z_star)]
    have hstrict_n : ∀ n, phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star <
        phaseGeodesicAngle (phaseLoopTraj α z_star z_frozen n) z_star := by
      intro n
      induction n with
      | zero => simpa [phaseLoopTraj] using ha_f
      | succ n ih =>
          rw [hrec_a n, hrec_f n]
          exact geodesicAngleStep_strictMonoOn hα_pos hα_le (hpi2_a n) (hpi2_f n) ih
    set ρ := 1 - 2 * α / Real.pi
    have hlog_den_pos : 0 < Real.log (1 / ρ) := Real.log_pos ((one_lt_div hrate_pos).mpr hrate_lt1)
    have hφa_pos : 0 < phaseGeodesicAngle z_adapt z_star := lt_trans hε hε_a
    have hφf_pos : 0 < phaseGeodesicAngle z_frozen z_star := lt_trans hφa_pos ha_f
    have hreach_eps : ∀ n : ℕ,
        geodesicTicksToTol (phaseGeodesicAngle z_adapt z_star) ρ ε ≤ (n : ℝ) →
        phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star ≤ ε := by
      intro n hn
      unfold geodesicTicksToTol at hn
      have hmul : Real.log (phaseGeodesicAngle z_adapt z_star / ε) ≤ (n : ℝ) * Real.log (1 / ρ) :=
        (div_le_iff₀ hlog_den_pos).mp hn
      have hlog_inv : Real.log (1 / ρ) = -Real.log ρ := by rw [one_div, Real.log_inv]
      have hneg : (n : ℝ) * Real.log ρ ≤ Real.log (ε / phaseGeodesicAngle z_adapt z_star) := by
        have h1 : Real.log (phaseGeodesicAngle z_adapt z_star / ε) =
            -Real.log (ε / phaseGeodesicAngle z_adapt z_star) := by
          rw [← Real.log_inv, inv_div]
        rw [h1, hlog_inv] at hmul
        linarith
      have hpow_le : ρ ^ n ≤ ε / phaseGeodesicAngle z_adapt z_star := by
        have hpow : ρ ^ n = Real.exp ((n : ℝ) * Real.log ρ) := by
          rw [← Real.rpow_natCast, Real.rpow_def_of_pos hrate_pos, mul_comm]
        rw [hpow, ← Real.exp_log (div_pos hε hφa_pos)]
        exact Real.exp_le_exp.mpr hneg
      calc phaseGeodesicAngle (phaseLoopTraj α z_star z_adapt n) z_star
          ≤ ρ ^ n * phaseGeodesicAngle z_adapt z_star := hbd_a n
        _ ≤ (ε / phaseGeodesicAngle z_adapt z_star) * phaseGeodesicAngle z_adapt z_star :=
            mul_le_mul_of_nonneg_right hpow_le hφa_pos.le
        _ = ε := by field_simp [hφa_pos.ne']
    have hsub :
        geodesicTicksToTol (phaseGeodesicAngle z_frozen z_star) ρ ε -
          geodesicTicksToTol (phaseGeodesicAngle z_adapt z_star) ρ ε =
        Real.log (phaseGeodesicAngle z_frozen z_star / phaseGeodesicAngle z_adapt z_star) /
          Real.log (1 / ρ) := by
      unfold geodesicTicksToTol
      rw [← sub_div, ← Real.log_div (div_pos hφf_pos hε).ne' (div_pos hφa_pos hε).ne']
      congr 2
      field_simp [hε.ne', hφa_pos.ne']
    have hsavings_pos :
        0 < Real.log (phaseGeodesicAngle z_frozen z_star / phaseGeodesicAngle z_adapt z_star) /
          Real.log (1 / ρ) :=
      div_pos (Real.log_pos ((one_lt_div hφa_pos).mpr ha_f)) hlog_den_pos
    exact ⟨hstrict_n, hreach_eps, by linarith, hsub⟩
  · -- Part 2a: Arbitrary-`D` personal anisotropic EEG noise whitening via exact Lagrange identity
    intro D s σ hσ hs_pos
    set a : Fin D → ℝ := fun i => s i / σ i
    set b : Fin D → ℝ := fun i => σ i * s i
    have hden_pos : 0 < ∑ i : Fin D, σ i ^ 2 * s i ^ 2 := by
      obtain ⟨i0, _, hi0⟩ := Finset.exists_ne_zero_of_sum_ne_zero hs_pos.ne'
      have hterm_pos : 0 < σ i0 ^ 2 * s i0 ^ 2 :=
        mul_pos (pow_pos (hσ i0) 2) (lt_of_le_of_ne (sq_nonneg _) (Ne.symm hi0))
      exact Finset.sum_pos' (fun i _ => mul_nonneg (sq_nonneg _) (sq_nonneg _))
        ⟨i0, Finset.mem_univ i0, hterm_pos⟩
    have ha_sq : ∑ i : Fin D, a i ^ 2 = whitenedReadoutSNR_D s σ := by
      unfold whitenedReadoutSNR_D a
      refine Finset.sum_congr rfl fun i _ => by rw [div_pow]
    have hb_sq : ∑ i : Fin D, b i ^ 2 = ∑ i : Fin D, σ i ^ 2 * s i ^ 2 := by
      unfold b
      refine Finset.sum_congr rfl fun i _ => by ring
    have hab : ∑ i : Fin D, a i * b i = ∑ i : Fin D, s i ^ 2 := by
      unfold a b
      refine Finset.sum_congr rfl fun i _ => by field_simp [(hσ i).ne']
    have hlag := lagrange_cs_identity a b
    rw [ha_sq, hb_sq, hab] at hlag
    have hcross_term : ∀ i j : Fin D,
        (a i * b j - a j * b i) ^ 2 = (s i * s j * (σ j / σ i - σ i / σ j)) ^ 2 := by
      intro i j
      unfold a b
      congr 1
      field_simp [(hσ i).ne', (hσ j).ne']
    have hdiff_nonneg : 0 ≤ whitenedReadoutSNR_D s σ * (∑ i : Fin D, σ i ^ 2 * s i ^ 2) -
        (∑ i : Fin D, s i ^ 2) ^ 2 := by
      have hsum_nn : 0 ≤ ∑ i : Fin D, ∑ j : Fin D, (a i * b j - a j * b i) ^ 2 :=
        Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
      linarith
    have hle : isoReadoutSNR_D s σ ≤ whitenedReadoutSNR_D s σ := by
      unfold isoReadoutSNR_D
      exact (div_le_iff₀ hden_pos).mpr (by linarith)
    have hstrict : (∃ i j : Fin D, s i ≠ 0 ∧ s j ≠ 0 ∧ σ i ≠ σ j) →
        isoReadoutSNR_D s σ < whitenedReadoutSNR_D s σ := by
      rintro ⟨i0, j0, hsi, hsj, hσne⟩
      have hterm_pos : 0 < (a i0 * b j0 - a j0 * b i0) ^ 2 := by
        rw [hcross_term i0 j0]
        refine sq_pos_of_ne_zero ?_
        have hdiff_ne : σ j0 / σ i0 - σ i0 / σ j0 ≠ 0 := by
          intro h0
          have heq : σ j0 / σ i0 = σ i0 / σ j0 := sub_eq_zero.mp h0
          have hsq : σ j0 ^ 2 = σ i0 ^ 2 := by
            have := (div_eq_div_iff (hσ i0).ne' (hσ j0).ne').mp heq
            linarith [sq (σ j0), sq (σ i0)]
          exact hσne (by nlinarith [hσ i0, hσ j0])
        exact mul_ne_zero (mul_ne_zero hsi hsj) hdiff_ne
      have hinner_pos : 0 < ∑ j : Fin D, (a i0 * b j - a j * b i0) ^ 2 :=
        Finset.sum_pos' (fun j _ => sq_nonneg _) ⟨j0, Finset.mem_univ j0, hterm_pos⟩
      have hdouble_pos : 0 < ∑ i : Fin D, ∑ j : Fin D, (a i * b j - a j * b i) ^ 2 :=
        Finset.sum_pos' (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _)
          ⟨i0, Finset.mem_univ i0, hinner_pos⟩
      unfold isoReadoutSNR_D
      exact (div_lt_iff₀ hden_pos).mpr (by linarith)
    have hiff : isoReadoutSNR_D s σ = whitenedReadoutSNR_D s σ ↔
        ∀ i j : Fin D, s i ≠ 0 → s j ≠ 0 → σ i = σ j := by
      constructor
      · intro heq i j hsi hsj
        by_contra hne
        exact (hstrict ⟨i, j, hsi, hsj, hne⟩).ne heq
      · intro hall
        have hsum_zero : ∑ i : Fin D, ∑ j : Fin D, (a i * b j - a j * b i) ^ 2 = 0 := by
          refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ => ?_
          rw [hcross_term i j]
          by_cases hsi : s i = 0
          · simp [hsi]
          · by_cases hsj : s j = 0
            · simp [hsj]
            · have hσeq : σ i = σ j := hall i j hsi hsj
              rw [hσeq, div_self (hσ j).ne', sub_self, mul_zero, zero_pow (by norm_num)]
        have hmul_eq : (∑ i : Fin D, s i ^ 2) ^ 2 =
            whitenedReadoutSNR_D s σ * (∑ i : Fin D, σ i ^ 2 * s i ^ 2) := by linarith
        unfold isoReadoutSNR_D
        exact (div_eq_iff hden_pos.ne').mpr hmul_eq
    exact ⟨hle, hstrict, hiff⟩
  · -- Part 2b: Strict Bhattacharyya contraction & tick-budget acceleration
    intro r p_s p_a δ hr hps_gt hps_lt hpa_lt hδ_pos hδ_lt
    have hpa_gt : 1 / 2 < p_a := lt_trans hps_gt hps_lt
    have hps_lt1 : p_s < 1 := lt_trans hps_lt hpa_lt
    have hBa_pos : 0 < bhattacharyyaFactor p_a :=
      (closed_loop_clause_anchor_confirmation_contraction.2.1 p_a hpa_gt hpa_lt).2.1
    have hBs_lt1 : bhattacharyyaFactor p_s < 1 :=
      (closed_loop_clause_anchor_confirmation_contraction.2.1 p_s hps_gt hps_lt1).2.2.1
    have hBs_pos : 0 < bhattacharyyaFactor p_s :=
      (closed_loop_clause_anchor_confirmation_contraction.2.1 p_s hps_gt hps_lt1).2.1
    have hprod_lt : p_a * (1 - p_a) < p_s * (1 - p_s) := by nlinarith
    have hBa_lt_Bs : bhattacharyyaFactor p_a < bhattacharyyaFactor p_s := by
      unfold bhattacharyyaFactor
      exact mul_lt_mul_of_pos_left (Real.sqrt_lt_sqrt (by nlinarith) hprod_lt) (by norm_num)
    have hinv_s_gt : 1 < 1 / bhattacharyyaFactor p_s := (one_lt_div hBs_pos).mpr hBs_lt1
    have hinv_lt : 1 / bhattacharyyaFactor p_s < 1 / bhattacharyyaFactor p_a :=
      one_div_lt_one_div_of_lt hBa_pos hBa_lt_Bs
    have hlog_s_pos : 0 < Real.log (1 / bhattacharyyaFactor p_s) := Real.log_pos hinv_s_gt
    have hlog_lt : Real.log (1 / bhattacharyyaFactor p_s) < Real.log (1 / bhattacharyyaFactor p_a) :=
      Real.log_lt_log (by positivity) hinv_lt
    have hr_ge1 : (1 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr
    have hr_pos : (0 : ℝ) < (r : ℝ) := by linarith
    have hlog_num_pos : 0 < Real.log ((r : ℝ) / δ) :=
      Real.log_pos ((one_lt_div hδ_pos).mpr (lt_of_lt_of_le hδ_lt hr_ge1))
    have hdiv_lt :
        Real.log ((r : ℝ) / δ) / Real.log (1 / bhattacharyyaFactor p_a) <
        Real.log ((r : ℝ) / δ) / Real.log (1 / bhattacharyyaFactor p_s) :=
      div_lt_div_of_pos_left hlog_num_pos hlog_s_pos hlog_lt
    have hticks_lt : confirmTicksReq r p_a δ < confirmTicksReq r p_s δ := by
      unfold confirmTicksReq
      exact mul_lt_mul_of_pos_left hdiv_lt hr_pos
    exact ⟨hBa_pos, hBa_lt_Bs, hBs_lt1, hticks_lt⟩
  · -- Part 3: Full `Gate 18` `O(D)` cross-headset vault portability
    intro D M Q hQ pages q z_star α ρ_step ε hpages
    have hang : ∀ k, phaseGeodesicAngle (matActW30 Q (pages k)) (matActW30 Q z_star) =
        phaseGeodesicAngle (pages k) z_star := by
      intro k
      unfold phaseGeodesicAngle
      rw [inner_matActW30_orth hQ]
    refine ⟨fun k => by rw [norm_matActW30_orth hQ, hpages k],
      fun k => inner_matActW30_orth hQ q (pages k),
      hang,
      fun k => by rw [hang k],
      fun k n => phaseLoopTraj_orth hQ α z_star (pages k) n⟩

end

/-! ## Registered `Foundation.Meta` Nodes (`rung := 0`, computable) -/

section RegisteredNodes

def node_echo_chamber_instability_vs_draft_anchored_phase_damping : NodeMeta :=
  { decl := ``echo_chamber_instability_vs_draft_anchored_phase_damping,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 26A (ECHO-CHAMBER INSTABILITY VS. FILTERED DRAFT-ANCHORED PHASE-SPACE DAMPING & ORTHOGONAL PRIVACY): unbuffered self-reading open-loop streaming diverges as (1+g)^t ‖x₀ - z_*‖ → +∞ for g > 0, whereas iterated projection of combined ambient neural signals annihilates orthogonal private commentary across all ticks in both Euclidean (draftGapFeedbackTraj) and curved Wave-30 spherical geodesic dynamics (phaseLoopFilteredTraj via MotherPrimitive.tangentProj_idem), obeying exact unit-sphere invariance, φ_{n+1} = φ_n - α sin φ_n, and geometric contraction (1 - 2α/π)^n φ₀ → 0",
    paper := "Zero-NN Closed-Loop Phase-Space Brain <-> Living-Mind Diffusion & FoldCore Adaptation Laws (Edge 26)" }

def node_two_timescale_phase_diffusion_convergence_and_readout_equivariance : NodeMeta :=
  { decl := ``two_timescale_phase_diffusion_convergence_and_readout_equivariance,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 26B (TWO-TIMESCALE PHASE-SPACE DIFFUSION CONVERGENCE & SWAPPABLE O(D) READOUT EQUIVARIANCE): bridges ambient Euler off-sphere escape and LoheContinuousDepthLimit quadratic retraction defect / O(1/N) bound to exact spherical phaseLoopTraj invariance, proves global step optimality of Euclidean noisy directional nudges vs. strict +η² degradation at p = 1/2, derives full S^{r-1} product-space expected squared error 4·B(p)^{T₀} and genuine union-bound recovery P(∃ j, LLR_j ≤ 0) ≤ r·B(p)^{T₀} via Edge 25d, and proves exact O(D) invariance of swappable fiber-gauge readout adapters",
    paper := "Zero-NN Closed-Loop Phase-Space Brain <-> Living-Mind Diffusion & FoldCore Adaptation Laws (Edge 26)" }

def node_clr_crystallization_latch_false_commit_suppression_and_advance : NodeMeta :=
  { decl := ``clr_crystallization_latch_false_commit_suppression_and_advance,
    rung := 0, kind := .proven, root := .rooted, imports := [],
    title := "EDGE 26C (INTEGRATED LIVING CLR CRYSTALLIZATION LATCH, COMMIT-AND-ADVANCE & EDGE 25A/23 COMPOSITION): proves I₂(K) > 0, R₀(K) < K/2, strict monotonicity of cCritAt r K via BesselDeriv + BesselTuran.scha_sharp, exact 0 false commits / 0 spurious advances + finite-time fail-closed prune latching restoring Edge 23 prior p pointwise under subcritical c_t ≤ c_low < 4/r, explicit finite-tick commit-and-advance reset (1, K₀) under resonant c_t ≥ c_high > cCritAt r K_lock, and genuine Edge 25a gatedBaselineTraj vs. ungatedEmaConst separation inside clrTrajClamped",
    paper := "Zero-NN Closed-Loop Phase-Space Brain <-> Living-Mind Diffusion & FoldCore Adaptation Laws (Edge 26)" }

def node_foldcore_personal_adaptation_vs_stateless_frozen_readout : NodeMeta :=
  { decl := ``foldcore_personal_adaptation_vs_stateless_frozen_readout,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 26D (FOLDCORE PERSONAL ADAPTATION VS. STATELESS FROZEN READOUT): composes personal FoldCore basin warm-start directly with curved phaseLoopTraj (strictly closer at every tick n, ε-reachability at geodesicTicksToTol, and exact logarithmic tick-budget savings), proves arbitrary-D personal anisotropic EEG noise-whitening strict SNR lift via exact Lagrange identity (equality iff active variances coincide) + strict confirmTicksReq reduction for p_adapt > p_stateless > 1/2, and proves full Gate-18 O(D) cross-headset portability across norms, inner products, angles, tick budgets, and phaseLoopTraj trajectories",
    paper := "Zero-NN Closed-Loop Phase-Space Brain <-> Living-Mind Diffusion & FoldCore Adaptation Laws (Edge 26)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws

/-! ## Complete Axiom Verification Checks (ALL 4 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws.echo_chamber_instability_vs_draft_anchored_phase_damping
#print axioms Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws.two_timescale_phase_diffusion_convergence_and_readout_equivariance
#print axioms Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws.clr_crystallization_latch_false_commit_suppression_and_advance
#print axioms Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws.foldcore_personal_adaptation_vs_stateless_frozen_readout
