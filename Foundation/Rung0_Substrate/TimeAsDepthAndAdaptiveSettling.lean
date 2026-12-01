/-
Rung 0 (substrate) — STRICT-LYAPUNOV DISSIPATIVE CEILING VS. ISOMETRIC-TRANSPORT ESCAPE &
MULTI-TICK COMPOSITIONAL DEPTH, AND ITERATIVE FOLDCORE OSCILLATOR SETTLING TIME WITH
CONTINUOUS-TIME LOHE ODE ROOTING
(Wave 16-A formalization motivated by `LM-ARCH-V3` Global Invariants #1 and #5).

UPSTREAM SPINE ROOTS VS. SUPPORTING SCAFFOLDS (honest inventory):
- **Genuine upstream Spine-rooted objects reached by theorem types (`Tools/GenViews.lean`):**
  - Theorem 1 (`autonomous_vs_multiband_depth_expressivity`):
    `Kuramoto.kuramotoEnergy`, `Kuramoto.kuramotoGrad` (plus global flow
    `KuramotoFlowGlobal.kuramotoSol` instantiated in Witness 1), and `BridgeLohe.loheRHS`.
  - Theorem 2 (`iterative_foldcore_oscillator_settling_time`):
    `BridgeLohe.loheRHS` (via exact stroboscopic sampling of the continuous-time sphere gradient
    flow and exact `m = 4` `S³ ⊂ ℍ` independent Lohe ODE
    `HasDerivAt (oscContQuat p₀ s) (loheRHS (oscContQuat p₀ s τ) (-diagQuat s (oscContQuat p₀ s τ))) τ`).
- **Upstream `.mathematics` / `.unrooted` geometric & structural scaffolds consumed:**
  `MotherPrimitive.motherEnergy` (flat-ambient bilinear `procrustesBondCoupling` polarization and
  `u1MatrixState` bridge), `Ascent.gradientFlow_hasDerivAt`, `NormalizedResidualRetraction.sphereRetraction`,
  `LoheContinuousDepthLimit`, `CoherenceCapitalPlatonicLohe.energyReserveCapital`,
  `CertifiedCoherenceGrowth`, `ChiralStrategyAndGaugeComposition`, `FoldCoreGaugeCapitalBridge`,
  and `ContinuousCurveFiberSymbolicTransport`.

WHAT THIS MODULE PROVES (2 kernel-checked `NodeMeta` theorems; both `.rooted` onto genuine
non-`Coupling` Spine objects; zero `sorry`, zero custom axioms):

1. **Strict-Lyapunov Dissipative Ceiling vs. Non-Dissipative Isometric-Transport Escape &
   Multi-Tick Compositional Depth (`autonomous_vs_multiband_depth_expressivity`, `.rooted` via
   `Kuramoto.kuramotoEnergy`, `Kuramoto.kuramotoGrad`, and `BridgeLohe.loheRHS`):**
   - **(a1) Discrete autonomous strict-Lyapunov ceiling (`IsStrictLyapunovOn S E step`):**
     For every discrete autonomous map on `S` that preserves `S` and strictly decreases `E`
     whenever `step x ≠ x`:
     - monotone energy descent `E (x_{t₂}) ≤ E (x_{t₁})` (`t₁ ≤ t₂`) and strict drop
       `E (x_T) < E (x₀)` whenever any step in `[0, T]` moves;
     - **strict no-nontrivial-return / no-periodic-cycle:** `x_T = x₀ → ∀ t ≤ T, x_t = x₀`
       (and `t₁ < t₂ → x_{t₂} = x_{t₁} → ∀ t ≥ t₁, x_t = x_{t₁}`), excluding every `A → B → A`
       (`A ≠ B`) and every nontrivial periodic orbit across ALL energies `E`;
     - **strict no-barrier-crossing:** `E x₀ < E_barrier → ∀ t, E (x_t) < E_barrier`;
     - **single-basin attractor lock (given assumed basin invariance):** assuming a forward-invariant
       sublevel basin `B ⊆ {x ∈ S | E x < E_barrier}` with a unique fixed point `x_star ∈ B`,
       trajectories in `B` remain in `B` below `E_barrier` and outside any disjoint target
       `B_target`, keep `x_star` stationary, can only return at `x_star`, and strictly lower `E`
       at every step away from `x_star` (with forward invariance *derived* in concrete `(a3)`).
   - **(a2) Continuous autonomous gradient-flow ceiling & `Kuramoto` / `MotherPrimitive` U(1) weld:**
     For every continuous gradient flow `φ̇ = -∇H` (`HasGradientAt H (g t) (φ t)`,
     `HasDerivAt φ (-g t) t`), via `Ascent.gradientFlow_hasDerivAt`:
     - `HasDerivAt (H ∘ φ) (-‖g t‖ ^ 2) t`, antitone `H ∘ φ`, strict no-barrier-crossing
       (`H (φ 0) < E_barrier → ∀ t ≥ 0, H (φ t) < E_barrier`), and strict continuous no-return
       (`φ t₂ = φ t₁ → ∀ s ∈ [t₁, t₂], φ s = φ t₁`), excluding every continuous `A → B → A` (`A ≠ B`);
     - Instantiated directly on `kuramotoEnergy` / `kuramotoGrad` (matched to
       `MotherPrimitive.motherEnergy` on `u1UntwistedConn` via `motherEnergy_u1_eq_kuramoto` and
       `kuramoto_hasGradientAt`), and witnessed on a real global `KuramotoFlowGlobal.kuramotoSol`
       trajectory from `![0, π/2]` where `kuramotoGrad ≠ 0`.
   - **(a3) Discrete `sphereRetraction` / `loheRHS` double-well lock, exact identities & `h ≤ 2` sharpness:**
     On any real Hilbert space `E` and unit axis `u` (`‖u‖ = 1`), for the reciprocal nematic energy
     `nematicEnergy u x = -(1/2) * ⟪u, x⟫^2` and tangent retraction-Euler step
     `bodyRetractionStep u h x = normalizedResidualUpdate h (nematicBodyField u) x = sphereRetraction x (h • nematicBodyField u x)`:
     - **exact tangency, unit-sphere preservation, and exact one-step inner-product & energy-drop
       identities** exposed directly in the theorem statement for all `h : ℝ` and `‖x‖ = 1`;
     - for `0 < h ≤ 2`, certifies `IsStrictLyapunovOn (unitSphereSet E) (nematicEnergy u) (bodyRetractionStep u h)`,
       and **derives** forward-invariance, sublevel inclusion `< 0`, disjointness, and unique fixed
       points `±u` for the antipodal basins `posBasin u` and `negBasin u` separated by the equator
       `E = 0` (trapping every autonomous `bodyRetractionStep u h` trajectory from `posBasin u` forever);
     - **exact `h ≤ 2` sharpness:** for EVERY `h > 2`, explicitly constructs `x ∈ unitSphereSet ℍ`
       such that `nematicEnergy (1 : ℍ) x < nematicEnergy (1 : ℍ) (bodyRetractionStep (1 : ℍ) h x)`
       (so `¬ IsStrictLyapunovOn (unitSphereSet ℍ) (nematicEnergy (1 : ℍ)) (bodyRetractionStep (1 : ℍ) h)`);
     - dual Spine/flat-ambient connections: exact `MotherPrimitive.motherEnergy` bilinear polarization
       on `EuclideanSpace ℝ (Fin D)` via `procrustesBondCoupling`, AND on `ℍ ≅ S³ ≅ SU(2)` exact
       ambient `HasGradientAt`, unique `IsConstrainedGradientFor`, and exact identity
       `-t = loheRHS q (-(⟪u, q⟫) • u) = nematicBodyField u q`.
   - **(b1) Escape from strict-Lyapunov basin lock via explicit `SO(D)` & non-abelian `SU(2)` isometric transport + `C0` settle:**
     - **(b1a) `SO(D)` (`2 ≤ D`):** Explicitly binds `R₁ := planarRot01Mat D (4/5) (3/5)` and
       `R₂ := planarRot01Mat D (3/5) (4/5)` (zero existentials; both certified `IsOrthogonal` and
       `det = 1`), moving `x₀ = (3/5) e₀ + (4/5) e₁ ∈ posBasin e₀` onto the `E = 0` barrier (`e₁`),
       into `negBasin e₀` (`E = -8/25`), and then executing `C0` `bodyRetractionStep e₀ h` to settle
       strictly deeper inside `negBasin e₀` (`E(x₃) < E(x₂) < 0`).
     - **(b1b) Non-abelian `SU(2) ≅ S³` (`ℍ`):** Explicitly binds `su2EscG1 = ⟨4/5, 3/5, 0, 0⟩` and
       `su2EscG2 = ⟨0, 4/5, 3/5, 0⟩` (zero existentials; genuinely non-commuting
       `su2EscG1 * su2EscG2 ≠ su2EscG2 * su2EscG1`), transporting `q₀ = ⟨3/5, 4/5, 0, 0⟩` onto the
       `E = 0` barrier (`qI`), out of abelian `span{1, i}` into `negBasin 1` with `(tr 2).imK = -(3/5)`
       and `E = -8/25`, and settling strictly deeper inside `negBasin 1` via `bodyRetractionStep`.
   - **(b2) Unconditional strict-Lyapunov 2-cycle impossibility vs. explicit alternating settle+isometry 2-cycles & 3-slot operator composition:**
     - Proves unconditional impossibility of `step A = B ∧ step B = A` (`A ≠ B`) for ANY
       `IsStrictLyapunovOn S E step` over ANY potential `E`;
     - Constructively builds explicit alternating `C0 ↔ C2` 2-periodic orbits `A → B → A` (`B ≠ A`,
       `E(B) < E(A)` on every even `C0` tick `tr (2k+1) = bodyRetractionStep u h (tr (2k))` and
       exact odd isometric reset `tr (2(k+1)) = U_reset (tr (2k+1))`, with ZERO existentials):
       - on `ℍ ≅ S³ ≅ SU(2)` for every unit `u, A` with `0 < |⟪u, A⟫| < 1` and `0 < h ≤ 2`,
         explicitly bound to `quatLeftIsom (A * star B)`;
       - in `SO(D)` (`2 ≤ D`) for every unit `A = c₀ • e₀ + s₀ • e₁` in `span{e₀, e₁}` with
         `c₀^2 + s₀^2 = 1`, `0 < |c₀| < 1`, and `0 < h ≤ 2`, explicitly bound to
         `planarRot01Mat D (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)` (`IsOrthogonal` & `det = 1`);
     - Constructively realizes 3-slot operator composition (`threeBandTraj` composing `gaugeRot01 D`,
       `gaugeRot12 D` — both certified `IsOrthogonal` and `det = 1` — and `bodyRetractionStep e₀ h`
       for `3 ≤ D`, `0 < h ≤ 2`), preserving the unit sphere, exhibiting non-Abelian commutator
       separation (`‖e₂ - e₁‖ = √2 > 0`), AND driving a concrete non-stationary 4-tick trajectory
       `(slot 2, slot 0, slot 1, slot 2)` from `x₀ = (3/5) e₀ + (4/5) e₁` where every operator slot
       moves the state non-trivially and slot `2` (`bodyRetractionStep`) strictly lowers
       `nematicEnergy e₀` in both `posBasin e₀` and `negBasin e₀`.
   - **(b3) Exact `L`-layer compositional unrolling, discrete Lipschitz stability for fixed-isometry depth stepping, & true continuous-depth `O(1/N)` ODE convergence limit:**
     - **(b3a)** Exact `L`-layer unrolling `clockSwitchedTraj h F U x₀ L = layerCompose L ... x₀`,
       unit-sphere invariance, and `(1 + h_ℓ * L_lip)` one-step Lipschitz stability via
       `LoheContinuousDepthLimit.normalizedResidualUpdate_dist_le_of_lipschitz`;
     - **(b3b)** Discrete Lipschitz trajectory stability & conditional inverse-depth tracking bound
       for arbitrary (possibly fixed, non-shrinking) isometries `U N n : E ≃ₗᵢ[ℝ] E`:
       `dist (approx N N) (reference N N) ≤ (τ * Real.exp L_lip) / (N : ℝ)` (`1 ≤ N`) and
       `Tendsto ... atTop (nhds 0)` conditional on an `O(1/N²)` local reference defect;
     - **(b3c)** Genuine **continuous-depth `O(1/N)` ODE convergence limit** (at `U = refl`,
       pure retraction-Euler steps) against ANY exact unit-sphere integral curve `curve : ℝ → E`
       satisfying `curve (t + h) = curve t + ∫ s in t..t+h, field s (curve s)` with uniform field
       bound `M_bound`, uniform Lipschitz `L_lip`, and linear along-trajectory field variation
       `K_var`, directly invoking `LoheContinuousDepthLimit.normalizedResidualUpdate_ode_localError_le`
       to prove `dist (approx N N) (curve 1) ≤ (((1/2) * M_bound^2 + K_var / 2) * Real.exp L_lip) / N`
       and `Tendsto (fun N => dist (approx N N) (curve 1)) atTop (nhds 0)` (witnessed non-degenerately
       in Witness 4 with strictly positive finite-`N` error `0 < dist (approx N 1) (curve (1/N))` for all `N ≥ 1`!).

2. **Iterative FoldCore Oscillator Settling Time, Continuous-Time Lohe ODE Rooting, & Outer-Slot Conservation
   (`iterative_foldcore_oscillator_settling_time`, `.rooted` via `BridgeLohe.loheRHS`):**
   - **(a) Guaranteed halting, continuous-time sphere gradient / `m = 4` `loheRHS` ODE rooting, strict energy descent & affine `CoherenceCapital` ascent:**
     Over `m` competing candidates `cand : Fin m → Fin D_in → ℝ` against inner query `q_in` with
     `MotherPrimitive` bond energies `E_j = candidateBondEnergy q_in (cand j) = -⟪q_in, cand j⟫`,
     drives `s_j = -E_j`, spectral gap `HasSpectralGap s w r Δ` (`s_w - s_r = Δ > 0`,
     `∀ k ≠ w, s_k ≤ s_r`), positive prior `IsPosProb p₀`, and step size `η > 0`:
     - The iterative unit-sphere retraction-competition loop `oscAmpTraj p₀ η s` (using
       `NormalizedResidualRetraction.sphereRetraction`) stays on `‖a(t)‖ = 1` with strictly positive
       probabilities `oscProbTraj p₀ η s t j = p₀ j * exp(t η s_j) / Z_t` (`IsPosProb`), zero
       divergence, and zero oscillation;
     - **Continuous-time sphere gradient & genuine `loheRHS` Spine rooting (`(a2)`):**
       - For EVERY `m`, `oscAmpTraj p₀ η s t` is the **exact stroboscopic time-`(t * η / 2)` sample**
         of the continuous-time unit-sphere curve `oscContAmp p₀ s τ` satisfying
         `HasDerivAt (oscContAmp p₀ s) (tangentProj (oscContAmp p₀ s τ) (diagVec s (oscContAmp p₀ s τ))) τ`
         (spherical gradient flow of `-(1/2) ⟪a, diag(s) a⟫`);
       - At `m = 4` on `ℍ ≅ S³ ≅ SU(2)`, `oscContQuat p₀ s τ = fin4ToQuat (oscContAmp p₀ s τ)`
         has unit norm `‖oscContQuat p₀ s τ‖ = 1`, matches `fin4ToQuat (oscAmpTraj p₀ η s t)` at
         `τ = (t : ℝ) * η / 2`, and satisfies the **exact independent upstream Lohe ODE**
         `HasDerivAt (oscContQuat p₀ s) (loheRHS (oscContQuat p₀ s τ) (-diagQuat s (oscContQuat p₀ s τ))) τ`!
     - Every winner-to-competitor ratio `p_w(t) / p_k(t)` (`k ≠ w`) grows strictly geometrically
       by `exp(η (s_w - s_k)) > 1` at every tick `t` (with exact runner-up factor `exp(η Δ)`);
     - `p_w(t)` strictly increases at every tick `t` and converges to `1` (`p_k(t) → 0` for `k ≠ w`),
       guaranteeing finite-tick entry and permanent retention above every `1 - ε` (`ε ∈ (0, 1)`);
     - Mean energy `meanCandidateEnergy q_in cand (p(t))` strictly descends at every tick `t` to
       `candidateBondEnergy q_in (cand w)`;
     - `thinkingCoherenceCapital = energyReserveCapital meanCandidateEnergy E_ceil ρ` (`ρ > 0`, the
       exact affine reserve `ρ * (E_ceil - Ē)`) strictly ascends at every tick `t`, certifying
       `CapitalLegal`, `CertifiedStep`, exact telescoping `production`, and positivity whenever
       `∀ j, E_j < E_ceil`.
   - **(b) Sharp two-sided adaptive settling time (`T_settle = Θ(1 / Δ)`) & margin separation:**
     - Exact minimal halting tick `T_star := settlingTime p₀ η s w ε` (`∀ t ≥ T_star, 1 - ε ≤ p_w(t)`
       and `∀ t < T_star, p_w(t) < 1 - ε`) obeys BOTH:
       - sharp upper bound `T_star ≤ Nat.ceil (settleTimeUpperReal p₀ w η Δ ε)`, AND
       - sharp lower bound `settleTimeLowerReal p₀ w r η Δ ε ≤ (T_star : ℝ)`,
       collapsing to exact equality `T_star = Nat.ceil (settleTimeUpperReal p₀ w η Δ ε)` whenever
       all non-winners tie at `s_r` (and unconditionally when `m = 2`);
     - Comparing easy vs. hard queries (`0 < Δ_hard < Δ_easy`): proves an explicit finite-`ε`
       strict tick separation criterion (`max 0 (τ_upper_easy) + 1 ≤ τ_lower_hard → T_easy < T_hard`),
       universal small-`ε` strict separation (`∃ ε₀ ∈ (0, 1), ∀ ε ∈ (0, ε₀), T_easy < T_hard`),
       and unconditional monotonicity `T_easy ≤ T_hard` for matched uniform-gap competitors;
     - Proves exact `Θ(1 / Δ)` sandwich `c_lo / Δ ≤ T_star < c_hi / Δ + 1` (hence
       `c_lo ≤ Δ * T_star < c_hi + Δ`) whenever `p₀ w / (p₀ w + p₀ r) < 1 - ε`, AND exact
       divergence `Tendsto (fun Δ => (T_star Δ : ℝ)) (nhdsWithin 0 (Set.Ioi 0)) atTop` for **ANY**
       candidate family `(q_fam Δ, cand_fam Δ)` with spectral gap `Δ > 0` (plus concrete existence
       via `gapFamilyCand`).
   - **(c) Structural FoldCore outer-slot conservation during iterative settling:**
     - **(c1)** Defines the block-diagonal `GaugeFoldState` lift
       `innerFoldLift g_in := ⟨innerSlotLift g_in.R, concatVec 0 g_in.z⟩`, proving exact monoid
       homomorphism compatibility with `gaugeFoldId`, `gaugeFoldComp`, and `gaugeFoldList`, exact
       zero drift `outerSlot H_fin = h_out` on any outer context
       `h_out = gaugeFoldAction (gaugeFoldList fold_hist) x_ctx`, unconditional outer-probe
       `MotherPrimitive.motherEnergy` conservation on BOTH `(G_T.R, H_init)` AND `(1, H_fin)`,
       and separately `IsOrthogonal` preservation for orthogonal inner packets;
     - **(c2)** Embeds the exact iterative thinking trajectory of Parts (a)–(b) as `jointThinkingState`
       via `innerFoldLift ⟨oscStepDiag p₀ η s t, 0⟩`, proving across EVERY tick `T : ℕ`
       (including `T = settlingTime`): exact `outerSlot H_T = h_out` (zero drift), exact
       `innerSlot H_T = (oscAmpTraj p₀ η s T).ofLp` with `euclidNorm (innerSlot H_T) = 1`, exact
       outer-probe `MotherPrimitive.motherEnergy` conservation `-⟪p_out, h_out⟫`, and simultaneous
       inner-slot winner `MotherPrimitive.motherEnergy` descent to
       `-(oscAmpTraj p₀ η s T w) ≤ -√(1 - ε)` for all `T ≥ settlingTime`.

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes standalone mathematical laws motivated by
  `LM-ARCH-V3` Global Invariants #1 and #5. No formal equivalence between these Lean definitions
  and any Python implementation, neural network architecture, or empirical benchmark is proved here.
- **Theorem 1 scope & honest separation boundary:**
  - **Dissipative strict-Lyapunov vs. isometric escape (NOT autonomous vs. clock-switched alone):**
    Part (a1) characterizes discrete autonomous maps satisfying `IsStrictLyapunovOn S E step`.
    Autonomous non-dissipative isometries inside `clockSwitchedTraj` — e.g. constant `h ≡ 0,
    U ≡ planarRot01Mat D (-1) 0` (rotation by `π`, `det = 1`), or constant `h₀ > 0, U ≡ rot(π)` —
    are outside `IsStrictLyapunovOn` and CAN themselves cross basins and form 2-cycles
    (`x₀ → -x₀ → x₀`) without time-varying schedules. What Theorem 1 proves is that NO autonomous
    strict-Lyapunov dissipative map (such as `bodyRetractionStep u h` for `0 < h ≤ 2` or any
    continuous gradient flow) can ever form a nontrivial cycle or cross an energy barrier, whereas
    composing dissipative `C0` settling with non-dissipative `SO(D)` / `SU(2)` isometric transport
    recovers BOTH strict intra-basin energy descent AND inter-basin barrier crossing / exact 2-cycles.
  - **Assumed vs. derived basin invariance:** In abstract Part (a1) conjunct 8, forward invariance
    `∀ x ∈ B, step x ∈ B`, sublevel inclusion, disjointness, and fixed-point uniqueness are assumed
    hypotheses (from which return-to-`x_star` and strict off-`x_star` descent follow); in concrete
    Part (a3), forward invariance, sublevel inclusion, disjointness, and unique fixed points `±u`
    of `posBasin u` and `negBasin u` are all *derived* from `bodyRetractionStep u h` (`0 < h ≤ 2`).
  - **Operator-composition slots (no timescale model):** `threeBandTraj` composes three distinct
    unit-sphere operators (`gaugeRot01 D`, `gaugeRot12 D`, `bodyRetractionStep e₀ h`) indexed by
    `Fin 3`; the slot index carries no quantitative frequency or timescale separation.
  - **Sharpness & flat-ambient rooting in `(a3)`:** `IsStrictLyapunovOn` holds strictly for
    `0 < h ≤ 2` and fails for EVERY `h > 2` (proved explicitly on `ℍ`). On `EuclideanSpace ℝ (Fin D)`,
    `nematicEnergy` matches `(1/2) * MotherPrimitive.motherEnergy` via the 2-site
    `procrustesBondCoupling` + `embedRectToComplex` flat-ambient embedding with rank-1 symmetric
    (non-unitary / non-orthogonal) link `Matrix.vecMulVec u.ofLp u.ofLp` and identical state `x` on
    both sites; on `ℍ ≅ S³ ≅ SU(2)`, Part (a3) certifies the genuine single-site induced-metric
    constrained gradient `-t = loheRHS q (-(⟪u, q⟫) • u)` (no coupled multi-site `SU(2)` global
    ODE convergence is claimed).
  - **Depth-limit boundary in `(b3)`:** Part (b3b) with arbitrary fixed (non-shrinking) isometries
    `U N n` is a *discrete Lipschitz trajectory stability & conditional tracking bound* (a fixed
    non-identity `U` produces `O(1)` per-step jumps relative to a continuous curve). Part (b3c)
    specializes to `U = refl` (pure retraction-Euler steps) and proves the true conditional
    continuous-depth `O(1/N)` ODE convergence limit against any supplied exact unit-sphere integral
    curve via `LoheContinuousDepthLimit.normalizedResidualUpdate_ode_localError_le`.
  - **Bundled mathematical conjuncts:** Parts (a1), (a2a), (b2a), and (b3) are general mathematical
    theorems bundled alongside the Spine-rooted `Kuramoto` `(a2b)` and `loheRHS` `(a3c)` clauses.
- **Theorem 2 scope:**
  - **Drive generality & affine capital:** `candidateDrive q_in cand j = dotProduct q_in (cand j)`
    realizes arbitrary drive vectors `s : Fin m → ℝ` (e.g., at `D_in = 1`, `q_in = ![1]`,
    `cand j = ![s j]`), so `MotherPrimitive` does not restrict `s`; Parts (a)–(b) apply to any
    gapped drive vector `s`. `thinkingCoherenceCapital` is the exact affine reserve
    `ρ * (E_ceil - meanCandidateEnergy q_in cand p)` (`ρ > 0`), from which `CapitalLegal`,
    `CertifiedStep`, and telescoping `production` follow directly from strict descent of `Ē`.
  - **Deterministic dynamics & `loheRHS` rooting:** Models deterministic discrete-time
    multiplicative-retraction competition (`oscAmpTraj` / `oscProbTraj`) with fixed positive prior
    `IsPosProb p₀`, fixed step size `η > 0`, and static drives `s` (no stochastic noise, online
    plasticity, or dynamic error probability). The genuine Spine rooting of Theorem 2 is the exact
    stroboscopic equivalence of `oscAmpTraj` to the continuous-time sphere gradient flow `oscContAmp`,
    which at `m = 4` on `ℍ ≅ S³ ≅ SU(2)` solves the independent upstream Lohe ODE `loheRHS` exactly.
  - **Discrete quantization in `(b)`:** Strict tick separation `T_easy < T_hard` for discrete `Nat`
    halting times requires either `max 0 (τ_upper_easy) + 1 ≤ τ_lower_hard` or sufficiently small
    `ε ∈ (0, ε₀)`.
  - **Structural conservation & trajectory replay in `(c)`:** Both `candidateBondEnergy` and the
    `(c1)`/`(c2)` probe energies use the 2-site `procrustesBondCoupling` + `embedRectToComplex`
    flat-ambient embedding. Outer-slot conservation under `concatVec p_out 0` is structural from
    the block-diagonal `I_outer ⊕ M_in` decomposition (the outer probe is orthogonal to the inner
    block, and `h_out` can be any vector, e.g. via `fold_hist = []`). In `(c2)`, `oscStepDiag p₀ η s t`
    is a non-orthogonal diagonal rescaling matrix (for `Δ > 0`) parameterized by the trajectory
    partition normalization factors — it embeds/replays the `oscAmpTraj` trace inside `GaugeFoldState`
    as a diagnostic lift rather than autonomous closed-loop state feedback, while preserving
    `euclidNorm (innerSlot H_t) = 1` and exact zero outer-slot drift.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.Ascent
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.KuramotoFlowGlobal
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.NormalizedResidualRetraction
import Foundation.Rung0_Substrate.LoheContinuousDepthLimit
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth
import Foundation.Rung0_Substrate.CoherenceCapitalPlatonicLohe
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.FoldCoreGaugeCapitalBridge
import Foundation.Rung0_Substrate.ContinuousCurveFiberSymbolicTransport

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.TimeAsDepthAndAdaptiveSettling

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.CertifiedCoherenceGrowth
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.SemanticManifoldBridge
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.FoldCoreGaugeCapitalBridge
open Foundation.Rung0.ContinuousCurveFiberSymbolicTransport
open Filter Finset Matrix NormedSpace
open scoped BigOperators Matrix RealInnerProductSpace Quaternion Topology

/-! ============================================================================
    SECTION 0 — SHARED CORE HELPERS
    ============================================================================ -/

section SharedHelpers

private lemma trace_colVec_eq_dot {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.trace (Mᵀ * (colVec v * (colVec u)ᵀ)) = dotProduct v (M *ᵥ u) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply,
    colVec, Matrix.of_apply, Fin.sum_univ_one, dotProduct, Matrix.mulVec]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun b _ => by ring

private lemma motherEnergy_colVec_eq {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) M)
        ![embedRectToComplex (colVec v), embedRectToComplex (colVec u)]
      = -dotProduct v (M *ᵥ u) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 (colVec u) (colVec v)).1 M
  rw [hm.2, trace_colVec_eq_dot]

private lemma euclideanSpace_inner_eq_dot {D : ℕ} (x y : EuclideanSpace ℝ (Fin D)) :
    inner ℝ x y = dotProduct x.ofLp y.ofLp := by
  rw [PiLp.inner_apply]
  unfold dotProduct
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [RCLike.inner_apply, conj_trivial]
  ring

private lemma euclideanSpace_norm_eq_euclidNorm {D : ℕ} (x : EuclideanSpace ℝ (Fin D)) :
    ‖x‖ = euclidNorm x.ofLp := by
  unfold euclidNorm
  have hsq : ‖x‖ ^ 2 = dotProduct x.ofLp x.ofLp := by
    rw [← real_inner_self_eq_norm_sq, euclideanSpace_inner_eq_dot]
  rw [← hsq, Real.sqrt_sq (norm_nonneg x)]

private lemma dotProduct_vecMulVec_self {D : ℕ} (u x : Fin D → ℝ) :
    dotProduct x (Matrix.vecMulVec u u *ᵥ x) = (dotProduct u x) ^ 2 := by
  simp only [dotProduct, Matrix.mulVec, Matrix.vecMulVec_apply]
  have h1 : ∀ i : Fin D, x i * ∑ j : Fin D, u i * u j * x j
      = (u i * x i) * ∑ j : Fin D, u j * x j := fun i => by
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  simp_rw [h1, ← Finset.sum_mul, sq]

private lemma quat_norm_eq_one_of_normSq {q : ℍ} (h : Quaternion.normSq q = 1) : ‖q‖ = 1 := by
  have hsq : ‖q‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self, h]
  nlinarith [norm_nonneg q]

private lemma quat_mul_star_self_unit {q : ℍ} (hq : ‖q‖ = 1) : q * star q = 1 := by
  have hns : Quaternion.normSq q = 1 := by
    rw [← Quaternion.inner_self, real_inner_self_eq_norm_sq, hq]; norm_num
  rw [Quaternion.self_mul_star, hns, Quaternion.coe_one]

private lemma quat_star_mul_self_unit {q : ℍ} (hq : ‖q‖ = 1) : star q * q = 1 := by
  have hns : Quaternion.normSq q = 1 := by
    rw [← Quaternion.inner_self, real_inner_self_eq_norm_sq, hq]; norm_num
  rw [Quaternion.star_mul_self, hns, Quaternion.coe_one]

private lemma isConstrainedGradientFor_unique {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {f : E → ℝ} {x t₁ t₂ : E}
    (h₁ : InnerProductSpace.IsConstrainedGradientFor f x t₁)
    (h₂ : InnerProductSpace.IsConstrainedGradientFor f x t₂) :
    t₁ = t₂ := by
  have hdiff_tan : inner ℝ x (t₁ - t₂) = 0 := by
    rw [inner_sub_right, h₁.1, h₂.1, sub_zero]
  have key : ∀ v : E, inner ℝ x v = 0 → inner ℝ (t₁ - t₂) v = 0 := by
    intro v hv
    rw [inner_sub_left, h₁.2 v hv, h₂.2 v hv, sub_self]
  exact sub_eq_zero.mp ((inner_self_eq_zero (𝕜 := ℝ)).mp (key _ hdiff_tan))

end SharedHelpers

/-! ============================================================================
    SECTION 1 — THEOREM 1: AUTONOMOUS LYAPUNOV CEILING VS. MULTI-BAND `C0 ↔ C2`
    DEPTH EXPRESSIVITY (`MotherPrimitive`, `Kuramoto`, `BridgeLohe`,
    `NormalizedResidualRetraction`, `LoheContinuousDepthLimit`)
    ============================================================================ -/

section AutonomousVsMultiband

/-- A discrete autonomous transition map `step` is strictly Lyapunov on an invariant set `S`
with respect to energy `E` if `step` maps `S` into `S`, never increases `E`, and strictly
decreases `E` on every non-fixed state `step x ≠ x`. -/
def IsStrictLyapunovOn {X : Type*} (S : Set X) (E : X → ℝ) (step : X → X) : Prop :=
  ∀ x ∈ S, step x ∈ S ∧ E (step x) ≤ E x ∧ (step x ≠ x → E (step x) < E x)

/-- Iterated autonomous trajectory `t ↦ step^[t] x₀`. -/
def iterTraj {X : Type*} (step : X → X) (x₀ : X) (t : ℕ) : X :=
  step^[t] x₀

/-- Strict sublevel set `{x ∈ S | E x < c}`. -/
def sublevelSet {X : Type*} (S : Set X) (E : X → ℝ) (c : ℝ) : Set X :=
  {x ∈ S | E x < c}

/-- Unit sphere `{x : E | ‖x‖ = 1}` in a normed space `E`. -/
def unitSphereSet (E : Type*) [NormedAddCommGroup E] : Set E :=
  {x : E | ‖x‖ = 1}

/-- U(1) diagonal 1×1 matrix state tuple `i ↦ [e^{i φ_i}]` consumed by `MotherPrimitive.motherEnergy`. -/
noncomputable def u1MatrixState {n : ℕ} (φ : EuclideanSpace ℝ (Fin n)) :
    Fin n → Matrix (Fin 1) (Fin 1) ℂ :=
  fun i => !![Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)]

/-- Untwisted reciprocal 1×1 U(1) connection `R_{ij} = [e^{i·0}] = 1`. -/
noncomputable def u1UntwistedConn {n : ℕ} :
    Fin n → Fin n → Matrix (Fin 1) (Fin 1) ℂ :=
  fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)]

/-- Double-well symmetric nematic alignment energy `E_nem(u; x) = -(1/2) * ⟪u, x⟫^2` on any
real inner-product space `E`. On `EuclideanSpace ℝ (Fin D)` this is `(1/2)` times
`MotherPrimitive.motherEnergy` on `procrustesBondCoupling` with symmetric link `u uᵀ`. -/
noncomputable def nematicEnergy {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u x : E) : ℝ :=
  -(1 / 2 : ℝ) * (inner ℝ u x) ^ 2

/-- Spherical tangent descent field of `nematicEnergy u`:
`F_body(u; x) = tangentProj x (⟪u, x⟫ • u) = ⟪u, x⟫ • u - ⟪u, x⟫^2 • x`.
On `ℍ ≅ S³ ≅ SU(2)` this equals `loheRHS x (-(⟪u, x⟫) • u)` identically. -/
noncomputable def nematicBodyField {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u x : E) : E :=
  tangentProj x ((inner ℝ u x) • u)

/-- `C0` reciprocal `BODY` retraction-Euler settle step:
`normalizedResidualUpdate h (nematicBodyField u) x = sphereRetraction x (h • nematicBodyField u x)`. -/
noncomputable def bodyRetractionStep {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u : E) (h : ℝ) (x : E) : E :=
  normalizedResidualUpdate h (nematicBodyField u) x

/-- Positive sublevel basin `{x ∈ S(E) | ⟪u, x⟫ > 0}` around `+u`. -/
def posBasin {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (u : E) : Set E :=
  {x ∈ unitSphereSet E | 0 < inner ℝ u x}

/-- Negative sublevel basin `{x ∈ S(E) | ⟪u, x⟫ < 0}` around `-u`. -/
def negBasin {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (u : E) : Set E :=
  {x ∈ unitSphereSet E | inner ℝ u x < 0}

/-- Single clock-switched `(C0, C2)` step at clock phase `ℓ`: a `C0` sphere retraction-Euler
step followed by a `C2` directional linear isometry `U ℓ : E ≃ₗᵢ[ℝ] E`. -/
noncomputable def clockSwitchedStep {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (h : ℕ → ℝ) (F : ℕ → E → E) (U : ℕ → (E ≃ₗᵢ[ℝ] E)) (ℓ : ℕ) (x : E) : E :=
  U ℓ (normalizedResidualUpdate (h ℓ) (F ℓ) x)

/-- Iterated clock-switched trajectory over a shared Hilbert state space `E`. -/
noncomputable def clockSwitchedTraj {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (h : ℕ → ℝ) (F : ℕ → E → E) (U : ℕ → (E ≃ₗᵢ[ℝ] E)) (x₀ : E) : ℕ → E
  | 0 => x₀
  | t + 1 => clockSwitchedStep h F U t (clockSwitchedTraj h F U x₀ t)

/-- `L`-layer feedforward composition `layer (L - 1) ∘ ... ∘ layer 0` applied to `x₀`. -/
def layerCompose {X : Type*} : (L : ℕ) → (ℕ → X → X) → X → X
  | 0, _, x₀ => x₀
  | L + 1, layer, x₀ => layer L (layerCompose L layer x₀)

/-- `SU(2) ≅ S³` left-multiplication linear isometry `q ↦ g * q` on `ℍ` for any unit quaternion `g`. -/
noncomputable def quatLeftIsom (g : ℍ) (hg : ‖g‖ = 1) : ℍ ≃ₗᵢ[ℝ] ℍ where
  toFun q := g * q
  map_add' q₁ q₂ := mul_add g q₁ q₂
  map_smul' r q := by
    simp only [RingHom.id_apply]
    exact Algebra.mul_smul_comm r g q
  invFun q := star g * q
  left_inv q := by
    change star g * (g * q) = q
    rw [← mul_assoc, quat_star_mul_self_unit hg, one_mul]
  right_inv q := by
    change g * (star g * q) = q
    rw [← mul_assoc, quat_mul_star_self_unit hg, one_mul]
  norm_map' q := by
    change ‖g * q‖ = ‖q‖
    rw [norm_mul, hg, one_mul]

/-- Orthogonal matrix linear isometry `x ↦ toLp 2 (Q *ᵥ x.ofLp)` on `EuclideanSpace ℝ (Fin D)`
for any `Q ∈ O(D)`. -/
noncomputable def orthMatIsom {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : IsOrthogonal Q) :
    EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D) where
  toFun x := WithLp.toLp 2 (Q *ᵥ x.ofLp)
  map_add' x y := by
    ext i
    simp [Matrix.mulVec_add]
  map_smul' r x := by
    ext i
    simp [Matrix.mulVec_smul]
  invFun x := WithLp.toLp 2 (Qᵀ *ᵥ x.ofLp)
  left_inv x := by
    ext i
    change (Qᵀ *ᵥ (Q *ᵥ x.ofLp)) i = x i
    rw [Matrix.mulVec_mulVec, hQ.1, Matrix.one_mulVec]
  right_inv x := by
    ext i
    change (Q *ᵥ (Qᵀ *ᵥ x.ofLp)) i = x i
    rw [Matrix.mulVec_mulVec, hQ.2, Matrix.one_mulVec]
  norm_map' x := by
    rw [euclideanSpace_norm_eq_euclidNorm, euclideanSpace_norm_eq_euclidNorm]
    exact orth_preserves_euclidNorm hQ.1 x.ofLp

/-- Explicit planar `(0, 1)` rotation matrix in `SO(D)` (`2 ≤ D`, `c^2 + s^2 = 1`) sending
`e₀ ↦ c e₀ + s e₁`, `e₁ ↦ -s e₀ + c e₁`, and fixing all coordinates `i ≥ 2`. -/
def planarRot01Mat (D : ℕ) (c s : ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.of fun i j =>
    if i.val = 0 ∧ j.val = 0 then c
    else if i.val = 0 ∧ j.val = 1 then -s
    else if i.val = 1 ∧ j.val = 0 then s
    else if i.val = 1 ∧ j.val = 1 then c
    else if i.val ≥ 2 ∧ i = j then 1
    else 0

lemma isOrthogonal_planarRot01Mat {D : ℕ} (hD : 2 ≤ D) {c s : ℝ} (hcs : c ^ 2 + s ^ 2 = 1) :
    IsOrthogonal (planarRot01Mat D c s) := by
  have hmul : ∀ a b a' b' : ℝ, a * a' - b * b' = 1 → a * b' + b * a' = 0 →
      planarRot01Mat D a b * planarRot01Mat D a' b' = 1 := by
    intro a b a' b' h1 h0
    have hD0 : 0 < D := by omega
    have hD1 : 1 < D := by omega
    ext i j
    rw [Matrix.mul_apply, Matrix.one_apply]
    by_cases hi0 : i.val = 0
    · have hsum : (∑ k : Fin D, planarRot01Mat D a b i k * planarRot01Mat D a' b' k j)
          = planarRot01Mat D a b i ⟨0, hD0⟩ * planarRot01Mat D a' b' ⟨0, hD0⟩ j +
            planarRot01Mat D a b i ⟨1, hD1⟩ * planarRot01Mat D a' b' ⟨1, hD1⟩ j := by
        have hne : (⟨0, hD0⟩ : Fin D) ≠ ⟨1, hD1⟩ :=
          fun h => absurd (congrArg Fin.val h) (by norm_num)
        rw [← Finset.sum_subset (Finset.subset_univ ({⟨0, hD0⟩, ⟨1, hD1⟩} : Finset (Fin D)))]
        · rw [Finset.sum_pair hne]
        · intro k _ hk
          simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
          have hk0 : k.val ≠ 0 := fun h => hk.1 (Fin.ext h)
          have hk1 : k.val ≠ 1 := fun h => hk.2 (Fin.ext h)
          simp [planarRot01Mat, hi0, hk0, hk1]
      rw [hsum]
      by_cases hj0 : j.val = 0
      · have hij : i = j := Fin.ext (by omega)
        simp [planarRot01Mat, hj0, hij]
        linarith
      · by_cases hj1 : j.val = 1
        · have hij : i ≠ j := fun h => by rw [← h] at hj1; omega
          simp [planarRot01Mat, hi0, hj1, hij]
          linarith
        · have hij : i ≠ j := fun h => hj0 (by rw [← h]; exact hi0)
          simp [planarRot01Mat, hi0, hj0, hj1, hij]
    · by_cases hi1 : i.val = 1
      · have hsum : (∑ k : Fin D, planarRot01Mat D a b i k * planarRot01Mat D a' b' k j)
            = planarRot01Mat D a b i ⟨0, hD0⟩ * planarRot01Mat D a' b' ⟨0, hD0⟩ j +
              planarRot01Mat D a b i ⟨1, hD1⟩ * planarRot01Mat D a' b' ⟨1, hD1⟩ j := by
          have hne : (⟨0, hD0⟩ : Fin D) ≠ ⟨1, hD1⟩ :=
            fun h => absurd (congrArg Fin.val h) (by norm_num)
          rw [← Finset.sum_subset (Finset.subset_univ ({⟨0, hD0⟩, ⟨1, hD1⟩} : Finset (Fin D)))]
          · rw [Finset.sum_pair hne]
          · intro k _ hk
            simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
            have hk0 : k.val ≠ 0 := fun h => hk.1 (Fin.ext h)
            have hk1 : k.val ≠ 1 := fun h => hk.2 (Fin.ext h)
            simp [planarRot01Mat, hi1, hk0, hk1]
        rw [hsum]
        by_cases hj0 : j.val = 0
        · have hij : i ≠ j := fun h => by rw [← h] at hj0; omega
          simp [planarRot01Mat, hi1, hj0, hij]
          linarith
        · by_cases hj1 : j.val = 1
          · have hij : i = j := Fin.ext (by omega)
            simp [planarRot01Mat, hj1, hij]
            linarith
          · have hij : i ≠ j := fun h => hj1 (by rw [← h]; exact hi1)
            simp [planarRot01Mat, hi1, hj0, hj1, hij]
      · have hi2 : 2 ≤ i.val := by omega
        have hsum : (∑ k : Fin D, planarRot01Mat D a b i k * planarRot01Mat D a' b' k j)
            = planarRot01Mat D a b i i * planarRot01Mat D a' b' i j := by
          refine Finset.sum_eq_single i ?_ (fun h => absurd (Finset.mem_univ _) h)
          intro k _ hki
          have hik : i ≠ k := hki.symm
          simp [planarRot01Mat, hi0, hi1, hi2, hik]
        rw [hsum]
        by_cases hij : i = j
        · subst hij; simp [planarRot01Mat, hi0, hi1, hi2]
        · simp [planarRot01Mat, hi0, hi1, hi2, hij]
  have htr : (planarRot01Mat D c s)ᵀ = planarRot01Mat D c (-s) := by
    ext i j
    simp only [Matrix.transpose_apply, planarRot01Mat, Matrix.of_apply]
    by_cases hi0 : i.val = 0 <;> by_cases hj0 : j.val = 0 <;>
      by_cases hi1 : i.val = 1 <;> by_cases hj1 : j.val = 1
    all_goals try omega
    all_goals simp [hi0, hj0, hi1, hj1]
    all_goals
      by_cases hij : i = j
      · subst hij; first | omega | rfl
      · have hji : j ≠ i := fun h => hij h.symm
        simp [hij, hji]
  refine ⟨?_, ?_⟩
  · rw [htr]
    exact hmul c (-s) c s (by nlinarith) (by ring)
  · rw [htr]
    exact hmul c s c (-s) (by nlinarith) (by ring)

private lemma planarRot01Mat_mulVec_span {D : ℕ} (hD : 2 ≤ D) (c s a b : ℝ) :
    let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
    let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
    WithLp.toLp 2 (planarRot01Mat D c s *ᵥ (a • e0 + b • e1).ofLp)
      = (c * a - s * b) • e0 + (s * a + c * b) • e1 := by
  dsimp only
  have hD0 : 0 < D := by omega
  have hD1 : 1 < D := by omega
  have hne : (⟨0, hD0⟩ : Fin D) ≠ ⟨1, hD1⟩ :=
    fun h => absurd (congrArg Fin.val h) (by norm_num)
  set e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single (⟨0, hD0⟩ : Fin D) (1 : ℝ)
  set e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single (⟨1, hD1⟩ : Fin D) (1 : ℝ)
  ext i
  change (planarRot01Mat D c s *ᵥ (a • e0 + b • e1).ofLp) i = _
  rw [Matrix.mulVec, dotProduct]
  have hsum : (∑ k : Fin D, planarRot01Mat D c s i k * (a • e0 + b • e1).ofLp k)
      = planarRot01Mat D c s i ⟨0, hD0⟩ * a + planarRot01Mat D c s i ⟨1, hD1⟩ * b := by
    rw [← Finset.sum_subset (Finset.subset_univ ({⟨0, hD0⟩, ⟨1, hD1⟩} : Finset (Fin D)))]
    · rw [Finset.sum_pair hne]
      simp [e0, e1, PiLp.add_apply, PiLp.smul_apply, hne, hne.symm]
    · intro k _ hk
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hk
      simp [e0, e1, PiLp.add_apply, PiLp.smul_apply, hk.1, hk.2]
  rw [hsum]
  by_cases hi0 : i.val = 0
  · have hi_eq : i = ⟨0, hD0⟩ := Fin.ext hi0
    subst hi_eq
    simp [planarRot01Mat, e0, e1, PiLp.add_apply, PiLp.smul_apply, hne]
    ring
  · by_cases hi1 : i.val = 1
    · have hi_eq : i = ⟨1, hD1⟩ := Fin.ext hi1
      subst hi_eq
      simp [planarRot01Mat, e0, e1, PiLp.add_apply, PiLp.smul_apply, hne.symm]
    · have hi_ne0 : i ≠ ⟨0, hD0⟩ := fun h => hi0 (congrArg Fin.val h)
      have hi_ne1 : i ≠ ⟨1, hD1⟩ := fun h => hi1 (congrArg Fin.val h)
      have hi2 : 2 ≤ i.val := by omega
      simp [planarRot01Mat, e0, e1, hi0, hi1, hi2, hi_ne0, hi_ne1, PiLp.add_apply, PiLp.smul_apply]

private lemma isOrthogonal_gaugeRot01_local {D : ℕ} (hD : 3 ≤ D) : IsOrthogonal (gaugeRot01 D) := by
  have heq : gaugeRot01 D = planarRot01Mat D 0 1 := by
    ext i j
    simp only [gaugeRot01, planarRot01Mat, Matrix.of_apply]
    by_cases hi0 : i.val = 0 <;> by_cases hj0 : j.val = 0 <;>
      by_cases hi1 : i.val = 1 <;> by_cases hj1 : j.val = 1
    all_goals try omega
    all_goals simp [hi0, hj0, hi1, hj1]
  rw [heq]
  exact isOrthogonal_planarRot01Mat (by omega) (by norm_num)

private lemma isOrthogonal_gaugeRot12_local {D : ℕ} (hD : 3 ≤ D) : IsOrthogonal (gaugeRot12 D) := by
  have hD1 : 1 < D := by omega
  have hD2 : 2 < D := by omega
  rw [isOrthogonal_iff_transpose_mul_self]
  ext i j
  rw [Matrix.mul_apply, Matrix.one_apply]
  have hsimp : ∀ k : Fin D, (gaugeRot12 D)ᵀ i k * gaugeRot12 D k j =
      gaugeRot12 D k i * gaugeRot12 D k j := fun _ => rfl
  simp_rw [hsimp]
  by_cases hi1 : i.val = 1
  · have hsum : (∑ k : Fin D, gaugeRot12 D k i * gaugeRot12 D k j) =
        gaugeRot12 D ⟨2, hD2⟩ i * gaugeRot12 D ⟨2, hD2⟩ j := by
      refine Finset.sum_eq_single (⟨2, hD2⟩ : Fin D) ?_ (fun h => absurd (Finset.mem_univ _) h)
      intro k _ hk
      have hk2 : k.val ≠ 2 := fun h => hk (Fin.ext h)
      have h03 : ¬ ((k.val = 0 ∨ 3 ≤ k.val) ∧ k = i) := by rintro ⟨h, rfl⟩; omega
      simp [gaugeRot12, hi1, hk2, h03]
    rw [hsum]
    by_cases hj1 : j.val = 1
    · have hij : i = j := Fin.ext (by omega)
      simp [gaugeRot12, hj1, hij]
    · have hij : i ≠ j := fun h => hj1 (by rw [← h]; exact hi1)
      simp [gaugeRot12, hi1, hj1, hij]
  · by_cases hi2 : i.val = 2
    · have hsum : (∑ k : Fin D, gaugeRot12 D k i * gaugeRot12 D k j) =
          gaugeRot12 D ⟨1, hD1⟩ i * gaugeRot12 D ⟨1, hD1⟩ j := by
        refine Finset.sum_eq_single (⟨1, hD1⟩ : Fin D) ?_ (fun h => absurd (Finset.mem_univ _) h)
        intro k _ hk
        have hk1 : k.val ≠ 1 := fun h => hk (Fin.ext h)
        have h03 : ¬ ((k.val = 0 ∨ 3 ≤ k.val) ∧ k = i) := by rintro ⟨h, rfl⟩; omega
        simp [gaugeRot12, hi2, hk1, h03]
      rw [hsum]
      by_cases hj2 : j.val = 2
      · have hij : i = j := Fin.ext (by omega)
        simp [gaugeRot12, hj2, hij]
      · have hij : i ≠ j := fun h => hj2 (by rw [← h]; exact hi2)
        simp [gaugeRot12, hi2, hj2, hij]
    · have hi03 : i.val = 0 ∨ 3 ≤ i.val := by omega
      have hsum : (∑ k : Fin D, gaugeRot12 D k i * gaugeRot12 D k j) =
          gaugeRot12 D i i * gaugeRot12 D i j := by
        refine Finset.sum_eq_single i ?_ (fun h => absurd (Finset.mem_univ _) h)
        intro k _ hki
        have h1i : ¬ (k.val = 1 ∧ i.val = 2) := by omega
        have h2i : ¬ (k.val = 2 ∧ i.val = 1) := by omega
        simp [gaugeRot12, h1i, h2i, hki]
      rw [hsum]
      by_cases hij : i = j
      · subst hij; simp [gaugeRot12, hi1, hi2, hi03]
      · simp [gaugeRot12, hi1, hi2, hi03, hij]

private lemma det_planarRot01Mat {D : ℕ} (hD : 2 ≤ D) {c s : ℝ} (hcs : c ^ 2 + s ^ 2 = 1) :
    (planarRot01Mat D c s).det = 1 := by
  set i0 : Fin D := ⟨0, by omega⟩
  set i1 : Fin D := ⟨1, by omega⟩
  have h01 : i0 ≠ i1 := fun h => absurd (congrArg Fin.val h) (by norm_num)
  set τ : Equiv.Perm (Fin D) := Equiv.swap i0 i1
  have h1_ne_τ : (1 : Equiv.Perm (Fin D)) ≠ τ := by
    intro h
    have hv := congrArg (fun σ : Equiv.Perm (Fin D) => σ i0) h
    simp [τ] at hv
    exact h01 hv
  rw [Matrix.det_apply']
  rw [← Finset.sum_subset (Finset.subset_univ ({1, τ} : Finset (Equiv.Perm (Fin D))))]
  · rw [Finset.sum_pair h1_ne_τ]
    have hprod1 : (∏ i : Fin D, planarRot01Mat D c s ((1 : Equiv.Perm (Fin D)) i) i) = c ^ 2 := by
      rw [← Finset.prod_subset (Finset.subset_univ ({i0, i1} : Finset (Fin D)))]
      · rw [Finset.prod_pair h01]
        simp [planarRot01Mat, i0, i1, sq]
      · intro i _ hi
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
        have hi0 : i.val ≠ 0 := fun h => hi.1 (Fin.ext h)
        have hi1 : i.val ≠ 1 := fun h => hi.2 (Fin.ext h)
        have hi2 : 2 ≤ i.val := by omega
        simp [planarRot01Mat, hi0, hi1, hi2]
    have hprodτ : (∏ i : Fin D, planarRot01Mat D c s (τ i) i) = -(s ^ 2) := by
      rw [← Finset.prod_subset (Finset.subset_univ ({i0, i1} : Finset (Fin D)))]
      · rw [Finset.prod_pair h01]
        have hτ0 : τ i0 = i1 := Equiv.swap_apply_left i0 i1
        have hτ1 : τ i1 = i0 := Equiv.swap_apply_right i0 i1
        rw [hτ0, hτ1]
        simp [planarRot01Mat, i0, i1]; ring
      · intro i _ hi
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
        have hτi : τ i = i := Equiv.swap_apply_of_ne_of_ne hi.1 hi.2
        have hi0 : i.val ≠ 0 := fun h => hi.1 (Fin.ext h)
        have hi1 : i.val ≠ 1 := fun h => hi.2 (Fin.ext h)
        have hi2 : 2 ≤ i.val := by omega
        rw [hτi]; simp [planarRot01Mat, hi0, hi1, hi2]
    have hsign1 : ((Equiv.Perm.sign (1 : Equiv.Perm (Fin D)) : ℤ) : ℝ) = 1 := by simp
    have hsignτ : ((Equiv.Perm.sign τ : ℤ) : ℝ) = -1 := by
      rw [Equiv.Perm.sign_swap h01]; norm_num
    rw [hprod1, hprodτ, hsign1, hsignτ]
    linarith
  · intro σ _ hσ
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hσ
    suffices hprod0 : (∏ i : Fin D, planarRot01Mat D c s (σ i) i) = 0 by
      rw [hprod0, mul_zero]
    by_cases hfix : ∀ i : Fin D, 2 ≤ i.val → σ i = i
    · exfalso
      have hσ0_lt : (σ i0).val < 2 := by
        by_contra hge
        have hge2 : 2 ≤ (σ i0).val := by omega
        have heq : σ i0 = i0 := σ.injective (hfix (σ i0) hge2)
        have hv : (σ i0).val = 0 := congrArg Fin.val heq
        omega
      have hσ1_lt : (σ i1).val < 2 := by
        by_contra hge
        have hge2 : 2 ≤ (σ i1).val := by omega
        have heq : σ i1 = i1 := σ.injective (hfix (σ i1) hge2)
        have hv : (σ i1).val = 1 := congrArg Fin.val heq
        omega
      have hσ0_cases : σ i0 = i0 ∨ σ i0 = i1 := by
        by_cases h0 : (σ i0).val = 0
        · exact Or.inl (Fin.ext h0)
        · exact Or.inr (Fin.ext (show (σ i0).val = 1 by omega))
      have hσ1_cases : σ i1 = i0 ∨ σ i1 = i1 := by
        by_cases h0 : (σ i1).val = 0
        · exact Or.inl (Fin.ext h0)
        · exact Or.inr (Fin.ext (show (σ i1).val = 1 by omega))
      rcases hσ0_cases with hσ0 | hσ0
      · have hσ1 : σ i1 = i1 := hσ1_cases.resolve_left (fun h => h01 (σ.injective (hσ0.trans h.symm)))
        apply hσ.1
        ext x
        by_cases hx0 : x.val = 0
        · have hx : x = i0 := Fin.ext hx0; subst hx; simp [hσ0]
        · by_cases hx1 : x.val = 1
          · have hx : x = i1 := Fin.ext hx1; subst hx; simp [hσ1]
          · simp [hfix x (by omega)]
      · have hσ1 : σ i1 = i0 := hσ1_cases.resolve_right (fun h => h01 (σ.injective (hσ0.trans h.symm)))
        apply hσ.2
        ext x
        by_cases hx0 : x.val = 0
        · have hx : x = i0 := Fin.ext hx0; subst hx; simp [τ, hσ0]
        · by_cases hx1 : x.val = 1
          · have hx : x = i1 := Fin.ext hx1; subst hx; simp [τ, hσ1]
          · have hx_ne0 : x ≠ i0 := fun h => hx0 (congrArg Fin.val h)
            have hx_ne1 : x ≠ i1 := fun h => hx1 (congrArg Fin.val h)
            rw [hfix x (by omega), Equiv.swap_apply_of_ne_of_ne hx_ne0 hx_ne1]
    · push Not at hfix
      obtain ⟨i, hi2, hne⟩ := hfix
      refine Finset.prod_eq_zero (Finset.mem_univ i) ?_
      have hi0 : i.val ≠ 0 := by omega
      have hi1 : i.val ≠ 1 := by omega
      simp [planarRot01Mat, hi0, hi1, hne]

private lemma det_gaugeRot01_local {D : ℕ} (hD : 3 ≤ D) : (gaugeRot01 D).det = 1 := by
  have heq : gaugeRot01 D = planarRot01Mat D 0 1 := by
    ext i j
    simp only [gaugeRot01, planarRot01Mat, Matrix.of_apply]
    by_cases hi0 : i.val = 0 <;> by_cases hj0 : j.val = 0 <;>
      by_cases hi1 : i.val = 1 <;> by_cases hj1 : j.val = 1
    all_goals try omega
    all_goals simp [hi0, hj0, hi1, hj1]
  rw [heq]
  exact det_planarRot01Mat (by omega) (by norm_num)

private lemma det_gaugeRot12_local {D : ℕ} (hD : 3 ≤ D) : (gaugeRot12 D).det = 1 := by
  set i1 : Fin D := ⟨1, by omega⟩
  set i2 : Fin D := ⟨2, by omega⟩
  have h12 : i1 ≠ i2 := fun h => absurd (congrArg Fin.val h) (by norm_num)
  set σ : Equiv.Perm (Fin D) := Equiv.swap i1 i2
  set d : Fin D → ℝ := fun j => if j = i2 then -1 else 1
  have hfac : gaugeRot12 D = (1 : Matrix (Fin D) (Fin D) ℝ).submatrix σ id * Matrix.diagonal d := by
    ext i j
    rw [Matrix.mul_diagonal, Matrix.submatrix_apply, id_eq, Matrix.one_apply]
    by_cases hi1 : i.val = 1
    · have hi : i = i1 := Fin.ext hi1; subst hi
      rw [Equiv.swap_apply_left i1 i2]
      by_cases hj : j = i2
      · subst hj; simp [gaugeRot12, i1, i2, d]
      · have hj2 : j.val ≠ 2 := fun h => hj (Fin.ext h)
        simp [gaugeRot12, i1, i2, hj2, Ne.symm hj]
    · by_cases hi2 : i.val = 2
      · have hi : i = i2 := Fin.ext hi2; subst hi
        rw [Equiv.swap_apply_right i1 i2]
        by_cases hj : j = i1
        · subst hj; simp [gaugeRot12, i1, i2, d, h12]
        · have hj1 : j.val ≠ 1 := fun h => hj (Fin.ext h)
          simp [gaugeRot12, i1, i2, hj1, Ne.symm hj]
      · have hne1 : i ≠ i1 := fun h => hi1 (congrArg Fin.val h)
        have hne2 : i ≠ i2 := fun h => hi2 (congrArg Fin.val h)
        have hi03 : i.val = 0 ∨ 3 ≤ i.val := by omega
        rw [Equiv.swap_apply_of_ne_of_ne hne1 hne2]
        by_cases hij : i = j
        · subst hij; simp [gaugeRot12, hi1, hi2, hi03, d, hne2]
        · simp [gaugeRot12, hi1, hi2, hi03, hij]
  rw [hfac, Matrix.det_mul, Matrix.det_permute σ 1, Matrix.det_one, mul_one, Matrix.det_diagonal]
  have hsign : ((Equiv.Perm.sign σ : ℤ) : ℝ) = -1 := by
    rw [Equiv.Perm.sign_swap h12]; norm_num
  have hprod : (∏ j : Fin D, d j) = -1 := by
    rw [Finset.prod_eq_single i2]
    · simp [d]
    · intro j _ hj; simp [d, hj]
    · intro hm; exact absurd (Finset.mem_univ _) hm
  rw [hsign, hprod]; norm_num

/-- Explicit `SO(D)` (`2 ≤ D`) planar `(0, 1)` rotation linear isometry `planarRot01Isom`. -/
noncomputable def planarRot01Isom {D : ℕ} (hD : 2 ≤ D) (c s : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) :
    EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D) :=
  orthMatIsom (planarRot01Mat D c s) (isOrthogonal_planarRot01Mat hD hcs)

/-- Explicit unit quaternion `g₁ = 4/5 + (3/5) i ∈ SU(2)` transporting `q₀ = 3/5 + (4/5) i` to `qI`. -/
noncomputable def su2EscG1 : ℍ := ⟨4 / 5, 3 / 5, 0, 0⟩

/-- Explicit unit quaternion `g₂ = (4/5) i + (3/5) j ∈ SU(2)` (non-commuting with `su2EscG1`)
transporting `qI` out of abelian `span{1, i}` into `negBasin 1` at `-(4/5) - (3/5) k`. -/
noncomputable def su2EscG2 : ℍ := ⟨0, 4 / 5, 3 / 5, 0⟩

lemma norm_su2EscG1 : ‖su2EscG1‖ = 1 :=
  quat_norm_eq_one_of_normSq (by simp [su2EscG1, Quaternion.normSq_def']; norm_num)

lemma norm_su2EscG2 : ‖su2EscG2‖ = 1 :=
  quat_norm_eq_one_of_normSq (by simp [su2EscG2, Quaternion.normSq_def']; norm_num)

/-- Explicit post-retraction cosine coordinate of `bodyRetractionStep e0 h (c₀ • e0 + s₀ • e1)`. -/
noncomputable def bodyRetractCos (c₀ h : ℝ) : ℝ :=
  c₀ * (1 + h * (1 - c₀ ^ 2)) / Real.sqrt (1 + h ^ 2 * c₀ ^ 2 * (1 - c₀ ^ 2))

/-- Explicit post-retraction sine coordinate of `bodyRetractionStep e0 h (c₀ • e0 + s₀ • e1)`. -/
noncomputable def bodyRetractSin (c₀ s₀ h : ℝ) : ℝ :=
  s₀ * (1 - h * c₀ ^ 2) / Real.sqrt (1 + h ^ 2 * c₀ ^ 2 * (1 - c₀ ^ 2))

/-- Explicit `SO(D)` planar reset rotation cosine resetting `bodyRetractionStep e0 h A` back to `A`. -/
noncomputable def planarResetCos (c₀ s₀ h : ℝ) : ℝ :=
  c₀ * bodyRetractCos c₀ h + s₀ * bodyRetractSin c₀ s₀ h

/-- Explicit `SO(D)` planar reset rotation sine resetting `bodyRetractionStep e0 h A` back to `A`. -/
noncomputable def planarResetSin (c₀ s₀ h : ℝ) : ℝ :=
  s₀ * bodyRetractCos c₀ h - c₀ * bodyRetractSin c₀ s₀ h

lemma planarReset_sq_add_sq {c₀ s₀ : ℝ} (hcs₀ : c₀ ^ 2 + s₀ ^ 2 = 1) (h : ℝ) :
    (planarResetCos c₀ s₀ h) ^ 2 + (planarResetSin c₀ s₀ h) ^ 2 = 1 := by
  have hc_sq : 1 - c₀ ^ 2 = s₀ ^ 2 := by linarith
  have hrad_pos : 0 < 1 + h ^ 2 * c₀ ^ 2 * (1 - c₀ ^ 2) := by
    rw [hc_sq]; positivity
  have hB_sq : (bodyRetractCos c₀ h) ^ 2 + (bodyRetractSin c₀ s₀ h) ^ 2 = 1 := by
    unfold bodyRetractCos bodyRetractSin
    rw [div_pow, div_pow, Real.sq_sqrt (le_of_lt hrad_pos), ← add_div]
    apply (div_eq_one_iff_eq hrad_pos.ne').mpr
    have hs2 : s₀ ^ 2 = 1 - c₀ ^ 2 := by linarith
    calc (c₀ * (1 + h * (1 - c₀ ^ 2))) ^ 2 + (s₀ * (1 - h * c₀ ^ 2)) ^ 2
        = c₀ ^ 2 * (1 + h * (1 - c₀ ^ 2)) ^ 2 + s₀ ^ 2 * (1 - h * c₀ ^ 2) ^ 2 := by ring
      _ = c₀ ^ 2 * (1 + h * (1 - c₀ ^ 2)) ^ 2 + (1 - c₀ ^ 2) * (1 - h * c₀ ^ 2) ^ 2 := by rw [hs2]
      _ = 1 + h ^ 2 * c₀ ^ 2 * (1 - c₀ ^ 2) := by ring
  unfold planarResetCos planarResetSin
  have hfac : (c₀ * bodyRetractCos c₀ h + s₀ * bodyRetractSin c₀ s₀ h) ^ 2
      + (s₀ * bodyRetractCos c₀ h - c₀ * bodyRetractSin c₀ s₀ h) ^ 2
      = (c₀ ^ 2 + s₀ ^ 2) * ((bodyRetractCos c₀ h) ^ 2 + (bodyRetractSin c₀ s₀ h) ^ 2) := by ring
  rw [hfac, hcs₀, hB_sq, mul_one]

/-- Unit-sphere preservation of `bodyRetractionStep u h` for any step size `h : ℝ`. -/
lemma norm_bodyRetractionStep {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u : E) (h : ℝ) {x : E} (hx : ‖x‖ = 1) :
    ‖bodyRetractionStep u h x‖ = 1 := by
  have hx1 : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have htan : inner ℝ (nematicBodyField u x) x = 0 := by
    unfold nematicBodyField tangentProj
    rw [inner_sub_left, real_inner_smul_left, real_inner_smul_left, hx1, mul_one, sub_self]
  exact norm_normalizedResidualUpdate_of_tangent h (nematicBodyField u) x hx1 htan

/-- Unit-norm preservation of the explicit `SU(2)` reset quaternion `A * star (bodyRetractionStep u h A)`. -/
lemma norm_quat_reset (u : ℍ) (h : ℝ) {A : ℍ} (hA : ‖A‖ = 1) :
    ‖A * star (bodyRetractionStep u h A)‖ = 1 := by
  rw [norm_mul, norm_star, hA, norm_bodyRetractionStep u h hA, mul_one]

/-- 3-slot operator-composition step sizes: `0` on `SO(D)` transport slots `0, 1`, `h` on `C0` slot `2`. -/
noncomputable def threeBandH (h : ℝ) (band : ℕ → Fin 3) (t : ℕ) : ℝ :=
  if band t = 2 then h else 0

/-- 3-band (`fast / mid / slow`) directional linear isometries (`gaugeRot01`, `gaugeRot12`, `1`). -/
noncomputable def threeBandU {D : ℕ} (hD : 3 ≤ D) (band : ℕ → Fin 3) (t : ℕ) :
    EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D) :=
  if band t = 0 then orthMatIsom (gaugeRot01 D) (isOrthogonal_gaugeRot01_local hD)
  else if band t = 1 then orthMatIsom (gaugeRot12 D) (isOrthogonal_gaugeRot12_local hD)
  else LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))

/-- 3-band (`fast / mid / slow`) clock-switched trajectory on `EuclideanSpace ℝ (Fin D)` (`3 ≤ D`). -/
noncomputable def threeBandTraj {D : ℕ} (hD : 3 ≤ D) (u : EuclideanSpace ℝ (Fin D)) (h : ℝ)
    (band : ℕ → Fin 3) (x₀ : EuclideanSpace ℝ (Fin D)) : ℕ → EuclideanSpace ℝ (Fin D) :=
  clockSwitchedTraj (threeBandH h band) (fun _ => nematicBodyField u) (threeBandU hD band) x₀

/-! ### Private Lemmas for Theorem 1 -/

private lemma iterTraj_succ {X : Type*} (step : X → X) (x₀ : X) (t : ℕ) :
    iterTraj step x₀ (t + 1) = step (iterTraj step x₀ t) := by
  simp [iterTraj, Function.iterate_succ_apply']

private lemma iterTraj_mem_of_lyap {X : Type*} {S : Set X} {E : X → ℝ} {step : X → X}
    (hL : IsStrictLyapunovOn S E step) {x₀ : X} (hx₀ : x₀ ∈ S) :
    ∀ t : ℕ, iterTraj step x₀ t ∈ S := by
  intro t
  induction t with
  | zero => simpa [iterTraj] using hx₀
  | succ t ih =>
    rw [iterTraj_succ]
    exact (hL _ ih).1

private lemma iterTraj_antitone_energy {X : Type*} {S : Set X} {E : X → ℝ} {step : X → X}
    (hL : IsStrictLyapunovOn S E step) {x₀ : X} (hx₀ : x₀ ∈ S) :
    ∀ {t₁ t₂ : ℕ}, t₁ ≤ t₂ → E (iterTraj step x₀ t₂) ≤ E (iterTraj step x₀ t₁) := by
  intro t₁ t₂ hle
  induction hle with
  | refl => exact le_rfl
  | @step m _ ih =>
    have hmem := iterTraj_mem_of_lyap hL hx₀ m
    rw [iterTraj_succ]
    exact le_trans (hL _ hmem).2.1 ih

private lemma iterTraj_strict_drop_of_move {X : Type*} {S : Set X} {E : X → ℝ} {step : X → X}
    (hL : IsStrictLyapunovOn S E step) {x₀ : X} (hx₀ : x₀ ∈ S) {T : ℕ}
    (hmove : ∃ k < T, iterTraj step x₀ (k + 1) ≠ iterTraj step x₀ k) :
    E (iterTraj step x₀ T) < E x₀ := by
  obtain ⟨k, hkT, hne⟩ := hmove
  have hmem := iterTraj_mem_of_lyap hL hx₀ k
  have hdrop : E (iterTraj step x₀ (k + 1)) < E (iterTraj step x₀ k) := by
    rw [iterTraj_succ] at hne ⊢
    exact (hL _ hmem).2.2 hne
  have h1 : E (iterTraj step x₀ T) ≤ E (iterTraj step x₀ (k + 1)) :=
    iterTraj_antitone_energy hL hx₀ (Nat.succ_le_of_lt hkT)
  have h2 : E (iterTraj step x₀ k) ≤ E x₀ :=
    iterTraj_antitone_energy hL hx₀ (Nat.zero_le k)
  linarith

private lemma iterTraj_const_between_of_return {X : Type*} {S : Set X} {E : X → ℝ} {step : X → X}
    (hL : IsStrictLyapunovOn S E step) {x₀ : X} (hx₀ : x₀ ∈ S)
    {t₁ t₂ : ℕ} (_hle : t₁ ≤ t₂) (hret : iterTraj step x₀ t₂ = iterTraj step x₀ t₁) :
    ∀ t : ℕ, t₁ ≤ t → t ≤ t₂ → iterTraj step x₀ t = iterTraj step x₀ t₁ := by
  intro t ht1 ht2
  induction t with
  | zero =>
    have h0 : t₁ = 0 := by omega
    subst h0; rfl
  | succ k ih =>
    by_cases hk : t₁ ≤ k
    · have hik : iterTraj step x₀ k = iterTraj step x₀ t₁ := ih hk (by omega)
      by_contra hne
      have hne_step : step (iterTraj step x₀ k) ≠ iterTraj step x₀ k := by
        rw [← iterTraj_succ step x₀ k, hik]; exact hne
      have hmem := iterTraj_mem_of_lyap hL hx₀ k
      have hdrop : E (iterTraj step x₀ (k + 1)) < E (iterTraj step x₀ k) := by
        rw [iterTraj_succ]; exact (hL _ hmem).2.2 hne_step
      have h1 : E (iterTraj step x₀ t₂) ≤ E (iterTraj step x₀ (k + 1)) :=
        iterTraj_antitone_energy hL hx₀ ht2
      have h2 : E (iterTraj step x₀ k) ≤ E (iterTraj step x₀ t₁) :=
        iterTraj_antitone_energy hL hx₀ hk
      rw [hret] at h1
      linarith
    · have hEq : k + 1 = t₁ := by omega
      rw [hEq]

private lemma iterTraj_const_after_of_strict_return {X : Type*} {S : Set X} {E : X → ℝ}
    {step : X → X} (hL : IsStrictLyapunovOn S E step) {x₀ : X} (hx₀ : x₀ ∈ S)
    {t₁ t₂ : ℕ} (hlt : t₁ < t₂) (hret : iterTraj step x₀ t₂ = iterTraj step x₀ t₁) :
    ∀ t : ℕ, t₁ ≤ t → iterTraj step x₀ t = iterTraj step x₀ t₁ := by
  have hfix : step (iterTraj step x₀ t₁) = iterTraj step x₀ t₁ := by
    have h1 := iterTraj_const_between_of_return hL hx₀ (le_of_lt hlt) hret (t₁ + 1) (by omega) hlt
    rwa [iterTraj_succ] at h1
  intro t ht
  induction ht with
  | refl => rfl
  | @step m _ ih =>
    rw [iterTraj_succ, ih, hfix]

private lemma continuous_gradientFlow_ceiling
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {H : F → ℝ} {φ g : ℝ → F}
    (hH : ∀ t, HasGradientAt H (g t) (φ t))
    (hφ : ∀ t, HasDerivAt φ (-g t) t) :
    (∀ t, HasDerivAt (fun s => H (φ s)) (-‖g t‖ ^ 2) t) ∧
    (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ → H (φ t₂) ≤ H (φ t₁)) ∧
    (∀ t : ℝ, 0 ≤ t → H (φ t) ≤ H (φ 0)) ∧
    (∀ E_barrier : ℝ, H (φ 0) < E_barrier → ∀ t : ℝ, 0 ≤ t → H (φ t) < E_barrier) ∧
    (∀ t₁ t₂ : ℝ, t₁ ≤ t₂ → φ t₂ = φ t₁ → ∀ s ∈ Set.Icc t₁ t₂, φ s = φ t₁) ∧
    (¬ ∃ t₁ t₂ t₃ : ℝ, t₁ < t₂ ∧ t₂ < t₃ ∧ φ t₁ = φ t₃ ∧ φ t₂ ≠ φ t₁) := by
  have hrate : ∀ t, HasDerivAt (fun s => H (φ s)) (-‖g t‖ ^ 2) t :=
    fun t => gradientFlow_hasDerivAt (hH t) (hφ t)
  have hanti : Antitone (fun s => H (φ s)) := by
    refine antitone_of_deriv_nonpos (fun t => (hrate t).differentiableAt) (fun t => ?_)
    rw [(hrate t).deriv]
    exact neg_nonpos_of_nonneg (sq_nonneg ‖g t‖)
  have hconst_ret : ∀ t₁ t₂ : ℝ, t₁ ≤ t₂ → φ t₂ = φ t₁ → ∀ s ∈ Set.Icc t₁ t₂, φ s = φ t₁ := by
    intro t₁ t₂ _hle hret s hs
    rcases eq_or_lt_of_le hs.1 with rfl | ht1s
    · rfl
    · have hHconst : ∀ u ∈ Set.Icc t₁ t₂, H (φ u) = H (φ t₁) := by
        intro u hu
        have h1 : H (φ u) ≤ H (φ t₁) := hanti hu.1
        have h2 : H (φ t₂) ≤ H (φ u) := hanti hu.2
        rw [hret] at h2
        linarith
      have hg0 : ∀ u ∈ Set.Ioo t₁ s, g u = 0 := by
        intro u hu
        have hu_in : u ∈ Set.Ioo t₁ t₂ := ⟨hu.1, lt_of_lt_of_le hu.2 hs.2⟩
        have hev : (fun v => H (φ v)) =ᶠ[𝓝 u] fun _ => H (φ t₁) := by
          filter_upwards [Ioo_mem_nhds hu_in.1 hu_in.2] with v hv
          exact hHconst v ⟨le_of_lt hv.1, le_of_lt hv.2⟩
        have hHderiv0 : deriv (fun v => H (φ v)) u = 0 := by
          rw [Filter.EventuallyEq.deriv_eq hev, deriv_const]
        rw [(hrate u).deriv] at hHderiv0
        exact norm_eq_zero.mp (by nlinarith [sq_nonneg ‖g u‖])
      -- Apply MVT to scalar projection `u ↦ ⟪φ u - φ t₁, φ s - φ t₁⟫` on `[t₁, s]`
      let w : F := φ s - φ t₁
      let ψ : ℝ → ℝ := fun u => inner ℝ (φ u - φ t₁) w
      have hψ_deriv : ∀ u, HasDerivAt ψ (inner ℝ (-g u) w) u := fun u => by
        have hsub : HasDerivAt (fun v => φ v - φ t₁) (-g u) u := (hφ u).sub_const (φ t₁)
        have hdual : HasFDerivAt (fun v : F => inner ℝ v w)
            (InnerProductSpace.toDual ℝ F w) (φ u - φ t₁) := by
          have hclm := (InnerProductSpace.toDual ℝ F w).hasFDerivAt (x := φ u - φ t₁)
          convert hclm using 1
          ext v
          rw [InnerProductSpace.toDual_apply_apply, real_inner_comm]
        have hcomp := hdual.comp_hasDerivAt u hsub
        rw [InnerProductSpace.toDual_apply_apply, real_inner_comm] at hcomp
        exact hcomp
      obtain ⟨c, hc_mem, hc_eq⟩ := exists_deriv_eq_slope ψ ht1s
        (fun u _ => (hψ_deriv u).continuousAt.continuousWithinAt)
        (fun u _ => (hψ_deriv u).differentiableAt.differentiableWithinAt)
      have hc_deriv0 : deriv ψ c = 0 := by
        rw [(hψ_deriv c).deriv, hg0 c hc_mem, neg_zero, inner_zero_left]
      rw [hc_deriv0] at hc_eq
      have hψs0 : ψ s = 0 := by
        have hψt1 : ψ t₁ = 0 := by simp [ψ]
        have hden : s - t₁ ≠ 0 := sub_ne_zero.mpr (ne_of_gt ht1s)
        have hnum : ψ s - ψ t₁ = 0 := (div_eq_zero_iff.mp hc_eq.symm).resolve_right hden
        linarith
      have hwnorm0 : ‖w‖ ^ 2 = 0 := by
        rw [← real_inner_self_eq_norm_sq]; exact hψs0
      exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hwnorm0))
  refine ⟨hrate, fun t₁ t₂ hle => hanti hle, fun t ht => hanti ht,
    fun E_bar hlt t ht => lt_of_le_of_lt (hanti ht) hlt, hconst_ret, ?_⟩
  rintro ⟨t₁, t₂, t₃, h12, h23, h13, hne⟩
  exact hne (hconst_ret t₁ t₃ (le_of_lt (lt_trans h12 h23)) h13.symm t₂ ⟨le_of_lt h12, le_of_lt h23⟩)

private lemma nematicBodyField_eq {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u x : E) :
    nematicBodyField u x = (inner ℝ u x) • (u - (inner ℝ u x) • x) := by
  unfold nematicBodyField tangentProj
  rw [real_inner_smul_left, smul_sub, smul_smul]

private lemma nematicBodyField_tangent {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u x : E) (hx : inner ℝ x x = 1) :
    inner ℝ (nematicBodyField u x) x = 0 :=
  tangentProj_tangent x ((inner ℝ u x) • u) hx

private lemma nematicBodyField_norm_sq {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) :
    ‖nematicBodyField u x‖ ^ 2 = (inner ℝ u x) ^ 2 * (1 - (inner ℝ u x) ^ 2) := by
  have hu1 : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hx1 : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  rw [nematicBodyField_eq u x, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  congr 1
  rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
    hu1, hx1, real_inner_comm x u]
  ring

private lemma nematicBodyField_eq_zero_iff {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) :
    nematicBodyField u x = 0 ↔ inner ℝ u x = 0 ∨ inner ℝ u x = 1 ∨ inner ℝ u x = -1 := by
  have hsq := nematicBodyField_norm_sq hu hx
  constructor
  · intro h0
    rw [h0, norm_zero, zero_pow (by norm_num : 2 ≠ 0)] at hsq
    have hfac : (inner ℝ u x) ^ 2 = 0 ∨ 1 - (inner ℝ u x) ^ 2 = 0 := mul_eq_zero.mp hsq.symm
    rcases hfac with hc0 | hc1
    · exact Or.inl (sq_eq_zero_iff.mp hc0)
    · have hcsq : (inner ℝ u x) ^ 2 = 1 := by linarith
      rcases sq_eq_one_iff.mp hcsq with h1 | hm1
      · exact Or.inr (Or.inl h1)
      · exact Or.inr (Or.inr hm1)
  · intro h
    have h0 : ‖nematicBodyField u x‖ ^ 2 = 0 := by
      rw [hsq]
      rcases h with h0 | h1 | hm1
      · simp [h0]
      · simp [h1]
      · simp [hm1]
    exact norm_eq_zero.mp (sq_eq_zero_iff.mp h0)

private lemma inner_eq_one_iff_eq_of_unit {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) :
    inner ℝ u x = 1 ↔ x = u := by
  constructor
  · intro h1
    have hns : ‖x - u‖ ^ 2 = 0 := by
      rw [norm_sub_sq_real, hx, hu, real_inner_comm u x, h1]; ring
    exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hns))
  · rintro rfl
    rw [real_inner_self_eq_norm_sq, hu]; norm_num

private lemma inner_eq_neg_one_iff_eq_neg_of_unit {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) :
    inner ℝ u x = -1 ↔ x = -u := by
  constructor
  · intro hm1
    have hns : ‖x + u‖ ^ 2 = 0 := by
      rw [norm_add_sq_real, hx, hu, real_inner_comm u x, hm1]; ring
    exact eq_neg_of_add_eq_zero_left (norm_eq_zero.mp (sq_eq_zero_iff.mp hns))
  · rintro rfl
    rw [inner_neg_right, real_inner_self_eq_norm_sq, hu]; norm_num

private lemma abs_inner_le_one_of_unit {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) : |inner ℝ u x| ≤ 1 := by
  have h := abs_real_inner_le_norm u x
  rw [hu, hx, mul_one] at h
  exact h

private lemma bodyRetractionStep_props {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) {h : ℝ} :
    let c := inner ℝ u x
    let denom := Real.sqrt (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2))
    ‖bodyRetractionStep u h x‖ = 1 ∧
    0 < denom ∧
    inner ℝ u (bodyRetractionStep u h x) = c * (1 + h * (1 - c ^ 2)) / denom ∧
    nematicEnergy u (bodyRetractionStep u h x) - nematicEnergy u x
      = -((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) /
          (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2))) := by
  have hu1 : inner ℝ u u = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hx1 : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have htan : inner ℝ (nematicBodyField u x) x = 0 := nematicBodyField_tangent u x hx1
  have hnorm1 : ‖bodyRetractionStep u h x‖ = 1 :=
    norm_normalizedResidualUpdate_of_tangent h (nematicBodyField u) x hx1 htan
  set c := inner ℝ u x
  have hc_abs : |c| ≤ 1 := abs_inner_le_one_of_unit hu hx
  have hc_sq : c ^ 2 ≤ 1 := by nlinarith [sq_abs c, abs_nonneg c]
  have hrad_sq : ‖x + h • nematicBodyField u x‖ ^ 2 = 1 + h ^ 2 * c ^ 2 * (1 - c ^ 2) := by
    rw [norm_sq_add_smul_of_unit_tangent x (nematicBodyField u x) h hx1 htan,
      nematicBodyField_norm_sq hu hx]
    ring
  have hrad_pos_sq : 0 < 1 + h ^ 2 * c ^ 2 * (1 - c ^ 2) := by
    have hnn : 0 ≤ h ^ 2 * c ^ 2 * (1 - c ^ 2) :=
      mul_nonneg (mul_nonneg (sq_nonneg h) (sq_nonneg c)) (by linarith)
    linarith
  have hdenom_pos : 0 < Real.sqrt (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) :=
    Real.sqrt_pos.mpr hrad_pos_sq
  have hnorm_raw : ‖x + h • nematicBodyField u x‖ = Real.sqrt (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) := by
    rw [← hrad_sq, Real.sqrt_sq (norm_nonneg _)]
  have hinner_raw : inner ℝ u (x + h • nematicBodyField u x) = c * (1 + h * (1 - c ^ 2)) := by
    rw [nematicBodyField_eq u x, inner_add_right, real_inner_smul_right,
      real_inner_smul_right, inner_sub_right, real_inner_smul_right, hu1]
    ring
  have hinner_step : inner ℝ u (bodyRetractionStep u h x)
      = c * (1 + h * (1 - c ^ 2)) / Real.sqrt (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) := by
    unfold bodyRetractionStep normalizedResidualUpdate NormedSpace.normalize
    rw [real_inner_smul_right, hinner_raw, hnorm_raw, div_eq_inv_mul]
  have henergy : nematicEnergy u (bodyRetractionStep u h x) - nematicEnergy u x
      = -((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) /
          (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2))) := by
    set Dsq := 1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)
    have hDsq : Dsq ≠ 0 := hrad_pos_sq.ne'
    change -(1 / 2 : ℝ) * (inner ℝ u (bodyRetractionStep u h x)) ^ 2 - (-(1 / 2 : ℝ) * c ^ 2)
      = -((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) / Dsq)
    rw [hinner_step, div_pow, Real.sq_sqrt (le_of_lt hrad_pos_sq)]
    apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) hDsq)
    field_simp [hDsq]
    dsimp only [Dsq]
    ring
  exact ⟨hnorm1, hdenom_pos, hinner_step, henergy⟩

private lemma bodyRetractionStep_strictLyapunov {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {u : E} (hu : ‖u‖ = 1) {h : ℝ} (hh0 : 0 < h) (hh2 : h ≤ 2) :
    IsStrictLyapunovOn (unitSphereSet E) (nematicEnergy u) (bodyRetractionStep u h) := by
  intro x hx
  have hx' : ‖x‖ = 1 := hx
  obtain ⟨hnorm1, _, _, henergy⟩ := bodyRetractionStep_props hu hx' (h := h)
  set c := inner ℝ u x
  have hc_abs : |c| ≤ 1 := abs_inner_le_one_of_unit hu hx'
  have hc_sq : c ^ 2 ≤ 1 := by nlinarith [sq_abs c, abs_nonneg c]
  have hden_pos : 0 < 1 + h ^ 2 * c ^ 2 * (1 - c ^ 2) := by
    have hnn : 0 ≤ h ^ 2 * c ^ 2 * (1 - c ^ 2) :=
      mul_nonneg (mul_nonneg (sq_nonneg h) (sq_nonneg c)) (by linarith)
    linarith
  have hfac_nn : 0 ≤ 2 + h * (1 - 2 * c ^ 2) := by
    have : 2 + h * (1 - 2 * c ^ 2) = (2 - h) + 2 * h * (1 - c ^ 2) := by ring
    rw [this]; nlinarith
  have hle : nematicEnergy u (bodyRetractionStep u h x) ≤ nematicEnergy u x := by
    have hnum_nn : 0 ≤ (1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) := by
      have h1 : 0 ≤ (1 / 2 : ℝ) * c ^ 2 * h := by positivity
      have h2 : 0 ≤ (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) := mul_nonneg (by linarith) hfac_nn
      nlinarith
    have hdiv_nn : 0 ≤ ((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2))) /
        (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) := div_nonneg hnum_nn (le_of_lt hden_pos)
    linarith
  refine ⟨hnorm1, hle, fun hne => ?_⟩
  have hFne : nematicBodyField u x ≠ 0 := by
    intro hF0
    apply hne
    unfold bodyRetractionStep normalizedResidualUpdate
    rw [hF0, smul_zero, add_zero, normalize_eq_self_of_norm_eq_one hx']
  have hnot : ¬ (c = 0 ∨ c = 1 ∨ c = -1) := fun hcase =>
    hFne ((nematicBodyField_eq_zero_iff hu hx').mpr hcase)
  have hc_ne0 : c ≠ 0 := fun h0 => hnot (Or.inl h0)
  have hc_sq_lt1 : c ^ 2 < 1 := by
    rcases lt_or_eq_of_le hc_sq with hlt | heq
    · exact hlt
    · exfalso
      rcases sq_eq_one_iff.mp heq with h1 | hm1
      · exact hnot (Or.inr (Or.inl h1))
      · exact hnot (Or.inr (Or.inr hm1))
  have hfac_pos : 0 < 2 + h * (1 - 2 * c ^ 2) := by
    have : 2 + h * (1 - 2 * c ^ 2) = (2 - h) + 2 * h * (1 - c ^ 2) := by ring
    rw [this]; nlinarith
  have hnum_pos : 0 < (1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) := by
    have h1 : 0 < (1 / 2 : ℝ) * c ^ 2 * h := by
      have : 0 < c ^ 2 := sq_pos_of_ne_zero hc_ne0
      positivity
    have h2 : 0 < 1 - c ^ 2 := by linarith
    exact mul_pos (mul_pos h1 h2) hfac_pos
  have hdiv_pos : 0 < ((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2))) /
      (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) := div_pos hnum_pos hden_pos
  linarith

private lemma bodyRetractionStep_fixed_iff {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {u x : E} (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) {h : ℝ} (hh0 : 0 < h) :
    bodyRetractionStep u h x = x ↔ inner ℝ u x = 0 ∨ x = u ∨ x = -u := by
  constructor
  · intro hfix
    have hF0 : nematicBodyField u x = 0 := by
      by_contra hne
      have hx1 : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
      have htan := nematicBodyField_tangent u x hx1
      have hrad_sq := norm_sq_add_smul_of_unit_tangent x (nematicBodyField u x) h hx1 htan
      have hpos : 0 < ‖x + h • nematicBodyField u x‖ :=
        norm_pos_iff.mpr (add_smul_ne_zero_of_unit_tangent x (nematicBodyField u x) h hx1 htan)
      have hsmul : x + h • nematicBodyField u x = ‖x + h • nematicBodyField u x‖ • x := by
        have h1 : ‖x + h • nematicBodyField u x‖ • bodyRetractionStep u h x
            = x + h • nematicBodyField u x := by
          unfold bodyRetractionStep normalizedResidualUpdate NormedSpace.normalize
          rw [smul_smul, mul_inv_cancel₀ hpos.ne', one_smul]
        rw [hfix] at h1
        exact h1.symm
      have hinner := congrArg (fun v => inner ℝ v x) hsmul
      simp only [inner_add_left, real_inner_smul_left, hx1, htan, mul_zero, add_zero, mul_one] at hinner
      have hnorm_eq1 : ‖x + h • nematicBodyField u x‖ = 1 := hinner.symm
      rw [hnorm_eq1, one_pow] at hrad_sq
      have hFnorm0 : ‖nematicBodyField u x‖ = 0 := by
        have hsq0 : h ^ 2 * ‖nematicBodyField u x‖ ^ 2 = 0 := by linarith
        rcases mul_eq_zero.mp hsq0 with hh | hfn
        · exact absurd (sq_eq_zero_iff.mp hh) hh0.ne'
        · exact sq_eq_zero_iff.mp hfn
      exact hne (norm_eq_zero.mp hFnorm0)
    rcases (nematicBodyField_eq_zero_iff hu hx).mp hF0 with h0 | h1 | hm1
    · exact Or.inl h0
    · exact Or.inr (Or.inl ((inner_eq_one_iff_eq_of_unit hu hx).mp h1))
    · exact Or.inr (Or.inr ((inner_eq_neg_one_iff_eq_neg_of_unit hu hx).mp hm1))
  · intro hcase
    have hF0 : nematicBodyField u x = 0 := by
      rw [nematicBodyField_eq_zero_iff hu hx]
      rcases hcase with h0 | rfl | rfl
      · exact Or.inl h0
      · exact Or.inr (Or.inl ((inner_eq_one_iff_eq_of_unit hu hx).mpr rfl))
      · exact Or.inr (Or.inr ((inner_eq_neg_one_iff_eq_neg_of_unit hu hx).mpr rfl))
    unfold bodyRetractionStep normalizedResidualUpdate
    rw [hF0, smul_zero, add_zero, normalize_eq_self_of_norm_eq_one hx]

private lemma nematicEnergy_hasGradientAt {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] [CompleteSpace E] (u x : E) :
    HasGradientAt (nematicEnergy u) (-(inner ℝ u x) • u) x := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hlin : HasFDerivAt (fun y : E => inner ℝ u y) (InnerProductSpace.toDual ℝ E u) x := by
    have hclm := (InnerProductSpace.toDual ℝ E u).hasFDerivAt (x := x)
    convert hclm using 1
  have hsq : HasFDerivAt (fun y : E => (inner ℝ u y) ^ 2)
      ((2 * inner ℝ u x) • (InnerProductSpace.toDual ℝ E u)) x := by
    have hpow := (hasDerivAt_pow 2 (inner ℝ u x)).comp_hasFDerivAt x hlin
    convert hpow using 1
    ext y
    simp only [ContinuousLinearMap.smul_apply, smul_eq_mul]
    ring
  have hneg := hsq.const_smul (-(1 / 2 : ℝ))
  have heq : InnerProductSpace.toDual ℝ E (-(inner ℝ u x) • u)
      = (-(1 / 2 : ℝ)) • ((2 * inner ℝ u x) • InnerProductSpace.toDual ℝ E u) := by
    ext y
    simp only [map_smul, ContinuousLinearMap.smul_apply, smul_eq_mul]
    ring
  rw [heq]
  exact hneg

private lemma nematicBodyField_quat_eq_loheRHS (u q : ℍ) (hq : ‖q‖ = 1) :
    nematicBodyField u q = loheRHS q (-(inner ℝ u q) • u) := by
  have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
  rw [loheRHS_eq_neg_tangentProj hqq]
  unfold nematicBodyField tangentProj
  rw [neg_smul, inner_neg_left, neg_smul, neg_sub, sub_neg_eq_add]
  abel

private lemma clockSwitchedTraj_eq_layerCompose {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (h : ℕ → ℝ) (F : ℕ → E → E) (U : ℕ → (E ≃ₗᵢ[ℝ] E)) (x₀ : E) (L : ℕ) :
    clockSwitchedTraj h F U x₀ L
      = layerCompose L (fun ℓ x => U ℓ (sphereRetraction x (h ℓ • F ℓ x))) x₀ := by
  induction L with
  | zero => rfl
  | succ L ih =>
    simp only [clockSwitchedTraj, layerCompose, clockSwitchedStep,
      normalizedResidualUpdate_eq_retractionEuler, ih]

private lemma norm_clockSwitchedTraj {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (h : ℕ → ℝ) (F : ℕ → E → E) (U : ℕ → (E ≃ₗᵢ[ℝ] E)) {x₀ : E} (hx₀ : ‖x₀‖ = 1)
    (hF : ∀ ℓ x, inner ℝ x x = 1 → inner ℝ (F ℓ x) x = 0) (t : ℕ) :
    ‖clockSwitchedTraj h F U x₀ t‖ = 1 := by
  induction t with
  | zero => exact hx₀
  | succ t ih =>
    simp only [clockSwitchedTraj, clockSwitchedStep, LinearIsometryEquiv.norm_map]
    have h1 : inner ℝ (clockSwitchedTraj h F U x₀ t) (clockSwitchedTraj h F U x₀ t) = 1 := by
      rw [real_inner_self_eq_norm_sq, ih]; norm_num
    exact norm_normalizedResidualUpdate_of_tangent (h t) (F t) _ h1 (hF t _ h1)

private lemma dist_clockSwitchedStep_le {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (h : ℕ → ℝ) (F : ℕ → E → E) (U : ℕ → (E ≃ₗᵢ[ℝ] E)) (L_lip : ℝ) (ℓ : ℕ) {x z : E}
    (hx : ‖x‖ = 1) (hz : ‖z‖ = 1)
    (hFx : inner ℝ (F ℓ x) x = 0) (hFz : inner ℝ (F ℓ z) z = 0)
    (hh : 0 ≤ h ℓ) (hLip : ‖F ℓ x - F ℓ z‖ ≤ L_lip * ‖x - z‖) :
    dist (clockSwitchedStep h F U ℓ x) (clockSwitchedStep h F U ℓ z) ≤
      (1 + h ℓ * L_lip) * dist x z := by
  unfold clockSwitchedStep
  rw [(U ℓ).dist_map]
  have hx1 : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have hz1 : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  exact normalizedResidualUpdate_dist_le_of_lipschitz (h ℓ) L_lip (F ℓ) x z hx1 hz1 hFx hFz hh hLip

/-! ### Modular Proof Lemmas for Theorem 1 -/

private lemma thm1_part_a1 {X : Type*} (S : Set X) (E : X → ℝ) (step : X → X)
    (hL : IsStrictLyapunovOn S E step) (x₀ : X) (hx₀ : x₀ ∈ S) :
    (∀ t, iterTraj step x₀ t ∈ S) ∧
    (∀ t₁ t₂, t₁ ≤ t₂ → E (iterTraj step x₀ t₂) ≤ E (iterTraj step x₀ t₁)) ∧
    (∀ T, (∃ t ≤ T, iterTraj step x₀ t ≠ x₀) → E (iterTraj step x₀ T) < E x₀) ∧
    (∀ T, iterTraj step x₀ T = x₀ → ∀ t ≤ T, iterTraj step x₀ t = x₀) ∧
    (∀ t₁ t₂, t₁ < t₂ → iterTraj step x₀ t₂ = iterTraj step x₀ t₁ →
      ∀ t, t₁ ≤ t → iterTraj step x₀ t = iterTraj step x₀ t₁) ∧
    (¬ ∃ t₁ t₂ t₃ : ℕ, t₁ < t₂ ∧ t₂ < t₃ ∧
      iterTraj step x₀ t₁ = iterTraj step x₀ t₃ ∧
      iterTraj step x₀ t₂ ≠ iterTraj step x₀ t₁) ∧
    (∀ E_barrier, E x₀ < E_barrier → ∀ t, E (iterTraj step x₀ t) < E_barrier) ∧
    (∀ (E_barrier : ℝ) (B : Set X) (x_star : X),
      B ⊆ sublevelSet S E E_barrier →
      (∀ x ∈ B, step x ∈ B) →
      x_star ∈ B → step x_star = x_star →
      (∀ x ∈ B, step x = x → x = x_star) →
      x₀ ∈ B →
      (∀ t, iterTraj step x₀ t ∈ B) ∧
      (∀ t, E (iterTraj step x₀ t) < E_barrier) ∧
      (∀ t, iterTraj step x_star t = x_star ∧ iterTraj step x_star t ∈ B) ∧
      (∀ B_target : Set X, Disjoint B B_target → ∀ t, iterTraj step x₀ t ∉ B_target) ∧
      (∀ t₁ t₂, t₁ < t₂ → iterTraj step x₀ t₂ = iterTraj step x₀ t₁ →
        iterTraj step x₀ t₁ = x_star) ∧
      (∀ t, iterTraj step x₀ t ≠ x_star →
        E (iterTraj step x₀ (t + 1)) < E (iterTraj step x₀ t))) := by
  refine ⟨iterTraj_mem_of_lyap hL hx₀, fun t₁ t₂ hle => iterTraj_antitone_energy hL hx₀ hle,
    ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro T ⟨t, htT, hne⟩
    have hmove : ∃ k < T, iterTraj step x₀ (k + 1) ≠ iterTraj step x₀ k := by
      by_contra hno
      push Not at hno
      have hconst : ∀ s ≤ T, iterTraj step x₀ s = x₀ := by
        intro s hs
        induction s with
        | zero => rfl
        | succ s ih => rw [hno s (by omega), ih (by omega)]
      exact hne (hconst t htT)
    exact iterTraj_strict_drop_of_move hL hx₀ hmove
  · intro T hret t htT
    exact iterTraj_const_between_of_return hL hx₀ (Nat.zero_le T) hret t (Nat.zero_le t) htT
  · intro t₁ t₂ hlt hret
    exact iterTraj_const_after_of_strict_return hL hx₀ hlt hret
  · rintro ⟨t₁, t₂, t₃, h12, h23, h13, hne⟩
    have heq := iterTraj_const_between_of_return hL hx₀ (le_of_lt (lt_trans h12 h23)) h13.symm
      t₂ (le_of_lt h12) (le_of_lt h23)
    exact hne heq
  · intro E_bar hlt t
    exact lt_of_le_of_lt (iterTraj_antitone_energy hL hx₀ (Nat.zero_le t)) hlt
  · intro E_bar B x_star hBsub hBinv hx_star_B hx_star_fix huniq hx₀B
    have hBmem : ∀ t, iterTraj step x₀ t ∈ B := by
      intro t
      induction t with
      | zero => simpa [iterTraj] using hx₀B
      | succ t ih => rw [iterTraj_succ]; exact hBinv _ ih
    have hstar_tr : ∀ t, iterTraj step x_star t = x_star ∧ iterTraj step x_star t ∈ B := by
      intro t
      have heq : iterTraj step x_star t = x_star := by
        induction t with
        | zero => rfl
        | succ t ih => rw [iterTraj_succ, ih, hx_star_fix]
      exact ⟨heq, heq.symm ▸ hx_star_B⟩
    refine ⟨hBmem, fun t => (hBsub (hBmem t)).2, hstar_tr,
      fun B_tgt hdisj t => Set.disjoint_left.mp hdisj (hBmem t), ?_, ?_⟩
    · intro t₁ t₂ hlt hret
      have hconst := iterTraj_const_after_of_strict_return hL hx₀ hlt hret (t₁ + 1) (by omega)
      rw [iterTraj_succ] at hconst
      exact huniq _ (hBmem t₁) hconst
    · intro t hne
      have hstep_ne : step (iterTraj step x₀ t) ≠ iterTraj step x₀ t :=
        fun hfix' => hne (huniq _ (hBmem t) hfix')
      rw [iterTraj_succ]
      exact (hL _ (iterTraj_mem_of_lyap hL hx₀ t)).2.2 hstep_ne

private lemma thm1_part_a3a {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u : E) (h : ℝ) (hu : ‖u‖ = 1) (hh0 : 0 < h) (hh2 : h ≤ 2) :
    IsStrictLyapunovOn (unitSphereSet E) (nematicEnergy u) (bodyRetractionStep u h) ∧
    posBasin u ⊆ sublevelSet (unitSphereSet E) (nematicEnergy u) 0 ∧
    negBasin u ⊆ sublevelSet (unitSphereSet E) (nematicEnergy u) 0 ∧
    Disjoint (posBasin u) (negBasin u) ∧
    (∀ x ∈ unitSphereSet E, inner ℝ u x = 0 → nematicEnergy u x = 0) ∧
    (∀ x ∈ posBasin u, bodyRetractionStep u h x ∈ posBasin u) ∧
    (∀ x ∈ negBasin u, bodyRetractionStep u h x ∈ negBasin u) ∧
    (u ∈ posBasin u ∧ bodyRetractionStep u h u = u ∧
      ∀ x ∈ posBasin u, bodyRetractionStep u h x = x → x = u) ∧
    ((-u) ∈ negBasin u ∧ bodyRetractionStep u h (-u) = -u ∧
      ∀ x ∈ negBasin u, bodyRetractionStep u h x = x → x = -u) ∧
    (∀ x₀ ∈ posBasin u, ∀ t,
      iterTraj (bodyRetractionStep u h) x₀ t ∈ posBasin u ∧
      iterTraj (bodyRetractionStep u h) x₀ t ∉ negBasin u ∧
      nematicEnergy u (iterTraj (bodyRetractionStep u h) x₀ t) < 0) := by
  have hLyap := bodyRetractionStep_strictLyapunov hu hh0 hh2
  have hpos_sub : posBasin u ⊆ sublevelSet (unitSphereSet E) (nematicEnergy u) 0 := by
    intro x ⟨hx, hpos⟩
    exact ⟨hx, by unfold nematicEnergy; nlinarith [sq_pos_of_pos hpos]⟩
  have hneg_sub : negBasin u ⊆ sublevelSet (unitSphereSet E) (nematicEnergy u) 0 := by
    intro x ⟨hx, hneg⟩
    exact ⟨hx, by unfold nematicEnergy; nlinarith [sq_pos_of_neg hneg]⟩
  have hdisj : Disjoint (posBasin u) (negBasin u) := by
    rw [Set.disjoint_left]; intro x ⟨_, hpos⟩ ⟨_, hneg⟩; linarith
  have heq0 : ∀ x ∈ unitSphereSet E, inner ℝ u x = 0 → nematicEnergy u x = 0 := by
    intro x _ h0; simp [nematicEnergy, h0]
  have hpos_inv : ∀ x ∈ posBasin u, bodyRetractionStep u h x ∈ posBasin u := by
    intro x ⟨hx, hpos⟩
    have hx' : ‖x‖ = 1 := hx
    obtain ⟨hnorm1, hdenom_pos, hinner, _⟩ := bodyRetractionStep_props hu hx' (h := h)
    have hc_abs : |inner ℝ u x| ≤ 1 := abs_inner_le_one_of_unit hu hx'
    have hc_sq : (inner ℝ u x) ^ 2 ≤ 1 := by nlinarith [sq_abs (inner ℝ u x), abs_nonneg (inner ℝ u x)]
    have hfac : 0 < 1 + h * (1 - (inner ℝ u x) ^ 2) := by nlinarith
    exact ⟨hnorm1, by rw [hinner]; exact div_pos (mul_pos hpos hfac) hdenom_pos⟩
  have hneg_inv : ∀ x ∈ negBasin u, bodyRetractionStep u h x ∈ negBasin u := by
    intro x ⟨hx, hneg⟩
    have hx' : ‖x‖ = 1 := hx
    obtain ⟨hnorm1, hdenom_pos, hinner, _⟩ := bodyRetractionStep_props hu hx' (h := h)
    have hc_abs : |inner ℝ u x| ≤ 1 := abs_inner_le_one_of_unit hu hx'
    have hc_sq : (inner ℝ u x) ^ 2 ≤ 1 := by nlinarith [sq_abs (inner ℝ u x), abs_nonneg (inner ℝ u x)]
    have hfac : 0 < 1 + h * (1 - (inner ℝ u x) ^ 2) := by nlinarith
    exact ⟨hnorm1, by rw [hinner]; exact div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos hneg hfac) hdenom_pos⟩
  have hu_in : u ∈ posBasin u := ⟨hu, by rw [real_inner_self_eq_norm_sq, hu]; norm_num⟩
  have hnegu_norm : ‖-u‖ = 1 := by rw [norm_neg, hu]
  have hnegu_in : -u ∈ negBasin u := ⟨hnegu_norm, by rw [inner_neg_right, real_inner_self_eq_norm_sq, hu]; norm_num⟩
  have hu_fix : bodyRetractionStep u h u = u :=
    (bodyRetractionStep_fixed_iff hu hu hh0).mpr (Or.inr (Or.inl rfl))
  have hnegu_fix : bodyRetractionStep u h (-u) = -u :=
    (bodyRetractionStep_fixed_iff hu hnegu_norm hh0).mpr (Or.inr (Or.inr rfl))
  have hu_uniq : ∀ x ∈ posBasin u, bodyRetractionStep u h x = x → x = u := by
    intro x ⟨hx, hpos⟩ hfix
    rcases (bodyRetractionStep_fixed_iff hu hx hh0).mp hfix with h0 | rfl | rfl
    · linarith
    · rfl
    · rw [inner_neg_right, real_inner_self_eq_norm_sq, hu] at hpos; linarith
  have hnegu_uniq : ∀ x ∈ negBasin u, bodyRetractionStep u h x = x → x = -u := by
    intro x ⟨hx, hneg⟩ hfix
    rcases (bodyRetractionStep_fixed_iff hu hx hh0).mp hfix with h0 | rfl | rfl
    · linarith
    · rw [real_inner_self_eq_norm_sq, hu] at hneg; linarith
    · rfl
  refine ⟨hLyap, hpos_sub, hneg_sub, hdisj, heq0, hpos_inv, hneg_inv,
    ⟨hu_in, hu_fix, hu_uniq⟩, ⟨hnegu_in, hnegu_fix, hnegu_uniq⟩, ?_⟩
  intro x₀ hx₀ t
  have htB : iterTraj (bodyRetractionStep u h) x₀ t ∈ posBasin u := by
    induction t with
    | zero => simpa [iterTraj] using hx₀
    | succ t ih => rw [iterTraj_succ]; exact hpos_inv _ ih
  exact ⟨htB, Set.disjoint_left.mp hdisj htB, (hpos_sub htB).2⟩

private lemma thm1_part_a3_identities {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u x : E) (h : ℝ) (hu : ‖u‖ = 1) (hx : ‖x‖ = 1) :
    let c := inner ℝ u x
    inner ℝ (nematicBodyField u x) x = 0 ∧
    ‖bodyRetractionStep u h x‖ = 1 ∧
    inner ℝ u (bodyRetractionStep u h x)
      = c * (1 + h * (1 - c ^ 2)) / Real.sqrt (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) ∧
    nematicEnergy u (bodyRetractionStep u h x) - nematicEnergy u x
      = -((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) /
          (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2))) := by
  have hx1 : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  obtain ⟨hn, _, hin, hen⟩ := bodyRetractionStep_props hu hx (h := h)
  exact ⟨nematicBodyField_tangent u x hx1, hn, hin, hen⟩

private lemma thm1_part_a3_sharp (h : ℝ) (hh2 : 2 < h) :
    (∃ x ∈ unitSphereSet ℍ,
      nematicEnergy (1 : ℍ) x < nematicEnergy (1 : ℍ) (bodyRetractionStep (1 : ℍ) h x)) ∧
    ¬ IsStrictLyapunovOn (unitSphereSet ℍ) (nematicEnergy (1 : ℍ)) (bodyRetractionStep (1 : ℍ) h) := by
  set t : ℝ := (3 * h + 2) / (4 * h)
  have hh0 : 0 < h := by linarith
  have ht_pos : 0 < t := by unfold t; positivity
  have ht_lt1 : t < 1 := by
    unfold t; rw [div_lt_one (by linarith)]; linarith
  have h1mt_pos : 0 < 1 - t := by linarith
  set x : ℍ := ⟨Real.sqrt t, Real.sqrt (1 - t), 0, 0⟩
  have hx_norm : ‖x‖ = 1 := by
    apply quat_norm_eq_one_of_normSq
    simp only [x, Quaternion.normSq_def']
    rw [Real.sq_sqrt (le_of_lt ht_pos), Real.sq_sqrt (le_of_lt h1mt_pos)]
    ring
  have hx_in : inner ℝ (1 : ℍ) x = Real.sqrt t := by
    simp [x, Quaternion.inner_def]
  have hcsq : (inner ℝ (1 : ℍ) x) ^ 2 = t := by
    rw [hx_in, Real.sq_sqrt (le_of_lt ht_pos)]
  obtain ⟨_, _, _, hen⟩ := bodyRetractionStep_props (norm_one : ‖(1 : ℍ)‖ = 1) hx_norm (h := h)
  rw [hcsq] at hen
  have hden_pos : 0 < 1 + h ^ 2 * t * (1 - t) := by
    have hnn : 0 ≤ h ^ 2 * t * (1 - t) := mul_nonneg (mul_nonneg (sq_nonneg h) (le_of_lt ht_pos)) (le_of_lt h1mt_pos)
    linarith
  have hfac_neg : 2 + h * (1 - 2 * t) < 0 := by
    have heq : 2 + h * (1 - 2 * t) = (2 - h) / 2 := by
      unfold t; field_simp [hh0.ne']; ring
    rw [heq]; linarith
  have hnum_neg : (1 / 2 : ℝ) * t * h * (1 - t) * (2 + h * (1 - 2 * t)) < 0 := by
    have hpos : 0 < (1 / 2 : ℝ) * t * h * (1 - t) := by positivity
    exact mul_neg_of_pos_of_neg hpos hfac_neg
  have hdiv_neg : ((1 / 2 : ℝ) * t * h * (1 - t) * (2 + h * (1 - 2 * t))) / (1 + h ^ 2 * t * (1 - t)) < 0 :=
    div_neg_of_neg_of_pos hnum_neg hden_pos
  have hinc : nematicEnergy (1 : ℍ) x < nematicEnergy (1 : ℍ) (bodyRetractionStep (1 : ℍ) h x) := by
    linarith
  refine ⟨⟨x, hx_norm, hinc⟩, fun hL => ?_⟩
  have hle := (hL x hx_norm).2.1
  linarith

private lemma thm1_part_b1a {D : ℕ} (hD : 2 ≤ D) (h : ℝ) (hh0 : 0 < h) (hh2 : h ≤ 2) :
    let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
    let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
    let x₀ : EuclideanSpace ℝ (Fin D) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
    let R₁ : Matrix (Fin D) (Fin D) ℝ := planarRot01Mat D (4 / 5) (3 / 5)
    let R₂ : Matrix (Fin D) (Fin D) ℝ := planarRot01Mat D (3 / 5) (4 / 5)
    let hs : ℕ → ℝ := fun t => if t = 2 then h else 0
    let Fs : ℕ → EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D) := fun _ => nematicBodyField e0
    let Us : ℕ → (EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)) := fun t =>
      if t = 0 then planarRot01Isom hD (4 / 5) (3 / 5) (by norm_num)
      else if t = 1 then planarRot01Isom hD (3 / 5) (4 / 5) (by norm_num)
      else LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))
    let tr := clockSwitchedTraj hs Fs Us x₀
    x₀ ∈ posBasin e0 ∧
    nematicEnergy e0 x₀ = -(9 / 50 : ℝ) ∧
    (∀ t, iterTraj (bodyRetractionStep e0 h) x₀ t ∈ posBasin e0 ∧
      iterTraj (bodyRetractionStep e0 h) x₀ t ∉ negBasin e0 ∧
      nematicEnergy e0 (iterTraj (bodyRetractionStep e0 h) x₀ t) ≤ -(9 / 50 : ℝ)) ∧
    IsOrthogonal R₁ ∧ R₁.det = 1 ∧
    IsOrthogonal R₂ ∧ R₂.det = 1 ∧
    (∀ t, ‖tr t‖ = 1) ∧
    tr 0 = x₀ ∧
    tr 1 = e1 ∧ nematicEnergy e0 (tr 1) = 0 ∧ nematicEnergy e0 x₀ < nematicEnergy e0 (tr 1) ∧
    tr 2 ∈ negBasin e0 ∧ nematicEnergy e0 (tr 2) = -(8 / 25 : ℝ) ∧
    tr 3 = bodyRetractionStep e0 h (tr 2) ∧
    tr 3 ∈ negBasin e0 ∧ nematicEnergy e0 (tr 3) < nematicEnergy e0 (tr 2) := by
  dsimp only
  set e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
  set e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
  set x₀ : EuclideanSpace ℝ (Fin D) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
  have he0_norm : ‖e0‖ = 1 := by simp [e0]
  have he1_norm : ‖e1‖ = 1 := by simp [e1]
  have he00 : inner ℝ e0 e0 = 1 := by rw [real_inner_self_eq_norm_sq, he0_norm]; norm_num
  have he11 : inner ℝ e1 e1 = 1 := by rw [real_inner_self_eq_norm_sq, he1_norm]; norm_num
  have he01 : inner ℝ e0 e1 = 0 := by
    simp [e0, e1, EuclideanSpace.inner_single_left]
  have he10 : inner ℝ e1 e0 = 0 := by rw [real_inner_comm, he01]
  have hx₀_norm : ‖x₀‖ = 1 := by
    have hsq : ‖x₀‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [x₀, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        he00, he11, he01, he10]
      norm_num
    nlinarith [norm_nonneg x₀]
  have hx₀_inner : inner ℝ e0 x₀ = 3 / 5 := by
    simp only [x₀, inner_add_right, real_inner_smul_right, he00, he01]; norm_num
  have hx₀_pos : x₀ ∈ posBasin e0 := ⟨hx₀_norm, by rw [hx₀_inner]; norm_num⟩
  have hx₀_en : nematicEnergy e0 x₀ = -(9 / 50 : ℝ) := by
    unfold nematicEnergy; rw [hx₀_inner]; norm_num
  have ha3 := thm1_part_a3a e0 h he0_norm hh0 hh2
  have haut_trap : ∀ t, iterTraj (bodyRetractionStep e0 h) x₀ t ∈ posBasin e0 ∧
      iterTraj (bodyRetractionStep e0 h) x₀ t ∉ negBasin e0 ∧
      nematicEnergy e0 (iterTraj (bodyRetractionStep e0 h) x₀ t) ≤ -(9 / 50 : ℝ) := by
    intro t
    have h1 := ha3.2.2.2.2.2.2.2.2.2 x₀ hx₀_pos t
    have h2 : nematicEnergy e0 (iterTraj (bodyRetractionStep e0 h) x₀ t) ≤ -(9 / 50 : ℝ) := by
      have hant := iterTraj_antitone_energy ha3.1 hx₀_norm (Nat.zero_le t)
      have h0 : iterTraj (bodyRetractionStep e0 h) x₀ 0 = x₀ := rfl
      rw [h0, hx₀_en] at hant
      exact hant
    exact ⟨h1.1, h1.2.1, h2⟩
  let R₁ := planarRot01Mat D (4 / 5) (3 / 5)
  have hR₁ : IsOrthogonal R₁ := isOrthogonal_planarRot01Mat hD (by norm_num)
  have hR₁_det : R₁.det = 1 := det_planarRot01Mat hD (by norm_num)
  let R₂ := planarRot01Mat D (3 / 5) (4 / 5)
  have hR₂ : IsOrthogonal R₂ := isOrthogonal_planarRot01Mat hD (by norm_num)
  have hR₂_det : R₂.det = 1 := det_planarRot01Mat hD (by norm_num)
  let hs : ℕ → ℝ := fun t => if t = 2 then h else 0
  let Fs : ℕ → EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D) := fun _ => nematicBodyField e0
  let Us : ℕ → (EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)) := fun t =>
    if t = 0 then planarRot01Isom hD (4 / 5) (3 / 5) (by norm_num)
    else if t = 1 then planarRot01Isom hD (3 / 5) (4 / 5) (by norm_num)
    else LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))
  have hnorm_tr : ∀ t, ‖clockSwitchedTraj hs Fs Us x₀ t‖ = 1 :=
    norm_clockSwitchedTraj hs Fs Us hx₀_norm (fun _ x hx1 => nematicBodyField_tangent e0 x hx1)
  have htr1 : clockSwitchedTraj hs Fs Us x₀ 1 = e1 := by
    change Us 0 (normalizedResidualUpdate (hs 0) (Fs 0) x₀) = e1
    have hhs0 : hs 0 = 0 := by simp [hs]
    have hUs0 : Us 0 = planarRot01Isom hD (4 / 5) (3 / 5) (by norm_num) := by simp [Us]
    rw [hhs0, hUs0, normalizedResidualUpdate_zero_step _ x₀ hx₀_norm]
    change WithLp.toLp 2 (R₁ *ᵥ x₀.ofLp) = e1
    have hm := planarRot01Mat_mulVec_span hD (4 / 5) (3 / 5) (3 / 5) (4 / 5)
    dsimp only at hm
    rw [hm]
    have hc0 : (4 / 5 : ℝ) * (3 / 5) - (3 / 5) * (4 / 5) = 0 := by norm_num
    have hc1 : (3 / 5 : ℝ) * (3 / 5) + (4 / 5) * (4 / 5) = 1 := by norm_num
    rw [hc0, hc1, zero_smul, zero_add, one_smul]
  have htr1_en : nematicEnergy e0 (clockSwitchedTraj hs Fs Us x₀ 1) = 0 := by
    rw [htr1]; unfold nematicEnergy; rw [he01]; norm_num
  set x₂ : EuclideanSpace ℝ (Fin D) := (-(4 / 5) : ℝ) • e0 + (3 / 5 : ℝ) • e1
  have htr2 : clockSwitchedTraj hs Fs Us x₀ 2 = x₂ := by
    change Us 1 (normalizedResidualUpdate (hs 1) (Fs 1) (clockSwitchedTraj hs Fs Us x₀ 1)) = x₂
    have hhs1 : hs 1 = 0 := by simp [hs]
    have hUs1 : Us 1 = planarRot01Isom hD (3 / 5) (4 / 5) (by norm_num) := by simp [Us]
    rw [htr1, hhs1, hUs1, normalizedResidualUpdate_zero_step _ e1 he1_norm]
    change WithLp.toLp 2 (R₂ *ᵥ e1.ofLp) = x₂
    have he1_span : e1 = (0 : ℝ) • e0 + (1 : ℝ) • e1 := by simp
    rw [he1_span]
    have hm := planarRot01Mat_mulVec_span hD (3 / 5) (4 / 5) 0 1
    dsimp only at hm
    rw [hm]
    have hc0 : (3 / 5 : ℝ) * 0 - (4 / 5) * 1 = -(4 / 5) := by norm_num
    have hc1 : (4 / 5 : ℝ) * 0 + (3 / 5) * 1 = 3 / 5 := by norm_num
    rw [hc0, hc1]
  have hx₂_inner : inner ℝ e0 x₂ = -(4 / 5 : ℝ) := by
    simp only [x₂, inner_add_right, real_inner_smul_right, he00, he01]; norm_num
  have htr2_neg : clockSwitchedTraj hs Fs Us x₀ 2 ∈ negBasin e0 :=
    ⟨hnorm_tr 2, by rw [htr2, hx₂_inner]; norm_num⟩
  have htr2_en : nematicEnergy e0 (clockSwitchedTraj hs Fs Us x₀ 2) = -(8 / 25 : ℝ) := by
    rw [htr2]; unfold nematicEnergy; rw [hx₂_inner]; norm_num
  have htr3_eq : clockSwitchedTraj hs Fs Us x₀ 3
      = bodyRetractionStep e0 h (clockSwitchedTraj hs Fs Us x₀ 2) := by
    change Us 2 (normalizedResidualUpdate (hs 2) (Fs 2) (clockSwitchedTraj hs Fs Us x₀ 2)) = _
    have hhs2 : hs 2 = h := by simp [hs]
    have hUs2 : Us 2 = LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D)) := by simp [Us]
    rw [hhs2, hUs2]; rfl
  have htr2_ne_fix : bodyRetractionStep e0 h (clockSwitchedTraj hs Fs Us x₀ 2)
      ≠ clockSwitchedTraj hs Fs Us x₀ 2 := by
    intro hfix
    rw [bodyRetractionStep_fixed_iff he0_norm (hnorm_tr 2) hh0, htr2] at hfix
    rcases hfix with h0 | h1 | hm1
    · rw [hx₂_inner] at h0; norm_num at h0
    · have := congrArg (fun v => inner ℝ e0 v) h1
      rw [hx₂_inner, he00] at this; norm_num at this
    · have := congrArg (fun v => inner ℝ e0 v) hm1
      rw [hx₂_inner, inner_neg_right, he00] at this; norm_num at this
  have htr3_en_lt : nematicEnergy e0 (clockSwitchedTraj hs Fs Us x₀ 3)
      < nematicEnergy e0 (clockSwitchedTraj hs Fs Us x₀ 2) := by
    rw [htr3_eq]; exact (ha3.1 _ (hnorm_tr 2)).2.2 htr2_ne_fix
  have htr3_neg : clockSwitchedTraj hs Fs Us x₀ 3 ∈ negBasin e0 := by
    rw [htr3_eq]; exact ha3.2.2.2.2.2.2.1 _ htr2_neg
  exact ⟨hx₀_pos, hx₀_en, haut_trap, hR₁, hR₁_det, hR₂, hR₂_det,
    hnorm_tr, rfl, htr1, htr1_en, by rw [hx₀_en, htr1_en]; norm_num,
    htr2_neg, htr2_en, htr3_eq, htr3_neg, htr3_en_lt⟩

private lemma thm1_part_b1b (h : ℝ) (hh0 : 0 < h) (hh2 : h ≤ 2) :
    let q₀ : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
    let hs : ℕ → ℝ := fun t => if t = 2 then h else 0
    let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField (1 : ℍ)
    let Us : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
      if t = 0 then quatLeftIsom su2EscG1 norm_su2EscG1
      else if t = 1 then quatLeftIsom su2EscG2 norm_su2EscG2
      else LinearIsometryEquiv.refl ℝ ℍ
    let tr := clockSwitchedTraj hs Fs Us q₀
    q₀ ∈ posBasin (1 : ℍ) ∧
    nematicEnergy (1 : ℍ) q₀ = -(9 / 50 : ℝ) ∧
    (∀ t, iterTraj (bodyRetractionStep (1 : ℍ) h) q₀ t ∈ posBasin (1 : ℍ) ∧
      iterTraj (bodyRetractionStep (1 : ℍ) h) q₀ t ∉ negBasin (1 : ℍ)) ∧
    su2EscG1 * su2EscG2 ≠ su2EscG2 * su2EscG1 ∧
    (∀ t, ‖tr t‖ = 1) ∧
    tr 0 = q₀ ∧
    tr 1 = SpineSU2.qI ∧ nematicEnergy (1 : ℍ) (tr 1) = 0 ∧
    nematicEnergy (1 : ℍ) q₀ < nematicEnergy (1 : ℍ) (tr 1) ∧
    tr 2 = ⟨-(4 / 5), 0, 0, -(3 / 5)⟩ ∧ (tr 2).imK = -(3 / 5 : ℝ) ∧
    tr 2 ∈ negBasin (1 : ℍ) ∧ nematicEnergy (1 : ℍ) (tr 2) = -(8 / 25 : ℝ) ∧
    tr 3 = bodyRetractionStep (1 : ℍ) h (tr 2) ∧
    tr 3 ∈ negBasin (1 : ℍ) ∧ nematicEnergy (1 : ℍ) (tr 3) < nematicEnergy (1 : ℍ) (tr 2) := by
  dsimp only
  set q₀ : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
  have h1_norm : ‖(1 : ℍ)‖ = 1 := norm_one
  have hq₀_norm : ‖q₀‖ = 1 := quat_norm_eq_one_of_normSq (by simp [q₀, Quaternion.normSq_def']; norm_num)
  have hq₀_inner : inner ℝ (1 : ℍ) q₀ = 3 / 5 := by simp [q₀, Quaternion.inner_def]
  have hq₀_pos : q₀ ∈ posBasin (1 : ℍ) := ⟨hq₀_norm, by rw [hq₀_inner]; norm_num⟩
  have hq₀_en : nematicEnergy (1 : ℍ) q₀ = -(9 / 50 : ℝ) := by
    unfold nematicEnergy; rw [hq₀_inner]; norm_num
  have ha3 := thm1_part_a3a (1 : ℍ) h h1_norm hh0 hh2
  have haut_trap : ∀ t, iterTraj (bodyRetractionStep (1 : ℍ) h) q₀ t ∈ posBasin (1 : ℍ) ∧
      iterTraj (bodyRetractionStep (1 : ℍ) h) q₀ t ∉ negBasin (1 : ℍ) := fun t =>
    let ht := ha3.2.2.2.2.2.2.2.2.2 q₀ hq₀_pos t
    ⟨ht.1, ht.2.1⟩
  have hnoncomm : su2EscG1 * su2EscG2 ≠ su2EscG2 * su2EscG1 := by
    intro hcomm
    have hk := congrArg (fun q : ℍ => q.imK) hcomm
    simp [su2EscG1, su2EscG2] at hk
    norm_num at hk
  let hs : ℕ → ℝ := fun t => if t = 2 then h else 0
  let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField (1 : ℍ)
  let Us : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
    if t = 0 then quatLeftIsom su2EscG1 norm_su2EscG1
    else if t = 1 then quatLeftIsom su2EscG2 norm_su2EscG2
    else LinearIsometryEquiv.refl ℝ ℍ
  have hnorm_tr : ∀ t, ‖clockSwitchedTraj hs Fs Us q₀ t‖ = 1 :=
    norm_clockSwitchedTraj hs Fs Us hq₀_norm (fun _ x hx1 => nematicBodyField_tangent (1 : ℍ) x hx1)
  have htr1 : clockSwitchedTraj hs Fs Us q₀ 1 = SpineSU2.qI := by
    change Us 0 (normalizedResidualUpdate (hs 0) (Fs 0) q₀) = SpineSU2.qI
    have hhs0 : hs 0 = 0 := by simp [hs]
    have hUs0 : Us 0 = quatLeftIsom su2EscG1 norm_su2EscG1 := by simp [Us]
    rw [hhs0, hUs0, normalizedResidualUpdate_zero_step _ q₀ hq₀_norm]
    change su2EscG1 * q₀ = SpineSU2.qI
    ext <;> simp [su2EscG1, q₀, SpineSU2.qI] <;> norm_num
  have htr1_en : nematicEnergy (1 : ℍ) (clockSwitchedTraj hs Fs Us q₀ 1) = 0 := by
    rw [htr1]; unfold nematicEnergy; simp [SpineSU2.qI, Quaternion.inner_def]
  set q₂ : ℍ := ⟨-(4 / 5), 0, 0, -(3 / 5)⟩
  have htr2 : clockSwitchedTraj hs Fs Us q₀ 2 = q₂ := by
    change Us 1 (normalizedResidualUpdate (hs 1) (Fs 1) (clockSwitchedTraj hs Fs Us q₀ 1)) = q₂
    have hhs1 : hs 1 = 0 := by simp [hs]
    have hUs1 : Us 1 = quatLeftIsom su2EscG2 norm_su2EscG2 := by simp [Us]
    have hqI_norm : ‖SpineSU2.qI‖ = 1 :=
      quat_norm_eq_one_of_normSq (by simp [SpineSU2.qI, Quaternion.normSq_def'])
    rw [htr1, hhs1, hUs1, normalizedResidualUpdate_zero_step _ SpineSU2.qI hqI_norm]
    change su2EscG2 * SpineSU2.qI = q₂
    ext <;> simp [su2EscG2, q₂, SpineSU2.qI]
  have htr2_imK : (clockSwitchedTraj hs Fs Us q₀ 2).imK = -(3 / 5 : ℝ) := by
    rw [htr2]
  have hq₂_inner : inner ℝ (1 : ℍ) q₂ = -(4 / 5 : ℝ) := by simp [q₂, Quaternion.inner_def]
  have htr2_neg : clockSwitchedTraj hs Fs Us q₀ 2 ∈ negBasin (1 : ℍ) :=
    ⟨hnorm_tr 2, by rw [htr2, hq₂_inner]; norm_num⟩
  have htr2_en : nematicEnergy (1 : ℍ) (clockSwitchedTraj hs Fs Us q₀ 2) = -(8 / 25 : ℝ) := by
    rw [htr2]; unfold nematicEnergy; rw [hq₂_inner]; norm_num
  have htr3_eq : clockSwitchedTraj hs Fs Us q₀ 3
      = bodyRetractionStep (1 : ℍ) h (clockSwitchedTraj hs Fs Us q₀ 2) := by
    change Us 2 (normalizedResidualUpdate (hs 2) (Fs 2) (clockSwitchedTraj hs Fs Us q₀ 2)) = _
    have hhs2 : hs 2 = h := by simp [hs]
    have hUs2 : Us 2 = LinearIsometryEquiv.refl ℝ ℍ := by simp [Us]
    rw [hhs2, hUs2]; rfl
  have htr2_ne_fix : bodyRetractionStep (1 : ℍ) h (clockSwitchedTraj hs Fs Us q₀ 2)
      ≠ clockSwitchedTraj hs Fs Us q₀ 2 := by
    intro hfix
    rw [bodyRetractionStep_fixed_iff h1_norm (hnorm_tr 2) hh0, htr2] at hfix
    rcases hfix with h0 | h1 | hm1
    · rw [hq₂_inner] at h0; norm_num at h0
    · have := congrArg (fun q : ℍ => q.re) h1; simp [q₂] at this; norm_num at this
    · have := congrArg (fun q : ℍ => q.re) hm1; simp [q₂] at this; norm_num at this
  have htr3_en_lt : nematicEnergy (1 : ℍ) (clockSwitchedTraj hs Fs Us q₀ 3)
      < nematicEnergy (1 : ℍ) (clockSwitchedTraj hs Fs Us q₀ 2) := by
    rw [htr3_eq]; exact (ha3.1 _ (hnorm_tr 2)).2.2 htr2_ne_fix
  have htr3_neg : clockSwitchedTraj hs Fs Us q₀ 3 ∈ negBasin (1 : ℍ) := by
    rw [htr3_eq]; exact ha3.2.2.2.2.2.2.1 _ htr2_neg
  exact ⟨hq₀_pos, hq₀_en, haut_trap, hnoncomm, hnorm_tr, rfl, htr1, htr1_en,
    by rw [hq₀_en, htr1_en]; norm_num, htr2, htr2_imK, htr2_neg, htr2_en, htr3_eq, htr3_neg,
    htr3_en_lt⟩

private lemma thm1_part_b2b (u A : ℍ) (h : ℝ) (hu : ‖u‖ = 1) (hA : ‖A‖ = 1)
    (hc_pos : 0 < |inner ℝ u A|) (hc_lt1 : |inner ℝ u A| < 1) (hh0 : 0 < h) (hh2 : h ≤ 2) :
    let B := bodyRetractionStep u h A
    let g_reset := A * star B
    let hs : ℕ → ℝ := fun t => if t % 2 = 0 then h else 0
    let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField u
    let Us : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
      if t % 2 = 0 then LinearIsometryEquiv.refl ℝ ℍ
      else quatLeftIsom g_reset (norm_quat_reset u h hA)
    let tr := clockSwitchedTraj hs Fs Us A
    ‖B‖ = 1 ∧ ‖g_reset‖ = 1 ∧ B ≠ A ∧ nematicEnergy u B < nematicEnergy u A ∧
    (∀ t, ‖tr t‖ = 1) ∧
    (∀ k : ℕ, tr (2 * k) = A ∧ tr (2 * k + 1) = B ∧
      tr (2 * k + 1) = bodyRetractionStep u h (tr (2 * k)) ∧
      tr (2 * (k + 1)) = quatLeftIsom g_reset (norm_quat_reset u h hA) (tr (2 * k + 1))) ∧
    tr 0 = A ∧ tr 1 = B ∧ tr 2 = A := by
  dsimp only
  set B := bodyRetractionStep u h A
  set g_reset := A * star B
  have hLyap := bodyRetractionStep_strictLyapunov hu hh0 hh2
  have hB_norm : ‖B‖ = 1 := (hLyap A hA).1
  have hg_norm : ‖g_reset‖ = 1 := norm_quat_reset u h hA
  have hB_ne_A : B ≠ A := by
    intro hfix
    rw [bodyRetractionStep_fixed_iff hu hA hh0] at hfix
    rcases hfix with h0 | rfl | rfl
    · rw [h0, abs_zero] at hc_pos; linarith
    · rw [real_inner_self_eq_norm_sq, hu] at hc_lt1; norm_num at hc_lt1
    · rw [inner_neg_right, real_inner_self_eq_norm_sq, hu] at hc_lt1; norm_num at hc_lt1
  have hEB_lt : nematicEnergy u B < nematicEnergy u A := (hLyap A hA).2.2 hB_ne_A
  let hs : ℕ → ℝ := fun t => if t % 2 = 0 then h else 0
  let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField u
  let Us : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
    if t % 2 = 0 then LinearIsometryEquiv.refl ℝ ℍ
    else quatLeftIsom g_reset (norm_quat_reset u h hA)
  have hnorm_tr : ∀ t, ‖clockSwitchedTraj hs Fs Us A t‖ = 1 :=
    norm_clockSwitchedTraj hs Fs Us hA (fun _ x hx1 => nematicBodyField_tangent u x hx1)
  have hper : ∀ k : ℕ, clockSwitchedTraj hs Fs Us A (2 * k) = A ∧
      clockSwitchedTraj hs Fs Us A (2 * k + 1) = B := by
    intro k
    induction k with
    | zero =>
      refine ⟨rfl, ?_⟩
      change Us 0 (normalizedResidualUpdate (hs 0) (Fs 0) A) = B
      have hhs0 : hs 0 = h := by simp [hs]
      have hUs0 : Us 0 = LinearIsometryEquiv.refl ℝ ℍ := by simp [Us]
      rw [hhs0, hUs0]; rfl
    | succ k ih =>
      have hstep_even : clockSwitchedTraj hs Fs Us A (2 * (k + 1)) = A := by
        have h2 : 2 * (k + 1) = (2 * k + 1) + 1 := by omega
        rw [h2]
        change Us (2 * k + 1) (normalizedResidualUpdate (hs (2 * k + 1)) (Fs (2 * k + 1))
          (clockSwitchedTraj hs Fs Us A (2 * k + 1))) = A
        have hhs1 : hs (2 * k + 1) = 0 := by simp [hs]
        have hUs1 : Us (2 * k + 1) = quatLeftIsom g_reset (norm_quat_reset u h hA) := by simp [Us]
        rw [ih.2, hhs1, hUs1, normalizedResidualUpdate_zero_step _ B hB_norm]
        change g_reset * B = A
        simp only [g_reset, mul_assoc, quat_star_mul_self_unit hB_norm, mul_one]
      have hstep_odd : clockSwitchedTraj hs Fs Us A (2 * (k + 1) + 1) = B := by
        change Us (2 * (k + 1)) (normalizedResidualUpdate (hs (2 * (k + 1))) (Fs (2 * (k + 1)))
          (clockSwitchedTraj hs Fs Us A (2 * (k + 1)))) = B
        have hhs2 : hs (2 * (k + 1)) = h := by simp [hs]
        have hUs2 : Us (2 * (k + 1)) = LinearIsometryEquiv.refl ℝ ℍ := by simp [Us]
        rw [hstep_even, hhs2, hUs2]; rfl
      exact ⟨hstep_even, hstep_odd⟩
  have hper_full : ∀ k : ℕ, clockSwitchedTraj hs Fs Us A (2 * k) = A ∧
      clockSwitchedTraj hs Fs Us A (2 * k + 1) = B ∧
      clockSwitchedTraj hs Fs Us A (2 * k + 1) = bodyRetractionStep u h (clockSwitchedTraj hs Fs Us A (2 * k)) ∧
      clockSwitchedTraj hs Fs Us A (2 * (k + 1)) = quatLeftIsom g_reset (norm_quat_reset u h hA) (clockSwitchedTraj hs Fs Us A (2 * k + 1)) := by
    intro k
    refine ⟨(hper k).1, (hper k).2, ?_, ?_⟩
    · rw [(hper k).1, (hper k).2]
    · rw [(hper (k + 1)).1, (hper k).2]
      change A = g_reset * B
      simp only [g_reset, mul_assoc, quat_star_mul_self_unit hB_norm, mul_one]
  exact ⟨hB_norm, hg_norm, hB_ne_A, hEB_lt, hnorm_tr, hper_full, (hper 0).1, (hper 0).2, (hper 1).1⟩

private lemma thm1_part_b2c {D : ℕ} (hD : 2 ≤ D) (c₀ s₀ h : ℝ)
    (hcs₀ : c₀ ^ 2 + s₀ ^ 2 = 1) (hc_pos : 0 < |c₀|) (hc_lt1 : |c₀| < 1)
    (hh0 : 0 < h) (hh2 : h ≤ 2) :
    let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
    let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
    let A : EuclideanSpace ℝ (Fin D) := c₀ • e0 + s₀ • e1
    let B := bodyRetractionStep e0 h A
    let R_reset : Matrix (Fin D) (Fin D) ℝ :=
      planarRot01Mat D (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)
    let U_reset := planarRot01Isom hD (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)
      (planarReset_sq_add_sq hcs₀ h)
    let hs : ℕ → ℝ := fun t => if t % 2 = 0 then h else 0
    let Fs : ℕ → EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D) := fun _ => nematicBodyField e0
    let Us : ℕ → (EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)) := fun t =>
      if t % 2 = 0 then LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))
      else U_reset
    let tr := clockSwitchedTraj hs Fs Us A
    ‖A‖ = 1 ∧ ‖B‖ = 1 ∧ B ≠ A ∧ nematicEnergy e0 B < nematicEnergy e0 A ∧
    IsOrthogonal R_reset ∧ R_reset.det = 1 ∧
    (∀ t, ‖tr t‖ = 1) ∧
    (∀ k : ℕ, tr (2 * k) = A ∧ tr (2 * k + 1) = B ∧
      tr (2 * k + 1) = bodyRetractionStep e0 h (tr (2 * k)) ∧
      tr (2 * (k + 1)) = U_reset (tr (2 * k + 1))) ∧
    tr 0 = A ∧ tr 1 = B ∧ tr 2 = A := by
  dsimp only
  set e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
  set e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
  set A : EuclideanSpace ℝ (Fin D) := c₀ • e0 + s₀ • e1
  set B := bodyRetractionStep e0 h A
  have he0_norm : ‖e0‖ = 1 := by simp [e0]
  have he1_norm : ‖e1‖ = 1 := by simp [e1]
  have he00 : inner ℝ e0 e0 = 1 := by rw [real_inner_self_eq_norm_sq, he0_norm]; norm_num
  have he11 : inner ℝ e1 e1 = 1 := by rw [real_inner_self_eq_norm_sq, he1_norm]; norm_num
  have he01 : inner ℝ e0 e1 = 0 := by
    simp [e0, e1, EuclideanSpace.inner_single_left]
  have he10 : inner ℝ e1 e0 = 0 := by rw [real_inner_comm, he01]
  have hA_norm : ‖A‖ = 1 := by
    have hsq : ‖A‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq]
      simp only [A, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        he00, he11, he01, he10]
      nlinarith
    nlinarith [norm_nonneg A]
  have hA_inner : inner ℝ e0 A = c₀ := by
    simp only [A, inner_add_right, real_inner_smul_right, he00, he01]; ring
  have hLyap := bodyRetractionStep_strictLyapunov he0_norm hh0 hh2
  have hB_norm : ‖B‖ = 1 := (hLyap A hA_norm).1
  have hB_ne_A : B ≠ A := by
    intro hfix
    rw [bodyRetractionStep_fixed_iff he0_norm hA_norm hh0] at hfix
    rcases hfix with h0 | h1 | hm1
    · rw [hA_inner] at h0; rw [h0, abs_zero] at hc_pos; linarith
    · have := congrArg (fun v => inner ℝ e0 v) h1
      rw [hA_inner, he00] at this; rw [this] at hc_lt1; norm_num at hc_lt1
    · have := congrArg (fun v => inner ℝ e0 v) hm1
      rw [hA_inner, inner_neg_right, he00] at this; rw [this] at hc_lt1; norm_num at hc_lt1
  have hEB_lt : nematicEnergy e0 B < nematicEnergy e0 A := (hLyap A hA_norm).2.2 hB_ne_A
  have hA1 : inner ℝ A A = 1 := by rw [real_inner_self_eq_norm_sq, hA_norm]; norm_num
  set denom := Real.sqrt (1 + h ^ 2 * c₀ ^ 2 * (1 - c₀ ^ 2))
  have hB_span : B = (bodyRetractCos c₀ h) • e0 + (bodyRetractSin c₀ s₀ h) • e1 := by
    have hraw_eq : A + h • nematicBodyField e0 A =
        (c₀ * (1 + h * (1 - c₀ ^ 2))) • e0 + (s₀ * (1 - h * c₀ ^ 2)) • e1 := by
      rw [nematicBodyField_eq e0 A, hA_inner]
      ext i
      simp only [A, PiLp.add_apply, PiLp.sub_apply, PiLp.smul_apply, smul_eq_mul]
      ring
    have hnorm_raw : ‖A + h • nematicBodyField e0 A‖ = denom := by
      have hsq := norm_sq_add_smul_of_unit_tangent A (nematicBodyField e0 A) h hA1
        (nematicBodyField_tangent e0 A hA1)
      rw [nematicBodyField_norm_sq he0_norm hA_norm, hA_inner] at hsq
      have hsq' : ‖A + h • nematicBodyField e0 A‖ ^ 2
          = 1 + h ^ 2 * c₀ ^ 2 * (1 - c₀ ^ 2) := by linarith
      unfold denom
      rw [← hsq', Real.sqrt_sq (norm_nonneg _)]
    unfold B bodyRetractionStep normalizedResidualUpdate NormedSpace.normalize
      bodyRetractCos bodyRetractSin
    rw [hnorm_raw, hraw_eq, smul_add, smul_smul, smul_smul]
    simp only [denom, div_eq_inv_mul]
  have hcsB : (bodyRetractCos c₀ h) ^ 2 + (bodyRetractSin c₀ s₀ h) ^ 2 = 1 := by
    have h1 : ‖(bodyRetractCos c₀ h) • e0 + (bodyRetractSin c₀ s₀ h) • e1‖ ^ 2 = 1 := by
      rw [← hB_span, hB_norm]; norm_num
    rw [← real_inner_self_eq_norm_sq] at h1
    simp only [inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
      he00, he11, he01, he10] at h1
    linarith
  have hcsR : (planarResetCos c₀ s₀ h) ^ 2 + (planarResetSin c₀ s₀ h) ^ 2 = 1 :=
    planarReset_sq_add_sq hcs₀ h
  let R_reset := planarRot01Mat D (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)
  have hR_orth : IsOrthogonal R_reset := isOrthogonal_planarRot01Mat hD hcsR
  have hR_det : R_reset.det = 1 := det_planarRot01Mat hD hcsR
  let U_reset := planarRot01Isom hD (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h) hcsR
  let hs : ℕ → ℝ := fun t => if t % 2 = 0 then h else 0
  let Fs : ℕ → EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D) := fun _ => nematicBodyField e0
  let Us : ℕ → (EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)) := fun t =>
    if t % 2 = 0 then LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))
    else U_reset
  have hnorm_tr : ∀ t, ‖clockSwitchedTraj hs Fs Us A t‖ = 1 :=
    norm_clockSwitchedTraj hs Fs Us hA_norm (fun _ x hx1 => nematicBodyField_tangent e0 x hx1)
  have hreset_B : U_reset B = A := by
    rw [hB_span]
    change WithLp.toLp 2 (R_reset *ᵥ ((bodyRetractCos c₀ h) • e0 + (bodyRetractSin c₀ s₀ h) • e1).ofLp) = A
    have hm := planarRot01Mat_mulVec_span hD (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)
      (bodyRetractCos c₀ h) (bodyRetractSin c₀ s₀ h)
    dsimp only at hm
    rw [hm]
    have hc_id : planarResetCos c₀ s₀ h * bodyRetractCos c₀ h
        - planarResetSin c₀ s₀ h * bodyRetractSin c₀ s₀ h = c₀ := by
      have : planarResetCos c₀ s₀ h * bodyRetractCos c₀ h
          - planarResetSin c₀ s₀ h * bodyRetractSin c₀ s₀ h
          = c₀ * ((bodyRetractCos c₀ h) ^ 2 + (bodyRetractSin c₀ s₀ h) ^ 2) := by
        unfold planarResetCos planarResetSin; ring
      rw [this, hcsB, mul_one]
    have hs_id : planarResetSin c₀ s₀ h * bodyRetractCos c₀ h
        + planarResetCos c₀ s₀ h * bodyRetractSin c₀ s₀ h = s₀ := by
      have : planarResetSin c₀ s₀ h * bodyRetractCos c₀ h
          + planarResetCos c₀ s₀ h * bodyRetractSin c₀ s₀ h
          = s₀ * ((bodyRetractCos c₀ h) ^ 2 + (bodyRetractSin c₀ s₀ h) ^ 2) := by
        unfold planarResetCos planarResetSin; ring
      rw [this, hcsB, mul_one]
    rw [hc_id, hs_id]
  have hper : ∀ k : ℕ, clockSwitchedTraj hs Fs Us A (2 * k) = A ∧
      clockSwitchedTraj hs Fs Us A (2 * k + 1) = B := by
    intro k
    induction k with
    | zero =>
      refine ⟨rfl, ?_⟩
      change Us 0 (normalizedResidualUpdate (hs 0) (Fs 0) A) = B
      have hhs0 : hs 0 = h := by simp [hs]
      have hUs0 : Us 0 = LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D)) := by simp [Us]
      rw [hhs0, hUs0]; rfl
    | succ k ih =>
      have hstep_even : clockSwitchedTraj hs Fs Us A (2 * (k + 1)) = A := by
        have h2 : 2 * (k + 1) = (2 * k + 1) + 1 := by omega
        rw [h2]
        change Us (2 * k + 1) (normalizedResidualUpdate (hs (2 * k + 1)) (Fs (2 * k + 1))
          (clockSwitchedTraj hs Fs Us A (2 * k + 1))) = A
        have hhs1 : hs (2 * k + 1) = 0 := by simp [hs]
        have hUs1 : Us (2 * k + 1) = U_reset := by simp [Us]
        rw [ih.2, hhs1, hUs1, normalizedResidualUpdate_zero_step _ B hB_norm]
        exact hreset_B
      have hstep_odd : clockSwitchedTraj hs Fs Us A (2 * (k + 1) + 1) = B := by
        change Us (2 * (k + 1)) (normalizedResidualUpdate (hs (2 * (k + 1))) (Fs (2 * (k + 1)))
          (clockSwitchedTraj hs Fs Us A (2 * (k + 1)))) = B
        have hhs2 : hs (2 * (k + 1)) = h := by simp [hs]
        have hUs2 : Us (2 * (k + 1)) = LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D)) := by
          simp [Us]
        rw [hstep_even, hhs2, hUs2]; rfl
      exact ⟨hstep_even, hstep_odd⟩
  have hper_full : ∀ k : ℕ, clockSwitchedTraj hs Fs Us A (2 * k) = A ∧
      clockSwitchedTraj hs Fs Us A (2 * k + 1) = B ∧
      clockSwitchedTraj hs Fs Us A (2 * k + 1) = bodyRetractionStep e0 h (clockSwitchedTraj hs Fs Us A (2 * k)) ∧
      clockSwitchedTraj hs Fs Us A (2 * (k + 1)) = U_reset (clockSwitchedTraj hs Fs Us A (2 * k + 1)) := by
    intro k
    refine ⟨(hper k).1, (hper k).2, ?_, ?_⟩
    · rw [(hper k).1, (hper k).2]
    · rw [(hper (k + 1)).1, (hper k).2, hreset_B]
  exact ⟨hA_norm, hB_norm, hB_ne_A, hEB_lt, hR_orth, hR_det, hnorm_tr, hper_full,
    (hper 0).1, (hper 0).2, (hper 1).1⟩

private lemma thm1_part_b2d {D : ℕ} (hD : 3 ≤ D) (h : ℝ) (hh0 : 0 < h) (hh2 : h ≤ 2) :
    let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
    let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
    let e2 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨2, by omega⟩ (1 : ℝ)
    let x₀ : EuclideanSpace ℝ (Fin D) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
    IsOrthogonal (gaugeRot01 D) ∧ (gaugeRot01 D).det = 1 ∧
    IsOrthogonal (gaugeRot12 D) ∧ (gaugeRot12 D).det = 1 ∧
    (∀ (band : ℕ → Fin 3) (y₀ : EuclideanSpace ℝ (Fin D)), ‖y₀‖ = 1 →
      ∀ t, ‖threeBandTraj hD e0 h band y₀ t‖ = 1) ∧
    (let band_fm : ℕ → Fin 3 := fun t => if t = 0 then 0 else if t = 1 then 1 else 2
     let band_mf : ℕ → Fin 3 := fun t => if t = 0 then 1 else if t = 1 then 0 else 2
     threeBandTraj hD e0 h band_fm e0 0 = e0 ∧
     threeBandTraj hD e0 h band_fm e0 1 = e1 ∧
     threeBandTraj hD e0 h band_fm e0 2 = e2 ∧
     threeBandTraj hD e0 h band_mf e0 2 = e1 ∧
     threeBandTraj hD e0 h band_fm e0 2 ≠ threeBandTraj hD e0 h band_mf e0 2 ∧
     dist (threeBandTraj hD e0 h band_fm e0 2) (threeBandTraj hD e0 h band_mf e0 2)
       = Real.sqrt 2) ∧
    (let band_3 : ℕ → Fin 3 := fun t => if t = 0 then 2 else if t = 1 then 0 else if t = 2 then 1 else 2
     let tr := threeBandTraj hD e0 h band_3 x₀
     tr 0 = x₀ ∧ x₀ ∈ posBasin e0 ∧
     tr 1 = bodyRetractionStep e0 h x₀ ∧ tr 1 ≠ x₀ ∧ tr 1 ∈ posBasin e0 ∧
     nematicEnergy e0 (tr 1) < nematicEnergy e0 x₀ ∧
     tr 2 ≠ tr 1 ∧ tr 2 ∈ negBasin e0 ∧
     tr 3 ≠ tr 2 ∧ tr 3 ∈ negBasin e0 ∧ 0 < inner ℝ e2 (tr 3) ∧
     tr 4 = bodyRetractionStep e0 h (tr 3) ∧ tr 4 ≠ tr 3 ∧ tr 4 ∈ negBasin e0 ∧
     nematicEnergy e0 (tr 4) < nematicEnergy e0 (tr 3) ∧ nematicEnergy e0 (tr 3) < 0) := by
  dsimp only
  have hD0 : 0 < D := by omega
  have hD1 : 1 < D := by omega
  have hD2 : 2 < D := by omega
  set e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, hD0⟩ (1 : ℝ)
  set e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, hD1⟩ (1 : ℝ)
  set e2 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨2, hD2⟩ (1 : ℝ)
  set x₀ : EuclideanSpace ℝ (Fin D) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
  have h12 : (⟨1, hD1⟩ : Fin D) ≠ ⟨2, hD2⟩ := fun h' => absurd (congrArg Fin.val h') (by norm_num)
  have he0_norm : ‖e0‖ = 1 := by simp [e0]
  have he1_norm : ‖e1‖ = 1 := by simp [e1]
  have he2_norm : ‖e2‖ = 1 := by simp [e2]
  have he00 : inner ℝ e0 e0 = 1 := by rw [real_inner_self_eq_norm_sq, he0_norm]; norm_num
  have he11 : inner ℝ e1 e1 = 1 := by rw [real_inner_self_eq_norm_sq, he1_norm]; norm_num
  have he22 : inner ℝ e2 e2 = 1 := by rw [real_inner_self_eq_norm_sq, he2_norm]; norm_num
  have he01 : inner ℝ e0 e1 = 0 := by simp [e0, e1, EuclideanSpace.inner_single_left]
  have he10 : inner ℝ e1 e0 = 0 := by rw [real_inner_comm, he01]
  have he02 : inner ℝ e0 e2 = 0 := by simp [e0, e2, EuclideanSpace.inner_single_left]
  have he20 : inner ℝ e2 e0 = 0 := by rw [real_inner_comm, he02]
  have he21 : inner ℝ e2 e1 = 0 := by simp [e1, e2, EuclideanSpace.inner_single_left]
  have hrot01_e0 : orthMatIsom (gaugeRot01 D) (isOrthogonal_gaugeRot01_local hD) e0 = e1 := by
    ext i
    change (gaugeRot01 D *ᵥ e0.ofLp) i = e1 i
    rw [Matrix.mulVec, dotProduct]
    have hsum : (∑ k : Fin D, gaugeRot01 D i k * e0.ofLp k) = gaugeRot01 D i ⟨0, hD0⟩ := by
      rw [Finset.sum_eq_single (⟨0, hD0⟩ : Fin D)]
      · simp [e0]
      · intro k _ hk; simp [e0, hk]
      · intro h'; exact absurd (Finset.mem_univ _) h'
    rw [hsum]
    by_cases hi1 : i.val = 1
    · have heq : i = ⟨1, hD1⟩ := Fin.ext hi1; subst heq
      simp [gaugeRot01, e1]
    · have hne : i ≠ ⟨1, hD1⟩ := fun h' => hi1 (congrArg Fin.val h')
      have hne0 : ¬ (2 ≤ i.val ∧ i = ⟨0, hD0⟩) := by
        rintro ⟨h2, heq⟩; have := congrArg Fin.val heq; dsimp only at this; omega
      simp [gaugeRot01, hi1, hne, hne0, e1]
  have hrot01_e1 : orthMatIsom (gaugeRot01 D) (isOrthogonal_gaugeRot01_local hD) e1 = -e0 := by
    ext i
    change (gaugeRot01 D *ᵥ e1.ofLp) i = (-e0) i
    rw [Matrix.mulVec, dotProduct]
    have hsum : (∑ k : Fin D, gaugeRot01 D i k * e1.ofLp k) = gaugeRot01 D i ⟨1, hD1⟩ := by
      rw [Finset.sum_eq_single (⟨1, hD1⟩ : Fin D)]
      · simp [e1]
      · intro k _ hk; simp [e1, hk]
      · intro h'; exact absurd (Finset.mem_univ _) h'
    rw [hsum]
    by_cases hi0 : i.val = 0
    · have heq : i = ⟨0, hD0⟩ := Fin.ext hi0; subst heq
      simp [gaugeRot01, e0]
    · have hne : i ≠ ⟨0, hD0⟩ := fun h' => hi0 (congrArg Fin.val h')
      have hne1 : ¬ (2 ≤ i.val ∧ i = ⟨1, hD1⟩) := by
        rintro ⟨h2, heq⟩; have := congrArg Fin.val heq; dsimp only at this; omega
      simp [gaugeRot01, hi0, hne, hne1, e0]
  have hrot12_e1 : orthMatIsom (gaugeRot12 D) (isOrthogonal_gaugeRot12_local hD) e1 = e2 := by
    ext i
    change (gaugeRot12 D *ᵥ e1.ofLp) i = e2 i
    rw [Matrix.mulVec, dotProduct]
    have hsum : (∑ k : Fin D, gaugeRot12 D i k * e1.ofLp k) = gaugeRot12 D i ⟨1, hD1⟩ := by
      rw [Finset.sum_eq_single (⟨1, hD1⟩ : Fin D)]
      · simp [e1]
      · intro k _ hk; simp [e1, hk]
      · intro h'; exact absurd (Finset.mem_univ _) h'
    rw [hsum]
    by_cases hi2 : i.val = 2
    · have heq : i = ⟨2, hD2⟩ := Fin.ext hi2; subst heq
      simp [gaugeRot12, e2]
    · have hne : i ≠ ⟨2, hD2⟩ := fun h' => hi2 (congrArg Fin.val h')
      have hne1 : ¬ ((i.val = 0 ∨ 3 ≤ i.val) ∧ i = ⟨1, hD1⟩) := by
        rintro ⟨h03, heq⟩; have := congrArg Fin.val heq; dsimp only at this; omega
      simp [gaugeRot12, hi2, hne, hne1, e2]
  have hrot12_e0 : orthMatIsom (gaugeRot12 D) (isOrthogonal_gaugeRot12_local hD) e0 = e0 := by
    ext i
    change (gaugeRot12 D *ᵥ e0.ofLp) i = e0 i
    rw [Matrix.mulVec, dotProduct]
    have hsum : (∑ k : Fin D, gaugeRot12 D i k * e0.ofLp k) = gaugeRot12 D i ⟨0, hD0⟩ := by
      rw [Finset.sum_eq_single (⟨0, hD0⟩ : Fin D)]
      · simp [e0]
      · intro k _ hk; simp [e0, hk]
      · intro h'; exact absurd (Finset.mem_univ _) h'
    rw [hsum]
    by_cases hi0 : i.val = 0
    · have heq : i = ⟨0, hD0⟩ := Fin.ext hi0; subst heq
      simp [gaugeRot12, e0]
    · have hne : i ≠ ⟨0, hD0⟩ := fun h' => hi0 (congrArg Fin.val h')
      simp [gaugeRot12, hi0, hne, e0]
  have hunit : ∀ (band : ℕ → Fin 3) (y₀ : EuclideanSpace ℝ (Fin D)), ‖y₀‖ = 1 →
      ∀ t, ‖threeBandTraj hD e0 h band y₀ t‖ = 1 := fun band y₀ hy₀ =>
    norm_clockSwitchedTraj _ _ _ hy₀ (fun _ x hx1 => nematicBodyField_tangent e0 x hx1)
  refine ⟨isOrthogonal_gaugeRot01_local hD, det_gaugeRot01_local hD,
    isOrthogonal_gaugeRot12_local hD, det_gaugeRot12_local hD, hunit, ?_, ?_⟩
  · -- Non-Abelian fast/mid band-order separation
    set band_fm : ℕ → Fin 3 := fun t => if t = 0 then 0 else if t = 1 then 1 else 2
    set band_mf : ℕ → Fin 3 := fun t => if t = 0 then 1 else if t = 1 then 0 else 2
    have hfm1 : threeBandTraj hD e0 h band_fm e0 1 = e1 := by
      change threeBandU hD band_fm 0 (normalizedResidualUpdate (threeBandH h band_fm 0) (nematicBodyField e0) e0) = e1
      have hh0' : threeBandH h band_fm 0 = 0 := by simp [threeBandH, band_fm]
      have hu0' : threeBandU hD band_fm 0 = orthMatIsom (gaugeRot01 D) (isOrthogonal_gaugeRot01_local hD) := by
        simp [threeBandU, band_fm]
      rw [hh0', hu0', normalizedResidualUpdate_zero_step _ e0 he0_norm]
      exact hrot01_e0
    have hfm2 : threeBandTraj hD e0 h band_fm e0 2 = e2 := by
      change threeBandU hD band_fm 1 (normalizedResidualUpdate (threeBandH h band_fm 1) (nematicBodyField e0)
        (threeBandTraj hD e0 h band_fm e0 1)) = e2
      have hh1' : threeBandH h band_fm 1 = 0 := by simp [threeBandH, band_fm]
      have hu1' : threeBandU hD band_fm 1 = orthMatIsom (gaugeRot12 D) (isOrthogonal_gaugeRot12_local hD) := by
        simp [threeBandU, band_fm]
      rw [hfm1, hh1', hu1', normalizedResidualUpdate_zero_step _ e1 he1_norm]
      exact hrot12_e1
    have hmf1 : threeBandTraj hD e0 h band_mf e0 1 = e0 := by
      change threeBandU hD band_mf 0 (normalizedResidualUpdate (threeBandH h band_mf 0) (nematicBodyField e0) e0) = e0
      have hh0' : threeBandH h band_mf 0 = 0 := by simp [threeBandH, band_mf]
      have hu0' : threeBandU hD band_mf 0 = orthMatIsom (gaugeRot12 D) (isOrthogonal_gaugeRot12_local hD) := by
        simp [threeBandU, band_mf]
      rw [hh0', hu0', normalizedResidualUpdate_zero_step _ e0 he0_norm]
      exact hrot12_e0
    have hmf2 : threeBandTraj hD e0 h band_mf e0 2 = e1 := by
      change threeBandU hD band_mf 1 (normalizedResidualUpdate (threeBandH h band_mf 1) (nematicBodyField e0)
        (threeBandTraj hD e0 h band_mf e0 1)) = e1
      have hh1' : threeBandH h band_mf 1 = 0 := by simp [threeBandH, band_mf]
      have hu1' : threeBandU hD band_mf 1 = orthMatIsom (gaugeRot01 D) (isOrthogonal_gaugeRot01_local hD) := by
        simp [threeBandU, band_mf]
      rw [hmf1, hh1', hu1', normalizedResidualUpdate_zero_step _ e0 he0_norm]
      exact hrot01_e0
    have he2_ne_e1 : e2 ≠ e1 := by
      intro heq
      have := congrArg (fun v : EuclideanSpace ℝ (Fin D) => v ⟨2, hD2⟩) heq
      simp [e1, e2, h12.symm] at this
    have hdist : dist e2 e1 = Real.sqrt 2 := by
      rw [dist_eq_norm]
      have hsq : ‖e2 - e1‖ ^ 2 = 2 := by
        rw [norm_sub_sq_real, he2_norm, he1_norm, he21]; norm_num
      rw [← hsq, Real.sqrt_sq (norm_nonneg _)]
    exact ⟨rfl, hfm1, hfm2, hmf2, by rw [hfm2, hmf2]; exact he2_ne_e1,
      by rw [hfm2, hmf2]; exact hdist⟩
  · -- Genuine 3-band active trajectory (slow C0 -> fast C2 -> mid C2 -> slow C0)
    set band_3 : ℕ → Fin 3 := fun t => if t = 0 then 2 else if t = 1 then 0 else if t = 2 then 1 else 2
    have hx₀_norm : ‖x₀‖ = 1 := by
      have hsq : ‖x₀‖ ^ 2 = 1 := by
        rw [← real_inner_self_eq_norm_sq]
        simp only [x₀, inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
          he00, he11, he01, he10]
        norm_num
      nlinarith [norm_nonneg x₀]
    have hx₀_inner : inner ℝ e0 x₀ = 3 / 5 := by
      simp only [x₀, inner_add_right, real_inner_smul_right, he00, he01]; norm_num
    have hx₀_pos : x₀ ∈ posBasin e0 := ⟨hx₀_norm, by rw [hx₀_inner]; norm_num⟩
    have ha3 := thm1_part_a3a e0 h he0_norm hh0 hh2
    have htr1_eq : threeBandTraj hD e0 h band_3 x₀ 1 = bodyRetractionStep e0 h x₀ := by
      change threeBandU hD band_3 0 (normalizedResidualUpdate (threeBandH h band_3 0) (nematicBodyField e0) x₀) = _
      have hh0' : threeBandH h band_3 0 = h := by simp [threeBandH, band_3]
      have hu0' : threeBandU hD band_3 0 = LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D)) := by
        simp [threeBandU, band_3]
      rw [hh0', hu0']; rfl
    have htr1_ne : threeBandTraj hD e0 h band_3 x₀ 1 ≠ x₀ := by
      rw [htr1_eq]
      intro hfix
      rw [bodyRetractionStep_fixed_iff he0_norm hx₀_norm hh0] at hfix
      rcases hfix with h0 | h1 | hm1
      · rw [hx₀_inner] at h0; norm_num at h0
      · have := congrArg (fun v => inner ℝ e0 v) h1
        rw [hx₀_inner, he00] at this; norm_num at this
      · have := congrArg (fun v => inner ℝ e0 v) hm1
        rw [hx₀_inner, inner_neg_right, he00] at this; norm_num at this
    have htr1_pos : threeBandTraj hD e0 h band_3 x₀ 1 ∈ posBasin e0 := by
      rw [htr1_eq]; exact ha3.2.2.2.2.2.1 _ hx₀_pos
    have htr1_en : nematicEnergy e0 (threeBandTraj hD e0 h band_3 x₀ 1) < nematicEnergy e0 x₀ := by
      rw [htr1_eq]; exact (ha3.1 _ hx₀_norm).2.2 (htr1_eq ▸ htr1_ne)
    have hx₀1 : inner ℝ x₀ x₀ = 1 := by rw [real_inner_self_eq_norm_sq, hx₀_norm]; norm_num
    set denom := Real.sqrt (1 + h ^ 2 * (3 / 5 : ℝ) ^ 2 * (1 - (3 / 5 : ℝ) ^ 2))
    have hdenom_pos : 0 < denom := Real.sqrt_pos.mpr (by positivity)
    set cB := (3 / 5 + h * (3 / 5) * (16 / 25)) / denom
    set sB := (4 / 5 - h * (9 / 25) * (4 / 5)) / denom
    have hcB_pos : 0 < cB := div_pos (by linarith) hdenom_pos
    have hsB_pos : 0 < sB := div_pos (by nlinarith) hdenom_pos
    have htr1_span : threeBandTraj hD e0 h band_3 x₀ 1 = cB • e0 + sB • e1 := by
      rw [htr1_eq]
      have hraw_eq : x₀ + h • nematicBodyField e0 x₀ =
          (3 / 5 + h * (3 / 5) * (16 / 25)) • e0 + (4 / 5 - h * (9 / 25) * (4 / 5)) • e1 := by
        rw [nematicBodyField_eq e0 x₀, hx₀_inner]
        ext i
        simp only [x₀, PiLp.add_apply, PiLp.sub_apply, PiLp.smul_apply, smul_eq_mul]
        ring
      have hnorm_raw : ‖x₀ + h • nematicBodyField e0 x₀‖ = denom := by
        have hsq := norm_sq_add_smul_of_unit_tangent x₀ (nematicBodyField e0 x₀) h hx₀1
          (nematicBodyField_tangent e0 x₀ hx₀1)
        rw [nematicBodyField_norm_sq he0_norm hx₀_norm, hx₀_inner] at hsq
        have hsq' : ‖x₀ + h • nematicBodyField e0 x₀‖ ^ 2
            = 1 + h ^ 2 * (3 / 5 : ℝ) ^ 2 * (1 - (3 / 5 : ℝ) ^ 2) := by linarith
        unfold denom
        rw [← hsq', Real.sqrt_sq (norm_nonneg _)]
      unfold bodyRetractionStep normalizedResidualUpdate NormedSpace.normalize
      rw [hnorm_raw, hraw_eq, smul_add, smul_smul, smul_smul]
      simp only [cB, sB, div_eq_inv_mul]
    have hcsB : cB ^ 2 + sB ^ 2 = 1 := by
      have h1 : ‖cB • e0 + sB • e1‖ ^ 2 = 1 := by
        rw [← htr1_span, hunit band_3 x₀ hx₀_norm 1]; norm_num
      rw [← real_inner_self_eq_norm_sq] at h1
      simp only [inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right,
        he00, he11, he01, he10] at h1
      linarith
    have hsB_lt1 : sB < 1 := by nlinarith [sq_pos_of_pos hcB_pos]
    have htr2_span : threeBandTraj hD e0 h band_3 x₀ 2 = (-sB) • e0 + cB • e1 := by
      change threeBandU hD band_3 1 (normalizedResidualUpdate (threeBandH h band_3 1) (nematicBodyField e0)
        (threeBandTraj hD e0 h band_3 x₀ 1)) = _
      have hh1' : threeBandH h band_3 1 = 0 := by simp [threeBandH, band_3]
      have hu1' : threeBandU hD band_3 1 = orthMatIsom (gaugeRot01 D) (isOrthogonal_gaugeRot01_local hD) := by
        simp [threeBandU, band_3]
      rw [hh1', hu1', normalizedResidualUpdate_zero_step _ _ (hunit band_3 x₀ hx₀_norm 1), htr1_span]
      rw [map_add, map_smul, map_smul, hrot01_e0, hrot01_e1, smul_neg, ← neg_smul, add_comm]
    have htr2_in_e0 : inner ℝ e0 (threeBandTraj hD e0 h band_3 x₀ 2) = -sB := by
      rw [htr2_span]; simp only [inner_add_right, real_inner_smul_right, he00, he01]; ring
    have htr1_in_e0 : inner ℝ e0 (threeBandTraj hD e0 h band_3 x₀ 1) = cB := by
      rw [htr1_span]; simp only [inner_add_right, real_inner_smul_right, he00, he01]; ring
    have htr2_ne : threeBandTraj hD e0 h band_3 x₀ 2 ≠ threeBandTraj hD e0 h band_3 x₀ 1 := by
      intro heq
      have := congrArg (fun v => inner ℝ e0 v) heq
      rw [htr2_in_e0, htr1_in_e0] at this
      linarith
    have htr2_neg : threeBandTraj hD e0 h band_3 x₀ 2 ∈ negBasin e0 :=
      ⟨hunit band_3 x₀ hx₀_norm 2, by rw [htr2_in_e0]; linarith⟩
    have htr3_span : threeBandTraj hD e0 h band_3 x₀ 3 = (-sB) • e0 + cB • e2 := by
      change threeBandU hD band_3 2 (normalizedResidualUpdate (threeBandH h band_3 2) (nematicBodyField e0)
        (threeBandTraj hD e0 h band_3 x₀ 2)) = _
      have hh2' : threeBandH h band_3 2 = 0 := by simp [threeBandH, band_3]
      have hu2' : threeBandU hD band_3 2 = orthMatIsom (gaugeRot12 D) (isOrthogonal_gaugeRot12_local hD) := by
        simp [threeBandU, band_3]
      rw [hh2', hu2', normalizedResidualUpdate_zero_step _ _ (hunit band_3 x₀ hx₀_norm 2), htr2_span]
      rw [map_add, map_smul, map_smul, hrot12_e0, hrot12_e1]
    have htr3_in_e0 : inner ℝ e0 (threeBandTraj hD e0 h band_3 x₀ 3) = -sB := by
      rw [htr3_span]; simp only [inner_add_right, real_inner_smul_right, he00, he02]; ring
    have htr3_in_e2 : inner ℝ e2 (threeBandTraj hD e0 h band_3 x₀ 3) = cB := by
      rw [htr3_span]; simp only [inner_add_right, real_inner_smul_right, he20, he22]; ring
    have htr2_in_e2 : inner ℝ e2 (threeBandTraj hD e0 h band_3 x₀ 2) = 0 := by
      rw [htr2_span]; simp only [inner_add_right, real_inner_smul_right, he20, he21]; ring
    have htr3_ne : threeBandTraj hD e0 h band_3 x₀ 3 ≠ threeBandTraj hD e0 h band_3 x₀ 2 := by
      intro heq
      have := congrArg (fun v => inner ℝ e2 v) heq
      rw [htr3_in_e2, htr2_in_e2] at this
      linarith
    have htr3_neg : threeBandTraj hD e0 h band_3 x₀ 3 ∈ negBasin e0 :=
      ⟨hunit band_3 x₀ hx₀_norm 3, by rw [htr3_in_e0]; linarith⟩
    have htr3_en_neg : nematicEnergy e0 (threeBandTraj hD e0 h band_3 x₀ 3) < 0 :=
      (ha3.2.2.1 htr3_neg).2
    have htr4_eq : threeBandTraj hD e0 h band_3 x₀ 4
        = bodyRetractionStep e0 h (threeBandTraj hD e0 h band_3 x₀ 3) := by
      change threeBandU hD band_3 3 (normalizedResidualUpdate (threeBandH h band_3 3) (nematicBodyField e0)
        (threeBandTraj hD e0 h band_3 x₀ 3)) = _
      have hh3' : threeBandH h band_3 3 = h := by simp [threeBandH, band_3]
      have hu3' : threeBandU hD band_3 3 = LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D)) := by
        simp [threeBandU, band_3]
      rw [hh3', hu3']; rfl
    have htr4_ne : threeBandTraj hD e0 h band_3 x₀ 4 ≠ threeBandTraj hD e0 h band_3 x₀ 3 := by
      rw [htr4_eq]
      intro hfix
      rw [bodyRetractionStep_fixed_iff he0_norm (hunit band_3 x₀ hx₀_norm 3) hh0] at hfix
      rcases hfix with h0 | h1 | hm1
      · rw [htr3_in_e0] at h0; linarith
      · have := congrArg (fun v => inner ℝ e0 v) h1
        rw [htr3_in_e0, he00] at this; linarith
      · have := congrArg (fun v => inner ℝ e0 v) hm1
        rw [htr3_in_e0, inner_neg_right, he00] at this; linarith
    have htr4_neg : threeBandTraj hD e0 h band_3 x₀ 4 ∈ negBasin e0 := by
      rw [htr4_eq]; exact ha3.2.2.2.2.2.2.1 _ htr3_neg
    have htr4_en : nematicEnergy e0 (threeBandTraj hD e0 h band_3 x₀ 4)
        < nematicEnergy e0 (threeBandTraj hD e0 h band_3 x₀ 3) := by
      rw [htr4_eq]; exact (ha3.1 _ (hunit band_3 x₀ hx₀_norm 3)).2.2 (htr4_eq ▸ htr4_ne)
    exact ⟨rfl, hx₀_pos, htr1_eq, htr1_ne, htr1_pos, htr1_en,
      htr2_ne, htr2_neg, htr3_ne, htr3_neg, by rw [htr3_in_e2]; exact hcB_pos,
      htr4_eq, htr4_ne, htr4_neg, htr4_en, htr3_en_neg⟩

private lemma thm1_part_b3c {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
    (field : ℝ → E → E) (curve : ℝ → E) (L_lip M_bound K_var : ℝ)
    (hL : 0 ≤ L_lip) (hM : 0 ≤ M_bound) (hK : 0 ≤ K_var)
    (hunit : ∀ t : ℝ, ‖curve t‖ = 1)
    (htan : ∀ t : ℝ, ∀ x : E, inner ℝ x x = 1 → inner ℝ (field t x) x = 0)
    (hLip : ∀ t : ℝ, ∀ x z : E, ‖x‖ = 1 → ‖z‖ = 1 → ‖field t x - field t z‖ ≤ L_lip * ‖x - z‖)
    (hbound : ∀ t : ℝ, ‖field t (curve t)‖ ≤ M_bound)
    (hint : ∀ t h : ℝ, 0 ≤ h →
      IntervalIntegrable (fun s => field s (curve s)) MeasureTheory.volume t (t + h))
    (hexact : ∀ t h : ℝ, 0 ≤ h →
      curve (t + h) = curve t + ∫ s in t..t + h, field s (curve s))
    (hvar : ∀ t h : ℝ, 0 ≤ h → ∀ s ∈ Set.Ioc t (t + h),
      ‖field s (curve s) - field t (curve t)‖ ≤ K_var * (s - t)) :
    let approx : ℕ → ℕ → E := fun N =>
      clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (fun n => field ((n : ℝ) / (N : ℝ)))
        (fun _ => LinearIsometryEquiv.refl ℝ E) (curve 0)
    let τ : ℝ := (1 / 2 : ℝ) * M_bound ^ 2 + K_var / 2
    (∀ N : ℕ, 1 ≤ N → dist (approx N N) (curve 1) ≤ (τ * Real.exp L_lip) / (N : ℝ)) ∧
    Tendsto (fun N => dist (approx N N) (curve 1)) atTop (nhds 0) := by
  dsimp only
  let F : ℕ → ℕ → E → E := fun N n => field ((n : ℝ) / (N : ℝ))
  let U : ℕ → ℕ → (E ≃ₗᵢ[ℝ] E) := fun _ _ => LinearIsometryEquiv.refl ℝ E
  let step : ℕ → ℕ → E → E := fun N => clockSwitchedStep (fun _ => 1 / (N : ℝ)) (F N) (U N)
  let approx : ℕ → ℕ → E := fun N => clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (F N) (U N) (curve 0)
  let reference : ℕ → ℕ → E := fun N n => curve ((n : ℝ) / (N : ℝ))
  let τ : ℝ := (1 / 2 : ℝ) * M_bound ^ 2 + K_var / 2
  have hτ : 0 ≤ τ := by unfold τ; positivity
  have happrox_unit : ∀ N n, ‖approx N n‖ = 1 := fun N n =>
    norm_clockSwitchedTraj _ (F N) (U N) (hunit 0) (fun n x hx => htan _ x hx) n
  have hbound_N : ∀ N : ℕ, 1 ≤ N → dist (approx N N) (curve 1) ≤ (τ * Real.exp L_lip) / (N : ℝ) := by
    intro N hN
    have hNpos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hN)
    have href_N : reference N N = curve 1 := by
      simp only [reference, div_self hNpos.ne']
    rw [← href_N]
    refine endpointError_le_inv_depth (fun n => dist (approx N n) (reference N n)) L_lip τ N
      (by simp [approx, reference, clockSwitchedTraj]) (fun n => ?_) hN hL hτ
    have hstable : dist (step N n (approx N n)) (step N n (reference N n)) ≤
        (1 + (1 / (N : ℝ)) * L_lip) * dist (approx N n) (reference N n) := by
      have h1a : inner ℝ (approx N n) (approx N n) = 1 := by
        rw [real_inner_self_eq_norm_sq, happrox_unit N n]; norm_num
      have h1r : inner ℝ (reference N n) (reference N n) = 1 := by
        rw [real_inner_self_eq_norm_sq, hunit _]; norm_num
      exact dist_clockSwitchedStep_le (fun _ => 1 / (N : ℝ)) (F N) (U N) L_lip n
        (happrox_unit N n) (hunit _) (htan _ _ h1a) (htan _ _ h1r)
        (by positivity) (hLip _ _ _ (happrox_unit N n) (hunit _))
    have hlocal : dist (step N n (reference N n)) (reference N (n + 1)) ≤ τ * (1 / (N : ℝ)) ^ 2 := by
      set t : ℝ := (n : ℝ) / (N : ℝ)
      set h : ℝ := 1 / (N : ℝ)
      have hh : 0 ≤ h := by positivity
      have hstep_eq : step N n (reference N n) = normalizedResidualUpdate h (field t) (curve t) := rfl
      have href_next : reference N (n + 1) = curve (t + h) := by
        simp only [reference, t, h, Nat.cast_add, Nat.cast_one, add_div]
      rw [hstep_eq, href_next, dist_eq_norm]
      have h1r : inner ℝ (curve t) (curve t) = 1 := by
        rw [real_inner_self_eq_norm_sq, hunit t]; norm_num
      have hode := normalizedResidualUpdate_ode_localError_le field curve t h K_var hh h1r
        (htan t (curve t) h1r) (hint t h hh) (hexact t h hh) (hvar t h hh)
      have hsq_le : ‖field t (curve t)‖ ^ 2 ≤ M_bound ^ 2 := by
        have hb := hbound t
        nlinarith [norm_nonneg (field t (curve t))]
      calc ‖normalizedResidualUpdate h (field t) (curve t) - curve (t + h)‖
          ≤ (1 / 2 : ℝ) * h ^ 2 * ‖field t (curve t)‖ ^ 2 + (K_var / 2) * h ^ 2 := hode
        _ ≤ (1 / 2 : ℝ) * h ^ 2 * M_bound ^ 2 + (K_var / 2) * h ^ 2 := by
            have : (1 / 2 : ℝ) * h ^ 2 * ‖field t (curve t)‖ ^ 2 ≤ (1 / 2 : ℝ) * h ^ 2 * M_bound ^ 2 :=
              mul_le_mul_of_nonneg_left hsq_le (by positivity)
            linarith
        _ = τ * h ^ 2 := by unfold τ; ring
    exact nonautonomous_oneStepError_le (step N) (approx N) (reference N)
      (1 / (N : ℝ)) L_lip τ n rfl hstable hlocal
  refine ⟨hbound_N, ?_⟩
  refine squeeze_zero' (Eventually.of_forall fun N => dist_nonneg) ?_
    (tendsto_const_div_atTop_nhds_zero_nat (τ * Real.exp L_lip))
  filter_upwards [Filter.eventually_ge_atTop 1] with N hN
  exact hbound_N N hN

/-- **Theorem 1 — Strict-Lyapunov Dissipative Ceiling vs. Non-Dissipative Isometric-Transport
Escape & Multi-Tick Compositional Depth (Rung 0, `.rooted` via `Kuramoto.kuramotoEnergy`,
`Kuramoto.kuramotoGrad`, and `BridgeLohe.loheRHS`).** -/
theorem autonomous_vs_multiband_depth_expressivity :
    -- (a1) General discrete autonomous strict-Lyapunov ceiling
    (∀ {X : Type*} (S : Set X) (E : X → ℝ) (step : X → X),
      IsStrictLyapunovOn S E step →
      ∀ x₀ ∈ S,
        (∀ t, iterTraj step x₀ t ∈ S) ∧
        (∀ t₁ t₂, t₁ ≤ t₂ → E (iterTraj step x₀ t₂) ≤ E (iterTraj step x₀ t₁)) ∧
        (∀ T, (∃ t ≤ T, iterTraj step x₀ t ≠ x₀) → E (iterTraj step x₀ T) < E x₀) ∧
        (∀ T, iterTraj step x₀ T = x₀ → ∀ t ≤ T, iterTraj step x₀ t = x₀) ∧
        (∀ t₁ t₂, t₁ < t₂ → iterTraj step x₀ t₂ = iterTraj step x₀ t₁ →
          ∀ t, t₁ ≤ t → iterTraj step x₀ t = iterTraj step x₀ t₁) ∧
        (¬ ∃ t₁ t₂ t₃ : ℕ, t₁ < t₂ ∧ t₂ < t₃ ∧
          iterTraj step x₀ t₁ = iterTraj step x₀ t₃ ∧
          iterTraj step x₀ t₂ ≠ iterTraj step x₀ t₁) ∧
        (∀ E_barrier, E x₀ < E_barrier → ∀ t, E (iterTraj step x₀ t) < E_barrier) ∧
        (∀ (E_barrier : ℝ) (B : Set X) (x_star : X),
          B ⊆ sublevelSet S E E_barrier →
          (∀ x ∈ B, step x ∈ B) →
          x_star ∈ B → step x_star = x_star →
          (∀ x ∈ B, step x = x → x = x_star) →
          x₀ ∈ B →
          (∀ t, iterTraj step x₀ t ∈ B) ∧
          (∀ t, E (iterTraj step x₀ t) < E_barrier) ∧
          (∀ t, iterTraj step x_star t = x_star ∧ iterTraj step x_star t ∈ B) ∧
          (∀ B_target : Set X, Disjoint B B_target → ∀ t, iterTraj step x₀ t ∉ B_target) ∧
          (∀ t₁ t₂, t₁ < t₂ → iterTraj step x₀ t₂ = iterTraj step x₀ t₁ →
            iterTraj step x₀ t₁ = x_star) ∧
          (∀ t, iterTraj step x₀ t ≠ x_star →
            E (iterTraj step x₀ (t + 1)) < E (iterTraj step x₀ t)))) ∧
    -- (a2) Continuous autonomous gradient-flow ceiling & Kuramoto / MotherPrimitive U(1) weld
    ((∀ {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
        (H : F → ℝ) (φ g : ℝ → F),
        (∀ t, HasGradientAt H (g t) (φ t)) →
        (∀ t, HasDerivAt φ (-g t) t) →
        (∀ t, HasDerivAt (fun s => H (φ s)) (-‖g t‖ ^ 2) t) ∧
        (∀ t₁ t₂, t₁ ≤ t₂ → H (φ t₂) ≤ H (φ t₁)) ∧
        (∀ t, 0 ≤ t → H (φ t) ≤ H (φ 0)) ∧
        (∀ E_barrier, H (φ 0) < E_barrier → ∀ t, 0 ≤ t → H (φ t) < E_barrier) ∧
        (∀ t₁ t₂, t₁ ≤ t₂ → φ t₂ = φ t₁ → ∀ s ∈ Set.Icc t₁ t₂, φ s = φ t₁) ∧
        (¬ ∃ t₁ t₂ t₃ : ℝ, t₁ < t₂ ∧ t₂ < t₃ ∧ φ t₁ = φ t₃ ∧ φ t₂ ≠ φ t₁)) ∧
     (∀ {n : ℕ} (K : Coupling (Fin n)) (φ : ℝ → EuclideanSpace ℝ (Fin n)),
        (∀ t, HasDerivAt φ (-(kuramotoGrad (Spine.Kr K) (φ t))) t) →
        (∀ t, motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t))
          = kuramotoEnergy (Spine.Kr K) (φ t)) ∧
        (∀ t, HasDerivAt (fun s => motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ s)))
          (-‖kuramotoGrad (Spine.Kr K) (φ t)‖ ^ 2) t) ∧
        (∀ t₁ t₂, t₁ ≤ t₂ →
          motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t₂))
            ≤ motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t₁))) ∧
        (∀ E_barrier, motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ 0)) < E_barrier →
          ∀ t, 0 ≤ t → motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t)) < E_barrier) ∧
        (∀ t₁ t₂, t₁ ≤ t₂ → φ t₂ = φ t₁ → ∀ s ∈ Set.Icc t₁ t₂, φ s = φ t₁) ∧
        (¬ ∃ t₁ t₂ t₃ : ℝ, t₁ < t₂ ∧ t₂ < t₃ ∧ φ t₁ = φ t₃ ∧ φ t₂ ≠ φ t₁))) ∧
    -- (a3) Discrete sphereRetraction / loheRHS double-well lock, exact identities, & h ≤ 2 sharpness
    ((∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
        (u x : E) (h : ℝ), ‖u‖ = 1 → ‖x‖ = 1 →
        let c := inner ℝ u x
        inner ℝ (nematicBodyField u x) x = 0 ∧
        ‖bodyRetractionStep u h x‖ = 1 ∧
        inner ℝ u (bodyRetractionStep u h x)
          = c * (1 + h * (1 - c ^ 2)) / Real.sqrt (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)) ∧
        nematicEnergy u (bodyRetractionStep u h x) - nematicEnergy u x
          = -((1 / 2 : ℝ) * c ^ 2 * h * (1 - c ^ 2) * (2 + h * (1 - 2 * c ^ 2)) /
              (1 + h ^ 2 * c ^ 2 * (1 - c ^ 2)))) ∧
     (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
        (u : E) (h : ℝ), ‖u‖ = 1 → 0 < h → h ≤ 2 →
        IsStrictLyapunovOn (unitSphereSet E) (nematicEnergy u) (bodyRetractionStep u h) ∧
        posBasin u ⊆ sublevelSet (unitSphereSet E) (nematicEnergy u) 0 ∧
        negBasin u ⊆ sublevelSet (unitSphereSet E) (nematicEnergy u) 0 ∧
        Disjoint (posBasin u) (negBasin u) ∧
        (∀ x ∈ unitSphereSet E, inner ℝ u x = 0 → nematicEnergy u x = 0) ∧
        (∀ x ∈ posBasin u, bodyRetractionStep u h x ∈ posBasin u) ∧
        (∀ x ∈ negBasin u, bodyRetractionStep u h x ∈ negBasin u) ∧
        (u ∈ posBasin u ∧ bodyRetractionStep u h u = u ∧
          ∀ x ∈ posBasin u, bodyRetractionStep u h x = x → x = u) ∧
        ((-u) ∈ negBasin u ∧ bodyRetractionStep u h (-u) = -u ∧
          ∀ x ∈ negBasin u, bodyRetractionStep u h x = x → x = -u) ∧
        (∀ x₀ ∈ posBasin u, ∀ t,
          iterTraj (bodyRetractionStep u h) x₀ t ∈ posBasin u ∧
          iterTraj (bodyRetractionStep u h) x₀ t ∉ negBasin u ∧
          nematicEnergy u (iterTraj (bodyRetractionStep u h) x₀ t) < 0)) ∧
     (∀ h : ℝ, 2 < h →
        (∃ x ∈ unitSphereSet ℍ,
          nematicEnergy (1 : ℍ) x < nematicEnergy (1 : ℍ) (bodyRetractionStep (1 : ℍ) h x)) ∧
        ¬ IsStrictLyapunovOn (unitSphereSet ℍ) (nematicEnergy (1 : ℍ)) (bodyRetractionStep (1 : ℍ) h)) ∧
     (∀ {D : ℕ} (u x : EuclideanSpace ℝ (Fin D)),
        nematicEnergy u x =
          (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (Matrix.vecMulVec u.ofLp u.ofLp))
            ![embedRectToComplex (colVec x.ofLp), embedRectToComplex (colVec x.ofLp)]) ∧
     (∀ (u q : ℍ), ‖q‖ = 1 →
        HasGradientAt (nematicEnergy u) (-(inner ℝ u q) • u) q ∧
        InnerProductSpace.IsConstrainedGradientFor (nematicEnergy u) q
          (InnerProductSpace.projTangent q (-(inner ℝ u q) • u)) ∧
        (∀ t, InnerProductSpace.IsConstrainedGradientFor (nematicEnergy u) q t →
          -t = loheRHS q (-(inner ℝ u q) • u) ∧
          -t = nematicBodyField u q))) ∧
    -- (b1) Escape from dissipative basin lock via explicit SO(D) & non-abelian SU(2) isometric transport + C0 settle
    ((∀ {D : ℕ} (hD : 2 ≤ D) (h : ℝ), 0 < h → h ≤ 2 →
        let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
        let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
        let x₀ : EuclideanSpace ℝ (Fin D) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
        let R₁ : Matrix (Fin D) (Fin D) ℝ := planarRot01Mat D (4 / 5) (3 / 5)
        let R₂ : Matrix (Fin D) (Fin D) ℝ := planarRot01Mat D (3 / 5) (4 / 5)
        let hs : ℕ → ℝ := fun t => if t = 2 then h else 0
        let Fs : ℕ → EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D) := fun _ => nematicBodyField e0
        let Us : ℕ → (EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)) := fun t =>
          if t = 0 then planarRot01Isom hD (4 / 5) (3 / 5) (by norm_num)
          else if t = 1 then planarRot01Isom hD (3 / 5) (4 / 5) (by norm_num)
          else LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))
        let tr := clockSwitchedTraj hs Fs Us x₀
        x₀ ∈ posBasin e0 ∧
        nematicEnergy e0 x₀ = -(9 / 50 : ℝ) ∧
        (∀ t, iterTraj (bodyRetractionStep e0 h) x₀ t ∈ posBasin e0 ∧
          iterTraj (bodyRetractionStep e0 h) x₀ t ∉ negBasin e0 ∧
          nematicEnergy e0 (iterTraj (bodyRetractionStep e0 h) x₀ t) ≤ -(9 / 50 : ℝ)) ∧
        IsOrthogonal R₁ ∧ R₁.det = 1 ∧
        IsOrthogonal R₂ ∧ R₂.det = 1 ∧
        (∀ t, ‖tr t‖ = 1) ∧
        tr 0 = x₀ ∧
        tr 1 = e1 ∧ nematicEnergy e0 (tr 1) = 0 ∧ nematicEnergy e0 x₀ < nematicEnergy e0 (tr 1) ∧
        tr 2 ∈ negBasin e0 ∧ nematicEnergy e0 (tr 2) = -(8 / 25 : ℝ) ∧
        tr 3 = bodyRetractionStep e0 h (tr 2) ∧
        tr 3 ∈ negBasin e0 ∧ nematicEnergy e0 (tr 3) < nematicEnergy e0 (tr 2)) ∧
     (∀ (h : ℝ), 0 < h → h ≤ 2 →
        let q₀ : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
        let hs : ℕ → ℝ := fun t => if t = 2 then h else 0
        let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField (1 : ℍ)
        let Us : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
          if t = 0 then quatLeftIsom su2EscG1 norm_su2EscG1
          else if t = 1 then quatLeftIsom su2EscG2 norm_su2EscG2
          else LinearIsometryEquiv.refl ℝ ℍ
        let tr := clockSwitchedTraj hs Fs Us q₀
        q₀ ∈ posBasin (1 : ℍ) ∧
        nematicEnergy (1 : ℍ) q₀ = -(9 / 50 : ℝ) ∧
        (∀ t, iterTraj (bodyRetractionStep (1 : ℍ) h) q₀ t ∈ posBasin (1 : ℍ) ∧
          iterTraj (bodyRetractionStep (1 : ℍ) h) q₀ t ∉ negBasin (1 : ℍ)) ∧
        su2EscG1 * su2EscG2 ≠ su2EscG2 * su2EscG1 ∧
        (∀ t, ‖tr t‖ = 1) ∧
        tr 0 = q₀ ∧
        tr 1 = SpineSU2.qI ∧ nematicEnergy (1 : ℍ) (tr 1) = 0 ∧
        nematicEnergy (1 : ℍ) q₀ < nematicEnergy (1 : ℍ) (tr 1) ∧
        tr 2 = ⟨-(4 / 5), 0, 0, -(3 / 5)⟩ ∧ (tr 2).imK = -(3 / 5 : ℝ) ∧
        tr 2 ∈ negBasin (1 : ℍ) ∧ nematicEnergy (1 : ℍ) (tr 2) = -(8 / 25 : ℝ) ∧
        tr 3 = bodyRetractionStep (1 : ℍ) h (tr 2) ∧
        tr 3 ∈ negBasin (1 : ℍ) ∧ nematicEnergy (1 : ℍ) (tr 3) < nematicEnergy (1 : ℍ) (tr 2))) ∧
    -- (b2) Strict-Lyapunov 2-cycle impossibility vs. explicit alternating C0 ↔ C2 orbits & 3-slot operator composition
    ((∀ {X : Type*} (S : Set X) (A B : X), A ∈ S → B ∈ S → A ≠ B →
        ¬ ∃ (E : X → ℝ) (step : X → X), IsStrictLyapunovOn S E step ∧ step A = B ∧ step B = A) ∧
     (∀ (u A : ℍ) (h : ℝ), ‖u‖ = 1 → (hA : ‖A‖ = 1) →
        0 < |inner ℝ u A| → |inner ℝ u A| < 1 → 0 < h → h ≤ 2 →
        let B := bodyRetractionStep u h A
        let g_reset := A * star B
        let hs : ℕ → ℝ := fun t => if t % 2 = 0 then h else 0
        let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField u
        let Us : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
          if t % 2 = 0 then LinearIsometryEquiv.refl ℝ ℍ
          else quatLeftIsom g_reset (norm_quat_reset u h hA)
        let tr := clockSwitchedTraj hs Fs Us A
        ‖B‖ = 1 ∧ ‖g_reset‖ = 1 ∧ B ≠ A ∧ nematicEnergy u B < nematicEnergy u A ∧
        (∀ t, ‖tr t‖ = 1) ∧
        (∀ k : ℕ, tr (2 * k) = A ∧ tr (2 * k + 1) = B ∧
          tr (2 * k + 1) = bodyRetractionStep u h (tr (2 * k)) ∧
          tr (2 * (k + 1)) = quatLeftIsom g_reset (norm_quat_reset u h hA) (tr (2 * k + 1))) ∧
        tr 0 = A ∧ tr 1 = B ∧ tr 2 = A) ∧
     (∀ {D : ℕ} (hD : 2 ≤ D) (c₀ s₀ h : ℝ) (hcs₀ : c₀ ^ 2 + s₀ ^ 2 = 1),
        0 < |c₀| → |c₀| < 1 → 0 < h → h ≤ 2 →
        let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
        let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
        let A : EuclideanSpace ℝ (Fin D) := c₀ • e0 + s₀ • e1
        let B := bodyRetractionStep e0 h A
        let R_reset : Matrix (Fin D) (Fin D) ℝ :=
          planarRot01Mat D (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)
        let U_reset := planarRot01Isom hD (planarResetCos c₀ s₀ h) (planarResetSin c₀ s₀ h)
          (planarReset_sq_add_sq hcs₀ h)
        let hs : ℕ → ℝ := fun t => if t % 2 = 0 then h else 0
        let Fs : ℕ → EuclideanSpace ℝ (Fin D) → EuclideanSpace ℝ (Fin D) := fun _ => nematicBodyField e0
        let Us : ℕ → (EuclideanSpace ℝ (Fin D) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin D)) := fun t =>
          if t % 2 = 0 then LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin D))
          else U_reset
        let tr := clockSwitchedTraj hs Fs Us A
        ‖A‖ = 1 ∧ ‖B‖ = 1 ∧ B ≠ A ∧ nematicEnergy e0 B < nematicEnergy e0 A ∧
        IsOrthogonal R_reset ∧ R_reset.det = 1 ∧
        (∀ t, ‖tr t‖ = 1) ∧
        (∀ k : ℕ, tr (2 * k) = A ∧ tr (2 * k + 1) = B ∧
          tr (2 * k + 1) = bodyRetractionStep e0 h (tr (2 * k)) ∧
          tr (2 * (k + 1)) = U_reset (tr (2 * k + 1))) ∧
        tr 0 = A ∧ tr 1 = B ∧ tr 2 = A) ∧
     (∀ {D : ℕ} (hD : 3 ≤ D) (h : ℝ), 0 < h → h ≤ 2 →
        let e0 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
        let e1 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
        let e2 : EuclideanSpace ℝ (Fin D) := EuclideanSpace.single ⟨2, by omega⟩ (1 : ℝ)
        let x₀ : EuclideanSpace ℝ (Fin D) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
        IsOrthogonal (gaugeRot01 D) ∧ (gaugeRot01 D).det = 1 ∧
        IsOrthogonal (gaugeRot12 D) ∧ (gaugeRot12 D).det = 1 ∧
        (∀ (band : ℕ → Fin 3) (y₀ : EuclideanSpace ℝ (Fin D)), ‖y₀‖ = 1 →
          ∀ t, ‖threeBandTraj hD e0 h band y₀ t‖ = 1) ∧
        (let band_fm : ℕ → Fin 3 := fun t => if t = 0 then 0 else if t = 1 then 1 else 2
         let band_mf : ℕ → Fin 3 := fun t => if t = 0 then 1 else if t = 1 then 0 else 2
         threeBandTraj hD e0 h band_fm e0 0 = e0 ∧
         threeBandTraj hD e0 h band_fm e0 1 = e1 ∧
         threeBandTraj hD e0 h band_fm e0 2 = e2 ∧
         threeBandTraj hD e0 h band_mf e0 2 = e1 ∧
         threeBandTraj hD e0 h band_fm e0 2 ≠ threeBandTraj hD e0 h band_mf e0 2 ∧
         dist (threeBandTraj hD e0 h band_fm e0 2) (threeBandTraj hD e0 h band_mf e0 2)
           = Real.sqrt 2) ∧
        (let band_3 : ℕ → Fin 3 := fun t => if t = 0 then 2 else if t = 1 then 0 else if t = 2 then 1 else 2
         let tr := threeBandTraj hD e0 h band_3 x₀
         tr 0 = x₀ ∧ x₀ ∈ posBasin e0 ∧
         tr 1 = bodyRetractionStep e0 h x₀ ∧ tr 1 ≠ x₀ ∧ tr 1 ∈ posBasin e0 ∧
         nematicEnergy e0 (tr 1) < nematicEnergy e0 x₀ ∧
         tr 2 ≠ tr 1 ∧ tr 2 ∈ negBasin e0 ∧
         tr 3 ≠ tr 2 ∧ tr 3 ∈ negBasin e0 ∧ 0 < inner ℝ e2 (tr 3) ∧
         tr 4 = bodyRetractionStep e0 h (tr 3) ∧ tr 4 ≠ tr 3 ∧ tr 4 ∈ negBasin e0 ∧
         nematicEnergy e0 (tr 4) < nematicEnergy e0 (tr 3) ∧ nematicEnergy e0 (tr 3) < 0))) ∧
    -- (b3) L-layer compositional unrolling, fixed-isometry discrete stability, & true continuous-depth O(1/N) ODE limit
    ((∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
        (h : ℕ → ℝ) (F : ℕ → E → E) (U : ℕ → (E ≃ₗᵢ[ℝ] E)) (x₀ : E),
        (∀ L : ℕ, clockSwitchedTraj h F U x₀ L
          = layerCompose L (fun ℓ x => U ℓ (sphereRetraction x (h ℓ • F ℓ x))) x₀) ∧
        (‖x₀‖ = 1 → (∀ ℓ x, inner ℝ x x = 1 → inner ℝ (F ℓ x) x = 0) →
          ∀ t, ‖clockSwitchedTraj h F U x₀ t‖ = 1) ∧
        (∀ (L_lip : ℝ) (ℓ : ℕ) (x z : E),
          ‖x‖ = 1 → ‖z‖ = 1 →
          inner ℝ (F ℓ x) x = 0 → inner ℝ (F ℓ z) z = 0 →
          0 ≤ h ℓ → ‖F ℓ x - F ℓ z‖ ≤ L_lip * ‖x - z‖ →
          dist (clockSwitchedStep h F U ℓ x) (clockSwitchedStep h F U ℓ z) ≤
            (1 + h ℓ * L_lip) * dist x z)) ∧
     (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
        (F : ℕ → ℕ → E → E) (U : ℕ → ℕ → (E ≃ₗᵢ[ℝ] E))
        (reference : ℕ → ℕ → E) (L_lip τ : ℝ),
        0 ≤ L_lip → 0 ≤ τ →
        (∀ N n, ‖reference N n‖ = 1) →
        (∀ N n x, inner ℝ x x = 1 → inner ℝ (F N n x) x = 0) →
        (∀ (N : ℕ), 1 ≤ N → ∀ n x z, ‖x‖ = 1 → ‖z‖ = 1 →
          ‖F N n x - F N n z‖ ≤ L_lip * ‖x - z‖) →
        (∀ (N : ℕ), 1 ≤ N → ∀ n,
          dist (clockSwitchedStep (fun _ => 1 / (N : ℝ)) (F N) (U N) n (reference N n))
            (reference N (n + 1)) ≤ τ * (1 / (N : ℝ)) ^ 2) →
        let approx : ℕ → ℕ → E := fun N =>
          clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (F N) (U N) (reference N 0)
        (∀ N : ℕ, 1 ≤ N → dist (approx N N) (reference N N) ≤ (τ * Real.exp L_lip) / (N : ℝ)) ∧
        Tendsto (fun N => dist (approx N N) (reference N N)) atTop (nhds 0)) ∧
     (∀ {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
        (field : ℝ → E → E) (curve : ℝ → E) (L_lip M_bound K_var : ℝ),
        0 ≤ L_lip → 0 ≤ M_bound → 0 ≤ K_var →
        (∀ t : ℝ, ‖curve t‖ = 1) →
        (∀ t : ℝ, ∀ x : E, inner ℝ x x = 1 → inner ℝ (field t x) x = 0) →
        (∀ t : ℝ, ∀ x z : E, ‖x‖ = 1 → ‖z‖ = 1 → ‖field t x - field t z‖ ≤ L_lip * ‖x - z‖) →
        (∀ t : ℝ, ‖field t (curve t)‖ ≤ M_bound) →
        (∀ t h : ℝ, 0 ≤ h →
          IntervalIntegrable (fun s => field s (curve s)) MeasureTheory.volume t (t + h)) →
        (∀ t h : ℝ, 0 ≤ h →
          curve (t + h) = curve t + ∫ s in t..t + h, field s (curve s)) →
        (∀ t h : ℝ, 0 ≤ h → ∀ s ∈ Set.Ioc t (t + h),
          ‖field s (curve s) - field t (curve t)‖ ≤ K_var * (s - t)) →
        let approx : ℕ → ℕ → E := fun N =>
          clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (fun n => field ((n : ℝ) / (N : ℝ)))
            (fun _ => LinearIsometryEquiv.refl ℝ E) (curve 0)
        let τ : ℝ := (1 / 2 : ℝ) * M_bound ^ 2 + K_var / 2
        (∀ N : ℕ, 1 ≤ N → dist (approx N N) (curve 1) ≤ (τ * Real.exp L_lip) / (N : ℝ)) ∧
        Tendsto (fun N => dist (approx N N) (curve 1)) atTop (nhds 0))) := by
  refine ⟨fun S E step hL x₀ hx₀ => thm1_part_a1 S E step hL x₀ hx₀,
    ⟨fun H φ g hH hφ => continuous_gradientFlow_ceiling hH hφ, ?_⟩,
    ⟨fun u x h hu hx => thm1_part_a3_identities u x h hu hx,
      fun u h hu hh0 hh2 => thm1_part_a3a u h hu hh0 hh2,
      fun h hh2 => thm1_part_a3_sharp h hh2, ?_, ?_⟩,
    ⟨fun hD h hh0 hh2 => thm1_part_b1a hD h hh0 hh2, fun h hh0 hh2 => thm1_part_b1b h hh0 hh2⟩,
    ⟨?_, fun u A h hu hA hc0 hc1 hh0 hh2 => thm1_part_b2b u A h hu hA hc0 hc1 hh0 hh2,
      fun hD c₀ s₀ h hcs₀ hc0 hc1 hh0 hh2 => thm1_part_b2c hD c₀ s₀ h hcs₀ hc0 hc1 hh0 hh2,
      fun hD h hh0 hh2 => thm1_part_b2d hD h hh0 hh2⟩,
    ⟨?_, ?_, fun field curve L_lip M_bound K_var hL hM hK hunit htan hLip hbound hint hexact hvar =>
      thm1_part_b3c field curve L_lip M_bound K_var hL hM hK hunit htan hLip hbound hint hexact hvar⟩⟩
  · -- (a2b) MotherPrimitive U(1)/Kuramoto continuous gradient-flow weld
    intro n K φ hφ
    have hmeq : ∀ t, motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t))
        = kuramotoEnergy (Spine.Kr K) (φ t) :=
      fun t => motherEnergy_u1_eq_kuramoto (Spine.Kr K) (φ t)
    have hceil := continuous_gradientFlow_ceiling
      (fun t => kuramoto_hasGradientAt (Spine.Kr K) (φ t)) hφ
    refine ⟨hmeq, ?_, ?_, ?_, hceil.2.2.2.2.1, hceil.2.2.2.2.2⟩
    · intro t
      have hfun : (fun s => motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ s)))
          = fun s => kuramotoEnergy (Spine.Kr K) (φ s) := funext hmeq
      rw [hfun]; exact hceil.1 t
    · intro t₁ t₂ hle
      rw [hmeq t₁, hmeq t₂]; exact hceil.2.1 t₁ t₂ hle
    · intro E_bar hlt t ht
      rw [hmeq 0] at hlt
      rw [hmeq t]
      exact hceil.2.2.2.1 E_bar hlt t ht
  · -- (a3b) Arbitrary-D MotherPrimitive.motherEnergy rooting
    intro D u x
    rw [motherEnergy_colVec_eq x.ofLp x.ofLp (Matrix.vecMulVec u.ofLp u.ofLp),
      dotProduct_vecMulVec_self, ← euclideanSpace_inner_eq_dot]
    unfold nematicEnergy; ring
  · -- (a3c) SU(2) ≅ S³ loheRHS constrained-gradient rooting
    intro u q hq
    have hgrad := nematicEnergy_hasGradientAt u q
    have hcg := InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere hq hgrad
    refine ⟨hgrad, hcg, fun t ht => ?_⟩
    have hproj_eq : t = InnerProductSpace.projTangent q (-(inner ℝ u q) • u) :=
      isConstrainedGradientFor_unique ht hcg
    rw [hproj_eq, ← tangentProj_eq_projTangent]
    have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq]; norm_num
    have hlohe : -tangentProj q (-(inner ℝ u q) • u) = loheRHS q (-(inner ℝ u q) • u) :=
      (loheRHS_eq_neg_tangentProj hqq).symm
    exact ⟨hlohe, hlohe.trans (nematicBodyField_quat_eq_loheRHS u q hq).symm⟩
  · -- (b2a) Unconditional impossibility of 2-cycle for ANY strict Lyapunov flow
    intro X S A B hA hB hne
    rintro ⟨E, step, hL, hAB, hBA⟩
    have h1 : E B < E A := by rw [← hAB]; exact (hL A hA).2.2 (by rw [hAB]; exact hne.symm)
    have h2 : E A < E B := by rw [← hBA]; exact (hL B hB).2.2 (by rw [hBA]; exact hne)
    linarith
  · -- (b3a) Exact L-layer unrolling, sphere invariance, & one-step Lipschitz stability
    intro E _ _ h F U x₀
    exact ⟨fun L => clockSwitchedTraj_eq_layerCompose h F U x₀ L,
      fun hx₀ hF => norm_clockSwitchedTraj h F U hx₀ hF,
      fun L_lip ℓ x z hx hz hFx hFz hh hLip =>
        dist_clockSwitchedStep_le h F U L_lip ℓ hx hz hFx hFz hh hLip⟩
  · -- (b3b) Conditional quantitative O(1/N) & continuous-depth limit weld via LoheContinuousDepthLimit
    intro E _ _ F U reference L_lip τ hL hτ href_unit hFtan hFlip hlocal
    dsimp only
    let step : ℕ → ℕ → E → E := fun N => clockSwitchedStep (fun _ => 1 / (N : ℝ)) (F N) (U N)
    let approx : ℕ → ℕ → E := fun N => clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (F N) (U N) (reference N 0)
    have happrox_unit : ∀ N n, ‖approx N n‖ = 1 := fun N n =>
      norm_clockSwitchedTraj _ (F N) (U N) (href_unit N 0) (hFtan N) n
    have hstable : ∀ N, 1 ≤ N → ∀ n,
        dist (step N n (approx N n)) (step N n (reference N n)) ≤
          (1 + (1 / (N : ℝ)) * L_lip) * dist (approx N n) (reference N n) := by
      intro N hN n
      have h1a : inner ℝ (approx N n) (approx N n) = 1 := by
        rw [real_inner_self_eq_norm_sq, happrox_unit N n]; norm_num
      have h1r : inner ℝ (reference N n) (reference N n) = 1 := by
        rw [real_inner_self_eq_norm_sq, href_unit N n]; norm_num
      exact dist_clockSwitchedStep_le (fun _ => 1 / (N : ℝ)) (F N) (U N) L_lip n
        (happrox_unit N n) (href_unit N n) (hFtan N n _ h1a) (hFtan N n _ h1r)
        (by positivity) (hFlip N hN n _ _ (happrox_unit N n) (href_unit N n))
    refine ⟨fun N hN => ?_, nonautonomous_residualDepth_terminalDist_tendsto_zero step approx
      reference L_lip τ (fun _ => rfl) (fun _ _ => rfl) hstable hlocal hL hτ⟩
    exact endpointError_le_inv_depth (fun n => dist (approx N n) (reference N n)) L_lip τ N
      (by simp [approx, clockSwitchedTraj])
      (fun n => nonautonomous_oneStepError_le (step N) (approx N) (reference N)
        (1 / (N : ℝ)) L_lip τ n rfl (hstable N hN n) (hlocal N hN n))
      hN hL hτ

end AutonomousVsMultiband

/-! ============================================================================
    SECTION 2 — THEOREM 2: ITERATIVE FOLDCORE OSCILLATOR SETTLING TIME,
    ADAPTIVE `Θ(1 / Δ)` THINKING HORIZON, & OUTER-SLOT CONSERVATION
    (`MotherPrimitive`, `NormalizedResidualRetraction`, `CoherenceCapitalPlatonicLohe`,
    `CertifiedCoherenceGrowth`, `FoldCoreGaugeCapitalBridge`,
    `ContinuousCurveFiberSymbolicTransport`)
    ============================================================================ -/

section IterativeFoldCoreSettling

/-- Strictly positive finite probability distribution on `Fin m`. -/
def IsPosProb {m : ℕ} (p : Fin m → ℝ) : Prop :=
  (∀ j : Fin m, 0 < p j) ∧ (∑ j : Fin m, p j) = 1

/-- `MotherPrimitive` bond energy between inner query `q_in` and candidate trajectory `c_j`
on `procrustesBondCoupling : Coupling (Fin 2)` with untwisted connection `1`.
Equals `-dotProduct q_in c_j` unconditionally. -/
noncomputable def candidateBondEnergy {D_in : ℕ} (q_in c_j : Fin D_in → ℝ) : ℝ :=
  motherEnergy (Spine.Kr procrustesBondCoupling)
    (procrustesConn (N := 1) (1 : Matrix (Fin D_in) (Fin D_in) ℝ))
    ![embedRectToComplex (colVec q_in), embedRectToComplex (colVec c_j)]

/-- Candidate resonance drive `s_j := -candidateBondEnergy q_in (cand j) = ⟪q_in, cand j⟫`. -/
noncomputable def candidateDrive {m D_in : ℕ} (q_in : Fin D_in → ℝ)
    (cand : Fin m → Fin D_in → ℝ) (j : Fin m) : ℝ :=
  -candidateBondEnergy q_in (cand j)

/-- Unique top-drive winner `w` and runner-up `r` separated by exact spectral gap `Δ > 0`. -/
def HasSpectralGap {m : ℕ} (s : Fin m → ℝ) (w r : Fin m) (Δ : ℝ) : Prop :=
  w ≠ r ∧ 0 < Δ ∧ s w - s r = Δ ∧ ∀ k : Fin m, k ≠ w → s k ≤ s r

/-- Initial unit-sphere oscillator amplitude vector `a_j(0) = √(p₀ j)` on `S_+^{m-1}`. -/
noncomputable def oscAmpInit {m : ℕ} (p₀ : Fin m → ℝ) : EuclideanSpace ℝ (Fin m) :=
  WithLp.toLp 2 (fun j => Real.sqrt (p₀ j))

/-- One-tick exponential drive increment `(exp(η s_j / 2) - 1) * a_j` in `EuclideanSpace ℝ (Fin m)`. -/
noncomputable def oscDriveIncrement {m : ℕ} (η : ℝ) (s : Fin m → ℝ)
    (a : EuclideanSpace ℝ (Fin m)) : EuclideanSpace ℝ (Fin m) :=
  WithLp.toLp 2 (fun j => (Real.exp (η * s j / 2) - 1) * a j)

/-- One thinking tick of the **Compete → Retract** oscillator loop via
`NormalizedResidualRetraction.sphereRetraction`. -/
noncomputable def oscRetractStep {m : ℕ} (η : ℝ) (s : Fin m → ℝ)
    (a : EuclideanSpace ℝ (Fin m)) : EuclideanSpace ℝ (Fin m) :=
  sphereRetraction a (oscDriveIncrement η s a)

/-- Iterated unit-sphere oscillator amplitude trajectory `a(t) ∈ S_+^{m-1}` across thinking ticks `t`. -/
noncomputable def oscAmpTraj {m : ℕ} (p₀ : Fin m → ℝ) (η : ℝ) (s : Fin m → ℝ) :
    ℕ → EuclideanSpace ℝ (Fin m)
  | 0 => oscAmpInit p₀
  | t + 1 => oscRetractStep η s (oscAmpTraj p₀ η s t)

/-- Induced oscillator power / competition probability `p_j(t) := a_j(t)^2`. -/
noncomputable def oscProbTraj {m : ℕ} (p₀ : Fin m → ℝ) (η : ℝ) (s : Fin m → ℝ)
    (t : ℕ) (j : Fin m) : ℝ :=
  (oscAmpTraj p₀ η s t j) ^ 2

/-- Cumulative Boltzmann partition function `Z_t = ∑_k p₀ k * exp(t η s_k)`. -/
noncomputable def oscPartition {m : ℕ} (p₀ : Fin m → ℝ) (η : ℝ) (s : Fin m → ℝ) (t : ℕ) : ℝ :=
  ∑ k : Fin m, p₀ k * Real.exp ((t : ℝ) * η * s k)

/-- Continuous-time Boltzmann partition function `Z(τ) = ∑_k p₀ k * exp(2 τ s_k)`. -/
noncomputable def oscContPartition {m : ℕ} (p₀ s : Fin m → ℝ) (τ : ℝ) : ℝ :=
  ∑ k : Fin m, p₀ k * Real.exp (2 * τ * s k)

/-- Continuous-time normalized amplitude curve `a_j(τ) = √(p₀ j) * exp(τ s_j) / √(Z(τ))`
on the positive orthant of the unit sphere `S_+^{m-1}`. -/
noncomputable def oscContAmp {m : ℕ} (p₀ s : Fin m → ℝ) (τ : ℝ) : EuclideanSpace ℝ (Fin m) :=
  WithLp.toLp 2 (fun j => Real.sqrt (p₀ j) * Real.exp (τ * s j) / Real.sqrt (oscContPartition p₀ s τ))

/-- Diagonal spectral drive operator `(diag(s) · a)_j = s_j * a_j` on `EuclideanSpace ℝ (Fin m)`. -/
noncomputable def diagDriveVec {m : ℕ} (s : Fin m → ℝ)
    (a : EuclideanSpace ℝ (Fin m)) : EuclideanSpace ℝ (Fin m) :=
  WithLp.toLp 2 (fun j => s j * a j)

/-- Quadratic drive potential `Φ_s(a) = (1/2) ⟪diag(s) · a, a⟫` on `EuclideanSpace ℝ (Fin m)`. -/
noncomputable def diagDrivePotential {m : ℕ} (s : Fin m → ℝ)
    (a : EuclideanSpace ℝ (Fin m)) : ℝ :=
  (1 / 2 : ℝ) * inner ℝ (diagDriveVec s a) a

/-- Isometric coordinate identification `EuclideanSpace ℝ (Fin 4) → ℍ` (`S³ ⊂ ℍ ≅ SU(2)`). -/
def fin4ToQuat (a : EuclideanSpace ℝ (Fin 4)) : ℍ :=
  ⟨a 0, a 1, a 2, a 3⟩

/-- Continuous-time `m = 4` normalized amplitude curve lifted to `S³ ⊂ ℍ ≅ SU(2)`. -/
noncomputable def oscContQuat (p₀ s : Fin 4 → ℝ) (τ : ℝ) : ℍ :=
  fin4ToQuat (oscContAmp p₀ s τ)

/-- Diagonal spectral drive operator on `ℍ ≅ ℝ⁴`:
`(diag(s) · q) = ⟨s₀ q.re, s₁ q.imI, s₂ q.imJ, s₃ q.imK⟩`. -/
def diagDriveQuat (s : Fin 4 → ℝ) (q : ℍ) : ℍ :=
  ⟨s 0 * q.re, s 1 * q.imI, s 2 * q.imJ, s 3 * q.imK⟩

/-- Expected `MotherPrimitive` candidate energy `Ē(p) = ∑_j p_j * candidateBondEnergy q_in (cand j)`. -/
noncomputable def meanCandidateEnergy {m D_in : ℕ} (q_in : Fin D_in → ℝ)
    (cand : Fin m → Fin D_in → ℝ) (p : Fin m → ℝ) : ℝ :=
  ∑ j : Fin m, p j * candidateBondEnergy q_in (cand j)

/-- Thinking-loop Coherence Capital via `CoherenceCapitalLohe.energyReserveCapital`:
`C(p) = capital (E_ceil - Ē(p)) ρ`. -/
noncomputable def thinkingCoherenceCapital {m D_in : ℕ} (q_in : Fin D_in → ℝ)
    (cand : Fin m → Fin D_in → ℝ) (E_ceil ρ : ℝ) (p : Fin m → ℝ) : ℝ :=
  energyReserveCapital (meanCandidateEnergy q_in cand) E_ceil ρ p

/-- Exact continuous upper settling-time threshold `log(((1 - p₀ w)/p₀ w) * ((1 - ε)/ε)) / (η Δ)`. -/
noncomputable def settleTimeUpperReal {m : ℕ} (p₀ : Fin m → ℝ) (w : Fin m) (η Δ ε : ℝ) : ℝ :=
  Real.log (((1 - p₀ w) / p₀ w) * ((1 - ε) / ε)) / (η * Δ)

/-- Exact continuous lower settling-time threshold `log((p₀ r/p₀ w) * ((1 - ε)/ε)) / (η Δ)`. -/
noncomputable def settleTimeLowerReal {m : ℕ} (p₀ : Fin m → ℝ) (w r : Fin m) (η Δ ε : ℝ) : ℝ :=
  Real.log ((p₀ r / p₀ w) * ((1 - ε) / ε)) / (η * Δ)

/-- Minimal discrete thinking tick `T_settle : ℕ` at which winner confidence reaches `1 - ε`. -/
noncomputable def settlingTime {m : ℕ} (p₀ : Fin m → ℝ) (η : ℝ) (s : Fin m → ℝ)
    (w : Fin m) (ε : ℝ) : ℕ :=
  open Classical in
  if h : ∃ T : ℕ, 1 - ε ≤ oscProbTraj p₀ η s T w then Nat.find h else 0

/-- Canonical `D_in = 1` candidate family realizing exact uniform spectral gap `Δ` between winner
`w` and every competitor `k ≠ w` against unit query `![1]`. -/
def gapFamilyCand {m : ℕ} (w : Fin m) (Δ : ℝ) (j : Fin m) : Fin 1 → ℝ :=
  ![if j = w then Δ else 0]

/-- Block-diagonal lift of an inner-slot `GaugeFoldState D_in` into `GaugeFoldState (D_out + D_in)`
fixing `outerSlot` identically via `ContinuousCurveFiberSymbolicTransport.innerSlotLift`. -/
def innerFoldLift {D_out D_in : ℕ} (g_in : GaugeFoldState D_in) :
    GaugeFoldState (D_out + D_in) :=
  ⟨innerSlotLift g_in.R, concatVec (0 : Fin D_out → ℝ) g_in.z⟩

/-- Exact diagonal positive rescaling matrix `M_settle(t)` executing one `oscRetractStep` tick
on the inner oscillator amplitude slot `Fin m → ℝ`. (Non-orthogonal when `Δ > 0`, while preserving
unit norm along the oscillator trajectory.) -/
noncomputable def oscStepDiag {m : ℕ} (p₀ : Fin m → ℝ) (η : ℝ) (s : Fin m → ℝ) (t : ℕ) :
    Matrix (Fin m) (Fin m) ℝ :=
  Matrix.diagonal fun j =>
    Real.exp (η * s j / 2) / Real.sqrt (∑ k : Fin m, oscProbTraj p₀ η s t k * Real.exp (η * s k))

/-- Lifted `GaugeFoldState (D_out + m)` packet executing thinking tick `t` inside the inner
oscillator slot while preserving the outer FoldCore context slot identically. -/
noncomputable def oscStepFoldPacket {D_out m : ℕ} (p₀ : Fin m → ℝ) (η : ℝ) (s : Fin m → ℝ)
    (t : ℕ) : GaugeFoldState (D_out + m) :=
  innerFoldLift ⟨oscStepDiag p₀ η s t, 0⟩

/-- Joint `(outer FoldCore slot, inner oscillator settling slot)` trajectory driven by
`FoldCoreGaugeCapitalBridge.gaugeFoldAction` of `oscStepFoldPacket`. -/
noncomputable def jointThinkingState {D_out m : ℕ} (h_out : Fin D_out → ℝ) (p₀ : Fin m → ℝ)
    (η : ℝ) (s : Fin m → ℝ) : ℕ → Fin (D_out + m) → ℝ
  | 0 => concatVec h_out (oscAmpInit p₀).ofLp
  | t + 1 => gaugeFoldAction (oscStepFoldPacket p₀ η s t) (jointThinkingState h_out p₀ η s t)

/-! ### Private Lemmas for Theorem 2 -/

private lemma candidateBondEnergy_eq {D_in : ℕ} (q_in c_j : Fin D_in → ℝ) :
    candidateBondEnergy q_in c_j = -dotProduct q_in c_j := by
  unfold candidateBondEnergy
  rw [motherEnergy_colVec_eq c_j q_in 1, Matrix.one_mulVec]

private lemma candidateDrive_eq {m D_in : ℕ} (q_in : Fin D_in → ℝ)
    (cand : Fin m → Fin D_in → ℝ) (j : Fin m) :
    candidateDrive q_in cand j = dotProduct q_in (cand j) := by
  unfold candidateDrive
  rw [candidateBondEnergy_eq, neg_neg]

private lemma isPosProb_nonempty {m : ℕ} {p : Fin m → ℝ} (hp : IsPosProb p) :
    (Finset.univ : Finset (Fin m)).Nonempty := by
  by_contra h
  rw [Finset.not_nonempty_iff_eq_empty] at h
  have hsum := hp.2
  rw [h, Finset.sum_empty] at hsum
  norm_num at hsum

private lemma oscPartition_pos {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (η : ℝ) (s : Fin m → ℝ) (t : ℕ) :
    0 < oscPartition p₀ η s t := by
  obtain ⟨j₀, hj₀⟩ := isPosProb_nonempty hp₀
  unfold oscPartition
  exact Finset.sum_pos (fun j _ => mul_pos (hp₀.1 j) (Real.exp_pos _)) ⟨j₀, hj₀⟩

private lemma oscAmpTraj_closed_form {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (η : ℝ) (s : Fin m → ℝ) (t : ℕ) :
    ‖oscAmpTraj p₀ η s t‖ = 1 ∧
    (∀ j : Fin m, oscAmpTraj p₀ η s t j =
      Real.sqrt (p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t)) ∧
    (∀ j : Fin m, oscProbTraj p₀ η s t j =
      p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t) ∧
    IsPosProb (oscProbTraj p₀ η s t) := by
  induction t with
  | zero =>
    have hZ0 : oscPartition p₀ η s 0 = 1 := by
      simp [oscPartition, hp₀.2]
    have hnorm0 : ‖oscAmpInit p₀‖ = 1 := by
      have hsq : ‖oscAmpInit p₀‖ ^ 2 = 1 := by
        rw [← real_inner_self_eq_norm_sq, euclideanSpace_inner_eq_dot]
        unfold dotProduct oscAmpInit
        have hpt : ∀ j : Fin m, Real.sqrt (p₀ j) * Real.sqrt (p₀ j) = p₀ j :=
          fun j => Real.mul_self_sqrt (le_of_lt (hp₀.1 j))
        simp_rw [hpt]
        exact hp₀.2
      nlinarith [norm_nonneg (oscAmpInit p₀)]
    have hamp0 : ∀ j : Fin m, oscAmpTraj p₀ η s 0 j =
        Real.sqrt (p₀ j * Real.exp (((0 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s 0) := by
      intro j; simp [oscAmpTraj, oscAmpInit, hZ0]
    have hprob0 : ∀ j : Fin m, oscProbTraj p₀ η s 0 j =
        p₀ j * Real.exp (((0 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s 0 := by
      intro j
      unfold oscProbTraj
      rw [hamp0 j, Real.sq_sqrt (by rw [hZ0]; simp [le_of_lt (hp₀.1 j)])]
    have hispos0 : IsPosProb (oscProbTraj p₀ η s 0) := by
      refine ⟨fun j => ?_, ?_⟩
      · rw [hprob0 j, hZ0]; simp [hp₀.1 j]
      · simp_rw [hprob0, hZ0]; simp [hp₀.2]
    exact ⟨hnorm0, hamp0, hprob0, hispos0⟩
  | succ t ih =>
    obtain ⟨_, hamp_t, hprob_t, _⟩ := ih
    set a_t := oscAmpTraj p₀ η s t
    set raw := a_t + oscDriveIncrement η s a_t
    have hraw_coord : ∀ j : Fin m, raw j = Real.exp (η * s j / 2) * a_t j := by
      intro j
      change a_t j + (Real.exp (η * s j / 2) - 1) * a_t j = _
      ring
    have hZt_pos : 0 < oscPartition p₀ η s t := oscPartition_pos hp₀ η s t
    have hZt1_pos : 0 < oscPartition p₀ η s (t + 1) := oscPartition_pos hp₀ η s (t + 1)
    have hraw_norm_sq : ‖raw‖ ^ 2 = oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t := by
      rw [← real_inner_self_eq_norm_sq, euclideanSpace_inner_eq_dot]
      unfold dotProduct
      have hpt : ∀ j : Fin m, raw.ofLp j * raw.ofLp j =
          (p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j)) / oscPartition p₀ η s t := by
        intro j
        rw [hraw_coord j]
        have hsqa : a_t j * a_t j = oscProbTraj p₀ η s t j := by
          unfold oscProbTraj a_t; rw [sq]
        have hexp : Real.exp (η * s j / 2) * Real.exp (η * s j / 2) = Real.exp (η * s j) := by
          rw [← Real.exp_add]; congr 1; ring
        have hexp2 : Real.exp ((t : ℝ) * η * s j) * Real.exp (η * s j)
            = Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) := by
          rw [← Real.exp_add]; congr 1; push_cast; ring
        calc (Real.exp (η * s j / 2) * a_t j) * (Real.exp (η * s j / 2) * a_t j)
            = (Real.exp (η * s j / 2) * Real.exp (η * s j / 2)) * (a_t j * a_t j) := by ring
          _ = Real.exp (η * s j) * (p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t) := by
              rw [hexp, hsqa, hprob_t j]
          _ = p₀ j * (Real.exp ((t : ℝ) * η * s j) * Real.exp (η * s j)) / oscPartition p₀ η s t := by
              ring
          _ = p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s t := by
              rw [hexp2]
      simp_rw [hpt, ← Finset.sum_div]
      rfl
    have hraw_norm_pos : 0 < ‖raw‖ := by
      have hsq_pos : 0 < ‖raw‖ ^ 2 := by rw [hraw_norm_sq]; exact div_pos hZt1_pos hZt_pos
      nlinarith [norm_nonneg raw]
    have hraw_ne0 : raw ≠ 0 := norm_pos_iff.mp hraw_norm_pos
    have hnorm1 : ‖oscAmpTraj p₀ η s (t + 1)‖ = 1 := by
      change ‖sphereRetraction a_t (oscDriveIncrement η s a_t)‖ = 1
      exact norm_sphereRetraction a_t (oscDriveIncrement η s a_t) hraw_ne0
    have hraw_norm_eq : ‖raw‖ = Real.sqrt (oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t) := by
      rw [← hraw_norm_sq, Real.sqrt_sq (norm_nonneg raw)]
    have hamp_t1 : ∀ j : Fin m, oscAmpTraj p₀ η s (t + 1) j =
        Real.sqrt (p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s (t + 1)) := by
      intro j
      change (NormedSpace.normalize raw) j = _
      unfold NormedSpace.normalize
      change ‖raw‖⁻¹ * raw j = _
      rw [hraw_coord j, hraw_norm_eq, hamp_t j]
      have hLHS_nn : 0 ≤ (Real.sqrt (oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t))⁻¹ *
          (Real.exp (η * s j / 2) * Real.sqrt (p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t)) := by
        positivity
      have hRHS_nn : 0 ≤ Real.sqrt (p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s (t + 1)) :=
        Real.sqrt_nonneg _
      have hsq_eq : ((Real.sqrt (oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t))⁻¹ *
          (Real.exp (η * s j / 2) * Real.sqrt (p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t))) ^ 2
          = (Real.sqrt (p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s (t + 1))) ^ 2 := by
        rw [mul_pow, mul_pow, inv_pow,
          Real.sq_sqrt (le_of_lt (div_pos hZt1_pos hZt_pos)),
          Real.sq_sqrt (le_of_lt (div_pos (mul_pos (hp₀.1 j) (Real.exp_pos _)) hZt_pos)),
          Real.sq_sqrt (le_of_lt (div_pos (mul_pos (hp₀.1 j) (Real.exp_pos _)) hZt1_pos))]
        have hexp : (Real.exp (η * s j / 2)) ^ 2 = Real.exp (η * s j) := by
          rw [sq, ← Real.exp_add]; congr 1; ring
        have hexp2 : Real.exp (η * s j) * Real.exp ((t : ℝ) * η * s j)
            = Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) := by
          rw [← Real.exp_add]; congr 1; push_cast; ring
        rw [hexp, ← hexp2]
        field_simp [hZt_pos.ne', hZt1_pos.ne']
      nlinarith
    have hprob_t1 : ∀ j : Fin m, oscProbTraj p₀ η s (t + 1) j =
        p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s (t + 1) := by
      intro j
      unfold oscProbTraj
      rw [hamp_t1 j, Real.sq_sqrt (le_of_lt (div_pos (mul_pos (hp₀.1 j) (Real.exp_pos _)) hZt1_pos))]
    have hpos_t1 : IsPosProb (oscProbTraj p₀ η s (t + 1)) := by
      refine ⟨fun j => ?_, ?_⟩
      · rw [hprob_t1 j]; exact div_pos (mul_pos (hp₀.1 j) (Real.exp_pos _)) hZt1_pos
      · simp_rw [hprob_t1, ← Finset.sum_div]
        exact div_self hZt1_pos.ne'
    exact ⟨hnorm1, hamp_t1, hprob_t1, hpos_t1⟩

private lemma oscProbTraj_oneStep_eq {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (η : ℝ) (s : Fin m → ℝ) (t : ℕ) (j : Fin m) :
    oscProbTraj p₀ η s (t + 1) j =
      (oscProbTraj p₀ η s t j * Real.exp (η * s j)) /
        (∑ k : Fin m, oscProbTraj p₀ η s t k * Real.exp (η * s k)) := by
  have ht := (oscAmpTraj_closed_form hp₀ η s t).2.2.1
  have ht1 := (oscAmpTraj_closed_form hp₀ η s (t + 1)).2.2.1
  have hZt_pos : 0 < oscPartition p₀ η s t := oscPartition_pos hp₀ η s t
  have hZt1_pos : 0 < oscPartition p₀ η s (t + 1) := oscPartition_pos hp₀ η s (t + 1)
  have hden : (∑ k : Fin m, oscProbTraj p₀ η s t k * Real.exp (η * s k))
      = oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t := by
    simp_rw [ht]
    have hpt : ∀ k : Fin m, p₀ k * Real.exp ((t : ℝ) * η * s k) / oscPartition p₀ η s t * Real.exp (η * s k)
        = (p₀ k * Real.exp (((t + 1 : ℕ) : ℝ) * η * s k)) / oscPartition p₀ η s t := fun k => by
      have hexp : Real.exp ((t : ℝ) * η * s k) * Real.exp (η * s k)
          = Real.exp (((t + 1 : ℕ) : ℝ) * η * s k) := by
        rw [← Real.exp_add]; congr 1; push_cast; ring
      rw [div_mul_eq_mul_div, mul_assoc, hexp]
    simp_rw [hpt, ← Finset.sum_div]
    rfl
  rw [ht1 j, ht j, hden]
  have hexp : Real.exp ((t : ℝ) * η * s j) * Real.exp (η * s j)
      = Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) := by
    rw [← Real.exp_add]; congr 1; push_cast; ring
  rw [← hexp]
  field_simp [hZt_pos.ne', hZt1_pos.ne']

private lemma oscProbTraj_odds_eq {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (η : ℝ) (s : Fin m → ℝ) (w : Fin m) (t : ℕ) :
    (1 - oscProbTraj p₀ η s t w) / oscProbTraj p₀ η s t w =
      ∑ k ∈ Finset.univ.erase w, (p₀ k / p₀ w) * Real.exp (-((t : ℝ) * η * (s w - s k))) := by
  have hcf := oscAmpTraj_closed_form hp₀ η s t
  have hp := hcf.2.2.1
  have hpos := hcf.2.2.2
  have h1sub : 1 - oscProbTraj p₀ η s t w = ∑ k ∈ Finset.univ.erase w, oscProbTraj p₀ η s t k := by
    have hsum := hpos.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
    linarith
  rw [h1sub, Finset.sum_div]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [hp k, hp w]
  have hZt_pos : 0 < oscPartition p₀ η s t := oscPartition_pos hp₀ η s t
  have hexp : Real.exp ((t : ℝ) * η * s k) / Real.exp ((t : ℝ) * η * s w)
      = Real.exp (-((t : ℝ) * η * (s w - s k))) := by
    rw [← Real.exp_sub]; congr 1; ring
  rw [div_div_div_cancel_right₀ hZt_pos.ne', mul_div_mul_comm, hexp]

private lemma oscProbTraj_winner_ge_iff_odds {p ε : ℝ} (hp : 0 < p) (hε1 : ε < 1) :
    1 - ε ≤ p ↔ (1 - p) / p ≤ ε / (1 - ε) := by
  have h1ε : 0 < 1 - ε := by linarith
  rw [div_le_div_iff₀ hp h1ε]
  constructor <;> intro h <;> nlinarith

private lemma oscProbTraj_strict_mean_drive_ascent {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    {η : ℝ} (hη : 0 < η) {s : Fin m → ℝ} {w r : Fin m} {Δ : ℝ}
    (hgap : HasSpectralGap s w r Δ) (t : ℕ) :
    (∑ j : Fin m, oscProbTraj p₀ η s t j * s j) <
      (∑ j : Fin m, oscProbTraj p₀ η s (t + 1) j * s j) := by
  have hpos := (oscAmpTraj_closed_form hp₀ η s t).2.2.2
  set p := oscProbTraj p₀ η s t
  set sbar := ∑ j : Fin m, p j * s j
  set Z := ∑ k : Fin m, p k * Real.exp (η * s k)
  have hZ_pos : 0 < Z := by
    obtain ⟨j₀, hj₀⟩ := isPosProb_nonempty hpos
    exact Finset.sum_pos (fun k _ => mul_pos (hpos.1 k) (Real.exp_pos _)) ⟨j₀, hj₀⟩
  have hdiff : (∑ j : Fin m, oscProbTraj p₀ η s (t + 1) j * s j) - sbar
      = (∑ j : Fin m, p j * (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar)) / Z := by
    have hnext : ∀ j : Fin m, oscProbTraj p₀ η s (t + 1) j = p j * Real.exp (η * s j) / Z :=
      fun j => oscProbTraj_oneStep_eq hp₀ η s t j
    have hcenter0 : ∑ j : Fin m, p j * (s j - sbar) = 0 := by
      simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hpos.2, one_mul]
      exact sub_self sbar
    have hnum : (∑ j : Fin m, p j * (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar))
        = (∑ j : Fin m, p j * Real.exp (η * s j) * s j) - Z * sbar := by
      have h1 : ∀ j : Fin m,
          p j * (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar)
          = (p j * Real.exp (η * s j) * s j - p j * Real.exp (η * s j) * sbar)
            - Real.exp (η * sbar) * (p j * (s j - sbar)) := fun j => by ring
      simp_rw [h1]
      rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hcenter0, mul_zero,
        sub_zero, ← Finset.sum_mul]
    rw [hnum]
    simp_rw [hnext, div_mul_eq_mul_div, ← Finset.sum_div]
    field_simp [hZ_pos.ne']
  have hterm_nn : ∀ j : Fin m, 0 ≤ p j * (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar) := by
    intro j
    have hpj : 0 < p j := hpos.1 j
    rcases le_or_gt sbar (s j) with hle | hgt
    · have hexp : Real.exp (η * sbar) ≤ Real.exp (η * s j) :=
        Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left hle (le_of_lt hη))
      exact mul_nonneg (mul_nonneg (le_of_lt hpj) (sub_nonneg.mpr hexp)) (sub_nonneg.mpr hle)
    · have hexp : Real.exp (η * s j) ≤ Real.exp (η * sbar) :=
        Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left (le_of_lt hgt) (le_of_lt hη))
      have h1 : Real.exp (η * s j) - Real.exp (η * sbar) ≤ 0 := sub_nonpos.mpr hexp
      have h2 : s j - sbar ≤ 0 := sub_nonpos.mpr (le_of_lt hgt)
      have h12 : 0 ≤ (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar) :=
        mul_nonneg_of_nonpos_of_nonpos h1 h2
      nlinarith
  have hsw_gt : sbar < s w := by
    have hlt_r : p r * s r < p r * s w :=
      mul_lt_mul_of_pos_left (by linarith [hgap.2.1, hgap.2.2.1]) (hpos.1 r)
    have hle_all : ∀ j : Fin m, p j * s j ≤ p j * s w := fun j => by
      by_cases hjw : j = w
      · subst hjw; exact le_rfl
      · exact mul_le_mul_of_nonneg_left (by linarith [hgap.2.2.2 j hjw, hgap.2.1, hgap.2.2.1])
          (le_of_lt (hpos.1 j))
    have hsum_lt : (∑ j : Fin m, p j * s j) < ∑ j : Fin m, p j * s w :=
      Finset.sum_lt_sum (fun j _ => hle_all j) ⟨r, Finset.mem_univ r, hlt_r⟩
    rw [← Finset.sum_mul, hpos.2, one_mul] at hsum_lt
    exact hsum_lt
  have hw_term_pos : 0 < p w * (Real.exp (η * s w) - Real.exp (η * sbar)) * (s w - sbar) := by
    have hexp_lt : Real.exp (η * sbar) < Real.exp (η * s w) :=
      Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left hsw_gt hη)
    exact mul_pos (mul_pos (hpos.1 w) (sub_pos.mpr hexp_lt)) (sub_pos.mpr hsw_gt)
  have hsum_pos : 0 < ∑ j : Fin m, p j * (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar) :=
    Finset.sum_pos' (fun j _ => hterm_nn j) ⟨w, Finset.mem_univ w, hw_term_pos⟩
  have hdiv_pos : 0 < (∑ j : Fin m, p j * (Real.exp (η * s j) - Real.exp (η * sbar)) * (s j - sbar)) / Z :=
    div_pos hsum_pos hZ_pos
  linarith

private lemma oscProbTraj_winner_strict_ascent {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    {η : ℝ} (hη : 0 < η) {s : Fin m → ℝ} {w r : Fin m} {Δ : ℝ}
    (hgap : HasSpectralGap s w r Δ) (t : ℕ) :
    oscProbTraj p₀ η s t w < oscProbTraj p₀ η s (t + 1) w := by
  have hpos := (oscAmpTraj_closed_form hp₀ η s t).2.2.2
  rw [oscProbTraj_oneStep_eq hp₀ η s t w]
  set p := oscProbTraj p₀ η s t
  set Z := ∑ k : Fin m, p k * Real.exp (η * s k)
  have hZ_pos : 0 < Z := by
    obtain ⟨j₀, hj₀⟩ := isPosProb_nonempty hpos
    exact Finset.sum_pos (fun k _ => mul_pos (hpos.1 k) (Real.exp_pos _)) ⟨j₀, hj₀⟩
  have hZ_lt : Z < Real.exp (η * s w) := by
    have hle_all : ∀ k : Fin m, p k * Real.exp (η * s k) ≤ p k * Real.exp (η * s w) := fun k => by
      by_cases hkw : k = w
      · subst hkw; exact le_rfl
      · exact mul_le_mul_of_nonneg_left
          (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left
            (by linarith [hgap.2.2.2 k hkw, hgap.2.1, hgap.2.2.1]) (le_of_lt hη)))
          (le_of_lt (hpos.1 k))
    have hlt_r : p r * Real.exp (η * s r) < p r * Real.exp (η * s w) :=
      mul_lt_mul_of_pos_left
        (Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left (by linarith [hgap.2.1, hgap.2.2.1]) hη))
        (hpos.1 r)
    have hsum_lt : Z < ∑ k : Fin m, p k * Real.exp (η * s w) :=
      Finset.sum_lt_sum (fun k _ => hle_all k) ⟨r, Finset.mem_univ r, hlt_r⟩
    rw [← Finset.sum_mul, hpos.2, one_mul] at hsum_lt
    exact hsum_lt
  rw [lt_div_iff₀ hZ_pos]
  exact mul_lt_mul_of_pos_left hZ_lt (hpos.1 w)

private lemma oscProbTraj_odds_sandwich {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    {η : ℝ} (hη : 0 < η) {s : Fin m → ℝ} {w r : Fin m} {Δ : ℝ}
    (hgap : HasSpectralGap s w r Δ) (t : ℕ) :
    (p₀ r / p₀ w) * Real.exp (-((t : ℝ) * η * Δ))
      ≤ (1 - oscProbTraj p₀ η s t w) / oscProbTraj p₀ η s t w ∧
    (1 - oscProbTraj p₀ η s t w) / oscProbTraj p₀ η s t w
      ≤ ((1 - p₀ w) / p₀ w) * Real.exp (-((t : ℝ) * η * Δ)) := by
  rw [oscProbTraj_odds_eq hp₀ η s w t]
  have hr_mem : r ∈ Finset.univ.erase w := Finset.mem_erase.mpr ⟨hgap.1.symm, Finset.mem_univ r⟩
  have hlo : (p₀ r / p₀ w) * Real.exp (-((t : ℝ) * η * Δ))
      ≤ ∑ k ∈ Finset.univ.erase w, (p₀ k / p₀ w) * Real.exp (-((t : ℝ) * η * (s w - s k))) := by
    have h1 := Finset.single_le_sum (f := fun k => (p₀ k / p₀ w) * Real.exp (-((t : ℝ) * η * (s w - s k))))
      (fun k _ => mul_nonneg (div_nonneg (le_of_lt (hp₀.1 k)) (le_of_lt (hp₀.1 w)))
        (le_of_lt (Real.exp_pos _))) hr_mem
    rwa [hgap.2.2.1] at h1
  have hhi : (∑ k ∈ Finset.univ.erase w, (p₀ k / p₀ w) * Real.exp (-((t : ℝ) * η * (s w - s k))))
      ≤ ((1 - p₀ w) / p₀ w) * Real.exp (-((t : ℝ) * η * Δ)) := by
    have h1 : (∑ k ∈ Finset.univ.erase w, (p₀ k / p₀ w) * Real.exp (-((t : ℝ) * η * (s w - s k))))
        ≤ ∑ k ∈ Finset.univ.erase w, (p₀ k / p₀ w) * Real.exp (-((t : ℝ) * η * Δ)) := by
      refine Finset.sum_le_sum fun k hk => ?_
      have hkw : k ≠ w := (Finset.mem_erase.mp hk).1
      have hgap_k : Δ ≤ s w - s k := by linarith [hgap.2.2.1, hgap.2.2.2 k hkw]
      have hexp : Real.exp (-((t : ℝ) * η * (s w - s k))) ≤ Real.exp (-((t : ℝ) * η * Δ)) := by
        apply Real.exp_le_exp.mpr
        have htn : 0 ≤ (t : ℝ) * η := mul_nonneg (Nat.cast_nonneg t) (le_of_lt hη)
        nlinarith
      exact mul_le_mul_of_nonneg_left hexp (div_nonneg (le_of_lt (hp₀.1 k)) (le_of_lt (hp₀.1 w)))
    have hsum_er : (∑ k ∈ Finset.univ.erase w, p₀ k / p₀ w) = (1 - p₀ w) / p₀ w := by
      rw [← Finset.sum_div]
      congr 1
      have hsum := hp₀.2
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
      linarith
    rw [← Finset.sum_mul, hsum_er] at h1
    exact h1
  exact ⟨hlo, hhi⟩

private lemma oscProbTraj_exists_halt {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    {η : ℝ} (hη : 0 < η) {s : Fin m → ℝ} {w r : Fin m} {Δ : ℝ}
    (hgap : HasSpectralGap s w r Δ) {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) :
    1 - ε ≤ oscProbTraj p₀ η s (Nat.ceil (settleTimeUpperReal p₀ w η Δ ε)) w := by
  set T := Nat.ceil (settleTimeUpperReal p₀ w η Δ ε)
  have hpos_T := (oscAmpTraj_closed_form hp₀ η s T).2.2.2
  rw [oscProbTraj_winner_ge_iff_odds (hpos_T.1 w) hε1]
  have hhi := (oscProbTraj_odds_sandwich hp₀ hη hgap T).2
  refine hhi.trans ?_
  have h1pw : 0 < 1 - p₀ w := by
    have hsum := hp₀.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
    have hr_mem : r ∈ Finset.univ.erase w := Finset.mem_erase.mpr ⟨hgap.1.symm, Finset.mem_univ r⟩
    have hr_le : p₀ r ≤ ∑ k ∈ Finset.univ.erase w, p₀ k :=
      Finset.single_le_sum (fun k _ => le_of_lt (hp₀.1 k)) hr_mem
    linarith [hp₀.1 r]
  have h1ε : 0 < 1 - ε := by linarith
  have hηΔ : 0 < η * Δ := mul_pos hη hgap.2.1
  have hT_ge : settleTimeUpperReal p₀ w η Δ ε ≤ (T : ℝ) := Nat.le_ceil _
  unfold settleTimeUpperReal at hT_ge
  rw [div_le_iff₀ hηΔ] at hT_ge
  have hA_pos : 0 < ((1 - p₀ w) / p₀ w) * ((1 - ε) / ε) :=
    mul_pos (div_pos h1pw (hp₀.1 w)) (div_pos h1ε hε0)
  have hexp_le : ((1 - p₀ w) / p₀ w) * ((1 - ε) / ε) ≤ Real.exp ((T : ℝ) * (η * Δ)) := by
    rw [← Real.exp_log hA_pos]
    exact Real.exp_le_exp.mpr hT_ge
  have hexp_pos : 0 < Real.exp ((T : ℝ) * η * Δ) := Real.exp_pos _
  rw [Real.exp_neg, ← div_eq_mul_inv, div_le_div_iff₀ hexp_pos h1ε]
  have h2 := (div_le_iff₀ hε0).mp (by
    calc ((1 - p₀ w) / p₀ w) * (1 - ε) / ε
        = ((1 - p₀ w) / p₀ w) * ((1 - ε) / ε) := by ring
      _ ≤ Real.exp ((T : ℝ) * (η * Δ)) := hexp_le
      _ = Real.exp ((T : ℝ) * η * Δ) := by ring_nf)
  linarith

private lemma settlingTime_bounds {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    {η : ℝ} (hη : 0 < η) {s : Fin m → ℝ} {w r : Fin m} {Δ : ℝ}
    (hgap : HasSpectralGap s w r Δ) {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) :
    let T_star := settlingTime p₀ η s w ε
    (∀ t ≥ T_star, 1 - ε ≤ oscProbTraj p₀ η s t w) ∧
    (∀ t < T_star, oscProbTraj p₀ η s t w < 1 - ε) ∧
    T_star ≤ Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) ∧
    (T_star : ℝ) < max 0 (settleTimeUpperReal p₀ w η Δ ε) + 1 ∧
    settleTimeLowerReal p₀ w r η Δ ε ≤ (T_star : ℝ) ∧
    Nat.ceil (settleTimeLowerReal p₀ w r η Δ ε) ≤ T_star := by
  have hex : ∃ T : ℕ, 1 - ε ≤ oscProbTraj p₀ η s T w :=
    ⟨Nat.ceil (settleTimeUpperReal p₀ w η Δ ε), oscProbTraj_exists_halt hp₀ hη hgap hε0 hε1⟩
  have hT_eq : settlingTime p₀ η s w ε = @Nat.find (fun T => 1 - ε ≤ oscProbTraj p₀ η s T w)
      (Classical.decPred _) hex := by
    unfold settlingTime
    rw [dif_pos hex]
  set T_star := settlingTime p₀ η s w ε
  have hT_spec : 1 - ε ≤ oscProbTraj p₀ η s T_star w := by
    rw [hT_eq]; exact @Nat.find_spec _ (Classical.decPred _) hex
  have hT_min : ∀ t < T_star, oscProbTraj p₀ η s t w < 1 - ε := by
    intro t ht
    rw [hT_eq] at ht
    exact lt_of_not_ge (@Nat.find_min _ (Classical.decPred _) hex t ht)
  have hmono : StrictMono (fun t => oscProbTraj p₀ η s t w) :=
    strictMono_nat_of_lt_succ (fun t => oscProbTraj_winner_strict_ascent hp₀ hη hgap t)
  have hret : ∀ t ≥ T_star, 1 - ε ≤ oscProbTraj p₀ η s t w := fun t ht =>
    le_trans hT_spec (hmono.monotone ht)
  have hT_le_ceil : T_star ≤ Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) := by
    rw [hT_eq]
    exact @Nat.find_min' _ (Classical.decPred _) hex _ (oscProbTraj_exists_halt hp₀ hη hgap hε0 hε1)
  have hT_lt_real : (T_star : ℝ) < max 0 (settleTimeUpperReal p₀ w η Δ ε) + 1 := by
    have h1 : (T_star : ℝ) ≤ (Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) : ℝ) := by
      exact_mod_cast hT_le_ceil
    have h2 : (Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) : ℝ)
        < max 0 (settleTimeUpperReal p₀ w η Δ ε) + 1 := by
      by_cases hneg : settleTimeUpperReal p₀ w η Δ ε ≤ 0
      · have hc0 : Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) = 0 := Nat.ceil_eq_zero.mpr hneg
        rw [hc0, Nat.cast_zero, max_eq_left hneg]; norm_num
      · push Not at hneg
        rw [max_eq_right (le_of_lt hneg)]
        exact Nat.ceil_lt_add_one (le_of_lt hneg)
    linarith
  have hT_ge_lo : settleTimeLowerReal p₀ w r η Δ ε ≤ (T_star : ℝ) := by
    have hpos_T := (oscAmpTraj_closed_form hp₀ η s T_star).2.2.2
    have hodds : (1 - oscProbTraj p₀ η s T_star w) / oscProbTraj p₀ η s T_star w ≤ ε / (1 - ε) :=
      (oscProbTraj_winner_ge_iff_odds (hpos_T.1 w) hε1).mp hT_spec
    have hlo := (oscProbTraj_odds_sandwich hp₀ hη hgap T_star).1.trans hodds
    have h1ε : 0 < 1 - ε := by linarith
    have hηΔ : 0 < η * Δ := mul_pos hη hgap.2.1
    have hA_pos : 0 < (p₀ r / p₀ w) * ((1 - ε) / ε) :=
      mul_pos (div_pos (hp₀.1 r) (hp₀.1 w)) (div_pos h1ε hε0)
    have hexp_pos : 0 < Real.exp ((T_star : ℝ) * η * Δ) := Real.exp_pos _
    have hmul : (p₀ r / p₀ w) * ((1 - ε) / ε) ≤ Real.exp ((T_star : ℝ) * (η * Δ)) := by
      rw [Real.exp_neg, ← div_eq_mul_inv, div_le_div_iff₀ hexp_pos h1ε] at hlo
      have h1 : (p₀ r / p₀ w) * (1 - ε) / ε ≤ Real.exp ((T_star : ℝ) * η * Δ) := by
        rw [div_le_iff₀ hε0]; linarith
      calc (p₀ r / p₀ w) * ((1 - ε) / ε)
          = (p₀ r / p₀ w) * (1 - ε) / ε := by ring
        _ ≤ Real.exp ((T_star : ℝ) * η * Δ) := h1
        _ = Real.exp ((T_star : ℝ) * (η * Δ)) := by ring_nf
    unfold settleTimeLowerReal
    rw [div_le_iff₀ hηΔ]
    have hlog := Real.log_le_log hA_pos hmul
    rwa [Real.log_exp] at hlog
  have hceil_le : Nat.ceil (settleTimeLowerReal p₀ w r η Δ ε) ≤ T_star :=
    Nat.ceil_le.mpr hT_ge_lo
  exact ⟨hret, hT_min, hT_le_ceil, hT_lt_real, hT_ge_lo, hceil_le⟩

private lemma settlingTime_eq_ceil_of_tied {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    {η : ℝ} (hη : 0 < η) {s : Fin m → ℝ} {w r : Fin m} {Δ : ℝ}
    (hgap : HasSpectralGap s w r Δ) (htie : ∀ k : Fin m, k ≠ w → s k = s r)
    {ε : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) :
    settlingTime p₀ η s w ε = Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) := by
  have hb := settlingTime_bounds hp₀ hη hgap hε0 hε1
  apply le_antisymm hb.2.2.1
  apply Nat.ceil_le.mpr
  set T_star := settlingTime p₀ η s w ε
  have hpos_T := (oscAmpTraj_closed_form hp₀ η s T_star).2.2.2
  have hodds : (1 - oscProbTraj p₀ η s T_star w) / oscProbTraj p₀ η s T_star w ≤ ε / (1 - ε) :=
    (oscProbTraj_winner_ge_iff_odds (hpos_T.1 w) hε1).mp (hb.1 T_star le_rfl)
  rw [oscProbTraj_odds_eq hp₀ η s w T_star] at hodds
  have hsum_eq : (∑ k ∈ Finset.univ.erase w, (p₀ k / p₀ w) * Real.exp (-((T_star : ℝ) * η * (s w - s k))))
      = ((1 - p₀ w) / p₀ w) * Real.exp (-((T_star : ℝ) * η * Δ)) := by
    have hpt : ∀ k ∈ Finset.univ.erase w,
        (p₀ k / p₀ w) * Real.exp (-((T_star : ℝ) * η * (s w - s k)))
        = (p₀ k / p₀ w) * Real.exp (-((T_star : ℝ) * η * Δ)) := by
      intro k hk
      rw [htie k (Finset.mem_erase.mp hk).1, hgap.2.2.1]
    rw [Finset.sum_congr rfl hpt, ← Finset.sum_mul, ← Finset.sum_div]
    congr 2
    have hsum := hp₀.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
    linarith
  rw [hsum_eq] at hodds
  have h1pw : 0 < 1 - p₀ w := by
    have hsum := hp₀.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
    have hr_mem : r ∈ Finset.univ.erase w := Finset.mem_erase.mpr ⟨hgap.1.symm, Finset.mem_univ r⟩
    have hr_le : p₀ r ≤ ∑ k ∈ Finset.univ.erase w, p₀ k :=
      Finset.single_le_sum (fun k _ => le_of_lt (hp₀.1 k)) hr_mem
    linarith [hp₀.1 r]
  have h1ε : 0 < 1 - ε := by linarith
  have hηΔ : 0 < η * Δ := mul_pos hη hgap.2.1
  have hA_pos : 0 < ((1 - p₀ w) / p₀ w) * ((1 - ε) / ε) :=
    mul_pos (div_pos h1pw (hp₀.1 w)) (div_pos h1ε hε0)
  have hexp_pos : 0 < Real.exp ((T_star : ℝ) * η * Δ) := Real.exp_pos _
  have hmul : ((1 - p₀ w) / p₀ w) * ((1 - ε) / ε) ≤ Real.exp ((T_star : ℝ) * (η * Δ)) := by
    rw [Real.exp_neg, ← div_eq_mul_inv, div_le_div_iff₀ hexp_pos h1ε] at hodds
    have h1 : ((1 - p₀ w) / p₀ w) * (1 - ε) / ε ≤ Real.exp ((T_star : ℝ) * η * Δ) := by
      rw [div_le_iff₀ hε0]; linarith
    calc ((1 - p₀ w) / p₀ w) * ((1 - ε) / ε)
        = ((1 - p₀ w) / p₀ w) * (1 - ε) / ε := by ring
      _ ≤ Real.exp ((T_star : ℝ) * η * Δ) := h1
      _ = Real.exp ((T_star : ℝ) * (η * Δ)) := by ring_nf
  unfold settleTimeUpperReal
  rw [div_le_iff₀ hηΔ]
  have hlog := Real.log_le_log hA_pos hmul
  rwa [Real.log_exp] at hlog

private lemma outerSlot_concat_local {D_out D_in : ℕ} (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) :
    outerSlot (concatVec a b) = a := by
  funext i; simp [outerSlot, concatVec, i.isLt]

private lemma innerSlot_concat_local {D_out D_in : ℕ} (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) :
    innerSlot (concatVec a b) = b := by
  funext j
  have hn : ¬ (D_out + j.val < D_out) := by omega
  simp [innerSlot, concatVec, hn]

private lemma concatVec_add_local {D_out D_in : ℕ}
    (a₁ a₂ : Fin D_out → ℝ) (b₁ b₂ : Fin D_in → ℝ) :
    concatVec a₁ b₁ + concatVec a₂ b₂ = concatVec (a₁ + a₂) (b₁ + b₂) := by
  funext i; unfold concatVec; by_cases hi : i.val < D_out <;> simp [hi]

private lemma dotProduct_concat_local {D_out D_in : ℕ}
    (a₁ a₂ : Fin D_out → ℝ) (b₁ b₂ : Fin D_in → ℝ) :
    dotProduct (concatVec a₁ b₁) (concatVec a₂ b₂) = dotProduct a₁ a₂ + dotProduct b₁ b₂ := by
  unfold dotProduct
  rw [Fin.sum_univ_add]
  congr 1
  · refine Finset.sum_congr rfl fun a _ => ?_
    simp [concatVec, a.isLt]
  · refine Finset.sum_congr rfl fun b _ => ?_
    have hn : ¬ (D_out + b.val < D_out) := by omega
    simp [concatVec, hn]

private lemma innerSlotLift_one_local {D_out D_in : ℕ} :
    innerSlotLift (D_out := D_out) (1 : Matrix (Fin D_in) (Fin D_in) ℝ) = 1 := by
  ext i j
  simp only [innerSlotLift, blockDiagMat, Matrix.of_apply, Matrix.one_apply]
  by_cases hi : i.val < D_out <;> by_cases hj : j.val < D_out <;> simp only [hi, hj, ↓reduceDIte]
  · by_cases h : i = j
    · subst h; simp
    · have h' : (⟨i.val, hi⟩ : Fin D_out) ≠ ⟨j.val, hj⟩ :=
        fun heq => h (Fin.ext (congrArg (fun x : Fin D_out => x.val) heq))
      simp [h, h']
  · have h : i ≠ j := fun heq => hj (heq ▸ hi)
    simp [h]
  · have h : i ≠ j := fun heq => hi (heq.symm ▸ hj)
    simp [h]
  · by_cases h : i = j
    · subst h; simp
    · have h' : (⟨i.val - D_out, by omega⟩ : Fin D_in) ≠ ⟨j.val - D_out, by omega⟩ := by
        intro heq
        have hv := congrArg (fun x : Fin D_in => x.val) heq
        dsimp only at hv
        exact h (Fin.ext (by omega))
      simp [h, h']

private lemma innerSlotLift_mul_local {D_out D_in : ℕ}
    (B₁ B₂ : Matrix (Fin D_in) (Fin D_in) ℝ) :
    innerSlotLift (D_out := D_out) B₁ * innerSlotLift (D_out := D_out) B₂
      = innerSlotLift (D_out := D_out) (B₁ * B₂) := by
  ext i j
  rw [Matrix.mul_apply, Fin.sum_univ_add]
  simp only [innerSlotLift, blockDiagMat, Matrix.of_apply]
  by_cases hi : i.val < D_out <;> by_cases hj : j.val < D_out <;> simp only [hi, hj, ↓reduceDIte]
  · have h1 : (∑ a : Fin D_out,
        (if h : (Fin.castAdd D_in a).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd D_in a).val, h⟩ else 0) *
        (if h : (Fin.castAdd D_in a).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨(Fin.castAdd D_in a).val, h⟩ ⟨j.val, hj⟩ else 0))
        = ((1 : Matrix (Fin D_out) (Fin D_out) ℝ) * (1 : Matrix (Fin D_out) (Fin D_out) ℝ)) ⟨i.val, hi⟩ ⟨j.val, hj⟩ := by
      rw [Matrix.mul_apply]
      refine Finset.sum_congr rfl fun a _ => ?_
      have ha : (Fin.castAdd D_in a).val < D_out := a.isLt
      simp only [ha, ↓reduceDIte]
      rfl
    have h2 : (∑ b : Fin D_in,
        (if h : (Fin.natAdd D_out b).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.natAdd D_out b).val, h⟩ else 0) *
        (if h : (Fin.natAdd D_out b).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨(Fin.natAdd D_out b).val, h⟩ ⟨j.val, hj⟩ else 0)) = 0 := by
      refine Finset.sum_eq_zero fun b _ => ?_
      simp
    rw [h1, h2, add_zero, Matrix.one_mul]
  · have h1 : (∑ a : Fin D_out,
        (if h : (Fin.castAdd D_in a).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd D_in a).val, h⟩ else 0) *
        (if h : (Fin.castAdd D_in a).val < D_out then (0 : ℝ) else B₂ ⟨(Fin.castAdd D_in a).val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => ?_
      simp
    have h2 : (∑ b : Fin D_in,
        (if h : (Fin.natAdd D_out b).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.natAdd D_out b).val, h⟩ else 0) *
        (if h : (Fin.natAdd D_out b).val < D_out then (0 : ℝ) else B₂ ⟨(Fin.natAdd D_out b).val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun b _ => ?_
      simp
    rw [h1, h2, add_zero]
  · have h1 : (∑ a : Fin D_out,
        (if h : (Fin.castAdd D_in a).val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨(Fin.castAdd D_in a).val - D_out, by omega⟩) *
        (if h : (Fin.castAdd D_in a).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨(Fin.castAdd D_in a).val, h⟩ ⟨j.val, hj⟩ else 0)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => ?_
      simp
    have h2 : (∑ b : Fin D_in,
        (if h : (Fin.natAdd D_out b).val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨(Fin.natAdd D_out b).val - D_out, by omega⟩) *
        (if h : (Fin.natAdd D_out b).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨(Fin.natAdd D_out b).val, h⟩ ⟨j.val, hj⟩ else 0)) = 0 := by
      refine Finset.sum_eq_zero fun b _ => ?_
      simp
    rw [h1, h2, add_zero]
  · have h1 : (∑ a : Fin D_out,
        (if h : (Fin.castAdd D_in a).val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨(Fin.castAdd D_in a).val - D_out, by omega⟩) *
        (if h : (Fin.castAdd D_in a).val < D_out then (0 : ℝ) else B₂ ⟨(Fin.castAdd D_in a).val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun a _ => ?_
      simp
    have h2 : (∑ b : Fin D_in,
        (if h : (Fin.natAdd D_out b).val < D_out then (0 : ℝ) else B₁ ⟨i.val - D_out, by omega⟩ ⟨(Fin.natAdd D_out b).val - D_out, by omega⟩) *
        (if h : (Fin.natAdd D_out b).val < D_out then (0 : ℝ) else B₂ ⟨(Fin.natAdd D_out b).val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩))
        = (B₁ * B₂) ⟨i.val - D_out, by omega⟩ ⟨j.val - D_out, by omega⟩ := by
      rw [Matrix.mul_apply]
      refine Finset.sum_congr rfl fun b _ => ?_
      simp
    rw [h1, h2, zero_add]

private lemma innerSlotLift_transpose_local {D_out D_in : ℕ}
    (B : Matrix (Fin D_in) (Fin D_in) ℝ) :
    (innerSlotLift (D_out := D_out) B)ᵀ = innerSlotLift (D_out := D_out) Bᵀ := by
  ext i j
  simp only [Matrix.transpose_apply, innerSlotLift, blockDiagMat, Matrix.of_apply, Matrix.one_apply]
  by_cases hi : i.val < D_out <;> by_cases hj : j.val < D_out <;> simp [hi, hj, eq_comm]

private lemma innerSlotLift_isOrthogonal_local {D_out D_in : ℕ}
    {B : Matrix (Fin D_in) (Fin D_in) ℝ} (hB : IsOrthogonal B) :
    IsOrthogonal (innerSlotLift (D_out := D_out) B) := by
  refine ⟨?_, ?_⟩
  · rw [innerSlotLift_transpose_local, innerSlotLift_mul_local, hB.1, innerSlotLift_one_local]
  · rw [innerSlotLift_transpose_local, innerSlotLift_mul_local, hB.2, innerSlotLift_one_local]

private lemma innerSlotLift_mulVec_concat_local {D_out D_in : ℕ}
    (B : Matrix (Fin D_in) (Fin D_in) ℝ) (a : Fin D_out → ℝ) (b : Fin D_in → ℝ) :
    innerSlotLift (D_out := D_out) B *ᵥ concatVec a b = concatVec a (B *ᵥ b) := by
  funext i
  simp only [Matrix.mulVec, dotProduct, innerSlotLift, blockDiagMat, Matrix.of_apply, concatVec]
  rw [Fin.sum_univ_add]
  by_cases hi : i.val < D_out <;> simp only [hi, ↓reduceDIte]
  · have h1 : (∑ k : Fin D_out,
        (if hk : (Fin.castAdd D_in k).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.castAdd D_in k).val, hk⟩ else 0) *
        (if hk : (Fin.castAdd D_in k).val < D_out then a ⟨(Fin.castAdd D_in k).val, hk⟩ else b ⟨(Fin.castAdd D_in k).val - D_out, by omega⟩))
        = ((1 : Matrix (Fin D_out) (Fin D_out) ℝ) *ᵥ a) ⟨i.val, hi⟩ := by
      simp only [Matrix.mulVec, dotProduct]
      refine Finset.sum_congr rfl fun k _ => ?_
      have hk : (Fin.castAdd D_in k).val < D_out := k.isLt
      simp only [hk, ↓reduceDIte]
      rfl
    have h2 : (∑ k : Fin D_in,
        (if hk : (Fin.natAdd D_out k).val < D_out then (1 : Matrix (Fin D_out) (Fin D_out) ℝ) ⟨i.val, hi⟩ ⟨(Fin.natAdd D_out k).val, hk⟩ else 0) *
        (if hk : (Fin.natAdd D_out k).val < D_out then a ⟨(Fin.natAdd D_out k).val, hk⟩ else b ⟨(Fin.natAdd D_out k).val - D_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      simp
    rw [h1, h2, add_zero, Matrix.one_mulVec]
  · have h1 : (∑ k : Fin D_out,
        (if hk : (Fin.castAdd D_in k).val < D_out then (0 : ℝ) else B ⟨i.val - D_out, by omega⟩ ⟨(Fin.castAdd D_in k).val - D_out, by omega⟩) *
        (if hk : (Fin.castAdd D_in k).val < D_out then a ⟨(Fin.castAdd D_in k).val, hk⟩ else b ⟨(Fin.castAdd D_in k).val - D_out, by omega⟩)) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      simp
    have h2 : (∑ k : Fin D_in,
        (if hk : (Fin.natAdd D_out k).val < D_out then (0 : ℝ) else B ⟨i.val - D_out, by omega⟩ ⟨(Fin.natAdd D_out k).val - D_out, by omega⟩) *
        (if hk : (Fin.natAdd D_out k).val < D_out then a ⟨(Fin.natAdd D_out k).val, hk⟩ else b ⟨(Fin.natAdd D_out k).val - D_out, by omega⟩))
        = ∑ k : Fin D_in, B ⟨i.val - D_out, by omega⟩ k * b k := by
      refine Finset.sum_congr rfl fun k _ => ?_
      simp
    rw [h1, h2, zero_add]

private lemma innerFoldLift_id {D_out D_in : ℕ} :
    innerFoldLift (D_out := D_out) (gaugeFoldId D_in) = gaugeFoldId (D_out + D_in) := by
  unfold innerFoldLift gaugeFoldId
  congr 1
  · exact innerSlotLift_one_local
  · funext i; unfold concatVec; by_cases hi : i.val < D_out <;> simp [hi]

private lemma innerFoldLift_comp {D_out D_in : ℕ} (a b : GaugeFoldState D_in) :
    gaugeFoldComp (innerFoldLift (D_out := D_out) a) (innerFoldLift (D_out := D_out) b)
      = innerFoldLift (D_out := D_out) (gaugeFoldComp a b) := by
  unfold innerFoldLift gaugeFoldComp
  congr 1
  · exact innerSlotLift_mul_local a.R b.R
  · rw [innerSlotLift_mulVec_concat_local, concatVec_add_local, zero_add]

private lemma innerFoldLift_list {D_out D_in : ℕ} (w_in : List (GaugeFoldState D_in)) :
    gaugeFoldList (w_in.map (innerFoldLift (D_out := D_out)))
      = innerFoldLift (D_out := D_out) (gaugeFoldList w_in) := by
  induction w_in with
  | nil => exact innerFoldLift_id.symm
  | cons g rest ih =>
    simp only [List.map_cons, gaugeFoldList, ih, innerFoldLift_comp]

private lemma gaugeFoldList_isOrthogonal {D : ℕ} (w : List (GaugeFoldState D))
    (horth : ∀ g ∈ w, IsOrthogonal g.R) :
    IsOrthogonal (gaugeFoldList w).R := by
  induction w with
  | nil =>
    exact ⟨by simp [gaugeFoldList, gaugeFoldId], by simp [gaugeFoldList, gaugeFoldId]⟩
  | cons g rest ih =>
    have hg : IsOrthogonal g.R := horth g (by simp)
    have hrest : IsOrthogonal (gaugeFoldList rest).R := ih (fun x hx => horth x (by simp [hx]))
    simp only [gaugeFoldList, gaugeFoldComp]
    refine ⟨?_, ?_⟩
    · rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc g.Rᵀ, hg.1,
        Matrix.one_mul, hrest.1]
    · rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (gaugeFoldList rest).R,
        hrest.2, Matrix.one_mul, hg.2]

private lemma jointThinkingState_eq_concat {D_out m : ℕ} (h_out : Fin D_out → ℝ)
    {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀) (η : ℝ) (s : Fin m → ℝ) (T : ℕ) :
    jointThinkingState h_out p₀ η s T = concatVec h_out (oscAmpTraj p₀ η s T).ofLp := by
  induction T with
  | zero => rfl
  | succ t ih =>
    simp only [jointThinkingState, ih, gaugeFoldAction, oscStepFoldPacket, innerFoldLift]
    rw [innerSlotLift_mulVec_concat_local, concatVec_add_local, add_zero, add_zero]
    congr 1
    funext j
    have hcf_t := oscAmpTraj_closed_form hp₀ η s t
    have hcf_t1 := oscAmpTraj_closed_form hp₀ η s (t + 1)
    have hZt_pos : 0 < oscPartition p₀ η s t := oscPartition_pos hp₀ η s t
    have hZt1_pos : 0 < oscPartition p₀ η s (t + 1) := oscPartition_pos hp₀ η s (t + 1)
    have hZstep : (∑ k : Fin m, oscProbTraj p₀ η s t k * Real.exp (η * s k))
        = oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t := by
      simp_rw [hcf_t.2.2.1]
      have hpt : ∀ k : Fin m,
          p₀ k * Real.exp ((t : ℝ) * η * s k) / oscPartition p₀ η s t * Real.exp (η * s k)
          = (p₀ k * Real.exp (((t + 1 : ℕ) : ℝ) * η * s k)) / oscPartition p₀ η s t := fun k => by
        have hexp : Real.exp ((t : ℝ) * η * s k) * Real.exp (η * s k)
            = Real.exp (((t + 1 : ℕ) : ℝ) * η * s k) := by
          rw [← Real.exp_add]; congr 1; push_cast; ring
        rw [div_mul_eq_mul_div, mul_assoc, hexp]
      simp_rw [hpt, ← Finset.sum_div]
      rfl
    change (oscStepDiag p₀ η s t *ᵥ (oscAmpTraj p₀ η s t).ofLp) j = oscAmpTraj p₀ η s (t + 1) j
    rw [oscStepDiag, Matrix.mulVec_diagonal, hZstep]
    change (Real.exp (η * s j / 2) / Real.sqrt (oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t))
      * oscAmpTraj p₀ η s t j = oscAmpTraj p₀ η s (t + 1) j
    rw [hcf_t.2.1 j, hcf_t1.2.1 j]
    have hLHS_nn : 0 ≤ (Real.exp (η * s j / 2) / Real.sqrt (oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t)) *
        Real.sqrt (p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t) := by positivity
    have hRHS_nn : 0 ≤ Real.sqrt (p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s (t + 1)) :=
      Real.sqrt_nonneg _
    have hsq : ((Real.exp (η * s j / 2) / Real.sqrt (oscPartition p₀ η s (t + 1) / oscPartition p₀ η s t)) *
        Real.sqrt (p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t)) ^ 2
        = (Real.sqrt (p₀ j * Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) / oscPartition p₀ η s (t + 1))) ^ 2 := by
      rw [mul_pow, div_pow,
        Real.sq_sqrt (le_of_lt (div_pos hZt1_pos hZt_pos)),
        Real.sq_sqrt (le_of_lt (div_pos (mul_pos (hp₀.1 j) (Real.exp_pos _)) hZt_pos)),
        Real.sq_sqrt (le_of_lt (div_pos (mul_pos (hp₀.1 j) (Real.exp_pos _)) hZt1_pos))]
      have hexp : (Real.exp (η * s j / 2)) ^ 2 = Real.exp (η * s j) := by
        rw [sq, ← Real.exp_add]; congr 1; ring
      have hexp2 : Real.exp (η * s j) * Real.exp ((t : ℝ) * η * s j)
          = Real.exp (((t + 1 : ℕ) : ℝ) * η * s j) := by
        rw [← Real.exp_add]; congr 1; push_cast; ring
      rw [hexp, ← hexp2]
      field_simp [hZt_pos.ne', hZt1_pos.ne']
    nlinarith

/-! ### Modular Proof Lemmas for Theorem 2 -/

private lemma oscContPartition_pos {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (s : Fin m → ℝ) (τ : ℝ) : 0 < oscContPartition p₀ s τ := by
  obtain ⟨j₀, hj₀⟩ := isPosProb_nonempty hp₀
  unfold oscContPartition
  exact Finset.sum_pos (fun j _ => mul_pos (hp₀.1 j) (Real.exp_pos _)) ⟨j₀, hj₀⟩

private lemma oscContAmp_sq {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (s : Fin m → ℝ) (τ : ℝ) (j : Fin m) :
    (oscContAmp p₀ s τ j) ^ 2 = p₀ j * Real.exp (2 * τ * s j) / oscContPartition p₀ s τ := by
  have hZpos : 0 < oscContPartition p₀ s τ := oscContPartition_pos hp₀ s τ
  change (Real.sqrt (p₀ j) * Real.exp (τ * s j) / Real.sqrt (oscContPartition p₀ s τ)) ^ 2 = _
  rw [div_pow, mul_pow, Real.sq_sqrt (le_of_lt (hp₀.1 j)), Real.sq_sqrt (le_of_lt hZpos)]
  have hexp : (Real.exp (τ * s j)) ^ 2 = Real.exp (2 * τ * s j) := by
    rw [sq, ← Real.exp_add]; congr 1; ring
  rw [hexp]

private lemma norm_oscContAmp {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (s : Fin m → ℝ) (τ : ℝ) : ‖oscContAmp p₀ s τ‖ = 1 := by
  have hZpos : 0 < oscContPartition p₀ s τ := oscContPartition_pos hp₀ s τ
  have hsq : ‖oscContAmp p₀ s τ‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, euclideanSpace_inner_eq_dot]
    unfold dotProduct
    have hpt : ∀ j : Fin m, (oscContAmp p₀ s τ).ofLp j * (oscContAmp p₀ s τ).ofLp j
        = p₀ j * Real.exp (2 * τ * s j) / oscContPartition p₀ s τ := fun j => by
      rw [← sq]
      exact oscContAmp_sq hp₀ s τ j
    simp_rw [hpt, ← Finset.sum_div]
    exact div_self hZpos.ne'
  nlinarith [norm_nonneg (oscContAmp p₀ s τ)]

private lemma oscContAmp_stroboscopic {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (η : ℝ) (s : Fin m → ℝ) (t : ℕ) :
    oscContAmp p₀ s ((t : ℝ) * η / 2) = oscAmpTraj p₀ η s t := by
  have hZeq : oscContPartition p₀ s ((t : ℝ) * η / 2) = oscPartition p₀ η s t := by
    unfold oscContPartition oscPartition
    refine Finset.sum_congr rfl fun k _ => ?_
    congr 2; ring
  ext j
  have hcf := (oscAmpTraj_closed_form hp₀ η s t).2.1 j
  have hLHS_nn : 0 ≤ oscContAmp p₀ s ((t : ℝ) * η / 2) j := by
    change 0 ≤ Real.sqrt (p₀ j) * Real.exp (((t : ℝ) * η / 2) * s j) /
      Real.sqrt (oscContPartition p₀ s ((t : ℝ) * η / 2))
    positivity
  have hRHS_nn : 0 ≤ oscAmpTraj p₀ η s t j := by
    rw [hcf]; exact Real.sqrt_nonneg _
  have hsq : (oscContAmp p₀ s ((t : ℝ) * η / 2) j) ^ 2 = (oscAmpTraj p₀ η s t j) ^ 2 := by
    rw [oscContAmp_sq hp₀ s ((t : ℝ) * η / 2) j, hZeq]
    have hprob := (oscAmpTraj_closed_form hp₀ η s t).2.2.1 j
    change _ = oscProbTraj p₀ η s t j
    rw [hprob]
    congr 3; ring
  nlinarith

private lemma euclideanSpace_basis_sum {m : ℕ} (v : EuclideanSpace ℝ (Fin m)) :
    v = ∑ j : Fin m, (v j) • EuclideanSpace.single j (1 : ℝ) := by
  ext k
  simp only [WithLp.ofLp_sum, Finset.sum_apply, WithLp.ofLp_smul, Pi.smul_apply, smul_eq_mul]
  rw [Finset.sum_eq_single k]
  · simp
  · intro j _ hjk
    simp [hjk.symm]
  · intro h; exact absurd (Finset.mem_univ k) h

private lemma diagDrivePotential_hasGradientAt {m : ℕ} (s : Fin m → ℝ)
    (a : EuclideanSpace ℝ (Fin m)) :
    HasGradientAt (diagDrivePotential s) (diagDriveVec s a) a := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have he_in : ∀ (j : Fin m) (y : EuclideanSpace ℝ (Fin m)),
      inner ℝ (EuclideanSpace.single j (1 : ℝ)) y = y j := fun j y => by
    rw [euclideanSpace_inner_eq_dot]
    unfold dotProduct
    rw [Finset.sum_eq_single j]
    · simp
    · intro k _ hkj; simp [hkj]
    · intro h; exact absurd (Finset.mem_univ j) h
  have hpot_eq : diagDrivePotential s = fun y =>
      ∑ j : Fin m, ((1 / 2 : ℝ) * s j) * (inner ℝ (EuclideanSpace.single j (1 : ℝ)) y) ^ 2 := by
    funext y
    unfold diagDrivePotential
    rw [euclideanSpace_inner_eq_dot, dotProduct, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [he_in j y]
    change (1 / 2 : ℝ) * ((s j * y j) * y j) = (1 / 2 : ℝ) * s j * (y j) ^ 2
    ring
  have hterm : ∀ j : Fin m, HasFDerivAt
      (fun y : EuclideanSpace ℝ (Fin m) =>
        ((1 / 2 : ℝ) * s j) * (inner ℝ (EuclideanSpace.single j (1 : ℝ)) y) ^ 2)
      (InnerProductSpace.toDual ℝ (EuclideanSpace ℝ (Fin m))
        ((s j * a j) • EuclideanSpace.single j (1 : ℝ))) a := by
    intro j
    have hlin : HasFDerivAt (fun y : EuclideanSpace ℝ (Fin m) => inner ℝ (EuclideanSpace.single j (1 : ℝ)) y)
        (InnerProductSpace.toDual ℝ (EuclideanSpace ℝ (Fin m)) (EuclideanSpace.single j (1 : ℝ))) a :=
      (InnerProductSpace.toDual ℝ (EuclideanSpace ℝ (Fin m)) (EuclideanSpace.single j (1 : ℝ))).hasFDerivAt
    have hsq := (hasDerivAt_pow 2 (inner ℝ (EuclideanSpace.single j (1 : ℝ)) a)).comp_hasFDerivAt a hlin
    have hsm := hsq.const_smul ((1 / 2 : ℝ) * s j)
    convert hsm using 1
    ext y
    simp only [map_smul, ContinuousLinearMap.smul_apply, smul_eq_mul,
      InnerProductSpace.toDual_apply_apply, he_in j a, he_in j y]
    ring
  have hsum := HasFDerivAt.fun_sum (u := (Finset.univ : Finset (Fin m))) (fun j _ => hterm j)
  rw [hpot_eq]
  convert hsum using 1
  rw [← map_sum]
  congr 1
  exact euclideanSpace_basis_sum (diagDriveVec s a)

private lemma oscContAmp_coord_hasDerivAt {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (s : Fin m → ℝ) (τ : ℝ) (j : Fin m) :
    HasDerivAt (fun u => oscContAmp p₀ s u j)
      ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) j) τ := by
  have hZpos : 0 < oscContPartition p₀ s τ := oscContPartition_pos hp₀ s τ
  have hsqZpos : 0 < Real.sqrt (oscContPartition p₀ s τ) := Real.sqrt_pos.mpr hZpos
  have hZderiv : HasDerivAt (oscContPartition p₀ s)
      (∑ k : Fin m, p₀ k * (Real.exp (2 * τ * s k) * (2 * s k))) τ := by
    unfold oscContPartition
    refine HasDerivAt.fun_sum fun k _ => ?_
    have hlin : HasDerivAt (fun u : ℝ => 2 * u * s k) (2 * s k) τ := by
      simpa using ((hasDerivAt_id τ).const_mul (2 : ℝ)).mul_const (s k)
    exact ((Real.hasDerivAt_exp (2 * τ * s k)).comp τ hlin).const_mul (p₀ k)
  have hZprime_eq : (∑ k : Fin m, p₀ k * (Real.exp (2 * τ * s k) * (2 * s k)))
      = 2 * oscContPartition p₀ s τ * inner ℝ (diagDriveVec s (oscContAmp p₀ s τ)) (oscContAmp p₀ s τ) := by
    rw [euclideanSpace_inner_eq_dot, dotProduct, Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    have hsqk : (oscContAmp p₀ s τ).ofLp k * (oscContAmp p₀ s τ).ofLp k
        = p₀ k * Real.exp (2 * τ * s k) / oscContPartition p₀ s τ := by
      rw [← sq]; exact oscContAmp_sq hp₀ s τ k
    have hterm : (diagDriveVec s (oscContAmp p₀ s τ)).ofLp k * (oscContAmp p₀ s τ).ofLp k
        = s k * (p₀ k * Real.exp (2 * τ * s k) / oscContPartition p₀ s τ) := by
      change (s k * (oscContAmp p₀ s τ).ofLp k) * (oscContAmp p₀ s τ).ofLp k = _
      rw [mul_assoc, hsqk]
    rw [hterm]
    field_simp [hZpos.ne']
  have hsqZderiv : HasDerivAt (fun u => Real.sqrt (oscContPartition p₀ s u))
      (Real.sqrt (oscContPartition p₀ s τ) *
        inner ℝ (diagDriveVec s (oscContAmp p₀ s τ)) (oscContAmp p₀ s τ)) τ := by
    have h1 := (Real.hasDerivAt_sqrt hZpos.ne').comp τ hZderiv
    convert h1 using 1
    rw [hZprime_eq]
    field_simp [hsqZpos.ne']
    rw [Real.sq_sqrt (le_of_lt hZpos)]
    ring
  have hnum_deriv : HasDerivAt (fun u => Real.sqrt (p₀ j) * Real.exp (u * s j))
      (s j * (Real.sqrt (p₀ j) * Real.exp (τ * s j))) τ := by
    have hlin : HasDerivAt (fun u : ℝ => u * s j) (s j) τ := by
      simpa using (hasDerivAt_id τ).mul_const (s j)
    have h1 := ((Real.hasDerivAt_exp (τ * s j)).comp τ hlin).const_mul (Real.sqrt (p₀ j))
    convert h1 using 1; ring
  have hdiv := hnum_deriv.div hsqZderiv hsqZpos.ne'
  convert hdiv using 1
  unfold tangentProj
  change s j * (Real.sqrt (p₀ j) * Real.exp (τ * s j) / Real.sqrt (oscContPartition p₀ s τ)) -
      inner ℝ (diagDriveVec s (oscContAmp p₀ s τ)) (oscContAmp p₀ s τ) *
        (Real.sqrt (p₀ j) * Real.exp (τ * s j) / Real.sqrt (oscContPartition p₀ s τ)) = _
  field_simp [hsqZpos.ne']

private lemma oscContAmp_hasDerivAt {m : ℕ} {p₀ : Fin m → ℝ} (hp₀ : IsPosProb p₀)
    (s : Fin m → ℝ) (τ : ℝ) :
    HasDerivAt (oscContAmp p₀ s)
      (tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) τ := by
  have hsum : HasDerivAt
      (fun u => ∑ j : Fin m, (oscContAmp p₀ s u j) • EuclideanSpace.single j (1 : ℝ))
      (∑ j : Fin m, ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) j) •
        EuclideanSpace.single j (1 : ℝ)) τ :=
    HasDerivAt.fun_sum fun j _ =>
      (oscContAmp_coord_hasDerivAt hp₀ s τ j).smul_const (EuclideanSpace.single j (1 : ℝ))
  have hfun : (fun u => ∑ j : Fin m, (oscContAmp p₀ s u j) • EuclideanSpace.single j (1 : ℝ))
      = oscContAmp p₀ s := funext fun u => (euclideanSpace_basis_sum (oscContAmp p₀ s u)).symm
  rw [hfun, ← euclideanSpace_basis_sum] at hsum
  exact hsum

private lemma norm_fin4ToQuat (a : EuclideanSpace ℝ (Fin 4)) (ha : ‖a‖ = 1) :
    ‖fin4ToQuat a‖ = 1 := by
  apply quat_norm_eq_one_of_normSq
  have hsq : ‖a‖ ^ 2 = 1 := by rw [ha]; norm_num
  rw [← real_inner_self_eq_norm_sq, euclideanSpace_inner_eq_dot] at hsq
  simp only [fin4ToQuat, Quaternion.normSq_def']
  simp only [dotProduct, Fin.sum_univ_four] at hsq
  linarith

private def quatE2 : ℍ := ⟨0, 0, 1, 0⟩
private def quatE3 : ℍ := ⟨0, 0, 0, 1⟩

private lemma thm2_part_a_lohe_rooting :
    (∀ {m : ℕ} (p₀ s : Fin m → ℝ) (η : ℝ), IsPosProb p₀ →
      (∀ τ : ℝ, ‖oscContAmp p₀ s τ‖ = 1) ∧
      (∀ t : ℕ, oscContAmp p₀ s ((t : ℝ) * η / 2) = oscAmpTraj p₀ η s t) ∧
      (∀ τ : ℝ, HasGradientAt (diagDrivePotential s) (diagDriveVec s (oscContAmp p₀ s τ))
        (oscContAmp p₀ s τ)) ∧
      (∀ τ : ℝ, InnerProductSpace.IsConstrainedGradientFor (diagDrivePotential s)
        (oscContAmp p₀ s τ) (tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ)))) ∧
      (∀ τ : ℝ, HasDerivAt (oscContAmp p₀ s)
        (tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) τ)) ∧
    (∀ (p₀ s : Fin 4 → ℝ) (η : ℝ), IsPosProb p₀ →
      (∀ τ : ℝ, ‖oscContQuat p₀ s τ‖ = 1) ∧
      (∀ t : ℕ, oscContQuat p₀ s ((t : ℝ) * η / 2) = fin4ToQuat (oscAmpTraj p₀ η s t)) ∧
      (∀ τ : ℝ, HasDerivAt (oscContQuat p₀ s)
        (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))) τ)) := by
  refine ⟨fun p₀ s η hp₀ => ?_, fun p₀ s η hp₀ => ?_⟩
  · refine ⟨fun τ => norm_oscContAmp hp₀ s τ,
      fun t => oscContAmp_stroboscopic hp₀ η s t,
      fun τ => diagDrivePotential_hasGradientAt s (oscContAmp p₀ s τ),
      fun τ => ?_,
      fun τ => oscContAmp_hasDerivAt hp₀ s τ⟩
    rw [tangentProj_eq_projTangent]
    exact InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere
      (norm_oscContAmp hp₀ s τ) (diagDrivePotential_hasGradientAt s (oscContAmp p₀ s τ))
  · refine ⟨fun τ => norm_fin4ToQuat (oscContAmp p₀ s τ) (norm_oscContAmp hp₀ s τ),
      fun t => by unfold oscContQuat; rw [oscContAmp_stroboscopic hp₀ η s t],
      fun τ => ?_⟩
    set q := oscContQuat p₀ s τ
    have hq_norm : ‖q‖ = 1 := norm_fin4ToQuat (oscContAmp p₀ s τ) (norm_oscContAmp hp₀ s τ)
    have hqq : inner ℝ q q = 1 := by rw [real_inner_self_eq_norm_sq, hq_norm]; norm_num
    have hd0 := (oscContAmp_coord_hasDerivAt hp₀ s τ 0).smul_const (1 : ℍ)
    have hd1 := (oscContAmp_coord_hasDerivAt hp₀ s τ 1).smul_const SpineSU2.qI
    have hd2 := (oscContAmp_coord_hasDerivAt hp₀ s τ 2).smul_const quatE2
    have hd3 := (oscContAmp_coord_hasDerivAt hp₀ s τ 3).smul_const quatE3
    have hsum : HasDerivAt
        (fun u =>
          (oscContAmp p₀ s u 0) • (1 : ℍ) +
          (oscContAmp p₀ s u 1) • SpineSU2.qI +
          (oscContAmp p₀ s u 2) • quatE2 +
          (oscContAmp p₀ s u 3) • quatE3)
        (((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 0) • (1 : ℍ) +
          ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 1) • SpineSU2.qI +
          ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 2) • quatE2 +
          ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 3) • quatE3) τ :=
      ((hd0.add hd1).add hd2).add hd3
    have hfun : (fun u =>
        (oscContAmp p₀ s u 0) • (1 : ℍ) +
        (oscContAmp p₀ s u 1) • SpineSU2.qI +
        (oscContAmp p₀ s u 2) • quatE2 +
        (oscContAmp p₀ s u 3) • quatE3) = oscContQuat p₀ s := by
      funext u; ext <;> simp [oscContQuat, fin4ToQuat, SpineSU2.qI, quatE2, quatE3]
    rw [hfun] at hsum
    have hin_eq : inner ℝ (diagDriveQuat s q) q
        = inner ℝ (diagDriveVec s (oscContAmp p₀ s τ)) (oscContAmp p₀ s τ) := by
      rw [euclideanSpace_inner_eq_dot, dotProduct, Fin.sum_univ_four]
      simp [q, oscContQuat, fin4ToQuat, diagDriveQuat, diagDriveVec, Quaternion.inner_def]
    have hrhs_eq :
        ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 0) • (1 : ℍ) +
        ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 1) • SpineSU2.qI +
        ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 2) • quatE2 +
        ((tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) 3) • quatE3
        = loheRHS q (-diagDriveQuat s q) := by
      rw [loheRHS_eq_neg_tangentProj hqq]
      unfold tangentProj
      rw [inner_neg_left, neg_smul, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg, hin_eq]
      ext <;> simp [q, oscContQuat, fin4ToQuat, diagDriveQuat, diagDriveVec, SpineSU2.qI, quatE2, quatE3]
    rwa [hrhs_eq] at hsum

private lemma thm2_part_a {m D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ)
    (p₀ : Fin m → ℝ) (w r : Fin m) (Δ η : ℝ)
    (hp₀ : IsPosProb p₀) (hη : 0 < η) (hgap : HasSpectralGap (candidateDrive q_in cand) w r Δ) :
    let s := candidateDrive q_in cand
    (∀ j, candidateBondEnergy q_in (cand j) = -dotProduct q_in (cand j) ∧
      s j = dotProduct q_in (cand j)) ∧
    (∀ t, ‖oscAmpTraj p₀ η s t‖ = 1 ∧
      IsPosProb (oscProbTraj p₀ η s t) ∧
      (∀ j, oscProbTraj p₀ η s t j =
        p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t) ∧
      0 < oscProbTraj p₀ η s t w ∧ oscProbTraj p₀ η s t w < 1) ∧
    (∀ t (k : Fin m), k ≠ w →
      oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
        = (p₀ w / p₀ k) * Real.exp ((t : ℝ) * η * (s w - s k)) ∧
      oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k
        = Real.exp (η * (s w - s k)) * (oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k) ∧
      oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
        < oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k) ∧
    (∀ t, oscProbTraj p₀ η s t w < oscProbTraj p₀ η s (t + 1) w) ∧
    (∀ t₁ t₂, t₁ < t₂ → oscProbTraj p₀ η s t₁ w < oscProbTraj p₀ η s t₂ w) ∧
    Tendsto (fun t => oscProbTraj p₀ η s t w) atTop (nhds 1) ∧
    (∀ k : Fin m, k ≠ w → Tendsto (fun t => oscProbTraj p₀ η s t k) atTop (nhds 0)) ∧
    (∀ ε : ℝ, 0 < ε → ε < 1 → ∃ T_halt : ℕ, ∀ t ≥ T_halt, 1 - ε ≤ oscProbTraj p₀ η s t w) ∧
    (∀ t, meanCandidateEnergy q_in cand (oscProbTraj p₀ η s (t + 1))
      < meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t)) ∧
    Tendsto (fun t => meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t)) atTop
      (nhds (candidateBondEnergy q_in (cand w))) ∧
    (∀ (E_ceil ρ : ℝ), 0 < ρ →
      let C := thinkingCoherenceCapital q_in cand E_ceil ρ
      (∀ t, C (oscProbTraj p₀ η s t) < C (oscProbTraj p₀ η s (t + 1))) ∧
      (∀ t, CapitalLegal C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))) ∧
      (∀ t, CertifiedStep C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))) ∧
      (∀ T : ℕ, ∑ t ∈ Finset.range T,
          production C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))
        = C (oscProbTraj p₀ η s T) - C p₀) ∧
      ((∀ j, candidateBondEnergy q_in (cand j) < E_ceil) →
        ∀ t, 0 < C (oscProbTraj p₀ η s t))) := by
  dsimp only
  set s := candidateDrive q_in cand
  have hbond : ∀ j, candidateBondEnergy q_in (cand j) = -dotProduct q_in (cand j) ∧
      s j = dotProduct q_in (cand j) :=
    fun j => ⟨candidateBondEnergy_eq q_in (cand j), candidateDrive_eq q_in cand j⟩
  have hinv : ∀ t, ‖oscAmpTraj p₀ η s t‖ = 1 ∧
      IsPosProb (oscProbTraj p₀ η s t) ∧
      (∀ j, oscProbTraj p₀ η s t j =
        p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t) ∧
      0 < oscProbTraj p₀ η s t w ∧ oscProbTraj p₀ η s t w < 1 := by
    intro t
    obtain ⟨hn, _, hp, hpos⟩ := oscAmpTraj_closed_form hp₀ η s t
    have hpw_lt1 : oscProbTraj p₀ η s t w < 1 := by
      have hsum := hpos.2
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
      have hr_mem : r ∈ Finset.univ.erase w := Finset.mem_erase.mpr ⟨hgap.1.symm, Finset.mem_univ r⟩
      have hr_le : oscProbTraj p₀ η s t r ≤ ∑ k ∈ Finset.univ.erase w, oscProbTraj p₀ η s t k :=
        Finset.single_le_sum (fun k _ => le_of_lt (hpos.1 k)) hr_mem
      linarith [hpos.1 r]
    exact ⟨hn, hpos, hp, hpos.1 w, hpw_lt1⟩
  have hratio : ∀ t (k : Fin m), k ≠ w →
      oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
        = (p₀ w / p₀ k) * Real.exp ((t : ℝ) * η * (s w - s k)) ∧
      oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k
        = Real.exp (η * (s w - s k)) * (oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k) ∧
      oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
        < oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k := by
    intro t k hkw
    have hZt_pos : 0 < oscPartition p₀ η s t := oscPartition_pos hp₀ η s t
    have hZt1_pos : 0 < oscPartition p₀ η s (t + 1) := oscPartition_pos hp₀ η s (t + 1)
    have hr_t : oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
        = (p₀ w / p₀ k) * Real.exp ((t : ℝ) * η * (s w - s k)) := by
      rw [(hinv t).2.2.1 w, (hinv t).2.2.1 k, div_div_div_cancel_right₀ hZt_pos.ne',
        mul_div_mul_comm, ← Real.exp_sub]
      congr 2; ring
    have hr_t1 : oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k
        = (p₀ w / p₀ k) * Real.exp (((t + 1 : ℕ) : ℝ) * η * (s w - s k)) := by
      rw [(hinv (t + 1)).2.2.1 w, (hinv (t + 1)).2.2.1 k, div_div_div_cancel_right₀ hZt1_pos.ne',
        mul_div_mul_comm, ← Real.exp_sub]
      congr 2; ring
    have hstep : oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k
        = Real.exp (η * (s w - s k)) * (oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k) := by
      rw [hr_t, hr_t1]
      have hexp : Real.exp (η * (s w - s k)) * Real.exp ((t : ℝ) * η * (s w - s k))
          = Real.exp (((t + 1 : ℕ) : ℝ) * η * (s w - s k)) := by
        rw [← Real.exp_add]; congr 1; push_cast; ring
      rw [← hexp]; ring
    have hdiff_pos : 0 < s w - s k := by linarith [hgap.2.1, hgap.2.2.1, hgap.2.2.2 k hkw]
    have hfac_gt1 : 1 < Real.exp (η * (s w - s k)) := Real.one_lt_exp_iff.mpr (mul_pos hη hdiff_pos)
    have hr_pos : 0 < oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k :=
      div_pos ((hinv t).2.1.1 w) ((hinv t).2.1.1 k)
    exact ⟨hr_t, hstep, by rw [hstep]; nlinarith⟩
  have hwin_step : ∀ t, oscProbTraj p₀ η s t w < oscProbTraj p₀ η s (t + 1) w :=
    fun t => oscProbTraj_winner_strict_ascent hp₀ hη hgap t
  have hwin_mono : StrictMono (fun t => oscProbTraj p₀ η s t w) :=
    strictMono_nat_of_lt_succ hwin_step
  have hhalt : ∀ ε : ℝ, 0 < ε → ε < 1 → ∃ T_halt : ℕ, ∀ t ≥ T_halt, 1 - ε ≤ oscProbTraj p₀ η s t w :=
    fun ε hε0 hε1 => ⟨settlingTime p₀ η s w ε, (settlingTime_bounds hp₀ hη hgap hε0 hε1).1⟩
  have htend_w : Tendsto (fun t => oscProbTraj p₀ η s t w) atTop (nhds 1) := by
    rw [Metric.tendsto_atTop]
    intro ε hε
    set ε' := min (ε / 2) (1 / 2)
    have hε'0 : 0 < ε' := lt_min (half_pos hε) (by norm_num)
    have hε'1 : ε' < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
    obtain ⟨T_halt, hT⟩ := hhalt ε' hε'0 hε'1
    refine ⟨T_halt, fun t ht => ?_⟩
    rw [Real.dist_eq, abs_of_neg (sub_neg.mpr (hinv t).2.2.2.2)]
    have h1 := hT t ht
    have h2 : ε' ≤ ε / 2 := min_le_left _ _
    linarith
  have htend_k : ∀ k : Fin m, k ≠ w → Tendsto (fun t => oscProbTraj p₀ η s t k) atTop (nhds 0) := by
    intro k hkw
    have h0 : Tendsto (fun t => 1 - oscProbTraj p₀ η s t w) atTop (nhds 0) := by
      simpa [sub_self] using (tendsto_const_nhds (x := (1 : ℝ))).sub htend_w
    refine squeeze_zero (fun t => le_of_lt ((hinv t).2.1.1 k)) (fun t => ?_) h0
    have hsum := (hinv t).2.1.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
    have hk_mem : k ∈ Finset.univ.erase w := Finset.mem_erase.mpr ⟨hkw, Finset.mem_univ k⟩
    have hk_le : oscProbTraj p₀ η s t k ≤ ∑ j ∈ Finset.univ.erase w, oscProbTraj p₀ η s t j :=
      Finset.single_le_sum (fun j _ => le_of_lt ((hinv t).2.1.1 j)) hk_mem
    linarith
  have hmean_eq : ∀ p : Fin m → ℝ, meanCandidateEnergy q_in cand p = -∑ j : Fin m, p j * s j := by
    intro p
    unfold meanCandidateEnergy
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [s, candidateDrive]
  have hmean_desc : ∀ t, meanCandidateEnergy q_in cand (oscProbTraj p₀ η s (t + 1))
      < meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t) := by
    intro t
    rw [hmean_eq, hmean_eq, neg_lt_neg_iff]
    exact oscProbTraj_strict_mean_drive_ascent hp₀ hη hgap t
  have hmean_tend : Tendsto (fun t => meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t)) atTop
      (nhds (candidateBondEnergy q_in (cand w))) := by
    unfold meanCandidateEnergy
    have hlim : Tendsto (fun t => ∑ j : Fin m, oscProbTraj p₀ η s t j * candidateBondEnergy q_in (cand j))
        atTop (nhds (∑ j : Fin m, (if j = w then (1 : ℝ) else 0) * candidateBondEnergy q_in (cand j))) := by
      refine tendsto_finsetSum Finset.univ fun j _ => ?_
      by_cases hjw : j = w
      · subst hjw; simpa using htend_w.mul tendsto_const_nhds
      · simpa [hjw] using (htend_k j hjw).mul tendsto_const_nhds
    have hsum_eq : (∑ j : Fin m, (if j = w then (1 : ℝ) else 0) * candidateBondEnergy q_in (cand j))
        = candidateBondEnergy q_in (cand w) := by
      rw [Finset.sum_eq_single w]
      · simp
      · intro j _ hjw; simp [hjw]
      · intro h'; exact absurd (Finset.mem_univ w) h'
    rwa [hsum_eq] at hlim
  have hcap : ∀ (E_ceil ρ : ℝ), 0 < ρ →
      let C := thinkingCoherenceCapital q_in cand E_ceil ρ
      (∀ t, C (oscProbTraj p₀ η s t) < C (oscProbTraj p₀ η s (t + 1))) ∧
      (∀ t, CapitalLegal C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))) ∧
      (∀ t, CertifiedStep C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))) ∧
      (∀ T : ℕ, ∑ t ∈ Finset.range T,
          production C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))
        = C (oscProbTraj p₀ η s T) - C p₀) ∧
      ((∀ j, candidateBondEnergy q_in (cand j) < E_ceil) →
        ∀ t, 0 < C (oscProbTraj p₀ η s t)) := by
    intro E_ceil ρ hρ
    dsimp only
    set C := thinkingCoherenceCapital q_in cand E_ceil ρ
    have hC_lt : ∀ t, C (oscProbTraj p₀ η s t) < C (oscProbTraj p₀ η s (t + 1)) := by
      intro t
      unfold C thinkingCoherenceCapital energyReserveCapital capital
      exact mul_lt_mul_of_pos_right (sub_lt_sub_left (hmean_desc t) E_ceil) hρ
    have hlegal : ∀ t, CapitalLegal C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1)) :=
      fun t => le_of_lt (hC_lt t)
    have hcert : ∀ t, CertifiedStep C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1)) :=
      fun t => CertifiedStep.commit (hlegal t)
    have htele : ∀ T : ℕ, ∑ t ∈ Finset.range T,
          production C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))
        = C (oscProbTraj p₀ η s T) - C p₀ := by
      intro T
      have hp0_eq : oscProbTraj p₀ η s 0 = p₀ := by
        funext j
        have h := (hinv 0).2.2.1 j
        have hZ0 : oscPartition p₀ η s 0 = 1 := by simp [oscPartition, hp₀.2]
        simpa [hZ0] using h
      induction T with
      | zero => simp [hp0_eq]
      | succ T ih =>
        rw [Finset.sum_range_succ, ih]
        unfold production; ring
    have hC_pos : (∀ j, candidateBondEnergy q_in (cand j) < E_ceil) →
        ∀ t, 0 < C (oscProbTraj p₀ η s t) := by
      intro hlt t
      unfold C thinkingCoherenceCapital energyReserveCapital capital
      have hpos := (hinv t).2.1
      obtain ⟨j₀, hj₀⟩ := isPosProb_nonempty hpos
      have hmean_lt : meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t) < E_ceil := by
        unfold meanCandidateEnergy
        have hsum_lt : (∑ j : Fin m, oscProbTraj p₀ η s t j * candidateBondEnergy q_in (cand j))
            < ∑ j : Fin m, oscProbTraj p₀ η s t j * E_ceil :=
          Finset.sum_lt_sum (fun j _ => mul_le_mul_of_nonneg_left (le_of_lt (hlt j)) (le_of_lt (hpos.1 j)))
            ⟨j₀, hj₀, mul_lt_mul_of_pos_left (hlt j₀) (hpos.1 j₀)⟩
        rw [← Finset.sum_mul, hpos.2, one_mul] at hsum_lt
        exact hsum_lt
      exact mul_pos (sub_pos.mpr hmean_lt) hρ
    exact ⟨hC_lt, hlegal, hcert, htele, hC_pos⟩
  exact ⟨hbond, hinv, hratio, hwin_step, fun _ _ hlt => hwin_mono hlt,
    htend_w, htend_k, hhalt, hmean_desc, hmean_tend, hcap⟩

private lemma thm2_part_b2a {m_e m_h D_e D_h : ℕ}
    (q_e : Fin D_e → ℝ) (cand_e : Fin m_e → Fin D_e → ℝ) (p_e : Fin m_e → ℝ) (w_e r_e : Fin m_e)
    (q_h : Fin D_h → ℝ) (cand_h : Fin m_h → Fin D_h → ℝ) (p_h : Fin m_h → ℝ) (w_h r_h : Fin m_h)
    (Δ_easy Δ_hard η : ℝ)
    (hp_e : IsPosProb p_e) (hp_h : IsPosProb p_h) (hη : 0 < η)
    (hgap_e : HasSpectralGap (candidateDrive q_e cand_e) w_e r_e Δ_easy)
    (hgap_h : HasSpectralGap (candidateDrive q_h cand_h) w_h r_h Δ_hard)
    (hΔ_lt : Δ_hard < Δ_easy) :
    let s_e := candidateDrive q_e cand_e
    let s_h := candidateDrive q_h cand_h
    (∀ ε : ℝ, 0 < ε → ε < 1 →
      max 0 (settleTimeUpperReal p_e w_e η Δ_easy ε) + 1
        ≤ settleTimeLowerReal p_h w_h r_h η Δ_hard ε →
      settlingTime p_e η s_e w_e ε < settlingTime p_h η s_h w_h ε) ∧
    (∃ ε₀ : ℝ, 0 < ε₀ ∧ ε₀ < 1 ∧ ∀ ε : ℝ, 0 < ε → ε < ε₀ →
      settlingTime p_e η s_e w_e ε < settlingTime p_h η s_h w_h ε) := by
  dsimp only
  set s_e := candidateDrive q_e cand_e
  set s_h := candidateDrive q_h cand_h
  have hsep_crit : ∀ ε : ℝ, 0 < ε → ε < 1 →
      max 0 (settleTimeUpperReal p_e w_e η Δ_easy ε) + 1
        ≤ settleTimeLowerReal p_h w_h r_h η Δ_hard ε →
      settlingTime p_e η s_e w_e ε < settlingTime p_h η s_h w_h ε := by
    intro ε hε0 hε1 hcond
    have hbe := settlingTime_bounds hp_e hη hgap_e hε0 hε1
    have hbh := settlingTime_bounds hp_h hη hgap_h hε0 hε1
    have hlt_real : (settlingTime p_e η s_e w_e ε : ℝ) < (settlingTime p_h η s_h w_h ε : ℝ) :=
      lt_of_lt_of_le hbe.2.2.2.1 (le_trans hcond hbh.2.2.2.2.1)
    exact_mod_cast hlt_real
  refine ⟨hsep_crit, ?_⟩
  have hΔh_pos : 0 < Δ_hard := hgap_h.2.1
  have hΔe_pos : 0 < Δ_easy := hgap_e.2.1
  have hηΔh : 0 < η * Δ_hard := mul_pos hη hΔh_pos
  have hηΔe : 0 < η * Δ_easy := mul_pos hη hΔe_pos
  have hcoeff_pos : 0 < 1 / (η * Δ_hard) - 1 / (η * Δ_easy) := by
    rw [sub_pos, one_div_lt_one_div hηΔe hηΔh]
    exact mul_lt_mul_of_pos_left hΔ_lt hη
  have h1pe : 0 < 1 - p_e w_e := by
    have hsum := hp_e.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w_e)] at hsum
    have hr_mem : r_e ∈ Finset.univ.erase w_e :=
      Finset.mem_erase.mpr ⟨hgap_e.1.symm, Finset.mem_univ r_e⟩
    have hr_le : p_e r_e ≤ ∑ k ∈ Finset.univ.erase w_e, p_e k :=
      Finset.single_le_sum (fun k _ => le_of_lt (hp_e.1 k)) hr_mem
    linarith [hp_e.1 r_e]
  set a_e := Real.log ((1 - p_e w_e) / p_e w_e)
  set a_h := Real.log (p_h r_h / p_h w_h)
  set K := max (max 0 (-a_e))
    ((1 + a_e / (η * Δ_easy) - a_h / (η * Δ_hard)) / (1 / (η * Δ_hard) - 1 / (η * Δ_easy)) + 1)
  set ε₀ := 1 / (Real.exp K + 2)
  have hε₀_pos : 0 < ε₀ := div_pos one_pos (by linarith [Real.exp_pos K])
  have hε₀_lt1 : ε₀ < 1 := by
    rw [div_lt_one (by linarith [Real.exp_pos K])]
    linarith [Real.exp_pos K]
  refine ⟨ε₀, hε₀_pos, hε₀_lt1, fun ε hε0 hε_lt => ?_⟩
  have hε1 : ε < 1 := lt_trans hε_lt hε₀_lt1
  have h1ε : 0 < 1 - ε := by linarith
  have hodds_gt : Real.exp K < (1 - ε) / ε := by
    have hden_pos : 0 < Real.exp K + 2 := by linarith [Real.exp_pos K]
    have h1 : ε * (Real.exp K + 2) < 1 := (lt_div_iff₀ hden_pos).mp hε_lt
    rw [lt_div_iff₀ hε0]
    linarith [Real.exp_pos K]
  have hL_gt : K < Real.log ((1 - ε) / ε) := by
    have h := Real.log_lt_log (Real.exp_pos K) hodds_gt
    rwa [Real.log_exp] at h
  have hL_ge_ae : 0 ≤ a_e + Real.log ((1 - ε) / ε) := by
    have h1 : -a_e ≤ K := le_trans (le_max_right 0 (-a_e)) (le_max_left _ _)
    linarith
  have hτe_eq : settleTimeUpperReal p_e w_e η Δ_easy ε
      = (a_e + Real.log ((1 - ε) / ε)) / (η * Δ_easy) := by
    unfold settleTimeUpperReal
    rw [Real.log_mul (div_pos h1pe (hp_e.1 w_e)).ne' (div_pos h1ε hε0).ne']
  have hτh_eq : settleTimeLowerReal p_h w_h r_h η Δ_hard ε
      = (a_h + Real.log ((1 - ε) / ε)) / (η * Δ_hard) := by
    unfold settleTimeLowerReal
    rw [Real.log_mul (div_pos (hp_h.1 r_h) (hp_h.1 w_h)).ne' (div_pos h1ε hε0).ne']
  have hτe_nn : 0 ≤ settleTimeUpperReal p_e w_e η Δ_easy ε := by
    rw [hτe_eq]; exact div_nonneg hL_ge_ae (le_of_lt hηΔe)
  apply hsep_crit ε hε0 hε1
  rw [max_eq_right hτe_nn, hτe_eq, hτh_eq]
  have hK_ge : (1 + a_e / (η * Δ_easy) - a_h / (η * Δ_hard)) /
      (1 / (η * Δ_hard) - 1 / (η * Δ_easy)) < Real.log ((1 - ε) / ε) := by
    have h1 := le_max_right (max 0 (-a_e))
      ((1 + a_e / (η * Δ_easy) - a_h / (η * Δ_hard)) / (1 / (η * Δ_hard) - 1 / (η * Δ_easy)) + 1)
    linarith
  have hmul := (div_lt_iff₀ hcoeff_pos).mp hK_ge
  have hsplit_e : (a_e + Real.log ((1 - ε) / ε)) / (η * Δ_easy)
      = a_e / (η * Δ_easy) + Real.log ((1 - ε) / ε) * (1 / (η * Δ_easy)) := by ring
  have hsplit_h : (a_h + Real.log ((1 - ε) / ε)) / (η * Δ_hard)
      = a_h / (η * Δ_hard) + Real.log ((1 - ε) / ε) * (1 / (η * Δ_hard)) := by ring
  rw [hsplit_e, hsplit_h]
  linarith

private lemma thm2_part_b3 {m : ℕ} (p₀ : Fin m → ℝ) (w r : Fin m) (η ε : ℝ)
    (hp₀ : IsPosProb p₀) (hwr : w ≠ r) (hη : 0 < η) (hε0 : 0 < ε) (hε1 : ε < 1)
    (hthresh : p₀ w / (p₀ w + p₀ r) < 1 - ε) :
    let c_lo := Real.log ((p₀ r / p₀ w) * ((1 - ε) / ε)) / η
    let c_hi := Real.log (((1 - p₀ w) / p₀ w) * ((1 - ε) / ε)) / η
    0 < c_lo ∧ c_lo ≤ c_hi ∧
    (∀ {D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ) (Δ : ℝ),
      HasSpectralGap (candidateDrive q_in cand) w r Δ →
      let T_star := settlingTime p₀ η (candidateDrive q_in cand) w ε
      c_lo / Δ ≤ (T_star : ℝ) ∧ (T_star : ℝ) < c_hi / Δ + 1 ∧
      c_lo ≤ Δ * (T_star : ℝ) ∧ Δ * (T_star : ℝ) < c_hi + Δ) ∧
    (∀ {D_in : ℕ} (q_fam : ℝ → Fin D_in → ℝ) (cand_fam : ℝ → Fin m → Fin D_in → ℝ),
      (∀ Δ : ℝ, 0 < Δ → HasSpectralGap (candidateDrive (q_fam Δ) (cand_fam Δ)) w r Δ) →
      Tendsto (fun Δ : ℝ =>
        (settlingTime p₀ η (candidateDrive (q_fam Δ) (cand_fam Δ)) w ε : ℝ))
        (nhdsWithin 0 (Set.Ioi 0)) atTop) ∧
    (∀ Δ : ℝ, 0 < Δ →
      HasSpectralGap (candidateDrive (![1] : Fin 1 → ℝ) (gapFamilyCand w Δ)) w r Δ) := by
  dsimp only
  set c_lo := Real.log ((p₀ r / p₀ w) * ((1 - ε) / ε)) / η
  set c_hi := Real.log (((1 - p₀ w) / p₀ w) * ((1 - ε) / ε)) / η
  have h1ε : 0 < 1 - ε := by linarith
  have hpr_le : p₀ r ≤ 1 - p₀ w := by
    have hsum := hp₀.2
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ w)] at hsum
    have hr_mem : r ∈ Finset.univ.erase w := Finset.mem_erase.mpr ⟨hwr.symm, Finset.mem_univ r⟩
    have h1 : p₀ r ≤ ∑ k ∈ Finset.univ.erase w, p₀ k :=
      Finset.single_le_sum (fun k _ => le_of_lt (hp₀.1 k)) hr_mem
    linarith
  have hgt1 : 1 < (p₀ r / p₀ w) * ((1 - ε) / ε) := by
    have hsum_pos : 0 < p₀ w + p₀ r := add_pos (hp₀.1 w) (hp₀.1 r)
    have h1 : p₀ w < (1 - ε) * (p₀ w + p₀ r) := (div_lt_iff₀ hsum_pos).mp hthresh
    have heq : (p₀ r / p₀ w) * ((1 - ε) / ε) = (p₀ r * (1 - ε)) / (p₀ w * ε) := by ring
    rw [heq, one_lt_div (mul_pos (hp₀.1 w) hε0)]
    linarith
  have hclo_pos : 0 < c_lo := div_pos (Real.log_pos hgt1) hη
  have hclo_le_chi : c_lo ≤ c_hi := by
    apply div_le_div_of_nonneg_right _ (le_of_lt hη)
    apply Real.log_le_log (mul_pos (div_pos (hp₀.1 r) (hp₀.1 w)) (div_pos h1ε hε0))
    exact mul_le_mul_of_nonneg_right
      (div_le_div_of_nonneg_right hpr_le (le_of_lt (hp₀.1 w)))
      (le_of_lt (div_pos h1ε hε0))
  have hchi_pos : 0 < c_hi := lt_of_lt_of_le hclo_pos hclo_le_chi
  have hsand : ∀ {D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ) (Δ : ℝ),
      HasSpectralGap (candidateDrive q_in cand) w r Δ →
      let T_star := settlingTime p₀ η (candidateDrive q_in cand) w ε
      c_lo / Δ ≤ (T_star : ℝ) ∧ (T_star : ℝ) < c_hi / Δ + 1 ∧
      c_lo ≤ Δ * (T_star : ℝ) ∧ Δ * (T_star : ℝ) < c_hi + Δ := by
    intro D_in q_in cand Δ hgap
    dsimp only
    have hΔ_pos : 0 < Δ := hgap.2.1
    have hb := settlingTime_bounds hp₀ hη hgap hε0 hε1
    have hlo_eq : settleTimeLowerReal p₀ w r η Δ ε = c_lo / Δ := by
      unfold settleTimeLowerReal c_lo; rw [div_div]
    have hhi_eq : settleTimeUpperReal p₀ w η Δ ε = c_hi / Δ := by
      unfold settleTimeUpperReal c_hi; rw [div_div]
    have hhi_pos : 0 < c_hi / Δ := div_pos hchi_pos hΔ_pos
    have hlo : c_lo / Δ ≤ (settlingTime p₀ η (candidateDrive q_in cand) w ε : ℝ) := by
      rw [← hlo_eq]; exact hb.2.2.2.2.1
    have hhi : (settlingTime p₀ η (candidateDrive q_in cand) w ε : ℝ) < c_hi / Δ + 1 := by
      have h1 := hb.2.2.2.1
      rw [hhi_eq, max_eq_right (le_of_lt hhi_pos)] at h1
      exact h1
    have hmul_lo : c_lo ≤ Δ * (settlingTime p₀ η (candidateDrive q_in cand) w ε : ℝ) := by
      have := (div_le_iff₀ hΔ_pos).mp hlo; linarith
    have hmul_hi : Δ * (settlingTime p₀ η (candidateDrive q_in cand) w ε : ℝ) < c_hi + Δ := by
      have h1 : Δ * (settlingTime p₀ η (candidateDrive q_in cand) w ε : ℝ) < Δ * (c_hi / Δ + 1) :=
        mul_lt_mul_of_pos_left hhi hΔ_pos
      have h2 : Δ * (c_hi / Δ + 1) = c_hi + Δ := by field_simp [hΔ_pos.ne']
      linarith
    exact ⟨hlo, hhi, hmul_lo, hmul_hi⟩
  refine ⟨hclo_pos, hclo_le_chi, hsand, ?_, ?_⟩
  · intro D_in q_fam cand_fam hgap_fam
    have hbase : Tendsto (fun Δ : ℝ => c_lo * Δ⁻¹) (nhdsWithin 0 (Set.Ioi 0)) atTop :=
      Filter.Tendsto.const_mul_atTop hclo_pos tendsto_inv_nhdsGT_zero
    refine Filter.tendsto_atTop_mono' _ ?_ hbase
    filter_upwards [self_mem_nhdsWithin] with Δ hΔ_pos
    have hlo := (hsand (q_fam Δ) (cand_fam Δ) Δ (hgap_fam Δ hΔ_pos)).1
    rwa [div_eq_mul_inv] at hlo
  · intro Δ hΔ_pos
    have hdrv : ∀ j : Fin m, candidateDrive (![1] : Fin 1 → ℝ) (gapFamilyCand w Δ) j
        = if j = w then Δ else 0 := fun j => by
      rw [candidateDrive_eq]; simp [gapFamilyCand, dotProduct]
    refine ⟨hwr, hΔ_pos, ?_, ?_⟩
    · rw [hdrv w, hdrv r]; simp [hwr.symm]
    · intro k hkw; rw [hdrv k, hdrv r]; simp [hkw, hwr.symm]

/-- **Theorem 2 — Iterative FoldCore Oscillator Settling Time, Continuous-Time `loheRHS` ODE
Rooting, Adaptive `Θ(1 / Δ)` Thinking Horizon, & Outer-Slot Conservation (Rung 0, `.rooted`
genuinely via `BridgeLohe.loheRHS` at `m = 4` on `S³ ⊂ ℍ ≅ SU(2)` plus `MotherPrimitive.motherEnergy`,
`NormalizedResidualRetraction.sphereRetraction`, `CoherenceCapitalPlatonicLohe`,
`CertifiedCoherenceGrowth`, `FoldCoreGaugeCapitalBridge`, &
`ContinuousCurveFiberSymbolicTransport`).** -/
theorem iterative_foldcore_oscillator_settling_time :
    -- (a0) Exact stroboscopic sphere gradient flow & genuine `loheRHS` ODE rooting at `m = 4` on `S³ ⊂ ℍ`
    ((∀ {m : ℕ} (p₀ s : Fin m → ℝ) (η : ℝ), IsPosProb p₀ →
        (∀ τ : ℝ, ‖oscContAmp p₀ s τ‖ = 1) ∧
        (∀ t : ℕ, oscContAmp p₀ s ((t : ℝ) * η / 2) = oscAmpTraj p₀ η s t) ∧
        (∀ τ : ℝ, HasGradientAt (diagDrivePotential s) (diagDriveVec s (oscContAmp p₀ s τ))
          (oscContAmp p₀ s τ)) ∧
        (∀ τ : ℝ, InnerProductSpace.IsConstrainedGradientFor (diagDrivePotential s)
          (oscContAmp p₀ s τ) (tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ)))) ∧
        (∀ τ : ℝ, HasDerivAt (oscContAmp p₀ s)
          (tangentProj (oscContAmp p₀ s τ) (diagDriveVec s (oscContAmp p₀ s τ))) τ)) ∧
     (∀ (p₀ s : Fin 4 → ℝ) (η : ℝ), IsPosProb p₀ →
        (∀ τ : ℝ, ‖oscContQuat p₀ s τ‖ = 1) ∧
        (∀ t : ℕ, oscContQuat p₀ s ((t : ℝ) * η / 2) = fin4ToQuat (oscAmpTraj p₀ η s t)) ∧
        (∀ τ : ℝ, HasDerivAt (oscContQuat p₀ s)
          (loheRHS (oscContQuat p₀ s τ) (-diagDriveQuat s (oscContQuat p₀ s τ))) τ))) ∧
    -- (a) Guaranteed halting, strict MotherPrimitive energy descent & strict Coherence Capital ascent
    (∀ {m D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ)
      (p₀ : Fin m → ℝ) (w r : Fin m) (Δ η : ℝ),
      IsPosProb p₀ → 0 < η → HasSpectralGap (candidateDrive q_in cand) w r Δ →
      let s := candidateDrive q_in cand
      (∀ j, candidateBondEnergy q_in (cand j) = -dotProduct q_in (cand j) ∧
        s j = dotProduct q_in (cand j)) ∧
      (∀ t, ‖oscAmpTraj p₀ η s t‖ = 1 ∧
        IsPosProb (oscProbTraj p₀ η s t) ∧
        (∀ j, oscProbTraj p₀ η s t j =
          p₀ j * Real.exp ((t : ℝ) * η * s j) / oscPartition p₀ η s t) ∧
        0 < oscProbTraj p₀ η s t w ∧ oscProbTraj p₀ η s t w < 1) ∧
      (∀ t (k : Fin m), k ≠ w →
        oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
          = (p₀ w / p₀ k) * Real.exp ((t : ℝ) * η * (s w - s k)) ∧
        oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k
          = Real.exp (η * (s w - s k)) * (oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k) ∧
        oscProbTraj p₀ η s t w / oscProbTraj p₀ η s t k
          < oscProbTraj p₀ η s (t + 1) w / oscProbTraj p₀ η s (t + 1) k) ∧
      (∀ t, oscProbTraj p₀ η s t w < oscProbTraj p₀ η s (t + 1) w) ∧
      (∀ t₁ t₂, t₁ < t₂ → oscProbTraj p₀ η s t₁ w < oscProbTraj p₀ η s t₂ w) ∧
      Tendsto (fun t => oscProbTraj p₀ η s t w) atTop (nhds 1) ∧
      (∀ k : Fin m, k ≠ w → Tendsto (fun t => oscProbTraj p₀ η s t k) atTop (nhds 0)) ∧
      (∀ ε : ℝ, 0 < ε → ε < 1 → ∃ T_halt : ℕ, ∀ t ≥ T_halt, 1 - ε ≤ oscProbTraj p₀ η s t w) ∧
      (∀ t, meanCandidateEnergy q_in cand (oscProbTraj p₀ η s (t + 1))
        < meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t)) ∧
      Tendsto (fun t => meanCandidateEnergy q_in cand (oscProbTraj p₀ η s t)) atTop
        (nhds (candidateBondEnergy q_in (cand w))) ∧
      (∀ (E_ceil ρ : ℝ), 0 < ρ →
        let C := thinkingCoherenceCapital q_in cand E_ceil ρ
        (∀ t, C (oscProbTraj p₀ η s t) < C (oscProbTraj p₀ η s (t + 1))) ∧
        (∀ t, CapitalLegal C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))) ∧
        (∀ t, CertifiedStep C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))) ∧
        (∀ T : ℕ, ∑ t ∈ Finset.range T,
            production C (oscProbTraj p₀ η s t) (oscProbTraj p₀ η s (t + 1))
          = C (oscProbTraj p₀ η s T) - C p₀) ∧
        ((∀ j, candidateBondEnergy q_in (cand j) < E_ceil) →
          ∀ t, 0 < C (oscProbTraj p₀ η s t)))) ∧
    -- (b1) Sharp two-sided bounds on exact minimal settling time & exact attainment
    ((∀ {m D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ)
        (p₀ : Fin m → ℝ) (w r : Fin m) (Δ η ε : ℝ),
        IsPosProb p₀ → 0 < η → HasSpectralGap (candidateDrive q_in cand) w r Δ → 0 < ε → ε < 1 →
        let s := candidateDrive q_in cand
        let T_star := settlingTime p₀ η s w ε
        (∀ t ≥ T_star, 1 - ε ≤ oscProbTraj p₀ η s t w) ∧
        (∀ t < T_star, oscProbTraj p₀ η s t w < 1 - ε) ∧
        T_star ≤ Nat.ceil (settleTimeUpperReal p₀ w η Δ ε) ∧
        (T_star : ℝ) < max 0 (settleTimeUpperReal p₀ w η Δ ε) + 1 ∧
        settleTimeLowerReal p₀ w r η Δ ε ≤ (T_star : ℝ) ∧
        Nat.ceil (settleTimeLowerReal p₀ w r η Δ ε) ≤ T_star ∧
        ((∀ k : Fin m, k ≠ w → s k = s r) →
          T_star = Nat.ceil (settleTimeUpperReal p₀ w η Δ ε))) ∧
     (∀ {D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin 2 → Fin D_in → ℝ)
        (p₀ : Fin 2 → ℝ) (w r : Fin 2) (Δ η ε : ℝ),
        IsPosProb p₀ → 0 < η → HasSpectralGap (candidateDrive q_in cand) w r Δ → 0 < ε → ε < 1 →
        settleTimeLowerReal p₀ w r η Δ ε = settleTimeUpperReal p₀ w η Δ ε ∧
        settlingTime p₀ η (candidateDrive q_in cand) w ε
          = Nat.ceil (settleTimeUpperReal p₀ w η Δ ε))) ∧
    -- (b2) High-margin vs. low-margin strict tick separation (Δ_easy > Δ_hard > 0)
    ((∀ {m_e m_h D_e D_h : ℕ}
        (q_e : Fin D_e → ℝ) (cand_e : Fin m_e → Fin D_e → ℝ) (p_e : Fin m_e → ℝ) (w_e r_e : Fin m_e)
        (q_h : Fin D_h → ℝ) (cand_h : Fin m_h → Fin D_h → ℝ) (p_h : Fin m_h → ℝ) (w_h r_h : Fin m_h)
        (Δ_easy Δ_hard η : ℝ),
        IsPosProb p_e → IsPosProb p_h → 0 < η →
        HasSpectralGap (candidateDrive q_e cand_e) w_e r_e Δ_easy →
        HasSpectralGap (candidateDrive q_h cand_h) w_h r_h Δ_hard →
        Δ_hard < Δ_easy →
        let s_e := candidateDrive q_e cand_e
        let s_h := candidateDrive q_h cand_h
        (∀ ε : ℝ, 0 < ε → ε < 1 →
          max 0 (settleTimeUpperReal p_e w_e η Δ_easy ε) + 1
            ≤ settleTimeLowerReal p_h w_h r_h η Δ_hard ε →
          settlingTime p_e η s_e w_e ε < settlingTime p_h η s_h w_h ε) ∧
        (∃ ε₀ : ℝ, 0 < ε₀ ∧ ε₀ < 1 ∧ ∀ ε : ℝ, 0 < ε → ε < ε₀ →
          settlingTime p_e η s_e w_e ε < settlingTime p_h η s_h w_h ε)) ∧
     (∀ {m D_e D_h : ℕ}
        (q_e : Fin D_e → ℝ) (cand_e : Fin m → Fin D_e → ℝ)
        (q_h : Fin D_h → ℝ) (cand_h : Fin m → Fin D_h → ℝ)
        (p₀ : Fin m → ℝ) (w r : Fin m) (Δ_easy Δ_hard η ε : ℝ),
        IsPosProb p₀ → 0 < η → 0 < ε → ε < 1 →
        HasSpectralGap (candidateDrive q_e cand_e) w r Δ_easy →
        HasSpectralGap (candidateDrive q_h cand_h) w r Δ_hard →
        (∀ k : Fin m, k ≠ w → candidateDrive q_e cand_e k = candidateDrive q_e cand_e r) →
        (∀ k : Fin m, k ≠ w → candidateDrive q_h cand_h k = candidateDrive q_h cand_h r) →
        Δ_hard ≤ Δ_easy →
        settlingTime p₀ η (candidateDrive q_e cand_e) w ε
          ≤ settlingTime p₀ η (candidateDrive q_h cand_h) w ε)) ∧
    -- (b3) Exact Θ(1 / Δ) scaling & generalized blowup as Δ → 0⁺ for ANY gap-Δ family
    (∀ {m : ℕ} (p₀ : Fin m → ℝ) (w r : Fin m) (η ε : ℝ),
      IsPosProb p₀ → w ≠ r → 0 < η → 0 < ε → ε < 1 →
      p₀ w / (p₀ w + p₀ r) < 1 - ε →
      let c_lo := Real.log ((p₀ r / p₀ w) * ((1 - ε) / ε)) / η
      let c_hi := Real.log (((1 - p₀ w) / p₀ w) * ((1 - ε) / ε)) / η
      0 < c_lo ∧ c_lo ≤ c_hi ∧
      (∀ {D_in : ℕ} (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ) (Δ : ℝ),
        HasSpectralGap (candidateDrive q_in cand) w r Δ →
        let T_star := settlingTime p₀ η (candidateDrive q_in cand) w ε
        c_lo / Δ ≤ (T_star : ℝ) ∧ (T_star : ℝ) < c_hi / Δ + 1 ∧
        c_lo ≤ Δ * (T_star : ℝ) ∧ Δ * (T_star : ℝ) < c_hi + Δ) ∧
      (∀ {D_in : ℕ} (q_fam : ℝ → Fin D_in → ℝ) (cand_fam : ℝ → Fin m → Fin D_in → ℝ),
        (∀ Δ : ℝ, 0 < Δ → HasSpectralGap (candidateDrive (q_fam Δ) (cand_fam Δ)) w r Δ) →
        Tendsto (fun Δ : ℝ =>
          (settlingTime p₀ η (candidateDrive (q_fam Δ) (cand_fam Δ)) w ε : ℝ))
          (nhdsWithin 0 (Set.Ioi 0)) atTop) ∧
      (∀ Δ : ℝ, 0 < Δ →
        HasSpectralGap (candidateDrive (![1] : Fin 1 → ℝ) (gapFamilyCand w Δ)) w r Δ)) ∧
    -- (c) FoldCore outer-slot conservation during iterative settling (unconditional outer-probe conservation)
    ((∀ {D_out D_in : ℕ} (fold_hist : List (GaugeFoldState D_out)) (x_ctx : Fin D_out → ℝ)
        (w_in : List (GaugeFoldState D_in)) (v_in : Fin D_in → ℝ),
        let h_out := gaugeFoldAction (gaugeFoldList fold_hist) x_ctx
        let G_T := gaugeFoldList (w_in.map (innerFoldLift (D_out := D_out)))
        let H_init := concatVec h_out v_in
        let H_fin := gaugeFoldAction G_T H_init
        innerFoldLift (D_out := D_out) (gaugeFoldId D_in) = gaugeFoldId (D_out + D_in) ∧
        (∀ a b : GaugeFoldState D_in,
          gaugeFoldComp (innerFoldLift (D_out := D_out) a) (innerFoldLift (D_out := D_out) b)
            = innerFoldLift (D_out := D_out) (gaugeFoldComp a b)) ∧
        G_T = innerFoldLift (D_out := D_out) (gaugeFoldList w_in) ∧
        outerSlot H_fin = h_out ∧
        innerSlot H_fin = gaugeFoldAction (gaugeFoldList w_in) v_in ∧
        (∀ p_out : Fin D_out → ℝ,
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) G_T.R)
              ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
                embedRectToComplex (colVec H_init)]
            = -dotProduct p_out h_out ∧
          motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + D_in)) (Fin (D_out + D_in)) ℝ))
              ![embedRectToComplex (colVec (concatVec p_out (0 : Fin D_in → ℝ))),
                embedRectToComplex (colVec H_fin)]
            = -dotProduct p_out h_out) ∧
        ((∀ g ∈ w_in, IsOrthogonal g.R) → IsOrthogonal G_T.R)) ∧
     (∀ {D_out m D_in : ℕ} (fold_hist : List (GaugeFoldState D_out)) (x_ctx : Fin D_out → ℝ)
        (q_in : Fin D_in → ℝ) (cand : Fin m → Fin D_in → ℝ)
        (p₀ : Fin m → ℝ) (w r : Fin m) (Δ η : ℝ),
        IsPosProb p₀ → 0 < η → HasSpectralGap (candidateDrive q_in cand) w r Δ →
        ∀ T : ℕ,
          let h_out := gaugeFoldAction (gaugeFoldList fold_hist) x_ctx
          let s := candidateDrive q_in cand
          let H_T := jointThinkingState h_out p₀ η s T
          H_T = concatVec h_out (oscAmpTraj p₀ η s T).ofLp ∧
          outerSlot H_T = h_out ∧
          innerSlot H_T = (oscAmpTraj p₀ η s T).ofLp ∧
          euclidNorm (innerSlot H_T) = 1 ∧
          (innerSlot H_T w) ^ 2 = oscProbTraj p₀ η s T w ∧
          (∀ p_out : Fin D_out → ℝ,
            motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
                ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
                  embedRectToComplex (colVec H_T)]
              = motherEnergy (Spine.Kr procrustesBondCoupling)
                  (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
                  ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
                    embedRectToComplex (colVec (jointThinkingState h_out p₀ η s 0))] ∧
            motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
                ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
                  embedRectToComplex (colVec H_T)]
              = -dotProduct p_out h_out) ∧
          (∀ ε : ℝ, 0 < ε → ε < 1 → settlingTime p₀ η s w ε ≤ T →
            motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
                ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) (Pi.single w (1 : ℝ)))),
                  embedRectToComplex (colVec H_T)]
              = -(oscAmpTraj p₀ η s T w) ∧
            motherEnergy (Spine.Kr procrustesBondCoupling)
                (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
                ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) (Pi.single w (1 : ℝ)))),
                  embedRectToComplex (colVec H_T)]
              ≤ -Real.sqrt (1 - ε)))) := by
  refine ⟨thm2_part_a_lohe_rooting,
    fun q_in cand p₀ w r Δ η hp₀ hη hgap => thm2_part_a q_in cand p₀ w r Δ η hp₀ hη hgap,
    ⟨?_, ?_⟩,
    ⟨fun q_e cand_e p_e w_e r_e q_h cand_h p_h w_h r_h Δ_easy Δ_hard η hp_e hp_h hη hgap_e hgap_h hΔ_lt =>
        thm2_part_b2a q_e cand_e p_e w_e r_e q_h cand_h p_h w_h r_h Δ_easy Δ_hard η hp_e hp_h hη hgap_e hgap_h hΔ_lt,
      ?_⟩,
    fun p₀ w r η ε hp₀ hwr hη hε0 hε1 hthresh => thm2_part_b3 p₀ w r η ε hp₀ hwr hη hε0 hε1 hthresh,
    ⟨?_, ?_⟩⟩
  · -- (b1a) Sharp two-sided bounds
    intro m D_in q_in cand p₀ w r Δ η ε hp₀ hη hgap hε0 hε1
    have hb := settlingTime_bounds hp₀ hη hgap hε0 hε1
    exact ⟨hb.1, hb.2.1, hb.2.2.1, hb.2.2.2.1, hb.2.2.2.2.1, hb.2.2.2.2.2,
      fun htie => settlingTime_eq_ceil_of_tied hp₀ hη hgap htie hε0 hε1⟩
  · -- (b1b) Exact m = 2 collapse
    intro D_in q_in cand p₀ w r Δ η ε hp₀ hη hgap hε0 hε1
    have htie : ∀ k : Fin 2, k ≠ w → candidateDrive q_in cand k = candidateDrive q_in cand r := by
      intro k hkw
      have hkr : k = r := by
        fin_cases w <;> fin_cases r <;> fin_cases k
        all_goals first | rfl | exact absurd rfl hgap.1 | exact absurd rfl hkw
      rw [hkr]
    have hpr_eq : p₀ r = 1 - p₀ w := by
      have hsum := hp₀.2
      fin_cases w <;> fin_cases r
      all_goals try exact absurd rfl hgap.1
      · simp [Fin.sum_univ_two] at hsum; change p₀ 1 = 1 - p₀ 0; linarith
      · simp [Fin.sum_univ_two] at hsum; change p₀ 0 = 1 - p₀ 1; linarith
    refine ⟨?_, settlingTime_eq_ceil_of_tied hp₀ hη hgap htie hε0 hε1⟩
    unfold settleTimeLowerReal settleTimeUpperReal
    rw [hpr_eq]
  · -- (b2b) Monotonicity for matched uniform-gap queries
    intro m D_e D_h q_e cand_e q_h cand_h p₀ w r Δ_easy Δ_hard η ε hp₀ hη hε0 hε1
      hgap_e hgap_h htie_e htie_h hΔ_le
    rw [settlingTime_eq_ceil_of_tied hp₀ hη hgap_e htie_e hε0 hε1,
      settlingTime_eq_ceil_of_tied hp₀ hη hgap_h htie_h hε0 hε1]
    have hηΔh : 0 < η * Δ_hard := mul_pos hη hgap_h.2.1
    have hηΔe : 0 < η * Δ_easy := mul_pos hη hgap_e.2.1
    by_cases hlog : 0 ≤ Real.log (((1 - p₀ w) / p₀ w) * ((1 - ε) / ε))
    · apply Nat.ceil_mono
      unfold settleTimeUpperReal
      exact div_le_div_of_nonneg_left hlog hηΔh (mul_le_mul_of_nonneg_left hΔ_le (le_of_lt hη))
    · push Not at hlog
      have hce0 : Nat.ceil (settleTimeUpperReal p₀ w η Δ_easy ε) = 0 := by
        apply Nat.ceil_eq_zero.mpr
        unfold settleTimeUpperReal
        exact div_nonpos_of_nonpos_of_nonneg (le_of_lt hlog) (le_of_lt hηΔe)
      rw [hce0]
      exact Nat.zero_le _
  · -- (c1) General innerFoldLift monoid homomorphism & unconditional outer-probe conservation
    intro D_out D_in fold_hist x_ctx w_in v_in
    dsimp only
    set h_out := gaugeFoldAction (gaugeFoldList fold_hist) x_ctx
    set G_T := gaugeFoldList (w_in.map (innerFoldLift (D_out := D_out)))
    set H_init := concatVec h_out v_in
    set H_fin := gaugeFoldAction G_T H_init
    have hlist : G_T = innerFoldLift (D_out := D_out) (gaugeFoldList w_in) :=
      innerFoldLift_list w_in
    have hfin_eq : H_fin = concatVec h_out (gaugeFoldAction (gaugeFoldList w_in) v_in) := by
      unfold H_fin H_init gaugeFoldAction
      rw [hlist]
      unfold innerFoldLift
      rw [innerSlotLift_mulVec_concat_local, concatVec_add_local, add_zero]
    refine ⟨innerFoldLift_id, innerFoldLift_comp, hlist, ?_, ?_, ?_, ?_⟩
    · rw [hfin_eq, outerSlot_concat_local]
    · rw [hfin_eq, innerSlot_concat_local]
    · intro p_out
      refine ⟨?_, ?_⟩
      · rw [motherEnergy_colVec_eq H_init (concatVec p_out 0) G_T.R, hlist]
        unfold innerFoldLift H_init
        rw [innerSlotLift_mulVec_concat_local, dotProduct_concat_local, zero_dotProduct, add_zero]
      · rw [motherEnergy_colVec_eq H_fin (concatVec p_out 0) 1, Matrix.one_mulVec, hfin_eq,
          dotProduct_concat_local, zero_dotProduct, add_zero]
    · intro horth
      rw [hlist]
      exact innerSlotLift_isOrthogonal_local (gaugeFoldList_isOrthogonal w_in horth)
  · -- (c2) Exact zero-drift outer-slot conservation across the iterative settling loop
    intro D_out m D_in fold_hist x_ctx q_in cand p₀ w r Δ η hp₀ hη hgap T
    dsimp only
    set h_out := gaugeFoldAction (gaugeFoldList fold_hist) x_ctx
    set s := candidateDrive q_in cand
    set H_T := jointThinkingState h_out p₀ η s T
    have hHT : H_T = concatVec h_out (oscAmpTraj p₀ η s T).ofLp :=
      jointThinkingState_eq_concat h_out hp₀ η s T
    have houter : outerSlot H_T = h_out := by rw [hHT, outerSlot_concat_local]
    have hinner : innerSlot H_T = (oscAmpTraj p₀ η s T).ofLp := by rw [hHT, innerSlot_concat_local]
    have hcf := oscAmpTraj_closed_form hp₀ η s T
    have hnorm_in : euclidNorm (innerSlot H_T) = 1 := by
      rw [hinner, ← euclideanSpace_norm_eq_euclidNorm, hcf.1]
    have hprob_in : (innerSlot H_T w) ^ 2 = oscProbTraj p₀ η s T w := by
      rw [hinner]; rfl
    have hmother_out : ∀ p_out : Fin D_out → ℝ,
        motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
              embedRectToComplex (colVec H_T)]
          = motherEnergy (Spine.Kr procrustesBondCoupling)
              (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
              ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
                embedRectToComplex (colVec (jointThinkingState h_out p₀ η s 0))] ∧
        motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
              embedRectToComplex (colVec H_T)]
          = -dotProduct p_out h_out := by
      intro p_out
      have h1 : motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
              embedRectToComplex (colVec H_T)]
          = -dotProduct p_out h_out := by
        rw [motherEnergy_colVec_eq H_T (concatVec p_out 0) 1, Matrix.one_mulVec, hHT,
          dotProduct_concat_local, zero_dotProduct, add_zero]
      have h0 : motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec p_out (0 : Fin m → ℝ))),
              embedRectToComplex (colVec (jointThinkingState h_out p₀ η s 0))]
          = -dotProduct p_out h_out := by
        rw [motherEnergy_colVec_eq _ (concatVec p_out 0) 1, Matrix.one_mulVec, jointThinkingState,
          dotProduct_concat_local, zero_dotProduct, add_zero]
      exact ⟨h1.trans h0.symm, h1⟩
    have hmother_in : ∀ ε : ℝ, 0 < ε → ε < 1 → settlingTime p₀ η s w ε ≤ T →
        motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) (Pi.single w (1 : ℝ)))),
              embedRectToComplex (colVec H_T)]
          = -(oscAmpTraj p₀ η s T w) ∧
        motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) (Pi.single w (1 : ℝ)))),
              embedRectToComplex (colVec H_T)]
          ≤ -Real.sqrt (1 - ε) := by
      intro ε hε0 hε1 hT_ge
      have hmeq : motherEnergy (Spine.Kr procrustesBondCoupling)
            (procrustesConn (N := 1) (1 : Matrix (Fin (D_out + m)) (Fin (D_out + m)) ℝ))
            ![embedRectToComplex (colVec (concatVec (0 : Fin D_out → ℝ) (Pi.single w (1 : ℝ)))),
              embedRectToComplex (colVec H_T)]
          = -(oscAmpTraj p₀ η s T w) := by
        rw [motherEnergy_colVec_eq H_T (concatVec 0 (Pi.single w (1 : ℝ))) 1, Matrix.one_mulVec,
          hHT, dotProduct_concat_local, zero_dotProduct, zero_add]
        congr 1
        unfold dotProduct
        rw [Finset.sum_eq_single w]
        · simp
        · intro k _ hkw; simp [Pi.single_eq_of_ne hkw]
        · intro h'; exact absurd (Finset.mem_univ w) h'
      have hprob_ge : 1 - ε ≤ oscProbTraj p₀ η s T w :=
        (settlingTime_bounds hp₀ hη hgap hε0 hε1).1 T hT_ge
      have hamp_nn : 0 ≤ oscAmpTraj p₀ η s T w := by
        rw [hcf.2.1 w]; exact Real.sqrt_nonneg _
      have hamp_ge : Real.sqrt (1 - ε) ≤ oscAmpTraj p₀ η s T w := by
        have hsq : (Real.sqrt (1 - ε)) ^ 2 ≤ (oscAmpTraj p₀ η s T w) ^ 2 := by
          rw [Real.sq_sqrt (by linarith)]
          exact hprob_ge
        nlinarith [Real.sqrt_nonneg (1 - ε)]
      exact ⟨hmeq, by rw [hmeq]; linarith⟩
    exact ⟨hHT, houter, hinner, hnorm_in, hprob_in, hmother_out, hmother_in⟩

end IterativeFoldCoreSettling

/-! ============================================================================
    SECTION 3 — NON-VACUITY EXAMPLES (CONCRETE, NON-DEGENERATE WITNESSES)
    ============================================================================ -/

section NonVacuityExamples

/-- Witness 1: Non-degenerate `MotherPrimitive` U(1)/Kuramoto global gradient-flow instantiation
of Theorem 1 `(a2b)` at `n = 2`, `K = procrustesBondCoupling`, initial phase `φ₀ = ![0, π/2]`,
using the genuine global Kuramoto solution `φ := kuramotoSol (Spine.Kr K) φ₀` from
`KuramotoFlowGlobal`: certifies `φ 0 = φ₀`, `motherEnergy = kuramotoEnergy` everywhere along `φ`,
nonzero initial gradient `kuramotoGrad (Spine.Kr K) (φ 0) ≠ 0`, strict negative initial energy
derivative `-‖kuramotoGrad (Spine.Kr K) (φ 0)‖ ^ 2 < 0`, strict barrier non-crossing `< 1` for
all `t ≥ 0`, and impossibility of any continuous `A → B → A` cycle. -/
example :
    let K := procrustesBondCoupling
    let φ₀ : EuclideanSpace ℝ (Fin 2) := WithLp.toLp 2 ![0, Real.pi / 2]
    let φ : ℝ → EuclideanSpace ℝ (Fin 2) := kuramotoSol (Spine.Kr K) φ₀
    φ 0 = φ₀ ∧
    (∀ t, motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t))
      = kuramotoEnergy (Spine.Kr K) (φ t)) ∧
    motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ 0)) = 0 ∧
    kuramotoGrad (Spine.Kr K) (φ 0) ≠ 0 ∧
    HasDerivAt (fun s => motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ s)))
      (-‖kuramotoGrad (Spine.Kr K) (φ 0)‖ ^ 2) 0 ∧
    -‖kuramotoGrad (Spine.Kr K) (φ 0)‖ ^ 2 < 0 ∧
    (∀ t : ℝ, 0 ≤ t → motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ t)) < 1) ∧
    (¬ ∃ t₁ t₂ t₃ : ℝ, t₁ < t₂ ∧ t₂ < t₃ ∧ φ t₁ = φ t₃ ∧ φ t₂ ≠ φ t₁) := by
  dsimp only
  set K := procrustesBondCoupling
  set φ₀ : EuclideanSpace ℝ (Fin 2) := WithLp.toLp 2 ![0, Real.pi / 2]
  set φ : ℝ → EuclideanSpace ℝ (Fin 2) := kuramotoSol (Spine.Kr K) φ₀
  obtain ⟨_, ⟨_, hT1a2b⟩, _, _, _, _⟩ :=
    autonomous_vs_multiband_depth_expressivity.{0, 0, 0, 0, 0, 0, 0, 0}
  have hφ0 : φ 0 = φ₀ := kuramotoSol_zero (Spine.Kr K) φ₀
  have hφderiv : ∀ t, HasDerivAt φ (-(kuramotoGrad (Spine.Kr K) (φ t))) t :=
    fun t => kuramotoSol_hasDerivAt (Spine.Kr K) φ₀ t
  obtain ⟨hmeq, hrate, _, hbar, _, hnocyc⟩ := hT1a2b K φ hφderiv
  have hE0 : motherEnergy (Spine.Kr K) u1UntwistedConn (u1MatrixState (φ 0)) = 0 := by
    rw [hmeq 0, hφ0]
    unfold kuramotoEnergy
    simp [K, procrustesBondCoupling, Spine.Kr, φ₀, Fin.sum_univ_two, Real.cos_pi_div_two]
  have hgrad_ne : kuramotoGrad (Spine.Kr K) (φ 0) ≠ 0 := by
    rw [hφ0]
    intro h0
    have hcoord := congrArg (fun v : EuclideanSpace ℝ (Fin 2) => v 0) h0
    simp [kuramotoGrad, K, procrustesBondCoupling, Spine.Kr, φ₀, Fin.sum_univ_two,
      Real.sin_pi_div_two] at hcoord
    have hval := congrArg Subtype.val hcoord
    norm_num at hval
  have hrate_neg : -‖kuramotoGrad (Spine.Kr K) (φ 0)‖ ^ 2 < 0 := by
    have hpos : 0 < ‖kuramotoGrad (Spine.Kr K) (φ 0)‖ := norm_pos_iff.mpr hgrad_ne
    nlinarith
  exact ⟨hφ0, hmeq, hE0, hgrad_ne, hrate 0, hrate_neg,
    hbar 1 (by rw [hE0]; norm_num), hnocyc⟩

/-- Witness 2: Non-degenerate `SU(2) ≅ S³` (`ℍ`) double-well lock, constrained gradient
`-t = loheRHS ≠ 0`, exact `(a3)` one-step energy-drop identity, universal `h > 2` sharpness
counterexample at `h = 3` (`¬ IsStrictLyapunovOn`), explicit zero-existential NON-ABELIAN `SU(2)`
3-tick `(C0, C2)` barrier crossing (`su2EscG1 * su2EscG2 ≠ su2EscG2 * su2EscG1`, leaving
`span{1, i}` to `(tr 2).imK = -(3/5)`), and explicit zero-existential alternating `C0 ↔ C2`
2-periodic orbit `A → B → A` via `quatLeftIsom (A * star B)`. -/
example :
    let A : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
    let g_amb : ℍ := -(inner ℝ (1 : ℍ) A) • (1 : ℍ)
    let t_cg : ℍ := InnerProductSpace.projTangent A g_amb
    let B : ℍ := bodyRetractionStep (1 : ℍ) 1 A
    let g_reset : ℍ := A * star B
    let hs_esc : ℕ → ℝ := fun t => if t = 2 then 1 else 0
    let Fs : ℕ → ℍ → ℍ := fun _ => nematicBodyField (1 : ℍ)
    let Us_esc : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
      if t = 0 then quatLeftIsom su2EscG1 norm_su2EscG1
      else if t = 1 then quatLeftIsom su2EscG2 norm_su2EscG2
      else LinearIsometryEquiv.refl ℝ ℍ
    let tr_esc := clockSwitchedTraj hs_esc Fs Us_esc A
    let hs_cyc : ℕ → ℝ := fun t => if t % 2 = 0 then 1 else 0
    let Us_cyc : ℕ → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun t =>
      if t % 2 = 0 then LinearIsometryEquiv.refl ℝ ℍ
      else quatLeftIsom g_reset
        (norm_quat_reset (1 : ℍ) 1 (quat_norm_eq_one_of_normSq (by simp [A, Quaternion.normSq_def']; norm_num)))
    let tr_cyc := clockSwitchedTraj hs_cyc Fs Us_cyc A
    HasGradientAt (nematicEnergy (1 : ℍ)) g_amb A ∧
    InnerProductSpace.IsConstrainedGradientFor (nematicEnergy (1 : ℍ)) A t_cg ∧
    -t_cg = loheRHS A g_amb ∧
    loheRHS A g_amb ≠ 0 ∧
    (∃ x ∈ unitSphereSet ℍ,
      nematicEnergy (1 : ℍ) x < nematicEnergy (1 : ℍ) (bodyRetractionStep (1 : ℍ) 3 x)) ∧
    ¬ IsStrictLyapunovOn (unitSphereSet ℍ) (nematicEnergy (1 : ℍ)) (bodyRetractionStep (1 : ℍ) 3) ∧
    B ≠ A ∧
    nematicEnergy (1 : ℍ) B < nematicEnergy (1 : ℍ) A ∧
    su2EscG1 * su2EscG2 ≠ su2EscG2 * su2EscG1 ∧
    tr_esc 0 = A ∧ tr_esc 1 = SpineSU2.qI ∧ nematicEnergy (1 : ℍ) (tr_esc 1) = 0 ∧
    tr_esc 2 = ⟨-(4 / 5), 0, 0, -(3 / 5)⟩ ∧ (tr_esc 2).imK = -(3 / 5 : ℝ) ∧
    tr_esc 2 ∈ negBasin (1 : ℍ) ∧ tr_esc 3 = bodyRetractionStep (1 : ℍ) 1 (tr_esc 2) ∧
    nematicEnergy (1 : ℍ) (tr_esc 3) < nematicEnergy (1 : ℍ) (tr_esc 2) ∧
    tr_cyc 0 = A ∧ tr_cyc 1 = B ∧ tr_cyc 1 = bodyRetractionStep (1 : ℍ) 1 (tr_cyc 0) ∧
    tr_cyc 2 = A := by
  dsimp only
  set A : ℍ := ⟨3 / 5, 4 / 5, 0, 0⟩
  set g_amb : ℍ := -(inner ℝ (1 : ℍ) A) • (1 : ℍ)
  set t_cg : ℍ := InnerProductSpace.projTangent A g_amb
  have hA_norm : ‖A‖ = 1 := quat_norm_eq_one_of_normSq (by simp [A, Quaternion.normSq_def']; norm_num)
  have hA_in : inner ℝ (1 : ℍ) A = 3 / 5 := by simp [A, Quaternion.inner_def]
  obtain ⟨_, _, ⟨_, _, hT1a3sharp, _, hT1a3c⟩, ⟨_, hT1b1b⟩, ⟨_, hT1b2b, _, _⟩, _⟩ :=
    autonomous_vs_multiband_depth_expressivity.{0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨hgrad, hcg, huniq⟩ := hT1a3c (1 : ℍ) A hA_norm
  obtain ⟨hlohe_eq, hfield_eq⟩ := huniq t_cg hcg
  have hlohe_ne : loheRHS A g_amb ≠ 0 := by
    rw [← hlohe_eq, hfield_eq]
    intro h0
    have hiff := (nematicBodyField_eq_zero_iff (norm_one : ‖(1 : ℍ)‖ = 1) hA_norm).mp h0
    rw [hA_in] at hiff
    norm_num at hiff
  obtain ⟨hsharp_ex, hsharp_not⟩ := hT1a3sharp 3 (by norm_num)
  obtain ⟨_, _, _, hnoncomm, _, h0, h1, h1e, _, h2eq, h2k, h2n, _, h3eq, _, h3lt⟩ :=
    hT1b1b 1 (by norm_num) (by norm_num)
  obtain ⟨_, _, hBne, hEB, _, hper, hp0, hp1, hp2⟩ :=
    hT1b2b (1 : ℍ) A 1 norm_one hA_norm (by rw [hA_in]; norm_num) (by rw [hA_in]; norm_num)
      (by norm_num) (by norm_num)
  exact ⟨hgrad, hcg, hlohe_eq, hlohe_ne, hsharp_ex, hsharp_not, hBne, hEB,
    hnoncomm, h0, h1, h1e, h2eq, h2k, h2n, h3eq, h3lt,
    hp0, hp1, (hper 0).2.2.1, hp2⟩

/-- Witness 3: Non-degenerate `SO(3)` (`det = 1`) 3-slot operator composition (`D = 3`, `h = 1`)
exhibiting certified `IsOrthogonal` & `det = 1`, non-Abelian `fast`/`mid` separation
(`dist = √2 > 0`), an active 4-tick `(2, 0, 1, 2)` trajectory where every slot moves the state
and slot `2` strictly lowers `nematicEnergy e0` in BOTH basins, explicit zero-existential
`SO(3)` barrier crossing `(b1a)`, AND explicit zero-existential generalized `SO(3)` 2-periodic
orbit `A' → B' → A'` at a fresh point `(c₀, s₀) = (5/13, 12/13)` (`(b2c)`). -/
example :
    let e0 : EuclideanSpace ℝ (Fin 3) := EuclideanSpace.single ⟨0, by omega⟩ (1 : ℝ)
    let e1 : EuclideanSpace ℝ (Fin 3) := EuclideanSpace.single ⟨1, by omega⟩ (1 : ℝ)
    let e2 : EuclideanSpace ℝ (Fin 3) := EuclideanSpace.single ⟨2, by omega⟩ (1 : ℝ)
    let A : EuclideanSpace ℝ (Fin 3) := (3 / 5 : ℝ) • e0 + (4 / 5 : ℝ) • e1
    let A' : EuclideanSpace ℝ (Fin 3) := (5 / 13 : ℝ) • e0 + (12 / 13 : ℝ) • e1
    let band_fm : ℕ → Fin 3 := fun t => if t = 0 then 0 else if t = 1 then 1 else 2
    let band_mf : ℕ → Fin 3 := fun t => if t = 0 then 1 else if t = 1 then 0 else 2
    let band_3 : ℕ → Fin 3 := fun t => if t = 0 then 2 else if t = 1 then 0 else if t = 2 then 1 else 2
    let R₁ : Matrix (Fin 3) (Fin 3) ℝ := planarRot01Mat 3 (4 / 5) (3 / 5)
    let R₂ : Matrix (Fin 3) (Fin 3) ℝ := planarRot01Mat 3 (3 / 5) (4 / 5)
    let hs_esc : ℕ → ℝ := fun t => if t = 2 then 1 else 0
    let Fs : ℕ → EuclideanSpace ℝ (Fin 3) → EuclideanSpace ℝ (Fin 3) := fun _ => nematicBodyField e0
    let Us_esc : ℕ → (EuclideanSpace ℝ (Fin 3) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 3)) := fun t =>
      if t = 0 then planarRot01Isom (by omega : 2 ≤ 3) (4 / 5) (3 / 5) (by norm_num)
      else if t = 1 then planarRot01Isom (by omega : 2 ≤ 3) (3 / 5) (4 / 5) (by norm_num)
      else LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin 3))
    let tr_esc := clockSwitchedTraj hs_esc Fs Us_esc A
    let R_reset : Matrix (Fin 3) (Fin 3) ℝ :=
      planarRot01Mat 3 (planarResetCos (5 / 13) (12 / 13) 1) (planarResetSin (5 / 13) (12 / 13) 1)
    let U_reset := planarRot01Isom (by omega : 2 ≤ 3)
      (planarResetCos (5 / 13) (12 / 13) 1) (planarResetSin (5 / 13) (12 / 13) 1)
      (planarReset_sq_add_sq (by norm_num : (5 / 13 : ℝ) ^ 2 + (12 / 13 : ℝ) ^ 2 = 1) 1)
    let hs_cyc : ℕ → ℝ := fun t => if t % 2 = 0 then 1 else 0
    let Us_cyc : ℕ → (EuclideanSpace ℝ (Fin 3) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 3)) := fun t =>
      if t % 2 = 0 then LinearIsometryEquiv.refl ℝ (EuclideanSpace ℝ (Fin 3))
      else U_reset
    let tr_cyc := clockSwitchedTraj hs_cyc Fs Us_cyc A'
    IsOrthogonal (gaugeRot01 3) ∧ (gaugeRot01 3).det = 1 ∧
    IsOrthogonal (gaugeRot12 3) ∧ (gaugeRot12 3).det = 1 ∧
    threeBandTraj (by omega : 3 ≤ 3) e0 1 band_fm e0 1 = e1 ∧
    threeBandTraj (by omega : 3 ≤ 3) e0 1 band_fm e0 2 = e2 ∧
    threeBandTraj (by omega : 3 ≤ 3) e0 1 band_mf e0 2 = e1 ∧
    dist (threeBandTraj (by omega : 3 ≤ 3) e0 1 band_fm e0 2)
      (threeBandTraj (by omega : 3 ≤ 3) e0 1 band_mf e0 2) = Real.sqrt 2 ∧
    (let tr := threeBandTraj (by omega : 3 ≤ 3) e0 1 band_3 A
     tr 1 = bodyRetractionStep e0 1 A ∧ tr 1 ≠ A ∧
     nematicEnergy e0 (tr 1) < nematicEnergy e0 A ∧
     tr 2 ≠ tr 1 ∧ tr 2 ∈ negBasin e0 ∧
     tr 3 ≠ tr 2 ∧ 0 < inner ℝ e2 (tr 3) ∧
     tr 4 = bodyRetractionStep e0 1 (tr 3) ∧ tr 4 ≠ tr 3 ∧
     nematicEnergy e0 (tr 4) < nematicEnergy e0 (tr 3)) ∧
    IsOrthogonal R₁ ∧ R₁.det = 1 ∧ IsOrthogonal R₂ ∧ R₂.det = 1 ∧
    tr_esc 0 = A ∧ tr_esc 1 = e1 ∧ nematicEnergy e0 (tr_esc 1) = 0 ∧
    tr_esc 2 ∈ negBasin e0 ∧ tr_esc 3 = bodyRetractionStep e0 1 (tr_esc 2) ∧
    nematicEnergy e0 (tr_esc 3) < nematicEnergy e0 (tr_esc 2) ∧
    IsOrthogonal R_reset ∧ R_reset.det = 1 ∧
    tr_cyc 0 = A' ∧ tr_cyc 1 = bodyRetractionStep e0 1 A' ∧ tr_cyc 1 ≠ A' ∧
    tr_cyc 2 = A' ∧ tr_cyc 2 = U_reset (tr_cyc 1) := by
  dsimp only
  obtain ⟨_, _, _, ⟨hT1b1a, _⟩, ⟨_, _, hT1b2c, hT1b2d⟩, _⟩ :=
    autonomous_vs_multiband_depth_expressivity.{0, 0, 0, 0, 0, 0, 0, 0}
  obtain ⟨ho01, hd01, ho12, hd12, _, ⟨_, hfm1, hfm2, hmf2, _, hdist⟩,
      ⟨_, _, h3_1eq, h3_1ne, _, h3_1en, h3_2ne, h3_2neg, h3_3ne, _, h3_3e2,
        h3_4eq, h3_4ne, _, h3_4en, _⟩⟩ :=
    hT1b2d (by omega : 3 ≤ 3) 1 (by norm_num) (by norm_num)
  obtain ⟨_, _, _, hR₁, hR₁_det, hR₂, hR₂_det, _, hb0, hb1, hb1e, _, hb2n, _, hb3eq, _, hb3lt⟩ :=
    hT1b1a (by omega : 2 ≤ 3) 1 (by norm_num) (by norm_num)
  obtain ⟨_, _, hBne, _, hR_orth, hR_det, _, hper, hp0, hp1, hp2⟩ :=
    hT1b2c (by omega : 2 ≤ 3) (5 / 13) (12 / 13) 1 (by norm_num)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  exact ⟨ho01, hd01, ho12, hd12, hfm1, hfm2, hmf2, hdist,
    ⟨h3_1eq, h3_1ne, h3_1en, h3_2ne, h3_2neg, h3_3ne, h3_3e2, h3_4eq, h3_4ne, h3_4en⟩,
    hR₁, hR₁_det, hR₂, hR₂_det, hb0, hb1, hb1e, hb2n, hb3eq, hb3lt,
    hR_orth, hR_det, hp0, hp1, hp1.symm ▸ hBne, hp2, (hper 0).2.2.2⟩

/-- Witness 4: Genuinely NON-DEGENERATE `L`-layer unrolling (`(b3a)`) AND true continuous-depth
`O(1/N)` ODE convergence (`(b3c)`) on `ℍ ≅ S³` (`U = refl`) for the exact unit-speed great-circle
ODE `curve(t) = ⟨cos t, sin t, 0, 0⟩`, `field(t, q) = qI * q` (`L_lip = 1`, `M_bound = 1`,
`K_var = 1`, `τ = 1`), proving BOTH strictly positive finite-`N` discretization error
`0 < dist (approx N 1) (curve (1 / N))` for EVERY `N ≥ 1` (never `approx = reference`!) AND
quantitative terminal convergence `dist (approx N N) (curve 1) ≤ Real.exp 1 / N → 0`. -/
example :
    let field : ℝ → ℍ → ℍ := fun _ q => SpineSU2.qI * q
    let curve : ℝ → ℍ := fun t => ⟨Real.cos t, Real.sin t, 0, 0⟩
    let approx : ℕ → ℕ → ℍ := fun N =>
      clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (fun n => field ((n : ℝ) / (N : ℝ)))
        (fun _ => LinearIsometryEquiv.refl ℝ ℍ) (curve 0)
    field 0 (curve 0) ≠ 0 ∧
    approx 2 2 = layerCompose 2 (fun _ x => sphereRetraction x ((1 / (2 : ℝ)) • (SpineSU2.qI * x)))
      (curve 0) ∧
    (∀ N : ℕ, 1 ≤ N → 0 < dist (approx N 1) (curve (1 / (N : ℝ)))) ∧
    (∀ N : ℕ, 1 ≤ N → dist (approx N N) (curve 1) ≤ Real.exp 1 / (N : ℝ)) ∧
    Tendsto (fun N => dist (approx N N) (curve 1)) atTop (nhds 0) := by
  dsimp only
  set field : ℝ → ℍ → ℍ := fun _ q => SpineSU2.qI * q
  set curve : ℝ → ℍ := fun t => ⟨Real.cos t, Real.sin t, 0, 0⟩
  set approx : ℕ → ℕ → ℍ := fun N =>
    clockSwitchedTraj (fun _ => 1 / (N : ℝ)) (fun n => field ((n : ℝ) / (N : ℝ)))
      (fun _ => LinearIsometryEquiv.refl ℝ ℍ) (curve 0)
  have hqI_norm : ‖SpineSU2.qI‖ = 1 :=
    quat_norm_eq_one_of_normSq (by simp [SpineSU2.qI, Quaternion.normSq_def'])
  have hqI_mul_norm : ∀ y : ℍ, ‖SpineSU2.qI * y‖ = ‖y‖ := fun y =>
    (quatLeftIsom SpineSU2.qI hqI_norm).norm_map y
  have hunit : ∀ t : ℝ, ‖curve t‖ = 1 := fun t =>
    quat_norm_eq_one_of_normSq (by
      simp only [curve, Quaternion.normSq_def']
      linarith [Real.cos_sq_add_sin_sq t])
  have htan : ∀ t : ℝ, ∀ x : ℍ, inner ℝ x x = 1 → inner ℝ (field t x) x = 0 := by
    intro _ x _
    simp [field, SpineSU2.qI, Quaternion.inner_def]
    ring
  have hLip : ∀ t : ℝ, ∀ x z : ℍ, ‖x‖ = 1 → ‖z‖ = 1 → ‖field t x - field t z‖ ≤ 1 * ‖x - z‖ := by
    intro _ x z _ _
    change ‖SpineSU2.qI * x - SpineSU2.qI * z‖ ≤ 1 * ‖x - z‖
    rw [← mul_sub, hqI_mul_norm, one_mul]
  have hbound : ∀ t : ℝ, ‖field t (curve t)‖ ≤ 1 := fun t => by
    change ‖SpineSU2.qI * curve t‖ ≤ 1
    rw [hqI_mul_norm, hunit t]
  have hcurve_eq : curve = fun t =>
      (Real.cos t) • (1 : ℍ) + (Real.sin t) • SpineSU2.qI := by
    funext t; ext <;> simp [curve, SpineSU2.qI]
  have hcurve_deriv : ∀ t : ℝ, HasDerivAt curve (field t (curve t)) t := by
    intro t
    have hd : HasDerivAt (fun u => (Real.cos u) • (1 : ℍ) + (Real.sin u) • SpineSU2.qI)
        ((-Real.sin t) • (1 : ℍ) + (Real.cos t) • SpineSU2.qI) t :=
      ((Real.hasDerivAt_cos t).smul_const (1 : ℍ)).add
        ((Real.hasDerivAt_sin t).smul_const SpineSU2.qI)
    rw [← hcurve_eq] at hd
    convert hd using 1
    ext <;> simp [field, SpineSU2.qI, curve]
  have hfield_deriv : ∀ t : ℝ, HasDerivAt (fun s => field s (curve s))
      ((-Real.cos t) • (1 : ℍ) + (-Real.sin t) • SpineSU2.qI) t := fun t => by
    have heq : (fun s : ℝ => field s (curve s)) = fun s =>
        (-Real.sin s) • (1 : ℍ) + (Real.cos s) • SpineSU2.qI := by
      funext s; ext <;> simp [field, SpineSU2.qI, curve]
    rw [heq]
    exact ((Real.hasDerivAt_sin t).neg.smul_const (1 : ℍ)).add
      ((Real.hasDerivAt_cos t).smul_const SpineSU2.qI)
  have hfield_cont : Continuous (fun s : ℝ => field s (curve s)) :=
    continuous_iff_continuousAt.mpr fun t => (hfield_deriv t).continuousAt
  have hint : ∀ t h : ℝ, 0 ≤ h →
      IntervalIntegrable (fun s => field s (curve s)) MeasureTheory.volume t (t + h) :=
    fun t h _ => hfield_cont.intervalIntegrable t (t + h)
  have hexact : ∀ t h : ℝ, 0 ≤ h →
      curve (t + h) = curve t + ∫ s in t..t + h, field s (curve s) := by
    intro t h hh
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun s _ => hcurve_deriv s) (hint t h hh)
    rw [hftc]; abel
  have hvar : ∀ t h : ℝ, 0 ≤ h → ∀ s ∈ Set.Ioc t (t + h),
      ‖field s (curve s) - field t (curve t)‖ ≤ 1 * (s - t) := by
    intro t h _ s hs
    have hts : t ≤ s := le_of_lt hs.1
    change ‖SpineSU2.qI * curve s - SpineSU2.qI * curve t‖ ≤ 1 * (s - t)
    rw [← mul_sub, hqI_mul_norm]
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun u _ => hcurve_deriv u) (hfield_cont.intervalIntegrable t s)
    rw [← hftc]
    have hni := intervalIntegral.norm_integral_le_of_norm_le_const (a := t) (b := s) (C := (1 : ℝ))
      (fun u _ => hbound u)
    rwa [abs_of_nonneg (sub_nonneg.mpr hts)] at hni
  obtain ⟨_, _, _, _, _, ⟨hT1b3a, _, hT1b3c⟩⟩ :=
    autonomous_vs_multiband_depth_expressivity.{0, 0, 0, 0, 0, 0, 0, 0}
  have hFne : field 0 (curve 0) ≠ 0 := by
    intro h0
    have h := congrArg QuaternionAlgebra.imI h0
    simp [field, SpineSU2.qI, curve] at h
  have hunroll := (hT1b3a (fun _ => 1 / ((2 : ℕ) : ℝ)) (fun n => field ((n : ℝ) / ((2 : ℕ) : ℝ)))
    (fun _ => LinearIsometryEquiv.refl ℝ ℍ) (curve 0)).1 2
  have hnonzero : ∀ N : ℕ, 1 ≤ N → 0 < dist (approx N 1) (curve (1 / (N : ℝ))) := by
    intro N hN
    set h : ℝ := 1 / (N : ℝ)
    have hNpos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (Nat.zero_lt_of_lt hN)
    have hNge1 : (1 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
    have hh_pos : 0 < h := div_pos one_pos hNpos
    have hh_le1 : h ≤ 1 := (div_le_one hNpos).mpr hNge1
    apply dist_pos.mpr
    intro heq
    have hc0 : curve 0 = (1 : ℍ) := by ext <;> simp [curve]
    set raw : ℍ := (1 : ℍ) + h • SpineSU2.qI
    have hraw_eq : approx N 1 = NormedSpace.normalize raw := by
      simp only [clockSwitchedTraj, clockSwitchedStep, normalizedResidualUpdate,
        LinearIsometryEquiv.coe_refl, id_eq, field, hc0, mul_one, raw, h, approx]
    have hratio : h * (approx N 1).re = (approx N 1).imI := by
      rw [hraw_eq]
      unfold NormedSpace.normalize
      simp [raw, SpineSU2.qI]
      ring
    have htrig_eq : h * Real.cos h = Real.sin h := by
      have hre := congrArg QuaternionAlgebra.re heq
      have him := congrArg QuaternionAlgebra.imI heq
      rw [hre, him] at hratio
      simpa [curve] using hratio
    let g : ℝ → ℝ := fun u => Real.sin u - u * Real.cos u
    have hg_deriv : ∀ u : ℝ, HasDerivAt g (u * Real.sin u) u := fun u => by
      have h1 := (Real.hasDerivAt_sin u).sub ((hasDerivAt_id u).mul (Real.hasDerivAt_cos u))
      convert h1 using 1
      dsimp only [id]
      ring
    obtain ⟨c, ⟨hc0_lt, hch_lt⟩, hslope⟩ := exists_hasDerivAt_eq_slope g (fun u => u * Real.sin u)
      hh_pos (fun u _ => (hg_deriv u).continuousAt.continuousWithinAt) (fun u _ => hg_deriv u)
    have hc_lt_pi : c < Real.pi := by linarith [Real.pi_gt_three]
    have hsin_pos : 0 < Real.sin c := Real.sin_pos_of_pos_of_lt_pi hc0_lt hc_lt_pi
    have hcsin_pos : 0 < c * Real.sin c := mul_pos hc0_lt hsin_pos
    have hgh_eq : g h = 0 := by simp [g, htrig_eq]
    have hg0_eq : g 0 = 0 := by simp [g]
    rw [hgh_eq, hg0_eq, sub_zero, zero_div] at hslope
    linarith
  have hlim := hT1b3c field curve 1 1 1 (by norm_num) (by norm_num) (by norm_num)
    hunit htan hLip hbound hint hexact hvar
  refine ⟨hFne, ?_, hnonzero, fun N hN => ?_, hlim.2⟩
  · simpa only [approx, field, curve, LinearIsometryEquiv.coe_refl, id_eq, Nat.cast_ofNat] using hunroll
  · have h1 := hlim.1 N hN
    have hτ : ((1 / 2 : ℝ) * 1 ^ 2 + 1 / 2) * Real.exp 1 = Real.exp 1 := by ring
    rwa [hτ] at h1

/-- Witness 5: Concrete non-degenerate adaptive settling separation (`m = 3`, `D_in = 1`,
`D_out = 3`, uniform prior `p₀ = 1/3`, `η = 1`, `ε = 1/5` => `1 - ε = 4/5`) strictly off the
threshold knife edge, PLUS `m = 4` `S³ ⊂ ℍ ≅ SU(2)` `loheRHS` ODE instantiation (`(a0)`),
covering ALL sub-parts `(a0)`, `(a)`, `(b1)`, `(b2a)`, `(b3)`, `(c1)`, `(c2)` of Theorem 2:
- `m = 4` `loheRHS` ODE rooting: `oscContQuat p₄ s₄` stays on `S³ ⊂ ℍ`, matches
  `fin4ToQuat (oscAmpTraj p₄ 1 s₄ 1)` at `τ = 1/2`, and solves `HasDerivAt (oscContQuat p₄ s₄)
  (loheRHS ... (-diagDriveQuat s₄ ...)) 0` with nonzero velocity `loheRHS ... ≠ 0`;
- High-margin easy query (`Δ_easy = 4 log 2`): settles in EXACTLY `T_easy = 1` tick with STRICT
  overshoot `1 - 1/5 < oscProbTraj p₀ 1 s_easy 1 0` (`4/5 < 8/9`);
- Low-margin hard query (`Δ_hard = (4/7) log 2`): settles in EXACTLY `T_hard = 6` ticks with STRICT
  overshoot `1 - 1/5 < oscProbTraj p₀ 1 s_hard 6 0` (`24/7 > 3`);
- Satisfies explicit `(b2a)` margin criterion (`max 0 (3/4) + 1 = 7/4 ≤ 7/2 = τ_lower_hard`)
  giving `T_easy = 1 < 6 = T_hard`, positive strictly ascending Coherence Capital `0 < C(0) < C(6)`,
  exact `(b3)` `Θ(1/Δ)` sandwich & generalized `Δ → 0⁺` blowup (`p₀ 0 / (p₀ 0 + p₀ 1) = 1/2 < 4/5`),
  unconditional `(c1)` outer-probe `MotherPrimitive` conservation on BOTH non-orthogonal
  `[⟨oscStepDiag p₀ 1 s_hard 0, 0⟩]` AND orthogonal `[⟨gaugeRot01 3, ![0, 0, 1]⟩]`, AND
  `(c2)` zero outer-slot drift across ALL `t ≤ 6` on non-commutative FoldCore history
  `[⟨gaugeRot01 3, e₀⟩, ⟨gaugeRot12 3, e₁⟩]` acting on `x_ctx = e₂` (`h_out = ![1, 0, 0] ≠ 0`),
  conserving outer `MotherPrimitive.motherEnergy = -dotProduct h_out h_out = -1 < 0` for every
  `t ≤ 6` while driving inner winner `MotherPrimitive.motherEnergy ≤ -√(4/5)` at `T = 6`. -/
example :
    let q_in : Fin 1 → ℝ := ![1]
    let p₀ : Fin 3 → ℝ := fun _ => 1 / 3
    let Δ_easy : ℝ := 4 * Real.log 2
    let Δ_hard : ℝ := (4 / 7 : ℝ) * Real.log 2
    let cand_easy := gapFamilyCand (0 : Fin 3) Δ_easy
    let cand_hard := gapFamilyCand (0 : Fin 3) Δ_hard
    let s_easy := candidateDrive q_in cand_easy
    let s_hard := candidateDrive q_in cand_hard
    let p₄ : Fin 4 → ℝ := fun _ => 1 / 4
    let s₄ : Fin 4 → ℝ := ![3, 2, 1, 0]
    let fold_hist : List (GaugeFoldState 3) :=
      [⟨gaugeRot01 3, ![1, 0, 0]⟩, ⟨gaugeRot12 3, ![0, 1, 0]⟩]
    let x_ctx : Fin 3 → ℝ := ![0, 0, 1]
    let h_out := gaugeFoldAction (gaugeFoldList fold_hist) x_ctx
    let w_in_orth : List (GaugeFoldState 3) := [⟨gaugeRot01 3, ![0, 0, 1]⟩]
    let G_in_orth := gaugeFoldList (w_in_orth.map (innerFoldLift (D_out := 3)))
    let w_in_diag : List (GaugeFoldState 3) := [⟨oscStepDiag p₀ 1 s_hard 0, 0⟩]
    let G_in_diag := gaugeFoldList (w_in_diag.map (innerFoldLift (D_out := 3)))
    let c_lo := Real.log ((p₀ 1 / p₀ 0) * ((1 - (1 / 5 : ℝ)) / (1 / 5 : ℝ))) / 1
    let c_hi := Real.log (((1 - p₀ 0) / p₀ 0) * ((1 - (1 / 5 : ℝ)) / (1 / 5 : ℝ))) / 1
    ‖oscContQuat p₄ s₄ 0‖ = 1 ∧
    oscContQuat p₄ s₄ ((1 : ℕ) * (1 : ℝ) / 2) = fin4ToQuat (oscAmpTraj p₄ 1 s₄ 1) ∧
    HasDerivAt (oscContQuat p₄ s₄)
      (loheRHS (oscContQuat p₄ s₄ 0) (-diagDriveQuat s₄ (oscContQuat p₄ s₄ 0))) 0 ∧
    loheRHS (oscContQuat p₄ s₄ 0) (-diagDriveQuat s₄ (oscContQuat p₄ s₄ 0)) ≠ 0 ∧
    settlingTime p₀ 1 s_easy 0 (1 / 5) = 1 ∧
    1 - 1 / 5 < oscProbTraj p₀ 1 s_easy 1 0 ∧
    settlingTime p₀ 1 s_hard 0 (1 / 5) = 6 ∧
    1 - 1 / 5 < oscProbTraj p₀ 1 s_hard 6 0 ∧
    settlingTime p₀ 1 s_easy 0 (1 / 5) < settlingTime p₀ 1 s_hard 0 (1 / 5) ∧
    0 < thinkingCoherenceCapital q_in cand_hard 1 1 (oscProbTraj p₀ 1 s_hard 0) ∧
    thinkingCoherenceCapital q_in cand_hard 1 1 (oscProbTraj p₀ 1 s_hard 0)
      < thinkingCoherenceCapital q_in cand_hard 1 1 (oscProbTraj p₀ 1 s_hard 6) ∧
    (0 < c_lo ∧ c_lo ≤ Δ_hard * (settlingTime p₀ 1 s_hard 0 (1 / 5) : ℝ) ∧
      Δ_hard * (settlingTime p₀ 1 s_hard 0 (1 / 5) : ℝ) < c_hi + Δ_hard ∧
      Tendsto (fun Δ : ℝ =>
        (settlingTime p₀ 1 (candidateDrive q_in (gapFamilyCand (0 : Fin 3) Δ)) 0 (1 / 5) : ℝ))
        (nhdsWithin 0 (Set.Ioi 0)) atTop) ∧
    IsOrthogonal G_in_orth.R ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) G_in_orth.R)
        ![embedRectToComplex (colVec (concatVec h_out (0 : Fin 3 → ℝ))),
          embedRectToComplex (colVec (concatVec h_out (![1, 0, 0] : Fin 3 → ℝ)))]
      = -dotProduct h_out h_out ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 1) G_in_diag.R)
        ![embedRectToComplex (colVec (concatVec h_out (0 : Fin 3 → ℝ))),
          embedRectToComplex (colVec (concatVec h_out (oscAmpInit p₀).ofLp))]
      = -dotProduct h_out h_out ∧
    h_out ≠ 0 ∧
    -dotProduct h_out h_out = -1 ∧
    -dotProduct h_out h_out < 0 ∧
    (∀ t ≤ 6,
      outerSlot (jointThinkingState h_out p₀ 1 s_hard t) = h_out ∧
      motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) (1 : Matrix (Fin (3 + 3)) (Fin (3 + 3)) ℝ))
          ![embedRectToComplex (colVec (concatVec h_out (0 : Fin 3 → ℝ))),
            embedRectToComplex (colVec (jointThinkingState h_out p₀ 1 s_hard t))]
        = -dotProduct h_out h_out) ∧
    motherEnergy (Spine.Kr procrustesBondCoupling)
        (procrustesConn (N := 1) (1 : Matrix (Fin (3 + 3)) (Fin (3 + 3)) ℝ))
        ![embedRectToComplex (colVec (concatVec (0 : Fin 3 → ℝ) (Pi.single (0 : Fin 3) (1 : ℝ)))),
          embedRectToComplex (colVec (jointThinkingState h_out p₀ 1 s_hard 6))]
      ≤ -Real.sqrt (1 - 1 / 5) := by
  dsimp only
  set q_in : Fin 1 → ℝ := ![1]
  set p₀ : Fin 3 → ℝ := fun _ => 1 / 3
  set Δ_easy : ℝ := 4 * Real.log 2
  set Δ_hard : ℝ := (4 / 7 : ℝ) * Real.log 2
  set cand_easy := gapFamilyCand (0 : Fin 3) Δ_easy
  set cand_hard := gapFamilyCand (0 : Fin 3) Δ_hard
  set s_easy := candidateDrive q_in cand_easy
  set s_hard := candidateDrive q_in cand_hard
  set p₄ : Fin 4 → ℝ := fun _ => 1 / 4
  set s₄ : Fin 4 → ℝ := ![3, 2, 1, 0]
  set fold_hist : List (GaugeFoldState 3) :=
    [⟨gaugeRot01 3, ![1, 0, 0]⟩, ⟨gaugeRot12 3, ![0, 1, 0]⟩]
  set x_ctx : Fin 3 → ℝ := ![0, 0, 1]
  set h_out := gaugeFoldAction (gaugeFoldList fold_hist) x_ctx
  set w_in_orth : List (GaugeFoldState 3) := [⟨gaugeRot01 3, ![0, 0, 1]⟩]
  set w_in_diag : List (GaugeFoldState 3) := [⟨oscStepDiag p₀ 1 s_hard 0, 0⟩]
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hp₀ : IsPosProb p₀ := ⟨fun _ => by norm_num, by simp [p₀]⟩
  have hp₄ : IsPosProb p₄ := ⟨fun _ => by norm_num, by simp [p₄]⟩
  have h01 : (0 : Fin 3) ≠ 1 := by decide
  have hdrv_e : ∀ j : Fin 3, s_easy j = if j = 0 then Δ_easy else 0 := fun j => by
    change candidateDrive q_in cand_easy j = _
    rw [candidateDrive_eq]; simp [q_in, cand_easy, gapFamilyCand, dotProduct]
  have hdrv_h : ∀ j : Fin 3, s_hard j = if j = 0 then Δ_hard else 0 := fun j => by
    change candidateDrive q_in cand_hard j = _
    rw [candidateDrive_eq]; simp [q_in, cand_hard, gapFamilyCand, dotProduct]
  have hgap_e : HasSpectralGap s_easy 0 1 Δ_easy :=
    ⟨h01, by positivity, by rw [hdrv_e 0, hdrv_e 1]; simp [h01.symm],
      fun k hk => by rw [hdrv_e k, hdrv_e 1]; simp [hk, h01.symm]⟩
  have hgap_h : HasSpectralGap s_hard 0 1 Δ_hard :=
    ⟨h01, by positivity, by rw [hdrv_h 0, hdrv_h 1]; simp [h01.symm],
      fun k hk => by rw [hdrv_h k, hdrv_h 1]; simp [hk, h01.symm]⟩
  have htie_e : ∀ k : Fin 3, k ≠ 0 → s_easy k = s_easy 1 :=
    fun k hk => by rw [hdrv_e k, hdrv_e 1]; simp [hk, h01.symm]
  have htie_h : ∀ k : Fin 3, k ≠ 0 → s_hard k = s_hard 1 :=
    fun k hk => by rw [hdrv_h k, hdrv_h 1]; simp [hk, h01.symm]
  obtain ⟨⟨_, hT2a0_quat⟩, hT2a, ⟨hT2b1, _⟩, ⟨hT2b2a, _⟩, hT2b3, ⟨hT2c1, hT2c2⟩⟩ :=
    iterative_foldcore_oscillator_settling_time
  obtain ⟨hQ4_norm, hQ4_strob, hQ4_ode⟩ := hT2a0_quat p₄ s₄ 1 hp₄
  have hQ4_vel_ne : loheRHS (oscContQuat p₄ s₄ 0) (-diagDriveQuat s₄ (oscContQuat p₄ s₄ 0)) ≠ 0 := by
    set q4 := oscContQuat p₄ s₄ 0
    have hq4_eq : q4 = ⟨1 / 2, 1 / 2, 1 / 2, 1 / 2⟩ := by
      have hZ0 : oscContPartition p₄ s₄ 0 = 1 := by simp [oscContPartition, p₄]
      have hsq4 : Real.sqrt 4 = 2 := by
        rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
      have h4 : ∀ j : Fin 4, oscContAmp p₄ s₄ 0 j = 1 / 2 := fun j => by
        change Real.sqrt (p₄ j) * Real.exp (0 * s₄ j) / Real.sqrt (oscContPartition p₄ s₄ 0) = 1 / 2
        rw [hZ0]; simp [p₄, hsq4]
      ext <;> simp [q4, oscContQuat, fin4ToQuat, h4]
    have hqq : inner ℝ q4 q4 = 1 := by rw [real_inner_self_eq_norm_sq, hQ4_norm 0]; norm_num
    intro h0
    rw [loheRHS_eq_neg_tangentProj hqq] at h0
    have hre := congrArg QuaternionAlgebra.re h0
    simp [tangentProj, inner_neg_left, hq4_eq, diagDriveQuat, s₄, Quaternion.inner_def] at hre
    norm_num at hre
  have hlog8 : Real.log (((1 - p₀ 0) / p₀ 0) * ((1 - (1 / 5 : ℝ)) / (1 / 5 : ℝ))) = 3 * Real.log 2 := by
    have hval : ((1 - p₀ 0) / p₀ 0) * ((1 - (1 / 5 : ℝ)) / (1 / 5 : ℝ)) = (2 : ℝ) ^ (3 : ℕ) := by
      simp [p₀]; norm_num
    rw [hval, Real.log_pow]; norm_num
  have hlog4 : Real.log ((p₀ 1 / p₀ 0) * ((1 - (1 / 5 : ℝ)) / (1 / 5 : ℝ))) = 2 * Real.log 2 := by
    have hval : (p₀ 1 / p₀ 0) * ((1 - (1 / 5 : ℝ)) / (1 / 5 : ℝ)) = (2 : ℝ) ^ (2 : ℕ) := by
      simp [p₀]; norm_num
    rw [hval, Real.log_pow]; norm_num
  have hτ_e : settleTimeUpperReal p₀ 0 1 Δ_easy (1 / 5) = 3 / 4 := by
    unfold settleTimeUpperReal; rw [hlog8, one_mul]; dsimp only [Δ_easy]
    field_simp [hlog2_pos.ne']
  have hτ_h_lo : settleTimeLowerReal p₀ 0 1 1 Δ_hard (1 / 5) = 7 / 2 := by
    unfold settleTimeLowerReal; rw [hlog4, one_mul]; dsimp only [Δ_hard]
    field_simp [hlog2_pos.ne']; ring
  have hτ_h_hi : settleTimeUpperReal p₀ 0 1 Δ_hard (1 / 5) = 21 / 4 := by
    unfold settleTimeUpperReal; rw [hlog8, one_mul]; dsimp only [Δ_hard]
    field_simp [hlog2_pos.ne']; ring
  have hTe : settlingTime p₀ 1 s_easy 0 (1 / 5) = 1 := by
    have h := (hT2b1 q_in cand_easy p₀ 0 1 Δ_easy 1 (1 / 5) hp₀ one_pos hgap_e
      (by norm_num) (by norm_num)).2.2.2.2.2.2 htie_e
    rw [h, hτ_e]
    exact Nat.ceil_eq_iff (by norm_num) |>.mpr ⟨by norm_num, by norm_num⟩
  have hTh : settlingTime p₀ 1 s_hard 0 (1 / 5) = 6 := by
    have h := (hT2b1 q_in cand_hard p₀ 0 1 Δ_hard 1 (1 / 5) hp₀ one_pos hgap_h
      (by norm_num) (by norm_num)).2.2.2.2.2.2 htie_h
    rw [h, hτ_h_hi]
    exact Nat.ceil_eq_iff (by norm_num) |>.mpr ⟨by norm_num, by norm_num⟩
  have hexp3log2 : Real.exp (3 * Real.log 2) = 8 := by
    rw [show (3 : ℝ) * Real.log 2 = Real.log ((2 : ℝ) ^ (3 : ℕ)) by rw [Real.log_pow]; norm_num,
      Real.exp_log (by norm_num)]
    norm_num
  have hstrict_e : 1 - 1 / 5 < oscProbTraj p₀ 1 s_easy 1 0 := by
    have hprob : oscProbTraj p₀ 1 s_easy 1 0
        = p₀ 0 * Real.exp ((1 : ℕ) * 1 * s_easy 0) / oscPartition p₀ 1 s_easy 1 :=
      ((hT2a q_in cand_easy p₀ 0 1 Δ_easy 1 hp₀ one_pos hgap_e).2.1 1).2.2.1 0
    rw [hprob]
    unfold oscPartition
    rw [Fin.sum_univ_three, hdrv_e 0, hdrv_e 1, hdrv_e 2]
    simp only [p₀, Nat.cast_one, one_mul, mul_one, ↓reduceIte, Fin.isValue,
      show (1 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 0 by decide, mul_zero, Real.exp_zero]
    have hE_gt : (8 : ℝ) < Real.exp Δ_easy := by
      rw [← hexp3log2]
      exact Real.exp_lt_exp.mpr (by dsimp only [Δ_easy]; linarith)
    have hden_pos : (0 : ℝ) < 1 / 3 * Real.exp Δ_easy + 1 / 3 + 1 / 3 := by positivity
    rw [lt_div_iff₀ hden_pos]
    linarith
  have hstrict_h : 1 - 1 / 5 < oscProbTraj p₀ 1 s_hard 6 0 := by
    have hprob : oscProbTraj p₀ 1 s_hard 6 0
        = p₀ 0 * Real.exp ((6 : ℕ) * 1 * s_hard 0) / oscPartition p₀ 1 s_hard 6 :=
      ((hT2a q_in cand_hard p₀ 0 1 Δ_hard 1 hp₀ one_pos hgap_h).2.1 6).2.2.1 0
    rw [hprob]
    unfold oscPartition
    rw [Fin.sum_univ_three, hdrv_h 0, hdrv_h 1, hdrv_h 2]
    simp only [p₀, Nat.cast_ofNat, mul_one, ↓reduceIte, Fin.isValue,
      show (1 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 0 by decide, mul_zero, Real.exp_zero]
    have hE_gt : (8 : ℝ) < Real.exp (6 * Δ_hard) := by
      rw [← hexp3log2]
      exact Real.exp_lt_exp.mpr (by dsimp only [Δ_hard]; linarith)
    have hden_pos : (0 : ℝ) < 1 / 3 * Real.exp (6 * Δ_hard) + 1 / 3 + 1 / 3 := by positivity
    rw [lt_div_iff₀ hden_pos]
    linarith
  have hlt_sep : settlingTime p₀ 1 s_easy 0 (1 / 5) < settlingTime p₀ 1 s_hard 0 (1 / 5) :=
    (hT2b2a q_in cand_easy p₀ 0 1 q_in cand_hard p₀ 0 1 Δ_easy Δ_hard 1 hp₀ hp₀ one_pos
      hgap_e hgap_h (by dsimp only [Δ_easy, Δ_hard]; linarith)).1 (1 / 5) (by norm_num) (by norm_num)
      (by rw [hτ_e, hτ_h_lo]; norm_num)
  have hcap_all := (hT2a q_in cand_hard p₀ 0 1 Δ_hard 1 hp₀ one_pos hgap_h).2.2.2.2.2.2.2.2.2.2 1 1 one_pos
  have hcap_pos0 : 0 < thinkingCoherenceCapital q_in cand_hard 1 1 (oscProbTraj p₀ 1 s_hard 0) := by
    refine hcap_all.2.2.2.2 (fun j => ?_) 0
    have he : candidateBondEnergy q_in (cand_hard j) = -s_hard j := by
      simp [s_hard, candidateDrive]
    rw [he, hdrv_h j]
    split_ifs
    · dsimp only [Δ_hard]; linarith [hlog2_pos]
    · norm_num
  have hcap06 : thinkingCoherenceCapital q_in cand_hard 1 1 (oscProbTraj p₀ 1 s_hard 0)
      < thinkingCoherenceCapital q_in cand_hard 1 1 (oscProbTraj p₀ 1 s_hard 6) :=
    (strictMono_nat_of_lt_succ hcap_all.1) (by omega : 0 < 6)
  obtain ⟨hclo_pos, _, hsand, hblow_gen, hgap_fam⟩ :=
    hT2b3 p₀ 0 1 1 (1 / 5) hp₀ h01 one_pos (by norm_num) (by norm_num) (by simp [p₀]; norm_num)
  have hsand_h := hsand q_in cand_hard Δ_hard hgap_h
  have hblow := hblow_gen (fun _ => q_in) (gapFamilyCand (0 : Fin 3)) hgap_fam
  have hhout_eq : h_out = ![1, 0, 0] := by
    have h12_x : gaugeRot12 3 *ᵥ x_ctx = ![0, -1, 0] := by
      ext i; fin_cases i <;> simp [gaugeRot12, x_ctx, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have h01_m : gaugeRot01 3 *ᵥ (![0, -1, 0] : Fin 3 → ℝ) = ![1, 0, 0] := by
      ext i; fin_cases i <;> simp [gaugeRot01, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have h01_e1 : gaugeRot01 3 *ᵥ (![0, 1, 0] : Fin 3 → ℝ) = ![-1, 0, 0] := by
      ext i; fin_cases i <;> simp [gaugeRot01, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have hfold_eval : h_out = gaugeRot01 3 *ᵥ (gaugeRot12 3 *ᵥ x_ctx) +
        (gaugeRot01 3 *ᵥ (![0, 1, 0] : Fin 3 → ℝ) + ![1, 0, 0]) := by
      simp [h_out, fold_hist, gaugeFoldAction, gaugeFoldList, gaugeFoldComp, gaugeFoldId,
        Matrix.mulVec_mulVec]
    rw [hfold_eval, h12_x, h01_m, h01_e1]
    ext i; fin_cases i <;> simp
  have hhout_ne : h_out ≠ 0 := by
    intro h0
    have := congrArg (fun v : Fin 3 → ℝ => v 0) (hhout_eq.symm.trans h0)
    simp at this
  have hhout_dot : -dotProduct h_out h_out = -1 := by
    rw [hhout_eq]; simp [dotProduct, Fin.sum_univ_three]
  have hc1_orth_pack := hT2c1 fold_hist x_ctx w_in_orth (![1, 0, 0] : Fin 3 → ℝ)
  have hc1_orth : IsOrthogonal (gaugeFoldList (w_in_orth.map (innerFoldLift (D_out := 3)))).R :=
    hc1_orth_pack.2.2.2.2.2.2 (by
      intro g hg
      simp only [w_in_orth, List.mem_singleton] at hg
      subst hg
      exact isOrthogonal_gaugeRot01_local (by omega))
  have hc1_orth_en := (hc1_orth_pack.2.2.2.2.2.1 h_out).1
  have hc1_diag_en := ((hT2c1 fold_hist x_ctx w_in_diag (oscAmpInit p₀).ofLp).2.2.2.2.2.1 h_out).1
  have hall_le6 : ∀ t ≤ 6,
      outerSlot (jointThinkingState h_out p₀ 1 s_hard t) = h_out ∧
      motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 1) (1 : Matrix (Fin (3 + 3)) (Fin (3 + 3)) ℝ))
          ![embedRectToComplex (colVec (concatVec h_out (0 : Fin 3 → ℝ))),
            embedRectToComplex (colVec (jointThinkingState h_out p₀ 1 s_hard t))]
        = -dotProduct h_out h_out := fun t _ =>
    let hc := hT2c2 fold_hist x_ctx q_in cand_hard p₀ 0 1 Δ_hard 1 hp₀ one_pos hgap_h t
    ⟨hc.2.1, (hc.2.2.2.2.2.1 h_out).2⟩
  have hmother_in6 :=
    ((hT2c2 fold_hist x_ctx q_in cand_hard p₀ 0 1 Δ_hard 1 hp₀ one_pos hgap_h 6).2.2.2.2.2.2
      (1 / 5) (by norm_num) (by norm_num) (le_of_eq hTh)).2
  exact ⟨hQ4_norm 0, hQ4_strob 1, hQ4_ode 0, hQ4_vel_ne,
    hTe, hstrict_e, hTh, hstrict_h, hlt_sep, hcap_pos0, hcap06,
    ⟨hclo_pos, hsand_h.2.2.1, hsand_h.2.2.2, hblow⟩,
    hc1_orth, hc1_orth_en, hc1_diag_en,
    hhout_ne, hhout_dot, by rw [hhout_dot]; norm_num, hall_le6, hmother_in6⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (2 KERNEL-CHECKED `.rooted` `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_autonomous_vs_multiband_depth_expressivity : NodeMeta :=
  { decl := ``autonomous_vs_multiband_depth_expressivity, rung := 0, kind := .proven,
    root := .rooted,
    title := "STRICT-LYAPUNOV DISSIPATIVE CEILING VS NON-DISSIPATIVE ISOMETRIC-TRANSPORT ESCAPE & MULTI-TICK COMPOSITIONAL DEPTH (KURAMOTO + BRIDGELOHE + RETRACTION + DEPTH-LIMIT ROOTING) - proves discrete strict-Lyapunov (IsStrictLyapunovOn) and continuous Hilbert gradient-flow (Ascent.gradientFlow_hasDerivAt, instantiated on MotherPrimitive.motherEnergy via motherEnergy_u1_eq_kuramoto and kuramoto_hasGradientAt) ceilings forbidding nontrivial returns, periodic cycles A -> B -> A (A != B), energy barrier crossings, and escape from invariant sublevel basins with unique fixed points; certifies discrete reciprocal double-well retraction-Euler descent bodyRetractionStep u h (exact tangency, unit-norm, inner-product, and energy-drop identities; strict Lyapunov on unitSphereSet with derived disjoint antipodal basins posBasin and negBasin for 0 < h <= 2; sharp failure for every h > 2; rooted to MotherPrimitive on procrustesBondCoupling and -t = loheRHS on H = SU(2)); constructively breaks every strict-Lyapunov ceiling via zero-existential explicit clock-switched C0-C2 schedules in SO(D) (D >= 2, certified IsOrthogonal and det = 1) and non-abelian SU(2) = S^3 (su2EscG1 * su2EscG2 != su2EscG2 * su2EscG1, leaving span{1,i}) crossing E = 0 from posBasin into negBasin and settling deeper inside negBasin, forming exact 2-periodic alternating C0-C2 orbits A -> B -> A (impossible for any strict Lyapunov flow; generalized to any unit c0*e0 + s0*e1 with 0 < |c0| < 1 in SO(D) and any unit A in H), driving 3-slot operator composition for D >= 3 and 0 < h <= 2 with certified det = 1 non-Abelian separation (dist = sqrt 2) and active band-2 descent in both basins, unrolling any L-layer non-autonomous schedule with (1 + h*L_lip) fixed-isometry Lipschitz stability (b3b), and proving the genuine continuous-depth O(1/N) ODE convergence limit (b3c, U = refl) via LoheContinuousDepthLimit.normalizedResidualUpdate_ode_localError_le",
    paper := "TimeAsDepthAndAdaptiveSettling.lean; MotherPrimitive.lean; Kuramoto.lean; KuramotoFlowGlobal.lean; BridgeLohe.lean; NormalizedResidualRetraction.lean; LoheContinuousDepthLimit.lean" }

def node_iterative_foldcore_oscillator_settling_time : NodeMeta :=
  { decl := ``iterative_foldcore_oscillator_settling_time, rung := 0, kind := .proven,
    root := .rooted,
    title := "ITERATIVE FOLDCORE OSCILLATOR SETTLING TIME, CONTINUOUS-TIME loheRHS ODE ROOTING, ADAPTIVE THETA(1/Delta) HORIZON & OUTER-SLOT CONSERVATION (BRIDGELOHE + MOTHERPRIMITIVE + COHERENCE CAPITAL + FOLDCORE ROOTING) - roots the discrete sphereRetraction competition trajectory oscAmpTraj as the exact stroboscopic time-(t*eta/2) sample of the continuous-time sphere gradient flow oscContAmp of (1/2)<diag(s)*a, a> and proves at m = 4 on S^3 subset H = SU(2) that oscContQuat solves the exact upstream Lohe oscillator ODE HasDerivAt (oscContQuat p0 s) (loheRHS (oscContQuat p0 s tau) (-diagDriveQuat s (oscContQuat p0 s tau))) tau; for m competing candidates with MotherPrimitive bond energies E_j = -dotProduct q_in (cand j), drives s_j = -E_j, spectral gap Delta = s_w - s_r > 0 (s_k <= s_r for k != w), positive prior p0, and eta > 0, proves ||a(t)|| = 1, IsPosProb oscProbTraj, strictly geometrically growing odds p_w(t)/p_k(t) = (p0 w / p0 k)*exp(t*eta*(s_w - s_k)), strict monotone p_w(t) -> 1, strict meanCandidateEnergy descent, and strict affine thinkingCoherenceCapital (energyReserveCapital) ascent certifying CapitalLegal, CertifiedStep, and telescoping production; proves sharp two-sided bounds settleTimeLowerReal <= settlingTime <= ceil(settleTimeUpperReal) (exact equality when non-winners tie at s_r and at m = 2), strict high-margin vs low-margin separation T_easy < T_hard under explicit margin criterion and for all small eps in (0, eps0), exact Theta(1/Delta) sandwich c_lo <= Delta*T_settle < c_hi + Delta and generalized T_settle(Delta) -> +inf as Delta -> 0+ for any gap-Delta candidate family (for p0 w / (p0 w + p0 r) < 1 - eps); welds innerFoldLift to GaugeFoldState and innerSlotLift proving zero outer-slot drift and unconditional MotherPrimitive outer-probe energy conservation across arbitrary inner operators and settling ticks T while driving inner winner bond energy <= -sqrt(1 - eps) for T >= T_settle",
    paper := "TimeAsDepthAndAdaptiveSettling.lean; BridgeLohe.lean; MotherPrimitive.lean; NormalizedResidualRetraction.lean; CoherenceCapitalPlatonicLohe.lean; CertifiedCoherenceGrowth.lean; FoldCoreGaugeCapitalBridge.lean; ContinuousCurveFiberSymbolicTransport.lean" }

end Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
