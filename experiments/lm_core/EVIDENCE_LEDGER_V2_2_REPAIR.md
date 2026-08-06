# Evidence ledger v2.2 — compact contract repair

**Status: DESIGN ONLY. Authored under the AUTHOR role of packet `LM-CORE-RIG`,
session `20260806T170146Z-claude-fable-004fc269`. No record was imported, no
record exists, and the live ledger was not modified.**

v2.2 is a **versioned descendant** of the evidence-ledger v2.1 contract, which a
fresh review returned **FATAL**. Both ancestors are preserved **byte-unchanged**
as reviewed FATAL boundaries:

* `experiments/lm_core/evidence_ledger_v2.schema.json`,
  `experiments/lm_core/EVIDENCE_LEDGER_V2_DESIGN.md`,
  `experiments/lm_core/design_probe_ledger_v2.py`
* `experiments/lm_core/evidence_ledger_v2_1.schema.json`,
  `experiments/lm_core/EVIDENCE_LEDGER_V2_1_REPAIR.md`,
  `experiments/lm_core/design_probe_ledger_v2_1.py`

All six were read by this session and written by none of it. v2.2 is a new
triple beside them. A boundary that can be edited is not a boundary.

Everything in the v2 design document and the v2.1 repair document that this file
does not overturn still describes v2.2 — the five-family topology, the creditless
entry rules, the three orthogonal state axes, the validator-subset discipline,
the build sequence. This document is the *diff against v2.1*, and it is the
authority wherever they disagree.

v2.2 was produced by **transforming** v2.1 rather than retyping it, and the
probe checks that claim: section [D] computes the leaf-level structural diff
v2.1 → v2.2 and asserts that every difference falls inside the declared change
set below. "Only the changes the review requires" is a measurement here, not a
promise.

The requested review is a **fresh review of the exact v2.2 descendant**, *before*
Step 3 (the prereg-only commit) is authorized.

---

## 1. Per-finding repairs, one line each

| # | finding of the v2.1 review | repair | kind |
|---|---|---|---|
| **R-CENSUS** | F2 still wrong: the census has two mathematical shapes and v2.1 forced one formula onto both; the probe collapsed S4/S6 to a scalar and never tested the specified table | both identities stated separately (§2), every census declares a **shape** and a **denominator** in `x-census-identities`, and the probe tests **real matrices** cell by cell | doc + probe |
| **R1** | duplicate `control_id` with different controls | obligation **LO-22**, fixture `OA-R1-a`, reference predicate in the probe | obligation |
| **R2** | duplicate `punch_id` with different punches | obligation **LO-23**, fixture `OA-R2-a`, reference predicate | obligation |
| **R3** | self-referential and cyclic retractions | obligation **LO-24** (irreflexive + acyclic retraction graph), fixtures `OA-R3-a` (self-loop) and `OA-R3-b` (2-cycle), reference predicate | obligation |
| **R4** | `PASS` could carry an open punch | **schema rule**: the review family is stored in three verdict-typed sibling arrays; `review_pass` pins every punch's status to `closed` | schema |
| **R5** | import events locatable but not content-bound | **schema rule**: `import_receipt` requires `import_event_binding`, `record_substance_sha256` and `ledger_sha256_before`; that they are *true* is obligation **LO-25** | schema + obligation |
| **R6** | the contract prose falsely claimed `NONE`/`none` disappeared schema-wide | claim narrowed to **binding positions**, which are enumerated in `x-binding-positions`; the two surviving non-binding uses are enumerated in `x-token-survivals`; the probe checks both sets mechanically | doc + probe |

---

## 2. R-CENSUS — the two census identities

The v2.1 rule was *"for every census, the sum over the rows of EACH column
equals `N`; a census with `c` columns therefore has a grand total of `c · N`."*
That is true of the S5 tables and **false** of S4 and S6. The census does not
have one shape; it has two, and every census must now declare which one it is.

> ### REPLICATED
>
> **Every unit of the denominator population contributes exactly one count to
> EACH column. Each column sums to `D`. The grand total is `c · D`.**
>
> ### PARTITIONED
>
> **Every unit of the denominator population contributes exactly one count to
> EXACTLY ONE column. Column `j` sums to `D_j`, the size of partition class `j`.
> `Σ_j D_j = D`. The grand total is `D`, NOT `c · D`.**
>
> At `c = 1` the two statements coincide: the single column sums to `D` and the
> grand total is `D`. **The shapes differ only for `c ≥ 2`, which is exactly
> where the v2.1 rule went wrong.**

