# The smallest honest EP bridge: a finite-Gibbs executable reference

**Date:** 2026-07-17
**Packet:** `FND-LEAN-MIND-BRIDGES`
**Claim touched:** `LM-EP-LOCAL-LEARNING`
**Result class:** formal theorem instantiation plus Lean-exported, tolerance-checked floating reference
**Architecture rung closed:** **none**

## 1. Verdict first

The repository does not demonstrate a living mind.  It contains a large, unusually
explicit synthesis map and a substantial formal substrate library, but the map's 54
organ rungs are all open, all are marked `synthesis_only`, and none has an attached
artifact.  Language is a downstream `composite` node with no trainable-parameter
contract; it is an interface a future dynamical learner may learn to use, not evidence
of intelligence.

This slice closes a smaller uncertainty beneath that map.  It instantiates the exact
finite-temperature EP theorem on a concrete two-state Gibbs carrier.  Lean exports the
computable spin/loss tables used by that theorem plus convention labels declared beside
them; Python consumes the export rather than carrying a second table.  Its independent floating
evaluator mirrors the declared Gibbs formula, checks a closed covariance oracle, a
parameter finite difference, a centered nudge contrast, a bounded stream of 36 online
writes, and planted negative controls.

That is a mechanical carrier-table link plus checked convention labels.  The labels and
floating evaluator are not generated from the theorem, and Python `math.exp` is not
proved equal to Lean's exact real exponential.  Numeric agreement is tolerance checked;
the result records source hashes, environment metadata and hex-float witnesses.

It does **not** establish conformance of the Rust engine.  The current Rust EP path is a
deterministic finite-depth, zero-temperature settle, whereas the Lean theorem is an
exact expectation over a finite Gibbs ensemble.  Calling those objects equal would be
the semantic smuggling this bridge is designed to prevent.

## 2. Repository state reconstructed from machine records

The authoritative architecture record is
`program/architecture/living_mind.json`, version
`3.5.1-scout-profile-semantic-seal`, with `map_status = synthesis_only`.
Before this slice, `foundationctl check --strict` reported 26 claims, 9 packets,
158 durable events, 18 organs, and 187 Lean nodes.  The Lean registry contained
186 proven nodes and the single explicit assumption
`Foundation.Rung1.K_BKT`.  This slice adds three proven nodes; it does not alter the
assumption.

Two human/generated summaries had already drifted from the raw records:

- `STATE.md` still said 186 nodes (185 proven plus one assumed).
- `generated/program_status.md` and `generated/program_graph.json` still said 142
  events and showed `LM-SEMANTIC-EAR-MOUTH` as `ready_to_fire`; the packet itself is
  `referee_blocked`.

Those semantic launch/control views are owned by the separate integration task and
were not edited here.  Their stale-view failure is preserved, not laundered.

### 2.1 The 18 organs and the 77-interface graph

The table is generated directly from the architecture JSON.  `In` and `Out` under
ports are declared port contracts; `Fan-in` and `fan-out` count the 77 interface
records.  These records specify payload prose, clocks, latency and phase ordering, but
they are not executable trace refinements.

| Organ | Node kind | In ports | Out ports | Trainable contracts | Open rungs | Fan-in | Fan-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| WORLD | boundary | 1 | 2 | 0 | 2 | 1 | 2 |
| BODY | mechanism | 5 | 4 | 1 | 3 | 4 | 10 |
| LEARNING | mechanism | 4 | 2 | 0 | 3 | 3 | 13 |
| EAR | mechanism | 6 | 3 | 1 | 3 | 5 | 7 |
| BINDING | capability | 3 | 1 | 1 | 3 | 3 | 4 |
| RETENTION | capability | 2 | 1 | 0 | 3 | 2 | 3 |
| SEPARATION | capability | 3 | 1 | 1 | 3 | 3 | 5 |
| MOUTH | mechanism | 4 | 4 | 1 | 3 | 4 | 6 |
| WIRE | mechanism | 4 | 2 | 1 | 3 | 4 | 2 |
| N2 | candidate implementation | 8 | 1 | 1 | 4 | 7 | 3 |
| TEMPORAL | capability | 5 | 3 | 1 | 3 | 4 | 4 |
| ARCHIVE | mechanism | 6 | 2 | 1 | 3 | 5 | 3 |
| HOMEOSTAT | mechanism | 5 | 1 | 1 | 3 | 5 | 4 |
| THOUGHT | capability | 12 | 3 | 1 | 3 | 9 | 3 |
| AGENCY | capability | 9 | 3 | 1 | 3 | 7 | 7 |
| LANGUAGE | composite | 7 | 1 | 0 | 3 | 7 | 1 |
| PI | deployment | 1 | 1 | 0 | 3 | 1 | 0 |
| ANALOG | deployment | 4 | 1 | 0 | 3 | 3 | 0 |

