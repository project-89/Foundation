/-
Rung 0 (substrate) — UNSUPERVISED CONTEXT-ROUTED LOCAL FIBER SELECTION, TWO-SUBSPACE
MAHALANOBIS GOLDILOCKS SPECTRAL BAND, AND LINEAR MIXTURE TOP-1 PRESERVATION VS.
ADDITIVE GIBBS LOG-TILTING INVERSION
(Wave 16-B formalization closing Weld 2 against the oracle-routing / static-midpoint wall in
`d430 TG4` & `Platonic W4`, and formalizing the geometric laws motivated by cross-family empirical
findings in `d430 TG1` (`m8`) and `d430 TG6` (`M10` Gibbs-tilting Top-1 regression vs. `D7`
linear-mixture Top-1 preservation); rooted onto `MotherPrimitive`,
`ContinuousCurveFiberSymbolicTransport`, `FoldCoreGaugeCapitalBridge`,
`MetricCompatibilityAndShrinkage`, and `CacheBurstinessPortalAndLoopClosure`).

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; both `.rooted`; zero `sorry`,
zero custom axioms):

1. **Unsupervised Context-Routed Local Fiber Selection (`context_routed_local_fiber_selection`,
   `.rooted` via `MotherPrimitive.motherEnergy`, `procrustesBondCoupling : Coupling (Fin 2)`,
   `ContinuousCurveFiberSymbolicTransport`, & `FoldCoreGaugeCapitalBridge`):**
   Replaces the runtime oracle domain index in Wave 14 Theorem 4's affine fiber-localized involution
   with deterministic nearest-centroid Voronoi routing over a given codebook `(c, m, P)`:
   - **(a) Unsupervised Query-Driven `MotherPrimitive` Resonance Routing & Cold-Index Coherence Capital:**
     Defines `contextBondEnergy q c_vec := geomContextEnergy q c_vec` via `MotherPrimitive.motherEnergy`
     on `procrustesBondCoupling : Coupling (Fin 2)` with unitary identity connection
     `procrustesConn (N := 1) 1` (equaling `-dotProduct q c_vec` identically), and defines the
     deterministic zero-oracle router `contextRouter hk c q := argminScore hk (fun i => contextBondEnergy q (c i))`
     taking ONLY the centroid codebook `c : Fin k → Fin D → ℝ` and unlabelled query `q : Fin D → ℝ`:
     - On unit centroids (`∀ i, dotProduct (c i) (c i) = 1`): exact separation equivalence
       `δ_sep ≤ euclidNorm (c i - c j) ↔ dotProduct (c i) (c j) ≤ 1 - δ_sep ^ 2 / 2` (for `0 ≤ δ_sep`),
       and exact energy–dot–squared-distance Voronoi identity for ALL `q : Fin D → ℝ` (unit or non-unit):
       `contextBondEnergy q (c j) - contextBondEnergy q (c i) = dotProduct q (c i) - dotProduct q (c j) = (1 / 2) * (euclidNorm (q - c j) ^ 2 - euclidNorm (q - c i) ^ 2)`;
     - Whenever `∀ j ≠ iStar, dotProduct q (c j) < dotProduct q (c iStar)`, `contextRouter hk c q = iStar`;
     - Whenever `∀ j ≠ iStar, δ_sep ≤ euclidNorm (c iStar - c j)` and `euclidNorm (q - c iStar) < δ_sep / 2`,
       every rival `j ≠ iStar` satisfies the exact sharp positive routing margin
       `0 < (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar)) ≤ contextBondEnergy q (c j) - contextBondEnergy q (c iStar)`
       and `contextRouter hk c q = iStar` uniquely with ZERO runtime oracle index;
     - `FoldCoreGaugeCapitalBridge` cold-index bridge: orthonormal centroids attain `δ_sep = √2`,
       cold-index coherence capital `participationRatio (gramMatrix c) = k` (attaining
       `FoldCoreGaugeCapitalBridge`'s upstream `PR ≤ k` ceiling), exact `contextBondEnergy` softmax
       concentration at query `q = c iStar`
       (`exp(-β * contextBondEnergy (c iStar) (c iStar)) / ∑ j, exp(-β * contextBondEnergy (c iStar) (c j)) = coldRadarTargetProb k β`,
       strictly `> 1 / k` for `0 < β`, `2 ≤ k`), and zero-oracle routing on every ball
       `euclidNorm (q - c iStar) < √2 / 2`; conversely, identical-centroid collapse `c_col := fun _ => u`
       forces `participationRatio (gramMatrix c_col) = 1` and identically zero routing margin across all queries;
   - **(b) Zero-Error End-to-End Unsupervised Local Fiber & `GaugeFoldState` Recovery:**
     - Exact `FoldCoreGaugeCapitalBridge.GaugeFoldState` representation: for every `m` and orthogonal projector
       `P` (`IsOrthProjector P`), `affineReflectPacket m P := ⟨1 - 2 • P, 2 • (P *ᵥ m)⟩` lies in `O(D) ⋉ ℝ^D`
       (`IsOrthogonal (affineReflectPacket m P).R`), is an exact monoid involution
       `gaugeFoldComp pkt pkt = gaugeFoldId D`, and satisfies `gaugeFoldAction pkt x = affineReflect m P x`;
     - Composing `contextRouter hk c q` with `affineReflect` (`routedAffineReflect hk c m P q x`, ZERO oracle!)
       yields exact zero bilateral swap error (`routedAffineReflect ... a = b ∧ ... b = a`), global Euclidean
       isometric involution, midpoint fixation, and neutral-subspace preservation for every query inside the
       `δ_sep / 2` basin;
     - Consuming Wave 14 `origin_reflection_obstruction_and_affine_fiber_involution`: across `k` orthogonal
       equal-norm polarity axes `e : Fin k → Fin D → ℝ` and unlabelled perturbed queries `q i`
       (`euclidNorm (q i - c i) < δ_sep / 2`), BOTH the shared rank-`k` fiber projector `fiberProjector e`
       AND local rank-1 projectors `vecMulVec (e i) (e i)` achieve **exact zero** end-to-end swap residual
       (`0`) with ZERO runtime oracle index—breaking every global origin-anchored Householder reflection's
       `(1 - 1 / k) * ∑ ‖a_i - b_i‖² + 4 * ∑ (m_i ⬝ᵥ u)²` obstruction floor (strictly `> 0` for `2 ≤ k`);
   - **(c) Sharp Boundary Failure, Exact Pythagorean Misrouting Swap-Error Law & Adversarial Converse:**
     - Along the chord `chordQuery (c iStar) (c j) t := (1 - t) • c iStar + t • c j` (`δ_ij := euclidNorm (c iStar - c j)`):
       exact distance and energy margin `((1 - 2 * t) / 2) * δ_ij ^ 2`;
     - At exact half-separation `t = 1 / 2` (`pairMidpoint (c iStar) (c j)`), distance to both centroids is
       `δ_ij / 2` and the routing margin vanishes identically (`contextBondEnergy q_mid (c j) = contextBondEnergy q_mid (c iStar)`);
       and on the unit sphere `S^{D-1}`, `unitVec (c iStar + c j)` (`c iStar + c j ≠ 0`) achieves exact unit
       norm and identically vanishing margin;
     - For ANY `t > 1 / 2` (`c iStar ≠ c j`), `δ_ij / 2 < euclidNorm (q - c iStar)` and
       `contextRouter hk c (chordQuery (c iStar) (c j) t) ≠ iStar`; when `(iStar, j)` attains minimum separation
       `δ_sep`, every `t ∈ (1 / 2, 3 / 2)` (in particular every `t ∈ (1 / 2, 1]`) strictly misroutes to `j`;
     - Exact Pythagorean misrouting swap-error law: whenever `contextRouter hk c q = j` (`IsOrthProjector (P j)`),
       `routedAffineReflect hk c m P q a - b = 2 • ((1 - P j) *ᵥ d - P j *ᵥ (m iStar - m j))`,
       `‖err‖² = 4 * (‖(1 - P j) *ᵥ d‖² + ‖P j *ᵥ (m iStar - m j)‖²)`, giving the sharp iff
       `0 < euclidNorm err ↔ (P j *ᵥ d ≠ d ∨ P j *ᵥ (m iStar - m j) ≠ 0)` (with explicit specializations for
       orthogonal misrouted polarity axes `P j *ᵥ d = 0` and shared-projector midpoint shifts `P j *ᵥ d = d`).

2. **Two-Subspace Moderate-`κ` Mahalanobis Goldilocks Spectral Band & Linear Mixture Top-1 Preservation
   vs. Additive Gibbs Log-Tilting Inversion (`mahalanobis_goldilocks_kappa_and_mixture_top1_preservation`,
   `.rooted` via `MotherPrimitive.motherEnergy`, `MetricCompatibilityAndShrinkage`, &
   `CacheBurstinessPortalAndLoopClosure`):**
   - **(a) Two-Subspace Moderate-`κ` Goldilocks Spectral Band (`d430 TG1` `m8`):**
     On `goldilocksBath κ P_dom := twoSubspaceBath κ 1 P_dom` (`IsOrthProj P_dom`, `0 < κ`, scale-invariant
     to arbitrary `twoSubspaceBath lam_dom lam_sub P_dom` at `κ = lam_dom / lam_sub`, rooted to
     `MotherPrimitive` via Wave 15 `mahalBondEnergy`, and reducing to Euclidean `unitCos` at `κ = 1`):
     - For target `h` and query `q` with nonzero dominant & sub-dominant projections (`a_h, b_h, a_q, b_q > 0`,
       `s_dom = ⟨P_dom h, P_dom q⟩`, `s_sub = ⟨(1 - P_dom) h, (1 - P_dom) q⟩`), unit dominant hub distractor
       `z_dom` (`c_dom = ⟨z_dom, q⟩`), and unit sub-dominant distractor `z_sub` (`c_sub = ⟨z_sub, q⟩`):
       exact closed forms for all three `mahalCos` scores (including the explicit dominant/sub-dominant
       summand split of `mahalCos h q`), strict monotonic decay of `|mahalCos z_dom q|` at
       rate `O(1 / √κ)` → `0`, `O(1 / κ)` decay of the dominant-signal summand in `mahalCos h q`, strict
       monotonic rise of `mahalCos z_sub q` (for `c_sub > 0`), and exact hard PC-deletion (`κ → ∞`) limits
       `unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)` and `unitCos z_sub ((1 - P_dom) *ᵥ q)`;
     - Sharp closed-form lower bound `κ_min := goldilocksKappaMin a_h b_h s_dom s_sub c_dom`: whenever
       `0 ≤ s_dom`, `0 < s_sub`, and unwhitened fails/ties (`unitCos h q ≤ |unitCos z_dom q|`),
       `1 ≤ κ_min` (strictly `1 < κ_min` on strict failure), `|mahalCos z_dom q| < mahalCos h q ↔ κ_min < κ`
       for ALL `κ ≥ 1` (and for ALL `κ > 0` whenever `s_dom ≤ |c_dom| * a_h`);
     - Sharp closed-form upper bound `κ_max := goldilocksKappaMax a_h b_h s_dom s_sub c_sub`: whenever
       `0 < s_dom`, `0 ≤ s_sub`, `0 < c_sub`, and hard PC deletion fails
       (`unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q)`), `0 < κ_max` and
       for ALL `κ > 0`, `mahalCos z_sub q < mahalCos h q ↔ κ < κ_max` and
       `mahalCos h q < mahalCos z_sub q ↔ κ_max < κ`;
     - **Conditional band characterization & sufficient non-emptiness criterion:** every
       `κ ∈ (κ_min, κ_max)` (conditional on `κ_min < κ_max`; empty if `κ_min ≥ κ_max`, see SCOPE)
       simultaneously beats BOTH `z_dom` (where unwhitened `κ = 1` fails) AND `z_sub` (where hard PC
       deletion `κ = ∞` fails); moreover, at the unique distractor-crossover scale `κ_bal := (c_dom / c_sub)²`
       where `|mahalCos z_dom q| = mahalCos z_sub q`, whenever `1 ≤ κ_bal` and
       `c_dom² * (a_h² + κ_bal * b_h²) < (s_dom + κ_bal * s_sub)²`, we prove `1 < κ_min < κ_bal < κ_max`
       directly (sufficient, not necessary, for band non-emptiness);
     - Constructive universal realization for EVERY orthogonal projector `P_dom` admitting 1 unit dominant
       vector `u_dom` and 2 orthonormal sub-dominant vectors `e₁, e₂` (i.e., `rank(P_dom) ≥ 1` and
       `corank(P_dom) ≥ 2`, achievable for every `D ≥ 3`), exhibiting `κ_min = 10 < 16 < κ_max < 100`;
   - **(b) Linear Probability Mixture Uniform Top-1 Preservation vs. Additive Gibbs Tilting Non-Uniform Inversion
     (`d430 TG6` `M10`/`D7`, welded to Wave 15 `unigram_cache_vs_geometric_context_separation`):**
     - **(b1) Exact sharp uniform Top-1 preservation for convex linear mixtures `linearMix p_base p_geom α`:**
       For any `IsProbDist p_base` with confident Top-1 `wStar` satisfying `∀ w ≠ wStar, δ ≤ p_base wStar - p_base w`
       (`0 < δ`), ANY `IsProbDist p_geom`, and `0 ≤ α ≤ 1`:
       `IsProbDist (linearMix p_base p_geom α)` and
       `δ - α * (δ + 1) ≤ linearMix p_base p_geom α wStar - linearMix p_base p_geom α w`, so `wStar` remains
       strict global Top-1 **uniformly over EVERY `p_geom`** whenever `0 ≤ α < δ / (δ + 1)`. Proves runner-up
       gap attainment when `∃ w' ≠ wStar`, AND proves exact **double sharpness** whenever
       `p_base wStar - p_base w₂ = δ` (`w₂ ≠ wStar`): both point-mass `δ_{w₂}` (exact tie at `α = δ / (δ + 1)`,
       strict flip for all `α ∈ (δ / (δ + 1), 1]`) AND (under `IsPosProbDist p_base`) strictly positive
       Wave 15 `MotherPrimitive` Gibbs pullbacks `geomContextProb p_base β b u` (strict flip for EVERY
       `α ∈ (δ / (δ + 1), 1]` at sufficiently large finite `β > 0`);
     - **(b2) Wave 15 novel-token victory weld:** consuming `unigram_cache_vs_geometric_context_separation`,
       on any unseen zero-count novel token `w` (`q_cache w = 0`) with `p_base w < p_geom w`, for `0 < α < 1`
       and `0 < lam < 1`, `linearMix p_base p_geom α` strictly beats `p_base` (`> 0`) and strictly beats
       `cacheMix p_base q_cache lam` in log-likelihood by exact margin
       `(log p_mix(w) - log p_base(w)) + |log (1 - lam)| > |log (1 - lam)|`
       (simultaneously with strict global Top-1 preservation of `wStar` whenever `0 < α < δ / (δ + 1)`);
     - **(b3) Exact pairwise additive Gibbs log-tilting inversion threshold:** for
       `p_tilt := geomContextProb p_base β b u` (`IsPosProbDist p_base`) rooted to `MotherPrimitive` bond
       energy `geomContextEnergy b (u w) = -⟨b, u w⟩`, for ANY rival `w'` with higher alignment
       `⟨b, u wStar⟩ < ⟨b, u w'⟩`, the **pairwise** probability ordering between `wStar` and `w'` inverts
       (`p_tilt wStar < p_tilt w'`) **if and only if**
       `gibbsFlipBeta p_base b u wStar w' := log (p_base wStar / p_base w') / (⟨b, u w'⟩ - ⟨b, u wStar⟩) < β`
       (exact pairwise tie at `=`, pairwise order `p_tilt w' < p_tilt wStar` preserved iff `β < β_flip`),
       with `0 < β_flip` whenever `p_base w' < p_base wStar`;
     - **(b4) Uniform-vs-non-uniform Top-1 asymmetry:** whereas `linearMix` preserves global Top-1 `wStar`
       **uniformly** over ALL `IsProbDist p_geom` for every `0 ≤ α < δ / (δ + 1)` depending ONLY on `δ`,
       for additive Gibbs log-tilting **NO `β > 0` preserves global Top-1 uniformly** over unconstrained
       alignments `(b, u)`: for EVERY `IsPosProbDist p_base`, EVERY rival `w' ≠ wStar`, and EVERY `β > 0`,
       there exist 1D `(b : Fin 1 → ℝ)` and `(u : Fin V → Fin 1 → ℝ)` with `gibbsFlipBeta < β` and
       `geomContextProb p_base β b u wStar < geomContextProb p_base β b u w'` (strictly breaking global Top-1),
       while wrapping that exact `geomContextProb p_base β b u` inside `linearMix` at any `0 ≤ α < δ / (δ + 1)`
       still uniformly preserves `wStar` as strict global Top-1.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by
  `d430` (`TG1 m8`, `TG4`, `TG6 M10`/`D7`) and `Platonic W4`. No formal equivalence between these Lean
  definitions and any Python script, neural network, or empirical benchmark metric is proved here.
- **Theorem 1 scope & rooting disclosure:** Carries `root := .rooted` via `contextBondEnergy`, which
  equals `CacheBurstinessPortalAndLoopClosure.geomContextEnergy` — the exact 2-site
  `MotherPrimitive.motherEnergy` evaluation on `procrustesBondCoupling : Coupling (Fin 2)` with the
  identity connection `procrustesConn (N := 1) 1` (which IS orthogonal/unitary and reciprocal).
  - The router `contextRouter` is discrete deterministic `argmin` over `Fin k` (breaking exact ties by
    smallest index; no continuous-time Kuramoto/Lohe ODE convergence is formalized here).
  - `contextRouter` and `routedAffineReflect` receive ZERO runtime domain label `iStar`; however, the
    index-aligned codebook `(c_i, m_i, P_i)` of unit centroids, domain midpoints, and orthogonal projectors
    is provided as fixed (supervised) input, and correctness is proved on the disjoint Voronoi balls
    `euclidNorm (q - c iStar) < δ_sep / 2` (which already uniquely determine `iStar`). Neither online
    codebook discovery nor whether empirical context vectors satisfy `euclidNorm (q - c iStar) < δ_sep / 2`
    is formalized here.
  - Part (a4) proves `PR = 1` and identically zero routing margin specifically for identical-centroid
    collapse `c_col := fun _ => u` (by contrast, a general rank-1 Gram matrix such as `c_i = ±u` also
    has `PR = 1` while retaining nonzero margin `2 * ⟨q, u⟩`).
  - Part (c)'s Pythagorean swap-error law `‖err‖² = 4 (‖(1 - P_j) d‖² + ‖P_j (m_{i*} - m_j)‖²)` shows
    exact zero error can still occur upon misrouting if and only if BOTH `P_j d = d` AND
    `P_j (m_{i*} - m_j) = 0` (purely neutral midpoint shift orthogonal to `P_j`); strict positive error
    holds iff `P_j d ≠ d ∨ P_j (m_{i*} - m_j) ≠ 0`.
- **Theorem 2 scope & rooting disclosure:** Carries `root := .rooted` via both Wave 15 `mahalBondEnergy`
  (Part (a)) and `geomContextEnergy` / `geomContextProb` (Part (b)), both built on
  `MotherPrimitive.motherEnergy` and `procrustesBondCoupling : Coupling (Fin 2)`.
  - **Honest connection disclosure:** In Part (a), `mahalBondEnergy (goldilocksBath κ P_dom) x y` evaluates
    `MotherPrimitive.motherEnergy` with connection `procrustesConn (G κ)⁻¹`, which is symmetric/reciprocal
    and `PosDef` for all `κ > 0`, and is generally not orthogonal/unitary when `κ ≠ 1` and `P_dom ≠ 0`
    (when `P_dom = 0`, `G(κ) = 1` for all `κ`; non-orthogonality is an informal remark, not proved in this
    file, and this is an exact bilinear evaluation of `motherEnergy`, not a polarization identity). In
    Part (b), `geomContextEnergy` uses the unitary/reciprocal identity connection `procrustesConn 1`.
  - **Part (a) scope:** Models a frozen two-eigenvalue spectral bath `κ P_dom + (1 - P_dom)` competing a
    single target `h` against a single unit dominant distractor `z_dom` and a single unit sub-dominant
    distractor `z_sub` (no multi-level continuous spectra, finite-sample covariance estimation, or
    stochastic query ensembles). When unwhitened (`κ = 1`) fails against `z_dom`, the lower threshold iff
    `|mahalCos z_dom q| < mahalCos h q ↔ κ_min < κ` holds unconditionally for all `κ ≥ 1` (and for all
    `κ > 0` whenever `s_dom ≤ |c_dom| * a_h`, since otherwise a second positive root `r₁ ∈ (0, 1]` exists
    below `1`). Importantly, simultaneous failure of both extremes (`κ = 1` and `κ → ∞`) does **not** by
    itself guarantee `κ_min < κ_max`: for example, in `D = 4` with `P_dom = diag(1, 1, 0, 0)`,
    `h = (1, 0, 1, 0)`, `q = (0.1, √0.99, 0.1, √0.99)`, `z_dom = (0.1, √0.99, 0, 0)`,
    `z_sub = (0, 0, 0.1, √0.99)`, both extremes fail yet `κ_min = 99 > κ_max ≈ 0.0101` (empty band).
    Thus `(a2)` characterizes `(κ_min, κ_max)` conditionally on `κ_min < κ_max` plus an explicit sufficient
    non-emptiness criterion at `κ_bal = (c_dom / c_sub)²`, while `(a3)` constructively proves non-emptiness
    (`κ_min = 10 < 16 < κ_max < 100`) for every projector admitting unit `u_dom` and orthonormal `e₁, e₂`.
  - **Part (b) scope:** Models static finite-vocabulary (`Fin V`) distributions (`IsProbDist` /
    `IsPosProbDist`) and fixed-temperature Boltzmann–Gibbs tilts `geomContextProb` (no dynamic n-gram
    counting, token-window smoothing, or online adaptation of `b, u`). The threshold `δ / (δ + 1)` is the
    sharp worst-case universal Top-1 preservation bound over ALL `p_geom` (and even over strictly positive
    `geomContextProb` pullbacks as `β → ∞`); for a particular favorable `p_geom`, Top-1 can remain
    preserved at larger `α`. Strict novel-token log-likelihood gain requires `0 < α` (at `α = 0`,
    `linearMix` reduces to `p_base`). In Part (b3), the `β_flip` trichotomy is strictly **pairwise**
    (`wStar` vs. `w'`, not global Top-1 when other rivals exist). In Part (b4), the non-existence of a
    uniform Top-1-preserving `β > 0` for Gibbs tilting holds over unconstrained alignments `(b, u)`
    (scaling `u w'` as `O(1 / β)`; if alignments are uniformly bounded by `|⟨b, u w⟩| ≤ M`, then
    `0 ≤ β < log (p_base wStar / p_base w₂) / (2 * M)` does preserve global Top-1, whereas `linearMix`'s
    `δ / (δ + 1)` bound requires no bound on `(b, u)` or `p_geom` beyond `IsProbDist p_geom`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FoldCoreGaugeCapitalBridge
import Foundation.Rung0_Substrate.MetricCompatibilityAndShrinkage
import Foundation.Rung0_Substrate.ContinuousCurveFiberSymbolicTransport
import Foundation.Rung0_Substrate.CacheBurstinessPortalAndLoopClosure

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.DynamicContextRoutingAndGoldilocksMix

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.UniversalCouplingManifold
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.FoldCoreGaugeCapitalBridge
open Foundation.Rung0.MetricCompatibilityAndShrinkage
open Foundation.Rung0.ContinuousCurveFiberSymbolicTransport
open Foundation.Rung0.CacheBurstinessPortalAndLoopClosure
open scoped BigOperators Matrix

/-! ============================================================================
    SHARED PRIVATE HELPERS
    ============================================================================ -/

section SharedHelpers

private lemma dotProduct_self_eq_zero_iff_w16b {D : ℕ} (v : Fin D → ℝ) :
    dotProduct v v = 0 ↔ v = 0 := by
  constructor
  · intro h
    ext i
    have hnn : ∀ j ∈ (Finset.univ : Finset (Fin D)), 0 ≤ v j * v j :=
      fun j _ => mul_self_nonneg (v j)
    have hzero := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hzero
  · intro h; subst h; simp [dotProduct]

private lemma dotProduct_self_pos_iff_w16b {D : ℕ} (v : Fin D → ℝ) :
    0 < dotProduct v v ↔ v ≠ 0 := by
  constructor
  · intro hpos hzero; subst hzero; simp [dotProduct] at hpos
  · intro hne
    rcases (dotProduct_self_nonneg v).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((dotProduct_self_eq_zero_iff_w16b v).mp heq.symm) hne

private lemma euclidNorm_pos_iff_w16b {D : ℕ} (v : Fin D → ℝ) :
    0 < euclidNorm v ↔ v ≠ 0 := by
  unfold euclidNorm
  rw [Real.sqrt_pos, dotProduct_self_pos_iff_w16b]

private lemma euclidNorm_eq_zero_iff_w16b {D : ℕ} (v : Fin D → ℝ) :
    euclidNorm v = 0 ↔ v = 0 := by
  unfold euclidNorm
  rw [Real.sqrt_eq_zero (dotProduct_self_nonneg v), dotProduct_self_eq_zero_iff_w16b]

private lemma dotProduct_mulVec_transpose_left_w16b {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ)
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

private lemma vecMulVec_mulVec_w16b {D : ℕ} (u v w : Fin D → ℝ) :
    Matrix.vecMulVec u v *ᵥ w = (dotProduct v w) • u := by
  funext i
  simp only [Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Pi.smul_apply, smul_eq_mul]
  have hpt : ∀ j : Fin D, u i * v j * w j = (v j * w j) * u i := fun j => by ring
  simp_rw [hpt, ← Finset.sum_mul]

private lemma isOrthProj_mul_compl_w16b {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    P * (1 - P) = 0 := by
  rw [Matrix.mul_sub, Matrix.mul_one, hP.2, sub_self]

private lemma isOrthProj_dot_orth_w16b {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P)
    (u v : Fin D → ℝ) :
    dotProduct (P *ᵥ u) ((1 - P) *ᵥ v) = 0 := by
  calc dotProduct (P *ᵥ u) ((1 - P) *ᵥ v)
      = dotProduct u (Pᵀ *ᵥ ((1 - P) *ᵥ v)) :=
        (dotProduct_mulVec_transpose_left_w16b P u _).symm
    _ = dotProduct u ((P * (1 - P)) *ᵥ v) := by rw [hP.1, Matrix.mulVec_mulVec]
    _ = 0 := by rw [isOrthProj_mul_compl_w16b hP, Matrix.zero_mulVec, dotProduct_zero]

private lemma isOrthProj_decomp_w16b {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    P *ᵥ v + (1 - P) *ᵥ v = v := by
  rw [← Matrix.add_mulVec, add_sub_cancel, Matrix.one_mulVec]

private lemma isOrthProj_dot_split_w16b {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P)
    (u v : Fin D → ℝ) :
    dotProduct u v = dotProduct (P *ᵥ u) (P *ᵥ v) + dotProduct ((1 - P) *ᵥ u) ((1 - P) *ᵥ v) := by
  conv_lhs => rw [← isOrthProj_decomp_w16b P u, ← isOrthProj_decomp_w16b P v]
  rw [add_dotProduct, dotProduct_add, dotProduct_add, isOrthProj_dot_orth_w16b hP u v,
    dotProduct_comm ((1 - P) *ᵥ u) (P *ᵥ v), isOrthProj_dot_orth_w16b hP v u]
  ring

private lemma isOrthProj_compl_w16b {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    IsOrthProj (1 - P) := by
  refine ⟨by rw [Matrix.transpose_sub, Matrix.transpose_one, hP.1], ?_⟩
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.sub_mul, Matrix.one_mul, Matrix.mul_one,
    Matrix.one_mul, hP.2]
  abel

private lemma isOrthProj_apply_eq_self_dot_w16b {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P) (u v : Fin D → ℝ) :
    dotProduct u (P *ᵥ v) = dotProduct (P *ᵥ u) (P *ᵥ v) := by
  calc dotProduct u (P *ᵥ v)
      = dotProduct u ((P * P) *ᵥ v) := by rw [hP.2]
    _ = dotProduct u (Pᵀ *ᵥ (P *ᵥ v)) := by rw [hP.1, Matrix.mulVec_mulVec]
    _ = dotProduct (P *ᵥ u) (P *ᵥ v) := dotProduct_mulVec_transpose_left_w16b P u _

private lemma unitCos_eq_div_w16b {D : ℕ} (x y : Fin D → ℝ) :
    unitCos x y = dotProduct x y / (euclidNorm x * euclidNorm y) := by
  unfold unitCos MetricCompatibilityAndShrinkage.unitVec
  rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  ring

end SharedHelpers

/-! ============================================================================
    SECTION 1 — UNSUPERVISED CONTEXT-ROUTED LOCAL FIBER SELECTION
    ============================================================================ -/

section ContextRoutedLocalFiberSelection

/-- Context-routing bond energy rooted onto `MotherPrimitive.motherEnergy` via the 2-site
`procrustesBondCoupling : Coupling (Fin 2)` and unitary identity connection `procrustesConn 1`.
Equals `-dotProduct q c_vec` identically (definitionally equal to `geomContextEnergy q c_vec`). -/
noncomputable def contextBondEnergy {D : ℕ} (q c_vec : Fin D → ℝ) : ℝ :=
  geomContextEnergy q c_vec

private noncomputable def argminFinGo {n : ℕ} (f : Fin (n + 1) → ℝ) :
    (m : ℕ) → m < n + 1 → Fin (n + 1)
  | 0, hm => ⟨0, hm⟩
  | m + 1, hm =>
    let prev := argminFinGo f m (Nat.lt_of_succ_lt hm)
    let curr : Fin (n + 1) := ⟨m + 1, hm⟩
    if f curr < f prev then curr else prev

/-- Deterministic zero-oracle argmin over `Fin k` (`0 < k`): returns the index minimizing `f`
(breaking exact ties deterministically by smallest index). Takes NO oracle index. -/
noncomputable def argminScore {k : ℕ} (hk : 0 < k) (f : Fin k → ℝ) : Fin k :=
  match k, hk, f with
  | n + 1, _, f => argminFinGo f n (Nat.lt_succ_self n)

/-- Purely unsupervised `MotherPrimitive`-energy context router: selects the centroid `i : Fin k`
minimizing `contextBondEnergy q (c i)` (equivalently maximizing `dotProduct q (c i)`), with ZERO
oracle domain label input. -/
noncomputable def contextRouter {k D : ℕ} (hk : 0 < k) (c : Fin k → Fin D → ℝ)
    (q : Fin D → ℝ) : Fin k :=
  argminScore hk (fun i => contextBondEnergy q (c i))

/-- Exact `FoldCoreGaugeCapitalBridge.GaugeFoldState D` (`O(D) ⋉ ℝ^D`) representation of the affine
fiber-localized midpoint-centered involution `affineReflect m P`: linear reflection `1 - 2 • P`
paired with affine translation `2 • (P *ᵥ m)`. -/
def affineReflectPacket {D : ℕ} (m : Fin D → ℝ) (P : Matrix (Fin D) (Fin D) ℝ) :
    GaugeFoldState D :=
  ⟨1 - (2 : ℝ) • P, (2 : ℝ) • (P *ᵥ m)⟩

/-- End-to-end unsupervised context-routed local fiber reflection: selects the domain index via
`contextRouter hk c q` (ZERO oracle labels) and applies `affineReflect` at the routed domain
midpoint and polarity-fiber projector. -/
noncomputable def routedAffineReflect {k D : ℕ} (hk : 0 < k) (c m : Fin k → Fin D → ℝ)
    (P : Fin k → Matrix (Fin D) (Fin D) ℝ) (q x : Fin D → ℝ) : Fin D → ℝ :=
  affineReflect (m (contextRouter hk c q)) (P (contextRouter hk c q)) x

/-- Linear chord query `(1 - t) • u + t • v` from `u` (`t = 0`) to `v` (`t = 1`), passing through
the exact Euclidean midpoint `pairMidpoint u v` at `t = 1 / 2`. -/
def chordQuery {D : ℕ} (u v : Fin D → ℝ) (t : ℝ) : Fin D → ℝ :=
  (1 - t) • u + t • v

private lemma argminFinGo_le {n : ℕ} (f : Fin (n + 1) → ℝ) :
    ∀ (m : ℕ) (hm : m < n + 1) (j : Fin (n + 1)), j.val ≤ m →
      f (argminFinGo f m hm) ≤ f j := by
  intro m
  induction m with
  | zero =>
    intro hm j hj
    have hj0 : j = ⟨0, hm⟩ := Fin.ext (Nat.eq_zero_of_le_zero hj)
    subst hj0
    simp [argminFinGo]
  | succ m ih =>
    intro hm j hj
    simp only [argminFinGo]
    split_ifs with hlt
    · rcases Nat.eq_or_lt_of_le hj with hjeq | hjlt
      · have hjcurr : j = ⟨m + 1, hm⟩ := Fin.ext hjeq
        subst hjcurr
        exact le_rfl
      · exact le_trans (le_of_lt hlt) (ih (Nat.lt_of_succ_lt hm) j (Nat.lt_succ_iff.mp hjlt))
    · rcases Nat.eq_or_lt_of_le hj with hjeq | hjlt
      · have hjcurr : j = ⟨m + 1, hm⟩ := Fin.ext hjeq
        subst hjcurr
        exact le_of_not_gt hlt
      · exact ih (Nat.lt_of_succ_lt hm) j (Nat.lt_succ_iff.mp hjlt)

private lemma argminScore_le {k : ℕ} (hk : 0 < k) (f : Fin k → ℝ) (j : Fin k) :
    f (argminScore hk f) ≤ f j := by
  cases k with
  | zero => exact absurd hk (Nat.lt_irrefl 0)
  | succ n =>
    exact argminFinGo_le f n (Nat.lt_succ_self n) j (Nat.le_of_lt_succ j.isLt)

private lemma argminScore_eq_of_strict_min {k : ℕ} (hk : 0 < k) (f : Fin k → ℝ) (iStar : Fin k)
    (hmin : ∀ j : Fin k, j ≠ iStar → f iStar < f j) :
    argminScore hk f = iStar := by
  by_contra hne
  have h1 : f (argminScore hk f) ≤ f iStar := argminScore_le hk f iStar
  have h2 : f iStar < f (argminScore hk f) := hmin (argminScore hk f) hne
  linarith

private lemma argminScore_ne_of_lt {k : ℕ} (hk : 0 < k) (f : Fin k → ℝ) {i j : Fin k}
    (hlt : f j < f i) :
    argminScore hk f ≠ i := by
  intro heq
  have hle : f (argminScore hk f) ≤ f j := argminScore_le hk f j
  rw [heq] at hle
  linarith

private lemma contextBondEnergy_eq_neg_dot {D : ℕ} (q c_vec : Fin D → ℝ) :
    contextBondEnergy q c_vec = -dotProduct q c_vec :=
  unigram_cache_vs_geometric_context_separation.2.2.1.1 q c_vec

private lemma unit_sub_norm_sq {D : ℕ} {u v : Fin D → ℝ}
    (hu : dotProduct u u = 1) (hv : dotProduct v v = 1) :
    euclidNorm (u - v) ^ 2 = 2 * (1 - dotProduct u v) := by
  rw [euclidNorm_sq, dotProduct_sub, sub_dotProduct, sub_dotProduct, hu, hv, dotProduct_comm v u]
  ring

private lemma unit_sep_iff_dot {D : ℕ} {u v : Fin D → ℝ} {δ_sep : ℝ}
    (hu : dotProduct u u = 1) (hv : dotProduct v v = 1) (hδ : 0 ≤ δ_sep) :
    δ_sep ≤ euclidNorm (u - v) ↔ dotProduct u v ≤ 1 - δ_sep ^ 2 / 2 := by
  rw [← sq_le_sq₀ hδ (euclidNorm_nonneg _), unit_sub_norm_sq hu hv]
  constructor <;> intro h <;> linarith

private lemma query_unit_sq_diff {D : ℕ} (q u v : Fin D → ℝ)
    (hu : dotProduct u u = 1) (hv : dotProduct v v = 1) :
    euclidNorm (q - v) ^ 2 - euclidNorm (q - u) ^ 2 = 2 * (dotProduct q u - dotProduct q v) := by
  rw [euclidNorm_sq, euclidNorm_sq, dotProduct_sub, sub_dotProduct, sub_dotProduct,
    dotProduct_sub, sub_dotProduct, sub_dotProduct, hu, hv, dotProduct_comm u q,
    dotProduct_comm v q]
  ring

private lemma affineReflectPacket_props {D : ℕ} (m : Fin D → ℝ) (P : Matrix (Fin D) (Fin D) ℝ)
    (hP : IsOrthProjector P) :
    IsOrthogonal (affineReflectPacket m P).R ∧
    gaugeFoldComp (affineReflectPacket m P) (affineReflectPacket m P) = gaugeFoldId D ∧
    ∀ x : Fin D → ℝ, gaugeFoldAction (affineReflectPacket m P) x = affineReflect m P x := by
  have hRT : (1 - (2 : ℝ) • P)ᵀ = 1 - (2 : ℝ) • P := by
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_smul, hP.1]
  have hRsq : (1 - (2 : ℝ) • P) * (1 - (2 : ℝ) • P) = 1 := by
    rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
      Matrix.one_mul, Matrix.smul_mul, Matrix.mul_smul, smul_smul, hP.2]
    ext i j
    simp only [Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
    ring
  have hRorth : IsOrthogonal (affineReflectPacket m P).R := by
    refine ⟨?_, ?_⟩
    · dsimp only [affineReflectPacket]; rw [hRT, hRsq]
    · dsimp only [affineReflectPacket]; rw [hRT, hRsq]
  have hcomp : gaugeFoldComp (affineReflectPacket m P) (affineReflectPacket m P) = gaugeFoldId D := by
    dsimp only [gaugeFoldComp, affineReflectPacket, gaugeFoldId]
    refine congrArg₂ GaugeFoldState.mk hRsq ?_
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, Matrix.mulVec_smul,
      Matrix.mulVec_mulVec, hP.2]
    funext i
    simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul]
    ring
  have hact : ∀ x : Fin D → ℝ, gaugeFoldAction (affineReflectPacket m P) x = affineReflect m P x := by
    intro x
    dsimp only [gaugeFoldAction, affineReflectPacket, affineReflect]
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, Matrix.mulVec_sub]
    funext i
    simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  exact ⟨hRorth, hcomp, hact⟩

