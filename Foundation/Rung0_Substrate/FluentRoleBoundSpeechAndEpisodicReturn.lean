/-
Rung 0 (substrate) — CLAUSE-PHASED ORTHOGONAL ROLE-BINDING & ANAPHORIC PAULI CONSERVATION,
SYNTAX-CONFIDENCE-GATED MIXTURE & DISTRIBUTIONAL CLASS SUPPORT-INTERSECTION ESCAPE,
NON-LOCAL EPISODIC RETURN VS. EMA COLLAPSE & CACHE PENALTY, AND NON-TAUTOLOGICAL
ALL-OSCILLATOR RUNNER-UP CONTRAST & QUIET-BATH INVARIANCE ON `S³ ⊂ ℍ`
(Wave 21 formalization motivated by the Stage S7 `d438` walls on fluent role-bound speech,
anaphoric entity conservation, syntax-vs-mind arbitration, distractor-separated episodic return,
and `M = 10,240` quiet-bath halting contrast).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted object reached directly by ALL 4 theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`clause_role_binding_swap_separation_and_anaphoric_pauli`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(d)`: exact global continuous-time
    constant-drive `S³ ⊂ ℍ` Lohe ODE `HasDerivAt q (loheRHS (q t) (-D_p)) t` under clause-phased
    role-bound quaternion drive `D_p = clausePhaseDrive K z_S z_R z_O p` (`p : Fin 3`) paired with
    flat-ambient bilinear `Foundation.Rung0.motherEnergy` representation `quatBondEnergy (q t) D_p`
    dissipating at exact rate `-‖loheRHS (q t) (-D_p)‖² < 0`, contrasting exact Subject↔Object
    attractor & initial `loheRHS` torque separation against identically zero `loheRHS` torque
    difference for symmetric `flatBag`).
  - Theorem 2 (`confidence_gated_poe_fluency_and_class_support_escape`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)`: exact global continuous-time
    two-oscillator competition ODE on the positive abelian `S¹` slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`,
    `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ` with drives literally
    given by `linearMix p_syn p_mind α`, paired with flat-ambient bilinear `Foundation.Rung0.motherEnergy`
    representation `twoOscMotherEnergy g1 g2 (q t)` dissipating at `-‖loheRHS‖² < 0`).
  - Theorem 3 (`episodic_return_vs_ema_and_cache_separation`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)`: exact continuous-time joint
    `(outer episodic vault slot, inner S³ ⊂ ℍ Lohe fiber)` ODE
    `HasDerivAt (jointCommitFiberCurve u_A p₀ s) (concatVec 0 (quatVec (loheRHS ...))) τ`
    holding `outerProj ≡ u_A` and `geomContextProb` identically constant while driving active
    unit-norm inner `loheRHS` dynamics, paired with flat-ambient bilinear `Foundation.Rung0.motherEnergy`
    representations `outerProbeEnergy`, `geomContextEnergy`, and `quatBondEnergy`).
  - Theorem 4 (`runner_up_contrast_halting_and_bath_invariance`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)`: exact global continuous-time
    winner-vs-runner-up competition ODE `twoOscAmpQuat r1 r2 c₁ c₂` governed by
    `loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))` and `twoOscMotherEnergy c₁ c₂ (q t)`,
    proving exact closed-form `runnerUpContrast = 1 - (r2 / r1) * exp(-(c₁ - c₂) * τ)` and
    exact `Θ(1 / Δ)` adaptive halting time `contrastHaltTime` identically invariant to appending
    any `K : ℕ` quiet bath oscillators `≤ (q τ).imI`).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed:**
  - Module 31 (`OrthogonalTensorBindingPoEAndConvexEM`): `tensorBind`, `isOrthonormal`,
    `vecNormSq`, `poeUnnorm`, `poeZ`, `poeNorm`, `orthogonal_tensor_binding_and_crosstalk_geometry`,
    and `boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening`.
  - Wave 15 (`CacheBurstinessPortalAndLoopClosure`): `IsProbDist`, `IsPosProbDist`, `cacheMix`,
    `geomContextEnergy`, `geomPartition`, `geomContextProb`,
    `unigram_cache_vs_geometric_context_separation`.
  - Wave 16-B (`DynamicContextRoutingAndGoldilocksMix`): `linearMix`, `gibbsFlipBeta`,
    `mahalanobis_goldilocks_kappa_and_mixture_top1_preservation`.
  - Wave 17 (`SelfAlienationAndSymmetricHoardingLaw`): `emaSingleSlot`, `commitBlockOp`,
    `iterBlockOp`, `outerProj`, `innerProj`, `outerProbeEnergy`, `jointCommitFiberCurve`,
    `quatVec`, `innerQuat`, `vecToQuat`,
    `subspace_factored_commit_slot_retention_and_filler_invariance`.
  - Wave 19 (`RestingRingWinnerTakeAllAndRivalCancellation`): `quatCoords`, `qBasis`,
    `quatBondEnergy`, `twoOscMotherEnergy`, `twoOscAmpPartition`, `twoOscAmp1`, `twoOscAmp2`,
    `twoOscAmpQuat`, `loheDenom`, `loheUCoeff`,
    `resting_ring_wta_fidelity_and_ratio_upset_elimination`.
  - `ThermalReading`: `power`, `share`, `share_le_of`, `share_bound_tendsto_zero`, `floorRead`,
    `floor_share_one`.
  - `ZeroNNFrontierTheorems` (`ZeroNNFrontier.frobSq`), `BridgeLohe` (`loheRHS`,
    `loheRHS_eq_neg_tangentProj`), `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`, `oscContQuat`,
    `IsPosProb`), `ContinuousCurveFiberSymbolicTransport` (`concatVec`), and `MotherPrimitive`.

WHAT THIS MODULE PROVES (4 kernel-checked Rung-0 `NodeMeta` theorems; all 4 genuinely `.rooted`
onto `Foundation.Rung0.loheRHS` with flat-ambient bilinear `Foundation.Rung0.motherEnergy`
representations; zero `sorry`, zero custom axioms, zero existential witness erasure):

1. **Clause-Phased Orthogonal Role-Binding, Subject↔Object Swap Separation, & Role-Selective
   Anaphoric Pauli Conservation (`clause_role_binding_swap_separation_and_anaphoric_pauli`,
   `.rooted` via `Foundation.Rung0.loheRHS` + `MotherPrimitive` `quatBondEnergy`):**
   - **(a) Flat Bag-of-Words Swap Blindness & Weight-Asymmetry Converse:**
     For `flatBag w_S w_R w_O z_S z_R z_O = w_S • z_S + w_R • z_R + w_O • z_O`:
     whenever `w_S = w_O`, swapping Subject and Object `(z_S, z_R, z_O) ↔ (z_O, z_R, z_S)` yields
     identically zero representation difference (`flatBag ... z_S z_R z_O = flatBag ... z_O z_R z_S`),
     zero squared Euclidean distance, and identically zero linear readout separation
     `⟨h, flatBag_SRO⟩ - ⟨h, flatBag_ORS⟩ = 0` for EVERY linear decoder `h : Fin D → ℝ`, even when
     `z_S ≠ z_O`. Conversely, `flatBag_SRO - flatBag_ORS = (w_S - w_O) • (z_S - z_O)`, so swap
     blindness holds iff `w_S = w_O ∨ z_S = z_O`.
   - **(b) Clause-Phased Orthogonal Role Tensor Binding (`clauseBind K z_S z_R z_O = tensorBind K ![z_S, z_R, z_O]`):**
     Consuming Module 31 (`orthogonal_tensor_binding_and_crosstalk_geometry`), under any orthonormal
     role key family `K : Fin 3 → Fin D → ℝ`, clocking readout to clause phase `p : Fin 3` recovers
     exact role vectors `z_S, z_R, z_O` with zero interference, exact Subject-phase swap difference
     `z_S - z_O` with squared separation `vecNormSq (z_S - z_O)` (strictly `> 0 ↔ z_S ≠ z_O`),
     exact zero Relation-phase crosstalk `(T_SRO - T_ORS) *ᵥ (K 1) = 0`, exact Object-phase swap
     difference `z_O - z_S` with squared separation `vecNormSq (z_S - z_O)`, and exact Frobenius
     separation `frobSq (T_SRO - T_ORS) = 2 * vecNormSq (z_S - z_O)`.
   - **(c) Entity-Commit Anaphora vs. Unselective Cross-Sentence Pauli Repulsion Law:**
     With `anaphoricScore sem pauli = sem - pauli`, `uniformPauli lam_P _ = lam_P`, and
     `roleSelectivePauli lam_P p = if p = 0 then 0 else lam_P`:
     uniform cross-sentence Pauli penalty `lam_P > 0` reduces committed Subject margin against an
     unpenalized rival by exactly `lam_P` (and by `c * lam_P` across `c` prior mentions), strictly
     forcing entity drift / subject mashup **iff** `sem_subj - sem_rival < lam_P` (exact tie at `=`);
     by contrast, role-selective Pauli repulsion (`pauli = 0` on committed Subject slot `0`,
     `pauli = lam_P > 0` on repeated Predicate/Object slots `1, 2`) preserves exact positive Subject
     margin `sem_subj - sem_rival > 0` across arbitrary passage length and mention count `c : ℕ`
     while strictly penalizing repeated Predicate/Object slots by `lam_P` (flipping a repeated
     predicate below a fresh rival iff `sem_rep - sem_fresh < lam_P`), paired with an explicit
     rational witness (`sem_subj = 4/5, sem_rival = 3/5, lam_P = 3/10`).
   - **(d) Genuine `D = 4` `S³ ⊂ ℍ` `loheRHS` & `MotherPrimitive` `quatBondEnergy` Rooting:**
     Realizes `roleKeys4 = ![ ![1,0,0,0], ![0,1,0,0], ![0,0,1,0] ]` (`isOrthonormal roleKeys4`) and
     proves for general unit initial Mouth oscillator `q₀ : ℍ` and nonzero drive `D` that
     `loheDriveCurve q₀ D` satisfies exact `‖q t‖ = 1`, exact `HasDerivAt q (loheRHS (q t) (-D)) t`,
     exact `MotherPrimitive` Lyapunov dissipation `d/dt quatBondEnergy (q t) D = -‖loheRHS (q t) (-D)‖²`
     (strictly `< 0` iff `|⟪q₀, D / ‖D‖⟫| < 1`), and convergence `q t → D / ‖D‖` whenever `⟪q₀, D⟫ > -‖D‖`.
     Specializing to `clausePhaseDrive K z_S z_R z_O p`: Subject phase (`p = 0`) pulls strictly to
     `vecToQuat z_S`, Object phase (`p = 2`) pulls strictly to `vecToQuat z_O`, swapping `S ↔ O`
     separates attractors by `vecNormSq (z_S - z_O)` and initial `loheRHS` torques whenever `q₀` is
     not aligned with `q_S - q_O`, whereas symmetric `flatBag` yields identical `loheRHS` torque,
     identical `quatBondEnergy`, and identical `loheDriveCurve` for `SRO` and `ORS` — instantiated
     explicitly on `z_S = e₀, z_R = e₁, z_O = e₂, q₀ = qBasis 3`.

2. **Syntax-Confidence-Gated Mind Mixture, Additive Gibbs Flip Prevention, & Distributional Class
   Support-Intersection Escape (`confidence_gated_poe_fluency_and_class_support_escape`,
   `.rooted` via `Foundation.Rung0.loheRHS` + `MotherPrimitive` `twoOscMotherEnergy` & `geomContextEnergy`):**
   - **(a) Dual-Regime Syntax-Confidence Gate (`syntaxConfGate`) vs. Global Additive Gibbs Tilt & Fixed `α`:**
     Proves that whenever `gibbsFlipBeta_closed ≤ gibbsFlipBeta_open`, EVERY global additive Gibbs
     temperature `β` large enough to inject Mind target `w_mind` on an open content slot strictly
     flips the closed grammatical slot (`w_syn → w_rival`), instantiated on an explicit 3-token
     rational witness (`p_closed = ![3/4, 1/8, 1/8]`, `p_open = ![1/2, 1/4, 1/4]`, where
     `gibbsFlipBeta_closed = log 6 / 10 < log 2 = gibbsFlipBeta_open`). Proves the exact open-slot
     mixture threshold `δ_open / (δ_open + Δ_mind) < α` (with exact sharpness iff!) alongside
     Wave 16-B's uniform closed-slot preservation threshold `0 ≤ α < δ / (δ + 1)`, proving that
     `syntaxConfGate δ_thresh α_closed α_open δ` simultaneously preserves grammatical Top-1 on EVERY
     closed slot (`δ_thresh ≤ δ`, uniformly over ALL `IsProbDist p_mind`!) AND strictly selects
     `w_mind` on open content slots (`δ_open < δ_thresh`), plus an explicit witness where no single
     un-gated global `α` works against worst-case closed-slot `p_mind`.
   - **(b) Distributional Class-Lifted Syntax Support-Intersection Escape:**
     Defines `classSyntaxDist P_ctx P_emit w = ∑ k, P_ctx k * P_emit k w` and
     `classLiftedSyntax p_ngram P_ctx P_emit η = linearMix p_ngram (classSyntaxDist P_ctx P_emit) η`.
     Proves exact simplex preservation (`IsProbDist`), pure word-level PoE veto (`poeUnnorm = 0`,
     `poeNorm = 0`) on any n-gram support hole `p_ngram w_novel = 0` regardless of `p_mind w_novel > 0`,
     exact support-escape iff `0 < classLiftedSyntax ... w_novel ↔ ∃ k, 0 < P_ctx k ∧ 0 < P_emit k w_novel`,
     positive PoE score `0 < poeUnnorm` and `0 < poeNorm`, exact finite cross-entropy upper bound
     `-log (classLiftedSyntax ... w_novel) ≤ -log (η * P_ctx k* * P_emit k* w_novel)`, exact
     converse that genuinely ungrammatical tokens (`∀ k, P_ctx k = 0 ∨ P_emit k w = 0`) remain
     strictly vetoed (`= 0`), and a concrete 3-token, 2-class rational witness (`η = 1/5`).
   - **(c) Genuine `S¹ ⊂ S³ ⊂ ℍ` `loheRHS` & `MotherPrimitive` `twoOscMotherEnergy` Arbitration:**
     Feeds `linearMix p_syn p_mind α` directly into `twoOscAmpQuat 1 1 g1 g2 τ`, proving exact
     `loheRHS` ODE, exact `twoOscMotherEnergy` dissipation `-‖loheRHS‖² < 0`, exact `τ = 0` velocity
     sign, and exact `τ > 0` attractor dichotomy: un-gated high Mind drive flips the closed-slot
     oscillator into the ungrammatical attractor (`re² < imI²`), while `syntaxConfGate` keeps every
     closed slot strictly attracting to the grammatical winner (`imI² < re²`, `Tendsto re → 1`,
     uniformly over all `p_mind`) and lets the Mind attractor win on open slots (`re² < imI²`,
     `Tendsto imI → 1`).

3. **Non-Local Distractor-Separated Episodic Return vs. Exponential EMA Collapse & Unigram Cache
   Penalty (`episodic_return_vs_ema_and_cache_separation`,
   `.rooted` via `Foundation.Rung0.loheRHS` + `MotherPrimitive` `geomContextEnergy`, `outerProbeEnergy`, `quatBondEnergy`):**
   - **(a) Exponential EMA Log-Likelihood Collapse Across Intervening Distractors:**
     For `docEmaState γ u_A d L = emaSingleSlot (1 - γ) u_A d L` (`0 < γ < 1`), unit `u_A`,
     orthogonal distractors (`∀ t, ⟨d t, u_A⟩ = 0`), non-positive distractor alignment with target
     `w*` (`∀ t, ⟨d t, u w*⟩ ≤ 0`), and nonnegative base-expected distractor alignment
     (`∀ t, 0 ≤ ∑ v, p_base v * ⟨d t, u v⟩`, automatic for `p_base`-centered embeddings):
     proves exact decay `⟨docEmaState γ u_A d L, u_A⟩ = γ ^ L → 0`, exact log-likelihood upper bound
     `log (p_ema(L) w*) - log (p_base w*) ≤ β * Δ_align * γ ^ L` (and `≤ 2 * β * M_u * γ ^ L` under
     `|⟨u_A, u v⟩| ≤ M_u`), and explicit closed-form horizon `emaCollapseHorizon γ C ε : ℕ` (ZERO `∃`)
     forcing EMA log-likelihood gain strictly below `ε` for EVERY `L ≥ emaCollapseHorizon`.
   - **(b) Token-ID Unigram Cache Penalty Floor & Finite-Window Eviction:**
     Directly via Wave 15, proves exact penalty `log (cacheMix p_base q_cache lam w*) - log (p_base w*) = log (1 - lam) < 0`
     for every zero-count token `q_cache w* = 0`, AND formalizes sliding-window unigram frequency
     `windowUnigramDist stream W`, proving `IsProbDist` and exact zero frequency `= 0` (hence
     `log (1 - lam) < 0` penalty) whenever `W` tokens of distractors separate Episode A from return
     (`W ≤ distractors.length`).
   - **(c) Lag-Invariant Subspace-Factored Episodic Return Dominance, `L = 0` Converse & `loheRHS` Rooting:**
     Consuming Wave 17 (`commitBlockOp`, `iterBlockOp`, `jointCommitFiberCurve`), proves:
     1. Exact `L`-invariant recall `outerProj (iterBlockOp Q L (concatVec u_A h_in)) = u_A`,
        exact `outerProbeEnergy` conservation, exact `L`-independent positive log-likelihood gain
        `Δ_mind > 0` under non-degenerate maximal Episode-A alignment, strict dominance over unigram
        cache for ALL `L` by `Δ_mind + |log (1 - lam)|`, strict dominance over `docEmaState` for ALL
        `L ≥ emaCollapseHorizon γ (β * Δ_align) Δ_mind`, paired with the honest `L = 0` identity
        converse (`docEmaState γ u_A d 0 = u_A = outerProj z₀`).
     2. Continuous-time `Foundation.Rung0.loheRHS` joint fiber ODE (`jointCommitFiberCurve u_A p₀ s τ`):
        identically zero outer-slot velocity (`HasDerivAt ... 0 τ`), identically preserved
        `geomContextProb`, active unit-norm inner `S³ ⊂ ℍ` `loheRHS` dynamics, plus `D = 4`
        `quatBondEnergy` preservation `-1` across all `L` vs. EMA's exponential decay `-(γ ^ L) → 0`.
     3. Explicit rational witness (`V = 2, D = 2`, `p_base = ![1/2, 1/2]`, `γ = 1/2`, `β = Real.log 4`,
        `lam = 1/5`): exact `p_mind 0 = 16/17`, `p_ema(1) 0 = 4/5 < 16/17`, `cacheMix 0 = 2/5`, and
        all-`L ≥ 2` EMA bound strictly below `Real.log (32/17)`.

4. **Tautological Lit-Only Normalization Degeneracy vs. Non-Tautological All-Oscillator Runner-Up
   Contrast & `O(M)` Quiet-Bath Invariance (`runner_up_contrast_halting_and_bath_invariance`,
   `.rooted` via `Foundation.Rung0.loheRHS` + `MotherPrimitive` `twoOscMotherEnergy`):**
   - **(a) Quiet-Bath Drowning vs. Lit-Only Tautology Degeneracy (`d438 M5`):**
     Links `totalDomFrac` identically to `ThermalReading.share`, proving `totalDomFrac (oneLitBath A q n) 0 = A² / (A² + n q²) → 0`
     via `ThermalReading.share_bound_tendsto_zero`. Conversely, proves `litDomFrac θ a i_top = 1`
     **identically** whenever `n_lit = 1` (`0 < a i_top`, `θ ≤ a i_top`, `∀ j ≠ i_top, a j < θ`),
     plus exact link to `ThermalReading.floor_share_one`.
   - **(b) Non-Tautological All-Oscillator Runner-Up Contrast & Exact `O(M)` Quiet-Bath Invariance:**
     For `runnerUpContrast a₁ a₂ = (a₁ - a₂) / a₁` and `arrayRunnerUpContrast a i_top`:
     proves `[0, 1]` range, exact boundary characterizations (`0 ↔ a₂ = a₁`, `1 ↔ a₂ = 0`), strict
     monotonic decrease in `a₂`, non-tautological `n_lit = 1` separation witness (`θ = 4/5`,
     `a_tight = ![1, 3/4]` vs. `a_clean = ![1, 1/4]`: BOTH give `litDomFrac = 1` while
     `arrayRunnerUpContrast` separates `1/4 < 3/4`), AND exact `O(M)` quiet-bath invariance:
     appending ANY `K : ℕ` quiet oscillators `b : Fin K → ℝ` with `∀ k, b k ≤ runnerUpAmp a i_top`
     leaves `a i_top`, `runnerUpAmp`, and `arrayRunnerUpContrast` **identically unchanged**, whereas
     `totalDomFrac` is bounded above by `a i_top² / (a i_top² + K * q²)` → `0` whenever `∀ k, q ≤ b k` (`q > 0`).
   - **(c) Genuine `S¹ ⊂ S³ ⊂ ℍ` `loheRHS` & `MotherPrimitive` Adaptive Halting Time (`Θ(1 / Δ)`):**
     Welds `(a₁, a₂)` directly to Wave 19's `twoOscAmpQuat r1 r2 c₁ c₂` (`r1, r2 > 0, c₂ < c₁`):
     proves exact `loheRHS` ODE, strict `twoOscMotherEnergy` dissipation `-‖loheRHS‖² < 0`, exact
     closed-form contrast `runnerUpContrast (q τ).re (q τ).imI = 1 - (r2 / r1) * exp(-(c₁ - c₂) * τ)`,
     exact positive derivative, strict monotonicity, `Tendsto → 1`, exact closed-form halting time
     `contrastHaltTime r1 r2 c_min (c₁ - c₂) = log ((r2 / r1) / (1 - c_min)) / (c₁ - c₂)` with
     sharp iff `c_min ≤ runnerUpContrast ... ↔ contrastHaltTime ≤ τ` (exact equality at `τ_halt`,
     exact `(c₁ - c₂) * τ_halt = log (1 / (1 - c_min))` when `r1 = r2`), AND exact `K`-invariance
     of BOTH `arrayRunnerUpContrast` and `τ_halt` when embedded in `appendQuietBath ![(q τ).re, (q τ).imI] b`
     for ANY `K : ℕ` quiet oscillators `b k ≤ (q τ).imI`, while `totalDomFrac ≤ 1 / (1 + K * q_fl²) → 0`.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone pure-geometry mathematical laws
  motivated by Stage S7 `d438` walls. No formal equivalence between these Lean definitions and any
  Python script, language model, or empirical corpus metric is proved here. Concrete rational
  parameters are deterministic proxy witnesses.
- **Theorem 1 scope:** Parts `(a)–(c)` are finite-dimensional linear algebra and scalar scoring
  algebra (`flatBag`, `tensorBind`, `anaphoricScore`); exact zero crosstalk in `(b)` requires
  exact `isOrthonormal K` (informally satisfiable for `3 ≤ D`; approximate/random keys are outside
  Theorem 1). Part `(c)` formalizes slot-conditioned additive Pauli subtraction; learned slot
  detection or stochastic entity tracking is outside `(c)`. Part `(d)` realizes `D = 4` constant-drive
  `S³ ⊂ ℍ` `loheRHS` dynamics with flat-ambient bilinear `MotherPrimitive` `quatBondEnergy`
  (not a time-varying non-autonomous oscillator schedule or unitary `SU(2)` gauge transport).
- **Theorem 2 scope:** Part `(a)` proves exact deterministic Top-1 arbitration for static discrete
  distributions (`IsProbDist`/`IsPosProbDist`) and piecewise margin gate `syntaxConfGate` (smooth
  continuous ramps and dynamic parser states are outside `(a)`). Part `(b)` models a static
  distributional class factorization `∑_k P_ctx(k) P_emit(w | k)` mixed with `p_ngram` (unsupervised
  class discovery is outside `(b)`). Part `(c)` models two-candidate competition on the positive
  abelian `S¹` quarter-circle slice of `S³ ⊂ ℍ` via `twoOscAmpQuat` and flat-ambient bilinear
  identical-site `twoOscMotherEnergy` with drives set directly to `linearMix` probabilities.
- **Theorem 3 scope:** Part `(a)` proves exponential EMA collapse under orthogonal distractors
  `⟨d t, u_A⟩ = 0`, non-positive target-word distractor alignment `⟨d t, u w*⟩ ≤ 0`, and nonnegative
  base-expected distractor alignment `0 ≤ ∑ v, p_base v * ⟨d t, u v⟩` (which holds automatically for
  `p_base`-centered embeddings `∑ v, p_base v • u v = 0` or distractor-orthogonal vocabulary
  embeddings; distractors positively aligned with `u w*` are excluded because they inject target
  signal during the distractor block). Part `(b)` models exact finite-window token-ID unigram
  counting `windowUnigramDist` (semantic caches or backoff caches are outside `(b)`). Part `(c)`
  assumes exact outer-slot subspace factorization `I_outer ⊕ Q_in` (`commitBlockOp`) and does not
  formalize content-addressing collisions or retrieval routing errors during Episode-A lookup.
- **Theorem 4 scope:** Parts `(a)–(b)` are deterministic finite-array normalization and `sup'`
  identities; `O(M)` quiet-bath invariance holds whenever appended bath oscillators satisfy
  `b k ≤ runnerUpAmp a i_top` (an injected strong rival exceeding `a_2` legitimately reduces
  `runnerUpContrast`). Part `(c)` analyzes deterministic two-oscillator `S¹ ⊂ S³ ⊂ ℍ` `loheRHS`
  dynamics coupled into an `appendQuietBath` readout array (multi-oscillator nonlinear cross-coupling
  from bath oscillators back into the winner/runner-up ODE is outside `(c)`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.ThermalReading
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.ContinuousCurveFiberSymbolicTransport
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.CacheBurstinessPortalAndLoopClosure
import Foundation.Rung0_Substrate.DynamicContextRoutingAndGoldilocksMix
import Foundation.Rung0_Substrate.SelfAlienationAndSymmetricHoardingLaw
import Foundation.Rung0_Substrate.OrthogonalTensorBindingPoEAndConvexEM
import Foundation.Rung0_Substrate.RestingRingWinnerTakeAllAndRivalCancellation

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.FluentRoleBoundSpeechAndEpisodicReturn

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.ContinuousCurveFiberSymbolicTransport
open Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
open Foundation.Rung0.CacheBurstinessPortalAndLoopClosure
open Foundation.Rung0.DynamicContextRoutingAndGoldilocksMix
open Foundation.Rung0.SelfAlienationAndSymmetricHoardingLaw
open Foundation.Rung0.OrthogonalTensorBindingPoEAndConvexEM
open Foundation.Rung0.RestingRingWinnerTakeAllAndRivalCancellation
open Filter Finset Matrix
open scoped BigOperators Matrix RealInnerProductSpace Quaternion Topology

/-! ============================================================================
    SECTION 0 — SHARED QUATERNION `loheRHS` & `MotherPrimitive` HELPERS
    ============================================================================ -/

section SharedHelpers

private lemma quatCoords_vecToQuat (v : Fin 4 → ℝ) :
    quatCoords (vecToQuat v) = v := by
  funext i
  fin_cases i <;> rfl

private lemma vecToQuat_quatCoords (q : ℍ) :
    vecToQuat (quatCoords q) = q := by
  ext <;> rfl

private lemma inner_vecToQuat (u v : Fin 4 → ℝ) :
    inner ℝ (vecToQuat u) (vecToQuat v) = dotProduct u v := by
  rw [Quaternion.inner_def]
  simp [vecToQuat, dotProduct, Fin.sum_univ_four]

private lemma norm_sq_vecToQuat (v : Fin 4 → ℝ) :
    ‖vecToQuat v‖ ^ 2 = vecNormSq v := by
  rw [← real_inner_self_eq_norm_sq, inner_vecToQuat]
  rfl

private lemma vecToQuat_sub (u v : Fin 4 → ℝ) :
    vecToQuat (u - v) = vecToQuat u - vecToQuat v := by
  ext <;> rfl

private lemma quatBondEnergy_eq_neg_inner_w21 (q p : ℍ) :
    quatBondEnergy q p = -inner ℝ q p := by
  unfold quatBondEnergy
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (colVec (quatCoords p)) (colVec (quatCoords q))).1 (1 : Matrix (Fin 4) (Fin 4) ℝ)
  rw [hm.2]
  have htr : Matrix.trace ((1 : Matrix (Fin 4) (Fin 4) ℝ)ᵀ *
      (colVec (quatCoords q) * (colVec (quatCoords p))ᵀ)) =
      dotProduct (quatCoords q) (quatCoords p) := by
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
      colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.one_apply]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.sum_eq_single a]
    · simp
    · intro b _ hba; simp [hba]
    · intro ha; exact absurd (Finset.mem_univ a) ha
  rw [htr]
  simp [quatCoords, dotProduct, Fin.sum_univ_four, Quaternion.inner_def]

private lemma twoOscMotherEnergy_eq_w21 (g1 g2 : ℝ) (q : ℍ) :
    twoOscMotherEnergy g1 g2 q = -(1 / 2 : ℝ) * (g1 * q.re ^ 2 + g2 * q.imI ^ 2) := by
  unfold twoOscMotherEnergy
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (colVec (quatCoords q)) (colVec (quatCoords q))).1 (Matrix.diagonal ![g1, g2, 0, 0])
  rw [hm.2]
  have htr : Matrix.trace ((Matrix.diagonal ![g1, g2, 0, 0])ᵀ *
      (colVec (quatCoords q) * (colVec (quatCoords q))ᵀ)) =
      dotProduct (quatCoords q) (Matrix.diagonal ![g1, g2, 0, 0] *ᵥ quatCoords q) := by
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
      colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun b _ => by ring
  rw [htr]
  simp [quatCoords, dotProduct, Matrix.mulVec_diagonal, Fin.sum_univ_four]
  ring

private lemma loheRHS_neg_drive_w21 {q d : ℍ} (hq : ‖q‖ = 1) :
    loheRHS q (-d) = d - (inner ℝ d q) • q := by
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [loheRHS_eq_neg_tangentProj hqq]
  unfold tangentProj
  rw [inner_neg_left, neg_smul, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg]

