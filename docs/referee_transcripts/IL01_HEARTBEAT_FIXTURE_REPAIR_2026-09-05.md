# IL-01 heartbeat fixture repair — independent integration review

2026-09-05 UTC. **PASS, limited to the test-only synchronization repair and
continued inert placement of the frozen IL-01 preparation.**

The instruction **“a review that finds nothing is a FAILED review”** governed
this fresh, FATAL-capable inspection. The findings below attack concrete failure
modes and preserve an actual hostile-control harness failure. No implementation
defect is invented to satisfy a quota. The referee did not author the repair,
used no subagents, and changed no executable source.

## Exact inspected object and custody

- Candidate: `91b515a4eb78eb530f0ac321ab4174510fbe5127`.
- Tree: `8e4f7fe043a6258696d99f0e974a736a3c820b73`.
- Comparison base / failed release: `d83cff381bec67ef9fc5977032e7f04b7b93036d`.
- Expected canonical main: `a9be0b619ee46ae2572164fbdc09bfc6dee1f81a`.
- Packet: `OPS-PHASE51-FINAL-INTEGRATION`, still `proposed`.
- Referee: `fresh-phase51-final-integration-referee`; owner:
  `phase51-final-integration-owner`.
- Native session:
  `20260905T051546Z-fresh-phase51-final-integration-referee-e017abe5`.

The candidate was clean at inspection and during the focused checks. The
referee read `AGENT.md`, `LIVING_MIND.md`, `program/README.md`,
`docs/REVIEW_GATE_PROTOCOL.md`, and `docs/HANDOFF_JUDGMENT_2026-07-06.md`, then
the exact owner record
`docs/intake/INFINITE_LEARNING_2026-09-04/HEARTBEAT_FIXTURE_REPAIR_2026-09-05.md`
and immutable
`docs/referee_transcripts/IL01_FROZEN_PREPARATION_INTEGRATION_2026-09-05.md`.
Native status and sessions were inspected before obtaining the narrow lease.

This is not a re-review of the frozen IL-01 contract or instruments. Their
initial FATAL findings and consumed corrected static recheck remain inherited
history. This report is not a native engineering Review/Decision, proof review,
scientific execution, release attestation, source-aperture grant or credit.

## Findings and controls

**F1 — The old elapsed-time assumption was not a synchronization guarantee.**
The failed release's positive log is 123,782 bytes with SHA-256
`ef399bc3978ff037e4ef80550d881aa710000486f1165100ff777cda612e8bbd`.
Its exact local attestation records one positive invocation, exit 1 after
2,818.512392 seconds, and zero invocations of both hostile suites. The log
records the failure at old line 585: one heartbeat was less than the required
two. The earlier raw stdout and stripped-stderr equalities passed; subsequent
overhead, stream count/hash and instrumentation-validity assertions were not
reached. The nested publisher module's 38 tests passed. This is a failed
release, not a green gate with a harmless footnote.

Inspection of the unchanged observer confirms that child output resets its
quiet deadline, RSS sampling is synchronous, and child exit is polled before
heartbeat emission. A 160 ms child sleep therefore did not guarantee two
50 ms emissions under scheduling and sampling delays. The log does not
identify the particular host delay, and no production observer defect is
established by this repair.

The new child writes the same binary payloads and blocks on one stdin byte.
The parent drains independent, nonblocking raw streams with a selector and
acknowledges only after two complete frames match the existing frame regex.
It drains to EOF, checks receipt cardinality and exit status, and retains every
original assertion. AST comparison found all eight original assertion call
sites intact and all executable AST outside this method and the added
`selectors` import unchanged. The 10-second monotonic loop guard and 1 MiB
aggregate capture guard are explicit failure paths, not alternate successes.
Cleanup sends SIGKILL to the newly created process group and waits at most
five seconds for the wrapper; this is not an instantaneous process-group
disappearance guarantee or a hard real-time host guarantee.

