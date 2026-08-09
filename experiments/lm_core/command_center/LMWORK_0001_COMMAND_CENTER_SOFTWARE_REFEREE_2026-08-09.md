# LMWORK-0001 Foundation Command Center Software Referee

## Verdict

**PASS** for the exact software candidate and only for the application-level
Foundation command-center authority boundary described below.

No open software FATAL remains in the reviewed Phase-2 work-review and
adjudication seam. This PASS grants no scientific, empirical, theorem, claim,
rung, capability, execution, evidence-admission, or promotion credit. It does
not assert operating-system confinement. It permits only the separately
assigned adjudicator to consume this exact work-bound review under the existing
Foundation lifecycle rules.

## Exact identity and scope

- Packet: `LM-CORE-RIG`
- Work item: `LMWORK-0001`
- Question key: `CONTROL:FOUNDATION_COMMAND_CENTER:MVP_V1`
- Exact submitted-work event:
  `20260809T084131Z-LM-CORE-RIG-decision-7acb994017fc`
- Submission content SHA-256:
  `7acb994017fc27f0c66fbb74f1d976314a7a7b6c4a23f0336bec114d5e0d200c`
- Reviewed production candidate:
  `0328f22d545c71e900dcce52d903033903274f6e`
- Reviewed candidate tree:
  `2bf88fc5d672b733d832252ff05dbd3492972b60`
- Phase-2 base:
  `8c7bec2e41e84897a01c506e3274243e9ad2c060`
- Full base-to-candidate binary diff SHA-256:
  `2334ca798ab44a6ade31f3f95555cae07a3ad77a34840b5480c8a051e9f0f36e`
- Final narrow delta:
  `8272a9b1d8984be98a33a5f20d10779a3ad04c75..0328f22d545c71e900dcce52d903033903274f6e`
- Final-delta binary diff SHA-256:
  `724fafa822802bfb39f29eb58be222bf90eee59c3b550ec869b975cafc6add7b`
- Reviewed `foundationctl` SHA-256:
  `fc5e5150e48eaf19d0563cc23392ef0794190a96bc848c0c19df2214cc97d8a2`

Both binary-diff digests were independently recomputed from Git. The final
delta changes only the mutation-sensitive lifecycle regression, its handoff,
and deterministic generated views; it does not change `foundationctl`.

This report is the sole payload of report commit **R**. The immutable referee
event is to bind clean R as its `reviewed_commit`; R is a report-only descendant
of the production candidate above and therefore leaves the reviewed production
bytes unchanged.

## Independence

Fresh actor and context; no authorship, build, submission, adjudication, or
prior write participation in the reviewed candidate.

The referee began from exact clean candidate HEAD `0328f22d...`, confirmed its
tree, confirmed no active Foundation sessions, and performed the adversarial
software review read-only before opening the narrow report/event lease.

## Reviewed mechanism

The Phase-2 seam is deliberately smaller than a general runner:

1. `record-referee --work --submission-event` binds a fresh software or
   built-rig referee event to one exact submitted work record, candidate commit
   and tree, registry and work-record digests, report blob, submission event
   content, submission introduction, authority commit, and context digest.
2. `lm-work-adjudicate` is a distinct trusted-coordinator operation. It maps an
   exact `PASS` only to `complete` and an exact `FATAL` only to `blocked`, keeps
   the operation creditless, and can activate only named paused dependents whose
   complete dependency set is satisfied.
3. Reviewer, submitter, and adjudicator identities remain separated. Candidate
   drift, dirty state, a missing or stale review, review-event drift, verdict
   drift, unauthorized roles, and undeclared registry mutation fail closed.
4. Neither operation is exposed through the seven-tool worker MCP surface.
   Worker command execution remains disabled.

## Adversarial attack ledger and closures

The candidate lineage was attacked repeatedly. The discarded paths were used
as maps; each closure below is present in the exact reviewed tree.

### A1 — Current-registry laundering and extra adjudication mutation