private lemma loheDenom_pos_w21 {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    0 < loheDenom c₀ R t := by
  have hc_lo : -1 ≤ c₀ := by nlinarith
  have hc_hi : c₀ ≤ 1 := by nlinarith
  unfold loheDenom
  have ha : 0 ≤ (1 + c₀) / 2 := by linarith
  have hb : 0 ≤ (1 - c₀) / 2 := by linarith
  have he1 : 0 < Real.exp (R * t) := Real.exp_pos _
  have he2 : 0 < Real.exp (-(R * t)) := Real.exp_pos _
  rcases lt_or_eq_of_le ha with ha_pos | ha_zero
  · linarith [mul_pos ha_pos he1, mul_nonneg hb (le_of_lt he2)]
  · have hb_pos : 0 < (1 - c₀) / 2 := by linarith
    linarith [mul_nonneg ha (le_of_lt he1), mul_pos hb_pos he2]

private lemma loheDenom_sq_sub_num_sq_w21 (c₀ R t : ℝ) :
    (loheDenom c₀ R t) ^ 2 -
      (((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t))) ^ 2 =
    1 - c₀ ^ 2 := by
  unfold loheDenom
  have hexp : Real.exp (R * t) * Real.exp (-(R * t)) = 1 := by
    rw [← Real.exp_add]; simp
  linear_combination (1 - c₀ ^ 2) * hexp

private lemma loheUCoeff_sq_add_inv_denom_sq_w21 {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    (loheUCoeff c₀ R t) ^ 2 + (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 = 1 := by
  have hden_ne : loheDenom c₀ R t ≠ 0 := (loheDenom_pos_w21 hc R t).ne'
  unfold loheUCoeff
  rw [div_pow, ← add_div, div_eq_one_iff_eq (pow_ne_zero 2 hden_ne)]
  have hdiff := loheDenom_sq_sub_num_sq_w21 c₀ R t
  linarith

private lemma loheUCoeff_hasDerivAt_w21 {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    HasDerivAt (loheUCoeff c₀ R) (R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) t := by
  have hden_ne : loheDenom c₀ R t ≠ 0 := (loheDenom_pos_w21 hc R t).ne'
  have hA : HasDerivAt (fun x : ℝ => ((1 + c₀) / 2) * Real.exp (R * x))
      (((1 + c₀) / 2) * (Real.exp (R * t) * R)) t := by
    have hmul : HasDerivAt (fun x : ℝ => R * x) R t := by
      simpa using (hasDerivAt_id t).const_mul R
    exact (hmul.exp).const_mul ((1 + c₀) / 2)
  have hB : HasDerivAt (fun x : ℝ => ((1 - c₀) / 2) * Real.exp (-(R * x)))
      (((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) t := by
    have hmul : HasDerivAt (fun x : ℝ => -(R * x)) (-R) t := by
      have h := ((hasDerivAt_id t).const_mul R).neg
      simpa [Pi.neg_def] using h
    exact (hmul.exp).const_mul ((1 - c₀) / 2)
  have hdiv := (hA.sub hB).div (hA.add hB) hden_ne
  convert hdiv using 1
  dsimp only [Pi.add_apply, Pi.sub_apply]
  congr 1
  have hdiff := loheDenom_sq_sub_num_sq_w21 c₀ R t
  unfold loheDenom at hdiff
  linear_combination -R * hdiff

private lemma loheInvDenom_hasDerivAt_w21 {c₀ : ℝ} (hc : c₀ ^ 2 ≤ 1) (R t : ℝ) :
    HasDerivAt (fun x : ℝ => 1 / loheDenom c₀ R x)
      (-(R * loheUCoeff c₀ R t / loheDenom c₀ R t)) t := by
  have hden_ne : loheDenom c₀ R t ≠ 0 := (loheDenom_pos_w21 hc R t).ne'
  have hA : HasDerivAt (fun x : ℝ => ((1 + c₀) / 2) * Real.exp (R * x))
      (((1 + c₀) / 2) * (Real.exp (R * t) * R)) t := by
    have hmul : HasDerivAt (fun x : ℝ => R * x) R t := by
      simpa using (hasDerivAt_id t).const_mul R
    exact (hmul.exp).const_mul ((1 + c₀) / 2)
  have hB : HasDerivAt (fun x : ℝ => ((1 - c₀) / 2) * Real.exp (-(R * x)))
      (((1 - c₀) / 2) * (Real.exp (-(R * t)) * (-R))) t := by
    have hmul : HasDerivAt (fun x : ℝ => -(R * x)) (-R) t := by
      have h := ((hasDerivAt_id t).const_mul R).neg
      simpa [Pi.neg_def] using h
    exact (hmul.exp).const_mul ((1 - c₀) / 2)
  have hdiv := (hasDerivAt_const t (1 : ℝ)).div (hA.add hB) hden_ne
  convert hdiv using 1
  dsimp only [Pi.add_apply]
  unfold loheUCoeff loheDenom at hden_ne ⊢
  field_simp [hden_ne]
  ring

private lemma loheUCoeff_tendsto_one_w21 {c₀ R : ℝ} (hc : -1 < c₀) (hR : 0 < R) :
    Tendsto (loheUCoeff c₀ R) atTop (nhds 1) := by
  have hA : 0 < (1 + c₀) / 2 := by linarith
  have hexp_neg2 : Tendsto (fun t : ℝ => Real.exp (-(2 * R * t))) atTop (nhds 0) := by
    have hlin : Tendsto (fun t : ℝ => -(2 * R * t)) atTop atBot := by
      have h1 : Tendsto (fun t : ℝ => (2 * R) * t) atTop atTop :=
        Tendsto.const_mul_atTop (by positivity) tendsto_id
      exact tendsto_neg_atTop_atBot.comp h1
    exact Real.tendsto_exp_atBot.comp hlin
  have hnum : Tendsto (fun t : ℝ => (1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
      atTop (nhds ((1 + c₀) / 2)) := by
    simpa using tendsto_const_nhds.sub (hexp_neg2.const_mul ((1 - c₀) / 2))
  have hden : Tendsto (fun t : ℝ => (1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
      atTop (nhds ((1 + c₀) / 2)) := by
    simpa using tendsto_const_nhds.add (hexp_neg2.const_mul ((1 - c₀) / 2))
  have hdiv : Tendsto (fun t : ℝ =>
      ((1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) /
      ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))))
      atTop (nhds (((1 + c₀) / 2) / ((1 + c₀) / 2))) := hnum.div hden hA.ne'
  rw [div_self hA.ne'] at hdiv
  refine hdiv.congr fun t => ?_
  unfold loheUCoeff loheDenom
  have hexp_ne : Real.exp (R * t) ≠ 0 := (Real.exp_pos _).ne'
  have hmul_exp : Real.exp (R * t) * Real.exp (-(2 * R * t)) = Real.exp (-(R * t)) := by
    rw [← Real.exp_add]; congr 1; ring
  have hfac1 : ((1 + c₀) / 2) * Real.exp (R * t) - ((1 - c₀) / 2) * Real.exp (-(R * t)) =
      Real.exp (R * t) * ((1 + c₀) / 2 - ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := by
    linear_combination ((1 - c₀) / 2) * hmul_exp
  have hfac2 : ((1 + c₀) / 2) * Real.exp (R * t) + ((1 - c₀) / 2) * Real.exp (-(R * t)) =
      Real.exp (R * t) * ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := by
    linear_combination -((1 - c₀) / 2) * hmul_exp
  rw [hfac1, hfac2, mul_div_mul_left _ _ hexp_ne]

private lemma loheInvDenom_tendsto_zero_w21 {c₀ R : ℝ} (hc : -1 < c₀) (hR : 0 < R) :
    Tendsto (fun t : ℝ => 1 / loheDenom c₀ R t) atTop (nhds 0) := by
  have hA : 0 < (1 + c₀) / 2 := by linarith
  have hexp_neg : Tendsto (fun t : ℝ => Real.exp (-(R * t))) atTop (nhds 0) := by
    have hlin : Tendsto (fun t : ℝ => -(R * t)) atTop atBot :=
      tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop hR tendsto_id)
    exact Real.tendsto_exp_atBot.comp hlin
  have hexp_neg2 : Tendsto (fun t : ℝ => Real.exp (-(2 * R * t))) atTop (nhds 0) := by
    have hlin : Tendsto (fun t : ℝ => -(2 * R * t)) atTop atBot :=
      tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop (by positivity) tendsto_id)
    exact Real.tendsto_exp_atBot.comp hlin
  have hden : Tendsto (fun t : ℝ => (1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t)))
      atTop (nhds ((1 + c₀) / 2)) := by
    simpa using tendsto_const_nhds.add (hexp_neg2.const_mul ((1 - c₀) / 2))
  have hdiv : Tendsto (fun t : ℝ =>
      Real.exp (-(R * t)) / ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))))
      atTop (nhds (0 / ((1 + c₀) / 2))) := hexp_neg.div hden hA.ne'
  rw [zero_div] at hdiv
  refine hdiv.congr fun t => ?_
  unfold loheDenom
  have hmul_exp : Real.exp (R * t) * Real.exp (-(2 * R * t)) = Real.exp (-(R * t)) := by
    rw [← Real.exp_add]; congr 1; ring
  have hfac : ((1 + c₀) / 2) * Real.exp (R * t) + ((1 - c₀) / 2) * Real.exp (-(R * t)) =
      Real.exp (R * t) * ((1 + c₀) / 2 + ((1 - c₀) / 2) * Real.exp (-(2 * R * t))) := by
    linear_combination -((1 - c₀) / 2) * hmul_exp
  rw [hfac, Real.exp_neg, ← one_div, div_div]

/-- General exact global continuous-time constant-drive `S³ ⊂ ℍ` Lohe integral curve starting
from unit quaternion `q₀` under nonzero constant quaternion drive `D`:
`q(t) = loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • (q₀ - c₀ • u)`,
where `R = ‖D‖`, `u = (1 / R) • D`, and `c₀ = ⟪q₀, u⟫`. -/
noncomputable def loheDriveCurve (q₀ D : ℍ) (t : ℝ) : ℍ :=
  let R := ‖D‖
  let u := (1 / R) • D
  let c₀ := inner ℝ q₀ u
  let q_perp := q₀ - c₀ • u
  loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp

private lemma lohe_plane_curve_aux_w21 {u q_perp D : ℍ} {c₀ R : ℝ}
    (huu : inner ℝ u u = 1) (hu_qp : inner ℝ u q_perp = 0)
    (hqp_sq : inner ℝ q_perp q_perp = 1 - c₀ ^ 2)
    (hRu : R • u = D) (hc₀_sq : c₀ ^ 2 ≤ 1) :
    let q : ℝ → ℍ := fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, inner ℝ D (q t) = R * loheUCoeff c₀ R t) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
    (∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) := by
  dsimp only
  set q : ℝ → ℍ := fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp
  have hqp_u : inner ℝ q_perp u = 0 := by rw [real_inner_comm, hu_qp]
  have hD_sq : ‖D‖ ^ 2 = R ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← hRu, real_inner_smul_left, real_inner_smul_right, huu]
    ring
  have hnorm : ∀ t : ℝ, ‖q t‖ = 1 := fun t => by
    have hsq : ‖q t‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [q, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        huu, hu_qp, hqp_u, hqp_sq]
      linear_combination loheUCoeff_sq_add_inv_denom_sq_w21 hc₀_sq R t
    nlinarith [norm_nonneg (q t)]
  have hinner_Dq : ∀ t : ℝ, inner ℝ D (q t) = R * loheUCoeff c₀ R t := fun t => by
    rw [← hRu]
    simp only [q, real_inner_smul_left, inner_add_right, real_inner_smul_right, huu, hu_qp]
    ring
  have hode : ∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t := fun t => by
    have hd : HasDerivAt q
        ((R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) • u +
          (-(R * loheUCoeff c₀ R t / loheDenom c₀ R t)) • q_perp) t :=
      ((loheUCoeff_hasDerivAt_w21 hc₀_sq R t).smul_const u).add
        ((loheInvDenom_hasDerivAt_w21 hc₀_sq R t).smul_const q_perp)
    have hrhs : loheRHS (q t) (-D) =
        (R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) • u +
          (-(R * loheUCoeff c₀ R t / loheDenom c₀ R t)) • q_perp := by
      rw [loheRHS_neg_drive_w21 (hnorm t), hinner_Dq t, ← hRu]
      simp only [q, smul_add, smul_smul]
      rw [sub_add_eq_sub_sub, ← sub_smul, sub_eq_add_neg, ← neg_smul]
      congr 2
      · have hss := loheUCoeff_sq_add_inv_denom_sq_w21 hc₀_sq R t
        have h1 : 1 - (loheUCoeff c₀ R t) ^ 2 = (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by linarith
        calc R - R * loheUCoeff c₀ R t * loheUCoeff c₀ R t
            = R * (1 - (loheUCoeff c₀ R t) ^ 2) := by ring
          _ = R * ((1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) := by rw [h1]
          _ = R * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by ring
      · ring
    rwa [← hrhs] at hd
  have hnorm_rhs : ∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 :=
    fun t => by
      rw [loheRHS_neg_drive_w21 (hnorm t), ← real_inner_self_eq_norm_sq, hinner_Dq t]
      have hqq : inner ℝ (q t) (q t) = 1 := by rw [real_inner_self_eq_norm_sq, hnorm t]; norm_num
      have hDD : inner ℝ D D = R ^ 2 := by rw [real_inner_self_eq_norm_sq, hD_sq]
      have hqD : inner ℝ (q t) D = R * loheUCoeff c₀ R t := by rw [real_inner_comm, hinner_Dq t]
      simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
        hqq, hDD, hinner_Dq t, hqD]
      have hss := loheUCoeff_sq_add_inv_denom_sq_w21 hc₀_sq R t
      have h1 : 1 - (loheUCoeff c₀ R t) ^ 2 = (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by linarith
      calc R ^ 2 - R * loheUCoeff c₀ R t * (R * loheUCoeff c₀ R t) -
            (R * loheUCoeff c₀ R t * (R * loheUCoeff c₀ R t) -
              R * loheUCoeff c₀ R t * (R * loheUCoeff c₀ R t * 1))
          = R ^ 2 * (1 - (loheUCoeff c₀ R t) ^ 2) := by ring
        _ = R ^ 2 * ((1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) := by rw [h1]
        _ = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by ring
  have hlyap : ∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D)
      (-(‖loheRHS (q t) (-D)‖ ^ 2)) t := fun t => by
    have hfun : (fun τ => quatBondEnergy (q τ) D) = fun τ => -(R * loheUCoeff c₀ R τ) := by
      funext τ
      rw [quatBondEnergy_eq_neg_inner_w21, real_inner_comm, hinner_Dq τ]
    rw [hfun, hnorm_rhs t]
    have hd := ((loheUCoeff_hasDerivAt_w21 hc₀_sq R t).const_mul R).neg
    convert hd using 1
    ring
  exact ⟨hnorm, hinner_Dq, hode, hlyap, hnorm_rhs⟩

private lemma loheDriveCurve_props {q₀ D : ℍ} (hq₀ : ‖q₀‖ = 1) (hD : D ≠ 0) :
    let R := ‖D‖
    let u := (1 / R) • D
    let c₀ := inner ℝ q₀ u
    let q := loheDriveCurve q₀ D
    0 < R ∧
    ‖u‖ = 1 ∧
    c₀ ^ 2 ≤ 1 ∧
    q 0 = q₀ ∧
    (∀ t : ℝ, ‖q t‖ = 1) ∧
    (∀ t : ℝ, inner ℝ D (q t) = R * loheUCoeff c₀ R t) ∧
    (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
    (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
    (∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) ∧
    (|c₀| < 1 → ∀ t : ℝ, -(‖loheRHS (q t) (-D)‖ ^ 2) < 0) ∧
    (-1 < c₀ →
      Tendsto q atTop (nhds u) ∧
      Tendsto (fun t => quatBondEnergy (q t) D) atTop (nhds (-R))) := by
  dsimp only
  set R := ‖D‖
  set u := (1 / R) • D
  set c₀ := inner ℝ q₀ u
  set q_perp := q₀ - c₀ • u
  have hR : 0 < R := norm_pos_iff.mpr hD
  have hRu : R • u = D := by
    dsimp only [u]; rw [smul_smul, mul_one_div_cancel hR.ne', one_smul]
  have hu_norm : ‖u‖ = 1 := by
    dsimp only [u]
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos one_pos hR), one_div_mul_cancel hR.ne']
  have huu : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu_norm]; norm_num
  have hq0q0 : inner ℝ q₀ q₀ = 1 := by rw [real_inner_self_eq_norm_sq, hq₀]; norm_num
  have hu_qp : inner ℝ u q_perp = 0 := by
    have haux : ∀ (x y : ℍ), inner ℝ y y = 1 → inner ℝ y (x - (inner ℝ x y) • y) = 0 := fun x y hy => by
      rw [inner_sub_right, real_inner_smul_right, hy, real_inner_comm y x]; ring
    exact haux q₀ u huu
  have hqp_sq : inner ℝ q_perp q_perp = 1 - c₀ ^ 2 := by
    have haux : ∀ (x y : ℍ), inner ℝ x x = 1 → inner ℝ y y = 1 →
        inner ℝ (x - (inner ℝ x y) • y) (x - (inner ℝ x y) • y) = 1 - (inner ℝ x y) ^ 2 := fun x y hx hy => by
      rw [inner_sub_left, inner_sub_right, inner_sub_right,
        real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        hx, hy, real_inner_comm y x]
      ring
    exact haux q₀ u hq0q0 huu
  have hc₀_sq : c₀ ^ 2 ≤ 1 := by
    have hnn : 0 ≤ inner ℝ q_perp q_perp := real_inner_self_nonneg
    linarith
  have haux := lohe_plane_curve_aux_w21 huu hu_qp hqp_sq hRu hc₀_sq
  have hq0 : loheDriveCurve q₀ D 0 = q₀ := by
    change loheUCoeff c₀ R 0 • u + (1 / loheDenom c₀ R 0) • q_perp = q₀
    unfold loheUCoeff loheDenom
    have h1 : (((1 + c₀) / 2) * Real.exp (R * 0) + ((1 - c₀) / 2) * Real.exp (-(R * 0))) = 1 := by
      simp; ring
    have h2 : (((1 + c₀) / 2) * Real.exp (R * 0) - ((1 - c₀) / 2) * Real.exp (-(R * 0))) = c₀ := by
      simp; ring
    rw [h1, h2, div_one, div_one, one_smul]
    change c₀ • u + (q₀ - c₀ • u) = q₀
    abel
  have hstrict : |c₀| < 1 → ∀ t : ℝ, -(‖loheRHS (loheDriveCurve q₀ D t) (-D)‖ ^ 2) < 0 := fun habs t => by
    have hr := haux.2.2.2.2 t
    change ‖loheRHS (loheDriveCurve q₀ D t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 at hr
    rw [hr]
    have h1mc : 0 < 1 - c₀ ^ 2 := by nlinarith [abs_lt.mp habs]
    have hden_pos : 0 < (loheDenom c₀ R t) ^ 2 := sq_pos_of_pos (loheDenom_pos_w21 hc₀_sq R t)
    have hpos : 0 < R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 :=
      div_pos (mul_pos (sq_pos_of_pos hR) h1mc) hden_pos
    linarith
  have htend : -1 < c₀ →
      Tendsto (loheDriveCurve q₀ D) atTop (nhds u) ∧
      Tendsto (fun t => quatBondEnergy (loheDriveCurve q₀ D t) D) atTop (nhds (-R)) := by
    intro hgt
    have h1 := loheUCoeff_tendsto_one_w21 hgt hR
    have h2 := loheInvDenom_tendsto_zero_w21 hgt hR
    have hq_lim : Tendsto (loheDriveCurve q₀ D) atTop (nhds u) := by
      have hsum : Tendsto (fun t => loheUCoeff c₀ R t • u + (1 / loheDenom c₀ R t) • q_perp)
          atTop (nhds ((1 : ℝ) • u + (0 : ℝ) • q_perp)) :=
        (h1.smul_const u).add (h2.smul_const q_perp)
      rw [one_smul, zero_smul, add_zero] at hsum
      exact hsum
    have hE_lim : Tendsto (fun t => quatBondEnergy (loheDriveCurve q₀ D t) D) atTop (nhds (-R)) := by
      have hfun : (fun t => quatBondEnergy (loheDriveCurve q₀ D t) D) = fun t => -(R * loheUCoeff c₀ R t) := by
        funext t
        have hd := haux.2.1 t
        change inner ℝ D (loheDriveCurve q₀ D t) = R * loheUCoeff c₀ R t at hd
        rw [quatBondEnergy_eq_neg_inner_w21, real_inner_comm, hd]
      rw [hfun]
      simpa using (h1.const_mul R).neg
    exact ⟨hq_lim, hE_lim⟩
  exact ⟨hR, hu_norm, hc₀_sq, hq0, haux.1, haux.2.1, haux.2.2.1, haux.2.2.2.1, haux.2.2.2.2,
    hstrict, htend⟩

private lemma twoOscAmpQuat_core_w21 {r1 r2 : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) (g1 g2 : ℝ) :
    let q := twoOscAmpQuat r1 r2 g1 g2
    q 0 = ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ ∧
    (∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0) ∧
    (∀ τ : ℝ, ‖q τ‖ = 1) ∧
    (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
    (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
      (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ) ∧
    (∀ τ : ℝ, ‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ =
      |g1 - g2| * ((q τ).re * (q τ).imI)) ∧
    (∀ τ : ℝ, 0 < (q τ).re ∧ 0 < (q τ).imI) ∧
    (g1 ≠ g2 → ∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
    (∀ T : ℝ, 0 < T →
      ((q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T)) ∧
      ((q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1)) ∧
    (∀ τ : ℝ, HasDerivAt (fun t => (q t).re)
      ((g1 - g2) * (q τ).re * (q τ).imI ^ 2) τ) := by
  dsimp only
  set q := twoOscAmpQuat r1 r2 g1 g2
  have hZpos : ∀ τ : ℝ, 0 < twoOscAmpPartition r1 r2 g1 g2 τ := fun τ => by
    unfold twoOscAmpPartition
    exact add_pos (mul_pos (sq_pos_of_pos hr1) (Real.exp_pos _))
      (mul_pos (sq_pos_of_pos hr2) (Real.exp_pos _))
  have hsq_sum : ∀ τ : ℝ, (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2 + (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2 = 1 :=
    fun τ => by
      unfold twoOscAmp1 twoOscAmp2
      have hZp := hZpos τ
      rw [div_pow, div_pow, mul_pow, mul_pow, Real.sq_sqrt hZp.le,
        ← Real.exp_nat_mul, ← Real.exp_nat_mul,
        show (2 : ℕ) * (τ * g1) = 2 * τ * g1 by push_cast; ring,
        show (2 : ℕ) * (τ * g2) = 2 * τ * g2 by push_cast; ring, ← add_div]
      exact div_self hZp.ne'
  have h0 : q 0 = ⟨r1 / Real.sqrt (r1 ^ 2 + r2 ^ 2), r2 / Real.sqrt (r1 ^ 2 + r2 ^ 2), 0, 0⟩ := by
    ext <;> simp [q, twoOscAmpQuat, twoOscAmp1, twoOscAmp2, twoOscAmpPartition]
  have hjk : ∀ τ : ℝ, (q τ).imJ = 0 ∧ (q τ).imK = 0 := fun _ => ⟨rfl, rfl⟩
  have hpos : ∀ τ : ℝ, 0 < (q τ).re ∧ 0 < (q τ).imI := fun τ =>
    ⟨div_pos (mul_pos hr1 (Real.exp_pos _)) (Real.sqrt_pos.mpr (hZpos τ)),
     div_pos (mul_pos hr2 (Real.exp_pos _)) (Real.sqrt_pos.mpr (hZpos τ))⟩
  have hnorm : ∀ τ : ℝ, ‖q τ‖ = 1 := fun τ => by
    have hsq : ‖q τ‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [q, twoOscAmpQuat]
      nlinarith [hsq_sum τ]
    nlinarith [norm_nonneg (q τ)]
  have hrhs_eq : ∀ τ : ℝ,
      loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ)) =
      (g1 - g2) • ⟨twoOscAmp1 r1 r2 g1 g2 τ * (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2,
        -(twoOscAmp2 r1 r2 g1 g2 τ * (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2), 0, 0⟩ := fun τ => by
    rw [loheRHS_neg_drive_w21 (hnorm τ)]
    have hss := hsq_sum τ
    set a1 := twoOscAmp1 r1 r2 g1 g2 τ
    set a2 := twoOscAmp2 r1 r2 g1 g2 τ
    ext
    · simp [q, twoOscAmpQuat, diagDriveQuat, Quaternion.inner_def]
      change g1 * a1 - (g1 * a1 * a1 + g2 * a2 * a2) * a1 = (g1 - g2) * (a1 * a2 ^ 2)
      linear_combination -(g1 * a1) * hss
    · simp [q, twoOscAmpQuat, diagDriveQuat, Quaternion.inner_def]
      change g2 * a2 - (g1 * a1 * a1 + g2 * a2 * a2) * a2 = -((g1 - g2) * (a2 * a1 ^ 2))
      linear_combination -(g2 * a2) * hss
    · simp [q, twoOscAmpQuat, diagDriveQuat]
    · simp [q, twoOscAmpQuat, diagDriveQuat]
  have hrhs_norm : ∀ τ : ℝ,
      ‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ =
      |g1 - g2| * ((q τ).re * (q τ).imI) := fun τ => by
    rw [hrhs_eq τ, norm_smul, Real.norm_eq_abs]
    congr 1
    set a1 := twoOscAmp1 r1 r2 g1 g2 τ
    set a2 := twoOscAmp2 r1 r2 g1 g2 τ
    let w : ℍ := ⟨a1 * a2 ^ 2, -(a2 * a1 ^ 2), 0, 0⟩
    change ‖w‖ = a1 * a2
    have ha1_pos : 0 < a1 := (hpos τ).1
    have ha2_pos : 0 < a2 := (hpos τ).2
    have hsq : ‖w‖ ^ 2 = (a1 * a2) ^ 2 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [w]
      linear_combination (a1 ^ 2 * a2 ^ 2) * (hsq_sum τ)
    nlinarith [norm_nonneg w, mul_pos ha1_pos ha2_pos]
  have hZ_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmpPartition r1 r2 g1 g2)
      (2 * g1 * (r1 ^ 2 * Real.exp (2 * τ * g1)) +
        2 * g2 * (r2 ^ 2 * Real.exp (2 * τ * g2))) τ := fun τ => by
    unfold twoOscAmpPartition
    have h1 : HasDerivAt (fun t : ℝ => r1 ^ 2 * Real.exp (2 * t * g1))
        (r1 ^ 2 * (Real.exp (2 * τ * g1) * (2 * g1))) τ := by
      have hm : HasDerivAt (fun t : ℝ => 2 * t * g1) (2 * g1) τ := by
        simpa [mul_comm, mul_assoc] using ((hasDerivAt_id τ).const_mul 2).mul_const g1
      exact (hm.exp).const_mul (r1 ^ 2)
    have h2 : HasDerivAt (fun t : ℝ => r2 ^ 2 * Real.exp (2 * t * g2))
        (r2 ^ 2 * (Real.exp (2 * τ * g2) * (2 * g2))) τ := by
      have hm : HasDerivAt (fun t : ℝ => 2 * t * g2) (2 * g2) τ := by
        simpa [mul_comm, mul_assoc] using ((hasDerivAt_id τ).const_mul 2).mul_const g2
      exact (hm.exp).const_mul (r2 ^ 2)
    convert h1.add h2 using 1
    ring
  have ha1_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmp1 r1 r2 g1 g2)
      ((g1 - g2) * twoOscAmp1 r1 r2 g1 g2 τ * (twoOscAmp2 r1 r2 g1 g2 τ) ^ 2) τ := fun τ => by
    have hZp := hZpos τ
    have hsqZ_pos : 0 < Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) := Real.sqrt_pos.mpr hZp
    have hnum : HasDerivAt (fun t : ℝ => r1 * Real.exp (t * g1))
        (r1 * (Real.exp (τ * g1) * g1)) τ := by
      have hm : HasDerivAt (fun t : ℝ => t * g1) g1 τ := by
        simpa using (hasDerivAt_id τ).mul_const g1
      exact (hm.exp).const_mul r1
    have hden := (hZ_deriv τ).sqrt hZp.ne'
    have hdiv := hnum.div hden hsqZ_pos.ne'
    convert hdiv using 1
    unfold twoOscAmp1 twoOscAmp2
    have he1 : Real.exp (2 * τ * g1) = Real.exp (τ * g1) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have he2 : Real.exp (2 * τ * g2) = Real.exp (τ * g2) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have hsqZ : Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) ^ 2 = twoOscAmpPartition r1 r2 g1 g2 τ :=
      Real.sq_sqrt hZp.le
    have hZdef : twoOscAmpPartition r1 r2 g1 g2 τ =
        r1 ^ 2 * Real.exp (τ * g1) ^ 2 + r2 ^ 2 * Real.exp (τ * g2) ^ 2 := by
      unfold twoOscAmpPartition; rw [he1, he2]
    rw [he1, he2, div_pow, mul_pow, hsqZ]
    field_simp [hsqZ_pos.ne', hZp.ne']
    rw [hsqZ, hZdef, show τ * g1 = g1 * τ by ring, show τ * g2 = g2 * τ by ring]
    ring
  have ha2_deriv : ∀ τ : ℝ, HasDerivAt (twoOscAmp2 r1 r2 g1 g2)
      (-((g1 - g2) * twoOscAmp2 r1 r2 g1 g2 τ * (twoOscAmp1 r1 r2 g1 g2 τ) ^ 2)) τ := fun τ => by
    have hZp := hZpos τ
    have hsqZ_pos : 0 < Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) := Real.sqrt_pos.mpr hZp
    have hnum : HasDerivAt (fun t : ℝ => r2 * Real.exp (t * g2))
        (r2 * (Real.exp (τ * g2) * g2)) τ := by
      have hm : HasDerivAt (fun t : ℝ => t * g2) g2 τ := by
        simpa using (hasDerivAt_id τ).mul_const g2
      exact (hm.exp).const_mul r2
    have hden := (hZ_deriv τ).sqrt hZp.ne'
    have hdiv := hnum.div hden hsqZ_pos.ne'
    convert hdiv using 1
    unfold twoOscAmp1 twoOscAmp2
    have he1 : Real.exp (2 * τ * g1) = Real.exp (τ * g1) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have he2 : Real.exp (2 * τ * g2) = Real.exp (τ * g2) ^ 2 := by
      rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
    have hsqZ : Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 τ) ^ 2 = twoOscAmpPartition r1 r2 g1 g2 τ :=
      Real.sq_sqrt hZp.le
    have hZdef : twoOscAmpPartition r1 r2 g1 g2 τ =
        r1 ^ 2 * Real.exp (τ * g1) ^ 2 + r2 ^ 2 * Real.exp (τ * g2) ^ 2 := by
      unfold twoOscAmpPartition; rw [he1, he2]
    rw [he1, he2, div_pow, mul_pow, hsqZ]
    field_simp [hsqZ_pos.ne', hZp.ne']
    rw [hsqZ, hZdef, show τ * g1 = g1 * τ by ring, show τ * g2 = g2 * τ by ring]
    ring
  have hode : ∀ τ : ℝ, HasDerivAt q
      (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ := fun τ => by
    have hsum := ((ha1_deriv τ).smul_const (1 : ℍ)).add ((ha2_deriv τ).smul_const SpineSU2.qI)
    have hfun : ((fun t : ℝ => twoOscAmp1 r1 r2 g1 g2 t • (1 : ℍ)) +
        fun t : ℝ => twoOscAmp2 r1 r2 g1 g2 t • SpineSU2.qI) = q := by
      funext t; ext <;> simp [q, twoOscAmpQuat, SpineSU2.qI]
    rw [hfun] at hsum
    rw [hrhs_eq τ]
    convert hsum using 1
    ext <;> simp [SpineSU2.qI] <;> ring
  have hlyap : ∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
      (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ := fun τ => by
    have hfun : (fun t => twoOscMotherEnergy g1 g2 (q t)) =
        fun t => -(1 / 2 : ℝ) * (g1 * twoOscAmp1 r1 r2 g1 g2 t ^ 2 +
          g2 * twoOscAmp2 r1 r2 g1 g2 t ^ 2) :=
      funext fun t => by rw [twoOscMotherEnergy_eq_w21]; rfl
    rw [hfun, hrhs_norm τ]
    have hd1 := ((ha1_deriv τ).pow 2).const_mul g1
    have hd2 := ((ha2_deriv τ).pow 2).const_mul g2
    have htot := (hd1.add hd2).const_mul (-(1 / 2 : ℝ))
    convert htot using 1
    rw [mul_pow, sq_abs]
    simp only [q, twoOscAmpQuat]
    ring
  have hstrict : g1 ≠ g2 → ∀ τ : ℝ,
      -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0 := fun hne τ => by
    rw [hrhs_norm τ]
    have hgap : 0 < |g1 - g2| := abs_pos.mpr (sub_ne_zero.mpr hne)
    have hprod : 0 < (q τ).re * (q τ).imI := mul_pos (hpos τ).1 (hpos τ).2
    have hpos_sq : 0 < (|g1 - g2| * ((q τ).re * (q τ).imI)) ^ 2 := sq_pos_of_pos (mul_pos hgap hprod)
    linarith
  have hcmp : ∀ T : ℝ, 0 < T →
      ((q T).imI ^ 2 < (q T).re ^ 2 ↔ r2 / r1 < Real.exp ((g1 - g2) * T)) ∧
      ((q T).re ^ 2 < (q T).imI ^ 2 ↔ Real.exp ((g1 - g2) * T) < r2 / r1) := fun T _ => by
    have hsq_pos : 0 < Real.sqrt (twoOscAmpPartition r1 r2 g1 g2 T) := Real.sqrt_pos.mpr (hZpos T)
    have hre_pos : 0 < (q T).re := (hpos T).1
    have him_pos : 0 < (q T).imI := (hpos T).2
    have hratio : (q T).imI / (q T).re = (r2 / r1) * Real.exp (-((g1 - g2) * T)) := by
      simp only [q, twoOscAmpQuat, twoOscAmp1, twoOscAmp2]
      rw [div_div_div_cancel_right₀ hsq_pos.ne', mul_div_mul_comm, ← Real.exp_sub]
      congr 2; ring
    have hexp_pos : 0 < Real.exp ((g1 - g2) * T) := Real.exp_pos _
    constructor
    · rw [sq_lt_sq, abs_of_pos him_pos, abs_of_pos hre_pos, ← div_lt_one hre_pos, hratio,
        Real.exp_neg, ← div_eq_mul_inv, div_lt_one hexp_pos]
    · rw [sq_lt_sq, abs_of_pos hre_pos, abs_of_pos him_pos, ← one_lt_div hre_pos, hratio,
        Real.exp_neg, ← div_eq_mul_inv, one_lt_div hexp_pos]
  exact ⟨h0, hjk, hnorm, hode, hlyap, hrhs_norm, hpos, hstrict, hcmp, ha1_deriv⟩

private lemma twoOscAmpQuat_re_deriv_zero_w21 (g1 g2 : ℝ) :
    HasDerivAt (fun t => (twoOscAmpQuat 1 1 g1 g2 t).re) ((g1 - g2) / (2 * Real.sqrt 2)) 0 := by
  have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g1 g2
  have hd := hcore.2.2.2.2.2.2.2.2.2 0
  have h0 := hcore.1
  convert hd using 1
  rw [h0]
  have hs2 : Real.sqrt ((1 : ℝ) ^ 2 + 1 ^ 2) = Real.sqrt 2 := by norm_num
  rw [hs2]
  have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h2ne : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num : (0 : ℝ) < 2)).ne'
  field_simp [h2ne]
  rw [hsq2]

private lemma twoOscAmpQuat_tendsto_limits_w21 {r1 r2 g1 g2 : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) :
    (g2 < g1 →
      Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).re) atTop (nhds 1) ∧
      Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).imI) atTop (nhds 0)) ∧
    (g1 < g2 →
      Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).re) atTop (nhds 0) ∧
      Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).imI) atTop (nhds 1)) := by
  constructor
  · intro hlt
    have hΔ : 0 < g1 - g2 := sub_pos.mpr hlt
    have hexp0 : Tendsto (fun τ : ℝ => Real.exp (-(2 * (g1 - g2) * τ))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop (by positivity) tendsto_id))
    have hden_lim : Tendsto (fun τ : ℝ => Real.sqrt (1 + (r2 / r1) ^ 2 * Real.exp (-(2 * (g1 - g2) * τ))))
        atTop (nhds 1) := by
      have h0' : Tendsto (fun τ : ℝ => (r2 / r1) ^ 2 * Real.exp (-(2 * (g1 - g2) * τ))) atTop (nhds 0) := by
        simpa using hexp0.const_mul ((r2 / r1) ^ 2)
      have h1 := tendsto_const_nhds (x := (1 : ℝ)) |>.add h0'
      simpa using h1.sqrt
    have hfac_fn : ∀ τ : ℝ, r1 ^ 2 * Real.exp (2 * τ * g1) + r2 ^ 2 * Real.exp (2 * τ * g2) =
        (r1 * Real.exp (τ * g1)) ^ 2 * (1 + (r2 / r1) ^ 2 * Real.exp (-(2 * (g1 - g2) * τ))) := fun τ => by
      have he1 : Real.exp (τ * g1) ^ 2 = Real.exp (2 * τ * g1) := by
        rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      have he2 : Real.exp (2 * τ * g1) * Real.exp (-(2 * (g1 - g2) * τ)) = Real.exp (2 * τ * g2) := by
        rw [← Real.exp_add]; congr 1; ring
      rw [mul_pow, he1, mul_add, mul_one]
      have hterm : r1 ^ 2 * Real.exp (2 * τ * g1) * ((r2 / r1) ^ 2 * Real.exp (-(2 * (g1 - g2) * τ))) =
          r2 ^ 2 * Real.exp (2 * τ * g2) := by
        rw [div_pow]
        have hr1sq : r1 ^ 2 ≠ 0 := pow_ne_zero 2 hr1.ne'
        calc r1 ^ 2 * Real.exp (2 * τ * g1) * (r2 ^ 2 / r1 ^ 2 * Real.exp (-(2 * (g1 - g2) * τ)))
            = (r1 ^ 2 * (r2 ^ 2 / r1 ^ 2)) * (Real.exp (2 * τ * g1) * Real.exp (-(2 * (g1 - g2) * τ))) := by ring
          _ = r2 ^ 2 * Real.exp (2 * τ * g2) := by rw [mul_div_cancel₀ _ hr1sq, he2]
      rw [hterm]
    have hre : Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).re) atTop (nhds 1) := by
      have hdiv := tendsto_const_nhds (x := (1 : ℝ)) |>.div hden_lim one_ne_zero
      rw [div_one] at hdiv
      refine hdiv.congr fun τ => ?_
      dsimp only [Pi.div_apply]
      simp only [twoOscAmpQuat, twoOscAmp1, twoOscAmpPartition]
      have hp : 0 < r1 * Real.exp (τ * g1) := mul_pos hr1 (Real.exp_pos _)
      rw [hfac_fn τ, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hp.le, ← div_div, div_self hp.ne']
    have him : Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).imI) atTop (nhds 0) := by
      have hexp1 : Tendsto (fun τ : ℝ => (r2 / r1) * Real.exp (-((g1 - g2) * τ))) atTop (nhds 0) := by
        have h0 := Real.tendsto_exp_atBot.comp
          (tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop hΔ tendsto_id))
        simpa using h0.const_mul (r2 / r1)
      have hdiv := hexp1.div hden_lim one_ne_zero
      rw [zero_div] at hdiv
      refine hdiv.congr fun τ => ?_
      dsimp only [Pi.div_apply]
      simp only [twoOscAmpQuat, twoOscAmp2, twoOscAmpPartition]
      have hp : 0 < r1 * Real.exp (τ * g1) := mul_pos hr1 (Real.exp_pos _)
      rw [hfac_fn τ, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hp.le, ← div_div]
      congr 1
      rw [mul_div_mul_comm, ← Real.exp_sub]
      congr 2; ring
    exact ⟨hre, him⟩
  · intro hlt
    have hΔ : 0 < g2 - g1 := sub_pos.mpr hlt
    have hexp0 : Tendsto (fun τ : ℝ => Real.exp (-(2 * (g2 - g1) * τ))) atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp
        (tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop (by positivity) tendsto_id))
    have hden_lim : Tendsto (fun τ : ℝ => Real.sqrt ((r1 / r2) ^ 2 * Real.exp (-(2 * (g2 - g1) * τ)) + 1))
        atTop (nhds 1) := by
      have h0' : Tendsto (fun τ : ℝ => (r1 / r2) ^ 2 * Real.exp (-(2 * (g2 - g1) * τ))) atTop (nhds 0) := by
        simpa using hexp0.const_mul ((r1 / r2) ^ 2)
      have h1 := h0'.add (tendsto_const_nhds (x := (1 : ℝ)))
      simpa using h1.sqrt
    have hfac_fn : ∀ τ : ℝ, r1 ^ 2 * Real.exp (2 * τ * g1) + r2 ^ 2 * Real.exp (2 * τ * g2) =
        (r2 * Real.exp (τ * g2)) ^ 2 * ((r1 / r2) ^ 2 * Real.exp (-(2 * (g2 - g1) * τ)) + 1) := fun τ => by
      have he1 : Real.exp (τ * g2) ^ 2 = Real.exp (2 * τ * g2) := by
        rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
      have he2 : Real.exp (2 * τ * g2) * Real.exp (-(2 * (g2 - g1) * τ)) = Real.exp (2 * τ * g1) := by
        rw [← Real.exp_add]; congr 1; ring
      rw [mul_pow, he1, mul_add, mul_one]
      have hterm : r2 ^ 2 * Real.exp (2 * τ * g2) * ((r1 / r2) ^ 2 * Real.exp (-(2 * (g2 - g1) * τ))) =
          r1 ^ 2 * Real.exp (2 * τ * g1) := by
        rw [div_pow]
        have hr2sq : r2 ^ 2 ≠ 0 := pow_ne_zero 2 hr2.ne'
        calc r2 ^ 2 * Real.exp (2 * τ * g2) * (r1 ^ 2 / r2 ^ 2 * Real.exp (-(2 * (g2 - g1) * τ)))
            = (r2 ^ 2 * (r1 ^ 2 / r2 ^ 2)) * (Real.exp (2 * τ * g2) * Real.exp (-(2 * (g2 - g1) * τ))) := by ring
          _ = r1 ^ 2 * Real.exp (2 * τ * g1) := by rw [mul_div_cancel₀ _ hr2sq, he2]
      rw [hterm]
    have hre : Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).re) atTop (nhds 0) := by
      have hexp1 : Tendsto (fun τ : ℝ => (r1 / r2) * Real.exp (-((g2 - g1) * τ))) atTop (nhds 0) := by
        have h0 := Real.tendsto_exp_atBot.comp
          (tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop hΔ tendsto_id))
        simpa using h0.const_mul (r1 / r2)
      have hdiv := hexp1.div hden_lim one_ne_zero
      rw [zero_div] at hdiv
      refine hdiv.congr fun τ => ?_
      dsimp only [Pi.div_apply]
      simp only [twoOscAmpQuat, twoOscAmp1, twoOscAmpPartition]
      have hp : 0 < r2 * Real.exp (τ * g2) := mul_pos hr2 (Real.exp_pos _)
      rw [hfac_fn τ, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hp.le, ← div_div]
      congr 1
      rw [mul_div_mul_comm, ← Real.exp_sub]
      congr 2; ring
    have him : Tendsto (fun τ => (twoOscAmpQuat r1 r2 g1 g2 τ).imI) atTop (nhds 1) := by
      have hdiv := tendsto_const_nhds (x := (1 : ℝ)) |>.div hden_lim one_ne_zero
      rw [div_one] at hdiv
      refine hdiv.congr fun τ => ?_
      dsimp only [Pi.div_apply]
      simp only [twoOscAmpQuat, twoOscAmp2, twoOscAmpPartition]
      have hp : 0 < r2 * Real.exp (τ * g2) := mul_pos hr2 (Real.exp_pos _)
      rw [hfac_fn τ, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hp.le, ← div_div, div_self hp.ne']
    exact ⟨hre, him⟩

end SharedHelpers

/-! ============================================================================
    SECTION 1 — THEOREM 1: CLAUSE-PHASED ORTHOGONAL ROLE-BINDING, SUBJECT↔OBJECT
    SWAP SEPARATION, & ROLE-SELECTIVE ANAPHORIC PAULI CONSERVATION
    ============================================================================ -/

section ClauseRoleBindingAndAnaphoricPauli

/-- Unbound flat bag-of-words pooling `w_S • z_S + w_R • z_R + w_O • z_O`. -/
def flatBag {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ) : Fin D → ℝ :=
  w_S • z_S + w_R • z_R + w_O • z_O

/-- Role-indexed clause triple `![z_S, z_R, z_O] : Fin 3 → Fin D → ℝ`
(`0 = Subject`, `1 = Relation`, `2 = Object`). -/
def clauseTriple {D : ℕ} (z_S z_R z_O : Fin D → ℝ) : Fin 3 → Fin D → ℝ :=
  ![z_S, z_R, z_O]

/-- Clause-phased orthogonal role-binding tensor `T(S, R, O) = tensorBind K ![z_S, z_R, z_O]`
consuming Module 31 (`OrthogonalTensorBindingPoEAndConvexEM.tensorBind`). -/
def clauseBind {D : ℕ} (K : Fin 3 → Fin D → ℝ) (z_S z_R z_O : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  tensorBind K (clauseTriple z_S z_R z_O)

/-- Entity selection score `sem - pauli` combining semantic resonance with Pauli repulsion. -/
def anaphoricScore (sem pauli : ℝ) : ℝ :=
  sem - pauli

/-- Uniform cross-sentence Pauli repulsion applying `lam_P` identically across all 3 clause slots. -/
def uniformPauli (lam_P : ℝ) (_p : Fin 3) : ℝ :=
  lam_P

/-- Role-selective Pauli repulsion exempting the committed Subject slot (`p = 0`, penalty `0`)
while penalizing repeated Relation (`p = 1`) and Object (`p = 2`) slots by `lam_P`. -/
def roleSelectivePauli (lam_P : ℝ) (p : Fin 3) : ℝ :=
  if p = 0 then 0 else lam_P

/-- Canonical orthonormal 3-role key family on `ℝ⁴ ≅ ℍ` (`k_0 = e₀ = 1`, `k_1 = e₁ = i`, `k_2 = e₂ = j`). -/
def roleKeys4 : Fin 3 → Fin 4 → ℝ :=
  ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, 0]]

