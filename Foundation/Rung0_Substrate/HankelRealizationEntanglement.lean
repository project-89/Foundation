/-
Rung 0 (substrate) — GENERAL PAST–FUTURE HANKEL REALIZATION, QUANTUM RÉNYI-2 ENTANGLEMENT–COHERENCE
CAPITAL, STINESPRING/POLAR OPEN-SYSTEM MOTHER PRIMITIVE BRIDGE, OPERATOR INTERTWINING
SYMMETRY-BREAKING, AND LIVING `Spine.clr` OPERATOR PLASTICITY COMMUTATION.

Formalizes the complete six-family finite-dimensional Rung-0 theorem spine unifying:
  - `MotherPrimitive.lean` (`motherEnergy`, `motherEnergy_bond_symm`), `Spine.lean` (`Spine.energy`,
    `Spine.clr`), and `SpineSU2.lean` (`SpineSU2.su2Energy`),
  - `SpectralLoheNystromDuality.lean` (`diffusionNystromHalfGram`, `diffusionNystromTrace`,
    `participationRatio`, `matrixNematicLoheEnergy`),
  - `CoherenceCapitalPlatonicLohe.lean` (`alignmentObservable`, `spectralCoherenceCapital`,
    `matrixSelfTuningGamma`, `coherenceCapital_PR_nystrom_selfTuning_fixedPoint`),
  - `BesselTuran.lean` (`scha_sharp`) and `UniversalCouplingManifold.lean`
    (`exists_ambient_isometry_extending_submodule`),
complementary to the directed Jordan–Wielandt dilation in `SpectralRankAndDirectedLatentGeometry.lean`
and the `GL(D)` affine snapping laws in `RawTokenHankelRealizationAndNewtonSnapping.lean`.

