# Exact-Twist Gradient and Pointwise Flow Conjugacy — Fresh Formal Review (2026-08-13)

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0014` at source commit
`ee2fd95ed1ed4399d99c5bfd719d4bda4feee245`, submitted by event
`20260813T075753Z-LM-CORE-RIG-decision-0fbb0b036958` and handed off at exact branch tip
`8c5006f7b16987ca56ca35cc2260673a8c56fcbe`.

The accepted result is only the exact real-lift U(1) differential identity and the two directions
of **pointwise** negative-gradient flow conjugacy. It grants no global-flow, solution-existence,
uniqueness, convergence, stability, discretization, runtime, readout, SU(2), non-abelian,
integration, claim, capability, promotion, or rung credit.

## Independence and custody

- Author/integrator: `codex-sol`. Fresh referee: `fresh-lm-core-software-referee`, the
  packet-assigned `built_rig_referee`; this referee is neither author nor adjudicator.
- Review began read-only from the clean submitted tip `8c5006f`. Source commit `ee2fd95` is an
  ancestor of that tip and changes only `Foundation/Rung0_Substrate/GaugeRooting.lean`.
- The submitted source seal matches Git exactly: blob
  `315d3f4f05472777942321f508ba41aed07f07b1`, 15,886 bytes, SHA-256
  `c9d379a713e1171fdd0f88dd72e71e684e5008fda4033c8f7ef6530d2463198f`.
- The submission event names exactly the three declarations reviewed below. All-ref history
  searches found their sole introduction at `ee2fd95`; no prior duplicate theorem was found.

## Load-bearing proof audit

### Differential identity

`twistedBondEnergy_exactTwist_hasGradientAt` does not postulate or unfold a competing gradient. Its
proof first obtains the accepted `kuramoto_hasGradientAt J (phi-chi)`, composes its derivative with
the sitewise translation `psi ↦ psi-chi` through `hasFDerivAt_sub_const`, and then transfers that
derivative to the actual twisted energy using the already accepted, pointwise-for-all-`psi`
identity `twistedBondEnergy_exactTwist_eq_shifted_kuramoto`. The generated proof term retains both
`kuramoto_hasGradientAt` and `twistedBondEnergy_exactTwist_eq_shifted_kuramoto`; the energy identity
is therefore differentiated rather than merely cited in prose.

The theorem quantifies over arbitrary finite real `J` and introduces no symmetry, connectivity,
nonzero-coupling, or hidden regularity premise.

### Forward and reverse pointwise flow

`exactTwist_negativeGradient_to_kuramoto` starts from a derivative whose velocity is the negative
gradient of the **actual** exact-twist energy. It load-bearingly rewrites that gradient with the
certified differential theorem before applying constant subtraction. The exact orientation is
`Delta_ij = chi_i-chi_j`, translated coordinate `phi-chi`, and velocity
`-kuramotoGrad J (phi-chi)`.

`kuramoto_negativeGradient_to_exactTwist` likewise rewrites the actual twisted-energy gradient at
`psi+chi`, reduces `(psi+chi)-chi` to `psi`, and applies constant addition. It is not circular and
does not replace the target flow by a newly defined look-alike.

Both statements use `HasDerivAt` at one named time. Neither quantifies a global solution or asserts
existence, uniqueness, convergence, stability, or numerical/runtime equivalence. No observable is
mentioned; the docstrings explicitly require a separate factorization theorem before any readout
equivalence can be claimed.

## Independent formal checks

- Direct `lake env lean Foundation/Rung0_Substrate/GaugeRooting.lean`: **PASS**.
- `lake build Foundation.Rung0_Substrate.GaugeRooting`: **PASS**, 8,502/8,502 jobs; only inherited
  deprecation warnings from `Kuramoto.lean`.
- Fresh `#print axioms`: each of the three theorems depends on exactly `propext`,
  `Classical.choice`, and `Quot.sound`; each corresponding `NodeMeta` is axiom-free.
- `git diff --check ee2fd95^ ee2fd95`: **PASS**.

## Hostile mutations

Five independent mutation files were compiled against the sealed candidate. Every one failed at
the intended type seam, rather than at import or tool setup:

1. reversing the exact twist to `chi_j-chi_i` while retaining `phi-chi`;
2. replacing the translated gradient argument by `phi+chi`;
3. omitting the translation and using `kuramotoGrad J phi`;
4. changing the forward-flow velocity from negative to positive `kuramotoGrad`;
5. attempting to turn the exact energy identity into equality of an arbitrary, non-gauge-covariant
   readout at `phi` and `phi-chi`.

The first four establish that orientation, translation, and flow sign are load-bearing. The fifth
does not claim a metatheoretic non-derivability result; it records the concrete scope guard: the
accepted identity supplies no arbitrary-readout equality.

## Disposition

The three declarations are kernel-clean, non-duplicate, genuinely rooted through the actual
twisted-energy gradient, bidirectional at the stated derivative point, and scoped exactly to what
they prove. A distinct trusted adjudicator may adjudicate `LMFORMAL-0014`. No broader conclusion is
authorized by this PASS.
