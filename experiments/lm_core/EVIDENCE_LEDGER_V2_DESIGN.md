# Evidence ledger v2 — contract design

**Status: DESIGN ONLY. Authored under the AUTHOR role of packet `LM-CORE-RIG`,
session `20260805T172526Z-claude-fable-0712be2d`. No record was imported, no
record exists, and the live ledger was not modified.**

This document and `experiments/lm_core/evidence_ledger_v2.schema.json` are a
contract *proposal*. They are inert: nothing in the repository validates a
document against the v2 schema today, and the live ledger
`experiments/lm_core/evidence_ledger.json` is still schema v1 with
`"records": []`, exactly as it was. `experiments/lm_core/rig.py` implements
`validate_evidence_ledger` for v1 only and *rejects* any v2 document; migrating
it is a build-phase obligation (LO-13), not something this design performed.

The requested review is `fresh-lm-core-contract-referee`, **before** any
implementation or import.

---

## 1. Why v2 exists

Schema v1 is a fail-closed placeholder: one `records` array that must stay
empty. It has no vocabulary for the thing the packet actually needs, which is a
content-bound import of everything already known about the Living Mind organs —
including the parts that failed.

v2 must carry five kinds of knowledge as **separately typed, never collapsed**
families:

| family | what it is |
|---|---|
| `mechanism` | a claimed capability |
| `negative` | a result establishing that something does not work or does not exist |
| `retraction` | a previously asserted claim, withdrawn |
| `defect` | a flaw in an instrument, rig, contract, or process |
| `review` | an adjudication |

A negative is **not** a flag on a mechanism. A retraction is **not** a status
value. A defect is **not** a note. Each is a first-class record with its own
identifier space and its own required fields, and none of the five can be
reduced to a single "works" boolean.

Everything imported enters **creditless** and **unadjudicated**. The import is
archaeology, not promotion.

---

## 2. Topology: five sibling arrays, not one discriminated array

`records` is an **object** with exactly five members, each an array:

```
records: { mechanism: [], negative: [], retraction: [], defect: [], review: [] }
```

This is a deliberate departure from v1's flat `records` array, and the reason is
mechanical rather than aesthetic. The primary validator (§8) implements no
`if`/`then`, `oneOf`, or `allOf`. In a single heterogeneous array discriminated
by a `record_type` field, **per-type required fields would not be expressible**,
and every one of the five type contracts would degrade into a checker obligation
— exactly the failure mode this program has been burned by. With five arrays,
each array's `items` schema carries its own `required` list, its own
`additionalProperties: false`, its own `record_id` pattern, and a `const`
`record_type`. Type segregation becomes a property the artifact *has*, not a
property it *claims*.

`records` is `additionalProperties: false` with all five members `required`, so a
sixth family cannot be invented and none of the five can be deleted.

At design time all five arrays are empty. The `records` container holds no
record of any type.

---

## 3. Fields required on every record, in every family

| field | shape | purpose |
|---|---|---|
| `record_id` | `LMEV-{MECH,NEG,RETR,DEF,REV}-NNNN`, pattern pinned per family | identity; the prefix cannot cross families |
| `record_type` | `const` per family | redundant discriminator; a mislabelled record is invalid |
| `title` | non-empty string | human handle |
| `statement` | non-empty string | the exact assertion this record carries |
| `scope_ceiling` | non-empty string | what this record does **not** establish |
| `entry_state` | `const "legacy_discovered_unadjudicated"` | §6 |
| `credit` | six-member object, all `const false` / fixed authority | §6 |
| `states` | three orthogonal axes | §5 |
| `provenance` | root/ref/commit/path/sha256/blob/bytes | §4 |
| `evidence_tier` | enum of seven | §7 |
| `known_defects` | array of non-empty strings, `minItems: 1` | mirrors `experiments/lm_core/mechanisms.json`; an unsurveyed record must say so in words |
| `intended_integration_point` | kind / organ / flag / rungs / clocks / statement | §7 |
| `import_receipt` | session / actor / role / packet / time / event id | binds the import act to a coordination event |