**Attack.** Validate an adjudication against the mutable present registry, or
change more registry state than the declared submitted-to-complete/blocked
transition while still presenting a superficially valid decision event.

**Closure.** `living_mind_work_adjudication_binding_errors` loads the committed
pre-state at the adjudication commit and the committed post-state at the event's
introduction. `prospective_living_mind_work_adjudication` replays the sole
permitted transition, and stable serialized equality requires the introduced
registry to equal that replay exactly. A deliberately wrong dependent state is
rejected.

### A2 — Historical role time travel

**Attack.** Authorize an immutable historical event using the packet's current
role table, allowing a later assignment to lend authority backward in time.

**Closure.** Event-role checks resolve the packet snapshot at the event's
historical commit. Later roles do not authorize earlier events. The one legacy
path is explicit and allowlisted rather than ambient.

### A3 — Work-adjudication TOCTOU across the bus lock

**Attack.** Change HEAD, cleanliness, registry, review, submission, latestness,
or role authority after command preflight but before publication.

**Closure.** `lm-work-adjudicate` reacquires and rechecks those identities inside
the command-center bus lock before its atomic write. The regression that changes
HEAD between outer preflight and locked recheck raises before any write.

### A4 — Ambiguous or counterfeit historical packet records

**Attack.** Feed historical authority parsing duplicate JSON keys, a packet body
whose `id` differs from the requested packet, a non-object role table, or a
non-string role/actor binding.

**Closure.** `committed_packet_record` rejects duplicate keys, requires exact
packet identity, requires a role object, and requires string-to-string role
bindings. Direct adversarial fixtures cover every listed malformed form.

### A5 — Borrowing packet-creation authority

**Attack.** Let an ordinary event whose candidate commit lacks a packet borrow
the packet added beside it at the event-introduction commit, or let an
uncommitted ordinary event borrow the prospective current packet.

**Closure.** Introduction/prospective fallback is restricted to the exact
`decision` event with `payload.action == "packet-created"`. Ordinary committed
and prospective non-creation events resolve no authority.

### A6 — Green tests that did not kill the old authority fallbacks

**Attack.** Keep production fixed while mocks accidentally prevent the
forbidden fallback from being reached, so the regression stays green if the
guard is removed.

**Closure.** The authority tests now supply an attacker-useful fallback record,
exercise the prospective path, and cover malformed role maps. The direct
regressions fail if the production restriction is relaxed. This closure changed
tests only, not production.

### A7 — Reviewed candidate from another packet

**Attack.** Keep the live registry row in `LM-CORE-RIG` while making the work
record at the reviewed candidate name another packet. Digest mismatch alone is
not packet authority and is not an adequate semantic rejection.

**Closure.** The reviewed committed work record must independently carry the
referee event's packet ID, otherwise validation emits `reviewed work record
crosses packet authority`.

### A8 — Submission-time work authority from another packet

**Attack.** Bind a nominally same-work submission whose historical work record
belongs to a different packet.

**Closure.** The work record at the submission's own authority commit must match
the submission packet before its role can authorize the submitter. The focused
lifecycle regression requires the explicit cross-packet rejection.

### A9 — Review of a stale same-work submission

**Attack.** Bind a valid older submission even though a newer causal submission
for the same work and packet is already present in the reviewed ancestry.

**Closure.** The reviewer event must bind the latest Git-introduced causal
`submit_living_mind_work` event for that work and packet. A synthetic newer
submission makes the older binding fail.

### A10 — Missing mutation tooth for the reviewed-work guard

**Attack.** Remove only the A7 production guard while leaving the other
cross-packet and digest checks intact. Before the final delta, no regression
proved that this exact semantic guard was indispensable.

**Closure.** The final lifecycle test separately substitutes a cross-packet
record at the reviewed candidate while leaving the submission-time record
lawful, then requires the explicit reviewed-work authority error. In the fresh
in-memory mutation probe, deleting only the two-line A7 guard made that target
test fail at its new assertion; the remaining error list contained only the
digest mismatch. The ugly prototype bit the missing wire exactly where asked.

## Fresh verification evidence

All commands below ran against exact clean candidate `0328f22d...`; no source,
report, event, lifecycle, adjudication, or science write existed during these
checks.

### Mutation probe

The source was loaded and modified in memory only. Exactly one occurrence of
the following guard was removed:

```python
if committed_work.get("packet_id") != event.get("packet"):
    errors.append(f"{label}: reviewed work record crosses packet authority")