/-- Clause-phased Mouth drive quaternion `vecToQuat ((clauseBind K z_S z_R z_O) *ᵥ K p)` on `ℍ`. -/
def clausePhaseDrive (K : Fin 3 → Fin 4 → ℝ) (z_S z_R z_O : Fin 4 → ℝ) (p : Fin 3) : ℍ :=
  vecToQuat ((clauseBind K z_S z_R z_O).mulVec (K p))

private lemma vecNormSq_eq_zero_iff_w21 {D : ℕ} (v : Fin D → ℝ) :
    vecNormSq v = 0 ↔ v = 0 := by
  unfold vecNormSq dotProduct
  have hsq : (∑ i : Fin D, v i * v i) = ∑ i : Fin D, (v i) ^ 2 :=
    Finset.sum_congr rfl fun i _ => (sq (v i)).symm
  rw [hsq, Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (v i))]
  constructor
  · intro h; funext i; exact sq_eq_zero_iff.mp (h i (Finset.mem_univ i))
  · intro h i _; rw [h]; simp

private lemma vecNormSq_pos_iff_w21 {D : ℕ} (v : Fin D → ℝ) :
    0 < vecNormSq v ↔ v ≠ 0 := by
  have hnn : 0 ≤ vecNormSq v := by
    unfold vecNormSq dotProduct
    exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)
  constructor
  · intro hpos hz; rw [hz, (vecNormSq_eq_zero_iff_w21 0).mpr rfl] at hpos; exact lt_irrefl 0 hpos
  · intro hne
    rcases lt_or_eq_of_le hnn with hlt | heq
    · exact hlt
    · exact absurd ((vecNormSq_eq_zero_iff_w21 v).mp heq.symm) hne

private lemma vecNormSq_neg_w21 {D : ℕ} (v : Fin D → ℝ) :
    vecNormSq (-v) = vecNormSq v := by
  unfold vecNormSq dotProduct
  exact Finset.sum_congr rfl fun i _ => by simp

private lemma clauseBind_sub_eq_tensorBind {D : ℕ} (K : Fin 3 → Fin D → ℝ)
    (z_S z_R z_O : Fin D → ℝ) :
    clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S =
      tensorBind K ![z_S - z_O, 0, z_O - z_S] := by
  ext r c
  simp only [clauseBind, tensorBind, clauseTriple, Matrix.sub_apply, Matrix.sum_apply,
    Matrix.add_apply, Matrix.vecMulVec_apply, Fin.sum_univ_three, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons,
    Pi.sub_apply, Pi.zero_apply]
  ring

private lemma roleKeys4_isOrthonormal : isOrthonormal roleKeys4 := by
  intro i j
  fin_cases i <;> fin_cases j <;> simp [roleKeys4, dotProduct, Fin.sum_univ_four]

private lemma thm1_partA_flatBag_blindness :
    (∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
      flatBag w_S w_R w_O z_S z_R z_O - flatBag w_S w_R w_O z_O z_R z_S =
        (w_S - w_O) • (z_S - z_O)) ∧
    (∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
      w_S = w_O →
      flatBag w_S w_R w_O z_S z_R z_O = flatBag w_S w_R w_O z_O z_R z_S ∧
      vecNormSq (flatBag w_S w_R w_O z_S z_R z_O - flatBag w_S w_R w_O z_O z_R z_S) = 0 ∧
      ∀ h : Fin D → ℝ,
        dotProduct h (flatBag w_S w_R w_O z_S z_R z_O) -
          dotProduct h (flatBag w_S w_R w_O z_O z_R z_S) = 0) ∧
    (∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
      flatBag w_S w_R w_O z_S z_R z_O = flatBag w_S w_R w_O z_O z_R z_S ↔
        w_S = w_O ∨ z_S = z_O) := by
  have hdiff : ∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
      flatBag w_S w_R w_O z_S z_R z_O - flatBag w_S w_R w_O z_O z_R z_S =
        (w_S - w_O) • (z_S - z_O) := fun w_S w_R w_O z_S z_R z_O => by
    funext i; simp only [flatBag, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  refine ⟨hdiff, fun w_S w_R w_O z_S z_R z_O hw => ?_, fun w_S w_R w_O z_S z_R z_O => ?_⟩
  · have heq : flatBag w_S w_R w_O z_S z_R z_O = flatBag w_S w_R w_O z_O z_R z_S := by
      rw [← sub_eq_zero, hdiff, hw, sub_self, zero_smul]
    refine ⟨heq, ?_, fun h => by rw [heq, sub_self]⟩
    rw [heq, sub_self, (vecNormSq_eq_zero_iff_w21 0).mpr rfl]
  · rw [← sub_eq_zero, hdiff, smul_eq_zero, sub_eq_zero, sub_eq_zero]

private lemma thm1_partB_orthogonal_role_binding :
    ∀ {D : ℕ} (K : Fin 3 → Fin D → ℝ) (z_S z_R z_O : Fin D → ℝ),
      isOrthonormal K →
      let T_SRO := clauseBind K z_S z_R z_O
      let T_ORS := clauseBind K z_O z_R z_S
      T_SRO.mulVec (K 0) = z_S ∧
      T_SRO.mulVec (K 1) = z_R ∧
      T_SRO.mulVec (K 2) = z_O ∧
      (T_SRO - T_ORS).mulVec (K 0) = z_S - z_O ∧
      vecNormSq ((T_SRO - T_ORS).mulVec (K 0)) = vecNormSq (z_S - z_O) ∧
      (0 < vecNormSq ((T_SRO - T_ORS).mulVec (K 0)) ↔ z_S ≠ z_O) ∧
      (T_SRO - T_ORS).mulVec (K 1) = 0 ∧
      (T_SRO - T_ORS).mulVec (K 2) = z_O - z_S ∧
      vecNormSq ((T_SRO - T_ORS).mulVec (K 2)) = vecNormSq (z_S - z_O) ∧
      ZeroNNFrontier.frobSq (T_SRO - T_ORS) = 2 * vecNormSq (z_S - z_O) ∧
      (0 < ZeroNNFrontier.frobSq (T_SRO - T_ORS) ↔ z_S ≠ z_O) := by
  intro D K z_S z_R z_O hK
  dsimp only
  have hm31_ret := orthogonal_tensor_binding_and_crosstalk_geometry.2.1.1 K (clauseTriple z_S z_R z_O) hK
  have hm31_ret_diff := orthogonal_tensor_binding_and_crosstalk_geometry.2.1.1 K ![z_S - z_O, 0, z_O - z_S] hK
  have hm31_frob := orthogonal_tensor_binding_and_crosstalk_geometry.2.2.1.2.1 K ![z_S - z_O, 0, z_O - z_S] hK
  have hS : (clauseBind K z_S z_R z_O).mulVec (K 0) = z_S := (hm31_ret 0).1
  have hR : (clauseBind K z_S z_R z_O).mulVec (K 1) = z_R := (hm31_ret 1).1
  have hO : (clauseBind K z_S z_R z_O).mulVec (K 2) = z_O := (hm31_ret 2).1
  have hsub := clauseBind_sub_eq_tensorBind K z_S z_R z_O
  have hd0 : (clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S).mulVec (K 0) = z_S - z_O := by
    rw [hsub]; exact (hm31_ret_diff 0).1
  have hd1 : (clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S).mulVec (K 1) = 0 := by
    rw [hsub]; exact (hm31_ret_diff 1).1
  have hd2 : (clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S).mulVec (K 2) = z_O - z_S := by
    rw [hsub]; exact (hm31_ret_diff 2).1
  have hn0 : vecNormSq ((clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S).mulVec (K 0)) =
      vecNormSq (z_S - z_O) := by rw [hd0]
  have hn2 : vecNormSq ((clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S).mulVec (K 2)) =
      vecNormSq (z_S - z_O) := by
    rw [hd2, show z_O - z_S = -(z_S - z_O) by abel, vecNormSq_neg_w21]
  have hfrob : ZeroNNFrontier.frobSq (clauseBind K z_S z_R z_O - clauseBind K z_O z_R z_S) =
      2 * vecNormSq (z_S - z_O) := by
    rw [hsub, hm31_frob, Fin.sum_univ_three]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, zero_dotProduct]
    change vecNormSq (z_S - z_O) + 0 + vecNormSq (z_O - z_S) = 2 * vecNormSq (z_S - z_O)
    rw [show z_O - z_S = -(z_S - z_O) by abel, vecNormSq_neg_w21]
    ring
  have hpos_iff : 0 < vecNormSq (z_S - z_O) ↔ z_S ≠ z_O := by
    rw [vecNormSq_pos_iff_w21, sub_ne_zero]
  refine ⟨hS, hR, hO, hd0, hn0, by rw [hn0]; exact hpos_iff, hd1, hd2, hn2, hfrob, ?_⟩
  rw [hfrob]
  constructor
  · intro h; exact hpos_iff.mp (by linarith)
  · intro h; have := hpos_iff.mpr h; linarith

private lemma thm1_partC_anaphoric_pauli :
    (∀ (sem_subj sem_rival lam_P : ℝ),
      anaphoricScore sem_subj (uniformPauli lam_P 0) - anaphoricScore sem_rival 0 =
        (sem_subj - sem_rival) - lam_P ∧
      (0 < lam_P →
        anaphoricScore sem_subj (uniformPauli lam_P 0) - anaphoricScore sem_rival 0 <
          sem_subj - sem_rival) ∧
      (anaphoricScore sem_subj (uniformPauli lam_P 0) < anaphoricScore sem_rival 0 ↔
        sem_subj - sem_rival < lam_P) ∧
      (anaphoricScore sem_subj (uniformPauli lam_P 0) = anaphoricScore sem_rival 0 ↔
        sem_subj - sem_rival = lam_P)) ∧
    (∀ (sem_subj sem_rival sem_rep sem_fresh lam_P : ℝ),
      (∀ c : ℕ,
        anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0) -
          anaphoricScore sem_rival 0 = sem_subj - sem_rival ∧
        (sem_rival < sem_subj →
          anaphoricScore sem_rival 0 <
            anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0))) ∧
      (∀ p : Fin 3, p ≠ 0 →
        roleSelectivePauli lam_P p = lam_P ∧
        anaphoricScore sem_rep (roleSelectivePauli lam_P p) - anaphoricScore sem_fresh 0 =
          (sem_rep - sem_fresh) - lam_P ∧
        (anaphoricScore sem_rep (roleSelectivePauli lam_P p) < anaphoricScore sem_fresh 0 ↔
          sem_rep - sem_fresh < lam_P))) ∧
    -- Concrete rational witness: sem_subj = 4/5, sem_rival = 3/5, lam_P = 3/10
    (anaphoricScore (4 / 5) (uniformPauli (3 / 10) 0) - anaphoricScore (3 / 5) 0 = -(1 / 10) ∧
     anaphoricScore (4 / 5) (uniformPauli (3 / 10) 0) < anaphoricScore (3 / 5) 0 ∧
     (∀ c : ℕ,
       anaphoricScore (4 / 5) ((c : ℝ) * roleSelectivePauli (3 / 10) 0) -
         anaphoricScore (3 / 5) 0 = 1 / 5) ∧
     anaphoricScore (4 / 5) (roleSelectivePauli (3 / 10) 1) - anaphoricScore (3 / 5) 0 = -(1 / 10) ∧
     anaphoricScore (4 / 5) (roleSelectivePauli (3 / 10) 2) - anaphoricScore (3 / 5) 0 = -(1 / 10)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro sem_subj sem_rival lam_P
    unfold anaphoricScore uniformPauli
    exact ⟨by ring, fun h => by linarith, by constructor <;> intro h <;> linarith,
      by constructor <;> intro h <;> linarith⟩
  · intro sem_subj sem_rival sem_rep sem_fresh lam_P
    refine ⟨fun c => ?_, fun p hp => ?_⟩
    · simp only [anaphoricScore, roleSelectivePauli, ↓reduceIte, mul_zero, sub_zero]
      exact ⟨trivial, fun h => h⟩
    · simp only [anaphoricScore, roleSelectivePauli, hp, ↓reduceIte, sub_zero]
      exact ⟨trivial, by ring, by constructor <;> intro h <;> linarith⟩
  · refine ⟨by norm_num [anaphoricScore, uniformPauli],
      by norm_num [anaphoricScore, uniformPauli],
      fun c => by simp [anaphoricScore, roleSelectivePauli]; norm_num,
      by simp [anaphoricScore, roleSelectivePauli]; norm_num,
      by simp [anaphoricScore, roleSelectivePauli]; norm_num⟩

private lemma thm1_partD_lohe_rooting :
    isOrthonormal roleKeys4 ∧
    (∀ (K : Fin 3 → Fin 4 → ℝ) (z_S z_R z_O : Fin 4 → ℝ) (q₀ : ℍ),
      isOrthonormal K → ‖q₀‖ = 1 →
      vecNormSq z_S = 1 → vecNormSq z_O = 1 →
      let D_S := clausePhaseDrive K z_S z_R z_O 0
      let D_O := clausePhaseDrive K z_S z_R z_O 2
      let q_S := loheDriveCurve q₀ D_S
      let q_O := loheDriveCurve q₀ D_O
      D_S = vecToQuat z_S ∧
      D_O = vecToQuat z_O ∧
      ‖D_S‖ = 1 ∧ ‖D_O‖ = 1 ∧
      q_S 0 = q₀ ∧ q_O 0 = q₀ ∧
      (∀ t : ℝ, ‖q_S t‖ = 1 ∧ ‖q_O t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_S (loheRHS (q_S t) (-D_S)) t) ∧
      (∀ t : ℝ, HasDerivAt q_O (loheRHS (q_O t) (-D_O)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_S τ) D_S)
        (-(‖loheRHS (q_S t) (-D_S)‖ ^ 2)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_O τ) D_O)
        (-(‖loheRHS (q_O t) (-D_O)‖ ^ 2)) t) ∧
      (|inner ℝ q₀ D_S| < 1 → ∀ t : ℝ, -(‖loheRHS (q_S t) (-D_S)‖ ^ 2) < 0) ∧
      (|inner ℝ q₀ D_O| < 1 → ∀ t : ℝ, -(‖loheRHS (q_O t) (-D_O)‖ ^ 2) < 0) ∧
      (-1 < inner ℝ q₀ D_S →
        Tendsto q_S atTop (nhds (vecToQuat z_S)) ∧
        Tendsto (fun t => quatBondEnergy (q_S t) D_S) atTop (nhds (-1))) ∧
      (-1 < inner ℝ q₀ D_O →
        Tendsto q_O atTop (nhds (vecToQuat z_O)) ∧
        Tendsto (fun t => quatBondEnergy (q_O t) D_O) atTop (nhds (-1))) ∧
      ‖vecToQuat z_S - vecToQuat z_O‖ ^ 2 = vecNormSq (z_S - z_O) ∧
      (∀ (w w_R : ℝ),
        let D_bag_SRO := vecToQuat (flatBag w w_R w z_S z_R z_O)
        let D_bag_ORS := vecToQuat (flatBag w w_R w z_O z_R z_S)
        D_bag_SRO = D_bag_ORS ∧
        (∀ q : ℍ, loheRHS q (-D_bag_SRO) = loheRHS q (-D_bag_ORS) ∧
          quatBondEnergy q D_bag_SRO = quatBondEnergy q D_bag_ORS) ∧
        (∀ t : ℝ, loheDriveCurve q₀ D_bag_SRO t = loheDriveCurve q₀ D_bag_ORS t))) ∧
    -- Concrete D = 4 witness on roleKeys4 with z_S = e₀, z_R = e₁, z_O = e₂, q₀ = qBasis 3
    (let z_S : Fin 4 → ℝ := ![1, 0, 0, 0]
     let z_R : Fin 4 → ℝ := ![0, 1, 0, 0]
     let z_O : Fin 4 → ℝ := ![0, 0, 1, 0]
     let D_SRO_0 := clausePhaseDrive roleKeys4 z_S z_R z_O 0
     let D_ORS_0 := clausePhaseDrive roleKeys4 z_O z_R z_S 0
     let D_SRO_2 := clausePhaseDrive roleKeys4 z_S z_R z_O 2
     D_SRO_0 = qBasis 0 ∧
     D_ORS_0 = qBasis 2 ∧
     D_SRO_2 = qBasis 2 ∧
     loheRHS (qBasis 3) (-D_SRO_0) = qBasis 0 ∧
     loheRHS (qBasis 3) (-D_ORS_0) = qBasis 2 ∧
     ‖loheRHS (qBasis 3) (-D_SRO_0) - loheRHS (qBasis 3) (-D_ORS_0)‖ ^ 2 = 2 ∧
     ZeroNNFrontier.frobSq (clauseBind roleKeys4 z_S z_R z_O - clauseBind roleKeys4 z_O z_R z_S) = 4 ∧
     Tendsto (loheDriveCurve (qBasis 3) D_SRO_0) atTop (nhds (qBasis 0)) ∧
     Tendsto (loheDriveCurve (qBasis 3) D_SRO_2) atTop (nhds (qBasis 2)) ∧
     Tendsto (loheDriveCurve (qBasis 3) D_ORS_0) atTop (nhds (qBasis 2))) := by
  refine ⟨roleKeys4_isOrthonormal, ?_, ?_⟩
  · intro K z_S z_R z_O q₀ hK hq₀ hzS hzO
    dsimp only
    have hB := thm1_partB_orthogonal_role_binding K z_S z_R z_O hK
    have hDS : clausePhaseDrive K z_S z_R z_O 0 = vecToQuat z_S := by
      unfold clausePhaseDrive; rw [hB.1]
    have hDO : clausePhaseDrive K z_S z_R z_O 2 = vecToQuat z_O := by
      unfold clausePhaseDrive; rw [hB.2.2.1]
    have hDS_norm : ‖clausePhaseDrive K z_S z_R z_O 0‖ = 1 := by
      rw [hDS]
      have hsq : ‖vecToQuat z_S‖ ^ 2 = 1 := by rw [norm_sq_vecToQuat, hzS]
      nlinarith [norm_nonneg (vecToQuat z_S)]
    have hDO_norm : ‖clausePhaseDrive K z_S z_R z_O 2‖ = 1 := by
      rw [hDO]
      have hsq : ‖vecToQuat z_O‖ ^ 2 = 1 := by rw [norm_sq_vecToQuat, hzO]
      nlinarith [norm_nonneg (vecToQuat z_O)]
    have hDS_ne : clausePhaseDrive K z_S z_R z_O 0 ≠ 0 := by
      intro h; rw [h, norm_zero] at hDS_norm; norm_num at hDS_norm
    have hDO_ne : clausePhaseDrive K z_S z_R z_O 2 ≠ 0 := by
      intro h; rw [h, norm_zero] at hDO_norm; norm_num at hDO_norm
    have hcurveS := loheDriveCurve_props hq₀ hDS_ne
    have hcurveO := loheDriveCurve_props hq₀ hDO_ne
    have huS : (1 / ‖clausePhaseDrive K z_S z_R z_O 0‖) • clausePhaseDrive K z_S z_R z_O 0 =
        clausePhaseDrive K z_S z_R z_O 0 := by rw [hDS_norm, div_one, one_smul]
    have huO : (1 / ‖clausePhaseDrive K z_S z_R z_O 2‖) • clausePhaseDrive K z_S z_R z_O 2 =
        clausePhaseDrive K z_S z_R z_O 2 := by rw [hDO_norm, div_one, one_smul]
    refine ⟨hDS, hDO, hDS_norm, hDO_norm, hcurveS.2.2.2.1, hcurveO.2.2.2.1,
      fun t => ⟨hcurveS.2.2.2.2.1 t, hcurveO.2.2.2.2.1 t⟩,
      hcurveS.2.2.2.2.2.2.1, hcurveO.2.2.2.2.2.2.1,
      hcurveS.2.2.2.2.2.2.2.1, hcurveO.2.2.2.2.2.2.2.1, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro habs; exact hcurveS.2.2.2.2.2.2.2.2.2.1 (by rwa [huS])
    · intro habs; exact hcurveO.2.2.2.2.2.2.2.2.2.1 (by rwa [huO])
    · intro hgt
      have ht := hcurveS.2.2.2.2.2.2.2.2.2.2 (by rwa [huS])
      exact ⟨by convert ht.1 using 2; rw [huS, hDS], by rw [← hDS_norm]; exact ht.2⟩
    · intro hgt
      have ht := hcurveO.2.2.2.2.2.2.2.2.2.2 (by rwa [huO])
      exact ⟨by convert ht.1 using 2; rw [huO, hDO], by rw [← hDO_norm]; exact ht.2⟩
    · rw [← vecToQuat_sub, norm_sq_vecToQuat]
    · intro w w_R
      have hbag_eq : flatBag w w_R w z_S z_R z_O = flatBag w w_R w z_O z_R z_S :=
        (thm1_partA_flatBag_blindness.2.1 w w_R w z_S z_R z_O rfl).1
      have hDq : vecToQuat (flatBag w w_R w z_S z_R z_O) = vecToQuat (flatBag w w_R w z_O z_R z_S) :=
        congrArg vecToQuat hbag_eq
      exact ⟨hDq, fun q => ⟨by rw [hDq], by rw [hDq]⟩, fun t => by rw [hDq]⟩
  · dsimp only
    set z_S : Fin 4 → ℝ := ![1, 0, 0, 0]
    set z_R : Fin 4 → ℝ := ![0, 1, 0, 0]
    set z_O : Fin 4 → ℝ := ![0, 0, 1, 0]
    have hB_SRO := thm1_partB_orthogonal_role_binding roleKeys4 z_S z_R z_O roleKeys4_isOrthonormal
    have hB_ORS := thm1_partB_orthogonal_role_binding roleKeys4 z_O z_R z_S roleKeys4_isOrthonormal
    have hD_SRO_0 : clausePhaseDrive roleKeys4 z_S z_R z_O 0 = qBasis 0 := by
      unfold clausePhaseDrive; rw [hB_SRO.1]; ext <;> simp [vecToQuat, qBasis, z_S]
    have hD_ORS_0 : clausePhaseDrive roleKeys4 z_O z_R z_S 0 = qBasis 2 := by
      unfold clausePhaseDrive; rw [hB_ORS.1]; ext <;> simp [vecToQuat, qBasis, z_O]
    have hD_SRO_2 : clausePhaseDrive roleKeys4 z_S z_R z_O 2 = qBasis 2 := by
      unfold clausePhaseDrive; rw [hB_SRO.2.2.1]; ext <;> simp [vecToQuat, qBasis, z_O]
    have hq3_norm : ‖qBasis 3‖ = 1 := by
      have hsq : ‖qBasis 3‖ ^ 2 = 1 := by
        rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]; simp [qBasis]
      nlinarith [norm_nonneg (qBasis 3)]
    have hq0_norm : ‖qBasis 0‖ = 1 := by
      have hsq : ‖qBasis 0‖ ^ 2 = 1 := by
        rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]; simp [qBasis]
      nlinarith [norm_nonneg (qBasis 0)]
    have hq2_norm : ‖qBasis 2‖ = 1 := by
      have hsq : ‖qBasis 2‖ ^ 2 = 1 := by
        rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def]; simp [qBasis]
      nlinarith [norm_nonneg (qBasis 2)]
    have hrhs0 : loheRHS (qBasis 3) (-(clausePhaseDrive roleKeys4 z_S z_R z_O 0)) = qBasis 0 := by
      rw [hD_SRO_0, loheRHS_neg_drive_w21 hq3_norm]
      have hin : inner ℝ (qBasis 0) (qBasis 3) = 0 := by
        rw [Quaternion.inner_def]; simp [qBasis]
      rw [hin, zero_smul, sub_zero]
    have hrhs2 : loheRHS (qBasis 3) (-(clausePhaseDrive roleKeys4 z_O z_R z_S 0)) = qBasis 2 := by
      rw [hD_ORS_0, loheRHS_neg_drive_w21 hq3_norm]
      have hin : inner ℝ (qBasis 2) (qBasis 3) = 0 := by
        rw [Quaternion.inner_def]; simp [qBasis]
      rw [hin, zero_smul, sub_zero]
    have hdiff_sq : ‖loheRHS (qBasis 3) (-(clausePhaseDrive roleKeys4 z_S z_R z_O 0)) -
        loheRHS (qBasis 3) (-(clausePhaseDrive roleKeys4 z_O z_R z_S 0))‖ ^ 2 = 2 := by
      rw [hrhs0, hrhs2, ← real_inner_self_eq_norm_sq, Quaternion.inner_def]
      simp [qBasis]
      norm_num
    have hfrob4 : ZeroNNFrontier.frobSq
        (clauseBind roleKeys4 z_S z_R z_O - clauseBind roleKeys4 z_O z_R z_S) = 4 := by
      rw [hB_SRO.2.2.2.2.2.2.2.2.2.1]
      simp [vecNormSq, dotProduct, Fin.sum_univ_four, z_S, z_O]
      norm_num
    have hlim0 : Tendsto (loheDriveCurve (qBasis 3) (clausePhaseDrive roleKeys4 z_S z_R z_O 0))
        atTop (nhds (qBasis 0)) := by
      rw [hD_SRO_0]
      have hne : qBasis 0 ≠ 0 := by intro h; rw [h, norm_zero] at hq0_norm; norm_num at hq0_norm
      have hp := loheDriveCurve_props hq3_norm hne
      have hu : (1 / ‖qBasis 0‖) • qBasis 0 = qBasis 0 := by rw [hq0_norm, div_one, one_smul]
      have hin : inner ℝ (qBasis 3) (qBasis 0) = 0 := by
        rw [Quaternion.inner_def]; simp [qBasis]
      have ht := (hp.2.2.2.2.2.2.2.2.2.2 (by rw [hu, hin]; norm_num)).1
      rwa [hu] at ht
    have hlim2 : Tendsto (loheDriveCurve (qBasis 3) (clausePhaseDrive roleKeys4 z_S z_R z_O 2))
        atTop (nhds (qBasis 2)) := by
      rw [hD_SRO_2]
      have hne : qBasis 2 ≠ 0 := by intro h; rw [h, norm_zero] at hq2_norm; norm_num at hq2_norm
      have hp := loheDriveCurve_props hq3_norm hne
      have hu : (1 / ‖qBasis 2‖) • qBasis 2 = qBasis 2 := by rw [hq2_norm, div_one, one_smul]
      have hin : inner ℝ (qBasis 3) (qBasis 2) = 0 := by
        rw [Quaternion.inner_def]; simp [qBasis]
      have ht := (hp.2.2.2.2.2.2.2.2.2.2 (by rw [hu, hin]; norm_num)).1
      rwa [hu] at ht
    have hlim_ors : Tendsto (loheDriveCurve (qBasis 3) (clausePhaseDrive roleKeys4 z_O z_R z_S 0))
        atTop (nhds (qBasis 2)) := by
      have heq : clausePhaseDrive roleKeys4 z_O z_R z_S 0 = clausePhaseDrive roleKeys4 z_S z_R z_O 2 := by
        rw [hD_ORS_0, hD_SRO_2]
      rw [heq]
      exact hlim2
    exact ⟨hD_SRO_0, hD_ORS_0, hD_SRO_2, hrhs0, hrhs2, hdiff_sq, hfrob4, hlim0, hlim2, hlim_ors⟩

