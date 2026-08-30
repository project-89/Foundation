# Oscillatory System Realization — Phase-0 declaration audit

**Audit base:** `b16d5439a352a96238b7de699a4faef15b86c593`  
**Base tree:** `00b5292905ee49794254d9b27410ab2a00f7126c`  
**Implementation branch:** `codex/oscillatory-system-realization-phase1-20260828`  
**Disposition:** reuse the declarations below; do not create parallel theories.

## 1. Primitive and runtime carrier seam

- `Oscillator`, `Coupling` — the declared primitive carriers.
- `EngineEnergySnapshot`, `EngineEnergySnapshot.toOscillator`,
  `EngineEnergySnapshot.toCoupling` — decoded mathematical carrier boundary.
- `EngineEnergySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad` — exact
  factor-of-two reciprocal dynamics normalization.

Open boundary: no theorem says current engine bytes decode to an
`EngineEnergySnapshot`, or that a floating-point integrator tracks its exact
real-arithmetic field.

## 2. Reciprocal and directed dynamics

- `directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym` — exact
  gradient/current split.
- `directNonreciprocalFlow_no_scalarPotential` — asymmetric directed fields do
  not generally admit one scalar potential.
- `nonreciprocalPowerWitness_residualPower` — an exact positive residual-power
  witness.
- gain-controlled energy-rate theorems in `NonreciprocalFlow` — conditional
  current budget; not a universal authorization law.

Open boundary: a concrete runtime must bind its reciprocal energy channel and
directed overlay separately. Directed current cannot be counted as CLR merely
because both alter phase trajectories.

## 3. CLR and task learning

- `clrDrift_eq_neg_grad_vonMisesPotential` — CLR descends its own von-Mises
  potential.
- `clrPotential_along_drift_hasDerivAt` — exact squared-rate descent along CLR.
- `gibbsLossGrad_hasDerivAt` and `finiteTempEP` — exact finite-ensemble task
  gradient / two-phase identity.
- `centeredFiniteEP_decomposition`, `centeredSettleError_abs_le` — exact finite
  nudge/settle bookkeeping.
- `epMeasurementState_safe`, `epUpdateState_trainable_iff` — scheduler contract.

Open boundary: CLR drift is not automatically negative task gradient. The new
`CLRFiniteTempTaskRealization.clr_is_negative_taskGradient` field is the named
bridge, and the hostile constant-task example proves it cannot be deleted.

## 4. Computation, winner selection, and hierarchy

- `CandidateDirectedFoldProcess.uniformScorePerturbation` — quotient-derived
  score error.
- `topOne_stable_of_candidateDirectedFoldProcess` — exact winner preservation
  under the accumulated margin.
- `NPDDirectedGeometricProcess` — populated structural quotient process with
  mass/coupling compatibility and explicit approximate lock.
- finite hierarchy contraction, logarithmic depth, and traversal bounds in
  `NestedFoldComplexity`.

Open boundary: intended-attractor selection and semantic readout are not
entailed by score stability. A concrete computation receipt must bind the
runtime score and decoder to these objects.

## 5. Fold memory, recovery, and frozen authorization

- `FoldRuntimeNPDCompositionWitness` — existing load-bearing joint witness.
- `selectedPath_twoStageRecovery_exact` — recursive NPD route to the deployed
  flat node and exact retained archive leaves.
- `physicalWinner_preserved_by_bound_hierarchy` — physical winner survives the
  bound hierarchy.
- `authorization_preserved_of_slack` — scalar/coherence authorization stability.
- `activeWork_le_window_add_branching_mul_log` and
  `archiveStorage_and_liveWork_separated` — finite live-work/archive separation.
- `FrozenDeploymentLawReceipt` — frozen path selector, emitted-unit margin,
  coherence lock, exact native fallback, and budget-one intervention.

Open boundary: no current runtime is asserted to construct the witness. Exact
archive recovery depends on retained provenance; summaries alone are
insufficient.

## 6. Physical capital and transactions

- `stateCapital` — concrete `alignment * structuralRichness` constructor.
- `ProtectedTaskCapitalBridge` — already names the missing task-fit/capital seam.
- `CertifiedStep`, `HybridStep`, `CertifiedCoherenceEpoch` — legal commit or
  rollback composition.
- `TransactionalGrowthOutcome`, `ExactPhysicalRestoreReceipt` — exact physical
  restore semantics.
- `PhysicalNurseryGrowthRefinement` — finite conditional transactional trace
  assembled from existing leaf theorems.

Open boundary: task-score improvement is not physical-capital ascent. Runtime
acceptance needs the explicit bridge or must roll back exactly.

## 7. No-duplicate decisions

The Phase-1 implementation will not redefine:

- Kuramoto energy/gradient or directed phase flow;
- CLR, Gibbs means/covariance, or finite-temperature EP;
- protected innovation or capital legality;
- NPD quotient/error recurrences or top-one margin theory;
- Fold frontier, archive, physical candidate law, coherence lock, or Shannon
  repair accounting;
- transaction lifecycle or exact restore.

New code owns only:

1. six-layer executable validator composition;
2. thin realization records that reuse the declarations above;
3. the explicit CLR/task bridge and its derived local descent theorem;
4. the formal OSR-C2 primitive-generation target and joint-witness
   characterization;
5. hostile controls preventing topology, task gradient, directed-current, and
   capital assumptions from disappearing.

The resulting full mathematical record additionally requires exact cross-layer
bindings for:

- the oscillator phase, positive mass, and total directed coupling at the NPD
  hierarchy base;
- the core quotient score process and frozen physical winner;
- the CLR scalar coupling and alignment at one nominated base bond;
- the capital phase channel at one nominated base state;
- the capital richness channel at the hierarchy's actual NPD depth.

These equalities are generation obligations, not conclusions. Their presence
prevents an oscillator core, a Fold memory, and a capital ledger from being
bundled while describing unrelated states.

## 8. Current OSR-C2 frontier

Closed constructively in Phase 1:

- a nonnegative reciprocal decoded snapshot constructs oscillator/coupling
  carriers and the exact factor-correct reciprocal Kuramoto vector field.
- every scalar CLR parameter triple admits an explicit centered two-state
  finite-temperature task at zero coupling whose EP task gradient is exactly
  negative CLR drift, hence whose local loss rate along CLR is `-drift²`.
  This closes existence for that controlled task family, not for an arbitrary
  external loss or semantic decoder.
- one cross-bound mathematical record now composes reciprocal dynamics,
  directed-current placement, local CLR/EP task descent, quotient winner
  stability, exact Fold recovery, logarithmic live work, and capital legality.

Still open and not represented as conclusions:

- byte-level runtime decoding and numerical-flow refinement;
- emergence/selection of useful graph topology;
- CLR/task-gradient equality for a concrete learning run;
- arrival in the intended attractor basin;
- semantic transduction and readout correctness;
- general streaming temporal credit;
- one joint raw receipt satisfying every layer simultaneously.

## 9. Phase-2 coherence-capital production and hybrid execution

Closed on the implementation branch in
`OscillatoryCoherenceCapitalGrowth.lean`:

- the phase channel is instantiated explicitly as the energy reserve
  `ceiling - kuramotoEnergy`; nonnegativity separately requires the energy to
  remain below the stated ceiling;
- reciprocal Kuramoto gradient flow gives the exact production identity
  `C' = richness * ‖kuramotoGrad‖²` at fixed richness;
- gain-controlled directed flow gives the exact identity
  `C' = richness * (1/2 * ‖kuramotoGrad‖² - gain * residualPower)`;
- nonnegative nested-depth richness and a residual-power budget derive
  nonnegative capital production; positive richness and strict budget slack
  derive strict production;
- the converse hostile theorem proves that positive richness plus excess
  residual power forces negative capital production, so the budget cannot be
  deleted;
- `OscillatoryCapitalProductionRealization` binds declared system capital
  channels to the physical trajectory, and
  `CapitalProductionDynamics.asCapitalProductionRealization` constructs that
  bridge from the joined `OscillatoryFullMathematicalRealization` once its
  remaining dynamics receipt is supplied;
- lawful flow segments become certified steps, strictly productive segments
  are accepted, and a capital-decreasing proposal restores the complete
  pre-step system state exactly.

This closes continuous production and hybrid accept/restore for a
fixed-structure epoch. It does **not** yet derive a runtime receipt, a universal
energy ceiling, sustained strict power slack, or capital production across an
actual topology-changing NPD/Fold boundary. Those are the next physical and
multiscale realization obligations; particle-to-mind emergence is not a
conclusion of this phase.

## 10. Phase-3 topology-changing NPD/Fold capital boundary

Closed conditionally in `OscillatoryStructuralCapitalGrowth.lean`:

- one active NPD quotient is measured using the actual phase and coupling
  states stored on each side of the hierarchy boundary;
- an admissible boundary requires post-quotient Kuramoto energy not to exceed
  pre-quotient energy, with both values below one explicit reserve ceiling;
- the resulting energy-reserve alignment is nondecreasing, while the NPD
  hierarchy level advances from `level` to `level + 1`;
- nonnegative base richness and depth weight derive nondecreasing nested
  capital;
- strict energy descent with positive base richness, or a positive structural
  dividend with positive alignment, derives strict capital growth;
- the same bound Fold/NPD witness supplies total-mass conservation, the actual
  quotient-error theorem, and exact selected-archive recovery;
- a realized whole-system boundary is accepted as a certified step, while a
  later capital-decreasing proposal restores the complete accepted state.

Hostile controls prove that depth increase alone is insufficient when phase
alignment collapses, and that `beta = 0` earns no structural dividend. The
post-quotient energy ordering is therefore a real physical receipt obligation,
not a disguised capital-growth field.

Still open: deriving that energy receipt from a concrete merge/coarsening
algorithm; composing many accepted continuous and topology-changing epochs;
binding such a trace to runtime bytes and numerical error; and identifying
which physical structures, if any, deserve particle/atom/cell/organ/species or
mind semantics.

## 11. Phase-4 finite stochastic thermodynamics and the negentropy ledger

The first entropy-grade accounting layer is closed on the thermodynamics
donor in three modules:

- `FiniteMarkovThermodynamics.lean` defines full-support finite probability
  distributions and jump rates, proves exact master-equation mass
  conservation, detailed-balance stationarity, nonnegative
  current-times-log-force entropy production, and the time-dependent finite
  H-theorem `d D(p_t || equilibrium) / dt = -entropyProduction <= 0`, with
  equality exactly at balanced edge activities and strict decay otherwise;
- `FiniteNonequilibriumFreeEnergy.lean` constructs the normalized finite Gibbs
  equilibrium and proves
  `F[p] - F[equilibrium] = beta^-1 D(p || equilibrium)`, together with Gibbs
  free-energy minimality at positive inverse temperature;
- `CoherenceCapitalThermodynamics.lean` separates scaled capital change,
  stored negentropy, supplied isothermal work, usable information, and
  irreversible waste. An explicit capital-to-negentropy calibration plus an
  open-system resource ledger derives
  `beta * work + information - scale * DeltaC >= 0`.

The hostile zero-input theorem proves that calibrated coherence capital cannot
increase in a closed, unpowered step. A strictly positive capital increment
therefore requires positive supplied resource. At fixed temperature, calibrated
capital storage is bounded by the actual increase in nonequilibrium Gibbs free
energy.

The support restriction is explicit: this first kernel requires strictly
positive off-diagonal rates. Sparse reversible supports, information-flow
thermodynamics, and physical calibration of `scale` remain open. No theorem
claims that model-defined coherence capital is entropy, heat, information, or
joules without those bridges.

## 12. Phase-5 finite noisy oscillator and pathwise fluctuation law

The finite oscillator-to-reservoir bridge is closed on the child donor in two
modules:

- `FiniteNoisyOscillatorThermodynamics.lean` restricts the actual certified
  Kuramoto energy to a finite phase alphabet. A symmetric, full-support attempt
  clock biased by the destination Boltzmann weight constructs continuous-time
  jump rates satisfying
  `log(q_xy / q_yx) = -beta * (E_y - E_x)`. The exact normalized Gibbs
  distribution satisfies detailed balance, is stationary, has zero equilibrium
  entropy production, and instantiates the existing strict H-theorem away from
  balanced edge activities;
- `FiniteOscillatorFluctuationTheorem.lean` uniformizes those rates with an
  explicit clock above every escape rate, producing a strictly positive,
  normalized finite Markov kernel while preserving detailed balance. Finite
  Markov trajectory probabilities are constructed and proved to sum to one;
  time reversal then gives the exact Crooks path ratio and integral fluctuation
  theorem `E_forward[exp(-Sigma)] = 1`, with nonnegative mean path entropy
  production inherited from finite KL nonnegativity;
- along every uniformized noisy-Kuramoto path, accumulated medium entropy is
  exactly `-beta` times the endpoint Kuramoto-energy change;
- if an infinitesimal coherence-capital production rate is explicitly
  calibrated below the changing Gibbs negentropy, passive detailed-balance
  relaxation cannot make that capital rate positive.

