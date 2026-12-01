/-
Rung 0 (substrate) — ASYMMETRIC KEY-REPULSION SELF-ALIENATION & FINITE-BUDGET HUB HOARDING VS.
SHARED SYMMETRIC SPD METRIC RESCUE, AND SUBSPACE-FACTORED COMMIT-SLOT RETENTION & FILLER
TRANSPARENCY
(Wave 17 formalization motivated by the `d431` (`D2` + `D3`) key-trace self-alienation and
finite-budget hub-hoarding mechanism and the Stage S1 `d432` (`Probe B`) working-memory
overwrite-wall vs. `I_outer ⊕ Q_in` separation).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted objects reached directly by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`asymmetric_key_repulsion_self_alienation_and_hoarding`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (c3): exact zero-drift fixed point
    `loheRHS k (-k) = 0` under aligned symmetric drive vs. exact nonzero tangential restoring
    torque `‖loheRHS k (-x)‖^2 = 1 - ⟪k, x⟫^2 > 0` and unique constrained spherical gradient on
    `S³ ⊂ ℍ ≅ SU(2)` under asymmetric key repulsion).
  - Theorem 2 (`subspace_factored_commit_slot_retention_and_filler_invariance`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part (b3): exact continuous-time joint ODE
    `HasDerivAt (jointCommitFiberCurve h_out p₀ s) (concatVec 0 (quatVec (loheRHS ...))) τ`
    coupling identically zero outer-slot velocity with the active non-vanishing `S³ ⊂ ℍ` Lohe
    oscillator flow `loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))`).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed:**
  `MotherPrimitive.motherEnergy` (bilinear `procrustesBondCoupling` polarization in
  `familiarityBondEnergy`, `CacheBurstinessPortalAndLoopClosure.mahalBondEnergy`, and
  `outerProbeEnergy`), `MetricCompatibilityAndShrinkage` (`mahalInner`, `mahalNormSq`,
  `mahalNorm`, `mahalCos`, `twoSubspaceBath`, `twoSubspaceInvSqrt`, `unitCos`,
  `asymmetric_whitening_metric_collapse_and_symmetric_rescue`),
  `ContinuousCurveFiberSymbolicTransport` (`concatVec`, `outerSlot`, `innerSlot`, `innerSlotLift`,
  `matChain`), `ChiralStrategyAndGaugeComposition` (`gaugeRot01`, `gaugeRot12`,
  `procrustesBondCoupling`, `procrustesConn`, `colVec`, `embedRectToComplex`),
  `TimeAsDepthAndAdaptiveSettling` (`oscContQuat`, `diagDriveQuat`, `IsPosProb`,
  `iterative_foldcore_oscillator_settling_time`), `BridgeLohe`, `SpineSU2`, and
  `PlatonicProcrustes`.

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; both genuinely `.rooted` onto
`Foundation.Rung0.loheRHS`; zero `sorry`, zero custom axioms, zero existential witness erasure):

1. **Asymmetric Key-Repulsion Self-Alienation, Finite-Budget Hub Hoarding & Shared Symmetric SPD
   Metric Rescue (`asymmetric_key_repulsion_self_alienation_and_hoarding`, `.rooted` via
   `Foundation.Rung0.loheRHS` + `MotherPrimitive.motherEnergy` + `MetricCompatibilityAndShrinkage`):**
   - **(a) Asymmetric Self-Alienation & Familiarity-Gate Miss:**
     For any ambient dimension `D`, orthonormal pair `(x, u)`, repulsion angle `θ_rep > 0`, and
     opposite-arc repeat-query jitter `θ_jit ≥ 0` with `θ_rep + θ_jit ≤ π`:
     - `k_rep := sphereArc x u θ_rep` and `x_jit := sphereArc x u (-θ_jit)` are unit vectors;
     - Exact cosine identities `⟨x_jit, x⟩ = cos θ_jit`, `⟨x, k_rep⟩ = cos θ_rep < 1 = ⟨x, x⟩`,
       and `⟨x_jit, k_rep⟩ = cos (θ_rep + θ_jit) < cos θ_jit = ⟨x_jit, x⟩`;
     - Exact `MotherPrimitive.motherEnergy` alignment loss:
       `familiarityBondEnergy x_jit x = -cos θ_jit < -cos (θ_rep + θ_jit) = familiarityBondEnergy x_jit k_rep`;
     - **Strict familiarity-gate crossing:** for EVERY gate threshold `h_bar` with
       `cos (θ_rep + θ_jit) < h_bar ≤ cos θ_jit` (nonempty window containing the strict midpoint
       `(cos (θ_rep + θ_jit) + cos θ_jit) / 2`), the unrepelled key passes (`h_bar ≤ ⟨x_jit, x⟩`)
       while the asymmetrically repelled key misses (`⟨x_jit, k_rep⟩ < h_bar`).
   - **(b) Finite-Budget Duplicate Hub Hoarding & Rare-Pattern Starvation (`d431 D3` Law):**
     Formalizes round-robin multi-pass hub presentation `roundRobinHubAlloc M K_hub d` (sweeping all
     `K_hub` distinct hubs via `depleteSinglePass` on pass `1`, storing `min M K_hub` distinct hubs,
     followed by duplicate-hoarding passes `2..d`), exporting `depletePasses`,
     `distinctHubsAccommodated`, `hubRegistersUsed`, `rareRemainingCap`, `rareAccommodated`,
     `rareStarved`, `rareRecallRate`, and `totalPatternRecallRate`:
     - Unconditionally for all `M, K_hub, d, K_rare : ℕ`:
       `depletePasses M K_hub d = M - min M (K_hub * d) = rareRemainingCap M K_hub d`,
       `distinctHubsAccommodated M K_hub d = min K_hub (hubRegistersUsed M K_hub d)`
       (equal to `min M K_hub` for every `1 ≤ d`),
       `rareAccommodated + rareStarved = K_rare`, and
       `rareStarved M K_hub d K_rare = min K_rare (K_hub * d + K_rare - M)`;
     - Whenever `0 < K_rare`, `2 ≤ d_hoard`, and `K_hub + K_rare ≤ M < K_hub * d_hoard + K_rare`:
       - **Asymmetric hoarding (`d = d_hoard`):** stores all `K_hub` distinct hubs on pass `1`
         (`distinctHubsAccommodated M K_hub d_hoard = K_hub`), then hoards duplicates across passes
         `2..d_hoard` and strictly starves
         `0 < rareStarved M K_hub d_hoard K_rare = min K_rare (K_hub * d_hoard + K_rare - M)` rare
         patterns (`rareAccommodated < K_rare`), forcing exact strictly positive recall deficits
         `1 - rareRecallRate = rareStarved / K_rare > 0` and
         `1 - totalPatternRecallRate = rareStarved / (K_hub + K_rare) > 0`;
       - **Aligned/symmetric (`d = 1`):** allocates exactly `K_hub` hub registers
         (`distinctHubsAccommodated M K_hub 1 = K_hub`), accommodates ALL `K_rare` rare patterns
         (`rareStarved = 0`), and achieves `rareRecallRate = 1` and `totalPatternRecallRate = 1`
         (strictly exceeding asymmetric recall rates).
   - **(c) Shared Symmetric SPD Metric Pullback Cure (`W = G^{-1/2}`), Two-Subspace Hub Suppression,
     & `Foundation.Rung0.loheRHS` / `MotherPrimitive` Rooting:**
     - **(c1) General `G.PosDef` symmetric self-retrieval invariance & exact `G⁻¹`-sphere jitter
       familiarity preservation:**
       For ANY `G.PosDef` and ANY factor `W` with `Wᵀ * W = G⁻¹`:
       `mahalCos G x x = 1` and `unitCos (W *ᵥ x) (W *ᵥ x) = 1` for every `x ≠ 0` (`0°`
       self-alienation!); for any `G⁻¹`-unit pair (`mahalNorm G x = 1`, `mahalNorm G x_jit = 1`),
       exact chordal identity `mahalNormSq G (x_jit - x) = 2 * (1 - mahalCos G x_jit x)`,
       exact `MotherPrimitive` precision-bond weld
       `mahalBondEnergy G x_jit x - mahalBondEnergy G x x = (1/2) * mahalNormSq G (x_jit - x)`,
       and sharp familiarity-gate equivalence
       `h_bar ≤ mahalCos G x_jit x ↔ mahalNormSq G (x_jit - x) ≤ 2 * (1 - h_bar)`;
     - **(c2) Simultaneous cross-cluster hub suppression on `G(κ) = I + (κ - 1) P_dom`:**
       For `IsOrthProj P_dom`, `0 < κ`, explicit constructive symmetric `PosDef` inverse square root
       `W = twoSubspaceInvSqrt κ 1 P_dom` (`Wᵀ = W`, `W.PosDef`, `W * W = G⁻¹`), unit `q` with
       nonzero dominant and sub-dominant parts (`a, b > 0`), and any dominant-subspace unit
       confounder `z_a`:
       - `mahalCos G q q = unitCos (W *ᵥ q) (W *ᵥ q) = 1`;
       - `mahalCos G z_a q = (z_a ⬝ᵥ q) / √(a² + κ b²) < 1`;
       - For `1 < κ`: `|mahalCos G z_a q| = |z_a ⬝ᵥ q| / √(1 + (κ - 1) b²)` (strictly `< |z_a ⬝ᵥ q|`
         when `z_a ⬝ᵥ q ≠ 0`), strictly decreasing in `κ` for `1 < κ₁ < κ₂`, and tending to `0` as
         `κ → ∞`;
     - **(c3) Genuine `Foundation.Rung0.loheRHS` Spine Rooting on `S³ ⊂ ℍ ≅ SU(2)`:**
       For any unit quaternions `k, x : ℍ` (`‖k‖ = 1`, `‖x‖ = 1`):
       - Exact fixed point under matched aligned drive: `loheRHS k (-k) = 0`;
       - Exact constrained spherical gradient identification:
         `HasGradientAt (fun q : ℍ => -inner ℝ q x) (-x) k`,
         `IsConstrainedGradientFor (fun q : ℍ => -inner ℝ q x) k (-loheRHS k (-x))`,
         and uniqueness `∀ t, IsConstrainedGradientFor ... k t → -t = loheRHS k (-x)`;
       - Exact tangency `inner ℝ (loheRHS k (-x)) k = 0` and exact tangential restoring torque
         `‖loheRHS k (-x)‖ ^ 2 = 1 - (inner ℝ k x) ^ 2`, which is strictly positive (`loheRHS k (-x) ≠ 0`)
         iff `|inner ℝ k x| < 1`;
       - Along the repelled quaternion geodesic `k_rep = cos θ_rep • x + sin θ_rep • u`
         (`‖x‖ = 1`, `‖u‖ = 1`, `inner ℝ x u = 0`): `‖k_rep‖ = 1`,
         `‖loheRHS k_rep (-x)‖ ^ 2 = (sin θ_rep) ^ 2` (`> 0` and `loheRHS k_rep (-x) ≠ 0` for all
         `θ_rep ∈ (0, π)`), and against opposite-arc jitter `x_jit = cos θ_jit • x - sin θ_jit • u`:
         `‖loheRHS k_rep (-x_jit)‖ ^ 2 = (sin (θ_rep + θ_jit)) ^ 2` vs
         `‖loheRHS x (-x_jit)‖ ^ 2 = (sin θ_jit) ^ 2`.

2. **Subspace-Factored Commit-Slot Retention, Filler Transparency & Continuous-Time Lohe Inner Fiber
   Flow (`subspace_factored_commit_slot_retention_and_filler_invariance`, `.rooted` via
   `Foundation.Rung0.loheRHS` + `MotherPrimitive.motherEnergy`):**
   - **(a) Unfactored Finite-Capacity Overwrite Floor & Exponential Contraction Decay:**
     - **(a1) Discrete FIFO bank overwrite floor:** For any key type `α` (`[DecidableEq α]`),
       capacity `M ≥ 1`, distinct targets `targets` (`targets.Nodup`, `targets.length = N_tgt`,
       `1 ≤ N_tgt ≤ M`), and `L` disjoint distractors (`distractors.length = L`,
       `∀ x ∈ targets, x ∉ distractors`):
       - Exact bank state `fifoWriteAll M [] (targets ++ distractors) = (targets ++ distractors).reverse.take M`
         with capacity invariant `.length ≤ M`;
       - Exact target survival formula:
         `survivingTargets targets (fifoWriteAll M [] (targets ++ distractors)) = min N_tgt (M - min M L)`;
       - Initial full storage (`L = 0`): `survivingTargets targets (fifoWriteAll M [] targets) = N_tgt`;
       - **Complete overwrite collapse (`M ≤ L`):** exact `0` targets survive (`survivingTargets = 0`);
       - **Partial eviction window (`M - N_tgt < L < M`):** strictly fewer than `N_tgt` survive
         (`survivingTargets = M - L < N_tgt`) with explicit strictly positive eviction loss
         `N_tgt - survivingTargets = L + N_tgt - M > 0`;
     - **(a2) Continuous contractive EMA single-slot decay:** For `emaSingleSlot lam s₀ d` with
       `0 < lam < 1` and orthogonal distractors `∀ t, d t ⬝ᵥ s₀ = 0`:
       - Exact exponential projection formula for all `L : ℕ`:
         `emaSingleSlot lam s₀ d L ⬝ᵥ s₀ = (1 - lam) ^ L * (s₀ ⬝ᵥ s₀)`;
       - Whenever `s₀ ≠ 0`: strictly monotone decay at every step, convergence to `0` as `L → ∞`,
         and explicit horizon bound `∀ ε > 0, Real.log (1 / ε) / lam < (L : ℝ) →
         emaSingleSlot lam s₀ d L ⬝ᵥ s₀ < ε * (s₀ ⬝ᵥ s₀)`.
   - **(b) Subspace-Factored Dual-Band Operator `I_outer ⊕ Q_in`, Filler Transparency (`R_bg = I`),
     Non-Abelian Inner Expressivity & Continuous-Time `Foundation.Rung0.loheRHS` Inner Fiber ODE:**
     - **(b1) Group/isometry closure & exact `0.0` infinite-lag outer drift:**
       For `commitBlockOp (Q_in) := innerSlotLift Q_in` and `iterBlockOp Q L z`:
       - Homomorphism & orthogonal closure (`commitBlockOp 1 = 1`,
         `commitBlockOp Q₁ * commitBlockOp Q₂ = commitBlockOp (Q₁ * Q₂)`,
         `(commitBlockOp Q)ᵀ = commitBlockOp Qᵀ`, `IsOrthogonal Q → IsOrthogonal (commitBlockOp Q)`,
         exact Euclidean inner-product preservation);
       - Exact infinite-lag invariance for EVERY `L : ℕ`, EVERY sequence `Q`, and EVERY `z`:
         `iterBlockOp Q L z = commitBlockOp (matChain Q L) *ᵥ z`,
         `outerProj (iterBlockOp Q L z) = outerProj z`,
         `euclidNorm (outerProj (iterBlockOp Q L z) - outerProj z) = 0`,
         `innerProj (iterBlockOp Q L z) = matChain Q L *ᵥ innerProj z`,
         exact `MotherPrimitive.motherEnergy` outer-probe conservation
         `outerProbeEnergy p_out (iterBlockOp Q L z) = outerProbeEnergy p_out z = -dotProduct p_out (outerProj z)`,
         and joint Euclidean norm preservation when `∀ t < L, IsOrthogonal (Q t)`;
     - **(b2) Filler transparency (`Q_bg = 1`):**
       - Single filler step fixes the entire joint state `commitBlockOp 1 *ᵥ z = z` (`0` outer and
         inner drift);
       - Any tick with `Q t = 1` satisfies `iterBlockOp Q (t + 1) z = iterBlockOp Q t z`;
       - Pure filler runs (`∀ t < L, Q t = 1`) satisfy `iterBlockOp Q L z = z` and conserve
         `MotherPrimitive.motherEnergy` against EVERY joint probe `p : Fin (d_out + d_in) → ℝ`;
       - Interleaved filler invariance: for ANY `Q_before, Q_after` and ANY `m : ℕ` background
         filler steps `1`, `commitBlockOp Q_after * (commitBlockOp 1) ^ m * commitBlockOp Q_before =
         commitBlockOp (Q_after * Q_before)`;
     - **(b3) Non-Abelian `SO(d_in)` / `SU(2)` inner expressivity & genuine `Foundation.Rung0.loheRHS`
       continuous-time fiber ODE:**
       - For EVERY `d_out : ℕ` and `3 ≤ d_in`: `gaugeRot01 d_in, gaugeRot12 d_in ∈ SO(d_in)` lift to
         orthogonal non-commuting commit operators `commitBlockOp Q₁ * commitBlockOp Q₂ ≠
         commitBlockOp Q₂ * commitBlockOp Q₁` that preserve `outerProj = h_out` identically under
         both orders while separating inner states by exact squared distance `2`;
       - For EVERY `d_out : ℕ` and `d_in = 4`: `quatLeftMat` embeds unit quaternions `S³ ≅ SU(2)`
         homomorphically into `SO(4)` (`IsOrthogonal`, `det = 1`, `quatLeftMat g *ᵥ quatVec q =
         quatVec (g * q)`), with non-commuting lifted generators `commitBlockOp (quatLeftMat qI)`
         and `commitBlockOp (quatLeftMat qJ)` fixing `outerProj = h_out` while anticommuting on the
         inner `S³` fiber;
       - For EVERY `d_out : ℕ`, `h_out : Fin d_out → ℝ`, `IsPosProb p₀`, and `s : Fin 4 → ℝ`:
         the continuous-time curve
         `jointCommitFiberCurve h_out p₀ s τ = concatVec h_out (quatVec (oscContQuat p₀ s τ))`
         satisfies for ALL `τ : ℝ`:
         - `outerProj (jointCommitFiberCurve h_out p₀ s τ) = h_out`,
           `HasDerivAt (fun t => outerProj (jointCommitFiberCurve h_out p₀ s t)) 0 τ`,
           `∀ i, HasDerivAt (fun t => outerProj (jointCommitFiberCurve h_out p₀ s t) i) 0 τ`, and
           `outerProbeEnergy p_out (jointCommitFiberCurve h_out p₀ s τ) = -dotProduct p_out h_out`;
         - `innerQuat (jointCommitFiberCurve h_out p₀ s τ) = oscContQuat p₀ s τ` on the unit sphere
           `‖innerQuat ...‖ = 1` satisfying the exact continuous-time independent Lohe ODE
           `HasDerivAt (fun t => innerQuat (jointCommitFiberCurve h_out p₀ s t))
             (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))) τ`;
         - Exact full joint-space ODE
           `HasDerivAt (jointCommitFiberCurve h_out p₀ s)
             (concatVec 0 (quatVec (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))))) τ`;
         - Strictly active non-vanishing inner dynamics (`loheRHS ... ≠ 0` for all `τ : ℝ`)
           whenever `s j ≠ s k` for any `j, k : Fin 4`.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by
  `d431` (`D2`, `D3`) and Stage S1 `d432` (`Probe B`). No formal equivalence between these Lean
  definitions and any Python script, neural network, or empirical benchmark is proved here.
- **Theorem 1 scope & rooting disclosure:**
  - Part (a) analyzes planar 2D geodesic rotation `sphereArc x u θ` on unit vectors with
    opposite-arc jitter `θ_jit` (worst-case opposite-direction angular addition `θ_rep + θ_jit`;
    same-direction jitter is not claimed to lower cosine).
  - Part (b) analyzes a deterministic **round-robin multi-pass** register-allocation model
    (`roundRobinHubAlloc` / `depletePasses`) in which `K_hub` distinct hubs are presented across `d`
    round-robin passes before `K_rare` distinct rare patterns arrive: pass `1` allocates `1` register
    per distinct hub up to budget `M` (`distinctHubsAccommodated = min M K_hub`), and passes `2..d`
    allocate duplicate hub copies up to budget `M`, leaving `M - min M (K_hub * d)` registers for
    rares. The duplication count `d_hoard ≥ 2` is an exogenous parameter motivated by (not
    dynamically derived via a stateful spawning loop from) Part (a)'s static familiarity-gate miss.
    Sequential per-hub burst arrivals (where early hubs exhaust `M < K_hub * d_hoard` before later
    distinct hubs are seen), stochastic arrival orders, eviction policies, and non-uniform per-hub
    duplication counts are outside Part (b).
  - Part (c1) proves self-retrieval invariance `mahalCos G x x = 1` and exact `G⁻¹`-sphere jitter
    preservation for EVERY `G.PosDef`, including unwhitened `G = 1` (eliminating self-alienation is
    a property of shared symmetric metric compatibility, while `κ > 1` in Part (c2)'s
    `G(κ) = I + (κ - 1) P_dom` supplies dominant-subspace confounder suppression, carrying the
    sub-dominant margin trade-off audited in `MetricCompatibilityAndShrinkage`). Part (c3)'s
    `loheRHS` rooting certifies single-site constrained spherical gradient fixed-point vs. nonzero
    restoring torque on `S³ ⊂ ℍ` (no multi-site global ODE convergence theorem is claimed).
- **Theorem 2 scope & rooting disclosure:**
  - Part (a1) analyzes an exact finite-capacity FIFO queue bank receiving `N_tgt` distinct targets
    followed by `L` disjoint distractors (LRU/LFU or content-addressed cache policies are outside
    Part (a1)). Part (a2) analyzes a linear contractive single-slot EMA driven by distractors
    orthogonal to `s₀`.
  - Part (b1)–(b2) proves structural outer-slot invariance from the block-diagonal `I_outer ⊕ Q_in`
    architecture and filler transparency when background tokens are mapped to `Q_bg = 1`; it does
    not formalize learned gating or classifier accuracy in identifying which tokens are fillers.
  - Part (b3)'s continuous-time `Foundation.Rung0.loheRHS` ODE lifts
    `TimeAsDepthAndAdaptiveSettling.oscContQuat` (positive-orthant `S³ ⊂ ℍ` diagonal-drive Lohe
    gradient flow) onto the inner `d_in = 4` fiber while holding the outer `d_out` coordinates
    constant with identically zero derivative.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.MetricCompatibilityAndShrinkage
import Foundation.Rung0_Substrate.ContinuousCurveFiberSymbolicTransport
import Foundation.Rung0_Substrate.CacheBurstinessPortalAndLoopClosure
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.SelfAlienationAndSymmetricHoardingLaw

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.MetricCompatibilityAndShrinkage
open Foundation.Rung0.ContinuousCurveFiberSymbolicTransport
open Foundation.Rung0.CacheBurstinessPortalAndLoopClosure
open Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
open Filter Finset Matrix
open scoped BigOperators Matrix RealInnerProductSpace Quaternion Topology

/-! ============================================================================
    SECTION 0 — SHARED CORE HELPERS
    ============================================================================ -/

section SharedHelpers

