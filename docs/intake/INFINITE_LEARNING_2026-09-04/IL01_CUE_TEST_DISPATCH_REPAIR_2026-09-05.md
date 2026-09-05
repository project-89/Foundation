# IL01 release: bounded Cue publisher test-dispatch repair

Prospective preparation, 2026-09-05 UTC. This plan freezes a test-dispatch-only
repair under the user's current full-verification authorization. It is not a
test result, source acceptance, new qualification attempt, or permission to
weaken the release gate. The implementation belongs to a separate producing
session; this preparation writes no routing code and executes no tests.

## Preserved failure and exact base

Base commit: `a966ca06df01c15fc96f14f63df3d92d8aa223e1`.
Base tree: `b4a57b2d72d4821ff57064a16f4264338b8e27b5`.

The single-use release review
`il01-exact-repaired-source-release-20260905-a966ca06-v1` ended RED at
`2026-09-05T22:02:07.693691+00:00`, with `cutover_eligible=false`.
Its positive suite ran once and exited 1; both hostile suites were not run after
the first red. Its fuse remains consumed, with `retry_authorized=false`.
Preserve the local attestation, fuse, private review worktrees and raw logs;
never delete, relabel, overwrite, or reuse that review ID or candidate fuse.

The attested positive log is 129405 bytes, SHA-256
`25769c73845ab1493d1ca8940731e1fe1f58598e6a2d1454812ea71fc15f7b74`.
The log records the certificate interpreter as Python 3.11.7. The Foundation
suite ran 219 tests and returned OK with one optional skip. The Living Mind
suite ran 721 tests and returned one failure and one error. The Cue V1.4
publisher-binding tests reached the unchanged publisher's requirement for
authenticated isolated CPython 3.12.11 under ambient 3.11.7. One expected
authority diagnostic was consequently preempted by the earlier runtime guard.
This is a test-routing defect, not authority to remove that guard or reinterpret
the failed full release as green. Earlier successful stages do not grant
cutover; the full repository replay remains mandatory for the repaired bundle.

## Exact repair aperture

Append only these four paths to the packet's existing 46 ordered scope entries:

- `ci/run_living_mind_unittest.py`
- `ci/run_exact_publisher_unittest.py`
- `experiments/lm_core/tests/test_publisher_test_dispatch.py`
- `docs/referee_transcripts/IL01_CUE_TEST_DISPATCH_REPAIR_2026-09-05.md`

All prior packet entries, roles, stage, history, objective, next action, success
criteria and credit ceilings remain unchanged. This dated plan records the
new user-authorized test-only aperture without rewriting the prior plans.
Existing broad or historical scope entries do not authorize unrelated edits.

The implementation may change only the two dispatchers and add the one small
structural regression module. The exact new report path is reserved for the
independent reviewer, not the implementer. Required behavior:

1. Route both unchanged modules through the existing authenticated runtime
   proxy and expanded exact runner:
   `experiments.lm_core.tests.test_scientific_result_publisher` and
   `experiments.lm_core.tests.test_cue_v14_publisher_binding`. The ambient
   `EXACT_RUNTIME_MODULES` tuple names their basenames; the exact runner's
   `PUBLISHER_TEST_MODULES` tuple names the same two fully qualified modules.
2. Exclude both modules from ambient discovery. Keep all other discovered test
   modules in the ordinary suite and retain exactly one existing publisher
   proxy invocation. Do not import or execute either protected test module as
   an ambient substitute for exact dispatch.
3. Preserve every existing test body, assertion, expected diagnostic and
   production guard. In particular, retain hostile-runtime rejection and the
   existing wrapper/exact-runner authentication checks; do not substitute
   environment flags or a fabricated executable identity for the actual
   authenticated interpreter.
4. Fail closed on empty, missing, duplicate or leaked protected modules, and
   on a missing or duplicated proxy. The exact runner must cover both intended
   modules, not merely return a nonempty aggregate after omitting one.
5. Add focused structural controls for routing, completeness and those failure
   cases. Use bounded synthetic suites/loaders for routing controls; the small
   regression module must not secretly invoke another real publisher suite,
   scientific execution, compiler, cache operation, or full repository replay.

Baseline SHA-256 identities (read before this plan was committed):

