/-
Rung 0 (substrate) — CLAUSE-PHASED ORTHOGONAL ROLE-BINDING & ROLE-SELECTIVE SUBJECT EXEMPTION,
SYNTAX-CONFIDENCE-GATED MIXTURE & DISTRIBUTIONAL CLASS SUPPORT-INTERSECTION ESCAPE,
DISTRACTOR-WRITING ORTHOGONAL EPISODIC RETURN VS. EMA COLLAPSE & CACHE EVICTION, AND
ALL-OSCILLATOR RUNNER-UP CONTRAST, K-BATH-SIZE INVARIANCE, & STATIC-FLOOR HALTING DICHOTOMY ON `S³ ⊂ ℍ`
(Wave 21 formalization motivated by the Stage S7 `d438` walls on role-bound clause readout,
multi-mention subject retention, syntax-vs-semantic arbitration, distractor-separated episodic
return, and large quiet-bath halting contrast).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted object reached directly by ALL 4 theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`clause_role_binding_swap_separation_and_anaphoric_pauli`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)` via `twoOscAmpQuat` driven by
    multi-mention uniform vs. slot-0-exempt scores and in Part `(d)` via exact global
    continuous-time constant-drive `S³ ⊂ ℍ` Lohe ODE `HasDerivAt q (loheRHS (q t) (-D)) t` for
    general nonzero `D` and for unit-norm clause-phased drive `D_p = clausePhaseDrive K z_S z_R z_O p`,
    paired with bilinear inner-product energy `quatBondEnergy (q t) D = -⟪q t, D⟫` and diagonal
    quadratic energy `twoOscMotherEnergy` dissipating at `-‖loheRHS‖²`).
  - Theorem 2 (`confidence_gated_poe_fluency_and_class_support_escape`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)`: exact global continuous-time
    two-oscillator competition ODE on the positive abelian `S¹` slice `{⟨a1, a2, 0, 0⟩} ⊂ S³ ⊂ ℍ`,
    `HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ` with drives set to
    `linearMix p_syn p_mind α`, paired with `twoOscMotherEnergy g1 g2 (q t)` dissipating at
    `-‖loheRHS‖²`, strictly `< 0` when `g1 ≠ g2`, instantiated via computed `syntaxMargin`).
  - Theorem 3 (`episodic_return_vs_ema_and_cache_separation`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c2a)` via `D = 4` `S³ ⊂ ℍ`
    `loheDriveCurve` driven directly by `vecToQuat (epiRecall u_A (episodicOrthoStore ...))` vs.
    `vecToQuat (docEmaState ...)`, and in Part `(c2b)` via `S¹ ⊂ S³ ⊂ ℍ` `twoOscAmpQuat` driven
    directly by `geomContextProb` (episodic recall vs. `docEmaState`) and `cacheMix` probabilities,
    paired with `quatBondEnergy`, `twoOscMotherEnergy`, `outerProbeEnergy`, and `geomContextEnergy`).
  - Theorem 4 (`runner_up_contrast_halting_and_bath_invariance`):
    `Foundation.Rung0.loheRHS` (direct appearance in Part `(c)`: exact global continuous-time
    winner-vs-runner-up competition ODE `twoOscAmpQuat r1 r2 c₁ c₂` governed by
    `loheRHS (q τ) (-diagDriveQuat ![c₁, c₂, 0, 0] (q τ))` and `twoOscMotherEnergy c₁ c₂ (q t)`,
    proving exact closed-form `runnerUpContrast = 1 - (r2 / r1) * exp(-(c₁ - c₂) * τ)`, exact
    halting time `contrastHaltTime` with `Δ * τ_halt = log(1 / (1 - c_min))` for `r1 = r2`,
    per-`τ` `K`-bath-size invariance when `0 ≤ b k ≤ (q τ).imI`, AND the exact static fixed-floor
    bath halting dichotomy for any fixed `0 < B` across all `τ : ℝ`).
- **Upstream `.mathematics` / `.rooted` geometric & structural scaffolds consumed (exact inventory):**
  - Module 31 (`OrthogonalTensorBindingPoEAndConvexEM`): `tensorBind`, `isOrthonormal`,
    `vecNormSq`, `poeUnnorm`, `poeZ`, `poeNorm`, `orthogonal_tensor_binding_and_crosstalk_geometry`,
    and `boltzmann_poe_support_intersection_kl_barycenter_and_oversharpening`.
  - Wave 15 (`CacheBurstinessPortalAndLoopClosure`): `IsProbDist`, `IsPosProbDist`, `cacheMix`,
    `geomContextEnergy`, `geomPartition`, `geomContextProb`,
    `unigram_cache_vs_geometric_context_separation`.
  - Wave 16-B (`DynamicContextRoutingAndGoldilocksMix`): `linearMix`, `gibbsFlipBeta`,
    `mahalanobis_goldilocks_kappa_and_mixture_top1_preservation`.
  - Wave 17 (`SelfAlienationAndSymmetricHoardingLaw`): `emaSingleSlot`, `commitBlockOp`,
    `iterBlockOp`, `outerProj`, `outerProbeEnergy`, `vecToQuat`,
    `subspace_factored_commit_slot_retention_and_filler_invariance`.
  - Wave 19 (`RestingRingWinnerTakeAllAndRivalCancellation`): `quatCoords`, `qBasis`,
    `quatBondEnergy`, `twoOscMotherEnergy`, `twoOscAmpPartition`, `twoOscAmp1`, `twoOscAmp2`,
    `twoOscAmpQuat`, `loheDenom`, `loheUCoeff`.
  - `ThermalReading`: `power`, `share`, `share_bound_tendsto_zero`, `floorRead`, `floor_share_one`.
  - `ChiralStrategyAndGaugeComposition` (`colVec`,
    `procrustes_gauge_transport_exact_optimality_and_noncommutativity`),
    `ZeroNNFrontierTheorems` (`ZeroNNFrontier.frobSq`), `BridgeLohe` (`loheRHS`,
    `loheRHS_eq_neg_tangentProj`), `SpineSU2` (`SpineSU2.qI`),
    `TimeAsDepthAndAdaptiveSettling` (`diagDriveQuat`),
    `ContinuousCurveFiberSymbolicTransport` (`concatVec`, `innerSlotLift`, `blockDiagMat`), and `MotherPrimitive`.

WHAT THIS MODULE PROVES (4 kernel-checked Rung-0 `NodeMeta` theorems; all 4 genuinely `.rooted`
onto `Foundation.Rung0.loheRHS`; zero `sorry`, zero custom axioms, zero existential witness erasure):

1. **Clause-Phased Orthogonal Role-Binding, Subject↔Object Swap Separation, & Role-Selective
   Subject Exemption vs. Uniform Multi-Mention Additive Penalty
   (`clause_role_binding_swap_separation_and_anaphoric_pauli`,
   `.rooted` via `Foundation.Rung0.loheRHS`, `quatBondEnergy`, `twoOscMotherEnergy`):**
   - **(a) Flat Bag Pooling Swap Blindness & Weight-Asymmetry Converse:**
     For `flatBag w_S w_R w_O z_S z_R z_O = w_S • z_S + w_R • z_R + w_O • z_O`:
     `flatBag_SRO - flatBag_ORS = (w_S - w_O) • (z_S - z_O)`, so whenever `w_S = w_O`, swapping
     `(z_S, z_R, z_O) ↔ (z_O, z_R, z_S)` yields zero difference, zero squared norm, and zero linear
     readout separation `⟨h, flatBag_SRO⟩ - ⟨h, flatBag_ORS⟩ = 0` for every `h : Fin D → ℝ`; exact
     swap blindness holds iff `w_S = w_O ∨ z_S = z_O`.
   - **(b) Clause-Phased Orthogonal Role Tensor Binding (`clauseBind K z_S z_R z_O = tensorBind K ![z_S, z_R, z_O]`):**
     Consuming Module 31 (`orthogonal_tensor_binding_and_crosstalk_geometry`), under any orthonormal
     role key family `K : Fin 3 → Fin D → ℝ`, right-multiplying by `K p` recovers `z_S, z_R, z_O`
     exactly, with Subject-phase swap difference `z_S - z_O` (squared norm `vecNormSq (z_S - z_O)`,
     `> 0 ↔ z_S ≠ z_O`), zero Relation-phase crosstalk `(T_SRO - T_ORS) *ᵥ (K 1) = 0`, Object-phase
     swap difference `z_O - z_S` (squared norm `vecNormSq (z_S - z_O)`), and exact Frobenius
     separation `frobSq (T_SRO - T_ORS) = 2 * vecNormSq (z_S - z_O)` (`> 0 ↔ z_S ≠ z_O`).
   - **(c) Multi-Mention Uniform Additive Penalty Drift Horizon vs. Role-Selective Subject Exemption
     by Design + `loheRHS` Coupling:**
     With `anaphoricScore sem pauli = sem - pauli`, `uniformPauli lam_P _ = lam_P`, and
     `roleSelectivePauli lam_P p = if p = 0 then 0 else lam_P` (exempting slot `0` by definition):
     across arbitrary mention count `c : ℕ`, uniform penalty lowers Subject margin by `c * lam_P`,
     flipping `sem_subj` below `sem_rival` **iff** `sem_subj - sem_rival < c * lam_P` (exact tie at `=`),
     with closed-form drift horizon `pauliDriftHorizon sem_subj sem_rival lam_P = ⌊max 0 ((sem_subj - sem_rival) / lam_P)⌋ + 1`
     forcing strict flip for every `c ≥ c_drift` (and non-flipped `≤` for `c < c_drift` when
     `sem_rival < sem_subj`). Role-selective subject exemption (`roleSelectivePauli lam_P 0 = 0` by
     design) preserves `sem_subj - sem_rival` for all `c : ℕ` while penalizing slots `p ∈ {1, 2}` by
     `c * lam_P`. Coupled directly into `twoOscAmpQuat 1 1` `Foundation.Rung0.loheRHS` +
     `twoOscMotherEnergy`: for `sem_rival < sem_subj` and `lam_P > 0`, uniform penalty flips the
     `S¹ ⊂ S³` oscillator to the rival attractor (`imI → 1`) for every `c ≥ c_drift` whereas
     slot-0 exemption retains the Subject attractor (`re → 1`) for all `c : ℕ` (4-distinct-value
     witness: `sem_subj = 4/5, sem_rival = 3/5, sem_rep = 7/10, sem_fresh = 13/20, lam_P = 3/20`,
     `pauliDriftHorizon = 2`).
   - **(d) General Nonzero-Drive `D` & Unit-Norm Clause-Phased `D = 4` `S³ ⊂ ℍ` `loheRHS` Rooting:**
     Exports `loheDriveCurve` on general unit `q₀ : ℍ` and general nonzero drive `D : ℍ`: exact
     `‖q t‖ = 1`, `HasDerivAt q (loheRHS (q t) (-D)) t`, `quatBondEnergy (q t) D = -⟪q t, D⟫`
     dissipation at `-‖loheRHS (q t) (-D)‖²`, **exact two-way `↔`** strict dissipation
     `-(‖loheRHS (q t) (-D)‖²) < 0 ↔ |⟪q₀, D / ‖D‖⟫| < 1`, **exact two-way `↔`** equilibrium
     `loheRHS (q t) (-D) = 0 ↔ |⟪q₀, D / ‖D‖⟫| = 1`, and convergence `q t → D / ‖D‖` whenever
     `-1 < ⟪q₀, D / ‖D‖⟫`. Specializing to orthonormal `K` (`roleKeys4`) and unit-norm `z_S, z_O`:
     proves exact Subject (`p = 0`) vs. Object (`p = 2`) convergence, **universal `SRO` vs. `ORS`
     initial `loheRHS` torque separation**
     `‖loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0)‖² = vecNormSq (z_S - z_O) - ⟪vecToQuat z_S - vecToQuat z_O, q₀⟫²`
     (strictly `> 0 ↔ ⟪vecToQuat z_S - vecToQuat z_O, q₀⟫² < vecNormSq (z_S - z_O)`), identical
     torque/energy/trajectory under symmetric `flatBag` (directly from `flatBag_SRO = flatBag_ORS`),
     and a concrete `D = 4` witness on `roleKeys4, e₀, e₁, e₂, qBasis 3`.

2. **Syntax-Confidence-Gated Mixture, Fixed-`α` Necessity, Additive Gibbs Tilt Analysis, &
   Distributional Class Support-Intersection Escape
   (`confidence_gated_poe_fluency_and_class_support_escape`,
   `.rooted` via `Foundation.Rung0.loheRHS`, `twoOscMotherEnergy`, and `geomContextEnergy` via `geomContextProb`):**
   - **(a) Global Additive Gibbs Tilt, Universal Pairwise Fixed-`α` Impossibility (`↔`), & Computed-Margin Gate:**
     1. *Global additive Gibbs tilt:* Whenever `gibbsFlipBeta_closed ≤ gibbsFlipBeta_open`, every `β`
        that flips the open slot also flips the closed slot. On the concrete witness
        (`closedSlotSyn3 = ![3/4, 1/8, 1/8]`, `openSlotSyn3 = ![1/2, 1/4, 1/4]`), arithmetically this
        requires alignment ratio `Δu_c / Δu_o ≥ log 6 / log 2 ≈ 2.585` (Lean witnesses ratio `10` via
        `closedSlotAlign3`, giving `log 6 / 10 < log 2`, and ratio `1` via `openSlotAlign3`).
        Explicitly proves the **equal-alignment converse**: when `Δu_c = Δu_o = 1` (`openSlotAlign3`
        on both slots), `gibbsFlipBeta_closed = log 6 > log 2` and `β = 1` cleanly preserves
        closed-slot `0` while injecting open-slot `1`.
     2. *Universal pairwise fixed-`α` necessity (`↔`):* Under exact gaps `p_c w_syn - p_c w_bad = δ_c > 0`,
        `p_o w_oth - p_o w_mind = δ_o ≥ 0`, `p_mind_o w_mind - p_mind_o w_oth = Δ_mind > 0`, no
        single un-gated `α ∈ [0, 1]` simultaneously preserves the closed-slot pairwise ordering
        (`w_syn` beats `w_bad` under point-mass `p_adv`) and selects `w_mind` over `w_oth` on the
        open slot **iff** `δ_c * Δ_mind ≤ δ_o` (equivalently `δ_c / (δ_c + 1) ≤ δ_o / (δ_o + Δ_mind)`),
        with strict flip whenever `δ_c * Δ_mind < δ_o` (impossibility carries over directly to Top-1,
        while the converse is pairwise).
     3. *Computed `syntaxMargin` gate & concrete witness:* Defines `syntaxMargin p w_top` directly
        from `p` and proves `syntaxConfGate δ_thresh α_c α_o (syntaxMargin p w_top)` routes closed
        and open slots automatically, preserving closed-slot Top-1 uniformly over ALL
        `IsProbDist p_mind_c` (`0 ≤ α_c < δ_thresh / (δ_thresh + 1)`) and selecting `w_mind` on open
        slots (exact pairwise sharpness iff `δ_o / (δ_o + Δ_mind) < α`). Witnessed on
        `closedSlotSyn3`, `openSlotSyn3`, and `openSlotMind3 = ![1/4, 1/2, 1/4]` (`δ_c = 5/8`,
        `δ_o = 1/4`, `Δ_mind = 1/4`, so `5/13 < 1/2`: NO single `α ∈ [0, 1]` works, while
        computed-margin `syntaxConfGate (1/2) (1/4) (3/4)` succeeds with open-slot `7/16 > 5/16, 4/16`).
   - **(b) Distributional Class-Lifted Syntax Support-Intersection Escape:**
     For `classSyntaxDist P_ctx P_emit w = ∑ k, P_ctx k * P_emit k w` and
     `classLiftedSyntax = linearMix p_ngram (classSyntaxDist P_ctx P_emit) η`: proves simplex
     preservation (`IsProbDist`), pure word-level PoE veto on `p_ngram w_novel = 0` (`poeUnnorm = 0`,
     and `0 < poeZ → IsProbDist poeNorm ∧ poeNorm w_novel = 0`), exact smoothed-support iff
     `0 < p_smooth w_novel ↔ ∃ k, 0 < P_ctx k ∧ 0 < P_emit k w_novel`, PoE escape under the explicit
     precondition `0 < p_mind w_novel` (`0 < poeUnnorm`, `0 < poeZ`, `IsProbDist poeNorm`,
     `0 < poeNorm`, and `-log (p_smooth w_novel) ≤ -log (η * P_ctx k* * P_emit k* w_novel)`),
     symmetric ungrammatical-token PoE veto converse (`0 < poeZ → IsProbDist poeNorm ∧ poeNorm = 0`),
     and a 3-token, 2-class rational witness at `η = 1/5`.
   - **(c) Genuine `S¹ ⊂ S³ ⊂ ℍ` `loheRHS` & `twoOscMotherEnergy` Arbitration + Concrete Witness:**
     Feeds `linearMix` probabilities directly into `twoOscAmpQuat 1 1 g1 g2`: exact `loheRHS` ODE,
     `twoOscMotherEnergy` dissipation `-‖loheRHS‖²` (strictly `< 0` when `g1 ≠ g2`), exact `τ = 0`
     velocity `(g1 - g2) / (2 * √2)`, and concrete 3-token instantiation showing fixed-`α` `loheRHS`
     impossibility, ungated `α = 3/4` closed-slot flip (`imI → 1`), and computed-margin
     `syntaxConfGate` success (`re → 1` on closed slot uniformly over all `p_mind_c`; `imI → 1` on
     open slot).

3. **Distractor-Writing Orthogonal Episodic Return vs. Exponential EMA Collapse & Unigram Cache
   Eviction Penalty (`episodic_return_vs_ema_and_cache_separation`,
   `.rooted` via `Foundation.Rung0.loheRHS`, `quatBondEnergy`, `twoOscMotherEnergy`,
   `geomContextEnergy`, `outerProbeEnergy`):**
   - **(a) Exponential EMA Log-Likelihood Gain Collapse Across Intervening Distractors:**
     For `docEmaState γ u_A d L = emaSingleSlot (1 - γ) u_A d L` (`0 < γ < 1`), unit `u_A`,
     orthogonal distractors `∀ t, ⟨d t, u_A⟩ = 0`, and the single translation-invariant distractor
     alignment bound `∀ t, ⟨d t, u w*⟩ ≤ ∑ v, p_base v * ⟨d t, u v⟩`: proves exact alignment decay
     `⟨s_L, u_A⟩ = γ ^ L → 0`, exact Boltzmann-Gibbs log-likelihood gain upper bound
     `log (p_ema(L) w*) - log (p_base w*) ≤ β * Δ_align * γ ^ L` (and `≤ 2 * β * M_u * γ ^ L` under
     `|⟨u_A, u v⟩| ≤ M_u`), and explicit closed-form horizon `emaCollapseHorizon γ (β * Δ_align) ε`
     forcing EMA log-likelihood gain strictly below `ε > 0` for all `L ≥ emaCollapseHorizon`
     (assuming `0 < Δ_align`).
   - **(b) Token-ID Unigram Cache Penalty Floor & Pre- and Post-Eviction Finite-Window Law:**
     Proves exact `log (1 - lam) < 0` penalty on any zero-count token `q_cache w* = 0`, AND for
     sliding-window `windowUnigramDist` with `w* ∈ targets`: proves positive pre-eviction frequency
     `0 < windowUnigramDist targets targets.length w*` followed by exact eviction
     `windowUnigramDist (targets ++ distractors) W w* = 0` and exact `log (1 - lam) < 0` penalty
     whenever `0 < W ≤ distractors.length` and `∀ x ∈ distractors, x ≠ w*`.
   - **(c) Distractor-Writing Orthogonal Episodic Store (`episodicOrthoStore`), Direct `loheRHS`
     Couplings, & Non-Degenerate Witness:**
     1. `episodicOrthoStore γ u_A d` writes every distractor `d t` into the orthogonal complement
        `u_A^⊥` (`orthoProjCompl u_A (s_epi L) = docEmaState γ 0 (P_⊥ ∘ d) L`,
        `s_epi 1 = u_A + (1 - γ) • orthoProjCompl u_A (d 0)`). In `episodicOrthoStore`, the `u_A`
        coordinate is held at `1` by definition and `epiRecall` reads only `⟨s, u_A⟩`, so lag
        invariance holds for every `d` (a design property of an exact `u_A`-aware projector rather
        than dynamic retention under unprojected noise); the Wave 17 `commitBlockOp` / `iterBlockOp`
        / `outerProbeEnergy` conjuncts are stated alongside it. Under maximal non-degenerate
        alignment (`∀ v, ⟨u_A, u v⟩ ≤ ⟨u_A, u w*⟩` and `∃ v₀, ⟨u_A, u v₀⟩ < ⟨u_A, u w*⟩`), proves
        `Δ_mind > 0`, `L = 0` identity with EMA, all-`L` dominance over zero-count cache by
        `Δ_mind + |log (1 - lam)|`, and strict dominance over `docEmaState` for all
        `L ≥ emaCollapseHorizon γ (β * Δ_align) Δ_mind`.
     2. Direct `D = 4` `S³ ⊂ ℍ` `loheDriveCurve` (`loheRHS` + `quatBondEnergy`): episodic recall
        drive `D_epi = vecToQuat (epiRecall ...) = q_A` (constant in `L`) converges to `q_A`
        (`quatBondEnergy → -1`) whenever `-1 < ⟪q₀, q_A⟫`, whereas `vecToQuat (docEmaState ...)` has
        `quatBondEnergy = -(γ ^ L) → 0` and normalized `loheRHS` attractor alignment
        `γ ^ L / ‖D_ema L‖` (`→ 0` under any uniform positive norm floor `0 < c_d ≤ ‖D_ema L‖`).
     3. Direct `S¹ ⊂ S³ ⊂ ℍ` `twoOscAmpQuat` (`loheRHS` + `twoOscMotherEnergy`): under base rival
        preference `p_base w* < p_base w_r`, Episode-A ordering flip `p_mind w_r < p_mind w*`, and
        distractor condition `∀ t, ⟨d t, u w*⟩ ≤ ⟨d t, u w_r⟩`, episodic recall locks `loheRHS` onto
        `w*` (`re → 1`) for ALL `L`, while both zero-count `cacheMix` and `docEmaState` (for
        `L ≥ L_flip`) collapse `loheRHS` back to rival `w_r` (`imI → 1`).
     4. Non-degenerate concrete rational witness (`V = 2, D = 2`, `p_b = ![1/3, 2/3]`,
        `u_emb = ![![1, 0], ![-1, 1]]`, `d = ![0, 1]` with `⟨d, u_emb 1⟩ = 1 ≠ 0`, `γ = 1/2`,
        `β = log 4`, `lam = 1/5`, `Q_w = fun _ => !![-1]`, `h_in_w = ![1]`, `targets = [0]`,
        `distractors = [1, 1]`): witnesses nontrivial store write `![1, 1/2] ≠ u_A`, nontrivial
        `iterBlockOp` inner-block flip with invariant `outerProj = u_A`, pre-eviction `q_pre 0 = 1`
        vs. post-eviction `q_ev 0 = 0`, exact probabilities `4/15 < 1/3 < 1/2 < 8/9`, exact
        `emaCollapseHorizon = 1`, all-`L ≥ 1` log-likelihood dominance, and `loheRHS` attractor lock
        (`re → 1`) vs. cache & all-`L ≥ 2` EMA reversal (`imI → 1`).

4. **Tautological Lit-Only Normalization Degeneracy vs. Non-Tautological All-Oscillator Runner-Up
   Contrast, `K`-Bath-Size Quiet-Bath Invariance, & Static Fixed-Floor Bath Halting Dichotomy
   (`runner_up_contrast_halting_and_bath_invariance`,
   `.rooted` via `Foundation.Rung0.loheRHS`, `twoOscMotherEnergy`):**
   - **(a) Quiet-Bath Drowning vs. Lit-Only Tautology Degeneracy (`d438 M5`):**
     Links `totalDomFrac` identically to `ThermalReading.share`, proves `0 < totalDomFrac (oneLitBath A q n) 0`
     with `totalDomFrac (oneLitBath A q n) 0 = A² / (A² + n q²) → 0` for `0 < A, 0 < q`, and proves
     `litDomFrac θ a i_top = 1` identically whenever `n_lit = 1` (linked to `ThermalReading.floor_share_one`).
   - **(b) Non-Tautological Runner-Up Contrast & `K`-Bath-Size Quiet-Bath Invariance:**
     For `runnerUpContrast a₁ a₂ = (a₁ - a₂) / a₁` and nonnegative arrays (`∀ i, 0 ≤ a i`,
     `0 < a i_top`, `∀ j, a j ≤ a i_top`): proves `[0, 1]` range, boundary iff (`0 ↔ a₂ = a₁`,
     `1 ↔ a₂ = 0`), strict decrease in `a₂`, `n_lit = 1` separation witness (`θ = 4/5`, `![1, 3/4]`
     vs. `![1, 1/4]`: `1/4 < 3/4` while both have `litDomFrac = 1`), and exact `K`-bath-size
     invariance under `appendQuietBath` for any `K : ℕ` nonnegative quiet oscillators
     `0 ≤ b k ≤ runnerUpAmp a i_top`, contrasted with `totalDomFrac ≤ a_top² / (a_top² + K q²) → 0`
     (with explicit constant-floor witness `b_const = fun _ => q` proving non-vacuity).
   - **(c) `S¹ ⊂ S³ ⊂ ℍ` `loheRHS` Halting Law: Per-`τ` `K`-Bath Invariance + Static Fixed-Floor
     Bath Dichotomy + Concrete Witnesses:**
     Along `twoOscAmpQuat r1 r2 c₁ c₂` (`0 < r1, 0 < r2, c₂ < c₁`): proves exact `loheRHS` ODE,
     strict `twoOscMotherEnergy` dissipation `-‖loheRHS‖² < 0`, exact closed-form
     `runnerUpContrast (q τ).re (q τ).imI = 1 - (r2 / r1) * exp(-Δ * τ)` strictly increasing to `1`,
     exact halting time `τ_halt = contrastHaltTime r1 r2 c_min Δ` with `c_min ≤ contrast ↔ τ_halt ≤ τ`,
     exact positivity `0 < τ_halt ↔ (1 - c_min) * r1 < r2`, exact `r1 = r2` scaling
     `Δ * τ_halt = log (1 / (1 - c_min))`, per-`τ` `K`-bath invariance whenever
     `0 ≤ b k ≤ (q τ).imI` with `1 / (1 + K * q_fl²) → 0`, AND the **static fixed-floor bath
     halting dichotomy** for any fixed maximum bath floor `0 < B` across all `τ : ℝ`:
     1. Exact bridge `arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b) (liftTopIdx 0) = staticBathContrast r1 r2 c₁ c₂ B τ`
        for any `b : Fin (K + 1) → ℝ` with max `B`;
     2. Universal strict ceiling `staticBathContrast < 1 - B` for all `τ : ℝ` and asymptotic limit `→ 1 - B`;
     3. **Non-halting obstruction:** whenever `1 - c_min ≤ B`, `staticBathContrast < c_min` for all `τ : ℝ` (never halts);
     4. **Exact reachability & halting-time preservation:** whenever `B < 1 - c_min`,
        `c_min ≤ staticBathContrast ↔ max τ_halt (staticFloorReachTime r1 r2 B c_min Δ) ≤ τ`, and
        the static halting time equals `τ_halt` **iff** `B ≤ (1 - c_min) * (q τ_halt).re`!
     5. Concrete witnesses at `r1 = r2 = 1, c₁ = 1, c₂ = 0`: `contrastHaltTime 1 1 (1/2) 1 = log 2`,
        `c_min = 9/10` with static floor `B = 1/5` (never halts, limit `4/5 < 9/10`) vs. `B = 1/20`
        (preserves exact halting time `log 10` for arbitrary `K + 1` bath oscillators).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone pure-geometry mathematical laws
  motivated by Stage S7 `d438` walls. No formal equivalence between these Lean definitions and any
  Python script, language model, or empirical corpus metric is proved here. Concrete rational
  parameters are deterministic proxy witnesses.
- **Theorem 1 scope:** Parts `(a)–(b)` are finite-dimensional linear algebra (`flatBag`,
  `tensorBind`); exact zero crosstalk in `(b)` requires exact `isOrthonormal K` (satisfiable for
  `3 ≤ D`, witnessed at `D = 4` by `roleKeys4`). Part `(c)` formalizes deterministic multi-mention
  additive score subtraction where slot-0 subject exemption (`roleSelectivePauli lam_P 0 = 0`) holds
  by definition, coupled to two-oscillator `S¹ ⊂ S³ ⊂ ℍ` `loheRHS` competition (as in Theorem 2,
  equal-amplitude `twoOscAmpQuat 1 1 g1 g2` attractor selection reflects the sign of `g1 - g2`).
  Part `(d)` proves constant-drive `S³ ⊂ ℍ` `loheRHS` ODEs (general nonzero `D` and unit-norm
  `clausePhaseDrive`) with bilinear inner-product energy `quatBondEnergy q D = -⟪q, D⟫`; the
  symmetric `flatBag` contrast in `(d)` is a direct substitution consequence of
  `flatBag_SRO = flatBag_ORS`.
- **Theorem 2 scope:** Part `(a)` analyzes static discrete distributions (`IsProbDist`/`IsPosProbDist`),
  piecewise threshold gate `syntaxConfGate` fed `syntaxMargin p w_top` (which evaluates the margin at
  caller-supplied leader index `w_top`, instantiated at leader `0` in the concrete witness, while
  `(a2)` and `(c2)` take hypothesized margin bounds `δ_c, δ_o` linked to `syntaxMargin` via the
  computed-margin routing conjuncts), and global Gibbs tilts (where arithmetically the closed-vs-open
  impossibility witness relies on alignment ratio `Δu_c / Δu_o ≥ log 6 / log 2`, with Lean witnessing
  ratios `10` and `1` and reversing at equal alignment `Δu_c = Δu_o = 1`). Part `(b)` models a static
  class mixture `classLiftedSyntax`; PoE escape requires `0 < p_mind w_novel` in addition to class
  support. Part `(c)` feeds `linearMix` probabilities directly as drives into two-candidate
  `S¹ ⊂ S³ ⊂ ℍ` `twoOscAmpQuat` `loheRHS` dynamics (so attractor selection reflects the sign of
  `g1 - g2`).
- **Theorem 3 scope:** Part `(a)` proves exponential EMA log-likelihood gain collapse under
  orthogonal distractors `⟨d t, u_A⟩ = 0` and the translation-invariant alignment condition
  `⟨d t, u w*⟩ ≤ ∑ v, p_base v * ⟨d t, u v⟩` (distractors aligned more strongly with `u w*` than
  their `p_base`-average are excluded). Part `(b)` models exact finite-window token-ID unigram
  counting `windowUnigramDist` assuming `w* ∈ targets` and `∀ x ∈ distractors, x ≠ w*`. Part `(c)`
  models a distractor-writing episodic store `episodicOrthoStore`: the `u_A` coordinate is held at `1`
  by definition and `epiRecall` reads only `⟨s, u_A⟩`, so lag invariance holds for every `d` (a design
  property of an exact `u_A`-aware projector `P_⊥(u_A)` rather than dynamic retention under unprojected
  noise); the Wave 17 `I_outer ⊕ Q_in` (`iterBlockOp`) conjuncts are stated alongside it. In `(c2a)`,
  `D_epi = q_A` is constant in `L`; in `(c2b)`, equal-amplitude `twoOscAmpQuat 1 1 g1 g2` attractor
  selection reflects the sign of `g1 - g2`. Any store lacking an exact `u_A`-aware projector at write
  time, retrieval routing errors, or non-orthogonal leakage into `u_A` are outside `(c)`.
- **Theorem 4 scope:** Parts `(a)–(b)` are deterministic finite-array normalization and `sup'`
  identities on nonnegative arrays (`0 ≤ a`, `0 ≤ b`, `a j ≤ a i_top`). In Part `(c)`, `τ_halt` is
  strictly positive iff `(1 - c_min) * r1 < r2` (when `(1 - c_min) * r1 ≥ r2`, initial contrast at
  `τ = 0` is already `≥ c_min` so `τ_halt ≤ 0`, which is valid on `τ : ℝ`); exact `Θ(1 / Δ)`
  scaling `Δ * τ_halt = log (1 / (1 - c_min))` is proved for balanced initialization `r1 = r2`.
  Per-`τ` bath invariance requires `0 ≤ b k ≤ (q τ).imI` at each moment `τ`; because `(q τ).imI → 0`,
  a fixed positive bath floor `B > 0` obeys the static-bath dichotomy (halting ceiling `1 - B`,
  impossible if `1 - c_min ≤ B`, and preserving `τ_halt` iff `B ≤ (1 - c_min) * (q τ_halt).re`).
  Multi-oscillator nonlinear ODE back-coupling from bath oscillators into `(q τ).re, (q τ).imI` is
  outside `(c)`.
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
where `R = ‖D‖`, `u = (1 / R) • D`, and `c₀ = ⟪q₀, u⟫` (for `D = 0`, `R = 0` so the expression
evaluates to the constant placeholder `q₀`; dynamical theorems always hypothesize `D ≠ 0`). -/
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
    (∀ t : ℝ, -(‖loheRHS (q t) (-D)‖ ^ 2) < 0 ↔ |c₀| < 1) ∧
    (∀ t : ℝ, loheRHS (q t) (-D) = 0 ↔ |c₀| = 1) ∧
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
  have hstrict : ∀ t : ℝ, -(‖loheRHS (loheDriveCurve q₀ D t) (-D)‖ ^ 2) < 0 ↔ |c₀| < 1 := fun t => by
    have hr := haux.2.2.2.2 t
    change ‖loheRHS (loheDriveCurve q₀ D t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 at hr
    rw [hr]
    have hden_pos : 0 < (loheDenom c₀ R t) ^ 2 := sq_pos_of_pos (loheDenom_pos_w21 hc₀_sq R t)
    have hR2_pos : 0 < R ^ 2 := sq_pos_of_pos hR
    constructor
    · intro hneg
      have hpos : 0 < R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 := by linarith
      have hnum : 0 < R ^ 2 * (1 - c₀ ^ 2) := (div_pos_iff_of_pos_right hden_pos).mp hpos
      have h1mc : 0 < 1 - c₀ ^ 2 := pos_of_mul_pos_right hnum hR2_pos.le
      exact abs_lt.mpr ⟨by nlinarith, by nlinarith⟩
    · intro habs
      have h1mc : 0 < 1 - c₀ ^ 2 := by nlinarith [abs_lt.mp habs]
      have hpos : 0 < R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 :=
        div_pos (mul_pos hR2_pos h1mc) hden_pos
      linarith
  have hzero : ∀ t : ℝ, loheRHS (loheDriveCurve q₀ D t) (-D) = 0 ↔ |c₀| = 1 := fun t => by
    have hr := haux.2.2.2.2 t
    change ‖loheRHS (loheDriveCurve q₀ D t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2 at hr
    have hden_ne : (loheDenom c₀ R t) ^ 2 ≠ 0 := (sq_pos_of_pos (loheDenom_pos_w21 hc₀_sq R t)).ne'
    have hR2_ne : R ^ 2 ≠ 0 := (sq_pos_of_pos hR).ne'
    constructor
    · intro hz
      rw [hz, norm_zero, zero_pow two_ne_zero] at hr
      have hnum : R ^ 2 * (1 - c₀ ^ 2) = 0 := by
        have := (div_eq_zero_iff.mp hr.symm)
        exact this.resolve_right hden_ne
      have h1mc : 1 - c₀ ^ 2 = 0 := (mul_eq_zero.mp hnum).resolve_left hR2_ne
      have habs_sq : |c₀| ^ 2 = 1 := by rw [sq_abs]; linarith
      nlinarith [abs_nonneg c₀]
    · intro habs
      have hcsq : c₀ ^ 2 = 1 := by rw [← sq_abs, habs]; norm_num
      have hsq0 : ‖loheRHS (loheDriveCurve q₀ D t) (-D)‖ ^ 2 = 0 := by rw [hr, hcsq]; simp
      exact norm_eq_zero.mp (sq_eq_zero_iff.mp hsq0)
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
    hstrict, hzero, htend⟩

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
    SWAP SEPARATION, & ROLE-SELECTIVE SUBJECT EXEMPTION BY DESIGN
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

/-- Candidate score `sem - pauli` subtracting an additive scalar penalty from a semantic score. -/
def anaphoricScore (sem pauli : ℝ) : ℝ :=
  sem - pauli

/-- Uniform additive scalar penalty applying `lam_P` identically across all 3 clause slots. -/
def uniformPauli (lam_P : ℝ) (_p : Fin 3) : ℝ :=
  lam_P

/-- Role-selective additive penalty exempting the committed Subject slot (`p = 0`, penalty `0` by
design) while penalizing repeated Relation (`p = 1`) and Object (`p = 2`) slots by `lam_P`. -/
def roleSelectivePauli (lam_P : ℝ) (p : Fin 3) : ℝ :=
  if p = 0 then 0 else lam_P

/-- Explicit closed-form multi-mention drift horizon `⌊max 0 ((sem_subj - sem_rival) / lam_P)⌋ + 1`
beyond which a uniform per-mention additive penalty `c * lam_P` strictly flips `sem_subj` below
`sem_rival` for any `lam_P > 0` (ZERO existential erasure). -/
noncomputable def pauliDriftHorizon (sem_subj sem_rival lam_P : ℝ) : ℕ :=
  Nat.floor (max 0 ((sem_subj - sem_rival) / lam_P)) + 1

/-- Canonical orthonormal 3-role key family on `ℝ⁴ ≅ ℍ` (`k_0 = e₀ = 1`, `k_1 = e₁ = i`, `k_2 = e₂ = j`). -/
def roleKeys4 : Fin 3 → Fin 4 → ℝ :=
  ![![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, 0]]

/-- Clause-phased readout drive quaternion `vecToQuat ((clauseBind K z_S z_R z_O) *ᵥ K p)` on `ℍ`. -/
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
    -- (c1) Multi-mention uniform additive penalty erosion, exact drift iff, and closed-form drift horizon
    (∀ (sem_subj sem_rival lam_P : ℝ),
      (∀ c : ℕ,
        anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) - anaphoricScore sem_rival 0 =
          (sem_subj - sem_rival) - (c : ℝ) * lam_P ∧
        (anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) < anaphoricScore sem_rival 0 ↔
          sem_subj - sem_rival < (c : ℝ) * lam_P) ∧
        (anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) = anaphoricScore sem_rival 0 ↔
          sem_subj - sem_rival = (c : ℝ) * lam_P)) ∧
      (0 < lam_P →
        (∀ c : ℕ, pauliDriftHorizon sem_subj sem_rival lam_P ≤ c →
          anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) < anaphoricScore sem_rival 0) ∧
        (sem_rival < sem_subj → ∀ c : ℕ, c < pauliDriftHorizon sem_subj sem_rival lam_P →
          anaphoricScore sem_rival 0 ≤
            anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0)))) ∧
    -- (c2) Role-selective subject exemption by design (slot 0 exempt; slots 1,2 penalized across c mentions)
    (∀ (sem_subj sem_rival sem_rep sem_fresh lam_P : ℝ),
      (∀ c : ℕ,
        anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0) -
          anaphoricScore sem_rival 0 = sem_subj - sem_rival ∧
        (sem_rival < sem_subj →
          anaphoricScore sem_rival 0 <
            anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0))) ∧
      (∀ p : Fin 3, p ≠ 0 → ∀ c : ℕ,
        roleSelectivePauli lam_P p = lam_P ∧
        anaphoricScore sem_rep ((c : ℝ) * roleSelectivePauli lam_P p) - anaphoricScore sem_fresh 0 =
          (sem_rep - sem_fresh) - (c : ℝ) * lam_P ∧
        (anaphoricScore sem_rep ((c : ℝ) * roleSelectivePauli lam_P p) < anaphoricScore sem_fresh 0 ↔
          sem_rep - sem_fresh < (c : ℝ) * lam_P))) ∧
    -- (c3) Direct S¹ ⊂ S³ ⊂ ℍ loheRHS + twoOscMotherEnergy coupling of uniform vs. subject-exempt scores
    (∀ (sem_subj sem_rival lam_P : ℝ), sem_rival < sem_subj → 0 < lam_P →
      (∀ c : ℕ, pauliDriftHorizon sem_subj sem_rival lam_P ≤ c →
        let g_u := anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0)
        let g_r := anaphoricScore sem_rival 0
        let q_u := twoOscAmpQuat 1 1 g_u g_r
        (∀ τ : ℝ, ‖q_u τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q_u (loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g_u g_r (q_u t))
          (-(‖loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q_u τ).re ^ 2 < (q_u τ).imI ^ 2) ∧
        Tendsto (fun τ => (q_u τ).imI) atTop (nhds 1)) ∧
      (∀ c : ℕ,
        let g_s := anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0)
        let g_r := anaphoricScore sem_rival 0
        let q_s := twoOscAmpQuat 1 1 g_s g_r
        (∀ τ : ℝ, ‖q_s τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q_s (loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g_s g_r (q_s t))
          (-(‖loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q_s τ).imI ^ 2 < (q_s τ).re ^ 2) ∧
        Tendsto (fun τ => (q_s τ).re) atTop (nhds 1))) ∧
    -- (c4) Concrete 4-distinct-value rational witness:
    -- sem_subj = 4/5, sem_rival = 3/5, sem_rep = 7/10, sem_fresh = 13/20, lam_P = 3/20
    (pauliDriftHorizon (4 / 5) (3 / 5) (3 / 20) = 2 ∧
     anaphoricScore (4 / 5) ((1 : ℕ) * uniformPauli (3 / 20) 0) - anaphoricScore (3 / 5) 0 = 1 / 20 ∧
     anaphoricScore (4 / 5) ((2 : ℕ) * uniformPauli (3 / 20) 0) - anaphoricScore (3 / 5) 0 = -(1 / 10) ∧
     anaphoricScore (4 / 5) ((2 : ℕ) * uniformPauli (3 / 20) 0) < anaphoricScore (3 / 5) 0 ∧
     Tendsto (fun τ => (twoOscAmpQuat 1 1
       (anaphoricScore (4 / 5) ((2 : ℕ) * uniformPauli (3 / 20) 0))
       (anaphoricScore (3 / 5) 0) τ).imI) atTop (nhds 1) ∧
     (∀ c : ℕ,
       anaphoricScore (4 / 5) ((c : ℝ) * roleSelectivePauli (3 / 20) 0) -
         anaphoricScore (3 / 5) 0 = 1 / 5 ∧
       Tendsto (fun τ => (twoOscAmpQuat 1 1
         (anaphoricScore (4 / 5) ((c : ℝ) * roleSelectivePauli (3 / 20) 0))
         (anaphoricScore (3 / 5) 0) τ).re) atTop (nhds 1)) ∧
     anaphoricScore (7 / 10) ((1 : ℕ) * roleSelectivePauli (3 / 20) 1) -
       anaphoricScore (13 / 20) 0 = -(1 / 10) ∧
     anaphoricScore (7 / 10) ((1 : ℕ) * roleSelectivePauli (3 / 20) 2) -
       anaphoricScore (13 / 20) 0 = -(1 / 10)) := by
  have hc1 : ∀ (sem_subj sem_rival lam_P : ℝ),
      (∀ c : ℕ,
        anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) - anaphoricScore sem_rival 0 =
          (sem_subj - sem_rival) - (c : ℝ) * lam_P ∧
        (anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) < anaphoricScore sem_rival 0 ↔
          sem_subj - sem_rival < (c : ℝ) * lam_P) ∧
        (anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) = anaphoricScore sem_rival 0 ↔
          sem_subj - sem_rival = (c : ℝ) * lam_P)) ∧
      (0 < lam_P →
        (∀ c : ℕ, pauliDriftHorizon sem_subj sem_rival lam_P ≤ c →
          anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) < anaphoricScore sem_rival 0) ∧
        (sem_rival < sem_subj → ∀ c : ℕ, c < pauliDriftHorizon sem_subj sem_rival lam_P →
          anaphoricScore sem_rival 0 ≤
            anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0))) := by
    intro sem_subj sem_rival lam_P
    refine ⟨fun c => ?_, fun hlam => ⟨fun c hc => ?_, fun hgt c hc => ?_⟩⟩
    · unfold anaphoricScore uniformPauli
      exact ⟨by ring, by constructor <;> intro h <;> linarith,
        by constructor <;> intro h <;> linarith⟩
    · unfold anaphoricScore uniformPauli
      have hcast : (Nat.floor (max 0 ((sem_subj - sem_rival) / lam_P)) : ℝ) + 1 ≤ (c : ℝ) := by
        exact_mod_cast hc
      have hlt_floor : max 0 ((sem_subj - sem_rival) / lam_P) <
          (Nat.floor (max 0 ((sem_subj - sem_rival) / lam_P)) : ℝ) + 1 :=
        Nat.lt_floor_add_one _
      have hdiv_lt : (sem_subj - sem_rival) / lam_P < (c : ℝ) :=
        lt_of_le_of_lt (le_max_right _ _) (lt_of_lt_of_le hlt_floor hcast)
      have hmul : sem_subj - sem_rival < (c : ℝ) * lam_P := (div_lt_iff₀ hlam).mp hdiv_lt
      linarith
    · unfold anaphoricScore uniformPauli
      have hle_nat : c ≤ Nat.floor (max 0 ((sem_subj - sem_rival) / lam_P)) := by
        unfold pauliDriftHorizon at hc; omega
      have hratio_nn : 0 ≤ (sem_subj - sem_rival) / lam_P := div_nonneg (by linarith) hlam.le
      have hle_real : (c : ℝ) ≤ (sem_subj - sem_rival) / lam_P := by
        calc (c : ℝ) ≤ (Nat.floor (max 0 ((sem_subj - sem_rival) / lam_P)) : ℝ) := by exact_mod_cast hle_nat
          _ ≤ max 0 ((sem_subj - sem_rival) / lam_P) := Nat.floor_le (le_max_left _ _)
          _ = (sem_subj - sem_rival) / lam_P := max_eq_right hratio_nn
      have hmul : (c : ℝ) * lam_P ≤ sem_subj - sem_rival := (le_div_iff₀ hlam).mp hle_real
      linarith
  have hc2 : ∀ (sem_subj sem_rival sem_rep sem_fresh lam_P : ℝ),
      (∀ c : ℕ,
        anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0) -
          anaphoricScore sem_rival 0 = sem_subj - sem_rival ∧
        (sem_rival < sem_subj →
          anaphoricScore sem_rival 0 <
            anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0))) ∧
      (∀ p : Fin 3, p ≠ 0 → ∀ c : ℕ,
        roleSelectivePauli lam_P p = lam_P ∧
        anaphoricScore sem_rep ((c : ℝ) * roleSelectivePauli lam_P p) - anaphoricScore sem_fresh 0 =
          (sem_rep - sem_fresh) - (c : ℝ) * lam_P ∧
        (anaphoricScore sem_rep ((c : ℝ) * roleSelectivePauli lam_P p) < anaphoricScore sem_fresh 0 ↔
          sem_rep - sem_fresh < (c : ℝ) * lam_P)) := by
    intro sem_subj sem_rival sem_rep sem_fresh lam_P
    refine ⟨fun c => ?_, fun p hp c => ?_⟩
    · simp only [anaphoricScore, roleSelectivePauli, ↓reduceIte, mul_zero, sub_zero]
      exact ⟨trivial, fun h => h⟩
    · simp only [anaphoricScore, roleSelectivePauli, hp, ↓reduceIte, sub_zero]
      exact ⟨trivial, by ring, by constructor <;> intro h <;> linarith⟩
  have hc3 : ∀ (sem_subj sem_rival lam_P : ℝ), sem_rival < sem_subj → 0 < lam_P →
      (∀ c : ℕ, pauliDriftHorizon sem_subj sem_rival lam_P ≤ c →
        let g_u := anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0)
        let g_r := anaphoricScore sem_rival 0
        let q_u := twoOscAmpQuat 1 1 g_u g_r
        (∀ τ : ℝ, ‖q_u τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q_u (loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g_u g_r (q_u t))
          (-(‖loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q_u τ).re ^ 2 < (q_u τ).imI ^ 2) ∧
        Tendsto (fun τ => (q_u τ).imI) atTop (nhds 1)) ∧
      (∀ c : ℕ,
        let g_s := anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0)
        let g_r := anaphoricScore sem_rival 0
        let q_s := twoOscAmpQuat 1 1 g_s g_r
        (∀ τ : ℝ, ‖q_s τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q_s (loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g_s g_r (q_s t))
          (-(‖loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q_s τ).imI ^ 2 < (q_s τ).re ^ 2) ∧
        Tendsto (fun τ => (q_s τ).re) atTop (nhds 1)) := by
    intro sem_subj sem_rival lam_P hgt hlam
    refine ⟨fun c hc => ?_, fun c => ?_⟩
    · dsimp only
      set g_u := anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0)
      set g_r := anaphoricScore sem_rival 0
      have hlt : g_u < g_r := (hc1 sem_subj sem_rival lam_P).2 hlam |>.1 c hc
      have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g_u g_r
      have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1) (g1 := g_u) (g2 := g_r) one_pos one_pos
      refine ⟨hcore.2.2.1, hcore.2.2.2.1, hcore.2.2.2.2.1,
        hcore.2.2.2.2.2.2.2.1 hlt.ne, fun τ hτ => ?_, (hlim.2 hlt).2⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).2.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.exp_lt_one_iff.mpr (mul_neg_of_neg_of_pos (sub_neg.mpr hlt) hτ)
    · dsimp only
      set g_s := anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0)
      set g_r := anaphoricScore sem_rival 0
      have hlt : g_r < g_s := ((hc2 sem_subj sem_rival 0 0 lam_P).1 c).2 hgt
      have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g_s g_r
      have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1) (g1 := g_s) (g2 := g_r) one_pos one_pos
      refine ⟨hcore.2.2.1, hcore.2.2.2.1, hcore.2.2.2.2.1,
        hcore.2.2.2.2.2.2.2.1 hlt.ne', fun τ hτ => ?_, (hlim.1 hlt).1⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).1.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.one_lt_exp_iff.mpr (mul_pos (sub_pos.mpr hlt) hτ)
  refine ⟨hc1, hc2, hc3, ?_⟩
  have hhor : pauliDriftHorizon (4 / 5) (3 / 5) (3 / 20) = 2 := by
    unfold pauliDriftHorizon
    have hval : max (0 : ℝ) ((4 / 5 - 3 / 5) / (3 / 20)) = 4 / 3 := by norm_num
    rw [hval]
    have hfl : Nat.floor (4 / 3 : ℝ) = 1 := Nat.floor_eq_iff (by norm_num) |>.mpr (by norm_num)
    rw [hfl]
  have hw3 := hc3 (4 / 5) (3 / 5) (3 / 20) (by norm_num) (by norm_num)
  refine ⟨hhor,
    by norm_num [anaphoricScore, uniformPauli],
    by norm_num [anaphoricScore, uniformPauli],
    by norm_num [anaphoricScore, uniformPauli],
    (hw3.1 2 (by rw [hhor])).2.2.2.2.2,
    fun c => ⟨by simp [anaphoricScore, roleSelectivePauli]; norm_num, (hw3.2 c).2.2.2.2.2⟩,
    by simp [anaphoricScore, roleSelectivePauli]; norm_num,
    by simp [anaphoricScore, roleSelectivePauli]; norm_num⟩