private lemma rankOne_isOrthProjector {D : ℕ} {e : Fin D → ℝ} (he : dotProduct e e = 1) :
    IsOrthProjector (Matrix.vecMulVec e e) := by
  refine ⟨?_, ?_⟩
  · ext i j; simp [Matrix.transpose_apply, Matrix.vecMulVec_apply, mul_comm]
  · ext i j
    simp only [Matrix.mul_apply, Matrix.vecMulVec_apply]
    have hpt : ∀ l : Fin D, e i * e l * (e l * e j) = (e l * e l) * (e i * e j) := fun l => by ring
    simp_rw [hpt, ← Finset.sum_mul]
    have h1 : ∑ l : Fin D, e l * e l = 1 := by simpa [dotProduct] using he
    rw [h1, one_mul]

private lemma misrouted_affineReflect_error {D : ℕ} {m_i m_j a b : Fin D → ℝ}
    {P_j : Matrix (Fin D) (Fin D) ℝ} (hPj : IsOrthProjector P_j)
    (hmid : pairMidpoint a b = m_i) :
    let d := pairHalfDiff a b
    affineReflect m_j P_j a - b = (2 : ℝ) • ((1 - P_j) *ᵥ d - P_j *ᵥ (m_i - m_j)) ∧
    dotProduct (affineReflect m_j P_j a - b) (affineReflect m_j P_j a - b)
      = 4 * (dotProduct ((1 - P_j) *ᵥ d) ((1 - P_j) *ᵥ d)
          + dotProduct (P_j *ᵥ (m_i - m_j)) (P_j *ᵥ (m_i - m_j))) ∧
    (0 < euclidNorm (affineReflect m_j P_j a - b) ↔
      (P_j *ᵥ d ≠ d ∨ P_j *ᵥ (m_i - m_j) ≠ 0)) := by
  dsimp only
  set d := pairHalfDiff a b
  have ha_eq : a = m_i + d := by
    rw [← hmid]
    funext r
    simp only [pairMidpoint, pairHalfDiff, d, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hab_eq : a - b = (2 : ℝ) • d := by
    funext r
    simp only [pairHalfDiff, d, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hamj : a - m_j = (m_i - m_j) + d := by
    rw [ha_eq]; abel
  have herr : affineReflect m_j P_j a - b = (2 : ℝ) • ((1 - P_j) *ᵥ d - P_j *ᵥ (m_i - m_j)) := by
    unfold affineReflect
    have hstep : m_j + (a - m_j) - (2 : ℝ) • (P_j *ᵥ (a - m_j)) - b
        = (a - b) - (2 : ℝ) • (P_j *ᵥ (a - m_j)) := by abel
    rw [hstep, hab_eq, hamj, Matrix.mulVec_add, Matrix.sub_mulVec, Matrix.one_mulVec]
    funext r
    simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hPj' : IsOrthProj P_j := hPj
  have horth : dotProduct ((1 - P_j) *ᵥ d) (P_j *ᵥ (m_i - m_j)) = 0 := by
    rw [dotProduct_comm]
    exact isOrthProj_dot_orth_w16b hPj' (m_i - m_j) d
  have hsq : dotProduct (affineReflect m_j P_j a - b) (affineReflect m_j P_j a - b)
      = 4 * (dotProduct ((1 - P_j) *ᵥ d) ((1 - P_j) *ᵥ d)
          + dotProduct (P_j *ᵥ (m_i - m_j)) (P_j *ᵥ (m_i - m_j))) := by
    rw [herr, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul,
      dotProduct_sub, sub_dotProduct, sub_dotProduct, horth,
      dotProduct_comm (P_j *ᵥ (m_i - m_j)) ((1 - P_j) *ᵥ d), horth]
    ring
  have hpos_iff : 0 < euclidNorm (affineReflect m_j P_j a - b) ↔
      (P_j *ᵥ d ≠ d ∨ P_j *ᵥ (m_i - m_j) ≠ 0) := by
    rw [euclidNorm_pos_iff_w16b, ← dotProduct_self_pos_iff_w16b, hsq]
    have h1nn := dotProduct_self_nonneg ((1 - P_j) *ᵥ d)
    have h2nn := dotProduct_self_nonneg (P_j *ᵥ (m_i - m_j))
    have hsub_ne : (1 - P_j) *ᵥ d ≠ 0 ↔ P_j *ᵥ d ≠ d := by
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_ne_zero]
      exact ne_comm
    constructor
    · intro hpos
      by_contra hboth
      push Not at hboth
      have h1 : (1 - P_j) *ᵥ d = 0 := by
        rw [Matrix.sub_mulVec, Matrix.one_mulVec, hboth.1, sub_self]
      have h2 : P_j *ᵥ (m_i - m_j) = 0 := hboth.2
      rw [h1, h2] at hpos
      simp only [dotProduct_zero] at hpos
      linarith
    · intro hdisj
      rcases hdisj with hd_ne | hm_ne
      · have h1pos : 0 < dotProduct ((1 - P_j) *ᵥ d) ((1 - P_j) *ᵥ d) :=
          (dotProduct_self_pos_iff_w16b _).mpr (hsub_ne.mpr hd_ne)
        linarith
      · have h2pos : 0 < dotProduct (P_j *ᵥ (m_i - m_j)) (P_j *ᵥ (m_i - m_j)) :=
          (dotProduct_self_pos_iff_w16b _).mpr hm_ne
        linarith
  exact ⟨herr, hsq, hpos_iff⟩

/-- **THEOREM 1 (UNSUPERVISED CONTEXT-ROUTED LOCAL FIBER SELECTION — WELD 2).**
Rooted onto `MotherPrimitive.motherEnergy` (`procrustesBondCoupling : Coupling (Fin 2)` with unitary
identity connection `procrustesConn 1`), consuming Wave 14 `origin_reflection_obstruction_and_affine_fiber_involution`
and `FoldCoreGaugeCapitalBridge`:
1. **(a) Unsupervised `MotherPrimitive` Resonance Routing & Cold-Index Coherence Capital:**
   Zero-oracle `contextRouter hk c q = argmin_i contextBondEnergy q (c i)` uniquely recovers `iStar`
   with exact sharp positive routing margin `(δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar))` on
   every `δ_sep / 2` ball around unit centroids separated by `δ_sep` (equivalently off-diagonal cosine
   `≤ 1 - δ_sep² / 2`), welded to `FoldCoreGaugeCapitalBridge`'s orthonormal `PR = k` (with exact
   `contextBondEnergy` softmax concentration at query `q = c iStar` equal to `coldRadarTargetProb k β > 1 / k`)
   vs. identical-centroid collapse (`fun _ => u`, `PR = 1`, zero margin);
2. **(b) Zero-Error End-to-End Unsupervised Local Fiber & `GaugeFoldState` Recovery:**
   Realizes `affineReflect m P` as an exact `O(D) ⋉ ℝ^D` involutive `GaugeFoldState` packet, proves
   exact zero bilateral swap error and neutral preservation for `routedAffineReflect` inside the
   `δ_sep / 2` basin, and breaks global Householder's `(1 - 1 / k)` multi-domain obstruction floor to
   exact `0` with ZERO runtime oracle domain index (under both shared `fiberProjector e` and local rank-1
   projectors);
3. **(c) Sharp Boundary Failure & Exact Pythagorean Misrouting Swap-Error Converse:**
   At exact half-separation `t = 1 / 2` along `chordQuery (c iStar) (c j) t` (and at the unit spherical
   midpoint `unitVec (c iStar + c j)`), the routing margin vanishes identically; strictly past half-separation
   (`t > 1 / 2`, for distinct centroids `c iStar ≠ c j`), `contextRouter` strictly fails to select `iStar`
   (and selects `j` for every `t ∈ (1 / 2, 3 / 2)` when `(iStar, j)` attains minimum separation `δ_sep`),
   incurring exact Pythagorean squared swap error `4 * (‖(1 - P_j) d‖² + ‖P_j (m_{i*} - m_j)‖²)` — strictly
   positive iff `P_j *ᵥ d ≠ d ∨ P_j *ᵥ (m_{i*} - m_j) ≠ 0`. -/
