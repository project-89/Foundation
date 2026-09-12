# SH06 full-rig engineering qualification — initial SOFTWARE FATAL

## Verdict and authority

FATAL for the actual failed Candidate. The full-shape fixture did not complete its replay or downstream validation, so neither source qualification nor model provisioning succeeded. The mandatory attack was “a review that finds nothing is a FAILED review”; the concrete defect below is observed, not manufactured. This report does not repair source, rerun tests, or authorize scientific launch.

Reviewer fresh-lm-core-software-referee, LM-CORE-RIG/built_rig_referee, native software_reviewer, session 20260912T234910Z-fresh-lm-core-software-referee-9d4ce58b is distinct from producer codex-retention-builder-v1-4/session 20260912T234329Z-codex-retention-builder-v1-4-10f21f17. Producer was closed and checkout clean before this narrow report/Review lease. Reviewer ran only read-only source, saved-artifact/hash and Git identity inspections; no test, compiler, proof driver, learner trial, scientific seed or model operation.

## Authenticated failed invocation

- Work lmw2-7ce605cc146270ea9ea7d0c50f25a1c4; generation 0; Spec 1392f37365ec2d323f49f64eb004d32f81f500d8d044e1a303d32476071ed060.
- Candidate 5d3325c7549504093be8804619bcdd2c2a65e9d3d4b40c2804309ed05b921bbe; commit abaee04c6c73b88b11bad09edb1ce3230b7c5b3c; tree 7fab795962c5a09e863d36f75cdeb6b0ca305176. Closed producer d60d647f37ba10ef95e09bc1d63991a4083abb2e, tree ee21378b9d856116b98258fd0c91ea6bc88efeb8.
- Independently recomputed canonical WorkSpec/Candidate digests and checked every Candidate content-inventory size/SHA. Its 21 source postimages equal exact donor dfa7d0e7b4b367fe334decfca1a66e62053d207e; remaining path is the failed focused receipt. No runtime_lock.json exists. These source bytes are a failed candidate, not accepted placement.
- Run 20260912T234326Z-0f25a1c4-qualify-sh06-full-rig-an-3a48bd24 failed exit 1 in 102.408610 seconds under its requested 3300-second limit. No lifecycle errors; producer activity/handoff closed. Actual registered/focused/raw argv and normalized environments match; environment digest 42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb. Lean cache not required.
- Operational receipt digest 6f4e1643a055c2adca0692db98b56a5de29478a5cfd6c35f3f2d5fd638c6afb6; raw receipt.json 6299 bytes/file SHA256 616ad8d335a9dbe1b24c350d7644458c78bdd80f31b9541c241e6e6e6ca8455c. Focused receipt 3737 bytes SHA256 5283599bf4786001d66d3c0192c48cc58f0cec8804969b2b5caf9186e2e3efa9.
- Raw stdout is empty; stderr is 2425 bytes SHA256 1dfbfd9565ef8c8b02f25ab451f077e3059e91b7a836117e9917e06791e652db. It records `E.............`, 14 tests in 83.676 seconds, FAILED(errors=1), followed by the propagated QualificationError. Raw files remain under Git-common foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN. No evidence was rewritten or resealed.

## F1 — terminal response grammar mismatch (P1, blocking)

The saved traceback is test_rig.py:243 -> audit_events.py:120 -> validate_results.require, `ValueError: worker response operation`. The validator demands `response['kind'] == operation`. Actual memory_worker.Memory.message accepts request kind `close` at boundary13 and returns kind `closed`, with its terminal snapshot. Both the synthetic fixture backend and real worker use that same method. Lifecycle start/restart are already treated separately; checkpoint correctly returns checkpoint. This is an auditor protocol error, not a learner failure or evidence of bad model behavior.

Static control-flow diagnosis places the first unavoidable mismatch at the first terminal-close replay: ordinary operations return their own kind, whereas close returns closed. The raw error does not print the offending event, so that event placement is code-derived rather than a separately saved event observation.

