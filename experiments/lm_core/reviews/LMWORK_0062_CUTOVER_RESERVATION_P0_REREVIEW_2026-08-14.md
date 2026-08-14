# LMWORK-0062 activation reservation P0 rereview

Date: 2026-08-14  
Packet: `LM-CORE-RIG`  
Referee: `fresh-lm-core-contract-referee`  
Foundation role: `referee`  
Credit: false  
Verdict: **PASS**

## Exact boundary and failure scar

I rereviewed only repair terminal tip
`b546062151de636b5cd1ae7be689b7a76d9efde5`, tree
`ad67eccb30463f99af6fdff50b5b38129598a3c6`. The repair commit is
`50c04f67f36f90ee92d668dee20b1d5e4de808d8`; canonical `main` remained its
clean pre-repair parent `dfc6b05e20ecf300763a7b91374530ed8e16a113`.

The failed activation scar
`9c0d2890d432e26a810539e6ebd6792aa8ca8b93` is a direct ancestor. It records
that the sole attempted invocation failed before publication because the old
preflight treated every historically completed release-reservation journal as
live occupancy. No certificate, activation audit, terminal replay, projection
settlement, or main advance escaped that failure.

The repair is exactly `foundationctl` +8/-3 and the existing single I6 test
method +25/-2. The remaining range contains only the failure and worker
handoffs. Activation was absent, the tree was clean, and sessions were empty
before this fresh referee lease.

## P0 disposition

No P0 remains.

The repaired preflight still obtains reservations through
`submitted_work_reservations()`. That function validates each journal's path,
request, preimage/postimage, claim, event, registry, session, role, and content
bindings before classification. The repair therefore does not forgive corrupt
history; it merely feeds validated rows into the already-shared
`effective_active_work_ids()` occupancy projection.

That projection blocks all three effective legacy forms:

1. every registry row whose current `queue_state` is `submitted`;
2. every valid live claim, after its work/question/packet/resource/scope
   bindings pass validation; and
3. every validated historical submission reservation that maps to a currently
   `ready` row by exact work and question identity.

Reservations mapped to terminal rows are inert fossils, not runnable work. A
real read-only coordination diagnostic validated 57 such journals, mapped all
57 to canonical rows, observed zero claims and `effective_active=[]`. Their
precise current states are 44 `complete` and 13 `blocked`; all are terminal and
none is `ready` or `submitted`. This is the truthful refinement of the worker's
shorthand “completed rows.”

Read-only in-memory probes against one real identity (`LMWORK-0027`) then
proved that changing the current row to `submitted`, presenting a correctly
bound live claim, or changing the row to `ready` while retaining its
reservation each produces `effective_active=['LMWORK-0027']`. A reservation
with a drifted question key fails closed with
`coordination bus corruption: submitted reservation question drifted`.

The command still runs strict program validation before it consults effective
occupancy, still requires the sole fresh integrator session, and retains every
certificate, lifecycle, operation-journal, activity, parent, and absence gate
from the prior PASS review. No schema, object type, authority module, registry,
MCP, generated view, or architecture was changed.

## Retained I6 test

`test_i6_cutover_command_constructs_one_transaction_and_fails_closed` remains
the only activation-command test. It now supplies a realistic historical
reservation mapped to a complete row and proves successful construction is not
blocked; the same reservation mapped to a ready row is rejected as effective
active work. Its certificate/event transaction, target-tamper, lifecycle, and
pre-publication no-residue checks remain intact. This is a direct I6 cutover
isolation repair, not a new mechanism.

## Bounded verification

- Python compilation: PASS for `foundationctl`, `work_objects.py`,
  `work_slots.py`, and both focused test modules.
- Focused work-object tests: PASS, 29/29 in 2.245 seconds.
- Focused scheduler tests: PASS, 18/18 in 0.063 seconds.
- Repair range and worktree `git diff --check`: PASS.
- Strict validation: PASS — 30 claims, 19 packets, 1,071 events, 18 organs,
  320 Lean nodes.
- Real coordination ledger: PASS — 57 fully validated terminal reservation
  journals, zero claims, zero effective active work.
- In-memory submitted/live-claim/reserved-ready/corrupt-binding probes: PASS.
- Activation remained absent. No command exceeded 20 minutes.

I did not invoke activation, run any terminal replay member, settle
projections, render generated views, run a broad Foundation suite, build Lean,
run GenViews, mutate `main`, or touch MCP.
