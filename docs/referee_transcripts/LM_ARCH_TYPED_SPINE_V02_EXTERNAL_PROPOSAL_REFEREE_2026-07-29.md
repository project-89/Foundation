# Living Mind typed-spine v0.2 external-proposal referee

**Date:** 2026-07-29

**Role:** fresh independent architecture referee

**Foundation base:** `4c5ffba2dd886064c66329527fb1626fc8ae0be3`

**External proposal tip:** `c01ef9bd3b22f964db8ef00e94fbdd29f51051b0`

**Verdict:** **FATAL FOR FOUNDATION IMPORT OR CANONICAL AUTHORITY**

**Narrow positive:** **PASS AS A DEVELOPMENT PROPOSAL AFTER RESCOPING**

This is a static, read-only scientific-control review. It authorizes no import,
packet transition, rung closure, experiment, semantic execution, N2 work, Rust
integration, or claim promotion.

## 1. Exact custody

The reviewed external lineage is the ordinary sole-parent chain:

| Commit | Tree | Purpose |
|---|---|---|
| `57d59874eded139dcb68c1b43625833935e5b1a9` | `3692badfe35b1b3ef7f4280e6eb5d2138449052e` | target, schemas, validator |
| `e98e2dc7d7e15c37930c5a919f4cf1aad91841b6` | `ac9bd7cc7a17d8b14b38d1a0b545e45cee9a60b1` | migrated 101-row index |
| `6b6ea55909674fa86e2ad2b7cba44b1f23df2814` | `6935028bf10d3927368169f286b02aa1c73564d6` | scorecard |
| `4ad5cea052efea54ceb2bcae7d9ee5798543fdff` | `227c7afcb82329c253794cdea1f8b78b177f5adb` | report generator |
| `d3004e6fd52050d95551252dc8de70c20ddf70ea` | `d1c249da7f940c3ed781bde6f90f6d2d617d75b8` | lazy-reader specification |
| `78de2efa77689bd4d731291007858d12be7d9df0` | `41a1890225f0d8d98c7a69b4203f3c2c37499a69` | first review |
| `450907fc638506136456e56142d2191137549c8c` | `0241addba761ef91daf94457658317df8a903b2a` | first-review repairs |
| `c01ef9bd3b22f964db8ef00e94fbdd29f51051b0` | `6d7102b65adacbbf3b8478a27f83fed328f7979d` | regenerated report |

Key reviewed objects at `c01ef9bd`:

| Object | Git blob | Bytes | SHA-256 |
|---|---|---:|---|
| `living_mind_target.json` | `363fcf6cd3e20b95e6919497826c657c70ecfc43` | 100496 | `02a3473abbea309e6d66e07e9bbd5274a2d3722865e96de8103dc69d3205e0e7` |
| `target.schema.json` | `b7af52c225d1a8b0787b988b6a50e77611f2ce19` | 20024 | `d7a0832d159174ed2f76109b6a33b05fda049f506c3e716dfec928a35c4c1827` |
| `living_mind_evidence_index_v0_2.json` | `f241c99a04287091dc625a231c13f3257423438c` | 223645 | `25bed96238c783a6819682aef2109fdab3f983ccf4ca43514289c58f29e56e3d` |
| `evidence_index.schema.json` | `34a4591394401ffad19fddb59657ec18bb919749` | 8070 | `3675d5f5a6bc669719da01be33d647be89536b0f20d05652d4a2452c42c23db4` |
| `validate.py` | `aef6bc4e557109fe5c36656bfc9cb3eff2dbd075` | 21101 | `cbd2f436b2012308699a9e368df0a9fe97e20ad798f20041586c6f94d4531d57` |
| `ASCENT_T2_LAZY_SPEC_2026-07-27.md` | `e89253692279cbe47235da349b92e54b8e7637b3` | 26610 | `93decd7114204d04e4b51f979eb1037e5c2e9852ba90d485427eab5f60c5a100` |
| `LADDER_V02_REVIEW_2026-07-29.md` | `2feb1cda2e71b9cce11e26cb847dcb0ed2a2beaa` | 19600 | `50de1ed52847ad3182df319cbac4f744b5c652b8573c63786eb9a29fb4f2117f` |

The Foundation authority objects are:

| Object | Git blob | Bytes | SHA-256 |
|---|---|---:|---|
| `program/architecture/living_mind.json` | `b58d752cabd814add187fc45d2c06a008cc4a099` | 245384 | `19762f8f4c655ec931e9823bf7ffdd89b89b981d46cc48dfea5c3599a6e418d9` |
| `program/schema/architecture.schema.json` | `da7ce1fae2f77e1d7069e7ef2ce0221ed8eec51b` | 26941 | `91c2f7022501d12c438c8bf3851aff18cc2f0b9389ed05ebd685d7008cbe9d30` |
| `program/policy.json` | `c3df765b89e6d6e4cb7e4a8f495908a69c4052a3` | 9633 | `3d120a85d1fb3e3a764da42ec42ba2e996ed271d8c05823a2a6be3601840c6e1` |