WHAT IS PROVEN (14 registered Rung-0 headline theorems with 1-to-1 `NodeMeta` declarations:
2 `spine_law_strict` `.rooted` bridges + 12 `.mathematics` theorems; zero `sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Family A — Bipartite Mother Primitive, Jordan–Wielandt Balanced Realization & `p = 1/2`
   Coherence Capital (4 nodes: 1 `.rooted`, 3 `.mathematics`):**
   - `bipartite_mother_primitive_jordanWielandt_spine_bridge` (`.rooted`, `spine_law_strict`):
     specializes `Spine.energy`, `SpineSU2.su2Energy`, and `MotherPrimitive.motherEnergy` to the
     bipartite Past ⊔ Future Jordan–Wielandt coupling graph `rectJW`, proving exact identities at
     both `U(1)` phases and unit `SU(2)` quaternion frames (`-su2Energy = -motherEnergy =
     2 * alignmentObservable (rectJW H) ...`).
   - `bipartite_motherEnergy_diag_eq_alignmentObservable` (`.mathematics`):
     for arbitrary real `H : Matrix (Fin m) (Fin n) ℝ` and real coordinate embeddings `X, Y`,
     `-motherEnergy (rectJW H) 1 (diagComplex ∘ bipartiteEmbed X Y) = alignmentObservable (rectJW H)
     (bipartiteEmbed X Y) = 2 * ∑ u, ∑ v, H u v * dot (X u) (Y v) = 2 * tr((of X)ᵀ H (of Y))`.
   - `jordanWielandt_coherenceCapital_half_recovers_balanced_factors` (`.mathematics`):
     (i) unconditional existence of a compact real SVD `CompactSVD H r` with `r = Matrix.rank H` for
     every finite matrix `H`; (ii) for any `svd : CompactSVD H r` (`0 < r`), exact positive spectral
     part `2 • diffusionNystromHalfGram hJ = W * Wᵀ` (`W = [U Σ^{1/2}; V Σ^{1/2}]`), exact Nyström
     trace `diffusionNystromTrace hJ = ∑ k, σ k > 0`, exact `p = 1/2` self-tuning fixed point and
     unique global minimum of the associated trace-relaxed nematic energy `matrixNematicLoheEnergy`
     (for `rank H > 0`) via `coherenceCapital_PR_nystrom_selfTuning_fixedPoint`, and exact
     orthogonal uniqueness up to `R ∈ O(r)` (`W' * W'ᵀ = W * Wᵀ ↔ ∃ R ∈ O(r), W' = W * R`).
   - `balanced_hankel_wfa_exact_reconstruction` (`.mathematics`):
     under finite-rank linear realization exactness (`LinearRealization f r`, full-rank Hankel
     `CompactSVD H r`, empty past `u₀` and empty future `v₀` in basis), proves balanced operators
     `A_a = Σ^{-1/2} Uᵀ H^{(a)} V Σ^{-1/2}` are similar to the latent realization and reconstruct
     exact sequence weights `f(a₁⋯a_k) = α_balᵀ A_{a₁} ⋯ A_{a_k} ω_bal` for every finite word.

2. **Family B — Open-System Mother Connection: Reset Obstruction, Polar Factorization, Between-Mind
   Gauge Intertwining & Stinespring/Kraus Dilation (3 nodes; `.mathematics`):**
   - `orthogonal_reset_obstruction_and_polar_factorization`:
     proves reversible orthogonal operators (`Qᵀ Q = 1`) preserve norm and are strictly injective
     (cannot merge two distinct states into one reset state), contrasts an explicit rank-dropping
     contractive reset projection `!![1, 0; 0, 0]`, and proves unconditional real Polar Decomposition
     `∀ A : Mat_r(ℝ), ∃ Q P, Qᵀ Q = 1 ∧ Q Qᵀ = 1 ∧ P.PosSemidef ∧ A = Q * P`.
   - `between_mind_orthogonal_gauge_intertwining`:
     proves between-mind conjugation `B_a = Rᵀ A_a R` (`R ∈ O(r)`) obeys exact single-step and
     multi-word intertwining `wordOp A w * R = R * wordOp B w`, preserves sequence predictions and
     Frobenius / singular-Gram geometry identically, and admits arbitrary rank-dropping contractive
     within-mind operators `A_a`.
   - `stinespring_kraus_open_system_and_born_nonneg`:
     proves trace- and PSD-preservation for every finite-dimensional CPTP Kraus channel
     `∑ μ, (K μ)ᴴ K μ = 1`, proves **unconditional existence** of a full unitary Stinespring
     dilation `U ∈ U(d·E)` satisfying `partialTraceEnv (U (ρ ⊗ |e₀⟩⟨e₀|) Uᴴ) = krausChannel K ρ`
     whose 2-site connection obeys `motherEnergy_bond_symm`, and proves real Born-rule
     non-negativity & unit-sphere probability conservation contrasted with an explicit unrestricted
     real rank-1 linear readout attaining a negative score.

3. **Family C — Weighted Past–Future Rényi-2 Quantum Entanglement ≡ `log PR` & MPS Bond Bound
   (2 nodes; `.mathematics`):**
   - `weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital`:
     for arbitrary past prior `p` and conditional futures `P`, proves automatic unit-sphere
     conditional amplitudes `‖ψ_u‖² = 1`, exact ensemble decomposition
     `rhoFut = ∑ u, p u • |ψ_u⟩⟨ψ_u|`, PSD and unit trace of `rhoPast` and `rhoFut`, shared exact
     purity `tr(ρ_past²) = tr(ρ_fut²) = ‖H_ampᵀ H_amp‖_F² = 1 / PR`, exact Rényi-2 entanglement
     entropy `S₂(ρ_past) = S₂(ρ_fut) = log PR`, and exact Coherence Capital bridges
     `log C_p = log I_φ + p · S₂(ρ)` for positive alignment (both general weighted priors via
     `capital` with `0 < I_φ` and uniform priors via
     `CoherenceCapitalPlatonicLohe.spectralCoherenceCapital` with `0 < alignmentObservable K X`).
   - `mps_bond_dimension_lower_bound_and_purity_collapse`:
     proves the exact Quantum MPS bond-dimension sandwich `1 ≤ PR = exp(S₂(ρ)) ≤ rank(H_amp)`
     (with `0 ≤ S₂(ρ)`), and exact equivalence `S₂(ρ) = 0 ↔ rank(H_amp) = 1 ↔` memoryless product
     process (`∃ q, ∀ u v, 0 < p u → P u v = q v`).

4. **Family D — Constructive 3-Bit Parity Separation Witness (1 node; `.mathematics`):**
   - `three_bit_parity_hankel_separation_witness`:
     proves in exact arithmetic that the uniform 3-bit distribution and even-parity 3-bit
     distribution have identically `(1/4, 1/4, 1/4, 1/4)` ordered pair marginals on all three
     position pairs `(1,2)`, `(2,3)`, `(1,3)`, yet their `(2-bit past) × (1-bit future)` amplitude
     Hankel blocks satisfy `tr(ρ_unif²) = 1, PR = 1, S₂ = 0, rank = 1` vs.
     `tr(ρ_par²) = 1/2, PR = 2, S₂ = log 2 > 0, rank = 2`.

5. **Family E — Schur / Centralizer Operator Symmetry-Breaking (2 nodes; `.mathematics`):**
   - `operator_intertwining_centralizer_rigidity`:
     if `R₁, R₂ ∈ O(r)` both intertwine `{A_a}` and `{B_a}`, then `Q = R₁ R₂ᵀ ∈ O(r)` commutes with
     every `A_a`; hence trivial orthogonal commutant (`⊆ {±1}`) forces `R₁ = ±R₂`.
   - `two_noncommuting_operators_break_orth_symmetry`:
     for EVERY dimension `r ≥ 2`, the explicit non-commuting pair `{diagOp r, shiftOp r}` has
     orthogonal commutant strictly `{1, -1}`, collapsing continuous `O(r)` ambiguity to a single
     global sign from just two operators.

6. **Family F — Living Lattice (`dK/dt ≠ 0`) Operator-Plasticity & Two-Path Commutation Bridge
   (2 nodes: 1 `.mathematics`, 1 `.rooted`):**
   - `equivariant_living_operator_update_commutation` (`.mathematics`):
     for any `O(r)`-equivariant living update family `Φ`, multi-step folding commutes identically
     with orthogonal between-mind conjugation (`rotate-then-update = update-then-rotate`).
   - `living_clr_operator_plasticity_commutes_and_separates_from_frozen` (`.rooted`,
     `spine_law_strict`):
     roots living single-bond rank-1 operator plasticity directly to `Spine.clr` via `O(r)`-invariant
     effective alignment `cos (arccos (dotProduct x y))` (equal to `dotProduct x y` on `[-1, 1]`),
     proving exact multi-step `O(r)` two-path commutation (`k_T` invariant, `X_T` covariant, readout
     invariant), exact frozen-lattice immobility at `η = 0` (`dK/dt = 0` control), and a concrete
     strict living-vs-frozen separation witness in every positive ambient dimension `r` at CLR cost
     parameter `λ = 1/5` (`r_CLR = 5 > 4`), `k₀ = 1/10`, `η = 1/2`.

HARD BOUNDARY (honest; do not round up):
- Strictly finite-dimensional (`Fin m`, `Fin n`, `Fin r`, `Fin d`, `Fin E`); no infinite-dimensional
  Hilbert-space or measure-theoretic convergence claims are made here.
- Classical WFA sequence exactness (`balanced_hankel_wfa_exact_reconstruction`) holds under explicit
  finite Hankel rank matching an underlying linear realization (`LinearRealization f r`, full-rank
  `CompactSVD H r`, empty word in basis); transformations such as shifted-PMI log/clipping or
  row-wise unit rescaling can break this exact linearity.
- Unrestricted real linear readouts can attain negative scores (explicitly witnessed in
  `stinespring_kraus_open_system_and_born_nonneg` by `e₁ᵀ diag(-1,0) e₁ = -1 < 0`), whereas the
  Born-rule quadratic readout guarantees non-negativity automatically (without claiming Born form is
  the only possible nonnegative WFA, nor formally deriving that rank-1 negative matrix from a
  separate Hankel spectral truncation).
- Exact matrix intertwining `A_a R = R B_a` assumes linear operator updates; nonlinear neural or
  language-model behavior is outside this algebraic scope and must be tested empirically via
  two-path behavioral commutation.
- Static Hankel realizations are explicitly `dK/dt = 0` frozen baselines (`η = 0` in Family F);
  adaptive plasticity requires living `Spine.clr` (`η > 0`) dynamics. No empirical perplexity,
  molecular accuracy, or runtime FFI equivalence is claimed here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.UniversalCouplingManifold
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.HankelRealizationEntanglement

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.MotherSpine
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.UniversalCouplingManifold
open Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion ComplexOrder

noncomputable section

/-! ## Section 0 — Core Definitions & Private Helper Infrastructure -/

section CoreDefinitions

/-- Rectangular bipartite Jordan–Wielandt dilation `[[0, H], [Hᵀ, 0]]` indexed on `Fin (m + n)`
via `finSumFinEquiv`, so it feeds directly into `CoherenceCapitalPlatonicLohe` and
`SpectralLoheNystrom` on `Matrix (Fin (m + n)) (Fin (m + n)) ℝ`. -/
def rectJW {m n : ℕ} (H : Matrix (Fin m) (Fin n) ℝ) :
    Matrix (Fin (m + n)) (Fin (m + n)) ℝ :=
  Matrix.reindex finSumFinEquiv finSumFinEquiv (Matrix.fromBlocks 0 H Hᵀ 0)

/-- Bipartite concatenation of past embeddings `X : Fin m → Fin D → ℝ` and future embeddings
`Y : Fin n → Fin D → ℝ` on `Fin (m + n)`. -/
def bipartiteEmbed {m n D : ℕ} (X : Fin m → Fin D → ℝ) (Y : Fin n → Fin D → ℝ) :
    Fin (m + n) → Fin D → ℝ :=
  fun k => Sum.elim X Y (finSumFinEquiv.symm k)

/-- Bipartite concatenation of past `U(1)` phases `φ` and future `U(1)` phases `ψ` on `Fin (m + n)`. -/
def bipartitePhase {m n : ℕ} (φ : Fin m → ℝ) (ψ : Fin n → ℝ) : Fin (m + n) → ℝ :=
  fun k => Sum.elim φ ψ (finSumFinEquiv.symm k)

/-- Bipartite concatenation of past unit quaternions `qL` and future unit quaternions `qR`
on `Fin (m + n)`. -/
def bipartiteQuat {m n : ℕ} (qL : Fin m → ℍ) (qR : Fin n → ℍ) : Fin (m + n) → ℍ :=
  fun k => Sum.elim qL qR (finSumFinEquiv.symm k)

/-- Nonnegative symmetric bipartite `Coupling (Fin (m + n))` constructed from nonnegative weights
`H : Fin m → Fin n → NNReal`. -/
def bipartiteCoupling {m n : ℕ} (H : Fin m → Fin n → NNReal) : Coupling (Fin (m + n)) :=
  fun i j =>
    match finSumFinEquiv.symm i, finSumFinEquiv.symm j with
    | Sum.inl u, Sum.inr v => H u v
    | Sum.inr v, Sum.inl u => H u v
    | _, _ => 0

/-- Flat diagonal embedding of a real coordinate vector `x : Fin D → ℝ` into `Mat_D(ℂ)`,
so `Re Tr((diagComplex x)ᴴ · 1 · diagComplex y) = dot x y`. -/
def diagComplex {D : ℕ} (x : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℂ :=
  Matrix.diagonal (fun a => (x a : ℂ))

/-- Compact real singular value decomposition `H = U * diag(σ) * Vᵀ` of rank `r` with strictly
positive singular values `σ k > 0` and orthonormal columns `Uᵀ U = 1`, `Vᵀ V = 1`. -/
structure CompactSVD {m n : ℕ} (H : Matrix (Fin m) (Fin n) ℝ) (r : ℕ) where
  U : Matrix (Fin m) (Fin r) ℝ
  V : Matrix (Fin n) (Fin r) ℝ
  σ : Fin r → ℝ
  σ_pos : ∀ k, 0 < σ k
  U_orth : Uᵀ * U = 1
  V_orth : Vᵀ * V = 1
  decomp : U * Matrix.diagonal σ * Vᵀ = H

/-- Balanced past reachability factor `P = U Σ^{1/2}` of a compact SVD. -/
def balancedPastFactor {m n r : ℕ} {H : Matrix (Fin m) (Fin n) ℝ}
    (svd : CompactSVD H r) : Matrix (Fin m) (Fin r) ℝ :=
  svd.U * Matrix.diagonal (fun k => Real.sqrt (svd.σ k))

/-- Balanced future observability factor `F = V Σ^{1/2}` of a compact SVD. -/
def balancedFutureFactor {m n r : ℕ} {H : Matrix (Fin m) (Fin n) ℝ}
    (svd : CompactSVD H r) : Matrix (Fin n) (Fin r) ℝ :=
  svd.V * Matrix.diagonal (fun k => Real.sqrt (svd.σ k))

/-- Stacked balanced factor `W = [U Σ^{1/2}; V Σ^{1/2}] : Matrix (Fin (m + n)) (Fin r) ℝ`. -/
def balancedStackedFactor {m n r : ℕ} {H : Matrix (Fin m) (Fin n) ℝ}
    (svd : CompactSVD H r) : Matrix (Fin (m + n)) (Fin r) ℝ :=
  Matrix.of fun k j =>
    match finSumFinEquiv.symm k with
    | Sum.inl u => balancedPastFactor svd u j
    | Sum.inr v => balancedFutureFactor svd v j

/-- Balanced word operator `A = Σ^{-1/2} Uᵀ H_shift V Σ^{-1/2}` extracted from a shifted Hankel block. -/
def balancedShiftOp {m n r : ℕ} {H : Matrix (Fin m) (Fin n) ℝ}
    (svd : CompactSVD H r) (H_shift : Matrix (Fin m) (Fin n) ℝ) : Matrix (Fin r) (Fin r) ℝ :=
  Matrix.diagonal (fun k => (Real.sqrt (svd.σ k))⁻¹) * svd.Uᵀ *
    H_shift * svd.V * Matrix.diagonal (fun k => (Real.sqrt (svd.σ k))⁻¹)

/-- Product of linear operators along a finite word `w : List α`: `wordOp M (a :: w) = M a * wordOp M w`. -/
def wordOp {α : Type*} {r : ℕ} (M : α → Matrix (Fin r) (Fin r) ℝ) :
    List α → Matrix (Fin r) (Fin r) ℝ
  | [] => 1
  | a :: w => M a * wordOp M w

/-- Finite-dimensional `r`-state linear realization (WFA) of a sequence function `f : List α → ℝ`. -/
structure LinearRealization {α : Type*} (f : List α → ℝ) (r : ℕ) where
  init : Fin r → ℝ
  final : Fin r → ℝ
  op : α → Matrix (Fin r) (Fin r) ℝ
  eval : ∀ w : List α, f w = dotProduct init (wordOp op w *ᵥ final)

/-- Hankel matrix `H_{u,v} = f(u ++ v)` on finite past/future basis lists `u_idx`, `v_idx`. -/
def hankelMatrix {α : Type*} {m n : ℕ} (f : List α → ℝ)
    (u_idx : Fin m → List α) (v_idx : Fin n → List α) : Matrix (Fin m) (Fin n) ℝ :=
  Matrix.of fun u v => f (u_idx u ++ v_idx v)

/-- Symbol-shifted Hankel block `H^{(a)}_{u,v} = f(u ++ [a] ++ v)`. -/
def shiftedHankel {α : Type*} {m n : ℕ} (f : List α → ℝ)
    (u_idx : Fin m → List α) (v_idx : Fin n → List α) (a : α) : Matrix (Fin m) (Fin n) ℝ :=
  Matrix.of fun u v => f (u_idx u ++ [a] ++ v_idx v)

/-- Orthogonal gauge conjugation `Rᵀ * X * R` (between-mind coordinate change for `R ∈ O(r)`). -/
def conjOrth {r : ℕ} (R X : Matrix (Fin r) (Fin r) ℝ) : Matrix (Fin r) (Fin r) ℝ :=
  Rᵀ * X * R

/-- Concrete `2 × 2` rank-1 contractive reset projection `[[1, 0], [0, 0]]`. -/
def resetProj2 : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]

/-- Finite-dimensional complex Kraus channel `ℰ(ρ) = ∑_μ K_μ ρ K_μᴴ`. -/
def krausChannel {d E : ℕ} (K : Fin E → Matrix (Fin d) (Fin d) ℂ)
    (ρ : Matrix (Fin d) (Fin d) ℂ) : Matrix (Fin d) (Fin d) ℂ :=
  ∑ μ : Fin E, K μ * ρ * (K μ)ᴴ

/-- Partial trace over the environment factor `Fin E` on `Mat_{d × E}(ℂ)`. -/
def partialTraceEnv {d E : ℕ} (M : Matrix (Fin d × Fin E) (Fin d × Fin E) ℂ) :
    Matrix (Fin d) (Fin d) ℂ :=
  Matrix.of fun i j => ∑ μ : Fin E, M (i, μ) (j, μ)

/-- Product state `ρ ⊗ |e₀⟩⟨e₀|` on `Fin d × Fin E`. -/
def tensorAncilla {d E : ℕ} (ρ : Matrix (Fin d) (Fin d) ℂ) (e₀ : Fin E) :
    Matrix (Fin d × Fin E) (Fin d × Fin E) ℂ :=
  Matrix.of fun p q => if p.2 = e₀ ∧ q.2 = e₀ then ρ p.1 q.1 else 0

/-- 2-site reciprocal unitary Mother-Primitive connection `(0,1) ↦ U`, `(1,0) ↦ Uᴴ`, diag `↦ 1`. -/
def twoSiteConn {ι : Type*} [DecidableEq ι] (U : Matrix ι ι ℂ) :
    Fin 2 → Fin 2 → Matrix ι ι ℂ :=
  fun a b =>
    if a = b then (1 : Matrix ι ι ℂ)
    else if a = 0 then U
    else Uᴴ

/-- Born-rule squared-amplitude readout probability `‖K *ᵥ ψ‖₂² = ⟨K ψ, K ψ⟩`. -/
def bornProb {r : ℕ} (ψ : Fin r → ℝ) (K : Matrix (Fin r) (Fin r) ℝ) : ℝ :=
  dotProduct (K *ᵥ ψ) (K *ᵥ ψ)

/-- Conditional future square-root amplitude vector `(ψ_u)_v = √(P(v | u))`. -/
def condAmp {m n : ℕ} (P : Fin m → Fin n → ℝ) : Fin m → Fin n → ℝ :=
  fun u v => Real.sqrt (P u v)

/-- Weighted bipartite past–future amplitude Hankel matrix `H_amp(u, v) = √(p(u) P(v | u))`. -/
def ampHankel {m n : ℕ} (p : Fin m → ℝ) (P : Fin m → Fin n → ℝ) : Matrix (Fin m) (Fin n) ℝ :=
  Matrix.of fun u v => Real.sqrt (p u * P u v)

/-- Reduced past density matrix `ρ_past = H_amp H_ampᵀ`. -/
def rhoPast {m n : ℕ} (p : Fin m → ℝ) (P : Fin m → Fin n → ℝ) : Matrix (Fin m) (Fin m) ℝ :=
  ampHankel p P * (ampHankel p P)ᵀ

/-- Reduced future density matrix `ρ_fut = H_ampᵀ H_amp`. -/
def rhoFut {m n : ℕ} (p : Fin m → ℝ) (P : Fin m → Fin n → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  (ampHankel p P)ᵀ * ampHankel p P

/-- Order-2 Rényi entanglement entropy `S₂(ρ) = -log Tr(ρ²)`. -/
def renyi2Entropy {m : ℕ} (ρ : Matrix (Fin m) (Fin m) ℝ) : ℝ :=
  -Real.log (Matrix.trace (ρ * ρ))

/-- Uniform 3-bit distribution on `Fin 2 × Fin 2 × Fin 2` (`1/8` everywhere). -/
def unif3 : Fin 2 × Fin 2 × Fin 2 → ℝ := fun _ => (1 / 8 : ℝ)

/-- Even-parity 3-bit distribution (`1/4` on `{000, 011, 101, 110}`, `0` on odd parity). -/
def par3 : Fin 2 × Fin 2 × Fin 2 → ℝ :=
  fun b => if (b.1.val + b.2.1.val + b.2.2.val) % 2 = 0 then (1 / 4 : ℝ) else 0

/-- Ordered pair marginal on bit positions `(1, 2)`. -/
def marg12 (d : Fin 2 × Fin 2 × Fin 2 → ℝ) (a b : Fin 2) : ℝ := ∑ c : Fin 2, d (a, b, c)

/-- Ordered pair marginal on bit positions `(2, 3)`. -/
def marg23 (d : Fin 2 × Fin 2 × Fin 2 → ℝ) (b c : Fin 2) : ℝ := ∑ a : Fin 2, d (a, b, c)

/-- Ordered pair marginal on bit positions `(1, 3)`. -/
def marg13 (d : Fin 2 × Fin 2 × Fin 2 → ℝ) (a c : Fin 2) : ℝ := ∑ b : Fin 2, d (a, b, c)

/-- Uniform 2-bit past prior `p(u) = 1/4` on `Fin 4`. -/
def pastUnif4 : Fin 4 → ℝ := fun _ => (1 / 4 : ℝ)

/-- Uniform 1-bit future conditional `P(v | u) = 1/2` on `Fin 4 → Fin 2 → ℝ`. -/
def futUnif3 : Fin 4 → Fin 2 → ℝ := fun _ _ => (1 / 2 : ℝ)

/-- Deterministic even-parity 1-bit future conditional on `(2-bit past Fin 4) → (1-bit Fin 2)`. -/
def futPar3 : Fin 4 → Fin 2 → ℝ :=
  fun u v => if (u.val / 2 + u.val % 2 + v.val) % 2 = 0 then 1 else 0

/-- Diagonal symmetry-breaking operator `diag(0, 1, ..., r - 1)` on `Fin r`. -/
def diagOp (r : ℕ) : Matrix (Fin r) (Fin r) ℝ :=
  Matrix.diagonal (fun i : Fin r => (i.val : ℝ))

/-- Upper shift operator `e_{k+1} ↦ e_k` on `Fin r` (irreversible, non-commuting with `diagOp r`). -/
def shiftOp (r : ℕ) : Matrix (Fin r) (Fin r) ℝ :=
  Matrix.of fun i j => if i.val + 1 = j.val then (1 : ℝ) else 0

/-- Multi-step trajectory folding an operator update family `Φ` over a finite event stream `w`. -/
def livingTraj {α : Type*} {r : ℕ}
    (Φ : α → Matrix (Fin r) (Fin r) ℝ → Matrix (Fin r) (Fin r) ℝ) :
    List α → Matrix (Fin r) (Fin r) ℝ → Matrix (Fin r) (Fin r) ℝ
  | [], X => X
  | a :: w, X => livingTraj Φ w (Φ a X)

/-- Single living `Spine.clr` operator-plasticity step driven by `O(r)`-invariant alignment
`dotProduct x y`: updates `(k, X) ↦ (k + Δk, X + Δk • (x ⊗ y))` with
`Δk = Spine.clr η lam (Real.arccos (dotProduct x y)) k`, so the effective alignment entering
`Spine.clr` is `cos (arccos (dotProduct x y))` (equal to `dotProduct x y` on `[-1, 1]` and
saturating outside `[-1, 1]`).
At `η = 0`, `Δk = 0` recovers the exact frozen (`dK/dt = 0`) static baseline. -/
def clrPlasticityStep {r : ℕ} (η lam : ℝ)
    (e : (Fin r → ℝ) × (Fin r → ℝ)) (st : ℝ × Matrix (Fin r) (Fin r) ℝ) :
    ℝ × Matrix (Fin r) (Fin r) ℝ :=
  let Δk := Spine.clr η lam (Real.arccos (dotProduct e.1 e.2)) st.1
  (st.1 + Δk, st.2 + Δk • Matrix.vecMulVec e.1 e.2)

/-- Multi-step living `Spine.clr` operator-plasticity trajectory over a finite event stream `es`. -/
def clrPlasticityTraj {r : ℕ} (η lam : ℝ) :
    List ((Fin r → ℝ) × (Fin r → ℝ)) → ℝ × Matrix (Fin r) (Fin r) ℝ →
    ℝ × Matrix (Fin r) (Fin r) ℝ
  | [], st => st
  | e :: es, st => clrPlasticityTraj η lam es (clrPlasticityStep η lam e st)

end CoreDefinitions

/-! ## Section 1 — Private Linear Algebra, Spectral & Rank Helpers -/

section PrivateHelpers

private lemma dot_eq_dotProduct {D : ℕ} (x y : Fin D → ℝ) :
    dot x y = dotProduct x y := rfl

private lemma mulVec_eq_vecMul_transpose {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (x : Fin n → ℝ) :
    A *ᵥ x = x ᵥ* Aᵀ := by
  ext i
  simp [Matrix.mulVec, Matrix.vecMul, dotProduct, mul_comm]

private lemma dotProduct_mulVec_left {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (x y : Fin n → ℝ) :
    dotProduct (A *ᵥ x) (A *ᵥ y) = dotProduct x ((Aᵀ * A) *ᵥ y) := by
  calc
    dotProduct (A *ᵥ x) (A *ᵥ y)
        = dotProduct (x ᵥ* Aᵀ) (A *ᵥ y) := by rw [mulVec_eq_vecMul_transpose]
    _ = dotProduct x (Aᵀ *ᵥ (A *ᵥ y)) := (Matrix.dotProduct_mulVec x Aᵀ (A *ᵥ y)).symm
    _ = dotProduct x ((Aᵀ * A) *ᵥ y) := by rw [Matrix.mulVec_mulVec]

private lemma orth_mulVec_dotProduct {r : ℕ} {Q : Matrix (Fin r) (Fin r) ℝ}
    (hQ : Qᵀ * Q = 1) (x y : Fin r → ℝ) :
    dotProduct (Q *ᵥ x) (Q *ᵥ y) = dotProduct x y := by
  rw [dotProduct_mulVec_left, hQ, Matrix.one_mulVec]

private lemma orth_vecMul_dotProduct {r : ℕ} {Q : Matrix (Fin r) (Fin r) ℝ}
    (hQ : Q * Qᵀ = 1) (x y : Fin r → ℝ) :
    dotProduct (x ᵥ* Q) (y ᵥ* Q) = dotProduct x y := by
  have h1 : x ᵥ* Q = Qᵀ *ᵥ x := (Matrix.mulVec_transpose Q x).symm
  have h2 : y ᵥ* Q = Qᵀ *ᵥ y := (Matrix.mulVec_transpose Q y).symm
  rw [h1, h2]
  have hQt : (Qᵀ)ᵀ * Qᵀ = 1 := by simpa [Matrix.transpose_transpose] using hQ
  exact orth_mulVec_dotProduct hQt x y

private lemma dotProduct_self_eq_zero_iff {r : ℕ} (x : Fin r → ℝ) :
    dotProduct x x = 0 ↔ x = 0 := by
  constructor
  · intro h
    ext i
    have hnn : ∀ j ∈ (Finset.univ : Finset (Fin r)), 0 ≤ x j * x j :=
      fun j _ => mul_self_nonneg (x j)
    have hi : x i * x i = 0 := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hi
  · intro h
    simp [h]

private lemma mat_mul_transpose_eq_zero_iff {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    A * Aᵀ = 0 ↔ A = 0 := by
  constructor
  · intro h
    ext i j
    have hdiag : (A * Aᵀ) i i = 0 := by rw [h]; rfl
    have hsum : ∑ k : Fin n, A i k * A i k = 0 := by
      simpa [Matrix.mul_apply, Matrix.transpose_apply] using hdiag
    have hnn : ∀ k ∈ (Finset.univ : Finset (Fin n)), 0 ≤ A i k * A i k :=
      fun k _ => mul_self_nonneg (A i k)
    have hj : A i j * A i j = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hsum j (Finset.mem_univ j)
    exact mul_self_eq_zero.mp hj
  · intro h
    simp [h]

private lemma transpose_mul_self_posSemidef {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    (Aᵀ * A).PosSemidef := by
  have hH : (Aᵀ * A).IsHermitian := by
    rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]
    simp [Matrix.transpose_mul]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hH fun x => ?_
  simp only [star_trivial]
  have h1 : dotProduct x ((Aᵀ * A) *ᵥ x) = dotProduct (A *ᵥ x) (A *ᵥ x) :=
    (dotProduct_mulVec_left A x x).symm
  rw [h1]
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg _

private lemma mul_transpose_self_posSemidef {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    (A * Aᵀ).PosSemidef := by
  simpa [Matrix.transpose_transpose] using transpose_mul_self_posSemidef Aᵀ

private lemma frobSq_eq_trace_transpose_mul {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobSq A = Matrix.trace (Aᵀ * A) := by
  unfold frobSq
  rw [Matrix.trace]
  simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

private lemma frobSq_eq_trace_mul_transpose {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobSq A = Matrix.trace (A * Aᵀ) := by
  rw [frobSq_eq_trace_transpose_mul, Matrix.trace_mul_comm]

private lemma frobSq_mul_transpose_eq_frobSq_transpose_mul {m n : ℕ}
    (A : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A * Aᵀ) = frobSq (Aᵀ * A) := by
  rw [frobSq_eq_trace_mul_transpose, frobSq_eq_trace_mul_transpose]
  simp only [Matrix.transpose_mul, Matrix.transpose_transpose]
  calc
    Matrix.trace (A * Aᵀ * (A * Aᵀ))
        = Matrix.trace (A * (Aᵀ * A * Aᵀ)) := by simp only [Matrix.mul_assoc]
    _ = Matrix.trace ((Aᵀ * A * Aᵀ) * A) := Matrix.trace_mul_comm _ _
    _ = Matrix.trace (Aᵀ * A * (Aᵀ * A)) := by simp only [Matrix.mul_assoc]

private lemma herm_unitary_mul_transpose {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) :
    (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ = 1 := by
  have h := Matrix.mem_unitaryGroup_iff.mp hK.eigenvectorUnitary.2
  simpa [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial] using h

private lemma herm_unitary_transpose_mul {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) :
    (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) = 1 := by
  have h := Matrix.mem_unitaryGroup_iff'.mp hK.eigenvectorUnitary.2
  simpa [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial] using h

private lemma herm_spectral_decomp {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) :
    K = (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) *
      Matrix.diagonal hK.eigenvalues *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ := by
  have h := hK.spectral_theorem
  simpa [Unitary.conjStarAlgAut_apply, Matrix.star_eq_conjTranspose,
    Matrix.conjTranspose_eq_transpose_of_trivial, RCLike.ofReal_real_eq_id] using h

private lemma herm_eigenCol_mulVec {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (m : Fin N) :
    K *ᵥ eigenCol hK m = hK.eigenvalues m • eigenCol hK m := by
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hUtU : Uᵀ * U = 1 := herm_unitary_transpose_mul hK
  have hdecomp : K = U * Matrix.diagonal hK.eigenvalues * Uᵀ := herm_spectral_decomp hK
  have hcol : eigenCol hK m = U *ᵥ Pi.single m (1 : ℝ) := by
    ext i
    simp [eigenCol, U, Matrix.mulVec_single]
  rw [hcol]
  conv_lhs => rw [hdecomp]
  rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
  have h1 : Uᵀ *ᵥ (U *ᵥ Pi.single m (1 : ℝ)) = Pi.single m (1 : ℝ) := by
    rw [Matrix.mulVec_mulVec, hUtU, Matrix.one_mulVec]
  rw [h1]
  have h2 : Matrix.diagonal hK.eigenvalues *ᵥ Pi.single m (1 : ℝ) =
      hK.eigenvalues m • Pi.single m (1 : ℝ) := by
    ext j
    by_cases hjm : j = m
    · subst hjm; simp [Matrix.mulVec_diagonal]
    · simp [Matrix.mulVec_diagonal, Pi.single_eq_of_ne hjm]
  rw [h2, Matrix.mulVec_smul]

private lemma herm_eigenCol_dot {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (i j : Fin N) :
    dotProduct (eigenCol hK i) (eigenCol hK j) = if i = j then 1 else 0 := by
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hUtU : Uᵀ * U = 1 := herm_unitary_transpose_mul hK
  have h := congrFun (congrFun hUtU i) j
  simpa [eigenCol, U, dotProduct, Matrix.mul_apply, Matrix.transpose_apply,
    Matrix.one_apply] using h

private lemma psd_eigenvalues_nonneg {N : ℕ} {M : Matrix (Fin N) (Fin N) ℝ}
    (hPSD : M.PosSemidef) (m : Fin N) :
    0 ≤ hPSD.isHermitian.eigenvalues m := by
  have hq := hPSD.dotProduct_mulVec_nonneg (eigenCol hPSD.isHermitian m)
  rw [herm_eigenCol_mulVec hPSD.isHermitian m, dotProduct_smul, smul_eq_mul] at hq
  have hnorm : dotProduct (eigenCol hPSD.isHermitian m) (eigenCol hPSD.isHermitian m) = 1 := by
    simpa using herm_eigenCol_dot hPSD.isHermitian m m
  simpa [star_trivial, hnorm] using hq

private lemma rank_transpose_mul_self {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    Matrix.rank (Aᵀ * A) = Matrix.rank A := by
  have hker : LinearMap.ker (Matrix.mulVecLin (Aᵀ * A)) = LinearMap.ker (Matrix.mulVecLin A) := by
    ext x
    simp only [LinearMap.mem_ker, Matrix.mulVecLin_apply]
    constructor
    · intro h
      have hdot : dotProduct (A *ᵥ x) (A *ᵥ x) = 0 := by
        rw [dotProduct_mulVec_left, h, dotProduct_zero]
      exact (dotProduct_self_eq_zero_iff (A *ᵥ x)).mp hdot
    · intro h
      rw [← Matrix.mulVec_mulVec, h, Matrix.mulVec_zero]
  have hr1 := LinearMap.finrank_range_add_finrank_ker (Matrix.mulVecLin (Aᵀ * A))
  have hr2 := LinearMap.finrank_range_add_finrank_ker (Matrix.mulVecLin A)
  rw [hker] at hr1
  unfold Matrix.rank
  omega

private lemma rank_diagonal_eq_card_ne_zero {n : ℕ} (d : Fin n → ℝ) :
    Matrix.rank (Matrix.diagonal d) = (Finset.univ.filter (fun i : Fin n => d i ≠ 0)).card := by
  classical
  let e : LinearMap.ker (Matrix.mulVecLin (Matrix.diagonal d)) ≃ₗ[ℝ]
      ({i : Fin n // d i = 0} → ℝ) :=
    { toFun := fun x i => x.1 i.1
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl
      invFun := fun y =>
        ⟨fun i => if h : d i = 0 then y ⟨i, h⟩ else 0, by
          rw [LinearMap.mem_ker, Matrix.mulVecLin_apply]
          ext i
          by_cases h : d i = 0
          · simp [Matrix.mulVec_diagonal, h]
          · simp [Matrix.mulVec_diagonal, h]⟩
      left_inv := fun x => by
        ext i
        by_cases h : d i = 0
        · simp [h]
        · have hx : d i * x.1 i = 0 := by
            have hmem : (Matrix.diagonal d *ᵥ x.1) i = 0 := congrFun x.2 i
            simpa [Matrix.mulVec_diagonal] using hmem
          have hxi : x.1 i = 0 := (mul_eq_zero.mp hx).resolve_left h
          simp [h, hxi]
      right_inv := fun y => by
        ext ⟨i, hi⟩
        simp [hi] }
  have hker : Module.finrank ℝ (LinearMap.ker (Matrix.mulVecLin (Matrix.diagonal d))) =
      (Finset.univ.filter (fun i : Fin n => d i = 0)).card := by
    rw [LinearEquiv.finrank_eq e, Module.finrank_pi, Fintype.card_subtype]
  have htot := LinearMap.finrank_range_add_finrank_ker (Matrix.mulVecLin (Matrix.diagonal d))
  have hfin : Module.finrank ℝ (Fin n → ℝ) = n := by simp
  have hpart : (Finset.univ.filter (fun i : Fin n => d i = 0)).card +
      (Finset.univ.filter (fun i : Fin n => d i ≠ 0)).card = n := by
    have h := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset (Fin n)))
      (p := fun i : Fin n => d i = 0)
    simpa [Finset.card_univ, Fintype.card_fin] using h
  unfold Matrix.rank
  omega

private lemma rank_herm_eq_card_eigenvalues_ne_zero {n : ℕ} {M : Matrix (Fin n) (Fin n) ℝ}
    (hM : M.IsHermitian) :
    Matrix.rank M = (Finset.univ.filter (fun i : Fin n => hM.eigenvalues i ≠ 0)).card := by
  set U : Matrix (Fin n) (Fin n) ℝ := (hM.eigenvectorUnitary : Matrix (Fin n) (Fin n) ℝ)
  have hUUt : U * Uᵀ = 1 := herm_unitary_mul_transpose hM
  have hUtU : Uᵀ * U = 1 := herm_unitary_transpose_mul hM
  have hdecomp : M = U * Matrix.diagonal hM.eigenvalues * Uᵀ := herm_spectral_decomp hM
  let eU : (Fin n → ℝ) ≃ₗ[ℝ] (Fin n → ℝ) :=
    { toLinearMap := U.mulVecLin
      invFun := Uᵀ.mulVecLin
      left_inv := fun x => by
        change Uᵀ *ᵥ (U *ᵥ x) = x
        rw [Matrix.mulVec_mulVec, hUtU, Matrix.one_mulVec]
      right_inv := fun x => by
        change U *ᵥ (Uᵀ *ᵥ x) = x
        rw [Matrix.mulVec_mulVec, hUUt, Matrix.one_mulVec] }
  have hcomp : M.mulVecLin =
      (eU.toLinearMap.comp (Matrix.diagonal hM.eigenvalues).mulVecLin).comp eU.symm.toLinearMap := by
    apply LinearMap.ext
    intro x
    ext i
    change (M *ᵥ x) i = (U *ᵥ (Matrix.diagonal hM.eigenvalues *ᵥ (Uᵀ *ᵥ x))) i
    conv_lhs => rw [hdecomp]
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
  have hrange : LinearMap.range M.mulVecLin =
      Submodule.map eU.toLinearMap (LinearMap.range (Matrix.diagonal hM.eigenvalues).mulVecLin) := by
    rw [hcomp, LinearMap.range_comp]
    have hsurj : LinearMap.range eU.symm.toLinearMap = ⊤ := eU.symm.range
    rw [hsurj, Submodule.map_top, LinearMap.range_comp]
  have hrank : Matrix.rank M = Matrix.rank (Matrix.diagonal hM.eigenvalues) := by
    unfold Matrix.rank
    rw [hrange]
    exact LinearEquiv.finrank_map_eq eU _
  rw [hrank, rank_diagonal_eq_card_ne_zero]

private lemma exists_compactSVD_rank {m n : ℕ} (H : Matrix (Fin m) (Fin n) ℝ) :
    ∃ r : ℕ, r = Matrix.rank H ∧ Nonempty (CompactSVD H r) := by
  classical
  set M : Matrix (Fin n) (Fin n) ℝ := Hᵀ * H
  have hPSD : M.PosSemidef := transpose_mul_self_posSemidef H
  have hM : M.IsHermitian := hPSD.isHermitian
  set Ueig : Matrix (Fin n) (Fin n) ℝ := (hM.eigenvectorUnitary : Matrix (Fin n) (Fin n) ℝ)
  have hUUt : Ueig * Ueigᵀ = 1 := herm_unitary_mul_transpose hM
  have hUtU : Ueigᵀ * Ueig = 1 := herm_unitary_transpose_mul hM
  have hdecompM : M = Ueig * Matrix.diagonal hM.eigenvalues * Ueigᵀ := herm_spectral_decomp hM
  set S : Finset (Fin n) := Finset.univ.filter (fun j : Fin n => hM.eigenvalues j ≠ 0)
  set r : ℕ := S.card
  have hr_eq : r = Matrix.rank H := by
    rw [← rank_transpose_mul_self H]
    exact (rank_herm_eq_card_eigenvalues_ne_zero hM).symm
  let e : Fin r ≃ {j : Fin n // j ∈ S} :=
    (Fintype.equivFinOfCardEq (Fintype.card_coe S)).symm
  have hlam_pos : ∀ k : Fin r, 0 < hM.eigenvalues (e k).1 := by
    intro k
    have hnn : 0 ≤ hM.eigenvalues (e k).1 := psd_eigenvalues_nonneg hPSD (e k).1
    have hne : hM.eigenvalues (e k).1 ≠ 0 := (Finset.mem_filter.mp (e k).2).2
    exact lt_of_le_of_ne hnn hne.symm
  let σ : Fin r → ℝ := fun k => Real.sqrt (hM.eigenvalues (e k).1)
  have hσ_pos : ∀ k : Fin r, 0 < σ k := fun k => Real.sqrt_pos.mpr (hlam_pos k)
  let V : Matrix (Fin n) (Fin r) ℝ := Matrix.of fun j k => Ueig j (e k).1
  let U : Matrix (Fin m) (Fin r) ℝ := H * V * Matrix.diagonal (fun k => (σ k)⁻¹)
  have hV_orth : Vᵀ * V = 1 := by
    ext k₁ k₂
    have h := congrFun (congrFun hUtU (e k₁).1) (e k₂).1
    have hiff : (e k₁).1 = (e k₂).1 ↔ k₁ = k₂ := by
      constructor
      · intro hval; exact e.injective (Subtype.ext hval)
      · intro hk; rw [hk]
    simpa [V, Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply, hiff] using h
  have hVtMV : Vᵀ * M * V = Matrix.diagonal (fun k => (σ k) ^ 2) := by
    ext k₁ k₂
    have hdiagM : Ueigᵀ * M * Ueig = Matrix.diagonal hM.eigenvalues := by
      conv_lhs => rw [hdecompM]
      calc
        Ueigᵀ * (Ueig * Matrix.diagonal hM.eigenvalues * Ueigᵀ) * Ueig
            = (Ueigᵀ * Ueig) * Matrix.diagonal hM.eigenvalues * (Ueigᵀ * Ueig) := by
                simp only [Matrix.mul_assoc]
        _ = Matrix.diagonal hM.eigenvalues := by rw [hUtU, Matrix.one_mul, Matrix.mul_one]
    have hEntry : (Vᵀ * M * V) k₁ k₂ = (Ueigᵀ * M * Ueig) (e k₁).1 (e k₂).1 := by
      simp [V, Matrix.mul_apply, Matrix.transpose_apply]
    rw [hEntry, hdiagM]
    by_cases hk : k₁ = k₂
    · subst hk
      have hsq : (σ k₁) ^ 2 = hM.eigenvalues (e k₁).1 :=
        Real.sq_sqrt (le_of_lt (hlam_pos k₁))
      simp [Matrix.diagonal, hsq]
    · have hne : (e k₁).1 ≠ (e k₂).1 := fun hval => hk (e.injective (Subtype.ext hval))
      simp [Matrix.diagonal, hk, hne]
  have hU_orth : Uᵀ * U = 1 := by
    have hUt : Uᵀ = Matrix.diagonal (fun k => (σ k)⁻¹) * Vᵀ * Hᵀ := by
      simp [U, Matrix.transpose_mul, Matrix.mul_assoc]
    calc
      Uᵀ * U = Matrix.diagonal (fun k => (σ k)⁻¹) * (Vᵀ * M * V) *
          Matrix.diagonal (fun k => (σ k)⁻¹) := by
            rw [hUt]
            simp only [U, M, Matrix.mul_assoc]
      _ = Matrix.diagonal (fun k => (σ k)⁻¹) * Matrix.diagonal (fun k => (σ k) ^ 2) *
          Matrix.diagonal (fun k => (σ k)⁻¹) := by rw [hVtMV]
      _ = 1 := by
            rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_mul_diagonal]
            ext k₁ k₂
            by_cases hk : k₁ = k₂
            · subst hk
              have hne : σ k₁ ≠ 0 := ne_of_gt (hσ_pos k₁)
              simp only [Matrix.diagonal_apply_eq, Matrix.one_apply_eq]
              field_simp [hne]
            · simp [hk]
  have hdecomp : U * Matrix.diagonal σ * Vᵀ = H := by
    have hinv : Matrix.diagonal (fun k => (σ k)⁻¹) * Matrix.diagonal σ = 1 := by
      rw [Matrix.diagonal_mul_diagonal]
      ext k₁ k₂
      by_cases hk : k₁ = k₂
      · subst hk
        have hne : σ k₁ ≠ 0 := ne_of_gt (hσ_pos k₁)
        simp [hne]
      · simp [hk]
    have hred : U * Matrix.diagonal σ * Vᵀ = H * (V * Vᵀ) := by
      calc
        U * Matrix.diagonal σ * Vᵀ
            = H * V * (Matrix.diagonal (fun k => (σ k)⁻¹) * Matrix.diagonal σ) * Vᵀ := by
                simp only [U, Matrix.mul_assoc]
        _ = H * (V * Vᵀ) := by rw [hinv, Matrix.mul_one, Matrix.mul_assoc]
    rw [hred]
    have hmul : H * (V * Vᵀ) * Ueig = H * Ueig := by
      ext i j
      have hVtU : ∀ k : Fin r, (Vᵀ * Ueig) k j = if (e k).1 = j then 1 else 0 := by
        intro k
        have h := congrFun (congrFun hUtU (e k).1) j
        simpa [V, Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply] using h
      have hVVtU : ∀ a : Fin n, (V * Vᵀ * Ueig) a j = if j ∈ S then Ueig a j else 0 := by
        intro a
        rw [Matrix.mul_assoc, Matrix.mul_apply]
        simp_rw [hVtU]
        by_cases hj : j ∈ S
        · let k₀ : Fin r := e.symm ⟨j, hj⟩
          have hk₀ : (e k₀).1 = j := by simp [k₀]
          rw [Finset.sum_eq_single k₀]
          · simp [V, hk₀, hj]
          · intro k _ hkne
            have hne : (e k).1 ≠ j := by
              intro heq
              apply hkne
              exact e.injective (Subtype.ext (heq.trans hk₀.symm))
            simp [hne]
          · intro habs; exact absurd (Finset.mem_univ k₀) habs
        · simp only [hj, ↓reduceIte]
          refine Finset.sum_eq_zero fun k _ => ?_
          have hne : (e k).1 ≠ j := fun heq => hj (heq ▸ (e k).2)
          simp [hne]
      calc
        (H * (V * Vᵀ) * Ueig) i j = (H * (V * Vᵀ * Ueig)) i j := by rw [Matrix.mul_assoc]
        _ = ∑ a : Fin n, H i a * (if j ∈ S then Ueig a j else 0) := by
              simp only [Matrix.mul_apply, hVVtU]
        _ = (H * Ueig) i j := by
              by_cases hj : j ∈ S
              · simp [hj, Matrix.mul_apply]
              · simp only [hj, ↓reduceIte, mul_zero, Finset.sum_const_zero]
                have hlam0 : hM.eigenvalues j = 0 := by
                  by_contra hne
                  exact hj (Finset.mem_filter.mpr ⟨Finset.mem_univ j, hne⟩)
                have hzero : H *ᵥ eigenCol hM j = 0 := by
                  apply (dotProduct_self_eq_zero_iff _).mp
                  calc
                    dotProduct (H *ᵥ eigenCol hM j) (H *ᵥ eigenCol hM j)
                        = dotProduct (eigenCol hM j) (M *ᵥ eigenCol hM j) :=
                            dotProduct_mulVec_left H (eigenCol hM j) (eigenCol hM j)
                    _ = hM.eigenvalues j * dotProduct (eigenCol hM j) (eigenCol hM j) := by
                            rw [herm_eigenCol_mulVec hM j, dotProduct_smul, smul_eq_mul]
                    _ = 0 := by rw [hlam0, zero_mul]
                have hi := congrFun hzero i
                simpa [Matrix.mul_apply, Matrix.mulVec, dotProduct, eigenCol, Ueig] using hi.symm
    calc
      H * (V * Vᵀ) = H * (V * Vᵀ) * (Ueig * Ueigᵀ) := by rw [hUUt, Matrix.mul_one]
      _ = (H * (V * Vᵀ) * Ueig) * Ueigᵀ := by simp only [Matrix.mul_assoc]
      _ = (H * Ueig) * Ueigᵀ := by rw [hmul]
      _ = H * (Ueig * Ueigᵀ) := by simp only [Matrix.mul_assoc]
      _ = H := by rw [hUUt, Matrix.mul_one]
  exact ⟨r, hr_eq, ⟨⟨U, V, σ, hσ_pos, hU_orth, hV_orth, hdecomp⟩⟩⟩

private lemma rectJW_isHermitian {m n : ℕ} (H : Matrix (Fin m) (Fin n) ℝ) :
    (rectJW H).IsHermitian := by
  rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]
  ext i j
  simp only [rectJW, Matrix.transpose_apply, Matrix.reindex_apply, Matrix.submatrix_apply]
  cases finSumFinEquiv.symm i <;> cases finSumFinEquiv.symm j <;> simp

private lemma bipartiteCoupling_symm {m n : ℕ} (H : Fin m → Fin n → NNReal) (i j : Fin (m + n)) :
    bipartiteCoupling H i j = bipartiteCoupling H j i := by
  unfold bipartiteCoupling
  cases finSumFinEquiv.symm i <;> cases finSumFinEquiv.symm j <;> rfl

private lemma bipartiteCoupling_eq_rectJW {m n : ℕ} (H : Fin m → Fin n → NNReal)
    (i j : Fin (m + n)) :
    Spine.Kr (bipartiteCoupling H) i j = rectJW (Matrix.of fun u v => (H u v : ℝ)) i j := by
  unfold Spine.Kr bipartiteCoupling rectJW
  simp only [Matrix.reindex_apply, Matrix.submatrix_apply]
  cases finSumFinEquiv.symm i <;> cases finSumFinEquiv.symm j <;> simp

private lemma spectralMatrix_mulVec_eigenCol {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (f : Fin N → ℝ) (m : Fin N) :
    spectralMatrix hK f *ᵥ eigenCol hK m = f m • eigenCol hK m := by
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hUtU : Uᵀ * U = 1 := herm_unitary_transpose_mul hK
  have hcol : eigenCol hK m = U *ᵥ Pi.single m (1 : ℝ) := by
    ext i; simp [eigenCol, U, Matrix.mulVec_single]
  unfold spectralMatrix
  rw [hcol, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
  have h1 : Uᵀ *ᵥ (U *ᵥ Pi.single m (1 : ℝ)) = Pi.single m (1 : ℝ) := by
    rw [Matrix.mulVec_mulVec, hUtU, Matrix.one_mulVec]
  rw [h1]
  have h2 : Matrix.diagonal f *ᵥ Pi.single m (1 : ℝ) = f m • Pi.single m (1 : ℝ) := by
    ext j
    by_cases hjm : j = m
    · subst hjm; simp [Matrix.mulVec_diagonal]
    · simp [Matrix.mulVec_diagonal, Pi.single_eq_of_ne hjm]
  rw [h2, Matrix.mulVec_smul]

private lemma eq_of_mulVec_eigenCol_eq {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) {A B : Matrix (Fin N) (Fin N) ℝ}
    (h : ∀ m : Fin N, A *ᵥ eigenCol hK m = B *ᵥ eigenCol hK m) :
    A = B := by
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hUUt : U * Uᵀ = 1 := herm_unitary_mul_transpose hK
  have hAU : A * U = B * U := by
    ext i m
    have hm := congrFun (h m) i
    simpa [Matrix.mul_apply, Matrix.mulVec, dotProduct, eigenCol, U] using hm
  calc
    A = A * (U * Uᵀ) := by rw [hUUt, Matrix.mul_one]
    _ = (A * U) * Uᵀ := by rw [Matrix.mul_assoc]
    _ = (B * U) * Uᵀ := by rw [hAU]
    _ = B * (U * Uᵀ) := by rw [Matrix.mul_assoc]
    _ = B := by rw [hUUt, Matrix.mul_one]

private lemma balancedStacked_mul_transpose_blocks {m n r : ℕ}
    {H : Matrix (Fin m) (Fin n) ℝ} (svd : CompactSVD H r) :
    balancedStackedFactor svd * (balancedStackedFactor svd)ᵀ =
      Matrix.reindex finSumFinEquiv finSumFinEquiv
        (Matrix.fromBlocks
          (svd.U * Matrix.diagonal svd.σ * svd.Uᵀ)
          H
          Hᵀ
          (svd.V * Matrix.diagonal svd.σ * svd.Vᵀ)) := by
  have hdiag : ∀ (a : Fin r), Real.sqrt (svd.σ a) * Real.sqrt (svd.σ a) = svd.σ a :=
    fun a => Real.mul_self_sqrt (le_of_lt (svd.σ_pos a))
  have hPP : balancedPastFactor svd * (balancedPastFactor svd)ᵀ =
      svd.U * Matrix.diagonal svd.σ * svd.Uᵀ := by
    unfold balancedPastFactor
    rw [Matrix.transpose_mul, Matrix.diagonal_transpose]
    calc
      svd.U * Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) *
          (Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * svd.Uᵀ)
          = svd.U * (Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) *
              Matrix.diagonal (fun k => Real.sqrt (svd.σ k))) * svd.Uᵀ := by
                simp only [Matrix.mul_assoc]
      _ = svd.U * Matrix.diagonal svd.σ * svd.Uᵀ := by
            rw [Matrix.diagonal_mul_diagonal]
            congr 3; funext a; exact hdiag a
  have hFF : balancedFutureFactor svd * (balancedFutureFactor svd)ᵀ =
      svd.V * Matrix.diagonal svd.σ * svd.Vᵀ := by
    unfold balancedFutureFactor
    rw [Matrix.transpose_mul, Matrix.diagonal_transpose]
    calc
      svd.V * Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) *
          (Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * svd.Vᵀ)
          = svd.V * (Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) *
              Matrix.diagonal (fun k => Real.sqrt (svd.σ k))) * svd.Vᵀ := by
                simp only [Matrix.mul_assoc]
      _ = svd.V * Matrix.diagonal svd.σ * svd.Vᵀ := by
            rw [Matrix.diagonal_mul_diagonal]
            congr 3; funext a; exact hdiag a
  have hPF : balancedPastFactor svd * (balancedFutureFactor svd)ᵀ = H := by
    unfold balancedPastFactor balancedFutureFactor
    rw [Matrix.transpose_mul, Matrix.diagonal_transpose]
    calc
      svd.U * Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) *
          (Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * svd.Vᵀ)
          = svd.U * (Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) *
              Matrix.diagonal (fun k => Real.sqrt (svd.σ k))) * svd.Vᵀ := by
                simp only [Matrix.mul_assoc]
      _ = svd.U * Matrix.diagonal svd.σ * svd.Vᵀ := by
            rw [Matrix.diagonal_mul_diagonal]
            congr 3; funext a; exact hdiag a
      _ = H := svd.decomp
  have hFP : balancedFutureFactor svd * (balancedPastFactor svd)ᵀ = Hᵀ := by
    conv_rhs => rw [← hPF]
    rw [Matrix.transpose_mul, Matrix.transpose_transpose]
  ext i j
  simp only [Matrix.mul_apply, Matrix.transpose_apply, balancedStackedFactor, Matrix.of_apply,
    Matrix.reindex_apply, Matrix.submatrix_apply]
  cases hi : finSumFinEquiv.symm i with
  | inl u =>
    cases hj : finSumFinEquiv.symm j with
    | inl u' =>
      simpa [Matrix.mul_apply, Matrix.transpose_apply] using congrFun (congrFun hPP u) u'
    | inr v' =>
      simpa [Matrix.mul_apply, Matrix.transpose_apply] using congrFun (congrFun hPF u) v'
  | inr v =>
    cases hj : finSumFinEquiv.symm j with
    | inl u' =>
      simpa [Matrix.mul_apply, Matrix.transpose_apply] using congrFun (congrFun hFP v) u'
    | inr v' =>
      simpa [Matrix.mul_apply, Matrix.transpose_apply] using congrFun (congrFun hFF v) v'

private lemma half_balanced_mulVec_of_jw_eigen {m n r : ℕ}
    {H : Matrix (Fin m) (Fin n) ℝ} (svd : CompactSVD H r)
    {μ : ℝ} {v : Fin (m + n) → ℝ} (hv : rectJW H *ᵥ v = μ • v) :
    ((1 / 2 : ℝ) • (balancedStackedFactor svd * (balancedStackedFactor svd)ᵀ)) *ᵥ v =
      max μ 0 • v := by
  let x : Fin m → ℝ := fun u => v (finSumFinEquiv (Sum.inl u))
  let y : Fin n → ℝ := fun w => v (finSumFinEquiv (Sum.inr w))
  have hHy : H *ᵥ y = μ • x := by
    ext u
    have hu := congrFun hv (finSumFinEquiv (Sum.inl u))
    have hsum : (rectJW H *ᵥ v) (finSumFinEquiv (Sum.inl u)) = (H *ᵥ y) u := by
      simp only [rectJW, Matrix.mulVec, dotProduct, Matrix.reindex_apply, Matrix.submatrix_apply]
      rw [← Equiv.sum_comp finSumFinEquiv]
      simp [Fintype.sum_sum_type, y]
    rw [hsum] at hu
    simpa [x] using hu
  have hHtx : Hᵀ *ᵥ x = μ • y := by
    ext w
    have hw := congrFun hv (finSumFinEquiv (Sum.inr w))
    have hsum : (rectJW H *ᵥ v) (finSumFinEquiv (Sum.inr w)) = (Hᵀ *ᵥ x) w := by
      simp only [rectJW, Matrix.mulVec, dotProduct, Matrix.reindex_apply, Matrix.submatrix_apply]
      rw [← Equiv.sum_comp finSumFinEquiv]
      simp [Fintype.sum_sum_type, x]
    rw [hsum] at hw
    simpa [y] using hw
  have hUx : (svd.U * Matrix.diagonal svd.σ * svd.Uᵀ) *ᵥ x = |μ| • x := by
    by_cases hμ : μ = 0
    · subst hμ
      simp only [zero_smul, abs_zero] at hHtx ⊢
      have hVHx : svd.Vᵀ *ᵥ (Hᵀ *ᵥ x) = 0 := by rw [hHtx, Matrix.mulVec_zero]
      have hUtx : svd.Uᵀ *ᵥ x = 0 := by
        have h1 : svd.Vᵀ * Hᵀ = Matrix.diagonal svd.σ * svd.Uᵀ := by
          have hHt : Hᵀ = svd.V * Matrix.diagonal svd.σ * svd.Uᵀ := by
            have := congrArg Matrix.transpose svd.decomp.symm
            simpa [Matrix.transpose_mul, Matrix.diagonal_transpose, Matrix.mul_assoc] using this
          calc
            svd.Vᵀ * Hᵀ = svd.Vᵀ * (svd.V * Matrix.diagonal svd.σ * svd.Uᵀ) := by rw [hHt]
            _ = (svd.Vᵀ * svd.V) * Matrix.diagonal svd.σ * svd.Uᵀ := by
                  simp only [Matrix.mul_assoc]
            _ = Matrix.diagonal svd.σ * svd.Uᵀ := by rw [svd.V_orth, Matrix.one_mul]
        rw [Matrix.mulVec_mulVec, h1] at hVHx
        ext k
        have hk := congrFun hVHx k
        rw [← Matrix.mulVec_mulVec, Matrix.mulVec_diagonal] at hk
        exact (mul_eq_zero.mp hk).resolve_left (ne_of_gt (svd.σ_pos k))
      rw [← Matrix.mulVec_mulVec, hUtx, Matrix.mulVec_zero]
    · have hx_span : svd.U *ᵥ (svd.Uᵀ *ᵥ x) = x := by
        have hx_eq : x = svd.U *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Vᵀ *ᵥ y))) := by
          have h1 : x = μ⁻¹ • (H *ᵥ y) := by rw [hHy, smul_smul, inv_mul_cancel₀ hμ, one_smul]
          calc
            x = μ⁻¹ • (H *ᵥ y) := h1
            _ = μ⁻¹ • ((svd.U * Matrix.diagonal svd.σ * svd.Vᵀ) *ᵥ y) := by rw [svd.decomp]
            _ = svd.U *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Vᵀ *ᵥ y))) := by
                  rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.mulVec_smul]
        calc
          svd.U *ᵥ (svd.Uᵀ *ᵥ x)
              = svd.U *ᵥ (svd.Uᵀ *ᵥ (svd.U *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Vᵀ *ᵥ y))))) := by
                  conv_lhs => arg 2; arg 2; rw [hx_eq]
          _ = svd.U *ᵥ ((svd.Uᵀ * svd.U) *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Vᵀ *ᵥ y)))) := by
                  congr 1; rw [Matrix.mulVec_mulVec]
          _ = svd.U *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Vᵀ *ᵥ y))) := by
                  rw [svd.U_orth, Matrix.one_mulVec]
          _ = x := hx_eq.symm
      have hHHt : H * Hᵀ = svd.U * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Uᵀ := by
        have hHt : Hᵀ = svd.V * Matrix.diagonal svd.σ * svd.Uᵀ := by
          have := congrArg Matrix.transpose svd.decomp.symm
          simpa [Matrix.transpose_mul, Matrix.diagonal_transpose, Matrix.mul_assoc] using this
        calc
          H * Hᵀ = (svd.U * Matrix.diagonal svd.σ * svd.Vᵀ) *
              (svd.V * Matrix.diagonal svd.σ * svd.Uᵀ) := by
                rw [hHt, svd.decomp]
          _ = svd.U * Matrix.diagonal svd.σ * (svd.Vᵀ * svd.V) * Matrix.diagonal svd.σ * svd.Uᵀ := by
                  simp only [Matrix.mul_assoc]
          _ = svd.U * (Matrix.diagonal svd.σ * Matrix.diagonal svd.σ) * svd.Uᵀ := by
                rw [svd.V_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
          _ = svd.U * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Uᵀ := by
                rw [Matrix.diagonal_mul_diagonal]
                congr 3; funext k; ring
      have hHHtx : (H * Hᵀ) *ᵥ x = (μ ^ 2) • x := by
        rw [← Matrix.mulVec_mulVec, hHtx, Matrix.mulVec_smul, hHy, smul_smul, sq]
      have hcoord : ∀ k : Fin r, svd.σ k * (svd.Uᵀ *ᵥ x) k = |μ| * (svd.Uᵀ *ᵥ x) k := by
        intro k
        have h1 : svd.Uᵀ *ᵥ ((H * Hᵀ) *ᵥ x) = (μ ^ 2) • (svd.Uᵀ *ᵥ x) := by
          rw [hHHtx, Matrix.mulVec_smul]
        have h2 : svd.Uᵀ *ᵥ ((H * Hᵀ) *ᵥ x) =
            Matrix.diagonal (fun j => (svd.σ j) ^ 2) *ᵥ (svd.Uᵀ *ᵥ x) := by
          calc
            svd.Uᵀ *ᵥ ((H * Hᵀ) *ᵥ x)
                = (svd.Uᵀ * (H * Hᵀ)) *ᵥ x := Matrix.mulVec_mulVec x svd.Uᵀ (H * Hᵀ)
            _ = (svd.Uᵀ * (svd.U * Matrix.diagonal (fun j => (svd.σ j) ^ 2) * svd.Uᵀ)) *ᵥ x := by
                  rw [hHHt]
            _ = ((svd.Uᵀ * svd.U) * Matrix.diagonal (fun j => (svd.σ j) ^ 2) * svd.Uᵀ) *ᵥ x := by
                  simp only [Matrix.mul_assoc]
            _ = (Matrix.diagonal (fun j => (svd.σ j) ^ 2) * svd.Uᵀ) *ᵥ x := by
                  rw [svd.U_orth, Matrix.one_mul]
            _ = Matrix.diagonal (fun j => (svd.σ j) ^ 2) *ᵥ (svd.Uᵀ *ᵥ x) :=
                  (Matrix.mulVec_mulVec x _ svd.Uᵀ).symm
        have hk := congrFun (h2.symm.trans h1) k
        simp only [Matrix.mulVec_diagonal, Pi.smul_apply, smul_eq_mul] at hk
        by_cases hc : (svd.Uᵀ *ᵥ x) k = 0
        · simp [hc]
        · have hsq : (svd.σ k) ^ 2 = |μ| ^ 2 := by
            rw [sq_abs]
            exact mul_right_cancel₀ hc hk
          have hpos : svd.σ k = |μ| := by
            have h1' : 0 ≤ svd.σ k := le_of_lt (svd.σ_pos k)
            have h2' : 0 ≤ |μ| := abs_nonneg μ
            nlinarith
          rw [hpos]
      have hdiag_eq : Matrix.diagonal svd.σ *ᵥ (svd.Uᵀ *ᵥ x) = |μ| • (svd.Uᵀ *ᵥ x) := by
        ext k
        simpa [Matrix.mulVec_diagonal] using hcoord k
      rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hdiag_eq, Matrix.mulVec_smul, hx_span]
  have hVy : (svd.V * Matrix.diagonal svd.σ * svd.Vᵀ) *ᵥ y = |μ| • y := by
    by_cases hμ : μ = 0
    · subst hμ
      simp only [zero_smul, abs_zero] at hHy ⊢
      have hUHy : svd.Uᵀ *ᵥ (H *ᵥ y) = 0 := by rw [hHy, Matrix.mulVec_zero]
      have hVty : svd.Vᵀ *ᵥ y = 0 := by
        have h1 : svd.Uᵀ * H = Matrix.diagonal svd.σ * svd.Vᵀ := by
          calc
            svd.Uᵀ * H = svd.Uᵀ * (svd.U * Matrix.diagonal svd.σ * svd.Vᵀ) := by rw [svd.decomp]
            _ = (svd.Uᵀ * svd.U) * Matrix.diagonal svd.σ * svd.Vᵀ := by
                    simp only [Matrix.mul_assoc]
            _ = Matrix.diagonal svd.σ * svd.Vᵀ := by rw [svd.U_orth, Matrix.one_mul]
        rw [Matrix.mulVec_mulVec, h1] at hUHy
        ext k
        have hk := congrFun hUHy k
        rw [← Matrix.mulVec_mulVec, Matrix.mulVec_diagonal] at hk
        exact (mul_eq_zero.mp hk).resolve_left (ne_of_gt (svd.σ_pos k))
      rw [← Matrix.mulVec_mulVec, hVty, Matrix.mulVec_zero]
    · have hHt : Hᵀ = svd.V * Matrix.diagonal svd.σ * svd.Uᵀ := by
        have := congrArg Matrix.transpose svd.decomp.symm
        simpa [Matrix.transpose_mul, Matrix.diagonal_transpose, Matrix.mul_assoc] using this
      have hy_span : svd.V *ᵥ (svd.Vᵀ *ᵥ y) = y := by
        have hy_eq : y = svd.V *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Uᵀ *ᵥ x))) := by
          have h1 : y = μ⁻¹ • (Hᵀ *ᵥ x) := by rw [hHtx, smul_smul, inv_mul_cancel₀ hμ, one_smul]
          calc
            y = μ⁻¹ • (Hᵀ *ᵥ x) := h1
            _ = μ⁻¹ • ((svd.V * Matrix.diagonal svd.σ * svd.Uᵀ) *ᵥ x) := by rw [hHt]
            _ = svd.V *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Uᵀ *ᵥ x))) := by
                  rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.mulVec_smul]
        calc
          svd.V *ᵥ (svd.Vᵀ *ᵥ y)
              = svd.V *ᵥ (svd.Vᵀ *ᵥ (svd.V *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Uᵀ *ᵥ x))))) := by
                  conv_lhs => arg 2; arg 2; rw [hy_eq]
          _ = svd.V *ᵥ ((svd.Vᵀ * svd.V) *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Uᵀ *ᵥ x)))) := by
                  congr 1; rw [Matrix.mulVec_mulVec]
          _ = svd.V *ᵥ (μ⁻¹ • (Matrix.diagonal svd.σ *ᵥ (svd.Uᵀ *ᵥ x))) := by
                  rw [svd.V_orth, Matrix.one_mulVec]
          _ = y := hy_eq.symm
      have hHtH : Hᵀ * H = svd.V * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Vᵀ := by
        calc
          Hᵀ * H = (svd.V * Matrix.diagonal svd.σ * svd.Uᵀ) *
              (svd.U * Matrix.diagonal svd.σ * svd.Vᵀ) := by rw [hHt, svd.decomp]
          _ = svd.V * Matrix.diagonal svd.σ * (svd.Uᵀ * svd.U) * Matrix.diagonal svd.σ * svd.Vᵀ := by
                  simp only [Matrix.mul_assoc]
          _ = svd.V * (Matrix.diagonal svd.σ * Matrix.diagonal svd.σ) * svd.Vᵀ := by
                rw [svd.U_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
          _ = svd.V * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Vᵀ := by
                rw [Matrix.diagonal_mul_diagonal]
                congr 3; funext k; ring
      have hHtHy : (Hᵀ * H) *ᵥ y = (μ ^ 2) • y := by
        rw [← Matrix.mulVec_mulVec, hHy, Matrix.mulVec_smul, hHtx, smul_smul, sq]
      have hcoord : ∀ k : Fin r, svd.σ k * (svd.Vᵀ *ᵥ y) k = |μ| * (svd.Vᵀ *ᵥ y) k := by
        intro k
        have h1 : svd.Vᵀ *ᵥ ((Hᵀ * H) *ᵥ y) = (μ ^ 2) • (svd.Vᵀ *ᵥ y) := by
          rw [hHtHy, Matrix.mulVec_smul]
        have h2 : svd.Vᵀ *ᵥ ((Hᵀ * H) *ᵥ y) =
            Matrix.diagonal (fun j => (svd.σ j) ^ 2) *ᵥ (svd.Vᵀ *ᵥ y) := by
          calc
            svd.Vᵀ *ᵥ ((Hᵀ * H) *ᵥ y)
                = (svd.Vᵀ * (Hᵀ * H)) *ᵥ y := Matrix.mulVec_mulVec y svd.Vᵀ (Hᵀ * H)
            _ = (svd.Vᵀ * (svd.V * Matrix.diagonal (fun j => (svd.σ j) ^ 2) * svd.Vᵀ)) *ᵥ y := by
                  rw [hHtH]
            _ = ((svd.Vᵀ * svd.V) * Matrix.diagonal (fun j => (svd.σ j) ^ 2) * svd.Vᵀ) *ᵥ y := by
                  simp only [Matrix.mul_assoc]
            _ = (Matrix.diagonal (fun j => (svd.σ j) ^ 2) * svd.Vᵀ) *ᵥ y := by
                  rw [svd.V_orth, Matrix.one_mul]
            _ = Matrix.diagonal (fun j => (svd.σ j) ^ 2) *ᵥ (svd.Vᵀ *ᵥ y) :=
                  (Matrix.mulVec_mulVec y _ svd.Vᵀ).symm
        have hk := congrFun (h2.symm.trans h1) k
        simp only [Matrix.mulVec_diagonal, Pi.smul_apply, smul_eq_mul] at hk
        by_cases hc : (svd.Vᵀ *ᵥ y) k = 0
        · simp [hc]
        · have hsq : (svd.σ k) ^ 2 = |μ| ^ 2 := by
            rw [sq_abs]
            exact mul_right_cancel₀ hc hk
          have hpos : svd.σ k = |μ| := by
            have h1' : 0 ≤ svd.σ k := le_of_lt (svd.σ_pos k)
            have h2' : 0 ≤ |μ| := abs_nonneg μ
            nlinarith
          rw [hpos]
      have hdiag_eq : Matrix.diagonal svd.σ *ᵥ (svd.Vᵀ *ᵥ y) = |μ| • (svd.Vᵀ *ᵥ y) := by
        ext k
        simpa [Matrix.mulVec_diagonal] using hcoord k
      rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hdiag_eq, Matrix.mulVec_smul, hy_span]
  have hmax : (1 / 2 : ℝ) * (|μ| + μ) = max μ 0 := by
    by_cases h : 0 ≤ μ
    · rw [abs_of_nonneg h, max_eq_left h]; ring
    · have hlt : μ < 0 := lt_of_not_ge h
      rw [abs_of_neg hlt, max_eq_right (le_of_lt hlt)]; ring
  ext i
  rw [Matrix.smul_mulVec, balancedStacked_mul_transpose_blocks svd]
  simp only [Pi.smul_apply, smul_eq_mul, Matrix.mulVec, dotProduct,
    Matrix.reindex_apply, Matrix.submatrix_apply]
  rw [← Equiv.sum_comp finSumFinEquiv]
  cases hi : finSumFinEquiv.symm i with
  | inl u =>
    have hvi : v i = x u := by
      have hi' : finSumFinEquiv (Sum.inl u) = i := by
        rw [← hi]; exact finSumFinEquiv.apply_symm_apply i
      exact congrArg v hi'.symm
    simp only [Fintype.sum_sum_type, Equiv.symm_apply_apply,
      Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂]
    have hL : ∑ u' : Fin m, (svd.U * Matrix.diagonal svd.σ * svd.Uᵀ) u u' * x u' = |μ| * x u := by
      simpa [Matrix.mulVec, dotProduct] using congrFun hUx u
    have hR : ∑ w' : Fin n, H u w' * y w' = μ * x u := by
      simpa [Matrix.mulVec, dotProduct] using congrFun hHy u
    change (1 / 2 : ℝ) * ((∑ u' : Fin m, (svd.U * Matrix.diagonal svd.σ * svd.Uᵀ) u u' * x u') +
      ∑ w' : Fin n, H u w' * y w') = max μ 0 * v i
    rw [hL, hR, hvi, ← add_mul, ← mul_assoc, hmax]
  | inr w =>
    have hvi : v i = y w := by
      have hi' : finSumFinEquiv (Sum.inr w) = i := by
        rw [← hi]; exact finSumFinEquiv.apply_symm_apply i
      exact congrArg v hi'.symm
    simp only [Fintype.sum_sum_type, Equiv.symm_apply_apply,
      Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂]
    have hL : ∑ u' : Fin m, Hᵀ w u' * x u' = μ * y w := by
      simpa [Matrix.mulVec, dotProduct] using congrFun hHtx w
    have hR : ∑ w' : Fin n, (svd.V * Matrix.diagonal svd.σ * svd.Vᵀ) w w' * y w' = |μ| * y w := by
      simpa [Matrix.mulVec, dotProduct] using congrFun hVy w
    change (1 / 2 : ℝ) * ((∑ u' : Fin m, Hᵀ w u' * x u') +
      ∑ w' : Fin n, (svd.V * Matrix.diagonal svd.σ * svd.Vᵀ) w w' * y w') = max μ 0 * v i
    rw [hL, hR, hvi, add_comm (μ * y w), ← add_mul, ← mul_assoc, hmax]

private lemma balancedStacked_gram {m n r : ℕ}
    {H : Matrix (Fin m) (Fin n) ℝ} (svd : CompactSVD H r) :
    (balancedStackedFactor svd)ᵀ * balancedStackedFactor svd =
      Matrix.diagonal (fun k => 2 * svd.σ k) := by
  have hP : (balancedPastFactor svd)ᵀ * balancedPastFactor svd = Matrix.diagonal svd.σ := by
    unfold balancedPastFactor
    rw [Matrix.transpose_mul, Matrix.diagonal_transpose]
    calc
      Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * svd.Uᵀ *
          (svd.U * Matrix.diagonal (fun k => Real.sqrt (svd.σ k)))
          = Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * (svd.Uᵀ * svd.U) *
              Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) := by simp only [Matrix.mul_assoc]
      _ = Matrix.diagonal svd.σ := by
            rw [svd.U_orth, Matrix.mul_one, Matrix.diagonal_mul_diagonal]
            congr 1; funext a; exact Real.mul_self_sqrt (le_of_lt (svd.σ_pos a))
  have hF : (balancedFutureFactor svd)ᵀ * balancedFutureFactor svd = Matrix.diagonal svd.σ := by
    unfold balancedFutureFactor
    rw [Matrix.transpose_mul, Matrix.diagonal_transpose]
    calc
      Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * svd.Vᵀ *
          (svd.V * Matrix.diagonal (fun k => Real.sqrt (svd.σ k)))
          = Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) * (svd.Vᵀ * svd.V) *
              Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) := by simp only [Matrix.mul_assoc]
      _ = Matrix.diagonal svd.σ := by
            rw [svd.V_orth, Matrix.mul_one, Matrix.diagonal_mul_diagonal]
            congr 1; funext a; exact Real.mul_self_sqrt (le_of_lt (svd.σ_pos a))
  ext k₁ k₂
  rw [Matrix.mul_apply, ← Equiv.sum_comp finSumFinEquiv]
  simp only [Fintype.sum_sum_type, Matrix.transpose_apply, balancedStackedFactor, Matrix.of_apply,
    Equiv.symm_apply_apply]
  have h1 := congrFun (congrFun hP k₁) k₂
  have h2 := congrFun (congrFun hF k₁) k₂
  simp only [Matrix.mul_apply, Matrix.transpose_apply] at h1 h2
  rw [h1, h2]
  by_cases hk : k₁ = k₂
  · subst hk; simp [Matrix.diagonal]; ring
  · simp [Matrix.diagonal, hk]

private lemma exists_ambient_unitary_extending_submodule
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    (Wa Wb : Submodule ℂ E) (Rspan : Wa ≃ₗᵢ[ℂ] Wb) :
    ∃ R : E ≃ₗᵢ[ℂ] E, ∀ x : Wa, R x.1 = (Rspan x).1 := by
  classical
  have hdimW : Module.finrank ℂ Wa = Module.finrank ℂ Wb :=
    LinearEquiv.finrank_eq Rspan.toLinearEquiv
  have hdimOrth : Module.finrank ℂ Waᗮ = Module.finrank ℂ Wbᗮ := by
    have ha := Submodule.finrank_add_finrank_orthogonal Wa
    have hb := Submodule.finrank_add_finrank_orthogonal Wb
    omega
  have horth_ex : Nonempty (Waᗮ ≃ₗᵢ[ℂ] Wbᗮ) := by
    let ba := stdOrthonormalBasis ℂ Waᗮ
    let bb := stdOrthonormalBasis ℂ Wbᗮ
    exact ⟨ba.repr.trans ((LinearIsometryEquiv.piLpCongrLeft 2 ℂ ℂ (finCongr hdimOrth)).trans
      bb.repr.symm)⟩
  obtain ⟨Rorth⟩ := horth_ex
  have hsplit : ∀ (W : Submodule ℂ E) (x : E),
      (W.orthogonalProjection x : E) + (Wᗮ.orthogonalProjection x : E) = x := by
    intro W x
    have hsub : x - (W.orthogonalProjection x : E) ∈ Wᗮ :=
      Submodule.sub_starProjection_mem_orthogonal x
    have hmem : (W.orthogonalProjection x : E) ∈ Wᗮᗮ :=
      Submodule.le_orthogonal_orthogonal W (W.orthogonalProjection x).2
    have hdecomp : x = (W.orthogonalProjection x : E) + (x - (W.orthogonalProjection x : E)) := by
      abel
    have hproj : (Wᗮ.orthogonalProjection x : E) = x - (W.orthogonalProjection x : E) := by
      conv_lhs => rw [hdecomp]
      rw [map_add,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem,
        Submodule.orthogonalProjection_mem_subspace_eq_self ⟨x - (W.orthogonalProjection x : E), hsub⟩,
        zero_add]
    rw [hproj]
    abel
  let toFun : E → E := fun x =>
    (Rspan (Wa.orthogonalProjection x) : E) + (Rorth (Waᗮ.orthogonalProjection x) : E)
  let invFun : E → E := fun y =>
    (Rspan.symm (Wb.orthogonalProjection y) : E) + (Rorth.symm (Wbᗮ.orthogonalProjection y) : E)
  have hleft : ∀ x : E, invFun (toFun x) = x := by
    intro x
    dsimp only [toFun, invFun]
    set u := Rspan (Wa.orthogonalProjection x)
    set v := Rorth (Waᗮ.orthogonalProjection x)
    have hp1 : Wb.orthogonalProjection ((u : E) + (v : E)) = u := by
      rw [map_add, Submodule.orthogonalProjection_mem_subspace_eq_self,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero v.2, add_zero]
    have hp2 : Wbᗮ.orthogonalProjection ((u : E) + (v : E)) = v := by
      rw [map_add,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero
          (Submodule.le_orthogonal_orthogonal Wb u.2),
        Submodule.orthogonalProjection_mem_subspace_eq_self, zero_add]
    rw [hp1, hp2]
    simp only [u, v, LinearIsometryEquiv.symm_apply_apply]
    exact hsplit Wa x
  have hright : ∀ y : E, toFun (invFun y) = y := by
    intro y
    dsimp only [toFun, invFun]
    set u := Rspan.symm (Wb.orthogonalProjection y)
    set v := Rorth.symm (Wbᗮ.orthogonalProjection y)
    have hp1 : Wa.orthogonalProjection ((u : E) + (v : E)) = u := by
      rw [map_add, Submodule.orthogonalProjection_mem_subspace_eq_self,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero v.2, add_zero]
    have hp2 : Waᗮ.orthogonalProjection ((u : E) + (v : E)) = v := by
      rw [map_add,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero
          (Submodule.le_orthogonal_orthogonal Wa u.2),
        Submodule.orthogonalProjection_mem_subspace_eq_self, zero_add]
    rw [hp1, hp2]
    simp only [u, v, LinearIsometryEquiv.apply_symm_apply]
    exact hsplit Wb y
  have hnorm : ∀ x : E, ‖toFun x‖ = ‖x‖ := by
    intro x
    set u : Wa := Wa.orthogonalProjection x
    set v : Waᗮ := Waᗮ.orthogonalProjection x
    have hsq : ‖toFun x‖ ^ 2 = ‖x‖ ^ 2 := by
      change ‖(Rspan u : E) + (Rorth v : E)‖ ^ 2 = ‖x‖ ^ 2
      have horth_out : inner ℂ (Rspan u : E) (Rorth v : E) = 0 :=
        Submodule.inner_right_of_mem_orthogonal (Rspan u).2 (Rorth v).2
      have horth_in : inner ℂ (u : E) (v : E) = 0 :=
        Submodule.inner_right_of_mem_orthogonal u.2 v.2
      have h1 : ‖(Rspan u : E) + (Rorth v : E)‖ ^ 2 = ‖(Rspan u : E)‖ ^ 2 + ‖(Rorth v : E)‖ ^ 2 := by
        rw [norm_add_sq (𝕜 := ℂ), horth_out]
        simp
      have h2 : ‖x‖ ^ 2 = ‖(u : E)‖ ^ 2 + ‖(v : E)‖ ^ 2 := by
        conv_lhs => rw [← hsplit Wa x]
        change ‖(u : E) + (v : E)‖ ^ 2 = ‖(u : E)‖ ^ 2 + ‖(v : E)‖ ^ 2
        rw [norm_add_sq (𝕜 := ℂ), horth_in]
        simp
      have hn1 : ‖(Rspan u : E)‖ = ‖(u : E)‖ := Rspan.norm_map u
      have hn2 : ‖(Rorth v : E)‖ = ‖(v : E)‖ := Rorth.norm_map v
      rw [h1, hn1, hn2, h2]
    set a := ‖toFun x‖
    set b := ‖x‖
    have ha : 0 ≤ a := norm_nonneg _
    have hb : 0 ≤ b := norm_nonneg _
    nlinarith
  refine ⟨{
    toFun := toFun
    map_add' := fun x y => by
      dsimp only [toFun]
      simp only [map_add, Submodule.coe_add]
      abel
    map_smul' := fun c x => by
      dsimp only [toFun]
      simp only [map_smul, Submodule.coe_smul, RingHom.id_apply, smul_add]
    invFun := invFun
    left_inv := hleft
    right_inv := hright
    norm_map' := hnorm
  }, ?_⟩
  intro x
  change toFun x.1 = (Rspan x).1
  dsimp only [toFun]
  have hp1 : Wa.orthogonalProjection x.1 = x :=
    Submodule.orthogonalProjection_mem_subspace_eq_self x
  have hp2 : Waᗮ.orthogonalProjection x.1 = 0 :=
    Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero
      (Submodule.le_orthogonal_orthogonal Wa x.2)
  rw [hp1, hp2, map_zero, Submodule.coe_zero, add_zero]

private lemma complex_posSemidef_kraus {d E : ℕ}
    (K : Fin E → Matrix (Fin d) (Fin d) ℂ) {ρ : Matrix (Fin d) (Fin d) ℂ}
    (hρ : ρ.PosSemidef) :
    (krausChannel K ρ).PosSemidef := by
  have hH : (krausChannel K ρ).IsHermitian := by
    rw [Matrix.IsHermitian]
    unfold krausChannel
    rw [Matrix.conjTranspose_sum]
    refine Finset.sum_congr rfl fun μ _ => ?_
    simp [Matrix.conjTranspose_mul, hρ.isHermitian.eq, Matrix.mul_assoc]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hH fun x => ?_
  unfold krausChannel
  rw [Matrix.sum_mulVec, dotProduct_sum]
  refine Finset.sum_nonneg fun μ _ => ?_
  have hterm : star x ⬝ᵥ ((K μ * ρ * (K μ)ᴴ) *ᵥ x) =
      star ((K μ)ᴴ *ᵥ x) ⬝ᵥ (ρ *ᵥ ((K μ)ᴴ *ᵥ x)) := by
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
    congr 1
    ext i
    simp [Matrix.vecMul, Matrix.mulVec, dotProduct, Matrix.conjTranspose_apply, mul_comm]
  rw [hterm]
  exact hρ.dotProduct_mulVec_nonneg ((K μ)ᴴ *ᵥ x)

private lemma wordOp_append {α : Type*} {r : ℕ} (M : α → Matrix (Fin r) (Fin r) ℝ)
    (w₁ w₂ : List α) :
    wordOp M (w₁ ++ w₂) = wordOp M w₁ * wordOp M w₂ := by
  induction w₁ with
  | nil => simp [wordOp]
  | cons a w ih => simp [wordOp, ih, Matrix.mul_assoc]

private lemma wordOp_conj {α : Type*} {r : ℕ}
    (M : α → Matrix (Fin r) (Fin r) ℝ) (S T : Matrix (Fin r) (Fin r) ℝ)
    (hST : S * T = 1) (hTS : T * S = 1) (w : List α) :
    wordOp (fun a => S * M a * T) w = S * wordOp M w * T := by
  induction w with
  | nil => simp [wordOp, hST]
  | cons a w ih =>
    simp only [wordOp, ih]
    calc
      S * M a * T * (S * wordOp M w * T)
          = S * M a * (T * S) * wordOp M w * T := by simp only [Matrix.mul_assoc]
      _ = S * (M a * wordOp M w) * T := by rw [hTS, Matrix.mul_one]; simp only [Matrix.mul_assoc]

end PrivateHelpers

/-! ## Section 2 — Family A: Bipartite Mother Primitive, Jordan–Wielandt Balanced Realization & `p = 1/2` Coherence Capital -/

section FamilyA

/-- **Theorem A1 (`bipartite_mother_primitive_jordanWielandt_spine_bridge`, `root := .rooted`):**
Specializes Foundation's `Spine.energy`, `SpineSU2.su2Energy`, and `MotherPrimitive.motherEnergy`
to the bipartite Past ⊔ Future Jordan–Wielandt coupling graph `bipartiteCoupling H`:
1. At `U(1)` unit-amplitude phases `φ : Fin m → ℝ` (past) and `ψ : Fin n → ℝ` (future):
   `-Spine.energy (bipartiteCoupling H) (Spine.unitState (bipartitePhase φ ψ))` equals both
   `-motherEnergy (rectJW H) 1 (u1 phases)` and `2 * ∑ u, ∑ v, H u v * cos(φ u - ψ v)`.
2. At `SU(2)` unit-quaternion frames `qL : Fin m → ℍ` (past) and `qR : Fin n → ℍ` (future):
   `-SpineSU2.su2Energy (bipartiteCoupling H) (ofQuat (bipartiteQuat qL qR) ... 1)` equals both
   `-motherEnergy (rectJW H) 1 (toMatrixℂ ∘ bipartiteQuat qL qR)` and
   `2 * alignmentObservable (rectJW H) (bipartiteEmbed (quatCoords ∘ qL) (quatCoords ∘ qR))`. -/
theorem bipartite_mother_primitive_jordanWielandt_spine_bridge
    {m n : ℕ} (H : Fin m → Fin n → NNReal)
    (φ : Fin m → ℝ) (ψ : Fin n → ℝ)
    (qL : Fin m → ℍ) (qR : Fin n → ℍ)
    (hqL : ∀ u, ‖qL u‖ = 1)
    (hqR : ∀ v, ‖qR v‖ = 1) :
    let Hr : Matrix (Fin m) (Fin n) ℝ := Matrix.of fun u v => (H u v : ℝ)
    let hq : ∀ k : Fin (m + n), ‖bipartiteQuat qL qR k‖ = 1 := by
      intro k
      unfold bipartiteQuat
      cases finSumFinEquiv.symm k with
      | inl u => exact hqL u
      | inr v => exact hqR v
    (-Spine.energy (bipartiteCoupling H) (Spine.unitState (bipartitePhase φ ψ)) =
        -motherEnergy (fun i j => rectJW Hr i j)
          (fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)])
          (fun k => !![Complex.exp (((bipartitePhase φ ψ k : ℝ) : ℂ) * Complex.I)]) ∧
      -Spine.energy (bipartiteCoupling H) (Spine.unitState (bipartitePhase φ ψ)) =
        2 * ∑ u : Fin m, ∑ v : Fin n, (H u v : ℝ) * Real.cos (φ u - ψ v)) ∧
    (-SpineSU2.su2Energy (bipartiteCoupling H)
        (SpineSU2.ofQuat (bipartiteQuat qL qR) hq (fun _ => 1)) =
        -motherEnergy (fun i j => rectJW Hr i j) (fun _ _ => 1)
          (fun k => Quaternion.toMatrixℂ (bipartiteQuat qL qR k)) ∧
      -SpineSU2.su2Energy (bipartiteCoupling H)
        (SpineSU2.ofQuat (bipartiteQuat qL qR) hq (fun _ => 1)) =
        2 * alignmentObservable (rectJW Hr)
          (bipartiteEmbed (quatCoords ∘ qL) (quatCoords ∘ qR))) := by
  intro Hr hq
  have hKeq : (fun i j => Spine.Kr (bipartiteCoupling H) i j) = fun i j => rectJW Hr i j := by
    ext i j; exact bipartiteCoupling_eq_rectJW H i j
  constructor
  · -- Part 1: U(1) Spine.energy = MotherPrimitive.motherEnergy = 2 * ∑ H cos(φ - ψ)
    have hE_eq : Spine.energy (bipartiteCoupling H) (Spine.unitState (bipartitePhase φ ψ)) =
        motherEnergy (fun i j => rectJW Hr i j)
          (fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)])
          (fun k => !![Complex.exp (((bipartitePhase φ ψ k : ℝ) : ℂ) * Complex.I)]) := by
      let φE : EuclideanSpace ℝ (Fin (m + n)) := WithLp.toLp 2 (bipartitePhase φ ψ)
      have h1 : Spine.energy (bipartiteCoupling H) (Spine.unitState (bipartitePhase φ ψ)) =
          kuramotoEnergy (Spine.Kr (bipartiteCoupling H)) φE :=
        Spine.energy_unit_eq_kuramoto (bipartiteCoupling H) φE
      have h2 := motherEnergy_u1_eq_kuramoto (Spine.Kr (bipartiteCoupling H)) φE
      rw [h1, ← h2]
      simp only [motherEnergy, hKeq, φE]
    have hE_sum : -Spine.energy (bipartiteCoupling H) (Spine.unitState (bipartitePhase φ ψ)) =
        2 * ∑ u : Fin m, ∑ v : Fin n, (H u v : ℝ) * Real.cos (φ u - ψ v) := by
      unfold Spine.energy Spine.unitState
      rw [neg_neg]
      simp only [NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.cos_coe]
      rw [← Equiv.sum_comp finSumFinEquiv]
      simp_rw [← Equiv.sum_comp finSumFinEquiv]
      simp only [Fintype.sum_sum_type, bipartiteCoupling_eq_rectJW, rectJW,
        Matrix.reindex_apply, Matrix.submatrix_apply, Equiv.symm_apply_apply,
        Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂,
        Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂,
        Matrix.zero_apply, zero_mul, Finset.sum_const_zero, zero_add, add_zero,
        bipartitePhase, Sum.elim_inl, Sum.elim_inr, Matrix.transpose_apply, Matrix.of_apply]
      have hswap : ∑ v : Fin n, ∑ u : Fin m, (H u v : ℝ) * Real.cos (ψ v - φ u) =
          ∑ u : Fin m, ∑ v : Fin n, (H u v : ℝ) * Real.cos (φ u - ψ v) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ => ?_
        rw [← Real.cos_neg, neg_sub]
      rw [hswap]
      ring
    exact ⟨congrArg Neg.neg hE_eq, hE_sum⟩
  · -- Part 2: SU(2) SpineSU2.su2Energy = MotherPrimitive.motherEnergy = 2 * alignmentObservable
    have htr_re_swap : ∀ (A B : Matrix (Fin 2) (Fin 2) ℂ),
        (Matrix.trace (A * Bᴴ)).re = (Matrix.trace (Aᴴ * B)).re := by
      intro A B
      have hconj : (Matrix.trace (A * Bᴴ)).re = (Matrix.trace ((A * Bᴴ)ᴴ)).re := by
        rw [Matrix.trace_conjTranspose, RCLike.star_def, Complex.conj_re]
      rw [hconj, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
        Matrix.trace_mul_comm]
    have hsu2_moth :
        SpineSU2.su2Energy (bipartiteCoupling H)
          (SpineSU2.ofQuat (bipartiteQuat qL qR) hq (fun _ => 1)) =
        motherEnergy (fun i j => rectJW Hr i j) (fun _ _ => 1)
          (fun k => Quaternion.toMatrixℂ (bipartiteQuat qL qR k)) := by
      unfold SpineSU2.su2Energy SpineSU2.ofQuat motherEnergy
      congr 1
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [bipartiteCoupling_eq_rectJW]
      simp only [SpineSU2.SU2Oscillator.U, NNReal.coe_one, mul_one]
      change rectJW Hr i j * _ = rectJW Hr i j * _
      congr 1
      exact htr_re_swap _ _
    have hsu2_align :
        -SpineSU2.su2Energy (bipartiteCoupling H)
          (SpineSU2.ofQuat (bipartiteQuat qL qR) hq (fun _ => 1)) =
        2 * alignmentObservable (rectJW Hr)
          (bipartiteEmbed (quatCoords ∘ qL) (quatCoords ∘ qR)) := by
      have h_tr : ∀ p q : ℍ,
          (Matrix.trace ((Quaternion.toMatrixℂ p)ᴴ * Quaternion.toMatrixℂ q)).re =
            2 * dot (quatCoords p) (quatCoords q) := by
        intro p q
        have hdot : dot (quatCoords p) (quatCoords q) =
            p.re * q.re + p.imI * q.imI + p.imJ * q.imJ + p.imK * q.imK := by
          simp [dot, quatCoords, Fin.sum_univ_four]
        rw [hdot]
        simp [Quaternion.toMatrixℂ, Matrix.trace, Matrix.diag, Matrix.mul_apply,
          Matrix.conjTranspose_apply, Fin.sum_univ_two, Complex.mul_re, Complex.add_re]
        ring
      have hq_emb : ∀ k : Fin (m + n),
          quatCoords (bipartiteQuat qL qR k) =
            bipartiteEmbed (quatCoords ∘ qL) (quatCoords ∘ qR) k := by
        intro k
        unfold bipartiteQuat bipartiteEmbed
        cases finSumFinEquiv.symm k <;> rfl
      rw [hsu2_moth]
      unfold motherEnergy alignmentObservable frobInner gramMatrix
      rw [neg_neg, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp only [Matrix.mul_one, Matrix.of_apply]
      rw [h_tr, hq_emb i, hq_emb j]
      ring
    exact ⟨congrArg Neg.neg hsu2_moth, hsu2_align⟩

/-- **Theorem A2 (`bipartite_motherEnergy_diag_eq_alignmentObservable`, `root := .mathematics`):**
For EVERY rectangular matrix `H : Matrix (Fin m) (Fin n) ℝ` (arbitrary real entries) and arbitrary
ambient coordinate embeddings `X : Fin m → Fin D → ℝ` (past) and `Y : Fin n → Fin D → ℝ` (future),
the flat-ambient `MotherPrimitive.motherEnergy` on diagonal complex embeddings equals identically:
`-motherEnergy (rectJW H) 1 (diagComplex ∘ bipartiteEmbed X Y) =
  alignmentObservable (rectJW H) (bipartiteEmbed X Y) =
  2 * ∑ u, ∑ v, H u v * dot (X u) (Y v) =
  2 * Matrix.trace ((Matrix.of X)ᵀ * H * Matrix.of Y)`. -/
theorem bipartite_motherEnergy_diag_eq_alignmentObservable
    {m n D : ℕ} (H : Matrix (Fin m) (Fin n) ℝ)
    (X : Fin m → Fin D → ℝ) (Y : Fin n → Fin D → ℝ) :
    -motherEnergy (fun i j => rectJW H i j) (fun _ _ => 1)
        (fun k => diagComplex (bipartiteEmbed X Y k)) =
      alignmentObservable (rectJW H) (bipartiteEmbed X Y) ∧
    alignmentObservable (rectJW H) (bipartiteEmbed X Y) =
      2 * ∑ u : Fin m, ∑ v : Fin n, H u v * dot (X u) (Y v) ∧
    2 * ∑ u : Fin m, ∑ v : Fin n, H u v * dot (X u) (Y v) =
      2 * Matrix.trace ((Matrix.of X)ᵀ * H * Matrix.of Y) := by
  have hdiag_tr : ∀ x y : Fin D → ℝ,
      (Matrix.trace ((diagComplex x)ᴴ * 1 * diagComplex y)).re = dot x y := by
    intro x y
    unfold diagComplex dot
    rw [Matrix.mul_one, Matrix.diagonal_conjTranspose, Matrix.diagonal_mul_diagonal,
      Matrix.trace_diagonal, Complex.re_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    simp
  have h1 : -motherEnergy (fun i j => rectJW H i j) (fun _ _ => 1)
      (fun k => diagComplex (bipartiteEmbed X Y k)) =
      alignmentObservable (rectJW H) (bipartiteEmbed X Y) := by
    unfold motherEnergy alignmentObservable frobInner gramMatrix
    rw [neg_neg]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hdiag_tr, Matrix.of_apply]
  have h2 : alignmentObservable (rectJW H) (bipartiteEmbed X Y) =
      2 * ∑ u : Fin m, ∑ v : Fin n, H u v * dot (X u) (Y v) := by
    unfold alignmentObservable frobInner gramMatrix
    rw [← Equiv.sum_comp finSumFinEquiv]
    simp_rw [← Equiv.sum_comp finSumFinEquiv]
    simp only [Fintype.sum_sum_type, rectJW, Matrix.reindex_apply, Matrix.submatrix_apply,
      Equiv.symm_apply_apply, Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂,
      Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂, Matrix.zero_apply, zero_mul,
      Finset.sum_const_zero, zero_add, add_zero, Matrix.of_apply, bipartiteEmbed,
      Sum.elim_inl, Sum.elim_inr, Matrix.transpose_apply]
    have hswap : ∑ v : Fin n, ∑ u : Fin m, H u v * dot (Y v) (X u) =
        ∑ u : Fin m, ∑ v : Fin n, H u v * dot (X u) (Y v) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ => ?_
      have hsym : dot (Y v) (X u) = dot (X u) (Y v) := by
        unfold dot
        refine Finset.sum_congr rfl fun a _ => mul_comm _ _
      rw [hsym]
    rw [hswap]
    ring
  have h3 : 2 * ∑ u : Fin m, ∑ v : Fin n, H u v * dot (X u) (Y v) =
      2 * Matrix.trace ((Matrix.of X)ᵀ * H * Matrix.of Y) := by
    congr 1
    rw [Matrix.trace]
    simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply, Matrix.of_apply, dot]
    calc
      ∑ u : Fin m, ∑ v : Fin n, H u v * ∑ a : Fin D, X u a * Y v a
          = ∑ u : Fin m, ∑ v : Fin n, ∑ a : Fin D, H u v * (X u a * Y v a) := by
              refine Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ =>
                Finset.mul_sum ..
      _ = ∑ u : Fin m, ∑ a : Fin D, ∑ v : Fin n, H u v * (X u a * Y v a) := by
            refine Finset.sum_congr rfl fun u _ => Finset.sum_comm
      _ = ∑ a : Fin D, ∑ u : Fin m, ∑ v : Fin n, H u v * (X u a * Y v a) := Finset.sum_comm
      _ = ∑ a : Fin D, ∑ v : Fin n, (∑ u : Fin m, X u a * H u v) * Y v a := by
            refine Finset.sum_congr rfl fun a _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun v _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun u _ => by ring
  exact ⟨h1, h2, h3⟩

