# Nursery Multiwell Append Recall V2 scientific 001 — independent preregistration Review

Verdict: **PASS**

Review kind: `prereg`

Work: `lmw2-0f845171e9ed11b4153ac7a9d373ae79`

WorkSpec: `6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c`

Candidate: `84ddb8cee639a3aff097ad06e5044cdabae08e00f4c0499a6d80b88b9b63eeeb`

Candidate commit/tree: `80fe3af08a3f5927a4dbefc362c9cc4656eef6c2` /
`c4637031fca4454cedda1d29d8f510580b2f7081`

Closed producer tip/tree: `70008a7caa7095ff636a39fd12b9f87232577e54` /
`062922635cf190e71ac8b37e259f559bda96baad`

Preceding contract Review:
`bcbd4bfb76018e0e0b8c1b722d432085834eb9211e48c3cef3f37d9432cd7630`

## Boundary and independence

This is a fresh static review of the frozen V2 design, scientific
preregistration, LMHYP-0034 definition, exact readiness Candidate, and the
closed contract Review. The reviewer is distinct from author
`codex-retention-sensitivity-v12-author`, producer
`codex-retention-builder-v1-4`, and the preceding contract referee. The audit
read committed records, source text, diffs, Git identities, and hashes only.
It did not run a test, model, runner, validator, dynamics, RNG, scientific
seed, broad CI, or global checker. It created no lease, output corpus, result,
or RunReceipt.

The reviewed design SHA-256 is
`19894360fd1fc2c15398dc5f46a65260b58b1e95d56ab784869010b26b98a605`;
the scientific preregistration SHA-256 is
`e844faa406be5b57cefa65803b5c7d235445fca504344a6c57e4472f658485b6`;
and the LMHYP-0034 definition digest independently recomputes as
`96882a1ef5d0f22dc0f31d8dbb9d9819dee6a4bdb850405572d68f16a7964079`.

## Fresh cohort and readiness seal

The failed V1 scientific cohort `2026082701..2026082704` is spent as one
preregistered unit. Its credit-false scar is closed by Decision
`62fac22fdd56f41ef6a6eaf9bb81e6ddff5dab39c85afb0e37c285d910cbe327`,
which expressly forbids reuse. V2 freezes the disjoint fresh cohort exactly as
`2026082801`, `2026082802`, `2026082803`, and `2026082804`. Source
qualification and protected activation attest `scientific_seed_access=false`,
`long_dynamics=false`, and sole V2 synthetic master `990207`; no alternate V2
synthetic master appears in the V2 package or design.

The readiness Candidate adds exactly the one 1,938-byte focused operational
receipt, SHA-256
`de0c10e6afbeb6830ecfa75708372e24b6fc2cde0b7a52ccf3dbab3c95b532be`.
It records exit 2, empty stdout, and the 91-byte stderr digest
`c96485df707de1f1c86a450bb3c727a9961c1a635aff84d0f3732532a45a7213`,
which is exactly the fail-closed message `READINESS-REFUSAL: governed
scientific execution requires packet-assigned executor custody`. Static
control flow refuses before selection of the governed seed tuple, output
creation, lease issuance, RNG, or dynamics. Candidate and closed-tip trees
contain no governed V2 result, lease, or RunReceipt. This is readiness
evidence, not seed access or a spent scientific execution.

## Unchanged mechanics and frozen carrier

The V1-to-V2 preregistration diff changes only experiment/command identity,
fresh seed custody, the explicit no-new-mechanics receipt, and hard-control
observability. Geometry, every primary endpoint, RK4 step size, perturbation
sizes, cue strength, durations, replicate count, and EP chain counts are
unchanged. The source qualification separately seals that the V2 model AST is
mechanically identical to V1 after removing only protocol identity and
terminal-vocabulary declarations. The runner diff introduces command binding,
per-seed control diagnostics, and publishable control-failure terminals; it
does not move an integrator, duration, replicate, scoring, or endpoint rule.

The exact carrier remains:

- 14 ordered nodes `S0..S6,O0..O6`, seven colors, and 30 deterministic
  proper-Z7 undirected edges with degree vector
  `[5,4,5,4,4,4,4,3,5,4,5,4,4,5]`;
- stored harmonic addresses 1 through 5, with address 6 unwritten;
- one shared local product potential with stiffness `0.2` and one explicit
  `1-cos(edge_gap-desired_gap)` factor per stored memory;
- exact prefix census minimum `0.16924273363184097`, digest
  `74e4e06a96f866d0e35ef4b956957b05e18fdd22a307cec423d889fe5cbfa985`,
  and independently weaker transverse gate `0.15`.