This is a genuine finite thermal oscillator law, not a continuum or runtime
claim. It does not yet construct a torus-valued Langevin diffusion, prove a
finite-grid-to-diffusion limit, admit sparse single-site move graphs, identify
the reverse initial ensemble with a measured final runtime law, derive an
information-flow fluctuation theorem, or calibrate coherence capital in
physical units. Those are the remaining teeth of the program.

## 13. Phase-6 sparse local thermalization and reconciled roadmap

`SparseNoisyOscillatorThermodynamics.lean` closes the first realism gap left by
Phase 5:

- `ReversibleSparseMarkovRates` permits zero transition rates while requiring
  reciprocal positive support; unsupported edges contribute exactly zero and
  are never passed to a logarithm;
- the sparse master equation conserves probability, detailed balance implies
  stationarity, entropy production is nonnegative, and relative-entropy
  velocity is exactly minus entropy production;
- `SingleSiteMove` relates finite phase configurations that differ at exactly
  one oscillator site, and `unitSingleSiteAttempts` has support exactly on
  those local moves;
- destination-Boltzmann bias of the actual restricted `kuramotoEnergy` obeys
  local detailed balance on every one-site edge, has the exact Gibbs law, and
  inherits the sparse H theorem;
- the passive calibrated-capital boundary survives unchanged: unpowered local
  detailed-balance relaxation cannot produce positive calibrated capital.

This is stronger and more physical than the Phase-5 complete-graph model, but
it is not yet a diffusion theorem. In particular, no theorem in this phase
identifies a lattice spacing, a mobility, a reservoir temperature in physical
units, or a convergence topology.

### Reconciled gap ledger

The original program is now partitioned as follows.

**Closed mathematical layers**

- decoded reciprocal oscillator carriers and exact Kuramoto-gradient dynamics;
- the directed gradient/current decomposition and its explicit power budget;
- one constructive finite CLR/task-gradient family and the general named
  CLR/task bridge;
- NPD quotient mass/coupling compatibility, approximate-lock error,
  winner-margin preservation, Fold recovery, and logarithmic live-work bounds;
- continuous and topology-changing conditional coherence-capital production;
- finite detailed-balance thermodynamics, Gibbs free-energy minimization,
  entropy production, the H theorem, and the open-system negentropy ledger;
- full-support finite noisy Kuramoto detailed balance and pathwise Crooks/IFT;
- sparse single-site noisy Kuramoto detailed balance, stationarity, entropy
  production, and the H theorem;
- dyadically refined cyclic phase grids, diffusion-scaled thermal edge rates,
  exact central drift/diffusion generator decomposition, and a quantitative
  finite-system consistency bound with four explicit analytic remainders;
- periodic seam-safe `C^3/C^4` Taylor and thermal-coefficient closure proving
  that all four remainders vanish along the actual dyadic phase meshes.

**Explicit conditional bridges**

- byte/runtime snapshots must satisfy the oscillator realization validator;
- CLR must be identified with the task gradient for the nominated runtime task;
- NPD/Fold boundaries must supply the certified energy-ordering receipt;
- coherence capital requires a physical scale/calibration before it can be
  compared numerically with entropy, work, information, or joules;
- the frozen physical winner and semantic decoder require a computation
  receipt; exact Fold recovery requires the retained archive;
- pathwise reverse experiments require a checked reverse initial ensemble;
- one joint raw receipt must bind every layer to the same run and state.

**Open mathematical layers, in dependency order**

1. convergence of the resulting generators and path laws to a torus-valued
   noisy Kuramoto/Langevin
   process, including the limiting Fokker--Planck and entropy-dissipation law;
2. information-flow fluctuation laws for coupled learning/memory subsystems;
3. physical metrology fixing temperature, mobility, time, energy, and capital
   scales;
4. an actual runtime conformance receipt and numerical-integrator refinement;
5. laws selecting useful topology, attractors, and semantic readout; no current
   theorem derives particle, atom, cell, organism, species, or mind semantics.

The immediate next theorem should therefore lift the now-proved local
generator consistency to an explicit continuum convergence mode. The process
limit must not be announced before the semigroup, martingale-problem, or other
chosen convergence interface is formalized.

## 14. Phase-7 sparse pathwise fluctuation law

`SparseOscillatorFluctuationTheorem.lean` closes the support-aware path gap:

- a sparse uniformization clock produces a nonnegative row-normalized Markov
  kernel, retains zero transitions, and preserves reciprocal positive support;
- normalized finite path weights are proved directly, without assuming every
  path is possible;
- forward path probability is positive exactly when the reversed backward
  path probability is positive;
- path entropy production evaluates a logarithm only on that common positive
  support; impossible paths have zero probability on both sides;
- the supported Crooks ratio and the all-path integral fluctuation theorem
  `sum P_forward(path) * exp(-Sigma(path)) = 1` follow exactly;
- the theorem is instantiated for uniformized one-site noisy Kuramoto paths.

The reverse initial ensemble remains an explicit input. This phase does not
identify it with an observed final runtime law, prove nonnegative mean path
entropy for distributions with zeros, or prove the grid-to-diffusion limit.

## 15. Phase-8 cyclic phase grids and generator consistency

`FinitePhaseGridGeneratorConsistency.lean` closes the finite algebraic portion
of the grid-to-diffusion bridge:

- `thermalEdgeRate` fixes the clock to `mu / (beta * h^2)` and uses symmetric
  half-energy splitting, giving exact local detailed balance on every edge;
- a symmetric attempt construction identifies those rates exactly with the
  prior sparse thermodynamic framework on cyclic nearest-neighbor support, so
  the finite grid inherits the existing Gibbs detailed-balance law rather than
  living in a parallel theory;
- dyadic cyclic phase grids begin with four phases and halve their angular mesh
  exactly at every refinement level;
- the local jump generator is proved exactly equal to a central second
  difference times its discrete diffusion coefficient plus a central first
  difference times its discrete drift coefficient;
- `LocalGeneratorConsistencyCertificate` exposes four independent bounds:
  first derivative, second derivative, drift coefficient, and diffusion
  coefficient;
- `local_error_bound` and `finiteGridGenerator_error_bound` derive explicit
  one-coordinate and full finite-system generator error inequalities;
- the local generator and error theorem are instantiated on the actual
  restricted Foundation `kuramotoEnergy`, cyclic neighboring configurations,
  and diffusion-scaled thermal rates.

This does not yet prove a limit. The certificate contains finite inequalities,
not convergence conclusions. The next analytic layer must derive those four
bounds from periodic `C^3/C^4` regularity (or a comparably explicit hypothesis),
show they vanish with the dyadic mesh, and only then construct generator or
process convergence. Boundary wrapping must use periodicity; an ordinary real
Taylor theorem cannot silently cross the `0 = 2*pi` seam.

## 16. Phase-9 periodic analytic remainder closure

`PeriodicPhaseGridRemainder.lean` closes the four analytic obligations left by
the finite phase-grid certificate:

- `PeriodicSmoothLift` represents a circle observable by a globally smooth
  real lift with exact period `2*pi`;
- `WoundRepresentative` and `PeriodicStencil` separate a stored cyclic phase
  from its raw Taylor point by an explicit integer winding, and periodicity
  proves exact equality of their values;
- the two actual seam crossings are certified in both directions: the forward
  move from the last bin to zero has winding `-1`, while the backward move from
  zero to the last bin has winding `+1`;
- the centered first-difference error is derived from the third-order Taylor
  remainder and tends to zero for periodic `C^3` lifts;
- the centered second-difference error is derived from the fourth-order Taylor
  remainder and tends to zero for periodic `C^4` lifts;
- differentiability of a periodic `C^3` energy lift, together with the exact
  exponential thermal rates, proves that the diffusion coefficient tends to
  `mu / beta` and the drift coefficient tends to `-mu * E'`;
- `analyticConsistencyCertificate` fills all four prior certificate fields
  with the derived absolute errors rather than assumed bounds;
- `fourErrorTotal_tendsto_zero` proves the joint punctured-mesh limit, and
  `fourErrorTotal_dyadic_tendsto_zero` specializes it to the actual positive
  dyadic phase meshes.

This closes the analytic-remainder substep of item 1 in the prior open
mathematical ledger. It does **not** yet prove convergence of Markov
semigroups, path measures, martingale problems, or the torus-valued Langevin
process. The next theorem layer must lift local generator consistency to a
stated continuum convergence mode and then recover the limiting
Fokker--Planck and entropy-dissipation laws.

## 17. Phase-10 finite multivariate generator convergence

`FinitePeriodicGeneratorConvergence.lean` lifts the analytic certificate from
one phase coordinate to an actual finite-dimensional configuration generator:

- `PeriodicCoordinateFunction` represents a function on full configurations
  `Coordinate → ℝ`, with exact `2*pi` periodicity and `C^3` or `C^4`
  regularity on every coordinate slice;
- `multivariateThermalGridGenerator` updates one coordinate of the complete
  configuration at a time and sums the resulting diffusion-scaled thermal
  jump terms;
- `multivariatePeriodicLangevinGenerator` sums the corresponding first and
  second partial-coordinate derivative terms;
- `multivariateThermalGridGenerator_eq_sliceFamily` proves that the genuine
  multivariate generator is exactly the finite family of periodic real slices;
- the pre-existing `finiteGridGenerator_error_bound` is instantiated with
  `analyticConsistencyCertificate` at every coordinate, producing an explicit
  finite majorant rather than assuming convergence;
- every majorant summand tends to zero, their finite sum tends to zero, and
  `multivariateThermalGridGenerator_dyadic_tendsto_at_configuration` proves the
  complete generator limit along the actual dyadic phase meshes;
- one punctured neighborhood controls every coordinate error simultaneously
  at a fixed configuration; stored cyclic representatives remain exactly
  interchangeable with unwrapped Taylor points through integer winding.

The convergence mode is deliberately precise: it is pointwise at every fixed
finite-dimensional configuration, and uniform only over the finite coordinate
set at that configuration. This module does **not** prove uniform convergence
over the torus, density/core closure in a function-space norm, semigroup
convergence, martingale-problem well-posedness, path-law convergence, or
thermodynamic-limit convergence. Those are separate next layers.

## 18. Phase-11 continuum thermodynamic scalar inheritance

`ContinuumThermodynamicLimitTransfer.lean` preserves the finite thermodynamic
algebra across any limit for which the required scalar convergence receipts
have actually been proved:

- `ThermodynamicScalarLimits.continuumLaw` transfers the exact finite
  free-energy/KL identity, nonnegativity of the free-energy gap, KL, and entropy
  production, the H-theorem identity, stationarity, and zero equilibrium
  production;
- the concrete `dyadicSparseKuramotoLedger` is built from the actual sparse
  cyclic Kuramoto Gibbs system at resolution `4 * 2^level`, rather than from an
  arbitrary ledger supplied by the caller;
- sampled detailed balance and exact finite integral-fluctuation moments retain
  their equalities whenever their scalar observables converge;
- the terminal conjunction is indexed by the actual dyadic Kuramoto ledgers
  and the already-proved local analytic remainder limit.

The convergence receipts are load-bearing. In particular, an `N`-oscillator,
`q`-phase counting partition carries a `q^N` cell factor, raw discrete Shannon
entropy carries an `N * log q` offset, and an atomic grid law is singular with
respect to continuous Haar measure. The module therefore transfers a
free-energy gap and explicitly compatible or renormalized KL observables. It
does not assert raw partition, raw Shannon, atomic-to-Haar KL, invariant-law,
path-law, PDE, or uniform-integrability convergence.

## 19. Phase-12 weak process-limit closure interface

`OscillatorProcessLimit.lean` formalizes the exact topological theorem needed
after generator convergence:

- a sequence of interpolated path laws is eventually confined to one compact
  family;
- every cluster law solves one explicitly named limiting problem;
- that limiting problem has a unique solution law within the compact family;
- `WeakProcessLimitCertificate.tendsto` then proves convergence of the complete
  law sequence, not merely of a chosen subsequence;
- bounded continuous path-functional expectations and every continuous
  observation law converge as consequences.

No current theorem constructs such a certificate for the oscillator grids.
Compactness of the finite-dimensional torus controls one-time state location,
not compactness of path laws. The remaining process construction is therefore
split into four visible obligations:

1. uniform-in-configuration generator convergence on a separating smooth core;
2. path-law tightness from a common interpolation and a uniform temporal
   modulus estimate;
3. a discrete Dynkin martingale and passage of every cluster law to the torus
   Kuramoto martingale problem;
4. existence and uniqueness for that limiting martingale problem.

Mathlib supplies weak probability-measure topology, continuous mapping,
bounded-continuous expectation convergence, kernels, discrete trajectories,
and martingales. It does not currently supply Brownian motion, Itô integration,
torus SDE existence/uniqueness, a martingale-problem convergence theorem,
Skorokhod path space, or semigroup-generator convergence. These are now named
construction tasks rather than conclusions hidden behind “generator
consistency.”

## 20. Phase-13 uniform finite-torus generator consistency

`UniformTorusGeneratorConsistency.lean` closes the first of the four process
obligations at a quantitative interface:

- `UniformTaylorEnvelope` records global one-coordinate Taylor bounds for the
  energy and observable over all full configurations;
- the nonlinear exponential estimates for the thermal diffusion and drift
  coefficients are derived from those Taylor bounds rather than stored as
  generator-error conclusions;
