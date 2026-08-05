# Evidence ledger v2.1 — contract repair

**Status: DESIGN ONLY. Authored under the AUTHOR role of packet `LM-CORE-RIG`,
session `20260805T220630Z-claude-fable-34bb4d2d`. No record was imported, no
record exists, and the live ledger was not modified.**

v2.1 is a **versioned descendant** of the evidence-ledger v2 contract, which a
fresh review returned **FATAL**. v2 is preserved **byte-unchanged** as the
reviewed FATAL boundary: `experiments/lm_core/evidence_ledger_v2.schema.json`,
`experiments/lm_core/EVIDENCE_LEDGER_V2_DESIGN.md` and
`experiments/lm_core/design_probe_ledger_v2.py` were read by this session and
written by none of it. Nothing here edits v2; v2.1 is a new triple of files
beside it.

Everything in the v2 design document that this file does not overturn still
describes v2.1 — the five-family topology, the creditless entry rules, the
three orthogonal state axes, the validator-subset discipline, and the build
sequence. This document is the *diff*, and it is the authority wherever the two
disagree.

The requested review is a **fresh review of the exact v2.1 descendant**,
*before* Step 3 (the prereg-only commit) is authorized.

---

## 1. What the review found, and what changed

### F1 (decisive) — a "mechanism" could validly bind NO mechanism

Verified at source in v2: `intended_integration_point.organ_id` included a
`NONE` member; `feature_flag` matched `^(organ\.[a-z0-9]+|none)$` and so
admitted the literal `none`; `rung_ids` and `clocks` had no `minItems`. So

```json
{"kind": "organ_rung", "organ_id": "NONE", "feature_flag": "none",
 "rung_ids": [], "clocks": [], "statement": "..."}
```

validated as the integration point of a *claimed capability*. That shape is
also the shape you reach by *default* — by filling in nothing — which is what
made it a trap rather than a choice.

**Repair — schema rule.**

* The mechanism family's integration target admits **only the 18 architecture
  organs**. There is no `NONE` member.
* `feature_flag` matches `^organ\.[a-z0-9]+$`. The literal `none` no longer
  matches anything, in any family.
* `rung_ids` and `clocks` each carry **`minItems: 1`**.
* `deterministic_controls[].stream_key.organ` likewise admits only the 18
  organs: a control stream keyed to no organ controls nothing.
* The tokens `NONE` (organ) and `none` (flag) were **deleted from the whole
  schema**. The only surviving `NONE` in v2.1 is
  `retraction.superseded_assertion.asserted_record_id`, where it means "the
  withdrawn assertion was never itself a ledger record" — a statement about
  record identity, not a binding.

**The field was renamed `organ_id` → `target`,** because after the repair it no
longer always holds an organ (see the next paragraph), and a field named
`organ_id` holding `RIG_HARNESS` would be a new lie in place of the old one.

**The other four families, modelled deliberately.** A defect in the control
plane legitimately binds no organ, and so may a negative, a retraction, or a
review. v2 expressed that with `organ_id: NONE` — the same default-shaped
emptiness. v2.1 makes the non-organ case a **named member of the same closed
`target` enum**:

| target | meaning |
|---|---|
| one of the 18 organs | the record binds that organ |
| `RIG_HARNESS` | the record is about the harness, not an organ |
| `CONTRACT_PROCESS` | the record is about the contract or the process |
| `DEFERRED_PENDING_ADJUDICATION` | the binding is genuinely not yet determined |

and **requires `target_justification`** (non-empty) on every record of those
four families. Binding no organ therefore costs a written sentence and an
explicit token chosen by name; it is never what you get by omission.
`feature_flag` is *optional* in those four families and, when present, must be
a real organ flag — its coupling to `target` is obligation **LO-6**.

**The mechanism family has no deferred member, deliberately.** A claimed
capability that cannot name an organ, a flag, at least one rung and at least one
clock is not a mechanism record; it is an unresolved import candidate. The
review's instruction was that a not-yet-assigned case must be an explicit
distinct structure with a required justification, never a default-shaped empty
binding — and inside the mechanism family the honest answer is that the case
does not exist. The route for such material is stated rather than left implicit:
file it as a `defect` (surface `data` or `documentation`) with
`target: DEFERRED_PENDING_ADJUDICATION` and a written `target_justification`,
and open a mechanism record only when the binding is determined. No sixth
family was added, and no mechanism record can be filed empty in the meantime.