Applied:

| census | shape | rows × columns | denominator `D` | column totals | grand total |
|---|---|---|---|---|---|
| **S3** family census | partitioned | 5 families × 1 | `N` | `N` | `N` |
| **S4** target × family | **partitioned** | 21 targets × 5 families | `N` | `N_mechanism`, `N_negative`, `N_retraction`, `N_defect`, `N_review` | **`N`, not `5N`** |
| **S5[demonstrated]** | **replicated** | 3 tokens × 2 | `N` | `N` and `N` | `2N` |
| **S5[independently_validated]** | **replicated** | 3 tokens × 2 | `N` | `N` and `N` | `2N` |
| **S5[integrated]** | **replicated** | 3 tokens × 2 | `N` | `N` and `N` | `2N` |
| **S6** tier × family | **partitioned** | 7 tiers × 5 families | `N` | the five `N_family` | **`N`, not `5N`** |
| **S7** `defect.fix_status.state` | partitioned | 5 states × 1 | `N_defect` | `N_defect` | `N_defect` |
| **S7** review verdict | partitioned | 3 verdicts × 1 | `N_review` | `N_review` | `N_review` |
| **S7** punch status | partitioned | 3 statuses × 1 | `P` | `P` | `P` |

where `N = N_mechanism + N_negative + N_retraction + N_defect + N_review`, and
`P` is the number of punch objects. **`P` is not a function of `N`**, and the
punch line is the one census that must never be reconciled to a record count.
The three review storage arrays merge into the single `review` **column** of S4
and S6: five families, not seven.

Under v2.2 the `adjudicated` column of every S5 table is still degenerate by
construction — `adjudicated_value` is `const`-pinned to the axis null token — so
that column reads `N` in the null row and `0` elsewhere. It is printed anyway. A
column that is provably all-null is the visible evidence that this program has
adjudicated nothing, and deleting it would collapse an orthogonal pair of
columns into a single number.

`bucket(record)` remains one line,
`record.intended_integration_point.target`, over a single closed required enum
of 21 members, so every record lands in exactly one S4 row and exactly one S4
column unconditionally.

The exclusion rule is unchanged and still binding: **there are no exclusions.**
Any future revision that wants to hide a record must add the rule here *and* an
`EXCLUDED` row, so the columns still reconcile.

### What the probe now does instead of collapsing

`experiments/lm_core/design_probe_ledger_v2_2.py` builds every census on a
synthetic `N = 9`, `P = 4` population as a **real matrix** (rows × columns) and:

1. checks **every cell** — 174 of them — against an *independent recount* that
   filters the population rather than accumulating over it;
2. checks the **per-column totals** and the grand total under each census's
   declared shape;
3. checks that each unit lands in exactly `c` cells (replicated) or exactly one
   cell (partitioned);
4. `MR-F2-a` — proves the **v2** rule false on a replicated table: observed 18,
   v2 predicted 9;
5. `MR-F2-b` — proves the **v2.1** rule false on both partitioned tables:
   observed 9, v2.1 predicted `c·N = 45`;
6. `MR-F2-c` — **misfiles one record** from one family column into another. The
   collapsed scalar the v2.1 probe checked is *unchanged* (9), so the v2.1 test
   passes; the per-column test detects it. This is the mechanical demonstration
   that the v2.1 probe never tested the specified table;
7. `MR-F2-d` — a census that silently drops a record breaks the identity;
8. asserts the schema's `x-census-identities`, the machine block at the foot of
   this document, and its own computation state **one** identity.

---

## 3. R1, R2, R3 — three named obligations with reference predicates

None of the three is expressible in the pinned validator subset, and each is now
a named obligation carrying a fixture *and* a **reference predicate**: a small
executable statement of exactly what the missing checker must do, run by the
probe against both the offending fixture (which it must flag) and the clean
population (which it must not).

