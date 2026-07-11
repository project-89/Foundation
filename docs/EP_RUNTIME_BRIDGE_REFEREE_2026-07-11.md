# EP runtime bridge fresh referee — 2026-07-11

**Scientific candidate:** `48f0fe1acffde5b2bf38f801f2f5c890bf49cd6b`  
**Author handoff tip:** `23eebac288c0df5c676ae1283b1317078f9382ea`  
**Verdict:** **PASS**, narrowly for the first formal contract  
**Review kind:** design  
**Independence:** fresh-context same-model procedural separation; not independent
Rust translation validation, empirical replication, or a security audit.

## Decision

The candidate is fit to integrate as a small conditional kernel contract. It does
not establish Rust conformance, finite-depth EP parity, certified settling, or a
working learning system, and it repeatedly says so in the theorem comments, node
titles, and companion document. That negative scope is load-bearing to this PASS.

The strongest object-identity trap is handled correctly. Foundation's current
`kuramotoEnergy` double-sums ordered pairs without a factor of one half, whereas
the runtime probe uses one neighbor sum per site. The candidate introduces a
separate dynamics normalization `K_Lean = K_runtime / 2` and proves the resulting
real, dense, reciprocal drift identity. It does not reuse the value-preserving
primitive `Coupling` decoder as though those two objects were identical.

The candidate also refuses two tempting theorem-strength inflations:

- the centered finite-time result is only an exact decomposition into nominated
  gradient, finite-nudge error, and finite-settle error, plus an elementary
  `1 / nudge` amplification bound under explicit per-sign observable errors;
- the scheduler declarations are a desired typed specification, not a theorem
  that `HighPerfLattice` implements it.

The committed Rust defects found during review remain defects rather than becoming
Lean conclusions. In particular, the source method called
`ep_grounded_lambda2` computes a full active-graph Fiedler value without the clamp
mask; the three-node-chain counterexample in the candidate document is valid.
The resulting `N*` is telemetry, is not used to govern the three settles, and does
not certify a tolerance, plateau, or maximum-iteration exit. Nothing in the new
Lean file claims otherwise.

## Checklist adjudication

| Referee question | Result |
|---|---|
| Is the exact Rust source object identified? | **PASS for provenance disclosure.** The document names modifying commit `902f837`, committed `parallel.rs` blob `ac62d4f3`, committed `fields.rs` blob `514a5eed`, and separately names the dirty working blobs as non-evidence. Machine translation validation remains open. |
| Is there a real engine-to-Foundation object theorem? | **PASS, narrow.** The carrier map and reciprocal dense-real drift normalization are explicit. Sparse CSR assembly, active ranges, reverse-edge totality, `f32`, buffer selection, and timestep execution are explicitly adapter obligations. |
| Is `finiteTempEP` smuggled into deterministic finite-depth Rust? | **PASS.** It is not used. The proposed zero-temperature/envelope link, finite-nudge remainder, settle receipt, branch stability, floating-point error, and projected update remain open. |
| Are settle/max-depth loopholes hidden? | **PASS.** Tolerance, plateau, and maximum-iteration exits are distinguished in prose; no convergence theorem or `N*` node is added. |
| Is the scheduler theorem about actual Rust transitions? | **PASS only as a specification.** The declarations construct canonical safe states and prove their field values. Rust transition/refinement is expressly not asserted. |
| Are trainable/frozen blocks stated honestly? | **PASS for the first contract.** Measurement freezes every declared parameter block; update permits only `energyFast`. This says nothing yet about actual interleaving, projection, NaN skipping, fused Shannon/CLR writers, or later topology writers. |
| Are node titles no stronger than propositions? | **PASS.** Every runtime-sounding node carries `CONDITIONAL`, `CONTRACT`, or an explicit non-conformance/engine-parity exclusion. |
| Does the exact file elaborate? | **PASS.** Independent `lake env lean Foundation/Rung0_Substrate/EngineRuntimeBridge.lean` exited zero. |