private lemma thm1_partD_lohe_rooting :
    isOrthonormal roleKeys4 ∧
    -- (d0) General nonzero constant-drive D loheDriveCurve ODE, two-way ↔ Lyapunov dissipation, & convergence
    (∀ (q₀ D : ℍ), ‖q₀‖ = 1 → D ≠ 0 →
      let R := ‖D‖
      let u := (1 / R) • D
      let c₀ := inner ℝ q₀ u
      let q := loheDriveCurve q₀ D
      0 < R ∧
      ‖u‖ = 1 ∧
      q 0 = q₀ ∧
      (∀ t : ℝ, ‖q t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
      (∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) ∧
      (∀ t : ℝ, -(‖loheRHS (q t) (-D)‖ ^ 2) < 0 ↔ |c₀| < 1) ∧
      (∀ t : ℝ, loheRHS (q t) (-D) = 0 ↔ |c₀| = 1) ∧
      (-1 < c₀ →
        Tendsto q atTop (nhds u) ∧
        Tendsto (fun t => quatBondEnergy (q t) D) atTop (nhds (-R)))) ∧
    -- (d1) Unit-norm clause-phased D = 4 S³ ⊂ ℍ loheRHS, universal SRO-vs-ORS torque separation, & flatBag contrast
    (∀ (K : Fin 3 → Fin 4 → ℝ) (z_S z_R z_O : Fin 4 → ℝ) (q₀ : ℍ),
      isOrthonormal K → ‖q₀‖ = 1 →
      vecNormSq z_S = 1 → vecNormSq z_O = 1 →
      let D_S := clausePhaseDrive K z_S z_R z_O 0
      let D_O := clausePhaseDrive K z_S z_R z_O 2
      let D_ORS_0 := clausePhaseDrive K z_O z_R z_S 0
      let q_S := loheDriveCurve q₀ D_S
      let q_O := loheDriveCurve q₀ D_O
      D_S = vecToQuat z_S ∧
      D_O = vecToQuat z_O ∧
      D_ORS_0 = vecToQuat z_O ∧
      ‖D_S‖ = 1 ∧ ‖D_O‖ = 1 ∧
      q_S 0 = q₀ ∧ q_O 0 = q₀ ∧
      (∀ t : ℝ, ‖q_S t‖ = 1 ∧ ‖q_O t‖ = 1) ∧
      (∀ t : ℝ, HasDerivAt q_S (loheRHS (q_S t) (-D_S)) t) ∧
      (∀ t : ℝ, HasDerivAt q_O (loheRHS (q_O t) (-D_O)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_S τ) D_S)
        (-(‖loheRHS (q_S t) (-D_S)‖ ^ 2)) t) ∧
      (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_O τ) D_O)
        (-(‖loheRHS (q_O t) (-D_O)‖ ^ 2)) t) ∧
      (∀ t : ℝ, -(‖loheRHS (q_S t) (-D_S)‖ ^ 2) < 0 ↔ |inner ℝ q₀ D_S| < 1) ∧
      (∀ t : ℝ, -(‖loheRHS (q_O t) (-D_O)‖ ^ 2) < 0 ↔ |inner ℝ q₀ D_O| < 1) ∧
      (∀ t : ℝ, loheRHS (q_S t) (-D_S) = 0 ↔ |inner ℝ q₀ D_S| = 1) ∧
      (-1 < inner ℝ q₀ D_S →
        Tendsto q_S atTop (nhds (vecToQuat z_S)) ∧
        Tendsto (fun t => quatBondEnergy (q_S t) D_S) atTop (nhds (-1))) ∧
      (-1 < inner ℝ q₀ D_O →
        Tendsto q_O atTop (nhds (vecToQuat z_O)) ∧
        Tendsto (fun t => quatBondEnergy (q_O t) D_O) atTop (nhds (-1))) ∧
      ‖vecToQuat z_S - vecToQuat z_O‖ ^ 2 = vecNormSq (z_S - z_O) ∧
      -- Universal SRO vs. ORS initial loheRHS torque separation & exact non-collinearity iff
      loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0) =
        (vecToQuat z_S - vecToQuat z_O) - (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) • q₀ ∧
      ‖loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0)‖ ^ 2 =
        vecNormSq (z_S - z_O) - (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) ^ 2 ∧
      (0 < ‖loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0)‖ ^ 2 ↔
        (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) ^ 2 < vecNormSq (z_S - z_O)) ∧
      (∀ (w w_R : ℝ),
        let D_bag_SRO := vecToQuat (flatBag w w_R w z_S z_R z_O)
        let D_bag_ORS := vecToQuat (flatBag w w_R w z_O z_R z_S)
        D_bag_SRO = D_bag_ORS ∧
        (∀ q : ℍ, loheRHS q (-D_bag_SRO) = loheRHS q (-D_bag_ORS) ∧
          quatBondEnergy q D_bag_SRO = quatBondEnergy q D_bag_ORS) ∧
        (∀ t : ℝ, loheDriveCurve q₀ D_bag_SRO t = loheDriveCurve q₀ D_bag_ORS t))) ∧
    -- (d2) Concrete D = 4 witness on roleKeys4 with z_S = e₀, z_R = e₁, z_O = e₂, q₀ = qBasis 3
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
  refine ⟨roleKeys4_isOrthonormal, ?_, ?_, ?_⟩
  · intro q₀ D hq₀ hD
    have hp := loheDriveCurve_props hq₀ hD
    exact ⟨hp.1, hp.2.1, hp.2.2.2.1, hp.2.2.2.2.1, hp.2.2.2.2.2.2.1,
      hp.2.2.2.2.2.2.2.1, hp.2.2.2.2.2.2.2.2.1, hp.2.2.2.2.2.2.2.2.2.1,
      hp.2.2.2.2.2.2.2.2.2.2.1, hp.2.2.2.2.2.2.2.2.2.2.2⟩
  · intro K z_S z_R z_O q₀ hK hq₀ hzS hzO
    dsimp only
    have hB := thm1_partB_orthogonal_role_binding K z_S z_R z_O hK
    have hB_ors := thm1_partB_orthogonal_role_binding K z_O z_R z_S hK
    have hDS : clausePhaseDrive K z_S z_R z_O 0 = vecToQuat z_S := by
      unfold clausePhaseDrive; rw [hB.1]
    have hDO : clausePhaseDrive K z_S z_R z_O 2 = vecToQuat z_O := by
      unfold clausePhaseDrive; rw [hB.2.2.1]
    have hDORS : clausePhaseDrive K z_O z_R z_S 0 = vecToQuat z_O := by
      unfold clausePhaseDrive; rw [hB_ors.1]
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
    have htorque_diff : loheRHS q₀ (-clausePhaseDrive K z_S z_R z_O 0) -
        loheRHS q₀ (-clausePhaseDrive K z_O z_R z_S 0) =
        (vecToQuat z_S - vecToQuat z_O) - (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) • q₀ := by
      rw [loheRHS_neg_drive_w21 hq₀, loheRHS_neg_drive_w21 hq₀, hDS, hDORS, inner_sub_left, sub_smul]
      abel
    have htorque_sq : ‖loheRHS q₀ (-clausePhaseDrive K z_S z_R z_O 0) -
        loheRHS q₀ (-clausePhaseDrive K z_O z_R z_S 0)‖ ^ 2 =
        vecNormSq (z_S - z_O) - (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) ^ 2 := by
      rw [htorque_diff, ← real_inner_self_eq_norm_sq]
      have hqq : inner ℝ q₀ q₀ = 1 := by rw [real_inner_self_eq_norm_sq, hq₀]; norm_num
      have haux : ∀ (x y : ℍ), inner ℝ y y = 1 →
          inner ℝ (x - (inner ℝ x y) • y) (x - (inner ℝ x y) • y) =
            inner ℝ x x - (inner ℝ x y) ^ 2 := fun x y hy => by
        rw [inner_sub_left, inner_sub_right, inner_sub_right,
          real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
          hy, real_inner_comm y x]
        ring
      rw [haux (vecToQuat z_S - vecToQuat z_O) q₀ hqq, real_inner_self_eq_norm_sq,
        ← vecToQuat_sub, norm_sq_vecToQuat]
    refine ⟨hDS, hDO, hDORS, hDS_norm, hDO_norm, hcurveS.2.2.2.1, hcurveO.2.2.2.1,
      fun t => ⟨hcurveS.2.2.2.2.1 t, hcurveO.2.2.2.2.1 t⟩,
      hcurveS.2.2.2.2.2.2.1, hcurveO.2.2.2.2.2.2.1,
      hcurveS.2.2.2.2.2.2.2.1, hcurveO.2.2.2.2.2.2.2.1,
      fun t => by have h := hcurveS.2.2.2.2.2.2.2.2.2.1 t; rwa [huS] at h,
      fun t => by have h := hcurveO.2.2.2.2.2.2.2.2.2.1 t; rwa [huO] at h,
      fun t => by have h := hcurveS.2.2.2.2.2.2.2.2.2.2.1 t; rwa [huS] at h,
      ?_, ?_, ?_, htorque_diff, htorque_sq, ?_, ?_⟩
    · intro hgt
      have ht := hcurveS.2.2.2.2.2.2.2.2.2.2.2 (by rwa [huS])
      exact ⟨by convert ht.1 using 2; rw [huS, hDS], by rw [← hDS_norm]; exact ht.2⟩
    · intro hgt
      have ht := hcurveO.2.2.2.2.2.2.2.2.2.2.2 (by rwa [huO])
      exact ⟨by convert ht.1 using 2; rw [huO, hDO], by rw [← hDO_norm]; exact ht.2⟩
    · rw [← vecToQuat_sub, norm_sq_vecToQuat]
    · rw [htorque_sq]; exact sub_pos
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
      have ht := (hp.2.2.2.2.2.2.2.2.2.2.2 (by rw [hu, hin]; norm_num)).1
      rwa [hu] at ht
    have hlim2 : Tendsto (loheDriveCurve (qBasis 3) (clausePhaseDrive roleKeys4 z_S z_R z_O 2))
        atTop (nhds (qBasis 2)) := by
      rw [hD_SRO_2]
      have hne : qBasis 2 ≠ 0 := by intro h; rw [h, norm_zero] at hq2_norm; norm_num at hq2_norm
      have hp := loheDriveCurve_props hq3_norm hne
      have hu : (1 / ‖qBasis 2‖) • qBasis 2 = qBasis 2 := by rw [hq2_norm, div_one, one_smul]
      have hin : inner ℝ (qBasis 3) (qBasis 2) = 0 := by
        rw [Quaternion.inner_def]; simp [qBasis]
      have ht := (hp.2.2.2.2.2.2.2.2.2.2.2 (by rw [hu, hin]; norm_num)).1
      rwa [hu] at ht
    have hlim_ors : Tendsto (loheDriveCurve (qBasis 3) (clausePhaseDrive roleKeys4 z_O z_R z_S 0))
        atTop (nhds (qBasis 2)) := by
      have heq : clausePhaseDrive roleKeys4 z_O z_R z_S 0 = clausePhaseDrive roleKeys4 z_S z_R z_O 2 := by
        rw [hD_ORS_0, hD_SRO_2]
      rw [heq]
      exact hlim2
    exact ⟨hD_SRO_0, hD_ORS_0, hD_SRO_2, hrhs0, hrhs2, hdiff_sq, hfrob4, hlim0, hlim2, hlim_ors⟩