## 2. What passes

The proposal contains useful bones:

1. `DEMONSTRATED / OPEN / OPEN` correctly preserves the tiny-loop
   development result without pretending the July-19 evidence contract or an
   architecture rung closed.
2. All 101 legacy rows are conserved and explicitly carry
   `legacy_discovered_unadjudicated`; zero is receipted and zero closes a rung.
3. The migrated index distinguishes mapped from explicitly unassigned rows.
4. The conceptual repairs correctly narrow the null-broadcast theorem, make
   language learned and removable, separate live cognition from durable
   identity, and retire the universal-single-critical-edge requirement.
5. The ASCENT wording is correct: the 17x signal uses sub-enumerative
   physical-model queries, while an end-to-end subfactorial reader remains
   unearned.
6. The generated report is source-derived rather than hand-edited.

These are worth keeping. They do not cure the failures below.

## 3. Fatal findings

### F1 — two incompatible objects are both called the live ladder

Foundation already defines the authoritative 54 experiment-rung identifiers,
from `WORLD-1` through `ANALOG-3`. The target instead declares
`LM-R0..LM-R11` and `LM-I1..LM-I9` the **sole live ladder namespace**.
The migrated index separately calls the 54 Foundation identifiers live.

The 21 new objects are a useful capability-goal decomposition. They are not a
replacement for the 54 architecture rungs and cannot retire them. The safe
model has two typed fields:

```text
architecture_rung_links  # only the pinned 54 Foundation identifiers
target_capability_ids    # the proposed 12 mechanism + 9 integration goals
```

Only architecture rungs may close. Capability goals aggregate them and must
carry explicit `covers_rung_ids`.

### F2 — the evidence join is coarse relevance, not rung evidence

The index maps 85 rows to 28 of 54 rungs and leaves 16 unassigned, but every
mapped row uses the single untyped relation `bears_on`. `rung_relation`,
`rung_basis`, and `status_basis` are not properties of the row schema and are
not required. There is no `counts_toward_gate` field.

This already produced semantic collisions:

- thermodynamic/BKT “criticality” rows were attached to `BODY-1`, whose
  “critical” means an energy stationary point;
- `REPLAY_DEEPENS` was attached to the Gibbs-derivative predicate
  `LEARNING-1`;
- `L0_SCOUT` was attached to binary-grammar learning despite not learning
  binary grammar;
- code-custody, design, and boundary-theorem rows are represented
  indistinguishably from predicate tests by the single `bears_on` relation;
- the semantic design row was attached to `EAR-1`/`LANGUAGE-1` rather than
  being kept design-only and cross-referenced to its actual packet gates.

Each link must be an object with at least:

```text
relation:
  tests_predicate | tests_named_null | tests_gate_component |
  formal_boundary | prerequisite | instrument_invalidator |
  historical_only | design_target | architecture_gap
polarity:
  supports | falsifies | limits | invalidates | neutral
counts_toward_gate: false  # default
scope: exact predicate/null/gate clause
basis: exact artifact identity and reason
```

Organ or vocabulary overlap cannot manufacture a rung link.

### F3 — “exact” artifact identities are syntactic labels

All 96 purportedly exact row pointers use eight-character commits; none binds
a blob OID. The validator accepts a nonexistent identity such as:

```json
{"identity":"exact","repo":"nonsense","commit":"deadbee","path":"does/not/exist"}
```

It verifies neither repository identity, full commit existence, path-at-commit,
blob identity, SHA-256, nor byte count. Canonical identities require a pinned
repository registry plus:

```text
repo_id + full 40-hex commit + repo-relative path +
blob_oid + sha256 + bytes
```

An unresolved legacy pointer may remain, but its authority must be `none`.

### F4 — the validator still accepts painted tendons

Against the exact `c01ef9bd` validator, each of the following mutations
produced zero schema errors and zero integrity errors:

1. arbitrary top-level status plus an unknown nested object containing a
   free-form status and absolute host path;
2. the nonexistent “exact” identity above;
3. a duplicate legacy crosswalk row;
4. a deliberately false `coverage_fraction = 0`;
5. replacement of a real target-routing key with `INVENTED_ROW`.

The cause includes widespread `additionalProperties: true`, absent
cross-object joins, and syntactic-only identity checks. Authority objects need
`unevaluatedProperties: false`; the target and index row-ID sets and mappings
must agree exactly; count/fraction drift must fail; duplicate identifiers and
crosswalk omissions must fail.

The validator also discovers `living_mind.json` through mutable filesystem
search. If it is absent, 54-rung membership validation silently disappears.
The exact Foundation commit and architecture blob must be supplied and
verified; inability to resolve them is fatal.

Finally, Apple/Xcode `/usr/bin/python3` cannot run the validator because it
lacks `jsonschema`; execution currently succeeds through ambient pyenv or
project-virtual-environment installations whose identities are not pinned by
the proposal. The interpreter and dependency closure must be frozen or the
validator must use the Foundation dependency policy.

