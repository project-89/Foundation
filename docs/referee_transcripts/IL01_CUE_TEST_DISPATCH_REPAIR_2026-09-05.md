# IL01 Cue publisher test-dispatch repair: independent exact review

2026-09-05 UTC. Packet `OPS-PHASE51-FINAL-INTEGRATION`.

## Verdict and boundary

PASS for the exact three-file test-dispatch compatibility repair and its two
preserved focused results. No remaining FATAL defect was found in this bounded
repair. Finding R1 below is a concrete, nonblocking regression-test limitation,
not evidence that the current collector executes tests twice. The instruction
that "a review that finds nothing is a FAILED review" was applied as a demand
for substantive adversarial scrutiny, not permission to invent a defect.

This is not a green full release, main cutover, native scientific Review or
Decision, IL01 canonical qualification, or new proof review. The consumed full
gate remains RED. Current lawful Nursery main still requires integration. A
fresh exact readiness and a new single-use full gate remain mandatory before
guarded cutover. Canonical qualification remains downstream of lawful source
placement. No scientific, capability, architecture, runtime, rung, registry or
theorem credit is granted by this report.

Referee: `fresh-phase51-final-integration-referee`, provider `openai`, role
`referee`. Native session:
`20260905T221834Z-fresh-phase51-final-integration-referee-9ead1698`.
Fresh review branch: `codex/il01-cue-dispatch-review-20260905`.
Worktree: `/private/tmp/foundation-il01-cue-dispatch-review.vrJEyt/worktree`.
The write lease covers only this report; its own native closing handoff is the
native exception. The referee did not author the repair, alter its test bodies,
or execute tests, compiler, cache operations, readiness, full gates, scientific
runs or qualification. Review used source, history, hashes and existing records.

## Exact subject and custody

- Failed integration base: `a966ca06df01c15fc96f14f63df3d92d8aa223e1`, tree
  `b4a57b2d72d4821ff57064a16f4264338b8e27b5`.
- Prospective aperture/plan closed at
  `58e268e0847ddd4954ef08aea87b97678aa672ce`, before implementation or either
  focused invocation. Its dated plan is
  `docs/intake/INFINITE_LEARNING_2026-09-04/IL01_CUE_TEST_DISPATCH_REPAIR_2026-09-05.md`.
- Three-file implementation freeze:
  `4a0cc17faf64e9391a15ecf1f562ff672c34d339`, tree
  `b6d998a0a8e1e22a76a5ed55d09604112f35f46e`.
- Focused result commit: `0559ee9ed3155c445de9982c4dd29948a1aae569`.
- Closed producer and exact reviewed base:
  `f975ae4d48c9f7b70db66b01db53669389672f00`, tree
  `feb6cd97742683a29209f3734e4d320e680a10bb`.

The packet change appends exactly the two dispatchers, the new structural test
module and this report to its existing 46 scope entries. Existing entries,
roles, stage, history, objective, next action, success criteria and credit
ceilings remain unchanged. It does not open a production publisher or release
controller repair aperture.

Producer session `20260905T221036Z-phase51-final-integration-owner-835b1a41`
closed through handoff
`20260905T221627Z-OPS-PHASE51-FINAL-INTEGRATION-handoff-a13e24ed411e`, content
SHA-256 `a13e24ed411e16d737345305d2429ee7eda435778b458fa3e45adc5be1d402ca`.
The event binds result commit `0559ee9e`, reports no dirty paths and status
`complete`; commit `f975ae4d` adds only that event. The implementation freeze
to closed producer delta contains only four capture/result files and the
handoff, with no post-test implementation edits.

| Implementation file | SHA-256 |
| --- | --- |
| `ci/run_living_mind_unittest.py` | `3280187a71c87692533b2227b89fb30ffd809efc15e6a6c4875ab1ad52b4d833` |
| `ci/run_exact_publisher_unittest.py` | `b189a19ba6f64897271c4846a5da8dc6a18e298c51a0868785947b07fe7e2922` |
| `experiments/lm_core/tests/test_publisher_test_dispatch.py` | `c0b4872fa381f4555c72cf6568cf24ba46f922f752de67112c3c9ec8a89e4777` |