Aggregate inventory:

- 77 interface records across 6 declared clocks: 52 same-epoch deliveries and 25
  next-epoch deliveries; all 25 feedback wires use the latter;
- 89 input-port declarations, of which 87 are required, and 36 output ports;
- 12 trainable-parameter contracts;
- 54 experiment rungs: 54 open, 54 `synthesis_only`, 0 attached artifacts;
- only 7 rungs name any packet at all;
- 6 declared exogenous channels;
- 5 capability profiles with 9, 7, 0, 7 and 9 bindings respectively.  Four
  profiles explicitly use an external controller and disclaim autonomy.  The profile
  that claims an autonomous candidate has no bindings, so it is not an executable
  system declaration.

Thus “18 organs” counts boundaries, capabilities, a candidate implementation, a
composite and deployment targets alongside mechanisms.  It must not be read as
18 implemented cognitive mechanisms.

### 2.2 The open ladder and its buried assumptions

The architecture itself registers ten coverage-frontier gaps.  Their most important
unpaid assumptions are:

| Gap | Assumption currently doing unpaid work | Missing observable or gate |
|---|---|---|
| runtime learning | exact Gibbs settle; scheduler purity; information locality | same-object gradient and scheduler trace |
| stability/plasticity | changing couplings preserves useful basins; bounded capacity growth | frozen non-IID learn/retain/capacity curve |
| world/action loop | actions matter; feedback is actually consumed | intervention effect and viability delta |
| value modulator | goals/rewards and a global teaching signal are legally available | typed provenance, locality and wrong-sign control |
| working context | correlation is task-readable memory | active write/read success across delay |
| amplitude/driven body | phase-only dynamics suffice; persistent motion is free | drive/work/amplitude state and first-law account |
| causal coherence | coherence causes advantage rather than tracking it | matched coherence intervention |
| thermodynamic accounting | entropy surrogates are interchangeable; ordering is free | open-system work, heat and entropy-production ledger |
| scale/substrate transfer | the same equation implies transfer without retuning | dimensionless held-out size/hardware law |
| resource scaling | settling/transduction are cheap and baselines competitive | wall-plug energy-delay-memory benchmark |

Cross-cutting semantic gaps are also visible in the 77 interfaces: payload
representations are strings rather than types shared with Rust or Lean; clock and phase
fields are static declarations rather than checked traces; most promotion gates have
no quantitative budget; and PI/ANALOG are output sinks with no returned deployment
evidence.  A rich wiring diagram is valuable, but it is not the wired machine.

## 3. Runtime audit: why the tempting bridge is invalid

The current `lattice_engine/src/parallel.rs` path has useful ingredients, but they do
not realize `finiteTempEP`:

1. `ep_settle_probe` performs deterministic gradient descent to a tolerance, plateau,
   or maximum iteration count.  It returns only `(iters, max_drift)`, erasing which exit
   occurred.  Residual evidence is not carried into the write transaction.
2. `finiteTempEP` differentiates an exact finite-Fintype Gibbs expectation.  No theorem
   or certificate maps the deterministic settle endpoint distribution to that Gibbs
   ensemble.
3. The normal runtime has EP disabled by default.  Repository searches find
   `set_ep_config` and `set_ep_targets` activation in tests and `src/bin/ep_parity.rs`,
   not in the production training path.  The parity binary bypasses parts of the
   integrated scheduler and projected update transaction.
