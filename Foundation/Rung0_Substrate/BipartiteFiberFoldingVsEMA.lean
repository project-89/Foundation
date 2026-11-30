/-
Rung 0 (substrate) — TYPED BIPARTITE FIBER FOLDING VS. SALIENT-EMA INTERACTION & ATTENUATION,
AND NON-DEGENERATE NON-ZERO-TOKEN `Base × Fiber` ROLE-BINDING SEPARATION
(Wave 14 Track B formalization motivated by the adversarial mechanisms audited in `d429`
`FV3` and `FV4`; bridging `MotherPrimitive`, `Coupling`, `PlatonicProcrustes`,
`SemanticManifoldBridge`, `ChiralStrategyAndGaugeComposition`,
`FiberBundleCurvatureAndScaling`, and `SpectralRankAndDirectedLatentGeometry`).

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms):

1. **Bipartite Gauge Fiber Typing & Salient-EMA Separation (`bipartite_gauge_fiber_typing_and_ema_separation`, `.rooted` via `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   Introduces two distinct Lean structures `SpeakingFiber d` and `ListeningFiber d` over `Fin d → ℝ`
   as a compile-time typing discipline, with directed bilinear readout
   `dirScore (u : SpeakingFiber d) (w : ListeningFiber d) := dotProduct u.val w.val`,
   same-fiber Euclidean Gram readout `sameListeningScore (w₁ w₂ : ListeningFiber d) := dotProduct w₁.val w₂.val`,
   covariant speaking-fiber transport `transportSpeaking G u := ⟨G *ᵥ u.val⟩`,
   contravariant listening-fiber transport `transportListening G_inv w := ⟨G_invᵀ *ᵥ w.val⟩`,
   and chronological associative operator folding `foldR R l := relChainL R l`:
   - **(a) Symmetric/PSD Gram obstruction, `GL(d)` dual covariance, & Jordan–Wielandt indefiniteness:**
     - **(a0) Dual `GL(d)` gauge invariance:** for EVERY invertible matrix pair `G_inv * G = 1`,
       `dirScore (transportSpeaking G u) (transportListening G_inv w) = dirScore u w` (distinguishing
       covariant speaking fibers from contravariant listening fibers under general `GL(d)`; under
       `O(d)`, `G_inv = Gᵀ`, so both fibers transform by `R`);
     - **(a1) Symmetric & PSD Gram obstructions:** for ANY target coupling matrix `M : Matrix (Fin V) (Fin V) ℝ`,
       ANY dimension `d' : ℕ`, and ANY listening embeddings `W' : Fin V → ListeningFiber d'`, the
       same-fiber Gram matrix `S i j := sameListeningScore (W' i) (W' j)` is BOTH symmetric (`Sᵀ = S`)
       AND positive semidefinite (`∀ v, 0 ≤ dotProduct v (S *ᵥ v)`), forcing:
       - pairwise minimax lower bound `|M i j - M j i| / 2 ≤ max |S i j - M i j| |S j i - M j i|`
         (strictly `> 0` whenever `M i j ≠ M j i`);
       - exact pairwise squared-error identity
         `(S i j - M i j) ^ 2 + (S j i - M j i) ^ 2 = (M i j - M j i) ^ 2 / 2 + 2 * (S i j - (M i j + M j i) / 2) ^ 2 ≥ (M i j - M j i) ^ 2 / 2`;
       - exact global Frobenius Pythagorean decomposition
         `frobSq (S - M) = frobSq (S - (1 / 2 : ℝ) • (M + Mᵀ)) + (1 / 4 : ℝ) * frobSq (M - Mᵀ) ≥ (1 / 4 : ℝ) * frobSq (M - Mᵀ)`
         (strictly `> 0` whenever `M ≠ Mᵀ`);
       - **PSD-indefiniteness lower bound (binding even when `Mᵀ = M`!):** for EVERY unit vector `v`
         (`dotProduct v v = 1`) with a negative quadratic form direction `dotProduct v (M *ᵥ v) < 0`,
         `0 < (dotProduct v (M *ᵥ v)) ^ 2 ≤ frobSq (S - M)` (hence `S ≠ M`);
     - **(a2) Jordan–Wielandt negative-direction obstruction:** for ANY nonzero `M` (`M i₀ j₀ ≠ 0`), its
       symmetric `2V × 2V` dilation `H := jordanWielandt M` (`Hᵀ = H`, zero antisymmetric floor)
       admits a negative quadratic-form direction, so EVERY same-fiber Gram matrix `S_jw` on
       `Fin V ⊕ Fin V` in ANY dimension `d'` satisfies
       `0 < (M i₀ j₀) ^ 2 ≤ ∑ p, ∑ q, ((S_jw - jordanWielandt M) p q) ^ 2` (hence `S_jw ≠ H`);
     - **(a3)–(a4) Unconditional typed realization & `MotherPrimitive` readout bridge:** EVERY
       `M : Matrix (Fin V) (Fin V) ℝ` is realized with exact `0` error by typed
       `U : Fin V → SpeakingFiber V`, `W : Fin V → ListeningFiber V` (dimension `V` is proved here as an
       unconditional upper bound; as a standard linear-algebraic fact not formalized here, the minimum
       realizable dimension is `rank M`), and for ANY typed factorization `(U, W)` with
       `M i j = dirScore (U i) (W j)`, `dirScore (U i) (W j)` occupies the off-diagonal blocks of
       `jordanWielandt M` (with zero diagonal blocks) and equals `-motherEnergy` on
       `procrustesBondCoupling : Coupling (Fin 2)` at `R = 1`.
   - **(b1) Causal EMA universal cue×order blindness (ALL `ρ : ℝ`), positive-decay (`0 < ρ ≤ 1`) dichotomy, & explicit signed/magnitude crossover bounds:**
     - **(b1.1) Exact bridges to scalar commuting affine recurrence & salience bag:** for ALL `ρ : ℝ`,
       `emaRec ρ u₀ clause = affineRec (fun _ => ρ • (1 : Matrix (Fin d) (Fin d) ℝ)) (fun p => p.1 • p.2) u₀.val clause`
       and `emaRec ρ u₀ clause = salienceBagState ρ u₀ (fun k => ρ ^ (clause.length - 1 - k.val) * (clause[k]).1) (fun k => (clause[k]).2)`;
     - **(b1.2) Universal `ρ`-independent obstruction (cue × order interaction blindness):** for EVERY `ρ : ℝ`
       (including negative or non-contractive `ρ`, such as `ρ = -1`, where `|-1| = 1`) and ANY two
       equal-length clauses `clause₁.length = clause₂.length`,
       `emaRec ρ u₁ clause₁ - emaRec ρ u₁ clause₂ = emaRec ρ u₂ clause₁ - emaRec ρ u₂ clause₂`
       (zero interaction between the cue `u₀` and clause token order);
     - **(b1.3)–(b1.5) Positive-decay (`0 < ρ ≤ 1`) attenuation vs. permutation-blindness dichotomy:**
       - **(b1.3)** at `ρ = 1` (zero cue attenuation), `emaRec 1` is globally permutation-blind
         (`clause₁.Perm clause₂ → emaRec 1 u₀ clause₁ = emaRec 1 u₀ clause₂`);
       - **(b1.4)** for `0 < ρ < 1` and unit cue `euclidNorm u₀.val = 1`: cue norm decays strictly as `ρ ^ L → 0`,
         and `L₀ := explicitDecayHorizon ρ δ = Nat.floor (Real.log δ / Real.log ρ) + 1` satisfies `ρ ^ L < δ`
         for ALL `L ≥ L₀` (and is the **EXACT minimum horizon** `ρ ^ L < δ ↔ L₀ ≤ L` whenever `0 < δ ≤ 1`),
         so for `L ≥ L₀` any clause sum `D_L := ∑ k, w k • c k` with `δ ≤ euclidNorm D_L` has strictly larger
         norm than the decayed cue, AND for any readouts `w_t, w_d : ListeningFiber d` satisfying
         `dirScore u₀ w_t = 1`, `dirScore u₀ w_d = 0`, `dotProduct D_L w_t.val ≤ 0`, and alignment margin
         `δ ≤ dotProduct D_L w_d.val`, the distractor strictly flips the readout
         `dotProduct (salienceBagState ρ u₀ w c) w_t.val < dotProduct (salienceBagState ρ u₀ w c) w_d.val`;
       - **(b1.5)** on `salienceBagState`, every weight-preserving permutation (`∀ k, w (σ k) = w k`) collapses
         order identically (note: for constant nonzero salience `α ≠ 0` causal EMA with `0 < ρ < 1`, weights
         are pairwise distinct so only `σ = id` preserves them; non-trivial collapse requires non-constant
         salience compensating decay);
     - **(b1.6) Explicit signed & magnitude constant-salience crossover (all `ρ < 1`, zero existentials):**
       on step-by-step `emaRec ρ` with constant-salience orthogonal unit distractor `c_dist` (`0 < α`,
       `ρ < 1`), letting `s_L := emaRec ρ u₀ (List.replicate L (α, c_dist))`:
       - exact closed form `s_L = ρ ^ L • u₀ + (α * (1 - ρ ^ L) / (1 - ρ)) • c_dist` and exact signed
         criterion `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩ ↔ ρ ^ L < α / (1 - ρ + α)`;
       - for positive decay `0 < ρ < 1`: exact minimum attenuation horizon
         `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩ ↔ explicitDecayHorizon ρ (α / (1 - ρ + α)) ≤ L`;
       - for `ρ = 0`: `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩` holds for all `L ≥ 1`;
       - for negative contraction `-1 < ρ < 0`:
         - exact signed flip characterization `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩ ↔ Odd L ∨ explicitDecayHorizon |ρ| (α / (1 - ρ + α)) ≤ L`
           (in particular, `L = 1` signed-flips purely via cue sign inversion `ρ < 0 < α`);
         - exact `emaRec`-tied magnitude-overtaking criterion `|⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩| ↔ |ρ| ^ L * (1 - ρ) < α * (1 - ρ ^ L)`;
         - explicit sufficient magnitude horizon `explicitDecayHorizon |ρ| (α / (1 - ρ + α)) ≤ L → |⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩|`;
         - explicit necessary magnitude lower bound `|⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩| → explicitDecayHorizon |ρ| (α / (1 - |ρ| + α)) ≤ L`.
   - **(b2) Typed `SpeakingFiber` associative `R_super` folding, `MotherPrimitive` plaquette gap, & constructive `d ≥ 3` separation (universal trailing fillers + clause-dependent interposed analysis + `SO(2)` sharpness):**
     - **(b2.1)–(b2.2)** Exact chronological associativity `foldR R (l₁ ++ l₂) = foldR R l₂ * foldR R l₁`, exact
       equivalence `transportSpeakingList R l u = transportSpeaking (foldR R l) u`, exact `MotherPrimitive`
       directed readout identity, exact `L`-independent norm preservation for orthogonal families,
       and exact plaquette holonomy gap on `w_t := ⟨Q₁ *ᵥ u.val⟩`:
       `dirScore (transportSpeaking Q₁ u) w_t - dirScore (transportSpeaking Q₂ u) w_t = holonomyCurvatureEnergy H u.val = (1 / 2) * ‖(Q₁ - Q₂) *ᵥ u.val‖² ≥ 0`
       (`> 0 ↔ transportSpeaking Q₁ u ≠ transportSpeaking Q₂ u`) and
       `holonomyMatrixEnergy H = (1 / 2) * frobSq (Q₁ - Q₂) ≥ 0` (`> 0 ↔ Q₁ ≠ Q₂`);
     - **(b2.3)** Constructive separation for EVERY `d ≥ 3`:
       1. **Universal trailing orthogonal filler preservation:** with ANY orthogonal trailing filler `l_fill`,
          `Q_AB *ᵥ e₀` and `Q_BA *ᵥ e₀` are orthogonal unit vectors (`dirScore` `1` vs `0` against `⟨Q_AB *ᵥ e₀⟩`,
          distance `√2`, `MotherPrimitive` gap `+1`), with strictly non-zero cue×order interaction
          `(Q_AB e₀ - Q_BA e₀) - (Q_AB 0 - Q_BA 0) ≠ 0` (direct contrast to EMA `(b1.2)`!), while
          `emaRec 1` collapses order and `emaRec ρ` (`0 < ρ < 1`) flips `↔ explicitDecayHorizon ρ (α / (1 - ρ + α)) ≤ L`;
       2. **Clause-dependent interposed `SO(d)` analysis (positive family AND cancellation falsifier):**
          - the periodic interposed family `interposedClause k` of length `6 * k + 2` folds identically to the
            single non-identity rotation `Q_mid = R_A * R_B ≠ 1` for every `k` and produces orthogonal unit
            outputs (`Q_int_AB *ᵥ e₀ = -e₁ ⊥ -e₀ = Q_int_BA *ᵥ e₀`), distance `√2`, and `MotherPrimitive` gap `+1`;
          - conversely, the non-identity interposed family `cancelInterposedClause j := List.replicate (4 * j + 3) true`
            of length `4 * j + 3` folds identically to `Q_cancel = R_B ^ 3 ≠ 1` (`Q_cancel * R_B = R_B * Q_cancel = 1`,
            so `Q_cancel = R_B⁻¹`) and **erases** the order distinction completely (`Q_can_AB = R_A`, `Q_can_BA = R_A`,
            distance `0`, `MotherPrimitive` gap `0`)!
     - **(b2.4) `d ≥ 3` sharpness for `SO(d)`:** `rot2D` in `SO(2)` is universally abelian
       (`∀ θ₁ θ₂, IsOrthogonal (rot2D θ₁) ∧ (rot2D θ₁).det = 1 ∧ rot2D θ₁ * rot2D θ₂ = rot2D θ₂ * rot2D θ₁`).

2. **Non-Degenerate Non-Zero-Token `Base × Fiber` Separation (`nondegenerate_nonzero_token_fiber_bundle_separation`, `.rooted` via `MotherPrimitive.motherEnergy` & `procrustesBondCoupling : Coupling (Fin 2)`):**
   Formalizes the chronological affine recurrence `affineRec A z h₀ w` (`h_{t+1} = A tok *ᵥ h_t + z tok`)
   with ARBITRARY token embeddings `z` (covering all strictly non-zero unit-norm embeddings as well as `z = 0`):
   - **(a) Exact swap-difference identity, commuting affine-recurrence XOR impossibility, & chance attainment:**
     - **(a1)** Exact identity `affineRec A z h₀ [a, b] - affineRec A z h₀ [b, a] = (A b * A a - A a * A b) *ᵥ h₀ + ((A b - 1) *ᵥ z a - (A a - 1) *ᵥ z b)`;
     - **(a2)** Whenever `A a * A b = A b * A a`, the swap difference is `h₀`-independent, forcing the 2×2
       subject×order interaction contrast to vanish identically (`h([x₁, a, b]) + h([x₂, b, a]) = h([x₁, b, a]) + h([x₂, a, b])`)
       for EVERY `x₁, x₂, h_init` and EVERY embedding `z`; consequently, EVERY affine readout
       `L(h) = dotProduct w h + bias` obeys the universal minimax lower bounds `Δ_int / 4` (`ℓ∞`) and
       `Δ_int ^ 2 / 4` (`ℓ²`) for arbitrary targets `y₀₀, y₀₁, y₁₀, y₁₁` (`Δ_int := |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)|`);
       on `{0, 1}` XOR targets `(1, 0, 0, 1)`, this gives the **SHARP** minimax floors `≥ 1 / 2` (`ℓ∞`)
       and `≥ 1` (`ℓ²`) **ATTAINED WITH EXACT EQUALITY** by the constant chance readout `w = 0, bias = 1 / 2`,
       plus exact hyperplane inseparability `¬ (max (L h₀₁) (L h₁₀) < min (L h₀₀) (L h₁₁))` and
       `¬ (max (L h₀₀) (L h₁₁) < min (L h₀₁) (L h₁₀))`;
     - **(a3)–(a4)** Proves pairwise commutativity (together with `SO(2)^m` orthogonality and unit determinant)
       for ALL `m`-block `blockSO2 m θ` matrices `(a3)` and ALL diagonal matrices `(a4)`, so `(a2)`'s XOR
       obstruction applies directly to every such commuting operator family (instantiated for `blockSO2 1` in
       `NonVacuityExamples`).
   - **(b) State-level rigid orthogonal `O(D)` synonym-contraction obstruction (arbitrary `h₀` under shared synonym operator, suffix-only orthogonality):**
     - Whenever `∀ t ∈ w, IsOrthogonal (Q t)` and EITHER `h₀ = 0` OR `Q x₁ = Q x₂`,
       `affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w) = foldR Q w *ᵥ (z x₁ - z x₂)`, so
       `euclidNorm` preserves `euclidNorm (z x₁ - z x₂)` identically (ruling out any **state-level**
       contraction `κ < 1` whenever `z x₁ ≠ z x₂`). (See `SCOPE` and `NonVacuityExamples` for the
       honest distinction from readout-level invariance and `Q x₁ ≠ Q x₂` collapse at `h₀ ≠ 0`.)
   - **(c) Exact bilinear commutator decomposition, zero-init universality, product `bundleAffineRec` `MotherPrimitive` rooting, & 5-token `Fin 2 × Fin 3` strictly unit-norm realization:**
     - **(c1) General arbitrary-`A`, arbitrary-`h_init` bilinear commutator identity & zero-init universality:**
       for ANY `A, z, h_init, x₁, x₂, a, b`,
       `Δ := (h([x₁,a,b]) - h([x₁,b,a])) - (h([x₂,a,b]) - h([x₂,b,a])) = (A b * A a - A a * A b) *ᵥ (h₁ - h₂)`
       (where `h_i := A x_i *ᵥ h_init + z x_i`), so `Δ = 0 ↔ (A b * A a - A a * A b) *ᵥ (h₁ - h₂) = 0`, AND
       at `h_init = 0` universally over `(x₁, x₂)`:
       `(∀ x₁ x₂, Δ(x₁, x₂) = 0) ↔ (∀ x₁ x₂, (A b * A a - A a * A b) *ᵥ (z x₁ - z x₂) = 0)`;
     - **(c2) Explicit `bundleAffineRec` interaction split & `MotherPrimitive` rooting:** applies directly to
       `bundleAffineRec P z_b R z_f (0, 0)` with orthogonal `R a, R b ∈ O(D_f)`, proving the product
       split `(Δ_b, Δ_f)` and `holonomyCurvatureEnergy H (z_f x₁ - z_f x₂) = (1 / 2) * dotProduct Δ_f Δ_f ≥ 0`
       (`> 0 ↔ Δ_f ≠ 0`) and `holonomyMatrixEnergy H = (1 / 2) * frobSq (Q₁ - Q₂) ≥ 0` (`> 0 ↔ Q₁ ≠ Q₂`);
     - **(c3) Constructive 5-token `Fin 2 × Fin 3` witness (`BundleRoleTok`):** EVERY token has exact unit
       product norm `prodNorm = 1` (`euclidNorm z_b = 3 / 5`, `euclidNorm z_f = 4 / 5`); distinct
       rank-1 diagonal base contractions `diag(1/2, 0)` and `diag(1/3, 0)` collapse the surface synonym
       difference `24 / 25` along `e₁` to exact full-state equality `hB [syn₁, ...] = hB [syn₂, ...]` (for
       BOTH `[opA, opB]` and `[opB, opA]`), while `subjB` stays base-separated from `syn₁` for BOTH
       `[opA, opB]` AND `[opB, opA]`; non-canceling fiber shifts `c_ab ≠ c_ba`; `MotherPrimitive`
       plaquette gap `48 / 25 > 0` derived DIRECTLY from the witness's actual `Δ_f` via (c2); and
       `affineReadout roleXorWeight roleXorBias` solves `{0, 1}` XOR on all six trajectories with exact
       `0` error (and unnormalized linear `dotProduct roleXorWeight` separates `1/4` from `5/4`).

SCOPE (honest; do not round up):
- **External code boundary:** Standalone mathematical laws motivated by mechanisms audited in `d429`
  (`FV3` and `FV4`). No formal equivalence with any Python script or empirical benchmark is proved here.
- **Rooting scope (`root := .rooted`):** Both theorems reach the spine primitive `Foundation.Rung0.Coupling`
  via `MotherPrimitive.motherEnergy` on the single-bond 2-site `procrustesBondCoupling : Coupling (Fin 2)`
  (matching `ChiralStrategyAndGaugeComposition` and `FiberBundleCurvatureAndScaling`). Specifically,
  `motherEnergy` recasts the directed readout `dirScore` and squared commutator separation
  `(1 / 2) * ‖(Q₁ - Q₂) *ᵥ u‖²` as a 2-site energy difference; the purely algebraic/geometric clauses
  (Theorem 1`(a0)`–`(a3)`, 1`(b1)`, 1`(b2.4)`, Theorem 2`(a)`, 2`(b)`, 2`(c1)`) do not themselves invoke
  `motherEnergy`.
- **Theorem 1 typing, Gram, & EMA scope:**
  - `SpeakingFiber d` and `ListeningFiber d` are a compile-time typing discipline (isomorphic wrappers
    around `Fin d → ℝ`); the mathematical content is: (i) dual `GL(d)` covariance `(G, G_invᵀ)`
    (collapsing to identical action under `O(d)`), and (ii) the obstruction against **symmetric PSD Gram**
    readouts `⟨W' i, W' j⟩` (by contrast, a single embedding family scored with a non-symmetric bilinear
    kernel `⟨w_i, B w_j⟩` can realize arbitrary `M`). Part `(a3)` realizes arbitrary `M` in dimension `V`
    (as a standard linear-algebraic fact not formalized here, the minimum realizable dimension is `rank M ≤ V`).
    In `(a2)`, `(M i₀ j₀) ^ 2` is a non-zero lower bound on the `Fin V ⊕ Fin V` squared Frobenius error
    `∑ p, ∑ q, ((S_jw - jordanWielandt M) p q) ^ 2` (not tight in general; as a standard spectral fact not
    formalized here, the sharp squared Frobenius distance from `jordanWielandt M` to the PSD cone is
    `‖M‖_F² = ∑ σ_k²`, attained at `d' ≥ rank M`, which coincides with `(M 0 0)² = 1` in the `1 × 1` case
    witnessed in `NonVacuityExamples`).
  - In Part `(b1)`, the attenuation vs. permutation-blindness dichotomy holds strictly for **positive
    non-expansive decay `0 < ρ ≤ 1`**: for negative or non-contractive `ρ` (such as `ρ = -1`, where
    `|-1| = 1`, neither contractive nor expansive — witnessed in `NonVacuityExamples`), `emaRec (-1)`
    preserves unit cue norm `|(-1)^L| = 1` AND distinguishes clause-only order
    `[(1, e₁), (1, e₂)] ≠ [(1, e₂), (1, e₁)]`. The universal `ρ`-independent obstruction proved for
    EVERY `ρ : ℝ` is **zero cue × order interaction** `(b1.2)`, bridged directly to Theorem 2`(a2)` via
    `(b1.1)` (`emaRec = affineRec (ρ • I)`).
  - In `(b1.4)`, `δ` in the readout-flip clause is the distractor alignment margin `δ ≤ ⟨D_L, w_d⟩`
    (not merely `δ ≤ ‖D_L‖`, which alone does not force a flip even AT `L = L₀` when `D_L ⊥ w_d`, witnessed
    at `L = L₀ = 3` in `NonVacuityExamples`, alongside below-horizon `L = 1` and `⟨D_L, w_t⟩ > 0`
    sharpness witnesses; scaling an unnormalized `w_d` scales `δ`, so meaningful comparison fixes unit
    readouts as in `(b1.6)`). `salienceBagState` allows arbitrary free weights `w` (specializing to causal
    `emaRec` at `w k = ρ ^ (L - 1 - k) * α_k`). In `(b1.5)`, for constant nonzero salience `α ≠ 0` causal
    EMA with `0 < ρ < 1`, causal weights are pairwise distinct so only `σ = id` preserves them; non-trivial
    permutation collapse requires non-constant salience offsetting decay (e.g., equal weights `![1/4, 1/4]`
    at `ρ = 1/2` correspond to causal saliences `α = (1/2, 1/4)`).
  - In `(b1.6)`, for negative decay `ρ < 0`, the signed criterion `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩` fires at
    every odd `L` (e.g. `L = 1`) purely from **cue sign inversion** (`ρ < 0 < α`), NOT attenuation (at
    `ρ = -1, α = 1/100`, `L = 1` flips signed readout while cue magnitude is `100×` distractor magnitude,
    and every even `L = 2 * k` cancels the distractor identically — both proved in `NonVacuityExamples`).
    For negative contraction `-1 < ρ < 0`, the actual `emaRec` distractor coefficient `α (1 - ρ ^ L) / (1 - ρ)`
    is an alternating sum, so genuine magnitude overtaking `|⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩|` is equivalent to
    `|ρ| ^ L * (1 - ρ) < α * (1 - ρ ^ L)`, guaranteed for `L ≥ explicitDecayHorizon |ρ| (α / (1 - ρ + α))`
    (sufficient horizon) and implying `L ≥ explicitDecayHorizon |ρ| (α / (1 - |ρ| + α))` (necessary lower
    bound only — strictly loose at `ρ = -1/2, α = 1/4, L = 2`, where `s₂ = (1/4) e₀ + (1/8) e₁` does NOT
    overtake, while true magnitude overtaking holds iff `3 ≤ L`, witnessed in `NonVacuityExamples`).
  - In `(b2)`, `foldR` is a pure multiplicative orthogonal operator fold with no additive distractors,
    and noiseless `emaRec` with an orthogonal distractor retains positive cue projection `ρ ^ L > 0`
    for `0 < ρ < 1` (the flip compares fixed readout scores against `u₀` vs `c_dist`). Trailing orthogonal
    filler preservation in `(b2.3)` is **universal** over ALL `O(d)` fillers `l_fill`, whereas **interposed**
    separation is **clause-dependent**: `interposedClause k` (length `6 * k + 2`) folds to the single
    non-identity rotation `Q_mid = R_A * R_B` for every `k` and produces orthogonal outputs `-e₁ ⊥ -e₀`,
    whereas `cancelInterposedClause j := List.replicate (4 * j + 3) true` (length `4 * j + 3`) folds to
    `Q_cancel = R_B ^ 3 = R_B⁻¹ ≠ 1` and erases order separation identically (`Q_can_AB = R_A = Q_can_BA`,
    distance `0`, `MotherPrimitive` gap `0`); more generally (standard geometric fact, not formalized here),
    an interposed `(1, 2)`-plane rotation by `θ` yields inner product `-sin θ`. `3 ≤ d` is sharp for `SO(d)`
    because `SO(2)` is abelian (`(b2.4)` and Theorem 2`(a3)` at `m = 1`), whereas `O(2)` is already
    non-abelian via reflections (standard group-theoretic fact, not formalized here).
- **Theorem 2 structural-class, readout, & witness scope:**
  - Part `(a)`'s XOR impossibility applies to **affine/linear readouts** `h ↦ ⟨w, h⟩ + bias` of the final
    recurrent state `h`; a nonlinear readout (e.g., quadratic or MLP) on four distinct states can solve
    XOR. For arbitrary targets `y`, `Δ_int / 4` and `Δ_int ^ 2 / 4` are universal lower bounds (exact
    attainment for arbitrary `y` is **guaranteed when** the 4 states form a non-degenerate parallelogram —
    sufficient, not necessary), whereas for `{0, 1}` XOR the floors `1 / 2` and `1` are ALWAYS attained
    identically by constant chance `w = 0, bias = 1 / 2`.
  - With non-zero operator embeddings, a commuting recurrence CAN distinguish `[a, b]` from `[b, a]`
    on a single fixed subject (witnessed for `blockSO2 1`); commutativity kills the **subject × order
    interaction**.
  - Part `(b)` rules out **state-level contraction** of synonyms with distinct recurrent embeddings
    `z x₁ ≠ z x₂` under suffix-orthogonal `O(D)` recurrences when `h₀ = 0` or `Q x₁ = Q x₂`. It does
    NOT rule out: (i) **readout-level** synonym invariance (witnessed via a genuine rigid `O(5)` `affineRec`
    on `Fin 5` matching all six XOR readouts while keeping states `24/25` apart), (ii) pre-collapsed fiber
    synonyms (witnessed via the rigid `O(3)` fiber-alone recurrence), or (iii) state collapse when `h₀ ≠ 0`
    and `Q x₁ ≠ Q x₂` (witnessed via the 1D orthogonal collapse `Q x₁ = 1, Q x₂ = -1, h₀ = ![1]`; as an
    immediate direct-sum corollary not separately bundled as a 4th witness, an `O(1) ⊕ O(3)` recurrence at
    `h₀ ≠ 0` with synonym-specific operators can simultaneously collapse the synonym pair and solve the
    `roleFiberOp` XOR task, so the state-level `O(D)` vs product-bundle separation specifically requires
    `h₀ = 0 ∨ Q x₁ = Q x₂`).
  - In the 5-token `BundleRoleTok` witness, `roleBaseOp .opA = diag(1/2, 0)` and `roleBaseOp .opB = diag(1/3, 0)`
    are singular rank-1 diagonal contractions (scaled projections onto `e₀`, not idempotent projections;
    exact synonym collapse along `e₁` comes from the zero eigenvalue, while the semantic `e₀` gap
    contracts by `1 / 6` per `(opA, opB)` pair, so base separation holds at finite depth, not as depth
    `→ ∞`), and fiber synonym embeddings are identical (`roleFiberEmb .syn₁ = roleFiberEmb .syn₂`, so
    full-state collapse is nontrivial in the base channel only). Theorem 2 separates commuting affine
    recurrences and state-level-contraction-obstructed rigid `O(D)` recurrences from the product
    `Base × Fiber` class, NOT unrestricted `GL(D)`.
  - Quantified token alphabets `{Tok : Type}` in BOTH Theorem 1 and Theorem 2 live in universe `0`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FiberBundleCurvatureAndScaling
import Foundation.Rung0_Substrate.SpectralRankAndDirectedLatentGeometry

namespace Foundation.Rung0.BipartiteFiberFoldingVsEMA

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.FiberBundleCurvatureAndScaling
open Foundation.Rung0.SpectralRankDirected
open scoped BigOperators Matrix

/-! ============================================================================
    SECTION 1 — SHARED ALGEBRAIC, ORTHOGONAL, & HOLONOMY HELPERS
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
  · intro h; subst h; simp [dotProduct]

private lemma dotProduct_self_pos_iff {D : ℕ} (v : Fin D → ℝ) :
    0 < dotProduct v v ↔ v ≠ 0 := by
  constructor
  · intro hpos hzero; subst hzero; simp [dotProduct] at hpos
  · intro hne
    rcases (dotProduct_self_nonneg v).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((dotProduct_self_eq_zero_iff v).mp heq.symm) hne

private lemma euclidNorm_pos_iff {D : ℕ} (v : Fin D → ℝ) :
    0 < euclidNorm v ↔ v ≠ 0 := by
  unfold euclidNorm
  rw [Real.sqrt_pos, dotProduct_self_pos_iff]

private lemma isOrthogonal_mul {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) (hB : IsOrthogonal B) : IsOrthogonal (A * B) := by
  rw [isOrthogonal_iff_transpose_mul_self]
  exact orth_mul hA.1 hB.1

private lemma isOrthogonal_transpose {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) : IsOrthogonal Aᵀ :=
  ⟨by simpa [Matrix.transpose_transpose] using hA.2,
   by simpa [Matrix.transpose_transpose] using hA.1⟩

private lemma isOrthogonal_one {D : ℕ} : IsOrthogonal (1 : Matrix (Fin D) (Fin D) ℝ) :=
  ⟨by simp, by simp⟩

private lemma frobSq_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ frobSq X :=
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
  · intro hpos hzero; subst hzero; simp [frobSq] at hpos
  · intro hne
    rcases (frobSq_nonneg X).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((frobSq_eq_zero_iff X).mp heq.symm) hne

private lemma trace_colVec_eq_dot {D : ℕ} (u v : Fin D → ℝ) (R : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Rᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (R *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq {D : ℕ} (u v : Fin D → ℝ) (R : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) R)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (R *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 R
  rw [hm.2, trace_colVec_eq_dot]

private lemma dotProduct_sub_self_orth {D : ℕ} {u v : Fin D → ℝ}
    (hnorm : dotProduct u u = dotProduct v v) :
    dotProduct (u - v) (u - v) = 2 * (dotProduct u u - dotProduct u v) := by
  simp only [dotProduct, Pi.sub_apply] at hnorm ⊢
  have hexp : ∑ i : Fin D, (u i - v i) * (u i - v i)
      = (∑ i : Fin D, u i * u i) + (∑ i : Fin D, v i * v i) - 2 * ∑ i : Fin D, u i * v i := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  linarith

private lemma frobSq_one_eq_trace_one {D : ℕ} :
    frobSq (1 : Matrix (Fin D) (Fin D) ℝ) = Matrix.trace (1 : Matrix (Fin D) (Fin D) ℝ) := by
  unfold frobSq
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.one_apply]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_eq_single i]
  · simp
  · intro j _ hji
    have hij : i ≠ j := hji.symm
    simp [hij]
  · intro hm; exact absurd (Finset.mem_univ i) hm

private lemma frobSq_left_orth_mul {D N : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) (A : Matrix (Fin D) (Fin N) ℝ) :
    frobSq (Q * A) = frobSq A := by
  have h0 := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 A (0 : Matrix (Fin D) (Fin N) ℝ)).2.1 Q hQ).2.2.1
  simpa [frobSq] using h0

private lemma holonomyCurvatureEnergy_orth_eq {D : ℕ} {H : Matrix (Fin D) (Fin D) ℝ}
    (hH : IsOrthogonal H) (u : Fin D → ℝ) :
    holonomyCurvatureEnergy H u = (1 / 2 : ℝ) * dotProduct (H *ᵥ u - u) (H *ᵥ u - u) := by
  unfold holonomyCurvatureEnergy
  rw [motherEnergy_colVec_eq, motherEnergy_colVec_eq, Matrix.one_mulVec]
  have hnorm : dotProduct (H *ᵥ u) (H *ᵥ u) = dotProduct u u := orth_preserves_dotProduct hH.1 u u
  have hdiff := dotProduct_sub_self_orth hnorm
  have hcomm : dotProduct (H *ᵥ u) u = dotProduct u (H *ᵥ u) := dotProduct_comm _ _
  linarith

private lemma holonomyMatrixEnergy_orth_eq {D : ℕ} {H : Matrix (Fin D) (Fin D) ℝ}
    (hH : IsOrthogonal H) :
    holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (H - 1) := by
  unfold holonomyMatrixEnergy
  have hmH := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).1 H
  have hm1 := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).1 1
  have hf := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) (1 : Matrix (Fin D) (Fin D) ℝ)).2.1 H hH).2.2.1
  rw [hmH.2, hm1.2]
  simp only [Matrix.transpose_one, Matrix.mul_one] at hf ⊢
  rw [frobSq_one_eq_trace_one] at hf
  linarith

