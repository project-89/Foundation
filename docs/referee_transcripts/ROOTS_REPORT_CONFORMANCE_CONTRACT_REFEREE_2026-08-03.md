# ROOTS AND REPORTING CONFORMANCE — FRESH CONTRACT REFEREE (2026-08-03)

**Packet:** `OPS-ROOTS-REPORT-CONFORMANCE`  
**Review kind:** design  
**Verdict:** **FATAL**  
**Referee:** `fresh-roots-contract-referee` (`openai`, role `referee`)  
**Independence:** fresh actor; distinct from author `claude-fable`; no candidate authorship,
implementation, science execution, or prior informal review ownership.

## Exact reviewed lineage

- Author design commit: `2b4500888ba3d1b50fae894029e9e8de8af49547`
- Author design tree: `a5b7e38a4db9cc207a350be40f85046339a4fbc1`
- Design parent/base: `2a9ba9aa0b8bab129d5787a4dcabd3987c741fdc`
- Base tree: `3e53d5ba4c9b00f8a5d5e6b049daf8d834248d77`
- Final author handoff commit: `391ebb92aeddcc45b7a4116896d5da4b9eb2fb76`
- Final author handoff tree: `06ee938313be9e543479d31113013e1dd59c6e3a`
- Design is an ancestor of the final handoff; the final handoff worktree was clean.

The reviewed artifact receipt is
`20260803T175357Z-OPS-ROOTS-REPORT-CONFORMANCE-artifact-186c738725c5`.
Its content hash recomputes to
`186c738725c5fcf09d39eb5c2c815cbfa4a286e21a5953c089c15fe685699811`.
It truthfully binds `docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_0.md` at the design commit:
10,572 bytes, SHA-256
`3c67074ca7da8fe43c987fef46c4ccc8f302cbe94e4547b7c646665a088335b9`, Git blob
`fb0db60e2694267aa070e46a515e36a9a414e29d`.

## Scope and method

This was a static/read-only, FATAL-capable contract audit. No candidate file was edited; no CI,
experiment, semantic/N2 action, curvature work, or host-security probe ran. The audit inspected the
packet, preregistration, roots registry, both new schemas, author artifact/handoff events, policy,
packet/event schemas, and the relevant `foundationctl` validator and transition machinery. It also
validated adversarial in-memory objects against the declared Draft 2020-12 schemas and checked the
declared Git facts at the exact canonical refs.

## Verdict basis — load-bearing hard stops

### F1. Partial scope can still express a program-wide absence

The central frozen claim in the preregistration, lines 78–84, is false. The search-receipt schema
accepts a receipt with all of the following simultaneously:

- only `FOUNDATION` in `roots_searched`, despite the bound registry also naming `WAYFARING`;
- `roots_omitted=[]` and `roots_unavailable=[]` supplied by the receipt writer;
- no `filters.ref_domain` field;
- `resolved_ref="not-main"` and arbitrary syntactically shaped commit/tree IDs;
- `exit_status=17`;
- `conclusion.claim_type="program_wide_absence"` and `scope="complete"`.

This exact counterexample validates under `jsonschema` 4.25.1's Draft 2020-12 validator. The cause is
structural: `roots_searched` requires only one item; the schema never compares its root-ID set to the
root set in the bound registry; omissions are self-reported; `ref_domain` is optional; and no
successful exit or canonical-object equality is required for absence. The two conditionals at
`program/schema/search_receipt.schema.json:141-173` therefore do not make partial-view-as-total
unrepresentable. They only constrain a writer who has already declared omissions honestly.

This defeats the packet's primary objective and is independently sufficient for FATAL.

### F2. `uniqueItems` is not unique identity, and referential integrity is absent

The declared registry schema accepts each of these independently:

1. two distinct root objects with the same `id`;
2. two roots with the same `root_commit` identity;
3. a component whose `parent_root_id` is `MISSING`;
4. a component `verified_at` block whose ref and commit have no relation to the parent canonical ref,
   observation, or actual Git object.

JSON Schema `uniqueItems` compares complete array items, not a selected key. The schema contains no
cross-record or cross-object integrity mechanism. Consequently adversarial rows A1, A4, A5, and A9
are future implementation obligations, not properties of the frozen schema. The author handoff's
statement that the schema already has unique IDs and referential integrity is inaccurate.

### F3. The declared schema semantics are not Foundation's current semantics

No reference to `program/repositories.json`, `repositories.schema.json`, or
`search_receipt.schema.json` exists in `foundationctl`, `ci/`, `tests/`, or `.github/` at the author
handoff. More importantly, the current `foundationctl.schema_errors` implementation
(`foundationctl:558-617`) does not implement `$ref`, `allOf`, `if`/`then`, `maxItems`, or dynamic
cross-document constraints. Thus even wiring these schemas naively into the existing validator would
silently discard their load-bearing rules.

`foundationctl check --strict` passes at the final author handoff descendant (30 claims, 17 packets,
372 events, 18 organs, 255 Lean nodes), but that PASS is unrelated to the new registry and schemas.
The contract must pin and test the validator semantics it relies upon rather than infer them from a
strict check that never reads these files.

### F4. The design artifacts are not lifecycle-frozen

The artifact receipt itself is valid, but the packet entry for the preregistration remains
`status="expected"` and contains no SHA-256, byte count, commit, or `receipt_event_id`. The registry
and both schemas—called frozen artifacts by the preregistration—also remain unreceipted `expected`
entries without `gate_role="freeze_candidate"`.