- `multivariateThermalGridGenerator_error_le_uniformMajorant` gives one
  explicit finite inequality for every configuration;
- `uniformFiniteGeneratorMajorant_tendsto_zero` makes the majorant vanish, and
  `eventually_all_configurationGenerator_errors_lt` places the mesh cutoff
  before the universal configuration quantifier;
- the dyadic specialization therefore gives one refinement level after which
  the full generator error is small everywhere on the finite torus;
- `storedMultivariateGenerator_eq_unwrapped` transports every coordinate of a
  stored cyclic generator through its explicit integer-winding seam witness;
- under positive mobility and inverse temperature, every dyadic forward and
  backward rate is positive while the same uniform error theorem holds.

This is the first genuinely process-relevant generator estimate. At this phase
its global Taylor envelope remained an input; Phase 16 below now constructs it
for a concrete finite multivariate Fourier class. Generator-core stability,
path tightness, martingale identification, and uniqueness remain separate
obligations before the weak process-limit certificate can be instantiated.

## 21. Phase-14 finite-chain Dynkin closure

`FiniteGridDynkinMartingale.lean` closes the exact finite-state stochastic
identity needed by a later martingale-problem argument:

- `discreteGenerator` is the normalized sparse kernel generator `P - I`, and
  `dynkinIncrement_conditionalMean_zero` proves its one-step compensated
  increment has exact conditional mean zero;
- `dynkinCompensated_conditionalMean` proves the pathwise identity on every
  complete prefix, the atoms of the finite coordinate process's natural
  filtration;
- `dynkinCompensated_prefixIntegral` multiplies by the exact sparse path
  probability, giving a division-free conditional-integral theorem that
  remains valid on impossible prefixes rather than manufacturing `0 / 0`;
- `dynkinCompensated_expectation_zero` sums those prefix atoms and proves zero
  expectation at every finite horizon;
- `uniformized_discreteGenerator_mul_frequency` proves exactly that the
  discrete generator times the uniformization frequency is the original
  continuous-time rate generator;
- the rate-scaled prefix and finite-horizon theorems are instantiated on the
  actual diffusion-scaled nearest-neighbor cyclic Kuramoto rates at resolution
  `4 * 2^level`.

This closes the finite-chain Dynkin algebra; it does not yet construct the
independent Poisson clock or cadlag interpolation of the continuous-time
chain. It also does not prove tightness, pass the martingale identity through
weak limits, identify or prove uniqueness of the torus diffusion, or conclude
process-law convergence. The next honest bridge must construct that
interpolation and then discharge the compactness, identification, and
uniqueness obligations in `OscillatorProcessLimit.lean`.

## 22. Phase-15 Haar and Gibbs equilibrium continuum flank

`TorusHaarGibbsLimit.lean` closes the equilibrium-reference flank of the
finite-grid continuum bridge:

- the uniform probability law on the `q` equally spaced points of a positive-
  period additive circle has an explicit Lipschitz Riemann error at most
  `Lip(f) * T / q` against normalized Haar measure;
- any positive resolution sequence tending to infinity therefore converges
  weakly to Haar, and the result is specialized to the actual dyadic phase
  resolutions;
- fixed finite products of the dyadic laws converge weakly to product Haar on
  the phase torus;
- the product-grid integral is exactly the configuration sum divided by
  `q^N`; consequently the raw counting partition is exactly `q^N` times the
  probability-normalized partition, and their logarithms differ by exactly
  `N * log q`;
- the normalized partitions converge to the Haar-reference partition;
- bounded-continuous exponential tilting is proved continuous under weak
  convergence, yielding weak convergence of the generic fixed-potential
  dyadic grid tilts to the corresponding Haar-reference torus Gibbs law;
- every one-circle finite grid law is proved mutually singular with Haar
  despite that weak convergence, using an explicit atomlessness proof
  transported through the measurable half-open-interval representation of the
  additive circle.

The last point is a load-bearing scientific boundary. This phase does **not**
claim convergence of raw discrete entropy or finite-grid KL divergence against
Haar: the finite atomic laws and continuous Haar law are mutually singular.
The `N * log q` term is a counting-cell offset, not permission to identify
discrete Shannon entropy with differential entropy without a separately stated
coarse-graining convention. No runtime conformance, path-law convergence, or
thermodynamic-limit claim is introduced here.

Phase 18 below now identifies the generic tilted grid law with Foundation's
actual finite sparse-Kuramoto Gibbs equilibrium by constructing the continuous
torus energy, proving its exact finite restriction, and identifying the
pushed-forward equilibrium measure. Product-grid or tilted-law mutual
singularity is still not inferred from the one-circle theorem above.

## 23. Phase-16 concrete finite Fourier Taylor envelope

`FiniteFourierTaylorEnvelope.lean` closes the previously abstract Taylor input
for a genuine finite multivariate trigonometric class:

- `FiniteFourierPolynomial` is a finite sum of phase-shifted cosine atoms with
  integer multivariate frequencies, hence includes the usual finite real
  sine/cosine polynomials;
- every coordinate slice is proved exactly `2*pi`-periodic and smooth to every
  finite order;
- `derivativeMoment` is an explicit coefficient/frequency sum, and the exact
  coordinate iterated-derivative formula is bounded by that moment at every
  configuration and every point of every coordinate line;
- global Lagrange remainder bounds derive the one-sided increment, symmetric
  increment, centered first-difference, and centered second-difference bounds;
- `finiteFourierUniformTaylorEnvelope` constructs every field of
  `UniformTaylorEnvelope` from those moments, with no analytic receipt left as
  an assumption;
- `finiteFourierGenerator_dyadic_eventually_uniform` therefore puts one dyadic
  refinement cutoff before the universal configuration quantifier for every
  finite Fourier energy/observable pair;
- Mathlib's `UnitAddTorus.mFourier` point-separation and uniform-density
  theorems are explicitly reused for the ambient AddCircle Fourier spectrum.

The construction exposed and repaired one false zero-mesh interface: because
Lean totalizes division by zero, a centered difference at mesh zero equals
zero, so requiring an `O(mesh^2)` derivative error there would force all
represented derivatives to vanish. The three centered-difference envelope
fields now correctly require `mesh != 0`; every downstream consumer already
had and now passes that proof.

The remaining core closure is narrower and explicit: identify the union of the
real lifted phase-shifted cosine polynomials with a separating core stable in
the limiting generator's graph norm, approximating both each observable and
its generator image. Ambient uniform density alone does not prove this. After
that, the still-open process layers are path interpolation/tightness, passage
of the Dynkin martingale through weak limits, and existence/uniqueness of the
limiting torus martingale problem.

## 24. Phase-17 actual-generator / Dynkin binding

`DyadicKuramotoGeneratorDynkinBinding.lean` closes the load-bearing identity
between the two preceding donors:

- the complete support of `CyclicNearestNeighborMove` at every dyadic
  resolution is proved equivalent to `Fin sites × Bool`; no allowed
  destination is omitted and no forward/backward coordinate move is counted
  twice;
- `realKuramotoEnergy` and `periodicKuramotoEnergy` package the actual
  Foundation double-sum Kuramoto energy as a coordinate-periodic `C³` real
  lift, and its value on an embedded cyclic word is exactly
  `finiteKuramotoEnergy`;
- general successor and predecessor winding witnesses treat every coordinate,
  including the `0 = 2*pi` seam, rather than checking only two displayed
  endpoint examples;
- the actual sparse `rateGenerator` is proved exactly equal to
  `multivariateThermalGridGenerator` on every embedded stored configuration;
  there is no extra attempt-rate factor or hidden clock rescaling;
- the dyadic configuration-uniform consistency theorem is therefore inherited
  by the actual sparse-chain rate generator under the explicit
  `UniformTaylorEnvelope` premise;
- `dyadicPeriodicGrid_prefixDynkin` writes the exact finite-prefix Dynkin
  identity using that same multivariate grid generator, with division by the
  uniformization frequency justified by the existing exact scaling theorem.

This removes an identity gap, not a stochastic-limit gap. The package does not
construct a Poisson interpolation, tightness, cluster-law martingale passage,
SDE or martingale-problem existence/uniqueness, weak process convergence, or a
graph-norm-stable Fourier core. The finite Fourier Taylor envelope itself is
now constructed in Phase 16. The remaining layers are the honest boundary
before the oscillator-to-learning-system resting point.

## 25. Phase-18 common path carrier and tightness seam

`OscillatorPathTightness.lean` supplies the first common path-space layer without
pretending that deterministic interpolation proves stochastic compactness:

- every existing Foundation finite word has a continuous polygonal interpolation
  written as a finite sum of clipped ramps;
- the interpolation agrees exactly with the first and terminal samples and has an
  explicit global modulus bounded by the word's total variation;
- cyclic oscillator words are embedded through unit complex phasors before chordal
  interpolation, so the ambient path is continuous across the `0 = 2*pi` seam;
- `TightIdentifiedUniqueCertificate` asks for tightness of the actual law family,
  identification of every cluster law, and uniqueness of the limiting problem;
- Prokhorov compactness constructs the compact carrier, after which the existing
  weak-process theorem gives convergence of the full law sequence.

The deterministic variation estimate is not a tightness proof for a diffusive
chain: its total variation can diverge even when stochastic cancellations produce a
tight family. The next probabilistic obligation is therefore a high-probability
temporal-modulus estimate for an explicit clocked interpolation, followed by passage
of the finite Dynkin identity to cluster laws and well-posedness of the limiting
martingale problem. No Poisson clock, cadlag law, Brownian motion, SDE, or process
limit is claimed at this phase.

## 26. Phase-19 actual sparse-Kuramoto Gibbs / Haar binding

`SparseKuramotoGibbsLimitBinding.lean` closes the equilibrium identity left
open by Phases 15 and 17:

- cosine is descended through the `2*pi` additive-circle quotient, so the
  intrinsic torus Kuramoto energy is continuous and cannot depend on a
  half-open representative at the seam;
- restricting that torus energy to `configurationGridPoint` is exactly
  `finiteKuramotoEnergy`, reusing the real periodic energy binding from Phase
  17 rather than introducing a second energy convention;
- the physical potential is exactly `-beta * E`, matching the existing
  `gibbsEquilibrium` weight `exp (-beta * E)` with no sign reversal;
- the raw product-grid partition equals the actual finite Gibbs partition,
  while the probability-normalized partition is exactly that value divided by
  `q^N`; the existing `N * log q` cell-count offset is therefore inherited
  without suppressing a normalization factor;
- Foundation's strict finite Gibbs distribution is converted canonically to a
  probability measure, physically embedded, and proved equal as a measure to
  the product-grid exponential tilt;
- the finite distributions in that equality are exactly the detailed-balance
  equilibria nominated by the certified sparse thermal rates for positive
  mobility and inverse temperature;
- those actual dyadic rate equilibria therefore converge weakly, after phase
  embedding, to the Haar-reference torus Gibbs law for the same fixed
  potential;
- the zero-site case is proved separately: both spaces are one-point systems,
  so finite and continuum laws are already equal. Atomic/Haar singularity is
  not asserted there.

This closes a fixed-finite-site equilibrium bridge. It does not prove process
convergence, mixing, convergence of raw Shannon entropy, finite-grid KL
convergence against Haar, interchange of thermodynamic limits, or any runtime
conformance claim. The remaining stochastic chain is still the graph-norm
core, Poisson/cadlag interpolation and tightness, Dynkin passage to cluster
laws, and well-posedness of the limiting torus martingale problem.

## 27. Phase-20 actual Kuramoto finite-Fourier generator-stable algebra

`FiniteFourierGeneratorAlgebra.lean` closes the exact algebraic portion of the
later graph-core obligation without claiming graph-norm density:

- explicit constructors prove that the real finite multivariate Fourier class
  is closed under scalar multiplication, addition, product-to-sum
  multiplication, first and second coordinate derivatives, and finite sums
  over coordinates;
- coordinate cosine and sine atoms prove separation of the real periodic lift
  whenever a coordinate trigonometric pair differs, without falsely claiming
  to separate representatives differing by an integer `2*pi` winding;
- `finiteFourierTotalizedOperatorPolynomial` explicitly represents Foundation's
  totalized algebraic Langevin-operator formula whenever energy and observable
  are finite Fourier polynomials;
- `kuramotoEnergyPolynomial` explicitly represents Foundation's actual
  double-sum `realKuramotoEnergy`, including diagonal and nonsymmetric coupling
  matrices, and its evaluation is proved pointwise exact;
- for `beta != 0`,
  `actualKuramotoAnalyticGenerator_finiteFourier_of_beta_ne_zero` pairs that exact
  representation with the configuration-uniform analytic grid-generator limit;
- for `0 < mobility` and `0 < beta`,
  `actualDyadicSparseKuramotoGenerator_converges_to_finiteFourierImage` directly
  proves that the actual positive-rate dyadic sparse-chain generator converges
  uniformly over stored configurations to evaluation of the explicit
  finite-Fourier image; no parallel generator is introduced;
- at `beta = 0`, `multivariateThermalGridGenerator_beta_zero` proves that the
  thermal grid generator is identically zero. Lean's totalized algebraic
  formula may retain a nonzero drift term there, so no beta-zero grid-limit
  interpretation is asserted.