## Production path and hostile static checks

The actual inherited defect was asymmetric routing: the ordinary runner
excluded `test_scientific_result_publisher` but loaded the later
`test_cue_v14_publisher_binding` under the certificate interpreter. The repair
extends the existing exact-runtime path; it does not relax the publisher's
runtime rule or change an expected diagnostic to fit a failure.

In `ci/run_living_mind_unittest.py`, both protected basenames form a closed
tuple. Empty or duplicate configuration fails. Each protected filename must
occur exactly once in discovery. Both names are removed before the ordinary
loader is called, while all other discovered modules remain. Recursively
examining the loaded ordinary suite rejects either short or fully qualified
protected class ownership and requires exactly one existing exact-suite proxy
ID. The fixed ordinary command-line contract is retained. This provides the
requested direct ambient-discovery exclusion; it is not a sandbox claim about
arbitrary future import side effects in unrelated test modules.

The unchanged proxy invokes the unchanged wrapper and exact runner once and
requires its successful return. Its separate hostile-runtime rejection test is
also retained. The new structural module imports only dispatcher definitions
under non-main names, using synthetic cases and mocked loader/path inputs for
routing checks; it does not import or invoke either real protected suite as an
ambient substitute.

In `ci/run_exact_publisher_unittest.py`, authentication remains before real
test collection. It requires actual CPython 3.12.11, isolated/no-user-site/
dont-write-bytecode flags, the executable resolved under Git's shared exact
toolchain directory, and executable SHA-256
`7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`.
Authentication failure still returns 42. The wrapper independently checks its
binary hash and exact Python/NumPy versions before executing with `-I -B`.
Neither a production guard nor the exact runner's authentication was mocked
for the real focused invocation. Structural mocks concern collection only.

The exact module tuple contains the fully qualified names of precisely the
same two protected modules. Each is loaded once and must independently yield
at least one case; a nonempty first module cannot hide an empty second one.
Flattened cases must have the requested module ownership and matching test-ID
prefix, so an import-error `_FailedTest` is rejected as failed collection,
not counted as coverage. Duplicate IDs fail globally. Empty or duplicate
configuration fails. Collection only iterates and adds cases; the main path
then has one actual `TextTestRunner.run` call and returns failure on test failure.

The 14 structural methods exercise the following controls. These controls are
mocked routing evidence, separate from the real publisher test result.

| Control group | Actual cases |
| --- | --- |
| Closed inventory and ambient preservation | exact two-name agreement; both excluded before load with other modules retained |
| Ambient completeness and isolation | each module missing; duplicate discovery; short/qualified leaks; zero/two proxies; empty/duplicate configuration |
| Exact collection | each module loaded once; each empty module rejected even with the other nonempty |
| Exact ownership and identity | failed-loader placeholder; wrong module; duplicate ID; wrong ID prefix; empty/duplicate configuration |

### R1: nonblocking missing execution tripwire

`test_exact_collects_each_module_once_without_running_cases` at lines 91-96
asserts loader call identities and collected case count. Its synthetic cases
at lines 29-33 have no-op bodies, so it does not actually assert that collection
executed zero test bodies. A future collector accidentally running a case and
then adding it could evade that particular regression check. A counter or
raising synthetic body would make the advertised negative assertion effective
in a separately scoped future test-hardening change.

This is a real limitation of the test, not a current production-path defect:
the reviewed collector contains no execution call, and the exact runner has
one later execution call. It does not invalidate the 44-case focused result,
require altering this frozen repair, or authorize another focused invocation.
No fix or rerun was performed by the referee.

## Focused evidence, census and capture limits

The prospective plan froze exactly two invocations after the committed repair.
The preserved records contain one of each, in the required order:

1. Certificate Python `-B -m unittest experiments.lm_core.tests.test_publisher_test_dispatch`:
   exit 0, 14 tests, unittest-reported 0.005 seconds.
2. `experiments/lm_core/run_exact_python.sh ci/run_exact_publisher_unittest.py`:
   exit 0, 44 real publisher tests, unittest-reported 21.201 seconds, no skips.

