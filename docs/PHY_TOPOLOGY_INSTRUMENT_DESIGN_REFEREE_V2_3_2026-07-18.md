# PHY topology-instrument contract v2.3 — fresh nonpromoting design audit

Verdict: **FATAL**

Packet: `PHY-TOPOLOGY-INSTRUMENT-CONTRACT`

Review kind: design audit at packet stage `building`

Auditor: `codex-phy-topology-v2-3-design-referee`

Auditor session:
`20260718T170040Z-codex-phy-topology-v2-3-design-referee-b5cd1641`

Reviewed Foundation HEAD:
`5dbbb20ace748a29320449543bcbbc093e0d2318`

Reviewed Foundation tree:
`5bf09a906988685a1f3981f588f16a77c5cacbc0`

V2.3 author candidate:
`376f362335042b214c66bb69b2148ce502d31539`

Six-receipt registration commit:
`395cbcf92d5df9babcdc6970fe930b88563a848b`

Branch observed: `codex/phy-nucleogenesis-audit`

## 1. Bottom line

V2.3 makes real design progress. It separates pre-review inputs and planted
detector vectors from post-authorization results, keeps the packet at
`building`, leaves `execution_authorized=false`, preserves the accepted v2.2
built-rig FATAL and all seven old receipts, names the raw gauge-dressed source
object correctly, and specifies a substantially stronger MPFR, S0, K0-star,
orchestrator, and no-overwrite boundary.

Those repairs are not yet a coherent executable contract. The v2.3 schema
explicitly accepts a `scientific-execution-result` containing only one
`outcome-record` plus favorable token strings. It does not require any current
trace, independent rounding trace, S0 certificate, successor trace, K0-star
replay, mutation result, scale certificate, or even uniqueness of output
roles. The candidate's own static regression constructs that token-only object
and requires it to validate. This recreates the evidence-deletion defect that
previous FATAL reviews were meant to eliminate.

The mandatory mutation suite is also not well-defined under its own ordered
provenance predicates. M03--M08 and M10--M12 change content-addressed or signed
bytes but are expected to reach later semantic detectors after invocation,
address, source-closure, and policy checks. The design never defines a
mutation envelope that says which hashes/manifests/signatures are preserved or
recomputed and how those deliberately changed objects remain authorized.
Therefore the promised exact first-false predicate is generally pre-empted or
ambiguous.

Two further structural holes reinforce the verdict: strongest-null input
objects and detector-vector identities are optional or cross-substitutable in
the schema, and a valid S0 zero-exclusion is not cleanly separated from a
machinery failure in the orchestrator state machine. A favorable result is
again reachable without the evidence claimed for it, while several intended
negative routes are not deterministically reachable.

The verdict is therefore **FATAL at design scope**. This report does not alter
the packet, claim, artifacts, lifecycle stage, execution authority, old
candidate, or accepted built-rig FATAL. It authorizes no builder, detector
materialization, run, transition, science, or downstream physics.

## 2. Review boundary and prohibited surfaces

The worktree was clean at the exact reviewed HEAD/tree. The only other active
Foundation lease was the unrelated `FND-LEAN-MIND-BRIDGES` author lease; it did
not overlap this report. This auditor acquired one narrow write lease for this
report path only.

The audit read the governing policy and schemas, packet and claim, all six
v2.3 design artifacts, all six receipt events, the v2.2 design rereferee, the
accepted built-rig FATAL report/event/handoff, retained Rust source snapshots,
and the v2.3 author handoff. It used Git/object/hash/text inspection and the
ordinary strict graph check only.

It did **not** execute the v2.3 design-regression program, any orchestrator,
detector vector, mutation, Rust/reference/certificate source, Cargo, Lake,
full CI, estimator, simulation, scientific run, downstream physics, N2, or
semantic/WIRE security-shaped operation. No input, vector, output, token, or
certificate byte was materialized.

## 3. Exact six-file cohort and preserved FATAL

The current bytes independently match the packet and receipt events:

