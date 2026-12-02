/-
Rung 0 (substrate) — ORTHOGONAL TENSOR SUPERPOSITION BINDING & CROSS-TALK GEOMETRY,
BOLTZMANN PRODUCT-OF-EXPERTS SUPPORT INTERSECTION / KL-BARYCENTER / OVER-SHARPENING LAW,
& CONVEX SIMPLEX EM MONOTONICITY / SPHERICAL KERNEL ATTENTION / ADDITIVE ACTION GEODESIC
EQUIVALENCE (Module 31).

Formalizes three deterministic finite-dimensional algebraic, information-geometric, and convex
variational laws motivated by Experiments 29–31 (Walls #3 and #4: orthogonal key-value entity-role
tensor superposition binding, additive support-union leakage vs. multiplicative Product-of-Experts
support-intersection veto, exact normalized Boltzmann PoE KL-barycenter optimality, unnormalized
power over-sharpening entropy collapse, simplex EM log-likelihood concavity & quantitative ascent,
spherical kernel attention resonance domination, and multiplicative-to-additive minimum-action
geodesic duality):

  1. **Wall #3 — Orthogonal Key-Value Entity-Role Tensor Superposition Binding & Cross-Talk Geometry:**
     - **(1a) Exact General Cross-Talk Retrieval Identity (Arbitrary Equal Ambient Dimension `D : ℕ` and `m : ℕ`):**
       For keys and values sharing ambient dimension `D` (`K, V : Fin m → Fin D → ℝ`), defines the
       square outer-product superposition binding matrix
       `tensorBind K V = ∑ j : Fin m, Matrix.vecMulVec (V j) (K j) : Matrix (Fin D) (Fin D) ℝ`
       (so entry `(r, c)` equals `∑ j, V j r * K j c`). Proves for EVERY query `q : Fin D → ℝ`,
       `(tensorBind K V).mulVec q = ∑ j : Fin m, (dotProduct (K j) q) • V j`; and for EVERY
       bound key `K i`,
         `(tensorBind K V).mulVec (K i)
            = (dotProduct (K i) (K i)) • V i
              + ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j`,
       so whenever `dotProduct (K i) (K i) = 1`, the exact retrieval residual equals the off-diagonal
       cross-talk sum `∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j`.
     - **(1b) Exact Zero-Interference Orthogonal Retrieval & Unit-Margin Decoding (Arbitrary Equal Dimension `D, m : ℕ`):**
       Whenever `isOrthonormal K` (`∀ i j, dotProduct (K i) (K j) = if i = j then 1 else 0`), proves
       `(tensorBind K V).mulVec (K i) = V i` and `vecNormSq ((tensorBind K V).mulVec (K i) - V i) = 0`
       for EVERY `i : Fin m`. Whenever BOTH `isOrthonormal K` and `isOrthonormal V`, proves that
       every retrieved vector has unit norm (`vecNormSq ((tensorBind K V).mulVec (K i)) = 1`),
       inner-product readout (equal to cosine similarity between unit vectors) obeys exact
       Kronecker orthogonality `dotProduct (V i') ((tensorBind K V).mulVec (K i)) = if i' = i then 1 else 0`,
       and the exact bound entity `i` strictly dominates every distractor `i' ≠ i` with exact margin `1`.
     - **(1c) Exact Frobenius Superposition Energy Conservation (Arbitrary Equal Dimension `D, m : ℕ`):**
       Proves the general Gram-product Frobenius identity
         `frobSq (tensorBind K V) = ∑ j, ∑ l, dotProduct (V j) (V l) * dotProduct (K j) (K l)`.
       Whenever `isOrthonormal K`, collapses exactly to
       `frobSq (tensorBind K V) = ∑ j : Fin m, dotProduct (V j) (V j)`; and whenever BOTH
       `isOrthonormal K` and `isOrthonormal V`, `frobSq (tensorBind K V) = (m : ℝ)`.
     - **(1d) Concrete `D = 2, m = 2` Non-Orthogonal Cross-Talk Witness vs. Orthonormal Baseline:**
       With orthonormal values `vOrth_2 = ![ ![1, 0], ![0, 1] ]`, orthonormal keys
       `kOrth_2 = ![ ![1, 0], ![0, 1] ]`, and unit non-orthogonal keys
       `kNon_2 = ![ ![1, 0], ![3 / 5, 4 / 5] ]` (`dotProduct (kNon_2 1) (kNon_2 0) = 3 / 5 ≠ 0`),
       proves that orthonormal binding retrieves `vOrth_2 0` with squared error `0`, zero wrong-entity
       readout, and `frobSq = 2` (yielding baseline margin `1` via `(1b)`), whereas non-orthogonal
       binding yields `(tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) = ![1, 3 / 5]`,
       strictly positive squared retrieval error `9 / 25 > 0`, spurious wrong-entity readout `3 / 5`,
       margin `2 / 5`, and unchanged Frobenius energy `frobSq (tensorBind kNon_2 vOrth_2) = 2`.

  2. **Wall #4A & #4B — Support Union vs. Support Intersection, Exact Normalized Boltzmann PoE
     KL-Barycenter, & Unnormalized Over-Sharpening Entropy Law:**
     - **(2a) Support Union vs. Support Intersection Law & Concrete 2-Expert Veto Witness:**
       Over arbitrary type `{α : Type}` (no finiteness needed) and `K : ℕ` experts, for nonnegative
       expert probabilities `∀ k, 0 ≤ P k x` and strictly positive weights/exponents `∀ k, 0 < w k`,
       `∀ k, 0 < α_exp k`:
       - **Additive Mixture Support Union:**
         `0 < addMix w P x ↔ ∃ k : Fin K, 0 < P k x`.
       - **Geometric Product-of-Experts Support Intersection (Veto):**
         `0 < poeUnnorm α_exp P x ↔ ∀ k : Fin K, 0 < P k x`, and any single expert with `P k x = 0`
         forces `poeUnnorm α_exp P x = 0`.
       - **Concrete `K = 2, α = Fin 2` Witness:** With `wWitness_2 = ![1 / 2, 1 / 2]` and
         `pWitness_2 = ![ ![1, 0], ![1 / 4, 3 / 4] ]`, both experts are valid distributions on `Fin 2`,
         yet on forbidden token `1` (`pWitness_2 0 1 = 0`, `pWitness_2 1 1 = 3 / 4 > 0`), the additive
         mixture leaks `addMix wWitness_2 pWitness_2 1 = 3 / 8 > 0`, whereas PoE strictly vetoes it
         (`poeUnnorm = 0`, `poeNorm 1 = 0`, `poeNorm 0 = 1`).
     - **(2b) Gibbs' Inequality, Exact Normalized Boltzmann PoE KL-Barycenter, & Partition Contraction:**
       Over arbitrary `[Fintype α]`, proves Gibbs' inequality (`0 ≤ klDiv q p` and
       `klDiv q p = 0 ↔ q = p`) for all strictly positive distributions `isPosDist q`, `isPosDist p`.
       Over arbitrary `[Fintype α] [Nonempty α]`, for any `K : ℕ`, strictly positive experts
       `∀ k, isPosDist (P k)`, and simplex exponents `∀ k, 0 ≤ α_exp k` with `∑ k, α_exp k = 1`,
       setting `Z := poeZ α_exp P` and `Q* := poeNorm α_exp P`, proves:
       1. `0 < Z`, `Z ≤ 1`, `0 ≤ -Real.log Z`, and `isPosDist Q*`;
       2. Exact variational KL-barycenter identity for EVERY strictly positive distribution `Q`:
            `∑ k, α_exp k * klDiv Q (P k) = klDiv Q Q* - Real.log Z`;
       3. Exact global minimality & uniqueness:
            `∑ k, α_exp k * klDiv Q* (P k) = -Real.log Z ≤ ∑ k, α_exp k * klDiv Q (P k)`,
          with equality iff `Q = Q*`;
       4. Strict partition contraction `Z < 1` and strictly positive Chernoff-Bhattacharyya
          disagreement energy `0 < -Real.log Z` whenever two active experts (`0 < α_exp k₁, α_exp k₂`)
          disagree (`P k₁ ≠ P k₂`).
     - **(2c) Exact Unnormalized Over-Sharpening Law, Multi-Expert Unnormalized PoE Reduction, &
       Strict Shannon Entropy Collapse:**
       For arbitrary `[Fintype α] [Nonempty α]`, strictly positive distribution `isPosDist p`, and
       sharpening power `1 < γ`, setting `q := sharpenDist γ p`:
       1. `0 < sharpenZ γ p` and `isPosDist q`;
       2. Strict odds-ratio amplification: whenever `p y < p x`,
          `q x / q y = (p x / p y) ^ γ` and `p x / p y < q x / q y`;
       3. Strict mode concentration: if `x_max` maximizes `p` (`∀ y, p y ≤ p x_max`) and
          `∃ y, p y < p x_max`, then `p x_max < q x_max`;
       4. Exact Shannon entropy drop identity & strict collapse characterization:
            `shannonEntropy p - shannonEntropy q = klDiv q p + (klDiv p q + klDiv q p) / (γ - 1)`,
          `shannonEntropy q ≤ shannonEntropy p`, and
          `shannonEntropy q < shannonEntropy p ↔ ∃ x y : α, p x ≠ p y`;
       5. Exact multi-expert unnormalized PoE reduction: for strictly positive expert distributions
          `∀ k, isPosDist (P k)` and nonnegative exponents `∀ k, 0 ≤ α_exp k` with total power
          `γ := ∑ k, α_exp k > 1`, `poeNorm α_exp P = sharpenDist γ (poeNorm (fun k => α_exp k / γ) P)`
          (so unnormalized PoE with `∑ α_k > 1` is identically `γ`-sharpening of the normalized
          KL-barycenter);
       6. Concrete 2-token witness (`p = ![3 / 4, 1 / 4]`, `γ = 2`): `sharpenZ = 5 / 8`,
          `sharpenDist = ![9 / 10, 1 / 10]`, mode probability rises `3 / 4 < 9 / 10`, odds ratio
          amplifies `3 → 9`, and `shannonEntropy ![9 / 10, 1 / 10] < shannonEntropy ![3 / 4, 1 / 4]`.

  3. **Wall #4C — Exact Convex Simplex EM Monotonicity, Spherical Kernel Attention Laws, &
     Additive Minimum-Action Geodesic Equivalence:**
     - **(3a) Exact Convex Simplex EM Concavity & Quantitative KL-Bounded Monotone Ascent:**
       For arbitrary `N, K : ℕ` and strictly positive likelihood matrix `∀ n k, 0 < L n k`:
       1. Exact concavity of `emTotalLogLik L` on the open positive simplex (for all `N, K : ℕ`):
          for any `isPosDist w₁`, `isPosDist w₂`, and `θ ∈ [0, 1]`, the convex combination
          `w_θ k = θ * w₁ k + (1 - θ) * w₂ k` satisfies `isPosDist w_θ` and
          `θ * emTotalLogLik L w₁ + (1 - θ) * emTotalLogLik L w₂ ≤ emTotalLogLik L w_θ`;
       2. Exact one-step EM simplex preservation, quantitative KL lower bound, and monotone/strict
          ascent (for `0 < N`): for any `isPosDist w` with `w' := emStep L w`,
            `isPosDist w'`,
            `emTotalLogLik L w + (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w'`,
            `klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w`,
            `emTotalLogLik L w ≤ emTotalLogLik L w'`, and
            `w' ≠ w → emTotalLogLik L w < emTotalLogLik L w'`.
     - **(3b) Exact Spherical Kernel Attention Laws (Shift Invariance, Simplex Conservation, &
       Unit-Sphere Maximum-Resonance Domination):**
       1. Exact softmax & pushforward shift invariance (arbitrary `M, V : ℕ`, `ℓ`, `val`, `c : ℝ`):
          `softmaxWeights (fun j => ℓ j + c) = softmaxWeights ℓ` and
          `pushforwardDist val (softmaxWeights (fun j => ℓ j + c)) = pushforwardDist val (softmaxWeights ℓ)`;
       2. Exact simplex conservation (`0 < M`): `isPosDist (sphAttnWeights K_mem q τ)`,
          `∀ v, 0 ≤ sphAttnDist K_mem val q τ v`, and `∑ v : Fin V, sphAttnDist K_mem val q τ v = 1`;
       3. Exact unit-sphere maximum-resonance domination (`0 < M`): whenever
          `∀ j, vecNormSq (K_mem j) = 1` and `vecNormSq q = 1`, proves
          `vecNormSq (K_mem j - q) = 2 * (1 - dotProduct (K_mem j) q)`,
          `dotProduct (K_mem j) q ≤ 1`, and `dotProduct (K_mem j) q = 1 ↔ K_mem j = q`; and for
          `0 < τ` and any exact trajectory match `K_mem j_star = q`,
          `sphAttnWeights K_mem q τ j ≤ sphAttnWeights K_mem q τ j_star` for all `j`, with strict
          inequality `sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star` whenever
          `K_mem j ≠ q`.
     - **(3c) Exact Additive Action / Minimum-Energy Geodesic Equivalence (Arbitrary `L : ℕ`):**
       For strictly positive step probabilities `p : Fin L → ℝ` (`∀ t, 0 < p t`), defines
       `pathProb p = ∏ t, p t` and `pathAction p = ∑ t, (-Real.log (p t))`. Proves:
       - `0 < pathProb p`, `pathAction p = -Real.log (pathProb p)`, and
         `pathProb p = Real.exp (-pathAction p)`;
       - Exact order-reversing geodesic equivalence for any two positive trajectories `p₁, p₂`:
         `pathProb p₁ ≤ pathProb p₂ ↔ pathAction p₂ ≤ pathAction p₁` and
         `pathProb p₁ < pathProb p₂ ↔ pathAction p₂ < pathAction p₁`;
       - Nonnegative action under sub-unit step probabilities (`∀ t, 0 < p t ∧ p t ≤ 1`):
         `0 ≤ pathAction p`, `pathProb p ≤ 1`, and `pathAction p = 0 ↔ ∀ t, p t = 1`.

Imports: `Mathlib`, `Foundation.Meta`, `Foundation.Rung0_Substrate.ZeroNNFrontierTheorems`.

WHAT IS PROVEN (3 registered Rung-0 headline theorems with `NodeMeta` declarations; 0 `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`,
`reachesSpine = false`):

1. **Orthogonal Tensor Superposition Binding & Cross-Talk Geometry
   (`orthogonal_tensor_binding_and_crosstalk_geometry`, `root := .mathematics`)**
2. **Boltzmann PoE Support Intersection, KL-Barycenter, & Over-Sharpening Entropy Law
   (`boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening`, `root := .mathematics`)**
3. **Convex Simplex EM Monotonicity, Spherical Kernel Attention, & Additive Action Geodesic
   (`convex_em_monotonicity_and_spherical_kernel_attention_geodesic`, `root := .mathematics`)**

HARD BOUNDARY (do not round up):
- Theorem 1 proves exact finite-dimensional deterministic linear-algebra identities over `ℝ`:
  - `isOrthonormal K` is an exact algebraic hypothesis (informally satisfiable only when `m ≤ D`,
    and vacuous for `m > D`; approximate/random near-orthogonal keys, Johnson–Lindenstrauss capacity
    bounds, and empirical Exp 29/30 binding accuracy are NOT formalized here).
  - In `(1d)`, `vOrth_2` is orthonormal, so `frobSq (tensorBind kNon_2 vOrth_2) = 2` matches the
    orthonormal baseline even though `kNon_2` is non-orthogonal; the non-orthogonality obstruction
    manifests in retrieval cross-talk (`vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) = 9 / 25 > 0`,
    wrong-entity readout `3 / 5`, and margin `2 / 5` compared to the baseline margin `1` obtained by
    instantiating `(1b)` on `kOrth_2, vOrth_2`).
- Theorem 2 proves exact finite-alphabet algebraic and variational inequalities:
  - `(2a)` requires strictly positive weights `w k > 0` and strictly positive exponents `α_exp k > 0`
    (if `α_exp k = 0`, `Real.rpow 0 0 = 1 ≠ 0` in `ℝ` does not veto `P k x = 0`).
  - `(2b)` and `(2c)` assume **strictly positive** probability distributions (`isPosDist`, i.e.,
    `∀ x, 0 < p x` and `∑ x, p x = 1`) so logarithms and ratios are finite everywhere without
    `0 * log 0` boundary extensions (the zero-probability veto boundary is formalized separately in
    `(2a)`). For `∀ k, isPosDist (P k)` and `∀ k, 0 ≤ α_exp k` with `γ := ∑ k, α_exp k > 1`,
    multi-expert unnormalized PoE reduces identically to `sharpenDist γ` applied to the normalized
    KL-barycenter `poeNorm (fun k => α_exp k / γ) P`; as an immediate derived consequence of
    combining `(2b)` (which proves `isPosDist` for the normalized barycenter), the `(2c)` reduction,
    and `(2c)` single-distribution entropy collapse, strict entropy drop relative to that barycenter
    holds iff the barycenter is non-uniform.
  - Empirical language-modeling perplexity, Exp 30/30B/31 boilerplate collapse rates, and continuous
    support measures are NOT formalized here.