/-- **Theorem A3 (`jordanWielandt_coherenceCapital_half_recovers_balanced_factors`,
`root := .mathematics`):**
1. **Unconditional Compact SVD Existence:** Every finite real matrix `H : Matrix (Fin m) (Fin n) ℝ`
   admits a compact SVD `CompactSVD H r` with `r = Matrix.rank H`.
2. **Jordan–Wielandt Positive Part & Exact `p = 1/2` Coherence Capital Recovery:** For any
   `svd : CompactSVD H r` (`0 < r`, hence `0 < m + n`), letting `J := rectJW H`,
   `hJ := rectJW_isHermitian H`, and `W := balancedStackedFactor svd` (`[U Σ^{1/2}; V Σ^{1/2}]`):
   - `2 • diffusionNystromHalfGram hJ = W * Wᵀ`;
   - `diffusionNystromTrace hJ = ∑ k : Fin r, svd.σ k` and `0 < diffusionNystromTrace hJ`;
   - The `p = 1/2` Coherence Capital self-tuning fixed point
     `G_Nys := ((m + n : ℝ) / (2 * ∑ k, svd.σ k)) • (W * Wᵀ)` equals
     `((m + n : ℝ) / diffusionNystromTrace hJ) • diffusionNystromHalfGram hJ`, satisfies
     `G_Nys.PosSemidef`, `G_Nys.trace = (m + n : ℝ)`,
     `matrixSelfTuningGamma (1 / 2) J G_Nys = ∑ k, svd.σ k`, and uniquely globally minimizes
     `matrixNematicLoheEnergy J (matrixSelfTuningGamma (1 / 2) J G_Nys)` over the trace-`(m + n)`
     PSD spectrahedron `{G | G.PosSemidef ∧ G.trace = m + n}`;
   - **Exact Recovery Up to `O(r)`:** for any `W' : Matrix (Fin (m + n)) (Fin r) ℝ`,
     `W' * W'ᵀ = W * Wᵀ ↔ ∃ R : Matrix (Fin r) (Fin r) ℝ, Rᵀ * R = 1 ∧ R * Rᵀ = 1 ∧ W' = W * R`. -/