This is an exact generator-stable algebra and a positive-temperature finite-chain
limit, not a proved graph-norm core. Mathlib's ambient
AddCircle Fourier span is uniformly dense, but using that fact in a process
limit still requires a theorem approximating both `f` and `Lf` in the selected
martingale-problem graph topology. `GraphNormFourierClassApproximation` records that
remaining premise explicitly. Poisson/cadlag interpolation, path tightness,
passage of the Dynkin identity to cluster laws, and well-posedness of the torus
martingale problem remain open; no process convergence is inferred here.

## 28. Phase-21 dyadic Kuramoto local characteristics

`DyadicKuramotoLocalCharacteristics.lean` closes the uniform clock, bracket,
and statewise drift obligations left visible by the clocked-word donor:

- `kuramotoCouplingL1` is the entrywise coupling-matrix `L¹` size, and both
  `realKuramotoEnergy` and every certified finite-grid restriction are proved
  to have absolute value at most that quantity, without symmetry or
  zero-diagonal assumptions;
- every allowed actual sparse thermal edge is bounded by
  `rateScale / mesh^2`, where
  `rateScale = (mobility / beta) * exp (beta * couplingL1)`;
- exact reindexing through `cyclicNeighborEquiv`, rather than a loose
  destination-cardinality estimate, bounds the outgoing rate by
  `2 * sites * rateScale / mesh^2`;
- `canonicalDyadicKuramotoClock` strictly dominates every outgoing rate with
  frequency `((2 * sites + 1) * rateScale) / mesh^2`, including at zero sites,
  and its frequency times mesh squared is proved exactly equal to the
  level-independent numerator;
- the actual configuration-phasor rate-weighted squared increment is bounded
  by `2 * sites * rateScale`; the zero-site case is proved separately and
  contributes exactly no jump;
- `rateDrift` records the deterministic statewise rate drift. Its real and
  imaginary phasor coordinates are proved exactly equal to the actual sparse
  generator applied to the existing cosine and sine Fourier atoms;
- coefficient-`L¹` bounds on the explicit finite-Fourier generator images,
  together with configuration-uniform generator convergence and a finite
  coarse-level sum, prove one uniform statewise phasor-drift bound over every
  dyadic level and stored configuration.

The last theorem is deliberately called a **statewise rate-drift bound**, not
a predictable-drift theorem. Foundation still has no infinite clocked process,
arrival-time construction, adapted filtration, compensator, or stopping-time
restart law for this chain. The proved second-moment scale is proportional to
`|t-s|`, which lies on the critical boundary and by itself does not imply
continuous-path tightness through Kolmogorov. A future donor must construct the
actual process, prove conditional martingale/bracket estimates at stopping
times, and supply an Aldous-Ascoli argument (or genuinely stronger moments).
No path tightness, Brownian/SDE identification, martingale-problem solution, or
process convergence is inferred here.

## 29. Phase-22 canonical Poisson clock and actual jump geometry

`ClockedOscillatorIncrementBound.lean` and
`DyadicClockedOscillatorBinding.lean` close the finite-word fluctuation layer:

- the cyclic successor chord is bounded by the phase mesh with an exact winding
  witness at the `0 = 2*pi` seam;
- a word with `q` transitions has exactly `q + 1` samples, and its expected sum
  of squared jumps satisfies the exact finite-step recursion and the bound
  `q * mesh^2`;
- the genuine Poisson count law has mean `frequency * duration`, proved from
  its factorial series rather than assumed as a clock receipt;
- mixing the finite-word bounds over that law gives
  `E[sum ||Delta X||^2] <= frequency * duration * mesh^2`;
- for the actual dyadic sparse-Kuramoto rates, positive-rate destinations are
  exact cyclic nearest neighbors, and the full configuration phasor jump is at
  most the dyadic mesh;
- the canonical clock from Phase 21 discharges diffusion scaling exactly, with
  `frequency * mesh^2 = (2 * sites + 1) * rateScale`.

This is an expectation over random finite skeletons, not predictable quadratic
variation of an adapted continuous-time process. It supplies neither event
times nor stopping-time estimates and does not by itself prove tightness.

## 30. Phase-23 common Poisson-counted finite-word law

`ClockedFiniteWordLaw.lean` turns the preceding weighted sums into one genuine
probability law on the dependent carrier `Sigma q, FinitePath State q`:

- for every count `q`, the exact sparse path weights normalize to a probability
  mass function on words with `q` transitions;
- the joint law first draws the genuine Poisson count and then the Markov word;
- pushing the joint law through the count coordinate returns exactly the
  original Poisson law, including the zero-duration branch;
- every atom has the expected Poisson weight times its exact Markov path
  weight; and
- the squared-jump expectation under this probability law is exactly the
  earlier count-fiber mixture and inherits its clock-scaled bound.

The carrier still has no event times. It is a common law for one finite horizon,
not a projectively consistent family, infinite trajectory, or Markov process.

## 31. Phase-24 finite-horizon timed-word law

`TimedFiniteWordLaw.lean` adds a genuine finite-horizon time coordinate without
smuggling in a process theorem:

- conditional on a count-`q` word and positive horizon `T`, it samples `q`
  auxiliary-labeled independent uniform points in `(0,T]`; for `T = 0` the
  conditional fiber is totalized by a Dirac mass and the positive-count fibers
  are null under the Poisson marginal;
- the labels are exchangeable auxiliary points, **not transition identities**.
  A time `t` selects the already-chronological skeleton prefix solely by the
  number of points at or before `t`;
- forgetting the times returns exactly the common finite-word law, and the
  count pushforward is exactly the genuine Poisson count law;
- elapsed count is bounded, monotone, and measurable, and the evaluated state
  has exact pointwise initial and terminal endpoint identities on the stated
  positive-time support; and
- the timed law preserves the distribution of the skeleton squared-jump
  observable and therefore its existing expectation bound.

These separate finite-horizon laws are not yet proved projectively consistent.
No independent-increment law, memoryless restart, infinite exponential-wait
construction, cadlag path measure, filtration, strong Markov theorem,
stopping-time modulus, tightness, or process convergence is asserted.

## 32. Phase-25 shared oscillator-continuum resting point

`OscillatorContinuumRestingPoint.lean` packages the completed finite-resolution
spine around one primitive parameter record rather than joining unrelated
existence statements. From only a positive finite site count, positive
mobility and inverse temperature, a coupling matrix, and a finite-Fourier
observable, it definitionally derives one common energy, actual sparse rate
family, canonical clock, Gibbs initial law, uniformized kernel, phasor
embedding, word law, and explicit continuum generator image. It then proves:

- configuration-uniform convergence of the actual dyadic sparse generator to
  that explicit finite-Fourier image;
- the exact finite-prefix Dynkin identity under the same Gibbs initial law,
  rates, clock, kernel, and observable;
- the exact Poisson count marginal and the clock-scaled squared-jump bound;
- detailed balance for the same actual rates and finite Gibbs law;
- weak convergence of those one-time finite equilibria to the corresponding
  Haar-reference torus Gibbs equilibrium;
- actual statewise phasor bracket and uniform statewise drift bounds; and
- a separately proved zero-site equilibrium boundary.

`restingPointBundle` derives every conclusion from the primitive record, and a
concrete one-site zero-coupling witness establishes that the package is
inhabited. That witness demonstrates formal non-vacuity only; it is not a
nontrivial dynamical experiment.

This is the last honest finite-resolution resting point before the
oscillator-to-learning-system chain. The open stochastic bridge is now sharply
localized: build a cross-horizon-consistent timed/cadlag law (or an infinite
exponential-wait CTMC), prove initial/evaluation and physical-time Dynkin
identities, obtain stopping-time tightness, pass the martingale problem to
cluster laws, and prove uniqueness. One-time Gibbs convergence, skeleton-word
variation, and deterministic local characteristics must not be relabeled as
process convergence while those obligations remain open.

## 33. Phase-26 actual-system timed binding

`ActualTimedOscillatorBinding.lean` removes the last generic/actual seam at
this finite-horizon level. For every positive-site resting-point `Parameters`
system and dyadic level, it definitionally instantiates the timed construction
with that same system's finite Gibbs initial distribution, actual sparse-rate
canonical clock, uniformized kernel, and configuration-phasor embedding. It
proves:

- forgetting all auxiliary time points returns exactly `system.wordPMF`;
- the count marginal is exactly the genuine Poisson law at
  `system.clockFrequencyNN` and the chosen horizon;
- attaching time points leaves the full distribution of the phasor skeleton's
  squared-jump variation unchanged; and
- that transported observable retains the already-derived
  `duration * system.clockConstant` expectation bound.

The deterministic endpoint identities from Phase 24 are not promoted to
endpoint measure laws here. Doing so still requires law-level transport of the
positive-time support through the dependent attachment mixture and fixed-step
initial/terminal evaluation marginals; the terminal statement also uses Gibbs
stationarity. No placeholder receipt is introduced. Cross-horizon consistency,
independent increments, restart, cadlag paths, adapted/predictable
characteristics, stopping-time control, tightness, martingale-problem passage,
and process convergence remain the next stochastic bridge.

## 34. Phase-27 exact finite-horizon restriction carrier

`TimedFiniteWordRestriction.lean` and
`ActualTimedOscillatorRestriction.lean` close the raw-carrier portion of the
first cross-horizon bridge without turning it into a stochastic-process claim:

- restriction filters auxiliary labels whose times satisfy `t <= S`, then
  re-enumerates those survivors in increasing original-label order;
- because the Markov skeleton is already chronological and the labels are not
  transition identities, restriction truncates the skeleton to the **number**
  of survivors rather than selecting transitions by label;
- the dependent restriction map is measurable. Its proof partitions every
  fixed-count time fiber into finitely many measurable survivor-label regions;
- survivor count is exactly `elapsedCount`, every retained time is at most the
  new horizon, and evaluation at every `t <= S` is pointwise unchanged;
- nested survivor enumeration is proved equal to direct enumeration, so for
  `S <= T` the exact dependent word identity
  `restrict S (restrict T timed) = restrict S timed` holds;
- pushing an arbitrary input measure through those two raw maps consequently
  equals its direct restriction pushforward; and
- the same pathwise and arbitrary-measure identities are instantiated on the
  exact dyadic state carrier selected by
  `OscillatorContinuumRestingPoint.Parameters`.

A formal two-label hostile example has times `(3/4, 1/4)` at horizon `1/2`.
Exactly one label has elapsed, but label zero is not a survivor. This refutes
the tempting `take (elapsedCount ...)` operation on auxiliary labels.

The stronger family identity

`map (restrict S) (timedFiniteWordMeasure frequency T initial kernel)
 = timedFiniteWordMeasure frequency S initial kernel`

is **not** claimed. Its honest proof needs two substantial distributional
lemmas not currently packaged by the Foundation/Mathlib API:

1. thinning independent uniform labels under a Poisson count, including the
   dependent re-enumerated survivor tuple, yields a Poisson count at parameter
   `frequency * S` with iid uniform labels on `(0,S]`; and
2. marginalizing a fixed-step Markov word over every suffix yields exactly the
   prefix path PMF at the survivor count.

At the density level, the missing thinning algebra must expose
`exp(-lambda*T) * lambda^q / q!` and the binomial survivor-subset sum, rather
than hide the conclusion in a receipt. Until those lemmas are proved, actual
cross-horizon law projectivity, oscillator-state independent increments,
memoryless restart, a cadlag process, adapted Dynkin identities, Aldous
tightness, and process convergence remain open. In particular, independent
Poisson **clock** increments would not imply independent oscillator-state
increments; the latter are generally false for a Markov chain whose future
state depends on its current state.

## 35. Phase-28 oscillator-to-learning realization seam

`OscillatorLearningRealizationBridge.lean` joins the shared actual dyadic
system to the existing learning and coherence-capital algebra without calling
an arbitrary thermal move learning. Its central witness must nominate at least
one concrete source/next transition and prove, for every nominated event:

- positive rate in the exact `system.rates level` used by the continuum
  resting point;
- an exact decoder equality to the addressed delta update, with a unit cue,
  `0 < eta < 2`, and a changed decoded state;
- exact orthogonality to every protected readout channel; and
- nonincrease of that same system's finite Kuramoto energy.

It also binds one existing `CLRFiniteTempTaskRealization` to the actual inverse
temperature, one actual coupling entry, and an actual stored phase pair at the
nominated source state, and requires nonnegative real couplings for
the exact coercion back to Foundation's primitive `NNReal` coupling carrier.
From those bridge facts the module derives rather than stores:

- an actual one-coordinate cyclic oscillator move, positive canonical-kernel
  probability, and positive reverse thermal rate;
- nonzero addressed error, strict addressed-error contraction, strict local
  task-fit increase, and an existing `ProtectedTaskStep` certificate;
- exact preservation of every nominated orthogonal readout;
- a nonnegative energy-reserve alignment using the proved uniform ceiling
  `sum |K_ij|`;
- nonnegative nested coherence capital and capital legality of every learning
  event, with strict capital growth under positive base richness and strict
  energy descent;
