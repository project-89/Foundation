---
doc_id: foundation-folding-derivation-audit-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-exp-lp100-results
    relationship: audits
child_docs: []
related_docs:
  - doc_id: foundation-exp-lp100-preregistration
    relationship: references
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, coarse-graining, effective-energy, Module-99, Module-100]
last_sync: 2026-12-15
sync_notes: Local derivation audit at fe3981176850508fc3faaa12f93299d122aa0ea4. No gate changes.
---

# From the Mother Primitive to the folding score

## Story Emerging from the Data

**The living coupling law leaves the ranking of shapes undetermined.** Two energies already
in the library give precisely the same evolution of a positive coupling and different
responses to changing alignment. Module 99 chooses one of them. Its [descent theorem](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L524) leaves
the geometry cost and the map from a shape to an alignment open.

We can measure one loss of information. The folding score reproduces the earlier formamide
calculation at 90° from planarity, but misses every interior scan point in the same
direction. At 60° it assigns 12.44 kcal/mol where the earlier calculation gives 18.04.
That comparison concerns a rigid small molecule. We have no attribution of the blind
folding errors to that discrepancy.

The strongest evidence for continuity is the analytic contact law and the explicit
transfer of several quantities through the atomic calculation. The most consequential
unresolved step is how those electronic states, the surrounding solvent and the internal
states of a residue determine its effective interactions. The [original plan](../../../docs/RUNG_2_TO_3_META_OSCILLATOR_BRIDGE_2026-12-13.md#L144)
calls out residue density and electrostatic geometry. The current model supplies scalar
tables and geometric functions instead.

**Scope.** Source and artifact audit of the folding path through commit
`fe3981176850508fc3faaa12f93299d122aa0ea4`. The compiled scan covers the 39 public
theorems of Modules 99–100 and their project dependencies. The source review follows
the physical interfaces below. It does not cover every theorem in Foundation. This is
a retrospective analysis. No new trajectories, model changes, calibration, decision
rules or registry promotions were made.

## 1. What the coupling equation determines

Write $R(K)=I_1(K)/I_0(K)$ and take $K,r,η>0$. On one edge, at a common scalar alignment
$c$ and unit energy scale, compare two existing potentials. Mobility is the multiplier
in $\dot K=-m(K)\partial_K E$.

| Existing energy | Mobility | Derivative with respect to alignment |
|---|---|---|
| [Negative free coherence capital per edge](../../../Foundation/Rung0_Substrate/JointCoherenceAscent.lean#L212), $A=U_r(K)-cK$ | $η R(K)$ | $-K$ |
| [Module 99 contact potential](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L398), $B=K^2/r-c\log I_0(K)$ | $η$ | $-\log I_0(K)$ |

[The joint ascent proof](../../../Foundation/Rung0_Substrate/JointCoherenceAscent.lean#L169) uses $U'_r(K)=2K/(r R(K))$. The second choice is
also the [Rung 0 von Mises potential](../../../Foundation/Rung0_Substrate/CLR.lean#L31) at unit rate. Both yield
$\dot K=η[cR(K)-2K/r]$. Yet $0<\log I_0(K)<K$ for every positive $K$.
At $K=1$ the second response is smaller than one quarter of the first in magnitude
by [Module 99's quadratic bound](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L368). These derivatives use the same coordinate
and normalization. An actual force requires the coordinate map, its Jacobian and the
edge weight. A microscopic phase cosine and a coarse contact score have no automatic
physical identification.

The [standalone Lean check](../../../Tools/FoldingDerivationAudit.lean#L21) verifies both drift identities and the strict
comparison. Two further checks use the actual [Module 99 energy](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L423)

$$
F(x,K)=U_{\rm geom}(x)+\sum_e Λ_e B(r_e,c_e(x),K_e).
$$

1. [Any correction depending only on shape](../../../Tools/FoldingDerivationAudit.lean#L62) preserves every fixed-shape
   difference $F(x,K)-F(x,L)$. It preserves all minimizing couplings at that shape.
2. [For two distinct coordinate vectors](../../../Tools/FoldingDerivationAudit.lean#L71), a correction affine in one
   differing coordinate can set the gap between their energies to any real number,
   even when each is evaluated at its own minimizing couplings.

This is a statement about the freedom in the interface. The constructed correction need
not respect torsion periodicity or other physical constraints. It is a mathematical witness
only. A changed geometry cost can change the trajectory and thus later values of $K$.
There is a second freedom in the [descent equation](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L531). A positive contact scale
$Λ_e$ multiplies the geometry gradient but drops out of the prescribed coupling velocity.
Observing that velocity at fixed geometry cannot set the relative energy scales of
hydrogen bonds, buried contacts and salt bridges.

## 2. What crosses each level

**Derived** means an identity follows from the stated definitions. **Conditional** means a
physical use requires additional hypotheses. **Calibrated** identifies an independent
numerical source and its scope. **Supplied** means a representation, value or functional
form enters by choice. A single row may contain all four.

| Level | Derived or conditional result | Supplied inputs and limits |
|---|---|---|
| [Mother Primitive](../../../Foundation/Rung0_Substrate/MotherPrimitive.lean#L68) and [Clifford specialization](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L822) | The matrix trace bond specializes exactly to the untwisted scalar phase energy. [The scalar CLR](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L1902) agrees with the zero-lag spine law. | A state representation, links and weights define the energy. This identity alone gives no residue coordinates, contact graph or molecular units. |
| [Coherence Capital](../../../Foundation/Rung0_Substrate/Capital.lean#L36) and [substrate witness](../../../Foundation/Rung2_Matter_3D/UnifiedPhysicsInterface.lean#L146) | Positive fixed points imply positive capital. The canonical construction realizes coordinations 5 and 7. | The substrate record provides the learning rate, coordinations and positive zero-drift couplings. The later lattice coordination and peptide contact coordination are separate inputs. Product capital and the joint free capital above are different functionals. |
| [Alignment](../../../Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean#L208) and [threshold](../../../Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean#L316) | For positive alignment, rate and coordination the scalar branch has a unique positive equilibrium exactly when $cr>4$. | The response to an alignment is derived. The assignment of an alignment to a pair of residues is open. |
| [92 · Coarse graining](../../../Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean#L1782) | The drift error decomposes into covariance, nonlinear averaging and an alignment mismatch. [The trajectory bound](../../../Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean#L3618) needs microscopic dynamics, geometric bounds and basin hypotheses. | No bound here on differences of folded-state free energies. The peptide proof does not instantiate this estimate with residue data. |
| [93 · Soliton](../../../Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean#L3031) | Given stability and sign conditions, the bridge obtains vacuum and bag bounds and a derived stiffness. | Supplies lattice coordination, sector weight, quartic coefficient and timestep. [The example](../../../Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean#L3223) takes the substrate witness and drops its extra conclusions. Its dynamics use the positive rate. [The mixed response](../../../Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean#L203) and [linear alignment energy](../../../Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean#L589) differ from the scalar law used later. |
| [94 · Nuclei](../../../Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean#L1087) | Degree and energy bounds and conditional finite-size estimates follow for specified inputs. | Supplies a target degree, finite-size exponent and two residual bounds. [LP094](../../../experiments/lattice_physics/results/exp_lp094_results.json#L24850) exports lattice quantities and explicitly leaves charge, spin and dimensional units open. |
| [95 · Atoms](../../../Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean#L1464) | The nuclear error allowance is a transfer coefficient times a finite-size bound. Propagating it requires [a quadratic-form inequality and variational assumptions](../../../Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean#L1523). | Supplies atomic number, coordination, two alignment windows and the transfer coefficient. The experiment separately supplies physical units. |
| [96 · Covalence](../../../Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean#L2503) | [The overlap score](../../../Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean#L819) uses $2sb/(1+s^2)$. Given a margin, overlap bounds and $r<8$, the bridge gives conditional activation and decay results. | Lower bounds and the margin are inputs. [The existence proof](../../../Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean#L2764) rebuilds a compatible atomic example. It does not transport the result of an atomic simulation. |
| [99 · Peptide](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L1013) | [Inherited bounds](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L1062) include positivity of vacuum, bag and overlap quantities and nonnegative nuclear error. The amide inequality and constant-alignment contact results are conditional. | Supplies amide stiffness, energy scale and two windows on opposite sides of threshold. [The example](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L1145) uses $V=24$, $r=6$, $c_{trap}=1/2$, $c_{nat}=5/6$, $Λ=1$. These are consistency witnesses. No nuclear error estimate reaches the folding score. |
| [100 · Collective motion](../../../Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean#L745) | Positive block mobility, a conditional motif probability comparison, linear mode comparison and a constant-alignment barrier bound. [The separate dissipation theorem](../../../Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean#L423) needs trajectory and derivative hypotheses. | Supplies two weights, motif probability and mode coefficient. Faster local dissipation can coexist with worse search. There is no universal folding-time or native-recovery result. |

## 3. The numerical path splits at chemistry

### What arrived intact

[LP095's literal input table](../../../experiments/lattice_physics/exp_lp095_periodic_table_stiefel_settling.py#L43) contains four values for each of the four
[LP094 exports](../../../experiments/lattice_physics/results/exp_lp094_results.json#L24850). All 16 match exactly. They are living and frozen-control
energies, a sensitivity drift and the lattice radius. Charge assignments, experimental
radii and masses are additional inputs. The [helium-4 conversion](../../../experiments/lattice_physics/exp_lp095_periodic_table_stiefel_settling.py#L2056) uses
both its physical radius and rest mass to set length and energy. Their ratio
$u_*=(E_{\rm He}/E_L)/(R_{\rm He}/R_L)^3$ is
$1.8221738221130044\times10^{21}$ Hartree/bohr³ after unit conversion. The value
matches the LP095 record, [LP096 constant](../../../experiments/lattice_physics/exp_lp096_living_covalent_bonding_and_cgc.py#L59) and [atomic export](../../../experiments/lattice_physics/results/exp_lp096_r3d_10elem_form_factors.json#L1).

The export supplies **ten neutral radial atomic form factors**. Its momentum variable is
in inverse ångströms. Bonded residue orientations, a solvent
ensemble and a mapping to the folding score would require additional information.
Neither folding driver consumes this export.

### What reached the amide term

A [separate LP096 calculation](../../../experiments/lattice_physics/exp_lp096_living_covalent_bonding_and_cgc.py#L5618) optimized planar formamide, rigidly rotated
the amino group and computed closed-shell self-consistent-field energy differences with
the 6-31G(d,p) basis. The C–N alignment and equilibrium coupling were readouts of the
electronic states. The scan energies came from the electronic calculation. In particular,
the living coupling did not generate the measured barrier in this scan.

Across the [seven recorded points](../../../experiments/lattice_physics/results/exp_lp096_results.json#L16060), the out-of-plane C–N bonding signal
falls **49.759%** from 0° to 90°. The scalar alignment falls **0.113%** and the
equilibrium coupling falls **0.232%**. [The scalar score](../../../experiments/lattice_physics/exp_lp096_living_covalent_bonding_and_cgc.py#L2756) uses the largest
singular value of a density block with a valence-overlap factor. The separately reported
out-of-plane channel can change substantially while this summary hardly moves. These
relative changes are sensitivities of distinct quantities, not fractions of energy lost.

[LP099](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L544) uses a [supplied coefficient](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1823) of 49.768291 multiplying
$\sin^2(δ/2)$, with $δ$ measured from trans planarity. This is the [Module 99
identity](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L230) with $ω=π+δ$. The coefficient sets the value at 90° to half of
49.768291. [P01](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L2167) checks the trigonometric identity over many angles and
compares **only 90°** with the LP096 energy.

| Displacement | Rigid LP096 scan | LP099 amide term | Scan minus amide term |
|---:|---:|---:|---:|
| 0° | 0.000 | 0.000 | 0.000 |
| 15° | 1.496 | 0.848 | 0.648 |
| 30° | 5.683 | 3.334 | 2.349 |
| 45° | 11.675 | 7.288 | 4.387 |
| 60° | 18.045 | 12.442 | 5.603 |
| 75° | 23.002 | 18.444 | 4.558 |
| 90° | 24.884 | 24.884 | 0.000 |

All entries are in kcal/mol and rounded separately. The [unrounded data](measurements.json)
give an absolute endpoint difference below $3\times10^{-8}$. The calibration molecule is
much smaller than any target in the folding benchmark.
The scan cannot validate the full peptide energy or establish how often these angles
occurred in blind trajectories. It supplies no calibration of the remaining energy terms.

## 4. What the executable uses

[The driver header](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L10) describes the numerical inputs too broadly. The
[locked receipt](../../../experiments/lattice_physics/results/exp_lp099_results.json#L10) accurately calls the amino-acid tables external modeling
inputs. A blind entry point can exclude native coordinates and still depend on
phenomenological parameters. [LP100](../../../experiments/lattice_physics/exp_lp100_multiscale_living_protein_folding.py#L126) reuses LP099 defaults.

The [energy sum](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L854) has **six background terms and two living contact sums**.
The following ledger accounts for the [19 parameter fields](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1823) as well as
selected constants inside the kernel. Counts of parameter fields are not counts of
independent physical degrees of freedom.

| Contribution | Actual inputs | Provenance and unresolved detail |
|---|---|---|
| [Residue representation](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L160) and [placement](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L285) | Fixed lengths, angles, per-residue radii, one side-chain site placed with the backbone, glycine at Cα | Supplied geometry. No independent side-chain torsions or aromatic ring normals. [P01](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L2136) checks rigid transformations and quaternion relations. There is no kernel-checked refinement of every placement. |
| [Amide](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L544) | `v_amide=49.768291`, `live_omega=1` | Calibrated endpoint and a chosen dynamical switch. Planarity inequality derived for the chosen form. |
| [Local torsion](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L552) | `w_rama=1.1`, separate glycine and proline expressions, helix and sheet biases | Supplied local preference functions. |
| [Excluded volume and like charges](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L612) | `eps_steric=18`, `eps_elec_rep=2.5`, `debye_len=10` | Supplied repulsion, fixed charge assignments and screening. No orientation-resolved dispersion or environment-dependent polarization in these terms. |
| [Compaction](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L645) and [burial](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L672) | `k_flory=0.35`, `eps_bur=1.6` | Supplied radius cap and saturating hydrophobic neighbor density. These stand in for part of the solvent effect. There is no resolved water or independent free-energy estimate for eliminated states. |
| [Backbone hydrogen bonds](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L466) and [cooperation](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L707) | `lambda_hb=22`, `alpha_hb_bare=0.72`, `alpha_hb_coop=0.25` | Directional geometry and a prescribed neighbor list. The bare multiplier alone exceeds 2/3. [Cooperative ignition](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L772) requires a subcritical start and a crossing, which must be checked for the contact in question. |
| [Hydrophobic and aromatic](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L427) [contact terms](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L734) | `lambda_hp=18`, `lambda_arom=0.8`, `alpha_hp_bare=0.65`, `alpha_hp_coop=0.22` | Aromaticity enters **both** the edge weight and alignment, the latter via a separate 0.12 factor. Both are scalars. Neighbor density includes the scored pair, so a density boost alone does not establish a third-body effect. |
| [Salt and cysteine contacts](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L750) | `lambda_sb=16`, `lambda_ss=32` | Supplied radial scores with fixed contact classes. The cysteine pair term has no exclusive bonding constraint or sulfur orientation. |
| [Living dynamics](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L862) | `r_ext=6`, `eta_clr=25` | Coordination follows the canonical example. The numerical rate is chosen. The drift form and threshold are derived. RK4, clipping, timescales and proposal resets are implementation choices. |

[Module 96's scope statement](../../../Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean#L2853) already marks the map from multi-center
densities to alignment and the reciprocal energy scale as external hypotheses.
The covalent overlap score $2sb/(1+s^2)$ does **not** compute these contact alignments.
The solver uses [the Module 99 potential](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L719) with geometry-based alignments and
class-specific scales. Its zero-coupling baseline retains the six background terms.
Frozen couplings are comparison controls only.

### Testing the meaning of the threshold

At $r=6$ the positive equilibrium threshold is $c>2/3$. The zero solution remains stationary in the continuous law. Positive equilibrium
and convergence results for fixed alignment require the stated positivity conditions.
The value $5/6$ in the
[existence proof](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L1145) is one sufficient lower bound for a hypothetical native
window. It is not a classifier fitted to native contacts.

The [reference-started exporter](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1226) first filters for $cr>4$ and then
[rounds its saved alignments](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L2110). Of 154 exported contacts across the six
primary targets, 15 are below $5/6$. Each target contributes at least one. The count
is insensitive to rounding at four decimal places. The alternative reference 2GB1
is excluded. These are model-selected endpoints. They cannot estimate sensitivity
to missing native contacts or specificity against traps. The count violates no
theorem and provides no independent proof of separation.

### What the optimizer establishes

- [The acceptance identity](../../../Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean#L152) concerns symmetric proposals. The
  [block moves](../../../experiments/lattice_physics/exp_lp100_multiscale.patch#L11) change backbone torsions and may displace downstream
  residues. They are different from a Cartesian rotation about a fixed chord.
- [Proposed states](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1485) use an [equilibrium reset](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1048) with a [coupling floor](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1460) of
  0.16 during blind search. [Current states](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1510) may instead carry evolved
  couplings after clipped noisy steps. Reversing an angular increment need not
  reverse the joint state. Replica exchange has its own acceptance identity.
  No detailed-balance claim follows for the complete optimizer.
- The [block projectors](../../../experiments/lattice_physics/exp_lp100_multiscale.patch#L61) act in the kink intervention. The continuous
  dissipation result does not guarantee a discrete escape probability. The
  [backtracking check](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1174) applies to the polish stage only.
- [Selection](../../../experiments/lattice_physics/exp_lp100_summary.py#L37) uses the internal final energy. The [common rescore](../../../experiments/lattice_physics/exp_lp100_multiscale_living_protein_folding.py#L178)
  evaluates equilibrium separately. Neither uses a reference distance to select
  a blind candidate. [Two of seven LP100 decisions passed](../../../experiments/lattice_physics/exp-lp100-results.md#L45). The failed
  blind and recovery decisions remain unchanged. Reproducibility of the seeded
  computation does not imply deterministic recovery of an experimental structure.

## 5. How much of the compiled ancestry is physical?

The [audit tool](../../../Tools/FoldingDerivationAudit.lean#L97) inventories the direct public theorem names in each of the
two module namespaces, follows references in both types and bodies through imported
Foundation modules, and checks the transitive axiom basis. The [matrix](theorems.tsv)
has a row per theorem. A 1 means a path exists. It can be as weak as use of a type
or one projection of a larger conjunction. A 0 does not rule out a separately proved
equivalence, a reformulation or a physical analogy.

| Compiled reference | Module 99 | Module 100 | Meaning |
|---|---:|---:|---|
| Scalar Clifford response `R_U1` | 8 | 4 | The actual response law reaches the contact proofs. |
| `Spine.clr` | 2 | 2 | Substrate hypotheses and witnesses carry the spine reference. |
| Product `capital` | 1 | 1 | Each existence construction reaches the canonical substrate. |
| Matrix `motherEnergy` | 1 | 1 | Both paths pass through a bundled lower-level theorem. |
| `cliffordMotherEnergy` | 0 | 0 | The [sector identity](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L822) is a separate theorem. |
| `livingPolypeptideEnergy` | 1 | 0 | The multiscale result [defines its own sum](../../../Foundation/Rung3_Biology/MultiScaleBlockRotorCoarseToFineFolding.lean#L423) using the same edge kernel. |

The two paths to `motherEnergy` run through the canonical *instantiations* of the
peptide, covalent, atomic, nuclear and soliton packages. The [substrate construction](../../../Foundation/Rung2_Matter_3D/UnifiedPhysicsInterface.lean#L172)
uses a [coordination proof](../../../Foundation/Rung2_Matter_3D/ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance.lean#L1727) that selects strict monotonicity of the Bessel
capital function out of a larger theorem. A reference to the matrix energy elsewhere
in that bundle is enough to produce a path. No residue force is computed by that projection.

[The registry audit](../../../generated/BRIDGE_AUDIT.md#L17) counts nine registered Rung 3 results. Seven are
standalone mathematics and two are effective-theory bridges. The [17/17 and 24/24
counts](../../../generated/BRIDGE_AUDIT.md#L269) describe the exported conjunctions of those bridges. They provide
no test of the numerical contact functions or of native ranking. The three standalone
lemmas in this audit are outside the production registry. All three passed Lean with
warnings treated as errors and with only `propext`, `Classical.choice` and `Quot.sound`.
The 39 imported theorems also passed the axiom allowlist check.

## 6. What would close the gap?

The missing result for ranking is a relation between **relative free energies across shapes**
before and after compression. Even an exact estimate of the error in $K$ alone cannot
supply it. A useful statement would bound the change in an energy *difference* for a
declared class of shapes after averaging over omitted states, with units, conditions
and uncertainty specified. A uniform additive constant would then cancel. For example, if
the coarse energy $G$ differs from a reference free energy $F$ by a common offset
$a$ with $|G(x)-F(x)-a|\le ε_x$, then the triangle inequality gives

$$
|(G(y)-G(x))-(F(y)-F(x))|\le ε_x+ε_y.
$$

A gap larger than that sum preserves the ordering. This is a criterion, with no
claim that the available data establish those error bounds.

For interpreting existing results, prioritize a comparison with **identical relaxation,
scoring and selection rules** for reference-started and blind candidates. The current
[decoy comparison](../../../experiments/lattice_physics/exp-lp100-results.md#L29) answers a narrower question. Its reference and generated
decoys get common treatment within that panel. Comparing those reference energies to
blind optimized outputs mixes different preparation histories. A discrepancy there
cannot by itself separate energy error from search error.

Until those links exist, the supported conclusion is conditional descent and reproducible
search under a chosen molecular model. The present evidence leaves the cause of the blind
failures open.

### Local checks

The dependency build succeeded. Lake replayed 27 existing warnings from six upstream
modules, all outside Rung 3. The standalone audit had no warnings. The strict Foundation
check passed at 3,351 registered nodes. Both Python 3.11 and 3.15 reproduced the numeric
report byte for byte here. The LP100 receipt verifier and all four LP100 regression
tests passed. Passing those checks confirms the recorded outcomes, including the failures.

## Reproduce the audit

Use the pinned Lean toolchain and project dependencies. Run from the repository root
with no concurrent Lake build. The numeric audit reads the existing receipts using the
Python standard library. The separate LP100 verification uses the original scientific
Python environment. No command below runs a folding trajectory.

```sh
set -eu
out=$(mktemp -d)
audit=docs/audits/folding-derivation
lake --no-cache build Foundation.Rung3_Biology.MultiScaleBlockRotorCoarseToFineFolding \
  Foundation.Rung0_Substrate.JointCoherenceAscent Foundation.Rung0_Substrate.ProjectedAscent
lake env lean -DwarningAsError=true Tools/FoldingDerivationAudit.lean > "$out/lean.log"
sed -n '/^theorem[[:space:]]/,$p' "$out/lean.log" > "$out/theorems.tsv"
cmp "$out/theorems.tsv" "$audit/theorems.tsv"
python3 Tools/audit_folding_handoffs.py > "$out/measurements.json"
cmp "$out/measurements.json" "$audit/measurements.json"
python3 experiments/lattice_physics/exp_lp100_multiscale_living_protein_folding.py --verify
python3 experiments/lattice_physics/test_exp_lp100.py
./foundationctl check --strict
```

The [numeric check](../../../Tools/audit_folding_handoffs.py#L1) verifies the LP096, atomic export, LP099 and LP100
sidecars, the upstream driver hashes, and LP100 input hashes. It recomputes the
unit conversion, seven scan comparisons, endpoint sensitivities and rounded contact
counts. The [JSON](measurements.json) includes source digests. Floating-point
transcendental results may differ in their last digits across math libraries.
The separate LP100 verifier recomputes the locked summaries and checks control parity.