**F2 — Withholding heartbeats reaches an explicit failure; instantaneous
descendant disappearance was too strong an assumption in the attack harness.**
One process-local control patched only `gate_argv` to use a 30-second heartbeat
interval, leaving the exact fixture's 10-second guard and production observer
untouched. It invoked the fixture once. The timeout assertion was caught; the
control's already-passed checks established elapsed time within `[9.5, 16)`
seconds, one started wrapper, `start_new_session=True`, wrapper PID equal to
PGID `53450`, return code `-9`, and `waitpid` raising `ChildProcessError`, which
confirms that the wrapper had been reaped.

The first post-return `ps` snapshot still contained `53581 53450 U`. The
control's immediate no-survivor assertion therefore failed and its process
exited 1. Its later group-absence and saved-frame assertions and final summary
print were not reached; no exact elapsed value was emitted. This control is
not reported as an all-green command. The fixture itself failed before its
post-loop receipt and fidelity assertions.

The next read-only `ps` diagnostic for both PIDs returned no rows. A further
read-only census at `2026-09-05T05:14:30.858192+00:00` found no group members;
individual PID probes and `killpg(53450, 0)` all raised `ProcessLookupError`.
No second signal was sent and the control was not repeated. These observations
are consistent with asynchronous completion of SIGKILL, not a sustained leak.
The original snapshot has no saved timestamp, so the disappearance interval
cannot be reconstructed more precisely. The supported result is bounded
explicit failure, reaped wrapper, and subsequent confirmed absence of the
created process group. It does not claim every descendant was gone at the
instant the wrapper was reaped.

The local control remains at
`/private/tmp/il01-heartbeat-referee.Ci2wy6/missing_heartbeat_control.py`, SHA-256
`14c392998865e7321999197a0872a4f5876a4fefa5eda337f280b7c293b12a34`.
It is a disposable diagnostic, not a new program instrument or authority record.

**F3 — Seeing two heartbeats cannot conceal corrupted payload bytes.**
One additional bounded process-local control injected one `!` byte into the
fixture child's stdout through its command argument. It left the observer and
test file unchanged. In 1.6401904998347163 seconds the fixture observed two
complete frames, its receipt recorded two heartbeats, it released the child,
drained output, and obtained exit status zero. The unchanged stdout equality
at current line 651 then failed: actual 265 bytes versus expected 264, exactly
the expected payload plus the injected byte. Assertions after that equality
were not reached. The control's independent cleanup checks passed: wrapper
PID/PGID `55754` reaped, no group members, and `killpg(..., 0)` reported absent.
The control command exited zero because this exact fidelity failure was its
expected outcome. The local script is
`/private/tmp/il01-heartbeat-referee.Ci2wy6/corrupt_stdout_control.py`, SHA-256
`956b0bc963fe64cea57bb8a6185a22eeba8897c30e0a197c19ec7f7eac5fb068`.
No output-cap mutation or arbitrary repeated test was run.

The referee independently invoked the focused module once with the existing
certificate Python:

```text
/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python -B -m unittest experiments.lm_core.tests.test_control_plane_measurement
Ran 37 tests in 37.910s
OK
```

The owner record's separate 37-test/37.003-second pass is inherited owner
evidence. It is not the referee result above. The repaired file is 91,155 bytes,
Git blob `c72414ad85ea52c8f8dd1cb33ec64119d3358e35`, SHA-256
`e635c5c0b3735cb259c7b2ff5c02fe45c4dcae09cbd4d9d8f663916351162d2f`.

**F4 — Test repair must not smuggle a proof, authority change, or rewritten
failure into the integration.**
The complete base-to-candidate census is nine paths: the owner record, one
test, the operations packet, two new native author/integrator handoffs, formal
map JSON, and three changed generated views. No inherited event or report is
modified, deleted or renamed. The packet changes only `next_action` and adds
the exact test and reserved report to `write_scope`; roles, stage, history,
claims and success criteria remain unchanged.

