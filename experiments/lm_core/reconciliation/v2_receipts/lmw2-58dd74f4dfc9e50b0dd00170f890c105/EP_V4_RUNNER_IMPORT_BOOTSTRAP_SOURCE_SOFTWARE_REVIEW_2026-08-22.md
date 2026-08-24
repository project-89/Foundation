# EP V4 runner import-bootstrap source — independent software Review

Verdict: **PASS**

- Work: `lmw2-58dd74f4dfc9e50b0dd00170f890c105`
- WorkSpec: `7cb537fc8248d440d59a7ea559ba8983cab6fea6571c5dfe55a183bf294dbfa5`
- Candidate: `50c90c831ed3f8af8d9472137a61a7a04342eb6d93c2535bf0efc7151fe82925`
- Required engineering-envelope Decision: `86dfe87de0907c605ab899b1c73fe6e3dd079de8edc986cdf972bc2a21858b8e`
- Producer: `codex-retention-builder-v1-4`, session `20260822T094807Z-codex-retention-builder-v1-4-f2bbbc88`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T095817Z-fresh-lm-core-software-referee-8f08aba7`

## Ruling

The exact Candidate satisfies the bounded runner-only rung-0 claim. It installs the donor `runner.py` postimage from commit `04d9a963e29ca499729d927377dba7a4557af39d` / tree `cd82dd8e6d3937cd91892e57eac77d5f581b0a6f`: SHA-256 `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b`, 55,476 bytes, Git blob `b3a004388eef3b6fcfdece9cd38d23fd820c469d`, mode `100644`. Relative to the sealed parent, the runner delta is exactly seven added lines and zero removed lines. Those lines derive `runner.py`'s own directory and prepend only that directory to `sys.path` when absent, before the unchanged sibling imports.

No P0 evidence-integrity or claim-invalidating defect was found. Under the assigned stopping rule, lesser P1/P2 refinements are backlog and do not punch this Review. The verdict grants no Decision, integration, scientific execution, result, empirical, EP, physical, safety, Nursery, Living Mind, architecture-rung, or capability credit.

## Exact Candidate and custody

WorkSpec and Candidate semantic digests recompute to their content-addressed filenames. Candidate commit/tree are `c43f645775cd3497270d1b5248f46c2bb1cf06e0` / `c1d98e3bd1c0933ffbf3a33a57e02730477362bb`, a sole-parent child of exact clean main `f479fd5823a7b8736143d0eb794aa09240ab50bb` / tree `c6361d7eee96cc48b00ca6751a3a8553b6b53488`.

The Candidate delta contains exactly two authorized paths: the modified runner and the added focused receipt. Candidate inventory mode, blob, byte, and SHA-256 seals match both Git objects. `README.md`, `common.py`, `execution_authorization.schema.json`, and `tests/test_v4_runner.py` are byte-identical across parent and Candidate. The runner matches the donor byte-for-byte.

Publication and closure are linear: Candidate `c43f645775cd3497270d1b5248f46c2bb1cf06e0`, Candidate-object publication `a79123f355ac555af81a53b65c6399764287cf46`, then clean producer handoff at `641e75c8b575d77615a089c7a9291f96c2f3a791` / tree `dccfe151ac1753100ba7c6df2ad077ad222ce179`. Handoff `20260822T094912Z-LM-CORE-RIG-handoff-0e683854da1a` binds content SHA-256 `0e683854da1ac9611846d2e9f43cbd16239040bfbf48b0a49448a8518b86cad4` and reports no dirty paths.

Affected-closure validation passes with 26 objects, exact complete dependency `86dfe87de0907c605ab899b1c73fe6e3dd079de8edc986cdf972bc2a21858b8e`, merge state `clean`, and only the expected `missing_review:software` blocker before this Review. The next role is `software_reviewer`; projection SHA-256 is `2653009c31e02b4caa0c7ae27aa2fcd79980f6d27d18dbfbe5084da04b5137c0`.

## Failure scar and unchanged launcher

The governed preexecution scar remains exact:

- receipt `RUN_EP_V4_SCIENTIFIC_EXACT.preexecution-import-failure.json`: 3,849 bytes / `b84d8a8116b530d20cb22d62715dad9b20f6a5162a181891eb6412b8dd628f0d`;
- stderr: 485 bytes / `b5feaeb3068c2016fb05361144839979644d59799cceb5a26e576d554a3fe3e3`;
- stdout: empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The scar records failure at `runner_module_import_before_authorization_validation`, specifically `ModuleNotFoundError: No module named 'common'`, with no Candidate files, lease, output, or RNG initialization. The scientific WorkSpec `59173e7056e8dadfb930aee623021e5373ffdcc347efcc70cf03b3f8473000d2` is byte-identical between scar authority commit `dbf788781b7b168ed681bc89b4611a670e46fad3` and the repair Candidate. Its exact launcher argv has stable SHA-256 `efd220729c83f4136e199aa401103c1b4be8f202d8b85a18b3fc6cef41e1e0a2`, exactly the scar's argv seal.

The repair therefore changes the import boundary without silently changing preregistration, seeds, nonce commitment, environment, launcher, envelope, schema, common module, tests, or scientific WorkSpec.

## Sealed execution evidence

The focused receipt is 4,051 bytes / `b08da70843ea9d3718006afb5c8f6abfe9f672eaabfbe3cbdcfa49bd6e9df314`. It binds command `INSTALL_VERIFY_EP_V4_RUNNER_IMPORT_BOOTSTRAP_SOURCE`, argv SHA-256 `bd370577108da59a7b4254890bd19076db253e465352cc9b6d855e4ded1efc99`, environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and `passed: true`.

The retained operational receipt has semantic SHA-256 `caf86366eaf221c6adec606366d4e75ab4e86021c52692b517d8874089ab036f`; its exact file is 6,555 bytes / `ae6b5e3700466361377f5cddb917ac6b0f21264c95bc781dcfde8de71e31b33e`. Terminal state is 694 bytes / `74953fcc18f7f1f9376c214fa7f6847a8774a9a16d0a590f8e83559562ff742f`. Outcome and command outcome are `passed`; Git status, lifecycle errors, and cleanup errors are empty; activity stopped, handoff committed, and `credit` is false.

Captured stdout is 175 bytes / `670ff82b5be5fe3d9ff5cb73d2e76ffdfe5b60369a7b575a3db1721b9f1e26bc`. Captured stderr is empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; both streams are untruncated.

The sealed command first bound and installed the exact donor postimage, then recorded the frozen 18-test runner suite as passing. It next invoked the unchanged scientific launcher and required exit code 2, empty stdout, no `ModuleNotFoundError`, and stderr containing `engineering envelope static bindings drifted`. It simultaneously required the exact scientific output and lease paths to remain absent. This Review did not rerun that command, its tests, the launcher, science, or any seed.

Static control-flow inspection corroborates the sealed boundary: `execute_scientific` validates the authorization and then the static contract before `consume_lease`, output-store creation, or `ScientificSeedBank`. The changed runner hash makes the still-frozen engineering envelope reject inside static binding validation. The scientific Work still has no Candidate object; the exact lease path and output directory are absent from both the closed worktree and its Git tree; no bootstrap temp file remains. Thus the repair run did not consume a lease, create an output, instantiate PCG64, or perform scientific work. The precommitted launcher environment remains part of the unchanged registered argv, but this repair neither minted a new nonce nor used it to cross the envelope gate.

## Attack ledger

1. **Runner or donor substitution:** resisted by exact donor commit/tree, SHA-256, bytes, blob, mode, and byte-for-byte comparison.
2. **Scope widening:** resisted by exact two-path Candidate delta and byte-identical companion files.
3. **Scar or launcher erasure:** resisted by the three scar stream/receipt seals, unchanged scientific WorkSpec, and exact launcher argv digest.
4. **Receipt or custody substitution:** resisted by focused and retained receipt seals, semantic digest, clean linear ancestry, closed handoff, and complete untruncated streams.
5. **Import repair crossing into execution:** resisted by the expected envelope-binding rejection plus static ordering before lease consumption, output creation, and RNG construction.
6. **Engineering evidence promoted to science:** resisted by absent scientific Candidate, lease, output, and seed execution, and by the explicit rung-0/no-credit ceiling.

Punches: none.
