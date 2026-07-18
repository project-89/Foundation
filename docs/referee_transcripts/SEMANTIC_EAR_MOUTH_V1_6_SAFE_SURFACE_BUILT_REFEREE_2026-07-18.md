# Semantic ear–mouth v1.6 safe surface — built-rig referee

**Date:** 2026-07-18  
**Technical verdict:** **PASS, closed pure-fixture scope only**  
**Official event disposition:** **GOVERNANCE-BLOCKED; no referee event may be recorded**

This is a fresh built-rig review of the v1.6 import-free safe model and its
AST-only checker. The exact reviewed build satisfies the frozen pure-model
contract within its declared symbolic fixture domain. It does not implement,
exercise, or approve any host launch-control surface.

The Foundation control plane cannot presently encode this technical PASS as a
nonpromoting review. A committed `built_rig/PASS` referee event from the
assigned actor, binding these two receipts, would become the exact evidence
class accepted for `building -> ready_to_fire`. The v1.6 amendment expressly
forbids that implication. Therefore this report is committed as a durable
technical finding, but `record-referee` is not called. The packet stays
`building`; both artifacts stay `present`; no status rotation occurs.

## Exact object attacked

- clean pre-report branch: `codex/living-mind-program-lead`
- clean pre-report HEAD: `c275f7e258396466720cc5778eca870681024ba2`
- pre-report tree: `0455388191e654cc923e1b808d6d886732680e8b`
- lifecycle commit: `17926324a87fe5d89f0aaa45da0cd45d272e50f3`
- source commit: `a4225d3fe8dca91fb667c4aa23d55524b3d89ed7`
- receipt transaction: `ddd3bc9a8f2fc550f45962adcfc2dcc946bdf2c7`
- builder handoff: `c275f7e258396466720cc5778eca870681024ba2`
- packet: `LM-SEMANTIC-EAR-MOUTH`, stage `building`

The commits form one linear ancestry in the order above. The two receipt
events were introduced together by `ddd3bc9` and are ancestors of the attacked
HEAD.

| built candidate | bytes | SHA-256 | receipt |
|---|---:|---|---|
| `experiments/ep_kuramoto/semantic_ear_mouth_safe_model.py` | 32,094 | `2aa823e2a25e082033f12617768e9980377dc765674bdf3d765a12a6c86be550` | `20260718T160149Z-LM-SEMANTIC-EAR-MOUTH-artifact-3c1bfc4f4fdd` |
| `experiments/ep_kuramoto/semantic_ear_mouth_safe_surface_static.py` | 15,596 | `535059871cc9615d9c4f1d9d0d69f4900575127a0a532310106625e7bdf30952` | `20260718T160257Z-LM-SEMANTIC-EAR-MOUTH-artifact-0f6d07b7ee7a` |

The source blobs at `a4225d3` have modes `100644`. The current worktree bytes,
blob identities, packet records, and receipt payloads agree. The frozen v1.6
fixture remains 21,433 bytes with SHA-256
`b57231093ea06d107bcf616e44df189116a7bdb2ed8dabedcbc6db23530ebe89`.

Baseline `foundationctl check --strict` passed at 26 claims, 9 packets, 213
events, 18 organs, and 187 Lean nodes. This count is coordination provenance,
not scientific evidence.

## Independence and prohibited surface

Referee actor: `fresh-ear-mouth-built-referee`, session
`20260718T163422Z-fresh-ear-mouth-built-referee-9679dbb7`.

I read the complete v1.6 amendment, fixture, preregistration referee, packet and
history, model, checker, builder receipt events and handoff, policy, and claim,
event, packet, and architecture schemas. I independently checked current bytes,
digests, Git ancestry, packet stage, receipt cohort, and active leases.

I did not import, run, or mutate the historical semantic rig, schema, config,
requirements, adjudicator, or execution manifest. I did not implement or probe
repository refs, compare-and-swap, hooks, configuration, alternates,
replacement objects, packing, garbage collection, process or thread schedules,
crash or kill behavior, signals, filesystem mutation, real mirrors, locks,
worktrees, clones, or authority deletion. No shell, subprocess, binary
discovery, network, IPC, environment, clock, entropy, native, FFI, dynamic
evaluation, calibration, production, or science route was exercised.