- monotone capital along any trace consisting entirely of nominated learning
  events, exact acceptance by the legality gate, and complete-state rollback
  for a capital-decreasing proposal; and
- the existing shared generator/Gibbs/Dynkin/timed-word bundle plus the bound
  CLR local task-descent theorem on the same system data.

The reverse-support theorem is a hostile boundary: after strict energy
descent, the physical reverse transition remains possible under the reversible
thermal dynamics but cannot also satisfy the energy-nonincreasing learning
predicate. Learning is therefore an oriented selection law on physical
possibilities, not detailed balance or equilibrium renamed.

This closes the formal composition seam once an exact representation witness
is supplied. It does **not** construct a semantic decoder, establish the
witness for runtime bytes, prove that every oscillator transition learns,
identify CLR with an arbitrary external loss, or close OSR-C2's empirical
existence claim. It also adds no projective path law or process convergence.

## 36. Phase-29 infinite-process learning-event binding

`OscillatorProcessLearningBinding.lean` places the exact source/next edge
nominated by `OscillatorLearningRealization` inside the already constructed
`InfiniteClockedMarkovProcess` law. The probability is not assumed in a new
receipt. It is evaluated from the Ionescu--Tulcea prefix/next-state
factorization at step zero:

`P(path 0 = source and path 1 = next)`

is exactly

`ENNReal.ofReal (initial.probability source)`
`* ENNReal.ofReal (kernel.transition source next)`.

Here `initial` is definitionally the actual finite Gibbs equilibrium selected
by the shared oscillator parameter spine, and `kernel` is definitionally the
actual canonical uniformization of the same sparse Kuramoto rates. The first
factor is strictly positive because the Gibbs distribution has full support;
the second is strictly positive by the realization's positive actual rate and
the previously proved exact rate-to-kernel bridge. Consequently the nominated
learning cylinder has strictly positive probability both in the infinite
state skeleton and in the joint skeleton/independent-holding-time law.

The derived consequence bundle keeps the very same edge attached to:

- exact addressed-delta decoding and strict addressed-error contraction;
- strict local task-fit improvement and exact preservation of all supplied
  orthogonal protected readouts;
- nonnegative coherence capital and capital legality;
- the actual cyclic nearest-neighbor move and positive reverse rate, kernel,
  infinite-skeleton, and all-time path support, with reverse learning exclusion
  under strict energy descent;
- almost-sure nonexplosion of the joint all-time clocked carrier; and
- the exact primitive nonnegative coupling, phase, and unit-amplitude
  oscillator carrier selected by the realization witness.

This is a positive-support theorem, not a typicality theorem. A positive event
may still be rare. `learningEvent` and the semantic decoder remain supplied
selection witnesses; the equilibrium law is not filtered into a learning-only
law. In particular, the module does **not** claim that every physical edge
learns, that an arbitrary thermal trajectory has monotone coherence capital,
that CLR equals the addressed external task, or that the current Python
runtime realizes the witness. It adds no oscillator-state independent
increments, stopping-time restart, cadlag realization, quantitative event
frequency bound, tightness, or process-convergence result.

## 37. Phase-30 timed-law projectivity ingredients

`TimedFiniteWordLawProjectivity.lean` closes the two distributional
ingredients named as missing in Phase 27, without hiding either behind a
receipt:

- a finite Markov path of `q` steps maps under chronological prefix truncation
  to the exact normalized `r`-step path PMF. The proof transports both finite
  laws through their common infinite Ionescu--Tulcea skeleton and therefore
  genuinely sums out every suffix;
- for each fixed survivor-label set, the iid time law assigns exactly the
  product Bernoulli mass `p^r (1-p)^(q-r)`;
- the disjoint union over all `choose(q,r)` survivor-label sets gives the
  actual fixed-count survivor event exactly the binomial mass
  `choose(q,r) p^r (1-p)^(q-r)`;
- the one-label masses are the exact interval-length ratios, their survivor
  and late masses sum to one even at degenerate endpoints, and conditioning a
  surviving larger-horizon label gives exactly the smaller-horizon uniform
  law; and
- the pointwise Poisson/binomial coefficient identity is proved: a Poisson
  total atom followed by Bernoulli marking equals the product of the survivor
  and late Poisson atoms. The proof exposes the exponential, power,
  binomial-coefficient, and factorial cancellation.

The module also proves that any fixed survivor-label set acts on the state
word only through its cardinality: marginalizing the unused state suffix gives
the registered shorter Markov word. This remains distinct from clock
independence; Markov oscillator-state increments are not declared independent.

The final dependent-sum assembly

`map (restrict S) (timedFiniteWordMeasure frequency T initial kernel)
 = timedFiniteWordMeasure frequency S initial kernel`

is still not claimed. Its remaining proof obligation is to combine the
per-label restricted-and-re-enumerated time-coordinate pushforward with the
proved disjoint survivor-set partition, then interchange that finite subset
sum with the count/path mixture kernel. The scalar binomial/Poisson algebra
and the complete state-prefix marginal needed by that assembly are now
theorems. No oscillator-state independent increments, restart, cadlag path,
tightness, or process-convergence conclusion follows from this slice.

## 38. Phase-31 dependent timed-law assembly

`TimedFiniteWordLawFullProjectivity.lean` closes the dependent time-coordinate
and fixed-count assembly that Phase 30 left open:

- selecting and re-enumerating any registered survivor-label set pushes its
  restricted iid time law to the exact smaller-horizon iid law, multiplied by
  the exact survivor/late Bernoulli region mass;
- actual `restrictHorizon` on one attached word is therefore the finite sum of
  smaller-horizon attached chronological prefixes over all survivor-label
  sets, and those regions are proved pairwise disjoint and exhaustive;
- the horizon-specialized Poisson/binomial atom factorization is transported
  to `ENNReal`, with all finite-factor side conditions explicit, and summing
  every late count gives the exact smaller-horizon Poisson atom;
- attaching times after a fixed label-set prefix map commutes with the proved
  fixed-step Markov suffix marginal; and
- consequently, for every fixed original count, pushing the normalized timed
  Markov-word law through horizon restriction is exactly the finite mixture
  of normalized smaller-horizon fixed-count laws with the registered
  survivor-label weights.

The only unclosed equality is now the outer all-count assembly: interchange
the fixed-count label-set sum with the Poisson count mixture, group subsets by
cardinality, and reindex `q = r + k` so the proved late-count `tsum` applies.
Accordingly this module still does **not** claim the final full
`map (restrict S) timedLaw(T) = timedLaw(S)` identity. It also does not claim
independent oscillator-state increments, restart, a cadlag realization,
tightness, or process convergence.

## 39. Phase-32 full strict-interior timed-law projectivity

`TimedFiniteWordLawFinalProjectivity.lean` closes the outer all-count
obligation left by Phase 31. It proves that the full timed law is the genuine
Poisson mixture of its normalized fixed-count timed laws, groups every finite
survivor-label set by its cardinality, and reindexes a total count together
with a bounded survivor count as an unconstrained pair of survivor and late
counts. The previously proved Poisson thinning `tsum` then collapses the late
count exactly.

The resulting theorem is the genuine strict-interior distributional identity

`map (restrictHorizon S) (timedFiniteWordMeasure frequency T initial kernel)
 = timedFiniteWordMeasure frequency S initial kernel`

under `0 < frequency`, `0 < S`, and `S < T`. This is no longer a receipt or a
fixed-count surrogate: it is equality of the separately constructed full
probability measures on dependent timed words.

The theorem thins only the independent auxiliary Poisson clock labels and
marginalizes the unused suffix of the Markov skeleton. It does **not** assert
independent oscillator-state increments. The endpoint seams `S = 0` and
`S = T`, Markov restart, a cadlag realization, stopping-time results,
tightness, and process convergence remain separate obligations.

## 40. Phase-33 exponential-arrival and ordered-shadow closure

`InfiniteClockedFiniteShadow.lean`,
`OrderedArrivalOrderStatisticsAll.lean`, and
`OrderedArrivalFiniteShadowEquality.lean` close the distributional seam
between the all-time exponential-clock construction and the finite timed-word
law. The proof does not identify the raw iid uniform labels with chronological
arrivals. Instead it first applies the measurable, tie-stable canonical sort
from `OrderedArrivalFiniteShadow.lean`.

The load-bearing results are:

- iid exponential waits have an exact Poisson elapsed-count marginal for
  every nonnegative horizon, derived from a renewal equation rather than a
  stored Poisson-process receipt;
- truncating the infinite Ionescu--Tulcea skeleton at that count has exactly
  the existing normalized finite-word law, including the zero-count fiber;
- arbitrary atomless iid time tuples split into factorially many permutation
  chambers with null tie set;
- after the Poisson/factorial cancellation, sorted iid interval labels and
  exponential arrival times have the same ordered-simplex density at every
  count, including the zero-horizon null fibers;
- the arbitrary-dimensional arrival shear is proved volume preserving and
  maps the positive-wait simplex to the chronological-time simplex; and
- reassembling the count/path fibers gives an exact equality of full measures:
  the ordered finite shadow of the genuine all-time oscillator law is the
  canonical-time-sorted pushforward of the separately constructed timed-word
  law.

The equality has exact actual-system specializations and exact count,
complete-word, and fixed-time `stateAt` pushforwards. Sorting changes only the
exchangeable auxiliary labels; it never permutes the already chronological
Markov skeleton. These remain finite-horizon measure identities. They do not
construct a filtration, prove restart or independent oscillator increments,
or provide a cadlag/Skorokhod path-space theorem.

## 41. Phase-34 physical-time Dynkin expectation

`PhysicalTimeDynkinLaw.lean` replaces the random-count skeleton compensation
by the genuine Lebesgue occupation of the rate generator along the timed
word's `stateAt`. For a word with `q` transitions, the proof evaluates every
Bernstein basis integral and obtains the exact mean spacing
`T / (q + 1)` for each of the `q + 1` chronological states. Joint
measurability, bounded integrability, and Fubini are established before the
clock and Markov sums are rearranged.

The all-count calculation then uses the exact Poisson size-bias identity and
the exact one-step Markov-prefix marginal to shift the count once. Absolute
summability is proved before that shift, and the missing zero-prefix term is
shown to vanish. Positive-horizon endpoint values are identified almost
everywhere from the `(0,T]` support of the attached labels; the zero-horizon
case is pointwise zero and involves no division.

Consequently, for every nonnegative finite horizon,

`E[f(X_T) - f(X_0) - integral_(0,T] Lf(X_t) dt] = 0`.

The canonical specialization uses exactly the shared Parameters-derived
sparse rates, canonical clock, uniformized kernel, Gibbs initial law, and
finite-Fourier observable. This is a one-horizon expectation identity. It is
not yet the conditional martingale identity relative to a filtration, a
strong-Markov/stopping-time theorem, a cadlag path-space construction, or a
process-convergence result.

## 42. Phase-35 explicit nontrivial oscillator-learning witness

`ExplicitOscillatorLearningWitness.lean` turns the previously conditional
learning-realization interface into a concrete existence theorem. The example
has two oscillators on the level-zero four-phase grid, reciprocal unit
off-diagonal coupling, source phase indices `(0,2)`, and destination `(0,1)`.
One and the same backward move of the plastic oscillator carries every
conclusion:

- its exact sparse thermal rate is `4 * exp(1) / pi^2`, hence its canonical
  transition and Gibbs-initialized all-time first cylinder have positive mass;
- its actual finite Kuramoto energy is computed exactly as `2 -> 0`;
- the representation is the substrate phase index on the plastic coordinate,
  not a source/destination lookup table;
- a target fixed in advance at index `1`, unit cue, and learning rate `1`
  give the exact addressed delta equality and strict error contraction
  `1 -> 0`;
- the unchanged reference oscillator supplies a nonempty, nonzero protected
  readout whose value is exactly `1 -> 1`; and
- the same strict energy fall, at fixed positive richness, yields strict
  growth of the already defined energy-derived coherence capital.

The selector is explicitly extra structure: a backward plastic-site move is
admitted only when it strictly lowers the actual energy. It is not identified
with the reciprocal thermal support. The module proves the corresponding
no-free-witness controls:

- an invariant decoder forbids every nominated event that requires represented
  change;
- energy-flat positive-rate support forbids strict growth of the
  energy-derived capital;
- a neutrally defined bidirectional selector is incompatible with strict
  energy orientation;
- reciprocal support and detailed balance therefore cannot choose the
  learning direction;
- zero coupling preserves the phase move but removes the strict energy
  orientation;
- the physical reverse edge remains supported but is rejected by the
  selector; and
- freezing the decoder preserves the physical edge while destroying the
  required represented change.

The companion `EXPLICIT_WITNESS_BLIND_DEFINITION_AUDIT.md` classifies opaque
`D_001`--`D_011` cards as primitive data, derived quantities, empirical
bridges, selection premises, runtime receipts, or theorem conclusions before
revealing their semantic names. It keeps `learningEvent`, structural depth,
the CLR bridge, approximate locking, and coherent-bond thresholding from being
smuggled into conclusions by suggestive vocabulary.