- Theorem 3 proves exact finite-sample algebraic and variational identities:
  - `(3a)` proves concavity of `emTotalLogLik L` on the open positive simplex (`isPosDist`) and
    exact **one-step** EM simplex preservation, quantitative KL lower bound, monotone ascent, and
    strict ascent whenever `emStep L w ≠ w`. Multi-step asymptotic convergence of iterated EM,
    boundary maximizers (`w k = 0`), and uniqueness of global maximizers are NOT proved here.
  - `(3b)` proves shift invariance, simplex conservation of weights and pushforward token
    distributions (`sphAttnDist` is nonnegative and sums to `1`, though it may be `0` on tokens
    outside `Set.range val`), and unit-sphere domination in **attention weight** `sphAttnWeights`
    of any exact match `K_mem j_star = q` over every `K_mem j ≠ q` (it does NOT assert domination
    of summed pushforward token probabilities when multiple memory keys map to the same token).
  - `(3c)` is an exact finite-product / finite-sum exponential-logarithmic duality for arbitrary
    positive real step sequences `p : Fin L → ℝ`; no Markov chain dynamics, decoding/beam-search
    algorithm, or continuous Riemannian geodesic existence theorem is formalized here.
- All 3 headline theorems are pure deterministic finite-dimensional mathematics (`root := .mathematics`);
  no empirical Exp 29/30/30B/31 convergence, finite-sample generalization bound, or physical
  substrate rooting is asserted.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.OrthogonalTensorBindingPoEAndConvexEM

open Foundation.Meta Foundation.Rung0
open scoped BigOperators Matrix

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Squared Euclidean norm `⟨u, u⟩` on `Fin D → ℝ`. -/
def vecNormSq {D : ℕ} (u : Fin D → ℝ) : ℝ :=
  dotProduct u u

/-- Exact orthonormality of a finite family `U : Fin m → Fin D → ℝ` under `dotProduct`. -/
def isOrthonormal {D m : ℕ} (U : Fin m → Fin D → ℝ) : Prop :=
  ∀ i j : Fin m, dotProduct (U i) (U j) = if i = j then 1 else 0

/-- Outer-product key-value superposition binding matrix `M = ∑ j, V j ⊗ K j`
with entry `(r, c) = ∑ j, V j r * K j c`. -/
def tensorBind {D m : ℕ} (K V : Fin m → Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  ∑ j : Fin m, Matrix.vecMulVec (V j) (K j)

/-- Concrete `D = 2, m = 2` orthonormal value basis `![ ![1, 0], ![0, 1] ]`. -/
def vOrth_2 : Fin 2 → Fin 2 → ℝ :=
  ![![1, 0], ![0, 1]]

/-- Concrete `D = 2, m = 2` orthonormal key basis `![ ![1, 0], ![0, 1] ]`. -/
def kOrth_2 : Fin 2 → Fin 2 → ℝ :=
  ![![1, 0], ![0, 1]]

/-- Concrete `D = 2, m = 2` unit-norm non-orthogonal key family
`![ ![1, 0], ![3 / 5, 4 / 5] ]` with cross-talk inner product `3 / 5`. -/
def kNon_2 : Fin 2 → Fin 2 → ℝ :=
  ![![1, 0], ![3 / 5, 4 / 5]]

/-- Strictly positive probability distribution on a finite alphabet `α`. -/
def isPosDist {α : Type} [Fintype α] (p : α → ℝ) : Prop :=
  (∀ x : α, 0 < p x) ∧ (∑ x : α, p x = 1)

/-- Additive weighted mixture `∑ k, w k * P k x` across `K` experts. -/
def addMix {α : Type} {K : ℕ} (w : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α) : ℝ :=
  ∑ k : Fin K, w k * P k x

/-- Unnormalized geometric Product-of-Experts score `∏ k, (P k x) ^ (α_exp k)`. -/
def poeUnnorm {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α) : ℝ :=
  ∏ k : Fin K, (P k x) ^ (α_exp k)

/-- Partition function `Z = ∑ x, ∏ k, (P k x) ^ (α_exp k)` of a Product-of-Experts ensemble. -/
def poeZ {α : Type} [Fintype α] {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) : ℝ :=
  ∑ x : α, poeUnnorm α_exp P x

/-- Normalized Boltzmann Product-of-Experts distribution `Q*(x) = poeUnnorm(x) / poeZ`. -/
def poeNorm {α : Type} [Fintype α] {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α) : ℝ :=
  poeUnnorm α_exp P x / poeZ α_exp P

/-- Kullback–Leibler divergence `D_KL(q ‖ p) = ∑ x, q x * log (q x / p x)`. -/
def klDiv {α : Type} [Fintype α] (q p : α → ℝ) : ℝ :=
  ∑ x : α, q x * Real.log (q x / p x)

/-- Shannon entropy `H(p) = - ∑ x, p x * log (p x)` (in nats). -/
def shannonEntropy {α : Type} [Fintype α] (p : α → ℝ) : ℝ :=
  - ∑ x : α, p x * Real.log (p x)

/-- Power-sharpening partition function `Z_γ(p) = ∑ x, (p x) ^ γ`. -/
def sharpenZ {α : Type} [Fintype α] (γ : ℝ) (p : α → ℝ) : ℝ :=
  ∑ x : α, (p x) ^ γ

/-- Power-sharpened distribution `Q_γ(x) = (p x) ^ γ / Z_γ(p)`. -/
def sharpenDist {α : Type} [Fintype α] (γ : ℝ) (p : α → ℝ) (x : α) : ℝ :=
  (p x) ^ γ / sharpenZ γ p

/-- Concrete `K = 2` equal weights `![1 / 2, 1 / 2]`. -/
def wWitness_2 : Fin 2 → ℝ :=
  ![1 / 2, 1 / 2]

/-- Concrete `K = 2, α = Fin 2` expert distributions: expert `0` is `![1, 0]` (strict veto on
token `1`) and expert `1` is `![1 / 4, 3 / 4]` (positive mass on token `1`). -/
def pWitness_2 : Fin 2 → Fin 2 → ℝ :=
  ![![1, 0], ![1 / 4, 3 / 4]]

/-- Concrete `α = Fin 2` non-uniform strictly positive distribution `![3 / 4, 1 / 4]` for
power-sharpening witness. -/
def pSharp_2 : Fin 2 → ℝ :=
  ![3 / 4, 1 / 4]

/-- Mixture likelihood `∑ k, w k * L n k` of sample `n` under simplex weights `w`. -/
def emMixLik {N K : ℕ} (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ) (n : Fin N) : ℝ :=
  ∑ k : Fin K, w k * L n k

/-- EM posterior responsibility `(w k * L n k) / (∑ j, w j * L n j)` of expert `k` on sample `n`. -/
def emResp {N K : ℕ} (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ) (n : Fin N) (k : Fin K) : ℝ :=
  (w k * L n k) / emMixLik L w n

/-- One-step EM updated simplex weight `(1 / N) * ∑ n, emResp L w n k`. -/
def emStep {N K : ℕ} (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ) (k : Fin K) : ℝ :=
  (∑ n : Fin N, emResp L w n k) / (N : ℝ)

/-- Total mixture log-likelihood `∑ n, log (∑ k, w k * L n k)`. -/
def emTotalLogLik {N K : ℕ} (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ) : ℝ :=
  ∑ n : Fin N, Real.log (emMixLik L w n)

/-- Mean per-sample mixture log-likelihood `emTotalLogLik L w / N`. -/
def emMeanLogLik {N K : ℕ} (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ) : ℝ :=
  emTotalLogLik L w / (N : ℝ)

/-- Softmax weights `exp (ℓ j) / ∑ m, exp (ℓ m)` from arbitrary real logits `ℓ : Fin M → ℝ`. -/
def softmaxWeights {M : ℕ} (ℓ : Fin M → ℝ) (j : Fin M) : ℝ :=
  Real.exp (ℓ j) / ∑ m : Fin M, Real.exp (ℓ m)

/-- Pushforward distribution onto `Fin V` induced by `val : Fin M → Fin V` and weights `a`. -/
def pushforwardDist {M V : ℕ} (val : Fin M → Fin V) (a : Fin M → ℝ) (v : Fin V) : ℝ :=
  ∑ j : Fin M, if val j = v then a j else 0

/-- Spherical kernel attention logits `τ * ⟨K_mem j, q⟩`. -/
def sphAttnLogit {M D : ℕ} (K_mem : Fin M → Fin D → ℝ) (q : Fin D → ℝ) (τ : ℝ) (j : Fin M) : ℝ :=
  τ * dotProduct (K_mem j) q

/-- Spherical kernel attention weights `softmax (τ * ⟨K_mem j, q⟩)`. -/
def sphAttnWeights {M D : ℕ} (K_mem : Fin M → Fin D → ℝ) (q : Fin D → ℝ) (τ : ℝ) (j : Fin M) : ℝ :=
  softmaxWeights (sphAttnLogit K_mem q τ) j

/-- Pushforward token distribution of spherical kernel attention onto `Fin V`. -/
def sphAttnDist {M D V : ℕ} (K_mem : Fin M → Fin D → ℝ) (val : Fin M → Fin V)
    (q : Fin D → ℝ) (τ : ℝ) (v : Fin V) : ℝ :=
  pushforwardDist val (sphAttnWeights K_mem q τ) v

/-- Joint multiplicative trajectory probability `∏ t, p t`. -/
def pathProb {L : ℕ} (p : Fin L → ℝ) : ℝ :=
  ∏ t : Fin L, p t

/-- Additive Hamiltonian / negative log-likelihood trajectory action `∑ t, (-Real.log (p t))`. -/
def pathAction {L : ℕ} (p : Fin L → ℝ) : ℝ :=
  ∑ t : Fin L, (-Real.log (p t))

end CoreDefinitions

/-! ## Helper Lemmas -/

section Helpers

private lemma vecNormSq_eq_sum_sq {D : ℕ} (u : Fin D → ℝ) :
    vecNormSq u = ∑ k : Fin D, (u k) ^ 2 := by
  unfold vecNormSq dotProduct
  refine Finset.sum_congr rfl fun k _ => ?_
  ring

private lemma vecNormSq_nonneg {D : ℕ} (u : Fin D → ℝ) : 0 ≤ vecNormSq u := by
  rw [vecNormSq_eq_sum_sq]
  exact Finset.sum_nonneg fun k _ => sq_nonneg (u k)

private lemma vecNormSq_eq_zero_iff {D : ℕ} (u : Fin D → ℝ) : vecNormSq u = 0 ↔ u = 0 := by
  rw [vecNormSq_eq_sum_sq, Finset.sum_eq_zero_iff_of_nonneg (fun k _ => sq_nonneg (u k))]
  constructor
  · intro h
    funext k
    exact sq_eq_zero_iff.mp (h k (Finset.mem_univ k))
  · intro h k _
    rw [h, Pi.zero_apply]
    norm_num

private lemma vecNormSq_sub_unit {D : ℕ} (u q : Fin D → ℝ)
    (hu : vecNormSq u = 1) (hq : vecNormSq q = 1) :
    vecNormSq (u - q) = 2 * (1 - dotProduct u q) := by
  have hexp : vecNormSq (u - q) = vecNormSq u - 2 * dotProduct u q + vecNormSq q := by
    unfold vecNormSq dotProduct
    calc ∑ k : Fin D, (u k - q k) * (u k - q k)
        = ∑ k : Fin D, (u k * u k - 2 * (u k * q k) + q k * q k) := by
            refine Finset.sum_congr rfl fun k _ => ?_
            ring
      _ = (∑ k : Fin D, u k * u k) - 2 * (∑ k : Fin D, u k * q k) + ∑ k : Fin D, q k * q k := by
            rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [hexp, hu, hq]
  ring

private lemma klDiv_nonneg_and_eq_zero_iff {α : Type} [Fintype α] (q p : α → ℝ)
    (hq : isPosDist q) (hp : isPosDist p) :
    0 ≤ klDiv q p ∧ (klDiv q p = 0 ↔ q = p) := by
  have hterm : ∀ x : α, 0 ≤ q x * Real.log (q x / p x) - (q x - p x) := by
    intro x
    have hqx : 0 < q x := hq.1 x
    have hpx : 0 < p x := hp.1 x
    have hdiv_pos : 0 < p x / q x := div_pos hpx hqx
    have hlog := Real.log_le_sub_one_of_pos hdiv_pos
    have hneg : Real.log (p x / q x) = -Real.log (q x / p x) := by
      rw [Real.log_div (ne_of_gt hpx) (ne_of_gt hqx),
        Real.log_div (ne_of_gt hqx) (ne_of_gt hpx)]
      ring
    rw [hneg] at hlog
    have hmul := mul_le_mul_of_nonneg_left hlog (le_of_lt hqx)
    have hsimp : q x * (p x / q x - 1) = p x - q x := by
      field_simp [ne_of_gt hqx]
    rw [hsimp] at hmul
    linarith
  have hsum_diff : ∑ x : α, (q x * Real.log (q x / p x) - (q x - p x)) = klDiv q p := by
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, hq.2, hp.2, sub_self, sub_zero]
    rfl
  have hnn : 0 ≤ klDiv q p := by
    rw [← hsum_diff]
    exact Finset.sum_nonneg fun x _ => hterm x
  have hiff : klDiv q p = 0 ↔ q = p := by
    constructor
    · intro hkl
      have hsum0 : ∑ x : α, (q x * Real.log (q x / p x) - (q x - p x)) = 0 := by
        rw [hsum_diff, hkl]
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun x _ => hterm x)).mp hsum0
      funext x
      have hx := hall x (Finset.mem_univ x)
      have hqx : 0 < q x := hq.1 x
      have hpx : 0 < p x := hp.1 x
      have hdiv_pos : 0 < p x / q x := div_pos hpx hqx
      by_contra hne
      have hdiv_ne : p x / q x ≠ 1 := by
        intro h1
        apply hne
        have : p x = q x := (div_eq_one_iff_eq (ne_of_gt hqx)).mp h1
        exact this.symm
      have hlt := Real.log_lt_sub_one_of_pos hdiv_pos hdiv_ne
      have hneg : Real.log (p x / q x) = -Real.log (q x / p x) := by
        rw [Real.log_div (ne_of_gt hpx) (ne_of_gt hqx),
          Real.log_div (ne_of_gt hqx) (ne_of_gt hpx)]
        ring
      rw [hneg] at hlt
      have hmul := mul_lt_mul_of_pos_left hlt hqx
      have hsimp : q x * (p x / q x - 1) = p x - q x := by
        field_simp [ne_of_gt hqx]
      rw [hsimp] at hmul
      linarith
    · intro hqp
      subst hqp
      unfold klDiv
      refine Finset.sum_eq_zero fun x _ => ?_
      rw [div_self (ne_of_gt (hq.1 x)), Real.log_one, mul_zero]
  exact ⟨hnn, hiff⟩

private lemma finset_prod_rpow_helper {ι : Type*} (s : Finset ι) (f : ι → ℝ) (γ : ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) :
    (∏ i ∈ s, f i) ^ γ = ∏ i ∈ s, (f i) ^ γ := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp
  | @insert a s ha ih =>
    have ha0 : 0 ≤ f a := hf a (Finset.mem_insert_self a s)
    have hs0 : ∀ i ∈ s, 0 ≤ f i := fun i hi => hf i (Finset.mem_insert_of_mem hi)
    have hprod0 : 0 ≤ ∏ i ∈ s, f i := Finset.prod_nonneg hs0
    rw [Finset.prod_insert ha, Finset.prod_insert ha, Real.mul_rpow ha0 hprod0, ih hs0]

private lemma isPosDist_nonempty_fin {K : ℕ} (w : Fin K → ℝ) (hw : isPosDist w) :
    (Finset.univ : Finset (Fin K)).Nonempty := by
  by_contra h
  rw [Finset.not_nonempty_iff_eq_empty] at h
  have h0 : ∑ k : Fin K, w k = 0 := by rw [h, Finset.sum_empty]
  linarith [hw.2]

end Helpers

/-! ## Part 1: Wall #3 — Orthogonal Tensor Superposition Binding & Cross-Talk Geometry -/

section Part1

private lemma tensorBind_mulVec {D m : ℕ} (K V : Fin m → Fin D → ℝ) (q : Fin D → ℝ) :
    (tensorBind K V).mulVec q = ∑ j : Fin m, (dotProduct (K j) q) • V j := by
  ext r
  unfold tensorBind
  simp only [Matrix.mulVec, dotProduct, Matrix.sum_apply, Finset.sum_apply, Matrix.vecMulVec_apply,
    Pi.smul_apply, smul_eq_mul]
  calc ∑ c : Fin D, (∑ j : Fin m, V j r * K j c) * q c
      = ∑ c : Fin D, ∑ j : Fin m, (V j r * K j c) * q c := by
          refine Finset.sum_congr rfl fun c _ => Finset.sum_mul _ _ _
    _ = ∑ j : Fin m, ∑ c : Fin D, (V j r * K j c) * q c := Finset.sum_comm
    _ = ∑ j : Fin m, (∑ c : Fin D, K j c * q c) * V j r := by
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun c _ => ?_
          ring

private lemma thm1_a_general_crosstalk :
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (q : Fin D → ℝ),
      (tensorBind K V).mulVec q = ∑ j : Fin m, (dotProduct (K j) q) • V j) ∧
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (i : Fin m),
      (tensorBind K V).mulVec (K i) =
        (dotProduct (K i) (K i)) • V i +
          ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j) ∧
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (i : Fin m),
      dotProduct (K i) (K i) = 1 →
      (tensorBind K V).mulVec (K i) - V i =
        ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j) := by
  have h1 : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (q : Fin D → ℝ),
      (tensorBind K V).mulVec q = ∑ j : Fin m, (dotProduct (K j) q) • V j :=
    fun K V q => tensorBind_mulVec K V q
  have h2 : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (i : Fin m),
      (tensorBind K V).mulVec (K i) =
        (dotProduct (K i) (K i)) • V i +
          ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j := by
    intro D m K V i
    rw [h1 K V (K i)]
    exact (Finset.add_sum_erase Finset.univ (fun j => (dotProduct (K j) (K i)) • V j)
      (Finset.mem_univ i)).symm
  have h3 : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (i : Fin m),
      dotProduct (K i) (K i) = 1 →
      (tensorBind K V).mulVec (K i) - V i =
        ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j := by
    intro D m K V i hnorm
    rw [h2 K V i, hnorm, one_smul, add_sub_cancel_left]
  exact ⟨h1, h2, h3⟩

