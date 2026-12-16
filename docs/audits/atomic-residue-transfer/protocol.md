---
doc_id: foundation-atomic-residue-transfer-protocol-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-folding-derivation-audit-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [coarse-graining, atomic-form-factors, directional-information, Gibbs]
last_sync: 2026-12-15
sync_notes: Local diagnostic on archived data. No new confirmatory folding benchmark.
---

# What survives an atomic-to-residue reduction?

## Scope and record

Lock this protocol, code and data hashes before the first full directional calculation.
The inputs are already public within this project. Their contents, the near agreement
of the two LP096 atomic tables, the formamide endpoint discrepancy and some diatomic
coupling ties have been seen. This is an exploratory diagnostic. It cannot grant
confirmatory credit to a force model, a live mechanism or a fold prediction.

**Question 1.** How much directional intensity of an isolated side chain is inaccessible
to an isotropic point, even when that point has the optimal radial profile? How much
does the first orientation-dependent term retain? Are tabulated atomic weights needed
to see it?

**Question 2.** Do the already available electronic scans distinguish preserving order
from preserving gaps? Can equilibrium coupling alone uniquely encode the diatomic
energies? No scatter-to-energy conversion is posited.

## Fixed observations and symmetric controls

Use the first archived model, chain A, for LP100's six primary structures in order
1LE1, 1L2Y, 1FSD, 1VII, 1CRN, 1PGB. Use ATOM side-chain heavy atoms, excluding N, CA,
C, O and OXT. Ignore water and hydrogens. Record zero- and one-site counts. Such sites
have zero intrinsic angular variation, so they do not contribute to the angular
fraction. Exclude 2GB1, the alternate reference for 1PGB. No coordinates or derived
features enter a folding search. This is a reference-informed geometry audit.

Use every one of the 24 LP096 momentum samples. For each side chain and momentum,
take the directional intensity of the independent neutral atom sum and divide by
its spherical mean. The target uses the project's Waasmaier–Kirfel (WK95) reference
coefficients recomputed at q/(4π). It is a calculable reference on observed coordinates,
not measured molecular scattering. The target is independent of the LP096 solver,
but all arms share the coordinates and the table was already known to LP096.

All arms have **zero fitted parameters, zero sweeps and zero selection**. Keep every
result. The optimal isotropic predictor is 1 at every site and q. Compare it with
1 plus the degree-two spherical harmonic computed separately from each weight set.

- LP096 living atomic form factors.
- LP096 frozen-control form factors, as a baseline only.
- Atomic number weights and uniform unit weights, as two geometry controls.
- Exact WK95 degree two, the best attainable projection in this class.
- The analytic expected error after a uniform independent rotation of the living
  tensor relative to the side chain, as a negative orientation control.

The primary statistic is 1 minus total integrated squared error divided by total
isotropic error, summing equally over sites and q before taking the ratio. Also report
each structure separately, the full momentum profile and the absolute RMS contrast.
Negative fractions are possible. Report the strongest baseline including frozen.
If the living version matches a simpler control, give the chemistry no separate credit.
This is a deterministic comparison within this panel. No significance or independence
of grid points, angles or sites is asserted.

Evaluate the sphere integrals analytically and cross-check by direct quadrature on the
first side chain of every distinct eligible size at every q. Use 80 polar Gauss–Legendre
nodes and 160 equally spaced azimuths. Require absolute discrepancies below 1e-8
in normalized mean and integrated losses. Verify shift/rotation, permutation and
single-site identities with synthetic inputs. Preserve a mismatch as a calculation
failure. Report individual site and q contributions for recomputation.

## Energy diagnostics and stopping point

Use all seven LP096 rigid formamide points and the existing LP099 coefficient without
refitting. Count strict disagreements and ties over all 21 pairs, plus worst absolute
gap error. In all three archived LP096 Gaussian bases report exact duplicate values of
equilibrium K with distinct energies for singlet H₂ (FCI) and He₂ (counterpoise-corrected
interaction), within each curve only. The largest energy span at identical K divided by
two lower-bounds the worst error of any single-valued predictor of energy from K alone.
Report the same tie diagnostic at living time 40 as a sensitivity. A lack of ties does
not establish an accurate predictor. No training, new molecular calculations, tuning
of a residue energy, folding runs or changes to LP096–100 decisions.

Use the existing finite Gibbs theory with the living Module 99 edge to examine
conditional averaging, response to K and the error margin needed for ranking. The
directional and electronic diagnostics do not supply a measured Gibbs ensemble.