/-- **THEOREM 1 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `quatBondEnergy`):**
Clause-Phased Orthogonal Role-Binding, Subject↔Object Swap Separation, & Role-Selective Anaphoric
Pauli Conservation. -/
theorem clause_role_binding_swap_separation_and_anaphoric_pauli :
    -- (a) Flat bag-of-words swap blindness & exact weight-asymmetry converse
    ((∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
        flatBag w_S w_R w_O z_S z_R z_O - flatBag w_S w_R w_O z_O z_R z_S =
          (w_S - w_O) • (z_S - z_O)) ∧
     (∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
        w_S = w_O →
        flatBag w_S w_R w_O z_S z_R z_O = flatBag w_S w_R w_O z_O z_R z_S ∧
        vecNormSq (flatBag w_S w_R w_O z_S z_R z_O - flatBag w_S w_R w_O z_O z_R z_S) = 0 ∧
        ∀ h : Fin D → ℝ,
          dotProduct h (flatBag w_S w_R w_O z_S z_R z_O) -
            dotProduct h (flatBag w_S w_R w_O z_O z_R z_S) = 0) ∧
     (∀ {D : ℕ} (w_S w_R w_O : ℝ) (z_S z_R z_O : Fin D → ℝ),
        flatBag w_S w_R w_O z_S z_R z_O = flatBag w_S w_R w_O z_O z_R z_S ↔
          w_S = w_O ∨ z_S = z_O)) ∧
    -- (b) Clause-phased orthogonal role tensor binding & exact Subject↔Object swap separation
    (∀ {D : ℕ} (K : Fin 3 → Fin D → ℝ) (z_S z_R z_O : Fin D → ℝ),
      isOrthonormal K →
      let T_SRO := clauseBind K z_S z_R z_O
      let T_ORS := clauseBind K z_O z_R z_S
      T_SRO.mulVec (K 0) = z_S ∧
      T_SRO.mulVec (K 1) = z_R ∧
      T_SRO.mulVec (K 2) = z_O ∧
      (T_SRO - T_ORS).mulVec (K 0) = z_S - z_O ∧
      vecNormSq ((T_SRO - T_ORS).mulVec (K 0)) = vecNormSq (z_S - z_O) ∧
      (0 < vecNormSq ((T_SRO - T_ORS).mulVec (K 0)) ↔ z_S ≠ z_O) ∧
      (T_SRO - T_ORS).mulVec (K 1) = 0 ∧
      (T_SRO - T_ORS).mulVec (K 2) = z_O - z_S ∧
      vecNormSq ((T_SRO - T_ORS).mulVec (K 2)) = vecNormSq (z_S - z_O) ∧
      ZeroNNFrontier.frobSq (T_SRO - T_ORS) = 2 * vecNormSq (z_S - z_O) ∧
      (0 < ZeroNNFrontier.frobSq (T_SRO - T_ORS) ↔ z_S ≠ z_O)) ∧
    -- (c) Entity-commit anaphora vs. unselective cross-sentence Pauli repulsion
    ((∀ (sem_subj sem_rival lam_P : ℝ),
        anaphoricScore sem_subj (uniformPauli lam_P 0) - anaphoricScore sem_rival 0 =
          (sem_subj - sem_rival) - lam_P ∧
        (0 < lam_P →
          anaphoricScore sem_subj (uniformPauli lam_P 0) - anaphoricScore sem_rival 0 <
            sem_subj - sem_rival) ∧
        (anaphoricScore sem_subj (uniformPauli lam_P 0) < anaphoricScore sem_rival 0 ↔
          sem_subj - sem_rival < lam_P) ∧
        (anaphoricScore sem_subj (uniformPauli lam_P 0) = anaphoricScore sem_rival 0 ↔
          sem_subj - sem_rival = lam_P)) ∧
     (∀ (sem_subj sem_rival sem_rep sem_fresh lam_P : ℝ),
        (∀ c : ℕ,
          anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0) -
            anaphoricScore sem_rival 0 = sem_subj - sem_rival ∧
          (sem_rival < sem_subj →
            anaphoricScore sem_rival 0 <
              anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0))) ∧
        (∀ p : Fin 3, p ≠ 0 →
          roleSelectivePauli lam_P p = lam_P ∧
          anaphoricScore sem_rep (roleSelectivePauli lam_P p) - anaphoricScore sem_fresh 0 =
            (sem_rep - sem_fresh) - lam_P ∧
          (anaphoricScore sem_rep (roleSelectivePauli lam_P p) < anaphoricScore sem_fresh 0 ↔
            sem_rep - sem_fresh < lam_P))) ∧
     (anaphoricScore (4 / 5) (uniformPauli (3 / 10) 0) - anaphoricScore (3 / 5) 0 = -(1 / 10) ∧
      anaphoricScore (4 / 5) (uniformPauli (3 / 10) 0) < anaphoricScore (3 / 5) 0 ∧
      (∀ c : ℕ,
        anaphoricScore (4 / 5) ((c : ℝ) * roleSelectivePauli (3 / 10) 0) -
          anaphoricScore (3 / 5) 0 = 1 / 5) ∧
      anaphoricScore (4 / 5) (roleSelectivePauli (3 / 10) 1) - anaphoricScore (3 / 5) 0 = -(1 / 10) ∧
      anaphoricScore (4 / 5) (roleSelectivePauli (3 / 10) 2) - anaphoricScore (3 / 5) 0 = -(1 / 10))) ∧
    -- (d) Genuine D = 4 S³ ⊂ ℍ loheRHS & MotherPrimitive quatBondEnergy rooting
    (isOrthonormal roleKeys4 ∧
     (∀ (K : Fin 3 → Fin 4 → ℝ) (z_S z_R z_O : Fin 4 → ℝ) (q₀ : ℍ),
        isOrthonormal K → ‖q₀‖ = 1 →
        vecNormSq z_S = 1 → vecNormSq z_O = 1 →
        let D_S := clausePhaseDrive K z_S z_R z_O 0
        let D_O := clausePhaseDrive K z_S z_R z_O 2
        let q_S := loheDriveCurve q₀ D_S
        let q_O := loheDriveCurve q₀ D_O
        D_S = vecToQuat z_S ∧
        D_O = vecToQuat z_O ∧
        ‖D_S‖ = 1 ∧ ‖D_O‖ = 1 ∧
        q_S 0 = q₀ ∧ q_O 0 = q₀ ∧
        (∀ t : ℝ, ‖q_S t‖ = 1 ∧ ‖q_O t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q_S (loheRHS (q_S t) (-D_S)) t) ∧
        (∀ t : ℝ, HasDerivAt q_O (loheRHS (q_O t) (-D_O)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_S τ) D_S)
          (-(‖loheRHS (q_S t) (-D_S)‖ ^ 2)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_O τ) D_O)
          (-(‖loheRHS (q_O t) (-D_O)‖ ^ 2)) t) ∧
        (|inner ℝ q₀ D_S| < 1 → ∀ t : ℝ, -(‖loheRHS (q_S t) (-D_S)‖ ^ 2) < 0) ∧
        (|inner ℝ q₀ D_O| < 1 → ∀ t : ℝ, -(‖loheRHS (q_O t) (-D_O)‖ ^ 2) < 0) ∧
        (-1 < inner ℝ q₀ D_S →
          Tendsto q_S atTop (nhds (vecToQuat z_S)) ∧
          Tendsto (fun t => quatBondEnergy (q_S t) D_S) atTop (nhds (-1))) ∧
        (-1 < inner ℝ q₀ D_O →
          Tendsto q_O atTop (nhds (vecToQuat z_O)) ∧
          Tendsto (fun t => quatBondEnergy (q_O t) D_O) atTop (nhds (-1))) ∧
        ‖vecToQuat z_S - vecToQuat z_O‖ ^ 2 = vecNormSq (z_S - z_O) ∧
        (∀ (w w_R : ℝ),
          let D_bag_SRO := vecToQuat (flatBag w w_R w z_S z_R z_O)
          let D_bag_ORS := vecToQuat (flatBag w w_R w z_O z_R z_S)
          D_bag_SRO = D_bag_ORS ∧
          (∀ q : ℍ, loheRHS q (-D_bag_SRO) = loheRHS q (-D_bag_ORS) ∧
            quatBondEnergy q D_bag_SRO = quatBondEnergy q D_bag_ORS) ∧
          (∀ t : ℝ, loheDriveCurve q₀ D_bag_SRO t = loheDriveCurve q₀ D_bag_ORS t))) ∧
     (let z_S : Fin 4 → ℝ := ![1, 0, 0, 0]
      let z_R : Fin 4 → ℝ := ![0, 1, 0, 0]
      let z_O : Fin 4 → ℝ := ![0, 0, 1, 0]
      let D_SRO_0 := clausePhaseDrive roleKeys4 z_S z_R z_O 0
      let D_ORS_0 := clausePhaseDrive roleKeys4 z_O z_R z_S 0
      let D_SRO_2 := clausePhaseDrive roleKeys4 z_S z_R z_O 2
      D_SRO_0 = qBasis 0 ∧
      D_ORS_0 = qBasis 2 ∧
      D_SRO_2 = qBasis 2 ∧
      loheRHS (qBasis 3) (-D_SRO_0) = qBasis 0 ∧
      loheRHS (qBasis 3) (-D_ORS_0) = qBasis 2 ∧
      ‖loheRHS (qBasis 3) (-D_SRO_0) - loheRHS (qBasis 3) (-D_ORS_0)‖ ^ 2 = 2 ∧
      ZeroNNFrontier.frobSq (clauseBind roleKeys4 z_S z_R z_O - clauseBind roleKeys4 z_O z_R z_S) = 4 ∧
      Tendsto (loheDriveCurve (qBasis 3) D_SRO_0) atTop (nhds (qBasis 0)) ∧
      Tendsto (loheDriveCurve (qBasis 3) D_SRO_2) atTop (nhds (qBasis 2)) ∧
      Tendsto (loheDriveCurve (qBasis 3) D_ORS_0) atTop (nhds (qBasis 2)))) :=
  ⟨thm1_partA_flatBag_blindness, thm1_partB_orthogonal_role_binding,
    thm1_partC_anaphoric_pauli, thm1_partD_lohe_rooting⟩

end ClauseRoleBindingAndAnaphoricPauli

/-! ============================================================================
    SECTION 2 — THEOREM 2: SYNTAX-CONFIDENCE-GATED MIND MIXTURE, ADDITIVE GIBBS
    FLIP PREVENTION, & DISTRIBUTIONAL CLASS SUPPORT-INTERSECTION ESCAPE
    ============================================================================ -/

section ConfidenceGatedPoEAndClassSupportEscape

/-- Dual-regime syntax-confidence gate assigning conservative Mind weight `α_closed` on
confident closed grammatical slots (`δ_thresh ≤ δ`) and expressive Mind weight `α_open` on
open content slots (`δ < δ_thresh`). -/
noncomputable def syntaxConfGate (δ_thresh α_closed α_open δ : ℝ) : ℝ :=
  if δ_thresh ≤ δ then α_closed else α_open

/-- Distributional syntax class factorization `p_class(w) = ∑_k P_ctx(k) * P_emit(w | k)`. -/
def classSyntaxDist {V K : ℕ} (P_ctx : Fin K → ℝ) (P_emit : Fin K → Fin V → ℝ) (w : Fin V) : ℝ :=
  ∑ k : Fin K, P_ctx k * P_emit k w

/-- Class-lifted syntax distribution `(1 - η) * p_ngram + η * p_class`
(identically `linearMix p_ngram (classSyntaxDist P_ctx P_emit) η`). -/
def classLiftedSyntax {V K : ℕ} (p_ngram : Fin V → ℝ) (P_ctx : Fin K → ℝ)
    (P_emit : Fin K → Fin V → ℝ) (η : ℝ) (w : Fin V) : ℝ :=
  linearMix p_ngram (classSyntaxDist P_ctx P_emit) η w

/-- Concrete 3-token closed-slot grammatical distribution `![3/4, 1/8, 1/8]`
(`0 = grammatical winner "825"`, `1 = semantic rival "mushroom"`, `2 = filler`; top-1 gap `5/8`). -/
noncomputable def closedSlotSyn3 : Fin 3 → ℝ :=
  ![3 / 4, 1 / 8, 1 / 8]

/-- Concrete 3-token open-slot distribution `![1/2, 1/4, 1/4]`
(`0 = syntax slight leader`, `1 = Mind target`, `2 = filler`; top-1 gap `1/4`). -/
noncomputable def openSlotSyn3 : Fin 3 → ℝ :=
  ![1 / 2, 1 / 4, 1 / 4]

/-- Concrete 3-token open-slot Mind distribution `![1/10, 4/5, 1/10]` (`Δ_mind = 7/10`). -/
noncomputable def openSlotMind3 : Fin 3 → ℝ :=
  ![1 / 10, 4 / 5, 1 / 10]

/-- Concrete 3-token closed-slot adversarial alignment vectors (`u 0 = ![0], u 1 = ![10], u 2 = ![0]`). -/
noncomputable def closedSlotAlign3 : Fin 3 → Fin 1 → ℝ :=
  ![![0], ![10], ![0]]

/-- Concrete 3-token open-slot alignment vectors (`u 0 = ![0], u 1 = ![1], u 2 = ![0]`). -/
noncomputable def openSlotAlign3 : Fin 3 → Fin 1 → ℝ :=
  ![![0], ![1], ![0]]

private lemma closed_threshold_mono {δ₁ δ₂ : ℝ} (h₁ : 0 < δ₁) (hle : δ₁ ≤ δ₂) :
    δ₁ / (δ₁ + 1) ≤ δ₂ / (δ₂ + 1) := by
  have hd1 : 0 < δ₁ + 1 := by linarith
  have hd2 : 0 < δ₂ + 1 := by linarith
  rw [div_le_div_iff₀ hd1 hd2]
  nlinarith

private lemma thm2_partA_a1 {V_c V_o D_c D_o : ℕ}
    (p_c : Fin V_c → ℝ) (b_c : Fin D_c → ℝ) (u_c : Fin V_c → Fin D_c → ℝ) (w_syn w_bad : Fin V_c)
    (p_o : Fin V_o → ℝ) (b_o : Fin D_o → ℝ) (u_o : Fin V_o → Fin D_o → ℝ) (w_oth w_mind : Fin V_o)
    (hpc : IsPosProbDist p_c) (hpo : IsPosProbDist p_o)
    (huc : dotProduct b_c (u_c w_syn) < dotProduct b_c (u_c w_bad))
    (huo : dotProduct b_o (u_o w_oth) < dotProduct b_o (u_o w_mind))
    (hle : gibbsFlipBeta p_c b_c u_c w_syn w_bad ≤ gibbsFlipBeta p_o b_o u_o w_oth w_mind)
    (β : ℝ)
    (hopen : geomContextProb p_o β b_o u_o w_oth < geomContextProb p_o β b_o u_o w_mind) :
    geomContextProb p_c β b_c u_c w_syn < geomContextProb p_c β b_c u_c w_bad := by
  have hflip_o := (mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.2.2.1
    p_o b_o u_o w_oth w_mind hpo huo).2.2.2.1 β
  have hflip_c := (mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.2.2.1
    p_c b_c u_c w_syn w_bad hpc huc).2.2.2.1 β
  exact hflip_c.1.mpr (lt_of_le_of_lt hle (hflip_o.1.mp hopen))

private lemma thm2_partA_a2 {V_c V_o : ℕ} (p_c : Fin V_c → ℝ) (w_syn : Fin V_c)
    (p_o p_mind_o : Fin V_o → ℝ) (w_mind : Fin V_o)
    (δ_thresh δ_c δ_o Δ_mind α_c α_o : ℝ)
    (hpc : IsProbDist p_c) (hpo : IsProbDist p_o) (hpmo : IsProbDist p_mind_o)
    (hδt : 0 < δ_thresh) (hδc_ge : δ_thresh ≤ δ_c)
    (hgap_c : ∀ w : Fin V_c, w ≠ w_syn → δ_c ≤ p_c w_syn - p_c w)
    (hδo_nn : 0 ≤ δ_o) (hδo_lt : δ_o < δ_thresh) (hΔm : 0 < Δ_mind)
    (hgap_o : ∀ w : Fin V_o, w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o)
    (hmind_o : ∀ w : Fin V_o, w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w)
    (hαc0 : 0 ≤ α_c) (hαc_lt : α_c < δ_thresh / (δ_thresh + 1))
    (hαo_gt : δ_o / (δ_o + Δ_mind) < α_o) (hαo_le : α_o ≤ 1) :
    let α_closed := syntaxConfGate δ_thresh α_c α_o δ_c
    let α_open := syntaxConfGate δ_thresh α_c α_o δ_o
    α_closed = α_c ∧ α_open = α_o ∧
    (∀ (p_mind_c : Fin V_c → ℝ), IsProbDist p_mind_c →
      IsProbDist (linearMix p_c p_mind_c α_closed) ∧
      ∀ w : Fin V_c, w ≠ w_syn →
        linearMix p_c p_mind_c α_closed w < linearMix p_c p_mind_c α_closed w_syn) ∧
    (IsProbDist (linearMix p_o p_mind_o α_open) ∧
     ∀ w : Fin V_o, w ≠ w_mind →
       linearMix p_o p_mind_o α_open w < linearMix p_o p_mind_o α_open w_mind) ∧
    (∀ w_r : Fin V_o, p_o w_r - p_o w_mind = δ_o → p_mind_o w_mind - p_mind_o w_r = Δ_mind →
      ∀ α : ℝ,
        linearMix p_o p_mind_o α w_r < linearMix p_o p_mind_o α w_mind ↔
          δ_o / (δ_o + Δ_mind) < α) := by
  dsimp only
  have hgate_c : syntaxConfGate δ_thresh α_c α_o δ_c = α_c := by
    unfold syntaxConfGate; exact if_pos hδc_ge
  have hgate_o : syntaxConfGate δ_thresh α_c α_o δ_o = α_o := by
    unfold syntaxConfGate; exact if_neg (not_le.mpr hδo_lt)
  have hδc_pos : 0 < δ_c := lt_of_lt_of_le hδt hδc_ge
  have hαc_lt_c : α_c < δ_c / (δ_c + 1) :=
    lt_of_lt_of_le hαc_lt (closed_threshold_mono hδt hδc_ge)
  have hαc_le1 : α_c ≤ 1 := by
    have h1 : δ_c / (δ_c + 1) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
    linarith
  have hαo_nn : 0 ≤ α_o := le_trans (div_nonneg hδo_nn (by linarith)) hαo_gt.le
  refine ⟨hgate_c, hgate_o, ?_, ?_, ?_⟩
  · intro p_mind_c hpmc
    rw [hgate_c]
    have hdist := (mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.1
      p_c p_mind_c α_c).2.1 hpc hpmc hαc0 hαc_le1
    have hpres := ((mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.1
      p_c w_syn hpc).2 δ_c hδc_pos hgap_c).2.1 p_mind_c α_c hpmc hαc0 hαc_lt_c
    exact ⟨hdist, hpres⟩
  · rw [hgate_o]
    refine ⟨(mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.1
        p_o p_mind_o α_o).2.1 hpo hpmo hαo_nn hαo_le, fun w hw => ?_⟩
    unfold linearMix
    have h1 : p_o w - p_o w_mind ≤ δ_o := hgap_o w hw
    have h2 : Δ_mind ≤ p_mind_o w_mind - p_mind_o w := hmind_o w hw
    have h3 : δ_o < α_o * (δ_o + Δ_mind) := (div_lt_iff₀ (by linarith)).mp hαo_gt
    nlinarith
  · intro w_r hwr_o hwr_m α
    unfold linearMix
    have hdiff : ((1 - α) * p_o w_mind + α * p_mind_o w_mind) -
        ((1 - α) * p_o w_r + α * p_mind_o w_r) = α * (δ_o + Δ_mind) - δ_o := by
      linear_combination (α - 1) * hwr_o + α * hwr_m
    rw [← sub_pos, hdiff, sub_pos, div_lt_iff₀ (by linarith)]