| Path | SHA-256 |
|---|---|
| `ci/run_living_mind_unittest.py` | `26e0611d27e7e985933ae97b45c9bfafa72b4681394e8fd7c70045f85da4336a` |
| `ci/run_exact_publisher_unittest.py` | `108f20b48e2368620bbf8081bf364e1527af8b5fbfbaf93357d4a3200089275e` |
| `experiments/lm_core/tests/test_scientific_result_publisher.py` | `ef87b534da4f789cc21a83366ec8bfd7a71f02cf857bbfffb9c97f8a4bbe525b` |
| `experiments/lm_core/tests/test_cue_v14_publisher_binding.py` | `c8b43482b772f24d44fdc876deea9422c4e72f811188e5698f2327a73d352508` |
| `experiments/lm_core/tests/test_scientific_result_publisher_runtime.py` | `9d838cef323a2ba3910870977b865364adce523091207116f2ceec4612eea2ec` |
| `experiments/lm_core/run_exact_python.sh` | `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6` |

Only the first two baseline files may change. The production publishers,
scientific protocols, activation/authority controls, exact wrapper, existing
proxy and test bodies, Lean source, proof repair, strict auditor, canonical
qualification driver/manifest/inputs, cache trust, registry, hypotheses,
NodeMeta and umbrella remain unchanged. No scientific, capability, architecture,
runtime or rung credit follows from repairing test dispatch.

## Frozen focused validation budget

After this plan and the implementation are committed, the separate implementer
may invoke the following commands once each, in this order, from the clean
implementation worktree. These are the entire focused execution budget for
this repair pass; preparation itself invokes neither command.

First, one structural regression invocation under the certificate Python named
in the failed gate's actual runtime record:

```sh
/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python -B -m unittest experiments.lm_core.tests.test_publisher_test_dispatch
```

Second, one invocation of the unchanged authenticated exact-runtime wrapper and
the expanded exact runner, covering both unchanged publisher test modules:

```sh
experiments/lm_core/run_exact_python.sh ci/run_exact_publisher_unittest.py
```

Record the exact implementation commit/tree, command, real interpreter binding,
exit status, test census and full output hashes. Preserve a nonzero exit,
missing/empty suite, timeout, custody failure or identity mismatch as failure;
stop this pass rather than retrying or silently broadening its budget. Do not
run an ambient full discovery, repeat the previous full CI manually, edit a
test expectation after seeing its result, or claim focused success from static
inspection alone. Structural and exact-suite execution are pending.
Capture these two ordinary tool invocations and their durable output/result
note under `experiments/lm_core/formalization/il01_proof_script_repair_v1/ci_dispatch_repair`,
already inside the unchanged existing repair-root scope. Do not add a new
scientific runner or qualification body to record them.

## Review, integration and custody

Close producing custody before importing the independent reviewer. The fresh,
FATAL-capable review must bind the exact three-file implementation, both focused
receipts, unchanged protected test/production identities, complete dispatch
census and the preserved failed release. Its prompt must include: "a review
that finds nothing is a FAILED review." It must not mistake correct routing
for qualification or scientific acceptance.

After the repair's independent review, preserve all closed safe source,
evidence and review lineages by ancestry; retain unrelated lawful main work.
Prepare the exact new integration candidate, settle required generated outputs
only through official generators under appropriate later custody, obtain green
owner readiness, and request a fresh single-use full review at the new
candidate. No weakening, skipped full stage, reused fuse or cache-trust change
is authorized. Guarded cutover remains conditional on the new full attestation.
Canonical IL01 registration/execution remains downstream of lawful source
placement; the failed release authorizes neither.

Preparation worktree: `/private/tmp/foundation-il01-cue-dispatch-scope.U6G1Om/worktree`.
Branch: `codex/il01-cue-test-dispatch-scope-20260905`.
Native session: `20260905T220528Z-phase51-final-integration-owner-7a8f4c1e`,
packet `OPS-PHASE51-FINAL-INTEGRATION`, actor
`phase51-final-integration-owner`, role `integrator`. Its explicit lease covers
only this new plan and the packet JSON. Commit those two files, then commit the
native closing handoff before returning the tip. This preparation does not
write generated views, acquire cache/compiler custody, merge donor lineages,
move main, or run tests or gates. No interference with Nursery placement or
registration custody is permitted.