```

The target unittest ran once in `66.123s` and produced exactly one failure at
`tests/test_foundationctl.py:1289`, the new reviewed-cross-packet assertion.
There were no unittest errors. This is the required mutant death.

The outer probe script also had a convenience predicate that searched the
abbreviated traceback for the full guard text; Python elided that source line,
so the convenience predicate itself returned nonzero. The authoritative
unittest result was nevertheless unambiguous: `FAILED (failures=1)` at the new
assertion, with only `reviewed work-record digest mismatch` surviving after the
guard deletion.

### Untouched targeted lifecycle test

```text
python3 -m unittest -v \
  tests.test_foundationctl.ProgramValidationTests.\
  test_living_mind_work_lifecycle_accepts_candidate_then_review_commit_only
```

Result: `OK`, one test in `63.473s`. This single focused test affirmatively
asserts all three required rejections:

- reviewed candidate work record crosses packet authority;
- submission-time work record crosses packet authority; and
- review does not bind the latest causal submission.

### Strict registry validation

```text
./foundationctl check --strict
```

Result:

```text
PROGRAM CHECK PASS: 30 claims, 19 packets, 450 events, 18 organs, 255 Lean nodes
```

### Seven-tool MCP surface

The focused MCP unittest passed one test in `0.072s`. A direct server self-check
also exited zero and reported exactly these seven tools:

1. `foundation_status`
2. `experiment_context`
3. `work_claim`
4. `source_read`
5. `source_search`
6. `patch_apply`
7. `work_release`

The same manifest reported `identity_arguments_exposed: false`,
`command_execution_enabled: false`, `scientific_execution_enabled: false`, and
`tools_annotated: true`.

### `lm-run` fail-closed sanity

The actual CLI parser route was invoked with all required arguments. It exited
`2` with exactly:

```text
ERROR: worker command execution is disabled until an OS-confined supervisor is reviewed
```

No command, claim, session, journal, work queue, or scientific action was
created by that rejected invocation.

### Repository integrity

- Candidate HEAD and tree matched the identities above before and after review.
- `git diff --check 8272a9b..0328f22` passed.
- `git diff --quiet 8272a9b..0328f22 -- foundationctl` confirmed no production
  control-plane change in the final delta.
- The worktree remained clean after all read-only checks.
- No full CI or science execution was run.

## Residual boundary and non-claims

This is application-level command-center software, not a hostile same-UID or
operating-system security boundary. The MCP facade cannot revoke ambient file
or shell authority that a launcher still grants. Launcher installation,
read-only trusted copies, private configuration, executable authentication,
tool denial, process confinement, and an independently reviewed OS-confined
runner remain external obligations.

`lm-run` is deliberately disabled. Scientific execution, result adjudication,
evidence admission, claim/rung/capability promotion, and RETENTION remain
unauthorized. Parallax scheduling and the seven MCP tools create no scientific
authority. This PASS concerns only the exact creditless software-review and
work-adjudication seam in the bound candidate.

## Final determination

**PASS.** The exact candidate `0328f22d...` closes every reproduced software
attack within its declared application-level boundary, the final authority
guard is mutation-sensitive, the unmodified required probes reject, strict is
green, the MCP surface remains seven tools, and worker command execution still
fails closed.

The next lawful action is only the separate, packet-assigned adjudicator's
exact consumption of the immutable work-bound PASS event. This referee performs
no adjudication, generated-view render, full CI, or science execution.
