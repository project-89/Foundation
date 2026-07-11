# Control-plane referee: committed-report receipt hardening

**Date:** 2026-07-11  
**Role:** fresh built-rig/software referee  
**Actor:** `fresh-control-plane-referee`  
**Session:** `20260711T154751Z-fresh-control-plane-referee-111cc098`  
**Core patch reviewed:** `836d40eadd6fdb8b1c24d96d384cadc8dc313e2a`  
**Exact handoff reviewed:** `8ce5e0360757c98fc86939ea5330fdd64ef1be45`  
**Verdict:** **FATAL**

## Scope and positive findings

The review covered the four changed files in the core patch (`foundationctl`,
`tests/test_foundationctl_integration.py`, `AGENT.md`, and `program/README.md`) and the exact handoff event.
No builder-owned file was changed.

The command path is materially improved:

1. `record-referee` calls `require_worktree_matches_commit` against current `HEAD`, so ordinary untracked
   reports and dirty report bytes are refused.
2. A normally-created receipt binds `payload.reviewed_commit == event.commit == HEAD`, and its report SHA
   matches the committed report in the tested sequential workflow.
3. The report exception was removed from both the record-time and transition-time drift filters. A fresh
   clone probe started the referee session before creating the report, committed the report during that
   lease, successfully recorded it, then changed only the report mode; `transition` refused with
   `candidate changed after referee evidence was recorded` and named the report path.
4. Existing session-owned event exemptions still allow the intended record-then-transition transaction
   while the candidate `HEAD` remains unchanged.

These positives do not close the durable integrity property because the strict validator accepts a receipt
that never passed the command path.

## FATAL F1 — strict validation accepts a forged PASS receipt over an untracked report

`validate_program` checks for a referee event that:

- `payload.reviewed_commit == event.commit`;
- the named commit exists;
- the current worktree file hashes to `payload.sha256`; and
- the event JSON is internally content-addressed.

It does **not** require the report to be a blob in `payload.reviewed_commit`, nor require that committed
blob's SHA-256 to equal the receipt SHA. Consequently, a hand-authored event can bypass the new
`record-referee` check and still pass the repository's machine gate.

### Reproducer and observed result

In a clean temporary clone at exact handoff `8ce5e03`, I created:

1. an **untracked** report
   `docs/referee_transcripts/CONTROL_PLANE_FORGED_UNTRACKED_REPORT.md`;
2. a referee JSON event with the assigned actor/role, an arbitrary string-valued session id,
   `reviewed_commit == event.commit == HEAD`, the untracked report's SHA-256, and a correctly recomputed
   event content hash/id;
3. no commit containing either report or event.

Then:

```text
$ ./foundationctl check --strict
PROGRAM CHECK PASS: 26 claims, 9 packets, 58 events, 18 organs, 180 Lean nodes
```

Exit status was `0`. This is a reachable fail-open receipt: latest-review selection and later lifecycle
logic consume durable event JSON, not proof that `record-referee` was the process that created it. The
patch therefore does not yet establish its stated invariant, "referee reports are committed evidence."

### Required repair

For every enforced referee event, strict validation must compute
`committed_blob_metadata(payload.reviewed_commit, payload.report)` and reject when:

- the report is absent or not a blob in that commit; or
- the committed blob SHA-256 differs from `payload.sha256`.

`cmd_referee` should also obtain the receipt SHA from that committed-blob metadata rather than re-hashing
the worktree later. The current sequence validates worktree bytes before acquiring the bus lock, then calls
`sha256_file(path)` after authorization and the dirty-path check. An external filesystem write in that
interval can therefore make the emitted SHA refer to bytes other than the already-checked commit. Using
the committed blob as the receipt source removes that TOCTOU class; the worktree equality check remains a
useful refusal gate.

Required regressions:

1. a hand-authored, internally valid referee event over an untracked report makes `check --strict` fail;
2. the same forged event over dirty bytes that differ from its reviewed commit fails;
3. a legitimate event whose SHA equals the report blob in `reviewed_commit` passes;
4. the real workflow—session start, report creation, report commit, `record-referee`, transition before
   event commit—continues to pass; and
5. post-receipt report content **and mode** drift block transition.

## Nonfatal findings carried with the FATAL

### N1 — the full integration module is not green (pre-existing fixture debt)

The focused receipt test and the candidate/transaction fail-closed test pass. The full integration module
currently reports two failures out of four tests:

- `test_second_round_bypasses_fail_closed` mutates the FND packet's artifacts to an invalid modern state;
- `test_adversarial_session_lifecycle_freeze_and_import_guards` rewrites current role assignments while
  already-durable events still name the prior assigned actors.

Both failures were reproduced at pre-patch baseline `2de2d2a`; neither is introduced by `836d40e`. They
remain test debt and must not be presented as a green full suite.

### N2 — stale diagnostic wording

After removing the report exemption, `record-referee` still says `uncommitted paths outside the report`.
The report is now included in that set. This is not an integrity hole, but the error should say
`uncommitted non-event paths` or simply `uncommitted paths`.

## Validation record

- `python3 -m unittest -v ...test_referee_report_must_be_exactly_committed_at_head` — **PASS**.
- `python3 -m unittest -v ...test_third_round_candidate_and_transaction_edges_fail_closed` — **PASS**.
- `python3 -m unittest -v tests.test_foundationctl_integration` — **FAIL, 2/4**, both failures reproduced
  on pre-patch `2de2d2a` as described above.
- `python3 -m py_compile foundationctl tests/test_foundationctl_integration.py` — **PASS**.
- `./foundationctl check --strict` on the untouched candidate — **PASS** (`26 claims, 9 packets, 57
  events, 18 organs, 180 Lean nodes`).
- Fresh-clone legitimate committed-report/mode-drift workflow probe — **PASS** (receipt accepted; report
  mode drift rejected by transition).
- Fresh-clone forged untracked-report referee event — **FATAL REPRODUCED** (`check --strict` exit `0`).

## Adjudication

**FATAL.** Do not integrate or promote this hardening patch as closing report identity. The normal CLI path
is better, but the durable machine validator still accepts the exact class of uncommitted referee evidence
the patch claims to outlaw. Repair F1 and re-referee a new exact commit. No lifecycle transition is
authorized by this review.
