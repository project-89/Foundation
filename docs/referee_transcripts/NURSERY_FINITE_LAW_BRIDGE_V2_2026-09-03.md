# Nursery finite-law bridge V2 — source-adoption refusal

Archive date: 2026-09-04 UTC; attempted gate began 2026-09-03 UTC.
Packet: `LM-CORE-RIG`. Referee: `fresh-lm-core-contract-referee`, a separate
agent context from the author. Review kind: design. Verdict: **FATAL**.
This is an evidence archive, not a new source review or Foundation Decision.

## Exact attempted candidate and outcome

- Candidate C: `9cdc3e689ca4db564977983345015433fd361bb3`.
- Tree: `2f86fe79236bdc6f1c9a17b4bedbce2e773c6753`.
- Expected main: `478efcfebb39fc03faae171d8f2c07e5f0e87f9b`.
- Review ID: `nursery-finite-law-bridge-9cdc3e68-20260903-v2`.
- Gate interval: `2026-09-03T23:46:54.345059+00:00` through
  `2026-09-04T00:01:18.779983+00:00`.

The single positive invocation ended with exit **143**. Both hostile suites
had zero invocations and were `not_run_after_first_red`. The completed
controller attestation is RED, `cutover_eligible` is false, and the consumed
fuse has `retry_authorized: false`. Main was confirmed clean and unchanged
by the owner after exit. No adoption, cutover, qualification, retry, nursery
run, or scientific credit occurred.

The owner deliberately sent SIGTERM to owned measurement wrapper PID 41060
after observing a real test error, to stop the remaining expensive batch.
The wrapper receipt records signal 15, one targeted SIGTERM forward, and
wrapper re-signalling with 15. The controller subsequently settled normally
and wrote its immutable RED attestation. The reviewer confirmed both the
wrapper and controller PID 30769 absent before opening this archive session.

This was an **interrupted, partial test batch**, not a naturally completed
full-batch failure. No final exception traceback was emitted. Neither the
exit status nor the partial counts may be presented as a completed suite.

## Authenticated evidence