/-- Shared orthogonal-pair holonomy identities powering BOTH Theorem 1(b2) and Theorem 2(c). -/
private lemma orth_pair_holonomy_identities {D : ℕ}
    {Q₁ Q₂ : Matrix (Fin D) (Fin D) ℝ} (hQ₁ : IsOrthogonal Q₁) (hQ₂ : IsOrthogonal Q₂)
    (u : Fin D → ℝ) :
    let H := Q₂ᵀ * Q₁
    IsOrthogonal H ∧
    holonomyCurvatureEnergy H u = (1 / 2 : ℝ) * dotProduct ((Q₁ - Q₂) *ᵥ u) ((Q₁ - Q₂) *ᵥ u) ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₂)
        ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₁)
          ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      = holonomyCurvatureEnergy H u ∧
    holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (Q₁ - Q₂) := by
  dsimp only
  set H := Q₂ᵀ * Q₁
  have hH : IsOrthogonal H := isOrthogonal_mul (isOrthogonal_transpose hQ₂) hQ₁
  have hQ2H : Q₂ * H = Q₁ := by
    dsimp only [H]
    rw [← Matrix.mul_assoc, hQ₂.2, Matrix.one_mul]
  have hvec_iso : dotProduct (H *ᵥ u - u) (H *ᵥ u - u)
      = dotProduct ((Q₁ - Q₂) *ᵥ u) ((Q₁ - Q₂) *ᵥ u) := by
    have heq : (Q₁ - Q₂) *ᵥ u = Q₂ *ᵥ (H *ᵥ u - u) := by
      rw [Matrix.sub_mulVec, Matrix.mulVec_sub, Matrix.mulVec_mulVec, hQ2H]
    rw [heq, orth_preserves_dotProduct hQ₂.1]
  have hcurv : holonomyCurvatureEnergy H u
      = (1 / 2 : ℝ) * dotProduct ((Q₁ - Q₂) *ᵥ u) ((Q₁ - Q₂) *ᵥ u) := by
    rw [holonomyCurvatureEnergy_orth_eq hH, hvec_iso]
  have hgap : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₂)
        ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₁)
          ![embedRectToComplex (colVec (Q₁ *ᵥ u)), embedRectToComplex (colVec u)]
      = holonomyCurvatureEnergy H u := by
    rw [hcurv, motherEnergy_colVec_eq, motherEnergy_colVec_eq, Matrix.sub_mulVec]
    have hnorm : dotProduct (Q₁ *ᵥ u) (Q₁ *ᵥ u) = dotProduct (Q₂ *ᵥ u) (Q₂ *ᵥ u) := by
      rw [orth_preserves_dotProduct hQ₁.1, orth_preserves_dotProduct hQ₂.1]
    have hdiff := dotProduct_sub_self_orth hnorm
    linarith
  have hmat : holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (Q₁ - Q₂) := by
    rw [holonomyMatrixEnergy_orth_eq hH]
    have hmul : Q₂ * (H - 1) = Q₁ - Q₂ := by rw [Matrix.mul_sub, hQ2H, Matrix.mul_one]
    rw [← frobSq_left_orth_mul hQ₂ (H - 1), hmul]
  exact ⟨hH, hcurv, hgap, hmat⟩

private lemma frobSq_sym_skew_split {V : ℕ} (S M : Matrix (Fin V) (Fin V) ℝ) (hS : Sᵀ = S) :
    frobSq (S - M) =
      frobSq (S - (1 / 2 : ℝ) • (M + Mᵀ)) + (1 / 4 : ℝ) * frobSq (M - Mᵀ) := by
  have hSym : ∀ i j, S i j = S j i := fun i j => by
    have := congrFun (congrFun hS i) j
    simpa [Matrix.transpose_apply] using this.symm
  have hcross : ∑ i : Fin V, ∑ j : Fin V,
      (S i j - (M i j + M j i) / 2) * ((M i j - M j i) / 2) = 0 := by
    have hflip : ∑ i : Fin V, ∑ j : Fin V,
        (S i j - (M i j + M j i) / 2) * ((M i j - M j i) / 2)
      = -(∑ i : Fin V, ∑ j : Fin V,
        (S i j - (M i j + M j i) / 2) * ((M i j - M j i) / 2)) := by
      calc ∑ i : Fin V, ∑ j : Fin V,
            (S i j - (M i j + M j i) / 2) * ((M i j - M j i) / 2)
          = ∑ j : Fin V, ∑ i : Fin V,
            (S j i - (M j i + M i j) / 2) * ((M j i - M i j) / 2) := rfl
        _ = ∑ i : Fin V, ∑ j : Fin V,
            (S j i - (M j i + M i j) / 2) * ((M j i - M i j) / 2) := Finset.sum_comm
        _ = -(∑ i : Fin V, ∑ j : Fin V,
            (S i j - (M i j + M j i) / 2) * ((M i j - M j i) / 2)) := by
            rw [← Finset.sum_neg_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [← Finset.sum_neg_distrib]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [hSym i j]
            ring
    linarith
  unfold frobSq
  simp only [Matrix.sub_apply, Matrix.smul_apply, Matrix.add_apply, Matrix.transpose_apply, smul_eq_mul]
  have hsplit : ∑ i : Fin V, ∑ j : Fin V, (S i j - M i j) ^ 2
      = (∑ i : Fin V, ∑ j : Fin V, (S i j - 1 / 2 * (M i j + M j i)) ^ 2)
        + (1 / 4 : ℝ) * (∑ i : Fin V, ∑ j : Fin V, (M i j - M j i) ^ 2)
        - 2 * (∑ i : Fin V, ∑ j : Fin V, (S i j - (M i j + M j i) / 2) * ((M i j - M j i) / 2)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hsplit, hcross]
  ring

/-- Cauchy–Schwarz Frobenius lower bound for any quadratic form `vᵀ X v` on any finite type `ι`. -/
private lemma quadForm_sq_le_sum_sq {ι : Type*} [Fintype ι] (X : Matrix ι ι ℝ) (v : ι → ℝ) :
    (dotProduct v (X *ᵥ v)) ^ 2 ≤ (dotProduct v v) ^ 2 * (∑ i : ι, ∑ j : ι, (X i j) ^ 2) := by
  have hquad : dotProduct v (X *ᵥ v) = ∑ p : ι × ι, (v p.1 * v p.2) * X p.1 p.2 := by
    rw [Fintype.sum_prod_type]
    simp only [dotProduct, Matrix.mulVec]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hnorm_prod : ∑ p : ι × ι, (v p.1 * v p.2) ^ 2 = (dotProduct v v) ^ 2 := by
    rw [Fintype.sum_prod_type]
    simp only [dotProduct, sq, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hX_prod : ∑ p : ι × ι, (X p.1 p.2) ^ 2 = ∑ i : ι, ∑ j : ι, (X i j) ^ 2 :=
    Fintype.sum_prod_type _
  rw [hquad, ← hnorm_prod, ← hX_prod]
  exact Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun p : ι × ι => v p.1 * v p.2)
    (fun p : ι × ι => X p.1 p.2)

private lemma relChainL_append_eq {Tok : Type*} {d : ℕ}
    (R : Tok → Matrix (Fin d) (Fin d) ℝ) (l₁ l₂ : List Tok) :
    relChainL R (l₁ ++ l₂) = relChainL R l₂ * relChainL R l₁ := by
  rw [relChainL_eq_relChain_reverse, relChainL_eq_relChain_reverse, relChainL_eq_relChain_reverse,
    List.reverse_append, relChain_append]

private lemma relChainL_orth_mem {Tok : Type*} {d : ℕ}
    (R : Tok → Matrix (Fin d) (Fin d) ℝ) (l : List Tok)
    (hR : ∀ a ∈ l, IsOrthogonal (R a)) :
    IsOrthogonal (relChainL R l) := by
  induction l with
  | nil =>
    simpa [relChainL] using isOrthogonal_one
  | cons a rest ih =>
    have hsplit : relChainL R (a :: rest) = relChainL R rest * R a := by
      have h := relChainL_append_eq R [a] rest
      simpa [relChainL] using h
    rw [hsplit]
    exact isOrthogonal_mul (ih fun b hb => hR b (List.mem_cons_of_mem a hb))
      (hR a (List.mem_cons_self))

private lemma relChainL_orth {Tok : Type*} {d : ℕ}
    (R : Tok → Matrix (Fin d) (Fin d) ℝ) (hR : ∀ a, IsOrthogonal (R a)) (l : List Tok) :
    IsOrthogonal (relChainL R l) :=
  relChainL_orth_mem R l fun a _ => hR a

private lemma rot2D_comm_eq (α β : ℝ) : rot2D α * rot2D β = rot2D β * rot2D α := by
  have hperm : ([false, true] : List Bool).Perm [true, false] := List.Perm.swap true false []
  have h := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.2.2.2.1.2
    (fun b : Bool => if b then β else α) hperm
  simpa [relChain] using h

private lemma rot2D_isOrthogonal_and_det (θ : ℝ) :
    IsOrthogonal (rot2D θ) ∧ (rot2D θ).det = 1 :=
  procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.2.2.2.1.1 θ

end SharedHelpers

/-! ============================================================================
    SECTION 2 — SHARED AFFINE RECURRENCE & THEOREM 1 (BIPARTITE FIBER & EMA)
    ============================================================================ -/

section BipartiteFiberAndEMA

/-- Chronological affine linear recurrence `h_{t+1} = A tok *ᵥ h_t + z tok` starting from `h₀`.
Shared across Theorem 1 (`emaRec` specialization at `A _ = ρ • 1`) and Theorem 2. -/
def affineRec {Tok : Type*} {D : ℕ}
    (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
    (h₀ : Fin D → ℝ) (w : List Tok) : Fin D → ℝ :=
  w.foldl (fun h tok => A tok *ᵥ h + z tok) h₀

/-- Explicitly typed outgoing ("speaking" / sender) fiber state `u ∈ ℝ^d` of a bipartite dual
bundle. Distinct as a Lean type from `ListeningFiber d` (compile-time readout typing discipline,
and covariant under `GL(d)` gauge change `u ↦ G *ᵥ u`). -/
@[ext] structure SpeakingFiber (d : ℕ) where
  val : Fin d → ℝ

/-- Explicitly typed incoming ("listening" / receiver) fiber state `w ∈ ℝ^d` of a bipartite dual
bundle. Distinct as a Lean type from `SpeakingFiber d` (compile-time readout typing discipline,
and contravariant under `GL(d)` gauge change `w ↦ G_invᵀ *ᵥ w`). -/
@[ext] structure ListeningFiber (d : ℕ) where
  val : Fin d → ℝ

/-- Typed directed bilinear readout `⟨u, w⟩` pairing a `SpeakingFiber d` with a `ListeningFiber d`. -/
def dirScore {d : ℕ} (u : SpeakingFiber d) (w : ListeningFiber d) : ℝ :=
  dotProduct u.val w.val

/-- Same-fiber Euclidean Gram readout `⟨w₁, w₂⟩` on `ListeningFiber d` (always symmetric and PSD,
formalizing the `d429 FV3` `W_in` vs `U_out` substitution defect). -/
def sameListeningScore {d : ℕ} (w₁ w₂ : ListeningFiber d) : ℝ :=
  dotProduct w₁.val w₂.val

/-- Covariant linear/gauge transport acting on `SpeakingFiber d`: `u ↦ G *ᵥ u`. -/
def transportSpeaking {d : ℕ} (G : Matrix (Fin d) (Fin d) ℝ) (u : SpeakingFiber d) :
    SpeakingFiber d :=
  ⟨G *ᵥ u.val⟩

/-- Contravariant dual transport acting on `ListeningFiber d` for inverse gauge `G_inv`:
`w ↦ G_invᵀ *ᵥ w` (preserving `dirScore` identically for every `G_inv * G = 1`, i.e., `GL(d)`). -/
def transportListening {d : ℕ} (G_inv : Matrix (Fin d) (Fin d) ℝ) (w : ListeningFiber d) :
    ListeningFiber d :=
  ⟨G_invᵀ *ᵥ w.val⟩

/-- Chronological associative composite operator `R_super = R_{L-1} * ... * R_0` over a token list
`l : List Tok` (`relChainL R l`). -/
def foldR {Tok : Type*} {d : ℕ}
    (R : Tok → Matrix (Fin d) (Fin d) ℝ) (l : List Tok) : Matrix (Fin d) (Fin d) ℝ :=
  relChainL R l

/-- Chronological step-by-step speaking-fiber transport applying `R a` left-to-right along `l`. -/
def transportSpeakingList {Tok : Type*} {d : ℕ}
    (R : Tok → Matrix (Fin d) (Fin d) ℝ) (l : List Tok) (u : SpeakingFiber d) :
    SpeakingFiber d :=
  l.foldl (fun acc a => transportSpeaking (R a) acc) u

/-- Explicit closed-form finite overtaking horizon `⌊log δ / log ρ⌋₊ + 1` beyond which `ρ ^ L < δ`
holds for every `L ≥ L₀` whenever `0 < ρ < 1` and `0 < δ`. -/
noncomputable def explicitDecayHorizon (ρ δ : ℝ) : ℕ :=
  Nat.floor (Real.log δ / Real.log ρ) + 1

/-- General salience-weighted linear cue-plus-bag state `ρ^L • u₀ + ∑ k : Fin L, w k • c k`
(with free per-slot weights `w`; specializes to causal `emaRec` at `w k = ρ ^ (L - 1 - k) * α_k`). -/
def salienceBagState {d L : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d)
    (w : Fin L → ℝ) (c : Fin L → Fin d → ℝ) : Fin d → ℝ :=
  ρ ^ L • u₀.val + ∑ k : Fin L, w k • c k

/-- Chronological step-by-step causal linear EMA recurrence `h_{k+1} = ρ • h_k + α_k • c_k`
starting from `u₀.val`. -/
def emaRec {d : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d) (clause : List (ℝ × (Fin d → ℝ))) :
    Fin d → ℝ :=
  clause.foldl (fun h p => ρ • h + p.1 • p.2) u₀.val

/-- Periodic 2-token generator `[true, false]` repeated `3 * k + 1` times (length `6 * k + 2`).
Under the `Bool` operator encoding `false ↦ gaugeRot01 d`, `true ↦ gaugeRot12 d`, because
`(gaugeRot01 d * gaugeRot12 d) ^ 3 = 1`, every member of this family folds to the single
non-identity `SO(d)` rotation `gaugeRot01 d * gaugeRot12 d ≠ 1`. -/
def interposedClause (k : ℕ) : List Bool :=
  (List.replicate (3 * k + 1) ([true, false] : List Bool)).flatten

/-- Interposed cancellation family `List.replicate (4 * j + 3) true` (length `4 * j + 3`).
Under the `Bool` operator encoding `false ↦ gaugeRot01 d`, `true ↦ gaugeRot12 d`, because
`(gaugeRot12 d) ^ 4 = 1`, every member folds to the non-identity rotation
`(gaugeRot12 d) ^ 3 = (gaugeRot12 d)⁻¹ ≠ 1`, which erases order separation between
`[false] ++ l ++ [true]` and `[true] ++ l ++ [false]` completely. -/
def cancelInterposedClause (j : ℕ) : List Bool :=
  List.replicate (4 * j + 3) true

private lemma pow_lt_of_ge_explicitDecayHorizon {ρ δ : ℝ} (hρ_pos : 0 < ρ) (hρ_lt : ρ < 1)
    (hδ : 0 < δ) {L : ℕ} (hL : explicitDecayHorizon ρ δ ≤ L) :
    ρ ^ L < δ := by
  have hlogρ_neg : Real.log ρ < 0 := Real.log_neg hρ_pos hρ_lt
  have hfloor_lt : Real.log δ / Real.log ρ < (explicitDecayHorizon ρ δ : ℝ) := by
    unfold explicitDecayHorizon
    push_cast
    exact Nat.lt_floor_add_one (Real.log δ / Real.log ρ)
  have hL_gt : Real.log δ / Real.log ρ < (L : ℝ) :=
    lt_of_lt_of_le hfloor_lt (Nat.cast_le.mpr hL)
  have hmul : (L : ℝ) * Real.log ρ < Real.log δ := by
    have h1 := mul_lt_mul_of_neg_right hL_gt hlogρ_neg
    rwa [div_mul_cancel₀ _ hlogρ_neg.ne] at h1
  have hexp : Real.exp ((L : ℝ) * Real.log ρ) < Real.exp (Real.log δ) :=
    Real.exp_lt_exp.mpr hmul
  rw [Real.exp_log hδ] at hexp
  have hrpow : Real.exp ((L : ℝ) * Real.log ρ) = ρ ^ L := by
    rw [mul_comm, Real.exp_mul, Real.exp_log hρ_pos, Real.rpow_natCast]
  rwa [hrpow] at hexp

/-- Exact minimality of `explicitDecayHorizon` for `0 < ρ < 1` and `0 < δ ≤ 1`:
`ρ ^ L < δ ↔ explicitDecayHorizon ρ δ ≤ L`. -/
private lemma pow_lt_iff_ge_explicitDecayHorizon {ρ δ : ℝ} (hρ_pos : 0 < ρ) (hρ_lt : ρ < 1)
    (hδ_pos : 0 < δ) (hδ_le : δ ≤ 1) (L : ℕ) :
    ρ ^ L < δ ↔ explicitDecayHorizon ρ δ ≤ L := by
  constructor
  · intro hlt
    have hlogρ_neg : Real.log ρ < 0 := Real.log_neg hρ_pos hρ_lt
    have hlogδ_le : Real.log δ ≤ 0 := Real.log_nonpos hδ_pos.le hδ_le
    have hdiv_nonneg : 0 ≤ Real.log δ / Real.log ρ :=
      div_nonneg_of_nonpos hlogδ_le hlogρ_neg.le
    have hlog_lt : Real.log (ρ ^ L) < Real.log δ :=
      Real.log_lt_log (pow_pos hρ_pos L) hlt
    rw [Real.log_pow] at hlog_lt
    have hdiv_lt : Real.log δ / Real.log ρ < (L : ℝ) := by
      have h1 := mul_lt_mul_of_neg_right hlog_lt (inv_lt_zero.mpr hlogρ_neg)
      rw [mul_assoc, mul_inv_cancel₀ hlogρ_neg.ne, mul_one] at h1
      simpa [div_eq_mul_inv] using h1
    unfold explicitDecayHorizon
    have hfl : Nat.floor (Real.log δ / Real.log ρ) < L :=
      (Nat.floor_lt hdiv_nonneg).mpr hdiv_lt
    omega
  · exact pow_lt_of_ge_explicitDecayHorizon hρ_pos hρ_lt hδ_pos

private lemma gram_psd {ι : Type*} [Fintype ι] {d' : ℕ} (W' : ι → ListeningFiber d')
    (v : ι → ℝ) :
    0 ≤ dotProduct v ((fun i j => sameListeningScore (W' i) (W' j) : Matrix ι ι ℝ) *ᵥ v) := by
  let s : Fin d' → ℝ := ∑ i : ι, v i • (W' i).val
  have heq : dotProduct v ((fun i j => sameListeningScore (W' i) (W' j) : Matrix ι ι ℝ) *ᵥ v)
      = dotProduct s s := by
    simp only [s, dotProduct, Matrix.mulVec, sameListeningScore,
      Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    calc ∑ i : ι, v i * ∑ j : ι, (∑ k : Fin d', (W' i).val k * (W' j).val k) * v j
        = ∑ i : ι, ∑ j : ι, ∑ k : Fin d', (v i * (W' i).val k) * (v j * (W' j).val k) := by
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_mul, Finset.mul_sum]
          exact Finset.sum_congr rfl fun k _ => by ring
      _ = ∑ k : Fin d', (∑ i : ι, v i * (W' i).val k) * (∑ j : ι, v j * (W' j).val k) := by
          rw [Finset.sum_comm]
          trans ∑ j : ι, ∑ k : Fin d', ∑ i : ι, (v i * (W' i).val k) * (v j * (W' j).val k)
          · exact Finset.sum_congr rfl fun j _ => Finset.sum_comm
          · rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => ?_
            rw [Finset.sum_mul]
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.mul_sum]
  rw [heq]
  exact dotProduct_self_nonneg s

private lemma gram_indef_frobSq_lower_bound {ι : Type*} [Fintype ι] {d' : ℕ}
    (M : Matrix ι ι ℝ) (W' : ι → ListeningFiber d') (v : ι → ℝ)
    (hv_unit : dotProduct v v = 1) (hv_neg : dotProduct v (M *ᵥ v) < 0) :
    let S : Matrix ι ι ℝ := fun i j => sameListeningScore (W' i) (W' j)
    0 < (dotProduct v (M *ᵥ v)) ^ 2 ∧
    (dotProduct v (M *ᵥ v)) ^ 2 ≤ ∑ i : ι, ∑ j : ι, ((S - M) i j) ^ 2 ∧
    S ≠ M := by
  dsimp only
  set S : Matrix ι ι ℝ := fun i j => sameListeningScore (W' i) (W' j)
  have hpsd : 0 ≤ dotProduct v (S *ᵥ v) := gram_psd W' v
  have hdiff : dotProduct v ((S - M) *ᵥ v) = dotProduct v (S *ᵥ v) - dotProduct v (M *ᵥ v) := by
    rw [Matrix.sub_mulVec, dotProduct_sub]
  have hpos_neg : 0 < -dotProduct v (M *ᵥ v) := by linarith
  have hle_diff : -dotProduct v (M *ᵥ v) ≤ dotProduct v ((S - M) *ᵥ v) := by linarith
  have hsq1 : (dotProduct v (M *ᵥ v)) ^ 2 ≤ (dotProduct v ((S - M) *ᵥ v)) ^ 2 := by
    have h := pow_le_pow_left₀ (le_of_lt hpos_neg) hle_diff 2
    simpa [neg_sq] using h
  have hcs := quadForm_sq_le_sum_sq (S - M) v
  rw [hv_unit, one_pow, one_mul] at hcs
  have hpos_sq : 0 < (dotProduct v (M *ᵥ v)) ^ 2 := sq_pos_of_neg hv_neg
  have hbound : (dotProduct v (M *ᵥ v)) ^ 2 ≤ ∑ i : ι, ∑ j : ι, ((S - M) i j) ^ 2 :=
    le_trans hsq1 hcs
  refine ⟨hpos_sq, hbound, fun heq => ?_⟩
  rw [heq, sub_self] at hbound
  simp at hbound
  linarith

private lemma jordanWielandt_gram_obstruction {V d' : ℕ} (M : Matrix (Fin V) (Fin V) ℝ)
    (W' : (Fin V ⊕ Fin V) → ListeningFiber d') (i₀ j₀ : Fin V) (hM : M i₀ j₀ ≠ 0) :
    let H := jordanWielandt M
    let S_jw : Matrix (Fin V ⊕ Fin V) (Fin V ⊕ Fin V) ℝ :=
      fun p q => sameListeningScore (W' p) (W' q)
    Hᵀ = H ∧
    0 < (M i₀ j₀) ^ 2 ∧
    (M i₀ j₀) ^ 2 ≤ ∑ p : Fin V ⊕ Fin V, ∑ q : Fin V ⊕ Fin V, ((S_jw - H) p q) ^ 2 ∧
    S_jw ≠ H := by
  dsimp only
  set H := jordanWielandt M
  have hHsym : Hᵀ = H := by
    ext p q
    rcases p with i | i <;> rcases q with j | j <;> simp [H, jordanWielandt]
  let sgn : ℝ := if 0 < M i₀ j₀ then -1 else 1
  have hsgn_sq : sgn ^ 2 = 1 := by
    dsimp only [sgn]; split_ifs <;> norm_num
  have hsgn_mul : sgn * M i₀ j₀ = -|M i₀ j₀| := by
    dsimp only [sgn]
    split_ifs with hp
    · rw [abs_of_pos hp]; ring
    · have hneg : M i₀ j₀ < 0 := lt_of_le_of_ne (not_lt.mp hp) hM
      rw [abs_of_neg hneg]; ring
  let v : (Fin V ⊕ Fin V) → ℝ := fun p =>
    match p with
    | Sum.inl i => if i = i₀ then 1 / Real.sqrt 2 else 0
    | Sum.inr j => if j = j₀ then sgn / Real.sqrt 2 else 0
  have hne2 : Real.sqrt 2 ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (by norm_num))
  have hv_unit : dotProduct v v = 1 := by
    simp only [dotProduct, Fintype.sum_sum_type, v]
    have h1 : (∑ i : Fin V, (if i = i₀ then 1 / Real.sqrt 2 else 0) *
        (if i = i₀ then 1 / Real.sqrt 2 else 0)) = 1 / 2 := by
      rw [Finset.sum_eq_single i₀]
      · simp only [↓reduceIte]; field_simp [hne2]; rw [Real.sq_sqrt (by norm_num)]
      · intro i _ hi; simp [hi]
      · intro hm; exact absurd (Finset.mem_univ i₀) hm
    have h2 : (∑ j : Fin V, (if j = j₀ then sgn / Real.sqrt 2 else 0) *
        (if j = j₀ then sgn / Real.sqrt 2 else 0)) = 1 / 2 := by
      rw [Finset.sum_eq_single j₀]
      · simp only [↓reduceIte, ← sq, div_pow, hsgn_sq, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
      · intro j _ hj; simp [hj]
      · intro hm; exact absurd (Finset.mem_univ j₀) hm
    rw [h1, h2]; norm_num
  have hv_quad : dotProduct v (H *ᵥ v) = -|M i₀ j₀| := by
    simp only [dotProduct, Matrix.mulVec, Fintype.sum_sum_type, H, jordanWielandt, v,
      Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂, Matrix.fromBlocks_apply₂₁,
      Matrix.fromBlocks_apply₂₂, Matrix.zero_apply, zero_mul, Finset.sum_const_zero,
      zero_add, add_zero, Matrix.transpose_apply]
    have hL : (∑ i : Fin V, (if i = i₀ then 1 / Real.sqrt 2 else 0) *
        ∑ j : Fin V, M i j * (if j = j₀ then sgn / Real.sqrt 2 else 0))
        = (sgn * M i₀ j₀) / 2 := by
      rw [Finset.sum_eq_single i₀]
      · simp only [↓reduceIte]
        rw [Finset.sum_eq_single j₀]
        · simp only [↓reduceIte]
          field_simp [hne2]
          rw [Real.sq_sqrt (by norm_num)]; ring
        · intro j _ hj; simp [hj]
        · intro hm; exact absurd (Finset.mem_univ j₀) hm
      · intro i _ hi; simp [hi]
      · intro hm; exact absurd (Finset.mem_univ i₀) hm
    have hR : (∑ j : Fin V, (if j = j₀ then sgn / Real.sqrt 2 else 0) *
        ∑ i : Fin V, M i j * (if i = i₀ then 1 / Real.sqrt 2 else 0))
        = (sgn * M i₀ j₀) / 2 := by
      rw [Finset.sum_eq_single j₀]
      · simp only [↓reduceIte]
        rw [Finset.sum_eq_single i₀]
        · simp only [↓reduceIte]
          field_simp [hne2]
          rw [Real.sq_sqrt (by norm_num)]
        · intro i _ hi; simp [hi]
        · intro hm; exact absurd (Finset.mem_univ i₀) hm
      · intro j _ hj; simp [hj]
      · intro hm; exact absurd (Finset.mem_univ j₀) hm
    rw [hL, hR, hsgn_mul]; ring
  have hv_neg : dotProduct v (H *ᵥ v) < 0 := by
    rw [hv_quad]
    linarith [abs_pos.mpr hM]
  have hobs := gram_indef_frobSq_lower_bound H W' v hv_unit hv_neg
  have hsq_eq : (dotProduct v (H *ᵥ v)) ^ 2 = (M i₀ j₀) ^ 2 := by
    rw [hv_quad, neg_sq, sq_abs]
  rw [hsq_eq] at hobs
  exact ⟨hHsym, hobs.1, hobs.2.1, hobs.2.2⟩

private lemma transportSpeakingList_eq_foldR {Tok : Type*} {d : ℕ}
    (R : Tok → Matrix (Fin d) (Fin d) ℝ) (l : List Tok) (u : SpeakingFiber d) :
    transportSpeakingList R l u = transportSpeaking (foldR R l) u := by
  have haux : ∀ (w : List Tok) (acc : SpeakingFiber d),
      w.foldl (fun s a => transportSpeaking (R a) s) acc = transportSpeaking (foldR R w) acc := by
    intro w
    induction w with
    | nil =>
      intro acc
      ext i
      simp [foldR, relChainL, transportSpeaking]
    | cons a rest ih =>
      intro acc
      simp only [List.foldl_cons]
      rw [ih]
      ext i
      have hfold : foldR R (a :: rest) = foldR R rest * R a := by
        have h := relChainL_append_eq R [a] rest
        simpa [foldR, relChainL] using h
      rw [hfold]
      simp [transportSpeaking, Matrix.mulVec_mulVec]
  exact haux l u

private lemma emaRec_eq_affineRec {d : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d)
    (clause : List (ℝ × (Fin d → ℝ))) :
    emaRec ρ u₀ clause =
      affineRec (fun _ => ρ • (1 : Matrix (Fin d) (Fin d) ℝ))
        (fun p => p.1 • p.2) u₀.val clause := by
  unfold emaRec affineRec
  have hfn : (fun (h : Fin d → ℝ) (p : ℝ × (Fin d → ℝ)) => ρ • h + p.1 • p.2)
      = fun h p => (ρ • (1 : Matrix (Fin d) (Fin d) ℝ)) *ᵥ h + p.1 • p.2 := by
    funext h p
    rw [Matrix.smul_mulVec, Matrix.one_mulVec]
  rw [hfn]

private lemma emaRec_unroll {d : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d)
    (clause : List (ℝ × (Fin d → ℝ))) :
    emaRec ρ u₀ clause =
      salienceBagState ρ u₀
        (fun k : Fin clause.length => ρ ^ (clause.length - 1 - k.val) * (clause[k]).1)
        (fun k : Fin clause.length => (clause[k]).2) := by
  unfold salienceBagState
  have haux : ∀ (l : List (ℝ × (Fin d → ℝ))) (h : Fin d → ℝ),
      l.foldl (fun acc p => ρ • acc + p.1 • p.2) h =
        ρ ^ l.length • h +
          ∑ k : Fin l.length, (ρ ^ (l.length - 1 - k.val) * (l[k]).1) • (l[k]).2 := by
    intro l
    induction l with
    | nil =>
      intro h; simp
    | cons p rest ih =>
      intro h
      simp only [List.foldl_cons]
      rw [ih]
      simp only [List.length_cons, Fin.sum_univ_succ]
      have hpow : ρ ^ rest.length • (ρ • h + p.1 • p.2)
          = ρ ^ (rest.length + 1) • h + (ρ ^ rest.length * p.1) • p.2 := by
        rw [smul_add, smul_smul, smul_smul, ← pow_succ]
      rw [hpow, add_assoc]
      congr 1
      have hhead : (ρ ^ (rest.length + 1 - 1 - (0 : Fin (rest.length + 1)).val) *
          ((p :: rest)[(0 : Fin (rest.length + 1))]).1) • ((p :: rest)[(0 : Fin (rest.length + 1))]).2
          = (ρ ^ rest.length * p.1) • p.2 := by
        simp
      rw [hhead]
      congr 1
      refine Finset.sum_congr rfl fun k _ => ?_
      simp only [Fin.getElem_fin, Fin.val_succ, List.getElem_cons_succ]
      have hexp : rest.length + 1 - 1 - (k.val + 1) = rest.length - 1 - k.val := by omega
      rw [hexp]
  exact haux clause u₀.val

private lemma emaRec_one_eq_add_sum {d : ℕ} (u₀ : SpeakingFiber d)
    (clause : List (ℝ × (Fin d → ℝ))) :
    emaRec 1 u₀ clause = u₀.val + (clause.map (fun p => p.1 • p.2)).sum := by
  have haux : ∀ (l : List (ℝ × (Fin d → ℝ))) (h : Fin d → ℝ),
      l.foldl (fun acc p => (1 : ℝ) • acc + p.1 • p.2) h = h + (l.map (fun p => p.1 • p.2)).sum := by
    intro l
    induction l with
    | nil => intro h; simp
    | cons p rest ih =>
      intro h
      simp only [List.foldl_cons, List.map_cons, List.sum_cons]
      rw [ih, one_smul, add_assoc]
  exact haux clause u₀.val

private lemma emaRec_replicate_eq {d : ℕ} {ρ : ℝ} (hρ1 : ρ ≠ 1) (u₀ : SpeakingFiber d)
    (α : ℝ) (c : Fin d → ℝ) (L : ℕ) :
    emaRec ρ u₀ (List.replicate L (α, c)) =
      ρ ^ L • u₀.val + (α * (1 - ρ ^ L) / (1 - ρ)) • c := by
  have h1mρ : 1 - ρ ≠ 0 := sub_ne_zero.mpr hρ1.symm
  induction L with
  | zero =>
    simp [emaRec]
  | succ n ih =>
    have hrep : List.replicate (n + 1) (α, c) = List.replicate n (α, c) ++ [(α, c)] :=
      List.replicate_succ'
    unfold emaRec at ih ⊢
    rw [hrep, List.foldl_append, ih]
    simp only [List.foldl_cons, List.foldl_nil]
    ext i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    rw [pow_succ']
    field_simp [h1mρ]
    ring

private lemma emaRec_replicate_flip_iff {d : ℕ} {ρ α : ℝ} (hρ_lt : ρ < 1)
    (hα_pos : 0 < α) (u₀ : SpeakingFiber d) (c : Fin d → ℝ)
    (hu : dotProduct u₀.val u₀.val = 1) (hc : dotProduct c c = 1)
    (horth : dotProduct u₀.val c = 0) (L : ℕ) :
    dotProduct (emaRec ρ u₀ (List.replicate L (α, c))) u₀.val
      < dotProduct (emaRec ρ u₀ (List.replicate L (α, c))) c
      ↔ ρ ^ L < α / (1 - ρ + α) := by
  have hρ1 : ρ ≠ 1 := ne_of_lt hρ_lt
  have h1mρ : 0 < 1 - ρ := by linarith
  have hden : 0 < 1 - ρ + α := by linarith
  have hcu : dotProduct c u₀.val = 0 := by rw [dotProduct_comm, horth]
  rw [emaRec_replicate_eq hρ1]
  rw [add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
    smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
    hu, hc, horth, hcu]
  simp only [mul_one, mul_zero, add_zero, zero_add]
  rw [lt_div_iff₀ hden, lt_div_iff₀ h1mρ]
  constructor <;> intro h <;> nlinarith

private lemma gaugeRot01_mul_gaugeRot12_cube {d : ℕ} (hd : 3 ≤ d) :
    (gaugeRot01 d * gaugeRot12 d) ^ 3 = 1 := by
  have h2 : ∀ i j : Fin d, (gaugeRot01 d * gaugeRot12 d) i j =
      if i.val = 0 ∧ j.val = 2 then 1
      else if i.val = 1 ∧ j.val = 0 then 1
      else if i.val = 2 ∧ j.val = 1 then 1
      else if 3 ≤ i.val ∧ i = j then 1
      else 0 := by
    intro i j
    rw [Matrix.mul_apply]
    by_cases hi0 : i.val = 0
    · rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin d)]
      · by_cases hj2 : j.val = 2
        · simp [gaugeRot01, gaugeRot12, hi0, hj2]
        · simp [gaugeRot01, gaugeRot12, hi0, hj2]
      · intro k _ hk
        have hk1 : k.val ≠ 1 := fun h => hk (Fin.ext h)
        simp [gaugeRot01, hi0, hk1]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    · by_cases hi1 : i.val = 1
      · rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin d)]
        · by_cases hj0 : j.val = 0
          · have hj_eq : (⟨0, by omega⟩ : Fin d) = j := Fin.ext hj0.symm
            simp [gaugeRot01, gaugeRot12, hi1, hj0, hj_eq]
          · have hj_ne : (⟨0, by omega⟩ : Fin d) ≠ j := fun h => hj0 (congrArg Fin.val h).symm
            simp [gaugeRot01, gaugeRot12, hi1, hj0, hj_ne]
        · intro k _ hk
          have hk0 : k.val ≠ 0 := fun h => hk (Fin.ext h)
          simp [gaugeRot01, hi1, hk0]
        · intro hm; exact absurd (Finset.mem_univ _) hm
      · by_cases hi2 : i.val = 2
        · rw [Finset.sum_eq_single (⟨2, by omega⟩ : Fin d)]
          · have hi_eq : i = ⟨2, by omega⟩ := Fin.ext hi2
            by_cases hj1 : j.val = 1
            · simp [gaugeRot01, gaugeRot12, hi_eq, hj1]
            · simp [gaugeRot01, gaugeRot12, hi_eq, hj1]
          · intro k _ hk
            have hk2 : k.val ≠ 2 := fun h => hk (Fin.ext h)
            have hik : i ≠ k := fun h => hk2 (by rw [← h]; exact hi2)
            simp [gaugeRot01, hi2, hik]
          · intro hm; exact absurd (Finset.mem_univ _) hm
        · have hi3 : 3 ≤ i.val := by omega
          have hi2ge : 2 ≤ i.val := by omega
          rw [Finset.sum_eq_single i]
          · by_cases hij : i = j
            · subst hij
              simp [gaugeRot01, gaugeRot12, hi0, hi1, hi2, hi3, hi2ge]
            · simp [gaugeRot01, gaugeRot12, hi0, hi1, hi2, hi3, hi2ge, hij]
          · intro k _ hk
            have hik : i ≠ k := hk.symm
            simp [gaugeRot01, hi0, hi1, hik]
          · intro hm; exact absurd (Finset.mem_univ _) hm
  set M := gaugeRot01 d * gaugeRot12 d
  have hM_mul : ∀ A : Matrix (Fin d) (Fin d) ℝ, ∀ i j : Fin d,
      (M * A) i j =
        if i.val = 0 then A ⟨2, by omega⟩ j
        else if i.val = 1 then A ⟨0, by omega⟩ j
        else if i.val = 2 then A ⟨1, by omega⟩ j
        else A i j := by
    intro A i j
    rw [Matrix.mul_apply]
    by_cases hi0 : i.val = 0
    · rw [Finset.sum_eq_single (⟨2, by omega⟩ : Fin d)]
      · simp [M, h2, hi0]
      · intro k _ hk
        have hk2 : k.val ≠ 2 := fun h => hk (Fin.ext h)
        simp [M, h2, hi0, hk2]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    · by_cases hi1 : i.val = 1
      · rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin d)]
        · simp [M, h2, hi1]
        · intro k _ hk
          have hk0 : k.val ≠ 0 := fun h => hk (Fin.ext h)
          simp [M, h2, hi1, hk0]
        · intro hm; exact absurd (Finset.mem_univ _) hm
      · by_cases hi2 : i.val = 2
        · rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin d)]
          · simp [M, h2, hi2]
          · intro k _ hk
            have hk1 : k.val ≠ 1 := fun h => hk (Fin.ext h)
            simp [M, h2, hi2, hk1]
          · intro hm; exact absurd (Finset.mem_univ _) hm
        · have hi3 : 3 ≤ i.val := by omega
          rw [Finset.sum_eq_single i]
          · simp [M, h2, hi0, hi1, hi2, hi3]
          · intro k _ hk
            have hik : i ≠ k := hk.symm
            simp [M, h2, hi0, hi1, hi2, hik]
          · intro hm; exact absurd (Finset.mem_univ _) hm
  rw [pow_succ, pow_succ, pow_one, Matrix.mul_assoc]
  ext i j
  rw [hM_mul (M * M), hM_mul M, hM_mul M, hM_mul M, hM_mul M]
  simp only [Matrix.one_apply]
  by_cases hi0 : i.val = 0
  · by_cases hj0 : j.val = 0
    · have hij : i = j := Fin.ext (by omega)
      simp [hj0, hij, M, h2]
    · have hij : i ≠ j := fun h => hj0 (by rw [← h]; exact hi0)
      simp [hi0, hj0, hij, M, h2]
  · by_cases hi1 : i.val = 1
    · by_cases hj1 : j.val = 1
      · have hij : i = j := Fin.ext (by omega)
        simp [hj1, hij, M, h2]
      · have hij : i ≠ j := fun h => hj1 (by rw [← h]; exact hi1)
        simp [hi1, hj1, hij, M, h2]
    · by_cases hi2 : i.val = 2
      · by_cases hj2 : j.val = 2
        · have hij : i = j := Fin.ext (by omega)
          simp [hj2, hij, M, h2]
        · have hij : i ≠ j := fun h => hj2 (by rw [← h]; exact hi2)
          simp [hi2, hj2, hij, M, h2]
      · have hi3 : 3 ≤ i.val := by omega
        simp [hi0, hi1, hi2, hi3, M, h2]

