# L2 — Foundation/ library inventory (built + lib-unbuilt)

Repo: `/Users/parzival/workspace/foundation-main` @ `d6ce82b5` (main). Read-only survey, 2026-09-22.
Scope: `Foundation/` (251 files). A sibling agent covers `experiments/` and `docs/`.
All `file:line` citations below were checked mechanically: the cited line contains the named declaration
(script `cites.txt` in this directory; 2 off-by-one hits were corrected by hand).

Method. Every `.lean` file was comment/string-stripped (nested `/- -/`, `--`, string literals) and parsed
for `theorem|lemma|def|structure|...` with namespace tracking (`decls.json`, 9,104 declarations). All 560
registry `decl:` names in `generated/registry.yaml` resolved to a parsed declaration (0 unmatched). Module
docstrings were read for every file; every special-focus file (Task 4) was read in full or by full
statement list, and the proofs of the headline results were opened.

---------------------------------------------------------------------------------------------------

## 0. Headline numbers

| quantity | value |
|---|---|
| files in `Foundation/` | 251 (229 built via `Foundation.lean`, 22 lib-unbuilt) |
| lines | 112,170 (built 102,351; unbuilt 9,819) |
| `theorem`+`lemma` | **5,887** (5,689 theorem + 198 lemma) |
| `def`/`abbrev`/`structure`/`inductive`/`class` | 3,135 |
| registry nodes | 560 = 559 `proven` theorems + 1 `assumed` def (`Foundation.Rung1.K_BKT`, `Critical.lean:20`, "IMPORTED 2/π") |
| share of theorems that are registered | **9.5 %** (559 / 5,887) |
| theorems with no binders (closed, concrete statements) | 1,098 — of which **872 are in the CLR-witness/adaptive-process cluster G** |
| theorems with proof body ≤ 2 lines | 1,057; ≥ 20 lines: 589 |
| `sorry`/`admit`/`axiom`/`opaque`/`native_decide`/`implemented_by`/`extern`/`unsafe`/`partial`/`sorryAx`/`ofReduceBool` in code | **0 hits** (all 73 raw-grep hits are inside comments/docstrings) |

Only `set_option`s in code: `maxHeartbeats` (6), `maxRecDepth` (5), `synthInstance.maxHeartbeats` (1), two linters.
`AXIOM_ALLOWLIST.txt` lists only `propext`, `Classical.choice`, `Quot.sound` as active entries (spine
axioms are commented placeholders); no `axiom` declaration exists anywhere in `Foundation/`.

---------------------------------------------------------------------------------------------------

## 1. Cluster map (Task 1)

Stats: files / lines / theorems / registered theorems / unbuilt files. Full per-file tables are in the
Appendix. Cluster assignment script: `clusters.py`.

| # | cluster | files | lines | thms | reg | unbuilt |
|---|---|---:|---:|---:|---:|---|
| A | Bessel / von Mises analytic core (+ CLR bulk law, channel capacity) | 11 | 2,123 | 76 | 26 | 0 |
| B | Kuramoto gradient flow, LaSalle, critical points, basins, Fiedler, KKT | 25 | 4,986 | 173 | 69 | 4 files / 623 ln |
| C | Nonreciprocal flows, currents, Stuart–Landau, null-broadcast | 15 | 3,929 | 189 | 73 | 0 |
| D | Gibbs / EP / stochastic thermodynamics / estimator bookkeeping | 19 | 6,395 | 214 | 63 | 2 / 251 |
| E | Phase grid → generator / Haar-Gibbs / process-limit seams | 18 | 8,685 | 306 | 24 | 0 |
| F | Jump-process, clock, word-law measure infrastructure | 24 | 20,710 | 1,003 | **1** | 1 / 1,208 |
| G | CLR coupling-learning witnesses & adaptive joint processes (incl. growth-in-size families) | 40 | 35,671 | 2,298 | 19 | 8 / 6,353 |
| H | Addressed banks, association, credit, memory algebra | 35 | 10,037 | 831 | 60 | 6 / 1,345 |
| I | Coherence capital, growth certificates, Nursery/runtime contracts | 21 | 8,585 | 346 | 66 | 0 |
| J | NPD / Fold / graph, gauge and cycle topology, mode maps | 18 | 5,408 | 261 | 63 | 1 / 39 |
| K | BKT / 2D-XY physics | 5 | 1,665 | 40 | 30 | 0 |
| L | Matrix (Lohe/SU(2)) oscillators & upstream sphere/quaternion geometry | 10 | 2,660 | 93 | 38 | 0 |
| M | Rung1/Rung2 geometry + meta | 10 | 1,316 | 57 | 27 | 0 |
| | **total** | 251 | 112,170 | 5,887 | 559 | 22 / 9,819 |

**What the registry hides.** Clusters F and G hold 50 % of all lines and 56 % of all theorems but only
20 of 559 registered nodes (3.6 %). Conversely, the thin algebraic clusters A, K, L, M are 30–75 %
registered. The registry is therefore a good map of the *early, identity-level* program and a poor map
of where the proof effort of the last ~6 weeks actually went (measure-theoretic jump processes and
designed learning witnesses). G's registered nodes are mostly "guarantees" `structure … : Prop` bundles
proven by `where` (e.g. `ExplicitCLRCouplingLearningWitness.lean:741`,
`TargetCausalTwoStepCLRWitness.lean:1211`), so one node can stand for 30–60 concrete facts.

### Per-cluster: three strongest results

Generality key: **G** = generic over types/sizes; **F** = finite state; **C** = concrete fixed instance.

**A. Bessel / von Mises core** — honest special-function analysis from integral definitions.
1. `In_recurrence` `BesselFamily.lean:74` — (n+1)Iₙ₊₁(K) = (K/2)(Iₙ(K) − Iₙ₊₂(K)) for all n, K; von
   Mises integral definition, FTC + product-to-sum. G. No hypotheses.
2. `R0_two_div_pi_bound` `R0Interval.lean:253` — 0.3031 < R₀(2/π) < 0.3033, kernel-certified via Wallis
   integrals, degree-11 Taylor with explicit remainder (`I0_taylor_le`, `I1_taylor_le`). C but real work.
3. `scha_sharp` `BesselTuran.lean:316` — K(1 − R₀(K)²) < 2R₀(K) for K > 0 (Turán-type, via
   `I1_sub_In3_pos`). G. Also `R0_strictMonoOn` `R0Monotone.lean:215` (R₀ strictly increasing on
   [0,∞), variance-positivity proof).
   Related: `clrDrift_eq_neg_grad_vonMisesPotential` `CLR.lean:43` (bulk CLR drift = −V′(K); scalar,
   one bond, target-free). `channelCapacity_hasDerivAt` `ChannelCapacity.lean:106` refutes a corpus
   claim (dC/dβ = β(1−R₀²−R₀/β), not R₀). Caveat: `channelCapacity` and `vmEntropy` are *defined*
   by closed Bessel forms; the mutual-information meaning is not formalized, so
   `channelCapacity_eq_entropy_deficit` (`:80`) is a `log` ring identity.

**B. Kuramoto flow / LaSalle / basins**
1. `kuramoto_converges_to_PLMs` `KuramotoFlowGlobal.lean:338` — for every n, every real K (no symmetry
   assumed) and every initial x ∈ ℝⁿ, every ω-limit point of the constructed global Kuramoto gradient
   flow is critical (∇H = 0). Built on an in-repo LaSalle
   (`lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow` `LaSalle.lean:149`, generic over
   real Hilbert spaces) plus global existence via Picard–Lindelöf. G, deterministic, fixed K.
   Gap: nonemptiness of the ω-limit is never proven (state space is ℝⁿ, not the torus); no
   convergence to a single point, no rate (no Łojasiewicz).
2. `differentiableEdgeEigenbranch_derivative` `FiedlerEdgeIntegrity.lean:153` — for a symmetric
   weighted Laplacian and a *supplied* differentiable unit eigenbranch under one-edge perturbation,
   λ′(0) = (v_a − v_b)². G; branch existence is a premise (honestly stated).
3. `grounded_quadform_posDef` `GroundedLaplacian.lean:85` — a grounded weighted Dirichlet form is
   positive definite when every vertex connects to a grounded vertex. G.
   Unbuilt but notable: `StrongPLMBasin.omegaLimit_eq_singleton` `StrongPLMBasin.lean:151` and
   `dist_to_center_le_exp` (`:115`) — exponential contraction and singleton ω-limit *given* uniform
   strong monotonicity μ on a forward-invariant set (both premises supplied; the restricted-Kuramoto
   wrapper `:196` discharges only the velocity premise).

**C. Nonreciprocal flows / currents**
1. `directNonreciprocalFlow_no_scalarPotential` `NonreciprocalFlow.lean:174` — if K_ij ≠ K_ji the
   directed Kuramoto field has no global C² scalar potential (mixed-partial obstruction). G.