`import_receipt.role` is `const "builder"`. A record imported under an **author**
lease is therefore structurally invalid — including any record this session could
have written. That is intentional.

Vocabulary is mirrored from `experiments/lm_core/mechanisms.json`
(`claim_id`, `organ_id`, `rung_ids`, `clocks`, `feature_flag`,
`counts_toward_gate`, `formal_nodes` → `formal_basis`, `empirical_artifacts`,
`known_defects`) and from the existing status triple
(`development_status` / `independent_validation` / `integration_status` → the
three axes of §5).

---

## 4. Provenance is mandatory and content-bound

Every provenance object requires **all** of:

`root_id` · `component_id` · `canonical_ref` · `commit` · `path` · `sha256` ·
`blob` · `bytes` · `resolution_status`

* `root_id` is restricted to the sovereign roots `FOUNDATION` and `WAYFARING`,
  mirroring `program/repositories_v1_2.json`. A component
  (`COMPRESSION`, `LATTICE-ENGINE`) is carried in `component_id` and can never be
  passed off as a root — the same distinction the roots registry exists to
  protect.
* `canonical_ref` must be a fully qualified `refs/heads/...` ref, per the
  registry's canonical-refs-only policy.
* `sha256` + `blob` + `bytes` bind the content, so a later edit at the same path
  is detectable.
* `resolution_status` is `const "resolved_at_named_commit"`. There is **no
  representable way** to file a source that did not resolve — the schema does not
  offer an "unresolved" value. This makes the *assertion* mandatory; it does not
  verify it. Verification needs Git access and is obligation **LO-4**.

Provenance appears at 13 sites (record root, formal bases, empirical artifacts,
the superseded assertion, its replacement, the forcing adjudication, every
retraction-completeness site, the defect fix, and the reviewed object). Because
the primary validator has no `$ref`, all 13 are written out in full; the probe
asserts all 13 are structurally identical so a copy-edit drift is caught.

---

## 5. Three orthogonal states — separately valued, never conjoined

`states` is an object with exactly three members and `additionalProperties:
false`:

```
states.demonstrated
states.independently_validated
states.integrated
```

Each member is itself an object:

| sub-field | meaning |
|---|---|
| `source_asserted_value` | the ladder value the **source** claims, preserved verbatim from the mine |
| `adjudicated_value` | what **this program** has adjudicated |
| `basis_record_ids` | the records that would justify a non-null value |
| `basis_note` | why, in words |

The three ladders share **no tokens**:

| axis | ladder |
|---|---|
| demonstrated | `demo_none` · `demo_source_asserted` · `demo_rig_reproduced` |
| independently_validated | `indep_none` · `indep_source_asserted` · `indep_fresh_review_passed` |
| integrated | `integ_none` · `integ_source_asserted` · `integ_rig_wired` |

Nine pairwise-distinct tokens, namespaced by axis. A value cannot migrate
between axes, and the enums are enforced by the primary validator.

Orthogonality is kept by four separate means:

1. three sibling sub-objects, no shared field;
2. three disjoint token vocabularies;
3. `additionalProperties: false` on `states`, so no rollup, no summary, no
   "ready" member can be added inside the block;
4. no field anywhere in the schema is a function of more than one axis.

In v2 every `adjudicated_value` is `const`-pinned to its axis null token
(`demo_none` / `indep_none` / `integ_none`), because v2 **is** the import schema
and this program has adjudicated nothing at import time. Promotion out of the
null token is not representable in v2; it requires a separately reviewed
successor schema. The source's own claim is *not* pinned — it is recorded, which
is how information survives without becoming credit.

The one thing the schema cannot do is stop a *downstream consumer* from
conjoining the three axes into one flag. That is obligation **LO-11**, and §9
specifies the board rule that must be tested.

---

## 6. Creditless entry, structurally

Two mechanisms, both enforced by the primary validator:

**`entry_state`** is `const "legacy_discovered_unadjudicated"` on all five
families. There is no other representable value.

**`credit`** is a closed object whose every member is a **typed boolean const
false**:

```
counts_toward_gate        : {type: boolean, const: false}
grants_claim_credit       : {type: boolean, const: false}
grants_rung_credit        : {type: boolean, const: false}
grants_capability_credit  : {type: boolean, const: false}
promotes_packet_stage     : {type: boolean, const: false}
authority                 : const "legacy_import_no_claim_capability_or_rung_credit"
```

The `type: boolean` next to each `const: false` is load-bearing, not decoration:
in Python `0 == False`, so a `const` alone would admit `0` and `1`. The probe
exercises exactly that mutant.

A record therefore has **no representable way** to assert capability credit or
gate participation. The truthfulness of the wider claim — that no *process*
grants credit from these records — is not a schema property; it depends on
`./foundationctl` policy and on the board rule of §9.

Additionally, `deterministic_controls[].import_status` cannot take a value
meaning "ran in this rig": the enum is
`specified_not_run` / `run_in_source_not_rig` / `unknown_at_import`. A legacy
import cannot claim rig execution it never had.

---

## 7. Evidence tier and integration point

`evidence_tier` (required on every record), strongest to weakest as written:

`formal_lean_proof` · `reproducible_certificate` · `receipt_bound_experiment` ·
`dev_receipt` · `logged_run_no_receipt` · `narrative_report_only` ·
`unassessed_at_import`

The ordering is documentary. No schema rule and no board cell derives authority
from it; comparing tiers is a checker/reviewer act.

`intended_integration_point` (required on every record):

| field | shape |
|---|---|
| `kind` | `organ_rung` · `rig_harness` · `contract_process` · `unassigned` (pinned to `organ_rung` for `mechanism`) |
| `organ_id` | the 18 architecture organs, or `NONE` |
| `feature_flag` | `organ.<lowercase>` or `none` |
| `rung_ids` | array of rung identifiers |
| `clocks` | subset of `C0`…`C5` |
| `statement` | non-empty prose |

The enums are closed against `program/architecture/living_mind.json`, which is
what makes the board derivation of §9 total. That the four fields are *mutually*
consistent with the architecture is obligation **LO-6**.

---

## 8. Per-family required fields

### 8.1 `mechanism` — a claimed capability

Universal fields **plus**:

| field | requirement |
|---|---|
| `claim_id` | `LM-...`, mirroring `mechanisms.json` |
| `mechanism_kind` | `formal_result` · `numerical_result` · `empirical_result` · `engineering_capability` · `instrument` |
| `intended_integration_point.kind` | `const "organ_rung"` — a mechanism must name an organ/rung |
| `formal_basis[]` | `{declarations[≥1], provenance}` — exact Lean declaration names bound to a resolvable file, e.g. `Foundation/Rung0_Substrate/Kuramoto.lean` as already done in `experiments/lm_core/adapters/u1_body_binding.json` |
| `empirical_artifacts[]` | `{kind, statement, provenance}` |
| `deterministic_controls[]` | **`minItems: 1`** |

Each control requires `control_id`, `control_kind`
(`ablation` · `shuffle` · `seed_permutation` · `null_carrier` ·
`truth_severance` · `carrier_corruption` · `arm_swap` · `frozen_source` ·
`language_removal` · `bit_replay`), `statement`,
`expected_outcome_if_mechanism_absent`, `control_can_win` (`const true`),
`stream_key` (`{organ, arm, episode, replicate}`, mirroring the rig's
`(root seed, organ, arm, episode, replicate)` keying) and `import_status`.

So the three bindings the packet asks for — intended organ/rung, feature flag,
deterministic controls — are all required, and a mechanism with no control is
rejected.

### 8.2 `negative` — first-class, not an annotation

Universal fields **plus**:

| field | requirement |
|---|---|
| `negative_kind` | `no_effect_under_control` · `claimed_object_does_not_exist` · `predicted_relation_absent` · `mechanism_was_dead_code` · `measurement_artifact_explained_result` · `vehicle_infeasible` |
| `falsified_statement` | the exact proposition shown false, quoted |
| `falsification_scope` | `{scope_kind, scope_statement, does_not_generalize_beyond, cohort_statement}` — all non-empty |
| `positive_control` | `{present: yes/no/unknown_at_import, statement}` |
| `bears_on_record_ids` | which records this negative bears on |

