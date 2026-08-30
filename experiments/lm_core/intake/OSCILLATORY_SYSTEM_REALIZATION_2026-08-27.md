# Oscillatory System Realization research program

**Status:** preregistered architecture and formal-research intake; no execution authority  
**Date:** 2026-08-27  
**Program key:** `OSCILLATORY-SYSTEM-REALIZATION`  
**Primary domain:** formal foundations / dynamical systems  
**Inert backlog record:** `RSCH-5f2932d5c9d0881f12e7`  

## 1. Purpose

This program asks whether the Foundation system can be tied to its declared primitive substrate by
one checked realization chain:

```text
oscillators + coupling
  -> reciprocal gradient dynamics + directed current
  -> CLR adaptation + task-learning bridge
  -> binding, settling, and readout
  -> protected memory + NPD/Fold hierarchy
  -> stable retrieval and coherence authorization
  -> capital-legal commit or exact rollback
  -> checked runtime receipt
```

The program has two deliberately separate capstones.

1. **Receipt soundness:** a concrete runtime receipt that passes an executable validator inherits
   the already-proved dynamics, learning, memory, hierarchy, retrieval, recovery, and transaction
   guarantees.
2. **Primitive generation:** stated primitive conditions themselves generate a valid realization
   and receipt, rather than requiring the load-bearing bridges to be supplied externally.

The first capstone is intended to be achievable without pretending that the second has been
established. The second contains the strongest scientific claim and remains open.

## 2. Frozen claim boundary

### OSR-C1 — checked-receipt soundness

Define layered realization records and a validation predicate over raw runtime evidence. Prove that
validation entails, at minimum:

- conformance to the declared oscillator and coupling state;
- conformance to the reciprocal/directed dynamics decomposition;
- CLR conformance for the coupling update on its stated slice;
- task-directed learning only under an explicit EP or alternative task-gradient witness;
- protected-readout preservation or exact rollback;
- NPD/Fold mass, provenance, error, frontier, and exact-archive guarantees;
- stable retrieval/authorization under the proved error and slack budgets;
- nonnegative chosen physical-capital production for accepted transitions, or exact rollback;
- causal binding to immutable runtime inputs, source, executable identity, and outputs.

This is a conditional soundness theorem. It does not assert that any current runtime passes.

### OSR-C2 — primitive-generation capstone

State the stronger theorem shape:

```lean
PrimitiveConditions initialState ->
  Exists fun realization : OscillatorySystemRealization =>
    Exists fun receipt : realization.RuntimeReceipt =>
      realization.validate receipt = true
```

No theorem with this meaning may be registered until all assumptions presently carried by the
realization record have either been derived from the primitive dynamics or remain visibly present in
`PrimitiveConditions`. Moving a bridge premise into a differently named structure does not close it.

## 3. Custody and prerequisites

The intake is authored from clean canonical Foundation `main` at commit
`2f29c3af3604924ecd76f82ce35a75c2c3e13741`.

The following completed donors are mathematical prerequisites but were not ancestors of that main
commit at intake time:

- NPD-Fold derived-chain donor `603860d8f090fcc70aacb46feb7e8bcf4f9e778f`, tree
  `812d735526777c2e567028e25156e7fc521f54c9`;
- corrected Fold-runtime-law donor `8a95d8447531162462ffc5cdab760037891e9622`, tree
  `534fbe11b436583911fcbc869a9f318f617c009c`.

Implementation must begin from a clean commit containing the intended versions of both donors, or
from a clean derived branch that composes them without collision. The intake does not authorize
merging those donors or moving `main`.

Completed R35 outcomes, later empirical outcomes, or desired marketing claims may not be used to
change the frozen theorem statements after work starts. Any revision requires a new versioned
preregistration with an explicit diff.

## 4. Layered realization objects

The implementation should use composable records, not one record that stores its own desired
conclusions.

### 4.1 `OscillatorySubstrateRealization`

Bind a concrete state space to sites, oscillator phases/amplitudes, coupling, trajectories, time,
and the exact reciprocal/antisymmetric decomposition. Distinguish continuous dynamics from a
discrete integrator and expose the integrator error budget.

