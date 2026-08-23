# Foundation research-control throughput review

Date: 2026-08-22

## Verdict

The evidence model is worth keeping. Content-addressed WorkSpecs, Candidates,
Reviews, Decisions, exact command identities, immutable receipts, scoped write
leases, and fail-closed scientific publication are the right bones for trusting
hundreds of workers.

The execution architecture is not yet suitable for hundreds of workers. It
couples local operations to global replay, serializes disjoint work through a
few shared Git paths, treats several pre-command control failures as spent
attempts, and binds the command router so tightly that a router defect can make
its own repair operationally impossible. The harness currently protects truth
by taxing motion. The target is to preserve the former and remove the latter.

## Evidence from the current system

- `foundationctl` is a monolithic command/validator of roughly 18,000 lines.
- The primary controller test file is roughly 9,800 lines. On the 2026-08-22
  repository, 192 tests took 1,013 seconds.
- A strict replay scans 31 claims, 20 packets, 1,474 durable events, 18 organs,
  and 420 Lean nodes. A representative strict check took about 19 seconds.
- `session-start` runs global program validation before acquiring a local
  session. A role defect in three unrelated immutable handoffs therefore
  blocked a new EP V4 executor before its scientific command started.
- v2 scheduling computes a focused immutable Work projection, then consults the
  global legacy registry to release grandfather rows. A legacy-registry defect
  can consequently suppress otherwise valid v2 dispatch.
- rendered handoff publication performs prospective global validation,
  regenerates shared views, writes an event, closes custody, and repeats source
  and output guards. Correct in isolation, this turns `program/events`, four
  generated views, and canonical `main` into shared serialization points.
- The legacy policy permits only five active packets and two formal claims.
  The v2 pure scheduler defaults to 64 active Works. Neither represents the
  stated target of hundreds of mostly disjoint workers.
- Run-attempt discovery treats any state or receipt for a command identity as a
  consumed attempt. Actor-role mismatches, session-start failures, wrapper
  preprocessing mistakes, and Candidate topology failures can therefore cause
  successor-Work churn even when the governed command never began.
- Actor-role compatibility, command topology, disk headroom, and commit shape
  are often discovered in different late phases rather than in one reusable
  preflight.
- The immutable Work store retains superseded, failed, and never-started Works
  without a compact terminal index. The intake queue also contains proposals
  whose target paths have since appeared on `main`. This is valid history but a
  noisy scheduling surface.

## What must remain strict

These are P0 invariants and stay fail-closed:

1. Evidence bytes, object identities, causal parents, and receipt hashes cannot
   be fabricated, replaced, or silently lost.
2. No actor can grant itself a role, Review, Decision, lease, scientific seed,
   or credit.
3. A scientific command, environment, corpus, nonce, and authorization closure
   are exact and immutable at the execution boundary.
4. Conflicting write scopes cannot run concurrently.
5. Scientific credit requires a complete immutable result receipt and an
   independent result Review/Decision.

Everything else is an operational mechanism. It may be simplified when the
five invariants remain true.

## Failure in this incident and bounded recovery

Three immutable handoff events claimed roles their actors did not hold in the
historical packet snapshot. Rewriting or deleting them would destroy evidence;
granting the actors authority retroactively would be self-authorization.

The repair therefore uses an exact-ID and exact-content-hash quarantine. Each
event still passes schema, content, Git-introduction, session, and ancestry
checks. The quarantine only suppresses the already-proven historical role
attribution and removes the event from operational handoff attribution. A
wrong hash, unknown ID, valid historical handoff, missing entry, or broader
effect fails closed.

Because the root activation binds `foundationctl`, the repaired router would
otherwise invalidate v2 before it could validate the repair. A second narrow
bridge binds the exact current router Git blob in policy, requires strict replay
to be clean, and reruns normal activation validation while relaxing only the
router's current-byte comparison. Every other activation binding and all
authority-successor validation remain active. This is an emergency bridge, not
the desired long-term update mechanism.

## Target architecture

### 1. Three validation tiers

**Hot-path closure validation.** Registration, session acquisition, scheduling,
Review publication, and execution validate only the changed Work closure,
claimed packet capability, conflicting active scopes, and the latest signed
checkpoint roots. Target: sub-second for session operations and under two
seconds for registration/scheduling.

**Shard validation.** Each packet/Work has an append-only event shard and a
content-addressed projection root. Shard validators update independently and
produce compact proofs consumed by the hot path.

**Global settlement replay.** Full claims/packets/events/Lean replay remains a
required checkpoint before canonical settlement and release publication. It is
asynchronous to ordinary isolated work and may batch many disjoint closures.

No tier may turn a failed global audit into scientific credit. The distinction
is where work may be prepared, not whether invalid evidence may be accepted.

### 2. Capability records fixed before registration

Compile a Work launch capability containing the exact actor-to-role mapping,
command identity, write-scope digest, required disk class, environment digest,
Candidate topology, and allowed lifecycle transitions. Registration rejects an
incomplete capability once. Executor startup consumes it without rediscovering
roles from several mutable surfaces.

### 3. Honest invocation boundary

Use this attempt state machine:

`prepared -> custody_acquired -> command_started -> command_finished -> receipt_sealed`

Only `command_started` consumes a one-shot scientific attempt or nonce. Failures
before that boundary are recorded as preflight/custody scars and may be retried
under the same Work after the exact cause is corrected. Failures at or after the
boundary require a new scientific Work and nonce. Candidate publication failure
after a completed engineering command is a lifecycle failure, not a second
command execution.

### 4. Disjoint event shards and batched canonical settlement

