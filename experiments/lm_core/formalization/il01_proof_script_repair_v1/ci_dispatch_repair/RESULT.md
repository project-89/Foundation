# Bounded publisher test-dispatch repair: focused result

2026-09-05 UTC. PASS for the two prospectively frozen focused invocations only.
No full release, canonical IL01 qualification, scientific result or credit is
claimed. The previous full release remains RED and its fuse stays consumed.

Prospective scope/plan was closed at
`58e268e0847ddd4954ef08aea87b97678aa672ce`. Implementation was committed before
either invocation at `4a0cc17faf64e9391a15ecf1f562ff672c34d339`, tree
`b6d998a0a8e1e22a76a5ed55d09604112f35f46e`. The three implementation files
remained identical afterward; only these new capture/result artifacts were
added. Native producer: `20260905T221036Z-phase51-final-integration-owner-835b1a41`.

| Focused command | Observed result |
| --- | --- |
| Certificate Python `-B -m unittest experiments.lm_core.tests.test_publisher_test_dispatch` | Exit 0, 14 structural controls, 0.005 seconds reported by unittest |
| `experiments/lm_core/run_exact_python.sh ci/run_exact_publisher_unittest.py` | Exit 0, 44 real publisher cases (38 existing + 6 Cue), 21.201 seconds reported by unittest, no skips |

Each command was invoked once; no retry, ambient full discovery, compiler,
cache preparation, science, or canonical qualification was executed. Structural
controls use synthetic suites/loaders and do not execute protected test cases.
The second command uses the unchanged wrapper and runtime authentication guard;
both original test modules and the production publisher are unchanged.

Interpreter binaries were independently hashed on disk after execution:
certificate CPython 3.11.7 is
`6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab`;
the isolated CPython 3.12.11 accepted by the exact runner is
`7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`.
The exact command's real runtime/flags/hash checks were not patched or mocked.

Implementation SHA-256:

- Ambient dispatcher: `3280187a71c87692533b2227b89fb30ffd809efc15e6a6c4875ab1ad52b4d833`.
- Exact dispatcher: `b189a19ba6f64897271c4846a5da8dc6a18e298c51a0868785947b07fe7e2922`.
- Structural controls: `c0b4872fa381f4555c72cf6568cf24ba46f922f752de67112c3c9ec8a89e4777`.

Capture SHA-256:

- `structural_tool_output.log`: `62e6bd3a77554540929dd26eab6204ab86056dc07bacce00a71e4482e9f4bcb8`.
- `exact_publisher_tool_output.log`: `3f9ea10f5ee5dc057e6033cef41c363b7ea93907b3b07bdf2e4ce5a4f50944e7`.
- `tool_execution_records.json`: `929e6b713d14ed0d69c3e189e7c5bd2b8d4a10f6e72fb7c8a2822d69452ef9f5`.

These are complete merged-text captures returned by the execution tool, then
persisted with the file-edit tool. They are not an independent raw-byte process
attestation. Polling wall times in the tool records are not command runtimes.
The native full release record supplies its own stronger log custody.

Preserved failed review:
`il01-exact-repaired-source-release-20260905-a966ca06-v1`;
attestation SHA-256
`2e9843152e6841484e92a74f2a421dcd892329437191368dddf6eecaf91feba5`;
positive raw log SHA-256
`25769c73845ab1493d1ca8940731e1fe1f58598e6a2d1454812ea71fc15f7b74`.
The two Cue failures were the runtime guard under ambient Python, not failed
module-graph or predecessor-alias checks under the accepted exact interpreter.
The gate correctly prevented cutover and did not invoke either hostile suite.

Close this producer, obtain an independent exact repair review, merge closed
ancestry with current lawful main, settle official outputs, and obtain fresh
readiness before a new single-use full release gate. No stage may be skipped
because these focused checks passed. IL01 source, literal contract, strict
auditor, canonical driver/manifest/inputs, registry and credit ceiling remain
unchanged. Its canonical registered qualification remains pending.