| Artifact | Bytes | SHA-256 | Receipt |
|---|---:|---|---|
| phase-separated schema | 21,252 | `6a3a21af3ac832a8f15e1ecea6a3321a7470460b2cbb41ece0ee0a47c31813ce` | `20260718T161909Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-80b35fdcab85` |
| fixture catalog | 29,335 | `375d0131f1ad86c7fca3641e12df0035a1dc673a2ed87407e1528e8cb0236514` | `20260718T162334Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-d59a6a773dde` |
| negative contract | 21,459 | `aae9e9ed7d6725d58798d0039d62f5be1d658f3e7a4003b239c826b6bc2fd90c` | `20260718T163120Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-7ae773f2b860` |
| orchestrator contract | 15,090 | `e9a9cfe7074251a5efa43ae9f565221cdd08d8d7482f65061c44bc8ee68de319` | `20260718T163425Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-e968f323aa3f` |
| static design regression | 18,609 | `8fa78c9664e0ae714ae228060013f9aea3a9c3585fe9ca8fa26b90b7dd48bceb` | `20260718T163609Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-40e202910483` |
| preregistration | 16,455 | `5ff73136e8fdf6047ce296e1387f3ec3ceb061d539f9b360b855f28d87f4b58a` | `20260718T163812Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-49b42d1c4beb` |

Every event binds candidate commit `376f362...`, and every receipt-introduction
event is ancestral through registration commit `395cbcf...`.

The accepted v2.2 built-rig FATAL remains exact:

- report SHA-256:
  `b35d1d26d0e6442e959f1a9fea2e24c103a1e5170b4ec1b53bed861519622c30`;
- report commit:
  `acd9843cbb4ac15c5d431777d90514134e8d185a`;
- event:
  `20260718T124600Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-67dc674eb4a6`;
- failed built candidate:
  `cd19d0b0d722b6606bd9966ff97442f9c3bdee0a`.

V2.3 does not supersede or weaken that verdict. It is a design proposal for a
wholly new future build, not evidence that any missing component now exists.

## 4. Positive design findings

### 4.1 Phase separation and default denial are directionally correct

Input manifests and planted detector-vector manifests carry
`execution_authorized=false`; result manifests require true plus two named
authority-event fields. The orchestrator contract consumes a read-once
capability before output/scientific state, rejects alternate launch surfaces,
uses an absent invocation-derived final path, and specifies a same-filesystem
staging/flush/fresh-read/no-replace commit. These are meaningful repairs to the
v2.2 review-before-output deadlock and overwrite surface.

### 4.2 The current source object is now named correctly

The retained source computes raw-edge
`G_e = transpose(R_src(e)) * V_e * R_dst(e)`, pushes raw edges in stored array
order, and enumerates `a<b` pairs without destination deduplication. The v2.3
catalog preserves this multiplicity/order and matches the source numerator,
denominator, strict `abs(denominator)>1e-8` branch, `atan` rather than `atan2`,
prefix, and `4*pi` normalization. The local action
`R_i'=H_i R_i`, `V_ij'=H_i V_ij H_j^T` gives `G_ij'=G_ij` in exact algebra;
the pure-gauge control `V_ij=R_i R_j^T` likewise gives exact-real identity.

The contract also correctly refuses to treat this scalar/current expression as
a particle, continuum degree, or law of nature.

### 4.3 MPFR, S0, and K0-star objects are separated honestly

The MPFR proposal forbids host `atan` as authority, requires exact binary32
decode and per-operation rounding, retains directed enclosures and tie proofs,
and fixes precision escalation. S0 triviality is distinguished from numerical
zero containment. K0-star finite contiguity/chain replay is distinguished from
the successor estimator. The design truthfully records that none of these
implementations or result bytes exists yet.

These positives narrow the repair. They do not overcome the fatal reachability
and evidence-binding defects below.

## 5. FATAL findings

### F1 — the result schema admits a scientific PASS with no claimed evidence

`resultManifest.outputs` is merely a nonempty array of role/artifact pairs.
There is no `uniqueItems`, no exact role set, no track/control conditional, and
no requirement for the machinery or scientific evidence named by the catalog.
The only scientific branch constraint is that `machinery_token` equal
`TOPOLOGY_MACHINERY_VALID` and `scientific_token` be one of four strings.

