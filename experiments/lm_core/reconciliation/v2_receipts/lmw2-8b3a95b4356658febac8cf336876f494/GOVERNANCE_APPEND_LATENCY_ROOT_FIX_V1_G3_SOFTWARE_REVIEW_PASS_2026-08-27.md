# Governance Append Latency Root Fix V1 G3 — independent software Review

**Verdict:** `PASS`

**Review mode:** static source, Git-object, immutable-receipt, and captured-output audit only. I did
not rerun the focused command or any dynamics, invoke a checker or validator, execute science,
inspect scientific results, recover an execution, or mutate `main`.

## Generation and correction custody

- Work: `lmw2-8b3a95b4356658febac8cf336876f494`.
- Generation-3 WorkSpec:
  `c3b194e7062a8adfa5efc4eb6e5a35032fd48ecf672def69f7da11a6a4876670`; its canonical object
  digest recomputes exactly.
- The WorkSpec names generation `3`, predecessor WorkSpec
  `27317e9d5c6e0190ad8f95077557d6b5d2fa062f25b9211192f8005a871e39bc`, and authorizing
  generation-2 corrected Decision
  `1328728e29734f777b2c0d201d3a077a0fe8665b80b593fa53f74b82b325d4fc` exactly.
- That Decision's canonical digest recomputes exactly. It denies generation-2 activation and its
  sole correction edge authorizes only a test-harness repair for
  `FAILED_REPLAY_AND_UNBOUND_DISCOVERY_MISMATCH`: freeze `work_objects.py` and `foundationctl`,
  change only `test_work_objects.py`, and deterministically inject initial discovery/bind failure
  under the truthful predicate that root-local `.git` is absent. Relocating the temporary root is
  explicitly forbidden.
- Candidate: `4cfd00de4f137c7dcc276ee11c9f1f3978256ef678528a6df3a050404d7fec29`; its canonical object
  digest recomputes exactly.
- Candidate commit/tree:
  `2d44846ff82aaa325766d9967394c5971913c3dd` /
  `a26d0f65d3cc91b66185387bbb8dcb1bfc416711`.
- Candidate sole parent `2ea33cf4bb9014cfd730741671ee9be54414ae1d` /
  tree `2c3cd23b7473ea964da33d16a44a462fbe2005c1` matches its clean-main seal.
- Candidate publication commit `e9c7833cf3d3b8ea3b7efa2368755f22946d6a58` /
  tree `14eb62a071d6e232f01b7cadac744257b12d66d4` is its sole-parent child and adds only the named
  generation-3 Candidate object.
- The execution closed cleanly at `126d40b2135539859e15d3907481b7545f627f2e` /
  tree `b084d2a1b5ca75efe38def04fb7db0e51d00f032`.
- Producer custody is actor `codex-retention-builder-v1-4`, session
  `20260827T080508Z-codex-retention-builder-v1-4-6f10e2f9`. This reviewer actor and session are
  distinct.

No generation-3 Review existed at the reviewed Candidate publication commit. The three preserved
FATAL Reviews target generations 0, 1, and 2 and are correction history, not applicable Reviews of
this Candidate.

## Test-only exact postimage surface

The Candidate changes exactly one executable test postimage plus its generation-3 focused receipt.
The test bytes are identical to donor `3a2c4195c7e6bd21670dd430b3c7cf36f8e4b226` / tree
`1966ec245211f27d6b8dbce3b495054037cc6dce`:

| Path | Change | Mode | Git blob | SHA-256 | Bytes |
|---|---|---:|---|---|---:|
| `experiments/lm_core/tests/test_work_objects.py` | modified | `100644` | `88b78826922eb3111766036b94e5aee2081f0087` | `5e5179702c1b288f1e1891203dd100adacf356cfdec3fa574e4cd06e99e2c2db` | 86,285 |
| `experiments/lm_core/reconciliation/v2_receipts/lmw2-8b3a95b4356658febac8cf336876f494/QUALIFY_ACTIVATE_GOVERNANCE_APPEND_LATENCY_ROOT_FIX_V1.g3.c3b194e7062a8adfa5efc4eb6e5a35032fd48ecf672def69f7da11a6a4876670.operational.json` | added | `100644` | `2f697e55eab22311f76673ab6cc795760bb03030` | `2ff0e2186cb2440abaf4109b8aa36c4e8dc37958849d1e914a2fd0bd4cc17924` | 2,169 |

The two frozen production/control files are byte-identical across generation-3 base, donor, clean
authority, and Candidate:

| Path | Mode | Git blob | SHA-256 | Bytes |
|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | `100644` | `0a78a10202769c132265c754c2037f2eaef5a6d5` | `164885cc37a800f27cd00a9742abec24ebb148a39d09735e1d6120593aef4a7d` | 179,029 |
| `foundationctl` | `100755` | `aef95e83423fc4f20c05b5f1d5338bff774ad5c6` | `19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5` | 844,872 |