This is a nonvacuous mathematical oscillator-to-addressed-learning existence
result with discriminating ablations. The CLR channel is deliberately
zero-drift and separate, so it receives no credit for the nontrivial decoded
update. No theorem says that arbitrary thermal moves learn, that the selector
is generated by equilibrium, that the runtime artifacts construct this
witness, or that coherence capital has been empirically validated as a
universal physical currency.

## 43. Phase-36 resting-point hardening gate and successor intake

The Phase-35 witness closes conditional inhabitation, but it deliberately keeps
its nontrivial addressed update separate from a zero-drift CLR channel.  The
next headline is therefore not another consequence attached to that witness:

> derive the represented addressed update from one nonzero CLR update on the
> same oscillator transition, then show that the mechanism composes on a
> topology with more than one nominated learning move.

This is the immediate formal milestone.  The decoder, cue, target, learning
rate, selector, and graph must be fixed independently of the destination.  The
CLR coupling delta and the represented delta must be computed and proved equal,
not stored as parallel realization fields.  The same transitions must retain
positive physical support, strict addressed-error contraction, protected
readouts, and explicit energy/capital accounting.  Zero-CLR, invariant-decoder,
flat-energy, reverse-orientation, and graph-deletion ablations must cut named
joints in that chain.  The P0 formal successor
`RSCH-3682144572b6bcbaf7f6` records this target without claiming it is proved.

### 43.1 Even-site star family: the size test and its exact limit

Before the multi-transition theorem, the Phase-35 point witness should be
hardened into the following exact family.  For every `m >= 1`, use `2*m` sites:
one plastic star center moves from phase `pi` to `pi/2`, `m` reciprocal
unit-coupled leaves remain at phase `0`, and `m - 1` reciprocal unit-coupled
leaves remain at phase `pi`.  Every site participates in the connected graph;
there is no inert padding.

Under the repository's directed-pair Kuramoto-energy convention, the intended
family has

`energy source = 2`, `energy next = 0`, and
`thermal rate source next = 4 * exp(1) / pi^2`.

The substrate phase coordinate at the center supplies the same fixed-target
decoded contraction as the two-site witness, while the unmoved leaves supply a
nonempty family of protected channels.  The exact all-time first-cylinder and
strict energy-derived capital conclusions should then follow for every member,
with concrete `n = 4` and `n = 8` corollaries.

The graph ablations distinguish structural roles.  Removing any phase-zero
leaf balances the two leaf populations and makes the nominated energy change
`0 -> 0`, destroying strict orientation and strict capital growth.  For
`m >= 2`, removing a phase-`pi` leaf changes the pinned source energy from `2`
to `4` and the rate from `4 * exp(1) / pi^2` to
`4 * exp(2) / pi^2`; it does not destroy descent, but it falsifies the exact
family calibration.

This family would establish size-parametric causal coupling, including at
`n = 100`; it would not establish generic sufficiency for arbitrary
hundred-site systems.  It still has one plastic center, one nominated move, and
an explicitly chosen star.  It proves neither multiple plastic updates,
nonstar topology, pathwise update composition, graph emergence, nor that CLR
causes the addressed update.  Those are exactly the extra burdens of the P0
formal successor above.

### 43.2 Fail-closed blind-definition audit

The companion blind audit found a live process defect: its first Lean inventory
stopped at `D_008` and misclassified that card while the prose inventory already
ran through `D_011`.  Manual correction restored agreement, but the green build
could not detect the mismatch.  The next seal must therefore use one
machine-readable reveal manifest that binds opaque cards to declarations,
roles, audited dependencies, and source fingerprints.  A routine gate must
enforce card/declaration bijection, Lean/Markdown role parity, complete
definition coverage, and explicit invalidation after audited source changes.
An independent blind review remains required after the mechanical gate.

The manifest and checker are not implemented here.  This phase records the
requirement and the prior incident; it does not relabel the current manual audit
as fail closed.

### 43.3 Small stochastic composition cleanup

Two finite-horizon seams should be packaged before the larger process program:

- prove that the literal `physicalRateCompensated` observable is invariant
  under `canonicalizeTimes`, then transport its expectation-zero theorem across
  `orderedArrivalShadowMeasure_eq_map_canonicalizeTimes`, with both generic and
  actual-oscillator specializations; and
- close the `S = 0` and `S = T` timed-law restriction endpoints and combine
  them with strict-interior projectivity into the natural `0 <= S <= T`
  statement.

This would place the physical-time Dynkin expectation directly on the genuine
finite shadow of the all-time exponential process and remove two bookkeeping
edges.  It would still be an unconditional one-horizon identity.  It supplies
no filtration, conditional martingale, restart, cadlag path law, stopping-time
tightness, cluster-law identification, uniqueness, or process convergence.

### 43.4 Successor intake queue and non-duplication boundary

The original inert intake `RSCH-5f2932d5c9d0881f12e7` remains the predecessor
for the general realization records, numerical-flow conformance, CLR/task
bridges, checked receipt, and runtime custody.  It is not edited, replaced, or
silently broadened.  Three successor deltas are separately queued so the three
kinds of existence cannot borrow one another's conclusions:

- `RSCH-3682144572b6bcbaf7f6` — P0 formal,
  **CLR-derived addressed updates on a multi-transition oscillator topology**;
- `RSCH-29198d8f54b7a97b7e92` — P0 architectural,
  **runtime-constructed oscillator learning witness and same-update receipt**;
- `RSCH-b4f32ea619d705bb599c` — P1 formal,
  **filtered oscillator process, conditional Dynkin law, and process-limit
  closure**.

All three records are creditless, execution-inert proposals queued for scoping.
They prove nothing, authorize no run, and do not change the status of the sealed
Phase-35 mathematical witness or the predecessor OSR program.

## 44. Phase-37 CLR-derived coupling learning witness

`CLRCouplingFieldDynamics.lean` and
`ExplicitCLRCouplingLearningWitness.lean` now close the single-step half of
the Phase-36 headline without filling the old `exactAddressedUpdate` field.
The state carrier is enlarged honestly by an operator split: one phase edge is
sampled in an immutable pre-update `Parameters` system, and a slower selected
CLR Euler write then constructs a new reciprocal coupling field.  The
post-field is a definition, not a receipt premise; its equality to the
addressed update is proved afterward on the full coupling vector.

The explicit carrier is the connected reciprocal path

`0 --(2)-- 1 --(1)-- 2 --(1)-- 3`.

The physical edge moves site `1` from quadrature to alignment while the other
phases remain zero.  In the same pre-update system Lean proves:

- active-bond alignment changes exactly from `c = 0` to `c = 1`;
- finite Kuramoto energy changes exactly from `-2` to `-8`;
- the sparse thermal rate is exactly `4 * exp(3) / pi^2`; and
- the canonical kernel, infinite skeleton cylinder, and independently clocked
  cylinder all give the edge positive mass.

With `eta = radius = 1`, Euler duration `1/8`, and active coupling `K = 2`,
the observed CLR law gives

`K+ = 3/2 + R0(2)/8`.

The addressed coupling target is the fixed calibrated rational `7/4`, chosen
independently of `R0(2)` and of the computed destination.  The reciprocal cue
reads both directed entries, so its squared norm is `2`, its initial readout
is `4`, its scalar target is `7/2`, and the learning rate is derived as

`alpha = (4 - R0(2))/4`, with `3/4 < alpha < 1` and
`2 * alpha < 2`.

Unfolding the CLR definition proves that the complete post-coupling vector is
exactly the existing addressed delta update.  The addressed error contracts
strictly, both other reciprocal bonds retain their nonzero readout `2`, and
the post-update positive-support graph remains exactly the connected four-site
path.  At the scalar task level, CLR is a strictly positive preconditioner of
the negative gradient of `(K - 7/4)^2 / 2` at `K = 2`; the local addressed-loss
derivative and the CLR-potential derivative have the certified negative signs.

The phase leg is load-bearing rather than decorative.  Applying the exact
same coupling operator at the actual source alignment `c = 0` gives `K+ = 3/2`
and merely flips the addressed error from `-1/2` to `+1/2`.  Its magnitude is
unchanged, and it fails the fixed learning-rate update obtained after the
physical edge.  The observed `c = 1` state contributes the strictly positive
`R0(2)/8` correction and is exactly what turns the finite step into strict
contraction.  Separate theorems also exclude a frozen field, applying the
selected write to a protected bond, and asking one target-blind drift at one
gain to serve two distinct targets.

This is the requested existence theorem that oscillators can perform one
addressed coupling update *by the stated CLR law*.  Its exact boundary is also
now sharper.  Bare CLR remains target-blind; no theorem derives alignment from
an arbitrary task or nudge.  `Parameters` remains immutable, so the receipt is
an operator-split one-step construction, not a joint phase/coupling Markov
process.  There is one selected bond, not two interacting plastic updates.
Consequently `RSCH-3682144572b6bcbaf7f6` remains queued for multi-transition
composition/interference, a target-to-alignment law, and topology ablations.
The even-site family, runtime construction, fail-closed blind-audit checker,
and filtered process-limit records likewise remain open.

## 45. Phase-38 target-causal two-step CLR witness

`TargetCausalTwoStepCLRWitness.lean` and
`TargetCausalTwoStepCLRPhysics.lean` close the next explicit mechanism point.
This is no longer two independent learning witnesses placed side by side.  One
fixed binary target table, one represented-readout residual selector, one
target-independent CLR radius, and one common normalized learning rate are
declared before either post-field exists.  On the connected reciprocal path

`0 --(2)-- 1 --(1)-- 2 --(2)-- 3`,

the selector initially ties and deterministically chooses the left endpoint
bond.  The target phase clamp changes its actual cosine alignment, the bare
target-blind CLR law definitionally constructs the first reciprocal field, and
Lean then proves that complete field vector equal to the existing addressed
delta update.  The resulting represented error contraction changes the same
selector's residual ranking, so it chooses the distinct right endpoint bond.
A second supported phase clamp and a second definitionally CLR field write
produce the nested two-address update.  The two fixed-address writes commute
because their cues are orthogonal; the adaptive selector stages them in one
specific order and is not claimed to commute.

The causal joints are explicit:

- target alignment is derived from the target phase code rather than stored as
  a parallel lookup table;
- the selector measures the same reciprocal represented error used by the
  addressed update, not an unrelated one-direction scalar residual;
- the cue norms are exactly `2`, the common rate is `R0(2)/2`, and the actual
  normalization product is exactly `R0(2)` with `0 < R0(2) < 1`;
- both scalar coupling losses strictly decrease, and the CLR drift is typed as
  a positive-preconditioned negative derivative of each fixed target loss;
- a fail-closed executor checks the fixed-anchor invariant and cyclic
  nearest-neighbour support before returning either post-state; the two real
  steps and the target-swapped counterfactual return `some`, while freezing
  the first field makes the repeated clamp diagonal and returns `none`;
- the nonzero bridge readout survives both writes and the final positive
  support is the connected four-site path.  Deleting the bridge removes every
  support edge across the explicit `{0,1} | {2,3}` cut.  Its certified role is
  protected memory and connectivity, not generation of either endpoint drift.

The physical companion uses the squared mismatch between the target-derived
alignment and each actual bond cosine as an explicit loss penalty in the
frozen-field energy.  The first supported move is evaluated under
`initialCoupling`; the second is evaluated under the CLR-derived first field.
Both strictly descend their own target-nudged energy, obey detailed balance,
and have exact positive sparse thermal rates

`16 * exp(8 - 5*sqrt(2)) / pi^2` and
`16 * exp(2 - sqrt(2)) / pi^2`.

Their product is only a staged positive-rate receipt.  It is not a probability
or cylinder of one adaptive phase/coupling CTMC.  A load-bearing honesty theorem
also shows that the first field write changes the selector but not the numerical
rate of the selected second edge: the changed left-bond energy contributes the
same offset at both endpoints of that right-edge move.  The first write is
causal for address selection, not for that local rate value.  The second move
is uphill for bare Kuramoto energy and becomes descending only after the target
penalty; its reverse remains thermally supported, so detailed balance still
does not choose the learning orientation.

The ablation surface now includes the frozen-first-write selector failure, two
lawful target-swapped stages with distinct final phase and field, one-alignment
target blindness, a mismatched CLR radius, bridge deletion, the bare-energy
second edge, and positive reverse support.  These are theorem-level cuts in the
construction rather than names attached to a successful after-state.

This explicit point materially advances `RSCH-3682144572b6bcbaf7f6`, but does
not close the full queued record.  The target-to-phase map is an exogenous hard
controller accepted on a proved fixed-anchor domain; no relaxation theorem
derives the clamp from target data, no runtime constructs the table or selector,
and no joint adaptive Markov process evolves phase and coupling.  There is no
field-work/common-ceiling capital ledger across the changing coupling fields,
no size-parametric or non-path topology family, and no theorem for arbitrary
continuous targets or more than these two orthogonal writes.  Those larger
formal and runtime obligations remain on the existing P0 intake rather than
being silently relabelled as consequences of this witness.

### 45.1 Phase-38 fail-closed opaque audit