/-- **THEOREM 1 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `quatBondEnergy` & `twoOscMotherEnergy`):**
Clause-Phased Orthogonal Role-Binding, Subject↔Object Swap Separation, & Role-Selective Subject
Exemption vs. Uniform Multi-Mention Additive Penalty on `S³ ⊂ ℍ`. -/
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
    -- (c) Multi-mention uniform additive penalty drift horizon vs. role-selective subject exemption + loheRHS coupling
    ((∀ (sem_subj sem_rival lam_P : ℝ),
        (∀ c : ℕ,
          anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) - anaphoricScore sem_rival 0 =
            (sem_subj - sem_rival) - (c : ℝ) * lam_P ∧
          (anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) < anaphoricScore sem_rival 0 ↔
            sem_subj - sem_rival < (c : ℝ) * lam_P) ∧
          (anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) = anaphoricScore sem_rival 0 ↔
            sem_subj - sem_rival = (c : ℝ) * lam_P)) ∧
        (0 < lam_P →
          (∀ c : ℕ, pauliDriftHorizon sem_subj sem_rival lam_P ≤ c →
            anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0) < anaphoricScore sem_rival 0) ∧
          (sem_rival < sem_subj → ∀ c : ℕ, c < pauliDriftHorizon sem_subj sem_rival lam_P →
            anaphoricScore sem_rival 0 ≤
              anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0)))) ∧
     (∀ (sem_subj sem_rival sem_rep sem_fresh lam_P : ℝ),
        (∀ c : ℕ,
          anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0) -
            anaphoricScore sem_rival 0 = sem_subj - sem_rival ∧
          (sem_rival < sem_subj →
            anaphoricScore sem_rival 0 <
              anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0))) ∧
        (∀ p : Fin 3, p ≠ 0 → ∀ c : ℕ,
          roleSelectivePauli lam_P p = lam_P ∧
          anaphoricScore sem_rep ((c : ℝ) * roleSelectivePauli lam_P p) - anaphoricScore sem_fresh 0 =
            (sem_rep - sem_fresh) - (c : ℝ) * lam_P ∧
          (anaphoricScore sem_rep ((c : ℝ) * roleSelectivePauli lam_P p) < anaphoricScore sem_fresh 0 ↔
            sem_rep - sem_fresh < (c : ℝ) * lam_P))) ∧
     (∀ (sem_subj sem_rival lam_P : ℝ), sem_rival < sem_subj → 0 < lam_P →
        (∀ c : ℕ, pauliDriftHorizon sem_subj sem_rival lam_P ≤ c →
          let g_u := anaphoricScore sem_subj ((c : ℝ) * uniformPauli lam_P 0)
          let g_r := anaphoricScore sem_rival 0
          let q_u := twoOscAmpQuat 1 1 g_u g_r
          (∀ τ : ℝ, ‖q_u τ‖ = 1) ∧
          (∀ τ : ℝ, HasDerivAt q_u (loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))) τ) ∧
          (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g_u g_r (q_u t))
            (-(‖loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))‖ ^ 2)) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q_u τ) (-diagDriveQuat ![g_u, g_r, 0, 0] (q_u τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q_u τ).re ^ 2 < (q_u τ).imI ^ 2) ∧
          Tendsto (fun τ => (q_u τ).imI) atTop (nhds 1)) ∧
        (∀ c : ℕ,
          let g_s := anaphoricScore sem_subj ((c : ℝ) * roleSelectivePauli lam_P 0)
          let g_r := anaphoricScore sem_rival 0
          let q_s := twoOscAmpQuat 1 1 g_s g_r
          (∀ τ : ℝ, ‖q_s τ‖ = 1) ∧
          (∀ τ : ℝ, HasDerivAt q_s (loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))) τ) ∧
          (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g_s g_r (q_s t))
            (-(‖loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))‖ ^ 2)) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q_s τ) (-diagDriveQuat ![g_s, g_r, 0, 0] (q_s τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q_s τ).imI ^ 2 < (q_s τ).re ^ 2) ∧
          Tendsto (fun τ => (q_s τ).re) atTop (nhds 1))) ∧
     (pauliDriftHorizon (4 / 5) (3 / 5) (3 / 20) = 2 ∧
      anaphoricScore (4 / 5) ((1 : ℕ) * uniformPauli (3 / 20) 0) - anaphoricScore (3 / 5) 0 = 1 / 20 ∧
      anaphoricScore (4 / 5) ((2 : ℕ) * uniformPauli (3 / 20) 0) - anaphoricScore (3 / 5) 0 = -(1 / 10) ∧
      anaphoricScore (4 / 5) ((2 : ℕ) * uniformPauli (3 / 20) 0) < anaphoricScore (3 / 5) 0 ∧
      Tendsto (fun τ => (twoOscAmpQuat 1 1
        (anaphoricScore (4 / 5) ((2 : ℕ) * uniformPauli (3 / 20) 0))
        (anaphoricScore (3 / 5) 0) τ).imI) atTop (nhds 1) ∧
      (∀ c : ℕ,
        anaphoricScore (4 / 5) ((c : ℝ) * roleSelectivePauli (3 / 20) 0) -
          anaphoricScore (3 / 5) 0 = 1 / 5 ∧
        Tendsto (fun τ => (twoOscAmpQuat 1 1
          (anaphoricScore (4 / 5) ((c : ℝ) * roleSelectivePauli (3 / 20) 0))
          (anaphoricScore (3 / 5) 0) τ).re) atTop (nhds 1)) ∧
      anaphoricScore (7 / 10) ((1 : ℕ) * roleSelectivePauli (3 / 20) 1) -
        anaphoricScore (13 / 20) 0 = -(1 / 10) ∧
      anaphoricScore (7 / 10) ((1 : ℕ) * roleSelectivePauli (3 / 20) 2) -
        anaphoricScore (13 / 20) 0 = -(1 / 10))) ∧
    -- (d) Genuine D = 4 S³ ⊂ ℍ loheRHS & quatBondEnergy rooting (general nonzero D + clause-phased SRO/ORS)
    (isOrthonormal roleKeys4 ∧
     (∀ (q₀ D : ℍ), ‖q₀‖ = 1 → D ≠ 0 →
        let R := ‖D‖
        let u := (1 / R) • D
        let c₀ := inner ℝ q₀ u
        let q := loheDriveCurve q₀ D
        0 < R ∧
        ‖u‖ = 1 ∧
        q 0 = q₀ ∧
        (∀ t : ℝ, ‖q t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q (loheRHS (q t) (-D)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q τ) D) (-(‖loheRHS (q t) (-D)‖ ^ 2)) t) ∧
        (∀ t : ℝ, ‖loheRHS (q t) (-D)‖ ^ 2 = R ^ 2 * (1 - c₀ ^ 2) / (loheDenom c₀ R t) ^ 2) ∧
        (∀ t : ℝ, -(‖loheRHS (q t) (-D)‖ ^ 2) < 0 ↔ |c₀| < 1) ∧
        (∀ t : ℝ, loheRHS (q t) (-D) = 0 ↔ |c₀| = 1) ∧
        (-1 < c₀ →
          Tendsto q atTop (nhds u) ∧
          Tendsto (fun t => quatBondEnergy (q t) D) atTop (nhds (-R)))) ∧
     (∀ (K : Fin 3 → Fin 4 → ℝ) (z_S z_R z_O : Fin 4 → ℝ) (q₀ : ℍ),
        isOrthonormal K → ‖q₀‖ = 1 →
        vecNormSq z_S = 1 → vecNormSq z_O = 1 →
        let D_S := clausePhaseDrive K z_S z_R z_O 0
        let D_O := clausePhaseDrive K z_S z_R z_O 2
        let D_ORS_0 := clausePhaseDrive K z_O z_R z_S 0
        let q_S := loheDriveCurve q₀ D_S
        let q_O := loheDriveCurve q₀ D_O
        D_S = vecToQuat z_S ∧
        D_O = vecToQuat z_O ∧
        D_ORS_0 = vecToQuat z_O ∧
        ‖D_S‖ = 1 ∧ ‖D_O‖ = 1 ∧
        q_S 0 = q₀ ∧ q_O 0 = q₀ ∧
        (∀ t : ℝ, ‖q_S t‖ = 1 ∧ ‖q_O t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q_S (loheRHS (q_S t) (-D_S)) t) ∧
        (∀ t : ℝ, HasDerivAt q_O (loheRHS (q_O t) (-D_O)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_S τ) D_S)
          (-(‖loheRHS (q_S t) (-D_S)‖ ^ 2)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_O τ) D_O)
          (-(‖loheRHS (q_O t) (-D_O)‖ ^ 2)) t) ∧
        (∀ t : ℝ, -(‖loheRHS (q_S t) (-D_S)‖ ^ 2) < 0 ↔ |inner ℝ q₀ D_S| < 1) ∧
        (∀ t : ℝ, -(‖loheRHS (q_O t) (-D_O)‖ ^ 2) < 0 ↔ |inner ℝ q₀ D_O| < 1) ∧
        (∀ t : ℝ, loheRHS (q_S t) (-D_S) = 0 ↔ |inner ℝ q₀ D_S| = 1) ∧
        (-1 < inner ℝ q₀ D_S →
          Tendsto q_S atTop (nhds (vecToQuat z_S)) ∧
          Tendsto (fun t => quatBondEnergy (q_S t) D_S) atTop (nhds (-1))) ∧
        (-1 < inner ℝ q₀ D_O →
          Tendsto q_O atTop (nhds (vecToQuat z_O)) ∧
          Tendsto (fun t => quatBondEnergy (q_O t) D_O) atTop (nhds (-1))) ∧
        ‖vecToQuat z_S - vecToQuat z_O‖ ^ 2 = vecNormSq (z_S - z_O) ∧
        loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0) =
          (vecToQuat z_S - vecToQuat z_O) - (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) • q₀ ∧
        ‖loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0)‖ ^ 2 =
          vecNormSq (z_S - z_O) - (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) ^ 2 ∧
        (0 < ‖loheRHS q₀ (-D_S) - loheRHS q₀ (-D_ORS_0)‖ ^ 2 ↔
          (inner ℝ (vecToQuat z_S - vecToQuat z_O) q₀) ^ 2 < vecNormSq (z_S - z_O)) ∧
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
    IMPOSSIBILITY & CONFIDENCE-GATED MIXING, & CLASS SUPPORT-INTERSECTION ESCAPE
    ============================================================================ -/

section ConfidenceGatedPoEAndClassSupportEscape

/-- Dual-regime syntax-confidence gate assigning conservative Mind weight `α_closed` on
confident closed grammatical slots (`δ_thresh ≤ δ`) and expressive Mind weight `α_open` on
open content slots (`δ < δ_thresh`). -/
noncomputable def syntaxConfGate (δ_thresh α_closed α_open δ : ℝ) : ℝ :=
  if δ_thresh ≤ δ then α_closed else α_open

private lemma erase_univ_nonempty_syntax {V : ℕ} (w_top : Fin (V + 2)) :
    (Finset.univ.erase w_top).Nonempty := by
  have hcard : 1 ≤ (Finset.univ.erase w_top).card := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ w_top), Finset.card_fin]
    omega
  exact Finset.card_pos.mp hcard

/-- Top-1 probability margin `p(w_top) - max_{w ≠ w_top} p(w)` computed directly from a discrete
distribution `p : Fin (V + 2) → ℝ` at candidate `w_top`. -/
noncomputable def syntaxMargin {V : ℕ} (p : Fin (V + 2) → ℝ) (w_top : Fin (V + 2)) : ℝ :=
  p w_top - (Finset.univ.erase w_top).sup' (erase_univ_nonempty_syntax w_top) p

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

/-- Concrete 3-token open-slot Mind distribution `![1/4, 1/2, 1/4]` (`Δ_mind = 1/4`,
requiring `α > 1/2` on the open slot while closed-slot safety requires `α < 5/13 < 1/2`). -/
noncomputable def openSlotMind3 : Fin 3 → ℝ :=
  ![1 / 4, 1 / 2, 1 / 4]

/-- Concrete 3-token closed-slot high-alignment vectors (`u 0 = ![0], u 1 = ![10], u 2 = ![0]`,
giving 10× alignment ratio relative to `openSlotAlign3`). -/
noncomputable def closedSlotAlign3 : Fin 3 → Fin 1 → ℝ :=
  ![![0], ![10], ![0]]

/-- Concrete 3-token unit-alignment vectors (`u 0 = ![0], u 1 = ![1], u 2 = ![0]`). -/
noncomputable def openSlotAlign3 : Fin 3 → Fin 1 → ℝ :=
  ![![0], ![1], ![0]]

private lemma syntaxMargin_le_sub {V : ℕ} (p : Fin (V + 2) → ℝ) (w_top : Fin (V + 2)) :
    ∀ w : Fin (V + 2), w ≠ w_top → syntaxMargin p w_top ≤ p w_top - p w := by
  intro w hw
  unfold syntaxMargin
  have hle : p w ≤ (Finset.univ.erase w_top).sup' (erase_univ_nonempty_syntax w_top) p :=
    Finset.le_sup' p (Finset.mem_erase.mpr ⟨hw, Finset.mem_univ w⟩)
  linarith

private lemma poeNorm_isProbDist_w21 {V M : ℕ} (α : Fin M → ℝ) (P : Fin M → Fin V → ℝ)
    (hP : ∀ j : Fin M, IsProbDist (P j)) (hZ : 0 < poeZ α P) :
    IsProbDist (poeNorm α P) := by
  refine ⟨fun w => div_nonneg (Finset.prod_nonneg fun j _ =>
      Real.rpow_nonneg ((hP j).1 w) (α j)) hZ.le, ?_⟩
  unfold poeNorm
  rw [← Finset.sum_div]
  exact div_self hZ.ne'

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

private lemma thm2_partA_fixed_alpha_necessity {V_c V_o : ℕ}
    (p_c : Fin V_c → ℝ) (w_syn w_bad : Fin V_c)
    (p_o p_mind_o : Fin V_o → ℝ) (w_oth w_mind : Fin V_o)
    (δ_c δ_o Δ_mind : ℝ)
    (hbad_ne : w_bad ≠ w_syn)
    (hδc_pos : 0 < δ_c) (hδo_nn : 0 ≤ δ_o) (hΔm : 0 < Δ_mind)
    (hgap_c_eq : p_c w_syn - p_c w_bad = δ_c)
    (hgap_o_eq : p_o w_oth - p_o w_mind = δ_o)
    (hmind_o_eq : p_mind_o w_mind - p_mind_o w_oth = Δ_mind) :
    let p_adv : Fin V_c → ℝ := fun w => if w = w_bad then 1 else 0
    IsProbDist p_adv ∧
    (δ_c / (δ_c + 1) ≤ δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind ≤ δ_o) ∧
    (δ_c / (δ_c + 1) < δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind < δ_o) ∧
    ((∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        linearMix p_c p_adv α w_syn ≤ linearMix p_c p_adv α w_bad ∨
        linearMix p_o p_mind_o α w_mind ≤ linearMix p_o p_mind_o α w_oth) ↔
      δ_c * Δ_mind ≤ δ_o) ∧
    (δ_c * Δ_mind < δ_o →
      ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        linearMix p_o p_mind_o α w_oth < linearMix p_o p_mind_o α w_mind →
        linearMix p_c p_adv α w_syn < linearMix p_c p_adv α w_bad) := by
  dsimp only
  set p_adv : Fin V_c → ℝ := fun w => if w = w_bad then 1 else 0
  have hp_adv : IsProbDist p_adv := by
    refine ⟨fun w => by dsimp only [p_adv]; split_ifs <;> norm_num, ?_⟩
    dsimp only [p_adv]
    rw [Finset.sum_eq_single w_bad]
    · simp
    · intro b _ hb; simp [hb]
    · intro h; exact absurd (Finset.mem_univ w_bad) h
  have hd_c : 0 < δ_c + 1 := by linarith
  have hd_o : 0 < δ_o + Δ_mind := by linarith
  have hle_iff : δ_c / (δ_c + 1) ≤ δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind ≤ δ_o := by
    rw [div_le_div_iff₀ hd_c hd_o]
    constructor <;> intro h <;> nlinarith
  have hlt_iff : δ_c / (δ_c + 1) < δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind < δ_o := by
    rw [div_lt_div_iff₀ hd_c hd_o]
    constructor <;> intro h <;> nlinarith
  have hclosed_iff : ∀ α : ℝ,
      linearMix p_c p_adv α w_bad < linearMix p_c p_adv α w_syn ↔ α < δ_c / (δ_c + 1) := fun α => by
    unfold linearMix
    have ha_syn : p_adv w_syn = 0 := if_neg hbad_ne.symm
    have ha_bad : p_adv w_bad = 1 := if_pos rfl
    rw [ha_syn, ha_bad]
    have hdiff : ((1 - α) * p_c w_syn + α * 0) - ((1 - α) * p_c w_bad + α * 1) =
        δ_c - α * (δ_c + 1) := by linear_combination (1 - α) * hgap_c_eq
    rw [← sub_pos, hdiff, sub_pos, lt_div_iff₀ hd_c]
  have hopen_iff : ∀ α : ℝ,
      linearMix p_o p_mind_o α w_oth < linearMix p_o p_mind_o α w_mind ↔
        δ_o / (δ_o + Δ_mind) < α := fun α => by
    unfold linearMix
    have hdiff : ((1 - α) * p_o w_mind + α * p_mind_o w_mind) -
        ((1 - α) * p_o w_oth + α * p_mind_o w_oth) = α * (δ_o + Δ_mind) - δ_o := by
      linear_combination (α - 1) * hgap_o_eq + α * hmind_o_eq
    rw [← sub_pos, hdiff, sub_pos, div_lt_iff₀ hd_o]
  have hnec_iff : (∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        linearMix p_c p_adv α w_syn ≤ linearMix p_c p_adv α w_bad ∨
        linearMix p_o p_mind_o α w_mind ≤ linearMix p_o p_mind_o α w_oth) ↔
      δ_c * Δ_mind ≤ δ_o := by
    constructor
    · intro hall
      by_contra hnot
      push Not at hnot
      have hth_lt : δ_o / (δ_o + Δ_mind) < δ_c / (δ_c + 1) := by
        rw [div_lt_div_iff₀ hd_o hd_c]; nlinarith
      let α_mid := (δ_o / (δ_o + Δ_mind) + δ_c / (δ_c + 1)) / 2
      have h0 : 0 ≤ α_mid := by
        dsimp only [α_mid]
        have h1 : 0 ≤ δ_o / (δ_o + Δ_mind) := div_nonneg hδo_nn hd_o.le
        linarith
      have h1 : α_mid ≤ 1 := by
        dsimp only [α_mid]
        have hc1 : δ_c / (δ_c + 1) < 1 := (div_lt_one hd_c).mpr (by linarith)
        linarith
      have hc_win : linearMix p_c p_adv α_mid w_bad < linearMix p_c p_adv α_mid w_syn :=
        (hclosed_iff α_mid).mpr (by dsimp only [α_mid]; linarith)
      have ho_win : linearMix p_o p_mind_o α_mid w_oth < linearMix p_o p_mind_o α_mid w_mind :=
        (hopen_iff α_mid).mpr (by dsimp only [α_mid]; linarith)
      rcases hall α_mid h0 h1 with hbad | hbad
      · linarith
      · linarith
    · intro hprod α _ _
      have hth_le : δ_c / (δ_c + 1) ≤ δ_o / (δ_o + Δ_mind) := hle_iff.mpr hprod
      rcases le_or_gt (δ_c / (δ_c + 1)) α with hge | hlt
      · left
        by_contra hgt
        push Not at hgt
        linarith [(hclosed_iff α).mp hgt]
      · right
        by_contra hgt
        push Not at hgt
        linarith [(hopen_iff α).mp hgt]
  have hstrict_flip : δ_c * Δ_mind < δ_o →
      ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        linearMix p_o p_mind_o α w_oth < linearMix p_o p_mind_o α w_mind →
        linearMix p_c p_adv α w_syn < linearMix p_c p_adv α w_bad := by
    intro hlt α _ _ hopen
    have hα_gt : δ_o / (δ_o + Δ_mind) < α := (hopen_iff α).mp hopen
    have hth_lt : δ_c / (δ_c + 1) < δ_o / (δ_o + Δ_mind) := hlt_iff.mpr hlt
    have hα_big : δ_c / (δ_c + 1) < α := lt_trans hth_lt hα_gt
    unfold linearMix
    have ha_syn : p_adv w_syn = 0 := if_neg hbad_ne.symm
    have ha_bad : p_adv w_bad = 1 := if_pos rfl
    rw [ha_syn, ha_bad]
    have hdiff : ((1 - α) * p_c w_bad + α * 1) - ((1 - α) * p_c w_syn + α * 0) =
        α * (δ_c + 1) - δ_c := by linear_combination (α - 1) * hgap_c_eq
    have hmul : δ_c < α * (δ_c + 1) := (div_lt_iff₀ hd_c).mp hα_big
    linarith
  exact ⟨hp_adv, hle_iff, hlt_iff, hnec_iff, hstrict_flip⟩

