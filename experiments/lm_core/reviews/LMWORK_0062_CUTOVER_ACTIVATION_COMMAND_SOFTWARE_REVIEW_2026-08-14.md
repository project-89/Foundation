# LMWORK-0062 cutover activation command software review

Date: 2026-08-14  
Packet: `LM-CORE-RIG`  
Referee: `fresh-lm-core-software-referee`  
Role: `built_rig_referee`  
Credit: false  
Verdict: **PASS**

## Reviewed boundary

I reviewed only the bounded `lm-work-cutover-activate` addition at worker
terminal tip `189fae53101e3991b1d49adec4857dff1f57f58a`, tree
`7a7c5d3f0f76c6f7e91439025ac39724329423b8`. The source/test commit is
`b4e884a37d26f6647df4f1da8588dc943f58809f`; its parent is the clean inactive
convergence tip `5d08069f9e755836d7a9a0f8127168c01b30fdbd`.

The range changes only `foundationctl`,
`experiments/lm_core/tests/test_work_objects.py`, and the worker's terminal
handoff event. Canonical `main` remained exactly `5d08069f...`; activation was
absent; custody was empty before this referee session. There are no changes to
schemas, object types, `work_objects.py`, `work_slots.py`, the work registry,
generated views, or `mcp_server.py`.

## Findings

No P0 or material punch remains.

- Preconditions fail closed unless the caller holds a fresh `LM-CORE-RIG`
  integrator write session covering only the certificate and event authority,
  that session is based at a clean HEAD identical to canonical `main`, it is
  the sole active session, and claims, reservations, v2 activity, running
  journals, prior activation, and all historical activation introductions are
  absent.
- The command hard-binds the exact latest software PASS
  `20260814T182854Z-LM-CORE-RIG-referee-9965e10386c9` and exact latest PASS
  adjudication
  `20260814T183325Z-LM-CORE-RIG-decision-7f1f37df329e`, follows the review's
  content-bound submission, verifies complete/PASS and creditless payloads,
  and requires three distinct lifecycle actors and sessions.
- Every authority input is read from the pre-activation parent blob and is
  checked against the regular, unaliased, single-link worktree file. The
  certificate derives the grandfather snapshot and all five roots through the
  existing reviewed `work_objects.py` authority. It binds the parent commit and
  tree and deliberately contains no self-commit.
- The certificate and legacy audit echo are staged as one absent-only group.
  No-replace links, rollback, fsync, the operation journal, a closed recovery
  plan, and request-bound idempotency prevent overwrite or silent half-success.
  A residue requires explicit reconciliation rather than an automatic retry.
- The audit event is simultaneous with the certificate and binds its bytes,
  object digest, parent, blobs, roots, and exact submission/review/adjudication
  IDs and content hashes. Discovery remains certificate-only and credit remains
  false. Caller input supplies no actor, role, lifecycle identity, path, root,
  or certificate content.
- `activation_replay` is a deterministic parent-derived compatibility
  equivalence receipt. Its command ID explicitly names activation preflight;
  it is not represented as terminal CI. Both the response and audit event set
  `terminal_replay_required=true`, preserving the exactly-once post-activation
  forensic replay obligation.

A read-only probe against the real reviewed tip recovered 15 bound authority
blobs, 20 grandfather rows, all five deterministic roots, the exact three
lifecycle events, and three distinct actors/sessions. It wrote no certificate.

## Growth and retained-test ledger

The production diff is additive and isolated to the previously missing bounded
activation command and its local atomic-publication helper/router surface. Its
growth exceeds the ordinary 200-line ceiling, but is the explicit
`lm-work-cutover-activate` exception authorized by the coordinator handoff; it
does not widen architecture or add a second authority mechanism.

Exactly one new test method is retained:

| Test | Invariant | Reason |
|---|---|---|
| `test_i6_cutover_command_constructs_one_transaction_and_fails_closed` | I6 | Proves one certificate/event transaction, parent/root binding, terminal replay obligation, target-tamper refusal, lifecycle refusal, and no residue on a pre-publication failure. |

The nearby grandfather assertion was updated to reflect that LMWORK-0062 is
typed complete/PASS at the frozen activation parent. No unrelated mechanism or
test was added.

## Bounded verification

- Python compilation: PASS for `foundationctl`, `work_objects.py`,
  `work_slots.py`, and both focused test modules.
- Focused work-object tests: PASS, 29/29 in 2.260 seconds.
- Focused scheduler tests: PASS, 18/18 in 0.062 seconds.
- Inactive-convergence range and worktree `git diff --check`: PASS.
- Strict validation: PASS — 30 claims, 19 packets, 1,067 events, 18 organs,
  320 Lean nodes.
- Real lifecycle/blob/root preflight: PASS, read-only.
- Activation remained absent throughout review. No command approached 20
  minutes.

I did not invoke activation, settle projections, render generated views, run a
full Foundation suite, build Lean, run GenViews, or run any member of the
terminal forensic replay (`ci/check.sh`, `negative_test.sh`, or
`rung_negative_test.sh`).