Phase 38 now has a machine-enforced audit specific to its two new modules.  The
canonical manifest
`target_causal_two_step_opaque_audit.json`, the standard-library validator
`opaque_definition_audit.py`, and `Tools/OpaqueDefinitionAudit.lean` bind 232
source-authored declarations into 14 semantic cards.  Two hundred twenty-one
compiler-generated declarations are exempt only by exact name and checked
presence; there is no suffix or wildcard escape.  Twenty-two source,
dependency, tool, allowlist, Lake-manifest, and toolchain files are
content-bound.  The bound dependency owners include `CLR.lean`,
`OnlineAddressedLearning.lean`, and `RetentionPlasticity.lean`; declarations
from those files occur directly in the audited external dependency arrays.
This is direct scientific definition closure, not a claim that every source
used only inside proof terms is bound; proof-helper-only imports such as
`EntropySpectrum.lean`, `ProjectedAscent.lean`, and `Meta.lean` remain outside
the Phase-38 custody threat model.
The ordinary seal command rebuilds the exact physics target, generates its own
semantic report in a private temporary directory, verifies that the two local
compiled modules do not change during the probe, and checks every authored
theorem against the axiom allowlist.  Caller-supplied reports can be validated
for testing but can never return a certification result.

The audit result was not null.  It changed both implementation and audit
language.  Before the seal, the blind pass removed a parallel target-alignment
lookup, made selection use the same reciprocal represented error as the
addressed update, rejected unsupported diagonal phase proposals before they
could write the field, and corrected the target-swapped second-leg comparison.
It also exposed one private proof helper, which was made public and audited.
During manifest review it caught three further category errors: the guarded
executor had been mislabeled as a runtime receipt; derived Bessel calibration,
cue geometry, and carrier packaging had been grouped with primitive data; and
the card order placed phase action before the selector that supplies its
address.  The corrected graph is

`primitive/bridge -> selector -> phase action -> CLR field -> guard -> executor`.

There are zero `runtime_receipt` and zero `selection_premise` declarations in
this Phase-38 manifest.  `AnchorsFixed` is a guard predicate, and
`lawfulTargetCausalStep` is a mathematical guarded executor.  The automatically
discovered hostile test suite checks committed source fingerprints, declaration
coverage, and the load-bearing role/order assignments on routine CI; the
fresh-build semantic command is the more expensive seal/review gate.

This does not retroactively machine-certify the older `D_001`--`D_011` manual
inventory or the whole historical theorem chain.  Migrating those earlier
cards into the same fail-closed regime remains separate audit hardening.  The
Phase-38 seal therefore supports exactly the new target-causal modules and
their content-bound dependencies, not a blanket semantic endorsement of every
older definition.

## 46. Phase-39 nonorthogonal CLR interference witness

`NonorthogonalAddressedLearning.lean`,
`MaskedCLRCouplingFieldDynamics.lean`,
`NonorthogonalCLRCouplingLearningWitness.lean`, and
`NonorthogonalCLRCouplingLearningPhysics.lean` close the nonorthogonal
composition/interference submilestone of `RSCH-3682144572b6bcbaf7f6`.  The
carrier is a reciprocal four-site ring with a nonplastic comparison chord.
Its two plastic masks are the adjacent bond pairs `01+12` and `12+23`: both
have squared norm `4`, their exact inner product is `2`, and the reciprocal
`30` bond is a disjoint protected readout.

The same current-field residual selector chooses the left mask first.  Its
observed phase action feeds an actual composition of two scalar reciprocal CLR
writes, not a stored post-field or an addressed-update premise.  The write on
their shared `12` coordinate creates the exact collateral residual that makes
the same selector choose the right mask next.  A second supported phase action
and a second actual masked CLR composition then construct the final field.
Lean proves both full coupling-vector equalities to the corresponding
addressed updates, strict contraction of each selected error, survival of the
first task under bounded collateral, strict decrease of aggregate task loss,
preservation of the `30` readout, and symmetric nonnegative connected final
support.

The interference is load-bearing in theorem-level controls.  Deleting only
the shared CLR write still gives a field derived from scalar CLR, but it removes
the collateral, leaves the selector on the left, and makes the repeated phase
proposal fail closed.  Replacing the mask by a norm-matched orthogonal
two-bond CLR control preserves its self-contraction but produces no collateral
and no address switch.  Further ablations show that swapping the target table
changes the first address, omitting the shared decoder coordinate hides the
interference, freezing the first field rejects the second proposal, and the
zero-error and zero-gain controls do not obtain contraction for free.

The physical companion evaluates the two accepted phase moves under two
separately frozen reversible laws.  With the fixed engineered mismatch penalty
of strength `16`, both target-nudged energies strictly descend and the exact
positive rates are

`4 * exp(12) / pi^2` and `4 * exp(1) / pi^2`.

Under the initial field the same second phase edge instead has rate
`4 * exp(3/2) / pi^2`, so the first CLR field genuinely changes the second
local rate.  The second bare Kuramoto move is uphill, both laws satisfy detailed
balance, and the reverse edge remains supported.  Their positive product is
only a staged two-law receipt, not a cylinder probability for one adaptive
phase/coupling process.

One apparent order claim is deliberately split.  The two decoded fixed
addressed operators have a certified nonzero algebraic order defect.  The
separately forced reverse *physical CLR* phase schedule nevertheless reaches
the same final coupling field.  The witness therefore establishes real
overlap, collateral, selector switching, and two-step task interaction; it does
not establish noncommuting CLR dynamics.

The remaining boundary is sharp.  `rightGain = 4 * rightDrop / 11` is a
mask-specific empirical CLR/error calibration, not one common primitive gain.
The hard phase action and target-conditioned mismatch energy remain exogenous
bridges.  There is still no joint adaptive CTMC, runtime construction,
size-parametric or arbitrary-topology family, continuous-target theorem,
field-work/common-ceiling capital ledger, or process-limit closure.  Thus this
phase materially advances but does not close `RSCH-3682144572b6bcbaf7f6`; the
joint process law, larger family, and runtime records remain on the existing
intake queue.

### 46.1 Phase-39 fail-closed opaque audit

The canonical schema-v2 manifest
`nonorthogonal_clr_interference_opaque_audit.json` classifies all 256
source-authored declarations in the four Phase-39 modules into 16 opaque
cards.  It admits 178 compiler products only through sorted exact-name
exemptions whose presence and generated status are checked.  Twenty-seven
source, dependency, audit, test, allowlist, Lake, and toolchain files are
content-bound.  The ordinary certification builds only the declared fresh
physics root, inventories its four reachable scoped modules, and binds each
local compiled object before and after the probe.  The three headline theorem
axiom sets are exactly `Classical.choice`, `Quot.sound`, and `propext`.

The dependency fence makes the causal reading fail closed.  Primitive task
data, `targetReadout`, `leftGain`, and `nudgeStrength` are forbidden from
post-states, CLR outputs, physical outputs, and conclusions.  The prospective
selector is forbidden from destinations, post-fields, and contraction
theorems.  `proposedStep`, `firstState`, and `secondState` must depend on the
actual selected masked CLR path and are forbidden from
`addressedDeltaUpdate`, comparison fixtures, and `rightGain`.  `lawfulStep`
must depend on the proposal and cyclic-neighbour support.  `rightGain` may use
`rightDrop` but is barred from causal fields and physics.  The physical energy,
rates, and staged product must consume their actual frozen pre-fields and are
forbidden from conclusion theorems and comparison fixtures.  The exact
required/forbidden arrays validate with no missing requirement or forbidden
reachability.

The fresh certification passed with these compiled receipts:

- masked CLR field, 19,384 bytes,
  `d2bbdea4ff9d5ece561a7a5f2e63f999db2f4638b7fcbfa13a63cd7da011edcd`;
- nonorthogonal addressed learning, 189,360 bytes,
  `b7f0f69c907025d36ca4309b0c53f668a9d8835fa18225f62633789352b6fab3`;
- physical companion, 683,824 bytes,
  `1eb2584730e9e20b5fdd2e55a885498ad3c3d89969842b95ba63a73c1c47738f`;
- witness, 3,642,320 bytes,
  `de50fa6710307abda0a11f1c9516b39bd42bb8f7b1b295f2ae167d097f2cb53b`.

The same schema/tool-v2 machinery re-certified Phase 38 at 14 cards and 232
source-authored declarations.  Its exact generated exemption census increased
from 93 to 221 because the environment-wide scanner now sees constructors,
projections, proof obligations, and simplifier auxiliaries that the earlier
seal did not name.  Certification failed closed twice during that migration
and passed only after the 128 newly visible compiler products were enumerated.
Its final object receipts are 839,568-byte physics
`be55e93e83a5ebcdc4c797a1ea3ac93f76a5470e2e87a17363389d19321ac5be`
and 2,319,440-byte witness
`3b62687e1dd12d34e6a092166f6766023f5604bc9a0478c5fe166bb98d29924b`.

## 47. Phase-40 eight-site three-star CLR chain

`ThreeBondStarCLRCouplingFieldDynamics.lean` and
`EightSiteThreeStarCLRWitness.lean` extend the Phase-39 overlap mechanism to
one non-inert eight-site construction.  The positive support is the connected
seven-edge tree `01, 12, 13, 34, 35, 56, 57`.  Its three consecutive
three-bond stars are `01+12+13`, `13+34+35`, and `35+56+57`: each has squared
norm `6`, adjacent masks overlap by `2`, and the first and last masks are
orthogonal.  The union of the masks is exactly the support tree, every site is
incident to a plastic edge, and every support edge undergoes an actual nonzero
CLR displacement.  This is therefore not a padded embedding of the four-site
witness.

One prospectively fixed gain `1/8` decodes all three actual fields.  The target
table and unique-hot threshold `7*d` are declared before the source field,
selector, phase actions, and post-states, but they are hand co-calibrated to
the CLR-derived scalars `b` and `d`.  The same current-field represented
residual selects the chain `first -> middle -> last -> none`.  Each address
fixes one dyadic phase nudge and then calls a threefold composition of the
scalar reciprocal CLR Euler operator.  The resulting represented errors are

`d*(8,-6,6) -> d*(2,-8,6) -> d*(4,-2,8) -> d*(4,-4,2)`,

and aggregate squared loss is

`136*d^2 -> 104*d^2 -> 84*d^2 -> 36*d^2`.

All three represented addressed-update equalities, every selected strict
contraction, all three per-step loss descents, terminal retention of all tasks,
support equality and connectivity, nonnegativity, and preservation of a
nonzero active-bond protected readout are theorem conclusions.  The no-skip
receipt is also explicit: the first write leaves the last residual unchanged,
while the middle write strictly activates the last address.

The ablations cut actual actuators rather than substituting arbitrary failed
matrices.  Deleting connector `13` from the first three-bond write keeps the
same genuine source, observed phase, CLR constants, targets, gain, and
threshold; it still contracts the selected task, has exactly zero middle-task
collateral, and halts routing.  Deleting connector `35` from the genuine
second source similarly has zero last-task collateral and halts the final
route.  Deleting private bond `34` preserves the route to the last mask and a
lawful third write but destroys strict retention of the middle task.  The
connector controls are intentionally not norm-matched, and connector-write
deletion is not physical deletion of the underlying support bond.  Those
limits are part of the claim, not hidden in a footnote.

This closes an explicit `n=8` continuation only.  It does not prove the
size-parametric `n=2m+2` three-star-chain family, sufficiency at arbitrary size,
arbitrary targets or topology, a target-derived phase relaxation, a joint
adaptive phase/coupling CTMC, thermodynamic preference for the selected
orientation, or runtime construction.  The generic family, joint process law,
and prospective runtime transaction remain distinct open records on the P0
intake queue.  They must not be inferred from the finite operator-split trace.

### 47.1 Phase-40 fail-closed opaque audit

The canonical schema-v2 manifest
`eight_site_three_star_clr_opaque_audit.json` classifies all 238
source-authored declarations in the two Phase-40 modules into 12 opaque cards:
70 non-theorems and 168 theorems.  The compiled census admits 177 generated
declarations only by sorted exact name, all in the witness module; the
three-bond helper has no exemptions.  Twenty-one source files are content
bound: the seven common checker/probe/test/allowlist/Lake/toolchain custody
files plus fourteen declared load-bearing science and roadmap files.  Both
roadmap surfaces are bound, so a later strengthening or weakening of this
claim invalidates the seal.

The blind classification is intentionally sharper than the source headings.
`commonGain` and the scalar source level `a` are primitive.  `rho`, `b`, `d`,
`cycleRadius`, cue geometry, `initialCoupling`, the active protected cue, and
initial-state packaging are derived; in particular, the initial field cannot
be called primitive because it embeds `b`.  `targetReadout` and `hotThreshold`
are empirical calibration bridges, not arbitrary-task or generic-selection
theorems.  The current-field rule is the prospective selector, `phaseNudge` is
an exogenous derived action, the three states are CLR-derived fields, and
`lawfulStep` is a guarded mathematical executor.  Closed main matrices and the
independent tree predicate are comparison fixtures; actual connector/private
cuts are ablation fixtures.  There are zero `runtime_receipt` and zero
`selection_premise` inhabitants.