**LO-22 — `control_id` uniqueness by key.** `uniqueItems` compares whole
objects, so two controls sharing `CTL-0000` while describing different controls
validate. Uniqueness *by key* requires projecting each item onto one field and
comparing, which the subset cannot do — `propertyNames` and `patternProperties`
are unimplemented. Scope stated narrowly and deliberately: **`control_id` is
unique within a mechanism record.** Global uniqueness is **not** claimed, because
nothing outside the record cites a `control_id`; any future cross-record citation
must first promote these identifiers to a global namespace.

**LO-23 — `punch_id` uniqueness by key.** Same wall, same narrow scope: unique
within a review record.

**LO-24 — the retraction graph is irreflexive and acyclic.** Edges run from a
retraction's `record_id` to its `superseded_assertion.asserted_record_id`
(excluding the `NONE` token). Both the self-loop and the cycle are
inexpressible, and the self-loop deserves the explicit reason: JSON Schema can
compare an instance value to a **literal fixed at authoring time** (`const`,
`enum`, `pattern`) but cannot compare **two instance values to each other**, and
the record's own `record_id` is an instance value. There is no `const` to write.
The cycle case additionally spans records. Fixtures: `OA-R3-a` (a retraction that
supersedes itself) and `OA-R3-b` (two retractions superseding each other).

---

## 4. R4 — `PASS` carrying an open punch: the choice, and why

The review offered two routes and asked for a choice with a justification.
**v2.2 takes the schema route**, because the rule *is* expressible in the pinned
subset and downgrading an expressible rule to an obligation is the exact move
this contract has twice been FATAL'd for.

The device is structural separation. The `review` family is stored in three
**verdict-typed sibling arrays**:

| array | `verdict` | `punches` |
|---|---|---|
| `review_pass` | `const "PASS"` | every punch's `status` is `const "closed"` |
| `review_pass_with_punches` | `const "PASS-WITH-PUNCHES"` | `minItems: 1` |
| `review_fatal` | `const "FATAL"` | unconstrained count |

Consequences, all schema rules:

* a `PASS` carrying an **open** — or an **unknown-at-import** — punch is
  unrepresentable;
* a `PASS-WITH-PUNCHES` carrying zero punches is unrepresentable, which **closes
  as a schema rule the half of LO-7** that v2.1 could only name (the v2.1
  obligation fixture `OA-E4-a` is now the rejected-after mutant `MR-R4-e`);
* because `verdict` is `const` per array, a record whose array and verdict
  disagree is unrepresentable — a failure mode v2.1 did not have a name for.

`review_fatal` deliberately carries **no** `minItems`. LO-7's surviving half is a
**disjunction** — a FATAL must carry at least one punch **or** be cited by a
retraction — and requiring `minItems: 1` here would make the second branch
unrepresentable. That is the F1 mistake in a new place, and it is refused.

**The family count is unchanged at five.** Five `record_type` consts, five
disjoint `record_id` spaces, seven storage arrays. The probe asserts exactly
that, asserts the three review arrays are structurally identical outside
`description`, `verdict` and `punches`, and re-runs every type-segregation
guarantee.

**The honest route for a contradictory source.** A source review that returned
PASS but whose punch disposition cannot be established is *not* importable as
`review_pass`, and v2.2 does not let the importer launder it by relabelling the
punch `unknown_at_import`. The route is the one F1 established for a mechanism
that cannot name an organ: file the contradiction as a `defect` record (surface
`process` or `documentation`) with target `DEFERRED_PENDING_ADJUDICATION` and a
written `target_justification`, and open the review record when the disposition
is known. The cost of an unresolvable state is a written sentence, never a
default-shaped field.

### When this device is allowed — and the two places it is refused

Partitioning is powerful enough to be abused, so v2.2 states the criterion it
applied (`x-family-partition`) and the cases it refused:

1. **single** discriminator — the constraint is keyed on exactly one closed
   enum, not on a product of fields;
2. **expressible** consequence — the per-value difference is a requiredness or
   value-domain restriction the pinned subset can state;
3. **immutable** discriminator — the field cannot change for the life of the
   record; otherwise a field update becomes a cross-array move and the array
   degenerates from a type into a mutable index.

`review.verdict` satisfies all three: an adjudication's verdict is fixed at the
moment it is issued, and a changed opinion is a *new* review record.