private lemma thm2_partA_dual_regime_gate :
    -- (a1) Global additive Gibbs tilt impossibility whenever gibbsFlipBeta_closed ≤ gibbsFlipBeta_open
    (∀ {V_c V_o D_c D_o : ℕ} (p_c : Fin V_c → ℝ) (b_c : Fin D_c → ℝ) (u_c : Fin V_c → Fin D_c → ℝ)
        (w_syn w_bad : Fin V_c)
        (p_o : Fin V_o → ℝ) (b_o : Fin D_o → ℝ) (u_o : Fin V_o → Fin D_o → ℝ)
        (w_oth w_mind : Fin V_o),
      IsPosProbDist p_c → IsPosProbDist p_o →
      dotProduct b_c (u_c w_syn) < dotProduct b_c (u_c w_bad) →
      dotProduct b_o (u_o w_oth) < dotProduct b_o (u_o w_mind) →
      gibbsFlipBeta p_c b_c u_c w_syn w_bad ≤ gibbsFlipBeta p_o b_o u_o w_oth w_mind →
      ∀ β : ℝ,
        geomContextProb p_o β b_o u_o w_oth < geomContextProb p_o β b_o u_o w_mind →
        geomContextProb p_c β b_c u_c w_syn < geomContextProb p_c β b_c u_c w_bad) ∧
    -- (a2) Exact open-slot mixture dominance & sharpness iff + simultaneous dual-regime gate law
    (∀ {V_c V_o : ℕ} (p_c : Fin V_c → ℝ) (w_syn : Fin V_c)
        (p_o p_mind_o : Fin V_o → ℝ) (w_mind : Fin V_o)
        (δ_thresh δ_c δ_o Δ_mind α_c α_o : ℝ),
      IsProbDist p_c → IsProbDist p_o → IsProbDist p_mind_o →
      0 < δ_thresh → δ_thresh ≤ δ_c →
      (∀ w : Fin V_c, w ≠ w_syn → δ_c ≤ p_c w_syn - p_c w) →
      0 ≤ δ_o → δ_o < δ_thresh → 0 < Δ_mind →
      (∀ w : Fin V_o, w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o) →
      (∀ w : Fin V_o, w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w) →
      0 ≤ α_c → α_c < δ_thresh / (δ_thresh + 1) →
      δ_o / (δ_o + Δ_mind) < α_o → α_o ≤ 1 →
      let α_closed := syntaxConfGate δ_thresh α_c α_o δ_c
      let α_open := syntaxConfGate δ_thresh α_c α_o δ_o
      α_closed = α_c ∧ α_open = α_o ∧
      (∀ (p_mind_c : Fin V_c → ℝ), IsProbDist p_mind_c →
        IsProbDist (linearMix p_c p_mind_c α_closed) ∧
        ∀ w : Fin V_c, w ≠ w_syn →
          linearMix p_c p_mind_c α_closed w < linearMix p_c p_mind_c α_closed w_syn) ∧
      (IsProbDist (linearMix p_o p_mind_o α_open) ∧
       ∀ w : Fin V_o, w ≠ w_mind →
         linearMix p_o p_mind_o α_open w < linearMix p_o p_mind_o α_open w_mind) ∧
      (∀ w_r : Fin V_o, p_o w_r - p_o w_mind = δ_o → p_mind_o w_mind - p_mind_o w_r = Δ_mind →
        ∀ α : ℝ,
          linearMix p_o p_mind_o α w_r < linearMix p_o p_mind_o α w_mind ↔
            δ_o / (δ_o + Δ_mind) < α)) ∧
    -- (a3) Concrete 3-token rational witness ("Air Rhodesia flight → 825 vs mushroom")
    (IsPosProbDist closedSlotSyn3 ∧
     IsPosProbDist openSlotSyn3 ∧
     IsProbDist openSlotMind3 ∧
     gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 = Real.log 6 / 10 ∧
     gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 2 ∧
     gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 <
       gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 ∧
     (∀ β : ℝ,
       geomContextProb openSlotSyn3 β ![1] openSlotAlign3 0 <
         geomContextProb openSlotSyn3 β ![1] openSlotAlign3 1 →
       geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 0 <
         geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 1) ∧
     (∀ (p_mind_c : Fin 3 → ℝ), IsProbDist p_mind_c →
       ∀ w : Fin 3, w ≠ 0 →
         linearMix closedSlotSyn3 p_mind_c (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (5 / 8)) w <
           linearMix closedSlotSyn3 p_mind_c (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (5 / 8)) 0) ∧
     (∀ w : Fin 3, w ≠ 1 →
       linearMix openSlotSyn3 openSlotMind3 (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (1 / 4)) w <
         linearMix openSlotSyn3 openSlotMind3 (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (1 / 4)) 1)) := by
  refine ⟨fun p_c b_c u_c w_syn w_bad p_o b_o u_o w_oth w_mind hpc hpo huc huo hle β hopen =>
      thm2_partA_a1 p_c b_c u_c w_syn w_bad p_o b_o u_o w_oth w_mind hpc hpo huc huo hle β hopen,
    fun p_c w_syn p_o p_mind_o w_mind δ_thresh δ_c δ_o Δ_mind α_c α_o
        hpc hpo hpmo hδt hδc_ge hgap_c hδo_nn hδo_lt hΔm hgap_o hmind_o hαc0 hαc_lt hαo_gt hαo_le =>
      thm2_partA_a2 p_c w_syn p_o p_mind_o w_mind δ_thresh δ_c δ_o Δ_mind α_c α_o
        hpc hpo hpmo hδt hδc_ge hgap_c hδo_nn hδo_lt hΔm hgap_o hmind_o hαc0 hαc_lt hαo_gt hαo_le, ?_⟩
  have hpc : IsPosProbDist closedSlotSyn3 := by
    refine ⟨fun w => by fin_cases w <;> norm_num [closedSlotSyn3], ?_⟩
    simp [closedSlotSyn3, Fin.sum_univ_three]; norm_num
  have hpo : IsPosProbDist openSlotSyn3 := by
    refine ⟨fun w => by fin_cases w <;> norm_num [openSlotSyn3], ?_⟩
    simp [openSlotSyn3, Fin.sum_univ_three]; norm_num
  have hpmo : IsProbDist openSlotMind3 := by
    refine ⟨fun w => by fin_cases w <;> norm_num [openSlotMind3], ?_⟩
    simp [openSlotMind3, Fin.sum_univ_three]; norm_num
  have hβc : gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 = Real.log 6 / 10 := by
    unfold gibbsFlipBeta
    simp [closedSlotSyn3, closedSlotAlign3, dotProduct]
    norm_num
  have hβo : gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 2 := by
    unfold gibbsFlipBeta
    simp [openSlotSyn3, openSlotAlign3, dotProduct]
    norm_num
  have hβlt : gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 <
      gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 := by
    rw [hβc, hβo]
    rw [div_lt_iff₀ (by norm_num : (0 : ℝ) < 10)]
    have h10 : Real.log 2 * 10 = Real.log ((2 : ℝ) ^ (10 : ℕ)) := by
      rw [Real.log_pow]; ring
    rw [h10]
    exact Real.log_lt_log (by norm_num) (by norm_num)
  have huc : dotProduct (![1] : Fin 1 → ℝ) (closedSlotAlign3 0) <
      dotProduct (![1] : Fin 1 → ℝ) (closedSlotAlign3 1) := by
    simp [closedSlotAlign3, dotProduct]
  have huo : dotProduct (![1] : Fin 1 → ℝ) (openSlotAlign3 0) <
      dotProduct (![1] : Fin 1 → ℝ) (openSlotAlign3 1) := by
    simp [openSlotAlign3, dotProduct]
  have hdual := thm2_partA_a2 closedSlotSyn3 0 openSlotSyn3 openSlotMind3 1
    (1 / 2) (5 / 8) (1 / 4) (7 / 10) (1 / 4) (3 / 4)
    ⟨fun w => (hpc.1 w).le, hpc.2⟩ ⟨fun w => (hpo.1 w).le, hpo.2⟩ hpmo
    (by norm_num) (by norm_num)
    (fun w hw => by fin_cases w; exact absurd rfl hw; norm_num [closedSlotSyn3]; norm_num [closedSlotSyn3])
    (by norm_num) (by norm_num) (by norm_num)
    (fun w hw => by fin_cases w; norm_num [openSlotSyn3]; exact absurd rfl hw; norm_num [openSlotSyn3])
    (fun w hw => by fin_cases w; norm_num [openSlotMind3]; exact absurd rfl hw; norm_num [openSlotMind3])
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  refine ⟨hpc, hpo, hpmo, hβc, hβo, hβlt,
    fun β hopen => thm2_partA_a1 closedSlotSyn3 ![1] closedSlotAlign3 0 1 openSlotSyn3 ![1] openSlotAlign3 0 1
      hpc hpo huc huo hβlt.le β hopen,
    fun p_mind_c hpmc => (hdual.2.2.1 p_mind_c hpmc).2, hdual.2.2.2.1.2⟩

private lemma thm2_partB_class_support_escape :
    (∀ {V K : ℕ} (p_ngram p_mind : Fin V → ℝ) (P_ctx : Fin K → ℝ) (P_emit : Fin K → Fin V → ℝ)
        (α_exp : Fin 2 → ℝ) (η : ℝ) (w_novel : Fin V),
      IsProbDist p_ngram → IsProbDist p_mind → IsProbDist P_ctx → (∀ k : Fin K, IsProbDist (P_emit k)) →
      0 < α_exp 0 → 0 < α_exp 1 → 0 < η → η < 1 →
      let p_class := classSyntaxDist P_ctx P_emit
      let p_smooth := classLiftedSyntax p_ngram P_ctx P_emit η
      IsProbDist p_class ∧
      IsProbDist p_smooth ∧
      -- (b1) Pure word-level n-gram PoE veto on support hole p_ngram w_novel = 0
      (p_ngram w_novel = 0 →
        poeUnnorm α_exp ![p_ngram, p_mind] w_novel = 0 ∧
        (0 < poeZ α_exp ![p_ngram, p_mind] → poeNorm α_exp ![p_ngram, p_mind] w_novel = 0)) ∧
      -- (b2) Exact distributional class support characterization
      (0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) ∧
      (p_ngram w_novel = 0 →
        (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel)) ∧
      -- (b3) Support-intersection escape + finite cross-entropy bound
      (∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
        0 < p_smooth w_novel ∧
        0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
        0 < poeZ α_exp ![p_smooth, p_mind] ∧
        0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
        -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel)) ∧
      -- (b4) Converse: genuinely ungrammatical tokens remain strictly vetoed by PoE
      (p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
        p_smooth w_novel = 0 ∧
        poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
        poeNorm α_exp ![p_smooth, p_mind] w_novel = 0)) ∧
    -- Concrete 3-token, 2-class rational witness: seen noun 0, novel valid noun 1, ungrammatical verb 2
    (let p_ng : Fin 3 → ℝ := ![1, 0, 0]
     let P_c : Fin 2 → ℝ := ![1, 0]
     let P_e : Fin 2 → Fin 3 → ℝ := ![ ![1 / 2, 1 / 2, 0], ![0, 0, 1] ]
     let p_m : Fin 3 → ℝ := ![1 / 5, 3 / 5, 1 / 5]
     let α_e : Fin 2 → ℝ := ![1 / 2, 1 / 2]
     let p_sm := classLiftedSyntax p_ng P_c P_e (1 / 5)
     poeUnnorm α_e ![p_ng, p_m] 1 = 0 ∧
     poeNorm α_e ![p_ng, p_m] 1 = 0 ∧
     p_sm 1 = 1 / 10 ∧
     0 < poeUnnorm α_e ![p_sm, p_m] 1 ∧
     0 < poeNorm α_e ![p_sm, p_m] 1 ∧
     -Real.log (p_sm 1) = Real.log 10 ∧
     p_sm 2 = 0 ∧
     poeUnnorm α_e ![p_sm, p_m] 2 = 0 ∧
     poeNorm α_e ![p_sm, p_m] 2 = 0) := by
  have hm31_poe := boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening.1
  have hgen : ∀ {V K : ℕ} (p_ngram p_mind : Fin V → ℝ) (P_ctx : Fin K → ℝ) (P_emit : Fin K → Fin V → ℝ)
      (α_exp : Fin 2 → ℝ) (η : ℝ) (w_novel : Fin V),
      IsProbDist p_ngram → IsProbDist p_mind → IsProbDist P_ctx → (∀ k : Fin K, IsProbDist (P_emit k)) →
      0 < α_exp 0 → 0 < α_exp 1 → 0 < η → η < 1 →
      let p_class := classSyntaxDist P_ctx P_emit
      let p_smooth := classLiftedSyntax p_ngram P_ctx P_emit η
      IsProbDist p_class ∧
      IsProbDist p_smooth ∧
      (p_ngram w_novel = 0 →
        poeUnnorm α_exp ![p_ngram, p_mind] w_novel = 0 ∧
        (0 < poeZ α_exp ![p_ngram, p_mind] → poeNorm α_exp ![p_ngram, p_mind] w_novel = 0)) ∧
      (0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) ∧
      (p_ngram w_novel = 0 →
        (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel)) ∧
      (∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
        0 < p_smooth w_novel ∧
        0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
        0 < poeZ α_exp ![p_smooth, p_mind] ∧
        0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
        -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel)) ∧
      (p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
        p_smooth w_novel = 0 ∧
        poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
        poeNorm α_exp ![p_smooth, p_mind] w_novel = 0) := by
    intro V K p_ngram p_mind P_ctx P_emit α_exp η w_novel
      hng hmd hctx hemit hα0 hα1 hη0 hη1
    dsimp only
    set p_class := classSyntaxDist P_ctx P_emit
    set p_smooth := classLiftedSyntax p_ngram P_ctx P_emit η
    have hα_pos : ∀ j : Fin 2, 0 < α_exp j := fun j => by fin_cases j <;> assumption
    have hp_class : IsProbDist p_class := by
      refine ⟨fun w => Finset.sum_nonneg fun k _ => mul_nonneg (hctx.1 k) ((hemit k).1 w), ?_⟩
      unfold p_class classSyntaxDist
      rw [Finset.sum_comm]
      have h1 : (∑ k : Fin K, ∑ w : Fin V, P_ctx k * P_emit k w) =
          ∑ k : Fin K, P_ctx k * (∑ w : Fin V, P_emit k w) :=
        Finset.sum_congr rfl fun k _ => (Finset.mul_sum _ _ _).symm
      rw [h1]
      simp_rw [fun k => (hemit k).2, mul_one]
      exact hctx.2
    have hp_smooth : IsProbDist p_smooth := by
      refine ⟨fun w => add_nonneg (mul_nonneg (by linarith) (hng.1 w))
          (mul_nonneg hη0.le (hp_class.1 w)), ?_⟩
      unfold p_smooth classLiftedSyntax linearMix
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hng.2, hp_class.2]
      ring
    have hveto_ng : p_ngram w_novel = 0 →
        poeUnnorm α_exp ![p_ngram, p_mind] w_novel = 0 ∧
        (0 < poeZ α_exp ![p_ngram, p_mind] → poeNorm α_exp ![p_ngram, p_mind] w_novel = 0) := by
      intro h0
      have hnn : ∀ j : Fin 2, 0 ≤ (![p_ngram, p_mind] : Fin 2 → Fin V → ℝ) j w_novel := fun j => by
        fin_cases j; exact hng.1 w_novel; exact hmd.1 w_novel
      have hu : poeUnnorm α_exp ![p_ngram, p_mind] w_novel = 0 :=
        hm31_poe.2.2.1 α_exp ![p_ngram, p_mind] w_novel hα_pos hnn ⟨0, h0⟩
      exact ⟨hu, fun _ => by unfold poeNorm; rw [hu, zero_div]⟩
    have hclass_iff : 0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel := by
      unfold p_class classSyntaxDist
      constructor
      · intro hpos
        by_contra hno
        push Not at hno
        have hz : ∑ k : Fin K, P_ctx k * P_emit k w_novel = 0 := by
          refine Finset.sum_eq_zero fun k _ => ?_
          rcases (hctx.1 k).eq_or_lt with h0 | hkpos
          · rw [← h0, zero_mul]
          · have hle := hno k hkpos
            have he0 : P_emit k w_novel = 0 := le_antisymm hle ((hemit k).1 w_novel)
            rw [he0, mul_zero]
        linarith
      · rintro ⟨k, hck, hek⟩
        have hterm : 0 < P_ctx k * P_emit k w_novel := mul_pos hck hek
        have hle : P_ctx k * P_emit k w_novel ≤ ∑ j : Fin K, P_ctx j * P_emit j w_novel :=
          Finset.single_le_sum (fun j _ => mul_nonneg (hctx.1 j) ((hemit j).1 w_novel))
            (Finset.mem_univ k)
        linarith
    have hsmooth_iff : p_ngram w_novel = 0 →
        (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) := by
      intro h0
      have heq : p_smooth w_novel = η * p_class w_novel := by
        unfold p_smooth classLiftedSyntax linearMix; rw [h0, mul_zero, zero_add]
      rw [heq, ← hclass_iff]
      exact ⟨fun h => pos_of_mul_pos_right h hη0.le, fun h => mul_pos hη0 h⟩
    have hescape : ∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
        0 < p_smooth w_novel ∧
        0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
        0 < poeZ α_exp ![p_smooth, p_mind] ∧
        0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
        -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel) := by
      intro k_star hck hek hmd_pos
      have hterm_pos : 0 < η * P_ctx k_star * P_emit k_star w_novel := by positivity
      have hclass_ge : P_ctx k_star * P_emit k_star w_novel ≤ p_class w_novel :=
        Finset.single_le_sum (fun j _ => mul_nonneg (hctx.1 j) ((hemit j).1 w_novel))
          (Finset.mem_univ k_star)
      have hsmooth_ge : η * P_ctx k_star * P_emit k_star w_novel ≤ p_smooth w_novel := by
        unfold p_smooth classLiftedSyntax linearMix
        have hng_nn : 0 ≤ (1 - η) * p_ngram w_novel := mul_nonneg (by linarith) (hng.1 w_novel)
        have h1 : η * (P_ctx k_star * P_emit k_star w_novel) ≤ η * p_class w_novel :=
          mul_le_mul_of_nonneg_left hclass_ge hη0.le
        linarith
      have hsm_pos : 0 < p_smooth w_novel := lt_of_lt_of_le hterm_pos hsmooth_ge
      have hnn_sm : ∀ j : Fin 2, 0 ≤ (![p_smooth, p_mind] : Fin 2 → Fin V → ℝ) j w_novel := fun j => by
        fin_cases j; exact hp_smooth.1 w_novel; exact hmd.1 w_novel
      have hpoe_pos : 0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel :=
        (hm31_poe.2.1 α_exp ![p_smooth, p_mind] w_novel hα_pos hnn_sm).mpr fun j => by
          fin_cases j; exact hsm_pos; exact hmd_pos
      have hZ_ge : poeUnnorm α_exp ![p_smooth, p_mind] w_novel ≤ poeZ α_exp ![p_smooth, p_mind] := by
        refine Finset.single_le_sum (fun x _ => ?_) (Finset.mem_univ w_novel)
        unfold poeUnnorm
        exact Finset.prod_nonneg fun j _ =>
          Real.rpow_nonneg (by fin_cases j; exact hp_smooth.1 x; exact hmd.1 x) _
      have hZ_pos : 0 < poeZ α_exp ![p_smooth, p_mind] := lt_of_lt_of_le hpoe_pos hZ_ge
      have hnorm_pos : 0 < poeNorm α_exp ![p_smooth, p_mind] w_novel := div_pos hpoe_pos hZ_pos
      have hce : -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel) := by
        have hlog := Real.log_le_log hterm_pos hsmooth_ge
        linarith
      exact ⟨hsm_pos, hpoe_pos, hZ_pos, hnorm_pos, hce⟩
    have hconv : p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
        p_smooth w_novel = 0 ∧
        poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
        poeNorm α_exp ![p_smooth, p_mind] w_novel = 0 := by
      intro h0 hforbid
      have hc0 : p_class w_novel = 0 := by
        unfold p_class classSyntaxDist
        refine Finset.sum_eq_zero fun k _ => ?_
        rcases hforbid k with h1 | h2
        · rw [h1, zero_mul]
        · rw [h2, mul_zero]
      have hsm0 : p_smooth w_novel = 0 := by
        change (1 - η) * p_ngram w_novel + η * p_class w_novel = 0
        rw [h0, hc0]; ring
      have hnn_sm : ∀ j : Fin 2, 0 ≤ (![p_smooth, p_mind] : Fin 2 → Fin V → ℝ) j w_novel := fun j => by
        fin_cases j; exact hp_smooth.1 w_novel; exact hmd.1 w_novel
      have hu0 : poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 :=
        hm31_poe.2.2.1 α_exp ![p_smooth, p_mind] w_novel hα_pos hnn_sm ⟨0, hsm0⟩
      exact ⟨hsm0, hu0, by unfold poeNorm; rw [hu0, zero_div]⟩
    exact ⟨hp_class, hp_smooth, hveto_ng, hclass_iff, hsmooth_iff, hescape, hconv⟩
  refine ⟨hgen, ?_⟩
  dsimp only
  set p_ng : Fin 3 → ℝ := ![1, 0, 0]
  set P_c : Fin 2 → ℝ := ![1, 0]
  set P_e : Fin 2 → Fin 3 → ℝ := ![ ![1 / 2, 1 / 2, 0], ![0, 0, 1] ]
  set p_m : Fin 3 → ℝ := ![1 / 5, 3 / 5, 1 / 5]
  set α_e : Fin 2 → ℝ := ![1 / 2, 1 / 2]
  have hng_d : IsProbDist p_ng := ⟨fun w => by fin_cases w <;> norm_num [p_ng],
    by simp [p_ng, Fin.sum_univ_three]⟩
  have hpm_d : IsProbDist p_m := ⟨fun w => by fin_cases w <;> norm_num [p_m],
    by simp [p_m, Fin.sum_univ_three]; norm_num⟩
  have hPc_d : IsProbDist P_c := ⟨fun k => by fin_cases k <;> norm_num [P_c],
    by simp [P_c, Fin.sum_univ_two]⟩
  have hPe_d : ∀ k : Fin 2, IsProbDist (P_e k) := fun k => by
    fin_cases k
    · exact ⟨fun w => by fin_cases w <;> norm_num [P_e], by simp [P_e, Fin.sum_univ_three]; norm_num⟩
    · exact ⟨fun w => by fin_cases w <;> norm_num [P_e], by simp [P_e, Fin.sum_univ_three]⟩
  have hg1 := hgen p_ng p_m P_c P_e α_e (1 / 5) 1 hng_d hpm_d hPc_d hPe_d
    (by norm_num [α_e]) (by norm_num [α_e]) (by norm_num) (by norm_num)
  have hg2 := hgen p_ng p_m P_c P_e α_e (1 / 5) 2 hng_d hpm_d hPc_d hPe_d
    (by norm_num [α_e]) (by norm_num [α_e]) (by norm_num) (by norm_num)
  have hveto1 := hg1.2.2.1 (by simp [p_ng])
  have hesc1 := hg1.2.2.2.2.2.1 0 (by norm_num [P_c]) (by norm_num [P_e]) (by norm_num [p_m])
  have hconv2 := hg2.2.2.2.2.2.2 (by simp [p_ng]) (fun k => by fin_cases k <;> simp [P_c, P_e])
  have hsm1 : classLiftedSyntax p_ng P_c P_e (1 / 5) 1 = 1 / 10 := by
    simp [classLiftedSyntax, linearMix, classSyntaxDist, p_ng, P_c, P_e, Fin.sum_univ_two]
    norm_num
  have hce1 : -Real.log (classLiftedSyntax p_ng P_c P_e (1 / 5) 1) = Real.log 10 := by
    rw [hsm1, one_div, Real.log_inv, neg_neg]
  refine ⟨hveto1.1, by unfold poeNorm; rw [hveto1.1, zero_div], hsm1, hesc1.2.1, hesc1.2.2.2.1,
    hce1, hconv2.1, hconv2.2.1, hconv2.2.2⟩

private lemma thm2_partC_lohe_arbitration :
    -- (c1) General linearMix-driven two-oscillator S¹ ⊂ S³ ⊂ ℍ loheRHS competition
    (∀ {V : ℕ} (p_syn p_mind : Fin V → ℝ) (α : ℝ) (w_syn w_mind : Fin V),
      let g1 := linearMix p_syn p_mind α w_syn
      let g2 := linearMix p_syn p_mind α w_mind
      let q := twoOscAmpQuat 1 1 g1 g2
      q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
        (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      HasDerivAt (fun t => (q t).re) ((g1 - g2) / (2 * Real.sqrt 2)) 0 ∧
      (g2 < g1 →
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).imI ^ 2 < (q τ).re ^ 2) ∧
        Tendsto (fun τ => (q τ).re) atTop (nhds 1)) ∧
      (g1 < g2 →
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
        Tendsto (fun τ => (q τ).imI) atTop (nhds 1))) ∧
    -- (c2) Closed-slot un-gated flip vs. confidence-gated preservation + open-slot Mind attraction in loheRHS
    (∀ {V : ℕ} (p_c p_o p_mind_o : Fin V → ℝ) (w_syn w_bad w_oth w_mind : Fin V)
        (δ_thresh δ_c δ_o Δ_mind α_c α_o : ℝ),
      IsProbDist p_c → IsProbDist p_o → IsProbDist p_mind_o →
      w_bad ≠ w_syn → w_oth ≠ w_mind →
      0 < δ_thresh → δ_thresh ≤ δ_c →
      (∀ w : Fin V, w ≠ w_syn → δ_c ≤ p_c w_syn - p_c w) →
      p_c w_syn - p_c w_bad = δ_c →
      0 ≤ δ_o → δ_o < δ_thresh → 0 < Δ_mind →
      (∀ w : Fin V, w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o) →
      (∀ w : Fin V, w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w) →
      0 ≤ α_c → α_c < δ_thresh / (δ_thresh + 1) →
      δ_o / (δ_o + Δ_mind) < α_o → α_o ≤ 1 →
      -- Ungated α_o > δ_c / (δ_c + 1) flips the closed grammatical oscillator under adversarial Mind drive
      (δ_c / (δ_c + 1) < α_o →
        let p_adv : Fin V → ℝ := fun w => if w = w_bad then 1 else 0
        let q_ungated := twoOscAmpQuat 1 1 (linearMix p_c p_adv α_o w_syn) (linearMix p_c p_adv α_o w_bad)
        (∀ τ : ℝ, 0 < τ → (q_ungated τ).re ^ 2 < (q_ungated τ).imI ^ 2) ∧
        Tendsto (fun τ => (q_ungated τ).imI) atTop (nhds 1)) ∧
      -- Confidence-gated closed slot preserves grammatical attractor uniformly over ALL Mind distributions
      (∀ p_mind_c : Fin V → ℝ, IsProbDist p_mind_c →
        let α_gc := syntaxConfGate δ_thresh α_c α_o δ_c
        let q_closed := twoOscAmpQuat 1 1 (linearMix p_c p_mind_c α_gc w_syn) (linearMix p_c p_mind_c α_gc w_bad)
        (∀ τ : ℝ, 0 < τ → (q_closed τ).imI ^ 2 < (q_closed τ).re ^ 2) ∧
        Tendsto (fun τ => (q_closed τ).re) atTop (nhds 1)) ∧
      -- Confidence-gated open slot attracts strictly to the Mind target
      (let α_go := syntaxConfGate δ_thresh α_c α_o δ_o
       let q_open := twoOscAmpQuat 1 1 (linearMix p_o p_mind_o α_go w_oth) (linearMix p_o p_mind_o α_go w_mind)
       (∀ τ : ℝ, 0 < τ → (q_open τ).re ^ 2 < (q_open τ).imI ^ 2) ∧
       Tendsto (fun τ => (q_open τ).imI) atTop (nhds 1))) := by
  have hc1 : ∀ {V : ℕ} (p_syn p_mind : Fin V → ℝ) (α : ℝ) (w_syn w_mind : Fin V),
      let g1 := linearMix p_syn p_mind α w_syn
      let g2 := linearMix p_syn p_mind α w_mind
      let q := twoOscAmpQuat 1 1 g1 g2
      q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
        (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      HasDerivAt (fun t => (q t).re) ((g1 - g2) / (2 * Real.sqrt 2)) 0 ∧
      (g2 < g1 →
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).imI ^ 2 < (q τ).re ^ 2) ∧
        Tendsto (fun τ => (q τ).re) atTop (nhds 1)) ∧
      (g1 < g2 →
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
        Tendsto (fun τ => (q τ).imI) atTop (nhds 1)) := by
    intro V p_syn p_mind α w_syn w_mind
    dsimp only
    set g1 := linearMix p_syn p_mind α w_syn
    set g2 := linearMix p_syn p_mind α w_mind
    have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g1 g2
    have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1) (g1 := g1) (g2 := g2) one_pos one_pos
    have h0 : twoOscAmpQuat 1 1 g1 g2 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ := by
      rw [hcore.1]
      norm_num
    refine ⟨h0, hcore.2.2.1, hcore.2.2.2.1, hcore.2.2.2.2.1, twoOscAmpQuat_re_deriv_zero_w21 g1 g2,
      fun hlt => ?_, fun hlt => ?_⟩
    · refine ⟨hcore.2.2.2.2.2.2.2.1 hlt.ne', fun τ hτ => ?_, (hlim.1 hlt).1⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).1.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.one_lt_exp_iff.mpr (mul_pos (sub_pos.mpr hlt) hτ)
    · refine ⟨hcore.2.2.2.2.2.2.2.1 hlt.ne, fun τ hτ => ?_, (hlim.2 hlt).2⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).2.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.exp_lt_one_iff.mpr (mul_neg_of_neg_of_pos (sub_neg.mpr hlt) hτ)
  refine ⟨hc1, ?_⟩
  intro V p_c p_o p_mind_o w_syn w_bad w_oth w_mind δ_thresh δ_c δ_o Δ_mind α_c α_o
    hpc hpo hpmo hbad_ne hoth_ne hδt hδc_ge hgap_c hgap_eq hδo_nn hδo_lt hΔm hgap_o hmind_o
    hαc0 hαc_lt hαo_gt hαo_le
  have hdual := thm2_partA_dual_regime_gate.2.1 p_c w_syn p_o p_mind_o w_mind
    δ_thresh δ_c δ_o Δ_mind α_c α_o hpc hpo hpmo hδt hδc_ge hgap_c hδo_nn hδo_lt hΔm
    hgap_o hmind_o hαc0 hαc_lt hαo_gt hαo_le
  refine ⟨?_, ?_, ?_⟩
  · intro hαo_big
    dsimp only
    set p_adv : Fin V → ℝ := fun w => if w = w_bad then 1 else 0
    have hflip : linearMix p_c p_adv α_o w_syn < linearMix p_c p_adv α_o w_bad := by
      have hw16b := mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.1 p_c w_syn hpc
      exact ((hw16b.2 δ_c (lt_of_lt_of_le hδt hδc_ge) hgap_c).2.2 w_bad hbad_ne hgap_eq).2.2.1 α_o hαo_big hαo_le
    have h := (hc1 p_c p_adv α_o w_syn w_bad).2.2.2.2.2.2 hflip
    exact ⟨h.2.1, h.2.2⟩
  · intro p_mind_c hpmc
    dsimp only
    have hlt := (hdual.2.2.1 p_mind_c hpmc).2 w_bad hbad_ne
    have h := (hc1 p_c p_mind_c (syntaxConfGate δ_thresh α_c α_o δ_c) w_syn w_bad).2.2.2.2.2.1 hlt
    exact ⟨h.2.1, h.2.2⟩
  · dsimp only
    have hlt := hdual.2.2.2.1.2 w_oth hoth_ne
    have h := (hc1 p_o p_mind_o (syntaxConfGate δ_thresh α_c α_o δ_o) w_oth w_mind).2.2.2.2.2.2 hlt
    exact ⟨h.2.1, h.2.2⟩