There is no production-source edit, router edit, rename, deletion, or extra path. This is the exact
test-only correction authorized by the generation-2 Decision.

## Deterministic hostile discovery seam

The generation-3 delta is confined to the two previously failing sentinel tests:

1. The restored-repository test creates a committed repository, hides its root-local `.git`, and
   replaces `_git_repository_layout` with `fail_initial_bind`. That function first asserts the
   root-local marker is absent and then raises `ForensicRequired` at the exact initial repository
   discovery/binding seam. The test no longer depends on `TemporaryDirectory` placement or whether
   an ancestor repository can be discovered.
2. After the sentinel is installed, the test requires `snapshot["roots"]` to be empty and the one
   resolved root to exist in `snapshot["unbound_roots"]`. It restores `.git`, then attempts query,
   blob, ancestry, and nested-snapshot access; each must fail as terminally unbound.
3. `subprocess.run` is patched only after repository setup. The protected phase asserts exactly one
   injected bind attempt and **zero** subprocess calls, proving no `env=None` or other live-Git
   fallback occurs. Context exit rejects the restored marker.
4. The test then requires every query/root/sentinel/validation/worker/blob/parent/ancestry map to be
   empty, the retained root descriptor to be closed, and the ContextVar to be reset.
5. Separate ordinary-success and hostile-body-failure arms inject the same discovery failure in a
   root with no local `.git`, prove sentinel creation, and repeat the complete cache, descriptor,
   and ContextVar cleanup assertions.

The generation-2 source is frozen, so its no-follow root descriptor and identity capture, active
unbound ContextVar, pre-subprocess rejection on all Git access paths, terminal marker/identity
checks, and common cleanup path are unchanged. The generation-1 immutable ref/OID view is likewise
untouched.

The full pre-existing hostile method set remains present: S-to-T-to-S ABA freezing and query
deduplication, same-OID symbolic-HEAD and attached/detached identity rejection, terminal ref-drift
failure and cache discard, restored-repository sentinel blocking, and sentinel cleanup on success
and body failure. The correction edits no other test body.

## Sealed PASS receipt and captured 53-test evidence

The immutable outer operational receipt is a single-link regular `0444` file of 4,730 bytes. After
removing only its self-digest field, its canonical digest recomputes exactly as
`8cdddd8c522b8cdc5a97bdf90cd584e1f518c4784dcc947b2378311471be453b`; its raw file SHA-256 is
`e3ef4a36f61387af92309d89e1cb1383f42f688bed8fc072bf12e900414bb946`. It binds the generation-3
WorkSpec, exact authority commit/tree, base, donor, one-path transplant, argv, environment,
producer, Candidate commit/tree/object, publication commit, and closed source tip/tree. It records
`passed`, exit `0`, no signal, no truncation, `credit: false`, no lifecycle error, and successful
activity/handoff cleanup in 34.975471 seconds.

Captured stdout is 449 bytes, SHA-256
`8e372c5112c46f2584b2637e75eee53b3202600a8d0d750d43f137965916fae5`. It names only the corrected
test postimage, the exact base and donor, both frozen test modules, cache census
`37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`, and `passed: true`.
Captured stderr is 251 bytes, SHA-256
`58eb58b85f5f5c12f377150560af8a1514efbf6c59b05c0ec0c4cba112205be9`. It records 16
`test_research_executor` tests and 37 `test_work_objects` tests, both `OK`, totaling exactly **53**.
Both captures are immutable single-link `0444` files.

The committed focused receipt is authenticated at 2,169 bytes, SHA-256
`2ff0e2186cb2440abaf4109b8aa36c4e8dc37958849d1e914a2fd0bd4cc17924`. It binds the same exact
command, generation-3 WorkSpec, authority, environment, producer, stdout, and stderr identities and
records `passed: true`, exit `0`.

## Verdict and ceiling

The generation-2 harness accident is repaired without changing production bytes. The test now
constructs the exact sentinel precondition deliberately, demonstrates that every protected Git
access is rejected without a subprocess, detects marker restoration, and proves cleanup on all
named edges. The frozen prior ABA, symbolic-identity, ref-drift, cache, worker, and namespace
mechanisms retain their exact reviewed identities, and the complete focused suite passes.

There are no punches. This PASS supports only the WorkSpec's rung-0 exact-byte source qualification
and protected activation of the frozen three-path surface, contingent on an independent COMPLETE
Decision. It grants no activation sequel, science, scientific retry, seed/corpus/result or
preserved-run access, result publication or recovery, empirical or theorem result, lease, journal,
incident, publication-fence mutation, Nursery, Living Mind, architectural, safety, promotion,
capability, or other credit.
