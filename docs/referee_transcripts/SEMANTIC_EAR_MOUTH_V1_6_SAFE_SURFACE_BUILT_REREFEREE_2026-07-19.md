# Semantic ear–mouth v1.6 safe surface — built-rig rereferee

**Date:** 2026-07-19

**Verdict:** **FATAL against the frozen v1.6 contract**

**Method:** static, read-only source and receipt audit; neither semantic program
was imported or executed

The exact candidate preserves the host-security recovery boundary: it contains
no candidate import and exposes no repository, filesystem, process, network,
clock, entropy, native, scientific-rig, or production-control capability. That
valuable negative result is not enough for contract compliance. The pure model
does not implement six load-bearing semantic obligations of the frozen v1.6
contract. It therefore cannot receive a built-rig PASS, authorize execution, or
support any semantic or Living Mind evidence claim.

## Exact object attacked

- branch: `codex/living-mind-program-lead`
- clean pre-report HEAD: `b917454231c2a3c5e655aaaafded66d3b1157daf`
- pre-report tree: `c349183f128b30df008a82ad43f249e059836314`
- source commit: `a4225d3fe8dca91fb667c4aa23d55524b3d89ed7`
- source tree: `48f2357ad8cbc9a6a5c8c592a6b10919cb1b9040`
- receipt transaction: `ddd3bc9a8f2fc550f45962adcfc2dcc946bdf2c7`
- receipt tree: `7710d7902c88bd98b3d7c46ff7edd143ef794566`
- packet: `LM-SEMANTIC-EAR-MOUTH`
- packet stage before this report: `building`

The source commit is an ancestor of the receipt transaction, and the receipt
transaction is an ancestor of the pre-report HEAD.

| built candidate | blob | bytes | SHA-256 | receipt |
|---|---|---:|---|---|
| `experiments/ep_kuramoto/semantic_ear_mouth_safe_model.py` | `5d3b77321da70d70e3ebcb727a41cee6a0583ae2` | 32,094 | `2aa823e2a25e082033f12617768e9980377dc765674bdf3d765a12a6c86be550` | `20260718T160149Z-LM-SEMANTIC-EAR-MOUTH-artifact-3c1bfc4f4fdd` |
| `experiments/ep_kuramoto/semantic_ear_mouth_safe_surface_static.py` | `2351782f081206d6f71d1a7b106c4fdb0d230fba` | 15,596 | `535059871cc9615d9c4f1d9d0d69f4900575127a0a532310106625e7bdf30952` | `20260718T160257Z-LM-SEMANTIC-EAR-MOUTH-artifact-0f6d07b7ee7a` |

The packet binds both receipts to the source commit as `present`
`built_candidate` artifacts. The event payload identities agree with the
committed source bytes. The frozen amendment and fixture remain, respectively:

- 16,649 bytes, SHA-256
  `da3a9961d52634d956274660d85aa35c7c1ddad920af2e170ca1a0a1e9d9dc31`;
  and
- 21,433 bytes, SHA-256
  `b57231093ea06d107bcf616e44df189116a7bdb2ed8dabedcbc6db23530ebe89`.

## Independence and prohibited surface

Referee actor: `fresh-ear-mouth-built-referee`, session
`20260719T174701Z-fresh-ear-mouth-built-referee-a2d5b928`.

I read the complete v1.6 amendment, fixture, exact source blobs, receipt events,
packet bindings, and the prior built-referee report. I inspected the candidate
from committed Git objects and reasoned over its source text. I did not import
or execute the model or checker. I did not run the historical semantic rig or
any semantic test, smoke, preflight, calibration, or science operation.

I did not reproduce or probe repository-reference writes, hooks, aliases,
alternates, replacement objects, packing, garbage collection, process death,
signals, concurrency, permissions, links, inode replacement, mirror deletion,
or the authority-erasure counterexample. I made no packet, event, lifecycle,
generated-view, claim, architecture, or rung change.

## Relationship to the 2026-07-18 limited-scope PASS

The historical report
`docs/referee_transcripts/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_BUILT_REFEREE_2026-07-18.md`
was introduced by commit
`03a59664942aac96c1b5867e6d709c9529af4f50`, is 13,120 bytes, and has SHA-256
`044794651cfcfbe77d83b3ad7fcb74b531470abdb256bb2836c06b144049b50e`.
It records **PASS, closed pure-fixture scope only**, explicitly limits the
result to primitive tuple/string/bytes/Boolean/integer fixtures, identifies the
untyped `content_hash_valid` boundary and symbolic rather than cryptographic
digest, and records no official referee event.