private lemma dotProduct_self_eq_zero_iff_local {D : ℕ} (v : Fin D → ℝ) :
    dotProduct v v = 0 ↔ v = 0 := by
  constructor
  · intro h
    ext i
    have hnn : ∀ j ∈ (Finset.univ : Finset (Fin D)), 0 ≤ v j * v j :=
      fun j _ => mul_self_nonneg (v j)
    have hzero := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hzero
  · intro h; subst h; simp [dotProduct]

private lemma dotProduct_self_pos_iff_local {D : ℕ} (v : Fin D → ℝ) :
    0 < dotProduct v v ↔ v ≠ 0 := by
  constructor
  · intro hpos hzero; subst hzero; simp [dotProduct] at hpos
  · intro hne
    rcases (dotProduct_self_nonneg v).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((dotProduct_self_eq_zero_iff_local v).mp heq.symm) hne

private lemma dotProduct_mulVec_transpose_left_local {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ)
    (x y : Fin D → ℝ) :
    dotProduct x (Mᵀ *ᵥ y) = dotProduct (M *ᵥ x) y := by
  simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply]
  trans ∑ i : Fin D, ∑ j : Fin D, x i * (M j i * y j)
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
  · rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring

private lemma trace_colVec_eq_dot_local {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Mᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (M *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq_local {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (M *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 M
  rw [hm.2, trace_colVec_eq_dot_local]

private lemma posDef_inv_transpose_eq {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ} (hG : G.PosDef) :
    (G⁻¹)ᵀ = G⁻¹ := by
  have hGT : Gᵀ = G := by
    have hH := hG.isHermitian
    simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hH
  rw [Matrix.transpose_nonsing_inv, hGT]

private lemma mahalInner_symm {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ} (hG : G.PosDef)
    (x y : Fin D → ℝ) :
    mahalInner G x y = mahalInner G y x := by
  unfold mahalInner
  calc dotProduct x (G⁻¹ *ᵥ y)
      = dotProduct x ((G⁻¹)ᵀ *ᵥ y) := by rw [posDef_inv_transpose_eq hG]
    _ = dotProduct (G⁻¹ *ᵥ x) y := dotProduct_mulVec_transpose_left_local G⁻¹ x y
    _ = dotProduct y (G⁻¹ *ᵥ x) := dotProduct_comm _ _

private lemma mahalBondEnergy_eq_neg_mahalInner {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ)
    (x y : Fin D → ℝ) :
    mahalBondEnergy G x y = -mahalInner G x y := by
  unfold mahalBondEnergy mahalInner
  exact motherEnergy_colVec_eq_local y x G⁻¹

private lemma mahalNormSq_sub_eq {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ} (hG : G.PosDef)
    (x y : Fin D → ℝ) :
    mahalNormSq G (x - y) = mahalNormSq G x - 2 * mahalInner G x y + mahalNormSq G y := by
  unfold mahalNormSq mahalInner
  rw [Matrix.mulVec_sub, dotProduct_sub, sub_dotProduct, sub_dotProduct]
  have hsym : dotProduct y (G⁻¹ *ᵥ x) = dotProduct x (G⁻¹ *ᵥ y) :=
    (mahalInner_symm hG x y).symm
  rw [hsym]
  ring

private lemma mahalNormSq_eq_one_of_mahalNorm_eq_one {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ}
    {x : Fin D → ℝ} (hx : mahalNorm G x = 1) :
    mahalNormSq G x = 1 := by
  have h1 : Real.sqrt (mahalNormSq G x) = 1 := hx
  have hsq : Real.sqrt (mahalNormSq G x) ^ 2 = 1 := by rw [h1]; norm_num
  have hpos : 0 < mahalNormSq G x := by
    by_contra hle
    push Not at hle
    have h0 : Real.sqrt (mahalNormSq G x) = 0 := Real.sqrt_eq_zero'.mpr hle
    linarith
  rw [Real.sq_sqrt (le_of_lt hpos)] at hsq
  exact hsq

private lemma twoSubspaceBath_kappa_one_eq {D : ℕ} (κ : ℝ) (P_dom : Matrix (Fin D) (Fin D) ℝ) :
    twoSubspaceBath κ 1 P_dom = 1 + (κ - 1) • P_dom := by
  unfold twoSubspaceBath
  ext i j
  simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
  ring

end SharedHelpers

/-! ============================================================================
    SECTION 1 — THEOREM 1: ASYMMETRIC KEY-REPULSION SELF-ALIENATION, FINITE-BUDGET
    HUB HOARDING, SHARED SYMMETRIC SPD METRIC RESCUE & `loheRHS` ROOTING
    ============================================================================ -/

section SelfAlienationAndHoarding

/-- Unit-sphere geodesic point rotated from cue `x` toward orthogonal tangent `u` by angle `θ`:
`sphereArc x u θ = cos θ • x + sin θ • u`. -/
noncomputable def sphereArc {D : ℕ} (x u : Fin D → ℝ) (θ : ℝ) : Fin D → ℝ :=
  Real.cos θ • x + Real.sin θ • u

/-- Familiarity bond energy rooted onto `MotherPrimitive.motherEnergy` via `procrustesBondCoupling`
and identity connection `procrustesConn 1`: equals `-⟨x, y⟩` identically. -/
noncomputable def familiarityBondEnergy {D : ℕ} (x y : Fin D → ℝ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
    ![embedRectToComplex (colVec x), embedRectToComplex (colVec y)]

/-- Single round-robin sweep over `k` distinct hubs from remaining register budget `rem`:
each hub requests `1` register while budget remains, leaving `rem - min rem k` registers. -/
def depleteSinglePass : ℕ → ℕ → ℕ
  | rem, 0 => rem
  | rem, k + 1 => depleteSinglePass (rem - min rem 1) k

/-- Round-robin `d`-pass hub presentation over `K_hub` distinct hubs starting from budget `M`:
pass `1` sweeps all `K_hub` hubs allocating `1` register per distinct hub while budget remains
(recording `min M K_hub` distinct hubs); passes `2..d` sweep all `K_hub` hubs again allocating
duplicate copies while budget remains. Returns `(remainingCap, distinctHubsAccommodated)`. -/
def roundRobinHubAlloc (M K_hub : ℕ) : ℕ → ℕ × ℕ
  | 0 => (M, 0)
  | 1 => (depleteSinglePass M K_hub, M - depleteSinglePass M K_hub)
  | p + 2 =>
    let (rem, dist) := roundRobinHubAlloc M K_hub (p + 1)
    (depleteSinglePass rem K_hub, dist)

/-- Remaining register budget after `d` round-robin passes over `K_hub` distinct hubs starting
from capacity `M`. -/
def depletePasses (M K_hub d : ℕ) : ℕ :=
  (roundRobinHubAlloc M K_hub d).1

/-- Number of distinct hubs accommodated (receiving at least `1` register on pass `1`) during
`d` round-robin passes over `K_hub` distinct hubs from budget `M`. -/
def distinctHubsAccommodated (M K_hub d : ℕ) : ℕ :=
  (roundRobinHubAlloc M K_hub d).2

/-- Number of registers consumed from finite budget `M` by `K_hub` hubs across `d` round-robin
passes: `min M (K_hub * d)`. -/
def hubRegistersUsed (M K_hub d : ℕ) : ℕ :=
  min M (K_hub * d)

/-- Remaining register capacity available for rare patterns after `K_hub` hubs across `d`
round-robin passes from budget `M`: `M - min M (K_hub * d)`. -/
def rareRemainingCap (M K_hub d : ℕ) : ℕ :=
  M - hubRegistersUsed M K_hub d

/-- Number of distinct rare patterns accommodated out of `K_rare` in remaining register capacity. -/
def rareAccommodated (M K_hub d K_rare : ℕ) : ℕ :=
  min K_rare (rareRemainingCap M K_hub d)

/-- Number of distinct rare patterns starved (unaccommodated) out of `K_rare`. -/
def rareStarved (M K_hub d K_rare : ℕ) : ℕ :=
  K_rare - rareAccommodated M K_hub d K_rare

/-- Rare-pattern recall fraction `(rareAccommodated : ℝ) / (K_rare : ℝ)`. -/
noncomputable def rareRecallRate (M K_hub d K_rare : ℕ) : ℝ :=
  (rareAccommodated M K_hub d K_rare : ℝ) / (K_rare : ℝ)

/-- Total distinct-pattern recall fraction across all `K_hub + K_rare` patterns under
round-robin `d`-pass hub presentation followed by greedy rare admission:
`(distinctHubsAccommodated M K_hub d + rareAccommodated M K_hub d K_rare) / (K_hub + K_rare)`. -/
noncomputable def totalPatternRecallRate (M K_hub d K_rare : ℕ) : ℝ :=
  ((distinctHubsAccommodated M K_hub d + rareAccommodated M K_hub d K_rare : ℕ) : ℝ) /
    ((K_hub + K_rare : ℕ) : ℝ)

/-- Unit-sphere geodesic quaternion rotated from cue `x : ℍ` toward orthogonal tangent `u : ℍ`
by angle `θ`: `cos θ • x + sin θ • u`. -/
noncomputable def quatSphereArc (x u : ℍ) (θ : ℝ) : ℍ :=
  Real.cos θ • x + Real.sin θ • u

private lemma familiarityBondEnergy_eq_neg_dot {D : ℕ} (x y : Fin D → ℝ) :
    familiarityBondEnergy x y = -dotProduct x y := by
  unfold familiarityBondEnergy
  rw [motherEnergy_colVec_eq_local y x 1, Matrix.one_mulVec]

private lemma sphereArc_dot {D : ℕ} {x u : Fin D → ℝ}
    (hx : dotProduct x x = 1) (hu : dotProduct u u = 1) (hxu : dotProduct x u = 0)
    (α β : ℝ) :
    dotProduct (sphereArc x u α) (sphereArc x u β) = Real.cos (α - β) := by
  unfold sphereArc
  rw [dotProduct_add, add_dotProduct, add_dotProduct,
    dotProduct_smul, smul_dotProduct, smul_dotProduct, dotProduct_smul,
    dotProduct_smul, smul_dotProduct, smul_dotProduct, dotProduct_smul,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
    hx, hu, hxu, dotProduct_comm u x, hxu, Real.cos_sub]
  ring

private lemma sphereArc_zero {D : ℕ} (x u : Fin D → ℝ) :
    sphereArc x u 0 = x := by
  unfold sphereArc
  simp

private lemma depleteSinglePass_eq (rem k : ℕ) :
    depleteSinglePass rem k = rem - min rem k := by
  induction k generalizing rem with
  | zero => simp [depleteSinglePass]
  | succ k ih =>
    simp only [depleteSinglePass]
    rw [ih (rem - min rem 1)]
    omega

private lemma roundRobinHubAlloc_eq (M K_hub d : ℕ) :
    depletePasses M K_hub d = M - min M (K_hub * d) ∧
    distinctHubsAccommodated M K_hub d = if d = 0 then 0 else min M K_hub := by
  induction d with
  | zero =>
    simp [depletePasses, distinctHubsAccommodated, roundRobinHubAlloc]
  | succ p ih =>
    cases p with
    | zero =>
      simp only [depletePasses, distinctHubsAccommodated, roundRobinHubAlloc,
        depleteSinglePass_eq, Nat.succ_ne_zero, ↓reduceIte]
      omega
    | succ q =>
      obtain ⟨hrem, hdist⟩ := ih
      have hrem_eq : (roundRobinHubAlloc M K_hub (q + 1)).1 = M - min M (K_hub * (q + 1)) := hrem
      have hdist_eq : (roundRobinHubAlloc M K_hub (q + 1)).2 = min M K_hub := by
        simpa [distinctHubsAccommodated, Nat.succ_ne_zero] using hdist
      simp only [depletePasses, distinctHubsAccommodated, roundRobinHubAlloc,
        depleteSinglePass_eq, hrem_eq, hdist_eq, Nat.succ_ne_zero, ↓reduceIte]
      have hmul : K_hub * (q + 2) = K_hub * (q + 1) + K_hub := by ring
      rw [hmul]
      exact ⟨by omega, trivial⟩

private lemma distinctHubsAccommodated_eq_min_used (M K_hub d : ℕ) :
    distinctHubsAccommodated M K_hub d = min K_hub (hubRegistersUsed M K_hub d) := by
  rw [(roundRobinHubAlloc_eq M K_hub d).2]
  unfold hubRegistersUsed
  cases d with
  | zero => simp
  | succ p =>
    simp only [Nat.succ_ne_zero, ↓reduceIte]
    have hle : K_hub ≤ K_hub * (p + 1) := Nat.le_mul_of_pos_right K_hub (Nat.succ_pos p)
    omega

private lemma rareStarved_closed_form (M K_hub d K_rare : ℕ) :
    rareStarved M K_hub d K_rare = min K_rare (K_hub * d + K_rare - M) := by
  unfold rareStarved rareAccommodated rareRemainingCap hubRegistersUsed
  omega

private lemma loheRHS_aligned_neg_eq_zero {k : ℍ} (hk : ‖k‖ = 1) :
    loheRHS k (-k) = 0 := by
  have hkk : inner ℝ k k = 1 := by rw [real_inner_self_eq_norm_sq, hk]; norm_num
  rw [loheRHS_eq_neg_tangentProj hkk]
  unfold tangentProj
  rw [inner_neg_left, hkk]
  simp

private lemma loheRHS_neg_eq_proj {k x : ℍ} (hk : ‖k‖ = 1) :
    loheRHS k (-x) = x - (inner ℝ k x) • k := by
  have hkk : inner ℝ k k = 1 := by rw [real_inner_self_eq_norm_sq, hk]; norm_num
  rw [loheRHS_eq_neg_tangentProj hkk]
  unfold tangentProj
  rw [inner_neg_left, real_inner_comm x k, neg_smul, sub_neg_eq_add, neg_add, neg_neg,
    ← sub_eq_add_neg]

private lemma loheRHS_neg_norm_sq {k x : ℍ} (hk : ‖k‖ = 1) (hx : ‖x‖ = 1) :
    ‖loheRHS k (-x)‖ ^ 2 = 1 - (inner ℝ k x) ^ 2 := by
  have hkk : inner ℝ k k = 1 := by rw [real_inner_self_eq_norm_sq, hk]; norm_num
  have hxx : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  rw [loheRHS_neg_eq_proj hk, ← real_inner_self_eq_norm_sq,
    inner_sub_left, inner_sub_right, inner_sub_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
    hxx, hkk, real_inner_comm x k]
  ring

private lemma negInner_hasGradientAt (x k : ℍ) :
    HasGradientAt (fun q : ℍ => -inner ℝ q x) (-x) k := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hlin : HasFDerivAt (fun q : ℍ => inner ℝ x q)
      (InnerProductSpace.toDual ℝ ℍ x) k :=
    (InnerProductSpace.toDual ℝ ℍ x).hasFDerivAt
  have hneg := hlin.neg
  convert hneg using 1
  · funext q
    simp [real_inner_comm]
  · ext v
    simp [InnerProductSpace.toDual_apply_apply]

private lemma norm_quatSphereArc {x u : ℍ} (hx : ‖x‖ = 1) (hu : ‖u‖ = 1)
    (hxu : inner ℝ x u = 0) (θ : ℝ) :
    ‖quatSphereArc x u θ‖ = 1 := by
  have hxx : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have huu : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hsq : ‖quatSphereArc x u θ‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq]
    unfold quatSphereArc
    rw [inner_add_left, inner_add_right, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
      hxx, huu, hxu, real_inner_comm x u, hxu]
    have htrig := Real.cos_sq_add_sin_sq θ
    nlinarith
  nlinarith [norm_nonneg (quatSphereArc x u θ)]

private lemma inner_quatSphereArc {x u : ℍ} (hx : ‖x‖ = 1) (hu : ‖u‖ = 1)
    (hxu : inner ℝ x u = 0) (α β : ℝ) :
    inner ℝ (quatSphereArc x u α) (quatSphereArc x u β) = Real.cos (α - β) := by
  have hxx : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have huu : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  unfold quatSphereArc
  rw [inner_add_left, inner_add_right, inner_add_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
    hxx, huu, hxu, real_inner_comm x u, hxu, Real.cos_sub]
  ring

/-- **THEOREM 1 (ASYMMETRIC KEY-REPULSION SELF-ALIENATION, FINITE-BUDGET HUB HOARDING & SHARED
SYMMETRIC SPD METRIC RESCUE — ROOTED ONTO `Foundation.Rung0.loheRHS` & `MotherPrimitive.motherEnergy`).**
Formalizes the exact mathematical laws behind the `d431` (`D2` + `D3`) separation:
1. **(a) Asymmetric Self-Alienation & Familiarity-Gate Miss:**
   For orthonormal unit vectors `(x, u)`, repulsion angle `θ_rep > 0`, and opposite-arc repeat-query
   jitter `θ_jit ≥ 0` with `θ_rep + θ_jit ≤ π`: proves `k_rep = sphereArc x u θ_rep` and
   `x_jit = sphereArc x u (-θ_jit)` are unit vectors with exact cosine drop
   `⟨x_jit, k_rep⟩ = cos (θ_rep + θ_jit) < cos θ_jit = ⟨x_jit, x⟩`, exact `MotherPrimitive`
   bond-energy penalty, and strict familiarity-gate crossing across every threshold
   `h_bar ∈ (cos (θ_rep + θ_jit), cos θ_jit]`;
2. **(b) Finite-Budget Duplicate Hub Hoarding & Rare-Pattern Starvation (`d431 D3`):**
   Connects round-robin `d`-pass hub allocation `roundRobinHubAlloc M K_hub d` (`depletePasses` &
   `distinctHubsAccommodated`) to `rareRemainingCap M K_hub d = M - min M (K_hub * d)`,
   `distinctHubsAccommodated M K_hub d = min K_hub (hubRegistersUsed M K_hub d)` (`= min M K_hub`
   for every `1 ≤ d`), and `rareStarved M K_hub d K_rare = min K_rare (K_hub * d + K_rare - M)`.
   Whenever `0 < K_rare`, `2 ≤ d_hoard`, and `K_hub + K_rare ≤ M < K_hub * d_hoard + K_rare`, the
   asymmetric-repulsion organism stores all `K_hub` distinct hubs on pass `1` and strictly starves
   `min K_rare (K_hub * d_hoard + K_rare - M) > 0` rare patterns with strictly lower rare and total
   recall rates, whereas the aligned/symmetric organism (`d = 1`) allocates exactly `K_hub` hub
   registers and accommodates all `K_rare` rare patterns (`0` starvation, `100%` recall);
3. **(c) Shared Symmetric SPD Metric Pullback Cure (`W = G^{-1/2}`), Two-Subspace Hub Suppression,
   & Genuine `Foundation.Rung0.loheRHS` Spine Rooting:**
   - **(c1)** For EVERY `G.PosDef` and EVERY factor `W` with `Wᵀ * W = G⁻¹`: exact self-retrieval
     invariance `mahalCos G x x = unitCos (W *ᵥ x) (W *ᵥ x) = 1` for all `x ≠ 0`, exact
     `G⁻¹`-sphere chordal identity `mahalNormSq G (x_jit - x) = 2 * (1 - mahalCos G x_jit x)` and
     `MotherPrimitive` bond-energy identity, and sharp familiarity-gate equivalence
     `h_bar ≤ mahalCos G x_jit x ↔ mahalNormSq G (x_jit - x) ≤ 2 * (1 - h_bar)`;
   - **(c2)** On `G(κ) = twoSubspaceBath κ 1 P_dom = 1 + (κ - 1) • P_dom` with explicit symmetric
     `PosDef` inverse square root `W = twoSubspaceInvSqrt κ 1 P_dom`: simultaneous exact self-match
     `mahalCos G q q = 1` and dominant-subspace confounder suppression `|mahalCos G z_a q| =
     |z_a ⬝ᵥ q| / √(1 + (κ - 1) b²)`, strictly decreasing in `κ > 1` and tending to `0` as `κ → ∞`;
   - **(c3)** On `S³ ⊂ ℍ ≅ SU(2)`: exact fixed point `loheRHS k (-k) = 0` for aligned symmetric
     drive vs. nonzero tangential restoring torque `‖loheRHS k (-x)‖ ^ 2 = 1 - ⟪k, x⟫ ^ 2 > 0`
     iff `|⟪k, x⟫| < 1` (with unique `IsConstrainedGradientFor` identification and exact
     `sin^2 θ_rep` / `sin^2 (θ_rep + θ_jit)` geodesic formulas). -/
theorem asymmetric_key_repulsion_self_alienation_and_hoarding :
    -- (a) Asymmetric Self-Alienation & Familiarity-Gate Miss
    (∀ {D : ℕ} (x u : Fin D → ℝ) (θ_rep θ_jit : ℝ),
      dotProduct x x = 1 → dotProduct u u = 1 → dotProduct x u = 0 →
      0 < θ_rep → 0 ≤ θ_jit → θ_rep + θ_jit ≤ Real.pi →
      let k_rep := sphereArc x u θ_rep
      let x_jit := sphereArc x u (-θ_jit)
      dotProduct k_rep k_rep = 1 ∧
      dotProduct x_jit x_jit = 1 ∧
      dotProduct x k_rep = Real.cos θ_rep ∧
      dotProduct x k_rep < dotProduct x x ∧
      dotProduct x_jit x = Real.cos θ_jit ∧
      dotProduct x_jit k_rep = Real.cos (θ_rep + θ_jit) ∧
      dotProduct x_jit k_rep < dotProduct x_jit x ∧
      familiarityBondEnergy x_jit x = -Real.cos θ_jit ∧
      familiarityBondEnergy x_jit k_rep = -Real.cos (θ_rep + θ_jit) ∧
      familiarityBondEnergy x_jit x < familiarityBondEnergy x_jit k_rep ∧
      (let h_mid := (Real.cos (θ_rep + θ_jit) + Real.cos θ_jit) / 2;
        dotProduct x_jit k_rep < h_mid ∧ h_mid < dotProduct x_jit x) ∧
      (∀ h_bar : ℝ, Real.cos (θ_rep + θ_jit) < h_bar → h_bar ≤ Real.cos θ_jit →
        h_bar ≤ dotProduct x_jit x ∧ dotProduct x_jit k_rep < h_bar)) ∧
    -- (b) Finite-Budget Duplicate Hub Hoarding & Rare-Pattern Starvation (d431 D3)
    ((∀ M K_hub d K_rare : ℕ,
        depletePasses M K_hub d = M - min M (K_hub * d) ∧
        depletePasses M K_hub d = rareRemainingCap M K_hub d ∧
        distinctHubsAccommodated M K_hub d = min K_hub (hubRegistersUsed M K_hub d) ∧
        (1 ≤ d → distinctHubsAccommodated M K_hub d = min M K_hub) ∧
        rareAccommodated M K_hub d K_rare + rareStarved M K_hub d K_rare = K_rare ∧
        rareStarved M K_hub d K_rare = min K_rare (K_hub * d + K_rare - M)) ∧
     (∀ M K_hub K_rare d_hoard : ℕ,
        0 < K_rare → 2 ≤ d_hoard →
        K_hub + K_rare ≤ M → M < K_hub * d_hoard + K_rare →
        0 < K_hub ∧
        -- Round-robin pass 1 stores all K_hub distinct hubs; passes 2..d_hoard starve rares
        distinctHubsAccommodated M K_hub d_hoard = K_hub ∧
        rareStarved M K_hub d_hoard K_rare = min K_rare (K_hub * d_hoard + K_rare - M) ∧
        0 < rareStarved M K_hub d_hoard K_rare ∧
        rareAccommodated M K_hub d_hoard K_rare < K_rare ∧
        -- Aligned / symmetric (d = 1): exact K_hub hub registers, all K_rare rares accommodated
        hubRegistersUsed M K_hub 1 = K_hub ∧
        distinctHubsAccommodated M K_hub 1 = K_hub ∧
        rareAccommodated M K_hub 1 K_rare = K_rare ∧
        rareStarved M K_hub 1 K_rare = 0 ∧
        rareRecallRate M K_hub 1 K_rare = 1 ∧
        totalPatternRecallRate M K_hub 1 K_rare = 1 ∧
        -- Strict recall rate separation & exact deficit formulas
        rareRecallRate M K_hub d_hoard K_rare < rareRecallRate M K_hub 1 K_rare ∧
        totalPatternRecallRate M K_hub d_hoard K_rare < totalPatternRecallRate M K_hub 1 K_rare ∧
        rareRecallRate M K_hub 1 K_rare - rareRecallRate M K_hub d_hoard K_rare
          = (rareStarved M K_hub d_hoard K_rare : ℝ) / (K_rare : ℝ) ∧
        totalPatternRecallRate M K_hub 1 K_rare - totalPatternRecallRate M K_hub d_hoard K_rare
          = (rareStarved M K_hub d_hoard K_rare : ℝ) / ((K_hub + K_rare : ℕ) : ℝ))) ∧
    -- (c) Shared Symmetric SPD Metric Pullback Cure (W = G^{-1/2}) & loheRHS / MotherPrimitive Rooting
    ((∀ {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ), G.PosDef →
        (∀ x : Fin D → ℝ, x ≠ 0 →
          mahalCos G x x = 1 ∧
          ∀ W : Matrix (Fin D) (Fin D) ℝ, Wᵀ * W = G⁻¹ →
            unitCos (W *ᵥ x) (W *ᵥ x) = 1) ∧
        (∀ x x_jit : Fin D → ℝ, mahalNorm G x = 1 → mahalNorm G x_jit = 1 →
          mahalNormSq G (x_jit - x) = 2 * (1 - mahalCos G x_jit x) ∧
          mahalBondEnergy G x x = -1 ∧
          mahalBondEnergy G x_jit x = -mahalCos G x_jit x ∧
          mahalBondEnergy G x_jit x - mahalBondEnergy G x x
            = (1 / 2 : ℝ) * mahalNormSq G (x_jit - x) ∧
          (∀ W : Matrix (Fin D) (Fin D) ℝ, Wᵀ * W = G⁻¹ →
            unitCos (W *ᵥ x_jit) (W *ᵥ x) = mahalCos G x_jit x ∧
            euclidNorm (W *ᵥ (x_jit - x)) ^ 2 = mahalNormSq G (x_jit - x)) ∧
          (∀ h_bar : ℝ,
            h_bar ≤ mahalCos G x_jit x ↔ mahalNormSq G (x_jit - x) ≤ 2 * (1 - h_bar)))) ∧
     (∀ {D : ℕ} (P_dom : Matrix (Fin D) (Fin D) ℝ), IsOrthProj P_dom →
        ∀ (q : Fin D → ℝ), dotProduct q q = 1 → P_dom *ᵥ q ≠ 0 → (1 - P_dom) *ᵥ q ≠ 0 →
        let a := euclidNorm (P_dom *ᵥ q)
        let b := euclidNorm ((1 - P_dom) *ᵥ q)
        (∀ κ : ℝ, 0 < κ →
          let G := twoSubspaceBath κ 1 P_dom
          let W := twoSubspaceInvSqrt κ 1 P_dom
          G = 1 + (κ - 1) • P_dom ∧
          G.PosDef ∧ Wᵀ = W ∧ W.PosDef ∧ W * W = G⁻¹ ∧
          mahalCos G q q = 1 ∧ unitCos (W *ᵥ q) (W *ᵥ q) = 1 ∧
          (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
            mahalCos G z_a q = dotProduct z_a q / Real.sqrt (a ^ 2 + κ * b ^ 2) ∧
            mahalCos G z_a q < mahalCos G q q ∧
            (1 < κ →
              |mahalCos G z_a q| = |dotProduct z_a q| / Real.sqrt (1 + (κ - 1) * b ^ 2) ∧
              (dotProduct z_a q ≠ 0 → |mahalCos G z_a q| < |dotProduct z_a q|)))) ∧
        (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
          (∀ κ₁ κ₂ : ℝ, 1 < κ₁ → κ₁ < κ₂ → dotProduct z_a q ≠ 0 →
            |mahalCos (twoSubspaceBath κ₂ 1 P_dom) z_a q|
              < |mahalCos (twoSubspaceBath κ₁ 1 P_dom) z_a q|) ∧
          Filter.Tendsto (fun κ : ℝ => mahalCos (twoSubspaceBath κ 1 P_dom) z_a q)
            Filter.atTop (nhds 0))) ∧
     (∀ (k x : ℍ), ‖k‖ = 1 → ‖x‖ = 1 →
        loheRHS k (-k) = 0 ∧
        inner ℝ (loheRHS k (-x)) k = 0 ∧
        ‖loheRHS k (-x)‖ ^ 2 = 1 - (inner ℝ k x) ^ 2 ∧
        (loheRHS k (-x) ≠ 0 ↔ |inner ℝ k x| < 1) ∧
        (|inner ℝ k x| < 1 → 0 < ‖loheRHS k (-x)‖ ^ 2 ∧ loheRHS k (-x) ≠ 0) ∧
        HasGradientAt (fun q : ℍ => -inner ℝ q x) (-x) k ∧
        InnerProductSpace.IsConstrainedGradientFor (fun q : ℍ => -inner ℝ q x) k (-loheRHS k (-x)) ∧
        (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor (fun q : ℍ => -inner ℝ q x) k t →
          -t = loheRHS k (-x))) ∧
     (∀ (x u : ℍ) (θ_rep θ_jit : ℝ), ‖x‖ = 1 → ‖u‖ = 1 → inner ℝ x u = 0 →
        let k_rep := quatSphereArc x u θ_rep
        let x_jit := quatSphereArc x u (-θ_jit)
        ‖k_rep‖ = 1 ∧ ‖x_jit‖ = 1 ∧
        loheRHS x (-x) = 0 ∧
        ‖loheRHS k_rep (-x)‖ ^ 2 = (Real.sin θ_rep) ^ 2 ∧
        ‖loheRHS k_rep (-x_jit)‖ ^ 2 = (Real.sin (θ_rep + θ_jit)) ^ 2 ∧
        ‖loheRHS x (-x_jit)‖ ^ 2 = (Real.sin θ_jit) ^ 2 ∧
        (0 < θ_rep → θ_rep < Real.pi →
          0 < ‖loheRHS k_rep (-x)‖ ^ 2 ∧ loheRHS k_rep (-x) ≠ 0))) := by
  refine ⟨?_, ⟨?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩⟩
  · -- (a) Asymmetric Self-Alienation & Familiarity-Gate Miss
    intro D x u θ_rep θ_jit hx hu hxu hθ_rep hθ_jit hsum_le
    dsimp only
    set k_rep := sphereArc x u θ_rep
    set x_jit := sphereArc x u (-θ_jit)
    have hk_unit : dotProduct k_rep k_rep = 1 := by
      rw [sphereArc_dot hx hu hxu, sub_self, Real.cos_zero]
    have hxjit_unit : dotProduct x_jit x_jit = 1 := by
      rw [sphereArc_dot hx hu hxu, sub_self, Real.cos_zero]
    have hxk : dotProduct x k_rep = Real.cos θ_rep := by
      conv_lhs => rw [← sphereArc_zero x u]
      rw [sphereArc_dot hx hu hxu, zero_sub, Real.cos_neg]
    have hxk_lt : dotProduct x k_rep < dotProduct x x := by
      rw [hxk, hx, ← Real.cos_zero]
      exact Real.cos_lt_cos_of_nonneg_of_le_pi le_rfl (by linarith) hθ_rep
    have hxjit_x : dotProduct x_jit x = Real.cos θ_jit := by
      conv_lhs => rw [← sphereArc_zero x u]
      rw [sphereArc_dot hx hu hxu, sub_zero, Real.cos_neg]
    have hxjit_k : dotProduct x_jit k_rep = Real.cos (θ_rep + θ_jit) := by
      rw [sphereArc_dot hx hu hxu]
      have hneg : -θ_jit - θ_rep = -(θ_rep + θ_jit) := by ring
      rw [hneg, Real.cos_neg]
    have hcos_lt : Real.cos (θ_rep + θ_jit) < Real.cos θ_jit :=
      Real.cos_lt_cos_of_nonneg_of_le_pi hθ_jit hsum_le (by linarith)
    have hdot_lt : dotProduct x_jit k_rep < dotProduct x_jit x := by
      rw [hxjit_k, hxjit_x]
      exact hcos_lt
    have hE_x : familiarityBondEnergy x_jit x = -Real.cos θ_jit := by
      rw [familiarityBondEnergy_eq_neg_dot, hxjit_x]
    have hE_k : familiarityBondEnergy x_jit k_rep = -Real.cos (θ_rep + θ_jit) := by
      rw [familiarityBondEnergy_eq_neg_dot, hxjit_k]
    have hE_lt : familiarityBondEnergy x_jit x < familiarityBondEnergy x_jit k_rep := by
      rw [hE_x, hE_k]; linarith
    refine ⟨hk_unit, hxjit_unit, hxk, hxk_lt, hxjit_x, hxjit_k, hdot_lt,
      hE_x, hE_k, hE_lt, ⟨by rw [hxjit_k]; linarith, by rw [hxjit_x]; linarith⟩, ?_⟩
    intro h_bar hgt hle
    exact ⟨by rw [hxjit_x]; exact hle, by rw [hxjit_k]; exact hgt⟩
  · -- (b1) Unconditional round-robin pass depletion & starvation identities
    intro M K_hub d K_rare
    have hrr := roundRobinHubAlloc_eq M K_hub d
    refine ⟨hrr.1, by rw [hrr.1]; rfl, distinctHubsAccommodated_eq_min_used M K_hub d, ?_, ?_,
      rareStarved_closed_form M K_hub d K_rare⟩
    · intro hd1
      have hne0 : d ≠ 0 := by omega
      rw [hrr.2, if_neg hne0]
    · unfold rareStarved rareAccommodated rareRemainingCap hubRegistersUsed
      omega
  · -- (b2) Finite-budget round-robin duplicate hub hoarding vs aligned/symmetric starvation separation
    intro M K_hub K_rare d_hoard hKr_pos hd_hoard hfit hover
    have hKh_pos : 0 < K_hub := by
      by_contra h0
      have hKh0 : K_hub = 0 := by omega
      subst hKh0
      omega
    have hdist_hoard : distinctHubsAccommodated M K_hub d_hoard = K_hub := by
      rw [(roundRobinHubAlloc_eq M K_hub d_hoard).2, if_neg (by omega)]
      omega
    have hdist_1 : distinctHubsAccommodated M K_hub 1 = K_hub := by
      rw [(roundRobinHubAlloc_eq M K_hub 1).2, if_neg (by omega)]
      omega
    have hstarv_eq : rareStarved M K_hub d_hoard K_rare = min K_rare (K_hub * d_hoard + K_rare - M) :=
      rareStarved_closed_form M K_hub d_hoard K_rare
    have hstarv_pos : 0 < rareStarved M K_hub d_hoard K_rare := by
      rw [hstarv_eq]
      omega
    have hacc_lt : rareAccommodated M K_hub d_hoard K_rare < K_rare := by
      unfold rareStarved at hstarv_pos
      omega
    have hhub1 : hubRegistersUsed M K_hub 1 = K_hub := by
      unfold hubRegistersUsed; omega
    have hacc1 : rareAccommodated M K_hub 1 K_rare = K_rare := by
      unfold rareAccommodated rareRemainingCap hubRegistersUsed; omega
    have hstarv1 : rareStarved M K_hub 1 K_rare = 0 := by
      unfold rareStarved; rw [hacc1]; omega
    have hKr_real_pos : (0 : ℝ) < (K_rare : ℝ) := by exact_mod_cast hKr_pos
    have htot_real_pos : (0 : ℝ) < ((K_hub + K_rare : ℕ) : ℝ) := by
      have : 0 < K_hub + K_rare := by omega
      exact_mod_cast this
    have hrr1 : rareRecallRate M K_hub 1 K_rare = 1 := by
      unfold rareRecallRate
      rw [hacc1, div_self hKr_real_pos.ne']
    have htr1 : totalPatternRecallRate M K_hub 1 K_rare = 1 := by
      unfold totalPatternRecallRate
      rw [hdist_1, hacc1, div_self htot_real_pos.ne']
    have hacc_add_starv : rareAccommodated M K_hub d_hoard K_rare + rareStarved M K_hub d_hoard K_rare
        = K_rare := by
      unfold rareStarved rareAccommodated rareRemainingCap hubRegistersUsed; omega
    have hacc_cast : (rareAccommodated M K_hub d_hoard K_rare : ℝ)
        = (K_rare : ℝ) - (rareStarved M K_hub d_hoard K_rare : ℝ) := by
      have hcast : ((rareAccommodated M K_hub d_hoard K_rare + rareStarved M K_hub d_hoard K_rare : ℕ) : ℝ)
          = (K_rare : ℝ) := by exact_mod_cast hacc_add_starv
      push_cast at hcast
      linarith
    have hstarv_real_pos : (0 : ℝ) < (rareStarved M K_hub d_hoard K_rare : ℝ) := by
      exact_mod_cast hstarv_pos
    have hrr_diff : rareRecallRate M K_hub 1 K_rare - rareRecallRate M K_hub d_hoard K_rare
        = (rareStarved M K_hub d_hoard K_rare : ℝ) / (K_rare : ℝ) := by
      rw [hrr1]
      unfold rareRecallRate
      rw [hacc_cast]
      field_simp [hKr_real_pos.ne']
      ring
    have htr_diff : totalPatternRecallRate M K_hub 1 K_rare - totalPatternRecallRate M K_hub d_hoard K_rare
        = (rareStarved M K_hub d_hoard K_rare : ℝ) / ((K_hub + K_rare : ℕ) : ℝ) := by
      rw [htr1]
      unfold totalPatternRecallRate
      rw [hdist_hoard]
      push_cast
      rw [hacc_cast]
      have hne : (K_hub : ℝ) + (K_rare : ℝ) ≠ 0 := by positivity
      field_simp [hne]
      ring
    have hrr_lt : rareRecallRate M K_hub d_hoard K_rare < rareRecallRate M K_hub 1 K_rare := by
      have hpos : 0 < (rareStarved M K_hub d_hoard K_rare : ℝ) / (K_rare : ℝ) :=
        div_pos hstarv_real_pos hKr_real_pos
      linarith
    have htr_lt : totalPatternRecallRate M K_hub d_hoard K_rare < totalPatternRecallRate M K_hub 1 K_rare := by
      have hpos : 0 < (rareStarved M K_hub d_hoard K_rare : ℝ) / ((K_hub + K_rare : ℕ) : ℝ) :=
        div_pos hstarv_real_pos htot_real_pos
      linarith
    exact ⟨hKh_pos, hdist_hoard, hstarv_eq, hstarv_pos, hacc_lt, hhub1, hdist_1, hacc1, hstarv1,
      hrr1, htr1, hrr_lt, htr_lt, hrr_diff, htr_diff⟩
  · -- (c1) General G.PosDef symmetric self-retrieval invariance & G⁻¹-sphere jitter preservation
    intro D G hG
    have hup := asymmetric_whitening_metric_collapse_and_symmetric_rescue.2.1 G hG
    refine ⟨?_, ?_⟩
    · intro x hx
      have hself : mahalCos G x x = 1 := by
        have h := (hup.2.2 x x hx hx).2.2.2.2.1 1 one_pos
        simpa using h
      refine ⟨hself, fun W hW => ?_⟩
      rw [(hup.2.1 W hW x x).2.2, hself]
    · intro x x_jit hx_norm hxjit_norm
      have hx_sq : mahalNormSq G x = 1 := mahalNormSq_eq_one_of_mahalNorm_eq_one hx_norm
      have hxjit_sq : mahalNormSq G x_jit = 1 := mahalNormSq_eq_one_of_mahalNorm_eq_one hxjit_norm
      have hcos_eq : mahalCos G x_jit x = mahalInner G x_jit x := by
        unfold mahalCos
        rw [hxjit_norm, hx_norm, mul_one, div_one]
      have hchord : mahalNormSq G (x_jit - x) = 2 * (1 - mahalCos G x_jit x) := by
        rw [mahalNormSq_sub_eq hG x_jit x, hxjit_sq, hx_sq, hcos_eq]
        ring
      have hExx : mahalBondEnergy G x x = -1 := by
        rw [mahalBondEnergy_eq_neg_mahalInner]
        change -mahalNormSq G x = -1
        rw [hx_sq]
      have hExj : mahalBondEnergy G x_jit x = -mahalCos G x_jit x := by
        rw [mahalBondEnergy_eq_neg_mahalInner, hcos_eq]
      have hEdiff : mahalBondEnergy G x_jit x - mahalBondEnergy G x x
          = (1 / 2 : ℝ) * mahalNormSq G (x_jit - x) := by
        rw [hExj, hExx, hchord]; ring
      refine ⟨hchord, hExx, hExj, hEdiff, ?_, ?_⟩
      · intro W hW
        refine ⟨(hup.2.1 W hW x_jit x).2.2, ?_⟩
        rw [euclidNorm_sq, (hup.2.1 W hW (x_jit - x) (x_jit - x)).1]
        rfl
      · intro h_bar
        rw [hchord]
        constructor <;> intro h <;> linarith
  · -- (c2) Simultaneous cross-cluster hub suppression on G(κ) = I + (κ - 1) P_dom
    intro D P_dom hP q hq hq_dom hq_sub
    dsimp only
    set a := euclidNorm (P_dom *ᵥ q)
    set b := euclidNorm ((1 - P_dom) *ᵥ q)
    have hup_b := asymmetric_whitening_metric_collapse_and_symmetric_rescue.2.2.1 hP one_pos q hq hq_dom hq_sub
    have hb_pos : 0 < b := by
      unfold b euclidNorm
      rw [Real.sqrt_pos]
      exact (dotProduct_self_pos_iff_local _).mpr hq_sub
    refine ⟨?_, ?_⟩
    · intro κ hκ
      have hup_a := asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hκ one_pos
      have hup_k := hup_b.1 hκ
      have hκ_div : κ / (1 : ℝ) = κ := div_one κ
      refine ⟨twoSubspaceBath_kappa_one_eq κ P_dom, hup_a.1, hup_a.2.2.1, hup_a.2.2.2.1,
        hup_a.2.2.2.2.1, hup_k.2.1, hup_k.1, ?_⟩
      intro z_a hza_dom hza_unit
      have hza := hup_k.2.2.1 z_a hza_dom hza_unit
      refine ⟨by simpa [hκ_div] using hza.2.1, hza.2.2.1, fun hκ1 => ?_⟩
      simpa [hκ_div] using hza.2.2.2 hκ1
    · intro z_a hza_dom hza_unit
      refine ⟨?_, hup_b.2.1 z_a hza_dom hza_unit⟩
      intro κ₁ κ₂ hκ₁ hκ12 hc_ne
      have h1 := ((hup_b.1 (by linarith : 0 < κ₁)).2.2.1 z_a hza_dom hza_unit).2.2.2 hκ₁
      have h2 := ((hup_b.1 (by linarith : 0 < κ₂)).2.2.1 z_a hza_dom hza_unit).2.2.2 (by linarith)
      have hκ1_div : κ₁ / (1 : ℝ) = κ₁ := div_one κ₁
      have hκ2_div : κ₂ / (1 : ℝ) = κ₂ := div_one κ₂
      rw [h1.1, h2.1, hκ1_div, hκ2_div]
      have hden1_pos : 0 < 1 + (κ₁ - 1) * b ^ 2 := by nlinarith [sq_pos_of_pos hb_pos]
      have hden_lt : 1 + (κ₁ - 1) * b ^ 2 < 1 + (κ₂ - 1) * b ^ 2 := by
        nlinarith [sq_pos_of_pos hb_pos]
      have hsq_lt : Real.sqrt (1 + (κ₁ - 1) * b ^ 2) < Real.sqrt (1 + (κ₂ - 1) * b ^ 2) :=
        Real.sqrt_lt_sqrt (le_of_lt hden1_pos) hden_lt
      exact div_lt_div_of_pos_left (abs_pos.mpr hc_ne) (Real.sqrt_pos.mpr hden1_pos) hsq_lt
  · -- (c3) Genuine loheRHS Spine rooting on S³ ⊂ ℍ ≅ SU(2)
    intro k x hk hx
    have hkk : inner ℝ k k = 1 := by rw [real_inner_self_eq_norm_sq, hk]; norm_num
    have htan : inner ℝ (loheRHS k (-x)) k = 0 := by
      rw [loheRHS_eq_neg_tangentProj hkk, inner_neg_left, tangentProj_tangent k (-x) hkk, neg_zero]
    have hnsq : ‖loheRHS k (-x)‖ ^ 2 = 1 - (inner ℝ k x) ^ 2 := loheRHS_neg_norm_sq hk hx
    have hnz_iff : loheRHS k (-x) ≠ 0 ↔ |inner ℝ k x| < 1 := by
      have h1 : loheRHS k (-x) ≠ 0 ↔ 0 < ‖loheRHS k (-x)‖ ^ 2 := by
        constructor
        · intro hne; exact sq_pos_of_pos (norm_pos_iff.mpr hne)
        · intro hpos h0; rw [h0, norm_zero] at hpos; norm_num at hpos
      rw [h1, hnsq]
      have habs : 0 < 1 - (inner ℝ k x) ^ 2 ↔ |inner ℝ k x| < 1 := by
        rw [sub_pos, ← sq_abs]
        constructor
        · intro h; nlinarith [abs_nonneg (inner ℝ k x)]
        · intro h; nlinarith [abs_nonneg (inner ℝ k x)]
      exact habs
    have hgrad : HasGradientAt (fun q : ℍ => -inner ℝ q x) (-x) k := negInner_hasGradientAt x k
    have hcg_proj : InnerProductSpace.IsConstrainedGradientFor (fun q : ℍ => -inner ℝ q x) k
        (InnerProductSpace.projTangent k (-x)) :=
      InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere hk hgrad
    have hproj_eq : InnerProductSpace.projTangent k (-x) = -loheRHS k (-x) := by
      rw [loheRHS_eq_neg_tangentProj hkk, neg_neg, tangentProj_eq_projTangent]
    have hcg_lohe : InnerProductSpace.IsConstrainedGradientFor (fun q : ℍ => -inner ℝ q x) k
        (-loheRHS k (-x)) := hproj_eq ▸ hcg_proj
    refine ⟨loheRHS_aligned_neg_eq_zero hk, htan, hnsq, hnz_iff, ?_, hgrad, hcg_lohe, ?_⟩
    · intro hlt1
      have hne := hnz_iff.mpr hlt1
      exact ⟨sq_pos_of_pos (norm_pos_iff.mpr hne), hne⟩
    · intro t ht
      have ht_cg : InnerProductSpace.IsConstrainedGradient k (-x) t := by
        refine ⟨ht.1, fun v hv => ?_⟩
        rw [ht.2 v hv, hgrad.hasFDerivAt.fderiv, InnerProductSpace.toDual_apply_apply]
      exact (lohe_rhs_eq_induced_metric_gradient hk ht_cg).symm
  · -- (c4) Geodesic quaternion repulsion torque
    intro x u θ_rep θ_jit hx hu hxu
    dsimp only
    set k_rep := quatSphereArc x u θ_rep
    set x_jit := quatSphereArc x u (-θ_jit)
    have hk_norm : ‖k_rep‖ = 1 := norm_quatSphereArc hx hu hxu θ_rep
    have hxjit_norm : ‖x_jit‖ = 1 := norm_quatSphereArc hx hu hxu (-θ_jit)
    have hx_eq0 : quatSphereArc x u 0 = x := by unfold quatSphereArc; simp
    have hkx : inner ℝ k_rep x = Real.cos θ_rep := by
      conv_lhs => rw [← hx_eq0]
      rw [inner_quatSphereArc hx hu hxu, sub_zero]
    have hkxj : inner ℝ k_rep x_jit = Real.cos (θ_rep + θ_jit) := by
      rw [inner_quatSphereArc hx hu hxu]
      congr 1; ring
    have hxxj : inner ℝ x x_jit = Real.cos θ_jit := by
      conv_lhs => rw [← hx_eq0]
      rw [inner_quatSphereArc hx hu hxu]
      have : (0 : ℝ) - (-θ_jit) = θ_jit := by ring
      rw [this]
    have hsq_rep : ‖loheRHS k_rep (-x)‖ ^ 2 = (Real.sin θ_rep) ^ 2 := by
      rw [loheRHS_neg_norm_sq hk_norm hx, hkx]
      linarith [Real.cos_sq_add_sin_sq θ_rep]
    have hsq_rep_jit : ‖loheRHS k_rep (-x_jit)‖ ^ 2 = (Real.sin (θ_rep + θ_jit)) ^ 2 := by
      rw [loheRHS_neg_norm_sq hk_norm hxjit_norm, hkxj]
      linarith [Real.cos_sq_add_sin_sq (θ_rep + θ_jit)]
    have hsq_x_jit : ‖loheRHS x (-x_jit)‖ ^ 2 = (Real.sin θ_jit) ^ 2 := by
      rw [loheRHS_neg_norm_sq hx hxjit_norm, hxxj]
      linarith [Real.cos_sq_add_sin_sq θ_jit]
    refine ⟨hk_norm, hxjit_norm, loheRHS_aligned_neg_eq_zero hx, hsq_rep, hsq_rep_jit, hsq_x_jit, ?_⟩
    intro h0 hpi
    have hsin_pos : 0 < Real.sin θ_rep := Real.sin_pos_of_pos_of_lt_pi h0 hpi
    have hpos : 0 < ‖loheRHS k_rep (-x)‖ ^ 2 := by
      rw [hsq_rep]; exact sq_pos_of_pos hsin_pos
    refine ⟨hpos, fun hzero => ?_⟩
    rw [hzero, norm_zero] at hpos
    norm_num at hpos

end SelfAlienationAndHoarding

/-! ============================================================================
    SECTION 2 — THEOREM 2: SUBSPACE-FACTORED COMMIT-SLOT RETENTION, FILLER
    TRANSPARENCY & CONTINUOUS-TIME `loheRHS` INNER FIBER FLOW
    ============================================================================ -/

section SubspaceFactoredCommitSlot

/-! ### Part (a) Definitions: Discrete FIFO Bank & Continuous Single-Slot EMA -/

/-- Single FIFO write of key `k` into a finite bank of capacity `M` (stored newest-at-head;
evicts the oldest entry whenever pushing would exceed `M`). -/
def fifoPush {α : Type*} (M : ℕ) (bank : List α) (k : α) : List α :=
  (k :: bank).take M

/-- Sequential chronological FIFO ingestion of keys `[k₀, k₁, ..., k_{n-1}]` into `bank`. -/
def fifoWriteAll {α : Type*} (M : ℕ) (bank : List α) : List α → List α
  | [] => bank
  | k :: rest => fifoWriteAll M (fifoPush M bank k) rest

/-- Number of keys from `targets` surviving in `bank`. -/
def survivingTargets {α : Type*} [DecidableEq α] (targets bank : List α) : ℕ :=
  (targets.filter (fun x => decide (x ∈ bank))).length

/-- Single-slot contractive EMA state update `s_{t+1} = (1 - lam) • s_t + lam • d_t`. -/
def emaSingleSlot {D : ℕ} (lam : ℝ) (s₀ : Fin D → ℝ) (d : ℕ → Fin D → ℝ) : ℕ → Fin D → ℝ
  | 0 => s₀
  | t + 1 => (1 - lam) • emaSingleSlot lam s₀ d t + lam • d t

/-! ### Part (b) Definitions: `I_outer ⊕ Q_in` Commit-Slot Operators & `S³ ⊂ ℍ` Fiber Flow -/

/-- Outer-slot projection `Fin (d_out + d_in) → Fin d_out` (reusing `outerSlot`). -/
abbrev outerProj {d_out d_in : ℕ} (z : Fin (d_out + d_in) → ℝ) : Fin d_out → ℝ :=
  outerSlot z

/-- Inner-slot projection `Fin (d_out + d_in) → Fin d_in` (reusing `innerSlot`). -/
abbrev innerProj {d_out d_in : ℕ} (z : Fin (d_out + d_in) → ℝ) : Fin d_in → ℝ :=
  innerSlot z

/-- Commit-slot block-diagonal operator `I_outer ⊕ Q_in` on `Fin (d_out + d_in)` acting as
identity on `Fin d_out` and `Q_in` on `Fin d_in` (reusing `innerSlotLift`). -/
def commitBlockOp {d_out d_in : ℕ} (Q_in : Matrix (Fin d_in) (Fin d_in) ℝ) :
    Matrix (Fin (d_out + d_in)) (Fin (d_out + d_in)) ℝ :=
  innerSlotLift (D_out := d_out) Q_in

/-- Iterated joint trajectory under inner-slot operator sequence `Q` lifted via `commitBlockOp`:
`z_{t+1} = (I_outer ⊕ Q t) *ᵥ z_t`. -/
def iterBlockOp {d_out d_in : ℕ} (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) :
    ℕ → (Fin (d_out + d_in) → ℝ) → (Fin (d_out + d_in) → ℝ)
  | 0, z => z
  | t + 1, z => commitBlockOp (d_out := d_out) (Q t) *ᵥ iterBlockOp Q t z

/-- Outer-slot `MotherPrimitive.motherEnergy` probe energy on `procrustesBondCoupling`:
evaluates `-⟨concatVec p_out 0, z⟩ = -⟨p_out, outerProj z⟩`. -/
noncomputable def outerProbeEnergy {d_out d_in : ℕ} (p_out : Fin d_out → ℝ)
    (z : Fin (d_out + d_in) → ℝ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (1 : Matrix (Fin (d_out + d_in)) (Fin (d_out + d_in)) ℝ))
    ![embedRectToComplex (colVec (concatVec p_out (0 : Fin d_in → ℝ))),
      embedRectToComplex (colVec z)]

/-- Joint-slot `MotherPrimitive.motherEnergy` probe energy against arbitrary joint probe `p`. -/
noncomputable def jointProbeEnergy {D : ℕ} (p z : Fin D → ℝ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (1 : Matrix (Fin D) (Fin D) ℝ))
    ![embedRectToComplex (colVec p), embedRectToComplex (colVec z)]

/-- Coordinate vector `![q.re, q.imI, q.imJ, q.imK] : Fin 4 → ℝ` of a quaternion `q : ℍ`. -/
def quatVec (q : ℍ) : Fin 4 → ℝ :=
  ![q.re, q.imI, q.imJ, q.imK]

/-- Reconstruct a quaternion `ℍ` from `Fin 4 → ℝ` coordinates. -/
def vecToQuat (v : Fin 4 → ℝ) : ℍ :=
  ⟨v 0, v 1, v 2, v 3⟩

/-- Inner `S³ ⊂ ℍ` quaternion projection of a joint state `z : Fin (d_out + 4) → ℝ`. -/
def innerQuat {d_out : ℕ} (z : Fin (d_out + 4) → ℝ) : ℍ :=
  vecToQuat (innerProj z)

/-- Explicit `4 × 4` real matrix representation of left quaternion multiplication `q ↦ g * q`
in coordinates `quatVec q = ![q.re, q.imI, q.imJ, q.imK]`. -/
def quatLeftMat (g : ℍ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![g.re, -g.imI, -g.imJ, -g.imK;
     g.imI,  g.re, -g.imK,  g.imJ;
     g.imJ,  g.imK,  g.re, -g.imI;
     g.imK, -g.imJ,  g.imI,  g.re]

/-- Standard imaginary unit `j = ⟨0, 0, 1, 0⟩ : ℍ` (paired with `SpineSU2.qI = ⟨0, 1, 0, 0⟩`). -/
def qJUnit : ℍ := ⟨0, 0, 1, 0⟩

/-- Continuous-time joint `(outer commit slot, inner S³ ⊂ ℍ Lohe fiber)` curve:
holds `h_out : Fin d_out → ℝ` identically constant while driving the inner `d_in = 4` fiber
along the exact continuous-time Lohe oscillator trajectory `oscContQuat p₀ s τ`. -/
noncomputable def jointCommitFiberCurve {d_out : ℕ} (h_out : Fin d_out → ℝ)
    (p₀ s : Fin 4 → ℝ) (τ : ℝ) : Fin (d_out + 4) → ℝ :=
  concatVec h_out (quatVec (oscContQuat p₀ s τ))

/-! ### Private Lemmas for Theorem 2 -/

private lemma list_take_append_take_right {α : Type*} (M : ℕ) (a b : List α) :
    (a ++ b.take M).take M = (a ++ b).take M := by
  rw [List.take_append, List.take_append, List.take_take]
  have hmin : min (M - a.length) M = M - a.length := by omega
  rw [hmin]

private lemma fifoWriteAll_eq_reverse_take {α : Type*} (M : ℕ) (bank xs : List α)
    (hbank : bank.length ≤ M) :
    fifoWriteAll M bank xs = (xs.reverse ++ bank).take M := by
  induction xs generalizing bank with
  | nil =>
    simp [fifoWriteAll, List.take_of_length_le hbank]
  | cons k rest ih =>
    simp only [fifoWriteAll, fifoPush]
    have hlen : ((k :: bank).take M).length ≤ M := by
      simp [List.length_take]
    rw [ih ((k :: bank).take M) hlen, list_take_append_take_right]
    simp [List.reverse_cons, List.append_assoc]

private lemma filter_nodup_subset_length {α : Type*} [DecidableEq α]
    (l s : List α) (hl : l.Nodup) (hs : s.Nodup) (hsub : ∀ x ∈ s, x ∈ l) :
    (l.filter (fun x => decide (x ∈ s))).length = s.length := by
  have hperm : (l.filter (fun x => decide (x ∈ s))).toFinset = s.toFinset := by
    ext x
    simp only [List.mem_toFinset, List.mem_filter, decide_eq_true_eq]
    exact ⟨fun h => h.2, fun hx => ⟨hsub x hx, hx⟩⟩
  have hnd_filt : (l.filter (fun x => decide (x ∈ s))).Nodup := hl.filter _
  calc (l.filter (fun x => decide (x ∈ s))).length
      = (l.filter (fun x => decide (x ∈ s))).toFinset.card := (List.toFinset_card_of_nodup hnd_filt).symm
    _ = s.toFinset.card := by rw [hperm]
    _ = s.length := List.toFinset_card_of_nodup hs

private lemma survivingTargets_fifo_exact {α : Type*} [DecidableEq α]
    (M : ℕ) (targets distractors : List α)
    (ht_nd : targets.Nodup) (hdisj : ∀ x ∈ targets, x ∉ distractors) :
    survivingTargets targets (fifoWriteAll M [] (targets ++ distractors))
      = min targets.length (M - min M distractors.length) := by
  have hbank : fifoWriteAll M [] (targets ++ distractors)
      = distractors.reverse.take M ++ targets.reverse.take (M - distractors.length) := by
    rw [fifoWriteAll_eq_reverse_take M [] (targets ++ distractors) (by simp),
      List.append_nil, List.reverse_append, List.take_append, List.length_reverse]
  set s := targets.reverse.take (M - distractors.length)
  have hfilt_eq :
      targets.filter (fun x => decide (x ∈ fifoWriteAll M [] (targets ++ distractors)))
        = targets.filter (fun x => decide (x ∈ s)) := by
    refine List.filter_congr fun x hx => ?_
    rw [hbank, decide_eq_decide]
    constructor
    · intro hmem
      rcases List.mem_append.mp hmem with hd | hs
      · have hd' : x ∈ distractors.reverse := List.mem_of_mem_take hd
        rw [List.mem_reverse] at hd'
        exact absurd hd' (hdisj x hx)
      · exact hs
    · intro hs
      exact List.mem_append.mpr (Or.inr hs)
  have hs_nd : s.Nodup := (List.nodup_reverse.mpr ht_nd).take
  have hs_sub : ∀ x ∈ s, x ∈ targets := fun x hx =>
    List.mem_reverse.mp (List.mem_of_mem_take hx)
  unfold survivingTargets
  rw [hfilt_eq, filter_nodup_subset_length targets s ht_nd hs_nd hs_sub]
  simp only [s, List.length_take, List.length_reverse]
  omega

private lemma emaSingleSlot_dot_exact {D : ℕ} (lam : ℝ) (s₀ : Fin D → ℝ)
    (d : ℕ → Fin D → ℝ) (horth : ∀ t : ℕ, dotProduct (d t) s₀ = 0) (L : ℕ) :
    dotProduct (emaSingleSlot lam s₀ d L) s₀ = (1 - lam) ^ L * dotProduct s₀ s₀ := by
  induction L with
  | zero => simp [emaSingleSlot]
  | succ t ih =>
    simp only [emaSingleSlot, add_dotProduct, smul_dotProduct, smul_eq_mul, ih, horth t,
      mul_zero, add_zero, pow_succ]
    ring

private lemma concatVec_outer_inner_local {d_out d_in : ℕ} (z : Fin (d_out + d_in) → ℝ) :
    concatVec (outerProj z) (innerProj z) = z := by
  funext i
  simp only [concatVec, outerProj, innerProj, outerSlot, innerSlot]
  by_cases hi : i.val < d_out
  · simp [hi]
  · simp only [hi, ↓reduceDIte]
    congr 1
    ext
    dsimp only
    omega

private lemma outerProj_concat_local {d_out d_in : ℕ} (a : Fin d_out → ℝ) (b : Fin d_in → ℝ) :
    outerProj (concatVec a b) = a := by
  funext i; simp [outerProj, outerSlot, concatVec, i.isLt]

private lemma innerProj_concat_local {d_out d_in : ℕ} (a : Fin d_out → ℝ) (b : Fin d_in → ℝ) :
    innerProj (concatVec a b) = b := by
  funext j
  have hn : ¬ (d_out + j.val < d_out) := by omega
  simp [innerProj, innerSlot, concatVec, hn]

private lemma dotProduct_concat_local2 {d_out d_in : ℕ}
    (a₁ a₂ : Fin d_out → ℝ) (b₁ b₂ : Fin d_in → ℝ) :
    dotProduct (concatVec a₁ b₁) (concatVec a₂ b₂) = dotProduct a₁ a₂ + dotProduct b₁ b₂ := by
  unfold dotProduct
  rw [Fin.sum_univ_add]
  congr 1
  · refine Finset.sum_congr rfl fun a _ => ?_
    simp [concatVec, a.isLt]
  · refine Finset.sum_congr rfl fun b _ => ?_
    have hn : ¬ (d_out + b.val < d_out) := by omega
    simp [concatVec, hn]

private lemma commitBlockOp_one {d_out d_in : ℕ} :
    commitBlockOp (d_out := d_out) (1 : Matrix (Fin d_in) (Fin d_in) ℝ) = 1 := by
  ext i j
  simp only [commitBlockOp, innerSlotLift, blockDiagMat, Matrix.of_apply, Matrix.one_apply]
  by_cases hi : i.val < d_out <;> by_cases hj : j.val < d_out <;> simp only [hi, hj, ↓reduceDIte]
  · by_cases h : i = j
    · subst h; simp
    · have h' : (⟨i.val, hi⟩ : Fin d_out) ≠ ⟨j.val, hj⟩ :=
        fun heq => h (Fin.ext (congrArg (fun x : Fin d_out => x.val) heq))
      simp [h, h']
  · have h : i ≠ j := fun heq => hj (heq ▸ hi)
    simp [h]
  · have h : i ≠ j := fun heq => hi (heq.symm ▸ hj)
    simp [h]
  · by_cases h : i = j
    · subst h; simp
    · have h' : (⟨i.val - d_out, by omega⟩ : Fin d_in) ≠ ⟨j.val - d_out, by omega⟩ := by
        intro heq
        have hv := congrArg (fun x : Fin d_in => x.val) heq
        dsimp only at hv
        exact h (Fin.ext (by omega))
      simp [h, h']

private lemma commitBlockOp_transpose {d_out d_in : ℕ} (Q : Matrix (Fin d_in) (Fin d_in) ℝ) :
    (commitBlockOp (d_out := d_out) Q)ᵀ = commitBlockOp (d_out := d_out) Qᵀ := by
  ext i j
  simp only [Matrix.transpose_apply, commitBlockOp, innerSlotLift, blockDiagMat,
    Matrix.of_apply, Matrix.one_apply]
  by_cases hi : i.val < d_out <;> by_cases hj : j.val < d_out <;> simp [hi, hj, eq_comm]

private lemma commitBlockOp_mul {d_out d_in : ℕ} (Q₁ Q₂ : Matrix (Fin d_in) (Fin d_in) ℝ) :
    commitBlockOp (d_out := d_out) Q₁ * commitBlockOp (d_out := d_out) Q₂
      = commitBlockOp (d_out := d_out) (Q₁ * Q₂) := by
  ext i j
  rw [Matrix.mul_apply, Fin.sum_univ_add]
  simp only [commitBlockOp, innerSlotLift, blockDiagMat, Matrix.of_apply]
  by_cases hi : i.val < d_out <;> by_cases hj : j.val < d_out <;> simp only [hi, hj, ↓reduceDIte]
  · have h1 : (∑ a : Fin d_out,
        (if h : (Fin.castAdd d_in a).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd d_in a).val, h⟩ else 0) *
        (if h : (Fin.castAdd d_in a).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨(Fin.castAdd d_in a).val, h⟩ ⟨j.val, hj⟩ else 0))
        = ((1 : Matrix (Fin d_out) (Fin d_out) ℝ) * (1 : Matrix (Fin d_out) (Fin d_out) ℝ))
            ⟨i.val, hi⟩ ⟨j.val, hj⟩ := by
      rw [Matrix.mul_apply]
      refine Finset.sum_congr rfl fun a _ => ?_
      have ha : (Fin.castAdd d_in a).val < d_out := a.isLt
      simp only [ha, ↓reduceDIte]
      rfl
    have h2 : (∑ b : Fin d_in,
        (if h : (Fin.natAdd d_out b).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.natAdd d_out b).val, h⟩ else 0) *
        (if h : (Fin.natAdd d_out b).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨(Fin.natAdd d_out b).val, h⟩ ⟨j.val, hj⟩ else 0)) = 0 := by
      refine Finset.sum_eq_zero fun b _ => by simp
    rw [h1, h2, add_zero, Matrix.one_mul]
  · have h1 : (∑ a : Fin d_out,
        (if h : (Fin.castAdd d_in a).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd d_in a).val, h⟩ else 0) *
        (if h : (Fin.castAdd d_in a).val < d_out
          then (0 : ℝ) else Q₂ ⟨(Fin.castAdd d_in a).val - d_out, by omega⟩ ⟨j.val - d_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => by simp
    have h2 : (∑ b : Fin d_in,
        (if h : (Fin.natAdd d_out b).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.natAdd d_out b).val, h⟩ else 0) *
        (if h : (Fin.natAdd d_out b).val < d_out
          then (0 : ℝ) else Q₂ ⟨(Fin.natAdd d_out b).val - d_out, by omega⟩ ⟨j.val - d_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun b _ => by simp
    rw [h1, h2, add_zero]
  · have h1 : (∑ a : Fin d_out,
        (if h : (Fin.castAdd d_in a).val < d_out
          then (0 : ℝ) else Q₁ ⟨i.val - d_out, by omega⟩ ⟨(Fin.castAdd d_in a).val - d_out, by omega⟩) *
        (if h : (Fin.castAdd d_in a).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨(Fin.castAdd d_in a).val, h⟩ ⟨j.val, hj⟩ else 0)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => by simp
    have h2 : (∑ b : Fin d_in,
        (if h : (Fin.natAdd d_out b).val < d_out
          then (0 : ℝ) else Q₁ ⟨i.val - d_out, by omega⟩ ⟨(Fin.natAdd d_out b).val - d_out, by omega⟩) *
        (if h : (Fin.natAdd d_out b).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨(Fin.natAdd d_out b).val, h⟩ ⟨j.val, hj⟩ else 0)) = 0 := by
      refine Finset.sum_eq_zero fun b _ => by simp
    rw [h1, h2, add_zero]
  · have h1 : (∑ a : Fin d_out,
        (if h : (Fin.castAdd d_in a).val < d_out
          then (0 : ℝ) else Q₁ ⟨i.val - d_out, by omega⟩ ⟨(Fin.castAdd d_in a).val - d_out, by omega⟩) *
        (if h : (Fin.castAdd d_in a).val < d_out
          then (0 : ℝ) else Q₂ ⟨(Fin.castAdd d_in a).val - d_out, by omega⟩ ⟨j.val - d_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => by simp
    have h2 : (∑ b : Fin d_in,
        (if h : (Fin.natAdd d_out b).val < d_out
          then (0 : ℝ) else Q₁ ⟨i.val - d_out, by omega⟩ ⟨(Fin.natAdd d_out b).val - d_out, by omega⟩) *
        (if h : (Fin.natAdd d_out b).val < d_out
          then (0 : ℝ) else Q₂ ⟨(Fin.natAdd d_out b).val - d_out, by omega⟩ ⟨j.val - d_out, by omega⟩))
        = (Q₁ * Q₂) ⟨i.val - d_out, by omega⟩ ⟨j.val - d_out, by omega⟩ := by
      rw [Matrix.mul_apply]
      refine Finset.sum_congr rfl fun b _ => by simp
    rw [h1, h2, zero_add]

private lemma commitBlockOp_isOrthogonal {d_out d_in : ℕ} {Q : Matrix (Fin d_in) (Fin d_in) ℝ}
    (hQ : IsOrthogonal Q) :
    IsOrthogonal (commitBlockOp (d_out := d_out) Q) := by
  refine ⟨?_, ?_⟩
  · rw [commitBlockOp_transpose, commitBlockOp_mul, hQ.1, commitBlockOp_one]
  · rw [commitBlockOp_transpose, commitBlockOp_mul, hQ.2, commitBlockOp_one]

private lemma commitBlockOp_mulVec_concat {d_out d_in : ℕ} (Q : Matrix (Fin d_in) (Fin d_in) ℝ)
    (a : Fin d_out → ℝ) (b : Fin d_in → ℝ) :
    commitBlockOp (d_out := d_out) Q *ᵥ concatVec a b = concatVec a (Q *ᵥ b) := by
  funext i
  rw [Matrix.mulVec, dotProduct, Fin.sum_univ_add]
  simp only [commitBlockOp, innerSlotLift, blockDiagMat, Matrix.of_apply, concatVec]
  by_cases hi : i.val < d_out
  · simp only [hi, ↓reduceDIte]
    have h1 : (∑ x : Fin d_out,
        (if h : (Fin.castAdd d_in x).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd d_in x).val, h⟩ else 0) *
        (if h : (Fin.castAdd d_in x).val < d_out
          then a ⟨(Fin.castAdd d_in x).val, h⟩ else b ⟨(Fin.castAdd d_in x).val - d_out, by omega⟩))
        = a ⟨i.val, hi⟩ := by
      have hpt : ∀ x : Fin d_out,
          (if h : (Fin.castAdd d_in x).val < d_out
            then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd d_in x).val, h⟩ else 0) *
          (if h : (Fin.castAdd d_in x).val < d_out
            then a ⟨(Fin.castAdd d_in x).val, h⟩ else b ⟨(Fin.castAdd d_in x).val - d_out, by omega⟩)
          = (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ x * a x := fun x => by
        have hx : (Fin.castAdd d_in x).val < d_out := x.isLt
        simp only [hx, ↓reduceDIte]
        rfl
      simp_rw [hpt]
      change ((1 : Matrix (Fin d_out) (Fin d_out) ℝ) *ᵥ a) ⟨i.val, hi⟩ = a ⟨i.val, hi⟩
      rw [Matrix.one_mulVec]
    have h2 : (∑ y : Fin d_in,
        (if h : (Fin.natAdd d_out y).val < d_out
          then (1 : Matrix (Fin d_out) (Fin d_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.natAdd d_out y).val, h⟩ else 0) *
        (if h : (Fin.natAdd d_out y).val < d_out
          then a ⟨(Fin.natAdd d_out y).val, h⟩ else b ⟨(Fin.natAdd d_out y).val - d_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun y _ => by simp
    rw [h1, h2, add_zero]
  · simp only [hi, ↓reduceDIte]
    have h1 : (∑ x : Fin d_out,
        (if h : (Fin.castAdd d_in x).val < d_out
          then (0 : ℝ) else Q ⟨i.val - d_out, by omega⟩ ⟨(Fin.castAdd d_in x).val - d_out, by omega⟩) *
        (if h : (Fin.castAdd d_in x).val < d_out
          then a ⟨(Fin.castAdd d_in x).val, h⟩ else b ⟨(Fin.castAdd d_in x).val - d_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun x _ => by simp
    have h2 : (∑ y : Fin d_in,
        (if h : (Fin.natAdd d_out y).val < d_out
          then (0 : ℝ) else Q ⟨i.val - d_out, by omega⟩ ⟨(Fin.natAdd d_out y).val - d_out, by omega⟩) *
        (if h : (Fin.natAdd d_out y).val < d_out
          then a ⟨(Fin.natAdd d_out y).val, h⟩ else b ⟨(Fin.natAdd d_out y).val - d_out, by omega⟩))
        = (Q *ᵥ b) ⟨i.val - d_out, by omega⟩ := by
      rw [Matrix.mulVec, dotProduct]
      refine Finset.sum_congr rfl fun y _ => by simp
    rw [h1, h2, zero_add]

private lemma iterBlockOp_eq_matChain {d_out d_in : ℕ} (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ)
    (L : ℕ) (z : Fin (d_out + d_in) → ℝ) :
    iterBlockOp (d_out := d_out) Q L z = commitBlockOp (d_out := d_out) (matChain Q L) *ᵥ z := by
  induction L with
  | zero =>
    simp [iterBlockOp, matChain, commitBlockOp_one]
  | succ t ih =>
    simp only [iterBlockOp, matChain, ih, Matrix.mulVec_mulVec, commitBlockOp_mul]

private lemma matChain_isOrthogonal {D : ℕ} (Q : ℕ → Matrix (Fin D) (Fin D) ℝ) (L : ℕ)
    (hQ : ∀ t < L, IsOrthogonal (Q t)) :
    IsOrthogonal (matChain Q L) := by
  induction L with
  | zero => exact ⟨by simp [matChain], by simp [matChain]⟩
  | succ t ih =>
    have ht : IsOrthogonal (Q t) := hQ t (Nat.lt_succ_self t)
    have hprev : IsOrthogonal (matChain Q t) := ih (fun k hk => hQ k (Nat.lt_succ_of_lt hk))
    simp only [matChain]
    refine ⟨?_, ?_⟩
    · rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (Q t)ᵀ, ht.1,
        Matrix.one_mul, hprev.1]
    · rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (matChain Q t), hprev.2,
        Matrix.one_mul, ht.2]

private lemma orthogonal_preserves_dotProduct {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ}
    (hM : IsOrthogonal M) (x y : Fin D → ℝ) :
    dotProduct (M *ᵥ x) (M *ᵥ y) = dotProduct x y := by
  rw [← dotProduct_mulVec_transpose_left_local M x (M *ᵥ y), Matrix.mulVec_mulVec, hM.1,
    Matrix.one_mulVec]

private lemma outerProbeEnergy_eq_neg_dot {d_out d_in : ℕ} (p_out : Fin d_out → ℝ)
    (z : Fin (d_out + d_in) → ℝ) :
    outerProbeEnergy p_out z = -dotProduct p_out (outerProj z) := by
  unfold outerProbeEnergy
  rw [motherEnergy_colVec_eq_local z (concatVec p_out 0) 1, Matrix.one_mulVec]
  conv_lhs => rw [← concatVec_outer_inner_local z]
  rw [dotProduct_concat_local2, zero_dotProduct, add_zero]

private lemma quatLeftMat_one : quatLeftMat (1 : ℍ) = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [quatLeftMat]

private lemma quatLeftMat_transpose (g : ℍ) :
    (quatLeftMat g)ᵀ = quatLeftMat (star g) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [quatLeftMat]

private lemma quatLeftMat_mul (g₁ g₂ : ℍ) :
    quatLeftMat (g₁ * g₂) = quatLeftMat g₁ * quatLeftMat g₂ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    (simp [quatLeftMat, Matrix.mul_apply, Fin.sum_univ_four]; ring)

private lemma quatLeftMat_mulVec_quatVec (g q : ℍ) :
    quatLeftMat g *ᵥ quatVec q = quatVec (g * q) := by
  ext i
  fin_cases i <;>
    (simp [quatLeftMat, quatVec, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; ring)

private lemma quatLeftMat_det (g : ℍ) :
    (quatLeftMat g).det = (g.re ^ 2 + g.imI ^ 2 + g.imJ ^ 2 + g.imK ^ 2) ^ 2 := by
  rw [Matrix.det_succ_row_zero, Fin.sum_univ_four]
  have h0 : ((quatLeftMat g).submatrix Fin.succ (Fin.succAbove 0)).det
      = g.re * (g.re ^ 2 + g.imI ^ 2 + g.imJ ^ 2 + g.imK ^ 2) := by
    rw [Matrix.det_fin_three]
    simp [quatLeftMat]
    ring
  have h1 : ((quatLeftMat g).submatrix Fin.succ (Fin.succAbove 1)).det
      = g.imI * (g.re ^ 2 + g.imI ^ 2 + g.imJ ^ 2 + g.imK ^ 2) := by
    rw [Matrix.det_fin_three]
    simp [quatLeftMat, Fin.succAbove]
    ring
  have h2 : ((quatLeftMat g).submatrix Fin.succ (Fin.succAbove 2)).det
      = -(g.imJ * (g.re ^ 2 + g.imI ^ 2 + g.imJ ^ 2 + g.imK ^ 2)) := by
    rw [Matrix.det_fin_three]
    simp [quatLeftMat, Fin.succAbove]
    ring
  have h3 : ((quatLeftMat g).submatrix Fin.succ (Fin.succAbove 3)).det
      = g.imK * (g.re ^ 2 + g.imI ^ 2 + g.imJ ^ 2 + g.imK ^ 2) := by
    rw [Matrix.det_fin_three]
    simp [quatLeftMat, Fin.succAbove]
    ring
  rw [h0, h1, h2, h3]
  simp [quatLeftMat]
  ring

private lemma quatLeftMat_isOrthogonal_and_det {g : ℍ} (hg : ‖g‖ = 1) :
    IsOrthogonal (quatLeftMat g) ∧ (quatLeftMat g).det = 1 := by
  have hns : Quaternion.normSq g = 1 := by
    rw [← Quaternion.inner_self, real_inner_self_eq_norm_sq, hg]; norm_num
  have hgs : g * star g = 1 := by
    rw [Quaternion.self_mul_star, hns, Quaternion.coe_one]
  have hsg : star g * g = 1 := by
    rw [Quaternion.star_mul_self, hns, Quaternion.coe_one]
  have hnorm_sum : g.re ^ 2 + g.imI ^ 2 + g.imJ ^ 2 + g.imK ^ 2 = 1 := by
    have h := hns
    simp only [Quaternion.normSq_def'] at h
    linarith
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rw [quatLeftMat_transpose, ← quatLeftMat_mul, hsg, quatLeftMat_one]
  · rw [quatLeftMat_transpose, ← quatLeftMat_mul, hgs, quatLeftMat_one]
  · rw [quatLeftMat_det, hnorm_sum]; norm_num

private lemma quat_coord_hasDerivAt {f : ℝ → ℍ} {v : ℍ} {τ : ℝ} (hf : HasDerivAt f v τ) :
    HasDerivAt (fun t => (f t).re) v.re τ ∧
    HasDerivAt (fun t => (f t).imI) v.imI τ ∧
    HasDerivAt (fun t => (f t).imJ) v.imJ τ ∧
    HasDerivAt (fun t => (f t).imK) v.imK τ := by
  let Lre : ℍ →ₗ[ℝ] ℝ := ⟨⟨fun q => q.re, fun _ _ => rfl⟩, fun _ _ => rfl⟩
  let Li : ℍ →ₗ[ℝ] ℝ := ⟨⟨fun q => q.imI, fun _ _ => rfl⟩, fun _ _ => rfl⟩
  let Lj : ℍ →ₗ[ℝ] ℝ := ⟨⟨fun q => q.imJ, fun _ _ => rfl⟩, fun _ _ => rfl⟩
  let Lk : ℍ →ₗ[ℝ] ℝ := ⟨⟨fun q => q.imK, fun _ _ => rfl⟩, fun _ _ => rfl⟩
  exact ⟨Lre.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt τ hf,
    Li.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt τ hf,
    Lj.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt τ hf,
    Lk.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt τ hf⟩

private lemma oscContQuat_loheRHS_ne_zero {p₀ s : Fin 4 → ℝ} (hp₀ : IsPosProb p₀)
    {j k : Fin 4} (hsjk : s j ≠ s k) (τ : ℝ) :
    loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ)) ≠ 0 := by
  set q := oscContQuat p₀ s τ
  have hlohe_up := (iterative_foldcore_oscillator_settling_time.1).2 p₀ s 1 hp₀
  have hq_norm : ‖q‖ = 1 := hlohe_up.1 τ
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq_norm]; norm_num
  have hZpos : 0 < oscContPartition p₀ s τ := by
    unfold oscContPartition
    exact Finset.sum_pos (fun i _ => mul_pos (hp₀.1 i) (Real.exp_pos _)) ⟨0, Finset.mem_univ 0⟩
  have hcoord_pos : ∀ i : Fin 4, 0 < oscContAmp p₀ s τ i := fun i => by
    change 0 < Real.sqrt (p₀ i) * Real.exp (τ * s i) / Real.sqrt (oscContPartition p₀ s τ)
    exact div_pos (mul_pos (Real.sqrt_pos.mpr (hp₀.1 i)) (Real.exp_pos _)) (Real.sqrt_pos.mpr hZpos)
  intro hzero
  rw [loheRHS_eq_neg_tangentProj hqq] at hzero
  unfold tangentProj at hzero
  rw [inner_neg_left, neg_smul, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg] at hzero
  set μ := inner ℝ (diagDriveQuat s q) q
  have hall_eq : ∀ i : Fin 4, s i = μ := by
    intro i
    fin_cases i
    · have h0 := congrArg (fun r : ℍ => r.re) hzero
      simp [diagDriveQuat, q, oscContQuat, fin4ToQuat] at h0
      have hfac : (s 0 - μ) * oscContAmp p₀ s τ 0 = 0 := by linarith
      rcases mul_eq_zero.mp hfac with hs0 | ha0
      · exact sub_eq_zero.mp hs0
      · exact absurd ha0 (hcoord_pos 0).ne'
    · have h1 := congrArg (fun r : ℍ => r.imI) hzero
      simp [diagDriveQuat, q, oscContQuat, fin4ToQuat] at h1
      have hfac : (s 1 - μ) * oscContAmp p₀ s τ 1 = 0 := by linarith
      rcases mul_eq_zero.mp hfac with hs1 | ha1
      · exact sub_eq_zero.mp hs1
      · exact absurd ha1 (hcoord_pos 1).ne'
    · have h2 := congrArg (fun r : ℍ => r.imJ) hzero
      simp [diagDriveQuat, q, oscContQuat, fin4ToQuat] at h2
      have hfac : (s 2 - μ) * oscContAmp p₀ s τ 2 = 0 := by linarith
      rcases mul_eq_zero.mp hfac with hs2 | ha2
      · exact sub_eq_zero.mp hs2
      · exact absurd ha2 (hcoord_pos 2).ne'
    · have h3 := congrArg (fun r : ℍ => r.imK) hzero
      simp [diagDriveQuat, q, oscContQuat, fin4ToQuat] at h3
      have hfac : (s 3 - μ) * oscContAmp p₀ s τ 3 = 0 := by linarith
      rcases mul_eq_zero.mp hfac with hs3 | ha3
      · exact sub_eq_zero.mp hs3
      · exact absurd ha3 (hcoord_pos 3).ne'
  exact hsjk ((hall_eq j).trans (hall_eq k).symm)

private lemma isOrthogonal_and_det_gaugeRot01 {D : ℕ} (hD : 3 ≤ D) :
    IsOrthogonal (gaugeRot01 D) ∧ (gaugeRot01 D).det = 1 := by
  have hup := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 D hD
  exact ⟨hup.1, hup.2.1⟩

private lemma isOrthogonal_and_det_gaugeRot12 {D : ℕ} (hD : 3 ≤ D) :
    IsOrthogonal (gaugeRot12 D) ∧ (gaugeRot12 D).det = 1 := by
  have hup := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 D hD
  exact ⟨hup.2.2.1, hup.2.2.2.1⟩

private lemma gaugeRot01_mulVec_e0 {D : ℕ} (hD : 3 ≤ D) :
    gaugeRot01 D *ᵥ (fun i : Fin D => if i.val = 0 then (1 : ℝ) else 0)
      = fun i : Fin D => if i.val = 1 then (1 : ℝ) else 0 := by
  funext i
  rw [Matrix.mulVec, dotProduct]
  rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin D)]
  · simp [gaugeRot01]
    by_cases hi1 : i.val = 1
    · simp [hi1]
    · by_cases hi0 : i.val = 0
      · simp [hi0]
      · have hne : i ≠ ⟨0, by omega⟩ := fun h => hi0 (congrArg Fin.val h)
        simp [hi1, hne]
  · intro j _ hj
    have hj0 : j.val ≠ 0 := fun h => hj (Fin.ext h)
    simp [hj0]
  · intro h; exact absurd (Finset.mem_univ _) h

private lemma gaugeRot12_mulVec_e0 {D : ℕ} (hD : 3 ≤ D) :
    gaugeRot12 D *ᵥ (fun i : Fin D => if i.val = 0 then (1 : ℝ) else 0)
      = fun i : Fin D => if i.val = 0 then (1 : ℝ) else 0 := by
  funext i
  rw [Matrix.mulVec, dotProduct]
  rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin D)]
  · simp [gaugeRot12]
    by_cases hi0 : i.val = 0
    · have hi_eq : i = ⟨0, by omega⟩ := Fin.ext hi0
      simp [hi_eq]
    · have hi_ne : i ≠ ⟨0, by omega⟩ := fun h => hi0 (congrArg Fin.val h)
      simp [hi0, hi_ne]
  · intro j _ hj
    have hj0 : j.val ≠ 0 := fun h => hj (Fin.ext h)
    simp [hj0]
  · intro h; exact absurd (Finset.mem_univ _) h

private lemma gaugeRot12_mulVec_e1 {D : ℕ} (hD : 3 ≤ D) :
    gaugeRot12 D *ᵥ (fun i : Fin D => if i.val = 1 then (1 : ℝ) else 0)
      = fun i : Fin D => if i.val = 2 then (1 : ℝ) else 0 := by
  funext i
  rw [Matrix.mulVec, dotProduct]
  rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin D)]
  · simp [gaugeRot12]
    by_cases hi2 : i.val = 2
    · simp [hi2]
    · by_cases hi1 : i.val = 1
      · simp [hi1]
      · have hne : i ≠ ⟨1, by omega⟩ := fun h => hi1 (congrArg Fin.val h)
        simp [hi2, hne]
  · intro j _ hj
    have hj1 : j.val ≠ 1 := fun h => hj (Fin.ext h)
    simp [hj1]
  · intro h; exact absurd (Finset.mem_univ _) h

/-- **THEOREM 2 (SUBSPACE-FACTORED COMMIT-SLOT RETENTION, FILLER TRANSPARENCY & CONTINUOUS-TIME
`Foundation.Rung0.loheRHS` INNER FIBER FLOW — ROOTED ONTO `Foundation.Rung0.loheRHS` &
`MotherPrimitive.motherEnergy`).**
Formalizes the exact Stage S1 (`d432 Probe B`) working-memory separation:
1. **(a) Unfactored Finite-Capacity Overwrite Floor & Exponential Contraction Decay:**
   - **(a1) Discrete FIFO bank overwrite floor:** For any capacity `M ≥ 1`, `N_tgt` distinct target
     keys (`1 ≤ N_tgt ≤ M`), and `L` disjoint distractor keys: proves exact bank length `≤ M`,
     exact survival count `survivingTargets targets bank = min N_tgt (M - min M L)`, initial full
     retention at `L = 0`, **complete `0`-target overwrite collapse for every `L ≥ M`**, and
     strict partial eviction `M - L < N_tgt` with loss `L + N_tgt - M > 0` for every
     `M - N_tgt < L < M`;
   - **(a2) Continuous contractive EMA single-slot decay:** For `0 < lam < 1` and orthogonal
     distractors `∀ t, d t ⬝ᵥ s₀ = 0`, proves exact exponential decay
     `emaSingleSlot lam s₀ d L ⬝ᵥ s₀ = (1 - lam) ^ L * (s₀ ⬝ᵥ s₀) → 0` as `L → ∞`, with explicit
     horizon `Real.log (1 / ε) / lam < (L : ℝ)` forcing projection `< ε * (s₀ ⬝ᵥ s₀)` whenever
     `s₀ ≠ 0` and `0 < ε`;
2. **(b) Subspace-Factored Dual-Band Operator `I_outer ⊕ Q_in`, Filler Transparency (`R_bg = I`),
   Non-Abelian Inner Expressivity & Continuous-Time `Foundation.Rung0.loheRHS` Inner Fiber ODE:**
   - **(b1) Group/isometry closure & exact `0.0` infinite-lag outer drift:** Proves homomorphism
     and orthogonal closure of `commitBlockOp`, exact infinite-lag invariance
     `outerProj (iterBlockOp Q L z) = outerProj z` (`0` drift for ALL `L : ℕ` and ALL `Q`), exact
     `MotherPrimitive.motherEnergy` outer-probe conservation, and joint norm preservation for
     orthogonal `Q t`;
   - **(b2) Filler transparency (`Q_bg = 1`):** Single filler ticks fix the joint state identically,
     pure filler runs preserve both outer and inner slots and every joint `MotherPrimitive` probe
     energy, and any `m` interleaved background fillers cancel identically in operator composition
     `commitBlockOp Q_after * (commitBlockOp 1) ^ m * commitBlockOp Q_before =
     commitBlockOp (Q_after * Q_before)`;
   - **(b3) Non-Abelian `SO(d_in)` / `SU(2)` inner expressivity & genuine `Foundation.Rung0.loheRHS`
     continuous-time fiber ODE:** Proves non-commuting lifted `SO(d_in)` (`d_in ≥ 3`) and
     `SU(2) ⊂ SO(4)` (`d_in = 4`) inner operators keep `outerProj = h_out` identically frozen while
     separating inner states, AND proves that `jointCommitFiberCurve h_out p₀ s τ` simultaneously
     has identically zero outer-slot derivative (`HasDerivAt ... 0 τ`), conserved outer
     `MotherPrimitive` probe energy, and exact inner `S³ ⊂ ℍ` Lohe oscillator ODE
     `HasDerivAt ... (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))) τ`
     (strictly non-vanishing whenever `s` is non-constant). -/
theorem subspace_factored_commit_slot_retention_and_filler_invariance :
    -- (a) Unfactored Finite-Capacity Overwrite Floor & Exponential Contraction Decay
    ((∀ {α : Type} [DecidableEq α] (M : ℕ) (targets distractors : List α),
        1 ≤ targets.length → targets.length ≤ M →
        targets.Nodup → (∀ x ∈ targets, x ∉ distractors) →
        let N_tgt := targets.length
        let L := distractors.length
        let bank := fifoWriteAll M [] (targets ++ distractors)
        1 ≤ M ∧
        bank.length ≤ M ∧
        survivingTargets targets (fifoWriteAll M [] targets) = N_tgt ∧
        survivingTargets targets bank = min N_tgt (M - min M L) ∧
        (M ≤ L → survivingTargets targets bank = 0) ∧
        (M - N_tgt < L → L < M →
          survivingTargets targets bank = M - L ∧
          survivingTargets targets bank < N_tgt ∧
          N_tgt - survivingTargets targets bank = L + N_tgt - M ∧
          0 < N_tgt - survivingTargets targets bank)) ∧
     (∀ {D : ℕ} (lam : ℝ) (s₀ : Fin D → ℝ) (d : ℕ → Fin D → ℝ),
        0 < lam → lam < 1 → (∀ t : ℕ, dotProduct (d t) s₀ = 0) →
        (∀ L : ℕ, dotProduct (emaSingleSlot lam s₀ d L) s₀ = (1 - lam) ^ L * dotProduct s₀ s₀) ∧
        Filter.Tendsto (fun L : ℕ => dotProduct (emaSingleSlot lam s₀ d L) s₀)
          Filter.atTop (nhds 0) ∧
        (s₀ ≠ 0 →
          (∀ L : ℕ, dotProduct (emaSingleSlot lam s₀ d (L + 1)) s₀
            < dotProduct (emaSingleSlot lam s₀ d L) s₀) ∧
          (∀ (ε : ℝ) (L : ℕ), 0 < ε → Real.log (1 / ε) / lam < (L : ℝ) →
            dotProduct (emaSingleSlot lam s₀ d L) s₀ < ε * dotProduct s₀ s₀)))) ∧
    -- (b) Subspace-Factored Dual-Band Operator I_outer ⊕ Q_in, Filler Transparency & loheRHS Fiber ODE
    ((∀ {d_out d_in : ℕ} (Q₁ Q₂ : Matrix (Fin d_in) (Fin d_in) ℝ),
        commitBlockOp (d_out := d_out) (1 : Matrix (Fin d_in) (Fin d_in) ℝ) = 1 ∧
        commitBlockOp (d_out := d_out) Q₁ * commitBlockOp (d_out := d_out) Q₂
          = commitBlockOp (d_out := d_out) (Q₁ * Q₂) ∧
        (commitBlockOp (d_out := d_out) Q₁)ᵀ = commitBlockOp (d_out := d_out) Q₁ᵀ ∧
        (IsOrthogonal Q₁ →
          IsOrthogonal (commitBlockOp (d_out := d_out) Q₁) ∧
          ∀ z₁ z₂ : Fin (d_out + d_in) → ℝ,
            dotProduct (commitBlockOp (d_out := d_out) Q₁ *ᵥ z₁)
              (commitBlockOp (d_out := d_out) Q₁ *ᵥ z₂) = dotProduct z₁ z₂)) ∧
     (∀ {d_out d_in : ℕ} (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ)
        (L : ℕ) (z : Fin (d_out + d_in) → ℝ),
        iterBlockOp (d_out := d_out) Q L z = commitBlockOp (d_out := d_out) (matChain Q L) *ᵥ z ∧
        outerProj (iterBlockOp (d_out := d_out) Q L z) = outerProj z ∧
        euclidNorm (outerProj (iterBlockOp (d_out := d_out) Q L z) - outerProj z) = 0 ∧
        innerProj (iterBlockOp (d_out := d_out) Q L z) = matChain Q L *ᵥ innerProj z ∧
        (∀ p_out : Fin d_out → ℝ,
          outerProbeEnergy p_out (iterBlockOp (d_out := d_out) Q L z) = outerProbeEnergy p_out z ∧
          outerProbeEnergy p_out (iterBlockOp (d_out := d_out) Q L z)
            = -dotProduct p_out (outerProj z)) ∧
        ((∀ t < L, IsOrthogonal (Q t)) →
          IsOrthogonal (matChain Q L) ∧
          IsOrthogonal (commitBlockOp (d_out := d_out) (matChain Q L)) ∧
          euclidNorm (iterBlockOp (d_out := d_out) Q L z) = euclidNorm z)) ∧
     (∀ {d_out d_in : ℕ} (z : Fin (d_out + d_in) → ℝ),
        commitBlockOp (d_out := d_out) (1 : Matrix (Fin d_in) (Fin d_in) ℝ) *ᵥ z = z ∧
        (∀ (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) (t : ℕ), Q t = 1 →
          iterBlockOp (d_out := d_out) Q (t + 1) z = iterBlockOp (d_out := d_out) Q t z) ∧
        (∀ (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) (L : ℕ), (∀ t < L, Q t = 1) →
          iterBlockOp (d_out := d_out) Q L z = z ∧
          ∀ p : Fin (d_out + d_in) → ℝ,
            jointProbeEnergy p (iterBlockOp (d_out := d_out) Q L z) = jointProbeEnergy p z) ∧
        (∀ (Q_before Q_after : Matrix (Fin d_in) (Fin d_in) ℝ) (m : ℕ),
          commitBlockOp (d_out := d_out) Q_after
            * (commitBlockOp (d_out := d_out) (1 : Matrix (Fin d_in) (Fin d_in) ℝ)) ^ m
            * commitBlockOp (d_out := d_out) Q_before
            = commitBlockOp (d_out := d_out) (Q_after * Q_before))) ∧
     (∀ (d_out d_in : ℕ), 3 ≤ d_in →
        let Q₁ := gaugeRot01 d_in
        let Q₂ := gaugeRot12 d_in
        let e₀ : Fin d_in → ℝ := fun i => if i.val = 0 then 1 else 0
        IsOrthogonal Q₁ ∧ Q₁.det = 1 ∧
        IsOrthogonal Q₂ ∧ Q₂.det = 1 ∧
        IsOrthogonal (commitBlockOp (d_out := d_out) Q₁) ∧
        IsOrthogonal (commitBlockOp (d_out := d_out) Q₂) ∧
        Q₁ * Q₂ ≠ Q₂ * Q₁ ∧
        commitBlockOp (d_out := d_out) Q₁ * commitBlockOp (d_out := d_out) Q₂
          ≠ commitBlockOp (d_out := d_out) Q₂ * commitBlockOp (d_out := d_out) Q₁ ∧
        ∀ h_out : Fin d_out → ℝ,
          let z₀ := concatVec h_out e₀
          let z₁₂ := commitBlockOp (d_out := d_out) Q₁ *ᵥ (commitBlockOp (d_out := d_out) Q₂ *ᵥ z₀)
          let z₂₁ := commitBlockOp (d_out := d_out) Q₂ *ᵥ (commitBlockOp (d_out := d_out) Q₁ *ᵥ z₀)
          outerProj z₁₂ = h_out ∧ outerProj z₂₁ = h_out ∧
          innerProj z₁₂ ≠ innerProj z₂₁ ∧
          dotProduct (innerProj z₁₂ - innerProj z₂₁) (innerProj z₁₂ - innerProj z₂₁) = 2) ∧
     (∀ (d_out : ℕ),
        (∀ g₁ g₂ : ℍ,
          quatLeftMat (g₁ * g₂) = quatLeftMat g₁ * quatLeftMat g₂ ∧
          (∀ q : ℍ, quatLeftMat g₁ *ᵥ quatVec q = quatVec (g₁ * q)) ∧
          (‖g₁‖ = 1 →
            IsOrthogonal (quatLeftMat g₁) ∧ (quatLeftMat g₁).det = 1 ∧
            IsOrthogonal (commitBlockOp (d_out := d_out) (quatLeftMat g₁)))) ∧
        (let QI := quatLeftMat SpineSU2.qI
         let QJ := quatLeftMat qJUnit
         IsOrthogonal QI ∧ QI.det = 1 ∧ IsOrthogonal QJ ∧ QJ.det = 1 ∧
         QI * QJ ≠ QJ * QI ∧
         commitBlockOp (d_out := d_out) QI * commitBlockOp (d_out := d_out) QJ
           ≠ commitBlockOp (d_out := d_out) QJ * commitBlockOp (d_out := d_out) QI ∧
         ∀ h_out : Fin d_out → ℝ,
           let z₀ := concatVec h_out (quatVec (1 : ℍ))
           outerProj (commitBlockOp (d_out := d_out) QI *ᵥ (commitBlockOp (d_out := d_out) QJ *ᵥ z₀)) = h_out ∧
           outerProj (commitBlockOp (d_out := d_out) QJ *ᵥ (commitBlockOp (d_out := d_out) QI *ᵥ z₀)) = h_out ∧
           innerQuat (commitBlockOp (d_out := d_out) QI *ᵥ (commitBlockOp (d_out := d_out) QJ *ᵥ z₀))
             = -(innerQuat (commitBlockOp (d_out := d_out) QJ *ᵥ (commitBlockOp (d_out := d_out) QI *ᵥ z₀))) ∧
           innerQuat (commitBlockOp (d_out := d_out) QI *ᵥ (commitBlockOp (d_out := d_out) QJ *ᵥ z₀))
             ≠ innerQuat (commitBlockOp (d_out := d_out) QJ *ᵥ (commitBlockOp (d_out := d_out) QI *ᵥ z₀)))) ∧
     (∀ (d_out : ℕ) (h_out : Fin d_out → ℝ) (p₀ s : Fin 4 → ℝ), IsPosProb p₀ →
        let γ := jointCommitFiberCurve h_out p₀ s
        (∀ τ : ℝ,
          outerProj (γ τ) = h_out ∧
          HasDerivAt (fun t : ℝ => outerProj (γ t)) (0 : Fin d_out → ℝ) τ ∧
          (∀ i : Fin d_out, HasDerivAt (fun t : ℝ => outerProj (γ t) i) 0 τ) ∧
          (∀ p_out : Fin d_out → ℝ,
            outerProbeEnergy p_out (γ τ) = outerProbeEnergy p_out (γ 0) ∧
            outerProbeEnergy p_out (γ τ) = -dotProduct p_out h_out) ∧
          innerQuat (γ τ) = oscContQuat p₀ s τ ∧
          ‖innerQuat (γ τ)‖ = 1 ∧
          HasDerivAt (fun t : ℝ => innerQuat (γ t))
            (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))) τ ∧
          HasDerivAt γ
            (concatVec (0 : Fin d_out → ℝ)
              (quatVec (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))))) τ) ∧
        (∀ j k : Fin 4, s j ≠ s k → ∀ τ : ℝ,
          loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ)) ≠ 0))) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_, ?_⟩⟩
  · -- (a1) Discrete FIFO finite-capacity overwrite floor
    intro α _ M targets distractors hNt_pos hNt_le ht_nd hdisj
    dsimp only
    set N_tgt := targets.length
    set L := distractors.length
    set bank := fifoWriteAll M [] (targets ++ distractors)
    have hM : 1 ≤ M := le_trans hNt_pos hNt_le
    have hlen : bank.length ≤ M := by
      unfold bank
      rw [fifoWriteAll_eq_reverse_take M [] (targets ++ distractors) (by simp)]
      simp [List.length_take]
    have hinit : survivingTargets targets (fifoWriteAll M [] targets) = N_tgt := by
      have h0 := survivingTargets_fifo_exact M targets [] ht_nd (by simp)
      simpa [N_tgt, hNt_le] using h0
    have hexact : survivingTargets targets bank = min N_tgt (M - min M L) :=
      survivingTargets_fifo_exact M targets distractors ht_nd hdisj
    refine ⟨hM, hlen, hinit, hexact, ?_, ?_⟩
    · intro hML
      rw [hexact]
      omega
    · intro hL_gt hL_lt
      have hsurv : survivingTargets targets bank = M - L := by
        rw [hexact]; omega
      refine ⟨hsurv, by omega, by omega, by omega⟩
  · -- (a2) Continuous contractive EMA single-slot decay
    intro D lam s₀ d hlam0 hlam1 horth
    have hexact : ∀ L : ℕ, dotProduct (emaSingleSlot lam s₀ d L) s₀
        = (1 - lam) ^ L * dotProduct s₀ s₀ :=
      emaSingleSlot_dot_exact lam s₀ d horth
    have htend : Filter.Tendsto (fun L : ℕ => dotProduct (emaSingleSlot lam s₀ d L) s₀)
        Filter.atTop (nhds 0) := by
      simp_rw [hexact]
      have hpow : Filter.Tendsto (fun L : ℕ => (1 - lam) ^ L) Filter.atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
      simpa using hpow.mul_const (dotProduct s₀ s₀)
    refine ⟨hexact, htend, ?_⟩
    intro hs₀_ne
    have hs₀_pos : 0 < dotProduct s₀ s₀ := (dotProduct_self_pos_iff_local s₀).mpr hs₀_ne
    refine ⟨?_, ?_⟩
    · intro L
      rw [hexact (L + 1), hexact L, pow_succ]
      have hpow_pos : 0 < (1 - lam) ^ L := pow_pos (by linarith) L
      have hprod_pos : 0 < (1 - lam) ^ L * dotProduct s₀ s₀ := mul_pos hpow_pos hs₀_pos
      nlinarith
    · intro ε L hε hL_gt
      rw [hexact L]
      have h1ml_le_exp : 1 - lam ≤ Real.exp (-lam) := by
        linarith [Real.add_one_le_exp (-lam)]
      have hpow_le_exp : (1 - lam) ^ L ≤ Real.exp (-((L : ℝ) * lam)) := by
        calc (1 - lam) ^ L
            ≤ (Real.exp (-lam)) ^ L := pow_le_pow_left₀ (by linarith) h1ml_le_exp L
          _ = Real.exp ((L : ℝ) * (-lam)) := (Real.exp_nat_mul (-lam) L).symm
          _ = Real.exp (-((L : ℝ) * lam)) := by ring_nf
      have hlog_lt : Real.log (1 / ε) < (L : ℝ) * lam := (div_lt_iff₀ hlam0).mp hL_gt
      have hneg_lt : -((L : ℝ) * lam) < Real.log ε := by
        rw [one_div, Real.log_inv] at hlog_lt
        linarith
      have hexp_lt : Real.exp (-((L : ℝ) * lam)) < ε := by
        calc Real.exp (-((L : ℝ) * lam))
            < Real.exp (Real.log ε) := Real.exp_lt_exp.mpr hneg_lt
          _ = ε := Real.exp_log hε
      have hpow_lt : (1 - lam) ^ L < ε := lt_of_le_of_lt hpow_le_exp hexp_lt
      exact mul_lt_mul_of_pos_right hpow_lt hs₀_pos
  · -- (b1a) Group / isometry closure of commitBlockOp
    intro d_out d_in Q₁ Q₂
    refine ⟨commitBlockOp_one, commitBlockOp_mul Q₁ Q₂, commitBlockOp_transpose Q₁, fun hQ₁ => ?_⟩
    have hO := commitBlockOp_isOrthogonal (d_out := d_out) hQ₁
    exact ⟨hO, fun z₁ z₂ => orthogonal_preserves_dotProduct hO z₁ z₂⟩
  · -- (b1b) Exact 0.0 infinite-lag outer drift & MotherPrimitive conservation
    intro d_out d_in Q L z
    have hiter : iterBlockOp (d_out := d_out) Q L z
        = commitBlockOp (d_out := d_out) (matChain Q L) *ᵥ z :=
      iterBlockOp_eq_matChain Q L z
    have hconcat : iterBlockOp (d_out := d_out) Q L z
        = concatVec (outerProj z) (matChain Q L *ᵥ innerProj z) := by
      rw [hiter]
      conv_lhs => rw [← concatVec_outer_inner_local z]
      exact commitBlockOp_mulVec_concat (matChain Q L) (outerProj z) (innerProj z)
    have hout : outerProj (iterBlockOp (d_out := d_out) Q L z) = outerProj z := by
      rw [hconcat, outerProj_concat_local]
    have hdrift : euclidNorm (outerProj (iterBlockOp (d_out := d_out) Q L z) - outerProj z) = 0 := by
      rw [hout, sub_self]
      unfold euclidNorm
      simp [dotProduct]
    have hin : innerProj (iterBlockOp (d_out := d_out) Q L z) = matChain Q L *ᵥ innerProj z := by
      rw [hconcat, innerProj_concat_local]
    refine ⟨hiter, hout, hdrift, hin, ?_, ?_⟩
    · intro p_out
      rw [outerProbeEnergy_eq_neg_dot, outerProbeEnergy_eq_neg_dot, hout]
      exact ⟨rfl, rfl⟩
    · intro hQ
      have hM : IsOrthogonal (matChain Q L) := matChain_isOrthogonal Q L hQ
      have hC : IsOrthogonal (commitBlockOp (d_out := d_out) (matChain Q L)) :=
        commitBlockOp_isOrthogonal hM
      refine ⟨hM, hC, ?_⟩
      rw [hiter]
      unfold euclidNorm
      rw [orthogonal_preserves_dotProduct hC z z]
  · -- (b2) Filler transparency (Q_bg = 1) & interleaved filler invariance
    intro d_out d_in z
    refine ⟨by rw [commitBlockOp_one, Matrix.one_mulVec], ?_, ?_, ?_⟩
    · intro Q t hQt
      simp only [iterBlockOp, hQt, commitBlockOp_one, Matrix.one_mulVec]
    · intro Q L hQ1
      have hchain1 : matChain Q L = 1 := by
        induction L with
        | zero => rfl
        | succ t ih =>
          simp only [matChain, hQ1 t (Nat.lt_succ_self t),
            ih (fun k hk => hQ1 k (Nat.lt_succ_of_lt hk)), Matrix.one_mul]
      have hzL : iterBlockOp (d_out := d_out) Q L z = z := by
        rw [iterBlockOp_eq_matChain, hchain1, commitBlockOp_one, Matrix.one_mulVec]
      exact ⟨hzL, fun p => by rw [hzL]⟩
    · intro Q_before Q_after m
      rw [commitBlockOp_one, one_pow, Matrix.mul_one, commitBlockOp_mul]
  · -- (b3a) Non-Abelian SO(d_in) (d_in ≥ 3) inner expressivity with frozen outer slot
    intro d_out d_in hdin
    dsimp only
    set Q₁ := gaugeRot01 d_in
    set Q₂ := gaugeRot12 d_in
    set e₀ : Fin d_in → ℝ := fun i => if i.val = 0 then 1 else 0
    set e₁ : Fin d_in → ℝ := fun i => if i.val = 1 then 1 else 0
    set e₂ : Fin d_in → ℝ := fun i => if i.val = 2 then 1 else 0
    have hO1 := isOrthogonal_and_det_gaugeRot01 hdin
    have hO2 := isOrthogonal_and_det_gaugeRot12 hdin
    have hQ12_e0 : (Q₁ * Q₂) *ᵥ e₀ = e₁ := by
      rw [← Matrix.mulVec_mulVec, gaugeRot12_mulVec_e0 hdin, gaugeRot01_mulVec_e0 hdin]
    have hQ21_e0 : (Q₂ * Q₁) *ᵥ e₀ = e₂ := by
      rw [← Matrix.mulVec_mulVec, gaugeRot01_mulVec_e0 hdin, gaugeRot12_mulVec_e1 hdin]
    have he1_ne_e2 : e₁ ≠ e₂ := by
      intro heq
      have h1 := congrFun heq ⟨1, by omega⟩
      simp [e₁, e₂] at h1
    have hnoncomm : Q₁ * Q₂ ≠ Q₂ * Q₁ := fun heq => by
      have h := congrArg (fun M : Matrix (Fin d_in) (Fin d_in) ℝ => M *ᵥ e₀) heq
      rw [hQ12_e0, hQ21_e0] at h
      exact he1_ne_e2 h
    have hC_noncomm : commitBlockOp (d_out := d_out) Q₁ * commitBlockOp (d_out := d_out) Q₂
        ≠ commitBlockOp (d_out := d_out) Q₂ * commitBlockOp (d_out := d_out) Q₁ := by
      intro heq
      have h := congrArg (fun M : Matrix (Fin (d_out + d_in)) (Fin (d_out + d_in)) ℝ =>
        innerProj (M *ᵥ concatVec (0 : Fin d_out → ℝ) e₀)) heq
      rw [commitBlockOp_mul, commitBlockOp_mul, commitBlockOp_mulVec_concat,
        commitBlockOp_mulVec_concat, innerProj_concat_local, innerProj_concat_local,
        hQ12_e0, hQ21_e0] at h
      exact he1_ne_e2 h
    have hdist2 : dotProduct (e₁ - e₂) (e₁ - e₂) = 2 := by
      have he11 : dotProduct e₁ e₁ = 1 := by
        unfold dotProduct e₁
        rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin d_in)]
        · simp
        · intro j _ hj; have : j.val ≠ 1 := fun h => hj (Fin.ext h); simp [this]
        · intro h; exact absurd (Finset.mem_univ _) h
      have he22 : dotProduct e₂ e₂ = 1 := by
        unfold dotProduct e₂
        rw [Finset.sum_eq_single (⟨2, by omega⟩ : Fin d_in)]
        · simp
        · intro j _ hj; have : j.val ≠ 2 := fun h => hj (Fin.ext h); simp [this]
        · intro h; exact absurd (Finset.mem_univ _) h
      have he12 : dotProduct e₁ e₂ = 0 := by
        unfold dotProduct e₁ e₂
        refine Finset.sum_eq_zero fun j _ => ?_
        by_cases hj1 : j.val = 1
        · have hj2 : j.val ≠ 2 := by omega
          simp [hj2]
        · simp [hj1]
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, he11, he22, he12, dotProduct_comm e₂ e₁,
        he12]
      ring
    refine ⟨hO1.1, hO1.2, hO2.1, hO2.2, commitBlockOp_isOrthogonal hO1.1,
      commitBlockOp_isOrthogonal hO2.1, hnoncomm, hC_noncomm, ?_⟩
    intro h_out
    have hz12 : commitBlockOp (d_out := d_out) Q₁ *ᵥ (commitBlockOp (d_out := d_out) Q₂ *ᵥ concatVec h_out e₀)
        = concatVec h_out e₁ := by
      rw [Matrix.mulVec_mulVec, commitBlockOp_mul, commitBlockOp_mulVec_concat, hQ12_e0]
    have hz21 : commitBlockOp (d_out := d_out) Q₂ *ᵥ (commitBlockOp (d_out := d_out) Q₁ *ᵥ concatVec h_out e₀)
        = concatVec h_out e₂ := by
      rw [Matrix.mulVec_mulVec, commitBlockOp_mul, commitBlockOp_mulVec_concat, hQ21_e0]
    rw [hz12, hz21, outerProj_concat_local, outerProj_concat_local,
      innerProj_concat_local, innerProj_concat_local]
    exact ⟨rfl, rfl, he1_ne_e2, hdist2⟩
  · -- (b3b) Non-Abelian SU(2) ⊂ SO(4) inner expressivity with frozen outer slot
    intro d_out
    have hqI_norm : ‖SpineSU2.qI‖ = 1 := by
      rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
      simp [SpineSU2.qI]
    have hqJ_norm : ‖qJUnit‖ = 1 := by
      rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
      simp [qJUnit]
    have hOI := quatLeftMat_isOrthogonal_and_det hqI_norm
    have hOJ := quatLeftMat_isOrthogonal_and_det hqJ_norm
    have hIJ_eq : SpineSU2.qI * qJUnit = ⟨0, 0, 0, 1⟩ := by
      ext <;> simp [SpineSU2.qI, qJUnit]
    have hJI_eq : qJUnit * SpineSU2.qI = ⟨0, 0, 0, -1⟩ := by
      ext <;> simp [SpineSU2.qI, qJUnit]
    have hIJ_neg : SpineSU2.qI * qJUnit = -(qJUnit * SpineSU2.qI) := by
      rw [hIJ_eq, hJI_eq]; ext <;> simp
    have hIJ_ne : SpineSU2.qI * qJUnit ≠ qJUnit * SpineSU2.qI := by
      intro heq
      rw [hIJ_eq, hJI_eq] at heq
      have hk := congrArg (fun q : ℍ => q.imK) heq
      norm_num at hk
    have hmat_ne : quatLeftMat SpineSU2.qI * quatLeftMat qJUnit
        ≠ quatLeftMat qJUnit * quatLeftMat SpineSU2.qI := by
      intro heq
      have h := congrArg (fun M : Matrix (Fin 4) (Fin 4) ℝ => vecToQuat (M *ᵥ quatVec (1 : ℍ))) heq
      rw [← quatLeftMat_mul, ← quatLeftMat_mul, quatLeftMat_mulVec_quatVec,
        quatLeftMat_mulVec_quatVec, mul_one, mul_one] at h
      have hvt : ∀ q : ℍ, vecToQuat (quatVec q) = q := fun q => by
        ext <;> rfl
      rw [hvt, hvt] at h
      exact hIJ_ne h
    have hCmat_ne : commitBlockOp (d_out := d_out) (quatLeftMat SpineSU2.qI)
          * commitBlockOp (d_out := d_out) (quatLeftMat qJUnit)
        ≠ commitBlockOp (d_out := d_out) (quatLeftMat qJUnit)
          * commitBlockOp (d_out := d_out) (quatLeftMat SpineSU2.qI) := by
      intro heq
      have h := congrArg (fun M : Matrix (Fin (d_out + 4)) (Fin (d_out + 4)) ℝ =>
        innerQuat (M *ᵥ concatVec (0 : Fin d_out → ℝ) (quatVec (1 : ℍ)))) heq
      rw [commitBlockOp_mul, commitBlockOp_mul, ← quatLeftMat_mul, ← quatLeftMat_mul,
        commitBlockOp_mulVec_concat, commitBlockOp_mulVec_concat] at h
      simp only [innerQuat, innerProj_concat_local, quatLeftMat_mulVec_quatVec, mul_one] at h
      have hvt : ∀ q : ℍ, vecToQuat (quatVec q) = q := fun q => by ext <;> rfl
      rw [hvt, hvt] at h
      exact hIJ_ne h
    refine ⟨?_, hOI.1, hOI.2, hOJ.1, hOJ.2, hmat_ne, hCmat_ne, ?_⟩
    · intro g₁ g₂
      refine ⟨quatLeftMat_mul g₁ g₂, fun q => quatLeftMat_mulVec_quatVec g₁ q, fun hg₁ => ?_⟩
      have hO := quatLeftMat_isOrthogonal_and_det hg₁
      exact ⟨hO.1, hO.2, commitBlockOp_isOrthogonal hO.1⟩
    · intro h_out
      dsimp only
      have h1 : commitBlockOp (d_out := d_out) (quatLeftMat SpineSU2.qI)
          *ᵥ (commitBlockOp (d_out := d_out) (quatLeftMat qJUnit) *ᵥ concatVec h_out (quatVec (1 : ℍ)))
          = concatVec h_out (quatVec (SpineSU2.qI * qJUnit)) := by
        rw [Matrix.mulVec_mulVec, commitBlockOp_mul, ← quatLeftMat_mul,
          commitBlockOp_mulVec_concat, quatLeftMat_mulVec_quatVec, mul_one]
      have h2 : commitBlockOp (d_out := d_out) (quatLeftMat qJUnit)
          *ᵥ (commitBlockOp (d_out := d_out) (quatLeftMat SpineSU2.qI) *ᵥ concatVec h_out (quatVec (1 : ℍ)))
          = concatVec h_out (quatVec (qJUnit * SpineSU2.qI)) := by
        rw [Matrix.mulVec_mulVec, commitBlockOp_mul, ← quatLeftMat_mul,
          commitBlockOp_mulVec_concat, quatLeftMat_mulVec_quatVec, mul_one]
      have hvt : ∀ q : ℍ, vecToQuat (quatVec q) = q := fun q => by ext <;> rfl
      refine ⟨by rw [h1, outerProj_concat_local], by rw [h2, outerProj_concat_local], ?_, ?_⟩
      · simp only [h1, h2, innerQuat, innerProj_concat_local, hvt]
        exact hIJ_neg
      · simp only [h1, h2, innerQuat, innerProj_concat_local, hvt]
        exact hIJ_ne
  · -- (b3c) Continuous-time joint ODE: 0_outer ⊕ loheRHS on inner S³ ⊂ ℍ fiber
    intro d_out h_out p₀ s hp₀
    dsimp only
    set γ := jointCommitFiberCurve h_out p₀ s
    have hlohe_up := (iterative_foldcore_oscillator_settling_time.1).2 p₀ s 1 hp₀
    refine ⟨?_, fun j k hsjk τ => oscContQuat_loheRHS_ne_zero hp₀ hsjk τ⟩
    intro τ
    have hout_eq : ∀ t : ℝ, outerProj (γ t) = h_out := fun t => outerProj_concat_local h_out _
    have hout_fun : (fun t : ℝ => outerProj (γ t)) = fun _ : ℝ => h_out := funext hout_eq
    have hd_out : HasDerivAt (fun t : ℝ => outerProj (γ t)) (0 : Fin d_out → ℝ) τ := by
      rw [hout_fun]
      exact hasDerivAt_const τ h_out
    have hd_out_coord : ∀ i : Fin d_out, HasDerivAt (fun t : ℝ => outerProj (γ t) i) 0 τ := fun i => by
      have hf : (fun t : ℝ => outerProj (γ t) i) = fun _ : ℝ => h_out i :=
        funext fun t => congrFun (hout_eq t) i
      rw [hf]
      exact hasDerivAt_const τ (h_out i)
    have hvt : ∀ q : ℍ, vecToQuat (quatVec q) = q := fun q => by ext <;> rfl
    have hin_eq : ∀ t : ℝ, innerQuat (γ t) = oscContQuat p₀ s t := fun t => by
      unfold innerQuat γ jointCommitFiberCurve
      rw [innerProj_concat_local, hvt]
    have hin_fun : (fun t : ℝ => innerQuat (γ t)) = oscContQuat p₀ s := funext hin_eq
    have hd_in : HasDerivAt (fun t : ℝ => innerQuat (γ t))
        (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))) τ := by
      rw [hin_fun]
      exact hlohe_up.2.2 τ
    have hd_coords := quat_coord_hasDerivAt (hlohe_up.2.2 τ)
    have hd_joint : HasDerivAt γ
        (concatVec (0 : Fin d_out → ℝ)
          (quatVec (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))))) τ := by
      rw [hasDerivAt_pi]
      intro i
      by_cases hi : i.val < d_out
      · have hfi : (fun t : ℝ => γ t i) = fun _ : ℝ => h_out ⟨i.val, hi⟩ := by
          funext t
          simp [γ, jointCommitFiberCurve, concatVec, hi]
        rw [hfi]
        simpa [concatVec, hi] using hasDerivAt_const τ (h_out ⟨i.val, hi⟩)
      · have hidx : i.val - d_out < 4 := by omega
        have hfi : (fun t : ℝ => γ t i) =
            fun t : ℝ => quatVec (oscContQuat p₀ s t) ⟨i.val - d_out, hidx⟩ := by
          funext t
          simp [γ, jointCommitFiberCurve, concatVec, hi]
        rw [hfi]
        simp only [concatVec, hi, ↓reduceDIte]
        generalize (⟨i.val - d_out, hidx⟩ : Fin 4) = k
        fin_cases k
        · simpa [quatVec] using hd_coords.1
        · simpa [quatVec] using hd_coords.2.1
        · simpa [quatVec] using hd_coords.2.2.1
        · simpa [quatVec] using hd_coords.2.2.2
    refine ⟨hout_eq τ, hd_out, hd_out_coord, ?_, hin_eq τ, by rw [hin_eq τ]; exact hlohe_up.1 τ,
      hd_in, hd_joint⟩
    intro p_out
    rw [outerProbeEnergy_eq_neg_dot, outerProbeEnergy_eq_neg_dot, hout_eq τ, hout_eq 0]
    exact ⟨rfl, rfl⟩

