# PHY-NUCLEOGENESIS-AUDIT: dependency, overclaim, and migration report

Date: 2026-07-17

Packet: `PHY-NUCLEOGENESIS-AUDIT`

Machine ledger: `docs/PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_2026-07-17.json`

Source custody: `docs/PHY_NUCLEOGENESIS_AUDIT_INVENTORY_2026-07-17.md`

Rust manifest: `docs/PHY_NUCLEOGENESIS_REPRO_MANIFEST_2026-07-17.json`

## Adjudication

The parent corpus contains a large executable and documentary physics program. It does **not** contain a closed derivation from the two declared primitives to physical electrons, protons, neutrons, atoms, nuclei, all four forces, the Standard Model, all physical laws, nucleosynthesis, or creation from vacuum.

The most informative audit result is lower and sharper: the Rust observable used as topological charge, particle density, electric charge, mass density, and cluster input fails its identity null exactly. On every degree-four identity site it returns

\[
q_i=\frac{6\,\arctan(-1/10)}{4\pi}=-0.047588276146\ldots,
\]

so the total “charge” is extensive:

| L | sites `2L^3` | identity total |
|---:|---:|---:|
| 2 | 16 | -0.761412418 |
| 4 | 128 | -6.091299347 |
| 8 | 1024 | -48.730394773 |
| 16 | 8192 | -389.843158187 |
| 32 | 65536 | -3118.745265493 |

This follows by direct substitution into `lattice_engine/src/topology.rs:29-103`: for identity frames `tr(A)=tr(B)=tr(AB)=3`, the numerator is `-1`, the denominator is `10`, and a degree-four site has six unordered neighbor pairs. The unit test at lines 459-474 only asks that the result be finite and says it should tend to zero with L; the formula instead grows as volume. The downstream candidate threshold, `0.05`, barely clears the identity magnitude `0.047588...` per site.

This is not a philosophical objection. It is a deterministic instrument failure. Until a scale-certified replacement or correction survives a frozen identity/gauge-null suite and a planted known-degree positive, no downstream Rust M_sky, particle count, charge density, Coulomb result, gravity density, proton ratio, hydrogen/deuterium count, transmutation claim, genesis claim, or universe claim is admissible as physical evidence.

## What was actually checked

The Foundation author read the exact parent bytes behind the synthesis, registry, LT-70, LT-194 through LT-220, the six required Rust binaries, their topology/frame/gauge/gravity dependencies, dated positive and negative journals, scripts, JSON, logs, images, and the existing Foundation Lean islands. Three bounded read-only scouts independently scanned Rust/artifact reproducibility, particle/nucleogenesis provenance, and force/law/Lean gaps. Their file and numeric claims were rechecked against source/result bytes before entering this report.

The parent branch moved while the audit was open and its worktree was dirty. The inventory therefore pins each relied-on worktree SHA-256 and Git blob, records opening and closing commits/tree, and refuses to infer a historical build from current HEAD. No parent write, build, or simulation occurred.

## The “clean lattice” vehicle is not nothing

The genesis and universe vehicle contains all of the following before any candidate is named:

| supplied item | actual content |
|---|---|
| site set and connectivity | fixed periodic degree-four graph, `2L^3` sites |
| dimension/embedding | selected three-coordinate cubic cell representation |
| boundary condition | periodic boundaries and minimum-image distances |
| phase state | every phase initially zero |
| frame state | every site frame initially identity |
| gauge state | every link initially identity |
| coupling/energy | `K0=8`, `K_phi=4`, beta and Wilson beta 2, chosen actions |
| stochastic input | externally sampled BKT-feedback Gaussian noise |
| information input | seed 42 in preserved runs, RNG algorithm, schedules, thresholds |
| update laws | Kuramoto, frame/gauge Monte Carlo, phase/coupling/gauge CLR |
| cadence | selected update intervals; `--fast` changes gauge cadence |
| measurement | disputed topology formula, threshold `0.05`, proxy energies and clusterer |

The honest phrase is “texture formation in a prescribed, driven stochastic finite-lattice vehicle.” “Spontaneous” can only mean relative to a frozen vehicle and an explicit unforced/identity null. It cannot mean matter from nothing or a physical vacuum.

## Particle and nucleogenesis chain

