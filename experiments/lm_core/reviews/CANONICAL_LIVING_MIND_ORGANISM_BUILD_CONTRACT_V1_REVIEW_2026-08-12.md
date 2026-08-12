# Canonical Living Mind organism build contract v1 — fresh architecture review

**Verdict:** `FATAL`

**Review kind:** `built_rig` (static architecture/build-contract review only)

**Reviewed submitted HEAD:**
`6847a557be704518e07c5d1c66f580277f27ecea`

**Reviewed submitted tree:**
`ff972da6e36ad17f825cc14863289c8acec80b48`

**Source-only contract commit:**
`9d63492e5d01cbd99d796cb56d5dafe8b38b7586`

**Contract:**
`experiments/lm_core/protocols/CANONICAL_LIVING_MIND_ORGANISM_BUILD_CONTRACT_V1.md`

**Contract SHA-256:**
`4abb0df9d04c8a9e1069ca2cbde7ada6cc09883f297882eeac9b462039f69a73`

**Bound work item:** `LMWORK-0030`

**Bound submission event:**
`20260812T013322Z-LM-CORE-RIG-decision-5f8a95ced1df`

**Referee session:**
`20260812T015001Z-fresh-lm-core-software-referee-c6972a93`

## 1. Scope and independence

This was a fresh read-only attack on the exact submitted contract, its
controlling Nursery preregistration, the canonical architecture, mechanism
registry, evidence ledger, work registry, and cited Lean sources. The referee
did not author the contract or any reviewed mechanism, did not create an
implementation, did not execute science, and did not change a claim, evidence
state, architecture rung, capability, or generated view.

The verdict is about whether this exact document may govern the next design and
implementation work. It is not a verdict on whether a Living Mind can be built.
It grants no credit.

## 2. Checks that passed

- The submitted HEAD, tree, source-only commit, source path, and contract digest
  match the handoff exactly.
- The source-only commit adds only the 417-line contract.
- `foundationctl check --strict` passes at the submitted descendant: 30 claims,
  19 packets, 682 events, 18 organs, and 280 registered Lean declarations.
- The worktree was clean before the review record was created.
- The current-state restraint is substantially honest: the registry has 18
  organs, BODY is the only non-noop adapter, BODY is a reviewed-with-narrowing
  development demonstration rather than integrated or independently validated,
  and the other 17 adapters remain no-op scaffolds.
- The cited Lean declarations exist, including the Kuramoto, restricted-flow,
  null-broadcast, mouth, twist, nonreciprocal, retention, plaquette, and network
  composition declarations named by the contract.
- The summaries of `LMEV-0006`, `LMEV-0008`, `LMEV-0046`, `LMEV-0048` through
  `LMEV-0052`, and `LMEV-0068` preserve their relevant negative boundaries and
  do not promote source-reported fragments into implemented capability.
- The ordering of SU(2), useful non-settling thought, and removable language as
  later gates is scientifically restrained.
- Requiring a generated machine companion with separate demonstrated,
  reviewed, independently validated, and integrated fields is the correct cure
  for narrative composition, provided the contract below is repaired first.

These strengths do not close the failures below.

## 3. Fatal findings

### F1 — the total transition accepts the organism's decision from outside

Contract lines 22–28 define:

```text
step : OrganismState × PublicInput × ExternalOutcome? × Decision
       → OrganismState × PublicOutput × EventSlice
```

`Decision` is therefore an input supplied by the caller even though contract
lines 152–153 require AGENCY to select it. The canonical architecture likewise
defines `AGENCY.decision` as an AGENCY output and routes it through
`IF-AGENCY-MOUTH-DECISION`. An externally supplied decision is the scripted-main-
action failure the Nursery contract explicitly forbids. The unrefined
`ExternalOutcome?` input also permits an outcome value with no required WORLD
transition parent, recipient, or latency.

This is a direct truth/action injection seam in the load-bearing transition
signature. It cannot be left for an implementation author to interpret.

### F2 — the state partition contradicts the controlling Nursery contract

Contract lines 69–81 require exactly four top-level partitions:
`identity`, `durable`, `episode`, and `causal`. Nursery v1 lines 75–110 require
exactly three disjoint projections: immutable identity/config, durable learning
payload, and causal execution metadata. Nursery explicitly places current
ephemeral buffers inside causal execution metadata.

The new document claims to sit beneath Nursery and gives Nursery precedence, but
changes the cardinality and location of the state partition. Both validators
cannot be satisfied by one serialization. This is not a naming discrepancy: the
Nursery reset, fork, restart, and durable-equality laws are expressed over the
exact three projections.

### F3 — C4 is redefined contrary to the canonical architecture

Contract lines 141–154 label C4 as “readout.” In
`program/architecture/living_mind.json`, C4 is
`homeostatic schedule adaptation`; BODY, HOMEOSTAT, THOUGHT, RETENTION, and
AGENCY ports use it in that sense. MOUTH candidate/confidence work and AGENCY
selection live at C2/C5, not at a new C4 readout phase.

Because the contract declares the architecture first in precedence, it cannot
silently repurpose a canonical clock. Doing so changes scheduler exclusions,
port latency, and the exact event-parent grammar.

### F4 — the MVP profile is neither the Nursery organism nor an implementable action path