end SubspaceFactoredCommitSlot

/-! ============================================================================
    SECTION 3 — CONCRETE NON-VACUITY WITNESSES (BOTH CHECKED END-TO-END)
    ============================================================================ -/

section NonVacuityWitnesses

/-- **Concrete Non-Vacuity Witness 1A (`d431` `M = 64` & Tight `M = 11` Self-Alienation and
Round-Robin Hoarding vs. Symmetric Rescue — Theorem 1 Parts (a) & (b)):**
Instantiates Theorem 1 Parts (a) and (b):
- `θ_rep = π/6` (`30°`), `θ_jit = π/6` (`30°`), `h_bar = 3/4`: exact cosines
  `cos(π/3) = 1/2 < 3/4 ≤ √3/2 = cos(π/6)`, proving strict familiarity-gate miss for `k_rep` vs.
  pass for `x`;
- `K_hub = 16, K_rare = 48, M = 64, d_hoard = 2` AND tight `M = 11, K_hub = 10, K_rare = 1,
  d_hoard = 5` (in `K_hub + K_rare ≤ M < K_hub * d_hoard`): round-robin pass `1` stores all `K_hub`
  distinct hubs while duplicate passes starve `16` rares (`rareRecallRate = 2/3`,
  `totalPatternRecallRate = 3/4`) at `M = 64` and `1` rare (`totalPatternRecallRate = 10/11`) at
  `M = 11`, whereas aligned familiarity (`d = 1`) uses `K_hub` registers and starves `0` rares. -/
