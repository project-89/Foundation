# ROOTS AND REPORTING CONFORMANCE — PREREGISTRATION v1.1 (2026-08-03)

**Packet** `OPS-ROOTS-REPORT-CONFORMANCE` · **claim** `OPS-CONTROL-INTEGRITY` · **author** `claude-fable`
(session `20260803T210100Z-claude-fable-bdeca952`) · **base** `e050fe9c45069d883c0b35a24a475e509baa576b`
(tree `f35f97bf2a1d7991690e479f2e1d67d640829f4e`).

**Supersedes by reference, does not replace:** `docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_0.md`, which
remains in the tree byte-for-byte as reviewed — 10,572 bytes, SHA-256
`3c67074ca7da8fe43c987fef46c4ccc8f302cbe94e4547b7c646665a088335b9`, Git blob
`fb0db60e2694267aa070e46a515e36a9a414e29d`, with its receipt
`20260803T175357Z-OPS-ROOTS-REPORT-CONFORMANCE-artifact-186c738725c5` untouched. v1.0 was reviewed
**FATAL** by `fresh-roots-contract-referee` on 2026-08-03
(`docs/referee_transcripts/ROOTS_REPORT_CONFORMANCE_CONTRACT_REFEREE_2026-08-03.md`). This document is
the versioned repair required by that verdict.

**Reviewed lineage, both pairs bound explicitly** (the referee's provenance correction — v1.0's handoff
named the base pair and omitted the design tree). Every object below was verified with
`git cat-file -t` and `git rev-parse ^{tree}` in this worktree, not copied on trust:

| role | commit | tree |
|---|---|---|
| v1.0 design candidate | `2b4500888ba3d1b50fae894029e9e8de8af49547` | `a5b7e38a4db9cc207a350be40f85046339a4fbc1` |
| v1.0 design base | `2a9ba9aa0b8bab129d5787a4dcabd3987c741fdc` | `3e53d5ba4c9b00f8a5d5e6b049daf8d834248d77` |
| v1.0 final handoff | `391ebb92aeddcc45b7a4116896d5da4b9eb2fb76` | `06ee938313be9e543479d31113013e1dd59c6e3a` |
| v1.1 base (this document's parent) | `e050fe9c45069d883c0b35a24a475e509baa576b` | `f35f97bf2a1d7991690e479f2e1d67d640829f4e` |

`2b45008` is an ancestor of `391ebb9`, and `391ebb9` is an ancestor of this base
(`git merge-base --is-ancestor`, both checked). The v1.1 design commit and tree are recorded in the
five artifact receipts registered against this generation and are restated in this generation's
handoff.

**This document is the FREEZE CANDIDATE. It is design only.** No resolver, no conformance checker, no
fixture harness, no CI wiring, and no test implementation is authored under it. **Operations evidence
only: no physics, semantic, empirical, theorem, Living Mind capability, or architecture-rung credit is
sought or granted.** `LM-CURVATURE-ADDRESS` is not opened here.

---

## 1. RETRACTION — the central claim of v1.0 was false

v1.0 §4 said, of two schema conditionals:

> **The central rule is structural, not advisory.** Two schema conditionals make a program-wide absence
> claim *unreachable* unless every registry root was searched with zero omissions, zero unavailables,
> and zero hits.

**That is retracted. It was not true, and no amount of care in writing those conditionals could have
made it true.** The referee produced a receipt that named one root while the bound registry named two,
self-reported `roots_omitted=[]`, carried no `ref_domain`, resolved to `not-main`, exited 17, and
claimed `program_wide_absence` at `complete` scope — and it validated.

I did not take this on trust. I re-ran it: the referee's object, in v1.0 shape, validated **clean**
against the v1.0 search-receipt schema read out of commit `e050fe9c` with the pinned validator
(`jsonschema` 4.25.1, `Draft202012Validator`). Zero errors. The finding reproduces exactly.

The cause is not a drafting slip. It is a property of the language:

- **Pure JSON Schema cannot express set equality across instance locations.** There is no way to say
  "the ids in `roots_searched` union `roots_omitted` union `roots_unavailable` equal the ids in
  `registry_root_ids`", because no keyword can reference the value at another location.
- **`uniqueItems` is not unique-by-key.** It compares complete array items. Two roots that differ in
  any field satisfy it while sharing an `id`.
- **There is no referential integrity.** `parent_root_id: "MISSING"` matches the identifier pattern and
  nothing checks that a root by that id exists.
- **A schema cannot read the world.** It cannot resolve a Git ref, recompute a digest, count tree
  entries, or verify that a self-reported boolean is true.

The v1.0 conditionals only ever constrained a writer who had *already declared its omissions honestly*.
Against a writer who did not, they were decoration.

**Therefore v1.1 does not claim unrepresentability, and must not be read as claiming it.** The property
"a partial view cannot be promoted to a total one" is delivered by **four layers, none of which is
sufficient alone**:

1. **The schema**, judged by a *pinned full Draft 2020-12 implementation* — closes everything that is a
   local property of one object.
2. **Explicit cross-object checks** — the partition, unique-by-key, referential integrity, and the
   registry-universe comparison. Enumerated in §4 as numbered obligations, each with a fixture.
3. **Git verification** — every declared commit, tree, blob, ref tip, path and entry count re-derived
   from Git objects rather than believed.
4. **Mandatory committed fixtures** — under `tests/fixtures/roots_registry/`, including the referee's
   exact bypass, so a future generation that weakens any layer fails a committed negative rather than a
   remembered argument.

Where the schema now does close something, this document says so and the fixture proves it. Where it
does not, this document says that too, and the fixture proves *that* — several fixtures are labelled
`schema_verdict: accept, expect: reject` precisely so that no future reader can mistake the schema for
the guarantee.

---

## 2. Findings F1–F6 — how each is closed

### F1 — partial scope could still express a program-wide absence

*Closed by:* `program/schema/search_receipt.schema.json` at `schema_version` **1.1.0**, plus obligations
VO-1..VO-6.

Schema-level repairs, each independently sufficient to kill the referee's object:

- `filters.ref_domain` is now **required** (it was optional; an absence at canonical ref and an absence
  across all refs were the same object).
- `registry_root_ids` is a new **required** field enumerating the bound registry's complete root set, so
  the partition obligation has a left-hand side that lives inside the receipt.
- Rule **R3**: *any* absence claim — `program_wide_absence` or `scope_limited_absence` — requires
  `exit_status == 0`. A crashed or truncated search is not evidence of absence.
- Rule **R2**: a `program_wide_absence` additionally forces `scope == "complete"`, zero omissions, zero
  unavailables, `result_count == 0` in every searched root, and `exit_status == 0`.
- Rule **R4**: with `ref_domain == "canonical_ref_only"`, every searched root must declare
  `resolved_is_canonical == true` — which is now a **required boolean**, so a non-canonical search can
  no longer be silent.
- Rule **R5**: `scope == "complete"` forces empty omitted/unavailable sets whatever the claim type.
- Per-root canonical correspondence fields — `canonical_ref`, `resolved_is_canonical`, `checkout_head`,
  `ahead`, `behind`, `dirty` — are all **required**, so drift cannot be omitted rather than reported.
- `tool.validator` is **required**: a receipt names the engine that judged it, because the same document
  validates differently under a partial implementation.

The referee's exact bypass is committed as `tests/fixtures/roots_registry/S_A7B.json` and the pinned
validator rejects it at three independent points (missing `ref_domain`; R2's `exit_status`; R3's
`exit_status`). Removing any one of the three repairs still leaves it rejected.

**What the schema does NOT close, stated plainly.** After R2, a program-wide absence reduces to exactly
one residual condition: `{roots_searched[*].root_id} == registry_root_ids`. That set equality is not
expressible. `tests/fixtures/roots_registry/S_A17.json` is the referee's bypass *repaired to maximal
schema compliance* — ref domain declared, clean exit, canonical resolution, zero results, zero
omissions, complete scope, and still only one root searched against a two-root universe. **The pinned
schema accepts it.** Obligation VO-1 is the entire defence, and `S_A18.json` closes the obvious next
move (shrink `registry_root_ids` to match) via VO-2, which recomputes the universe from the registry
document bound by `registry.sha256`.

### F2 — `uniqueItems` is not unique identity, and referential integrity was absent

*Closed by:* `program/schema/repositories.schema.json` at `schema_version` **1.1.0** — as **declared
obligations with fixtures**, not as false schema claims.

The v1.0 handoff's statement that the schema already had unique IDs and referential integrity was
inaccurate; that is withdrawn. The schema now carries an `x-validator-obligations` block naming VO-7
(unique ids by key, disjoint root/component namespaces), VO-8 (unique root identities), VO-9 (unique
`path_env` names), VO-10 (referential integrity of every `parent_root_id`, hazard `located_under_root_id`
and typed endpoint), VO-11 (canonical-object verification of declared paths), VO-12 (observation
validity) and VO-13 (consumes liveness). Each `description` in the schema says what the keyword next to
it does *not* do. The registry instance additionally carries a required `validator_contract` block
pinning the engine in the data itself.

Adversarial rows A1, A4, A5 and A9 — the four the referee identified as future obligations rather than
properties — are now committed fixtures `R_A1`, `R_A4`, `R_A5`, `R_A9`, each with
`schema_verdict: accept, expect: reject`. They are permanent, machine-readable proof of exactly which
layer catches them.

### F3 — declared schema semantics were not Foundation's current semantics

*Closed by:* pinning the validator; **not** by wiring it, which is out of scope for a design-only
generation and is stated as such in §6.

I verified the referee's claim directly by reading `foundationctl:558-617`. `schema_errors` implements
`type`, `const`, `enum`, `minLength`, `pattern`, `format: date-time`, `minItems`, `uniqueItems`, `items`,
`required`, `properties` and `additionalProperties` — and nothing else. It does **not** implement `$ref`,
`$defs`, `allOf`, `anyOf`, `oneOf`, `if`/`then`, `maxItems`, `minimum` or `maximum`. Every load-bearing
rule in all three schemas here is built from keywords in that second list. Naively wiring these files
into the existing validator would silently discard the entire contract.

So the toolchain is pinned in four places, at data level, so it cannot be inferred wrongly later:

- `program/repositories.json` → `validator_contract` (implementation, version, dialect, obligations doc,
  fixtures dir);
- every search receipt → required `tool.validator`;
- `x-validator-obligations.VO-18` in all three schemas;
- `tests/fixtures/roots_registry/TOOLCHAIN.json`.

**Pinned toolchain: CPython 3.11.7, `python-jsonschema` 4.25.1, class
`jsonschema.validators.Draft202012Validator`, dialect `https://json-schema.org/draft/2020-12/schema`.**
This is the same implementation and version the referee used, which is deliberate: the review and the
repair are judged by the same engine.

**Not closed here:** these schemas are still not read by `foundationctl`, `ci/`, `tests/` or
`.github/`. Wiring them into strict validation and CI is implementation, which this generation is
forbidden to author. It is the first task of the implementation generation, and until it happens the
schemas govern by review and fixture, not by gate. §6 says so without softening.

### F4 — the design artifacts were not lifecycle-frozen

*Closed by:* registering the complete v1.1 design cohort as one `present`, `gate_role: freeze_candidate`
set with exact receipts, in one causally coherent transaction, before review.

The cohort is five artifacts: this preregistration, `program/repositories.json`,
`program/schema/repositories.schema.json`, `program/schema/search_receipt.schema.json`, and
`program/schema/report_binding.schema.json`. Each is committed first, then receipted with
`foundationctl record-artifact`, and the packet entry carries the receipt event id, SHA-256, byte count
and commit — so a later edit to any of them breaks the replay rather than passing unnoticed. The packet
stage then moves `referee_blocked -> proposed`.

The v1.0 preregistration entry and its receipt are deliberately left exactly as they are.

### F5 — the component-level consumption edge was unrepresentable

*Closed by:* typed endpoints in `repositories.schema.json` 1.1.0.

`consumes` no longer takes `consumer_root_id`/`supplier_root_id`. It takes `consumer` and `supplier`,
each a closed `oneOf`:

- `{ "kind": "root", "root_id": ID }`
- `{ "kind": "component", "root_id": ID, "component_id": ID }`

So `COMPRESSION -> FOUNDATION` is now expressible as
`consumer = {component, WAYFARING, COMPRESSION}`, `supplier = {root, FOUNDATION}` — a component-level
fact that cannot be read as a WAYFARING-level one. A half-typed endpoint (kind `root` carrying a
`component_id`) is rejected by the schema itself (`R_A11`). `pending_import` accepts the same typed
endpoints, so the live registry states now — under `pending_import` — the exact shape the edge will
take when it goes live, instead of improvising it later.

**The edge stays pending, and that is a finding, not an omission.** Re-verified 2026-08-03:
`git ls-tree -r refs/heads/main -- 06_intelligence/coherence_lattice/coherence-lattice-compression/scripts/analysis/lmh_vendor/`
returns nothing in WAYFARING; the same query at `refs/heads/codex/nds0-carrier-stream-v1-2` returns
`PROVENANCE.md` at blob `2ef72681f845f47f3f57e22cee5ed9236224292b`. The manifest does not resolve at the
consumer's canonical ref, so VO-13 rejects the edge. Fixture `R_C5.json` is that exact edge declared
live: `schema_verdict: accept` (F5 is closed — it is expressible) and `expect: reject` (expressibility
is not permission — Git says no).

### F6 — reporting conformance was not a frozen, decidable contract

*Closed by:* the new `program/schema/report_binding.schema.json`.

It freezes every item the referee listed as missing:

- **Sovereign root identity and artifact blob identity** — `report.sovereign_root` and every
  `bindings[*].source.sovereign_root` carry `{root_id, root_commit}`; sources carry `commit`, `tree`,
  `path` and `blob`. Path alone is not identity; the blob is.
- **Raw lexical span vs canonical JSON value** — `selection` is a closed `oneOf`. Either
  `{semantics: raw_lexical_span, span}` over the raw blob bytes, or
  `{semantics: canonical_json_value, json_pointer, canonicalization, value_type}`. An undeclared
  selection is unrepresentable (`B_A19`). This was the ambiguity that let two implementations both claim
  conformance and disagree: for every non-string value the two differ in whitespace, number formatting
  and key order.
- **Canonicalization and digest algorithm for non-string values** — `RFC8785-JCS` (UTF-8, no
  insignificant whitespace, lexicographic key order by UTF-16 code unit, ECMAScript `Number::toString`),
  digested with SHA-256. Rule **G2** forces the digest domain to agree with the selection semantics
  (`B_A21`).
- **Renderer/template identity** — `renderer` names the renderer, its version, and the template by
  `path` + `commit` + `blob`, with `determinism: byte_identical_regeneration`. Required exactly where a
  renderer exists: rule **G1** makes it mandatory in `binding_mode: generated`. An `annotated` report is
  hand-written and demanding a fictitious renderer for it would buy a field and lose a fact — and
  `annotated` is not a cheap escape, because it carries the strictly harder lexical obligation below.
- **A decidable governed-figure rule** — `governed_field_rule`, every field `const`-frozen so changing
  the rule is a schema version bump and the rule that governed a report is visible inside that report's
  own binding object:
  - *generated mode*: every byte offset in `[0, report.bytes)` is covered by **exactly one** of a
    binding `report_span`, a `coverage.literal_spans` entry byte-identical to the template at its
    `template_byte_start`, or a declared exemption. It is a total partition — unbound free prose is not
    "outside the checker", it is an uncovered byte and therefore a failure.
  - *annotated mode*: every match of the frozen regex `[0-9]+(?:[.,][0-9]+)*(?:[eE][+-]?[0-9]+)?%?`
    under leftmost-longest non-overlapping semantics, and every occurrence of a member of the frozen
    closed `verdict_lexicon`, must be covered by a binding or an explicit exemption. The regex
    deliberately over-captures (dates, version numbers, section numbers); the cure is `exemptions`, each
    with a reason, which makes every ungoverned number explicit, reasoned and countable instead of
    silent.

`B_C4` is a correctly bound figure whose source facts are checkable today; `B_A8` is the defect that
actually happened — a figure bound to a mismatched field, well-formed enough that only recomputing the
digest catches it; `B_A20` is "bind one number and call the document governed".

---

## 3. What survives from v1.0, re-verified rather than copied

Every pinned fact in `program/repositories.json` was re-derived from Git in this worktree on
2026-08-03 before being written. None was carried over on trust.

| fact | value | how verified |
|---|---|---|
| FOUNDATION root commit | `5f21c5c4bb6b0f8521509d2907fb7ec71ca3bcec` | `git rev-list --max-parents=0 refs/heads/main` |
| FOUNDATION `main` / tree | `4c5ffba2dd886064c66329527fb1626fc8ae0be3` / `683d6162f6a1cb3571e35ca58072b7cefd91500d` | `git rev-parse refs/heads/main`, `…^{tree}` |
| WAYFARING root commit | `8815f291814c23ed45103d26e5bf891e0461b5bc` | `git rev-list --max-parents=0 refs/heads/main` |
| WAYFARING `main` / tree | `e2450e26cd737c8fbb9780d6e23148d72b267971` / `2442f6bc3d77138f35410b412c8fdec2b85253a2` | `git rev-parse refs/heads/main`, `…^{tree}` |
| COMPRESSION entries at `WAYFARING@main` | 1032 | `git ls-tree -r --name-only refs/heads/main -- <subpath> \| wc -l` |
| LATTICE-ENGINE entries at `WAYFARING@main` | 361 | same |
| both are components, not roots | `git rev-parse --git-common-dir` → `../../../.git` in each | run in each directory |
| vendor manifest absent at `WAYFARING@main` | absent; present at `codex/nds0-carrier-stream-v1-2` as blob `2ef72681…` | `git ls-tree -r` at both refs |
| FOUNDATION snapshot `17b55406b8a6742e57375ed2cc8622c4ac5af978` | exists, is a commit | `git cat-file -t` |
| no host-absolute paths in the registry | still true at 1.1.0 | `path_env` pattern + read-through |

The registry is `registry_version` **1.1.0** and `schema_version` **1.1.0**.

---

## 4. VALIDATOR OBLIGATIONS

**Everything in this table is a constraint the schema cannot decide.** Each obligation is declared
inside the relevant schema's `x-validator-obligations` block as well as here, so a reader of the schema
alone cannot mistake it for a schema property. Each is bound to at least one committed fixture. The
implementation generation must implement all of them; a checker that implements the schemas and not this
table does not deliver the packet's objective.

| id | obligation | why not schema | fixtures |
|---|---|---|---|
| **VO-1** | **PARTITION.** `roots_searched`, `roots_omitted`, `roots_unavailable` id sets are pairwise disjoint and their union equals `registry_root_ids`. | Set equality across instance locations is inexpressible. | `S_A17`, `S_A7B` |
| **VO-2** | **REGISTRY UNIVERSE.** The document at `registry.path` hashes to `registry.sha256`, declares `registry.registry_version`, and its `roots[*].id` set equals `registry_root_ids`. | Requires another document plus set comparison. | `S_A18` |
| **VO-3** | **UNIQUE SEARCHED IDS** by key. `uniqueItems` is necessary, not sufficient. | No unique-by-key keyword. | `S_A16` |
| **VO-4** | **ROOT IDENTITY.** Every receipt `root_commit` equals the bound registry's `root_commit` for that id. | Cross-document value comparison. | `S_A18` |
| **VO-5** | **CANONICAL-OBJECT CORRESPONDENCE.** `resolved_commit` is the tip of `resolved_ref`; `resolved_tree` is that commit's tree; `resolved_is_canonical` is true iff `resolved_commit` is the tip of `canonical_ref`; `ahead`/`behind`/`dirty` recomputed, never trusted. | Requires Git. | `S_A6` |
| **VO-6** | **ABSENCE COMPLETENESS.** A `program_wide_absence` requires VO-1 to hold with empty omitted/unavailable sets. The zero-result, zero-omission, complete-scope and `exit_status == 0` halves are schema-decidable and encoded as R2/R3/R5. | The "every registry root" half is VO-1. | `S_A7B`, `S_A7`, `S_C3` |
| **VO-7** | **UNIQUE IDS BY KEY.** `roots[*].id` distinct; `components[*].id` distinct; the two namespaces disjoint. | `uniqueItems` compares whole items. | `R_A4` |
| **VO-8** | **UNIQUE ROOT IDENTITY.** `roots[*].root_commit` pairwise distinct — two entries, one repository is aliased scope. | Cross-record key comparison. | `R_A9` |
| **VO-9** | **UNIQUE PATH ENV.** `roots[*].path_env` pairwise distinct. | Cross-record key comparison. | `R_A13` |
| **VO-10** | **REFERENTIAL INTEGRITY.** Every `parent_root_id`, hazard `located_under_root_id` and endpoint `root_id` names an existing root; every `component` endpoint names an existing component whose `parent_root_id` equals that endpoint's `root_id`. | No cross-location resolution. | `R_A1`, `R_A12` |
| **VO-11** | **CANONICAL-OBJECT VERIFICATION.** Every component subpath resolves at `<parent canonical_ref>:<subpath>` — never the caller's checkout — with `verified_at` naming that ref and tip and `entry_count` equal to the tracked count there. | Requires Git. | `R_A5` |
| **VO-12** | **OBSERVATION VALIDITY.** Every `observation.commit` exists and `observation.tree` is that commit's tree. | Requires Git. | `R_A14` |
| **VO-13** | **CONSUMES LIVENESS.** Every `consumes` edge names a manifest resolving at the **consumer's** canonical ref with `verified_at.blob` equal to the blob there. Otherwise it belongs in `pending_import`. | Requires Git. | `R_C5` |
| **VO-14** | **DIGEST CORRESPONDENCE.** For every binding, read `source.blob` at `source.commit`/`source.path`, apply `selection.semantics`, recompute `digest.value`. `raw_lexical_span` digests bytes `[byte_start, byte_end)`; `canonical_json_value` parses, resolves the pointer, serialises with RFC 8785 JCS, digests those UTF-8 bytes. | Requires Git and hashing. | `B_A8`, `B_C4` |
| **VO-15** | **GOVERNED COVERAGE.** Generated mode: the report bytes are tiled exactly by bindings, literal spans and exemptions, with each literal span byte-identical to the template. Annotated mode: every numeric-regex match and every `verdict_lexicon` occurrence is covered by a binding or a declared exemption. | Interval algebra and regex evaluation over document bytes. | `B_A20`, `B_C4` |
| **VO-16** | **RENDERER IDENTITY.** `template_blob` exists at `template_commit`/`template_path`, and re-running the named renderer over (bindings, template) reproduces `report.sha256` byte-identically. | Requires executing the renderer. | `B_C4` |
| **VO-17** | **LIVE-DOCUMENT VALIDITY.** `program/repositories.json` itself validates and satisfies VO-7..VO-13. | A schema cannot require its own application. | `R_C1` |
| **VO-18** | **TOOLCHAIN.** Judged only by the pinned full Draft 2020-12 implementation. `foundationctl.schema_errors` implements a subset that silently ignores `$ref`, `$defs`, `allOf`, `anyOf`, `oneOf`, `if`/`then`, `maxItems`, `minimum` and `maximum` — every load-bearing construct here — and MUST NOT be used on these files. | A schema cannot constrain the engine that reads it. | `TOOLCHAIN.json` |

---

## 5. The fixtures are the durable evidence

`tests/fixtures/roots_registry/` holds **28 fixtures plus `TOOLCHAIN.json`**. Each fixture is data,
not code, and self-describes:

- `expect` — verdict of the **full** validator (schema plus every listed obligation);
- `schema_verdict` — verdict of the **pinned schema alone**;
- `decided_by` — `schema`, `cross_object_check`, or `git_verification`;
- `scope_of_expectation` — `full_validator`, or `schema_only` where a layer cannot be evaluated in a
  design-only generation, in which case the `reason` states exactly what is and is not asserted;
- `obligations` — the VO ids it exercises;
- `instance` (inline) or `instance_path` (a live committed file);
- `schema_errors_observed` — for schema-rejected fixtures, the exact messages the pinned validator
  produced, so the claim is reproducible rather than remembered.

**The `expect: reject` / `schema_verdict: accept` fixtures are the point.** Thirteen of the twenty-eight
carry that combination — nine decided by cross-object check, four by Git verification. Of the remaining
fifteen, eleven are schema rejections and four are the required controls. They are permanent, machine-readable proof of where the schema stops — the
single thing v1.0 got wrong — and any future generation that quietly deletes an obligation will fail
them.

Coverage of v1.0 §7's matrix: A1 `R_A1`, A2 `R_A2`, A3 `R_A3`, A4 `R_A4`, A5 `R_A5`, A6 `S_A6`,
A7 `S_A7` **and** `S_A7B` (the referee's exact bypass, mandatory), A8 `B_A8`, A9 `R_A9`, A10 `R_A10`.
The four required controls: `R_C1` (the live registry), `S_C2` (legitimate scope-limited absence),
`S_C3` (legitimate complete-scope absence), `B_C4` (correctly bound figure). Fixtures beyond the v1.0
matrix, added because the referee's repair points demand them: `R_A11`, `R_A12`, `R_A13`, `R_A14`,
`R_C5`, `S_A14`, `S_A15`, `S_A16`, `S_A17`, `S_A18`, `B_A19`, `B_A20`, `B_A21`.

Every `schema_verdict` in the set was computed at authoring time with the pinned toolchain and is
reproducible from the committed data alone. **There is no fixture harness in this generation** — see §6.

---

## 6. What v1.1 does NOT close

Stated here rather than left for a referee to find. That habit is what produced the FATAL.

1. **The schemas are still not wired.** Nothing in `foundationctl`, `ci/`, `tests/` or `.github/` reads
   `program/repositories.json` or any of the three schemas. `foundationctl check --strict` passing at
   this descendant says nothing about them. Referee repair point 4 has two halves; **pinning** is done,
   **wiring** is implementation and is the first task of the next generation.
2. **No obligation in §4 is implemented.** VO-1..VO-18 are specified, declared in the schemas, and bound
   to fixtures. No code evaluates them. Until it does, the contract is enforced by review, not by gate.
3. **No fixture harness exists.** `TOOLCHAIN.json` records the intended invocation; nothing runs it.
4. **The resolver does not exist.** v1.0 §5's five resolver requirements stand unchanged and unbuilt.
5. **`B_C4` is `schema_only`.** A design generation has no generated report to bind, so VO-15's
   whole-document coverage and VO-16's byte-identical regeneration are not asserted for it. Its digest
   chain and source facts *are* real and checkable today; its coverage claim is not made.
6. **`registry_root_ids`, `resolved_is_canonical`, `ahead`/`behind`/`dirty` remain writer assertions**
   at the schema layer. Making them *required and explicit* converts a silent omission into a written
   falsehood, which is a real improvement and is not the same as making them true. VO-2, VO-4 and VO-5
   are what make them true.
7. **The `COMPRESSION -> FOUNDATION` seam is still pending**, by the registry's own rule. Typing the
   endpoint closed the expressibility defect; it did not merge the manifest to `WAYFARING@main`.
8. **The stale node-count prose repair and the generated-view repair** named in v1.0 §8 are still
   unstarted. They remain out of scope for a design freeze.

---

## 7. Frozen scope fence

**In scope for this freeze:** this preregistration; `program/repositories.json`;
`program/schema/repositories.schema.json`; `program/schema/search_receipt.schema.json`;
`program/schema/report_binding.schema.json`; and the fixture data under
`tests/fixtures/roots_registry/`.

**Explicitly NOT authored under this freeze:** the resolver, the conformance checker, the fixture
harness, tests, CI wiring, generated-view repair, and the stale node-count prose repair — all of which
are specified above and implemented only after the contract referee returns.

**Never in scope for this packet:** running science, touching semantic/N2 execution, probing host
controls, granting any Living Mind or architecture-rung credit, or opening `LM-CURVATURE-ADDRESS`.

---

## 8. Review gates

A **genuinely fresh contract referee** — a new actor, not `fresh-roots-contract-referee`, with no
authorship of v1.0 or v1.1 and no prior informal review ownership — reviews **this exact v1.1
descendant** before any implementation. The prior FATAL authorises no promotion and no implementation;
this document does not lift it, it answers it.

A **distinct fresh software referee** (`fresh-roots-software-referee`) reviews the exact built candidate
and its failure paths before any execution or integration decision.

Per `AGENT.md §0.1`, a review that finds nothing is a failed review, and a referee that cannot return
FATAL must be re-prompted until it can. The specific thing a fresh referee should attack first: **§4 is
a promise, not a mechanism.** Eighteen obligations with no implementation is a larger surface than v1.0's
two false conditionals, and the honest labelling of that gap is not the same as closing it.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