Every `(P,a<=P)` target retains the frozen stationarity gates: absolute energy
at most `1e-12`, gradient RMS at most `1e-11`, and transverse eigenvalue at
least `0.15`. Every seed/prefix/address receives 16 direct perturbations at
RMS `0.20` for duration 12; passage remains at least 15 correct, median
terminal/initial ratio at most `0.10`, and median terminal error at most
`0.03`. Cue and withdrawal remain only at prefixes 4 and 5, with source-only
cue strength 8, paired RMS `0.10` starts, durations 20+20, fidelity at least
`0.75`, output error at most `0.25`, no-cue advantage at least `0.30`, and
withdrawal drop at most `0.05`.

Append remains exactly P4 to P5 with old row bytes and paired initial bytes
preserved. Old pooled direct fidelity may fall by at most `0.05`; old cue and
withdrawal fidelity may each fall by at most `0.10`; memory 5 must pass the
same full structural/direct/cue/withdrawal stack. No best seed, prefix,
distractor, arm, or decoder selection is available.

## Exact controls and terminal meaning

All six control families remain explicit and per seed. Unwritten address 6 is
the specificity gate: intended withdrawal fidelity must be at most `0.25` and
its target gradient RMS strictly greater than `0.10`. Edge labels use the
fixed permutation `pi(q)=(23*q+25)%30`; the scrambled carrier must fail the
complete final structural/direct/cue/withdrawal stack. The destructive
overwrite keeps only memory 5, which must pass direct/cue/withdrawal while
pooled old direct/cue/withdrawal fidelity is at most `0.25`. Additive
pairwise, supported-oracle, and nested 32/128/512 EP arms remain diagnostics
and cannot rescue or veto the primary carrier.

For each seed, the result must persist exact booleans for overwrite passage,
scramble full-stack passage, scramble passage, and their derived joint failure.
The publishable global precedence is frozen as BOTH hard controls failed,
OVERWRITE failed, SCRAMBLE failed, then the seven ordered primary failure
rungs, followed only if none fail by
`SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL`. Thus a control failure cannot
be erased by a later positive-looking primary endpoint.

Every hard-control failure is a valid, zero-exit, four-file scientific
completion but remains credit-false. `INVALID_ASSAY` is excluded from the
publishable terminal vocabulary and is reserved for integrity, nonfinite,
custody, timeout, or operational failure; such a failure cannot produce a
publishable `COMPLETE.json`. A valid negative terminal is evidence to review,
not authority to alter thresholds or retry the cohort.

## Corpus and claim ceiling

The governed corpus is exactly `result.json`, `EXPERIMENT_JOURNAL.md`,
`output-manifest.json`, and `COMPLETE.json`, totaling at most 5,000,000 bytes.
The hash chain, terminal token, four-seed order, per-seed diagnostics, and
credit-false result envelope are independently recomputable by the registered
publisher route.

The question, preregistration, and LMHYP-0034 agree on one finite simulated
Rung-0 assay. A positive terminal can support only the stated five supplied
phase-gap modes in this explicit factor-per-memory carrier. It grants no
learned write law, fixed-complexity or unbounded capacity, generic NPD,
topology invariance, growth, biology, Nursery, Living Mind, architecture,
safety, or capability credit.

## Attack disposition

1. `SPENT_COHORT_REUSE_OR_FRESH_SEED_SELECTION` — resisted by the COMPLETE V1
   scar Decision, exact disjoint V2 quartet, one-shot semantics, and synthetic
   `990207` source custody.
2. `POST_OUTPUT_PREREGISTRATION_OR_READINESS_LAUNDERING` — resisted by frozen
   source identities predating V2 registration and the side-effect-free
   custody refusal before seed selection.
3. `GRAPH_MODE_OR_PREFIX_SUBSTITUTION` — resisted by exact graph, degree,
   color, harmonic, prefix, structural digest, and transverse-floor bindings.
4. `MECHANICS_DURATION_REPLICATE_OR_THRESHOLD_DRIFT` — resisted by the static
   V1/V2 equality audit and source-sealed mechanics identity.
5. `CONTROL_ERASURE_OR_DIAGNOSTIC_RESCUE` — resisted by the exact hard-control
   census, per-seed diagnostics, and non-gating status of all three diagnostic
   arms.
6. `CONTROL_FAILURE_LAUNDERED_AS_INVALID_OR_RETRYABLE` — resisted by the
   explicit credit-false control terminals and integrity-only INVALID boundary.
7. `TERMINAL_REORDERING_OR_POSITIVE_OVERRUN` — resisted by the deterministic
   BOTH/OVERWRITE/SCRAMBLE-first hierarchy and seven primary failure rungs.
8. `CORPUS_OR_CLAIM_PROMOTION` — resisted by the exact four-file/5 MB cage,
   false execution credit, and explicit finite Rung-0 ceiling.

## Verdict

No P0 preregistration defect or scientific invalidity was found. PASS is
appropriate with zero punches.

This Review satisfies only the preregistration gate for the exact Candidate.
It does not authorize execution by itself, spend a seed, validate a future
corpus, decide a terminal, grant empirical or capability credit, replace the
required software and result Reviews, or authorize canonical integration.