private lemma interposedClause_length (k : ℕ) : (interposedClause k).length = 6 * k + 2 := by
  unfold interposedClause
  simp [List.length_flatten, List.map_replicate, List.sum_replicate]
  omega

private lemma foldR_interposedClause {d : ℕ} (hd : 3 ≤ d) (k : ℕ) :
    let R_op : Bool → Matrix (Fin d) (Fin d) ℝ := fun b => if b then gaugeRot12 d else gaugeRot01 d
    foldR R_op (interposedClause k) = gaugeRot01 d * gaugeRot12 d := by
  dsimp only
  set R_op : Bool → Matrix (Fin d) (Fin d) ℝ := fun b => if b then gaugeRot12 d else gaugeRot01 d
  have hrep_pow : ∀ n : ℕ, foldR R_op (List.replicate n ([true, false] : List Bool)).flatten
      = (gaugeRot01 d * gaugeRot12 d) ^ n := by
    intro n
    induction n with
    | zero => simp [foldR, relChainL]
    | succ m ih =>
      rw [List.replicate_succ, List.flatten_cons, foldR, relChainL_append_eq]
      change foldR R_op (List.replicate m [true, false]).flatten * foldR R_op [true, false] = _
      rw [ih]
      have hgen : foldR R_op [true, false] = gaugeRot01 d * gaugeRot12 d := by
        simp [foldR, relChainL, R_op]
      rw [hgen, pow_succ]
  unfold interposedClause
  rw [hrep_pow (3 * k + 1), pow_succ, pow_mul, gaugeRot01_mul_gaugeRot12_cube hd, one_pow, one_mul]

private lemma gaugeRot_e0_e1_actions {d : ℕ} (hd : 3 ≤ d) :
    let e₀ : Fin d → ℝ := Pi.single (⟨0, by omega⟩ : Fin d) 1
    let e₁ : Fin d → ℝ := Pi.single (⟨1, by omega⟩ : Fin d) 1
    let e₂ : Fin d → ℝ := Pi.single (⟨2, by omega⟩ : Fin d) 1
    gaugeRot01 d *ᵥ e₀ = e₁ ∧
    gaugeRot01 d *ᵥ e₁ = -e₀ ∧
    gaugeRot01 d *ᵥ e₂ = e₂ ∧
    gaugeRot12 d *ᵥ e₀ = e₀ ∧
    gaugeRot12 d *ᵥ e₁ = e₂ ∧
    gaugeRot12 d *ᵥ e₂ = -e₁ := by
  dsimp only
  set e₀ : Fin d → ℝ := Pi.single (⟨0, by omega⟩ : Fin d) 1
  set e₁ : Fin d → ℝ := Pi.single (⟨1, by omega⟩ : Fin d) 1
  set e₂ : Fin d → ℝ := Pi.single (⟨2, by omega⟩ : Fin d) 1
  have hmul_single : ∀ (M : Matrix (Fin d) (Fin d) ℝ) (j : Fin d),
      M *ᵥ Pi.single j (1 : ℝ) = fun i => M i j := by
    intro M j; ext i
    simp [Matrix.mulVec, dotProduct, Pi.single_apply]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hmul_single]; ext i
    by_cases h1 : i = ⟨1, by omega⟩
    · subst h1; simp [gaugeRot01, e₁]
    · have h1v : i.val ≠ 1 := fun h => h1 (Fin.ext h)
      simp [gaugeRot01, e₁, h1, h1v]
      intro h2 heq; have := congrArg Fin.val heq; dsimp only at this; omega
  · rw [hmul_single]; ext i
    by_cases h0 : i = ⟨0, by omega⟩
    · subst h0; simp [gaugeRot01, e₀]
    · have h0v : i.val ≠ 0 := fun h => h0 (Fin.ext h)
      simp [gaugeRot01, e₀, h0, h0v]
      intro h2 heq; have := congrArg Fin.val heq; dsimp only at this; omega
  · rw [hmul_single]; ext i
    by_cases h2 : i = ⟨2, by omega⟩
    · subst h2; simp [gaugeRot01, e₂]
    · simp [gaugeRot01, e₂, h2]
  · rw [hmul_single]; ext i
    by_cases h0 : i = ⟨0, by omega⟩
    · subst h0; simp [gaugeRot12, e₀]
    · simp [gaugeRot12, e₀, h0]
  · rw [hmul_single]; ext i
    by_cases h2 : i = ⟨2, by omega⟩
    · subst h2; simp [gaugeRot12, e₂]
    · have h2v : i.val ≠ 2 := fun h => h2 (Fin.ext h)
      simp [gaugeRot12, e₂, h2, h2v]
      intro h03 heq; have := congrArg Fin.val heq; dsimp only at this; omega
  · rw [hmul_single]; ext i
    by_cases h1 : i = ⟨1, by omega⟩
    · subst h1; simp [gaugeRot12, e₁]
    · have h1v : i.val ≠ 1 := fun h => h1 (Fin.ext h)
      simp [gaugeRot12, e₁, h1, h1v]
      intro h03 heq; have := congrArg Fin.val heq; dsimp only at this; omega

