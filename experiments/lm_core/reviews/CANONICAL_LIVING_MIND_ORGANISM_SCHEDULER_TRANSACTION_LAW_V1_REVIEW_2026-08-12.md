# Fresh design review — canonical organism scheduler and transaction law v1

**Verdict:** `FATAL`

**Review kind:** creditless work-bound design/software review for `LMWORK-0037`
under packet `LM-CORE-RIG`

**Candidate:** commit
`7db4d7f6958933f797bcc98f959cecad61f9bc06`, tree
`93983d85f7b9d2f787d5e39f09a99e377aee9044`

**Source commit:**
`f021b33ec3c0913debf381d0386d66235c334396`

**Source:**
`experiments/lm_core/protocols/CANONICAL_LIVING_MIND_ORGANISM_SCHEDULER_TRANSACTION_LAW_V1.md`,
34,120 bytes, SHA-256
`44ce599b95883c4b4480bcfdbac425701a49ba9a633f5bffa946af706ce4f314`

**Submission event:**
`20260812T060327Z-LM-CORE-RIG-decision-fb77e3cd8fde`

**Independence:** fresh-context procedural review by the packet's distinct
`built_rig_referee`; this is not an independent scientific replication.

## Scope and method

I read the canonical doorway, Nursery v1, organism build contract v1.2, both
immutable `LMWORK-0036` blocker events, the complete `LMWORK-0037` record, the
current architecture objects and interfaces, and every line of the submitted
scheduler law. I then attacked the exact reservation/source schedule, the C1
credit chain, every owner branch, evaluation scoring, quiescence, deliberate
restart, crash recovery, replay/ABA, receipt construction and parent closure,
and the proposed architecture/schema leaves.

The review confirms several real closures. Capacity one is frozen rather than
left to a builder. The three C1 occurrences are correctly distinguished from
action epochs. The seven declared Nursery parameter owners match the enabled
subset of the current architecture's trainable-parameter records. The design
does not mutate architecture, code, claims, evidence, or scientific status, and
its explicit authority ceiling is honest.

Those advances do not make the contract implementable. The following findings
are construction failures, not requests for more ceremony.

## F1 — the receipt digest is circular and generally unconstructible

Section 3.2 requires `receipt_id` inside every `ReceiptEnvelope` (lines
136–162), hashes `receipt_without_receipt_sha256` while excluding **only**
`receipt_sha256` (lines 171–177), and then defines `receipt_id` from the first
24 hex characters of that resulting digest (lines 179–180). Therefore the
hashed substance contains the value that must equal a prefix of its own hash.
The contract asks the builder to find a 96-bit SHA-256 fixed point; it does not
define a deterministic content-addressing operation.

This alone is `FATAL`. Repair by defining one acyclic substance that excludes
both `receipt_id` and `receipt_sha256`, hashing it once under the kind domain,
and deriving both identifiers from that digest. Freeze collision handling and
include a mechanical fixture that constructs and recomputes every receipt
kind.

## F2 — scoring is impossible under the mandatory seven-owner transaction

The scheduler requires LEARNING to emit all seven deltas and every owner to
apply one, including an all-zero delta (lines 344–383). It also says a scored
query is legal only after all seven owner applications (lines 407–410).
Nursery v1, however, requires every scored query to hard-disable **all** durable
writes; even an attempted LEARNING, BODY, TEMPORAL, ARCHIVE, THOUGHT, AGENCY,
MOUTH, or other durable write makes the run `RUN_INVALID` (Nursery lines
419–436).

An all-zero application is still the expressly required owner application and
therefore an attempted durable write. Consequently every evaluation fork that
obeys this scheduler is invalid under the preserved protocol.

Repair requires a frozen, identity-bound transaction class or lineage mode,
not a runtime convenience flag. A training transaction may retain the exact
seven-delta/seven-application closure. A one-query evaluation transaction must
have an exact no-durable-write inventory, terminal law, and validator proving
that no owner delta or application was attempted and that the durable digest is
unchanged. The two inventories, their admission authority, and their scoring
eligibility must be enumerated without weakening training completion.

## F3 — non-Act and busy receipts cannot inhabit the universal envelope

The law says every canonical receipt without exception contains a
`transaction_id`, source action-cycle epoch, and queue position (lines
134–163). Yet a non-Act admission explicitly does not reserve a slot or
increment any action coordinate (lines 225–230), while a busy rejection refuses
to create a second transaction (lines 231–239). Neither receipt can truthfully
carry the required transaction envelope. Attaching either to the occupying
transaction would misattribute another decision; attaching it to a new
transaction would violate capacity one.

Repair by defining a separate, acyclic scheduler admission-attempt identity
and receipt family outside the organism transaction envelope. It needs its own
attempt sequence, decision/gate parents, exact C5 occurrence, disposition, and,
for `rejected_busy`, a reference to—but not membership in—the occupying slot.
Freeze how non-Act attempts terminalize and how they enter the clock/frontier
chain.

## F4 — a decision generated during drain can become the next admitted action

Admission is blocked while the slot is occupied, but decision **generation** is
not. The current architecture produces AGENCY decisions at C5 for later C5
consumption. Under the submitted schedule, AGENCY and THOUGHT apply their
deltas at C2 of round `r0+4`, AGENCY can then emit a decision at C5 of that
round, and BODY/EAR/MOUTH/TEMPORAL do not apply the remaining deltas until C1
of `r0+5` (lines 267–276). Once the slot clears, that already-produced decision
can be admitted at C5 of `r0+5`. It was computed before the transaction's final
owner applications and before terminalization.