/-- **THEOREM 2 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `twoOscMotherEnergy` & `geomContextEnergy`):**
Syntax-Confidence-Gated Mind Mixture, Additive Gibbs Flip Prevention, & Distributional Class
Support-Intersection Escape. -/
theorem confidence_gated_poe_fluency_and_class_support_escape :
    -- (a) Dual-regime syntax-confidence gate vs. fixed global additive Gibbs tilt
    ((∀ {V_c V_o D_c D_o : ℕ} (p_c : Fin V_c → ℝ) (b_c : Fin D_c → ℝ) (u_c : Fin V_c → Fin D_c → ℝ)
          (w_syn w_bad : Fin V_c)
          (p_o : Fin V_o → ℝ) (b_o : Fin D_o → ℝ) (u_o : Fin V_o → Fin D_o → ℝ)
          (w_oth w_mind : Fin V_o),
        IsPosProbDist p_c → IsPosProbDist p_o →
        dotProduct b_c (u_c w_syn) < dotProduct b_c (u_c w_bad) →
        dotProduct b_o (u_o w_oth) < dotProduct b_o (u_o w_mind) →
        gibbsFlipBeta p_c b_c u_c w_syn w_bad ≤ gibbsFlipBeta p_o b_o u_o w_oth w_mind →
        ∀ β : ℝ,
          geomContextProb p_o β b_o u_o w_oth < geomContextProb p_o β b_o u_o w_mind →
          geomContextProb p_c β b_c u_c w_syn < geomContextProb p_c β b_c u_c w_bad) ∧
     (∀ {V_c V_o : ℕ} (p_c : Fin V_c → ℝ) (w_syn : Fin V_c)
          (p_o p_mind_o : Fin V_o → ℝ) (w_mind : Fin V_o)
          (δ_thresh δ_c δ_o Δ_mind α_c α_o : ℝ),
        IsProbDist p_c → IsProbDist p_o → IsProbDist p_mind_o →
        0 < δ_thresh → δ_thresh ≤ δ_c →
        (∀ w : Fin V_c, w ≠ w_syn → δ_c ≤ p_c w_syn - p_c w) →
        0 ≤ δ_o → δ_o < δ_thresh → 0 < Δ_mind →
        (∀ w : Fin V_o, w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o) →
        (∀ w : Fin V_o, w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w) →
        0 ≤ α_c → α_c < δ_thresh / (δ_thresh + 1) →
        δ_o / (δ_o + Δ_mind) < α_o → α_o ≤ 1 →
        let α_closed := syntaxConfGate δ_thresh α_c α_o δ_c
        let α_open := syntaxConfGate δ_thresh α_c α_o δ_o
        α_closed = α_c ∧ α_open = α_o ∧
        (∀ (p_mind_c : Fin V_c → ℝ), IsProbDist p_mind_c →
          IsProbDist (linearMix p_c p_mind_c α_closed) ∧
          ∀ w : Fin V_c, w ≠ w_syn →
            linearMix p_c p_mind_c α_closed w < linearMix p_c p_mind_c α_closed w_syn) ∧
        (IsProbDist (linearMix p_o p_mind_o α_open) ∧
         ∀ w : Fin V_o, w ≠ w_mind →
           linearMix p_o p_mind_o α_open w < linearMix p_o p_mind_o α_open w_mind) ∧
        (∀ w_r : Fin V_o, p_o w_r - p_o w_mind = δ_o → p_mind_o w_mind - p_mind_o w_r = Δ_mind →
          ∀ α : ℝ,
            linearMix p_o p_mind_o α w_r < linearMix p_o p_mind_o α w_mind ↔
              δ_o / (δ_o + Δ_mind) < α)) ∧
     (IsPosProbDist closedSlotSyn3 ∧
      IsPosProbDist openSlotSyn3 ∧
      IsProbDist openSlotMind3 ∧
      gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 = Real.log 6 / 10 ∧
      gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 2 ∧
      gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 <
        gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 ∧
      (∀ β : ℝ,
        geomContextProb openSlotSyn3 β ![1] openSlotAlign3 0 <
          geomContextProb openSlotSyn3 β ![1] openSlotAlign3 1 →
        geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 0 <
          geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 1) ∧
      (∀ (p_mind_c : Fin 3 → ℝ), IsProbDist p_mind_c →
        ∀ w : Fin 3, w ≠ 0 →
          linearMix closedSlotSyn3 p_mind_c (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (5 / 8)) w <
            linearMix closedSlotSyn3 p_mind_c (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (5 / 8)) 0) ∧
      (∀ w : Fin 3, w ≠ 1 →
        linearMix openSlotSyn3 openSlotMind3 (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (1 / 4)) w <
          linearMix openSlotSyn3 openSlotMind3 (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (1 / 4)) 1))) ∧
    -- (b) Distributional class-lifted syntax support-intersection escape
    ((∀ {V K : ℕ} (p_ngram p_mind : Fin V → ℝ) (P_ctx : Fin K → ℝ) (P_emit : Fin K → Fin V → ℝ)
          (α_exp : Fin 2 → ℝ) (η : ℝ) (w_novel : Fin V),
        IsProbDist p_ngram → IsProbDist p_mind → IsProbDist P_ctx → (∀ k : Fin K, IsProbDist (P_emit k)) →
        0 < α_exp 0 → 0 < α_exp 1 → 0 < η → η < 1 →
        let p_class := classSyntaxDist P_ctx P_emit
        let p_smooth := classLiftedSyntax p_ngram P_ctx P_emit η
        IsProbDist p_class ∧
        IsProbDist p_smooth ∧
        (p_ngram w_novel = 0 →
          poeUnnorm α_exp ![p_ngram, p_mind] w_novel = 0 ∧
          (0 < poeZ α_exp ![p_ngram, p_mind] → poeNorm α_exp ![p_ngram, p_mind] w_novel = 0)) ∧
        (0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) ∧
        (p_ngram w_novel = 0 →
          (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel)) ∧
        (∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
          0 < p_smooth w_novel ∧
          0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
          0 < poeZ α_exp ![p_smooth, p_mind] ∧
          0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
          -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel)) ∧
        (p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
          p_smooth w_novel = 0 ∧
          poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
          poeNorm α_exp ![p_smooth, p_mind] w_novel = 0)) ∧
     (let p_ng : Fin 3 → ℝ := ![1, 0, 0]
      let P_c : Fin 2 → ℝ := ![1, 0]
      let P_e : Fin 2 → Fin 3 → ℝ := ![ ![1 / 2, 1 / 2, 0], ![0, 0, 1] ]
      let p_m : Fin 3 → ℝ := ![1 / 5, 3 / 5, 1 / 5]
      let α_e : Fin 2 → ℝ := ![1 / 2, 1 / 2]
      let p_sm := classLiftedSyntax p_ng P_c P_e (1 / 5)
      poeUnnorm α_e ![p_ng, p_m] 1 = 0 ∧
      poeNorm α_e ![p_ng, p_m] 1 = 0 ∧
      p_sm 1 = 1 / 10 ∧
      0 < poeUnnorm α_e ![p_sm, p_m] 1 ∧
      0 < poeNorm α_e ![p_sm, p_m] 1 ∧
      -Real.log (p_sm 1) = Real.log 10 ∧
      p_sm 2 = 0 ∧
      poeUnnorm α_e ![p_sm, p_m] 2 = 0 ∧
      poeNorm α_e ![p_sm, p_m] 2 = 0)) ∧
    -- (c) Genuine S¹ ⊂ S³ ⊂ ℍ loheRHS & MotherPrimitive twoOscMotherEnergy rooting
    ((∀ {V : ℕ} (p_syn p_mind : Fin V → ℝ) (α : ℝ) (w_syn w_mind : Fin V),
        let g1 := linearMix p_syn p_mind α w_syn
        let g2 := linearMix p_syn p_mind α w_mind
        let q := twoOscAmpQuat 1 1 g1 g2
        q 0 = ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩ ∧
        (∀ τ : ℝ, ‖q τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
          (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ) ∧
        HasDerivAt (fun t => (q t).re) ((g1 - g2) / (2 * Real.sqrt 2)) 0 ∧
        (g2 < g1 →
          (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q τ).imI ^ 2 < (q τ).re ^ 2) ∧
          Tendsto (fun τ => (q τ).re) atTop (nhds 1)) ∧
        (g1 < g2 →
          (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
          Tendsto (fun τ => (q τ).imI) atTop (nhds 1))) ∧
     (∀ {V : ℕ} (p_c p_o p_mind_o : Fin V → ℝ) (w_syn w_bad w_oth w_mind : Fin V)
          (δ_thresh δ_c δ_o Δ_mind α_c α_o : ℝ),
        IsProbDist p_c → IsProbDist p_o → IsProbDist p_mind_o →
        w_bad ≠ w_syn → w_oth ≠ w_mind →
        0 < δ_thresh → δ_thresh ≤ δ_c →
        (∀ w : Fin V, w ≠ w_syn → δ_c ≤ p_c w_syn - p_c w) →
        p_c w_syn - p_c w_bad = δ_c →
        0 ≤ δ_o → δ_o < δ_thresh → 0 < Δ_mind →
        (∀ w : Fin V, w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o) →
        (∀ w : Fin V, w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w) →
        0 ≤ α_c → α_c < δ_thresh / (δ_thresh + 1) →
        δ_o / (δ_o + Δ_mind) < α_o → α_o ≤ 1 →
        (δ_c / (δ_c + 1) < α_o →
          let p_adv : Fin V → ℝ := fun w => if w = w_bad then 1 else 0
          let q_ungated := twoOscAmpQuat 1 1 (linearMix p_c p_adv α_o w_syn) (linearMix p_c p_adv α_o w_bad)
          (∀ τ : ℝ, 0 < τ → (q_ungated τ).re ^ 2 < (q_ungated τ).imI ^ 2) ∧
          Tendsto (fun τ => (q_ungated τ).imI) atTop (nhds 1)) ∧
        (∀ p_mind_c : Fin V → ℝ, IsProbDist p_mind_c →
          let α_gc := syntaxConfGate δ_thresh α_c α_o δ_c
          let q_closed := twoOscAmpQuat 1 1 (linearMix p_c p_mind_c α_gc w_syn) (linearMix p_c p_mind_c α_gc w_bad)
          (∀ τ : ℝ, 0 < τ → (q_closed τ).imI ^ 2 < (q_closed τ).re ^ 2) ∧
          Tendsto (fun τ => (q_closed τ).re) atTop (nhds 1)) ∧
        (let α_go := syntaxConfGate δ_thresh α_c α_o δ_o
         let q_open := twoOscAmpQuat 1 1 (linearMix p_o p_mind_o α_go w_oth) (linearMix p_o p_mind_o α_go w_mind)
         (∀ τ : ℝ, 0 < τ → (q_open τ).re ^ 2 < (q_open τ).imI ^ 2) ∧
         Tendsto (fun τ => (q_open τ).imI) atTop (nhds 1)))) :=
  ⟨thm2_partA_dual_regime_gate, thm2_partB_class_support_escape, thm2_partC_lohe_arbitration⟩

end ConfidenceGatedPoEAndClassSupportEscape

/-! ============================================================================
    SECTION 3 — THEOREM 3: NON-LOCAL DISTRACTOR-SEPARATED EPISODIC RETURN VS.
    EXPONENTIAL EMA COLLAPSE & TOKEN-ID UNIGRAM CACHE PENALTY
    ============================================================================ -/

section EpisodicReturnVsEMAAndCache

/-- Document EMA state `s_{t+1} = γ • s_t + (1 - γ) • d_t` starting from Episode-A topic `u_A`,
built directly on Wave 17's `emaSingleSlot` via `lam = 1 - γ`. -/
def docEmaState {D : ℕ} (γ : ℝ) (u_A : Fin D → ℝ) (d : ℕ → Fin D → ℝ) (L : ℕ) : Fin D → ℝ :=
  emaSingleSlot (1 - γ) u_A d L

/-- Explicit closed-form distractor horizon `⌊max 0 (log(ε / C) / log γ)⌋ + 1` beyond which
`C * γ ^ L < ε` holds strictly for `0 < γ < 1, 0 < C, 0 < ε` (ZERO existential erasure). -/
noncomputable def emaCollapseHorizon (γ C ε : ℝ) : ℕ :=
  Nat.floor (max 0 (Real.log (ε / C) / Real.log γ)) + 1

/-- Sliding-window unigram cache empirical frequency over the most recent `W` tokens of a
chronological token stream `stream : List (Fin V)`. -/
noncomputable def windowUnigramDist {V : ℕ} (stream : List (Fin V)) (W : ℕ) (w : Fin V) : ℝ :=
  let win := stream.reverse.take W
  ((win.count w : ℕ) : ℝ) / (win.length : ℝ)

private lemma docEmaState_succ {D : ℕ} (γ : ℝ) (u_A : Fin D → ℝ) (d : ℕ → Fin D → ℝ) (t : ℕ) :
    docEmaState γ u_A d (t + 1) = γ • docEmaState γ u_A d t + (1 - γ) • d t := by
  change (1 - (1 - γ)) • docEmaState γ u_A d t + (1 - γ) • d t =
    γ • docEmaState γ u_A d t + (1 - γ) • d t
  congr 2
  ring

private lemma docEmaState_dot_le {D : ℕ} {γ : ℝ} (hγ0 : 0 < γ) (hγ1 : γ < 1)
    (u_A v : Fin D → ℝ) (d : ℕ → Fin D → ℝ) (hd : ∀ t : ℕ, dotProduct (d t) v ≤ 0) (L : ℕ) :
    dotProduct (docEmaState γ u_A d L) v ≤ γ ^ L * dotProduct u_A v := by
  induction L with
  | zero => simp [docEmaState, emaSingleSlot]
  | succ t ih =>
    rw [docEmaState_succ, add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul,
      smul_eq_mul, pow_succ']
    have h1 : γ * dotProduct (docEmaState γ u_A d t) v ≤ γ * (γ ^ t * dotProduct u_A v) :=
      mul_le_mul_of_nonneg_left ih hγ0.le
    have h2 : (1 - γ) * dotProduct (d t) v ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) (hd t)
    linarith

private lemma docEmaState_expected_ge {V D : ℕ} {γ : ℝ} (hγ0 : 0 < γ) (hγ1 : γ < 1)
    (p_base : Fin V → ℝ) (u_A : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ)
    (hd_exp : ∀ t : ℕ, 0 ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) (L : ℕ) :
    γ ^ L * (∑ v : Fin V, p_base v * dotProduct u_A (u v)) ≤
      ∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d L) (u v) := by
  induction L with
  | zero => simp [docEmaState, emaSingleSlot]
  | succ t ih =>
    have hsplit : (∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d (t + 1)) (u v)) =
        γ * (∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d t) (u v)) +
        (1 - γ) * (∑ v : Fin V, p_base v * dotProduct (d t) (u v)) := by
      have hpt : ∀ v : Fin V,
          p_base v * dotProduct (docEmaState γ u_A d (t + 1)) (u v) =
            γ * (p_base v * dotProduct (docEmaState γ u_A d t) (u v)) +
            (1 - γ) * (p_base v * dotProduct (d t) (u v)) := fun v => by
        rw [docEmaState_succ, add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul,
          smul_eq_mul]
        ring
      simp_rw [hpt, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [hsplit, pow_succ']
    have h1 : γ * (γ ^ t * ∑ v : Fin V, p_base v * dotProduct u_A (u v)) ≤
        γ * ∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d t) (u v) :=
      mul_le_mul_of_nonneg_left ih hγ0.le
    have h2 : 0 ≤ (1 - γ) * ∑ v : Fin V, p_base v * dotProduct (d t) (u v) :=
      mul_nonneg (by linarith) (hd_exp t)
    linarith

private lemma emaCollapseHorizon_spec {γ C ε : ℝ} (hγ0 : 0 < γ) (hγ1 : γ < 1)
    (hC : 0 < C) (hε : 0 < ε) (L : ℕ) (hL : emaCollapseHorizon γ C ε ≤ L) :
    C * γ ^ L < ε := by
  have hlogγ : Real.log γ < 0 := Real.log_neg hγ0 hγ1
  have hfloor : max 0 (Real.log (ε / C) / Real.log γ) < (L : ℝ) := by
    have h1 : (Nat.floor (max 0 (Real.log (ε / C) / Real.log γ)) : ℝ) + 1 ≤ (L : ℝ) := by
      exact_mod_cast hL
    have h2 : max 0 (Real.log (ε / C) / Real.log γ) <
        (Nat.floor (max 0 (Real.log (ε / C) / Real.log γ)) : ℝ) + 1 :=
      Nat.lt_floor_add_one _
    linarith
  have hratio : Real.log (ε / C) / Real.log γ < (L : ℝ) :=
    lt_of_le_of_lt (le_max_right _ _) hfloor
  have hmul_log : (L : ℝ) * Real.log γ < Real.log (ε / C) := by
    have h := (div_lt_iff_of_neg hlogγ).mp hratio
    linarith
  have hexp : γ ^ L < ε / C := by
    have hlhs : γ ^ L = Real.exp ((L : ℝ) * Real.log γ) := by
      rw [← Real.rpow_natCast, Real.rpow_def_of_pos hγ0, mul_comm]
    rw [hlhs, ← Real.exp_log (div_pos hε hC)]
    exact Real.exp_lt_exp.mpr hmul_log
  rw [mul_comm]
  exact (lt_div_iff₀ hC).mp hexp

private lemma finset_sum_list_count_w21 {V : ℕ} (l : List (Fin V)) :
    ∑ w : Fin V, l.count w = l.length := by
  induction l with
  | nil => simp
  | cons a tl ih =>
    simp only [List.count_cons, List.length_cons, beq_iff_eq]
    rw [Finset.sum_add_distrib, ih]
    have h1 : (∑ w : Fin V, if a = w then 1 else 0) = 1 := by
      rw [Finset.sum_eq_single a]
      · simp
      · intro b _ hba; simp [Ne.symm hba]
      · intro ha; exact absurd (Finset.mem_univ a) ha
    omega

private lemma windowUnigramDist_isProbDist {V : ℕ} (stream : List (Fin V)) (W : ℕ)
    (hW : 0 < W) (hlen : W ≤ stream.length) :
    IsProbDist (windowUnigramDist stream W) := by
  set win := stream.reverse.take W
  have hwin_len : win.length = W := by
    dsimp only [win]; rw [List.length_take, List.length_reverse]; omega
  have hwin_pos : (0 : ℝ) < (win.length : ℝ) := by rw [hwin_len]; exact_mod_cast hW
  refine ⟨fun w => div_nonneg (Nat.cast_nonneg _) hwin_pos.le, ?_⟩
  unfold windowUnigramDist
  rw [← Finset.sum_div]
  have hcast : (∑ w : Fin V, ((win.count w : ℕ) : ℝ)) = (win.length : ℝ) := by
    exact_mod_cast finset_sum_list_count_w21 win
  rw [hcast, div_self hwin_pos.ne']

private lemma windowUnigramDist_evicted_zero {V : ℕ} (targets distractors : List (Fin V))
    (W : ℕ) (w_star : Fin V) (hW : W ≤ distractors.length)
    (hdisj : ∀ x ∈ distractors, x ≠ w_star) :
    windowUnigramDist (targets ++ distractors) W w_star = 0 := by
  unfold windowUnigramDist
  dsimp only
  have htake : (targets ++ distractors).reverse.take W = distractors.reverse.take W := by
    rw [List.reverse_append, List.take_append_of_le_length (by rw [List.length_reverse]; exact hW)]
  rw [htake]
  have hnotmem : w_star ∉ distractors.reverse.take W := by
    intro hmem
    have h1 : w_star ∈ distractors.reverse := List.mem_of_mem_take hmem
    have h2 : w_star ∈ distractors := List.mem_reverse.mp h1
    exact hdisj w_star h2 rfl
  rw [List.count_eq_zero.mpr hnotmem]
  simp

private lemma thm3_partA_ema_collapse :
    ∀ {V D : ℕ} (p_base : Fin V → ℝ) (γ β : ℝ) (u_A : Fin D → ℝ)
      (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β →
      dotProduct u_A u_A = 1 →
      (∀ t : ℕ, dotProduct (d t) u_A = 0) →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ 0) →
      (∀ t : ℕ, 0 ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
      let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
      let Δ_align := dotProduct u_A (u w_star) - E_A
      (∀ L : ℕ, dotProduct (docEmaState γ u_A d L) u_A = γ ^ L) ∧
      Tendsto (fun L : ℕ => dotProduct (docEmaState γ u_A d L) u_A) atTop (nhds 0) ∧
      (∀ L : ℕ,
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) ≤ β * Δ_align * γ ^ L) ∧
      (∀ M_u : ℝ, 0 ≤ M_u → (∀ v : Fin V, |dotProduct u_A (u v)| ≤ M_u) →
        ∀ L : ℕ,
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) ≤ 2 * β * M_u * γ ^ L) ∧
      (0 < Δ_align → ∀ ε : ℝ, 0 < ε →
        ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) ε ≤ L →
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) < ε) := by
  intro V D p_base γ β u_A u d w_star hpb hγ0 hγ1 hβ hu_unit hd_uA hd_w hd_exp
  dsimp only
  set E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
  set Δ_align := dotProduct u_A (u w_star) - E_A
  have hw17 := subspace_factored_commit_slot_retention_and_filler_invariance.1.2
    (1 - γ) u_A d (by linarith) (by linarith) hd_uA
  have hdot : ∀ L : ℕ, dotProduct (docEmaState γ u_A d L) u_A = γ ^ L := fun L => by
    have h := hw17.1 L
    rw [hu_unit, mul_one, show 1 - (1 - γ) = γ by ring] at h
    exact h
  have htend : Tendsto (fun L : ℕ => dotProduct (docEmaState γ u_A d L) u_A) atTop (nhds 0) :=
    hw17.2.1
  have hbound : ∀ L : ℕ,
      Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
        Real.log (p_base w_star) ≤ β * Δ_align * γ ^ L := fun L => by
    set s_L := docEmaState γ u_A d L
    have hc := unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base s_L u w_star hpb
    have hlog_eq := (hc.1 β).2.2
    have hjensen := (hc.2.1 β hβ).2
    have hZ_ge : β * (∑ v : Fin V, p_base v * dotProduct s_L (u v)) ≤
        Real.log (geomPartition p_base β s_L u) := by
      have hmul := mul_le_mul_of_nonneg_left hjensen hβ.le
      have hrhs : β * (1 / β * Real.log (geomPartition p_base β s_L u)) =
          Real.log (geomPartition p_base β s_L u) := by field_simp [hβ.ne']
      linarith
    have h1 := docEmaState_dot_le hγ0 hγ1 u_A (u w_star) d hd_w L
    have h2 := docEmaState_expected_ge hγ0 hγ1 p_base u_A u d hd_exp L
    rw [hlog_eq]
    dsimp only [Δ_align, E_A]
    nlinarith
  have hMu_bound : ∀ M_u : ℝ, 0 ≤ M_u → (∀ v : Fin V, |dotProduct u_A (u v)| ≤ M_u) →
      ∀ L : ℕ,
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) ≤ 2 * β * M_u * γ ^ L := by
    intro M_u _hMu hbd L
    have hle1 : dotProduct u_A (u w_star) ≤ M_u := (le_abs_self _).trans (hbd w_star)
    have hEA_ge : -M_u ≤ E_A := by
      have hpt : ∀ v : Fin V, p_base v * (-M_u) ≤ p_base v * dotProduct u_A (u v) := fun v =>
        mul_le_mul_of_nonneg_left (neg_le_of_abs_le (hbd v)) (hpb.1 v).le
      calc -M_u = (∑ v : Fin V, p_base v) * (-M_u) := by rw [hpb.2, one_mul]
        _ = ∑ v : Fin V, p_base v * (-M_u) := Finset.sum_mul _ _ _
        _ ≤ ∑ v : Fin V, p_base v * dotProduct u_A (u v) := Finset.sum_le_sum fun v _ => hpt v
    have hΔ_le : Δ_align ≤ 2 * M_u := by dsimp only [Δ_align]; linarith
    have hγpow_nn : 0 ≤ γ ^ L := pow_nonneg hγ0.le L
    have hstep1 : β * Δ_align ≤ β * (2 * M_u) := mul_le_mul_of_nonneg_left hΔ_le hβ.le
    have hstep2 : β * Δ_align * γ ^ L ≤ β * (2 * M_u) * γ ^ L :=
      mul_le_mul_of_nonneg_right hstep1 hγpow_nn
    have hstep : β * Δ_align * γ ^ L ≤ 2 * β * M_u * γ ^ L := by linarith
    exact (hbound L).trans hstep
  have hhoriz : 0 < Δ_align → ∀ ε : ℝ, 0 < ε →
      ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) ε ≤ L →
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) < ε := fun hΔ ε hε L hL =>
    lt_of_le_of_lt (hbound L) (emaCollapseHorizon_spec hγ0 hγ1 (mul_pos hβ hΔ) hε L hL)
  exact ⟨hdot, htend, hbound, hMu_bound, hhoriz⟩