private lemma gaugeRot12_pow_four {d : ℕ} (hd : 3 ≤ d) :
    (gaugeRot12 d) ^ 4 = 1 := by
  have hact := gaugeRot_e0_e1_actions hd
  have hfix : ∀ j : Fin d, j.val ≠ 1 → j.val ≠ 2 →
      gaugeRot12 d *ᵥ Pi.single j (1 : ℝ) = Pi.single j 1 := by
    intro j hj1 hj2
    have hj03 : j.val = 0 ∨ 3 ≤ j.val := by omega
    ext i
    simp only [Matrix.mulVec, dotProduct, Pi.single_apply, mul_ite, mul_one, mul_zero,
      Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
    by_cases hij : i = j
    · subst hij; simp [gaugeRot12, hj1, hj2, hj03]
    · simp only [hij, ↓reduceIte]
      by_cases hi1 : i.val = 1
      · simp [gaugeRot12, hi1, hj2]
      · by_cases hi2 : i.val = 2
        · simp [gaugeRot12, hi2, hj1]
        · simp [gaugeRot12, hi1, hi2, hij]
  have hcol : ∀ k : Fin d, (gaugeRot12 d) ^ 4 *ᵥ Pi.single k (1 : ℝ) = Pi.single k 1 := by
    intro k
    have hpow : (gaugeRot12 d) ^ 4 *ᵥ Pi.single k (1 : ℝ)
        = gaugeRot12 d *ᵥ (gaugeRot12 d *ᵥ (gaugeRot12 d *ᵥ (gaugeRot12 d *ᵥ Pi.single k 1))) := by
      rw [show (4 : ℕ) = 1 + 1 + 1 + 1 from rfl, pow_add, pow_add, pow_add, pow_one,
        ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
    rw [hpow]
    by_cases hk1 : k.val = 1
    · have hk : k = ⟨1, by omega⟩ := Fin.ext hk1
      rw [hk, hact.2.2.2.2.1, hact.2.2.2.2.2, Matrix.mulVec_neg, hact.2.2.2.2.1,
        Matrix.mulVec_neg, hact.2.2.2.2.2, neg_neg]
    · by_cases hk2 : k.val = 2
      · have hk : k = ⟨2, by omega⟩ := Fin.ext hk2
        rw [hk, hact.2.2.2.2.2, Matrix.mulVec_neg, hact.2.2.2.2.1, Matrix.mulVec_neg,
          hact.2.2.2.2.2, neg_neg, hact.2.2.2.2.1]
      · rw [hfix k hk1 hk2, hfix k hk1 hk2, hfix k hk1 hk2, hfix k hk1 hk2]
  ext i j
  have hi := congrFun (hcol j) i
  simpa [Matrix.mulVec, dotProduct, Pi.single_apply, Matrix.one_apply, eq_comm] using hi

private lemma cancelInterposedClause_length (j : ℕ) :
    (cancelInterposedClause j).length = 4 * j + 3 := by
  simp [cancelInterposedClause]

private lemma foldR_cancelInterposedClause {d : ℕ} (hd : 3 ≤ d) (j : ℕ) :
    let R_op : Bool → Matrix (Fin d) (Fin d) ℝ := fun b => if b then gaugeRot12 d else gaugeRot01 d
    foldR R_op (cancelInterposedClause j) = (gaugeRot12 d) ^ 3 := by
  dsimp only
  set R_op : Bool → Matrix (Fin d) (Fin d) ℝ := fun b => if b then gaugeRot12 d else gaugeRot01 d
  have hrep_pow : ∀ n : ℕ, foldR R_op (List.replicate n true) = (gaugeRot12 d) ^ n := by
    intro n
    induction n with
    | zero => simp [foldR, relChainL]
    | succ m ih =>
      rw [List.replicate_succ, show true :: List.replicate m true = [true] ++ List.replicate m true from rfl,
        foldR, relChainL_append_eq]
      change foldR R_op (List.replicate m true) * foldR R_op [true] = _
      rw [ih]
      have hgen : foldR R_op [true] = gaugeRot12 d := by simp [foldR, relChainL, R_op]
      rw [hgen, pow_succ]
  unfold cancelInterposedClause
  rw [hrep_pow (4 * j + 3), pow_add, pow_mul, gaugeRot12_pow_four hd, one_pow, one_mul]

/-- **THEOREM 1 (TYPED BIPARTITE DUAL-FIBER COVARIANCE, SYMMETRIC/PSD GRAM OBSTRUCTION, & SALIENT-EMA VS. ASSOCIATIVE `R_super` FOLDING).**
Formalizes:
- **(a) `GL(d)` dual covariance, symmetric/PSD Gram obstructions, Jordan–Wielandt negative-direction bound, & unconditional typed realization:**
  - **(a0)** Dual `GL(d)` invariance `dirScore (transportSpeaking G u) (transportListening G_inv w) = dirScore u w`
    for every `G_inv * G = 1`;
  - **(a1)** Every same-fiber Gram matrix `S i j := sameListeningScore (W' i) (W' j)` in any dimension `d'` is
    symmetric (`Sᵀ = S`) AND positive semidefinite (`0 ≤ vᵀ S v`), forcing pairwise `ℓ∞` (`≥ |M i j - M j i| / 2`),
    pairwise `ℓ²` (`(S i j - M i j)² + (S j i - M j i)² = (M i j - M j i)² / 2 + 2 (S i j - (M i j + M j i) / 2)²`),
    global Frobenius Pythagorean (`frobSq (S - M) = frobSq (S - (1/2)•(M + Mᵀ)) + (1/4) * frobSq (M - Mᵀ)`),
    AND PSD negative-direction lower bounds (`0 < (vᵀ M v)² ≤ frobSq (S - M)` whenever `‖v‖ = 1` and `vᵀ M v < 0`);
  - **(a2)** For any nonzero `M` (`M i₀ j₀ ≠ 0`), its symmetric lift `jordanWielandt M` admits a negative
    quadratic-form direction, forcing `(M i₀ j₀)² ≤ ∑ p, ∑ q, ((S_jw - jordanWielandt M) p q)²` against
    every same-fiber Gram matrix `S_jw`;
  - **(a3)–(a4)** Unconditional typed zero-error realization of EVERY `M` in dimension `V`, Jordan–Wielandt
    off-diagonal block embedding, and exact `MotherPrimitive` readout bridge at `R = 1`;
- **(b1) Causal EMA universal cue×order interaction blindness (`∀ ρ : ℝ`), positive-decay (`0 < ρ ≤ 1`) dichotomy, & explicit signed/magnitude crossover bounds:**
  - **(b1.1)** Exact bridge `emaRec ρ u₀ clause = affineRec (fun _ => ρ • 1) ... = salienceBagState ρ u₀ ...`;
  - **(b1.2)** Universal `ρ`-independent cue×order interaction blindness
    (`emaRec ρ u₁ c₁ - emaRec ρ u₁ c₂ = emaRec ρ u₂ c₁ - emaRec ρ u₂ c₂` for all `ρ : ℝ` whenever `c₁.length = c₂.length`);
  - **(b1.3)** Global permutation blindness at `ρ = 1` (`clause₁.Perm clause₂ → emaRec 1 u₀ clause₁ = emaRec 1 u₀ clause₂`);
  - **(b1.4)** For `0 < ρ < 1` and unit `u₀`: cue norm `ρ ^ L → 0`, EXPLICIT closed-form horizon
    `L₀ := explicitDecayHorizon ρ δ = ⌊log δ / log ρ⌋₊ + 1` satisfying `ρ ^ L < δ ↔ L₀ ≤ L` whenever `0 < δ ≤ 1`
    (exact minimality!), and for all `L ≥ L₀` forcing distractor norm dominance AND flipping any readout
    satisfying `dirScore u₀ w_t = 1, dirScore u₀ w_d = 0, ⟨D_L, w_t⟩ ≤ 0, δ ≤ ⟨D_L, w_d⟩`;
  - **(b1.5)** Weight-preserving permutation invariance on `salienceBagState` (for constant nonzero salience
    `α ≠ 0` EMA with `0 < ρ < 1`, weights are distinct so non-trivial permutations require decay-offsetting salience);
  - **(b1.6)** Explicit closed-form signed & magnitude constant-salience crossover (all `ρ < 1`, zero existentials):
    letting `s_L := emaRec ρ u₀ (List.replicate L (α, c_dist))`:
    exact signed `↔` criterion `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩ ↔ ρ ^ L < α / (1 - ρ + α)`; for `0 < ρ < 1`,
    exact minimum attenuation horizon `↔ explicitDecayHorizon ρ (α / (1 - ρ + α)) ≤ L`; for `ρ = 0`, `L ≥ 1`;
    for `-1 < ρ < 0`: exact signed criterion `⟨s_L, u₀⟩ < ⟨s_L, c_dist⟩ ↔ Odd L ∨ explicitDecayHorizon |ρ| (α / (1 - ρ + α)) ≤ L`,
    exact `emaRec`-tied magnitude criterion `|⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩| ↔ |ρ| ^ L * (1 - ρ) < α * (1 - ρ ^ L)`,
    explicit sufficient magnitude horizon `explicitDecayHorizon |ρ| (α / (1 - ρ + α)) ≤ L → |⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩|`,
    and explicit necessary magnitude lower bound `|⟨s_L, u₀⟩| < |⟨s_L, c_dist⟩| → explicitDecayHorizon |ρ| (α / (1 - |ρ| + α)) ≤ L`;
- **(b2) Typed `SpeakingFiber` associative `R_super` folding, constructive `d ≥ 3` trailing & clause-dependent interposed analysis, & `SO(2)` sharpness:**
  - **(b2.1)–(b2.2)** Chronological associativity, step-by-step equivalence, `MotherPrimitive` readout bridge,
    `L`-independent orthogonal isometry, and exact plaquette holonomy gap on `w_t := ⟨Q₁ *ᵥ u.val⟩`;
  - **(b2.3)** Constructive `d ≥ 3` separation: (1) universal orthogonal trailing fillers `l_fill` (orthogonal
    unit states `Q_AB e₀ ⊥ Q_BA e₀`, `dirScore` `1` vs `0` against `⟨Q_AB e₀⟩`, distance `√2`, `MotherPrimitive`
    gap `+1`, AND non-zero cue×order interaction contrasting with EMA `(b1.2)`), (2) periodic interposed `SO(d)`
    family `interposedClause k` (length `6 * k + 2`, folding identically to `Q_mid = R_A * R_B ≠ 1`,
    `Q_int_AB e₀ = -e₁ ⊥ -e₀ = Q_int_BA e₀`, distance `√2`, gap `+1`), AND (3) interposed cancellation falsifier
    `cancelInterposedClause j` (length `4 * j + 3`, folding to `Q_cancel = R_B ^ 3 ≠ 1` with `Q_cancel * R_B = R_B * Q_cancel = 1`,
    collapsing `Q_can_AB = R_A = Q_can_BA`, distance `0`, gap `0`);
  - **(b2.4)** `SO(2)` abelianness (`rot2D θ₁ * rot2D θ₂ = rot2D θ₂ * rot2D θ₁`), making `3 ≤ d` sharp for `SO(d)`. -/
theorem bipartite_gauge_fiber_typing_and_ema_separation :
    -- (a) GL(d) dual covariance, symmetric/PSD Gram obstructions, Jordan–Wielandt negative-direction bound, & typed realization
    ((∀ {d : ℕ} (G G_inv : Matrix (Fin d) (Fin d) ℝ), G_inv * G = 1 →
        ∀ (u : SpeakingFiber d) (w : ListeningFiber d),
          dirScore (transportSpeaking G u) (transportListening G_inv w) = dirScore u w) ∧
     (∀ {V d' : ℕ} (M : Matrix (Fin V) (Fin V) ℝ) (W' : Fin V → ListeningFiber d'),
        let S : Matrix (Fin V) (Fin V) ℝ := fun i j => sameListeningScore (W' i) (W' j)
        Sᵀ = S ∧
        (∀ i j : Fin V, S i j = S j i) ∧
        (∀ v : Fin V → ℝ, 0 ≤ dotProduct v (S *ᵥ v)) ∧
        (∀ i j : Fin V,
          |M i j - M j i| / 2 ≤ max |S i j - M i j| |S j i - M j i| ∧
          (M i j ≠ M j i → 0 < max |S i j - M i j| |S j i - M j i|) ∧
          (S i j - M i j) ^ 2 + (S j i - M j i) ^ 2
            = (M i j - M j i) ^ 2 / 2 + 2 * (S i j - (M i j + M j i) / 2) ^ 2 ∧
          (M i j - M j i) ^ 2 / 2 ≤ (S i j - M i j) ^ 2 + (S j i - M j i) ^ 2 ∧
          (M i j ≠ M j i → 0 < (S i j - M i j) ^ 2 + (S j i - M j i) ^ 2)) ∧
        frobSq (S - M) = frobSq (S - (1 / 2 : ℝ) • (M + Mᵀ)) + (1 / 4 : ℝ) * frobSq (M - Mᵀ) ∧
        (1 / 4 : ℝ) * frobSq (M - Mᵀ) ≤ frobSq (S - M) ∧
        (M ≠ Mᵀ → 0 < frobSq (S - M)) ∧
        (∀ v : Fin V → ℝ, dotProduct v v = 1 → dotProduct v (M *ᵥ v) < 0 →
          0 < (dotProduct v (M *ᵥ v)) ^ 2 ∧ (dotProduct v (M *ᵥ v)) ^ 2 ≤ frobSq (S - M) ∧ S ≠ M)) ∧
     (∀ {V d' : ℕ} (M : Matrix (Fin V) (Fin V) ℝ) (W' : (Fin V ⊕ Fin V) → ListeningFiber d')
        (i₀ j₀ : Fin V), M i₀ j₀ ≠ 0 →
        let H := jordanWielandt M
        let S_jw : Matrix (Fin V ⊕ Fin V) (Fin V ⊕ Fin V) ℝ :=
          fun p q => sameListeningScore (W' p) (W' q)
        Hᵀ = H ∧
        0 < (M i₀ j₀) ^ 2 ∧
        (M i₀ j₀) ^ 2 ≤ ∑ p : Fin V ⊕ Fin V, ∑ q : Fin V ⊕ Fin V, ((S_jw - H) p q) ^ 2 ∧
        S_jw ≠ H) ∧
     (∀ {V : ℕ} (M : Matrix (Fin V) (Fin V) ℝ),
        ∃ (U : Fin V → SpeakingFiber V) (W : Fin V → ListeningFiber V),
          (∀ i j : Fin V, dirScore (U i) (W j) = M i j) ∧
          frobSq ((Matrix.of fun i j => dirScore (U i) (W j)) - M) = 0) ∧
     (∀ {V d : ℕ} (U : Fin V → SpeakingFiber d) (W : Fin V → ListeningFiber d),
        let M : Matrix (Fin V) (Fin V) ℝ := fun i j => dirScore (U i) (W j)
        ∀ i j : Fin V,
          jordanWielandt M (Sum.inl i) (Sum.inr j) = dirScore (U i) (W j) ∧
          jordanWielandt M (Sum.inr j) (Sum.inl i) = dirScore (U i) (W j) ∧
          jordanWielandt M (Sum.inl i) (Sum.inl j) = 0 ∧
          jordanWielandt M (Sum.inr i) (Sum.inr j) = 0 ∧
          dirScore (U i) (W j)
            = -motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin d) (Fin d) ℝ))
                ![embedRectToComplex (colVec (W j).val), embedRectToComplex (colVec (U i).val)])) ∧
    -- (b1) Causal EMA universal cue×order blindness, positive-decay dichotomy, & explicit signed/magnitude crossovers
    ((∀ {d : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d) (clause : List (ℝ × (Fin d → ℝ))),
        emaRec ρ u₀ clause
          = affineRec (fun _ => ρ • (1 : Matrix (Fin d) (Fin d) ℝ))
              (fun p => p.1 • p.2) u₀.val clause ∧
        emaRec ρ u₀ clause
          = salienceBagState ρ u₀
              (fun k : Fin clause.length => ρ ^ (clause.length - 1 - k.val) * (clause[k]).1)
              (fun k : Fin clause.length => (clause[k]).2)) ∧
     (∀ {d : ℕ} (ρ : ℝ) (u₁ u₂ : SpeakingFiber d) (clause₁ clause₂ : List (ℝ × (Fin d → ℝ))),
        clause₁.length = clause₂.length →
        emaRec ρ u₁ clause₁ - emaRec ρ u₁ clause₂ = emaRec ρ u₂ clause₁ - emaRec ρ u₂ clause₂) ∧
     (∀ {d : ℕ} (u₀ : SpeakingFiber d) {clause₁ clause₂ : List (ℝ × (Fin d → ℝ))},
        clause₁.Perm clause₂ → emaRec 1 u₀ clause₁ = emaRec 1 u₀ clause₂) ∧
     (∀ {d : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d),
        0 < ρ → ρ < 1 → euclidNorm u₀.val = 1 →
        (∀ L : ℕ, euclidNorm (ρ ^ L • u₀.val) = ρ ^ L) ∧
        Filter.Tendsto (fun L : ℕ => euclidNorm (ρ ^ L • u₀.val)) Filter.atTop (nhds 0) ∧
        (∀ δ : ℝ, 0 < δ →
          (δ ≤ 1 → ∀ L : ℕ, ρ ^ L < δ ↔ explicitDecayHorizon ρ δ ≤ L) ∧
          (∀ L : ℕ, explicitDecayHorizon ρ δ ≤ L →
            ρ ^ L < δ ∧
            (∀ (w : Fin L → ℝ) (c : Fin L → Fin d → ℝ),
              δ ≤ euclidNorm (∑ k : Fin L, w k • c k) →
              euclidNorm (ρ ^ L • u₀.val) < euclidNorm (∑ k : Fin L, w k • c k)) ∧
            (∀ (w : Fin L → ℝ) (c : Fin L → Fin d → ℝ) (w_t w_d : ListeningFiber d),
              dirScore u₀ w_t = 1 → dirScore u₀ w_d = 0 →
              dotProduct (∑ k : Fin L, w k • c k) w_t.val ≤ 0 →
              δ ≤ dotProduct (∑ k : Fin L, w k • c k) w_d.val →
              dotProduct (salienceBagState ρ u₀ w c) w_t.val
                < dotProduct (salienceBagState ρ u₀ w c) w_d.val)))) ∧
     (∀ {d L : ℕ} (ρ : ℝ) (u₀ : SpeakingFiber d) (w : Fin L → ℝ) (c : Fin L → Fin d → ℝ)
        (σ : Equiv.Perm (Fin L)),
        (∀ k : Fin L, w (σ k) = w k) →
        salienceBagState ρ u₀ w (c ∘ σ) = salienceBagState ρ u₀ w c) ∧
     (∀ {d : ℕ} (ρ α : ℝ) (u₀ : SpeakingFiber d) (c_dist : Fin d → ℝ),
        ρ < 1 → 0 < α →
        dotProduct u₀.val u₀.val = 1 → dotProduct c_dist c_dist = 1 →
        dotProduct u₀.val c_dist = 0 →
        -- Signed closed form & exact threshold for all ρ < 1
        (∀ L : ℕ,
          emaRec ρ u₀ (List.replicate L (α, c_dist))
            = ρ ^ L • u₀.val + (α * (1 - ρ ^ L) / (1 - ρ)) • c_dist ∧
          (dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val
              < dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist
            ↔ ρ ^ L < α / (1 - ρ + α))) ∧
        -- Positive decay (0 < ρ < 1): exact minimum attenuation horizon (↔)
        (0 < ρ → ∀ L : ℕ,
          dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val
              < dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist
            ↔ explicitDecayHorizon ρ (α / (1 - ρ + α)) ≤ L) ∧
        -- Zero decay (ρ = 0): immediate overtaking for all L ≥ 1
        (ρ = 0 → ∀ L : ℕ, 1 ≤ L →
          dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val
            < dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist) ∧
        -- Negative contraction (-1 < ρ < 0): exact signed criterion (Odd L ∨ horizon), exact emaRec-tied magnitude criterion, sufficient horizon, & necessary lower bound
        (-1 < ρ → ρ < 0 →
          (∀ L : ℕ,
            dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val
                < dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist
              ↔ Odd L ∨ explicitDecayHorizon |ρ| (α / (1 - ρ + α)) ≤ L) ∧
          (∀ L : ℕ,
            |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val|
                < |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist|
              ↔ |ρ| ^ L * (1 - ρ) < α * (1 - ρ ^ L)) ∧
          (∀ L : ℕ, explicitDecayHorizon |ρ| (α / (1 - ρ + α)) ≤ L →
            |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val|
              < |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist|) ∧
          (∀ L : ℕ,
            |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val|
                < |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist| →
              explicitDecayHorizon |ρ| (α / (1 - |ρ| + α)) ≤ L)))) ∧
    -- (b2) Typed SpeakingFiber associative R_super folding, d >= 3 trailing & interposed analysis, & SO(2) sharpness
    ((∀ {Tok : Type} {d : ℕ} (R : Tok → Matrix (Fin d) (Fin d) ℝ)
        (l l₁ l₂ : List Tok) (u : SpeakingFiber d) (w : ListeningFiber d),
        foldR R (l₁ ++ l₂) = foldR R l₂ * foldR R l₁ ∧
        transportSpeakingList R l u = transportSpeaking (foldR R l) u ∧
        transportSpeakingList R (l₁ ++ l₂) u
          = transportSpeakingList R l₂ (transportSpeakingList R l₁ u) ∧
        dirScore (transportSpeaking (foldR R l) u) w
          = -motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (foldR R l))
              ![embedRectToComplex (colVec w.val), embedRectToComplex (colVec u.val)] ∧
        ((∀ a ∈ l, IsOrthogonal (R a)) →
          IsOrthogonal (foldR R l) ∧
          euclidNorm (transportSpeaking (foldR R l) u).val = euclidNorm u.val)) ∧
     (∀ {Tok : Type} {d : ℕ} (R : Tok → Matrix (Fin d) (Fin d) ℝ) (a b : Tok)
        (u : SpeakingFiber d),
        IsOrthogonal (R a) → IsOrthogonal (R b) →
        let Q₁ := foldR R [a, b]
        let Q₂ := foldR R [b, a]
        let w_t : ListeningFiber d := ⟨Q₁ *ᵥ u.val⟩
        let H := Q₂ᵀ * Q₁
        Q₁ = R b * R a ∧ Q₂ = R a * R b ∧ IsOrthogonal H ∧
        dirScore (transportSpeaking Q₁ u) w_t - dirScore (transportSpeaking Q₂ u) w_t
          = holonomyCurvatureEnergy H u.val ∧
        holonomyCurvatureEnergy H u.val
          = (1 / 2 : ℝ) * dotProduct ((Q₁ - Q₂) *ᵥ u.val) ((Q₁ - Q₂) *ᵥ u.val) ∧
        0 ≤ holonomyCurvatureEnergy H u.val ∧
        (0 < holonomyCurvatureEnergy H u.val ↔ transportSpeaking Q₁ u ≠ transportSpeaking Q₂ u) ∧
        holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (Q₁ - Q₂) ∧
        (0 < holonomyMatrixEnergy H ↔ Q₁ ≠ Q₂)) ∧
     (∀ {Tok : Type} (d : ℕ) (hd : 3 ≤ d)
        (R_fill : Tok → Matrix (Fin d) (Fin d) ℝ), (∀ a : Tok, IsOrthogonal (R_fill a)) →
        ∀ (l_fill : List Tok) (k j : ℕ) (ρ α : ℝ),
        0 < ρ → ρ < 1 → 0 < α →
        let e₀ : Fin d → ℝ := Pi.single (⟨0, by omega⟩ : Fin d) 1
        let e₁ : Fin d → ℝ := Pi.single (⟨1, by omega⟩ : Fin d) 1
        let e₂ : Fin d → ℝ := Pi.single (⟨2, by omega⟩ : Fin d) 1
        let u₀ : SpeakingFiber d := ⟨e₀⟩
        let R_A := gaugeRot01 d
        let R_B := gaugeRot12 d
        let R_op : Bool → Matrix (Fin d) (Fin d) ℝ := fun b => if b then R_B else R_A
        let Q_fill := foldR R_fill l_fill
        let Q_AB := Q_fill * (R_B * R_A)
        let Q_BA := Q_fill * (R_A * R_B)
        let Q_mid := foldR R_op (interposedClause k)
        let Q_int_AB := foldR R_op ([false] ++ interposedClause k ++ [true])
        let Q_int_BA := foldR R_op ([true] ++ interposedClause k ++ [false])
        let Q_cancel := foldR R_op (cancelInterposedClause j)
        let Q_can_AB := foldR R_op ([false] ++ cancelInterposedClause j ++ [true])
        let Q_can_BA := foldR R_op ([true] ++ cancelInterposedClause j ++ [false])
        IsOrthogonal R_A ∧ R_A.det = 1 ∧
        IsOrthogonal R_B ∧ R_B.det = 1 ∧
        -- Universal trailing orthogonal filler: orthogonal unit outputs, dirScore 1 vs 0, √2 gap, MotherPrimitive gap +1, non-zero cue×order interaction
        IsOrthogonal Q_AB ∧ IsOrthogonal Q_BA ∧
        euclidNorm (transportSpeaking Q_AB u₀).val = 1 ∧
        euclidNorm (transportSpeaking Q_BA u₀).val = 1 ∧
        dirScore (transportSpeaking Q_AB u₀) ⟨(transportSpeaking Q_AB u₀).val⟩ = 1 ∧
        dirScore (transportSpeaking Q_BA u₀) ⟨(transportSpeaking Q_AB u₀).val⟩ = 0 ∧
        dotProduct (transportSpeaking Q_AB u₀).val (transportSpeaking Q_BA u₀).val = 0 ∧
        euclidNorm ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val) = Real.sqrt 2 ∧
        holonomyCurvatureEnergy (Q_BAᵀ * Q_AB) u₀.val = 1 ∧
        ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val)
          - ((transportSpeaking Q_AB ⟨0⟩).val - (transportSpeaking Q_BA ⟨0⟩).val) ≠ 0 ∧
        -- Periodic interposed SO(d) family (length 6*k+2, folding to single rotation Q_mid = R_A * R_B ≠ 1, outputs -e₁ ⊥ -e₀)
        (interposedClause k).length = 6 * k + 2 ∧
        Q_mid = R_A * R_B ∧
        Q_mid ≠ 1 ∧
        IsOrthogonal Q_int_AB ∧ IsOrthogonal Q_int_BA ∧
        (transportSpeaking Q_int_AB u₀).val = -e₁ ∧
        (transportSpeaking Q_int_BA u₀).val = -e₀ ∧
        euclidNorm (transportSpeaking Q_int_AB u₀).val = 1 ∧
        euclidNorm (transportSpeaking Q_int_BA u₀).val = 1 ∧
        dotProduct (transportSpeaking Q_int_AB u₀).val (transportSpeaking Q_int_BA u₀).val = 0 ∧
        euclidNorm ((transportSpeaking Q_int_AB u₀).val - (transportSpeaking Q_int_BA u₀).val) = Real.sqrt 2 ∧
        holonomyCurvatureEnergy (Q_int_BAᵀ * Q_int_AB) u₀.val = 1 ∧
        -- Interposed cancellation falsifier (length 4*j+3, folding to Q_cancel = R_B^3 = R_B⁻¹ ≠ 1, collapsing both to R_A with distance 0 & gap 0)
        (cancelInterposedClause j).length = 4 * j + 3 ∧
        Q_cancel = R_B ^ 3 ∧
        Q_cancel * R_B = 1 ∧
        R_B * Q_cancel = 1 ∧
        Q_cancel ≠ 1 ∧
        Q_can_AB = R_A ∧
        Q_can_BA = R_A ∧
        Q_can_AB = Q_can_BA ∧
        euclidNorm ((transportSpeaking Q_can_AB u₀).val - (transportSpeaking Q_can_BA u₀).val) = 0 ∧
        holonomyCurvatureEnergy (Q_can_BAᵀ * Q_can_AB) u₀.val = 0 ∧
        -- Contrast with positive-decay EMA: ρ = 1 collapses order, 0 < ρ < 1 flips ↔ explicit minimum horizon
        emaRec 1 u₀ [(α, e₁), (α, e₂)] = emaRec 1 u₀ [(α, e₂), (α, e₁)] ∧
        (∀ L : ℕ,
          dotProduct (emaRec ρ u₀ (List.replicate L (α, e₁))) u₀.val
              < dotProduct (emaRec ρ u₀ (List.replicate L (α, e₁))) e₁
            ↔ explicitDecayHorizon ρ (α / (1 - ρ + α)) ≤ L)) ∧
     -- (b2.4) d ≥ 3 sharpness for SO(d): SO(2) is universally abelian
     (∀ θ₁ θ₂ : ℝ,
        IsOrthogonal (rot2D θ₁) ∧ (rot2D θ₁).det = 1 ∧
        rot2D θ₁ * rot2D θ₂ = rot2D θ₂ * rot2D θ₁)) := by
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩⟩
  · -- (a0) Exact GL(d) contravariant dual-bundle covariance
    intro d G G_inv hinv u w
    unfold dirScore transportSpeaking transportListening
    dsimp only
    calc dotProduct (G *ᵥ u.val) (G_invᵀ *ᵥ w.val)
        = (G *ᵥ u.val) ᵥ* G_invᵀ ⬝ᵥ w.val := Matrix.dotProduct_mulVec (G *ᵥ u.val) G_invᵀ w.val
      _ = ((G_invᵀ)ᵀ *ᵥ (G *ᵥ u.val)) ⬝ᵥ w.val := by rw [Matrix.mulVec_transpose]
      _ = ((G_inv * G) *ᵥ u.val) ⬝ᵥ w.val := by rw [Matrix.transpose_transpose, Matrix.mulVec_mulVec]
      _ = dotProduct u.val w.val := by rw [hinv, Matrix.one_mulVec]
  · -- (a1) Same-fiber Gram symmetry, PSD, antisymmetric & PSD indefiniteness lower bounds
    intro V d' M W'
    dsimp only
    set S : Matrix (Fin V) (Fin V) ℝ := fun i j => sameListeningScore (W' i) (W' j)
    have hSsym : ∀ i j : Fin V, S i j = S j i := fun i j => dotProduct_comm (W' i).val (W' j).val
    have hSt : Sᵀ = S := by ext i j; exact hSsym j i
    have hpsd : ∀ v : Fin V → ℝ, 0 ≤ dotProduct v (S *ᵥ v) := fun v => gram_psd W' v
    have hsplit := frobSq_sym_skew_split S M hSt
    refine ⟨hSt, hSsym, hpsd, fun i j => ?_, hsplit, ?_, ?_, fun v hv_u hv_n => ?_⟩
    · have hsij := hSsym i j
      have htri : |M i j - M j i| ≤ |S i j - M i j| + |S j i - M j i| := by
        have hdecomp : M i j - M j i = (S j i - M j i) - (S i j - M i j) := by linarith
        rw [hdecomp]
        calc |(S j i - M j i) - (S i j - M i j)|
            ≤ |S j i - M j i| + |S i j - M i j| := abs_sub _ _
          _ = |S i j - M i j| + |S j i - M j i| := add_comm _ _
      have hmax : |M i j - M j i| / 2 ≤ max |S i j - M i j| |S j i - M j i| := by
        have h1 : |S i j - M i j| ≤ max |S i j - M i j| |S j i - M j i| := le_max_left _ _
        have h2 : |S j i - M j i| ≤ max |S i j - M i j| |S j i - M j i| := le_max_right _ _
        linarith
      have hsq_eq : (S i j - M i j) ^ 2 + (S j i - M j i) ^ 2
          = (M i j - M j i) ^ 2 / 2 + 2 * (S i j - (M i j + M j i) / 2) ^ 2 := by
        rw [← hsij]; ring
      have hsq_le : (M i j - M j i) ^ 2 / 2 ≤ (S i j - M i j) ^ 2 + (S j i - M j i) ^ 2 := by
        linarith [sq_nonneg (S i j - (M i j + M j i) / 2)]
      refine ⟨hmax, fun hne => ?_, hsq_eq, hsq_le, fun hne => ?_⟩
      · have hpos : 0 < |M i j - M j i| := abs_pos.mpr (sub_ne_zero.mpr hne)
        linarith
      · have hpos : 0 < (M i j - M j i) ^ 2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
        linarith
    · linarith [frobSq_nonneg (S - (1 / 2 : ℝ) • (M + Mᵀ))]
    · intro hMne
      have hskew_ne : M - Mᵀ ≠ 0 := sub_ne_zero.mpr hMne
      have hskew_pos : 0 < frobSq (M - Mᵀ) := (frobSq_pos_iff _).mpr hskew_ne
      linarith [frobSq_nonneg (S - (1 / 2 : ℝ) • (M + Mᵀ))]
    · exact gram_indef_frobSq_lower_bound M W' v hv_u hv_n
  · -- (a2) Jordan–Wielandt indefiniteness obstruction against all same-fiber Gram matrices
    intro V d' M W' i₀ j₀ hM
    exact jordanWielandt_gram_obstruction M W' i₀ j₀ hM
  · -- (a3) Unconditional typed SpeakingFiber → ListeningFiber zero-error realizability
    intro V M
    refine ⟨fun i => ⟨M i⟩, fun j => ⟨Pi.single j 1⟩, ?_, ?_⟩
    · intro i j
      simp [dirScore, dotProduct, Pi.single_apply]
    · have hzero : (Matrix.of fun i j => dirScore ⟨M i⟩ ⟨Pi.single j 1⟩) - M = 0 := by
        ext i j; simp [dirScore, dotProduct, Pi.single_apply]
      rw [hzero]; simp [frobSq]
  · -- (a4) Jordan–Wielandt block embedding & MotherPrimitive readout bridge
    intro V d U W
    dsimp only
    intro i j
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · simp [jordanWielandt]
    · simp [jordanWielandt]
    · simp [jordanWielandt]
    · simp [jordanWielandt]
    · rw [motherEnergy_colVec_eq, Matrix.one_mulVec, neg_neg, dotProduct_comm]
      rfl
  · -- (b1.1) Exact emaRec ↔ affineRec & salienceBagState bridges
    intro d ρ u₀ clause
    exact ⟨emaRec_eq_affineRec ρ u₀ clause, emaRec_unroll ρ u₀ clause⟩
  · -- (b1.2) Universal ρ-independent cue × order interaction blindness
    intro d ρ u₁ u₂ clause₁ clause₂ hlen
    have hpow : ρ ^ clause₁.length = ρ ^ clause₂.length := congrArg (ρ ^ ·) hlen
    rw [emaRec_unroll, emaRec_unroll, emaRec_unroll, emaRec_unroll]
    unfold salienceBagState
    rw [hpow]
    abel
  · -- (b1.3) ρ = 1 global permutation blindness for emaRec
    intro d u₀ clause₁ clause₂ hperm
    rw [emaRec_one_eq_add_sum, emaRec_one_eq_add_sum]
    congr 1
    exact (hperm.map _).sum_eq
  · -- (b1.4) Positive-decay 0 < ρ < 1 attenuation & exact-minimum explicit closed-form horizon L₀
    intro d ρ u₀ hρ_pos hρ_lt hu_norm
    have hnormL : ∀ L : ℕ, euclidNorm (ρ ^ L • u₀.val) = ρ ^ L := fun L => by
      rw [euclidNorm_smul, abs_of_pos (pow_pos hρ_pos L), hu_norm, mul_one]
    have htend : Filter.Tendsto (fun L : ℕ => euclidNorm (ρ ^ L • u₀.val)) Filter.atTop (nhds 0) := by
      simp_rw [hnormL]
      exact tendsto_pow_atTop_nhds_zero_of_lt_one (le_of_lt hρ_pos) hρ_lt
    refine ⟨hnormL, htend, fun δ hδ => ⟨fun hδ_le L =>
      pow_lt_iff_ge_explicitDecayHorizon hρ_pos hρ_lt hδ hδ_le L, fun L hL => ?_⟩⟩
    have hpow_lt : ρ ^ L < δ := pow_lt_of_ge_explicitDecayHorizon hρ_pos hρ_lt hδ hL
    refine ⟨hpow_lt, fun w c hdist => ?_, fun w c w_t w_d hut hud hdt hdd => ?_⟩
    · rw [hnormL L]; exact lt_of_lt_of_le hpow_lt hdist
    · unfold salienceBagState
      rw [add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
        smul_eq_mul, smul_eq_mul]
      change ρ ^ L * dirScore u₀ w_t + dotProduct (∑ k : Fin L, w k • c k) w_t.val
        < ρ ^ L * dirScore u₀ w_d + dotProduct (∑ k : Fin L, w k • c k) w_d.val
      rw [hut, hud]
      linarith
  · -- (b1.5) Equal-weight permutation blindness for salienceBagState
    intro d L ρ u₀ w c σ hσ
    unfold salienceBagState
    congr 1
    exact Fintype.sum_equiv σ (fun k => w k • c (σ k)) (fun k => w k • c k)
      (fun k => by rw [hσ k])
  · -- (b1.6) Constant-salience orthogonal distractor explicit signed & magnitude thresholds (zero existentials)
    intro d ρ α u₀ c_dist hρ_lt hα_pos hu hc horth
    have hρ1 : ρ ≠ 1 := ne_of_lt hρ_lt
    have hthresh_pos : 0 < α / (1 - ρ + α) := div_pos hα_pos (by linarith)
    have hthresh_le : α / (1 - ρ + α) ≤ 1 := by
      rw [div_le_one (by linarith)]; linarith
    refine ⟨fun L => ⟨emaRec_replicate_eq hρ1 u₀ α c_dist L,
      emaRec_replicate_flip_iff hρ_lt hα_pos u₀ c_dist hu hc horth L⟩,
      fun hρ_pos L => ?_, fun hρ0 L hL1 => ?_, fun hρ_gt hρ_neg => ?_⟩
    · rw [emaRec_replicate_flip_iff hρ_lt hα_pos u₀ c_dist hu hc horth L,
        pow_lt_iff_ge_explicitDecayHorizon hρ_pos hρ_lt hthresh_pos hthresh_le L]
    · rw [emaRec_replicate_flip_iff hρ_lt hα_pos u₀ c_dist hu hc horth L, hρ0]
      have hpow0 : (0 : ℝ) ^ L = 0 := zero_pow (by omega)
      rw [hpow0]
      exact div_pos hα_pos (by linarith)
    · have habs_eq : |ρ| = -ρ := abs_of_neg hρ_neg
      have habs_pos : 0 < |ρ| := abs_pos.mpr (ne_of_lt hρ_neg)
      have habs_lt : |ρ| < 1 := abs_lt.mpr ⟨hρ_gt, lt_trans hρ_neg zero_lt_one⟩
      have hta_pos : 0 < α / (1 - |ρ| + α) := div_pos hα_pos (by linarith)
      have hta_le : α / (1 - |ρ| + α) ≤ 1 := by
        rw [div_le_one (by linarith)]; linarith
      have hdot_u : ∀ L : ℕ,
          dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val = ρ ^ L := fun L => by
        rw [emaRec_replicate_eq hρ1 u₀ α c_dist L, add_dotProduct, smul_dotProduct, smul_dotProduct,
          smul_eq_mul, smul_eq_mul, hu, dotProduct_comm c_dist u₀.val, horth]
        ring
      have hdot_c : ∀ L : ℕ,
          dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist
            = α * (1 - ρ ^ L) / (1 - ρ) := fun L => by
        rw [emaRec_replicate_eq hρ1 u₀ α c_dist L, add_dotProduct, smul_dotProduct, smul_dotProduct,
          smul_eq_mul, smul_eq_mul, hc, horth]
        ring
      have hdot_c_nonneg : ∀ L : ℕ,
          0 ≤ α * (1 - ρ ^ L) / (1 - ρ) := fun L => by
        have hle1 : ρ ^ L ≤ 1 := by
          have h1 : ρ ^ L ≤ |ρ| ^ L := by rw [← abs_pow]; exact le_abs_self _
          have h2 : |ρ| ^ L ≤ 1 := pow_le_one₀ habs_pos.le habs_lt.le
          linarith
        exact div_nonneg (mul_nonneg hα_pos.le (by linarith)) (by linarith)
      have hmag_iff : ∀ L : ℕ,
          |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) u₀.val|
              < |dotProduct (emaRec ρ u₀ (List.replicate L (α, c_dist))) c_dist|
            ↔ |ρ| ^ L * (1 - ρ) < α * (1 - ρ ^ L) := fun L => by
        rw [hdot_u L, hdot_c L, abs_pow, abs_of_nonneg (hdot_c_nonneg L),
          lt_div_iff₀ (by linarith : (0 : ℝ) < 1 - ρ)]
      refine ⟨fun L => ?_, hmag_iff, fun L hL => ?_, fun L hmag => ?_⟩
      · rw [emaRec_replicate_flip_iff hρ_lt hα_pos u₀ c_dist hu hc horth L]
        rcases Nat.even_or_odd L with hE | hO
        · have hnotO : ¬ Odd L := Nat.not_odd_iff_even.mpr hE
          have hpow_eq : ρ ^ L = |ρ| ^ L := by
            rw [habs_eq, hE.neg_pow]
          rw [hpow_eq, pow_lt_iff_ge_explicitDecayHorizon habs_pos habs_lt hthresh_pos hthresh_le L]
          simp [hnotO]
        · have hpow_neg : ρ ^ L < 0 := by
            rw [show ρ ^ L = -(|ρ| ^ L) from by rw [habs_eq, hO.neg_pow, neg_neg]]
            linarith [pow_pos habs_pos L]
          simp [hO, lt_trans hpow_neg hthresh_pos]
      · rw [hmag_iff L]
        have hlt : |ρ| ^ L < α / (1 - ρ + α) :=
          pow_lt_of_ge_explicitDecayHorizon habs_pos habs_lt hthresh_pos hL
        have hmul : |ρ| ^ L * (1 - ρ + α) < α := (lt_div_iff₀ (by linarith)).mp hlt
        have hle_abs : ρ ^ L ≤ |ρ| ^ L := by rw [← abs_pow]; exact le_abs_self _
        nlinarith
      · have h1 : |ρ| ^ L * (1 - ρ) < α * (1 - ρ ^ L) := (hmag_iff L).mp hmag
        have hL1 : 1 ≤ L := by
          by_contra h0
          have hL0 : L = 0 := by omega
          subst hL0
          simp at h1
          linarith
        have hcmp : (1 - ρ ^ L) * (1 - |ρ|) ≤ (1 - |ρ| ^ L) * (1 + |ρ|) := by
          rcases Nat.even_or_odd L with hE | hO
          · have hpow_eq : ρ ^ L = |ρ| ^ L := by rw [habs_eq, hE.neg_pow]
            have hle1 : |ρ| ^ L ≤ 1 := pow_le_one₀ habs_pos.le habs_lt.le
            rw [hpow_eq]; nlinarith
          · have hpow_eq : ρ ^ L = -(|ρ| ^ L) := by rw [habs_eq, hO.neg_pow, neg_neg]
            have hle_r : |ρ| ^ L ≤ |ρ| := by
              calc |ρ| ^ L ≤ |ρ| ^ 1 := pow_le_pow_of_le_one habs_pos.le habs_lt.le hL1
                _ = |ρ| := pow_one _
            rw [hpow_eq]; nlinarith
        have h1mr_pos : 0 < 1 - |ρ| := by linarith
        have h1pr_pos : 0 < 1 + |ρ| := by linarith
        have hprod : |ρ| ^ L * (1 + |ρ|) * (1 - |ρ|) < α * ((1 - |ρ| ^ L) * (1 + |ρ|)) := by
          have h1' : |ρ| ^ L * (1 + |ρ|) < α * (1 - ρ ^ L) := by
            rwa [show 1 + |ρ| = 1 - ρ by linarith [habs_eq]]
          calc |ρ| ^ L * (1 + |ρ|) * (1 - |ρ|)
              < α * (1 - ρ ^ L) * (1 - |ρ|) := mul_lt_mul_of_pos_right h1' h1mr_pos
            _ = α * ((1 - ρ ^ L) * (1 - |ρ|)) := by ring
            _ ≤ α * ((1 - |ρ| ^ L) * (1 + |ρ|)) := mul_le_mul_of_nonneg_left hcmp hα_pos.le
        have hlt_r : |ρ| ^ L * (1 - |ρ|) < α * (1 - |ρ| ^ L) := by nlinarith
        have hlt_div : |ρ| ^ L < α / (1 - |ρ| + α) := by
          rw [lt_div_iff₀ (by linarith : (0 : ℝ) < 1 - |ρ| + α)]; linarith
        exact (pow_lt_iff_ge_explicitDecayHorizon habs_pos habs_lt hta_pos hta_le L).mp hlt_div
  · -- (b2.1) Typed SpeakingFiber associative foldR, step equivalence, MotherPrimitive readout & isometry
    intro Tok d R l l₁ l₂ u w
    have hcomp : foldR R (l₁ ++ l₂) = foldR R l₂ * foldR R l₁ := relChainL_append_eq R l₁ l₂
    have hstep : transportSpeakingList R l u = transportSpeaking (foldR R l) u :=
      transportSpeakingList_eq_foldR R l u
    have hstep_app : transportSpeakingList R (l₁ ++ l₂) u
        = transportSpeakingList R l₂ (transportSpeakingList R l₁ u) := by
      simp [transportSpeakingList, List.foldl_append]
    have hread : dirScore (transportSpeaking (foldR R l) u) w
        = -motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) (foldR R l))
            ![embedRectToComplex (colVec w.val), embedRectToComplex (colVec u.val)] := by
      rw [motherEnergy_colVec_eq, neg_neg, dotProduct_comm]
      rfl
    refine ⟨hcomp, hstep, hstep_app, hread, fun hR => ?_⟩
    have horth : IsOrthogonal (foldR R l) := relChainL_orth_mem R l hR
    exact ⟨horth, orth_preserves_euclidNorm horth.1 u.val⟩
  · -- (b2.2) Plaquette holonomy gap on SpeakingFiber [a, b] vs [b, a]
    intro Tok d R a b u hRa hRb
    dsimp only
    have hQ1 : foldR R [a, b] = R b * R a := by simp [foldR, relChainL]
    have hQ2 : foldR R [b, a] = R a * R b := by simp [foldR, relChainL]
    have hQ1_orth : IsOrthogonal (foldR R [a, b]) := by rw [hQ1]; exact isOrthogonal_mul hRb hRa
    have hQ2_orth : IsOrthogonal (foldR R [b, a]) := by rw [hQ2]; exact isOrthogonal_mul hRa hRb
    have hid := orth_pair_holonomy_identities hQ1_orth hQ2_orth u.val
    have hscore_diff : dirScore (transportSpeaking (foldR R [a, b]) u) ⟨foldR R [a, b] *ᵥ u.val⟩
          - dirScore (transportSpeaking (foldR R [b, a]) u) ⟨foldR R [a, b] *ᵥ u.val⟩
        = holonomyCurvatureEnergy ((foldR R [b, a])ᵀ * foldR R [a, b]) u.val := by
      rw [← hid.2.2.1, motherEnergy_colVec_eq, motherEnergy_colVec_eq]
      simp only [dirScore, transportSpeaking]
      rw [dotProduct_comm (foldR R [a, b] *ᵥ u.val) (foldR R [b, a] *ᵥ u.val)]
      ring
    refine ⟨hQ1, hQ2, hid.1, hscore_diff, hid.2.1, ?_, ?_, hid.2.2.2, ?_⟩
    · rw [hid.2.1]; exact mul_nonneg (by norm_num) (dotProduct_self_nonneg _)
    · rw [hid.2.1, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2), dotProduct_self_pos_iff,
        Matrix.sub_mulVec, sub_ne_zero]
      constructor
      · intro hne heq; exact hne (congrArg SpeakingFiber.val heq)
      · intro hne heq; exact hne (SpeakingFiber.ext heq)
    · rw [hid.2.2.2, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
        frobSq_pos_iff, sub_ne_zero]
  · -- (b2.3) Constructive d >= 3 universal trailing + clause-dependent interposed SO(d) analysis (positive + cancellation)
    intro Tok d hd R_fill hRf l_fill k j ρ α hρ_pos hρ_lt hα_pos
    dsimp only
    set e₀ : Fin d → ℝ := Pi.single (⟨0, by omega⟩ : Fin d) 1
    set e₁ : Fin d → ℝ := Pi.single (⟨1, by omega⟩ : Fin d) 1
    set e₂ : Fin d → ℝ := Pi.single (⟨2, by omega⟩ : Fin d) 1
    set u₀ : SpeakingFiber d := ⟨e₀⟩
    set R_A := gaugeRot01 d
    set R_B := gaugeRot12 d
    set R_op : Bool → Matrix (Fin d) (Fin d) ℝ := fun b => if b then R_B else R_A
    set Q_fill := foldR R_fill l_fill
    set Q_AB := Q_fill * (R_B * R_A)
    set Q_BA := Q_fill * (R_A * R_B)
    set Q_mid := foldR R_op (interposedClause k)
    set Q_int_AB := foldR R_op ([false] ++ interposedClause k ++ [true])
    set Q_int_BA := foldR R_op ([true] ++ interposedClause k ++ [false])
    set Q_cancel := foldR R_op (cancelInterposedClause j)
    set Q_can_AB := foldR R_op ([false] ++ cancelInterposedClause j ++ [true])
    set Q_can_BA := foldR R_op ([true] ++ cancelInterposedClause j ++ [false])
    have hw := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 d hd
    rcases hw with ⟨hRA_orth, hRA_det, hRB_orth, hRB_det, he0_norm, _hne, hsep_sqrt2, _hsep_pos, _hE_AB, hE_BA⟩
    have hQf_orth : IsOrthogonal Q_fill := relChainL_orth R_fill hRf l_fill
    have hQAB_orth : IsOrthogonal Q_AB := isOrthogonal_mul hQf_orth (isOrthogonal_mul hRB_orth hRA_orth)
    have hQBA_orth : IsOrthogonal Q_BA := isOrthogonal_mul hQf_orth (isOrthogonal_mul hRA_orth hRB_orth)
    have hnorm_AB : euclidNorm (transportSpeaking Q_AB u₀).val = 1 := by
      simpa [transportSpeaking, u₀] using (orth_preserves_euclidNorm hQAB_orth.1 e₀).trans he0_norm
    have hnorm_BA : euclidNorm (transportSpeaking Q_BA u₀).val = 1 := by
      simpa [transportSpeaking, u₀] using (orth_preserves_euclidNorm hQBA_orth.1 e₀).trans he0_norm
    have he0_dot : dotProduct e₀ e₀ = 1 := by
      have hsq := euclidNorm_sq e₀; rw [he0_norm] at hsq; linarith
    have he1_dot : dotProduct e₁ e₁ = 1 := by simp [e₁, dotProduct, Pi.single_apply]
    have he01_dot : dotProduct e₀ e₁ = 0 := by
      simp only [e₀, e₁, dotProduct]
      refine Finset.sum_eq_zero fun i _ => ?_
      by_cases h0 : i = ⟨0, by omega⟩
      · subst h0; simp
      · simp [Pi.single_apply, h0]
    have horth_trail : dotProduct (transportSpeaking Q_AB u₀).val (transportSpeaking Q_BA u₀).val = 0 := by
      simp only [transportSpeaking, u₀, Q_AB, Q_BA]
      rw [← Matrix.mulVec_mulVec e₀ Q_fill (R_B * R_A),
        ← Matrix.mulVec_mulVec e₀ Q_fill (R_A * R_B),
        orth_preserves_dotProduct hQf_orth.1]
      have hmBA : -dotProduct ((R_B * R_A) *ᵥ e₀) ((R_A * R_B) *ᵥ e₀) = 0 := by
        rw [← motherEnergy_colVec_eq]; exact hE_BA
      linarith
    have hsep_fill : euclidNorm ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val)
        = Real.sqrt 2 := by
      simp only [transportSpeaking, u₀, Q_AB, Q_BA]
      rw [← Matrix.mulVec_mulVec e₀ Q_fill (R_B * R_A),
        ← Matrix.mulVec_mulVec e₀ Q_fill (R_A * R_B),
        ← Matrix.mulVec_sub, orth_preserves_euclidNorm hQf_orth.1]
      exact hsep_sqrt2
    have hhol_eq : holonomyCurvatureEnergy (Q_BAᵀ * Q_AB) u₀.val = 1 := by
      have hid := orth_pair_holonomy_identities hQAB_orth hQBA_orth u₀.val
      rw [hid.2.1, Matrix.sub_mulVec, ← euclidNorm_sq]
      change (1 / 2 : ℝ) * euclidNorm ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val) ^ 2 = 1
      rw [hsep_fill, Real.sq_sqrt (by norm_num)]
      norm_num
    have hcue_order_ne : ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val)
        - ((transportSpeaking Q_AB ⟨0⟩).val - (transportSpeaking Q_BA ⟨0⟩).val) ≠ 0 := by
      intro hzero
      have hsub : (transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val = 0 := by
        simpa [transportSpeaking, Matrix.mulVec_zero] using hzero
      have hnorm0 : euclidNorm ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val) = 0 := by
        rw [hsub]; simp [euclidNorm]
      rw [hsep_fill] at hnorm0
      have hpos : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
      linarith
    -- Periodic interposed SO(d) family (length 6*k+2, folding to single rotation Q_mid = R_A * R_B ≠ 1)
    have hlen_int : (interposedClause k).length = 6 * k + 2 := interposedClause_length k
    have hQmid_eq : Q_mid = R_A * R_B := foldR_interposedClause hd k
    have hact := gaugeRot_e0_e1_actions hd
    have hQmid_ne : Q_mid ≠ 1 := by
      intro heq
      have hv : Q_mid *ᵥ e₀ = (1 : Matrix (Fin d) (Fin d) ℝ) *ᵥ e₀ := by rw [heq]
      rw [hQmid_eq, ← Matrix.mulVec_mulVec, hact.2.2.2.1, hact.1, Matrix.one_mulVec] at hv
      have h0 := congrFun hv ⟨0, by omega⟩
      simp [e₀] at h0
    have hRop_orth : ∀ b : Bool, IsOrthogonal (R_op b) := fun b => by
      cases b
      · exact hRA_orth
      · exact hRB_orth
    have hQint_AB_orth : IsOrthogonal Q_int_AB := relChainL_orth R_op hRop_orth _
    have hQint_BA_orth : IsOrthogonal Q_int_BA := relChainL_orth R_op hRop_orth _
    have hQint_AB_eq : Q_int_AB = R_B * (R_A * (R_B * R_A)) := by
      dsimp only [Q_int_AB]
      rw [foldR, relChainL_append_eq, relChainL_append_eq]
      have h1 : relChainL R_op [true] = R_B := by simp [relChainL, R_op]
      have h0 : relChainL R_op [false] = R_A := by simp [relChainL, R_op]
      rw [h1, h0]
      change R_B * (Q_mid * R_A) = _
      rw [hQmid_eq, Matrix.mul_assoc]
    have hQint_BA_eq : Q_int_BA = R_A * (R_A * (R_B * R_B)) := by
      dsimp only [Q_int_BA]
      rw [foldR, relChainL_append_eq, relChainL_append_eq]
      have h1 : relChainL R_op [true] = R_B := by simp [relChainL, R_op]
      have h0 : relChainL R_op [false] = R_A := by simp [relChainL, R_op]
      rw [h1, h0]
      change R_A * (Q_mid * R_B) = _
      rw [hQmid_eq, Matrix.mul_assoc]
    have hint_AB_vec : Q_int_AB *ᵥ e₀ = -e₁ := by
      rw [hQint_AB_eq, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
        hact.1, hact.2.2.2.2.1, hact.2.2.1, hact.2.2.2.2.2]
    have hint_BA_vec : Q_int_BA *ᵥ e₀ = -e₀ := by
      rw [hQint_BA_eq, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
        hact.2.2.2.1, hact.2.2.2.1, hact.1, hact.2.1]
    have hnorm_int_AB : euclidNorm (transportSpeaking Q_int_AB u₀).val = 1 := by
      simpa [transportSpeaking, u₀] using (orth_preserves_euclidNorm hQint_AB_orth.1 e₀).trans he0_norm
    have hnorm_int_BA : euclidNorm (transportSpeaking Q_int_BA u₀).val = 1 := by
      simpa [transportSpeaking, u₀] using (orth_preserves_euclidNorm hQint_BA_orth.1 e₀).trans he0_norm
    have horth_int : dotProduct (transportSpeaking Q_int_AB u₀).val (transportSpeaking Q_int_BA u₀).val = 0 := by
      simp only [transportSpeaking, u₀, hint_AB_vec, hint_BA_vec, neg_dotProduct, dotProduct_neg,
        neg_neg, dotProduct_comm e₁ e₀, he01_dot]
    have hsep_int : euclidNorm ((transportSpeaking Q_int_AB u₀).val - (transportSpeaking Q_int_BA u₀).val)
        = Real.sqrt 2 := by
      unfold euclidNorm
      simp only [transportSpeaking, u₀, hint_AB_vec, hint_BA_vec]
      have hsq : dotProduct (-e₁ - -e₀) (-e₁ - -e₀) = 2 := by
        have heq : -e₁ - -e₀ = e₀ - e₁ := by abel
        rw [heq, dotProduct_sub, sub_dotProduct, sub_dotProduct, dotProduct_comm e₁ e₀,
          he0_dot, he1_dot, he01_dot]
        norm_num
      rw [hsq]
    have hhol_int : holonomyCurvatureEnergy (Q_int_BAᵀ * Q_int_AB) u₀.val = 1 := by
      have hid := orth_pair_holonomy_identities hQint_AB_orth hQint_BA_orth u₀.val
      rw [hid.2.1, Matrix.sub_mulVec, ← euclidNorm_sq]
      change (1 / 2 : ℝ) * euclidNorm ((transportSpeaking Q_int_AB u₀).val - (transportSpeaking Q_int_BA u₀).val) ^ 2 = 1
      rw [hsep_int, Real.sq_sqrt (by norm_num)]
      norm_num
    -- Interposed cancellation falsifier (length 4*j+3, folding to Q_cancel = R_B^3 ≠ 1, erasing order)
    have hlen_can : (cancelInterposedClause j).length = 4 * j + 3 := cancelInterposedClause_length j
    have hQcan_eq : Q_cancel = R_B ^ 3 := foldR_cancelInterposedClause hd j
    have hQcan_ne : Q_cancel ≠ 1 := by
      intro heq
      have hv : Q_cancel *ᵥ e₁ = (1 : Matrix (Fin d) (Fin d) ℝ) *ᵥ e₁ := by rw [heq]
      rw [hQcan_eq, show (3 : ℕ) = 1 + 1 + 1 from rfl, pow_add, pow_add, pow_one,
        ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
        hact.2.2.2.2.1, hact.2.2.2.2.2, Matrix.mulVec_neg, hact.2.2.2.2.1, Matrix.one_mulVec] at hv
      have h1 := congrFun hv ⟨1, by omega⟩
      simp [e₁] at h1
    have hRB4 : R_B ^ 4 = 1 := gaugeRot12_pow_four hd
    have hQcan_AB_eq : Q_can_AB = R_A := by
      dsimp only [Q_can_AB]
      rw [foldR, relChainL_append_eq, relChainL_append_eq]
      have h1 : relChainL R_op [true] = R_B := by simp [relChainL, R_op]
      have h0 : relChainL R_op [false] = R_A := by simp [relChainL, R_op]
      rw [h1, h0]
      change R_B * (Q_cancel * R_A) = R_A
      rw [hQcan_eq, ← Matrix.mul_assoc, ← pow_succ' R_B 3, hRB4, Matrix.one_mul]
    have hQcan_BA_eq : Q_can_BA = R_A := by
      dsimp only [Q_can_BA]
      rw [foldR, relChainL_append_eq, relChainL_append_eq]
      have h1 : relChainL R_op [true] = R_B := by simp [relChainL, R_op]
      have h0 : relChainL R_op [false] = R_A := by simp [relChainL, R_op]
      rw [h1, h0]
      change R_A * (Q_cancel * R_B) = R_A
      rw [hQcan_eq, ← pow_succ R_B 3, hRB4, Matrix.mul_one]
    have hQcan_collapse : Q_can_AB = Q_can_BA := hQcan_AB_eq.trans hQcan_BA_eq.symm
    have hQcan_inv_r : Q_cancel * R_B = 1 := by rw [hQcan_eq, ← pow_succ R_B 3, hRB4]
    have hQcan_inv_l : R_B * Q_cancel = 1 := by rw [hQcan_eq, ← pow_succ' R_B 3, hRB4]
    have hQcan_dist0 : euclidNorm ((transportSpeaking Q_can_AB u₀).val - (transportSpeaking Q_can_BA u₀).val) = 0 := by
      rw [hQcan_collapse, sub_self]; simp [euclidNorm]
    have hdir_AB : dirScore (transportSpeaking Q_AB u₀) ⟨(transportSpeaking Q_AB u₀).val⟩ = 1 := by
      have hsq := euclidNorm_sq (transportSpeaking Q_AB u₀).val
      rw [hnorm_AB] at hsq
      unfold dirScore; dsimp only; linarith
    have hdir_BA : dirScore (transportSpeaking Q_BA u₀) ⟨(transportSpeaking Q_AB u₀).val⟩ = 0 := by
      unfold dirScore; dsimp only; rw [dotProduct_comm]; exact horth_trail
    have hQcan_AB_orth : IsOrthogonal Q_can_AB := by rw [hQcan_AB_eq]; exact hRA_orth
    have hQcan_BA_orth : IsOrthogonal Q_can_BA := by rw [hQcan_BA_eq]; exact hRA_orth
    have hhol_can : holonomyCurvatureEnergy (Q_can_BAᵀ * Q_can_AB) u₀.val = 0 := by
      have hid := orth_pair_holonomy_identities hQcan_AB_orth hQcan_BA_orth u₀.val
      rw [hid.2.1, hQcan_collapse, sub_self, Matrix.zero_mulVec]
      simp
    have hema1 : emaRec 1 u₀ [(α, e₁), (α, e₂)] = emaRec 1 u₀ [(α, e₂), (α, e₁)] := by
      rw [emaRec_one_eq_add_sum, emaRec_one_eq_add_sum]
      congr 1
      exact (List.Perm.swap (α, e₂) (α, e₁) [] |>.map _).sum_eq
    have hthresh_pos : 0 < α / (1 - ρ + α) := div_pos hα_pos (by linarith)
    have hthresh_le : α / (1 - ρ + α) ≤ 1 := by
      rw [div_le_one (by linarith)]; linarith
    have hema_flip : ∀ L : ℕ,
        dotProduct (emaRec ρ u₀ (List.replicate L (α, e₁))) u₀.val
            < dotProduct (emaRec ρ u₀ (List.replicate L (α, e₁))) e₁
          ↔ explicitDecayHorizon ρ (α / (1 - ρ + α)) ≤ L := fun L => by
      rw [emaRec_replicate_flip_iff hρ_lt hα_pos u₀ e₁ he0_dot he1_dot he01_dot L,
        pow_lt_iff_ge_explicitDecayHorizon hρ_pos hρ_lt hthresh_pos hthresh_le L]
    exact ⟨hRA_orth, hRA_det, hRB_orth, hRB_det, hQAB_orth, hQBA_orth,
      hnorm_AB, hnorm_BA, hdir_AB, hdir_BA, horth_trail, hsep_fill, hhol_eq, hcue_order_ne,
      hlen_int, hQmid_eq, hQmid_ne, hQint_AB_orth, hQint_BA_orth,
      hint_AB_vec, hint_BA_vec, hnorm_int_AB, hnorm_int_BA, horth_int, hsep_int, hhol_int,
      hlen_can, hQcan_eq, hQcan_inv_r, hQcan_inv_l, hQcan_ne,
      hQcan_AB_eq, hQcan_BA_eq, hQcan_collapse, hQcan_dist0, hhol_can,
      hema1, hema_flip⟩
  · -- (b2.4) d >= 3 sharpness for SO(d): SO(2) is universally abelian
    intro θ₁ θ₂
    have h1 := rot2D_isOrthogonal_and_det θ₁
    exact ⟨h1.1, h1.2, rot2D_comm_eq θ₁ θ₂⟩

end BipartiteFiberAndEMA

/-! ============================================================================
    SECTION 3 — THEOREM 2: NON-ZERO-TOKEN `Base × Fiber` SEPARATION
    ============================================================================ -/

section NonDegenerateFiberBundleSeparation

/-- Chronological product `Base × Fiber` affine recurrence
`(b_{t+1}, f_{t+1}) = (P tok *ᵥ b_t + z_b tok, R tok *ᵥ f_t + z_f tok)`. -/
def bundleAffineRec {Tok : Type*} {D_b D_f : ℕ}
    (P : Tok → Matrix (Fin D_b) (Fin D_b) ℝ) (z_b : Tok → Fin D_b → ℝ)
    (R : Tok → Matrix (Fin D_f) (Fin D_f) ℝ) (z_f : Tok → Fin D_f → ℝ)
    (h₀ : BundleState D_b D_f) (w : List Tok) : BundleState D_b D_f :=
  (affineRec P z_b h₀.1 w, affineRec R z_f h₀.2 w)

/-- Affine linear readout `h ↦ dotProduct w h + bias` on `Fin D → ℝ`. -/
def affineReadout {D : ℕ} (w : Fin D → ℝ) (bias : ℝ) (h : Fin D → ℝ) : ℝ :=
  dotProduct w h + bias

/-- Block-diagonal `SO(2)^m` rotation matrix on `Fin (2 * m)` rotating each 2D plane `k : Fin m`
independently by angle `θ k`. Under `finProdFinEquiv : Fin 2 × Fin m ≃ Fin (2 * m)`, plane `k`
acts on coordinate pair `{k, m + k}` (stride `m`, permutation-conjugate to `{2k, 2k+1}`). -/
noncomputable def blockSO2 (m : ℕ) (θ : Fin m → ℝ) :
    Matrix (Fin (2 * m)) (Fin (2 * m)) ℝ :=
  Matrix.reindexAlgEquiv ℝ ℝ finProdFinEquiv
    (Matrix.blockDiagonal fun k : Fin m => rot2D (θ k))

/-- 5-token alphabet for the strictly non-zero unit-norm `Fin 2 × Fin 3` witness:
`syn₁, syn₂` are distinct surface synonyms of Subject A, `subjB` is Subject B, and
`opA, opB` are non-commuting `SO(3)` role operators. -/
inductive BundleRoleTok
  | syn₁
  | syn₂
  | subjB
  | opA
  | opB
  deriving DecidableEq

/-- Distinct singular rank-1 diagonal base contractions (`diag(1/2, 0)` and `diag(1/3, 0)`, scaled
projections onto `e₀`, both globally `(1 / 2)`-contractive) collapsing the synonym axis `e₁` into
the kernel while keeping `e₀` nonzero at finite depth. -/
noncomputable def roleBaseOp : BundleRoleTok → Matrix (Fin 2) (Fin 2) ℝ
  | .opA => baseDiagPair 2 (1 / 2) 0
  | .opB => baseDiagPair 2 (1 / 3) 0
  | _ => 1

/-- Strictly non-zero base embeddings (`euclidNorm = 3 / 5` for every token). -/
noncomputable def roleBaseEmb : BundleRoleTok → Fin 2 → ℝ
  | .syn₁ => ![9 / 25, 12 / 25]
  | .syn₂ => ![9 / 25, -12 / 25]
  | .subjB => ![-9 / 25, 12 / 25]
  | .opA => ![3 / 5, 0]
  | .opB => ![0, 3 / 5]

/-- Proper `SO(3)` fiber operators (`gaugeRot01 3`, `gaugeRot12 3` on `opA, opB`; identity on subjects). -/
def roleFiberOp : BundleRoleTok → Matrix (Fin 3) (Fin 3) ℝ
  | .opA => gaugeRot01 3
  | .opB => gaugeRot12 3
  | _ => 1

/-- Strictly non-zero fiber embeddings (`euclidNorm = 4 / 5` for every token; `syn₁, syn₂` share
the Subject A fiber state while `subjB` is orthogonal; `opA, opB` carry non-zero vectors). -/
noncomputable def roleFiberEmb : BundleRoleTok → Fin 3 → ℝ
  | .syn₁ => ![4 / 5, 0, 0]
  | .syn₂ => ![4 / 5, 0, 0]
  | .subjB => ![0, 4 / 5, 0]
  | .opA => ![0, 0, 4 / 5]
  | .opB => ![4 / 5, 0, 0]

/-- Linear fiber readout weight vector solving the 4-state `{0, 1}` XOR role-binding task with
exact `0` error at `roleXorBias = -1 / 4` (unnormalized `dotProduct` outputs `5 / 4` vs `1 / 4`). -/
noncomputable def roleXorWeight : Fin 3 → ℝ := ![5 / 16, -5 / 16, 15 / 16]

/-- Affine fiber readout bias for exact `{0, 1}` XOR targets `(1, 0, 0, 1)`. -/
noncomputable def roleXorBias : ℝ := -1 / 4

private lemma affineRec_sub_eq_foldR {Tok : Type*} {D : ℕ}
    (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
    (h₁ h₂ : Fin D → ℝ) (w : List Tok) :
    affineRec A z h₁ w - affineRec A z h₂ w = foldR A w *ᵥ (h₁ - h₂) := by
  have haux : ∀ (l : List Tok) (u v : Fin D → ℝ),
      l.foldl (fun h tok => A tok *ᵥ h + z tok) u
        - l.foldl (fun h tok => A tok *ᵥ h + z tok) v
      = foldR A l *ᵥ (u - v) := by
    intro l
    induction l with
    | nil =>
      intro u v; simp [foldR, relChainL]
    | cons tok rest ih =>
      intro u v
      simp only [List.foldl_cons]
      rw [ih]
      have hfold : foldR A (tok :: rest) = foldR A rest * A tok := by
        have h := relChainL_append_eq A [tok] rest
        simpa [foldR, relChainL] using h
      have hsub : (A tok *ᵥ u + z tok) - (A tok *ᵥ v + z tok) = A tok *ᵥ (u - v) := by
        rw [add_sub_add_right_eq_sub, Matrix.mulVec_sub]
      rw [hsub, hfold, Matrix.mulVec_mulVec]
  exact haux w h₁ h₂

private lemma affineRec_swap_diff {Tok : Type*} {D : ℕ}
    (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
    (h₀ : Fin D → ℝ) (a b : Tok) :
    affineRec A z h₀ [a, b] - affineRec A z h₀ [b, a] =
      (A b * A a - A a * A b) *ᵥ h₀ + ((A b - 1) *ᵥ z a - (A a - 1) *ᵥ z b) := by
  simp only [affineRec, List.foldl_cons, List.foldl_nil, Matrix.mulVec_add,
    Matrix.mulVec_mulVec, Matrix.sub_mulVec, Matrix.one_mulVec]
  abel

private lemma blockSO2_properties (m : ℕ) (θ₁ θ₂ : Fin m → ℝ) :
    IsOrthogonal (blockSO2 m θ₁) ∧
    (blockSO2 m θ₁).det = 1 ∧
    blockSO2 m θ₁ * blockSO2 m θ₂ = blockSO2 m θ₂ * blockSO2 m θ₁ := by
  let e := Matrix.reindexAlgEquiv ℝ ℝ (finProdFinEquiv : Fin 2 × Fin m ≃ Fin (2 * m))
  have ht : ∀ A : Matrix (Fin 2 × Fin m) (Fin 2 × Fin m) ℝ, (e A)ᵀ = e Aᵀ := fun A => by
    ext i j
    simp [e, Matrix.reindexAlgEquiv_apply, Matrix.reindex_apply, Matrix.submatrix_apply]
  have h1 : IsOrthogonal (blockSO2 m θ₁) := by
    rw [isOrthogonal_iff_transpose_mul_self]
    change (e (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₁ k)))ᵀ
      * e (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₁ k)) = 1
    rw [ht, ← map_mul]
    have hdiag : (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₁ k))ᵀ
        * (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₁ k)) = 1 := by
      rw [Matrix.blockDiagonal_transpose, ← Matrix.blockDiagonal_mul]
      have hfun : (fun k : Fin m => (rot2D (θ₁ k))ᵀ * rot2D (θ₁ k)) = 1 := by
        funext k; exact (rot2D_isOrthogonal_and_det (θ₁ k)).1.1
      rw [hfun, Matrix.blockDiagonal_one]
    rw [hdiag, map_one]
  have hdet : (blockSO2 m θ₁).det = 1 := by
    unfold blockSO2
    rw [Matrix.reindexAlgEquiv_apply, Matrix.det_reindex_self, Matrix.det_blockDiagonal]
    exact Finset.prod_eq_one fun k _ => (rot2D_isOrthogonal_and_det (θ₁ k)).2
  have hcomm : blockSO2 m θ₁ * blockSO2 m θ₂ = blockSO2 m θ₂ * blockSO2 m θ₁ := by
    change e (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₁ k))
        * e (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₂ k))
      = e (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₂ k))
        * e (Matrix.blockDiagonal fun k : Fin m => rot2D (θ₁ k))
    rw [← map_mul, ← map_mul]
    congr 1
    rw [← Matrix.blockDiagonal_mul, ← Matrix.blockDiagonal_mul]
    congr 1
    funext k
    exact rot2D_comm_eq (θ₁ k) (θ₂ k)
  exact ⟨h1, hdet, hcomm⟩