theorem context_routed_local_fiber_selection :
    -- (a) Unsupervised MotherPrimitive resonance routing & FoldCore cold-index coherence capital
    ((∀ {D : ℕ} (q c_vec : Fin D → ℝ), contextBondEnergy q c_vec = -dotProduct q c_vec) ∧
     (∀ {k D : ℕ} (hk : 0 < k) (c : Fin k → Fin D → ℝ),
        (∀ i : Fin k, dotProduct (c i) (c i) = 1) →
        (∀ (δ_sep : ℝ), 0 ≤ δ_sep → ∀ i j : Fin k,
          δ_sep ≤ euclidNorm (c i - c j) ↔ dotProduct (c i) (c j) ≤ 1 - δ_sep ^ 2 / 2) ∧
        (∀ (q : Fin D → ℝ) (i j : Fin k),
          contextBondEnergy q (c j) - contextBondEnergy q (c i) = dotProduct q (c i) - dotProduct q (c j) ∧
          dotProduct q (c i) - dotProduct q (c j)
            = (1 / 2 : ℝ) * (euclidNorm (q - c j) ^ 2 - euclidNorm (q - c i) ^ 2) ∧
          (contextBondEnergy q (c i) < contextBondEnergy q (c j) ↔
            dotProduct q (c j) < dotProduct q (c i)) ∧
          (dotProduct q (c j) < dotProduct q (c i) ↔
            euclidNorm (q - c i) < euclidNorm (q - c j))) ∧
        (∀ (q : Fin D → ℝ) (iStar : Fin k),
          (∀ j : Fin k, j ≠ iStar → dotProduct q (c j) < dotProduct q (c iStar)) →
          contextRouter hk c q = iStar) ∧
        (∀ (δ_sep : ℝ) (iStar : Fin k),
          (∀ j : Fin k, j ≠ iStar → δ_sep ≤ euclidNorm (c iStar - c j)) →
          ∀ q : Fin D → ℝ, euclidNorm (q - c iStar) < δ_sep / 2 →
            (∀ j : Fin k, j ≠ iStar →
              0 < (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar)) ∧
              (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar))
                ≤ contextBondEnergy q (c j) - contextBondEnergy q (c iStar) ∧
              contextBondEnergy q (c iStar) < contextBondEnergy q (c j) ∧
              dotProduct q (c j) < dotProduct q (c iStar)) ∧
            contextRouter hk c q = iStar)) ∧
     (∀ {k D : ℕ} (hk : 0 < k) (c : Fin k → Fin D → ℝ),
        (∀ i j : Fin k, dotProduct (c i) (c j) = if i = j then 1 else 0) →
        participationRatio (gramMatrix c) = (k : ℝ) ∧
        (∀ i j : Fin k, i ≠ j → euclidNorm (c i - c j) = Real.sqrt 2) ∧
        (∀ (iStar : Fin k) (q : Fin D → ℝ), euclidNorm (q - c iStar) < Real.sqrt 2 / 2 →
          contextRouter hk c q = iStar) ∧
        (∀ (iStar : Fin k) (β : ℝ),
          Real.exp (-β * contextBondEnergy (c iStar) (c iStar))
            / (∑ j : Fin k, Real.exp (-β * contextBondEnergy (c iStar) (c j)))
            = coldRadarTargetProb k β ∧
          (0 < β → 2 ≤ k → (1 : ℝ) / (k : ℝ) < coldRadarTargetProb k β))) ∧
     (∀ {k D : ℕ}, 0 < k → ∀ (u : Fin D → ℝ), dotProduct u u = 1 →
        let c_col : Fin k → Fin D → ℝ := fun _ => u
        participationRatio (gramMatrix c_col) = 1 ∧
        ∀ (q : Fin D → ℝ) (i j : Fin k),
          contextBondEnergy q (c_col j) - contextBondEnergy q (c_col i) = 0)) ∧
    -- (b) Zero-error end-to-end unsupervised local fiber & GaugeFoldState recovery (breaking Householder)
    ((∀ {D : ℕ} (m : Fin D → ℝ) (P : Matrix (Fin D) (Fin D) ℝ), IsOrthProjector P →
        let pkt := affineReflectPacket m P
        IsOrthogonal pkt.R ∧
        gaugeFoldComp pkt pkt = gaugeFoldId D ∧
        ∀ x : Fin D → ℝ, gaugeFoldAction pkt x = affineReflect m P x) ∧
     (∀ {k D : ℕ} (hk : 0 < k) (δ_sep : ℝ) (c m : Fin k → Fin D → ℝ)
        (P : Fin k → Matrix (Fin D) (Fin D) ℝ),
        (∀ i : Fin k, dotProduct (c i) (c i) = 1) →
        (∀ i j : Fin k, i ≠ j → δ_sep ≤ euclidNorm (c i - c j)) →
        (∀ i : Fin k, IsOrthProjector (P i)) →
        ∀ (iStar : Fin k) (a b q : Fin D → ℝ),
          pairMidpoint a b = m iStar →
          P iStar *ᵥ pairHalfDiff a b = pairHalfDiff a b →
          euclidNorm (q - c iStar) < δ_sep / 2 →
          (∀ x : Fin D → ℝ,
            routedAffineReflect hk c m P q x
              = gaugeFoldAction (affineReflectPacket (m iStar) (P iStar)) x) ∧
          (∀ x : Fin D → ℝ,
            routedAffineReflect hk c m P q (routedAffineReflect hk c m P q x) = x) ∧
          (∀ x y : Fin D → ℝ,
            euclidNorm (routedAffineReflect hk c m P q x - routedAffineReflect hk c m P q y)
              = euclidNorm (x - y)) ∧
          routedAffineReflect hk c m P q (m iStar) = m iStar ∧
          routedAffineReflect hk c m P q a = b ∧
          routedAffineReflect hk c m P q b = a ∧
          euclidNorm (routedAffineReflect hk c m P q a - b) = 0 ∧
          (∀ n : Fin D → ℝ, P iStar *ᵥ n = 0 →
            routedAffineReflect hk c m P q (m iStar + n) = m iStar + n ∧
            routedAffineReflect hk c m P q (a + n) = b + n ∧
            routedAffineReflect hk c m P q (b + n) = a + n)) ∧
     (∀ {k D : ℕ} (hk : 0 < k) (δ_sep r : ℝ) (e c a b q : Fin k → Fin D → ℝ),
        0 < r →
        (∀ i j : Fin k, dotProduct (e i) (e j) = if i = j then 1 else 0) →
        (∀ i : Fin k, dotProduct (c i) (c i) = 1) →
        (∀ i j : Fin k, i ≠ j → δ_sep ≤ euclidNorm (c i - c j)) →
        (∀ i : Fin k, pairHalfDiff (a i) (b i) = r • e i) →
        (∀ i : Fin k, euclidNorm (q i - c i) < δ_sep / 2) →
        let m : Fin k → Fin D → ℝ := fun i => pairMidpoint (a i) (b i)
        let P_fib := fiberProjector e
        let P_loc : Fin k → Matrix (Fin D) (Fin D) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
        IsOrthProjector P_fib ∧
        (∀ i : Fin k, IsOrthProjector (P_loc i)) ∧
        (∀ i : Fin k,
          routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) = b i ∧
          routedAffineReflect hk c m (fun _ => P_fib) (q i) (b i) = a i ∧
          routedAffineReflect hk c m P_loc (q i) (a i) = b i ∧
          routedAffineReflect hk c m P_loc (q i) (b i) = a i) ∧
        ∑ i : Fin k,
          dotProduct (routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) - b i)
            (routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) - b i) = 0 ∧
        ∑ i : Fin k,
          dotProduct (routedAffineReflect hk c m P_loc (q i) (a i) - b i)
            (routedAffineReflect hk c m P_loc (q i) (a i) - b i) = 0 ∧
        (∀ u : Fin D → ℝ, dotProduct u u = 1 →
          (1 - 1 / (k : ℝ)) * (∑ i : Fin k, dotProduct (a i - b i) (a i - b i))
            + 4 * (∑ i : Fin k, (dotProduct (m i) u) ^ 2)
            ≤ ∑ i : Fin k, dotProduct (householderMat u *ᵥ a i - b i)
                (householderMat u *ᵥ a i - b i) ∧
          (2 ≤ k →
            0 < (1 - 1 / (k : ℝ)) * (∑ i : Fin k, dotProduct (a i - b i) (a i - b i)) ∧
            0 < ∑ i : Fin k, dotProduct (householderMat u *ᵥ a i - b i)
                (householderMat u *ᵥ a i - b i))))) ∧
    -- (c) Sharp half-separation boundary vanishing, adversarial misrouting & Pythagorean swap-error iff
    (∀ {k D : ℕ} (hk : 0 < k) (c : Fin k → Fin D → ℝ),
        (∀ i : Fin k, dotProduct (c i) (c i) = 1) →
        (∀ (iStar j : Fin k), j ≠ iStar →
          let δ_ij := euclidNorm (c iStar - c j)
          (∀ t : ℝ,
            euclidNorm (chordQuery (c iStar) (c j) t - c iStar) = |t| * δ_ij ∧
            euclidNorm (chordQuery (c iStar) (c j) t - c j) = |1 - t| * δ_ij ∧
            contextBondEnergy (chordQuery (c iStar) (c j) t) (c j)
              - contextBondEnergy (chordQuery (c iStar) (c j) t) (c iStar)
              = ((1 - 2 * t) / 2) * δ_ij ^ 2) ∧
          (let q_mid := chordQuery (c iStar) (c j) (1 / 2)
           q_mid = pairMidpoint (c iStar) (c j) ∧
            euclidNorm (q_mid - c iStar) = δ_ij / 2 ∧
            euclidNorm (q_mid - c j) = δ_ij / 2 ∧
            contextBondEnergy q_mid (c j) = contextBondEnergy q_mid (c iStar) ∧
            dotProduct q_mid (c iStar) = dotProduct q_mid (c j)) ∧
          (c iStar + c j ≠ 0 →
            let q_sph := MetricCompatibilityAndShrinkage.unitVec (c iStar + c j)
            dotProduct q_sph q_sph = 1 ∧
            contextBondEnergy q_sph (c j) = contextBondEnergy q_sph (c iStar)) ∧
          (c iStar ≠ c j →
            ∀ t : ℝ, 1 / 2 < t →
              δ_ij / 2 < euclidNorm (chordQuery (c iStar) (c j) t - c iStar) ∧
              contextBondEnergy (chordQuery (c iStar) (c j) t) (c j)
                < contextBondEnergy (chordQuery (c iStar) (c j) t) (c iStar) ∧
              contextRouter hk c (chordQuery (c iStar) (c j) t) ≠ iStar) ∧
          (∀ δ_sep : ℝ, 0 < δ_sep →
            (∀ l : Fin k, l ≠ j → δ_sep ≤ euclidNorm (c j - c l)) →
            δ_ij = δ_sep →
            ∀ t : ℝ, 1 / 2 < t → t < 3 / 2 →
              contextRouter hk c (chordQuery (c iStar) (c j) t) = j ∧
              contextRouter hk c (chordQuery (c iStar) (c j) t) ≠ iStar)) ∧
        (∀ (m : Fin k → Fin D → ℝ) (P : Fin k → Matrix (Fin D) (Fin D) ℝ)
          (iStar j : Fin k) (q a b : Fin D → ℝ),
          contextRouter hk c q = j →
          IsOrthProjector (P j) →
          pairMidpoint a b = m iStar →
          let d := pairHalfDiff a b
          let err := routedAffineReflect hk c m P q a - b
          err = (2 : ℝ) • ((1 - P j) *ᵥ d - P j *ᵥ (m iStar - m j)) ∧
          dotProduct err err
            = 4 * (dotProduct ((1 - P j) *ᵥ d) ((1 - P j) *ᵥ d)
                + dotProduct (P j *ᵥ (m iStar - m j)) (P j *ᵥ (m iStar - m j))) ∧
          (0 < euclidNorm err ↔ (P j *ᵥ d ≠ d ∨ P j *ᵥ (m iStar - m j) ≠ 0)) ∧
          (P j *ᵥ d = 0 →
            dotProduct err err
              = dotProduct (a - b) (a - b)
                + 4 * dotProduct (P j *ᵥ (m iStar - m j)) (P j *ᵥ (m iStar - m j)) ∧
            dotProduct (a - b) (a - b) ≤ dotProduct err err ∧
            (a ≠ b → 0 < euclidNorm err)) ∧
          (P j *ᵥ d = d →
            dotProduct err err = 4 * dotProduct (P j *ᵥ (m iStar - m j)) (P j *ᵥ (m iStar - m j)) ∧
            (0 < euclidNorm err ↔ P j *ᵥ (m iStar - m j) ≠ 0)))) := by
  -- Pre-prove the ball-routing core helper once so (a), (b), (c) all reuse it cleanly
  have hball_route :
      ∀ {k D : ℕ} (hk : 0 < k) (c : Fin k → Fin D → ℝ),
        (∀ i : Fin k, dotProduct (c i) (c i) = 1) →
        ∀ (δ_sep : ℝ) (iStar : Fin k),
          (∀ j : Fin k, j ≠ iStar → δ_sep ≤ euclidNorm (c iStar - c j)) →
          ∀ q : Fin D → ℝ, euclidNorm (q - c iStar) < δ_sep / 2 →
            (∀ j : Fin k, j ≠ iStar →
              0 < (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar)) ∧
              (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar))
                ≤ contextBondEnergy q (c j) - contextBondEnergy q (c iStar) ∧
              contextBondEnergy q (c iStar) < contextBondEnergy q (c j) ∧
              dotProduct q (c j) < dotProduct q (c iStar)) ∧
            contextRouter hk c q = iStar := by
    intro k D hk c hc_unit δ_sep iStar hsep q hq_ball
    have hr_nn : 0 ≤ euclidNorm (q - c iStar) := euclidNorm_nonneg _
    have hδ_pos : 0 < δ_sep := by linarith
    have hmargin_pos : 0 < (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar)) := by
      have h1 : 0 < δ_sep - 2 * euclidNorm (q - c iStar) := by linarith
      positivity
    have hj_all : ∀ j : Fin k, j ≠ iStar →
        0 < (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar)) ∧
        (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar))
          ≤ contextBondEnergy q (c j) - contextBondEnergy q (c iStar) ∧
        contextBondEnergy q (c iStar) < contextBondEnergy q (c j) ∧
        dotProduct q (c j) < dotProduct q (c iStar) := by
      intro j hj
      have htri : euclidNorm (c iStar - c j) ≤ euclidNorm (c iStar - q) + euclidNorm (q - c j) :=
        euclidNorm_sub_le (c iStar) q (c j)
      rw [euclidNorm_sub_comm (c iStar) q] at htri
      have hsep_j : δ_sep ≤ euclidNorm (c iStar - c j) := hsep j hj
      have hqj_ge : δ_sep - euclidNorm (q - c iStar) ≤ euclidNorm (q - c j) := by linarith
      have hdiff_nn : 0 ≤ δ_sep - euclidNorm (q - c iStar) := by linarith
      have hsq_ge : (δ_sep - euclidNorm (q - c iStar)) ^ 2 ≤ euclidNorm (q - c j) ^ 2 :=
        pow_le_pow_left₀ hdiff_nn hqj_ge 2
      have hsq_id : euclidNorm (q - c j) ^ 2 - euclidNorm (q - c iStar) ^ 2
          = 2 * (dotProduct q (c iStar) - dotProduct q (c j)) :=
        query_unit_sq_diff q (c iStar) (c j) (hc_unit iStar) (hc_unit j)
      have he_id : contextBondEnergy q (c j) - contextBondEnergy q (c iStar)
          = dotProduct q (c iStar) - dotProduct q (c j) := by
        rw [contextBondEnergy_eq_neg_dot, contextBondEnergy_eq_neg_dot]; ring
      have hge_margin : (δ_sep / 2) * (δ_sep - 2 * euclidNorm (q - c iStar))
          ≤ contextBondEnergy q (c j) - contextBondEnergy q (c iStar) := by
        rw [he_id]; nlinarith
      refine ⟨hmargin_pos, hge_margin, by linarith, by rw [he_id] at hge_margin; linarith⟩
    refine ⟨hj_all, argminScore_eq_of_strict_min hk _ iStar fun j hj => (hj_all j hj).2.2.1⟩
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ?_⟩
  · -- (a1) MotherPrimitive energy identity
    intro D q c_vec
    exact contextBondEnergy_eq_neg_dot q c_vec
  · -- (a2) Separation equivalence, Voronoi identity & unique zero-oracle identification
    intro k D hk c hc_unit
    refine ⟨?_, ?_, ?_, hball_route hk c hc_unit⟩
    · intro δ_sep hδ i j
      exact unit_sep_iff_dot (hc_unit i) (hc_unit j) hδ
    · intro q i j
      have he_id : contextBondEnergy q (c j) - contextBondEnergy q (c i)
          = dotProduct q (c i) - dotProduct q (c j) := by
        rw [contextBondEnergy_eq_neg_dot, contextBondEnergy_eq_neg_dot]; ring
      have hsq_id := query_unit_sq_diff q (c i) (c j) (hc_unit i) (hc_unit j)
      have hlt1 : contextBondEnergy q (c i) < contextBondEnergy q (c j) ↔
          dotProduct q (c j) < dotProduct q (c i) := by
        constructor <;> intro h <;> linarith
      have hlt2 : dotProduct q (c j) < dotProduct q (c i) ↔
          euclidNorm (q - c i) < euclidNorm (q - c j) := by
        rw [← sq_lt_sq₀ (euclidNorm_nonneg _) (euclidNorm_nonneg _)]
        constructor <;> intro h <;> linarith
      exact ⟨he_id, by linarith, hlt1, hlt2⟩
    · intro q iStar hdot
      refine argminScore_eq_of_strict_min hk _ iStar fun j hj => ?_
      rw [contextBondEnergy_eq_neg_dot, contextBondEnergy_eq_neg_dot]
      linarith [hdot j hj]
  · -- (a3) Orthonormal centroids -> FoldCore cold-index PR = k & softmax radar concentration
    intro k D hk c horth
    have hrad := (foldCore_cold_index_coherence_capital_radar_law (D := D) hk).2.2.2 c horth
    have hc_unit : ∀ i : Fin k, dotProduct (c i) (c i) = 1 := fun i => by simpa using horth i i
    have hsep_sqrt2 : ∀ i j : Fin k, i ≠ j → euclidNorm (c i - c j) = Real.sqrt 2 := by
      intro i j hij
      have hsq : euclidNorm (c i - c j) ^ 2 = 2 := by
        rw [unit_sub_norm_sq (hc_unit i) (hc_unit j), horth i j, if_neg hij]; ring
      have hnn := euclidNorm_nonneg (c i - c j)
      have h2nn : (0 : ℝ) ≤ Real.sqrt 2 := Real.sqrt_nonneg 2
      have hsq_eq : euclidNorm (c i - c j) ^ 2 = (Real.sqrt 2) ^ 2 := by
        rw [hsq, Real.sq_sqrt (by norm_num)]
      nlinarith
    refine ⟨hrad.2.1, hsep_sqrt2, fun iStar q hq => ?_, fun iStar β => ?_⟩
    · exact (hball_route hk c hc_unit (Real.sqrt 2) iStar
        (fun j hj => le_of_eq (hsep_sqrt2 iStar j hj.symm).symm) q hq).2
    · refine ⟨?_, (hrad.2.2 iStar β).2.2⟩
      have hrew : ∀ j : Fin k, -β * contextBondEnergy (c iStar) (c j) = β * dot (c iStar) (c j) := by
        intro j; rw [contextBondEnergy_eq_neg_dot]; change -β * -dot (c iStar) (c j) = _; ring
      simp_rw [hrew]
      exact (hrad.2.2 iStar β).2.1
  · -- (a4) Identical-centroid collapse -> PR = 1 & identically zero routing margin
    intro k D hk u hu
    dsimp only
    have hcol := (foldCore_cold_index_coherence_capital_radar_law (D := D) hk).1 u hu
    exact ⟨hcol.1, fun q _ _ => by rw [contextBondEnergy_eq_neg_dot]; ring⟩
  · -- (b1) Exact GaugeFoldState representation
    intro D m P hP
    exact affineReflectPacket_props m P hP
  · -- (b2) Zero-oracle end-to-end routed local fiber involution & swap
    intro k D hk δ_sep c m P hc_unit hsep hP iStar a b q hmid hPd hq_ball
    have hroute : contextRouter hk c q = iStar :=
      (hball_route hk c hc_unit δ_sep iStar (fun j hj => hsep iStar j hj.symm) q hq_ball).2
    have hrew : ∀ x : Fin D → ℝ, routedAffineReflect hk c m P q x = affineReflect (m iStar) (P iStar) x := by
      intro x; unfold routedAffineReflect; rw [hroute]
    have haff := origin_reflection_obstruction_and_affine_fiber_involution.2.2.1 (m iStar) (P iStar) (hP iStar)
    have hswap := haff.2.2.2.1 a b hmid hPd
    have hpkt := affineReflectPacket_props (m iStar) (P iStar) (hP iStar)
    refine ⟨fun x => by rw [hrew x, hpkt.2.2 x],
      fun x => by rw [hrew, hrew]; exact haff.1 x,
      fun x y => by rw [hrew x, hrew y]; exact haff.2.1 x y,
      by rw [hrew]; exact haff.2.2.1,
      by rw [hrew]; exact hswap.1,
      by rw [hrew]; exact hswap.2.1,
      by rw [hrew, hswap.1, sub_self, euclidNorm_zero],
      fun n hn => ⟨by rw [hrew]; exact haff.2.2.2.2 n hn,
        by rw [hrew]; exact (hswap.2.2 n hn).1,
        by rw [hrew]; exact (hswap.2.2 n hn).2⟩⟩
  · -- (b3) Multi-domain zero-oracle breakthrough vs Householder's (1 - 1/k) floor
    intro k D hk δ_sep r e c a b q hr he hc_unit hsep hdiff hq_ball
    dsimp only
    set m : Fin k → Fin D → ℝ := fun i => pairMidpoint (a i) (b i)
    set P_fib := fiberProjector e
    set P_loc : Fin k → Matrix (Fin D) (Fin D) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
    have hfib := origin_reflection_obstruction_and_affine_fiber_involution.2.2.2 e he
    have hPloc_orth : ∀ i : Fin k, IsOrthProjector (P_loc i) := fun i =>
      rankOne_isOrthProjector (by simpa using he i i)
    have hroute_i : ∀ i : Fin k, contextRouter hk c (q i) = i := fun i =>
      (hball_route hk c hc_unit δ_sep i (fun j hj => hsep i j hj.symm) (q i) (hq_ball i)).2
    have hfib_swap := (hfib.2.2.2 a b (fun _ => r) hdiff).1
    have hswap_all : ∀ i : Fin k,
        routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) = b i ∧
        routedAffineReflect hk c m (fun _ => P_fib) (q i) (b i) = a i ∧
        routedAffineReflect hk c m P_loc (q i) (a i) = b i ∧
        routedAffineReflect hk c m P_loc (q i) (b i) = a i := by
      intro i
      have hloc_Pd : P_loc i *ᵥ pairHalfDiff (a i) (b i) = pairHalfDiff (a i) (b i) := by
        rw [hdiff i]
        dsimp only [P_loc]
        rw [vecMulVec_mulVec_w16b, dotProduct_smul, smul_eq_mul, he i i, if_pos rfl, mul_one]
      have hloc_swap := (origin_reflection_obstruction_and_affine_fiber_involution.2.2.1
        (m i) (P_loc i) (hPloc_orth i)).2.2.2.1 (a i) (b i) rfl hloc_Pd
      refine ⟨?_, ?_, ?_, ?_⟩
      · unfold routedAffineReflect; rw [hroute_i i]; exact (hfib_swap i).1
      · unfold routedAffineReflect; rw [hroute_i i]; exact (hfib_swap i).2
      · unfold routedAffineReflect; rw [hroute_i i]; exact hloc_swap.1
      · unfold routedAffineReflect; rw [hroute_i i]; exact hloc_swap.2.1
    have hsum_fib : ∑ i : Fin k,
        dotProduct (routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) - b i)
          (routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) - b i) = 0 := by
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [(hswap_all i).1, sub_self, dotProduct_zero]
    have hsum_loc : ∑ i : Fin k,
        dotProduct (routedAffineReflect hk c m P_loc (q i) (a i) - b i)
          (routedAffineReflect hk c m P_loc (q i) (a i) - b i) = 0 := by
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [(hswap_all i).2.2.1, sub_self, dotProduct_zero]
    refine ⟨hfib.1, hPloc_orth, hswap_all, hsum_fib, hsum_loc, fun u hu => ?_⟩
    set d : Fin k → Fin D → ℝ := fun i => r • e i
    have hd_orth : ∀ i j : Fin k, i ≠ j → dotProduct (d i) (d j) = 0 := by
      intro i j hij
      dsimp only [d]
      rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, he i j, if_neg hij]
      ring
    have hd_norm : ∀ i : Fin k, dotProduct (d i) (d i) = r ^ 2 := by
      intro i
      dsimp only [d]
      rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, he i i, if_pos rfl]
      ring
    have hhouse := ((origin_reflection_obstruction_and_affine_fiber_involution.1 u hu).2.2.2.2.2.2
      (r ^ 2) d (sq_nonneg r) hd_orth hd_norm).2.2.2 a b hdiff hk
    refine ⟨hhouse, fun hk2 => ?_⟩
    have hpair_sq : ∀ i : Fin k, dotProduct (a i - b i) (a i - b i) = 4 * r ^ 2 := by
      intro i
      have hab : a i - b i = (2 : ℝ) • pairHalfDiff (a i) (b i) := by
        funext l; simp [pairHalfDiff]
      rw [hab, hdiff i, smul_smul, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul,
        he i i, if_pos rfl]
      ring
    have hsum_ab : ∑ i : Fin k, dotProduct (a i - b i) (a i - b i) = (k : ℝ) * (4 * r ^ 2) := by
      simp [hpair_sq]
    have hfactor_pos : 0 < 1 - 1 / (k : ℝ) := by
      have hk_gt1 : (1 : ℝ) < (k : ℝ) := by exact_mod_cast (show 1 < k by omega)
      have hdiv_lt1 : 1 / (k : ℝ) < 1 := (div_lt_one (by linarith)).mpr hk_gt1
      linarith
    have hfloor_pos : 0 < (1 - 1 / (k : ℝ)) * (∑ i : Fin k, dotProduct (a i - b i) (a i - b i)) := by
      rw [hsum_ab]
      exact mul_pos hfactor_pos (mul_pos (Nat.cast_pos.mpr hk) (mul_pos (by norm_num) (sq_pos_of_pos hr)))
    have hmid_nn : 0 ≤ 4 * (∑ i : Fin k, (dotProduct (m i) u) ^ 2) :=
      mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => sq_nonneg _)
    exact ⟨hfloor_pos, by linarith⟩
  · -- (c) Sharp boundary vanishing, adversarial misrouting & exact Pythagorean swap-error iff
    intro k D hk c hc_unit
    refine ⟨fun iStar j hj => ?_, fun m P iStar j q a b hroute hPj hmid => ?_⟩
    · dsimp only
      set δ_ij := euclidNorm (c iStar - c j)
      have hchord_i : ∀ t : ℝ, chordQuery (c iStar) (c j) t - c iStar = t • (c j - c iStar) := by
        intro t; funext r; simp only [chordQuery, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
      have hchord_j : ∀ t : ℝ, chordQuery (c iStar) (c j) t - c j = (1 - t) • (c iStar - c j) := by
        intro t; funext r; simp only [chordQuery, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
      have hchord_all : ∀ t : ℝ,
          euclidNorm (chordQuery (c iStar) (c j) t - c iStar) = |t| * δ_ij ∧
          euclidNorm (chordQuery (c iStar) (c j) t - c j) = |1 - t| * δ_ij ∧
          contextBondEnergy (chordQuery (c iStar) (c j) t) (c j)
            - contextBondEnergy (chordQuery (c iStar) (c j) t) (c iStar)
            = ((1 - 2 * t) / 2) * δ_ij ^ 2 := by
        intro t
        have hdi : euclidNorm (chordQuery (c iStar) (c j) t - c iStar) = |t| * δ_ij := by
          rw [hchord_i t, euclidNorm_smul, euclidNorm_sub_comm (c j) (c iStar)]
        have hdj : euclidNorm (chordQuery (c iStar) (c j) t - c j) = |1 - t| * δ_ij := by
          rw [hchord_j t, euclidNorm_smul]
        have hsq := query_unit_sq_diff (chordQuery (c iStar) (c j) t) (c iStar) (c j)
          (hc_unit iStar) (hc_unit j)
        have he : contextBondEnergy (chordQuery (c iStar) (c j) t) (c j)
            - contextBondEnergy (chordQuery (c iStar) (c j) t) (c iStar)
            = dotProduct (chordQuery (c iStar) (c j) t) (c iStar)
              - dotProduct (chordQuery (c iStar) (c j) t) (c j) := by
          rw [contextBondEnergy_eq_neg_dot, contextBondEnergy_eq_neg_dot]; ring
        have he_val : contextBondEnergy (chordQuery (c iStar) (c j) t) (c j)
            - contextBondEnergy (chordQuery (c iStar) (c j) t) (c iStar)
            = ((1 - 2 * t) / 2) * δ_ij ^ 2 := by
          rw [he]
          have h1 : dotProduct (chordQuery (c iStar) (c j) t) (c iStar)
              - dotProduct (chordQuery (c iStar) (c j) t) (c j)
              = (1 / 2 : ℝ) * (euclidNorm (chordQuery (c iStar) (c j) t - c j) ^ 2
                  - euclidNorm (chordQuery (c iStar) (c j) t - c iStar) ^ 2) := by linarith
          rw [h1, hdi, hdj, mul_pow, mul_pow, sq_abs, sq_abs]
          ring
        exact ⟨hdi, hdj, he_val⟩
      refine ⟨hchord_all, ?_, ?_, ?_, ?_⟩
      · -- Exact half-separation chord midpoint
        have hmid_eq : chordQuery (c iStar) (c j) (1 / 2) = pairMidpoint (c iStar) (c j) := by
          funext r; simp only [chordQuery, pairMidpoint, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
        obtain ⟨hdi, hdj, hev⟩ := hchord_all (1 / 2)
        have hdi' : euclidNorm (chordQuery (c iStar) (c j) (1 / 2) - c iStar) = δ_ij / 2 := by
          rw [hdi, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]; ring
        have hdj' : euclidNorm (chordQuery (c iStar) (c j) (1 / 2) - c j) = δ_ij / 2 := by
          rw [hdj, show (1 : ℝ) - 1 / 2 = 1 / 2 by norm_num, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]; ring
        have heq_e : contextBondEnergy (chordQuery (c iStar) (c j) (1 / 2)) (c j)
            = contextBondEnergy (chordQuery (c iStar) (c j) (1 / 2)) (c iStar) := by
          have : ((1 - 2 * (1 / 2 : ℝ)) / 2) * δ_ij ^ 2 = 0 := by ring
          linarith
        have heq_d : dotProduct (chordQuery (c iStar) (c j) (1 / 2)) (c iStar)
            = dotProduct (chordQuery (c iStar) (c j) (1 / 2)) (c j) := by
          rw [contextBondEnergy_eq_neg_dot, contextBondEnergy_eq_neg_dot] at heq_e
          linarith
        exact ⟨hmid_eq, hdi', hdj', heq_e, heq_d⟩
      · -- Unit-sphere exact tie midpoint
        intro hsum_ne
        have hnorm_pos : 0 < euclidNorm (c iStar + c j) := (euclidNorm_pos_iff_w16b _).mpr hsum_ne
        have hunit : dotProduct (MetricCompatibilityAndShrinkage.unitVec (c iStar + c j))
            (MetricCompatibilityAndShrinkage.unitVec (c iStar + c j)) = 1 := by
          unfold MetricCompatibilityAndShrinkage.unitVec
          rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, ← euclidNorm_sq]
          field_simp [hnorm_pos.ne']
        have htie : contextBondEnergy (MetricCompatibilityAndShrinkage.unitVec (c iStar + c j)) (c j)
            = contextBondEnergy (MetricCompatibilityAndShrinkage.unitVec (c iStar + c j)) (c iStar) := by
          rw [contextBondEnergy_eq_neg_dot, contextBondEnergy_eq_neg_dot]
          unfold MetricCompatibilityAndShrinkage.unitVec
          rw [smul_dotProduct, smul_dotProduct, add_dotProduct, add_dotProduct,
            hc_unit iStar, hc_unit j, dotProduct_comm (c iStar) (c j), add_comm (dotProduct (c j) (c iStar)) 1]
        exact ⟨hunit, htie⟩
      · -- Strict misrouting past half-separation
        intro hne t ht
        have hδ_pos : 0 < δ_ij := (euclidNorm_pos_iff_w16b _).mpr (sub_ne_zero.mpr hne)
        obtain ⟨hdi, _, hev⟩ := hchord_all t
        have hdist_gt : δ_ij / 2 < euclidNorm (chordQuery (c iStar) (c j) t - c iStar) := by
          rw [hdi, abs_of_pos (by linarith)]
          nlinarith
        have he_lt : contextBondEnergy (chordQuery (c iStar) (c j) t) (c j)
            < contextBondEnergy (chordQuery (c iStar) (c j) t) (c iStar) := by
          have hneg : ((1 - 2 * t) / 2) * δ_ij ^ 2 < 0 := by nlinarith [sq_pos_of_pos hδ_pos]
          linarith
        exact ⟨hdist_gt, he_lt, argminScore_ne_of_lt hk _ he_lt⟩
      · -- Exact selection of j when (iStar, j) attains minimum separation
        intro δ_sep hδ_pos hsep_j hδ_eq t ht1 ht2
        obtain ⟨_, hdj, _⟩ := hchord_all t
        have hball_j : euclidNorm (chordQuery (c iStar) (c j) t - c j) < δ_sep / 2 := by
          rw [hdj, hδ_eq]
          have habs : |1 - t| < 1 / 2 := abs_lt.mpr ⟨by linarith, by linarith⟩
          nlinarith
        have hsel := (hball_route hk c hc_unit δ_sep j hsep_j (chordQuery (c iStar) (c j) t) hball_j).2
        exact ⟨hsel, by rw [hsel]; exact hj⟩
    · -- Exact Pythagorean misrouting swap-error law
      dsimp only
      have herr_rew : routedAffineReflect hk c m P q a - b = affineReflect (m j) (P j) a - b := by
        unfold routedAffineReflect; rw [hroute]
      rw [herr_rew]
      obtain ⟨hvec, hsq, hiff⟩ := misrouted_affineReflect_error (m_j := m j) hPj hmid
      refine ⟨hvec, hsq, hiff, fun hPd0 => ?_, fun hPdd => ?_⟩
      · have h1m : (1 - P j) *ᵥ pairHalfDiff a b = pairHalfDiff a b := by
          rw [Matrix.sub_mulVec, Matrix.one_mulVec, hPd0, sub_zero]
        have hab_sq : 4 * dotProduct (pairHalfDiff a b) (pairHalfDiff a b)
            = dotProduct (a - b) (a - b) := by
          have hab : a - b = (2 : ℝ) • pairHalfDiff a b := by
            funext r; simp [pairHalfDiff]
          rw [hab, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]; ring
        have hsq_orth : dotProduct (affineReflect (m j) (P j) a - b) (affineReflect (m j) (P j) a - b)
            = dotProduct (a - b) (a - b)
              + 4 * dotProduct (P j *ᵥ (m iStar - m j)) (P j *ᵥ (m iStar - m j)) := by
          rw [hsq, h1m]; linarith
        have hnn := dotProduct_self_nonneg (P j *ᵥ (m iStar - m j))
        refine ⟨hsq_orth, by linarith, fun hab_ne => ?_⟩
        rw [euclidNorm_pos_iff_w16b, ← dotProduct_self_pos_iff_w16b, hsq_orth]
        have hab_pos : 0 < dotProduct (a - b) (a - b) :=
          (dotProduct_self_pos_iff_w16b _).mpr (sub_ne_zero.mpr hab_ne)
        linarith
      · have h1m : (1 - P j) *ᵥ pairHalfDiff a b = 0 := by
          rw [Matrix.sub_mulVec, Matrix.one_mulVec, hPdd, sub_self]
        have hsq_sh : dotProduct (affineReflect (m j) (P j) a - b) (affineReflect (m j) (P j) a - b)
            = 4 * dotProduct (P j *ᵥ (m iStar - m j)) (P j *ᵥ (m iStar - m j)) := by
          rw [hsq, h1m, dotProduct_zero, zero_add]
        refine ⟨hsq_sh, ?_⟩
        rw [hiff]
        simp [hPdd]

end ContextRoutedLocalFiberSelection

/-! ============================================================================
    SECTION 2 — TWO-SUBSPACE MAHALANOBIS GOLDILOCKS BAND &
    LINEAR MIXTURE TOP-1 PRESERVATION VS. ADDITIVE GIBBS TILTING INVERSION
    ============================================================================ -/

section MahalanobisGoldilocksAndMixtureTop1

/-- Canonical two-subspace spectral bath `G(κ) = κ • P_dom + (1 - P_dom)` normalized to unit
sub-dominant eigenvalue (`twoSubspaceBath κ 1 P_dom`). Scale invariance gives
`mahalCos (twoSubspaceBath lam_dom lam_sub P_dom) = mahalCos (goldilocksBath (lam_dom / lam_sub) P_dom)`. -/
def goldilocksBath {D : ℕ} (κ : ℝ) (P_dom : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  twoSubspaceBath κ 1 P_dom

/-- Exact closed-form lower Goldilocks threshold `κ_min` above which symmetric two-subspace
Mahalanobis beats the dominant hub distractor `z_dom`: larger root of
`(s_dom + κ * s_sub)² - c_dom² * (a_h² + κ * b_h²) = 0`.
**Domain of validity:** equals the stated root when `0 ≤ s_dom`, `0 < s_sub`, and unwhitened
fails/ties (`unitCos h q ≤ |unitCos z_dom q|`, guaranteeing `A = s_sub² > 0` and discriminant `≥ 0`);
outside this guarded domain the real formula returns an unconstrained real value. -/
noncomputable def goldilocksKappaMin (a_h b_h s_dom s_sub c_dom : ℝ) : ℝ :=
  let A := s_sub ^ 2
  let B := 2 * s_dom * s_sub - c_dom ^ 2 * b_h ^ 2
  let C := s_dom ^ 2 - c_dom ^ 2 * a_h ^ 2
  (-B + Real.sqrt (B ^ 2 - 4 * A * C)) / (2 * A)

/-- Exact closed-form upper Goldilocks threshold `κ_max` below which symmetric two-subspace
Mahalanobis beats the sub-dominant distractor `z_sub`: positive root of
`(c_sub² * b_h² - s_sub²) * κ² + (c_sub² * a_h² - 2 * s_dom * s_sub) * κ - s_dom² = 0`.
**Domain of validity:** equals the stated unique positive root when `0 < s_dom`, `0 ≤ s_sub`,
`0 < c_sub`, and hard PC deletion fails (`s_sub / (b_h * b_q) < c_sub / b_q`, guaranteeing
`A = c_sub² * b_h² - s_sub² > 0` and discriminant `> 0`); outside this guarded domain the real
formula returns an unconstrained real value. -/
noncomputable def goldilocksKappaMax (a_h b_h s_dom s_sub c_sub : ℝ) : ℝ :=
  let A := c_sub ^ 2 * b_h ^ 2 - s_sub ^ 2
  let B := c_sub ^ 2 * a_h ^ 2 - 2 * s_dom * s_sub
  let C := -s_dom ^ 2
  (-B + Real.sqrt (B ^ 2 - 4 * A * C)) / (2 * A)

/-- Convex linear probability mixture `(1 - α) * p_base w + α * p_geom w` (definitionally equal
to `CacheBurstinessPortalAndLoopClosure.cacheMix p_base p_geom α w`). -/
def linearMix {V : ℕ} (p_base p_geom : Fin V → ℝ) (α : ℝ) (w : Fin V) : ℝ :=
  (1 - α) * p_base w + α * p_geom w

/-- Exact critical inverse temperature `β_flip = log (p_base wStar / p_base w') / (⟨b, u w'⟩ - ⟨b, u wStar⟩)`
at which additive Gibbs log-tilting `geomContextProb p_base β b u` inverts the **pairwise**
probability ordering between `wStar` and `w'`.
**Domain of validity:** equals the stated pairwise inversion threshold when `IsPosProbDist p_base`
and `dotProduct b (u wStar) < dotProduct b (u w')` (guaranteeing positive probabilities and
strictly positive denominator); outside this guarded domain the real formula returns an
unconstrained real value. -/
noncomputable def gibbsFlipBeta {V D : ℕ} (p_base : Fin V → ℝ) (b : Fin D → ℝ)
    (u : Fin V → Fin D → ℝ) (wStar w' : Fin V) : ℝ :=
  Real.log (p_base wStar / p_base w') / (dotProduct b (u w') - dotProduct b (u wStar))

private lemma twoSubspaceBath_inv_mulVec {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) {lam_dom lam_sub : ℝ} (hld : 0 < lam_dom) (hls : 0 < lam_sub)
    (x y : Fin D → ℝ) :
    mahalInner (twoSubspaceBath lam_dom lam_sub P_dom) x y
      = (1 / lam_dom) * dotProduct (P_dom *ᵥ x) (P_dom *ᵥ y)
        + (1 / lam_sub) * dotProduct ((1 - P_dom) *ᵥ x) ((1 - P_dom) *ᵥ y) := by
  have hinv := (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hld hls).2.1
  unfold mahalInner
  rw [hinv]
  unfold twoSubspaceBath
  rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec, dotProduct_add, dotProduct_smul,
    dotProduct_smul, smul_eq_mul, smul_eq_mul,
    isOrthProj_apply_eq_self_dot_w16b hP x y,
    isOrthProj_apply_eq_self_dot_w16b (isOrthProj_compl_w16b hP) x y]

private lemma twoSubspaceBath_scale_invariance {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) {lam_dom lam_sub : ℝ} (hld : 0 < lam_dom) (hls : 0 < lam_sub)
    (x y : Fin D → ℝ) :
    mahalCos (twoSubspaceBath lam_dom lam_sub P_dom) x y
      = mahalCos (goldilocksBath (lam_dom / lam_sub) P_dom) x y := by
  have hκ : 0 < lam_dom / lam_sub := div_pos hld hls
  have hinner : ∀ u v : Fin D → ℝ,
      mahalInner (twoSubspaceBath lam_dom lam_sub P_dom) u v
        = (1 / lam_sub) * mahalInner (goldilocksBath (lam_dom / lam_sub) P_dom) u v := by
    intro u v
    unfold goldilocksBath
    rw [twoSubspaceBath_inv_mulVec hP hld hls, twoSubspaceBath_inv_mulVec hP hκ one_pos]
    field_simp [hld.ne', hls.ne']
  have hnorm : ∀ u : Fin D → ℝ,
      mahalNorm (twoSubspaceBath lam_dom lam_sub P_dom) u
        = Real.sqrt (1 / lam_sub) * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) u := by
    intro u
    unfold mahalNorm mahalNormSq
    rw [hinner u u, Real.sqrt_mul (by positivity)]
  unfold mahalCos
  rw [hinner x y, hnorm x, hnorm y]
  have hsq : Real.sqrt (1 / lam_sub) * Real.sqrt (1 / lam_sub) = 1 / lam_sub := by
    rw [← sq, Real.sq_sqrt (by positivity)]
  calc (1 / lam_sub) * mahalInner (goldilocksBath (lam_dom / lam_sub) P_dom) x y
        / (Real.sqrt (1 / lam_sub) * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) x
          * (Real.sqrt (1 / lam_sub) * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) y))
      = ((1 / lam_sub) * mahalInner (goldilocksBath (lam_dom / lam_sub) P_dom) x y)
        / ((1 / lam_sub) * (mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) x
            * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) y)) := by
          congr 1
          calc Real.sqrt (1 / lam_sub) * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) x
                * (Real.sqrt (1 / lam_sub) * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) y)
              = (Real.sqrt (1 / lam_sub) * Real.sqrt (1 / lam_sub))
                * (mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) x
                    * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) y) := by ring
            _ = (1 / lam_sub)
                * (mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) x
                    * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) y) := by rw [hsq]
    _ = mahalInner (goldilocksBath (lam_dom / lam_sub) P_dom) x y
        / (mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) x
            * mahalNorm (goldilocksBath (lam_dom / lam_sub) P_dom) y) :=
        mul_div_mul_left _ _ (by positivity)