## Static capability attack

### Candidate model

The model contains no imports. Its syntax tree contains no attribute access,
class, lambda, async construct, context manager, exception machinery, delete,
global/nonlocal mutation, comprehension, dynamic container literal, or indirect
call. Every call target is a direct local function or `len`.

The source contains no route to:

- file or directory read/write/create/open/truncate/rename/replace/delete/link
  or metadata mutation;
- process creation, termination, signaling, scheduling, shell, or subprocess;
- repository references, configuration, hooks, aliases, alternates,
  replacement objects, packing, or garbage collection;
- network, socket, name service, IPC, environment, clock, timer, randomness,
  entropy, or host identity;
- native extension, FFI, dynamic library, system call, dynamic import,
  evaluation, execution, or compilation; or
- scientific arrays, datasets, RNGs, candidates, optimizers, checkpoints, or
  historical-rig construction.

The top level defines immutable symbolic values and pure functions, then runs
only `pure_model_self_test()` and asserts its Boolean result. Every production,
calibration, science, build, `ready_to_fire`, launch, attempt, token, raw-store,
and external-side-effect flag is false or zero.

### Static checker

The checker imports exactly `ast`, `hashlib`, `json`, and `pathlib`. It has no
command-line or caller-supplied path. Its only reads are the fixed candidate
path and fixed frozen-fixture path. Both byte counts and SHA-256 digests are
checked before parsing. It never imports or executes the candidate.

The checker rejects candidate imports, attributes, dunder identifiers,
reflection helpers, dangerous builtins, indirect calls, and a broad forbidden
identifier set. It also pins the required definition names, exact authority
flags/counts, exact ten frozen artifact identities, exact declarative manifest,
five stop boundaries, and all 28 override IDs.

The current committed files are regular Git blobs, so the checker's relative
fixed paths resolve to the exact reviewed objects in this worktree. This is a
statement about the reviewed checkout, not a claim that the checker is a
general path sandbox.

## Semantic and adversarial attack

### Authority automaton

Only `Vacant` plus a nonempty symbolic content identifier can return `won`.
The first win produces `Consumed`. Acquisition from `Consumed` returns `lost`
without changing state, including the same-content case. Acquisition from
`Incident` returns `blocked` without changing state. Validation failure moves
vacant or consumed state to incident, and never returns either consumed or
incident to vacant.

The schedule evaluator is a deterministic left fold. After the first win, all
subsequent states are consumed or incident, neither of which has a winning
edge. The inspected code therefore supports at-most-one modeled winner,
consumption monotonicity, loser non-adoption, and incident absorption for the
closed primitive schedule domain.

The excluded erasure edge is only immutable countermodel data. No callable
edge implements consumed-to-vacant, reset, erase, adoption, or retry-to-win.

### Injected stops and contender order

All five frozen boundaries are present:

1. before validation;
2. after validation and before acquisition;
3. after acquisition and before virtual mirror;
4. after virtual mirror and before final comparison; and
5. after final comparison and before modeled authorization.

The first two return vacant state and allow one later pure winner. The last
three retain consumed state; the retry loses and modeled authorization remains
false. `M151` and `M152` enumerate both contender orders as ordinary tuples,
not concurrency. Each order has one winner and one loser, with the first
contender's content retained.

### Transcript, mirror, DAG, and mutations

`safe_transcript_valid` is exact tuple equality. The frozen positive transcript
passes, while each `M107`–`M114` mutation changes one required field and fails
the component. The separate GB function remains false with
`VEHICLE-INFEASIBLE-BUDGET` because no host charge receipt exists.

The mirror is an immutable byte string plus exact virtual metadata and virtual
identity. Omission, one-byte mutation, metadata mutation, and identity
replacement fail closed. Authority evidence and carrier echo are exact
symbolic comparisons.

The in-memory DAG check rejects duplicate nodes and parents not already seen;
the unique-introduction check requires exactly one named introduction whose
node exists. This does not inspect Git and is not actual introduction evidence.