### 4.2 `OscillatoryLearningRealization`

Bind the actual coupling update to CLR parameters and state. Bind task-directed change separately to
a finite-temperature EP receipt, another proved gradient witness, or an explicit unclosed premise.
CLR descent of its own von Mises potential is not by itself a task-learning theorem.

### 4.3 `OscillatoryComputationRealization`

Bind transduction, clamps, settling, basin/winner selection, and decoding. Separate convergence to a
critical set from convergence to the intended basin. Carry deterministic tie-breaking and winner
margin/error budgets.

### 4.4 `OscillatoryMemoryRealization`

Bind protected readouts, addressed memory, NPD component/coarsening witnesses, Fold nodes, exact
archive provenance, and recursive recovery. Approximate summaries must never be used as substitutes
for exact archived leaves.

### 4.5 `OscillatoryCapitalRealization`

Choose concrete phase-integrity and structural-richness observables. Bind their product to the
capital ledger and state the exact premises under which a flow or discrete transition is legal.
Task fit, current, residual power, Fiedler connectivity, coherence power, and Shannon information
remain distinct unless a named theorem or bridge witness relates them.

### 4.6 `OscillatoryRuntimeReceipt`

Carry raw identifiers, source and executable digests, state arrays, coupling data, integration
parameters, clamps, observations, update deltas, cluster maps, Fold/archive references, candidate
scores, decision data, and transaction boundaries. Validation must compute correspondence and
invariants. It must not accept fields that merely assert the final guarantees.

## 5. Gap ledger

| ID | Gap | Required closure or honest boundary |
|---|---|---|
| OSR-G1 | Graph/effective-dimension emergence | Prove a restricted crystallization theorem, or accept topology only through an explicit receipt. The refuted local `z=4` claim must not be revived. |
| OSR-G2 | Numerical-flow conformance | Prove exact correspondence or a finite-horizon error bound between the executed integrator and formal dynamics. |
| OSR-G3 | CLR runtime binding | Bind measured phase alignment and runtime `eta`, `r`, and coupling update to the kernel CLR equation. |
| OSR-G4 | Task-gradient bridge | Bind actual loss, clamps, ensemble/sampling conditions, and update contrast to finite-temperature EP or another proved gradient rule. |
| OSR-G5 | Intended-attractor selection | Prove or receipt-bind landing in the intended winner basin; critical-set convergence alone is insufficient. |
| OSR-G6 | Transduction and semantics | Bind input/output encoding and readout correctness. Universal semantic value remains empirical. |
| OSR-G7 | Directed-current accounting | Keep the antisymmetric nonpotential sector separate and prove its budget/compatibility law. |
| OSR-G8 | Task-fit to capital | Prove a named bridge from the accepted task transition to the chosen physical capital, or reject/rollback. |
| OSR-G9 | Runtime NPD/Fold conformance | Validate actual clustering, quotient, error, frontier, provenance, and archive evidence against the formal structures. |
| OSR-G10 | Streaming temporal credit | Prove a bounded carry law for the intended horizon or leave cross-block temporal credit explicitly open. |
| OSR-G11 | Concrete runtime custody | Authenticate code, interpreter/toolchain, immutable inputs, state transitions, outputs, and transaction boundary. |

## 6. Work plan and stopping gates

### Phase 0 — collision and dependency integration audit

- Verify a clean base containing the intended NPD-Fold and Fold-runtime theorems.
- Produce an exact declaration/import map and identify duplicate bridge predicates.
- Stop on semantic collision; do not resolve it by silently choosing the desired theorem.

### Phase 1 — realization interfaces

- Implement the six layered records and a top-level `OscillatorySystemRealization` bundle.
- Add hostile examples showing that omitted bridge fields would make the capstone false.
- Do not import runtime code or claim current-runtime conformance.

### Phase 2 — executable receipt validation

- Define raw receipt schemas and validation predicates.
- Prove validator soundness for each layer.
- Distinguish exact equalities from certified numerical bounds.