2. `slFlow_eq_neg_grad_add_residuals` `StuartLandauReciprocalCLR.lean:309` — exact Stuart–Landau
   decomposition: flow = −∇(reciprocal potential) + rotation residual + directed-diffusive residual. G.
3. `kuramotoGrad_eq_symPart` `Cancellation.lean:178` — the Kuramoto gradient sees only symPart K. G.
   Also important for learning: `symUpdate_broadcast_null` `NullBroadcast.lean:107` — a bond-symmetric
   learning signal (e.g. a global scalar reward) times the antisymmetric sin-eligibility trace has
   identically zero symmetric part, so it cannot train reciprocal couplings; the differenced signal
   δᵢ − δⱼ is not killed (`:135`). G, pure linear algebra, genuinely useful negative result.

**D. Gibbs / EP / stochastic thermodynamics** — see §4 for details.
1. `finiteTempEP` `FiniteTempEP.lean:206` — finite-temperature equilibrium propagation, exact. G, F.
2. `relativeEntropyVelocity_eq_neg_entropyProduction` `FiniteMarkovThermodynamics.lean:352` — finite
   H-theorem: under detailed balance, d/dt KL(p‖π) = −(Schnakenberg EP) ≤ 0, with strict negativity
   off edge-balance (`:500`). G over finite state, strictly positive rates (sparse version in
   `SparseNoisyOscillatorThermodynamics.lean`).
3. `freeEnergy_sub_equilibrium_eq_relativeEntropy` `FiniteNonequilibriumFreeEnergy.lean:77` —
   F[p] − F_eq = β⁻¹ KL(p‖Gibbs). G, F.
   Runner-up: `sparseNoisyKuramoto_integralFluctuationTheorem` `SparseOscillatorFluctuationTheorem.lean:382`
   (IFT ⟨e^{−Σ}⟩ = 1 on single-site-move Kuramoto chains; fixed K).

**E. Grid → continuum seams**
1. `dyadicSparseKuramotoRateEquilibria_tendsto` `SparseKuramotoGibbsLimitBinding.lean:376` — the
   actual sparse cyclic Kuramoto chains have the finite Gibbs law as equilibrium at every dyadic
   level, and their pushed-forward Gibbs laws converge weakly to the Haar-reference torus Gibbs law.
   G (any sites, K, β>0, mobility>0). Equilibrium measures only.
2. `actualDyadicSparseKuramotoGenerator_converges_to_finiteFourierImage`
   `FiniteFourierGeneratorAlgebra.lean:580` — uniformly over all grid configurations, the chain's rate
   generator applied to any finite Fourier observable converges to the Langevin generator image. G.
3. `cyclicSparseRateGenerator_eq_multivariateThermalGridGenerator`
   `DyadicKuramotoGeneratorDynkinBinding.lean:538` — exact identification (with seam windings) of the
   chain generator and the thermal grid generator. G.
   Boundary results are candid: `gridLaw_mutuallySingular_haar` `TorusHaarGibbsLimit.lean:303` (grid
   laws ⟂ Haar, so no entropy/KL transfer); `WeakProcessLimitCertificate.tendsto`
   `OscillatorProcessLimit.lean:59` is a Prokhorov-style *certificate* theorem — tightness,
   identification, uniqueness are premises. No process-level torus Langevin limit exists.

**F. Jump/clock infrastructure** (1,003 theorems, 1 registered) — real measure theory, no shortcuts.
1. `finiteClock_thinningLaw` `CountableMarkedLocalClocks.lean:3639` — a bounded-rate thinning
   construction from explicit iid proposals has exactly the law of the seeded jump process, and its
   marked word is a Poisson word law. G.
2. `infiniteClockedMeasure_nonexplosive` `InfiniteClockedMarkovProcess.lean:420` — Ionescu–Tulcea
   all-time skeleton × iid exponential clocks is a.s. nonexplosive. G, finite state.
3. `expectedClockTail_le` `FiniteRankedProgressAbsorption.lean:683` — ranked local progress ⇒
   E[completion] ≤ rank·blockLength/progressProbability (drift telescoping, not a product bound). G.
   Also `markedClock_independentIncrements` (`CountableMarkedLocalClocks.lean:3524`),
   `map_sortedTimes_pi_eq_factorial_restrict_monotone` (`OrderedArrivalOrderStatisticsAll.lean:331`).
   These are library-grade and upstreamable; they exist to carry cluster G's witnesses.