private lemma thm3_partB_cache_penalty :
    (∀ {V : ℕ} (p_base q_cache : Fin V → ℝ) (lam : ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < lam → lam < 1 → q_cache w_star = 0 →
      cacheMix p_base q_cache lam w_star = (1 - lam) * p_base w_star ∧
      Real.log (cacheMix p_base q_cache lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
      Real.log (1 - lam) < 0 ∧
      |Real.log (1 - lam)| = -Real.log (1 - lam)) ∧
    (∀ {V : ℕ} (p_base : Fin V → ℝ) (targets distractors : List (Fin V))
        (W : ℕ) (lam : ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < lam → lam < 1 →
      0 < W → W ≤ distractors.length → (∀ x ∈ distractors, x ≠ w_star) →
      let q_win := windowUnigramDist (targets ++ distractors) W
      IsProbDist q_win ∧
      q_win w_star = 0 ∧
      Real.log (cacheMix p_base q_win lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
      Real.log (cacheMix p_base q_win lam w_star) < Real.log (p_base w_star)) := by
  refine ⟨fun p_base q_cache lam w_star hpb hlam0 hlam1 hq0 =>
      unigram_cache_vs_geometric_context_separation.2.1 p_base q_cache lam w_star hlam0 hlam1 (hpb.1 w_star) hq0,
    fun p_base targets distractors W lam w_star hpb hlam0 hlam1 hW hWlen hdisj => ?_⟩
  dsimp only
  have hlen : W ≤ (targets ++ distractors).length := by
    rw [List.length_append]; omega
  have hdist := windowUnigramDist_isProbDist (targets ++ distractors) W hW hlen
  have hzero := windowUnigramDist_evicted_zero targets distractors W w_star hWlen hdisj
  have hpen := unigram_cache_vs_geometric_context_separation.2.1
    p_base (windowUnigramDist (targets ++ distractors) W) lam w_star
    hlam0 hlam1 (hpb.1 w_star) hzero
  exact ⟨hdist, hzero, hpen.2.1, by linarith [hpen.2.1, hpen.2.2.1]⟩

private lemma thm3_partC_episodic_return_dominance :
    -- (c1) Discrete subspace-factored episodic return dominance over Cache (all L) and EMA (L ≥ L_crit) + L = 0 converse
    (∀ {V D d_in : ℕ} (p_base : Fin V → ℝ) (γ β lam : ℝ) (u_A : Fin D → ℝ) (h_in : Fin d_in → ℝ)
        (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ)
        (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β → 0 < lam → lam < 1 →
      dotProduct u_A u_A = 1 →
      (∀ t : ℕ, dotProduct (d t) u_A = 0) →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ 0) →
      (∀ t : ℕ, 0 ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
      (∀ v : Fin V, dotProduct u_A (u v) ≤ dotProduct u_A (u w_star)) →
      (∃ v₀ : Fin V, dotProduct u_A (u v₀) < dotProduct u_A (u w_star)) →
      let z₀ := concatVec u_A h_in
      let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
      let Δ_align := dotProduct u_A (u w_star) - E_A
      let Δ_mind := Real.log (geomContextProb p_base β u_A u w_star) - Real.log (p_base w_star)
      0 < Δ_align ∧
      0 < Δ_mind ∧
      -- Honest L = 0 equivalence converse
      (docEmaState γ u_A d 0 = u_A ∧ outerProj (iterBlockOp (d_out := D) Q 0 z₀) = u_A) ∧
      -- All-L exact lag invariance + outerProbeEnergy conservation + all-L cache dominance
      (∀ L : ℕ,
        let z_L := iterBlockOp (d_out := D) Q L z₀
        outerProj z_L = u_A ∧
        (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out z_L = -dotProduct p_out u_A) ∧
        geomContextProb p_base β (outerProj z_L) u = geomContextProb p_base β u_A u ∧
        Real.log (geomContextProb p_base β (outerProj z_L) u w_star) - Real.log (p_base w_star) = Δ_mind ∧
        (∀ q_cache : Fin V → ℝ, q_cache w_star = 0 →
          Real.log (geomContextProb p_base β (outerProj z_L) u w_star) -
            Real.log (cacheMix p_base q_cache lam w_star) = Δ_mind + |Real.log (1 - lam)| ∧
          |Real.log (1 - lam)| <
            Real.log (geomContextProb p_base β (outerProj z_L) u w_star) -
              Real.log (cacheMix p_base q_cache lam w_star))) ∧
      -- Strict large-L dominance over Direct_DocEMA for all L ≥ emaCollapseHorizon
      (∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) Δ_mind ≤ L →
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) <
          Real.log (geomContextProb p_base β (outerProj (iterBlockOp (d_out := D) Q L z₀)) u w_star))) ∧
    -- (c2) Continuous-time loheRHS joint fiber ODE + D = 4 quatBondEnergy preservation vs. EMA decay
    (∀ {V D : ℕ} (p_base : Fin V → ℝ) (β : ℝ) (u_A : Fin D → ℝ) (u : Fin V → Fin D → ℝ)
        (p₀ s : Fin 4 → ℝ),
      IsPosProb p₀ →
      let γ_curve := jointCommitFiberCurve u_A p₀ s
      (∀ τ : ℝ,
        outerProj (γ_curve τ) = u_A ∧
        HasDerivAt (fun t => outerProj (γ_curve t)) (0 : Fin D → ℝ) τ ∧
        geomContextProb p_base β (outerProj (γ_curve τ)) u = geomContextProb p_base β u_A u ∧
        (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out (γ_curve τ) = -dotProduct p_out u_A) ∧
        ‖innerQuat (γ_curve τ)‖ = 1 ∧
        HasDerivAt γ_curve
          (concatVec (0 : Fin D → ℝ)
            (quatVec (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))))) τ) ∧
      (∀ j k : Fin 4, s j ≠ s k → ∀ τ : ℝ,
        loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ)) ≠ 0)) ∧
    (∀ {d_in : ℕ} (q_A : ℍ) (h_in : Fin d_in → ℝ) (γ : ℝ) (d : ℕ → Fin 4 → ℝ)
        (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ),
      ‖q_A‖ = 1 → 0 < γ → γ < 1 → (∀ t : ℕ, dotProduct (d t) (quatCoords q_A) = 0) →
      (∀ L : ℕ,
        quatBondEnergy
          (vecToQuat (outerProj (iterBlockOp (d_out := 4) Q L (concatVec (quatCoords q_A) h_in)))) q_A = -1 ∧
        quatBondEnergy (vecToQuat (docEmaState γ (quatCoords q_A) d L)) q_A = -(γ ^ L)) ∧
      Tendsto (fun L : ℕ => quatBondEnergy (vecToQuat (docEmaState γ (quatCoords q_A) d L)) q_A)
        atTop (nhds 0)) ∧
    -- (c3) Concrete rational witness (V = 2, D = 2, p_base = ![1/2, 1/2], γ = 1/2, β = log 4, lam = 1/5)
    (let p_b : Fin 2 → ℝ := ![1 / 2, 1 / 2]
     let u_A : Fin 2 → ℝ := ![1, 0]
     let u_emb : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![-1, 0] ]
     let d_seq : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
     let q_zero : Fin 2 → ℝ := ![0, 1]
     let β_w := Real.log 4
     geomContextProb p_b β_w u_A u_emb 0 = 16 / 17 ∧
     geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 = 4 / 5 ∧
     cacheMix p_b q_zero (1 / 5) 0 = 2 / 5 ∧
     cacheMix p_b q_zero (1 / 5) 0 < p_b 0 ∧
     p_b 0 < geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 ∧
     geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 <
       geomContextProb p_b β_w u_A u_emb 0 ∧
     ∀ L : ℕ, 2 ≤ L →
       Real.log (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0) <
         Real.log (geomContextProb p_b β_w u_A u_emb 0)) := by
  have hw17 := subspace_factored_commit_slot_retention_and_filler_invariance.2
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro V D d_in p_base γ β lam u_A h_in u d Q w_star hpb hγ0 hγ1 hβ hlam0 hlam1
      hu_unit hd_uA hd_w hd_exp hmax ⟨v₀, hv₀⟩
    dsimp only
    set z₀ := concatVec u_A h_in
    set E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
    set Δ_align := dotProduct u_A (u w_star) - E_A
    set Δ_mind := Real.log (geomContextProb p_base β u_A u w_star) - Real.log (p_base w_star)
    have hΔ_align_pos : 0 < Δ_align := by
      have hlt : E_A < dotProduct u_A (u w_star) := by
        have hrhs : dotProduct u_A (u w_star) = ∑ v : Fin V, p_base v * dotProduct u_A (u w_star) := by
          rw [← Finset.sum_mul, hpb.2, one_mul]
        rw [hrhs]
        exact Finset.sum_lt_sum (fun v _ => mul_le_mul_of_nonneg_left (hmax v) (hpb.1 v).le)
          ⟨v₀, Finset.mem_univ v₀, mul_lt_mul_of_pos_left hv₀ (hpb.1 v₀)⟩
      dsimp only [Δ_align]; linarith
    have hcA := unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base u_A u w_star hpb
    have hΔ_mind_pos : 0 < Δ_mind := hcA.2.2.2.2.2.1 hmax ⟨v₀, hv₀⟩ β hβ
    have hp_gt : p_base w_star < geomContextProb p_base β u_A u w_star :=
      (Real.log_lt_log_iff (hpb.1 w_star) ((hcA.1 β).2.1.1 w_star)).mp (sub_pos.mp hΔ_mind_pos)
    have houter_z0 : outerProj z₀ = u_A := by
      funext i; simp [z₀, outerProj, outerSlot, concatVec, i.isLt]
    have hL0 : docEmaState γ u_A d 0 = u_A ∧ outerProj (iterBlockOp (d_out := D) Q 0 z₀) = u_A := by
      exact ⟨rfl, houter_z0⟩
    have hallL : ∀ L : ℕ,
        let z_L := iterBlockOp (d_out := D) Q L z₀
        outerProj z_L = u_A ∧
        (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out z_L = -dotProduct p_out u_A) ∧
        geomContextProb p_base β (outerProj z_L) u = geomContextProb p_base β u_A u ∧
        Real.log (geomContextProb p_base β (outerProj z_L) u w_star) - Real.log (p_base w_star) = Δ_mind ∧
        (∀ q_cache : Fin V → ℝ, q_cache w_star = 0 →
          Real.log (geomContextProb p_base β (outerProj z_L) u w_star) -
            Real.log (cacheMix p_base q_cache lam w_star) = Δ_mind + |Real.log (1 - lam)| ∧
          |Real.log (1 - lam)| <
            Real.log (geomContextProb p_base β (outerProj z_L) u w_star) -
              Real.log (cacheMix p_base q_cache lam w_star)) := fun L => by
      dsimp only
      have hblk := hw17.2.1 Q L z₀
      have hproj : outerProj (iterBlockOp (d_out := D) Q L z₀) = u_A := by
        rw [hblk.2.1, houter_z0]
      refine ⟨hproj, fun p_out => by rw [(hblk.2.2.2.2.1 p_out).2, houter_z0],
        by rw [hproj], by rw [hproj], fun q_cache hq0 => ?_⟩
      rw [hproj]
      exact hcA.2.2.2.2.2.2 q_cache lam β hlam0 hlam1 hq0 hp_gt
    have hdom_ema : ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) Δ_mind ≤ L →
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) <
          Real.log (geomContextProb p_base β (outerProj (iterBlockOp (d_out := D) Q L z₀)) u w_star) := by
      intro L hL
      have hA := thm3_partA_ema_collapse p_base γ β u_A u d w_star hpb hγ0 hγ1 hβ hu_unit hd_uA hd_w hd_exp
      have hlt := hA.2.2.2.2 hΔ_align_pos Δ_mind hΔ_mind_pos L hL
      rw [(hallL L).1]
      dsimp only [Δ_mind] at hlt
      linarith
    exact ⟨hΔ_align_pos, hΔ_mind_pos, hL0, hallL, hdom_ema⟩
  · intro V D p_base β u_A u p₀ s hp₀
    dsimp only
    have hfib := hw17.2.2.2.2.2 D u_A p₀ s hp₀
    refine ⟨fun τ => ?_, hfib.2⟩
    have hτ := hfib.1 τ
    refine ⟨hτ.1, hτ.2.1, by rw [hτ.1], fun p_out => (hτ.2.2.2.1 p_out).2,
      hτ.2.2.2.2.2.1, hτ.2.2.2.2.2.2.2⟩
  · intro d_in q_A h_in γ d Q hqA hγ0 hγ1 hd
    have hqA_sq : dotProduct (quatCoords q_A) (quatCoords q_A) = 1 := by
      have h := inner_vecToQuat (quatCoords q_A) (quatCoords q_A)
      rw [vecToQuat_quatCoords, real_inner_self_eq_norm_sq, hqA] at h
      linarith
    have hw17_ema := subspace_factored_commit_slot_retention_and_filler_invariance.1.2
      (1 - γ) (quatCoords q_A) d (by linarith) (by linarith) hd
    have houter_z0 : outerProj (concatVec (quatCoords q_A) h_in) = quatCoords q_A := by
      funext i; simp [outerProj, outerSlot, concatVec, i.isLt]
    have hall : ∀ L : ℕ,
        quatBondEnergy
          (vecToQuat (outerProj (iterBlockOp (d_out := 4) Q L (concatVec (quatCoords q_A) h_in)))) q_A = -1 ∧
        quatBondEnergy (vecToQuat (docEmaState γ (quatCoords q_A) d L)) q_A = -(γ ^ L) := fun L => by
      have hproj : outerProj (iterBlockOp (d_out := 4) Q L (concatVec (quatCoords q_A) h_in)) = quatCoords q_A := by
        rw [(hw17.2.1 Q L (concatVec (quatCoords q_A) h_in)).2.1, houter_z0]
      refine ⟨?_, ?_⟩
      · rw [hproj, vecToQuat_quatCoords, quatBondEnergy_eq_neg_inner_w21, real_inner_self_eq_norm_sq, hqA]
        norm_num
      · rw [quatBondEnergy_eq_neg_inner_w21]
        have hin : inner ℝ (vecToQuat (docEmaState γ (quatCoords q_A) d L)) q_A =
            dotProduct (docEmaState γ (quatCoords q_A) d L) (quatCoords q_A) := by
          conv_lhs => rw [← vecToQuat_quatCoords q_A]
          exact inner_vecToQuat _ _
        rw [hin]
        have he := hw17_ema.1 L
        rw [hqA_sq, mul_one, show 1 - (1 - γ) = γ by ring] at he
        change -(emaSingleSlot (1 - γ) (quatCoords q_A) d L ⬝ᵥ quatCoords q_A) = -(γ ^ L)
        rw [he]
    refine ⟨hall, ?_⟩
    have hlim : Tendsto (fun L : ℕ => -(γ ^ L)) atTop (nhds 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hγ0.le hγ1).neg
    exact hlim.congr fun L => (hall L).2.symm
  · dsimp only
    set p_b : Fin 2 → ℝ := ![1 / 2, 1 / 2]
    set u_A : Fin 2 → ℝ := ![1, 0]
    set u_emb : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![-1, 0] ]
    set d_seq : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
    set q_zero : Fin 2 → ℝ := ![0, 1]
    set β_w := Real.log 4
    have hpb : IsPosProbDist p_b := ⟨fun v => by fin_cases v <;> norm_num [p_b],
      by simp [p_b, Fin.sum_univ_two]; norm_num⟩
    have hβ_pos : 0 < β_w := Real.log_pos (by norm_num)
    have hE0 : geomContextEnergy u_A (u_emb 0) = -1 := by
      rw [unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_A, u_emb, dotProduct, Fin.sum_univ_two]
    have hE1 : geomContextEnergy u_A (u_emb 1) = 1 := by
      rw [unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_A, u_emb, dotProduct, Fin.sum_univ_two]
    have hexp_pos4 : Real.exp β_w = 4 := Real.exp_log (by norm_num)
    have hexp_neg4 : Real.exp (-β_w) = 1 / 4 := by rw [Real.exp_neg, hexp_pos4]; norm_num
    have hpmind : geomContextProb p_b β_w u_A u_emb 0 = 16 / 17 := by
      unfold geomContextProb geomPartition
      rw [Fin.sum_univ_two, hE0, hE1]
      simp only [p_b, Matrix.cons_val_zero, Matrix.cons_val_one, mul_neg_one, neg_neg, mul_one]
      rw [hexp_pos4, hexp_neg4]
      norm_num
    have hs1 : docEmaState (1 / 2) u_A d_seq 1 = ![1 / 2, 1 / 2] := by
      funext i
      rw [docEmaState_succ]
      fin_cases i
      · simp [docEmaState, emaSingleSlot, u_A, d_seq]
      · simp [docEmaState, emaSingleSlot, u_A, d_seq]; norm_num
    have hEs1_0 : geomContextEnergy (docEmaState (1 / 2) u_A d_seq 1) (u_emb 0) = -(1 / 2) := by
      rw [hs1, unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_emb, dotProduct, Fin.sum_univ_two]
    have hEs1_1 : geomContextEnergy (docEmaState (1 / 2) u_A d_seq 1) (u_emb 1) = 1 / 2 := by
      rw [hs1, unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_emb, dotProduct, Fin.sum_univ_two]
    have hexp_half : Real.exp (β_w * (1 / 2)) = 2 := by
      have h4 : (4 : ℝ) = (2 : ℝ) ^ (2 : ℕ) := by norm_num
      have hlog : β_w = 2 * Real.log 2 := by
        dsimp only [β_w]; rw [h4, Real.log_pow]; push_cast; ring
      rw [hlog, show 2 * Real.log 2 * (1 / 2) = Real.log 2 by ring, Real.exp_log (by norm_num)]
    have hexp_nhalf : Real.exp (-(β_w * (1 / 2))) = 1 / 2 := by
      rw [Real.exp_neg, hexp_half]; norm_num
    have hpema1 : geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 = 4 / 5 := by
      unfold geomContextProb geomPartition
      rw [Fin.sum_univ_two, hEs1_0, hEs1_1]
      simp only [p_b, Matrix.cons_val_zero, Matrix.cons_val_one]
      rw [show -β_w * -(1 / 2 : ℝ) = β_w * (1 / 2) by ring,
        show -β_w * (1 / 2 : ℝ) = -(β_w * (1 / 2)) by ring, hexp_half, hexp_nhalf]
      norm_num
    have hcache : cacheMix p_b q_zero (1 / 5) 0 = 2 / 5 := by
      simp [cacheMix, p_b, q_zero]; norm_num
    have hA_w := thm3_partA_ema_collapse p_b (1 / 2) β_w u_A u_emb d_seq 0 hpb
      (by norm_num) (by norm_num) hβ_pos
      (by simp [u_A, dotProduct, Fin.sum_univ_two])
      (fun _ => by simp [d_seq, u_A, dotProduct, Fin.sum_univ_two])
      (fun _ => by simp [d_seq, u_emb, dotProduct, Fin.sum_univ_two])
      (fun _ => by simp [p_b, d_seq, u_emb, dotProduct, Fin.sum_univ_two])
    refine ⟨hpmind, hpema1, hcache, by rw [hcache]; norm_num [p_b],
      by rw [hpema1]; norm_num [p_b], by rw [hpema1, hpmind]; norm_num, fun L hL => ?_⟩
    have hbd := hA_w.2.2.1 L
    have hΔ1 : dotProduct u_A (u_emb 0) - ∑ v : Fin 2, p_b v * dotProduct u_A (u_emb v) = 1 := by
      simp [p_b, u_A, u_emb, dotProduct, Fin.sum_univ_two]
    rw [hΔ1, mul_one] at hbd
    have hpow_le : ((1 / 2 : ℝ) ^ L) ≤ (1 / 2 : ℝ) ^ 2 :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hL
    have hβ4_lt : β_w * (1 / 2 : ℝ) ^ 2 < Real.log (32 / 17) := by
      have h4 : (4 : ℝ) = (2 : ℝ) ^ (2 : ℕ) := by norm_num
      have hlog : β_w = 2 * Real.log 2 := by
        dsimp only [β_w]; rw [h4, Real.log_pow]; push_cast; ring
      rw [hlog]
      have h1 : 2 * Real.log 2 * (1 / 2 : ℝ) ^ 2 = Real.log 2 / 2 := by ring
      rw [h1, div_lt_iff₀ (by norm_num : (0 : ℝ) < 2)]
      have hsq : Real.log (32 / 17) * 2 = Real.log ((32 / 17 : ℝ) ^ (2 : ℕ)) := by
        rw [Real.log_pow]; ring
      rw [hsq]
      exact Real.log_lt_log (by norm_num) (by norm_num)
    have hmind_gain : Real.log (geomContextProb p_b β_w u_A u_emb 0) - Real.log (p_b 0) =
        Real.log (32 / 17) := by
      rw [hpmind]
      simp only [p_b, Matrix.cons_val_zero]
      rw [← Real.log_div (by norm_num) (by norm_num)]
      norm_num
    have hstep : β_w * (1 / 2 : ℝ) ^ L ≤ β_w * (1 / 2 : ℝ) ^ 2 :=
      mul_le_mul_of_nonneg_left hpow_le hβ_pos.le
    linarith

/-- **THEOREM 3 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `geomContextEnergy`, `outerProbeEnergy`, `quatBondEnergy`):**
Non-Local Distractor-Separated Episodic Return vs. Exponential EMA Collapse & Token-ID Unigram
Cache Penalty. -/
theorem episodic_return_vs_ema_and_cache_separation :
    -- (a) Exponential EMA log-likelihood collapse across intervening distractors
    (∀ {V D : ℕ} (p_base : Fin V → ℝ) (γ β : ℝ) (u_A : Fin D → ℝ)
        (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β →
      dotProduct u_A u_A = 1 →
      (∀ t : ℕ, dotProduct (d t) u_A = 0) →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ 0) →
      (∀ t : ℕ, 0 ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
      let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
      let Δ_align := dotProduct u_A (u w_star) - E_A
      (∀ L : ℕ, dotProduct (docEmaState γ u_A d L) u_A = γ ^ L) ∧
      Tendsto (fun L : ℕ => dotProduct (docEmaState γ u_A d L) u_A) atTop (nhds 0) ∧
      (∀ L : ℕ,
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) ≤ β * Δ_align * γ ^ L) ∧
      (∀ M_u : ℝ, 0 ≤ M_u → (∀ v : Fin V, |dotProduct u_A (u v)| ≤ M_u) →
        ∀ L : ℕ,
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) ≤ 2 * β * M_u * γ ^ L) ∧
      (0 < Δ_align → ∀ ε : ℝ, 0 < ε →
        ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) ε ≤ L →
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) < ε)) ∧
    -- (b) Token-ID unigram cache penalty floor & finite-window cache eviction
    ((∀ {V : ℕ} (p_base q_cache : Fin V → ℝ) (lam : ℝ) (w_star : Fin V),
        IsPosProbDist p_base → 0 < lam → lam < 1 → q_cache w_star = 0 →
        cacheMix p_base q_cache lam w_star = (1 - lam) * p_base w_star ∧
        Real.log (cacheMix p_base q_cache lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
        Real.log (1 - lam) < 0 ∧
        |Real.log (1 - lam)| = -Real.log (1 - lam)) ∧
     (∀ {V : ℕ} (p_base : Fin V → ℝ) (targets distractors : List (Fin V))
          (W : ℕ) (lam : ℝ) (w_star : Fin V),
        IsPosProbDist p_base → 0 < lam → lam < 1 →
        0 < W → W ≤ distractors.length → (∀ x ∈ distractors, x ≠ w_star) →
        let q_win := windowUnigramDist (targets ++ distractors) W
        IsProbDist q_win ∧
        q_win w_star = 0 ∧
        Real.log (cacheMix p_base q_win lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
        Real.log (cacheMix p_base q_win lam w_star) < Real.log (p_base w_star))) ∧
    -- (c) Lag-invariant subspace-factored episodic return dominance + loheRHS & MotherPrimitive rooting
    ((∀ {V D d_in : ℕ} (p_base : Fin V → ℝ) (γ β lam : ℝ) (u_A : Fin D → ℝ) (h_in : Fin d_in → ℝ)
          (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ)
          (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) (w_star : Fin V),
        IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β → 0 < lam → lam < 1 →
        dotProduct u_A u_A = 1 →
        (∀ t : ℕ, dotProduct (d t) u_A = 0) →
        (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ 0) →
        (∀ t : ℕ, 0 ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
        (∀ v : Fin V, dotProduct u_A (u v) ≤ dotProduct u_A (u w_star)) →
        (∃ v₀ : Fin V, dotProduct u_A (u v₀) < dotProduct u_A (u w_star)) →
        let z₀ := concatVec u_A h_in
        let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
        let Δ_align := dotProduct u_A (u w_star) - E_A
        let Δ_mind := Real.log (geomContextProb p_base β u_A u w_star) - Real.log (p_base w_star)
        0 < Δ_align ∧
        0 < Δ_mind ∧
        (docEmaState γ u_A d 0 = u_A ∧ outerProj (iterBlockOp (d_out := D) Q 0 z₀) = u_A) ∧
        (∀ L : ℕ,
          let z_L := iterBlockOp (d_out := D) Q L z₀
          outerProj z_L = u_A ∧
          (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out z_L = -dotProduct p_out u_A) ∧
          geomContextProb p_base β (outerProj z_L) u = geomContextProb p_base β u_A u ∧
          Real.log (geomContextProb p_base β (outerProj z_L) u w_star) - Real.log (p_base w_star) = Δ_mind ∧
          (∀ q_cache : Fin V → ℝ, q_cache w_star = 0 →
            Real.log (geomContextProb p_base β (outerProj z_L) u w_star) -
              Real.log (cacheMix p_base q_cache lam w_star) = Δ_mind + |Real.log (1 - lam)| ∧
            |Real.log (1 - lam)| <
              Real.log (geomContextProb p_base β (outerProj z_L) u w_star) -
                Real.log (cacheMix p_base q_cache lam w_star))) ∧
        (∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) Δ_mind ≤ L →
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) <
            Real.log (geomContextProb p_base β (outerProj (iterBlockOp (d_out := D) Q L z₀)) u w_star))) ∧
     (∀ {V D : ℕ} (p_base : Fin V → ℝ) (β : ℝ) (u_A : Fin D → ℝ) (u : Fin V → Fin D → ℝ)
          (p₀ s : Fin 4 → ℝ),
        IsPosProb p₀ →
        let γ_curve := jointCommitFiberCurve u_A p₀ s
        (∀ τ : ℝ,
          outerProj (γ_curve τ) = u_A ∧
          HasDerivAt (fun t => outerProj (γ_curve t)) (0 : Fin D → ℝ) τ ∧
          geomContextProb p_base β (outerProj (γ_curve τ)) u = geomContextProb p_base β u_A u ∧
          (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out (γ_curve τ) = -dotProduct p_out u_A) ∧
          ‖innerQuat (γ_curve τ)‖ = 1 ∧
          HasDerivAt γ_curve
            (concatVec (0 : Fin D → ℝ)
              (quatVec (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))))) τ) ∧
        (∀ j k : Fin 4, s j ≠ s k → ∀ τ : ℝ,
          loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ)) ≠ 0)) ∧
     (∀ {d_in : ℕ} (q_A : ℍ) (h_in : Fin d_in → ℝ) (γ : ℝ) (d : ℕ → Fin 4 → ℝ)
          (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ),
        ‖q_A‖ = 1 → 0 < γ → γ < 1 → (∀ t : ℕ, dotProduct (d t) (quatCoords q_A) = 0) →
        (∀ L : ℕ,
          quatBondEnergy
            (vecToQuat (outerProj (iterBlockOp (d_out := 4) Q L (concatVec (quatCoords q_A) h_in)))) q_A = -1 ∧
          quatBondEnergy (vecToQuat (docEmaState γ (quatCoords q_A) d L)) q_A = -(γ ^ L)) ∧
        Tendsto (fun L : ℕ => quatBondEnergy (vecToQuat (docEmaState γ (quatCoords q_A) d L)) q_A)
          atTop (nhds 0)) ∧
     (let p_b : Fin 2 → ℝ := ![1 / 2, 1 / 2]
      let u_A : Fin 2 → ℝ := ![1, 0]
      let u_emb : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![-1, 0] ]
      let d_seq : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
      let q_zero : Fin 2 → ℝ := ![0, 1]
      let β_w := Real.log 4
      geomContextProb p_b β_w u_A u_emb 0 = 16 / 17 ∧
      geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 = 4 / 5 ∧
      cacheMix p_b q_zero (1 / 5) 0 = 2 / 5 ∧
      cacheMix p_b q_zero (1 / 5) 0 < p_b 0 ∧
      p_b 0 < geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 ∧
      geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 <
        geomContextProb p_b β_w u_A u_emb 0 ∧
      ∀ L : ℕ, 2 ≤ L →
        Real.log (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0) <
          Real.log (geomContextProb p_b β_w u_A u_emb 0))) :=
  ⟨thm3_partA_ema_collapse, thm3_partB_cache_penalty, thm3_partC_episodic_return_dominance⟩

end EpisodicReturnVsEMAAndCache

/-! ============================================================================
    SECTION 4 — THEOREM 4: TAUTOLOGICAL LIT-ONLY NORMALIZATION DEGENERACY VS.
    NON-TAUTOLOGICAL ALL-OSCILLATOR RUNNER-UP CONTRAST & O(M) QUIET-BATH INVARIANCE
    ============================================================================ -/

section RunnerUpContrastAndBathInvariance

/-- Total-bath dominance fraction `a(i_top)^2 / ∑_i a(i)^2`. -/
noncomputable def totalDomFrac {N : ℕ} (a : Fin N → ℝ) (i_top : Fin N) : ℝ :=
  a i_top ^ 2 / ∑ i : Fin N, a i ^ 2

/-- Lit-only dominance fraction `a(i_top)^2 / ∑_{i : θ ≤ a i} a(i)^2`. -/
noncomputable def litDomFrac {N : ℕ} (θ : ℝ) (a : Fin N → ℝ) (i_top : Fin N) : ℝ :=
  a i_top ^ 2 / ∑ i ∈ Finset.univ.filter (fun j : Fin N => θ ≤ a j), a i ^ 2

/-- Canonical array with 1 lit oscillator at amplitude `A` (index `0`) and `n` quiet bath
oscillators at floor `q` (indices `1..n`). -/
def oneLitBath (A q : ℝ) (n : ℕ) : Fin (n + 1) → ℝ :=
  fun i => if i = 0 then A else q

private lemma erase_univ_nonempty_of_add_two {M : ℕ} (i_top : Fin (M + 2)) :
    (Finset.univ.erase i_top).Nonempty := by
  have hcard : 1 ≤ (Finset.univ.erase i_top).card := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ i_top), Finset.card_fin]
    omega
  exact Finset.card_pos.mp hcard

/-- Exact all-oscillator runner-up amplitude `sup'_{j ≠ i_top} a j` on `Fin (M + 2)`. -/
noncomputable def runnerUpAmp {M : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) : ℝ :=
  (Finset.univ.erase i_top).sup' (erase_univ_nonempty_of_add_two i_top) a

/-- Scale-invariant runner-up contrast `(a₁ - a₂) / a₁`. -/
noncomputable def runnerUpContrast (a₁ a₂ : ℝ) : ℝ :=
  (a₁ - a₂) / a₁

/-- All-oscillator array runner-up contrast `runnerUpContrast (a i_top) (runnerUpAmp a i_top)`. -/
noncomputable def arrayRunnerUpContrast {M : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) : ℝ :=
  runnerUpContrast (a i_top) (runnerUpAmp a i_top)

/-- Lift an index `i_top : Fin (M + 2)` into the bath-extended array `Fin (M + K + 2)`. -/
def liftTopIdx {M K : ℕ} (i_top : Fin (M + 2)) : Fin (M + K + 2) :=
  ⟨i_top.val, by omega⟩

/-- Append `K` quiet bath oscillators `b : Fin K → ℝ` onto an active array `a : Fin (M + 2) → ℝ`. -/
def appendQuietBath {M K : ℕ} (a : Fin (M + 2) → ℝ) (b : Fin K → ℝ) : Fin (M + K + 2) → ℝ :=
  fun idx =>
    if h : idx.val < M + 2 then a ⟨idx.val, h⟩
    else b ⟨idx.val - (M + 2), by omega⟩

/-- Exact closed-form adaptive halting time `log ((r2 / r1) / (1 - c_min)) / Δ` for
`runnerUpContrast` along `twoOscAmpQuat r1 r2 c₁ c₂` (`Δ = c₁ - c₂ > 0`) to reach `c_min ∈ (0, 1)`. -/
noncomputable def contrastHaltTime (r1 r2 c_min Δ : ℝ) : ℝ :=
  Real.log ((r2 / r1) / (1 - c_min)) / Δ

private lemma totalDomFrac_eq_thermalShare {N : ℕ} (a : Fin N → ℝ) (i_top : Fin N) :
    totalDomFrac a i_top =
      ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top) a := by
  unfold totalDomFrac ThermalReading.share ThermalReading.power
  rw [Finset.sum_singleton, Finset.add_sum_erase Finset.univ (fun i : Fin N => a i ^ 2) (Finset.mem_univ i_top)]