That finding remains a durable and useful historical observation: the exact
closed fixture cohort exercises an import-free program and the reviewed AST
has no host-control capability. This rereview does not overwrite, delete, or
silently negate it.

The new verdict answers a different and controlling question: does the built
cohort satisfy the complete frozen v1.6 contract? It does not. The amendment
requires malformed inputs to enter an absorbing incident, exact route-specific
mutations, final mirror/evidence comparison tied to consumed authority, and
the frozen first-false predicate/token behavior. Those obligations are not
limited to the happy-path primitive examples. The earlier report's
closed-fixture carve-out is therefore narrower than the contract and cannot
promote this cohort.

## Fatal findings

### F1 — malformed and arbitrary values are not fail-closed

The amendment §2 requires ambiguous or malformed inputs to enter an absorbing
incident state. The implementation does not establish a typed input boundary:

- `state_tag` calls `len(state)` and indexes `state[0]` before validating the
  state (`semantic_ear_mouth_safe_model.py:242-245`);
- `content_hash_valid` accepts every nonempty, non-`None` value, rather than an
  exact immutable digest type and grammar (`:259-260`);
- `acquire` can consequently consume an arbitrary accepted value and only
  creates `malformed_identity` for the empty-string/`None` cases (`:263-273`);
- `apply_injected_stop` likewise calls `len` and indexes an unvalidated input
  (`:285-290`); and
- the record, membership, trace, and equality helpers assume tuple-like
  primitives and may dispatch caller-defined operations rather than return an
  incident (`:297-327`, `:330-338`).

Static consequence: malformed non-sequences can raise before an incident is
constructed, while values such as an empty tuple satisfy the current
`content_hash_valid` predicate and can become consumed authority. Equality,
length, indexing, and iteration are also not confined to inert primitives.
The implementation therefore proves neither the frozen state family nor the
fail-closed malformed-input rule.

Required repair: freeze an exact inert input schema and content-identifier
grammar; validate it before any length, indexing, equality, or iteration;
ensure every out-of-domain value has a total transition to `Incident`; and add
direct malformed-type, malformed-shape, and malformed-digest controls. If the
grammar is not already unambiguous in v1.6, specify it in a versioned reviewed
amendment rather than invent it in builder code.

### F2 — M154 and M159 are the same implementation

The frozen routes are distinct:

- M154 is virtual-mirror omission followed by retry; and
- M159 is virtual-mirror omission **plus an injected stop** followed by retry.

The candidate maps both routes to
`run_injected_stop_case("after_virtual_mirror_before_final_comparison")` and
then evaluates byte-for-byte equivalent component expressions
(`semantic_ear_mouth_safe_model.py:652-662`, `:682-692`). The shared helper
always injects a stop before retry (`:534-545`). M154 therefore includes the
M159 stop, and the implementation contains no distinct M154 trace.

This violates the amendment §7 and fixture rows 381-417. It also defeats the
required completeness and exclusivity of the override table: two names point
to one route while one specified route is absent.

Required repair: construct separate immutable traces for omission/retry and
omission/stop/retry, assert their exact ordered events and state snapshots, and
include a control that fails if the two traces collapse.

### F3 — required transcript-token absence is modeled as Boolean false

The amendment §6 and fixture rows M108, M109, M110, M113, and M114 require a
named transcript token to be **absent**. The candidate's `transcript_mutation`
retains each pair and replaces its value with `False`
(`semantic_ear_mouth_safe_model.py:573-590`). Only M112 explicitly permits
“absent or false.” No mutation removes a record, and no control proves that a
missing token is parsed and rejected through the frozen route.

Exact equality makes a manually supplied missing pair false, but that does not
implement or exercise the authoritative mutation. A wrong one-field value and
an absent typed token are different schema failures.

Required repair: add an immutable remove-pair operation, make the five
absence routes actually omit their keys, retain M112's separately explicit
false/absence cases, and validate key presence, uniqueness, type, and value
without a fallback mutation handler.

### F4 — consumed content is not bound to mirror or authority evidence

`virtual_mirror_valid` checks only that the authority tag is `consumed` and
that independently supplied bytes, metadata, and identity equal constants; it
does not inspect the consumed content identifier
(`semantic_ear_mouth_safe_model.py:453-459`). `authority_evidence_valid`
separately compares bytes and a literal digest label to constants and accepts
no authority state (`:462-463`). The positive self-test similarly consumes
`"hash_a"` while accepting the unrelated literal
`"virtual_digest_v1_6"` (`:804-812`).