private lemma thm2_partA_computed_margin_routing {V_c V_o : ℕ}
    (p_c : Fin (V_c + 2) → ℝ) (w_syn : Fin (V_c + 2))
    (p_o p_mind_o : Fin (V_o + 2) → ℝ) (w_oth w_mind : Fin (V_o + 2))
    (δ_thresh δ_o Δ_mind α_c α_o : ℝ)
    (hpc : IsProbDist p_c) (hpo : IsProbDist p_o) (hpmo : IsProbDist p_mind_o)
    (hδt : 0 < δ_thresh) (hcm : δ_thresh ≤ syntaxMargin p_c w_syn)
    (hom : syntaxMargin p_o w_oth < δ_thresh)
    (hδo_nn : 0 ≤ δ_o) (hΔm : 0 < Δ_mind)
    (hgap_o : ∀ w : Fin (V_o + 2), w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o)
    (hmind_o : ∀ w : Fin (V_o + 2), w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w)
    (hαc0 : 0 ≤ α_c) (hαc_lt : α_c < δ_thresh / (δ_thresh + 1))
    (hαo_gt : δ_o / (δ_o + Δ_mind) < α_o) (hαo_le : α_o ≤ 1) :
    let α_gc := syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_c w_syn)
    let α_go := syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_o w_oth)
    α_gc = α_c ∧ α_go = α_o ∧
    (∀ (p_mind_c : Fin (V_c + 2) → ℝ), IsProbDist p_mind_c →
      IsProbDist (linearMix p_c p_mind_c α_gc) ∧
      ∀ w : Fin (V_c + 2), w ≠ w_syn →
        linearMix p_c p_mind_c α_gc w < linearMix p_c p_mind_c α_gc w_syn) ∧
    (IsProbDist (linearMix p_o p_mind_o α_go) ∧
     ∀ w : Fin (V_o + 2), w ≠ w_mind →
       linearMix p_o p_mind_o α_go w < linearMix p_o p_mind_o α_go w_mind) := by
  dsimp only
  have hgc : syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_c w_syn) = α_c := by
    unfold syntaxConfGate; exact if_pos hcm
  have hgo : syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_o w_oth) = α_o := by
    unfold syntaxConfGate; exact if_neg (not_le.mpr hom)
  have hδc_pos : 0 < syntaxMargin p_c w_syn := lt_of_lt_of_le hδt hcm
  have hαc_lt_c : α_c < syntaxMargin p_c w_syn / (syntaxMargin p_c w_syn + 1) :=
    lt_of_lt_of_le hαc_lt (closed_threshold_mono hδt hcm)
  have hαc_le1 : α_c ≤ 1 := by
    have h1 : syntaxMargin p_c w_syn / (syntaxMargin p_c w_syn + 1) < 1 :=
      (div_lt_one (by linarith)).mpr (by linarith)
    linarith
  have hαo_nn : 0 ≤ α_o := le_trans (div_nonneg hδo_nn (by linarith)) hαo_gt.le
  refine ⟨hgc, hgo, ?_, ?_⟩
  · intro p_mind_c hpmc
    rw [hgc]
    have hdist := (mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.1
      p_c p_mind_c α_c).2.1 hpc hpmc hαc0 hαc_le1
    have hpres := ((mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.1
      p_c w_syn hpc).2 (syntaxMargin p_c w_syn) hδc_pos
      (syntaxMargin_le_sub p_c w_syn)).2.1 p_mind_c α_c hpmc hαc0 hαc_lt_c
    exact ⟨hdist, hpres⟩
  · rw [hgo]
    refine ⟨(mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.1
        p_o p_mind_o α_o).2.1 hpo hpmo hαo_nn hαo_le, fun w hw => ?_⟩
    unfold linearMix
    have h1 : p_o w - p_o w_mind ≤ δ_o := hgap_o w hw
    have h2 : Δ_mind ≤ p_mind_o w_mind - p_mind_o w := hmind_o w hw
    have h3 : δ_o < α_o * (δ_o + Δ_mind) := (div_lt_iff₀ (by linarith)).mp hαo_gt
    nlinarith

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
    -- (a3) Exact universal fixed-α impossibility & necessity iff (δ_c * Δ_mind ≤ δ_o) + computed syntaxMargin routing
    ((∀ {V_c V_o : ℕ} (p_c : Fin V_c → ℝ) (w_syn w_bad : Fin V_c)
          (p_o p_mind_o : Fin V_o → ℝ) (w_oth w_mind : Fin V_o) (δ_c δ_o Δ_mind : ℝ),
        w_bad ≠ w_syn → 0 < δ_c → 0 ≤ δ_o → 0 < Δ_mind →
        p_c w_syn - p_c w_bad = δ_c →
        p_o w_oth - p_o w_mind = δ_o →
        p_mind_o w_mind - p_mind_o w_oth = Δ_mind →
        let p_adv : Fin V_c → ℝ := fun w => if w = w_bad then 1 else 0
        IsProbDist p_adv ∧
        (δ_c / (δ_c + 1) ≤ δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind ≤ δ_o) ∧
        (δ_c / (δ_c + 1) < δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind < δ_o) ∧
        ((∀ α : ℝ, 0 ≤ α → α ≤ 1 →
            linearMix p_c p_adv α w_syn ≤ linearMix p_c p_adv α w_bad ∨
            linearMix p_o p_mind_o α w_mind ≤ linearMix p_o p_mind_o α w_oth) ↔
          δ_c * Δ_mind ≤ δ_o) ∧
        (δ_c * Δ_mind < δ_o →
          ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
            linearMix p_o p_mind_o α w_oth < linearMix p_o p_mind_o α w_mind →
            linearMix p_c p_adv α w_syn < linearMix p_c p_adv α w_bad)) ∧
     (∀ {V_c V_o : ℕ} (p_c : Fin (V_c + 2) → ℝ) (w_syn : Fin (V_c + 2))
          (p_o p_mind_o : Fin (V_o + 2) → ℝ) (w_oth w_mind : Fin (V_o + 2))
          (δ_thresh δ_o Δ_mind α_c α_o : ℝ),
        IsProbDist p_c → IsProbDist p_o → IsProbDist p_mind_o →
        0 < δ_thresh → δ_thresh ≤ syntaxMargin p_c w_syn → syntaxMargin p_o w_oth < δ_thresh →
        0 ≤ δ_o → 0 < Δ_mind →
        (∀ w : Fin (V_o + 2), w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o) →
        (∀ w : Fin (V_o + 2), w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w) →
        0 ≤ α_c → α_c < δ_thresh / (δ_thresh + 1) →
        δ_o / (δ_o + Δ_mind) < α_o → α_o ≤ 1 →
        let α_gc := syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_c w_syn)
        let α_go := syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_o w_oth)
        α_gc = α_c ∧ α_go = α_o ∧
        (∀ (p_mind_c : Fin (V_c + 2) → ℝ), IsProbDist p_mind_c →
          IsProbDist (linearMix p_c p_mind_c α_gc) ∧
          ∀ w : Fin (V_c + 2), w ≠ w_syn →
            linearMix p_c p_mind_c α_gc w < linearMix p_c p_mind_c α_gc w_syn) ∧
        (IsProbDist (linearMix p_o p_mind_o α_go) ∧
         ∀ w : Fin (V_o + 2), w ≠ w_mind →
           linearMix p_o p_mind_o α_go w < linearMix p_o p_mind_o α_go w_mind))) ∧
    -- (a4) Concrete 3-token witness: 10× Gibbs flip + equal-alignment β = 1 converse + fixed-α impossibility + computed syntaxMargin gate success
    (IsPosProbDist closedSlotSyn3 ∧
     IsPosProbDist openSlotSyn3 ∧
     IsProbDist openSlotMind3 ∧
     syntaxMargin closedSlotSyn3 0 = 5 / 8 ∧
     syntaxMargin openSlotSyn3 0 = 1 / 4 ∧
     gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 = Real.log 6 / 10 ∧
     gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 2 ∧
     gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 <
       gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 ∧
     (∀ β : ℝ,
       geomContextProb openSlotSyn3 β ![1] openSlotAlign3 0 <
         geomContextProb openSlotSyn3 β ![1] openSlotAlign3 1 →
       geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 0 <
         geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 1) ∧
     -- Equal-alignment converse (Δu_c = Δu_o = 1): β = 1 cleanly separates both slots
     gibbsFlipBeta closedSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 6 ∧
     geomContextProb closedSlotSyn3 1 ![1] openSlotAlign3 1 <
       geomContextProb closedSlotSyn3 1 ![1] openSlotAlign3 0 ∧
     geomContextProb openSlotSyn3 1 ![1] openSlotAlign3 0 <
       geomContextProb openSlotSyn3 1 ![1] openSlotAlign3 1 ∧
     -- Fixed-α impossibility witness (5/13 < 1/2): no single α ∈ [0, 1] succeeds on both slots
     (∀ α : ℝ, 0 ≤ α → α ≤ 1 →
       linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 ≤
         linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1 ∨
       linearMix openSlotSyn3 openSlotMind3 α 1 ≤
         linearMix openSlotSyn3 openSlotMind3 α 0) ∧
     (∀ α : ℝ, 0 ≤ α → α ≤ 1 →
       linearMix openSlotSyn3 openSlotMind3 α 0 < linearMix openSlotSyn3 openSlotMind3 α 1 →
       linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 <
         linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1) ∧
     -- Computed syntaxMargin gate succeeds on both slots simultaneously
     (∀ (p_mind_c : Fin 3 → ℝ), IsProbDist p_mind_c →
       ∀ w : Fin 3, w ≠ 0 →
         linearMix closedSlotSyn3 p_mind_c
           (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin closedSlotSyn3 0)) w <
           linearMix closedSlotSyn3 p_mind_c
             (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin closedSlotSyn3 0)) 0) ∧
     linearMix openSlotSyn3 openSlotMind3
       (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 1 = 7 / 16 ∧
     linearMix openSlotSyn3 openSlotMind3
       (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 0 = 5 / 16 ∧
     linearMix openSlotSyn3 openSlotMind3
       (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 2 = 4 / 16 ∧
     (∀ w : Fin 3, w ≠ 1 →
       linearMix openSlotSyn3 openSlotMind3
         (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) w <
         linearMix openSlotSyn3 openSlotMind3
           (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 1)) := by
  refine ⟨fun p_c b_c u_c w_syn w_bad p_o b_o u_o w_oth w_mind hpc hpo huc huo hle β hopen =>
      thm2_partA_a1 p_c b_c u_c w_syn w_bad p_o b_o u_o w_oth w_mind hpc hpo huc huo hle β hopen,
    fun p_c w_syn p_o p_mind_o w_mind δ_thresh δ_c δ_o Δ_mind α_c α_o
        hpc hpo hpmo hδt hδc_ge hgap_c hδo_nn hδo_lt hΔm hgap_o hmind_o hαc0 hαc_lt hαo_gt hαo_le =>
      thm2_partA_a2 p_c w_syn p_o p_mind_o w_mind δ_thresh δ_c δ_o Δ_mind α_c α_o
        hpc hpo hpmo hδt hδc_ge hgap_c hδo_nn hδo_lt hΔm hgap_o hmind_o hαc0 hαc_lt hαo_gt hαo_le,
    ⟨fun p_c w_syn w_bad p_o p_mind_o w_oth w_mind δ_c δ_o Δ_mind
        hbad hδc hδo hΔm hgc hgo hmo =>
      thm2_partA_fixed_alpha_necessity p_c w_syn w_bad p_o p_mind_o w_oth w_mind δ_c δ_o Δ_mind
        hbad hδc hδo hΔm hgc hgo hmo,
     fun p_c w_syn p_o p_mind_o w_oth w_mind δ_thresh δ_o Δ_mind α_c α_o
        hpc hpo hpmo hδt hcm hom hδo hΔm hgo hmo hαc0 hαc_lt hαo_gt hαo_le =>
      thm2_partA_computed_margin_routing p_c w_syn p_o p_mind_o w_oth w_mind
        δ_thresh δ_o Δ_mind α_c α_o hpc hpo hpmo hδt hcm hom hδo hΔm hgo hmo hαc0 hαc_lt hαo_gt hαo_le⟩,
    ?_⟩
  have hpc : IsPosProbDist closedSlotSyn3 := by
    refine ⟨fun w => by fin_cases w <;> norm_num [closedSlotSyn3], ?_⟩
    simp [closedSlotSyn3, Fin.sum_univ_three]; norm_num
  have hpo : IsPosProbDist openSlotSyn3 := by
    refine ⟨fun w => by fin_cases w <;> norm_num [openSlotSyn3], ?_⟩
    simp [openSlotSyn3, Fin.sum_univ_three]; norm_num
  have hpmo : IsProbDist openSlotMind3 := by
    refine ⟨fun w => by fin_cases w <;> norm_num [openSlotMind3], ?_⟩
    simp [openSlotMind3, Fin.sum_univ_three]; norm_num
  have hm_c : syntaxMargin closedSlotSyn3 0 = 5 / 8 := by
    unfold syntaxMargin
    have hsup : (Finset.univ.erase (0 : Fin 3)).sup' (erase_univ_nonempty_syntax 0) closedSlotSyn3 = 1 / 8 := by
      apply le_antisymm
      · rw [Finset.sup'_le_iff]
        intro w hw
        have hne : w ≠ 0 := (Finset.mem_erase.mp hw).1
        fin_cases w
        · exact absurd rfl hne
        · norm_num [closedSlotSyn3]
        · norm_num [closedSlotSyn3]
      · have h1 := Finset.le_sup' closedSlotSyn3
            (Finset.mem_erase.mpr ⟨(by decide : (1 : Fin 3) ≠ 0), Finset.mem_univ (1 : Fin 3)⟩)
        have hv : closedSlotSyn3 1 = 1 / 8 := by norm_num [closedSlotSyn3]
        rwa [hv] at h1
    rw [hsup]; norm_num [closedSlotSyn3]
  have hm_o : syntaxMargin openSlotSyn3 0 = 1 / 4 := by
    unfold syntaxMargin
    have hsup : (Finset.univ.erase (0 : Fin 3)).sup' (erase_univ_nonempty_syntax 0) openSlotSyn3 = 1 / 4 := by
      apply le_antisymm
      · rw [Finset.sup'_le_iff]
        intro w hw
        have hne : w ≠ 0 := (Finset.mem_erase.mp hw).1
        fin_cases w
        · exact absurd rfl hne
        · norm_num [openSlotSyn3]
        · norm_num [openSlotSyn3]
      · have h1 := Finset.le_sup' openSlotSyn3
            (Finset.mem_erase.mpr ⟨(by decide : (1 : Fin 3) ≠ 0), Finset.mem_univ (1 : Fin 3)⟩)
        have hv : openSlotSyn3 1 = 1 / 4 := by norm_num [openSlotSyn3]
        rwa [hv] at h1
    rw [hsup]; norm_num [openSlotSyn3]
  have hβc : gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 = Real.log 6 / 10 := by
    unfold gibbsFlipBeta
    simp [closedSlotSyn3, closedSlotAlign3, dotProduct]
    norm_num
  have hβo : gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 2 := by
    unfold gibbsFlipBeta
    simp [openSlotSyn3, openSlotAlign3, dotProduct]
    norm_num
  have hβc_eq : gibbsFlipBeta closedSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 6 := by
    unfold gibbsFlipBeta
    simp [closedSlotSyn3, openSlotAlign3, dotProduct]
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
  have hlog2_lt1 : Real.log 2 < 1 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]
    linarith [Real.exp_one_gt_d9]
  have h1_lt_log6 : 1 < Real.log 6 := by
    rw [Real.lt_log_iff_exp_lt (by norm_num)]
    linarith [Real.exp_one_lt_d9]
  have hconv_c : geomContextProb closedSlotSyn3 1 ![1] openSlotAlign3 1 <
      geomContextProb closedSlotSyn3 1 ![1] openSlotAlign3 0 := by
    have hf := (mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.2.2.1
      closedSlotSyn3 ![1] openSlotAlign3 0 1 hpc huo).2.2.2.1 1
    exact hf.2.2.mpr (by rw [hβc_eq]; exact h1_lt_log6)
  have hconv_o : geomContextProb openSlotSyn3 1 ![1] openSlotAlign3 0 <
      geomContextProb openSlotSyn3 1 ![1] openSlotAlign3 1 := by
    have hf := (mahalanobis_goldilocks_kappa_and_mixture_top1_preservation.2.2.2.2.1
      openSlotSyn3 ![1] openSlotAlign3 0 1 hpo huo).2.2.2.1 1
    exact hf.1.mpr (by rw [hβo]; exact hlog2_lt1)
  have hpadv_eq : (fun w : Fin 3 => if w = (1 : Fin 3) then (1 : ℝ) else 0) = ![0, 1, 0] := by
    funext w; fin_cases w <;> simp
  have hfixed := thm2_partA_fixed_alpha_necessity closedSlotSyn3 0 1 openSlotSyn3 openSlotMind3 0 1
    (5 / 8) (1 / 4) (1 / 4) (by decide) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [closedSlotSyn3]) (by norm_num [openSlotSyn3]) (by norm_num [openSlotMind3])
  have hfixed_or : ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
      linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 ≤
        linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1 ∨
      linearMix openSlotSyn3 openSlotMind3 α 1 ≤
        linearMix openSlotSyn3 openSlotMind3 α 0 := by
    simpa [hpadv_eq] using hfixed.2.2.2.1.mpr (by norm_num)
  have hfixed_strict : ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
      linearMix openSlotSyn3 openSlotMind3 α 0 < linearMix openSlotSyn3 openSlotMind3 α 1 →
      linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 <
        linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1 := by
    simpa [hpadv_eq] using hfixed.2.2.2.2 (by norm_num)
  have hroute := thm2_partA_computed_margin_routing closedSlotSyn3 0 openSlotSyn3 openSlotMind3 0 1
    (1 / 2) (1 / 4) (1 / 4) (1 / 4) (3 / 4)
    ⟨fun w => (hpc.1 w).le, hpc.2⟩ ⟨fun w => (hpo.1 w).le, hpo.2⟩ hpmo
    (by norm_num) (by rw [hm_c]; norm_num) (by rw [hm_o]; norm_num)
    (by norm_num) (by norm_num)
    (fun w hw => by fin_cases w; norm_num [openSlotSyn3]; exact absurd rfl hw; norm_num [openSlotSyn3])
    (fun w hw => by fin_cases w; norm_num [openSlotMind3]; exact absurd rfl hw; norm_num [openSlotMind3])
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hval1 : linearMix openSlotSyn3 openSlotMind3
      (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 1 = 7 / 16 := by
    rw [hroute.2.1]; norm_num [linearMix, openSlotSyn3, openSlotMind3]
  have hval0 : linearMix openSlotSyn3 openSlotMind3
      (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 0 = 5 / 16 := by
    rw [hroute.2.1]; norm_num [linearMix, openSlotSyn3, openSlotMind3]
  have hval2 : linearMix openSlotSyn3 openSlotMind3
      (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 2 = 4 / 16 := by
    rw [hroute.2.1]; simp [linearMix, openSlotSyn3, openSlotMind3]; norm_num
  refine ⟨hpc, hpo, hpmo, hm_c, hm_o, hβc, hβo, hβlt,
    fun β hopen => thm2_partA_a1 closedSlotSyn3 ![1] closedSlotAlign3 0 1 openSlotSyn3 ![1] openSlotAlign3 0 1
      hpc hpo huc huo hβlt.le β hopen,
    hβc_eq, hconv_c, hconv_o, hfixed_or, hfixed_strict,
    fun p_mind_c hpmc => (hroute.2.2.1 p_mind_c hpmc).2, hval1, hval0, hval2, hroute.2.2.2.2⟩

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
        (0 < poeZ α_exp ![p_ngram, p_mind] →
          IsProbDist (poeNorm α_exp ![p_ngram, p_mind]) ∧
          poeNorm α_exp ![p_ngram, p_mind] w_novel = 0)) ∧
      -- (b2) Exact distributional class support characterization
      (0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) ∧
      (p_ngram w_novel = 0 →
        (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel)) ∧
      -- (b3) Support-intersection escape + finite cross-entropy bound (requiring 0 < p_mind w_novel)
      (∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
        0 < p_smooth w_novel ∧
        0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
        0 < poeZ α_exp ![p_smooth, p_mind] ∧
        IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
        0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
        -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel)) ∧
      -- (b4) Converse: genuinely ungrammatical tokens remain strictly vetoed by PoE
      (p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
        p_smooth w_novel = 0 ∧
        poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
        (0 < poeZ α_exp ![p_smooth, p_mind] →
          IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
          poeNorm α_exp ![p_smooth, p_mind] w_novel = 0))) ∧
    -- Concrete 3-token, 2-class rational witness: seen noun 0, novel valid noun 1, ungrammatical verb 2
    (let p_ng : Fin 3 → ℝ := ![1, 0, 0]
     let P_c : Fin 2 → ℝ := ![1, 0]
     let P_e : Fin 2 → Fin 3 → ℝ := ![ ![1 / 2, 1 / 2, 0], ![0, 0, 1] ]
     let p_m : Fin 3 → ℝ := ![1 / 5, 3 / 5, 1 / 5]
     let α_e : Fin 2 → ℝ := ![1 / 2, 1 / 2]
     let p_sm := classLiftedSyntax p_ng P_c P_e (1 / 5)
     poeUnnorm α_e ![p_ng, p_m] 1 = 0 ∧
     0 < poeZ α_e ![p_ng, p_m] ∧
     IsProbDist (poeNorm α_e ![p_ng, p_m]) ∧
     poeNorm α_e ![p_ng, p_m] 1 = 0 ∧
     p_sm 1 = 1 / 10 ∧
     0 < poeUnnorm α_e ![p_sm, p_m] 1 ∧
     IsProbDist (poeNorm α_e ![p_sm, p_m]) ∧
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
        (0 < poeZ α_exp ![p_ngram, p_mind] →
          IsProbDist (poeNorm α_exp ![p_ngram, p_mind]) ∧
          poeNorm α_exp ![p_ngram, p_mind] w_novel = 0)) ∧
      (0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) ∧
      (p_ngram w_novel = 0 →
        (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel)) ∧
      (∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
        0 < p_smooth w_novel ∧
        0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
        0 < poeZ α_exp ![p_smooth, p_mind] ∧
        IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
        0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
        -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel)) ∧
      (p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
        p_smooth w_novel = 0 ∧
        poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
        (0 < poeZ α_exp ![p_smooth, p_mind] →
          IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
          poeNorm α_exp ![p_smooth, p_mind] w_novel = 0)) := by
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
        (0 < poeZ α_exp ![p_ngram, p_mind] →
          IsProbDist (poeNorm α_exp ![p_ngram, p_mind]) ∧
          poeNorm α_exp ![p_ngram, p_mind] w_novel = 0) := by
      intro h0
      have hP : ∀ j : Fin 2, IsProbDist ((![p_ngram, p_mind] : Fin 2 → Fin V → ℝ) j) := fun j => by
        fin_cases j; exact hng; exact hmd
      have hnn : ∀ j : Fin 2, 0 ≤ (![p_ngram, p_mind] : Fin 2 → Fin V → ℝ) j w_novel := fun j =>
        (hP j).1 w_novel
      have hu : poeUnnorm α_exp ![p_ngram, p_mind] w_novel = 0 :=
        hm31_poe.2.2.1 α_exp ![p_ngram, p_mind] w_novel hα_pos hnn ⟨0, h0⟩
      exact ⟨hu, fun hZ => ⟨poeNorm_isProbDist_w21 α_exp ![p_ngram, p_mind] hP hZ,
        by unfold poeNorm; rw [hu, zero_div]⟩⟩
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
    have hP_sm : ∀ j : Fin 2, IsProbDist ((![p_smooth, p_mind] : Fin 2 → Fin V → ℝ) j) := fun j => by
      fin_cases j; exact hp_smooth; exact hmd
    have hescape : ∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
        0 < p_smooth w_novel ∧
        0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
        0 < poeZ α_exp ![p_smooth, p_mind] ∧
        IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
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
      have hnn_sm : ∀ j : Fin 2, 0 ≤ (![p_smooth, p_mind] : Fin 2 → Fin V → ℝ) j w_novel := fun j =>
        (hP_sm j).1 w_novel
      have hpoe_pos : 0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel :=
        (hm31_poe.2.1 α_exp ![p_smooth, p_mind] w_novel hα_pos hnn_sm).mpr fun j => by
          fin_cases j; exact hsm_pos; exact hmd_pos
      have hZ_ge : poeUnnorm α_exp ![p_smooth, p_mind] w_novel ≤ poeZ α_exp ![p_smooth, p_mind] := by
        refine Finset.single_le_sum (fun x _ => ?_) (Finset.mem_univ w_novel)
        unfold poeUnnorm
        exact Finset.prod_nonneg fun j _ => Real.rpow_nonneg ((hP_sm j).1 x) _
      have hZ_pos : 0 < poeZ α_exp ![p_smooth, p_mind] := lt_of_lt_of_le hpoe_pos hZ_ge
      have hnorm_dist : IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) :=
        poeNorm_isProbDist_w21 α_exp ![p_smooth, p_mind] hP_sm hZ_pos
      have hnorm_pos : 0 < poeNorm α_exp ![p_smooth, p_mind] w_novel := div_pos hpoe_pos hZ_pos
      have hce : -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel) := by
        have hlog := Real.log_le_log hterm_pos hsmooth_ge
        linarith
      exact ⟨hsm_pos, hpoe_pos, hZ_pos, hnorm_dist, hnorm_pos, hce⟩
    have hconv : p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
        p_smooth w_novel = 0 ∧
        poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
        (0 < poeZ α_exp ![p_smooth, p_mind] →
          IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
          poeNorm α_exp ![p_smooth, p_mind] w_novel = 0) := by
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
      have hnn_sm : ∀ j : Fin 2, 0 ≤ (![p_smooth, p_mind] : Fin 2 → Fin V → ℝ) j w_novel := fun j =>
        (hP_sm j).1 w_novel
      have hu0 : poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 :=
        hm31_poe.2.2.1 α_exp ![p_smooth, p_mind] w_novel hα_pos hnn_sm ⟨0, hsm0⟩
      exact ⟨hsm0, hu0, fun hZ => ⟨poeNorm_isProbDist_w21 α_exp ![p_smooth, p_mind] hP_sm hZ,
        by unfold poeNorm; rw [hu0, zero_div]⟩⟩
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
  have hZng_pos : 0 < poeZ α_e ![p_ng, p_m] := by
    have h0 : 0 < poeUnnorm α_e ![p_ng, p_m] 0 := by
      unfold poeUnnorm
      rw [Fin.prod_univ_two]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, p_ng, p_m, α_e]
      exact mul_pos (Real.rpow_pos_of_pos (by norm_num) _) (Real.rpow_pos_of_pos (by norm_num) _)
    have hle : poeUnnorm α_e ![p_ng, p_m] 0 ≤ poeZ α_e ![p_ng, p_m] := by
      unfold poeZ
      refine Finset.single_le_sum (fun x _ => ?_) (Finset.mem_univ (0 : Fin 3))
      unfold poeUnnorm
      exact Finset.prod_nonneg fun j _ =>
        Real.rpow_nonneg (by fin_cases j; exact hng_d.1 x; exact hpm_d.1 x) _
    exact lt_of_lt_of_le h0 hle
  have hveto1_norm := hveto1.2 hZng_pos
  have hesc1 := hg1.2.2.2.2.2.1 0 (by norm_num [P_c]) (by norm_num [P_e]) (by norm_num [p_m])
  have hconv2 := hg2.2.2.2.2.2.2 (by simp [p_ng]) (fun k => by fin_cases k <;> simp [P_c, P_e])
  have hconv2_norm := hconv2.2.2 hesc1.2.2.1
  have hsm1 : classLiftedSyntax p_ng P_c P_e (1 / 5) 1 = 1 / 10 := by
    simp [classLiftedSyntax, linearMix, classSyntaxDist, p_ng, P_c, P_e, Fin.sum_univ_two]
    norm_num
  have hce1 : -Real.log (classLiftedSyntax p_ng P_c P_e (1 / 5) 1) = Real.log 10 := by
    rw [hsm1, one_div, Real.log_inv, neg_neg]
  refine ⟨hveto1.1, hZng_pos, hveto1_norm.1, hveto1_norm.2, hsm1, hesc1.2.1, hesc1.2.2.2.1,
    hesc1.2.2.2.2.1, hce1, hconv2.1, hconv2.2.1, hconv2_norm.2⟩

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
       Tendsto (fun τ => (q_open τ).imI) atTop (nhds 1))) ∧
    -- (c3) Concrete 3-token loheRHS instantiation of (c2) via computed syntaxMargin
    ((∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        (twoOscAmpQuat 1 1 (linearMix openSlotSyn3 openSlotMind3 α 0)
            (linearMix openSlotSyn3 openSlotMind3 α 1) 1).re ^ 2 <
          (twoOscAmpQuat 1 1 (linearMix openSlotSyn3 openSlotMind3 α 0)
            (linearMix openSlotSyn3 openSlotMind3 α 1) 1).imI ^ 2 →
        let q_bad := twoOscAmpQuat 1 1
          (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0)
          (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1)
        (∀ τ : ℝ, 0 < τ → (q_bad τ).re ^ 2 < (q_bad τ).imI ^ 2) ∧
        Tendsto (fun τ => (q_bad τ).imI) atTop (nhds 1)) ∧
     (let q_ungated := twoOscAmpQuat 1 1
        (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) (3 / 4) 0)
        (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) (3 / 4) 1)
      (∀ τ : ℝ, 0 < τ → (q_ungated τ).re ^ 2 < (q_ungated τ).imI ^ 2) ∧
      Tendsto (fun τ => (q_ungated τ).imI) atTop (nhds 1)) ∧
     (∀ p_mind_c : Fin 3 → ℝ, IsProbDist p_mind_c →
       let α_gc := syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin closedSlotSyn3 0)
       let q_closed := twoOscAmpQuat 1 1
         (linearMix closedSlotSyn3 p_mind_c α_gc 0) (linearMix closedSlotSyn3 p_mind_c α_gc 1)
       (∀ τ : ℝ, 0 < τ → (q_closed τ).imI ^ 2 < (q_closed τ).re ^ 2) ∧
       Tendsto (fun τ => (q_closed τ).re) atTop (nhds 1)) ∧
     (let α_go := syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)
      let q_open := twoOscAmpQuat 1 1
        (linearMix openSlotSyn3 openSlotMind3 α_go 0) (linearMix openSlotSyn3 openSlotMind3 α_go 1)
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
  have hc2 : ∀ {V : ℕ} (p_c p_o p_mind_o : Fin V → ℝ) (w_syn w_bad w_oth w_mind : Fin V)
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
       Tendsto (fun τ => (q_open τ).imI) atTop (nhds 1)) := by
    intro V p_c p_o p_mind_o w_syn w_bad w_oth w_mind δ_thresh δ_c δ_o Δ_mind α_c α_o
      hpc hpo hpmo hbad_ne hoth_ne hδt hδc_ge hgap_c hgap_eq hδo_nn hδo_lt hΔm hgap_o hmind_o
      hαc0 hαc_lt hαo_gt hαo_le
    have hdual := thm2_partA_a2 p_c w_syn p_o p_mind_o w_mind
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
  refine ⟨hc1, hc2, ?_⟩
  have hwA := thm2_partA_dual_regime_gate.2.2.2
  have hpc_d : IsProbDist closedSlotSyn3 := ⟨fun w => (hwA.1.1 w).le, hwA.1.2⟩
  have hpo_d : IsProbDist openSlotSyn3 := ⟨fun w => (hwA.2.1.1 w).le, hwA.2.1.2⟩
  have hpmo_d : IsProbDist openSlotMind3 := hwA.2.2.1
  have hm_c : syntaxMargin closedSlotSyn3 0 = 5 / 8 := hwA.2.2.2.1
  have hm_o : syntaxMargin openSlotSyn3 0 = 1 / 4 := hwA.2.2.2.2.1
  have hinst := hc2 closedSlotSyn3 openSlotSyn3 openSlotMind3 0 1 0 1
    (1 / 2) (5 / 8) (1 / 4) (1 / 4) (1 / 4) (3 / 4)
    hpc_d hpo_d hpmo_d (by decide) (by decide) (by norm_num) (by norm_num)
    (fun w hw => by fin_cases w; exact absurd rfl hw; norm_num [closedSlotSyn3]; norm_num [closedSlotSyn3])
    (by norm_num [closedSlotSyn3]) (by norm_num) (by norm_num) (by norm_num)
    (fun w hw => by fin_cases w; norm_num [openSlotSyn3]; exact absurd rfl hw; norm_num [openSlotSyn3])
    (fun w hw => by fin_cases w; norm_num [openSlotMind3]; exact absurd rfl hw; norm_num [openSlotMind3])
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hpadv_eq : (fun w : Fin 3 => if w = (1 : Fin 3) then (1 : ℝ) else 0) = ![0, 1, 0] := by
    funext w; fin_cases w <;> simp
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro α hα0 hα1 hopen_osc
    dsimp only
    have hcore_o := twoOscAmpQuat_core_w21 one_pos one_pos
      (linearMix openSlotSyn3 openSlotMind3 α 0) (linearMix openSlotSyn3 openSlotMind3 α 1)
    have hexp_lt : Real.exp ((linearMix openSlotSyn3 openSlotMind3 α 0 -
        linearMix openSlotSyn3 openSlotMind3 α 1) * 1) < 1 / 1 :=
      (hcore_o.2.2.2.2.2.2.2.2.1 1 one_pos).2.mp hopen_osc
    rw [div_self one_ne_zero, mul_one, Real.exp_lt_one_iff, sub_lt_zero] at hexp_lt
    have hflip_c : linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 <
        linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1 :=
      hwA.2.2.2.2.2.2.2.2.2.2.2.2.2.1 α hα0 hα1 hexp_lt
    have h := (hc1 closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 1).2.2.2.2.2.2 hflip_c
    exact ⟨h.2.1, h.2.2⟩
  · simpa [hpadv_eq] using hinst.1 (by norm_num)
  · intro p_mind_c hpmc
    simpa [hm_c] using hinst.2.1 p_mind_c hpmc
  · simpa [hm_o] using hinst.2.2

/-- **THEOREM 2 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `twoOscMotherEnergy` & `geomContextEnergy` via `geomContextProb`):**
Syntax-Confidence-Gated Mind Mixture, Fixed-`α` Necessity, Additive Gibbs Tilt Analysis, &
Distributional Class Support-Intersection Escape on `S¹ ⊂ S³ ⊂ ℍ`. -/
theorem confidence_gated_poe_fluency_and_class_support_escape :
    -- (a) Dual-regime syntax-confidence gate vs. global additive Gibbs tilt & fixed-α impossibility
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
     ((∀ {V_c V_o : ℕ} (p_c : Fin V_c → ℝ) (w_syn w_bad : Fin V_c)
           (p_o p_mind_o : Fin V_o → ℝ) (w_oth w_mind : Fin V_o) (δ_c δ_o Δ_mind : ℝ),
         w_bad ≠ w_syn → 0 < δ_c → 0 ≤ δ_o → 0 < Δ_mind →
         p_c w_syn - p_c w_bad = δ_c →
         p_o w_oth - p_o w_mind = δ_o →
         p_mind_o w_mind - p_mind_o w_oth = Δ_mind →
         let p_adv : Fin V_c → ℝ := fun w => if w = w_bad then 1 else 0
         IsProbDist p_adv ∧
         (δ_c / (δ_c + 1) ≤ δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind ≤ δ_o) ∧
         (δ_c / (δ_c + 1) < δ_o / (δ_o + Δ_mind) ↔ δ_c * Δ_mind < δ_o) ∧
         ((∀ α : ℝ, 0 ≤ α → α ≤ 1 →
             linearMix p_c p_adv α w_syn ≤ linearMix p_c p_adv α w_bad ∨
             linearMix p_o p_mind_o α w_mind ≤ linearMix p_o p_mind_o α w_oth) ↔
           δ_c * Δ_mind ≤ δ_o) ∧
         (δ_c * Δ_mind < δ_o →
           ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
             linearMix p_o p_mind_o α w_oth < linearMix p_o p_mind_o α w_mind →
             linearMix p_c p_adv α w_syn < linearMix p_c p_adv α w_bad)) ∧
      (∀ {V_c V_o : ℕ} (p_c : Fin (V_c + 2) → ℝ) (w_syn : Fin (V_c + 2))
           (p_o p_mind_o : Fin (V_o + 2) → ℝ) (w_oth w_mind : Fin (V_o + 2))
           (δ_thresh δ_o Δ_mind α_c α_o : ℝ),
         IsProbDist p_c → IsProbDist p_o → IsProbDist p_mind_o →
         0 < δ_thresh → δ_thresh ≤ syntaxMargin p_c w_syn → syntaxMargin p_o w_oth < δ_thresh →
         0 ≤ δ_o → 0 < Δ_mind →
         (∀ w : Fin (V_o + 2), w ≠ w_mind → p_o w - p_o w_mind ≤ δ_o) →
         (∀ w : Fin (V_o + 2), w ≠ w_mind → Δ_mind ≤ p_mind_o w_mind - p_mind_o w) →
         0 ≤ α_c → α_c < δ_thresh / (δ_thresh + 1) →
         δ_o / (δ_o + Δ_mind) < α_o → α_o ≤ 1 →
         let α_gc := syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_c w_syn)
         let α_go := syntaxConfGate δ_thresh α_c α_o (syntaxMargin p_o w_oth)
         α_gc = α_c ∧ α_go = α_o ∧
         (∀ (p_mind_c : Fin (V_c + 2) → ℝ), IsProbDist p_mind_c →
           IsProbDist (linearMix p_c p_mind_c α_gc) ∧
           ∀ w : Fin (V_c + 2), w ≠ w_syn →
             linearMix p_c p_mind_c α_gc w < linearMix p_c p_mind_c α_gc w_syn) ∧
         (IsProbDist (linearMix p_o p_mind_o α_go) ∧
          ∀ w : Fin (V_o + 2), w ≠ w_mind →
            linearMix p_o p_mind_o α_go w < linearMix p_o p_mind_o α_go w_mind))) ∧
     (IsPosProbDist closedSlotSyn3 ∧
      IsPosProbDist openSlotSyn3 ∧
      IsProbDist openSlotMind3 ∧
      syntaxMargin closedSlotSyn3 0 = 5 / 8 ∧
      syntaxMargin openSlotSyn3 0 = 1 / 4 ∧
      gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 = Real.log 6 / 10 ∧
      gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 2 ∧
      gibbsFlipBeta closedSlotSyn3 ![1] closedSlotAlign3 0 1 <
        gibbsFlipBeta openSlotSyn3 ![1] openSlotAlign3 0 1 ∧
      (∀ β : ℝ,
        geomContextProb openSlotSyn3 β ![1] openSlotAlign3 0 <
          geomContextProb openSlotSyn3 β ![1] openSlotAlign3 1 →
        geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 0 <
          geomContextProb closedSlotSyn3 β ![1] closedSlotAlign3 1) ∧
      gibbsFlipBeta closedSlotSyn3 ![1] openSlotAlign3 0 1 = Real.log 6 ∧
      geomContextProb closedSlotSyn3 1 ![1] openSlotAlign3 1 <
        geomContextProb closedSlotSyn3 1 ![1] openSlotAlign3 0 ∧
      geomContextProb openSlotSyn3 1 ![1] openSlotAlign3 0 <
        geomContextProb openSlotSyn3 1 ![1] openSlotAlign3 1 ∧
      (∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 ≤
          linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1 ∨
        linearMix openSlotSyn3 openSlotMind3 α 1 ≤
          linearMix openSlotSyn3 openSlotMind3 α 0) ∧
      (∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        linearMix openSlotSyn3 openSlotMind3 α 0 < linearMix openSlotSyn3 openSlotMind3 α 1 →
        linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0 <
          linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1) ∧
      (∀ (p_mind_c : Fin 3 → ℝ), IsProbDist p_mind_c →
        ∀ w : Fin 3, w ≠ 0 →
          linearMix closedSlotSyn3 p_mind_c
            (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin closedSlotSyn3 0)) w <
            linearMix closedSlotSyn3 p_mind_c
              (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin closedSlotSyn3 0)) 0) ∧
      linearMix openSlotSyn3 openSlotMind3
        (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 1 = 7 / 16 ∧
      linearMix openSlotSyn3 openSlotMind3
        (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 0 = 5 / 16 ∧
      linearMix openSlotSyn3 openSlotMind3
        (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 2 = 4 / 16 ∧
      (∀ w : Fin 3, w ≠ 1 →
        linearMix openSlotSyn3 openSlotMind3
          (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) w <
          linearMix openSlotSyn3 openSlotMind3
            (syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)) 1))) ∧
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
          (0 < poeZ α_exp ![p_ngram, p_mind] →
            IsProbDist (poeNorm α_exp ![p_ngram, p_mind]) ∧
            poeNorm α_exp ![p_ngram, p_mind] w_novel = 0)) ∧
        (0 < p_class w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel) ∧
        (p_ngram w_novel = 0 →
          (0 < p_smooth w_novel ↔ ∃ k : Fin K, 0 < P_ctx k ∧ 0 < P_emit k w_novel)) ∧
        (∀ k_star : Fin K, 0 < P_ctx k_star → 0 < P_emit k_star w_novel → 0 < p_mind w_novel →
          0 < p_smooth w_novel ∧
          0 < poeUnnorm α_exp ![p_smooth, p_mind] w_novel ∧
          0 < poeZ α_exp ![p_smooth, p_mind] ∧
          IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
          0 < poeNorm α_exp ![p_smooth, p_mind] w_novel ∧
          -Real.log (p_smooth w_novel) ≤ -Real.log (η * P_ctx k_star * P_emit k_star w_novel)) ∧
        (p_ngram w_novel = 0 → (∀ k : Fin K, P_ctx k = 0 ∨ P_emit k w_novel = 0) →
          p_smooth w_novel = 0 ∧
          poeUnnorm α_exp ![p_smooth, p_mind] w_novel = 0 ∧
          (0 < poeZ α_exp ![p_smooth, p_mind] →
            IsProbDist (poeNorm α_exp ![p_smooth, p_mind]) ∧
            poeNorm α_exp ![p_smooth, p_mind] w_novel = 0))) ∧
     (let p_ng : Fin 3 → ℝ := ![1, 0, 0]
      let P_c : Fin 2 → ℝ := ![1, 0]
      let P_e : Fin 2 → Fin 3 → ℝ := ![ ![1 / 2, 1 / 2, 0], ![0, 0, 1] ]
      let p_m : Fin 3 → ℝ := ![1 / 5, 3 / 5, 1 / 5]
      let α_e : Fin 2 → ℝ := ![1 / 2, 1 / 2]
      let p_sm := classLiftedSyntax p_ng P_c P_e (1 / 5)
      poeUnnorm α_e ![p_ng, p_m] 1 = 0 ∧
      0 < poeZ α_e ![p_ng, p_m] ∧
      IsProbDist (poeNorm α_e ![p_ng, p_m]) ∧
      poeNorm α_e ![p_ng, p_m] 1 = 0 ∧
      p_sm 1 = 1 / 10 ∧
      0 < poeUnnorm α_e ![p_sm, p_m] 1 ∧
      IsProbDist (poeNorm α_e ![p_sm, p_m]) ∧
      0 < poeNorm α_e ![p_sm, p_m] 1 ∧
      -Real.log (p_sm 1) = Real.log 10 ∧
      p_sm 2 = 0 ∧
      poeUnnorm α_e ![p_sm, p_m] 2 = 0 ∧
      poeNorm α_e ![p_sm, p_m] 2 = 0)) ∧
    -- (c) Genuine S¹ ⊂ S³ ⊂ ℍ loheRHS & MotherPrimitive twoOscMotherEnergy rooting + concrete witness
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
         Tendsto (fun τ => (q_open τ).imI) atTop (nhds 1))) ∧
     ((∀ α : ℝ, 0 ≤ α → α ≤ 1 →
         (twoOscAmpQuat 1 1 (linearMix openSlotSyn3 openSlotMind3 α 0)
             (linearMix openSlotSyn3 openSlotMind3 α 1) 1).re ^ 2 <
           (twoOscAmpQuat 1 1 (linearMix openSlotSyn3 openSlotMind3 α 0)
             (linearMix openSlotSyn3 openSlotMind3 α 1) 1).imI ^ 2 →
         let q_bad := twoOscAmpQuat 1 1
           (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 0)
           (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) α 1)
         (∀ τ : ℝ, 0 < τ → (q_bad τ).re ^ 2 < (q_bad τ).imI ^ 2) ∧
         Tendsto (fun τ => (q_bad τ).imI) atTop (nhds 1)) ∧
      (let q_ungated := twoOscAmpQuat 1 1
         (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) (3 / 4) 0)
         (linearMix closedSlotSyn3 (![0, 1, 0] : Fin 3 → ℝ) (3 / 4) 1)
       (∀ τ : ℝ, 0 < τ → (q_ungated τ).re ^ 2 < (q_ungated τ).imI ^ 2) ∧
       Tendsto (fun τ => (q_ungated τ).imI) atTop (nhds 1)) ∧
      (∀ p_mind_c : Fin 3 → ℝ, IsProbDist p_mind_c →
        let α_gc := syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin closedSlotSyn3 0)
        let q_closed := twoOscAmpQuat 1 1
          (linearMix closedSlotSyn3 p_mind_c α_gc 0) (linearMix closedSlotSyn3 p_mind_c α_gc 1)
        (∀ τ : ℝ, 0 < τ → (q_closed τ).imI ^ 2 < (q_closed τ).re ^ 2) ∧
        Tendsto (fun τ => (q_closed τ).re) atTop (nhds 1)) ∧
      (let α_go := syntaxConfGate (1 / 2) (1 / 4) (3 / 4) (syntaxMargin openSlotSyn3 0)
       let q_open := twoOscAmpQuat 1 1
         (linearMix openSlotSyn3 openSlotMind3 α_go 0) (linearMix openSlotSyn3 openSlotMind3 α_go 1)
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

/-- Orthogonal-complement projection `x - ⟨x, u_A⟩ • u_A` onto `u_A^⊥` (for unit `u_A`). -/
def orthoProjCompl {D : ℕ} (u_A x : Fin D → ℝ) : Fin D → ℝ :=
  x - (dotProduct x u_A) • u_A

/-- Distractor-writing orthogonal-subspace episodic store: starts at `u_A` and genuinely writes every
distractor `d t` into the orthogonal complement `u_A^⊥` via `orthoProjCompl u_A (d t)` while holding
the committed `u_A` slot invariant. -/
def episodicOrthoStore {D : ℕ} (γ : ℝ) (u_A : Fin D → ℝ) (d : ℕ → Fin D → ℝ) : ℕ → Fin D → ℝ
  | 0 => u_A
  | t + 1 =>
    u_A + γ • orthoProjCompl u_A (episodicOrthoStore γ u_A d t) +
      (1 - γ) • orthoProjCompl u_A (d t)

/-- Committed topic recall `⟨s, u_A⟩ • u_A` extracted from episodic store state `s`. -/
def epiRecall {D : ℕ} (u_A s : Fin D → ℝ) : Fin D → ℝ :=
  (dotProduct s u_A) • u_A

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

private lemma dotProduct_orthoProjCompl {D : ℕ} {u_A : Fin D → ℝ} (hu : dotProduct u_A u_A = 1)
    (x : Fin D → ℝ) :
    dotProduct (orthoProjCompl u_A x) u_A = 0 := by
  unfold orthoProjCompl
  rw [sub_dotProduct, smul_dotProduct, smul_eq_mul, hu]
  ring

private lemma episodicOrthoStore_dot_uA {D : ℕ} {u_A : Fin D → ℝ} (hu : dotProduct u_A u_A = 1)
    (γ : ℝ) (d : ℕ → Fin D → ℝ) (L : ℕ) :
    dotProduct (episodicOrthoStore γ u_A d L) u_A = 1 := by
  cases L with
  | zero => exact hu
  | succ t =>
    simp only [episodicOrthoStore, add_dotProduct, smul_dotProduct, smul_eq_mul,
      dotProduct_orthoProjCompl hu, hu, mul_zero, add_zero]

private lemma epiRecall_episodicOrthoStore {D : ℕ} {u_A : Fin D → ℝ} (hu : dotProduct u_A u_A = 1)
    (γ : ℝ) (d : ℕ → Fin D → ℝ) (L : ℕ) :
    epiRecall u_A (episodicOrthoStore γ u_A d L) = u_A := by
  unfold epiRecall
  rw [episodicOrthoStore_dot_uA hu, one_smul]

private lemma episodicOrthoStore_step1 {D : ℕ} {u_A : Fin D → ℝ} (hu : dotProduct u_A u_A = 1)
    (γ : ℝ) (d : ℕ → Fin D → ℝ) :
    episodicOrthoStore γ u_A d 1 = u_A + (1 - γ) • orthoProjCompl u_A (d 0) := by
  simp only [episodicOrthoStore]
  have h0 : orthoProjCompl u_A u_A = 0 := by
    unfold orthoProjCompl; rw [hu, one_smul, sub_self]
  rw [h0, smul_zero, add_zero]

private lemma episodicOrthoStore_ortho_eq {D : ℕ} {u_A : Fin D → ℝ} (hu : dotProduct u_A u_A = 1)
    (γ : ℝ) (d : ℕ → Fin D → ℝ) (L : ℕ) :
    orthoProjCompl u_A (episodicOrthoStore γ u_A d L) =
      docEmaState γ 0 (fun t => orthoProjCompl u_A (d t)) L := by
  induction L with
  | zero =>
    unfold episodicOrthoStore orthoProjCompl docEmaState emaSingleSlot
    rw [hu, one_smul, sub_self]
  | succ t ih =>
    have hdot := episodicOrthoStore_dot_uA hu γ d (t + 1)
    have hsub : orthoProjCompl u_A (episodicOrthoStore γ u_A d (t + 1)) =
        γ • orthoProjCompl u_A (episodicOrthoStore γ u_A d t) +
          (1 - γ) • orthoProjCompl u_A (d t) := by
      unfold orthoProjCompl
      rw [hdot, one_smul]
      change (u_A + γ • orthoProjCompl u_A (episodicOrthoStore γ u_A d t) +
          (1 - γ) • orthoProjCompl u_A (d t)) - u_A = _
      abel
    rw [hsub, ih, docEmaState_succ]

private lemma docEmaState_centered_dot_le {V D : ℕ} {γ : ℝ} (hγ0 : 0 < γ) (hγ1 : γ < 1)
    (p_base : Fin V → ℝ) (u_A : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ)
    (w_star : Fin V)
    (hd_cent : ∀ t : ℕ, dotProduct (d t) (u w_star) ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v))
    (L : ℕ) :
    dotProduct (docEmaState γ u_A d L) (u w_star) -
        ∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d L) (u v) ≤
      γ ^ L * (dotProduct u_A (u w_star) - ∑ v : Fin V, p_base v * dotProduct u_A (u v)) := by
  induction L with
  | zero => simp [docEmaState, emaSingleSlot]
  | succ t ih =>
    have hsplit : dotProduct (docEmaState γ u_A d (t + 1)) (u w_star) -
        ∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d (t + 1)) (u v) =
        γ * (dotProduct (docEmaState γ u_A d t) (u w_star) -
          ∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d t) (u v)) +
        (1 - γ) * (dotProduct (d t) (u w_star) -
          ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) := by
      have hsum_split : (∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d (t + 1)) (u v)) =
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
      rw [hsum_split, docEmaState_succ, add_dotProduct, smul_dotProduct, smul_dotProduct,
        smul_eq_mul, smul_eq_mul]
      ring
    rw [hsplit, pow_succ']
    have h1 : γ * (dotProduct (docEmaState γ u_A d t) (u w_star) -
          ∑ v : Fin V, p_base v * dotProduct (docEmaState γ u_A d t) (u v)) ≤
        γ * (γ ^ t * (dotProduct u_A (u w_star) - ∑ v : Fin V, p_base v * dotProduct u_A (u v))) :=
      mul_le_mul_of_nonneg_left ih hγ0.le
    have h2 : (1 - γ) * (dotProduct (d t) (u w_star) -
        ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) (sub_nonpos.mpr (hd_cent t))
    linarith

private lemma docEmaState_pair_dot_le {D : ℕ} {γ : ℝ} (hγ0 : 0 < γ) (hγ1 : γ < 1)
    (u_A v₁ v₂ : Fin D → ℝ) (d : ℕ → Fin D → ℝ)
    (hd_pair : ∀ t : ℕ, dotProduct (d t) v₁ ≤ dotProduct (d t) v₂) (L : ℕ) :
    dotProduct (docEmaState γ u_A d L) v₁ - dotProduct (docEmaState γ u_A d L) v₂ ≤
      γ ^ L * (dotProduct u_A v₁ - dotProduct u_A v₂) := by
  induction L with
  | zero => simp [docEmaState, emaSingleSlot]
  | succ t ih =>
    rw [docEmaState_succ, add_dotProduct, add_dotProduct, smul_dotProduct, smul_dotProduct,
      smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul,
      pow_succ']
    have h1 : γ * (dotProduct (docEmaState γ u_A d t) v₁ - dotProduct (docEmaState γ u_A d t) v₂) ≤
        γ * (γ ^ t * (dotProduct u_A v₁ - dotProduct u_A v₂)) :=
      mul_le_mul_of_nonneg_left ih hγ0.le
    have h2 : (1 - γ) * (dotProduct (d t) v₁ - dotProduct (d t) v₂) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) (sub_nonpos.mpr (hd_pair t))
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

private lemma windowUnigramDist_pre_eviction_pos {V : ℕ} (targets : List (Fin V)) (w_star : Fin V)
    (hmem : w_star ∈ targets) :
    IsProbDist (windowUnigramDist targets targets.length) ∧
    0 < windowUnigramDist targets targets.length w_star := by
  have hlen_pos : 0 < targets.length := List.length_pos_of_mem hmem
  have hdist := windowUnigramDist_isProbDist targets targets.length hlen_pos le_rfl
  refine ⟨hdist, ?_⟩
  unfold windowUnigramDist
  dsimp only
  have htake : targets.reverse.take targets.length = targets.reverse := by
    rw [List.take_of_length_le (by rw [List.length_reverse])]
  rw [htake, List.length_reverse]
  have hcnt : 0 < targets.reverse.count w_star := List.count_pos_iff.mpr (List.mem_reverse.mpr hmem)
  exact div_pos (Nat.cast_pos.mpr hcnt) (Nat.cast_pos.mpr hlen_pos)

private lemma geomContextProb_lt_iff_w21 {V D : ℕ} {p_base : Fin V → ℝ} (hpb : IsPosProbDist p_base)
    (β : ℝ) (s : Fin D → ℝ) (u : Fin V → Fin D → ℝ) (w₁ w₂ : Fin V) :
    geomContextProb p_base β s u w₁ < geomContextProb p_base β s u w₂ ↔
      β * (dotProduct s (u w₁) - dotProduct s (u w₂)) < Real.log (p_base w₂ / p_base w₁) := by
  have hc1 := (unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base s u w₁ hpb).1 β
  have hc2 := (unigram_cache_vs_geometric_context_separation.2.2.1.2 p_base s u w₂ hpb).1 β
  have hp1 : 0 < geomContextProb p_base β s u w₁ := hc1.2.1.1 w₁
  have hp2 : 0 < geomContextProb p_base β s u w₂ := hc2.2.1.1 w₂
  rw [← Real.log_lt_log_iff hp1 hp2]
  have h1 : Real.log (geomContextProb p_base β s u w₁) =
      Real.log (p_base w₁) + β * dotProduct s (u w₁) - Real.log (geomPartition p_base β s u) := by
    linarith [hc1.2.2]
  have h2 : Real.log (geomContextProb p_base β s u w₂) =
      Real.log (p_base w₂) + β * dotProduct s (u w₂) - Real.log (geomPartition p_base β s u) := by
    linarith [hc2.2.2]
  rw [h1, h2, Real.log_div (hpb.1 w₂).ne' (hpb.1 w₁).ne']
  constructor <;> intro h <;> linarith

private lemma thm3_partA_ema_collapse :
    ∀ {V D : ℕ} (p_base : Fin V → ℝ) (γ β : ℝ) (u_A : Fin D → ℝ)
      (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β →
      dotProduct u_A u_A = 1 →
      (∀ t : ℕ, dotProduct (d t) u_A = 0) →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
      let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
      let Δ_align := dotProduct u_A (u w_star) - E_A
      (∀ L : ℕ, dotProduct (docEmaState γ u_A d L) u_A = γ ^ L) ∧
      Tendsto (fun L : ℕ => dotProduct (docEmaState γ u_A d L) u_A) atTop (nhds 0) ∧
      (∀ L : ℕ,
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) ≤ β * Δ_align * γ ^ L) ∧
      (∀ M_u : ℝ, (∀ v : Fin V, |dotProduct u_A (u v)| ≤ M_u) →
        ∀ L : ℕ,
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) ≤ 2 * β * M_u * γ ^ L) ∧
      (0 < Δ_align → ∀ ε : ℝ, 0 < ε →
        ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) ε ≤ L →
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) < ε) := by
  intro V D p_base γ β u_A u d w_star hpb hγ0 hγ1 hβ hu_unit hd_uA hd_cent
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
    have hcent := docEmaState_centered_dot_le hγ0 hγ1 p_base u_A u d w_star hd_cent L
    rw [hlog_eq]
    dsimp only [Δ_align, E_A]
    nlinarith
  have hMu_bound : ∀ M_u : ℝ, (∀ v : Fin V, |dotProduct u_A (u v)| ≤ M_u) →
      ∀ L : ℕ,
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) ≤ 2 * β * M_u * γ ^ L := by
    intro M_u hbd L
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
      w_star ∈ targets →
      0 < W → W ≤ distractors.length → (∀ x ∈ distractors, x ≠ w_star) →
      let q_pre := windowUnigramDist targets targets.length
      let q_win := windowUnigramDist (targets ++ distractors) W
      IsProbDist q_pre ∧
      0 < q_pre w_star ∧
      IsProbDist q_win ∧
      q_win w_star = 0 ∧
      Real.log (cacheMix p_base q_win lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
      Real.log (cacheMix p_base q_win lam w_star) < Real.log (p_base w_star)) := by
  refine ⟨fun p_base q_cache lam w_star hpb hlam0 hlam1 hq0 =>
      unigram_cache_vs_geometric_context_separation.2.1 p_base q_cache lam w_star hlam0 hlam1 (hpb.1 w_star) hq0,
    fun p_base targets distractors W lam w_star hpb hlam0 hlam1 hmem hW hWlen hdisj => ?_⟩
  dsimp only
  have hpre := windowUnigramDist_pre_eviction_pos targets w_star hmem
  have hlen : W ≤ (targets ++ distractors).length := by
    rw [List.length_append]; omega
  have hdist := windowUnigramDist_isProbDist (targets ++ distractors) W hW hlen
  have hzero := windowUnigramDist_evicted_zero targets distractors W w_star hWlen hdisj
  have hpen := unigram_cache_vs_geometric_context_separation.2.1
    p_base (windowUnigramDist (targets ++ distractors) W) lam w_star
    hlam0 hlam1 (hpb.1 w_star) hzero
  exact ⟨hpre.1, hpre.2, hdist, hzero, hpen.2.1, by linarith [hpen.2.1, hpen.2.2.1]⟩