### F5 — status axes are still conflated

The triple is directionally correct but incomplete:

```text
development_status
evidence_custody_status
scientific_outcome
architecture_status
```

The migrated rows are all unadjudicated and zero are receipted, yet 45 carry
`INVALID`, `REFUTED`, or `RETRACTED` in `evidence_status`. That field is mixing
legacy scientific disposition with evidence custody.

Architecture status must be generated from the pinned architecture object and
use its actual state machine (`open`, `complete`, `void`,
`referee_blocked`), not a hand-authored `OPEN/CLOSED` reduction.

The current target also simultaneously records T1 as `DEMONSTRATED` in the
anchor/crosswalk and its one-to-one mapped `LM-I2` as `ATTEMPTED`, without a
required divergence object. This is exactly the ambiguity typed status was
supposed to remove.

### F6 — the first review attacked examples, not the authority seams

The committed review correctly caught its three selected mutations, but it
did not attack:

- a free-form **unknown** status field;
- false exact identity;
- target/index row-set drift;
- missing architecture source;
- duplicate crosswalk identifiers;
- false coverage;
- capability-goal versus architecture-rung substitution;
- semantic predicate mismatch.

Its three-row semantic sample called the `QUADRATURE` to `BODY-1` mapping
direct without limiting it to the bond-gradient component or setting
`counts_toward_gate=false`. The relation is real, but the untyped scope makes
it look stronger than it is.
Therefore that review cannot authorize import.

### F7 — ASCENT T2 still blurs reader complexity and harness complexity

This finding blocks ASCENT-T2 execution and reader evidence. It is not an
independent reason for the typed-spine import FATAL; F1–F6 already establish
that disposition.

The lazy spec removes the reader’s label list, index, and dense neighbor graph,
which is necessary. A separately isolated factorial oracle or compatibility
fixture is legitimate, but it must not execute inside the reader/inference
process or be charged as though it were reader work. The current spec retains
factorial-time balanced-manifest and oracle work in the surrounding harness
and proposes a BH “no discovery” control rule that is not an equivalence test.

The reader/inference process and its fresh evaluation should:

1. represent candidates directly as tuples;
2. generate swaps on demand;
3. use factoradic unranking for the frozen v1 compatibility cohort; a
   separately declared fresh-family cohort may use Fisher-Yates, but may not
   call the resulting restart stream bit-identical to v1;
4. use a fixed polynomial fresh-cohort budget independent of `L!`, while any
   separately isolated factorial compatibility fixture is reported outside
   reader accounting;
5. keep the factorial reference implementation outside the reader/inference
   process and use it only in a quarantined compatibility gate;
6. certificate every reader-owned allocation, operation counter, and peak
   structural memory bound;
7. require a norm-invariant arm to corroborate the primary order signal, or
   preregister why carrier norm is an admissible order-bearing invariant;
8. include U(1), pool-norm no-write, carrier-pairbreak, axis severance, and
   wrong-geometry controls;
9. use a familywise randomization/equivalence rule rather than “no BH
   discovery” as evidence of clean controls;
10. freeze total outcome precedence, including
    `FACTORIAL-SKELETON-DETECTED`, `SEMANTIC-DRIFT`,
    `CONTROL-LEAK`, `SEVERANCE-FAILS`, and
    `FRESH-FAMILY-NONREPLICATION`.

A positive remains an external exact-model readout demonstration. It does not
turn the reader into an organ and closes no Foundation rung.

## 4. Required repair before re-review

1. Rescope `LM-R*`/`LM-I*` as capability goals; preserve the 54 Foundation
   rungs as the sole architecture-rung namespace.
2. Add explicit `covers_rung_ids` to every capability goal.
3. Replace `rung_ids + bears_on` with typed per-rung link objects and
   default `counts_toward_gate=false`.
4. Split custody, scientific outcome, and generated architecture status.
5. Bind full immutable object identities and verify them against a pinned repo
   registry.
6. Close every authority schema to unknown properties.
7. Make missing/drifting architecture authority fatal.
8. Enforce target/index row-set, mapping, count, fraction, and crosswalk
   equality.
9. Re-adjudicate every semantic rung link; do not infer from organ tags or
   shared words.
10. Require the reader process to be polynomial in time and memory under its
    imposed cap, isolate any factorial oracle/manifest compatibility work from
    reader accounting, and freeze strict control/severance statistics.
11. Run an adversarial suite that deliberately attacks all ten seams above.
12. Obtain a genuinely fresh exact-descendant review before any Foundation
    import.

## 5. Disposition

The proposal is a valuable development artifact. It is not the canonical
spine yet. Importing it now would install a second ladder, attach
unadjudicated history through a semantically weak relation, and bless
syntactic pointers as exact evidence.

**Disposition: preserve `c01ef9bd` unchanged as a reviewed negative boundary;
author a versioned v0.3 descendant; do not repair this object in place; do not
import or promote.**