theorem jordanWielandt_coherenceCapital_half_recovers_balanced_factors
    {m n : ℕ} (H : Matrix (Fin m) (Fin n) ℝ) :
    (∃ r : ℕ, r = Matrix.rank H ∧ Nonempty (CompactSVD H r)) ∧
    (∀ {r : ℕ}, 0 < r → ∀ (svd : CompactSVD H r),
      let J := rectJW H
      let hJ : J.IsHermitian := rectJW_isHermitian H
      let W := balancedStackedFactor svd
      let S := ∑ k : Fin r, svd.σ k
      let G_Nys := (((m + n : ℕ) : ℝ) / (2 * S)) • (W * Wᵀ)
      (2 : ℝ) • diffusionNystromHalfGram hJ = W * Wᵀ ∧
      diffusionNystromTrace hJ = S ∧
      0 < S ∧
      G_Nys = (((m + n : ℕ) : ℝ) / diffusionNystromTrace hJ) • diffusionNystromHalfGram hJ ∧
      G_Nys.PosSemidef ∧
      G_Nys.trace = ((m + n : ℕ) : ℝ) ∧
      matrixSelfTuningGamma (1 / 2) J G_Nys = S ∧
      (∀ G : Matrix (Fin (m + n)) (Fin (m + n)) ℝ,
        G.PosSemidef → G.trace = ((m + n : ℕ) : ℝ) →
        matrixNematicLoheEnergy J (matrixSelfTuningGamma (1 / 2) J G_Nys) G_Nys ≤
          matrixNematicLoheEnergy J (matrixSelfTuningGamma (1 / 2) J G_Nys) G ∧
        (matrixNematicLoheEnergy J (matrixSelfTuningGamma (1 / 2) J G_Nys) G =
          matrixNematicLoheEnergy J (matrixSelfTuningGamma (1 / 2) J G_Nys) G_Nys ↔
          G = G_Nys)) ∧
      (∀ W' : Matrix (Fin (m + n)) (Fin r) ℝ,
        W' * W'ᵀ = W * Wᵀ ↔
          ∃ R : Matrix (Fin r) (Fin r) ℝ, Rᵀ * R = 1 ∧ R * Rᵀ = 1 ∧ W' = W * R)) := by
  refine ⟨exists_compactSVD_rank H, ?_⟩
  intro r hr svd J hJ W S G_Nys
  -- Step 1: 2 • diffusionNystromHalfGram hJ = W * Wᵀ
  have hhalf : diffusionNystromHalfGram hJ = (1 / 2 : ℝ) • (W * Wᵀ) := by
    apply eq_of_mulVec_eigenCol_eq hJ
    intro k
    rw [diffusionNystromHalfGram, spectralMatrix_mulVec_eigenCol hJ]
    exact (half_balanced_mulVec_of_jw_eigen svd (herm_eigenCol_mulVec hJ k)).symm
  have htwo : (2 : ℝ) • diffusionNystromHalfGram hJ = W * Wᵀ := by
    rw [hhalf, smul_smul]
    norm_num
  -- Step 2: diffusionNystromTrace hJ = ∑ k, svd.σ k > 0
  have htr_nys : Matrix.trace (diffusionNystromHalfGram hJ) = diffusionNystromTrace hJ := by
    unfold diffusionNystromHalfGram diffusionNystromTrace spectralMatrix
    set U := (hJ.eigenvectorUnitary : Matrix (Fin (m + n)) (Fin (m + n)) ℝ)
    calc
      Matrix.trace (U * Matrix.diagonal (fun k => max (hJ.eigenvalues k) 0) * Uᵀ)
          = Matrix.trace (Uᵀ * (U * Matrix.diagonal (fun k => max (hJ.eigenvalues k) 0))) :=
              Matrix.trace_mul_comm _ Uᵀ
      _ = Matrix.trace ((Uᵀ * U) * Matrix.diagonal (fun k => max (hJ.eigenvalues k) 0)) := by
              simp only [Matrix.mul_assoc]
      _ = ∑ k, max (hJ.eigenvalues k) 0 := by
              rw [herm_unitary_transpose_mul hJ, Matrix.one_mul, Matrix.trace_diagonal]
  have htr_W : Matrix.trace (W * Wᵀ) = 2 * S := by
    rw [Matrix.trace_mul_comm, balancedStacked_gram svd, Matrix.trace_diagonal, ← Finset.mul_sum]
  have htr_eq : diffusionNystromTrace hJ = S := by
    have h := congrArg Matrix.trace htwo
    rw [Matrix.trace_smul, smul_eq_mul, htr_nys, htr_W] at h
    linarith
  have hS_pos : 0 < S := by
    let k₀ : Fin r := ⟨0, hr⟩
    exact Finset.sum_pos (fun k _ => svd.σ_pos k) ⟨k₀, Finset.mem_univ k₀⟩
  -- Step 3: 0 < m + n (from 0 < r and U_orth)
  have hmn_pos : 0 < m + n := by
    by_contra h0
    have hm0 : m = 0 := by omega
    subst hm0
    have hU0 := congrFun (congrFun svd.U_orth ⟨0, hr⟩) ⟨0, hr⟩
    simp [Matrix.mul_apply] at hU0
  -- Step 4: Connect to coherenceCapital_PR_nystrom_selfTuning_fixedPoint
  have hG_eq : G_Nys = (((m + n : ℕ) : ℝ) / diffusionNystromTrace hJ) •
      diffusionNystromHalfGram hJ := by
    dsimp only [G_Nys]
    rw [htr_eq, hhalf, smul_smul]
    congr 1
    ring
  have hFP := coherenceCapital_PR_nystrom_selfTuning_fixedPoint hmn_pos hJ
    (htr_eq.symm ▸ hS_pos)
  have hPSD : G_Nys.PosSemidef := hG_eq.symm ▸ hFP.2.2.2.2.1
  have hTr : G_Nys.trace = ((m + n : ℕ) : ℝ) := hG_eq.symm ▸ hFP.2.2.2.2.2.1
  have hGamma : matrixSelfTuningGamma (1 / 2) J G_Nys = S := by
    rw [hG_eq, hFP.2.2.2.1, htr_eq]
  have hMin := hFP.2.2.2.2.2.2
  -- Step 5: Exact O(r) recovery W' W'ᵀ = W Wᵀ ↔ ∃ R ∈ O(r), W' = W R
  have horth_iff : ∀ W' : Matrix (Fin (m + n)) (Fin r) ℝ,
      W' * W'ᵀ = W * Wᵀ ↔
        ∃ R : Matrix (Fin r) (Fin r) ℝ, Rᵀ * R = 1 ∧ R * Rᵀ = 1 ∧ W' = W * R := by
    intro W'
    constructor
    · intro hWW'
      let Dinv : Matrix (Fin r) (Fin r) ℝ := Matrix.diagonal (fun k => (2 * svd.σ k)⁻¹)
      have hDinv_mul : Dinv * (Wᵀ * W) = 1 := by
        rw [balancedStacked_gram svd, Matrix.diagonal_mul_diagonal]
        ext a b
        by_cases hab : a = b
        · subst hab
          have hne : 2 * svd.σ a ≠ 0 := by linarith [svd.σ_pos a]
          simp only [Matrix.diagonal_apply_eq, Matrix.one_apply_eq]
          exact inv_mul_cancel₀ hne
        · simp [hab]
      have hmul_Dinv : (Wᵀ * W) * Dinv = 1 := mul_eq_one_comm.mp hDinv_mul
      let Proj : Matrix (Fin (m + n)) (Fin (m + n)) ℝ := W * Dinv * Wᵀ
      have hProjW : Proj * W = W := by
        calc
          Proj * W = W * (Dinv * (Wᵀ * W)) := by simp only [Proj, Matrix.mul_assoc]
          _ = W := by rw [hDinv_mul, Matrix.mul_one]
      have hres_zero : (1 - Proj) * W' = 0 := by
        apply (mat_mul_transpose_eq_zero_iff _).mp
        calc
          ((1 - Proj) * W') * ((1 - Proj) * W')ᵀ
              = (1 - Proj) * (W' * W'ᵀ) * (1 - Proj)ᵀ := by
                  rw [Matrix.transpose_mul]; simp only [Matrix.mul_assoc]
          _ = (1 - Proj) * (W * Wᵀ) * (1 - Proj)ᵀ := by rw [hWW']
          _ = ((1 - Proj) * W) * Wᵀ * (1 - Proj)ᵀ := by simp only [Matrix.mul_assoc]
          _ = 0 := by rw [Matrix.sub_mul, Matrix.one_mul, hProjW, sub_self,
                        Matrix.zero_mul, Matrix.zero_mul]
      let R : Matrix (Fin r) (Fin r) ℝ := Dinv * Wᵀ * W'
      have hWR : W' = W * R := by
        have h1 : W' - Proj * W' = 0 := by
          simpa [Matrix.sub_mul, Matrix.one_mul] using hres_zero
        have h2 : W' = Proj * W' := sub_eq_zero.mp h1
        simpa [Proj, R, Matrix.mul_assoc] using h2
      have hRRt : R * Rᵀ = 1 := by
        have h1 : W * (R * Rᵀ) * Wᵀ = W * Wᵀ := by
          rw [← Matrix.mul_assoc W R Rᵀ, Matrix.mul_assoc (W * R) Rᵀ Wᵀ,
            ← Matrix.transpose_mul W R, ← hWR, hWW']
        calc
          R * Rᵀ = (Dinv * (Wᵀ * W)) * (R * Rᵀ) * ((Wᵀ * W) * Dinv) := by
              rw [hDinv_mul, hmul_Dinv, Matrix.one_mul, Matrix.mul_one]
          _ = Dinv * Wᵀ * (W * (R * Rᵀ) * Wᵀ) * W * Dinv := by simp only [Matrix.mul_assoc]
          _ = Dinv * Wᵀ * (W * Wᵀ) * W * Dinv := by rw [h1]
          _ = (Dinv * (Wᵀ * W)) * ((Wᵀ * W) * Dinv) := by simp only [Matrix.mul_assoc]
          _ = 1 := by rw [hDinv_mul, hmul_Dinv, Matrix.one_mul]
      exact ⟨R, mul_eq_one_comm.mp hRRt, hRRt, hWR⟩
    · rintro ⟨R, _, hRRt, rfl⟩
      calc
        (W * R) * (W * R)ᵀ = W * (R * Rᵀ) * Wᵀ := by
            rw [Matrix.transpose_mul]; simp only [Matrix.mul_assoc]
        _ = W * Wᵀ := by rw [hRRt, Matrix.mul_one]
  refine ⟨htwo, htr_eq, hS_pos, hG_eq, hPSD, hTr, hGamma, ?_, horth_iff⟩
  intro G hGPSD hGtr
  rw [hG_eq]
  exact hMin G hGPSD hGtr

/-- **Theorem A4 (`balanced_hankel_wfa_exact_reconstruction`, `root := .mathematics`):**
Under finite-rank linear realization exactness (`real : LinearRealization f r`, Hankel matrix `H`
having full rank `r` via `svd : CompactSVD H r`, and empty word `[]` present at past index `u₀`
and future index `v₀`), the balanced operators `A a := balancedShiftOp svd (shiftedHankel ... a)`
and balanced boundary vectors `α_bal := balancedPastFactor svd u₀`,
`ω_bal := balancedFutureFactor svd v₀` satisfy:
1. Exact invertibility/similarity to the latent realization:
   `∃ S T, S * T = 1 ∧ T * S = 1 ∧ ∀ a, A a = S * real.op a * T`;
2. Exact multi-step sequence reconstruction for EVERY word `w : List α`:
   `dotProduct α_bal (wordOp A w *ᵥ ω_bal) = f w`. -/
theorem balanced_hankel_wfa_exact_reconstruction
    {α : Type*} {m n r : ℕ} (f : List α → ℝ)
    (real : LinearRealization f r)
    (u_idx : Fin m → List α) (v_idx : Fin n → List α)
    (u₀ : Fin m) (v₀ : Fin n)
    (hu₀ : u_idx u₀ = []) (hv₀ : v_idx v₀ = [])
    (svd : CompactSVD (hankelMatrix f u_idx v_idx) r) :
    let A : α → Matrix (Fin r) (Fin r) ℝ :=
      fun a => balancedShiftOp svd (shiftedHankel f u_idx v_idx a)
    let α_bal : Fin r → ℝ := balancedPastFactor svd u₀
    let ω_bal : Fin r → ℝ := balancedFutureFactor svd v₀
    (∃ S T : Matrix (Fin r) (Fin r) ℝ,
      S * T = 1 ∧ T * S = 1 ∧ ∀ a : α, A a = S * real.op a * T) ∧
    (∀ w : List α, dotProduct α_bal (wordOp A w *ᵥ ω_bal) = f w) := by
  intro A α_bal ω_bal
  let P_raw : Matrix (Fin m) (Fin r) ℝ :=
    Matrix.of fun u j => (real.init ᵥ* wordOp real.op (u_idx u)) j
  let F_raw : Matrix (Fin n) (Fin r) ℝ :=
    Matrix.of fun v j => (wordOp real.op (v_idx v) *ᵥ real.final) j
  have hH_fact : hankelMatrix f u_idx v_idx = P_raw * F_rawᵀ := by
    ext u v
    simp only [hankelMatrix, P_raw, F_raw, Matrix.of_apply, Matrix.mul_apply,
      Matrix.transpose_apply]
    rw [real.eval (u_idx u ++ v_idx v), wordOp_append, ← Matrix.mulVec_mulVec,
      Matrix.dotProduct_mulVec]
    rfl
  have hHa_fact : ∀ a : α, shiftedHankel f u_idx v_idx a = P_raw * real.op a * F_rawᵀ := by
    intro a
    ext u v
    have hev : f (u_idx u ++ [a] ++ v_idx v) =
        dotProduct (real.init ᵥ* wordOp real.op (u_idx u))
          (real.op a *ᵥ (wordOp real.op (v_idx v) *ᵥ real.final)) := by
      rw [real.eval, wordOp_append, wordOp_append]
      simp only [wordOp, Matrix.mul_one]
      rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
    simp only [shiftedHankel, Matrix.of_apply, hev]
    have hmul : (P_raw * real.op a * F_rawᵀ) u v =
        dotProduct (P_raw u) (real.op a *ᵥ F_raw v) := by
      simp only [Matrix.mul_apply, Matrix.transpose_apply, Matrix.mulVec, dotProduct]
      calc
        ∑ x : Fin r, (∑ y : Fin r, P_raw u y * real.op a y x) * F_raw v x
            = ∑ x : Fin r, ∑ y : Fin r, P_raw u y * (real.op a y x * F_raw v x) := by
                refine Finset.sum_congr rfl fun x _ => ?_
                rw [Finset.sum_mul]
                refine Finset.sum_congr rfl fun y _ => by ring
        _ = ∑ y : Fin r, ∑ x : Fin r, P_raw u y * (real.op a y x * F_raw v x) := Finset.sum_comm
        _ = ∑ y : Fin r, P_raw u y * ∑ x : Fin r, real.op a y x * F_raw v x := by
              refine Finset.sum_congr rfl fun y _ => (Finset.mul_sum ..).symm
    rw [hmul]
    rfl
  let Dinv : Matrix (Fin r) (Fin r) ℝ := Matrix.diagonal (fun k => (Real.sqrt (svd.σ k))⁻¹)
  let S : Matrix (Fin r) (Fin r) ℝ := Dinv * svd.Uᵀ * P_raw
  let T : Matrix (Fin r) (Fin r) ℝ := F_rawᵀ * svd.V * Dinv
  have hD_prod : Matrix.diagonal svd.σ * Dinv = Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) := by
    rw [Matrix.diagonal_mul_diagonal]
    congr 1; funext a
    have hne : Real.sqrt (svd.σ a) ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (svd.σ_pos a))
    have hsq : Real.sqrt (svd.σ a) * Real.sqrt (svd.σ a) = svd.σ a :=
      Real.mul_self_sqrt (le_of_lt (svd.σ_pos a))
    calc
      svd.σ a * (Real.sqrt (svd.σ a))⁻¹
          = (Real.sqrt (svd.σ a) * Real.sqrt (svd.σ a)) * (Real.sqrt (svd.σ a))⁻¹ := by rw [hsq]
      _ = Real.sqrt (svd.σ a) := by field_simp [hne]
  have hST : S * T = 1 := by
    calc
      S * T = Dinv * svd.Uᵀ * (P_raw * F_rawᵀ) * svd.V * Dinv := by
          simp only [S, T, Matrix.mul_assoc]
      _ = Dinv * svd.Uᵀ * (svd.U * Matrix.diagonal svd.σ * svd.Vᵀ) * svd.V * Dinv := by
          rw [← hH_fact, svd.decomp]
      _ = Dinv * (svd.Uᵀ * svd.U) * Matrix.diagonal svd.σ * (svd.Vᵀ * svd.V) * Dinv := by
          simp only [Matrix.mul_assoc]
      _ = Dinv * (Matrix.diagonal svd.σ * Dinv) := by
          rw [svd.U_orth, svd.V_orth, Matrix.mul_one, Matrix.mul_one, Matrix.mul_assoc]
      _ = Dinv * Matrix.diagonal (fun k => Real.sqrt (svd.σ k)) := by rw [hD_prod]
      _ = 1 := by
          rw [Matrix.diagonal_mul_diagonal]
          ext a b
          by_cases hab : a = b
          · subst hab
            have hne : Real.sqrt (svd.σ a) ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (svd.σ_pos a))
            simp [hne]
          · simp [hab]
  have hTS : T * S = 1 := mul_eq_one_comm.mp hST
  have hAsim : ∀ a : α, A a = S * real.op a * T := by
    intro a
    dsimp only [A, balancedShiftOp]
    rw [hHa_fact a]
    simp only [S, T, Dinv, Matrix.mul_assoc]
  have hP_eq : balancedPastFactor svd = P_raw * T := by
    calc
      balancedPastFactor svd
          = svd.U * (Matrix.diagonal svd.σ * Dinv) := by rw [hD_prod]; rfl
      _ = svd.U * Matrix.diagonal svd.σ * (svd.Vᵀ * svd.V) * Dinv := by
            rw [svd.V_orth, Matrix.mul_one, Matrix.mul_assoc]
      _ = (svd.U * Matrix.diagonal svd.σ * svd.Vᵀ) * svd.V * Dinv := by
            simp only [Matrix.mul_assoc]
      _ = hankelMatrix f u_idx v_idx * svd.V * Dinv := by rw [svd.decomp]
      _ = (P_raw * F_rawᵀ) * svd.V * Dinv := by
            exact congrArg (fun M => M * svd.V * Dinv) hH_fact
      _ = P_raw * T := by simp only [T, Matrix.mul_assoc]
  have hF_eq : balancedFutureFactor svd = F_raw * Sᵀ := by
    have hHt : (hankelMatrix f u_idx v_idx)ᵀ = svd.V * Matrix.diagonal svd.σ * svd.Uᵀ := by
      have := congrArg Matrix.transpose svd.decomp.symm
      simpa [Matrix.transpose_mul, Matrix.diagonal_transpose, Matrix.mul_assoc] using this
    have hSt : Sᵀ = P_rawᵀ * svd.U * Dinv := by
      simp [S, Dinv, Matrix.transpose_mul, Matrix.mul_assoc]
    calc
      balancedFutureFactor svd
          = svd.V * (Matrix.diagonal svd.σ * Dinv) := by rw [hD_prod]; rfl
      _ = svd.V * Matrix.diagonal svd.σ * (svd.Uᵀ * svd.U) * Dinv := by
            rw [svd.U_orth, Matrix.mul_one, Matrix.mul_assoc]
      _ = (svd.V * Matrix.diagonal svd.σ * svd.Uᵀ) * svd.U * Dinv := by
            simp only [Matrix.mul_assoc]
      _ = (hankelMatrix f u_idx v_idx)ᵀ * svd.U * Dinv := by rw [← hHt]
      _ = (P_raw * F_rawᵀ)ᵀ * svd.U * Dinv := by
            exact congrArg (fun M => Mᵀ * svd.U * Dinv) hH_fact
      _ = F_raw * (P_rawᵀ * svd.U * Dinv) := by
            rw [Matrix.transpose_mul, Matrix.transpose_transpose]; simp only [Matrix.mul_assoc]
      _ = F_raw * Sᵀ := by rw [hSt]
  have hα_eq : α_bal = real.init ᵥ* T := by
    ext j
    have hP0 : P_raw u₀ = real.init := by
      ext k; simp [P_raw, hu₀, wordOp]
    have h1 := congrFun (congrFun hP_eq u₀) j
    simpa [α_bal, Matrix.mul_apply, Matrix.vecMul, dotProduct, hP0] using h1
  have hω_eq : ω_bal = S *ᵥ real.final := by
    ext j
    have hF0 : F_raw v₀ = real.final := by
      ext k; simp [F_raw, hv₀, wordOp]
    have h1 := congrFun (congrFun hF_eq v₀) j
    simpa [ω_bal, Matrix.mul_apply, Matrix.mulVec, dotProduct, Matrix.transpose_apply,
      hF0, mul_comm] using h1
  refine ⟨⟨S, T, hST, hTS, hAsim⟩, ?_⟩
  intro w
  have hword : wordOp A w = S * wordOp real.op w * T := by
    have hfun : A = fun a => S * real.op a * T := funext hAsim
    rw [hfun]
    exact wordOp_conj real.op S T hST hTS w
  rw [hα_eq, hω_eq, hword, real.eval w]
  calc
    dotProduct (real.init ᵥ* T) ((S * wordOp real.op w * T) *ᵥ (S *ᵥ real.final))
        = dotProduct real.init (T *ᵥ ((S * wordOp real.op w * T) *ᵥ (S *ᵥ real.final))) :=
            (Matrix.dotProduct_mulVec real.init T _).symm
    _ = dotProduct real.init (((T * S) * wordOp real.op w * (T * S)) *ᵥ real.final) := by
            simp only [Matrix.mulVec_mulVec, Matrix.mul_assoc]
    _ = dotProduct real.init (wordOp real.op w *ᵥ real.final) := by
            rw [hTS, Matrix.one_mul, Matrix.mul_one]

end FamilyA

/-! ## Section 3 — Family B: Open-System Mother Connection (Reset Obstruction, Polar Factorization,
    Between-Mind Gauge Intertwining & Stinespring/Kraus Dilation) -/