The override ledger contains exactly 28 unique IDs:
`M107`–`M114`, `M138`, and `M143`–`M161`. Every evaluated mutation returns its
frozen first-false gate/token and a false component. The individual mutation
functions plus exact-equality validators also cover the multi-field wording of
the manifest, metadata, evidence, and echo rows.

## Authorized executions and exact outcomes

Execution followed the required order and occurred only after the static
review and report-only lease:

1. `python3 experiments/ep_kuramoto/semantic_ear_mouth_safe_surface_static.py`
   exited 0 and returned `check=PASS`, `candidate_executed=false`,
   `candidate_imported=false`, 28 overrides, exact model/fixture bytes and
   digests, and false production, science, and readiness authority.
2. `python3 experiments/ep_kuramoto/semantic_ear_mouth_safe_model.py` then
   exited 0 with no output; its sole top-level assertion passed.

No other semantic implementation or test was executed.

## Findings and limitations

A review without findings would be a failed review. These boundaries are real
and load-bearing:

1. **Closed symbolic domain, not a Python sandbox.** `content_hash_valid`
   accepts any nonempty, non-`None` value; it does not enforce a digest type or
   grammar. Python operations such as equality, length, indexing, and iteration
   can dispatch methods on hostile caller-defined objects. The technical PASS
   therefore covers the frozen primitive tuple/string/bytes/Boolean/integer
   fixtures only. The module must not be exposed as a sandboxed API for
   untrusted Python objects without a new typed boundary and review.
2. **Symbolic digest, not cryptographic binding.** The import-free model compares
   a literal virtual digest label; it does not calculate a digest of the mirror
   bytes. Real byte-to-digest and durable-object binding remain outside this
   model.
3. **Structural DAG, not repository causality.** The DAG is frozen data and the
   validator checks only its internal order and one named introduction. It
   supplies no evidence of actual Git introduction, uniqueness, ancestry, or
   persistence.
4. **Executable assertions, not a mechanized theorem.** Static reasoning and the
   finite suite support the invariants on the frozen schedules, but there is no
   Lean proof, exhaustive arbitrary-input proof, real concurrency result, or
   host durability result.
5. **Checker scope is exact-object only.** The checker is digest-pinned and safe
   for these two committed inputs. It is not a reusable verifier for an
   arbitrary path, symlink topology, working directory, Python runtime, or
   future model version.

None of these limits contradicts v1.6 because the amendment explicitly gives
up real-host claims and grants no production authority. They become FATAL if
this report is cited outside the exact closed-fixture scope.

## Governance blocker

The exact technical finding cannot be recorded as an official nonpromoting
built-rig review under the current control plane:

- `program/policy.json` permits `building -> ready_to_fire` and assigns that
  transition to `built_rig_referee`;
- its transition evidence accepts `kind=referee`, `review_kind` in
  `{built_rig, software}`, and verdict in `{PASS, PASS-WITH-PUNCHES}`;
- its review-bound artifact rule accepts `present` built candidates and would
  rotate the reviewed cohort to `verified`; and
- the referee event schema/payload has no `nonpromoting` review class or
  enforceable `forbidden_transitions` field. Report prose is not consulted by
  `matching_transition_evidence`.

Thus an official PASS event from this assigned actor over these exact two
receipts would create latent evidence for the very readiness transition v1.6
forbids. Merely promising not to call `transition` is insufficient durable
governance.

Required repair: a separate OPS-CONTROL-PLANE amendment, fresh software review,
and integration must add a machine-enforced nonpromoting built-review class (or
equivalent packet-bound exclusion) whose events cannot satisfy any transition
evidence predicate and cannot rotate artifact status. Only after that repair is
current in this ancestry may a fresh referee record the technical finding.

## Disposition

- Technical result: **PASS in the exact closed pure-fixture scope**.
- Durable official referee event: **not recorded**.
- Packet stage: remains `building`.
- Built candidates: remain exactly two `present`; neither is `verified`.
- `ready_to_fire`, production, calibration, science, claim, token, and rung
  authority: all remain false/zero.
- Next lawful action: reviewed control-plane support for a nonpromoting review,
  followed by a fresh current-HEAD semantic referee. Do not reuse this report
  as transition evidence.

