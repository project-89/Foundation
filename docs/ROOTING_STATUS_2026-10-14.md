# Rooting status — 2026-10-14

**Question (Michael, 2026-10-14):** does everything derive from our first primitives, with imports explicitly
flagged? **Decision taken:** spine as DEFINITIONS plus flags. No new Lean axioms. The spine laws are definitions
in `Foundation/Rung0_Substrate/Spine.lean`. Every node carries a `root` flag. External inputs are `imports` flags.
That a physical substrate obeys the spine laws is an empirical claim, stated as such in the Spine header.

## What "rooted" means

`Primitives.lean` defines the carriers: an `Oscillator` (a phase on S¹ and an amplitude a ≥ 0) and a `Coupling`
K ≥ 0. `Spine.lean` states the laws over them as definitions:

| law | meaning |
|---|---|
| A_H `energy` | coupling energy |
| A_φ `phaseDrift` | phase flow, in gradient form |
| A_φ `canonPhaseFlow` | phase flow as the canon writes it: `ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i) + d_i`, with K possibly non-symmetric |
| A_K `clr` | plastic coupling |
| A_a `ampDrift`, plus the original form `originalAmpDrift` | amplitude law |
| A_bound `withinCapacity` | capacity bound |

Most of the tree proves things about its own representations: real phase vectors, real coupling matrices, bond
graphs, unit amplitudes. A **rooting lemma** proves that such a representation EQUALS a spine object
specialized. Once an object is rooted, a theorem about it is a theorem about the spine.

## The flags (`Foundation.Meta.Root`), all 637 nodes

| flag | nodes | meaning |
|---|---:|---|
| `spine` | 16 | states a spine law over the Primitives, or is a rooting lemma |
| `rooted` | 96 | the statement is about an object a rooting lemma identifies with a spine object |
| `controller` | 62 | digital-controller mechanism: gate, statistical test, transaction, receipt ledger, instrument, runtime |
| `mathematics` | 207 | the statement is pure mathematics. Either it names no Foundation object, or only mathematical ones (Bessel, Gibbs averages, Markov chains, clocks, Pauli matrices). Its physical reading is in its title. |
| `scaffold` | 39 | learning or memory stated over a digital representation (linear addressed banks, protected innovation, association tables) that the substrate vision intends to replace. Rooting is OWED. |
| `unrooted` | 217 | substrate or higher-rung physics stated over its own representation, with no rooting lemma yet. Rooting is OWED (worklist below). |
| `unflagged` | 0 | — |

`imports` is set on 28 nodes:
- 21 take an external receipt or certificate as a premise. A Lean premise audit (`forallTelescope`) found them: the
  premise is a Foundation inductive type named `*Receipt`, `*Certificate`, `*Calibrat*`, `*Ledger` or `*Telemetry`.
  Examples:
  - the Kramers barrier-to-rate receipt in `EvidenceGatedRevision.barrier_gate_correspondence`;
  - the Langevin estimator budgets;
  - the attention-Jacobian receipt;
  - the device calibrations.
- The rest carry SCOPE notes on the spine theorems.

**Frozen modules.** Four Lean modules are frozen artifacts: a work packet records their SHA-256 and byte count.
- `EngineRuntimeBridge.lean` (FND-LEAN-MIND-BRIDGES, verified);
- `CycleWinding.lean` and `CycleBarrier.lean` (LM-N2-C9-THEORY);
- `FluidPacket.lean` (PHY-FLUID-MIGRATION).

Their bytes are unchanged. Their 23 nodes take their flags from `Foundation/FrozenRootFlags.lean`, and `gen_views` reads
that table. The gate rejects a table entry for a node that is also flagged in-file, and an entry that names no node.

## The gate (`Tools/GenViews.lean`, `lake exe gen_views`)

CI fails on either of these:
- an unflagged node;
- a node flagged `spine` or `rooted` whose STATEMENT does not reach, through Foundation definitions, one of the
  spine-rooted objects below.

The check is mechanical. It catches a wrong `rooted` claim. It does not certify that a `controller` or
`mathematics` flag is the best one.

Spine-rooted objects, each with the rooting lemma behind it:

