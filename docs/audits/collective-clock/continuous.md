---
doc_id: foundation-collective-clock-continuous-001
version: 1.0.0
last_updated: 2026-12-15
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-collective-clock-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, collective-motion, relaxation, observability]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry or folding changes.
---

# Does the timing signal persist in continuous motion?

The first test used synchronized steps. When we advanced the outside first,
the estimate changed. This follow-up asks whether continuous motion still
contains enough information to recover the speed, and whether ordinary
samples let us read it accurately.

## Technical Details & Receipts

This is a post-run extension prompted by the order control, specified after
seeing the [primary results](collective-clock.json) and before integrating
the continuous system. It leaves the primary decision rules intact.

Use the [same wheel and balanced preparations](protocol.md) on 64 phase
sites. Let all exterior phases, links and probabilities change together
in continuous time. Divide each discrete drift by the time step to get
the corresponding derivative. Set $\nu=1$, $\eta=1/2$ and
$\mu\in\{1/4,1,4\}$. Drive the population derivative directly by the
instantaneous nearest-neighbor generator. Integrate all six cases with
DOP853 and Radau at relative tolerance $2\times10^{-12}$ and absolute
tolerance $2\times10^{-14}$. Both solvers share the equations. No fitting.

Take three exterior samples at $0,H,2H$ for each
$H\in\{1/8,1/32,1/128,1/512,1/2048\}$. Use the known initial design,
both subsequent phase vectors and both subsequent first-rim readings.
This is one additional rim reading compared with the discrete experiment.
Use no hidden inputs or sampling interval in the estimator. Compare exact
solver output and rounding of all new readings to $10^{-6}$. No interval
selection. Archive negative estimates, solver differences and errors.

For any initial observable $u$, estimate $H u'$ by
$2(u_1-u_0)-(u_2-u_0)/2$ and $H^2 u''$ by $u_2-2u_1+u_0$.
First estimate $H\nu$ and $H\eta$ from exterior slopes. Recover the
initial mean by tangent projections. Differentiate the rim and spoke
torques as in [the response identity](../../../Tools/ContinuousRimResponse.lean#L36).
In sample units write $b=H\nu$, $w_j=t(u_j)\cdot m$,
$r_j=e(u_j)\cdot m$, $x_j=K_jw_j$, and

$$
y_j=F'_j+K'_jw_j-K_ju'_jr_j-u''_j/b.
$$

Return $\sum_j x_jy_j/[b\,g(d)\sum_j x_j^2]$ where
$g(d)=2(1-\cos d)/d^2$. Here primes in the estimator formula are
derivatives per sample. Keep all rows and report the maximum absolute
ratio error at each resolution for the explicit solver, the largest
discrepancy to the implicit solver, and the number of nonpositive
estimates. This probes sensitivity without selecting a new pass threshold.
The pointwise theorem requires nonzero observable response. It makes no
claim of noise robustness or exact interpolation from finite samples.