4. `ep_grounded_lambda2` calls the shared full active-graph weighted Fiedler routine,
   not the minimum eigenvalue of the clamped free-node Hessian required by the named
   grounded contract.  On a unit three-node path, the full Laplacian's first positive
   eigenvalue is 1, while grounding one endpoint gives
   `(3 - sqrt(5))/2`, approximately 0.382.  They are different observables.
5. The shared spectral helper takes absolute effective weights and uses a fixed
   30-iteration power routine without a residual certificate.  It can therefore erase
   sign information and return an estimate without a proof interval.
6. `N*` is computed after the free settle and is telemetry; it neither governs nor
   certifies the free and signed settle depths that produced the contrast.
7. Reciprocity is protected by a debug assertion, while the projected `K_fast` update
   clamps and skips non-finite candidates.  The existing Lean real-arithmetic state
   machine does not refine these f32 branches.
8. A mixed-sign parity fixture is outside the current nonnegative
   `EngineEnergySnapshot` carrier, so passing it cannot witness that refinement.

The parent runtime working tree was read only and already contained unrelated local
changes.  No runtime bytes are registered by this slice and no Rust conformance claim
is made.

## 4. Selected vertical slice and mathematical contract

Let the finite state be `i in Fin 2`, with

```text
s(0) = -1,  s(1) = +1
u(K,i) = K s(i)
L_t(i) = 0 if i=t, otherwise 1
p_K(i) = exp(beta u(K,i)) / sum_j exp(beta u(K,j)).
```

Because `d u(K,i)/dK = s(i)` state by state, the exact finite-Gibbs derivative is

```text
d/dK E_K[L_t] = beta Cov_K(L_t, s)
                = - d/dlambda E_{u(K)-lambda L_t}[s] at lambda=0.
```

`Foundation.Rung0.binaryCoherence_hasDerivAt` proves the locality premise.
`Foundation.Rung0.binaryFiniteTempEP` instantiates the existing general theorem on
this exact carrier.  `Foundation.Rung0.binaryReferenceTables` proves the table exported
to Python.  The floating reference independently uses the closed two-state identity

```text
beta Cov(L_t,s) = -2 beta s(t) p_K(t) (1-p_K(t)).
```

For finite positive `lambda`, it computes the centered approximation

```text
g_lambda = (E_{u+lambda L_t}[s] - E_{u-lambda L_t}[s]) / (2 lambda).
```

The Lean theorem identifies the derivative at zero; it does **not** assert that a
particular finite nudge is exact.  The fixed numeric ladder checks expected
second-order convergence on four declared reference configurations.

The bounded reference write is

```text
K_next = clamp_[lower,upper](K - eta g_lambda),
```

with positive finite decoded `beta`, `lambda` and `eta`, and ordered bounds.  Lean
proves the real-valued lower and upper projection bounds.  The Python adapter rejects
non-finite source values before applying the same formula.

## 5. Fixed runtime experiment and selection disclosure

The committed program has deterministic control flow, no RNG, and one fixed runtime
arm.  There was no prior preregistration receipt, so development-time selection of the
constants and thresholds is **unrecorded**, not falsely reported as zero.

- analytic fixtures cover both targets, positive and negative `K`, a near-uniform point,
  and a moderately saturated point; the primary fixture is `beta=0.8`, `K=0.37`,
  target state 1;
- nudge ladder: `0.1, 0.05, 0.025, 0.0125`;
- independent centered parameter finite difference: `h=1e-6`;
- stream configuration: `eta=0.35`, bounds `[-2,2]`, nudge `0.025`;
- target stream: twelve 1s, twelve 0s, twelve 1s;
- runtime arm count one; no seeds, stochasticity or runtime arm selection.

The passing run reports:

- covariance gradient `-0.36690349409989154`;
- parameter finite difference `-0.3669034940867455`;
- centered-nudge error ratios `3.9989, 3.9997, 3.9999` on successive halvings;
- block loss improvements `0.3795, 0.3321, 0.3404`;
- 36 of 36 ascent-sign mutant writes increase the current loss;
- forced rail cases clamp to `-2` and `+2`, while the unclamped mutant escapes to
  `-5.4` and `+5.4`;