private lemma thm3_partC_episodic_return_dominance :
    -- (c1) Distractor-writing orthogonal-subspace episodic store & Wave 17 commitBlockOp/iterBlockOp dominance
    (∀ {V D d_in : ℕ} (p_base : Fin V → ℝ) (γ β lam : ℝ) (u_A : Fin D → ℝ) (h_in : Fin d_in → ℝ)
        (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ)
        (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β → 0 < lam → lam < 1 →
      dotProduct u_A u_A = 1 →
      (∀ t : ℕ, dotProduct (d t) u_A = 0) →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
      (∀ v : Fin V, dotProduct u_A (u v) ≤ dotProduct u_A (u w_star)) →
      (∃ v₀ : Fin V, dotProduct u_A (u v₀) < dotProduct u_A (u w_star)) →
      let z₀ := concatVec u_A h_in
      let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
      let Δ_align := dotProduct u_A (u w_star) - E_A
      let Δ_mind := Real.log (geomContextProb p_base β u_A u w_star) - Real.log (p_base w_star)
      0 < Δ_align ∧
      0 < Δ_mind ∧
      -- Honest L = 0 equivalence converse + genuine distractor write into episodicOrthoStore
      (docEmaState γ u_A d 0 = u_A ∧
       epiRecall u_A (episodicOrthoStore γ u_A d 0) = u_A ∧
       episodicOrthoStore γ u_A d 1 = u_A + (1 - γ) • orthoProjCompl u_A (d 0) ∧
       outerProj ((commitBlockOp (d_out := D) (Q 0)).mulVec z₀) = u_A) ∧
      -- All-L exact distractor-writing invariance + outerProbeEnergy conservation + all-L cache dominance
      (∀ L : ℕ,
        let s_epi := episodicOrthoStore γ u_A d L
        let z_L := iterBlockOp (d_out := D) Q L z₀
        dotProduct s_epi u_A = 1 ∧
        orthoProjCompl u_A s_epi = docEmaState γ 0 (fun t => orthoProjCompl u_A (d t)) L ∧
        epiRecall u_A s_epi = u_A ∧
        outerProj z_L = u_A ∧
        (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out z_L = -dotProduct p_out u_A) ∧
        geomContextProb p_base β (epiRecall u_A s_epi) u = geomContextProb p_base β u_A u ∧
        Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) - Real.log (p_base w_star) = Δ_mind ∧
        (∀ q_cache : Fin V → ℝ, q_cache w_star = 0 →
          Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) -
            Real.log (cacheMix p_base q_cache lam w_star) = Δ_mind + |Real.log (1 - lam)| ∧
          |Real.log (1 - lam)| <
            Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) -
              Real.log (cacheMix p_base q_cache lam w_star))) ∧
      -- Strict large-L dominance over docEmaState for all L ≥ emaCollapseHorizon
      (∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) Δ_mind ≤ L →
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) <
          Real.log (geomContextProb p_base β (epiRecall u_A (episodicOrthoStore γ u_A d L)) u w_star))) ∧
    -- (c2a) Direct D = 4 S³ ⊂ ℍ loheDriveCurve (Foundation.Rung0.loheRHS + quatBondEnergy) driven by epiRecall vs. docEmaState
    (∀ (q_A q₀ : ℍ) (γ : ℝ) (d : ℕ → Fin 4 → ℝ),
      ‖q_A‖ = 1 → ‖q₀‖ = 1 → 0 < γ → γ < 1 → (∀ t : ℕ, dotProduct (d t) (quatCoords q_A) = 0) →
      let u_A := quatCoords q_A
      (∀ L : ℕ,
        let D_epi := vecToQuat (epiRecall u_A (episodicOrthoStore γ u_A d L))
        let D_ema := vecToQuat (docEmaState γ u_A d L)
        let q_epi := loheDriveCurve q₀ D_epi
        D_epi = q_A ∧
        (∀ t : ℝ, ‖q_epi t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q_epi (loheRHS (q_epi t) (-D_epi)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_epi τ) D_epi)
          (-(‖loheRHS (q_epi t) (-D_epi)‖ ^ 2)) t) ∧
        (-1 < inner ℝ q₀ q_A →
          Tendsto q_epi atTop (nhds q_A) ∧
          Tendsto (fun t => quatBondEnergy (q_epi t) q_A) atTop (nhds (-1))) ∧
        quatBondEnergy D_epi q_A = -1 ∧
        quatBondEnergy D_ema q_A = -(γ ^ L) ∧
        (D_ema ≠ 0 →
          let u_ema := (1 / ‖D_ema‖) • D_ema
          let q_ema := loheDriveCurve q₀ D_ema
          (∀ t : ℝ, ‖q_ema t‖ = 1) ∧
          (∀ t : ℝ, HasDerivAt q_ema (loheRHS (q_ema t) (-D_ema)) t) ∧
          inner ℝ u_ema q_A = γ ^ L / ‖D_ema‖ ∧
          (-1 < inner ℝ q₀ u_ema → Tendsto q_ema atTop (nhds u_ema)))) ∧
      Tendsto (fun L : ℕ => quatBondEnergy (vecToQuat (docEmaState γ u_A d L)) q_A) atTop (nhds 0) ∧
      (∀ c_d : ℝ, 0 < c_d → (∀ L : ℕ, c_d ≤ ‖vecToQuat (docEmaState γ u_A d L)‖) →
        Tendsto (fun L : ℕ =>
          inner ℝ ((1 / ‖vecToQuat (docEmaState γ u_A d L)‖) • vecToQuat (docEmaState γ u_A d L)) q_A)
          atTop (nhds 0))) ∧
    -- (c2b) Direct S¹ ⊂ S³ ⊂ ℍ twoOscAmpQuat (loheRHS + twoOscMotherEnergy) driven by episodic vs. cache vs. EMA probabilities
    (∀ {V D : ℕ} (p_base : Fin V → ℝ) (γ β lam : ℝ) (u_A : Fin D → ℝ)
        (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ) (w_star w_r : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β → 0 < lam → lam < 1 →
      dotProduct u_A u_A = 1 →
      p_base w_star < p_base w_r →
      geomContextProb p_base β u_A u w_r < geomContextProb p_base β u_A u w_star →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ dotProduct (d t) (u w_r)) →
      let Δ_pair := dotProduct u_A (u w_star) - dotProduct u_A (u w_r)
      let L_flip := emaCollapseHorizon γ (β * Δ_pair) (Real.log (p_base w_r / p_base w_star))
      0 < Δ_pair ∧
      0 < Real.log (p_base w_r / p_base w_star) ∧
      -- Episodic recall locks loheRHS onto w_star for ALL L
      (∀ L : ℕ,
        let s_r := epiRecall u_A (episodicOrthoStore γ u_A d L)
        let g1 := geomContextProb p_base β s_r u w_star
        let g2 := geomContextProb p_base β s_r u w_r
        let q := twoOscAmpQuat 1 1 g1 g2
        (∀ τ : ℝ, ‖q τ‖ = 1) ∧
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
          (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).imI ^ 2 < (q τ).re ^ 2) ∧
        Tendsto (fun τ => (q τ).re) atTop (nhds 1)) ∧
      -- Zero-count unigram cache flips loheRHS to base rival w_r
      (∀ q_cache : Fin V → ℝ, IsProbDist q_cache → q_cache w_star = 0 →
        let g1 := cacheMix p_base q_cache lam w_star
        let g2 := cacheMix p_base q_cache lam w_r
        let q := twoOscAmpQuat 1 1 g1 g2
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
        Tendsto (fun τ => (q τ).imI) atTop (nhds 1)) ∧
      -- EMA collapses loheRHS back to base rival w_r for all L ≥ L_flip
      (∀ L : ℕ, L_flip ≤ L →
        let g1 := geomContextProb p_base β (docEmaState γ u_A d L) u w_star
        let g2 := geomContextProb p_base β (docEmaState γ u_A d L) u w_r
        let q := twoOscAmpQuat 1 1 g1 g2
        (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
        (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
        (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
        Tendsto (fun τ => (q τ).imI) atTop (nhds 1))) ∧
    -- (c3) Concrete non-degenerate rational witness (V = 2, D = 2, p_b = ![1/3, 2/3], u_emb 1 = ![-1, 1], d = ![0, 1])
    (let p_b : Fin 2 → ℝ := ![1 / 3, 2 / 3]
     let u_A : Fin 2 → ℝ := ![1, 0]
     let u_emb : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![-1, 1] ]
     let d_seq : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
     let h_in_w : Fin 1 → ℝ := ![1]
     let Q_w : ℕ → Matrix (Fin 1) (Fin 1) ℝ := fun _ => !![(-1 : ℝ)]
     let targets : List (Fin 2) := [0]
     let distractors : List (Fin 2) := [1, 1]
     let q_pre := windowUnigramDist targets targets.length
     let q_ev := windowUnigramDist (targets ++ distractors) 2
     let β_w := Real.log 4
     dotProduct (d_seq 0) (u_emb 1) = 1 ∧
     episodicOrthoStore (1 / 2) u_A d_seq 1 = ![1, 1 / 2] ∧
     episodicOrthoStore (1 / 2) u_A d_seq 1 ≠ u_A ∧
     (∀ L : ℕ, epiRecall u_A (episodicOrthoStore (1 / 2) u_A d_seq L) = u_A) ∧
     iterBlockOp (d_out := 2) Q_w 1 (concatVec u_A h_in_w) ≠ concatVec u_A h_in_w ∧
     (∀ L : ℕ, outerProj (iterBlockOp (d_out := 2) Q_w L (concatVec u_A h_in_w)) = u_A) ∧
     q_pre 0 = 1 ∧
     q_ev 0 = 0 ∧
     geomContextProb p_b β_w u_A u_emb 0 = 8 / 9 ∧
     geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 = 1 / 2 ∧
     cacheMix p_b q_ev (1 / 5) 0 = 4 / 15 ∧
     cacheMix p_b q_ev (1 / 5) 0 < p_b 0 ∧
     p_b 0 < geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 ∧
     geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 <
       geomContextProb p_b β_w u_A u_emb 0 ∧
     emaCollapseHorizon (1 / 2) (β_w * (4 / 3)) (Real.log (8 / 3)) = 1 ∧
     (∀ L : ℕ, 1 ≤ L →
       Real.log (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0) <
         Real.log (geomContextProb p_b β_w u_A u_emb 0)) ∧
     (∀ L : ℕ,
       let s_r := epiRecall u_A (episodicOrthoStore (1 / 2) u_A d_seq L)
       Tendsto (fun τ => (twoOscAmpQuat 1 1 (geomContextProb p_b β_w s_r u_emb 0)
         (geomContextProb p_b β_w s_r u_emb 1) τ).re) atTop (nhds 1)) ∧
     Tendsto (fun τ => (twoOscAmpQuat 1 1 (cacheMix p_b q_ev (1 / 5) 0)
       (cacheMix p_b q_ev (1 / 5) 1) τ).imI) atTop (nhds 1) ∧
     (∀ L : ℕ, 2 ≤ L →
       Tendsto (fun τ => (twoOscAmpQuat 1 1
         (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0)
         (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 1) τ).imI)
         atTop (nhds 1))) := by
  have hw17 := subspace_factored_commit_slot_retention_and_filler_invariance.2
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro V D d_in p_base γ β lam u_A h_in u d Q w_star hpb hγ0 hγ1 hβ hlam0 hlam1
      hu_unit hd_uA hd_cent hmax ⟨v₀, hv₀⟩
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
    have hcommit1 : outerProj ((commitBlockOp (d_out := D) (Q 0)).mulVec z₀) = u_A := by
      have h1 := (hw17.2.1 Q 1 z₀).2.1
      change outerProj ((commitBlockOp (d_out := D) (Q 0)).mulVec z₀) = outerProj z₀ at h1
      rw [h1, houter_z0]
    have hL0 : docEmaState γ u_A d 0 = u_A ∧
        epiRecall u_A (episodicOrthoStore γ u_A d 0) = u_A ∧
        episodicOrthoStore γ u_A d 1 = u_A + (1 - γ) • orthoProjCompl u_A (d 0) ∧
        outerProj ((commitBlockOp (d_out := D) (Q 0)).mulVec z₀) = u_A :=
      ⟨rfl, epiRecall_episodicOrthoStore hu_unit γ d 0,
        episodicOrthoStore_step1 hu_unit γ d, hcommit1⟩
    have hallL : ∀ L : ℕ,
        let s_epi := episodicOrthoStore γ u_A d L
        let z_L := iterBlockOp (d_out := D) Q L z₀
        dotProduct s_epi u_A = 1 ∧
        orthoProjCompl u_A s_epi = docEmaState γ 0 (fun t => orthoProjCompl u_A (d t)) L ∧
        epiRecall u_A s_epi = u_A ∧
        outerProj z_L = u_A ∧
        (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out z_L = -dotProduct p_out u_A) ∧
        geomContextProb p_base β (epiRecall u_A s_epi) u = geomContextProb p_base β u_A u ∧
        Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) - Real.log (p_base w_star) = Δ_mind ∧
        (∀ q_cache : Fin V → ℝ, q_cache w_star = 0 →
          Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) -
            Real.log (cacheMix p_base q_cache lam w_star) = Δ_mind + |Real.log (1 - lam)| ∧
          |Real.log (1 - lam)| <
            Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) -
              Real.log (cacheMix p_base q_cache lam w_star)) := fun L => by
      dsimp only
      have hdot_epi := episodicOrthoStore_dot_uA hu_unit γ d L
      have hortho := episodicOrthoStore_ortho_eq hu_unit γ d L
      have hrec := epiRecall_episodicOrthoStore hu_unit γ d L
      have hblk := hw17.2.1 Q L z₀
      have hproj : outerProj (iterBlockOp (d_out := D) Q L z₀) = u_A := by
        rw [hblk.2.1, houter_z0]
      refine ⟨hdot_epi, hortho, hrec, hproj,
        fun p_out => by rw [(hblk.2.2.2.2.1 p_out).2, houter_z0],
        by rw [hrec], by rw [hrec], fun q_cache hq0 => ?_⟩
      rw [hrec]
      exact hcA.2.2.2.2.2.2 q_cache lam β hlam0 hlam1 hq0 hp_gt
    have hdom_ema : ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) Δ_mind ≤ L →
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) <
          Real.log (geomContextProb p_base β (epiRecall u_A (episodicOrthoStore γ u_A d L)) u w_star) := by
      intro L hL
      have hA := thm3_partA_ema_collapse p_base γ β u_A u d w_star hpb hγ0 hγ1 hβ hu_unit hd_uA hd_cent
      have hlt := hA.2.2.2.2 hΔ_align_pos Δ_mind hΔ_mind_pos L hL
      rw [epiRecall_episodicOrthoStore hu_unit γ d L]
      dsimp only [Δ_mind] at hlt
      linarith
    exact ⟨hΔ_align_pos, hΔ_mind_pos, hL0, hallL, hdom_ema⟩
  · intro q_A q₀ γ d hqA hq₀ hγ0 hγ1 hd
    dsimp only
    set u_A := quatCoords q_A
    have hqA_sq : dotProduct u_A u_A = 1 := by
      have h := inner_vecToQuat u_A u_A
      rw [vecToQuat_quatCoords, real_inner_self_eq_norm_sq, hqA] at h
      linarith
    have hqA_ne : q_A ≠ 0 := by intro h; rw [h, norm_zero] at hqA; norm_num at hqA
    have hcurveA := loheDriveCurve_props hq₀ hqA_ne
    have hu_A_unit : (1 / ‖q_A‖) • q_A = q_A := by rw [hqA, div_one, one_smul]
    have hw17_ema := subspace_factored_commit_slot_retention_and_filler_invariance.1.2
      (1 - γ) u_A d (by linarith) (by linarith) hd
    have hdot_ema : ∀ L : ℕ, inner ℝ (vecToQuat (docEmaState γ u_A d L)) q_A = γ ^ L := fun L => by
      have hin : inner ℝ (vecToQuat (docEmaState γ u_A d L)) q_A =
          dotProduct (docEmaState γ u_A d L) u_A := by
        conv_lhs => rw [← vecToQuat_quatCoords q_A]
        exact inner_vecToQuat _ _
      rw [hin]
      have he := hw17_ema.1 L
      rw [hqA_sq, mul_one, show 1 - (1 - γ) = γ by ring] at he
      exact he
    have hall : ∀ L : ℕ,
        let D_epi := vecToQuat (epiRecall u_A (episodicOrthoStore γ u_A d L))
        let D_ema := vecToQuat (docEmaState γ u_A d L)
        let q_epi := loheDriveCurve q₀ D_epi
        D_epi = q_A ∧
        (∀ t : ℝ, ‖q_epi t‖ = 1) ∧
        (∀ t : ℝ, HasDerivAt q_epi (loheRHS (q_epi t) (-D_epi)) t) ∧
        (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_epi τ) D_epi)
          (-(‖loheRHS (q_epi t) (-D_epi)‖ ^ 2)) t) ∧
        (-1 < inner ℝ q₀ q_A →
          Tendsto q_epi atTop (nhds q_A) ∧
          Tendsto (fun t => quatBondEnergy (q_epi t) q_A) atTop (nhds (-1))) ∧
        quatBondEnergy D_epi q_A = -1 ∧
        quatBondEnergy D_ema q_A = -(γ ^ L) ∧
        (D_ema ≠ 0 →
          let u_ema := (1 / ‖D_ema‖) • D_ema
          let q_ema := loheDriveCurve q₀ D_ema
          (∀ t : ℝ, ‖q_ema t‖ = 1) ∧
          (∀ t : ℝ, HasDerivAt q_ema (loheRHS (q_ema t) (-D_ema)) t) ∧
          inner ℝ u_ema q_A = γ ^ L / ‖D_ema‖ ∧
          (-1 < inner ℝ q₀ u_ema → Tendsto q_ema atTop (nhds u_ema))) := fun L => by
      dsimp only
      have hDepi : vecToQuat (epiRecall u_A (episodicOrthoStore γ u_A d L)) = q_A := by
        rw [epiRecall_episodicOrthoStore hqA_sq, vecToQuat_quatCoords]
      have hEepi : quatBondEnergy q_A q_A = -1 := by
        rw [quatBondEnergy_eq_neg_inner_w21, real_inner_self_eq_norm_sq, hqA]; norm_num
      have hEema : quatBondEnergy (vecToQuat (docEmaState γ u_A d L)) q_A = -(γ ^ L) := by
        rw [quatBondEnergy_eq_neg_inner_w21, hdot_ema L]
      refine ⟨hDepi, ?_, ?_, ?_, ?_, by rw [hDepi]; exact hEepi, hEema, fun hne => ?_⟩
      · rw [hDepi]; exact hcurveA.2.2.2.2.1
      · rw [hDepi]; exact hcurveA.2.2.2.2.2.2.1
      · rw [hDepi]; exact hcurveA.2.2.2.2.2.2.2.1
      · intro hgt
        rw [hDepi]
        have ht := hcurveA.2.2.2.2.2.2.2.2.2.2.2 (by rwa [hu_A_unit])
        exact ⟨by convert ht.1 using 2; exact hu_A_unit.symm, by rw [← hqA]; exact ht.2⟩
      · have hc_ema := loheDriveCurve_props hq₀ hne
        have hin_u : inner ℝ ((1 / ‖vecToQuat (docEmaState γ u_A d L)‖) •
            vecToQuat (docEmaState γ u_A d L)) q_A =
            γ ^ L / ‖vecToQuat (docEmaState γ u_A d L)‖ := by
          rw [real_inner_smul_left, hdot_ema L]; ring
        exact ⟨hc_ema.2.2.2.2.1, hc_ema.2.2.2.2.2.2.1, hin_u,
          fun hgt => (hc_ema.2.2.2.2.2.2.2.2.2.2.2 hgt).1⟩
    have hEema_lim : Tendsto (fun L : ℕ => quatBondEnergy (vecToQuat (docEmaState γ u_A d L)) q_A)
        atTop (nhds 0) := by
      have hlim : Tendsto (fun L : ℕ => -(γ ^ L)) atTop (nhds 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hγ0.le hγ1).neg
      exact hlim.congr fun L => (hall L).2.2.2.2.2.2.1.symm
    have huema_lim : ∀ c_d : ℝ, 0 < c_d → (∀ L : ℕ, c_d ≤ ‖vecToQuat (docEmaState γ u_A d L)‖) →
        Tendsto (fun L : ℕ =>
          inner ℝ ((1 / ‖vecToQuat (docEmaState γ u_A d L)‖) • vecToQuat (docEmaState γ u_A d L)) q_A)
          atTop (nhds 0) := by
      intro c_d hcd hfloor
      have hhi : Tendsto (fun L : ℕ => γ ^ L / c_d) atTop (nhds 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hγ0.le hγ1).div_const c_d
      refine squeeze_zero (fun L => ?_) (fun L => ?_) hhi
      · rw [real_inner_smul_left, hdot_ema L]
        exact mul_nonneg (div_nonneg zero_le_one (norm_nonneg _)) (pow_nonneg hγ0.le L)
      · rw [real_inner_smul_left, hdot_ema L, one_div_mul_eq_div]
        exact div_le_div_of_nonneg_left (pow_nonneg hγ0.le L) hcd (hfloor L)
    exact ⟨hall, hEema_lim, huema_lim⟩
  · intro V D p_base γ β lam u_A u d w_star w_r hpb hγ0 hγ1 hβ hlam0 hlam1 hu_unit
      hbase_lt hepi_gt hd_pair
    dsimp only
    set Δ_pair := dotProduct u_A (u w_star) - dotProduct u_A (u w_r)
    set L_flip := emaCollapseHorizon γ (β * Δ_pair) (Real.log (p_base w_r / p_base w_star))
    have hlog_ratio_pos : 0 < Real.log (p_base w_r / p_base w_star) :=
      Real.log_pos ((one_lt_div (hpb.1 w_star)).mpr hbase_lt)
    have hΔ_pair_pos : 0 < Δ_pair := by
      have hgt := (geomContextProb_lt_iff_w21 hpb β u_A u w_r w_star).mp hepi_gt
      have hlog_neg : Real.log (p_base w_star / p_base w_r) = -Real.log (p_base w_r / p_base w_star) := by
        rw [Real.log_div (hpb.1 w_star).ne' (hpb.1 w_r).ne',
          Real.log_div (hpb.1 w_r).ne' (hpb.1 w_star).ne']; ring
      rw [hlog_neg] at hgt
      have hprod : 0 < β * Δ_pair := by dsimp only [Δ_pair]; linarith
      exact pos_of_mul_pos_right hprod hβ.le
    refine ⟨hΔ_pair_pos, hlog_ratio_pos, ?_, ?_, ?_⟩
    · intro L
      have hrec := epiRecall_episodicOrthoStore hu_unit γ d L
      rw [hrec]
      set g1 := geomContextProb p_base β u_A u w_star
      set g2 := geomContextProb p_base β u_A u w_r
      have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g1 g2
      have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1) (g1 := g1) (g2 := g2) one_pos one_pos
      refine ⟨hcore.2.2.1, hcore.2.2.2.1, hcore.2.2.2.2.1,
        hcore.2.2.2.2.2.2.2.1 hepi_gt.ne', fun τ hτ => ?_, (hlim.1 hepi_gt).1⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).1.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.one_lt_exp_iff.mpr (mul_pos (sub_pos.mpr hepi_gt) hτ)
    · intro q_cache hqc hq0
      set g1 := cacheMix p_base q_cache lam w_star
      set g2 := cacheMix p_base q_cache lam w_r
      have hlt : g1 < g2 := by
        dsimp only [g1, g2, cacheMix]
        rw [hq0, mul_zero, add_zero]
        have h1 : (1 - lam) * p_base w_star < (1 - lam) * p_base w_r :=
          mul_lt_mul_of_pos_left hbase_lt (by linarith)
        have h2 : 0 ≤ lam * q_cache w_r := mul_nonneg hlam0.le (hqc.1 w_r)
        linarith
      have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g1 g2
      have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1) (g1 := g1) (g2 := g2) one_pos one_pos
      refine ⟨hcore.2.2.2.1, hcore.2.2.2.2.2.2.2.1 hlt.ne, fun τ hτ => ?_, (hlim.2 hlt).2⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).2.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.exp_lt_one_iff.mpr (mul_neg_of_neg_of_pos (sub_neg.mpr hlt) hτ)
    · intro L hL
      set g1 := geomContextProb p_base β (docEmaState γ u_A d L) u w_star
      set g2 := geomContextProb p_base β (docEmaState γ u_A d L) u w_r
      have hlt : g1 < g2 := by
        rw [geomContextProb_lt_iff_w21 hpb]
        have hpair := docEmaState_pair_dot_le hγ0 hγ1 u_A (u w_star) (u w_r) d hd_pair L
        have hmul : β * (dotProduct (docEmaState γ u_A d L) (u w_star) -
            dotProduct (docEmaState γ u_A d L) (u w_r)) ≤ (β * Δ_pair) * γ ^ L := by
          have := mul_le_mul_of_nonneg_left hpair hβ.le
          dsimp only [Δ_pair]; linarith
        have hspec := emaCollapseHorizon_spec hγ0 hγ1 (mul_pos hβ hΔ_pair_pos) hlog_ratio_pos L hL
        linarith
      have hcore := twoOscAmpQuat_core_w21 one_pos one_pos g1 g2
      have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1) (g1 := g1) (g2 := g2) one_pos one_pos
      refine ⟨hcore.2.2.2.1, hcore.2.2.2.2.2.2.2.1 hlt.ne, fun τ hτ => ?_, (hlim.2 hlt).2⟩
      refine (hcore.2.2.2.2.2.2.2.2.1 τ hτ).2.mpr ?_
      rw [div_self one_ne_zero]
      exact Real.exp_lt_one_iff.mpr (mul_neg_of_neg_of_pos (sub_neg.mpr hlt) hτ)
  · dsimp only
    set p_b : Fin 2 → ℝ := ![1 / 3, 2 / 3]
    set u_A : Fin 2 → ℝ := ![1, 0]
    set u_emb : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![-1, 1] ]
    set d_seq : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
    set h_in_w : Fin 1 → ℝ := ![1]
    set Q_w : ℕ → Matrix (Fin 1) (Fin 1) ℝ := fun _ => !![(-1 : ℝ)]
    set targets : List (Fin 2) := [0]
    set distractors : List (Fin 2) := [1, 1]
    set q_pre := windowUnigramDist targets targets.length
    set q_ev := windowUnigramDist (targets ++ distractors) 2
    set β_w := Real.log 4
    have hpb : IsPosProbDist p_b := ⟨fun v => by fin_cases v <;> norm_num [p_b],
      by simp [p_b, Fin.sum_univ_two]; norm_num⟩
    have huA_unit : dotProduct u_A u_A = 1 := by simp [u_A, dotProduct, Fin.sum_univ_two]
    have hβ_pos : 0 < β_w := Real.log_pos (by norm_num)
    have hnondeg : dotProduct (d_seq 0) (u_emb 1) = 1 := by
      simp [d_seq, u_emb, dotProduct, Fin.sum_univ_two]
    have hstore1 : episodicOrthoStore (1 / 2) u_A d_seq 1 = ![1, 1 / 2] := by
      rw [episodicOrthoStore_step1 huA_unit]
      funext i
      fin_cases i
      · simp [orthoProjCompl, u_A, d_seq, dotProduct, Fin.sum_univ_two]
      · simp [orthoProjCompl, u_A, d_seq, dotProduct, Fin.sum_univ_two]; norm_num
    have hstore1_ne : episodicOrthoStore (1 / 2) u_A d_seq 1 ≠ u_A := by
      rw [hstore1]
      intro h
      have h1 := congrFun h 1
      simp [u_A] at h1
    have hrec_all : ∀ L : ℕ, epiRecall u_A (episodicOrthoStore (1 / 2) u_A d_seq L) = u_A :=
      epiRecall_episodicOrthoStore huA_unit (1 / 2) d_seq
    have houter_w : outerProj (concatVec u_A h_in_w) = u_A := by
      funext i; simp [outerProj, outerSlot, concatVec, i.isLt]
    have hiter_proj_all : ∀ L : ℕ,
        outerProj (iterBlockOp (d_out := 2) Q_w L (concatVec u_A h_in_w)) = u_A := fun L => by
      rw [(hw17.2.1 Q_w L (concatVec u_A h_in_w)).2.1, houter_w]
    have hiter1_ne : iterBlockOp (d_out := 2) Q_w 1 (concatVec u_A h_in_w) ≠ concatVec u_A h_in_w := by
      intro h
      have h2 := congrFun h ⟨2, by decide⟩
      have hval : (iterBlockOp (d_out := 2) Q_w 1 (concatVec u_A h_in_w)) ⟨2, by decide⟩ = -1 := by
        simp [iterBlockOp, commitBlockOp, innerSlotLift, blockDiagMat, Q_w, concatVec, h_in_w,
          Matrix.mulVec, dotProduct, Fin.sum_univ_three]
      have hrhs : (concatVec u_A h_in_w) ⟨2, by decide⟩ = 1 := by
        simp [concatVec, h_in_w]
      linarith
    have hqpre0 : q_pre 0 = 1 := by
      simp [q_pre, targets, windowUnigramDist]
    have hqev0 : q_ev 0 = 0 :=
      windowUnigramDist_evicted_zero targets distractors 2 0 (by simp [distractors])
        (by intro x hx; simp [distractors] at hx; subst hx; decide)
    have hqev_dist : IsProbDist q_ev :=
      windowUnigramDist_isProbDist (targets ++ distractors) 2 (by norm_num)
        (by simp [targets, distractors])
    have hE0 : geomContextEnergy u_A (u_emb 0) = -1 := by
      rw [unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_A, u_emb, dotProduct, Fin.sum_univ_two]
    have hE1 : geomContextEnergy u_A (u_emb 1) = 1 := by
      rw [unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_A, u_emb, dotProduct, Fin.sum_univ_two]
    have hexp_pos4 : Real.exp β_w = 4 := Real.exp_log (by norm_num)
    have hexp_neg4 : Real.exp (-β_w) = 1 / 4 := by rw [Real.exp_neg, hexp_pos4]; norm_num
    have hpmind0 : geomContextProb p_b β_w u_A u_emb 0 = 8 / 9 := by
      unfold geomContextProb geomPartition
      rw [Fin.sum_univ_two, hE0, hE1]
      simp only [p_b, Matrix.cons_val_zero, Matrix.cons_val_one, mul_neg_one, neg_neg, mul_one]
      rw [hexp_pos4, hexp_neg4]
      norm_num
    have hpmind1 : geomContextProb p_b β_w u_A u_emb 1 = 1 / 9 := by
      have hsum := ((unigram_cache_vs_geometric_context_separation.2.2.1.2 p_b u_A u_emb 0 hpb).1 β_w).2.1.2
      rw [Fin.sum_univ_two, hpmind0] at hsum
      linarith
    have hsL : ∀ L : ℕ, docEmaState (1 / 2) u_A d_seq L = ![(1 / 2 : ℝ) ^ L, 1 - (1 / 2 : ℝ) ^ L] := by
      intro L
      induction L with
      | zero =>
        funext i; fin_cases i <;> simp [docEmaState, emaSingleSlot, u_A]
      | succ t ih =>
        funext i
        rw [docEmaState_succ, ih]
        fin_cases i
        · simp [d_seq, pow_succ']
        · simp [d_seq, pow_succ']; ring
    have hEs1_0 : geomContextEnergy (docEmaState (1 / 2) u_A d_seq 1) (u_emb 0) = -(1 / 2) := by
      rw [hsL 1, unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_emb, dotProduct, Fin.sum_univ_two]
    have hEs1_1 : geomContextEnergy (docEmaState (1 / 2) u_A d_seq 1) (u_emb 1) = 0 := by
      rw [hsL 1, unigram_cache_vs_geometric_context_separation.2.2.1.1]
      simp [u_emb, dotProduct, Fin.sum_univ_two]
      norm_num
    have hexp_half : Real.exp (β_w * (1 / 2)) = 2 := by
      have h4 : (4 : ℝ) = (2 : ℝ) ^ (2 : ℕ) := by norm_num
      have hlog : β_w = 2 * Real.log 2 := by
        dsimp only [β_w]; rw [h4, Real.log_pow]; push_cast; ring
      rw [hlog, show 2 * Real.log 2 * (1 / 2) = Real.log 2 by ring, Real.exp_log (by norm_num)]
    have hpema1 : geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 = 1 / 2 := by
      unfold geomContextProb geomPartition
      rw [Fin.sum_univ_two, hEs1_0, hEs1_1]
      simp only [p_b, Matrix.cons_val_zero, Matrix.cons_val_one, mul_zero, Real.exp_zero]
      rw [show -β_w * -(1 / 2 : ℝ) = β_w * (1 / 2) by ring, hexp_half]
      norm_num
    have hcache0 : cacheMix p_b q_ev (1 / 5) 0 = 4 / 15 := by
      simp [cacheMix, p_b, hqev0]; norm_num
    have hhor1 : emaCollapseHorizon (1 / 2) (β_w * (4 / 3)) (Real.log (8 / 3)) = 1 := by
      unfold emaCollapseHorizon
      have h4 : (4 : ℝ) = (2 : ℝ) ^ (2 : ℕ) := by norm_num
      have hlog4 : β_w = 2 * Real.log 2 := by
        dsimp only [β_w]; rw [h4, Real.log_pow]; push_cast; ring
      have hC_pos : 0 < β_w * (4 / 3) := by positivity
      have hlog83_pos : 0 < Real.log (8 / 3) := Real.log_pos (by norm_num)
      have hlog_half_neg : Real.log (1 / 2 : ℝ) < 0 := Real.log_neg (by norm_num) (by norm_num)
      have hhi : Real.log (8 / 3) < β_w * (4 / 3) := by
        rw [hlog4]
        have h3 : 3 * Real.log (8 / 3) < 8 * Real.log 2 := by
          have hl : 3 * Real.log (8 / 3) = Real.log ((8 / 3 : ℝ) ^ (3 : ℕ)) := by
            rw [Real.log_pow]; push_cast; ring
          have hr : 8 * Real.log 2 = Real.log ((2 : ℝ) ^ (8 : ℕ)) := by
            rw [Real.log_pow]; push_cast; ring
          rw [hl, hr]
          exact Real.log_lt_log (by norm_num) (by norm_num)
        linarith
      have hlo : (1 / 2 : ℝ) * (β_w * (4 / 3)) < Real.log (8 / 3) := by
        rw [hlog4]
        have h3 : 4 * Real.log 2 < 3 * Real.log (8 / 3) := by
          have hl : 4 * Real.log 2 = Real.log ((2 : ℝ) ^ (4 : ℕ)) := by
            rw [Real.log_pow]; push_cast; ring
          have hr : 3 * Real.log (8 / 3) = Real.log ((8 / 3 : ℝ) ^ (3 : ℕ)) := by
            rw [Real.log_pow]; push_cast; ring
          rw [hl, hr]
          exact Real.log_lt_log (by norm_num) (by norm_num)
        linarith
      have hrat_lt1 : Real.log (8 / 3) / (β_w * (4 / 3)) < 1 := (div_lt_one hC_pos).mpr hhi
      have hrat_gt_half : (1 / 2 : ℝ) < Real.log (8 / 3) / (β_w * (4 / 3)) :=
        (lt_div_iff₀ hC_pos).mpr hlo
      have hlog_rat_neg : Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) < 0 :=
        Real.log_neg (div_pos hlog83_pos hC_pos) hrat_lt1
      have hlog_rat_gt : Real.log (1 / 2 : ℝ) < Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) :=
        Real.log_lt_log (by norm_num) hrat_gt_half
      have hq_pos : 0 < Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) / Real.log (1 / 2 : ℝ) :=
        div_pos_of_neg_of_neg hlog_rat_neg hlog_half_neg
      have hq_lt1 : Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) / Real.log (1 / 2 : ℝ) < 1 := by
        rw [div_lt_one_of_neg hlog_half_neg]; exact hlog_rat_gt
      have hmax_eq : max 0 (Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) / Real.log (1 / 2 : ℝ)) =
          Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) / Real.log (1 / 2 : ℝ) := max_eq_right hq_pos.le
      rw [hmax_eq]
      have hfl : Nat.floor (Real.log (Real.log (8 / 3) / (β_w * (4 / 3))) / Real.log (1 / 2 : ℝ)) = 0 :=
        Nat.floor_eq_zero.mpr hq_lt1
      rw [hfl]
    have hA_w := thm3_partA_ema_collapse p_b (1 / 2) β_w u_A u_emb d_seq 0 hpb
      (by norm_num) (by norm_num) hβ_pos huA_unit
      (fun _ => by simp [d_seq, u_A, dotProduct, Fin.sum_univ_two])
      (fun _ => by simp [p_b, d_seq, u_emb, dotProduct, Fin.sum_univ_two]; norm_num)
    have hΔ43 : dotProduct u_A (u_emb 0) - ∑ v : Fin 2, p_b v * dotProduct u_A (u_emb v) = 4 / 3 := by
      simp [p_b, u_A, u_emb, dotProduct, Fin.sum_univ_two]; norm_num
    have hmind_gain : Real.log (geomContextProb p_b β_w u_A u_emb 0) - Real.log (p_b 0) =
        Real.log (8 / 3) := by
      rw [hpmind0]
      simp only [p_b, Matrix.cons_val_zero]
      rw [← Real.log_div (by norm_num) (by norm_num)]
      norm_num
    have hdom_all1 : ∀ L : ℕ, 1 ≤ L →
        Real.log (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0) <
          Real.log (geomContextProb p_b β_w u_A u_emb 0) := by
      intro L hL
      have hlt := hA_w.2.2.2.2 (by rw [hΔ43]; norm_num) (Real.log (8 / 3))
        (Real.log_pos (by norm_num)) L (by rw [hΔ43, hhor1]; exact hL)
      linarith
    have hepi_osc : ∀ L : ℕ,
        let s_r := epiRecall u_A (episodicOrthoStore (1 / 2) u_A d_seq L)
        Tendsto (fun τ => (twoOscAmpQuat 1 1 (geomContextProb p_b β_w s_r u_emb 0)
          (geomContextProb p_b β_w s_r u_emb 1) τ).re) atTop (nhds 1) := fun L => by
      dsimp only
      rw [hrec_all L]
      have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1)
        (g1 := geomContextProb p_b β_w u_A u_emb 0) (g2 := geomContextProb p_b β_w u_A u_emb 1)
        one_pos one_pos
      exact (hlim.1 (by rw [hpmind0, hpmind1]; norm_num)).1
    have hcache_osc : Tendsto (fun τ => (twoOscAmpQuat 1 1 (cacheMix p_b q_ev (1 / 5) 0)
        (cacheMix p_b q_ev (1 / 5) 1) τ).imI) atTop (nhds 1) := by
      have hlt : cacheMix p_b q_ev (1 / 5) 0 < cacheMix p_b q_ev (1 / 5) 1 := by
        rw [hcache0]
        unfold cacheMix
        have hq1_nn : 0 ≤ q_ev 1 := hqev_dist.1 1
        simp only [p_b, Matrix.cons_val_one, Matrix.cons_val_zero]
        nlinarith
      exact ((twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1)
        (g1 := cacheMix p_b q_ev (1 / 5) 0) (g2 := cacheMix p_b q_ev (1 / 5) 1)
        one_pos one_pos).2 hlt).2
    have hema_osc2 : ∀ L : ℕ, 2 ≤ L →
        Tendsto (fun τ => (twoOscAmpQuat 1 1
          (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0)
          (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 1) τ).imI)
          atTop (nhds 1) := by
      intro L hL
      have hlt : geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0 <
          geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 1 := by
        rw [geomContextProb_lt_iff_w21 hpb, hsL L]
        have hdot_diff : dotProduct ![(1 / 2 : ℝ) ^ L, 1 - (1 / 2 : ℝ) ^ L] (u_emb 0) -
            dotProduct ![(1 / 2 : ℝ) ^ L, 1 - (1 / 2 : ℝ) ^ L] (u_emb 1) =
            3 * (1 / 2 : ℝ) ^ L - 1 := by
          simp [u_emb, dotProduct, Fin.sum_univ_two]; ring
        rw [hdot_diff]
        have hpow : (1 / 2 : ℝ) ^ L ≤ (1 / 2 : ℝ) ^ 2 :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) hL
        have hneg : β_w * (3 * (1 / 2 : ℝ) ^ L - 1) < 0 :=
          mul_neg_of_pos_of_neg hβ_pos (by linarith)
        have hlog2 : 0 < Real.log (p_b 1 / p_b 0) := by
          simp only [p_b, Matrix.cons_val_zero, Matrix.cons_val_one]
          exact Real.log_pos (by norm_num)
        linarith
      exact ((twoOscAmpQuat_tendsto_limits_w21 (r1 := 1) (r2 := 1)
        (g1 := geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0)
        (g2 := geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 1)
        one_pos one_pos).2 hlt).2
    exact ⟨hnondeg, hstore1, hstore1_ne, hrec_all, hiter1_ne, hiter_proj_all,
      hqpre0, hqev0, hpmind0, hpema1, hcache0,
      by rw [hcache0]; norm_num [p_b], by rw [hpema1]; norm_num [p_b],
      by rw [hpema1, hpmind0]; norm_num, hhor1, hdom_all1, hepi_osc, hcache_osc, hema_osc2⟩

