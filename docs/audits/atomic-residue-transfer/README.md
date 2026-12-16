---
doc_id: foundation-atomic-residue-transfer-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-atomic-residue-transfer-protocol-001
    relationship: reports
child_docs: []
related_docs:
  - doc_id: foundation-folding-derivation-audit-001
    relationship: follows
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, Gibbs, atomic-form-factors, angular-contrast, coarse-graining]
last_sync: 2026-12-15
sync_notes: Local exploratory diagnostic. No change to the LP096 through LP100 decisions.
---

# From atoms to a residue with internal states

## Story Emerging from the Data

A residue can keep the living coupling law after its internal states have been averaged
out. Under a finite conditional equilibrium assumption, the alignment in that law
becomes an average that **responds to the coupling itself**. Two contacts that favor
the same internal state can reinforce one another. Contacts that favor opposite states
can compete, even when their microscopic energies simply add.

The geometry check shows why a single spherical site deserves scrutiny. Giving each
observed side chain a five-component description of orientation recovered **35.92%**
of the angular variation that even the best spherical profile missed. Frozen atomic
weights did just as well. Almost all the effect in this observable comes from retaining
geometry. This result offers no evidence of an advantage for living atomic weights.

Those are separate findings. The theorem assumes a distribution over hidden states.
The calculation uses one archived geometry at a time. It measures neither that
distribution nor a molecular free energy. **The physical transfer to a predictive
residue energy remains open.** The folding model and all locked results are unchanged.

## 1. A conditional bridge to the living law

Fix the visible geometry. Let $h$ index a finite nonempty set of internal configurations
with counting measure and let $\beta>0$ be the inverse temperature. Keep $K$ as a living
variable. For background energy $U_h$, alignment $c_h$, common positive coordination
$r$ and energy scale $\Lambda$, use the [Module 99 edge](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L398).

$$
E_h(K)=U_h+\Lambda\left[K^2/r-c_h\log I_0(K)\right],
\quad F(K)=-\beta^{-1}\log\sum_h e^{-\beta E_h(K)}.
$$

Only the edge potential depends explicitly on $K$. This is a finite conditional
equilibrium reduction. Configurations are counted with their specified multiplicities.
A physical prior measure, solvent ensemble and temperature would have to be supplied.
The calculation does not equate the NMR models or the search replicas with this ensemble.