The dependency fence fixes the causal direction.  Primitive gain, derived
decrement, targets, and threshold cannot read selectors, phase actions, CLR
outputs, post-states, closed matrices, controls, addressed updates, or theorem
conclusions.  `maskResidual` must consume the target table, mask cue,
`addressedTargetError`, and `couplingVec`.  The selector cannot see phase or
field destinations.  The phase action must use only the selected mask and
fixed phase carrier and is forbidden from targets, residuals, and CLR writes.
`proposedStep` must traverse `selectHot -> phaseNudge -> writeSelected`; the
three iterates must consume their genuine predecessors and may not use
`commonGain`, `addressedDeltaUpdate`, comparison matrices, or ablations.
`lawfulStep` must consume the proposal and cyclic-neighbour predicate but is
barred from named receipts.  Each actual deletion field must consume the
scalar adjacent-pair CLR operator, exact genuine source, and observed phase,
while its closed matrix is reciprocally barred from constructing it.  The
capstone must depend on the exact main and ablation theorem bundle.

The direct scientific definition custody includes the owners of `R0`,
`clrDrift`, the coupling carrier and reciprocal actuator, finite phase vector
and dyadic move relation, adjacent and three-star actuators, represented target
error and update transport, and coupling/readout maps.  This continues the
existing direct-definition threat model rather than silently claiming import
closure.  `EntropySpectrum.lean`, which owns the proof helper `I1_pos`, remains
outside that model; binding the explicitly imported `BesselTuran.lean` would
not bind that actual owner and is therefore not used as a decorative receipt.

The all-theorem axiom audit found only `Classical.choice`, `Quot.sound`, and
`propext`; the headline guarantee uses exactly all three.  The rebuilt local
objects used for the final seal are:

- `ThreeBondStarCLRCouplingFieldDynamics.olean`: 19,816 bytes,
  `aa1ce6bf33b6bfb6c8a99c882cafa23fc72302f07f83b572cd560d22fa7acc21`;
- `EightSiteThreeStarCLRWitness.olean`: 16,056,848 bytes,
  `4d110b91dfc2e471de2dd68dc6fcb20408bedcf29817fd5df9e36ec60fff1bdd`.

The source census itself caught one anonymous decidability instance.  The
science was not changed semantically: the instance was given the public name
`instDecidableIsHot` so that it could be classified and axiom-audited instead
of weakening the parser.  The role pass then corrected two governance errors:
the derived-`b` initial field had been grouped with primitives, and the
independent reference-tree predicate had been grouped with observed support.
Because the dedicated Phase-40 role test is shared custody, Phase 38 and Phase
39 must re-certify under their ordinary CLI commands before this tranche can
be reviewed for main.

## 48. Phase-41 stopped joint phase/CLR history lift

`TwoActualJumpAdaptiveProcess.lean` and
`TargetCausalTwoStepCLRJointProcess.lean` replace the former product of two
separately frozen continuous-time rates with one finite normalized Markov row
law.  The carrier keeps the current phase beside a raw `root | one | two`
event record and recursively decodes the real coupling field by replaying one
total CLR actuator.  Constructors are deliberately total and carry no
intrinsic acceptance proof.  Only records produced by the branch-ordered
`advance` operation acquire the selected, admissible, nonself interpretation.

Every controlled action has a PMF row.  At a preterminal state, the phase row
is computed from the target-nudged reversible rates at the coupling decoded
from the pre-history, using the deterministic clock “sum of every escape rate
plus one.”  The phase outcome is then mapped through `advance`.  A
uniformization self-loop is discarded before the write gate; an off-policy or
inadmissible nonself outcome moves phase without consuming history or changing
the decoded coupling; only a selected and admissible nonself outcome records
the event and applies CLR.  Every two-record history is an absorbing point
mass for every action, including malformed raw inhabitants.

The Phase-38 specialization makes the missing orientation explicit.  Its
policy reads only decoded pre-history, its admissibility predicate demands
equality with the existing fail-closed target-causal executor, and its total
actuator is the existing reciprocal CLR Euler write.  The packaged
`phase38Law` is therefore a selection premise: the thermal phase kernel
supplies lawful possibilities and probabilities, while the target-specific
controller decides which nonself event becomes a coupling write.  Detailed
balance is not being smuggled into the learning orientation.

The desired raw history is proved, rather than defined, to be the two accepted
advances and to decode exactly to the existing initial, first, and second
adaptive states.  Its probability is evaluated in a genuine monadic two-step
PMF.  The exact theorem contains both uniformization denominators, and the
resulting path mass is strictly positive.  This is not the earlier raw product
of continuous-time rates.

The controls are part of the same total law.  Forward and reverse off-policy
phase moves have positive normalized mass but retain the first coupling.  The
policy-selected reverse move also has positive thermal mass, yet the oriented
executor rejects it and `advance` leaves it phase-only.  The frozen-write
ablation rejects every action and destination and preserves root history and
initial coupling for every outcome.  The self-loop and terminal receipts are
quantified at the controlled-row level rather than only for the selected
policy row.

This closes one finite, homogeneous, two-actual-write, stopped process law for
the Phase-38 task.  It does not assert a reversible adaptive kernel, joint
detailed balance, a continuous-time adaptive generator, an unbounded or
all-time changing field, a process limit, the size-parametric topology family,
arbitrary targets, or runtime construction.  Those ceilings are written into
both module scope strings and must survive any later audit under opaque names.

### 48.1 Phase-41 fail-closed opaque audit

The canonical schema-v2 manifest
`target_causal_two_step_clr_joint_process_opaque_audit.json` classifies all 124
source-authored declarations in the two modules into 16 cards: 39
non-theorems and 85 theorems.  The generic raw carrier/law schemas are
primitive interfaces, while endpoint enumeration, history replay, frozen
phase kernel, rows, path PMF, adaptive embedding, CLR actuator, policy,
admissibility, desired histories, reverse probes, and frozen control are
separate cards.  `phase38Law` is the sole `selection_premise`; there are zero
`runtime_receipt` declarations.  All authored theorems occupy one conclusion
card, and the scope strings and node metadata remain documentary data.

This tranche forced two audit-tool repairs instead of weakening the science
census.  The source inventory now tracks nested namespace, section, and mutual
stacks, so the declarations under `History` cannot be flattened into false
module-level names.  It also rejects mismatched or unterminated stacks,
scope-escaped declarations, dotted declaration heads, and unsupported access
forms.  The Lean probe now recognizes Mathlib's exact `deriving Fintype`
instance and `proxyType`/`proxyTypeEquiv` compiler products, while still
requiring every generated declaration to be present by exact name in the
manifest.  The resulting compiled auxiliary census is 163 declarations: 49
in the Phase-38 specialization and 114 in the generic module.

The anti-tautology fence fixes the direction of construction.  The physical
phase kernel must consume the decoded pre-coupling and strict finite-exit
clock and is forbidden from the post-event executor.  `controlledRow` must be
the mapped full phase PMF, so off-policy mass cannot be silently dropped.
`advance` must expose its terminal/self/actual/off-policy/inadmissible branches.
The prospective policy must consume the decoded pre-history and is barred from
the destination and executor result.  The admissibility predicate must consume
the actual CLR outcome and existing lawful executor.  The packaged law must
consume the explicit policy, guard, actuator, initial coupling, and physical
rate family.  The desired path must consume the normalized two-step PMF and is
forbidden from the old staged rate product and `addressedDeltaUpdate`.

The compact guarantee is required to consume normalized-row, actual-advance,
self-loop, every-action terminal, exact/positive path-mass, positive
off-policy/reverse, reverse-rejection, phase-only, and universal frozen-control
theorems.  A dedicated hostile test locks those dependencies, the 124-row
census, the 85-theorem count, direct-definition owner custody, raw-history
wording, sole selection premise, and absent runtime receipt.  Existing report
injection, omitted-declaration, omitted-binding, and caller-supplied-report
attacks remain fail-closed in the shared test suite.

The direct scientific definition threat model binds the owners of the sparse
rate and kernel carriers, uniformization clock, coupling field and reciprocal
CLR actuator, finite phase support, Phase-38 target/controller/executor, and
both audited modules.  The broader Phase-38 custody set and both audit roadmap
surfaces are also content-bound.  Because the namespace scanner, Lean probe,
shared hostile test, and roadmap bindings changed, the Phase-38, Phase-39, and
Phase-40 manifests must all pass fresh ordinary CLI re-certification before
the joint-process seal is reviewable.
## 49. Phase-42 size-parametric degree-three star-chain CLR family

`DegreeThreeStarChain.lean` and
`SizeParametricStarChainCLRWitness.lean` replace the isolated Phase-40 point
with one exact family.  For every positive task count `m`, the physical carrier
has `2*m+2` sites, `m+1` spine connectors, `m` private spokes, and `m`
three-bond masks.  The positive support is a connected tree with exactly
`2*m+1` edges.  Every task center has degree three, adjacent masks have inner
product `2`, nonadjacent masks are orthogonal, and each mask has squared norm
`6`.  This is a growing carrier, not the eight-site matrices embedded beside
unused coordinates: every site of the actual initial coupling touches a
strictly positive physical bond.  Literal `n=4`, `n=8`, and `n=100`
specializations pin the cardinality arithmetic; the `n=100` member has 49
tasks, 99 support edges, tree support, and no inert initial site.

The target table, threshold `7*d`, parity-indexed phase clamp, and common gain
`1/8` are fixed before the executor runs.  The first three are honestly
co-calibrated to the Bessel-derived scalars `b` and `d`; the phase clamp is an
exogenous controller rather than a target-derived relaxation law.  At each
step, `selectUniqueHot` reads the absolute addressed error of every mask from
the current field and returns an address only when exactly one task exceeds
the threshold.  `actualField` then sends that selected address and the genuine
current field through `selectedTaskCLREuler`, which is an actual sequential
composition of three scalar reciprocal CLR writes.  The separately declared
closed schedule is comparison data.  Equality of the actual recursion and the
schedule is proved by induction; it is not used as the executor.

The residual profile is exact.  At stage `t`, tasks strictly before the most
recent one have magnitude `4*d`, the most recently completed task has
magnitude `2*d`, the current task has magnitude `8*d`, and untouched future
tasks have magnitude `6*d`.  Consequently the same unique-hot rule selects
`0,1,...,m-1` and then returns `none`.  Each selected error contracts from
`8*d` to `2*d`; each write raises the successor from `6*d` to `8*d`; and every
task remains strictly better at termination than at the initial field.  Only
after the genuine CLR displacement is constructed does Lean decode it as the
represented addressed update with the common gain `1/8`.  That gain never
drives the scalar CLR actuator.

The unnormalised aggregate represented squared-error ledger is

`L(0) = (36*m+28)*d^2`,

`L(t) = (36*m+16-20*t)*d^2` for `0<t<m`, and

`L(m) = (16*m-12)*d^2`.

Thus the exact total decrease is `(20*m+40)*d^2`.  The `n=8` specialization
recovers the earlier `136 -> 104 -> 84 -> 36` trace, while `n=100` gives
`1792*d^2 -> 772*d^2`, a drop of `1020*d^2`.

Two literal actuator cuts separate routing from retention.  Omitting the
selected star's forward connector while retaining the full three-bond readout
cue leaves no hot task, so the same fail-closed selector halts.  Omitting its
private spoke retains both propagation connectors and still makes the next
task uniquely hot; the next genuine full CLR write then restores the previous
interior task's error magnitude to its initial `6*d`.  These are actual
two-bond CLR branches fed by the genuine pre-field and phase clamp, not
arbitrary matrices chosen to fail.  They are literal deletion controls, not
norm-matched controls.

The boundary remains sharp.  This family proves one path-like degree-three
topology and one co-calibrated two-colour task table.  It does not prove
arbitrary topology or targets, derive the phase clamp from relaxation, choose
the learning direction thermodynamically, construct a joint adaptive CTMC,
take a process or thermodynamic limit, or furnish a runtime receipt.  Those
claims remain separate from the finite operator-split family.

### 49.1 Phase-42 fail-closed opaque audit

The canonical schema-v2 manifest
`size_parametric_star_chain_clr_opaque_audit.json` classifies all 219
source-authored declarations into 11 cards: 52 non-theorems and 167 theorems.
The exact compiler-generated auxiliary census contains 120 declarations, and
18 content bindings cover the audited source, its direct scientific definition
owners, both roadmap surfaces, the independent Lean probe, the validator, the
hostile test, the axiom allowlist, and the Lake configuration.

The dependency fence requires `actualField` to consume the prospective
current-field selector and genuine selected three-bond CLR composition.  It
forbids the closed schedule, common represented gain, ablation fields, and
`addressedDeltaUpdate` from that executor.  The scalar CLR composition itself
must consume the phase clamp and existing three-bond CLR operator and is barred
from the target, residual, schedule, selector, common gain, and represented
update formula.  The actual total-drop theorem is required to consume the
actual recursion and both endpoint ledgers; the `n=100` anti-padding theorem is
required to consume the generic every-site-active result.

A dedicated hostile role test locks the 11-card partition, the 219-row source
census, theorem count, direct-definition custody, causal stages, critical
required/forbidden fences, 120 exact exemptions, and the absence of both
`selection_premise` and `runtime_receipt`.  Because that test and both shared
roadmap surfaces are content-bound, every older opaque manifest must be
rebound and pass its ordinary fresh-build CLI audit under the same final bytes
before the Phase-42 seal is reviewable.
