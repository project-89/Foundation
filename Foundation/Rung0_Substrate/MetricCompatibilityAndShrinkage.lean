/-
Rung 0 (substrate) — ASYMMETRIC WHITENING METRIC COLLAPSE & SYMMETRIC MAHALANOBIS RESCUE,
TWO-STAGE SHRINKAGE BIAS ILLUSION & FINITE-SAMPLE CURVATURE–SNR THRESHOLD
(Wave 14 Track A formalization motivated by the adversarial audit of `d429` `FV6` & `FV2`;
building directly on `MotherPrimitive`, `CausalBurgShermanMorrison`, and
`FiberBundleCurvatureAndScaling`, and reusing core matrix/norm/coupling definitions from
`PlatonicProcrustes`, `SemanticManifoldBridge`, and `ChiralStrategyAndGaugeComposition`).

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms):

1. **Asymmetric Whitening Metric Collapse & Symmetric Mahalanobis Rescue (`asymmetric_whitening_metric_collapse_and_symmetric_rescue`, `.mathematics` via `CausalBurgSM.causalGramSum` & `FiberBundleCurvatureAndScaling.inverse_bath_covariance_whitening_hub_suppression`):**
   Models a frozen positive-definite bath Gram matrix `G` with two complementary orthogonal spectral
   subspaces `G = twoSubspaceBath lam_dom lam_sub P_dom = lam_dom • P_dom + lam_sub • (1 - P_dom)`
   (`IsOrthProj P_dom`, `0 < lam_sub`, `0 < lam_dom`, condition number `κ := lam_dom / lam_sub`)
   as well as arbitrary `G.PosDef`:
   - **(a) Causal Gram-sum realization, exact asymmetric precision (`G⁻¹`) & square-root (`G^{-1/2}`)
     whitening scores, `O(1/κ)` / `O(1/√κ)` dominant collapse, and sharp pairwise & dominant-vocabulary
     rank-inversion thresholds:**
     - **(a1) Causal Gram-sum realization:** for any `r ≥ 1` orthonormal dominant bath vectors
       `v : Fin r → Fin D → ℝ`, integer repetition `n_dom : ℕ`, and `ε : ℝ`,
       `P_dom := ∑ i, vecMulVec (v i) (v i)` is an orthogonal projector,
       `CausalBurgSM.causalGramSum ε (fun τ => v ⟨τ % r, _⟩) (r * n_dom) = twoSubspaceBath (n_dom + ε) ε P_dom`,
       and whenever `0 < ε`, the resulting bath is `PosDef` with condition number
       `((n_dom : ℝ) + ε) / ε = 1 + (n_dom : ℝ) / ε ≥ 1` (so causal Gram-sum realizations only reach `κ ≥ 1`);
     - **(a2) Asymptotic dominant orthogonality (independent of fixed `lam_dom`):** for any orthogonal
       projector `P_dom`, `lam_sub > 0`, and any `q, h` with `h_sub := (1 - P_dom) *ᵥ h ≠ 0`, BOTH
       one-sided `G⁻¹` precision whitening (`u_asym := asymWhitenedVec G h = unitVec (G⁻¹ *ᵥ h)`) AND
       one-sided `G^{-1/2}` whitening (`u_sqrt := asymSqrtWhitenedVec lam_dom lam_sub P_dom h = unitVec (W *ᵥ h)`)
       drive their dominant-subspace projection `⟨·, q_dom⟩` to `0` as `lam_dom → ∞` (`Filter.Tendsto`);
     - **(a3) Finite-`κ` spectral inverse, square root, `O(1/κ)` / `O(1/√κ)` bounds, and sharp pairwise &
       dominant-vocabulary rank-inversion thresholds at 100% noise-free pull `h = q`:**
       for every `lam_dom > 0` and `lam_sub > 0`:
       - `G.PosDef`, exact `G⁻¹ = twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom`, and symmetric `PosDef`
         inverse square root `W = twoSubspaceInvSqrt lam_dom lam_sub P_dom` (`Wᵀ = W`, `W.PosDef`, `W * W = G⁻¹`);
       - for any `q, h` with `h_sub ≠ 0`: exact closed-form `⟨u_asym, q_dom⟩`, `⟨u_asym, q⟩`,
         exact identification `asymSqrtWhitenedVec lam_dom lam_sub P_dom h = asymWhitenedVec (twoSubspaceBath √lam_dom √lam_sub P_dom) h`,
         and finite-`κ` upper bounds `O(1/κ)` (for `G⁻¹`) and `O(1/√κ)` (for `G^{-1/2}`);
       - for unit `q` (`‖q‖ = 1`, `a := ‖q_dom‖ > 0`, `b := ‖q_sub‖ > 0`, `a² + b² = 1`):
         - naive unwhitened insertion `unitVec q = q` attains the strict global maximum `1` over ALL
           unit vectors (`∀ z, z ⬝ᵥ z = 1 → z ⬝ᵥ q ≤ 1 ∧ (z ≠ q → z ⬝ᵥ q < 1)`);
         - for every `κ > 0`, `⟨u_asym, q⟩ = (a² + κ b²) / √(a² + κ² b²) ≤ 1` with strict `< 1 ↔ κ ≠ 1`;
         - against any frozen dominant-subspace unit distractor `z_a` (`P_dom *ᵥ z_a = z_a`, `‖z_a‖ = 1`,
           `c := ⟨z_a, q⟩ = ⟨z_a, q_dom⟩`), the **unified sharp pairwise equivalence** holds for ALL `κ > 0`:
           - one-sided `G⁻¹` whitening: `⟨u_asym, q⟩ < c ↔ b < c ∧ rankInversionKappaCrit a b c < κ`
             (with `1 < rankInversionKappaCrit a b c` when `b < c`, specializing at `z_a = unitVec q_dom`,
             `c = a`, to `2 a² / (a² - b²)` when `b < a`);
           - one-sided `G^{-1/2}` whitening: `⟨u_sqrt, q⟩ < c ↔ b < c ∧ (rankInversionKappaCrit a b c) ^ 2 < κ`;
         - **dominant-vocabulary top-1 characterization:** for any finite set `V : Finset (Fin D → ℝ)` of
           frozen dominant-subspace unit anchors, `u_asym` beats or ties every `z ∈ V`
           (`∀ z ∈ V, z ⬝ᵥ q ≤ ⟨u_asym, q⟩`) if and only if
           `∀ z ∈ V, ¬ (b < z ⬝ᵥ q ∧ rankInversionKappaCrit a b (z ⬝ᵥ q) < κ)`.
   - **(b) Exact symmetric `G⁻¹` / `G^{-1/2}` metric rescue, sub-dominant margin trade-off &
     hub-suppression bridge:**
     - **(b1) Universal `G.PosDef` symmetric pullback & sharp Cauchy–Schwarz:** EVERY `G.PosDef`
       admits a symmetric `PosDef` inverse square root `W` (`W * W = G⁻¹`); for ANY factor `W` with
       `Wᵀ * W = G⁻¹` (including Cholesky factors) and ALL `x, y : Fin D → ℝ`,
       `dotProduct (W *ᵥ x) (W *ᵥ y) = mahalInner G x y`, `euclidNorm (W *ᵥ x) = mahalNorm G x`,
       and `unitCos (W *ᵥ x) (W *ᵥ y) = mahalCos G x y` unconditionally; for nonzero `x, y`,
       `-1 ≤ mahalCos G x y ≤ 1` with `mahalCos G x y = 1 ↔ ∃ α > 0, x = α • y`, so any positive
       multiple `h = α • q` attains the strict global maximum `1 > mahalCos G z_a q` against every
       non-collinear anchor `z_a` (metric compatibility holds for every `G.PosDef`, including `G = 1`);
     - **(b2) Two-subspace dominant-distractor suppression AND sub-dominant margin compression:**
       on `G = twoSubspaceBath lam_dom lam_sub P_dom` (`0 < lam_sub, 0 < lam_dom`):
       - for any dominant unit anchor `z_a`: `mahalCos G q q = 1 > mahalCos G z_a q = c / √(a² + κ b²)`
         for ALL `κ > 0`; when `1 < κ`, `|mahalCos G z_a q| = |c| / √(1 + (κ - 1) b²)` (strictly
         `< |c|` when `c ≠ 0`), tending to `0` at rate `O(1/√κ)` as `lam_dom → ∞`;
       - **mirror-image sub-dominant anchor trade-off:** for any sub-dominant unit anchor `z_s`
         (`(1 - P_dom) *ᵥ z_s = z_s`, `‖z_s‖ = 1`), `mahalCos G z_s q = (z_s ⬝ᵥ q) / √(b² + a² / κ)`;
         in particular for `z_s = unitVec q_sub` (aligned with `q_sub`), `mahalCos G z_s q = b / √(b² + a² / κ)`
         increases strictly above its unwhitened score `b` when `1 < κ` and approaches `1` as
         `lam_dom → ∞` (`Filter.Tendsto ... atTop (nhds 1)`), compressing the target margin
         `0 < 1 - mahalCos G (unitVec q_sub) q ≤ a² / (2 * κ * b²)`;
     - **(b3) Hub-suppression bridge (`FiberBundleCurvatureAndScaling.inverse_bath_covariance_whitening_hub_suppression`):**
       on `G = twoClusterBathCov ε N_maj N_min u_maj u_min`, identifies `whitenedClusterScore G N u q = N * mahalInner G u q`
       (by definition), carries the exact minority cluster recovery `↔` and universal-in-`N_maj`
       criteria (valid for all `ρ`, including non-orthogonal `ρ ≠ 0` takeover), and in the orthogonal
       sector `ρ = 0` proves `mahalCos G u_min u_min = 1`, `mahalCos G u_maj u_min = 0`, and on the
       balanced query `u_maj + u_min` proves the exact prototype cosine ratio
       `mahalCos G u_maj (u_maj + u_min) / mahalCos G u_min (u_maj + u_min) = √((N_min + ε) / (N_maj + ε))`
       (strictly `< 1` whenever `N_min < N_maj`, whereas cluster-summed scores still slightly favor
       the majority `N_maj / (N_maj + ε) > N_min / (N_min + ε)`).

2. **Two-Stage Shrinkage Bias Illusion & Finite-Sample Curvature–SNR Threshold (`two_stage_shrinkage_illusion_and_curvature_snr_threshold`, `.rooted` via `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   - **(a) Exact two-stage shrinkage bias illusion on noiseless constant-mean partitions (`d429 FV2 B2`):**
     For `K ≥ 1` sectors with positive sample sizes `n k > 0`, `N_w = ∑ n k`, global prior `M_0`,
     and **noiseless (population-level / constant-mean)** sector cross-covariances `M_sec k = n k • μ_w`
     (zero curvature — identical sector mean `μ_w`):
     - one-stage static ridge `A_stat(λ₁)` retains prior weight `w_stat = λ₁ / (N_w + λ₁)`, whereas
       two-stage sector-to-static shrinkage `A_curv,k(λ₁, λ₂)` strictly dilutes the prior weight to
       `w_curv,k = (λ₂ / (n k + λ₂)) * w_stat < w_stat` for ALL `n k > 0, λ₁ > 0, λ₂ ≥ 0`;
     - whenever `μ_w ≠ M_0`, EVERY two-stage sector strictly beats `A_stat(λ₁)` in Frobenius norm
       and in weighted squared error despite zero true curvature;
     - the exact per-sector matched single-stage ridge `λ_eff,k = matchedSectorRidge N_w (n k) λ₁ λ₂ < λ₁`
       reproduces `A_curv,k` identically without any sectors, the single sector-independent uniform
       ridge `λ_unif = uniformStaticRidge N_w λ₁ λ₂ = λ₁ λ₂ / (N_w + λ₁ + λ₂)` matches or beats
       every sector (`frobNorm (A_stat(λ_unif) - μ_w) ≤ frobNorm (A_curv,k - μ_w)`, strictly `<`
       whenever `n k < N_w`, `0 < λ₂`, and `μ_w ≠ M_0`, and `frobSq (A_stat(λ_unif) - μ_w) ≤ ∑ (n k / N_w) frobSq (A_curv,k - μ_w)`),
       and `λ = 0` recovers `μ_w` with exact zero error;
   - **(b) Finite-sample curvature–variance estimation-risk separation threshold (expressed in
     `MotherPrimitive` holonomy-energy units):**
     For `K ≥ 1` context sectors with positive integer counts `n k > 0` (`N_w = sectorTotal n`),
     orthogonal ground-truth sector operators `R k ∈ O(D)`, and finite-ensemble noisy observations
     `Y k j ω = R k + E k j ω` over `(Fin M, p)` with zero-mean, pairwise-uncorrelated additive
     noise of Frobenius variance `D_eff * σ²` (explicitly constructed for all `K ≥ 1, D ≥ 1, n > 0, D_eff ≥ 0, σ : ℝ`):
     - **(b1) General `MotherPrimitive` holonomy dispersion & centroid-shift identities:**
       for EVERY normalized weight vector `w : Fin K → ℝ` (`∑ w_k = 1`),
       `∑ k, w k * frobSq (R k - weightedCentroid w R) = holonomyCurvatureDispersion w R ≥ 0`
       (when `∀ k, 0 ≤ w k`, and vanishing iff `∀ k₁ k₂, R k₁ = R k₂` when `∀ k, 0 < w k`); AND
       for the empirical-vs-uniform weight shift `δ := π_emp - π_unif`,
       `frobSq (R̄_emp - R̄_unif) = - holonomyCurvatureDispersion (fun k => π_emp k - π_unif k) R`;
     - **(b2) Empirical-weighted (`π_emp k = n k / N_w`) exact risk & sharp curvature–SNR threshold:**
       `expectedFlatRisk p π_emp = Δ_emp + (D_eff * σ²) / N_w`,
       `expectedCurvedRisk p π_emp = (K * D_eff * σ²) / N_w`, hence
       `expectedCurvedRisk < expectedFlatRisk ↔ ((K - 1) * D_eff * σ²) / N_w < Δ_emp`
       and `expectedFlatRisk < expectedCurvedRisk ↔ Δ_emp < ((K - 1) * D_eff * σ²) / N_w`
       (strictly favoring flat on all flat words whenever `2 ≤ K` and `0 < D_eff * σ²`);
     - **(b3) Uniform-weighted (`π_unif k = 1 / K`) risk for BOTH mis-weighted `flatSampleEst` and
       properly reweighted `unifFlatSampleEst`, plus sharp AM–HM imbalance inflation:**
       - AM–HM inequality `K² / N_w ≤ ∑ k, 1 / n k` (equality iff `∀ k₁ k₂, n k₁ = n k₂`);
       - `expectedCurvedRisk p π_unif = ((1 / K) * ∑ k, 1 / n k) * (D_eff * σ²) ≥ (K * D_eff * σ²) / N_w`
         (strict `>` whenever `0 < D_eff * σ²` and sectors are imbalanced);
       - **Properly reweighted uniform flat estimator `unifFlatSampleEst := (1/K) ∑_k curvedSampleEst k`:**
         zero centroid-shift bias, exact risk
         `expectedUnifFlatRisk = Δ_unif + ((1 / K²) * ∑ k, 1 / n k) * (D_eff * σ²)`,
         exact threshold
         `expectedCurvedRisk p π_unif < expectedUnifFlatRisk ↔ (((K - 1) / K²) * ∑ k, 1 / n k) * (D_eff * σ²) < Δ_unif`,
         and this threshold **strictly exceeds the balanced-size benchmark** `((K - 1) * D_eff * σ²) / N_w`
         at the same total count `N_w` whenever `0 < D_eff * σ²` and `∃ k₁ k₂, n k₁ ≠ n k₂`;
       - **Empirically-pooled `flatSampleEst` evaluated under `π_unif`:**
         exact risk `expectedFlatRisk p π_unif = Δ_unif + frobSq (R̄_emp - R̄_unif) + (D_eff * σ²) / N_w`,
         exact variance-difference inflation `((K - 1) / N_w) ≤ (1 / K) * (∑ 1/n_k) - 1 / N_w`
         (strict `<` when imbalanced), AND exact decision criterion
         `expectedCurvedRisk p π_unif < expectedFlatRisk p π_unif ↔ ((1/K) * ∑ 1/n_k - 1/N_w) * (D_eff * σ²) < Δ_unif + frobSq (R̄_emp - R̄_unif)`
         (where the added centroid-shift penalty `frobSq (R̄_emp - R̄_unif)` can actually **lower**
         the net cutoff relative to the balanced-size benchmark at the same `N_w`, as exhibited by
         the explicit `K = 5` witness below);
       - when all sector sizes are equal (`∀ k₁ k₂, n k₁ = n k₂`), all three formulations collapse to
         the identical threshold `((K - 1) * D_eff * σ²) / N_w < Δ_unif`.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical models motivated by
  mechanisms audited in `d429` (`FV6` & `FV2`). No formal equivalence between these Lean definitions
  and any Python script or empirical benchmark in `d429` is proved here.
- **Theorem 1 `.mathematics`, whitening-variant & trade-off scope:** Carries `root := .mathematics`
  (pure linear algebra / `CausalBurgSM.causalGramSum` resolvent, with no `spineRootedObjects` constant).
  - Part (a) analyzes BOTH one-sided inverse-covariance (`G⁻¹`) precision weighting (`O(1/κ)` decay,
    threshold `κ_crit`, the mechanism in `d429 FV6`) AND one-sided square-root (`G^{-1/2}`) whitening
    (`O(1/√κ)` decay, threshold `κ_crit²`) on a two-eigenvalue bath `G = lam_dom P_dom + lam_sub (1 - P_dom)`.
    Multi-level spectra (`> 2` distinct eigenvalues) and unnormalized asymmetric scoring are outside Part (a).
    The threshold `κ_crit` is sharp for pairwise dominant-anchor comparisons and for finite vocabularies
    `V ⊆ range(P_dom)`; for arbitrary non-dominant near-duplicates of `q` with `⟨z, q⟩ ∈ (⟨u_asym, q⟩, 1)`,
    rank inversion can occur for any `κ ≠ 1` since `⟨u_asym, q⟩ < 1 ↔ κ ≠ 1` (informal remark, not formalized here).
  - Part (b) establishes the symmetric `G⁻¹` / `G^{-1/2}` pullback and global-max property `mahalCos G q q = 1`
    for ALL `G.PosDef` — including unwhitened `G = 1`. Eliminating asymmetric rank inversion at `h = q`
    is therefore a property of **metric compatibility** (shared inner product), NOT of whitening per se;
    the whitening-specific effects on a two-subspace bath (`1 < κ`) are (i) suppressing dominant anchors
    in magnitude (`|mahalCos G z_a q| = |c| / √(1 + (κ - 1) b²) → 0`; note that for `c < 0`, the signed
    score rises toward `0`) AND (ii) the mirror-image trade-off that a sub-dominant anchor `z_s = unitVec q_sub`
    rises toward `1`, shrinking the target margin `1 - mahalCos G z_s q` at rate `O(1/κ)`. Symmetric scoring
    under noisy pulls `h ≠ q` is not analyzed here. "Zero anchor mutation" means stored bath coordinates `z_a`
    are never overwritten, though evaluating `mahalCos G z_a q` still requires computing the `G⁻¹`-norm
    `mahalNorm G z_a` whenever `G` changes.
  - Part (b3)'s `whitenedClusterScore G N u q = N * mahalInner G u q` holds by definition (`rfl`), and the
    cluster-summed `↔` minority recovery criteria are directly carried from
    `FiberBundleCurvatureAndScaling.inverse_bath_covariance_whitening_hub_suppression` (including the
    large-`N_maj` majority takeover regime when `ε * ρ > N_min * (1 - ρ²)`). On balanced orthogonal queries
    `u_maj + u_min` (`ρ = 0`), cluster-summed `whitenedClusterScore` still slightly favors the majority
    (`N_maj / (N_maj + ε) > N_min / (N_min + ε)`), whereas per-prototype `mahalCos` over-corrects in favor
    of the minority by `√((N_min + ε) / (N_maj + ε)) < 1`.
- **Theorem 2 `.rooted`, noiseless-partition & estimation-risk scope:** Carries `root := .rooted` via
  `holonomyMatrixEnergy` (`MotherPrimitive.motherEnergy` on `procrustesBondCoupling : Coupling (Fin 2)`).
  - **Honest rooting disclosure:** Part (a) is pure linear-algebraic ridge analysis with no `MotherPrimitive`
    content. Part (b)'s bias–variance decomposition holds for arbitrary ambient matrices; `IsOrthogonal (R k)`
    is used specifically to express the flat squared bias (`Δ_emp` / `Δ_unif := holonomyCurvatureDispersion`,
    already an energy / squared-norm dispersion quantity, not itself squared) and centroid-shift penalty
    `frobSq (R̄_emp - R̄_unif)` in exact `MotherPrimitive` holonomy-energy units
    (`holonomyMatrixEnergy (loopHolonomy R k₁ k₂) = (1/2) frobSq (R k₁ - R k₂)`).
  - **Part (a) noiseless scope:** Part (a) analyzes linear cross-covariance ridge estimators `A_stat(λ₁)`
    and `A_curv,k(λ₁, λ₂)` directly in Frobenius norm BEFORE any nonlinear polar/SVD projection onto `O(D)`,
    under **exact noiseless (population-level / constant-mean)** sector statistics `M_sec k = n k • μ_w`
    (so `λ = 0` is bias-optimal here; on a genuinely random finite-sample partition, sample means fluctuate
    across sectors and finite-sample variance enters as analyzed in Part (b)).
  - **Part (b) ambient linear estimation-risk scope:** Part (b) derives exact finite-sample expected squared
    Frobenius **estimation risks** against ground-truth `R k ∈ O(D)` for unconstrained linear sample-mean
    estimators (`flatSampleEst`, `unifFlatSampleEst`, `curvedSampleEst`) over a finite probability ensemble
    `(Fin M, p)` with additive ambient `D × D` zero-mean, pairwise-uncorrelated noise of constant Frobenius
    variance `v_noise = D_eff * σ²` (explicitly constructed using `classical` / `Fintype.equivFinOfCardEq`).
    Adding independent zero-mean test observation noise of variance `v_test` shifts every estimator's
    out-of-sample prediction risk by the same constant `+ v_test` and leaves all thresholds unchanged
    (informal remark, not formalized here). `D_eff` and `σ` enter only through their product `D_eff * σ²`,
    heuristically interpretable as linearized tangent-space noise with effective dimension `D_eff`
    (the `D(D-1)/2`-dimensional tangent space of `O(D)`, nonlinear polar/Procrustes projection `Π_{O(D)}(R̂)`,
    and continuous measure-theoretic probability spaces are not formalized here). Under `π_unif`, the
    curvature–SNR threshold against **properly reweighted** `unifFlatSampleEst` strictly exceeds the
    balanced-size benchmark `((K - 1) * D_eff * σ²) / N_w` at the same `N_w` whenever sector sizes are
    imbalanced and `0 < D_eff * σ²` (no monotonicity under a majorization order is proved here), whereas
    against mis-weighted `flatSampleEst` the centroid-shift penalty `frobSq (R̄_emp - R̄_unif)` can lower
    the net cutoff relative to the balanced-size benchmark (exhibited at `K = 5` in the witness below;
    no general characterization over `K` of when centroid shift outweighs variance inflation is formalized here).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.CausalBurgShermanMorrison
import Foundation.Rung0_Substrate.FiberBundleCurvatureAndScaling

namespace Foundation.Rung0.MetricCompatibilityAndShrinkage

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.CausalBurgSM
open Foundation.Rung0.FiberBundleCurvatureAndScaling
open scoped BigOperators Matrix RealInnerProductSpace

/-! ============================================================================
    SHARED PRIVATE EUCLIDEAN & FROBENIUS HELPERS
    ============================================================================ -/

section SharedHelpers

private lemma dotProduct_self_eq_zero_iff {D : ℕ} (v : Fin D → ℝ) :
    dotProduct v v = 0 ↔ v = 0 := by
  constructor
  · intro h
    ext i
    have hnn : ∀ j ∈ (Finset.univ : Finset (Fin D)), 0 ≤ v j * v j :=
      fun j _ => mul_self_nonneg (v j)
    have hzero := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hzero
  · intro h
    subst h
    simp [dotProduct]

private lemma dotProduct_self_pos_iff {D : ℕ} (v : Fin D → ℝ) :
    0 < dotProduct v v ↔ v ≠ 0 := by
  constructor
  · intro hpos hzero
    subst hzero
    simp [dotProduct] at hpos
  · intro hne
    rcases (dotProduct_self_nonneg v).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((dotProduct_self_eq_zero_iff v).mp heq.symm) hne

private lemma euclidNorm_pos_iff {D : ℕ} (v : Fin D → ℝ) :
    0 < euclidNorm v ↔ v ≠ 0 := by
  unfold euclidNorm
  rw [Real.sqrt_pos, dotProduct_self_pos_iff]

private lemma dotProduct_cauchy_schwarz_sq {D : ℕ} (u v : Fin D → ℝ) :
    (dotProduct u v) ^ 2 ≤ dotProduct u u * dotProduct v v := by
  by_cases hv : v = 0
  · subst hv; simp [dotProduct]
  · have hv_pos : 0 < dotProduct v v := (dotProduct_self_pos_iff v).mpr hv
    let t : ℝ := dotProduct u v / dotProduct v v
    have hnn : 0 ≤ dotProduct (u - t • v) (u - t • v) := dotProduct_self_nonneg _
    have hexp : dotProduct (u - t • v) (u - t • v)
        = dotProduct u u - (dotProduct u v) ^ 2 / dotProduct v v := by
      rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, dotProduct_smul, smul_dotProduct,
        smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        dotProduct_comm v u]
      dsimp only [t]
      field_simp [hv_pos.ne']
      ring
    rw [hexp] at hnn
    have hle : (dotProduct u v) ^ 2 / dotProduct v v ≤ dotProduct u u := by linarith
    exact (div_le_iff₀ hv_pos).mp hle

private lemma abs_dotProduct_le_euclidNorm_mul {D : ℕ} (u v : Fin D → ℝ) :
    |dotProduct u v| ≤ euclidNorm u * euclidNorm v := by
  have hsq : |dotProduct u v| ^ 2 ≤ (euclidNorm u * euclidNorm v) ^ 2 := by
    rw [sq_abs, mul_pow, euclidNorm_sq, euclidNorm_sq]
    exact dotProduct_cauchy_schwarz_sq u v
  have hnn : 0 ≤ euclidNorm u * euclidNorm v := mul_nonneg (euclidNorm_nonneg u) (euclidNorm_nonneg v)
  nlinarith [abs_nonneg (dotProduct u v)]

private lemma dotProduct_unit_le_one_and_strict {D : ℕ} {q z : Fin D → ℝ}
    (hq : dotProduct q q = 1) (hz : dotProduct z z = 1) :
    dotProduct z q ≤ 1 ∧ (z ≠ q → dotProduct z q < 1) := by
  have hdiff : dotProduct (z - q) (z - q) = 2 * (1 - dotProduct z q) := by
    rw [dotProduct_sub, sub_dotProduct, sub_dotProduct, hq, hz, dotProduct_comm q z]
    ring
  have hnn : 0 ≤ dotProduct (z - q) (z - q) := dotProduct_self_nonneg _
  refine ⟨by linarith, fun hne => ?_⟩
  have hpos : 0 < dotProduct (z - q) (z - q) := (dotProduct_self_pos_iff _).mpr (sub_ne_zero.mpr hne)
  linarith

private lemma dotProduct_mulVec_transpose_left {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ)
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

private lemma posDef_transpose_eq {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ} (hM : M.PosDef) :
    Mᵀ = M := by
  have hH := hM.isHermitian
  simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hH

private lemma posDef_mulVec_pos {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ} (hM : M.PosDef)
    {x : Fin D → ℝ} (hx : x ≠ 0) :
    0 < dotProduct x (M *ᵥ x) := by
  simpa [star_trivial] using hM.dotProduct_mulVec_pos hx

private lemma posDef_mulVec_nonneg {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ} (hM : M.PosDef)
    (x : Fin D → ℝ) :
    0 ≤ dotProduct x (M *ᵥ x) := by
  by_cases hx : x = 0
  · subst hx; simp
  · exact le_of_lt (posDef_mulVec_pos hM hx)

private lemma posDef_mulVec_eq_zero_iff {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ} (hM : M.PosDef)
    (x : Fin D → ℝ) :
    dotProduct x (M *ᵥ x) = 0 ↔ x = 0 := by
  constructor
  · intro h
    by_contra hx
    linarith [posDef_mulVec_pos hM hx]
  · intro h; subst h; simp

end SharedHelpers

/-! ============================================================================
    SECTION 1 — ASYMMETRIC WHITENING METRIC COLLAPSE & SYMMETRIC MAHALANOBIS RESCUE
    ============================================================================ -/

section AsymmetricWhiteningAndSymmetricRescue

/-- Euclidean unit normalization `v / ‖v‖` (returns `0` when `v = 0`). -/
noncomputable def unitVec {D : ℕ} (v : Fin D → ℝ) : Fin D → ℝ :=
  (1 / euclidNorm v) • v

/-- Euclidean cosine similarity `⟨unitVec x, unitVec y⟩`. -/
noncomputable def unitCos {D : ℕ} (x y : Fin D → ℝ) : ℝ :=
  dotProduct (unitVec x) (unitVec y)

/-- Precision (`G⁻¹`) Mahalanobis inner product `⟨x, G⁻¹ y⟩`. -/
noncomputable def mahalInner {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (x y : Fin D → ℝ) : ℝ :=
  dotProduct x (G⁻¹ *ᵥ y)

/-- Squared Mahalanobis precision norm `⟨x, G⁻¹ x⟩`. -/
noncomputable def mahalNormSq {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) : ℝ :=
  mahalInner G x x

/-- Mahalanobis precision norm `√⟨x, G⁻¹ x⟩`. -/
noncomputable def mahalNorm {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) : ℝ :=
  Real.sqrt (mahalNormSq G x)

/-- Symmetric `G⁻¹`-Mahalanobis cosine similarity `⟨x, G⁻¹ y⟩ / (‖x‖_{G⁻¹} ‖y‖_{G⁻¹})`. -/
noncomputable def mahalCos {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (x y : Fin D → ℝ) : ℝ :=
  mahalInner G x y / (mahalNorm G x * mahalNorm G y)

/-- Asymmetrically precision-whitened (`G⁻¹`), unit-normalized newly inserted vector
`G⁻¹ h / ‖G⁻¹ h‖`. -/
noncomputable def asymWhitenedVec {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (h : Fin D → ℝ) :
    Fin D → ℝ :=
  unitVec (G⁻¹ *ᵥ h)

/-- Symmetric orthogonal projection predicate `Pᵀ = P ∧ P * P = P`. -/
def IsOrthProj {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) : Prop :=
  Pᵀ = P ∧ P * P = P

/-- Two-subspace spectral bath Gram matrix `lam_dom • P_dom + lam_sub • (1 - P_dom)`. -/
def twoSubspaceBath {D : ℕ} (lam_dom lam_sub : ℝ) (P_dom : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  lam_dom • P_dom + lam_sub • (1 - P_dom)

/-- Explicit symmetric inverse square root `lam_dom^{-1/2} P_dom + lam_sub^{-1/2} (1 - P_dom)`. -/
noncomputable def twoSubspaceInvSqrt {D : ℕ} (lam_dom lam_sub : ℝ) (P_dom : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (1 / Real.sqrt lam_dom) • P_dom + (1 / Real.sqrt lam_sub) • (1 - P_dom)

/-- Asymmetrically square-root-whitened (`G^{-1/2}`), unit-normalized newly inserted vector
`W h / ‖W h‖` where `W = twoSubspaceInvSqrt lam_dom lam_sub P_dom`. -/
noncomputable def asymSqrtWhitenedVec {D : ℕ} (lam_dom lam_sub : ℝ)
    (P_dom : Matrix (Fin D) (Fin D) ℝ) (h : Fin D → ℝ) : Fin D → ℝ :=
  unitVec (twoSubspaceInvSqrt lam_dom lam_sub P_dom *ᵥ h)

/-- Sharp critical condition number `κ_crit = a (a b + c √(1 - c²)) / (b (c² - b²))` at which
an unwhitened dominant-subspace distractor with alignment `c = ⟨z_a, q_dom⟩ > b` overtakes the
100% noise-free asymmetrically precision-whitened target `u_asym = unitVec (G⁻¹ q)` (for one-sided
`G^{-1/2}` whitening, the exact critical threshold is `κ_crit ^ 2`). -/
noncomputable def rankInversionKappaCrit (a b c : ℝ) : ℝ :=
  a * (a * b + c * Real.sqrt (1 - c ^ 2)) / (b * (c ^ 2 - b ^ 2))

private lemma unitVec_euclidNorm {D : ℕ} {v : Fin D → ℝ} (hv : v ≠ 0) :
    euclidNorm (unitVec v) = 1 := by
  have hpos : 0 < euclidNorm v := (euclidNorm_pos_iff v).mpr hv
  have hsq : dotProduct (unitVec v) (unitVec v) = 1 := by
    unfold unitVec
    rw [dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, ← euclidNorm_sq v]
    field_simp [hpos.ne']
  unfold euclidNorm
  rw [hsq, Real.sqrt_one]

private lemma unitVec_of_unit {D : ℕ} {v : Fin D → ℝ} (hv : dotProduct v v = 1) :
    unitVec v = v := by
  unfold unitVec euclidNorm
  rw [hv, Real.sqrt_one, div_one, one_smul]

private lemma unitCos_eq_div {D : ℕ} (x y : Fin D → ℝ) :
    unitCos x y = dotProduct x y / (euclidNorm x * euclidNorm y) := by
  unfold unitCos unitVec
  rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  ring

private lemma isOrthProj_compl {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    IsOrthProj (1 - P) := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.transpose_sub, Matrix.transpose_one, hP.1]
  · rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.sub_mul, Matrix.one_mul, Matrix.mul_one,
      Matrix.one_mul, hP.2]
    abel

private lemma isOrthProj_mul_compl {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    P * (1 - P) = 0 := by
  rw [Matrix.mul_sub, Matrix.mul_one, hP.2, sub_self]

private lemma isOrthProj_compl_mul {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P) :
    (1 - P) * P = 0 := by
  rw [Matrix.sub_mul, Matrix.one_mul, hP.2, sub_self]

private lemma isOrthProj_dot_orth {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P)
    (u v : Fin D → ℝ) :
    dotProduct (P *ᵥ u) ((1 - P) *ᵥ v) = 0 := by
  calc dotProduct (P *ᵥ u) ((1 - P) *ᵥ v)
      = dotProduct u (Pᵀ *ᵥ ((1 - P) *ᵥ v)) := (dotProduct_mulVec_transpose_left P u _).symm
    _ = dotProduct u ((P * (1 - P)) *ᵥ v) := by rw [hP.1, Matrix.mulVec_mulVec]
    _ = 0 := by rw [isOrthProj_mul_compl hP, Matrix.zero_mulVec, dotProduct_zero]

private lemma isOrthProj_decomp {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    P *ᵥ v + (1 - P) *ᵥ v = v := by
  rw [← Matrix.add_mulVec, add_sub_cancel, Matrix.one_mulVec]

private lemma isOrthProj_dot_split {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ} (hP : IsOrthProj P)
    (u v : Fin D → ℝ) :
    dotProduct u v = dotProduct (P *ᵥ u) (P *ᵥ v) + dotProduct ((1 - P) *ᵥ u) ((1 - P) *ᵥ v) := by
  conv_lhs => rw [← isOrthProj_decomp P u, ← isOrthProj_decomp P v]
  rw [add_dotProduct, dotProduct_add, dotProduct_add, isOrthProj_dot_orth hP u v,
    dotProduct_comm ((1 - P) *ᵥ u) (P *ᵥ v), isOrthProj_dot_orth hP v u]
  ring

private lemma orthonormal_proj_isOrthProj {D r : ℕ} (v : Fin r → Fin D → ℝ)
    (hv : ∀ i j : Fin r, dotProduct (v i) (v j) = if i = j then 1 else 0) :
    IsOrthProj (∑ i : Fin r, Matrix.vecMulVec (v i) (v i)) := by
  refine ⟨?_, ?_⟩
  · ext a b
    simp [Matrix.transpose_apply, Matrix.sum_apply, Matrix.vecMulVec_apply, mul_comm]
  · rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    rw [Finset.sum_eq_single i]
    · ext a b
      simp only [Matrix.mul_apply, Matrix.vecMulVec_apply]
      have hterm : ∀ k : Fin D, v i a * v i k * (v i k * v i b) = (v i k * v i k) * (v i a * v i b) :=
        fun k => by ring
      simp_rw [hterm, ← Finset.sum_mul]
      have h1 : (∑ k : Fin D, v i k * v i k) = 1 := by simpa [dotProduct] using hv i i
      rw [h1, one_mul]
    · intro j _ hji
      ext a b
      simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.zero_apply]
      have hterm : ∀ k : Fin D, v i a * v i k * (v j k * v j b) = (v i k * v j k) * (v i a * v j b) :=
        fun k => by ring
      simp_rw [hterm, ← Finset.sum_mul]
      have h0 : (∑ k : Fin D, v i k * v j k) = 0 := by
        have hij : i ≠ j := hji.symm
        simpa [dotProduct, hij] using hv i j
      rw [h0, zero_mul]
    · intro hi; exact absurd (Finset.mem_univ i) hi

private lemma causalGramSum_orthonormal_eq_twoSubspaceBath {D r : ℕ} (hr : 0 < r)
    (v : Fin r → Fin D → ℝ) (n_dom : ℕ) (ε : ℝ) :
    causalGramSum ε (fun τ => v ⟨τ % r, Nat.mod_lt τ hr⟩) (r * n_dom)
      = twoSubspaceBath ((n_dom : ℝ) + ε) ε (∑ i : Fin r, Matrix.vecMulVec (v i) (v i)) := by
  set P := ∑ i : Fin r, Matrix.vecMulVec (v i) (v i)
  have hsum_blocks : ∀ m : ℕ,
      ∑ τ ∈ Finset.range (r * m),
        Matrix.vecMulVec (v ⟨τ % r, Nat.mod_lt τ hr⟩) (v ⟨τ % r, Nat.mod_lt τ hr⟩)
        = (m : ℝ) • P := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.mul_succ, Finset.sum_range_add, ih]
      have hblock : ∑ x ∈ Finset.range r,
          Matrix.vecMulVec (v ⟨(r * m + x) % r, Nat.mod_lt _ hr⟩)
            (v ⟨(r * m + x) % r, Nat.mod_lt _ hr⟩) = P := by
        dsimp only [P]
        rw [← Fin.sum_univ_eq_sum_range (fun x =>
          Matrix.vecMulVec (v ⟨(r * m + x) % r, Nat.mod_lt _ hr⟩)
            (v ⟨(r * m + x) % r, Nat.mod_lt _ hr⟩)) r]
        refine Finset.sum_congr rfl fun x _ => ?_
        have hmod : (r * m + x.val) % r = x.val := by
          rw [Nat.mul_add_mod, Nat.mod_eq_of_lt x.isLt]
        have hfin : (⟨(r * m + x.val) % r, Nat.mod_lt _ hr⟩ : Fin r) = x := Fin.ext hmod
        rw [hfin]
      rw [hblock, Nat.cast_succ, add_smul, one_smul]
  unfold causalGramSum twoSubspaceBath
  rw [hsum_blocks n_dom]
  ext a b
  simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
  ring

private lemma twoSubspaceBath_posDef {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hlam_d : 0 < lam_dom) (hls : 0 < lam_sub) :
    (twoSubspaceBath lam_dom lam_sub P_dom).PosDef := by
  have hHerm : (twoSubspaceBath lam_dom lam_sub P_dom).IsHermitian := by
    rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]
    unfold twoSubspaceBath
    rw [Matrix.transpose_add, Matrix.transpose_smul, Matrix.transpose_smul,
      Matrix.transpose_sub, Matrix.transpose_one, hP.1]
  refine Matrix.PosDef.of_dotProduct_mulVec_pos hHerm fun x hx => ?_
  have hquad : dotProduct x (twoSubspaceBath lam_dom lam_sub P_dom *ᵥ x)
      = lam_dom * dotProduct (P_dom *ᵥ x) (P_dom *ᵥ x)
        + lam_sub * dotProduct ((1 - P_dom) *ᵥ x) ((1 - P_dom) *ᵥ x) := by
    unfold twoSubspaceBath
    rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec,
      dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
    have h1 : dotProduct x (P_dom *ᵥ x) = dotProduct (P_dom *ᵥ x) (P_dom *ᵥ x) := by
      calc dotProduct x (P_dom *ᵥ x)
          = dotProduct x ((P_dom * P_dom) *ᵥ x) := by rw [hP.2]
        _ = dotProduct x (P_domᵀ *ᵥ (P_dom *ᵥ x)) := by rw [hP.1, Matrix.mulVec_mulVec]
        _ = dotProduct (P_dom *ᵥ x) (P_dom *ᵥ x) := dotProduct_mulVec_transpose_left P_dom x _
    have hPc := isOrthProj_compl hP
    have h2 : dotProduct x ((1 - P_dom) *ᵥ x) = dotProduct ((1 - P_dom) *ᵥ x) ((1 - P_dom) *ᵥ x) := by
      calc dotProduct x ((1 - P_dom) *ᵥ x)
          = dotProduct x (((1 - P_dom) * (1 - P_dom)) *ᵥ x) := by rw [hPc.2]
        _ = dotProduct x ((1 - P_dom)ᵀ *ᵥ ((1 - P_dom) *ᵥ x)) := by rw [hPc.1, Matrix.mulVec_mulVec]
        _ = dotProduct ((1 - P_dom) *ᵥ x) ((1 - P_dom) *ᵥ x) :=
            dotProduct_mulVec_transpose_left (1 - P_dom) x _
    rw [h1, h2]
  have hsum_pos : 0 < dotProduct (P_dom *ᵥ x) (P_dom *ᵥ x)
      + dotProduct ((1 - P_dom) *ᵥ x) ((1 - P_dom) *ᵥ x) := by
    rw [← isOrthProj_dot_split hP x x]
    exact (dotProduct_self_pos_iff x).mpr hx
  have h1nn := dotProduct_self_nonneg (P_dom *ᵥ x)
  have h2nn := dotProduct_self_nonneg ((1 - P_dom) *ᵥ x)
  have hmin_pos : 0 < min lam_dom lam_sub := lt_min hlam_d hls
  have hge : min lam_dom lam_sub * (dotProduct (P_dom *ᵥ x) (P_dom *ᵥ x)
      + dotProduct ((1 - P_dom) *ᵥ x) ((1 - P_dom) *ᵥ x))
      ≤ dotProduct x (twoSubspaceBath lam_dom lam_sub P_dom *ᵥ x) := by
    rw [hquad, mul_add]
    exact add_le_add (mul_le_mul_of_nonneg_right (min_le_left _ _) h1nn)
      (mul_le_mul_of_nonneg_right (min_le_right _ _) h2nn)
  simpa [star_trivial] using lt_of_lt_of_le (mul_pos hmin_pos hsum_pos) hge

private lemma twoSubspaceBath_mul {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (a₁ b₁ a₂ b₂ : ℝ) :
    twoSubspaceBath a₁ b₁ P_dom * twoSubspaceBath a₂ b₂ P_dom
      = twoSubspaceBath (a₁ * a₂) (b₁ * b₂) P_dom := by
  unfold twoSubspaceBath
  have hPc := isOrthProj_compl hP
  rw [Matrix.add_mul, Matrix.mul_add, Matrix.mul_add,
    Matrix.smul_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
    Matrix.smul_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
    hP.2, hPc.2, isOrthProj_mul_compl hP, isOrthProj_compl_mul hP]
  simp only [smul_zero, add_zero, zero_add, smul_smul]

private lemma twoSubspaceBath_inv {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hlam_d : 0 < lam_dom) (hls : 0 < lam_sub) :
    (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹
      = twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom := by
  have hpd := twoSubspaceBath_posDef hP hlam_d hls
  have hdet : IsUnit (twoSubspaceBath lam_dom lam_sub P_dom).det :=
    isUnit_iff_ne_zero.mpr (ne_of_gt hpd.det_pos)
  have hmul : twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom
      * twoSubspaceBath lam_dom lam_sub P_dom = 1 := by
    rw [twoSubspaceBath_mul hP, one_div_mul_cancel hlam_d.ne', one_div_mul_cancel hls.ne']
    unfold twoSubspaceBath
    simp
  calc (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹
      = 1 * (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹ := (Matrix.one_mul _).symm
    _ = (twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom * twoSubspaceBath lam_dom lam_sub P_dom)
          * (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹ := by rw [hmul]
    _ = twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom
          * (twoSubspaceBath lam_dom lam_sub P_dom * (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹) :=
        Matrix.mul_assoc _ _ _
    _ = twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom := by
        rw [Matrix.mul_nonsing_inv _ hdet, Matrix.mul_one]

private lemma twoSubspaceInvSqrt_spec {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hlam_d : 0 < lam_dom) (hls : 0 < lam_sub) :
    let W := twoSubspaceInvSqrt lam_dom lam_sub P_dom
    Wᵀ = W ∧ W.PosDef ∧ W * W = (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹ := by
  dsimp only
  have hWd : 0 < 1 / Real.sqrt lam_dom := div_pos one_pos (Real.sqrt_pos.mpr hlam_d)
  have hWs : 0 < 1 / Real.sqrt lam_sub := div_pos one_pos (Real.sqrt_pos.mpr hls)
  have hWeq : twoSubspaceInvSqrt lam_dom lam_sub P_dom
      = twoSubspaceBath (1 / Real.sqrt lam_dom) (1 / Real.sqrt lam_sub) P_dom := rfl
  have hWpd : (twoSubspaceInvSqrt lam_dom lam_sub P_dom).PosDef := by
    rw [hWeq]; exact twoSubspaceBath_posDef hP hWd hWs
  refine ⟨posDef_transpose_eq hWpd, hWpd, ?_⟩
  rw [hWeq, twoSubspaceBath_mul hP, twoSubspaceBath_inv hP hlam_d hls]
  have hd : (1 / Real.sqrt lam_dom) * (1 / Real.sqrt lam_dom) = 1 / lam_dom := by
    rw [one_div_mul_one_div, ← sq, Real.sq_sqrt (le_of_lt hlam_d)]
  have hs : (1 / Real.sqrt lam_sub) * (1 / Real.sqrt lam_sub) = 1 / lam_sub := by
    rw [one_div_mul_one_div, ← sq, Real.sq_sqrt (le_of_lt hls)]
  rw [hd, hs]

private lemma asymSqrtWhitenedVec_eq_asymWhitenedVec {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hlam_d : 0 < lam_dom) (hls : 0 < lam_sub) (h : Fin D → ℝ) :
    asymSqrtWhitenedVec lam_dom lam_sub P_dom h
      = asymWhitenedVec (twoSubspaceBath (Real.sqrt lam_dom) (Real.sqrt lam_sub) P_dom) h := by
  unfold asymSqrtWhitenedVec asymWhitenedVec
  rw [twoSubspaceBath_inv hP (Real.sqrt_pos.mpr hlam_d) (Real.sqrt_pos.mpr hls)]
  rfl

private lemma asymWhitenedVec_twoSubspace_exact {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hlam_d : 0 < lam_dom) (hls : 0 < lam_sub)
    (q h : Fin D → ℝ) (hh_sub : (1 - P_dom) *ᵥ h ≠ 0) :
    let G := twoSubspaceBath lam_dom lam_sub P_dom
    let κ := lam_dom / lam_sub
    let q_dom := P_dom *ᵥ q
    let q_sub := (1 - P_dom) *ᵥ q
    let h_dom := P_dom *ᵥ h
    let h_sub := (1 - P_dom) *ᵥ h
    let u_asym := asymWhitenedVec G h
    euclidNorm u_asym = 1 ∧
    dotProduct u_asym q_dom
      = dotProduct h_dom q_dom
          / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) ∧
    dotProduct u_asym q
      = (dotProduct h_dom q_dom + κ * dotProduct h_sub q_sub)
          / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) ∧
    |dotProduct u_asym q_dom|
      ≤ (euclidNorm h_dom / euclidNorm h_sub) * (1 / κ) * euclidNorm q_dom := by
  dsimp only
  set G := twoSubspaceBath lam_dom lam_sub P_dom
  set κ := lam_dom / lam_sub
  set q_dom := P_dom *ᵥ q
  set q_sub := (1 - P_dom) *ᵥ q
  set h_dom := P_dom *ᵥ h
  set h_sub := (1 - P_dom) *ᵥ h
  have hκ_pos : 0 < κ := div_pos hlam_d hls
  have hsub_pos : 0 < dotProduct h_sub h_sub := (dotProduct_self_pos_iff h_sub).mpr hh_sub
  have hsub_norm_pos : 0 < euclidNorm h_sub := (euclidNorm_pos_iff h_sub).mpr hh_sub
  have hGinv_h : G⁻¹ *ᵥ h = (1 / lam_dom) • (h_dom + κ • h_sub) := by
    rw [twoSubspaceBath_inv hP hlam_d hls]
    unfold twoSubspaceBath
    rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec]
    ext i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, κ, h_dom, h_sub]
    field_simp [hlam_d.ne', hls.ne']
  have hdot_v : dotProduct (h_dom + κ • h_sub) (h_dom + κ • h_sub)
      = dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub := by
    rw [dotProduct_add, add_dotProduct, add_dotProduct, dotProduct_smul, smul_dotProduct,
      smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      isOrthProj_dot_orth hP h h, dotProduct_comm h_sub h_dom, isOrthProj_dot_orth hP h h]
    ring
  have hdenom_pos : 0 < dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub := by
    have h1 := dotProduct_self_nonneg h_dom
    have h2 : 0 < κ ^ 2 * dotProduct h_sub h_sub := mul_pos (sq_pos_of_pos hκ_pos) hsub_pos
    linarith
  have hv_ne : h_dom + κ • h_sub ≠ 0 := by
    rw [← dotProduct_self_pos_iff, hdot_v]; exact hdenom_pos
  have hGinv_ne : G⁻¹ *ᵥ h ≠ 0 := by
    rw [hGinv_h]
    exact smul_ne_zero (div_ne_zero one_ne_zero hlam_d.ne') hv_ne
  have hnorm_Ginv : euclidNorm (G⁻¹ *ᵥ h)
      = (1 / lam_dom) * Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) := by
    unfold euclidNorm
    rw [hGinv_h, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, hdot_v,
      ← mul_assoc, ← sq, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (by positivity)]
  have hu_eq : asymWhitenedVec G h
      = (1 / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub))
          • (h_dom + κ • h_sub) := by
    unfold asymWhitenedVec unitVec
    rw [hnorm_Ginv, hGinv_h, smul_smul]
    congr 1
    have hsq_pos : 0 < Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) :=
      Real.sqrt_pos.mpr hdenom_pos
    field_simp [hlam_d.ne', hsq_pos.ne']
  have hu_norm : euclidNorm (asymWhitenedVec G h) = 1 := unitVec_euclidNorm hGinv_ne
  have hdot_qdom : dotProduct (asymWhitenedVec G h) q_dom
      = dotProduct h_dom q_dom
          / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) := by
    rw [hu_eq, smul_dotProduct, add_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul,
      dotProduct_comm h_sub q_dom, isOrthProj_dot_orth hP q h]
    ring
  have hdot_q : dotProduct (asymWhitenedVec G h) q
      = (dotProduct h_dom q_dom + κ * dotProduct h_sub q_sub)
          / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) := by
    rw [hu_eq, smul_dotProduct, add_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
    have h1 : dotProduct h_dom q = dotProduct h_dom q_dom := by
      calc dotProduct h_dom q
          = dotProduct h_dom (P_dom *ᵥ q + (1 - P_dom) *ᵥ q) := by rw [isOrthProj_decomp]
        _ = dotProduct h_dom q_dom := by rw [dotProduct_add, isOrthProj_dot_orth hP h q, add_zero]
    have h2 : dotProduct h_sub q = dotProduct h_sub q_sub := by
      calc dotProduct h_sub q
          = dotProduct h_sub (P_dom *ᵥ q + (1 - P_dom) *ᵥ q) := by rw [isOrthProj_decomp]
        _ = dotProduct h_sub q_sub := by
            rw [dotProduct_add, dotProduct_comm h_sub (P_dom *ᵥ q), isOrthProj_dot_orth hP q h, zero_add]
    rw [h1, h2]
    ring
  have hbound : |dotProduct (asymWhitenedVec G h) q_dom|
      ≤ (euclidNorm h_dom / euclidNorm h_sub) * (1 / κ) * euclidNorm q_dom := by
    rw [hdot_qdom, abs_div, abs_of_pos (Real.sqrt_pos.mpr hdenom_pos)]
    have hdenom_ge : κ * euclidNorm h_sub
        ≤ Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) := by
      have hsq_le : (κ * euclidNorm h_sub) ^ 2 ≤ dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub := by
        rw [mul_pow, euclidNorm_sq]
        linarith [dotProduct_self_nonneg h_dom]
      calc κ * euclidNorm h_sub
          = Real.sqrt ((κ * euclidNorm h_sub) ^ 2) :=
            (Real.sqrt_sq (mul_nonneg (le_of_lt hκ_pos) (euclidNorm_nonneg h_sub))).symm
        _ ≤ Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) :=
            Real.sqrt_le_sqrt hsq_le
    have hcs := abs_dotProduct_le_euclidNorm_mul h_dom q_dom
    have h1 : |dotProduct h_dom q_dom|
          / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub)
        ≤ (euclidNorm h_dom * euclidNorm q_dom) / (κ * euclidNorm h_sub) :=
      div_le_div₀ (mul_nonneg (euclidNorm_nonneg _) (euclidNorm_nonneg _)) hcs
        (mul_pos hκ_pos hsub_norm_pos) hdenom_ge
    have hrew : (euclidNorm h_dom * euclidNorm q_dom) / (κ * euclidNorm h_sub)
        = (euclidNorm h_dom / euclidNorm h_sub) * (1 / κ) * euclidNorm q_dom := by
      field_simp [hκ_pos.ne', hsub_norm_pos.ne']
    linarith
  exact ⟨hu_norm, hdot_qdom, hdot_q, hbound⟩

private lemma tendsto_sqrt_atTop : Filter.Tendsto Real.sqrt Filter.atTop Filter.atTop :=
  Filter.tendsto_atTop_atTop.mpr fun M =>
    ⟨(max M 0) ^ 2, fun x hx => by
      have hle : max M 0 ≤ Real.sqrt x := by
        rw [← Real.sqrt_sq (le_max_right M 0)]
        exact Real.sqrt_le_sqrt hx
      exact le_trans (le_max_left M 0) hle⟩

private lemma asymWhitenedVec_dom_tendsto_zero {D : ℕ} {lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hls : 0 < lam_sub)
    (q h : Fin D → ℝ) (hh_sub : (1 - P_dom) *ᵥ h ≠ 0) :
    Filter.Tendsto
      (fun lam_dom : ℝ => dotProduct (asymWhitenedVec (twoSubspaceBath lam_dom lam_sub P_dom) h) (P_dom *ᵥ q))
      Filter.atTop (nhds 0) := by
  set C : ℝ := (euclidNorm (P_dom *ᵥ h) / euclidNorm ((1 - P_dom) *ᵥ h)) * lam_sub * euclidNorm (P_dom *ᵥ q)
  have htend_bound : Filter.Tendsto (fun lam_dom : ℝ => C * lam_dom⁻¹) Filter.atTop (nhds 0) := by
    simpa [mul_zero] using tendsto_inv_atTop_zero.const_mul C
  have htend_neg : Filter.Tendsto (fun lam_dom : ℝ => -(C * lam_dom⁻¹)) Filter.atTop (nhds 0) := by
    simpa using htend_bound.neg
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' htend_neg htend_bound ?_ ?_
  · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_dom hlam_d
    have hbd := (asymWhitenedVec_twoSubspace_exact hP hlam_d hls q h hh_sub).2.2.2
    have hrew : (euclidNorm (P_dom *ᵥ h) / euclidNorm ((1 - P_dom) *ᵥ h)) * (1 / (lam_dom / lam_sub))
          * euclidNorm (P_dom *ᵥ q) = C * lam_dom⁻¹ := by
      dsimp only [C]; field_simp [hlam_d.ne', hls.ne']
    rw [hrew] at hbd
    exact neg_le_of_abs_le hbd
  · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_dom hlam_d
    have hbd := (asymWhitenedVec_twoSubspace_exact hP hlam_d hls q h hh_sub).2.2.2
    have hrew : (euclidNorm (P_dom *ᵥ h) / euclidNorm ((1 - P_dom) *ᵥ h)) * (1 / (lam_dom / lam_sub))
          * euclidNorm (P_dom *ᵥ q) = C * lam_dom⁻¹ := by
      dsimp only [C]; field_simp [hlam_d.ne', hls.ne']
    rw [hrew] at hbd
    exact le_of_abs_le hbd

private lemma asymSqrtWhitenedVec_dom_tendsto_zero {D : ℕ} {lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hls : 0 < lam_sub)
    (q h : Fin D → ℝ) (hh_sub : (1 - P_dom) *ᵥ h ≠ 0) :
    Filter.Tendsto
      (fun lam_dom : ℝ => dotProduct (asymSqrtWhitenedVec lam_dom lam_sub P_dom h) (P_dom *ᵥ q))
      Filter.atTop (nhds 0) := by
  have hbase := asymWhitenedVec_dom_tendsto_zero hP (Real.sqrt_pos.mpr hls) q h hh_sub
  have hcomp := hbase.comp tendsto_sqrt_atTop
  refine Filter.Tendsto.congr' ?_ hcomp
  filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_dom hlam_d
  exact (congrArg (fun u => dotProduct u (P_dom *ᵥ q))
    (asymSqrtWhitenedVec_eq_asymWhitenedVec hP hlam_d hls h)).symm

private lemma rankInversion_exact_threshold {a b c κ : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hab : a ^ 2 + b ^ 2 = 1) (hca : |c| ≤ a) (hκ : 0 < κ) :
    let score := (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2)
    score ≤ 1 ∧
    (score < 1 ↔ κ ≠ 1) ∧
    (score < c ↔ b < c ∧ rankInversionKappaCrit a b c < κ) ∧
    (b < c → 1 < rankInversionKappaCrit a b c) ∧
    (b < a → rankInversionKappaCrit a b a = 2 * a ^ 2 / (a ^ 2 - b ^ 2)) := by
  dsimp only
  have hden_pos : 0 < a ^ 2 + κ ^ 2 * b ^ 2 := by positivity
  have hsq_pos : 0 < Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) := Real.sqrt_pos.mpr hden_pos
  have hnum_pos : 0 < a ^ 2 + κ * b ^ 2 := by positivity
  have ha_lt1 : a < 1 := by
    have : a ^ 2 < 1 := by nlinarith [sq_pos_of_pos hb]
    nlinarith
  have hc_le_a : c ≤ a := le_of_abs_le hca
  have h1c_pos : 0 < 1 - c ^ 2 := by
    have : c ^ 2 ≤ a ^ 2 := by nlinarith [sq_abs c, abs_nonneg c]
    nlinarith [sq_pos_of_pos hb]
  -- Score ≤ 1 and score < 1 ↔ κ ≠ 1 via exact identity (a² + κ² b²) - (a² + κ b²)² = a² b² (κ - 1)²
  have hgap1 : (a ^ 2 + κ ^ 2 * b ^ 2) - (a ^ 2 + κ * b ^ 2) ^ 2 = a ^ 2 * b ^ 2 * (κ - 1) ^ 2 := by
    linear_combination -(a ^ 2 + κ ^ 2 * b ^ 2) * hab
  have hle1 : (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) ≤ 1 := by
    rw [div_le_one hsq_pos]
    have hsq_le : (a ^ 2 + κ * b ^ 2) ^ 2 ≤ (Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2)) ^ 2 := by
      rw [Real.sq_sqrt (le_of_lt hden_pos)]
      have hnn : 0 ≤ a ^ 2 * b ^ 2 * (κ - 1) ^ 2 := by positivity
      linarith
    exact (sq_le_sq₀ (le_of_lt hnum_pos) (le_of_lt hsq_pos)).mp hsq_le
  have hlt1_iff : (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) < 1 ↔ κ ≠ 1 := by
    rw [div_lt_one hsq_pos, ← sq_lt_sq₀ (le_of_lt hnum_pos) (le_of_lt hsq_pos),
      Real.sq_sqrt (le_of_lt hden_pos)]
    have hiff0 : (a ^ 2 + κ * b ^ 2) ^ 2 < a ^ 2 + κ ^ 2 * b ^ 2 ↔
        0 < a ^ 2 * b ^ 2 * (κ - 1) ^ 2 := by
      constructor <;> intro h <;> linarith
    rw [hiff0, mul_pos_iff_of_pos_left (mul_pos (sq_pos_of_pos ha) (sq_pos_of_pos hb)),
      sq_pos_iff, sub_ne_zero]
  -- No inversion for ALL κ > 0 when c ≤ b
  have hno_inv_cb : c ≤ b → c < (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) := by
    intro hcb
    by_cases hκ1 : 1 ≤ κ
    · have hgt_b : b < (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) := by
        rw [lt_div_iff₀ hsq_pos, ← sq_lt_sq₀ (le_of_lt (mul_pos hb hsq_pos)) (le_of_lt hnum_pos),
          mul_pow, Real.sq_sqrt (le_of_lt hden_pos)]
        have hdiff : (a ^ 2 + κ * b ^ 2) ^ 2 - b ^ 2 * (a ^ 2 + κ ^ 2 * b ^ 2)
            = a ^ 2 * (a ^ 2 + (2 * κ - 1) * b ^ 2) := by ring
        have hpos_rhs : 0 < a ^ 2 * (a ^ 2 + (2 * κ - 1) * b ^ 2) :=
          mul_pos (sq_pos_of_pos ha) (by nlinarith [sq_pos_of_pos ha, sq_pos_of_pos hb])
        linarith
      linarith
    · push Not at hκ1
      have hgt_a : a < (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) := by
        rw [lt_div_iff₀ hsq_pos, ← sq_lt_sq₀ (le_of_lt (mul_pos ha hsq_pos)) (le_of_lt hnum_pos),
          mul_pow, Real.sq_sqrt (le_of_lt hden_pos)]
        have hdiff : (a ^ 2 + κ * b ^ 2) ^ 2 - a ^ 2 * (a ^ 2 + κ ^ 2 * b ^ 2)
            = κ * b ^ 2 * (2 * a ^ 2 + κ * (b ^ 2 - a ^ 2)) := by ring
        have hlin : 0 < 2 * a ^ 2 + κ * (b ^ 2 - a ^ 2) := by
          by_cases hba : a ^ 2 ≤ b ^ 2
          · have : 0 ≤ κ * (b ^ 2 - a ^ 2) := mul_nonneg (le_of_lt hκ) (by linarith)
            nlinarith [sq_pos_of_pos ha]
          · have : κ * (b ^ 2 - a ^ 2) > 1 * (b ^ 2 - a ^ 2) := by nlinarith
            linarith [hab]
        have hpos_rhs : 0 < κ * b ^ 2 * (2 * a ^ 2 + κ * (b ^ 2 - a ^ 2)) :=
          mul_pos (mul_pos hκ (sq_pos_of_pos hb)) hlin
        linarith
      linarith
  -- Sharp threshold whenever b < c
  have hbc_case : b < c →
      1 < rankInversionKappaCrit a b c ∧
      ((a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) < c ↔
        rankInversionKappaCrit a b c < κ) := by
    intro hbc
    have hc_pos : 0 < c := lt_trans hb hbc
    have hcb2_pos : 0 < c ^ 2 - b ^ 2 := by nlinarith
    have hA_pos : 0 < b ^ 2 * (c ^ 2 - b ^ 2) := mul_pos (sq_pos_of_pos hb) hcb2_pos
    set r := Real.sqrt (1 - c ^ 2)
    have hr_pos : 0 < r := Real.sqrt_pos.mpr h1c_pos
    have hr_sq : r ^ 2 = 1 - c ^ 2 := Real.sq_sqrt (le_of_lt h1c_pos)
    set κ_plus := rankInversionKappaCrit a b c
    set κ_minus := a * (a * b - c * r) / (b * (c ^ 2 - b ^ 2))
    have hκ_minus_le0 : κ_minus ≤ 0 := by
      dsimp only [κ_minus]
      refine div_nonpos_of_nonpos_of_nonneg ?_ (le_of_lt (mul_pos hb hcb2_pos))
      have hsq_le : (a * b) ^ 2 ≤ (c * r) ^ 2 := by
        rw [mul_pow, mul_pow, hr_sq]
        have hident : c ^ 2 * (1 - c ^ 2) - a ^ 2 * b ^ 2 = (c ^ 2 - b ^ 2) * (a ^ 2 - c ^ 2) := by
          linear_combination -c ^ 2 * hab
        have hnn : 0 ≤ (c ^ 2 - b ^ 2) * (a ^ 2 - c ^ 2) :=
          mul_nonneg (le_of_lt hcb2_pos) (by nlinarith)
        linarith
      have hle : a * b ≤ c * r :=
        (sq_le_sq₀ (le_of_lt (mul_pos ha hb)) (le_of_lt (mul_pos hc_pos hr_pos))).mp hsq_le
      exact mul_nonpos_of_nonneg_of_nonpos (le_of_lt ha) (by linarith)
    have hfact : ∀ x : ℝ,
        b ^ 2 * (c ^ 2 - b ^ 2) * x ^ 2 - 2 * a ^ 2 * b ^ 2 * x - a ^ 2 * (a ^ 2 - c ^ 2)
          = b ^ 2 * (c ^ 2 - b ^ 2) * (x - κ_minus) * (x - κ_plus) := by
      intro x
      dsimp only [κ_minus, κ_plus, rankInversionKappaCrit]
      have hden : b * (c ^ 2 - b ^ 2) ≠ 0 := (mul_pos hb hcb2_pos).ne'
      field_simp [hden]
      have hkey : a ^ 2 * b ^ 2 - c ^ 2 * r ^ 2 = -(c ^ 2 - b ^ 2) * (a ^ 2 - c ^ 2) := by
        rw [hr_sq]
        linear_combination c ^ 2 * hab
      linear_combination -a ^ 2 * hkey
    have hκ_crit_gt1 : 1 < κ_plus := by
      have h1 := hfact 1
      have hlhs : b ^ 2 * (c ^ 2 - b ^ 2) * 1 ^ 2 - 2 * a ^ 2 * b ^ 2 * 1 - a ^ 2 * (a ^ 2 - c ^ 2)
          = c ^ 2 - 1 := by
        linear_combination (c ^ 2 - a ^ 2 - b ^ 2 - 1) * hab
      rw [hlhs] at h1
      have hneg : b ^ 2 * (c ^ 2 - b ^ 2) * (1 - κ_minus) * (1 - κ_plus) < 0 := by linarith
      have hpos1 : 0 < b ^ 2 * (c ^ 2 - b ^ 2) * (1 - κ_minus) :=
        mul_pos hA_pos (by linarith)
      have hneg2 : 1 - κ_plus < 0 := by
        by_contra hge
        push Not at hge
        have : 0 ≤ b ^ 2 * (c ^ 2 - b ^ 2) * (1 - κ_minus) * (1 - κ_plus) :=
          mul_nonneg (le_of_lt hpos1) hge
        linarith
      linarith
    refine ⟨hκ_crit_gt1, ?_⟩
    have hstep1 : (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) < c ↔
        a ^ 2 + κ * b ^ 2 < c * Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) :=
      div_lt_iff₀ hsq_pos
    have hstep2 : a ^ 2 + κ * b ^ 2 < c * Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) ↔
        (a ^ 2 + κ * b ^ 2) ^ 2 < (c * Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2)) ^ 2 :=
      (sq_lt_sq₀ (le_of_lt hnum_pos) (le_of_lt (mul_pos hc_pos hsq_pos))).symm
    have hstep3 : (a ^ 2 + κ * b ^ 2) ^ 2 < (c * Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2)) ^ 2 ↔
        0 < b ^ 2 * (c ^ 2 - b ^ 2) * κ ^ 2 - 2 * a ^ 2 * b ^ 2 * κ - a ^ 2 * (a ^ 2 - c ^ 2) := by
      rw [mul_pow, Real.sq_sqrt (le_of_lt hden_pos)]
      constructor <;> intro h <;> linarith
    rw [hstep1, hstep2, hstep3, hfact κ]
    have hpos_pre : 0 < b ^ 2 * (c ^ 2 - b ^ 2) * (κ - κ_minus) :=
      mul_pos hA_pos (by linarith)
    constructor
    · intro h
      have hsub : 0 < κ - κ_plus := pos_of_mul_pos_right h (le_of_lt hpos_pre)
      linarith
    · intro h; exact mul_pos hpos_pre (sub_pos.mpr h)
  refine ⟨hle1, hlt1_iff, ?_, fun hbc => (hbc_case hbc).1, ?_⟩
  · constructor
    · intro hlt
      by_cases hbc : b < c
      · exact ⟨hbc, (hbc_case hbc).2.mp hlt⟩
      · exfalso
        have := hno_inv_cb (le_of_not_gt hbc)
        linarith
    · rintro ⟨hbc, hgt⟩
      exact (hbc_case hbc).2.mpr hgt
  · intro hba
    unfold rankInversionKappaCrit
    have h1a : 1 - a ^ 2 = b ^ 2 := by linarith
    rw [h1a, Real.sqrt_sq (le_of_lt hb)]
    have hne : b * (a ^ 2 - b ^ 2) ≠ 0 := (mul_pos hb (by nlinarith)).ne'
    have hne2 : a ^ 2 - b ^ 2 ≠ 0 := by nlinarith
    field_simp [hne, hne2]
    ring

private lemma posDef_exists_symm_posDef_sqrt {D : ℕ} {P : Matrix (Fin D) (Fin D) ℝ}
    (hP : P.PosDef) :
    ∃ W : Matrix (Fin D) (Fin D) ℝ, Wᵀ = W ∧ W.PosDef ∧ W * W = P := by
  classical
  have hH : P.IsHermitian := hP.isHermitian
  let U : Matrix (Fin D) (Fin D) ℝ := (hH.eigenvectorUnitary : Matrix (Fin D) (Fin D) ℝ)
  have hU_mul_t : U * Uᵀ = 1 := by
    have hmem := Matrix.mem_unitaryGroup_iff.mp hH.eigenvectorUnitary.prop
    simpa [U, Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial] using hmem
  have hUt_mul : Uᵀ * U = 1 := by
    have hmem := Matrix.mem_unitaryGroup_iff'.mp hH.eigenvectorUnitary.prop
    simpa [U, Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial] using hmem
  let lam : Fin D → ℝ := hH.eigenvalues
  have hlam_pos : ∀ i : Fin D, 0 < lam i := fun i => hP.eigenvalues_pos i
  let s : Fin D → ℝ := fun i => Real.sqrt (lam i)
  have hs_pos : ∀ i : Fin D, 0 < s i := fun i => Real.sqrt_pos.mpr (hlam_pos i)
  let W : Matrix (Fin D) (Fin D) ℝ := U * Matrix.diagonal s * Uᵀ
  have hW_symm : Wᵀ = W := by
    dsimp only [W]
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
      Matrix.diagonal_transpose, Matrix.mul_assoc]
  have hW_sq : W * W = P := by
    have hspec : P = U * Matrix.diagonal lam * Uᵀ := by
      have h := hH.spectral_theorem
      simpa [U, lam, Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial,
        Unitary.conjStarAlgAut_apply] using h
    have hdiag_sq : Matrix.diagonal s * Matrix.diagonal s = Matrix.diagonal lam := by
      rw [Matrix.diagonal_mul_diagonal]
      congr 1
      funext i
      dsimp only [s]
      rw [← sq, Real.sq_sqrt (le_of_lt (hlam_pos i))]
    calc W * W
        = U * Matrix.diagonal s * (Uᵀ * U) * Matrix.diagonal s * Uᵀ := by
          dsimp only [W]; simp only [Matrix.mul_assoc]
      _ = U * (Matrix.diagonal s * Matrix.diagonal s) * Uᵀ := by
          rw [hUt_mul, Matrix.mul_one]; simp only [Matrix.mul_assoc]
      _ = U * Matrix.diagonal lam * Uᵀ := by rw [hdiag_sq]
      _ = P := hspec.symm
  have hW_pd : W.PosDef := by
    have hWherm : W.IsHermitian := by
      rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]; exact hW_symm
    refine Matrix.PosDef.of_dotProduct_mulVec_pos hWherm fun x hx => ?_
    set y : Fin D → ℝ := Uᵀ *ᵥ x
    have hy_ne : y ≠ 0 := by
      intro hy0
      have hx0 : x = 0 := by
        calc x = (U * Uᵀ) *ᵥ x := by rw [hU_mul_t, Matrix.one_mulVec]
          _ = U *ᵥ y := (Matrix.mulVec_mulVec x U Uᵀ).symm
          _ = 0 := by rw [hy0, Matrix.mulVec_zero]
      exact hx hx0
    have hquad : dotProduct x (W *ᵥ x) = ∑ i : Fin D, s i * (y i * y i) := by
      calc dotProduct x (W *ᵥ x)
          = dotProduct x (U *ᵥ (Matrix.diagonal s *ᵥ y)) := by
            dsimp only [W, y]; rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
        _ = dotProduct (Uᵀ *ᵥ x) (Matrix.diagonal s *ᵥ y) := by
            simpa [Matrix.transpose_transpose] using
              dotProduct_mulVec_transpose_left Uᵀ x (Matrix.diagonal s *ᵥ y)
        _ = dotProduct y (Matrix.diagonal s *ᵥ y) := rfl
        _ = ∑ i : Fin D, s i * (y i * y i) := by
            simp only [dotProduct, Matrix.mulVec_diagonal]
            refine Finset.sum_congr rfl fun i _ => by ring
    have hsum_pos : 0 < ∑ i : Fin D, s i * (y i * y i) := by
      have hex : ∃ i₀ : Fin D, y i₀ ≠ 0 := by
        by_contra hall
        push Not at hall
        exact hy_ne (funext hall)
      obtain ⟨i₀, hi₀⟩ := hex
      refine Finset.sum_pos' (fun i _ => mul_nonneg (le_of_lt (hs_pos i)) (mul_self_nonneg (y i))) ?_
      exact ⟨i₀, Finset.mem_univ i₀, mul_pos (hs_pos i₀) (mul_self_pos.mpr hi₀)⟩
    simpa [star_trivial, hquad] using hsum_pos
  exact ⟨W, hW_symm, hW_pd, hW_sq⟩

private lemma mahalInner_symm {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ} (hG : G.PosDef)
    (x y : Fin D → ℝ) :
    mahalInner G x y = mahalInner G y x := by
  have hGinv_symm : (G⁻¹)ᵀ = G⁻¹ := posDef_transpose_eq hG.inv
  unfold mahalInner
  calc dotProduct x (G⁻¹ *ᵥ y)
      = dotProduct x ((G⁻¹)ᵀ *ᵥ y) := by rw [hGinv_symm]
    _ = dotProduct (G⁻¹ *ᵥ x) y := dotProduct_mulVec_transpose_left G⁻¹ x y
    _ = dotProduct y (G⁻¹ *ᵥ x) := dotProduct_comm _ _

private lemma mahal_pullback_and_cs {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ} (hG : G.PosDef) :
    (∀ (W : Matrix (Fin D) (Fin D) ℝ), Wᵀ * W = G⁻¹ →
      ∀ (x y : Fin D → ℝ),
        dotProduct (W *ᵥ x) (W *ᵥ y) = mahalInner G x y ∧
        euclidNorm (W *ᵥ x) = mahalNorm G x ∧
        unitCos (W *ᵥ x) (W *ᵥ y) = mahalCos G x y) ∧
    (∀ (x y : Fin D → ℝ), x ≠ 0 → y ≠ 0 →
      0 < mahalNorm G x ∧
      -1 ≤ mahalCos G x y ∧
      mahalCos G x y ≤ 1 ∧
      (mahalCos G x y = 1 ↔ ∃ α : ℝ, 0 < α ∧ x = α • y)) := by
  have hGinv : G⁻¹.PosDef := hG.inv
  have hpull : ∀ (W : Matrix (Fin D) (Fin D) ℝ), Wᵀ * W = G⁻¹ →
      ∀ (x y : Fin D → ℝ),
        dotProduct (W *ᵥ x) (W *ᵥ y) = mahalInner G x y ∧
        euclidNorm (W *ᵥ x) = mahalNorm G x ∧
        unitCos (W *ᵥ x) (W *ᵥ y) = mahalCos G x y := by
    intro W hW x y
    have hdot : ∀ a b : Fin D → ℝ, dotProduct (W *ᵥ a) (W *ᵥ b) = mahalInner G a b := fun a b => by
      unfold mahalInner
      rw [← dotProduct_mulVec_transpose_left W a (W *ᵥ b), Matrix.mulVec_mulVec, hW]
    have hnorm : ∀ a : Fin D → ℝ, euclidNorm (W *ᵥ a) = mahalNorm G a := fun a => by
      unfold euclidNorm mahalNorm mahalNormSq
      rw [hdot a a]
    refine ⟨hdot x y, hnorm x, ?_⟩
    rw [unitCos_eq_div, hdot x y, hnorm x, hnorm y]
    rfl
  refine ⟨hpull, fun x y hx hy => ?_⟩
  have hx_sq_pos : 0 < mahalNormSq G x := posDef_mulVec_pos hGinv hx
  have hy_sq_pos : 0 < mahalNormSq G y := posDef_mulVec_pos hGinv hy
  have hx_pos : 0 < mahalNorm G x := Real.sqrt_pos.mpr hx_sq_pos
  have hy_pos : 0 < mahalNorm G y := Real.sqrt_pos.mpr hy_sq_pos
  have hcs_sq : (mahalInner G x y) ^ 2 ≤ mahalNormSq G x * mahalNormSq G y := by
    let t : ℝ := mahalInner G x y / mahalNormSq G y
    have hnn : 0 ≤ mahalNormSq G (x - t • y) := posDef_mulVec_nonneg hGinv _
    have hexp : mahalNormSq G (x - t • y) = mahalNormSq G x - (mahalInner G x y) ^ 2 / mahalNormSq G y := by
      unfold mahalNormSq mahalInner
      rw [Matrix.mulVec_sub, Matrix.mulVec_smul, dotProduct_sub, sub_dotProduct, sub_dotProduct,
        dotProduct_smul, smul_dotProduct, smul_dotProduct, dotProduct_smul,
        smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul]
      change mahalNormSq G x - t * mahalInner G y x - (t * mahalInner G x y - t * (t * mahalNormSq G y))
          = mahalNormSq G x - (mahalInner G x y) ^ 2 / mahalNormSq G y
      rw [mahalInner_symm hG y x]
      dsimp only [t]
      field_simp [hy_sq_pos.ne']
      ring
    rw [hexp] at hnn
    have hle : (mahalInner G x y) ^ 2 / mahalNormSq G y ≤ mahalNormSq G x := by linarith
    exact (div_le_iff₀ hy_sq_pos).mp hle
  have hcs : |mahalInner G x y| ≤ mahalNorm G x * mahalNorm G y := by
    have hsq : |mahalInner G x y| ^ 2 ≤ (mahalNorm G x * mahalNorm G y) ^ 2 := by
      unfold mahalNorm
      rw [sq_abs, mul_pow, Real.sq_sqrt (le_of_lt hx_sq_pos), Real.sq_sqrt (le_of_lt hy_sq_pos)]
      exact hcs_sq
    nlinarith [abs_nonneg (mahalInner G x y), mul_pos hx_pos hy_pos]
  have hge : -1 ≤ mahalCos G x y := by
    unfold mahalCos
    rw [le_div_iff₀ (mul_pos hx_pos hy_pos)]
    linarith [neg_le_of_abs_le hcs]
  have hle : mahalCos G x y ≤ 1 := by
    unfold mahalCos
    rw [div_le_iff₀ (mul_pos hx_pos hy_pos)]
    linarith [le_of_abs_le hcs]
  refine ⟨hx_pos, hge, hle, ?_⟩
  constructor
  · intro heq
    unfold mahalCos at heq
    have hinner_eq : mahalInner G x y = mahalNorm G x * mahalNorm G y :=
      (div_eq_one_iff_eq (mul_pos hx_pos hy_pos).ne').mp heq
    set α : ℝ := mahalNorm G x / mahalNorm G y
    have hα_pos : 0 < α := div_pos hx_pos hy_pos
    have hzero_sq : mahalNormSq G (x - α • y) = 0 := by
      unfold mahalNormSq mahalInner
      rw [Matrix.mulVec_sub, Matrix.mulVec_smul, dotProduct_sub, sub_dotProduct, sub_dotProduct,
        dotProduct_smul, smul_dotProduct, smul_dotProduct, dotProduct_smul,
        smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul]
      change mahalNormSq G x - α * mahalInner G y x - (α * mahalInner G x y - α * (α * mahalNormSq G y)) = 0
      rw [mahalInner_symm hG y x, hinner_eq]
      have hx2 : mahalNormSq G x = (mahalNorm G x) ^ 2 := (Real.sq_sqrt (le_of_lt hx_sq_pos)).symm
      have hy2 : mahalNormSq G y = (mahalNorm G y) ^ 2 := (Real.sq_sqrt (le_of_lt hy_sq_pos)).symm
      rw [hx2, hy2]
      dsimp only [α]
      field_simp [hy_pos.ne']
      ring
    have hsub0 : x - α • y = 0 := (posDef_mulVec_eq_zero_iff hGinv _).mp hzero_sq
    exact ⟨α, hα_pos, sub_eq_zero.mp hsub0⟩
  · rintro ⟨α, hα, rfl⟩
    unfold mahalCos mahalNorm mahalNormSq mahalInner
    simp only [smul_dotProduct, Matrix.mulVec_smul, dotProduct_smul, smul_eq_mul]
    have h1 : α * (α * dotProduct y (G⁻¹ *ᵥ y)) = α ^ 2 * dotProduct y (G⁻¹ *ᵥ y) := by ring
    rw [h1, Real.sqrt_mul (sq_nonneg α), Real.sqrt_sq (le_of_lt hα)]
    have hsq : Real.sqrt (dotProduct y (G⁻¹ *ᵥ y)) ^ 2 = dotProduct y (G⁻¹ *ᵥ y) :=
      Real.sq_sqrt (le_of_lt hy_sq_pos)
    have hr_pos : 0 < Real.sqrt (dotProduct y (G⁻¹ *ᵥ y)) := Real.sqrt_pos.mpr hy_sq_pos
    field_simp [hα.ne', hr_pos.ne']
    linarith

private lemma twoSubspace_mahalCos_distractor {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hls : 0 < lam_sub) (hlam_d : 0 < lam_dom)
    {q z_a : Fin D → ℝ} (hq : dotProduct q q = 1)
    (hq_sub : (1 - P_dom) *ᵥ q ≠ 0)
    (hza_dom : P_dom *ᵥ z_a = z_a) (hza_unit : dotProduct z_a z_a = 1) :
    let G := twoSubspaceBath lam_dom lam_sub P_dom
    let κ := lam_dom / lam_sub
    let a := euclidNorm (P_dom *ᵥ q)
    let b := euclidNorm ((1 - P_dom) *ᵥ q)
    mahalCos G q q = 1 ∧
    mahalCos G z_a q = dotProduct z_a q / Real.sqrt (a ^ 2 + κ * b ^ 2) ∧
    mahalCos G z_a q < 1 ∧
    (1 < κ → |mahalCos G z_a q| = |dotProduct z_a q| / Real.sqrt (1 + (κ - 1) * b ^ 2) ∧
      (dotProduct z_a q ≠ 0 → |mahalCos G z_a q| < |dotProduct z_a q|)) := by
  dsimp only
  set G := twoSubspaceBath lam_dom lam_sub P_dom
  set κ := lam_dom / lam_sub
  set q_dom := P_dom *ᵥ q
  set q_sub := (1 - P_dom) *ᵥ q
  set a := euclidNorm q_dom
  set b := euclidNorm q_sub
  have hGpd : G.PosDef := twoSubspaceBath_posDef hP hlam_d hls
  have hq_ne : q ≠ 0 := by intro h0; rw [h0, dotProduct_zero] at hq; norm_num at hq
  have hza_ne : z_a ≠ 0 := by intro h0; rw [h0, dotProduct_zero] at hza_unit; norm_num at hza_unit
  have hqq : mahalCos G q q = 1 :=
    ((mahal_pullback_and_cs hGpd).2 q q hq_ne hq_ne).2.2.2.mpr ⟨1, one_pos, by simp⟩
  have hza_sub0 : (1 - P_dom) *ᵥ z_a = 0 := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, hza_dom, sub_self]
  have hGinv_za : G⁻¹ *ᵥ z_a = (1 / lam_dom) • z_a := by
    rw [twoSubspaceBath_inv hP hlam_d hls]
    unfold twoSubspaceBath
    rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec, hza_dom, hza_sub0, smul_zero, add_zero]
  have hGinv_q : G⁻¹ *ᵥ q = (1 / lam_dom) • q_dom + (1 / lam_sub) • q_sub := by
    rw [twoSubspaceBath_inv hP hlam_d hls]
    unfold twoSubspaceBath
    rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec]
  have hinner_za_q : mahalInner G z_a q = (1 / lam_dom) * dotProduct z_a q := by
    rw [mahalInner_symm hGpd z_a q]
    unfold mahalInner
    rw [hGinv_za, dotProduct_smul, smul_eq_mul, dotProduct_comm]
  have hnormsq_za : mahalNormSq G z_a = 1 / lam_dom := by
    unfold mahalNormSq mahalInner
    rw [hGinv_za, dotProduct_smul, smul_eq_mul, hza_unit, mul_one]
  have ha2 : a ^ 2 = dotProduct q_dom q_dom := euclidNorm_sq q_dom
  have hb2 : b ^ 2 = dotProduct q_sub q_sub := euclidNorm_sq q_sub
  have hab1 : a ^ 2 + b ^ 2 = 1 := by
    rw [ha2, hb2, ← isOrthProj_dot_split hP q q, hq]
  have hnormsq_q : mahalNormSq G q = (1 / lam_dom) * (a ^ 2 + κ * b ^ 2) := by
    unfold mahalNormSq mahalInner
    rw [hGinv_q]
    conv_lhs => rw [← isOrthProj_decomp P_dom q]
    rw [add_dotProduct, dotProduct_add, dotProduct_add,
      dotProduct_smul, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      isOrthProj_dot_orth hP q q, dotProduct_comm q_sub q_dom, isOrthProj_dot_orth hP q q,
      ← ha2, ← hb2]
    dsimp only [κ]
    field_simp [hlam_d.ne', hls.ne']
    ring
  have hb_pos : 0 < b := (euclidNorm_pos_iff q_sub).mpr hq_sub
  have hκ_pos : 0 < κ := div_pos hlam_d hls
  have hrad_pos : 0 < a ^ 2 + κ * b ^ 2 := by positivity
  have hcos_eq : mahalCos G z_a q = dotProduct z_a q / Real.sqrt (a ^ 2 + κ * b ^ 2) := by
    unfold mahalCos mahalNorm
    rw [hinner_za_q, hnormsq_za, hnormsq_q,
      Real.sqrt_mul (div_nonneg zero_le_one (le_of_lt hlam_d)),
      ← mul_assoc, ← sq, Real.sq_sqrt (div_nonneg zero_le_one (le_of_lt hlam_d))]
    have hne1 : (1 / lam_dom) ≠ 0 := div_ne_zero one_ne_zero hlam_d.ne'
    have hne2 : Real.sqrt (a ^ 2 + κ * b ^ 2) ≠ 0 := (Real.sqrt_pos.mpr hrad_pos).ne'
    field_simp [hne1, hne2]
  have hnot_collin : ¬ ∃ α : ℝ, 0 < α ∧ z_a = α • q := by
    rintro ⟨α, hα, heq⟩
    have h0 : (1 - P_dom) *ᵥ (α • q) = 0 := by rw [← heq, hza_sub0]
    rw [Matrix.mulVec_smul] at h0
    rcases smul_eq_zero.mp h0 with hα0 | hq0
    · linarith
    · exact hq_sub hq0
  have hlt1 : mahalCos G z_a q < 1 := by
    have hle1 := ((mahal_pullback_and_cs hGpd).2 z_a q hza_ne hq_ne).2.2.1
    have hne1 : mahalCos G z_a q ≠ 1 := fun heq =>
      hnot_collin (((mahal_pullback_and_cs hGpd).2 z_a q hza_ne hq_ne).2.2.2.mp heq)
    exact lt_of_le_of_ne hle1 hne1
  refine ⟨hqq, hcos_eq, hlt1, fun hκ1 => ?_⟩
  have hrew : a ^ 2 + κ * b ^ 2 = 1 + (κ - 1) * b ^ 2 := by linarith
  have hgt1 : 1 < 1 + (κ - 1) * b ^ 2 := by nlinarith [sq_pos_of_pos hb_pos]
  have hsqrt_gt1 : 1 < Real.sqrt (1 + (κ - 1) * b ^ 2) := by
    conv_lhs => rw [← Real.sqrt_one]
    exact Real.sqrt_lt_sqrt zero_le_one hgt1
  have habs_eq : |mahalCos G z_a q| = |dotProduct z_a q| / Real.sqrt (1 + (κ - 1) * b ^ 2) := by
    rw [hcos_eq, hrew, abs_div, abs_of_pos (Real.sqrt_pos.mpr (by linarith))]
  refine ⟨habs_eq, fun hc_ne => ?_⟩
  rw [habs_eq]
  exact div_lt_self (abs_pos.mpr hc_ne) hsqrt_gt1

/-- Sub-dominant anchor mirror-image margin compression under symmetric `G⁻¹` scoring:
`mahalCos G z_s q = (z_s ⬝ᵥ q) / √(b² + a² / κ)`, so for `z_s = unitVec q_sub` the score increases
strictly above `b` for `κ > 1` and compresses the margin `1 - mahalCos` as `O(1/κ)` toward `0`. -/
private lemma twoSubspace_mahalCos_subdominant {D : ℕ} {lam_dom lam_sub : ℝ}
    {P_dom : Matrix (Fin D) (Fin D) ℝ}
    (hP : IsOrthProj P_dom) (hls : 0 < lam_sub) (hlam_d : 0 < lam_dom)
    {q z_s : Fin D → ℝ} (hq : dotProduct q q = 1)
    (hq_dom : P_dom *ᵥ q ≠ 0) (hq_sub : (1 - P_dom) *ᵥ q ≠ 0)
    (hzs_sub : (1 - P_dom) *ᵥ z_s = z_s) (hzs_unit : dotProduct z_s z_s = 1) :
    let G := twoSubspaceBath lam_dom lam_sub P_dom
    let κ := lam_dom / lam_sub
    let a := euclidNorm (P_dom *ᵥ q)
    let b := euclidNorm ((1 - P_dom) *ᵥ q)
    mahalCos G z_s q = dotProduct z_s q / Real.sqrt (b ^ 2 + a ^ 2 / κ) ∧
    mahalCos G z_s q < 1 ∧
    mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q = b / Real.sqrt (b ^ 2 + a ^ 2 / κ) ∧
    0 < 1 - mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q ∧
    1 - mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q ≤ a ^ 2 / (2 * κ * b ^ 2) ∧
    (1 < κ → b < mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q) := by
  dsimp only
  have hPc : IsOrthProj (1 - P_dom) := isOrthProj_compl hP
  have hswap : twoSubspaceBath lam_dom lam_sub P_dom = twoSubspaceBath lam_sub lam_dom (1 - P_dom) := by
    unfold twoSubspaceBath
    rw [sub_sub_cancel, add_comm]
  have hcompl_q : (1 - (1 - P_dom)) *ᵥ q = P_dom *ᵥ q := by rw [sub_sub_cancel]
  have hmain := twoSubspace_mahalCos_distractor hPc hlam_d hls hq (by rwa [hcompl_q]) hzs_sub hzs_unit
  rw [← hswap, hcompl_q] at hmain
  set G := twoSubspaceBath lam_dom lam_sub P_dom
  set κ := lam_dom / lam_sub
  set a := euclidNorm (P_dom *ᵥ q)
  set b := euclidNorm ((1 - P_dom) *ᵥ q)
  have ha_pos : 0 < a := (euclidNorm_pos_iff _).mpr hq_dom
  have hb_pos : 0 < b := (euclidNorm_pos_iff _).mpr hq_sub
  have hκ_pos : 0 < κ := div_pos hlam_d hls
  have hinv_κ : lam_sub / lam_dom = 1 / κ := by dsimp only [κ]; field_simp [hlam_d.ne', hls.ne']
  have hrad_eq : b ^ 2 + (lam_sub / lam_dom) * a ^ 2 = b ^ 2 + a ^ 2 / κ := by
    rw [hinv_κ]; ring
  have hzs_eq : mahalCos G z_s q = dotProduct z_s q / Real.sqrt (b ^ 2 + a ^ 2 / κ) := by
    simpa [G, a, b, hrad_eq] using hmain.2.1
  have hzs_lt1 : mahalCos G z_s q < 1 := by simpa [G] using hmain.2.2.1
  -- Specialize to z_s0 = unitVec q_sub
  set z_s0 := unitVec ((1 - P_dom) *ᵥ q)
  have hzs0_sub : (1 - P_dom) *ᵥ z_s0 = z_s0 := by
    dsimp only [z_s0, unitVec]
    rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec, hPc.2]
  have hzs0_unit : dotProduct z_s0 z_s0 = 1 := by
    rw [← euclidNorm_sq, unitVec_euclidNorm hq_sub]; norm_num
  have hzs0_dot : dotProduct z_s0 q = b := by
    dsimp only [z_s0, unitVec]
    rw [smul_dotProduct, smul_eq_mul]
    have h1 : dotProduct ((1 - P_dom) *ᵥ q) q = dotProduct ((1 - P_dom) *ᵥ q) ((1 - P_dom) *ᵥ q) := by
      calc dotProduct ((1 - P_dom) *ᵥ q) q
          = dotProduct ((1 - P_dom) *ᵥ q) (P_dom *ᵥ q + (1 - P_dom) *ᵥ q) := by rw [isOrthProj_decomp]
        _ = dotProduct ((1 - P_dom) *ᵥ q) ((1 - P_dom) *ᵥ q) := by
            rw [dotProduct_add, dotProduct_comm ((1 - P_dom) *ᵥ q) (P_dom *ᵥ q),
              isOrthProj_dot_orth hP q q, zero_add]
    rw [h1, ← euclidNorm_sq ((1 - P_dom) *ᵥ q)]
    change (1 / b) * b ^ 2 = b
    field_simp [hb_pos.ne']
  have hmain0 := twoSubspace_mahalCos_distractor hPc hlam_d hls hq (by rwa [hcompl_q]) hzs0_sub hzs0_unit
  rw [← hswap, hcompl_q] at hmain0
  have h0_eq : mahalCos G z_s0 q = b / Real.sqrt (b ^ 2 + a ^ 2 / κ) := by
    simpa [G, a, b, hrad_eq, hzs0_dot] using hmain0.2.1
  have h0_lt1 : mahalCos G z_s0 q < 1 := by simpa [G] using hmain0.2.2.1
  -- Exact O(1/κ) margin upper bound: 1 - b / √(b² + a²/κ) ≤ a² / (2 κ b²)
  have hmargin_le : 1 - mahalCos G z_s0 q ≤ a ^ 2 / (2 * κ * b ^ 2) := by
    rw [h0_eq]
    set S := Real.sqrt (b ^ 2 + a ^ 2 / κ)
    have hS_pos : 0 < S := Real.sqrt_pos.mpr (by positivity)
    have hS_sq : S ^ 2 = b ^ 2 + a ^ 2 / κ := Real.sq_sqrt (by positivity)
    have hS_ge_b : b ≤ S := by
      rw [← Real.sqrt_sq (le_of_lt hb_pos)]
      exact Real.sqrt_le_sqrt (by linarith [div_nonneg (sq_nonneg a) (le_of_lt hκ_pos)])
    have hident : 1 - b / S = (a ^ 2 / κ) / (S * (S + b)) := by
      have hne1 : S ≠ 0 := hS_pos.ne'
      have hne2 : S + b ≠ 0 := (by linarith : 0 < S + b).ne'
      have hS_sq_k : κ * S ^ 2 = κ * b ^ 2 + a ^ 2 := by
        rw [hS_sq]
        field_simp [hκ_pos.ne']
      field_simp [hne1, hne2, hκ_pos.ne']
      nlinarith [hS_sq_k]
    rw [hident]
    have hden_ge : 2 * b ^ 2 ≤ S * (S + b) := by nlinarith
    have hdiv : (a ^ 2 / κ) / (S * (S + b)) ≤ (a ^ 2 / κ) / (2 * b ^ 2) :=
      div_le_div_of_nonneg_left (div_nonneg (sq_nonneg a) (le_of_lt hκ_pos))
        (by positivity) hden_ge
    have hrew : (a ^ 2 / κ) / (2 * b ^ 2) = a ^ 2 / (2 * κ * b ^ 2) := by
      field_simp [hκ_pos.ne', hb_pos.ne']
    linarith
  have hgt_b : 1 < κ → b < mahalCos G z_s0 q := by
    intro hκ1
    rw [h0_eq]
    have hab1 : a ^ 2 + b ^ 2 = 1 := by
      rw [euclidNorm_sq, euclidNorm_sq, ← isOrthProj_dot_split hP q q, hq]
    have hlt1 : b ^ 2 + a ^ 2 / κ < 1 := by
      have : a ^ 2 / κ < a ^ 2 := div_lt_self (sq_pos_of_pos ha_pos) hκ1
      linarith
    have hsqrt_lt1 : Real.sqrt (b ^ 2 + a ^ 2 / κ) < 1 := by
      conv_rhs => rw [← Real.sqrt_one]
      exact Real.sqrt_lt_sqrt (by positivity) hlt1
    have hS_pos : 0 < Real.sqrt (b ^ 2 + a ^ 2 / κ) := Real.sqrt_pos.mpr (by positivity)
    exact (lt_div_iff₀ hS_pos).mpr (by nlinarith)
  exact ⟨hzs_eq, hzs_lt1, h0_eq, sub_pos.mpr h0_lt1, hmargin_le, hgt_b⟩

/-- **THEOREM 1 (ASYMMETRIC WHITENING METRIC COLLAPSE & SYMMETRIC MAHALANOBIS RESCUE).**
Establishes the exact mathematical mechanism behind retrieval collapse under asymmetric one-sided
whitening (both precision `G⁻¹` and square-root `G^{-1/2}`) against unwhitened queries `q` and frozen
dominant-subspace bath anchors `z_a`, and characterizes the symmetric `G⁻¹` / `G^{-1/2}` Mahalanobis
metric rescue together with its sub-dominant margin trade-off and hub-suppression bridge:
1. **(a) Causal Gram-sum realization, asymmetric `G⁻¹` & `G^{-1/2}` dominant collapse, and sharp
   pairwise & dominant-vocabulary rank-inversion thresholds:**
   - **(a1) Causal Gram-sum realization:** any `r ≥ 1` orthonormal bath modes repeated `n_dom`
     times yield `CausalBurgSM.causalGramSum = twoSubspaceBath (n_dom + ε) ε P_dom`; whenever `0 < ε`,
     the bath is `PosDef` with condition number `(n_dom + ε) / ε = 1 + n_dom / ε ≥ 1`;
   - **(a2) Asymptotic dominant orthogonality (independent of fixed `lam_dom`):** for any
     `IsOrthProj P_dom`, `0 < lam_sub`, and `h_sub ≠ 0`, BOTH `asymWhitenedVec` (`G⁻¹`) and
     `asymSqrtWhitenedVec` (`G^{-1/2}`) send `⟨·, q_dom⟩ → 0` as `lam_dom → ∞`;
   - **(a3) Finite-`κ` spectral inverse, square root, `O(1/κ)` / `O(1/√κ)` bounds, and sharp
     pairwise & dominant-vocabulary rank-inversion thresholds at 100% noise-free pull `h = q`:**
     for every `0 < lam_dom, 0 < lam_sub`: `G.PosDef`, exact `G⁻¹`, symmetric `PosDef` inverse square
     root `W = twoSubspaceInvSqrt` (`W * W = G⁻¹`), exact `asymSqrtWhitenedVec = asymWhitenedVec(√lam_dom, √lam_sub)`,
     exact closed-form scores and finite-`κ` upper bounds (`O(1/κ)` for `G⁻¹`, `O(1/√κ)` for `G^{-1/2}`);
     and for unit `q` (`a, b > 0`), naive unwhitened `unitVec q = q` is the strict global maximum over
     ALL unit vectors, `⟨u_asym, q⟩ ≤ 1` with `< 1 ↔ κ ≠ 1` for ALL `κ > 0`, and for any frozen
     dominant unit anchor `z_a` (`c = z_a ⬝ᵥ q`) the **unified sharp pairwise criteria** hold for ALL `κ > 0`:
     `⟨u_asym, q⟩ < c ↔ b < c ∧ rankInversionKappaCrit a b c < κ` (`1 < κ_crit` when `b < c`, equal to
     `2 a²/(a²-b²)` for `z_a = unitVec q_dom` when `b < a`) and
     `⟨u_sqrt, q⟩ < c ↔ b < c ∧ (rankInversionKappaCrit a b c)^2 < κ`;
     plus the exact finite dominant-vocabulary `V ⊆ range(P_dom)` top-1 (`≤`) characterization!
2. **(b) Exact symmetric `G⁻¹` / `G^{-1/2}` metric rescue, sub-dominant trade-off & hub-suppression bridge:**
   - **(b1) Universal `G.PosDef` symmetric pullback & sharp Cauchy–Schwarz:** EVERY `G.PosDef`
     admits a symmetric `PosDef` inverse square root `W` (`W * W = G⁻¹`); for ANY factor `W` with
     `Wᵀ * W = G⁻¹` and ALL `x, y`, `unitCos (W *ᵥ x) (W *ᵥ y) = mahalCos G x y` unconditionally;
     for nonzero `x, y`, `-1 ≤ mahalCos G x y ≤ 1` with `mahalCos G x y = 1 ↔ ∃ α > 0, x = α • y`,
     so `h = α • q` (`α > 0`) achieves exact global maximum `1 > mahalCos G z_a q` against every
     non-collinear anchor `z_a` (metric compatibility holds for every `G.PosDef`, including `G = 1`);
   - **(b2) Two-subspace dominant suppression AND mirror-image sub-dominant margin compression:**
     for ALL `lam_dom, lam_sub > 0`, dominant anchor `mahalCos G z_a q = c / √(a² + κ b²) < 1 = mahalCos G q q`,
     with `|mahalCos G z_a q| = |c| / √(1 + (κ - 1) b²) < |c|` when `1 < κ` and `c ≠ 0`, tending to `0`
     as `lam_dom → ∞`; simultaneously, sub-dominant anchor `z_s` has `mahalCos G z_s q = (z_s ⬝ᵥ q) / √(b² + a² / κ)`,
     so `z_s = unitVec q_sub` rises strictly above `b` for `1 < κ` and tends to `1` as `lam_dom → ∞`
     with margin compressed as `0 < 1 - mahalCos G (unitVec q_sub) q ≤ a² / (2 κ b²)`;
   - **(b3) Majority-hub suppression bridge:** on `twoClusterBathCov ε N_maj N_min u_maj u_min`,
     `whitenedClusterScore G N u q = N * mahalInner G u q`, carrying the exact minority cluster recovery
     `↔` and universal-in-`N_maj` criteria from `inverse_bath_covariance_whitening_hub_suppression`,
     and at `ρ = 0` proving `mahalCos G u_min u_min = 1`, `mahalCos G u_maj u_min = 0`, and balanced-query
     prototype cosine ratio `√((N_min + ε) / (N_maj + ε)) < 1` whenever `N_min < N_maj` (contrasted
     explicitly against cluster-summed `N_maj / (N_maj + ε) > N_min / (N_min + ε)`). -/
theorem asymmetric_whitening_metric_collapse_and_symmetric_rescue :
    -- (a) Asymmetric whitening (G⁻¹ and G^{-1/2}) collapse & sharp rank-inversion thresholds
    ((∀ {D r : ℕ} (hr : 0 < r) (v : Fin r → Fin D → ℝ),
        (∀ i j : Fin r, dotProduct (v i) (v j) = if i = j then 1 else 0) →
        ∀ (n_dom : ℕ) (ε : ℝ),
          let P_dom := ∑ i : Fin r, Matrix.vecMulVec (v i) (v i)
          IsOrthProj P_dom ∧
          causalGramSum ε (fun τ => v ⟨τ % r, Nat.mod_lt τ hr⟩) (r * n_dom)
            = twoSubspaceBath ((n_dom : ℝ) + ε) ε P_dom ∧
          (0 < ε →
            (twoSubspaceBath ((n_dom : ℝ) + ε) ε P_dom).PosDef ∧
            ((n_dom : ℝ) + ε) / ε = 1 + (n_dom : ℝ) / ε ∧
            1 ≤ ((n_dom : ℝ) + ε) / ε)) ∧
     (∀ {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        ∀ {lam_sub : ℝ}, 0 < lam_sub →
        ∀ (q h : Fin D → ℝ), (1 - P_dom) *ᵥ h ≠ 0 →
          Filter.Tendsto
            (fun lam_d : ℝ => dotProduct (asymWhitenedVec (twoSubspaceBath lam_d lam_sub P_dom) h) (P_dom *ᵥ q))
            Filter.atTop (nhds 0) ∧
          Filter.Tendsto
            (fun lam_d : ℝ => dotProduct (asymSqrtWhitenedVec lam_d lam_sub P_dom h) (P_dom *ᵥ q))
            Filter.atTop (nhds 0)) ∧
     (∀ {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        ∀ {lam_dom lam_sub : ℝ}, 0 < lam_dom → 0 < lam_sub →
        let G := twoSubspaceBath lam_dom lam_sub P_dom
        let W := twoSubspaceInvSqrt lam_dom lam_sub P_dom
        let κ := lam_dom / lam_sub
        G.PosDef ∧
        G⁻¹ = twoSubspaceBath (1 / lam_dom) (1 / lam_sub) P_dom ∧
        Wᵀ = W ∧ W.PosDef ∧ W * W = G⁻¹ ∧
        (∀ (q h : Fin D → ℝ), (1 - P_dom) *ᵥ h ≠ 0 →
          let q_dom := P_dom *ᵥ q
          let q_sub := (1 - P_dom) *ᵥ q
          let h_dom := P_dom *ᵥ h
          let h_sub := (1 - P_dom) *ᵥ h
          let u_asym := asymWhitenedVec G h
          let u_sqrt := asymSqrtWhitenedVec lam_dom lam_sub P_dom h
          euclidNorm u_asym = 1 ∧
          dotProduct u_asym q_dom
            = dotProduct h_dom q_dom
                / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) ∧
          dotProduct u_asym q
            = (dotProduct h_dom q_dom + κ * dotProduct h_sub q_sub)
                / Real.sqrt (dotProduct h_dom h_dom + κ ^ 2 * dotProduct h_sub h_sub) ∧
          |dotProduct u_asym q_dom|
            ≤ (euclidNorm h_dom / euclidNorm h_sub) * (1 / κ) * euclidNorm q_dom ∧
          u_sqrt = asymWhitenedVec (twoSubspaceBath (Real.sqrt lam_dom) (Real.sqrt lam_sub) P_dom) h ∧
          |dotProduct u_sqrt q_dom|
            ≤ (euclidNorm h_dom / euclidNorm h_sub) * (1 / Real.sqrt κ) * euclidNorm q_dom) ∧
        (∀ (q : Fin D → ℝ),
          dotProduct q q = 1 → P_dom *ᵥ q ≠ 0 → (1 - P_dom) *ᵥ q ≠ 0 →
          let a := euclidNorm (P_dom *ᵥ q)
          let b := euclidNorm ((1 - P_dom) *ᵥ q)
          a < 1 ∧
          unitVec q = q ∧
          dotProduct (unitVec q) q = 1 ∧
          (∀ z : Fin D → ℝ, dotProduct z z = 1 →
            dotProduct z q ≤ dotProduct (unitVec q) q ∧
            (z ≠ q → dotProduct z q < dotProduct (unitVec q) q)) ∧
          dotProduct (asymWhitenedVec G q) q
            = (a ^ 2 + κ * b ^ 2) / Real.sqrt (a ^ 2 + κ ^ 2 * b ^ 2) ∧
          dotProduct (asymWhitenedVec G q) q ≤ 1 ∧
          (dotProduct (asymWhitenedVec G q) q < 1 ↔ κ ≠ 1) ∧
          (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
            let c := dotProduct z_a q
            c = dotProduct z_a (P_dom *ᵥ q) ∧
            |c| ≤ a ∧
            dotProduct z_a q < dotProduct (unitVec q) q ∧
            (dotProduct (asymWhitenedVec G q) q < c ↔
              b < c ∧ rankInversionKappaCrit a b c < κ) ∧
            (dotProduct (asymSqrtWhitenedVec lam_dom lam_sub P_dom q) q < c ↔
              b < c ∧ (rankInversionKappaCrit a b c) ^ 2 < κ) ∧
            (b < c → 1 < rankInversionKappaCrit a b c) ∧
            (b < c → rankInversionKappaCrit a b c < κ →
              dotProduct (asymWhitenedVec G q) q < c ∧ c < dotProduct (unitVec q) q)) ∧
          (b < a →
            rankInversionKappaCrit a b a = 2 * a ^ 2 / (a ^ 2 - b ^ 2) ∧
            (dotProduct (asymWhitenedVec G q) q < dotProduct (unitVec (P_dom *ᵥ q)) q ↔
              2 * a ^ 2 / (a ^ 2 - b ^ 2) < κ) ∧
            (dotProduct (asymSqrtWhitenedVec lam_dom lam_sub P_dom q) q
                < dotProduct (unitVec (P_dom *ᵥ q)) q ↔
              (2 * a ^ 2 / (a ^ 2 - b ^ 2)) ^ 2 < κ)) ∧
          (∀ V : Finset (Fin D → ℝ),
            (∀ z ∈ V, P_dom *ᵥ z = z ∧ dotProduct z z = 1) →
            ((∀ z ∈ V, dotProduct z q ≤ dotProduct (asymWhitenedVec G q) q) ↔
              (∀ z ∈ V, ¬ (b < dotProduct z q ∧ rankInversionKappaCrit a b (dotProduct z q) < κ))))))) ∧
    -- (b) Exact symmetric G⁻¹ / G^{-1/2} metric rescue, sub-dominant trade-off & hub suppression
    ((∀ {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ), G.PosDef →
        (∃ W : Matrix (Fin D) (Fin D) ℝ, Wᵀ = W ∧ W.PosDef ∧ W * W = G⁻¹) ∧
        (∀ (W : Matrix (Fin D) (Fin D) ℝ), Wᵀ * W = G⁻¹ →
          ∀ (x y : Fin D → ℝ),
            dotProduct (W *ᵥ x) (W *ᵥ y) = mahalInner G x y ∧
            euclidNorm (W *ᵥ x) = mahalNorm G x ∧
            unitCos (W *ᵥ x) (W *ᵥ y) = mahalCos G x y) ∧
        (∀ (x y : Fin D → ℝ), x ≠ 0 → y ≠ 0 →
          0 < mahalNorm G x ∧
          -1 ≤ mahalCos G x y ∧
          mahalCos G x y ≤ 1 ∧
          (mahalCos G x y = 1 ↔ ∃ α : ℝ, 0 < α ∧ x = α • y) ∧
          (∀ α : ℝ, 0 < α → mahalCos G (α • y) y = 1) ∧
          ((∀ α : ℝ, 0 < α → x ≠ α • y) → mahalCos G x y < mahalCos G y y))) ∧
     (∀ {D : ℕ} {P_dom : Matrix (Fin D) (Fin D) ℝ}, IsOrthProj P_dom →
        ∀ {lam_sub : ℝ}, 0 < lam_sub →
        ∀ (q : Fin D → ℝ), dotProduct q q = 1 → P_dom *ᵥ q ≠ 0 → (1 - P_dom) *ᵥ q ≠ 0 →
        let a := euclidNorm (P_dom *ᵥ q)
        let b := euclidNorm ((1 - P_dom) *ᵥ q)
        (∀ {lam_dom : ℝ}, 0 < lam_dom →
          let G := twoSubspaceBath lam_dom lam_sub P_dom
          let W := twoSubspaceInvSqrt lam_dom lam_sub P_dom
          let κ := lam_dom / lam_sub
          unitCos (W *ᵥ q) (W *ᵥ q) = 1 ∧
          mahalCos G q q = 1 ∧
          (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
            unitCos (W *ᵥ z_a) (W *ᵥ q) = mahalCos G z_a q ∧
            mahalCos G z_a q = dotProduct z_a q / Real.sqrt (a ^ 2 + κ * b ^ 2) ∧
            mahalCos G z_a q < mahalCos G q q ∧
            (lam_sub < lam_dom →
              |mahalCos G z_a q| = |dotProduct z_a q| / Real.sqrt (1 + (κ - 1) * b ^ 2) ∧
              (dotProduct z_a q ≠ 0 → |mahalCos G z_a q| < |dotProduct z_a q|))) ∧
          (∀ z_s : Fin D → ℝ, (1 - P_dom) *ᵥ z_s = z_s → dotProduct z_s z_s = 1 →
            mahalCos G z_s q = dotProduct z_s q / Real.sqrt (b ^ 2 + a ^ 2 / κ) ∧
            mahalCos G z_s q < mahalCos G q q) ∧
          mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q = b / Real.sqrt (b ^ 2 + a ^ 2 / κ) ∧
          0 < 1 - mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q ∧
          1 - mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q ≤ a ^ 2 / (2 * κ * b ^ 2) ∧
          (lam_sub < lam_dom → b < mahalCos G (unitVec ((1 - P_dom) *ᵥ q)) q)) ∧
        (∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
          Filter.Tendsto
            (fun lam_d : ℝ => mahalCos (twoSubspaceBath lam_d lam_sub P_dom) z_a q)
            Filter.atTop (nhds 0)) ∧
        Filter.Tendsto
          (fun lam_d : ℝ => mahalCos (twoSubspaceBath lam_d lam_sub P_dom) (unitVec ((1 - P_dom) *ᵥ q)) q)
          Filter.atTop (nhds 1)) ∧
     (∀ {D : ℕ} (ε N_maj N_min : ℝ), 0 < ε → 0 < N_maj → 0 < N_min →
        ∀ (u_maj u_min : Fin D → ℝ),
          dotProduct u_maj u_maj = 1 → dotProduct u_min u_min = 1 →
          let ρ := dotProduct u_maj u_min
          let G := twoClusterBathCov ε N_maj N_min u_maj u_min
          G.PosDef ∧
          (∀ (N : ℝ) (u q : Fin D → ℝ), whitenedClusterScore G N u q = N * mahalInner G u q) ∧
          (whitenedClusterScore G N_maj u_maj u_min < whitenedClusterScore G N_min u_min u_min ↔
            N_maj * (ε * ρ - N_min * (1 - ρ ^ 2)) < ε * N_min) ∧
          ((∀ N_maj' : ℝ, 0 < N_maj' →
              let G' := twoClusterBathCov ε N_maj' N_min u_maj u_min
              whitenedClusterScore G' N_maj' u_maj u_min
                < whitenedClusterScore G' N_min u_min u_min) ↔
            ε * ρ ≤ N_min * (1 - ρ ^ 2)) ∧
          (ρ = 0 →
            mahalCos G u_min u_min = 1 ∧
            mahalCos G u_maj u_min = 0 ∧
            mahalCos G u_maj (u_maj + u_min) / mahalCos G u_min (u_maj + u_min)
              = Real.sqrt ((N_min + ε) / (N_maj + ε)) ∧
            (N_min < N_maj →
              mahalCos G u_maj (u_maj + u_min) / mahalCos G u_min (u_maj + u_min) < 1 ∧
              whitenedClusterScore G N_min u_min (u_maj + u_min)
                < whitenedClusterScore G N_maj u_maj (u_maj + u_min))))) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · -- (a1) Causal Gram-sum realization of two-subspace bath
    intro D r hr v hv n_dom ε
    have hP : IsOrthProj (∑ i : Fin r, Matrix.vecMulVec (v i) (v i)) := orthonormal_proj_isOrthProj v hv
    refine ⟨hP, causalGramSum_orthonormal_eq_twoSubspaceBath hr v n_dom ε, fun hε => ?_⟩
    have hld : 0 < (n_dom : ℝ) + ε := by positivity
    have hratio : ((n_dom : ℝ) + ε) / ε = 1 + (n_dom : ℝ) / ε := by
      field_simp [hε.ne']
      ring
    refine ⟨twoSubspaceBath_posDef hP hld hε, hratio, ?_⟩
    rw [hratio]
    linarith [div_nonneg (Nat.cast_nonneg (α := ℝ) n_dom) (le_of_lt hε)]
  · -- (a2) Asymptotic dominant orthogonality for both G⁻¹ and G^{-1/2}
    intro D P_dom hP lam_sub hls q h hh_sub
    exact ⟨asymWhitenedVec_dom_tendsto_zero hP hls q h hh_sub,
      asymSqrtWhitenedVec_dom_tendsto_zero hP hls q h hh_sub⟩
  · -- (a3) Two-subspace spectral bath, exact asymmetric G⁻¹ & G^{-1/2} scores & sharp thresholds
    intro D P_dom hP lam_dom lam_sub hlam_d hls
    dsimp only
    have hGpd := twoSubspaceBath_posDef hP hlam_d hls
    have hGinv := twoSubspaceBath_inv hP hlam_d hls
    have hW := twoSubspaceInvSqrt_spec hP hlam_d hls
    have hκ_pos : 0 < lam_dom / lam_sub := div_pos hlam_d hls
    have hsqrt_κ : Real.sqrt lam_dom / Real.sqrt lam_sub = Real.sqrt (lam_dom / lam_sub) :=
      (Real.sqrt_div (le_of_lt hlam_d) lam_sub).symm
    refine ⟨hGpd, hGinv, hW.1, hW.2.1, hW.2.2, ?_, ?_⟩
    · intro q h hh_sub
      have hex := asymWhitenedVec_twoSubspace_exact hP hlam_d hls q h hh_sub
      have hsq_eq := asymSqrtWhitenedVec_eq_asymWhitenedVec hP hlam_d hls h
      have hsq_bd := (asymWhitenedVec_twoSubspace_exact hP (Real.sqrt_pos.mpr hlam_d)
        (Real.sqrt_pos.mpr hls) q h hh_sub).2.2.2
      rw [← hsq_eq, hsqrt_κ] at hsq_bd
      exact ⟨hex.1, hex.2.1, hex.2.2.1, hex.2.2.2, hsq_eq, hsq_bd⟩
    · intro q hq hq_dom hq_sub
      set a := euclidNorm (P_dom *ᵥ q)
      set b := euclidNorm ((1 - P_dom) *ᵥ q)
      have ha_pos : 0 < a := (euclidNorm_pos_iff _).mpr hq_dom
      have hb_pos : 0 < b := (euclidNorm_pos_iff _).mpr hq_sub
      have hab1 : a ^ 2 + b ^ 2 = 1 := by
        rw [euclidNorm_sq, euclidNorm_sq, ← isOrthProj_dot_split hP q q, hq]
      have ha_lt1 : a < 1 := by
        have : a ^ 2 < 1 := by nlinarith [sq_pos_of_pos hb_pos]
        nlinarith
      have hnaive_eq : unitVec q = q := unitVec_of_unit hq
      have hnaive_score : dotProduct (unitVec q) q = 1 := by rw [hnaive_eq, hq]
      have hasym_q : dotProduct (asymWhitenedVec (twoSubspaceBath lam_dom lam_sub P_dom) q) q
          = (a ^ 2 + (lam_dom / lam_sub) * b ^ 2) / Real.sqrt (a ^ 2 + (lam_dom / lam_sub) ^ 2 * b ^ 2) := by
        have hex := (asymWhitenedVec_twoSubspace_exact hP hlam_d hls q q hq_sub).2.2.1
        rw [hex, ← euclidNorm_sq (P_dom *ᵥ q), ← euclidNorm_sq ((1 - P_dom) *ᵥ q)]
      have hsqrt_q : dotProduct (asymSqrtWhitenedVec lam_dom lam_sub P_dom q) q
          = (a ^ 2 + Real.sqrt (lam_dom / lam_sub) * b ^ 2)
              / Real.sqrt (a ^ 2 + Real.sqrt (lam_dom / lam_sub) ^ 2 * b ^ 2) := by
        rw [asymSqrtWhitenedVec_eq_asymWhitenedVec hP hlam_d hls q]
        have hex := (asymWhitenedVec_twoSubspace_exact hP (Real.sqrt_pos.mpr hlam_d)
          (Real.sqrt_pos.mpr hls) q q hq_sub).2.2.1
        rw [hex, hsqrt_κ, ← euclidNorm_sq (P_dom *ᵥ q), ← euclidNorm_sq ((1 - P_dom) *ᵥ q)]
      have hthr0 := rankInversion_exact_threshold ha_pos hb_pos hab1 (by rw [abs_zero]; exact le_of_lt ha_pos) hκ_pos
      have hza_all : ∀ z_a : Fin D → ℝ, P_dom *ᵥ z_a = z_a → dotProduct z_a z_a = 1 →
          let c := dotProduct z_a q
          c = dotProduct z_a (P_dom *ᵥ q) ∧
          |c| ≤ a ∧
          dotProduct z_a q < dotProduct (unitVec q) q ∧
          (dotProduct (asymWhitenedVec (twoSubspaceBath lam_dom lam_sub P_dom) q) q < c ↔
            b < c ∧ rankInversionKappaCrit a b c < lam_dom / lam_sub) ∧
          (dotProduct (asymSqrtWhitenedVec lam_dom lam_sub P_dom q) q < c ↔
            b < c ∧ (rankInversionKappaCrit a b c) ^ 2 < lam_dom / lam_sub) ∧
          (b < c → 1 < rankInversionKappaCrit a b c) ∧
          (b < c → rankInversionKappaCrit a b c < lam_dom / lam_sub →
            dotProduct (asymWhitenedVec (twoSubspaceBath lam_dom lam_sub P_dom) q) q < c ∧
            c < dotProduct (unitVec q) q) := by
        intro z_a hza_dom hza_unit
        dsimp only
        set c := dotProduct z_a q
        have hc_eq : c = dotProduct z_a (P_dom *ᵥ q) := by
          dsimp only [c]
          conv_lhs => rw [← hza_dom]
          calc dotProduct (P_dom *ᵥ z_a) q
              = dotProduct z_a (P_domᵀ *ᵥ q) := (dotProduct_mulVec_transpose_left P_dom z_a q).symm
            _ = dotProduct z_a (P_dom *ᵥ q) := by rw [hP.1]
        have hca : |c| ≤ a := by
          rw [hc_eq]
          have hcs := abs_dotProduct_le_euclidNorm_mul z_a (P_dom *ᵥ q)
          have hza_norm : euclidNorm z_a = 1 := by unfold euclidNorm; rw [hza_unit, Real.sqrt_one]
          rw [hza_norm, one_mul] at hcs
          exact hcs
        have hc_lt1 : dotProduct z_a q < dotProduct (unitVec q) q := by
          rw [hnaive_score]
          have : c ≤ a := le_of_abs_le hca
          linarith
        have hthr := rankInversion_exact_threshold ha_pos hb_pos hab1 hca hκ_pos
        have hthr_sq := rankInversion_exact_threshold ha_pos hb_pos hab1 hca (Real.sqrt_pos.mpr hκ_pos)
        have hiff_sqrt : dotProduct (asymSqrtWhitenedVec lam_dom lam_sub P_dom q) q < c ↔
            b < c ∧ (rankInversionKappaCrit a b c) ^ 2 < lam_dom / lam_sub := by
          rw [hsqrt_q, hthr_sq.2.2.1]
          constructor
          · rintro ⟨hbc, hlt⟩
            have hkc_pos : 0 < rankInversionKappaCrit a b c := lt_trans zero_lt_one (hthr.2.2.2.1 hbc)
            refine ⟨hbc, ?_⟩
            have hsq := (sq_lt_sq₀ (le_of_lt hkc_pos) (Real.sqrt_nonneg _)).mpr hlt
            rwa [Real.sq_sqrt (le_of_lt hκ_pos)] at hsq
          · rintro ⟨hbc, hlt⟩
            have hkc_pos : 0 < rankInversionKappaCrit a b c := lt_trans zero_lt_one (hthr.2.2.2.1 hbc)
            refine ⟨hbc, ?_⟩
            rw [← Real.sq_sqrt (le_of_lt hκ_pos)] at hlt
            exact (sq_lt_sq₀ (le_of_lt hkc_pos) (Real.sqrt_nonneg _)).mp hlt
        refine ⟨hc_eq, hca, hc_lt1, by rw [hasym_q]; exact hthr.2.2.1, hiff_sqrt, hthr.2.2.2.1,
          fun hbc hgt => ⟨by rw [hasym_q]; exact hthr.2.2.1.mpr ⟨hbc, hgt⟩, hc_lt1⟩⟩
      refine ⟨ha_lt1, hnaive_eq, hnaive_score,
        fun z hz => by rw [hnaive_score]; exact dotProduct_unit_le_one_and_strict hq hz,
        hasym_q, by rw [hasym_q]; exact hthr0.1, by rw [hasym_q]; exact hthr0.2.1,
        hza_all, ?_, ?_⟩
      · intro hba
        have hcrit_a := hthr0.2.2.2.2 hba
        have hunit_dom_proj : P_dom *ᵥ unitVec (P_dom *ᵥ q) = unitVec (P_dom *ᵥ q) := by
          unfold unitVec; rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec, hP.2]
        have hunit_dom_unit : dotProduct (unitVec (P_dom *ᵥ q)) (unitVec (P_dom *ᵥ q)) = 1 := by
          rw [← euclidNorm_sq, unitVec_euclidNorm hq_dom]; norm_num
        have hunit_dom_eq : dotProduct (unitVec (P_dom *ᵥ q)) q = a := by
          unfold unitVec
          rw [smul_dotProduct, smul_eq_mul]
          have h1 : dotProduct (P_dom *ᵥ q) q = dotProduct (P_dom *ᵥ q) (P_dom *ᵥ q) := by
            calc dotProduct (P_dom *ᵥ q) q
                = dotProduct (P_dom *ᵥ q) (P_dom *ᵥ q + (1 - P_dom) *ᵥ q) := by rw [isOrthProj_decomp]
              _ = dotProduct (P_dom *ᵥ q) (P_dom *ᵥ q) := by
                  rw [dotProduct_add, isOrthProj_dot_orth hP q q, add_zero]
          rw [h1, ← euclidNorm_sq (P_dom *ᵥ q)]
          change (1 / a) * a ^ 2 = a
          field_simp [ha_pos.ne']
        have hza_dom := hza_all (unitVec (P_dom *ᵥ q)) hunit_dom_proj hunit_dom_unit
        rw [hunit_dom_eq] at hza_dom
        dsimp only at hza_dom
        rw [hcrit_a] at hza_dom
        refine ⟨hcrit_a, ?_, ?_⟩
        · rw [hunit_dom_eq, hza_dom.2.2.2.1]; exact ⟨fun h => h.2, fun h => ⟨hba, h⟩⟩
        · rw [hunit_dom_eq, hza_dom.2.2.2.2.1]; exact ⟨fun h => h.2, fun h => ⟨hba, h⟩⟩
      · intro V hV
        constructor
        · intro htop z hz
          have hle := htop z hz
          have hiff := (hza_all z (hV z hz).1 (hV z hz).2).2.2.2.1
          intro hbad
          have hlt := hiff.mpr hbad
          linarith
        · intro hno z hz
          have hiff := (hza_all z (hV z hz).1 (hV z hz).2).2.2.2.1
          by_contra hgt
          push Not at hgt
          exact hno z hz (hiff.mp hgt)
  · -- (b1) Universal G.PosDef symmetric pullback & Cauchy-Schwarz global optimality
    intro D G hG
    have hpull_cs := mahal_pullback_and_cs hG
    refine ⟨posDef_exists_symm_posDef_sqrt hG.inv, hpull_cs.1, fun x y hx hy => ?_⟩
    have hcs := hpull_cs.2 x y hx hy
    refine ⟨hcs.1, hcs.2.1, hcs.2.2.1, hcs.2.2.2, fun α hα => ?_, fun hnc => ?_⟩
    · have hαy_ne : α • y ≠ 0 := smul_ne_zero hα.ne' hy
      exact (hpull_cs.2 (α • y) y hαy_ne hy).2.2.2.mpr ⟨α, hα, rfl⟩
    · have hyy : mahalCos G y y = 1 :=
        (hpull_cs.2 y y hy hy).2.2.2.mpr ⟨1, one_pos, by simp⟩
      rw [hyy]
      have hne1 : mahalCos G x y ≠ 1 := fun heq => by
        obtain ⟨α, hα, hxe⟩ := hcs.2.2.2.mp heq
        exact hnc α hα hxe
      exact lt_of_le_of_ne hcs.2.2.1 hne1
  · -- (b2) Two-subspace dominant suppression AND sub-dominant margin compression
    intro D P_dom hP lam_sub hls q hq hq_dom hq_sub
    set a := euclidNorm (P_dom *ᵥ q)
    set b := euclidNorm ((1 - P_dom) *ᵥ q)
    have ha_pos : 0 < a := (euclidNorm_pos_iff _).mpr hq_dom
    have hb_pos : 0 < b := (euclidNorm_pos_iff _).mpr hq_sub
    have hPc : IsOrthProj (1 - P_dom) := isOrthProj_compl hP
    set z_s0 := unitVec ((1 - P_dom) *ᵥ q)
    have hzs0_sub : (1 - P_dom) *ᵥ z_s0 = z_s0 := by
      dsimp only [z_s0, unitVec]; rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec, hPc.2]
    have hzs0_unit : dotProduct z_s0 z_s0 = 1 := by
      rw [← euclidNorm_sq, unitVec_euclidNorm hq_sub]; norm_num
    refine ⟨?_, ?_, ?_⟩
    · intro lam_dom hlam_d
      dsimp only
      have hGpd := twoSubspaceBath_posDef hP hlam_d hls
      have hW := twoSubspaceInvSqrt_spec hP hlam_d hls
      have hWtW : (twoSubspaceInvSqrt lam_dom lam_sub P_dom)ᵀ * twoSubspaceInvSqrt lam_dom lam_sub P_dom
          = (twoSubspaceBath lam_dom lam_sub P_dom)⁻¹ := by rw [hW.1, hW.2.2]
      have hq_ne : q ≠ 0 := by intro h0; rw [h0, dotProduct_zero] at hq; norm_num at hq
      have hpull := (mahal_pullback_and_cs hGpd).1 _ hWtW
      have hqq : mahalCos (twoSubspaceBath lam_dom lam_sub P_dom) q q = 1 :=
        ((mahal_pullback_and_cs hGpd).2 q q hq_ne hq_ne).2.2.2.mpr ⟨1, one_pos, by simp⟩
      have hsub0 := twoSubspace_mahalCos_subdominant hP hls hlam_d hq hq_dom hq_sub hzs0_sub hzs0_unit
      refine ⟨by rw [(hpull q q).2.2, hqq], hqq, ?_, ?_,
        hsub0.2.2.1, hsub0.2.2.2.1, hsub0.2.2.2.2.1,
        fun hlt => hsub0.2.2.2.2.2 ((one_lt_div hls).mpr hlt)⟩
      · intro z_a hza_dom hza_unit
        have hdist := twoSubspace_mahalCos_distractor hP hls hlam_d hq hq_sub hza_dom hza_unit
        refine ⟨(hpull z_a q).2.2, hdist.2.1, by rw [hqq]; exact hdist.2.2.1,
          fun hlt => hdist.2.2.2 ((one_lt_div hls).mpr hlt)⟩
      · intro z_s hzs_sub hzs_unit
        have hsub := twoSubspace_mahalCos_subdominant hP hls hlam_d hq hq_dom hq_sub hzs_sub hzs_unit
        exact ⟨hsub.1, by rw [hqq]; exact hsub.2.1⟩
    · -- Dominant anchor tends to 0 as lam_dom -> ∞
      intro z_a hza_dom hza_unit
      set C : ℝ := |dotProduct z_a q| * Real.sqrt lam_sub / b
      have ht_sqrt : Filter.Tendsto (fun lam_d : ℝ => C * (Real.sqrt lam_d)⁻¹) Filter.atTop (nhds 0) := by
        have h2 : Filter.Tendsto (fun lam_d : ℝ => (Real.sqrt lam_d)⁻¹) Filter.atTop (nhds 0) :=
          tendsto_inv_atTop_zero.comp tendsto_sqrt_atTop
        simpa [mul_zero] using h2.const_mul C
      have ht_neg : Filter.Tendsto (fun lam_d : ℝ => -(C * (Real.sqrt lam_d)⁻¹)) Filter.atTop (nhds 0) := by
        simpa using ht_sqrt.neg
      have habs_ev : ∀ lam_d : ℝ, 0 < lam_d →
          |mahalCos (twoSubspaceBath lam_d lam_sub P_dom) z_a q| ≤ C * (Real.sqrt lam_d)⁻¹ := by
        intro lam_d hlam_d'
        have hd' := (twoSubspace_mahalCos_distractor hP hls hlam_d' hq hq_sub hza_dom hza_unit).2.1
        have hden_ge : Real.sqrt (lam_d / lam_sub) * b
            ≤ Real.sqrt (euclidNorm (P_dom *ᵥ q) ^ 2 + (lam_d / lam_sub) * b ^ 2) := by
          have hmul_eq : Real.sqrt (lam_d / lam_sub) * b = Real.sqrt ((lam_d / lam_sub) * b ^ 2) := by
            rw [Real.sqrt_mul (div_nonneg (le_of_lt hlam_d') (le_of_lt hls)), Real.sqrt_sq (le_of_lt hb_pos)]
          rw [hmul_eq]
          exact Real.sqrt_le_sqrt (by linarith [sq_nonneg (euclidNorm (P_dom *ᵥ q))])
        rw [hd', abs_div, abs_of_pos (Real.sqrt_pos.mpr (by positivity))]
        have h1 : |dotProduct z_a q| / Real.sqrt (euclidNorm (P_dom *ᵥ q) ^ 2 + (lam_d / lam_sub) * b ^ 2)
            ≤ |dotProduct z_a q| / (Real.sqrt (lam_d / lam_sub) * b) :=
          div_le_div_of_nonneg_left (abs_nonneg _)
            (mul_pos (Real.sqrt_pos.mpr (div_pos hlam_d' hls)) hb_pos) hden_ge
        have hrew : |dotProduct z_a q| / (Real.sqrt (lam_d / lam_sub) * b) = C * (Real.sqrt lam_d)⁻¹ := by
          dsimp only [C]
          rw [Real.sqrt_div (le_of_lt hlam_d')]
          have hs1 : Real.sqrt lam_d ≠ 0 := (Real.sqrt_pos.mpr hlam_d').ne'
          have hs2 : Real.sqrt lam_sub ≠ 0 := (Real.sqrt_pos.mpr hls).ne'
          field_simp [hs1, hs2, hb_pos.ne']
        linarith
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' ht_neg ht_sqrt ?_ ?_
      · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_d hlam_d'
        exact neg_le_of_abs_le (habs_ev lam_d hlam_d')
      · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_d hlam_d'
        exact le_of_abs_le (habs_ev lam_d hlam_d')
    · -- Sub-dominant aligned anchor z_s0 = unitVec q_sub tends to 1 as lam_dom -> ∞
      set C_sub : ℝ := a ^ 2 * lam_sub / (2 * b ^ 2)
      have ht_lo : Filter.Tendsto (fun lam_d : ℝ => 1 - C_sub * lam_d⁻¹) Filter.atTop (nhds 1) := by
        have h0 : Filter.Tendsto (fun lam_d : ℝ => C_sub * lam_d⁻¹) Filter.atTop (nhds 0) := by
          simpa [mul_zero] using tendsto_inv_atTop_zero.const_mul C_sub
        simpa [sub_zero] using tendsto_const_nhds.sub h0
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' ht_lo tendsto_const_nhds ?_ ?_
      · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_d hlam_d'
        have hsub := twoSubspace_mahalCos_subdominant hP hls hlam_d' hq hq_dom hq_sub hzs0_sub hzs0_unit
        have hrew : a ^ 2 / (2 * (lam_d / lam_sub) * b ^ 2) = C_sub * lam_d⁻¹ := by
          dsimp only [C_sub]; field_simp [hlam_d'.ne', hls.ne', hb_pos.ne']
        linarith [hsub.2.2.2.2.1]
      · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with lam_d hlam_d'
        have hsub := twoSubspace_mahalCos_subdominant hP hls hlam_d' hq hq_dom hq_sub hzs0_sub hzs0_unit
        linarith [hsub.2.2.2.1]
  · -- (b3) Simultaneous majority-hub suppression bridge via inverse_bath_covariance_whitening_hub_suppression
    intro D ε N_maj N_min hε hNmaj hNmin u_maj u_min hum hun
    dsimp only
    have hhub := inverse_bath_covariance_whitening_hub_suppression ε N_maj N_min
      hε hNmaj hNmin u_maj u_min hum hun
    have hGpd : (twoClusterBathCov ε N_maj N_min u_maj u_min).PosDef := hhub.1.2.2.1
    refine ⟨hGpd, fun N u q => rfl, hhub.2.2.1.2.1, hhub.2.2.1.2.2, fun hρ0 => ?_⟩
    set G := twoClusterBathCov ε N_maj N_min u_maj u_min
    have hinv_maj := hhub.1.2.2.2.2.1
    have hinv_min := hhub.1.2.2.2.2.2.1
    have hmaj_pos : 0 < N_maj + ε := by linarith
    have hmin_pos : 0 < N_min + ε := by linarith
    have hGm_maj : G⁻¹ *ᵥ u_maj = (1 / (N_maj + ε)) • u_maj := by
      rw [hinv_maj, hρ0]
      simp only [sq, mul_zero, sub_zero, zero_div, zero_smul, sub_zero]
      congr 1
      field_simp [hmaj_pos.ne', hmin_pos.ne']
    have hGm_min : G⁻¹ *ᵥ u_min = (1 / (N_min + ε)) • u_min := by
      rw [hinv_min, hρ0]
      simp only [sq, mul_zero, sub_zero, zero_div, zero_smul, sub_zero]
      congr 1
      field_simp [hmaj_pos.ne', hmin_pos.ne']
    have hmin_ne : u_min ≠ 0 := by intro h0; rw [h0, dotProduct_zero] at hun; norm_num at hun
    have hcos_min_min : mahalCos G u_min u_min = 1 :=
      ((mahal_pullback_and_cs hGpd).2 u_min u_min hmin_ne hmin_ne).2.2.2.mpr ⟨1, one_pos, by simp⟩
    have hcos_maj_min : mahalCos G u_maj u_min = 0 := by
      unfold mahalCos mahalInner
      rw [hGm_min, dotProduct_smul, smul_eq_mul, hρ0, mul_zero, zero_div]
    have hnorm_maj : mahalNorm G u_maj = 1 / Real.sqrt (N_maj + ε) := by
      unfold mahalNorm mahalNormSq mahalInner
      rw [hGm_maj, dotProduct_smul, smul_eq_mul, hum, mul_one, Real.sqrt_div zero_le_one, Real.sqrt_one]
    have hnorm_min : mahalNorm G u_min = 1 / Real.sqrt (N_min + ε) := by
      unfold mahalNorm mahalNormSq mahalInner
      rw [hGm_min, dotProduct_smul, smul_eq_mul, hun, mul_one, Real.sqrt_div zero_le_one, Real.sqrt_one]
    have hqbal_ne : u_maj + u_min ≠ 0 := by
      intro h0
      have hdot : dotProduct (u_maj + u_min) (u_maj + u_min) = 2 := by
        rw [dotProduct_add, add_dotProduct, add_dotProduct, hum, hun, hρ0, dotProduct_comm u_min u_maj, hρ0]
        norm_num
      rw [h0, dotProduct_zero] at hdot
      norm_num at hdot
    have hqbal_norm_pos : 0 < mahalNorm G (u_maj + u_min) :=
      ((mahal_pullback_and_cs hGpd).2 (u_maj + u_min) (u_maj + u_min) hqbal_ne hqbal_ne).1
    have hinner_maj_bal : mahalInner G u_maj (u_maj + u_min) = 1 / (N_maj + ε) := by
      unfold mahalInner
      rw [Matrix.mulVec_add, hGm_maj, hGm_min, dotProduct_add, dotProduct_smul, dotProduct_smul,
        smul_eq_mul, smul_eq_mul, hum, hρ0]
      ring
    have hinner_min_bal : mahalInner G u_min (u_maj + u_min) = 1 / (N_min + ε) := by
      unfold mahalInner
      rw [Matrix.mulVec_add, hGm_maj, hGm_min, dotProduct_add, dotProduct_smul, dotProduct_smul,
        smul_eq_mul, smul_eq_mul, hun, dotProduct_comm u_min u_maj, hρ0]
      ring
    have hratio : mahalCos G u_maj (u_maj + u_min) / mahalCos G u_min (u_maj + u_min)
        = Real.sqrt ((N_min + ε) / (N_maj + ε)) := by
      unfold mahalCos
      rw [hinner_maj_bal, hinner_min_bal, hnorm_maj, hnorm_min, Real.sqrt_div (le_of_lt hmin_pos)]
      have hs1 : Real.sqrt (N_maj + ε) ≠ 0 := (Real.sqrt_pos.mpr hmaj_pos).ne'
      have hs2 : Real.sqrt (N_min + ε) ≠ 0 := (Real.sqrt_pos.mpr hmin_pos).ne'
      have hsq1 : Real.sqrt (N_maj + ε) ^ 2 = N_maj + ε := Real.sq_sqrt (le_of_lt hmaj_pos)
      have hsq2 : Real.sqrt (N_min + ε) ^ 2 = N_min + ε := Real.sq_sqrt (le_of_lt hmin_pos)
      field_simp [hmaj_pos.ne', hmin_pos.ne', hs1, hs2, hqbal_norm_pos.ne']
      nlinarith [hsq1, hsq2]
    refine ⟨hcos_min_min, hcos_maj_min, hratio, fun hlt => ⟨?_, ?_⟩⟩
    · rw [hratio, ← Real.sqrt_one]
      exact Real.sqrt_lt_sqrt (div_nonneg (le_of_lt hmin_pos) (le_of_lt hmaj_pos))
        ((div_lt_one hmaj_pos).mpr (by linarith))
    · have ho := hhub.2.2.2.2 hρ0
      rw [ho.2.2.2.2.1, ho.2.2.2.2.2.1]
      have hdiff : N_maj / (N_maj + ε) - N_min / (N_min + ε)
          = ε * (N_maj - N_min) / ((N_maj + ε) * (N_min + ε)) := by
        field_simp [hmaj_pos.ne', hmin_pos.ne']
        ring
      have hpos : 0 < ε * (N_maj - N_min) / ((N_maj + ε) * (N_min + ε)) :=
        div_pos (mul_pos hε (sub_pos.mpr hlt)) (mul_pos hmaj_pos hmin_pos)
      linarith

end AsymmetricWhiteningAndSymmetricRescue

/-! ============================================================================
    SECTION 2 — TWO-STAGE SHRINKAGE BIAS ILLUSION & CURVATURE–SNR THRESHOLD
    ============================================================================ -/

section TwoStageShrinkageAndCurvatureSNR

/-- Frobenius matrix norm `√(frobSq X)`. -/
noncomputable def frobNorm {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) : ℝ :=
  Real.sqrt (frobSq X)

/-- Frobenius matrix inner product `∑ i, ∑ j, A i j * B i j`. -/
def frobInner {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) : ℝ :=
  ∑ i : Fin m, ∑ j : Fin n, A i j * B i j

/-- One-stage static ridge/shrinkage cross-covariance estimator `(M_w + λ₁ M_0) / (N_w + λ₁)`. -/
noncomputable def oneStageStatic {D : ℕ} (M_w M_0 : Matrix (Fin D) (Fin D) ℝ)
    (N_w lam₁ : ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / (N_w + lam₁)) • (M_w + lam₁ • M_0)

/-- Two-stage sector-to-static shrinkage estimator `(M_{w,k} + λ₂ A_stat) / (n_k + λ₂)`. -/
noncomputable def twoStageCurved {D : ℕ} (M_sec_k A_stat : Matrix (Fin D) (Fin D) ℝ)
    (n_k lam₂ : ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / (n_k + lam₂)) • (M_sec_k + lam₂ • A_stat)

/-- One-stage prior shrinkage weight `λ / (N_w + λ)`. -/
noncomputable def priorWeight (N_w lam : ℝ) : ℝ :=
  lam / (N_w + lam)

/-- Effective prior shrinkage weight of the two-stage estimator
`(λ₂ / (n_k + λ₂)) * (λ₁ / (N_w + λ₁))`. -/
noncomputable def twoStagePriorWeight (N_w n_k lam₁ lam₂ : ℝ) : ℝ :=
  (lam₂ / (n_k + lam₂)) * (lam₁ / (N_w + lam₁))

/-- Exact per-sector single-stage ridge parameter reproducing `twoStageCurved` on a flat partition:
`N_w λ₁ λ₂ / (N_w n_k + N_w λ₂ + λ₁ n_k)`. -/
noncomputable def matchedSectorRidge (N_w n_k lam₁ lam₂ : ℝ) : ℝ :=
  (N_w * lam₁ * lam₂) / (N_w * n_k + N_w * lam₂ + lam₁ * n_k)

/-- Sector-independent uniform single-stage ridge parameter `λ₁ λ₂ / (N_w + λ₁ + λ₂)`, which
matches `twoStageCurved` at `n_k = N_w` and strictly outperforms it on every proper sector `n_k < N_w`
whenever `λ₂ > 0` and `μ_w ≠ M_0`. -/
noncomputable def uniformStaticRidge (N_w lam₁ lam₂ : ℝ) : ℝ :=
  (lam₁ * lam₂) / (N_w + lam₁ + lam₂)

/-- Total integer observation count across `K` sectors. -/
def sectorTotal {K : ℕ} (n : Fin K → ℕ) : ℕ :=
  ∑ k : Fin K, n k

/-- Empirical sector frequency weight `n_k / N_w`. -/
noncomputable def empWeight {K : ℕ} (n : Fin K → ℕ) (k : Fin K) : ℝ :=
  (n k : ℝ) / (sectorTotal n : ℝ)

/-- Weighted matrix centroid `∑_k w_k • R_k`. -/
def weightedCentroid {K D : ℕ} (w : Fin K → ℝ)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  ∑ k : Fin K, w k • R k

/-- `MotherPrimitive`-rooted holonomy curvature quadratic form in the weights `w`:
`∑_{k₁, k₂} w_{k₁} w_{k₂} holonomyMatrixEnergy (loopHolonomy R k₁ k₂)`. -/
noncomputable def holonomyCurvatureDispersion {K D : ℕ} (w : Fin K → ℝ)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ k₁ : Fin K, ∑ k₂ : Fin K, w k₁ * w k₂ * holonomyMatrixEnergy (loopHolonomy R k₁ k₂)

/-- Empirically pooled flat sample-mean operator estimator over all `N_w = ∑ n_k` observations. -/
noncomputable def flatSampleEst {K D M : ℕ} (n : Fin K → ℕ)
    (Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ)
    (ω : Fin M) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / (sectorTotal n : ℝ)) • ∑ k : Fin K, ∑ j : Fin (n k), Y k j ω

/-- Curved `K`-sector sample-mean operator estimator using sector `k`'s `n_k` observations. -/
noncomputable def curvedSampleEst {K D M : ℕ} (n : Fin K → ℕ)
    (Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ)
    (k : Fin K) (ω : Fin M) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / (n k : ℝ)) • ∑ j : Fin (n k), Y k j ω

/-- Properly reweighted uniform-prior flat estimator `(1/K) ∑_k curvedSampleEst n Y k ω`
(unbiased for the uniform sector centroid `R̄_unif` with zero centroid-shift bias under `π_unif`). -/
noncomputable def unifFlatSampleEst {K D M : ℕ} (n : Fin K → ℕ)
    (Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ)
    (ω : Fin M) : Matrix (Fin D) (Fin D) ℝ :=
  (1 / (K : ℝ)) • ∑ k : Fin K, curvedSampleEst n Y k ω

/-- Expected squared Frobenius estimation risk of the empirically pooled flat estimator under
sector weights `π` and ensemble probabilities `p`. -/
noncomputable def expectedFlatRisk {K D M : ℕ} (p : Fin M → ℝ) (π : Fin K → ℝ) (n : Fin K → ℕ)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ ω : Fin M, p ω * ∑ k : Fin K, π k * frobSq (flatSampleEst n Y ω - R k)

/-- Expected squared Frobenius estimation risk of the curved `K`-sector estimator under
sector weights `π` and ensemble probabilities `p`. -/
noncomputable def expectedCurvedRisk {K D M : ℕ} (p : Fin M → ℝ) (π : Fin K → ℝ) (n : Fin K → ℕ)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ ω : Fin M, p ω * ∑ k : Fin K, π k * frobSq (curvedSampleEst n Y k ω - R k)

/-- Expected squared Frobenius estimation risk of the properly reweighted uniform flat estimator
`unifFlatSampleEst` under uniform sector weights `π_unif k = 1 / K`. -/
noncomputable def expectedUnifFlatRisk {K D M : ℕ} (p : Fin M → ℝ) (n : Fin K → ℕ)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ ω : Fin M, p ω * ∑ k : Fin K, (1 / (K : ℝ)) * frobSq (unifFlatSampleEst n Y ω - R k)

/-- Finite-ensemble zero-mean, pairwise-uncorrelated additive observation noise of constant
per-sample Frobenius variance `v_noise` (`= D_eff * σ²`). -/
def IsZeroMeanUncorrelatedNoise {K D M : ℕ} (p : Fin M → ℝ) (n : Fin K → ℕ)
    (E : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ) (v_noise : ℝ) : Prop :=
  (∀ ω : Fin M, 0 ≤ p ω) ∧
  (∑ ω : Fin M, p ω = 1) ∧
  (∀ (k : Fin K) (j : Fin (n k)), ∑ ω : Fin M, p ω • E k j ω = 0) ∧
  (∀ (k₁ : Fin K) (j₁ : Fin (n k₁)) (k₂ : Fin K) (j₂ : Fin (n k₂)),
    (⟨k₁, j₁⟩ : Σ k : Fin K, Fin (n k)) ≠ ⟨k₂, j₂⟩ →
    ∑ ω : Fin M, p ω * frobInner (E k₁ j₁ ω) (E k₂ j₂ ω) = 0) ∧
  (∀ (k : Fin K) (j : Fin (n k)), ∑ ω : Fin M, p ω * frobSq (E k j ω) = v_noise)

private lemma frobSq_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) : 0 ≤ frobSq X :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobSq_eq_zero_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq X = 0 ↔ X = 0 := by
  constructor
  · intro h
    ext i j
    unfold frobSq at h
    have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ =>
      Finset.sum_nonneg fun b _ => sq_nonneg (X a b))).mp h i (Finset.mem_univ i)
    have hj := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => sq_nonneg (X i b))).mp hi j (Finset.mem_univ j)
    exact sq_eq_zero_iff.mp hj
  · intro h; subst h; simp [frobSq]

private lemma frobSq_pos_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 < frobSq X ↔ X ≠ 0 := by
  constructor
  · intro hp h0; subst h0; simp [frobSq] at hp
  · intro hne
    rcases (frobSq_nonneg X).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((frobSq_eq_zero_iff X).mp heq.symm) hne

private lemma frobSq_smul {m n : ℕ} (c : ℝ) (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (c • X) = c ^ 2 * frobSq X := by
  unfold frobSq
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul]
  ring

private lemma frobNorm_smul {m n : ℕ} (c : ℝ) (X : Matrix (Fin m) (Fin n) ℝ) :
    frobNorm (c • X) = |c| * frobNorm X := by
  unfold frobNorm
  rw [frobSq_smul, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq_eq_abs]

private lemma frobNorm_pos_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 < frobNorm X ↔ X ≠ 0 := by
  unfold frobNorm
  rw [Real.sqrt_pos, frobSq_pos_iff]

private lemma frobInner_self {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A A = frobSq A := by
  unfold frobInner frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq (A i j)).symm

private lemma frobInner_comm {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = frobInner B A := by
  unfold frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

private lemma frobInner_add_left {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner (A + B) C = frobInner A C + frobInner B C := by
  unfold frobInner
  simp_rw [Matrix.add_apply, add_mul, Finset.sum_add_distrib]

private lemma frobInner_add_right {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (B + C) = frobInner A B + frobInner A C := by
  rw [frobInner_comm, frobInner_add_left, frobInner_comm B A, frobInner_comm C A]

private lemma frobInner_smul_left {m n : ℕ} (c : ℝ) (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner (c • A) B = c * frobInner A B := by
  unfold frobInner
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => by simp only [Matrix.smul_apply, smul_eq_mul]; ring

private lemma frobInner_smul_right {m n : ℕ} (c : ℝ) (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (c • B) = c * frobInner A B := by
  rw [frobInner_comm, frobInner_smul_left, frobInner_comm]

private lemma frobInner_zero_right {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A 0 = 0 := by
  simp [frobInner]

private lemma frobInner_sum_left {ι : Type*} {m n : ℕ} (s : Finset ι)
    (f : ι → Matrix (Fin m) (Fin n) ℝ) (B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner (∑ i ∈ s, f i) B = ∑ i ∈ s, frobInner (f i) B := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [frobInner]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, frobInner_add_left, ih, Finset.sum_insert ha]

private lemma frobInner_sum_right {ι : Type*} {m n : ℕ} (s : Finset ι)
    (A : Matrix (Fin m) (Fin n) ℝ) (f : ι → Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (∑ i ∈ s, f i) = ∑ i ∈ s, frobInner A (f i) := by
  rw [frobInner_comm, frobInner_sum_left]
  refine Finset.sum_congr rfl fun i _ => frobInner_comm _ _

private lemma frobSq_add {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A + B) = frobSq A + 2 * frobInner A B + frobSq B := by
  rw [← frobInner_self, frobInner_add_left, frobInner_add_right, frobInner_add_right,
    frobInner_self, frobInner_self, frobInner_comm B A]
  ring

private lemma frobSq_sub {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A - B) = frobSq A - 2 * frobInner A B + frobSq B := by
  have hsub : A - B = A + (-1 : ℝ) • B := by ext i j; simp [sub_eq_add_neg]
  rw [hsub, frobSq_add, frobInner_smul_right, frobSq_smul]
  ring

private lemma frobSq_sum {ι : Type*} {m n : ℕ} (s : Finset ι)
    (f : ι → Matrix (Fin m) (Fin n) ℝ) :
    frobSq (∑ i ∈ s, f i) = ∑ i ∈ s, ∑ j ∈ s, frobInner (f i) (f j) := by
  rw [← frobInner_self, frobInner_sum_left]
  refine Finset.sum_congr rfl fun i _ => frobInner_sum_right s (f i) f

private lemma two_stage_shrinkage_part_a {K D : ℕ} (hK : 0 < K)
    (n : Fin K → ℝ) (hn : ∀ k, 0 < n k)
    (M_0 μ_w : Matrix (Fin D) (Fin D) ℝ)
    (lam₁ lam₂ : ℝ) (hlam₁ : 0 < lam₁) (hlam₂ : 0 ≤ lam₂) :
    let N_w := ∑ k : Fin K, n k
    let M_sec : Fin K → Matrix (Fin D) (Fin D) ℝ := fun k => n k • μ_w
    let M_w := ∑ k : Fin K, M_sec k
    let A_stat := oneStageStatic M_w M_0 N_w lam₁
    let A_curv : Fin K → Matrix (Fin D) (Fin D) ℝ := fun k => twoStageCurved (M_sec k) A_stat (n k) lam₂
    let w_stat := priorWeight N_w lam₁
    let lam_unif := uniformStaticRidge N_w lam₁ lam₂
    0 < N_w ∧
    M_w = N_w • μ_w ∧
    A_stat - μ_w = w_stat • (M_0 - μ_w) ∧
    oneStageStatic M_w M_0 N_w 0 = μ_w ∧
    (∀ k : Fin K,
      let w_curv := twoStagePriorWeight N_w (n k) lam₁ lam₂
      let lam_eff := matchedSectorRidge N_w (n k) lam₁ lam₂
      0 ≤ w_curv ∧ w_curv < w_stat ∧
      A_curv k - μ_w = w_curv • (M_0 - μ_w) ∧
      frobSq (A_curv k - μ_w) = w_curv ^ 2 * frobSq (M_0 - μ_w) ∧
      frobSq (A_stat - μ_w) = w_stat ^ 2 * frobSq (M_0 - μ_w) ∧
      (μ_w ≠ M_0 → frobNorm (A_curv k - μ_w) < frobNorm (A_stat - μ_w)) ∧
      0 ≤ lam_eff ∧ lam_eff < lam₁ ∧
      oneStageStatic M_w M_0 N_w lam_eff = A_curv k ∧
      priorWeight N_w lam_unif = (lam₂ / (N_w + lam₂)) * (lam₁ / (N_w + lam₁)) ∧
      priorWeight N_w lam_unif ≤ w_curv ∧
      frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) ≤ frobNorm (A_curv k - μ_w) ∧
      (n k < N_w → 0 < lam₂ → μ_w ≠ M_0 →
        frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) < frobNorm (A_curv k - μ_w))) ∧
    (μ_w ≠ M_0 →
      (∑ k : Fin K, (n k / N_w) * frobSq (A_curv k - μ_w)) < frobSq (A_stat - μ_w)) ∧
    frobSq (oneStageStatic M_w M_0 N_w lam_unif - μ_w)
      ≤ ∑ k : Fin K, (n k / N_w) * frobSq (A_curv k - μ_w) := by
  dsimp only
  set N_w := ∑ k : Fin K, n k
  set M_sec : Fin K → Matrix (Fin D) (Fin D) ℝ := fun k => n k • μ_w
  set M_w := ∑ k : Fin K, M_sec k
  set A_stat := oneStageStatic M_w M_0 N_w lam₁
  set A_curv : Fin K → Matrix (Fin D) (Fin D) ℝ := fun k => twoStageCurved (M_sec k) A_stat (n k) lam₂
  set w_stat := priorWeight N_w lam₁
  set lam_unif := uniformStaticRidge N_w lam₁ lam₂
  have hNw_pos : 0 < N_w := by
    let k0 : Fin K := ⟨0, hK⟩
    exact Finset.sum_pos' (fun k _ => le_of_lt (hn k)) ⟨k0, Finset.mem_univ k0, hn k0⟩
  have hMw_eq : M_w = N_w • μ_w := by
    dsimp only [M_w, M_sec, N_w]
    rw [Finset.sum_smul]
  have hone_bias : ∀ (lam : ℝ), 0 ≤ lam →
      oneStageStatic M_w M_0 N_w lam - μ_w = priorWeight N_w lam • (M_0 - μ_w) := by
    intro lam hlam
    have hden : 0 < N_w + lam := by linarith
    unfold oneStageStatic priorWeight
    rw [hMw_eq]
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    field_simp [hden.ne']
    ring
  have hstat_bias : A_stat - μ_w = w_stat • (M_0 - μ_w) := hone_bias lam₁ (le_of_lt hlam₁)
  have hstat0 : oneStageStatic M_w M_0 N_w 0 = μ_w := by
    have h := hone_bias 0 le_rfl
    simp [priorWeight] at h
    exact sub_eq_zero.mp h
  have hw_stat_pos : 0 < w_stat := div_pos hlam₁ (by linarith)
  have hw_unif_eq : priorWeight N_w lam_unif = (lam₂ / (N_w + lam₂)) * (lam₁ / (N_w + lam₁)) := by
    dsimp only [lam_unif]
    unfold priorWeight uniformStaticRidge
    have h1 : 0 < N_w + lam₁ := by linarith
    have h2 : 0 < N_w + lam₂ := by linarith
    have h3 : 0 < N_w + lam₁ + lam₂ := by linarith
    have h4 : N_w + lam₁ * lam₂ / (N_w + lam₁ + lam₂)
        = (N_w + lam₁) * (N_w + lam₂) / (N_w + lam₁ + lam₂) := by
      field_simp [h3.ne']; ring
    rw [h4]
    field_simp [h1.ne', h2.ne', h3.ne']
  have hlam_unif_nn : 0 ≤ lam_unif :=
    div_nonneg (mul_nonneg (le_of_lt hlam₁) hlam₂) (by linarith)
  have hunif_bias : oneStageStatic M_w M_0 N_w lam_unif - μ_w
      = priorWeight N_w lam_unif • (M_0 - μ_w) := hone_bias lam_unif hlam_unif_nn
  have hw_unif_nn : 0 ≤ priorWeight N_w lam_unif :=
    div_nonneg hlam_unif_nn (by linarith)
  have hsec_all : ∀ k : Fin K,
      let w_curv := twoStagePriorWeight N_w (n k) lam₁ lam₂
      let lam_eff := matchedSectorRidge N_w (n k) lam₁ lam₂
      0 ≤ w_curv ∧ w_curv < w_stat ∧
      A_curv k - μ_w = w_curv • (M_0 - μ_w) ∧
      frobSq (A_curv k - μ_w) = w_curv ^ 2 * frobSq (M_0 - μ_w) ∧
      frobSq (A_stat - μ_w) = w_stat ^ 2 * frobSq (M_0 - μ_w) ∧
      (μ_w ≠ M_0 → frobNorm (A_curv k - μ_w) < frobNorm (A_stat - μ_w)) ∧
      0 ≤ lam_eff ∧ lam_eff < lam₁ ∧
      oneStageStatic M_w M_0 N_w lam_eff = A_curv k ∧
      priorWeight N_w lam_unif = (lam₂ / (N_w + lam₂)) * (lam₁ / (N_w + lam₁)) ∧
      priorWeight N_w lam_unif ≤ w_curv ∧
      frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) ≤ frobNorm (A_curv k - μ_w) ∧
      (n k < N_w → 0 < lam₂ → μ_w ≠ M_0 →
        frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) < frobNorm (A_curv k - μ_w)) := by
    intro k
    dsimp only
    set w_curv := twoStagePriorWeight N_w (n k) lam₁ lam₂
    set lam_eff := matchedSectorRidge N_w (n k) lam₁ lam₂
    have hnk_pos : 0 < n k := hn k
    have hnk_le_Nw : n k ≤ N_w :=
      Finset.single_le_sum (fun j _ => le_of_lt (hn j)) (Finset.mem_univ k)
    have hnk2_pos : 0 < n k + lam₂ := by linarith
    have hNw1_pos : 0 < N_w + lam₁ := by linarith
    have hw_curv_nn : 0 ≤ w_curv := mul_nonneg (div_nonneg hlam₂ (le_of_lt hnk2_pos)) (le_of_lt hw_stat_pos)
    have hfac_lt1 : lam₂ / (n k + lam₂) < 1 := (div_lt_one hnk2_pos).mpr (by linarith)
    have hw_curv_lt : w_curv < w_stat := by
      dsimp only [w_curv, twoStagePriorWeight]
      exact mul_lt_of_lt_one_left hw_stat_pos hfac_lt1
    have hcurv_bias : A_curv k - μ_w = w_curv • (M_0 - μ_w) := by
      have hA_eq : A_stat = μ_w + w_stat • (M_0 - μ_w) := by
        rw [← hstat_bias]; abel
      dsimp only [A_curv, twoStageCurved, M_sec]
      rw [hA_eq]
      ext i j
      simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul,
        w_curv, twoStagePriorWeight, w_stat, priorWeight]
      field_simp [hnk2_pos.ne', hNw1_pos.ne']
      ring
    have hfsq_curv : frobSq (A_curv k - μ_w) = w_curv ^ 2 * frobSq (M_0 - μ_w) := by
      rw [hcurv_bias, frobSq_smul]
    have hfsq_stat : frobSq (A_stat - μ_w) = w_stat ^ 2 * frobSq (M_0 - μ_w) := by
      rw [hstat_bias, frobSq_smul]
    have hnorm_lt : μ_w ≠ M_0 → frobNorm (A_curv k - μ_w) < frobNorm (A_stat - μ_w) := by
      intro hne
      have hdiff_ne : M_0 - μ_w ≠ 0 := sub_ne_zero.mpr hne.symm
      have hdiff_pos : 0 < frobNorm (M_0 - μ_w) := (frobNorm_pos_iff _).mpr hdiff_ne
      rw [hcurv_bias, hstat_bias, frobNorm_smul, frobNorm_smul,
        abs_of_nonneg hw_curv_nn, abs_of_pos hw_stat_pos]
      exact mul_lt_mul_of_pos_right hw_curv_lt hdiff_pos
    have heff_den_pos : 0 < N_w * n k + N_w * lam₂ + lam₁ * n k := by
      have h1 : 0 < N_w * n k := mul_pos hNw_pos hnk_pos
      have h2 : 0 ≤ N_w * lam₂ := mul_nonneg (le_of_lt hNw_pos) hlam₂
      have h3 : 0 < lam₁ * n k := mul_pos hlam₁ hnk_pos
      linarith
    have hlam_eff_nn : 0 ≤ lam_eff :=
      div_nonneg (mul_nonneg (mul_nonneg (le_of_lt hNw_pos) (le_of_lt hlam₁)) hlam₂)
        (le_of_lt heff_den_pos)
    have hlam_eff_lt : lam_eff < lam₁ := by
      dsimp only [lam_eff, matchedSectorRidge]
      rw [div_lt_iff₀ heff_den_pos]
      have h1 : 0 < lam₁ * (N_w * n k + lam₁ * n k) :=
        mul_pos hlam₁ (by nlinarith [mul_pos hNw_pos hnk_pos, mul_pos hlam₁ hnk_pos])
      linarith
    have hmatch_w : priorWeight N_w lam_eff = w_curv := by
      unfold priorWeight
      dsimp only [lam_eff, matchedSectorRidge, w_curv, twoStagePriorWeight]
      have hsum_eq : N_w + N_w * lam₁ * lam₂ / (N_w * n k + N_w * lam₂ + lam₁ * n k)
          = N_w * (N_w + lam₁) * (n k + lam₂) / (N_w * n k + N_w * lam₂ + lam₁ * n k) := by
        field_simp [heff_den_pos.ne']
        ring
      rw [hsum_eq]
      field_simp [hNw_pos.ne', hNw1_pos.ne', hnk2_pos.ne', heff_den_pos.ne']
    have hmatch_eq : oneStageStatic M_w M_0 N_w lam_eff = A_curv k := by
      have h1 := hone_bias lam_eff hlam_eff_nn
      rw [hmatch_w, ← hcurv_bias] at h1
      exact sub_left_inj.mp h1
    have hw_unif_le : priorWeight N_w lam_unif ≤ w_curv := by
      rw [hw_unif_eq]
      dsimp only [w_curv, twoStagePriorWeight]
      refine mul_le_mul_of_nonneg_right ?_ (le_of_lt hw_stat_pos)
      exact div_le_div_of_nonneg_left hlam₂ hnk2_pos (by linarith)
    have hunif_norm_le : frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w)
        ≤ frobNorm (A_curv k - μ_w) := by
      rw [hunif_bias, hcurv_bias, frobNorm_smul, frobNorm_smul,
        abs_of_nonneg hw_unif_nn, abs_of_nonneg hw_curv_nn]
      exact mul_le_mul_of_nonneg_right hw_unif_le (Real.sqrt_nonneg _)
    have hunif_norm_lt : n k < N_w → 0 < lam₂ → μ_w ≠ M_0 →
        frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) < frobNorm (A_curv k - μ_w) := by
      intro hnk_lt hlam2_pos hne
      have hw_lt : priorWeight N_w lam_unif < w_curv := by
        rw [hw_unif_eq]
        dsimp only [w_curv, twoStagePriorWeight]
        refine mul_lt_mul_of_pos_right ?_ hw_stat_pos
        exact div_lt_div_of_pos_left hlam2_pos hnk2_pos (by linarith)
      have hdiff_pos : 0 < frobNorm (M_0 - μ_w) := (frobNorm_pos_iff _).mpr (sub_ne_zero.mpr hne.symm)
      rw [hunif_bias, hcurv_bias, frobNorm_smul, frobNorm_smul,
        abs_of_nonneg hw_unif_nn, abs_of_nonneg hw_curv_nn]
      exact mul_lt_mul_of_pos_right hw_lt hdiff_pos
    exact ⟨hw_curv_nn, hw_curv_lt, hcurv_bias, hfsq_curv, hfsq_stat, hnorm_lt,
      hlam_eff_nn, hlam_eff_lt, hmatch_eq, hw_unif_eq, hw_unif_le, hunif_norm_le, hunif_norm_lt⟩
  have hsum_w : ∑ k : Fin K, n k / N_w = 1 := by
    rw [← Finset.sum_div, div_self hNw_pos.ne']
  refine ⟨hNw_pos, hMw_eq, hstat_bias, hstat0, hsec_all, ?_, ?_⟩
  · intro hne
    have hdiff_pos : 0 < frobSq (M_0 - μ_w) := (frobSq_pos_iff _).mpr (sub_ne_zero.mpr hne.symm)
    have hlt_each : ∀ k : Fin K,
        (n k / N_w) * frobSq (A_curv k - μ_w) < (n k / N_w) * frobSq (A_stat - μ_w) := by
      intro k
      have hk := hsec_all k
      have hsq_lt : twoStagePriorWeight N_w (n k) lam₁ lam₂ ^ 2 < w_stat ^ 2 := by
        nlinarith [hk.1, hk.2.1, hw_stat_pos]
      rw [hk.2.2.2.1, hk.2.2.2.2.1]
      exact mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_right hsq_lt hdiff_pos)
        (div_pos (hn k) hNw_pos)
    have hsum_lt : ∑ k : Fin K, (n k / N_w) * frobSq (A_curv k - μ_w)
        < ∑ k : Fin K, (n k / N_w) * frobSq (A_stat - μ_w) := by
      let k0 : Fin K := ⟨0, hK⟩
      exact Finset.sum_lt_sum (fun k _ => le_of_lt (hlt_each k)) ⟨k0, Finset.mem_univ k0, hlt_each k0⟩
    rw [← Finset.sum_mul, hsum_w, one_mul] at hsum_lt
    exact hsum_lt
  · have hle_each : ∀ k : Fin K,
        (n k / N_w) * frobSq (oneStageStatic M_w M_0 N_w lam_unif - μ_w)
          ≤ (n k / N_w) * frobSq (A_curv k - μ_w) := by
      intro k
      have hk := hsec_all k
      rw [hunif_bias, frobSq_smul, hk.2.2.2.1]
      have hsq_le : priorWeight N_w lam_unif ^ 2 ≤ twoStagePriorWeight N_w (n k) lam₁ lam₂ ^ 2 := by
        nlinarith [hw_unif_nn, hk.1, hk.2.2.2.2.2.2.2.2.2.2.1]
      exact mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_right hsq_le (frobSq_nonneg _))
        (div_nonneg (le_of_lt (hn k)) (le_of_lt hNw_pos))
    calc frobSq (oneStageStatic M_w M_0 N_w lam_unif - μ_w)
        = (∑ k : Fin K, n k / N_w) * frobSq (oneStageStatic M_w M_0 N_w lam_unif - μ_w) := by
          rw [hsum_w, one_mul]
      _ = ∑ k : Fin K, (n k / N_w) * frobSq (oneStageStatic M_w M_0 N_w lam_unif - μ_w) :=
          Finset.sum_mul _ _ _
      _ ≤ ∑ k : Fin K, (n k / N_w) * frobSq (A_curv k - μ_w) := Finset.sum_le_sum fun k _ => hle_each k

/-- Exact König–Huygens + `MotherPrimitive` holonomy curvature dispersion identity for any family
of orthogonal operators `R : Fin K → O(D)` and normalized sector weights `∑ w_k = 1`. -/
private lemma holonomy_dispersion_eq_centroid_variance {K D : ℕ}
    (w : Fin K → ℝ) (hw_sum : ∑ k : Fin K, w k = 1)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ) (hR : ∀ k : Fin K, IsOrthogonal (R k)) :
    ∑ k : Fin K, w k * frobSq (R k - weightedCentroid w R) = holonomyCurvatureDispersion w R ∧
    ((∀ k, 0 ≤ w k) → 0 ≤ holonomyCurvatureDispersion w R) ∧
    ((∀ k, 0 < w k) →
      (holonomyCurvatureDispersion w R = 0 ↔ ∀ k₁ k₂ : Fin K, R k₁ = R k₂)) := by
  set R_bar := weightedCentroid w R
  have hhol_eq : ∀ k₁ k₂ : Fin K,
      holonomyMatrixEnergy (loopHolonomy R k₁ k₂) = (1 / 2 : ℝ) * frobSq (R k₁ - R k₂) :=
    fun k₁ k₂ => (curved_gauge_connection_holonomy_separation.2.1 R hR k₁ k₂ 0).2.2.2.2.2.2.2.2.1
  have hlhs_exp : ∑ k : Fin K, w k * frobSq (R k - R_bar)
      = (∑ k : Fin K, w k * frobSq (R k)) - frobSq R_bar := by
    have hterm : ∀ k : Fin K, w k * frobSq (R k - R_bar)
        = w k * frobSq (R k) - 2 * frobInner (w k • R k) R_bar + w k * frobSq R_bar := by
      intro k
      rw [frobSq_sub, frobInner_smul_left]
      ring
    simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← frobInner_sum_left, ← Finset.sum_mul, hw_sum, one_mul]
    change (∑ k : Fin K, w k * frobSq (R k)) - 2 * frobInner R_bar R_bar + frobSq R_bar = _
    rw [frobInner_self]
    ring
  have hrhs_exp : holonomyCurvatureDispersion w R
      = (∑ k : Fin K, w k * frobSq (R k)) - frobSq R_bar := by
    unfold holonomyCurvatureDispersion
    simp_rw [hhol_eq, frobSq_sub]
    have hsplit : ∀ k₁ k₂ : Fin K,
        w k₁ * w k₂ * ((1 / 2 : ℝ) * (frobSq (R k₁) - 2 * frobInner (R k₁) (R k₂) + frobSq (R k₂)))
          = (1 / 2 : ℝ) * (w k₁ * frobSq (R k₁)) * w k₂
            + (1 / 2 : ℝ) * w k₁ * (w k₂ * frobSq (R k₂))
            - frobInner (w k₁ • R k₁) (w k₂ • R k₂) := by
      intro k₁ k₂
      rw [frobInner_smul_left, frobInner_smul_right]
      ring
    simp_rw [hsplit, Finset.sum_sub_distrib, Finset.sum_add_distrib]
    have h1 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, (1 / 2 : ℝ) * (w k₁ * frobSq (R k₁)) * w k₂
        = (1 / 2 : ℝ) * ∑ k₁ : Fin K, w k₁ * frobSq (R k₁) := by
      simp_rw [← Finset.mul_sum, hw_sum, mul_one]
      rw [← Finset.mul_sum]
    have h2 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, (1 / 2 : ℝ) * w k₁ * (w k₂ * frobSq (R k₂))
        = (1 / 2 : ℝ) * ∑ k₂ : Fin K, w k₂ * frobSq (R k₂) := by
      rw [Finset.sum_comm]
      have hpull : ∀ k₂ : Fin K,
          ∑ k₁ : Fin K, (1 / 2 : ℝ) * w k₁ * (w k₂ * frobSq (R k₂))
            = (1 / 2 : ℝ) * (∑ k₁ : Fin K, w k₁) * (w k₂ * frobSq (R k₂)) := fun k₂ => by
        rw [← Finset.sum_mul, ← Finset.mul_sum]
      simp_rw [hpull, hw_sum, mul_one, ← Finset.mul_sum]
    have h3 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, frobInner (w k₁ • R k₁) (w k₂ • R k₂) = frobSq R_bar := by
      dsimp only [R_bar, weightedCentroid]
      rw [frobSq_sum]
    rw [h1, h2, h3]
    ring
  have hmain : ∑ k : Fin K, w k * frobSq (R k - R_bar) = holonomyCurvatureDispersion w R :=
    hlhs_exp.trans hrhs_exp.symm
  refine ⟨hmain, fun hw_nn => ?_, fun hw_pos => ?_⟩
  · rw [← hmain]
    exact Finset.sum_nonneg fun k _ => mul_nonneg (hw_nn k) (frobSq_nonneg _)
  · unfold holonomyCurvatureDispersion
    have hnn_term : ∀ k₁ k₂ : Fin K,
        0 ≤ w k₁ * w k₂ * holonomyMatrixEnergy (loopHolonomy R k₁ k₂) := fun k₁ k₂ => by
      rw [hhol_eq k₁ k₂]
      exact mul_nonneg (mul_nonneg (le_of_lt (hw_pos k₁)) (le_of_lt (hw_pos k₂)))
        (mul_nonneg (by norm_num) (frobSq_nonneg _))
    constructor
    · intro hzero k₁ k₂
      have hk1 := (Finset.sum_eq_zero_iff_of_nonneg fun a _ =>
        Finset.sum_nonneg fun b _ => hnn_term a b).mp hzero k₁ (Finset.mem_univ k₁)
      have hk2 := (Finset.sum_eq_zero_iff_of_nonneg fun b _ => hnn_term k₁ b).mp hk1 k₂ (Finset.mem_univ k₂)
      rw [hhol_eq k₁ k₂] at hk2
      have hpos_coeff : 0 < w k₁ * w k₂ * (1 / 2 : ℝ) :=
        mul_pos (mul_pos (hw_pos k₁) (hw_pos k₂)) (by norm_num)
      have hf0 : frobSq (R k₁ - R k₂) = 0 := by nlinarith [frobSq_nonneg (R k₁ - R k₂)]
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hf0)
    · intro hall
      refine Finset.sum_eq_zero fun k₁ _ => Finset.sum_eq_zero fun k₂ _ => ?_
      rw [hhol_eq k₁ k₂, hall k₁ k₂, sub_self]
      simp [frobSq]

/-- Exact `MotherPrimitive` holonomy-energy expression for the centroid-shift penalty
`frobSq (weightedCentroid w₁ R - weightedCentroid w₂ R) = - holonomyCurvatureDispersion (w₁ - w₂) R`
for any two normalized weight vectors `∑ w₁ = ∑ w₂ = 1`. -/
private lemma centroid_shift_eq_neg_holonomy_dispersion {K D : ℕ}
    (w₁ w₂ : Fin K → ℝ) (hw₁ : ∑ k : Fin K, w₁ k = 1) (hw₂ : ∑ k : Fin K, w₂ k = 1)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ) (hR : ∀ k : Fin K, IsOrthogonal (R k)) :
    frobSq (weightedCentroid w₁ R - weightedCentroid w₂ R)
      = - holonomyCurvatureDispersion (fun k => w₁ k - w₂ k) R := by
  set δ : Fin K → ℝ := fun k => w₁ k - w₂ k
  have hδ_sum : ∑ k : Fin K, δ k = 0 := by
    dsimp only [δ]; rw [Finset.sum_sub_distrib, hw₁, hw₂, sub_self]
  have hhol_eq : ∀ k₁ k₂ : Fin K,
      holonomyMatrixEnergy (loopHolonomy R k₁ k₂) = (1 / 2 : ℝ) * frobSq (R k₁ - R k₂) :=
    fun k₁ k₂ => (curved_gauge_connection_holonomy_separation.2.1 R hR k₁ k₂ 0).2.2.2.2.2.2.2.2.1
  have hdiff_eq : weightedCentroid w₁ R - weightedCentroid w₂ R = weightedCentroid δ R := by
    unfold weightedCentroid
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => by dsimp only [δ]; rw [sub_smul]
  rw [hdiff_eq]
  unfold holonomyCurvatureDispersion
  simp_rw [hhol_eq, frobSq_sub]
  have hsplit : ∀ k₁ k₂ : Fin K,
      δ k₁ * δ k₂ * ((1 / 2 : ℝ) * (frobSq (R k₁) - 2 * frobInner (R k₁) (R k₂) + frobSq (R k₂)))
        = (1 / 2 : ℝ) * (δ k₁ * frobSq (R k₁)) * δ k₂
          + (1 / 2 : ℝ) * δ k₁ * (δ k₂ * frobSq (R k₂))
          - frobInner (δ k₁ • R k₁) (δ k₂ • R k₂) := by
    intro k₁ k₂
    rw [frobInner_smul_left, frobInner_smul_right]
    ring
  simp_rw [hsplit, Finset.sum_sub_distrib, Finset.sum_add_distrib]
  have h1 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, (1 / 2 : ℝ) * (δ k₁ * frobSq (R k₁)) * δ k₂ = 0 := by
    simp_rw [← Finset.mul_sum, hδ_sum, mul_zero, Finset.sum_const_zero]
  have h2 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, (1 / 2 : ℝ) * δ k₁ * (δ k₂ * frobSq (R k₂)) = 0 := by
    rw [Finset.sum_comm]
    have hpull : ∀ k₂ : Fin K,
        ∑ k₁ : Fin K, (1 / 2 : ℝ) * δ k₁ * (δ k₂ * frobSq (R k₂))
          = (1 / 2 : ℝ) * (∑ k₁ : Fin K, δ k₁) * (δ k₂ * frobSq (R k₂)) := fun k₂ => by
      rw [← Finset.sum_mul, ← Finset.mul_sum]
    simp_rw [hpull, hδ_sum, mul_zero, zero_mul, Finset.sum_const_zero]
  have h3 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, frobInner (δ k₁ • R k₁) (δ k₂ • R k₂)
      = frobSq (weightedCentroid δ R) := by
    unfold weightedCentroid; rw [frobSq_sum]
  rw [h1, h2, h3]
  ring

private lemma centroid_bias_shift {K D : ℕ} (w : Fin K → ℝ) (hw_sum : ∑ k : Fin K, w k = 1)
    (R : Fin K → Matrix (Fin D) (Fin D) ℝ) (A : Matrix (Fin D) (Fin D) ℝ) :
    ∑ k : Fin K, w k * frobSq (A - R k)
      = (∑ k : Fin K, w k * frobSq (R k - weightedCentroid w R))
        + frobSq (A - weightedCentroid w R) := by
  set R_bar := weightedCentroid w R
  have hterm : ∀ k : Fin K,
      w k * frobSq (A - R k)
        = w k * frobSq (R k - R_bar)
          + 2 * frobInner (A - R_bar) (w k • (R_bar - R k))
          + w k * frobSq (A - R_bar) := by
    intro k
    have hsplit : A - R k = (A - R_bar) + (R_bar - R k) := by abel
    have hneg : frobSq (R_bar - R k) = frobSq (R k - R_bar) := by
      have : R_bar - R k = (-1 : ℝ) • (R k - R_bar) := by ext i j; simp [sub_eq_add_neg]
      rw [this, frobSq_smul]; ring
    rw [hsplit, frobSq_add, hneg, frobInner_smul_right]
    ring
  simp_rw [hterm, Finset.sum_add_distrib, ← Finset.mul_sum, ← frobInner_sum_right,
    ← Finset.sum_mul, hw_sum, one_mul]
  have hzero_vec : ∑ k : Fin K, w k • (R_bar - R k) = 0 := by
    simp_rw [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, hw_sum, one_smul]
    exact sub_self R_bar
  rw [hzero_vec, frobInner_zero_right]
  ring

private lemma am_hm_sector_ineq {K : ℕ} (hK : 0 < K) (n : Fin K → ℕ) (hn : ∀ k, 0 < n k) :
    let N_w := sectorTotal n
    0 < (N_w : ℝ) ∧
    (K : ℝ) ^ 2 / (N_w : ℝ) ≤ ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) ∧
    ((K : ℝ) ^ 2 / (N_w : ℝ) = ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) ↔
      ∀ k₁ k₂ : Fin K, n k₁ = n k₂) := by
  dsimp only
  set N_w := sectorTotal n
  have hNw_pos_nat : 0 < N_w := by
    let k0 : Fin K := ⟨0, hK⟩
    exact Finset.sum_pos' (fun k _ => Nat.zero_le _) ⟨k0, Finset.mem_univ k0, hn k0⟩
  have hNw_pos : 0 < (N_w : ℝ) := Nat.cast_pos.mpr hNw_pos_nat
  have hnk_pos : ∀ k : Fin K, 0 < (n k : ℝ) := fun k => Nat.cast_pos.mpr (hn k)
  have hNw_cast : (N_w : ℝ) = ∑ k : Fin K, (n k : ℝ) := by
    dsimp only [N_w, sectorTotal]; push_cast; rfl
  have hident : (N_w : ℝ) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - (K : ℝ) ^ 2
      = (1 / 2 : ℝ) * ∑ k₁ : Fin K, ∑ k₂ : Fin K,
          ((n k₁ : ℝ) - (n k₂ : ℝ)) ^ 2 / ((n k₁ : ℝ) * (n k₂ : ℝ)) := by
    have hpt : ∀ k₁ k₂ : Fin K,
        ((n k₁ : ℝ) - (n k₂ : ℝ)) ^ 2 / ((n k₁ : ℝ) * (n k₂ : ℝ))
          = (n k₁ : ℝ) * (1 / (n k₂ : ℝ)) + (n k₂ : ℝ) * (1 / (n k₁ : ℝ)) - 2 := fun k₁ k₂ => by
      field_simp [(hnk_pos k₁).ne', (hnk_pos k₂).ne']
      ring
    simp_rw [hpt, Finset.sum_sub_distrib, Finset.sum_add_distrib]
    have h1 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, (n k₁ : ℝ) * (1 / (n k₂ : ℝ))
        = (N_w : ℝ) * ∑ k₂ : Fin K, (1 : ℝ) / (n k₂ : ℝ) := by
      simp_rw [← Finset.mul_sum, ← Finset.sum_mul, ← hNw_cast]
    have h2 : ∑ k₁ : Fin K, ∑ k₂ : Fin K, (n k₂ : ℝ) * (1 / (n k₁ : ℝ))
        = (N_w : ℝ) * ∑ k₁ : Fin K, (1 : ℝ) / (n k₁ : ℝ) := by
      rw [Finset.sum_comm]
      simp_rw [← Finset.mul_sum, ← Finset.sum_mul, ← hNw_cast]
    have h3 : ∑ _k₁ : Fin K, ∑ _k₂ : Fin K, (2 : ℝ) = 2 * (K : ℝ) ^ 2 := by
      simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]
      ring
    rw [h1, h2, h3]
    ring
  have hnn_term : ∀ k₁ k₂ : Fin K,
      0 ≤ ((n k₁ : ℝ) - (n k₂ : ℝ)) ^ 2 / ((n k₁ : ℝ) * (n k₂ : ℝ)) := fun k₁ k₂ =>
    div_nonneg (sq_nonneg _) (le_of_lt (mul_pos (hnk_pos k₁) (hnk_pos k₂)))
  have hsum_nn : 0 ≤ ∑ k₁ : Fin K, ∑ k₂ : Fin K,
      ((n k₁ : ℝ) - (n k₂ : ℝ)) ^ 2 / ((n k₁ : ℝ) * (n k₂ : ℝ)) :=
    Finset.sum_nonneg fun k₁ _ => Finset.sum_nonneg fun k₂ _ => hnn_term k₁ k₂
  have hge_prod : (K : ℝ) ^ 2 ≤ (N_w : ℝ) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) := by linarith
  have hle : (K : ℝ) ^ 2 / (N_w : ℝ) ≤ ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) :=
    (div_le_iff₀' hNw_pos).mpr hge_prod
  refine ⟨hNw_pos, hle, ?_⟩
  have heq_iff : (K : ℝ) ^ 2 / (N_w : ℝ) = ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) ↔
      (N_w : ℝ) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - (K : ℝ) ^ 2 = 0 := by
    rw [div_eq_iff hNw_pos.ne']
    constructor <;> intro h <;> linarith
  rw [heq_iff, hident]
  constructor
  · intro h0 k₁ k₂
    have hsum0 : ∑ a : Fin K, ∑ b : Fin K,
        ((n a : ℝ) - (n b : ℝ)) ^ 2 / ((n a : ℝ) * (n b : ℝ)) = 0 := by linarith
    have ha := (Finset.sum_eq_zero_iff_of_nonneg fun a _ =>
      Finset.sum_nonneg fun b _ => hnn_term a b).mp hsum0 k₁ (Finset.mem_univ k₁)
    have hb := (Finset.sum_eq_zero_iff_of_nonneg fun b _ => hnn_term k₁ b).mp ha k₂ (Finset.mem_univ k₂)
    have hnum0 : ((n k₁ : ℝ) - (n k₂ : ℝ)) ^ 2 = 0 :=
      (div_eq_zero_iff.mp hb).resolve_right (mul_pos (hnk_pos k₁) (hnk_pos k₂)).ne'
    have hreal : (n k₁ : ℝ) = (n k₂ : ℝ) := sub_eq_zero.mp (sq_eq_zero_iff.mp hnum0)
    exact Nat.cast_injective hreal
  · intro hall
    have hsum0 : ∑ a : Fin K, ∑ b : Fin K,
        ((n a : ℝ) - (n b : ℝ)) ^ 2 / ((n a : ℝ) * (n b : ℝ)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ => ?_
      rw [hall a b, sub_self]; simp
    rw [hsum0, mul_zero]

private lemma expected_risk_exact_formulas {K D M : ℕ} (hK : 0 < K)
    (n : Fin K → ℕ) (hn : ∀ k, 0 < n k)
    (p : Fin M → ℝ) (R : Fin K → Matrix (Fin D) (Fin D) ℝ)
    (E : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ)
    (v_noise : ℝ) (hnoise : IsZeroMeanUncorrelatedNoise p n E v_noise) :
    let Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ :=
      fun k j ω => R k + E k j ω
    let R_bar_emp := weightedCentroid (empWeight n) R
    let π_unif : Fin K → ℝ := fun _ => 1 / (K : ℝ)
    let R_bar_unif := weightedCentroid π_unif R
    0 ≤ v_noise ∧
    (∀ π : Fin K → ℝ,
      expectedCurvedRisk p π n R Y = (∑ k : Fin K, π k / (n k : ℝ)) * v_noise) ∧
    (∀ π : Fin K → ℝ, ∑ k : Fin K, π k = 1 →
      expectedFlatRisk p π n R Y
        = (∑ k : Fin K, π k * frobSq (R_bar_emp - R k)) + v_noise / (sectorTotal n : ℝ)) ∧
    expectedUnifFlatRisk p n R Y
      = (∑ k : Fin K, π_unif k * frobSq (R k - R_bar_unif))
        + ((1 / (K : ℝ) ^ 2) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * v_noise := by
  dsimp only
  rcases hnoise with ⟨hp_nn, hp_sum, hmean, huncorr, hvar⟩
  set Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ := fun k j ω => R k + E k j ω
  set N_w := sectorTotal n
  set R_bar_emp := weightedCentroid (empWeight n) R
  set π_unif : Fin K → ℝ := fun _ => 1 / (K : ℝ)
  set R_bar_unif := weightedCentroid π_unif R
  have hK_pos : 0 < (K : ℝ) := Nat.cast_pos.mpr hK
  have hNw_pos_nat : 0 < N_w := by
    let k0 : Fin K := ⟨0, hK⟩
    exact Finset.sum_pos' (fun k _ => Nat.zero_le _) ⟨k0, Finset.mem_univ k0, hn k0⟩
  have hNw_pos : 0 < (N_w : ℝ) := Nat.cast_pos.mpr hNw_pos_nat
  have hnk_pos : ∀ k : Fin K, 0 < (n k : ℝ) := fun k => Nat.cast_pos.mpr (hn k)
  have hv_nn : 0 ≤ v_noise := by
    let k0 : Fin K := ⟨0, hK⟩
    let j0 : Fin (n k0) := ⟨0, hn k0⟩
    rw [← hvar k0 j0]
    exact Finset.sum_nonneg fun ω _ => mul_nonneg (hp_nn ω) (frobSq_nonneg _)
  -- Per-sector sample noise average E_sec k ω
  let E_sec : Fin K → Fin M → Matrix (Fin D) (Fin D) ℝ :=
    fun k ω => (1 / (n k : ℝ)) • ∑ j : Fin (n k), E k j ω
  have hcurv_diff : ∀ (k : Fin K) (ω : Fin M), curvedSampleEst n Y k ω - R k = E_sec k ω := by
    intro k ω
    unfold curvedSampleEst
    dsimp only [E_sec]
    ext a b
    simp only [Y, Matrix.sub_apply, Matrix.smul_apply, Matrix.sum_apply, Matrix.add_apply, smul_eq_mul]
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [(hnk_pos k).ne']
    ring
  have hcurv_sec : ∀ k : Fin K,
      ∑ ω : Fin M, p ω * frobSq (E_sec k ω) = v_noise / (n k : ℝ) := by
    intro k
    dsimp only [E_sec]
    simp_rw [frobSq_smul, frobSq_sum]
    have hpull : ∑ ω : Fin M, p ω * ((1 / (n k : ℝ)) ^ 2 *
          ∑ j₁ : Fin (n k), ∑ j₂ : Fin (n k), frobInner (E k j₁ ω) (E k j₂ ω))
        = (1 / (n k : ℝ)) ^ 2 *
          ∑ j₁ : Fin (n k), ∑ j₂ : Fin (n k), ∑ ω : Fin M, p ω * frobInner (E k j₁ ω) (E k j₂ ω) := by
      have h1 : ∀ ω : Fin M,
          p ω * ((1 / (n k : ℝ)) ^ 2 *
              ∑ j₁ : Fin (n k), ∑ j₂ : Fin (n k), frobInner (E k j₁ ω) (E k j₂ ω))
            = (1 / (n k : ℝ)) ^ 2 *
              ∑ j₁ : Fin (n k), ∑ j₂ : Fin (n k), p ω * frobInner (E k j₁ ω) (E k j₂ ω) := by
        intro ω
        rw [← mul_assoc, mul_comm (p ω), mul_assoc]
        congr 1
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j₁ _ => Finset.mul_sum _ _ _
      simp_rw [h1]
      rw [← Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j₁ _ => Finset.sum_comm
    rw [hpull]
    have hinner : ∀ j₁ : Fin (n k),
        ∑ j₂ : Fin (n k), ∑ ω : Fin M, p ω * frobInner (E k j₁ ω) (E k j₂ ω) = v_noise := by
      intro j₁
      rw [Finset.sum_eq_single j₁]
      · simp_rw [frobInner_self]
        exact hvar k j₁
      · intro j₂ _ hj2
        refine huncorr k j₁ k j₂ ?_
        intro heq
        have hj_eq : j₁ = j₂ := eq_of_heq (Sigma.mk.inj_iff.mp heq).2
        exact hj2 hj_eq.symm
      · intro hm; exact absurd (Finset.mem_univ j₁) hm
    simp_rw [hinner, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [(hnk_pos k).ne']
  have hEsec_uncorr : ∀ k₁ k₂ : Fin K, k₁ ≠ k₂ →
      ∑ ω : Fin M, p ω * frobInner (E_sec k₁ ω) (E_sec k₂ ω) = 0 := by
    intro k₁ k₂ hne
    dsimp only [E_sec]
    have hpt : ∀ ω : Fin M,
        p ω * frobInner ((1 / (n k₁ : ℝ)) • ∑ j₁ : Fin (n k₁), E k₁ j₁ ω)
            ((1 / (n k₂ : ℝ)) • ∑ j₂ : Fin (n k₂), E k₂ j₂ ω)
          = ((1 / (n k₁ : ℝ)) * (1 / (n k₂ : ℝ))) *
            ∑ j₁ : Fin (n k₁), ∑ j₂ : Fin (n k₂), p ω * frobInner (E k₁ j₁ ω) (E k₂ j₂ ω) := by
      intro ω
      rw [frobInner_smul_left, frobInner_smul_right, frobInner_sum_left]
      simp_rw [frobInner_sum_right]
      have hcomm : p ω * (1 / (n k₁ : ℝ) * (1 / (n k₂ : ℝ) *
            ∑ j₁ : Fin (n k₁), ∑ j₂ : Fin (n k₂), frobInner (E k₁ j₁ ω) (E k₂ j₂ ω)))
          = ((1 / (n k₁ : ℝ)) * (1 / (n k₂ : ℝ))) *
            (p ω * ∑ j₁ : Fin (n k₁), ∑ j₂ : Fin (n k₂), frobInner (E k₁ j₁ ω) (E k₂ j₂ ω)) := by
        ring
      rw [hcomm]
      congr 1
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j₁ _ => Finset.mul_sum _ _ _
    simp_rw [hpt]
    rw [← Finset.mul_sum]
    have hswap : ∑ ω : Fin M, ∑ j₁ : Fin (n k₁), ∑ j₂ : Fin (n k₂), p ω * frobInner (E k₁ j₁ ω) (E k₂ j₂ ω)
        = ∑ j₁ : Fin (n k₁), ∑ j₂ : Fin (n k₂), ∑ ω : Fin M, p ω * frobInner (E k₁ j₁ ω) (E k₂ j₂ ω) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j₁ _ => Finset.sum_comm
    rw [hswap]
    have hzero : ∀ (j₁ : Fin (n k₁)) (j₂ : Fin (n k₂)),
        ∑ ω : Fin M, p ω * frobInner (E k₁ j₁ ω) (E k₂ j₂ ω) = 0 := fun j₁ j₂ =>
      huncorr k₁ j₁ k₂ j₂ (fun heq => hne (Sigma.mk.inj_iff.mp heq).1)
    simp [hzero]
  have hEsec_mean : ∀ k : Fin K, ∑ ω : Fin M, p ω • E_sec k ω = 0 := by
    intro k
    dsimp only [E_sec]
    ext a b
    simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.zero_apply, smul_eq_mul]
    have h1 : ∀ ω : Fin M, p ω * (1 / (n k : ℝ) * ∑ j : Fin (n k), E k j ω a b)
        = (1 / (n k : ℝ)) * ∑ j : Fin (n k), p ω * E k j ω a b := by
      intro ω
      rw [← mul_assoc, mul_comm (p ω), mul_assoc]
      congr 1
      exact Finset.mul_sum _ _ _
    simp_rw [h1]
    rw [← Finset.mul_sum, Finset.sum_comm]
    have hz : ∀ j : Fin (n k), ∑ ω : Fin M, p ω * E k j ω a b = 0 := fun j => by
      have hkj := congrArg (fun A : Matrix (Fin D) (Fin D) ℝ => A a b) (hmean k j)
      simpa [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul] using hkj
    simp [hz]
  -- Flat pooled noise average E_bar
  let E_bar : Fin M → Matrix (Fin D) (Fin D) ℝ :=
    fun ω => (1 / (N_w : ℝ)) • ∑ k : Fin K, ∑ j : Fin (n k), E k j ω
  have hflat_split : ∀ ω : Fin M, flatSampleEst n Y ω = R_bar_emp + E_bar ω := by
    intro ω
    unfold flatSampleEst
    dsimp only [R_bar_emp, weightedCentroid, empWeight, E_bar, N_w]
    ext a b
    simp only [Y, Matrix.add_apply, Matrix.smul_apply, Matrix.sum_apply, smul_eq_mul]
    have hsec_sum : ∀ k : Fin K,
        ∑ j : Fin (n k), (R k a b + E k j ω a b)
          = (n k : ℝ) * R k a b + ∑ j : Fin (n k), E k j ω a b := by
      intro k
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    simp_rw [hsec_sum, Finset.sum_add_distrib]
    rw [mul_add, Finset.mul_sum]
    congr 1
    refine Finset.sum_congr rfl fun k _ => by ring
  have hEbar_mean : ∑ ω : Fin M, p ω • E_bar ω = 0 := by
    dsimp only [E_bar]
    ext a b
    simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.zero_apply, smul_eq_mul]
    have hrew : ∑ ω : Fin M, p ω * (1 / (N_w : ℝ) * ∑ k : Fin K, ∑ j : Fin (n k), E k j ω a b)
        = (1 / (N_w : ℝ)) * ∑ k : Fin K, ∑ j : Fin (n k), ∑ ω : Fin M, p ω * E k j ω a b := by
      have h1 : ∀ ω : Fin M,
          p ω * (1 / (N_w : ℝ) * ∑ k : Fin K, ∑ j : Fin (n k), E k j ω a b)
            = (1 / (N_w : ℝ)) * ∑ k : Fin K, ∑ j : Fin (n k), p ω * E k j ω a b := by
        intro ω
        rw [← mul_assoc, mul_comm (p ω), mul_assoc]
        congr 1
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun k _ => Finset.mul_sum _ _ _
      simp_rw [h1]
      rw [← Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => Finset.sum_comm
    rw [hrew]
    have hzero_each : ∀ (k : Fin K) (j : Fin (n k)), ∑ ω : Fin M, p ω * E k j ω a b = 0 := by
      intro k j
      have hkj := congrArg (fun A : Matrix (Fin D) (Fin D) ℝ => A a b) (hmean k j)
      simpa [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul] using hkj
    simp [hzero_each]
  have hEbar_var : ∑ ω : Fin M, p ω * frobSq (E_bar ω) = v_noise / (N_w : ℝ) := by
    have hsigma : ∀ ω : Fin M,
        E_bar ω = (1 / (N_w : ℝ)) • ∑ s : (Σ k : Fin K, Fin (n k)), E s.1 s.2 ω := by
      intro ω
      dsimp only [E_bar]
      rw [Fintype.sum_sigma]
    simp_rw [hsigma, frobSq_smul, frobSq_sum]
    have hpull : ∑ ω : Fin M, p ω * ((1 / (N_w : ℝ)) ^ 2 *
          ∑ s₁ : (Σ k : Fin K, Fin (n k)), ∑ s₂ : (Σ k : Fin K, Fin (n k)),
            frobInner (E s₁.1 s₁.2 ω) (E s₂.1 s₂.2 ω))
        = (1 / (N_w : ℝ)) ^ 2 *
          ∑ s₁ : (Σ k : Fin K, Fin (n k)), ∑ s₂ : (Σ k : Fin K, Fin (n k)),
            ∑ ω : Fin M, p ω * frobInner (E s₁.1 s₁.2 ω) (E s₂.1 s₂.2 ω) := by
      have h1 : ∀ ω : Fin M,
          p ω * ((1 / (N_w : ℝ)) ^ 2 *
              ∑ s₁ : (Σ k : Fin K, Fin (n k)), ∑ s₂ : (Σ k : Fin K, Fin (n k)),
                frobInner (E s₁.1 s₁.2 ω) (E s₂.1 s₂.2 ω))
            = (1 / (N_w : ℝ)) ^ 2 *
              ∑ s₁ : (Σ k : Fin K, Fin (n k)), ∑ s₂ : (Σ k : Fin K, Fin (n k)),
                p ω * frobInner (E s₁.1 s₁.2 ω) (E s₂.1 s₂.2 ω) := by
        intro ω
        rw [← mul_assoc, mul_comm (p ω), mul_assoc]
        congr 1
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun s₁ _ => Finset.mul_sum _ _ _
      simp_rw [h1]
      rw [← Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun s₁ _ => Finset.sum_comm
    rw [hpull]
    have hinner : ∀ s₁ : (Σ k : Fin K, Fin (n k)),
        ∑ s₂ : (Σ k : Fin K, Fin (n k)),
          ∑ ω : Fin M, p ω * frobInner (E s₁.1 s₁.2 ω) (E s₂.1 s₂.2 ω) = v_noise := by
      intro s₁
      rw [Finset.sum_eq_single s₁]
      · simp_rw [frobInner_self]
        exact hvar s₁.1 s₁.2
      · intro s₂ _ hs2
        exact huncorr s₁.1 s₁.2 s₂.1 s₂.2 hs2.symm
      · intro hm; exact absurd (Finset.mem_univ s₁) hm
    simp_rw [hinner, Finset.sum_const, Finset.card_univ, Fintype.card_sigma, Fintype.card_fin,
      nsmul_eq_mul]
    have hcard : (∑ k : Fin K, n k : ℕ) = N_w := rfl
    rw [hcard]
    field_simp [hNw_pos.ne']
  have hflat_sec : ∀ k : Fin K,
      ∑ ω : Fin M, p ω * frobSq (flatSampleEst n Y ω - R k)
        = frobSq (R_bar_emp - R k) + v_noise / (N_w : ℝ) := by
    intro k
    have hrew : ∀ ω : Fin M, flatSampleEst n Y ω - R k = (R_bar_emp - R k) + E_bar ω := by
      intro ω; rw [hflat_split ω]; abel
    simp_rw [hrew, frobSq_add, mul_add, Finset.sum_add_distrib]
    have h1 : ∑ ω : Fin M, p ω * frobSq (R_bar_emp - R k) = frobSq (R_bar_emp - R k) := by
      rw [← Finset.sum_mul, hp_sum, one_mul]
    have h2 : ∑ ω : Fin M, p ω * (2 * frobInner (R_bar_emp - R k) (E_bar ω)) = 0 := by
      have hpull2 : ∑ ω : Fin M, p ω * (2 * frobInner (R_bar_emp - R k) (E_bar ω))
          = 2 * frobInner (R_bar_emp - R k) (∑ ω : Fin M, p ω • E_bar ω) := by
        symm
        rw [frobInner_sum_right, Finset.mul_sum]
        refine Finset.sum_congr rfl fun ω _ => by rw [frobInner_smul_right]; ring
      rw [hpull2, hEbar_mean, frobInner_zero_right, mul_zero]
    rw [h1, h2, add_zero, hEbar_var]
  -- Reweighted uniform flat estimator E_unif = (1/K) ∑ E_sec
  let E_unif : Fin M → Matrix (Fin D) (Fin D) ℝ :=
    fun ω => (1 / (K : ℝ)) • ∑ k : Fin K, E_sec k ω
  have hunif_split : ∀ ω : Fin M, unifFlatSampleEst n Y ω = R_bar_unif + E_unif ω := by
    intro ω
    unfold unifFlatSampleEst
    dsimp only [R_bar_unif, weightedCentroid, π_unif, E_unif]
    have hrew : ∀ k : Fin K, curvedSampleEst n Y k ω = R k + E_sec k ω := fun k => by
      rw [← hcurv_diff k ω]; abel
    simp_rw [hrew, Finset.sum_add_distrib, smul_add, Finset.smul_sum]
  have hEunif_mean : ∑ ω : Fin M, p ω • E_unif ω = 0 := by
    dsimp only [E_unif]
    ext a b
    simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.zero_apply, smul_eq_mul]
    have h1 : ∀ ω : Fin M, p ω * (1 / (K : ℝ) * ∑ k : Fin K, E_sec k ω a b)
        = (1 / (K : ℝ)) * ∑ k : Fin K, p ω * E_sec k ω a b := by
      intro ω
      rw [← mul_assoc, mul_comm (p ω), mul_assoc]
      congr 1
      exact Finset.mul_sum _ _ _
    simp_rw [h1]
    rw [← Finset.mul_sum, Finset.sum_comm]
    have hz : ∀ k : Fin K, ∑ ω : Fin M, p ω * E_sec k ω a b = 0 := fun k => by
      have hk := congrArg (fun A : Matrix (Fin D) (Fin D) ℝ => A a b) (hEsec_mean k)
      simpa [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul] using hk
    simp [hz]
  have hEunif_var : ∑ ω : Fin M, p ω * frobSq (E_unif ω)
      = ((1 / (K : ℝ) ^ 2) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * v_noise := by
    dsimp only [E_unif]
    simp_rw [frobSq_smul, frobSq_sum]
    have hpull : ∑ ω : Fin M, p ω * ((1 / (K : ℝ)) ^ 2 *
          ∑ k₁ : Fin K, ∑ k₂ : Fin K, frobInner (E_sec k₁ ω) (E_sec k₂ ω))
        = (1 / (K : ℝ)) ^ 2 *
          ∑ k₁ : Fin K, ∑ k₂ : Fin K, ∑ ω : Fin M, p ω * frobInner (E_sec k₁ ω) (E_sec k₂ ω) := by
      have h1 : ∀ ω : Fin M,
          p ω * ((1 / (K : ℝ)) ^ 2 *
              ∑ k₁ : Fin K, ∑ k₂ : Fin K, frobInner (E_sec k₁ ω) (E_sec k₂ ω))
            = (1 / (K : ℝ)) ^ 2 *
              ∑ k₁ : Fin K, ∑ k₂ : Fin K, p ω * frobInner (E_sec k₁ ω) (E_sec k₂ ω) := by
        intro ω
        rw [← mul_assoc, mul_comm (p ω), mul_assoc]
        congr 1
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun k₁ _ => Finset.mul_sum _ _ _
      simp_rw [h1]
      rw [← Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k₁ _ => Finset.sum_comm
    rw [hpull]
    have hinner : ∀ k₁ : Fin K,
        ∑ k₂ : Fin K, ∑ ω : Fin M, p ω * frobInner (E_sec k₁ ω) (E_sec k₂ ω)
          = v_noise / (n k₁ : ℝ) := by
      intro k₁
      rw [Finset.sum_eq_single k₁]
      · simp_rw [frobInner_self]; exact hcurv_sec k₁
      · intro k₂ _ hk2; exact hEsec_uncorr k₁ k₂ hk2.symm
      · intro hm; exact absurd (Finset.mem_univ k₁) hm
    simp_rw [hinner]
    have hsum_v : ∑ k₁ : Fin K, v_noise / (n k₁ : ℝ)
        = (∑ k₁ : Fin K, (1 : ℝ) / (n k₁ : ℝ)) * v_noise := by
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun k₁ _ => by ring
    rw [hsum_v]
    ring
  have hunif_sec : ∀ k : Fin K,
      ∑ ω : Fin M, p ω * frobSq (unifFlatSampleEst n Y ω - R k)
        = frobSq (R k - R_bar_unif)
          + ((1 / (K : ℝ) ^ 2) * ∑ j : Fin K, (1 : ℝ) / (n j : ℝ)) * v_noise := by
    intro k
    have hrew : ∀ ω : Fin M, unifFlatSampleEst n Y ω - R k = (R_bar_unif - R k) + E_unif ω := by
      intro ω; rw [hunif_split ω]; abel
    simp_rw [hrew, frobSq_add, mul_add, Finset.sum_add_distrib]
    have hflip : frobSq (R_bar_unif - R k) = frobSq (R k - R_bar_unif) := by
      have : R_bar_unif - R k = (-1 : ℝ) • (R k - R_bar_unif) := by ext a b; simp [sub_eq_add_neg]
      rw [this, frobSq_smul]; ring
    have h1 : ∑ ω : Fin M, p ω * frobSq (R_bar_unif - R k) = frobSq (R k - R_bar_unif) := by
      rw [← Finset.sum_mul, hp_sum, one_mul, hflip]
    have h2 : ∑ ω : Fin M, p ω * (2 * frobInner (R_bar_unif - R k) (E_unif ω)) = 0 := by
      have hpull2 : ∑ ω : Fin M, p ω * (2 * frobInner (R_bar_unif - R k) (E_unif ω))
          = 2 * frobInner (R_bar_unif - R k) (∑ ω : Fin M, p ω • E_unif ω) := by
        symm
        rw [frobInner_sum_right, Finset.mul_sum]
        refine Finset.sum_congr rfl fun ω _ => by rw [frobInner_smul_right]; ring
      rw [hpull2, hEunif_mean, frobInner_zero_right, mul_zero]
    rw [h1, h2, add_zero, hEunif_var]
  refine ⟨hv_nn, fun π => ?_, fun π hπ_sum => ?_, ?_⟩
  · unfold expectedCurvedRisk
    have hswap : ∑ ω : Fin M, p ω * ∑ k : Fin K, π k * frobSq (curvedSampleEst n Y k ω - R k)
        = ∑ k : Fin K, π k * ∑ ω : Fin M, p ω * frobSq (E_sec k ω) := by
      simp_rw [hcurv_diff, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun ω _ => by ring
    rw [hswap]
    simp_rw [hcurv_sec]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun k _ => by ring
  · unfold expectedFlatRisk
    have hswap : ∑ ω : Fin M, p ω * ∑ k : Fin K, π k * frobSq (flatSampleEst n Y ω - R k)
        = ∑ k : Fin K, π k * ∑ ω : Fin M, p ω * frobSq (flatSampleEst n Y ω - R k) := by
      simp_rw [Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun ω _ => by ring
    rw [hswap]
    simp_rw [hflat_sec, mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hπ_sum, one_mul]
  · unfold expectedUnifFlatRisk
    have hπ_unif_sum : ∑ k : Fin K, π_unif k = 1 := by
      dsimp only [π_unif]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      field_simp [hK_pos.ne']
    have hswap : ∑ ω : Fin M, p ω * ∑ k : Fin K, (1 / (K : ℝ)) * frobSq (unifFlatSampleEst n Y ω - R k)
        = ∑ k : Fin K, π_unif k * ∑ ω : Fin M, p ω * frobSq (unifFlatSampleEst n Y ω - R k) := by
      dsimp only [π_unif]
      simp_rw [Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun ω _ => by ring
    rw [hswap]
    simp_rw [hunif_sec, mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hπ_unif_sum, one_mul]
    rfl

/-- Explicit non-vacuity construction of the finite-ensemble zero-mean uncorrelated noise model for
EVERY `K ≥ 1`, positive sector counts `n k > 0`, matrix dimension `D ≥ 1`, and variance `v_noise ≥ 0`. -/
private lemma exists_finite_uncorrelated_noise_ensemble {K D : ℕ} (hK : 0 < K) (hD : 0 < D)
    (n : Fin K → ℕ) (hn : ∀ k, 0 < n k) (v_noise : ℝ) (hv : 0 ≤ v_noise) :
    ∃ (M : ℕ) (p : Fin M → ℝ) (E : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ),
      0 < M ∧ IsZeroMeanUncorrelatedNoise p n E v_noise := by
  classical
  set N := sectorTotal n
  have hN_pos : 0 < N := by
    let k0 : Fin K := ⟨0, hK⟩
    exact Finset.sum_pos' (fun k _ => Nat.zero_le _) ⟨k0, Finset.mem_univ k0, hn k0⟩
  have hM_pos : 0 < 2 * N := by omega
  have hD_pos : 0 < (D : ℝ) := Nat.cast_pos.mpr hD
  have hN_rpos : 0 < (N : ℝ) := Nat.cast_pos.mpr hN_pos
  have hcard : Fintype.card (Σ k : Fin K, Fin (n k)) = N := by
    simp [N, sectorTotal, Fintype.card_sigma, Fintype.card_fin]
  let e : (Σ k : Fin K, Fin (n k)) ≃ Fin N := Fintype.equivFinOfCardEq hcard
  let U₀ : Matrix (Fin D) (Fin D) ℝ :=
    Real.sqrt (v_noise / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)
  have hfrob_one : frobSq (1 : Matrix (Fin D) (Fin D) ℝ) = (D : ℝ) := by
    unfold frobSq
    have hrow : ∀ i : Fin D, ∑ j : Fin D, ((1 : Matrix (Fin D) (Fin D) ℝ) i j) ^ 2 = 1 := by
      intro i
      rw [Finset.sum_eq_single i]
      · simp
      · intro j _ hji; have hij : i ≠ j := hji.symm; simp [hij]
      · intro hm; exact absurd (Finset.mem_univ i) hm
    simp [hrow, Finset.sum_const, Finset.card_univ, Fintype.card_fin]
  have hfrob_U0 : frobSq U₀ = v_noise := by
    dsimp only [U₀]
    rw [frobSq_smul, hfrob_one, Real.sq_sqrt (div_nonneg hv (le_of_lt hD_pos))]
    field_simp [hD_pos.ne']
  let p : Fin (2 * N) → ℝ := fun _ => 1 / ((2 * N : ℕ) : ℝ)
  let E : ∀ k : Fin K, Fin (n k) → Fin (2 * N) → Matrix (Fin D) (Fin D) ℝ := fun k j ω =>
    let idx := (e ⟨k, j⟩).val
    if ω.val = idx then Real.sqrt (N : ℝ) • U₀
    else if ω.val = N + idx then -(Real.sqrt (N : ℝ) • U₀)
    else 0
  refine ⟨2 * N, p, E, hM_pos, ?_, ?_, ?_, ?_, ?_⟩
  · intro ω; dsimp only [p]; positivity
  · dsimp only [p]
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hne : ((2 * N : ℕ) : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM_pos.ne'
    field_simp [hne]
  · intro k j
    set idx := (e ⟨k, j⟩).val
    have hidx_lt : idx < N := (e ⟨k, j⟩).isLt
    let ω₁ : Fin (2 * N) := ⟨idx, by omega⟩
    let ω₂ : Fin (2 * N) := ⟨N + idx, by omega⟩
    have hω_ne : ω₁ ≠ ω₂ := by
      intro h; have := congrArg Fin.val h; dsimp only [ω₁, ω₂] at this; omega
    have hsub : ∑ ω : Fin (2 * N), p ω • E k j ω
        = ∑ ω ∈ ({ω₁, ω₂} : Finset (Fin (2 * N))), p ω • E k j ω := by
      symm
      refine Finset.sum_subset (Finset.subset_univ _) fun ω _ hω => ?_
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hω
      have h1 : ω.val ≠ idx := fun hv => hω.1 (Fin.ext hv)
      have h2 : ω.val ≠ N + idx := fun hv => hω.2 (Fin.ext hv)
      simp [E, idx, h1, h2]
    rw [hsub, Finset.sum_pair hω_ne]
    have hne1 : N + idx ≠ idx := by omega
    simp only [E, idx, ω₁, ω₂, ↓reduceIte, hne1, p, smul_neg]
    exact add_neg_cancel _
  · intro k₁ j₁ k₂ j₂ hne
    refine Finset.sum_eq_zero fun ω _ => ?_
    have he_ne : (e ⟨k₁, j₁⟩).val ≠ (e ⟨k₂, j₂⟩).val := fun hv =>
      hne (e.injective (Fin.ext hv))
    by_cases h1 : ω.val = (e ⟨k₁, j₁⟩).val
    · have h2a : ω.val ≠ (e ⟨k₂, j₂⟩).val := by omega
      have h2b : ω.val ≠ N + (e ⟨k₂, j₂⟩).val := by
        have hlt1 := (e ⟨k₁, j₁⟩).isLt; omega
      simp [E, h2a, h2b, frobInner_zero_right]
    · by_cases h1b : ω.val = N + (e ⟨k₁, j₁⟩).val
      · have h2a : ω.val ≠ (e ⟨k₂, j₂⟩).val := by
          have hlt2 := (e ⟨k₂, j₂⟩).isLt; omega
        have h2b : ω.val ≠ N + (e ⟨k₂, j₂⟩).val := by omega
        simp [E, h2a, h2b, frobInner_zero_right]
      · simp [E, h1, h1b, frobInner]
  · intro k j
    set idx := (e ⟨k, j⟩).val
    have hidx_lt : idx < N := (e ⟨k, j⟩).isLt
    let ω₁ : Fin (2 * N) := ⟨idx, by omega⟩
    let ω₂ : Fin (2 * N) := ⟨N + idx, by omega⟩
    have hω_ne : ω₁ ≠ ω₂ := by
      intro h; have := congrArg Fin.val h; dsimp only [ω₁, ω₂] at this; omega
    have hsub : ∑ ω : Fin (2 * N), p ω * frobSq (E k j ω)
        = ∑ ω ∈ ({ω₁, ω₂} : Finset (Fin (2 * N))), p ω * frobSq (E k j ω) := by
      symm
      refine Finset.sum_subset (Finset.subset_univ _) fun ω _ hω => ?_
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hω
      have h1 : ω.val ≠ idx := fun hv => hω.1 (Fin.ext hv)
      have h2 : ω.val ≠ N + idx := fun hv => hω.2 (Fin.ext hv)
      simp [E, idx, h1, h2, frobSq]
    rw [hsub, Finset.sum_pair hω_ne]
    have hne1 : N + idx ≠ idx := by omega
    have hfrob_neg : frobSq (-(Real.sqrt (N : ℝ) • U₀)) = frobSq (Real.sqrt (N : ℝ) • U₀) := by
      have : -(Real.sqrt (N : ℝ) • U₀) = (-1 : ℝ) • (Real.sqrt (N : ℝ) • U₀) := by ext a b; simp
      rw [this, frobSq_smul]; ring
    simp only [E, idx, ω₁, ω₂, ↓reduceIte, hne1, p, hfrob_neg, frobSq_smul,
      Real.sq_sqrt (le_of_lt hN_rpos), hfrob_U0]
    push_cast
    field_simp [hN_rpos.ne']
    ring

/-- **THEOREM 2 (TWO-STAGE SHRINKAGE BIAS ILLUSION & FINITE-SAMPLE CURVATURE–SNR THRESHOLD — `MotherPrimitive` HOLONOMY-ENERGY ROOTING).**
Formalizes both finite-sample failure modes of sector-indexed curved operator estimation:
1. **(a) Exact two-stage shrinkage bias illusion on noiseless constant-mean partitions (`d429 FV2 B2`):**
   For `K ≥ 1` sectors with positive sample sizes `n k > 0`, `N_w = ∑ n k`, global prior `M_0`,
   noiseless (population-level / constant-mean) sector cross-covariances `M_sec k = n k • μ_w`,
   and ridges `λ₁ > 0, λ₂ ≥ 0`:
   - one-stage static ridge `A_stat(λ₁)` retains prior weight `w_stat = λ₁ / (N_w + λ₁)`, whereas
     two-stage sector-to-static shrinkage `A_curv,k(λ₁, λ₂)` strictly dilutes the prior weight to
     `w_curv,k = (λ₂ / (n k + λ₂)) * w_stat < w_stat` for EVERY sector `k`;
   - whenever `μ_w ≠ M_0`, EVERY two-stage sector strictly beats the over-shrunk static estimator in
     Frobenius norm and in weighted squared error despite zero curvature;
   - the exact per-sector matched single-stage ridge `λ_eff,k = matchedSectorRidge N_w (n k) λ₁ λ₂ < λ₁`
     reproduces `A_curv,k` identically without any sectors, the single sector-independent uniform
     ridge `λ_unif = uniformStaticRidge N_w λ₁ λ₂ = λ₁ λ₂ / (N_w + λ₁ + λ₂)` matches or beats EVERY
     sector simultaneously (strictly `<` whenever `n k < N_w`, `0 < λ₂`, and `μ_w ≠ M_0`), and `λ = 0`
     recovers `μ_w` with exact zero error;
2. **(b) Finite-sample curvature–variance estimation-risk separation threshold (expressed in
   `MotherPrimitive` holonomy-energy units):**
   For `K ≥ 1` context sectors with positive integer counts `n k > 0` (`N_w = sectorTotal n`),
   orthogonal ground-truth sector operators `R k ∈ O(D)`, and finite-ensemble noisy observations
   `Y k j ω = R k + E k j ω` with zero-mean, pairwise-uncorrelated additive noise of variance
   `D_eff * σ²` (explicitly constructed for all `K ≥ 1, D ≥ 1, n > 0, D_eff ≥ 0, σ : ℝ`):
   - **(b1) General `MotherPrimitive` holonomy dispersion & centroid-shift identities:**
     for EVERY normalized weight vector `w : Fin K → ℝ` (`∑ w_k = 1`),
     `∑ k, w k * frobSq (R k - weightedCentroid w R) = holonomyCurvatureDispersion w R`
     (`≥ 0` when `w ≥ 0`; `= 0 ↔ ∀ k₁ k₂, R k₁ = R k₂` when `w > 0`), and the centroid shift
     `frobSq (R̄_emp - R̄_unif)` equals `- holonomyCurvatureDispersion (π_emp - π_unif) R`;
   - **(b2) Empirical-weighted (`π_emp k = n k / N_w`) exact risk & sharp curvature–SNR threshold:**
     `expectedFlatRisk p π_emp = Δ_emp + (D_eff * σ²) / N_w`,
     `expectedCurvedRisk p π_emp = (K * D_eff * σ²) / N_w`, hence
     `expectedCurvedRisk < expectedFlatRisk ↔ ((K - 1) * D_eff * σ²) / N_w < Δ_emp`
     and `expectedFlatRisk < expectedCurvedRisk ↔ Δ_emp < ((K - 1) * D_eff * σ²) / N_w`
     (in particular, flat strictly beats curved on ALL flat words `∀ k₁ k₂, R k₁ = R k₂` whenever
     `2 ≤ K` and `0 < D_eff * σ²`);
   - **(b3) Uniform-weighted (`π_unif k = 1 / K`) risk for BOTH properly reweighted `unifFlatSampleEst`
     and empirically pooled `flatSampleEst`, plus sharp AM–HM imbalance inflation:**
     - `K² / N_w ≤ ∑ k, 1 / n k` (equality iff `∀ k₁ k₂, n k₁ = n k₂`),
       `((K * D_eff * σ²) / N_w) ≤ expectedCurvedRisk p π_unif` (strict `<` when `0 < D_eff * σ²` and imbalanced);
     - against properly reweighted `unifFlatSampleEst` (zero centroid shift):
       `expectedUnifFlatRisk = Δ_unif + ((1 / K²) * ∑ 1/n_k) * (D_eff * σ²)`,
       `expectedCurvedRisk p π_unif < expectedUnifFlatRisk ↔ (((K - 1) / K²) * ∑ 1/n_k) * (D_eff * σ²) < Δ_unif`,
       and this variance threshold **strictly exceeds the balanced-size benchmark** `((K - 1) * D_eff * σ²) / N_w`
       at the same total count `N_w` whenever `0 < D_eff * σ²` and `∃ k₁ k₂, n k₁ ≠ n k₂`;
     - against empirically pooled `flatSampleEst` under `π_unif`:
       `expectedFlatRisk p π_unif = Δ_unif + frobSq (R̄_emp - R̄_unif) + (D_eff * σ²) / N_w`,
       with narrow variance-coefficient inflation `((K - 1) / N_w) ≤ (1 / K) * (∑ 1/n_k) - 1 / N_w`
       (strict `<` when imbalanced) and net `↔` criterion including the centroid-shift term
       `frobSq (R̄_emp - R̄_unif)`;
     - when `∀ k₁ k₂, n k₁ = n k₂`, `expectedFlatRisk p π_unif = expectedUnifFlatRisk = Δ_unif + (D_eff * σ²) / N_w`,
       `expectedCurvedRisk p π_unif = (K * D_eff * σ²) / N_w`, and both reduce to
       `((K - 1) * D_eff * σ²) / N_w < Δ_unif`. -/
theorem two_stage_shrinkage_illusion_and_curvature_snr_threshold :
    -- (a) Exact two-stage shrinkage bias illusion on noiseless constant-mean partitions
    (∀ {K D : ℕ}, 0 < K → ∀ (n : Fin K → ℝ), (∀ k, 0 < n k) →
      ∀ (M_0 μ_w : Matrix (Fin D) (Fin D) ℝ) (lam₁ lam₂ : ℝ),
        0 < lam₁ → 0 ≤ lam₂ →
        let N_w := ∑ k : Fin K, n k
        let M_sec : Fin K → Matrix (Fin D) (Fin D) ℝ := fun k => n k • μ_w
        let M_w := ∑ k : Fin K, M_sec k
        let A_stat := oneStageStatic M_w M_0 N_w lam₁
        let A_curv : Fin K → Matrix (Fin D) (Fin D) ℝ :=
          fun k => twoStageCurved (M_sec k) A_stat (n k) lam₂
        let w_stat := priorWeight N_w lam₁
        let lam_unif := uniformStaticRidge N_w lam₁ lam₂
        0 < N_w ∧
        M_w = N_w • μ_w ∧
        A_stat - μ_w = w_stat • (M_0 - μ_w) ∧
        oneStageStatic M_w M_0 N_w 0 = μ_w ∧
        (∀ k : Fin K,
          let w_curv := twoStagePriorWeight N_w (n k) lam₁ lam₂
          let lam_eff := matchedSectorRidge N_w (n k) lam₁ lam₂
          0 ≤ w_curv ∧ w_curv < w_stat ∧
          A_curv k - μ_w = w_curv • (M_0 - μ_w) ∧
          frobSq (A_curv k - μ_w) = w_curv ^ 2 * frobSq (M_0 - μ_w) ∧
          frobSq (A_stat - μ_w) = w_stat ^ 2 * frobSq (M_0 - μ_w) ∧
          (μ_w ≠ M_0 → frobNorm (A_curv k - μ_w) < frobNorm (A_stat - μ_w)) ∧
          0 ≤ lam_eff ∧ lam_eff < lam₁ ∧
          oneStageStatic M_w M_0 N_w lam_eff = A_curv k ∧
          priorWeight N_w lam_unif = (lam₂ / (N_w + lam₂)) * (lam₁ / (N_w + lam₁)) ∧
          priorWeight N_w lam_unif ≤ w_curv ∧
          frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) ≤ frobNorm (A_curv k - μ_w) ∧
          (n k < N_w → 0 < lam₂ → μ_w ≠ M_0 →
            frobNorm (oneStageStatic M_w M_0 N_w lam_unif - μ_w) < frobNorm (A_curv k - μ_w))) ∧
        (μ_w ≠ M_0 →
          (∑ k : Fin K, (n k / N_w) * frobSq (A_curv k - μ_w)) < frobSq (A_stat - μ_w)) ∧
        frobSq (oneStageStatic M_w M_0 N_w lam_unif - μ_w)
          ≤ ∑ k : Fin K, (n k / N_w) * frobSq (A_curv k - μ_w)) ∧
    -- (b) Finite-sample MotherPrimitive holonomy curvature-SNR separation threshold
    ((∀ {K D : ℕ}, 0 < K → 0 < D → ∀ (n : Fin K → ℕ), (∀ k, 0 < n k) →
        ∀ (D_eff σ : ℝ), 0 ≤ D_eff →
          ∃ (M : ℕ) (p : Fin M → ℝ) (E : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ),
            0 < M ∧ IsZeroMeanUncorrelatedNoise p n E (D_eff * σ ^ 2)) ∧
     (∀ {K D M : ℕ}, 0 < K → ∀ (n : Fin K → ℕ), (∀ k, 0 < n k) →
        ∀ (R : Fin K → Matrix (Fin D) (Fin D) ℝ), (∀ k, IsOrthogonal (R k)) →
        ∀ (p : Fin M → ℝ) (E : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ)
          (D_eff σ : ℝ),
          IsZeroMeanUncorrelatedNoise p n E (D_eff * σ ^ 2) →
          let N_w : ℝ := (sectorTotal n : ℝ)
          let Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ :=
            fun k j ω => R k + E k j ω
          let π_emp := empWeight n
          let π_unif : Fin K → ℝ := fun _ => 1 / (K : ℝ)
          let Δ_emp := holonomyCurvatureDispersion π_emp R
          let Δ_unif := holonomyCurvatureDispersion π_unif R
          let R_bar_emp := weightedCentroid π_emp R
          let R_bar_unif := weightedCentroid π_unif R
          -- (b1) General MotherPrimitive holonomy bias & centroid-shift identities
          0 < N_w ∧
          0 ≤ D_eff * σ ^ 2 ∧
          (∀ w : Fin K → ℝ, ∑ k : Fin K, w k = 1 →
            ∑ k : Fin K, w k * frobSq (R k - weightedCentroid w R) = holonomyCurvatureDispersion w R ∧
            ((∀ k, 0 ≤ w k) → 0 ≤ holonomyCurvatureDispersion w R) ∧
            ((∀ k, 0 < w k) →
              (holonomyCurvatureDispersion w R = 0 ↔ ∀ k₁ k₂ : Fin K, R k₁ = R k₂))) ∧
          frobSq (R_bar_emp - R_bar_unif)
            = - holonomyCurvatureDispersion (fun k => π_emp k - π_unif k) R ∧
          -- (b2) Empirical-weighted exact risk & sharp curvature-SNR threshold
          expectedFlatRisk p π_emp n R Y = Δ_emp + (D_eff * σ ^ 2) / N_w ∧
          expectedCurvedRisk p π_emp n R Y = ((K : ℝ) * (D_eff * σ ^ 2)) / N_w ∧
          (expectedCurvedRisk p π_emp n R Y < expectedFlatRisk p π_emp n R Y ↔
            (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w < Δ_emp) ∧
          (expectedFlatRisk p π_emp n R Y < expectedCurvedRisk p π_emp n R Y ↔
            Δ_emp < (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w) ∧
          ((∀ k₁ k₂ : Fin K, R k₁ = R k₂) → 2 ≤ K → 0 < D_eff * σ ^ 2 →
            expectedFlatRisk p π_emp n R Y < expectedCurvedRisk p π_emp n R Y) ∧
          -- (b3) Uniform-weighted risk (both reweighted unifFlat & mis-weighted flat) & AM-HM inflation
          (K : ℝ) ^ 2 / N_w ≤ ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) ∧
          ((K : ℝ) ^ 2 / N_w = ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) ↔
            ∀ k₁ k₂ : Fin K, n k₁ = n k₂) ∧
          expectedCurvedRisk p π_unif n R Y
            = ((1 / (K : ℝ)) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) ∧
          ((K : ℝ) * (D_eff * σ ^ 2)) / N_w ≤ expectedCurvedRisk p π_unif n R Y ∧
          (0 < D_eff * σ ^ 2 → (∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
            ((K : ℝ) * (D_eff * σ ^ 2)) / N_w < expectedCurvedRisk p π_unif n R Y) ∧
          expectedUnifFlatRisk p n R Y
            = Δ_unif + ((1 / (K : ℝ) ^ 2) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) ∧
          (expectedCurvedRisk p π_unif n R Y < expectedUnifFlatRisk p n R Y ↔
            (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) < Δ_unif) ∧
          (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w
            ≤ (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) ∧
          (0 < D_eff * σ ^ 2 → (∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
            (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w
              < (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2)) ∧
          expectedFlatRisk p π_unif n R Y
            = Δ_unif + frobSq (R_bar_emp - R_bar_unif) + (D_eff * σ ^ 2) / N_w ∧
          ((K : ℝ) - 1) / N_w ≤ (1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w ∧
          ((∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
            ((K : ℝ) - 1) / N_w < (1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w) ∧
          (expectedCurvedRisk p π_unif n R Y < expectedFlatRisk p π_unif n R Y ↔
            ((1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w) * (D_eff * σ ^ 2)
              < Δ_unif + frobSq (R_bar_emp - R_bar_unif)) ∧
          ((∀ k₁ k₂ : Fin K, n k₁ = n k₂) →
            expectedFlatRisk p π_unif n R Y = Δ_unif + (D_eff * σ ^ 2) / N_w ∧
            expectedUnifFlatRisk p n R Y = Δ_unif + (D_eff * σ ^ 2) / N_w ∧
            expectedCurvedRisk p π_unif n R Y = ((K : ℝ) * (D_eff * σ ^ 2)) / N_w ∧
            (expectedCurvedRisk p π_unif n R Y < expectedFlatRisk p π_unif n R Y ↔
              (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w < Δ_unif)))) := by
  refine ⟨fun hK n hn M_0 μ_w lam₁ lam₂ hlam₁ hlam₂ =>
      two_stage_shrinkage_part_a hK n hn M_0 μ_w lam₁ lam₂ hlam₁ hlam₂,
    ⟨fun hK hD n hn D_eff σ hDeff =>
      exists_finite_uncorrelated_noise_ensemble hK hD n hn (D_eff * σ ^ 2)
        (mul_nonneg hDeff (sq_nonneg σ)), ?_⟩⟩
  intro K D M hK n hn R hR p E D_eff σ hnoise
  dsimp only
  set N_w : ℝ := (sectorTotal n : ℝ)
  set Y : ∀ k : Fin K, Fin (n k) → Fin M → Matrix (Fin D) (Fin D) ℝ := fun k j ω => R k + E k j ω
  set π_emp := empWeight n
  set π_unif : Fin K → ℝ := fun _ => 1 / (K : ℝ)
  set Δ_emp := holonomyCurvatureDispersion π_emp R
  set Δ_unif := holonomyCurvatureDispersion π_unif R
  set R_bar_emp := weightedCentroid π_emp R
  set R_bar_unif := weightedCentroid π_unif R
  have hK_pos : 0 < (K : ℝ) := Nat.cast_pos.mpr hK
  have hK_ge1 : (1 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
  have hamhm := am_hm_sector_ineq hK n hn
  have hNw_pos : 0 < N_w := hamhm.1
  have hnk_pos : ∀ k : Fin K, 0 < (n k : ℝ) := fun k => Nat.cast_pos.mpr (hn k)
  have hπ_emp_pos : ∀ k : Fin K, 0 < π_emp k := fun k => div_pos (hnk_pos k) hNw_pos
  have hπ_emp_sum : ∑ k : Fin K, π_emp k = 1 := by
    dsimp only [π_emp, empWeight]
    rw [← Finset.sum_div]
    have hcast : ∑ k : Fin K, (n k : ℝ) = N_w := by
      dsimp only [N_w, sectorTotal]; push_cast; rfl
    rw [hcast, div_self hNw_pos.ne']
  have hπ_unif_sum : ∑ k : Fin K, π_unif k = 1 := by
    dsimp only [π_unif]
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hK_pos.ne']
  have hhol_emp := holonomy_dispersion_eq_centroid_variance π_emp hπ_emp_sum R hR
  have hhol_unif := holonomy_dispersion_eq_centroid_variance π_unif hπ_unif_sum R hR
  have hshift_hol := centroid_shift_eq_neg_holonomy_dispersion π_emp π_unif hπ_emp_sum hπ_unif_sum R hR
  have hrisk := expected_risk_exact_formulas hK n hn p R E (D_eff * σ ^ 2) hnoise
  have hv_nn : 0 ≤ D_eff * σ ^ 2 := hrisk.1
  have hflat_emp : expectedFlatRisk p π_emp n R Y = Δ_emp + (D_eff * σ ^ 2) / N_w := by
    rw [hrisk.2.2.1 π_emp hπ_emp_sum]
    have hflip : ∑ k : Fin K, π_emp k * frobSq (R_bar_emp - R k)
        = ∑ k : Fin K, π_emp k * frobSq (R k - R_bar_emp) := by
      refine Finset.sum_congr rfl fun k _ => ?_
      have hneg : R_bar_emp - R k = (-1 : ℝ) • (R k - R_bar_emp) := by ext a b; simp [sub_eq_add_neg]
      rw [hneg, frobSq_smul]; ring
    rw [hflip, hhol_emp.1]
  have hcurv_emp : expectedCurvedRisk p π_emp n R Y = ((K : ℝ) * (D_eff * σ ^ 2)) / N_w := by
    rw [hrisk.2.1 π_emp]
    have hsum : ∑ k : Fin K, π_emp k / (n k : ℝ) = (K : ℝ) / N_w := by
      have hpt : ∀ k : Fin K, π_emp k / (n k : ℝ) = 1 / N_w := fun k => by
        dsimp only [π_emp, empWeight, N_w]
        field_simp [(hnk_pos k).ne', hNw_pos.ne']
      simp_rw [hpt, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      ring
    rw [hsum]
    ring
  have hthr_emp_lt : expectedCurvedRisk p π_emp n R Y < expectedFlatRisk p π_emp n R Y ↔
      (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w < Δ_emp := by
    rw [hflat_emp, hcurv_emp]
    have hdiff : ((K : ℝ) * (D_eff * σ ^ 2)) / N_w - (D_eff * σ ^ 2) / N_w
        = (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w := by ring
    constructor <;> intro h <;> linarith
  have hthr_emp_gt : expectedFlatRisk p π_emp n R Y < expectedCurvedRisk p π_emp n R Y ↔
      Δ_emp < (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w := by
    rw [hflat_emp, hcurv_emp]
    have hdiff : ((K : ℝ) * (D_eff * σ ^ 2)) / N_w - (D_eff * σ ^ 2) / N_w
        = (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w := by ring
    constructor <;> intro h <;> linarith
  have hflat_wins_zero : (∀ k₁ k₂ : Fin K, R k₁ = R k₂) → 2 ≤ K → 0 < D_eff * σ ^ 2 →
      expectedFlatRisk p π_emp n R Y < expectedCurvedRisk p π_emp n R Y := by
    intro hconst hK2 hvpos
    rw [hthr_emp_gt]
    dsimp only [Δ_emp]
    rw [(hhol_emp.2.2 hπ_emp_pos).mpr hconst]
    have hKm1 : (0 : ℝ) < (K : ℝ) - 1 := by
      have : (2 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK2
      linarith
    exact div_pos (mul_pos hKm1 hvpos) hNw_pos
  have hflat_unif : expectedFlatRisk p π_unif n R Y
      = Δ_unif + frobSq (R_bar_emp - R_bar_unif) + (D_eff * σ ^ 2) / N_w := by
    rw [hrisk.2.2.1 π_unif hπ_unif_sum, centroid_bias_shift π_unif hπ_unif_sum R R_bar_emp, hhol_unif.1]
  have hcurv_unif : expectedCurvedRisk p π_unif n R Y
      = ((1 / (K : ℝ)) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) := by
    rw [hrisk.2.1 π_unif]
    congr 1
    dsimp only [π_unif]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => by ring
  have hunif_flat : expectedUnifFlatRisk p n R Y
      = Δ_unif + ((1 / (K : ℝ) ^ 2) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) := by
    rw [hrisk.2.2.2, hhol_unif.1]
  have hcoef_le : (K : ℝ) / N_w ≤ (1 / (K : ℝ)) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) := by
    have h1 := mul_le_mul_of_nonneg_left hamhm.2.1 (div_nonneg zero_le_one (le_of_lt hK_pos))
    have hlhs : (1 / (K : ℝ)) * ((K : ℝ) ^ 2 / N_w) = (K : ℝ) / N_w := by
      field_simp [hK_pos.ne', hNw_pos.ne']
    linarith
  have hcoef_lt : (∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
      (K : ℝ) / N_w < (1 / (K : ℝ)) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) := by
    rintro ⟨k₁, k₂, hne⟩
    have hstrict : (K : ℝ) ^ 2 / N_w < ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) := by
      refine lt_of_le_of_ne hamhm.2.1 ?_
      intro heq
      exact hne (hamhm.2.2.mp heq k₁ k₂)
    have h1 := mul_lt_mul_of_pos_left hstrict (div_pos one_pos hK_pos)
    have hlhs : (1 / (K : ℝ)) * ((K : ℝ) ^ 2 / N_w) = (K : ℝ) / N_w := by
      field_simp [hK_pos.ne', hNw_pos.ne']
    linarith
  have hcurv_unif_ge : ((K : ℝ) * (D_eff * σ ^ 2)) / N_w ≤ expectedCurvedRisk p π_unif n R Y := by
    rw [hcurv_unif]
    have h2 := mul_le_mul_of_nonneg_right hcoef_le hv_nn
    linarith [show (K : ℝ) / N_w * (D_eff * σ ^ 2) = (K : ℝ) * (D_eff * σ ^ 2) / N_w by ring]
  have hcurv_unif_gt : 0 < D_eff * σ ^ 2 → (∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
      ((K : ℝ) * (D_eff * σ ^ 2)) / N_w < expectedCurvedRisk p π_unif n R Y := by
    intro hv_pos himb
    rw [hcurv_unif]
    have h2 := mul_lt_mul_of_pos_right (hcoef_lt himb) hv_pos
    linarith [show (K : ℝ) / N_w * (D_eff * σ ^ 2) = (K : ℝ) * (D_eff * σ ^ 2) / N_w by ring]
  have hthr_unif_flat : expectedCurvedRisk p π_unif n R Y < expectedUnifFlatRisk p n R Y ↔
      (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) < Δ_unif := by
    rw [hcurv_unif, hunif_flat]
    have hdiff : ((1 / (K : ℝ)) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2)
          - ((1 / (K : ℝ) ^ 2) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2)
        = (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) := by
      field_simp [hK_pos.ne']
    constructor <;> intro h <;> linarith
  have hthr_unif_flat_ge : (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w
      ≤ (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) := by
    have h1 := mul_le_mul_of_nonneg_left hamhm.2.1
      (div_nonneg (sub_nonneg.mpr hK_ge1) (sq_nonneg (K : ℝ)))
    have hlhs : ((K : ℝ) - 1) / (K : ℝ) ^ 2 * ((K : ℝ) ^ 2 / N_w) = ((K : ℝ) - 1) / N_w := by
      field_simp [hK_pos.ne', hNw_pos.ne']
    have h1' : ((K : ℝ) - 1) / N_w ≤ ((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) := by
      rw [← hlhs]; exact h1
    have h2 := mul_le_mul_of_nonneg_right h1' hv_nn
    linarith [show ((K : ℝ) - 1) / N_w * (D_eff * σ ^ 2) = (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w by ring]
  have hthr_unif_flat_gt : 0 < D_eff * σ ^ 2 → (∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
      (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w
        < (((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2) := by
    intro hv_pos ⟨k₁, k₂, hne⟩
    have hK2 : 2 ≤ K := by
      by_contra hlt
      have hK1 : K = 1 := by omega
      subst hK1
      exact hne (congrArg n (Subsingleton.elim k₁ k₂))
    have hKm1 : (0 : ℝ) < (K : ℝ) - 1 := by
      have : (2 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK2
      linarith
    have hstrict : (K : ℝ) ^ 2 / N_w < ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) :=
      lt_of_le_of_ne hamhm.2.1 fun heq => hne (hamhm.2.2.mp heq k₁ k₂)
    have h1 := mul_lt_mul_of_pos_left hstrict (div_pos hKm1 (sq_pos_of_pos hK_pos))
    have hlhs : ((K : ℝ) - 1) / (K : ℝ) ^ 2 * ((K : ℝ) ^ 2 / N_w) = ((K : ℝ) - 1) / N_w := by
      field_simp [hK_pos.ne', hNw_pos.ne']
    have h1' : ((K : ℝ) - 1) / N_w < ((K : ℝ) - 1) / (K : ℝ) ^ 2 * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ) := by
      rw [← hlhs]; exact h1
    have h2 := mul_lt_mul_of_pos_right h1' hv_pos
    linarith [show ((K : ℝ) - 1) / N_w * (D_eff * σ ^ 2) = (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w by ring]
  have hvar_diff_le : ((K : ℝ) - 1) / N_w ≤ (1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w := by
    have : ((K : ℝ) - 1) / N_w = (K : ℝ) / N_w - 1 / N_w := by ring
    linarith
  have hvar_diff_lt : (∃ k₁ k₂ : Fin K, n k₁ ≠ n k₂) →
      ((K : ℝ) - 1) / N_w < (1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w := by
    intro himb
    have hlt := hcoef_lt himb
    have : ((K : ℝ) - 1) / N_w = (K : ℝ) / N_w - 1 / N_w := by ring
    linarith
  have hthr_unif : expectedCurvedRisk p π_unif n R Y < expectedFlatRisk p π_unif n R Y ↔
      ((1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w) * (D_eff * σ ^ 2)
        < Δ_unif + frobSq (R_bar_emp - R_bar_unif) := by
    rw [hflat_unif, hcurv_unif]
    have hrew : ((1 / (K : ℝ)) * (∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) - 1 / N_w) * (D_eff * σ ^ 2)
        = ((1 / (K : ℝ)) * ∑ k : Fin K, (1 : ℝ) / (n k : ℝ)) * (D_eff * σ ^ 2)
          - (D_eff * σ ^ 2) / N_w := by ring
    rw [hrew]
    constructor <;> intro h <;> linarith
  have heq_sizes : (∀ k₁ k₂ : Fin K, n k₁ = n k₂) →
      expectedFlatRisk p π_unif n R Y = Δ_unif + (D_eff * σ ^ 2) / N_w ∧
      expectedUnifFlatRisk p n R Y = Δ_unif + (D_eff * σ ^ 2) / N_w ∧
      expectedCurvedRisk p π_unif n R Y = ((K : ℝ) * (D_eff * σ ^ 2)) / N_w ∧
      (expectedCurvedRisk p π_unif n R Y < expectedFlatRisk p π_unif n R Y ↔
        (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w < Δ_unif) := by
    intro hall
    have hπ_eq : π_emp = π_unif := by
      funext k
      dsimp only [π_emp, empWeight, π_unif]
      have hNw_eq : (sectorTotal n : ℝ) = (K : ℝ) * (n k : ℝ) := by
        dsimp only [sectorTotal]
        have hcongr : ∑ j : Fin K, n j = ∑ _j : Fin K, n k :=
          Finset.sum_congr rfl fun j _ => hall j k
        rw [hcongr, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul]
        push_cast; ring
      rw [hNw_eq]
      field_simp [hK_pos.ne', (hnk_pos k).ne']
    have hRbar_eq : R_bar_emp = R_bar_unif := by
      dsimp only [R_bar_emp, R_bar_unif]; rw [hπ_eq]
    have hf_eq : expectedFlatRisk p π_unif n R Y = Δ_unif + (D_eff * σ ^ 2) / N_w := by
      rw [hflat_unif, hRbar_eq, sub_self]
      simp [frobSq]
    have huf_eq : expectedUnifFlatRisk p n R Y = Δ_unif + (D_eff * σ ^ 2) / N_w := by
      rw [hunif_flat, ← hamhm.2.2.mpr hall]
      dsimp only [N_w]
      field_simp [hK_pos.ne', hNw_pos.ne']
    have hc_eq : expectedCurvedRisk p π_unif n R Y = ((K : ℝ) * (D_eff * σ ^ 2)) / N_w := by
      rw [hcurv_unif, ← hamhm.2.2.mpr hall]
      dsimp only [N_w]
      field_simp [hK_pos.ne', hNw_pos.ne']
    refine ⟨hf_eq, huf_eq, hc_eq, ?_⟩
    rw [hf_eq, hc_eq]
    have hdiff : ((K : ℝ) * (D_eff * σ ^ 2)) / N_w - (D_eff * σ ^ 2) / N_w
        = (((K : ℝ) - 1) * (D_eff * σ ^ 2)) / N_w := by ring
    constructor <;> intro h <;> linarith
  exact ⟨hNw_pos, hv_nn,
    fun w hw => holonomy_dispersion_eq_centroid_variance w hw R hR,
    hshift_hol,
    hflat_emp, hcurv_emp, hthr_emp_lt, hthr_emp_gt, hflat_wins_zero,
    hamhm.2.1, hamhm.2.2, hcurv_unif, hcurv_unif_ge, hcurv_unif_gt,
    hunif_flat, hthr_unif_flat, hthr_unif_flat_ge, hthr_unif_flat_gt,
    hflat_unif, hvar_diff_le, hvar_diff_lt, hthr_unif, heq_sizes⟩

end TwoStageShrinkageAndCurvatureSNR

/-! ============================================================================
    CONCRETE NON-VACUITY, SHARPNESS & COUNTEREXAMPLE WITNESSES
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity & sharpness witness 1A for **Theorem 1**
(`asymmetric_whitening_metric_collapse_and_symmetric_rescue`, `D = 2` aligned anchor, `h ≠ q` decay,
exact tie at `κ = 32/7`, one-sided `G^{-1/2}` threshold `(32/7)²`, sub-dominant margin compression,
and both orthogonal `ρ = 0` and non-orthogonal `ρ ≠ 0` hub-suppression / takeover regimes):
- `u_dom = ![1, 0]`, `u_orth = ![0, 1]`, `P_dom = vecMulVec u_dom u_dom`, `q = ![4/5, 3/5]` (`a = 4/5, b = 3/5`),
  `q_sub_dom = ![3/5, 4/5]`, noisy pull `h_noisy = ![1, 1] ≠ q`;
- exercises `causalGramSum 1 (fun _ => u_dom) 4 = twoSubspaceBath 5 1 P_dom`, exact `κ_crit = 32/7`,
  collapse at `κ = 5 > 32/7`, exact boundary tie at `κ = 32/7`, non-collapse at `κ = 4 < 32/7`,
  no-inversion on `q_sub_dom` (`c ≤ b`), one-sided `G^{-1/2}` non-collapse at `κ = 5 < (32/7)²` vs
  collapse at `κ = 21 > (32/7)²`, exact `mahalCos G_5 u_dom q = (4/5) / √(61/25)` with `|mahalCos| < 4/5`,
  sub-dominant anchor compression `3/5 < mahalCos G_5 u_orth q < 1`, non-orthogonal `ρ = 3/5` universal
  minority recovery (`ε = 1, N_min = 10`) AND non-orthogonal `ρ = 4/5` majority takeover failure
  (`ε = 1, N_min = 1, N_maj = 100`), plus orthogonal `ρ = 0` balanced-query contrast (`mahalCos` ratio
  `√(11/101) < 1` vs cluster-summed majority advantage). -/
example :
    let u_dom : Fin 2 → ℝ := ![1, 0]
    let u_orth : Fin 2 → ℝ := ![0, 1]
    let u_min_rec : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let u_min_fail : Fin 2 → ℝ := ![4 / 5, 3 / 5]
    let P_dom := Matrix.vecMulVec u_dom u_dom
    let G_5 := twoSubspaceBath 5 1 P_dom
    let G_4 := twoSubspaceBath 4 1 P_dom
    let G_tie := twoSubspaceBath (32 / 7) 1 P_dom
    let W_5 := twoSubspaceInvSqrt 5 1 P_dom
    let q : Fin 2 → ℝ := ![4 / 5, 3 / 5]
    let q_sub_dom : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let h_noisy : Fin 2 → ℝ := ![1, 1]
    let G_hub := twoClusterBathCov 1 100 10 u_dom u_orth
    let G_nonorth_fail := twoClusterBathCov 1 100 1 u_dom u_min_fail
    -- Causal Gram-sum realization
    IsOrthProj P_dom ∧
    causalGramSum 1 (fun _ => u_dom) 4 = G_5 ∧
    -- Asymmetric G⁻¹ decay for h_noisy ≠ q
    |dotProduct (asymWhitenedVec G_5 h_noisy) (P_dom *ᵥ q)| ≤ (1 / 1) * (1 / 5) * (4 / 5) ∧
    -- Sharp threshold 32/7: collapse at κ = 5, exact tie at κ = 32/7, non-collapse at κ = 4
    rankInversionKappaCrit (4 / 5) (3 / 5) (4 / 5) = 32 / 7 ∧
    dotProduct (asymWhitenedVec G_5 q) q < dotProduct u_dom q ∧
    dotProduct u_dom q < dotProduct (unitVec q) q ∧
    dotProduct (asymWhitenedVec G_tie q) q = dotProduct u_dom q ∧
    dotProduct u_dom q < dotProduct (asymWhitenedVec G_4 q) q ∧
    -- No-inversion when c ≤ b (on q_sub_dom)
    dotProduct u_dom q_sub_dom < dotProduct (asymWhitenedVec G_5 q_sub_dom) q_sub_dom ∧
    -- One-sided G^{-1/2} threshold (32/7)²: non-collapse at κ = 5 vs collapse at κ = 21
    dotProduct u_dom q < dotProduct (asymSqrtWhitenedVec 5 1 P_dom q) q ∧
    dotProduct (asymSqrtWhitenedVec 21 1 P_dom q) q < dotProduct u_dom q ∧
    -- Symmetric G⁻¹ / G^{-1/2} rescue on G_5 + sub-dominant margin compression trade-off
    W_5ᵀ = W_5 ∧ W_5 * W_5 = G_5⁻¹ ∧
    unitCos (W_5 *ᵥ q) (W_5 *ᵥ q) = 1 ∧
    unitCos (W_5 *ᵥ u_dom) (W_5 *ᵥ q) = mahalCos G_5 u_dom q ∧
    mahalCos G_5 u_dom q = (4 / 5) / Real.sqrt (61 / 25) ∧
    mahalCos G_5 u_dom q < mahalCos G_5 q q ∧
    |mahalCos G_5 u_dom q| < |dotProduct u_dom q| ∧
    dotProduct u_orth q < mahalCos G_5 u_orth q ∧
    mahalCos G_5 u_orth q < 1 ∧
    -- Orthogonal ρ = 0 balanced-query scoring contrast
    mahalCos G_hub u_orth u_orth = 1 ∧
    mahalCos G_hub u_dom u_orth = 0 ∧
    mahalCos G_hub u_dom (u_dom + u_orth) / mahalCos G_hub u_orth (u_dom + u_orth)
      = Real.sqrt (11 / 101) ∧
    mahalCos G_hub u_dom (u_dom + u_orth) / mahalCos G_hub u_orth (u_dom + u_orth) < 1 ∧
    whitenedClusterScore G_hub 10 u_orth (u_dom + u_orth)
      < whitenedClusterScore G_hub 100 u_dom (u_dom + u_orth) ∧
    -- Non-orthogonal ρ = 3/5 universal minority recovery AND ρ = 4/5 takeover failure regime
    (∀ N_maj' : ℝ, 0 < N_maj' →
      let G' := twoClusterBathCov 1 N_maj' 10 u_dom u_min_rec
      whitenedClusterScore G' N_maj' u_dom u_min_rec
        < whitenedClusterScore G' 10 u_min_rec u_min_rec) ∧
    whitenedClusterScore G_nonorth_fail 1 u_min_fail u_min_fail
      < whitenedClusterScore G_nonorth_fail 100 u_dom u_min_fail := by
  dsimp only
  set u_dom : Fin 2 → ℝ := ![1, 0]
  set u_orth : Fin 2 → ℝ := ![0, 1]
  set u_min_rec : Fin 2 → ℝ := ![3 / 5, 4 / 5]
  set u_min_fail : Fin 2 → ℝ := ![4 / 5, 3 / 5]
  set P_dom := Matrix.vecMulVec u_dom u_dom
  set q : Fin 2 → ℝ := ![4 / 5, 3 / 5]
  set q_sub_dom : Fin 2 → ℝ := ![3 / 5, 4 / 5]
  set h_noisy : Fin 2 → ℝ := ![1, 1]
  have hv_orth : ∀ i j : Fin 1,
      dotProduct ((fun _ : Fin 1 => u_dom) i) ((fun _ : Fin 1 => u_dom) j) = if i = j then 1 else 0 := by
    intro i j; fin_cases i; fin_cases j; simp [u_dom, dotProduct, Fin.sum_univ_two]
  obtain ⟨⟨hA1, _hA2, hA3⟩, ⟨_hB1, hB2, hB3⟩⟩ := asymmetric_whitening_metric_collapse_and_symmetric_rescue
  have ha1 := hA1 (r := 1) (by omega) (fun _ : Fin 1 => u_dom) hv_orth 4 1
  have hP_eq : (∑ i : Fin 1, Matrix.vecMulVec ((fun _ : Fin 1 => u_dom) i) ((fun _ : Fin 1 => u_dom) i))
      = P_dom := by simp [P_dom]
  rw [hP_eq] at ha1
  obtain ⟨hP, hgram_raw, _⟩ := ha1
  have hgram : causalGramSum 1 (fun _ => u_dom) 4 = twoSubspaceBath 5 1 P_dom := by
    simpa [show (4 : ℝ) + 1 = 5 by norm_num] using hgram_raw
  obtain ⟨_, _, hW5_symm, _, hW5_sq, hG5_asym, hG5_q⟩ :=
    hA3 hP (by norm_num : (0 : ℝ) < 5) (by norm_num : (0 : ℝ) < 1)
  obtain ⟨_, _, _, _, _, _, hG4_q⟩ :=
    hA3 hP (by norm_num : (0 : ℝ) < 4) (by norm_num : (0 : ℝ) < 1)
  obtain ⟨_, _, _, _, _, _, hGtie_q⟩ :=
    hA3 hP (by norm_num : (0 : ℝ) < 32 / 7) (by norm_num : (0 : ℝ) < 1)
  obtain ⟨_, _, _, _, _, _, hG21_q⟩ :=
    hA3 hP (by norm_num : (0 : ℝ) < 21) (by norm_num : (0 : ℝ) < 1)
  have hq_unit : dotProduct q q = 1 := by simp [q, dotProduct, Fin.sum_univ_two]; norm_num
  have hq_dom_val : P_dom *ᵥ q = ![4 / 5, 0] := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, q, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hq_sub_val : (1 - P_dom) *ᵥ q = ![0, 3 / 5] := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, q, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hq_dom_ne : P_dom *ᵥ q ≠ 0 := by rw [hq_dom_val]; intro h; have := congrFun h 0; simp at this
  have hq_sub_ne : (1 - P_dom) *ᵥ q ≠ 0 := by rw [hq_sub_val]; intro h; have := congrFun h 1; simp at this
  have hu_dom_proj : P_dom *ᵥ u_dom = u_dom := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hu_orth_sub : (1 - P_dom) *ᵥ u_orth = u_orth := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, u_orth, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hu_dom_unit : dotProduct u_dom u_dom = 1 := by simp [u_dom, dotProduct, Fin.sum_univ_two]
  have hu_orth_unit : dotProduct u_orth u_orth = 1 := by simp [u_orth, dotProduct, Fin.sum_univ_two]
  have hmin_rec_unit : dotProduct u_min_rec u_min_rec = 1 := by
    simp [u_min_rec, dotProduct, Fin.sum_univ_two]; norm_num
  have hmin_fail_unit : dotProduct u_min_fail u_min_fail = 1 := by
    simp [u_min_fail, dotProduct, Fin.sum_univ_two]; norm_num
  have ha_val : euclidNorm (P_dom *ᵥ q) = 4 / 5 := by
    rw [hq_dom_val]; unfold euclidNorm
    have hdot : dotProduct (![4 / 5, 0] : Fin 2 → ℝ) ![4 / 5, 0] = (4 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [hdot, Real.sqrt_sq (by norm_num)]
  have hb_val : euclidNorm ((1 - P_dom) *ᵥ q) = 3 / 5 := by
    rw [hq_sub_val]; unfold euclidNorm
    have hdot : dotProduct (![0, 3 / 5] : Fin 2 → ℝ) ![0, 3 / 5] = (3 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [hdot, Real.sqrt_sq (by norm_num)]
  have hc_val : dotProduct u_dom q = 4 / 5 := by simp [u_dom, q, dotProduct, Fin.sum_univ_two]
  have hu_orth_q : dotProduct u_orth q = 3 / 5 := by simp [u_orth, q, dotProduct, Fin.sum_univ_two]
  -- h_noisy ≠ q decay witness
  have hh_dom_val : P_dom *ᵥ h_noisy = ![1, 0] := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, h_noisy, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hh_sub_val : (1 - P_dom) *ᵥ h_noisy = ![0, 1] := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, h_noisy, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hh_sub_ne : (1 - P_dom) *ᵥ h_noisy ≠ 0 := by
    rw [hh_sub_val]; intro h; have := congrFun h 1; simp at this
  have hh_dom_norm : euclidNorm (P_dom *ᵥ h_noisy) = 1 := by
    rw [hh_dom_val]; unfold euclidNorm; simp [dotProduct, Fin.sum_univ_two]
  have hh_sub_norm : euclidNorm ((1 - P_dom) *ᵥ h_noisy) = 1 := by
    rw [hh_sub_val]; unfold euclidNorm; simp [dotProduct, Fin.sum_univ_two]
  have h5_noisy_decay : |dotProduct (asymWhitenedVec (twoSubspaceBath 5 1 P_dom) h_noisy) (P_dom *ᵥ q)|
      ≤ (1 / 1) * (1 / 5) * (4 / 5) := by
    obtain ⟨_, _, _, hbd, _, _⟩ := hG5_asym q h_noisy hh_sub_ne
    rw [hh_dom_norm, hh_sub_norm, ha_val] at hbd
    simpa [show (5 : ℝ) / 1 = 5 by norm_num] using hbd
  -- Threshold 32/7 and all 3 cases (5, 32/7, 4)
  obtain ⟨_, _, _, _, _, _, _, h5_za, h5_dom, _⟩ := hG5_q q hq_unit hq_dom_ne hq_sub_ne
  obtain ⟨_, _, _, _, h4_score, _, _, h4_za, _, _⟩ := hG4_q q hq_unit hq_dom_ne hq_sub_ne
  obtain ⟨_, _, _, _, htie_score, _, _, _, _, _⟩ := hGtie_q q hq_unit hq_dom_ne hq_sub_ne
  obtain ⟨_, _, _, _, _, _, _, h21_za, _, _⟩ := hG21_q q hq_unit hq_dom_ne hq_sub_ne
  have hcrit : rankInversionKappaCrit (4 / 5) (3 / 5) (4 / 5) = 32 / 7 := by
    obtain ⟨hcrit_eq, _, _⟩ := h5_dom (by rw [ha_val, hb_val]; norm_num)
    rw [ha_val, hb_val] at hcrit_eq
    linarith [show (2 : ℝ) * (4 / 5 : ℝ) ^ 2 / ((4 / 5 : ℝ) ^ 2 - (3 / 5 : ℝ) ^ 2) = 32 / 7 by norm_num]
  obtain ⟨_, _, _, h5_iff, h5_sqrt_iff, _, h5_both⟩ := h5_za u_dom hu_dom_proj hu_dom_unit
  obtain ⟨_, _, _, h4_iff, _, _, _⟩ := h4_za u_dom hu_dom_proj hu_dom_unit
  obtain ⟨_, _, _, _, h21_sqrt_iff, _, _⟩ := h21_za u_dom hu_dom_proj hu_dom_unit
  have h5_col := h5_both (by rw [hb_val, hc_val]; norm_num)
    (by rw [ha_val, hb_val, hc_val, hcrit]; norm_num)
  have htie_eq : dotProduct (asymWhitenedVec (twoSubspaceBath (32 / 7) 1 P_dom) q) q = dotProduct u_dom q := by
    rw [htie_score, ha_val, hb_val, hc_val]
    have hrad : (4 / 5 : ℝ) ^ 2 + (32 / 7 / 1) ^ 2 * (3 / 5) ^ 2 = (20 / 7 : ℝ) ^ 2 := by norm_num
    rw [hrad, Real.sqrt_sq (by norm_num)]
    norm_num
  have h4_no_col : dotProduct u_dom q < dotProduct (asymWhitenedVec (twoSubspaceBath 4 1 P_dom) q) q := by
    rw [ha_val, hb_val, hc_val, hcrit] at h4_iff
    have hnot : ¬ (dotProduct (asymWhitenedVec (twoSubspaceBath 4 1 P_dom) q) q < 4 / 5) := by
      intro hlt; have := (h4_iff.mp hlt).2; norm_num at this
    have hne : dotProduct (asymWhitenedVec (twoSubspaceBath 4 1 P_dom) q) q ≠ 4 / 5 := by
      rw [h4_score, ha_val, hb_val]
      intro heq
      have hpos : 0 < Real.sqrt ((4 / 5 : ℝ) ^ 2 + (4 / 1) ^ 2 * (3 / 5) ^ 2) :=
        Real.sqrt_pos.mpr (by norm_num)
      have hmul := (div_eq_iff hpos.ne').mp heq
      have hsq' := congrArg (fun x : ℝ => x ^ 2) hmul
      rw [mul_pow, Real.sq_sqrt (by norm_num)] at hsq'
      norm_num at hsq'
    rw [hc_val]
    exact lt_of_le_of_ne (le_of_not_gt hnot) (Ne.symm hne)
  -- One-sided G^{-1/2} at κ = 5 (no collapse) vs κ = 21 (collapse)
  have h5_sqrt_no_col : dotProduct u_dom q < dotProduct (asymSqrtWhitenedVec 5 1 P_dom q) q := by
    rw [ha_val, hb_val, hc_val, hcrit] at h5_sqrt_iff
    have hnot : ¬ (dotProduct (asymSqrtWhitenedVec 5 1 P_dom q) q < 4 / 5) := by
      intro hlt; have := (h5_sqrt_iff.mp hlt).2; norm_num at this
    have hne : dotProduct (asymSqrtWhitenedVec 5 1 P_dom q) q ≠ 4 / 5 := by
      rw [asymSqrtWhitenedVec_eq_asymWhitenedVec hP (by norm_num) (by norm_num) q]
      have hex := (asymWhitenedVec_twoSubspace_exact hP (Real.sqrt_pos.mpr (by norm_num : (0 : ℝ) < 5))
        (Real.sqrt_pos.mpr (by norm_num : (0 : ℝ) < 1)) q q hq_sub_ne).2.2.1
      rw [hex, ← euclidNorm_sq (P_dom *ᵥ q), ← euclidNorm_sq ((1 - P_dom) *ᵥ q), ha_val, hb_val,
        Real.sqrt_one, div_one, Real.sq_sqrt (by norm_num)]
      intro heq
      have hpos : 0 < Real.sqrt ((4 / 5 : ℝ) ^ 2 + 5 * (3 / 5) ^ 2) := Real.sqrt_pos.mpr (by norm_num)
      have hmul := (div_eq_iff hpos.ne').mp heq
      have hsq' := congrArg (fun x : ℝ => x ^ 2) hmul
      rw [mul_pow, Real.sq_sqrt (by norm_num)] at hsq'
      have hsq5 : (Real.sqrt 5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
      have hlin : (288 / 625 : ℝ) * Real.sqrt 5 = 315 / 625 := by
        have hstep : ((4 / 5 : ℝ) ^ 2 + Real.sqrt 5 * (3 / 5) ^ 2) ^ 2
            = 256 / 625 + (288 / 625) * Real.sqrt 5 + (81 / 625) * (Real.sqrt 5) ^ 2 := by ring
        rw [hstep, hsq5] at hsq'
        linarith
      have hlin_sq := congrArg (fun x : ℝ => x ^ 2) hlin
      rw [mul_pow, hsq5] at hlin_sq
      norm_num at hlin_sq
    rw [hc_val]
    exact lt_of_le_of_ne (le_of_not_gt hnot) (Ne.symm hne)
  have h21_sqrt_col : dotProduct (asymSqrtWhitenedVec 21 1 P_dom q) q < dotProduct u_dom q := by
    rw [ha_val, hb_val, hc_val, hcrit] at h21_sqrt_iff
    rw [hc_val]
    exact h21_sqrt_iff.mpr ⟨by norm_num, by norm_num⟩
  -- No-inversion on q_sub_dom (c ≤ b)
  have hqsub_unit : dotProduct q_sub_dom q_sub_dom = 1 := by
    simp [q_sub_dom, dotProduct, Fin.sum_univ_two]; norm_num
  have hqsub_dom_val : P_dom *ᵥ q_sub_dom = ![3 / 5, 0] := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, q_sub_dom, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hqsub_sub_val : (1 - P_dom) *ᵥ q_sub_dom = ![0, 4 / 5] := by
    ext i; fin_cases i <;> simp [P_dom, u_dom, q_sub_dom, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hqsub_dom_ne : P_dom *ᵥ q_sub_dom ≠ 0 := by
    rw [hqsub_dom_val]; intro h; have := congrFun h 0; simp at this
  have hqsub_sub_ne : (1 - P_dom) *ᵥ q_sub_dom ≠ 0 := by
    rw [hqsub_sub_val]; intro h; have := congrFun h 1; simp at this
  have ha_sub_val : euclidNorm (P_dom *ᵥ q_sub_dom) = 3 / 5 := by
    rw [hqsub_dom_val]; unfold euclidNorm
    have hdot : dotProduct (![3 / 5, 0] : Fin 2 → ℝ) ![3 / 5, 0] = (3 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [hdot, Real.sqrt_sq (by norm_num)]
  have hb_sub_val : euclidNorm ((1 - P_dom) *ᵥ q_sub_dom) = 4 / 5 := by
    rw [hqsub_sub_val]; unfold euclidNorm
    have hdot : dotProduct (![0, 4 / 5] : Fin 2 → ℝ) ![0, 4 / 5] = (4 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [hdot, Real.sqrt_sq (by norm_num)]
  have hc_sub_val : dotProduct u_dom q_sub_dom = 3 / 5 := by
    simp [u_dom, q_sub_dom, dotProduct, Fin.sum_univ_two]
  have h5_no_inv : dotProduct u_dom q_sub_dom
      < dotProduct (asymWhitenedVec (twoSubspaceBath 5 1 P_dom) q_sub_dom) q_sub_dom := by
    obtain ⟨_, _, _, _, hscore_s, _, _, hza_s, _, _⟩ :=
      hG5_q q_sub_dom hqsub_unit hqsub_dom_ne hqsub_sub_ne
    obtain ⟨_, _, _, hiff_s, _, _, _⟩ := hza_s u_dom hu_dom_proj hu_dom_unit
    rw [hb_sub_val, hc_sub_val] at hiff_s
    have hnot : ¬ (dotProduct (asymWhitenedVec (twoSubspaceBath 5 1 P_dom) q_sub_dom) q_sub_dom < 3 / 5) := by
      intro hlt; have := (hiff_s.mp hlt).1; norm_num at this
    have hne : dotProduct (asymWhitenedVec (twoSubspaceBath 5 1 P_dom) q_sub_dom) q_sub_dom ≠ 3 / 5 := by
      rw [hscore_s, ha_sub_val, hb_sub_val]
      intro heq
      have hpos : 0 < Real.sqrt ((3 / 5 : ℝ) ^ 2 + (5 / 1) ^ 2 * (4 / 5) ^ 2) :=
        Real.sqrt_pos.mpr (by norm_num)
      have hmul := (div_eq_iff hpos.ne').mp heq
      have hsq' := congrArg (fun x : ℝ => x ^ 2) hmul
      rw [mul_pow, Real.sq_sqrt (by norm_num)] at hsq'
      norm_num at hsq'
    rw [hc_sub_val]
    exact lt_of_le_of_ne (le_of_not_gt hnot) (Ne.symm hne)
  -- Symmetric G⁻¹ rescue & sub-dominant margin compression on G_5
  obtain ⟨hB2_fin, _, _⟩ := hB2 hP (by norm_num : (0 : ℝ) < 1) q hq_unit hq_dom_ne hq_sub_ne
  obtain ⟨hW5_qq, hG5_qq, hG5_dom_all, hG5_sub_all, _, _, _, _⟩ := hB2_fin (by norm_num : (0 : ℝ) < 5)
  obtain ⟨hW5_za, hG5_za_eq, hG5_za_lt, hG5_sup⟩ := hG5_dom_all u_dom hu_dom_proj hu_dom_unit
  obtain ⟨hG5_zs_eq, hG5_zs_lt⟩ := hG5_sub_all u_orth hu_orth_sub hu_orth_unit
  have hG5_za_num : mahalCos (twoSubspaceBath 5 1 P_dom) u_dom q = (4 / 5) / Real.sqrt (61 / 25) := by
    rw [hG5_za_eq, hc_val, ha_val, hb_val]
    norm_num
  have hG5_sub_gt : dotProduct u_orth q < mahalCos (twoSubspaceBath 5 1 P_dom) u_orth q := by
    rw [hG5_zs_eq, hu_orth_q, ha_val, hb_val]
    have hsqrt_lt1 : Real.sqrt ((3 / 5 : ℝ) ^ 2 + (4 / 5) ^ 2 / (5 / 1)) < 1 := by
      conv_rhs => rw [← Real.sqrt_one]
      exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
    have hsqrt_pos : 0 < Real.sqrt ((3 / 5 : ℝ) ^ 2 + (4 / 5) ^ 2 / (5 / 1)) :=
      Real.sqrt_pos.mpr (by norm_num)
    exact (lt_div_iff₀ hsqrt_pos).mpr (mul_lt_of_lt_one_right (by norm_num) hsqrt_lt1)
  -- Hub suppression: orthogonal ρ = 0 + non-orthogonal ρ = 3/5 recovery + ρ = 4/5 takeover
  obtain ⟨_, _, _, _, hhub_orth⟩ := hB3 1 100 10 (by norm_num) (by norm_num) (by norm_num)
    u_dom u_orth hu_dom_unit hu_orth_unit
  have hρ0 : dotProduct u_dom u_orth = 0 := by simp [u_dom, u_orth, dotProduct, Fin.sum_univ_two]
  obtain ⟨hcos_mm, hcos_mn, hcos_rat, hcos_lt_clus⟩ := hhub_orth hρ0
  obtain ⟨hcos_lt1, hclus_maj_gt⟩ := hcos_lt_clus (by norm_num)
  obtain ⟨_, _, _, hnonorth_univ, _⟩ := hB3 1 100 10 (by norm_num) (by norm_num) (by norm_num)
    u_dom u_min_rec hu_dom_unit hmin_rec_unit
  have hρ_rec : dotProduct u_dom u_min_rec = 3 / 5 := by
    simp [u_dom, u_min_rec, dotProduct, Fin.sum_univ_two]
  have hall_rec := hnonorth_univ.mpr (by rw [hρ_rec]; norm_num)
  obtain ⟨_, _, hfail_iff, _, _⟩ := hB3 1 100 1 (by norm_num) (by norm_num) (by norm_num)
    u_dom u_min_fail hu_dom_unit hmin_fail_unit
  have hρ_fail : dotProduct u_dom u_min_fail = 4 / 5 := by
    simp [u_dom, u_min_fail, dotProduct, Fin.sum_univ_two]
  have hnonorth_takeover : whitenedClusterScore (twoClusterBathCov 1 100 1 u_dom u_min_fail) 1 u_min_fail u_min_fail
      < whitenedClusterScore (twoClusterBathCov 1 100 1 u_dom u_min_fail) 100 u_dom u_min_fail := by
    have hnot : ¬ (whitenedClusterScore (twoClusterBathCov 1 100 1 u_dom u_min_fail) 100 u_dom u_min_fail
        < whitenedClusterScore (twoClusterBathCov 1 100 1 u_dom u_min_fail) 1 u_min_fail u_min_fail) := by
      intro hlt; have := hfail_iff.mp hlt; rw [hρ_fail] at this; norm_num at this
    have hhub_raw := inverse_bath_covariance_whitening_hub_suppression 1 100 1
      (by norm_num) (by norm_num) (by norm_num) u_dom u_min_fail hu_dom_unit hmin_fail_unit
    have hdiff := hhub_raw.2.2.1.1
    have hΔ_pos := hhub_raw.1.2.2.2.1
    rw [hρ_fail] at hdiff hΔ_pos
    have hnum_neg : (100 : ℝ) * (1 * (1 - (4 / 5 : ℝ) ^ 2) - 1 * (4 / 5)) + 1 * 1 < 0 := by norm_num
    have hdiv_neg : ((100 : ℝ) * (1 * (1 - (4 / 5 : ℝ) ^ 2) - 1 * (4 / 5)) + 1 * 1)
        / ((100 + 1) * (1 + 1) - 100 * 1 * (4 / 5 : ℝ) ^ 2) < 0 :=
      div_neg_of_neg_of_pos hnum_neg hΔ_pos
    linarith
  exact ⟨hP, hgram, h5_noisy_decay, hcrit, h5_col.1, h5_col.2, htie_eq, h4_no_col, h5_no_inv,
    h5_sqrt_no_col, h21_sqrt_col, hW5_symm, hW5_sq, hW5_qq, hW5_za, hG5_za_num, hG5_za_lt,
    (hG5_sup (by norm_num)).2 (by rw [hc_val]; norm_num),
    hG5_sub_gt, by rwa [hG5_qq] at hG5_zs_lt,
    hcos_mm, hcos_mn,
    by simpa [show ((10 : ℝ) + 1) / ((100 : ℝ) + 1) = 11 / 101 by norm_num] using hcos_rat,
    hcos_lt1, hclus_maj_gt, hall_rec, hnonorth_takeover⟩

/-- Non-vacuity witness 1B for **Theorem 1** (`D = 3`, `r = 2` causalGramSum, strictly interior
`b < c < a` dominant anchor, finite dominant-vocabulary top-1 criterion, AND general 3-eigenvalue
non-two-subspace `G.PosDef` universal pullback clause `(b1)`):
- `v = ![e₀, e₁]` in `ℝ³` (`r = 2`), `P_dom = diag(1, 1, 0)` realized by `causalGramSum` over `2 * n_dom` steps;
- `q = ![96/125, 28/125, 3/5]` (`a = 4/5, b = 3/5`), `z_a = ![1, 0, 0]` (`c = 96/125`, strictly `b < c < a`!):
  no inversion at `κ = 5` (`n_dom = 4, ε = 1`), strict inversion at `κ = 6` (`n_dom = 5, ε = 1`),
  and exercises the finite-vocabulary `V = {z_a}` top-1 equivalence;
- `G_diag = Matrix.diagonal ![1, 2, 3]` (3 distinct eigenvalues — NOT a two-subspace bath!) exercises
  `(b1)` symmetric `PosDef` inverse square root `W`, unconditional pullback `unitCos (W *ᵥ x) (W *ᵥ y) = mahalCos G_diag x y`,
  and strict global maximum `mahalCos G_diag x y < 1 = mahalCos G_diag y y`. -/
example :
    let v : Fin 2 → Fin 3 → ℝ := ![![1, 0, 0], ![0, 1, 0]]
    let P_dom := ∑ i : Fin 2, Matrix.vecMulVec (v i) (v i)
    let q : Fin 3 → ℝ := ![96 / 125, 28 / 125, 3 / 5]
    let z_a : Fin 3 → ℝ := ![1, 0, 0]
    let G_5 := twoSubspaceBath 5 1 P_dom
    let G_6 := twoSubspaceBath 6 1 P_dom
    let G_diag : Matrix (Fin 3) (Fin 3) ℝ := Matrix.diagonal ![1, 2, 3]
    let x_g : Fin 3 → ℝ := ![1, 0, 0]
    let y_g : Fin 3 → ℝ := ![1, 1, 1]
    -- r = 2 causalGramSum realizations for both G_5 (n_dom = 4) and G_6 (n_dom = 5)
    IsOrthProj P_dom ∧
    causalGramSum 1 (fun τ => v ⟨τ % 2, Nat.mod_lt τ (by omega)⟩) (2 * 4) = G_5 ∧
    causalGramSum 1 (fun τ => v ⟨τ % 2, Nat.mod_lt τ (by omega)⟩) (2 * 5) = G_6 ∧
    -- Interior b < c < a: no inversion at κ = 5, strict inversion at κ = 6, plus V = {z_a} top-1
    (3 / 5 : ℝ) < dotProduct z_a q ∧
    dotProduct z_a q < euclidNorm (P_dom *ᵥ q) ∧
    (∀ z ∈ ({z_a} : Finset (Fin 3 → ℝ)), dotProduct z q ≤ dotProduct (asymWhitenedVec G_5 q) q) ∧
    dotProduct (asymWhitenedVec G_6 q) q < dotProduct z_a q ∧
    -- General 3-eigenvalue G.PosDef universal pullback (b1)
    (∃ W : Matrix (Fin 3) (Fin 3) ℝ,
      Wᵀ = W ∧ W.PosDef ∧ W * W = G_diag⁻¹ ∧
      unitCos (W *ᵥ x_g) (W *ᵥ y_g) = mahalCos G_diag x_g y_g ∧
      mahalCos G_diag x_g y_g < mahalCos G_diag y_g y_g) := by
  dsimp only
  set v : Fin 2 → Fin 3 → ℝ := ![![1, 0, 0], ![0, 1, 0]]
  set P_dom := ∑ i : Fin 2, Matrix.vecMulVec (v i) (v i)
  set q : Fin 3 → ℝ := ![96 / 125, 28 / 125, 3 / 5]
  set z_a : Fin 3 → ℝ := ![1, 0, 0]
  set G_diag : Matrix (Fin 3) (Fin 3) ℝ := Matrix.diagonal ![1, 2, 3]
  set x_g : Fin 3 → ℝ := ![1, 0, 0]
  set y_g : Fin 3 → ℝ := ![1, 1, 1]
  obtain ⟨⟨hA1, _, hA3⟩, ⟨hB1, _, _⟩⟩ := asymmetric_whitening_metric_collapse_and_symmetric_rescue
  have hv_orth : ∀ i j : Fin 2, dotProduct (v i) (v j) = if i = j then 1 else 0 := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [v, dotProduct, Fin.sum_univ_three]
  obtain ⟨hP, hgram5_raw, _⟩ := hA1 (r := 2) (by omega) v hv_orth 4 1
  obtain ⟨_, hgram6_raw, _⟩ := hA1 (r := 2) (by omega) v hv_orth 5 1
  have hgram5 : causalGramSum 1 (fun τ => v ⟨τ % 2, Nat.mod_lt τ (by omega)⟩) (2 * 4)
      = twoSubspaceBath 5 1 P_dom := by
    simpa [P_dom, Fin.sum_univ_two, show (4 : ℝ) + 1 = 5 by norm_num] using hgram5_raw
  have hgram6 : causalGramSum 1 (fun τ => v ⟨τ % 2, Nat.mod_lt τ (by omega)⟩) (2 * 5)
      = twoSubspaceBath 6 1 P_dom := by
    simpa [P_dom, Fin.sum_univ_two, show (5 : ℝ) + 1 = 6 by norm_num] using hgram6_raw
  have hq_unit : dotProduct q q = 1 := by simp [q, dotProduct, Fin.sum_univ_three]; norm_num
  have hq_dom_val : P_dom *ᵥ q = ![96 / 125, 28 / 125, 0] := by
    ext i; fin_cases i <;> simp [P_dom, v, q, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
      Fin.sum_univ_three]
  have hq_sub_val : (1 - P_dom) *ᵥ q = ![0, 0, 3 / 5] := by
    ext i; fin_cases i <;> simp [P_dom, v, q, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
      Fin.sum_univ_three]
  have hq_dom_ne : P_dom *ᵥ q ≠ 0 := by rw [hq_dom_val]; intro h; have := congrFun h 0; simp at this
  have hq_sub_ne : (1 - P_dom) *ᵥ q ≠ 0 := by rw [hq_sub_val]; intro h; have := congrFun h 2; simp at this
  have hza_dom : P_dom *ᵥ z_a = z_a := by
    ext i; fin_cases i <;> simp [P_dom, v, z_a, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
      Fin.sum_univ_three]
  have hza_unit : dotProduct z_a z_a = 1 := by simp [z_a, dotProduct, Fin.sum_univ_three]
  have ha_val : euclidNorm (P_dom *ᵥ q) = 4 / 5 := by
    rw [hq_dom_val]; unfold euclidNorm
    have hdot : dotProduct (![96 / 125, 28 / 125, 0] : Fin 3 → ℝ) ![96 / 125, 28 / 125, 0]
        = (4 / 5 : ℝ) ^ 2 := by simp [dotProduct, Fin.sum_univ_three]; norm_num
    rw [hdot, Real.sqrt_sq (by norm_num)]
  have hb_val : euclidNorm ((1 - P_dom) *ᵥ q) = 3 / 5 := by
    rw [hq_sub_val]; unfold euclidNorm
    have hdot : dotProduct (![0, 0, 3 / 5] : Fin 3 → ℝ) ![0, 0, 3 / 5] = (3 / 5 : ℝ) ^ 2 := by
      simp [dotProduct, Fin.sum_univ_three]; norm_num
    rw [hdot, Real.sqrt_sq (by norm_num)]
  have hc_val : dotProduct z_a q = 96 / 125 := by simp [z_a, q, dotProduct, Fin.sum_univ_three]
  -- Bound κ_crit(4/5, 3/5, 96/125) ∈ (5, 6) cleanly via √(1 - (96/125)²) ∈ (79/125, 81/125)
  have hcrit_gt5 : 5 < rankInversionKappaCrit (4 / 5) (3 / 5) (96 / 125) := by
    unfold rankInversionKappaCrit
    have hsq_lo : (79 / 125 : ℝ) < Real.sqrt (1 - (96 / 125 : ℝ) ^ 2) := by
      rw [← Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 79 / 125)]
      exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
    have hden_pos : (0 : ℝ) < (3 / 5 : ℝ) * ((96 / 125 : ℝ) ^ 2 - (3 / 5 : ℝ) ^ 2) := by norm_num
    rw [lt_div_iff₀ hden_pos]
    nlinarith
  have hcrit_lt6 : rankInversionKappaCrit (4 / 5) (3 / 5) (96 / 125) < 6 := by
    unfold rankInversionKappaCrit
    have hsq_hi : Real.sqrt (1 - (96 / 125 : ℝ) ^ 2) < 81 / 125 := by
      rw [← Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 81 / 125)]
      exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
    have hden_pos : (0 : ℝ) < (3 / 5 : ℝ) * ((96 / 125 : ℝ) ^ 2 - (3 / 5 : ℝ) ^ 2) := by norm_num
    rw [div_lt_iff₀ hden_pos]
    nlinarith
  obtain ⟨_, _, _, _, _, _, hG5_q⟩ := hA3 hP (by norm_num : (0 : ℝ) < 5) (by norm_num : (0 : ℝ) < 1)
  obtain ⟨_, _, _, _, _, _, hG6_q⟩ := hA3 hP (by norm_num : (0 : ℝ) < 6) (by norm_num : (0 : ℝ) < 1)
  obtain ⟨_, _, _, _, _, _, _, _, _, hG5_V⟩ := hG5_q q hq_unit hq_dom_ne hq_sub_ne
  obtain ⟨_, _, _, _, _, _, _, hG6_za, _, _⟩ := hG6_q q hq_unit hq_dom_ne hq_sub_ne
  have htop5 : ∀ z ∈ ({z_a} : Finset (Fin 3 → ℝ)),
      dotProduct z q ≤ dotProduct (asymWhitenedVec (twoSubspaceBath 5 1 P_dom) q) q := by
    refine (hG5_V {z_a} fun z hz => by
      rw [Finset.mem_singleton] at hz; subst hz; exact ⟨hza_dom, hza_unit⟩).mpr ?_
    intro z hz
    rw [Finset.mem_singleton] at hz; subst hz
    rw [ha_val, hb_val, hc_val]
    rintro ⟨_, hgt⟩
    linarith
  have hinv6 : dotProduct (asymWhitenedVec (twoSubspaceBath 6 1 P_dom) q) q < dotProduct z_a q := by
    obtain ⟨_, _, _, h6_iff, _, _, _⟩ := hG6_za z_a hza_dom hza_unit
    rw [ha_val, hb_val, hc_val] at h6_iff
    rw [hc_val]
    exact h6_iff.mpr ⟨by norm_num, by linarith⟩
  -- General 3-eigenvalue diagonal G_diag PosDef witness (b1)
  have hGdiag_pd : G_diag.PosDef := by
    have hH : G_diag.IsHermitian := by
      rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]
      exact Matrix.diagonal_transpose _
    refine Matrix.PosDef.of_dotProduct_mulVec_pos hH fun u hu => ?_
    have hq_exp : star u ⬝ᵥ (G_diag *ᵥ u) = 1 * (u 0) ^ 2 + 2 * (u 1) ^ 2 + 3 * (u 2) ^ 2 := by
      simp [G_diag, star_trivial, dotProduct, Matrix.mulVec_diagonal, Fin.sum_univ_three]
      ring
    rw [hq_exp]
    have hex : u 0 ≠ 0 ∨ u 1 ≠ 0 ∨ u 2 ≠ 0 := by
      by_contra h
      push Not at h
      obtain ⟨h0, h1, h2⟩ := h
      apply hu; ext i; fin_cases i
      · exact h0
      · exact h1
      · exact h2
    rcases hex with h0 | h1 | h2
    · nlinarith [sq_pos_of_pos (abs_pos.mpr h0), sq_abs (u 0), sq_nonneg (u 1), sq_nonneg (u 2)]
    · nlinarith [sq_pos_of_pos (abs_pos.mpr h1), sq_abs (u 1), sq_nonneg (u 0), sq_nonneg (u 2)]
    · nlinarith [sq_pos_of_pos (abs_pos.mpr h2), sq_abs (u 2), sq_nonneg (u 0), sq_nonneg (u 1)]
  obtain ⟨⟨W, hWs, hWpd, hWsq⟩, hpull, hcs⟩ := hB1 G_diag hGdiag_pd
  have hx_ne : x_g ≠ 0 := by intro h; have := congrFun h 0; simp [x_g] at this
  have hy_ne : y_g ≠ 0 := by intro h; have := congrFun h 0; simp [y_g] at this
  have hnc : ∀ α : ℝ, 0 < α → x_g ≠ α • y_g := fun α hα heq => by
    have h1 := congrFun heq 1; simp [x_g, y_g] at h1; linarith
  have hpull_xy := (hpull W (by rw [hWs, hWsq]) x_g y_g).2.2
  have hstrict_xy := (hcs x_g y_g hx_ne hy_ne).2.2.2.2.2 hnc
  exact ⟨hP, hgram5, hgram6, by rw [hc_val]; norm_num, by rw [hc_val, ha_val]; norm_num,
    htop5, hinv6, ⟨W, hWs, hWpd, hWsq, hpull_xy, hstrict_xy⟩⟩

/-- Non-vacuity, boundary & B1-counterexample witness for **Theorem 2**
(`two_stage_shrinkage_illusion_and_curvature_snr_threshold`):
- **Part (a) Noiseless constant-mean partition illusion (`K = 2, D = 2, n = ![4, 6], N_w = 10, λ₁ = 10, λ₂ = 5, M_0 = 0, μ_w = 1`):**
  verifies `w_curv = 5/18, 5/22`, strict per-sector & weighted-average illusion, exact per-sector match
  `λ_eff 0 = 50/13`, uniform static `λ_unif = 2` beating both sectors & weighted average, PLUS genuine
  boundary instantiations at `λ₂ = 0` (`A_curv = μ_w`) and `K = 1` (`n₁ = ![10]` instantiated through Theorem 2(a):
  `oneStageStatic ... (uniformStaticRidge 10 10 5) = A_curv₁ 0`);
- **Part (b) Balanced 4-regime curvature–SNR witness (`D = 2, K = 2, n_bal = ![2, 2], N_w = 4, D_eff = 2, σ = 1`, threshold `1/2`)
  + genuine `K = 1` boundary instantiation (`n₁ = ![4]`):**
  explicitly checks `holonomyCurvatureDispersion π_emp (R_fam θ) = 1 - Real.cos θ`, all 4 regimes
  (`θ = 0` flat win, `θ = π/6` sub-threshold nonzero curvature flat win, `θ = π/3` exact tie,
  `θ = π/2` super-threshold curved win), the equal-size `(b3)` reduction, AND at `K = 1`
  `expectedFlatRisk = expectedCurvedRisk = expectedUnifFlatRisk`;
- **Part (b3) Dual `K = 5` imbalanced vs balanced witness (`R = ![1, B, B, B, B]` with `B = rotBlock01 2 (π/2)`, `n_imb = ![8, 3, 3, 3, 3]` vs `n_bal = ![4, 4, 4, 4, 4]`, `N_w = 20`):**
  - at `D_eff = 13/4, σ = 1`: against mis-weighted empirically pooled `flatSampleEst` under `π_unif`,
    imbalance **lowers** the net cutoff relative to the balanced-size benchmark (`expectedCurvedRisk < expectedFlatRisk`
    at `n_imb` vs `expectedFlatRisk < expectedCurvedRisk` at `n_bal`) due to the positive centroid-shift penalty
    `frobSq (R̄_emp - R̄_unif) = 4/25`;
  - at `D_eff = 3, σ = 1`: against properly reweighted `unifFlatSampleEst` under `π_unif`, the imbalanced
    threshold **strictly exceeds the balanced-size benchmark** (`expectedCurvedRisk < expectedUnifFlatRisk` at
    `n_bal` vs `expectedUnifFlatRisk < expectedCurvedRisk` at `n_imb`), illustrating the AM–HM excess! -/
example :
    -- Part (a): Noiseless constant-mean illusion + genuine boundary instantiations (λ₂ = 0, K = 1)
    (let n : Fin 2 → ℝ := ![4, 6]
     let M_0 : Matrix (Fin 2) (Fin 2) ℝ := 0
     let μ_w : Matrix (Fin 2) (Fin 2) ℝ := 1
     let M_sec : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := fun k => n k • μ_w
     let M_w := ∑ k : Fin 2, M_sec k
     let A_stat := oneStageStatic M_w M_0 10 10
     let A_curv : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ := fun k => twoStageCurved (M_sec k) A_stat (n k) 5
     let n1 : Fin 1 → ℝ := ![10]
     let M_sec1 : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := fun k => n1 k • μ_w
     let M_w1 := ∑ k : Fin 1, M_sec1 k
     let A_stat1 := oneStageStatic M_w1 M_0 10 10
     let A_curv1 : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := fun k => twoStageCurved (M_sec1 k) A_stat1 (n1 k) 5
     twoStagePriorWeight 10 (n 0) 10 5 = 5 / 18 ∧
     twoStagePriorWeight 10 (n 1) 10 5 = 5 / 22 ∧
     (∀ k : Fin 2, frobNorm (A_curv k - μ_w) < frobNorm (A_stat - μ_w)) ∧
     (∑ k : Fin 2, (n k / 10) * frobSq (A_curv k - μ_w)) < frobSq (A_stat - μ_w) ∧
     oneStageStatic M_w M_0 10 (50 / 13) = A_curv 0 ∧
     (∀ k : Fin 2, frobNorm (oneStageStatic M_w M_0 10 2 - μ_w) < frobNorm (A_curv k - μ_w)) ∧
     frobSq (oneStageStatic M_w M_0 10 2 - μ_w)
       ≤ ∑ k : Fin 2, (n k / 10) * frobSq (A_curv k - μ_w) ∧
     twoStageCurved (M_sec 0) A_stat (n 0) 0 = μ_w ∧
     oneStageStatic M_w1 M_0 10 (uniformStaticRidge 10 10 5) = A_curv1 0) ∧
    -- Part (b2) & equal-size (b3): 4-regime curvature-SNR witness + genuine K = 1 boundary witness
    (let n_bal : Fin 2 → ℕ := ![2, 2]
     let π_emp := empWeight n_bal
     let π_unif : Fin 2 → ℝ := fun _ => 1 / 2
     let R_fam : ℝ → Fin 2 → Matrix (Fin 2) (Fin 2) ℝ :=
       fun θ k => if k = 0 then (1 : Matrix (Fin 2) (Fin 2) ℝ) else rotBlock01 2 θ
     (∃ (M : ℕ) (p : Fin M → ℝ) (E : ∀ k : Fin 2, Fin (n_bal k) → Fin M → Matrix (Fin 2) (Fin 2) ℝ),
       0 < M ∧ IsZeroMeanUncorrelatedNoise p n_bal E (2 * 1 ^ 2) ∧
       let Y : ℝ → ∀ k : Fin 2, Fin (n_bal k) → Fin M → Matrix (Fin 2) (Fin 2) ℝ :=
         fun θ k j ω => R_fam θ k + E k j ω
       (∀ θ : ℝ, holonomyCurvatureDispersion π_emp (R_fam θ) = 1 - Real.cos θ) ∧
       expectedFlatRisk p π_emp n_bal (R_fam 0) (Y 0)
         < expectedCurvedRisk p π_emp n_bal (R_fam 0) (Y 0) ∧
       0 < holonomyCurvatureDispersion π_emp (R_fam (Real.pi / 6)) ∧
       expectedFlatRisk p π_emp n_bal (R_fam (Real.pi / 6)) (Y (Real.pi / 6))
         < expectedCurvedRisk p π_emp n_bal (R_fam (Real.pi / 6)) (Y (Real.pi / 6)) ∧
       expectedFlatRisk p π_emp n_bal (R_fam (Real.pi / 3)) (Y (Real.pi / 3))
         = expectedCurvedRisk p π_emp n_bal (R_fam (Real.pi / 3)) (Y (Real.pi / 3)) ∧
       expectedCurvedRisk p π_emp n_bal (R_fam (Real.pi / 2)) (Y (Real.pi / 2))
         < expectedFlatRisk p π_emp n_bal (R_fam (Real.pi / 2)) (Y (Real.pi / 2)) ∧
       expectedFlatRisk p π_unif n_bal (R_fam (Real.pi / 2)) (Y (Real.pi / 2))
         = expectedUnifFlatRisk p n_bal (R_fam (Real.pi / 2)) (Y (Real.pi / 2))) ∧
     (let n1 : Fin 1 → ℕ := ![4]
      let R1 : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := fun _ => 1
      ∃ (M1 : ℕ) (p1 : Fin M1 → ℝ) (E1 : ∀ k : Fin 1, Fin (n1 k) → Fin M1 → Matrix (Fin 2) (Fin 2) ℝ),
        0 < M1 ∧ IsZeroMeanUncorrelatedNoise p1 n1 E1 (2 * 1 ^ 2) ∧
        let Y1 : ∀ k : Fin 1, Fin (n1 k) → Fin M1 → Matrix (Fin 2) (Fin 2) ℝ := fun k j ω => R1 k + E1 k j ω
        expectedFlatRisk p1 (empWeight n1) n1 R1 Y1 = expectedCurvedRisk p1 (empWeight n1) n1 R1 Y1 ∧
        expectedUnifFlatRisk p1 n1 R1 Y1 = expectedCurvedRisk p1 (empWeight n1) n1 R1 Y1)) ∧
    -- Part (b3) Dual K = 5 witness: mis-weighted flatSampleEst vs properly reweighted unifFlatSampleEst
    (let n_imb : Fin 5 → ℕ := ![8, 3, 3, 3, 3]
     let n_bal5 : Fin 5 → ℕ := ![4, 4, 4, 4, 4]
     let π_unif5 : Fin 5 → ℝ := fun _ => 1 / 5
     let R5 : Fin 5 → Matrix (Fin 2) (Fin 2) ℝ :=
       fun k => if k = 0 then (1 : Matrix (Fin 2) (Fin 2) ℝ) else rotBlock01 2 (Real.pi / 2)
     -- Mis-weighted flatSampleEst (D_eff = 13/4): imbalanced net cutoff is lower than balanced benchmark (curved wins at n_imb, flat wins at n_bal5)
     (∃ (M₁ M₂ : ℕ) (p₁ : Fin M₁ → ℝ) (p₂ : Fin M₂ → ℝ)
        (E₁ : ∀ k : Fin 5, Fin (n_imb k) → Fin M₁ → Matrix (Fin 2) (Fin 2) ℝ)
        (E₂ : ∀ k : Fin 5, Fin (n_bal5 k) → Fin M₂ → Matrix (Fin 2) (Fin 2) ℝ),
        0 < M₁ ∧ 0 < M₂ ∧
        IsZeroMeanUncorrelatedNoise p₁ n_imb E₁ ((13 / 4) * 1 ^ 2) ∧
        IsZeroMeanUncorrelatedNoise p₂ n_bal5 E₂ ((13 / 4) * 1 ^ 2) ∧
        expectedCurvedRisk p₁ π_unif5 n_imb R5 (fun k j ω => R5 k + E₁ k j ω)
          < expectedFlatRisk p₁ π_unif5 n_imb R5 (fun k j ω => R5 k + E₁ k j ω) ∧
        expectedFlatRisk p₂ π_unif5 n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω)
          < expectedCurvedRisk p₂ π_unif5 n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω)) ∧
     -- Properly reweighted unifFlatSampleEst (D_eff = 3): imbalanced threshold strictly exceeds balanced benchmark (curved wins at n_bal5, unifFlat wins at n_imb)
     (∃ (M₁ M₂ : ℕ) (p₁ : Fin M₁ → ℝ) (p₂ : Fin M₂ → ℝ)
        (E₁ : ∀ k : Fin 5, Fin (n_imb k) → Fin M₁ → Matrix (Fin 2) (Fin 2) ℝ)
        (E₂ : ∀ k : Fin 5, Fin (n_bal5 k) → Fin M₂ → Matrix (Fin 2) (Fin 2) ℝ),
        0 < M₁ ∧ 0 < M₂ ∧
        IsZeroMeanUncorrelatedNoise p₁ n_imb E₁ (3 * 1 ^ 2) ∧
        IsZeroMeanUncorrelatedNoise p₂ n_bal5 E₂ (3 * 1 ^ 2) ∧
        expectedCurvedRisk p₂ π_unif5 n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω)
          < expectedUnifFlatRisk p₂ n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω) ∧
        expectedUnifFlatRisk p₁ n_imb R5 (fun k j ω => R5 k + E₁ k j ω)
          < expectedCurvedRisk p₁ π_unif5 n_imb R5 (fun k j ω => R5 k + E₁ k j ω))) := by
  obtain ⟨hT2a, hT2b_ex, hT2b⟩ := two_stage_shrinkage_illusion_and_curvature_snr_threshold
  refine ⟨?_, ?_, ?_⟩
  · -- Part (a) witness
    dsimp only
    set n : Fin 2 → ℝ := ![4, 6]
    set M_0 : Matrix (Fin 2) (Fin 2) ℝ := 0
    set μ_w : Matrix (Fin 2) (Fin 2) ℝ := 1
    have hn : ∀ k : Fin 2, 0 < n k := fun k => by fin_cases k <;> simp [n]
    have hNw : ∑ k : Fin 2, n k = 10 := by simp [n, Fin.sum_univ_two]; norm_num
    have hne : μ_w ≠ M_0 := by
      intro h; have := congrArg (fun A : Matrix (Fin 2) (Fin 2) ℝ => A 0 0) h; simp [μ_w, M_0] at this
    have ha := hT2a (by omega : 0 < 2) n hn M_0 μ_w 10 5 (by norm_num) (by norm_num)
    rw [hNw] at ha
    obtain ⟨_, _, _, _, hsec, havg_lt, hunif_avg_le⟩ := ha
    have ha0 := hT2a (by omega : 0 < 2) n hn M_0 μ_w 10 0 (by norm_num) (by norm_num)
    rw [hNw] at ha0
    obtain ⟨_, _, _, _, hsec0, _, _⟩ := ha0
    have hmatch0 : matchedSectorRidge 10 (n 0) 10 5 = 50 / 13 := by
      unfold matchedSectorRidge; simp [n]; norm_num
    have hunif_val : uniformStaticRidge 10 10 5 = 2 := by unfold uniformStaticRidge; norm_num
    have hw0 : twoStagePriorWeight 10 (n 0) 10 5 = 5 / 18 := by
      unfold twoStagePriorWeight; simp [n]; norm_num
    have hw1 : twoStagePriorWeight 10 (n 1) 10 5 = 5 / 22 := by
      unfold twoStagePriorWeight; simp [n]; norm_num
    have hlam2_zero : twoStageCurved (n 0 • μ_w) (oneStageStatic (∑ k : Fin 2, n k • μ_w) M_0 10 10) (n 0) 0 = μ_w := by
      obtain ⟨_, _, hbias0, _⟩ := hsec0 0
      simp only [twoStagePriorWeight, zero_div, zero_mul, zero_smul] at hbias0
      exact sub_eq_zero.mp hbias0
    -- Genuine K = 1 instantiation of Theorem 2(a): uniformStaticRidge reproduces A_curv1 0 identically
    set n1 : Fin 1 → ℝ := ![10]
    have hn1 : ∀ k : Fin 1, 0 < n1 k := fun k => by fin_cases k; simp [n1]
    have hNw1 : ∑ k : Fin 1, n1 k = 10 := by simp [n1]
    have ha1 := hT2a (by omega : 0 < 1) n1 hn1 M_0 μ_w 10 5 (by norm_num) (by norm_num)
    rw [hNw1] at ha1
    obtain ⟨_, _, _, _, hsec1, _, _⟩ := ha1
    have hK1_eq : oneStageStatic (∑ k : Fin 1, n1 k • μ_w) M_0 10 (uniformStaticRidge 10 10 5)
        = twoStageCurved (n1 0 • μ_w) (oneStageStatic (∑ k : Fin 1, n1 k • μ_w) M_0 10 10) (n1 0) 5 := by
      have hmatch1 := (hsec1 0).2.2.2.2.2.2.2.2.1
      have hridge1 : matchedSectorRidge 10 (n1 0) 10 5 = uniformStaticRidge 10 10 5 := by
        unfold matchedSectorRidge uniformStaticRidge; simp [n1]; norm_num
      rwa [hridge1] at hmatch1
    refine ⟨hw0, hw1,
      fun k => (hsec k).2.2.2.2.2.1 hne,
      havg_lt hne, ?_, fun k => ?_,
      by rwa [hunif_val] at hunif_avg_le, hlam2_zero, hK1_eq⟩
    · have h0 := (hsec 0).2.2.2.2.2.2.2.2.1
      rwa [hmatch0] at h0
    · have hk := (hsec k).2.2.2.2.2.2.2.2.2.2.2.2 (by fin_cases k <;> simp [n] <;> norm_num) (by norm_num) hne
      rwa [hunif_val] at hk
  · -- Part (b2) + equal-size (b3) witness + genuine K = 1 boundary witness
    dsimp only
    constructor
    · set n_bal : Fin 2 → ℕ := ![2, 2]
      set π_emp := empWeight n_bal
      set R_fam : ℝ → Fin 2 → Matrix (Fin 2) (Fin 2) ℝ :=
        fun θ k => if k = 0 then (1 : Matrix (Fin 2) (Fin 2) ℝ) else rotBlock01 2 θ
      have hn_bal : ∀ k : Fin 2, 0 < n_bal k := fun k => by fin_cases k <;> simp [n_bal]
      obtain ⟨M, p, E, hM, hnoise⟩ :=
        hT2b_ex (K := 2) (D := 2) (by omega) (by omega) n_bal hn_bal 2 1 (by norm_num)
      have hR_orth : ∀ θ : ℝ, ∀ k : Fin 2, IsOrthogonal (R_fam θ k) := fun θ k => by
        have hrot := (curved_gauge_connection_holonomy_separation.2.2.2 2 (by omega) θ).1
        fin_cases k
        · simpa [R_fam] using (hrot false).1
        · simpa [R_fam] using (hrot true).1
      have hNw4 : (sectorTotal n_bal : ℝ) = 4 := by simp [sectorTotal, n_bal, Fin.sum_univ_two]
      have hπ_val : ∀ k : Fin 2, π_emp k = 1 / 2 := fun k => by
        dsimp only [π_emp, empWeight]; rw [hNw4]; fin_cases k <;> simp [n_bal] <;> norm_num
      have hΔ_formula : ∀ θ : ℝ, holonomyCurvatureDispersion π_emp (R_fam θ) = 1 - Real.cos θ := by
        intro θ
        have hrot := curved_gauge_connection_holonomy_separation.2.2.2 2 (by omega) θ
        have hmat_01 : holonomyMatrixEnergy (loopHolonomy (R_fam θ) 0 1) = 2 * (1 - Real.cos θ) := by
          have heq : loopHolonomy (R_fam θ) 0 1
              = loopHolonomy (fun s : Bool => if s then rotBlock01 2 θ else 1) false true := by
            simp [loopHolonomy, R_fam]
          rw [heq]; exact hrot.2.2.1
        have hmat_10 : holonomyMatrixEnergy (loopHolonomy (R_fam θ) 1 0) = 2 * (1 - Real.cos θ) := by
          have h10 := (curved_gauge_connection_holonomy_separation.2.1 (R_fam θ) (hR_orth θ) 1 0 0).2.2.2.2.2.2.2.2.1
          have h01 := (curved_gauge_connection_holonomy_separation.2.1 (R_fam θ) (hR_orth θ) 0 1 0).2.2.2.2.2.2.2.2.1
          have hsym : frobSq (R_fam θ 1 - R_fam θ 0) = frobSq (R_fam θ 0 - R_fam θ 1) := by
            have : R_fam θ 1 - R_fam θ 0 = (-1 : ℝ) • (R_fam θ 0 - R_fam θ 1) := by ext a b; simp [sub_eq_add_neg]
            rw [this, frobSq_smul]; ring
          rw [h10, hsym, ← h01, hmat_01]
        have hmat_diag : ∀ k : Fin 2, holonomyMatrixEnergy (loopHolonomy (R_fam θ) k k) = 0 := fun k => by
          have hd := (curved_gauge_connection_holonomy_separation.2.1 (R_fam θ) (hR_orth θ) k k 0).2.2.2.2.2.2.2.2.1
          rw [hd, sub_self]; simp [frobSq]
        unfold holonomyCurvatureDispersion
        simp only [Fin.sum_univ_two, hπ_val, hmat_diag, hmat_01, hmat_10]
        ring
      have hb_inst := fun θ => hT2b (by omega : 0 < 2) n_bal hn_bal (R_fam θ) (hR_orth θ) p E 2 1 hnoise
      refine ⟨M, p, E, hM, hnoise, hΔ_formula, ?_, ?_, ?_, ?_, ?_, ?_⟩
      · obtain ⟨_, _, _, _, _, _, _, hgt, _⟩ := hb_inst 0
        rw [hgt, hΔ_formula 0, Real.cos_zero, hNw4]; norm_num
      · rw [hΔ_formula (Real.pi / 6), Real.cos_pi_div_six]
        have hsq : Real.sqrt 3 < 2 := by
          rw [show (2 : ℝ) = Real.sqrt 4 by norm_num]; exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
        linarith
      · obtain ⟨_, _, _, _, _, _, _, hgt, _⟩ := hb_inst (Real.pi / 6)
        rw [hgt, hΔ_formula (Real.pi / 6), Real.cos_pi_div_six, hNw4]
        have hsq : 1 < Real.sqrt 3 := by
          rw [← Real.sqrt_one]; exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
        linarith
      · obtain ⟨_, _, _, _, hf, hc, _⟩ := hb_inst (Real.pi / 3)
        rw [hf, hc, hΔ_formula (Real.pi / 3), Real.cos_pi_div_three, hNw4]; norm_num
      · obtain ⟨_, _, _, _, _, _, hlt, _⟩ := hb_inst (Real.pi / 2)
        rw [hlt, hΔ_formula (Real.pi / 2), Real.cos_pi_div_two, hNw4]; norm_num
      · obtain ⟨_, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, heq_b3⟩ :=
          hb_inst (Real.pi / 2)
        obtain ⟨hf_u, huf_u, _, _⟩ := heq_b3 fun k₁ k₂ => by fin_cases k₁ <;> fin_cases k₂ <;> rfl
        have hπ2_eq : (fun _ : Fin 2 => (1 : ℝ) / ((2 : ℕ) : ℝ)) = (fun _ : Fin 2 => (1 / 2 : ℝ)) := by
          funext _; norm_num
        rw [hπ2_eq] at hf_u huf_u
        rw [hf_u, huf_u]
    · -- Genuine K = 1 instantiation of Theorem 2(b)
      set n1 : Fin 1 → ℕ := ![4]
      set R1 : Fin 1 → Matrix (Fin 2) (Fin 2) ℝ := fun _ => 1
      have hn1 : ∀ k : Fin 1, 0 < n1 k := fun k => by fin_cases k; simp [n1]
      have hR1_orth : ∀ k : Fin 1, IsOrthogonal (R1 k) := fun k => by
        have hrot := (curved_gauge_connection_holonomy_separation.2.2.2 2 (by omega) 0).1
        simpa [R1] using (hrot false).1
      obtain ⟨M1, p1, E1, hM1, hnoise1⟩ :=
        hT2b_ex (K := 1) (D := 2) (by omega) (by omega) n1 hn1 2 1 (by norm_num)
      obtain ⟨_, _, hhol1, _, hf1, hc1, _, _, _, _, _, _, _, _, huf1, _, _, _, _, _, _, _, _⟩ :=
        hT2b (by omega : 0 < 1) n1 hn1 R1 hR1_orth p1 E1 2 1 hnoise1
      have hNw1 : (sectorTotal n1 : ℝ) = 4 := by simp [sectorTotal, n1]
      have hπ1_emp : empWeight n1 = fun _ => 1 / ((1 : ℕ) : ℝ) := by
        funext k; fin_cases k; simp [empWeight, n1, hNw1]
      have hΔ1 : holonomyCurvatureDispersion (empWeight n1) R1 = 0 := by
        have hpos : ∀ k : Fin 1, 0 < empWeight n1 k := fun k => by rw [hπ1_emp]; norm_num
        have hsum : ∑ k : Fin 1, empWeight n1 k = 1 := by simp [hπ1_emp]
        exact ((hhol1 (empWeight n1) hsum).2.2 hpos).mpr fun k₁ k₂ => rfl
      refine ⟨M1, p1, E1, hM1, hnoise1, ?_, ?_⟩
      · rw [hf1, hc1, hΔ1, hNw1]; norm_num
      · rw [huf1, hc1, ← hπ1_emp, hΔ1, hNw1]
        simp [n1]
        norm_num
  · -- Part (b3) Dual K = 5 counterexample & AM-HM reweighted witness
    dsimp only
    set n_imb : Fin 5 → ℕ := ![8, 3, 3, 3, 3]
    set n_bal5 : Fin 5 → ℕ := ![4, 4, 4, 4, 4]
    set π_unif5 : Fin 5 → ℝ := fun _ => 1 / 5
    set R5 : Fin 5 → Matrix (Fin 2) (Fin 2) ℝ :=
      fun k => if k = 0 then (1 : Matrix (Fin 2) (Fin 2) ℝ) else rotBlock01 2 (Real.pi / 2)
    have hn_imb : ∀ k : Fin 5, 0 < n_imb k := fun k => by fin_cases k <;> simp [n_imb]
    have hn_bal5 : ∀ k : Fin 5, 0 < n_bal5 k := fun k => by fin_cases k <;> simp [n_bal5]
    have hR5_orth : ∀ k : Fin 5, IsOrthogonal (R5 k) := fun k => by
      have hrot := (curved_gauge_connection_holonomy_separation.2.2.2 2 (by omega) (Real.pi / 2)).1
      fin_cases k
      · simpa [R5] using (hrot false).1
      all_goals simpa [R5] using (hrot true).1
    have hNw_imb : (sectorTotal n_imb : ℝ) = 20 := by
      simp [sectorTotal, n_imb, Fin.sum_univ_five]
    have hNw_bal5 : (sectorTotal n_bal5 : ℝ) = 20 := by
      simp [sectorTotal, n_bal5, Fin.sum_univ_five]
    have hsum_inv_imb : ∑ k : Fin 5, (1 : ℝ) / (n_imb k : ℝ) = 35 / 24 := by
      simp [n_imb, Fin.sum_univ_five]; norm_num
    have hsum_inv_bal5 : ∑ k : Fin 5, (1 : ℝ) / (n_bal5 k : ℝ) = 5 / 4 := by
      simp [n_bal5, Fin.sum_univ_five]; norm_num
    have hhol_01 : holonomyMatrixEnergy (loopHolonomy R5 0 1) = 2 := by
      have hrot := (curved_gauge_connection_holonomy_separation.2.2.2 2 (by omega) (Real.pi / 2)).2.2.1
      have heq : loopHolonomy R5 0 1
          = loopHolonomy (fun s : Bool => if s then rotBlock01 2 (Real.pi / 2) else 1) false true := by
        simp [loopHolonomy, R5]
      rw [heq, hrot, Real.cos_pi_div_two]; norm_num
    have hhol_pair : ∀ k₁ k₂ : Fin 5,
        holonomyMatrixEnergy (loopHolonomy R5 k₁ k₂)
          = if (k₁ = 0) = (k₂ = 0) then 0 else 2 := by
      intro k₁ k₂
      have hpair := (curved_gauge_connection_holonomy_separation.2.1 R5 hR5_orth k₁ k₂ 0).2.2.2.2.2.2.2.2.1
      have h01_frob := (curved_gauge_connection_holonomy_separation.2.1 R5 hR5_orth 0 1 0).2.2.2.2.2.2.2.2.1
      have h1B : frobSq ((1 : Matrix (Fin 2) (Fin 2) ℝ) - rotBlock01 2 (Real.pi / 2)) = 4 := by
        have h01' : holonomyMatrixEnergy (loopHolonomy R5 0 1)
            = (1 / 2 : ℝ) * frobSq ((1 : Matrix (Fin 2) (Fin 2) ℝ) - rotBlock01 2 (Real.pi / 2)) := by
          simpa [R5] using h01_frob
        linarith [hhol_01, h01']
      have hB1 : frobSq (rotBlock01 2 (Real.pi / 2) - 1) = 4 := by
        have hneg : rotBlock01 2 (Real.pi / 2) - 1 =
            (-1 : ℝ) • ((1 : Matrix (Fin 2) (Fin 2) ℝ) - rotBlock01 2 (Real.pi / 2)) := by
          ext a b; simp [sub_eq_add_neg]
        rw [hneg, frobSq_smul, h1B]; ring
      by_cases h1 : k₁ = 0 <;> by_cases h2 : k₂ = 0
      · rw [hpair]; simp [R5, h1, h2, frobSq]
      · rw [hpair]; simp [R5, h1, h2, h1B]; norm_num
      · rw [hpair]; simp [R5, h1, h2, hB1]; norm_num
      · rw [hpair]; simp [R5, h1, h2, frobSq]
    have hΔ_unif5 : holonomyCurvatureDispersion π_unif5 R5 = 16 / 25 := by
      unfold holonomyCurvatureDispersion
      simp [π_unif5, hhol_pair, Fin.sum_univ_five]
      norm_num
    have hshift_imb : frobSq (weightedCentroid (empWeight n_imb) R5 - weightedCentroid π_unif5 R5) = 4 / 25 := by
      have hπe_sum : ∑ k : Fin 5, empWeight n_imb k = 1 := by
        simp [empWeight, hNw_imb, n_imb, Fin.sum_univ_five]; norm_num
      have hπu_sum : ∑ k : Fin 5, π_unif5 k = 1 := by
        simp [π_unif5]
      rw [centroid_shift_eq_neg_holonomy_dispersion (empWeight n_imb) π_unif5 hπe_sum hπu_sum R5 hR5_orth]
      unfold holonomyCurvatureDispersion
      simp [empWeight, hNw_imb, n_imb, π_unif5, hhol_pair, Fin.sum_univ_five]
      norm_num
    have hshift_bal5 : frobSq (weightedCentroid (empWeight n_bal5) R5 - weightedCentroid π_unif5 R5) = 0 := by
      have hπe_eq : empWeight n_bal5 = π_unif5 := by
        funext k; dsimp only [empWeight, π_unif5]; rw [hNw_bal5]; fin_cases k <;> simp [n_bal5] <;> norm_num
      rw [hπe_eq, sub_self]; simp [frobSq]
    have hπ5_eq : (fun _ : Fin 5 => (1 : ℝ) / ((5 : ℕ) : ℝ)) = π_unif5 := by
      funext _; dsimp only [π_unif5]; norm_num
    constructor
    · -- Mis-weighted flatSampleEst (D_eff = 13/4): curved wins at n_imb, flat wins at n_bal5
      obtain ⟨M₁, p₁, E₁, hM₁, hnoise₁⟩ :=
        hT2b_ex (K := 5) (D := 2) (by omega) (by omega) n_imb hn_imb (13 / 4) 1 (by norm_num)
      obtain ⟨M₂, p₂, E₂, hM₂, hnoise₂⟩ :=
        hT2b_ex (K := 5) (D := 2) (by omega) (by omega) n_bal5 hn_bal5 (13 / 4) 1 (by norm_num)
      obtain ⟨_, _, _, _, _, _, _, _, _, _, _, hcurv1, _, _, _, _, _, _, hflat1, _, _, _, _⟩ :=
        hT2b (by omega : 0 < 5) n_imb hn_imb R5 hR5_orth p₁ E₁ (13 / 4) 1 hnoise₁
      obtain ⟨_, _, _, _, _, _, _, _, _, _, _, hcurv2, _, _, _, _, _, _, hflat2, _, _, _, _⟩ :=
        hT2b (by omega : 0 < 5) n_bal5 hn_bal5 R5 hR5_orth p₂ E₂ (13 / 4) 1 hnoise₂
      rw [hπ5_eq] at hcurv1 hflat1 hcurv2 hflat2
      refine ⟨M₁, M₂, p₁, p₂, E₁, E₂, hM₁, hM₂, hnoise₁, hnoise₂, ?_, ?_⟩
      · have h1c : expectedCurvedRisk p₁ π_unif5 n_imb R5 (fun k j ω => R5 k + E₁ k j ω) = 91 / 96 := by
          rw [hcurv1, hsum_inv_imb]; norm_num
        have h1f : expectedFlatRisk p₁ π_unif5 n_imb R5 (fun k j ω => R5 k + E₁ k j ω) = 77 / 80 := by
          rw [hflat1, hΔ_unif5, hshift_imb, hNw_imb]; norm_num
        linarith
      · have h2c : expectedCurvedRisk p₂ π_unif5 n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω) = 13 / 16 := by
          rw [hcurv2, hsum_inv_bal5]; norm_num
        have h2f : expectedFlatRisk p₂ π_unif5 n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω) = 321 / 400 := by
          rw [hflat2, hΔ_unif5, hshift_bal5, hNw_bal5]; norm_num
        linarith
    · -- Properly reweighted unifFlatSampleEst (D_eff = 3): curved wins at n_bal5, unifFlat wins at n_imb
      obtain ⟨M₁, p₁, E₁, hM₁, hnoise₁⟩ :=
        hT2b_ex (K := 5) (D := 2) (by omega) (by omega) n_imb hn_imb 3 1 (by norm_num)
      obtain ⟨M₂, p₂, E₂, hM₂, hnoise₂⟩ :=
        hT2b_ex (K := 5) (D := 2) (by omega) (by omega) n_bal5 hn_bal5 3 1 (by norm_num)
      obtain ⟨_, _, _, _, _, _, _, _, _, _, _, hcurv1, _, _, huf1, _, _, _, _, _, _, _, _⟩ :=
        hT2b (by omega : 0 < 5) n_imb hn_imb R5 hR5_orth p₁ E₁ 3 1 hnoise₁
      obtain ⟨_, _, _, _, _, _, _, _, _, _, _, hcurv2, _, _, huf2, _, _, _, _, _, _, _, _⟩ :=
        hT2b (by omega : 0 < 5) n_bal5 hn_bal5 R5 hR5_orth p₂ E₂ 3 1 hnoise₂
      rw [hπ5_eq] at hcurv1 huf1 hcurv2 huf2
      refine ⟨M₁, M₂, p₁, p₂, E₁, E₂, hM₁, hM₂, hnoise₁, hnoise₂, ?_, ?_⟩
      · have h2c : expectedCurvedRisk p₂ π_unif5 n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω) = 3 / 4 := by
          rw [hcurv2, hsum_inv_bal5]; norm_num
        have h2uf : expectedUnifFlatRisk p₂ n_bal5 R5 (fun k j ω => R5 k + E₂ k j ω) = 79 / 100 := by
          rw [huf2, hΔ_unif5, hsum_inv_bal5]; norm_num
        linarith
      · have h1c : expectedCurvedRisk p₁ π_unif5 n_imb R5 (fun k j ω => R5 k + E₁ k j ω) = 7 / 8 := by
          rw [hcurv1, hsum_inv_imb]; norm_num
        have h1uf : expectedUnifFlatRisk p₁ n_imb R5 (fun k j ω => R5 k + E₁ k j ω) = 163 / 200 := by
          rw [huf1, hΔ_unif5, hsum_inv_imb]; norm_num
        linarith

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_asymmetric_whitening_metric_collapse_and_symmetric_rescue : NodeMeta :=
  { decl := ``asymmetric_whitening_metric_collapse_and_symmetric_rescue, rung := 0, kind := .proven,
    root := .mathematics,
    title := "ASYMMETRIC WHITENING METRIC COLLAPSE & SYMMETRIC MAHALANOBIS RESCUE - for a two-subspace spectral bath G = lam_dom*P_dom + lam_sub*(I - P_dom) (IsOrthProj P_dom, lam_dom > 0, lam_sub > 0, kappa = lam_dom/lam_sub; realized by CausalBurgSM.causalGramSum for any balanced rank-r orthonormal bath with eps > 0 giving PosDef bath and kappa = 1 + n_dom/eps >= 1), asymmetrically whitening and unit-normalizing a newly inserted vector h (with (I - P_dom)*h != 0) via one-sided G^-1 (resp. G^-1/2) against unwhitened queries q decays its dominant projection with upper bound O(1/kappa) (resp. O(1/sqrt(kappa)), both tending to 0 as lam_dom -> inf); at noise-free pull h = q for unit q (a = ||P_dom*q|| > 0, b = ||(I - P_dom)*q|| > 0) and any dominant unit anchor z_a (P_dom*z_a = z_a, ||z_a|| = 1, c = inner(z_a, q)), both obey the unified sharp pairwise rank-inversion threshold for all kappa > 0 - inner(u_asym, q) < c iff b < c and kappa_crit < kappa (kappa_crit^2 for G^-1/2, with 1 < kappa_crit when b < c and kappa_crit = 2*a^2/(a^2 - b^2) for z_a = unitVec q_dom when b < a) plus the exact finite dominant-vocabulary top-1 (<=) characterization, whereas naive insertion attains the strict global maximum 1 over all unit vectors; conversely, for EVERY G.PosDef there exists a symmetric PosDef inverse square root W (W*W = G^-1) whose unconditional isometric pullback unitCos(W*x, W*y) = mahalCos(G, x, y) for nonzero x, y attains global maximum 1 iff x = alpha*y (alpha > 0), eliminating asymmetric rank inversion via metric compatibility while suppressing dominant distractors in magnitude as O(1/sqrt(kappa)) (strictly < |c| when kappa > 1 and c != 0; with the mirror-image sub-dominant anchor margin shrinking as O(1/kappa)), and bridges to inverse_bath_covariance_whitening_hub_suppression for cluster-summed minority recovery and orthogonal balanced-query cosine ratio sqrt((N_min + eps)/(N_maj + eps))",
    paper := "MetricCompatibilityAndShrinkage.lean; FiberBundleCurvatureAndScaling.lean; CausalBurgShermanMorrison.lean" }

def node_two_stage_shrinkage_illusion_and_curvature_snr_threshold : NodeMeta :=
  { decl := ``two_stage_shrinkage_illusion_and_curvature_snr_threshold, rung := 0, kind := .proven,
    root := .rooted,
    title := "TWO-STAGE SHRINKAGE BIAS ILLUSION & FINITE-SAMPLE CURVATURE-SNR THRESHOLD (MOTHERPRIMITIVE HOLONOMY-ENERGY ROOTING) - on any noiseless constant-mean partition M_sec k = n_k * mu_w (K >= 1, n_k > 0, lam1 > 0, lam2 >= 0) with prior M_0 != mu_w, two-stage sector-to-static ridge shrinkage strictly dilutes the prior weight from w_stat = lam1/(N_w + lam1) to w_curv_k = (lam2/(n_k + lam2))*w_stat < w_stat, causing every sector to strictly beat over-shrunk static A_stat(lam1) despite zero curvature, while matched single-stage ridge lam_eff_k reproduces A_curv_k identically and uniform single-stage ridge lam_unif = lam1*lam2/(N_w + lam1 + lam2) strictly beats every proper sector (n_k < N_w) whenever lam2 > 0 and mu_w != M_0; for finite-sample linear estimation of orthogonal sector operators R_k in O(D) under zero-mean uncorrelated noise of variance D_eff*sigma^2 (explicitly constructed for all K >= 1, D >= 1, n > 0, D_eff >= 0), flat squared bias equals the MotherPrimitive holonomy curvature dispersion Delta = sum w_k1*w_k2*holonomyMatrixEnergy(loopHolonomy R k1 k2) for every normalized weight w (and centroid shift equals -holonomyCurvatureDispersion(pi_emp - pi_unif)), yielding the sharp empirical-weighted threshold Risk(Curved_K) < Risk(Flat) iff ((K - 1)*D_eff*sigma^2)/N_w < Delta_emp (so flat strictly wins on all flat words whenever K >= 2 and D_eff*sigma^2 > 0), plus uniform-weighted AM-HM imbalance inflation K^2/N_w <= sum 1/n_k (equality iff all n_k are equal) under which the curvature-SNR threshold against properly reweighted unifFlatSampleEst strictly exceeds the balanced-size benchmark ((K - 1)*D_eff*sigma^2)/N_w whenever D_eff*sigma^2 > 0 and sector sizes are imbalanced",
    paper := "MetricCompatibilityAndShrinkage.lean; FiberBundleCurvatureAndScaling.lean; MotherPrimitive.lean; PlatonicProcrustes.lean" }

end Foundation.Rung0.MetricCompatibilityAndShrinkage