private lemma thm1_b_orthogonal_zero_interference :
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K →
      ∀ i : Fin m,
        (tensorBind K V).mulVec (K i) = V i ∧
        vecNormSq ((tensorBind K V).mulVec (K i) - V i) = 0) ∧
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K → isOrthonormal V →
      ∀ i : Fin m,
        vecNormSq ((tensorBind K V).mulVec (K i)) = 1 ∧
        (∀ i' : Fin m, dotProduct (V i') ((tensorBind K V).mulVec (K i)) = if i' = i then 1 else 0) ∧
        (∀ i' : Fin m, i' ≠ i →
          dotProduct (V i) ((tensorBind K V).mulVec (K i)) -
            dotProduct (V i') ((tensorBind K V).mulVec (K i)) = 1 ∧
          dotProduct (V i') ((tensorBind K V).mulVec (K i)) <
            dotProduct (V i) ((tensorBind K V).mulVec (K i)))) := by
  have hret : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K →
      ∀ i : Fin m,
        (tensorBind K V).mulVec (K i) = V i ∧
        vecNormSq ((tensorBind K V).mulVec (K i) - V i) = 0 := by
    intro D m K V hK i
    have hcross : ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j = 0 := by
      refine Finset.sum_eq_zero fun j hj => ?_
      have hji : j ≠ i := (Finset.mem_erase.mp hj).1
      rw [hK j i, if_neg hji, zero_smul]
    have heq : (tensorBind K V).mulVec (K i) = V i := by
      rw [thm1_a_general_crosstalk.2.1 K V i, hK i i, if_pos rfl, one_smul, hcross, add_zero]
    refine ⟨heq, ?_⟩
    rw [heq, sub_self, (vecNormSq_eq_zero_iff 0).mpr rfl]
  have hdec : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K → isOrthonormal V →
      ∀ i : Fin m,
        vecNormSq ((tensorBind K V).mulVec (K i)) = 1 ∧
        (∀ i' : Fin m, dotProduct (V i') ((tensorBind K V).mulVec (K i)) = if i' = i then 1 else 0) ∧
        (∀ i' : Fin m, i' ≠ i →
          dotProduct (V i) ((tensorBind K V).mulVec (K i)) -
            dotProduct (V i') ((tensorBind K V).mulVec (K i)) = 1 ∧
          dotProduct (V i') ((tensorBind K V).mulVec (K i)) <
            dotProduct (V i) ((tensorBind K V).mulVec (K i))) := by
    intro D m K V hK hV i
    have heq : (tensorBind K V).mulVec (K i) = V i := (hret K V hK i).1
    have hnorm : vecNormSq ((tensorBind K V).mulVec (K i)) = 1 := by
      rw [heq]
      unfold vecNormSq
      rw [hV i i, if_pos rfl]
    have hread : ∀ i' : Fin m,
        dotProduct (V i') ((tensorBind K V).mulVec (K i)) = if i' = i then 1 else 0 := by
      intro i'
      rw [heq, hV i' i]
    have hmargin : ∀ i' : Fin m, i' ≠ i →
        dotProduct (V i) ((tensorBind K V).mulVec (K i)) -
          dotProduct (V i') ((tensorBind K V).mulVec (K i)) = 1 ∧
        dotProduct (V i') ((tensorBind K V).mulVec (K i)) <
          dotProduct (V i) ((tensorBind K V).mulVec (K i)) := by
      intro i' hne
      rw [hread i, if_pos rfl, hread i', if_neg hne]
      constructor <;> norm_num
    exact ⟨hnorm, hread, hmargin⟩
  exact ⟨hret, hdec⟩

private lemma thm1_c_frobenius_energy_conservation :
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      ZeroNNFrontier.frobSq (tensorBind K V) =
        ∑ j : Fin m, ∑ l : Fin m, dotProduct (V j) (V l) * dotProduct (K j) (K l)) ∧
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K →
      ZeroNNFrontier.frobSq (tensorBind K V) = ∑ j : Fin m, dotProduct (V j) (V j)) ∧
    (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K → isOrthonormal V →
      ZeroNNFrontier.frobSq (tensorBind K V) = (m : ℝ)) := by
  have hgen : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      ZeroNNFrontier.frobSq (tensorBind K V) =
        ∑ j : Fin m, ∑ l : Fin m, dotProduct (V j) (V l) * dotProduct (K j) (K l) := by
    intro D m K V
    unfold ZeroNNFrontier.frobSq tensorBind dotProduct
    simp only [Matrix.sum_apply, Matrix.vecMulVec_apply]
    calc ∑ r : Fin D, ∑ c : Fin D, (∑ j : Fin m, V j r * K j c) ^ 2
        = ∑ r : Fin D, ∑ c : Fin D, ∑ j : Fin m, ∑ l : Fin m,
            (V j r * V l r) * (K j c * K l c) := by
            refine Finset.sum_congr rfl fun r _ => Finset.sum_congr rfl fun c _ => ?_
            rw [sq, Finset.sum_mul]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun l _ => ?_
            ring
      _ = ∑ j : Fin m, ∑ l : Fin m, ∑ r : Fin D, ∑ c : Fin D,
            (V j r * V l r) * (K j c * K l c) := by
            trans (∑ r : Fin D, ∑ j : Fin m, ∑ c : Fin D, ∑ l : Fin m,
              (V j r * V l r) * (K j c * K l c))
            · refine Finset.sum_congr rfl fun r _ => Finset.sum_comm
            · rw [Finset.sum_comm]
              refine Finset.sum_congr rfl fun j _ => ?_
              trans (∑ r : Fin D, ∑ l : Fin m, ∑ c : Fin D,
                (V j r * V l r) * (K j c * K l c))
              · refine Finset.sum_congr rfl fun r _ => Finset.sum_comm
              · exact Finset.sum_comm
      _ = ∑ j : Fin m, ∑ l : Fin m,
            (∑ r : Fin D, V j r * V l r) * (∑ c : Fin D, K j c * K l c) := by
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun l _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun r _ => (Finset.mul_sum _ _ _).symm
  have horthK : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K →
      ZeroNNFrontier.frobSq (tensorBind K V) = ∑ j : Fin m, dotProduct (V j) (V j) := by
    intro D m K V hK
    rw [hgen K V]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hinner : ∑ l : Fin m, dotProduct (V j) (V l) * dotProduct (K j) (K l) =
        dotProduct (V j) (V j) := by
      calc ∑ l : Fin m, dotProduct (V j) (V l) * dotProduct (K j) (K l)
          = ∑ l : Fin m, if j = l then dotProduct (V j) (V l) else 0 := by
              refine Finset.sum_congr rfl fun l _ => ?_
              rw [hK j l]
              split_ifs <;> simp
        _ = dotProduct (V j) (V j) := by
              rw [Finset.sum_ite_eq Finset.univ j (fun l => dotProduct (V j) (V l)),
                if_pos (Finset.mem_univ j)]
    exact hinner
  have horthKV : ∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
      isOrthonormal K → isOrthonormal V →
      ZeroNNFrontier.frobSq (tensorBind K V) = (m : ℝ) := by
    intro D m K V hK hV
    rw [horthK K V hK]
    calc ∑ j : Fin m, dotProduct (V j) (V j)
        = ∑ _j : Fin m, (1 : ℝ) := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [hV j j, if_pos rfl]
      _ = (m : ℝ) := by simp
  exact ⟨hgen, horthK, horthKV⟩

private lemma thm1_d_nonorthogonal_crosstalk_witness :
    isOrthonormal vOrth_2 ∧
    isOrthonormal kOrth_2 ∧
    vecNormSq (kNon_2 0) = 1 ∧
    vecNormSq (kNon_2 1) = 1 ∧
    dotProduct (kNon_2 1) (kNon_2 0) = 3 / 5 ∧
    dotProduct (kNon_2 1) (kNon_2 0) ≠ 0 ∧
    (tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0) = vOrth_2 0 ∧
    vecNormSq ((tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0) - vOrth_2 0) = 0 ∧
    dotProduct (vOrth_2 1) ((tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0)) = 0 ∧
    ZeroNNFrontier.frobSq (tensorBind kOrth_2 vOrth_2) = 2 ∧
    (tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) = ![1, 3 / 5] ∧
    vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) = 9 / 25 ∧
    0 < vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) ∧
    dotProduct (vOrth_2 1) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) = 3 / 5 ∧
    dotProduct (vOrth_2 0) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) -
      dotProduct (vOrth_2 1) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) = 2 / 5 ∧
    ZeroNNFrontier.frobSq (tensorBind kNon_2 vOrth_2) = 2 := by
  have hv : isOrthonormal vOrth_2 := by
    intro i j
    fin_cases i <;> fin_cases j <;> simp [vOrth_2, dotProduct, Fin.sum_univ_two]
  have hk : isOrthonormal kOrth_2 := by
    intro i j
    fin_cases i <;> fin_cases j <;> simp [kOrth_2, dotProduct, Fin.sum_univ_two]
  have hkn0 : vecNormSq (kNon_2 0) = 1 := by
    simp [vecNormSq, kNon_2, dotProduct, Fin.sum_univ_two]
  have hkn1 : vecNormSq (kNon_2 1) = 1 := by
    simp [vecNormSq, kNon_2, dotProduct, Fin.sum_univ_two]
    norm_num
  have hkn_dot : dotProduct (kNon_2 1) (kNon_2 0) = 3 / 5 := by
    simp [kNon_2, dotProduct, Fin.sum_univ_two]
  have hkn_ne : dotProduct (kNon_2 1) (kNon_2 0) ≠ 0 := by
    rw [hkn_dot]; norm_num
  have horth_ret := thm1_b_orthogonal_zero_interference.1 kOrth_2 vOrth_2 hk 0
  have horth_read : dotProduct (vOrth_2 1) ((tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0)) = 0 := by
    have := (thm1_b_orthogonal_zero_interference.2 kOrth_2 vOrth_2 hk hv 0).2.1 1
    simpa using this
  have horth_frob : ZeroNNFrontier.frobSq (tensorBind kOrth_2 vOrth_2) = 2 := by
    have := thm1_c_frobenius_energy_conservation.2.2 kOrth_2 vOrth_2 hk hv
    simpa using this
  have hnon_ret : (tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) = ![1, 3 / 5] := by
    rw [tensorBind_mulVec]
    ext r
    fin_cases r <;> simp [kNon_2, vOrth_2, dotProduct, Fin.sum_univ_two]
  have hnon_err : vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) = 9 / 25 := by
    rw [hnon_ret]
    simp [vecNormSq, vOrth_2, dotProduct, Fin.sum_univ_two]
    norm_num
  have hnon_pos : 0 < vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) := by
    rw [hnon_err]; norm_num
  have hnon_read1 : dotProduct (vOrth_2 1) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) = 3 / 5 := by
    rw [hnon_ret]
    simp [vOrth_2, dotProduct, Fin.sum_univ_two]
  have hnon_margin :
      dotProduct (vOrth_2 0) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) -
        dotProduct (vOrth_2 1) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) = 2 / 5 := by
    rw [hnon_ret]
    simp [vOrth_2, dotProduct, Fin.sum_univ_two]
    norm_num
  have hnon_frob : ZeroNNFrontier.frobSq (tensorBind kNon_2 vOrth_2) = 2 := by
    rw [thm1_c_frobenius_energy_conservation.1]
    simp [vOrth_2, kNon_2, dotProduct, Fin.sum_univ_two]
    norm_num
  exact ⟨hv, hk, hkn0, hkn1, hkn_dot, hkn_ne, horth_ret.1, horth_ret.2, horth_read, horth_frob,
    hnon_ret, hnon_err, hnon_pos, hnon_read1, hnon_margin, hnon_frob⟩

/-- **THEOREM 1 (`root := .mathematics`):**
Orthogonal Key-Value Entity-Role Tensor Superposition Binding & Cross-Talk Geometry:
1. **(1a) Exact General Cross-Talk Retrieval Identity (Arbitrary `D, m : ℕ`):**
   `(tensorBind K V).mulVec q = ∑ j, ⟨K j, q⟩ • V j` for every query `q`, and
   `(tensorBind K V).mulVec (K i) = ⟨K i, K i⟩ • V i + ∑ j ∈ univ.erase i, ⟨K j, K i⟩ • V j`,
   isolating the exact cross-talk residual when `⟨K i, K i⟩ = 1`.
2. **(1b) Exact Zero-Interference Orthogonal Retrieval & Unit-Margin Decoding (Arbitrary Equal Dimension `D, m : ℕ`):**
   Whenever `isOrthonormal K`, `(tensorBind K V).mulVec (K i) = V i` with zero squared error;
   whenever BOTH `isOrthonormal K` and `isOrthonormal V`, every retrieved vector has unit norm
   (`vecNormSq = 1`), inner-product (unit-norm cosine) readout equals `if i' = i then 1 else 0`,
   and the exact bound entity `i` dominates every `i' ≠ i` with exact margin `1`.
3. **(1c) Exact Frobenius Superposition Energy Conservation (Arbitrary Equal Dimension `D, m : ℕ`):**
   Proves the general Gram-product identity
   `frobSq (tensorBind K V) = ∑ j, ∑ l, ⟨V j, V l⟩ * ⟨K j, K l⟩`, collapsing to
   `∑ j, ⟨V j, V j⟩` under orthonormal keys and `(m : ℝ)` under jointly orthonormal keys and values.
4. **(1d) Concrete `D = 2, m = 2` Non-Orthogonal Cross-Talk Witness vs. Orthonormal Baseline:**
   Exhibits unit non-orthogonal keys `kNon_2 = ![ ![1, 0], ![3 / 5, 4 / 5] ]` against orthonormal
   keys `kOrth_2` and values `vOrth_2`, proving zero error (`0`) and `frobSq = 2` for `kOrth_2`
   (yielding baseline margin `1` via `(1b)`) versus exact cross-talk vector `![1, 3 / 5]`, squared
   retrieval error `9 / 25 > 0`, wrong-entity readout `3 / 5`, margin `2 / 5`, and unchanged
   `frobSq = 2` for `kNon_2`. -/
theorem orthogonal_tensor_binding_and_crosstalk_geometry :
    -- (1a) General Cross-Talk Retrieval Identity (arbitrary D, m : ℕ)
    ((∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (q : Fin D → ℝ),
        (tensorBind K V).mulVec q = ∑ j : Fin m, (dotProduct (K j) q) • V j) ∧
     (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (i : Fin m),
        (tensorBind K V).mulVec (K i) =
          (dotProduct (K i) (K i)) • V i +
            ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j) ∧
     (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ) (i : Fin m),
        dotProduct (K i) (K i) = 1 →
        (tensorBind K V).mulVec (K i) - V i =
          ∑ j ∈ Finset.univ.erase i, (dotProduct (K j) (K i)) • V j)) ∧
    -- (1b) Zero-Interference Orthogonal Retrieval & Unit-Margin Decoding (arbitrary D, m : ℕ)
    ((∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
        isOrthonormal K →
        ∀ i : Fin m,
          (tensorBind K V).mulVec (K i) = V i ∧
          vecNormSq ((tensorBind K V).mulVec (K i) - V i) = 0) ∧
     (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
        isOrthonormal K → isOrthonormal V →
        ∀ i : Fin m,
          vecNormSq ((tensorBind K V).mulVec (K i)) = 1 ∧
          (∀ i' : Fin m,
            dotProduct (V i') ((tensorBind K V).mulVec (K i)) = if i' = i then 1 else 0) ∧
          (∀ i' : Fin m, i' ≠ i →
            dotProduct (V i) ((tensorBind K V).mulVec (K i)) -
              dotProduct (V i') ((tensorBind K V).mulVec (K i)) = 1 ∧
            dotProduct (V i') ((tensorBind K V).mulVec (K i)) <
              dotProduct (V i) ((tensorBind K V).mulVec (K i))))) ∧
    -- (1c) Frobenius Superposition Energy Conservation (arbitrary D, m : ℕ)
    ((∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
        ZeroNNFrontier.frobSq (tensorBind K V) =
          ∑ j : Fin m, ∑ l : Fin m, dotProduct (V j) (V l) * dotProduct (K j) (K l)) ∧
     (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
        isOrthonormal K →
        ZeroNNFrontier.frobSq (tensorBind K V) = ∑ j : Fin m, dotProduct (V j) (V j)) ∧
     (∀ {D m : ℕ} (K V : Fin m → Fin D → ℝ),
        isOrthonormal K → isOrthonormal V →
        ZeroNNFrontier.frobSq (tensorBind K V) = (m : ℝ))) ∧
    -- (1d) Concrete D = 2, m = 2 Non-Orthogonal Cross-Talk Witness vs. Orthonormal Baseline
    (isOrthonormal vOrth_2 ∧
     isOrthonormal kOrth_2 ∧
     vecNormSq (kNon_2 0) = 1 ∧
     vecNormSq (kNon_2 1) = 1 ∧
     dotProduct (kNon_2 1) (kNon_2 0) = 3 / 5 ∧
     dotProduct (kNon_2 1) (kNon_2 0) ≠ 0 ∧
     (tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0) = vOrth_2 0 ∧
     vecNormSq ((tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0) - vOrth_2 0) = 0 ∧
     dotProduct (vOrth_2 1) ((tensorBind kOrth_2 vOrth_2).mulVec (kOrth_2 0)) = 0 ∧
     ZeroNNFrontier.frobSq (tensorBind kOrth_2 vOrth_2) = 2 ∧
     (tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) = ![1, 3 / 5] ∧
     vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) = 9 / 25 ∧
     0 < vecNormSq ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0) - vOrth_2 0) ∧
     dotProduct (vOrth_2 1) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) = 3 / 5 ∧
     dotProduct (vOrth_2 0) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) -
       dotProduct (vOrth_2 1) ((tensorBind kNon_2 vOrth_2).mulVec (kNon_2 0)) = 2 / 5 ∧
     ZeroNNFrontier.frobSq (tensorBind kNon_2 vOrth_2) = 2) :=
  ⟨thm1_a_general_crosstalk, thm1_b_orthogonal_zero_interference,
    thm1_c_frobenius_energy_conservation, thm1_d_nonorthogonal_crosstalk_witness⟩

