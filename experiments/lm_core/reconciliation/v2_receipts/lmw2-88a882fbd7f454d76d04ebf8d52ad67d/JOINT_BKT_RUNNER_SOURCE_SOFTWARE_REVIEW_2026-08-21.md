# Joint-BKT six-file source software Review

Date: 2026-08-21

Reviewer: `fresh-lm-core-software-referee`

Work: `lmw2-88a882fbd7f454d76d04ebf8d52ad67d`

WorkSpec: `1ec3c5e74f550e706aca79d4c0959c1cd8d8624395d14668acb5387284086c3d`

Candidate: `781c607c82d0c827be23acf1397d54e26576d54e7afb1a74245e67537d342b8b`

Closed producer tip/tree: `8ab50c4595586770f39b5b17cb5b682020e52c73` / `5c24432fddf7c5f46ad0af1d36ac1cd1fc7ad27a`

## Verdict

`PASS`

Punches: none.

I applied the instructed hard stopping rule: only a P0 evidence-integrity defect or a flaw that invalidates a scientific claim could block this Review. The Candidate is a source-custody and static/synthetic software-qualification packet only. Its sealed evidence supports that bounded claim, and it neither runs nor authorizes official science.

This Review inspected sealed source, governance, receipt, transcript, and custody records only. It did not rerun the preregistration checker, synthetic tests, runner, validator, or any scientific command.

## Exact custody and topology

- WorkSpec and Candidate stable-object self-digests independently recompute to `1ec3c5e74f550e706aca79d4c0959c1cd8d8624395d14668acb5387284086c3d` and `781c607c82d0c827be23acf1397d54e26576d54e7afb1a74245e67537d342b8b`.
- Candidate authority is exact clean main commit/tree `10a02034d94b98679b37cbbf3c27a6c1d4d58f66` / `ac1ece59c72d566ae500824faedb62875eb020b9`, with zero status bytes.
- Candidate content commit/tree are `073f523ae9a9eaffd1e18839b91fd0829bb32780` / `6a12870618c8a78e4ddf43c77b6495cbf36407c6`.
- The content commit adds exactly seven paths: the six registered source artifacts and the one focused operational receipt. Candidate publication commit `b5d98c4f26ec1e214afadaeb7b6114df157c8711` adds only the exact Candidate object. Closed tip `8ab50c4595586770f39b5b17cb5b682020e52c73` adds only handoff event `program/events/20260821T150243Z-LM-CORE-RIG-handoff-7ad1840ccfb3.json`.
- The handoff is `complete`, has no dirty paths or next actions, and binds producer session `20260821T150110Z-codex-retention-builder-v1-4-d76a90e6`.
- The retained operational record reports `passed`, exit 0, 116.731357 seconds, `credit: false`, no lifecycle errors, clean final Git status, Candidate publication complete, activity stopped, and handoff committed. Its file SHA-256/bytes are `80ec69e9e0194eb6f38c7e4d7c00574d26c9f8a12fd2a09562f5e5218b94c1e6` / 9,034, with embedded operational self-digest `5ab4a22f37a42d5b084b5a49ff2f03d0558b27a63face1875c05007943e1ada2`.
- Governance object-check at the closed tip is `PASS`; the only blocker is the intentionally missing software Review, merge state is clean, stage is `candidate_submitted`, next action is `review_software`, and projection SHA-256 is `23ed557c94f621053d38e6ea3179111dd1282fbb8b33f246fd2ba0d7368e67c0`.

## Exact six-file source inventory

All six files are new relative to the exact Candidate parent, mode `100644`, byte-identical to sealed donor commit/tree `008dfa8cf6edf4cb241010451791c4ad19876623` / `964e00bfd2a4f6676ba8c6e154c2a318b12c16f1`, and unchanged at the closed producer tip:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `experiments/lm_core/critical_memory_bkt/joint_analysis.py` | 62,507 | `ce2e9bee7cda7857adaba53b36009ad6db3a54fc7241c0d22396762d0fcc1527` |
| `experiments/lm_core/critical_memory_bkt/joint_runner.py` | 151,644 | `c4e329f608e17222d8d0dafd9d2e455b42c41dbd0a190188f3abf2dcda42006f` |
| `experiments/lm_core/critical_memory_bkt/validate_result.py` | 41,546 | `e4fa28d106dfeb21ac4fbf97684a4e1de94c5a8e6efa2e1905e13fb541a1416c` |
| `experiments/lm_core/tests/test_joint_critical_memory_bkt_runner.py` | 63,412 | `c58145490d0a502c3a525ff058f01965fa8a3ffd8dc1bcd5aac6518632ad0e6d` |
| `experiments/lm_core/critical_memory_bkt/implementation_contract.json` | 15,785 | `5dadd64f58ec1352fdb3aea7449d72ddf85c36cd359476b6e69ae42da18df8a4` |
| `experiments/lm_core/critical_memory_bkt/execution_authorization.schema.json` | 5,256 | `529c53278944e33bab5a5f3246b3ee6cdfeb4eeaf0cb85d96303bd08664c3163` |

The total is exactly six files and 340,150 bytes. Independent Git-blob checks match every Candidate inventory row.

## Runtime, receipt, and transcript seals