## Concrete findings that remain open

These are not candidate misrepresentations, so they do not overturn the narrow
PASS. They are hard boundaries on all downstream use.

1. **The scheduler safety theorem is definitional, not temporal.**
   `epMeasurementState_safe` proves facts about the value returned by
   `epMeasurementState`; it does not prove a transition invariant, ordering relation,
   or trace simulation. A later adapter must model the actual free / plus / minus /
   update transition and show no writer interleaves.

2. **Frozen is not inactive.** The scheduler records `naturalFrequency` as a frozen
   parameter block, but has no activity fields for omega, noise, gauge,
   `alpha_inter`, replay, listen, or question drive. A frozen nonzero field is not
   the same proposition as a field absent from probe drift. The companion document
   correctly leaves every such exclusion to the Rust refinement; the current
   scheduler node must not be cited as proving them.

3. **Positive finite nudge is not carried by the contrast type.**
   `centeredFiniteEP_decomposition` accepts any real `nudge`; at zero, Lean's total
   division leaves a true bookkeeping identity but no meaningful centered estimator.
   The actual error bound correctly assumes `0 < nudge`. A concrete measurement
   certificate must make finite positive beta a well-formedness condition rather
   than relying on convention.

4. **The update is not yet the runtime update.** Rust applies per-half-edge
   `apply_dk_fast`, silently skips nonfinite deltas, clamps into public bounds, and
   then enters the fused writer schedule. That is a projected/guarded update, not
   the unconstrained real gradient step. Reverse-edge totality is also not a
   release-mode premise: the field check is a `debug_assert`, and missing reverse
   edges are skipped. No new theorem covers these branches.

5. **The source receipt is prose, not a translation-validation artifact.** The exact
   commit/blob disclosure is good enough for this abstract-contract review. It is
   not a content-addressed Foundation import or an executable decoder/simulation
   proof. The next packet must pin clean source bytes, archive/record their
   provenance, and make the sparse/f32 adapter machine-checkable.

6. **Generated registry integration is pending.** The author intentionally did not
   refresh `generated/registry.yaml`. `foundationctl check --strict` therefore still
   reports the pre-integration count of 173 nodes even though seven declarations
   elaborate in the candidate. The integrator must regenerate the registry and run
   the full `bash ci/check.sh` gate; this referee did not mutate generated files from
   a report-only lease.

## FATAL boundary for later claims

This PASS becomes inapplicable immediately if any downstream record says that these
nodes prove one of the following:

- committed or dirty Rust refines `EngineEnergySnapshot` or `EPSchedulerState`;
- the finite Gibbs derivative `finiteTempEP` is the exact deterministic finite-depth
  engine update;
- plateau or maximum-iteration exit is an equilibrium receipt;
- the current full-graph Fiedler value is the grounded free-Hessian minimum
  eigenvalue;
- the current `N*` is a certified or enforced settle depth;
- field reciprocity, reverse-edge pairing, finite positive configuration, or
  projected update semantics hold in release Rust; or
- these algebraic nodes establish behavioral learning, temporal credit, language,
  or continual intelligence.

Any such promotion requires a fresh candidate and fresh referee.

## Validation

On clean handoff tip `23eebac` with scientific parent `48f0fe1`:

- `git diff --check 411f45e..48f0fe1` — PASS.
- `lake env lean Foundation/Rung0_Substrate/EngineRuntimeBridge.lean` — PASS.
- `./foundationctl check --strict` — PASS: 26 claims, 9 packets, 50 events,
  18 organs, 173 currently generated Lean nodes.
- Exact committed Rust source and dirty-working-blob identities in the companion
  document were cross-checked against the Wayfaring repository.

The candidate may integrate. Registry refresh and full CI are integrator gates, not
evidence that the open Rust-refinement obligations have closed.
