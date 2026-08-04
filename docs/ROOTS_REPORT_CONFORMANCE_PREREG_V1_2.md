# ROOTS AND REPORT CONFORMANCE — PREREGISTRATION v1.2 (2026-08-03)

**Packet** `OPS-ROOTS-REPORT-CONFORMANCE-V2` · **claim** `OPS-CONTROL-INTEGRITY` ·
**lane** operations · **author** `claude-fable`, role `author`, session
`20260803T234230Z-claude-fable-4f2e7d78`.

**This document is a FREEZE CANDIDATE and it is DESIGN ONLY.** No resolver, no conformance checker,
no CI wiring, no `foundationctl` change and no `tests/test_*` case is authored under it. **Operations
evidence only:** no physics, semantic, empirical, theorem, Living Mind capability, architecture-rung
credit, hostile semantic smoke or host-security probing is sought or granted here.

---

## 0. Lineage, bound explicitly

| role | commit | tree |
|---|---|---|
| v1.2 design base (this document's parent) | `236f75b74a8b988e10269c830bc31188309f4eb6` | `1794563ec4c969d7ae533db616d546c80ea0f5fd` |

Both were read with `git rev-parse HEAD` and `git rev-parse HEAD^{tree}` in this worktree, not copied
from any earlier document. The base is the packet-birth handoff commit
`program: hand off roots conformance v2 bootstrap`, a descendant of the V2 packet-birth commit
`51d3831` and of the retirement commit `1a5d23b`.

**The exact v1.2 design commit and design tree cannot appear in this document**, because they are the
commit and tree that *contain* this document. They are recorded, exactly, in this generation's
`record-artifact` receipt events and restated in its handoff event. A reviewer should read them from
there and confirm that this file's bytes are the bytes those receipts bind.

### Disposition of the retired lineage

`docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_0.md`, `docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_1.md`,
`program/repositories.json`, `program/schema/repositories.schema.json`,
`program/schema/search_receipt.schema.json`, `program/schema/report_binding.schema.json` and
`tests/fixtures/roots_registry/` are **HISTORICAL NEGATIVE INPUT ONLY**. They are not members of this
cohort. **No value was copied from any of them.** Every fact in the v1.2 registry was re-derived in
this session by executing Git and capturing the raw output. No v1.0/v1.1 receipt, artifact object or
review authority transfers, and no property they claimed is inherited here.

The v1.0 fresh contract referee's FATAL —
`docs/referee_transcripts/ROOTS_REPORT_CONFORMANCE_CONTRACT_REFEREE_2026-08-03.md`, 11,164 bytes,
SHA-256 `c900a046b50c8cc0ab94cd9e1845a928f7295c6dc00858744418e80c5f817ad9`, Git blob
`aae60bc42f7047f210757e07bc569db6446aacd2` — was read in full in this session and is the reason this
document exists. It remains in the tree unchanged.

---

## 1. What actually went wrong, verified rather than recounted

Two failures killed the v1.1 cohort. Both were *fabricated evidence*, not drafting slips, and both
were re-verified here rather than accepted on report.

**(a) A certified count for a search that was never executed.**
`tests/fixtures/roots_registry/S_C3.json` certified `result_count: 0` for query
`WEIGHTED-VORTICITY-GRADIENT` at pinned FOUNDATION commit `4c5ffba`. Re-executed in this session:

```
git grep -c -z -I --no-color -F -e WEIGHTED-VORTICITY-GRADIENT 4c5ffba2dd886064c66329527fb1626fc8ae0be3
→ exit 0, 13 matching files, 19 matching lines
```

The certified control was false about a fact that a two-second read-only command settles. It was
false because a human or a model wrote the number.

**(b) A bound value the report never printed.** `tests/fixtures/roots_registry/B_C4.json` bound JSON
Pointer `/components/0/verified_at/entry_count` — value 1032 — while the report span it named printed
`361`, which is the *other* component's number. The v1.1 contract authenticated the *source* of a
value and never proved the *report* printed it.

Third, structurally: **19 of the 20 fixture paths named by the v1.1 schemas did not exist on disk**
(the schemas said `R_A4_duplicate_root_id.json`; the tree held `R_A4.json`). Nearly every obligation
was bound to nothing, so nothing could fail.

**The general lesson v1.2 is built around: an obligation discharged by a written assertion is not an
obligation. It must be discharged by a captured execution, by a byte comparison, or by a resolvable
path — and the discharge must itself be a committed object.**

---

## 2. The six frozen constraints

These six are the whole contract. They are deliberately small.

### Constraint 1 — canonical refs only

Each sovereign root declares **exactly one fully qualified canonical ref**. There is no ref-domain
enum anywhere in v1.2: no all-refs mode, no branch-union mode, no worktree-union mode, no
"governed vs ungoverned ref" distinction.

*How it is expressed.* `program/schema/repositories_v1_2.schema.json` gives each root a single
`canonical_ref` matching `^refs/heads/[A-Za-z0-9][A-Za-z0-9._/-]*$`, and every object in both
registry and receipt schemas sets `additionalProperties: false`. A ref-domain field therefore has no
vocabulary in which to be written. Evidence for a pending edge may cite **only** the canonical ref:
the v1.1 registry cited branch `codex/nds0-carrier-stream-v1-2` as evidence for the vendor manifest;
v1.2 records only that the path resolves to zero tracked entries at the canonical ref, and the edge
stays pending.

*What this does NOT do.* It does not verify that a receipt's declared ref is the registered one —
that is obligation **VO-3**, a cross-document comparison no schema can perform.

### Constraint 2 — generated reports only

Only a report emitted by a **pinned renderer**, which in the same pass emits a **typed slot
manifest**, is conformant. There is no annotated-prose mode, no hand-authored governed span, no
free-form verdict field, and no verdict exemption.

*How it is expressed.* `program/schema/report_binding_v1_2.schema.json` requires
`report.renderer.renderer_id` to be the constant `roots_report_renderer_v1_2` and
`report.renderer.template_id` to be `roots_report_md_v1`, binds the renderer module's path and
SHA-256, requires a digest-bound `slot_manifest`, and forbids additional properties. `slot_role` is a
closed enum of the ten roles the renderer emits.

*What this does NOT do.* It does not prove the named renderer produced the named bytes. Re-rendering
is an implementation obligation; today the evidence is that the cohort's report **was** produced by
that renderer in this run, and that its digest is bound.

### Constraint 3 — positive controls captured from real executions

Every positive search-control fixture is captured from an **actual read-only process execution**.
Raw stdout, raw stderr, exit status, argv, stdin, filters, tool identity and the resolved Git objects
are preserved verbatim. **No result body and no result count may be typed by a human or a model.**

*How it is expressed.* `tests/fixture_generators/roots_report_conformance_v1_2/generate.py capture`
runs each query under a forced environment (`LC_ALL=C`, `TZ=UTC`, global and system Git config
disabled) and archives byte-exact stdout/stderr as base64 with their SHA-256 and byte counts. The
`derived` counts and result paths in every receipt are produced by the declared tool contract
`git-grep-fixed-string-count-nul-v1` parsing those preserved bytes — they are a *function of the
capture*, never an input to it. The only hand-authored inputs in the cohort are questions: root ids
and roles, the canonical ref name, component ids and subpaths, the query strings, and the pathspec
filters.

*What this does NOT do.* It does not bind the inherited process environment (`PATH` is inherited and
recorded as unbound) and it does not bind the Git executable in a portable way; see §6.

### Constraint 4 — adversaries are deterministic single-fault mutations

Every rejecting fixture is produced **by code** as exactly one named semantic fault injected into a
named captured positive control. Each records its mutation operator, JSON Pointer, before and after
values, fault class, whether digests were resealed, and the obligations expected to fire.

*How it is expressed.* `generate.py emit` derives all 16 adversaries from the 5 controls; nothing in
`tests/fixtures/roots_report_conformance_v1_2/mutations/` is hand-written. Fixture files are
envelopes (`{"fixture": …, "document": …}`) so a fixture carries its own provenance and fault record
without polluting the document under test. The freeze manifest's `fixture_ledger` binds parent
control, fault class, expected verdict and expected detectors for every one.

*What this does NOT do.* Single-fault coverage is not exhaustive coverage. These 16 are the faults
this cohort claims to catch; a fault outside the set is outside the evidence.

### Constraint 5 — one digest over the whole execution record

Raw argv, stdin/query bytes, filters, resolved objects, raw outputs, counts and exit status are
**content-bound together**, so no value can be edited in isolation.

*How it is expressed.* Two nested digests. `execution_digest` is SHA-256 over the canonical
serialization of one execution record excluding itself — argv, argv digest, tool identity, env
overrides, stdin, timestamps, exit status, and both output streams with their digests and byte
counts. `receipt_digest` is SHA-256 over the whole receipt document excluding itself, covering the
query, filters, per-root canonical refs and resolved objects, every embedded execution, every derived
count and the conclusion. Canonical serialization is fixed:
`json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")`.

*What this does NOT do — and this is the important part.* **A digest binds an editor, not a liar.**
An adversary that edits a value and reseals every digest produces a perfectly self-consistent
document. That is why constraint 3 requires the *raw bytes* and not merely a signed summary of them:
fixture `SR_M02_fabricated_count_resealed` is exactly that adversary, the pinned schema **accepts**
it, and it is caught only by re-parsing the stdout the record still carries.

### Constraint 6 — report bytes must equal the rendered selected value

For every governed report value, the canonical rendered bytes of the selected source value must equal
the designated report-span bytes **exactly, byte for byte**.

*How it is expressed.* `render_value` is total and tiny: `raw_string` is the UTF-8 encoding of a JSON
string, `decimal_int` is the ASCII decimal form of a JSON integer, and nothing else exists. Each
binding declares `span.byte_offset` and `span.byte_length` into the report's byte string, plus the
rendered bytes and their digest. The obligation is
`report_bytes[byte_offset : byte_offset + byte_length] == rendered_bytes` (**VO-16**). The complete
report bytes and digest are bound, and `selected_value` admits only a leaf scalar, so an intermediate
object cannot be selected.

*What this does NOT do — stated plainly and made into a committed adversary.* **Exact span equality
proves the report printed the bound value; it does NOT prove the report printed it in the slot that
claims it.** If two slots happen to render identical bytes, a binding can point at the wrong one and
still satisfy byte equality. `RB_M03_slot_key_swapped_identical_bytes` is precisely that object —
both roots declare `refs/heads/main`, so the swap passes VO-16 — and it is rejected only by **VO-13**,
the typed slot manifest agreement. Constraint 6 is necessary, not sufficient; the slot manifest is
load-bearing and v1.2 says so rather than letting a reader assume otherwise.

### Plus: one lifecycle-receipted freeze manifest

`docs/referee_transcripts/ROOTS_REPORT_CONFORMANCE_V1_2_FREEZE_MANIFEST.json` binds every design
input — this preregistration, the versioned registry, all four schemas, all three generator modules,
the verifier module and generator README, the capture bundle, the generated report and its slot
manifest, the fixture index, and every control and adversary — by exact path, byte count, SHA-256 and
Git blob id, together with the pinned toolchain. **No unmanifested design input may authorize
freezing.** The manifest is itself governed by
`program/schema/roots_report_conformance_manifest_v1_2.schema.json`.

---

## 3. How constraints 3, 4 and 6 make the two v1.1 fabrications structurally unavailable

**Against fabrication (a) — a certified count for a search never run.**

1. Constraint 3 removes the authoring seat. A count is not a field an author fills; it is the output
   of `parse_git_grep_counts` applied to preserved stdout bytes. To *write* a count, one must produce
   stdout bytes that parse to it.
2. Constraint 5 means editing the count after the fact breaks `receipt_digest` — fixture
   `SR_M01_fabricated_result_count`, which the pinned schema also rejects because exit status 0
   cannot coexist with zero matches.
3. Constraint 3's *raw byte* requirement defeats the resealed version. `SR_M02_fabricated_count_resealed`
   repairs every internal cross-check, flips the exit status to 1, rewrites the conclusion to
   `program_wide_absence`, and reseals every digest. **The schema accepts it.** It fails because the
   stdout it still carries parses to 13 matching files (**VO-8**).
4. Constraint 4 guarantees this adversary exists as a committed object rather than as an argument in a
   handoff, and the freeze manifest binds it by digest.

The residual is honest: a forger who *also* replaces the raw stdout with fabricated bytes defeats
every intra-document check. That is why **VO-4** (re-resolve the canonical ref) and the re-execution
self-check in `verify.py` exist, and why the search is pinned to a content-addressed commit that
anyone can re-run. It is not defeated by the document; it is defeated by re-execution.

**Against fabrication (b) — a bound value the report never printed.**

1. Constraint 6 makes the v1.1 defect a byte comparison rather than a matter of trust.
   `RB_M01_span_points_at_sibling_slot` reproduces B_C4 exactly: the binding authenticates
   COMPRESSION's entry count `1032` while pointing at the span that prints LATTICE-ENGINE's `361`.
   Mechanically, in this run, exactly one of 34 spans differs and the fixture is rejected.
2. Constraint 2 supplies the slot manifest that closes the residual identical-bytes case (**VO-13**,
   with `RB_M03` as its committed adversary).
3. Constraint 4 supplies the mirror-image fault `RB_M02_bound_value_replaced` (right span, wrong
   value) and the typed-selection fault `RB_M04_pointer_to_intermediate`, both code-generated.

---

## 4. Validator obligations — stated as obligations, honestly

**v1.2 makes no unrepresentability claim on any schema's behalf beyond the vocabulary claims stated
in §2.** The v1.0 FATAL turned on a preregistration that said two schema conditionals made a
partial-scope program-wide absence *unreachable*; that was false, and the same mistake will not be
repeated in different words. Pure JSON Schema cannot compare values across instance locations, cannot
read another document, cannot resolve a Git ref, and cannot recompute a digest. Everything below that
requires any of those is a **checker obligation**, and every one has at least one committed fixture.

**Pinned validator:** `python-jsonschema` 4.25.1, `Draft202012Validator`, dialect
`https://json-schema.org/draft/2020-12/schema`. Every fixture records that identity, the schema file
path and the schema's SHA-256 in `fixture.schema_binding`, and records the validator's **observed**
verdict on its document in `fixture.schema_verdict` — computed by running the validator at emit time,
never asserted.

### Closed by the pinned schema (per object, locally)

| id | obligation | schema mechanism |
|---|---|---|
| VO-10 | git-grep outcome mapping: exit 0 ⇔ ≥1 matching file; exit 1 ⇔ 0; any other exit is not evidence | `exit_status` restricted to `{0,1}`; two per-leg `if/then` |
| VO-11 | conclusion typing vs scope kind and totals | three `if/then` on `conclusion.claim_type` |
| VO-17 | a governed slot selects a leaf scalar of the declared type | `selected_value` typed `["string","integer"]` plus renderer/type agreement |
| — | constraint 1 and constraint 2 *vocabulary* | closed enums/consts plus `additionalProperties: false` throughout |

### Open — the checker's obligations

| id | obligation | committed fixture |
|---|---|---|
| VO-1 | **the decisive one.** A program-wide claim requires `{roots_searched[*].root_id}` to EQUAL the sovereign-root set read out of the registry bytes the receipt binds | `SR_M04_shrunk_declared_universe` |
| VO-2 | `scope.root_ids` equals the searched set, no duplicates | `SR_M03_dropped_searched_root` |
| VO-3 | per-root `canonical_ref`/`root_commit` equal the registry's for that id | `SR_M05_noncanonical_ref` |
| VO-4 | `resolved_commit`/`resolved_tree` equal what the canonical ref resolves to on re-execution | `SR_M06_resolved_commit_not_ref_tip` |
| VO-5 | `execution_digest` recomputes | `SR_M08_stdout_digest_broken` |
| VO-6 | `receipt_digest` recomputes | `SR_M01_fabricated_result_count` |
| VO-7 | stdout/stderr digests and byte counts recompute from the preserved bytes | `SR_M08_stdout_digest_broken` |
| VO-8 | derived counts and result paths are exactly the tool contract's parse of raw stdout | `SR_M02_fabricated_count_resealed` |
| VO-9 | `argv[argv_query_index]` is the declared query and argv's pathspec section is exactly the declared filters | `SR_M09_argv_query_divergence`, `SR_M11_filters_dropped` |
| VO-12 | the bound report's digest and byte count equal the named file's bytes | `RB_M05_report_digest_broken` |
| VO-13 | every `slot_key` exists in the bound slot manifest with exactly this offset, length, role and renderer | `RB_M03_slot_key_swapped_identical_bytes` |
| VO-14 | every `json_pointer` resolves, in the digest-verified source, to `selected_value` | `RB_M02_bound_value_replaced` |
| VO-15 | `render(selected_value, value_renderer)` equals the declared rendered bytes | covered by RB_M02/RB_M04 |
| VO-16 | **constraint 6:** `report_bytes[offset : offset+length] == rendered_bytes` | `RB_M01_span_points_at_sibling_slot` |
| VO-17 | leaf typing and slot-role admissibility (schema-closed for the declared type; the *agreement with the resolved value* is open) | `RB_M04_pointer_to_intermediate` |
| VO-18 | every design input is manifested with matching path, bytes, SHA-256 and Git blob, and no cohort file is unmanifested | freeze manifest + `verify.py` §6 |
| VO-19 | every repository-relative path any cohort object references resolves on disk | `verify.py` §5 |
| VO-20 | every adversary names an existing parent control and exactly one fault; unchanged controls accept | `INDEX.json` + freeze manifest ledger |

Additionally open and named here so no reader assumes otherwise: **unique-by-key** identity (JSON
Schema's `uniqueItems` compares whole items, not selected keys, so two roots may share an `id` and
still validate) and **referential integrity** of every `parent_root_id`, typed endpoint and hazard
reference. Both are checker obligations. v1.0's handoff claimed the schema already had them; that
claim is withdrawn and not restated.

---

## 5. The registry, re-verified from scratch in this session

Every value below was produced by capturing raw output from a read-only Git execution in this
session — 17 executions archived in
`tests/fixtures/roots_report_conformance_v1_2/capture/execution_bundle.json`. Nothing was copied from
v1.1.

**Sovereign roots**, each at its single canonical ref `refs/heads/main`:

| root | role | root commit | resolved commit | resolved tree |
|---|---|---|---|---|
| `FOUNDATION` | court | `5f21c5c4bb6b0f8521509d2907fb7ec71ca3bcec` | `4c5ffba2dd886064c66329527fb1626fc8ae0be3` | `683d6162f6a1cb3571e35ca58072b7cefd91500d` |
| `WAYFARING` | mine | `8815f291814c23ed45103d26e5bf891e0461b5bc` | `e2450e26cd737c8fbb9780d6e23148d72b267971` | `2442f6bc3d77138f35410b412c8fdec2b85253a2` |

**Components of `WAYFARING`**, counted by `git ls-tree -r -z --name-only` (tracked blob entries,
trees excluded — the count's definition is part of the tool contract, not folklore):

| component | subpath | tracked entries | subtree object |
|---|---|---|---|
| `COMPRESSION` | `06_intelligence/coherence_lattice/coherence-lattice-compression` | 1032 | `083609eedb3b66b061a070126d714a15035ce2f5` |
| `LATTICE-ENGINE` | `06_intelligence/coherence_lattice/lattice_engine` | 361 | `29d382e73ff399ef14314fa5c0679c2d4aa01f98` |

**Checkout hazard.** FOUNDATION's primary working directory sits at
`06_intelligence/coherence_lattice/foundation`, a filesystem location under WAYFARING — but that path
resolves to **0 tracked entries** in WAYFARING's canonical tree. It is a filesystem neighbour, not a
member. The hazard is reading whichever branch that directory happens to hold as if it were
canonical; a resolver must resolve the canonical ref and compare.

**Pending import, still pending.** The vendor provenance manifest at
`06_intelligence/coherence_lattice/coherence-lattice-compression/scripts/analysis/lmh_vendor/PROVENANCE.md`
resolves to **0 tracked entries** at WAYFARING's canonical ref. Under constraint 1 no other ref may be
cited as evidence, so the `COMPRESSION → FOUNDATION` edge stays pending. Its endpoints are typed
(`{kind: component, root_id: WAYFARING, component_id: COMPRESSION}` consuming
`{kind: root, root_id: FOUNDATION}`), so the component-level fact can never be widened to
"WAYFARING consumes FOUNDATION" — the v1.0 F5 finding, closed by shape.

**Pin semantics.** `resolved_commit` is a **pin taken at capture time, not a currency claim.** The
design cohort that produced this registry is **not** an ancestor of the court's canonical ref at pin
time; it lives on its packet branch until lawfully merged.

---

## 6. Mechanically demonstrated in this run — and nothing beyond it

Produced by `python3 tests/fixture_generators/roots_report_conformance_v1_2/verify.py` against the
committed cohort:

- **Control re-execution.** All 5 captured searches were independently re-run. 5/5 reproduced the
  identical exit status, byte-identical stdout (SHA-256 equal), and identical derived counts.
- **Searches, captured.** `WEIGHTED-VORTICITY-GRADIENT`: FOUNDATION 13 files / 19 lines, exit 0;
  WAYFARING 0 / 0, exit 1 — so the program-wide conclusion is `present`, and a WAYFARING-only receipt
  claiming program-wide absence would be false about a real fact. Filtered to `program/` excluding
  `program/events`: FOUNDATION 3 files / 5 lines, exit 0. `ROOTS-V12-ABSENCE-PROBE-9F3A2C`: 0 / 0,
  exit 1 in **both** roots — the cohort's one lawful program-wide absence, pinned to those commits.
- **Cohort size.** 21 fixtures: 5 positive controls (4 search receipts, 1 report-binding document
  covering all 34 governed slots) and 16 single-fault adversaries.
- **Schema verdicts, observed not asserted.** 17 of 21 documents are accepted by the pinned validator;
  4 are rejected by it. Every recorded `schema_verdict` matched the verdict observed at verification
  time. **12 of the 16 adversaries are schema-accepted** — the checker obligations are the entire
  defence for those, which is why §4 enumerates them rather than claiming the schemas suffice.
- **Obligation evaluation.** All 5 controls accept with zero failing obligations. All 16 adversaries
  reject, and each rejects on at least one of the obligations it declared it would trip.
- **Constraint 6.** 34 of 34 governed slots satisfy `report_bytes[offset:offset+len] == rendered
  bytes`. The deliberate span adversary `RB_M01` breaks exactly one span and no others.
- **Referenced-path integrity.** Every repository-relative path referenced by any cohort object —
  registry, all four schemas, the capture bundle, the slot manifest, the fixture index, every fixture,
  the freeze manifest, and the backticked paths in this document and the generator README — resolves
  on disk. Zero missing. This is the direct answer to the v1.1 defect where 19 of 20 schema-named
  fixture paths did not exist.
- **Freeze-manifest completeness.** Every design input verifies against its recorded byte count,
  SHA-256 and Git blob id, and no file in the cohort's directories is absent from the manifest.

The exact counts and per-fixture verdicts are restated in this generation's handoff.

---

## 7. Open, unproven, and deliberately out of scope

Stated plainly, because a contract that hides its gaps is how the last two generations died.

1. **No checker exists.** Every "open" obligation in §4 is an obligation, not an implementation.
   `verify.py` evaluates them over *this cohort* as design evidence; it is not the v1.2 conformance
   checker, is not wired into `foundationctl`, `ci/` or `tests/`, and must not be cited as one.
2. **`foundationctl.schema_errors` cannot execute these schemas.** The current implementation does not
   support `$ref`, `allOf`, `if`/`then` or cross-document constraints, so wiring these schemas into it
   naively would silently discard their load-bearing rules. Any future integration must pin a full
   Draft 2020-12 implementation. Nothing in this cohort is validated by `foundationctl` today, and
   `foundationctl check --strict` passing says nothing about it.
3. **Renderer provenance is bound but not re-derived.** The report's renderer identity and module
   digest are bound; re-rendering from the registry and receipts and comparing bytes is an
   implementation obligation.
4. **The toolchain binding is partly non-portable.** `git --version` stdout bytes are bound
   portably; the Git and Python executable digests are host-observed and labelled as such. The
   inherited environment (notably `PATH`) is recorded as *not* bound.
5. **Single-fault coverage is not exhaustive.** 16 named faults are caught. Multi-fault adversaries,
   an adversary that replaces the raw stdout wholesale, and any fault outside the set are outside this
   evidence. Re-execution — not the document — is the defence against fabricated raw bytes.
6. **The absence probe is pinned, not eternal.** `ROOTS-V12-ABSENCE-PROBE-9F3A2C` is absent at the two
   captured commits. It necessarily *exists* at any later FOUNDATION commit that contains this cohort.
   That is correct behaviour for a pinned observation and is stated so nobody reads SR-C2 as a
   standing claim.
7. **No lifecycle promotion is sought.** The packet stays `proposed`. Freezing, implementation and any
   stage transition require a genuinely fresh contract referee — `fresh-roots-v12-contract-referee` —
   to review this exact cohort first, and a distinct fresh software referee to review any later built
   rig.
8. **This grants no science.** No claim, rung, organ token, capability or empirical result is opened,
   closed or supported by anything here.

---

## 8. Freeze scope

The freeze candidate is the exact byte content, at the design commit, of:

- `docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_2.md` (this document)
- `program/repositories_v1_2.json`
- `program/schema/repositories_v1_2.schema.json`
- `program/schema/search_receipt_v1_2.schema.json`
- `program/schema/report_binding_v1_2.schema.json`
- `program/schema/roots_report_conformance_manifest_v1_2.schema.json`
- `tests/fixture_generators/roots_report_conformance_v1_2/` (all modules and the README)
- `tests/fixtures/roots_report_conformance_v1_2/` (capture bundle, controls, mutations, report, slot
  manifest, `INDEX.json`)
- `docs/referee_transcripts/ROOTS_REPORT_CONFORMANCE_V1_2_FREEZE_MANIFEST.json`

all bound by the freeze manifest, and each registered by its own `record-artifact` receipt against
packet `OPS-ROOTS-REPORT-CONFORMANCE-V2` and session `20260803T234230Z-claude-fable-4f2e7d78`.