end Part1

/-! ## Part 2: Wall #4A & #4B — Support Union vs. Intersection, Boltzmann PoE KL-Barycenter, & Over-Sharpening -/

section Part2

private lemma thm2_a_support_union_vs_intersection :
    (∀ {α : Type} {K : ℕ} (w : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
      (∀ k : Fin K, 0 < w k) → (∀ k : Fin K, 0 ≤ P k x) →
      (0 < addMix w P x ↔ ∃ k : Fin K, 0 < P k x)) ∧
    (∀ {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
      (∀ k : Fin K, 0 < α_exp k) → (∀ k : Fin K, 0 ≤ P k x) →
      (0 < poeUnnorm α_exp P x ↔ ∀ k : Fin K, 0 < P k x)) ∧
    (∀ {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
      (∀ k : Fin K, 0 < α_exp k) → (∀ k : Fin K, 0 ≤ P k x) →
      (∃ k : Fin K, P k x = 0) → poeUnnorm α_exp P x = 0) ∧
    ((∀ k : Fin 2, (∀ x : Fin 2, 0 ≤ pWitness_2 k x) ∧ (∑ x : Fin 2, pWitness_2 k x = 1)) ∧
     pWitness_2 0 1 = 0 ∧
     0 < pWitness_2 1 1 ∧
     addMix wWitness_2 pWitness_2 1 = 3 / 8 ∧
     0 < addMix wWitness_2 pWitness_2 1 ∧
     poeUnnorm wWitness_2 pWitness_2 1 = 0 ∧
     poeUnnorm wWitness_2 pWitness_2 0 = 1 / 2 ∧
     poeNorm wWitness_2 pWitness_2 0 = 1 ∧
     poeNorm wWitness_2 pWitness_2 1 = 0) := by
  have hadd : ∀ {α : Type} {K : ℕ} (w : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
      (∀ k : Fin K, 0 < w k) → (∀ k : Fin K, 0 ≤ P k x) →
      (0 < addMix w P x ↔ ∃ k : Fin K, 0 < P k x) := by
    intro α K w P x hw hP
    constructor
    · intro hpos
      by_contra hnone
      push Not at hnone
      have hsum0 : addMix w P x = 0 := by
        unfold addMix
        refine Finset.sum_eq_zero fun k _ => ?_
        have hpk0 : P k x = 0 := le_antisymm (hnone k) (hP k)
        rw [hpk0, mul_zero]
      linarith
    · rintro ⟨k₀, hk₀⟩
      have hterm_pos : 0 < w k₀ * P k₀ x := mul_pos (hw k₀) hk₀
      have hle : w k₀ * P k₀ x ≤ addMix w P x := by
        unfold addMix
        exact Finset.single_le_sum (fun k _ => mul_nonneg (le_of_lt (hw k)) (hP k))
          (Finset.mem_univ k₀)
      linarith
  have hveto : ∀ {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
      (∀ k : Fin K, 0 < α_exp k) → (∀ k : Fin K, 0 ≤ P k x) →
      (∃ k : Fin K, P k x = 0) → poeUnnorm α_exp P x = 0 := by
    intro α K α_exp P x hα _hP ⟨k₀, hk₀⟩
    unfold poeUnnorm
    refine Finset.prod_eq_zero (Finset.mem_univ k₀) ?_
    rw [hk₀, Real.zero_rpow (ne_of_gt (hα k₀))]
  have hpoe : ∀ {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
      (∀ k : Fin K, 0 < α_exp k) → (∀ k : Fin K, 0 ≤ P k x) →
      (0 < poeUnnorm α_exp P x ↔ ∀ k : Fin K, 0 < P k x) := by
    intro α K α_exp P x hα hP
    constructor
    · intro hpos k
      by_contra hle
      have hpk0 : P k x = 0 := le_antisymm (not_lt.mp hle) (hP k)
      have hzero : poeUnnorm α_exp P x = 0 := hveto α_exp P x hα hP ⟨k, hpk0⟩
      linarith
    · intro hall
      unfold poeUnnorm
      exact Finset.prod_pos fun k _ => Real.rpow_pos_of_pos (hall k) (α_exp k)
  have hwit :
      (∀ k : Fin 2, (∀ x : Fin 2, 0 ≤ pWitness_2 k x) ∧ (∑ x : Fin 2, pWitness_2 k x = 1)) ∧
      pWitness_2 0 1 = 0 ∧
      0 < pWitness_2 1 1 ∧
      addMix wWitness_2 pWitness_2 1 = 3 / 8 ∧
      0 < addMix wWitness_2 pWitness_2 1 ∧
      poeUnnorm wWitness_2 pWitness_2 1 = 0 ∧
      poeUnnorm wWitness_2 pWitness_2 0 = 1 / 2 ∧
      poeNorm wWitness_2 pWitness_2 0 = 1 ∧
      poeNorm wWitness_2 pWitness_2 1 = 0 := by
    have hvalid : ∀ k : Fin 2,
        (∀ x : Fin 2, 0 ≤ pWitness_2 k x) ∧ (∑ x : Fin 2, pWitness_2 k x = 1) := by
      intro k
      fin_cases k
      · refine ⟨fun x => by fin_cases x <;> norm_num [pWitness_2], ?_⟩
        simp [pWitness_2, Fin.sum_univ_two]
      · refine ⟨fun x => by fin_cases x <;> norm_num [pWitness_2], ?_⟩
        simp [pWitness_2, Fin.sum_univ_two]
        norm_num
    have hp01 : pWitness_2 0 1 = 0 := by simp [pWitness_2]
    have hp11 : 0 < pWitness_2 1 1 := by norm_num [pWitness_2]
    have hadd1 : addMix wWitness_2 pWitness_2 1 = 3 / 8 := by
      simp [addMix, wWitness_2, pWitness_2, Fin.sum_univ_two]
      norm_num
    have hadd1_pos : 0 < addMix wWitness_2 pWitness_2 1 := by rw [hadd1]; norm_num
    have hpoe1 : poeUnnorm wWitness_2 pWitness_2 1 = 0 := by
      refine hveto wWitness_2 pWitness_2 1
        (fun k => by fin_cases k <;> norm_num [wWitness_2])
        (fun k => (hvalid k).1 1) ⟨0, hp01⟩
    have hpoe0 : poeUnnorm wWitness_2 pWitness_2 0 = 1 / 2 := by
      unfold poeUnnorm
      rw [Fin.prod_univ_two]
      simp only [wWitness_2, pWitness_2, Matrix.cons_val_zero, Matrix.cons_val_one]
      have hquarter : ((1 / 4 : ℝ)) ^ (1 / 2 : ℝ) = 1 / 2 := by
        have hsq : (1 / 4 : ℝ) = (1 / 2 : ℝ) ^ (2 : ℝ) := by norm_num
        rw [hsq, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 1 / 2)]
        norm_num
      rw [Real.one_rpow, one_mul, hquarter]
    have hZ : poeZ wWitness_2 pWitness_2 = 1 / 2 := by
      unfold poeZ
      rw [Fin.sum_univ_two, hpoe0, hpoe1, add_zero]
    have hnorm0 : poeNorm wWitness_2 pWitness_2 0 = 1 := by
      unfold poeNorm
      rw [hpoe0, hZ]
      norm_num
    have hnorm1 : poeNorm wWitness_2 pWitness_2 1 = 0 := by
      unfold poeNorm
      rw [hpoe1, zero_div]
    exact ⟨hvalid, hp01, hp11, hadd1, hadd1_pos, hpoe1, hpoe0, hnorm0, hnorm1⟩
  exact ⟨hadd, hpoe, hveto, hwit⟩

private lemma poeNorm_isPosDist {α : Type} [Fintype α] [Nonempty α] {K : ℕ}
    (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (hP : ∀ k : Fin K, isPosDist (P k)) :
    0 < poeZ α_exp P ∧ isPosDist (poeNorm α_exp P) := by
  have hunnorm_pos : ∀ x : α, 0 < poeUnnorm α_exp P x := fun x =>
    Finset.prod_pos fun k _ => Real.rpow_pos_of_pos ((hP k).1 x) (α_exp k)
  have hZ_pos : 0 < poeZ α_exp P :=
    Finset.sum_pos (fun x _ => hunnorm_pos x) Finset.univ_nonempty
  have hdist : isPosDist (poeNorm α_exp P) := by
    refine ⟨fun x => div_pos (hunnorm_pos x) hZ_pos, ?_⟩
    unfold poeNorm
    rw [← Finset.sum_div]
    exact div_self (ne_of_gt hZ_pos)
  exact ⟨hZ_pos, hdist⟩

private lemma thm2_b_boltzmann_poe_kl_barycenter :
    (∀ {α : Type} [Fintype α] (q p : α → ℝ),
      isPosDist q → isPosDist p →
      0 ≤ klDiv q p ∧ (klDiv q p = 0 ↔ q = p)) ∧
    (∀ {α : Type} [Fintype α] [Nonempty α] {K : ℕ}
      (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ),
      (∀ k : Fin K, isPosDist (P k)) →
      (∀ k : Fin K, 0 ≤ α_exp k) →
      (∑ k : Fin K, α_exp k = 1) →
      let Z := poeZ α_exp P
      let Q_star := poeNorm α_exp P
      0 < Z ∧ Z ≤ 1 ∧ 0 ≤ -Real.log Z ∧ isPosDist Q_star ∧
      (∀ Q : α → ℝ, isPosDist Q →
        ∑ k : Fin K, α_exp k * klDiv Q (P k) = klDiv Q Q_star - Real.log Z) ∧
      (∑ k : Fin K, α_exp k * klDiv Q_star (P k) = -Real.log Z) ∧
      (∀ Q : α → ℝ, isPosDist Q →
        ∑ k : Fin K, α_exp k * klDiv Q_star (P k) ≤ ∑ k : Fin K, α_exp k * klDiv Q (P k) ∧
        (∑ k : Fin K, α_exp k * klDiv Q (P k) = ∑ k : Fin K, α_exp k * klDiv Q_star (P k) ↔
          Q = Q_star)) ∧
      ((∃ k₁ k₂ : Fin K, 0 < α_exp k₁ ∧ 0 < α_exp k₂ ∧ P k₁ ≠ P k₂) →
        Z < 1 ∧ 0 < -Real.log Z)) := by
  refine ⟨fun q p hq hp => klDiv_nonneg_and_eq_zero_iff q p hq hp, ?_⟩
  intro α _ _ K α_exp P hP hα_nn hα_sum
  dsimp only
  set Z := poeZ α_exp P
  set Q_star := poeNorm α_exp P
  have hpoe_basic := poeNorm_isPosDist α_exp P hP
  have hZ_pos : 0 < Z := hpoe_basic.1
  have hQstar : isPosDist Q_star := hpoe_basic.2
  have hlog_Qstar : ∀ x : α,
      Real.log (Q_star x) = (∑ k : Fin K, α_exp k * Real.log (P k x)) - Real.log Z := by
    intro x
    have hunnorm_pos : 0 < poeUnnorm α_exp P x :=
      Finset.prod_pos fun k _ => Real.rpow_pos_of_pos ((hP k).1 x) (α_exp k)
    have hlog_unnorm : Real.log (poeUnnorm α_exp P x) =
        ∑ k : Fin K, α_exp k * Real.log (P k x) := by
      unfold poeUnnorm
      rw [Real.log_prod (fun k _ => ne_of_gt (Real.rpow_pos_of_pos ((hP k).1 x) (α_exp k)))]
      refine Finset.sum_congr rfl fun k _ => Real.log_rpow ((hP k).1 x) (α_exp k)
    change Real.log (poeUnnorm α_exp P x / Z) = _
    rw [Real.log_div (ne_of_gt hunnorm_pos) (ne_of_gt hZ_pos), hlog_unnorm]
  have hbary : ∀ Q : α → ℝ, isPosDist Q →
      ∑ k : Fin K, α_exp k * klDiv Q (P k) = klDiv Q Q_star - Real.log Z := by
    intro Q hQ
    have hkl_Qstar : klDiv Q Q_star =
        (∑ x : α, Q x * Real.log (Q x)) -
        (∑ k : Fin K, α_exp k * ∑ x : α, Q x * Real.log (P k x)) + Real.log Z := by
      unfold klDiv
      calc ∑ x : α, Q x * Real.log (Q x / Q_star x)
          = ∑ x : α, (Q x * Real.log (Q x) -
              Q x * (∑ k : Fin K, α_exp k * Real.log (P k x)) + Q x * Real.log Z) := by
              refine Finset.sum_congr rfl fun x _ => ?_
              rw [Real.log_div (ne_of_gt (hQ.1 x)) (ne_of_gt (hQstar.1 x)), hlog_Qstar x]
              ring
        _ = (∑ x : α, Q x * Real.log (Q x)) -
            (∑ x : α, ∑ k : Fin K, α_exp k * (Q x * Real.log (P k x))) +
            (∑ x : α, Q x) * Real.log Z := by
              rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul]
              congr 2
              refine Finset.sum_congr rfl fun x _ => ?_
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun k _ => ?_
              ring
        _ = (∑ x : α, Q x * Real.log (Q x)) -
            (∑ k : Fin K, α_exp k * ∑ x : α, Q x * Real.log (P k x)) + Real.log Z := by
              rw [hQ.2, one_mul, Finset.sum_comm]
              congr 2
              refine Finset.sum_congr rfl fun k _ => (Finset.mul_sum _ _ _).symm
    have hlhs : ∑ k : Fin K, α_exp k * klDiv Q (P k) =
        (∑ x : α, Q x * Real.log (Q x)) -
        (∑ k : Fin K, α_exp k * ∑ x : α, Q x * Real.log (P k x)) := by
      calc ∑ k : Fin K, α_exp k * klDiv Q (P k)
          = ∑ k : Fin K, (α_exp k * (∑ x : α, Q x * Real.log (Q x)) -
              α_exp k * (∑ x : α, Q x * Real.log (P k x))) := by
              refine Finset.sum_congr rfl fun k _ => ?_
              unfold klDiv
              have hsplit : ∑ x : α, Q x * Real.log (Q x / P k x) =
                  (∑ x : α, Q x * Real.log (Q x)) - ∑ x : α, Q x * Real.log (P k x) := by
                rw [← Finset.sum_sub_distrib]
                refine Finset.sum_congr rfl fun x _ => ?_
                rw [Real.log_div (ne_of_gt (hQ.1 x)) (ne_of_gt ((hP k).1 x))]
                ring
              rw [hsplit, mul_sub]
        _ = (∑ k : Fin K, α_exp k) * (∑ x : α, Q x * Real.log (Q x)) -
            ∑ k : Fin K, α_exp k * ∑ x : α, Q x * Real.log (P k x) := by
              rw [Finset.sum_sub_distrib, ← Finset.sum_mul]
        _ = (∑ x : α, Q x * Real.log (Q x)) -
            ∑ k : Fin K, α_exp k * ∑ x : α, Q x * Real.log (P k x) := by
              rw [hα_sum, one_mul]
    linarith
  have hval_star : ∑ k : Fin K, α_exp k * klDiv Q_star (P k) = -Real.log Z := by
    rw [hbary Q_star hQstar, (klDiv_nonneg_and_eq_zero_iff Q_star Q_star hQstar hQstar).2.mpr rfl,
      zero_sub]
  have hneg_logZ_nn : 0 ≤ -Real.log Z := by
    rw [← hval_star]
    exact Finset.sum_nonneg fun k _ =>
      mul_nonneg (hα_nn k) (klDiv_nonneg_and_eq_zero_iff Q_star (P k) hQstar (hP k)).1
  have hZ_le_one : Z ≤ 1 := by
    have hlog_le : Real.log Z ≤ Real.log 1 := by
      rw [Real.log_one]
      linarith
    exact (Real.log_le_log_iff hZ_pos one_pos).mp hlog_le
  have hmin : ∀ Q : α → ℝ, isPosDist Q →
      ∑ k : Fin K, α_exp k * klDiv Q_star (P k) ≤ ∑ k : Fin K, α_exp k * klDiv Q (P k) ∧
      (∑ k : Fin K, α_exp k * klDiv Q (P k) = ∑ k : Fin K, α_exp k * klDiv Q_star (P k) ↔
        Q = Q_star) := by
    intro Q hQ
    have hgibbs := klDiv_nonneg_and_eq_zero_iff Q Q_star hQ hQstar
    rw [hbary Q hQ, hval_star]
    refine ⟨by linarith [hgibbs.1], ?_⟩
    constructor
    · intro heq
      have hkl0 : klDiv Q Q_star = 0 := by linarith
      exact hgibbs.2.mp hkl0
    · intro hEq
      rw [hgibbs.2.mpr hEq, zero_sub]
  have hstrict_disagree :
      (∃ k₁ k₂ : Fin K, 0 < α_exp k₁ ∧ 0 < α_exp k₂ ∧ P k₁ ≠ P k₂) →
        Z < 1 ∧ 0 < -Real.log Z := by
    rintro ⟨k₁, k₂, hα₁, hα₂, hne⟩
    have hpos_neg_log : 0 < -Real.log Z := by
      by_contra hnot
      have h0 : -Real.log Z = 0 := le_antisymm (not_lt.mp hnot) hneg_logZ_nn
      have hsum0 : ∑ k : Fin K, α_exp k * klDiv Q_star (P k) = 0 := by
        rw [hval_star, h0]
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ =>
        mul_nonneg (hα_nn k) (klDiv_nonneg_and_eq_zero_iff Q_star (P k) hQstar (hP k)).1)).mp hsum0
      have h1 : Q_star = P k₁ := by
        have hm := hall k₁ (Finset.mem_univ k₁)
        have hkl0 : klDiv Q_star (P k₁) = 0 :=
          (mul_eq_zero.mp hm).resolve_left (ne_of_gt hα₁)
        exact (klDiv_nonneg_and_eq_zero_iff Q_star (P k₁) hQstar (hP k₁)).2.mp hkl0
      have h2 : Q_star = P k₂ := by
        have hm := hall k₂ (Finset.mem_univ k₂)
        have hkl0 : klDiv Q_star (P k₂) = 0 :=
          (mul_eq_zero.mp hm).resolve_left (ne_of_gt hα₂)
        exact (klDiv_nonneg_and_eq_zero_iff Q_star (P k₂) hQstar (hP k₂)).2.mp hkl0
      exact hne (h1.symm.trans h2)
    have hZ_lt : Z < 1 := by
      have hlog_lt : Real.log Z < Real.log 1 := by
        rw [Real.log_one]
        linarith
      exact (Real.log_lt_log_iff hZ_pos one_pos).mp hlog_lt
    exact ⟨hZ_lt, hpos_neg_log⟩
  exact ⟨hZ_pos, hZ_le_one, hneg_logZ_nn, hQstar, hbary, hval_star, hmin, hstrict_disagree⟩

private lemma thm2_c_oversharpening_law :
    (∀ {α : Type} [Fintype α] [Nonempty α] (p : α → ℝ) (γ : ℝ),
      isPosDist p → 1 < γ →
      let q := sharpenDist γ p
      0 < sharpenZ γ p ∧ isPosDist q ∧
      (∀ x y : α, p y < p x →
        q x / q y = (p x / p y) ^ γ ∧ p x / p y < q x / q y) ∧
      (∀ x_max : α, (∀ y : α, p y ≤ p x_max) → (∃ y : α, p y < p x_max) →
        p x_max < q x_max) ∧
      shannonEntropy p - shannonEntropy q =
        klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) ∧
      shannonEntropy q ≤ shannonEntropy p ∧
      (shannonEntropy q < shannonEntropy p ↔ ∃ x y : α, p x ≠ p y)) ∧
    (∀ {α : Type} [Fintype α] [Nonempty α] {K : ℕ}
      (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ),
      (∀ k : Fin K, isPosDist (P k)) →
      (∀ k : Fin K, 0 ≤ α_exp k) →
      1 < (∑ k : Fin K, α_exp k) →
      let γ := ∑ k : Fin K, α_exp k
      let β := fun k : Fin K => α_exp k / γ
      (∀ k : Fin K, 0 ≤ β k) ∧
      (∑ k : Fin K, β k = 1) ∧
      poeNorm α_exp P = sharpenDist γ (poeNorm β P)) ∧
    (isPosDist pSharp_2 ∧
     sharpenZ 2 pSharp_2 = 5 / 8 ∧
     sharpenDist 2 pSharp_2 = ![9 / 10, 1 / 10] ∧
     pSharp_2 0 < sharpenDist 2 pSharp_2 0 ∧
     pSharp_2 0 / pSharp_2 1 = 3 ∧
     sharpenDist 2 pSharp_2 0 / sharpenDist 2 pSharp_2 1 = 9 ∧
     shannonEntropy (sharpenDist 2 pSharp_2) < shannonEntropy pSharp_2) := by
  have hsingle : ∀ {α : Type} [Fintype α] [Nonempty α] (p : α → ℝ) (γ : ℝ),
      isPosDist p → 1 < γ →
      let q := sharpenDist γ p
      0 < sharpenZ γ p ∧ isPosDist q ∧
      (∀ x y : α, p y < p x →
        q x / q y = (p x / p y) ^ γ ∧ p x / p y < q x / q y) ∧
      (∀ x_max : α, (∀ y : α, p y ≤ p x_max) → (∃ y : α, p y < p x_max) →
        p x_max < q x_max) ∧
      shannonEntropy p - shannonEntropy q =
        klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) ∧
      shannonEntropy q ≤ shannonEntropy p ∧
      (shannonEntropy q < shannonEntropy p ↔ ∃ x y : α, p x ≠ p y) := by
    intro α _ _ p γ hp hγ
    dsimp only
    set Z := sharpenZ γ p
    set q := sharpenDist γ p
    have hZ_pos : 0 < Z :=
      Finset.sum_pos (fun x _ => Real.rpow_pos_of_pos (hp.1 x) γ) Finset.univ_nonempty
    have hq : isPosDist q := by
      refine ⟨fun x => div_pos (Real.rpow_pos_of_pos (hp.1 x) γ) hZ_pos, ?_⟩
      unfold q sharpenDist
      rw [← Finset.sum_div]
      exact div_self (ne_of_gt hZ_pos)
    have hodds : ∀ x y : α, p y < p x →
        q x / q y = (p x / p y) ^ γ ∧ p x / p y < q x / q y := by
      intro x y hlt
      have hratio : q x / q y = (p x / p y) ^ γ := by
        unfold q sharpenDist
        rw [div_div_div_cancel_right₀ (ne_of_gt hZ_pos),
          Real.div_rpow (le_of_lt (hp.1 x)) (le_of_lt (hp.1 y))]
      have hgt1 : 1 < p x / p y := (one_lt_div (hp.1 y)).mpr hlt
      have hamp : p x / p y < (p x / p y) ^ γ := by
        simpa [Real.rpow_one] using Real.rpow_lt_rpow_of_exponent_lt hgt1 hγ
      exact ⟨hratio, by rw [hratio]; exact hamp⟩
    have hmode : ∀ x_max : α, (∀ y : α, p y ≤ p x_max) → (∃ y : α, p y < p x_max) →
        p x_max < q x_max := by
      intro x_max hmax ⟨y₀, hy₀⟩
      have hγ1 : 0 < γ - 1 := by linarith
      have hterm_le : ∀ y : α, p x_max * (p y) ^ γ ≤ p y * (p x_max) ^ γ := by
        intro y
        have hpy : 0 < p y := hp.1 y
        have hpx : 0 < p x_max := hp.1 x_max
        have hrpow_le : (p y) ^ (γ - 1) ≤ (p x_max) ^ (γ - 1) :=
          Real.rpow_le_rpow (le_of_lt hpy) (hmax y) (le_of_lt hγ1)
        have h1 : (p y) ^ γ = p y * (p y) ^ (γ - 1) := by
          conv_lhs => rw [show γ = 1 + (γ - 1) by ring]
          rw [Real.rpow_add hpy, Real.rpow_one]
        have h2 : (p x_max) ^ γ = p x_max * (p x_max) ^ (γ - 1) := by
          conv_lhs => rw [show γ = 1 + (γ - 1) by ring]
          rw [Real.rpow_add hpx, Real.rpow_one]
        rw [h1, h2]
        have hmul := mul_le_mul_of_nonneg_left hrpow_le (le_of_lt (mul_pos hpx hpy))
        linarith
      have hterm_lt : p x_max * (p y₀) ^ γ < p y₀ * (p x_max) ^ γ := by
        have hpy : 0 < p y₀ := hp.1 y₀
        have hpx : 0 < p x_max := hp.1 x_max
        have hrpow_lt : (p y₀) ^ (γ - 1) < (p x_max) ^ (γ - 1) :=
          Real.rpow_lt_rpow (le_of_lt hpy) hy₀ hγ1
        have h1 : (p y₀) ^ γ = p y₀ * (p y₀) ^ (γ - 1) := by
          conv_lhs => rw [show γ = 1 + (γ - 1) by ring]
          rw [Real.rpow_add hpy, Real.rpow_one]
        have h2 : (p x_max) ^ γ = p x_max * (p x_max) ^ (γ - 1) := by
          conv_lhs => rw [show γ = 1 + (γ - 1) by ring]
          rw [Real.rpow_add hpx, Real.rpow_one]
        rw [h1, h2]
        have hmul := mul_lt_mul_of_pos_left hrpow_lt (mul_pos hpx hpy)
        linarith
      have hsum_lt : ∑ y : α, p x_max * (p y) ^ γ < ∑ y : α, p y * (p x_max) ^ γ :=
        Finset.sum_lt_sum (fun y _ => hterm_le y) ⟨y₀, Finset.mem_univ y₀, hterm_lt⟩
      have hlhs : ∑ y : α, p x_max * (p y) ^ γ = p x_max * Z := (Finset.mul_sum _ _ _).symm
      have hrhs : ∑ y : α, p y * (p x_max) ^ γ = (p x_max) ^ γ := by
        rw [← Finset.sum_mul, hp.2, one_mul]
      rw [hlhs, hrhs] at hsum_lt
      unfold q sharpenDist
      exact (lt_div_iff₀ hZ_pos).mpr hsum_lt
    -- Exact algebraic Shannon entropy drop identity via L_p, L_q, log Z
    set L_p := ∑ x : α, p x * Real.log (p x)
    set L_q := ∑ x : α, q x * Real.log (p x)
    have hlog_q : ∀ x : α, Real.log (q x) = γ * Real.log (p x) - Real.log Z := by
      intro x
      unfold q sharpenDist
      rw [Real.log_div (ne_of_gt (Real.rpow_pos_of_pos (hp.1 x) γ)) (ne_of_gt hZ_pos),
        Real.log_rpow (hp.1 x) γ]
    have hkl_pq : klDiv p q = (1 - γ) * L_p + Real.log Z := by
      unfold klDiv
      calc ∑ x : α, p x * Real.log (p x / q x)
          = ∑ x : α, ((1 - γ) * (p x * Real.log (p x)) + p x * Real.log Z) := by
              refine Finset.sum_congr rfl fun x _ => ?_
              rw [Real.log_div (ne_of_gt (hp.1 x)) (ne_of_gt (hq.1 x)), hlog_q x]
              ring
        _ = (1 - γ) * L_p + (∑ x : α, p x) * Real.log Z := by
              rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
        _ = (1 - γ) * L_p + Real.log Z := by rw [hp.2, one_mul]
    have hkl_qp : klDiv q p = (γ - 1) * L_q - Real.log Z := by
      unfold klDiv
      calc ∑ x : α, q x * Real.log (q x / p x)
          = ∑ x : α, ((γ - 1) * (q x * Real.log (p x)) - q x * Real.log Z) := by
              refine Finset.sum_congr rfl fun x _ => ?_
              rw [Real.log_div (ne_of_gt (hq.1 x)) (ne_of_gt (hp.1 x)), hlog_q x]
              ring
        _ = (γ - 1) * L_q - (∑ x : α, q x) * Real.log Z := by
              rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
        _ = (γ - 1) * L_q - Real.log Z := by rw [hq.2, one_mul]
    have hH_q : shannonEntropy q = -γ * L_q + Real.log Z := by
      unfold shannonEntropy
      have hsum : ∑ x : α, q x * Real.log (q x) = γ * L_q - Real.log Z := by
        calc ∑ x : α, q x * Real.log (q x)
            = ∑ x : α, (γ * (q x * Real.log (p x)) - q x * Real.log Z) := by
                refine Finset.sum_congr rfl fun x _ => ?_
                rw [hlog_q x]
                ring
          _ = γ * L_q - (∑ x : α, q x) * Real.log Z := by
                rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
          _ = γ * L_q - Real.log Z := by rw [hq.2, one_mul]
      rw [hsum]
      ring
    have hH_p : shannonEntropy p = -L_p := rfl
    have hγ1_pos : 0 < γ - 1 := by linarith
    have hγ1_ne : γ - 1 ≠ 0 := ne_of_gt hγ1_pos
    have hH_id : shannonEntropy p - shannonEntropy q =
        klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) := by
      rw [hH_p, hH_q, hkl_pq, hkl_qp]
      field_simp [hγ1_ne]
      ring
    have hgibbs_pq := klDiv_nonneg_and_eq_zero_iff p q hp hq
    have hgibbs_qp := klDiv_nonneg_and_eq_zero_iff q p hq hp
    have hH_le : shannonEntropy q ≤ shannonEntropy p := by
      have hdrop_nn : 0 ≤ klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) :=
        add_nonneg hgibbs_qp.1 (div_nonneg (add_nonneg hgibbs_pq.1 hgibbs_qp.1) (le_of_lt hγ1_pos))
      linarith [hH_id]
    have hH_strict : shannonEntropy q < shannonEntropy p ↔ ∃ x y : α, p x ≠ p y := by
      constructor
      · intro hlt
        by_contra hunif
        push Not at hunif
        obtain ⟨x₀⟩ := ‹Nonempty α›
        have hconst : ∀ x : α, q x = p x := by
          intro x
          have hpx : p x = p x₀ := hunif x x₀
          have hZ_eq : Z = (Fintype.card α : ℝ) * (p x₀) ^ γ := by
            unfold Z sharpenZ
            calc ∑ y : α, (p y) ^ γ = ∑ _y : α, (p x₀) ^ γ :=
                  Finset.sum_congr rfl fun y _ => by rw [hunif y x₀]
              _ = (Fintype.card α : ℝ) * (p x₀) ^ γ := by simp
          have hsum_eq : (Fintype.card α : ℝ) * p x₀ = 1 := by
            have := hp.2
            calc (Fintype.card α : ℝ) * p x₀ = ∑ _y : α, p x₀ := by simp
              _ = ∑ y : α, p y := Finset.sum_congr rfl fun y _ => (hunif y x₀).symm
              _ = 1 := this
          have hcard_ne : (Fintype.card α : ℝ) ≠ 0 := by
            intro hc
            rw [hc, zero_mul] at hsum_eq
            norm_num at hsum_eq
          have hpx0_eq : p x₀ = 1 / (Fintype.card α : ℝ) := by
            field_simp [hcard_ne]
            linarith
          change (p x) ^ γ / Z = p x
          rw [hpx, hZ_eq, hpx0_eq]
          have hrpow_ne : ((1 / (Fintype.card α : ℝ)) ^ γ) ≠ 0 := by
            rw [← hpx0_eq]
            exact ne_of_gt (Real.rpow_pos_of_pos (hp.1 x₀) γ)
          field_simp [hcard_ne, hrpow_ne]
        have hqp : q = p := funext hconst
        rw [hqp] at hlt
        exact lt_irrefl _ hlt
      · rintro ⟨x, y, hne⟩
        have hq_ne_p : q ≠ p := by
          intro heq
          rcases lt_or_gt_of_ne hne with hlt | hlt
          · have hamp := (hodds y x hlt).2
            rw [heq] at hamp
            exact lt_irrefl _ hamp
          · have hamp := (hodds x y hlt).2
            rw [heq] at hamp
            exact lt_irrefl _ hamp
        have hkl_qp_pos : 0 < klDiv q p :=
          lt_of_le_of_ne hgibbs_qp.1 (Ne.symm (mt hgibbs_qp.2.mp hq_ne_p))
        have hdrop_pos : 0 < klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) :=
          add_pos_of_pos_of_nonneg hkl_qp_pos
            (div_nonneg (add_nonneg hgibbs_pq.1 hgibbs_qp.1) (le_of_lt hγ1_pos))
        linarith [hH_id]
    exact ⟨hZ_pos, hq, hodds, hmode, hH_id, hH_le, hH_strict⟩
  have hmulti : ∀ {α : Type} [Fintype α] [Nonempty α] {K : ℕ}
      (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ),
      (∀ k : Fin K, isPosDist (P k)) →
      (∀ k : Fin K, 0 ≤ α_exp k) →
      1 < (∑ k : Fin K, α_exp k) →
      let γ := ∑ k : Fin K, α_exp k
      let β := fun k : Fin K => α_exp k / γ
      (∀ k : Fin K, 0 ≤ β k) ∧
      (∑ k : Fin K, β k = 1) ∧
      poeNorm α_exp P = sharpenDist γ (poeNorm β P) := by
    intro α _ _ K α_exp P hP hα_nn hγ_gt
    dsimp only
    set γ := ∑ k : Fin K, α_exp k
    set β := fun k : Fin K => α_exp k / γ
    have hγ_pos : 0 < γ := lt_trans zero_lt_one hγ_gt
    have hγ_ne : γ ≠ 0 := ne_of_gt hγ_pos
    have hβ_nn : ∀ k : Fin K, 0 ≤ β k := fun k => div_nonneg (hα_nn k) (le_of_lt hγ_pos)
    have hβ_sum : ∑ k : Fin K, β k = 1 := by
      unfold β
      rw [← Finset.sum_div]
      exact div_self hγ_ne
    have hZβ_pos : 0 < poeZ β P := (poeNorm_isPosDist β P hP).1
    have hscale_unnorm : ∀ x : α,
        poeUnnorm α_exp P x = (poeZ β P) ^ γ * (poeNorm β P x) ^ γ := by
      intro x
      have hunnorm_eq : poeUnnorm α_exp P x = (poeUnnorm β P x) ^ γ := by
        unfold poeUnnorm
        rw [finset_prod_rpow_helper Finset.univ (fun k => (P k x) ^ (β k)) γ
          (fun k _ => le_of_lt (Real.rpow_pos_of_pos ((hP k).1 x) (β k)))]
        refine Finset.prod_congr rfl fun k _ => ?_
        rw [← Real.rpow_mul (le_of_lt ((hP k).1 x))]
        have hmul : β k * γ = α_exp k := div_mul_cancel₀ (α_exp k) hγ_ne
        rw [hmul]
      have hprod_id : poeUnnorm β P x = poeZ β P * poeNorm β P x := by
        unfold poeNorm
        exact (mul_div_cancel₀ _ (ne_of_gt hZβ_pos)).symm
      rw [hunnorm_eq, hprod_id,
        Real.mul_rpow (le_of_lt hZβ_pos) (le_of_lt ((poeNorm_isPosDist β P hP).2.1 x))]
    have hZ_scale : poeZ α_exp P = (poeZ β P) ^ γ * sharpenZ γ (poeNorm β P) := by
      unfold poeZ sharpenZ
      calc ∑ x : α, poeUnnorm α_exp P x
          = ∑ x : α, (poeZ β P) ^ γ * (poeNorm β P x) ^ γ :=
              Finset.sum_congr rfl fun x _ => hscale_unnorm x
        _ = (poeZ β P) ^ γ * ∑ x : α, (poeNorm β P x) ^ γ := (Finset.mul_sum _ _ _).symm
    have hnorm_eq : poeNorm α_exp P = sharpenDist γ (poeNorm β P) := by
      funext x
      change poeUnnorm α_exp P x / poeZ α_exp P =
        (poeNorm β P x) ^ γ / sharpenZ γ (poeNorm β P)
      rw [hscale_unnorm x, hZ_scale,
        mul_div_mul_left _ _ (ne_of_gt (Real.rpow_pos_of_pos hZβ_pos γ))]
    exact ⟨hβ_nn, hβ_sum, hnorm_eq⟩
  have hwit :
      isPosDist pSharp_2 ∧
      sharpenZ 2 pSharp_2 = 5 / 8 ∧
      sharpenDist 2 pSharp_2 = ![9 / 10, 1 / 10] ∧
      pSharp_2 0 < sharpenDist 2 pSharp_2 0 ∧
      pSharp_2 0 / pSharp_2 1 = 3 ∧
      sharpenDist 2 pSharp_2 0 / sharpenDist 2 pSharp_2 1 = 9 ∧
      shannonEntropy (sharpenDist 2 pSharp_2) < shannonEntropy pSharp_2 := by
    have hp : isPosDist pSharp_2 := by
      refine ⟨fun x => by fin_cases x <;> norm_num [pSharp_2], ?_⟩
      simp [pSharp_2, Fin.sum_univ_two]
      norm_num
    have hZ : sharpenZ 2 pSharp_2 = 5 / 8 := by
      unfold sharpenZ
      rw [Fin.sum_univ_two]
      simp only [pSharp_2, Matrix.cons_val_zero, Matrix.cons_val_one]
      norm_num
    have hq : sharpenDist 2 pSharp_2 = ![9 / 10, 1 / 10] := by
      ext x
      change (pSharp_2 x) ^ (2 : ℝ) / sharpenZ 2 pSharp_2 = ![9 / 10, 1 / 10] x
      rw [hZ]
      fin_cases x <;> simp [pSharp_2] <;> norm_num
    have hmode : pSharp_2 0 < sharpenDist 2 pSharp_2 0 := by
      rw [hq]; norm_num [pSharp_2]
    have hodds0 : pSharp_2 0 / pSharp_2 1 = 3 := by norm_num [pSharp_2]
    have hodds1 : sharpenDist 2 pSharp_2 0 / sharpenDist 2 pSharp_2 1 = 9 := by
      rw [hq]; norm_num
    have hH : shannonEntropy (sharpenDist 2 pSharp_2) < shannonEntropy pSharp_2 := by
      have hstrict := (hsingle pSharp_2 2 hp (by norm_num)).2.2.2.2.2.2
      exact hstrict.mpr ⟨0, 1, by norm_num [pSharp_2]⟩
    exact ⟨hp, hZ, hq, hmode, hodds0, hodds1, hH⟩
  exact ⟨hsingle, hmulti, hwit⟩