- The exact wrapper is mode `0755`, 1,433 bytes, SHA-256 `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`. It pins CPython 3.12.11 executable SHA-256 `7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2` and NumPy 2.2.6, uses isolated Python, and disables user-site imports.
- The committed focused receipt is 7,033 bytes, SHA-256 `3de44e00946725950764706df50d7e2559502d7fb37216270d953e85b2c51ee1`. Its argv is byte-for-byte the sole WorkSpec command, and expected and actual environment identities both equal `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
- The retained stdout is untruncated, 1,177 bytes, SHA-256 `f859a0ed51cd631a05b7717e42699605ad422fdfeabb38019477448fd9692a67`. It records `mutants_rejected=32/32`, `execution_authorized=false`, exactly 63 tests run with `OK`, exactly 18 successful `CounterRNG` initializations, and successful seed set exactly `{424242, 515151}`.
- The retained stderr is empty and untruncated: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Static AST inspection, without importing or executing the files, finds exactly 63 test methods in the sealed test module. Static import inspection finds no alternate `random`, `numpy.random`, network-client, or dynamic-code execution surface in the six promoted artifacts; the runner's sole RNG implementation is its guarded `CounterRNG`.
- The exact command performs both child gates sequentially with separate 600-second limits, requires the disposable temporary directory to be empty, requires repository-visible changes to be exactly the six source paths, and publishes no scientific result or output artifact.

## Dependency and claim-boundary audit

The exact dependencies are complete and self-consistent:

- formal four-module Decision `1d2ee91adf9afedc51d6664e7d3bd50223879c18f66c3cd3b787010f937652a6` for Work `lmw2-05195ba3aa413bfcb732129437b3d948`;
- source/prereg Decision `9c1ae0c66962d5f5ac21598b195d2b16b09b6ee648fc319ef341f9282c9739c7` for Work `lmw2-29ed10b0bc219b869e60c2fb0c876791`.

Both are `complete`, have one bounded grant, and have empty correction and supersession edges.

The promoted contract says implementation and execution gate only, with no scientific result or claim credit. The authorization schema is closed to extra fields and requires external engineering authorization, a distinct scientific WorkSpec/Candidate, a trusted calibration receipt and lease, an absent output volume, and one execution per lease. The runner's CLI exposes no seed, pilot, retry, resume, overwrite, threshold, or fitting-window override. Its `project` and failed/preflight paths do not construct scientific RNG state or spend a lease; execution requires a separately validated external gate.

Passing this Review grants only exact six-file source custody and the retained static/synthetic software qualification. It grants no execution authorization, official trajectory, scientific RNG stream, persistent scientific output, result validation, empirical BKT or QLRO, temporal power law, task memory, dynamic scaling, persistence, learning, NPD causation, device, metrology, Physical Nursery, Living Mind, safety, integration, capability, or architecture-rung credit. The frozen future resource projection remains a refusal boundary rather than execution evidence: 1,200,844,800,000 simulator site updates plus equal validator replay, 2,401,689,600,000 combined dynamics site updates, and at least 212.58544921875 GiB of phase payload, with no inferred resident-memory or official measured wall-clock ceiling.

## Nonpunch backlog advisories

These are deliberately not punches under the P0-only stopping rule and do not alter `PASS`:

1. **P1 — make the final in-process authority-state census explicit.** The WorkSpec prose says the qualification audits that no science capability or validated execution gate survives. The sealed tests exercise one-shot gate popping, mutation invalidation, and capability revocation, and static inspection shows their manual global-state mutations are cleaned. The outer synthetic-test wrapper, however, does not finish with an explicit assertion that `_ACTIVE_SCIENCE_CAPABILITIES` and `_VALIDATED_EXECUTION_GATES` are empty. A future qualification successor should add those two assertions. There is no evidence of an actual surviving authority object here, and this Candidate authorizes no science.
2. **P2 — make ignored-path residue accounting explicit.** The exact command proves its dedicated `TMPDIR` is empty and Git-visible changes are exactly the six promoted files. `git status --untracked-files=all` still excludes ignored paths, so a future successor should bind an ignored-path pre/post census or execute in a fresh disposable repository copy. The closed run worktree contains an ignored `experiments/lm_core/command_center/__pycache__` control-plane cache, with no evidence that the sealed child command created it; it is not in the Candidate, not scientific output, and does not affect the six exact source seals.

## Attack outcomes

- **Donor/source substitution:** resisted by exact donor commit/tree, six absent-at-parent checks, six byte/hash seals, modes, and Candidate blobs.
- **Scope/topology escape:** resisted by the seven-path content commit, object-only publication, event-only close, clean authority seal, and clean final status.
- **Runtime substitution:** resisted by exact wrapper, executable, CPython, NumPy, argv, and environment seals.
- **Checker/test truncation:** resisted by committed focused receipt, retained untruncated streams, 32/32 marker, 63/63 marker, static 63-method census, and exit zero.
- **Science-seed smuggling:** resisted by exact successful seed census `{424242, 515151}`, static sole-RNG inspection, frozen seed guards, and `execution_authorized=false`.
- **Persistent scientific-output smuggling:** resisted within the bounded claim by disposable-output assertions, exact Candidate inventory, no scientific output path, and `credit: false`; the ignored-path census improvement is retained as P2 backlog.
- **Execution-authority smuggling:** resisted by the closed schema, external two-work gate, trusted lease/calibration requirements, absent-output requirement, guarded capability issuance, and no authorization artifact in this Candidate.
- **Claim widening:** resisted by the WorkSpec ceiling, contract authority string, transcript terminal marker, and this Review's explicit denial of science and capability credit.