section FamilyB

/-- **Theorem B1 (`orthogonal_reset_obstruction_and_polar_factorization`, `root := .mathematics`):**
1. **Reversible-Rotation Reset Obstruction:** Every orthogonal matrix `Q : Matrix (Fin r) (Fin r) ℝ`
   (`Qᵀ * Q = 1`) preserves squared norm on both column and row action and is strictly injective
   (`x ᵥ* Q = y ᵥ* Q → x = y` and `Q *ᵥ x = Q *ᵥ y → x = y`), so no orthogonal operator can merge
   two distinct states into a shared reset state.
2. **Contractive Rank-Dropping Reset Witness:** On `r = 2`, `resetProj2 = !![1, 0; 0, 0]` merges
   distinct states `![1, 0] ≠ ![1, 1]` to `![1, 0]` while contracting every vector
   (`‖resetProj2 *ᵥ x‖² ≤ ‖x‖²`).
3. **Unconditional Real Polar Decomposition:** Every square real matrix `A : Matrix (Fin r) (Fin r) ℝ`
   factors as `A = Q * P` with orthogonal `Q` (`Qᵀ * Q = 1 ∧ Q * Qᵀ = 1`) and symmetric PSD `P`
   (`P.PosSemidef`). -/
theorem orthogonal_reset_obstruction_and_polar_factorization {r : ℕ} :
    (∀ (Q : Matrix (Fin r) (Fin r) ℝ), Qᵀ * Q = 1 →
      (∀ x : Fin r → ℝ, dotProduct (Q *ᵥ x) (Q *ᵥ x) = dotProduct x x) ∧
      (∀ x : Fin r → ℝ, dotProduct (x ᵥ* Q) (x ᵥ* Q) = dotProduct x x) ∧
      (∀ x y : Fin r → ℝ, Q *ᵥ x = Q *ᵥ y → x = y) ∧
      (∀ x y : Fin r → ℝ, x ᵥ* Q = y ᵥ* Q → x = y)) ∧
    ((![(1 : ℝ), 0] : Fin 2 → ℝ) ≠ ![1, 1] ∧
      resetProj2 *ᵥ ![(1 : ℝ), 0] = resetProj2 *ᵥ ![1, 1] ∧
      ∀ x : Fin 2 → ℝ,
        dotProduct (resetProj2 *ᵥ x) (resetProj2 *ᵥ x) ≤ dotProduct x x) ∧
    (∀ A : Matrix (Fin r) (Fin r) ℝ,
      ∃ Q P : Matrix (Fin r) (Fin r) ℝ,
        Qᵀ * Q = 1 ∧ Q * Qᵀ = 1 ∧ P.PosSemidef ∧ A = Q * P) := by
  refine ⟨?_, ?_, ?_⟩
  · intro Q hQtQ
    have hQQt : Q * Qᵀ = 1 := mul_eq_one_comm.mp hQtQ
    refine ⟨fun x => orth_mulVec_dotProduct hQtQ x x,
            fun x => orth_vecMul_dotProduct hQQt x x, ?_, ?_⟩
    · intro x y hxy
      calc
        x = (Qᵀ * Q) *ᵥ x := by rw [hQtQ, Matrix.one_mulVec]
        _ = Qᵀ *ᵥ (Q *ᵥ x) := (Matrix.mulVec_mulVec x Qᵀ Q).symm
        _ = Qᵀ *ᵥ (Q *ᵥ y) := by rw [hxy]
        _ = (Qᵀ * Q) *ᵥ y := Matrix.mulVec_mulVec y Qᵀ Q
        _ = y := by rw [hQtQ, Matrix.one_mulVec]
    · intro x y hxy
      calc
        x = x ᵥ* (Q * Qᵀ) := by rw [hQQt, Matrix.vecMul_one]
        _ = (x ᵥ* Q) ᵥ* Qᵀ := (Matrix.vecMul_vecMul x Q Qᵀ).symm
        _ = (y ᵥ* Q) ᵥ* Qᵀ := by rw [hxy]
        _ = y ᵥ* (Q * Qᵀ) := Matrix.vecMul_vecMul y Q Qᵀ
        _ = y := by rw [hQQt, Matrix.vecMul_one]
  · refine ⟨?_, ?_, ?_⟩
    · intro h
      have h1 := congrFun h 1
      norm_num at h1
    · ext i; fin_cases i <;> simp [resetProj2, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    · intro x
      simp only [resetProj2, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one]
      nlinarith [sq_nonneg (x 1)]
  · -- Unconditional real Polar Decomposition via CompactSVD + exists_ambient_isometry_extending_submodule
    intro A
    obtain ⟨k, _, ⟨svd⟩⟩ := exists_compactSVD_rank A
    let P : Matrix (Fin r) (Fin r) ℝ := svd.V * Matrix.diagonal svd.σ * svd.Vᵀ
    have hP_psd : P.PosSemidef := by
      let B : Matrix (Fin r) (Fin k) ℝ := svd.V * Matrix.diagonal (fun j => Real.sqrt (svd.σ j))
      have hBB : B * Bᵀ = P := by
        unfold B P
        rw [Matrix.transpose_mul, Matrix.diagonal_transpose]
        calc
          svd.V * Matrix.diagonal (fun j => Real.sqrt (svd.σ j)) *
              (Matrix.diagonal (fun j => Real.sqrt (svd.σ j)) * svd.Vᵀ)
              = svd.V * (Matrix.diagonal (fun j => Real.sqrt (svd.σ j)) *
                  Matrix.diagonal (fun j => Real.sqrt (svd.σ j))) * svd.Vᵀ := by
                    simp only [Matrix.mul_assoc]
          _ = svd.V * Matrix.diagonal svd.σ * svd.Vᵀ := by
                rw [Matrix.diagonal_mul_diagonal]
                congr 3; funext a; exact Real.mul_self_sqrt (le_of_lt (svd.σ_pos a))
      rw [← hBB]
      exact mul_transpose_self_posSemidef B
    let TV : EuclideanSpace ℝ (Fin k) →ₗᵢ[ℝ] EuclideanSpace ℝ (Fin r) :=
      { toLinearMap :=
          { toFun := fun x => WithLp.toLp 2 (svd.V *ᵥ x.ofLp)
            map_add' := fun x y => by ext i; simp [Matrix.mulVec_add]
            map_smul' := fun c x => by ext i; simp [Matrix.mulVec_smul] }
        norm_map' := fun x => by
          change ‖WithLp.toLp 2 (svd.V *ᵥ x.ofLp)‖ = ‖x‖
          have hsq : ‖WithLp.toLp 2 (svd.V *ᵥ x.ofLp)‖ ^ 2 = ‖x‖ ^ 2 := by
            rw [EuclideanSpace.norm_sq_eq, EuclideanSpace.norm_sq_eq]
            have hdot : dotProduct (svd.V *ᵥ x.ofLp) (svd.V *ᵥ x.ofLp) =
                dotProduct x.ofLp x.ofLp := by
              rw [dotProduct_mulVec_left, svd.V_orth, Matrix.one_mulVec]
            simpa [dotProduct, Real.norm_eq_abs, sq_abs, sq] using hdot
          nlinarith [norm_nonneg (WithLp.toLp 2 (svd.V *ᵥ x.ofLp)), norm_nonneg x] }
    let TU : EuclideanSpace ℝ (Fin k) →ₗᵢ[ℝ] EuclideanSpace ℝ (Fin r) :=
      { toLinearMap :=
          { toFun := fun x => WithLp.toLp 2 (svd.U *ᵥ x.ofLp)
            map_add' := fun x y => by ext i; simp [Matrix.mulVec_add]
            map_smul' := fun c x => by ext i; simp [Matrix.mulVec_smul] }
        norm_map' := fun x => by
          change ‖WithLp.toLp 2 (svd.U *ᵥ x.ofLp)‖ = ‖x‖
          have hsq : ‖WithLp.toLp 2 (svd.U *ᵥ x.ofLp)‖ ^ 2 = ‖x‖ ^ 2 := by
            rw [EuclideanSpace.norm_sq_eq, EuclideanSpace.norm_sq_eq]
            have hdot : dotProduct (svd.U *ᵥ x.ofLp) (svd.U *ᵥ x.ofLp) =
                dotProduct x.ofLp x.ofLp := by
              rw [dotProduct_mulVec_left, svd.U_orth, Matrix.one_mulVec]
            simpa [dotProduct, Real.norm_eq_abs, sq_abs, sq] using hdot
          nlinarith [norm_nonneg (WithLp.toLp 2 (svd.U *ᵥ x.ofLp)), norm_nonneg x] }
    let Wa := LinearMap.range TV.toLinearMap
    let Wb := LinearMap.range TU.toLinearMap
    let Rspan : Wa ≃ₗᵢ[ℝ] Wb := TV.equivRange.symm.trans TU.equivRange
    obtain ⟨Q_lin, hQ_ext⟩ := exists_ambient_isometry_extending_submodule Wa Wb Rspan
    let Q : Matrix (Fin r) (Fin r) ℝ :=
      Matrix.of fun i j => (Q_lin (EuclideanSpace.single j (1 : ℝ))).ofLp i
    have hQtQ : Qᵀ * Q = 1 := by
      ext j₁ j₂
      have hinner : inner ℝ (Q_lin (EuclideanSpace.single j₁ (1 : ℝ)))
          (Q_lin (EuclideanSpace.single j₂ (1 : ℝ))) =
          inner ℝ (EuclideanSpace.single j₁ (1 : ℝ) : EuclideanSpace ℝ (Fin r))
            (EuclideanSpace.single j₂ (1 : ℝ)) := Q_lin.inner_map_map _ _
      have hL : inner ℝ (Q_lin (EuclideanSpace.single j₁ (1 : ℝ)))
          (Q_lin (EuclideanSpace.single j₂ (1 : ℝ))) = (Qᵀ * Q) j₁ j₂ := by
        rw [PiLp.inner_apply]
        simp only [Q, Matrix.mul_apply, Matrix.transpose_apply, Matrix.of_apply,
          RCLike.inner_apply, conj_trivial, mul_comm]
      have hR : inner ℝ (EuclideanSpace.single j₁ (1 : ℝ) : EuclideanSpace ℝ (Fin r))
          (EuclideanSpace.single j₂ (1 : ℝ)) = (1 : Matrix (Fin r) (Fin r) ℝ) j₁ j₂ := by
        rw [PiLp.inner_apply]
        by_cases hj : j₁ = j₂
        · subst hj
          rw [Finset.sum_eq_single j₁]
          · simp
          · intro i _ hi; simp [hi]
          · intro h; exact absurd (Finset.mem_univ j₁) h
        · simp only [Matrix.one_apply_ne hj]
          refine Finset.sum_eq_zero fun i _ => ?_
          by_cases h1 : i = j₁
          · subst h1; simp [Ne.symm hj]
          · simp [h1]
      rw [← hL, ← hR]
      exact hinner
    have hQ_mulVec : ∀ x : EuclideanSpace ℝ (Fin r),
        Q *ᵥ x.ofLp = (Q_lin x).ofLp := by
      intro x
      have hx : x = ∑ j : Fin r, x.ofLp j • EuclideanSpace.single j (1 : ℝ) := by
        ext i
        rw [WithLp.ofLp_sum, Finset.sum_apply]
        rw [Finset.sum_eq_single i]
        · simp
        · intro j _ hji; simp [Ne.symm hji]
        · intro h; exact absurd (Finset.mem_univ i) h
      conv_rhs => rw [hx, map_sum]
      ext i
      simp [Q, Matrix.mulVec, dotProduct, mul_comm]
    have hQV : Q * svd.V = svd.U := by
      ext i j
      let ej : EuclideanSpace ℝ (Fin k) := EuclideanSpace.single j (1 : ℝ)
      have hmem : TV ej ∈ Wa := ⟨ej, rfl⟩
      have hmap : Q_lin (TV ej) = TU ej := by
        have h1 := hQ_ext ⟨TV ej, hmem⟩
        have h2 : Rspan ⟨TV ej, hmem⟩ = TU.equivRange ej := by
          dsimp only [Rspan]
          have : TV.equivRange.symm ⟨TV ej, hmem⟩ = ej := by
            apply TV.equivRange.injective
            rw [LinearIsometryEquiv.apply_symm_apply]
            rfl
          rw [LinearIsometryEquiv.trans_apply, this]
        simpa [h2] using h1
      have hL : (Q * svd.V) i j = (Q *ᵥ (TV ej).ofLp) i := by
        have hTVcol : (TV ej).ofLp = fun a => svd.V a j := by
          ext a
          simp [TV, ej]
        rw [hTVcol]
        simp [Matrix.mul_apply, Matrix.mulVec, dotProduct]
      have hR : svd.U i j = (TU ej).ofLp i := by
        simp [TU, ej]
      rw [hL, hQ_mulVec (TV ej), hmap, ← hR]
    refine ⟨Q, P, hQtQ, mul_eq_one_comm.mp hQtQ, hP_psd, ?_⟩
    calc
      A = svd.U * Matrix.diagonal svd.σ * svd.Vᵀ := svd.decomp.symm
      _ = (Q * svd.V) * Matrix.diagonal svd.σ * svd.Vᵀ := by rw [hQV]
      _ = Q * P := by simp only [P, Matrix.mul_assoc]

/-- **Theorem B2 (`between_mind_orthogonal_gauge_intertwining`, `root := .mathematics`):**
Conjugating ANY operator realization `(A, α₀, ω₀)` (allowing arbitrary non-orthogonal, contractive,
rank-dropping within-mind operators `A a`) by an orthogonal between-mind gauge map `R ∈ O(r)`
(`B a := Rᵀ A a R`, `α' := Rᵀ *ᵥ α₀`, `ω' := Rᵀ *ᵥ ω₀`) yields:
1. Exact single-step and multi-word intertwining `A a * R = R * B a` and
   `wordOp A w * R = R * wordOp B w`;
2. Exact sequence prediction invariance `α'ᵀ wordOp B w ω' = α₀ᵀ wordOp A w ω₀`;
3. Exact preservation of singular-Gram operators `(B a)ᵀ B a = Rᵀ ((A a)ᵀ A a) R` and
   Frobenius norm `frobSq (B a) = frobSq (A a)`. -/
theorem between_mind_orthogonal_gauge_intertwining
    {α : Type*} {r : ℕ} (A : α → Matrix (Fin r) (Fin r) ℝ)
    (α₀ ω₀ : Fin r → ℝ) (R : Matrix (Fin r) (Fin r) ℝ)
    (hRtR : Rᵀ * R = 1) (hRRt : R * Rᵀ = 1) :
    let B : α → Matrix (Fin r) (Fin r) ℝ := fun a => conjOrth R (A a)
    let α' : Fin r → ℝ := Rᵀ *ᵥ α₀
    let ω' : Fin r → ℝ := Rᵀ *ᵥ ω₀
    (∀ a : α, A a * R = R * B a) ∧
    (∀ w : List α, wordOp A w * R = R * wordOp B w) ∧
    (∀ w : List α, dotProduct α' (wordOp B w *ᵥ ω') = dotProduct α₀ (wordOp A w *ᵥ ω₀)) ∧
    (∀ a : α, (B a)ᵀ * B a = conjOrth R ((A a)ᵀ * A a)) ∧
    (∀ a : α, frobSq (B a) = frobSq (A a)) := by
  intro B α' ω'
  have h1 : ∀ a : α, A a * R = R * B a := by
    intro a
    dsimp only [B, conjOrth]
    calc
      A a * R = (R * Rᵀ) * (A a * R) := by rw [hRRt, Matrix.one_mul]
      _ = R * (Rᵀ * A a * R) := by simp only [Matrix.mul_assoc]
  have hword : ∀ w : List α, wordOp B w = Rᵀ * wordOp A w * R :=
    fun w => wordOp_conj A Rᵀ R hRtR hRRt w
  have h2 : ∀ w : List α, wordOp A w * R = R * wordOp B w := by
    intro w
    rw [hword w]
    calc
      wordOp A w * R = (R * Rᵀ) * wordOp A w * R := by rw [hRRt, Matrix.one_mul]
      _ = R * (Rᵀ * wordOp A w * R) := by simp only [Matrix.mul_assoc]
  have h3 : ∀ w : List α, dotProduct α' (wordOp B w *ᵥ ω') =
      dotProduct α₀ (wordOp A w *ᵥ ω₀) := by
    intro w
    dsimp only [α', ω']
    rw [hword w]
    calc
      dotProduct (Rᵀ *ᵥ α₀) ((Rᵀ * wordOp A w * R) *ᵥ (Rᵀ *ᵥ ω₀))
          = dotProduct (α₀ ᵥ* R) ((Rᵀ * wordOp A w * (R * Rᵀ)) *ᵥ ω₀) := by
              rw [Matrix.mulVec_transpose, Matrix.mulVec_mulVec]; simp only [Matrix.mul_assoc]
      _ = dotProduct α₀ (R *ᵥ ((Rᵀ * wordOp A w) *ᵥ ω₀)) := by
              rw [hRRt, Matrix.mul_one, ← Matrix.dotProduct_mulVec]
      _ = dotProduct α₀ ((R * Rᵀ * wordOp A w) *ᵥ ω₀) := by
              rw [Matrix.mulVec_mulVec, Matrix.mul_assoc]
      _ = dotProduct α₀ (wordOp A w *ᵥ ω₀) := by rw [hRRt, Matrix.one_mul]
  have h4 : ∀ a : α, (B a)ᵀ * B a = conjOrth R ((A a)ᵀ * A a) := by
    intro a
    dsimp only [B, conjOrth]
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
    calc
      Rᵀ * ((A a)ᵀ * R) * (Rᵀ * A a * R)
          = Rᵀ * (A a)ᵀ * (R * Rᵀ) * A a * R := by simp only [Matrix.mul_assoc]
      _ = Rᵀ * ((A a)ᵀ * A a) * R := by rw [hRRt, Matrix.mul_one]; simp only [Matrix.mul_assoc]
  have h5 : ∀ a : α, frobSq (B a) = frobSq (A a) := by
    intro a
    rw [frobSq_eq_trace_transpose_mul, frobSq_eq_trace_transpose_mul, h4 a]
    dsimp only [conjOrth]
    calc
      Matrix.trace (Rᵀ * ((A a)ᵀ * A a) * R)
          = Matrix.trace (R * (Rᵀ * ((A a)ᵀ * A a))) := Matrix.trace_mul_comm _ R
      _ = Matrix.trace ((R * Rᵀ) * ((A a)ᵀ * A a)) := by simp only [Matrix.mul_assoc]
      _ = Matrix.trace ((A a)ᵀ * A a) := by rw [hRRt, Matrix.one_mul]
  exact ⟨h1, h2, h3, h4, h5⟩

/-- **Theorem B3 (`stinespring_kraus_open_system_and_born_nonneg`, `root := .mathematics`):**
1. **CPTP Kraus Channel & Unconditional Unitary Stinespring Dilation:** For every finite-dimensional
   complex Kraus family `K : Fin E → Matrix (Fin d) (Fin d) ℂ` satisfying `∑ μ, (K μ)ᴴ * K μ = 1`
   and ancilla state `e₀ : Fin E`:
   - `krausChannel K` preserves trace (`trace (ℰ(ρ)) = trace ρ`) and positive semidefiniteness;
   - There EXISTS a full unitary matrix `U : Matrix (Fin d × Fin E) (Fin d × Fin E) ℂ`
     (`Uᴴ * U = 1 ∧ U * Uᴴ = 1`) extending `K` on ancilla `e₀` (`U (i, μ) (j, e₀) = K μ i j`),
     recovering the irreversible Kraus channel identically via partial trace:
     `∀ ρ, partialTraceEnv (U * tensorAncilla ρ e₀ * Uᴴ) = krausChannel K ρ`;
   - Its 2-site Mother-Primitive connection `twoSiteConn U` is strictly reciprocal
     (`∀ a b, twoSiteConn U b a = (twoSiteConn U a b)ᴴ`), satisfying `motherEnergy_bond_symm` on the
     closed system+environment space!
2. **Born-Rule Non-Negativity & Conservation vs. Unrestricted Real Linear Readout Witness:**
   For any real state `ψ : Fin r → ℝ` and operators `K_v : Fin n → Matrix (Fin r) (Fin r) ℝ`,
   `0 ≤ bornProb ψ (K_v v)`, and if `∑ v, (K_v v)ᵀ * K_v v = 1` then
   `∑ v, bornProb ψ (K_v v) = dotProduct ψ ψ`; contrasted with an explicit unrestricted real
   rank-1 linear readout attaining `dotProduct ![1, 0] (!![-1, 0; 0, 0] *ᵥ ![1, 0]) = -1 < 0`
   (showing Born readout guarantees non-negativity automatically, without claiming Born form is the
   only nonnegative WFA or deriving this rank-1 witness from a separate spectral truncation). -/
theorem stinespring_kraus_open_system_and_born_nonneg
    {d E r n : ℕ} (K : Fin E → Matrix (Fin d) (Fin d) ℂ)
    (hTP : ∑ μ : Fin E, (K μ)ᴴ * K μ = 1) (e₀ : Fin E) :
    (∀ ρ : Matrix (Fin d) (Fin d) ℂ,
      Matrix.trace (krausChannel K ρ) = Matrix.trace ρ ∧
      (ρ.PosSemidef → (krausChannel K ρ).PosSemidef)) ∧
    (∃ U : Matrix (Fin d × Fin E) (Fin d × Fin E) ℂ,
      Uᴴ * U = 1 ∧ U * Uᴴ = 1 ∧
      (∀ (i : Fin d) (μ : Fin E) (j : Fin d), U (i, μ) (j, e₀) = K μ i j) ∧
      (∀ ρ : Matrix (Fin d) (Fin d) ℂ,
        partialTraceEnv (U * tensorAncilla ρ e₀ * Uᴴ) = krausChannel K ρ) ∧
      (∀ a b : Fin 2, twoSiteConn U b a = (twoSiteConn U a b)ᴴ) ∧
      (let U_fin := Matrix.reindex finProdFinEquiv finProdFinEquiv U
       ∀ (Ψ : Fin 2 → Matrix (Fin (d * E)) (Fin (d * E)) ℂ) (a b : Fin 2),
         (Matrix.trace ((Ψ a)ᴴ * twoSiteConn U_fin a b * Ψ b)).re =
           (Matrix.trace ((Ψ b)ᴴ * twoSiteConn U_fin b a * Ψ a)).re)) ∧
    ((∀ (ψ : Fin r → ℝ) (Kv : Fin n → Matrix (Fin r) (Fin r) ℝ),
      (∀ v : Fin n, 0 ≤ bornProb ψ (Kv v)) ∧
      ((∑ v : Fin n, (Kv v)ᵀ * Kv v = 1) →
        ∑ v : Fin n, bornProb ψ (Kv v) = dotProduct ψ ψ)) ∧
      dotProduct ![(1 : ℝ), 0] ((!![(-1 : ℝ), 0; 0, 0]) *ᵥ ![1, 0]) < 0) := by
  refine ⟨?_, ?_, ?_⟩
  · -- Part 1a: trace and PSD preservation
    intro ρ
    refine ⟨?_, complex_posSemidef_kraus K⟩
    unfold krausChannel
    rw [Matrix.trace_sum]
    calc
      ∑ μ : Fin E, Matrix.trace (K μ * ρ * (K μ)ᴴ)
          = ∑ μ : Fin E, Matrix.trace ((K μ)ᴴ * K μ * ρ) := by
              refine Finset.sum_congr rfl fun μ _ => ?_
              rw [Matrix.trace_mul_comm, Matrix.mul_assoc]
      _ = Matrix.trace ((∑ μ : Fin E, (K μ)ᴴ * K μ) * ρ) := by
              rw [← Matrix.trace_sum, Finset.sum_mul]
      _ = Matrix.trace ρ := by rw [hTP, Matrix.one_mul]
  · -- Part 1b: unconditional unitary Stinespring dilation U + reciprocal Mother connection
    let Ta : EuclideanSpace ℂ (Fin d) →ₗᵢ[ℂ] EuclideanSpace ℂ (Fin d × Fin E) :=
      { toLinearMap :=
          { toFun := fun x => WithLp.toLp 2 (fun p : Fin d × Fin E => if p.2 = e₀ then x.ofLp p.1 else 0)
            map_add' := fun x y => by ext p; by_cases h : p.2 = e₀ <;> simp [h]
            map_smul' := fun c x => by ext p; by_cases h : p.2 = e₀ <;> simp [h] }
        norm_map' := fun x => by
          change ‖WithLp.toLp 2 (fun p : Fin d × Fin E => if p.2 = e₀ then x.ofLp p.1 else 0)‖ = ‖x‖
          have hsq : ‖WithLp.toLp 2 (fun p : Fin d × Fin E => if p.2 = e₀ then x.ofLp p.1 else 0)‖ ^ 2 =
              ‖x‖ ^ 2 := by
            rw [EuclideanSpace.norm_sq_eq, EuclideanSpace.norm_sq_eq]
            rw [Fintype.sum_prod_type]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.sum_eq_single e₀]
            · simp
            · intro μ _ hne; simp [hne]
            · intro h; exact absurd (Finset.mem_univ e₀) h
          nlinarith [norm_nonneg (WithLp.toLp 2 (fun p : Fin d × Fin E =>
            if p.2 = e₀ then x.ofLp p.1 else 0)), norm_nonneg x] }
    let Tb : EuclideanSpace ℂ (Fin d) →ₗᵢ[ℂ] EuclideanSpace ℂ (Fin d × Fin E) :=
      { toLinearMap :=
          { toFun := fun x => WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)
            map_add' := fun x y => by ext p; simp [Matrix.mulVec_add]
            map_smul' := fun c x => by ext p; simp [Matrix.mulVec_smul] }
        norm_map' := fun x => by
          change ‖WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)‖ = ‖x‖
          have hsq : ‖WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)‖ ^ 2 =
              ‖x‖ ^ 2 := by
            have hC : ((‖WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)‖ ^ 2 : ℝ) : ℂ) =
                ((‖x‖ ^ 2 : ℝ) : ℂ) := by
              have hinnerL :
                  inner ℂ (WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1))
                    (WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)) =
                  ((‖WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)‖ ^ 2 : ℝ) : ℂ) := by
                push_cast
                exact inner_self_eq_norm_sq_to_K _
              have hinnerR : inner ℂ x x = ((‖x‖ ^ 2 : ℝ) : ℂ) := by
                push_cast
                exact inner_self_eq_norm_sq_to_K x
              rw [← hinnerL, ← hinnerR, PiLp.inner_apply, PiLp.inner_apply]
              rw [Fintype.sum_prod_type_right]
              have hstep :
                  ∑ μ : Fin E, ∑ i : Fin d,
                    inner ℂ ((K μ *ᵥ x.ofLp) i) ((K μ *ᵥ x.ofLp) i) =
                  star x.ofLp ⬝ᵥ ((∑ μ : Fin E, (K μ)ᴴ * K μ) *ᵥ x.ofLp) := by
                rw [Matrix.sum_mulVec, dotProduct_sum]
                refine Finset.sum_congr rfl fun μ _ => ?_
                have h1 : ∑ i : Fin d, inner ℂ ((K μ *ᵥ x.ofLp) i) ((K μ *ᵥ x.ofLp) i) =
                    star (K μ *ᵥ x.ofLp) ⬝ᵥ (K μ *ᵥ x.ofLp) := by
                  simp only [dotProduct, RCLike.inner_apply, Pi.star_apply, RCLike.star_def]
                  refine Finset.sum_congr rfl fun i _ => mul_comm _ _
                rw [h1]
                simp only [dotProduct, Matrix.mulVec, Matrix.mul_apply, Matrix.conjTranspose_apply,
                  Pi.star_apply, star_sum, star_mul']
                calc
                  ∑ i : Fin d, (∑ j : Fin d, star (K μ i j) * star (x.ofLp j)) *
                      ∑ k : Fin d, K μ i k * x.ofLp k
                      = ∑ i : Fin d, ∑ j : Fin d, ∑ k : Fin d,
                          star (x.ofLp j) * (star (K μ i j) * K μ i k) * x.ofLp k := by
                          refine Finset.sum_congr rfl fun i _ => ?_
                          rw [Finset.sum_mul]
                          refine Finset.sum_congr rfl fun j _ => ?_
                          rw [Finset.mul_sum]
                          refine Finset.sum_congr rfl fun k _ => by ring
                  _ = ∑ j : Fin d, ∑ i : Fin d, ∑ k : Fin d,
                          star (x.ofLp j) * (star (K μ i j) * K μ i k) * x.ofLp k := Finset.sum_comm
                  _ = ∑ j : Fin d, star (x.ofLp j) *
                        ∑ k : Fin d, (∑ i : Fin d, star (K μ i j) * K μ i k) * x.ofLp k := by
                          refine Finset.sum_congr rfl fun j _ => ?_
                          rw [Finset.sum_comm, Finset.mul_sum]
                          refine Finset.sum_congr rfl fun k _ => ?_
                          rw [Finset.sum_mul, Finset.mul_sum]
                          refine Finset.sum_congr rfl fun i _ => by ring
              rw [hstep, hTP, Matrix.one_mulVec]
              simp only [dotProduct, RCLike.inner_apply, Pi.star_apply, RCLike.star_def]
              refine Finset.sum_congr rfl fun i _ => mul_comm _ _
            exact Complex.ofReal_injective hC
          nlinarith [norm_nonneg (WithLp.toLp 2 (fun p : Fin d × Fin E => (K p.2 *ᵥ x.ofLp) p.1)),
            norm_nonneg x] }
    let Wa := LinearMap.range Ta.toLinearMap
    let Wb := LinearMap.range Tb.toLinearMap
    let Rspan : Wa ≃ₗᵢ[ℂ] Wb := Ta.equivRange.symm.trans Tb.equivRange
    obtain ⟨U_lin, hU_ext⟩ := exists_ambient_unitary_extending_submodule Wa Wb Rspan
    let U : Matrix (Fin d × Fin E) (Fin d × Fin E) ℂ :=
      Matrix.of fun p q => (U_lin (EuclideanSpace.single q (1 : ℂ))).ofLp p
    have hUhU : Uᴴ * U = 1 := by
      ext q₁ q₂
      have hinner : inner ℂ (U_lin (EuclideanSpace.single q₁ (1 : ℂ)))
          (U_lin (EuclideanSpace.single q₂ (1 : ℂ))) =
          inner ℂ (EuclideanSpace.single q₁ (1 : ℂ) : EuclideanSpace ℂ (Fin d × Fin E))
            (EuclideanSpace.single q₂ (1 : ℂ)) := U_lin.inner_map_map _ _
      have hL : inner ℂ (U_lin (EuclideanSpace.single q₁ (1 : ℂ)))
          (U_lin (EuclideanSpace.single q₂ (1 : ℂ))) = (Uᴴ * U) q₁ q₂ := by
        rw [PiLp.inner_apply]
        simp only [U, Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.of_apply,
          RCLike.inner_apply]
        refine Finset.sum_congr rfl fun p _ => mul_comm _ _
      have hR : inner ℂ (EuclideanSpace.single q₁ (1 : ℂ) : EuclideanSpace ℂ (Fin d × Fin E))
          (EuclideanSpace.single q₂ (1 : ℂ)) =
          (1 : Matrix (Fin d × Fin E) (Fin d × Fin E) ℂ) q₁ q₂ := by
        rw [PiLp.inner_apply]
        by_cases hq : q₁ = q₂
        · subst hq
          rw [Finset.sum_eq_single q₁]
          · simp
          · intro p _ hp; simp [hp]
          · intro h; exact absurd (Finset.mem_univ q₁) h
        · simp only [Matrix.one_apply_ne hq]
          refine Finset.sum_eq_zero fun p _ => ?_
          by_cases h1 : p = q₁
          · subst h1; simp [Ne.symm hq]
          · simp [h1]
      rw [← hL, ← hR]
      exact hinner
    have hUUh : U * Uᴴ = 1 := mul_eq_one_comm.mp hUhU
    have hU_col : ∀ (i : Fin d) (μ : Fin E) (j : Fin d), U (i, μ) (j, e₀) = K μ i j := by
      intro i μ j
      let ej : EuclideanSpace ℂ (Fin d) := EuclideanSpace.single j (1 : ℂ)
      have hTa : Ta ej = EuclideanSpace.single (j, e₀) (1 : ℂ) := by
        ext ⟨a, ν⟩
        by_cases hν : ν = e₀
        · subst hν
          by_cases ha : a = j
          · subst ha; simp [Ta, ej]
          · simp [Ta, ej, ha]
        · simp [Ta, ej, hν]
      have hmem : Ta ej ∈ Wa := ⟨ej, rfl⟩
      have hmap : U_lin (Ta ej) = Tb ej := by
        have h1 := hU_ext ⟨Ta ej, hmem⟩
        have h2 : Rspan ⟨Ta ej, hmem⟩ = Tb.equivRange ej := by
          dsimp only [Rspan]
          have : Ta.equivRange.symm ⟨Ta ej, hmem⟩ = ej := by
            apply Ta.equivRange.injective
            rw [LinearIsometryEquiv.apply_symm_apply]
            rfl
          rw [LinearIsometryEquiv.trans_apply, this]
        simpa [h2] using h1
      have hL : U (i, μ) (j, e₀) = (U_lin (Ta ej)).ofLp (i, μ) := by
        simp [U, hTa]
      rw [hL, hmap]
      simp [Tb, ej]
    have hstine : ∀ ρ : Matrix (Fin d) (Fin d) ℂ,
        partialTraceEnv (U * tensorAncilla ρ e₀ * Uᴴ) = krausChannel K ρ := by
      intro ρ
      ext i j
      simp only [partialTraceEnv, krausChannel, Matrix.of_apply, Matrix.sum_apply]
      refine Finset.sum_congr rfl fun μ _ => ?_
      simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, tensorAncilla, Matrix.of_apply]
      rw [Fintype.sum_prod_type]
      have hinner : ∀ b : Fin d,
          ∑ ν : Fin E, (∑ p : Fin d × Fin E,
            U (i, μ) p * (if p.2 = e₀ ∧ ν = e₀ then ρ p.1 b else 0)) * star (U (j, μ) (b, ν)) =
          (∑ a : Fin d, K μ i a * ρ a b) * star (K μ j b) := by
        intro b
        rw [Finset.sum_eq_single e₀]
        · rw [Fintype.sum_prod_type]
          congr 1
          · refine Finset.sum_congr rfl fun a _ => ?_
            rw [Finset.sum_eq_single e₀]
            · simp [hU_col]
            · intro ν' _ hne; simp [hne]
            · intro h; exact absurd (Finset.mem_univ e₀) h
          · rw [hU_col]
        · intro ν _ hne
          simp [hne]
        · intro h; exact absurd (Finset.mem_univ e₀) h
      simp_rw [hinner]
    have hrec : ∀ a b : Fin 2, twoSiteConn U b a = (twoSiteConn U a b)ᴴ := by
      intro a b
      fin_cases a <;> fin_cases b <;> simp [twoSiteConn]
    have hrec_fin : ∀ a b : Fin 2,
        twoSiteConn (Matrix.reindex finProdFinEquiv finProdFinEquiv U) b a =
          (twoSiteConn (Matrix.reindex finProdFinEquiv finProdFinEquiv U) a b)ᴴ := by
      intro a b
      fin_cases a <;> fin_cases b <;> simp [twoSiteConn]
    refine ⟨U, hUhU, hUUh, hU_col, hstine, hrec,
      fun Ψ a b => motherEnergy_bond_symm Ψ
        (twoSiteConn (Matrix.reindex finProdFinEquiv finProdFinEquiv U)) hrec_fin a b⟩
  · -- Part 2: Real Born non-negativity + conservation vs. classical rank-1 negative readout
    refine ⟨?_, ?_⟩
    · intro ψ Kv
      refine ⟨fun v => ?_, ?_⟩
      · unfold bornProb
        exact Finset.sum_nonneg fun i _ => mul_self_nonneg _
      intro hnorm
      unfold bornProb
      calc
        ∑ v : Fin n, dotProduct (Kv v *ᵥ ψ) (Kv v *ᵥ ψ)
            = ∑ v : Fin n, dotProduct ψ (((Kv v)ᵀ * Kv v) *ᵥ ψ) :=
                Finset.sum_congr rfl fun v _ => dotProduct_mulVec_left (Kv v) ψ ψ
        _ = dotProduct ψ ((∑ v : Fin n, (Kv v)ᵀ * Kv v) *ᵥ ψ) := by
                rw [Matrix.sum_mulVec, dotProduct_sum]
        _ = dotProduct ψ ψ := by rw [hnorm, Matrix.one_mulVec]
    · simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]