Current `proposed -> frozen` machinery requires the reviewed receipt to identify an exact packet
artifact in an authorized candidate status (`present`). As assembled, this generation cannot
lawfully rotate to frozen. More fundamentally, the registry and schemas could later change without
the artifact lifecycle detecting drift, even though the prose calls them frozen design objects.

### F5. The known component-level consumption edge is unrepresentable

The registry correctly classifies `COMPRESSION` as a component of `WAYFARING`. But the `consumes`
schema accepts only `consumer_root_id` and `supplier_root_id`. The known pending relationship is
specifically `COMPRESSION` consuming a frozen `FOUNDATION` snapshot. Naming `WAYFARING` as consumer
would silently promote a component fact to the entire mine; naming `COMPRESSION` in a field declared
as a root ID would violate the intended type. The seam that motivated `pending_import` therefore
cannot later become live without another scope error.

### F6. Reporting conformance is not yet a frozen, decidable contract

The prose requires a repository-relative path, JSON Pointer, selected bytes, digest, commit, and
tree, but no binding schema is part of the design. It does not freeze:

- the sovereign root identity and artifact blob identity;
- whether JSON Pointer selects a raw lexical span or a canonically serialized JSON value;
- the canonicalization and digest algorithm for non-string values;
- the renderer/template identity;
- the decidable boundary of a "governed" figure or verdict.

Without those definitions, two implementations can disagree while both claim conformance, and
unbound free prose can remain outside the checker. This leaves the second half of the packet's
objective at prose strength.

## Verified facts that survive review

The factual census beneath the defective contract is strong:

- `FOUNDATION` root commit is
  `5f21c5c4bb6b0f8521509d2907fb7ec71ca3bcec`; `refs/heads/main` is
  `4c5ffba2dd886064c66329527fb1626fc8ae0be3`, tree
  `683d6162f6a1cb3571e35ca58072b7cefd91500d`.
- `WAYFARING` root commit is
  `8815f291814c23ed45103d26e5bf891e0461b5bc`; `refs/heads/main` is
  `e2450e26cd737c8fbb9780d6e23148d72b267971`, tree
  `2442f6bc3d77138f35410b412c8fdec2b85253a2`.
- At exact `WAYFARING@main`, the declared component paths contain 1,032 and 361 tracked entries.
- The proposed vendor manifest is genuinely absent at `WAYFARING@main`; keeping the edge pending is
  correct.
- The actual registry contains no host-specific absolute filesystem paths.
- Candidate, receipt, and handoff ancestry and content hashes are internally consistent.

These facts do not cure F1–F6, but they should be preserved in the repair.

## Provenance corrections

The handoff summary names base `2a9ba9a` and base tree `3e53d5b`, but omits the design candidate tree.
The exact design tree is `a5b7e38a4db9cc207a350be40f85046339a4fbc1`; the exact final handoff tree is
`06ee938313be9e543479d31113013e1dd59c6e3a`. Future handoffs should bind both pairs explicitly.

The claimed four schema demonstrations and two `record-artifact` hangs have no committed command,
fixture, raw log, toolchain, or validation receipt; the handoff `validation` array is empty. They may
be useful diagnostic observations, but they are not durable evidence and must not be cited as such.

## Minimal versioned repair required before fresh review

1. Author a v1.1 descendant/amendment; preserve v1.0 and its receipt unchanged.
2. Freeze an exact versioned root universe. The executable validator must load the exact committed
   registry and require a unique, disjoint, exhaustive partition:
   `searched ∪ omitted ∪ unavailable = registry roots`.
3. Require `ref_domain`, successful exit, unique searched IDs, exact root identity, and canonical
   object/ref correspondence. A program-wide absence additionally requires every root searched and
   zero results. Add the exact one-root/noncanonical/nonzero-exit bypass above as a mandatory negative
   fixture.
4. Pin validator semantics: either a named full Draft 2020-12 implementation/toolchain or explicit
   Foundation cross-object checks. Wire the registry and receipt validation into strict validation
   and CI; do not rely on unsupported `foundationctl.schema_errors` keywords.
5. Enforce unique and disjoint root/component IDs, unique root identities and `path_env` names,
   existing parents, exact canonical-ref/commit/path verification, observation object validity, and
   typed endpoint integrity.
6. Give `consumes` typed root-or-component endpoints so `COMPRESSION -> FOUNDATION` is expressible
   without widening it to `WAYFARING -> FOUNDATION`.
7. Add and freeze a reporting-binding schema containing root ID/root identity, commit, tree, blob,
   path, JSON Pointer, exact raw-span or canonical JSON-value semantics, digest, renderer identity,
   and the governed-field rule.
8. Resolve the artifact-registration blocker without bypassing Foundation lifecycle. Before review,
   register the preregistration, registry, registry schema, search-receipt schema, and reporting
   binding schema as one causally coherent `present` freeze-candidate cohort with exact receipts.
9. Commit durable adversarial fixtures/controls and their validator/tool identities rather than
   relying on handoff prose.
10. Obtain a genuinely fresh review of the repaired exact descendant. No implementation or packet
    promotion is authorized by this FATAL.

## Final disposition

**FATAL.** The packet remains valuable and the underlying root census is mostly correct, but its
load-bearing claim—making partial scope unable to masquerade as total scope—is presently bypassable
by a schema-valid receipt. The lawful next state is `referee_blocked`, not `frozen`.