**Refused — `defect.fix_status.state` (LO-20).** Fails (iii). Partitioning the
defect family *would* close half of LO-20 as a schema rule, but a defect
legitimately moves from `open` to `fixed` during its life. The v2.1 review did
not raise LO-20 and v2.2 does not reopen it. Recorded so a later reviewer sees a
decision rather than an oversight.

**Refused — `mechanism_kind` × `evidence_tier` (LO-19).** Fails (i) and (ii).
"A formal claim carries a formal basis" is keyed on two enums at once, so the
partition would range over their product — 35 arrays — and the substantive half
of the obligation (the declarations resolve in the named Lean file at the named
commit) is cross-document and would still be open.

---

## 5. R5 — import events, content-bound

v2.1 made the event **locatable** (`import_event_path`) and bound none of its
content, so an event could be rewritten or fabricated after the fact without
breaking a single field. v2.2 requires three digests in every `import_receipt`:

| field | binds | shape |
|---|---|---|
| `import_event_binding` | the event **file** | `{sha256, blob, bytes}`, `additionalProperties: false` |
| `record_substance_sha256` | this **record's** own bytes | 64 hex |
| `ledger_sha256_before` | the **ledger** state this record was appended to | 64 hex |

Three points of precision, each a narrow true statement rather than a broad
false one:

**The digest cycle is broken by an explicit exclusion.** The receipt binds the
event; the event binds the record; if the record's digest also covered the
receipt the definition would be circular. So `record_substance_sha256` covers
the record **with its own `import_receipt` member removed** — and the field is
named `substance` rather than `record` so the name cannot claim more than the
value. What the receipt block itself asserts is bound instead by LO-17's
field-by-field agreement with the event; between the two, the whole record is
covered.

**The canonicalization is pinned.** UTF-8 bytes of a JSON dump with sorted keys,
`,` and `:` separators, and no ASCII escaping. That coincides with RFC 8785 over
the value space this contract admits — strings, booleans and non-negative
integers. No float is representable anywhere in the schema, which is the only
place the two canonicalizations would diverge. The probe computes the digest for
every synthetic record and asserts it re-derives, so the definition is executable
rather than gestural.

**`import_event_binding` carries no `commit`, deliberately.** The event file and
the ledger record are written in the same change, so no commit yet contains the
event when the record is authored. `sha256` and `blob` are both computable
before any commit exists, and both are *content* — which is what the binding
needs. Requiring a commit would force either a false value or a two-commit
dance.

**`ledger_sha256_before` names the previous state, never the current one.** A
file cannot contain its own hash. Naming the state *before* the append is not
self-referential, makes a batch of records appended together carry the same
value, and chains the imports. The corresponding *after*-digest lives in the
import event, never in the ledger, for the same reason.

That the three digests are **true** of the bytes on disk, and that the event file
carries the matching record and ledger digests, is obligation **LO-25**, with
fixture `OA-R5-a` and a reference predicate. The schema closes the shape; only a
checker can close the truth.

---

## 6. R6 — the corrected token-removal sentence

v2.1 said, in the schema and in its repair document, that the tokens `NONE` and
`none` *"were deleted from the whole schema"* and *"do not occur in the schema"*.
That was **false**. The corrected sentence is:

> **No `enum`, `const` or `pattern` at any BINDING position in this contract
> admits `NONE` or the literal `none`.** The binding positions are
> `intended_integration_point.target` and
> `intended_integration_point.feature_flag` in every family, and
> `deterministic_controls[].stream_key.organ` in the mechanism family; they are
> enumerated machine-readably in `x-binding-positions` and the probe checks all
> fifteen concrete positions. **The bare tokens are admissible values at exactly
> two NON-BINDING positions:**
>
> 1. `defect.fix_status.verification.kind = "none"` — the honest record that a
>    defect's fix was verified by nothing. Deleting it would not create
>    verification; it would force every unverified fix to name a verification
>    kind it does not have. That `state == "fixed"` requires a kind other than
>    this one is obligation LO-20.
> 2. `retraction.superseded_assertion.asserted_record_id = "NONE"` — the record
>    that the withdrawn assertion was never itself a ledger record. A statement
>    about record identity, not a binding to the architecture. Retractions of
>    pre-ledger assertions are the ordinary case for a legacy import.
>
> The three axis nulls `demo_none`, `indep_none` and `integ_none` are compound
> tokens, not the bare token; they are the null values of the three state axes
> and are load-bearing.