The first record names the certificate Python at
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python`.
The second tool record is one persistent process, session 92803, with its
initial and two continuation chunks, not three invocations. The persisted
merged output is exactly the concatenation of those chunks. The structural
capture likewise matches its recorded output. Polling wall times are not test
runtimes. The result note records producer-side post-execution interpreter
hashing; that statement is not a claim that this referee executed either
interpreter or repeated those checks.

The unchanged source contains 38 old publisher test methods and six Cue
publisher-binding test methods, totaling 44. The exact collector's per-module
nonempty/ownership checks and the actual 44-test output support coverage of
both current modules. This census is tied to these exact unchanged sources,
not a claim that a future arbitrary module can satisfy coverage by count alone.

All captures are under
`experiments/lm_core/formalization/il01_proof_script_repair_v1/ci_dispatch_repair/`:

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `RESULT.md` | 3759 | `39dc0f5cedc0fa6e1266e0ded454d1f46634a600f242db855cb11fcdbccd2ba2` |
| `structural_tool_output.log` | 113 | `62e6bd3a77554540929dd26eab6204ab86056dc07bacce00a71e4482e9f4bcb8` |
| `exact_publisher_tool_output.log` | 144 | `3f9ea10f5ee5dc057e6033cef41c363b7ea93907b3b07bdf2e4ce5a4f50944e7` |
| `tool_execution_records.json` | 2144 | `929e6b713d14ed0d69c3e189e7c5bd2b8d4a10f6e72fb7c8a2822d69452ef9f5` |

These are complete merged text returned by the execution tool and then
persisted with the file-edit tool. They are explicitly not independent raw-byte
process attestations. Their useful focused evidence must not be promoted to
the native full gate's stronger custody or to canonical scientific execution.

## Protected identities and preserved RED

The failed base to reviewed producer comparison is empty for the two protected
test modules, existing proxy, exact wrapper, production publisher, release
controller, `ci/check.sh`, cache controls, all Foundation source, umbrella,
allowlist, toolchain/Lake inputs and canonical IL01 preparation inputs. The
following protected file identities were independently checked:

| File | SHA-256 |
| --- | --- |
| `test_scientific_result_publisher.py` | `ef87b534da4f789cc21a83366ec8bfd7a71f02cf857bbfffb9c97f8a4bbe525b` |
| `test_cue_v14_publisher_binding.py` | `c8b43482b772f24d44fdc876deea9422c4e72f811188e5698f2327a73d352508` |
| `test_scientific_result_publisher_runtime.py` | `9d838cef323a2ba3910870977b865364adce523091207116f2ceec4612eea2ec` |
| `experiments/lm_core/run_exact_python.sh` | `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6` |
| `experiments/lm_core/command_center/scientific_result_publisher.py` | `e2f10c49eb440a175ae8e33e9b3e585a22f72193db5525b4b884a7e48de3458a` |

The preserved consumed release is
`il01-exact-repaired-source-release-20260905-a966ca06-v1`.
Its independently read and hashed attestation under the shared Git directory's
`foundation-review-control-v1/attestations/` has SHA-256
`2e9843152e6841484e92a74f2a421dcd892329437191368dddf6eecaf91feba5`.
It binds candidate `a966ca06`, expected main `46447fa1`, outcome RED,
`cutover_eligible=false`, positive exit 1 and no retry authorization.
It ended at `2026-09-05T22:02:07.693691+00:00`; the one positive invocation
elapsed 3241.237733 seconds. Neither hostile suite ran after the first red.

Its completed positive raw log is 129405 bytes, SHA-256
`25769c73845ab1493d1ca8940731e1fe1f58598e6a2d1454812ea71fc15f7b74`.
The Foundation suite completed 219 tests, no errors/failures and one optional
skip; the Living Mind suite completed 721 tests, one error and one failure,
no skips. The latter telemetry JSON SHA-256 is
`a714aa89d339e826bd80643baaaf7dcbc74eea8c08e022c8db80f8835d39b2c5`;
its completed event stream is 8053230 bytes, SHA-256
`81dab795c1b91431356c2a44fedba0a49efd70f4402d863ecd63547f892df71e`.
This was a real test red with complete child streams, not an instrumentation
timeout or a truncated output conjecture.

Raw lines 1899-1929 show the Cue module-graph case error and wrong-predecessor
alias case failure reaching the unchanged requirement for exact isolated
CPython 3.12.11 under certificate Python 3.11.7. The expected predecessor
diagnostic was preempted by that earlier guard. The corresponding test and
routing code blobs were unchanged between lawful main `46447fa1` and `a966ca06`;
this is an inherited dispatch integration defect, not an IL01 theorem
refutation. The Cue tests' original exact-runtime focused path explains why
their earlier focused success did not catch ambient CI routing.

The raw `MAIN CUTOVER PASS` line is not evidence of real IL01 adoption.
`test_review_gate.py::test_green_attestation_can_cut_over_once_under_exact_cas`
creates an isolated temporary repository and synthetic green cutover fixture;
the fixture's output is included in the passing test stream. The actual failed
release has no green cutover authority. Preserve its fuse, raw log, telemetry,
attestation and private worktrees without relabeling or reuse of the review ID.

## Remaining integration and qualification boundaries

At this review, real main is
`0d8099f47e93fea50b0a3cc79da48b3bd34c391d`, an authorized concurrent Nursery
placement/registration descendant of `46447fa1652ab858c4e3909da86feb7f9717fab3`.
It is not an ancestor of the exact reviewed producer. This is an explicit
remaining integration obligation, not a hidden claim that `f975ae4d` is ready
for main CAS. The Nursery closing child `b1c17275` is intentionally off main;
do not import it merely to rewrite the established generated-view boundary.

The prior closed IL01 content/preparation review at
`ae58151467cd7493b2f359957f422645843e881a` and its report remain ancestors,
unchanged. Its report SHA-256 is
`6055ee95c2fe721fc46ba22551dfe639c7439099ca9823ed4ab4a12e70aad7d3`.
The safe source/evidence/review lineages and earlier failures remain preserved;
this repair neither revives excluded poisoned lineages nor supersedes their
FATAL findings. Previously declared generated-only leaves and preserved
off-candidate renderer handoffs remain distinct from main scientific authority.

In particular, owner SHA-256
`234537ab6687debca07fb0ea5c9af95b92b4857742d9f338615ee1dd454830d4`, strict
auditor `594ddf568780a319c88bca03a1411616cd76be8864fa4851abe6a2d881c0d06c`,
literal contract `4ff94a76acf905aeddca5d5d4beefd10e031468506a30931510556ccd292553e`,
canonical driver `de51dda5c4d99498bf3d2de69e5616b5ba5e61157b05d214ee80c85d1be162fd`
and 14-input seal
`229267bdde3819a0ce731553620688c8a26ce5f51438f82ae02213b8e45bbcd3` are not
changed by the dispatch repair. Prospective Work
`lmw2-b1f7358cff7275538e03aa8bde820283` is not a completed qualification.
The local all-owned audit/source-review evidence does not become native
canonical evidence because unrelated Python test routing has been repaired.
No NodeMeta, umbrella, formal registry or proof-credit change is authorized.

The proposed later full gate may use the preserved failed gate's positive
cache as a read-only donor only under the unchanged official controller. Static
inspection of `ci/review_gate.py` confirms source reads, private COW clone,
complete path/type/size/hash comparison and distinct regular-file inodes, then
official preflight in the new candidate checkout before its new fuse is
consumed. No concrete custody blocker was found in that proposal. This is not
an executed cache validation or acceptance of the RED donor as a green release.
Keep the old donor and receipts untouched; verify the new clone and source
compatibility and execute every required suite. Canonical qualification must
still use its own official isolated verified cache and absent owner products,
not retained products as purported fresh-owner evidence.

Next: commit this report, close and commit this referee's own native handoff,
then integrate the closed reviewed lineage with current lawful main under
separate custody. Settle official map/program outputs, obtain green readiness
for that exact clean new candidate and expected main, and consume one new full
gate. Only its genuine complete green attestation can authorize guarded
cutover. Do not rerun the frozen focused commands or reinterpret the old RED.