Workers write to Work-local event shards and object namespaces. A single
integrator remains the canonical mutator, but settles a batch of non-conflicting
shard roots in one epoch. Generated global views become deterministic reducer
outputs of those roots, not files every worker must lease and rewrite.

### 5. Resource-based capacity

Replace fixed global limits of 5 and 64 with configured pools:

- hundreds of read-only/audit/formal-preparation lanes;
- bounded CPU, memory, disk, accelerator, hardware, and scientific-execution
  pools;
- one canonical settlement queue;
- exact path conflicts as the primary exclusion mechanism.

A dormant historical Work consumes no capacity. A formal worker touching one
new Lean file should not contend with an EP scientific executor except at the
settlement epoch.

### 6. Terminal and supersession index

Keep immutable objects forever, but maintain a content-addressed compact index
of terminal, superseded, failed-prelaunch, and actionable Works. Scheduler and
intake tools read the index plus incremental deltas rather than reinterpreting
all historical objects. Reconcile intake targets against current `main` and mark
already-landed or superseded proposals without deleting their records.

### 7. Review the evidence, not the universe

Independent Reviews verify sealed streams, exact source/receipt identities, and
the stated claim. They do not rerun unchanged test suites. Reruns occur only
when sealed evidence is missing, malformed, or claim-invalidating.

## Stopping rule

Engineering acceptance is complete when:

1. no P0 evidence-integrity or self-authorization defect remains;
2. the frozen hostile suite passes;
3. one live synthetic end-to-end run passes with one injected recovery;
4. an independent Review accepts its immutable receipt; and
5. remaining P1/P2 work is backlogged unless it invalidates the scientific
   claim.

Then execute the preregistered experiment. The process does not wait until no
reviewer can imagine another improvement.

## Required stabilizing tests

Immediate tests:

- exact-hash quarantine acceptance, broadening rejection, and removal failure;
- activation-recovery exact-router acceptance and wrong-router rejection;
- actor/role/capability preflight before run-directory creation;
- no one-shot consumption before `command_started`;
- crash recovery at every attempt-state transition;
- v2 scheduling remains available when an unrelated legacy shard is invalid;
- registration is idempotent across interruption before and after publication;
- Candidate topology rehearsal matches executor topology;
- 100+ disjoint simulated workers do not conflict or touch global views;
- conflicting paths serialize deterministically;
- reducer output is independent of shard arrival order;
- terminal/supersession index agrees with full replay.

Performance tests should assert invocation counts and wall-time budgets for the
hot path. The existing full-replay suite remains mandatory at settlement.

## Migration plan

### Now

1. Land the exact three-event quarantine and router recovery bridge.
2. Restore strict replay, v2 scheduling, session start, and generated views.
3. Register a fresh EP V4 successor because the failed launch already has a
   governed receipt; do not reuse the spent Work.
4. Preserve the two completed Lean lanes off-main until the EP executor releases
   canonical settlement custody.

### Next control-plane patch

1. Introduce the explicit invocation-boundary state machine.
2. Add one command that preflights actor roles, command topology, disk,
   activation, scopes, and Candidate shape and emits a reusable capability.
3. Separate focused v2 scheduling from global legacy replay by consuming a
   checkpointed grandfather-disposition root.
4. Add terminal/supersession and intake-reconciliation indexes.

### Structural scale-out

1. Shard durable events and projections by Work/packet.
2. Move generated views to batched reducer epochs.
3. Replace fixed worker counts with resource pools and path-conflict scheduling.
4. Exercise 100, then 500, simulated concurrent lanes before raising production
   capacity.

## Success metrics

- Session acquisition p95 below 1 second when scopes are disjoint.
- Registration and scheduling p95 below 2 seconds for a cached closure.
- Zero full-history scans on the ordinary local hot path.
- Zero scientific one-shot consumption before `command_started`.
- Zero role/topology surprises after capability preflight.
- At least 100 disjoint simulated active Works with deterministic projections.
- Full settlement replay remains green and produces the same roots as the
  incremental reducers.

The governing principle is simple: locks guard shared truth; they do not guard
the existence of other locks. Preserve the receipt, narrow the critical path,
and let the workers move.

## First throughput tranche implemented

The first bounded implementation tranche landed the two changes that fit the
existing command-router recovery authority without altering frozen scientific
or scheduler semantics:

- `session-start` now validates the clean committed policy, packet schema, and
  selected packet/role closure. It no longer replays every historical claim,
  packet, event, and Lean declaration merely to acquire local custody. Mutation
  and canonical settlement retain their full validators.
- `lm-run-preflight` performs one read-only launch audit before custody or run
  creation: exact Work closure, actor/role assignment, command/cwd/executable,
  environment identity, write authority and collisions, clean-main control,
  disk headroom, active activity, and prior attempts. Its output explicitly
  grants no dispatch or credit.
- focused unit tests prove the custody hot path cannot fall back into global
  replay, preflight refuses a recorded attempt, and the pure scheduler handles
  256 disjoint lanes deterministically while serializing 256 overlapping lanes
  to one launch.

On the 2026-08-22 tree, the focused custody authority check took about 0.05
seconds versus about 17.4 seconds for strict replay (roughly 350x faster).

The production capacity raise was deliberately not smuggled through this
tranche. `work_registry.json`, the scheduler/runtime, and their authority tests
are activation-bound. The pure scheduler is already proven at 256 lanes, but
raising the effective production ceiling from eight to 64 and then beyond 64
requires one explicit authority-successor upgrade. This is now a finite,
well-scoped follow-up rather than an excuse to keep the ordinary hot path slow.