| claimed rung | strongest surviving fact | missing or defeated bridge |
|---|---|---|
| photon | a scalar/longitudinal phase-mode continuum analogy | transverse polarizations, sourced Maxwell sector, 3+1 physical photon identity |
| electron-photon coupling | cosine expansion gives a scalar seagull term and Klein-Gordon-like propagator | the cosine excitation is C-even/neutral and has no trilinear charged vertex; Wilson charge is an added axiom |
| electron | phase winding can be planted/measured | Dirac structure, charge, spin 1/2, fermionic statistics, exact mass, Thomson limit, adversarial alternatives |
| lepton generations | final executable algebra closely matches selected mass ratios | LT-215 is falsified; representations, formula, and shared correction were chosen after target inspection; PDG masses are in code |
| Casimir mass tower | script executes | its own source calls muon/tau coincidences density-of-states artifacts and rejects a derivation |
| proton formula | target-bearing algebra reaches about 4.9 ppm | effective Casimir measurement and tetrahedral energy addition remain open; formula choice followed the miss |
| proton Rust sketch | a planted texture energy-deficit ratio is implemented | matched independent control, durable output, topology, charge, spin, statistics, baryon number, mass gap |
| neutron | an opposite winding is labeled “positron/neutron seed” | every neutron discriminator is absent |
| hydrogen | vortex plus hedgehog co-location and a local radial deficit are implemented | separate controls, Coulomb potential, bound-state spectrum, normalizable state, 13.6 eV binding |
| deuterium | total proxy can be compared with twice a single texture | neutron identity, electric neutrality, spin/isospin, 2.224 MeV binding, deuteron spectrum |
| transmutation | four prescribed centers evolve and global proxy changes | products, isotope/helium classifier, charge/baryon/lepton accounting, binding/reaction energy, spectroscopy |
| genesis | one L48 seed-42 retrospective run completed | valid charge instrument, state/build receipt, unforced null, multiseed/scale certificate, preregistration |

Co-location is not bound-state spectroscopy. A phase vortex is not a physical electron. A stable or growing coherence/topology proxy is not a proton. A planted opposite winding is not a neutron. A global proxy ratio is not a nuclear reaction.

## Failed predecessors remain alive in the ledger

1. **LT-194 cross-sector binding:** the registered route is refuted. E1 dissipated at sweep 11750; the current E2 bytes say `VORTEX_DISSIPATED`. E3 and E5 negative-lambda files also dissipate, but the script only applies the coupling when lambda is greater than zero. Those follow-ups did not test negative attraction, and filenames omit lambda so runs can overwrite one another.

2. **LT-195 gauge stabilization/confinement:** the stored G2 JSON says `SKYRMION_DISSIPATED` at sweep 600. Later prose rejects that verdict and substitutes a large `M_skyrmion`, but that quantity is a coherence-capital deficit, not a quantized pi3 charge. G4 is only `-log(mean plaquette)`; there is no area-law scaling or Creutz ratio, and the Polyakov routine is a zero placeholder.

3. **D9/LT-196--198:** both preserved L8 logs end `NO_NUCLEATION`, 3/7 gates passing. The frequency field is designed to impose circulation. Python sums unsigned local commutator density; Rust uses a different signed atan expression. The single output path omitted frame-init/profile identifiers and the current JSON was overwritten.

4. **LT-215 generation route:** explicitly `FALSIFIED`. Later LT-216 construction chose discrete representations and corrections after seeing lepton targets. The failure cannot be erased by the later close fit.

5. **K-field gravity routes:** the native K wave was massive/gapped; the first-order tensor response was reported 95.3% trapped within distance two. The Hamiltonian follow-up adds phase inertia and damping and selects a favorable inertia. These negative and added-input facts remain prerequisites, not footnotes.

6. **Lorentz bridge:** the paper proves standard covariance of an assumed continuum scalar wave. The dated bounds audit reports the naive lattice missing the observational bound by 14.4 orders; proposed BKT protection remains open.

## Force and law audit

### Electromagnetism

`A=-dtheta` is pure gauge for a smooth single-valued phase, hence `F=dA=0`; defects can provide holonomy but not by themselves the full sourced Maxwell sector. The quantum-EM paper reports one longitudinal degree of freedom and vanishing transverse projection. The electron paper preserves a scalar-electron caveat and predicts a low-energy response tending as frequency squared rather than the nonzero Thomson limit.

Rust then assumes topology proxy values are electric charges and inserts alpha into a diagnostic pair sum. The force implementation is sign-reversed: with `dr=ri-rj` and coefficient `-alpha qi qj/r^3`, like signs attract. EM diagnostics do not feed back into the evolution.

### Strong/Yang--Mills