/-- **THEOREM 2 (`root := .mathematics`):**
Boltzmann Product-of-Experts Support Intersection, Exact Variational KL-Barycenter, &
Unnormalized Over-Sharpening Entropy Law:
1. **(2a) Support Union vs. Support Intersection Law & 2-Expert Witness:**
   For nonnegative experts `0 ≤ P k x` and strictly positive weights/exponents `w k > 0`,
   `α_exp k > 0`, additive mixing obeys support union (`0 < addMix w P x ↔ ∃ k, 0 < P k x`),
   while geometric PoE obeys support intersection (`0 < poeUnnorm α_exp P x ↔ ∀ k, 0 < P k x`)
   and single-expert veto (`∃ k, P k x = 0 → poeUnnorm α_exp P x = 0`). Concrete witness
   `pWitness_2 = ![ ![1, 0], ![1 / 4, 3 / 4] ]` leaks `3 / 8 > 0` under `addMix` on forbidden
   token `1` yet assigns exact `0` under `poeUnnorm` and `poeNorm`.
2. **(2b) Gibbs' Inequality, Normalized Boltzmann PoE KL-Barycenter, & Partition Contraction:**
   For strictly positive finite probability distributions `isPosDist q`, `isPosDist p`, proves
   Gibbs' inequality (`0 ≤ klDiv q p`, `= 0 ↔ q = p`). Over nonempty finite alphabets, for strictly
   positive expert distributions `∀ k, isPosDist (P k)` and simplex exponents
   `∀ k, 0 ≤ α_exp k` with `∑ k, α_exp k = 1`, proves `0 < Z ≤ 1`, `0 ≤ -Real.log Z`,
   `isPosDist Q*`, exact variational identity
   `∑ k, α_exp k * klDiv Q (P k) = klDiv Q Q* - Real.log Z` for every `isPosDist Q`, exact unique
   global minimality of `Q*` over all `isPosDist Q`, and strict contraction `Z < 1`
   (`0 < -Real.log Z`) whenever two active experts (`0 < α_exp k₁, 0 < α_exp k₂`) disagree.