Thus a consumed state containing a different or malformed identifier can pass
the exact virtual mirror and authority-evidence checks. The candidate tests
constant equality, not the frozen final comparison binding acquired authority
to its mirror/evidence. M155 changes only the supplied digest label
(`:663-665`) and cannot expose this cross-object substitution.

Required repair: define one canonical pure content-identifier relation over
the acquired value, virtual bytes, metadata, identity, and evidence record;
thread the consumed state through final evidence validation; and add
cross-substitution controls in which each object is individually well-formed
but belongs to a different consumed identity. If byte-to-digest calculation is
intentionally unavailable in the import-free model, the reviewed contract
must freeze an explicit injective lookup relation rather than rely on unrelated
labels.

### F5 — first-false gate and token validation is circular

`override_expected` reads the expected gate and token directly from
`MUTATION_OVERRIDES` (`semantic_ear_mouth_safe_model.py:593-597`).
`evaluate_override` immediately copies those values into every result
(`:600-701`). `all_override_mutations_killed` then compares the copied values
to the same source row (`:704-716`). No ordered predicate vector or ordinary
router derives the observed first-false gate/token.

The check can therefore pass even if a mutation would fail first at a different
gate or emit a different token. This contradicts the controlling v1.4 mutation
law, conserved by v1.6, that each isolated mutation execute the ordinary
validators/router and match its exact first-failure oracle. It also makes the
candidate's gate/token result an answer-key echo rather than evidence.

Required repair: separate immutable expected rows from observed route output;
compute the complete ordered predicate vector independently; derive the first
false predicate and token through one ordinary router; force unrelated
predicates true where the contract requires isolation; and add adversaries that
alter the expected row, router order, and actual failing predicate separately.

### F6 — the static checker and self-test do not inspect these semantics

The checker verifies capability exclusions, exact byte digests, literal
constants, required function **names**, override IDs, counts, and authority
flags. `validate_required_definitions` checks only name presence
(`semantic_ear_mouth_safe_surface_static.py:419-423`), while
`validate_model_literals` checks top-level literal rows but not function bodies
(`:396-417`). `validate_fixture` checks IDs and high-level flags, not route
implementation (`:375-393`). `run_static_check` returns PASS after those
structural checks (`:425-453`).

Digest-pinning proves which flawed source was inspected; it does not make the
source semantically correct. The model self-test also accepts the circular
gate/token echo, false-for-absent substitutions, collapsed M154/M159 trace, and
unbound digest relation. Therefore the two-artifact cohort contains no
independent executable or static check capable of detecting F1-F5.

This finding does **not** withdraw the checker's valid narrow result that the
exact AST lacks forbidden host capability. It is fatal because the built-rig
claim requires both safe surface and the enumerated pure-model invariants and
routes, while the cohort self-attests PASS without checking the latter.

Required repair: keep capability inspection first and non-executing, then add
an independent semantics checker or certificate that checks route-body
structure and oracle separation without importing the model. After that gate,
a distinct builder/built-referee cycle may execute only a host-approved pure
model cohort.

## Preserved positive findings

Static inspection supports all of the following narrow statements:

1. the model source has no imports;
2. its exact AST has no evident filesystem, repository, process, network,
   clock, entropy, native, dynamic-evaluation, or scientific-rig capability;
3. the checker imports only `ast`, `hashlib`, `json`, and `pathlib` and binds
   exact source/fixture byte digests;
4. all production, calibration, science, `ready_to_fire`, build, attempt,
   token, raw-store, and external-side-effect constants are false or zero;
5. the two receipt events truthfully identify the exact committed bytes; and
6. no host-control execution is needed to repair the pure-data design.

These findings validate the safe redesign direction. They do not cure the
semantic contract failures.

## Disposition and repair boundary

- built-rig verdict for the exact two-receipt cohort: **FATAL**;
- packet transition performed by this review: **none**;
- artifact status rotation performed by this review: **none**;
- semantic program execution: **none**;
- production, calibration, science, `ready_to_fire`, claim, token, organ, and
  rung authority: **zero**;
- historical closed-fixture PASS report: preserved, but nonpromoting and too
  narrow to satisfy v1.6; and
- host-security boundary: unchanged and controlling.

The safest next generation is a versioned v1.6.1 author amendment that freezes
the inert input grammar and content-to-mirror/evidence relation, followed by
fresh preregistration review, a wholly new builder source/receipt cohort, and a
fresh built-rig referee. The repair must implement distinct M154/M159 traces,
true absence mutations, a noncircular observed first-false router, and direct
controls for all six defects. Neither the historical rig nor any quarantined
host-control route is needed or authorized.