private lemma blockSO2_one_eq (θ : Fin 1 → ℝ) :
    blockSO2 1 θ = rot2D (θ 0) := by
  ext i j
  simp only [blockSO2, Matrix.reindexAlgEquiv_apply, Matrix.reindex_apply, Matrix.submatrix_apply,
    Matrix.blockDiagonal_apply]
  have hm0 : Fin.modNat (0 : Fin (2 * 1)) = 0 := rfl
  have hm1 : Fin.modNat (1 : Fin (2 * 1)) = 0 := rfl
  have hd0 : Fin.divNat (0 : Fin (2 * 1)) = 0 := rfl
  have hd1 : Fin.divNat (1 : Fin (2 * 1)) = 1 := rfl
  fin_cases i <;> fin_cases j <;> simp [finProdFinEquiv, hm0, hm1, hd0, hd1]

private lemma rot2D_mulVec (θ : ℝ) (v : Fin 2 → ℝ) :
    rot2D θ *ᵥ v = ![Real.cos θ * v 0 - Real.sin θ * v 1, Real.sin θ * v 0 + Real.cos θ * v 1] := by
  ext i
  fin_cases i
  · simp [rot2D, Matrix.mulVec, dotProduct, Fin.sum_univ_two]; ring
  · simp [rot2D, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

private lemma gaugeRot01_three_mulVec (v : Fin 3 → ℝ) :
    gaugeRot01 3 *ᵥ v = ![-v 1, v 0, v 2] := by
  ext i; fin_cases i <;>
    simp [gaugeRot01, Matrix.mulVec, dotProduct, Fin.sum_univ_three]

private lemma gaugeRot12_three_mulVec (v : Fin 3 → ℝ) :
    gaugeRot12 3 *ᵥ v = ![v 0, -v 2, v 1] := by
  ext i; fin_cases i <;>
    simp [gaugeRot12, Matrix.mulVec, dotProduct, Fin.sum_univ_three]

private lemma baseDiagPair_two_contractive {c₀ c₁ κ : ℝ}
    (hc₀ : |c₀| ≤ κ) (hc₁ : |c₁| ≤ κ) (hκ : 0 ≤ κ) (v : Fin 2 → ℝ) :
    euclidNorm (baseDiagPair 2 c₀ c₁ *ᵥ v) ≤ κ * euclidNorm v := by
  have hsq : dotProduct (baseDiagPair 2 c₀ c₁ *ᵥ v) (baseDiagPair 2 c₀ c₁ *ᵥ v)
      ≤ κ ^ 2 * dotProduct v v := by
    simp only [baseDiagPair, Matrix.mulVec_diagonal, dotProduct, Fin.sum_univ_two,
      Fin.val_zero, Fin.val_one, ↓reduceIte, one_ne_zero]
    have h0 : c₀ ^ 2 ≤ κ ^ 2 := by nlinarith [sq_abs c₀, abs_nonneg c₀]
    have h1 : c₁ ^ 2 ≤ κ ^ 2 := by nlinarith [sq_abs c₁, abs_nonneg c₁]
    nlinarith [mul_self_nonneg (v 0), mul_self_nonneg (v 1)]
  calc euclidNorm (baseDiagPair 2 c₀ c₁ *ᵥ v)
      = Real.sqrt (dotProduct (baseDiagPair 2 c₀ c₁ *ᵥ v) (baseDiagPair 2 c₀ c₁ *ᵥ v)) := rfl
    _ ≤ Real.sqrt (κ ^ 2 * dotProduct v v) := Real.sqrt_le_sqrt hsq
    _ = Real.sqrt (κ ^ 2) * Real.sqrt (dotProduct v v) := Real.sqrt_mul (sq_nonneg κ) _
    _ = κ * euclidNorm v := by rw [Real.sqrt_sq hκ]; rfl

/-- **THEOREM 2 (NON-DEGENERATE NON-ZERO-TOKEN `Base × Fiber` SEPARATION VS. COMMUTING RECURRENCES & STATE-LEVEL RIGID `O(D)` CONTRACTION).**
Establishes an exact algebraic separation holding for ALL token embeddings `z` (including strictly
non-zero unit-norm embeddings, remedying zero-embedding degeneracy `d429 FV4 B2`):
- **(a) Commuting affine-recurrence XOR impossibility & sharp chance attainment:**
  - **(a1)** for ANY `A, z, h₀, a, b`, `affineRec A z h₀ [a, b] - affineRec A z h₀ [b, a] = (A b * A a - A a * A b) *ᵥ h₀ + ((A b - 1) *ᵥ z a - (A a - 1) *ᵥ z b)`;
  - **(a2)** whenever `A a * A b = A b * A a`, the swap difference is `h₀`-independent, forcing
    `h([x₁, a, b]) + h([x₂, b, a]) = h([x₁, b, a]) + h([x₂, a, b])` for EVERY `x₁, x₂, h_init` and EVERY `z`;
    consequently EVERY affine readout obeys the universal lower bounds `Δ_int / 4` (`ℓ∞`) and `Δ_int² / 4` (`ℓ²`),
    which on `{0, 1}` XOR yield the SHARP minimax floors `1 / 2` (`ℓ∞`) and `1` (`ℓ²`) **attained with exact
    equality by constant chance `w = 0, bias = 1 / 2`**, plus exact hyperplane inseparability;
  - **(a3)–(a4)** pairwise commutativity (plus `SO(2)^m` orthogonality and unit determinant) for ALL
    `blockSO2 m θ` matrices `(a3)` and ALL diagonal families `(a4)`, so `(a2)` applies directly to every
    such family (instantiated for `blockSO2 1` in `NonVacuityExamples`);
- **(b) State-level rigid orthogonal `O(D)` synonym-contraction obstruction (arbitrary `h₀` under `Q x₁ = Q x₂`, suffix-only orthogonality):**
  whenever `∀ t ∈ w, IsOrthogonal (Q t)` and `h₀ = 0 ∨ Q x₁ = Q x₂`,
  `euclidNorm (affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w)) = euclidNorm (z x₁ - z x₂)`,
  ruling out any state-level contraction `κ < 1` whenever `z x₁ ≠ z x₂`;
- **(c) Exact bilinear commutator decomposition, zero-init universality, product `bundleAffineRec` `MotherPrimitive` rooting, & 5-token `Fin 2 × Fin 3` unit-norm realization:**
  **(c1)** for ANY `A, z, a, b`, pointwise `Δ = (A b * A a - A a * A b) *ᵥ (h₁ - h₂)` for all `h_init, x₁, x₂`
  AND the universally quantified zero-init equivalence
  `(∀ x₁ x₂, Δ(x₁, x₂) = 0) ↔ (∀ x₁ x₂, (A b * A a - A a * A b) *ᵥ (z x₁ - z x₂) = 0)`;
  **(c2)** applied explicitly to `bundleAffineRec P z_b R z_f (0, 0)` with orthogonal `R a, R b ∈ O(D_f)` and
  `MotherPrimitive` plaquette curvature `holonomyCurvatureEnergy H (z_f x₁ - z_f x₂) = (1 / 2) * dotProduct Δ_f Δ_f`;
  **(c3)** constructively realized on `BundleRoleTok` in `Fin 2 × Fin 3` with exact unit norm `prodNorm = 1` for
  all 5 tokens, rank-1 diagonal base contractions collapsing `syn₁, syn₂` while keeping `subjB` base-separated
  on BOTH `[opA, opB]` and `[opB, opA]`, `MotherPrimitive` gap `48 / 25` derived directly via (c2) from `Δ_f`,
  and exact `0`-error `{0, 1}` XOR readout across all six trajectories. -/
theorem nondegenerate_nonzero_token_fiber_bundle_separation :
    -- (a) Exact swap decomposition, commuting XOR impossibility, & chance attainment (all z)
    ((∀ {Tok : Type} {D : ℕ} (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
        (h₀ : Fin D → ℝ) (a b : Tok),
        affineRec A z h₀ [a, b] - affineRec A z h₀ [b, a]
          = (A b * A a - A a * A b) *ᵥ h₀ + ((A b - 1) *ᵥ z a - (A a - 1) *ᵥ z b)) ∧
     (∀ {Tok : Type} {D : ℕ} (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
        (a b : Tok), A a * A b = A b * A a →
        (∀ h₁ h₂ : Fin D → ℝ,
          affineRec A z h₁ [a, b] - affineRec A z h₁ [b, a]
            = affineRec A z h₂ [a, b] - affineRec A z h₂ [b, a]) ∧
        (∀ (x₁ x₂ : Tok) (h_init : Fin D → ℝ),
          let h₀₀ := affineRec A z h_init [x₁, a, b]
          let h₀₁ := affineRec A z h_init [x₁, b, a]
          let h₁₀ := affineRec A z h_init [x₂, a, b]
          let h₁₁ := affineRec A z h_init [x₂, b, a]
          let L_chance := affineReadout (0 : Fin D → ℝ) (1 / 2)
          (h₀₀ - h₀₁) - (h₁₀ - h₁₁) = 0 ∧
          h₀₀ + h₁₁ = h₀₁ + h₁₀ ∧
          -- Exact attainment of the {0,1} XOR floors (1/2 and 1) by constant chance w = 0, bias = 1/2
          max (max |L_chance h₀₀ - 1| |L_chance h₀₁ - 0|) (max |L_chance h₁₀ - 0| |L_chance h₁₁ - 1|) = 1 / 2 ∧
          (L_chance h₀₀ - 1) ^ 2 + (L_chance h₀₁ - 0) ^ 2 + (L_chance h₁₀ - 0) ^ 2 + (L_chance h₁₁ - 1) ^ 2 = 1 ∧
          (∀ (w : Fin D → ℝ) (bias : ℝ),
            let L := affineReadout w bias
            L h₀₀ + L h₁₁ = L h₀₁ + L h₁₀ ∧
            (∀ y₀₀ y₀₁ y₁₀ y₁₁ : ℝ,
              let Δ_int := |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)|
              Δ_int / 4 ≤ max (max |L h₀₀ - y₀₀| |L h₀₁ - y₀₁|) (max |L h₁₀ - y₁₀| |L h₁₁ - y₁₁|) ∧
              Δ_int ^ 2 / 4 ≤ (L h₀₀ - y₀₀) ^ 2 + (L h₀₁ - y₀₁) ^ 2 + (L h₁₀ - y₁₀) ^ 2 + (L h₁₁ - y₁₁) ^ 2) ∧
            (1 / 2 : ℝ) ≤ max (max |L h₀₀ - 1| |L h₀₁ - 0|) (max |L h₁₀ - 0| |L h₁₁ - 1|) ∧
            (1 : ℝ) ≤ (L h₀₀ - 1) ^ 2 + (L h₀₁ - 0) ^ 2 + (L h₁₀ - 0) ^ 2 + (L h₁₁ - 1) ^ 2 ∧
            ¬ (max (L h₀₁) (L h₁₀) < min (L h₀₀) (L h₁₁)) ∧
            ¬ (max (L h₀₀) (L h₁₁) < min (L h₀₁) (L h₁₀))))) ∧
     (∀ (m : ℕ) (θ₁ θ₂ : Fin m → ℝ),
        IsOrthogonal (blockSO2 m θ₁) ∧ (blockSO2 m θ₁).det = 1 ∧
        blockSO2 m θ₁ * blockSO2 m θ₂ = blockSO2 m θ₂ * blockSO2 m θ₁) ∧
     (∀ {D : ℕ} (d₁ d₂ : Fin D → ℝ),
        Matrix.diagonal d₁ * Matrix.diagonal d₂ = Matrix.diagonal d₂ * Matrix.diagonal d₁)) ∧
    -- (b) State-level rigid O(D) affine-recurrence synonym-contraction obstruction (arbitrary h₀ under Q x₁ = Q x₂)
    (∀ {Tok : Type} {D : ℕ} (Q : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
      (h₀ : Fin D → ℝ) (x₁ x₂ : Tok) (w : List Tok),
      (∀ t ∈ w, IsOrthogonal (Q t)) → (h₀ = 0 ∨ Q x₁ = Q x₂) →
        affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w) = foldR Q w *ᵥ (z x₁ - z x₂) ∧
        euclidNorm (affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w)) = euclidNorm (z x₁ - z x₂) ∧
        (z x₁ ≠ z x₂ → ∀ κ : ℝ, κ < 1 →
          ¬ (euclidNorm (affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w))
              ≤ κ * euclidNorm (z x₁ - z x₂)))) ∧
    -- (c) Exact bilinear commutator identity, zero-init universality, product bundleAffineRec MotherPrimitive rooting, & 5-token witness
    ((∀ {Tok : Type} {D : ℕ} (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ) (a b : Tok),
        (∀ (h_init : Fin D → ℝ) (x₁ x₂ : Tok),
          let h₁ := A x₁ *ᵥ h_init + z x₁
          let h₂ := A x₂ *ᵥ h_init + z x₂
          let Δ := (affineRec A z h_init [x₁, a, b] - affineRec A z h_init [x₁, b, a])
            - (affineRec A z h_init [x₂, a, b] - affineRec A z h_init [x₂, b, a])
          Δ = (A b * A a - A a * A b) *ᵥ (h₁ - h₂) ∧
          (Δ = 0 ↔ (A b * A a - A a * A b) *ᵥ (h₁ - h₂) = 0)) ∧
        ((∀ x₁ x₂ : Tok,
            (affineRec A z 0 [x₁, a, b] - affineRec A z 0 [x₁, b, a])
              - (affineRec A z 0 [x₂, a, b] - affineRec A z 0 [x₂, b, a]) = 0) ↔
          (∀ x₁ x₂ : Tok, (A b * A a - A a * A b) *ᵥ (z x₁ - z x₂) = 0))) ∧
     (∀ {Tok : Type} {D_b D_f : ℕ}
        (P : Tok → Matrix (Fin D_b) (Fin D_b) ℝ) (z_b : Tok → Fin D_b → ℝ)
        (R : Tok → Matrix (Fin D_f) (Fin D_f) ℝ) (z_f : Tok → Fin D_f → ℝ)
        (x₁ x₂ a b : Tok),
        IsOrthogonal (R a) → IsOrthogonal (R b) →
        let hB := bundleAffineRec P z_b R z_f (0, 0)
        let Δ_b := ((hB [x₁, a, b]).1 - (hB [x₁, b, a]).1) - ((hB [x₂, a, b]).1 - (hB [x₂, b, a]).1)
        let Δ_f := ((hB [x₁, a, b]).2 - (hB [x₁, b, a]).2) - ((hB [x₂, a, b]).2 - (hB [x₂, b, a]).2)
        let d_x := z_f x₁ - z_f x₂
        let Q₁ := R b * R a
        let Q₂ := R a * R b
        let H := Q₂ᵀ * Q₁
        Δ_b = (P b * P a - P a * P b) *ᵥ (z_b x₁ - z_b x₂) ∧
        Δ_f = (Q₁ - Q₂) *ᵥ d_x ∧
        IsOrthogonal H ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₂)
            ![embedRectToComplex (colVec (Q₁ *ᵥ d_x)), embedRectToComplex (colVec d_x)]
          - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₁)
              ![embedRectToComplex (colVec (Q₁ *ᵥ d_x)), embedRectToComplex (colVec d_x)]
          = holonomyCurvatureEnergy H d_x ∧
        holonomyCurvatureEnergy H d_x = (1 / 2 : ℝ) * dotProduct Δ_f Δ_f ∧
        0 ≤ holonomyCurvatureEnergy H d_x ∧
        (0 < holonomyCurvatureEnergy H d_x ↔ Δ_f ≠ 0) ∧
        holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (Q₁ - Q₂) ∧
        (0 < holonomyMatrixEnergy H ↔ Q₁ ≠ Q₂)) ∧
     (let hB := bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0)
      let f₀₀ := (hB [.syn₁, .opA, .opB]).2
      let f₀₁ := (hB [.syn₁, .opB, .opA]).2
      let f₁₀ := (hB [.subjB, .opA, .opB]).2
      let f₁₁ := (hB [.subjB, .opB, .opA]).2
      let Δ_f := (f₀₀ - f₀₁) - (f₁₀ - f₁₁)
      -- Strict non-degeneracy: EVERY token has exact unit bundle norm & non-zero base/fiber norms
      (∀ t : BundleRoleTok,
        prodNorm (roleBaseEmb t, roleFiberEmb t) = 1 ∧
        euclidNorm (roleBaseEmb t) = 3 / 5 ∧
        euclidNorm (roleFiberEmb t) = 4 / 5) ∧
      -- Distinct globally (1/2)-contractive rank-1 diagonal base contractions & SO(3) fiber operators
      roleBaseOp .opA ≠ roleBaseOp .opB ∧
      (∀ v : Fin 2 → ℝ, euclidNorm (roleBaseOp .opA *ᵥ v) ≤ (1 / 2 : ℝ) * euclidNorm v) ∧
      (∀ v : Fin 2 → ℝ, euclidNorm (roleBaseOp .opB *ᵥ v) ≤ (1 / 2 : ℝ) * euclidNorm v) ∧
      (∀ t : BundleRoleTok, IsOrthogonal (roleFiberOp t) ∧ (roleFiberOp t).det = 1) ∧
      -- Non-canceling operator shift vectors on fiber
      roleFiberOp .opB *ᵥ roleFiberEmb .opA + roleFiberEmb .opB
        ≠ roleFiberOp .opA *ᵥ roleFiberEmb .opB + roleFiberEmb .opA ∧
      -- Base synonym collapse & base subject separation on BOTH [opA, opB] AND [opB, opA]
      prodNorm (prodSub (roleBaseEmb .syn₁, roleFiberEmb .syn₁) (roleBaseEmb .syn₂, roleFiberEmb .syn₂)) = 24 / 25 ∧
      hB [.syn₁, .opA, .opB] = hB [.syn₂, .opA, .opB] ∧
      hB [.syn₁, .opB, .opA] = hB [.syn₂, .opB, .opA] ∧
      (hB [.syn₁, .opA, .opB]).1 ≠ 0 ∧
      (hB [.syn₁, .opA, .opB]).1 ≠ (hB [.subjB, .opA, .opB]).1 ∧
      (hB [.syn₁, .opB, .opA]).1 ≠ (hB [.subjB, .opB, .opA]).1 ∧
      -- MotherPrimitive plaquette gap tied directly to the witness's actual Δ_f
      (1 / 2 : ℝ) * dotProduct Δ_f Δ_f = 48 / 25 ∧
      holonomyCurvatureEnergy
        ((roleFiberOp .opA * roleFiberOp .opB)ᵀ * (roleFiberOp .opB * roleFiberOp .opA))
        (roleFiberEmb .syn₁ - roleFiberEmb .subjB) = (1 / 2 : ℝ) * dotProduct Δ_f Δ_f ∧
      holonomyCurvatureEnergy
        ((roleFiberOp .opA * roleFiberOp .opB)ᵀ * (roleFiberOp .opB * roleFiberOp .opA))
        (roleFiberEmb .syn₁ - roleFiberEmb .subjB) = 48 / 25 ∧
      -- Exact 0-error {0, 1} XOR solution across all 6 trajectories & unnormalized linear separation
      affineReadout roleXorWeight roleXorBias (hB [.syn₁, .opA, .opB]).2 = 1 ∧
      affineReadout roleXorWeight roleXorBias (hB [.syn₂, .opA, .opB]).2 = 1 ∧
      affineReadout roleXorWeight roleXorBias (hB [.syn₁, .opB, .opA]).2 = 0 ∧
      affineReadout roleXorWeight roleXorBias (hB [.syn₂, .opB, .opA]).2 = 0 ∧
      affineReadout roleXorWeight roleXorBias (hB [.subjB, .opA, .opB]).2 = 0 ∧
      affineReadout roleXorWeight roleXorBias (hB [.subjB, .opB, .opA]).2 = 1 ∧
      max (dotProduct roleXorWeight f₀₁) (dotProduct roleXorWeight f₁₀)
        < min (dotProduct roleXorWeight f₀₀) (dotProduct roleXorWeight f₁₁))) := by
  have hc1_gen : ∀ {Tok : Type} {D : ℕ} (A : Tok → Matrix (Fin D) (Fin D) ℝ) (z : Tok → Fin D → ℝ)
      (a b : Tok),
      (∀ (h_init : Fin D → ℝ) (x₁ x₂ : Tok),
        let h₁ := A x₁ *ᵥ h_init + z x₁
        let h₂ := A x₂ *ᵥ h_init + z x₂
        let Δ := (affineRec A z h_init [x₁, a, b] - affineRec A z h_init [x₁, b, a])
          - (affineRec A z h_init [x₂, a, b] - affineRec A z h_init [x₂, b, a])
        Δ = (A b * A a - A a * A b) *ᵥ (h₁ - h₂) ∧
        (Δ = 0 ↔ (A b * A a - A a * A b) *ᵥ (h₁ - h₂) = 0)) ∧
      ((∀ x₁ x₂ : Tok,
          (affineRec A z 0 [x₁, a, b] - affineRec A z 0 [x₁, b, a])
            - (affineRec A z 0 [x₂, a, b] - affineRec A z 0 [x₂, b, a]) = 0) ↔
        (∀ x₁ x₂ : Tok, (A b * A a - A a * A b) *ᵥ (z x₁ - z x₂) = 0)) := by
    intro Tok D A z a b
    have hpt : ∀ (h_init : Fin D → ℝ) (x₁ x₂ : Tok),
        (affineRec A z h_init [x₁, a, b] - affineRec A z h_init [x₁, b, a])
          - (affineRec A z h_init [x₂, a, b] - affineRec A z h_init [x₂, b, a])
        = (A b * A a - A a * A b) *ᵥ ((A x₁ *ᵥ h_init + z x₁) - (A x₂ *ᵥ h_init + z x₂)) := by
      intro h_init x₁ x₂
      change (affineRec A z (A x₁ *ᵥ h_init + z x₁) [a, b] - affineRec A z (A x₁ *ᵥ h_init + z x₁) [b, a])
        - (affineRec A z (A x₂ *ᵥ h_init + z x₂) [a, b] - affineRec A z (A x₂ *ᵥ h_init + z x₂) [b, a]) = _
      rw [affineRec_swap_diff, affineRec_swap_diff, Matrix.mulVec_sub]
      abel
    refine ⟨fun h_init x₁ x₂ => ⟨hpt h_init x₁ x₂, by rw [hpt h_init x₁ x₂]⟩, ?_⟩
    constructor
    · intro h x₁ x₂
      have h0 := hpt 0 x₁ x₂
      simp only [Matrix.mulVec_zero, zero_add] at h0
      rw [← h0]; exact h x₁ x₂
    · intro h x₁ x₂
      have h0 := hpt 0 x₁ x₂
      simp only [Matrix.mulVec_zero, zero_add] at h0
      rw [h0]; exact h x₁ x₂
  have hc2_bundle : ∀ {Tok : Type} {D_b D_f : ℕ}
      (P : Tok → Matrix (Fin D_b) (Fin D_b) ℝ) (z_b : Tok → Fin D_b → ℝ)
      (R : Tok → Matrix (Fin D_f) (Fin D_f) ℝ) (z_f : Tok → Fin D_f → ℝ)
      (x₁ x₂ a b : Tok),
      IsOrthogonal (R a) → IsOrthogonal (R b) →
      let hB := bundleAffineRec P z_b R z_f (0, 0)
      let Δ_b := ((hB [x₁, a, b]).1 - (hB [x₁, b, a]).1) - ((hB [x₂, a, b]).1 - (hB [x₂, b, a]).1)
      let Δ_f := ((hB [x₁, a, b]).2 - (hB [x₁, b, a]).2) - ((hB [x₂, a, b]).2 - (hB [x₂, b, a]).2)
      let d_x := z_f x₁ - z_f x₂
      let Q₁ := R b * R a
      let Q₂ := R a * R b
      let H := Q₂ᵀ * Q₁
      Δ_b = (P b * P a - P a * P b) *ᵥ (z_b x₁ - z_b x₂) ∧
      Δ_f = (Q₁ - Q₂) *ᵥ d_x ∧
      IsOrthogonal H ∧
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₂)
          ![embedRectToComplex (colVec (Q₁ *ᵥ d_x)), embedRectToComplex (colVec d_x)]
        - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) Q₁)
            ![embedRectToComplex (colVec (Q₁ *ᵥ d_x)), embedRectToComplex (colVec d_x)]
        = holonomyCurvatureEnergy H d_x ∧
      holonomyCurvatureEnergy H d_x = (1 / 2 : ℝ) * dotProduct Δ_f Δ_f ∧
      0 ≤ holonomyCurvatureEnergy H d_x ∧
      (0 < holonomyCurvatureEnergy H d_x ↔ Δ_f ≠ 0) ∧
      holonomyMatrixEnergy H = (1 / 2 : ℝ) * frobSq (Q₁ - Q₂) ∧
      (0 < holonomyMatrixEnergy H ↔ Q₁ ≠ Q₂) := by
    intro Tok D_b D_f P z_b R z_f x₁ x₂ a b hRa hRb
    dsimp only [bundleAffineRec]
    have hΔb : (affineRec P z_b 0 [x₁, a, b] - affineRec P z_b 0 [x₁, b, a])
          - (affineRec P z_b 0 [x₂, a, b] - affineRec P z_b 0 [x₂, b, a])
        = (P b * P a - P a * P b) *ᵥ (z_b x₁ - z_b x₂) := by
      simpa using ((hc1_gen P z_b a b).1 0 x₁ x₂).1
    have hΔf : (affineRec R z_f 0 [x₁, a, b] - affineRec R z_f 0 [x₁, b, a])
          - (affineRec R z_f 0 [x₂, a, b] - affineRec R z_f 0 [x₂, b, a])
        = (R b * R a - R a * R b) *ᵥ (z_f x₁ - z_f x₂) := by
      simpa using ((hc1_gen R z_f a b).1 0 x₁ x₂).1
    have hQ1 : IsOrthogonal (R b * R a) := isOrthogonal_mul hRb hRa
    have hQ2 : IsOrthogonal (R a * R b) := isOrthogonal_mul hRa hRb
    have hid := orth_pair_holonomy_identities hQ1 hQ2 (z_f x₁ - z_f x₂)
    have hcurv_eq : holonomyCurvatureEnergy ((R a * R b)ᵀ * (R b * R a)) (z_f x₁ - z_f x₂)
        = (1 / 2 : ℝ) * dotProduct
            ((affineRec R z_f 0 [x₁, a, b] - affineRec R z_f 0 [x₁, b, a])
              - (affineRec R z_f 0 [x₂, a, b] - affineRec R z_f 0 [x₂, b, a]))
            ((affineRec R z_f 0 [x₁, a, b] - affineRec R z_f 0 [x₁, b, a])
              - (affineRec R z_f 0 [x₂, a, b] - affineRec R z_f 0 [x₂, b, a])) := by
      rw [hΔf]; exact hid.2.1
    refine ⟨hΔb, hΔf, hid.1, hid.2.2.1, hcurv_eq, ?_, ?_, hid.2.2.2, ?_⟩
    · rw [hcurv_eq]; exact mul_nonneg (by norm_num) (dotProduct_self_nonneg _)
    · rw [hcurv_eq, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2), dotProduct_self_pos_iff]
    · rw [hid.2.2.2, mul_pos_iff_of_pos_left (by norm_num : (0 : ℝ) < 1 / 2),
        frobSq_pos_iff, sub_ne_zero]
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ⟨hc1_gen, hc2_bundle, ?_⟩⟩
  · -- (a1) Exact swap difference identity
    intro Tok D A z h₀ a b
    exact affineRec_swap_diff A z h₀ a b
  · -- (a2) Commuting affine-recurrence interaction collapse, XOR lower bounds, & chance attainment
    intro Tok D A z a b hcomm
    have hcomm_sub : A b * A a - A a * A b = 0 := sub_eq_zero.mpr hcomm.symm
    have hind : ∀ h₁ h₂ : Fin D → ℝ,
        affineRec A z h₁ [a, b] - affineRec A z h₁ [b, a]
          = affineRec A z h₂ [a, b] - affineRec A z h₂ [b, a] := by
      intro h₁ h₂
      rw [affineRec_swap_diff, affineRec_swap_diff, hcomm_sub, Matrix.zero_mulVec, Matrix.zero_mulVec,
        zero_add]
    refine ⟨hind, fun x₁ x₂ h_init => ?_⟩
    dsimp only
    have h2x2 : (affineRec A z h_init [x₁, a, b] - affineRec A z h_init [x₁, b, a])
        - (affineRec A z h_init [x₂, a, b] - affineRec A z h_init [x₂, b, a]) = 0 := by
      rw [((hc1_gen A z a b).1 h_init x₁ x₂).1, hcomm_sub, Matrix.zero_mulVec]
    have hsum_eq : affineRec A z h_init [x₁, a, b] + affineRec A z h_init [x₂, b, a]
        = affineRec A z h_init [x₁, b, a] + affineRec A z h_init [x₂, a, b] := by
      ext i
      have hi := congrFun h2x2 i
      simp only [Pi.sub_apply, Pi.zero_apply] at hi
      simp only [Pi.add_apply]
      linarith
    have hch_linf : max (max |affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₁, a, b]) - 1|
                             |affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₁, b, a]) - 0|)
                        (max |affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₂, a, b]) - 0|
                             |affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₂, b, a]) - 1|) = 1 / 2 := by
      simp [affineReadout]; norm_num
    have hch_l2 : (affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₁, a, b]) - 1) ^ 2
        + (affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₁, b, a]) - 0) ^ 2
        + (affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₂, a, b]) - 0) ^ 2
        + (affineReadout (0 : Fin D → ℝ) (1 / 2) (affineRec A z h_init [x₂, b, a]) - 1) ^ 2 = 1 := by
      simp [affineReadout]; norm_num
    refine ⟨h2x2, hsum_eq, hch_linf, hch_l2, fun w bias => ?_⟩
    set h₀₀ := affineRec A z h_init [x₁, a, b]
    set h₀₁ := affineRec A z h_init [x₁, b, a]
    set h₁₀ := affineRec A z h_init [x₂, a, b]
    set h₁₁ := affineRec A z h_init [x₂, b, a]
    have hL_sum : affineReadout w bias h₀₀ + affineReadout w bias h₁₁
        = affineReadout w bias h₀₁ + affineReadout w bias h₁₀ := by
      unfold affineReadout
      have hdot : dotProduct w h₀₀ + dotProduct w h₁₁ = dotProduct w h₀₁ + dotProduct w h₁₀ := by
        rw [← dotProduct_add, ← dotProduct_add, hsum_eq]
      linarith
    have hgen : ∀ y₀₀ y₀₁ y₁₀ y₁₁ : ℝ,
        let Δ_int := |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)|
        Δ_int / 4
          ≤ max (max |affineReadout w bias h₀₀ - y₀₀| |affineReadout w bias h₀₁ - y₀₁|)
                (max |affineReadout w bias h₁₀ - y₁₀| |affineReadout w bias h₁₁ - y₁₁|) ∧
        Δ_int ^ 2 / 4
          ≤ (affineReadout w bias h₀₀ - y₀₀) ^ 2 + (affineReadout w bias h₀₁ - y₀₁) ^ 2
            + (affineReadout w bias h₁₀ - y₁₀) ^ 2 + (affineReadout w bias h₁₁ - y₁₁) ^ 2 := by
      intro y₀₀ y₀₁ y₁₀ y₁₁
      dsimp only
      set e₀₀ := affineReadout w bias h₀₀ - y₀₀
      set e₀₁ := affineReadout w bias h₀₁ - y₀₁
      set e₁₀ := affineReadout w bias h₁₀ - y₁₀
      set e₁₁ := affineReadout w bias h₁₁ - y₁₁
      have hcancel : (y₀₀ + y₁₁) - (y₀₁ + y₁₀) = (-e₀₀) + e₀₁ + e₁₀ + (-e₁₁) := by
        dsimp only [e₀₀, e₀₁, e₁₀, e₁₁]; linarith
      have htri : |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)| ≤ |e₀₀| + |e₀₁| + |e₁₀| + |e₁₁| := by
        rw [hcancel]
        calc |(-e₀₀) + e₀₁ + e₁₀ + (-e₁₁)|
            ≤ |(-e₀₀) + e₀₁ + e₁₀| + |-e₁₁| := abs_add_le _ _
          _ ≤ (|(-e₀₀) + e₀₁| + |e₁₀|) + |-e₁₁| := by linarith [abs_add_le ((-e₀₀) + e₀₁) e₁₀]
          _ ≤ ((|-e₀₀| + |e₀₁|) + |e₁₀|) + |-e₁₁| := by linarith [abs_add_le (-e₀₀) e₀₁]
          _ = |e₀₀| + |e₀₁| + |e₁₀| + |e₁₁| := by rw [abs_neg, abs_neg]
      have hM00 : |e₀₀| ≤ max (max |e₀₀| |e₀₁|) (max |e₁₀| |e₁₁|) :=
        le_trans (le_max_left _ _) (le_max_left _ _)
      have hM01 : |e₀₁| ≤ max (max |e₀₀| |e₀₁|) (max |e₁₀| |e₁₁|) :=
        le_trans (le_max_right _ _) (le_max_left _ _)
      have hM10 : |e₁₀| ≤ max (max |e₀₀| |e₀₁|) (max |e₁₀| |e₁₁|) :=
        le_trans (le_max_left _ _) (le_max_right _ _)
      have hM11 : |e₁₁| ≤ max (max |e₀₀| |e₀₁|) (max |e₁₀| |e₁₁|) :=
        le_trans (le_max_right _ _) (le_max_right _ _)
      have hlinf : |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)| / 4 ≤ max (max |e₀₀| |e₀₁|) (max |e₁₀| |e₁₁|) := by
        linarith
      have hcs4 : (|e₀₀| + |e₀₁| + |e₁₀| + |e₁₁|) ^ 2
          ≤ 4 * (e₀₀ ^ 2 + e₀₁ ^ 2 + e₁₀ ^ 2 + e₁₁ ^ 2) := by
        have hnn : 0 ≤ (|e₀₀| - |e₀₁|) ^ 2 + (|e₀₀| - |e₁₀|) ^ 2 + (|e₀₀| - |e₁₁|) ^ 2
            + (|e₀₁| - |e₁₀|) ^ 2 + (|e₀₁| - |e₁₁|) ^ 2 + (|e₁₀| - |e₁₁|) ^ 2 := by positivity
        nlinarith [sq_abs e₀₀, sq_abs e₀₁, sq_abs e₁₀, sq_abs e₁₁]
      have hl2 : |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)| ^ 2 / 4
          ≤ e₀₀ ^ 2 + e₀₁ ^ 2 + e₁₀ ^ 2 + e₁₁ ^ 2 := by
        have hsq_le : |(y₀₀ + y₁₁) - (y₀₁ + y₁₀)| ^ 2 ≤ (|e₀₀| + |e₀₁| + |e₁₀| + |e₁₁|) ^ 2 :=
          pow_le_pow_left₀ (abs_nonneg _) htri 2
        linarith
      exact ⟨hlinf, hl2⟩
    have hxor_linf : (1 / 2 : ℝ)
        ≤ max (max |affineReadout w bias h₀₀ - 1| |affineReadout w bias h₀₁ - 0|)
              (max |affineReadout w bias h₁₀ - 0| |affineReadout w bias h₁₁ - 1|) := by
      have h := (hgen 1 0 0 1).1
      have hhalf : |(1 + 1 : ℝ) - (0 + 0)| / 4 = 1 / 2 := by norm_num
      rwa [hhalf] at h
    have hxor_l2 : (1 : ℝ)
        ≤ (affineReadout w bias h₀₀ - 1) ^ 2 + (affineReadout w bias h₀₁ - 0) ^ 2
          + (affineReadout w bias h₁₀ - 0) ^ 2 + (affineReadout w bias h₁₁ - 1) ^ 2 := by
      have h := (hgen 1 0 0 1).2
      have hone : |(1 + 1 : ℝ) - (0 + 0)| ^ 2 / 4 = 1 := by norm_num
      rwa [hone] at h
    have hinsep1 : ¬ (max (affineReadout w bias h₀₁) (affineReadout w bias h₁₀)
        < min (affineReadout w bias h₀₀) (affineReadout w bias h₁₁)) := by
      intro hlt
      have h1 : affineReadout w bias h₀₁ < affineReadout w bias h₀₀ :=
        lt_of_le_of_lt (le_max_left _ _) (lt_of_lt_of_le hlt (min_le_left _ _))
      have h2 : affineReadout w bias h₁₀ < affineReadout w bias h₁₁ :=
        lt_of_le_of_lt (le_max_right _ _) (lt_of_lt_of_le hlt (min_le_right _ _))
      linarith
    have hinsep2 : ¬ (max (affineReadout w bias h₀₀) (affineReadout w bias h₁₁)
        < min (affineReadout w bias h₀₁) (affineReadout w bias h₁₀)) := by
      intro hlt
      have h1 : affineReadout w bias h₀₀ < affineReadout w bias h₀₁ :=
        lt_of_le_of_lt (le_max_left _ _) (lt_of_lt_of_le hlt (min_le_left _ _))
      have h2 : affineReadout w bias h₁₁ < affineReadout w bias h₁₀ :=
        lt_of_le_of_lt (le_max_right _ _) (lt_of_lt_of_le hlt (min_le_right _ _))
      linarith
    exact ⟨hL_sum, hgen, hxor_linf, hxor_l2, hinsep1, hinsep2⟩
  · -- (a3) Block-diagonal SO(2)^m commutativity & orthogonality
    intro m θ₁ θ₂
    exact blockSO2_properties m θ₁ θ₂
  · -- (a4) Diagonal commutativity
    intro D d₁ d₂
    rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_mul_diagonal]
    congr 1; ext i; exact mul_comm (d₁ i) (d₂ i)
  · -- (b) State-level rigid O(D) affine-recurrence synonym-contraction obstruction
    intro Tok D Q z h₀ x₁ x₂ w hQw hcond
    have hinit_diff : (Q x₁ *ᵥ h₀ + z x₁) - (Q x₂ *ᵥ h₀ + z x₂) = z x₁ - z x₂ := by
      rcases hcond with rfl | hQx
      · simp
      · rw [hQx]; abel
    have hdiff : affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w)
        = foldR Q w *ᵥ (z x₁ - z x₂) := by
      change affineRec Q z (Q x₁ *ᵥ h₀ + z x₁) w - affineRec Q z (Q x₂ *ᵥ h₀ + z x₂) w = _
      rw [affineRec_sub_eq_foldR, hinit_diff]
    have hQ_w : IsOrthogonal (foldR Q w) := relChainL_orth_mem Q w hQw
    have hiso : euclidNorm (affineRec Q z h₀ (x₁ :: w) - affineRec Q z h₀ (x₂ :: w))
        = euclidNorm (z x₁ - z x₂) := by
      rw [hdiff, orth_preserves_euclidNorm hQ_w.1]
    refine ⟨hdiff, hiso, fun hne κ hκ hle => ?_⟩
    have hpos : 0 < euclidNorm (z x₁ - z x₂) := (euclidNorm_pos_iff _).mpr (sub_ne_zero.mpr hne)
    rw [hiso] at hle
    nlinarith
  · -- (c3) Constructive 5-token Fin 2 × Fin 3 strictly unit-norm realization (tied directly via hc2_bundle!)
    dsimp only
    have hunits : ∀ t : BundleRoleTok,
        prodNorm (roleBaseEmb t, roleFiberEmb t) = 1 ∧
        euclidNorm (roleBaseEmb t) = 3 / 5 ∧
        euclidNorm (roleFiberEmb t) = 4 / 5 := by
      intro t
      have hbd : dotProduct (roleBaseEmb t) (roleBaseEmb t) = (3 / 5 : ℝ) ^ 2 := by
        cases t <;> simp [roleBaseEmb, dotProduct, Fin.sum_univ_two] <;> norm_num
      have hfd : dotProduct (roleFiberEmb t) (roleFiberEmb t) = (4 / 5 : ℝ) ^ 2 := by
        cases t <;> simp [roleFiberEmb, dotProduct, Fin.sum_univ_three] <;> norm_num
      refine ⟨?_, ?_, ?_⟩
      · unfold prodNorm prodNormSq
        rw [hbd, hfd]
        norm_num
      · unfold euclidNorm
        rw [hbd, Real.sqrt_sq (by norm_num)]
      · unfold euclidNorm
        rw [hfd, Real.sqrt_sq (by norm_num)]
    have hPne : roleBaseOp .opA ≠ roleBaseOp .opB := by
      intro heq
      have h00 := congrFun (congrFun heq 0) 0
      simp [roleBaseOp, baseDiagPair] at h00
    have hPA_con : ∀ v : Fin 2 → ℝ, euclidNorm (roleBaseOp .opA *ᵥ v) ≤ (1 / 2 : ℝ) * euclidNorm v :=
      baseDiagPair_two_contractive (by norm_num) (by norm_num) (by norm_num)
    have hPB_con : ∀ v : Fin 2 → ℝ, euclidNorm (roleBaseOp .opB *ᵥ v) ≤ (1 / 2 : ℝ) * euclidNorm v :=
      baseDiagPair_two_contractive (by norm_num) (by norm_num) (by norm_num)
    have hw3 := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 3 (by omega)
    have hR_so3 : ∀ t : BundleRoleTok, IsOrthogonal (roleFiberOp t) ∧ (roleFiberOp t).det = 1 := by
      intro t
      cases t
      · exact ⟨isOrthogonal_one, Matrix.det_one⟩
      · exact ⟨isOrthogonal_one, Matrix.det_one⟩
      · exact ⟨isOrthogonal_one, Matrix.det_one⟩
      · exact ⟨hw3.1, hw3.2.1⟩
      · exact ⟨hw3.2.2.1, hw3.2.2.2.1⟩
    have hshift_ne : roleFiberOp .opB *ᵥ roleFiberEmb .opA + roleFiberEmb .opB
        ≠ roleFiberOp .opA *ᵥ roleFiberEmb .opB + roleFiberEmb .opA := by
      intro heq
      have h0 := congrFun heq 0
      simp only [roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec,
        Pi.add_apply, Matrix.cons_val_zero] at h0
      norm_num at h0
    have hsyn_dist : prodNorm (prodSub (roleBaseEmb .syn₁, roleFiberEmb .syn₁)
        (roleBaseEmb .syn₂, roleFiberEmb .syn₂)) = 24 / 25 := by
      unfold prodNorm prodNormSq prodSub
      dsimp only
      have hdot1 : dotProduct (roleBaseEmb .syn₁ - roleBaseEmb .syn₂)
          (roleBaseEmb .syn₁ - roleBaseEmb .syn₂) = (24 / 25 : ℝ) ^ 2 := by
        simp [roleBaseEmb, dotProduct, Fin.sum_univ_two]; norm_num
      have hdot2 : dotProduct (roleFiberEmb .syn₁ - roleFiberEmb .syn₂)
          (roleFiberEmb .syn₁ - roleFiberEmb .syn₂) = 0 := by
        simp [roleFiberEmb]
      rw [hdot1, hdot2, add_zero, Real.sqrt_sq (by norm_num)]
    have hbase_syn_ab : affineRec roleBaseOp roleBaseEmb 0 [.syn₁, .opA, .opB]
        = affineRec roleBaseOp roleBaseEmb 0 [.syn₂, .opA, .opB] := by
      ext i; fin_cases i <;>
        simp [affineRec, roleBaseOp, roleBaseEmb, baseDiagPair]
    have hbase_syn_ba : affineRec roleBaseOp roleBaseEmb 0 [.syn₁, .opB, .opA]
        = affineRec roleBaseOp roleBaseEmb 0 [.syn₂, .opB, .opA] := by
      ext i; fin_cases i <;>
        simp [affineRec, roleBaseOp, roleBaseEmb, baseDiagPair]
    have hfib_syn_ab : affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]
        = affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opA, .opB] := by
      simp [affineRec, roleFiberOp, roleFiberEmb]
    have hfib_syn_ba : affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA]
        = affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opB, .opA] := by
      simp [affineRec, roleFiberOp, roleFiberEmb]
    have hsyn_ab : bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₁, .opA, .opB]
        = bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₂, .opA, .opB] :=
      Prod.ext hbase_syn_ab hfib_syn_ab
    have hsyn_ba : bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₁, .opB, .opA]
        = bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₂, .opB, .opA] :=
      Prod.ext hbase_syn_ba hfib_syn_ba
    have hbase_nz : (bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₁, .opA, .opB]).1 ≠ 0 := by
      intro h0
      have hi := congrFun h0 0
      simp [bundleAffineRec, affineRec, roleBaseOp, roleBaseEmb, baseDiagPair] at hi
      norm_num at hi
    have hbase_sep_ab : (bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₁, .opA, .opB]).1
        ≠ (bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.subjB, .opA, .opB]).1 := by
      intro heq
      have hi := congrFun heq 0
      simp [bundleAffineRec, affineRec, roleBaseOp, roleBaseEmb, baseDiagPair] at hi
      norm_num at hi
    have hbase_sep_ba : (bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.syn₁, .opB, .opA]).1
        ≠ (bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0) [.subjB, .opB, .opA]).1 := by
      intro heq
      have hi := congrFun heq 0
      simp [bundleAffineRec, affineRec, roleBaseOp, roleBaseEmb, baseDiagPair] at hi
      norm_num at hi
    have hf00_val : affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB] = ![4 / 5, -4 / 5, 4 / 5] := by
      ext i; fin_cases i
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]; norm_num
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
    have hf01_val : affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA] = ![0, 8 / 5, 4 / 5] := by
      ext i; fin_cases i
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]; norm_num
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
    have hf10_val : affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB] = ![0, -4 / 5, 0] := by
      ext i; fin_cases i
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]; norm_num
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
    have hf11_val : affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA] = ![0, 4 / 5, 8 / 5] := by
      ext i; fin_cases i
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]
      · simp [affineRec, roleFiberOp, roleFiberEmb, gaugeRot01_three_mulVec, gaugeRot12_three_mulVec]; norm_num
    -- Derive holonomyCurvatureEnergy = 48 / 25 DIRECTLY from hc2_bundle and the witness's actual Δ_f!
    have hbridge := hc2_bundle roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb
      .syn₁ .subjB .opA .opB (hR_so3 .opA).1 (hR_so3 .opB).1
    have hΔf_val :
        ((affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]
            - affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA])
          - (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]
            - affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]))
        = ![4 / 5, -4 / 5, 8 / 5] := by
      rw [hf00_val, hf01_val, hf10_val, hf11_val]
      ext i; fin_cases i
      · simp
      · simp; norm_num
      · simp
    have hhalf_Δf : (1 / 2 : ℝ) * dotProduct
        ((affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]
            - affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA])
          - (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]
            - affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]))
        ((affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]
            - affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA])
          - (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]
            - affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA])) = 48 / 25 := by
      rw [hΔf_val]; simp [dotProduct, Fin.sum_univ_three]; norm_num
    have hhol_eq_Δf : holonomyCurvatureEnergy
        ((roleFiberOp .opA * roleFiberOp .opB)ᵀ * (roleFiberOp .opB * roleFiberOp .opA))
        (roleFiberEmb .syn₁ - roleFiberEmb .subjB)
        = (1 / 2 : ℝ) * dotProduct
            ((affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]
                - affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA])
              - (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]
                - affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]))
            ((affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]
                - affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA])
              - (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]
                - affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA])) :=
      hbridge.2.2.2.2.1
    have hhol_48 : holonomyCurvatureEnergy
        ((roleFiberOp .opA * roleFiberOp .opB)ᵀ * (roleFiberOp .opB * roleFiberOp .opA))
        (roleFiberEmb .syn₁ - roleFiberEmb .subjB) = 48 / 25 := by
      rw [hhol_eq_Δf, hhalf_Δf]
    have hdot00 : dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]) = 5 / 4 := by
      rw [hf00_val]; simp [roleXorWeight, dotProduct, Fin.sum_univ_three]; norm_num
    have hdot01 : dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA]) = 1 / 4 := by
      rw [hf01_val]; simp [roleXorWeight, dotProduct, Fin.sum_univ_three]; norm_num
    have hdot10 : dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]) = 1 / 4 := by
      rw [hf10_val]; simp [roleXorWeight, dotProduct, Fin.sum_univ_three]; norm_num
    have hdot11 : dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]) = 5 / 4 := by
      rw [hf11_val]; simp [roleXorWeight, dotProduct, Fin.sum_univ_three]; norm_num
    have hL00 : affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]) = 1 := by
      unfold affineReadout roleXorBias; rw [hdot00]; norm_num
    have hL00_syn2 : affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opA, .opB]) = 1 := by
      rw [← hfib_syn_ab]; exact hL00
    have hL01 : affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA]) = 0 := by
      unfold affineReadout roleXorBias; rw [hdot01]; norm_num
    have hL01_syn2 : affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opB, .opA]) = 0 := by
      rw [← hfib_syn_ba]; exact hL01
    have hL10 : affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]) = 0 := by
      unfold affineReadout roleXorBias; rw [hdot10]; norm_num
    have hL11 : affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]) = 1 := by
      unfold affineReadout roleXorBias; rw [hdot11]; norm_num
    have hlin_sep :
        max (dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA]))
            (dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]))
          < min (dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]))
                (dotProduct roleXorWeight (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA])) := by
      rw [hdot00, hdot01, hdot10, hdot11]
      norm_num
    exact ⟨hunits, hPne, hPA_con, hPB_con, hR_so3, hshift_ne, hsyn_dist,
      hsyn_ab, hsyn_ba, hbase_nz, hbase_sep_ab, hbase_sep_ba, hhalf_Δf, hhol_eq_Δf, hhol_48,
      hL00, hL00_syn2, hL01, hL01_syn2, hL10, hL11, hlin_sep⟩