Two further pieces of scope, stated rather than glossed. The claim is about
**admissible values** — `enum`, `const`, `pattern` — and *not* about prose: the
tokens appear in sixteen `description` strings across the schema body, where
they are quoted while explaining the rule and admit nothing. And the claim is
about the **schema body**; the `x-` annotation blocks quote the tokens freely
because that is their subject matter.

A true sentence about a narrow property beats a false sentence about a broad
one. The probe enumerates every `enum`/`const`/`pattern` occurrence of the bare
tokens in the schema body (`SC-R6-a`) and asserts the set equals
`x-token-survivals` exactly; it resolves every binding position and asserts none
admits either token (`SC-R6-b`); and it asserts no position is declared as both.
The claim cannot silently rot.

---

## 7. What the v2.1 review said survives — preserved, and re-measured

Preserved exactly, and re-measured by the v2.2 probe rather than asserted:

* **v2 byte-preserved** — and now v2.1 as well. Neither was written by this
  session. (§ header; the probe *imports* both predecessors' probes, so every
  "validated under v2" and "validated under v2.1" object is that object
  verbatim.)
* **F1's binding repair** — mechanism `target` is the 18 organs only,
  `feature_flag` is `^organ\.[a-z0-9]+$`, `rung_ids` and `clocks` carry
  `minItems: 1`, `stream_key.organ` is organs only, and the four control-plane
  families must write `target_justification`. Fixtures `MR-F1-a` … `MR-F1-n` —
  including `MR-F1-n`, which re-runs the check inside a *new* v2.2 review array
  so the split cannot have opened a hole.
* **the root/component legal-pair enum** — one closed enum of the registry's
  legal pairs; a component can be neither passed off as a root nor attached to
  the wrong one. Fixtures `MR-E7-a`, `MR-E7-b`, `V2W-E7`; set equality with
  `program/repositories_v1_2.json` recomputed at design time.
* **the five cross-version witnesses** — `V2W-F1`, `V2W-E1`, `V2W-E2`,
  `V2W-E7`, `V2W-E8`, all still v2-accepted and now v2.2-rejected. Three
  further witnesses (`V21W-R4-a`, `V21W-R4-b`, `V21W-R5-a`) show the same thing
  one version later: the v2.1 schema accepts the object, and its **faithful
  v2.2 translation** — version pin plus the verdict split, nothing else — is
  rejected for exactly the repaired reason.
* **receipts bind and grant no authority** — `import_receipt.role` is `const
  "builder"`, so nothing this author session could write is a valid record;
  every `credit` member is `{type: boolean, const: false}`, so integer `0` is
  type-rejected where `false` is required. Fixtures `MR-C01` … `MR-C04`,
  `MR-C18`.

All the v2-era must-reject guarantees run as `MR-C01` … `MR-C34`; `MR-C33`
(`schema_version := "2.1"`) and `MR-C34` (a review storage array deleted) are
new.

---

## 8. Obligations — checkers that do not exist yet

Nothing below is a schema guarantee. Each needs code that has not been written.
Every one has at least one fixture in the probe; **LO-22, LO-23, LO-24 and
LO-25 additionally have a reference predicate there**, so they are
specifications a builder can implement, not gestures.