Links constructed as `Ri^T Rj` telescope around plaquettes and are pure gauge. Nontrivial independent links, action, coupling, and representation are additional inputs. A single mean plaquette is not a Wilson area law. The stored SO(3) matrices lose the SU(2) center/double-cover data needed for spinorial claims. No color representation, continuum limit, running, confinement scale, or hadron spectrum closes.

### Weak/electroweak

The synthesis itself leaves electroweak mixing and W/Z masses open. `universe.rs` contains no weak/electroweak state, coupling, update, or observable. Its banner says all four forces while its own next line lists three sectors.

### Gravity

The paper constructs a positive-definite three-metric analogy, not a Lorentzian spacetime. Its “diffeomorphism” result is an isometry statement; Einstein dynamics are identified by bridge reasoning and dimensional matching. The G expression was found through a large formula search with normalization/convention choices and dimensional imports.

Rust directly assumes a graph-Poisson/Newtonian diagnostic, sets mass density to absolute topology proxy, and does not feed it back. Periodic nonneutral source handling is uncertified; tolerance and f32 output swamp the quoted approximately `1e-45` strength. Preserved universe logs report `F_gravity = 0`.

### Continuum, quantum, and fermions

Foundation Lean currently proves exact finite carrier/algebra results: the two primitive definitions; imported-BKT arithmetic; tetrahedral/simplex identities; conditional rank bounds; 2x2 Pauli/chiral identities; rank-nullity under surjectivity; and conditional finite Dirac-velocity algebra. There is no Lean theorem for the topology instrument, Maxwell, Yang--Mills, Einstein, a physical particle, an atom, a nucleus, or nature-instantiation.

The external Osterwalder--Schrader and spin-statistics results are conditional mathematics. The stochastic lattice artifacts have not been shown to satisfy their continuum, Euclidean-invariance, reflection-positivity, locality, or regularity premises. Stochastic MC/CLR evolution is not thereby unitary real-time dynamics. The scalar one-loop LT-47 calculation does not close gauge renormalization, continuum existence, higher loops, or the particle sectors.

## “Zero free parameters” audit

The phrase does not survive literal accounting.

| category | imported or selected content |
|---|---|
| continuous/dimensional | K scales, beta values, proposal widths, timesteps, schedules, alpha/G ingredients, SI constants, electron mass scale |
| discrete | degree-four diamond graph, three dimensions, PBC, SO(3) matrix representation, path/representation labels, thresholds |
| stochastic | RNG, seed, forcing law, noise schedule |
| formula selection | Koide representations/correction, proton correction, gravity search family and normalization |
| shared constants | imported `K_BKT=2/pi`, measured targets, PDG masses, conventional units |
| target leakage | target masses appear in verification scripts; close formulas were chosen after observed misses |

A parameter does not stop being an input because it is discrete, conventional, shared, called “derived” after formula selection, or hidden in the vehicle.

## Reproducibility adjudication

The existing Rust outputs are not exact rerun certificates. Historical rustc/cargo versions, target triple, features, compiler flags, executable hashes, full configs, RNG state, and full simulation states are missing. A transitive Rust source file, `fields.rs`, was dirty at audit time. The L32 duplicate dumps are byte-identical on all 100 overlapping frames, which shows same-seed/same-environment determinism, not independent replication.

No durable output was found for `proton_mass`, `hydrogen`, `deuterium`, or `transmutation`. Genesis dashboards are curated and conflict with the raw cluster histogram. Universe snapshots mix measurement/update times and cannot restart the computation. `--fast` changes update cadence, so it is a model choice rather than a transparent acceleration.

## Ranked proof-and-experiment ladder

Each rung stops if its strongest null fails. No expensive genesis or universe run is permitted before the lower instruments close.