end FamilyB

/-! ## Section 4 — Family C: General Weighted Past–Future Rényi-2 Quantum Entanglement ≡ `log PR`
    & Exact Quantum MPS Bond-Dimension Bound -/

section FamilyC

/-- **Theorem C1 (`weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital`,
`root := .mathematics`):**
For ANY finite history distribution `p : Fin m → ℝ` (`0 ≤ p u`, `∑ u, p u = 1`) and conditional
future distributions `P : Fin m → Fin n → ℝ` (`0 ≤ P u v`, `∑ v, P u v = 1`):
1. Automatic unit-sphere conditional states: `∀ u, dot (condAmp P u) (condAmp P u) = 1`;
2. Exact convex ensemble decomposition:
   `rhoFut p P = ∑ u : Fin m, p u • Matrix.vecMulVec (condAmp P u) (condAmp P u)`;
3. PSD, unit Frobenius norm of `ampHankel`, and unit traces:
   `(rhoPast p P).PosSemidef ∧ (rhoFut p P).PosSemidef ∧ frobSq (ampHankel p P) = 1 ∧
    Matrix.trace (rhoPast p P) = 1 ∧ Matrix.trace (rhoFut p P) = 1`;
4. Shared positive purity & exact Participation Ratio duality:
   `0 < tr(ρ_fut²) ∧ tr(ρ_past²) = tr(ρ_fut²) ∧ tr(ρ_fut²) = ‖ρ_fut‖_F² ∧
    PR(ρ_past) = PR(ρ_fut) ∧ PR(ρ_fut) = (tr(ρ_fut²))⁻¹`;
5. **Exact Rényi-2 Past–Future Entanglement Entropy ≡ `log PR`:**
   `renyi2Entropy (rhoPast p P) = renyi2Entropy (rhoFut p P) ∧
    renyi2Entropy (rhoFut p P) = Real.log (participationRatio (rhoFut p P))`;
6. **Coherence Capital Bridge (`log C_p = log I_φ + p · S₂(ρ)`):**
   - For arbitrary weighted prior `p`, any `0 < I_φ`, and any `p_exp : ℝ`:
     `Real.log (capital I_φ ((participationRatio (rhoFut p P)) ^ p_exp)) =
       Real.log I_φ + p_exp * renyi2Entropy (rhoFut p P)`;
   - For uniform prior (`p u = 1 / m`, `0 < m`), directly on
     `CoherenceCapitalPlatonicLohe.spectralCoherenceCapital`:
     `∀ K, 0 < alignmentObservable K (condAmp P) → ∀ p_exp : ℝ,
       Real.log (spectralCoherenceCapital p_exp K (condAmp P)) =
         Real.log (alignmentObservable K (condAmp P)) +
           p_exp * renyi2Entropy (rhoFut (fun _ => (1 : ℝ) / m) P)`. -/
theorem weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital
    {m n : ℕ} (p : Fin m → ℝ) (P : Fin m → Fin n → ℝ)
    (hp_nn : ∀ u, 0 ≤ p u) (hp_sum : ∑ u : Fin m, p u = 1)
    (hP_nn : ∀ u v, 0 ≤ P u v) (hP_sum : ∀ u, ∑ v : Fin n, P u v = 1) :
    (∀ u : Fin m, dot (condAmp P u) (condAmp P u) = 1) ∧
    (rhoFut p P = ∑ u : Fin m, p u • Matrix.vecMulVec (condAmp P u) (condAmp P u)) ∧
    ((rhoPast p P).PosSemidef ∧ (rhoFut p P).PosSemidef ∧
      frobSq (ampHankel p P) = 1 ∧
      Matrix.trace (rhoPast p P) = 1 ∧ Matrix.trace (rhoFut p P) = 1) ∧
    (0 < Matrix.trace (rhoFut p P * rhoFut p P) ∧
      Matrix.trace (rhoPast p P * rhoPast p P) = Matrix.trace (rhoFut p P * rhoFut p P) ∧
      Matrix.trace (rhoFut p P * rhoFut p P) = frobSq (rhoFut p P) ∧
      participationRatio (rhoPast p P) = participationRatio (rhoFut p P) ∧
      participationRatio (rhoFut p P) = (Matrix.trace (rhoFut p P * rhoFut p P))⁻¹) ∧
    (renyi2Entropy (rhoPast p P) = renyi2Entropy (rhoFut p P) ∧
      renyi2Entropy (rhoFut p P) = Real.log (participationRatio (rhoFut p P))) ∧
    ((∀ (I_φ p_exp : ℝ), 0 < I_φ →
      Real.log (capital I_φ ((participationRatio (rhoFut p P)) ^ p_exp)) =
        Real.log I_φ + p_exp * renyi2Entropy (rhoFut p P)) ∧
     (0 < m → ∀ (K : Matrix (Fin m) (Fin m) ℝ) (p_exp : ℝ),
      0 < alignmentObservable K (condAmp P) →
      Real.log (spectralCoherenceCapital p_exp K (condAmp P)) =
        Real.log (alignmentObservable K (condAmp P)) +
          p_exp * renyi2Entropy (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P))) := by
  have hunit : ∀ u : Fin m, dot (condAmp P u) (condAmp P u) = 1 := by
    intro u
    unfold dot condAmp
    have hsq : ∀ v : Fin n, Real.sqrt (P u v) * Real.sqrt (P u v) = P u v :=
      fun v => Real.mul_self_sqrt (hP_nn u v)
    simp_rw [hsq]
    exact hP_sum u
  have hensemble : rhoFut p P =
      ∑ u : Fin m, p u • Matrix.vecMulVec (condAmp P u) (condAmp P u) := by
    ext v₁ v₂
    simp only [rhoFut, ampHankel, condAmp, Matrix.mul_apply, Matrix.transpose_apply,
      Matrix.of_apply, Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply, smul_eq_mul]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [Real.sqrt_mul (hp_nn u), Real.sqrt_mul (hp_nn u)]
    have hpu : Real.sqrt (p u) * Real.sqrt (p u) = p u := Real.mul_self_sqrt (hp_nn u)
    calc
      Real.sqrt (p u) * Real.sqrt (P u v₁) * (Real.sqrt (p u) * Real.sqrt (P u v₂))
          = (Real.sqrt (p u) * Real.sqrt (p u)) * (Real.sqrt (P u v₁) * Real.sqrt (P u v₂)) := by ring
      _ = p u * (Real.sqrt (P u v₁) * Real.sqrt (P u v₂)) := by rw [hpu]
  have hfrob : frobSq (ampHankel p P) = 1 := by
    unfold frobSq ampHankel
    simp only [Matrix.of_apply]
    have hsq : ∀ u v, (Real.sqrt (p u * P u v)) ^ 2 = p u * P u v :=
      fun u v => Real.sq_sqrt (mul_nonneg (hp_nn u) (hP_nn u v))
    simp_rw [hsq, ← Finset.mul_sum, hP_sum, mul_one]
    exact hp_sum
  have htr_past : Matrix.trace (rhoPast p P) = 1 := by
    unfold rhoPast
    rw [← frobSq_eq_trace_mul_transpose, hfrob]
  have htr_fut : Matrix.trace (rhoFut p P) = 1 := by
    unfold rhoFut
    rw [← frobSq_eq_trace_transpose_mul, hfrob]
  have hpur_frob_fut : Matrix.trace (rhoFut p P * rhoFut p P) = frobSq (rhoFut p P) := by
    have hsym : (rhoFut p P)ᵀ = rhoFut p P := by
      simp [rhoFut, Matrix.transpose_mul]
    rw [frobSq_eq_trace_transpose_mul, hsym]
  have hpur_frob_past : Matrix.trace (rhoPast p P * rhoPast p P) = frobSq (rhoPast p P) := by
    have hsym : (rhoPast p P)ᵀ = rhoPast p P := by
      simp [rhoPast, Matrix.transpose_mul]
    rw [frobSq_eq_trace_transpose_mul, hsym]
  have hpur_eq : Matrix.trace (rhoPast p P * rhoPast p P) =
      Matrix.trace (rhoFut p P * rhoFut p P) := by
    rw [hpur_frob_past, hpur_frob_fut]
    exact frobSq_mul_transpose_eq_frobSq_transpose_mul (ampHankel p P)
  have hpur_pos : 0 < Matrix.trace (rhoFut p P * rhoFut p P) := by
    rw [hpur_frob_fut]
    have hne : rhoFut p P ≠ 0 := by
      intro h0
      rw [h0, Matrix.trace_zero] at htr_fut
      norm_num at htr_fut
    have hex : ∃ i j, rhoFut p P i j ≠ 0 := by
      by_contra hall
      push Not at hall
      exact hne (Matrix.ext hall)
    obtain ⟨i₀, j₀, hij⟩ := hex
    unfold frobSq
    refine Finset.sum_pos' (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _) ?_
    refine ⟨i₀, Finset.mem_univ i₀, ?_⟩
    exact Finset.sum_pos' (fun j _ => sq_nonneg _) ⟨j₀, Finset.mem_univ j₀, sq_pos_of_ne_zero hij⟩
  have hPR_fut : participationRatio (rhoFut p P) = (Matrix.trace (rhoFut p P * rhoFut p P))⁻¹ := by
    unfold participationRatio
    rw [htr_fut, ← hpur_frob_fut, one_pow, one_div]
  have hPR_eq : participationRatio (rhoPast p P) = participationRatio (rhoFut p P) := by
    unfold participationRatio
    rw [htr_past, htr_fut, ← hpur_frob_past, ← hpur_frob_fut, hpur_eq]
  have hS2_eq : renyi2Entropy (rhoPast p P) = renyi2Entropy (rhoFut p P) := by
    unfold renyi2Entropy
    rw [hpur_eq]
  have hS2_logPR : renyi2Entropy (rhoFut p P) = Real.log (participationRatio (rhoFut p P)) := by
    unfold renyi2Entropy
    rw [hPR_fut, Real.log_inv]
  have hPR_pos : 0 < participationRatio (rhoFut p P) := by
    rw [hPR_fut]
    exact inv_pos.mpr hpur_pos
  refine ⟨hunit, hensemble,
    ⟨mul_transpose_self_posSemidef _, transpose_mul_self_posSemidef _, hfrob, htr_past, htr_fut⟩,
    ⟨hpur_pos, hpur_eq, hpur_frob_fut, hPR_eq, hPR_fut⟩,
    ⟨hS2_eq, hS2_logPR⟩, ?_, ?_⟩
  · intro I_φ p_exp hI
    unfold capital
    rw [Real.log_mul (ne_of_gt hI) (ne_of_gt (Real.rpow_pos_of_pos hPR_pos p_exp)),
      Real.log_rpow hPR_pos, hS2_logPR]
  · intro hm K p_exp hI
    have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr hm
    have hunif_nn : ∀ _ : Fin m, (0 : ℝ) ≤ (1 : ℝ) / (m : ℝ) :=
      fun _ => div_nonneg zero_le_one (le_of_lt hm_pos)
    have hunif_sum : ∑ _ : Fin m, (1 : ℝ) / (m : ℝ) = 1 := by
      simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, ne_of_gt hm_pos]
    have hcov_eq : rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P = nematicCov (condAmp P) := by
      ext v₁ v₂
      have hen := (by
        ext a b
        simp only [rhoFut, ampHankel, condAmp, Matrix.mul_apply, Matrix.transpose_apply,
          Matrix.of_apply, Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply, smul_eq_mul]
        refine Finset.sum_congr rfl fun u _ => ?_
        rw [Real.sqrt_mul (hunif_nn u), Real.sqrt_mul (hunif_nn u)]
        have hpu : Real.sqrt ((1 : ℝ) / (m : ℝ)) * Real.sqrt ((1 : ℝ) / (m : ℝ)) =
            (1 : ℝ) / (m : ℝ) := Real.mul_self_sqrt (hunif_nn u)
        calc
          Real.sqrt ((1 : ℝ) / m) * Real.sqrt (P u a) * (Real.sqrt ((1 : ℝ) / m) * Real.sqrt (P u b))
              = (Real.sqrt ((1 : ℝ) / m) * Real.sqrt ((1 : ℝ) / m)) *
                  (Real.sqrt (P u a) * Real.sqrt (P u b)) := by ring
          _ = ((1 : ℝ) / m) * (Real.sqrt (P u a) * Real.sqrt (P u b)) := by rw [hpu] :
        rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P =
          ∑ u : Fin m, ((1 : ℝ) / (m : ℝ)) • Matrix.vecMulVec (condAmp P u) (condAmp P u))
      rw [hen]
      simp [nematicCov, Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply,
        Finset.mul_sum, div_eq_inv_mul]
    have hPR_gram : participationRatio (gramMatrix (condAmp P)) =
        participationRatio (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) := by
      rw [hcov_eq]
      exact participationRatio_gram_eq_nematicCov hm (condAmp P)
    have htr_u : Matrix.trace (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) = 1 := by
      unfold rhoFut
      rw [← frobSq_eq_trace_transpose_mul]
      unfold frobSq ampHankel
      simp only [Matrix.of_apply]
      have hsq : ∀ u v, (Real.sqrt (((1 : ℝ) / (m : ℝ)) * P u v)) ^ 2 =
          ((1 : ℝ) / (m : ℝ)) * P u v :=
        fun u v => Real.sq_sqrt (mul_nonneg (hunif_nn u) (hP_nn u v))
      calc
        ∑ u : Fin m, ∑ v : Fin n, (Real.sqrt ((1 / (m : ℝ)) * P u v)) ^ 2
            = ∑ u : Fin m, ∑ v : Fin n, ((1 : ℝ) / (m : ℝ)) * P u v :=
                Finset.sum_congr rfl fun u _ => Finset.sum_congr rfl fun v _ => hsq u v
        _ = ∑ u : Fin m, ((1 : ℝ) / (m : ℝ)) * ∑ v : Fin n, P u v :=
                Finset.sum_congr rfl fun u _ => (Finset.mul_sum ..).symm
        _ = ∑ _ : Fin m, (1 : ℝ) / (m : ℝ) := by simp [hP_sum]
        _ = 1 := hunif_sum
    have hpur_u_frob : Matrix.trace (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P *
        rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) =
        frobSq (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) := by
      have hsym : (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P)ᵀ =
          rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P := by
        simp [rhoFut, Matrix.transpose_mul]
      rw [frobSq_eq_trace_transpose_mul, hsym]
    have hpur_u_pos : 0 < Matrix.trace (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P *
        rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) := by
      rw [hpur_u_frob]
      have hne : rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P ≠ 0 := by
        intro h0
        rw [h0, Matrix.trace_zero] at htr_u
        norm_num at htr_u
      have hex : ∃ i j, rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P i j ≠ 0 := by
        by_contra hall; push Not at hall; exact hne (Matrix.ext hall)
      obtain ⟨i₀, j₀, hij⟩ := hex
      unfold frobSq
      refine Finset.sum_pos' (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _) ?_
      refine ⟨i₀, Finset.mem_univ i₀, ?_⟩
      exact Finset.sum_pos' (fun j _ => sq_nonneg _) ⟨j₀, Finset.mem_univ j₀, sq_pos_of_ne_zero hij⟩
    have hPR_u_eq : participationRatio (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) =
        (Matrix.trace (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P *
          rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P))⁻¹ := by
      unfold participationRatio
      rw [htr_u, ← hpur_u_frob, one_pow, one_div]
    have hPR_u_pos : 0 < participationRatio (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) := by
      rw [hPR_u_eq]; exact inv_pos.mpr hpur_u_pos
    have hS2_u : renyi2Entropy (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P) =
        Real.log (participationRatio (rhoFut (fun _ => (1 : ℝ) / (m : ℝ)) P)) := by
      unfold renyi2Entropy; rw [hPR_u_eq, Real.log_inv]
    unfold spectralCoherenceCapital capital
    rw [hPR_gram, Real.log_mul (ne_of_gt hI) (ne_of_gt (Real.rpow_pos_of_pos hPR_u_pos p_exp)),
      Real.log_rpow hPR_u_pos, hS2_u]

/-- **Theorem C2 (`mps_bond_dimension_lower_bound_and_purity_collapse`, `root := .mathematics`):**
For ANY history probability distribution `p : Fin m → ℝ` and conditional future distributions
`P : Fin m → Fin n → ℝ`:
1. **Exact Quantum MPS Bond-Dimension Sandwich:**
   `1 ≤ PR(ρ_fut) ∧ exp(S₂(ρ_fut)) = PR(ρ_fut) ∧ PR(ρ_fut) ≤ rank(H_amp) ∧ 0 ≤ S₂(ρ_fut)`.
2. **Exact Purity-Collapse / Memoryless Product-Process Equivalence:**
   `S₂(ρ_fut) = 0 ↔ rank(H_amp) = 1`, AND
   `rank(H_amp) = 1 ↔ ∃ q : Fin n → ℝ, ∀ u v, 0 < p u → P u v = q v`. -/