example :
    let x : Fin 2 → ℝ := ![1, 0]
    let u : Fin 2 → ℝ := ![0, 1]
    let k_rep := sphereArc x u (Real.pi / 6)
    let x_jit := sphereArc x u (-(Real.pi / 6))
    -- (a) Exact trig familiarity-gate crossing at θ_rep = π/6, θ_jit = π/6, h_bar = 3/4
    (dotProduct x_jit k_rep = 1 / 2 ∧
      dotProduct x_jit x = Real.sqrt 3 / 2 ∧
      (3 / 4 : ℝ) ≤ dotProduct x_jit x ∧
      dotProduct x_jit k_rep < (3 / 4 : ℝ)) ∧
    -- (b) Exact round-robin hoarding starvation vs symmetric rescue (M = 64 & tight M = 11)
    (depletePasses 64 16 2 = 32 ∧
      distinctHubsAccommodated 64 16 2 = 16 ∧
      distinctHubsAccommodated 64 16 1 = 16 ∧
      rareStarved 64 16 2 48 = 16 ∧
      rareStarved 64 16 1 48 = 0 ∧
      rareRecallRate 64 16 2 48 = 2 / 3 ∧
      rareRecallRate 64 16 1 48 = 1 ∧
      totalPatternRecallRate 64 16 2 48 = 3 / 4 ∧
      totalPatternRecallRate 64 16 1 48 = 1 ∧
      depletePasses 11 10 5 = 0 ∧
      distinctHubsAccommodated 11 10 5 = 10 ∧
      rareStarved 11 10 5 1 = 1 ∧
      totalPatternRecallRate 11 10 5 1 = 10 / 11) := by
  dsimp only
  set x : Fin 2 → ℝ := ![1, 0]
  set u : Fin 2 → ℝ := ![0, 1]
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  have ha := asymmetric_key_repulsion_self_alienation_and_hoarding.1 x u (Real.pi / 6) (Real.pi / 6)
    (by simp [x, dotProduct, Fin.sum_univ_two])
    (by simp [u, dotProduct, Fin.sum_univ_two])
    (by simp [x, u, dotProduct, Fin.sum_univ_two])
    (by linarith) (by linarith) (by linarith)
  have hsum_pi3 : Real.pi / 6 + Real.pi / 6 = Real.pi / 3 := by ring
  have hcos_sum : Real.cos (Real.pi / 6 + Real.pi / 6) = 1 / 2 := by
    rw [hsum_pi3, Real.cos_pi_div_three]
  have hcos_jit : Real.cos (Real.pi / 6) = Real.sqrt 3 / 2 := Real.cos_pi_div_six
  have hsqrt3_ge : (3 / 4 : ℝ) ≤ Real.sqrt 3 / 2 := by
    have hsq : (3 / 2 : ℝ) ^ 2 ≤ (Real.sqrt 3) ^ 2 := by
      rw [Real.sq_sqrt (by norm_num)]; norm_num
    nlinarith [Real.sqrt_nonneg 3]
  have hgate := ha.2.2.2.2.2.2.2.2.2.2.2 (3 / 4) (by rw [hcos_sum]; norm_num)
    (by rw [hcos_jit]; exact hsqrt3_ge)
  have hpart_a :
      dotProduct (sphereArc x u (-(Real.pi / 6))) (sphereArc x u (Real.pi / 6)) = 1 / 2 ∧
      dotProduct (sphereArc x u (-(Real.pi / 6))) x = Real.sqrt 3 / 2 ∧
      (3 / 4 : ℝ) ≤ dotProduct (sphereArc x u (-(Real.pi / 6))) x ∧
      dotProduct (sphereArc x u (-(Real.pi / 6))) (sphereArc x u (Real.pi / 6)) < (3 / 4 : ℝ) :=
    ⟨by rw [ha.2.2.2.2.2.1, hcos_sum], by rw [ha.2.2.2.2.1, hcos_jit], hgate.1, hgate.2⟩
  have hb1 := asymmetric_key_repulsion_self_alienation_and_hoarding.2.1.1 64 16 2 48
  have hb2 := asymmetric_key_repulsion_self_alienation_and_hoarding.2.1.2 64 16 48 2
    (by omega) (by omega) (by omega) (by omega)
  have hb1_11 := asymmetric_key_repulsion_self_alienation_and_hoarding.2.1.1 11 10 5 1
  have hb2_11 := asymmetric_key_repulsion_self_alienation_and_hoarding.2.1.2 11 10 1 5
    (by omega) (by omega) (by omega) (by omega)
  rcases hb2 with ⟨_, hdist2, hst2_eq, _, _, _, hdist1, _, hst1, hrr1, htr1, _, _, hrr_diff, htr_diff⟩
  rcases hb2_11 with ⟨_, hdist11, hst11_eq, _, _, _, _, _, _, _, htr11_1, _, _, _, htr11_diff⟩
  have hdep : depletePasses 64 16 2 = 32 := by rw [hb1.1]; norm_num
  have hst2 : rareStarved 64 16 2 48 = 16 := by rw [hst2_eq]; norm_num
  have hrr2 : rareRecallRate 64 16 2 48 = 2 / 3 := by
    rw [hrr1, hst2] at hrr_diff
    norm_num at hrr_diff
    linarith
  have htr2 : totalPatternRecallRate 64 16 2 48 = 3 / 4 := by
    rw [htr1, hst2] at htr_diff
    norm_num at htr_diff
    linarith
  have hdep11 : depletePasses 11 10 5 = 0 := by rw [hb1_11.1]; norm_num
  have hst11 : rareStarved 11 10 5 1 = 1 := by rw [hst11_eq]; norm_num
  have htr11 : totalPatternRecallRate 11 10 5 1 = 10 / 11 := by
    rw [htr11_1, hst11] at htr11_diff
    norm_num at htr11_diff
    linarith
  exact ⟨hpart_a, ⟨hdep, hdist2, hdist1, hst2, hst1, hrr2, hrr1, htr2, htr1,
    hdep11, hdist11, hst11, htr11⟩⟩