- the Lean-emitted manifest hash is recorded in every passing JSON result, together
  with Lean/Lake versions and hashes of the module, theorem source, exporter,
  checker, toolchain pin and Lake dependency lock.

Thirty-six sequential adaptations demonstrate only a bounded online update on a
two-state task.  They do not measure retention after interference, capacity growth,
autonomy or continual learning in the usual scientific sense.

## 6. Negative controls

The certificate is required to kill:

- full estimator variants with swapped phase sign, a missing factor of two, a one-sided
  phase, and the loss outside the energy; every variant is run through all analytic
  oracle fixtures rather than post-hoc negating a passing scalar.  The declared rule
  is cohort rejection (at least one tight fixture must fail); the output matrix exposes
  that the one-sided variant passes the near-uniform fixture but fails the others;
- constant loss, whose correct contrast is zero;
- a parameter-independent energy, whose correct parameter gradient is zero;
- ascent instead of descent on the fixed stream;
- forced upper/lower rails and an unclamped-write mutant;
- zero/negative beta, zero/infinite nudge, zero/negative learning rate, NaN beta,
  equal/reversed/non-finite bounds, and a non-finite parameter or gradient.

These controls distinguish the mechanism's algebra from “some update happened.”  They
do not substitute for the later same-object Rust nulls.

## 7. Registered evidence and honest boundary

The evidence cohort is:

- `Foundation/Rung0_Substrate/FiniteGibbsEPReference.lean`;
- `certs/finite_gibbs_ep/EmitFiniteGibbsSpec.lean`, which serializes the computable
  tables directly from the imported Lean definitions;
- `certs/finite_gibbs_ep/finite_gibbs_ep_cert.py`;
- the literal certificate invocation in `ci/check.sh` before the known stale program
  view gate;
- the updated `LM-EP-LOCAL-LEARNING` claim and
  `FND-LEAN-MIND-BRIDGES` packet records;
- regenerated `generated/registry.yaml` and a `foundationctl` artifact receipt.

Authored-cohort validation, before the artifact receipt was appended:

| Command | Result |
|---|---|
| `lake build Foundation` | PASS, 8,543 jobs |
| `lake env lean --run Tools/GenViews.lean` | PASS, 190 nodes; proven basis allowlisted, no `sorry`, rung-clean |
| `python3 certs/finite_gibbs_ep/finite_gibbs_ep_cert.py` | PASS with `FINITE-GIBBS-REFERENCE-PASS` |
| `./foundationctl check --strict` | PASS: 26 claims, 9 packets, 159 events, 18 organs, 190 Lean nodes |
| `bash ci/check.sh` | expected baseline FAIL after the new certificate passes: stale `generated/program_status.md` and `generated/program_graph.json` |
| focused `test_committed_program_is_strictly_valid` | expected baseline FAIL: test hard-codes 186 nodes; registry now has 190 (it already failed at the pre-slice 187) |

The two baseline failures are outside this packet's leased scope and touch the active
semantic integration surface.  They are preserved for a coordinated handoff.

This cohort proves the finite-Gibbs theorem instantiation, mechanically shares its
carrier tables with a floating evaluator, and tolerance-checks that evaluator against
analytic fixtures.  It does not prove exact-real Python conformance, sparse/f32
equivalence, deterministic-settle equivalence,
scheduler trace, projected reciprocal Rust transaction, retention protocol, language
learning, autonomous agency, or living mind.  All 54 architecture rungs remain open.

## 8. Next uncertainty-reducing rung

Do not make the reference larger.  The next defensible runtime rung is a clean,
receipted projected reciprocal update transaction:

1. archive exact Rust source bytes from a clean candidate;
2. type settle exits as tolerance, plateau or maximum and carry residuals;
3. replace the full-graph spectral name with the actual clamped free Hessian operator,
   with a residual/error interval;
4. make `N*` govern or validate each measured settle rather than report afterward;
5. validate finite configuration, non-finite branches, f32 projection and symmetric
   half-edge writes against a small Lean state-machine contract;
6. exercise that transaction through the integrated scheduler with overlay and
   wrong-sign mutations.

Only after those objects agree should a task-level continual-learning experiment be
allowed to use the theorem as mechanistic evidence.  The heap has yielded one working
gear, not a god.