This is not hypothetical. The static regression's `result_manifest` places
exactly one output in the array—an `outcome-record`—sets
`TOPOLOGY_MACHINERY_VALID`, and, for its scientific positive, sets
`TOPOLOGY_INSTRUMENT_VALID`. It then requires that object to validate as a
positive manifest. Thus a schema-valid favorable result can omit:

- all current operation/site/total traces;
- the independent MPFR rounding trace;
- S0 triviality and outward interval evidence;
- successor signed-preimage trace and degree result;
- K0-star contiguity and chain replay;
- mutation detector results;
- the scale certificate; and
- every null/control-specific result other than the asserted token.

The prose orchestrator promises a “complete” result, but neither schema nor
the static design regression defines completeness. This is the same class of
evidence-deletion failure that made the old smooth-certificate hole fatal.
Favorable token reachability without its evidence is FATAL.

### F2 — strongest-null inputs and detector identity remain structurally optional

The schema's required `currentInput` fields stop at the generic graph/frame/
link/numeric fields. `s0_triviality_input` and `scalar_adversary_input` are not
required and may be null. Likewise `successorInput` does not require
`k0_star_contiguity_input` or `k0_star_chain_input`, and both may be null.
`fixture_class` is an arbitrary nonempty string; no conditional binds S0,
CUT/branch, or K0-star control IDs to their mandatory special inputs.

The detector-vector schema has the same shape hole. `vector_id` and
`detector_ids` are independently constrained enums; there is no conditional
requiring current-prefix vector exactly `[M06,M12]` and degree vector exactly
`[M10]`. A current vector can name only M10, a degree vector can name only M06,
or either can omit a mandatory detector while remaining schema-valid.

The regression tests neither family of deletion/substitution. It constructs
the intended values and then checks only authorization/evidence-class changes.
Catalog prose cannot make nullable or cross-substitutable manifest bytes
structural. The strongest-null and M06/M10/M12 completeness claims therefore
remain falsifiable by schema-valid omission.

### F3 — the exact M01--M12 first-false contract conflicts with earlier provenance gates

The mandatory predicate order is authority, no-overwrite, schema, content
address, source closure, toolchain/config/seeds, and policy binding before the
semantic detectors. The mutation state then says to apply M01--M12 to isolated
copies and demand each declared exact first false.

But the design does not define a canonical mutation envelope or rebinding law.
It never says which target hashes, parent manifests, manifest IDs, source
closures, signed invocation digest, or policy bindings are retained versus
recomputed for each isolated mutation. Consequently:

- M03, M07, M09, M10, and M12 alter addressed payloads. Retaining their
  declared addresses makes `P_CONTENT_ADDRESS` fail before the promised
  orientation/multiplicity/certificate/prefix detector. Re-addressing them
  changes parent manifests and their invocation/policy bindings.
- M04 and M08 replace generator/reference source expressions. Unless a
  separately authorized mutated closure is defined, `P_SOURCE_CLOSURE` fails
  before `S_PURE_GAUGE_NULL` or `C_BRANCH_SEMANTICS`.
- M05 changes the frozen numeric policy. Its intended policy failure is
  plausible only after specifying how the mutated invocation remains
  authority-valid.
- M11 removes an ID from the signed frozen invocation. Without an explicit
  test-signing/rebinding rule, `P_INVOCATION_AUTHORITY` fails before
  `P_DEFAULT_NEGATIVE_COHORT`.
- M06/M10/M12 now name real planted-vector fields, which is an improvement,
  but changing those bytes has the same address/manifest-ID problem. Merely
  naming the later detector does not make it the first false.

M01/M02 and M09 intentionally test early provenance checks, proving the design
already cares which gate fires first. The missing rebinding semantics cannot be
deferred to implementation: it determines the meaning and reachability of the
frozen expected tokens. The static regression checks only mutation IDs, target
strings, and detector strings; it does not construct even one self-consistent
mutated manifest/invocation and replay the ordered gates. The advertised exact
M01--M12 isolation contract is therefore not yet an executable design.

### F4 — a valid falsifying null is conflated with invalid machinery

