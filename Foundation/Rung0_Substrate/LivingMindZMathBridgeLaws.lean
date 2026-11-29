/-
Rung 0 (substrate) — LIVING MIND ↔ `Z_math` BRIDGE LAWS (Module 15 v3 — Opus 5.5 Remediation):
MULTI-HOP LIPSCHITZ / CONTRACTIVE / SUBSPACE-SPLIT TRANSPORT (INCLUDING GLOBAL COLLAPSE NO-GO),
FROZEN-BATH NEMATIC ONLINE INSERTION VS. BARYCENTRIC MEAN-PULL BIAS (WITH `loheRHS` OPERATOR WELD),
HETEROSCEDASTIC NOISE-WEIGHTED ACTIVE QUESTIONING (`Δ - 2η` VS. RAW `Δ`),
AND BILINEAR CONJUNCTIVE BINDING BREAKING THE ADDITIVE SUPERPOSITION OBSTRUCTION.

Formalizes four finite-dimensional geometric, variational, and algebraic theorem families motivated
by Zero-NN / `Z_math` and `EAR` online-insertion questions, together with an explicit `S³ ⊂ ℍ`
operator weld of Part 2's frozen-bath nematic insertion field to `Foundation.Rung0.loheRHS`.
**Scope of spine contact:** Part 2's `nematicInsert_loheRHS_spine_weld` (and its re-instantiation in
`module15_nonvacuity_witness`) is the module's ONLY contact with Foundation's substrate spine;
Parts 1, 3, and 4 (and the remainder of Part 2) are pure finite-dimensional mathematics
(`root := .mathematics`) with no substrate or Living-Mind object in their statements.
Zero `sorry`, zero custom axioms (`[propext, Classical.choice, Quot.sound]`).

