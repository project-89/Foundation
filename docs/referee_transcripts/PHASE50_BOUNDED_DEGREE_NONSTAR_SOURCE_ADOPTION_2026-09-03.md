# Original Phase50 source-adoption referee — RED

Date: 2026-09-03. Referee: `fresh-runtime-referee` / OpenAI,
`/root/phase50_adoption_referee`, distinct from the source author and integrator.
Archival session: `20260903T090754Z-fresh-runtime-referee-0817072e`.

**Verdict: FATAL / RED for adoption of candidate
`c3c99da410fc5de8e9dc05be9418bb4d789835fe`.** Its single-use positive suite
failed. The fuse is consumed, the two hostile suites were not entered, and
`cutover_eligible` is false. No retry, cutover, qualification, repair, or
instrument change was performed. This report archives that failure; it is not
a new candidate review, scientific Work Review/Decision, or promotion receipt.

The independent exact-source PASS for the finite original Phase50 theorem is
preserved. Adoption RED is an integration-custody failure, not a mathematical
refutation. A review that finds nothing is a FAILED review: the actual gate
found and retained the fatal stale-binding defect below.

## Exact candidate and local custody

- Source accepted by the earlier exact-source referee:
  `5f5c5fd229f40d2003e8fb7d1703b4b3af672011`.
- Gate candidate: `c3c99da410fc5de8e9dc05be9418bb4d789835fe`.
- Candidate tree: `96d4e9fb855259b2c2277900c8e7df19e784e6f5`.
- Unchanged Foundation source subtree:
  `78bc8ae9055d6d28a207b690923a90e110cc9d69`.
- Review ID: `phase50-nonstar-source-c3c99da4-20260903-v1`.
- Packet/owner role: `FND-LEAN-MIND-BRIDGES` / `integrator`; owner
  `codex-sol`, referee `fresh-runtime-referee`.
- Expected and independently rechecked real main:
  `f03e55a0035417b8f494d92c26c2c7d5e2372e9b`, tree
  `56311496038d697b5b358886b30e690edf5a24a3`, clean after failure.
- Detached driver: `/private/tmp/foundation-phase50-adoption-driver.WMWz5P/worktree`.
- Execution session: `43557`; native controller PID: `31872`; final exit: `1`.
- Native certification interval:
  `2026-09-03T08:19:49.096072+00:00` through
  `2026-09-03T09:03:45.874802+00:00`.