/-- **Concrete Non-Vacuity Witness 1B (`d431` Shared Symmetric SPD `G⁻¹`-Sphere Jitter Rescue,
Dominant Confounder Suppression & `S³ ⊂ ℍ` `Foundation.Rung0.loheRHS` Torque — Theorem 1 Parts
(c1), (c2), (c4)):**
- Part `(c1)` `mahalNorm G = 1` chordal jitter-familiarity & `MotherPrimitive` `mahalBondEnergy`
  rescue on `G = twoSubspaceBath 7 1 P_dom` with `x_g = ![0, 1]`, `x_g_jit = ![(3/5)*√7, 4/5]`:
  exact `mahalNormSq G (x_g_jit - x_g) = 2/5 ≤ 2*(1 - 3/4)`, certifying
  `(3/4) ≤ mahalCos G x_g_jit x_g = 4/5` and
  `mahalBondEnergy G x_g_jit x_g - mahalBondEnergy G x_g x_g = 1/5`;
- Part `(c2)` two-subspace SPD pullback on `G = twoSubspaceBath 7 1 P_dom`, `q = ![3/5, 4/5]`,
  `z_a = ![1, 0]`: exact `mahalCos G q q = 1` vs. suppressed dominant confounder
  `mahalCos G z_a q = 3/11 < 3/5`;