`kind` was dropped. In v2 the integration point carried both a `kind`
discriminator and an `organ_id`, which allowed the contradictory pair
`kind: organ_rung` + `organ_id: NONE`, and would have allowed
`kind: rig_harness` + a real organ. One closed required enum cannot contradict
itself, and it makes the S4 census total by construction (§2).

### F2 (decisive) — the STATUS derivation arithmetic was impossible

v2 §9 stated: *"The renderer must, for each of S3, S4, S6 and each S5 table,
assert that the sum of printed cells equals the total record count."* Each S5
table is **two columns** (`source_asserted` and `adjudicated`) and every record
contributes exactly one value to **each** column. So each column totals `N` and
the table totals `2N`; reconciling the table to `N` is unsatisfiable for any
`N > 0`. The same sentence also mis-stated the exclusion rule as "one cell of
each of the three S5 tables", when it is one cell *per column* of each table.

**Repair — the corrected identity, stated per column.**

> **For every census, the sum over the rows of EACH column equals `N`.
> A census with `c` columns therefore has a grand total of `c · N`.**

Applied:

| census | columns | grand total |
|---|---|---|
| **S3** census by family | 1 | `N` |
| **S4** census by integration target × family | 1 | `N` |
| **S5** each of the three axis tables | 2 | `2N` |
| **S6** evidence tier × family | 1 | `N` |
| **S7** `defect.fix_status.state` | 1 | `N_defect` |
| **S7** `review.verdict` | 1 | `N_review` |
| **S7** punch status | 1 | `P` |

where `N = N_mechanism + N_negative + N_retraction + N_defect + N_review` and
`P` is the number of punch objects — `P` is **not** a function of `N`, and the
punch line is the one census that must never be reconciled to a record count.

Under v2.1 the `adjudicated` column of every S5 table is degenerate by
construction: `adjudicated_value` is `const`-pinned to the axis null token, so
that column reads `N` in the null row and `0` elsewhere. It is printed anyway.
A column that is provably all-null is the visible evidence that this program has
adjudicated nothing, and deleting it would turn an orthogonal pair of columns
into a single number — the exact collapse the two-column shape exists to
prevent.

`bucket(record)` is now one line, `record.intended_integration_point.target`,
over a single closed required enum of 21 members (18 organs + 3 surfaces), so
every record lands in exactly one S4 row and exactly one column, unconditionally
— totality no longer depends on a `kind`/`organ_id` agreement.

The exclusion rule is unchanged and still binding: **there are no exclusions.**
Any future revision that wants to hide a record must add the rule here *and* an
`EXCLUDED` row, so the columns still reconcile.

`experiments/lm_core/design_probe_ledger_v2_1.py` computes all nine censuses on
a synthetic `N = 8` population, asserts every column equals `N`, asserts each S5
table equals `2N`, demonstrates that the **v2 rule is false** on that population
(fixture `MR-F2-a`: observed 16, v2 expected 8), and shows that a census which
silently drops one record breaks the identity (`MR-F2-b`). It also parses the
machine-readable identity block below and asserts the document and the code
agree.

<!-- MACHINE-CENSUS-IDENTITY
S3 columns=1 identity=N
S4 columns=1 identity=N
S5[demonstrated] columns=2 identity=2N
S5[independently_validated] columns=2 identity=2N
S5[integrated] columns=2 identity=2N
S6 columns=1 identity=N
S7.defect_fix_state columns=1 identity=N
S7.review_verdict columns=1 identity=N
S7.punch_status columns=1 identity=N
-->

*(In the block above `identity=N` denotes "this column sums to the census's own
denominator": `N` for S3/S4/S6, `N_defect` / `N_review` / `P` for the three S7
lines, as tabulated. The probe checks the column count and the per-column
identity against its own computation of each census.)*

---

## 2. The missing-enforcement list

Each item is now **either** a v2.1 schema rule **or** a named validator
obligation with a fixture in the probe. None was dropped.