`scope_kind` ∈ `single_configuration` · `parameter_range` · `seed_cohort` ·
`implementation_family` · `architecture_class` · `within_this_rig_only`.

"What was falsified" is `falsified_statement`; "at what scope" is the whole
`falsification_scope` object, and `does_not_generalize_beyond` forces the ceiling
to be written down rather than implied. `positive_control` is required because a
null result without a control that could have won is not a negative result.

Negatives live in their own array with their own identifier prefix. Nothing in
the `mechanism` schema can hold a negative, and no boolean anywhere summarizes
one.

### 8.3 `retraction` — a withdrawn assertion

Universal fields **plus**:

| field | requirement |
|---|---|
| `superseded_assertion` | `{statement, asserted_record_id, asserted_provenance}` — the withdrawn text must be resolvable **at the commit where it was asserted** |
| `replacement` | `{replacement_kind, statement, replacement_provenance}`; kinds: `narrowed_claim` · `opposite_claim` · `scope_restriction` · `void_no_replacement` · `superseded_by_record` |
| `forcing_adjudication` | `{review_record_id (LMEV-REV-NNNN), verdict, adjudication_provenance}` |
| `retraction_completeness[]` | `minItems: 1`; each `{site_status, site_provenance}` with status `corrected` · `stamped_erratum` · `still_uncorrected` · `unreachable_archive` |

A retraction cannot exist without naming the review that forced it, and
`void_no_replacement` is an explicit representable choice rather than an omitted
field. `retraction_completeness` encodes the erratum-stamp discipline: every
place the withdrawn assertion still lives is listed with its correction state.
Whether that list is *complete* is obligation **LO-8**.

### 8.4 `defect` — a flaw, and whether it is fixed

Universal fields **plus**:

| field | requirement |
|---|---|
| `defect_surface` | `instrument` · `rig` · `contract` · `process` · `data` · `documentation` |
| `severity` | `fatal` · `material` · `cosmetic` · `unassessed` |
| `fix_status.state` | `open` · `fixed` · `wont_fix` · `superseded` · `unknown_at_import` |
| `fix_status.fix_provenance` | **where**: the location the fix landed, or — for any non-fixed state — the most recent authoritative statement of the defect's status |
| `fix_status.verification` | `{kind: regression_test · mutant_test · re_review · reproduction · none, statement}` |
| `invalidates_record_ids` | which records this defect may void |

"Whether it is fixed, and where" is `state` + `fix_provenance`, both required.

### 8.5 `review` — an adjudication

Universal fields **plus**:

| field | requirement |
|---|---|
| `review_kind` | `prereg` · `design` · `built_rig` · `artifact` · `software` — the same vocabulary as `./foundationctl record-referee --review-kind` |
| `verdict` | **`FATAL` · `PASS-WITH-PUNCHES` · `PASS`** — the machine enum, nothing else representable |
| `verdict_scope` | non-empty prose: what the verdict does and does not cover |
| `reviewed_object` | `{object_kind, object_statement, digest_pinned: const true, provenance}` — the **exact** object, content-bound |
| `reviewer` | `{actor, freshness: fresh_context/same_context/unknown_at_import, independence: independent/same_author/unknown_at_import}` |
| `punches[]` | `{punch_id, statement, status: open/closed/unknown_at_import}` |

The verdict enum is identical to the one `foundationctl` already enforces, so a
review record and a referee event cannot disagree about vocabulary. That
`PASS-WITH-PUNCHES` carries at least one punch needs `if`/`then` and is
obligation **LO-7**.

---

## 9. How `STATUS.md` is derived — total, and regenerable

`experiments/lm_core/STATUS.md` is generated and must never be hand-maintained.
Today `experiments/lm_core/render_status.py` derives it from
`experiments/lm_core/mechanisms.json` alone and hard-codes the line
`Mechanism evidence ledger: **0 imported records**`. Under v2 the board becomes
a pure function of three inputs and nothing else:

```
STATUS.md = render(architecture_identity, mechanisms.json, evidence_ledger.json)
```

Section order is fixed. Every section is a census; no section is a judgement.

**S1 Header.** Title, the `GENERATED … do not edit by hand` banner, the
development-only banner, the architecture identity line (unchanged), and a new
ledger identity line: schema version, the SHA-256 of the ledger file's bytes,
and the total record count broken out by family.

**S2 Organ board.** The existing 18-row table, derived from `mechanisms.json`
only. The ledger does **not** feed this table: an imported legacy record must
never move an organ's implementation/development/independent/integration status.
Those columns remain the registry's, and the registry's schema still pins them
to the scaffold values.

**S3 Census by family.** Five rows in fixed order (`mechanism`, `negative`,
`retraction`, `defect`, `review`) plus a `TOTAL` row.

**S4 Census by intended integration point.** Rows = the 18 organs in architecture
order, then `RIG_HARNESS`, `CONTRACT_PROCESS`, `UNASSIGNED`, `NO_ORGAN`.
Columns = the five families. The bucket function is

```
bucket(record):
    kind = record.intended_integration_point.kind
    if kind == "organ_rung":
        organ = record.intended_integration_point.organ_id
        return organ if organ != "NONE" else "NO_ORGAN"
    if kind == "rig_harness":      return "RIG_HARNESS"
    if kind == "contract_process": return "CONTRACT_PROCESS"
    if kind == "unassigned":       return "UNASSIGNED"
    raise RigError(...)            # unreachable while the kind enum is closed
```

`kind` has four values and `organ_id` has nineteen, both closed enums, so on any
schema-valid ledger `bucket` is **total**: every record lands in exactly one row
and exactly one column.

**S5 Three state censuses — three separate tables.** One table per axis, each
with the axis's three ladder tokens as rows and two columns
(`source_asserted` / `adjudicated`). The three tables are never merged, and no
cell is a function of more than one axis.

**S6 Evidence-tier census.** Seven tier rows × five family columns.

**S7 Detail censuses.** `defect.fix_status.state` counts (five tokens),
`review.verdict` counts (three tokens), and one line counting punches by status.

**S8 Footer.** The current build-slice sentence, plus the standing statements
that every row is development-only, counts toward no gate, and that historical
evidence is not silently promoted.

**Exclusion rule — stated so the derivation is total: there are no exclusions.**
Every record in every family contributes to exactly one cell of S3, one cell of
S4, one cell of each of the three S5 tables, and one cell of S6. `defect` and
`review` records additionally contribute to S7. There is no draft state, no
filter, no visibility flag, and no record the board omits. If a future revision
wants to hide a record it must add an explicit exclusion rule *here* and a
matching `EXCLUDED` row in S3, so the counts still reconcile.

**Totality must be asserted in code, not trusted.** The renderer must, for each
of S3, S4, S6 and each S5 table, assert that the sum of printed cells equals the
total record count and fail closed otherwise. That assertion does not exist yet —
obligation **LO-12**.

**Regeneration and tamper detection.** `render_status.py --write` regenerates the
board; `render_status.py --check` re-renders and compares byte for byte, exiting
non-zero on any difference. That mechanism already exists and is the enforcement
against hand editing; v2 only extends what `render()` returns.

**No rollup.** The board must never print a column that conjoins two of the three
axes, and must never print a "works", "ready", or "validated" flag. This is a
renderer property, not a schema property — obligation **LO-11**. It should be
held by a test asserting the exact set of table headers.

---

## 10. Validator contract

| | |
|---|---|
| **Primary** | `foundationctl.schema_errors` — the zero-dependency subset already used for `program/schema/claim.schema.json` and `program/schema/event.schema.json` |
| supported | `type`, `const`, `enum`, `minLength`, `pattern`, `format` (date-time), `minItems`, `uniqueItems`, `items`, `required`, `properties`, `additionalProperties` |
| deliberately unused | `$ref`, `$defs`, `allOf`, `anyOf`, `oneOf`, `not`, `if`/`then`/`else`, `maxItems`, `maxLength`, `propertyNames`, `patternProperties`, `dependentRequired`, `contains` |
| **Secondary (optional)** | `python-jsonschema`, Draft 2020-12 — the same pinned regime `program/schema/search_receipt_v1_2.schema.json` declares |
| used but ignored by the primary | `minimum`, plus the annotations `description`, `title`, `$schema`, `$id` |