end NonDegenerateFiberBundleSeparation

/-! ============================================================================
    SECTION 4 — CONCRETE NON-VACUITY, SHARPNESS, & FALSIFIABILITY EXAMPLES
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity, sharpness, & falsifiability witness for **Theorem 1(a)**:
- **Dual `GL(2)` covariance:** non-orthogonal `G = !![2, 1; 0, 1]` with `G_inv = !![1/2, -1/2; 0, 1]`
  preserves `dirScore` under `(transportSpeaking G, transportListening G_inv)`, while covariant-only
  action `(G, G)` breaks `dirScore`;
- On asymmetric `M = !![1, 2; 0, 1]`, EVERY same-fiber Gram `W'` suffers `max ≥ 1`, `sqSum ≥ 2`,
  `frobSq ≥ 2`, AND all three bounds are **attained with exact equality** by `W_sharp i = ⟨![1]⟩`;
- **PSD negative-direction & Jordan–Wielandt obstruction (with exact `1 × 1` attainment):** on
  symmetric non-PSD `M_indef = !![0, 1; 1, 0]` (`M_indefᵀ = M_indef`, antisymmetric floor `= 0`),
  EVERY same-fiber Gram `W'` suffers `1 ≤ frobSq (S - M_indef)`, and on `jordanWielandt !![1]` every
  `Fin 1 ⊕ Fin 1` Gram matrix `S_jw` suffers `1 ≤ ∑ p, ∑ q, ((S_jw - jordanWielandt !![1]) p q) ^ 2`;
  BOTH lower bounds are **attained with exact equality `= 1`** by `W_indef_sharp _ := ⟨![1 / √2]⟩`;
- Typed `(SpeakingFiber, ListeningFiber)` realizes `M` with exact `0` error, embeds into
  `jordanWielandt M`, and matches `-motherEnergy`;