private lemma goldilocksBath_one_eq_one {D : ℕ} (P_dom : Matrix (Fin D) (Fin D) ℝ) :
    goldilocksBath 1 P_dom = 1 := by
  unfold goldilocksBath twoSubspaceBath
  simp

private lemma mahalCos_one_eq_unitCos {D : ℕ} (x y : Fin D → ℝ) :
    mahalCos (1 : Matrix (Fin D) (Fin D) ℝ) x y = unitCos x y := by
  have hinv1 : (1 : Matrix (Fin D) (Fin D) ℝ)⁻¹ = 1 :=
    Matrix.inv_eq_right_inv (Matrix.mul_one 1)
  unfold mahalCos mahalNorm mahalNormSq mahalInner
  simp only [hinv1, Matrix.one_mulVec, unitCos_eq_div_w16b]
  rfl

private lemma goldilocks_closed_forms {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) {κ : ℝ} (hκ : 0 < κ) (h q z_dom z_sub : Fin D → ℝ)
    (hzd_dom : P_dom *ᵥ z_dom = z_dom) (hzd_unit : dotProduct z_dom z_dom = 1)
    (hzs_sub : (1 - P_dom) *ᵥ z_sub = z_sub) (hzs_unit : dotProduct z_sub z_sub = 1) :
    let a_h := euclidNorm (P_dom *ᵥ h)
    let b_h := euclidNorm ((1 - P_dom) *ᵥ h)
    let a_q := euclidNorm (P_dom *ᵥ q)
    let b_q := euclidNorm ((1 - P_dom) *ᵥ q)
    let s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
    let s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
    let c_dom := dotProduct z_dom q
    let c_sub := dotProduct z_sub q
    mahalCos (goldilocksBath κ P_dom) h q
      = (s_dom + κ * s_sub) / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
    mahalCos (goldilocksBath κ P_dom) z_dom q
      = c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) ∧
    mahalCos (goldilocksBath κ P_dom) z_sub q
      = c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) := by
  dsimp only
  set a_h := euclidNorm (P_dom *ᵥ h)
  set b_h := euclidNorm ((1 - P_dom) *ᵥ h)
  set a_q := euclidNorm (P_dom *ᵥ q)
  set b_q := euclidNorm ((1 - P_dom) *ᵥ q)
  set s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
  set s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
  have hnorm_gen : ∀ u : Fin D → ℝ,
      mahalNorm (goldilocksBath κ P_dom) u
        = Real.sqrt (euclidNorm (P_dom *ᵥ u) ^ 2 + κ * euclidNorm ((1 - P_dom) *ᵥ u) ^ 2)
          / Real.sqrt κ := by
    intro u
    unfold mahalNorm mahalNormSq goldilocksBath
    rw [twoSubspaceBath_inv_mulVec hP hκ one_pos, ← euclidNorm_sq, ← euclidNorm_sq]
    have hrew : (1 / κ) * euclidNorm (P_dom *ᵥ u) ^ 2 + (1 / (1 : ℝ)) * euclidNorm ((1 - P_dom) *ᵥ u) ^ 2
        = (euclidNorm (P_dom *ᵥ u) ^ 2 + κ * euclidNorm ((1 - P_dom) *ᵥ u) ^ 2) / κ := by
      field_simp [hκ.ne']
    rw [hrew, Real.sqrt_div (by positivity)]
  have hzd_sub : (1 - P_dom) *ᵥ z_dom = 0 := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, hzd_dom, sub_self]
  have hzs_dom : P_dom *ᵥ z_sub = 0 := by
    have h1 := hzs_sub
    rw [Matrix.sub_mulVec, Matrix.one_mulVec] at h1
    funext r
    have hr := congrFun h1 r
    simp only [Pi.sub_apply] at hr
    simp only [Pi.zero_apply]
    linarith
  have hcdom_eq : dotProduct (P_dom *ᵥ z_dom) (P_dom *ᵥ q) = dotProduct z_dom q := by
    calc dotProduct (P_dom *ᵥ z_dom) (P_dom *ᵥ q)
        = dotProduct z_dom (P_dom *ᵥ q) := by rw [hzd_dom]
      _ = dotProduct z_dom (P_domᵀ *ᵥ q) := by rw [hP.1]
      _ = dotProduct (P_dom *ᵥ z_dom) q := dotProduct_mulVec_transpose_left_w16b P_dom z_dom q
      _ = dotProduct z_dom q := by rw [hzd_dom]
  have hcsub_eq : dotProduct ((1 - P_dom) *ᵥ z_sub) ((1 - P_dom) *ᵥ q) = dotProduct z_sub q := by
    have hPc := isOrthProj_compl_w16b hP
    calc dotProduct ((1 - P_dom) *ᵥ z_sub) ((1 - P_dom) *ᵥ q)
        = dotProduct z_sub ((1 - P_dom) *ᵥ q) := by rw [hzs_sub]
      _ = dotProduct z_sub ((1 - P_dom)ᵀ *ᵥ q) := by rw [hPc.1]
      _ = dotProduct ((1 - P_dom) *ᵥ z_sub) q := dotProduct_mulVec_transpose_left_w16b (1 - P_dom) z_sub q
      _ = dotProduct z_sub q := by rw [hzs_sub]
  have hsk_pos : 0 < Real.sqrt κ := Real.sqrt_pos.mpr hκ
  have hsk_sq : Real.sqrt κ * Real.sqrt κ = κ := by rw [← sq, Real.sq_sqrt (le_of_lt hκ)]
  refine ⟨?_, ?_, ?_⟩
  · -- target h vs q
    unfold mahalCos
    rw [hnorm_gen h, hnorm_gen q]
    unfold goldilocksBath
    rw [twoSubspaceBath_inv_mulVec hP hκ one_pos]
    have hnum : (1 / κ) * s_dom + (1 / (1 : ℝ)) * s_sub = (s_dom + κ * s_sub) / κ := by
      field_simp [hκ.ne']
    rw [hnum, div_mul_div_comm, hsk_sq, div_div_div_cancel_right₀ hκ.ne']
  · -- dominant hub distractor z_dom vs q
    unfold mahalCos
    rw [hnorm_gen z_dom, hnorm_gen q]
    unfold goldilocksBath
    rw [twoSubspaceBath_inv_mulVec hP hκ one_pos, hzd_sub, zero_dotProduct, mul_zero, add_zero,
      hcdom_eq, euclidNorm_zero, hzd_dom, euclidNorm_sq, hzd_unit]
    simp only [zero_pow (by norm_num : 2 ≠ 0), mul_zero, add_zero, Real.sqrt_one]
    have hnum : (1 / κ) * dotProduct z_dom q = dotProduct z_dom q / κ := by ring
    rw [hnum, div_mul_div_comm, one_mul, hsk_sq, div_div_div_cancel_right₀ hκ.ne']
  · -- sub-dominant distractor z_sub vs q
    unfold mahalCos
    rw [hnorm_gen z_sub, hnorm_gen q]
    unfold goldilocksBath
    rw [twoSubspaceBath_inv_mulVec hP hκ one_pos, hzs_dom, zero_dotProduct, mul_zero, zero_add,
      hcsub_eq, euclidNorm_zero, hzs_sub, euclidNorm_sq, hzs_unit]
    simp only [zero_pow (by norm_num : 2 ≠ 0), zero_add, mul_one, one_div_one, one_mul]
    rw [div_self hsk_pos.ne', one_mul, div_div_eq_mul_div]

private lemma tendsto_goldilocks_limits {a_h b_h a_q b_q s_dom s_sub c_dom c_sub : ℝ}
    (hbh : 0 < b_h) (hbq : 0 < b_q) :
    Filter.Tendsto
      (fun κ : ℝ => (s_dom + κ * s_sub) / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)))
      Filter.atTop (nhds (s_sub / (b_h * b_q))) ∧
    Filter.Tendsto
      (fun κ : ℝ => c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2))
      Filter.atTop (nhds 0) ∧
    Filter.Tendsto
      (fun κ : ℝ => c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2))
      Filter.atTop (nhds (c_sub / b_q)) := by
  have hinv0 : Filter.Tendsto (fun κ : ℝ => κ⁻¹) Filter.atTop (nhds 0) :=
    tendsto_inv_atTop_zero
  have hden_lim : ∀ (a b : ℝ), 0 < b →
      Filter.Tendsto (fun κ : ℝ => Real.sqrt (a ^ 2 * κ⁻¹ + b ^ 2)) Filter.atTop (nhds b) := by
    intro a b hb
    have h1 : Filter.Tendsto (fun κ : ℝ => a ^ 2 * κ⁻¹ + b ^ 2) Filter.atTop (nhds (a ^ 2 * 0 + b ^ 2)) :=
      (hinv0.const_mul (a ^ 2)).add tendsto_const_nhds
    simp only [mul_zero, zero_add] at h1
    simpa [Real.sqrt_sq (le_of_lt hb)] using h1.sqrt
  have h_hq : Filter.Tendsto
      (fun κ : ℝ => (s_dom + κ * s_sub) / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)))
      Filter.atTop (nhds (s_sub / (b_h * b_q))) := by
    have hnum : Filter.Tendsto (fun κ : ℝ => s_dom * κ⁻¹ + s_sub) Filter.atTop (nhds s_sub) := by
      simpa using (hinv0.const_mul s_dom).add (tendsto_const_nhds (x := s_sub))
    have hden : Filter.Tendsto
        (fun κ : ℝ => Real.sqrt (a_h ^ 2 * κ⁻¹ + b_h ^ 2) * Real.sqrt (a_q ^ 2 * κ⁻¹ + b_q ^ 2))
        Filter.atTop (nhds (b_h * b_q)) :=
      (hden_lim a_h b_h hbh).mul (hden_lim a_q b_q hbq)
    have hdiv := hnum.div hden (mul_pos hbh hbq).ne'
    refine hdiv.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with κ hκ
    dsimp only [Pi.div_apply]
    have hsq : Real.sqrt κ * Real.sqrt κ = κ := by rw [← sq, Real.sq_sqrt (le_of_lt hκ)]
    have h1 : Real.sqrt (a_h ^ 2 * κ⁻¹ + b_h ^ 2) = Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) / Real.sqrt κ := by
      rw [← Real.sqrt_div (by positivity)]
      congr 1; field_simp [hκ.ne']
    have h2 : Real.sqrt (a_q ^ 2 * κ⁻¹ + b_q ^ 2) = Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) / Real.sqrt κ := by
      rw [← Real.sqrt_div (by positivity)]
      congr 1; field_simp [hκ.ne']
    rw [h1, h2, div_mul_div_comm, hsq]
    have h3 : s_dom * κ⁻¹ + s_sub = (s_dom + κ * s_sub) / κ := by field_simp [hκ.ne']
    rw [h3, div_div_div_cancel_right₀ hκ.ne']
  have h_dom : Filter.Tendsto
      (fun κ : ℝ => c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2))
      Filter.atTop (nhds 0) := by
    have hsq_top : Filter.Tendsto (fun κ : ℝ => a_q ^ 2 + κ * b_q ^ 2) Filter.atTop Filter.atTop := by
      have h1 : Filter.Tendsto (fun κ : ℝ => κ * b_q ^ 2) Filter.atTop Filter.atTop :=
        Filter.Tendsto.atTop_mul_const (sq_pos_of_pos hbq) Filter.tendsto_id
      exact Filter.tendsto_atTop_add_const_left Filter.atTop (a_q ^ 2) h1
    have hrt_top : Filter.Tendsto (fun κ : ℝ => Real.sqrt (a_q ^ 2 + κ * b_q ^ 2))
        Filter.atTop Filter.atTop :=
      Real.tendsto_sqrt_atTop.comp hsq_top
    simpa [div_eq_mul_inv] using (tendsto_inv_atTop_zero.comp hrt_top).const_mul c_dom
  have h_sub : Filter.Tendsto
      (fun κ : ℝ => c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2))
      Filter.atTop (nhds (c_sub / b_q)) := by
    have hdiv := (tendsto_const_nhds (x := c_sub)).div (hden_lim a_q b_q hbq) hbq.ne'
    refine hdiv.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with κ hκ
    dsimp only [Pi.div_apply]
    have h2 : Real.sqrt (a_q ^ 2 * κ⁻¹ + b_q ^ 2) = Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) / Real.sqrt κ := by
      rw [← Real.sqrt_div (by positivity)]
      congr 1; field_simp [hκ.ne']
    rw [h2, div_div_eq_mul_div]
  exact ⟨h_hq, h_dom, h_sub⟩

private lemma quad_dom_threshold {a_h b_h s_dom s_sub c_dom : ℝ}
    (hs_sub : 0 < s_sub)
    (hQ1 : (s_dom + s_sub) ^ 2 ≤ c_dom ^ 2 * (a_h ^ 2 + b_h ^ 2)) :
    let κ_min := goldilocksKappaMin a_h b_h s_dom s_sub c_dom
    1 ≤ κ_min ∧
    ((s_dom + s_sub) ^ 2 < c_dom ^ 2 * (a_h ^ 2 + b_h ^ 2) → 1 < κ_min) ∧
    (∀ κ : ℝ, 1 ≤ κ →
      (c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔ κ_min < κ)) ∧
    (s_dom ^ 2 ≤ c_dom ^ 2 * a_h ^ 2 →
      ∀ κ : ℝ, 0 < κ →
        (c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔ κ_min < κ)) := by
  dsimp only
  set A := s_sub ^ 2
  set B := 2 * s_dom * s_sub - c_dom ^ 2 * b_h ^ 2
  set C := s_dom ^ 2 - c_dom ^ 2 * a_h ^ 2
  set D := B ^ 2 - 4 * A * C
  set r₁ := (-B - Real.sqrt D) / (2 * A)
  set r₂ := (-B + Real.sqrt D) / (2 * A)
  have hA : 0 < A := sq_pos_of_pos hs_sub
  have hQ_eq : ∀ κ : ℝ, (s_dom + κ * s_sub) ^ 2 - c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2)
      = A * κ ^ 2 + B * κ + C := fun κ => by dsimp only [A, B, C]; ring
  have hQ1_le : A + B + C ≤ 0 := by
    have := hQ_eq 1; simp only [one_pow, mul_one, one_mul] at this; linarith
  have hD_id : D = (2 * A + B) ^ 2 - 4 * A * (A + B + C) := by dsimp only [D]; ring
  have hD_ge_sq : (2 * A + B) ^ 2 ≤ D := by
    rw [hD_id]
    have h4 : 4 * A * (A + B + C) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by linarith) hQ1_le
    linarith
  have hD_nn : 0 ≤ D := le_trans (sq_nonneg (2 * A + B)) hD_ge_sq
  have hfac : ∀ κ : ℝ, A * κ ^ 2 + B * κ + C = A * (κ - r₁) * (κ - r₂) := by
    intro κ
    dsimp only [r₁, r₂]
    have hsq : (Real.sqrt D) ^ 2 = D := Real.sq_sqrt hD_nn
    field_simp [hA.ne']
    nlinarith [hsq]
  have hr1_le_1 : r₁ ≤ 1 := by
    dsimp only [r₁]
    rw [div_le_iff₀ (by linarith)]
    have hrt : -(2 * A + B) ≤ Real.sqrt D := by
      have h1 : |2 * A + B| ≤ Real.sqrt D := by
        rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_le_sqrt hD_ge_sq
      linarith [neg_le_abs (2 * A + B)]
    linarith
  have h1_le_r2 : 1 ≤ r₂ := by
    dsimp only [r₂]
    rw [le_div_iff₀ (by linarith)]
    have hrt : 2 * A + B ≤ Real.sqrt D := by
      have h1 : |2 * A + B| ≤ Real.sqrt D := by
        rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_le_sqrt hD_ge_sq
      linarith [le_abs_self (2 * A + B)]
    linarith
  have h1_lt_r2 : (s_dom + s_sub) ^ 2 < c_dom ^ 2 * (a_h ^ 2 + b_h ^ 2) → 1 < r₂ := by
    intro hstrict
    have hQ1_lt : A + B + C < 0 := by
      have := hQ_eq 1; simp only [one_pow, mul_one, one_mul] at this; linarith
    dsimp only [r₂]
    rw [lt_div_iff₀ (by linarith)]
    have hsq_lt : (2 * A + B) ^ 2 < D := by
      rw [hD_id]
      have h4 : 4 * A * (A + B + C) < 0 := mul_neg_of_pos_of_neg (by linarith) hQ1_lt
      linarith
    have hrt : |2 * A + B| < Real.sqrt D := by
      rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_lt_sqrt (sq_nonneg _) hsq_lt
    linarith [le_abs_self (2 * A + B)]
  have hiff_ge1 : ∀ κ : ℝ, 1 ≤ κ →
      (c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔ r₂ < κ) := by
    intro κ hκ1
    have hdiff : c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔
        0 < A * (κ - r₁) * (κ - r₂) := by
      rw [← hfac κ, ← hQ_eq κ]; exact sub_pos.symm
    rw [hdiff]
    constructor
    · intro hpos
      by_contra hle
      push Not at hle
      have h1 : 0 ≤ A * (κ - r₁) := mul_nonneg (le_of_lt hA) (by linarith)
      have h2 : κ - r₂ ≤ 0 := by linarith
      have hle0 : A * (κ - r₁) * (κ - r₂) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h1 h2
      linarith
    · intro hgt
      exact mul_pos (mul_pos hA (by linarith)) (by linarith)
  have hiff_pos : s_dom ^ 2 ≤ c_dom ^ 2 * a_h ^ 2 →
      ∀ κ : ℝ, 0 < κ →
        (c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔ r₂ < κ) := by
    intro hC_le κ hκ_pos
    have hC : C ≤ 0 := by dsimp only [C]; linarith
    have hr1_le0 : r₁ ≤ 0 := by
      have hprod : A * r₁ * r₂ = C := by
        have h0 := hfac 0; simp only [zero_pow (by norm_num : 2 ≠ 0), mul_zero, add_zero, zero_sub] at h0
        linarith
      by_contra hr1_gt
      push Not at hr1_gt
      have hpos : 0 < A * r₁ * r₂ := mul_pos (mul_pos hA hr1_gt) (by linarith)
      linarith [hC]
    have hdiff : c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔
        0 < A * (κ - r₁) * (κ - r₂) := by
      rw [← hfac κ, ← hQ_eq κ]; exact sub_pos.symm
    rw [hdiff]
    have h1 : 0 < A * (κ - r₁) := mul_pos hA (by linarith)
    constructor
    · intro hpos
      have h2 : 0 < κ - r₂ := pos_of_mul_pos_right hpos (le_of_lt h1)
      linarith
    · intro hgt
      exact mul_pos h1 (by linarith)
  exact ⟨h1_le_r2, h1_lt_r2, hiff_ge1, hiff_pos⟩

private lemma quad_sub_threshold {a_h b_h s_dom s_sub c_sub : ℝ}
    (hs_dom : 0 < s_dom) (hA_pos : 0 < c_sub ^ 2 * b_h ^ 2 - s_sub ^ 2) :
    let κ_max := goldilocksKappaMax a_h b_h s_dom s_sub c_sub
    0 < κ_max ∧
    (∀ κ : ℝ, 0 < κ →
      (c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔ κ < κ_max)) ∧
    (∀ κ : ℝ, 0 < κ →
      ((s_dom + κ * s_sub) ^ 2 < c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) ↔ κ_max < κ)) := by
  dsimp only
  set A := c_sub ^ 2 * b_h ^ 2 - s_sub ^ 2
  set B := c_sub ^ 2 * a_h ^ 2 - 2 * s_dom * s_sub
  set C := -s_dom ^ 2
  set D := B ^ 2 - 4 * A * C
  set r₁ := (-B - Real.sqrt D) / (2 * A)
  set r₂ := (-B + Real.sqrt D) / (2 * A)
  have hC_neg : C < 0 := by dsimp only [C]; linarith [sq_pos_of_pos hs_dom]
  have hD_gt : B ^ 2 < D := by dsimp only [D]; nlinarith
  have hD_nn : 0 ≤ D := by linarith [sq_nonneg B]
  have hrt_gt_abs : |B| < Real.sqrt D := by
    rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_lt_sqrt (sq_nonneg B) hD_gt
  have hr2_pos : 0 < r₂ := by
    dsimp only [r₂]
    refine div_pos ?_ (by linarith)
    linarith [le_abs_self B]
  have hr1_neg : r₁ < 0 := by
    dsimp only [r₁]
    refine div_neg_of_neg_of_pos ?_ (by linarith)
    linarith [neg_le_abs B]
  have hQ_eq : ∀ κ : ℝ, c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) - (s_dom + κ * s_sub) ^ 2
      = A * κ ^ 2 + B * κ + C := fun κ => by dsimp only [A, B, C]; ring
  have hfac : ∀ κ : ℝ, A * κ ^ 2 + B * κ + C = A * (κ - r₁) * (κ - r₂) := by
    intro κ
    dsimp only [r₁, r₂]
    have hsq : (Real.sqrt D) ^ 2 = D := Real.sq_sqrt hD_nn
    field_simp [hA_pos.ne']
    nlinarith [hsq]
  have hr2_eq : r₂ = goldilocksKappaMax a_h b_h s_dom s_sub c_sub := rfl
  refine ⟨hr2_pos, fun κ hκ => ?_, fun κ hκ => ?_⟩
  · have h1 : 0 < A * (κ - r₁) := mul_pos hA_pos (by linarith)
    have hdiff : c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2 ↔
        A * (κ - r₁) * (κ - r₂) < 0 := by
      rw [← hfac κ, ← hQ_eq κ]; exact sub_neg.symm
    rw [hdiff, ← hr2_eq]
    constructor
    · intro hneg
      have h2 : κ - r₂ < 0 := neg_of_mul_neg_right hneg (le_of_lt h1)
      linarith
    · intro hlt
      exact mul_neg_of_pos_of_neg h1 (by linarith)
  · have h1 : 0 < A * (κ - r₁) := mul_pos hA_pos (by linarith)
    have hdiff : (s_dom + κ * s_sub) ^ 2 < c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) ↔
        0 < A * (κ - r₁) * (κ - r₂) := by
      rw [← hfac κ, ← hQ_eq κ]; exact sub_pos.symm
    rw [hdiff, ← hr2_eq]
    constructor
    · intro hpos
      have h2 : 0 < κ - r₂ := pos_of_mul_pos_right hpos (le_of_lt h1)
      linarith
    · intro hgt
      exact mul_pos h1 (by linarith)

private lemma isProbDist_le_one {V : ℕ} {p : Fin V → ℝ} (hp : IsProbDist p) (w : Fin V) :
    p w ≤ 1 := by
  have hle : p w ≤ ∑ v : Fin V, p v :=
    Finset.single_le_sum (fun v _ => hp.1 v) (Finset.mem_univ w)
  linarith [hp.2]

private lemma runner_up_gap_exists {V : ℕ} {p : Fin V → ℝ} {wStar : Fin V}
    (hne : ∃ w' : Fin V, w' ≠ wStar) (htop : ∀ w : Fin V, w ≠ wStar → p w < p wStar) :
    ∃ w₂ : Fin V, w₂ ≠ wStar ∧ 0 < p wStar - p w₂ ∧
      ∀ w : Fin V, w ≠ wStar → p wStar - p w₂ ≤ p wStar - p w := by
  have hnonempty : (Finset.univ.erase wStar).Nonempty := by
    obtain ⟨w', hw'⟩ := hne
    exact ⟨w', Finset.mem_erase.mpr ⟨hw', Finset.mem_univ w'⟩⟩
  obtain ⟨w₂, hw₂_mem, hw₂_max⟩ := Finset.exists_max_image (Finset.univ.erase wStar) p hnonempty
  have hw₂_ne : w₂ ≠ wStar := (Finset.mem_erase.mp hw₂_mem).1
  refine ⟨w₂, hw₂_ne, sub_pos.mpr (htop w₂ hw₂_ne), fun w hw => ?_⟩
  have hle : p w ≤ p w₂ := hw₂_max w (Finset.mem_erase.mpr ⟨hw, Finset.mem_univ w⟩)
  linarith