The S0 contract correctly makes both `S0_INTERVAL_CONTAINS_ZERO` and
`S0_INTERVAL_EXCLUDES_ZERO` reachable and says exclusion honestly invalidates
the current null. The current scientific pair likewise includes
`CURRENT_METER_NULL_INVALID`.

However, `P_STRONGEST_NULL` says a failed strongest null has false token
`TOPOLOGY_MACHINERY_INVALID`, and the orchestrator's
`SCALE_AND_NULL_CERTIFICATION` failure goes directly to
`SEALED_MACHINERY_INVALID`, where `scientific_token` remains `NOT_RUN`. Science
dispatch is reached only after machinery validity. The contract never states
whether a valid, narrow, correctly replayed S0 interval that excludes zero is:

1. valid machinery carrying a negative scientific result;
2. a machinery failure that suppresses the scientific token; or
3. a result that must be rerun in the later science phase.

The first is consistent with the both-way scientific token; the second is the
written state-machine edge; the third would duplicate the strongest-null run.
This ambiguity risks turning an honest null falsification into a generic rig
failure and makes `CURRENT_METER_NULL_INVALID` unreachable on the strongest
named current control. The same boundary must distinguish an invalid K0-star
certificate/replay from a valid replay followed by a successor-estimator
degree mismatch.

Both-way outcomes must be reachable as the exact correct class. This one is
not yet defined well enough to implement without post hoc judgment.

## 6. Nonfatal punches retained for the next version

- The catalog calls the bare diagnostic neighbour array “explicitly frozen,”
  but the v2.3 input schema contains only raw `src/dst/row_ptr` artifacts. A
  future version should either address the deduplicated list or freeze the
  exact first-occurrence derivation matching `build_site_neighbors`.
- Event fields in a result manifest are only string-pattern checked. The
  orchestrator must prove kind, verdict, actor/role separation, exact reviewed
  candidate, report digest, ancestry, distinctness, and current authority;
  schema shape alone supplies none of this.
- The MPFR design is detailed, but the next version must specify one exact
  implementation-level proof record for `mpfr_can_round` plus midpoint/tie
  analysis and how verifier independence is checked. This is a built-rig
  obligation, not present evidence.

These punches are not needed to reach FATAL; F1--F4 already do.

## 7. Governance finding

Current policy permits `record-referee` from an `auditor`, but design verdicts
are transition evidence only for `proposed -> {frozen,referee_blocked}`. At the
current `building` stage, a design PASS/FATAL event is not evidence for
`building -> {ready_to_fire,built_referee_blocked}`. Even so, the explicit
program-lead mandate for this nonpromoting audit requires a report-only finding
and handoff for a FATAL verdict.

Accordingly this audit records no official referee event, performs no
transition, rotates no artifact, changes no packet or claim, and supplies no
builder/execution authority.

## 8. Required repair and next legal action

Open a new versioned author/design amendment; do not edit v2.3 in place. At
minimum it must:

1. make result evidence complete by exact track/control/phase-specific output
   role sets with uniqueness and required S0/K0/mutation/scale carriers;
2. make S0/scalar-adversary/K0-star input fields structurally mandatory for the
   exact controls and bind exact detector-vector IDs to exact detector sets;
3. define a canonical content-addressed mutation envelope for each M01--M12,
   including which bytes are deliberately changed, every recomputed address
   and manifest ID, the test-only authorization/signature relation, baseline
   versus mutated policy binding, and the exact ordered predicate replay;
4. add design regressions that construct every mutation transaction and prove
   the expected first false, rather than checking only strings;
5. split certificate/replay invalidity from a valid negative scientific null,
   making both current and successor INVALID tokens honestly reachable; and
6. preserve all old FATAL reports, seven old built receipts, v2.3 receipts,
   packet `building`, and `execution_authorized=false`.

After a fresh FATAL-capable audit of that new design, a separately authorized
builder may materialize a wholly new candidate. Nothing in this report permits
that builder yet.

The design has drawn a better lock and a sharper blade. The blade still cuts
its own evidence chain before it reaches the intended falsifier. **FATAL** is
the honest token.
