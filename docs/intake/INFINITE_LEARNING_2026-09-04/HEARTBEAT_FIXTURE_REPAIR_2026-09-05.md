# IL-01 placement heartbeat fixture repair — owner record

2026-09-05 UTC. User-authorized, test-only repair; not proof authoring,
engineering-aperture execution, scientific acceptance or main cutover.

## Preserved failed release

- Candidate: `d83cff381bec67ef9fc5977032e7f04b7b93036d`.
- Tree: `9850a62ff9c20e6b35838a5a5a8ad4dbe23c1552`.
- Review ID: `il01-frozen-preparation-placement-20260905-v1`.
- Positive invocation: one, exit 1, 2,818.512392 seconds.
- Positive log: 123,782 bytes, SHA-256
  `ef399bc3978ff037e4ef80550d881aa710000486f1165100ff777cda612e8bbd`.
- Both hostile suites: unrun after first red. Cutover ineligible.
- Compiler and declaration/axiom analysis passed. Foundation completed 219
  tests: 218 successes and one skip. Living Mind completed 715 tests: 714
  successes and one failure. Its nested publisher suite passed all 38 tests.

The failed assertion at `test_control_plane_measurement.py:585` expected at
least two heartbeat emissions and observed one. The preceding stdout equality
and heartbeat-stripped stderr equality passed. Later overhead, stream byte/hash
and instrumentation-validity assertions were not reached.

The test used a 160 ms child sleep and a 50 ms heartbeat interval. The observer
resets its quiet deadline on child output, synchronously samples process RSS,
then polls child exit before emitting a heartbeat. That ordering supplies no
scheduling-independent guarantee of two emissions during the fixed sleep.
The exact host delay is not recorded; this is not a claim that a production
observer defect or particular environmental fault has been established.

All failed logs, fuses, attestations, candidates and prior reports remain
immutable. Simulated MAIN CUTOVER output inside the regression suite is not
canonical-main movement. Main remains `a9be0b619ee46ae2572164fbdc09bfc6dee1f81a`.

## Prospective repair and validation boundary

Replace only this test's fixed sleep with a bounded parent/child handshake:
the fixture child writes the same binary stdout/stderr and waits; the harness
drains both descriptors, observes two complete heartbeat frames, then releases
the child. Bound total waiting and captured output, and kill/reap the isolated
fixture process group on failure. Preserve all existing fidelity, overhead,
byte-count/hash, heartbeat-count and instrumentation-validity assertions.
Neither a longer arbitrary sleep nor a reduced heartbeat assertion is the fix.

The owner will run the focused control-plane measurement test module once after
implementation. An independent referee will attack the exact change, including
a missing-heartbeat/cleanup control, and may run its own focused verification.
Those focused results cannot replace the later single-use three-suite release.
Actual results and exact repair hashes will be appended before owner handoff.

The only executable source admission is
`experiments/lm_core/tests/test_control_plane_measurement.py`. The packet adds
that path and the exact new referee report path; existing roles, history,
stage, claims and success criteria are unchanged. No extra receipt-only Work,
v2 Review/Decision, lifecycle transition or scientific gate is introduced.

The production observer, publisher, release controller, all inherited
Foundation sources, and all frozen IL-01 preparation files remain read-only.
The Foundation subtree stays `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`;
LM-CORE-RIG stays at preimage SHA-256
`cf0a0f12c8d34ff493b536136d2d7130a8854d98bd84033a21f8169037b0400e`.
The future Lean owner, real attempt directory, start anchor and runner lock
remain absent. The IL-01 proof budget has not started.

## Implemented repair and focused owner result

The binary fixture now blocks on one stdin acknowledgement instead of sleeping.
Its harness uses a selector to drain stdout and stderr independently and sends
the acknowledgement only after matching two complete heartbeat frames. It then
drains to EOF and reaps the observer. A 10-second monotonic waiting guard and
1 MiB aggregate capture cap fail explicitly; failure kills the fixture's own
new process group and reaps its parent with a bounded wait. A zero-exit assertion
was added; every original assertion remains unchanged.

The test file's SHA-256 is
`e635c5c0b3735cb259c7b2ff5c02fe45c4dcae09cbd4d9d8f663916351162d2f`.
Only the selector import and the one binary/heartbeat fixture changed. Production
observer code and the entire frozen IL-01 preparation are byte-identical to the
failed candidate. No scientific instrument was repaired or requalified here.

The owner ran the focused module once using the existing certificate runtime
(`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python`):

```text
python -B -m unittest experiments.lm_core.tests.test_control_plane_measurement
Ran 37 tests in 37.003s
OK
```

`git diff --check` passed. This focused result does not certify the complete
release. Fresh independent attack/review, generated-view settlement, exact
owner readiness and a new fused release remain required. The failed v1 release
is not rerun or relabelled.