/-- **THEOREM 3 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `geomContextEnergy`, `outerProbeEnergy`, `quatBondEnergy`, `twoOscMotherEnergy`):**
Non-Local Distractor-Separated Episodic Return (Distractor-Writing Orthogonal Store) vs.
Exponential EMA Collapse & Token-ID Unigram Cache Eviction Penalty on `S³ ⊂ ℍ`. -/
theorem episodic_return_vs_ema_and_cache_separation :
    -- (a) Exponential EMA log-likelihood gain collapse across intervening distractors
    (∀ {V D : ℕ} (p_base : Fin V → ℝ) (γ β : ℝ) (u_A : Fin D → ℝ)
        (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ) (w_star : Fin V),
      IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β →
      dotProduct u_A u_A = 1 →
      (∀ t : ℕ, dotProduct (d t) u_A = 0) →
      (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
      let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
      let Δ_align := dotProduct u_A (u w_star) - E_A
      (∀ L : ℕ, dotProduct (docEmaState γ u_A d L) u_A = γ ^ L) ∧
      Tendsto (fun L : ℕ => dotProduct (docEmaState γ u_A d L) u_A) atTop (nhds 0) ∧
      (∀ L : ℕ,
        Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
          Real.log (p_base w_star) ≤ β * Δ_align * γ ^ L) ∧
      (∀ M_u : ℝ, (∀ v : Fin V, |dotProduct u_A (u v)| ≤ M_u) →
        ∀ L : ℕ,
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) ≤ 2 * β * M_u * γ ^ L) ∧
      (0 < Δ_align → ∀ ε : ℝ, 0 < ε →
        ∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) ε ≤ L →
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) -
            Real.log (p_base w_star) < ε)) ∧
    -- (b) Token-ID unigram cache penalty floor & pre-/post-eviction finite-window cache law
    ((∀ {V : ℕ} (p_base q_cache : Fin V → ℝ) (lam : ℝ) (w_star : Fin V),
        IsPosProbDist p_base → 0 < lam → lam < 1 → q_cache w_star = 0 →
        cacheMix p_base q_cache lam w_star = (1 - lam) * p_base w_star ∧
        Real.log (cacheMix p_base q_cache lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
        Real.log (1 - lam) < 0 ∧
        |Real.log (1 - lam)| = -Real.log (1 - lam)) ∧
     (∀ {V : ℕ} (p_base : Fin V → ℝ) (targets distractors : List (Fin V))
          (W : ℕ) (lam : ℝ) (w_star : Fin V),
        IsPosProbDist p_base → 0 < lam → lam < 1 →
        w_star ∈ targets →
        0 < W → W ≤ distractors.length → (∀ x ∈ distractors, x ≠ w_star) →
        let q_pre := windowUnigramDist targets targets.length
        let q_win := windowUnigramDist (targets ++ distractors) W
        IsProbDist q_pre ∧
        0 < q_pre w_star ∧
        IsProbDist q_win ∧
        q_win w_star = 0 ∧
        Real.log (cacheMix p_base q_win lam w_star) - Real.log (p_base w_star) = Real.log (1 - lam) ∧
        Real.log (cacheMix p_base q_win lam w_star) < Real.log (p_base w_star))) ∧
    -- (c) Distractor-writing orthogonal episodic store dominance + direct loheRHS couplings + concrete witness
    ((∀ {V D d_in : ℕ} (p_base : Fin V → ℝ) (γ β lam : ℝ) (u_A : Fin D → ℝ) (h_in : Fin d_in → ℝ)
          (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ)
          (Q : ℕ → Matrix (Fin d_in) (Fin d_in) ℝ) (w_star : Fin V),
        IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β → 0 < lam → lam < 1 →
        dotProduct u_A u_A = 1 →
        (∀ t : ℕ, dotProduct (d t) u_A = 0) →
        (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ ∑ v : Fin V, p_base v * dotProduct (d t) (u v)) →
        (∀ v : Fin V, dotProduct u_A (u v) ≤ dotProduct u_A (u w_star)) →
        (∃ v₀ : Fin V, dotProduct u_A (u v₀) < dotProduct u_A (u w_star)) →
        let z₀ := concatVec u_A h_in
        let E_A := ∑ v : Fin V, p_base v * dotProduct u_A (u v)
        let Δ_align := dotProduct u_A (u w_star) - E_A
        let Δ_mind := Real.log (geomContextProb p_base β u_A u w_star) - Real.log (p_base w_star)
        0 < Δ_align ∧
        0 < Δ_mind ∧
        (docEmaState γ u_A d 0 = u_A ∧
         epiRecall u_A (episodicOrthoStore γ u_A d 0) = u_A ∧
         episodicOrthoStore γ u_A d 1 = u_A + (1 - γ) • orthoProjCompl u_A (d 0) ∧
         outerProj ((commitBlockOp (d_out := D) (Q 0)).mulVec z₀) = u_A) ∧
        (∀ L : ℕ,
          let s_epi := episodicOrthoStore γ u_A d L
          let z_L := iterBlockOp (d_out := D) Q L z₀
          dotProduct s_epi u_A = 1 ∧
          orthoProjCompl u_A s_epi = docEmaState γ 0 (fun t => orthoProjCompl u_A (d t)) L ∧
          epiRecall u_A s_epi = u_A ∧
          outerProj z_L = u_A ∧
          (∀ p_out : Fin D → ℝ, outerProbeEnergy p_out z_L = -dotProduct p_out u_A) ∧
          geomContextProb p_base β (epiRecall u_A s_epi) u = geomContextProb p_base β u_A u ∧
          Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) - Real.log (p_base w_star) = Δ_mind ∧
          (∀ q_cache : Fin V → ℝ, q_cache w_star = 0 →
            Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) -
              Real.log (cacheMix p_base q_cache lam w_star) = Δ_mind + |Real.log (1 - lam)| ∧
            |Real.log (1 - lam)| <
              Real.log (geomContextProb p_base β (epiRecall u_A s_epi) u w_star) -
                Real.log (cacheMix p_base q_cache lam w_star))) ∧
        (∀ L : ℕ, emaCollapseHorizon γ (β * Δ_align) Δ_mind ≤ L →
          Real.log (geomContextProb p_base β (docEmaState γ u_A d L) u w_star) <
            Real.log (geomContextProb p_base β (epiRecall u_A (episodicOrthoStore γ u_A d L)) u w_star))) ∧
     (∀ (q_A q₀ : ℍ) (γ : ℝ) (d : ℕ → Fin 4 → ℝ),
        ‖q_A‖ = 1 → ‖q₀‖ = 1 → 0 < γ → γ < 1 → (∀ t : ℕ, dotProduct (d t) (quatCoords q_A) = 0) →
        let u_A := quatCoords q_A
        (∀ L : ℕ,
          let D_epi := vecToQuat (epiRecall u_A (episodicOrthoStore γ u_A d L))
          let D_ema := vecToQuat (docEmaState γ u_A d L)
          let q_epi := loheDriveCurve q₀ D_epi
          D_epi = q_A ∧
          (∀ t : ℝ, ‖q_epi t‖ = 1) ∧
          (∀ t : ℝ, HasDerivAt q_epi (loheRHS (q_epi t) (-D_epi)) t) ∧
          (∀ t : ℝ, HasDerivAt (fun τ => quatBondEnergy (q_epi τ) D_epi)
            (-(‖loheRHS (q_epi t) (-D_epi)‖ ^ 2)) t) ∧
          (-1 < inner ℝ q₀ q_A →
            Tendsto q_epi atTop (nhds q_A) ∧
            Tendsto (fun t => quatBondEnergy (q_epi t) q_A) atTop (nhds (-1))) ∧
          quatBondEnergy D_epi q_A = -1 ∧
          quatBondEnergy D_ema q_A = -(γ ^ L) ∧
          (D_ema ≠ 0 →
            let u_ema := (1 / ‖D_ema‖) • D_ema
            let q_ema := loheDriveCurve q₀ D_ema
            (∀ t : ℝ, ‖q_ema t‖ = 1) ∧
            (∀ t : ℝ, HasDerivAt q_ema (loheRHS (q_ema t) (-D_ema)) t) ∧
            inner ℝ u_ema q_A = γ ^ L / ‖D_ema‖ ∧
            (-1 < inner ℝ q₀ u_ema → Tendsto q_ema atTop (nhds u_ema)))) ∧
        Tendsto (fun L : ℕ => quatBondEnergy (vecToQuat (docEmaState γ u_A d L)) q_A) atTop (nhds 0) ∧
        (∀ c_d : ℝ, 0 < c_d → (∀ L : ℕ, c_d ≤ ‖vecToQuat (docEmaState γ u_A d L)‖) →
          Tendsto (fun L : ℕ =>
            inner ℝ ((1 / ‖vecToQuat (docEmaState γ u_A d L)‖) • vecToQuat (docEmaState γ u_A d L)) q_A)
            atTop (nhds 0))) ∧
     (∀ {V D : ℕ} (p_base : Fin V → ℝ) (γ β lam : ℝ) (u_A : Fin D → ℝ)
          (u : Fin V → Fin D → ℝ) (d : ℕ → Fin D → ℝ) (w_star w_r : Fin V),
        IsPosProbDist p_base → 0 < γ → γ < 1 → 0 < β → 0 < lam → lam < 1 →
        dotProduct u_A u_A = 1 →
        p_base w_star < p_base w_r →
        geomContextProb p_base β u_A u w_r < geomContextProb p_base β u_A u w_star →
        (∀ t : ℕ, dotProduct (d t) (u w_star) ≤ dotProduct (d t) (u w_r)) →
        let Δ_pair := dotProduct u_A (u w_star) - dotProduct u_A (u w_r)
        let L_flip := emaCollapseHorizon γ (β * Δ_pair) (Real.log (p_base w_r / p_base w_star))
        0 < Δ_pair ∧
        0 < Real.log (p_base w_r / p_base w_star) ∧
        (∀ L : ℕ,
          let s_r := epiRecall u_A (episodicOrthoStore γ u_A d L)
          let g1 := geomContextProb p_base β s_r u w_star
          let g2 := geomContextProb p_base β s_r u w_r
          let q := twoOscAmpQuat 1 1 g1 g2
          (∀ τ : ℝ, ‖q τ‖ = 1) ∧
          (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
          (∀ τ : ℝ, HasDerivAt (fun t => twoOscMotherEnergy g1 g2 (q t))
            (-(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2)) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q τ).imI ^ 2 < (q τ).re ^ 2) ∧
          Tendsto (fun τ => (q τ).re) atTop (nhds 1)) ∧
        (∀ q_cache : Fin V → ℝ, IsProbDist q_cache → q_cache w_star = 0 →
          let g1 := cacheMix p_base q_cache lam w_star
          let g2 := cacheMix p_base q_cache lam w_r
          let q := twoOscAmpQuat 1 1 g1 g2
          (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
          Tendsto (fun τ => (q τ).imI) atTop (nhds 1)) ∧
        (∀ L : ℕ, L_flip ≤ L →
          let g1 := geomContextProb p_base β (docEmaState γ u_A d L) u w_star
          let g2 := geomContextProb p_base β (docEmaState γ u_A d L) u w_r
          let q := twoOscAmpQuat 1 1 g1 g2
          (∀ τ : ℝ, HasDerivAt q (loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))) τ) ∧
          (∀ τ : ℝ, -(‖loheRHS (q τ) (-diagDriveQuat ![g1, g2, 0, 0] (q τ))‖ ^ 2) < 0) ∧
          (∀ τ : ℝ, 0 < τ → (q τ).re ^ 2 < (q τ).imI ^ 2) ∧
          Tendsto (fun τ => (q τ).imI) atTop (nhds 1))) ∧
     (let p_b : Fin 2 → ℝ := ![1 / 3, 2 / 3]
      let u_A : Fin 2 → ℝ := ![1, 0]
      let u_emb : Fin 2 → Fin 2 → ℝ := ![ ![1, 0], ![-1, 1] ]
      let d_seq : ℕ → Fin 2 → ℝ := fun _ => ![0, 1]
      let h_in_w : Fin 1 → ℝ := ![1]
      let Q_w : ℕ → Matrix (Fin 1) (Fin 1) ℝ := fun _ => !![(-1 : ℝ)]
      let targets : List (Fin 2) := [0]
      let distractors : List (Fin 2) := [1, 1]
      let q_pre := windowUnigramDist targets targets.length
      let q_ev := windowUnigramDist (targets ++ distractors) 2
      let β_w := Real.log 4
      dotProduct (d_seq 0) (u_emb 1) = 1 ∧
      episodicOrthoStore (1 / 2) u_A d_seq 1 = ![1, 1 / 2] ∧
      episodicOrthoStore (1 / 2) u_A d_seq 1 ≠ u_A ∧
      (∀ L : ℕ, epiRecall u_A (episodicOrthoStore (1 / 2) u_A d_seq L) = u_A) ∧
      iterBlockOp (d_out := 2) Q_w 1 (concatVec u_A h_in_w) ≠ concatVec u_A h_in_w ∧
      (∀ L : ℕ, outerProj (iterBlockOp (d_out := 2) Q_w L (concatVec u_A h_in_w)) = u_A) ∧
      q_pre 0 = 1 ∧
      q_ev 0 = 0 ∧
      geomContextProb p_b β_w u_A u_emb 0 = 8 / 9 ∧
      geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 = 1 / 2 ∧
      cacheMix p_b q_ev (1 / 5) 0 = 4 / 15 ∧
      cacheMix p_b q_ev (1 / 5) 0 < p_b 0 ∧
      p_b 0 < geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 ∧
      geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq 1) u_emb 0 <
        geomContextProb p_b β_w u_A u_emb 0 ∧
      emaCollapseHorizon (1 / 2) (β_w * (4 / 3)) (Real.log (8 / 3)) = 1 ∧
      (∀ L : ℕ, 1 ≤ L →
        Real.log (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0) <
          Real.log (geomContextProb p_b β_w u_A u_emb 0)) ∧
      (∀ L : ℕ,
        let s_r := epiRecall u_A (episodicOrthoStore (1 / 2) u_A d_seq L)
        Tendsto (fun τ => (twoOscAmpQuat 1 1 (geomContextProb p_b β_w s_r u_emb 0)
          (geomContextProb p_b β_w s_r u_emb 1) τ).re) atTop (nhds 1)) ∧
      Tendsto (fun τ => (twoOscAmpQuat 1 1 (cacheMix p_b q_ev (1 / 5) 0)
        (cacheMix p_b q_ev (1 / 5) 1) τ).imI) atTop (nhds 1) ∧
      (∀ L : ℕ, 2 ≤ L →
        Tendsto (fun τ => (twoOscAmpQuat 1 1
          (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 0)
          (geomContextProb p_b β_w (docEmaState (1 / 2) u_A d_seq L) u_emb 1) τ).imI)
          atTop (nhds 1)))) :=
  ⟨thm3_partA_ema_collapse, thm3_partB_cache_penalty, thm3_partC_episodic_return_dominance⟩