| # | item | disposition | fixtures |
|---|---|---|---|
| E1 | **fabricated global bindings** | schema rule **+** obligation **LO-16**. `registry_binding` now requires `commit` and `blob` alongside `path`, `sha256`, `bytes`, `registry_version`, so the global binding is exactly as commit-and-content shaped as the architecture block and as every record provenance; in v2 a fabricated global binding was structurally *cheaper* than a fabricated record. Re-derivation from Git, and equality of the architecture block with `experiments/lm_core/mechanisms.json`, is LO-16. | `MR-E1-a`, `MR-E1-b`, `V2W-E1`, `OA-E1-a`, `OA-E1-b` |
| E2 | **import events** | schema rule **+** obligation **LO-17**. `import_receipt` now requires `import_event_path`, pattern-pinned to `program/events/<import_event_id>.json`, so the event is locatable by `stat` rather than by search. That the file exists, that its basename equals `import_event_id + ".json"`, and that its packet, session, actor and role agree, is LO-17. | `MR-E2-a`, `MR-E2-b`, `V2W-E2`, `OA-E2-a` |
| E3 | **reviewer independence** | obligation **LO-18**. No source-asserted `indep_fresh_review_passed` may rest on a basis review whose reviewer is not `independent`, not `fresh_context`, or is the importing actor. Cross-record; not expressible. | `OA-E3-a`, `OA-E3-b` |
| E4 | **punch semantics** | obligation **LO-7**, retained and now carrying two fixtures instead of one: `PASS-WITH-PUNCHES` with zero punches, and `FATAL` with zero punches and no retraction citing it. Needs `if`/`then`. | `OA-E4-a`, `OA-E4-b` |
| E5 | **formal-proof basis** | obligation **LO-19**. `mechanism_kind: formal_result` or `evidence_tier: formal_lean_proof` requires a non-empty `formal_basis` whose declarations resolve. Requiredness conditional on a sibling's value needs `if`/`then`. The schema still forces every `formal_basis` entry that *is* present to carry ≥1 Lean declaration name bound to a resolvable file. | `OA-E5-a`, `OA-E5-b` |
| E6 | **fixed-defect verification** | obligation **LO-20**. `fix_status.state == "fixed"` requires a `verification.kind` other than `none` and a `fix_provenance` that resolves. Same expressibility wall as E5. | `OA-E6-a` |
| E7 | **root/component consistency** | **schema rule.** The independent `root_id` / `component_id` pair is replaced by one required `root_component_id` whose closed enum is exactly the registry's legal set: `FOUNDATION`, `WAYFARING`, `WAYFARING/COMPRESSION`, `WAYFARING/LATTICE-ENGINE`. A component still cannot be passed off as a root (no bare component is a member) and can no longer be attached to a root it does not belong to (no illegal pair is a member). Under v2, `root_id: FOUNDATION` + `component_id: COMPRESSION` validated, though `program/repositories_v1_2.json` places `COMPRESSION` under `WAYFARING`. Set equality with the bound registry remains **LO-5**; the probe computes the set from the registry file and asserts equality at design time. | `MR-E7-a`, `MR-E7-b`, `V2W-E7` |
| E8 | **retraction chronology** | schema rule **+** obligation **LO-21**. Chronology was not merely unenforced in v2, it was **unrepresentable** — no block carried a time. v2.1 requires `superseded_assertion.asserted_utc`, `forcing_adjudication.adjudicated_utc` and `replacement.replacement_utc` as `date-time`s. The **ordering** `asserted_utc ≤ adjudicated_utc ≤ replacement_utc ≤ imported_utc` is LO-21; comparing two instance values is not a JSON Schema operation. | `MR-E8-a`, `MR-E8-b`, `MR-E8-c`, `V2W-E8`, `OA-E8-a` |

The schema carries the same table machine-readably in `x-repairs`, and the probe
asserts that the schema's table and its own fixture registry agree: every
fixture a repair names must exist and must have behaved as the repair declares
(rejected, accepted-and-mapped, or v2-accepted-then-v2.1-rejected).

---

## 3. What the review said passed — preserved, and re-measured

The review's "passed" list is preserved and re-measured by the v2.1 probe rather
than asserted:

* **five families genuinely separated** — five sibling arrays, disjoint
  `record_id` patterns, `const` `record_type`, `additionalProperties: false`,
  all five `required`. No sixth family was added. (probe §B, fixtures
  `MR-C08`–`MR-C10`, `MR-C21`, `MR-C22`, `MR-C24`)
* **three status axes structurally distinct** — three sibling sub-objects, nine
  pairwise-distinct tokens, `additionalProperties: false` on `states`, every
  `adjudicated_value` `const`-pinned. (probe §C, `MR-C05`–`MR-C07`)