private lemma oneLitBath_totalDomFrac (A q : ℝ) (n : ℕ) :
    totalDomFrac (oneLitBath A q n) 0 = A ^ 2 / (A ^ 2 + (n : ℝ) * q ^ 2) := by
  unfold totalDomFrac
  have hsum : ∑ i : Fin (n + 1), oneLitBath A q n i ^ 2 = A ^ 2 + (n : ℝ) * q ^ 2 := by
    rw [Fin.sum_univ_succ]
    simp only [oneLitBath, ↓reduceIte, Fin.succ_ne_zero, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
  rw [hsum]
  simp [oneLitBath]

private lemma appendQuietBath_runnerUpAmp_eq {M K : ℕ} (a : Fin (M + 2) → ℝ)
    (i_top : Fin (M + 2)) (b : Fin K → ℝ)
    (hb : ∀ k : Fin K, b k ≤ runnerUpAmp a i_top) :
    runnerUpAmp (appendQuietBath a b) (liftTopIdx i_top) = runnerUpAmp a i_top := by
  unfold runnerUpAmp
  apply le_antisymm
  · rw [Finset.sup'_le_iff]
    intro idx hidx
    have hne : idx ≠ liftTopIdx i_top := (Finset.mem_erase.mp hidx).1
    unfold appendQuietBath
    split_ifs with hlt
    · have hne' : (⟨idx.val, hlt⟩ : Fin (M + 2)) ≠ i_top := by
        intro heq; apply hne; apply Fin.ext; exact congrArg (Fin.val (n := M + 2)) heq
      exact Finset.le_sup' a (Finset.mem_erase.mpr ⟨hne', Finset.mem_univ _⟩)
    · exact hb ⟨idx.val - (M + 2), by omega⟩
  · rw [Finset.sup'_le_iff]
    intro j hj
    have hne : j ≠ i_top := (Finset.mem_erase.mp hj).1
    let idx : Fin (M + K + 2) := ⟨j.val, by omega⟩
    have hidx_mem : idx ∈ Finset.univ.erase (liftTopIdx i_top) := by
      refine Finset.mem_erase.mpr ⟨?_, Finset.mem_univ _⟩
      intro heq; apply hne; apply Fin.ext; exact congrArg (Fin.val (n := M + K + 2)) heq
    have hval : appendQuietBath a b idx = a j := by
      simp [appendQuietBath, idx, j.isLt]
    rw [← hval]
    exact Finset.le_sup' (appendQuietBath a b) hidx_mem

private lemma appendQuietBath_sum_sq {M K : ℕ} (a : Fin (M + 2) → ℝ) (b : Fin K → ℝ) :
    ∑ idx : Fin (M + K + 2), appendQuietBath a b idx ^ 2 =
      (∑ i : Fin (M + 2), a i ^ 2) + ∑ k : Fin K, b k ^ 2 := by
  let e : Fin (M + K + 2) ≃ Fin ((M + 2) + K) := finCongr (by omega)
  rw [← Equiv.sum_comp e.symm]
  rw [Fin.sum_univ_add]
  congr 1
  · refine Finset.sum_congr rfl fun i _ => ?_
    have hval : (e.symm (Fin.castAdd K i)).val = i.val := by simp [e]
    simp [appendQuietBath, hval, i.isLt]
  · refine Finset.sum_congr rfl fun k _ => ?_
    have hval : (e.symm (Fin.natAdd (M + 2) k)).val = M + 2 + k.val := by simp [e]
    have hn : ¬ (M + 2 + k.val < M + 2) := by omega
    have hsub : M + 2 + k.val - (M + 2) = k.val := by omega
    simp [appendQuietBath, hval, hn, hsub]

private lemma appendQuietBath_totalDomFrac_le {M K : ℕ} (a : Fin (M + 2) → ℝ)
    (i_top : Fin (M + 2)) (b : Fin K → ℝ) {q : ℝ} (hq : 0 < q) (hb : ∀ k : Fin K, q ≤ b k) :
    totalDomFrac (appendQuietBath a b) (liftTopIdx i_top) ≤
      a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2) := by
  unfold totalDomFrac
  have htop : appendQuietBath a b (liftTopIdx i_top) = a i_top := by
    simp [appendQuietBath, liftTopIdx, i_top.isLt]
  rw [htop, appendQuietBath_sum_sq]
  have h1 : a i_top ^ 2 ≤ ∑ i : Fin (M + 2), a i ^ 2 :=
    Finset.single_le_sum (fun i _ => sq_nonneg (a i)) (Finset.mem_univ i_top)
  have h2 : (K : ℝ) * q ^ 2 ≤ ∑ k : Fin K, b k ^ 2 := by
    calc (K : ℝ) * q ^ 2 = ∑ _k : Fin K, q ^ 2 := by simp
      _ ≤ ∑ k : Fin K, b k ^ 2 := Finset.sum_le_sum fun k _ =>
          pow_le_pow_left₀ hq.le (hb k) 2
  rcases (sq_nonneg (a i_top)).eq_or_lt with h0 | hpos
  · rw [← h0, zero_div, zero_div]
  · exact div_le_div_of_nonneg_left hpos.le (by positivity) (by linarith)

private lemma thm4_partA_drowning_and_tautology :
    (∀ {N : ℕ} (a : Fin N → ℝ) (i_top : Fin N),
      totalDomFrac a i_top =
        ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top) a) ∧
    (∀ (A q : ℝ), 0 < A → 0 < q →
      (∀ n : ℕ, totalDomFrac (oneLitBath A q n) 0 = A ^ 2 / (A ^ 2 + (n : ℝ) * q ^ 2)) ∧
      Tendsto (fun n : ℕ => totalDomFrac (oneLitBath A q n) 0) atTop (nhds 0)) ∧
    (∀ {N : ℕ} (θ : ℝ) (a : Fin N → ℝ) (i_top : Fin N),
      0 < a i_top → θ ≤ a i_top → (∀ j : Fin N, j ≠ i_top → a j < θ) →
      Finset.univ.filter (fun j : Fin N => θ ≤ a j) = {i_top} ∧
      litDomFrac θ a i_top = 1 ∧
      (0 ≤ θ → θ < a i_top →
        ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top)
          (ThermalReading.floorRead θ a) = 1)) := by
  refine ⟨fun a i_top => totalDomFrac_eq_thermalShare a i_top, fun A q _hA hq => ?_,
    fun {N} θ a i_top htop hge hlt => ?_⟩
  · refine ⟨oneLitBath_totalDomFrac A q, ?_⟩
    have ht := ThermalReading.share_bound_tendsto_zero (sq_nonneg A) (sq_pos_of_pos hq)
    exact ht.congr fun n => (oneLitBath_totalDomFrac A q n).symm
  · have hfilt : Finset.univ.filter (fun j : Fin N => θ ≤ a j) = {i_top} := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      constructor
      · intro hj; by_contra hne; linarith [hlt j hne]
      · intro heq; subst heq; exact hge
    have hlit : litDomFrac θ a i_top = 1 := by
      unfold litDomFrac
      rw [hfilt, Finset.sum_singleton]
      exact div_self (pow_ne_zero 2 htop.ne')
    refine ⟨hfilt, hlit, fun hθ0 hθlt => ?_⟩
    exact ThermalReading.floor_share_one hθ0
      (fun j hj => (hlt j (Finset.mem_erase.mp hj).1).le)
      ⟨i_top, Finset.mem_singleton_self i_top, hθlt⟩

private lemma thm4_partB_contrast_and_bath_invariance :
    -- (b1) Range, boundary iff, and strict monotonicity of runnerUpContrast
    (∀ (a₁ a₂ : ℝ), 0 < a₁ → 0 ≤ a₂ → a₂ ≤ a₁ →
      0 ≤ runnerUpContrast a₁ a₂ ∧
      runnerUpContrast a₁ a₂ ≤ 1 ∧
      (runnerUpContrast a₁ a₂ = 0 ↔ a₂ = a₁) ∧
      (runnerUpContrast a₁ a₂ = 1 ↔ a₂ = 0) ∧
      (∀ a₂' : ℝ, a₂ < a₂' → runnerUpContrast a₁ a₂' < runnerUpContrast a₁ a₂)) ∧
    -- (b2) Non-tautological separation witness under n_lit = 1 (θ = 4/5: tight 3/4 vs clean 1/4)
    (let a_tight : Fin 2 → ℝ := ![1, 3 / 4]
     let a_clean : Fin 2 → ℝ := ![1, 1 / 4]
     litDomFrac (4 / 5) a_tight 0 = 1 ∧
     litDomFrac (4 / 5) a_clean 0 = 1 ∧
     arrayRunnerUpContrast a_tight 0 = 1 / 4 ∧
     arrayRunnerUpContrast a_clean 0 = 3 / 4 ∧
     arrayRunnerUpContrast a_tight 0 < arrayRunnerUpContrast a_clean 0) ∧
    -- (b3) Exact O(M) quiet-bath invariance vs. totalDomFrac collapse
    (∀ {M K : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (b : Fin K → ℝ),
      (∀ k : Fin K, b k ≤ runnerUpAmp a i_top) →
      appendQuietBath a b (liftTopIdx i_top) = a i_top ∧
      runnerUpAmp (appendQuietBath a b) (liftTopIdx i_top) = runnerUpAmp a i_top ∧
      arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top) ∧
    (∀ {M : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (q : ℝ),
      0 < a i_top → 0 < q → q ≤ runnerUpAmp a i_top →
      (∀ (K : ℕ) (b : Fin K → ℝ), (∀ k : Fin K, q ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
        arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top ∧
        totalDomFrac (appendQuietBath a b) (liftTopIdx i_top) ≤
          a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) ∧
      Tendsto (fun K : ℕ => a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) atTop (nhds 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a₁ a₂ ha₁ ha₂ hle
    unfold runnerUpContrast
    refine ⟨div_nonneg (by linarith) ha₁.le, (div_le_one ha₁).mpr (by linarith), ?_, ?_, ?_⟩
    · rw [div_eq_zero_iff]
      constructor
      · rintro (h | h); linarith; exact absurd h ha₁.ne'
      · intro h; left; linarith
    · rw [div_eq_one_iff_eq ha₁.ne']
      constructor <;> intro h <;> linarith
    · intro a₂' hlt
      exact div_lt_div_of_pos_right (by linarith) ha₁
  · dsimp only
    set a_tight : Fin 2 → ℝ := ![1, 3 / 4]
    set a_clean : Fin 2 → ℝ := ![1, 1 / 4]
    have hl_t := (thm4_partA_drowning_and_tautology.2.2 (4 / 5) a_tight 0
      (by norm_num [a_tight]) (by norm_num [a_tight])
      (fun j hj => by fin_cases j; exact absurd rfl hj; norm_num [a_tight])).2.1
    have hl_c := (thm4_partA_drowning_and_tautology.2.2 (4 / 5) a_clean 0
      (by norm_num [a_clean]) (by norm_num [a_clean])
      (fun j hj => by fin_cases j; exact absurd rfl hj; norm_num [a_clean])).2.1
    have herase : (Finset.univ.erase (0 : Fin 2)) = {1} := by decide
    have hr_t : runnerUpAmp a_tight 0 = 3 / 4 := by
      unfold runnerUpAmp; simp [herase, a_tight]
    have hr_c : runnerUpAmp a_clean 0 = 1 / 4 := by
      unfold runnerUpAmp; simp [herase, a_clean]
    have hc_t : arrayRunnerUpContrast a_tight 0 = 1 / 4 := by
      unfold arrayRunnerUpContrast runnerUpContrast; rw [hr_t]; norm_num [a_tight]
    have hc_c : arrayRunnerUpContrast a_clean 0 = 3 / 4 := by
      unfold arrayRunnerUpContrast runnerUpContrast; rw [hr_c]; norm_num [a_clean]
    exact ⟨hl_t, hl_c, hc_t, hc_c, by rw [hc_t, hc_c]; norm_num⟩
  · intro M K a i_top b hb
    have htop : appendQuietBath a b (liftTopIdx i_top) = a i_top := by
      simp [appendQuietBath, liftTopIdx, i_top.isLt]
    have hru := appendQuietBath_runnerUpAmp_eq a i_top b hb
    exact ⟨htop, hru, by unfold arrayRunnerUpContrast; rw [htop, hru]⟩
  · intro M a i_top q _ha hq _
    refine ⟨fun K b hb => ?_, ThermalReading.share_bound_tendsto_zero (sq_nonneg _) (sq_pos_of_pos hq)⟩
    have htop : appendQuietBath a b (liftTopIdx i_top) = a i_top := by
      simp [appendQuietBath, liftTopIdx, i_top.isLt]
    have hru := appendQuietBath_runnerUpAmp_eq a i_top b (fun k => (hb k).2)
    exact ⟨by unfold arrayRunnerUpContrast; rw [htop, hru],
      appendQuietBath_totalDomFrac_le a i_top b hq (fun k => (hb k).1)⟩

private lemma thm4_partC_lohe_halting :
    ∀ (r1 r2 c₁ c₂ : ℝ), 0 < r1 → 0 < r2 → c₂ < c₁ →
      let Δ := c₁ - c₂
      let q := twoOscAmpQuat r1 r2 c₁ c₂
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy c₁ c₂ (q t))
        (-(‖loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))‖ ^ 2) < 0) ∧
      -- Exact closed-form runner-up contrast along loheRHS
      (∀ τ : ℝ, runnerUpContrast (q τ).re (q τ).imI = 1 - (r2 / r1) * Real.exp (-Δ * τ)) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => runnerUpContrast (q t).re (q t).imI)
        (Δ * (r2 / r1) * Real.exp (-Δ * τ)) τ) ∧
      (∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ →
        runnerUpContrast (q τ₁).re (q τ₁).imI < runnerUpContrast (q τ₂).re (q τ₂).imI) ∧
      Tendsto (fun τ : ℝ => runnerUpContrast (q τ).re (q τ).imI) atTop (nhds 1) ∧
      -- Exact closed-form adaptive halting time & Θ(1/Δ) scaling + exact K-bath invariance
      (∀ c_min : ℝ, 0 < c_min → c_min < 1 →
        let τ_halt := contrastHaltTime r1 r2 c_min Δ
        runnerUpContrast (q τ_halt).re (q τ_halt).imI = c_min ∧
        (∀ τ : ℝ, c_min ≤ runnerUpContrast (q τ).re (q τ).imI ↔ τ_halt ≤ τ) ∧
        (∀ τ : ℝ, τ < τ_halt → runnerUpContrast (q τ).re (q τ).imI < c_min) ∧
        (r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min))) ∧
        (∀ (K : ℕ) (τ : ℝ) (b : Fin K → ℝ),
          (∀ k : Fin K, b k ≤ (q τ).imI) →
          let arr := appendQuietBath ![(q τ).re, (q τ).imI] b
          arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) =
            runnerUpContrast (q τ).re (q τ).imI ∧
          (c_min ≤ arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) ↔ τ_halt ≤ τ) ∧
          (∀ q_fl : ℝ, 0 < q_fl → (∀ k : Fin K, q_fl ≤ b k) →
            totalDomFrac arr (liftTopIdx (M := 0) (K := K) 0) ≤
              1 / (1 + (K : ℝ) * q_fl ^ 2)))) := by
  intro r1 r2 c₁ c₂ hr1 hr2 hlt
  dsimp only
  set Δ := c₁ - c₂
  set q := twoOscAmpQuat r1 r2 c₁ c₂
  have hΔ : 0 < Δ := sub_pos.mpr hlt
  have hcore := twoOscAmpQuat_core_w21 hr1 hr2 c₁ c₂
  have hZpos : ∀ τ : ℝ, 0 < Real.sqrt (twoOscAmpPartition r1 r2 c₁ c₂ τ) := fun τ =>
    Real.sqrt_pos.mpr (add_pos (mul_pos (sq_pos_of_pos hr1) (Real.exp_pos _))
      (mul_pos (sq_pos_of_pos hr2) (Real.exp_pos _)))
  have hclosed : ∀ τ : ℝ, runnerUpContrast (q τ).re (q τ).imI =
      1 - (r2 / r1) * Real.exp (-Δ * τ) := fun τ => by
    unfold runnerUpContrast
    have hre_pos : 0 < (q τ).re := (hcore.2.2.2.2.2.2.1 τ).1
    rw [sub_div, div_self hre_pos.ne']
    congr 1
    simp only [q, twoOscAmpQuat, twoOscAmp1, twoOscAmp2]
    rw [div_div_div_cancel_right₀ (hZpos τ).ne', mul_div_mul_comm, ← Real.exp_sub]
    congr 2; dsimp only [Δ]; ring
  have hderiv : ∀ τ : ℝ, HasDerivAt (fun t => runnerUpContrast (q t).re (q t).imI)
      (Δ * (r2 / r1) * Real.exp (-Δ * τ)) τ := fun τ => by
    have hfun : (fun t => runnerUpContrast (q t).re (q t).imI) =
        fun t => 1 - (r2 / r1) * Real.exp (-Δ * t) := funext hclosed
    rw [hfun]
    have hlin : HasDerivAt (fun t : ℝ => -Δ * t) (-Δ) τ := by
      simpa using (hasDerivAt_id τ).const_mul (-Δ)
    have hd := (hasDerivAt_const τ (1 : ℝ)).sub ((hlin.exp).const_mul (r2 / r1))
    convert hd using 1
    ring
  have hmono : ∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ →
      runnerUpContrast (q τ₁).re (q τ₁).imI < runnerUpContrast (q τ₂).re (q τ₂).imI := by
    intro τ₁ τ₂ h12
    rw [hclosed τ₁, hclosed τ₂]
    have hexp : Real.exp (-Δ * τ₂) < Real.exp (-Δ * τ₁) :=
      Real.exp_lt_exp.mpr (by nlinarith)
    have hmul : (r2 / r1) * Real.exp (-Δ * τ₂) < (r2 / r1) * Real.exp (-Δ * τ₁) :=
      mul_lt_mul_of_pos_left hexp (div_pos hr2 hr1)
    linarith
  have hlim : Tendsto (fun τ : ℝ => runnerUpContrast (q τ).re (q τ).imI) atTop (nhds 1) := by
    have hfun : (fun τ => runnerUpContrast (q τ).re (q τ).imI) =
        fun τ => 1 - (r2 / r1) * Real.exp (-Δ * τ) := funext hclosed
    rw [hfun]
    have hexp0 : Tendsto (fun τ : ℝ => Real.exp (-Δ * τ)) atTop (nhds 0) := by
      have hlin : Tendsto (fun τ : ℝ => -Δ * τ) atTop atBot := by
        have h1 : Tendsto (fun τ : ℝ => -(Δ * τ)) atTop atBot :=
          tendsto_neg_atTop_atBot.comp (Tendsto.const_mul_atTop hΔ tendsto_id)
        exact h1.congr fun τ => by ring
      exact Real.tendsto_exp_atBot.comp hlin
    simpa using tendsto_const_nhds.sub (hexp0.const_mul (r2 / r1))
  refine ⟨hcore.2.2.1, hcore.2.2.2.1, hcore.2.2.2.2.1, hcore.2.2.2.2.2.2.2.1 hlt.ne',
    hclosed, hderiv, hmono, hlim, ?_⟩
  intro c_min hc0 hc1
  set τ_halt := contrastHaltTime r1 r2 c_min Δ
  have h1mc : 0 < 1 - c_min := by linarith
  have hratio_pos : 0 < (r2 / r1) / (1 - c_min) := div_pos (div_pos hr2 hr1) h1mc
  have hat : runnerUpContrast (q τ_halt).re (q τ_halt).imI = c_min := by
    rw [hclosed τ_halt]
    dsimp only [τ_halt, contrastHaltTime]
    have harg : -Δ * (Real.log ((r2 / r1) / (1 - c_min)) / Δ) = -Real.log ((r2 / r1) / (1 - c_min)) := by
      field_simp [hΔ.ne']
    rw [harg, Real.exp_neg, Real.exp_log hratio_pos]
    field_simp [hr1.ne', hr2.ne', h1mc.ne']
    ring
  have hiff : ∀ τ : ℝ, c_min ≤ runnerUpContrast (q τ).re (q τ).imI ↔ τ_halt ≤ τ := fun τ => by
    constructor
    · intro hle
      by_contra hlt_τ
      push Not at hlt_τ
      have hstrict := hmono τ τ_halt hlt_τ
      linarith
    · intro hle
      rcases hle.eq_or_lt with rfl | hlt_τ
      · exact hat.ge
      · exact (hat ▸ hmono τ_halt τ hlt_τ).le
  have hstrict_pre : ∀ τ : ℝ, τ < τ_halt → runnerUpContrast (q τ).re (q τ).imI < c_min :=
    fun τ hlt_τ => by rw [← hat]; exact hmono τ τ_halt hlt_τ
  have hbal : r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min)) := fun heq => by
    dsimp only [τ_halt, contrastHaltTime]
    rw [heq, div_self hr2.ne']
    have hgt1 : 1 < 1 / (1 - c_min) := (one_lt_div h1mc).mpr (by linarith)
    exact ⟨div_pos (Real.log_pos hgt1) hΔ, mul_div_cancel₀ _ hΔ.ne'⟩
  refine ⟨hat, hiff, hstrict_pre, hbal, ?_⟩
  intro K τ b hb
  have herase : (Finset.univ.erase (0 : Fin 2)) = {1} := by decide
  have hru2 : runnerUpAmp ![(q τ).re, (q τ).imI] 0 = (q τ).imI := by
    unfold runnerUpAmp; simp [herase]
  have hinv := thm4_partB_contrast_and_bath_invariance.2.2.1 ![(q τ).re, (q τ).imI] 0 b
    (fun k => by rw [hru2]; exact hb k)
  have hceq : arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
      (liftTopIdx (M := 0) (K := K) 0) = runnerUpContrast (q τ).re (q τ).imI := by
    rw [hinv.2.2]
    unfold arrayRunnerUpContrast
    rw [hru2]
    rfl
  refine ⟨hceq, by rw [hceq]; exact hiff τ, fun q_fl hqfl hb_ge => ?_⟩
  have hle1 := appendQuietBath_totalDomFrac_le ![(q τ).re, (q τ).imI] 0 b hqfl hb_ge
  simp only [Matrix.cons_val_zero] at hle1
  have hre_le1 : (q τ).re ^ 2 ≤ 1 := by
    have hnorm := hcore.2.2.1 τ
    have hsq : ‖q τ‖ ^ 2 = 1 := by rw [hnorm]; norm_num
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def] at hsq
    simp [q, twoOscAmpQuat] at hsq
    change (twoOscAmp1 r1 r2 c₁ c₂ τ) ^ 2 ≤ 1
    nlinarith [sq_nonneg (twoOscAmp2 r1 r2 c₁ c₂ τ)]
  have hKq : 0 ≤ (K : ℝ) * q_fl ^ 2 := by positivity
  have hle2 : (q τ).re ^ 2 / ((q τ).re ^ 2 + (K : ℝ) * q_fl ^ 2) ≤ 1 / (1 + (K : ℝ) * q_fl ^ 2) := by
    have hd1 : 0 < (q τ).re ^ 2 + (K : ℝ) * q_fl ^ 2 :=
      add_pos_of_pos_of_nonneg (sq_pos_of_pos (hcore.2.2.2.2.2.2.1 τ).1) hKq
    have hd2 : 0 < 1 + (K : ℝ) * q_fl ^ 2 := by linarith
    rw [div_le_div_iff₀ hd1 hd2]
    nlinarith
  exact hle1.trans hle2

/-- **THEOREM 4 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `twoOscMotherEnergy`):**
Tautological Lit-Only Normalization Degeneracy vs. Non-Tautological All-Oscillator Runner-Up
Contrast & `O(M)` Quiet-Bath Invariance. -/
theorem runner_up_contrast_halting_and_bath_invariance :
    -- (a) Quiet-bath drowning vs. lit-only normalization tautology degeneracy (d438 M5)
    ((∀ {N : ℕ} (a : Fin N → ℝ) (i_top : Fin N),
        totalDomFrac a i_top =
          ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top) a) ∧
     (∀ (A q : ℝ), 0 < A → 0 < q →
        (∀ n : ℕ, totalDomFrac (oneLitBath A q n) 0 = A ^ 2 / (A ^ 2 + (n : ℝ) * q ^ 2)) ∧
        Tendsto (fun n : ℕ => totalDomFrac (oneLitBath A q n) 0) atTop (nhds 0)) ∧
     (∀ {N : ℕ} (θ : ℝ) (a : Fin N → ℝ) (i_top : Fin N),
        0 < a i_top → θ ≤ a i_top → (∀ j : Fin N, j ≠ i_top → a j < θ) →
        Finset.univ.filter (fun j : Fin N => θ ≤ a j) = {i_top} ∧
        litDomFrac θ a i_top = 1 ∧
        (0 ≤ θ → θ < a i_top →
          ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top)
            (ThermalReading.floorRead θ a) = 1))) ∧
    -- (b) Non-tautological all-oscillator runner-up contrast & exact O(M) quiet-bath invariance
    ((∀ (a₁ a₂ : ℝ), 0 < a₁ → 0 ≤ a₂ → a₂ ≤ a₁ →
        0 ≤ runnerUpContrast a₁ a₂ ∧
        runnerUpContrast a₁ a₂ ≤ 1 ∧
        (runnerUpContrast a₁ a₂ = 0 ↔ a₂ = a₁) ∧
        (runnerUpContrast a₁ a₂ = 1 ↔ a₂ = 0) ∧
        (∀ a₂' : ℝ, a₂ < a₂' → runnerUpContrast a₁ a₂' < runnerUpContrast a₁ a₂)) ∧
     (let a_tight : Fin 2 → ℝ := ![1, 3 / 4]
      let a_clean : Fin 2 → ℝ := ![1, 1 / 4]
      litDomFrac (4 / 5) a_tight 0 = 1 ∧
      litDomFrac (4 / 5) a_clean 0 = 1 ∧
      arrayRunnerUpContrast a_tight 0 = 1 / 4 ∧
      arrayRunnerUpContrast a_clean 0 = 3 / 4 ∧
      arrayRunnerUpContrast a_tight 0 < arrayRunnerUpContrast a_clean 0) ∧
     (∀ {M K : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (b : Fin K → ℝ),
        (∀ k : Fin K, b k ≤ runnerUpAmp a i_top) →
        appendQuietBath a b (liftTopIdx i_top) = a i_top ∧
        runnerUpAmp (appendQuietBath a b) (liftTopIdx i_top) = runnerUpAmp a i_top ∧
        arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top) ∧
     (∀ {M : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (q : ℝ),
        0 < a i_top → 0 < q → q ≤ runnerUpAmp a i_top →
        (∀ (K : ℕ) (b : Fin K → ℝ), (∀ k : Fin K, q ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
          arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top ∧
          totalDomFrac (appendQuietBath a b) (liftTopIdx i_top) ≤
            a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) ∧
        Tendsto (fun K : ℕ => a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) atTop (nhds 0))) ∧
    -- (c) Genuine S¹ ⊂ S³ ⊂ ℍ loheRHS & MotherPrimitive adaptive Θ(1/Δ) halting invariance
    (∀ (r1 r2 c₁ c₂ : ℝ), 0 < r1 → 0 < r2 → c₂ < c₁ →
      let Δ := c₁ - c₂
      let q := twoOscAmpQuat r1 r2 c₁ c₂
      (∀ τ : ℝ, ‖q τ‖ = 1) ∧
      (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))) τ) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy c₁ c₂ (q t))
        (-(‖loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))‖ ^ 2)) τ) ∧
      (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))‖ ^ 2) < 0) ∧
      (∀ τ : ℝ, runnerUpContrast (q τ).re (q τ).imI = 1 - (r2 / r1) * Real.exp (-Δ * τ)) ∧
      (∀ τ : ℝ, HasDerivAt (fun t => runnerUpContrast (q t).re (q t).imI)
        (Δ * (r2 / r1) * Real.exp (-Δ * τ)) τ) ∧
      (∀ τ₁ τ₂ : ℝ, τ₁ < τ₂ →
        runnerUpContrast (q τ₁).re (q τ₁).imI < runnerUpContrast (q τ₂).re (q τ₂).imI) ∧
      Tendsto (fun τ : ℝ => runnerUpContrast (q τ).re (q τ).imI) atTop (nhds 1) ∧
      (∀ c_min : ℝ, 0 < c_min → c_min < 1 →
        let τ_halt := contrastHaltTime r1 r2 c_min Δ
        runnerUpContrast (q τ_halt).re (q τ_halt).imI = c_min ∧
        (∀ τ : ℝ, c_min ≤ runnerUpContrast (q τ).re (q τ).imI ↔ τ_halt ≤ τ) ∧
        (∀ τ : ℝ, τ < τ_halt → runnerUpContrast (q τ).re (q τ).imI < c_min) ∧
        (r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min))) ∧
        (∀ (K : ℕ) (τ : ℝ) (b : Fin K → ℝ),
          (∀ k : Fin K, b k ≤ (q τ).imI) →
          let arr := appendQuietBath ![(q τ).re, (q τ).imI] b
          arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) =
            runnerUpContrast (q τ).re (q τ).imI ∧
          (c_min ≤ arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) ↔ τ_halt ≤ τ) ∧
          (∀ q_fl : ℝ, 0 < q_fl → (∀ k : Fin K, q_fl ≤ b k) →
            totalDomFrac arr (liftTopIdx (M := 0) (K := K) 0) ≤
              1 / (1 + (K : ℝ) * q_fl ^ 2))))) :=
  ⟨thm4_partA_drowning_and_tautology, thm4_partB_contrast_and_bath_invariance, thm4_partC_lohe_halting⟩

end RunnerUpContrastAndBathInvariance

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_clause_role_binding_swap_separation_and_anaphoric_pauli : NodeMeta :=
  { decl := ``clause_role_binding_swap_separation_and_anaphoric_pauli,
    rung := 0, kind := .proven, root := .rooted,
    title := "CLAUSE-PHASED ORTHOGONAL ROLE-BINDING, SUBJECT-OBJECT SWAP SEPARATION & ROLE-SELECTIVE ANAPHORIC PAULI CONSERVATION ON S^3 SUBSET H LOHERHS (LOHERHS ROOTING + flat-ambient bilinear Foundation.Rung0.motherEnergy representation quatBondEnergy; Parts (a)-(c) are finite-dimensional algebra/scoring and Part (d) couples exact D = 4 constant-drive loheDriveCurve ODEs with roleKeys4; motivated by Stage S7 d438) - proves: (a) flat bag pooling flatBag w_S w_R w_O obeys flatBag_SRO - flatBag_ORS = (w_S - w_O) * (z_S - z_O), forcing identically zero swap distance and zero linear readout separation whenever w_S = w_O (iff w_S = w_O or z_S = z_O); (b) consuming Module 31 tensorBind under orthonormal role keys K : Fin 3 -> Fin D -> R recovers exact z_S, z_R, z_O with Subject-phase swap separation vecNormSq(z_S - z_O) (> 0 iff z_S != z_O), zero Relation crosstalk, Object-phase separation vecNormSq(z_S - z_O), and exact Frobenius separation frobSq(T_SRO - T_ORS) = 2 * vecNormSq(z_S - z_O); (c) uniform cross-sentence Pauli penalty lam_P > 0 reduces committed Subject margin by lam_P and forces entity drift iff sem_subj - sem_rival < lam_P, whereas roleSelectivePauli (0 on Subject slot 0, lam_P on Predicate/Object slots 1, 2) preserves exact Subject margin across arbitrary mention count c : Nat while penalizing repeated predicates by lam_P (rational witness 4/5 vs 3/5 at lam_P = 3/10); and (d) D = 4 S^3 subset H loheRHS + quatBondEnergy rooting on roleKeys4 proving exact unit-norm ODE, strict Lyapunov dissipation -||loheRHS||^2 < 0, Subject-phase convergence to vecToQuat z_S and Object-phase convergence to vecToQuat z_O, vs identically zero loheRHS torque/energy/trajectory difference for symmetric flatBag (explicit witness on e_0, e_1, e_2, qBasis 3)",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; OrthogonalTensorBindingPoEAndConvexEM.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438" }

def node_confidence_gated_poe_fluency_and_class_support_escape : NodeMeta :=
  { decl := ``confidence_gated_poe_fluency_and_class_support_escape,
    rung := 0, kind := .proven, root := .rooted,
    title := "SYNTAX-CONFIDENCE-GATED MIND MIXTURE, ADDITIVE GIBBS FLIP PREVENTION & DISTRIBUTIONAL CLASS SUPPORT-INTERSECTION ESCAPE ON S^1 SUBSET S^3 SUBSET H LOHERHS (LOHERHS ROOTING + flat-ambient bilinear Foundation.Rung0.motherEnergy representations twoOscMotherEnergy and geomContextEnergy; Parts (a)-(b) analyze static discrete distributions and piecewise syntaxConfGate; Part (c) feeds linearMix probabilities directly into twoOscAmpQuat loheRHS; motivated by Stage S7 d438) - proves: (a) whenever gibbsFlipBeta_closed <= gibbsFlipBeta_open, every global additive Gibbs tilt beta strong enough to inject Mind target w_mind on an open slot flips the closed grammatical slot (explicit 3-token witness closedSlotSyn3 = ![3/4, 1/8, 1/8], openSlotSyn3 = ![1/2, 1/4, 1/4] with log 6 / 10 < log 2), whereas margin-gated syntaxConfGate simultaneously preserves grammatical Top-1 on every closed slot (uniformly over ALL Mind distributions for 0 <= alpha_c < delta_thresh/(delta_thresh + 1)) and strictly selects w_mind on open slots (exact pairwise sharpness iff delta_o/(delta_o + Delta_mind) < alpha); (b) distributional class-lifted syntax classLiftedSyntax = linearMix p_ngram (classSyntaxDist P_ctx P_emit) eta preserves simplex normalization, breaks pure word-level PoE support-hole veto (p_ngram w_novel = 0) iff exists k with P_ctx k > 0 and P_emit k w_novel > 0, guarantees positive poeUnnorm and poeNorm with finite cross-entropy <= -log(eta * P_ctx k* * P_emit k* w_novel), and still strictly vetoes genuinely ungrammatical tokens (concrete 3-token 2-class witness at eta = 1/5); and (c) S^1 subset S^3 subset H loheRHS + twoOscMotherEnergy rooting showing ungated high Mind drive flips the closed-slot oscillator into the ungrammatical attractor while syntaxConfGate preserves closed-slot grammatical attraction uniformly over all Mind distributions and attracts to Mind on open slots",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; DynamicContextRoutingAndGoldilocksMix.lean; OrthogonalTensorBindingPoEAndConvexEM.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438" }

def node_episodic_return_vs_ema_and_cache_separation : NodeMeta :=
  { decl := ``episodic_return_vs_ema_and_cache_separation,
    rung := 0, kind := .proven, root := .rooted,
    title := "NON-LOCAL DISTRACTOR-SEPARATED EPISODIC RETURN VS. EXPONENTIAL EMA COLLAPSE & UNIGRAM CACHE PENALTY ON JOINT OUTER-INNER S^3 SUBSET H LOHERHS FIBER (LOHERHS ROOTING + flat-ambient bilinear Foundation.Rung0.motherEnergy representations geomContextEnergy, outerProbeEnergy and quatBondEnergy; Part (a) assumes distractors orthogonal to u_A, non-positive target alignment <d t, u w*> <= 0, and nonnegative base-expected alignment; motivated by Stage S7 d438) - proves: (a) docEmaState gamma u_A d L has exact alignment gamma^L -> 0, exact Boltzmann-Gibbs log-likelihood upper bound <= beta * Delta_align * gamma^L (and <= 2 * beta * M_u * gamma^L under |<u_A, u v>| <= M_u), and explicit closed-form horizon emaCollapseHorizon forcing EMA gain strictly below any epsilon > 0; (b) token-ID unigram cache incurs exact log(1 - lam) < 0 penalty on any zero-count token and on any finite-window evicted token (windowUnigramDist with W <= distractors.length); and (c) subspace-factored commitBlockOp/iterBlockOp recall preserves outerProj = u_A, outerProbeEnergy, and L-independent positive gain Delta_mind > 0 for all L : Nat (coinciding with EMA at L = 0), strictly beating unigram cache for all L by Delta_mind + |log(1 - lam)| and strictly beating docEmaState for all L >= emaCollapseHorizon, welded to Wave 17's continuous-time jointCommitFiberCurve loheRHS ODE (zero outer velocity, active unit-norm inner loheRHS), D = 4 quatBondEnergy preservation -1 vs EMA decay -(gamma^L) -> 0, and an explicit rational witness at gamma = 1/2, beta = log 4, lam = 1/5",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; CacheBurstinessPortalAndLoopClosure.lean; SelfAlienationAndSymmetricHoardingLaw.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438" }

def node_runner_up_contrast_halting_and_bath_invariance : NodeMeta :=
  { decl := ``runner_up_contrast_halting_and_bath_invariance,
    rung := 0, kind := .proven, root := .rooted,
    title := "TAUTOLOGICAL LIT-ONLY NORMALIZATION DEGENERACY VS. NON-TAUTOLOGICAL ALL-OSCILLATOR RUNNER-UP CONTRAST & O(M) QUIET-BATH INVARIANCE ON S^1 SUBSET S^3 SUBSET H LOHERHS (LOHERHS ROOTING + flat-ambient bilinear Foundation.Rung0.motherEnergy representation twoOscMotherEnergy; quiet-bath invariance holds whenever appended bath oscillators satisfy b k <= runnerUpAmp; Part (c) welds twoOscAmpQuat loheRHS to appendQuietBath without bath-to-winner ODE back-coupling; motivated by Stage S7 d438 M5) - proves: (a) totalDomFrac coincides with ThermalReading.share and collapses as A^2/(A^2 + n q^2) -> 0 on oneLitBath, whereas litDomFrac theta a i_top = 1 identically whenever n_lit = 1 (linked to ThermalReading.floor_share_one); (b) all-oscillator runnerUpContrast (a_1 - a_2)/a_1 lies in [0, 1], is strictly decreasing in a_2, separates tight vs clean n_lit = 1 rivals (theta = 4/5: ![1, 3/4] gives 1/4 vs ![1, 1/4] giving 3/4 while litDomFrac = 1 on both), and is identically invariant to appending arbitrary K : Nat quiet bath oscillators b k <= runnerUpAmp while totalDomFrac <= a_top^2/(a_top^2 + K q^2) -> 0; and (c) along Wave 19's S^1 subset S^3 subset H loheRHS trajectory twoOscAmpQuat r1 r2 c_1 c_2 (c_2 < c_1, strict twoOscMotherEnergy dissipation -||loheRHS||^2 < 0), runnerUpContrast equals 1 - (r2/r1)*exp(-(c_1 - c_2)*tau) identically, grows strictly monotonically to 1, reaches c_min in (0, 1) iff tau >= contrastHaltTime = log((r2/r1)/(1 - c_min))/(c_1 - c_2) (Theta(1/Delta) scaling for r1 = r2), and remains identically K-invariant when embedded in appendQuietBath with arbitrary K : Nat quiet oscillators <= (q tau).imI while totalDomFrac <= 1/(1 + K q_fl^2) -> 0",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; ThermalReading.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438 M5" }

end Foundation.Rung0.FluentRoleBoundSpeechAndEpisodicReturn