[The Rung 0 unit sum](../../../Foundation/Rung0_Substrate/GibbsMetric.lean#L347)
sets the log weight of a visible state to $-\beta F$. Apply the [finite free-energy
derivative](../../../Foundation/Rung0_Substrate/HellmannFeynman.lean#L46) and define
$R(K)=I_1(K)/I_0(K)$ and $\bar c(K)=\sum_h p_h(K)c_h$ with $p_h$ the normalized
Boltzmann weights. [Lean checks the reduced gradient and rate](../../../Tools/AtomicResidueTransfer.lean#L54).

$$
\dot K=-\frac{\eta}{\Lambda}\partial_K F
      =\eta\left[R(K)\bar c(K)-2K/r\right].
$$

The [alignment response](../../../Tools/AtomicResidueTransfer.lean#L79) is

$$
\frac{d\bar c}{dK}=\beta\Lambda R(K)\operatorname{Var}_{p(K)}(c).
$$

It is strictly positive for positive $K,\beta,\Lambda$ and nonzero conditional
variance. A constant alignment is exact for this average when the hidden states
all agree. Where they disagree, replacing the average with one fixed number loses
this response. The familiar fixed-alignment threshold is therefore insufficient
on its own to classify equilibria of this reduced system.

### How two contacts become coupled

Let two additive edges share $h$. Call their microscopic alignments $a_h,b_h$,
couplings $K,L$ and scales $A,B$. Holding the visible geometry and $K$ fixed,
the [cross derivative](../../../Tools/SharedHiddenStateResponse.lean#L27) is

$$
\frac{\partial\dot K}{\partial L}
=\eta\beta B\,R(K)R(L)\operatorname{Cov}_{p(K,L)}(a,b).
$$

For positive rates, scales and couplings, the covariance sets the sign. For two
hidden states the covariance is $p_0p_1(a_1-a_0)(b_1-b_0)$. When both alignments
increase in the same state, increasing $L$ increases the first edge's instantaneous
velocity. Opposite preferences reduce it. Zero covariance removes this local response.
This does not assert that either edge must grow or that the whole trajectory converges.

This extension was checked **after** the directional results. It is a mathematical
consequence of the specified edge model. A [separate finite-difference check](../../../Tools/check_atomic_projection.py)
on abstract states returned +0.05214247, −0.04968416 and zero within $3\times10^{-12}$
for matching, opposing and indifferent preferences, respectively.

### What would certify a ranking?

[The error bound](../../../Tools/AtomicResidueTransfer.lean#L97) shows that if a
microscopic approximation $G_h$ differs from $E_h$ by a common offset $a$ and at
most $\epsilon_x$ at every state of shape $x$, its marginal free energy differs by
that same offset and at most $\epsilon_x$. Consequently a true gap larger than
$\epsilon_x+\epsilon_y$ retains its sign. The hidden sets may differ between shapes,
but the two descriptions must be paired within each shape. We have no such uniform
error bound for real residues. A scalar score with no accounting for the multiplicity
of hidden states cannot simply be substituted into this guarantee.

## 2. What the atomic data can resolve

The [locked protocol](protocol.md) used the archived LP096 neutral atomic form
factors and the first chain-A model of the six primary LP099 references. We retained
side-chain heavy atoms only. Of 198 residues, 16 had no such atom and 15 had one.
Both cases have no internal angular intensity variation. The other **167 side chains**
contributed at **24 momenta** from 0.3 to 6 Å⁻¹. No parameters were fitted, and the
alternate reference 2GB1 was excluded.

At each momentum $q$, define the normalized intensity as a function of direction
$\mathbf n$ on the unit sphere.

$$
J(\mathbf n)=
\frac{\left|\sum_i f_i(q)e^{iq\mathbf n\cdot\mathbf x_i}\right|^2}
{\left\langle\left|\sum_i f_i(q)e^{iq\mathbf n\cdot\mathbf x_i}\right|^2\right\rangle}.
$$

Here angular brackets are uniform spherical averages. The reference uses the archived
[WK95 coefficients](../../../experiments/lattice_physics/data/waasmaier_kirfel_1995_v2.json)
at $q/(4\pi)$. This is an independent-atom calculation with known positions, not a
measurement of the bonded charge density. Translation changes only an overall phase
before squaring. Even an oracle spherical site with a separate fitted radial profile
at every momentum has optimal normalized intensity 1. It cannot reproduce $J-1$.

The [analytical projection](../../../Tools/atomic_residue_transfer.py#L107) keeps the
first nonconstant angular term $1+\mathbf n^\top T\mathbf n$, with $T$ symmetric
and traceless. It has five independent components per site and momentum. This is a
projection of intensity, not a positive density or a force law. The directions of
the actual atoms were provided to all tensor arms. The test cannot establish that
sequence or the current backbone description predicts those directions.

### Accounting for the angular signal

For pair vectors $\mathbf d_{ij}$ with unit directions $\mathbf e_{ij}$, the spherical
mean of the unnormalized intensity is $\mu=\sum_i f_i^2+
2\sum_{i<j} f_i f_j j_0(q|\mathbf d_{ij}|)$. The
[NIST plane-wave expansion](https://dlmf.nist.gov/10.60.E7) gives

$$
T=-\frac{15}{2\mu}\sum_{i<j}2f_i f_j j_2(q|\mathbf d_{ij}|)
\left(\mathbf e_{ij}\mathbf e_{ij}^{\top}-\frac{I}{3}\right).
$$

The squared angular norm of the quadratic term is $2\|T\|_F^2/15$. Products of
two pair cosines integrate to the average of $j_0$ at the lengths of the sum and
difference vectors times $q$. This gives the full isotropic loss $V=\langle(J-1)^2\rangle$.
Orthogonality gives the loss for a predicted tensor $T'$ as

$$
V-\tfrac{2}{15}\|T\|_F^2+\tfrac{2}{15}\|T'-T\|_F^2,
$$

where $T$ uses WK95. We report one minus the ratio of **summed** losses to
summed $V$. Stronger angular variation contributes more to this ratio.
A negative result means the prediction is worse than the constant spherical mean.

### Results

| Angular predictor | Recovered variation |
|---|---:|
| Optimal isotropic site | 0% |
| WK95 degree-two projection, the analytical ceiling for this class | 35.918861% |
| LP096 living atomic weights | 35.918737% |
| LP096 frozen control | 35.918737% |
| Atomic numbers alone | 35.837453% |
| Equal weights | 34.959677% |
| Independent random orientation, exact expectation | −35.945799% |

The strongest non-oracle control was frozen. The living and frozen fractions differed
by approximately $4\times10^{-15}$, below the scale of numerical integration error.
We assign **no separate gain** to living dynamics here. The living weights are archived
outputs of an atomic calculation. They do not evolve during this geometric measurement.
The inversion symmetry of intensity also means this diagnostic cannot test handedness.

| Reference | Total | Eligible | Isotropic RMS | Living | Frozen | Atomic numbers | Equal |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1LE1 | 12 | 11 | 0.857 | 35.990% | 35.990% | 35.941% | 35.532% |
| 1L2Y | 20 | 17 | 0.675 | 35.274% | 35.274% | 35.215% | 34.807% |
| 1FSD | 28 | 25 | 0.740 | 34.914% | 34.914% | 34.846% | 34.242% |
| 1VII | 36 | 31 | 0.701 | 36.723% | 36.723% | 36.656% | 35.853% |
| 1CRN | 46 | 37 | 0.614 | 36.455% | 36.455% | 36.357% | 34.910% |
| 1PGB | 56 | 46 | 0.689 | 35.848% | 35.848% | 35.739% | 34.662% |

### Dependence on scale

Small momentum resolves a broad outline. At the first grid point the quadratic term
captures almost all of a **small** directional signal. Higher angular modes carry most
of the variation toward the fine end. The small upturns at high momentum are retained.
The scale dependence is specific to this observable and grid. It does not give a length
cutoff for a molecular force.

| q (Å⁻¹) | Isotropic RMS | Living | Frozen | Atomic numbers | Equal |
|---:|---:|---:|---:|---:|---:|
| 0.3000 | 0.0413 | 99.955% | 99.955% | 99.954% | 99.408% |
| 0.3417 | 0.0537 | 99.923% | 99.923% | 99.923% | 99.370% |
| 0.3893 | 0.0699 | 99.869% | 99.869% | 99.868% | 99.309% |
| 0.4434 | 0.0909 | 99.776% | 99.776% | 99.775% | 99.206% |
| 0.5051 | 0.1182 | 99.616% | 99.616% | 99.616% | 99.034% |
| 0.5754 | 0.1537 | 99.340% | 99.340% | 99.340% | 98.742% |
| 0.6554 | 0.1997 | 98.864% | 98.864% | 98.862% | 98.246% |
| 0.7466 | 0.2589 | 98.041% | 98.041% | 98.038% | 97.399% |
| 0.8505 | 0.3341 | 96.633% | 96.633% | 96.629% | 95.961% |
| 0.9688 | 0.4275 | 94.283% | 94.283% | 94.277% | 93.575% |
| 1.1035 | 0.5393 | 90.569% | 90.569% | 90.558% | 89.809% |
| 1.2571 | 0.6664 | 85.251% | 85.251% | 85.232% | 84.402% |
| 1.4319 | 0.8014 | 78.669% | 78.669% | 78.633% | 77.647% |
| 1.6311 | 0.9314 | 71.343% | 71.343% | 71.273% | 70.024% |
| 1.8580 | 1.0315 | 62.430% | 62.430% | 62.312% | 60.760% |
| 2.1165 | 1.0678 | 50.009% | 50.009% | 49.857% | 48.151% |
| 2.4109 | 1.0214 | 34.032% | 34.032% | 33.873% | 32.284% |
| 2.7463 | 0.9307 | 18.189% | 18.189% | 18.029% | 16.824% |
| 3.1284 | 0.8800 | 6.820% | 6.820% | 6.686% | 6.043% |
| 3.5636 | 0.8929 | 2.835% | 2.835% | 2.760% | 2.452% |
| 4.0593 | 0.9203 | 4.536% | 4.536% | 4.504% | 4.322% |
| 4.6240 | 0.9114 | 2.157% | 2.157% | 2.130% | 1.928% |
| 5.2673 | 0.9045 | 5.748% | 5.748% | 5.734% | 5.609% |
| 6.0000 | 0.8302 | 3.487% | 3.487% | 3.466% | 3.343% |

## 3. Separate checks on energy ordering

[The seven formamide rows](../../../experiments/lattice_physics/results/exp_lp096_results.json#L16060)
and the [existing amide coefficient](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L1823)
yield 21 strict pair comparisons. **All 21 orderings agree** and none tie. The largest
absolute error in a pairwise gap is **5.603 kcal/mol**. This simple monotonically rising
scan is a calibration example. It shows why a substantial energy error does not by
itself explain a misranking in a larger system. The pairs share points and are not
independent trials.

For [the diatomic curves](../../../experiments/lattice_physics/exp_lp096_living_covalent_bonding_and_cgc.py#L5108),
the question is different. Can a single-valued function of just the exported coupling
encode the reference energy? For each exact tie in coupling, a predictor must give the
same answer to both inputs. At least one absolute error must be at least half their
energy separation. We take the largest such lower bound per curve. H₂ uses singlet FCI
energy, He₂ uses counterpoise-corrected interaction energy. Units are Hartree. Each
curve contains 18 separations and 153 possible unordered pairs. The table counts
pairs with exactly equal saved coupling and different energies.

| Basis / molecule | Equilibrium pairs | Error floor (Ha) | At time 40 pairs | Error floor (Ha) |
|---|---:|---:|---:|---:|
| 6-31G(d,p)/H2 | 15 | 0.038686 | 0 | 0.000000 |
| 6-31G(d,p)/He2 | 153 | 1.258477 | 1 | 0.000055 |
| 6-31G/H2 | 15 | 0.036468 | 0 | 0.000000 |
| 6-31G/He2 | 153 | 1.265208 | 3 | 0.002109 |
| STO-3G/H2 | 28 | 0.065669 | 0 | 0.000000 |
| STO-3G/He2 | 153 | 2.119355 | 106 | 2.119355 |

In 6-31G(d,p) H₂, six distinct separations have equilibrium coupling zero. Their
energies span 0.07737 Ha. The finite-time values distinguish those samples, but the
absence of exact ties gives no guarantee of accuracy or stability. For He₂ the
equilibrium coupling is zero everywhere in the archived curves. The largest bounds
include short-range repulsion. These are limitations of using **only** equilibrium
coupling as an energy descriptor. LP099 keeps other geometric terms. The stored time
40 is in solver units, not a measured molecular timescale.

## 4. Reproduction and custody

- The [protocol](protocol.md), [driver](../../../Tools/atomic_residue_transfer.py),
  [synthetic checks](../../../Tools/test_atomic_residue_transfer.py) and first seven
  public Lean results were locked at `60d1ef3f43f7ea05d99b477571e8c3e823da2c48`.
  The archived inputs were known in advance. This is exploratory work.
- Two fresh processes at that clean commit produced identical [data](transfer.json)
  and [SHA-256 sidecar](transfer.json.sha256). The pre-run bundle digest is
  `e87baa8e48ffe3af0d759a956393ab49e7d172ea3b94b25dbf0db456e436a230`.
- The [raw data](transfer.json) retain each site's losses by arm and q, the formamide
  gaps, the diatomic records, input hashes and recomputed summaries. Each per-site
  loss array uses the row order in `raw.loss_labels` and columns in `raw.q_inv_angstrom`.
  The stored H₂ and He₂ rows contain separation in bohr, energy in Hartree, equilibrium
  coupling and living coupling at time 40, in that order.
- The locked cross-check of seven distinct side-chain sizes differed from direct
  integration by at most $1.38\times10^{-14}$. An [additional quadrature check](../../../Tools/check_atomic_projection.py)
  independently projected the normalized intensity computed from real and imaginary
  amplitudes for all 4,008 site and momentum combinations. The largest absolute loss
  discrepancy was
  $4.09\times10^{-14}$. This check shares the coordinate reader and atomic inputs.
- Four synthetic tests and the strict Foundation check passed. All ten public
  statements in the two standalone Lean files compiled with warnings as errors.
  Their printed axiom bases were limited to `propext`, `Classical.choice` and
  `Quot.sound`. These statements stay outside the 3,351-node production registry.

With the pinned project dependencies, Python 3.11, NumPy 2.3.4 and SciPy 1.16.3,
run from the repository root. The verifier works on the results checkout.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
audit=docs/audits/atomic-residue-transfer
lake --no-cache build Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing \
  Foundation.Rung0_Substrate.GibbsMetric Foundation.Rung0_Substrate.HellmannFeynman \
  Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy
lake env lean -DwarningAsError=true Tools/AtomicResidueTransfer.lean
lake env lean -DwarningAsError=true Tools/SharedHiddenStateResponse.lean
python3.11 Tools/test_atomic_residue_transfer.py
python3.11 Tools/atomic_residue_transfer.py --verify "$audit/transfer.json"
python3.11 Tools/check_atomic_projection.py
./foundationctl check --strict
```

For byte replay use a clean checkout of the source lock above with the same thread
settings. The source commit is part of the receipt. Use new output directories.

```sh
out=$(mktemp -d)
python3.11 Tools/atomic_residue_transfer.py --out "$out/first"
python3.11 Tools/atomic_residue_transfer.py --out "$out/second"
cmp "$out/first/transfer.json" "$out/second/transfer.json"
shasum -a 256 "$out/first/transfer.json"
```

Expected SHA-256 on the recorded environment is
`39975f67718c77b3e782a22c7892eafee5631bd8a2b5cbde21f8760b00b0ebf3`.
Floating-point results can differ in the last digits on another platform.