- **Falsifiability:** on symmetric PSD `M_sym = !![1, 1; 1, 1]`, same-fiber `W_sharp` achieves `0` error. -/
example :
    let G : Matrix (Fin 2) (Fin 2) ℝ := !![2, 1; 0, 1]
    let G_inv : Matrix (Fin 2) (Fin 2) ℝ := !![1 / 2, -1 / 2; 0, 1]
    let u_gl : SpeakingFiber 2 := ⟨![1, 0]⟩
    let w_gl : ListeningFiber 2 := ⟨![1, 0]⟩
    let M : Matrix (Fin 2) (Fin 2) ℝ := !![1, 2; 0, 1]
    let M_indef : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 1, 0]
    let M_sym : Matrix (Fin 2) (Fin 2) ℝ := !![1, 1; 1, 1]
    let W_sharp : Fin 2 → ListeningFiber 1 := fun _ => ⟨![1]⟩
    let S_sharp : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W_sharp i) (W_sharp j)
    let W_indef2 : Fin 2 → ListeningFiber 1 := fun _ => ⟨![1 / Real.sqrt 2]⟩
    let S_indef2 : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W_indef2 i) (W_indef2 j)
    let W_jw1 : (Fin 1 ⊕ Fin 1) → ListeningFiber 1 := fun _ => ⟨![1 / Real.sqrt 2]⟩
    let S_jw1 : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℝ := fun p q => sameListeningScore (W_jw1 p) (W_jw1 q)
    -- GL(2) dual covariance vs broken covariant-only pairing
    dirScore (transportSpeaking G u_gl) (transportListening G_inv w_gl) = dirScore u_gl w_gl ∧
    dirScore (transportSpeaking G u_gl) ⟨G *ᵥ w_gl.val⟩ ≠ dirScore u_gl w_gl ∧
    -- Universal lower bounds for arbitrary same-fiber W' in any dimension d'
    (∀ (d' : ℕ) (W' : Fin 2 → ListeningFiber d'),
      let S : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W' i) (W' j)
      1 ≤ max |S 0 1 - M 0 1| |S 1 0 - M 1 0| ∧
      2 ≤ (S 0 1 - M 0 1) ^ 2 + (S 1 0 - M 1 0) ^ 2 ∧
      2 ≤ frobSq (S - M)) ∧
    -- Sharp attainment of ALL THREE bounds by W_sharp
    max |S_sharp 0 1 - M 0 1| |S_sharp 1 0 - M 1 0| = 1 ∧
    (S_sharp 0 1 - M 0 1) ^ 2 + (S_sharp 1 0 - M 1 0) ^ 2 = 2 ∧
    frobSq (S_sharp - M) = 2 ∧
    -- PSD negative-direction obstruction & exact attainment (= 1) on M_indef and jordanWielandt !![1]
    M_indefᵀ = M_indef ∧
    (∀ (d' : ℕ) (W' : Fin 2 → ListeningFiber d'),
      let S : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W' i) (W' j)
      1 ≤ frobSq (S - M_indef) ∧ S ≠ M_indef) ∧
    frobSq (S_indef2 - M_indef) = 1 ∧
    (∀ (d' : ℕ) (W' : (Fin 1 ⊕ Fin 1) → ListeningFiber d'),
      let S_jw : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℝ := fun p q => sameListeningScore (W' p) (W' q)
      1 ≤ ∑ p : Fin 1 ⊕ Fin 1, ∑ q : Fin 1 ⊕ Fin 1, ((S_jw - jordanWielandt (!![(1 : ℝ)])) p q) ^ 2) ∧
    (∑ p : Fin 1 ⊕ Fin 1, ∑ q : Fin 1 ⊕ Fin 1, ((S_jw1 - jordanWielandt (!![(1 : ℝ)])) p q) ^ 2) = 1 ∧
    -- Typed SpeakingFiber → ListeningFiber zero-error realization + Jordan–Wielandt + MotherPrimitive
    (∃ (U : Fin 2 → SpeakingFiber 2) (W : Fin 2 → ListeningFiber 2),
      (∀ i j, dirScore (U i) (W j) = M i j) ∧
      jordanWielandt M (Sum.inl 0) (Sum.inr 1) = 2 ∧
      jordanWielandt M (Sum.inl 1) (Sum.inr 0) = 0 ∧
      dirScore (U 0) (W 1)
        = -motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin 2) (Fin 2) ℝ))
            ![embedRectToComplex (colVec (W 1).val), embedRectToComplex (colVec (U 0).val)]) ∧
    -- Falsifiability: on symmetric PSD M_sym, same-fiber scoring achieves exact 0 error
    frobSq (S_sharp - M_sym) = 0 := by
  dsimp only
  set G : Matrix (Fin 2) (Fin 2) ℝ := !![2, 1; 0, 1]
  set G_inv : Matrix (Fin 2) (Fin 2) ℝ := !![1 / 2, -1 / 2; 0, 1]
  set u_gl : SpeakingFiber 2 := ⟨![1, 0]⟩
  set w_gl : ListeningFiber 2 := ⟨![1, 0]⟩
  set M : Matrix (Fin 2) (Fin 2) ℝ := !![1, 2; 0, 1]
  set M_indef : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 1, 0]
  set M_sym : Matrix (Fin 2) (Fin 2) ℝ := !![1, 1; 1, 1]
  set W_sharp : Fin 2 → ListeningFiber 1 := fun _ => ⟨![1]⟩
  set S_sharp : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W_sharp i) (W_sharp j)
  set W_indef2 : Fin 2 → ListeningFiber 1 := fun _ => ⟨![1 / Real.sqrt 2]⟩
  set S_indef2 : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W_indef2 i) (W_indef2 j)
  set W_jw1 : (Fin 1 ⊕ Fin 1) → ListeningFiber 1 := fun _ => ⟨![1 / Real.sqrt 2]⟩
  set S_jw1 : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℝ := fun p q => sameListeningScore (W_jw1 p) (W_jw1 q)
  have hGinv : G_inv * G = 1 := by
    ext i j; fin_cases i <;> fin_cases j
    · simp [G, G_inv, Matrix.mul_apply, Fin.sum_univ_two]
    · simp [G, G_inv, Matrix.mul_apply, Fin.sum_univ_two]; norm_num
    · simp [G, G_inv, Matrix.mul_apply, Fin.sum_univ_two]
    · simp [G, G_inv, Matrix.mul_apply, Fin.sum_univ_two]
  have hgl_ok := bipartite_gauge_fiber_typing_and_ema_separation.1.1 G G_inv hGinv u_gl w_gl
  have hgl_bad : dirScore (transportSpeaking G u_gl) ⟨G *ᵥ w_gl.val⟩ ≠ dirScore u_gl w_gl := by
    intro heq
    simp [dirScore, transportSpeaking, G, u_gl, w_gl, Matrix.mulVec, dotProduct, Fin.sum_univ_two] at heq
    norm_num at heq
  have hM_skew : frobSq (M - Mᵀ) = 8 := by
    simp [frobSq, M, Fin.sum_univ_two]; norm_num
  have huniv : ∀ (d' : ℕ) (W' : Fin 2 → ListeningFiber d'),
      let S : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W' i) (W' j)
      1 ≤ max |S 0 1 - M 0 1| |S 1 0 - M 1 0| ∧
      2 ≤ (S 0 1 - M 0 1) ^ 2 + (S 1 0 - M 1 0) ^ 2 ∧
      2 ≤ frobSq (S - M) := by
    intro d' W'
    have h := bipartite_gauge_fiber_typing_and_ema_separation.1.2.1 M W'
    have h01 := h.2.2.2.1 0 1
    have hlinf := h01.1
    have hsq := h01.2.2.2.1
    have hfrob := h.2.2.2.2.2.1
    have hM01 : M 0 1 = 2 := rfl
    have hM10 : M 1 0 = 0 := rfl
    have h1 : |M 0 1 - M 1 0| / 2 = 1 := by rw [hM01, hM10]; norm_num
    have h2 : (M 0 1 - M 1 0) ^ 2 / 2 = 2 := by rw [hM01, hM10]; norm_num
    rw [h1] at hlinf
    rw [h2] at hsq
    rw [hM_skew] at hfrob
    norm_num at hfrob
    exact ⟨hlinf, hsq, hfrob⟩
  have hS_val : ∀ i j : Fin 2, S_sharp i j = 1 := fun i j => by
    simp [S_sharp, sameListeningScore, W_sharp, dotProduct]
  have hatt1 : max |S_sharp 0 1 - M 0 1| |S_sharp 1 0 - M 1 0| = 1 := by
    simp [S_sharp, sameListeningScore, W_sharp, dotProduct, M]; norm_num
  have hatt2 : (S_sharp 0 1 - M 0 1) ^ 2 + (S_sharp 1 0 - M 1 0) ^ 2 = 2 := by
    simp [S_sharp, sameListeningScore, W_sharp, dotProduct, M]; norm_num
  have hatt3 : frobSq (S_sharp - M) = 2 := by
    simp [frobSq, Fin.sum_univ_two, hS_val, M]; norm_num
  have hMindef_sym : M_indefᵀ = M_indef := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [M_indef]
  have hne2_ex : Real.sqrt 2 ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (by norm_num))
  have hMindef_obs : ∀ (d' : ℕ) (W' : Fin 2 → ListeningFiber d'),
      let S : Matrix (Fin 2) (Fin 2) ℝ := fun i j => sameListeningScore (W' i) (W' j)
      1 ≤ frobSq (S - M_indef) ∧ S ≠ M_indef := by
    intro d' W'
    let v : Fin 2 → ℝ := ![1 / Real.sqrt 2, -1 / Real.sqrt 2]
    have hv_u : dotProduct v v = 1 := by
      simp only [v, dotProduct, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
      field_simp [hne2_ex]
      rw [Real.sq_sqrt (by norm_num)]
      ring
    have hv_q : dotProduct v (M_indef *ᵥ v) = -1 := by
      simp only [v, M_indef, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one]
      field_simp [hne2_ex]
      rw [Real.sq_sqrt (by norm_num)]
      ring
    have h := (bipartite_gauge_fiber_typing_and_ema_separation.1.2.1 M_indef W').2.2.2.2.2.2.2 v
      hv_u (by rw [hv_q]; norm_num)
    have h2 := h.2.1
    rw [hv_q] at h2
    norm_num at h2
    exact ⟨h2, h.2.2⟩
  have hhalf_sq : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = (2 : ℝ)⁻¹ := by
    rw [← mul_inv, Real.mul_self_sqrt (by norm_num)]
  have hMindef_att : frobSq (S_indef2 - M_indef) = 1 := by
    have hval : ∀ i j : Fin 2, S_indef2 i j = 1 / 2 := fun i j => by
      simp [S_indef2, sameListeningScore, W_indef2, dotProduct, hhalf_sq]
    simp [frobSq, Fin.sum_univ_two, hval, M_indef]; norm_num
  have hjw_obs : ∀ (d' : ℕ) (W' : (Fin 1 ⊕ Fin 1) → ListeningFiber d'),
      let S_jw : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℝ := fun p q => sameListeningScore (W' p) (W' q)
      1 ≤ ∑ p : Fin 1 ⊕ Fin 1, ∑ q : Fin 1 ⊕ Fin 1, ((S_jw - jordanWielandt (!![(1 : ℝ)])) p q) ^ 2 := by
    intro d' W'
    have h := bipartite_gauge_fiber_typing_and_ema_separation.1.2.2.1 (!![(1 : ℝ)]) W' 0 0 (by norm_num)
    have h1 : ((!![(1 : ℝ)]) 0 0) ^ 2 = 1 := by norm_num
    simpa [h1] using h.2.2.1
  have hjw_att : (∑ p : Fin 1 ⊕ Fin 1, ∑ q : Fin 1 ⊕ Fin 1,
      ((S_jw1 - jordanWielandt (!![(1 : ℝ)])) p q) ^ 2) = 1 := by
    have hval : ∀ p q : Fin 1 ⊕ Fin 1, S_jw1 p q = 1 / 2 := fun p q => by
      simp [S_jw1, sameListeningScore, W_jw1, dotProduct, hhalf_sq]
    simp [Fintype.sum_sum_type, hval, jordanWielandt]; norm_num
  obtain ⟨U, W, hUW, _⟩ := bipartite_gauge_fiber_typing_and_ema_separation.1.2.2.2.1 M
  have hM_eq : (fun i j => dirScore (U i) (W j)) = M := by ext i j; exact hUW i j
  have hjw := bipartite_gauge_fiber_typing_and_ema_separation.1.2.2.2.2 U W
  have hjw01 : jordanWielandt M (Sum.inl 0) (Sum.inr 1) = 2 := by
    have h01 := (hjw 0 1).1
    rw [← hM_eq]; rw [h01, hUW 0 1]; rfl
  have hjw10 : jordanWielandt M (Sum.inl 1) (Sum.inr 0) = 0 := by
    have h10 := (hjw 1 0).1
    rw [← hM_eq]; rw [h10, hUW 1 0]; rfl
  have hsym0 : frobSq (S_sharp - M_sym) = 0 := by
    simp [frobSq, Fin.sum_univ_two, hS_val, M_sym]
  exact ⟨hgl_ok, hgl_bad, huniv, hatt1, hatt2, hatt3, hMindef_sym, hMindef_obs, hMindef_att,
    hjw_obs, hjw_att, ⟨U, W, hUW, hjw01, hjw10, (hjw 0 1).2.2.2.2⟩, hsym0⟩

/-- Non-vacuity, sharpness, & falsifiability witness for **Theorem 1(b)**:
- Exercises `(b1.1)` exact bridges `emaRec = affineRec` and `emaRec = salienceBagState`;
- **Non-contractive negative-decay falsifiability (`ρ = -1`):** `emaRec (-1)` preserves cue norm `1` at
  every `L`, distinguishes `[(1, e₁), (1, e₂)] ≠ [(1, e₂), (1, e₁)]`, obeys `(b1.2)` cue-independence on
  `u₀ ≠ u₁`, AND at `α = 1 / 100` fires the signed criterion at `L = 1` purely from cue sign inversion
  (`-1 < 1/100` while cue magnitude is `100×` distractor) while cancelling the distractor identically at
  EVERY even length `L = 2 * k` (`⟨s_{2k}, e₁⟩ = 0 < 1 = ⟨s_{2k}, u₀⟩`);
- **Alignment & horizon sharpness at `L₀ = explicitDecayHorizon (1/2) (1/4) = 3`:**
  1. proves `explicitDecayHorizon (1/2) (1/4) = 3`, `explicitDecayHorizon (1/2) (1/3) = 2`, and
     `explicitDecayHorizon (1/2) (1/7) = 3` via exact minimality `(b1.4)`;
  2. instantiates the `(b1.4)` readout flip AT `L = L₀ = 3` with aligned `D = (1/4) • e₁`;
  3. proves alignment is needed AT `L = L₀ = 3`: orthogonal `D = (1/4) • e₂` (`euclidNorm D = 1/4 = δ`)
     produces NO flip (`0 < 1/8`);
  4. proves `L ≥ L₀` is needed: aligned `D = (1/4) • e₁` below horizon at `L = 1` produces NO flip (`1/4 < 1/2`);
  5. proves `⟨D, w_t⟩ ≤ 0` is needed AT `L = L₀ = 3`: `D = (1/4) • (e₀ + e₁)` (`⟨D, e₁⟩ = 1/4 = δ`)
     produces NO flip (`1/4 < 3/8`);
- **All `(b1.6)` regimes exercised:**
  - positive decay `ρ = 1/2, α = 1/4` (exact minimum `L₀ = 2`: `L = 1` keeps cue, `L = 2` flips);
  - zero decay `ρ = 0, α = 1/4` (`L = 1` flips);
  - negative contraction `ρ = -1/2, α = 1/4`: exact signed flips `∀ L, ⟨s_L, u₀⟩ < ⟨s_L, e₁⟩ ↔ Odd L ∨ 3 ≤ L`
    (`L = 1` flips via sign inversion, `L = 2` does NOT flip, all `L ≥ 3` flip), exact `emaRec` magnitude
    overtaking `∀ L, |⟨s_L, u₀⟩| < |⟨s_L, e₁⟩| ↔ 3 ≤ L` (with explicit `L = 2` failure `1/8 < 1/4` proving
    the necessary lower bound `explicitDecayHorizon (1/2) (1/3) = 2` is strictly loose while the sufficient
    horizon `explicitDecayHorizon (1/2) (1/7) = 3` is exact here);
- Decaying `emaRec (1 / 2)` distinguishes clause-only order while `emaRec 1` and equal-weight
  `salienceBagState` (whose weights `![1/4, 1/4]` at `ρ = 1/2` correspond to causal saliences
  `α = (1/2, 1/4)`) collapse it;
- Exercises `(b2)`: `0 < holonomyMatrixEnergy H`, non-identity trailing 3-step `SO(3)` filler WITH
  `dirScore` `1` vs `0` and strictly non-zero cue×order interaction contrasting `(b1.2)`, periodic
  interposed clause `interposedClause 1` (`length = 8`, `Q_mid = R_A * R_B ≠ 1`, outputs `-e₁ ⊥ -e₀`,
  gap `1`), **interposed cancellation falsifier** `cancelInterposedClause 1` (`length = 7`,
  `Q_cancel = R_B ^ 3 = R_B⁻¹ ≠ 1`, `Q_can_AB = R_A = Q_can_BA`, distance `0`, gap `0`), AND `SO(2)`
  abelianness `(b2.4)` witnessing `3 ≤ d` sharpness! -/
example :
    let e₀ : Fin 3 → ℝ := Pi.single 0 1
    let e₁ : Fin 3 → ℝ := Pi.single 1 1
    let e₂ : Fin 3 → ℝ := Pi.single 2 1
    let u₀ : SpeakingFiber 3 := ⟨e₀⟩
    let u₁ : SpeakingFiber 3 := ⟨e₁⟩
    let R_fill : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun b => if b then gaugeRot12 3 else gaugeRot01 3
    let l_fill : List Bool := [true, false, true]
    let Q_fill := foldR R_fill l_fill
    let Q_AB := Q_fill * (gaugeRot12 3 * gaugeRot01 3)
    let Q_BA := Q_fill * (gaugeRot01 3 * gaugeRot12 3)
    let Q_int_AB := foldR R_fill ([false] ++ interposedClause 1 ++ [true])
    let Q_int_BA := foldR R_fill ([true] ++ interposedClause 1 ++ [false])
    let Q_can_AB := foldR R_fill ([false] ++ cancelInterposedClause 1 ++ [true])
    let Q_can_BA := foldR R_fill ([true] ++ cancelInterposedClause 1 ++ [false])
    -- (b1.1) bridges exercised
    (emaRec (1 / 2) u₀ [((1 : ℝ), e₁), ((1 : ℝ), e₂)]
        = affineRec (fun _ => (1 / 2 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ))
            (fun p : ℝ × (Fin 3 → ℝ) => p.1 • p.2) u₀.val [((1 : ℝ), e₁), ((1 : ℝ), e₂)] ∧
      emaRec (1 / 2) u₀ [((1 : ℝ), e₁), ((1 : ℝ), e₂)]
        = salienceBagState (1 / 2) u₀
            (fun k : Fin ([((1 : ℝ), e₁), ((1 : ℝ), e₂)] : List (ℝ × (Fin 3 → ℝ))).length =>
              (1 / 2 : ℝ) ^ (2 - 1 - k.val) * (([((1 : ℝ), e₁), ((1 : ℝ), e₂)] : List (ℝ × (Fin 3 → ℝ)))[k]).1)
            (fun k : Fin ([((1 : ℝ), e₁), ((1 : ℝ), e₂)] : List (ℝ × (Fin 3 → ℝ))).length =>
              (([((1 : ℝ), e₁), ((1 : ℝ), e₂)] : List (ℝ × (Fin 3 → ℝ)))[k]).2)) ∧
    -- Non-contractive negative-decay falsifiability: ρ = -1 unit norm, order sensitivity, cue-independence, L = 1 sign inversion, & universal even-L cancellation
    (∀ L : ℕ, euclidNorm ((-1 : ℝ) ^ L • u₀.val) = 1) ∧
    emaRec (-1) u₀ [(1, e₁), (1, e₂)] ≠ emaRec (-1) u₀ [(1, e₂), (1, e₁)] ∧
    emaRec (-1) u₀ [(1, e₁), (1, e₂)] - emaRec (-1) u₀ [(1, e₂), (1, e₁)]
      = emaRec (-1) u₁ [(1, e₁), (1, e₂)] - emaRec (-1) u₁ [(1, e₂), (1, e₁)] ∧
    (dotProduct (emaRec (-1) u₀ (List.replicate 1 (1 / 100, e₁))) u₀.val
        < dotProduct (emaRec (-1) u₀ (List.replicate 1 (1 / 100, e₁))) e₁ ∧
      ∀ k : ℕ,
        dotProduct (emaRec (-1) u₀ (List.replicate (2 * k) (1 / 100, e₁))) e₁ = 0 ∧
        dotProduct (emaRec (-1) u₀ (List.replicate (2 * k) (1 / 100, e₁))) u₀.val = 1) ∧
    -- Exact explicitDecayHorizon values
    explicitDecayHorizon (1 / 2) (1 / 4) = 3 ∧
    explicitDecayHorizon (1 / 2) (1 / 3) = 2 ∧
    explicitDecayHorizon (1 / 2) (1 / 7) = 3 ∧
    -- Alignment & horizon sharpness AT L = L₀ = 3: aligned flips, while orthogonal norm-δ, below-horizon L = 1, and ⟨D, w_t⟩ > 0 do NOT flip
    dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₁, e₁, e₁]) e₀
      < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₁, e₁, e₁]) e₁ ∧
    (euclidNorm (∑ k : Fin 3, (![1 / 12, 1 / 12, 1 / 12] : Fin 3 → ℝ) k • (![e₂, e₂, e₂] : Fin 3 → Fin 3 → ℝ) k) = 1 / 4 ∧
      dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₂, e₂, e₂]) e₁
        < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₂, e₂, e₂]) e₀) ∧
    dotProduct (salienceBagState (1 / 2) u₀ ![1 / 4] ![e₁]) e₁
      < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 4] ![e₁]) e₀ ∧
    (dotProduct (∑ k : Fin 3, (![1 / 12, 1 / 12, 1 / 12] : Fin 3 → ℝ) k • (![e₀ + e₁, e₀ + e₁, e₀ + e₁] : Fin 3 → Fin 3 → ℝ) k) e₁ = 1 / 4 ∧
      dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₀ + e₁, e₀ + e₁, e₀ + e₁]) e₁
        < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₀ + e₁, e₀ + e₁, e₀ + e₁]) e₀) ∧
    -- (b1.6) positive decay (L = 1 keeps cue, L = 2 flips via explicit horizon = 2), ρ = 0, & negative contraction ρ = -1/2
    dotProduct (emaRec (1 / 2) u₀ (List.replicate 1 (1 / 4, e₁))) e₁
      < dotProduct (emaRec (1 / 2) u₀ (List.replicate 1 (1 / 4, e₁))) u₀.val ∧
    dotProduct (emaRec (1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) u₀.val
      < dotProduct (emaRec (1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) e₁ ∧
    dotProduct (emaRec 0 u₀ (List.replicate 1 (1 / 4, e₁))) u₀.val
      < dotProduct (emaRec 0 u₀ (List.replicate 1 (1 / 4, e₁))) e₁ ∧
    -- Negative contraction ρ = -1/2, α = 1/4: signed flips ↔ Odd L ∨ 3 ≤ L; magnitude overtaking ↔ 3 ≤ L (explicit L = 2 failure 1/8 < 1/4, necessary lower bound 2 ≤ L)
    ((∀ L : ℕ,
        dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val
            < dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁
          ↔ Odd L ∨ 3 ≤ L) ∧
      |dotProduct (emaRec (-1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) e₁|
        < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) u₀.val| ∧
      (∀ L : ℕ,
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val|
            < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁|
          ↔ 3 ≤ L) ∧
      (∀ L : ℕ,
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val|
            < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁| →
          2 ≤ L)) ∧
    -- Decaying emaRec (1/2) vs ρ = 1 & salienceBagState permutation invariance
    emaRec (1 / 2) u₀ [(1, e₁), (1, e₂)] ≠ emaRec (1 / 2) u₀ [(1, e₂), (1, e₁)] ∧
    emaRec 1 u₀ [(1, e₁), (1, e₂)] = emaRec 1 u₀ [(1, e₂), (1, e₁)] ∧
    salienceBagState (1 / 2) u₀ ![1 / 4, 1 / 4] (![e₁, e₂] ∘ Equiv.swap 0 1)
      = salienceBagState (1 / 2) u₀ ![1 / 4, 1 / 4] ![e₁, e₂] ∧
    -- (b2): holonomyMatrixEnergy > 0, trailing filler + non-zero cue×order contrast, periodic interposed, cancellation falsifier, & SO(2) sharpness
    0 < holonomyMatrixEnergy ((foldR R_fill [true, false])ᵀ * foldR R_fill [false, true]) ∧
    Q_fill ≠ 1 ∧
    dirScore (transportSpeaking Q_AB u₀) ⟨(transportSpeaking Q_AB u₀).val⟩ = 1 ∧
    dirScore (transportSpeaking Q_BA u₀) ⟨(transportSpeaking Q_AB u₀).val⟩ = 0 ∧
    ((transportSpeaking Q_AB u₀).val - (transportSpeaking Q_BA u₀).val)
      - ((transportSpeaking Q_AB ⟨0⟩).val - (transportSpeaking Q_BA ⟨0⟩).val) ≠ 0 ∧
    (interposedClause 1).length = 8 ∧
    foldR R_fill (interposedClause 1) = gaugeRot01 3 * gaugeRot12 3 ∧
    foldR R_fill (interposedClause 1) ≠ 1 ∧
    (transportSpeaking Q_int_AB u₀).val = -e₁ ∧
    (transportSpeaking Q_int_BA u₀).val = -e₀ ∧
    holonomyCurvatureEnergy (Q_int_BAᵀ * Q_int_AB) u₀.val = 1 ∧
    (cancelInterposedClause 1).length = 7 ∧
    foldR R_fill (cancelInterposedClause 1) = (gaugeRot12 3) ^ 3 ∧
    foldR R_fill (cancelInterposedClause 1) ≠ 1 ∧
    Q_can_AB = gaugeRot01 3 ∧
    Q_can_BA = gaugeRot01 3 ∧
    euclidNorm ((transportSpeaking Q_can_AB u₀).val - (transportSpeaking Q_can_BA u₀).val) = 0 ∧
    holonomyCurvatureEnergy (Q_can_BAᵀ * Q_can_AB) u₀.val = 0 ∧
    rot2D (Real.pi / 2) * rot2D (Real.pi / 3) = rot2D (Real.pi / 3) * rot2D (Real.pi / 2) := by
  dsimp only
  set e₀ : Fin 3 → ℝ := Pi.single 0 1
  set e₁ : Fin 3 → ℝ := Pi.single 1 1
  set e₂ : Fin 3 → ℝ := Pi.single 2 1
  set u₀ : SpeakingFiber 3 := ⟨e₀⟩
  set u₁ : SpeakingFiber 3 := ⟨e₁⟩
  set R_fill : Bool → Matrix (Fin 3) (Fin 3) ℝ := fun b => if b then gaugeRot12 3 else gaugeRot01 3
  set l_fill : List Bool := [true, false, true]
  have he0 : dotProduct e₀ e₀ = 1 := by simp [e₀, dotProduct, Pi.single_apply]
  have he1 : dotProduct e₁ e₁ = 1 := by simp [e₁, dotProduct, Pi.single_apply]
  have he2 : dotProduct e₂ e₂ = 1 := by simp [e₂, dotProduct, Pi.single_apply]
  have he0_norm : euclidNorm e₀ = 1 := by unfold euclidNorm; rw [he0, Real.sqrt_one]
  have he01 : dotProduct e₀ e₁ = 0 := by simp [e₀, e₁, dotProduct, Fin.sum_univ_three]
  have he02 : dotProduct e₀ e₂ = 0 := by simp [e₀, e₂, dotProduct, Fin.sum_univ_three]
  have he12 : dotProduct e₁ e₂ = 0 := by simp [e₁, e₂, dotProduct, Fin.sum_univ_three]
  -- (b1.1) bridges
  have hb11 := bipartite_gauge_fiber_typing_and_ema_separation.2.1.1 (1 / 2) u₀ [(1, e₁), (1, e₂)]
  -- Non-contractive negative-decay falsifiability (ρ = -1)
  have hneg1_norm : ∀ L : ℕ, euclidNorm ((-1 : ℝ) ^ L • u₀.val) = 1 := fun L => by
    rw [euclidNorm_smul, abs_pow, abs_neg, abs_one, one_pow, one_mul]; exact he0_norm
  have hneg1_ne : emaRec (-1) u₀ [(1, e₁), (1, e₂)] ≠ emaRec (-1) u₀ [(1, e₂), (1, e₁)] := by
    intro heq
    have h1 := congrFun heq 1
    simp [emaRec, u₀, e₀, e₁, e₂] at h1
    norm_num at h1
  have hneg1_ind : emaRec (-1) u₀ [(1, e₁), (1, e₂)] - emaRec (-1) u₀ [(1, e₂), (1, e₁)]
      = emaRec (-1) u₁ [(1, e₁), (1, e₂)] - emaRec (-1) u₁ [(1, e₂), (1, e₁)] :=
    bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.1 (-1) u₀ u₁ [(1, e₁), (1, e₂)]
      [(1, e₂), (1, e₁)] rfl
  have hneg1_rep := bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.2.2.2.2
    (-1) (1 / 100) u₀ e₁ (by norm_num) (by norm_num) he0 he1 he01
  have hneg1_oddeven :
      dotProduct (emaRec (-1) u₀ (List.replicate 1 (1 / 100, e₁))) u₀.val
        < dotProduct (emaRec (-1) u₀ (List.replicate 1 (1 / 100, e₁))) e₁ ∧
      ∀ k : ℕ,
        dotProduct (emaRec (-1) u₀ (List.replicate (2 * k) (1 / 100, e₁))) e₁ = 0 ∧
        dotProduct (emaRec (-1) u₀ (List.replicate (2 * k) (1 / 100, e₁))) u₀.val = 1 := by
    refine ⟨(hneg1_rep.1 1).2.mpr (by norm_num), fun k => ?_⟩
    have hpow2k : (-1 : ℝ) ^ (2 * k) = 1 := by rw [pow_mul]; norm_num
    rw [(hneg1_rep.1 (2 * k)).1, hpow2k]
    constructor
    · rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul]
      change 1 * dotProduct e₀ e₁ + (1 / 100) * (1 - 1) / (1 - -1) * dotProduct e₁ e₁ = 0
      rw [he01, he1]; norm_num
    · rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul,
        dotProduct_comm e₁ u₀.val]
      change 1 * dotProduct e₀ e₀ + (1 / 100) * (1 - 1) / (1 - -1) * dotProduct e₀ e₁ = 1
      rw [he0, he01]; norm_num
  -- Exact explicitDecayHorizon values via (b1.4) exact minimality
  have hb14 := (bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.2.2.1 (1 / 2) u₀
    (by norm_num) (by norm_num) he0_norm).2.2
  have hH3 : explicitDecayHorizon (1 / 2) (1 / 4) = 3 := by
    have hiff := (hb14 (1 / 4) (by norm_num)).1 (by norm_num)
    have hle3 : explicitDecayHorizon (1 / 2) (1 / 4) ≤ 3 := (hiff 3).mp (by norm_num)
    have hnot2 : ¬ explicitDecayHorizon (1 / 2) (1 / 4) ≤ 2 := fun h => by
      have := (hiff 2).mpr h; norm_num at this
    omega
  have hH2 : explicitDecayHorizon (1 / 2) (1 / 3) = 2 := by
    have hiff := (hb14 (1 / 3) (by norm_num)).1 (by norm_num)
    have hle2 : explicitDecayHorizon (1 / 2) (1 / 3) ≤ 2 := (hiff 2).mp (by norm_num)
    have hnot1 : ¬ explicitDecayHorizon (1 / 2) (1 / 3) ≤ 1 := fun h => by
      have := (hiff 1).mpr h; norm_num at this
    omega
  have hH7 : explicitDecayHorizon (1 / 2) (1 / 7) = 3 := by
    have hiff := (hb14 (1 / 7) (by norm_num)).1 (by norm_num)
    have hle3 : explicitDecayHorizon (1 / 2) (1 / 7) ≤ 3 := (hiff 3).mp (by norm_num)
    have hnot2 : ¬ explicitDecayHorizon (1 / 2) (1 / 7) ≤ 2 := fun h => by
      have := (hiff 2).mpr h; norm_num at this
    omega
  -- Alignment & horizon sharpness AT L = L₀ = 3
  have hsum3_eq : ∀ v : Fin 3 → ℝ,
      (∑ k : Fin 3, (![1 / 12, 1 / 12, 1 / 12] : Fin 3 → ℝ) k • (![v, v, v] : Fin 3 → Fin 3 → ℝ) k)
        = (1 / 4 : ℝ) • v := fun v => by
    ext i; simp [Fin.sum_univ_three]; ring
  have hb2_flip :
      dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₁, e₁, e₁]) e₀
        < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₁, e₁, e₁]) e₁ := by
    have h := ((hb14 (1 / 4) (by norm_num)).2 3 (by rw [hH3])).2.2
      ![1 / 12, 1 / 12, 1 / 12] ![e₁, e₁, e₁] ⟨e₀⟩ ⟨e₁⟩
    exact h (by simpa [dirScore, u₀] using he0) (by simpa [dirScore, u₀] using he01)
      (by rw [hsum3_eq e₁, smul_dotProduct, smul_eq_mul, dotProduct_comm, he01]; norm_num)
      (by rw [hsum3_eq e₁, smul_dotProduct, smul_eq_mul, he1]; norm_num)
  have hb2_orth_cex :
      euclidNorm (∑ k : Fin 3, (![1 / 12, 1 / 12, 1 / 12] : Fin 3 → ℝ) k • (![e₂, e₂, e₂] : Fin 3 → Fin 3 → ℝ) k) = 1 / 4 ∧
      dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₂, e₂, e₂]) e₁
        < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₂, e₂, e₂]) e₀ := by
    refine ⟨?_, ?_⟩
    · rw [hsum3_eq e₂, euclidNorm_smul, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 4)]
      have he2_norm : euclidNorm e₂ = 1 := by unfold euclidNorm; rw [he2, Real.sqrt_one]
      rw [he2_norm, mul_one]
    · unfold salienceBagState
      rw [hsum3_eq e₂, add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
        smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul]
      change (1 / 2 : ℝ) ^ 3 * dotProduct e₀ e₁ + (1 / 4) * dotProduct e₂ e₁
        < (1 / 2 : ℝ) ^ 3 * dotProduct e₀ e₀ + (1 / 4) * dotProduct e₂ e₀
      rw [he0, he01, dotProduct_comm e₂ e₁, dotProduct_comm e₂ e₀, he12, he02]; norm_num
  have hb2_below_cex :
      dotProduct (salienceBagState (1 / 2) u₀ ![1 / 4] ![e₁]) e₁
        < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 4] ![e₁]) e₀ := by
    unfold salienceBagState
    simp only [Fin.sum_univ_one, Matrix.cons_val_zero, pow_one, add_dotProduct, smul_dotProduct,
      smul_eq_mul, u₀]
    rw [he0, he1, he01, dotProduct_comm e₁ e₀, he01]; norm_num
  have hb2_poswt_cex :
      dotProduct (∑ k : Fin 3, (![1 / 12, 1 / 12, 1 / 12] : Fin 3 → ℝ) k • (![e₀ + e₁, e₀ + e₁, e₀ + e₁] : Fin 3 → Fin 3 → ℝ) k) e₁ = 1 / 4 ∧
      dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₀ + e₁, e₀ + e₁, e₀ + e₁]) e₁
        < dotProduct (salienceBagState (1 / 2) u₀ ![1 / 12, 1 / 12, 1 / 12] ![e₀ + e₁, e₀ + e₁, e₀ + e₁]) e₀ := by
    refine ⟨?_, ?_⟩
    · rw [hsum3_eq (e₀ + e₁), smul_dotProduct, smul_eq_mul, add_dotProduct, he01, he1]; norm_num
    · unfold salienceBagState
      rw [hsum3_eq (e₀ + e₁), add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
        smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        add_dotProduct, add_dotProduct]
      change (1 / 2 : ℝ) ^ 3 * dotProduct e₀ e₁ + (1 / 4) * (dotProduct e₀ e₁ + dotProduct e₁ e₁)
        < (1 / 2 : ℝ) ^ 3 * dotProduct e₀ e₀ + (1 / 4) * (dotProduct e₀ e₀ + dotProduct e₁ e₀)
      rw [he0, he1, he01, dotProduct_comm e₁ e₀, he01]; norm_num
  -- (b1.6) positive decay (using explicit horizon = 2), ρ = 0, & negative contraction ρ = -1/2
  have hrep := bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.2.2.2.2
    (1 / 2) (1 / 4) u₀ e₁ (by norm_num) (by norm_num) he0 he1 he01
  have hL1 : dotProduct (emaRec (1 / 2) u₀ (List.replicate 1 (1 / 4, e₁))) e₁
      < dotProduct (emaRec (1 / 2) u₀ (List.replicate 1 (1 / 4, e₁))) u₀.val := by
    rw [(hrep.1 1).1]
    rw [add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
      smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      dotProduct_comm e₁ u₀.val]
    change (1 / 2 : ℝ) ^ 1 * dotProduct e₀ e₁ + (1 / 4) * (1 - (1 / 2) ^ 1) / (1 - 1 / 2) * dotProduct e₁ e₁
      < (1 / 2 : ℝ) ^ 1 * dotProduct e₀ e₀ + (1 / 4) * (1 - (1 / 2) ^ 1) / (1 - 1 / 2) * dotProduct e₀ e₁
    rw [he0, he1, he01]; norm_num
  have hL2 : dotProduct (emaRec (1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) u₀.val
      < dotProduct (emaRec (1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) e₁ := by
    have h2 := hrep.2.1 (by norm_num) 2
    have hthr : (1 / 4 : ℝ) / (1 - 1 / 2 + 1 / 4) = 1 / 3 := by norm_num
    rw [hthr, hH2] at h2
    exact h2.mpr le_rfl
  have hrep0 := bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.2.2.2.2
    0 (1 / 4) u₀ e₁ (by norm_num) (by norm_num) he0 he1 he01
  have hL1_zero : dotProduct (emaRec 0 u₀ (List.replicate 1 (1 / 4, e₁))) u₀.val
      < dotProduct (emaRec 0 u₀ (List.replicate 1 (1 / 4, e₁))) e₁ :=
    hrep0.2.2.1 rfl 1 le_rfl
  have hrep_neg := bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.2.2.2.2
    (-1 / 2) (1 / 4) u₀ e₁ (by norm_num) (by norm_num) he0 he1 he01
  have hneg_half_quad :
      (∀ L : ℕ,
        dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val
            < dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁
          ↔ Odd L ∨ 3 ≤ L) ∧
      |dotProduct (emaRec (-1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) e₁|
        < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) u₀.val| ∧
      (∀ L : ℕ,
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val|
            < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁|
          ↔ 3 ≤ L) ∧
      (∀ L : ℕ,
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val|
            < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁| →
          2 ≤ L) := by
    have hneg := hrep_neg.2.2.2 (by norm_num) (by norm_num)
    have habs : |(-1 / 2 : ℝ)| = 1 / 2 := by norm_num
    have hthr7 : (1 / 4 : ℝ) / (1 - (-1 / 2) + 1 / 4) = 1 / 7 := by norm_num
    have hthr3 : (1 / 4 : ℝ) / (1 - 1 / 2 + 1 / 4) = 1 / 3 := by norm_num
    have hsgn : ∀ L : ℕ,
        dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val
            < dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁
          ↔ Odd L ∨ 3 ≤ L := fun L => by
      have h := hneg.1 L
      rw [habs, hthr7, hH7] at h
      exact h
    have hL2_fail :
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) e₁|
          < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate 2 (1 / 4, e₁))) u₀.val| := by
      rw [(hrep_neg.1 2).1, add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
        smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
        dotProduct_comm e₁ u₀.val]
      change |(-1 / 2 : ℝ) ^ 2 * dotProduct e₀ e₁ + (1 / 4) * (1 - (-1 / 2) ^ 2) / (1 - -1 / 2) * dotProduct e₁ e₁|
        < |(-1 / 2 : ℝ) ^ 2 * dotProduct e₀ e₀ + (1 / 4) * (1 - (-1 / 2) ^ 2) / (1 - -1 / 2) * dotProduct e₀ e₁|
      rw [he0, he1, he01]; norm_num
    have hmag_iff : ∀ L : ℕ,
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val|
            < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁|
          ↔ 3 ≤ L := fun L => by
      constructor
      · intro hmag
        by_contra hlt3
        have hLlt : L < 3 := by omega
        have hcrit := (hneg.2.1 L).mp hmag
        rw [habs] at hcrit
        interval_cases L <;> norm_num at hcrit
      · intro hge3
        have hsuf := hneg.2.2.1 L
        rw [habs, hthr7, hH7] at hsuf
        exact hsuf hge3
    have hnec2 : ∀ L : ℕ,
        |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) u₀.val|
            < |dotProduct (emaRec (-1 / 2) u₀ (List.replicate L (1 / 4, e₁))) e₁| →
          2 ≤ L := fun L hmag => by
      have h := hneg.2.2.2 L hmag
      rw [habs, hthr3, hH2] at h
      exact h
    exact ⟨hsgn, hL2_fail, hmag_iff, hnec2⟩
  have hdec_ne : emaRec (1 / 2) u₀ [(1, e₁), (1, e₂)] ≠ emaRec (1 / 2) u₀ [(1, e₂), (1, e₁)] := by
    intro heq
    have h1 := congrFun heq 1
    simp [emaRec, u₀, e₀, e₁, e₂] at h1
  have hema_perm : salienceBagState (1 / 2) u₀ ![1 / 4, 1 / 4] (![e₁, e₂] ∘ Equiv.swap 0 1)
      = salienceBagState (1 / 2) u₀ ![1 / 4, 1 / 4] ![e₁, e₂] :=
    bipartite_gauge_fiber_typing_and_ema_separation.2.1.2.2.2.2.1 (1 / 2) u₀ ![1 / 4, 1 / 4] ![e₁, e₂]
      (Equiv.swap 0 1) (fun k => by fin_cases k <;> simp)
  have hw3 := procrustes_gauge_transport_exact_optimality_and_noncommutativity.2.1 3 (by omega)
  have hRf : ∀ b : Bool, IsOrthogonal (R_fill b) := fun b => by
    cases b
    · exact hw3.1
    · exact hw3.2.2.1
  have hmat_pos : 0 < holonomyMatrixEnergy ((foldR R_fill [true, false])ᵀ * foldR R_fill [false, true]) := by
    have hb22 := bipartite_gauge_fiber_typing_and_ema_separation.2.2.2.1 R_fill false true u₀
      (hRf false) (hRf true)
    refine hb22.2.2.2.2.2.2.2.2.mpr ?_
    rw [hb22.1, hb22.2.1]
    intro heq
    have hmul_eq : gaugeRot12 3 * gaugeRot01 3 = gaugeRot01 3 * gaugeRot12 3 := by
      simpa [R_fill] using heq
    exact hw3.2.2.2.2.2.1 (congrArg (fun M => M *ᵥ e₀) hmul_eq)
  have hsep := bipartite_gauge_fiber_typing_and_ema_separation.2.2.2.2.1 3 (by omega)
    R_fill hRf l_fill 1 1 (1 / 2) 1 (by norm_num) (by norm_num) (by norm_num)
  rcases hsep with ⟨_, _, _, _, _, _, _, _, hdir_AB, hdir_BA, _, _, _, hcue_ne,
    hlen_int, hQmid_eq, hQmid_ne, _, _, hint_AB_vec, hint_BA_vec, _, _, _, _, hhol_int,
    hlen_can, hQcan_eq, _, _, hQcan_ne, hQcan_AB_eq, hQcan_BA_eq, _, hQcan_dist0, hhol_can,
    hema1_sep, _⟩
  have hQf_ne : foldR R_fill l_fill ≠ 1 := by
    intro heq
    have h00 := congrFun (congrFun heq 0) 0
    simp [foldR, relChainL, l_fill, R_fill, gaugeRot01, gaugeRot12, Matrix.mul_apply,
      Fin.sum_univ_three] at h00
  have hso2_comm := (bipartite_gauge_fiber_typing_and_ema_separation.2.2.2.2.2 (Real.pi / 2) (Real.pi / 3)).2.2
  exact ⟨hb11, hneg1_norm, hneg1_ne, hneg1_ind, hneg1_oddeven, hH3, hH2, hH7,
    hb2_flip, hb2_orth_cex, hb2_below_cex, hb2_poswt_cex,
    hL1, hL2, hL1_zero, hneg_half_quad, hdec_ne, hema1_sep, hema_perm,
    hmat_pos, hQf_ne, hdir_AB, hdir_BA, hcue_ne,
    by simpa using hlen_int, hQmid_eq, hQmid_ne, hint_AB_vec, hint_BA_vec, hhol_int,
    by simpa using hlen_can, hQcan_eq, hQcan_ne, hQcan_AB_eq, hQcan_BA_eq, hQcan_dist0, hhol_can,
    hso2_comm⟩

