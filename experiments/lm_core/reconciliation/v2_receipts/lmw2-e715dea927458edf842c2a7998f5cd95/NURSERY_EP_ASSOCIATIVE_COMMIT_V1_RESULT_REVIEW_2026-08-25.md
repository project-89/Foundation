# Nursery EP Associative Commit V1 — Independent Result Review

Verdict: **PASS** for the exact preregistered rung-0 claim.

Reviewer: `fresh-lm-core-contract-referee`, role `result_reviewer`, session
`20260825T091321Z-fresh-lm-core-contract-referee-41192e79`.

Target RunReceipt:
`8fe6631b12c02c4454b42c439852cc5381265312ef4aa03e62caea0bc5578298`.
The target is the sole governed scientific execution for Work
`lmw2-e715dea927458edf842c2a7998f5cd95`; its executor is the distinct actor
`foundation-ci` in session
`20260825T090519Z-foundation-ci-07090621`.

## Result

The frozen four-seed experiment passed every preregistered endpoint:

- new-association pooled fidelity: `1.0` (threshold `>= 0.75`);
- final retained pooled fidelity: `1.0` (threshold `>= 0.75`);
- maximum prior-association fidelity drop: `0.0` (threshold `<= 0.20`);
- no-write pooled fidelity: `0.24166666666666667` (threshold `<= 0.35`);
- abort checkpoint byte identity: true;
- restart answer byte identity: true;
- query read-only: true;
- single consequence owner: true;
- outside-scope matrix byte identity: true;
- simultaneous slot covariance byte identity: true;
- one-sided or unpermuted equivalence: false.

The terminal `result.json` declares `scientific_execution_complete` and
`summary.passed=true`. The output manifest covers 34 files and 722,955 bytes.
The scientific command exited zero in 54.719485 seconds, with empty stderr,
no lifecycle errors, exact executor/provider/model custody, and execution mode
`scientific_execution`.

## Adversarial checks

The review attempted to falsify the result through the registered no-write,
abort, restart, query-mutation, double-owner, outside-scope mutation,
one-sided update, unpermuted update, and simultaneous-covariance controls. All
controls behaved in the preregistered direction. The four seed-local journals
and terminal heads are present; the aggregate result and compact manifest are
internally consistent. No rerun, seed reuse, statistical recomputation, or
qualification-test invocation was performed by this reviewer.

The ordinary result publisher committed the compact evidence corpus and an
immutable RunReceipt. Foundation independently projects that receipt to
`receipt_submitted` with the expected `missing_review:result` blocker. The
publisher wrapper then raised because it incorrectly demanded an empty blocker
list at that stage, leaving publication journals at 00/10/15 rather than
20/30. This is an operational wrapper defect, not a defect in the RunReceipt,
corpus, or scientific result. The incident is preserved and receives no
scientific credit.

## Scope and limits

This PASS supports only the frozen claim that, in this toy Nursery EP protocol,
a simultaneous associative commit can install the new association while
retaining the preregistered prior associations under the tested controls. It
does not establish general continual learning, universal non-interference,
biological plausibility, safety, production readiness, architecture-level
capability, or any broader Living Mind claim. The result is a compact,
claim-bearing proof-of-behaviour, not a crown for the whole machine.