The schema is written strictly inside the primary subset so it can be checked
with no third-party dependency. The only real consequence of the missing
keywords is that per-type required fields had to be bought with topology (§2) and
that numeric lower bounds and size ceilings are unenforced (LO-9, LO-10).

`experiments/lm_core/design_probe_ledger_v2.py` measures all of this rather than
asserting it: it walks the schema, computes which keywords are actually used,
checks the declared "ignored" list against the computed one, validates the
normative empty instance and a fully populated synthetic control, then runs two
mutant suites — one that must be rejected, one that is *expected to be accepted*
because the corresponding checker does not exist. Run it with:

```bash
python3 experiments/lm_core/design_probe_ledger_v2.py
```

---

## 11. Obligations — checkers that do not exist yet

Nothing below is a schema guarantee. Each needs code that has not been written.

| id | obligation | why the schema cannot do it |
|---|---|---|
| **LO-1** | **Wire a validator at all.** `rig.py` implements v1 only and rejects v2; `./foundationctl check` never reads `experiments/lm_core`. Until `validate_evidence_ledger_v2()` exists and is called, this schema constrains nothing at runtime. | no consumer |
| **LO-2** | `record_id` uniqueness within and across families. | `uniqueItems` compares whole objects, not one key |
| **LO-3** | Referential integrity of `forcing_adjudication.review_record_id`, `bears_on_record_ids`, `invalidates_record_ids`, `basis_record_ids`, `superseded_assertion.asserted_record_id`. | cross-instance lookup |
| **LO-4** | Provenance actually resolves: `commit`, `path`, `sha256`, `blob`, `bytes` re-derived via Git at the named root's canonical ref. Likewise `import_receipt.session` must be a session that existed with role `builder`. | filesystem/Git access |
| **LO-5** | The `root_id` enum equals the sovereign-root set of the registry bound by `registry_binding.sha256`. | cross-document set equality |
| **LO-6** | `intended_integration_point` is *mutually* consistent with `program/architecture/living_mind.json`: organ ↔ flag ↔ rungs ↔ clocks. | cross-document |
| **LO-7** | `PASS-WITH-PUNCHES` requires ≥1 punch; `FATAL` requires ≥1 punch or a forced retraction. | needs `if`/`then` |
| **LO-8** | `retraction_completeness` is *every* site, and a broad `scope_kind` is warranted by the declared cohort. | needs a repository-wide search receipt (cf. `program/schema/search_receipt_v1_2.schema.json`); the second half needs judgement |
| **LO-9** | Numeric lower bounds (`bytes ≥ 0`, `episode ≥ 0`, `replicate ≥ 0`). | `minimum` is not implemented by the primary validator; live only under the secondary |
| **LO-10** | Upper bounds on array length and string length. | `maxItems`/`maxLength` not implemented by the primary validator |
| **LO-11** | No consumer — above all the board renderer — may conjoin the three state axes or print a rollup flag. | a property of code, not of data |
| **LO-12** | The `STATUS.md` derivation is total: printed cells must sum to the record count in every census. | a property of the renderer |
| **LO-13** | Migration: `rig.py:validate_evidence_ledger`, `render_status.py`, and `current_implementation_identity()` must be updated to v2, with mutant tests, before any instance exists. | not attempted by this design |
| **LO-14** | Canonical record ordering (by `record_id`) for deterministic hashing and diffs. | not expressible |
| **LO-15** | A guard test asserting the schema's property set, so a later revision cannot quietly add a rollup member at record level. | self-referential |

The probe demonstrates LO-2, LO-3, LO-4, LO-5, LO-6, LO-7, LO-8, LO-9, LO-10 and
LO-14 by constructing objects that are wrong and showing the schema accepts them.