**G. CLR learning witnesses & adaptive joint processes** — the closest thing to "learning while
running"; see §4(i)/(iv).
1. `sizeParametricStarChain_localPolynomialCompletion_capstone`
   `SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean:1178` — for every
   task count m: a continuous-time joint (phase, coupling-record) jump process with exponential holds
   is a probability law, a.s. nonexplosive, a.s. reaches a terminal state whose decoded coupling is
   the CLR-learned field with no residual above threshold, with E[#jumps] = O((m+1)⁵) and
   E[physical time] = O((m+1)⁴). Size-parametric (∀ m) but a *designed* family: 4-point phase
   alphabet, fixed target table, exogenous phase-clamp table, global unique-hot selector.
2. `squareChain_phase51_capstone` `SquareChainInfiniteVolume.lean:2679` — infinite-volume process on
   the half-line square chain built from countable local marked clocks: measurable, probability law,
   a.s. unique càdlàg local-clock solution, finitely many events in bounded space-time boxes, finite-
   volume stopped laws converge on cylinders (`:2472`). G in initial state satisfying `GoodAt 0`;
   fixed q=4 geometry.
3. `cascade_terminal_retention` `BoundedDegreeLearningGadgetCascade.lean:450` — for any bounded-degree
   `ChainGeometry` with mask size q ≥ 3: the actual CLR cascade selects tasks in order, terminates
   with no hot task, and every task's residual ends strictly below its initial residual. G over
   geometries, but targets/initial levels are constructed so that the cascade works.
   Unbuilt: `every_finite_prefix_reached_ae` `SquareChainLearningLiveness.lean:938` — a.s. every
   finite prefix of an infinite prescribed curriculum is eventually learned (IL-01; see §2).

**H. Addressed banks / association / memory algebra**
1. `addressedTargetError_after_regularizedProtectedInnovation` `RegularizedProtectedInnovation.lean:85` —
   the ridge-regularized projected update multiplies the new-cue error by exactly λ/(‖p‖²+λ), while
   (`:40`) every orthonormal protected readout is unchanged. G (any real inner-product space).
2. `extendedProtectedSpan_finrank_eq_succ` `ProtectedSubspaceGrowth.lean:120` — adding a cue with
   nonzero innovation grows the protected rank by exactly one (Gram–Schmidt growth). G.
3. `sh01_learning_probability` `BoundedLocalAssociationLearning.lean:1455` — the only theorem where an
   EP-style *sampled* contrast (16,384 literal Bernoulli draws from a two-state conditional Gibbs law
   of a Kuramoto pair, `conditional_EP` `:1194`) yields, with probability ≥ 31/32, a bounded integer
   write that lowers fresh expected risk by ≥ 1/2048 and leaves the other cell untouched. C (2 cells,
   one update, binary 0/π phases), but end-to-end and honest.
   Also `retention_forces_zero_plasticity_kuramoto` `RetentionPlasticity.lean:226` (a Hebbian cos-code
   write overlapping a stored pattern cannot be both retentive and plastic; G) and unbuilt
   `multiwellPhasePotential_line_secondDeriv_pos_of_discrimination` `MultiwellPhaseMemoryCurvature.lean:304`.

**I. Capital / growth certificates / Nursery**
1. `oscillatorCapital_gradientFlow_hasDerivAt` `OscillatoryCoherenceCapitalGrowth.lean:87` — with capital
   := richness·(ceiling − H), along the Kuramoto gradient flow dC/dt = richness·‖∇H‖²; with a
   directed-gain overlay the rate can turn negative (`:206`). G, but it is energy dissipation at fixed
   K relabelled as "capital".
2. `differentiation_energy` `Growth.lean:277` and `localSpawnEnergy_ge` (`:114`) — spawning a node at the
   neighbour consensus phase is the global minimum of its local energy; differentiation strictly
   lowers energy. G (any neighbour set); `kuramoto_prune_energy` (`:189`) exact restriction on prune.
3. `exactFiniteSuppliedNovelPrefixStream` `PhysicalNurseryGrowthRefinement.lean:1046` — sequential
   protected-innovation writes on novel cues keep every earlier target exactly while growing rank. G
   (linear algebra).
   Hollow flags: `legalityGate_capitalLegal` (`CertifiedCoherenceGrowth.lean:56`) is monotone by
   construction (the gate returns `before` if capital would fall); `TwoSectorFlowLaw.capitalMonotone`
   (`:172`) assumes both factors nonnegative with nonnegative derivatives; `capital_deriv`
   (`Capital.lean:50`) is the real product rule.

**J. NPD / Fold / topology**
1. `kuramotoGrad_restrict_prolong_pushforward` `KuramotoTopologyTransport.lean:188` — exact lumping:
   restricted child Kuramoto force at a prolonged phase = parent Kuramoto gradient with pushforward
   couplings. G.
2. `plmFingerprint_lipschitz` `ModeMap.lean:101` — mode fingerprint is k·2δ-Lipschitz. G.
3. `rootedTwistPotential_coboundary` `GaugeCycleExactness.lean:49` — antisymmetric twist with zero
   triangle sums is a coboundary (discrete Poincaré lemma on the complete graph). G.

**K. BKT / 2D-XY**
1. `vortex_marginality` `VortexMarginality.lean:69` — sign/zero of F = (πK − 2)log(R/a) exactly at
   K = 2/π, with coefficients derived from the annulus integrals (`vortex_energy_coefficient`). G in
   a, R, K (the free-energy functional form is modelled).
2. `mcbryan_spencer_two_point_bound` `McBryanSpencer.lean:141` — McBryan–Spencer bound; the contour
   shift identity `hshift` is a hypothesis.
3. `nelson_kosterlitz_jump` `NelsonKosterlitz.lean:165` — conditional: if the renormalized stiffness
   drives vortex free energy to 0 at T_c⁻ then K_c = 2/π and η → 1/4.

**L. Matrix oscillators**
1. `network_composition_mother` `NetworkComposition.lean:639` — constrained gradient of the matrix
   (SU(2)) mother energy at a site equals −4·(network Lohe velocity). G.
2. `exists_quaternion_toMatrixℂ_eq` `QuaternionSU2.lean:184` — every SU(2) matrix is a unit quaternion
   image. G.
3. `residualDepth_terminalError_tendsto_zero` `LoheContinuousDepthLimit.lean:252` — discrete Gronwall
   ⇒ normalized-residual depth scheme error → 0 (local-error premise supplied). G.

**M. Rung-2 geometry**
1. `no_balanced_unit_tight_frame_fin5_dim3` `CoherenceSelection.lean:370` — no balanced unit tight
   5-frame in ℝ³. C (fixed dims), nontrivial.
2. `equiangular_card_le_dim` `Simplex.lean:69` — equiangular set with c < s has n ≤ d+1. G.
3. `balanced_unit_tight_four_equiangular` `CoherenceSelection.lean:434` — balanced unit tight 4-frame
   is the regular tetrahedron (inner products −1/3). C.

---------------------------------------------------------------------------------------------------

## 2. The 22 unbuilt files (Task 2)

**Why unreachable.** None is imported by `Foundation.lean` or by any built file (checked by
reverse-import grep), and `git log -S` shows none was *ever* imported into `Foundation.lean`
(`lakefile.toml` default target = `Foundation` only). They are not WIP-with-sorry and not superseded
predecessors: each was "source-qualified" by a *focused* build + axiom audit in a research-lane receipt
and then left out of the aggregator. They are orphaned side branches.

| batch (receipt/commit) | files | status in receipts |
|---|---|---|
| "stranded four" `6c2fb0b1` 2026-08-25 (decision `lmw2-e9e893a1…`) | NestedAddressCount, BindingSettledState, EndpointArrowBlind, **EPAlternation** | focused build + audit of 15 theorems passed, blessed three only |
| Nursery multiwell five `00da0a6e` 2026-08-26 | SupportedStationarityGeometry, SupportedKuramotoStationarity, **EstimatorDescentMargin**, **MultiwellPhaseMemory**, MultiwellPhaseMemoryCurvature | qualified (G1) |
| PLM basin `be72f0b3` 2026-08-26 | **StrongPLMBasin**, CueWithdrawalRecall | qualified |
| Phase 47 `ad941c23`, `9dc99a14`, `8b7734d1` 2026-09-01 | FiniteMarkedJumpCensor, …LocalSelectedStarTrace, …LocalSelectedStarTraceContinuousTime | qualified |
| 2026-09-02 `64cbc02b`, `81e85f3a`, `12459f00`, `242e53da` | …LocalVolumeRateStabilization, …LocalFixedBudgetCylinderCompatibility, …CoreUpdateCompatibility ("axiom audit pending" in commit msg), …FixedBudgetSharpGood, …CountCoreGeneratorCompatibility | IV-03/04/05 bundle |
| SH-06 `a8d88c22` 2026-09-12 | ExecutableAssociationKernel, ExecutableAssociationController | source admission complete |
| IL-01 `734b77b9`, `bf1a25e0` 2026-09-05 | SquareChainLearningLiveness | first attempt: source built, frozen audit failed (`_root_.Lean.MetaM` elaboration in the audit script); repaired-source qualification decision 2026-09-06 COMPLETE "with zero credit effects" |

Later phases (50/51: `BoundedDegreeLearningGadget*`, `SquareChain{Local,InfiniteVolume}`) *were*
integrated and do not depend on the Phase-47/IV side branches, so those branches are dead ends in the
build graph even though they compile.

**Compile checks (4 of 22, one at a time, `lake env lean <file>`, no Mathlib rebuild triggered;
dependency `.olean`s dated after the dependencies' last source commits):**

| file | exit | wall | output |
|---|---|---|---|
| `EstimatorDescentMargin.lean` | 0 | 52 s | none |
| `MultiwellPhaseMemory.lean` | 0 | 16 s | 5 linter warnings (unused section vars, `<;>`), 0 errors |
| `StrongPLMBasin.lean` | 0 | 36 s | 4 linter warnings, 0 errors |
| `EPAlternation.lean` | 0 | 26 s | none |

Logs: `cc_*.log` in this directory. `SquareChainLearningLiveness.lean` (the most scientifically
interesting unbuilt file) was not checked (budget of 4 used on the Task-4 files).

**Content quality of unbuilt files** (from reading): EPAlternation and EstimatorDescentMargin are thin
(see §4); StrongPLMBasin/CueWithdrawalRecall are clean conditional Gronwall arguments;
MultiwellPhaseMemory(+Curvature) is the most original memory content in the repo (§4 iii);
SupportedStationarity* is minimum-norm least squares (range/kernel) for Kuramoto edge drifts; the
Phase-47/IV files are large measure-theoretic extensions of the star-chain process; SquareChainLearningLiveness
states a.s. eventual learning of every finite prefix of an infinite prescribed curriculum.

---------------------------------------------------------------------------------------------------

## 3. sorry / axiom scan (Task 3)

Comment- and string-aware scan of all 251 files plus `Foundation.lean` for `sorry, admit, axiom,
opaque, native_decide, decide := true, implemented_by, extern, unsafe, partial, sorryAx, debug_assert,
ofReduceBool`: **zero hits in code.** Raw grep finds 73 hits, all in comments or docstrings
(e.g. "no sorry", "No new axiom", `Meta.lean:22-26` NodeKind doc). The only non-theorem registry node
is the `assumed` def `K_BKT := 2/π` (`Critical.lean:20`), a definition, not an `axiom`. The code is
kernel-clean in the narrow sense; the honesty risk is in *premises and structure fields*, catalogued
below, not in escape hatches.

---------------------------------------------------------------------------------------------------

## 4. Special focus: an oscillator mind that learns locally while it runs (Task 4)

### What the formal "oscillator" is

Three different carriers appear, and none is the target system:

1. **Deterministic Kuramoto gradient flow** on ℝⁿ with **fixed** K (`KuramotoFlowGlobal.lean`), amplitude
   frozen. Global existence, LaSalle to critical points.
2. **Finite-state thermal jump chains** on dyadic phase grids `Fin sites → Fin q` with Boltzmann-biased
   single-site moves and **fixed** K (`FiniteNoisyOscillatorThermodynamics`, `SparseNoisy…`,
   `FinitePhaseGridGeneratorConsistency`). Exact Gibbs detailed balance, H-theorem, IFT, generator
   convergence to the Langevin generator; no process-level torus limit.
3. **Joint (phase, coupling-record) processes** where coupling writes happen: only for designed
   witnesses (Fin 4 / 4-site / 8-site / star chain of size m / bounded-degree gadget chains / half-line
   square chain), phases on a 4-point (0, π/2, π, 3π/2) grid.

### (i) Local learning on couplings during the oscillator's own dynamics

| file | exact content | generality | premises discharged? | assessment |
|---|---|---|---|---|
| `FiniteTempEP.lean` | `gibbsTilt_hasDerivAt` (:103): d/dλ⟨A⟩_{u−λL}|₀ = −β Cov(A,L). `gibbsLossGrad_hasDerivAt` (:150): ∂_K⟨L⟩ = β Cov(L, ∂_K u). `finiteTempEP` (:206): ∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged. | any finite nonempty ι, any u differentiable in one scalar K, any β | only `hu` (per-state differentiability) | **Real, correct, general, elementary** (quotient rule + Cov symmetry). Static equilibrium identity; one scalar parameter (multi-parameter follows coordinatewise). Nothing about reaching the Gibbs state, finite nudge, sampling, or a dynamic update. Never instantiated on the actual `finiteKuramotoEnergy` with K_ij as parameter; only on affine toy energies (Mouth, Zeeman) and a 2-state pair (SH-01). |
| `CLR.lean` | `clrDrift_eq_neg_grad_vonMisesPotential` (:43): K̇ = η[c R₀(K) − 2K/r] = −V′(K). | one scalar bond, c constant | none needed | Real; the bulk CLR is target-blind (unsupervised coherence-Hebbian). |
| `CLRCouplingFieldDynamics.lean` | `selectedReciprocalCLREuler` (:62): one Euler step of `clrDrift` written to (i,j) and (j,i); symmetric-preserving (:69); equals an addressed delta update when the step matches (:109). Negative: `one_drift_forbids_two_distinct_targets` (:161). | any n | operator-split: `Parameters.coupling` immutable, so "phase jump then new Parameters" — no joint all-time law here | Honest seam; the negative result is the important one: bare CLR cannot serve two different targets at one gain. |
| `ExplicitCLRCouplingLearningWitness.lean` | `derivedCLRCouplingStepGuarantees` (:741): on a fixed 4-site path, one positive-rate phase jump (rate 4e³/π²) produces cos Δφ = 1, one CLR Euler write moves bond (0,1) from 2 to 3/2 + R₀(2)/8, contracts addressed error (:386), keeps protected readouts, and positive-probability cylinder in the infinite clocked law. | **C** (Fin 4, target 7/4 chosen "at the source-alignment error-flip boundary") | all derived | One-step existence witness; `bareCLR_cannot_serve_two_targets_at_one_gain` (:662) again. |
| `EPAlternation.lean` (unbuilt, compiles) | `ep_premises_of_inert` (:71): in a measurement slot the directed gain is 0, so the field equals −½∇H of the symmetric coupling, scheduler frozen, and `finiteTempEP` holds (re-exported). `alternation_no_leak` (:114): pointwise field equality on measurement intervals. | any n | reciprocity of snapshot is a premise | **Thin**: scheduler bookkeeping + `gainControlled 0 = symmetric` + re-export of finiteTempEP. No trajectory, settling, or learning claim (self-declared). |
| `EstimatorDescentMargin.lean` (unbuilt, compiles) | `loss_strictly_decreases_of_estimator_error` (:88): quadratic upper model + ‖ĝ − g‖ ≤ ε + margin ⇒ loss(x − ηĝ) < loss(x). | any real inner-product space | quadratic upper model is a *definition supplied as hypothesis*; not discharged for any Gibbs loss | Generic inexact-GD lemma, no oscillator content. |
| `Zeeman.lean` | `drivenEnergy_bddBelow` (:107): Kuramoto + phase-clamp field −Σhᵢcos(θᵢ−φᵢ) bounded below (unlike a linear ω-tilt); `zeeman_hasGradientAt` (:129); `zeemanEarMagEP`/`zeemanEarPhaseEP` (:170/:197): finiteTempEP instantiated for h and φ. | G | yes | Useful design fact (clamp input is EP-compatible); EP parts are one-line instantiations. |
| `Mouth.lean` | `mouthCouplingEP_affine` (:97) = finiteTempEP at an affine bond; `wta_*` (:124–148) are `ring` identities for a 2-output WTA Hessian. | G / C | yes | Registered 7 nodes; content ≈ instantiation + 2×2 algebra. Winner selection dynamics explicitly open. |
| `LangevinEstimatorRefinement.lean` | `StagedEstimatorReceipt.observed_error_le_total` (:106): six supplied stage errors sum (triangle inequality). `basinEstimator_conditionally_refines_finiteTempEP` (:243): finiteTempEP + receipt + two supplied bridge errors. `quadraticBarrier_conditionally_bounds_escape` (:353): escape ≤ prefactor·e^{−mr²/2T}·horizon given a supplied constant-hazard law and a supplied Arrhenius bridge. | G | **all physical content in receipts** (mixing, burn-in, basin-vs-global, barrier-to-rate) | Bookkeeping; honest but hollow as physics. |
| `CenteredEPRefinesTwoSlotProtectedUpdate.lean` | `centeredFiniteTempEP_conditionalResidualDecomposition` (:454): measured centered contrast = exact gradient + nudge + settle + sampling + calibration + observation errors (telescoping), and the device write differs from the ridge-protected update by explicit residuals. | G | residuals supplied | Accounting identity; nothing bounds any residual. |
| `OscillatorySystemRealization.lean` | structure `CLRFiniteTempTaskRealization` (:228) with **field `clr_is_negative_taskGradient` (:239)**: β Cov(L, ∂u) = −clrDrift. Then `expectedTaskLoss_alongCLRLine_hasDerivAt` (:287): loss derivative along CLR = −drift². | G | **the CLR = −task-gradient bridge is a supplied field** | This is the crux gap stated in Lean: the local rule that actually runs (CLR) is not proven to descend a task loss; EP gives the gradient but is not the rule that runs. |
| `BoundedLocalAssociationLearning.lean` | `conditional_EP` (:1194) on a 2-state Kuramoto pair; `sh01_learning_probability` (:1455). | C | all derived, incl. Chebyshev sampling bound | The only end-to-end *sampled EP contrast* learning theorem. Binary phases, 2 cells, one update. |
| `NullBroadcast.lean` | §1-C above. | G | — | Constrains rule design: scalar reward × sin-trace is null on reciprocal couplings. EP's statistic cos(θᵢ−θⱼ) is symmetric, so EP is *not* killed. |
| Star-chain / gadget / square-chain families (G) | CLR Euler writes gated by *local* phase alignment of the selected star, inside genuine Markov/jump laws with exponential clocks, a.s. absorption, polynomial time bounds. | size-parametric designed families | selector reads **global** residuals vs a **fixed target table**; phase clamp table exogenous (Phase 42) or co-calibrated (Phase 43+) | Closest formal object to "learning while running", but the learning signal (which mask, which sign) is controller structure; CLR supplies only the write magnitude. |

**Precise gap to a simulated oscillator network that learns by a local rule on its couplings while
running.** What would have to be proved, and what exists:

1. *Joint dynamics.* Needed: a joint process (θ(t), K(t)) with K̇_ij = f(θ_i, θ_j, K_ij, local error_i,
   local error_j) running concurrently with the phase dynamics. Exists: only operator-split Euler writes
   and designed jump processes on 4-point phase alphabets; no ODE/SDE with a coupling equation; no joint
   potential ("proves no … joint state/parameter potential", `StuartLandauReciprocalCLR.lean` header).
2. *The rule is a gradient.* Needed: a theorem that the running local rule's drift, averaged over the
   phase dynamics, equals (or is positively aligned with) −∇_K E_Gibbs[L]. Exists: `finiteTempEP` gives
   the gradient as a clamped/free contrast of ⟨∂_K u⟩; the rule that runs (CLR) is target-blind and its
   alignment with the task gradient is a supplied field (`OscillatorySystemRealization.lean:239`) or
   engineered through phase clamps.
3. *Estimator from dynamics.* Needed: mixing/ergodicity of the fixed-K chain (spectral gap, or even
   KL(p_t‖π) → 0) to turn time averages into the Gibbs averages EP needs. Exists: pointwise H-theorem
   (dKL/dt ≤ 0) only; **no convergence-to-equilibrium, mixing time, ergodic theorem, or concentration
   for Markov time averages anywhere** (grep: none). Sampling concentration exists only for iid draws
   (SH-01 Chebyshev).
4. *Descent while running.* Needed: two-timescale / stochastic-approximation theorem (slow K, fast θ)
   giving E[L(K_t)] decreasing or convergence to stationary points. Exists: nothing (grep for
   timescale/stochastic approximation/Robbins: only comments). `EstimatorDescentMargin` is a one-step
   deterministic lemma whose smoothness premise is never discharged for the Gibbs loss.
5. *Continuum.* All thermodynamics is finite-state; the torus appears only via weak convergence of
   equilibrium Gibbs laws and generator convergence. `gridLaw_mutuallySingular_haar` shows KL/entropy
   statements cannot be transported naively.

### (ii) Thermodynamics / negentropy

| file | exact content | generality | assessment |
|---|---|---|---|
| `GibbsEntropy.lean` | d⟨u⟩/dβ = Var (:72); Var ≥ 0; ⟨u⟩ monotone; dS_G/dβ = −β Var; S_G antitone on β ≥ 0 (:173). | finite ι, scalar u | Real textbook exponential-family facts. |
| `FiniteNonequilibriumFreeEnergy.lean` | `thermodynamicNegentropy` (:64) := KL(p‖Gibbs_β(E)); `freeEnergy_sub_equilibrium_eq_relativeEntropy` (:77): F[p] − F_eq = β⁻¹ KL; `equilibriumFreeEnergy_le` (:127). | finite, strictly positive p | Real. This is the repo's formal "negentropy" and it is exactly KL-to-Gibbs. Note sign convention exp(−βE) here vs exp(+βu) in GibbsEntropy/FiniteTempEP (u = −H/K). |
| `FiniteMarkovThermodynamics.lean` | KL ≥ 0 from log x ≤ x−1 (:64); Schnakenberg EP ≥ 0 (:208); EP = 0 ⇔ edge balance (:242); d/dt KL(p‖π) = −EP under detailed balance (:352) and < 0 off balance (:500). | finite, strictly positive off-diagonal rates, **time-independent** | Real, general. |
| `FiniteNoisyOscillatorThermodynamics.lean` | Boltzmann-biased symmetric attempts on `FinitePhaseConfiguration` with the actual Kuramoto energy: local detailed balance, Gibbs stationary (:183); `passive_noisyKuramoto_capitalRate_nonpositive` (:211): *if* scale·capitalRate ≤ dKL/dt then capitalRate ≤ 0. | finite grid, full-support attempts, fixed K | Real instance; the capital statement is conditional on a supplied calibration inequality. Sparse single-site version: `SparseNoisyOscillatorThermodynamics.lean:588,599`. |
| `FiniteOscillatorFluctuationTheorem.lean` | uniformization preserves DB; normalized path probabilities; Crooks ratio; IFT (:316); medium entropy = −βΔE under local DB (:519); noisy-Kuramoto IFT (:588). | finite, **single time-homogeneous kernel**; forward/backward differ only by initial law | Real. No time-dependent protocol, so no Jarzynski/Crooks with work, and therefore nothing about the entropy cost of *changing K*. |
| `ChannelCapacity.lean` | closed-form von Mises capacity; derivative; decomposition of CLR potential at the CLR fixed point (:139). | scalar | Mutual information is not formalized; capacity is a definition. Records a refutation of a corpus claim. |
| `CoherenceShannonRepair.lean` | "damage recovery ≥ 1/4" from supplied loss numbers. | — | Arithmetic over supplied `ShannonRepairLosses`; not information theory. |
| `CoherenceCapitalThermodynamics.lean` | `generalizedCapitalEntropyProduction_nonnegative` (:75), `noInput_capitalChange_nonpositive` (:116): linear arithmetic from two supplied inequalities (`IsCapitalNegentropyConversion`, `IsOpenSystemResourceLedger`). `capitalStorage_requires_freeEnergy` (:183): with the finite Gibbs identity, (scale/β)ΔC ≤ ΔF_neq. | G | Honest "second-law boundary", but the tie of capital to negentropy is a *supplied* calibration; no theorem identifies capital with KL, heat, or MI (the header says so). |
| `ContinuumThermodynamicLimitTransfer.lean` | `ThermodynamicScalarLimits.continuumLaw` (:114): if scalar ledgers converge, the limiting scalars satisfy the same (in)equalities. | G | Limit of inequalities; convergence receipts supplied. |
| `EnergyAccountedLearningStep.lean` | `energyChange_le_accumulatedLedger` (:64): telescoping of supplied per-step bounds. | G | Bookkeeping; explicitly "not joules/heat/Landauer". |
| `Capital.lean` | C := I_φ·ρ; `capital_deriv` (:50) product rule; saturation bound. | ℝ | Definition + product rule; registered 3 nodes. |

### (iii) Continual memory / retention

| file | exact content | generality | assessment |
|---|---|---|---|
| `ApproximateProtectedRetention.lean` | `approximateProtectedRetention` (:32): a physical write ε-close to the ideal ridge-protected update changes every protected readout by ≤ ε‖cue‖; `observedTargetError_le_regularizedFactor_add` (:172): target error ≤ λ/(‖p‖²+λ)·old + writeError·‖c‖ + observation error. | real inner-product space, orthonormal protected cues | Real but elementary (Cauchy–Schwarz + exact ridge factor). Memory = linear addressed bank; the device-closeness ε is a premise. |
| `CurrentMemorySeparation.lean` | typed symmetric "memory" vs antisymmetric "current" subspaces; `phaseOnlyCurrentTrajectory_suppliedMemoryReadout` (:218): memory readout constant along a trajectory *that is defined with constant memory*; `overlappingRankOneMemoryWrite_changes_readout` (:237). | G | **Hollow by the file's own admission** ("agree … by construction … not learned or empirical memory evidence"), yet 6 registered nodes. |
| `MultiwellPhaseMemory.lean` (unbuilt, compiles) | edge potential = stiffness·∏_{a∈stored}(1 − cos(gap − storedGap_a)); every stored pattern is stationary and stays stationary after inserting new memories (:176); insertion multiplies prior curvature weight by (1 − cos(Δgap)) and can zero it (:218, :234). | any finite graph, any finite memory set | **Most genuinely memory-like content.** A product-of-wells higher-order (not pairwise Kuramoto) energy; harmonic order grows with #memories (self-declared, not fixed-complexity capacity). |
| `MultiwellPhaseMemoryCurvature.lean` (unbuilt) | exact second directional derivative at a stored pattern = Σ_e w_e (Δdirection_e)² (:234); strictly positive on non-gauge directions if each stored factor discriminates and edge differences detect gauge (:304). | G | Real pointwise Hessian result; no neighbourhood, basin, or recall dynamics. |
| `StrongPLMBasin.lean` (unbuilt, compiles) | exponential contraction and singleton ω-limit given uniform strong monotonicity μ on a forward-invariant C (:115, :151); restricted-Kuramoto wrapper (:196) discharges only the velocity premise. | Hilbert space | Conditional Gronwall. The two geometric premises (uniform μ, invariance) are exactly what would make it a memory theorem, and they are not discharged for any Kuramoto or multiwell instance. `CueWithdrawalRecall.lean:142` builds a decoder-margin recall bound on top, same premises. |
| `SupportedKuramotoStationarity.lean` (unbuilt) | minimum-norm edge-weight correction making a target phase stationary; infeasible below that norm (:137). | G | Real linear algebra (range/kernel); a lower bound on the coupling change needed to store a pattern as a fixed point. |
| `RetentionPlasticity.lean` | `retention_forces_zero_plasticity_kuramoto` (:226): a Hebbian cos-code write overlapping an old pattern cannot preserve it and store the new one. | G | Real impossibility result. |

Missing for continual memory in an oscillator: a theorem that a *learning rule running on K* creates a
multiwell/strong-basin landscape (all current memory results either assume the landscape — multiwell —
or operate on a linear bank); capacity for pairwise Kuramoto couplings; basin size / retention under
the joint dynamics.

### (iv) Growth / topology

| file | exact content | generality | assessment |
|---|---|---|---|
| `BoundedDegreeLearningGadgets.lean` / `…Process.lean` / `…Cascade.lean` | For any `ChainGeometry` (edges, masks of size q ≥ 3, path-shaped overlap, degree bound D): mask Gram matrix computed from incidence (:103); aligned CLR mask write = scheduled displacement (:277); the jump law preserves the sharp-good invariant along every positive-probability path (`gadgetSharpGood_path` `…Process.lean:305`); cascade terminal retention (`…Cascade.lean:450`). | size- and geometry-parametric | Real combinatorics + process invariants. "Growth" = more tasks/masks on a designed chain, targets and initial levels constructed to make the cascade exact. None of the 70 theorems in these three files is registered. |
| `SizeParametricStarChain*` (11 built + 7 unbuilt, ~17.8k lines) | Phase 42: ∀m CLR cascade on degree-3 star chain, residual recurrence factor 1/4, total squared error drop (20m+40)d² (`SizeParametricStarChainCLRWitness.lean:1976`). Phase 43–46: embed as finite-record-budget adaptive Markov process; a.s. absorption at the learned field with E[clock] ≤ block·ε⁻¹ (`…Absorption.lean:1409`); phase-local write gate with O((m+1)⁵) jumps / O((m+1)⁴) physical time (`…LocalContinuousTimeCompletion.lean:1178`). | ∀ m (fixed per theorem; no cross-m projectivity) | The strongest formal learning-process results in the repo. Locality: write gate reads only the selected star's three center-arm cosines; the *selector* is global and target-table driven. Physical rates use the decoded pre-field (thermal Kuramoto on the 4-point grid). |
| `CertifiedCoherenceGrowth.lean` | legality gates, certified/hybrid traces monotone (:92 etc.), two-sector flow monotone given sector premises (:172); `regularizedProtectedInnovation_taskFit_and_protection` (:341). | G | Mostly certification layer (monotone by construction or by premises); the task-fit part is the ridge update from H. `taskFitScore` is explicitly *not* capital. |
| `Growth.lean` | spawn at consensus is global min (:114), FOC/SOC, prune is exact restriction (:189), differentiation strictly lowers energy (:277). | G | Real, local, small. No theorem about repeated growth or its effect on learning/capacity. |

---------------------------------------------------------------------------------------------------

## 5. Learning ↔ negentropy / information (Task 5)

**Verdict: no formal statement ties learning to negentropy or information.** Evidence:
- The EP objects (`gibbsMeanOf`, `gibbsCov`) and the KL/negentropy objects (`relativeEntropy`,
  `thermodynamicNegentropy`, `gibbsEquilibrium`) never co-occur: EP is used in 12 files, KL in 7, and
  the sets are disjoint (grep).
- No mutual information, Landauer, Jarzynski/work-protocol, or learning-efficiency definition exists
  (grep for mutual/Landauer/Jarzynski/protocol returns only comments that disclaim them).
- The only capital–negentropy link is `IsCapitalNegentropyConversion`, a supplied inequality
  (`CoherenceCapitalThermodynamics.lean`), and `taskFitScore` is explicitly not capital.
- `ChannelCapacity` defines capacity in closed form; its MI meaning is "carried corpus-side".
- Fluctuation theorems use one time-homogeneous kernel, so no statement about entropy produced *by
  changing couplings*.

**Natural theorems, stated in this codebase's existing definitions.**

(T1) *EP/Boltzmann gradient = KL gradient between clamped and free measures* (Ackley–Hinton–Sejnowski
form). Let `ι := V × H` finite, `E : ℝ → ι → ℝ` with `∀ s, HasDerivAt (fun K => E K s) (E' s) K₀`,
`p_K := gibbsEquilibrium β (E K)` (`FiniteNonequilibriumFreeEnergy.lean:37`), data
`q : StrictProbabilityDistribution V`, `marg p_K` its V-marginal, and the clamped law
`c_K (v,h) := q v · p_K(h | v)`. Then

    HasDerivAt (fun K => relativeEntropy q (marg (p K)))
               (β * (mean (c K₀) E' − mean (p K₀) E')) K₀,

and `relativeEntropy (c K) (p K) = relativeEntropy q (marg (p K))` (chain rule, conditionals agree).
So the KL between clamped and free joint Gibbs measures is minimized by the local contrast
⟨∂_K E⟩_clamped − ⟨∂_K E⟩_free; for Kuramoto, ∂_{K_ij}E = −cos(θᵢ−θⱼ) is a bond-local Hebbian
statistic. **Proof is within reach of existing lemmas:** KL(q‖marg p_K) = Σ q log q − Σ_v q(v)·log
Σ_h e^{−βE_K(v,h)} + log Z_K, and both log-partition derivatives are `gibbsFree_hasDerivAt`
(`HellmannFeynman.lean:46`) applied once with ι := V×H and once per v with ι := H. What is missing is only
marginal/conditional plumbing for `StrictProbabilityDistribution`. The EP relation is then:
`finiteTempEP` is the λ→0 version where the "clamp" is the loss tilt rather than hard clamping.

(T2) *Nudge as information.* With p_λ ∝ exp(β(u − λL)) (FiniteTempEP convention),
KL(p₀‖p_λ) = βλ⟨L⟩₀ + log Z_λ − log Z₀ ≥ 0, first λ-derivative 0 at λ=0, second derivative β²Var₀(L).
Hence the EP finite-nudge signal costs O(λ²) nats of distinguishability; a one-screen corollary of
`gibbsTilt_hasDerivAt` + `relativeEntropy_nonnegative`.

(T3) *Entropy production per learned bit* (Horowitz–Esposito / Goldt–Seifert "stochastic thermodynamics
of learning"). State space `ι := X × 𝒦` (phase grid × finite coupling grid); rates bipartite (each jump
changes x or k, not both); x-jumps obey local detailed balance for E(x,k), k-jumps are the learning
rule. Define `I(p) := relativeEntropy p (marg_X p ⊗ marg_𝒦 p)`. Split the Schnakenberg production
(`FiniteMarkovThermodynamics.entropyProduction`) into Σ_x + Σ_𝒦, both ≥ 0 edgewise (the existing
`pairEntropyProduction_nonnegative` already gives this per edge), and prove

    Σ_𝒦 = d/dt S(marg_𝒦 p) + (medium entropy flow of 𝒦-jumps) − l_𝒦 ≥ 0,
    where l_𝒦 := (𝒦-jump contribution to d/dt I)   ["learning rate", nats/time],

i.e. information the couplings acquire about the phases is paid for by the couplings' own entropy
production: l_𝒦 ≤ dS_𝒦/dt + σ_medium,𝒦. This is exactly "intelligence as negative entropy" in
theorem form and would use the existing rate/EP/KL machinery unchanged; it needs bipartite-rate
structure and marginalization, both absent today.

(T4) Missing prerequisite for any Landauer-type statement: a time-inhomogeneous (protocol) version of
`FiniteOscillatorFluctuationTheorem` with work W = Σ ΔE at coupling updates, giving ⟨e^{−β(W−ΔF)}⟩ = 1
and ⟨W⟩ ≥ ΔF + β⁻¹ΔKL.

---------------------------------------------------------------------------------------------------

## 6. Honest overall assessment

**Real, credit-worthy content (beyond the registry):**
- A kernel-clean, sorry-free, axiom-free ~112k-line library. The measure-theoretic jump-process layer
  (F, 20.7k lines) is serious formalization (Ionescu–Tulcea skeletons, Poisson word laws, thinning,
  order statistics, ranked absorption with drift telescoping) and is almost entirely unregistered.
- The finite stochastic-thermodynamics core (D) is correct and general: finite-T EP, Gibbs
  fluctuation identities, F − F_eq = β⁻¹KL, Schnakenberg EP ≥ 0, H-theorem, IFT, detailed-balance
  Kuramoto grid chains.
- The grid→torus seams (E) contain real analysis (seam-safe generator identification, uniform Fourier
  Taylor envelopes, weak convergence to Haar-Gibbs), candid about stopping short of process limits.
- The size-parametric CLR joint processes (G) are the most sophisticated learning-process theorems:
  a.s. absorption at a learned field with polynomial expected physical time, ∀ m.
- Several sharp negative results that should guide design: bare CLR cannot serve two targets
  (`CLRCouplingFieldDynamics.lean:161`), scalar broadcast is null on reciprocal couplings
  (`NullBroadcast.lean:107`), retention/plasticity incompatibility (`RetentionPlasticity.lean:226`),
  capacity-derivative refutation (`ChannelCapacity.lean:106`), grid/Haar mutual singularity.

**Hollow or thin content (including some registered nodes):** `Capital.lean` (product rule),
`Mouth.lean` WTA `ring` identities and EP instantiations, `CurrentMemorySeparation` (constant memory by
construction; 6 registered nodes), `CertifiedCoherenceGrowth` gates (monotone by construction),
`TwoSectorFlowLaw` (premise ⇒ conclusion), `LangevinEstimatorRefinement` / `CenteredEP…` /
`EnergyAccountedLearningStep` (triangle inequality / telescoping over supplied receipts),
`CoherenceCapitalThermodynamics` (linear arithmetic over supplied calibrations), `CoherenceShannonRepair`
(arithmetic over supplied losses), `EPAlternation` (scheduler + re-export), `ChannelCapacity`
identities (closed forms by definition). Cluster G's 872 closed theorems are mostly concrete numerics
about fixed carriers and ablation "controls".

**Bottom line for the program goal.** The library proves (a) the *gradient formula* EP needs, exactly,
for finite Gibbs ensembles, (b) the *thermodynamic bookkeeping* for fixed-coupling oscillator chains,
and (c) *designed* joint phase/coupling processes that provably finish a prescribed curriculum. It
does not prove that any local rule running on couplings during oscillator dynamics descends a task
loss, that the dynamics sample the Gibbs averages EP needs (no mixing results), that such learning
retains memories, or any learning–negentropy relation. T1 above is the cheapest bridge: ~one file on
top of `gibbsFree_hasDerivAt`, and it would put EP, KL, and a bond-local Hebbian contrast in one
theorem.

---------------------------------------------------------------------------------------------------

## Appendix — per-file table by cluster

### A Bessel / von Mises analytic core

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| BesselTuran | 417 | 12 | 3 | built |
| R0Interval | 350 | 21 | 2 | built |
| EntropySpectrum | 262 | 11 | 5 | built |
| R0Monotone | 236 | 6 | 2 | built |
| BesselFamily | 210 | 7 | 3 | built |
| ChannelCapacity | 189 | 7 | 4 | built |
| BesselDeriv | 140 | 4 | 1 | built |
| BandEdge | 103 | 3 | 3 | built |
| Bessel | 99 | 3 | 1 | built |
| CLR | 59 | 1 | 1 | built |
| WeylDenominator | 58 | 1 | 1 | built |

### B Kuramoto gradient flow, LaSalle, critical points & basins

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| FiedlerEdgeIntegrity | 524 | 19 | 7 | built |
| ProjectedAscent | 493 | 13 | 8 | built |
| GroundedLaplacian | 411 | 10 | 3 | built |
| RestrictedKuramotoFlow | 399 | 22 | 3 | built |
| KuramotoFlowGlobal | 359 | 18 | 3 | built |
| PhaseAlignmentInstantiation | 254 | 8 | 4 | built |
| StrongPLMBasin | 216 | 8 | 0 | **UNBUILT** |
| BindingRelaxation | 204 | 4 | 4 | built |
| KKT | 194 | 2 | 2 | built |
| LaSalle | 193 | 6 | 6 | built |
| KuramotoFlow | 162 | 3 | 2 | built |
| Kuramoto | 160 | 5 | 5 | built |
| SupportedKuramotoStationarity | 155 | 6 | 0 | **UNBUILT** |
| BindingContraction | 151 | 4 | 4 | built |
| BindingSettledState | 142 | 4 | 0 | **UNBUILT** |
| TopOneMarginStability | 119 | 6 | 3 | built |
| GduPrecondition | 117 | 4 | 2 | built |
| NormalizationFlowObstruction | 112 | 6 | 3 | built |
| SupportedStationarityGeometry | 110 | 6 | 0 | **UNBUILT** |
| HellmannFeynman | 106 | 2 | 2 | built |
| SelectionFlowCommutation | 106 | 5 | 3 | built |
| MarginStablePhysicalSelection | 102 | 5 | 1 | built |
| CycleBarrier | 93 | 4 | 1 | built |
| Ascent | 64 | 2 | 2 | built |
| Fiedler | 40 | 1 | 1 | built |

### C Nonreciprocal flows, currents, Stuart-Landau

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| NonreciprocalFlow | 674 | 40 | 21 | built |
| StuartLandauReciprocalCLR | 609 | 31 | 7 | built |
| WeightedDirectedQuotient | 552 | 26 | 4 | built |
| ApproximateLockedQuotient | 311 | 12 | 2 | built |
| CurrentMemorySeparation | 308 | 14 | 6 | built |
| Cancellation | 243 | 9 | 6 | built |
| NullBroadcast | 209 | 11 | 5 | built |
| GeneralizedDirectedLoheField | 205 | 8 | 5 | built |
| NormalizedResidualRetraction | 202 | 13 | 3 | built |
| StuartLandauNoPotential | 180 | 5 | 2 | built |
| TransitiveTriadResidualAlgebra | 99 | 7 | 3 | built |
| AttentionResidualJacobianBridge | 98 | 4 | 3 | built |
| ValueCurrentResidualPowerBridge | 84 | 1 | 1 | built |
| StuartLandauEnergyRate | 80 | 4 | 3 | built |
| CandidateIndependentBypassObstruction | 75 | 4 | 2 | built |

### D Gibbs / EP / stochastic thermodynamics

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| SparseNoisyOscillatorThermodynamics | 642 | 29 | 3 | built |
| FiniteOscillatorFluctuationTheorem | 641 | 26 | 4 | built |
| CenteredEPRefinesTwoSlotProtectedUpdate | 586 | 14 | 1 | built |
| FiniteMarkovThermodynamics | 582 | 19 | 8 | built |
| ThermalEpochCapitalLegality | 482 | 14 | 1 | built |
| ContinuumThermodynamicLimitTransfer | 429 | 13 | 3 | built |
| SparseOscillatorFluctuationTheorem | 417 | 17 | 2 | built |
| LangevinEstimatorRefinement | 382 | 14 | 1 | built |
| EngineRuntimeBridge | 326 | 7 | 7 | built |
| FiniteNoisyOscillatorThermodynamics | 257 | 11 | 3 | built |
| Zeeman | 249 | 8 | 7 | built |
| CoherenceCapitalThermodynamics | 236 | 8 | 4 | built |
| FiniteTempEP | 233 | 5 | 3 | built |
| GibbsEntropy | 217 | 6 | 5 | built |
| Mouth | 195 | 7 | 7 | built |
| FiniteNonequilibriumFreeEnergy | 163 | 4 | 3 | built |
| EPAlternation | 136 | 3 | 0 | **UNBUILT** |
| EstimatorDescentMargin | 115 | 4 | 0 | **UNBUILT** |
| EnergyAccountedLearningStep | 107 | 5 | 1 | built |

### E Phase grid -> generator / Haar-Gibbs / process limits

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| UniformTorusGeneratorConsistency | 837 | 18 | 1 | built |
| DyadicKuramotoGeneratorDynkinBinding | 803 | 24 | 1 | built |
| FiniteFourierTaylorEnvelope | 769 | 25 | 1 | built |
| DyadicKuramotoLocalCharacteristics | 719 | 19 | 1 | built |
| FiniteFourierGeneratorAlgebra | 656 | 25 | 1 | built |
| FinitePeriodicGeneratorConvergence | 609 | 21 | 1 | built |
| PeriodicPhaseGridRemainder | 596 | 28 | 2 | built |
| TorusHaarGibbsLimit | 596 | 26 | 4 | built |
| FinitePhaseGridGeneratorConsistency | 585 | 18 | 3 | built |
| ClockedOscillatorIncrementBound | 470 | 20 | 0 | built |
| FiniteGridDynkinMartingale | 426 | 21 | 1 | built |
| SparseKuramotoGibbsLimitBinding | 414 | 20 | 2 | built |
| OscillatorContinuumRestingPoint | 388 | 11 | 1 | built |
| OscillatorPathTightness | 294 | 15 | 1 | built |
| DyadicClockedOscillatorBinding | 204 | 5 | 1 | built |
| ActualTimedOscillatorBinding | 132 | 4 | 1 | built |
| OscillatorProcessLimit | 113 | 3 | 1 | built |
| ActualTimedOscillatorRestriction | 74 | 3 | 1 | built |

### F Jump-process / clock / word-law measure infrastructure

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| CountableMarkedLocalClocks | 3691 | 251 | 0 | built |
| FiniteRangeLineGraphicalProcess | 1476 | 79 | 0 | built |
| FiniteRecordBudgetAdaptiveProcess | 1443 | 88 | 0 | built |
| PhysicalTimeDynkinLaw | 1440 | 52 | 0 | built |
| FiniteMarkedJumpCensor | 1208 | 61 | 0 | **UNBUILT** |
| OrderedArrivalOrderStatisticsAll | 1111 | 48 | 0 | built |
| FinitePushedRateJumpProcessClock | 993 | 40 | 0 | built |
| InfiniteClockedFiniteShadow | 932 | 34 | 0 | built |
| FiniteRankedProgressAbsorption | 917 | 28 | 0 | built |
| FiniteBlockAbsorption | 877 | 31 | 0 | built |
| OrderedArrivalOrderStatisticsTwo | 795 | 40 | 0 | built |
| TimedFiniteWordLawFullProjectivity | 761 | 19 | 0 | built |
| InfiniteClockedMarkovProcess | 706 | 41 | 0 | built |
| OrderedArrivalFiniteShadow | 653 | 36 | 0 | built |
| TimedFiniteWordRestriction | 511 | 21 | 1 | built |
| PoissonClockedDynkinLaw | 503 | 19 | 0 | built |
| TwoActualJumpAdaptiveProcess | 432 | 26 | 0 | built |
| TimedFiniteWordLaw | 428 | 23 | 0 | built |
| OrderedArrivalFiniteShadowEquality | 413 | 13 | 0 | built |
| TimedFiniteWordLawProjectivity | 374 | 13 | 0 | built |
| OrderedArrivalOrderStatistics | 334 | 14 | 0 | built |
| TimedFiniteWordLawFinalProjectivity | 296 | 7 | 0 | built |
| ClockedFiniteWordLaw | 260 | 10 | 0 | built |
| FinitePushedRateJumpProcess | 156 | 9 | 0 | built |

### G CLR coupling-learning witnesses & adaptive joint processes (growth/topology)

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| SquareChainInfiniteVolume | 2744 | 173 | 1 | built |
| SizeParametricStarChainCLRWitness | 2086 | 167 | 1 | built |
| EightSiteThreeStarCLRWitness | 1920 | 167 | 1 | built |
| SquareChainLocalLearning | 1560 | 105 | 0 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime | 1476 | 64 | 0 | **UNBUILT** |
| SizeParametricStarChainJointAdaptiveProcessAbsorption | 1457 | 72 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCylinderCompatibility | 1326 | 58 | 0 | **UNBUILT** |
| NonorthogonalCLRCouplingLearningWitness | 1280 | 125 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion | 1259 | 66 | 1 | built |
| TargetCausalTwoStepCLRWitness | 1256 | 126 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion | 1246 | 60 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption | 1223 | 55 | 0 | built |
| SizeParametricStarChainJointAdaptiveProcessAsymptotics | 1190 | 61 | 0 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption | 1129 | 65 | 0 | built |
| TargetCausalFiniteRecordBudgetCLRProcess | 986 | 67 | 0 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalDirectJump | 971 | 41 | 0 | built |
| SquareChainLearningLiveness | 970 | 71 | 0 | **UNBUILT** |
| SizeParametricStarChainJointAdaptiveProcess | 863 | 47 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace | 848 | 41 | 0 | **UNBUILT** |
| DegreeThreeStarChain | 794 | 79 | 0 | built |
| ExplicitCLRCouplingLearningWitness | 782 | 78 | 1 | built |
| TargetCausalTwoStepCLRJointProcess | 750 | 59 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessLocal | 741 | 36 | 0 | built |
| ExplicitOscillatorLearningWitness | 652 | 45 | 1 | built |
| TwoSquareLocalLearning | 620 | 63 | 1 | built |
| OscillatorLearningRealizationBridge | 591 | 25 | 1 | built |
| OscillatorProcessLearningBinding | 569 | 25 | 1 | built |
| TargetCausalTwoStepCLRPhysics | 543 | 45 | 2 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility | 535 | 28 | 0 | **UNBUILT** |
| SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization | 495 | 16 | 0 | **UNBUILT** |
| BoundedDegreeLearningGadgetCascade | 468 | 38 | 0 | built |
| NonorthogonalCLRCouplingLearningPhysics | 420 | 46 | 1 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood | 395 | 14 | 0 | **UNBUILT** |
| BoundedDegreeLearningGadgetProcess | 316 | 19 | 0 | built |
| SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility | 308 | 11 | 0 | **UNBUILT** |
| BoundedDegreeLearningGadgets | 292 | 13 | 0 | built |
| SizeParametricStarChainJointAdaptiveProcessContinuousTime | 283 | 14 | 0 | built |
| CLRCouplingFieldDynamics | 210 | 11 | 1 | built |
| ThreeBondStarCLRCouplingFieldDynamics | 59 | 1 | 0 | built |
| MaskedCLRCouplingFieldDynamics | 58 | 1 | 0 | built |

### H Addressed banks, association, credit & memory algebra

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| BoundedLocalAssociationLearning | 1721 | 173 | 1 | built |
| ContinualAssociationControls | 1047 | 116 | 6 | built |
| ObservedSuccessorAssociationLearning | 456 | 51 | 1 | built |
| RewardGatedSuccessorCredit | 388 | 39 | 1 | built |
| BoundedSuccessorActuation | 378 | 45 | 2 | built |
| ReciprocalTwoSlotSuccessorRepresentation | 341 | 20 | 1 | built |
| RewardCreditControls | 335 | 35 | 3 | built |
| MultiwellPhaseMemoryCurvature | 327 | 9 | 0 | **UNBUILT** |
| SpatialTemporalMemoryBridge | 325 | 8 | 1 | built |
| RepeatedAssociationAdmission | 316 | 38 | 1 | built |
| FiniteSuccessorTrajectories | 299 | 24 | 1 | built |
| ContinualAssociationLineage | 292 | 33 | 0 | built |
| ProtectedSubspaceGrowth | 287 | 20 | 1 | built |
| RetentionPlasticity | 286 | 13 | 7 | built |
| ExecutableAssociationController | 286 | 31 | 0 | **UNBUILT** |
| SequentialAddressedLearning | 263 | 10 | 3 | built |
| MultiwellPhaseMemory | 245 | 9 | 0 | **UNBUILT** |
| DelayedSuccessorEligibility | 233 | 21 | 2 | built |
| ApproximateProtectedRetention | 213 | 7 | 1 | built |
| SuccessorTrajectoryPushforward | 203 | 15 | 2 | built |
| ExecutableAssociationKernel | 191 | 21 | 0 | **UNBUILT** |
| RegularizedProtectedInnovation | 164 | 6 | 3 | built |
| CueWithdrawalRecall | 161 | 7 | 0 | **UNBUILT** |
| AddressedBankInterference | 160 | 7 | 4 | built |
| ProtectedInnovationUpdate | 158 | 8 | 6 | built |
| NoisyOscillatorCueReadout | 148 | 21 | 1 | built |
| OnlineAddressedLearning | 144 | 9 | 3 | built |
| RewardCreditAlignment | 138 | 12 | 2 | built |
| EndpointArrowBlind | 135 | 5 | 0 | **UNBUILT** |
| PowerLawMemoryHorizon | 116 | 6 | 1 | built |
| NonorthogonalAddressedLearning | 96 | 5 | 1 | built |
| AddressedBank | 69 | 2 | 2 | built |
| AddressedBankRobustness | 41 | 2 | 1 | built |
| SelectiveMemoryUpdate | 40 | 2 | 1 | built |
| AddressedTransitionBank | 35 | 1 | 1 | built |

### I Coherence capital, growth certificates, Nursery/runtime contracts

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| PhysicalNurseryGrowthRefinement | 1352 | 29 | 1 | built |
| FrozenPhysicalCandidateLaw | 940 | 47 | 0 | built |
| OscillatorySystemRealization | 804 | 24 | 5 | built |
| OscillatoryCoherenceCapitalGrowth | 761 | 38 | 5 | built |
| UniversalCoherenceProduction | 582 | 38 | 7 | built |
| CertifiedCoherenceGrowth | 519 | 33 | 2 | built |
| CalibratedDeviceLearningBridge | 453 | 18 | 1 | built |
| OscillatoryStructuralCapitalGrowth | 393 | 19 | 3 | built |
| Growth | 384 | 11 | 9 | built |
| GroundedSymbolContract | 333 | 7 | 5 | built |
| CoherenceShannonRepair | 268 | 11 | 0 | built |
| OscillatoryPrimitiveGeneration | 254 | 8 | 4 | built |
| NurseryGrowthCertificate | 249 | 7 | 1 | built |
| PersistenceQualifiedRichness | 217 | 7 | 1 | built |
| BoundedNonsettling | 205 | 12 | 11 | built |
| TransactionalGrowthSemantics | 199 | 8 | 1 | built |
| NurseryTransactionLifecycle | 195 | 15 | 4 | built |
| SubstrateHybridLearningRegistry | 180 | 0 | 0 | built |
| BoundedPhysicalUpdateRefinement | 115 | 3 | 1 | built |
| NurseryTransactionInvariants | 98 | 7 | 2 | built |
| Capital | 84 | 4 | 3 | built |

### J NPD / Fold / graph & cycle topology

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| FlatFoldRuntime | 914 | 57 | 0 | built |
| NestedFoldComplexity | 698 | 36 | 9 | built |
| FoldRuntimeNPDComposition | 508 | 20 | 0 | built |
| CycleWinding | 501 | 33 | 13 | built |
| KuramotoTopologyTransport | 350 | 14 | 6 | built |
| NPDGeometricCoarsening | 339 | 13 | 4 | built |
| MassWeightedModeMap | 289 | 11 | 0 | built |
| FoldCurrentIntegrity | 288 | 12 | 3 | built |
| NestedDepth | 281 | 13 | 5 | built |
| GaugeRooting | 251 | 9 | 7 | built |
| BondQuadrature | 189 | 10 | 3 | built |
| ModeMap | 182 | 4 | 3 | built |
| BondTwistAlgebra | 157 | 5 | 3 | built |
| GaugeCycleExactness | 154 | 11 | 1 | built |
| PlaquetteCurvature | 103 | 5 | 3 | built |
| FluidPacket | 86 | 3 | 2 | built |
| CharacterLattice | 79 | 2 | 1 | built |
| NestedAddressCount | 39 | 3 | 0 | **UNBUILT** |

### K BKT / 2D-XY physics

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| VortexMarginality | 547 | 11 | 11 | built |
| NelsonKosterlitz | 320 | 6 | 6 | built |
| FiniteTorusPowerEnvelope | 319 | 9 | 1 | built |
| GreenLog | 256 | 9 | 7 | built |
| McBryanSpencer | 223 | 5 | 5 | built |

### L Matrix (Lohe/SU(2)) oscillators & upstream geometry

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| NetworkComposition | 862 | 27 | 12 | built |
| BridgeLohe | 345 | 12 | 7 | built |
| LoheContinuousDepthLimit | 331 | 13 | 5 | built |
| QuaternionSU2 | 269 | 14 | 0 | built |
| MotherPrimitive | 249 | 5 | 5 | built |
| BridgeRiesz | 181 | 7 | 3 | built |
| SphereGradient | 176 | 8 | 0 | built |
| BridgeSU2 | 155 | 5 | 4 | built |
| MatrixBond | 54 | 1 | 1 | built |
| SU2ReadoutRank | 38 | 1 | 1 | built |

### M Rung1/Rung2 geometry & meta

| file | lines | thms | reg | build |
|---|---:|---:|---:|---|
| CoherenceSelection | 546 | 31 | 7 | built |
| Simplex | 187 | 7 | 4 | built |
| BravaisBound | 138 | 4 | 4 | built |
| DiracVelocity | 132 | 4 | 4 | built |
| CodimTwo | 86 | 4 | 4 | built |
| Dirac | 62 | 3 | 2 | built |
| Diamond | 46 | 3 | 1 | built |
| Meta | 44 | 0 | 0 | built |
| Critical | 42 | 1 | 1 | built |
| Primitives | 33 | 0 | 0 | built |