The native run root is
`/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-review-phase50-nonstar-source-c3c99da4-20260903-v1.rfo47rp8`.
The shared control root is
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation/.git/foundation-review-control-v1`.
Paths in the following table are relative to those roots as marked.

| Record | SHA-256 |
|---|---|
| Control: `readiness/FND-LEAN-MIND-BRIDGES.c3c99da410fc5de8e9dc05be9418bb4d789835fe.json` | `f88bac63191eb760de473d1cc63b1f55b29ea8df3693a33c70c65ad34d5715e0` |
| Control: `attestations/phase50-nonstar-source-c3c99da4-20260903-v1.json` | `ab2a7fff53aebf5e1247f59b1b122084a6670ee383017e59c3b910a706fa9a39` |
| Both control fuse records, by review ID and candidate | `7cf50fda64607f4b34ac5b9afed3e6d4fac5affba542ece172929abf34ede255` |
| Run: `logs/preflight-lean-cache.log` (161 bytes) | `0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da` |
| Run: `logs/suite-positive.log` (101,143 bytes) | `edbfb475528d8a6215c2ad38a70f458015d4efab03fbb509183e985b3c17e01e` |

I independently checked the green readiness receipt, all seven readiness log
hashes, the controller and Python binary hashes, and the clean exact detached
driver before the sole invocation. The native gate then authenticated readiness
and performed its own COW/cache preflight. Its clone record reports 152,152
regular files, three symlinks, distinct regular-file inodes, and equal bytes
and symlink targets. The ordinary local cache/toolchain trust boundary remains;
this is not hermetic reconstruction or host-level proof of authorship.

Post-failure, I recomputed the attestation/fuse hashes and both recorded log
hashes and sizes. The positive worktree was exact and clean before and after
the suite. Real main remained unchanged; the `MAIN CUTOVER PASS` text inside
the test log concerns a test fixture, not a cutover of this repository.
No cutover receipt exists for this review ID. All failure records and logs
were preserved without editing or deletion.

## Single-invocation census and observed coverage

| Outer suite | Invocation count | Exit | Disposition |
|---|---:|---:|---|
| `bash ci/check.sh` | 1 | 1 | RED after 2,636.619611 seconds |
| `bash ci/negative_test.sh` | 0 | not run | Stopped after first red |
| `bash ci/rung_negative_test.sh` | 0 | not run | Stopped after first red |

Before the failure, the Foundation build passed 8,705 jobs. Native GenViews
reported 536 registered nodes, every `proven` node within the axiom allowlist,
no sorry, and no cross-rung leak. The registry delta was exactly one new
rung0/proven Phase50 capstone; its generated claim/organ/rung mapping remained
unlinked and zero-credit.

Foundation tests exited zero: 219 tests, 218 successes and one skip. The skip
was
`test_foundationctl_integration.ControlPlaneIntegrationTests.test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update`.
Its source at `tests/test_foundationctl_integration.py:1927` requires
`FOUNDATION_MCP_PYTHON`. That optional MCP broker integration was not attested;
no environment adjustment or rerun was made.

Living Mind tests exited one: 715 tests, ten errors, zero failures and zero
skips. The per-test telemetry has 708 successful and seven errored test entries;
the generic inventory test contributes four subtest errors. Thus seven errored
entries and ten error outcomes are consistent, not competing counts.

## Fatal common cause and all ten error outcomes

Every observed traceback ends at
`experiments/lm_core/reconciliation/opaque_definition_audit.py:681`, inside
`verify_source_bindings`. The four sealed manifests below still bind the
pre-Phase50 `Foundation.lean`. Their paths are beneath
`experiments/lm_core/reconciliation/`.

| Alias | Manifest |
|---|---|
| P43 | `size_parametric_star_chain_clr_joint_process_opaque_audit.json` |
| P44 | `size_parametric_star_chain_joint_process_absorption_opaque_audit.json` |
| P45 | `size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.json` |
| P46 | `size_parametric_star_chain_joint_process_local_polynomial_completion_opaque_audit.json` |

All four contain the same obsolete tuple. Actual values below were independently
computed from the immutable gate candidate, not inferred from the error text.

| `Foundation.lean` field | Bound expected value | Candidate actual value |
|---|---|---|
| `bytes` | `11787` | `11844` |
| `git_blob_oid` | `cbe27ec69a14a3976f2ffa3a7d43fcce5b232abf` | `e897baa52499fdaf24009231aa3f720358f1de91` |
| `sha256` | `c4a2a0bec17534452fcf368887cce20e19603eed467e16181aeaac05ea72bc7e` | `90be0134dc28d244eafae15b9dfd8d8c450d6f0574abbbdcd3453686098423ff` |

The 57-byte source delta is the single authorized import of
`Foundation.Rung0_Substrate.TwoSquareLocalLearning`. The verifier checks bytes
first, so each traceback reports `expected=11787, actual=11844`; blob and SHA
comparisons are not reached in those executions.

The exact ten error outcomes, corresponding to raw log lines 1335–1432, are:

1. `test_opaque_definition_audit.OpaqueDefinitionAuditTests.test_every_committed_opaque_manifest_has_current_bound_source_coverage`, subtest P43.
2. The same method, subtest P44.
3. The same method, subtest P45.
4. The same method, subtest P46.
5. `test_size_parametric_star_chain_joint_process_absorption_opaque_audit.Phase44AbsorptionOpaqueAuditTests.test_committed_manifest_has_exact_static_custody_and_inventory`.
6. `test_size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.Phase45ContinuousTimeOpaqueAuditTests.test_historical_umbrella_custody_is_rebound_exactly`.
7. `test_size_parametric_star_chain_joint_process_continuous_time_completion_opaque_audit.Phase45ContinuousTimeOpaqueAuditTests.test_manifest_has_exact_static_custody_and_authored_inventory`.
8. `test_size_parametric_star_chain_joint_process_local_polynomial_completion_opaque_audit.Phase46LocalPolynomialOpaqueAuditTests.test_historical_umbrella_and_phase45_test_custody_are_rebound`.
9. `test_size_parametric_star_chain_joint_process_local_polynomial_completion_opaque_audit.Phase46LocalPolynomialOpaqueAuditTests.test_manifest_has_exact_static_custody_and_authored_inventory`.
10. `test_size_parametric_star_chain_joint_process_opaque_audit.Phase43OpaqueAuditTests.test_committed_manifest_has_exact_static_custody_and_inventory`.

No independent error cause appears among these ten observed tracebacks. This
does not clear checks hidden behind the first failing guard, later positive
gate stages, or the unentered hostile suites. Green owner readiness was not a
promise that the full opaque-audit corpus would pass.

## Bounded correction dependency finding — not executed or authorized

Static inspection shows why replacing only four JSON byte counts would be
incomplete. P45's historical-umbrella test hard-codes the complete old root
tuple at line 279; P46's equivalent test hard-codes it at line 288. P46 also
hard-codes P45's test-file tuple at lines 309–322. P45 and P46 manifests bind
their respective test files. A possible custody-only repair would therefore
have to preserve this dependency chain coherently:

`Foundation.lean tuple -> four manifest root bindings + P45/P46 expected-root fixtures -> changed P45 test binding (P45 manifest and P46 fixture) -> changed P46 test binding (P46 manifest)`.

This is a dependency finding, not an implementation plan or permission to
modify those six files. All source, instruments, manifests and fixtures remain
unchanged by this referee. Later assertions may reveal additional defects;
no post-repair result is claimed.

The existing `opaque_definition_audit.py` CLI has no refresh/rebind switch.
It validates source bindings before any sealed semantic execution. Its
`generate_fresh_semantic_report` path builds the declared `Foundation` target
and invokes `Tools/OpaqueDefinitionAudit.lean` in a private temporary directory;
the Lean report copies the supplied manifest bindings. Consequently that
producer does not repair stale input custody, and ordinary GenViews/formal-map
rendering does not regenerate these opaque manifests. No such producer,
checker, or refresh was invoked outside the single failed gate.

## Scope and stop boundary

The earlier exact-source review and preserved developer receipt cover the
finite sufficient path-overlap/bipartite gadget class and the fully active
two-C4 realization, with all 24 required names and 237 owned theorems in the
developer axiom audit. Their source hashes remain unchanged. That record is
not independent scientific qualification or hermetic compilation by this
referee. Active nonalignment remains load-bearing; the accepted ambient
outside-support example prevents broadening the ownership theorem.

Nothing here establishes every bounded-degree graph, arbitrary-target
learning, infinite-volume behavior, original Phase51, runtime/device truth,
architecture integration, capability, or rung credit. The held IV04/IV05
ancestry remains held; its stopped support-only gate/qualifier was not revived.
Phase49 V2 and IV03 were not canonically rerun. The authoring Work's recorded
local withdrawal is not converted into a scientific Decision by this archive.

The frozen one-gate attempt has failed. Source PASS and adoption RED both
remain in the record. Further repair or a new gate requires direction; this
referee performed, after the failure, only read-only diagnosis and the separately authorized
archival report plus its ordinary failed handoff.