3. **(2c) Unnormalized Over-Sharpening Law, Multi-Expert Reduction, & Strict Entropy Collapse:**
   For strictly positive distribution `isPosDist p` on a nonempty finite alphabet and `1 < γ`
   (`q := sharpenDist γ p`), proves strict odds-ratio amplification
   (`q x / q y = (p x / p y)^γ > p x / p y` when `p y < p x`), strict mode concentration
   (`p x_max < q x_max` when `∀ y, p y ≤ p x_max` and `∃ y, p y < p x_max`), exact Shannon entropy
   drop identity
   `shannonEntropy p - shannonEntropy q = klDiv q p + (klDiv p q + klDiv q p) / (γ - 1)`,
   exact strict entropy collapse characterization (`H(q) < H(p) ↔ ∃ x y, p x ≠ p y`), exact
   multi-expert reduction `poeNorm α_exp P = sharpenDist γ (poeNorm (α_exp / γ) P)` for strictly
   positive expert distributions `∀ k, isPosDist (P k)` and nonnegative exponents `∀ k, 0 ≤ α_exp k`
   with `γ := ∑ k, α_exp k > 1`, and concrete 2-token witness `![3 / 4, 1 / 4] ↦ ![9 / 10, 1 / 10]`
   at `γ = 2`. -/