* **typed `false` rejects integer `0`** — every `credit` member is
  `{type: boolean, const: false}`. (`MR-C02`)
* **the design probe reproduces** — the v2.1 probe rebuilds and re-measures all
  77 mutant fixtures from scratch inside the same run and asserts the two
  measurements are identical; it additionally *imports* the v2 probe, so every
  "validated under v2" object is the v2 object verbatim rather than a retyping.
* **receipts bind files while granting no authority** — `import_receipt.role`
  is `const "builder"`, so nothing this author session could write is a valid
  record; `credit` cannot represent credit. (`MR-C18`, `MR-C01`–`MR-C04`)

All thirty v2-era must-reject guarantees are re-run as fixtures `MR-C01`–`MR-C30`
(plus `MR-C31`/`MR-C32` for the new version pin). Only two changed shape:
`MR-C17` now uses a bare component as a root under the new pair enum, and
`MR-C23` is joined by `MR-C31` because `schema_version` is now a string.

---

## 4. Version pinning

`schema_version` is `{"type": "string", "const": "2.1"}`. It was an integer in
v1 and v2, so integer `1` and integer `2` are both **type-rejected**, and the
string `"2"` is `const`-rejected. A v2.1 instance cannot be mistaken for, or
silently downgraded to, the FATAL'd predecessor. `authority`, `kind` and
`packet` are unchanged from v2.

---

## 5. Obligations — checkers that do not exist yet

Nothing below is a schema guarantee. Each needs code that has not been written.
Every one has at least one fixture in the probe.

| id | obligation | why the schema cannot do it |
|---|---|---|
| **LO-1** | Wire a validator at all. `rig.py` implements v1 only; `./foundationctl check` never reads `experiments/lm_core`. | no consumer |
| **LO-2** | `record_id` uniqueness within and across families. | `uniqueItems` compares whole objects |
| **LO-3** | Referential integrity of every cross-record id field. | cross-instance lookup |
| **LO-4** | Provenance resolves at the named commit; `import_receipt.session` existed with role `builder`. | filesystem/Git access |
| **LO-5** | `root_component_id` enum equals the bound registry's root and root/component graph. | cross-document set equality |
| **LO-6** | `intended_integration_point` is mutually consistent with the architecture: `target` ↔ `feature_flag` ↔ `rung_ids` ↔ `clocks`, **including that `feature_flag` is present exactly when `target` is an organ**. | cross-document; conditional presence needs `if`/`then` |
| **LO-7** | `PASS-WITH-PUNCHES` requires ≥1 punch; `FATAL` requires ≥1 punch or a retraction citing it. | needs `if`/`then` |
| **LO-8** | `retraction_completeness` is *every* site, and a broad `scope_kind` is warranted by the declared cohort. | needs a repository-wide search receipt; the second half needs judgement |
| **LO-9** | Numeric lower bounds (`bytes ≥ 0`, `episode ≥ 0`, `replicate ≥ 0`). | `minimum` unimplemented by the primary validator |
| **LO-10** | Upper bounds on array and string length. | `maxItems`/`maxLength` unimplemented |
| **LO-11** | No consumer may conjoin the three state axes or print a rollup flag. | a property of code |
| **LO-12** | The `STATUS.md` derivation is total under the **corrected per-column identity of §1**: every census column sums to its denominator; a `c`-column census sums to `c · N`. | a property of the renderer |
| **LO-13** | Migration of `rig.py`, `render_status.py` and the implementation identity to v2.1, with mutant tests. | not attempted by this design |
| **LO-14** | Canonical record ordering by `record_id`. | not expressible |
| **LO-15** | A guard test on the schema's property set, so a later revision cannot quietly add a rollup member. | self-referential |
| **LO-16** | **Global bindings are not fabricated:** the `architecture` and `registry_binding` digests re-derive from Git at the named commit, and the architecture block equals `experiments/lm_core/mechanisms.json`'s. | Git access; cross-document |
| **LO-17** | **The import event exists:** `import_event_path` resolves, its basename equals `import_event_id + ".json"`, and its packet, session, actor and role agree with the receipt. | filesystem; cross-document |
| **LO-18** | **Reviewer independence** gates any source-asserted independent-validation token. | cross-record |
| **LO-19** | **Formal-proof basis** required when the record claims one. | needs `if`/`then` |
| **LO-20** | **Fixed-defect verification** required when `state == fixed`. | needs `if`/`then` |
| **LO-21** | **Retraction chronology ordering.** | value comparison is not a schema operation |