private lemma gibbs_sharp_linearMix_flip {V : ℕ} {p_base : Fin V → ℝ}
    (hp : IsPosProbDist p_base) {wStar w₂ : Fin V} (hne : w₂ ≠ wStar)
    {δ : ℝ} (hδ : 0 < δ) (hgap : p_base wStar - p_base w₂ = δ)
    {α : ℝ} (hα_gt : δ / (δ + 1) < α) :
    ∃ (β : ℝ) (b : Fin 1 → ℝ) (u : Fin V → Fin 1 → ℝ),
      0 < β ∧
      IsPosProbDist (geomContextProb p_base β b u) ∧
      linearMix p_base (geomContextProb p_base β b u) α wStar
        < linearMix p_base (geomContextProb p_base β b u) α w₂ := by
  have hε : 0 < α * (δ + 1) - δ := by
    have h1 : δ < α * (δ + 1) := (div_lt_iff₀ (by linarith)).mp hα_gt
    linarith
  have hpw2_pos : 0 < p_base w₂ := hp.1 w₂
  have hpw2_lt1 : p_base w₂ < 1 := by
    have hpair : p_base wStar + p_base w₂ ≤ ∑ v : Fin V, p_base v := by
      have hsub : ({wStar, w₂} : Finset (Fin V)) ⊆ Finset.univ := Finset.subset_univ _
      have hle := Finset.sum_le_sum_of_subset_of_nonneg hsub (fun v _ _ => le_of_lt (hp.1 v))
      rwa [Finset.sum_pair hne.symm] at hle
    linarith [hp.2, hp.1 wStar]
  have hrest_pos : 0 < 1 - p_base w₂ := by linarith
  -- Choose M large enough that p_geom w₂ - p_geom wStar > (1 - α) * δ / α
  -- Notice p_geom w₂ - p_geom wStar = (p₂ M - p*) / (p₂ M + (1 - p₂)),
  -- which exceeds (1 - α) δ / α iff p₂ (α (δ + 1) - δ) M > α p* + (1 - α) δ (1 - p₂).
  set RHS : ℝ := α * p_base wStar + (1 - α) * δ * (1 - p_base w₂)
  set M : ℝ := max 2 (RHS / (p_base w₂ * (α * (δ + 1) - δ)) + 1)
  have hM_gt1 : 1 < M := lt_of_lt_of_le (by norm_num) (le_max_left _ _)
  have hM_pos : 0 < M := by linarith
  have hM_gt_rat : RHS / (p_base w₂ * (α * (δ + 1) - δ)) < M :=
    lt_of_lt_of_le (lt_add_one _) (le_max_right _ _)
  set β : ℝ := Real.log M
  have hβ_pos : 0 < β := Real.log_pos hM_gt1
  set b : Fin 1 → ℝ := ![1]
  set u : Fin V → Fin 1 → ℝ := fun w => if w = w₂ then ![1] else ![0]
  have hdot : ∀ w : Fin V, dotProduct b (u w) = if w = w₂ then 1 else 0 := by
    intro w
    by_cases hw : w = w₂
    · subst hw; simp [b, u, dotProduct]
    · simp [b, u, hw, dotProduct]
  have hen : ∀ w : Fin V, geomContextEnergy b (u w) = -(if w = w₂ then (1 : ℝ) else 0) := by
    intro w
    rw [unigram_cache_vs_geometric_context_separation.2.2.1.1, hdot w]
  have hZ_eq : geomPartition p_base β b u = p_base w₂ * M + (1 - p_base w₂) := by
    unfold geomPartition
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w₂)]
    have hw2_term : p_base w₂ * Real.exp (-β * geomContextEnergy b (u w₂)) = p_base w₂ * M := by
      rw [hen w₂, if_pos rfl, show -β * -(1 : ℝ) = β by ring, Real.exp_log hM_pos]
    have hrest_sum : ∑ x ∈ Finset.univ.erase w₂,
        p_base x * Real.exp (-β * geomContextEnergy b (u x)) = 1 - p_base w₂ := by
      have hpt : ∀ x ∈ Finset.univ.erase w₂,
          p_base x * Real.exp (-β * geomContextEnergy b (u x)) = p_base x := by
        intro x hx
        have hne' : x ≠ w₂ := (Finset.mem_erase.mp hx).1
        rw [hen x, if_neg hne', neg_zero, mul_zero, Real.exp_zero, mul_one]
      rw [Finset.sum_congr rfl hpt]
      have htot := Finset.add_sum_erase Finset.univ p_base (Finset.mem_univ w₂)
      linarith [hp.2]
    rw [hw2_term, hrest_sum]
  have hZ_pos : 0 < geomPartition p_base β b u := by rw [hZ_eq]; positivity
  have hpg_w2 : geomContextProb p_base β b u w₂ = (p_base w₂ * M) / geomPartition p_base β b u := by
    unfold geomContextProb
    rw [hen w₂, if_pos rfl, show -β * -(1 : ℝ) = β by ring, Real.exp_log hM_pos]
  have hpg_wS : geomContextProb p_base β b u wStar = p_base wStar / geomPartition p_base β b u := by
    unfold geomContextProb
    rw [hen wStar, if_neg hne.symm, neg_zero, mul_zero, Real.exp_zero, mul_one]
  have hpg_dist : IsPosProbDist (geomContextProb p_base β b u) :=
    (unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u w₂ hp).1 β |>.2.1
  refine ⟨β, b, u, hβ_pos, hpg_dist, ?_⟩
  unfold linearMix
  have hdiff : ((1 - α) * p_base w₂ + α * geomContextProb p_base β b u w₂)
      - ((1 - α) * p_base wStar + α * geomContextProb p_base β b u wStar)
      = α * (geomContextProb p_base β b u w₂ - geomContextProb p_base β b u wStar) - (1 - α) * δ := by
    rw [← hgap]; ring
  have hgt : (1 - α) * δ < α * (geomContextProb p_base β b u w₂ - geomContextProb p_base β b u wStar) := by
    rw [hpg_w2, hpg_wS, ← sub_div, ← mul_div_assoc, lt_div_iff₀ hZ_pos, hZ_eq]
    have hmul_gt : RHS < M * (p_base w₂ * (α * (δ + 1) - δ)) :=
      (div_lt_iff₀ (mul_pos hpw2_pos hε)).mp hM_gt_rat
    dsimp only [RHS] at hmul_gt
    nlinarith
  linarith

private lemma goldilocks_bal_sufficient
    {a_h b_h a_q b_q s_dom s_sub c_dom c_sub κ_min κ_max f_hq f_dom f_sub : ℝ}
    (haq : 0 < a_q) (hbq : 0 < b_q) (hcs : 0 < c_sub)
    (hkmin_gt1 : 1 < κ_min)
    (hκbal_ge1 : 1 ≤ (c_dom / c_sub) ^ 2)
    (hbal_beats : c_dom ^ 2 * (a_h ^ 2 + (c_dom / c_sub) ^ 2 * b_h ^ 2) < (s_dom + (c_dom / c_sub) ^ 2 * s_sub) ^ 2)
    (hdom_eq : f_dom = c_dom / Real.sqrt (a_q ^ 2 + (c_dom / c_sub) ^ 2 * b_q ^ 2))
    (hsub_eq : f_sub = c_sub * Real.sqrt ((c_dom / c_sub) ^ 2) / Real.sqrt (a_q ^ 2 + (c_dom / c_sub) ^ 2 * b_q ^ 2))
    (hdom_iff : |f_dom| < f_hq ↔ c_dom ^ 2 * (a_h ^ 2 + (c_dom / c_sub) ^ 2 * b_h ^ 2) < (s_dom + (c_dom / c_sub) ^ 2 * s_sub) ^ 2)
    (hlow_iff : |f_dom| < f_hq ↔ κ_min < (c_dom / c_sub) ^ 2)
    (hhigh_iff : f_sub < f_hq ↔ (c_dom / c_sub) ^ 2 < κ_max) :
    |f_dom| = f_sub ∧ 1 < κ_min ∧ κ_min < (c_dom / c_sub) ^ 2 ∧ (c_dom / c_sub) ^ 2 < κ_max := by
  have hκbal_pos : 0 < (c_dom / c_sub) ^ 2 := by linarith
  have hq_pos : 0 < a_q ^ 2 + (c_dom / c_sub) ^ 2 * b_q ^ 2 :=
    add_pos (sq_pos_of_pos haq) (mul_pos hκbal_pos (sq_pos_of_pos hbq))
  have hmatch : |f_dom| = f_sub := by
    rw [hdom_eq, hsub_eq, abs_div, abs_of_pos (Real.sqrt_pos.mpr hq_pos),
      Real.sqrt_sq_eq_abs, abs_div, abs_of_pos hcs, mul_div_cancel₀ _ hcs.ne']
  have hdom_beats : |f_dom| < f_hq := hdom_iff.mpr hbal_beats
  have hkmin_lt : κ_min < (c_dom / c_sub) ^ 2 := hlow_iff.mp hdom_beats
  have hlt_kmax : (c_dom / c_sub) ^ 2 < κ_max := hhigh_iff.mp (by rw [← hmatch]; exact hdom_beats)
  exact ⟨hmatch, hkmin_gt1, hkmin_lt, hlt_kmax⟩

private lemma goldilocks_closed_and_limits {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (h q z_dom z_sub : Fin D → ℝ)
    (hhs : (1 - P_dom) *ᵥ h ≠ 0)
    (hqd : P_dom *ᵥ q ≠ 0) (hqs : (1 - P_dom) *ᵥ q ≠ 0)
    (hzd_dom : P_dom *ᵥ z_dom = z_dom) (hzd_unit : dotProduct z_dom z_dom = 1)
    (hzs_sub : (1 - P_dom) *ᵥ z_sub = z_sub) (hzs_unit : dotProduct z_sub z_sub = 1) :
    let a_h := euclidNorm (P_dom *ᵥ h)
    let b_h := euclidNorm ((1 - P_dom) *ᵥ h)
    let a_q := euclidNorm (P_dom *ᵥ q)
    let b_q := euclidNorm ((1 - P_dom) *ᵥ q)
    let s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
    let s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
    let c_dom := dotProduct z_dom q
    let c_sub := dotProduct z_sub q
    (∀ κ : ℝ, 0 < κ →
      mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom + κ * s_sub)
          / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
      mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom / κ)
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
          + s_sub
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) ∧
      |(s_dom / κ)
          / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))|
        ≤ (|s_dom| / (b_h * b_q)) * (1 / κ) ∧
      mahalCos (goldilocksBath κ P_dom) z_dom q = c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) ∧
      |mahalCos (goldilocksBath κ P_dom) z_dom q| ≤ (|c_dom| / b_q) * (1 / Real.sqrt κ) ∧
      mahalCos (goldilocksBath κ P_dom) z_sub q
        = c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
    (∀ κ₁ κ₂ : ℝ, 0 < κ₁ → κ₁ < κ₂ →
      (c_dom ≠ 0 →
        |mahalCos (goldilocksBath κ₂ P_dom) z_dom q|
          < |mahalCos (goldilocksBath κ₁ P_dom) z_dom q|) ∧
      (0 < c_sub →
        mahalCos (goldilocksBath κ₁ P_dom) z_sub q
          < mahalCos (goldilocksBath κ₂ P_dom) z_sub q)) ∧
    Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) h q) Filter.atTop
      (nhds (unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))) ∧
    Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_dom q) Filter.atTop
      (nhds 0) ∧
    Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_sub q) Filter.atTop
      (nhds (unitCos z_sub ((1 - P_dom) *ᵥ q))) ∧
    unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) = s_sub / (b_h * b_q) ∧
    unitCos z_sub ((1 - P_dom) *ᵥ q) = c_sub / b_q := by
  dsimp only
  set a_h := euclidNorm (P_dom *ᵥ h)
  set b_h := euclidNorm ((1 - P_dom) *ᵥ h)
  set a_q := euclidNorm (P_dom *ᵥ q)
  set b_q := euclidNorm ((1 - P_dom) *ᵥ q)
  set s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
  set s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
  set c_dom := dotProduct z_dom q
  set c_sub := dotProduct z_sub q
  have hbh : 0 < b_h := (euclidNorm_pos_iff_w16b _).mpr hhs
  have haq : 0 < a_q := (euclidNorm_pos_iff_w16b _).mpr hqd
  have hbq : 0 < b_q := (euclidNorm_pos_iff_w16b _).mpr hqs
  have hclosed : ∀ κ : ℝ, 0 < κ →
      mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom + κ * s_sub)
          / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
      mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom / κ)
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
          + s_sub
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) ∧
      |(s_dom / κ)
          / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))|
        ≤ (|s_dom| / (b_h * b_q)) * (1 / κ) ∧
      mahalCos (goldilocksBath κ P_dom) z_dom q = c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) ∧
      |mahalCos (goldilocksBath κ P_dom) z_dom q| ≤ (|c_dom| / b_q) * (1 / Real.sqrt κ) ∧
      mahalCos (goldilocksBath κ P_dom) z_sub q
        = c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) := by
    intro κ hκ
    obtain ⟨h1, h2, h3⟩ := goldilocks_closed_forms hP hκ h q z_dom z_sub hzd_dom hzd_unit hzs_sub hzs_unit
    have hsplit : mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom / κ)
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
          + s_sub
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) := by
      have hκ_ne : κ ≠ 0 := ne_of_gt hκ
      have hsh_fac : Real.sqrt (a_h ^ 2 + κ * b_h ^ 2)
          = Real.sqrt κ * Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) := by
        rw [← Real.sqrt_mul (le_of_lt hκ)]
        congr 1; field_simp
      have hsq_fac : Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)
          = Real.sqrt κ * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2) := by
        rw [← Real.sqrt_mul (le_of_lt hκ)]
        congr 1; field_simp
      have hden_fac : Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)
          = κ * (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) := by
        rw [hsh_fac, hsq_fac]
        calc Real.sqrt κ * Real.sqrt (a_h ^ 2 / κ + b_h ^ 2)
              * (Real.sqrt κ * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
            = (Real.sqrt κ * Real.sqrt κ)
              * (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) := by ring
          _ = κ * (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) := by
              rw [Real.mul_self_sqrt (le_of_lt hκ)]
      have hnum_fac : s_dom + κ * s_sub = κ * (s_dom / κ + s_sub) := by field_simp
      rw [h1, hnum_fac, hden_fac, mul_div_mul_left _ _ hκ_ne, add_div]
    have hdom_sig : |(s_dom / κ)
          / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))|
        ≤ (|s_dom| / (b_h * b_q)) * (1 / κ) := by
      have hbh_le : b_h ≤ Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) := by
        conv_lhs => rw [← Real.sqrt_sq (le_of_lt hbh)]
        exact Real.sqrt_le_sqrt (by linarith [div_nonneg (sq_nonneg a_h) (le_of_lt hκ)])
      have hbq_le : b_q ≤ Real.sqrt (a_q ^ 2 / κ + b_q ^ 2) := by
        conv_lhs => rw [← Real.sqrt_sq (le_of_lt hbq)]
        exact Real.sqrt_le_sqrt (by linarith [div_nonneg (sq_nonneg a_q) (le_of_lt hκ)])
      have hden_ge : b_h * b_q ≤ Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2) :=
        mul_le_mul hbh_le hbq_le (le_of_lt hbq) (Real.sqrt_nonneg _)
      have hden_pos : 0 < Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2) :=
        lt_of_lt_of_le (mul_pos hbh hbq) hden_ge
      rw [abs_div, abs_div, abs_of_pos hκ, abs_of_pos hden_pos]
      calc |s_dom| / κ / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
          ≤ |s_dom| / κ / (b_h * b_q) :=
            div_le_div_of_nonneg_left (div_nonneg (abs_nonneg s_dom) (le_of_lt hκ)) (mul_pos hbh hbq) hden_ge
        _ = (|s_dom| / (b_h * b_q)) * (1 / κ) := by ring
    have hhub_bd : |mahalCos (goldilocksBath κ P_dom) z_dom q| ≤ (|c_dom| / b_q) * (1 / Real.sqrt κ) := by
      have hdq_pos : 0 < a_q ^ 2 + κ * b_q ^ 2 := add_pos (sq_pos_of_pos haq) (mul_pos hκ (sq_pos_of_pos hbq))
      rw [h2, abs_div, abs_of_pos (Real.sqrt_pos.mpr hdq_pos)]
      have hden_ge : Real.sqrt κ * b_q ≤ Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) := by
        have h1' : Real.sqrt κ * b_q = Real.sqrt (κ * b_q ^ 2) := by
          rw [Real.sqrt_mul (le_of_lt hκ), Real.sqrt_sq (le_of_lt hbq)]
        rw [h1']
        exact Real.sqrt_le_sqrt (by linarith [sq_nonneg a_q])
      calc |c_dom| / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)
          ≤ |c_dom| / (Real.sqrt κ * b_q) :=
            div_le_div_of_nonneg_left (abs_nonneg c_dom) (mul_pos (Real.sqrt_pos.mpr hκ) hbq) hden_ge
        _ = (|c_dom| / b_q) * (1 / Real.sqrt κ) := by ring
    exact ⟨h1, hsplit, hdom_sig, h2, hhub_bd, h3⟩
  have hmono : ∀ κ₁ κ₂ : ℝ, 0 < κ₁ → κ₁ < κ₂ →
      (c_dom ≠ 0 →
        |mahalCos (goldilocksBath κ₂ P_dom) z_dom q|
          < |mahalCos (goldilocksBath κ₁ P_dom) z_dom q|) ∧
      (0 < c_sub →
        mahalCos (goldilocksBath κ₁ P_dom) z_sub q
          < mahalCos (goldilocksBath κ₂ P_dom) z_sub q) := by
    intro κ₁ κ₂ hκ₁ hlt
    have hκ₂ : 0 < κ₂ := lt_trans hκ₁ hlt
    have hq1_pos : 0 < a_q ^ 2 + κ₁ * b_q ^ 2 := add_pos (sq_pos_of_pos haq) (mul_pos hκ₁ (sq_pos_of_pos hbq))
    have hq2_pos : 0 < a_q ^ 2 + κ₂ * b_q ^ 2 := add_pos (sq_pos_of_pos haq) (mul_pos hκ₂ (sq_pos_of_pos hbq))
    obtain ⟨_, _, _, hz1, _, hs1⟩ := hclosed κ₁ hκ₁
    obtain ⟨_, _, _, hz2, _, hs2⟩ := hclosed κ₂ hκ₂
    refine ⟨fun hcd_ne => ?_, fun hcs_pos => ?_⟩
    · rw [hz1, hz2, abs_div, abs_div,
        abs_of_pos (Real.sqrt_pos.mpr hq2_pos),
        abs_of_pos (Real.sqrt_pos.mpr hq1_pos)]
      refine div_lt_div_of_pos_left (abs_pos.mpr hcd_ne) (Real.sqrt_pos.mpr hq1_pos) ?_
      exact Real.sqrt_lt_sqrt (le_of_lt hq1_pos) (by nlinarith [sq_pos_of_pos hbq])
    · rw [hs1, hs2]
      have hd1 : 0 < Real.sqrt (a_q ^ 2 + κ₁ * b_q ^ 2) := Real.sqrt_pos.mpr hq1_pos
      have hd2 : 0 < Real.sqrt (a_q ^ 2 + κ₂ * b_q ^ 2) := Real.sqrt_pos.mpr hq2_pos
      rw [div_lt_div_iff₀ hd1 hd2]
      have hrt_lt : Real.sqrt κ₁ * Real.sqrt (a_q ^ 2 + κ₂ * b_q ^ 2)
          < Real.sqrt κ₂ * Real.sqrt (a_q ^ 2 + κ₁ * b_q ^ 2) := by
        rw [← Real.sqrt_mul (le_of_lt hκ₁), ← Real.sqrt_mul (le_of_lt hκ₂)]
        exact Real.sqrt_lt_sqrt (le_of_lt (mul_pos hκ₁ hq2_pos)) (by nlinarith [sq_pos_of_pos haq])
      nlinarith
  obtain ⟨hlim_hq, hlim_dom, hlim_sub⟩ := tendsto_goldilocks_limits (a_h := a_h) (a_q := a_q)
    (s_dom := s_dom) (s_sub := s_sub) (c_dom := c_dom) (c_sub := c_sub) hbh hbq
  have hunit_hsub : unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) = s_sub / (b_h * b_q) := by
    rw [unitCos_eq_div_w16b]
  have hunit_zsub : unitCos z_sub ((1 - P_dom) *ᵥ q) = c_sub / b_q := by
    rw [unitCos_eq_div_w16b]
    have hnz : euclidNorm z_sub = 1 := by unfold euclidNorm; rw [hzs_unit, Real.sqrt_one]
    have hdot : dotProduct z_sub ((1 - P_dom) *ᵥ q) = c_sub := by
      have hPc := isOrthProj_compl_w16b hP
      calc dotProduct z_sub ((1 - P_dom) *ᵥ q)
          = dotProduct z_sub ((1 - P_dom)ᵀ *ᵥ q) := by rw [hPc.1]
        _ = dotProduct ((1 - P_dom) *ᵥ z_sub) q := dotProduct_mulVec_transpose_left_w16b (1 - P_dom) z_sub q
        _ = c_sub := by rw [hzs_sub]
    rw [hnz, one_mul, hdot]
  have hlim_hq' : Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) h q)
      Filter.atTop (nhds (unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))) := by
    rw [hunit_hsub]
    refine hlim_hq.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with κ hκ
    exact (hclosed κ hκ).1.symm
  have hlim_dom' : Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_dom q)
      Filter.atTop (nhds 0) := by
    refine hlim_dom.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with κ hκ
    exact (hclosed κ hκ).2.2.2.1.symm
  have hlim_sub' : Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_sub q)
      Filter.atTop (nhds (unitCos z_sub ((1 - P_dom) *ᵥ q))) := by
    rw [hunit_zsub]
    refine hlim_sub.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with κ hκ
    exact (hclosed κ hκ).2.2.2.2.2.symm
  exact ⟨hclosed, hmono, hlim_hq', hlim_dom', hlim_sub', hunit_hsub, hunit_zsub⟩

private lemma goldilocks_core_analysis {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (h q z_dom z_sub : Fin D → ℝ)
    (hhd : P_dom *ᵥ h ≠ 0) (hhs : (1 - P_dom) *ᵥ h ≠ 0)
    (hqd : P_dom *ᵥ q ≠ 0) (hqs : (1 - P_dom) *ᵥ q ≠ 0)
    (hzd_dom : P_dom *ᵥ z_dom = z_dom) (hzd_unit : dotProduct z_dom z_dom = 1)
    (hzs_sub : (1 - P_dom) *ᵥ z_sub = z_sub) (hzs_unit : dotProduct z_sub z_sub = 1) :
    let a_h := euclidNorm (P_dom *ᵥ h)
    let b_h := euclidNorm ((1 - P_dom) *ᵥ h)
    let a_q := euclidNorm (P_dom *ᵥ q)
    let b_q := euclidNorm ((1 - P_dom) *ᵥ q)
    let s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
    let s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
    let c_dom := dotProduct z_dom q
    let c_sub := dotProduct z_sub q
    let κ_min := goldilocksKappaMin a_h b_h s_dom s_sub c_dom
    let κ_max := goldilocksKappaMax a_h b_h s_dom s_sub c_sub
    (∀ κ : ℝ, 0 < κ →
      mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom + κ * s_sub)
          / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
      mahalCos (goldilocksBath κ P_dom) h q
        = (s_dom / κ)
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
          + s_sub
            / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) ∧
      |(s_dom / κ)
          / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))|
        ≤ (|s_dom| / (b_h * b_q)) * (1 / κ) ∧
      mahalCos (goldilocksBath κ P_dom) z_dom q = c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) ∧
      |mahalCos (goldilocksBath κ P_dom) z_dom q| ≤ (|c_dom| / b_q) * (1 / Real.sqrt κ) ∧
      mahalCos (goldilocksBath κ P_dom) z_sub q
        = c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
    (∀ κ₁ κ₂ : ℝ, 0 < κ₁ → κ₁ < κ₂ →
      (c_dom ≠ 0 →
        |mahalCos (goldilocksBath κ₂ P_dom) z_dom q|
          < |mahalCos (goldilocksBath κ₁ P_dom) z_dom q|) ∧
      (0 < c_sub →
        mahalCos (goldilocksBath κ₁ P_dom) z_sub q
          < mahalCos (goldilocksBath κ₂ P_dom) z_sub q)) ∧
    Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) h q) Filter.atTop
      (nhds (unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))) ∧
    Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_dom q) Filter.atTop
      (nhds 0) ∧
    Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_sub q) Filter.atTop
      (nhds (unitCos z_sub ((1 - P_dom) *ᵥ q))) ∧
    (0 ≤ s_dom → 0 < s_sub → unitCos h q ≤ |unitCos z_dom q| →
      1 ≤ κ_min ∧
      (unitCos h q < |unitCos z_dom q| → 1 < κ_min) ∧
      (∀ κ : ℝ, 1 ≤ κ →
        (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
          κ_min < κ)) ∧
      (s_dom ≤ |c_dom| * a_h →
        ∀ κ : ℝ, 0 < κ →
          (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
            κ_min < κ))) ∧
    (0 < s_dom → 0 ≤ s_sub → 0 < c_sub →
      unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
      0 < κ_max ∧
      (∀ κ : ℝ, 0 < κ →
        (mahalCos (goldilocksBath κ P_dom) z_sub q < mahalCos (goldilocksBath κ P_dom) h q ↔
          κ < κ_max) ∧
        (mahalCos (goldilocksBath κ P_dom) h q < mahalCos (goldilocksBath κ P_dom) z_sub q ↔
          κ_max < κ))) ∧
    (0 < s_dom → 0 < s_sub → 0 < c_sub →
      unitCos h q < |unitCos z_dom q| →
      unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
      1 < κ_min ∧
      ∀ κ : ℝ, κ_min < κ → κ < κ_max →
        |mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ∧
        mahalCos (goldilocksBath κ P_dom) z_sub q < mahalCos (goldilocksBath κ P_dom) h q) ∧
    (0 < s_dom → 0 < s_sub → 0 < c_sub →
      unitCos h q < |unitCos z_dom q| →
      unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
      let κ_bal := (c_dom / c_sub) ^ 2
      1 ≤ κ_bal →
      c_dom ^ 2 * (a_h ^ 2 + κ_bal * b_h ^ 2) < (s_dom + κ_bal * s_sub) ^ 2 →
      |mahalCos (goldilocksBath κ_bal P_dom) z_dom q|
        = mahalCos (goldilocksBath κ_bal P_dom) z_sub q ∧
      1 < κ_min ∧ κ_min < κ_bal ∧ κ_bal < κ_max) := by
  dsimp only
  obtain ⟨hclosed, hmono, hlim_hq', hlim_dom', hlim_sub', hunit_hsub, hunit_zsub⟩ :=
    goldilocks_closed_and_limits hP h q z_dom z_sub hhs hqd hqs hzd_dom hzd_unit hzs_sub hzs_unit
  set a_h := euclidNorm (P_dom *ᵥ h)
  set b_h := euclidNorm ((1 - P_dom) *ᵥ h)
  set a_q := euclidNorm (P_dom *ᵥ q)
  set b_q := euclidNorm ((1 - P_dom) *ᵥ q)
  set s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
  set s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
  set c_dom := dotProduct z_dom q
  set c_sub := dotProduct z_sub q
  set κ_min := goldilocksKappaMin a_h b_h s_dom s_sub c_dom
  set κ_max := goldilocksKappaMax a_h b_h s_dom s_sub c_sub
  have hah : 0 < a_h := (euclidNorm_pos_iff_w16b _).mpr hhd
  have hbh : 0 < b_h := (euclidNorm_pos_iff_w16b _).mpr hhs
  have haq : 0 < a_q := (euclidNorm_pos_iff_w16b _).mpr hqd
  have hbq : 0 < b_q := (euclidNorm_pos_iff_w16b _).mpr hqs
  have hunit_hq_eq : unitCos h q = (s_dom + s_sub) / (Real.sqrt (a_h ^ 2 + b_h ^ 2) * Real.sqrt (a_q ^ 2 + b_q ^ 2)) := by
    rw [← mahalCos_one_eq_unitCos, ← goldilocksBath_one_eq_one P_dom, (hclosed 1 one_pos).1]
    simp
  have hunit_zd_eq : unitCos z_dom q = c_dom / Real.sqrt (a_q ^ 2 + b_q ^ 2) := by
    rw [← mahalCos_one_eq_unitCos, ← goldilocksBath_one_eq_one P_dom, (hclosed 1 one_pos).2.2.2.1]
    simp
  have hdom_iff_quad : ∀ κ : ℝ, 0 < κ → 0 ≤ s_dom → 0 < s_sub →
      (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
        c_dom ^ 2 * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2) := by
    intro κ hκ hsd hss
    obtain ⟨h1, _, _, h2, _, _⟩ := hclosed κ hκ
    have hq_pos : 0 < a_q ^ 2 + κ * b_q ^ 2 := add_pos (sq_pos_of_pos haq) (mul_pos hκ (sq_pos_of_pos hbq))
    have hh_pos : 0 < a_h ^ 2 + κ * b_h ^ 2 := add_pos (sq_pos_of_pos hah) (mul_pos hκ (sq_pos_of_pos hbh))
    have hdq : 0 < Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) := Real.sqrt_pos.mpr hq_pos
    have hdh : 0 < Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) := Real.sqrt_pos.mpr hh_pos
    rw [h1, h2, abs_div, abs_of_pos hdq, div_mul_eq_div_div, div_lt_div_iff_of_pos_right hdq,
      lt_div_iff₀ hdh]
    have hlhs_nn : 0 ≤ |c_dom| * Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) :=
      mul_nonneg (abs_nonneg c_dom) (Real.sqrt_nonneg _)
    have hrhs_nn : 0 ≤ s_dom + κ * s_sub := add_nonneg hsd (le_of_lt (mul_pos hκ hss))
    rw [← sq_lt_sq₀ hlhs_nn hrhs_nn, mul_pow, sq_abs, Real.sq_sqrt (le_of_lt hh_pos)]
  have hsub_iff_quad : ∀ κ : ℝ, 0 < κ → 0 < s_dom → 0 ≤ s_sub → 0 < c_sub →
      ((mahalCos (goldilocksBath κ P_dom) z_sub q < mahalCos (goldilocksBath κ P_dom) h q ↔
          c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) < (s_dom + κ * s_sub) ^ 2) ∧
       (mahalCos (goldilocksBath κ P_dom) h q < mahalCos (goldilocksBath κ P_dom) z_sub q ↔
          (s_dom + κ * s_sub) ^ 2 < c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2))) := by
    intro κ hκ hsd hss hcs
    obtain ⟨h1, _, _, _, _, h3⟩ := hclosed κ hκ
    have hq_pos : 0 < a_q ^ 2 + κ * b_q ^ 2 := add_pos (sq_pos_of_pos haq) (mul_pos hκ (sq_pos_of_pos hbq))
    have hh_pos : 0 < a_h ^ 2 + κ * b_h ^ 2 := add_pos (sq_pos_of_pos hah) (mul_pos hκ (sq_pos_of_pos hbh))
    have hdq : 0 < Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) := Real.sqrt_pos.mpr hq_pos
    have hdh : 0 < Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) := Real.sqrt_pos.mpr hh_pos
    have hlhs_nn : 0 ≤ c_sub * Real.sqrt κ * Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) :=
      mul_nonneg (mul_nonneg (le_of_lt hcs) (Real.sqrt_nonneg _)) (Real.sqrt_nonneg _)
    have hrhs_nn : 0 ≤ s_dom + κ * s_sub := add_nonneg (le_of_lt hsd) (mul_nonneg (le_of_lt hκ) hss)
    have hsq_lhs : (c_sub * Real.sqrt κ * Real.sqrt (a_h ^ 2 + κ * b_h ^ 2)) ^ 2
        = c_sub ^ 2 * κ * (a_h ^ 2 + κ * b_h ^ 2) := by
      rw [mul_pow, mul_pow, Real.sq_sqrt (le_of_lt hκ), Real.sq_sqrt (le_of_lt hh_pos)]
    refine ⟨?_, ?_⟩
    · rw [h1, h3, div_mul_eq_div_div, div_lt_div_iff_of_pos_right hdq, lt_div_iff₀ hdh,
        ← sq_lt_sq₀ hlhs_nn hrhs_nn, hsq_lhs]
    · rw [h1, h3, div_mul_eq_div_div, div_lt_div_iff_of_pos_right hdq, div_lt_iff₀ hdh,
        ← sq_lt_sq₀ hrhs_nn hlhs_nn, hsq_lhs]
  have hlow_branch : 0 ≤ s_dom → 0 < s_sub → unitCos h q ≤ |unitCos z_dom q| →
      1 ≤ κ_min ∧
      (unitCos h q < |unitCos z_dom q| → 1 < κ_min) ∧
      (∀ κ : ℝ, 1 ≤ κ →
        (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
          κ_min < κ)) ∧
      (s_dom ≤ |c_dom| * a_h →
        ∀ κ : ℝ, 0 < κ →
          (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
            κ_min < κ)) := by
    intro hsd hss hfail
    have hq1_pos : 0 < a_q ^ 2 + b_q ^ 2 := add_pos (sq_pos_of_pos haq) (sq_pos_of_pos hbq)
    have hh1_pos : 0 < a_h ^ 2 + b_h ^ 2 := add_pos (sq_pos_of_pos hah) (sq_pos_of_pos hbh)
    have hdq1 : 0 < Real.sqrt (a_q ^ 2 + b_q ^ 2) := Real.sqrt_pos.mpr hq1_pos
    have hdh1 : 0 < Real.sqrt (a_h ^ 2 + b_h ^ 2) := Real.sqrt_pos.mpr hh1_pos
    have hQ1 : (s_dom + s_sub) ^ 2 ≤ c_dom ^ 2 * (a_h ^ 2 + b_h ^ 2) := by
      rw [hunit_hq_eq, hunit_zd_eq, abs_div, abs_of_pos hdq1, div_mul_eq_div_div,
        div_le_div_iff_of_pos_right hdq1, div_le_iff₀ hdh1] at hfail
      have hsq := pow_le_pow_left₀ (add_nonneg hsd (le_of_lt hss)) hfail 2
      rw [mul_pow, sq_abs, Real.sq_sqrt (le_of_lt hh1_pos)] at hsq
      exact hsq
    obtain ⟨h1le, h1lt, hge1, hpos⟩ := quad_dom_threshold hss hQ1
    refine ⟨h1le, fun hstrict => h1lt ?_, fun κ hκ1 => ?_, fun hcd_ge κ hκ => ?_⟩
    · rw [hunit_hq_eq, hunit_zd_eq, abs_div, abs_of_pos hdq1, div_mul_eq_div_div,
        div_lt_div_iff_of_pos_right hdq1, div_lt_iff₀ hdh1] at hstrict
      have hsq := (sq_lt_sq₀ (add_nonneg hsd (le_of_lt hss))
        (mul_nonneg (abs_nonneg c_dom) (Real.sqrt_nonneg _))).mpr hstrict
      rw [mul_pow, sq_abs, Real.sq_sqrt (le_of_lt hh1_pos)] at hsq
      exact hsq
    · exact (hdom_iff_quad κ (by linarith) hsd hss).trans (hge1 κ hκ1)
    · have hC : s_dom ^ 2 ≤ c_dom ^ 2 * a_h ^ 2 := by
        have hsq := pow_le_pow_left₀ hsd hcd_ge 2
        rw [mul_pow, sq_abs] at hsq
        exact hsq
      exact (hdom_iff_quad κ hκ hsd hss).trans (hpos hC κ hκ)
  have hhigh_branch : 0 < s_dom → 0 ≤ s_sub → 0 < c_sub →
      unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
      0 < κ_max ∧
      (∀ κ : ℝ, 0 < κ →
        (mahalCos (goldilocksBath κ P_dom) z_sub q < mahalCos (goldilocksBath κ P_dom) h q ↔
          κ < κ_max) ∧
        (mahalCos (goldilocksBath κ P_dom) h q < mahalCos (goldilocksBath κ P_dom) z_sub q ↔
          κ_max < κ)) := by
    intro hsd hss hcs hfail_inf
    rw [hunit_hsub, hunit_zsub, div_mul_eq_div_div, div_lt_div_iff_of_pos_right hbq,
      div_lt_iff₀ hbh] at hfail_inf
    have hA_pos : 0 < c_sub ^ 2 * b_h ^ 2 - s_sub ^ 2 := by
      have hsq := (sq_lt_sq₀ hss (mul_nonneg (le_of_lt hcs) (le_of_lt hbh))).mpr hfail_inf
      rw [mul_pow] at hsq
      linarith
    obtain ⟨hpos_max, hlt_iff, hgt_iff⟩ := quad_sub_threshold hsd hA_pos
    refine ⟨hpos_max, fun κ hκ => ?_⟩
    obtain ⟨hi1, hi2⟩ := hsub_iff_quad κ hκ hsd hss hcs
    exact ⟨hi1.trans (hlt_iff κ hκ), hi2.trans (hgt_iff κ hκ)⟩
  refine ⟨hclosed, hmono, hlim_hq', hlim_dom', hlim_sub', hlow_branch, hhigh_branch, ?_, ?_⟩
  · intro hsd hss hcs hfail1 hfail_inf
    obtain ⟨_, h1lt, hge1, _⟩ := hlow_branch (le_of_lt hsd) hss (le_of_lt hfail1)
    obtain ⟨_, hsub_all⟩ := hhigh_branch hsd (le_of_lt hss) hcs hfail_inf
    have hkmin_gt1 : 1 < κ_min := h1lt hfail1
    refine ⟨hkmin_gt1, fun κ hκ_lo hκ_hi => ?_⟩
    have hκ_ge1 : 1 ≤ κ := by linarith
    have hκ_pos : 0 < κ := by linarith
    exact ⟨(hge1 κ hκ_ge1).mpr hκ_lo, (hsub_all κ hκ_pos).1.mpr hκ_hi⟩
  · intro hsd hss hcs hfail1 hfail_inf hκbal_ge1 hbal_beats
    have hκbal_pos : 0 < (c_dom / c_sub) ^ 2 := by linarith
    obtain ⟨_, h1lt, hge1, _⟩ := hlow_branch (le_of_lt hsd) hss (le_of_lt hfail1)
    obtain ⟨_, hsub_all⟩ := hhigh_branch hsd (le_of_lt hss) hcs hfail_inf
    obtain ⟨_, _, _, hz_dom, _, hz_sub⟩ := hclosed ((c_dom / c_sub) ^ 2) hκbal_pos
    exact goldilocks_bal_sufficient haq hbq hcs (h1lt hfail1) hκbal_ge1 hbal_beats
      hz_dom hz_sub (hdom_iff_quad _ hκbal_pos (le_of_lt hsd) hss)
      (hge1 _ hκbal_ge1) (hsub_all _ hκbal_pos).1