Contract lines 277–295 enable BINDING and SEPARATION and disable ARCHIVE and
THOUGHT for `PROFILE-MVP-GROWTH-0`, then describe Nursery as the same organism and
adapter bytes. Nursery v1 lines 532–540 require the inverse: ARCHIVE and THOUGHT
are enabled, while BINDING and SEPARATION are disabled. Contract lines 87–95
also place feature flags in immutable identity and state that a configuration
change creates a new organism lineage. These statements cannot all hold.

The mismatch is causal, not cosmetic. In the canonical architecture AGENCY's
required candidate and uncertainty inputs come from THOUGHT through
`IF-THOUGHT-AGENCY` and `IF-THOUGHT-AGENCY-UNCERTAINTY`. With THOUGHT disabled,
the proposed MVP has no registered route from retained organism state to a
candidate that AGENCY can choose. BINDING and SEPARATION do not connect directly
to AGENCY. BODY also has required C2/C4 inputs from WIRE and HOMEOSTAT, which the
profile disables without declaring explicit noninformative profile bindings.

`disabled_noop` receipts do not supply typed required-port values and cannot
invent an action candidate. A default candidate would be a scripted policy. The
profile therefore cannot implement the claimed learning-to-action loop under
the architecture it cites.

### F5 — the randomness law can break matched-control identity

Contract lines 189–204 put `arm` in the universal semantic RNG key. Nursery v1
lines 489–510 expressly forbid `arm`, `lineage`, `control_lineage_id`, and
`comparison_pair_id` from the shared nuisance key and require the exact same
`NUISANCE_r` table bytes at common semantic coordinates.

Saying matched controls “reuse the same nuisance coordinates” does not repair a
key whose declared semantic record includes the differing arm. The contract
must distinguish shared nuisance randomness from separately domain-separated
intervention randomness. Otherwise matched controls can differ before their
named intervention.

### F6 — feature ablation conflicts with immutable identity

Feature flags and selectors are immutable identity under lines 87–95. Lines
224–227 then describe an ablation as a transition that changes named gates while
preserving identity. Lines 174–183 similarly allow ablation to change gates.
The document does not say whether the gate is an identity byte, an organism
state byte, or an external custody intervention.

Nursery's reviewed rule is usable: preserve immutable identity and apply a
parented external intervention envelope to a child control lineage. A different
feature-selector configuration is instead a different configured lineage. The
contract must adopt one of those two cases explicitly; it may not mutate an
immutable flag while claiming identity preservation.

### F7 — the external L0 boundary is not closed against truth laundering

Lines 310–315 place L0 hidden state outside the organism and require removability
and model-swap controls. That is necessary but not sufficient. The general
organism grant rule prevents evaluator truth from entering organism-owned state,
but it does not forbid an out-of-organism L0 process from reading evaluator
truth, hidden WORLD state, future curriculum, a checkpoint, score, repository
content, or a control arm and then returning derived bytes through LANGUAGE.

The LANGUAGE profile needs its own deny-by-default process input/output closure.
Without it, “external” becomes a tunnel around the otherwise careful ownership
law.

## 4. Required v1.1 repair

Preserve v1 byte-for-byte and issue a versioned descendant. The minimum repair
is:

1. Remove `Decision` from the caller-provided step inputs. AGENCY must emit the
   sole decision internally. Replace `ExternalOutcome?` with an exact typed
   prior WORLD consequence carrying its WORLD-transition, action, recipient,
   clock, and latency parents; no other outcome input is legal.
2. Reuse Nursery's exact three top-level state projections. Ephemeral episode
   buffers remain a typed subtree of causal execution metadata and may not carry
   post-restart task information.
3. Copy the canonical C0–C5 meanings without alteration. Locate readout and
   decision at the architecture-declared C2/C5 ports and phases.
4. Resolve MVP/Nursery identity explicitly. Either make MVP an exact Nursery-
   profile A-plus-restart subgate using the same immutable organ flags, or call
   it a separate qualification lineage that cannot carry state or same-organism
   evidence into Nursery. In either case, enumerate every required port for the
   enabled graph, provide identity-bound noninformative constants for lawfully
   omitted optional producers, and provide an actual retained-state → candidate
   → AGENCY path. No external decision binding is allowed.
5. Split shared nuisance randomness from intervention randomness. Nursery shared
   nuisance keys must use its exact arm-free coordinate grammar; intervention
   draws use separate named domains and cannot be compared as nuisance.
6. Define ablations as parented external child-lineage interventions that do not
   mutate immutable identity. A changed feature-selector configuration is a new
   configured lineage, not an ablation of the same identity.
7. For LANGUAGE, freeze an explicit allowlist of L0 inputs and outputs and deny
   evaluator truth, hidden WORLD state, scores, future schedule, checkpoints,
   controls, repository/corpus access, and undeclared IPC. Bind every returned
   byte to an allowed input parent.
8. State that `PROFILE-MVP-GROWTH-0` is a build profile only. Any scientific MVP
   execution requires its own preregistration with exact task, exposure budget,
   cohorts, scoring, controls, and verdict precedence, or an expressly frozen
   subset of Nursery v1.

The machine-readable companion and implementation remain unauthorized until a
fresh review passes the amended exact bytes.

## 5. Disposition

`FATAL` is required because the exact contract currently admits an externally
supplied action, changes the controlling state grammar and clock semantics, and
defines a profile with no lawful candidate-to-decision path. These are causal
and implementability failures, not documentation punches.

No v1.1 was authored. No registry adjudication, implementation, science,
generated-view change, or evidence transition was performed by this referee.