| id | obligation | why the schema cannot do it |
|---|---|---|
| **LO-1** | Wire a validator at all. `experiments/lm_core/rig.py` implements v1 only; `./foundationctl check` never reads `experiments/lm_core`. | no consumer |
| **LO-2** | `record_id` uniqueness within and across families. | `uniqueItems` compares whole objects |
| **LO-3** | Referential integrity of every cross-record id field. | cross-instance lookup |
| **LO-4** | Provenance resolves at the named commit; `import_receipt.session` existed with role `builder`. | filesystem/Git access |
| **LO-5** | `root_component_id` enum equals the bound registry's root and root/component graph. | cross-document set equality |
| **LO-6** | `intended_integration_point` consistent with the architecture: `target` ↔ `feature_flag` ↔ `rung_ids` ↔ `clocks`, including that `feature_flag` is present exactly when `target` is an organ. | cross-document; conditional presence needs `if`/`then` |
| **LO-7** | **Surviving half only:** a `FATAL` review carries ≥ 1 punch **or** is cited by a retraction. The `PASS-WITH-PUNCHES` half became a schema rule (R4). | cross-record disjunction |
| **LO-8** | `retraction_completeness` is *every* site, and a broad `scope_kind` is warranted by the declared cohort. | needs a repository-wide search receipt; the second half needs judgement |
| **LO-9** | Numeric lower bounds (`bytes ≥ 0`, `episode ≥ 0`, `replicate ≥ 0`). | `minimum` unimplemented by the primary validator |
| **LO-10** | Upper bounds on array and string length. | `maxItems`/`maxLength` unimplemented |
| **LO-11** | No consumer may conjoin the three state axes or print a rollup flag. | a property of code |
| **LO-12** | The `STATUS.md` derivation is total under the **two-shape identity of §2**. | a property of the renderer |
| **LO-13** | Migration of `experiments/lm_core/rig.py`, `experiments/lm_core/render_status.py` and the implementation identity to v2.2, with mutant tests. | not attempted by this design |
| **LO-14** | Canonical record ordering by `record_id`. | not expressible |
| **LO-15** | A guard test on the schema's property set, so a later revision cannot quietly add a rollup member. | self-referential |
| **LO-16** | Global bindings are not fabricated: the `architecture` and `registry_binding` digests re-derive from Git, and the architecture block equals `experiments/lm_core/mechanisms.json`'s. | Git access; cross-document |
| **LO-17** | The import event exists: `import_event_path` resolves, its basename equals `import_event_id + ".json"`, and its packet, session, actor and role agree. | filesystem; cross-document |
| **LO-18** | Reviewer independence gates any source-asserted independent-validation token. | cross-record |
| **LO-19** | Formal-proof basis required when the record claims one. | needs `if`/`then`; see §4 for why the partition device is refused here |
| **LO-20** | Fixed-defect verification required when `state == "fixed"`. | needs `if`/`then`; see §4 for why the partition device is refused here |
| **LO-21** | Retraction chronology ordering. | value comparison is not a schema operation |
| **LO-22** | **NEW.** `control_id` uniqueness **by key** within a mechanism record. | uniqueness by key is not `uniqueItems` |
| **LO-23** | **NEW.** `punch_id` uniqueness **by key** within a review record. | same |
| **LO-24** | **NEW.** The retraction graph is irreflexive and acyclic. | two instance values cannot be compared |
| **LO-25** | **NEW.** Import events are content-**true**: the three digests re-derive from the bytes, and the event file carries the matching record and ledger digests. | hashing a file is not a schema operation |

Closed *by the schema* — enumerated in `x-validator-obligations.closed`, and
extended in v2.2 by: **verdict/punch coherence** (a PASS carries only closed
punches; a PASS-WITH-PUNCHES carries at least one; array and verdict cannot
disagree) and **import-event content binding is present and well-shaped**.

---

## 9. The probe

```bash
python3 experiments/lm_core/design_probe_ledger_v2_2.py
```

It measures, in order: validator-subset conformance; shared-shape invariants (17
structurally identical provenance blocks, 7 identical credit / states /
import_receipt blocks, and the six control-plane integration points identical to
each other); the five-families-in-seven-arrays partition; the R6 token-survival
and binding-position claims; the **structural diff v2.1 → v2.2 against the
declared change set**; the empty, populated and census instances; the
rejected-after mutants; the cross-version witnesses in both directions; the
objects v2.2 still accepts, each mapped to a named obligation and, for the four
new ones, flagged by a reference predicate that does *not* fire on the clean
population; the **census as real matrices**; the three-way agreement of schema,
document and computation on the census identities; the agreement between
`x-repairs` and the fixture registry, including that no open obligation is
without a fixture; the design-time cross-document measurements; and the
resolution of every path named by the three v2.2 files.

Exit status 0 means every enforcement assertion held and every declared path
resolved. Any other status means this document is overclaiming.

---

## 10. Build-phase sequence (not performed here)

Unchanged except that the object under review is v2.2:

1. A **fresh review of the exact v2.2 descendant**. FATAL stops everything and
   produces v2.3 as a further versioned descendant — never an in-place edit.