theorem mps_bond_dimension_lower_bound_and_purity_collapse
    {m n : ℕ} (p : Fin m → ℝ) (P : Fin m → Fin n → ℝ)
    (hp_nn : ∀ u, 0 ≤ p u) (hp_sum : ∑ u : Fin m, p u = 1)
    (hP_nn : ∀ u v, 0 ≤ P u v) (hP_sum : ∀ u, ∑ v : Fin n, P u v = 1) :
    (1 ≤ participationRatio (rhoFut p P) ∧
      Real.exp (renyi2Entropy (rhoFut p P)) = participationRatio (rhoFut p P) ∧
      participationRatio (rhoFut p P) ≤ (Matrix.rank (ampHankel p P) : ℝ) ∧
      0 ≤ renyi2Entropy (rhoFut p P)) ∧
    (renyi2Entropy (rhoFut p P) = 0 ↔ Matrix.rank (ampHankel p P) = 1) ∧
    (Matrix.rank (ampHankel p P) = 1 ↔
      ∃ q : Fin n → ℝ, ∀ u : Fin m, ∀ v : Fin n, 0 < p u → P u v = q v) := by
  have hC1 := weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital p P hp_nn hp_sum hP_nn hP_sum
  have hPSD : (rhoFut p P).PosSemidef := hC1.2.2.1.2.1
  have hH : (rhoFut p P).IsHermitian := hPSD.isHermitian
  have htr : Matrix.trace (rhoFut p P) = 1 := hC1.2.2.1.2.2.2.2
  have hpur_pos : 0 < Matrix.trace (rhoFut p P * rhoFut p P) := hC1.2.2.2.1.1
  have hPR_inv : participationRatio (rhoFut p P) =
      (Matrix.trace (rhoFut p P * rhoFut p P))⁻¹ := hC1.2.2.2.1.2.2.2.2
  have hS2_log : renyi2Entropy (rhoFut p P) = Real.log (participationRatio (rhoFut p P)) :=
    hC1.2.2.2.2.1.2
  have hPR_pos : 0 < participationRatio (rhoFut p P) := by
    rw [hPR_inv]; exact inv_pos.mpr hpur_pos
  set lam : Fin n → ℝ := hH.eigenvalues
  have hlam_nn : ∀ i : Fin n, 0 ≤ lam i := fun i => psd_eigenvalues_nonneg hPSD i
  set U := (hH.eigenvectorUnitary : Matrix (Fin n) (Fin n) ℝ)
  have hUtU : Uᵀ * U = 1 := herm_unitary_transpose_mul hH
  have hdecomp : rhoFut p P = U * Matrix.diagonal lam * Uᵀ := herm_spectral_decomp hH
  have hsum_lam : ∑ i : Fin n, lam i = 1 := by
    calc
      ∑ i : Fin n, lam i = Matrix.trace (Matrix.diagonal lam) := (Matrix.trace_diagonal lam).symm
      _ = Matrix.trace ((Uᵀ * U) * Matrix.diagonal lam) := by rw [hUtU, Matrix.one_mul]
      _ = Matrix.trace (Uᵀ * (U * Matrix.diagonal lam)) := by simp only [Matrix.mul_assoc]
      _ = Matrix.trace (U * Matrix.diagonal lam * Uᵀ) := (Matrix.trace_mul_comm _ Uᵀ).symm
      _ = Matrix.trace (rhoFut p P) := by rw [← hdecomp]
      _ = 1 := htr
  have hsum_sq : ∑ i : Fin n, (lam i) ^ 2 = Matrix.trace (rhoFut p P * rhoFut p P) := by
    have hsq_mat : rhoFut p P * rhoFut p P = U * Matrix.diagonal (fun i => (lam i) ^ 2) * Uᵀ := by
      conv_lhs => rw [hdecomp]
      calc
        U * Matrix.diagonal lam * Uᵀ * (U * Matrix.diagonal lam * Uᵀ)
            = U * Matrix.diagonal lam * (Uᵀ * U) * Matrix.diagonal lam * Uᵀ := by
                simp only [Matrix.mul_assoc]
        _ = U * (Matrix.diagonal lam * Matrix.diagonal lam) * Uᵀ := by
                rw [hUtU, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = U * Matrix.diagonal (fun i => (lam i) ^ 2) * Uᵀ := by
                rw [Matrix.diagonal_mul_diagonal]
                congr 3; funext a; ring
    calc
      ∑ i : Fin n, (lam i) ^ 2 = Matrix.trace (Matrix.diagonal (fun i => (lam i) ^ 2)) :=
          (Matrix.trace_diagonal _).symm
      _ = Matrix.trace ((Uᵀ * U) * Matrix.diagonal (fun i => (lam i) ^ 2)) := by
          rw [hUtU, Matrix.one_mul]
      _ = Matrix.trace (Uᵀ * (U * Matrix.diagonal (fun i => (lam i) ^ 2))) := by
          simp only [Matrix.mul_assoc]
      _ = Matrix.trace (U * Matrix.diagonal (fun i => (lam i) ^ 2) * Uᵀ) :=
          (Matrix.trace_mul_comm _ Uᵀ).symm
      _ = Matrix.trace (rhoFut p P * rhoFut p P) := by rw [← hsq_mat]
  set S : Finset (Fin n) := Finset.univ.filter (fun i : Fin n => lam i ≠ 0)
  have hrank_eq : Matrix.rank (ampHankel p P) = S.card := by
    rw [← rank_transpose_mul_self (ampHankel p P)]
    exact rank_herm_eq_card_eigenvalues_ne_zero hH
  have hsum_S : ∑ i ∈ S, lam i = 1 := by
    rw [← hsum_lam]
    refine Finset.sum_subset (Finset.filter_subset _ _) ?_
    intro i _ hi
    by_contra hne
    exact hi (Finset.mem_filter.mpr ⟨Finset.mem_univ i, hne⟩)
  have hsum_sq_S : ∑ i ∈ S, (lam i) ^ 2 = Matrix.trace (rhoFut p P * rhoFut p P) := by
    rw [← hsum_sq]
    refine Finset.sum_subset (Finset.filter_subset _ _) ?_
    intro i _ hi
    have h0 : lam i = 0 := by
      by_contra hne
      exact hi (Finset.mem_filter.mpr ⟨Finset.mem_univ i, hne⟩)
    simp [h0]
  -- Bound 1: ∑ lam^2 ≤ 1, hence 1 ≤ PR and 0 ≤ S2
  have hlam_le_one : ∀ i : Fin n, lam i ≤ 1 := by
    intro i
    calc
      lam i ≤ ∑ j : Fin n, lam j :=
        Finset.single_le_sum (fun j _ => hlam_nn j) (Finset.mem_univ i)
      _ = 1 := hsum_lam
  have hpur_le_one : Matrix.trace (rhoFut p P * rhoFut p P) ≤ 1 := by
    rw [← hsum_sq, ← hsum_lam]
    refine Finset.sum_le_sum fun i _ => ?_
    nlinarith [hlam_nn i, hlam_le_one i]
  have h1_le_PR : 1 ≤ participationRatio (rhoFut p P) := by
    rw [hPR_inv, one_le_inv₀ hpur_pos]
    exact hpur_le_one
  have hexp_S2 : Real.exp (renyi2Entropy (rhoFut p P)) = participationRatio (rhoFut p P) := by
    rw [hS2_log, Real.exp_log hPR_pos]
  have h0_le_S2 : 0 ≤ renyi2Entropy (rhoFut p P) := by
    rw [hS2_log]
    exact Real.log_nonneg h1_le_PR
  -- Bound 2: PR ≤ rank(H_amp) via Cauchy-Schwarz on S
  have hPR_le_rank : participationRatio (rhoFut p P) ≤ (Matrix.rank (ampHankel p P) : ℝ) := by
    have hcs := sq_sum_le_card_mul_sum_sq (s := S) (f := lam)
    rw [hsum_S, hsum_sq_S, one_pow, ← hrank_eq] at hcs
    rw [hPR_inv]
    exact (inv_le_iff_one_le_mul₀ hpur_pos).mpr (by linarith)
  -- Equivalence 1: S2 = 0 ↔ rank = 1
  have hS2_zero_iff : renyi2Entropy (rhoFut p P) = 0 ↔ Matrix.rank (ampHankel p P) = 1 := by
    constructor
    · intro h0
      have hPR1 : participationRatio (rhoFut p P) = 1 := by
        have := congrArg Real.exp h0
        rw [hexp_S2, Real.exp_zero] at this
        exact this
      have hpur1 : Matrix.trace (rhoFut p P * rhoFut p P) = 1 := by
        rw [hPR_inv] at hPR1
        have h := congrArg Inv.inv hPR1
        simpa using h
      have hdiff0 : ∑ i : Fin n, (lam i - (lam i) ^ 2) = 0 := by
        rw [Finset.sum_sub_distrib, hsum_lam, hsum_sq, hpur1, sub_self]
      have hterm0 : ∀ i : Fin n, lam i = 0 ∨ lam i = 1 := by
        intro i
        have hnn : ∀ j ∈ (Finset.univ : Finset (Fin n)), 0 ≤ lam j - (lam j) ^ 2 :=
          fun j _ => by nlinarith [hlam_nn j, hlam_le_one j]
        have hi := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hdiff0 i (Finset.mem_univ i)
        have hfac : lam i * (1 - lam i) = 0 := by linarith
        rcases mul_eq_zero.mp hfac with h | h
        · left; exact h
        · right; linarith
      have hS_one : ∀ i ∈ S, lam i = 1 := by
        intro i hi
        have hne : lam i ≠ 0 := (Finset.mem_filter.mp hi).2
        exact (hterm0 i).resolve_left hne
      have hcard_cast : (S.card : ℝ) = 1 := by
        calc
          (S.card : ℝ) = ∑ _i ∈ S, (1 : ℝ) := by simp
          _ = ∑ i ∈ S, lam i := Finset.sum_congr rfl fun i hi => (hS_one i hi).symm
          _ = 1 := hsum_S
      rw [hrank_eq]
      exact_mod_cast hcard_cast
    · intro hr1
      rw [hrank_eq] at hr1
      obtain ⟨i₀, hS_eq⟩ := Finset.card_eq_one.mp hr1
      have hlam_i₀ : lam i₀ = 1 := by
        simpa [hS_eq] using hsum_S
      have hpur1 : Matrix.trace (rhoFut p P * rhoFut p P) = 1 := by
        rw [← hsum_sq_S, hS_eq, Finset.sum_singleton, hlam_i₀, one_pow]
      unfold renyi2Entropy
      rw [hpur1, Real.log_one, neg_zero]
  -- Equivalence 2: rank = 1 ↔ memoryless product process
  have hrank1_iff : Matrix.rank (ampHankel p P) = 1 ↔
      ∃ q : Fin n → ℝ, ∀ u : Fin m, ∀ v : Fin n, 0 < p u → P u v = q v := by
    constructor
    · intro hr1
      obtain ⟨r, hr_eq, ⟨svd⟩⟩ := exists_compactSVD_rank (ampHankel p P)
      have hr_one : r = 1 := hr_eq.trans hr1
      subst hr_one
      let a : Fin m → ℝ := fun u => svd.U u 0 * Real.sqrt (svd.σ 0)
      let b : Fin n → ℝ := fun v => svd.V v 0 * Real.sqrt (svd.σ 0)
      have hA_eq : ∀ u v, ampHankel p P u v = a u * b v := by
        intro u v
        have h := congrFun (congrFun svd.decomp u) v
        have hsq : Real.sqrt (svd.σ 0) * Real.sqrt (svd.σ 0) = svd.σ 0 :=
          Real.mul_self_sqrt (le_of_lt (svd.σ_pos 0))
        simp only [Matrix.mul_apply, Matrix.diagonal, Matrix.transpose_apply, Fin.sum_univ_one] at h
        rw [← h]
        dsimp only [a, b]
        calc
          svd.U u 0 * (if (0 : Fin 1) = 0 then svd.σ 0 else 0) * svd.V v 0
              = svd.U u 0 * (Real.sqrt (svd.σ 0) * Real.sqrt (svd.σ 0)) * svd.V v 0 := by
                  simp [hsq]
          _ = svd.U u 0 * Real.sqrt (svd.σ 0) * (svd.V v 0 * Real.sqrt (svd.σ 0)) := by ring
      have hsq_eq : ∀ u v, p u * P u v = (a u) ^ 2 * (b v) ^ 2 := by
        intro u v
        have h := congrArg (fun t => t ^ 2) (hA_eq u v)
        simp only [ampHankel, Matrix.of_apply, Real.sq_sqrt (mul_nonneg (hp_nn u) (hP_nn u v)),
          mul_pow] at h
        exact h
      let B : ℝ := ∑ v : Fin n, (b v) ^ 2
      have hrow_sum : ∀ u : Fin m, p u = (a u) ^ 2 * B := by
        intro u
        calc
          p u = p u * ∑ v : Fin n, P u v := by rw [hP_sum u, mul_one]
          _ = ∑ v : Fin n, p u * P u v := Finset.mul_sum ..
          _ = ∑ v : Fin n, (a u) ^ 2 * (b v) ^ 2 := Finset.sum_congr rfl fun v _ => hsq_eq u v
          _ = (a u) ^ 2 * B := (Finset.mul_sum ..).symm
      have hB_pos : 0 < B := by
        have htot : (∑ u : Fin m, (a u) ^ 2) * B = 1 := by
          rw [Finset.sum_mul]
          calc
            ∑ u : Fin m, (a u) ^ 2 * B = ∑ u : Fin m, p u :=
              Finset.sum_congr rfl fun u _ => (hrow_sum u).symm
            _ = 1 := hp_sum
        have hB_nn : 0 ≤ B := Finset.sum_nonneg fun v _ => sq_nonneg _
        have hB_ne : B ≠ 0 := by intro h0; rw [h0, mul_zero] at htot; norm_num at htot
        exact lt_of_le_of_ne hB_nn hB_ne.symm
      refine ⟨fun v => (b v) ^ 2 / B, ?_⟩
      intro u v hpu
      have hpu_ne : p u ≠ 0 := ne_of_gt hpu
      have hau_sq : (a u) ^ 2 = p u / B := by
        rw [eq_div_iff (ne_of_gt hB_pos)]
        exact (hrow_sum u).symm
      have h1 : p u * P u v = p u * ((b v) ^ 2 / B) := by
        rw [hsq_eq u v, hau_sq]
        ring
      exact mul_left_cancel₀ hpu_ne h1
    · rintro ⟨q, hq⟩
      have hex_u : ∃ u₀ : Fin m, 0 < p u₀ := by
        by_contra hall
        push Not at hall
        have h0 : ∑ u : Fin m, p u = 0 :=
          Finset.sum_eq_zero fun u _ => le_antisymm (hall u) (hp_nn u)
        linarith
      obtain ⟨u₀, hu₀⟩ := hex_u
      have hq_nn : ∀ v : Fin n, 0 ≤ q v := fun v => (hq u₀ v hu₀) ▸ hP_nn u₀ v
      have hq_sum : ∑ v : Fin n, q v = 1 := by
        calc
          ∑ v : Fin n, q v = ∑ v : Fin n, P u₀ v :=
            Finset.sum_congr rfl fun v _ => (hq u₀ v hu₀).symm
          _ = 1 := hP_sum u₀
      have hA_rank1 : ampHankel p P =
          Matrix.vecMulVec (fun u => Real.sqrt (p u)) (fun v => Real.sqrt (q v)) := by
        ext u v
        simp only [ampHankel, Matrix.of_apply, Matrix.vecMulVec_apply]
        by_cases hpu : 0 < p u
        · rw [hq u v hpu, Real.sqrt_mul (le_of_lt hpu)]
        · have hpu0 : p u = 0 := le_antisymm (not_lt.mp hpu) (hp_nn u)
          simp [hpu0]
      have hrho_rank1 : rhoFut p P =
          Matrix.vecMulVec (fun v => Real.sqrt (q v)) (fun v => Real.sqrt (q v)) := by
        ext v₁ v₂
        simp only [rhoFut, hA_rank1, Matrix.mul_apply, Matrix.transpose_apply,
          Matrix.vecMulVec_apply]
        have h1 : ∑ u : Fin m, Real.sqrt (p u) * Real.sqrt (q v₁) *
            (Real.sqrt (p u) * Real.sqrt (q v₂)) =
            (∑ u : Fin m, (Real.sqrt (p u)) ^ 2) * (Real.sqrt (q v₁) * Real.sqrt (q v₂)) := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun u _ => by ring
        have h2 : ∑ u : Fin m, (Real.sqrt (p u)) ^ 2 = 1 := by
          have hsq : ∀ u, (Real.sqrt (p u)) ^ 2 = p u := fun u => Real.sq_sqrt (hp_nn u)
          simp_rw [hsq]
          exact hp_sum
        rw [h1, h2, one_mul]
      have hpur1 : Matrix.trace (rhoFut p P * rhoFut p P) = 1 := by
        rw [hrho_rank1]
        have hsq_q : ∑ v : Fin n, (Real.sqrt (q v)) ^ 2 = 1 := by
          have hsq : ∀ v, (Real.sqrt (q v)) ^ 2 = q v := fun v => Real.sq_sqrt (hq_nn v)
          simp_rw [hsq]
          exact hq_sum
        have hmul : Matrix.vecMulVec (fun v => Real.sqrt (q v)) (fun v => Real.sqrt (q v)) *
            Matrix.vecMulVec (fun v => Real.sqrt (q v)) (fun v => Real.sqrt (q v)) =
            Matrix.vecMulVec (fun v => Real.sqrt (q v)) (fun v => Real.sqrt (q v)) := by
          ext v₁ v₂
          simp only [Matrix.mul_apply, Matrix.vecMulVec_apply]
          calc
            ∑ k : Fin n, Real.sqrt (q v₁) * Real.sqrt (q k) * (Real.sqrt (q k) * Real.sqrt (q v₂))
                = (∑ k : Fin n, (Real.sqrt (q k)) ^ 2) * (Real.sqrt (q v₁) * Real.sqrt (q v₂)) := by
                    rw [Finset.sum_mul]
                    refine Finset.sum_congr rfl fun k _ => by ring
            _ = Real.sqrt (q v₁) * Real.sqrt (q v₂) := by rw [hsq_q, one_mul]
        rw [hmul, Matrix.trace]
        simp only [Matrix.diag_apply, Matrix.vecMulVec_apply]
        have hsq : ∀ v, Real.sqrt (q v) * Real.sqrt (q v) = q v :=
          fun v => Real.mul_self_sqrt (hq_nn v)
        simp_rw [hsq]
        exact hq_sum
      have hS2_0 : renyi2Entropy (rhoFut p P) = 0 := by
        unfold renyi2Entropy
        rw [hpur1, Real.log_one, neg_zero]
      exact hS2_zero_iff.mp hS2_0
  exact ⟨⟨h1_le_PR, hexp_S2, hPR_le_rank, h0_le_S2⟩, hS2_zero_iff, hrank1_iff⟩

end FamilyC

/-! ## Section 5 — Family D: Constructive 3-Bit Parity Separation Witness -/

section FamilyD

/-- **Theorem D1 (`three_bit_parity_hankel_separation_witness`, `root := .mathematics`):**
Constructive exact arithmetic witness separating the uniform 3-bit distribution (`unif3`) from the
even-parity 3-bit distribution (`par3`):
1. Both are valid probability distributions (`≥ 0`, total sum `1`), and both factor identically into
   the `(2-bit past) × (1-bit future)` tables `(pastUnif4, futUnif3)` and `(pastUnif4, futPar3)`
   under `u = 2a + b`;
2. All three ordered pair marginals on `(1, 2)`, `(2, 3)`, and `(1, 3)` are **100% identical**
   (`1/4` on every pair), so any statistic determined solely by these ordered pair marginals cannot
   separate them;
3. Yet their `(2-bit past) × (1-bit future)` reduced future density matrices satisfy:
   - `rhoFut pastUnif4 futUnif3 = !![1/2, 1/2; 1/2, 1/2]`: purity `1`, `PR = 1`, `S₂ = 0`, `rank = 1`;
   - `rhoFut pastUnif4 futPar3 = !![1/2, 0; 0, 1/2]`: purity `1/2`, `PR = 2`, `S₂ = log 2 > 0`,
     `rank = 2`! -/
theorem three_bit_parity_hankel_separation_witness :
    ((∀ b, 0 ≤ unif3 b) ∧ ∑ b, unif3 b = 1 ∧
     (∀ b, 0 ≤ par3 b) ∧ ∑ b, par3 b = 1) ∧
    (∀ a b c : Fin 2,
      let u : Fin 4 := ⟨2 * a.val + b.val, by omega⟩
      unif3 (a, b, c) = pastUnif4 u * futUnif3 u c ∧
      par3 (a, b, c) = pastUnif4 u * futPar3 u c) ∧
    (∀ a b : Fin 2,
      marg12 unif3 a b = 1 / 4 ∧ marg12 par3 a b = 1 / 4 ∧
      marg23 unif3 a b = 1 / 4 ∧ marg23 par3 a b = 1 / 4 ∧
      marg13 unif3 a b = 1 / 4 ∧ marg13 par3 a b = 1 / 4) ∧
    (rhoFut pastUnif4 futUnif3 = !![(1 / 2 : ℝ), 1 / 2; 1 / 2, 1 / 2] ∧
      Matrix.trace (rhoFut pastUnif4 futUnif3 * rhoFut pastUnif4 futUnif3) = 1 ∧
      participationRatio (rhoFut pastUnif4 futUnif3) = 1 ∧
      renyi2Entropy (rhoFut pastUnif4 futUnif3) = 0 ∧
      Matrix.rank (ampHankel pastUnif4 futUnif3) = 1) ∧
    (rhoFut pastUnif4 futPar3 = !![(1 / 2 : ℝ), 0; 0, 1 / 2] ∧
      Matrix.trace (rhoFut pastUnif4 futPar3 * rhoFut pastUnif4 futPar3) = 1 / 2 ∧
      participationRatio (rhoFut pastUnif4 futPar3) = 2 ∧
      renyi2Entropy (rhoFut pastUnif4 futPar3) = Real.log 2 ∧
      0 < renyi2Entropy (rhoFut pastUnif4 futPar3) ∧
      Matrix.rank (ampHankel pastUnif4 futPar3) = 2) := by
  have hp_nn : ∀ u : Fin 4, 0 ≤ pastUnif4 u := fun _ => by norm_num [pastUnif4]
  have hp_sum : ∑ u : Fin 4, pastUnif4 u = 1 := by simp [pastUnif4]
  have hPu_nn : ∀ u v, 0 ≤ futUnif3 u v := fun _ _ => by norm_num [futUnif3]
  have hPu_sum : ∀ u, ∑ v : Fin 2, futUnif3 u v = 1 := fun _ => by simp [futUnif3]
  have hPp_nn : ∀ u v, 0 ≤ futPar3 u v := fun u v => by
    unfold futPar3; split_ifs <;> norm_num
  have hPp_sum : ∀ u, ∑ v : Fin 2, futPar3 u v = 1 := fun u => by
    fin_cases u <;> (rw [Fin.sum_univ_two]; norm_num [futPar3])
  have hrho_u : rhoFut pastUnif4 futUnif3 = !![(1 / 2 : ℝ), 1 / 2; 1 / 2, 1 / 2] := by
    have hen := (weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital
      pastUnif4 futUnif3 hp_nn hp_sum hPu_nn hPu_sum).2.1
    rw [hen]
    have hsq : Real.sqrt (1 / 2 : ℝ) * Real.sqrt (1 / 2 : ℝ) = 1 / 2 :=
      Real.mul_self_sqrt (by norm_num)
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply, smul_eq_mul,
        pastUnif4, condAmp, futUnif3, Fin.sum_univ_four, hsq, Matrix.of_apply] <;>
      norm_num
  have hrho_p : rhoFut pastUnif4 futPar3 = !![(1 / 2 : ℝ), 0; 0, 1 / 2] := by
    have hen := (weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital
      pastUnif4 futPar3 hp_nn hp_sum hPp_nn hPp_sum).2.1
    rw [hen]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply,
        pastUnif4, condAmp, futPar3, Fin.sum_univ_four] <;>
      norm_num
  have hpur_u : Matrix.trace (rhoFut pastUnif4 futUnif3 * rhoFut pastUnif4 futUnif3) = 1 := by
    rw [hrho_u]
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num
  have hpur_p : Matrix.trace (rhoFut pastUnif4 futPar3 * rhoFut pastUnif4 futPar3) = 1 / 2 := by
    rw [hrho_p]
    simp [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num
  have hC1_u := weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital
    pastUnif4 futUnif3 hp_nn hp_sum hPu_nn hPu_sum
  have hC1_p := weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital
    pastUnif4 futPar3 hp_nn hp_sum hPp_nn hPp_sum
  have hC2_u := mps_bond_dimension_lower_bound_and_purity_collapse
    pastUnif4 futUnif3 hp_nn hp_sum hPu_nn hPu_sum
  have hPR_u : participationRatio (rhoFut pastUnif4 futUnif3) = 1 := by
    rw [hC1_u.2.2.2.1.2.2.2.2, hpur_u, inv_one]
  have hS2_u : renyi2Entropy (rhoFut pastUnif4 futUnif3) = 0 := by
    unfold renyi2Entropy; rw [hpur_u, Real.log_one, neg_zero]
  have hrank_u : Matrix.rank (ampHankel pastUnif4 futUnif3) = 1 := hC2_u.2.1.mp hS2_u
  have hPR_p : participationRatio (rhoFut pastUnif4 futPar3) = 2 := by
    rw [hC1_p.2.2.2.1.2.2.2.2, hpur_p]; norm_num
  have hS2_p : renyi2Entropy (rhoFut pastUnif4 futPar3) = Real.log 2 := by
    rw [hC1_p.2.2.2.2.1.2, hPR_p]
  have hrank_p : Matrix.rank (ampHankel pastUnif4 futPar3) = 2 := by
    rw [← rank_transpose_mul_self (ampHankel pastUnif4 futPar3)]
    change Matrix.rank (rhoFut pastUnif4 futPar3) = 2
    have hdiag : rhoFut pastUnif4 futPar3 = Matrix.diagonal (fun _ : Fin 2 => (1 / 2 : ℝ)) := by
      rw [hrho_p]
      ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.diagonal]
    rw [hdiag, rank_diagonal_eq_card_ne_zero]
    simp
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ?_, ⟨hrho_u, hpur_u, hPR_u, hS2_u, hrank_u⟩,
    ⟨hrho_p, hpur_p, hPR_p, hS2_p, hS2_p.symm ▸ Real.log_pos (by norm_num), hrank_p⟩⟩
  · intro _; norm_num [unif3]
  · simp only [Fintype.sum_prod_type, Fin.sum_univ_two, unif3]; norm_num
  · intro b; unfold par3; split_ifs <;> norm_num
  · simp only [Fintype.sum_prod_type, Fin.sum_univ_two, par3]; norm_num
  · intro a b c
    fin_cases a <;> fin_cases b <;> fin_cases c <;>
      simp [unif3, par3, pastUnif4, futUnif3, futPar3] <;> norm_num
  · intro a b
    fin_cases a <;> fin_cases b <;>
      simp [marg12, marg23, marg13, unif3, par3, Fin.sum_univ_two] <;> norm_num

end FamilyD

/-! ## Section 6 — Family E: Schur / Centralizer Operator Symmetry-Breaking (`A_a R = R B_a` + Trivial Commutant `⇒ R₁ = ±R₂`) -/

section FamilyE