WHAT IS PROVEN (16 registered headline theorems, kernel-checked; zero `sorry`, standard axioms only):
1. **Part 1 — Multi-Hop Lipschitz/Contractive Transport, Global-Collapse No-Go & Subspace-Split Retrieval:**
   - `contractive_multihop_geometric_error_bound`: for any linear transport family `P r` with uniform
     Euclidean Lipschitz constant `κ ≥ 0` (`∀ r v, euclidNorm (P r *ᵥ v) ≤ κ * euclidNorm v`, covering
     contractive `κ < 1`, isometric `κ = 1`, and expansive `κ > 1`), if every 1-hop step visited along
     `w : List Rel` from `c` has Euclidean error `≤ ε` (`PathLocalErr z P step ε w c`), then:
     (a) `euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε * ∑ j : Fin w.length, κ ^ (j : ℕ)`;
     (b) `(1 - κ) * (∑ j : Fin w.length, κ ^ (j : ℕ)) = 1 - κ ^ w.length`;
     (c) at `κ = 1`, `euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε`.
   - `contractive_multihop_geometric_bound_sharp`: exact tightness witness for every `n ≥ 1`, `κ ≥ 0`,
     and `ε ≥ 0`, constructing a norm-unrestricted concept chain with exact 1-hop error `ε` whose
     `L`-hop error attains `ε * ∑ j : Fin L, κ ^ (j : ℕ)` with equality at every depth `L : ℕ`.
   - `contractive_multihop_uniform_horizon`: global-contraction (`0 ≤ κ < 1`) uniform error bound &
     nearest-neighbor margin (`≤ ε * (1 - κ ^ w.length) / (1 - κ) ≤ ε / (1 - κ)` and margin
     `≥ δ - 2 * (ε / (1 - κ)) > 0`, in both operator-order and left-to-right order).
     *(On bounded embeddings, global `κ < 1` forces deep chains onto one fixed concept; see Theorem 1d.)*
   - `contractive_horizon_collapse_and_unit_sphere_no_go`: exact structural limitation of global `κ < 1`
     horizon bounds:
     (a) under bounded embeddings (`∀ c, euclidNorm (z c) ≤ B`), `Nonempty Rel`, `Nonempty C`,
         and the global `κ < 1` horizon hypotheses (`ε / (1 - κ) < δ / 2`), there exists a concept
         `c_star` with `euclidNorm (z c_star) ≤ ε / (1 - κ)`, fixed by every relation
         (`∀ r, step r c_star = c_star`), unique within the `ε / (1 - κ)`-ball
         (`∀ c, euclidNorm (z c) ≤ ε / (1 - κ) → c = c_star`), plus a finite depth `L₀ : ℕ` such that
         EVERY chain `w` of length `≥ L₀` from ANY start `c` collapses onto `applyChain step w c = c_star`;
     (b) on unit-sphere embeddings (`∀ c, euclidNorm (z c) = 1`) with `Nonempty Rel` (`r : Rel`) and
         `|C| ≥ 2` (`c₁ ≠ c₂`), the global `κ < 1` horizon hypotheses are **inconsistent (`False`)**.
   - `subspace_split_contractive_multihop_bound`: **subspace-split** transport law on an orthogonal
     `P`-invariant split `ℝⁿ = S ⊕ N` (`Qᵀ = Q`, `Q * Q = Q`, `P r * Q = Q * P r`, `Qp := 1 - Q`)
     where `P r` is non-expansive on signal subspace `S = im Q` (1-hop signal error `≤ ε_S`) and
     `κ`-contractive (`0 ≤ κ < 1`) on nuisance fiber `N = im Qp` (1-hop nuisance error `≤ ε_N`, `0 ≤ ε_N`):
     proves exact Pythagorean split `euclidNorm e² = euclidNorm (Q *ᵥ e)² + euclidNorm (Qp *ᵥ e)²`,
     separate bounds `euclidNorm (Q *ᵥ e) ≤ w.length * ε_S` and `euclidNorm (Qp *ᵥ e) ≤ ε_N / (1 - κ)`,
     combined bound `euclidNorm e ≤ w.length * ε_S + ε_N / (1 - κ)`, AND when `ε_S = 0` and
     `ε_N / (1 - κ) < δ / 2`, uniform-in-depth unique nearest-neighbor retrieval with margin
     `≥ δ - 2 * (ε_N / (1 - κ)) > 0` for EVERY depth `L : ℕ` (both operator-order and left-to-right).
     Admits non-collapsing chains when `S ≠ 0` carries exact transport (witnessed on `S²` by a
     4-concept period-4 cycling instance in `module15_nonvacuity_witness`); at `Q = 0` it recovers
     Theorem 1c (and inherits 1d's collapse).
   - `contractive_projection_beats_isometry_witness`: concrete `n = 2` witness constructing a rank-1
     nuisance-collapsing projection `P` (`P * P = P`, `Pᵀ * P ≠ 1`, `1`-Lipschitz globally, and
     `0`-contractive on the orthogonal nuisance fiber `{v | v 0 = 0}`) that maps both clean `s` and
     noisy `s + noise` (`η > 0`) to `s` with exact `0` error in 1 step, whereas ANY orthogonal matrix
     `R` (`Rᵀ * R = 1`) preserves `euclidNorm (R *ᵥ (s + noise) - R *ᵥ s) = η > 0`, incurs exact
     error `η` whenever `R *ᵥ s = y`, and for EVERY target `y : Fin 2 → ℝ` satisfies
     `η ≤ euclidNorm (R *ᵥ s - y) + euclidNorm (R *ᵥ (s + noise) - y)` (`max ≥ η / 2 > 0`).

2. **Part 2 — Frozen-Bath Nematic Online Insertion vs. Barycentric Mean-Pull Bias (with `loheRHS` Operator Weld):**
   - `nematicInsertField_eq_neg_tangent_grad`: for symmetric `C_anc` (`C_ancᵀ = C_anc`) and unit
     `z` (`dotProduct z z = 1`), proves:
     (a) exact orthogonality `dotProduct F z = 0` and exact identity `F = ZeroNNFrontier.tangProj z g`;
     (b) exact all-direction ambient directional derivative `HasDerivAt (... (z + t • v)) (-dotProduct g v) 0`
         for EVERY `v : Fin n → ℝ`, specializing on every tangent `v ⊥ z` to `-dotProduct F v`;
     (c) exact descent rate `-dotProduct F F ≤ 0` along BOTH the tangent line `t ↦ z + t • F` AND
         the on-sphere retraction curve `t ↦ ZeroNNFrontier.sphereRetract z g t` at `t = 0`
         (strictly negative iff `F ≠ 0`).
     *(Standalone helper `nematicInsertField_eq_nematicTangentialForce` records the reduction to
     `HourglassWaist.nematicTangentialForce` when `att = 0, γ_nem = 1, γ_mean = 0`.)*
   - `nematicInsert_loheRHS_spine_weld` (`root := .rooted` on `Foundation.Rung0.loheRHS`):
     `S³ ⊂ ℍ` operator weld identifying `quatBathMean` with `meanVec`, `quatBathNematic` with
     `(nematicCov z_anc) *ᵥ quatToR4 z`, and proving `quatToR4 (loheRHS z (quatInsertGrad ...)) =
     nematicInsertField ...`, tangency `⟪loheRHS ..., z⟫ = 0`, and tangent-line (`t ↦ z + t • L`)
     energy descent rate `-‖L‖² ≤ 0`.
     *(Honest spine scope: the spine content is the generic operator identity `loheRHS_eq_loheVelocity`,
     which holds for any ambient drive `g`; `quatInsertGrad` is NOT identified with a nonnegative spine
     `Coupling` drive — see HARD BOUNDARY (iv).)*
   - `nematicInsert_zero_anchor_drift`: structural invariance (inherited from
     `ZeroNNFrontier.frozen_bath_zero_anchor_drift` & `frozen_bath_retracted_query_persistence`) under
     any `T : ℕ` steps of decoupled frozen-bath retraction: zero anchor drift, exact invariance of
     `meanVec`, `nematicCov`, `nematicCrowdingEnergy`, and `participationRatio`, and unit-sphere
     query persistence.
   - `barycentric_mean_pull_misclassification_vs_debiased_witness`: concrete `n = 2, N = 5` witness
     with two positively correlated unit prototypes (`c₁ = ![1, 0]`, `c₂ = ![3/5, 4/5]`, `⟨c₁, c₂⟩ = 3/5 > 0`),
     1-vs-4 majority-cluster skew, `γ_nem = 0` throughout, and similarity-weighted attraction
     `att = (nematicCov anc) *ᵥ c₁`:
     (i) naive barycentric insertion (`γ_nem = γ_mean = 0`) has **unique** spherical energy minimizer
         `z_naive` (both minimality AND uniqueness exported!) landing strictly closer to the WRONG
         cluster centroid `c₂` (`euclidNorm (z_naive - c₂) < euclidNorm (z_naive - c₁)`);
     (ii) bath-mean-debiased insertion (`γ_nem = 0`, `γ_mean ∈ (7/15, 61/85)`): for EVERY `γ_mean`
          in this sufficient open band `(7/15, 61/85)`, the **unique** spherical energy
          minimizer `z_deb` (both minimality AND uniqueness exported!) satisfies `0 < ⟨z_deb, c₁⟩`
          AND lands strictly closer to the TRUE centroid `c₁` than `c₂`, with exact recovery
          `z_deb(3/5) = c₁` at the correlation-matched cancellation point `γ_mean = ⟨c₁, c₂⟩ = 3/5`;
     (iii) under mutually orthogonal prototypes (`⟨c₁_orth, c₂_orth⟩ = 0`) with the exact same 1-vs-4
           majority skew, `z_orth = c₁_orth` is the **unique** spherical energy minimizer and suffers
           ZERO cross-cluster interference (`⟨z_orth, c₁_orth⟩ = 1 > 0 = ⟨z_orth, c₂_orth⟩`).

3. **Part 3 — Heteroscedastic Noise-Weighted Active Questioning (`Δ - 2η` Strictly Beats Raw `Δ`):**
   - `heteroscedastic_probe_identifies_of_margin_pos`: for `identMargin Δ η a := Δ a - 2 * η a`:
     (a) if `0 < identMargin Δ η a` and `Δ a ≤ euclidNorm (pred₁ a - pred₂ a)`, proves TWO-SIDED exact
         identification with nearest-neighbor margin `≥ identMargin Δ η a > 0`;
     (b) sharp converse: if `euclidNorm (pred₁ a - pred₂ a) = Δ a`, `0 < Δ a`, and
         `identMargin Δ η a < 0`, there exists an observation `obs` strictly inside the `η a`-ball
         around `pred₁ a` that STRICTLY MISCLASSIFIES (`euclidNorm (obs - pred₂ a) < euclidNorm (obs - pred₁ a)`).
   - `raw_delta_fails_while_margin_opt_succeeds_witness`: concrete `M = 2, n = 2` witness where
     `Δ 0 = 4 > 2 = Δ 1 > 0` (raw max-`Δ` uniquely picks Probe 0), yet Probe 0 (`identMargin = -2 < 0`)
     admits `obs_fail = ![3, 0]` strictly misclassifying, while Probe 1 (`identMargin = 1 > 0`, unique
     maximizer of `identMargin`) certifies 100% two-sided worst-case identification with margin `≥ 1`.
   - `max_identMargin_dominates_pool`: for any nonempty finite probe pool `0 < M`, proves existence
     of a margin-maximizer `a* : Fin M`, and proves EVERY maximizer `a*` certifies 100% two-sided
     worst-case identification with maximal certified margin whenever any probe has `0 < identMargin`.

4. **Part 4 — Bilinear Conjunctive Binding Breaks the Additive Superposition Obstruction:**
   - `additive_superposition_conjunctive_obstruction`: for ANY dimension `n : ℕ` and ANY embeddings
     `u_pos, u_neg, v_pos, v_neg : Fin n → ℝ`, proves `z_pp + z_nn = z_pn + z_np`, the affine diagonal
     score identity, and impossibility of linear separation on BOTH `u + v` AND the unsummed pair `(u, v)`.
   - `bilinear_binding_strictly_separates_conjunction`:
     (a) for ANY `n : ℕ` and ANY `u_pos ≠ u_neg`, `v_pos ≠ v_neg`, adjoining `outerBind u v` to `(u, v)`
         (with NO label input) admits an explicit linear readout `(W, w_u, w_v, b)` achieving exact
         unnormalized score `±M` with `M = (1/4) * euclidNorm (u_pos - u_neg)² * euclidNorm (v_pos - v_neg)² > 0`;
     (b) when antipodal (`u_neg = -u_pos`, `v_neg = -v_pos`), pure `outerBind u v` (`w_u = w_v = 0, b = 0`)
         achieves `±M0` with `M0 = euclidNorm u_pos² * euclidNorm v_pos² > 0`;
     (c) adjoining scalar `s₁ * s₂` (`s₁, s₂ ∈ {±1}`, directly encoding parity) to `u + v` achieves `±1`.

5. **Part 5 — Comprehensive Non-Vacuity Witness (`module15_nonvacuity_witness`, `root := .rooted`):**
   Simultaneously witnesses ALL 4 parts with concrete nontrivial instances, including:
   - Part 1: (i) global `κ = 1/4, ε = 5/2, δ = 10` depth-100 error/margin bound (under constant target
     `step_c := fun _ _ => 0`),
     (ii) **non-collapsing 4-concept period-4 cycling unit-sphere `S²` witness** of
     `subspace_split_contractive_multihop_bound` (`12/13` signal radius, `5/13` nuisance height,
     internal separation `δ = 6/5`, `κ = 1/2`, `ε_S = 0`, `ε_N = 5/26`, exported retrieval margin
     `≥ 28/65 > 0` for EVERY depth `L : ℕ` while cycling through all 4 distinct unit concepts
     `0, 1, 2, 3`), AND (iii) rank-1 projection beats isometry witness;
   - Part 2 (`.rooted` via `Foundation.Rung0.loheRHS`): unit-anchor `S³` weld with `qI ≠ 0`, `quatBathMean ≠ 0`,
     `quatBathNematic ≠ 0`, AND explicit nonzero tangent projections onto `q1^⊥` of ALL THREE drive terms,
     `‖L‖² = 949/2500`, tangent-line derivative `-949/2500`, `T = 5` frozen-bath invariance,
     `nematicTangentialForce` reduction, and the `γ_mean = 1/2` barycentric-bias reversal;
   - Part 3: 2-probe pool strict uniqueness `identMargin 0 < identMargin 1 = 1` + pool dominance;
   - Part 4: `n = 2` linear inseparability on BOTH `u + v` AND the pair `(u, v)`, plus direct
     instantiation of `bilinear_binding_strictly_separates_conjunction` part (a) exporting ALL FOUR
     conjunctive scores (`+4, +4, -4, -4`).

HARD BOUNDARY (do not round up):
- (i) All theorems are deterministic finite-dimensional Euclidean, variational, and algebraic laws;
      no empirical dataset accuracy, learned neural-network convergence, or statistical noise
      distribution is formalized here. References to `Z_math`, `EAR`, `E2`, `E5b`, `E7a` describe
      motivation only, not formal hypotheses.
- (ii) `contractive_multihop_geometric_bound_sharp` uses norm-unrestricted embeddings
       (`‖z k‖ = ε * ∑_{j<k} κ^j`); for `κ < 1`, consecutive gaps `ε κ^k → 0`, so the sharp instance
       does NOT satisfy `contractive_multihop_uniform_horizon`'s positive separation `hsep` (`δ > 0`).
       `contractive_multihop_uniform_horizon` is not claimed sharp under `hsep`.
- (iii) `nematicInsert_zero_anchor_drift` certifies structural invariance of the decoupled frozen-bath
        transition `(anc, q) ↦ (anc, update_q anc q)` (inherited from `ZeroNNFrontier.frozen_bath_zero_anchor_drift`
        and `frozen_bath_retracted_query_persistence`, valid for any `update_q`); it does NOT claim
        zero anchor drift under coupled anchor-query updates.
- (iv) **Honest scope of `nematicInsert_loheRHS_spine_weld` (`.rooted`):** the spine content is the
       generic operator identity `loheRHS_eq_loheVelocity`, which matches `loheRHS z g` to `-tangentProj z g`
       for ANY ambient drive `g : ℍ`. Neither `nematicInsertEnergy` nor `quatInsertGrad` is identified
       with a spine energy or spine drive: the effective anchor coupling in the descent drive
       `att - ∑_j [(γ_nem ⟪z, anc_j⟫ + γ_mean) / N] • anc_j` is `K_j = -(γ_nem ⟪z, anc_j⟫ + γ_mean) / N`,
       which is **negative (repulsive, outside `Spine.Coupling`'s `K ≥ 0` cone)** whenever `γ_nem, γ_mean ≥ 0`
       and overlaps `⟪z, anc_j⟫ ≥ 0` (e.g., `K = (-4/5, -1/2)` in `module15_nonvacuity_witness`).
       For `n ≠ 4`, `nematicInsertField` is Euclidean unit-sphere projected gradient descent (`.mathematics`).
- (v) Part 3 formalizes deterministic worst-case `ℓ²` noise-ball (`‖obs - pred‖ ≤ η`) identification
      margins for 2 hypotheses; stochastic/Bayesian active learning and `> 2`-hypothesis policies are
      outside scope.
- (vi) Part 4(c)'s scalar channel `s₁ * s₂` directly encodes parity for `±1` codes; the genuine
       representation-level separation without label access is Part 4(a)–(b), which takes raw
       embeddings `(u, v)` and their outer product `u ⊗ v` with no label input. Scores in Part 4(a)–(b)
       are unnormalized linear readout values.
- (vii) **Global contraction collapse (proved in `contractive_horizon_collapse_and_unit_sphere_no_go`):**
        under global `0 ≤ κ < 1` with `ε / (1 - κ) < δ / 2`:
        (a) for bounded embeddings (`∀ c, euclidNorm (z c) ≤ B`) with `Nonempty Rel` and `Nonempty C`,
            there is a concept `c_star` with `euclidNorm (z c_star) ≤ R := ε / (1 - κ)`, fixed by every
            `r : Rel`, unique within the `R`-ball (`∀ c, euclidNorm (z c) ≤ R → c = c_star`), onto which
            every chain of length `≥ L₀` from any start collapses (`applyChain step w c = c_star`);
        (b) on unit-sphere embeddings (`∀ c, euclidNorm (z c) = 1`) with `Nonempty Rel` (`r : Rel`) and
            `|C| ≥ 2` (`c₁ ≠ c₂`), the hypotheses are inconsistent (`False`).
- (viii) Parts 1, 3, and 4 contain NO Living Mind or substrate spine object (`root := .mathematics`);
         only `nematicInsert_loheRHS_spine_weld` (and its witness instantiation in `module15_nonvacuity_witness`)
         references `Foundation.Rung0.loheRHS`.
- (ix) In `barycentric_mean_pull_misclassification_vs_debiased_witness`, `γ_nem = 0` throughout;
       the reversal isolates bath-mean debiasing (`γ_mean`) vs. naive barycentric averaging (`γ_mean = 0`)
       without using the quadratic nematic term. Exact recovery `z_deb(3/5) = c₁` occurs at the
       correlation-matched value `γ_mean = ⟨c₁, c₂⟩ = 3/5`, while strict classification recovery with
       positive alignment is proved across the open sufficient band `γ_mean ∈ (7/15, 61/85)`.
- (x) **Existence only (no necessity and no general sufficiency) for escaping the collapse:**
      `module15_nonvacuity_witness` exhibits one bounded, unit-sphere, non-collapsing (period-4)
      instance of `subspace_split_contractive_multihop_bound` with `ε_S = 0`, `Q ≠ 0`. The theorem
      itself proves uniform-depth retrieval, not non-collapse. At `Q = 0` it reduces to
      `contractive_multihop_uniform_horizon` and inherits the collapse in
      `contractive_horizon_collapse_and_unit_sphere_no_go`. `Q ≠ 0` alone does not prevent collapse,
      e.g. when every `Q *ᵥ z c = 0`. Other non-collapsing mechanisms exist outside this module's
      certificates, e.g. an exact isometry with periodic per-hop offsets.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.HourglassNematicWaist
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.UnifiedManifoldChain

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.LivingMindZMathBridge

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.HourglassWaist
open Foundation.Rung0.UnifiedManifold
open scoped Matrix BigOperators RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ## Part 0: Euclidean (`ℓ²`) Norm & Multi-Hop Chain Primitives -/

section EuclidPrimitives

/-- Exact Euclidean (`ℓ²`) norm `√(dotProduct v v)` on `Fin n → ℝ`.
    *(Coincides definitionally with `Real.sqrt (ZeroNNFrontier.normSq v)`.)* -/
noncomputable def euclidNorm {n : ℕ} (v : Fin n → ℝ) : ℝ :=
  Real.sqrt (dotProduct v v)

lemma dotProduct_self_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ dotProduct v v := by
  unfold dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

lemma euclidNorm_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ euclidNorm v :=
  Real.sqrt_nonneg _

lemma euclidNorm_sq {n : ℕ} (v : Fin n → ℝ) : euclidNorm v ^ 2 = dotProduct v v :=
  Real.sq_sqrt (dotProduct_self_nonneg v)

lemma euclidNorm_zero {n : ℕ} : euclidNorm (0 : Fin n → ℝ) = 0 := by
  simp [euclidNorm]

lemma euclidNorm_neg {n : ℕ} (v : Fin n → ℝ) : euclidNorm (-v) = euclidNorm v := by
  simp [euclidNorm]

lemma euclidNorm_sub_comm {n : ℕ} (u v : Fin n → ℝ) :
    euclidNorm (u - v) = euclidNorm (v - u) := by
  rw [← euclidNorm_neg, neg_sub]

lemma euclidNorm_smul {n : ℕ} (c : ℝ) (v : Fin n → ℝ) :
    euclidNorm (c • v) = |c| * euclidNorm v := by
  unfold euclidNorm
  have h : dotProduct (c • v) (c • v) = c ^ 2 * dotProduct v v := by
    simp only [dotProduct, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [h, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq_eq_abs]

lemma dotProduct_self_eq_zero_iff {n : ℕ} (v : Fin n → ℝ) : dotProduct v v = 0 ↔ v = 0 :=
  ZeroNNFrontier.normSq_eq_zero_iff v

lemma euclidNorm_eq_zero_iff {n : ℕ} (v : Fin n → ℝ) : euclidNorm v = 0 ↔ v = 0 := by
  unfold euclidNorm
  rw [Real.sqrt_eq_zero (dotProduct_self_nonneg v)]
  exact dotProduct_self_eq_zero_iff v

lemma euclidNorm_pos_of_ne_zero {n : ℕ} {v : Fin n → ℝ} (hv : v ≠ 0) : 0 < euclidNorm v :=
  lt_of_le_of_ne (euclidNorm_nonneg v) (fun h => hv ((euclidNorm_eq_zero_iff v).mp h.symm))

lemma dotProduct_self_pos_of_ne_zero {n : ℕ} {v : Fin n → ℝ} (hv : v ≠ 0) : 0 < dotProduct v v :=
  lt_of_le_of_ne (dotProduct_self_nonneg v) (fun h => hv ((dotProduct_self_eq_zero_iff v).mp h.symm))

lemma euclidNorm_eq_one_iff {n : ℕ} (v : Fin n → ℝ) : euclidNorm v = 1 ↔ dotProduct v v = 1 := by
  constructor
  · intro h
    rw [← euclidNorm_sq, h]; norm_num
  · intro h
    unfold euclidNorm; rw [h, Real.sqrt_one]

lemma dotProduct_le_euclidNorm_mul {n : ℕ} (u v : Fin n → ℝ) :
    dotProduct u v ≤ euclidNorm u * euclidNorm v := by
  have hcs : (dotProduct u v) ^ 2 ≤ dotProduct u u * dotProduct v v := by
    have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin n)) u v
    simpa [dotProduct, sq] using h
  have hsq : (dotProduct u v) ^ 2 ≤ (euclidNorm u * euclidNorm v) ^ 2 := by
    rw [mul_pow, euclidNorm_sq, euclidNorm_sq]
    exact hcs
  exact le_of_sq_le_sq hsq (mul_nonneg (euclidNorm_nonneg u) (euclidNorm_nonneg v))

/-- Exact Euclidean (`ℓ²`) triangle inequality `euclidNorm (u + v) ≤ euclidNorm u + euclidNorm v`. -/
lemma euclidNorm_add_le {n : ℕ} (u v : Fin n → ℝ) :
    euclidNorm (u + v) ≤ euclidNorm u + euclidNorm v := by
  have hdot_le := dotProduct_le_euclidNorm_mul u v
  have hexpand : dotProduct (u + v) (u + v) =
      dotProduct u u + 2 * dotProduct u v + dotProduct v v := by
    simp only [dotProduct, Pi.add_apply]
    have h1 : ∑ i : Fin n, (u i + v i) * (u i + v i) =
        ∑ i : Fin n, (u i * u i + 2 * (u i * v i) + v i * v i) :=
      Finset.sum_congr rfl fun i _ => by ring
    rw [h1, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  have hsq_le : euclidNorm (u + v) ^ 2 ≤ (euclidNorm u + euclidNorm v) ^ 2 := by
    rw [euclidNorm_sq, add_sq, euclidNorm_sq, euclidNorm_sq]
    linarith
  exact le_of_sq_le_sq hsq_le (add_nonneg (euclidNorm_nonneg u) (euclidNorm_nonneg v))

/-- Euclidean (`ℓ²`) triangle inequality in difference form. -/
lemma euclidNorm_sub_le {n : ℕ} (u v w : Fin n → ℝ) :
    euclidNorm (u - w) ≤ euclidNorm (u - v) + euclidNorm (v - w) := by
  have h : u - w = (u - v) + (v - w) := by abel
  rw [h]
  exact euclidNorm_add_le (u - v) (v - w)

/-- Every orthogonal matrix (`Aᵀ * A = 1`) preserves all inner products. -/
lemma orth_preserves_dotProduct {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ}
    (hA : Aᵀ * A = 1) (u v : Fin n → ℝ) :
    dotProduct (A *ᵥ u) (A *ᵥ v) = dotProduct u v := by
  calc dotProduct (A *ᵥ u) (A *ᵥ v)
      = (A *ᵥ u) ᵥ* A ⬝ᵥ v := Matrix.dotProduct_mulVec (A *ᵥ u) A v
    _ = (Aᵀ *ᵥ (A *ᵥ u)) ⬝ᵥ v := by rw [Matrix.mulVec_transpose]
    _ = ((Aᵀ * A) *ᵥ u) ⬝ᵥ v := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct u v := by rw [hA, Matrix.one_mulVec]

/-- Every orthogonal matrix (`Aᵀ * A = 1`) is an exact Euclidean (`ℓ²`) isometry. -/
lemma orth_preserves_euclidNorm {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ}
    (hA : Aᵀ * A = 1) (v : Fin n → ℝ) :
    euclidNorm (A *ᵥ v) = euclidNorm v := by
  unfold euclidNorm
  rw [orth_preserves_dotProduct hA v v]

/-- Operator-composition order multi-hop relational transport matrix:
    `relChain P [] = 1`, `relChain P (r :: rest) = P r * relChain P rest`. -/
def relChain {Rel : Type*} {n : ℕ}
    (P : Rel → Matrix (Fin n) (Fin n) ℝ) : List Rel → Matrix (Fin n) (Fin n) ℝ
  | [] => 1
  | r :: rest => P r * relChain P rest

/-- Operator-composition order multi-hop ground-truth semantic map:
    `applyChain step [] c = c`, `applyChain step (r :: rest) c = step r (applyChain step rest c)`. -/
def applyChain {Rel C : Type*} (step : Rel → C → C) : List Rel → C → C
  | [], c => c
  | r :: rest, c => step r (applyChain step rest c)

/-- Chronological left-to-right multi-hop relational transport matrix:
    `relChainL P w = relChain P w.reverse`. -/
def relChainL {Rel : Type*} {n : ℕ}
    (P : Rel → Matrix (Fin n) (Fin n) ℝ) (w : List Rel) : Matrix (Fin n) (Fin n) ℝ :=
  w.foldl (fun acc r => P r * acc) 1

/-- Chronological left-to-right multi-hop ground-truth semantic map. -/
def applyChainL {Rel C : Type*} (step : Rel → C → C) (w : List Rel) (c : C) : C :=
  w.foldl (fun acc r => step r acc) c

/-- Path-local 1-hop error predicate: every `(r, s)` transition actually visited while evaluating
    `applyChain step w c` has 1-hop Euclidean transport error at most `ε`. -/
def PathLocalErr {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (P : Rel → Matrix (Fin n) (Fin n) ℝ)
    (step : Rel → C → C) (ε : ℝ) : List Rel → C → Prop
  | [], _ => True
  | r :: rest, c =>
      euclidNorm (P r *ᵥ z (applyChain step rest c) - z (step r (applyChain step rest c))) ≤ ε ∧
      PathLocalErr z P step ε rest c

lemma pathLocalErr_of_global {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (P : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε : ℝ) (h1 : ∀ (r : Rel) (c : C), euclidNorm (P r *ᵥ z c - z (step r c)) ≤ ε)
    (w : List Rel) (c : C) :
    PathLocalErr z P step ε w c := by
  induction w with
  | nil => trivial
  | cons r rest ih => exact ⟨h1 r (applyChain step rest c), ih⟩

lemma relChain_append {Rel : Type*} {n : ℕ}
    (P : Rel → Matrix (Fin n) (Fin n) ℝ) (w₁ w₂ : List Rel) :
    relChain P (w₁ ++ w₂) = relChain P w₁ * relChain P w₂ := by
  induction w₁ with
  | nil => simp [relChain]
  | cons r rest ih =>
    simp only [List.cons_append, relChain, ih, Matrix.mul_assoc]

lemma applyChain_append {Rel C : Type*}
    (step : Rel → C → C) (w₁ w₂ : List Rel) (c : C) :
    applyChain step (w₁ ++ w₂) c = applyChain step w₁ (applyChain step w₂ c) := by
  induction w₁ with
  | nil => rfl
  | cons r rest ih =>
    simp only [List.cons_append, applyChain, ih]

lemma relChainL_eq_relChain_reverse {Rel : Type*} {n : ℕ}
    (P : Rel → Matrix (Fin n) (Fin n) ℝ) (w : List Rel) :
    relChainL P w = relChain P w.reverse := by
  have haux : ∀ (u : List Rel) (acc : Matrix (Fin n) (Fin n) ℝ),
      u.foldl (fun a r => P r * a) acc = relChain P u.reverse * acc := by
    intro u
    induction u with
    | nil => intro acc; simp [relChain]
    | cons r rest ih =>
      intro acc
      simp only [List.foldl_cons, List.reverse_cons, relChain_append, relChain,
        Matrix.mul_one, ih, Matrix.mul_assoc]
  simpa [relChainL] using haux w 1

lemma applyChainL_eq_applyChain_reverse {Rel C : Type*}
    (step : Rel → C → C) (w : List Rel) (c : C) :
    applyChainL step w c = applyChain step w.reverse c := by
  unfold applyChainL
  induction w generalizing c with
  | nil => rfl
  | cons r rest ih =>
    simp only [List.foldl_cons, List.reverse_cons, applyChain_append, applyChain, ih]

end EuclidPrimitives

/-! ## Part 1: Multi-Hop Lipschitz/Contractive Transport, Global-Collapse No-Go & Subspace-Split Retrieval -/

section Part1ContractiveTransport

lemma geomSum_fin_succ (κ : ℝ) (L : ℕ) :
    (∑ j : Fin (L + 1), κ ^ (j : ℕ)) = 1 + κ * (∑ j : Fin L, κ ^ (j : ℕ)) := by
  rw [Fin.sum_univ_succ]
  simp only [Fin.val_zero, pow_zero, Fin.val_succ, pow_succ', Finset.mul_sum]

lemma one_sub_mul_geomSum_fin (κ : ℝ) (L : ℕ) :
    (1 - κ) * (∑ j : Fin L, κ ^ (j : ℕ)) = 1 - κ ^ L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [geomSum_fin_succ]
    calc (1 - κ) * (1 + κ * ∑ j : Fin L, κ ^ (j : ℕ))
        = (1 - κ) + κ * ((1 - κ) * ∑ j : Fin L, κ ^ (j : ℕ)) := by ring
      _ = (1 - κ) + κ * (1 - κ ^ L) := by rw [ih]
      _ = 1 - κ ^ (L + 1) := by rw [pow_succ']; ring

/-- **Theorem 1a — Path-Local Multi-Hop Lipschitz Geometric Error Bound (`κ ≥ 0`).**
    If every linear transport operator `P r` has uniform Euclidean Lipschitz constant `κ ≥ 0`
    (`∀ r v, euclidNorm (P r *ᵥ v) ≤ κ * euclidNorm v`, covering contractive `κ < 1`, isometric
    `κ = 1`, and expansive `κ > 1`) and every 1-hop step visited along `w : List Rel` from `c` has
    error `≤ ε`, then:
    (a) `euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε * ∑ j : Fin w.length, κ ^ (j : ℕ)`;
    (b) `(1 - κ) * (∑ j : Fin w.length, κ ^ (j : ℕ)) = 1 - κ ^ w.length`;
    (c) at `κ = 1`, `euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε`. -/
theorem contractive_multihop_geometric_error_bound {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (P : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (κ ε : ℝ) (hκ : 0 ≤ κ)
    (hLip : ∀ (r : Rel) (v : Fin n → ℝ), euclidNorm (P r *ᵥ v) ≤ κ * euclidNorm v)
    (w : List Rel) (c : C)
    (hloc : PathLocalErr z P step ε w c) :
    euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤
      ε * ∑ j : Fin w.length, κ ^ (j : ℕ) ∧
    (1 - κ) * (∑ j : Fin w.length, κ ^ (j : ℕ)) = 1 - κ ^ w.length ∧
    (κ = 1 → euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε) := by
  have hbound : euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤
      ε * ∑ j : Fin w.length, κ ^ (j : ℕ) := by
    induction w with
    | nil =>
      simp [relChain, applyChain, euclidNorm_zero]
    | cons r rest ih =>
      rcases hloc with ⟨hstep, hrest⟩
      simp only [relChain, applyChain, List.length_cons]
      rw [← Matrix.mulVec_mulVec, geomSum_fin_succ]
      have htri := euclidNorm_sub_le
        (P r *ᵥ (relChain P rest *ᵥ z c))
        (P r *ᵥ z (applyChain step rest c))
        (z (step r (applyChain step rest c)))
      have hcontr :
          euclidNorm (P r *ᵥ (relChain P rest *ᵥ z c) - P r *ᵥ z (applyChain step rest c)) ≤
            κ * euclidNorm (relChain P rest *ᵥ z c - z (applyChain step rest c)) := by
        rw [← Matrix.mulVec_sub]
        exact hLip r _
      have hih := ih hrest
      have hmul : κ * euclidNorm (relChain P rest *ᵥ z c - z (applyChain step rest c)) ≤
          κ * (ε * ∑ j : Fin rest.length, κ ^ (j : ℕ)) :=
        mul_le_mul_of_nonneg_left hih hκ
      linarith
  refine ⟨hbound, one_sub_mul_geomSum_fin κ w.length, ?_⟩
  intro h1
  have hsum1 : (∑ j : Fin w.length, κ ^ (j : ℕ)) = (w.length : ℝ) := by
    rw [h1]; simp
  rw [hsum1, mul_comm] at hbound
  exact hbound

/-- **Theorem 1b — Exact Sharpness of the Multi-Hop Lipschitz Geometric Error Bound.**
    For EVERY dimension `n ≥ 1`, Lipschitz factor `κ ≥ 0`, and 1-hop error `ε ≥ 0`, constructs an
    explicit norm-unrestricted concept chain `(C := ℕ, Rel := Unit)` with uniform Lipschitz factor
    `κ`, exact 1-hop error `ε` at every `k : ℕ`, and exact `L`-hop error
    `ε * ∑ j : Fin L, κ ^ (j : ℕ)` for `w := List.replicate L ()` at EVERY depth `L : ℕ`.
    *(Note: for `κ < 1`, consecutive gaps `ε κ^k → 0`, so this sharp instance does not satisfy a
    positive uniform pairwise separation `δ > 0`.)* -/
theorem contractive_multihop_geometric_bound_sharp {n : ℕ} (hn : 0 < n)
    {κ ε : ℝ} (hκ : 0 ≤ κ) (hε : 0 ≤ ε) :
    ∃ (z : ℕ → (Fin n → ℝ)) (P : Unit → Matrix (Fin n) (Fin n) ℝ) (step : Unit → ℕ → ℕ),
      (∀ (r : Unit) (v : Fin n → ℝ), euclidNorm (P r *ᵥ v) ≤ κ * euclidNorm v) ∧
      (∀ (r : Unit) (k : ℕ), euclidNorm (P r *ᵥ z k - z (step r k)) = ε) ∧
      (∀ L : ℕ,
        let w : List Unit := List.replicate L ()
        w.length = L ∧
        euclidNorm (relChain P w *ᵥ z 0 - z (applyChain step w 0)) =
          ε * ∑ j : Fin w.length, κ ^ (j : ℕ)) := by
  let i0 : Fin n := ⟨0, hn⟩
  let u : Fin n → ℝ := Pi.single i0 1
  have hu_dot : dotProduct u u = 1 := by
    unfold dotProduct u
    rw [Finset.sum_eq_single i0]
    · simp
    · intro j _ hne; simp [Pi.single_eq_of_ne hne]
    · intro hm; exact absurd (Finset.mem_univ i0) hm
  have hu_norm : euclidNorm u = 1 := (euclidNorm_eq_one_iff u).mpr hu_dot
  let z : ℕ → (Fin n → ℝ) := fun k => (ε * ∑ j : Fin k, κ ^ (j : ℕ)) • u
  let P : Unit → Matrix (Fin n) (Fin n) ℝ := fun _ => κ • (1 : Matrix (Fin n) (Fin n) ℝ)
  let step : Unit → ℕ → ℕ := fun _ k => k + 1
  refine ⟨z, P, step, ?_, ?_, ?_⟩
  · intro _ v
    have hmul : P () *ᵥ v = κ • v := by
      simp [P, Matrix.smul_mulVec]
    rw [hmul, euclidNorm_smul, abs_of_nonneg hκ]
  · intro _ k
    have hmul : P () *ᵥ z k = (κ * (ε * ∑ j : Fin k, κ ^ (j : ℕ))) • u := by
      simp [P, z, Matrix.smul_mulVec, smul_smul]
    have hsub : P () *ᵥ z k - z (step () k) = (-ε) • u := by
      rw [hmul]
      change (κ * (ε * ∑ j : Fin k, κ ^ (j : ℕ))) • u -
        (ε * ∑ j : Fin (k + 1), κ ^ (j : ℕ)) • u = (-ε) • u
      rw [← sub_smul, geomSum_fin_succ]
      congr 1; ring
    rw [hsub, euclidNorm_smul, hu_norm, abs_neg, abs_of_nonneg hε, mul_one]
  · intro L
    have happ_rep : ∀ m : ℕ, applyChain step (List.replicate m ()) 0 = m := by
      intro m
      induction m with
      | zero => rfl
      | succ m ih => simp only [List.replicate_succ, applyChain, ih, step]
    have hrel_rep : ∀ m : ℕ, relChain P (List.replicate m ()) = (κ ^ m) • (1 : Matrix (Fin n) (Fin n) ℝ) := by
      intro m
      induction m with
      | zero => simp [relChain]
      | succ m ih =>
        simp only [List.replicate_succ, relChain, ih, P, smul_mul_smul_comm, Matrix.mul_one, pow_succ']
    have hz0 : z 0 = 0 := by simp [z]
    refine ⟨List.length_replicate, ?_⟩
    rw [hrel_rep L, happ_rep L, List.length_replicate, hz0, Matrix.mulVec_zero, zero_sub, euclidNorm_neg]
    have hsum_nn : 0 ≤ ∑ j : Fin L, κ ^ (j : ℕ) :=
      Finset.sum_nonneg fun j _ => pow_nonneg hκ _
    change euclidNorm ((ε * ∑ j : Fin L, κ ^ (j : ℕ)) • u) = _
    rw [euclidNorm_smul, hu_norm, mul_one, abs_of_nonneg (mul_nonneg hε hsum_nn)]

/-- **Theorem 1c — Global Contractive Multi-Hop Uniform Error Bound & Nearest-Neighbor Margin (`κ < 1`).**
    When `0 ≤ κ < 1`, `0 ≤ ε`, uniform 1-hop error `≤ ε`, concept separation `δ`, and
    `ε / (1 - κ) < δ / 2`: for EVERY chain `w : List Rel` of arbitrary depth `L = w.length` and
    start concept `c : C` (in BOTH operator-order `relChain`/`applyChain` and chronological
    left-to-right order `relChainL`/`applyChainL`), the transport error is uniformly bounded by
    `ε * (1 - κ ^ w.length) / (1 - κ) ≤ ε / (1 - κ)`, and every distractor `c' ≠ target` is strictly
    farther with margin `≥ δ - 2 * (ε / (1 - κ)) > 0`.
    *(Structural caveat — see Theorem 1d: on any bounded embedding set with nonempty `Rel` and `C`,
    these global `κ < 1` hypotheses force every sufficiently deep chain onto ONE fixed concept `c_star`,
    and on unit-sphere embeddings with nonempty `Rel` and `|C| ≥ 2` they are inconsistent. For a
    subspace-split bound admitting non-collapsing unit-sphere instances, see Theorem 1e
    `subspace_split_contractive_multihop_bound`.)* -/
theorem contractive_multihop_uniform_horizon {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (P : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (κ ε δ : ℝ) (hκ0 : 0 ≤ κ) (hκ1 : κ < 1) (hε : 0 ≤ ε)
    (hLip : ∀ (r : Rel) (v : Fin n → ℝ), euclidNorm (P r *ᵥ v) ≤ κ * euclidNorm v)
    (h1 : ∀ (r : Rel) (c : C), euclidNorm (P r *ᵥ z c - z (step r c)) ≤ ε)
    (hsep : ∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂))
    (hhor : ε / (1 - κ) < δ / 2) :
    0 < δ - 2 * (ε / (1 - κ)) ∧
    (∀ (w : List Rel) (c : C),
      euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤
        ε * (1 - κ ^ w.length) / (1 - κ) ∧
      euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε / (1 - κ) ∧
      (∀ c' : C, c' ≠ applyChain step w c →
        euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) <
          euclidNorm (relChain P w *ᵥ z c - z c') ∧
        δ - 2 * (ε / (1 - κ)) ≤
          euclidNorm (relChain P w *ᵥ z c - z c') -
            euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)))) ∧
    (∀ (w : List Rel) (c : C),
      euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)) ≤
        ε * (1 - κ ^ w.length) / (1 - κ) ∧
      euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)) ≤ ε / (1 - κ) ∧
      (∀ c' : C, c' ≠ applyChainL step w c →
        euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)) <
          euclidNorm (relChainL P w *ᵥ z c - z c') ∧
        δ - 2 * (ε / (1 - κ)) ≤
          euclidNorm (relChainL P w *ᵥ z c - z c') -
            euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)))) := by
  have h1mκ : 0 < 1 - κ := by linarith
  have hmargin_pos : 0 < δ - 2 * (ε / (1 - κ)) := by linarith
  have hop : ∀ (w : List Rel) (c : C),
      euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤
        ε * (1 - κ ^ w.length) / (1 - κ) ∧
      euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε / (1 - κ) ∧
      (∀ c' : C, c' ≠ applyChain step w c →
        euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) <
          euclidNorm (relChain P w *ᵥ z c - z c') ∧
        δ - 2 * (ε / (1 - κ)) ≤
          euclidNorm (relChain P w *ᵥ z c - z c') -
            euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c))) := by
    intro w c
    obtain ⟨hgeom, hsum_id, _⟩ := contractive_multihop_geometric_error_bound z P step κ ε hκ0 hLip w c
      (pathLocalErr_of_global z P step ε h1 w c)
    have hsum_eq : (∑ j : Fin w.length, κ ^ (j : ℕ)) = (1 - κ ^ w.length) / (1 - κ) := by
      rw [eq_div_iff h1mκ.ne', mul_comm]
      exact hsum_id
    have hbound1 : euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤
        ε * (1 - κ ^ w.length) / (1 - κ) := by
      rw [hsum_eq, ← mul_div_assoc] at hgeom
      exact hgeom
    have hbound2 : euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε / (1 - κ) := by
      have hpow_nn : 0 ≤ κ ^ w.length := pow_nonneg hκ0 w.length
      have hnum_le : ε * (1 - κ ^ w.length) ≤ ε := by nlinarith
      exact le_trans hbound1 (div_le_div_of_nonneg_right hnum_le h1mκ.le)
    refine ⟨hbound1, hbound2, ?_⟩
    intro c' hne
    set target := applyChain step w c
    set v := relChain P w *ᵥ z c
    have hdist : δ ≤ euclidNorm (z target - z c') := hsep target c' hne.symm
    have htri : euclidNorm (z target - z c') ≤ euclidNorm (z target - v) + euclidNorm (v - z c') :=
      euclidNorm_sub_le (z target) v (z c')
    rw [euclidNorm_sub_comm (z target) v] at htri
    constructor <;> linarith
  refine ⟨hmargin_pos, hop, ?_⟩
  intro w c
  rw [relChainL_eq_relChain_reverse, applyChainL_eq_applyChain_reverse]
  simpa using hop w.reverse c

/-- **Theorem 1d — Global Contraction Collapse on Bounded Embeddings & Unit-Sphere Inconsistency No-Go.**
    Formalizes the exact structural limitation of global `0 ≤ κ < 1` contraction under `ε / (1 - κ) < δ / 2`:
    (a) **Universal fixed-concept collapse on bounded embeddings:** if `∀ c, euclidNorm (z c) ≤ B`
        and `Rel`, `C` are nonempty, then there exists a concept `c_star : C` with
        `euclidNorm (z c_star) ≤ ε / (1 - κ)`, fixed by every relation (`∀ r, step r c_star = c_star`),
        unique within the `ε / (1 - κ)`-ball (`∀ c, euclidNorm (z c) ≤ ε / (1 - κ) → c = c_star`),
        AND a finite depth `L₀ : ℕ` such that EVERY chain `w` of length `≥ L₀` from ANY start `c`
        collapses to `applyChain step w c = c_star`;
    (b) **Unit-sphere inconsistency:** if `∀ c, euclidNorm (z c) = 1` and there exist `r : Rel` and
        two distinct concepts `c₁ ≠ c₂`, then the global `κ < 1` horizon hypotheses are inconsistent
        (`False`). -/
theorem contractive_horizon_collapse_and_unit_sphere_no_go {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (P : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (κ ε δ : ℝ) (hκ0 : 0 ≤ κ) (hκ1 : κ < 1) (hε : 0 ≤ ε)
    (hLip : ∀ (r : Rel) (v : Fin n → ℝ), euclidNorm (P r *ᵥ v) ≤ κ * euclidNorm v)
    (h1 : ∀ (r : Rel) (c : C), euclidNorm (P r *ᵥ z c - z (step r c)) ≤ ε)
    (hsep : ∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂))
    (hhor : ε / (1 - κ) < δ / 2) :
    -- (a) Bounded embeddings force collapse of every deep chain onto one unique fixed concept c_star
    (∀ (B : ℝ), (∀ c : C, euclidNorm (z c) ≤ B) → Nonempty Rel → Nonempty C →
      ∃ c_star : C,
        euclidNorm (z c_star) ≤ ε / (1 - κ) ∧
        (∀ r : Rel, step r c_star = c_star) ∧
        (∀ c : C, euclidNorm (z c) ≤ ε / (1 - κ) → c = c_star) ∧
        ∃ L₀ : ℕ, ∀ (w : List Rel) (c : C), L₀ ≤ w.length → applyChain step w c = c_star) ∧
    -- (b) Unit-sphere embeddings with |C| ≥ 2 and nonempty Rel are inconsistent with global κ < 1 horizon
    ((∀ c : C, euclidNorm (z c) = 1) → Rel → ∀ c₁ c₂ : C, c₁ ≠ c₂ → False) := by
  have h1mκ : 0 < 1 - κ := by linarith
  set R : ℝ := ε / (1 - κ)
  have hR_nn : 0 ≤ R := div_nonneg hε h1mκ.le
  have hκR : κ * R + ε = R := by
    dsimp only [R]; field_simp [h1mκ.ne']; ring
  have hstep_norm : ∀ (r : Rel) (c : C), euclidNorm (z (step r c)) ≤ κ * euclidNorm (z c) + ε := by
    intro r c
    have htri : euclidNorm (z (step r c) - 0) ≤
        euclidNorm (z (step r c) - P r *ᵥ z c) + euclidNorm (P r *ᵥ z c - 0) :=
      euclidNorm_sub_le (z (step r c)) (P r *ᵥ z c) 0
    simp only [sub_zero] at htri
    rw [euclidNorm_sub_comm (z (step r c)) (P r *ᵥ z c)] at htri
    linarith [h1 r c, hLip r (z c)]
  have hchain_norm : ∀ (w : List Rel) (c : C),
      euclidNorm (z (applyChain step w c)) ≤ κ ^ w.length * euclidNorm (z c) + R := by
    intro w c
    induction w with
    | nil =>
      simp only [applyChain, List.length_nil, pow_zero, one_mul]
      linarith
    | cons r rest ih =>
      simp only [applyChain, List.length_cons, pow_succ']
      have hs := hstep_norm r (applyChain step rest c)
      have hmul : κ * euclidNorm (z (applyChain step rest c)) ≤
          κ * (κ ^ rest.length * euclidNorm (z c) + R) :=
        mul_le_mul_of_nonneg_left ih hκ0
      linarith
  have huniq_ball : ∀ c₁ c₂ : C,
      euclidNorm (z c₁) < δ / 2 → euclidNorm (z c₂) < δ / 2 → c₁ = c₂ := by
    intro c₁ c₂ h1b h2b
    by_contra hne
    have hd := hsep c₁ c₂ hne
    have htri : euclidNorm (z c₁ - z c₂) ≤ euclidNorm (z c₁ - 0) + euclidNorm (0 - z c₂) :=
      euclidNorm_sub_le (z c₁) 0 (z c₂)
    simp only [sub_zero, zero_sub, euclidNorm_neg] at htri
    linarith
  refine ⟨?_, ?_⟩
  · intro B hB ⟨r₀⟩ ⟨c₀⟩
    have hB0 : 0 ≤ B := le_trans (euclidNorm_nonneg (z c₀)) (hB c₀)
    have htend := tendsto_pow_atTop_nhds_zero_of_lt_one hκ0 hκ1
    have hex_L0 : ∃ L₀ : ℕ, ∀ L : ℕ, L₀ ≤ L → κ ^ L * B + R < δ / 2 := by
      rcases eq_or_lt_of_le hB0 with hBzero | hBpos
      · refine ⟨0, fun L _ => ?_⟩
        rw [← hBzero, mul_zero, zero_add]; exact hhor
      · have hη : 0 < (δ / 2 - R) / B := div_pos (by linarith) hBpos
        obtain ⟨L₀, hL₀⟩ := Metric.tendsto_atTop.mp htend _ hη
        refine ⟨L₀, fun L hL => ?_⟩
        have hlt := hL₀ L hL
        rw [Real.dist_eq, sub_zero, abs_of_nonneg (pow_nonneg hκ0 L)] at hlt
        have hmul := (lt_div_iff₀ hBpos).mp hlt
        linarith
    obtain ⟨L₀, hL₀⟩ := hex_L0
    let c_star : C := applyChain step (List.replicate L₀ r₀) c₀
    have hball_all : ∀ (w : List Rel) (c : C), L₀ ≤ w.length →
        euclidNorm (z (applyChain step w c)) < δ / 2 := by
      intro w c hw
      have hn := hchain_norm w c
      have hmul : κ ^ w.length * euclidNorm (z c) ≤ κ ^ w.length * B :=
        mul_le_mul_of_nonneg_left (hB c) (pow_nonneg hκ0 w.length)
      linarith [hL₀ w.length hw]
    have hcs_ball : euclidNorm (z c_star) < δ / 2 :=
      hball_all (List.replicate L₀ r₀) c₀ (by simp)
    have hcollapse : ∀ (w : List Rel) (c : C), L₀ ≤ w.length → applyChain step w c = c_star := by
      intro w c hw
      exact huniq_ball _ _ (hball_all w c hw) hcs_ball
    have hfix : ∀ r : Rel, step r c_star = c_star := by
      intro r
      change applyChain step (r :: List.replicate L₀ r₀) c₀ = c_star
      exact hcollapse (r :: List.replicate L₀ r₀) c₀ (by simp)
    have hcs_le_R : euclidNorm (z c_star) ≤ R := by
      by_contra hgt
      push Not at hgt
      rcases eq_or_lt_of_le hB0 with hBzero | hBpos
      · have h0 := hB c_star
        rw [← hBzero] at h0; linarith
      · have hη : 0 < (euclidNorm (z c_star) - R) / B := div_pos (by linarith) hBpos
        obtain ⟨N, hN⟩ := Metric.tendsto_atTop.mp htend _ hη
        let M := max L₀ N
        have hlt := hN M (le_max_right L₀ N)
        rw [Real.dist_eq, sub_zero, abs_of_nonneg (pow_nonneg hκ0 M)] at hlt
        have hmul := (lt_div_iff₀ hBpos).mp hlt
        have heq : applyChain step (List.replicate M r₀) c₀ = c_star :=
          hcollapse (List.replicate M r₀) c₀ (by simp [M])
        have hnb := hchain_norm (List.replicate M r₀) c₀
        rw [heq, List.length_replicate] at hnb
        have hmul2 : κ ^ M * euclidNorm (z c₀) ≤ κ ^ M * B :=
          mul_le_mul_of_nonneg_left (hB c₀) (pow_nonneg hκ0 M)
        linarith
    have huniq_R : ∀ c : C, euclidNorm (z c) ≤ R → c = c_star := fun c hc =>
      huniq_ball c c_star (lt_of_le_of_lt hc hhor) hcs_ball
    exact ⟨c_star, hcs_le_R, hfix, huniq_R, L₀, hcollapse⟩
  · intro hunit r c₁ c₂ hne
    have hsep12 : δ ≤ euclidNorm (z c₁ - z c₂) := hsep c₁ c₂ hne
    have htri : euclidNorm (z c₁ - z c₂) ≤ euclidNorm (z c₁ - 0) + euclidNorm (0 - z c₂) :=
      euclidNorm_sub_le (z c₁) 0 (z c₂)
    simp only [sub_zero, zero_sub, euclidNorm_neg, hunit c₁, hunit c₂] at htri
    have hR_lt1 : R < 1 := by linarith
    have hε_lt : ε < 1 - κ := (div_lt_one h1mκ).mp hR_lt1
    have hstep1 := hstep_norm r c₁
    rw [hunit (step r c₁), hunit c₁, mul_one] at hstep1
    linarith

/-- **Theorem 1e — Subspace-Split Multi-Hop Transport Bound (`S ⊕ N`: Non-Expansive Signal + Contractive Nuisance).**
    Sufficient subspace-split transport law on an orthogonal `P`-invariant split `ℝⁿ = S ⊕ N`
    defined by an orthogonal projector `Q` (`Qᵀ = Q`, `Q * Q = Q`, `Qp := 1 - Q`)
    commuting with every `P r` (`P r * Q = Q * P r`):
    - On the signal subspace `S = im Q`, `P r` is non-expansive (`euclidNorm (P r *ᵥ (Q *ᵥ v)) ≤ euclidNorm (Q *ᵥ v)`)
      with 1-hop signal error `≤ ε_S`;
    - On the nuisance fiber `N = im Qp`, `P r` is `κ`-contractive (`0 ≤ κ < 1`) with 1-hop nuisance error `≤ ε_N` (`0 ≤ ε_N`).
    Proves for EVERY chain `w : List Rel` and start `c : C`:
    1. Exact orthogonal Pythagorean split `euclidNorm e² = euclidNorm (Q *ᵥ e)² + euclidNorm (Qp *ᵥ e)²`;
    2. Separate bounds `euclidNorm (Q *ᵥ e) ≤ w.length * ε_S` and
       `euclidNorm (Qp *ᵥ e) ≤ ε_N * ∑ j : Fin w.length, κ ^ j ≤ ε_N / (1 - κ)`;
    3. Combined error bound `euclidNorm e ≤ w.length * ε_S + ε_N / (1 - κ)`;
    4. **Uniform-in-depth retrieval when `ε_S = 0`:** if `ε_S = 0`, `hsep`, and
       `ε_N / (1 - κ) < δ / 2`, then for EVERY depth `L = w.length` (both operator-order and
       left-to-right), `euclidNorm e ≤ ε_N / (1 - κ)` and every distractor `c' ≠ target` is strictly
       farther with margin `≥ δ - 2 * (ε_N / (1 - κ)) > 0`. Admits non-collapsing chains when `S ≠ 0`
       carries exact transport (witnessed on `S²` in `module15_nonvacuity_witness`); at `Q = 0` it
       recovers Theorem 1c (and inherits Theorem 1d's collapse). -/
theorem subspace_split_contractive_multihop_bound {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (P : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (Q : Matrix (Fin n) (Fin n) ℝ) (hQ_symm : Qᵀ = Q) (hQ_idem : Q * Q = Q)
    (hcomm : ∀ r : Rel, P r * Q = Q * P r)
    (κ ε_S ε_N : ℝ) (hκ0 : 0 ≤ κ) (hκ1 : κ < 1) (hεN : 0 ≤ ε_N)
    (hS_lip : ∀ (r : Rel) (v : Fin n → ℝ), euclidNorm (P r *ᵥ (Q *ᵥ v)) ≤ euclidNorm (Q *ᵥ v))
    (hN_lip : ∀ (r : Rel) (v : Fin n → ℝ),
      euclidNorm (P r *ᵥ ((1 - Q) *ᵥ v)) ≤ κ * euclidNorm ((1 - Q) *ᵥ v))
    (h1S : ∀ (r : Rel) (c : C), euclidNorm (Q *ᵥ (P r *ᵥ z c - z (step r c))) ≤ ε_S)
    (h1N : ∀ (r : Rel) (c : C), euclidNorm ((1 - Q) *ᵥ (P r *ᵥ z c - z (step r c))) ≤ ε_N) :
    let Qp : Matrix (Fin n) (Fin n) ℝ := 1 - Q
    (∀ (w : List Rel) (c : C),
      let e := relChain P w *ᵥ z c - z (applyChain step w c)
      euclidNorm e ^ 2 = euclidNorm (Q *ᵥ e) ^ 2 + euclidNorm (Qp *ᵥ e) ^ 2 ∧
      euclidNorm (Q *ᵥ e) ≤ (w.length : ℝ) * ε_S ∧
      euclidNorm (Qp *ᵥ e) ≤ ε_N * ∑ j : Fin w.length, κ ^ (j : ℕ) ∧
      euclidNorm (Qp *ᵥ e) ≤ ε_N / (1 - κ) ∧
      euclidNorm e ≤ (w.length : ℝ) * ε_S + ε_N / (1 - κ)) ∧
    (ε_S = 0 → ∀ (δ : ℝ),
      (∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂)) →
      ε_N / (1 - κ) < δ / 2 →
      0 < δ - 2 * (ε_N / (1 - κ)) ∧
      (∀ (w : List Rel) (c : C),
        euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε_N / (1 - κ) ∧
        ∀ c' : C, c' ≠ applyChain step w c →
          euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) <
            euclidNorm (relChain P w *ᵥ z c - z c') ∧
          δ - 2 * (ε_N / (1 - κ)) ≤
            euclidNorm (relChain P w *ᵥ z c - z c') -
              euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c))) ∧
      (∀ (w : List Rel) (c : C),
        euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)) ≤ ε_N / (1 - κ) ∧
        ∀ c' : C, c' ≠ applyChainL step w c →
          euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)) <
            euclidNorm (relChainL P w *ᵥ z c - z c') ∧
          δ - 2 * (ε_N / (1 - κ)) ≤
            euclidNorm (relChainL P w *ᵥ z c - z c') -
              euclidNorm (relChainL P w *ᵥ z c - z (applyChainL step w c)))) := by
  intro Qp
  have h1mκ : 0 < 1 - κ := by linarith
  have hcomm_perp : ∀ r : Rel, P r * Qp = Qp * P r := by
    intro r; dsimp only [Qp]
    rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul, hcomm r]
  have hsplit_vec : ∀ v : Fin n → ℝ, v = Q *ᵥ v + Qp *ᵥ v := by
    intro v; dsimp only [Qp]
    rw [Matrix.sub_mulVec, Matrix.one_mulVec]; abel
  have horth_split : ∀ v : Fin n → ℝ, dotProduct (Q *ᵥ v) (Qp *ᵥ v) = 0 := by
    intro v
    have hprod0 : Qpᵀ * Q = 0 := by
      dsimp only [Qp]
      rw [Matrix.transpose_sub, Matrix.transpose_one, hQ_symm, Matrix.sub_mul, Matrix.one_mul,
        hQ_idem, sub_self]
    calc dotProduct (Q *ᵥ v) (Qp *ᵥ v)
        = (Q *ᵥ v) ᵥ* Qp ⬝ᵥ v := Matrix.dotProduct_mulVec (Q *ᵥ v) Qp v
      _ = (Qpᵀ *ᵥ (Q *ᵥ v)) ⬝ᵥ v := by rw [Matrix.mulVec_transpose]
      _ = ((Qpᵀ * Q) *ᵥ v) ⬝ᵥ v := by rw [Matrix.mulVec_mulVec]
      _ = 0 := by rw [hprod0, Matrix.zero_mulVec, zero_dotProduct]
  have hpyth : ∀ v : Fin n → ℝ,
      euclidNorm v ^ 2 = euclidNorm (Q *ᵥ v) ^ 2 + euclidNorm (Qp *ᵥ v) ^ 2 := by
    intro v
    rw [euclidNorm_sq, euclidNorm_sq, euclidNorm_sq]
    conv_lhs => rw [hsplit_vec v]
    rw [add_dotProduct, dotProduct_add, dotProduct_add, horth_split v,
      dotProduct_comm (Qp *ᵥ v) (Q *ᵥ v), horth_split v]
    ring
  have hS_bound : ∀ (w : List Rel) (c : C),
      euclidNorm (Q *ᵥ (relChain P w *ᵥ z c - z (applyChain step w c))) ≤ (w.length : ℝ) * ε_S := by
    intro w c
    induction w with
    | nil =>
      simp [relChain, applyChain, euclidNorm_zero]
    | cons r rest ih =>
      simp only [relChain, applyChain, List.length_cons, Nat.cast_add, Nat.cast_one]
      rw [← Matrix.mulVec_mulVec]
      set prev := relChain P rest *ᵥ z c
      set tgt := z (applyChain step rest c)
      have hdecomp :
          Q *ᵥ (P r *ᵥ prev - z (step r (applyChain step rest c))) =
            P r *ᵥ (Q *ᵥ (prev - tgt)) + Q *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))) := by
        calc Q *ᵥ (P r *ᵥ prev - z (step r (applyChain step rest c)))
            = Q *ᵥ (P r *ᵥ (prev - tgt) + (P r *ᵥ tgt - z (step r (applyChain step rest c)))) := by
              congr 1; rw [Matrix.mulVec_sub]; abel
          _ = Q *ᵥ (P r *ᵥ (prev - tgt)) + Q *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))) :=
              Matrix.mulVec_add _ _ _
          _ = P r *ᵥ (Q *ᵥ (prev - tgt)) + Q *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))) := by
              rw [Matrix.mulVec_mulVec, ← hcomm r, ← Matrix.mulVec_mulVec]
      rw [hdecomp]
      have htri := euclidNorm_add_le
        (P r *ᵥ (Q *ᵥ (prev - tgt)))
        (Q *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))))
      have hl := hS_lip r (prev - tgt)
      have hr := h1S r (applyChain step rest c)
      linarith
  have hN_bound : ∀ (w : List Rel) (c : C),
      euclidNorm (Qp *ᵥ (relChain P w *ᵥ z c - z (applyChain step w c))) ≤
        ε_N * ∑ j : Fin w.length, κ ^ (j : ℕ) := by
    intro w c
    induction w with
    | nil =>
      simp [relChain, applyChain, euclidNorm_zero]
    | cons r rest ih =>
      simp only [relChain, applyChain, List.length_cons]
      rw [← Matrix.mulVec_mulVec, geomSum_fin_succ]
      set prev := relChain P rest *ᵥ z c
      set tgt := z (applyChain step rest c)
      have hdecomp :
          Qp *ᵥ (P r *ᵥ prev - z (step r (applyChain step rest c))) =
            P r *ᵥ (Qp *ᵥ (prev - tgt)) + Qp *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))) := by
        calc Qp *ᵥ (P r *ᵥ prev - z (step r (applyChain step rest c)))
            = Qp *ᵥ (P r *ᵥ (prev - tgt) + (P r *ᵥ tgt - z (step r (applyChain step rest c)))) := by
              congr 1; rw [Matrix.mulVec_sub]; abel
          _ = Qp *ᵥ (P r *ᵥ (prev - tgt)) + Qp *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))) :=
              Matrix.mulVec_add _ _ _
          _ = P r *ᵥ (Qp *ᵥ (prev - tgt)) + Qp *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))) := by
              rw [Matrix.mulVec_mulVec, ← hcomm_perp r, ← Matrix.mulVec_mulVec]
      rw [hdecomp]
      have htri := euclidNorm_add_le
        (P r *ᵥ (Qp *ᵥ (prev - tgt)))
        (Qp *ᵥ (P r *ᵥ tgt - z (step r (applyChain step rest c))))
      have hl := hN_lip r (prev - tgt)
      have hr := h1N r (applyChain step rest c)
      have hmul : κ * euclidNorm (Qp *ᵥ (prev - tgt)) ≤
          κ * (ε_N * ∑ j : Fin rest.length, κ ^ (j : ℕ)) :=
        mul_le_mul_of_nonneg_left ih hκ0
      linarith
  have hgeom_le : ∀ L : ℕ, ε_N * (∑ j : Fin L, κ ^ (j : ℕ)) ≤ ε_N / (1 - κ) := by
    intro L
    have hsum_eq : (∑ j : Fin L, κ ^ (j : ℕ)) = (1 - κ ^ L) / (1 - κ) := by
      rw [eq_div_iff h1mκ.ne', mul_comm]; exact one_sub_mul_geomSum_fin κ L
    rw [hsum_eq, ← mul_div_assoc]
    have hpow_nn : 0 ≤ κ ^ L := pow_nonneg hκ0 L
    exact div_le_div_of_nonneg_right (by nlinarith) h1mκ.le
  have hpart1 : ∀ (w : List Rel) (c : C),
      let e := relChain P w *ᵥ z c - z (applyChain step w c)
      euclidNorm e ^ 2 = euclidNorm (Q *ᵥ e) ^ 2 + euclidNorm (Qp *ᵥ e) ^ 2 ∧
      euclidNorm (Q *ᵥ e) ≤ (w.length : ℝ) * ε_S ∧
      euclidNorm (Qp *ᵥ e) ≤ ε_N * ∑ j : Fin w.length, κ ^ (j : ℕ) ∧
      euclidNorm (Qp *ᵥ e) ≤ ε_N / (1 - κ) ∧
      euclidNorm e ≤ (w.length : ℝ) * ε_S + ε_N / (1 - κ) := by
    intro w c e
    have hS := hS_bound w c
    have hN := hN_bound w c
    have hN_u := le_trans hN (hgeom_le w.length)
    have htot : euclidNorm e ≤ (w.length : ℝ) * ε_S + ε_N / (1 - κ) := by
      have htri : euclidNorm e ≤ euclidNorm (Q *ᵥ e) + euclidNorm (Qp *ᵥ e) := by
        conv_lhs => rw [hsplit_vec e]
        exact euclidNorm_add_le _ _
      linarith
    exact ⟨hpyth e, hS, hN, hN_u, htot⟩
  refine ⟨hpart1, ?_⟩
  intro hεS0 δ hsep hhor
  have hmarg : 0 < δ - 2 * (ε_N / (1 - κ)) := by linarith
  have hop : ∀ (w : List Rel) (c : C),
      euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) ≤ ε_N / (1 - κ) ∧
      ∀ c' : C, c' ≠ applyChain step w c →
        euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) <
          euclidNorm (relChain P w *ᵥ z c - z c') ∧
        δ - 2 * (ε_N / (1 - κ)) ≤
          euclidNorm (relChain P w *ᵥ z c - z c') -
            euclidNorm (relChain P w *ᵥ z c - z (applyChain step w c)) := by
    intro w c
    have he := (hpart1 w c).2.2.2.2
    rw [hεS0, mul_zero, zero_add] at he
    refine ⟨he, ?_⟩
    intro c' hne
    set target := applyChain step w c
    set v := relChain P w *ᵥ z c
    have hdist : δ ≤ euclidNorm (z target - z c') := hsep target c' hne.symm
    have htri : euclidNorm (z target - z c') ≤ euclidNorm (z target - v) + euclidNorm (v - z c') :=
      euclidNorm_sub_le (z target) v (z c')
    rw [euclidNorm_sub_comm (z target) v] at htri
    constructor <;> linarith
  refine ⟨hmarg, hop, ?_⟩
  intro w c
  rw [relChainL_eq_relChain_reverse, applyChainL_eq_applyChain_reverse]
  simpa using hop w.reverse c

/-- **Theorem 1f — Concrete Witness: Rank-1 Nuisance-Collapsing Projection Strictly Beats Every Orthogonal Isometry.**
    In `ℝ²`, the rank-1 signal projection `P = !![1, 0; 0, 0]` (`P * P = P`, `Pᵀ * P ≠ 1`,
    globally `1`-Lipschitz, and `0`-contractive on the orthogonal nuisance fiber `{v | v 0 = 0}`)
    annihilates arbitrary orthogonal nuisance noise `noise = ![0, η]` (`η > 0`) in 1 step
    (`error = 0` on both `s = ![1, 0]` and `s + noise = ![1, η]`), whereas ANY orthogonal matrix
    `R` (`Rᵀ * R = 1`) preserves `euclidNorm (R *ᵥ (s + noise) - R *ᵥ s) = η > 0`, incurs exact
    error `η` whenever `R *ᵥ s = y`, and even for an ARBITRARY compromise target `y : Fin 2 → ℝ`
    forces `η ≤ euclidNorm (R *ᵥ s - y) + euclidNorm (R *ᵥ (s + noise) - y)` (`max ≥ η / 2 > 0`). -/
theorem contractive_projection_beats_isometry_witness (η : ℝ) (hη : 0 < η) :
    let P : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]
    let s : Fin 2 → ℝ := ![1, 0]
    let noise : Fin 2 → ℝ := ![0, η]
    P * P = P ∧
    Pᵀ * P ≠ 1 ∧
    (∀ v : Fin 2 → ℝ, euclidNorm (P *ᵥ v) ≤ euclidNorm v) ∧
    (∀ v : Fin 2 → ℝ, v 0 = 0 → euclidNorm (P *ᵥ v) = 0) ∧
    dotProduct s noise = 0 ∧
    euclidNorm noise = η ∧
    euclidNorm (P *ᵥ s - s) = 0 ∧
    euclidNorm (P *ᵥ (s + noise) - s) = 0 ∧
    (∀ R : Matrix (Fin 2) (Fin 2) ℝ, Rᵀ * R = 1 →
      euclidNorm (R *ᵥ (s + noise) - R *ᵥ s) = η ∧
      (∀ y : Fin 2 → ℝ, R *ᵥ s = y → euclidNorm (R *ᵥ (s + noise) - y) = η) ∧
      (∀ y : Fin 2 → ℝ, η ≤ euclidNorm (R *ᵥ s - y) + euclidNorm (R *ᵥ (s + noise) - y) ∧
        η / 2 ≤ max (euclidNorm (R *ᵥ s - y)) (euclidNorm (R *ᵥ (s + noise) - y)))) := by
  intro P s noise
  have hPP : P * P = P := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [P, Matrix.mul_apply]
  have hnotOrth : Pᵀ * P ≠ 1 := by
    intro h
    have h11 := congrFun (congrFun h 1) 1
    simp [P, Matrix.mul_apply] at h11
  have hPv : ∀ v : Fin 2 → ℝ, P *ᵥ v = ![v 0, 0] := by
    intro v; funext i; fin_cases i <;> simp [P, Matrix.mulVec, dotProduct]
  have hLip : ∀ v : Fin 2 → ℝ, euclidNorm (P *ᵥ v) ≤ euclidNorm v := by
    intro v
    rw [hPv v]
    unfold euclidNorm
    apply Real.sqrt_le_sqrt
    simp only [dotProduct, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
      mul_zero, add_zero]
    linarith [mul_self_nonneg (v 1)]
  have hfiber : ∀ v : Fin 2 → ℝ, v 0 = 0 → euclidNorm (P *ᵥ v) = 0 := by
    intro v hv0
    rw [hPv v, hv0]
    have h0 : (![(0 : ℝ), 0] : Fin 2 → ℝ) = 0 := by
      funext i; fin_cases i <;> rfl
    rw [h0, euclidNorm_zero]
  have horth_sn : dotProduct s noise = 0 := by
    simp [s, noise, dotProduct, Fin.sum_univ_two]
  have hnoise_norm : euclidNorm noise = η := by
    unfold euclidNorm
    have hdot : dotProduct noise noise = η ^ 2 := by
      simp [noise, dotProduct, Fin.sum_univ_two]; ring
    rw [hdot, Real.sqrt_sq hη.le]
  have hPs : P *ᵥ s = s := by
    rw [hPv s]; funext i; fin_cases i <;> simp [s]
  have hPsn : P *ᵥ (s + noise) = s := by
    rw [hPv (s + noise)]; funext i; fin_cases i <;> simp [s, noise]
  refine ⟨hPP, hnotOrth, hLip, hfiber, horth_sn, hnoise_norm,
    by rw [hPs, sub_self, euclidNorm_zero], by rw [hPsn, sub_self, euclidNorm_zero], ?_⟩
  intro R hR
  have hpair : euclidNorm (R *ᵥ (s + noise) - R *ᵥ s) = η := by
    rw [← Matrix.mulVec_sub, add_sub_cancel_left, orth_preserves_euclidNorm hR, hnoise_norm]
  refine ⟨hpair, ?_, ?_⟩
  · intro y hy
    rw [← hy]; exact hpair
  · intro y
    have htri := euclidNorm_sub_le (R *ᵥ (s + noise)) y (R *ᵥ s)
    rw [hpair, euclidNorm_sub_comm y (R *ᵥ s)] at htri
    refine ⟨by linarith, ?_⟩
    have hle1 : euclidNorm (R *ᵥ s - y) ≤ max (euclidNorm (R *ᵥ s - y)) (euclidNorm (R *ᵥ (s + noise) - y)) :=
      le_max_left _ _
    have hle2 : euclidNorm (R *ᵥ (s + noise) - y) ≤ max (euclidNorm (R *ᵥ s - y)) (euclidNorm (R *ᵥ (s + noise) - y)) :=
      le_max_right _ _
    linarith

end Part1ContractiveTransport

/-! ## Part 2: Frozen-Bath Nematic Online Insertion vs. Barycentric Mean-Pull Bias (with `loheRHS` Operator Weld) -/

section Part2FrozenBathNematicInsertion

/-- Frozen-bath nematic online insertion energy on `Fin n → ℝ` against frozen anchor bath
    `(att, C_anc, m_anc)`:
      `E(z) = -⟨att, z⟩ + (γ_nem / 2) ⟨z, C_anc z⟩ + γ_mean ⟨m_anc, z⟩`. -/
noncomputable def nematicInsertEnergy {n : ℕ}
    (att : Fin n → ℝ) (C_anc : Matrix (Fin n) (Fin n) ℝ) (m_anc : Fin n → ℝ)
    (γ_nem γ_mean : ℝ) (z : Fin n → ℝ) : ℝ :=
  -dotProduct att z + (γ_nem / 2) * dotProduct z (C_anc *ᵥ z) + γ_mean * dotProduct m_anc z

/-- Negative ambient Euclidean gradient (drive vector) of `nematicInsertEnergy` for symmetric `C_anc`:
      `g(z) = att - γ_nem • (C_anc *ᵥ z) - γ_mean • m_anc`. -/
noncomputable def nematicInsertDrive {n : ℕ}
    (att : Fin n → ℝ) (C_anc : Matrix (Fin n) (Fin n) ℝ) (m_anc : Fin n → ℝ)
    (γ_nem γ_mean : ℝ) (z : Fin n → ℝ) : Fin n → ℝ :=
  att - γ_nem • (C_anc *ᵥ z) - γ_mean • m_anc

/-- Frozen-bath spherical gradient descent field (tangent projection of `nematicInsertDrive` onto `z^⊥`):
      `F(z) = g(z) - ⟨g(z), z⟩ z`. -/
noncomputable def nematicInsertField {n : ℕ}
    (att : Fin n → ℝ) (C_anc : Matrix (Fin n) (Fin n) ℝ) (m_anc : Fin n → ℝ)
    (γ_nem γ_mean : ℝ) (z : Fin n → ℝ) : Fin n → ℝ :=
  let g := nematicInsertDrive att C_anc m_anc γ_nem γ_mean z
  g - (dotProduct g z) • z

/-- Online spherical retraction update against frozen anchor bath `anc`:
    reuses `ZeroNNFrontier.sphereRetract`, `nematicCov`, and `meanVec` directly. -/
noncomputable def nematicInsertUpdate {N n : ℕ}
    (att : Fin n → ℝ) (γ_nem γ_mean η : ℝ)
    (anc : Fin N → Fin n → ℝ) (z : Fin n → ℝ) : Fin n → ℝ :=
  ZeroNNFrontier.sphereRetract z
    (nematicInsertDrive att (ZeroNNFrontier.nematicCov anc) (ZeroNNFrontier.meanVec anc)
      γ_nem γ_mean z) η

lemma nematicInsertField_eq_tangProj {n : ℕ}
    (att : Fin n → ℝ) (C_anc : Matrix (Fin n) (Fin n) ℝ) (m_anc : Fin n → ℝ)
    (γ_nem γ_mean : ℝ) (z : Fin n → ℝ) :
    nematicInsertField att C_anc m_anc γ_nem γ_mean z =
      ZeroNNFrontier.tangProj z (nematicInsertDrive att C_anc m_anc γ_nem γ_mean z) := by
  funext k
  rfl

lemma nematicInsertEnergy_expand_symm {n : ℕ}
    (att : Fin n → ℝ) (C_anc : Matrix (Fin n) (Fin n) ℝ) (hC : C_ancᵀ = C_anc)
    (m_anc : Fin n → ℝ) (γ_nem γ_mean : ℝ) (z v : Fin n → ℝ) (t : ℝ) :
    nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • v) =
      nematicInsertEnergy att C_anc m_anc γ_nem γ_mean z -
        t * dotProduct (nematicInsertDrive att C_anc m_anc γ_nem γ_mean z) v +
        (γ_nem / 2) * dotProduct v (C_anc *ᵥ v) * t ^ 2 := by
  unfold nematicInsertEnergy nematicInsertDrive
  have hsym : dotProduct z (C_anc *ᵥ v) = dotProduct (C_anc *ᵥ z) v := by
    calc dotProduct z (C_anc *ᵥ v)
        = (z ᵥ* C_anc) ⬝ᵥ v := Matrix.dotProduct_mulVec z C_anc v
      _ = (C_ancᵀ *ᵥ z) ⬝ᵥ v := by rw [Matrix.mulVec_transpose]
      _ = dotProduct (C_anc *ᵥ z) v := by rw [hC]
  have hquad :
      dotProduct (z + t • v) (C_anc *ᵥ (z + t • v)) =
        dotProduct z (C_anc *ᵥ z) + 2 * t * dotProduct (C_anc *ᵥ z) v +
          t ^ 2 * dotProduct v (C_anc *ᵥ v) := by
    rw [Matrix.mulVec_add, Matrix.mulVec_smul, add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, smul_dotProduct, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      smul_eq_mul, smul_eq_mul, hsym, dotProduct_comm v (C_anc *ᵥ z)]
    ring
  rw [hquad, dotProduct_add, dotProduct_smul, dotProduct_add, dotProduct_smul,
    sub_dotProduct, sub_dotProduct, smul_dotProduct, smul_dotProduct,
    smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul]
  ring

/-- **Theorem 2a — Exact Variational Identity, Ambient & Tangent Directional Derivatives, and
    On-Sphere Retraction Descent for `nematicInsertField`.**
    For symmetric `C_anc` (`C_ancᵀ = C_anc`) and unit `z` (`dotProduct z z = 1`):
    (a) exact orthogonality `dotProduct F z = 0` and exact identity `F = ZeroNNFrontier.tangProj z g`;
    (b) for EVERY direction `v : Fin n → ℝ`, `d/dt E(z + t v)|₀ = -⟨g, v⟩` (certifying `g = -∇E`);
    (c) for EVERY tangent vector `v` (`dotProduct v z = 0`), `d/dt E(z + t v)|₀ = -⟨F, v⟩`;
    (d) along BOTH the tangent line `t ↦ z + t • F` AND the on-sphere retraction curve
        `t ↦ ZeroNNFrontier.sphereRetract z g t`, the energy derivative at `t = 0` equals
        `-dotProduct F F ≤ 0` (strictly `< 0` iff `F ≠ 0`). -/
theorem nematicInsertField_eq_neg_tangent_grad {n : ℕ}
    (att : Fin n → ℝ) (C_anc : Matrix (Fin n) (Fin n) ℝ) (hC : C_ancᵀ = C_anc)
    (m_anc : Fin n → ℝ) (γ_nem γ_mean : ℝ) (z : Fin n → ℝ) (hz : dotProduct z z = 1) :
    let g := nematicInsertDrive att C_anc m_anc γ_nem γ_mean z
    let F := nematicInsertField att C_anc m_anc γ_nem γ_mean z
    dotProduct F z = 0 ∧
    F = ZeroNNFrontier.tangProj z g ∧
    (∀ v : Fin n → ℝ,
      HasDerivAt
        (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • v))
        (-dotProduct g v) 0) ∧
    (∀ v : Fin n → ℝ, dotProduct v z = 0 →
      HasDerivAt
        (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • v))
        (-dotProduct F v) 0) ∧
    HasDerivAt
      (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • F))
      (-dotProduct F F) 0 ∧
    HasDerivAt
      (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (ZeroNNFrontier.sphereRetract z g t))
      (-dotProduct F F) 0 ∧
    -dotProduct F F ≤ 0 ∧
    (-dotProduct F F < 0 ↔ F ≠ 0) := by
  intro g F
  have hF_tp : F = ZeroNNFrontier.tangProj z g :=
    nematicInsertField_eq_tangProj att C_anc m_anc γ_nem γ_mean z
  have horth : dotProduct F z = 0 := by
    rw [hF_tp]
    exact ZeroNNFrontier.tangProj_orthogonal z g hz
  have hderiv_any : ∀ v : Fin n → ℝ,
      HasDerivAt
        (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • v))
        (-dotProduct g v) 0 := by
    intro v
    have hfun : (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • v)) =
        fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean z -
          t * dotProduct g v + (γ_nem / 2) * dotProduct v (C_anc *ᵥ v) * t ^ 2 :=
      funext (nematicInsertEnergy_expand_symm att C_anc hC m_anc γ_nem γ_mean z v)
    rw [hfun]
    have hd0 := hasDerivAt_const (0 : ℝ) (nematicInsertEnergy att C_anc m_anc γ_nem γ_mean z)
    have hd1 := (hasDerivAt_id (0 : ℝ)).mul_const (dotProduct g v)
    have hd2 := (hasDerivAt_pow 2 (0 : ℝ)).const_mul ((γ_nem / 2) * dotProduct v (C_anc *ᵥ v))
    convert (hd0.sub hd1).add hd2 using 1
    norm_num
  have hderiv_tan : ∀ v : Fin n → ℝ, dotProduct v z = 0 →
      HasDerivAt
        (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • v))
        (-dotProduct F v) 0 := by
    intro v hv
    have hFv : dotProduct F v = dotProduct g v := by
      change dotProduct (g - (dotProduct g z) • z) v = dotProduct g v
      rw [sub_dotProduct, smul_dotProduct, smul_eq_mul, dotProduct_comm z v, hv, mul_zero, sub_zero]
    rw [hFv]
    exact hderiv_any v
  have hderiv_line : HasDerivAt
      (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (z + t • F))
      (-dotProduct F F) 0 :=
    hderiv_tan F horth
  have hderiv_retract : HasDerivAt
      (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (ZeroNNFrontier.sphereRetract z g t))
      (-dotProduct F F) 0 := by
    set s : ℝ := dotProduct F F
    have hr_expr : ∀ t : ℝ,
        ZeroNNFrontier.sphereRetract z g t =
          (1 / Real.sqrt (1 + t ^ 2 * s)) • (z + t • F) := by
      intro t
      unfold ZeroNNFrontier.sphereRetract
      dsimp only
      have hns : ZeroNNFrontier.normSq (z + t • ZeroNNFrontier.tangProj z g) = 1 + t ^ 2 * s := by
        have h := (ZeroNNFrontier.retraction_normSq_ge_one z g t hz).1
        rw [← hF_tp] at h
        exact h
      rw [hns, ← hF_tp]
    have hE_retract : ∀ t : ℝ,
        nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (ZeroNNFrontier.sphereRetract z g t) =
          (1 / Real.sqrt (1 + t ^ 2 * s)) * (-dotProduct att (z + t • F) + γ_mean * dotProduct m_anc (z + t • F)) +
          (1 / (1 + t ^ 2 * s)) * ((γ_nem / 2) * dotProduct (z + t • F) (C_anc *ᵥ (z + t • F))) := by
      intro t
      rw [hr_expr t]
      set r : ℝ := 1 / Real.sqrt (1 + t ^ 2 * s)
      have hrad_pos : 0 < 1 + t ^ 2 * s := by
        have hnn : 0 ≤ t ^ 2 * s := mul_nonneg (sq_nonneg t) (dotProduct_self_nonneg F)
        linarith
      have hr_sq : r * r = 1 / (1 + t ^ 2 * s) := by
        dsimp only [r]
        rw [one_div_mul_one_div, ← sq, Real.sq_sqrt hrad_pos.le]
      unfold nematicInsertEnergy
      rw [dotProduct_smul, dotProduct_smul, Matrix.mulVec_smul, smul_dotProduct, dotProduct_smul,
        smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul]
      calc -(r * dotProduct att (z + t • F)) +
            γ_nem / 2 * (r * (r * dotProduct (z + t • F) (C_anc *ᵥ (z + t • F)))) +
            γ_mean * (r * dotProduct m_anc (z + t • F))
          = r * (-dotProduct att (z + t • F) + γ_mean * dotProduct m_anc (z + t • F)) +
            (r * r) * ((γ_nem / 2) * dotProduct (z + t • F) (C_anc *ᵥ (z + t • F))) := by ring
        _ = _ := by rw [hr_sq]
    have hfun : (fun t : ℝ => nematicInsertEnergy att C_anc m_anc γ_nem γ_mean (ZeroNNFrontier.sphereRetract z g t)) =
        fun t : ℝ =>
          (1 / Real.sqrt (1 + t ^ 2 * s)) * (-dotProduct att (z + t • F) + γ_mean * dotProduct m_anc (z + t • F)) +
          (1 / (1 + t ^ 2 * s)) * ((γ_nem / 2) * dotProduct (z + t • F) (C_anc *ᵥ (z + t • F))) :=
      funext hE_retract
    rw [hfun]
    have hrad_d : HasDerivAt (fun t : ℝ => 1 + t ^ 2 * s) 0 0 := by
      have h := ((hasDerivAt_pow 2 (0 : ℝ)).mul_const s).const_add (1 : ℝ)
      convert h using 1; norm_num
    have hsqrt_d : HasDerivAt (fun t : ℝ => Real.sqrt (1 + t ^ 2 * s)) 0 0 := by
      have h := hrad_d.sqrt (by norm_num : (1 : ℝ) + 0 ^ 2 * s ≠ 0)
      convert h using 1; norm_num
    have hinv_sqrt_d : HasDerivAt (fun t : ℝ => 1 / Real.sqrt (1 + t ^ 2 * s)) 0 0 := by
      have h := (hasDerivAt_const (0 : ℝ) (1 : ℝ)).div hsqrt_d
        (by norm_num : Real.sqrt (1 + (0 : ℝ) ^ 2 * s) ≠ 0)
      convert h using 1; norm_num
    have hinv_rad_d : HasDerivAt (fun t : ℝ => 1 / (1 + t ^ 2 * s)) 0 0 := by
      have h := (hasDerivAt_const (0 : ℝ) (1 : ℝ)).div hrad_d
        (by norm_num : (1 : ℝ) + (0 : ℝ) ^ 2 * s ≠ 0)
      convert h using 1; norm_num
    have hlin_d : HasDerivAt
        (fun t : ℝ => -dotProduct att (z + t • F) + γ_mean * dotProduct m_anc (z + t • F))
        (-dotProduct att F + γ_mean * dotProduct m_anc F) 0 := by
      have hrew : (fun t : ℝ => -dotProduct att (z + t • F) + γ_mean * dotProduct m_anc (z + t • F)) =
          fun t : ℝ => (-dotProduct att z + γ_mean * dotProduct m_anc z) +
            t * (-dotProduct att F + γ_mean * dotProduct m_anc F) := by
        funext t
        rw [dotProduct_add, dotProduct_smul, dotProduct_add, dotProduct_smul, smul_eq_mul, smul_eq_mul]
        ring
      rw [hrew]
      have h := (hasDerivAt_const (0 : ℝ) (-dotProduct att z + γ_mean * dotProduct m_anc z)).add
        ((hasDerivAt_id (0 : ℝ)).mul_const (-dotProduct att F + γ_mean * dotProduct m_anc F))
      convert h using 1; norm_num
    have hquad_d : HasDerivAt
        (fun t : ℝ => (γ_nem / 2) * dotProduct (z + t • F) (C_anc *ᵥ (z + t • F)))
        (γ_nem * dotProduct (C_anc *ᵥ z) F) 0 := by
      have hsym : dotProduct z (C_anc *ᵥ F) = dotProduct (C_anc *ᵥ z) F := by
        calc dotProduct z (C_anc *ᵥ F)
            = (z ᵥ* C_anc) ⬝ᵥ F := Matrix.dotProduct_mulVec z C_anc F
          _ = (C_ancᵀ *ᵥ z) ⬝ᵥ F := by rw [Matrix.mulVec_transpose]
          _ = dotProduct (C_anc *ᵥ z) F := by rw [hC]
      have hrew : (fun t : ℝ => (γ_nem / 2) * dotProduct (z + t • F) (C_anc *ᵥ (z + t • F))) =
          fun t : ℝ => (γ_nem / 2) * dotProduct z (C_anc *ᵥ z) +
            t * (γ_nem * dotProduct (C_anc *ᵥ z) F) +
            ((γ_nem / 2) * dotProduct F (C_anc *ᵥ F)) * t ^ 2 := by
        funext t
        rw [Matrix.mulVec_add, Matrix.mulVec_smul, add_dotProduct, dotProduct_add, dotProduct_add,
          smul_dotProduct, smul_dotProduct, dotProduct_smul, dotProduct_smul, smul_eq_mul,
          smul_eq_mul, smul_eq_mul, smul_eq_mul, hsym, dotProduct_comm F (C_anc *ᵥ z)]
        ring
      rw [hrew]
      have hd0 := hasDerivAt_const (0 : ℝ) ((γ_nem / 2) * dotProduct z (C_anc *ᵥ z))
      have hd1 := (hasDerivAt_id (0 : ℝ)).mul_const (γ_nem * dotProduct (C_anc *ᵥ z) F)
      have hd2 := (hasDerivAt_pow 2 (0 : ℝ)).const_mul ((γ_nem / 2) * dotProduct F (C_anc *ᵥ F))
      convert (hd0.add hd1).add hd2 using 1; norm_num
    have hprod1 := hinv_sqrt_d.mul hlin_d
    have hprod2 := hinv_rad_d.mul hquad_d
    have htot := hprod1.add hprod2
    have hgF : dotProduct g F = dotProduct F F := by
      rw [hF_tp]
      exact (ZeroNNFrontier.tangProj_ascent_nonneg z g hz).1
    convert htot using 1
    have hval1 : (1 / Real.sqrt (1 + (0 : ℝ) ^ 2 * s)) = 1 := by norm_num
    have hval2 : (1 / (1 + (0 : ℝ) ^ 2 * s)) = 1 := by norm_num
    rw [hval1, hval2]
    have hexp : -dotProduct g F = -dotProduct att F + γ_mean * dotProduct m_anc F + γ_nem * dotProduct (C_anc *ᵥ z) F := by
      dsimp only [g]; unfold nematicInsertDrive
      rw [sub_dotProduct, sub_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
      ring
    linarith
  have hnonpos : -dotProduct F F ≤ 0 := by linarith [dotProduct_self_nonneg F]
  have hneg_iff : -dotProduct F F < 0 ↔ F ≠ 0 := by
    constructor
    · intro hlt h0; rw [h0] at hlt; simp at hlt
    · intro hne; linarith [dotProduct_self_pos_of_ne_zero hne]
  exact ⟨horth, hF_tp, hderiv_any, hderiv_tan, hderiv_line, hderiv_retract, hnonpos, hneg_iff⟩

/-- Exact reduction: with zero attraction (`att = 0`), `γ_nem = 1`, `γ_mean = 0`,
    `nematicInsertField` against `nematicCov anc` equals `HourglassWaist.nematicTangentialForce`. -/
lemma nematicInsertField_eq_nematicTangentialForce {N n : ℕ}
    (anc : Fin N → Fin n → ℝ) (i : Fin N) :
    nematicInsertField 0 (ZeroNNFrontier.nematicCov anc) (ZeroNNFrontier.meanVec anc) 1 0 (anc i) =
      HourglassWaist.nematicTangentialForce anc i := by
  funext k
  unfold nematicInsertField nematicInsertDrive HourglassWaist.nematicTangentialForce ZeroNNFrontier.tangProj
  simp only [zero_sub, one_smul, zero_smul, sub_zero, Pi.sub_apply, Pi.neg_apply, Pi.smul_apply,
    smul_eq_mul, neg_dotProduct]
  change -((ZeroNNFrontier.nematicCov anc *ᵥ anc i) k) -
    -(dotProduct (ZeroNNFrontier.nematicCov anc *ᵥ anc i) (anc i)) * anc i k =
    -((ZeroNNFrontier.nematicCov anc *ᵥ anc i) k -
      dotProduct (ZeroNNFrontier.nematicCov anc *ᵥ anc i) (anc i) * anc i k)
  ring

/-- Quaternion bath mean `(1 / N) ∑_j anc_j` on `ℍ`. -/
noncomputable def quatBathMean {N : ℕ} (anc : Fin N → ℍ) : ℍ :=
  ((1 / (N : ℝ)) : ℝ) • ∑ j : Fin N, anc j

/-- Quaternion frozen-bath nematic field `(1 / N) ∑_j ⟪z, anc_j⟫ anc_j` on `ℍ`. -/
noncomputable def quatBathNematic {N : ℕ} (anc : Fin N → ℍ) (z : ℍ) : ℍ :=
  ((1 / (N : ℝ)) : ℝ) • ∑ j : Fin N, inner ℝ z (anc j) • anc j

/-- Ambient Euclidean gradient of `nematicInsertEnergy` on `ℍ`:
      `∇_z E = -att + γ_nem • quatBathNematic anc z + γ_mean • quatBathMean anc`. -/
noncomputable def quatInsertGrad {N : ℕ}
    (att : ℍ) (anc : Fin N → ℍ) (γ_nem γ_mean : ℝ) (z : ℍ) : ℍ :=
  -att + γ_nem • quatBathNematic anc z + γ_mean • quatBathMean anc

/-- **Theorem 2b — Lohe-Operator Weld of Frozen-Bath Nematic Insertion on `S³ ⊂ ℍ` (`root := .rooted`).**
    On `S³ ⊂ ℍ ≅ SU(2)` (`n = 4`), for any unit quaternion `z` (`‖z‖ = 1`), any finite anchor bath
    `anc : Fin N → ℍ`, attraction `att : ℍ`, and real weights `γ_nem, γ_mean`:
    1. `quatToR4 (quatBathMean anc) = meanVec z_anc` and
       `quatToR4 (quatBathNematic anc z) = (nematicCov z_anc) *ᵥ quatToR4 z`;
    2. Exact coordinate identity via `loheRHS_eq_loheVelocity`:
       `quatToR4 (loheRHS z (quatInsertGrad att anc γ_nem γ_mean z)) =
         nematicInsertField (quatToR4 att) (nematicCov z_anc) (meanVec z_anc) γ_nem γ_mean (quatToR4 z)`;
    3. Exact tangency `⟪loheRHS z (quatInsertGrad ...), z⟫ = 0`;
    4. Exact tangent-line (`t ↦ z + t • L`) energy descent derivative `-‖L‖² ≤ 0`.
    *(Honest scope: the spine content is the generic operator identity `loheRHS_eq_loheVelocity`,
    valid for any drive `g : ℍ`; `quatInsertGrad` is NOT identified with a nonnegative spine
    `Coupling` drive — see HARD BOUNDARY (iv).)* -/
theorem nematicInsert_loheRHS_spine_weld {N : ℕ}
    (att : ℍ) (anc : Fin N → ℍ) (γ_nem γ_mean : ℝ) (z : ℍ) (hz : ‖z‖ = 1) :
    let z_anc : Fin N → Fin 4 → ℝ := fun j => quatToR4 (anc j)
    let L := Foundation.Rung0.loheRHS z (quatInsertGrad att anc γ_nem γ_mean z)
    quatToR4 (quatBathMean anc) = ZeroNNFrontier.meanVec z_anc ∧
    quatToR4 (quatBathNematic anc z) = ZeroNNFrontier.nematicCov z_anc *ᵥ quatToR4 z ∧
    quatToR4 L =
      nematicInsertField (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
        (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z) ∧
    inner ℝ L z = 0 ∧
    HasDerivAt
      (fun t : ℝ => nematicInsertEnergy (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
        (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 (z + t • L)))
      (-‖L‖ ^ 2) 0 ∧
    -‖L‖ ^ 2 ≤ 0 := by
  intro z_anc L
  have hz_inner : inner ℝ z z = 1 := by
    rw [real_inner_self_eq_norm_sq, hz]; norm_num
  have hz_dot : dotProduct (quatToR4 z) (quatToR4 z) = 1 := by
    change ZeroNNFrontier.dot (quatToR4 z) (quatToR4 z) = 1
    rw [← inner_quat_eq_dot_quatToR4, hz_inner]
  have hmean : quatToR4 (quatBathMean anc) = ZeroNNFrontier.meanVec z_anc := by
    unfold quatBathMean
    rw [quatToR4_smul, quatToR4_sum]
    funext k
    simp only [Pi.smul_apply, smul_eq_mul, Finset.sum_apply, ZeroNNFrontier.meanVec, z_anc]
    ring
  have hnem : quatToR4 (quatBathNematic anc z) = ZeroNNFrontier.nematicCov z_anc *ᵥ quatToR4 z := by
    unfold quatBathNematic
    rw [quatToR4_smul, quatToR4_sum]
    funext k
    simp only [Pi.smul_apply, smul_eq_mul, Finset.sum_apply, quatToR4_smul, Matrix.mulVec,
      dotProduct, ZeroNNFrontier.nematicCov, z_anc]
    simp_rw [inner_quat_eq_dot_quatToR4]
    unfold ZeroNNFrontier.dot
    calc (1 / (N : ℝ)) * ∑ j : Fin N, (∑ l : Fin 4, quatToR4 z l * quatToR4 (anc j) l) * quatToR4 (anc j) k
        = (1 / (N : ℝ)) * ∑ j : Fin N, ∑ l : Fin 4,
            quatToR4 z l * quatToR4 (anc j) l * quatToR4 (anc j) k := by
          congr 1; refine Finset.sum_congr rfl fun j _ => Finset.sum_mul _ _ _
      _ = (1 / (N : ℝ)) * ∑ l : Fin 4, ∑ j : Fin N,
            quatToR4 z l * quatToR4 (anc j) l * quatToR4 (anc j) k := by
          congr 1; exact Finset.sum_comm
      _ = ∑ l : Fin 4, ((∑ j : Fin N, quatToR4 (anc j) k * quatToR4 (anc j) l) / (N : ℝ)) * quatToR4 z l := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun l _ => ?_
          rw [one_div, div_eq_mul_inv, Finset.mul_sum, Finset.sum_mul, Finset.sum_mul]
          refine Finset.sum_congr rfl fun j _ => by ring
  have hgrad_neg :
      quatToR4 (quatInsertGrad att anc γ_nem γ_mean z) =
        -(nematicInsertDrive (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z)) := by
    unfold quatInsertGrad nematicInsertDrive
    rw [quatToR4_add, quatToR4_add, quatToR4_neg, quatToR4_smul, quatToR4_smul, hnem, hmean]
    funext k; simp only [Pi.add_apply, Pi.neg_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hL_eq :
      quatToR4 L =
        nematicInsertField (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z) := by
    change quatToR4 (Foundation.Rung0.loheRHS z (quatInsertGrad att anc γ_nem γ_mean z)) = _
    rw [Foundation.Rung0.loheRHS_eq_loheVelocity hz_inner]
    unfold Foundation.Rung0.loheVelocity Foundation.Rung0.tangentProj nematicInsertField
    rw [quatToR4_neg, quatToR4_sub, quatToR4_smul, inner_quat_eq_dot_quatToR4, hgrad_neg]
    funext k
    simp only [Pi.neg_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    have hnd : ZeroNNFrontier.dot
        (-(nematicInsertDrive (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z))) (quatToR4 z) =
        -(dotProduct (nematicInsertDrive (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z)) (quatToR4 z)) := by
      change dotProduct _ _ = _; exact neg_dotProduct _ _
    rw [hnd]; ring
  have hmain := nematicInsertField_eq_neg_tangent_grad (quatToR4 att)
    (ZeroNNFrontier.nematicCov z_anc) (ZeroNNFrontier.nematicCov_transpose z_anc)
    (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z) hz_dot
  have htan : inner ℝ L z = 0 := by
    rw [inner_quat_eq_dot_quatToR4, hL_eq]
    exact hmain.1
  have hnorm_eq : ‖L‖ ^ 2 = dotProduct (quatToR4 L) (quatToR4 L) := by
    rw [← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4]; rfl
  have hderiv : HasDerivAt
      (fun t : ℝ => nematicInsertEnergy (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
        (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 (z + t • L)))
      (-‖L‖ ^ 2) 0 := by
    have hrew : (fun t : ℝ => nematicInsertEnergy (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 (z + t • L))) =
        fun t : ℝ => nematicInsertEnergy (quatToR4 att) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) γ_nem γ_mean (quatToR4 z + t • quatToR4 L) := by
      funext t; rw [quatToR4_add, quatToR4_smul]
    rw [hrew, hnorm_eq, hL_eq]
    exact hmain.2.2.2.2.1
  exact ⟨hmean, hnem, hL_eq, htan, hderiv, by linarith [sq_nonneg ‖L‖]⟩

/-- **Theorem 2c — Frozen-Bath Nematic Insertion Zero Anchor Drift, Bath Moment Invariance &
    Unit-Sphere Query Persistence (Structural, Inherited from `ZeroNNFrontier`).**
    Under ANY `T : ℕ` steps of the decoupled frozen-bath retraction iteration
    `(ZeroNNFrontier.frozenBathStep (nematicInsertUpdate att γ_nem γ_mean η))^[T] (anc, q)`:
    1. Every anchor vector `anc i` has exact zero drift;
    2. `meanVec anc`, `nematicCov anc`, `HourglassWaist.nematicCrowdingEnergy anc`, and
       `HourglassWaist.participationRatio anc` are identically invariant;
    3. If `euclidNorm q = 1`, the online query stays on `S^{n-1}` (`euclidNorm q_T = 1`) for all `T`.
    *(Structural invariance of the decoupled frozen-bath transition `(anc, q) ↦ (anc, update_q anc q)`,
    inherited from `ZeroNNFrontier.frozen_bath_zero_anchor_drift` & `frozen_bath_retracted_query_persistence`.)* -/
theorem nematicInsert_zero_anchor_drift {N n : ℕ}
    (att : Fin n → ℝ) (γ_nem γ_mean η : ℝ)
    (anc : Fin N → Fin n → ℝ) (q : Fin n → ℝ) (T : ℕ) :
    let st := (ZeroNNFrontier.frozenBathStep (nematicInsertUpdate att γ_nem γ_mean η))^[T] (anc, q)
    st.1 = anc ∧
    (∀ i : Fin N, euclidNorm (st.1 i - anc i) = 0) ∧
    ZeroNNFrontier.meanVec st.1 = ZeroNNFrontier.meanVec anc ∧
    ZeroNNFrontier.nematicCov st.1 = ZeroNNFrontier.nematicCov anc ∧
    HourglassWaist.nematicCrowdingEnergy st.1 = HourglassWaist.nematicCrowdingEnergy anc ∧
    HourglassWaist.participationRatio st.1 = HourglassWaist.participationRatio anc ∧
    (euclidNorm q = 1 → euclidNorm st.2 = 1) := by
  intro st
  have hbase := ZeroNNFrontier.frozen_bath_zero_anchor_drift
    (nematicInsertUpdate att γ_nem γ_mean η) anc q T
  have hst1 : st.1 = anc := hbase.1
  have hpers : euclidNorm q = 1 → euclidNorm st.2 = 1 := by
    intro hq
    have hq_ns : ZeroNNFrontier.normSq q = 1 := (euclidNorm_eq_one_iff q).mp hq
    have hrec := ZeroNNFrontier.frozen_bath_retracted_query_persistence
      (fun a z => nematicInsertDrive att (ZeroNNFrontier.nematicCov a)
        (ZeroNNFrontier.meanVec a) γ_nem γ_mean z) η anc q hq_ns T
    exact (euclidNorm_eq_one_iff st.2).mpr hrec.2
  refine ⟨hst1, fun i => by rw [hst1, sub_self, euclidNorm_zero],
    hbase.2.2.1, hbase.2.2.2, by rw [hst1], by rw [hst1], hpers⟩

/-- Helper: for any nonzero vector `v`, `z* := (euclidNorm v)⁻¹ • v` is the UNIQUE global minimizer
    of the linear spherical energy `z ↦ -dotProduct v z` over `{z | euclidNorm z = 1}`. -/
lemma linear_sphere_energy_unique_min {n : ℕ} {v : Fin n → ℝ} (hv : v ≠ 0) :
    let z_star := (euclidNorm v)⁻¹ • v
    euclidNorm z_star = 1 ∧
    (∀ z : Fin n → ℝ, euclidNorm z = 1 →
      -dotProduct v z_star ≤ -dotProduct v z ∧
      (-dotProduct v z = -dotProduct v z_star ↔ z = z_star)) := by
  intro z_star
  have hv_pos : 0 < euclidNorm v := euclidNorm_pos_of_ne_zero hv
  have hz_norm : euclidNorm z_star = 1 := by
    dsimp only [z_star]
    rw [euclidNorm_smul, abs_of_pos (inv_pos.mpr hv_pos), inv_mul_cancel₀ hv_pos.ne']
  have hdot_star : dotProduct v z_star = euclidNorm v := by
    dsimp only [z_star]
    rw [dotProduct_smul, smul_eq_mul, ← euclidNorm_sq]
    field_simp [hv_pos.ne']
  refine ⟨hz_norm, ?_⟩
  intro z hz
  have hle : dotProduct v z ≤ euclidNorm v := by
    have h := dotProduct_le_euclidNorm_mul v z
    rw [hz, mul_one] at h; exact h
  refine ⟨by linarith, ?_⟩
  constructor
  · intro heq
    have hdz : dotProduct v z = euclidNorm v := by linarith
    have hdot_zzs : dotProduct z z_star = 1 := by
      dsimp only [z_star]
      rw [dotProduct_smul, smul_eq_mul, dotProduct_comm z v, hdz, inv_mul_cancel₀ hv_pos.ne']
    have hdiff0 : dotProduct (z - z_star) (z - z_star) = 0 := by
      rw [sub_dotProduct, dotProduct_sub, dotProduct_sub,
        (euclidNorm_eq_one_iff z).mp hz, (euclidNorm_eq_one_iff z_star).mp hz_norm,
        dotProduct_comm z_star z, hdot_zzs]
      ring
    exact sub_eq_zero.mp ((dotProduct_self_eq_zero_iff _).mp hdiff0)
  · intro h; rw [h]

/-- **Theorem 2d — Geometric Witness: Barycentric Mean-Pull Misclassification vs. Bath-Debiased
    Insertion & Orthogonal Prototype Interference Immunity (`γ_nem = 0` throughout).**
    Constructs an explicit `n = 2`, `N = 5` anchor bath with 1-vs-4 majority-cluster skew under
    similarity-weighted neighbor attraction `att = (nematicCov anc) *ᵥ c₁` (with `γ_nem = 0`,
    isolating bath-mean debiasing `γ_mean` vs. naive barycentric averaging):
    (i) **Clustered prototypes (`c₁ = ![1, 0]`, `c₂ = ![3/5, 4/5]`, `⟨c₁, c₂⟩ = 3/5 > 0`), naive
        barycentric averaging (`γ_nem = γ_mean = 0`):** `z_naive = (euclidNorm att)⁻¹ • att` is the
        **unique** spherical minimizer of `nematicInsertEnergy att C_anc m_anc 0 0` (minimality AND
        uniqueness exported) and stationary point, yet lands STRICTLY CLOSER to the WRONG centroid `c₂`
        (`euclidNorm (z_naive - c₂) < euclidNorm (z_naive - c₁)`);
    (ii) **Bath-mean-debiased insertion (`γ_nem = 0`, `γ_mean ∈ (7/15, 61/85)`):** for EVERY
         `γ_mean` in this sufficient band `(7/15, 61/85)`, `z_deb(γ_mean)` is the
         **unique** spherical minimizer of `nematicInsertEnergy att C_anc m_anc 0 γ_mean` (minimality
         AND uniqueness exported), satisfies `0 < ⟨z_deb, c₁⟩`, AND lands STRICTLY CLOSER to the TRUE
         centroid `c₁` (`euclidNorm (z_deb - c₁) < euclidNorm (z_deb - c₂)`), with exact cancellation
         `z_deb(3/5) = c₁` at `γ_mean = ⟨c₁, c₂⟩ = 3/5`;
    (iii) **Mutually orthogonal prototypes (`c₁_orth = ![1, 0]`, `c₂_orth = ![0, 1]`, `⟨c₁_orth, c₂_orth⟩ = 0`):**
          under the EXACT SAME 1-vs-4 majority skew and naive barycentric averaging (`γ_nem = γ_mean = 0`),
          `z_orth = c₁_orth` is the **unique** spherical energy minimizer and suffers ZERO cross-cluster
          interference (`⟨z_orth, c₁_orth⟩ = 1 > 0 = ⟨z_orth, c₂_orth⟩` and
          `euclidNorm (z_orth - c₁_orth) = 0 < euclidNorm (z_orth - c₂_orth)`). -/
theorem barycentric_mean_pull_misclassification_vs_debiased_witness :
    let c₁ : Fin 2 → ℝ := ![1, 0]
    let c₂ : Fin 2 → ℝ := ![3 / 5, 4 / 5]
    let anc : Fin 5 → Fin 2 → ℝ := ![c₁, c₂, c₂, c₂, c₂]
    let C_anc := ZeroNNFrontier.nematicCov anc
    let m_anc := ZeroNNFrontier.meanVec anc
    let att : Fin 2 → ℝ := C_anc *ᵥ c₁
    let z_naive : Fin 2 → ℝ := (euclidNorm att)⁻¹ • att
    let c₁_orth : Fin 2 → ℝ := ![1, 0]
    let c₂_orth : Fin 2 → ℝ := ![0, 1]
    let anc_orth : Fin 5 → Fin 2 → ℝ := ![c₁_orth, c₂_orth, c₂_orth, c₂_orth, c₂_orth]
    let C_anc_orth := ZeroNNFrontier.nematicCov anc_orth
    let m_anc_orth := ZeroNNFrontier.meanVec anc_orth
    let att_orth : Fin 2 → ℝ := C_anc_orth *ᵥ c₁_orth
    let z_orth : Fin 2 → ℝ := (euclidNorm att_orth)⁻¹ • att_orth
    -- Prototype norms & positive correlation
    euclidNorm c₁ = 1 ∧ euclidNorm c₂ = 1 ∧ dotProduct c₁ c₂ = 3 / 5 ∧ 0 < dotProduct c₁ c₂ ∧
    -- (i) Naive barycentric (γ_nem = γ_mean = 0): unique S¹ minimizer & stationary point, misclassifies to c₂
    euclidNorm z_naive = 1 ∧
    nematicInsertField att C_anc m_anc 0 0 z_naive = 0 ∧
    (∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
      nematicInsertEnergy att C_anc m_anc 0 0 z_naive ≤ nematicInsertEnergy att C_anc m_anc 0 0 z ∧
      (nematicInsertEnergy att C_anc m_anc 0 0 z = nematicInsertEnergy att C_anc m_anc 0 0 z_naive →
        z = z_naive)) ∧
    euclidNorm (z_naive - c₂) < euclidNorm (z_naive - c₁) ∧
    -- (ii) Mean-debiased insertion (γ_nem = 0, any γ_mean ∈ (7/15, 61/85)): unique S¹ minimizer, positive c₁ alignment & recovers c₁
    (∀ γ_mean : ℝ, 7 / 15 < γ_mean → γ_mean < 61 / 85 →
      let g_deb := att - γ_mean • m_anc
      let z_deb := (euclidNorm g_deb)⁻¹ • g_deb
      euclidNorm z_deb = 1 ∧
      0 < dotProduct z_deb c₁ ∧
      nematicInsertField att C_anc m_anc 0 γ_mean z_deb = 0 ∧
      (∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
        nematicInsertEnergy att C_anc m_anc 0 γ_mean z_deb ≤
          nematicInsertEnergy att C_anc m_anc 0 γ_mean z ∧
        (nematicInsertEnergy att C_anc m_anc 0 γ_mean z =
            nematicInsertEnergy att C_anc m_anc 0 γ_mean z_deb →
          z = z_deb)) ∧
      euclidNorm (z_deb - c₁) < euclidNorm (z_deb - c₂)) ∧
    ((euclidNorm (att - (3 / 5 : ℝ) • m_anc))⁻¹ • (att - (3 / 5 : ℝ) • m_anc) = c₁) ∧
    -- (iii) Orthogonal prototypes under exact same 1-vs-4 majority skew: unique S¹ minimizer & zero interference
    euclidNorm c₁_orth = 1 ∧ euclidNorm c₂_orth = 1 ∧ dotProduct c₁_orth c₂_orth = 0 ∧
    z_orth = c₁_orth ∧
    (∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
      nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z_orth ≤
        nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z ∧
      (nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z =
          nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z_orth →
        z = z_orth)) ∧
    dotProduct z_orth c₁_orth > dotProduct z_orth c₂_orth ∧
    euclidNorm (z_orth - c₁_orth) < euclidNorm (z_orth - c₂_orth) := by
  intro c₁ c₂ anc C_anc m_anc att z_naive c₁_orth c₂_orth anc_orth C_anc_orth m_anc_orth att_orth z_orth
  have hc1_dot : dotProduct c₁ c₁ = 1 := by simp [c₁, dotProduct, Fin.sum_univ_two]
  have hc2_dot : dotProduct c₂ c₂ = 1 := by simp [c₂, dotProduct, Fin.sum_univ_two]; norm_num
  have hc1_norm : euclidNorm c₁ = 1 := (euclidNorm_eq_one_iff c₁).mpr hc1_dot
  have hc2_norm : euclidNorm c₂ = 1 := (euclidNorm_eq_one_iff c₂).mpr hc2_dot
  have hc12 : dotProduct c₁ c₂ = 3 / 5 := by simp [c₁, c₂, dotProduct, Fin.sum_univ_two]
  have hm_val : m_anc = ![17 / 25, 16 / 25] := by
    funext k; fin_cases k <;>
    · simp [m_anc, ZeroNNFrontier.meanVec, anc, c₁, c₂, Fin.sum_univ_five]; norm_num
  have hatt_val : att = ![61 / 125, 48 / 125] := by
    funext k; fin_cases k <;>
    · simp [att, C_anc, ZeroNNFrontier.nematicCov, anc, c₁, c₂, Fin.sum_univ_five]; norm_num
  have hatt_ne : att ≠ 0 := by
    intro h0; have h := congrFun h0 0; rw [hatt_val] at h; norm_num at h
  have hatt_pos : 0 < euclidNorm att := euclidNorm_pos_of_ne_zero hatt_ne
  have hdist_iff : ∀ z u v : Fin 2 → ℝ, euclidNorm z = 1 → euclidNorm u = 1 → euclidNorm v = 1 →
      (euclidNorm (z - u) < euclidNorm (z - v) ↔ dotProduct z v < dotProduct z u) := by
    intro z u v hz hu hv
    have hsq_u : euclidNorm (z - u) ^ 2 = 2 - 2 * dotProduct z u := by
      rw [euclidNorm_sq, sub_dotProduct, dotProduct_sub, dotProduct_sub,
        (euclidNorm_eq_one_iff z).mp hz, (euclidNorm_eq_one_iff u).mp hu, dotProduct_comm u z]; ring
    have hsq_v : euclidNorm (z - v) ^ 2 = 2 - 2 * dotProduct z v := by
      rw [euclidNorm_sq, sub_dotProduct, dotProduct_sub, dotProduct_sub,
        (euclidNorm_eq_one_iff z).mp hz, (euclidNorm_eq_one_iff v).mp hv, dotProduct_comm v z]; ring
    constructor
    · intro hlt
      have hsq_lt : euclidNorm (z - u) ^ 2 < euclidNorm (z - v) ^ 2 := by
        nlinarith [euclidNorm_nonneg (z - u), euclidNorm_nonneg (z - v)]
      linarith
    · intro hgt
      have _ : euclidNorm (z - u) ^ 2 < euclidNorm (z - v) ^ 2 := by linarith
      nlinarith [euclidNorm_nonneg (z - u), euclidNorm_nonneg (z - v)]
  have hfield_lin : ∀ (v : Fin 2 → ℝ) (γ : ℝ), v ≠ 0 → v = att - γ • m_anc →
      nematicInsertField att C_anc m_anc 0 γ ((euclidNorm v)⁻¹ • v) = 0 := by
    intro v γ hv hv_eq
    have hv_pos : 0 < euclidNorm v := euclidNorm_pos_of_ne_zero hv
    have hdr : nematicInsertDrive att C_anc m_anc 0 γ ((euclidNorm v)⁻¹ • v) = v := by
      unfold nematicInsertDrive; simp [hv_eq]
    unfold nematicInsertField
    dsimp only
    rw [hdr, dotProduct_smul, smul_eq_mul, ← euclidNorm_sq, smul_smul]
    have hcoeff : (euclidNorm v)⁻¹ * euclidNorm v ^ 2 * (euclidNorm v)⁻¹ = 1 := by
      field_simp [hv_pos.ne']
    rw [hcoeff, one_smul, sub_self]
  -- (i) Naive barycentric (unique S¹ minimizer)
  have hmin_naive := linear_sphere_energy_unique_min hatt_ne
  have hnaive_norm : euclidNorm z_naive = 1 := hmin_naive.1
  have hnaive_field : nematicInsertField att C_anc m_anc 0 0 z_naive = 0 :=
    hfield_lin att 0 hatt_ne (by simp)
  have hnaive_min : ∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
      nematicInsertEnergy att C_anc m_anc 0 0 z_naive ≤ nematicInsertEnergy att C_anc m_anc 0 0 z ∧
      (nematicInsertEnergy att C_anc m_anc 0 0 z = nematicInsertEnergy att C_anc m_anc 0 0 z_naive →
        z = z_naive) := by
    intro z hz
    have hE : ∀ w : Fin 2 → ℝ, nematicInsertEnergy att C_anc m_anc 0 0 w = -dotProduct att w := by
      intro w; unfold nematicInsertEnergy; ring
    rw [hE, hE]
    exact ⟨(hmin_naive.2 z hz).1, ((hmin_naive.2 z hz).2).mp⟩
  have hnaive_mis : euclidNorm (z_naive - c₂) < euclidNorm (z_naive - c₁) := by
    rw [hdist_iff z_naive c₂ c₁ hnaive_norm hc2_norm hc1_norm]
    have hd1 : dotProduct z_naive c₁ = (euclidNorm att)⁻¹ * (61 / 125) := by
      dsimp only [z_naive]; rw [smul_dotProduct, smul_eq_mul, hatt_val]
      simp only [c₁, dotProduct, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
      ring
    have hd2 : dotProduct z_naive c₂ = (euclidNorm att)⁻¹ * (75 / 125) := by
      dsimp only [z_naive]; rw [smul_dotProduct, smul_eq_mul, hatt_val]
      simp only [c₂, dotProduct, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
      ring
    rw [hd1, hd2]
    exact mul_lt_mul_of_pos_left (by norm_num) (inv_pos.mpr hatt_pos)
  -- (ii) Mean-debiased insertion for any γ_mean ∈ (7/15, 61/85) (unique S¹ minimizer)
  have hdeb_all : ∀ γ_mean : ℝ, 7 / 15 < γ_mean → γ_mean < 61 / 85 →
      let g_deb := att - γ_mean • m_anc
      let z_deb := (euclidNorm g_deb)⁻¹ • g_deb
      euclidNorm z_deb = 1 ∧
      0 < dotProduct z_deb c₁ ∧
      nematicInsertField att C_anc m_anc 0 γ_mean z_deb = 0 ∧
      (∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
        nematicInsertEnergy att C_anc m_anc 0 γ_mean z_deb ≤
          nematicInsertEnergy att C_anc m_anc 0 γ_mean z ∧
        (nematicInsertEnergy att C_anc m_anc 0 γ_mean z =
            nematicInsertEnergy att C_anc m_anc 0 γ_mean z_deb →
          z = z_deb)) ∧
      euclidNorm (z_deb - c₁) < euclidNorm (z_deb - c₂) := by
    intro γ_mean hlo hhi g_deb z_deb
    have hg0 : g_deb 0 = 61 / 125 - γ_mean * (17 / 25) := by
      dsimp only [g_deb]; rw [hatt_val, hm_val]; simp
    have hg1 : g_deb 1 = 48 / 125 - γ_mean * (16 / 25) := by
      dsimp only [g_deb]; rw [hatt_val, hm_val]; simp
    have hg_ne : g_deb ≠ 0 := by
      intro h0
      have h := congrFun h0 0
      simp only [Pi.zero_apply] at h
      rw [hg0] at h
      linarith
    have hg_pos : 0 < euclidNorm g_deb := euclidNorm_pos_of_ne_zero hg_ne
    have hmin_deb := linear_sphere_energy_unique_min hg_ne
    have hdeb_norm : euclidNorm z_deb = 1 := hmin_deb.1
    have hd1_g : dotProduct g_deb c₁ = 61 / 125 - γ_mean * (17 / 25) := by
      simp [dotProduct, Fin.sum_univ_two, c₁, hg0]
    have hdeb_align : 0 < dotProduct z_deb c₁ := by
      dsimp only [z_deb]
      rw [smul_dotProduct, smul_eq_mul, hd1_g]
      exact mul_pos (inv_pos.mpr hg_pos) (by linarith)
    have hdeb_field : nematicInsertField att C_anc m_anc 0 γ_mean z_deb = 0 :=
      hfield_lin g_deb γ_mean hg_ne rfl
    have hdeb_min : ∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
        nematicInsertEnergy att C_anc m_anc 0 γ_mean z_deb ≤
          nematicInsertEnergy att C_anc m_anc 0 γ_mean z ∧
        (nematicInsertEnergy att C_anc m_anc 0 γ_mean z =
            nematicInsertEnergy att C_anc m_anc 0 γ_mean z_deb →
          z = z_deb) := by
      intro z hz
      have hE : ∀ w : Fin 2 → ℝ, nematicInsertEnergy att C_anc m_anc 0 γ_mean w = -dotProduct g_deb w := by
        intro w; unfold nematicInsertEnergy; dsimp only [g_deb]
        rw [sub_dotProduct, smul_dotProduct, smul_eq_mul]; ring
      rw [hE, hE]
      exact ⟨(hmin_deb.2 z hz).1, ((hmin_deb.2 z hz).2).mp⟩
    have hdeb_ok : euclidNorm (z_deb - c₁) < euclidNorm (z_deb - c₂) := by
      rw [hdist_iff z_deb c₁ c₂ hdeb_norm hc1_norm hc2_norm]
      have hd2 : dotProduct g_deb c₂ = 75 / 125 - γ_mean * (23 / 25) := by
        simp only [dotProduct, Fin.sum_univ_two, c₂, Matrix.cons_val_zero, Matrix.cons_val_one,
          hg0, hg1]
        ring
      have hgt : dotProduct g_deb c₂ < dotProduct g_deb c₁ := by rw [hd1_g, hd2]; linarith
      dsimp only [z_deb]
      rw [smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
      exact mul_lt_mul_of_pos_left hgt (inv_pos.mpr hg_pos)
    exact ⟨hdeb_norm, hdeb_align, hdeb_field, hdeb_min, hdeb_ok⟩
  have hdeb_exact : (euclidNorm (att - (3 / 5 : ℝ) • m_anc))⁻¹ • (att - (3 / 5 : ℝ) • m_anc) = c₁ := by
    have hvec : att - (3 / 5 : ℝ) • m_anc = (2 / 25 : ℝ) • c₁ := by
      funext k; fin_cases k <;> (rw [hatt_val, hm_val]; simp [c₁]; norm_num)
    rw [hvec, euclidNorm_smul, hc1_norm, mul_one, abs_of_pos (by norm_num : (0 : ℝ) < 2 / 25),
      smul_smul]
    norm_num
  -- (iii) Orthogonal prototypes under exact same 1-vs-4 skew (unique S¹ minimizer)
  have hco1_dot : dotProduct c₁_orth c₁_orth = 1 := hc1_dot
  have hco2_dot : dotProduct c₂_orth c₂_orth = 1 := by simp [c₂_orth, dotProduct, Fin.sum_univ_two]
  have hco1_norm : euclidNorm c₁_orth = 1 := (euclidNorm_eq_one_iff c₁_orth).mpr hco1_dot
  have hco2_norm : euclidNorm c₂_orth = 1 := (euclidNorm_eq_one_iff c₂_orth).mpr hco2_dot
  have hco12 : dotProduct c₁_orth c₂_orth = 0 := by simp [c₁_orth, c₂_orth, dotProduct, Fin.sum_univ_two]
  have hatt_orth_val : att_orth = (1 / 5 : ℝ) • c₁_orth := by
    funext k; fin_cases k <;>
    · simp [att_orth, C_anc_orth, ZeroNNFrontier.nematicCov, anc_orth, c₁_orth, c₂_orth, Fin.sum_univ_five]
  have hatt_orth_ne : att_orth ≠ 0 := by
    intro h0; have h := congrFun h0 0; rw [hatt_orth_val] at h; simp [c₁_orth] at h
  have hmin_orth := linear_sphere_energy_unique_min hatt_orth_ne
  have horth_min : ∀ z : Fin 2 → ℝ, euclidNorm z = 1 →
      nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z_orth ≤
        nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z ∧
      (nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z =
          nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 z_orth →
        z = z_orth) := by
    intro z hz
    have hE : ∀ w : Fin 2 → ℝ,
        nematicInsertEnergy att_orth C_anc_orth m_anc_orth 0 0 w = -dotProduct att_orth w := by
      intro w; unfold nematicInsertEnergy; ring
    rw [hE, hE]
    exact ⟨(hmin_orth.2 z hz).1, ((hmin_orth.2 z hz).2).mp⟩
  have hz_orth_eq : z_orth = c₁_orth := by
    dsimp only [z_orth]
    rw [hatt_orth_val, euclidNorm_smul, hco1_norm, mul_one,
      abs_of_pos (by norm_num : (0 : ℝ) < 1 / 5), smul_smul]
    norm_num
  have horth_gt : dotProduct z_orth c₁_orth > dotProduct z_orth c₂_orth := by
    rw [hz_orth_eq, hco1_dot, hco12]; norm_num
  have horth_dist : euclidNorm (z_orth - c₁_orth) < euclidNorm (z_orth - c₂_orth) := by
    rw [hdist_iff z_orth c₁_orth c₂_orth (by rw [hz_orth_eq]; exact hco1_norm) hco1_norm hco2_norm]
    exact horth_gt
  exact ⟨hc1_norm, hc2_norm, hc12, by rw [hc12]; norm_num, hnaive_norm, hnaive_field, hnaive_min, hnaive_mis,
    hdeb_all, hdeb_exact, hco1_norm, hco2_norm, hco12, hz_orth_eq, horth_min, horth_gt, horth_dist⟩

end Part2FrozenBathNematicInsertion

/-! ## Part 3: Heteroscedastic Noise-Weighted Active Questioning (`Δ - 2η` Strictly Beats Raw `Δ`) -/

section Part3HeteroscedasticActiveQuestioning

/-- Worst-case deterministic identification margin `Δ a - 2 * η a` for probe `a : Fin M`. -/
def identMargin {M : ℕ} (Δ η : Fin M → ℝ) (a : Fin M) : ℝ :=
  Δ a - 2 * η a

/-- **Theorem 3a — Sharp Two-Sided Identification Criterion for Heteroscedastic Probes.**
    (a) **Sufficiency (two-sided):** if `0 < identMargin Δ η a` and `Δ a ≤ euclidNorm (pred₁ a - pred₂ a)`,
        then ANY `η a`-noisy observation of Hypothesis 1 (resp. Hypothesis 2) is strictly closer to
        `pred₁ a` (resp. `pred₂ a`) with nearest-neighbor margin `≥ identMargin Δ η a > 0`;
    (b) **Sharp converse:** if `euclidNorm (pred₁ a - pred₂ a) = Δ a`, `0 < Δ a`, and
        `identMargin Δ η a < 0`, there EXISTS an observation `obs` strictly inside the `η a`-ball
        around `pred₁ a` (`euclidNorm (obs - pred₁ a) < η a`) that STRICTLY MISCLASSIFIES
        (`euclidNorm (obs - pred₂ a) < euclidNorm (obs - pred₁ a)`). -/
theorem heteroscedastic_probe_identifies_of_margin_pos {M n : ℕ}
    (Δ η : Fin M → ℝ) (pred₁ pred₂ : Fin M → (Fin n → ℝ)) (a : Fin M) :
    (0 < identMargin Δ η a → Δ a ≤ euclidNorm (pred₁ a - pred₂ a) →
      ∀ obs : Fin n → ℝ,
        (euclidNorm (obs - pred₁ a) ≤ η a →
          euclidNorm (obs - pred₁ a) < euclidNorm (obs - pred₂ a) ∧
          identMargin Δ η a ≤ euclidNorm (obs - pred₂ a) - euclidNorm (obs - pred₁ a)) ∧
        (euclidNorm (obs - pred₂ a) ≤ η a →
          euclidNorm (obs - pred₂ a) < euclidNorm (obs - pred₁ a) ∧
          identMargin Δ η a ≤ euclidNorm (obs - pred₁ a) - euclidNorm (obs - pred₂ a))) ∧
    (euclidNorm (pred₁ a - pred₂ a) = Δ a → 0 < Δ a → identMargin Δ η a < 0 →
      ∃ obs : Fin n → ℝ,
        euclidNorm (obs - pred₁ a) < η a ∧
        euclidNorm (obs - pred₂ a) < euclidNorm (obs - pred₁ a)) := by
  refine ⟨?_, ?_⟩
  · intro hmarg hsep obs
    unfold identMargin at hmarg ⊢
    have htri := euclidNorm_sub_le (pred₁ a) obs (pred₂ a)
    rw [euclidNorm_sub_comm (pred₁ a) obs] at htri
    constructor
    · intro hobs1
      constructor <;> linarith
    · intro hobs2
      constructor <;> linarith
  · intro hsep hΔ hneg
    unfold identMargin at hneg
    set δ_ex : ℝ := min (1 / 2 : ℝ) ((η a - Δ a / 2) / (2 * Δ a))
    have hδ_pos : 0 < δ_ex := lt_min (by norm_num) (div_pos (by linarith) (by linarith))
    have hδ_le_half : δ_ex ≤ 1 / 2 := min_le_left _ _
    have hδ_le_rhs : δ_ex ≤ (η a - Δ a / 2) / (2 * Δ a) := min_le_right _ _
    set t : ℝ := 1 / 2 + δ_ex
    have ht_gt : 1 / 2 < t := by dsimp only [t]; linarith
    have ht_le1 : t ≤ 1 := by dsimp only [t]; linarith
    have ht_pos : 0 < t := by linarith
    set obs : Fin n → ℝ := pred₁ a + t • (pred₂ a - pred₁ a)
    have hdiff1 : obs - pred₁ a = t • (pred₂ a - pred₁ a) := by
      dsimp only [obs]; abel
    have hdiff2 : obs - pred₂ a = (t - 1) • (pred₂ a - pred₁ a) := by
      dsimp only [obs]
      rw [sub_smul, one_smul]; abel
    have hnorm1 : euclidNorm (obs - pred₁ a) = t * Δ a := by
      rw [hdiff1, euclidNorm_smul, abs_of_pos ht_pos, euclidNorm_sub_comm, hsep]
    have hnorm2 : euclidNorm (obs - pred₂ a) = (1 - t) * Δ a := by
      rw [hdiff2, euclidNorm_smul, abs_of_nonpos (by linarith), neg_sub, euclidNorm_sub_comm, hsep]
    have htΔ_lt : t * Δ a < η a := by
      have h1 : δ_ex * (2 * Δ a) ≤ η a - Δ a / 2 := (le_div_iff₀ (by linarith)).mp hδ_le_rhs
      dsimp only [t]; nlinarith
    refine ⟨obs, by rw [hnorm1]; exact htΔ_lt, ?_⟩
    rw [hnorm1, hnorm2]
    nlinarith

/-- **Theorem 3b — Concrete Witness: Raw Max-`Δ` Fails While `identMargin`-Optimal Succeeds.**
    Explicit 2-probe pool (`M = 2`, `n = 2`):
    - Probe 0 has larger separation `Δ 0 = 4 > 2 = Δ 1 > 0` (uniquely chosen by raw max-`Δ`),
      yet noise `η 0 = 3` gives `identMargin Δ η 0 = -2 < 0` and explicit valid observation
      `obs_fail = ![3, 0]` (`euclidNorm (obs_fail - pred₁ 0) = 3 ≤ η 0`) strictly misclassifies
      (`euclidNorm (obs_fail - pred₂ 0) = 1 < 3 = euclidNorm (obs_fail - pred₁ 0)`);
    - Probe 1 has `η 1 = 1/2`, `identMargin Δ η 1 = 1 > 0` (unique maximizer of `identMargin`),
      certifying 100% two-sided worst-case identification with margin `≥ 1`. -/
theorem raw_delta_fails_while_margin_opt_succeeds_witness :
    let Δ : Fin 2 → ℝ := ![4, 2]
    let η : Fin 2 → ℝ := ![3, 1 / 2]
    let pred₁ : Fin 2 → (Fin 2 → ℝ) := ![![0, 0], ![0, 0]]
    let pred₂ : Fin 2 → (Fin 2 → ℝ) := ![![4, 0], ![2, 0]]
    let obs_fail : Fin 2 → ℝ := ![3, 0]
    euclidNorm (pred₁ 0 - pred₂ 0) = Δ 0 ∧
    euclidNorm (pred₁ 1 - pred₂ 1) = Δ 1 ∧
    Δ 0 > Δ 1 ∧ 0 < Δ 1 ∧
    identMargin Δ η 0 < 0 ∧
    euclidNorm (obs_fail - pred₁ 0) ≤ η 0 ∧
    euclidNorm (obs_fail - pred₂ 0) < euclidNorm (obs_fail - pred₁ 0) ∧
    0 < identMargin Δ η 1 ∧
    identMargin Δ η 0 < identMargin Δ η 1 ∧
    (∀ obs : Fin 2 → ℝ,
      (euclidNorm (obs - pred₁ 1) ≤ η 1 →
        euclidNorm (obs - pred₁ 1) < euclidNorm (obs - pred₂ 1) ∧
        1 ≤ euclidNorm (obs - pred₂ 1) - euclidNorm (obs - pred₁ 1)) ∧
      (euclidNorm (obs - pred₂ 1) ≤ η 1 →
        euclidNorm (obs - pred₂ 1) < euclidNorm (obs - pred₁ 1) ∧
        1 ≤ euclidNorm (obs - pred₁ 1) - euclidNorm (obs - pred₂ 1))) := by
  intro Δ η pred₁ pred₂ obs_fail
  have hnorm_x : ∀ x : ℝ, euclidNorm (![x, 0] : Fin 2 → ℝ) = |x| := by
    intro x
    unfold euclidNorm
    have hdot : dotProduct (![x, 0] : Fin 2 → ℝ) ![x, 0] = x ^ 2 := by
      simp [dotProduct, Fin.sum_univ_two]; ring
    rw [hdot, Real.sqrt_sq_eq_abs]
  have hp0 : euclidNorm (pred₁ 0 - pred₂ 0) = Δ 0 := by
    have hsub : pred₁ 0 - pred₂ 0 = ![(-4 : ℝ), 0] := by
      funext i; fin_cases i <;> simp [pred₁, pred₂]
    rw [hsub, hnorm_x]; simp [Δ]
  have hp1 : euclidNorm (pred₁ 1 - pred₂ 1) = Δ 1 := by
    have hsub : pred₁ 1 - pred₂ 1 = ![(-2 : ℝ), 0] := by
      funext i; fin_cases i <;> simp [pred₁, pred₂]
    rw [hsub, hnorm_x]; simp [Δ]
  have hof1 : euclidNorm (obs_fail - pred₁ 0) = 3 := by
    have hsub : obs_fail - pred₁ 0 = ![(3 : ℝ), 0] := by
      funext i; fin_cases i <;> simp [obs_fail, pred₁]
    rw [hsub, hnorm_x]; norm_num
  have hof2 : euclidNorm (obs_fail - pred₂ 0) = 1 := by
    have hsub : obs_fail - pred₂ 0 = ![(-1 : ℝ), 0] := by
      funext i; fin_cases i <;> (simp [obs_fail, pred₂]; try norm_num)
    rw [hsub, hnorm_x]; norm_num
  have hm0 : identMargin Δ η 0 = -2 := by unfold identMargin; simp [Δ, η]; norm_num
  have hm1 : identMargin Δ η 1 = 1 := by unfold identMargin; simp [Δ, η]; norm_num
  have hident1 := (heteroscedastic_probe_identifies_of_margin_pos Δ η pred₁ pred₂ 1).1
    (by rw [hm1]; norm_num) (le_of_eq hp1.symm)
  refine ⟨hp0, hp1, by simp [Δ]; norm_num, by simp [Δ], by rw [hm0]; norm_num,
    by rw [hof1]; simp [η], by rw [hof1, hof2]; norm_num,
    by rw [hm1]; norm_num, by rw [hm0, hm1]; norm_num, ?_⟩
  intro obs
  have h := hident1 obs
  rw [hm1] at h
  exact h

/-- **Theorem 3c — Certified-Margin Pool Dominance of `argmax (identMargin Δ η)`.**
    On any nonempty finite probe pool `Fin M` (`0 < M`) with `∀ a, Δ a ≤ euclidNorm (pred₁ a - pred₂ a)`:
    1. There exists a margin-maximizing probe `a_star : Fin M` (`∀ a, identMargin Δ η a ≤ identMargin Δ η a_star`);
    2. For EVERY maximizer `a_star`, whenever ANY probe `a₀ : Fin M` in the pool satisfies
       `0 < identMargin Δ η a₀`, `a_star` achieves `0 < identMargin Δ η a_star` and certifies 100%
       two-sided worst-case identification with certified lower-bound margin `≥ identMargin Δ η a_star ≥ identMargin Δ η a₀`. -/
theorem max_identMargin_dominates_pool {M n : ℕ} (hM : 0 < M)
    (Δ η : Fin M → ℝ) (pred₁ pred₂ : Fin M → (Fin n → ℝ))
    (hsep : ∀ a : Fin M, Δ a ≤ euclidNorm (pred₁ a - pred₂ a)) :
    (∃ a_star : Fin M, ∀ a : Fin M, identMargin Δ η a ≤ identMargin Δ η a_star) ∧
    (∀ a_star : Fin M, (∀ a : Fin M, identMargin Δ η a ≤ identMargin Δ η a_star) →
      (∃ a₀ : Fin M, 0 < identMargin Δ η a₀) →
      0 < identMargin Δ η a_star ∧
      (∀ obs : Fin n → ℝ,
        (euclidNorm (obs - pred₁ a_star) ≤ η a_star →
          euclidNorm (obs - pred₁ a_star) < euclidNorm (obs - pred₂ a_star) ∧
          identMargin Δ η a_star ≤ euclidNorm (obs - pred₂ a_star) - euclidNorm (obs - pred₁ a_star)) ∧
        (euclidNorm (obs - pred₂ a_star) ≤ η a_star →
          euclidNorm (obs - pred₂ a_star) < euclidNorm (obs - pred₁ a_star) ∧
          identMargin Δ η a_star ≤ euclidNorm (obs - pred₁ a_star) - euclidNorm (obs - pred₂ a_star)))) := by
  have hne : (Finset.univ : Finset (Fin M)).Nonempty :=
    ⟨⟨0, hM⟩, Finset.mem_univ _⟩
  obtain ⟨a_max, _, ha_max⟩ := Finset.exists_max_image Finset.univ (identMargin Δ η) hne
  refine ⟨⟨a_max, fun a => ha_max a (Finset.mem_univ a)⟩, ?_⟩
  intro a_star hmax ⟨a₀, ha₀⟩
  have hpos : 0 < identMargin Δ η a_star := lt_of_lt_of_le ha₀ (hmax a₀)
  exact ⟨hpos, (heteroscedastic_probe_identifies_of_margin_pos Δ η pred₁ pred₂ a_star).1 hpos (hsep a_star)⟩

end Part3HeteroscedasticActiveQuestioning

/-! ## Part 4: Bilinear Conjunctive Binding Breaks the Additive Superposition Obstruction -/

section Part4BilinearConjunctiveBinding

/-- Bilinear 2-attribute outer-product binding tensor `(u ⊗ v)_{ij} = u_i · v_j`. -/
def outerBind {n : ℕ} (u v : Fin n → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  fun i j => u i * v j

/-- Frobenius inner product on `n × n` real matrices for linear readout on `outerBind u v`. -/
def frobDot {n : ℕ} (W M : Matrix (Fin n) (Fin n) ℝ) : ℝ :=
  ∑ i : Fin n, ∑ j : Fin n, W i j * M i j

lemma frobDot_outerBind {n : ℕ} (a b u v : Fin n → ℝ) :
    frobDot (outerBind a b) (outerBind u v) = dotProduct a u * dotProduct b v := by
  unfold frobDot outerBind dotProduct
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => by ring

/-- **Theorem 4a — Additive Superposition (and Unbound Pair) Conjunctive Parity Obstruction.**
    For ANY dimension `n : ℕ` and ANY embeddings `u_pos, u_neg, v_pos, v_neg : Fin n → ℝ`:
    1. The 4 additive superpositions `z_pp = u_pos + v_pos`, `z_nn = u_neg + v_neg`,
       `z_pn = u_pos + v_neg`, `z_np = u_neg + v_pos` satisfy the exact diagonal affine identity
       `z_pp + z_nn = z_pn + z_np`;
    2. For EVERY linear readout `(w, b)` on `Fin n → ℝ`, the diagonal score sums are equal:
       `(⟨w, z_pp⟩ + b) + (⟨w, z_nn⟩ + b) = (⟨w, z_pn⟩ + b) + (⟨w, z_np⟩ + b)`;
    3. Therefore ZERO linear classifier `(w, b)` on `u + v` — and ZERO linear classifier
       `(w_u, w_v, b)` on the full unsummed pair `(u, v)` — can separate `{(+,+), (-,-)}` from
       `{(+,-), (-,+)}` (even half-strictly `> 0` vs `≤ 0`, or `< 0` vs `≥ 0`). -/
theorem additive_superposition_conjunctive_obstruction {n : ℕ}
    (u_pos u_neg v_pos v_neg : Fin n → ℝ) :
    let z_pp := u_pos + v_pos
    let z_nn := u_neg + v_neg
    let z_pn := u_pos + v_neg
    let z_np := u_neg + v_pos
    z_pp + z_nn = z_pn + z_np ∧
    (∀ (w : Fin n → ℝ) (b : ℝ),
      (dotProduct w z_pp + b) + (dotProduct w z_nn + b) =
        (dotProduct w z_pn + b) + (dotProduct w z_np + b)) ∧
    (¬ ∃ (w : Fin n → ℝ) (b : ℝ),
      0 < dotProduct w z_pp + b ∧ 0 < dotProduct w z_nn + b ∧
      dotProduct w z_pn + b ≤ 0 ∧ dotProduct w z_np + b ≤ 0) ∧
    (¬ ∃ (w : Fin n → ℝ) (b : ℝ),
      dotProduct w z_pp + b < 0 ∧ dotProduct w z_nn + b < 0 ∧
      0 ≤ dotProduct w z_pn + b ∧ 0 ≤ dotProduct w z_np + b) ∧
    (¬ ∃ (w_u w_v : Fin n → ℝ) (b : ℝ),
      0 < dotProduct w_u u_pos + dotProduct w_v v_pos + b ∧
      0 < dotProduct w_u u_neg + dotProduct w_v v_neg + b ∧
      dotProduct w_u u_pos + dotProduct w_v v_neg + b ≤ 0 ∧
      dotProduct w_u u_neg + dotProduct w_v v_pos + b ≤ 0) ∧
    (¬ ∃ (w_u w_v : Fin n → ℝ) (b : ℝ),
      dotProduct w_u u_pos + dotProduct w_v v_pos + b < 0 ∧
      dotProduct w_u u_neg + dotProduct w_v v_neg + b < 0 ∧
      0 ≤ dotProduct w_u u_pos + dotProduct w_v v_neg + b ∧
      0 ≤ dotProduct w_u u_neg + dotProduct w_v v_pos + b) := by
  intro z_pp z_nn z_pn z_np
  have haff : z_pp + z_nn = z_pn + z_np := by
    dsimp only [z_pp, z_nn, z_pn, z_np]; abel
  have hscore : ∀ (w : Fin n → ℝ) (b : ℝ),
      (dotProduct w z_pp + b) + (dotProduct w z_nn + b) =
        (dotProduct w z_pn + b) + (dotProduct w z_np + b) := by
    intro w b
    have hdot : dotProduct w z_pp + dotProduct w z_nn = dotProduct w z_pn + dotProduct w z_np := by
      rw [← dotProduct_add, ← dotProduct_add, haff]
    linarith
  refine ⟨haff, hscore, ?_, ?_, ?_, ?_⟩
  · rintro ⟨w, b, h1, h2, h3, h4⟩; linarith [hscore w b]
  · rintro ⟨w, b, h1, h2, h3, h4⟩; linarith [hscore w b]
  · rintro ⟨w_u, w_v, b, h1, h2, h3, h4⟩; linarith
  · rintro ⟨w_u, w_v, b, h1, h2, h3, h4⟩; linarith

/-- **Theorem 4b — Bilinear Conjunctive Binding Strictly Separates All 4 Conjunctive States.**
    (a) **General representation-level outer-product binding (NO label input, arbitrary dimension `n`):**
        for ANY `u_pos ≠ u_neg` and `v_pos ≠ v_neg` in `Fin n → ℝ`, adjoining the bilinear outer-product
        tensor `outerBind u v` to `(u, v)` admits an explicit linear readout `(W, w_u, w_v, b)`
        achieving exact unnormalized score `±M` with
          `M = (1 / 4) * euclidNorm (u_pos - u_neg) ^ 2 * euclidNorm (v_pos - v_neg) ^ 2 > 0`,
        evaluating to `+M` on `(u_pos, v_pos)` and `(u_neg, v_neg)` and `-M` on `(u_pos, v_neg)` and `(u_neg, v_pos)`;
    (b) **Centered/antipodal specialization (`u_neg = -u_pos`, `v_neg = -v_pos`):** PURE
        `outerBind u v` with zero linear weights and zero bias (`w_u = 0, w_v = 0, b = 0`) achieves
        exact unnormalized score `±M0` with `M0 = euclidNorm u_pos ^ 2 * euclidNorm v_pos ^ 2 > 0`;
    (c) **Scalar bilinear channel augmentation:** adjoining the scalar bilinear product `s₁ * s₂`
        (`s₁, s₂ ∈ {±1}`, directly encoding parity) to `z(s₁, s₂) = u(s₁) + v(s₂)` admits an explicit
        linear readout evaluating to `±1`. -/
theorem bilinear_binding_strictly_separates_conjunction {n : ℕ}
    (u_pos u_neg v_pos v_neg : Fin n → ℝ)
    (hu : u_pos ≠ u_neg) (hv : v_pos ≠ v_neg) :
    -- (a) General uncentered outer-product binding (u, v, u ⊗ v) — NO label input
    (let du := u_pos - u_neg
     let dv := v_pos - v_neg
     let u_mid := (1 / 2 : ℝ) • (u_pos + u_neg)
     let v_mid := (1 / 2 : ℝ) • (v_pos + v_neg)
     let W := outerBind du dv
     let w_u := -(dotProduct dv v_mid) • du
     let w_v := -(dotProduct du u_mid) • dv
     let b := dotProduct du u_mid * dotProduct dv v_mid
     let score : (Fin n → ℝ) → (Fin n → ℝ) → ℝ :=
       fun u v => frobDot W (outerBind u v) + dotProduct w_u u + dotProduct w_v v + b
     let M := (1 / 4 : ℝ) * euclidNorm du ^ 2 * euclidNorm dv ^ 2
     0 < M ∧
     score u_pos v_pos = M ∧
     score u_neg v_neg = M ∧
     score u_pos v_neg = -M ∧
     score u_neg v_pos = -M) ∧
    -- (b) Centered/antipodal pure outer-product binding (zero linear terms, zero bias)
    (u_neg = -u_pos → v_neg = -v_pos →
      let W0 := outerBind u_pos v_pos
      let M0 := euclidNorm u_pos ^ 2 * euclidNorm v_pos ^ 2
      0 < M0 ∧
      frobDot W0 (outerBind u_pos v_pos) = M0 ∧
      frobDot W0 (outerBind u_neg v_neg) = M0 ∧
      frobDot W0 (outerBind u_pos v_neg) = -M0 ∧
      frobDot W0 (outerBind u_neg v_pos) = -M0) ∧
    -- (c) Scalar bilinear product channel s₁ * s₂ adjoined to additive superposition z(s₁, s₂)
    (∃ (w : Fin n → ℝ) (w_bind b : ℝ),
      let read : (Fin n → ℝ) → ℝ → ℝ := fun z prod => dotProduct w z + w_bind * prod + b
      read (u_pos + v_pos) ((1 : ℝ) * (1 : ℝ)) = 1 ∧
      read (u_neg + v_neg) ((-1 : ℝ) * (-1 : ℝ)) = 1 ∧
      read (u_pos + v_neg) ((1 : ℝ) * (-1 : ℝ)) = -1 ∧
      read (u_neg + v_pos) ((-1 : ℝ) * (1 : ℝ)) = -1) := by
  refine ⟨?_, ?_, ?_⟩
  · intro du dv u_mid v_mid W w_u w_v b score M
    have hdu_ne : du ≠ 0 := sub_ne_zero.mpr hu
    have hdv_ne : dv ≠ 0 := sub_ne_zero.mpr hv
    have hdu_pos : 0 < dotProduct du du := dotProduct_self_pos_of_ne_zero hdu_ne
    have hdv_pos : 0 < dotProduct dv dv := dotProduct_self_pos_of_ne_zero hdv_ne
    have hM_eq : M = (1 / 4 : ℝ) * dotProduct du du * dotProduct dv dv := by
      dsimp only [M]; rw [euclidNorm_sq, euclidNorm_sq]
    have hM_pos : 0 < M := by rw [hM_eq]; positivity
    have hfact : ∀ u v : Fin n → ℝ,
        score u v = dotProduct du (u - u_mid) * dotProduct dv (v - v_mid) := by
      intro u v
      dsimp only [score, W, w_u, w_v, b]
      rw [frobDot_outerBind, neg_smul, neg_dotProduct, smul_dotProduct, neg_smul, neg_dotProduct,
        smul_dotProduct, smul_eq_mul, smul_eq_mul, dotProduct_sub, dotProduct_sub]
      ring
    have hup : u_pos - u_mid = (1 / 2 : ℝ) • du := by
      dsimp only [u_mid, du]; funext i; simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul]; ring
    have hun : u_neg - u_mid = -(1 / 2 : ℝ) • du := by
      dsimp only [u_mid, du]; funext i; simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply,
        smul_eq_mul]; ring
    have hvp : v_pos - v_mid = (1 / 2 : ℝ) • dv := by
      dsimp only [v_mid, dv]; funext i; simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul]; ring
    have hvn : v_neg - v_mid = -(1 / 2 : ℝ) • dv := by
      dsimp only [v_mid, dv]; funext i; simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply,
        smul_eq_mul]; ring
    refine ⟨hM_pos, ?_, ?_, ?_, ?_⟩
    · rw [hfact, hup, hvp, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hM_eq]; ring
    · rw [hfact, hun, hvn, neg_smul, neg_smul, dotProduct_neg, dotProduct_neg,
        dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hM_eq]; ring
    · rw [hfact, hup, hvn, neg_smul, dotProduct_neg,
        dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hM_eq]; ring
    · rw [hfact, hun, hvp, neg_smul, dotProduct_neg,
        dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul, hM_eq]; ring
  · intro hun hvn W0 M0
    have hup0 : u_pos ≠ 0 := by intro h0; apply hu; rw [hun, h0, neg_zero]
    have hvp0 : v_pos ≠ 0 := by intro h0; apply hv; rw [hvn, h0, neg_zero]
    have hM0_eq : M0 = dotProduct u_pos u_pos * dotProduct v_pos v_pos := by
      dsimp only [M0]; rw [euclidNorm_sq, euclidNorm_sq]
    have hM0_pos : 0 < M0 := by
      rw [hM0_eq]
      exact mul_pos (dotProduct_self_pos_of_ne_zero hup0) (dotProduct_self_pos_of_ne_zero hvp0)
    refine ⟨hM0_pos, ?_, ?_, ?_, ?_⟩
    · dsimp only [W0]; rw [frobDot_outerBind, hM0_eq]
    · dsimp only [W0]; rw [hun, hvn, frobDot_outerBind, dotProduct_neg, dotProduct_neg, hM0_eq]; ring
    · dsimp only [W0]; rw [hvn, frobDot_outerBind, dotProduct_neg, hM0_eq]; ring
    · dsimp only [W0]; rw [hun, frobDot_outerBind, dotProduct_neg, hM0_eq]; ring
  · refine ⟨0, 1, 0, ?_, ?_, ?_, ?_⟩ <;> simp

end Part4BilinearConjunctiveBinding

/-! ## Part 5: Comprehensive Non-Vacuity Witness (ALL Parts 1–4 + Non-Collapsing `S²` Subspace Split + `loheRHS` Descent) -/

section NonVacuityWitness

/-- **Theorem 5 — Module 15 Comprehensive Non-Vacuity Witness (`root := .rooted`).**
    Simultaneously witnesses ALL 4 parts with concrete nontrivial instances:
    1. **Part 1:**
       (a) Global contraction `κ = 1/4, ε = 5/2, δ = 10` depth-100 error/margin bound (under constant
           target `step_c := fun _ _ => 0`; `error ≤ 10/3`, margin `≥ 10/3`);
       (b) **Non-collapsing unit-sphere `S²` subspace-split witness** (`n = 3`, 4 distinct unit-sphere
           concepts `z_s k` with `12/13` signal radius and `5/13` nuisance height, internal separation
           `δ = 6/5`, `P_s = rot90 ⊕ (1/2)`, `step_s k = k + 1` cycling period-4 through ALL 4 concepts
           forever): proves `∀ k, euclidNorm (z_s k) = 1`,
           `∀ L, applyChain step_s (replicate L ()) 0 = Fin.ofNat 4 L` (explicitly cycling through
           distinct targets `0, 1, 2, 3`), AND uniform error `≤ 5/13` with exported unique retrieval
           margin `≥ 28/65 > 0` at EVERY depth `L : ℕ`;
       (c) Rank-1 nuisance projection witness (`P *ᵥ (s + noise) - s = 0` vs. `euclidNorm (R *ᵥ (s + noise) - R *ᵥ s) = 1`);
    2. **Part 2 (`.rooted` via `Foundation.Rung0.loheRHS`):** unit-anchor `S³` weld with `qI ≠ 0`,
       `quatBathMean ≠ 0`, `quatBathNematic ≠ 0`, AND explicit nonzero tangent projections onto `q1^⊥`
       of ALL THREE drive terms (`(0, 1, 0, 0)`, `(0, 6/25, 0, 0)`, `(0, 2/5, 1/2, 0)`), `‖L‖² = 949/2500`,
       tangent-line derivative `-949/2500`, `T = 5` frozen-bath zero anchor drift & query persistence,
       `nematicTangentialForce` reduction, and `γ_mean = 1/2` barycentric-bias reversal;
    3. **Part 3:** 2-probe pool strict uniqueness `identMargin 0 = -2 < 1 = identMargin 1` + pool dominance;
    4. **Part 4:** `n = 2` linear inseparability on BOTH `u + v` AND the pair `(u, v)`, plus direct
       instantiation of `bilinear_binding_strictly_separates_conjunction` part (a) exporting ALL FOUR
       conjunctive scores (`+4, +4, -4, -4`). -/
theorem module15_nonvacuity_witness :
    -- Part 1: (a) global κ=1/4 depth-100 contraction to fixed concept 0; (b) non-collapsing 4-concept cycling S² subspace-split witness; (c) rank-1 projection witness
    (let z_c : Fin 2 → (Fin 2 → ℝ) := ![![0, 0], ![10, 0]]
     let P_c : Unit → Matrix (Fin 2) (Fin 2) ℝ := fun _ => (1 / 4 : ℝ) • 1
     let step_c : Unit → Fin 2 → Fin 2 := fun _ _ => 0
     let w100 : List Unit := List.replicate 100 ()
     let z_s : Fin 4 → (Fin 3 → ℝ) :=
       ![![12 / 13, 0, 5 / 13], ![0, 12 / 13, 5 / 13], ![-(12 / 13), 0, 5 / 13], ![0, -(12 / 13), 5 / 13]]
     let P_s : Unit → Matrix (Fin 3) (Fin 3) ℝ := fun _ => !![0, -1, 0; 1, 0, 0; 0, 0, 1 / 2]
     let step_s : Unit → Fin 4 → Fin 4 := fun _ k => k + 1
     w100.length = 100 ∧
     euclidNorm (relChain P_c w100 *ᵥ z_c 1 - z_c (applyChain step_c w100 1)) ≤ 10 / 3 ∧
     euclidNorm (relChain P_c w100 *ᵥ z_c 1 - z_c (applyChain step_c w100 1)) <
       euclidNorm (relChain P_c w100 *ᵥ z_c 1 - z_c 1) ∧
     10 / 3 ≤ euclidNorm (relChain P_c w100 *ᵥ z_c 1 - z_c 1) -
       euclidNorm (relChain P_c w100 *ᵥ z_c 1 - z_c (applyChain step_c w100 1)) ∧
     (∀ k : Fin 4, euclidNorm (z_s k) = 1) ∧
     (∀ L : ℕ, applyChain step_s (List.replicate L ()) 0 = Fin.ofNat 4 L) ∧
     (∀ (w : List Unit) (c : Fin 4),
       euclidNorm (relChain P_s w *ᵥ z_s c - z_s (applyChain step_s w c)) ≤ 5 / 13 ∧
       ∀ c' : Fin 4, c' ≠ applyChain step_s w c →
         euclidNorm (relChain P_s w *ᵥ z_s c - z_s (applyChain step_s w c)) <
           euclidNorm (relChain P_s w *ᵥ z_s c - z_s c') ∧
         28 / 65 ≤ euclidNorm (relChain P_s w *ᵥ z_s c - z_s c') -
           euclidNorm (relChain P_s w *ᵥ z_s c - z_s (applyChain step_s w c))) ∧
     euclidNorm ((!![(1 : ℝ), 0; 0, 0]) *ᵥ (![1, 0] + ![0, 1]) - ![1, 0]) = 0 ∧
     (∀ R : Matrix (Fin 2) (Fin 2) ℝ, Rᵀ * R = 1 →
       euclidNorm (R *ᵥ (![1, 0] + ![0, 1]) - R *ᵥ ![1, 0]) = 1)) ∧
    -- Part 2 (ROOTED on Foundation.Rung0.loheRHS): all 3 drive terms & their tangent projections nonzero + T=5 frozen bath + E2 bias reversal
    (let q1 : ℍ := ⟨1, 0, 0, 0⟩
     let qI : ℍ := ⟨0, 1, 0, 0⟩
     let qJ : ℍ := ⟨0, 0, 1, 0⟩
     let q1I : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
     let anc_q : Fin 2 → ℍ := ![q1I, qJ]
     let z_anc : Fin 2 → Fin 4 → ℝ := fun j => quatToR4 (anc_q j)
     let L := Foundation.Rung0.loheRHS q1 (quatInsertGrad qI anc_q 1 1 q1)
     (∀ j : Fin 2, ‖anc_q j‖ = 1) ∧
     qI ≠ 0 ∧
     quatBathMean anc_q ≠ 0 ∧
     quatBathNematic anc_q q1 ≠ 0 ∧
     ZeroNNFrontier.tangProj (quatToR4 q1) (quatToR4 qI) = ![0, 1, 0, 0] ∧
     ZeroNNFrontier.tangProj (quatToR4 q1) (quatToR4 (quatBathNematic anc_q q1)) = ![0, 6 / 25, 0, 0] ∧
     ZeroNNFrontier.tangProj (quatToR4 q1) (quatToR4 (quatBathMean anc_q)) = ![0, 2 / 5, 1 / 2, 0] ∧
     quatToR4 L = nematicInsertField (quatToR4 qI) (ZeroNNFrontier.nematicCov z_anc)
       (ZeroNNFrontier.meanVec z_anc) 1 1 (quatToR4 q1) ∧
     ‖L‖ ^ 2 = 949 / 2500 ∧
     HasDerivAt
       (fun t : ℝ => nematicInsertEnergy (quatToR4 qI) (ZeroNNFrontier.nematicCov z_anc)
         (ZeroNNFrontier.meanVec z_anc) 1 1 (quatToR4 (q1 + t • L)))
       (-(949 / 2500)) 0 ∧
     ((ZeroNNFrontier.frozenBathStep (nematicInsertUpdate (quatToR4 qI) 1 1 (1 / 4)))^[5]
       (z_anc, quatToR4 q1)).1 = z_anc ∧
     euclidNorm ((ZeroNNFrontier.frozenBathStep (nematicInsertUpdate (quatToR4 qI) 1 1 (1 / 4)))^[5]
       (z_anc, quatToR4 q1)).2 = 1 ∧
     nematicInsertField 0 (ZeroNNFrontier.nematicCov z_anc) (ZeroNNFrontier.meanVec z_anc) 1 0 (z_anc 0) =
       HourglassWaist.nematicTangentialForce z_anc 0 ∧
     (let c₁ : Fin 2 → ℝ := ![1, 0]
      let c₂ : Fin 2 → ℝ := ![3 / 5, 4 / 5]
      let anc2 : Fin 5 → Fin 2 → ℝ := ![c₁, c₂, c₂, c₂, c₂]
      let att2 : Fin 2 → ℝ := ZeroNNFrontier.nematicCov anc2 *ᵥ c₁
      let g_deb := att2 - (1 / 2 : ℝ) • ZeroNNFrontier.meanVec anc2
      euclidNorm ((euclidNorm att2)⁻¹ • att2 - c₂) < euclidNorm ((euclidNorm att2)⁻¹ • att2 - c₁) ∧
      euclidNorm ((euclidNorm g_deb)⁻¹ • g_deb - c₁) < euclidNorm ((euclidNorm g_deb)⁻¹ • g_deb - c₂))) ∧
    -- Part 3: 2-probe heteroscedastic pool dominance (a* = 1 uniquely maximizes identMargin: -2 < 1)
    (let Δ : Fin 2 → ℝ := ![4, 2]
     let η : Fin 2 → ℝ := ![3, 1 / 2]
     let pred₁ : Fin 2 → (Fin 2 → ℝ) := ![![0, 0], ![0, 0]]
     let pred₂ : Fin 2 → (Fin 2 → ℝ) := ![![4, 0], ![2, 0]]
     identMargin Δ η 0 < identMargin Δ η 1 ∧
     (∀ a : Fin 2, identMargin Δ η a ≤ identMargin Δ η 1) ∧
     identMargin Δ η 1 = 1 ∧
     (∀ obs : Fin 2 → ℝ, euclidNorm (obs - pred₁ 1) ≤ η 1 →
       euclidNorm (obs - pred₁ 1) < euclidNorm (obs - pred₂ 1))) ∧
    -- Part 4: n = 2 inseparability on BOTH u + v AND (u, v), plus direct instantiation of Theorem 4b(a) on ALL 4 states
    (let u_p : Fin 2 → ℝ := ![1, 0]
     let u_n : Fin 2 → ℝ := ![-1, 0]
     let v_p : Fin 2 → ℝ := ![0, 1]
     let v_n : Fin 2 → ℝ := ![0, -1]
     let du := u_p - u_n
     let dv := v_p - v_n
     let u_mid := (1 / 2 : ℝ) • (u_p + u_n)
     let v_mid := (1 / 2 : ℝ) • (v_p + v_n)
     let W := outerBind du dv
     let w_u := -(dotProduct dv v_mid) • du
     let w_v := -(dotProduct du u_mid) • dv
     let b := dotProduct du u_mid * dotProduct dv v_mid
     let score : (Fin 2 → ℝ) → (Fin 2 → ℝ) → ℝ :=
       fun u v => frobDot W (outerBind u v) + dotProduct w_u u + dotProduct w_v v + b
     (¬ ∃ (w : Fin 2 → ℝ) (b : ℝ),
       0 < dotProduct w (u_p + v_p) + b ∧ 0 < dotProduct w (u_n + v_n) + b ∧
       dotProduct w (u_p + v_n) + b ≤ 0 ∧ dotProduct w (u_n + v_p) + b ≤ 0) ∧
     (¬ ∃ (wu wv : Fin 2 → ℝ) (b : ℝ),
       0 < dotProduct wu u_p + dotProduct wv v_p + b ∧
       0 < dotProduct wu u_n + dotProduct wv v_n + b ∧
       dotProduct wu u_p + dotProduct wv v_n + b ≤ 0 ∧
       dotProduct wu u_n + dotProduct wv v_p + b ≤ 0) ∧
     score u_p v_p = 4 ∧
     score u_n v_n = 4 ∧
     score u_p v_n = -4 ∧
     score u_n v_p = -4) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part 1 witness
    intro z_c P_c step_c w100 z_s P_s step_s
    have hnorm_x : ∀ x : ℝ, euclidNorm (![x, 0] : Fin 2 → ℝ) = |x| := by
      intro x; unfold euclidNorm
      have hdot : dotProduct (![x, 0] : Fin 2 → ℝ) ![x, 0] = x ^ 2 := by
        simp [dotProduct, Fin.sum_univ_two]; ring
      rw [hdot, Real.sqrt_sq_eq_abs]
    have hLip : ∀ (r : Unit) (v : Fin 2 → ℝ), euclidNorm (P_c r *ᵥ v) ≤ (1 / 4 : ℝ) * euclidNorm v := by
      intro _ v
      have hmul : P_c () *ᵥ v = (1 / 4 : ℝ) • v := by simp [P_c, Matrix.smul_mulVec]
      rw [hmul, euclidNorm_smul, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 4)]
    have h1 : ∀ (r : Unit) (c : Fin 2), euclidNorm (P_c r *ᵥ z_c c - z_c (step_c r c)) ≤ 5 / 2 := by
      intro r c
      cases r
      have hmul : ∀ v : Fin 2 → ℝ, P_c () *ᵥ v = (1 / 4 : ℝ) • v := fun v => by
        simp [P_c, Matrix.smul_mulVec]
      fin_cases c
      · change euclidNorm (P_c () *ᵥ z_c 0 - z_c (step_c () 0)) ≤ 5 / 2
        have h0 : P_c () *ᵥ z_c 0 - z_c (step_c () 0) = 0 := by
          rw [hmul]; funext i; fin_cases i <;> simp [z_c, step_c]
        rw [h0, euclidNorm_zero]; norm_num
      · change euclidNorm (P_c () *ᵥ z_c 1 - z_c (step_c () 1)) ≤ 5 / 2
        have hsub : P_c () *ᵥ z_c 1 - z_c (step_c () 1) = ![5 / 2, 0] := by
          rw [hmul]; funext i; fin_cases i <;> (simp [z_c, step_c]; try norm_num)
        rw [hsub, hnorm_x]; norm_num
    have hsep : ∀ c₁ c₂ : Fin 2, c₁ ≠ c₂ → (10 : ℝ) ≤ euclidNorm (z_c c₁ - z_c c₂) := by
      intro c₁ c₂ hne
      fin_cases c₁ <;> fin_cases c₂
      · exact absurd rfl hne
      · change (10 : ℝ) ≤ euclidNorm (z_c 0 - z_c 1)
        have hsub : z_c 0 - z_c 1 = ![(-10 : ℝ), 0] := by funext i; fin_cases i <;> simp [z_c]
        rw [hsub, hnorm_x]; norm_num
      · change (10 : ℝ) ≤ euclidNorm (z_c 1 - z_c 0)
        have hsub : z_c 1 - z_c 0 = ![(10 : ℝ), 0] := by funext i; fin_cases i <;> simp [z_c]
        rw [hsub, hnorm_x]; norm_num
      · exact absurd rfl hne
    have hhor := contractive_multihop_uniform_horizon z_c P_c step_c (1 / 4) (5 / 2) 10
      (by norm_num) (by norm_num) (by norm_num) hLip h1 hsep (by norm_num)
    have h100 := hhor.2.1 w100 1
    have happ : applyChain step_c w100 1 = 0 := by
      dsimp only [w100]
      change applyChain step_c (() :: List.replicate 99 ()) 1 = 0
      rfl
    have hne1 : (1 : Fin 2) ≠ applyChain step_c w100 1 := by rw [happ]; decide
    have hret := h100.2.2 1 hne1
    have hdiv : (5 / 2 : ℝ) / (1 - 1 / 4) = 10 / 3 := by norm_num
    have hmarg_eq : (10 : ℝ) - 2 * ((5 / 2 : ℝ) / (1 - 1 / 4)) = 10 / 3 := by norm_num
    -- Subspace-split non-collapsing unit-sphere S² witness
    let Q : Matrix (Fin 3) (Fin 3) ℝ := !![1, 0, 0; 0, 1, 0; 0, 0, 0]
    have hQ_symm : Qᵀ = Q := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [Q]
    have hQ_idem : Q * Q = Q := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [Q, Matrix.mul_apply, Fin.sum_univ_three]
    have hQ_comm : ∀ r : Unit, P_s r * Q = Q * P_s r := by
      intro r; cases r
      ext i j; fin_cases i <;> fin_cases j <;> simp [P_s, Q, Matrix.mul_apply, Fin.sum_univ_three]
    have hQv : ∀ v : Fin 3 → ℝ, Q *ᵥ v = ![v 0, v 1, 0] := by
      intro v; funext i; fin_cases i <;> simp [Q, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have hQpv : ∀ v : Fin 3 → ℝ, (1 - Q) *ᵥ v = ![0, 0, v 2] := by
      intro v; funext i; fin_cases i <;> simp [Q, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have hPsv : ∀ v : Fin 3 → ℝ, P_s () *ᵥ v = ![-v 1, v 0, (1 / 2 : ℝ) * v 2] := by
      intro v; funext i; fin_cases i <;> simp [P_s, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have hS_lip : ∀ (r : Unit) (v : Fin 3 → ℝ), euclidNorm (P_s r *ᵥ (Q *ᵥ v)) ≤ euclidNorm (Q *ᵥ v) := by
      intro r v; cases r
      rw [hQv, hPsv]
      have hvec : (![-(![v 0, v 1, 0] 1), ![v 0, v 1, 0] 0, (1 / 2 : ℝ) * ![v 0, v 1, 0] 2] : Fin 3 → ℝ) =
          ![-v 1, v 0, 0] := by
        funext i; fin_cases i <;> simp
      rw [hvec]
      unfold euclidNorm
      apply Real.sqrt_le_sqrt
      simp [dotProduct, Fin.sum_univ_three]
      linarith
    have hN_lip : ∀ (r : Unit) (v : Fin 3 → ℝ),
        euclidNorm (P_s r *ᵥ ((1 - Q) *ᵥ v)) ≤ (1 / 2 : ℝ) * euclidNorm ((1 - Q) *ᵥ v) := by
      intro r v; cases r
      rw [hQpv, hPsv]
      have hvec : (![-(![0, 0, v 2] 1), ![0, 0, v 2] 0, (1 / 2 : ℝ) * ![0, 0, v 2] 2] : Fin 3 → ℝ) =
          (1 / 2 : ℝ) • ![0, 0, v 2] := by
        funext i; fin_cases i <;> simp
      rw [hvec, euclidNorm_smul, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
    have h1S : ∀ (r : Unit) (c : Fin 4), euclidNorm (Q *ᵥ (P_s r *ᵥ z_s c - z_s (step_s r c))) ≤ 0 := by
      intro r c; cases r
      have h0 : Q *ᵥ (P_s () *ᵥ z_s c - z_s (step_s () c)) = 0 := by
        rw [hQv, hPsv]
        fin_cases c <;> (funext i; fin_cases i <;> simp [z_s, step_s])
      rw [h0, euclidNorm_zero]
    have h1N : ∀ (r : Unit) (c : Fin 4), euclidNorm ((1 - Q) *ᵥ (P_s r *ᵥ z_s c - z_s (step_s r c))) ≤ 5 / 26 := by
      intro r c; cases r
      have hv : (1 - Q) *ᵥ (P_s () *ᵥ z_s c - z_s (step_s () c)) = ![0, 0, -(5 / 26 : ℝ)] := by
        rw [hQpv, hPsv]
        fin_cases c <;> (funext i; fin_cases i <;> (simp [z_s, step_s]; try norm_num))
      rw [hv]
      unfold euclidNorm
      have hdot : dotProduct (![0, 0, -(5 / 26 : ℝ)] : Fin 3 → ℝ) ![0, 0, -(5 / 26 : ℝ)] = (5 / 26 : ℝ) ^ 2 := by
        simp [dotProduct, Fin.sum_univ_three]; norm_num
      rw [hdot, Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 5 / 26)]
    have hzs_unit : ∀ k : Fin 4, euclidNorm (z_s k) = 1 := by
      intro k; rw [euclidNorm_eq_one_iff]
      fin_cases k <;> (simp [z_s, dotProduct, Fin.sum_univ_three]; norm_num)
    have hzs_sep : ∀ c₁ c₂ : Fin 4, c₁ ≠ c₂ → (6 / 5 : ℝ) ≤ euclidNorm (z_s c₁ - z_s c₂) := by
      intro c₁ c₂ hne
      have hsq_le : (6 / 5 : ℝ) ^ 2 ≤ dotProduct (z_s c₁ - z_s c₂) (z_s c₁ - z_s c₂) := by
        fin_cases c₁ <;> fin_cases c₂ <;>
          first | exact absurd rfl hne | (simp [z_s, dotProduct, Fin.sum_univ_three]; norm_num)
      have hsq2 : (6 / 5 : ℝ) ^ 2 ≤ euclidNorm (z_s c₁ - z_s c₂) ^ 2 := by
        rw [euclidNorm_sq]; exact hsq_le
      nlinarith [euclidNorm_nonneg (z_s c₁ - z_s c₂)]
    have hzs_cycle : ∀ L : ℕ, applyChain step_s (List.replicate L ()) 0 = Fin.ofNat 4 L := by
      intro L
      induction L with
      | zero => rfl
      | succ L ih =>
        simp only [List.replicate_succ, applyChain, ih, step_s]
        apply Fin.ext
        simp [Fin.val_add, Nat.add_mod]
    have hsplit_all := (subspace_split_contractive_multihop_bound z_s P_s step_s Q hQ_symm hQ_idem
      hQ_comm (1 / 2) 0 (5 / 26) (by norm_num) (by norm_num) (by norm_num) hS_lip hN_lip h1S h1N).2
      rfl (6 / 5) hzs_sep (by norm_num)
    have h513 : (5 / 26 : ℝ) / (1 - 1 / 2) = 5 / 13 := by norm_num
    have h2865 : (6 / 5 : ℝ) - 2 * ((5 / 26 : ℝ) / (1 - 1 / 2)) = 28 / 65 := by norm_num
    have hsplit_clean : ∀ (w : List Unit) (c : Fin 4),
        euclidNorm (relChain P_s w *ᵥ z_s c - z_s (applyChain step_s w c)) ≤ 5 / 13 ∧
        ∀ c' : Fin 4, c' ≠ applyChain step_s w c →
          euclidNorm (relChain P_s w *ᵥ z_s c - z_s (applyChain step_s w c)) <
            euclidNorm (relChain P_s w *ᵥ z_s c - z_s c') ∧
          28 / 65 ≤ euclidNorm (relChain P_s w *ᵥ z_s c - z_s c') -
            euclidNorm (relChain P_s w *ᵥ z_s c - z_s (applyChain step_s w c)) := by
      intro w c
      have hwc := hsplit_all.2.1 w c
      rw [h513] at hwc
      refine ⟨hwc.1, fun c' hne => ?_⟩
      have hret' := hwc.2 c' hne
      rw [← h513, h2865] at hret'
      exact hret'
    have hproj := contractive_projection_beats_isometry_witness 1 one_pos
    refine ⟨List.length_replicate, by rw [← hdiv]; exact h100.2.1, hret.1,
      by rw [← hmarg_eq]; exact hret.2, hzs_unit, hzs_cycle, hsplit_clean,
      hproj.2.2.2.2.2.2.2.1, ?_⟩
    intro R hR
    exact (hproj.2.2.2.2.2.2.2.2 R hR).1
  · -- Part 2 witness (ROOTED on Foundation.Rung0.loheRHS with ALL THREE drive terms & tangent projections nonzero!)
    intro q1 qI qJ q1I anc_q z_anc L
    have hq1_sq : ‖q1‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4]
      simp [q1, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
    have hq1_norm : ‖q1‖ = 1 := by nlinarith [norm_nonneg q1]
    have hanc_unit : ∀ j : Fin 2, ‖anc_q j‖ = 1 := by
      intro j; fin_cases j
      · change ‖anc_q 0‖ = 1
        have hsq : ‖anc_q 0‖ ^ 2 = 1 := by
          rw [← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4]
          simp [anc_q, q1I, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]; norm_num
        nlinarith [norm_nonneg (anc_q 0)]
      · change ‖anc_q 1‖ = 1
        have hsq : ‖anc_q 1‖ ^ 2 = 1 := by
          rw [← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4]
          simp [anc_q, qJ, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
        nlinarith [norm_nonneg (anc_q 1)]
    have hqI_ne : qI ≠ 0 := by
      intro h0
      have him := congrArg QuaternionAlgebra.imI h0
      change (1 : ℝ) = 0 at him; norm_num at him
    have hweld := nematicInsert_loheRHS_spine_weld qI anc_q 1 1 q1 hq1_norm
    have hmean_val : quatBathMean anc_q = ⟨3 / 10, 2 / 5, 1 / 2, 0⟩ := by
      unfold quatBathMean
      rw [Fin.sum_univ_two]
      ext <;> (simp [anc_q, q1I, qJ]; try norm_num)
    have hmean_ne : quatBathMean anc_q ≠ 0 := by
      intro h0; rw [hmean_val] at h0
      have hre := congrArg QuaternionAlgebra.re h0
      change (3 / 10 : ℝ) = 0 at hre; norm_num at hre
    have hin1 : inner ℝ q1 q1I = 3 / 5 := by
      rw [inner_quat_eq_dot_quatToR4]
      simp [q1, q1I, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
    have hin2 : inner ℝ q1 qJ = 0 := by
      rw [inner_quat_eq_dot_quatToR4]
      simp [q1, qJ, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
    have hnem_val : quatBathNematic anc_q q1 = ⟨9 / 50, 6 / 25, 0, 0⟩ := by
      unfold quatBathNematic
      rw [Fin.sum_univ_two]
      simp only [anc_q, Matrix.cons_val_zero, Matrix.cons_val_one, hin1, hin2, zero_smul, add_zero]
      ext <;> (simp [q1I]; try norm_num)
    have hnem_ne : quatBathNematic anc_q q1 ≠ 0 := by
      intro h0; rw [hnem_val] at h0
      have hre := congrArg QuaternionAlgebra.re h0
      change (9 / 50 : ℝ) = 0 at hre; norm_num at hre
    have htan_att : ZeroNNFrontier.tangProj (quatToR4 q1) (quatToR4 qI) = ![0, 1, 0, 0] := by
      funext k; fin_cases k <;>
        (simp [ZeroNNFrontier.tangProj, ZeroNNFrontier.dot, quatToR4, q1, qI, Fin.sum_univ_four])
    have htan_nem : ZeroNNFrontier.tangProj (quatToR4 q1) (quatToR4 (quatBathNematic anc_q q1)) = ![0, 6 / 25, 0, 0] := by
      rw [hnem_val]; funext k; fin_cases k <;>
        (simp [ZeroNNFrontier.tangProj, ZeroNNFrontier.dot, quatToR4, q1, Fin.sum_univ_four])
    have htan_mean : ZeroNNFrontier.tangProj (quatToR4 q1) (quatToR4 (quatBathMean anc_q)) = ![0, 2 / 5, 1 / 2, 0] := by
      rw [hmean_val]; funext k; fin_cases k <;>
        (simp [ZeroNNFrontier.tangProj, ZeroNNFrontier.dot, quatToR4, q1, Fin.sum_univ_four])
    let g_val : ℍ := ⟨12 / 25, -(9 / 25), 1 / 2, 0⟩
    have hgrad_val : quatInsertGrad qI anc_q 1 1 q1 = g_val := by
      unfold quatInsertGrad
      rw [hnem_val, hmean_val]
      ext <;> (simp [qI, g_val]; try norm_num)
    have hL_val : L = ⟨0, 9 / 25, -(1 / 2), 0⟩ := by
      dsimp only [L]; rw [hgrad_val]
      have hq1_in : inner ℝ q1 q1 = 1 := by rw [real_inner_self_eq_norm_sq, hq1_norm]; norm_num
      rw [Foundation.Rung0.loheRHS_eq_loheVelocity hq1_in]
      unfold Foundation.Rung0.loheVelocity Foundation.Rung0.tangentProj
      have hin : inner ℝ g_val q1 = 12 / 25 := by
        rw [inner_quat_eq_dot_quatToR4]
        simp [g_val, q1, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
      rw [hin]
      ext <;> (simp [q1, g_val]; try norm_num)
    have hL_normSq : ‖L‖ ^ 2 = 949 / 2500 := by
      rw [hL_val, ← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4]
      simp [quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]; norm_num
    have hderiv_val : HasDerivAt
        (fun t : ℝ => nematicInsertEnergy (quatToR4 qI) (ZeroNNFrontier.nematicCov z_anc)
          (ZeroNNFrontier.meanVec z_anc) 1 1 (quatToR4 (q1 + t • L)))
        (-(949 / 2500)) 0 := by
      have hd := hweld.2.2.2.2.1
      rw [hL_normSq] at hd
      exact hd
    have hq1_euc : euclidNorm (quatToR4 q1) = 1 := by
      rw [euclidNorm_eq_one_iff]
      change ZeroNNFrontier.dot (quatToR4 q1) (quatToR4 q1) = 1
      rw [← inner_quat_eq_dot_quatToR4, real_inner_self_eq_norm_sq, hq1_norm]; norm_num
    have hfb := nematicInsert_zero_anchor_drift (quatToR4 qI) 1 1 (1 / 4) z_anc (quatToR4 q1) 5
    have he2 := barycentric_mean_pull_misclassification_vs_debiased_witness
    have he2_half := he2.2.2.2.2.2.2.2.2.1 (1 / 2 : ℝ) (by norm_num) (by norm_num)
    exact ⟨hanc_unit, hqI_ne, hmean_ne, hnem_ne, htan_att, htan_nem, htan_mean,
      hweld.2.2.1, hL_normSq, hderiv_val, hfb.1, hfb.2.2.2.2.2.2 hq1_euc,
      nematicInsertField_eq_nematicTangentialForce z_anc 0,
      he2.2.2.2.2.2.2.2.1, he2_half.2.2.2.2⟩
  · -- Part 3 witness
    intro Δ η pred₁ pred₂
    have hw := raw_delta_fails_while_margin_opt_succeeds_witness
    have hlt01 : identMargin Δ η 0 < identMargin Δ η 1 := hw.2.2.2.2.2.2.2.2.1
    have hmax1 : ∀ a : Fin 2, identMargin Δ η a ≤ identMargin Δ η 1 := by
      intro a; fin_cases a
      · exact le_of_lt hlt01
      · exact le_rfl
    have hm1 : identMargin Δ η 1 = 1 := by unfold identMargin; simp [Δ, η]; norm_num
    have hsep : ∀ a : Fin 2, Δ a ≤ euclidNorm (pred₁ a - pred₂ a) := by
      intro a; fin_cases a
      · exact le_of_eq hw.1.symm
      · exact le_of_eq hw.2.1.symm
    have hdom := (max_identMargin_dominates_pool (by norm_num : 0 < 2) Δ η pred₁ pred₂ hsep).2
      1 hmax1 ⟨1, by rw [hm1]; norm_num⟩
    exact ⟨hlt01, hmax1, hm1, fun obs hobs => (hdom.2 obs).1 hobs |>.1⟩
  · -- Part 4 witness: BOTH u + v and (u, v) inseparability + Theorem 4b(a) on ALL 4 conjunctive states!
    intro u_p u_n v_p v_n du dv u_mid v_mid W w_u w_v b score
    have hobs := additive_superposition_conjunctive_obstruction u_p u_n v_p v_n
    have hu_ne : u_p ≠ u_n := by
      intro h; have h0 := congrFun h 0; simp [u_p, u_n] at h0; norm_num at h0
    have hv_ne : v_p ≠ v_n := by
      intro h; have h1 := congrFun h 1; simp [v_p, v_n] at h1; norm_num at h1
    have hbil := (bilinear_binding_strictly_separates_conjunction u_p u_n v_p v_n hu_ne hv_ne).1
    have hM4 : (1 / 4 : ℝ) * euclidNorm du ^ 2 * euclidNorm dv ^ 2 = 4 := by
      rw [euclidNorm_sq, euclidNorm_sq]
      simp [du, dv, u_p, u_n, v_p, v_n, dotProduct, Fin.sum_univ_two]; norm_num
    refine ⟨hobs.2.2.1, hobs.2.2.2.2.1, ?_, ?_, ?_, ?_⟩
    · rw [← hM4]; exact hbil.2.1
    · rw [← hM4]; exact hbil.2.2.1
    · rw [← hM4]; exact hbil.2.2.2.1
    · rw [← hM4]; exact hbil.2.2.2.2

end NonVacuityWitness

/-! ## Registered Foundation Nodes (All 16 Headline Theorems, 1-to-1 Parity) -/

section RegisteredNodes

def node_contractive_multihop_geometric_error_bound : NodeMeta :=
  { decl := ``contractive_multihop_geometric_error_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MULTI-HOP LIPSCHITZ GEOMETRIC ERROR BOUND (κ ≥ 0, motivated by Z_math): for κ-Lipschitz linear transport with path-local 1-hop errors ≤ ε, L-hop error is bounded by ε * ∑_{j<L} κ^j, with (1-κ) ∑ = 1 - κ^L and κ=1 specialization ≤ L * ε",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 1)" }

def node_contractive_multihop_geometric_bound_sharp : NodeMeta :=
  { decl := ``contractive_multihop_geometric_bound_sharp,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT SHARPNESS OF MULTI-HOP LIPSCHITZ GEOMETRIC BOUND: for every n ≥ 1, κ ≥ 0, ε ≥ 0, constructs a norm-unrestricted concept chain with exact 1-hop error ε attaining L-hop error ε * ∑_{j<L} κ^j with equality for every depth L (outside positive separation for κ < 1)",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 1)" }

def node_contractive_multihop_uniform_horizon : NodeMeta :=
  { decl := ``contractive_multihop_uniform_horizon,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GLOBAL CONTRACTIVE MULTI-HOP UNIFORM ERROR BOUND & NN MARGIN (global 0 ≤ κ < 1; on bounded embeddings deep chains collapse to one fixed concept, see contractive_horizon_collapse_and_unit_sphere_no_go): uniform error ≤ ε/(1-κ) and margin ≥ δ - 2ε/(1-κ) > 0 at every depth L",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 1)" }

def node_contractive_horizon_collapse_and_unit_sphere_no_go : NodeMeta :=
  { decl := ``contractive_horizon_collapse_and_unit_sphere_no_go,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GLOBAL CONTRACTION COLLAPSE & UNIT-SPHERE INCONSISTENCY NO-GO: under global 0 ≤ κ < 1 and ε/(1-κ) < δ/2, bounded embeddings (nonempty Rel, C) force every deep chain (L ≥ L₀) onto a fixed concept c* with ‖z c*‖ ≤ ε/(1-κ) (unique in the ε/(1-κ)-ball), and unit-sphere embeddings (nonempty Rel, |C| ≥ 2) are inconsistent",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 1)" }

def node_subspace_split_contractive_multihop_bound : NodeMeta :=
  { decl := ``subspace_split_contractive_multihop_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSPACE-SPLIT MULTI-HOP TRANSPORT BOUND (S ⊕ N, motivated by Z_math): for orthogonal projector Q commuting with P r (non-expansive on S = im Q with error ε_S, κ-contractive on N = im(1-Q) with error ε_N), proves Pythagorean error split, ‖e_L‖ ≤ L ε_S + ε_N/(1-κ), and uniform-in-depth NN retrieval when ε_S = 0 and ε_N/(1-κ) < δ/2 (admits non-collapsing chains when S ≠ 0 carries exact transport, witnessed; Q = 0 recovers global contraction 1c)",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 1)" }

def node_contractive_projection_beats_isometry_witness : NodeMeta :=
  { decl := ``contractive_projection_beats_isometry_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RANK-1 NUISANCE-COLLAPSING PROJECTION BEATS EVERY ORTHOGONAL ISOMETRY: explicit n=2 projection (PᵀP ≠ 1, 1-Lipschitz globally, κ=0 on nuisance fiber) annihilates orthogonal noise η > 0 with 0 error in 1 step, whereas EVERY R ∈ O(2) preserves pairwise noise distance η and forces η ≤ err(s) + err(s+noise) for every target y",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 1)" }

def node_nematicInsertField_eq_neg_tangent_grad : NodeMeta :=
  { decl := ``nematicInsertField_eq_neg_tangent_grad,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FROZEN-BATH NEMATIC INSERTION VARIATIONAL IDENTITY & SPHERE RETRACTION DESCENT: for symmetric C_anc and unit z, nematicInsertField is orthogonal to z, equals tangProj z g, satisfies ⟨g, v⟩ = -d/dt E(z+tv)|₀ for all v and ⟨F, v⟩ = -d/dt E(z+tv)|₀ for v ⊥ z, and gives descent rate -‖F‖² along both tangent line and on-sphere sphereRetract curve",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 2)" }

def node_nematicInsert_loheRHS_spine_weld : NodeMeta :=
  { decl := ``nematicInsert_loheRHS_spine_weld,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "LOHE-OPERATOR WELD (S³ ⊂ ℍ): identifies quatBathMean/quatBathNematic with meanVec/nematicCov and proves quatToR4 (loheRHS z (quatInsertGrad ...)) = nematicInsertField ..., tangency, and tangent-line descent rate -‖L‖² ≤ 0; spine content is the generic identity loheRHS_eq_loheVelocity (valid for any drive), and quatInsertGrad is NOT identified with a nonnegative spine Coupling drive",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 2); rooted on Foundation.Rung0.loheRHS" }

def node_nematicInsert_zero_anchor_drift : NodeMeta :=
  { decl := ``nematicInsert_zero_anchor_drift,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FROZEN-BATH NEMATIC INSERTION ZERO ANCHOR DRIFT & BATH MOMENT INVARIANCE (structural, inherited from ZeroNNFrontier.frozen_bath_zero_anchor_drift): under any T steps of decoupled frozenBathStep retraction, anchor coordinates, meanVec, nematicCov, nematicCrowdingEnergy, and participationRatio are invariant and unit queries persist on S^{n-1}",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 2)" }

def node_barycentric_mean_pull_misclassification_vs_debiased_witness : NodeMeta :=
  { decl := ``barycentric_mean_pull_misclassification_vs_debiased_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BARYCENTRIC MEAN-PULL MISCLASSIFICATION VS. BATH-DEBIASED INSERTION & ORTHOGONAL IMMUNITY (γ_nem = 0 throughout, motivated by EAR/Z_math): n=2, N=5 witness with positively correlated prototypes (⟨c₁,c₂⟩=3/5) and 1-vs-4 skew proves unique naive barycentric minimizer misclassifies to c₂, unique bath-debiased minimizer recovers c₁ with positive alignment across the sufficient band γ_mean ∈ (7/15, 61/85) (exact c₁ at γ_mean=3/5), and unique orthogonal minimizer suffers zero interference",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 2)" }

def node_heteroscedastic_probe_identifies_of_margin_pos : NodeMeta :=
  { decl := ``heteroscedastic_probe_identifies_of_margin_pos,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHARP HETEROSCEDASTIC PROBE IDENTIFICATION CRITERION (Δ - 2η): proves 0 < identMargin Δ η a (with Δ a ≤ ‖pred₁ a - pred₂ a‖) guarantees two-sided worst-case identification with margin ≥ Δ a - 2 η a, and conversely identMargin Δ η a < 0 (with ‖pred₁ a - pred₂ a‖ = Δ a > 0) always admits a strictly misclassifying η a-bounded observation",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 3)" }

def node_raw_delta_fails_while_margin_opt_succeeds_witness : NodeMeta :=
  { decl := ``raw_delta_fails_while_margin_opt_succeeds_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RAW MAX-Δ ACTIVE QUESTIONING FAILS WHILE (Δ - 2η)-OPTIMAL SUCCEEDS: concrete 2-probe witness where Δ 0 = 4 > 2 = Δ 1 > 0 yet Probe 0 (identMargin = -2) admits a strictly misclassifying valid observation while Probe 1 (identMargin = 1) certifies 100% two-sided identification",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 3)" }

def node_max_identMargin_dominates_pool : NodeMeta :=
  { decl := ``max_identMargin_dominates_pool,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HETEROSCEDASTIC ACTIVE-QUESTIONING CERTIFIED-MARGIN POOL DOMINANCE: on any nonempty finite probe pool Fin M, argmax (identMargin Δ η) exists and every maximizer certifies 100% two-sided worst-case identification with maximal certified lower-bound margin whenever any probe has positive identMargin",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 3)" }

def node_additive_superposition_conjunctive_obstruction : NodeMeta :=
  { decl := ``additive_superposition_conjunctive_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ADDITIVE SUPERPOSITION & UNBOUND PAIR CONJUNCTIVE PARITY OBSTRUCTION (motivated by E5b/E7a): for any dimension n and any embeddings u_±, v_±, z_pp + z_nn = z_pn + z_np forces zero linear classifier (w, b) on u + v — and zero linear classifier (w_u, w_v, b) on (u, v) — to separate {(+,+),(-,-)} from {(+,-),(-,+)}",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 4)" }

def node_bilinear_binding_strictly_separates_conjunction : NodeMeta :=
  { decl := ``bilinear_binding_strictly_separates_conjunction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BILINEAR CONJUNCTIVE BINDING STRICTLY SEPARATES ALL 4 CONJUNCTIVE STATES: for any u_+ ≠ u_-, v_+ ≠ v_- in any dimension n, adjoining outerBind u v to (u, v) (no label input) admits an explicit linear readout with exact unnormalized score ±(1/4)‖u_+ - u_-‖²‖v_+ - v_-‖² (pure outerBind when antipodal; scalar s₁*s₂ channel directly encodes ±1 parity with score ±1)",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15, Part 4)" }

def node_module15_nonvacuity_witness : NodeMeta :=
  { decl := ``module15_nonvacuity_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "MODULE 15 COMPREHENSIVE NON-VACUITY WITNESS (ALL PARTS 1–4 + CYCLING S² SUBSPACE SPLIT + loheRHS WELD): concrete κ=1/4, ε=5/2, δ=10 depth-100 bound (constant step_c := fun _ _ => 0), non-collapsing 4-concept period-4 cycling unit-sphere S² subspace-split retrieval (exported margin ≥ 28/65 at every depth L) + rank-1 projection witness, unit-anchor S³ loheRHS weld with all 3 drive terms and tangent projections nonzero (‖L‖²=949/2500, tangent-line dE/dt=-949/2500) + T=5 frozen-bath invariance + barycentric bias reversal at γ_mean=1/2, 2-probe pool strict uniqueness & dominance, and n=2 u+v and (u,v) inseparability + Theorem 4b(a) scores (+4, +4, -4, -4)",
    paper := "Foundation/Rung0_Substrate/LivingMindZMathBridgeLaws.lean (Module 15); rooted on Foundation.Rung0.loheRHS" }

end RegisteredNodes

end Foundation.Rung0.LivingMindZMathBridge

#print axioms Foundation.Rung0.LivingMindZMathBridge.contractive_multihop_geometric_error_bound
#print axioms Foundation.Rung0.LivingMindZMathBridge.contractive_multihop_geometric_bound_sharp
#print axioms Foundation.Rung0.LivingMindZMathBridge.contractive_multihop_uniform_horizon
#print axioms Foundation.Rung0.LivingMindZMathBridge.contractive_horizon_collapse_and_unit_sphere_no_go
#print axioms Foundation.Rung0.LivingMindZMathBridge.subspace_split_contractive_multihop_bound
#print axioms Foundation.Rung0.LivingMindZMathBridge.contractive_projection_beats_isometry_witness
#print axioms Foundation.Rung0.LivingMindZMathBridge.nematicInsertField_eq_neg_tangent_grad
#print axioms Foundation.Rung0.LivingMindZMathBridge.nematicInsert_loheRHS_spine_weld
#print axioms Foundation.Rung0.LivingMindZMathBridge.nematicInsert_zero_anchor_drift
#print axioms Foundation.Rung0.LivingMindZMathBridge.barycentric_mean_pull_misclassification_vs_debiased_witness
#print axioms Foundation.Rung0.LivingMindZMathBridge.heteroscedastic_probe_identifies_of_margin_pos
#print axioms Foundation.Rung0.LivingMindZMathBridge.raw_delta_fails_while_margin_opt_succeeds_witness
#print axioms Foundation.Rung0.LivingMindZMathBridge.max_identMargin_dominates_pool
#print axioms Foundation.Rung0.LivingMindZMathBridge.additive_superposition_conjunctive_obstruction
#print axioms Foundation.Rung0.LivingMindZMathBridge.bilinear_binding_strictly_separates_conjunction
#print axioms Foundation.Rung0.LivingMindZMathBridge.module15_nonvacuity_witness