1. **Rust topology instrument contract — selected first slice.** Exact identity evaluation in Lean; frozen Rust-to-independent-reference conformance; planted known-degree positive; identity, gauge-equivalent, smooth-trivial, and randomized nulls across certified L.
2. **Gauge-dressed bond invariant.** Prove `tr(Ri^T Vij Rj)/3` invariant under local orthogonal transformations and reverse-edge law; cross-check Rust against an independent finite reference.
3. **Diamond metric/indexing certificate.** Connect the Lean tetrahedral vectors to exact Rust adjacency, positions, PBC, equal bond lengths, orientation, and volume scaling.
4. **Topology replacement and convergence.** Only if rung 1 invalidates the current estimator: define an oriented-cell SU(2)/S3 reference charge, prove its finite invariances, and certify continuum/mesh convergence without an SO(3) lift ambiguity.
5. **Phase-vortex discrimination.** Separate winding from charge, spin, statistics, Dirac response, mass, and non-electron alternatives using preregistered observables.
6. **Gauge-texture discrimination.** Separate persistent texture from proton using electric charge, spin, fermionic statistics, baryon number, mass gap, form factor, and adversarial soliton alternatives.
7. **Force instruments.** Fix EM sign and geometry, certify Wilson-loop scaling rather than point plaquettes, define a weak-sector falsifier, and validate gravity against nontrivial analytic Poisson fixtures with dimensional units.
8. **Continuum/QFT bridge.** Establish controlled scaling, locality, reflection positivity/unitarity route, Lorentz behavior, representation content, and renormalization before importing OS/spin-statistics conclusions.
9. **Atomic spectroscopy.** With separately validated electron/proton/EM instruments, preregister hydrogen energies and nulls; co-location is insufficient.
10. **Nuclear rung.** Establish neutron identity and deuteron binding/spectrum before any isotope or transmutation run; require product/conservation accounting.
11. **Genesis replication.** Only after the above: frozen multiseed/scale vehicle and nulls, content-addressed full states, independent executor, both-way endpoint, and fresh final adjudicator.

## Selected smallest vertical slice: `VS-TOPOLOGY-INSTRUMENT-CONTRACT`

This slice wins by information gain. The disputed charge is upstream of every particle, EM, gravity, and nucleogenesis output, and its identity failure is already algebraically exposed. A larger simulation would only shovel more numbers through a broken meter.

### Frozen theorem and software scope

- Lean defines the exact local Rust expression on a finite degree-four neighbor table and proves its identity value and volume scaling. This formalizes what the current code actually computes; it does not bless it as topology.
- Lean specifies the minimum candidate-instrument contract: exact identity zero, invariance under global frame rotation, the explicitly chosen local gauge action, reverse-edge/orientation consistency, and additive signed charge on the certified oriented complex.
- Rust and an independent reference implementation consume one content-addressed fixture schema. They may share fixture bytes, never charge-computation code.
- The certificate includes graph adjacency and orientation, frames/links, every local contribution, total charge, toolchain, executable digest, config, and deterministic outcome token.

### Scale-certified arms

| arm | purpose | frozen expectation |
|---|---|---|
| N0 identity at L=2,4,8,16 | strongest simple null | exact zero for a valid instrument; current implementation predicts the extensive values above |
| N1 globally rotated identity | basis null | identical to N0 |
| N2 locally gauge-equivalent identity | gauge null | zero under the declared frame/link action |
| N3 smooth homotopically trivial textures | adversarial null | converges to zero with certified error bound |
| N4 randomized trivial controls | false-positive calibration | family-wise false-positive rate below preregistered bound |
| P1 known-degree oriented SU(2)/S3 texture | planted positive | correct nonzero sign and convergence across scale |
| C1 Rust versus independent reference | conformance | all local/total results within frozen exact or numeric tolerance |

The positive must be specified on an oriented finite complex whose degree is known independently; it cannot be a configuration selected because the current estimator returned a desired number. SO(3) storage must not silently erase the SU(2) lift.

### Both-way outcome and stopping rule

- `TOPOLOGY_INSTRUMENT_VALID`: every N arm passes, P1 sign/convergence passes, and C1 passes at every certified scale.
- `TOPOLOGY_INSTRUMENT_INVALID`: any identity/gauge-equivalent null is nonzero beyond the frozen bound, P1 fails sign/convergence, or implementations disagree.

The current bytes already imply `TOPOLOGY_INSTRUMENT_INVALID` for the current Rust formula under N0. That is a retrospective audit finding, not the future preregistered rung's verdict. The successor packet must freeze code and fixtures, receive an adversarial design review, and be executed by a distinct actor. Its final scientific adjudication must be performed by a fresh actor.

## Durable handoff

What is proved here: exact finite Lean islands already in Foundation; the direct identity evaluation of the Rust formula as audit algebra; exact hashes and byte-level outcomes of inventoried artifacts.

What merely ran historically: Rust/Python simulations and formula scripts named in the inventory, without a complete reproducibility envelope.

What failed: the Rust topology identity null; Coulomb force direction; LT-194 route; negative-lambda follow-up validity; LT-195 stored verdict versus reinterpretation; D9 nucleation gates; LT-215 generation mechanism; native K/tensor propagation expectations; naive lattice Lorentz bound; exact historical build reconstruction.

Next falsifiable rung: open a new, narrow packet only for `VS-TOPOLOGY-INSTRUMENT-CONTRACT`. Do not repair or reinterpret particle labels inside this audit packet, and do not launch a genesis/universe verdict run.