/-- **Theorem E1 (`operator_intertwining_centralizer_rigidity`, `root := .mathematics`):**
If `R₁, R₂ ∈ O(r)` both intertwine `{A a}` and `{B a}` (`∀ a, A a * Rᵢ = Rᵢ * B a`), then
`Q := R₁ * R₂ᵀ` is orthogonal (`Qᵀ * Q = 1 ∧ Q * Qᵀ = 1`) and lies in the orthogonal commutant of
`{A a}` (`∀ a, A a * Q = Q * A a`). Consequently, whenever the orthogonal commutant of `{A a}` is
trivial (`⊆ {1, -1}`), continuous `O(r)` ambiguity collapses to a single global sign:
`R₁ = R₂ ∨ R₁ = -R₂`. -/
theorem operator_intertwining_centralizer_rigidity
    {α : Type*} {r : ℕ}
    (A B : α → Matrix (Fin r) (Fin r) ℝ)
    (R₁ R₂ : Matrix (Fin r) (Fin r) ℝ)
    (hR₁ : R₁ᵀ * R₁ = 1) (hR₂ : R₂ᵀ * R₂ = 1)
    (hint₁ : ∀ a, A a * R₁ = R₁ * B a) (hint₂ : ∀ a, A a * R₂ = R₂ * B a) :
    let Q := R₁ * R₂ᵀ
    (Qᵀ * Q = 1 ∧ Q * Qᵀ = 1) ∧
    (∀ a, A a * Q = Q * A a) ∧
    ((∀ Q' : Matrix (Fin r) (Fin r) ℝ, Q'ᵀ * Q' = 1 → (∀ a, A a * Q' = Q' * A a) →
        Q' = 1 ∨ Q' = -1) →
      R₁ = R₂ ∨ R₁ = -R₂) := by
  intro Q
  have hR₂' : R₂ * R₂ᵀ = 1 := mul_eq_one_comm.mp hR₂
  have hQtQ : Qᵀ * Q = 1 := by
    dsimp only [Q]
    rw [Matrix.transpose_mul, Matrix.transpose_transpose]
    calc
      R₂ * R₁ᵀ * (R₁ * R₂ᵀ) = R₂ * (R₁ᵀ * R₁) * R₂ᵀ := by simp only [Matrix.mul_assoc]
      _ = R₂ * R₂ᵀ := by rw [hR₁, Matrix.mul_one]
      _ = 1 := hR₂'
  have hQQt : Q * Qᵀ = 1 := mul_eq_one_comm.mp hQtQ
  have hcomm : ∀ a, A a * Q = Q * A a := by
    intro a
    have hBR₂ : B a * R₂ᵀ = R₂ᵀ * A a := by
      calc
        B a * R₂ᵀ = (R₂ᵀ * R₂) * B a * R₂ᵀ := by rw [hR₂, Matrix.one_mul]
        _ = R₂ᵀ * (R₂ * B a) * R₂ᵀ := by simp only [Matrix.mul_assoc]
        _ = R₂ᵀ * (A a * R₂) * R₂ᵀ := by rw [hint₂ a]
        _ = R₂ᵀ * A a * (R₂ * R₂ᵀ) := by simp only [Matrix.mul_assoc]
        _ = R₂ᵀ * A a := by rw [hR₂', Matrix.mul_one]
    dsimp only [Q]
    calc
      A a * (R₁ * R₂ᵀ) = (A a * R₁) * R₂ᵀ := by rw [Matrix.mul_assoc]
      _ = (R₁ * B a) * R₂ᵀ := by rw [hint₁ a]
      _ = R₁ * (B a * R₂ᵀ) := by rw [Matrix.mul_assoc]
      _ = R₁ * (R₂ᵀ * A a) := by rw [hBR₂]
      _ = (R₁ * R₂ᵀ) * A a := by rw [Matrix.mul_assoc]
  refine ⟨⟨hQtQ, hQQt⟩, hcomm, ?_⟩
  intro htriv
  rcases htriv Q hQtQ hcomm with h1 | hm1
  · left
    calc
      R₁ = R₁ * (R₂ᵀ * R₂) := by rw [hR₂, Matrix.mul_one]
      _ = Q * R₂ := by simp only [Q, Matrix.mul_assoc]
      _ = R₂ := by rw [h1, Matrix.one_mul]
  · right
    calc
      R₁ = R₁ * (R₂ᵀ * R₂) := by rw [hR₂, Matrix.mul_one]
      _ = Q * R₂ := by simp only [Q, Matrix.mul_assoc]
      _ = -R₂ := by rw [hm1, Matrix.neg_mul, Matrix.one_mul]

/-- **Theorem E2 (`two_noncommuting_operators_break_orth_symmetry`, `root := .mathematics`):**
For EVERY dimension `r ≥ 2`, the explicit pair of two non-commuting operators
`{diagOp r, shiftOp r}` breaks the entire continuous `O(r)` symmetry down to `{1, -1}`:
1. Non-commutativity: `diagOp r * shiftOp r ≠ shiftOp r * diagOp r`;
2. Trivial orthogonal commutant: every `Q : Matrix (Fin r) (Fin r) ℝ` with `Qᵀ * Q = 1`,
   `diagOp r * Q = Q * diagOp r`, and `shiftOp r * Q = Q * shiftOp r` satisfies `Q = 1 ∨ Q = -1`;
3. Direct intertwining rigidity: any two orthogonal intertwiners `R₁, R₂ ∈ O(r)` matching
   `{diagOp r, shiftOp r}` against `{B₁, B₂}` satisfy `R₁ = R₂ ∨ R₁ = -R₂`. -/
theorem two_noncommuting_operators_break_orth_symmetry {r : ℕ} (hr : 2 ≤ r) :
    diagOp r * shiftOp r ≠ shiftOp r * diagOp r ∧
    (∀ Q : Matrix (Fin r) (Fin r) ℝ,
      Qᵀ * Q = 1 →
      diagOp r * Q = Q * diagOp r →
      shiftOp r * Q = Q * shiftOp r →
      Q = 1 ∨ Q = -1) ∧
    (∀ (B₁ B₂ R₁ R₂ : Matrix (Fin r) (Fin r) ℝ),
      R₁ᵀ * R₁ = 1 → R₂ᵀ * R₂ = 1 →
      diagOp r * R₁ = R₁ * B₁ → shiftOp r * R₁ = R₁ * B₂ →
      diagOp r * R₂ = R₂ * B₁ → shiftOp r * R₂ = R₂ * B₂ →
      R₁ = R₂ ∨ R₁ = -R₂) := by
  have hnoncomm : diagOp r * shiftOp r ≠ shiftOp r * diagOp r := by
    intro h
    let i0 : Fin r := ⟨0, by omega⟩
    let i1 : Fin r := ⟨1, by omega⟩
    have h01 := congrFun (congrFun h i0) i1
    simp only [diagOp, shiftOp, Matrix.diagonal_mul, Matrix.mul_diagonal, Matrix.of_apply,
      i0, i1] at h01
    norm_num at h01
  have htriv : ∀ Q : Matrix (Fin r) (Fin r) ℝ,
      Qᵀ * Q = 1 →
      diagOp r * Q = Q * diagOp r →
      shiftOp r * Q = Q * shiftOp r →
      Q = 1 ∨ Q = -1 := by
    intro Q hQtQ hD hS
    have hoff : ∀ i j : Fin r, i ≠ j → Q i j = 0 := by
      intro i j hij
      have hij' := congrFun (congrFun hD i) j
      simp only [diagOp, Matrix.diagonal_mul, Matrix.mul_diagonal] at hij'
      have hne : (i.val : ℝ) ≠ (j.val : ℝ) := by
        intro hcast
        exact hij (Fin.ext (Nat.cast_injective hcast))
      have hfac : ((i.val : ℝ) - (j.val : ℝ)) * Q i j = 0 := by linarith
      exact (mul_eq_zero.mp hfac).resolve_left (sub_ne_zero.mpr hne)
    have hdiag_step : ∀ (k : ℕ) (hk : k + 1 < r),
        Q ⟨k + 1, hk⟩ ⟨k + 1, hk⟩ = Q ⟨k, by omega⟩ ⟨k, by omega⟩ := by
      intro k hk
      let ik : Fin r := ⟨k, by omega⟩
      let ik1 : Fin r := ⟨k + 1, hk⟩
      have hSk := congrFun (congrFun hS ik) ik1
      have hL : (shiftOp r * Q) ik ik1 = Q ik1 ik1 := by
        rw [Matrix.mul_apply, Finset.sum_eq_single ik1]
        · simp [shiftOp, ik, ik1]
        · intro j _ hne
          have hne_val : k + 1 ≠ j.val := fun heq => hne (Fin.ext heq.symm)
          simp [shiftOp, ik, hne_val]
        · intro h; exact absurd (Finset.mem_univ ik1) h
      have hR : (Q * shiftOp r) ik ik1 = Q ik ik := by
        rw [Matrix.mul_apply, Finset.sum_eq_single ik]
        · simp [shiftOp, ik, ik1]
        · intro j _ hne
          have hne_val : j.val ≠ k := fun heq => hne (Fin.ext heq)
          simp [shiftOp, ik1, hne_val]
        · intro h; exact absurd (Finset.mem_univ ik) h
      rw [hL, hR] at hSk
      exact hSk
    have hconst : ∀ (k : ℕ) (hk : k < r), Q ⟨k, hk⟩ ⟨k, hk⟩ = Q ⟨0, by omega⟩ ⟨0, by omega⟩ := by
      intro k
      induction k with
      | zero => intro _; rfl
      | succ k ih =>
        intro hk
        rw [hdiag_step k hk, ih (by omega)]
    let c : ℝ := Q ⟨0, by omega⟩ ⟨0, by omega⟩
    have hQ_eq : Q = c • (1 : Matrix (Fin r) (Fin r) ℝ) := by
      ext i j
      by_cases hij : i = j
      · subst hij
        simpa [Matrix.smul_apply, Matrix.one_apply, c] using hconst i.val i.isLt
      · simp [Matrix.smul_apply, Matrix.one_apply_ne hij, hoff i j hij]
    have hc_sq : c ^ 2 = 1 := by
      have h00 := congrFun (congrFun hQtQ ⟨0, by omega⟩) ⟨0, by omega⟩
      rw [hQ_eq] at h00
      simp only [Matrix.transpose_smul, Matrix.mul_smul, Matrix.transpose_one,
        Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one] at h00
      simpa [sq] using h00
    have hc_pm : c = 1 ∨ c = -1 := sq_eq_one_iff.mp hc_sq
    rcases hc_pm with hc | hc
    · left; rw [hQ_eq, hc, one_smul]
    · right; rw [hQ_eq, hc, neg_one_smul]
  refine ⟨hnoncomm, htriv, ?_⟩
  intro B₁ B₂ R₁ R₂ hR₁ hR₂ hD₁ hS₁ hD₂ hS₂
  let A : Bool → Matrix (Fin r) (Fin r) ℝ := fun b => if b then diagOp r else shiftOp r
  let B : Bool → Matrix (Fin r) (Fin r) ℝ := fun b => if b then B₁ else B₂
  have hint₁ : ∀ b, A b * R₁ = R₁ * B b := fun b => by cases b <;> simpa [A, B]
  have hint₂ : ∀ b, A b * R₂ = R₂ * B b := fun b => by cases b <;> simpa [A, B]
  have hrig := operator_intertwining_centralizer_rigidity A B R₁ R₂ hR₁ hR₂ hint₁ hint₂
  refine hrig.2.2 fun Q' hQtQ' hcomm' => htriv Q' hQtQ' ?_ ?_
  · simpa [A] using hcomm' true
  · simpa [A] using hcomm' false

end FamilyE

/-! ## Section 7 — Family F: Living Lattice (`dK/dt ≠ 0`) Operator-Plasticity & Two-Path Commutation Bridge -/

section FamilyF

/-- **Theorem F1 (`equivariant_living_operator_update_commutation`, `root := .mathematics`):**
For ANY `O(r)`-equivariant living update family
`Φ : α → Matrix (Fin r) (Fin r) ℝ → Matrix (Fin r) (Fin r) ℝ`
(`∀ a R X, Rᵀ * R = 1 → R * Rᵀ = 1 → Φ a (conjOrth R X) = conjOrth R (Φ a X)`),
multi-step folding `livingTraj Φ` commutes identically with orthogonal between-mind gauge
conjugation across EVERY finite event stream `w : List α`:
`livingTraj Φ w (conjOrth R X₀) = conjOrth R (livingTraj Φ w X₀)`. -/
theorem equivariant_living_operator_update_commutation
    {α : Type*} {r : ℕ}
    (Φ : α → Matrix (Fin r) (Fin r) ℝ → Matrix (Fin r) (Fin r) ℝ)
    (hequiv : ∀ (a : α) (R : Matrix (Fin r) (Fin r) ℝ) (X : Matrix (Fin r) (Fin r) ℝ),
      Rᵀ * R = 1 → R * Rᵀ = 1 → Φ a (conjOrth R X) = conjOrth R (Φ a X))
    (R : Matrix (Fin r) (Fin r) ℝ) (hRtR : Rᵀ * R = 1) (hRRt : R * Rᵀ = 1)
    (w : List α) (X₀ : Matrix (Fin r) (Fin r) ℝ) :
    livingTraj Φ w (conjOrth R X₀) = conjOrth R (livingTraj Φ w X₀) := by
  induction w generalizing X₀ with
  | nil => rfl
  | cons a w ih =>
    simp only [livingTraj]
    rw [hequiv a R X₀ hRtR hRRt, ih (Φ a X₀)]

/-- **Theorem F2 (`living_clr_operator_plasticity_commutes_and_separates_from_frozen`,
`root := .rooted`, `spine_law_strict`):**
Rooted directly to Foundation's living `Spine.clr` law (`K̇ = η[R₀(K) cos Δφ - 2 λ K]`):
1. **Exact `O(r)` Two-Path Commutation (`rotate-then-update = update-then-rotate`):**
   Rotating initial operator `X₀`, boundary vectors `(α₀, ω₀)`, and every incoming cue-target pair
   `(x, y)` by an orthogonal between-mind bridge `R ∈ O(r)` leaves the living `Spine.clr` bond
   trajectory `k_T` **strictly invariant**, conjugates the evolved operator `X_T` exactly by
   `conjOrth R`, and preserves the post-plasticity readout `αᵀ X_T ω` identically across arbitrary
   event streams `es`.
2. **Exact Frozen-Lattice Baseline Control (`dK/dt = 0`, `η = 0`):**
   Setting `η = 0` freezes both the bond and the operator identically across every stream:
   `clrPlasticityTraj 0 lam es (k₀, X₀) = (k₀, X₀)`.
3. **Strict Living-vs-Frozen Separation Witness (CLR cost `λ = 1/5`, i.e., `r_CLR = 5 > 4`,
   `k₀ = 1/10`, `η = 1/2`, in every positive ambient dimension `r`):**
   On any aligned unit vector `x : Fin r → ℝ` (`dotProduct x x = 1`), the living `Spine.clr` step
   strictly grows the bond (`k₁ > 1/10 = k_frozen`) and strictly increases operator readout alignment
   (`dotProduct x (X₁ *ᵥ x) > dotProduct x (X₀ *ᵥ x) = dotProduct x (X_frozen *ᵥ x)`). -/
theorem living_clr_operator_plasticity_commutes_and_separates_from_frozen
    {r : ℕ} (η lam k₀ : ℝ)
    (X₀ : Matrix (Fin r) (Fin r) ℝ) (α₀ ω₀ : Fin r → ℝ)
    (es : List ((Fin r → ℝ) × (Fin r → ℝ))) :
    (∀ (R : Matrix (Fin r) (Fin r) ℝ), Rᵀ * R = 1 → R * Rᵀ = 1 →
      let esR := es.map (fun e => (Rᵀ *ᵥ e.1, Rᵀ *ᵥ e.2))
      let res := clrPlasticityTraj η lam es (k₀, X₀)
      let resR := clrPlasticityTraj η lam esR (k₀, conjOrth R X₀)
      resR.1 = res.1 ∧
      resR.2 = conjOrth R res.2 ∧
      dotProduct (Rᵀ *ᵥ α₀) (resR.2 *ᵥ (Rᵀ *ᵥ ω₀)) = dotProduct α₀ (res.2 *ᵥ ω₀)) ∧
    (clrPlasticityTraj 0 lam es (k₀, X₀) = (k₀, X₀)) ∧
    (∀ x : Fin r → ℝ, dotProduct x x = 1 →
      let live := clrPlasticityStep (1 / 2) ((5 : ℝ)⁻¹) (x, x) (1 / 10, X₀)
      let frozen := clrPlasticityStep 0 ((5 : ℝ)⁻¹) (x, x) (1 / 10, X₀)
      frozen.1 = 1 / 10 ∧
      frozen.2 = X₀ ∧
      0 < Spine.clr (1 / 2) ((5 : ℝ)⁻¹) (Real.arccos (dotProduct x x)) (1 / 10) ∧
      frozen.1 < live.1 ∧
      dotProduct x (frozen.2 *ᵥ x) < dotProduct x (live.2 *ᵥ x)) := by
  have hstep_comm : ∀ (R : Matrix (Fin r) (Fin r) ℝ), Rᵀ * R = 1 → R * Rᵀ = 1 →
      ∀ (e : (Fin r → ℝ) × (Fin r → ℝ)) (k : ℝ) (X : Matrix (Fin r) (Fin r) ℝ),
      clrPlasticityStep η lam (Rᵀ *ᵥ e.1, Rᵀ *ᵥ e.2) (k, conjOrth R X) =
        ((clrPlasticityStep η lam e (k, X)).1, conjOrth R (clrPlasticityStep η lam e (k, X)).2) := by
    intro R _ hRRt e k X
    have hQt : (Rᵀ)ᵀ * Rᵀ = 1 := by simpa [Matrix.transpose_transpose] using hRRt
    have hdot : dotProduct (Rᵀ *ᵥ e.1) (Rᵀ *ᵥ e.2) = dotProduct e.1 e.2 :=
      orth_mulVec_dotProduct hQt e.1 e.2
    have houter : conjOrth R (Matrix.vecMulVec e.1 e.2) =
        Matrix.vecMulVec (Rᵀ *ᵥ e.1) (Rᵀ *ᵥ e.2) := by
      ext i j
      simp only [conjOrth, Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.mulVec,
        dotProduct, Matrix.transpose_apply]
      calc
        ∑ a : Fin r, (∑ b : Fin r, R b i * (e.1 b * e.2 a)) * R a j
            = ∑ a : Fin r, (∑ b : Fin r, R b i * e.1 b) * (e.2 a * R a j) := by
                refine Finset.sum_congr rfl fun a _ => ?_
                rw [Finset.sum_mul, Finset.sum_mul]
                refine Finset.sum_congr rfl fun b _ => by ring
        _ = (∑ b : Fin r, R b i * e.1 b) * ∑ a : Fin r, R a j * e.2 a := by
              rw [← Finset.mul_sum]
              congr 1
              refine Finset.sum_congr rfl fun a _ => mul_comm _ _
    simp only [clrPlasticityStep, hdot, Prod.mk.injEq, true_and]
    dsimp only [conjOrth]
    rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul]
    congr 1
    exact congrArg _ houter.symm
  have htraj_comm : ∀ (R : Matrix (Fin r) (Fin r) ℝ), Rᵀ * R = 1 → R * Rᵀ = 1 →
      ∀ (l : List ((Fin r → ℝ) × (Fin r → ℝ))) (k : ℝ) (X : Matrix (Fin r) (Fin r) ℝ),
      clrPlasticityTraj η lam (l.map (fun e => (Rᵀ *ᵥ e.1, Rᵀ *ᵥ e.2))) (k, conjOrth R X) =
        ((clrPlasticityTraj η lam l (k, X)).1, conjOrth R (clrPlasticityTraj η lam l (k, X)).2) := by
    intro R hRtR hRRt l
    induction l with
    | nil => intro k X; rfl
    | cons e l ih =>
      intro k X
      simp only [List.map_cons, clrPlasticityTraj]
      rw [hstep_comm R hRtR hRRt e k X]
      exact ih (clrPlasticityStep η lam e (k, X)).1 (clrPlasticityStep η lam e (k, X)).2
  have hfrozen_traj : ∀ (l : List ((Fin r → ℝ) × (Fin r → ℝ))) (k : ℝ) (X : Matrix (Fin r) (Fin r) ℝ),
      clrPlasticityTraj 0 lam l (k, X) = (k, X) := by
    intro l
    induction l with
    | nil => intro k X; rfl
    | cons e l ih =>
      intro k X
      have hstep0 : clrPlasticityStep 0 lam e (k, X) = (k, X) := by
        simp [clrPlasticityStep, Spine.clr]
      simp only [clrPlasticityTraj, hstep0]
      exact ih k X
  refine ⟨?_, hfrozen_traj es k₀ X₀, ?_⟩
  · intro R hRtR hRRt esR res resR
    have hcomm := htraj_comm R hRtR hRRt es k₀ X₀
    have h1 : resR.1 = res.1 := by simpa [resR, res, esR] using congrArg Prod.fst hcomm
    have h2 : resR.2 = conjOrth R res.2 := by simpa [resR, res, esR] using congrArg Prod.snd hcomm
    refine ⟨h1, h2, ?_⟩
    rw [h2]
    dsimp only [conjOrth]
    calc
      dotProduct (Rᵀ *ᵥ α₀) ((Rᵀ * res.2 * R) *ᵥ (Rᵀ *ᵥ ω₀))
          = dotProduct (α₀ ᵥ* R) ((Rᵀ * res.2 * (R * Rᵀ)) *ᵥ ω₀) := by
              rw [Matrix.mulVec_transpose, Matrix.mulVec_mulVec]; simp only [Matrix.mul_assoc]
      _ = dotProduct α₀ (R *ᵥ ((Rᵀ * res.2) *ᵥ ω₀)) := by
              rw [hRRt, Matrix.mul_one, ← Matrix.dotProduct_mulVec]
      _ = dotProduct α₀ (((R * Rᵀ) * res.2) *ᵥ ω₀) := by
              rw [Matrix.mulVec_mulVec, Matrix.mul_assoc]
      _ = dotProduct α₀ (res.2 *ᵥ ω₀) := by rw [hRRt, Matrix.one_mul]
  · intro x hx live frozen
    have hf1 : frozen.1 = 1 / 10 := by simp [frozen, clrPlasticityStep, Spine.clr]
    have hf2 : frozen.2 = X₀ := by simp [frozen, clrPlasticityStep, Spine.clr]
    have hclr_pos : 0 < Spine.clr (1 / 2) ((5 : ℝ)⁻¹) (Real.arccos (dotProduct x x)) (1 / 10) := by
      rw [hx, Real.arccos_one]
      unfold Spine.clr
      rw [Real.cos_zero, mul_one]
      have hk_pos : (0 : ℝ) < 1 / 10 := by norm_num
      have hR0_deriv := Foundation.Bessel.R0_deriv_pos (1 / 10) hk_pos
      have hR0_lt : Foundation.Bessel.R0 (1 / 10) < 1 / 10 := by
        have h1 : Foundation.Bessel.R0 (1 / 10) / (1 / 10) < 1 := by
          nlinarith [sq_nonneg (Foundation.Bessel.R0 (1 / 10))]
        rwa [div_lt_one hk_pos] at h1
      have hscha := Foundation.Bessel.scha_sharp (1 / 10) hk_pos
      have hR0_nn : 0 ≤ Foundation.Bessel.R0 (1 / 10) :=
        le_of_lt (div_pos (Foundation.Bessel.I1_pos (1 / 10) hk_pos)
          (Foundation.Bessel.I0_pos (1 / 10)))
      have hsq_lt : (Foundation.Bessel.R0 (1 / 10)) ^ 2 < 1 / 100 := by
        nlinarith [hR0_lt, hR0_nn]
      linarith
    have hk_lt : frozen.1 < live.1 := by
      rw [hf1]
      dsimp only [live, clrPlasticityStep]
      linarith
    have hread_lt : dotProduct x (frozen.2 *ᵥ x) < dotProduct x (live.2 *ᵥ x) := by
      rw [hf2]
      dsimp only [live, clrPlasticityStep]
      rw [Matrix.add_mulVec, Matrix.smul_mulVec, dotProduct_add, dotProduct_smul, smul_eq_mul]
      have hxx : dotProduct x (Matrix.vecMulVec x x *ᵥ x) = 1 := by
        have hmv : Matrix.vecMulVec x x *ᵥ x = dotProduct x x • x := by
          ext i
          simp only [Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Pi.smul_apply, smul_eq_mul]
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun j _ => by ring
        rw [hmv, hx, one_smul, hx]
      rw [hxx, mul_one]
      linarith
    exact ⟨hf1, hf2, hclr_pos, hk_lt, hread_lt⟩

end FamilyF

/-! ## Section 8 — Registered `NodeMeta` Entries (1-to-1 with All 14 Public Theorems) -/

def node_bipartite_mother_primitive_jordanWielandt_spine_bridge : NodeMeta :=
  { decl := ``bipartite_mother_primitive_jordanWielandt_spine_bridge,
    rung := 0, kind := .proven, root := .rooted,
    title := "BIPARTITE MOTHER PRIMITIVE & SPINE JORDAN–WIELANDT BRIDGE: specializes Spine.energy (U(1) phases), SpineSU2.su2Energy (SU(2) unit quaternions), and MotherPrimitive.motherEnergy to the bipartite Past ⊔ Future Jordan–Wielandt coupling graph rectJW, yielding exact factor-2 alignmentObservable and cos(φ - ψ) identities",
    paper := "HankelRealizationEntanglement.lean (Family A1); MotherPrimitive.lean; Spine.lean; SpineSU2.lean" }

def node_bipartite_motherEnergy_diag_eq_alignmentObservable : NodeMeta :=
  { decl := ``bipartite_motherEnergy_diag_eq_alignmentObservable,
    rung := 0, kind := .proven, root := .mathematics,
    title := "BIPARTITE MOTHER ENERGY = ALIGNMENT OBSERVABLE: for arbitrary real rectangular Hankel matrix H and real coordinate embeddings X, Y, flat-ambient -motherEnergy on diagonal complex embeddings equals alignmentObservable (rectJW H) = 2 ∑ H_{u,v} ⟨X_u, Y_v⟩ = 2 Tr((of X)ᵀ H (of Y))",
    paper := "HankelRealizationEntanglement.lean (Family A2); MotherPrimitive.lean; CoherenceCapitalPlatonicLohe.lean" }

def node_jordanWielandt_coherenceCapital_half_recovers_balanced_factors : NodeMeta :=
  { decl := ``jordanWielandt_coherenceCapital_half_recovers_balanced_factors,
    rung := 0, kind := .proven, root := .mathematics,
    title := "JORDAN–WIELANDT POSITIVE PART & p = 1/2 COHERENCE CAPITAL BALANCED REALIZATION: proves unconditional compact SVD existence (r = rank H), exact 2·diffusionNystromHalfGram(rectJW H) = W Wᵀ for W = [U Σ^{1/2}; V Σ^{1/2}], trace = ∑ σ_k, exact p = 1/2 self-tuning fixed point and unique global minimum of the associated trace-relaxed nematic energy (for rank H > 0) via coherenceCapital_PR_nystrom_selfTuning_fixedPoint, and exact orthogonal recovery W' W'ᵀ = W Wᵀ ↔ ∃ R ∈ O(r), W' = W R",
    paper := "HankelRealizationEntanglement.lean (Family A3); CoherenceCapitalPlatonicLohe.lean; SpectralLoheNystromDuality.lean" }

def node_balanced_hankel_wfa_exact_reconstruction : NodeMeta :=
  { decl := ``balanced_hankel_wfa_exact_reconstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: exact finite-rank WFA reconstruction assuming LinearRealization f r, full-rank Hankel CompactSVD H r, and empty word in past/future basis; transformations such as shifted-PMI log/clipping or row-wise unit rescaling can break this exact linearity"],
    title := "BALANCED HANKEL WFA EXACT MULTI-STEP RECONSTRUCTION: under finite-rank linear realization exactness and full-rank Hankel SVD, balanced operators A_a = Σ^{-1/2} Uᵀ H^{(a)} V Σ^{-1/2} are similar to the latent realization and reconstruct f(a₁⋯a_k) = α_balᵀ A_{a₁}⋯A_{a_k} ω_bal identically for every finite word",
    paper := "HankelRealizationEntanglement.lean (Family A4)" }

def node_orthogonal_reset_obstruction_and_polar_factorization : NodeMeta :=
  { decl := ``orthogonal_reset_obstruction_and_polar_factorization,
    rung := 0, kind := .proven, root := .mathematics,
    title := "REVERSIBLE-ROTATION RESET OBSTRUCTION & UNCONDITIONAL POLAR DECOMPOSITION: proves every orthogonal operator Q ∈ O(r) preserves norm and is strictly injective (cannot merge distinct states into a reset), exhibits contractive rank-1 reset projection resetProj2, and proves unconditional real polar factorization A = Q * P (Q ∈ O(r), P ⪰ 0) for every square real matrix",
    paper := "HankelRealizationEntanglement.lean (Family B1); UniversalCouplingManifold.lean" }

def node_between_mind_orthogonal_gauge_intertwining : NodeMeta :=
  { decl := ``between_mind_orthogonal_gauge_intertwining,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: exact linear operator intertwining; nonlinear neural networks or LLMs are outside this algebraic identity"],
    title := "BETWEEN-MIND ORTHOGONAL GAUGE VS. WITHIN-MIND IRREVERSIBLE OPERATORS: conjugating arbitrary (possibly rank-dropping/contractive) word operators by R ∈ O(r) yields exact single-step and multi-word intertwining wordOp A w * R = R * wordOp B w, exact sequence-prediction invariance, and Frobenius / singular-Gram covariance",
    paper := "HankelRealizationEntanglement.lean (Family B2)" }

def node_stinespring_kraus_open_system_and_born_nonneg : NodeMeta :=
  { decl := ``stinespring_kraus_open_system_and_born_nonneg,
    rung := 0, kind := .proven, root := .mathematics,
    title := "STINESPRING UNITARY DILATION OF CPTP KRAUS CHANNELS, MOTHER CONNECTION RECIPROCITY & BORN-RULE NON-NEGATIVITY: proves trace/PSD preservation, unconditional existence of unitary dilation U ∈ U(d·E) recovering krausChannel via partialTraceEnv with reciprocal twoSiteConn obeying motherEnergy_bond_symm, and real Born non-negativity + conservation contrasted with an unrestricted rank-1 real linear readout attaining -1 < 0",
    paper := "HankelRealizationEntanglement.lean (Family B3); MotherPrimitive.lean" }

def node_weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital : NodeMeta :=
  { decl := ``weighted_hankel_renyi2_eq_log_pr_and_coherenceCapital,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PAST–FUTURE QUANTUM RÉNYI-2 ENTANGLEMENT ≡ log PR & COHERENCE CAPITAL BRIDGE: for arbitrary finite history prior p and conditional futures P, proves unit-sphere conditional states ‖ψ_u‖² = 1, ensemble rhoFut = ∑ p_u |ψ_u⟩⟨ψ_u|, unit-trace PSD rhoPast/rhoFut, shared purity tr(ρ²) = 1/PR, exact S₂(ρ_past) = S₂(ρ_fut) = log PR, and log C_p = log I_φ + p·S₂(ρ) for positive alignment (both general priors and uniform spectralCoherenceCapital)",
    paper := "HankelRealizationEntanglement.lean (Family C1); CoherenceCapitalPlatonicLohe.lean; SpectralLoheNystromDuality.lean" }

def node_mps_bond_dimension_lower_bound_and_purity_collapse : NodeMeta :=
  { decl := ``mps_bond_dimension_lower_bound_and_purity_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    title := "QUANTUM MPS BOND-DIMENSION LOWER BOUND & MEMORYLESS PURITY-COLLAPSE CHARACTERIZATION: proves 1 ≤ PR(ρ_fut) = exp(S₂(ρ_fut)) ≤ rank(H_amp) (with S₂ ≥ 0) via Cauchy–Schwarz on squared singular values, and proves exact equivalence S₂(ρ_fut) = 0 ↔ rank(H_amp) = 1 ↔ past-independent memoryless product process on the support of p",
    paper := "HankelRealizationEntanglement.lean (Family C2)" }

def node_three_bit_parity_hankel_separation_witness : NodeMeta :=
  { decl := ``three_bit_parity_hankel_separation_witness,
    rung := 0, kind := .proven, root := .mathematics,
    title := "CONSTRUCTIVE 3-BIT PARITY SEPARATION WITNESS: proves uniform and even-parity 3-bit distributions factor into (pastUnif4, futUnif3/futPar3) and have identically 1/4 ordered pair marginals on (1,2), (2,3), and (1,3), yet their (2-bit past) × (1-bit future) amplitude Hankel blocks separate strictly: tr(ρ_unif²) = 1, PR = 1, S₂ = 0, rank = 1 vs. tr(ρ_par²) = 1/2, PR = 2, S₂ = log 2 > 0, rank = 2",
    paper := "HankelRealizationEntanglement.lean (Family D1)" }

def node_operator_intertwining_centralizer_rigidity : NodeMeta :=
  { decl := ``operator_intertwining_centralizer_rigidity,
    rung := 0, kind := .proven, root := .mathematics,
    title := "SCHUR / CENTRALIZER OPERATOR INTERTWINING RIGIDITY: if R₁, R₂ ∈ O(r) both intertwine {A_a} and {B_a}, then Q = R₁ R₂ᵀ ∈ O(r) lies in the orthogonal commutant of {A_a}, so trivial orthogonal commutant (⊆ {±1}) forces R₁ = ±R₂",
    paper := "HankelRealizationEntanglement.lean (Family E1)" }

def node_two_noncommuting_operators_break_orth_symmetry : NodeMeta :=
  { decl := ``two_noncommuting_operators_break_orth_symmetry,
    rung := 0, kind := .proven, root := .mathematics,
    title := "UNIVERSAL TWO-OPERATOR O(r) SYMMETRY-BREAKING (ALL r ≥ 2): for every dimension r ≥ 2, the explicit non-commuting pair {diagOp r, shiftOp r} has orthogonal commutant strictly {1, -1}, collapsing continuous O(r) gauge freedom to a single global sign from two operators",
    paper := "HankelRealizationEntanglement.lean (Family E2)" }

def node_equivariant_living_operator_update_commutation : NodeMeta :=
  { decl := ``equivariant_living_operator_update_commutation,
    rung := 0, kind := .proven, root := .mathematics,
    title := "MULTI-STEP O(r)-EQUIVARIANT LIVING OPERATOR UPDATE COMMUTATION: for any O(r)-equivariant living update family Φ, multi-step folding commutes identically with between-mind orthogonal gauge conjugation (rotate-then-update = update-then-rotate across arbitrary finite streams)",
    paper := "HankelRealizationEntanglement.lean (Family F1)" }

def node_living_clr_operator_plasticity_commutes_and_separates_from_frozen : NodeMeta :=
  { decl := ``living_clr_operator_plasticity_commutes_and_separates_from_frozen,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: discrete single-bond Spine.clr rank-1 operator plasticity step driven by externally supplied cues via effective alignment cos (arccos (dotProduct x y)); static Hankel is the explicit η = 0 (dK/dt = 0) frozen baseline control"],
    title := "LIVING Spine.clr OPERATOR PLASTICITY TWO-PATH COMMUTATION & FROZEN-BASELINE SEPARATION: proves O(r)-invariant Spine.clr bond evolution and covariant rank-1 operator updates commute identically with orthogonal between-mind gauges (preserving k_T and post-plasticity readout), freeze identically at η = 0, and strictly separate living from frozen in every positive ambient dimension r at CLR cost λ = 1/5 (r_CLR = 5), k₀ = 1/10, η = 1/2 on aligned unit cues",
    paper := "HankelRealizationEntanglement.lean (Family F2); Spine.lean; BesselTuran.lean" }

end

end Foundation.Rung0.HankelRealizationEntanglement
