---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003
version: 1.0.0
last_updated: 2026-12-15
status: completed
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-002
    relationship: follows
  - doc_id: coherence-bridge-study-003
    relationship: reports
  - doc_id: coherence-bridge-review-003
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [phase waves, living bonds, dispersion, source overlap, stability]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report the registered study with deterministic replay and a pulse visualization.
---

# CB-003 · A traveling change in the living bonds

## Story Emerging from the Data

A brief kick in a phase-twisted crystal sent two changes in the bond coupling K
in opposite directions. They kept moving after the kick ended. The measured
linear bond signal flipped sign when we reversed the background twist.
The aligned control lost this linear signal.

**The existing phase wave accounts for the traveling change in K.** Measuring the
effect in two variables does not establish two independent waves. Both variables
gave the same propagation speed at the largest simulated wavelength, and every
oscillating mode in the full single-layer spectrum was accounted for. When we
deliberately added an inertial layer, the same base-layer readout could resolve
an additional oscillation.

The [registered](cb-003.md) verdict is
`PROPAGATING_RESPONSE_ON_EXISTING_PHASE_BRANCH`. All eight checks passed.
This is a simulation result for a specific living lattice. It gives no evidence
for a new gravitational field, a protected ultralight mass or a force on a probe.

## What propagated

[Explore the pulse at five times](pulse-003.html). The lattice starts with a
15° phase difference per plane. The phase winds through an integer number of turns
around the periodic crystal. Neighboring bonds balance each other, so no external
support is needed. A localized initial velocity change is the only drive.
The plot shows the part of the K response that changes sign when we reverse
the kick, divided by the kick amplitude. The unit of distance is one plane spacing.

| Time | Distance of each peak from the kick | Absolute peak per unit kick |
|---:|---:|---:|
| 32 | 15.5 | 0.7952 |
| 64 | 34.5 | 0.7527 |
| 96 | 53.5 | 0.7001 |
| 128 | 72.5 | 0.6548 |

One pulse strengthened the coupling while the other weakened it. The largest
difference between the nonlinear pulse and the linear Fourier prediction was
9.22 × 10⁻⁸ relative to the largest predicted amplitude. The peaks broaden and
decay. Their positions track a packet. They provide no causal speed limit.

We separately excited a single wavelength around each ring and timed the bond and
velocity oscillations using zero crossings. Results below use the larger kick,
10⁻⁴. Halving it changed the reported speeds by less than 2 × 10⁻⁸.

| Planes per wavelength | Phase speed from velocity | Phase speed from K | Predicted speed |
|---:|---:|---:|---:|
| 96 | 0.588887 | 0.588902 | 0.588901 |
| 192 | 0.584105 | 0.584105 | 0.584105 |
| 384 | 0.582858 | 0.582858 | 0.582858 |

All speeds are in plane spacings per simulation time unit. The predicted
long-wavelength limit is **0.582438**. The 384-plane measurement is within
0.073% of that limit. The normalized bond amplitude from opposite bias signs
canceled to recorded precision. At alignment and with K frozen the odd sine
projection was zero. This leaves room for an even response at alignment.

These runs use the exact transversely uniform sector of a nearest-neighbor
diamond crystal. They test propagation along z. They do not simulate arbitrary
3D wave packets. The largest relative mismatch between initial energy and the
sum of final energy and accumulated CLR dissipation was 1.84 × 10⁻¹² or less.
The storage function does not specify the microscopic fate of that loss.

## Where the mode count comes from

For each spatial phase eigenvector, one gradient-shaped combination of the
bonds mixes with that phase. Other combinations relax. The [nine new Lean
results](Dispersion.lean) start from the resulting cubic. In its stable biased
regime they prove that at most one oscillatory pair exists per eigenvector
and that long waves oscillate with squared frequency approaching
λ(b−d/g). Here λ is the graph Laplacian eigenvalue and b−d/g is the relaxed
stiffness per inertia. The graph reduction, source normalization and more
general [finite-graph bound](cb-003.md) are analytic arguments outside Lean.

Global phase rotation leaves all strains unchanged. This protects the zero
frequency of the common rotation. As the wavelength grows, the familiar
acoustic branch becomes gapless. Its K signal is driven by the spatial strain
of that wave. The relaxation rate of an isolated bond remains positive.

At 15° the limiting pole residue is 0.95422 for the prescribed spatially
extended unit velocity impulse and matched midpoint sine readout. At 3,072
planes the analytic pole calculation gives 0.95420. Sizes beyond 384 were
evaluations of the dispersion relation only. An extended drive at fixed local
amplitude has energy proportional to system size. This residue cannot be
interpreted as the response to a fixed-energy point source. A uniform kick
produces no change of strain.

## Independent finite crystals and controls

The finite 3D check used a staggered A–B offset with constant supporting torques.
We differentiated the full nonlinear equations by finite differences, without
assuming the cubic. Only common rotation and total velocity were removed.
At each size we tested 0°, ±15° and 30°. We matched all 2,896 eigenvalues across
the eight cases, with maximum complex error 3.16 × 10⁻¹³. Staggered impulse
transfer errors at four Laplace frequencies were below 6.01 × 10⁻¹³.

| Sites | Living bonds | Oscillatory pairs at each offset | Growing roots at 0°, ±15° | Growing roots at 30° |
|---:|---:|---:|---:|---:|
| 54 | 108 | 53 | 0 | 53 |
| 128 | 256 | 127 | 0 | 127 |

The 30° case crosses the predicted stability boundary near 25.22° and develops
real growing roots. An increased response near this boundary would need to
be distinguished from an instability. The aligned phase waves are marginal
in the absence of site damping.

The positive control added a second inertial layer and living vertical bonds.
All additional bonds used r=7. We drove the original layer and read its mean K.
The two damped angular frequencies were 1.43953 and 1.99503 with absolute
residues 0.06513 and 0.00194. The second response is weak but visible.
The test concerns a seven-variable invariant sector. The added layer is a
specified diagnostic model. No identification with the Foundation gauge slab follows.

## Research decision

A phase bias provides a way to send a signal through K without adding a new
particle. The single-layer model gives no independent branch to promote to a
gravity experiment. A different microscopic model would need to supply an
additional degree of freedom and its real-time dynamics. A low frequency
produced by unstable tuning would not suffice.

The discriminating probe question is whether an independently normalized
observable responds after the ordinary phase and local clock changes have
been accounted for. A useful control would reverse the winding with the kick
held fixed. Any putative K-linear probe signal should reverse along with the
bond response. Ordinary strain sensitivity can also do that, so a calibrated
material response is essential. CB-004 remains a proposal.

## Record

* The [internal review](review-003.md) preceded local study lock
  `c31b7df884db985210791f61194c540e320f6a9d`. The [lock file](receipts/cb-003/lock.json)
  records input hashes and versions. The oscillator model follows Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`.
* The [raw receipt](receipts/cb-003/raw.json) includes all eight finite spectra,
  the projected control generator, 28 free-mode and control traces, and two pulse
  histories. The [summary](receipts/cb-003/summary.json) is recomputed from them.
* The [second run](receipts/replay-003.log) reproduced all four files byte for
  byte on the same machine. The [Lean log](receipts/lean-003.log) reports only
  propext, Classical.choice and Quot.sound. See [reproduction commands](README.md).