/-- Non-vacuity, sharpness, & falsifiability witness for **Theorem 2**:
- **Falsifiability (commuting non-zero single-subject sensitivity):** `blockSO2 1` with unit non-zero
  embeddings distinguishes `[opA, opB]` from `[opB, opA]` on a single subject (`≠`), yet on the 4-state
  XOR task EVERY affine readout obeys `≥ 1/2` (`ℓ∞`), `≥ 1` (`ℓ²`), BOTH hyperplane inseparability
  directions (`hinsep1`, `hinsep2`), AND general target bound (`y = (2, 0, 0, 2)` ⇒ `≥ 1`), while
  constant chance `w = 0, bias = 1/2` attains `1/2` and `1` with exact equality; exercises `(c1)`
  universally quantified zero-init equivalence on `A_so2`;
- **Rigid `O(D)` scope falsifiability:**
  1. `h₀ ≠ 0, Q x₁ ≠ Q x₂` 1D orthogonal collapse (`Q x₁ = 1, Q x₂ = -1, h₀ = 1, z x₁ = 1, z x₂ = 3`
     land on identical state `![2]`, proving `h₀ = 0 ∨ Q x₁ = Q x₂` in (b) is sharp!);
  2. Rigid `O(3)` fiber-alone recurrence (`roleFiberOp, roleFiberEmb`) solves all six XOR readouts with
     `0` error (escaping (b) because `roleFiberEmb .syn₁ = roleFiberEmb .syn₂`);
  3. Genuine rigid `O(5)` `affineRec` (`IsOrthogonal` on `Matrix (Fin 5) (Fin 5) ℝ`, reindexed from
     `1₂ ⊕ roleFiberOp` via `finSumFinEquiv`) keeps `syn₁, syn₂` at exact `euclidNorm` distance `24/25`
     across `[opA, opB]` YET matches ALL six XOR readouts (`1, 1, 0, 0, 0, 1`) via `affineReadout`
     (proving Theorem 2(b) is specifically a **state-level** synonym-contraction obstruction!);
- Exercises the full 5-token `Fin 2 × Fin 3` `Base × Fiber` witness (unit norms, base separation on
  BOTH `[opA, opB]` and `[opB, opA]`, `MotherPrimitive` gap `48/25` tied to `Δ_f`, exact `0`-error XOR). -/
example :
    let θ_fam : BundleRoleTok → Fin 1 → ℝ := fun t _ =>
      match t with | .opA => Real.pi / 2 | .opB => Real.pi | _ => 0
    let A_so2 : BundleRoleTok → Matrix (Fin (2 * 1)) (Fin (2 * 1)) ℝ := fun t => blockSO2 1 (θ_fam t)
    let z_so2 : BundleRoleTok → Fin (2 * 1) → ℝ := fun t =>
      match t with | .syn₁ => ![1, 0] | .subjB => ![0, 1] | .opA => ![1, 0] | _ => ![0, 1]
    let Q_rig : BundleRoleTok → Matrix (Fin 2) (Fin 2) ℝ := fun _ => rot2D (Real.pi / 2)
    let Q_1d : Bool → Matrix (Fin 1) (Fin 1) ℝ := fun b => if b then -1 else 1
    let z_1d : Bool → Fin 1 → ℝ := fun b => if b then ![3] else ![1]
    let e23 : Fin 2 ⊕ Fin 3 ≃ Fin 5 := finSumFinEquiv
    let Q_o5 : BundleRoleTok → Matrix (Fin 5) (Fin 5) ℝ := fun t =>
      Matrix.reindexAlgEquiv ℝ ℝ e23 (Matrix.fromBlocks (1 : Matrix (Fin 2) (Fin 2) ℝ) 0 0 (roleFiberOp t))
    let z_o5 : BundleRoleTok → Fin 5 → ℝ := fun t =>
      Sum.elim (roleBaseEmb t) (roleFiberEmb t) ∘ e23.symm
    let w_o5 : Fin 5 → ℝ := Sum.elim (0 : Fin 2 → ℝ) roleXorWeight ∘ e23.symm
    let hB := bundleAffineRec roleBaseOp roleBaseEmb roleFiberOp roleFiberEmb (0, 0)
    -- Commuting SO(2)^1: single-subject non-zero swap sensitivity + XOR floors, chance attainment (l_inf and l2), hinsep1/2, general Δ_int, & (c1) zero-init universality
    (∀ t : BundleRoleTok, euclidNorm (z_so2 t) = 1) ∧
    affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB] ≠ affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA] ∧
    (∀ x₁ x₂ : BundleRoleTok,
      (affineRec A_so2 z_so2 0 [x₁, .opA, .opB] - affineRec A_so2 z_so2 0 [x₁, .opB, .opA])
        - (affineRec A_so2 z_so2 0 [x₂, .opA, .opB] - affineRec A_so2 z_so2 0 [x₂, .opB, .opA]) = 0) ∧
    max (max |affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]) - 1|
             |affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]) - 0|)
        (max |affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB]) - 0|
             |affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]) - 1|) = 1 / 2 ∧
    (affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]) - 1) ^ 2
      + (affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]) - 0) ^ 2
      + (affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB]) - 0) ^ 2
      + (affineReadout (0 : Fin (2 * 1) → ℝ) (1 / 2) (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]) - 1) ^ 2 = 1 ∧
    (∀ (w : Fin (2 * 1) → ℝ) (bias : ℝ),
      let L := affineReadout w bias
      (1 / 2 : ℝ) ≤ max (max |L (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]) - 1|
                              |L (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]) - 0|)
                         (max |L (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB]) - 0|
                              |L (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]) - 1|) ∧
      (1 : ℝ) ≤ (L (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]) - 1) ^ 2
                + (L (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]) - 0) ^ 2
                + (L (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB]) - 0) ^ 2
                + (L (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]) - 1) ^ 2 ∧
      (1 : ℝ) ≤ max (max |L (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]) - 2|
                          |L (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]) - 0|)
                     (max |L (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB]) - 0|
                          |L (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]) - 2|) ∧
      ¬ (max (L (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]))
             (L (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB]))
         < min (L (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]))
               (L (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]))) ∧
      ¬ (max (L (affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]))
             (L (affineRec A_so2 z_so2 0 [.subjB, .opB, .opA]))
         < min (L (affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA]))
               (L (affineRec A_so2 z_so2 0 [.subjB, .opA, .opB])))) ∧
    -- Rigid O(2) state-level preservation (even at nonzero h₀ when Q x₁ = Q x₂)
    euclidNorm (affineRec Q_rig roleBaseEmb ![7, -3] [.syn₁, .opA, .opB]
      - affineRec Q_rig roleBaseEmb ![7, -3] [.syn₂, .opA, .opB]) = 24 / 25 ∧
    -- Orthogonal 1D collapse falsifiability when h₀ ≠ 0 and Q x₁ ≠ Q x₂
    ((∀ b : Bool, IsOrthogonal (Q_1d b)) ∧ z_1d false ≠ z_1d true ∧
      affineRec Q_1d z_1d ![1] [false] = affineRec Q_1d z_1d ![1] [true]) ∧
    -- Rigid O(3) fiber-alone recurrence solves all 6 XOR readouts (escaping (b) via identical fiber synonyms)
    ((∀ t : BundleRoleTok, IsOrthogonal (roleFiberOp t)) ∧ roleFiberEmb .syn₁ = roleFiberEmb .syn₂ ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]) = 1 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opA, .opB]) = 1 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA]) = 0 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opB, .opA]) = 0 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]) = 0 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]) = 1) ∧
    -- Genuine rigid O(5) affineRec on Fin 5 keeps exact state distance 24/25 yet matches ALL 6 XOR readouts
    ((∀ t : BundleRoleTok, IsOrthogonal (Q_o5 t)) ∧
      euclidNorm (affineRec Q_o5 z_o5 0 [.syn₁, .opA, .opB] - affineRec Q_o5 z_o5 0 [.syn₂, .opA, .opB]) = 24 / 25 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₁, .opA, .opB]) = 1 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₂, .opA, .opB]) = 1 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₁, .opB, .opA]) = 0 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₂, .opB, .opA]) = 0 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.subjB, .opA, .opB]) = 0 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.subjB, .opB, .opA]) = 1) ∧
    -- Product Base × Fiber 5-token witness (base separation on BOTH orders + gap 48/25 tied to Δ_f + exact XOR)
    (∀ t : BundleRoleTok, prodNorm (roleBaseEmb t, roleFiberEmb t) = 1) ∧
    hB [.syn₁, .opA, .opB] = hB [.syn₂, .opA, .opB] ∧
    (hB [.syn₁, .opA, .opB]).1 ≠ (hB [.subjB, .opA, .opB]).1 ∧
    (hB [.syn₁, .opB, .opA]).1 ≠ (hB [.subjB, .opB, .opA]).1 ∧
    holonomyCurvatureEnergy
      ((roleFiberOp .opA * roleFiberOp .opB)ᵀ * (roleFiberOp .opB * roleFiberOp .opA))
      (roleFiberEmb .syn₁ - roleFiberEmb .subjB)
      = (1 / 2 : ℝ) * dotProduct
          (((hB [.syn₁, .opA, .opB]).2 - (hB [.syn₁, .opB, .opA]).2)
            - ((hB [.subjB, .opA, .opB]).2 - (hB [.subjB, .opB, .opA]).2))
          (((hB [.syn₁, .opA, .opB]).2 - (hB [.syn₁, .opB, .opA]).2)
            - ((hB [.subjB, .opA, .opB]).2 - (hB [.subjB, .opB, .opA]).2)) ∧
    holonomyCurvatureEnergy
      ((roleFiberOp .opA * roleFiberOp .opB)ᵀ * (roleFiberOp .opB * roleFiberOp .opA))
      (roleFiberEmb .syn₁ - roleFiberEmb .subjB) = 48 / 25 ∧
    affineReadout roleXorWeight roleXorBias (hB [.syn₁, .opA, .opB]).2 = 1 ∧
    affineReadout roleXorWeight roleXorBias (hB [.syn₁, .opB, .opA]).2 = 0 ∧
    affineReadout roleXorWeight roleXorBias (hB [.subjB, .opA, .opB]).2 = 0 ∧
    affineReadout roleXorWeight roleXorBias (hB [.subjB, .opB, .opA]).2 = 1 := by
  dsimp only
  set θ_fam : BundleRoleTok → Fin 1 → ℝ := fun t _ =>
    match t with | .opA => Real.pi / 2 | .opB => Real.pi | _ => 0
  set A_so2 : BundleRoleTok → Matrix (Fin (2 * 1)) (Fin (2 * 1)) ℝ := fun t => blockSO2 1 (θ_fam t)
  set z_so2 : BundleRoleTok → Fin (2 * 1) → ℝ := fun t =>
    match t with | .syn₁ => ![1, 0] | .subjB => ![0, 1] | .opA => ![1, 0] | _ => ![0, 1]
  set Q_rig : BundleRoleTok → Matrix (Fin 2) (Fin 2) ℝ := fun _ => rot2D (Real.pi / 2)
  set Q_1d : Bool → Matrix (Fin 1) (Fin 1) ℝ := fun b => if b then -1 else 1
  set z_1d : Bool → Fin 1 → ℝ := fun b => if b then ![3] else ![1]
  set e23 : Fin 2 ⊕ Fin 3 ≃ Fin 5 := finSumFinEquiv
  set Q_o5 : BundleRoleTok → Matrix (Fin 5) (Fin 5) ℝ := fun t =>
    Matrix.reindexAlgEquiv ℝ ℝ e23 (Matrix.fromBlocks (1 : Matrix (Fin 2) (Fin 2) ℝ) 0 0 (roleFiberOp t))
  set z_o5 : BundleRoleTok → Fin 5 → ℝ := fun t =>
    Sum.elim (roleBaseEmb t) (roleFiberEmb t) ∘ e23.symm
  set w_o5 : Fin 5 → ℝ := Sum.elim (0 : Fin 2 → ℝ) roleXorWeight ∘ e23.symm
  have hz_unit : ∀ t : BundleRoleTok, euclidNorm (z_so2 t) = 1 := by
    intro t
    cases t <;> simp [z_so2, euclidNorm, dotProduct, Fin.sum_univ_two]
  have hcomm_so2 : A_so2 .opA * A_so2 .opB = A_so2 .opB * A_so2 .opA :=
    (nondegenerate_nonzero_token_fiber_bundle_separation.1.2.2.1 1 (θ_fam .opA) (θ_fam .opB)).2.2
  have hsingle_ne : affineRec A_so2 z_so2 0 [.syn₁, .opA, .opB]
      ≠ affineRec A_so2 z_so2 0 [.syn₁, .opB, .opA] := by
    have hA : A_so2 .opA = rot2D (Real.pi / 2) := blockSO2_one_eq (θ_fam .opA)
    have hB : A_so2 .opB = rot2D Real.pi := blockSO2_one_eq (θ_fam .opB)
    intro heq
    have h0 := congrFun heq (0 : Fin 2)
    simp only [affineRec, List.foldl_cons, List.foldl_nil, Matrix.mulVec_zero, zero_add,
      hA, hB, z_so2] at h0
    change ((rot2D Real.pi *ᵥ (rot2D (Real.pi / 2) *ᵥ (![1, 0] : Fin 2 → ℝ) + ![1, 0]) + ![0, 1]) : Fin 2 → ℝ) 0
      = ((rot2D (Real.pi / 2) *ᵥ (rot2D Real.pi *ᵥ (![1, 0] : Fin 2 → ℝ) + ![0, 1]) + ![1, 0]) : Fin 2 → ℝ) 0 at h0
    simp only [rot2D_mulVec, Pi.add_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
      Real.cos_pi_div_two, Real.sin_pi_div_two, Real.cos_pi, Real.sin_pi] at h0
    norm_num at h0
  have hc1_univ : ∀ x₁ x₂ : BundleRoleTok,
      (affineRec A_so2 z_so2 0 [x₁, .opA, .opB] - affineRec A_so2 z_so2 0 [x₁, .opB, .opA])
        - (affineRec A_so2 z_so2 0 [x₂, .opA, .opB] - affineRec A_so2 z_so2 0 [x₂, .opB, .opA]) = 0 :=
    (nondegenerate_nonzero_token_fiber_bundle_separation.2.2.1 A_so2 z_so2 .opA .opB).2.mpr
      (fun x₁ x₂ => by rw [sub_eq_zero.mpr hcomm_so2.symm, Matrix.zero_mulVec])
  have hxor_fail := (nondegenerate_nonzero_token_fiber_bundle_separation.1.2.1 A_so2 z_so2 .opA .opB
    hcomm_so2).2 .syn₁ .subjB 0
  have hchance_att := hxor_fail.2.2.1
  have hchance_l2 := hxor_fail.2.2.2.1
  have hQ_orth : ∀ t ∈ ([.opA, .opB] : List BundleRoleTok), IsOrthogonal (Q_rig t) := fun _ _ =>
    (rot2D_isOrthogonal_and_det (Real.pi / 2)).1
  have hrig := (nondegenerate_nonzero_token_fiber_bundle_separation.2.1 Q_rig roleBaseEmb ![7, -3]
    .syn₁ .syn₂ [.opA, .opB] hQ_orth (Or.inr rfl)).2.1
  have hsyn_base : euclidNorm (roleBaseEmb .syn₁ - roleBaseEmb .syn₂) = 24 / 25 := by
    unfold euclidNorm
    have hdot : dotProduct (roleBaseEmb .syn₁ - roleBaseEmb .syn₂)
        (roleBaseEmb .syn₁ - roleBaseEmb .syn₂) = (24 / 25 : ℝ) ^ 2 := by
      simp [roleBaseEmb, dotProduct, Fin.sum_univ_two]; norm_num
    rw [hdot, Real.sqrt_sq (by norm_num)]
  rw [hsyn_base] at hrig
  -- Orthogonal 1D collapse counterexample (h₀ ≠ 0, Q x₁ ≠ Q x₂)
  have h1d_cex : (∀ b : Bool, IsOrthogonal (Q_1d b)) ∧ z_1d false ≠ z_1d true ∧
      affineRec Q_1d z_1d ![1] [false] = affineRec Q_1d z_1d ![1] [true] := by
    refine ⟨fun b => by cases b <;> simp [Q_1d, isOrthogonal_iff_transpose_mul_self], ?_, ?_⟩
    · intro h; have := congrFun h 0; simp [z_1d] at this
    · ext i; fin_cases i
      simp [affineRec, Q_1d, z_1d, Matrix.neg_mulVec]
      norm_num
  -- Rigid O(3) fiber-alone & genuine Fin 5 rigid O(5) affineRec counterexamples
  have hbf := nondegenerate_nonzero_token_fiber_bundle_separation.2.2.2.2
  have ho3_cex : (∀ t : BundleRoleTok, IsOrthogonal (roleFiberOp t)) ∧
      roleFiberEmb .syn₁ = roleFiberEmb .syn₂ ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opA, .opB]) = 1 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opA, .opB]) = 1 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₁, .opB, .opA]) = 0 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.syn₂, .opB, .opA]) = 0 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opA, .opB]) = 0 ∧
      affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 [.subjB, .opB, .opA]) = 1 :=
    ⟨fun t => (hbf.2.2.2.2.1 t).1, rfl,
      hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
      hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
      hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
      hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
      hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
      hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1⟩
  have ho5_cex : (∀ t : BundleRoleTok, IsOrthogonal (Q_o5 t)) ∧
      euclidNorm (affineRec Q_o5 z_o5 0 [.syn₁, .opA, .opB] - affineRec Q_o5 z_o5 0 [.syn₂, .opA, .opB]) = 24 / 25 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₁, .opA, .opB]) = 1 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₂, .opA, .opB]) = 1 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₁, .opB, .opA]) = 0 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.syn₂, .opB, .opA]) = 0 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.subjB, .opA, .opB]) = 0 ∧
      affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 [.subjB, .opB, .opA]) = 1 := by
    let e_alg := Matrix.reindexAlgEquiv ℝ ℝ e23
    have ht_alg : ∀ A : Matrix (Fin 2 ⊕ Fin 3) (Fin 2 ⊕ Fin 3) ℝ, (e_alg A)ᵀ = e_alg Aᵀ := fun A => by
      ext i j; simp [e_alg, Matrix.reindexAlgEquiv_apply, Matrix.reindex_apply, Matrix.submatrix_apply]
    have ho5_orth : ∀ t : BundleRoleTok, IsOrthogonal (Q_o5 t) := fun t => by
      rw [isOrthogonal_iff_transpose_mul_self]
      change (e_alg (Matrix.fromBlocks 1 0 0 (roleFiberOp t)))ᵀ
        * e_alg (Matrix.fromBlocks 1 0 0 (roleFiberOp t)) = 1
      rw [ht_alg, ← map_mul, Matrix.fromBlocks_transpose, Matrix.fromBlocks_multiply]
      simp [(hbf.2.2.2.2.1 t).1.1, Matrix.fromBlocks_one]
    have hdot_e23 : ∀ u v : (Fin 2 ⊕ Fin 3) → ℝ,
        dotProduct (u ∘ e23.symm) (v ∘ e23.symm) = dotProduct u v := fun u v => by
      unfold dotProduct
      exact Fintype.sum_equiv e23.symm (fun i => u (e23.symm i) * v (e23.symm i))
        (fun p => u p * v p) (fun _ => rfl)
    have hmul_e23 : ∀ (M : Matrix (Fin 2 ⊕ Fin 3) (Fin 2 ⊕ Fin 3) ℝ) (v : (Fin 2 ⊕ Fin 3) → ℝ),
        (e_alg M) *ᵥ (v ∘ e23.symm) = (M *ᵥ v) ∘ e23.symm := fun M v => by
      ext i
      simp only [Matrix.mulVec, Function.comp_apply, e_alg, Matrix.reindexAlgEquiv_apply,
        Matrix.reindex_apply, Matrix.submatrix_apply, dotProduct]
      exact Fintype.sum_equiv e23.symm
        (fun j => M (e23.symm i) (e23.symm j) * v (e23.symm j))
        (fun p => M (e23.symm i) p * v p) (fun _ => rfl)
    have ho5_split : ∀ w : List BundleRoleTok,
        affineRec Q_o5 z_o5 0 w
          = Sum.elim (affineRec (fun _ => 1) roleBaseEmb 0 w) (affineRec roleFiberOp roleFiberEmb 0 w) ∘ e23.symm := by
      have haux : ∀ (l : List BundleRoleTok) (b : Fin 2 → ℝ) (f : Fin 3 → ℝ),
          affineRec Q_o5 z_o5 (Sum.elim b f ∘ e23.symm) l
            = Sum.elim (affineRec (fun _ => 1) roleBaseEmb b l) (affineRec roleFiberOp roleFiberEmb f l) ∘ e23.symm := by
        intro l
        induction l with
        | nil => intro b f; rfl
        | cons t rest ih =>
          intro b f
          simp only [affineRec, List.foldl_cons]
          have hstep : Q_o5 t *ᵥ (Sum.elim b f ∘ e23.symm) + z_o5 t
              = Sum.elim ((1 : Matrix (Fin 2) (Fin 2) ℝ) *ᵥ b + roleBaseEmb t)
                  (roleFiberOp t *ᵥ f + roleFiberEmb t) ∘ e23.symm := by
            change (e_alg (Matrix.fromBlocks 1 0 0 (roleFiberOp t))) *ᵥ (Sum.elim b f ∘ e23.symm)
              + (Sum.elim (roleBaseEmb t) (roleFiberEmb t) ∘ e23.symm) = _
            rw [hmul_e23]
            ext i
            simp only [Pi.add_apply, Function.comp_apply]
            rcases h : e23.symm i with j | k
            · simp [Matrix.fromBlocks_mulVec]
            · simp [Matrix.fromBlocks_mulVec]
          rw [hstep]
          exact ih _ _
      intro w
      have h0 : (0 : Fin 5 → ℝ) = Sum.elim (0 : Fin 2 → ℝ) (0 : Fin 3 → ℝ) ∘ e23.symm := by
        ext i; simp only [Pi.zero_apply, Function.comp_apply]
        rcases e23.symm i with j | k <;> rfl
      rw [h0]
      exact haux w 0 0
    have ho5_read : ∀ w : List BundleRoleTok,
        affineReadout w_o5 roleXorBias (affineRec Q_o5 z_o5 0 w)
          = affineReadout roleXorWeight roleXorBias (affineRec roleFiberOp roleFiberEmb 0 w) := by
      intro w
      unfold affineReadout
      rw [ho5_split w]
      change dotProduct (Sum.elim (0 : Fin 2 → ℝ) roleXorWeight ∘ e23.symm) _ + roleXorBias = _
      rw [hdot_e23]
      simp [dotProduct, Fintype.sum_sum_type]
    have ho5_dist : euclidNorm (affineRec Q_o5 z_o5 0 [.syn₁, .opA, .opB]
        - affineRec Q_o5 z_o5 0 [.syn₂, .opA, .opB]) = 24 / 25 := by
      have hpres := (nondegenerate_nonzero_token_fiber_bundle_separation.2.1 Q_o5 z_o5 0
        .syn₁ .syn₂ [.opA, .opB] (fun t _ => ho5_orth t) (Or.inl rfl)).2.1
      rw [hpres]
      unfold euclidNorm
      have hsub : z_o5 .syn₁ - z_o5 .syn₂
          = (Sum.elim (roleBaseEmb .syn₁) (roleFiberEmb .syn₁)
              - Sum.elim (roleBaseEmb .syn₂) (roleFiberEmb .syn₂)) ∘ e23.symm := rfl
      rw [hsub, hdot_e23]
      have hdot : dotProduct
          (Sum.elim (roleBaseEmb .syn₁) (roleFiberEmb .syn₁)
            - Sum.elim (roleBaseEmb .syn₂) (roleFiberEmb .syn₂))
          (Sum.elim (roleBaseEmb .syn₁) (roleFiberEmb .syn₁)
            - Sum.elim (roleBaseEmb .syn₂) (roleFiberEmb .syn₂))
          = (24 / 25 : ℝ) ^ 2 := by
        simp [dotProduct, Fintype.sum_sum_type, roleBaseEmb, roleFiberEmb, Fin.sum_univ_two]
        norm_num
      rw [hdot, Real.sqrt_sq (by norm_num)]
    refine ⟨ho5_orth, ho5_dist, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [ho5_read]; exact hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
    · rw [ho5_read]; exact hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
    · rw [ho5_read]; exact hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
    · rw [ho5_read]; exact hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
    · rw [ho5_read]; exact hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
    · rw [ho5_read]; exact hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
  refine ⟨hz_unit, hsingle_ne, hc1_univ, hchance_att, hchance_l2, fun w bias => ?_, hrig, h1d_cex,
    ho3_cex, ho5_cex,
    fun t => (hbf.1 t).1,
    hbf.2.2.2.2.2.2.2.1, hbf.2.2.2.2.2.2.2.2.2.2.1, hbf.2.2.2.2.2.2.2.2.2.2.2.1,
    hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
    hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
    hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
    hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
    hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
    hbf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1⟩
  have hwb := hxor_fail.2.2.2.2 w bias
  have hgen2 := (hwb.2.1 2 0 0 2).1
  have hone : |(2 + 2 : ℝ) - (0 + 0)| / 4 = 1 := by norm_num
  rw [hone] at hgen2
  exact ⟨hwb.2.2.1, hwb.2.2.2.1, hgen2, hwb.2.2.2.2.1, hwb.2.2.2.2.2⟩

end NonVacuityExamples

/-! ============================================================================
    SECTION 5 — REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_bipartite_gauge_fiber_typing_and_ema_separation : NodeMeta :=
  { decl := ``bipartite_gauge_fiber_typing_and_ema_separation, rung := 0, kind := .proven,
    root := .rooted,
    title := "BIPARTITE DUAL-FIBER COVARIANCE, SYMMETRIC/PSD GRAM OBSTRUCTION, AND EMA VS ASSOCIATIVE R_SUPER FOLDING - GL(d) dual invariance, PSD/Jordan-Wielandt Gram lower bounds, EMA cue-order blindness and explicit decay horizons, and SO(d) associative folding with MotherPrimitive plaquette gap",
    paper := "BipartiteFiberFoldingVsEMA.lean; MotherPrimitive.lean; PlatonicProcrustes.lean; SemanticManifoldBridge.lean; ChiralStrategyAndGaugeComposition.lean; FiberBundleCurvatureAndScaling.lean; SpectralRankAndDirectedLatentGeometry.lean" }

def node_nondegenerate_nonzero_token_fiber_bundle_separation : NodeMeta :=
  { decl := ``nondegenerate_nonzero_token_fiber_bundle_separation, rung := 0, kind := .proven,
    root := .rooted,
    title := "NON-DEGENERATE BASE x FIBER SEPARATION VS COMMUTING RECURRENCES AND STATE-LEVEL RIGID O(D) CONTRACTION - affine-recurrence swap decomposition for all z, commuting XOR minimax floors and hyperplane inseparability, state-level O(D) synonym preservation, and a unit-norm Fin 2 x Fin 3 witness with MotherPrimitive gap 48/25",
    paper := "BipartiteFiberFoldingVsEMA.lean; MotherPrimitive.lean; PlatonicProcrustes.lean; SemanticManifoldBridge.lean; ChiralStrategyAndGaugeComposition.lean; FiberBundleCurvatureAndScaling.lean" }

end Foundation.Rung0.BipartiteFiberFoldingVsEMA