end EpisodicReturnVsEMAAndCache

/-! ============================================================================
    SECTION 4 — THEOREM 4: TAUTOLOGICAL LIT-ONLY NORMALIZATION DEGENERACY VS.
    NON-TAUTOLOGICAL ALL-OSCILLATOR RUNNER-UP CONTRAST & K-BATH-SIZE INVARIANCE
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

/-- Scale-invariant runner-up contrast `(a₁ - a₂) / a₁` (well-defined on `a₁ > 0`; returns `0` as a
placeholder when `a₁ = 0`). -/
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
`runnerUpContrast` along `twoOscAmpQuat r1 r2 c₁ c₂` (`Δ = c₁ - c₂ > 0`) to reach `c_min ∈ (0, 1)`
(strictly positive iff `(1 - c_min) * r1 < r2`, i.e., initial contrast at `τ = 0` is strictly below `c_min`). -/
noncomputable def contrastHaltTime (r1 r2 c_min Δ : ℝ) : ℝ :=
  Real.log ((r2 / r1) / (1 - c_min)) / Δ

/-- Runner-up contrast of `twoOscAmpQuat r1 r2 c₁ c₂ τ` embedded in a static fixed-floor quiet bath
whose maximum bath oscillator amplitude is `B` across all `τ : ℝ`. -/
noncomputable def staticBathContrast (r1 r2 c₁ c₂ B τ : ℝ) : ℝ :=
  runnerUpContrast (twoOscAmpQuat r1 r2 c₁ c₂ τ).re (max (twoOscAmpQuat r1 r2 c₁ c₂ τ).imI B)

/-- Exact closed-form time `log ((r2 / r1)^2 / (((1 - c_min) / B)^2 - 1)) / (2 * Δ)` at which
`1 - B / (twoOscAmpQuat r1 r2 c₁ c₂ τ).re` reaches `c_min` under a static bath floor `0 < B < 1 - c_min`. -/
noncomputable def staticFloorReachTime (r1 r2 B c_min Δ : ℝ) : ℝ :=
  Real.log ((r2 / r1) ^ 2 / (((1 - c_min) / B) ^ 2 - 1)) / (2 * Δ)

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

private lemma appendQuietBath_two_runnerUpAmp_eq_max {K : ℕ} (a1 a2 B : ℝ)
    (b : Fin (K + 1) → ℝ) (k₀ : Fin (K + 1)) (hbk₀ : b k₀ = B) (hb_le : ∀ k : Fin (K + 1), b k ≤ B) :
    runnerUpAmp (appendQuietBath ![a1, a2] b) (liftTopIdx (M := 0) (K := K + 1) 0) = max a2 B := by
  unfold runnerUpAmp
  apply le_antisymm
  · rw [Finset.sup'_le_iff]
    intro idx hidx
    have hne : idx ≠ liftTopIdx (M := 0) (K := K + 1) 0 := (Finset.mem_erase.mp hidx).1
    unfold appendQuietBath
    split_ifs with hlt
    · have hidx1 : (⟨idx.val, hlt⟩ : Fin 2) = 1 := by
        have hv : idx.val ≠ 0 := fun hz => hne (Fin.ext (by simp [liftTopIdx, hz]))
        apply Fin.ext
        change idx.val = 1
        omega
      rw [hidx1]; exact le_max_left _ _
    · exact (hb_le ⟨idx.val - 2, by omega⟩).trans (le_max_right _ _)
  · refine max_le ?_ ?_
    · let idx1 : Fin (0 + (K + 1) + 2) := ⟨1, by omega⟩
      have hmem1 : idx1 ∈ Finset.univ.erase (liftTopIdx (M := 0) (K := K + 1) 0) :=
        Finset.mem_erase.mpr ⟨fun h => by have := congrArg (Fin.val (n := 0 + (K + 1) + 2)) h; simp [idx1, liftTopIdx] at this,
          Finset.mem_univ _⟩
      have hval1 : appendQuietBath ![a1, a2] b idx1 = a2 := by simp [appendQuietBath, idx1]
      rw [← hval1]; exact Finset.le_sup' _ hmem1
    · let idxB : Fin (0 + (K + 1) + 2) := ⟨2 + k₀.val, by omega⟩
      have hmemB : idxB ∈ Finset.univ.erase (liftTopIdx (M := 0) (K := K + 1) 0) :=
        Finset.mem_erase.mpr ⟨fun h => by have := congrArg (Fin.val (n := 0 + (K + 1) + 2)) h; simp [idxB, liftTopIdx] at this,
          Finset.mem_univ _⟩
      have hvalB : appendQuietBath ![a1, a2] b idxB = B := by
        have hge : ¬ (2 + k₀.val < 2) := by omega
        have hsub : 2 + k₀.val - 2 = k₀.val := by omega
        simp [appendQuietBath, idxB, hge, hsub, hbk₀]
      rw [← hvalB]; exact Finset.le_sup' _ hmemB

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
      (∀ n : ℕ, 0 < totalDomFrac (oneLitBath A q n) 0 ∧
        totalDomFrac (oneLitBath A q n) 0 = A ^ 2 / (A ^ 2 + (n : ℝ) * q ^ 2)) ∧
      Tendsto (fun n : ℕ => totalDomFrac (oneLitBath A q n) 0) atTop (nhds 0)) ∧
    (∀ {N : ℕ} (θ : ℝ) (a : Fin N → ℝ) (i_top : Fin N),
      0 < a i_top → θ ≤ a i_top → (∀ j : Fin N, j ≠ i_top → a j < θ) →
      Finset.univ.filter (fun j : Fin N => θ ≤ a j) = {i_top} ∧
      litDomFrac θ a i_top = 1 ∧
      (0 ≤ θ → θ < a i_top →
        ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top)
          (ThermalReading.floorRead θ a) = 1)) := by
  refine ⟨fun a i_top => totalDomFrac_eq_thermalShare a i_top, fun A q hA hq => ?_,
    fun {N} θ a i_top htop hge hlt => ?_⟩
  · refine ⟨fun n => ?_, ?_⟩
    · rw [oneLitBath_totalDomFrac A q n]
      exact ⟨div_pos (sq_pos_of_pos hA) (by positivity), rfl⟩
    · have ht := ThermalReading.share_bound_tendsto_zero (sq_nonneg A) (sq_pos_of_pos hq)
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
    -- (b3) Exact K-bath-size quiet-bath invariance on nonnegative arrays with argmax i_top
    (∀ {M K : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (b : Fin K → ℝ),
      (∀ i : Fin (M + 2), 0 ≤ a i) → 0 < a i_top → (∀ j : Fin (M + 2), a j ≤ a i_top) →
      (∀ k : Fin K, 0 ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
      0 ≤ arrayRunnerUpContrast a i_top ∧
      arrayRunnerUpContrast a i_top ≤ 1 ∧
      appendQuietBath a b (liftTopIdx i_top) = a i_top ∧
      runnerUpAmp (appendQuietBath a b) (liftTopIdx i_top) = runnerUpAmp a i_top ∧
      arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top) ∧
    -- (b4) K-bath-size invariance vs. totalDomFrac collapse (with explicit constant-floor witness)
    (∀ {M : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (q : ℝ),
      (∀ i : Fin (M + 2), 0 ≤ a i) → 0 < a i_top → (∀ j : Fin (M + 2), a j ≤ a i_top) →
      0 < q → q ≤ runnerUpAmp a i_top →
      0 ≤ arrayRunnerUpContrast a i_top ∧
      arrayRunnerUpContrast a i_top ≤ 1 ∧
      (∀ K : ℕ,
        let b_const : Fin K → ℝ := fun _ => q
        arrayRunnerUpContrast (appendQuietBath a b_const) (liftTopIdx i_top) =
          arrayRunnerUpContrast a i_top ∧
        0 < totalDomFrac (appendQuietBath a b_const) (liftTopIdx i_top) ∧
        totalDomFrac (appendQuietBath a b_const) (liftTopIdx i_top) ≤
          a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) ∧
      (∀ (K : ℕ) (b : Fin K → ℝ), (∀ k : Fin K, q ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
        arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top ∧
        totalDomFrac (appendQuietBath a b) (liftTopIdx i_top) ≤
          a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) ∧
      Tendsto (fun K : ℕ => a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) atTop (nhds 0)) := by
  have hb1 : ∀ (a₁ a₂ : ℝ), 0 < a₁ → 0 ≤ a₂ → a₂ ≤ a₁ →
      0 ≤ runnerUpContrast a₁ a₂ ∧
      runnerUpContrast a₁ a₂ ≤ 1 ∧
      (runnerUpContrast a₁ a₂ = 0 ↔ a₂ = a₁) ∧
      (runnerUpContrast a₁ a₂ = 1 ↔ a₂ = 0) ∧
      (∀ a₂' : ℝ, a₂ < a₂' → runnerUpContrast a₁ a₂' < runnerUpContrast a₁ a₂) := by
    intro a₁ a₂ ha₁ ha₂ hle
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
  refine ⟨hb1, ?_, ?_, ?_⟩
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
  · intro M K a i_top b ha_nn htop hmax hb
    have hru_nn : 0 ≤ runnerUpAmp a i_top := by
      rcases erase_univ_nonempty_of_add_two i_top with ⟨j, hj⟩
      exact (ha_nn j).trans (Finset.le_sup' a hj)
    have hru_le : runnerUpAmp a i_top ≤ a i_top := by
      unfold runnerUpAmp
      exact Finset.sup'_le _ _ fun j _ => hmax j
    have hbd := hb1 (a i_top) (runnerUpAmp a i_top) htop hru_nn hru_le
    have htop_eq : appendQuietBath a b (liftTopIdx i_top) = a i_top := by
      simp [appendQuietBath, liftTopIdx, i_top.isLt]
    have hru := appendQuietBath_runnerUpAmp_eq a i_top b (fun k => (hb k).2)
    exact ⟨hbd.1, hbd.2.1, htop_eq, hru, by unfold arrayRunnerUpContrast; rw [htop_eq, hru]⟩
  · intro M a i_top q ha_nn htop hmax hq hq_le
    have hru_nn : 0 ≤ runnerUpAmp a i_top := by
      rcases erase_univ_nonempty_of_add_two i_top with ⟨j, hj⟩
      exact (ha_nn j).trans (Finset.le_sup' a hj)
    have hru_le : runnerUpAmp a i_top ≤ a i_top := by
      unfold runnerUpAmp
      exact Finset.sup'_le _ _ fun j _ => hmax j
    have hbd := hb1 (a i_top) (runnerUpAmp a i_top) htop hru_nn hru_le
    have hgen : ∀ (K : ℕ) (b : Fin K → ℝ), (∀ k : Fin K, q ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
        arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top ∧
        totalDomFrac (appendQuietBath a b) (liftTopIdx i_top) ≤
          a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2) := by
      intro K b hb
      have htop_eq : appendQuietBath a b (liftTopIdx i_top) = a i_top := by
        simp [appendQuietBath, liftTopIdx, i_top.isLt]
      have hru := appendQuietBath_runnerUpAmp_eq a i_top b (fun k => (hb k).2)
      exact ⟨by unfold arrayRunnerUpContrast; rw [htop_eq, hru],
        appendQuietBath_totalDomFrac_le a i_top b hq (fun k => (hb k).1)⟩
    refine ⟨hbd.1, hbd.2.1, fun K => ?_, hgen,
      ThermalReading.share_bound_tendsto_zero (sq_nonneg _) (sq_pos_of_pos hq)⟩
    dsimp only
    have hg := hgen K (fun _ => q) (fun _ => ⟨le_rfl, hq_le⟩)
    have hpos_dom : 0 < totalDomFrac (appendQuietBath a (fun _ : Fin K => q)) (liftTopIdx i_top) := by
      unfold totalDomFrac
      have htop_eq : appendQuietBath a (fun _ : Fin K => q) (liftTopIdx i_top) = a i_top := by
        simp [appendQuietBath, liftTopIdx, i_top.isLt]
      rw [htop_eq]
      have hsum_pos : 0 < ∑ idx : Fin (M + K + 2), appendQuietBath a (fun _ : Fin K => q) idx ^ 2 := by
        have hle : a i_top ^ 2 ≤ ∑ idx : Fin (M + K + 2),
            appendQuietBath a (fun _ : Fin K => q) idx ^ 2 := by
          rw [← htop_eq]
          exact Finset.single_le_sum (fun idx _ => sq_nonneg _) (Finset.mem_univ (liftTopIdx i_top))
        exact lt_of_lt_of_le (sq_pos_of_pos htop) hle
      exact div_pos (sq_pos_of_pos htop) hsum_pos
    exact ⟨hg.1, hpos_dom, hg.2⟩

private lemma twoOscAmpQuat_re_inv_sqrt_w21 {r1 r2 c₁ c₂ : ℝ} (hr1 : 0 < r1) (τ : ℝ) :
    (twoOscAmpQuat r1 r2 c₁ c₂ τ).re =
      1 / Real.sqrt (1 + (r2 / r1) ^ 2 * Real.exp (-(2 * (c₁ - c₂) * τ))) := by
  simp only [twoOscAmpQuat, twoOscAmp1, twoOscAmpPartition]
  have hp : 0 < r1 * Real.exp (τ * c₁) := mul_pos hr1 (Real.exp_pos _)
  have he1 : Real.exp (τ * c₁) ^ 2 = Real.exp (2 * τ * c₁) := by
    rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
  have he2 : Real.exp (2 * τ * c₁) * Real.exp (-(2 * (c₁ - c₂) * τ)) = Real.exp (2 * τ * c₂) := by
    rw [← Real.exp_add]; congr 1; ring
  have hfac : r1 ^ 2 * Real.exp (2 * τ * c₁) + r2 ^ 2 * Real.exp (2 * τ * c₂) =
      (r1 * Real.exp (τ * c₁)) ^ 2 * (1 + (r2 / r1) ^ 2 * Real.exp (-(2 * (c₁ - c₂) * τ))) := by
    rw [mul_pow, he1, mul_add, mul_one]
    have hterm : r1 ^ 2 * Real.exp (2 * τ * c₁) * ((r2 / r1) ^ 2 * Real.exp (-(2 * (c₁ - c₂) * τ))) =
        r2 ^ 2 * Real.exp (2 * τ * c₂) := by
      rw [div_pow]
      have hr1sq : r1 ^ 2 ≠ 0 := pow_ne_zero 2 hr1.ne'
      calc r1 ^ 2 * Real.exp (2 * τ * c₁) * (r2 ^ 2 / r1 ^ 2 * Real.exp (-(2 * (c₁ - c₂) * τ)))
          = (r1 ^ 2 * (r2 ^ 2 / r1 ^ 2)) * (Real.exp (2 * τ * c₁) * Real.exp (-(2 * (c₁ - c₂) * τ))) := by ring
        _ = r2 ^ 2 * Real.exp (2 * τ * c₂) := by rw [mul_div_cancel₀ _ hr1sq, he2]
    rw [hterm]
  rw [hfac, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hp.le, ← div_div, div_self hp.ne']

private lemma thm4_partC_static_bath {r1 r2 c₁ c₂ : ℝ} (hr1 : 0 < r1) (hr2 : 0 < r2) (hlt : c₂ < c₁)
    {c_min B : ℝ} (hc0 : 0 < c_min) (hc1 : c_min < 1) (hB0 : 0 < B) :
    let Δ := c₁ - c₂
    let q := twoOscAmpQuat r1 r2 c₁ c₂
    let τ_halt := contrastHaltTime r1 r2 c_min Δ
    -- Exact bridge from appendQuietBath with max B to staticBathContrast
    (∀ (K : ℕ) (τ : ℝ) (b : Fin (K + 1) → ℝ) (k₀ : Fin (K + 1)),
      b k₀ = B → (∀ k : Fin (K + 1), b k ≤ B) →
      arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
        (liftTopIdx (M := 0) (K := K + 1) 0) = staticBathContrast r1 r2 c₁ c₂ B τ) ∧
    -- Strict universal ceiling < 1 - B and asymptotic limit 1 - B
    (∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < 1 - B) ∧
    Tendsto (fun τ : ℝ => staticBathContrast r1 r2 c₁ c₂ B τ) atTop (nhds (1 - B)) ∧
    -- Exact non-halting obstruction when 1 - c_min ≤ B
    (1 - c_min ≤ B → ∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < c_min) ∧
    -- Exact closed-form halting time when B < 1 - c_min, equaling τ_halt iff B ≤ (1 - c_min) * (q τ_halt).re
    (B < 1 - c_min →
      let τ_static := max τ_halt (staticFloorReachTime r1 r2 B c_min Δ)
      (∀ τ : ℝ, c_min ≤ staticBathContrast r1 r2 c₁ c₂ B τ ↔ τ_static ≤ τ) ∧
      (τ_static = τ_halt ↔ B ≤ (1 - c_min) * (q τ_halt).re)) := by
  dsimp only
  set Δ := c₁ - c₂
  set q := twoOscAmpQuat r1 r2 c₁ c₂
  set τ_halt := contrastHaltTime r1 r2 c_min Δ
  have hΔ : 0 < Δ := sub_pos.mpr hlt
  have h1mc : 0 < 1 - c_min := by linarith
  have hcore := twoOscAmpQuat_core_w21 hr1 hr2 c₁ c₂
  have hlim := twoOscAmpQuat_tendsto_limits_w21 (r1 := r1) (r2 := r2) (g1 := c₁) (g2 := c₂) hr1 hr2 |>.1 hlt
  have hre_lt1 : ∀ τ : ℝ, (q τ).re < 1 := fun τ => by
    have hnorm := hcore.2.2.1 τ
    have hsq : ‖q τ‖ ^ 2 = 1 := by rw [hnorm]; norm_num
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_def] at hsq
    simp [q, twoOscAmpQuat] at hsq
    have him_pos : 0 < (q τ).imI := (hcore.2.2.2.2.2.2.1 τ).2
    have hre_pos : 0 < (q τ).re := (hcore.2.2.2.2.2.2.1 τ).1
    have him_sq : 0 < (q τ).imI ^ 2 := sq_pos_of_pos him_pos
    have hre_sq : (q τ).re ^ 2 < 1 := by
      change (twoOscAmp1 r1 r2 c₁ c₂ τ) ^ 2 < 1
      change 0 < (twoOscAmp2 r1 r2 c₁ c₂ τ) ^ 2 at him_sq
      nlinarith [him_sq]
    nlinarith
  have hbridge : ∀ (K : ℕ) (τ : ℝ) (b : Fin (K + 1) → ℝ) (k₀ : Fin (K + 1)),
      b k₀ = B → (∀ k : Fin (K + 1), b k ≤ B) →
      arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
        (liftTopIdx (M := 0) (K := K + 1) 0) = staticBathContrast r1 r2 c₁ c₂ B τ := by
    intro K τ b k₀ hbk₀ hble
    unfold arrayRunnerUpContrast staticBathContrast
    have htop : appendQuietBath ![(q τ).re, (q τ).imI] b (liftTopIdx (M := 0) (K := K + 1) 0) = (q τ).re := by
      simp [appendQuietBath, liftTopIdx]
    rw [htop, appendQuietBath_two_runnerUpAmp_eq_max (q τ).re (q τ).imI B b k₀ hbk₀ hble]
  have hceil : ∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < 1 - B := fun τ => by
    unfold staticBathContrast runnerUpContrast
    have hre_pos : 0 < (q τ).re := (hcore.2.2.2.2.2.2.1 τ).1
    rw [sub_div, div_self hre_pos.ne']
    have hB_lt : B < B / (q τ).re := (lt_div_iff₀ hre_pos).mpr (by nlinarith [hre_lt1 τ])
    have hle : B / (q τ).re ≤ max (q τ).imI B / (q τ).re :=
      div_le_div_of_nonneg_right (le_max_right _ _) hre_pos.le
    linarith
  have htend : Tendsto (fun τ : ℝ => staticBathContrast r1 r2 c₁ c₂ B τ) atTop (nhds (1 - B)) := by
    have hmax : Tendsto (fun τ : ℝ => max (q τ).imI B) atTop (nhds (max 0 B)) :=
      hlim.2.max tendsto_const_nhds
    rw [max_eq_right hB0.le] at hmax
    have hdiv := (hlim.1.sub hmax).div hlim.1 one_ne_zero
    rw [div_one] at hdiv
    exact hdiv
  have hnever : 1 - c_min ≤ B → ∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < c_min := fun hge τ =>
    lt_of_lt_of_le (hceil τ) (by linarith)
  have hreach : B < 1 - c_min →
      let τ_static := max τ_halt (staticFloorReachTime r1 r2 B c_min Δ)
      (∀ τ : ℝ, c_min ≤ staticBathContrast r1 r2 c₁ c₂ B τ ↔ τ_static ≤ τ) ∧
      (τ_static = τ_halt ↔ B ≤ (1 - c_min) * (q τ_halt).re) := by
    intro hB_lt
    dsimp only
    have hrat_gt1 : 1 < (1 - c_min) / B := (one_lt_div hB0).mpr hB_lt
    have hdenom_pos : 0 < ((1 - c_min) / B) ^ 2 - 1 := by nlinarith
    have hr21_pos : 0 < (r2 / r1) ^ 2 := sq_pos_of_pos (div_pos hr2 hr1)
    have hfloor_iff : ∀ τ : ℝ, c_min ≤ 1 - B / (q τ).re ↔ staticFloorReachTime r1 r2 B c_min Δ ≤ τ := by
      intro τ
      have hre_pos : 0 < (q τ).re := (hcore.2.2.2.2.2.2.1 τ).1
      have hre_eq := twoOscAmpQuat_re_inv_sqrt_w21 (r2 := r2) (c₁ := c₁) (c₂ := c₂) hr1 τ
      set E := (r2 / r1) ^ 2 * Real.exp (-(2 * Δ * τ))
      have hE_pos : 0 < E := mul_pos hr21_pos (Real.exp_pos _)
      have h1E_pos : 0 < 1 + E := by linarith
      have hsq_pos : 0 < Real.sqrt (1 + E) := Real.sqrt_pos.mpr h1E_pos
      have hstep1 : c_min ≤ 1 - B / (q τ).re ↔ B / (1 - c_min) ≤ (q τ).re := by
        constructor <;> intro h
        · have h1 : B / (q τ).re ≤ 1 - c_min := by linarith
          have h2 : B ≤ (1 - c_min) * (q τ).re := (div_le_iff₀ hre_pos).mp h1
          exact (div_le_iff₀ h1mc).mpr (by linarith)
        · have h1 : B ≤ (q τ).re * (1 - c_min) := (div_le_iff₀ h1mc).mp h
          have h2 : B / (q τ).re ≤ 1 - c_min := (div_le_iff₀ hre_pos).mpr (by linarith)
          linarith
      have hstep2 : B / (1 - c_min) ≤ (q τ).re ↔ Real.sqrt (1 + E) ≤ (1 - c_min) / B := by
        rw [hre_eq]
        rw [div_le_div_iff₀ h1mc hsq_pos, le_div_iff₀ hB0]
        constructor <;> intro h <;> linarith
      have hstep3 : Real.sqrt (1 + E) ≤ (1 - c_min) / B ↔ 1 + E ≤ ((1 - c_min) / B) ^ 2 := by
        constructor
        · intro h
          have hsq := pow_le_pow_left₀ hsq_pos.le h 2
          rwa [Real.sq_sqrt h1E_pos.le] at hsq
        · intro h
          have hsq := Real.sqrt_le_sqrt h
          rwa [Real.sqrt_sq (div_pos h1mc hB0).le] at hsq
      have hstep4 : 1 + E ≤ ((1 - c_min) / B) ^ 2 ↔
          (r2 / r1) ^ 2 / (((1 - c_min) / B) ^ 2 - 1) ≤ Real.exp (2 * Δ * τ) := by
        have hE_def : E = (r2 / r1) ^ 2 / Real.exp (2 * Δ * τ) := by
          dsimp only [E]; rw [Real.exp_neg, ← div_eq_mul_inv]
        rw [hE_def, div_le_iff₀ hdenom_pos]
        have hexp_pos : 0 < Real.exp (2 * Δ * τ) := Real.exp_pos _
        constructor
        · intro h
          have h1 : (r2 / r1) ^ 2 / Real.exp (2 * Δ * τ) ≤ ((1 - c_min) / B) ^ 2 - 1 := by linarith
          have h2 := (div_le_iff₀ hexp_pos).mp h1
          linarith
        · intro h
          have h1 : (r2 / r1) ^ 2 / Real.exp (2 * Δ * τ) ≤ ((1 - c_min) / B) ^ 2 - 1 :=
            (div_le_iff₀ hexp_pos).mpr (by linarith)
          linarith
      have hstep5 : (r2 / r1) ^ 2 / (((1 - c_min) / B) ^ 2 - 1) ≤ Real.exp (2 * Δ * τ) ↔
          staticFloorReachTime r1 r2 B c_min Δ ≤ τ := by
        unfold staticFloorReachTime
        rw [div_le_iff₀ (by positivity : 0 < 2 * Δ),
          Real.log_le_iff_le_exp (div_pos hr21_pos hdenom_pos),
          show τ * (2 * Δ) = 2 * Δ * τ by ring]
      exact hstep1.trans (hstep2.trans (hstep3.trans (hstep4.trans hstep5)))
    have hclosed : ∀ τ : ℝ, runnerUpContrast (q τ).re (q τ).imI =
        1 - (r2 / r1) * Real.exp (-Δ * τ) := fun τ => by
      unfold runnerUpContrast
      have hre_pos : 0 < (q τ).re := (hcore.2.2.2.2.2.2.1 τ).1
      rw [sub_div, div_self hre_pos.ne']
      congr 1
      simp only [q, twoOscAmpQuat, twoOscAmp1, twoOscAmp2]
      have hZpos : 0 < Real.sqrt (twoOscAmpPartition r1 r2 c₁ c₂ τ) :=
        Real.sqrt_pos.mpr (add_pos (mul_pos (sq_pos_of_pos hr1) (Real.exp_pos _))
          (mul_pos (sq_pos_of_pos hr2) (Real.exp_pos _)))
      rw [div_div_div_cancel_right₀ hZpos.ne', mul_div_mul_comm, ← Real.exp_sub]
      congr 2; dsimp only [Δ]; ring
    have hru_iff : ∀ τ : ℝ, c_min ≤ runnerUpContrast (q τ).re (q τ).imI ↔ τ_halt ≤ τ := fun τ => by
      rw [hclosed τ]
      dsimp only [τ_halt, contrastHaltTime]
      have hratio_pos : 0 < (r2 / r1) / (1 - c_min) := div_pos (div_pos hr2 hr1) h1mc
      constructor
      · intro h
        have h1 : (r2 / r1) * Real.exp (-Δ * τ) ≤ 1 - c_min := by linarith
        have h2 : (r2 / r1) / Real.exp (Δ * τ) ≤ 1 - c_min := by
          rw [show -Δ * τ = -(Δ * τ) by ring, Real.exp_neg, ← div_eq_mul_inv] at h1
          exact h1
        have h3 : (r2 / r1) / (1 - c_min) ≤ Real.exp (Δ * τ) := by
          have hexp_pos : 0 < Real.exp (Δ * τ) := Real.exp_pos _
          have hmul := (div_le_iff₀ hexp_pos).mp h2
          exact (div_le_iff₀ h1mc).mpr (by linarith)
        rw [div_le_iff₀ hΔ]
        have hlog := (Real.log_le_iff_le_exp hratio_pos).mpr h3
        linarith
      · intro h
        have h1 : Real.log ((r2 / r1) / (1 - c_min)) ≤ Δ * τ := by
          have := (div_le_iff₀ hΔ).mp h; linarith
        have h2 : (r2 / r1) / (1 - c_min) ≤ Real.exp (Δ * τ) :=
          (Real.log_le_iff_le_exp hratio_pos).mp h1
        have h3 : (r2 / r1) * Real.exp (-Δ * τ) ≤ 1 - c_min := by
          have hmul := (div_le_iff₀ h1mc).mp h2
          have hexp_pos : 0 < Real.exp (Δ * τ) := Real.exp_pos _
          have hinv : (r2 / r1) / Real.exp (Δ * τ) ≤ 1 - c_min :=
            (div_le_iff₀ hexp_pos).mpr (by linarith)
          rw [div_eq_mul_inv, ← Real.exp_neg] at hinv
          simpa [neg_mul] using hinv
        linarith
    have hstatic_iff : ∀ τ : ℝ, c_min ≤ staticBathContrast r1 r2 c₁ c₂ B τ ↔
        max τ_halt (staticFloorReachTime r1 r2 B c_min Δ) ≤ τ := fun τ => by
      have hre_pos : 0 < (q τ).re := (hcore.2.2.2.2.2.2.1 τ).1
      have hsplit : staticBathContrast r1 r2 c₁ c₂ B τ =
          min (runnerUpContrast (q τ).re (q τ).imI) (1 - B / (q τ).re) := by
        unfold staticBathContrast runnerUpContrast
        rw [sub_div, div_self hre_pos.ne', sub_div, div_self hre_pos.ne']
        rcases le_total (q τ).imI B with hle | hle
        · rw [max_eq_right hle, min_eq_right (by
            have := div_le_div_of_nonneg_right hle hre_pos.le; linarith)]
        · rw [max_eq_left hle, min_eq_left (by
            have := div_le_div_of_nonneg_right hle hre_pos.le; linarith)]
      rw [hsplit, le_min_iff, max_le_iff, hru_iff τ, hfloor_iff τ]
    have heq_iff : max τ_halt (staticFloorReachTime r1 r2 B c_min Δ) = τ_halt ↔
        B ≤ (1 - c_min) * (q τ_halt).re := by
      rw [max_eq_left_iff, ← hfloor_iff τ_halt]
      have hre_pos : 0 < (q τ_halt).re := (hcore.2.2.2.2.2.2.1 τ_halt).1
      constructor <;> intro h
      · have h1 : B / (q τ_halt).re ≤ 1 - c_min := by linarith
        exact (div_le_iff₀ hre_pos).mp h1
      · have h1 : B / (q τ_halt).re ≤ 1 - c_min := (div_le_iff₀ hre_pos).mpr h
        linarith
    exact ⟨hstatic_iff, heq_iff⟩
  exact ⟨hbridge, hceil, htend, hnever, hreach⟩

private lemma thm4_partC_lohe_halting :
    (∀ (r1 r2 c₁ c₂ : ℝ), 0 < r1 → 0 < r2 → c₂ < c₁ →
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
      -- Exact closed-form adaptive halting time + per-τ K-bath invariance + static fixed-floor bath law
      (∀ c_min : ℝ, 0 < c_min → c_min < 1 →
        let τ_halt := contrastHaltTime r1 r2 c_min Δ
        runnerUpContrast (q τ_halt).re (q τ_halt).imI = c_min ∧
        (∀ τ : ℝ, c_min ≤ runnerUpContrast (q τ).re (q τ).imI ↔ τ_halt ≤ τ) ∧
        (∀ τ : ℝ, τ < τ_halt → runnerUpContrast (q τ).re (q τ).imI < c_min) ∧
        (0 < τ_halt ↔ (1 - c_min) * r1 < r2) ∧
        (r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min))) ∧
        -- Per-τ K-bath-size invariance (valid at each moment τ whenever b k ≤ (q τ).imI) + totalDomFrac → 0
        (∀ (K : ℕ) (τ : ℝ) (b : Fin K → ℝ),
          (∀ k : Fin K, 0 ≤ b k ∧ b k ≤ (q τ).imI) →
          let arr := appendQuietBath ![(q τ).re, (q τ).imI] b
          arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) =
            runnerUpContrast (q τ).re (q τ).imI ∧
          (c_min ≤ arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) ↔ τ_halt ≤ τ) ∧
          (∀ q_fl : ℝ, 0 < q_fl → (∀ k : Fin K, q_fl ≤ b k) →
            totalDomFrac arr (liftTopIdx (M := 0) (K := K) 0) ≤
              1 / (1 + (K : ℝ) * q_fl ^ 2))) ∧
        (∀ q_fl : ℝ, 0 < q_fl →
          Tendsto (fun K : ℕ => 1 / (1 + (K : ℝ) * q_fl ^ 2)) atTop (nhds 0)) ∧
        -- Static fixed-floor bath dichotomy (fixed floor B > 0 across all τ : ℝ)
        (∀ B : ℝ, 0 < B →
          (∀ (K : ℕ) (τ : ℝ) (b : Fin (K + 1) → ℝ) (k₀ : Fin (K + 1)),
            b k₀ = B → (∀ k : Fin (K + 1), b k ≤ B) →
            arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
              (liftTopIdx (M := 0) (K := K + 1) 0) = staticBathContrast r1 r2 c₁ c₂ B τ) ∧
          (∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < 1 - B) ∧
          Tendsto (fun τ : ℝ => staticBathContrast r1 r2 c₁ c₂ B τ) atTop (nhds (1 - B)) ∧
          (1 - c_min ≤ B → ∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < c_min) ∧
          (B < 1 - c_min →
            let τ_static := max τ_halt (staticFloorReachTime r1 r2 B c_min Δ)
            (∀ τ : ℝ, c_min ≤ staticBathContrast r1 r2 c₁ c₂ B τ ↔ τ_static ≤ τ) ∧
            (τ_static = τ_halt ↔ B ≤ (1 - c_min) * (q τ_halt).re))))) ∧
    -- Concrete halting & static-bath witnesses (r1 = r2 = 1, c₁ = 1, c₂ = 0)
    (contrastHaltTime 1 1 (1 / 2) 1 = Real.log 2 ∧
     runnerUpContrast (twoOscAmpQuat 1 1 1 0 (Real.log 2)).re
       (twoOscAmpQuat 1 1 1 0 (Real.log 2)).imI = 1 / 2 ∧
     contrastHaltTime 1 1 (9 / 10) 1 = Real.log 10 ∧
     -- Static bath floor B = 1/5 prevents halting at c_min = 9/10 forever (ceiling 4/5 < 9/10)
     (∀ τ : ℝ, staticBathContrast 1 1 1 0 (1 / 5) τ < 9 / 10) ∧
     Tendsto (fun τ : ℝ => staticBathContrast 1 1 1 0 (1 / 5) τ) atTop (nhds (4 / 5)) ∧
     -- Static bath floor B = 1/20 < 1/10 preserves exact halting time log 10 for any K + 1 bath oscillators
     (∀ (K : ℕ) (τ : ℝ),
       (9 / 10 : ℝ) ≤ arrayRunnerUpContrast
         (appendQuietBath ![(twoOscAmpQuat 1 1 1 0 τ).re, (twoOscAmpQuat 1 1 1 0 τ).imI]
           (fun _ : Fin (K + 1) => (1 / 20 : ℝ)))
         (liftTopIdx (M := 0) (K := K + 1) 0) ↔ Real.log 10 ≤ τ)) := by
  have hgen : ∀ (r1 r2 c₁ c₂ : ℝ), 0 < r1 → 0 < r2 → c₂ < c₁ →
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
        (0 < τ_halt ↔ (1 - c_min) * r1 < r2) ∧
        (r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min))) ∧
        (∀ (K : ℕ) (τ : ℝ) (b : Fin K → ℝ),
          (∀ k : Fin K, 0 ≤ b k ∧ b k ≤ (q τ).imI) →
          let arr := appendQuietBath ![(q τ).re, (q τ).imI] b
          arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) =
            runnerUpContrast (q τ).re (q τ).imI ∧
          (c_min ≤ arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) ↔ τ_halt ≤ τ) ∧
          (∀ q_fl : ℝ, 0 < q_fl → (∀ k : Fin K, q_fl ≤ b k) →
            totalDomFrac arr (liftTopIdx (M := 0) (K := K) 0) ≤
              1 / (1 + (K : ℝ) * q_fl ^ 2))) ∧
        (∀ q_fl : ℝ, 0 < q_fl →
          Tendsto (fun K : ℕ => 1 / (1 + (K : ℝ) * q_fl ^ 2)) atTop (nhds 0)) ∧
        (∀ B : ℝ, 0 < B →
          (∀ (K : ℕ) (τ : ℝ) (b : Fin (K + 1) → ℝ) (k₀ : Fin (K + 1)),
            b k₀ = B → (∀ k : Fin (K + 1), b k ≤ B) →
            arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
              (liftTopIdx (M := 0) (K := K + 1) 0) = staticBathContrast r1 r2 c₁ c₂ B τ) ∧
          (∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < 1 - B) ∧
          Tendsto (fun τ : ℝ => staticBathContrast r1 r2 c₁ c₂ B τ) atTop (nhds (1 - B)) ∧
          (1 - c_min ≤ B → ∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < c_min) ∧
          (B < 1 - c_min →
            let τ_static := max τ_halt (staticFloorReachTime r1 r2 B c_min Δ)
            (∀ τ : ℝ, c_min ≤ staticBathContrast r1 r2 c₁ c₂ B τ ↔ τ_static ≤ τ) ∧
            (τ_static = τ_halt ↔ B ≤ (1 - c_min) * (q τ_halt).re)))) := by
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
    have hpos_iff : 0 < τ_halt ↔ (1 - c_min) * r1 < r2 := by
      dsimp only [τ_halt, contrastHaltTime]
      rw [div_pos_iff_of_pos_right hΔ, Real.log_pos_iff hratio_pos.le,
        one_lt_div h1mc, lt_div_iff₀ hr1]
    have hbal : r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min)) := fun heq => by
      dsimp only [τ_halt, contrastHaltTime]
      rw [heq, div_self hr2.ne']
      have hgt1 : 1 < 1 / (1 - c_min) := (one_lt_div h1mc).mpr (by linarith)
      exact ⟨div_pos (Real.log_pos hgt1) hΔ, mul_div_cancel₀ _ hΔ.ne'⟩
    refine ⟨hat, hiff, hstrict_pre, hpos_iff, hbal, ?_, ?_, ?_⟩
    · intro K τ b hb
      have herase : (Finset.univ.erase (0 : Fin 2)) = {1} := by decide
      have hru2 : runnerUpAmp ![(q τ).re, (q τ).imI] 0 = (q τ).imI := by
        unfold runnerUpAmp; simp [herase]
      have hru_eq := appendQuietBath_runnerUpAmp_eq ![(q τ).re, (q τ).imI] 0 b
        (fun k => by rw [hru2]; exact (hb k).2)
      have htop : appendQuietBath ![(q τ).re, (q τ).imI] b (liftTopIdx (M := 0) (K := K) 0) = (q τ).re := by
        simp [appendQuietBath, liftTopIdx]
      have hceq : arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
          (liftTopIdx (M := 0) (K := K) 0) = runnerUpContrast (q τ).re (q τ).imI := by
        unfold arrayRunnerUpContrast
        rw [htop, hru_eq, hru2]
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
    · intro q_fl hqfl
      exact ThermalReading.share_bound_tendsto_zero (by norm_num) (sq_pos_of_pos hqfl)
    · intro B hB0
      exact thm4_partC_static_bath hr1 hr2 hlt hc0 hc1 hB0
  refine ⟨hgen, ?_⟩
  have h1 := hgen 1 1 1 0 one_pos one_pos (by norm_num)
  have hh2 : contrastHaltTime 1 1 (1 / 2) 1 = Real.log 2 := by
    unfold contrastHaltTime; norm_num
  have hh10 : contrastHaltTime 1 1 (9 / 10) 1 = Real.log 10 := by
    unfold contrastHaltTime; norm_num
  have hhalf := (h1.2.2.2.2.2.2.2.2 (1 / 2) (by norm_num) (by norm_num)).1
  have h910 := h1.2.2.2.2.2.2.2.2 (9 / 10) (by norm_num) (by norm_num)
  have hsb_bad := h910.2.2.2.2.2.2.2 (1 / 5) (by norm_num)
  have hsb_ok := h910.2.2.2.2.2.2.2 (1 / 20) (by norm_num)
  have hre_log10 : (twoOscAmpQuat 1 1 1 0 (Real.log 10)).re = 10 / Real.sqrt 101 := by
    simp only [twoOscAmpQuat, twoOscAmp1, twoOscAmpPartition]
    have h10 : Real.exp (Real.log 10) = 10 := Real.exp_log (by norm_num)
    have h100 : Real.exp (2 * Real.log 10) = 100 := by
      have : 2 * Real.log 10 = Real.log ((10 : ℝ) ^ (2 : ℕ)) := by rw [Real.log_pow]; push_cast; ring
      rw [this, Real.exp_log (by norm_num)]; norm_num
    simp [h10, h100]; norm_num
  have hB_ok_le : (1 / 20 : ℝ) ≤ (1 - 9 / 10) * (twoOscAmpQuat 1 1 1 0 (Real.log 10)).re := by
    rw [hre_log10]
    have hsq101_pos : 0 < Real.sqrt 101 := Real.sqrt_pos.mpr (by norm_num)
    have hsq101_le20 : Real.sqrt 101 ≤ 20 := by
      have h := Real.sqrt_le_sqrt (by norm_num : (101 : ℝ) ≤ 20 ^ 2)
      rwa [Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 20)] at h
    have hcalc : (1 - 9 / 10 : ℝ) * (10 / Real.sqrt 101) = 1 / Real.sqrt 101 := by ring
    rw [hcalc, div_le_div_iff₀ (by norm_num) hsq101_pos]
    linarith
  have hreach_ok := hsb_ok.2.2.2.2 (by norm_num)
  have hmax_eq : max (contrastHaltTime 1 1 (9 / 10) (1 - 0))
      (staticFloorReachTime 1 1 (1 / 20) (9 / 10) (1 - 0)) = Real.log 10 := by
    have h10' : contrastHaltTime 1 1 (9 / 10) (1 - 0) = Real.log 10 := by norm_num [hh10]
    have heq := hreach_ok.2.mpr (by rw [h10']; exact hB_ok_le)
    rw [heq, h10']
  refine ⟨hh2, ?_, hh10, hsb_bad.2.2.2.1 (by norm_num),
    by convert hsb_bad.2.2.1 using 2; norm_num, fun K τ => ?_⟩
  · have h2' : contrastHaltTime 1 1 (1 / 2) (1 - 0) = Real.log 2 := by norm_num [hh2]
    rwa [h2'] at hhalf
  · rw [hsb_ok.1 K τ (fun _ => 1 / 20) 0 rfl (fun _ => le_rfl), hreach_ok.1 τ, hmax_eq]

/-- **THEOREM 4 (`root := .rooted`, `Foundation.Rung0.loheRHS` + `MotherPrimitive` `twoOscMotherEnergy`):**
Tautological Lit-Only Normalization Degeneracy vs. Non-Tautological All-Oscillator Runner-Up
Contrast, `K`-Bath-Size Quiet-Bath Invariance, & Static Fixed-Floor Bath Halting Dichotomy on `S¹ ⊂ S³ ⊂ ℍ`. -/
theorem runner_up_contrast_halting_and_bath_invariance :
    -- (a) Quiet-bath drowning vs. lit-only normalization tautology degeneracy (d438 M5)
    ((∀ {N : ℕ} (a : Fin N → ℝ) (i_top : Fin N),
        totalDomFrac a i_top =
          ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top) a) ∧
     (∀ (A q : ℝ), 0 < A → 0 < q →
        (∀ n : ℕ, 0 < totalDomFrac (oneLitBath A q n) 0 ∧
          totalDomFrac (oneLitBath A q n) 0 = A ^ 2 / (A ^ 2 + (n : ℝ) * q ^ 2)) ∧
        Tendsto (fun n : ℕ => totalDomFrac (oneLitBath A q n) 0) atTop (nhds 0)) ∧
     (∀ {N : ℕ} (θ : ℝ) (a : Fin N → ℝ) (i_top : Fin N),
        0 < a i_top → θ ≤ a i_top → (∀ j : Fin N, j ≠ i_top → a j < θ) →
        Finset.univ.filter (fun j : Fin N => θ ≤ a j) = {i_top} ∧
        litDomFrac θ a i_top = 1 ∧
        (0 ≤ θ → θ < a i_top →
          ThermalReading.share ({i_top} : Finset (Fin N)) (Finset.univ.erase i_top)
            (ThermalReading.floorRead θ a) = 1))) ∧
    -- (b) Non-tautological all-oscillator runner-up contrast & exact K-bath-size quiet-bath invariance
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
        (∀ i : Fin (M + 2), 0 ≤ a i) → 0 < a i_top → (∀ j : Fin (M + 2), a j ≤ a i_top) →
        (∀ k : Fin K, 0 ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
        0 ≤ arrayRunnerUpContrast a i_top ∧
        arrayRunnerUpContrast a i_top ≤ 1 ∧
        appendQuietBath a b (liftTopIdx i_top) = a i_top ∧
        runnerUpAmp (appendQuietBath a b) (liftTopIdx i_top) = runnerUpAmp a i_top ∧
        arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top) ∧
     (∀ {M : ℕ} (a : Fin (M + 2) → ℝ) (i_top : Fin (M + 2)) (q : ℝ),
        (∀ i : Fin (M + 2), 0 ≤ a i) → 0 < a i_top → (∀ j : Fin (M + 2), a j ≤ a i_top) →
        0 < q → q ≤ runnerUpAmp a i_top →
        0 ≤ arrayRunnerUpContrast a i_top ∧
        arrayRunnerUpContrast a i_top ≤ 1 ∧
        (∀ K : ℕ,
          let b_const : Fin K → ℝ := fun _ => q
          arrayRunnerUpContrast (appendQuietBath a b_const) (liftTopIdx i_top) =
            arrayRunnerUpContrast a i_top ∧
          0 < totalDomFrac (appendQuietBath a b_const) (liftTopIdx i_top) ∧
          totalDomFrac (appendQuietBath a b_const) (liftTopIdx i_top) ≤
            a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) ∧
        (∀ (K : ℕ) (b : Fin K → ℝ), (∀ k : Fin K, q ≤ b k ∧ b k ≤ runnerUpAmp a i_top) →
          arrayRunnerUpContrast (appendQuietBath a b) (liftTopIdx i_top) = arrayRunnerUpContrast a i_top ∧
          totalDomFrac (appendQuietBath a b) (liftTopIdx i_top) ≤
            a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) ∧
        Tendsto (fun K : ℕ => a i_top ^ 2 / (a i_top ^ 2 + (K : ℝ) * q ^ 2)) atTop (nhds 0))) ∧
    -- (c) Genuine S¹ ⊂ S³ ⊂ ℍ loheRHS halting law: per-τ K-bath invariance + static fixed-floor bath dichotomy + concrete witnesses
    ((∀ (r1 r2 c₁ c₂ : ℝ), 0 < r1 → 0 < r2 → c₂ < c₁ →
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
          (0 < τ_halt ↔ (1 - c_min) * r1 < r2) ∧
          (r1 = r2 → 0 < τ_halt ∧ Δ * τ_halt = Real.log (1 / (1 - c_min))) ∧
          (∀ (K : ℕ) (τ : ℝ) (b : Fin K → ℝ),
            (∀ k : Fin K, 0 ≤ b k ∧ b k ≤ (q τ).imI) →
            let arr := appendQuietBath ![(q τ).re, (q τ).imI] b
            arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) =
              runnerUpContrast (q τ).re (q τ).imI ∧
            (c_min ≤ arrayRunnerUpContrast arr (liftTopIdx (M := 0) (K := K) 0) ↔ τ_halt ≤ τ) ∧
            (∀ q_fl : ℝ, 0 < q_fl → (∀ k : Fin K, q_fl ≤ b k) →
              totalDomFrac arr (liftTopIdx (M := 0) (K := K) 0) ≤
                1 / (1 + (K : ℝ) * q_fl ^ 2))) ∧
          (∀ q_fl : ℝ, 0 < q_fl →
            Tendsto (fun K : ℕ => 1 / (1 + (K : ℝ) * q_fl ^ 2)) atTop (nhds 0)) ∧
          (∀ B : ℝ, 0 < B →
            (∀ (K : ℕ) (τ : ℝ) (b : Fin (K + 1) → ℝ) (k₀ : Fin (K + 1)),
              b k₀ = B → (∀ k : Fin (K + 1), b k ≤ B) →
              arrayRunnerUpContrast (appendQuietBath ![(q τ).re, (q τ).imI] b)
                (liftTopIdx (M := 0) (K := K + 1) 0) = staticBathContrast r1 r2 c₁ c₂ B τ) ∧
            (∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < 1 - B) ∧
            Tendsto (fun τ : ℝ => staticBathContrast r1 r2 c₁ c₂ B τ) atTop (nhds (1 - B)) ∧
            (1 - c_min ≤ B → ∀ τ : ℝ, staticBathContrast r1 r2 c₁ c₂ B τ < c_min) ∧
            (B < 1 - c_min →
              let τ_static := max τ_halt (staticFloorReachTime r1 r2 B c_min Δ)
              (∀ τ : ℝ, c_min ≤ staticBathContrast r1 r2 c₁ c₂ B τ ↔ τ_static ≤ τ) ∧
              (τ_static = τ_halt ↔ B ≤ (1 - c_min) * (q τ_halt).re))))) ∧
     (contrastHaltTime 1 1 (1 / 2) 1 = Real.log 2 ∧
      runnerUpContrast (twoOscAmpQuat 1 1 1 0 (Real.log 2)).re
        (twoOscAmpQuat 1 1 1 0 (Real.log 2)).imI = 1 / 2 ∧
      contrastHaltTime 1 1 (9 / 10) 1 = Real.log 10 ∧
      (∀ τ : ℝ, staticBathContrast 1 1 1 0 (1 / 5) τ < 9 / 10) ∧
      Tendsto (fun τ : ℝ => staticBathContrast 1 1 1 0 (1 / 5) τ) atTop (nhds (4 / 5)) ∧
      (∀ (K : ℕ) (τ : ℝ),
        (9 / 10 : ℝ) ≤ arrayRunnerUpContrast
          (appendQuietBath ![(twoOscAmpQuat 1 1 1 0 τ).re, (twoOscAmpQuat 1 1 1 0 τ).imI]
            (fun _ : Fin (K + 1) => (1 / 20 : ℝ)))
          (liftTopIdx (M := 0) (K := K + 1) 0) ↔ Real.log 10 ≤ τ))) :=
  ⟨thm4_partA_drowning_and_tautology, thm4_partB_contrast_and_bath_invariance, thm4_partC_lohe_halting⟩