The Foundation tree remains `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`; the
frozen preparation tree remains `b064de26c3f5cdcf1e00e1e4234b677003d9a8fe`.
`LM-CORE-RIG` is still blob `dc3275cedbf62e100067fdcb5e4eb13281e9cb4a`,
SHA-256 `cf0a0f12c8d34ff493b536136d2d7130a8854d98bd84033a21f8169037b0400e`.
The production observer, publisher, controller, prior publisher fixture repair,
compiled registry, architecture, claims, Living Mind authority and credit
records remain unchanged. Symlink-aware inspection found no owner
`Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`, real `attempt`
or `attempts` directory, `.attempt-start.sha256`, or `.runner.lock` in the
preparation directory. No registration, helper, fake IL-01 test, real attempt,
Lean/Lake/compiler invocation or scientific run was performed here.

The generated differences are exact: formal map has 723 commit and one tree
anchor substitutions; inventory has 1,379 commit and one tree substitutions
plus only this test's byte-count/blob/hash change. The source anchor advances
from `dfa54f5d16885c198d20bfed88eafff19bb57895` to committed native owner handoff
`bce3ceebee9e9698361a870f99d577584bb7dcf8`, tree
`aef7f2f666a97099a6e5fe96511fab173d927711`. Graph event count changes 1,847 to
1,849; program status projects that count and the packet's exact next action.
No theorem or capability mapping changes.

**F5 — Readiness and focused green tests are not release certification.**
The exact candidate's owner-readiness receipt under the common Git directory
is `foundation-review-control-v1/readiness/OPS-PHASE51-FINAL-INTEGRATION.91b515a4eb78eb530f0ac321ab4174510fbe5127.json`,
SHA-256 `06f9cf4bd0f8142f5f49de19c8a73f62f95d62eb733079a490c8bc551d386bca`.
Candidate/tree, expected main, packet scope and reserved report match disk.
Both canonical structural-list digests match; controller and resolved Python
hashes match. All seven logs were read and authenticated against their byte
counts and SHA-256 values, each with exit zero, invocation one, and clean exact
candidate identities before and after. This authenticates owner readiness;
the referee did not rerun it.

The failed release ID `il01-frozen-preparation-placement-20260905-v1` remains
red and cutover-ineligible. Its consumed fuse's SHA-256 is
`cae06cd7009333d23517e7152b4eb400b99cb655563b65abfa3bec72d10bf1aa`, matching
the immutable attestation. Simulated cutover text inside its regression log
does not move canonical main. No fuse, attestation or log was changed, and no
full gate, hostile CI suite, Lean cache operation, readiness run or cutover was
executed by this referee.

## Administrative descendant and remaining boundary

No unresolved FATAL defect was established within this bounded repair and
inert-placement scope. This PASS permits only this finalized report commit,
one role-correct native terminal referee handoff and its event commit, followed
by the existing formal-map builder and program renderer, inspection, and a
generated-only seal commit. The lease contains this exact report, formal-map
JSON and the four named renderer outputs. The native handoff's own
session-bound event is admitted without a broad event lease. No extra handoff
is required merely to describe the seal; no lifecycle promotion is authorized.

This report does not claim to have observed that future descendant. The
integrator must authenticate its exact clean commit/tree, allowed diff, native
event custody and preserved content. Fresh owner readiness must bind that
final descendant. Only one new single-use three-suite green release can then
authorize guarded cutover. Neither the old red release nor these focused
controls may be reused as that attestation.

The later credit-false preparation Work, independent native software Review,
distinct credit-false COMPLETE Decision, accepted aperture adoption, separate
formal Work, exact owner lease and resource preflight remain required before
the begin anchor and first proof edit/compiler call. The original prospective
7,200-second/72-invocation proof-and-audit budget has not started. The same
Phase51 process and explicit almost-sure finite-prefix liveness target remain
unchanged and unproved. There is no IL-02/IL-03 launch, original Phase52
advancement, theorem, general acquisition/retention result, architecture credit
or rung closure here.