- Part `(c4)` concrete `S³ ⊂ ℍ` Lohe witness at `θ_rep = π/6`: `loheRHS x_q (-x_q) = 0` vs.
  `‖loheRHS k_rep_q (-x_q)‖^2 = 1/4 > 0` (`loheRHS k_rep_q (-x_q) ≠ 0`). -/
example :
    let P_dom : Matrix (Fin 2) (Fin 2) ℝ := ![![1, 0], ![0, 0]]
    let G := twoSubspaceBath 7 1 P_dom
    let x_g : Fin 2 → ℝ := ![0, 1]
    let x_g_jit : Fin 2 → ℝ := ![(3 / 5) * Real.sqrt 7, 4 / 5]
    let q : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let z_a : Fin 2 → ℝ := ![1, 0]
    let x_q : ℍ := ⟨1, 0, 0, 0⟩
    let u_q : ℍ := ⟨0, 1, 0, 0⟩
    let k_rep_q := quatSphereArc x_q u_q (Real.pi / 6)
    mahalNorm G x_g = 1 ∧
    mahalNorm G x_g_jit = 1 ∧
    mahalNormSq G (x_g_jit - x_g) = 2 / 5 ∧
    (3 / 4 : ℝ) ≤ mahalCos G x_g_jit x_g ∧
    mahalBondEnergy G x_g_jit x_g - mahalBondEnergy G x_g x_g = 1 / 5 ∧
    mahalCos G q q = 1 ∧
    mahalCos G z_a q = 3 / 11 ∧
    |mahalCos G z_a q| < |dotProduct z_a q| ∧
    loheRHS x_q (-x_q) = 0 ∧
    ‖loheRHS k_rep_q (-x_q)‖ ^ 2 = 1 / 4 ∧
    loheRHS k_rep_q (-x_q) ≠ 0 := by
  dsimp only
  set P_dom : Matrix (Fin 2) (Fin 2) ℝ := ![![1, 0], ![0, 0]]
  set G := twoSubspaceBath 7 1 P_dom
  set x_g : Fin 2 → ℝ := ![0, 1]
  set x_g_jit : Fin 2 → ℝ := ![(3 / 5) * Real.sqrt 7, 4 / 5]
  set q : Fin 2 → ℝ := ![3 / 5, 4 / 5]
  set z_a : Fin 2 → ℝ := ![1, 0]
  set x_q : ℍ := ⟨1, 0, 0, 0⟩
  set u_q : ℍ := ⟨0, 1, 0, 0⟩
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  have hP : IsOrthProj P_dom := by
    refine ⟨?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom, Matrix.mul_apply, Fin.sum_univ_two]
  have hq_unit : dotProduct q q = 1 := by simp [q, dotProduct, Fin.sum_univ_two]; norm_num
  have hq_dom_eq : P_dom *ᵥ q = ![3 / 5, 0] := by
    ext i; fin_cases i <;> simp [P_dom, q, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hq_sub_eq : (1 - P_dom) *ᵥ q = ![0, 4 / 5] := by
    ext i; fin_cases i <;> simp [P_dom, q, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hq_dom_ne : P_dom *ᵥ q ≠ 0 := by
    intro h0; have := congrFun h0 0; rw [hq_dom_eq] at this; norm_num at this
  have hq_sub_ne : (1 - P_dom) *ᵥ q ≠ 0 := by
    intro h0; have := congrFun h0 1; rw [hq_sub_eq] at this; norm_num at this
  have hza_dom : P_dom *ᵥ z_a = z_a := by
    ext i; fin_cases i <;> simp [P_dom, z_a, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hza_unit : dotProduct z_a z_a = 1 := by simp [z_a, dotProduct, Fin.sum_univ_two]
  have hza_q : dotProduct z_a q = 3 / 5 := by simp [z_a, q, dotProduct, Fin.sum_univ_two]
  have hc2 := (asymmetric_key_repulsion_self_alienation_and_hoarding.2.2.2.1 P_dom hP q
    hq_unit hq_dom_ne hq_sub_ne).1 7 (by norm_num)
  have hGpd : G.PosDef := hc2.2.1
  have hGinv : G⁻¹ = twoSubspaceBath (1 / 7) 1 P_dom := by
    simpa [G] using
      (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP (lam_dom := 7) (lam_sub := 1)
        (by norm_num) one_pos).2.1
  have hGinv_mat : G⁻¹ = ![![1 / 7, 0], ![0, 1]] := by
    rw [hGinv]
    ext i j; fin_cases i <;> fin_cases j <;> simp [twoSubspaceBath, P_dom]
  have hxg_sq : mahalNormSq G x_g = 1 := by
    unfold mahalNormSq mahalInner
    rw [hGinv_mat]
    simp [x_g, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hxg_norm : mahalNorm G x_g = 1 := by
    unfold mahalNorm; rw [hxg_sq, Real.sqrt_one]
  have hxgj_sq : mahalNormSq G x_g_jit = 1 := by
    unfold mahalNormSq mahalInner
    rw [hGinv_mat]
    simp [x_g_jit, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    have h7 : Real.sqrt 7 * Real.sqrt 7 = 7 := Real.mul_self_sqrt (by norm_num)
    nlinarith
  have hxgj_norm : mahalNorm G x_g_jit = 1 := by
    unfold mahalNorm; rw [hxgj_sq, Real.sqrt_one]
  have hc1 := (asymmetric_key_repulsion_self_alienation_and_hoarding.2.2.1 G hGpd).2
    x_g x_g_jit hxg_norm hxgj_norm
  have hxg_cos : mahalCos G x_g_jit x_g = 4 / 5 := by
    unfold mahalCos mahalInner
    rw [hxg_norm, hxgj_norm, mul_one, div_one, hGinv_mat]
    simp [x_g, x_g_jit, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hxg_chord : mahalNormSq G (x_g_jit - x_g) = 2 / 5 := by
    rw [hc1.1, hxg_cos]; norm_num
  have hxg_gate : (3 / 4 : ℝ) ≤ mahalCos G x_g_jit x_g :=
    (hc1.2.2.2.2.2 (3 / 4)).mpr (by rw [hxg_chord]; norm_num)
  have hxg_bond : mahalBondEnergy G x_g_jit x_g - mahalBondEnergy G x_g x_g = 1 / 5 := by
    rw [hc1.2.2.2.1, hxg_chord]; norm_num
  have hc2_za := hc2.2.2.2.2.2.2.2 z_a hza_dom hza_unit
  have ha_val : euclidNorm (P_dom *ᵥ q) = 3 / 5 := by
    rw [hq_dom_eq]; unfold euclidNorm
    have : dotProduct (![3 / 5, 0] : Fin 2 → ℝ) ![3 / 5, 0] = (3 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [this, Real.sqrt_sq (by norm_num)]
  have hb_val : euclidNorm ((1 - P_dom) *ᵥ q) = 4 / 5 := by
    rw [hq_sub_eq]; unfold euclidNorm
    have : dotProduct (![0, 4 / 5] : Fin 2 → ℝ) ![0, 4 / 5] = (4 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [this, Real.sqrt_sq (by norm_num)]
  have hmahal_za : mahalCos G z_a q = 3 / 11 := by
    have h := hc2_za.1
    rw [hza_q, ha_val, hb_val] at h
    have hrad : (3 / 5 : ℝ) ^ 2 + 7 * (4 / 5 : ℝ) ^ 2 = (11 / 5 : ℝ) ^ 2 := by norm_num
    rw [hrad, Real.sqrt_sq (by norm_num)] at h
    norm_num at h
    exact h
  have hxq_norm : ‖x_q‖ = 1 := by rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]; simp [x_q]
  have huq_norm : ‖u_q‖ = 1 := by rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]; simp [u_q]
  have hxu_q : inner ℝ x_q u_q = 0 := by rw [Quaternion.inner_def]; simp [x_q, u_q]
  have hc4 := asymmetric_key_repulsion_self_alienation_and_hoarding.2.2.2.2.2
    x_q u_q (Real.pi / 6) (Real.pi / 6) hxq_norm huq_norm hxu_q
  have hlohe_sq : ‖loheRHS (quatSphereArc x_q u_q (Real.pi / 6)) (-x_q)‖ ^ 2 = 1 / 4 := by
    rw [hc4.2.2.2.1, Real.sin_pi_div_six]; norm_num
  have hlohe_nz := (hc4.2.2.2.2.2.2 (by linarith) (by linarith)).2
  exact ⟨hxg_norm, hxgj_norm, hxg_chord, hxg_gate, hxg_bond,
    hc2.2.2.2.2.2.1, hmahal_za, (hc2_za.2.2 (by norm_num)).2 (by rw [hza_q]; norm_num),
    hc4.2.2.1, hlohe_sq, hlohe_nz⟩

/-- **Concrete Non-Vacuity Witness 2 (`d432 Probe B` `M = 12, N_tgt = 4, L = 128` Overwrite Wall
vs. `I_outer ⊕ Q_in` Exact Retention, Non-Trivial Inner Motion, Filler Transparency, Non-Abelian
`SO(3)`/`SU(2)` Inner Slots & Active `Foundation.Rung0.loheRHS` Inner Fiber Flow):**
Instantiates Theorem 2 with:
- Unfactored FIFO bank (`M = 12`, `targets = [0, 1, 2, 3]`, `distractors = List.range' 4 128`):
  stores `4/4` initially, suffers partial eviction (`2/4`, loss `2`) at `L = 10`, and collapses to
  exact `0/4` targets at `L = 128`;
- Single-slot contractive EMA (`lam = 1/2`, `s₀ = ![1, 0]`, `d _ = ![0, 1]`): decays exponentially
  to `(1/2) ^ 128 < 1 / 1000` at `L = 128`;
- Subspace-factored `I_outer ⊕ Q_in` (`d_out = 2`, `d_in = 4`, `h_out = ![3, 7]`): over `L = 128`
  orthogonal steps (`127` alternating non-commuting `SU(2)` rotations `qI, qJ` + `1` transparent
  filler step `1` at `t = 127`), retains exact `outerProj = ![3, 7]` (`0` outer drift,
  `outerProbeEnergy = -58`) while landing at a **non-identity inner state**
  `innerQuat = -qJUnit ≠ 1` (`innerProj ≠ innerProj z₀`), satisfies exact filler transparency
  (`commitBlockOp 1 *ᵥ z = z`), lifts non-commuting `SO(3)` and `SU(2)` inner rotations, AND drives
  the exact continuous-time `0_outer ⊕ loheRHS` joint ODE with active non-vanishing `loheRHS ≠ 0`
  on the inner `S³ ⊂ ℍ` fiber (`p₀ = ![1/4, 1/4, 1/4, 1/4]`, `s = ![1, 0, 0, 0]`). -/
example :
    let targets : List ℕ := [0, 1, 2, 3]
    let dist10 : List ℕ := List.range' 4 10
    let dist128 : List ℕ := List.range' 4 128
    let s₀ : Fin 2 → ℝ := ![1, 0]
    let d_ema : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
    let h_out : Fin 2 → ℝ := ![3, 7]
    let Qs : ℕ → Matrix (Fin 4) (Fin 4) ℝ := fun t =>
      if t = 127 then 1
      else if t % 2 = 0 then quatLeftMat SpineSU2.qI else quatLeftMat qJUnit
    let z₀ : Fin (2 + 4) → ℝ := concatVec h_out (quatVec (1 : ℍ))
    let p₀ : Fin 4 → ℝ := ![1 / 4, 1 / 4, 1 / 4, 1 / 4]
    let s_drv : Fin 4 → ℝ := ![1, 0, 0, 0]
    let γ := jointCommitFiberCurve h_out p₀ s_drv
    -- (a) Unfactored FIFO M = 12 overwrite wall + continuous EMA decay at L = 128
    (survivingTargets targets (fifoWriteAll 12 [] targets) = 4 ∧
      survivingTargets targets (fifoWriteAll 12 [] (targets ++ dist10)) = 2 ∧
      survivingTargets targets (fifoWriteAll 12 [] (targets ++ dist128)) = 0 ∧
      dotProduct (emaSingleSlot (1 / 2) s₀ d_ema 128) s₀ = (1 / 2 : ℝ) ^ 128 ∧
      dotProduct (emaSingleSlot (1 / 2) s₀ d_ema 128) s₀ < 1 / 1000) ∧
    -- (b) I_outer ⊕ Q_in exact 0-drift retention + non-identity inner state at L = 128, filler transparency, non-Abelian SO(3)/SU(2), & loheRHS ODE
    (outerProj (iterBlockOp (d_out := 2) Qs 128 z₀) = h_out ∧
      euclidNorm (outerProj (iterBlockOp (d_out := 2) Qs 128 z₀) - outerProj z₀) = 0 ∧
      innerQuat (iterBlockOp (d_out := 2) Qs 128 z₀) = -qJUnit ∧
      innerProj (iterBlockOp (d_out := 2) Qs 128 z₀) ≠ innerProj z₀ ∧
      outerProbeEnergy h_out (iterBlockOp (d_out := 2) Qs 128 z₀) = -(58 : ℝ) ∧
      commitBlockOp (d_out := 2) (1 : Matrix (Fin 4) (Fin 4) ℝ) *ᵥ z₀ = z₀ ∧
      commitBlockOp (d_out := 2) (gaugeRot01 3) * commitBlockOp (d_out := 2) (gaugeRot12 3)
        ≠ commitBlockOp (d_out := 2) (gaugeRot12 3) * commitBlockOp (d_out := 2) (gaugeRot01 3) ∧
      commitBlockOp (d_out := 2) (quatLeftMat SpineSU2.qI) * commitBlockOp (d_out := 2) (quatLeftMat qJUnit)
        ≠ commitBlockOp (d_out := 2) (quatLeftMat qJUnit) * commitBlockOp (d_out := 2) (quatLeftMat SpineSU2.qI) ∧
      HasDerivAt (fun t : ℝ => outerProj (γ t)) (0 : Fin 2 → ℝ) 0 ∧
      HasDerivAt (fun t : ℝ => innerQuat (γ t))
        (loheRHS (oscContQuat p₀ s_drv 0) (-diagDriveQuat s_drv (oscContQuat p₀ s_drv 0))) 0 ∧
      loheRHS (oscContQuat p₀ s_drv 0) (-diagDriveQuat s_drv (oscContQuat p₀ s_drv 0)) ≠ 0) := by
  dsimp only
  set targets : List ℕ := [0, 1, 2, 3]
  set dist10 : List ℕ := List.range' 4 10
  set dist128 : List ℕ := List.range' 4 128
  set s₀ : Fin 2 → ℝ := ![1, 0]
  set d_ema : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
  set h_out : Fin 2 → ℝ := ![3, 7]
  set Qs : ℕ → Matrix (Fin 4) (Fin 4) ℝ := fun t =>
    if t = 127 then 1
    else if t % 2 = 0 then quatLeftMat SpineSU2.qI else quatLeftMat qJUnit
  set z₀ : Fin (2 + 4) → ℝ := concatVec h_out (quatVec (1 : ℍ))
  set p₀ : Fin 4 → ℝ := ![1 / 4, 1 / 4, 1 / 4, 1 / 4]
  set s_drv : Fin 4 → ℝ := ![1, 0, 0, 0]
  have ht_nd : targets.Nodup := by decide
  have hdisj_range : ∀ n : ℕ, ∀ x ∈ targets, x ∉ List.range' 4 n := by
    intro n x hx hmem
    rw [List.mem_range'] at hmem
    obtain ⟨k, _, rfl⟩ := hmem
    simp [targets] at hx
    omega
  have ha1_10 := subspace_factored_commit_slot_retention_and_filler_invariance.1.1
    12 targets dist10 (by simp [targets]) (by simp [targets]) ht_nd (hdisj_range 10)
  have ha1_128 := subspace_factored_commit_slot_retention_and_filler_invariance.1.1
    12 targets dist128 (by simp [targets]) (by simp [targets]) ht_nd (hdisj_range 128)
  have hsurv10 : survivingTargets targets (fifoWriteAll 12 [] (targets ++ dist10)) = 2 := by
    have h := (ha1_10.2.2.2.2.2 (by simp [targets, dist10]) (by simp [dist10])).1
    simpa [dist10] using h
  have hsurv128 : survivingTargets targets (fifoWriteAll 12 [] (targets ++ dist128)) = 0 :=
    ha1_128.2.2.2.2.1 (by simp [dist128])
  have ha2 := subspace_factored_commit_slot_retention_and_filler_invariance.1.2
    (1 / 2) s₀ d_ema (by norm_num) (by norm_num)
    (fun _ => by simp [d_ema, s₀, dotProduct, Fin.sum_univ_two])
  have hema_eq : dotProduct (emaSingleSlot (1 / 2) s₀ d_ema 128) s₀ = (1 / 2 : ℝ) ^ 128 := by
    rw [ha2.1 128]
    have hs0_dot : dotProduct s₀ s₀ = 1 := by simp [s₀, dotProduct, Fin.sum_univ_two]
    rw [hs0_dot, mul_one]; norm_num
  have hema_lt : dotProduct (emaSingleSlot (1 / 2) s₀ d_ema 128) s₀ < 1 / 1000 := by
    rw [hema_eq]
    have h10 : (1 / 2 : ℝ) ^ 10 < 1 / 1000 := by norm_num
    have hle : (1 / 2 : ℝ) ^ 128 ≤ (1 / 2 : ℝ) ^ 10 :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
    exact lt_of_le_of_lt hle h10
  have hb1 := subspace_factored_commit_slot_retention_and_filler_invariance.2.2.1 Qs 128 z₀
  have hb2 := subspace_factored_commit_slot_retention_and_filler_invariance.2.2.2.1 z₀
  have hb3_so3 := subspace_factored_commit_slot_retention_and_filler_invariance.2.2.2.2.1 2 3 (by omega)
  have hb3_su2 := subspace_factored_commit_slot_retention_and_filler_invariance.2.2.2.2.2.1 2
  have hp₀ : IsPosProb p₀ := by
    refine ⟨fun i => by fin_cases i <;> norm_num [p₀], by simp [p₀, Fin.sum_univ_four]; norm_num⟩
  have hb3_ode := subspace_factored_commit_slot_retention_and_filler_invariance.2.2.2.2.2.2
    2 h_out p₀ s_drv hp₀
  have hout_z0 : outerProj z₀ = h_out := outerProj_concat_local h_out _
  have hprobe_val : outerProbeEnergy h_out (iterBlockOp (d_out := 2) Qs 128 z₀) = -(58 : ℝ) := by
    rw [(hb1.2.2.2.2.1 h_out).2, hout_z0]
    simp [h_out, dotProduct, Fin.sum_univ_two]
    norm_num
  have hchain4 : ∀ m : ℕ, 4 * m ≤ 124 → matChain Qs (4 * m) = quatLeftMat ((-1 : ℍ) ^ m) := by
    intro m
    induction m with
    | zero => intro _; simpa [matChain] using quatLeftMat_one.symm
    | succ k ih =>
      intro hk
      have hk_prev : 4 * k ≤ 124 := by omega
      have hprev : matChain Qs (4 * k) = quatLeftMat ((-1 : ℍ) ^ k) := ih hk_prev
      have hstep : 4 * (k + 1) = 4 * k + 1 + 1 + 1 + 1 := by omega
      rw [hstep, matChain, matChain, matChain, matChain, hprev]
      have hq0 : Qs (4 * k) = quatLeftMat SpineSU2.qI := by
        have h1 : 4 * k ≠ 127 := by omega
        have h2 : (4 * k) % 2 = 0 := by omega
        simp [Qs, h1, h2]
      have hq1 : Qs (4 * k + 1) = quatLeftMat qJUnit := by
        have h1 : 4 * k + 1 ≠ 127 := by omega
        have h2 : (4 * k + 1) % 2 ≠ 0 := by omega
        simp [Qs, h1, h2]
      have hq2 : Qs (4 * k + 1 + 1) = quatLeftMat SpineSU2.qI := by
        have h1 : 4 * k + 1 + 1 ≠ 127 := by omega
        have h2 : (4 * k + 1 + 1) % 2 = 0 := by omega
        simp [Qs, h1, h2]
      have hq3 : Qs (4 * k + 1 + 1 + 1) = quatLeftMat qJUnit := by
        have h1 : 4 * k + 1 + 1 + 1 ≠ 127 := by omega
        have h2 : (4 * k + 1 + 1 + 1) % 2 ≠ 0 := by omega
        simp [Qs, h1, h2]
      rw [hq0, hq1, hq2, hq3, ← quatLeftMat_mul, ← quatLeftMat_mul, ← quatLeftMat_mul,
        ← quatLeftMat_mul]
      have hcyc : qJUnit * (SpineSU2.qI * (qJUnit * SpineSU2.qI)) = (-1 : ℍ) := by
        ext <;> simp [SpineSU2.qI, qJUnit]
      rw [← mul_assoc, ← mul_assoc, ← mul_assoc, show qJUnit * SpineSU2.qI * qJUnit * SpineSU2.qI
        = qJUnit * (SpineSU2.qI * (qJUnit * SpineSU2.qI)) by simp [mul_assoc], hcyc, pow_succ']
  have hchain128 : matChain Qs 128 = quatLeftMat (-qJUnit) := by
    have h124 : matChain Qs 124 = quatLeftMat (-1 : ℍ) := by
      have h := hchain4 31 (by omega)
      have hpow : (-1 : ℍ) ^ 31 = (-1 : ℍ) := by
        rw [show (31 : ℕ) = 2 * 15 + 1 by norm_num, pow_succ, pow_mul]
        norm_num
      rwa [hpow] at h
    change matChain Qs (124 + 1 + 1 + 1 + 1) = quatLeftMat (-qJUnit)
    rw [matChain, matChain, matChain, matChain, h124]
    have hq124 : Qs 124 = quatLeftMat SpineSU2.qI := by simp [Qs]
    have hq125 : Qs 125 = quatLeftMat qJUnit := by simp [Qs]
    have hq126 : Qs 126 = quatLeftMat SpineSU2.qI := by simp [Qs]
    have hq127 : Qs 127 = 1 := by simp [Qs]
    rw [hq124, hq125, hq126, hq127, Matrix.one_mul, ← quatLeftMat_mul, ← quatLeftMat_mul,
      ← quatLeftMat_mul]
    have hprod : SpineSU2.qI * (qJUnit * (SpineSU2.qI * (-1 : ℍ))) = -qJUnit := by
      ext <;> simp [SpineSU2.qI, qJUnit]
    rw [hprod]
  have hinner_quat : innerQuat (iterBlockOp (d_out := 2) Qs 128 z₀) = -qJUnit := by
    unfold innerQuat
    rw [hb1.2.2.2.1, hchain128]
    have hin_z0 : innerProj z₀ = quatVec (1 : ℍ) := innerProj_concat_local h_out _
    rw [hin_z0, quatLeftMat_mulVec_quatVec, mul_one]
    ext <;> rfl
  have hinner_ne : innerProj (iterBlockOp (d_out := 2) Qs 128 z₀) ≠ innerProj z₀ := by
    intro heq
    have hq_eq : innerQuat (iterBlockOp (d_out := 2) Qs 128 z₀) = innerQuat z₀ := by
      unfold innerQuat; rw [heq]
    have hin_z0_q : innerQuat z₀ = (1 : ℍ) := by
      unfold innerQuat; rw [innerProj_concat_local]; ext <;> rfl
    rw [hinner_quat, hin_z0_q] at hq_eq
    have hre := congrArg (fun q : ℍ => q.re) hq_eq
    simp [qJUnit] at hre
  have hlohe_nz := hb3_ode.2 0 1 (by norm_num [s_drv]) 0
  exact ⟨⟨by simpa [targets] using ha1_128.2.2.1, hsurv10, hsurv128, hema_eq, hema_lt⟩,
    ⟨by rw [hb1.2.1, hout_z0], hb1.2.2.1, hinner_quat, hinner_ne, hprobe_val, hb2.1,
      hb3_so3.2.2.2.2.2.2.2.1, hb3_su2.2.2.2.2.2.2.1,
      (hb3_ode.1 0).2.1, (hb3_ode.1 0).2.2.2.2.2.2.1, hlohe_nz⟩⟩

end NonVacuityWitnesses

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS — BOTH `.rooted`)
    ============================================================================ -/

def node_asymmetric_key_repulsion_self_alienation_and_hoarding : NodeMeta :=
  { decl := ``asymmetric_key_repulsion_self_alienation_and_hoarding, rung := 0, kind := .proven,
    root := .rooted,
    title := "ASYMMETRIC KEY-REPULSION SELF-ALIENATION, FINITE-BUDGET HUB HOARDING & SYMMETRIC SPD METRIC RESCUE (LOHERHS & MOTHERPRIMITIVE ROOTING) - proves: (a) unit-sphere geodesic repulsion by theta_rep > 0 under opposite-arc repeat-query jitter theta_jit >= 0 (theta_rep + theta_jit <= pi) drops cosine from cos(theta_jit) to cos(theta_rep + theta_jit), raises MotherPrimitive familiarityBondEnergy, and crosses every familiarity gate h_bar in (cos(theta_rep + theta_jit), cos(theta_jit)]; (b) round-robin multi-pass hub allocation depletePasses M K_hub d = M - min(M, K_hub*d) stores distinctHubsAccommodated = min(M, K_hub) distinct hubs on pass 1 (for d >= 1) and yields exact rare starvation min(K_rare, K_hub*d + K_rare - M), strictly starving rare patterns and lowering rare/total recall whenever K_hub + K_rare <= M < K_hub*d_hoard + K_rare (d_hoard >= 2, K_rare > 0) while aligned familiarity (d = 1) allocates K_hub hub registers with 0 starvation and 100% recall; and (c) shared symmetric SPD pullback W^T W = G^-1 restores exact self-retrieval mahalCos G x x = 1, exact G^-1-sphere jitter familiarity preservation h_bar <= mahalCos G x_jit x iff mahalNormSq G (x_jit - x) <= 2*(1 - h_bar) with MotherPrimitive mahalBondEnergy weld, two-subspace G(kappa) = I + (kappa - 1) P_dom dominant confounder suppression O(1/sqrt(kappa)), and S^3 quaternion Spine rooting loheRHS k (-k) = 0 vs nonzero restoring torque ||loheRHS k (-x)||^2 = 1 - <k,x>^2 > 0 iff |<k,x>| < 1",
    paper := "SelfAlienationAndSymmetricHoardingLaw.lean; MetricCompatibilityAndShrinkage.lean; CacheBurstinessPortalAndLoopClosure.lean; BridgeLohe.lean; MotherPrimitive.lean" }

def node_subspace_factored_commit_slot_retention_and_filler_invariance : NodeMeta :=
  { decl := ``subspace_factored_commit_slot_retention_and_filler_invariance, rung := 0, kind := .proven,
    root := .rooted,
    title := "SUBSPACE-FACTORED COMMIT-SLOT RETENTION, FILLER TRANSPARENCY & CONTINUOUS-TIME LOHE FIBER FLOW (LOHERHS & MOTHERPRIMITIVE ROOTING) - proves: (a) unfactored finite-capacity FIFO bank of capacity M >= 1 storing N_tgt distinct targets followed by L disjoint distractors retains min(N_tgt, M - min(M, L)) targets (exact 0 survival for all L >= M and strict eviction loss L + N_tgt - M > 0 for M - N_tgt < L < M), while contractive single-slot EMA under orthogonal distractors decays exponentially as (1 - lam)^L * ||s_0||^2 -> 0 (and for s_0 != 0 strictly decays with horizon L > log(1/eps)/lam forcing < eps * ||s_0||^2); and (b) block-diagonal commit operators commitBlockOp Q_in = I_outer (+) Q_in form an orthogonal-preserving monoid with exact 0 outer drift outerProj (iterBlockOp Q L z) = outerProj z and exact MotherPrimitive outerProbeEnergy conservation for all lags L, exact filler transparency (Q_bg = I fixes joint state and cancels across arbitrary interleaved filler blocks), simultaneous non-Abelian SO(d_in) (d_in >= 3) and SU(2) in SO(4) inner expressivity, and exact continuous-time joint ODE d/dtau (h_out (+) q(tau)) = 0_outer (+) loheRHS(q(tau), -diag(s) q(tau)) on Fin(d_out + 4) with non-vanishing inner Lohe velocity whenever s is non-constant",
    paper := "SelfAlienationAndSymmetricHoardingLaw.lean; ContinuousCurveFiberSymbolicTransport.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; MotherPrimitive.lean; ChiralStrategyAndGaugeComposition.lean" }

end Foundation.Rung0.SelfAlienationAndSymmetricHoardingLaw