end RunnerUpContrastAndBathInvariance

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_clause_role_binding_swap_separation_and_anaphoric_pauli : NodeMeta :=
  { decl := ``clause_role_binding_swap_separation_and_anaphoric_pauli,
    rung := 0, kind := .proven, root := .rooted,
    title := "CLAUSE-PHASED ORTHOGONAL ROLE-BINDING, SUBJECT-OBJECT SWAP SEPARATION & ROLE-SELECTIVE SUBJECT EXEMPTION VS. MULTI-MENTION ADDITIVE PENALTY ON S^3 SUBSET H LOHERHS (LOHERHS ROOTING + bilinear quatBondEnergy = -<q, D> and diagonal twoOscMotherEnergy; slot-0 exemption in (c) holds by design and equal-amplitude twoOscAmpQuat reflects g1 - g2; symmetric flatBag contrast in (d) follows from flatBag_SRO = flatBag_ORS; motivated by Stage S7 d438) - proves: (a) flatBag w_S w_R w_O obeys flatBag_SRO - flatBag_ORS = (w_S - w_O)*(z_S - z_O), forcing zero swap distance and zero linear separation iff w_S = w_O or z_S = z_O; (b) consuming Module 31 tensorBind under orthonormal K : Fin 3 -> Fin D -> R recovers exact z_S, z_R, z_O with Subject-phase swap separation vecNormSq(z_S - z_O) (> 0 iff z_S != z_O), zero Relation crosstalk, Object-phase separation vecNormSq(z_S - z_O), and frobSq(T_SRO - T_ORS) = 2*vecNormSq(z_S - z_O); (c) across c : Nat mentions, uniform additive scalar penalty lowers Subject margin by c*lam_P, flipping iff sem_subj - sem_rival < c*lam_P with closed-form pauliDriftHorizon forcing flip for all c >= c_drift when 0 < lam_P (non-flipped for c < c_drift when 0 < lam_P and sem_rival < sem_subj), whereas slot-0 exemption by design preserves margin for all c while penalizing slots 1,2 by c*lam_P, coupled into twoOscAmpQuat loheRHS for 0 < lam_P and sem_rival < sem_subj (uniform flips to rival imI -> 1 for c >= c_drift; slot-0 exemption locks to Subject re -> 1 for all c; 4-distinct-value witness 4/5, 3/5, 7/10, 13/20 at lam_P = 3/20, c_drift = 2); and (d) general nonzero-drive D loheDriveCurve ODE with two-way iff strict dissipation -(||loheRHS||^2) < 0 <-> |<q_0, D/||D||>| < 1, equilibrium loheRHS = 0 <-> |c_0| = 1, convergence for -1 < c_0, unit-norm clause-phased D = 4 specialization (vecNormSq z_S = vecNormSq z_O = 1) with universal SRO-vs-ORS torque separation ||Delta_torque||^2 = vecNormSq(z_S - z_O) - <vecToQuat z_S - vecToQuat z_O, q_0>^2 (> 0 iff <vecToQuat z_S - vecToQuat z_O, q_0>^2 < vecNormSq(z_S - z_O)), symmetric flatBag contrast, and roleKeys4 witness",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; OrthogonalTensorBindingPoEAndConvexEM.lean; ZeroNNFrontierTheorems.lean; ChiralStrategyAndGaugeComposition.lean; SpineSU2.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438" }

def node_confidence_gated_poe_fluency_and_class_support_escape : NodeMeta :=
  { decl := ``confidence_gated_poe_fluency_and_class_support_escape,
    rung := 0, kind := .proven, root := .rooted,
    title := "SYNTAX-CONFIDENCE-GATED MIXTURE, FIXED-ALPHA NECESSITY, ADDITIVE GIBBS TILT ANALYSIS & DISTRIBUTIONAL CLASS SUPPORT-INTERSECTION ESCAPE ON S^1 SUBSET S^3 SUBSET H LOHERHS (LOHERHS ROOTING + twoOscMotherEnergy and geomContextEnergy via geomContextProb; Gibbs impossibility witness uses 10x alignment ratio vs arithmetic threshold log 6 / log 2 and reverses at equal alignment; PoE escape requires 0 < p_mind w_novel; Part (c) strict dissipation requires g1 != g2; motivated by Stage S7 d438) - proves: (a) whenever gibbsFlipBeta_closed <= gibbsFlipBeta_open, any beta flipping the open slot flips the closed slot (3-token witness log 6 / 10 < log 2 at ratio 10, plus equal-alignment ratio-1 converse where beta = 1 cleanly separates closedSlotSyn3 and openSlotSyn3), exact two-way universal pairwise fixed-alpha impossibility (no single alpha in [0, 1] has w_syn beat w_bad under point-mass p_adv and w_mind beat w_oth on open slot iff delta_c * Delta_mind <= delta_o; strict flip when <; impossibility carries to Top-1 while converse is pairwise), computed syntaxMargin p w_top routing syntaxConfGate automatically (uniform closed-slot Top-1 preservation over all p_mind_c for 0 <= alpha_c < delta_thresh/(delta_thresh+1); open-slot selection sharp iff delta_o/(delta_o + Delta_mind) < alpha), witnessed on closedSlotSyn3, openSlotSyn3, openSlotMind3 = ![1/4, 1/2, 1/4] (5/13 < 1/2, no single alpha works; gated open slot gives 7/16 > 5/16, 4/16); (b) classLiftedSyntax preserves IsProbDist, breaks n-gram support hole p_ngram w_novel = 0 with 0 < p_smooth w_novel <-> exists k, 0 < P_ctx k and 0 < P_emit k w_novel, guarantees 0 < poeUnnorm, 0 < poeZ, IsProbDist poeNorm, 0 < poeNorm and -log(p_smooth w_novel) <= -log(eta * P_ctx k* * P_emit k* w_novel) whenever 0 < p_mind w_novel, and symmetrically vetoes ungrammatical tokens (0 < poeZ -> IsProbDist poeNorm and poeNorm = 0; 3-token 2-class witness at eta = 1/5); and (c) S^1 subset S^3 subset H twoOscAmpQuat loheRHS + twoOscMotherEnergy rooting driven by linearMix probabilities with concrete 3-token instantiation via syntaxMargin",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; CacheBurstinessPortalAndLoopClosure.lean; DynamicContextRoutingAndGoldilocksMix.lean; OrthogonalTensorBindingPoEAndConvexEM.lean; ChiralStrategyAndGaugeComposition.lean; SpineSU2.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438" }

def node_episodic_return_vs_ema_and_cache_separation : NodeMeta :=
  { decl := ``episodic_return_vs_ema_and_cache_separation,
    rung := 0, kind := .proven, root := .rooted,
    title := "DISTRACTOR-WRITING ORTHOGONAL EPISODIC RETURN VS. EXPONENTIAL EMA COLLAPSE & FINITE-WINDOW CACHE EVICTION ON S^3 SUBSET H LOHERHS (LOHERHS ROOTING + quatBondEnergy, twoOscMotherEnergy, geomContextEnergy, outerProbeEnergy; Part (a) assumes <d t, u_A> = 0 and translation-invariant <d t, u w*> <= sum_v p_base v * <d t, u v>; Part (b) assumes w* in targets and all x in distractors satisfy x != w*; in episodicOrthoStore the u_A coordinate is held at 1 by definition and epiRecall reads only <s, u_A>, so lag invariance holds for every d as a design property of an exact u_A-aware projector, with Wave 17 iterBlockOp conjuncts stated alongside it and maximal non-degenerate u_A alignment assumed for Delta_mind > 0; motivated by Stage S7 d438) - proves: (a) docEmaState gamma u_A d L has exact alignment gamma^L -> 0, exact Boltzmann-Gibbs log-likelihood gain upper bound <= beta * Delta_align * gamma^L (and <= 2 * beta * M_u * gamma^L under |<u_A, u v>| <= M_u), and closed-form emaCollapseHorizon forcing EMA log-likelihood gain < epsilon for 0 < Delta_align; (b) zero-count unigram cache incurs exact log(1 - lam) < 0 penalty, and sliding-window windowUnigramDist drops from positive pre-eviction frequency on targets to 0 after W <= distractors.length non-target distractors; and (c) episodicOrthoStore writes distractors into u_A^perp while preserving <s_epi, u_A> = 1 and epiRecall = u_A (with Wave 17 commitBlockOp/iterBlockOp/outerProbeEnergy alongside), yielding L-independent Delta_mind > 0 (coinciding with EMA at L = 0), beating zero-count cache by Delta_mind + |log(1 - lam)| and EMA for L >= emaCollapseHorizon, directly driving D = 4 loheDriveCurve (constant D_epi = q_A gives q_epi -> q_A and quatBondEnergy -> -1 for -1 < <q_0, q_A> vs D_ema bond energy -(gamma^L) -> 0 and normalized alignment gamma^L/||D_ema|| -> 0 under uniform floor 0 < c_d <= ||D_ema L||) and S^1 twoOscAmpQuat loheRHS under p_base w* < p_base w_r, p_mind w_r < p_mind w*, and <d t, u w*> <= <d t, u w_r> (episodic locks to w* re -> 1 for all L vs cache and L >= L_flip EMA collapsing to rival imI -> 1), witnessed on non-degenerate V = 2, D = 2 proxy (p_b = ![1/3, 2/3], u_emb 1 = ![-1, 1], <d, u_emb 1> = 1, Q_w = !![-1], emaCollapseHorizon = 1)",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; CacheBurstinessPortalAndLoopClosure.lean; SelfAlienationAndSymmetricHoardingLaw.lean; ContinuousCurveFiberSymbolicTransport.lean; ChiralStrategyAndGaugeComposition.lean; SpineSU2.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438" }

def node_runner_up_contrast_halting_and_bath_invariance : NodeMeta :=
  { decl := ``runner_up_contrast_halting_and_bath_invariance,
    rung := 0, kind := .proven, root := .rooted,
    title := "TAUTOLOGICAL LIT-ONLY NORMALIZATION DEGENERACY VS. NON-TAUTOLOGICAL ALL-OSCILLATOR RUNNER-UP CONTRAST, K-BATH-SIZE INVARIANCE & STATIC FIXED-FLOOR BATH HALTING DICHOTOMY ON S^1 SUBSET S^3 SUBSET H LOHERHS (LOHERHS ROOTING + twoOscMotherEnergy; Part (b) and per-tau Part (c) require nonnegative arrays 0 <= a, 0 <= b and argmax a j <= a i_top, while the Part (c) static-bath bridge allows signed b k <= B and Part (c) allows negative contrast for tau before re = imI; per-tau invariance holds at each tau when 0 <= b k <= (q tau).imI whereas fixed positive floor B > 0 obeys the static-bath ceiling 1 - B; no bath-to-winner ODE back-coupling; motivated by Stage S7 d438 M5) - proves: (a) totalDomFrac coincides with ThermalReading.share and collapses as 0 < A^2/(A^2 + n q^2) -> 0 on oneLitBath (0 < A, 0 < q), whereas litDomFrac theta a i_top = 1 identically whenever n_lit = 1 (linked to ThermalReading.floor_share_one); (b) runnerUpContrast (a_1 - a_2)/a_1 lies in [0, 1], strictly decreases in a_2, separates n_lit = 1 rivals (theta = 4/5: ![1, 3/4] gives 1/4 vs ![1, 1/4] giving 3/4 while litDomFrac = 1 on both), and is invariant to appending arbitrary K : Nat nonnegative quiet oscillators b k <= runnerUpAmp while totalDomFrac <= a_top^2/(a_top^2 + K q^2) -> 0 (constant-floor witness); and (c) along twoOscAmpQuat r1 r2 c_1 c_2 (c_2 < c_1, strict twoOscMotherEnergy dissipation -||loheRHS||^2 < 0), runnerUpContrast = 1 - (r2/r1)*exp(-Delta*tau) increases monotonically to 1, crosses c_min in (0, 1) iff tau >= contrastHaltTime (0 < tau_halt <-> (1 - c_min)*r1 < r2; Delta*tau_halt = log(1/(1 - c_min)) for r1 = r2), obeys per-tau K-bath invariance with 1/(1 + K*q_fl^2) -> 0, AND obeys the exact static fixed-floor bath dichotomy for fixed max bath floor 0 < B: staticBathContrast < 1 - B with limit 1 - B, never halts when 1 - c_min <= B, halts iff tau >= max tau_halt (staticFloorReachTime r1 r2 B c_min Delta) when B < 1 - c_min, and preserves exact tau_halt iff B <= (1 - c_min)*(q tau_halt).re (witnessed at c_min = 1/2 -> log 2, and c_min = 9/10 with B = 1/5 never halting vs B = 1/20 preserving exact log 10 for all K + 1 bath oscillators)",
    paper := "FluentRoleBoundSpeechAndEpisodicReturn.lean; ThermalReading.lean; ChiralStrategyAndGaugeComposition.lean; SpineSU2.lean; RestingRingWinnerTakeAllAndRivalCancellation.lean; TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; MotherPrimitive.lean; Stage S7 d438 M5" }

end Foundation.Rung0.FluentRoleBoundSpeechAndEpisodicReturn