theorem boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening :
    -- (2a) Support Union vs. Support Intersection Law & Concrete Witness
    ((∀ {α : Type} {K : ℕ} (w : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
        (∀ k : Fin K, 0 < w k) → (∀ k : Fin K, 0 ≤ P k x) →
        (0 < addMix w P x ↔ ∃ k : Fin K, 0 < P k x)) ∧
     (∀ {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
        (∀ k : Fin K, 0 < α_exp k) → (∀ k : Fin K, 0 ≤ P k x) →
        (0 < poeUnnorm α_exp P x ↔ ∀ k : Fin K, 0 < P k x)) ∧
     (∀ {α : Type} {K : ℕ} (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ) (x : α),
        (∀ k : Fin K, 0 < α_exp k) → (∀ k : Fin K, 0 ≤ P k x) →
        (∃ k : Fin K, P k x = 0) → poeUnnorm α_exp P x = 0) ∧
     ((∀ k : Fin 2, (∀ x : Fin 2, 0 ≤ pWitness_2 k x) ∧ (∑ x : Fin 2, pWitness_2 k x = 1)) ∧
      pWitness_2 0 1 = 0 ∧
      0 < pWitness_2 1 1 ∧
      addMix wWitness_2 pWitness_2 1 = 3 / 8 ∧
      0 < addMix wWitness_2 pWitness_2 1 ∧
      poeUnnorm wWitness_2 pWitness_2 1 = 0 ∧
      poeUnnorm wWitness_2 pWitness_2 0 = 1 / 2 ∧
      poeNorm wWitness_2 pWitness_2 0 = 1 ∧
      poeNorm wWitness_2 pWitness_2 1 = 0)) ∧
    -- (2b) Gibbs' Inequality, Normalized Boltzmann PoE KL-Barycenter, & Partition Contraction
    ((∀ {α : Type} [Fintype α] (q p : α → ℝ),
        isPosDist q → isPosDist p →
        0 ≤ klDiv q p ∧ (klDiv q p = 0 ↔ q = p)) ∧
     (∀ {α : Type} [Fintype α] [Nonempty α] {K : ℕ}
        (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ),
        (∀ k : Fin K, isPosDist (P k)) →
        (∀ k : Fin K, 0 ≤ α_exp k) →
        (∑ k : Fin K, α_exp k = 1) →
        let Z := poeZ α_exp P
        let Q_star := poeNorm α_exp P
        0 < Z ∧ Z ≤ 1 ∧ 0 ≤ -Real.log Z ∧ isPosDist Q_star ∧
        (∀ Q : α → ℝ, isPosDist Q →
          ∑ k : Fin K, α_exp k * klDiv Q (P k) = klDiv Q Q_star - Real.log Z) ∧
        (∑ k : Fin K, α_exp k * klDiv Q_star (P k) = -Real.log Z) ∧
        (∀ Q : α → ℝ, isPosDist Q →
          ∑ k : Fin K, α_exp k * klDiv Q_star (P k) ≤ ∑ k : Fin K, α_exp k * klDiv Q (P k) ∧
          (∑ k : Fin K, α_exp k * klDiv Q (P k) = ∑ k : Fin K, α_exp k * klDiv Q_star (P k) ↔
            Q = Q_star)) ∧
        ((∃ k₁ k₂ : Fin K, 0 < α_exp k₁ ∧ 0 < α_exp k₂ ∧ P k₁ ≠ P k₂) →
          Z < 1 ∧ 0 < -Real.log Z))) ∧
    -- (2c) Unnormalized Over-Sharpening Law, Multi-Expert Reduction, & Strict Entropy Collapse
    ((∀ {α : Type} [Fintype α] [Nonempty α] (p : α → ℝ) (γ : ℝ),
        isPosDist p → 1 < γ →
        let q := sharpenDist γ p
        0 < sharpenZ γ p ∧ isPosDist q ∧
        (∀ x y : α, p y < p x →
          q x / q y = (p x / p y) ^ γ ∧ p x / p y < q x / q y) ∧
        (∀ x_max : α, (∀ y : α, p y ≤ p x_max) → (∃ y : α, p y < p x_max) →
          p x_max < q x_max) ∧
        shannonEntropy p - shannonEntropy q =
          klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) ∧
        shannonEntropy q ≤ shannonEntropy p ∧
        (shannonEntropy q < shannonEntropy p ↔ ∃ x y : α, p x ≠ p y)) ∧
     (∀ {α : Type} [Fintype α] [Nonempty α] {K : ℕ}
        (α_exp : Fin K → ℝ) (P : Fin K → α → ℝ),
        (∀ k : Fin K, isPosDist (P k)) →
        (∀ k : Fin K, 0 ≤ α_exp k) →
        1 < (∑ k : Fin K, α_exp k) →
        let γ := ∑ k : Fin K, α_exp k
        let β := fun k : Fin K => α_exp k / γ
        (∀ k : Fin K, 0 ≤ β k) ∧
        (∑ k : Fin K, β k = 1) ∧
        poeNorm α_exp P = sharpenDist γ (poeNorm β P)) ∧
     (isPosDist pSharp_2 ∧
      sharpenZ 2 pSharp_2 = 5 / 8 ∧
      sharpenDist 2 pSharp_2 = ![9 / 10, 1 / 10] ∧
      pSharp_2 0 < sharpenDist 2 pSharp_2 0 ∧
      pSharp_2 0 / pSharp_2 1 = 3 ∧
      sharpenDist 2 pSharp_2 0 / sharpenDist 2 pSharp_2 1 = 9 ∧
      shannonEntropy (sharpenDist 2 pSharp_2) < shannonEntropy pSharp_2)) :=
  ⟨thm2_a_support_union_vs_intersection, thm2_b_boltzmann_poe_kl_barycenter,
    thm2_c_oversharpening_law⟩

end Part2

/-! ## Part 3: Wall #4C — Convex EM Monotonicity, Spherical Kernel Attention, & Additive Action Geodesic -/

section Part3

private lemma log_concave_two (a b θ : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ 1) :
    θ * Real.log a + (1 - θ) * Real.log b ≤ Real.log (θ * a + (1 - θ) * b) := by
  have h1θ : 0 ≤ 1 - θ := by linarith
  have hc : 0 < θ * a + (1 - θ) * b := by
    by_cases hθz : θ = 0
    · rw [hθz, zero_mul, sub_zero, one_mul, zero_add]; exact hb
    · have hθp : 0 < θ := lt_of_le_of_ne hθ0 (Ne.symm hθz)
      exact add_pos_of_pos_of_nonneg (mul_pos hθp ha) (mul_nonneg h1θ (le_of_lt hb))
  set c := θ * a + (1 - θ) * b
  have h1 := Real.log_le_sub_one_of_pos (div_pos ha hc)
  have h2 := Real.log_le_sub_one_of_pos (div_pos hb hc)
  rw [Real.log_div (ne_of_gt ha) (ne_of_gt hc)] at h1
  rw [Real.log_div (ne_of_gt hb) (ne_of_gt hc)] at h2
  have hm1 := mul_le_mul_of_nonneg_left h1 hθ0
  have hm2 := mul_le_mul_of_nonneg_left h2 h1θ
  have hsum : θ * (a / c - 1) + (1 - θ) * (b / c - 1) = 0 := by
    have hc_ne : c ≠ 0 := ne_of_gt hc
    field_simp [hc_ne]
    dsimp only [c]
    ring
  linarith

private lemma thm3_a_convex_em_monotonicity :
    (∀ {N K : ℕ} (L : Fin N → Fin K → ℝ) (w₁ w₂ : Fin K → ℝ) (θ : ℝ),
      (∀ n : Fin N, ∀ k : Fin K, 0 < L n k) →
      isPosDist w₁ → isPosDist w₂ →
      0 ≤ θ → θ ≤ 1 →
      let w_θ := fun k : Fin K => θ * w₁ k + (1 - θ) * w₂ k
      isPosDist w_θ ∧
      θ * emTotalLogLik L w₁ + (1 - θ) * emTotalLogLik L w₂ ≤ emTotalLogLik L w_θ) ∧
    (∀ {N K : ℕ}, 0 < N → ∀ (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ),
      (∀ n : Fin N, ∀ k : Fin K, 0 < L n k) →
      isPosDist w →
      let w' := emStep L w
      isPosDist w' ∧
      emTotalLogLik L w + (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w' ∧
      klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w ∧
      emTotalLogLik L w ≤ emTotalLogLik L w' ∧
      (w' ≠ w → emTotalLogLik L w < emTotalLogLik L w')) := by
  have hconc : ∀ {N K : ℕ} (L : Fin N → Fin K → ℝ) (w₁ w₂ : Fin K → ℝ) (θ : ℝ),
      (∀ n : Fin N, ∀ k : Fin K, 0 < L n k) →
      isPosDist w₁ → isPosDist w₂ →
      0 ≤ θ → θ ≤ 1 →
      let w_θ := fun k : Fin K => θ * w₁ k + (1 - θ) * w₂ k
      isPosDist w_θ ∧
      θ * emTotalLogLik L w₁ + (1 - θ) * emTotalLogLik L w₂ ≤ emTotalLogLik L w_θ := by
    intro N K L w₁ w₂ θ hL hw₁ hw₂ hθ0 hθ1
    dsimp only
    set w_θ := fun k : Fin K => θ * w₁ k + (1 - θ) * w₂ k
    have hK_ne : (Finset.univ : Finset (Fin K)).Nonempty := isPosDist_nonempty_fin w₁ hw₁
    have hw_θ : isPosDist w_θ := by
      refine ⟨fun k => ?_, ?_⟩
      · by_cases hθz : θ = 0
        · simp only [w_θ, hθz, zero_mul, sub_zero, one_mul, zero_add]; exact hw₂.1 k
        · have hθp : 0 < θ := lt_of_le_of_ne hθ0 (Ne.symm hθz)
          exact add_pos_of_pos_of_nonneg (mul_pos hθp (hw₁.1 k))
            (mul_nonneg (by linarith) (le_of_lt (hw₂.1 k)))
      · unfold w_θ
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hw₁.2, hw₂.2]
        ring
    have hll : θ * emTotalLogLik L w₁ + (1 - θ) * emTotalLogLik L w₂ ≤ emTotalLogLik L w_θ := by
      unfold emTotalLogLik
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun n _ => ?_
      have hM1 : 0 < emMixLik L w₁ n :=
        Finset.sum_pos (fun k _ => mul_pos (hw₁.1 k) (hL n k)) hK_ne
      have hM2 : 0 < emMixLik L w₂ n :=
        Finset.sum_pos (fun k _ => mul_pos (hw₂.1 k) (hL n k)) hK_ne
      have hMlin : emMixLik L w_θ n = θ * emMixLik L w₁ n + (1 - θ) * emMixLik L w₂ n := by
        unfold emMixLik w_θ
        calc ∑ k : Fin K, (θ * w₁ k + (1 - θ) * w₂ k) * L n k
            = ∑ k : Fin K, (θ * (w₁ k * L n k) + (1 - θ) * (w₂ k * L n k)) := by
                refine Finset.sum_congr rfl fun k _ => ?_; ring
          _ = θ * (∑ k : Fin K, w₁ k * L n k) + (1 - θ) * (∑ k : Fin K, w₂ k * L n k) := by
                rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
      rw [hMlin]
      exact log_concave_two (emMixLik L w₁ n) (emMixLik L w₂ n) θ hM1 hM2 hθ0 hθ1
    exact ⟨hw_θ, hll⟩
  have hstep : ∀ {N K : ℕ}, 0 < N → ∀ (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ),
      (∀ n : Fin N, ∀ k : Fin K, 0 < L n k) →
      isPosDist w →
      let w' := emStep L w
      isPosDist w' ∧
      emTotalLogLik L w + (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w' ∧
      klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w ∧
      emTotalLogLik L w ≤ emTotalLogLik L w' ∧
      (w' ≠ w → emTotalLogLik L w < emTotalLogLik L w') := by
    intro N K hN L w hL hw
    dsimp only
    set w' := emStep L w
    have hK_ne : (Finset.univ : Finset (Fin K)).Nonempty := isPosDist_nonempty_fin w hw
    have hN_ne : (Finset.univ : Finset (Fin N)).Nonempty :=
      ⟨⟨0, hN⟩, Finset.mem_univ _⟩
    have hN_pos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
    have hM_pos : ∀ n : Fin N, 0 < emMixLik L w n := fun n =>
      Finset.sum_pos (fun k _ => mul_pos (hw.1 k) (hL n k)) hK_ne
    have hresp_pos : ∀ n : Fin N, ∀ k : Fin K, 0 < emResp L w n k := fun n k =>
      div_pos (mul_pos (hw.1 k) (hL n k)) (hM_pos n)
    have hresp_sum : ∀ n : Fin N, ∑ k : Fin K, emResp L w n k = 1 := by
      intro n
      unfold emResp
      rw [← Finset.sum_div]
      exact div_self (ne_of_gt (hM_pos n))
    have hw' : isPosDist w' := by
      refine ⟨fun k => div_pos (Finset.sum_pos (fun n _ => hresp_pos n k) hN_ne) hN_pos, ?_⟩
      unfold w' emStep
      rw [← Finset.sum_div, Finset.sum_comm]
      have hsumN : ∑ n : Fin N, ∑ k : Fin K, emResp L w n k = (N : ℝ) := by
        calc ∑ n : Fin N, ∑ k : Fin K, emResp L w n k
            = ∑ _n : Fin N, (1 : ℝ) := Finset.sum_congr rfl fun n _ => hresp_sum n
          _ = (N : ℝ) := by simp
      rw [hsumN, div_self (ne_of_gt hN_pos)]
    have hM'_pos : ∀ n : Fin N, 0 < emMixLik L w' n := fun n =>
      Finset.sum_pos (fun k _ => mul_pos (hw'.1 k) (hL n k)) hK_ne
    have hper_sample : ∀ n : Fin N,
        ∑ k : Fin K, emResp L w n k * Real.log (w' k / w k) ≤
          Real.log (emMixLik L w' n) - Real.log (emMixLik L w n) := by
      intro n
      have hMn := hM_pos n
      have hM'n := hM'_pos n
      have hterm : ∀ k : Fin K,
          emResp L w n k * (Real.log (w' k / w k) - Real.log (emMixLik L w' n / emMixLik L w n)) ≤
            (w' k * L n k) / emMixLik L w' n - emResp L w n k := by
        intro k
        have hwk := hw.1 k
        have hw'k := hw'.1 k
        set t := (w' k * emMixLik L w n) / (w k * emMixLik L w' n)
        have ht_pos : 0 < t := div_pos (mul_pos hw'k hMn) (mul_pos hwk hM'n)
        have hlog_t : Real.log t =
            Real.log (w' k / w k) - Real.log (emMixLik L w' n / emMixLik L w n) := by
          have ht_eq : t = (w' k / w k) / (emMixLik L w' n / emMixLik L w n) := by
            dsimp only [t]
            field_simp [ne_of_gt hwk, ne_of_gt hMn, ne_of_gt hM'n]
          rw [ht_eq, Real.log_div (ne_of_gt (div_pos hw'k hwk)) (ne_of_gt (div_pos hM'n hMn))]
        have hlog_le := Real.log_le_sub_one_of_pos ht_pos
        rw [hlog_t] at hlog_le
        have hmul := mul_le_mul_of_nonneg_left hlog_le (le_of_lt (hresp_pos n k))
        have hrhs_eq : emResp L w n k * (t - 1) =
            (w' k * L n k) / emMixLik L w' n - emResp L w n k := by
          unfold emResp
          dsimp only [t]
          field_simp [ne_of_gt hwk, ne_of_gt hMn, ne_of_gt hM'n]
        rw [hrhs_eq] at hmul
        exact hmul
      have hsum_le := Finset.sum_le_sum (fun k (_ : k ∈ Finset.univ) => hterm k)
      have hlhs : ∑ k : Fin K, emResp L w n k *
            (Real.log (w' k / w k) - Real.log (emMixLik L w' n / emMixLik L w n)) =
          (∑ k : Fin K, emResp L w n k * Real.log (w' k / w k)) -
            Real.log (emMixLik L w' n / emMixLik L w n) := by
        calc ∑ k : Fin K, emResp L w n k *
              (Real.log (w' k / w k) - Real.log (emMixLik L w' n / emMixLik L w n))
            = ∑ k : Fin K, (emResp L w n k * Real.log (w' k / w k) -
                emResp L w n k * Real.log (emMixLik L w' n / emMixLik L w n)) := by
                refine Finset.sum_congr rfl fun k _ => mul_sub _ _ _
          _ = (∑ k : Fin K, emResp L w n k * Real.log (w' k / w k)) -
              (∑ k : Fin K, emResp L w n k) * Real.log (emMixLik L w' n / emMixLik L w n) := by
                rw [Finset.sum_sub_distrib, ← Finset.sum_mul]
          _ = (∑ k : Fin K, emResp L w n k * Real.log (w' k / w k)) -
              Real.log (emMixLik L w' n / emMixLik L w n) := by
                rw [hresp_sum n, one_mul]
      have hrhs : ∑ k : Fin K, ((w' k * L n k) / emMixLik L w' n - emResp L w n k) = 0 := by
        rw [Finset.sum_sub_distrib, ← Finset.sum_div, hresp_sum n]
        change emMixLik L w' n / emMixLik L w' n - 1 = 0
        rw [div_self (ne_of_gt hM'n), sub_self]
      rw [hlhs, hrhs, Real.log_div (ne_of_gt hM'n) (ne_of_gt hMn)] at hsum_le
      linarith
    have htotal_kl : (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w' - emTotalLogLik L w := by
      have hsum_samples := Finset.sum_le_sum (fun n (_ : n ∈ Finset.univ) => hper_sample n)
      have hlhs : ∑ n : Fin N, ∑ k : Fin K, emResp L w n k * Real.log (w' k / w k) =
          (N : ℝ) * klDiv w' w := by
        rw [Finset.sum_comm]
        unfold klDiv
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun k _ => ?_
        rw [← Finset.sum_mul]
        have hsum_r : ∑ n : Fin N, emResp L w n k = (N : ℝ) * w' k := by
          unfold w' emStep
          exact (mul_div_cancel₀ _ (ne_of_gt hN_pos)).symm
        rw [hsum_r, mul_assoc]
      have hrhs : ∑ n : Fin N, (Real.log (emMixLik L w' n) - Real.log (emMixLik L w n)) =
          emTotalLogLik L w' - emTotalLogLik L w := Finset.sum_sub_distrib _ _
      rw [hlhs, hrhs] at hsum_samples
      exact hsum_samples
    have htotal_bound : emTotalLogLik L w + (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w' := by
      linarith
    have hmean_bound : klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w := by
      unfold emMeanLogLik
      rw [← sub_div, le_div_iff₀ hN_pos]
      linarith
    have hgibbs := klDiv_nonneg_and_eq_zero_iff w' w hw' hw
    have hmono : emTotalLogLik L w ≤ emTotalLogLik L w' := by
      have hnn : 0 ≤ (N : ℝ) * klDiv w' w := mul_nonneg (le_of_lt hN_pos) hgibbs.1
      linarith
    have hstrict : w' ≠ w → emTotalLogLik L w < emTotalLogLik L w' := by
      intro hne
      have hkl_pos : 0 < klDiv w' w :=
        lt_of_le_of_ne hgibbs.1 (Ne.symm (mt hgibbs.2.mp hne))
      have hpos : 0 < (N : ℝ) * klDiv w' w := mul_pos hN_pos hkl_pos
      linarith
    exact ⟨hw', htotal_bound, hmean_bound, hmono, hstrict⟩
  exact ⟨hconc, hstep⟩

private lemma thm3_b_spherical_kernel_attention :
    (∀ {M V : ℕ} (ℓ : Fin M → ℝ) (val : Fin M → Fin V) (c : ℝ),
      softmaxWeights (fun j => ℓ j + c) = softmaxWeights ℓ ∧
      pushforwardDist val (softmaxWeights (fun j => ℓ j + c)) =
        pushforwardDist val (softmaxWeights ℓ)) ∧
    (∀ {M D V : ℕ}, 0 < M →
      ∀ (K_mem : Fin M → Fin D → ℝ) (val : Fin M → Fin V) (q : Fin D → ℝ) (τ : ℝ),
        isPosDist (sphAttnWeights K_mem q τ) ∧
        (∀ v : Fin V, 0 ≤ sphAttnDist K_mem val q τ v) ∧
        (∑ v : Fin V, sphAttnDist K_mem val q τ v = 1)) ∧
    (∀ {M D : ℕ}, 0 < M →
      ∀ (K_mem : Fin M → Fin D → ℝ) (q : Fin D → ℝ) (τ : ℝ),
        (∀ j : Fin M, vecNormSq (K_mem j) = 1) →
        vecNormSq q = 1 →
        (∀ j : Fin M,
          vecNormSq (K_mem j - q) = 2 * (1 - dotProduct (K_mem j) q) ∧
          dotProduct (K_mem j) q ≤ 1 ∧
          (dotProduct (K_mem j) q = 1 ↔ K_mem j = q)) ∧
        (0 < τ → ∀ j_star : Fin M, K_mem j_star = q →
          ∀ j : Fin M,
            sphAttnWeights K_mem q τ j ≤ sphAttnWeights K_mem q τ j_star ∧
            (K_mem j ≠ q → sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star))) := by
  have hshift : ∀ {M V : ℕ} (ℓ : Fin M → ℝ) (val : Fin M → Fin V) (c : ℝ),
      softmaxWeights (fun j => ℓ j + c) = softmaxWeights ℓ ∧
      pushforwardDist val (softmaxWeights (fun j => ℓ j + c)) =
        pushforwardDist val (softmaxWeights ℓ) := by
    intro M V ℓ val c
    have hsm : softmaxWeights (fun j => ℓ j + c) = softmaxWeights ℓ := by
      funext j
      unfold softmaxWeights
      have hnum : Real.exp (ℓ j + c) = Real.exp (ℓ j) * Real.exp c := Real.exp_add (ℓ j) c
      have hden : ∑ m : Fin M, Real.exp (ℓ m + c) = (∑ m : Fin M, Real.exp (ℓ m)) * Real.exp c := by
        rw [Finset.sum_mul]
        exact Finset.sum_congr rfl fun m _ => Real.exp_add (ℓ m) c
      rw [hnum, hden, mul_div_mul_right _ _ (Real.exp_ne_zero c)]
    exact ⟨hsm, by rw [hsm]⟩
  have hsimp : ∀ {M D V : ℕ}, 0 < M →
      ∀ (K_mem : Fin M → Fin D → ℝ) (val : Fin M → Fin V) (q : Fin D → ℝ) (τ : ℝ),
        isPosDist (sphAttnWeights K_mem q τ) ∧
        (∀ v : Fin V, 0 ≤ sphAttnDist K_mem val q τ v) ∧
        (∑ v : Fin V, sphAttnDist K_mem val q τ v = 1) := by
    intro M D V hM K_mem val q τ
    have hM_ne : (Finset.univ : Finset (Fin M)).Nonempty := ⟨⟨0, hM⟩, Finset.mem_univ _⟩
    have hZ_pos : 0 < ∑ m : Fin M, Real.exp (sphAttnLogit K_mem q τ m) :=
      Finset.sum_pos (fun m _ => Real.exp_pos _) hM_ne
    have hw_dist : isPosDist (sphAttnWeights K_mem q τ) := by
      refine ⟨fun j => div_pos (Real.exp_pos _) hZ_pos, ?_⟩
      unfold sphAttnWeights softmaxWeights
      rw [← Finset.sum_div]
      exact div_self (ne_of_gt hZ_pos)
    have hpush_nn : ∀ v : Fin V, 0 ≤ sphAttnDist K_mem val q τ v := by
      intro v
      unfold sphAttnDist pushforwardDist
      refine Finset.sum_nonneg fun j _ => ?_
      split_ifs
      · exact le_of_lt (hw_dist.1 j)
      · exact le_refl 0
    have hpush_sum : ∑ v : Fin V, sphAttnDist K_mem val q τ v = 1 := by
      unfold sphAttnDist pushforwardDist
      rw [Finset.sum_comm]
      calc ∑ j : Fin M, ∑ v : Fin V, (if val j = v then sphAttnWeights K_mem q τ j else 0)
          = ∑ j : Fin M, sphAttnWeights K_mem q τ j := by
              refine Finset.sum_congr rfl fun j _ => ?_
              rw [Finset.sum_ite_eq Finset.univ (val j) (fun _ => sphAttnWeights K_mem q τ j),
                if_pos (Finset.mem_univ _)]
        _ = 1 := hw_dist.2
    exact ⟨hw_dist, hpush_nn, hpush_sum⟩
  have hres : ∀ {M D : ℕ}, 0 < M →
      ∀ (K_mem : Fin M → Fin D → ℝ) (q : Fin D → ℝ) (τ : ℝ),
        (∀ j : Fin M, vecNormSq (K_mem j) = 1) →
        vecNormSq q = 1 →
        (∀ j : Fin M,
          vecNormSq (K_mem j - q) = 2 * (1 - dotProduct (K_mem j) q) ∧
          dotProduct (K_mem j) q ≤ 1 ∧
          (dotProduct (K_mem j) q = 1 ↔ K_mem j = q)) ∧
        (0 < τ → ∀ j_star : Fin M, K_mem j_star = q →
          ∀ j : Fin M,
            sphAttnWeights K_mem q τ j ≤ sphAttnWeights K_mem q τ j_star ∧
            (K_mem j ≠ q → sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star)) := by
    intro M D hM K_mem q τ hK_unit hq_unit
    have hgeom : ∀ j : Fin M,
        vecNormSq (K_mem j - q) = 2 * (1 - dotProduct (K_mem j) q) ∧
        dotProduct (K_mem j) q ≤ 1 ∧
        (dotProduct (K_mem j) q = 1 ↔ K_mem j = q) := by
      intro j
      have hid := vecNormSq_sub_unit (K_mem j) q (hK_unit j) hq_unit
      have hnn := vecNormSq_nonneg (K_mem j - q)
      have hle : dotProduct (K_mem j) q ≤ 1 := by linarith
      have hiff : dotProduct (K_mem j) q = 1 ↔ K_mem j = q := by
        constructor
        · intro heq
          have h0 : vecNormSq (K_mem j - q) = 0 := by rw [hid, heq]; ring
          exact sub_eq_zero.mp ((vecNormSq_eq_zero_iff (K_mem j - q)).mp h0)
        · intro heq
          rw [heq]
          exact hq_unit
      exact ⟨hid, hle, hiff⟩
    have hdom : 0 < τ → ∀ j_star : Fin M, K_mem j_star = q →
        ∀ j : Fin M,
          sphAttnWeights K_mem q τ j ≤ sphAttnWeights K_mem q τ j_star ∧
          (K_mem j ≠ q → sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star) := by
      intro hτ j_star hmatch j
      have hM_ne : (Finset.univ : Finset (Fin M)).Nonempty := ⟨⟨0, hM⟩, Finset.mem_univ _⟩
      have hZ_pos : 0 < ∑ m : Fin M, Real.exp (sphAttnLogit K_mem q τ m) :=
        Finset.sum_pos (fun m _ => Real.exp_pos _) hM_ne
      have hdot_star : dotProduct (K_mem j_star) q = 1 := (hgeom j_star).2.2.mpr hmatch
      have hle : sphAttnWeights K_mem q τ j ≤ sphAttnWeights K_mem q τ j_star := by
        unfold sphAttnWeights softmaxWeights sphAttnLogit
        refine div_le_div_of_nonneg_right ?_ (le_of_lt hZ_pos)
        refine Real.exp_le_exp.mpr ?_
        rw [hdot_star]
        exact mul_le_mul_of_nonneg_left (hgeom j).2.1 (le_of_lt hτ)
      have hlt : K_mem j ≠ q →
          sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star := by
        intro hne
        have hdot_lt : dotProduct (K_mem j) q < 1 :=
          lt_of_le_of_ne (hgeom j).2.1 (mt (hgeom j).2.2.mp hne)
        unfold sphAttnWeights softmaxWeights sphAttnLogit
        refine div_lt_div_of_pos_right ?_ hZ_pos
        refine Real.exp_lt_exp.mpr ?_
        rw [hdot_star]
        exact mul_lt_mul_of_pos_left hdot_lt hτ
      exact ⟨hle, hlt⟩
    exact ⟨hgeom, hdom⟩
  exact ⟨hshift, hsimp, hres⟩

private lemma thm3_c_additive_action_geodesic :
    (∀ {L : ℕ} (p : Fin L → ℝ),
      (∀ t : Fin L, 0 < p t) →
      0 < pathProb p ∧
      pathAction p = -Real.log (pathProb p) ∧
      pathProb p = Real.exp (-pathAction p)) ∧
    (∀ {L : ℕ} (p₁ p₂ : Fin L → ℝ),
      (∀ t : Fin L, 0 < p₁ t) → (∀ t : Fin L, 0 < p₂ t) →
      (pathProb p₁ ≤ pathProb p₂ ↔ pathAction p₂ ≤ pathAction p₁) ∧
      (pathProb p₁ < pathProb p₂ ↔ pathAction p₂ < pathAction p₁)) ∧
    (∀ {L : ℕ} (p : Fin L → ℝ),
      (∀ t : Fin L, 0 < p t ∧ p t ≤ 1) →
      0 ≤ pathAction p ∧
      pathProb p ≤ 1 ∧
      (pathAction p = 0 ↔ ∀ t : Fin L, p t = 1)) := by
  have hbasic : ∀ {L : ℕ} (p : Fin L → ℝ),
      (∀ t : Fin L, 0 < p t) →
      0 < pathProb p ∧
      pathAction p = -Real.log (pathProb p) ∧
      pathProb p = Real.exp (-pathAction p) := by
    intro L p hp
    have hpos : 0 < pathProb p := Finset.prod_pos fun t _ => hp t
    have hact : pathAction p = -Real.log (pathProb p) := by
      unfold pathAction pathProb
      rw [Finset.sum_neg_distrib, Real.log_prod (fun t _ => ne_of_gt (hp t))]
    have hexp : pathProb p = Real.exp (-pathAction p) := by
      rw [hact, neg_neg, Real.exp_log hpos]
    exact ⟨hpos, hact, hexp⟩
  have hord : ∀ {L : ℕ} (p₁ p₂ : Fin L → ℝ),
      (∀ t : Fin L, 0 < p₁ t) → (∀ t : Fin L, 0 < p₂ t) →
      (pathProb p₁ ≤ pathProb p₂ ↔ pathAction p₂ ≤ pathAction p₁) ∧
      (pathProb p₁ < pathProb p₂ ↔ pathAction p₂ < pathAction p₁) := by
    intro L p₁ p₂ hp₁ hp₂
    have h1 := (hbasic p₁ hp₁).2.2
    have h2 := (hbasic p₂ hp₂).2.2
    constructor
    · rw [h1, h2, Real.exp_le_exp, neg_le_neg_iff]
    · rw [h1, h2, Real.exp_lt_exp, neg_lt_neg_iff]
  have hsub : ∀ {L : ℕ} (p : Fin L → ℝ),
      (∀ t : Fin L, 0 < p t ∧ p t ≤ 1) →
      0 ≤ pathAction p ∧
      pathProb p ≤ 1 ∧
      (pathAction p = 0 ↔ ∀ t : Fin L, p t = 1) := by
    intro L p hp
    have hterm_nn : ∀ t : Fin L, 0 ≤ -Real.log (p t) := fun t =>
      neg_nonneg.mpr (Real.log_nonpos (le_of_lt (hp t).1) (hp t).2)
    have hact_nn : 0 ≤ pathAction p := Finset.sum_nonneg fun t _ => hterm_nn t
    have hprob_le : pathProb p ≤ 1 := by
      unfold pathProb
      exact Finset.prod_le_one (fun t _ => le_of_lt (hp t).1) (fun t _ => (hp t).2)
    have hiff : pathAction p = 0 ↔ ∀ t : Fin L, p t = 1 := by
      unfold pathAction
      rw [Finset.sum_eq_zero_iff_of_nonneg (fun t _ => hterm_nn t)]
      constructor
      · intro hall t
        have hneg0 : -Real.log (p t) = 0 := hall t (Finset.mem_univ t)
        have hlog0 : Real.log (p t) = 0 := neg_eq_zero.mp hneg0
        have := congr_arg Real.exp hlog0
        rw [Real.exp_log (hp t).1, Real.exp_zero] at this
        exact this
      · intro hall t _
        rw [hall t, Real.log_one, neg_zero]
    exact ⟨hact_nn, hprob_le, hiff⟩
  exact ⟨hbasic, hord, hsub⟩

/-- **THEOREM 3 (`root := .mathematics`):**
Convex Simplex EM Monotonicity, Spherical Kernel Attention Laws, & Additive Minimum-Action
Geodesic Equivalence:
1. **(3a) Exact Convex Simplex EM Concavity & Quantitative KL-Bounded Monotone Ascent:**
   For arbitrary `N, K : ℕ` and strictly positive likelihood matrix `∀ n k, 0 < L n k`, proves
   exact concavity of `emTotalLogLik L` on the open positive simplex (`isPosDist w₁`, `isPosDist w₂`,
   `θ ∈ [0, 1]`), and for `0 < N` and every strictly positive simplex weight vector `isPosDist w`
   with one-step EM update `w' := emStep L w`, proves `isPosDist w'`,
   `emTotalLogLik L w + (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w'`,
   `klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w`,
   `emTotalLogLik L w ≤ emTotalLogLik L w'`, and strict ascent whenever `w' ≠ w`.
2. **(3b) Exact Spherical Kernel Attention Laws:**
   Proves exact softmax and pushforward shift invariance under `ℓ j ↦ ℓ j + c`, exact simplex
   conservation of `sphAttnWeights` and pushforward `sphAttnDist` (`0 < M`), and (for `0 < M`, unit
   keys `∀ j, vecNormSq (K_mem j) = 1`, and unit query `vecNormSq q = 1`) exact unit-sphere geometry
   `vecNormSq (K_mem j - q) = 2 * (1 - ⟨K_mem j, q⟩)`, `⟨K_mem j, q⟩ ≤ 1` with equality iff
   `K_mem j = q`, yielding strict attention-weight domination
   `sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star` for `τ > 0` whenever
   `K_mem j_star = q` and `K_mem j ≠ q`.
3. **(3c) Exact Additive Action / Minimum-Energy Geodesic Equivalence:**
   For arbitrary `L : ℕ` and positive step probabilities `0 < p t`, proves
   `pathProb p = Real.exp (-pathAction p)`, exact order-reversing equivalence
   `pathProb p₁ ≤ pathProb p₂ ↔ pathAction p₂ ≤ pathAction p₁` (and strict `<`), and nonnegative
   action `0 ≤ pathAction p` (`= 0 ↔ ∀ t, p t = 1`) for sub-unit probabilities `p t ≤ 1`. -/
theorem convex_em_monotonicity_and_spherical_kernel_attention_geodesic :
    -- (3a) Convex Simplex EM Concavity & Quantitative KL-Bounded Monotone Ascent
    ((∀ {N K : ℕ} (L : Fin N → Fin K → ℝ) (w₁ w₂ : Fin K → ℝ) (θ : ℝ),
        (∀ n : Fin N, ∀ k : Fin K, 0 < L n k) →
        isPosDist w₁ → isPosDist w₂ →
        0 ≤ θ → θ ≤ 1 →
        let w_θ := fun k : Fin K => θ * w₁ k + (1 - θ) * w₂ k
        isPosDist w_θ ∧
        θ * emTotalLogLik L w₁ + (1 - θ) * emTotalLogLik L w₂ ≤ emTotalLogLik L w_θ) ∧
     (∀ {N K : ℕ}, 0 < N → ∀ (L : Fin N → Fin K → ℝ) (w : Fin K → ℝ),
        (∀ n : Fin N, ∀ k : Fin K, 0 < L n k) →
        isPosDist w →
        let w' := emStep L w
        isPosDist w' ∧
        emTotalLogLik L w + (N : ℝ) * klDiv w' w ≤ emTotalLogLik L w' ∧
        klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w ∧
        emTotalLogLik L w ≤ emTotalLogLik L w' ∧
        (w' ≠ w → emTotalLogLik L w < emTotalLogLik L w'))) ∧
    -- (3b) Spherical Kernel Attention Shift Invariance, Simplex Conservation, & Unit-Sphere Domination
    ((∀ {M V : ℕ} (ℓ : Fin M → ℝ) (val : Fin M → Fin V) (c : ℝ),
        softmaxWeights (fun j => ℓ j + c) = softmaxWeights ℓ ∧
        pushforwardDist val (softmaxWeights (fun j => ℓ j + c)) =
          pushforwardDist val (softmaxWeights ℓ)) ∧
     (∀ {M D V : ℕ}, 0 < M →
        ∀ (K_mem : Fin M → Fin D → ℝ) (val : Fin M → Fin V) (q : Fin D → ℝ) (τ : ℝ),
          isPosDist (sphAttnWeights K_mem q τ) ∧
          (∀ v : Fin V, 0 ≤ sphAttnDist K_mem val q τ v) ∧
          (∑ v : Fin V, sphAttnDist K_mem val q τ v = 1)) ∧
     (∀ {M D : ℕ}, 0 < M →
        ∀ (K_mem : Fin M → Fin D → ℝ) (q : Fin D → ℝ) (τ : ℝ),
          (∀ j : Fin M, vecNormSq (K_mem j) = 1) →
          vecNormSq q = 1 →
          (∀ j : Fin M,
            vecNormSq (K_mem j - q) = 2 * (1 - dotProduct (K_mem j) q) ∧
            dotProduct (K_mem j) q ≤ 1 ∧
            (dotProduct (K_mem j) q = 1 ↔ K_mem j = q)) ∧
          (0 < τ → ∀ j_star : Fin M, K_mem j_star = q →
            ∀ j : Fin M,
              sphAttnWeights K_mem q τ j ≤ sphAttnWeights K_mem q τ j_star ∧
              (K_mem j ≠ q → sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star)))) ∧
    -- (3c) Additive Action / Minimum-Energy Geodesic Equivalence
    ((∀ {L : ℕ} (p : Fin L → ℝ),
        (∀ t : Fin L, 0 < p t) →
        0 < pathProb p ∧
        pathAction p = -Real.log (pathProb p) ∧
        pathProb p = Real.exp (-pathAction p)) ∧
     (∀ {L : ℕ} (p₁ p₂ : Fin L → ℝ),
        (∀ t : Fin L, 0 < p₁ t) → (∀ t : Fin L, 0 < p₂ t) →
        (pathProb p₁ ≤ pathProb p₂ ↔ pathAction p₂ ≤ pathAction p₁) ∧
        (pathProb p₁ < pathProb p₂ ↔ pathAction p₂ < pathAction p₁)) ∧
     (∀ {L : ℕ} (p : Fin L → ℝ),
        (∀ t : Fin L, 0 < p t ∧ p t ≤ 1) →
        0 ≤ pathAction p ∧
        pathProb p ≤ 1 ∧
        (pathAction p = 0 ↔ ∀ t : Fin L, p t = 1))) :=
  ⟨thm3_a_convex_em_monotonicity, thm3_b_spherical_kernel_attention, thm3_c_additive_action_geodesic⟩

end Part3

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_orthogonal_tensor_binding_and_crosstalk_geometry : NodeMeta :=
  { decl := ``orthogonal_tensor_binding_and_crosstalk_geometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ORTHOGONAL TENSOR SUPERPOSITION BINDING & CROSS-TALK GEOMETRY: proves for arbitrary equal ambient dimension D, m : ℕ and square outer-product binding matrix tensorBind K V = ∑ j, V j ⊗ K j : Matrix (Fin D) (Fin D) ℝ the exact general retrieval identity (tensorBind K V).mulVec q = ∑ j, ⟨K j, q⟩ • V j and cross-talk decomposition (tensorBind K V).mulVec (K i) = ⟨K i, K i⟩ • V i + ∑ j ∈ univ.erase i, ⟨K j, K i⟩ • V j; proves zero-interference exact retrieval (tensorBind K V).mulVec (K i) = V i under orthonormal keys K, and unit-norm Kronecker readout dotProduct (V i') ((tensorBind K V).mulVec (K i)) = if i' = i then 1 else 0 with exact margin 1 under jointly orthonormal K and V; proves exact Gram-product Frobenius identity frobSq (tensorBind K V) = ∑ j, ∑ l, ⟨V j, V l⟩ ⟨K j, K l⟩, collapsing to ∑ j, ⟨V j, V j⟩ for orthonormal K and (m : ℝ) for jointly orthonormal K, V; witnesses on D = 2, m = 2 that unit non-orthogonal keys kNon_2 = ![ ![1, 0], ![3/5, 4/5] ] produce retrieval vector ![1, 3/5], squared error 9/25 > 0, wrong-entity readout 3/5, margin 2/5, and unchanged frobSq = 2 versus squared error 0 and frobSq = 2 for orthonormal kOrth_2",
    paper := "Foundation/Rung0_Substrate/OrthogonalTensorBindingPoEAndConvexEM.lean (Module 31, Part 1)" }

def node_boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening : NodeMeta :=
  { decl := ``boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BOLTZMANN PoE SUPPORT INTERSECTION, KL-BARYCENTER, & OVER-SHARPENING ENTROPY LAW: proves over arbitrary types that nonnegative experts with positive weights/exponents obey additive support union (0 < addMix w P x ↔ ∃ k, 0 < P k x) vs. geometric PoE support intersection (0 < poeUnnorm α_exp P x ↔ ∀ k, 0 < P k x) and single-expert veto (∃ k, P k x = 0 → poeUnnorm = 0), with concrete 2-expert witness leaking 3/8 under addMix while vetoed to 0 under poeUnnorm/poeNorm; proves Gibbs' inequality (0 ≤ klDiv q p, = 0 ↔ q = p) for strictly positive finite probability distributions isPosDist q and isPosDist p, and over nonempty finite alphabets for strictly positive expert distributions (∀ k, isPosDist (P k)) with simplex exponents (∀ k, 0 ≤ α_exp k, ∑ α_exp = 1) proves exact normalized Boltzmann PoE variational KL-barycenter identity ∑ k, α_exp k * klDiv Q (P k) = klDiv Q Q* - log Z and unique global minimality of Q* attaining -log Z over all isPosDist Q, with partition contraction 0 < Z ≤ 1 (strict Z < 1 and 0 < -log Z whenever two active experts disagree); proves for strictly positive distribution isPosDist p and γ > 1 (q := sharpenDist γ p) strict odds-ratio amplification (q x / q y = (p x / p y)^γ > p x / p y when p y < p x), strict mode concentration (p x_max < q x_max when ∀ y, p y ≤ p x_max and ∃ y, p y < p x_max), exact Shannon entropy drop identity H(p) - H(q) = klDiv q p + (klDiv p q + klDiv q p) / (γ - 1) with strict collapse H(q) < H(p) ↔ ∃ x y, p x ≠ p y, exact multi-expert unnormalized PoE reduction poeNorm α_exp P = sharpenDist γ (poeNorm (α_exp / γ) P) for strictly positive expert distributions ∀ k, isPosDist (P k) and nonnegative exponents ∀ k, 0 ≤ α_exp k with γ = ∑ α_exp > 1, and concrete 2-token witness ![3/4, 1/4] ↦ ![9/10, 1/10] at γ = 2",
    paper := "Foundation/Rung0_Substrate/OrthogonalTensorBindingPoEAndConvexEM.lean (Module 31, Part 2)" }

def node_convex_em_monotonicity_and_spherical_kernel_attention_geodesic : NodeMeta :=
  { decl := ``convex_em_monotonicity_and_spherical_kernel_attention_geodesic,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONVEX SIMPLEX EM MONOTONICITY, SPHERICAL KERNEL ATTENTION, & ADDITIVE ACTION GEODESIC: proves for arbitrary N, K : ℕ and positive likelihood matrix 0 < L n k exact concavity of emTotalLogLik L on the open positive simplex (isPosDist) and (for 0 < N and any isPosDist w with w' := emStep L w) exact one-step EM simplex preservation (isPosDist w'), quantitative KL lower bounds emTotalLogLik L w + N * klDiv w' w ≤ emTotalLogLik L w' and klDiv w' w ≤ emMeanLogLik L w' - emMeanLogLik L w, monotone ascent emTotalLogLik L w ≤ emTotalLogLik L w', and strict ascent whenever w' ≠ w; proves exact softmax and pushforward shift invariance under ℓ ↦ ℓ + c, exact simplex conservation of sphAttnWeights and pushforward sphAttnDist (0 < M), and (for 0 < M, unit keys ∀ j, vecNormSq (K_mem j) = 1, and unit query vecNormSq q = 1) exact unit-sphere resonance geometry vecNormSq (K_mem j - q) = 2 * (1 - ⟨K_mem j, q⟩) yielding ⟨K_mem j, q⟩ ≤ 1 (= 1 ↔ K_mem j = q) and strict attention-weight domination sphAttnWeights K_mem q τ j < sphAttnWeights K_mem q τ j_star for τ > 0 whenever K_mem j_star = q and K_mem j ≠ q; proves for arbitrary L : ℕ and positive step probabilities 0 < p t exact pathProb p = exp (-pathAction p), order-reversing geodesic equivalence pathProb p₁ ≤ pathProb p₂ ↔ pathAction p₂ ≤ pathAction p₁ (and strict <), and nonnegative action (0 ≤ pathAction p, = 0 ↔ ∀ t, p t = 1) for sub-unit probabilities",
    paper := "Foundation/Rung0_Substrate/OrthogonalTensorBindingPoEAndConvexEM.lean (Module 31, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.OrthogonalTensorBindingPoEAndConvexEM