2. Only then Step 3, the prereg-only commit.
3. Implement `validate_evidence_ledger_v2_2()` in `experiments/lm_core/rig.py`
   with the LO-2/LO-3/LO-12/LO-14 checks and mutant tests. (LO-1, LO-13)
4. Implement the provenance resolver (LO-4), the cross-document binders (LO-5,
   LO-6, LO-16, LO-17), the conditional checks (LO-7, LO-18, LO-19, LO-20,
   LO-21) and the four new checkers (LO-22, LO-23, LO-24, LO-25) — the last four
   have reference predicates in the probe to port.
5. Extend `experiments/lm_core/render_status.py` to the two-shape census
   identity with the per-column totality assertion and the no-rollup header
   test.
6. Only then migrate `experiments/lm_core/evidence_ledger.json` to v2.2 **still
   empty**, and re-run `experiments/lm_core/render_status.py --check`.
7. Import records one family at a time, under a **builder** lease, with a fresh
   review per batch.

Steps 2–7 are the builder's; this session performed none of them.

---

## 11. Prohibitions

* This repair grants no claim, capability, packet promotion, or rung credit.
* No record was imported. `experiments/lm_core/evidence_ledger.json` is
  unmodified and still carries `"records": []` under schema v1.
* **v2 and v2.1 are preserved unchanged.** All six predecessor files are
  byte-for-byte as their reviews found them.
* No historical Wayfaring result was read into anything. Where this document
  names a source path it is naming a *shape* to be bound later, never asserting
  a finding.
* The synthetic objects inside
  `experiments/lm_core/design_probe_ledger_v2_2.py` are probes, not records.
  They point at sources that do not exist, and the probe asserts their absence.
  None may be copied into the ledger.

---

## 12. Residue — what this repair does not fix

* Sixteen of the twenty-five obligations still have **no checker**, including
  every cross-document and cross-record one. The schema's reach ends where the
  file system begins.
* `LO-19` and `LO-20` are *partially* expressible by the same partition device
  R4 used, and v2.2 deliberately does not apply it (§4). That is a decision, and
  a reviewer is entitled to overturn it.
* `record_substance_sha256` and `ledger_sha256_before` are, until LO-25 exists,
  **unverified digests** — exactly as cheap to fabricate as the global bindings
  E1 complained about. The schema makes them mandatory and well-shaped; only a
  checker makes them true.
* The census identities are specified and probed on a synthetic population. No
  renderer implements them yet (LO-12), and `experiments/lm_core/STATUS.md` is
  still derived under the v1 contract.

<!-- MACHINE-CENSUS-IDENTITY
S3 shape=partitioned columns=1 denominator=N grand_total=N
S4 shape=partitioned columns=5 denominator=N grand_total=N
S5[demonstrated] shape=replicated columns=2 denominator=N grand_total=2N
S5[independently_validated] shape=replicated columns=2 denominator=N grand_total=2N
S5[integrated] shape=replicated columns=2 denominator=N grand_total=2N
S6 shape=partitioned columns=5 denominator=N grand_total=N
S7.defect_fix_state shape=partitioned columns=1 denominator=N_defect grand_total=N_defect
S7.review_verdict shape=partitioned columns=1 denominator=N_review grand_total=N_review
S7.punch_status shape=partitioned columns=1 denominator=P grand_total=P
-->

<!-- MACHINE-PATH-LIST
foundationctl
experiments/lm_core/README.md
experiments/lm_core/STATUS.md
experiments/lm_core/evidence_ledger.json
experiments/lm_core/evidence_ledger_v2.schema.json
experiments/lm_core/evidence_ledger_v2_1.schema.json
experiments/lm_core/evidence_ledger_v2_2.schema.json
experiments/lm_core/mechanisms.json
experiments/lm_core/rig.py
experiments/lm_core/render_status.py
experiments/lm_core/design_probe_ledger_v2.py
experiments/lm_core/design_probe_ledger_v2_1.py
experiments/lm_core/design_probe_ledger_v2_2.py
experiments/lm_core/EVIDENCE_LEDGER_V2_DESIGN.md
experiments/lm_core/EVIDENCE_LEDGER_V2_1_REPAIR.md
experiments/lm_core/EVIDENCE_LEDGER_V2_2_REPAIR.md
program/architecture/living_mind.json
program/repositories_v1_2.json
-->