Thus the source slot is single-in-flight while the policy decision crossing it
need not descend from the completed transaction. The next action can silently
use stale organism state.

Repair by requiring every reservable decision and gate receipt to be a causal
descendant of the prior transaction terminal and any required quiescence or
admission barrier. Decisions emitted while occupied must close as rejected and
be forever inadmissible, or decision production itself must be suppressed and
a fresh post-terminal decision occurrence scheduled. Recompute and freeze the
resulting C5 arithmetic and add the stale-decision hostile case.

## F5 — lifecycle receipts and the barrier transition are undefined

Sections 8 and 9 rely on a no-source drain-barrier receipt, checkpoint receipt,
and restart receipt (lines 393–405, 397–398, and 442–451). None appears in the
legal receipt-kind/disposition table (lines 182–193) or in the future schema
definitions (lines 639–658). They also cannot truthfully use the universal
transaction envelope after the slot is clear.

The barrier trigger is additionally not total: it is set “before its last
possible source admission,” but the law never states whether an empty-slot C5
with the flag set admits that last Act or closes admission immediately. Both
implementations satisfy different phrases and yield different experiments.

Repair with explicit lifecycle receipt families for barrier, checkpoint, and
restart; exact parent sets and clock occurrences; and a finite barrier state
machine such as `OPEN -> LAST_ADMISSION_ARMED -> DRAIN_ONLY -> QUIESCENT` whose
transition at every C5 is frozen. Add each schema and disposition to the exact
future file plan.

## F6 — the claimed compare-and-swap is only an overwrite-by-rename

Section 9.2 calls each occurrence an atomic compare-and-swap, but its mechanism
is “sync temporary file; atomic rename; sync directory” (lines 453–469). Rename
does not compare the expected parent and does not fence two processes. Two
writers can derive different children from one head and publish by
last-writer-wins; the overwritten child need not remain available for the
proposed “two heads” recovery check. A process nonce is mentioned for planned
restart, not as a non-reusable writer fence for every occurrence.

This leaves crash ABA, duplicate owner application, and lost committed state
possible even though each individual file is valid.

Repair by freezing an actual single-writer/fencing protocol: immutable
append-only state generations, expected-parent comparison under an
OS-enforced exclusive owner/fence, a monotone non-reused fence coordinate in
state and receipts, and an atomic authority-pointer update that cannot silently
erase a competing child. Freeze acquisition, loss, crash, recovery, and
exhaustion semantics. Recovery must enumerate all published generations and
fail closed on a fork before choosing a head.

## F7 — receipt-parent completeness still contains builder choices

The design freezes consumer occurrences but never freezes the emitting
occurrence for the three consequence emissions. It requires a clock receipt for
every C0–C5 occurrence (lines 201–214) without defining the clock-receipt parent
chain. The terminal then parents “the last occurrence receipts needed to prove
the schedule” (lines 328–332), which leaves the word “needed” to the builder.
Busy and non-Act receipts during drain are also absent from the successful
transaction inventory (lines 293–318).

Repair by enumerating the full semantic receipt inventory and parent algebra:
the exact emission occurrence for every edge, the predecessor of every clock
receipt, the treatment of scheduler-attempt receipts, and the exact—not
advisory—terminal parent set. A hostile fixture must delete an otherwise idle
clock occurrence and another must replace the full clock chain with only the
last receipt.

## F8 — the future amendment plan references objects it does not introduce

The proposed `scheduler_policy` names
`PROFILE-NURSERY-GROWTH-V1` (lines 572–594), but that profile is absent from the
current architecture; Nursery itself says it must be introduced in a reviewed
descendant. Section 11 neither adds the profile nor names an accepted ancestor
that will do so. It also says “the future canonical organism-state schema”
without freezing a file path (lines 663–693), and refers to future World
production/delivery schemas without naming their files (lines 695–709).
Lifecycle receipt schemas from F5 are absent. Therefore an amendment that
implements §11 exactly still cannot validate the referenced profile or choose
the complete schema surface without design discretion.

Repair by either making the scheduler amendment depend on one exact accepted
profile/state-schema introduction or by listing every profile, schema file,
root leaf, and receipt definition in this versioned plan. Unique semantic
selectors and pre/post blobs remain required.

## F9 — counter exhaustion and genesis are not total

Transaction, action-cycle, round, occurrence, scheduler-step, and slot-generation
coordinates are described only as unsigned values (lines 72–85). The law says
slot generations are never reused but supplies neither an unbounded canonical
integer representation nor a bounded exhaustion transition. It also requires
`prior_terminal_receipt_sha256` in the first transaction identity without
defining its lineage-genesis value (lines 107–127).

Repair by freezing canonical arbitrary-precision nonnegative integer encoding,
or fixed bounds plus pre-mutation exhaustion failure for every counter. Define
the genesis terminal/frontier object and its exact digest parentage. No counter
may wrap, saturate, or increment partially.

## Disposition

The local consequence-to-credit-to-owner schedule is a useful skeleton, but
the submitted v1 contract is not total or implementable. Findings F1, F2, F3,
F4, and F6 independently satisfy the registered hard stops. The minimal lawful
next action is a versioned v1.1 amendment, preserving v1 byte-for-byte, that
closes the nine findings above and adds the corresponding hostile cases. It
must be resubmitted and reviewed fresh before any architecture, interface,
schema, machine companion, fixture, or implementation work.

No experiment, evidence, integration, capability, adapter, organ, claim, or
rung credit is authorized by this review.