| object | rooting lemma |
|---|---|
| `Oscillator`, `Coupling` | the Primitives |
| `Spine.energy / phaseDrift / canonPhaseFlow / clr / ampDrift / originalAmpDrift / withinCapacity` | the spine laws |
| `kuramotoEnergy` | `Spine.energy_unit_eq_kuramoto` |
| `kuramotoGrad` | `Spine.phaseDrift_unit_eq_neg_kuramotoGrad` |
| `directPhaseComponent` (and `directNonreciprocalFlow`, built from it) | `Spine.canonPhaseFlow_unit_eq_direct` |
| `clrDrift` | `Spine.clr_eq_clrDrift` |
| `vonMisesPotential` | `Spine.clr_is_gradient` |
| `JointCoherenceAscent.energy` | `SpineCoherenceAscent.energy_unit_eq_bondEnergy` |
| `JointCoherenceAscent.phaseGrad` | `SpineCoherenceAscent.phaseDrift_unit_eq_neg_phaseGrad` |
| `JointCoherenceAscent.freeCapital` | `SpineCoherenceAscent.freeCapital_eq_spine` |
| `SpineFamiliarity.registerEnergy` | `SpineFamiliarity.star_energy_eq_register` |
| `SpineEP.gridUtility` | `SpineEP.gridUtility_eq_neg_energy` |
| `zeemanEnergy` | `SpineDrive.energy_clamp_eq_driven` |
| `zeemanGrad` | `SpineDrive.phaseDrift_clamp_free` |
| `localSpawnEnergy` | `SpineFamiliarity.localSpawnEnergy_eq_star` |

Caveat. Objects that accept real couplings (for example `kuramotoEnergy K` with K of any sign) are rooted only on
the K ≥ 0 domain. Since `Coupling` is NNReal, the lemma specializes through `Kr`.

## New spine theorems (this pass)

- **`SpineCoherenceAscent.coherence_ascent_on_spine`**: the program's coherence-ascent law, stated in spine laws
  only.
  - If phases follow spine A_φ and the positive couplings follow spine A_K on a bond graph, at unit amplitude, then
    the free capital `−A_H − Σ_e U(k_e)` never decreases.
  - Supporting lemmas: `energy_unit_eq_bondEnergy`, `phaseDrift_unit_eq_neg_phaseGrad`, `freeCapital_eq_spine`.
- **`Spine.canonPhaseFlow`**: A_φ exactly as the canon writes it.
  - `canonPhaseFlow_unit_eq_direct`: at unit amplitude it IS the directed field `directPhaseComponent`. The
    nonreciprocal flow is therefore part of the spine law, not an extension.
  - `canonPhaseFlow_symm_eq_half_phaseDrift`: for symmetric K it is half the gradient flow. This is the factor-2
    convention, now a theorem.
- **`SpineDrive.energy_clamp_eq_driven`** and **`phaseDrift_clamp_free`**: the input clamp is coupling to a HELD
  oscillator.
  - On free sites plus held reference sites, spine A_H and A_φ of one coupling are exactly the driven energy and
    the driven flow (Kuramoto + Zeeman).
  - The nursery's sensory clamps therefore need no law beyond the spine.
- **`SpineFamiliarity.familiarity_is_min_energy`**: the organism's match statistic is minus the ground-state
  coupling energy of a register.
  - Supporting lemma: `star_energy_eq_register`.
  - `localSpawnEnergy_eq_star`: the growth module's spawn energy is the same star energy. Spawning a node and
    reading a register are one problem.
- **`SpineEP.ep_on_spine_grid`**: finite-temperature EP holds for the Gibbs ensemble of spine A_H on a finite phase
  grid.

## Worklist: the 217 `unrooted` nodes, by what the spine is missing

A node can appear in more than one family. "Rootable now" means the spine already has the law and only a rooting
lemma is missing. "Decision owed" means the spine itself lacks the law. Adding it is a canon decision for Michael,
not a proof task.