### Phase 3 — conditional end-to-end capstone

- Compose layer soundness into `validRuntimeReceipt_sound` or an equivalently scoped theorem.
- The conclusion must include exact fallback/rollback and archive recoverability.
- Audit every public theorem's axioms and every bridge premise appearing in the capstone.

### Phase 4 — first concrete realization

- Select the smallest finite reciprocal oscillator runtime with fixed transduction, finite-temperature
  EP, protected memory, and a checked NPD/Fold receipt.
- Freeze its code, parameters, data, numerical tolerances, and failure criteria before execution.
- A passing run establishes only that concrete realization.

### Phase 5 — primitive-generation research

- Attack OSR-G1, G5, G6, and G10 as separate prospective programs.
- Promote OSR-C2 only when the realization witness is constructed rather than assumed.

## 7. Acceptance and falsification rules

OSR-C1 is accepted only when:

- validation is executable over raw evidence;
- the capstone derives its conclusions rather than storing them in a receipt;
- a hostile review fails attempts to remove each load-bearing bridge;
- at least one concrete receipt passes without manual theorem-side substitution;
- exact rollback/fallback is proved for every rejected or indeterminate transition.

OSR-C1 is not accepted if the validator trusts a caller-supplied conclusion, if runtime identity is
unbound, or if approximate numerical evidence is rewritten as exact equality.

OSR-C2 is falsified in any proposed regime by a valid counterexample in which the primitive
conditions hold but no required realization can exist. A failed regime narrows the theorem; it must
not be erased by adding its desired conclusion as a new premise.

## 8. Scientific boundaries

This program does not preregister or claim:

- that current Python, Rust, or device runtimes satisfy the realization;
- that graph topology, dimension, semantic representations, or correct readouts universally emerge;
- that directed nonreciprocal dynamics possess CLR's scalar potential;
- that CLR potential descent alone improves a task loss;
- that finite-temperature EP proves zero-temperature or arbitrary streaming learning;
- that convergence to a critical set selects the intended attractor;
- that task fit equals oscillator coherence capital;
- that coherence power equals current, residual power, Fiedler connectivity, or Shannon information;
- that Fold summaries reconstruct exact leaves without provenance and an archive;
- that NPD/Fold quotient algebra proves runtime clustering conformance;
- arbitrary-text, larger-model, cross-domain, hardware-latency, or scaling transfer;
- that OSR-C2 is established merely because OSR-C1 is established.

## 9. Initial module plan

Suggested new paths, subject to the Phase-0 collision audit:

```text
Foundation/Rung0_Substrate/OscillatorySubstrateRealization.lean
Foundation/Rung0_Substrate/OscillatoryLearningRealization.lean
Foundation/Rung0_Substrate/OscillatoryComputationRealization.lean
Foundation/Rung0_Substrate/OscillatoryMemoryRealization.lean
Foundation/Rung0_Substrate/OscillatoryCapitalRealization.lean
Foundation/Rung0_Substrate/OscillatoryRuntimeReceipt.lean
Foundation/Rung0_Substrate/OscillatorySystemRealization.lean
```

The top-level module should import the layers and own only their composition. It should not become a
second implementation of CLR, EP, NPD, Fold, winner stability, or transaction semantics.

## 10. Validation requirements

- direct elaboration and individual target build for every new Lean module;
- normal `Foundation.lean` root import;
- artifact-cleared cold rebuild;
- public-theorem axiom audit;
- no `sorry`, `admit`, new `axiom`, or `unsafe` in the new surface;
- `git diff --check`;
- executable receipt-validator hostile tests;
- independent hostile review of circular receipts, vacuous structures, hidden runtime assumptions,
  reciprocal/directed conflation, task/capital conflation, incorrect attractor claims, exact/approximate
  confusion, provenance loss, and rollback incompleteness.

The program begins only from a clean, explicitly identified base. Intake registration itself does
not authorize implementation, experiments, publication, theorem registration, or mutation of
canonical `main`.