private lemma goldilocks_constructive_witness {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (u_dom e₁ e₂ : Fin D → ℝ)
    (hud_dom : P_dom *ᵥ u_dom = u_dom) (hud_unit : dotProduct u_dom u_dom = 1)
    (he1_sub : (1 - P_dom) *ᵥ e₁ = e₁) (he1_unit : dotProduct e₁ e₁ = 1)
    (he2_sub : (1 - P_dom) *ᵥ e₂ = e₂) (he2_unit : dotProduct e₂ e₂ = 1)
    (he12 : dotProduct e₁ e₂ = 0) :
    let h := (3 : ℝ) • u_dom + (4 : ℝ) • e₁
    let q := (64 : ℝ) • u_dom + (16 : ℝ) • e₁ + (17 : ℝ) • e₂
    let κ_min := goldilocksKappaMin (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct u_dom q)
    let κ_max := goldilocksKappaMax (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct e₂ q)
    unitCos h q < unitCos u_dom q ∧
    unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos e₂ ((1 - P_dom) *ᵥ q) ∧
    κ_min = 10 ∧
    16 < κ_max ∧
    κ_max < 100 ∧
    (∀ κ : ℝ, κ_min < κ → κ < κ_max →
      |mahalCos (goldilocksBath κ P_dom) u_dom q| < mahalCos (goldilocksBath κ P_dom) h q ∧
      mahalCos (goldilocksBath κ P_dom) e₂ q < mahalCos (goldilocksBath κ P_dom) h q) ∧
    mahalCos (goldilocksBath 100 P_dom) h q < mahalCos (goldilocksBath 100 P_dom) e₂ q := by
  dsimp only
  set h : Fin D → ℝ := (3 : ℝ) • u_dom + (4 : ℝ) • e₁
  set q : Fin D → ℝ := (64 : ℝ) • u_dom + (16 : ℝ) • e₁ + (17 : ℝ) • e₂
  have hud_sub : (1 - P_dom) *ᵥ u_dom = 0 := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, hud_dom, sub_self]
  have he1_dom : P_dom *ᵥ e₁ = 0 := by
    have h1 := he1_sub; rw [Matrix.sub_mulVec, Matrix.one_mulVec] at h1
    funext r; have hr := congrFun h1 r; simp only [Pi.sub_apply] at hr; simp only [Pi.zero_apply]; linarith
  have he2_dom : P_dom *ᵥ e₂ = 0 := by
    have h1 := he2_sub; rw [Matrix.sub_mulVec, Matrix.one_mulVec] at h1
    funext r; have hr := congrFun h1 r; simp only [Pi.sub_apply] at hr; simp only [Pi.zero_apply]; linarith
  have hPh : P_dom *ᵥ h = (3 : ℝ) • u_dom := by
    dsimp only [h]; rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul, hud_dom, he1_dom, smul_zero, add_zero]
  have hSh : (1 - P_dom) *ᵥ h = (4 : ℝ) • e₁ := by
    dsimp only [h]; rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul, hud_sub, he1_sub, smul_zero, zero_add]
  have hPq : P_dom *ᵥ q = (64 : ℝ) • u_dom := by
    dsimp only [q]
    rw [Matrix.mulVec_add, Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul,
      Matrix.mulVec_smul, hud_dom, he1_dom, he2_dom, smul_zero, smul_zero, add_zero, add_zero]
  have hSq : (1 - P_dom) *ᵥ q = (16 : ℝ) • e₁ + (17 : ℝ) • e₂ := by
    dsimp only [q]
    rw [Matrix.mulVec_add, Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul,
      Matrix.mulVec_smul, hud_sub, he1_sub, he2_sub, smul_zero, zero_add]
  have hud_e1 : dotProduct u_dom e₁ = 0 := by
    rw [← hud_dom, ← he1_sub]; exact isOrthProj_dot_orth_w16b hP u_dom e₁
  have hud_e2 : dotProduct u_dom e₂ = 0 := by
    rw [← hud_dom, ← he2_sub]; exact isOrthProj_dot_orth_w16b hP u_dom e₂
  have he21 : dotProduct e₂ e₁ = 0 := by rw [dotProduct_comm, he12]
  have hah_eq : euclidNorm (P_dom *ᵥ h) = 3 := by
    rw [hPh, euclidNorm_smul, abs_of_pos (by norm_num : (0 : ℝ) < 3)]
    unfold euclidNorm; rw [hud_unit, Real.sqrt_one, mul_one]
  have hbh_eq : euclidNorm ((1 - P_dom) *ᵥ h) = 4 := by
    rw [hSh, euclidNorm_smul, abs_of_pos (by norm_num : (0 : ℝ) < 4)]
    unfold euclidNorm; rw [he1_unit, Real.sqrt_one, mul_one]
  have haq_eq : euclidNorm (P_dom *ᵥ q) = 64 := by
    rw [hPq, euclidNorm_smul, abs_of_pos (by norm_num : (0 : ℝ) < 64)]
    unfold euclidNorm; rw [hud_unit, Real.sqrt_one, mul_one]
  have hbq_sq : dotProduct ((1 - P_dom) *ᵥ q) ((1 - P_dom) *ᵥ q) = 545 := by
    rw [hSq, dotProduct_add, add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
      smul_dotProduct, smul_dotProduct, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, he1_unit, he2_unit, he12, he21]
    norm_num
  have hbq_eq : euclidNorm ((1 - P_dom) *ᵥ q) = Real.sqrt 545 := by
    unfold euclidNorm; rw [hbq_sq]
  have hsdom_eq : dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q) = 192 := by
    rw [hPh, hPq, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, hud_unit]; norm_num
  have hssub_eq : dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) = 64 := by
    rw [hSh, hSq, dotProduct_add]
    simp only [smul_dotProduct, dotProduct_smul, smul_eq_mul, he1_unit, he12]
    norm_num
  have hcdom_eq : dotProduct u_dom q = 64 := by
    dsimp only [q]
    rw [dotProduct_add, dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, hud_unit, hud_e1, hud_e2]; norm_num
  have hcsub_eq : dotProduct e₂ q = 17 := by
    dsimp only [q]
    rw [dotProduct_add, dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, dotProduct_comm e₂ u_dom, hud_e2, he21, he2_unit]; norm_num
  have hhd_ne : P_dom *ᵥ h ≠ 0 := (euclidNorm_pos_iff_w16b _).mp (by rw [hah_eq]; norm_num)
  have hhs_ne : (1 - P_dom) *ᵥ h ≠ 0 := (euclidNorm_pos_iff_w16b _).mp (by rw [hbh_eq]; norm_num)
  have hqd_ne : P_dom *ᵥ q ≠ 0 := (euclidNorm_pos_iff_w16b _).mp (by rw [haq_eq]; norm_num)
  have hqs_ne : (1 - P_dom) *ᵥ q ≠ 0 :=
    (euclidNorm_pos_iff_w16b _).mp (by rw [hbq_eq]; positivity)
  obtain ⟨hclosed, _, _, _, _, _, hhigh, hband_fn, _⟩ :=
    goldilocks_core_analysis hP h q u_dom e₂ hhd_ne hhs_ne hqd_ne hqs_ne hud_dom hud_unit he2_sub he2_unit
  have hfail_unw : unitCos h q < unitCos u_dom q := by
    rw [← mahalCos_one_eq_unitCos, ← mahalCos_one_eq_unitCos,
      ← goldilocksBath_one_eq_one P_dom, (hclosed 1 one_pos).1, (hclosed 1 one_pos).2.2.2.1,
      hah_eq, hbh_eq, haq_eq, hbq_eq, hsdom_eq, hssub_eq, hcdom_eq]
    have hdq : 0 < Real.sqrt (64 ^ 2 + 1 * Real.sqrt 545 ^ 2) := Real.sqrt_pos.mpr (by positivity)
    rw [div_mul_eq_div_div, div_lt_div_iff_of_pos_right hdq]
    have h5 : Real.sqrt (3 ^ 2 + 1 * 4 ^ 2) = 5 := by
      rw [show (3 : ℝ) ^ 2 + 1 * 4 ^ 2 = 5 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    rw [h5]; norm_num
  have hfail_inf : unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos e₂ ((1 - P_dom) *ᵥ q) := by
    rw [unitCos_eq_div_w16b, unitCos_eq_div_w16b, hssub_eq, hbh_eq, hbq_eq]
    have hne2 : euclidNorm e₂ = 1 := by unfold euclidNorm; rw [he2_unit, Real.sqrt_one]
    have he2_sq : dotProduct e₂ ((1 - P_dom) *ᵥ q) = 17 := by
      rw [hSq, dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
        he21, he2_unit]; norm_num
    rw [hne2, one_mul, he2_sq]
    have h545 : 0 < Real.sqrt 545 := Real.sqrt_pos.mpr (by norm_num)
    rw [div_mul_eq_div_div, div_lt_div_iff_of_pos_right h545]
    norm_num
  have hkmin_eq : goldilocksKappaMin (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct u_dom q) = 10 := by
    rw [hah_eq, hbh_eq, hsdom_eq, hssub_eq, hcdom_eq]
    unfold goldilocksKappaMin
    have hsq : Real.sqrt
        ((2 * 192 * 64 - 64 ^ 2 * 4 ^ 2) ^ 2 - 4 * 64 ^ 2 * (192 ^ 2 - 64 ^ 2 * 3 ^ 2))
        = 40960 := by
      rw [show (2 * (192 : ℝ) * 64 - 64 ^ 2 * 4 ^ 2) ^ 2 - 4 * 64 ^ 2 * (192 ^ 2 - 64 ^ 2 * 3 ^ 2)
          = 40960 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    dsimp only
    rw [hsq]
    norm_num
  obtain ⟨_, hsub_iff⟩ := hhigh (by rw [hsdom_eq]; norm_num) (by rw [hssub_eq]; norm_num)
    (by rw [hcsub_eq]; norm_num) hfail_inf
  have h16_lt : 16 < goldilocksKappaMax (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct e₂ q) := by
    rw [← (hsub_iff 16 (by norm_num)).1, (hclosed 16 (by norm_num)).1,
      (hclosed 16 (by norm_num)).2.2.2.2.2, hah_eq, hbh_eq, hsdom_eq, hssub_eq, hcsub_eq]
    have hdq : 0 < Real.sqrt (euclidNorm (P_dom *ᵥ q) ^ 2 + 16 * euclidNorm ((1 - P_dom) *ᵥ q) ^ 2) :=
      Real.sqrt_pos.mpr (by rw [haq_eq, hbq_eq]; positivity)
    rw [div_mul_eq_div_div, div_lt_div_iff_of_pos_right hdq,
      lt_div_iff₀ (Real.sqrt_pos.mpr (by norm_num : (0 : ℝ) < 3 ^ 2 + 16 * 4 ^ 2))]
    rw [← sq_lt_sq₀ (by positivity) (by norm_num)]
    rw [mul_pow, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt (by norm_num)]
    norm_num
  have h100_fail : mahalCos (goldilocksBath 100 P_dom) h q
      < mahalCos (goldilocksBath 100 P_dom) e₂ q := by
    rw [(hclosed 100 (by norm_num)).1, (hclosed 100 (by norm_num)).2.2.2.2.2,
      hah_eq, hbh_eq, hsdom_eq, hssub_eq, hcsub_eq]
    have hdq : 0 < Real.sqrt (euclidNorm (P_dom *ᵥ q) ^ 2 + 100 * euclidNorm ((1 - P_dom) *ᵥ q) ^ 2) :=
      Real.sqrt_pos.mpr (by rw [haq_eq, hbq_eq]; positivity)
    rw [div_mul_eq_div_div, div_lt_div_iff_of_pos_right hdq,
      div_lt_iff₀ (Real.sqrt_pos.mpr (by norm_num : (0 : ℝ) < 3 ^ 2 + 100 * 4 ^ 2))]
    rw [← sq_lt_sq₀ (by norm_num) (by positivity)]
    rw [mul_pow, mul_pow, Real.sq_sqrt (by norm_num), Real.sq_sqrt (by norm_num)]
    norm_num
  have hmax_lt100 : goldilocksKappaMax (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct e₂ q) < 100 :=
    (hsub_iff 100 (by norm_num)).2.mp h100_fail
  have hband_ok := (hband_fn (by rw [hsdom_eq]; norm_num) (by rw [hssub_eq]; norm_num)
    (by rw [hcsub_eq]; norm_num)
    (lt_of_lt_of_le hfail_unw (le_abs_self _)) hfail_inf).2
  exact ⟨hfail_unw, hfail_inf, hkmin_eq, h16_lt, hmax_lt100, hband_ok, h100_fail⟩

/-- **THEOREM 2 (TWO-SUBSPACE MAHALANOBIS GOLDILOCKS SPECTRAL BAND & LINEAR MIXTURE TOP-1
PRESERVATION VS. ADDITIVE GIBBS TILTING INVERSION).**
Rooted onto `MotherPrimitive.motherEnergy` (`mahalBondEnergy` in Part (a), `geomContextEnergy` /
`geomContextProb` in Part (b)), directly welding Wave 14-A `MetricCompatibilityAndShrinkage` and
Wave 15 `CacheBurstinessPortalAndLoopClosure`:
1. **(a) Two-Subspace Moderate-`κ` Goldilocks Spectral Band (`d430 TG1` `m8`):**
   - Exact scale invariance of `mahalCos` on `twoSubspaceBath lam_dom lam_sub P_dom` to
     `goldilocksBath (lam_dom / lam_sub) P_dom`, reduction to `unitCos` at `κ = 1`, and
     `MotherPrimitive` `mahalBondEnergy` expression for all `κ > 0`;
   - Exact closed-form two-subspace `mahalCos` for `(h, q)` (including the explicit dominant/sub-dominant
     summand split), dominant hub `z_dom` (`O(1 / √κ)` decay to `0`), and sub-dominant distractor `z_sub`
     (monotone rise to `unitCos z_sub q_sub`), plus `O(1 / κ)` dominant-signal summand decay and hard
     PC-deletion limit `unitCos h_sub q_sub` as `κ → ∞`;
   - Exact closed-form thresholds `κ_min = goldilocksKappaMin ...` and `κ_max = goldilocksKappaMax ...`
     with sharp iff characterizations on both boundaries: conditionally on `κ_min < κ_max` (which is NOT
     guaranteed by extreme-point failure alone; see SCOPE), every `κ ∈ (κ_min, κ_max)` beats BOTH
     unwhitened (`κ = 1`) and hard PC deletion (`κ = ∞`) simultaneously, with an explicit sufficient
     non-emptiness criterion at the distractor-crossover scale `κ_bal = (c_dom / c_sub)²` proving
     `1 < κ_min < κ_bal < κ_max`, AND constructive universal non-emptiness witnessed in `(a3)` for EVERY
     orthogonal projector `P_dom` admitting 1 unit dominant vector `u_dom` and 2 orthonormal sub-dominant
     vectors `e₁, e₂`;
2. **(b) Linear Probability Mixture Uniform Top-1 Preservation vs. Additive Gibbs Tilting Non-Uniform
   Inversion (`d430 TG6` `M10`/`D7`, welded to Wave 15 `unigram_cache_vs_geometric_context_separation`):**
   - Convex linear mixture `linearMix p_base p_geom α` strictly preserves confident global Top-1 `wStar`
     (gap `δ > 0`) **uniformly over EVERY `IsProbDist p_geom`** whenever `0 ≤ α < δ / (δ + 1)` — sharp
     for both point-mass `δ_{w₂}` (exact tie at `α = δ / (δ + 1)`, strict flip for `α > δ / (δ + 1)`)
     AND (under `IsPosProbDist p_base`) strictly positive Wave 15 `MotherPrimitive` Gibbs pullbacks
     `geomContextProb p_base β b u` for every `α ∈ (δ / (δ + 1), 1]`;
   - Consuming Wave 15 `unigram_cache_vs_geometric_context_separation`, on any zero-count novel token `w`
     (`q_cache w = 0`, `p_base w < p_geom w`), `linearMix` strictly beats `p_base` (for `0 < α < 1`) and
     beats `cacheMix` in log-likelihood by exact margin
     `(log p_mix(w) - log p_base(w)) + |log (1 - lam)| > |log (1 - lam)|`, simultaneously with global
     Top-1 preservation on `0 < α < δ / (δ + 1)`;
   - Additive Gibbs log-tilting `geomContextProb p_base β b u` (`IsPosProbDist p_base`) inverts the
     **pairwise** probability order between `wStar` and any better-aligned rival `w'`
     (`⟨b, u wStar⟩ < ⟨b, u w'⟩`) **if and only if** `gibbsFlipBeta p_base b u wStar w' < β`
     (exact pairwise tie at `=`, pairwise order `p_tilt w' < p_tilt wStar` preserved iff `β < β_flip`);
   - **Uniform-vs-non-uniform Top-1 asymmetry:** unlike `linearMix`'s uniform `δ / (δ + 1)` global Top-1
     guarantee over ALL `p_geom`, for additive Gibbs log-tilting **NO `β > 0` preserves global Top-1
     uniformly** over unconstrained alignments `(b, u)`: for every `IsPosProbDist p_base`, every rival
     `w' ≠ wStar`, and every `β > 0`, there exist 1D `(b, u)` with `p_tilt wStar < p_tilt w'` (breaking
     global Top-1), whereas wrapping that exact `p_tilt` in `linearMix` at any `0 ≤ α < δ / (δ + 1)`
     uniformly preserves `wStar` as strict global Top-1. -/
theorem mahalanobis_goldilocks_kappa_and_mixture_top1_preservation :
    -- (a) Two-subspace moderate-κ Goldilocks spectral band
    ((∀ {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        (∀ {lam_dom lam_sub : ℝ}, 0 < lam_dom → 0 < lam_sub → ∀ x y : Fin D → ℝ,
          mahalCos (twoSubspaceBath lam_dom lam_sub P_dom) x y
            = mahalCos (goldilocksBath (lam_dom / lam_sub) P_dom) x y) ∧
        goldilocksBath 1 P_dom = 1 ∧
        (∀ x y : Fin D → ℝ, mahalCos (goldilocksBath 1 P_dom) x y = unitCos x y) ∧
        (∀ {κ : ℝ}, 0 < κ →
          (goldilocksBath κ P_dom).PosDef ∧
          ∀ x y : Fin D → ℝ,
            mahalBondEnergy (goldilocksBath κ P_dom) x y
              = -mahalInner (goldilocksBath κ P_dom) x y ∧
            mahalCos (goldilocksBath κ P_dom) x y
              = (-mahalBondEnergy (goldilocksBath κ P_dom) x y)
                / (Real.sqrt (-mahalBondEnergy (goldilocksBath κ P_dom) x x)
                    * Real.sqrt (-mahalBondEnergy (goldilocksBath κ P_dom) y y)))) ∧
     (∀ {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        ∀ (h q z_dom z_sub : Fin D → ℝ),
          P_dom *ᵥ h ≠ 0 → (1 - P_dom) *ᵥ h ≠ 0 →
          P_dom *ᵥ q ≠ 0 → (1 - P_dom) *ᵥ q ≠ 0 →
          P_dom *ᵥ z_dom = z_dom → dotProduct z_dom z_dom = 1 →
          (1 - P_dom) *ᵥ z_sub = z_sub → dotProduct z_sub z_sub = 1 →
          let a_h := euclidNorm (P_dom *ᵥ h)
          let b_h := euclidNorm ((1 - P_dom) *ᵥ h)
          let a_q := euclidNorm (P_dom *ᵥ q)
          let b_q := euclidNorm ((1 - P_dom) *ᵥ q)
          let s_dom := dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)
          let s_sub := dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q)
          let c_dom := dotProduct z_dom q
          let c_sub := dotProduct z_sub q
          let κ_min := goldilocksKappaMin a_h b_h s_dom s_sub c_dom
          let κ_max := goldilocksKappaMax a_h b_h s_dom s_sub c_sub
          -- Exact closed forms, dominant/sub-dominant split & decay envelopes for all κ > 0
          (∀ κ : ℝ, 0 < κ →
            mahalCos (goldilocksBath κ P_dom) h q
              = (s_dom + κ * s_sub)
                / (Real.sqrt (a_h ^ 2 + κ * b_h ^ 2) * Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
            mahalCos (goldilocksBath κ P_dom) h q
              = (s_dom / κ)
                  / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))
                + s_sub
                  / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2)) ∧
            |(s_dom / κ)
                / (Real.sqrt (a_h ^ 2 / κ + b_h ^ 2) * Real.sqrt (a_q ^ 2 / κ + b_q ^ 2))|
              ≤ (|s_dom| / (b_h * b_q)) * (1 / κ) ∧
            mahalCos (goldilocksBath κ P_dom) z_dom q = c_dom / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2) ∧
            |mahalCos (goldilocksBath κ P_dom) z_dom q| ≤ (|c_dom| / b_q) * (1 / Real.sqrt κ) ∧
            mahalCos (goldilocksBath κ P_dom) z_sub q
              = c_sub * Real.sqrt κ / Real.sqrt (a_q ^ 2 + κ * b_q ^ 2)) ∧
          -- Strict monotonicity in κ > 0
          (∀ κ₁ κ₂ : ℝ, 0 < κ₁ → κ₁ < κ₂ →
            (c_dom ≠ 0 →
              |mahalCos (goldilocksBath κ₂ P_dom) z_dom q|
                < |mahalCos (goldilocksBath κ₁ P_dom) z_dom q|) ∧
            (0 < c_sub →
              mahalCos (goldilocksBath κ₁ P_dom) z_sub q
                < mahalCos (goldilocksBath κ₂ P_dom) z_sub q)) ∧
          -- Hard All-But-The-Top PC-deletion limits as κ → ∞
          Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) h q) Filter.atTop
            (nhds (unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))) ∧
          Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_dom q) Filter.atTop
            (nhds 0) ∧
          Filter.Tendsto (fun κ : ℝ => mahalCos (goldilocksBath κ P_dom) z_sub q) Filter.atTop
            (nhds (unitCos z_sub ((1 - P_dom) *ᵥ q))) ∧
          -- Exact closed-form lower threshold κ_min (beating dominant hub z_dom)
          (0 ≤ s_dom → 0 < s_sub → unitCos h q ≤ |unitCos z_dom q| →
            1 ≤ κ_min ∧
            (unitCos h q < |unitCos z_dom q| → 1 < κ_min) ∧
            (∀ κ : ℝ, 1 ≤ κ →
              (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
                κ_min < κ)) ∧
            (s_dom ≤ |c_dom| * a_h →
              ∀ κ : ℝ, 0 < κ →
                (|mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ↔
                  κ_min < κ))) ∧
          -- Exact closed-form upper threshold κ_max (sub-dominant distractor z_sub overtaking)
          (0 < s_dom → 0 ≤ s_sub → 0 < c_sub →
            unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
            0 < κ_max ∧
            (∀ κ : ℝ, 0 < κ →
              (mahalCos (goldilocksBath κ P_dom) z_sub q < mahalCos (goldilocksBath κ P_dom) h q ↔
                κ < κ_max) ∧
              (mahalCos (goldilocksBath κ P_dom) h q < mahalCos (goldilocksBath κ P_dom) z_sub q ↔
                κ_max < κ))) ∧
          -- Conditional Goldilocks band (empty if κ_min ≥ κ_max; non-empty under κ_bal criterion below or in (a3))
          (0 < s_dom → 0 < s_sub → 0 < c_sub →
            unitCos h q < |unitCos z_dom q| →
            unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
            1 < κ_min ∧
            ∀ κ : ℝ, κ_min < κ → κ < κ_max →
              |mahalCos (goldilocksBath κ P_dom) z_dom q| < mahalCos (goldilocksBath κ P_dom) h q ∧
              mahalCos (goldilocksBath κ P_dom) z_sub q < mahalCos (goldilocksBath κ P_dom) h q) ∧
          -- Sufficient non-emptiness criterion at the distractor-crossover scale κ_bal = (c_dom / c_sub)^2
          (0 < s_dom → 0 < s_sub → 0 < c_sub →
            unitCos h q < |unitCos z_dom q| →
            unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos z_sub ((1 - P_dom) *ᵥ q) →
            let κ_bal := (c_dom / c_sub) ^ 2
            1 ≤ κ_bal →
            c_dom ^ 2 * (a_h ^ 2 + κ_bal * b_h ^ 2) < (s_dom + κ_bal * s_sub) ^ 2 →
            |mahalCos (goldilocksBath κ_bal P_dom) z_dom q|
              = mahalCos (goldilocksBath κ_bal P_dom) z_sub q ∧
            1 < κ_min ∧ κ_min < κ_bal ∧ κ_bal < κ_max)) ∧
     -- Universal constructive existence of a non-empty Goldilocks band for any P_dom with unit u_dom and orthonormal e₁, e₂
     (∀ {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        ∀ (u_dom e₁ e₂ : Fin D → ℝ),
          P_dom *ᵥ u_dom = u_dom → dotProduct u_dom u_dom = 1 →
          (1 - P_dom) *ᵥ e₁ = e₁ → dotProduct e₁ e₁ = 1 →
          (1 - P_dom) *ᵥ e₂ = e₂ → dotProduct e₂ e₂ = 1 →
          dotProduct e₁ e₂ = 0 →
          let h := (3 : ℝ) • u_dom + (4 : ℝ) • e₁
          let q := (64 : ℝ) • u_dom + (16 : ℝ) • e₁ + (17 : ℝ) • e₂
          let κ_min := goldilocksKappaMin (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
            (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
            (dotProduct u_dom q)
          let κ_max := goldilocksKappaMax (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
            (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
            (dotProduct e₂ q)
          unitCos h q < unitCos u_dom q ∧
          unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos e₂ ((1 - P_dom) *ᵥ q) ∧
          κ_min = 10 ∧
          16 < κ_max ∧
          κ_max < 100 ∧
          (∀ κ : ℝ, κ_min < κ → κ < κ_max →
            |mahalCos (goldilocksBath κ P_dom) u_dom q| < mahalCos (goldilocksBath κ P_dom) h q ∧
            mahalCos (goldilocksBath κ P_dom) e₂ q < mahalCos (goldilocksBath κ P_dom) h q) ∧
          mahalCos (goldilocksBath 100 P_dom) h q < mahalCos (goldilocksBath 100 P_dom) e₂ q)) ∧
    -- (b) Linear probability mixture Top-1 preservation vs. additive Gibbs log-tilting inversion
    ((∀ {V : ℕ} (p_base p_geom : Fin V → ℝ) (α : ℝ),
        linearMix p_base p_geom α = cacheMix p_base p_geom α ∧
        (IsProbDist p_base → IsProbDist p_geom → 0 ≤ α → α ≤ 1 →
          IsProbDist (linearMix p_base p_geom α)) ∧
        (IsPosProbDist p_base → IsProbDist p_geom → 0 ≤ α → α < 1 →
          IsPosProbDist (linearMix p_base p_geom α))) ∧
     -- (b1) Sharp universal Top-1 preservation for linear mixtures (0 ≤ α < δ / (δ + 1)) & double sharpness
     (∀ {V : ℕ} (p_base : Fin V → ℝ) (wStar : Fin V),
        IsProbDist p_base →
        ((∃ w' : Fin V, w' ≠ wStar) → (∀ w : Fin V, w ≠ wStar → p_base w < p_base wStar) →
          ∃ w₂ : Fin V, w₂ ≠ wStar ∧ 0 < p_base wStar - p_base w₂ ∧
            ∀ w : Fin V, w ≠ wStar → p_base wStar - p_base w₂ ≤ p_base wStar - p_base w) ∧
        (∀ δ : ℝ, 0 < δ → (∀ w : Fin V, w ≠ wStar → δ ≤ p_base wStar - p_base w) →
          (∀ (p_geom : Fin V → ℝ) (α : ℝ), IsProbDist p_geom → 0 ≤ α → α ≤ 1 →
            IsProbDist (linearMix p_base p_geom α) ∧
            ∀ w : Fin V, w ≠ wStar →
              δ - α * (δ + 1)
                ≤ linearMix p_base p_geom α wStar - linearMix p_base p_geom α w) ∧
          (∀ (p_geom : Fin V → ℝ) (α : ℝ), IsProbDist p_geom → 0 ≤ α → α < δ / (δ + 1) →
            ∀ w : Fin V, w ≠ wStar →
              linearMix p_base p_geom α w < linearMix p_base p_geom α wStar) ∧
          (∀ w₂ : Fin V, w₂ ≠ wStar → p_base wStar - p_base w₂ = δ →
            let p_delta : Fin V → ℝ := fun w => if w = w₂ then 1 else 0
            IsProbDist p_delta ∧
            linearMix p_base p_delta (δ / (δ + 1)) wStar
              = linearMix p_base p_delta (δ / (δ + 1)) w₂ ∧
            (∀ α : ℝ, δ / (δ + 1) < α → α ≤ 1 →
              linearMix p_base p_delta α wStar < linearMix p_base p_delta α w₂) ∧
            (IsPosProbDist p_base →
              ∀ α : ℝ, δ / (δ + 1) < α → α ≤ 1 →
                ∃ (β : ℝ) (b : Fin 1 → ℝ) (u : Fin V → Fin 1 → ℝ),
                  0 < β ∧
                  IsPosProbDist (geomContextProb p_base β b u) ∧
                  linearMix p_base (geomContextProb p_base β b u) α wStar
                    < linearMix p_base (geomContextProb p_base β b u) α w₂)))) ∧
     -- (b2) Wave 15 novel-token victory weld (simultaneous Top-1 preservation + beating p_base & cacheMix)
     (∀ {V : ℕ} (p_base q_cache p_geom : Fin V → ℝ) (α lam : ℝ) (w : Fin V),
        IsPosProbDist p_base → IsProbDist q_cache → IsProbDist p_geom →
        0 < α → α < 1 → 0 < lam → lam < 1 →
        q_cache w = 0 → p_base w < p_geom w →
        IsPosProbDist (cacheMix p_base q_cache lam) ∧
        IsPosProbDist (linearMix p_base p_geom α) ∧
        Real.log (cacheMix p_base q_cache lam w) < Real.log (p_base w) ∧
        Real.log (p_base w) < Real.log (linearMix p_base p_geom α w) ∧
        Real.log (linearMix p_base p_geom α w) - Real.log (cacheMix p_base q_cache lam w)
          = (Real.log (linearMix p_base p_geom α w) - Real.log (p_base w))
              + |Real.log (1 - lam)| ∧
        |Real.log (1 - lam)|
          < Real.log (linearMix p_base p_geom α w) - Real.log (cacheMix p_base q_cache lam w) ∧
        (∀ (wStar : Fin V) (δ : ℝ), 0 < δ →
          (∀ v : Fin V, v ≠ wStar → δ ≤ p_base wStar - p_base v) →
          α < δ / (δ + 1) →
          ∀ v : Fin V, v ≠ wStar →
            linearMix p_base p_geom α v < linearMix p_base p_geom α wStar)) ∧
     -- (b3) Exact pairwise additive Gibbs log-tilting inversion threshold (wStar vs w')
     (∀ {V D : ℕ} (p_base : Fin V → ℝ) (b : Fin D → ℝ) (u : Fin V → Fin D → ℝ)
        (wStar w' : Fin V),
        IsPosProbDist p_base →
        dotProduct b (u wStar) < dotProduct b (u w') →
        let β_flip := gibbsFlipBeta p_base b u wStar w'
        geomContextEnergy b (u w') < geomContextEnergy b (u wStar) ∧
        β_flip = Real.log (p_base wStar / p_base w')
          / (geomContextEnergy b (u wStar) - geomContextEnergy b (u w')) ∧
        (p_base w' < p_base wStar → 0 < β_flip) ∧
        (∀ β : ℝ,
          (geomContextProb p_base β b u wStar < geomContextProb p_base β b u w' ↔ β_flip < β) ∧
          (geomContextProb p_base β b u wStar = geomContextProb p_base β b u w' ↔ β = β_flip) ∧
          (geomContextProb p_base β b u w' < geomContextProb p_base β b u wStar ↔ β < β_flip)) ∧
        (∀ (δ β α : ℝ), 0 < δ →
          (∀ w : Fin V, w ≠ wStar → δ ≤ p_base wStar - p_base w) →
          β_flip < β → 0 ≤ α → α < δ / (δ + 1) →
          let p_tilt := geomContextProb p_base β b u
          p_tilt wStar < p_tilt w' ∧
          ∀ w : Fin V, w ≠ wStar →
            linearMix p_base p_tilt α w < linearMix p_base p_tilt α wStar)) ∧
     -- (b4) Uniform-vs-non-uniform Top-1 asymmetry: no β > 0 preserves global Top-1 uniformly for
     --      additive Gibbs tilting over unconstrained alignments (b, u), whereas linearMix preserves
     --      global Top-1 uniformly over ALL p_geom (including every flipped p_tilt) for 0 ≤ α < δ / (δ + 1)
     (∀ {V : ℕ} (p_base : Fin V → ℝ) (wStar w' : Fin V) (β : ℝ),
        IsPosProbDist p_base → w' ≠ wStar → 0 < β →
        ∃ (b : Fin 1 → ℝ) (u : Fin V → Fin 1 → ℝ),
          dotProduct b (u wStar) < dotProduct b (u w') ∧
          gibbsFlipBeta p_base b u wStar w' < β ∧
          geomContextProb p_base β b u wStar < geomContextProb p_base β b u w' ∧
          (∀ (δ α : ℝ), 0 < δ →
            (∀ w : Fin V, w ≠ wStar → δ ≤ p_base wStar - p_base w) →
            0 ≤ α → α < δ / (δ + 1) →
            ∀ w : Fin V, w ≠ wStar →
              linearMix p_base (geomContextProb p_base β b u) α w
                < linearMix p_base (geomContextProb p_base β b u) α wStar))) := by
  refine ⟨⟨?_, fun hP h q zd zs hhd hhs hqd hqs hzd1 hzd2 hzs1 hzs2 =>
      goldilocks_core_analysis hP h q zd zs hhd hhs hqd hqs hzd1 hzd2 hzs1 hzs2,
    fun hP ud e1 e2 hud1 hud2 he11 he12 he21 he22 h12 =>
      goldilocks_constructive_witness hP ud e1 e2 hud1 hud2 he11 he12 he21 he22 h12⟩,
    ⟨?_, ?_, ?_, ?_, ?_⟩⟩
  · -- (a1) Scale invariance, κ = 1 reduction, and MotherPrimitive mahalBondEnergy bridge
    intro D P_dom hP
    refine ⟨fun hld hls x y => twoSubspaceBath_scale_invariance hP hld hls x y,
      goldilocksBath_one_eq_one P_dom,
      fun x y => by rw [goldilocksBath_one_eq_one P_dom, mahalCos_one_eq_unitCos],
      fun {κ} hκ => ?_⟩
    have hpd : (goldilocksBath κ P_dom).PosDef :=
      (asymmetric_whitening_metric_collapse_and_symmetric_rescue.1.2.2 hP hκ one_pos).1
    refine ⟨hpd, fun x y => ?_⟩
    have hbond := symmetric_mahalanobis_online_insertion_budget_and_hub_suppression.2.2.2.1
      (goldilocksBath κ P_dom) x y
    exact ⟨hbond.1, hbond.2.2.2⟩
  · -- (b0) linearMix basic distribution preservation
    intro V p_base p_geom α
    refine ⟨rfl, fun hpb hpg hα0 hα1 => ⟨fun w => ?_, ?_⟩, fun hpb hpg hα0 hα1 => ⟨fun w => ?_, ?_⟩⟩
    · unfold linearMix
      exact add_nonneg (mul_nonneg (by linarith) (hpb.1 w)) (mul_nonneg hα0 (hpg.1 w))
    · unfold linearMix
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hpb.2, hpg.2]; ring
    · unfold linearMix
      have h1 : 0 < (1 - α) * p_base w := mul_pos (by linarith) (hpb.1 w)
      have h2 : 0 ≤ α * p_geom w := mul_nonneg hα0 (hpg.1 w)
      linarith
    · unfold linearMix
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hpb.2, hpg.2]; ring
  · -- (b1) Exact sharp Top-1 preservation for linear mixtures & double sharpness
    intro V p_base wStar hpb
    refine ⟨fun hne htop => runner_up_gap_exists hne htop, fun δ hδ hgap => ?_⟩
    have hmargin : ∀ (p_geom : Fin V → ℝ) (α : ℝ), IsProbDist p_geom → 0 ≤ α → α ≤ 1 →
        IsProbDist (linearMix p_base p_geom α) ∧
        ∀ w : Fin V, w ≠ wStar →
          δ - α * (δ + 1) ≤ linearMix p_base p_geom α wStar - linearMix p_base p_geom α w := by
      intro p_geom α hpg hα0 hα1
      refine ⟨⟨fun w => by
        unfold linearMix
        exact add_nonneg (mul_nonneg (by linarith) (hpb.1 w)) (mul_nonneg hα0 (hpg.1 w)), by
        unfold linearMix
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hpb.2, hpg.2]; ring⟩, ?_⟩
      intro w hw
      unfold linearMix
      have h1 : δ ≤ p_base wStar - p_base w := hgap w hw
      have h2 : 0 ≤ p_geom wStar := hpg.1 wStar
      have h3 : p_geom w ≤ 1 := isProbDist_le_one hpg w
      nlinarith
    have hpreserve : ∀ (p_geom : Fin V → ℝ) (α : ℝ), IsProbDist p_geom → 0 ≤ α → α < δ / (δ + 1) →
        ∀ w : Fin V, w ≠ wStar →
          linearMix p_base p_geom α w < linearMix p_base p_geom α wStar := by
      intro p_geom α hpg hα0 hα_lt w hw
      have hα_le1 : α ≤ 1 := by
        have hlt1 : δ / (δ + 1) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
        linarith
      have hlb := (hmargin p_geom α hpg hα0 hα_le1).2 w hw
      have hpos : 0 < δ - α * (δ + 1) := by
        have h1 : α * (δ + 1) < δ := (lt_div_iff₀ (by linarith)).mp hα_lt
        linarith
      linarith
    refine ⟨hmargin, hpreserve, fun w₂ hw₂ hgap_eq => ?_⟩
    dsimp only
    set p_delta : Fin V → ℝ := fun w => if w = w₂ then 1 else 0
    have hp_delta : IsProbDist p_delta := by
      refine ⟨fun w => by dsimp only [p_delta]; split_ifs <;> norm_num, ?_⟩
      dsimp only [p_delta]
      simp
    have htie : linearMix p_base p_delta (δ / (δ + 1)) wStar
        = linearMix p_base p_delta (δ / (δ + 1)) w₂ := by
      unfold linearMix
      dsimp only [p_delta]
      rw [if_neg hw₂.symm, if_pos rfl]
      have hδ1 : δ + 1 ≠ 0 := by linarith
      have hdiff : (1 - δ / (δ + 1)) * p_base wStar + δ / (δ + 1) * 0
          - ((1 - δ / (δ + 1)) * p_base w₂ + δ / (δ + 1) * 1) = 0 := by
        have hpw : p_base wStar = p_base w₂ + δ := by linarith
        rw [hpw]; field_simp [hδ1]; ring
      linarith
    have hflip_delta : ∀ α : ℝ, δ / (δ + 1) < α → α ≤ 1 →
        linearMix p_base p_delta α wStar < linearMix p_base p_delta α w₂ := by
      intro α hα_gt _
      unfold linearMix
      dsimp only [p_delta]
      rw [if_neg hw₂.symm, if_pos rfl]
      have h1 : δ < α * (δ + 1) := (div_lt_iff₀ (by linarith)).mp hα_gt
      nlinarith [hgap_eq]
    exact ⟨hp_delta, htie, hflip_delta, fun hp_pos α hα_gt _ =>
      gibbs_sharp_linearMix_flip hp_pos hw₂ hδ hgap_eq hα_gt⟩
  · -- (b2) Wave 15 novel-token victory weld
    intro V p_base q_cache p_geom α lam w hp_pos hqc hpg hα0 hα1 hlam0 hlam1 hqc0 hgain
    have hcache_pos : IsPosProbDist (cacheMix p_base q_cache lam) := by
      refine ⟨fun v => ?_, ?_⟩
      · unfold cacheMix
        have h1 : 0 < (1 - lam) * p_base v := mul_pos (by linarith) (hp_pos.1 v)
        have h2 : 0 ≤ lam * q_cache v := mul_nonneg (le_of_lt hlam0) (hqc.1 v)
        linarith
      · unfold cacheMix
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hp_pos.2, hqc.2]; ring
    have hmix_pos : IsPosProbDist (linearMix p_base p_geom α) := by
      refine ⟨fun v => ?_, ?_⟩
      · unfold linearMix
        have h1 : 0 < (1 - α) * p_base v := mul_pos (by linarith) (hp_pos.1 v)
        have h2 : 0 ≤ α * p_geom v := mul_nonneg (le_of_lt hα0) (hpg.1 v)
        linarith
      · unfold linearMix
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hp_pos.2, hpg.2]; ring
    have hT1a := unigram_cache_vs_geometric_context_separation.1.1 p_base p_geom α w
      hα0 hα1 (hp_pos.1 w) (hpg.1 w)
    have hT1b := unigram_cache_vs_geometric_context_separation.2.1 p_base q_cache lam w
      hlam0 hlam1 (hp_pos.1 w) hqc0
    have hmix_gt : 0 < Real.log (linearMix p_base p_geom α w) - Real.log (p_base w) :=
      hT1a.2.1.mpr hgain
    have hcache_lt : Real.log (cacheMix p_base q_cache lam w) < Real.log (p_base w) := by
      linarith [hT1b.2.1, hT1b.2.2.1]
    have hdiff_eq : Real.log (linearMix p_base p_geom α w) - Real.log (cacheMix p_base q_cache lam w)
        = (Real.log (linearMix p_base p_geom α w) - Real.log (p_base w)) + |Real.log (1 - lam)| := by
      rw [hT1b.2.2.2]; linarith [hT1b.2.1]
    refine ⟨hcache_pos, hmix_pos, hcache_lt, by linarith, hdiff_eq, by linarith,
      fun wStar δ hδ hgap hα_lt v hv => ?_⟩
    have h1 : δ ≤ p_base wStar - p_base v := hgap v hv
    have h2 : 0 ≤ p_geom wStar := hpg.1 wStar
    have h3 : p_geom v ≤ 1 := isProbDist_le_one hpg v
    have h4 : α * (δ + 1) < δ := (lt_div_iff₀ (by linarith)).mp hα_lt
    unfold linearMix
    nlinarith
  · -- (b3) Additive Gibbs log-tilting Top-1 inversion obstruction & linear-mix restoration
    intro V D p_base b u wStar w' hp_pos halign
    dsimp only
    set β_flip := gibbsFlipBeta p_base b u wStar w'
    have hen_wS := unigram_cache_vs_geometric_context_separation.2.2.1.1 b (u wStar)
    have hen_w' := unigram_cache_vs_geometric_context_separation.2.2.1.1 b (u w')
    have hs_pos : 0 < dotProduct b (u w') - dotProduct b (u wStar) := sub_pos.mpr halign
    have hen_lt : geomContextEnergy b (u w') < geomContextEnergy b (u wStar) := by linarith
    have hβ_en : β_flip = Real.log (p_base wStar / p_base w')
        / (geomContextEnergy b (u wStar) - geomContextEnergy b (u w')) := by
      dsimp only [β_flip, gibbsFlipBeta]
      rw [hen_wS, hen_w']
      congr 1; ring
    have hβ_pos_fn : p_base w' < p_base wStar → 0 < β_flip := by
      intro hlt
      dsimp only [β_flip, gibbsFlipBeta]
      refine div_pos ?_ hs_pos
      exact Real.log_pos ((one_lt_div (hp_pos.1 w')).mpr hlt)
    have hflip_iff : ∀ β : ℝ,
        (geomContextProb p_base β b u wStar < geomContextProb p_base β b u w' ↔ β_flip < β) ∧
        (geomContextProb p_base β b u wStar = geomContextProb p_base β b u w' ↔ β = β_flip) ∧
        (geomContextProb p_base β b u w' < geomContextProb p_base β b u wStar ↔ β < β_flip) := by
      intro β
      have hZ_pos : 0 < geomPartition p_base β b u :=
        ((unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u wStar hp_pos).1 β).1
      have hnum_pos_S : 0 < p_base wStar * Real.exp (-β * geomContextEnergy b (u wStar)) :=
        mul_pos (hp_pos.1 wStar) (Real.exp_pos _)
      have hnum_pos_' : 0 < p_base w' * Real.exp (-β * geomContextEnergy b (u w')) :=
        mul_pos (hp_pos.1 w') (Real.exp_pos _)
      have hlog_S : Real.log (p_base wStar * Real.exp (-β * geomContextEnergy b (u wStar)))
          = Real.log (p_base wStar) + β * dotProduct b (u wStar) := by
        rw [hen_wS, Real.log_mul (hp_pos.1 wStar).ne' (Real.exp_pos _).ne', Real.log_exp]; ring
      have hlog_' : Real.log (p_base w' * Real.exp (-β * geomContextEnergy b (u w')))
          = Real.log (p_base w') + β * dotProduct b (u w') := by
        rw [hen_w', Real.log_mul (hp_pos.1 w').ne' (Real.exp_pos _).ne', Real.log_exp]; ring
      have hlog_rat : Real.log (p_base wStar / p_base w') = Real.log (p_base wStar) - Real.log (p_base w') :=
        Real.log_div (hp_pos.1 wStar).ne' (hp_pos.1 w').ne'
      refine ⟨?_, ?_, ?_⟩
      · unfold geomContextProb
        rw [div_lt_div_iff_of_pos_right hZ_pos, ← Real.log_lt_log_iff hnum_pos_S hnum_pos_',
          hlog_S, hlog_']
        dsimp only [β_flip, gibbsFlipBeta]
        rw [div_lt_iff₀ hs_pos, hlog_rat]
        constructor <;> intro h <;> linarith
      · unfold geomContextProb
        rw [div_left_inj' hZ_pos.ne',
          ← Real.log_injOn_pos.eq_iff (Set.mem_Ioi.mpr hnum_pos_S) (Set.mem_Ioi.mpr hnum_pos_'),
          hlog_S, hlog_']
        dsimp only [β_flip, gibbsFlipBeta]
        rw [eq_div_iff hs_pos.ne', hlog_rat]
        constructor <;> intro h <;> linarith
      · unfold geomContextProb
        rw [div_lt_div_iff_of_pos_right hZ_pos, ← Real.log_lt_log_iff hnum_pos_' hnum_pos_S,
          hlog_S, hlog_']
        dsimp only [β_flip, gibbsFlipBeta]
        rw [lt_div_iff₀ hs_pos, hlog_rat]
        constructor <;> intro h <;> linarith
    refine ⟨hen_lt, hβ_en, hβ_pos_fn, hflip_iff, fun δ β α hδ hgap hβ_gt hα0 hα_lt => ?_⟩
    have hflip := (hflip_iff β).1.mpr hβ_gt
    have hpg_pos := ((unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u wStar hp_pos).1 β).2.1
    have hpg : IsProbDist (geomContextProb p_base β b u) := ⟨fun w => le_of_lt (hpg_pos.1 w), hpg_pos.2⟩
    refine ⟨hflip, fun w hw => ?_⟩
    have hα_le1 : α ≤ 1 := by
      have hlt1 : δ / (δ + 1) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
      linarith
    have h1 : δ ≤ p_base wStar - p_base w := hgap w hw
    have h2 : 0 ≤ geomContextProb p_base β b u wStar := hpg.1 wStar
    have h3 : geomContextProb p_base β b u w ≤ 1 := isProbDist_le_one hpg w
    have h4 : α * (δ + 1) < δ := (lt_div_iff₀ (by linarith)).mp hα_lt
    unfold linearMix
    nlinarith
  · -- (b4) Uniform-vs-non-uniform Top-1 asymmetry (no uniform β > 0 for Gibbs tilting)
    intro V p_base wStar w' β hp_pos hw' hβ
    let s : ℝ := (|Real.log (p_base wStar / p_base w')| + 1) / β
    have hs_pos : 0 < s := div_pos (by positivity) hβ
    let b : Fin 1 → ℝ := ![1]
    let u : Fin V → Fin 1 → ℝ := fun v => if v = w' then ![s] else ![0]
    have hb_wS : dotProduct b (u wStar) = 0 := by
      simp [b, u, hw'.symm, dotProduct]
    have hb_w' : dotProduct b (u w') = s := by
      simp [b, u, dotProduct]
    have halign : dotProduct b (u wStar) < dotProduct b (u w') := by
      rw [hb_wS, hb_w']; exact hs_pos
    have hβs : β * s = |Real.log (p_base wStar / p_base w')| + 1 := by
      dsimp only [s]; field_simp [hβ.ne']
    have hle_abs : Real.log (p_base wStar / p_base w') ≤ |Real.log (p_base wStar / p_base w')| :=
      le_abs_self _
    have hβ_gt : gibbsFlipBeta p_base b u wStar w' < β := by
      unfold gibbsFlipBeta
      rw [hb_wS, hb_w', sub_zero, div_lt_iff₀ hs_pos]
      linarith
    have hZ_pos : 0 < geomPartition p_base β b u :=
      ((unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u wStar hp_pos).1 β).1
    have hen_wS := unigram_cache_vs_geometric_context_separation.2.2.1.1 b (u wStar)
    have hen_w' := unigram_cache_vs_geometric_context_separation.2.2.1.1 b (u w')
    have hnum_pos_S : 0 < p_base wStar * Real.exp (-β * geomContextEnergy b (u wStar)) :=
      mul_pos (hp_pos.1 wStar) (Real.exp_pos _)
    have hnum_pos_' : 0 < p_base w' * Real.exp (-β * geomContextEnergy b (u w')) :=
      mul_pos (hp_pos.1 w') (Real.exp_pos _)
    have hflip : geomContextProb p_base β b u wStar < geomContextProb p_base β b u w' := by
      unfold geomContextProb
      rw [div_lt_div_iff_of_pos_right hZ_pos, ← Real.log_lt_log_iff hnum_pos_S hnum_pos_',
        hen_wS, hen_w',
        Real.log_mul (hp_pos.1 wStar).ne' (Real.exp_pos _).ne',
        Real.log_mul (hp_pos.1 w').ne' (Real.exp_pos _).ne',
        Real.log_exp, Real.log_exp, hb_wS, hb_w']
      have hlog_rat : Real.log (p_base wStar / p_base w') = Real.log (p_base wStar) - Real.log (p_base w') :=
        Real.log_div (hp_pos.1 wStar).ne' (hp_pos.1 w').ne'
      linarith
    have hpg_pos := ((unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u wStar hp_pos).1 β).2.1
    have hpg : IsProbDist (geomContextProb p_base β b u) := ⟨fun w => le_of_lt (hpg_pos.1 w), hpg_pos.2⟩
    refine ⟨b, u, halign, hβ_gt, hflip, fun δ α hδ hgap hα0 hα_lt w hw => ?_⟩
    have hα_le1 : α ≤ 1 := by
      have hlt1 : δ / (δ + 1) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
      linarith
    have h1 : δ ≤ p_base wStar - p_base w := hgap w hw
    have h2 : 0 ≤ geomContextProb p_base β b u wStar := hpg.1 wStar
    have h3 : geomContextProb p_base β b u w ≤ 1 := isProbDist_le_one hpg w
    have h4 : α * (δ + 1) < δ := (lt_div_iff₀ (by linarith)).mp hα_lt
    unfold linearMix
    nlinarith

end MahalanobisGoldilocksAndMixtureTop1

/-! ============================================================================
    CONCRETE NON-VACUITY & SHARPNESS EXAMPLES
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity & sharpness witness for **Theorem 1** (`context_routed_local_fiber_selection`):
`k = 3`, `D = 4` orthonormal context centroids `c = ![e₀, e₁, e₂]` (`δ_sep = √2`, `PR = 3`),
distinct cyclically shifted orthonormal polarity axes `e = ![e₁, e₂, e₀]` (`c ≠ e`), leaving
coordinate `3` as a nontrivial neutral subspace (`P_fib = diag(1, 1, 1, 0) ≠ 1`, `n_neut = ![0, 0, 0, 5] ≠ 0`,
`P_fib *ᵥ n_neut = 0`), with 3 orthogonal antonym pairs (`r = 1`, distinct midpoints `m i = 2 • e i`):
- Exact `MotherPrimitive` `contextBondEnergy` softmax equality `= coldRadarTargetProb 3 1 > 1 / 3`;
- Perturbed unlabelled queries `q i = (4/5) • c i + (1/5) • c ((i + 1) % 3)` satisfy
  `euclidNorm (q i - c i) = √2 / 5 < √2 / 2` and are uniquely routed with ZERO oracle labels;
- Nontrivial neutral vector `n_neut = ![0, 0, 0, 5]` is preserved identically on both `m 0 + n_neut`
  and `a 0 + n_neut ↦ b 0 + n_neut`;
- Unsupervised end-to-end routed reflection achieves EXACT ZERO total swap residual (`0`) under
  both `fiberProjector e` and local rank-1 projectors `P_loc`, while EVERY global Householder
  reflection suffers residual `≥ (2 / 3) * 12 = 8 > 0`;
- At exact chord midpoint `q_mid = chordQuery (c 0) (c 1) (1/2)` (and unit spherical midpoint
  `unitVec (c 0 + c 1)`), the routing margin vanishes identically (`0`);
- Past half-separation at `q_adv = chordQuery (c 0) (c 1) (3/4)`, `contextRouter` strictly misroutes
  from domain `0` to domain `1` (`= 1 ≠ 0`), incurring explicit strictly positive squared swap error:
  `20` (orthogonal local projector `P_loc 1`: `‖a 0 - b 0‖² + 4‖P_loc 1 (m 0 - m 1)‖² = 4 + 16`)
  and `32` (shared fiber projector `P_fib`, midpoint shift `m 0 - m 1 = ![0, 2, -2, 0]`). -/
example :
    let hk : 0 < 3 := by omega
    let c : Fin 3 → Fin 4 → ℝ := ![ ![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, 0] ]
    let e : Fin 3 → Fin 4 → ℝ := ![ ![0, 1, 0, 0], ![0, 0, 1, 0], ![1, 0, 0, 0] ]
    let a : Fin 3 → Fin 4 → ℝ := ![ ![0, 3, 0, 0], ![0, 0, 3, 0], ![3, 0, 0, 0] ]
    let b : Fin 3 → Fin 4 → ℝ := ![ ![0, 1, 0, 0], ![0, 0, 1, 0], ![1, 0, 0, 0] ]
    let m : Fin 3 → Fin 4 → ℝ := fun i => pairMidpoint (a i) (b i)
    let P_fib := fiberProjector e
    let P_loc : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
    let n_neut : Fin 4 → ℝ := ![0, 0, 0, 5]
    let q : Fin 3 → Fin 4 → ℝ := ![ ![4 / 5, 1 / 5, 0, 0], ![0, 4 / 5, 1 / 5, 0], ![1 / 5, 0, 4 / 5, 0] ]
    let q_mid := chordQuery (c 0) (c 1) (1 / 2)
    let q_sph := MetricCompatibilityAndShrinkage.unitVec (c 0 + c 1)
    let q_adv := chordQuery (c 0) (c 1) (3 / 4)
    c ≠ e ∧
    P_fib ≠ 1 ∧
    n_neut ≠ 0 ∧
    P_fib *ᵥ n_neut = 0 ∧
    participationRatio (gramMatrix c) = 3 ∧
    Real.exp (-(1 : ℝ) * contextBondEnergy (c 0) (c 0))
      / (∑ j : Fin 3, Real.exp (-(1 : ℝ) * contextBondEnergy (c 0) (c j)))
      = coldRadarTargetProb 3 1 ∧
    (1 : ℝ) / 3 < coldRadarTargetProb 3 1 ∧
    (∀ i : Fin 3, contextRouter hk c (q i) = i) ∧
    routedAffineReflect hk c m (fun _ => P_fib) (q 0) (m 0 + n_neut) = m 0 + n_neut ∧
    routedAffineReflect hk c m (fun _ => P_fib) (q 0) (a 0 + n_neut) = b 0 + n_neut ∧
    (∑ i : Fin 3,
      dotProduct (routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) - b i)
        (routedAffineReflect hk c m (fun _ => P_fib) (q i) (a i) - b i) = 0) ∧
    (∑ i : Fin 3,
      dotProduct (routedAffineReflect hk c m P_loc (q i) (a i) - b i)
        (routedAffineReflect hk c m P_loc (q i) (a i) - b i) = 0) ∧
    (∀ u : Fin 4 → ℝ, dotProduct u u = 1 →
      (8 : ℝ) ≤ ∑ i : Fin 3, dotProduct (householderMat u *ᵥ a i - b i)
        (householderMat u *ᵥ a i - b i)) ∧
    contextBondEnergy q_mid (c 1) = contextBondEnergy q_mid (c 0) ∧
    dotProduct q_sph q_sph = 1 ∧
    contextBondEnergy q_sph (c 1) = contextBondEnergy q_sph (c 0) ∧
    contextRouter hk c q_adv = 1 ∧
    dotProduct (routedAffineReflect hk c m P_loc q_adv (a 0) - b 0)
      (routedAffineReflect hk c m P_loc q_adv (a 0) - b 0) = 20 ∧
    dotProduct (routedAffineReflect hk c m (fun _ => P_fib) q_adv (a 0) - b 0)
      (routedAffineReflect hk c m (fun _ => P_fib) q_adv (a 0) - b 0) = 32 := by
  dsimp only
  have hk : 0 < 3 := by omega
  set c : Fin 3 → Fin 4 → ℝ := ![ ![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, 0] ]
  set e : Fin 3 → Fin 4 → ℝ := ![ ![0, 1, 0, 0], ![0, 0, 1, 0], ![1, 0, 0, 0] ]
  set a : Fin 3 → Fin 4 → ℝ := ![ ![0, 3, 0, 0], ![0, 0, 3, 0], ![3, 0, 0, 0] ]
  set b : Fin 3 → Fin 4 → ℝ := ![ ![0, 1, 0, 0], ![0, 0, 1, 0], ![1, 0, 0, 0] ]
  set m : Fin 3 → Fin 4 → ℝ := fun i => pairMidpoint (a i) (b i)
  set P_fib := fiberProjector e
  set P_loc : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ := fun i => Matrix.vecMulVec (e i) (e i)
  set n_neut : Fin 4 → ℝ := ![0, 0, 0, 5]
  set q : Fin 3 → Fin 4 → ℝ := ![ ![4 / 5, 1 / 5, 0, 0], ![0, 4 / 5, 1 / 5, 0], ![1 / 5, 0, 4 / 5, 0] ]
  set q_mid := chordQuery (c 0) (c 1) (1 / 2)
  set q_sph := MetricCompatibilityAndShrinkage.unitVec (c 0 + c 1)
  set q_adv := chordQuery (c 0) (c 1) (3 / 4)
  obtain ⟨⟨_, _, hT1a3, _⟩, ⟨_, hT1b2, hT1b3⟩, hT1c⟩ := context_routed_local_fiber_selection
  have hc_ne_e : c ≠ e := by
    intro hce; have h0 := congrFun (congrFun hce 0) 0; simp [c, e] at h0
  have hPfib_ne_1 : P_fib ≠ 1 := by
    intro h1; have h33 := congrFun (congrFun h1 3) 3
    simp [P_fib, fiberProjector, e, Fin.sum_univ_three] at h33
  have hn_ne_0 : n_neut ≠ 0 := by
    intro h0; have h3 := congrFun h0 3; simp [n_neut] at h3
  have hPfib_neut : P_fib *ᵥ n_neut = 0 := by
    ext r; fin_cases r <;>
      simp [P_fib, fiberProjector, e, n_neut, Matrix.mulVec, dotProduct, Fin.sum_univ_three, Fin.sum_univ_four]
  have horth_c : ∀ i j : Fin 3, dotProduct (c i) (c j) = if i = j then 1 else 0 := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [c, dotProduct, Fin.sum_univ_four]
  have horth_e : ∀ i j : Fin 3, dotProduct (e i) (e j) = if i = j then 1 else 0 := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [e, dotProduct, Fin.sum_univ_four]
  have hc_unit : ∀ i : Fin 3, dotProduct (c i) (c i) = 1 := fun i => by simpa using horth_c i i
  obtain ⟨hPR3, hsep_s2, hroute_s2, hradar⟩ := hT1a3 hk c horth_c
  obtain ⟨hsoftmax_eq, hsoftmax_gt⟩ := hradar 0 1
  have hq_ball : ∀ i : Fin 3, euclidNorm (q i - c i) < Real.sqrt 2 / 2 := by
    intro i
    have hsq : dotProduct (q i - c i) (q i - c i) = 2 / 25 := by
      fin_cases i <;> simp [q, c, dotProduct, Fin.sum_univ_four] <;> norm_num
    unfold euclidNorm
    rw [hsq]
    rw [← sq_lt_sq₀ (Real.sqrt_nonneg _) (by positivity), Real.sq_sqrt (by norm_num),
      div_pow, Real.sq_sqrt (by norm_num)]
    norm_num
  have hroute_q : ∀ i : Fin 3, contextRouter hk c (q i) = i := fun i => hroute_s2 i (q i) (hq_ball i)
  have hdiff : ∀ i : Fin 3, pairHalfDiff (a i) (b i) = (1 : ℝ) • e i := by
    intro i; fin_cases i <;> (ext r; fin_cases r <;> simp [pairHalfDiff, a, b, e]; norm_num)
  obtain ⟨hPfib_orth, hPloc_orth, _, hsum_fib, hsum_loc, hhouse⟩ :=
    hT1b3 hk (Real.sqrt 2) 1 e c a b q one_pos horth_e hc_unit
      (fun i j hij => le_of_eq (hsep_s2 i j hij).symm) hdiff hq_ball
  have hPfib_d0 : P_fib *ᵥ pairHalfDiff (a 0) (b 0) = pairHalfDiff (a 0) (b 0) := by
    ext r; fin_cases r <;>
      simp [P_fib, fiberProjector, pairHalfDiff, a, b, e, Matrix.mulVec, dotProduct,
        Fin.sum_univ_three, Fin.sum_univ_four]
  have hneut_props :=
    (hT1b2 hk (Real.sqrt 2) c m (fun _ => P_fib) hc_unit
      (fun i j hij => le_of_eq (hsep_s2 i j hij).symm) (fun _ => hPfib_orth)
      0 (a 0) (b 0) (q 0) rfl hPfib_d0 (hq_ball 0)).2.2.2.2.2.2.2 n_neut hPfib_neut
  have hhouse8 : ∀ u : Fin 4 → ℝ, dotProduct u u = 1 →
      (8 : ℝ) ≤ ∑ i : Fin 3, dotProduct (householderMat u *ᵥ a i - b i)
        (householderMat u *ᵥ a i - b i) := by
    intro u hu
    have h1 := (hhouse u hu).1
    have hsum_ab : ∑ i : Fin 3, dotProduct (a i - b i) (a i - b i) = 12 := by
      simp [Fin.sum_univ_three, Fin.sum_univ_four, a, b, dotProduct]; norm_num
    have hmid_nn : 0 ≤ 4 * (∑ i : Fin 3, (dotProduct (m i) u) ^ 2) :=
      mul_nonneg (by norm_num) (Finset.sum_nonneg fun i _ => sq_nonneg _)
    have hcoef : (1 - 1 / ((3 : ℕ) : ℝ)) * (12 : ℝ) = 8 := by norm_num
    rw [hsum_ab, hcoef] at h1
    linarith
  obtain ⟨hT1c_chord, hT1c_err⟩ := hT1c hk c hc_unit
  obtain ⟨_, hmid_props, hsph_props, _, hmis_j⟩ := hT1c_chord 0 1 (by decide)
  have hsum01_ne : c 0 + c 1 ≠ 0 := by
    intro h0; have := congrFun h0 0; simp [c] at this
  obtain ⟨hsph_u, hsph_tie⟩ := hsph_props hsum01_ne
  have hadv_route : contextRouter hk c q_adv = 1 :=
    (hmis_j (Real.sqrt 2) (Real.sqrt_pos.mpr (by norm_num))
      (fun l hl => le_of_eq (hsep_s2 1 l hl.symm).symm)
      (hsep_s2 0 1 (by decide)) (3 / 4) (by norm_num) (by norm_num)).1
  have herr_loc : dotProduct (routedAffineReflect hk c m P_loc q_adv (a 0) - b 0)
      (routedAffineReflect hk c m P_loc q_adv (a 0) - b 0) = 20 := by
    have h1 := (hT1c_err m P_loc 0 1 q_adv (a 0) (b 0) hadv_route (hPloc_orth 1) rfl).2.2.2.1
      (by ext r; fin_cases r <;> simp [P_loc, pairHalfDiff, a, b, e, Matrix.mulVec, dotProduct, Fin.sum_univ_four])
    rw [h1.1]
    have hab0 : dotProduct (a 0 - b 0) (a 0 - b 0) = 4 := by
      simp [a, b, dotProduct, Fin.sum_univ_four]; norm_num
    have hshift : dotProduct (P_loc 1 *ᵥ (m 0 - m 1)) (P_loc 1 *ᵥ (m 0 - m 1)) = 4 := by
      have hvec : P_loc 1 *ᵥ (m 0 - m 1) = ![0, 0, -2, 0] := by
        ext r; fin_cases r <;> simp [P_loc, m, pairMidpoint, a, b, e, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
      rw [hvec]; simp [dotProduct, Fin.sum_univ_four]; norm_num
    rw [hab0, hshift]; norm_num
  have herr_fib : dotProduct (routedAffineReflect hk c m (fun _ => P_fib) q_adv (a 0) - b 0)
      (routedAffineReflect hk c m (fun _ => P_fib) q_adv (a 0) - b 0) = 32 := by
    have h1 := (hT1c_err m (fun _ => P_fib) 0 1 q_adv (a 0) (b 0) hadv_route hPfib_orth rfl).2.2.2.2 hPfib_d0
    rw [h1.1]
    have hproj_m : P_fib *ᵥ (m 0 - m 1) = ![0, 2, -2, 0] := by
      ext r; fin_cases r <;>
        simp [P_fib, fiberProjector, m, pairMidpoint, a, b, e, Matrix.mulVec, dotProduct,
          Fin.sum_univ_three, Fin.sum_univ_four] <;> norm_num
    rw [hproj_m]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  exact ⟨hc_ne_e, hPfib_ne_1, hn_ne_0, hPfib_neut, by simpa using hPR3, hsoftmax_eq,
    by simpa using hsoftmax_gt one_pos (by omega), hroute_q, hneut_props.1, hneut_props.2.1,
    hsum_fib, hsum_loc, hhouse8, hmid_props.2.2.2.1, hsph_u, hsph_tie, hadv_route, herr_loc, herr_fib⟩

/-- Non-vacuity & sharpness witness 2A for **Theorem 2 Part (a)** (Two-Subspace Goldilocks
Moderate-`κ` Spectral Band): `D = 3`, `P_dom = diag(1, 0, 0)`, `h = ![3, 4, 0]`,
`q = ![64, 16, 17]`, `z_dom = ![1, 0, 0]`, `z_sub = ![0, 0, 1]`:
- Unwhitened (`κ = 1`) strictly FAILS against dominant hub `z_dom`;
- Hard PC deletion (`κ → ∞`) strictly FAILS against sub-dominant distractor `z_sub`;
- Exact Goldilocks lower threshold `κ_min = 10` and `16 < κ_max < 100`;
- At moderate `κ = 16 ∈ (10, κ_max)`, symmetric Mahalanobis simultaneously strictly beats BOTH
  `z_dom` AND `z_sub`, and expresses `mahalCos` directly through `MotherPrimitive` `mahalBondEnergy`;
- At over-whitened `κ = 100 > κ_max`, `z_sub` strictly overtakes `h`. -/
example :
    let P_dom : Matrix (Fin 3) (Fin 3) ℝ := ![![1, 0, 0], ![0, 0, 0], ![0, 0, 0]]
    let u_dom : Fin 3 → ℝ := ![1, 0, 0]
    let e₁ : Fin 3 → ℝ := ![0, 1, 0]
    let e₂ : Fin 3 → ℝ := ![0, 0, 1]
    let h : Fin 3 → ℝ := (3 : ℝ) • u_dom + (4 : ℝ) • e₁
    let q : Fin 3 → ℝ := (64 : ℝ) • u_dom + (16 : ℝ) • e₁ + (17 : ℝ) • e₂
    let κ_min := goldilocksKappaMin (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct u_dom q)
    let κ_max := goldilocksKappaMax (euclidNorm (P_dom *ᵥ h)) (euclidNorm ((1 - P_dom) *ᵥ h))
      (dotProduct (P_dom *ᵥ h) (P_dom *ᵥ q)) (dotProduct ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q))
      (dotProduct e₂ q)
    unitCos h q < unitCos u_dom q ∧
    unitCos ((1 - P_dom) *ᵥ h) ((1 - P_dom) *ᵥ q) < unitCos e₂ ((1 - P_dom) *ᵥ q) ∧
    κ_min = 10 ∧
    16 < κ_max ∧
    κ_max < 100 ∧
    |mahalCos (goldilocksBath 16 P_dom) u_dom q| < mahalCos (goldilocksBath 16 P_dom) h q ∧
    mahalCos (goldilocksBath 16 P_dom) e₂ q < mahalCos (goldilocksBath 16 P_dom) h q ∧
    mahalCos (goldilocksBath 100 P_dom) h q < mahalCos (goldilocksBath 100 P_dom) e₂ q ∧
    mahalCos (goldilocksBath 16 P_dom) h q
      = (-mahalBondEnergy (goldilocksBath 16 P_dom) h q)
        / (Real.sqrt (-mahalBondEnergy (goldilocksBath 16 P_dom) h h)
            * Real.sqrt (-mahalBondEnergy (goldilocksBath 16 P_dom) q q)) := by
  dsimp only
  set P_dom : Matrix (Fin 3) (Fin 3) ℝ := ![![1, 0, 0], ![0, 0, 0], ![0, 0, 0]]
  set u_dom : Fin 3 → ℝ := ![1, 0, 0]
  set e₁ : Fin 3 → ℝ := ![0, 1, 0]
  set e₂ : Fin 3 → ℝ := ![0, 0, 1]
  have hP : IsOrthProj P_dom := by
    refine ⟨?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [P_dom, Matrix.mul_apply, Fin.sum_univ_three]
  have hud_dom : P_dom *ᵥ u_dom = u_dom := by
    ext r; fin_cases r <;> simp [P_dom, u_dom, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  have hud_u : dotProduct u_dom u_dom = 1 := by simp [u_dom, dotProduct, Fin.sum_univ_three]
  have he1_sub : (1 - P_dom) *ᵥ e₁ = e₁ := by
    ext r; fin_cases r <;> simp [P_dom, e₁, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  have he1_u : dotProduct e₁ e₁ = 1 := by simp [e₁, dotProduct, Fin.sum_univ_three]
  have he2_sub : (1 - P_dom) *ᵥ e₂ = e₂ := by
    ext r; fin_cases r <;> simp [P_dom, e₂, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  have he2_u : dotProduct e₂ e₂ = 1 := by simp [e₂, dotProduct, Fin.sum_univ_three]
  have he12 : dotProduct e₁ e₂ = 0 := by simp [e₁, e₂, dotProduct, Fin.sum_univ_three]
  obtain ⟨⟨hT2a1, _, hT2a3⟩, _⟩ := mahalanobis_goldilocks_kappa_and_mixture_top1_preservation
  obtain ⟨hfail1, hfail_inf, hkmin, h16, h100lt, hband, h100fail⟩ :=
    hT2a3 hP u_dom e₁ e₂ hud_dom hud_u he1_sub he1_u he2_sub he2_u he12
  obtain ⟨h16_dom, h16_sub⟩ := hband 16 (by rw [hkmin]; norm_num) h16
  have hbond16 := ((hT2a1 hP).2.2.2 (by norm_num : (0 : ℝ) < 16)).2
    ((3 : ℝ) • u_dom + (4 : ℝ) • e₁) ((64 : ℝ) • u_dom + (16 : ℝ) • e₁ + (17 : ℝ) • e₂)
  exact ⟨hfail1, hfail_inf, hkmin, h16, h100lt, h16_dom, h16_sub, h100fail, hbond16.2⟩

/-- Non-vacuity & sharpness witness 2B for **Theorem 2 Part (b)** (Linear Mixture Top-1 Preservation
vs. Additive Gibbs Tilting Inversion): `V = 3`, `p_base = ![3/5, 1/5, 1/5]` (`w* = 0`, exact gap
`δ = 2/5`, critical linear weight `δ / (δ + 1) = 2/7`), `b = ![1]`, `u = ![![0], ![2], ![0]]`
(`s₀ = 0, s₁ = 2, s₂ = 0`), zero-count novel token `w' = 1` (`q_cache = ![1, 0, 0]`, `lam = 1/2`):
- Exact pairwise Gibbs flip threshold `β_flip = (log 3) / 2 < 1`;
- Modest additive Gibbs tilting at `β = 1` strictly inverts `0` vs `1` (`p_tilt 0 < p_tilt 1`, breaking
  global Top-1 for `w* = 0`);
- Wrapping THAT EXACT flipped `p_tilt` inside `linearMix p_base p_tilt (1/4)` (`1/4 < 2/7`)
  SIMULTANEOUSLY restores & preserves strict global Top-1 (`w* = 0`) AND strictly beats BOTH
  `p_base` AND `cacheMix` in log-likelihood on unseen novel token `w' = 1`;
- Double sharpness at `δ / (δ + 1) = 2/7`: point-mass `p_delta` ties at `α = 2/7` and flips at
  `α = 1/3`, AND there exists a strictly positive `MotherPrimitive` Gibbs pullback `geomContextProb`
  flipping Top-1 inside `linearMix` at `α = 1/3 > 2/7`;
- Uniform-vs-non-uniform asymmetry at arbitrarily small `β = 1/100`: there exist 1D `(b'', u'')`
  whose Gibbs tilt at `β = 1/100` strictly breaks Top-1 (`p_tilt 0 < p_tilt 1`), while wrapping that
  exact `p_tilt` in `linearMix` at `α = 1/4 < 2/7` uniformly preserves strict global Top-1 `w* = 0`. -/
example :
    let p_base : Fin 3 → ℝ := ![3 / 5, 1 / 5, 1 / 5]
    let q_cache : Fin 3 → ℝ := ![1, 0, 0]
    let b : Fin 1 → ℝ := ![1]
    let u : Fin 3 → Fin 1 → ℝ := ![ ![0], ![2], ![0] ]
    let p_tilt := geomContextProb p_base 1 b u
    let p_delta : Fin 3 → ℝ := fun w => if w = 1 then 1 else 0
    gibbsFlipBeta p_base b u 0 1 = Real.log 3 / 2 ∧
    gibbsFlipBeta p_base b u 0 1 < 1 ∧
    p_tilt 0 < p_tilt 1 ∧
    (∀ w : Fin 3, w ≠ 0 → linearMix p_base p_tilt (1 / 4) w < linearMix p_base p_tilt (1 / 4) 0) ∧
    Real.log (cacheMix p_base q_cache (1 / 2) 1) < Real.log (p_base 1) ∧
    Real.log (p_base 1) < Real.log (linearMix p_base p_tilt (1 / 4) 1) ∧
    linearMix p_base p_delta (2 / 7) 0 = linearMix p_base p_delta (2 / 7) 1 ∧
    linearMix p_base p_delta (1 / 3) 0 < linearMix p_base p_delta (1 / 3) 1 ∧
    (∃ (β : ℝ) (b' : Fin 1 → ℝ) (u' : Fin 3 → Fin 1 → ℝ),
      0 < β ∧ IsPosProbDist (geomContextProb p_base β b' u') ∧
      linearMix p_base (geomContextProb p_base β b' u') (1 / 3) 0
        < linearMix p_base (geomContextProb p_base β b' u') (1 / 3) 1) ∧
    (∃ (b'' : Fin 1 → ℝ) (u'' : Fin 3 → Fin 1 → ℝ),
      geomContextProb p_base (1 / 100) b'' u'' 0 < geomContextProb p_base (1 / 100) b'' u'' 1 ∧
      ∀ w : Fin 3, w ≠ 0 →
        linearMix p_base (geomContextProb p_base (1 / 100) b'' u'') (1 / 4) w
          < linearMix p_base (geomContextProb p_base (1 / 100) b'' u'') (1 / 4) 0) := by
  dsimp only
  set p_base : Fin 3 → ℝ := ![3 / 5, 1 / 5, 1 / 5]
  set q_cache : Fin 3 → ℝ := ![1, 0, 0]
  set b : Fin 1 → ℝ := ![1]
  set u : Fin 3 → Fin 1 → ℝ := ![ ![0], ![2], ![0] ]
  set p_tilt := geomContextProb p_base 1 b u
  set p_delta : Fin 3 → ℝ := fun w => if w = 1 then 1 else 0
  have hp_pos : IsPosProbDist p_base := by
    refine ⟨fun w => by fin_cases w <;> norm_num [p_base], ?_⟩
    simp [Fin.sum_univ_three, p_base]; norm_num
  have hp_dist : IsProbDist p_base := ⟨fun w => le_of_lt (hp_pos.1 w), hp_pos.2⟩
  have hqc_dist : IsProbDist q_cache := by
    refine ⟨fun w => by fin_cases w <;> norm_num [q_cache], ?_⟩
    simp [Fin.sum_univ_three, q_cache]
  have hgap : ∀ w : Fin 3, w ≠ 0 → (2 / 5 : ℝ) ≤ p_base 0 - p_base w := by
    intro w hw; fin_cases w
    · exact absurd rfl hw
    · norm_num [p_base]
    · norm_num [p_base]
  have hdot0 : dotProduct b (u 0) = 0 := by simp [b, u, dotProduct]
  have hdot1 : dotProduct b (u 1) = 2 := by simp [b, u, dotProduct]
  have hdot2 : dotProduct b (u 2) = 0 := by simp [b, u, dotProduct]
  have hβ_eq : gibbsFlipBeta p_base b u 0 1 = Real.log 3 / 2 := by
    unfold gibbsFlipBeta
    rw [hdot0, hdot1]
    have hrat : p_base 0 / p_base 1 = 3 := by norm_num [p_base]
    rw [hrat]; ring
  have hβ_lt1 : gibbsFlipBeta p_base b u 0 1 < 1 := by
    rw [hβ_eq]
    have hlog3 : Real.log 3 < 2 := by
      rw [Real.log_lt_iff_lt_exp (by norm_num)]
      have he1 := Real.add_one_le_exp (1 : ℝ)
      have he2 : Real.exp 2 = Real.exp 1 * Real.exp 1 := by rw [← Real.exp_add]; norm_num
      nlinarith [Real.exp_pos 1]
    linarith
  obtain ⟨_, ⟨_, hT2b1, hT2b2, hT2b3, hT2b4⟩⟩ := mahalanobis_goldilocks_kappa_and_mixture_top1_preservation
  obtain ⟨_, _, _, _, hrest⟩ := hT2b3 p_base b u 0 1 hp_pos (by rw [hdot0, hdot1]; norm_num)
  obtain ⟨hflip1, hpres14⟩ := hrest (2 / 5) 1 (1 / 4) (by norm_num) hgap hβ_lt1 (by norm_num) (by norm_num)
  have hptilt_pos : IsPosProbDist p_tilt :=
    ((unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u 1 hp_pos).1 1).2.1
  have hptilt_dist : IsProbDist p_tilt := ⟨fun w => le_of_lt (hptilt_pos.1 w), hptilt_pos.2⟩
  have hptilt_gain1 : p_base 1 < p_tilt 1 := by
    have hall := (unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base b u 1 hp_pos).2.2.2.2.2.1
      (fun v => by fin_cases v <;> rw [hdot1] <;> simp [hdot0, hdot2, hdot1])
      ⟨0, by rw [hdot0, hdot1]; norm_num⟩ 1 one_pos
    exact (Real.log_lt_log_iff (hp_pos.1 1) (hptilt_pos.1 1)).mp (sub_pos.mp hall)
  obtain ⟨_, _, hcache_lt, hmix_gt, _, _, _⟩ := hT2b2 p_base q_cache p_tilt (1 / 4) (1 / 2) 1
    hp_pos hqc_dist hptilt_dist (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by simp [q_cache]) hptilt_gain1
  obtain ⟨_, _, hsharp⟩ := (hT2b1 p_base 0 hp_dist).2 (2 / 5) (by norm_num) hgap
  obtain ⟨_, htie_27, hflip_d, hflip_gibbs⟩ := hsharp 1 (by decide) (by norm_num [p_base])
  have h27 : (2 / 5 : ℝ) / (2 / 5 + 1) = 2 / 7 := by norm_num
  rw [h27] at htie_27 hflip_d hflip_gibbs
  obtain ⟨b'', u'', _, _, hflip_tiny, hpres_tiny⟩ := hT2b4 p_base 0 1 (1 / 100) hp_pos (by decide) (by norm_num)
  exact ⟨hβ_eq, hβ_lt1, hflip1, hpres14, hcache_lt, hmix_gt, htie_27,
    hflip_d (1 / 3) (by norm_num) (by norm_num),
    hflip_gibbs hp_pos (1 / 3) (by norm_num) (by norm_num),
    ⟨b'', u'', hflip_tiny, hpres_tiny (2 / 5) (1 / 4) (by norm_num) hgap (by norm_num) (by norm_num)⟩⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_context_routed_local_fiber_selection : NodeMeta :=
  { decl := ``context_routed_local_fiber_selection, rung := 0, kind := .proven,
    root := .rooted,
    title := "UNSUPERVISED CONTEXT-ROUTED LOCAL FIBER SELECTION (WELD 2; MOTHERPRIMITIVE + FOLDCORE ROOTING) - defining contextBondEnergy q c = -dotProduct q c via MotherPrimitive.motherEnergy on procrustesBondCoupling (unitary identity connection) and zero-oracle deterministic router contextRouter hk c q = argmin_i contextBondEnergy q (c i) over a given codebook (c, m, P), on unit centroids separated by delta_sep (iff dotProduct(c_i, c_j) <= 1 - delta_sep^2/2 for delta_sep >= 0), exact Voronoi identity contextBondEnergy q (c_j) - contextBondEnergy q (c_i) = (1/2)*(||q - c_j||^2 - ||q - c_i||^2) uniquely identifies iStar on every ball ||q - c_iStar|| < delta_sep/2 with sharp positive margin (delta_sep/2)*(delta_sep - 2*||q - c_iStar||), welded to FoldCoreGaugeCapitalBridge orthonormal PR = k (with exact contextBondEnergy softmax target probability at query q = c iStar equal to coldRadarTargetProb k beta > 1/k for beta > 0, k >= 2) vs identical-centroid collapse (fun _ => u, PR = 1, zero routing margin); realizing affineReflect m P as an exact O(D) semi-direct product involutive GaugeFoldState packet, unsupervised routedAffineReflect achieves exact zero bilateral swap error across all k orthogonal polarity axes (under both fiberProjector e and local rank-1 projectors), breaking global Householder's (1 - 1/k) obstruction floor with zero runtime oracle labels; exact converse shows margin vanishes identically at chord midpoint t = 1/2 (||q - c_iStar|| = delta_ij/2) and unit spherical midpoint, strictly misroutes past half-separation for c iStar != c j (to j on t in (1/2, 3/2) when (iStar, j) attains delta_sep), and incurs exact Pythagorean squared swap error 4*(||(1 - P_j) d||^2 + ||P_j (m_iStar - m_j)||^2) (strictly positive iff P_j d != d or P_j (m_iStar - m_j) != 0)",
    paper := "DynamicContextRoutingAndGoldilocksMix.lean; MotherPrimitive.lean; ContinuousCurveFiberSymbolicTransport.lean; FoldCoreGaugeCapitalBridge.lean; CacheBurstinessPortalAndLoopClosure.lean" }

def node_mahalanobis_goldilocks_kappa_and_mixture_top1_preservation : NodeMeta :=
  { decl := ``mahalanobis_goldilocks_kappa_and_mixture_top1_preservation, rung := 0, kind := .proven,
    root := .rooted,
    title := "TWO-SUBSPACE MAHALANOBIS GOLDILOCKS KAPPA BAND & LINEAR MIXTURE UNIFORM TOP-1 PRESERVATION VS ADDITIVE GIBBS TILTING NON-UNIFORM INVERSION (MOTHERPRIMITIVE + WAVE 14-A + WAVE 15 ROOTING) - on two-subspace spectral bath goldilocksBath kappa P_dom = kappa*P_dom + (1 - P_dom) (scale-invariant to twoSubspaceBath lam_dom lam_sub P_dom, reducing to unitCos at kappa = 1, and rooted via Wave 15 MotherPrimitive mahalBondEnergy), competing target h and query q with nonzero dominant and sub-dominant projections against unit dominant hub z_dom and unit sub-dominant distractor z_sub gives exact closed-form mahalCos scores, O(1/sqrt kappa) monotone hub decay to 0, explicit dominant/sub-dominant summand split with O(1/kappa) dominant-signal summand decay and hard PC-deletion limit unitCos h_sub q_sub as kappa -> inf, and sharp closed-form quadratic thresholds kappa_min = goldilocksKappaMin (unwhitened failure -> 1 < kappa_min, exact iff for kappa >= 1 and all kappa > 0 when s_dom <= |c_dom|*a_h) and kappa_max = goldilocksKappaMax (hard PC-deletion failure -> 0 < kappa_max, exact iff for all kappa > 0), characterizing every kappa in (kappa_min, kappa_max) (conditional on kappa_min < kappa_max, with an explicit distractor-balance sufficient non-emptiness criterion at kappa_bal = (c_dom/c_sub)^2) as beating both unwhitened and hard PC deletion simultaneously, plus constructive universal non-emptiness (kappa_min = 10 < 16 < kappa_max < 100) for any orthogonal projector P_dom admitting a unit dominant vector u_dom and two orthonormal sub-dominant vectors e_1, e_2; for finite-vocabulary distributions with confident Top-1 wStar (gap delta > 0), convex linearMix p_base p_geom alpha strictly preserves global Top-1 uniformly over every p_geom whenever 0 <= alpha < delta/(delta + 1) (sharp for both point-mass delta_w2 and, under IsPosProbDist p_base, strictly positive MotherPrimitive Gibbs pullbacks geomContextProb), simultaneously beating p_base (strictly for 0 < alpha < 1) and Wave 15 cacheMix (by > |log(1 - lam)|) on unseen zero-count novel tokens (q_cache w = 0, p_base w < p_geom w), whereas additive Gibbs log-tilting geomContextProb p_base beta b u inverts the pairwise order p_tilt wStar < p_tilt w' for any better-aligned rival w' iff gibbsFlipBeta = log(p_base wStar / p_base w') / (dot(b, u w') - dot(b, u wStar)) < beta, and admits NO uniform global Top-1-preserving beta > 0 over unconstrained alignments (b, u) (while linearMix at 0 <= alpha < delta/(delta + 1) still uniformly preserves global Top-1 on every flipped p_tilt)",
    paper := "DynamicContextRoutingAndGoldilocksMix.lean; MotherPrimitive.lean; MetricCompatibilityAndShrinkage.lean; CacheBurstinessPortalAndLoopClosure.lean" }

end Foundation.Rung0.DynamicContextRoutingAndGoldilocksMix