Closed *by the schema* — enumerated in `x-validator-obligations.closed`, and
extended in v2.1 by: mechanism binding is real; no default-shaped empty binding
anywhere; root/component consistency; import events are locatable; global
bindings are commit-and-content shaped; retraction chronology is representable.

---

## 6. The probe

```bash
python3 experiments/lm_core/design_probe_ledger_v2_1.py
```

It measures, in order: validator-subset conformance; shared-shape invariants
(13 structurally identical provenance blocks, and the four control-plane
integration points identical to each other); three-state orthogonality; the
empty, populated and census instances; the **rejected-after mutants**; the
**cross-version witnesses**, where an object built by the v2 probe is shown to
be accepted by the v2 schema and rejected by the v2.1 schema — including the F1
no-binding mechanism verbatim; the mutants v2.1 still accepts, each mapped to a
named obligation; the corrected census arithmetic; the agreement between
`x-repairs`, the repair document and the fixture registry; the design-time
cross-document measurements (root/component pair set, organ set, clock set, and
the two global digests recomputed from the files on disk); and the resolution of
every path named by the three v2.1 files.

Exit status 0 means every enforcement assertion held and every declared path
resolved. Any other status means this document is overclaiming.

---

## 7. Build-phase sequence (not performed here)

Unchanged from the v2 design except that the object under review is v2.1:

1. A **fresh review of the exact v2.1 descendant**. FATAL stops everything.
2. Only then Step 3, the prereg-only commit.
3. Implement `validate_evidence_ledger_v2_1()` in `experiments/lm_core/rig.py`
   with the LO-2/LO-3/LO-12/LO-14 checks and mutant tests. (LO-1, LO-13)
4. Implement the provenance resolver (LO-4), the cross-document binders (LO-5,
   LO-6, LO-16, LO-17), and the conditional checks (LO-7, LO-18, LO-19, LO-20,
   LO-21).
5. Extend `experiments/lm_core/render_status.py` to the corrected census
   identity with the totality assertion and the no-rollup header test.
6. Only then migrate `experiments/lm_core/evidence_ledger.json` to v2.1 **still
   empty**, and re-run `render_status.py --check`.
7. Import records one family at a time, under a **builder** lease, with a fresh
   review per batch.

Steps 2–7 are the builder's; this session performed none of them.

---

## 8. Prohibitions

* This repair grants no claim, capability, packet promotion, or rung credit.
* No record was imported. `experiments/lm_core/evidence_ledger.json` is
  unmodified and still carries `"records": []` under schema v1.
* **v2 is preserved unchanged.** `evidence_ledger_v2.schema.json`,
  `EVIDENCE_LEDGER_V2_DESIGN.md` and `design_probe_ledger_v2.py` are byte-for-byte
  as the review found them. v2.1 does not amend, annotate, or supersede-in-place
  the object that was reviewed; a FATAL boundary that can be edited is not a
  boundary.
* No historical Wayfaring result was read into anything. Where this document
  names a source path it is naming a *shape* to be bound later, never asserting
  a finding.
* The synthetic objects inside `experiments/lm_core/design_probe_ledger_v2_1.py`
  are probes, not records. They point at sources that do not exist, and the
  probe asserts their absence. None may be copied into the ledger.

---

<!-- MACHINE-PATH-LIST
foundationctl
experiments/lm_core/README.md
experiments/lm_core/STATUS.md
experiments/lm_core/evidence_ledger.json
experiments/lm_core/evidence_ledger_v2.schema.json
experiments/lm_core/evidence_ledger_v2_1.schema.json
experiments/lm_core/mechanisms.json
experiments/lm_core/rig.py
experiments/lm_core/render_status.py
experiments/lm_core/design_probe_ledger_v2.py
experiments/lm_core/design_probe_ledger_v2_1.py
experiments/lm_core/EVIDENCE_LEDGER_V2_DESIGN.md
experiments/lm_core/EVIDENCE_LEDGER_V2_1_REPAIR.md
program/architecture/living_mind.json
program/repositories_v1_2.json
-->