| family | nodes | status | main files |
|---|---:|---|---|
| A_H/A_φ representations | 6 | **rootable now**: restate over `unitState` / `bondCoupling` (the `SpineCoherenceAscent` template) | WeightedDirectedQuotient 3, KuramotoTopologyTransport 2, NPDGeometricCoarsening 1 |
| A_K / CLR learning witnesses | 30 | **rootable now**: their couplings are Couplings; restate each write as `Spine.clr` | SubstrateHybridLearningRegistry 13, TargetCausal* 4, SizeParametricStarChain* 6, Explicit*/Nonorthogonal* 4, CLRCouplingFieldDynamics 1 |
| NOISE | 49 | **decision owed**: spine A_φ omits ξ_i. Canon §3 has ω_i + d_i + ξ_i. Needs a spine noise law (Langevin or a finite-grid Markov law). | TorusHaarGibbsLimit 4, ThermalJointCoherenceAscent 3, Finite/SparseNoisyOscillatorThermodynamics 6, Finite/SparseOscillatorFluctuationTheorem 6, FinitePhaseGridGeneratorConsistency 3, Dyadic* bindings, Oscillator* process limits |
| DIRECTED | 41 | **rootable now**: canon A_φ includes the directed part (`Spine.canonPhaseFlow`; `canonPhaseFlow_unit_eq_direct` roots `directPhaseComponent`). Each module's own directed objects still need a rooting lemma. | NestedFoldComplexity 9, CurrentMemorySeparation 6, NestedDepth 5, NPDGeometricCoarsening 4, FoldCurrentIntegrity 3, TransitiveTriadResidualAlgebra 3, WeightedDirectedQuotient 3 |
| NON-ABELIAN | 44 | **decision owed**: the Primitives are U(1). The SU(2)/Lohe sector descends from `MotherPrimitive`, a second primitive. | NetworkComposition 12, BridgeLohe 7, GeneralizedDirectedLoheField 5, BridgeSU2 4, AttentionResidualJacobianBridge 3, LoheContinuousDepthLimit 3, MotherPrimitive 3, NormalizedResidualRetraction 3 |
| CAPITAL / REALIZATION surfaces | 24 | product capital retired 2026-11-11 (DESIGN 11.242): rooting of the product family is not owed; CoherenceCapitalThermodynamics (capital-agnostic) stays rootable | CoherenceCapitalThermodynamics 4, OscillatorySystemRealization 4, Capital 3, OscillatoryStructuralCapitalGrowth 3, UniversalCoherenceProduction 3 |
| HIGHER-RUNG / continuum | 18 | rung program | CoherenceSelection 7, NelsonKosterlitz 6, VortexMarginality 3, FluidPacket 2 |
| AMPLITUDE (Stuart–Landau) | 13 | **decision owed**: see below | StuartLandauReciprocalCLR 6, StuartLandauEnergyRate 3, StuartLandauNoPotential 2, AmplitudeJointCoherenceAscent 2 |
| GAUGE TWIST | 8 | **decision owed**: spine A_H has no bond connection. Exact (pure-gauge) twists are rooted by GaugeRooting; general twists are not. | BondTwistAlgebra 3, GaugeRooting 3, BondQuadrature 2 |

### Stuart–Landau decision

The nursery organism's body is Stuart–Landau: `ż = (μ + iω − |z|²) z + Σ K z`. With ω = 0 and symmetric K, that is
the gradient flow of A_H plus a LOCAL amplitude potential `−μa²/2 + a⁴/4`, a soft A_bound. The spine's A_a is the
Fisher form `ȧ = γ(r − a)`, which SL does not obey. The SL phase flow also carries `a_j/a_i` where the spine
carries `a_k a_j`. Prior art on main: `AmplitudeJointCoherenceAscent.lean` (LMHYP-0046, unregistered theory) proves the Stuart–Landau
joint ascent and the driven capital balance for an amplitude-weighted CLR. Its own scope says that coupling law is
not canon A_K, and that the organisms do not learn by it.

Rooting the organism's body therefore needs one of:
- adopt SL's amplitude law, with A_bound as its soft saturation, as a second licensed A_a;
- show SL reduces to the spine at fixed amplitude (true at unit amplitude, with the factor-2 convention
  `K_Lean = K_runtime/2` of `EngineRuntimeBridge`).

### `scaffold` (39) and `controller` (62)

**`scaffold` (39 nodes):**
- SubstrateHybridLearningRegistry 9; ProtectedInnovationUpdate 6; AddressedBankInterference 4;
  OnlineAddressedLearning 3; RegularizedProtectedInnovation 3; SequentialAddressedLearning 3; plus singles.
- Rooting requires an oscillator implementation of addressed memory. That is the organism's register/organ
  question, not a lemma.

**`controller` (62 nodes):**
- The nursery evidence gate and statistical tests: EvidenceGatedRevision/Scaling, OrganismEvidenceGate,
  OrganismStatisticalTests.
- Transactions, receipts, instruments (ModeMap, PhaseAlignmentInstantiation), and the EP runtime and estimator
  (EngineRuntimeBridge).
- The substrate vision explicitly allows a digital controller, so these need no rooting.

### Partially rooted (39 nodes, informational)

39 nodes flagged `unrooted` or `controller` have statements that DO reach a spine-rooted object, usually
`kuramotoEnergy` inside a noisy process law or a CLR witness. Their energy is rooted; their process or write rule is
not. They become `rooted` when their family's gap closes.

## Method and limits

- **The node flags come from Lean, not grep.** For each node, the constants in its statement's TYPE were collected
  and traced through Foundation definitions to the spine-rooted objects. The script is
  `rooting_audit2.lean`, run against the full build at c85d459c.
- **Objects that do not reach the spine were classified by their defining MODULE** (math, controller, scaffold,
  or one of the gap families above). Module-level classification is coarse, so a few nodes may sit one class off.
  The gate guards only the `spine`/`rooted` direction.
- **`mathematics` is literal.** It means the statement is mathematics. It does not mean the node lacks physical
  meaning. Bessel/R0 facts, LaSalle and McBryan–Spencer are here.