---

## 12. Build-phase sequence (not performed here)

1. `fresh-lm-core-contract-referee` reviews this design. FATAL stops everything.
2. Implement `validate_evidence_ledger_v2()` in `experiments/lm_core/rig.py`
   with the LO-2/LO-3/LO-12/LO-14 checks, plus mutant tests in
   `experiments/lm_core/tests/test_rig.py`. (LO-1, LO-13)
3. Implement the provenance resolver (LO-4) and the two cross-document binders
   (LO-5, LO-6).
4. Extend `experiments/lm_core/render_status.py` to §9, with the totality
   assertion and the no-rollup header test.
5. Only then migrate `experiments/lm_core/evidence_ledger.json` to v2 **still
   empty**, and re-run `render_status.py --check`.
6. Import records one family at a time, each with resolved provenance, under a
   **builder** lease, with a fresh review per batch.

Steps 2–6 are the builder's; this session performed none of them.

---

## 13. Normative empty v2 skeleton

Illustrative, not installed. The build phase must re-derive every binding at its
own commit; the values below mirror the already-reviewed architecture block of
`experiments/lm_core/mechanisms.json` and the current registry bytes.

```json
{
  "schema_version": 2,
  "kind": "mechanism_evidence_ledger",
  "authority": "legacy_discovered_unadjudicated_import_no_claim_capability_or_rung_credit",
  "packet": "LM-CORE-RIG",
  "architecture": {
    "blob": "b58d752cabd814add187fc45d2c06a008cc4a099",
    "bytes": 245384,
    "commit": "a12131198c1b7eb5eedba6d600ae306375996ccd",
    "id": "LM-ARCH-V3",
    "path": "program/architecture/living_mind.json",
    "sha256": "19762f8f4c655ec931e9823bf7ffdd89b89b981d46cc48dfea5c3599a6e418d9",
    "version": "3.5.1-scout-profile-semantic-seal"
  },
  "registry_binding": {
    "path": "program/repositories_v1_2.json",
    "sha256": "1889a9f899b1c801e07122d718b125d7fa5e45b7b0180e0e8d2b93537173e890",
    "bytes": 8073,
    "registry_version": "1.2.0"
  },
  "records": {
    "mechanism": [],
    "negative": [],
    "retraction": [],
    "defect": [],
    "review": []
  }
}
```

---

## 14. Prohibitions

* This design grants no claim, capability, packet promotion, or rung credit.
* No record was imported. `experiments/lm_core/evidence_ledger.json` is
  unmodified and still carries `"records": []` under schema v1.
* No historical Wayfaring result was read into anything. Where this document
  names a source path it is naming a *shape* to be bound later, never asserting
  a finding.
* The synthetic objects inside `experiments/lm_core/design_probe_ledger_v2.py`
  are probes, not records. They point at
  `synthetic/SYNTHETIC-PROBE-SOURCE-THAT-DOES-NOT-EXIST.md` precisely because it
  does not exist, and the probe asserts its absence. None may be copied into the
  ledger.

---

<!-- MACHINE-PATH-LIST
foundationctl
experiments/lm_core/README.md
experiments/lm_core/STATUS.md
experiments/lm_core/evidence_ledger.json
experiments/lm_core/evidence_ledger_v2.schema.json
experiments/lm_core/EVIDENCE_LEDGER_V2_DESIGN.md
experiments/lm_core/design_probe_ledger_v2.py
experiments/lm_core/mechanisms.json
experiments/lm_core/rig.py
experiments/lm_core/render_status.py
experiments/lm_core/adapters/u1_body.py
experiments/lm_core/adapters/u1_body_binding.json
experiments/lm_core/tests/test_rig.py
experiments/lm_core/tests/test_u1_body.py
program/architecture/living_mind.json
program/packets/LM-CORE-RIG.json
program/policy.json
program/repositories_v1_2.json
program/schema/claim.schema.json
program/schema/event.schema.json
program/schema/search_receipt_v1_2.schema.json
Foundation/Rung0_Substrate/Kuramoto.lean
-->