Control root:
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation/.git/foundation-review-control-v1`.
Run root:
`/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-review-nursery-finite-law-bridge-9cdc3e68-20260903-v2.j_5k_e43`.

| Record | SHA-256 |
| --- | --- |
| Control `attestations/nursery-finite-law-bridge-9cdc3e68-20260903-v2.json` | `d7223d3acd6880c9d217253370a6dec7523d6260a3c36a72357cb4cfa88ae9ad` |
| Run `logs/suite-positive.log` (82,794 bytes) | `3395c67122c763448024a8fa36017fdc4977e9a2cd7f80f550aa5a8b2422d931` |
| Exact C readiness receipt | `dd6dd348d75ca65bbc82f29a68f49f569d522c43ac3024268e9ce35ddb7141e6` |
| Run `telemetry-vault/gate-007-foundation-tests-1788479643806304000-41060.events.ndjson` (15,550,082 bytes) | `edba4697b5bd1740bd950be5939531bd147969806039b9a5856cfce2bd908550` |
| Matching telemetry wrapper `.json` (29,714 bytes) | `6c940d94d6f90918157cf39b706300b595f0d534778ca8eb4636e9ba62c33d78` |

The reviewer independently checked the attestation and referenced positive-log
hash/length, the bound readiness hash, matching by-review/by-candidate fuse
copies, and telemetry transcript hash/length against the wrapper receipt.
Telemetry is auxiliary diagnostic evidence, not a replacement for the gate
attestation or a scientific result. Its per-test accounting explicitly says
`accounting_complete: false`.

The positive log reports a successful Lean build (8,705 jobs) and successful
536-node axiom/allowlist/rung audit before the test batch. These successes
do not qualify the full candidate. Later positive stages were not reached;
neither hostile suite ran.

## Concrete error and cancellation limit

The telemetry contains 61 `test_finished` events: 60 `success` and one `error`.
The error is attributed to:

```text
test_foundationctl.FormalFrontierStatusV2Tests.test_formal_projection_is_identical_across_pinned_generated_only_descendants
```

The positive log shows the corresponding `E` marker and later
`Terminated: 15`; it contains no final exception traceback. The observed
error and interrupted certification are sufficient for source-adoption
refusal. They are not a nursery numerical result or scientific refutation.

### Static inference, not observed exception text

At `tests/test_foundationctl.py:9497`, the test builds a current validated
context, then substitutes historical validation heads
`2acbfb6ed14948de9670cae06eb9696210062ed1` and
`4448ea2a6e243a6a20df29faeb1475b03301a8eb`.
The packet-authority construction in `foundationctl` around lines 8311–8323
takes packet paths from that context, obtains historical committed blobs,
and directly indexes the blob map. `committed_tree_blob_inventory` at line
1516 returns entries only for paths present in the selected tree.

Read-only Git inspection confirms that
`program/packets/OPS-DETACHED-FIXTURE-REPAIR.json` is absent from both pinned
historical commits but present at C as blob
`6e801de6b1376c88e0ff9e7ccf00713a8bd156ff`. This current/historical mismatch
statically predicts a missing-key error in that fixture. A specific
`KeyError` is therefore a plausible diagnosis, **not a captured traceback or
independently reproduced exception**. No test or generator was rerun to
confirm it, and no repair is authorized by this report.

## Preserved prior findings and entry-only custody

- The [V1 refusal](NURSERY_FINITE_LAW_BRIDGE_V1_2026-09-03.md), old RED fuse,
  attestation and log remain intact. V1 failed at detached branch renaming;
  V2 has a different observed test error and an explicit cancellation limit.
- The initial nursery software output-confinement FATAL and its one corrected
  focused PASS remain preserved in the experiment's existing review reports.
  The original development census belongs to source `de62263a`, not the
  corrected complete harness or this integration candidate.
- The [detached fixture software PASS](DETACHED_FIXTURE_REPAIR_2026-09-03.md)
  remains narrowly valid for source `02b13ec76e59defc138997ef04401afb9315175a`
  and test blob `ebe8ca080b574d9448b4570c1374d61bd8d36ae1`. Its four Git
  adversaries, original-assertion AST preservation, initial dirty-overlay
  refusal, and owner-supplied clean lifecycle PASS are not rewritten by V2.
- The pre-gate custody PASS admitted exactly one new attempt. It verified
  clean genuinely detached C, all seven readiness log bindings, 115 unique
  scopes confining 40 changed paths, preserved report ancestry, unchanged
  eight-file nursery bundle
  `93266b78d21283c22d6bedd59977cab484b409c393412e90dd0ca9403c656d8c`, and
  ten unchanged Lean pins. Projection changes were commit/packet custody and
  repair/event inventory, not claim or architecture credit. Preparation
  closure `bb598dda` was deliberately outside C. That entry PASS was never
  adoption and does not override the completed RED attempt.

## Archive boundary and disposition

Branch: `codex/nursery-finite-law-bridge-review-v2-archive-20260904`.
C is the attempted candidate. This report is introduced in a later
report-only commit; the following canonical design/FATAL referee event binds
that exact clean committed report HEAD. The report/event/handoff descendants
are not C and were not certified by its gate. A non-rendering handoff closes
the report-only lease.

Only this reserved report and canonical referee/handoff events are changed.
Existing reports, source, tests, packets, generated projections, main, and
gate records are untouched by the reviewer. No tests, readiness, generators,
census, Lean, CI, or gate were rerun during this archive.

Final disposition: **FATAL — no source adoption, qualification, retry, or
credit**. Any investigation or repair of the historical-projection fixture
requires separate authority; the failed V2 candidate and consumed fuse remain
immutable. Agreement of the two nursery implementations still is not formal
refinement, a scheduler/rate guarantee, or autonomous learning.