The traceback occurs after the fixture's complete 4-by-8 lineage-generation loop and assertions of 32256 routing rows and 17280 trajectory rows. This establishes those preceding statements completed in the disjoint engineering fixture, not that its full results passed. Its in-memory corpus was not emitted as a scientific artifact. Replay totals, summarize_validated, baseline/null full-census checks, hostile raw mutations and final artifact-seal checks occur later in the same test and were not completed. The other 13 test methods returned success, including actual current-checkpoint subprocess restart and the focused cleanup/authorization/wire tests. Do not report 14 passing tests or a passing full rig.

The top-level command calls provision only after q.qualify returns. QualificationError prevented that call. Independently inspected exclusive Git-common destination foundation-coordination-v1/research-runtime-v1/toolchains/sh06-frozen-transformer-v1 and runtime_lock.json are both absent. No real model import/load/inference or scientific evaluation-domain seeds are evidenced; the test source explicitly uses SH06_ENGINEERING_V1|test-rig-v1 and a synthetic relay. Existing shared environments were not provisioned by this failed run.

## Bounded correction recommendation, not execution authority

Recommend exactly the terminal discriminator correction:

`require(response['kind'] == ('closed' if operation == 'close' else operation), 'worker response operation')`

Keep the request field grammar, fixed SEQUENCE, boundary13 requirement, exact terminal snapshot, segment closure, all tests and all other source semantics unchanged. Do not relax the condition to accept arbitrary kinds or drop the terminal record. The unchanged full test exercises the corrected close path over all 256 learner lineages; it must actually finish its remaining validation before provisioning is eligible.

One explicitly authorized prospective corrected qualification plus the still-unattempted exclusive provisioning can fit the original series contract, provided the coordinator freezes exact corrected postimages and enforces the original absolute ceiling **2026-09-13T00:38:26Z**, measured from 2026-09-12T23:43:26Z. Registration/review time does not restart that clock. Set the next native timeout to no more than the remaining interval; fail closed if it is exhausted. Retain the original 900-second fixture/replay, 1800-second provisioning and child/resource ceilings where they fit the remaining outer bound. A fresh Work ID must not create a fresh 3300-second budget. No auto-retry, shorter corpus, omitted test, model/prompt/seed/threshold change or reuse of a future partial provisioning directory is licensed. Preserve this failed Candidate and FATAL; a distinct Decision must handle its disposition. This recommendation is not a PASS for unexecuted corrected bytes.

## Additional static attack and remaining limits

Inspected the remaining experiment/backend/runner, exact inputs and metrics, full replay/row validator, process harness, artifact sealing, executor gate, runtime locator/provisioner and worker source. No second comparably concrete blocker was found for this unchanged engineering test plus first provisioning sequence. This is not a guarantee that downstream unexecuted checks will pass. In particular:

- Seed purposes/ordinals, surrogate map, reached-history sampling, rational 1/128 predicates, zero-tolerance retention and separate proposal/guard/state-change counters are now explicit. Replay sums pre/postrestart segments. Earlier preflight omissions are addressed in source, not yet established by this failed full test.
- Real backend uses separate learner/model processes and actual sequential model calls; synthetic relay exists only in tests. Production binding is deliberately absent, so scientific execution remains inert pending exact dependency/contract/preregistration/software gates and the distinct executor. The helper authorization test is not an actual scientific readiness invocation.
- Transformer copying is required for every available-memory prompt; treatment/bypass equality is expected relay behavior, not transformer reasoning or advantage. Lookup/recurrent remain separate strong controls. Finite engineering scores cannot select any scientific configuration.
- The trajectory actuator is explicitly a software set-and-hold binary convention, not SH03's half-contraction servo or continuous/hardware conformance. Its successful future test cannot silently promote the SH03 physical-reference claim.
- RSS/disk limits are sampled cooperative checks, not instantaneous hostile-OS guarantees. Provisioning and full venv/model inventory remain unexecuted; pinned base interpreter/standard library and external files require actual verification after a successful authorized provisioning. No hermetic-runtime or host security proof is claimed.

Final disposition: failed engineering source candidate, F1 blocking. Preserve the 13 passing methods and completed fixture-generation prefix without converting them into full validation, source acceptance, model readiness, scientific execution or SH06 closure. Only this report, native Review and committed reviewer handoff are written here; no main movement.
