# EP V4 engineering authority envelope `_004` — independent software Review

Verdict: **PASS**

- Work: `lmw2-b13f8fd522b1a0cb78e4d215df30dff0`
- WorkSpec: `aa7ab460f417af3ae2f002f6e4a845b86822ac894239db6c5d4005aaad9f4379`
- Candidate: `f66d57f87a7ac9df074622f3251518560c972947bd15340b9e0fac1b0a2c9d9b`
- Candidate commit/tree: `9d2a530db02844dc36e8cb84ae9f5d845476c14e` / `79db975d84526ea02fa6db03a38c1441e0a6b587`
- Producer: `codex-retention-builder-v1-4`, session `20260822T191747Z-codex-retention-builder-v1-4-72c1ea0e`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T192632Z-fresh-lm-core-software-referee-2c75a23d`

## Ruling

The exact two-path Candidate satisfies the WorkSpec's rung-0, credit-false static-envelope claim. It adds one focused operational receipt and replaces only `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`. The envelope is 6,662 canonical JSON bytes with file SHA-256 `ae824b1baa2aa46dafac32e75ad2406e39520207d083b68ae14fa3d243fe0814`, Git blob `f4606c4e1cab26a774cd91717d74edc09956daad`, and mode `100644`.

The envelope ID is exactly `EP_V4_ENGINEERING_AUTHORITY_004`. Its embedded self-digest is `e541b7d0eaf802ed63ee837efa9bddd759574bd3d8de6f2f5b80bf3bd127e88d`; recomputing V4 JCS over the envelope with only `envelope_sha256` removed yields that exact value. Its public launch-nonce commitment is `11439e5b2184625d35722e2ebdaed0d945b0c21938cf5afba896e2732e4d6d33`. This Review did not locate, read, print, hash, or otherwise access the private nonce reveal.

No P0 evidence-integrity or claim-invalidating defect was found. Under the assigned hard stopping rule, lesser P1/P2 refinements are backlog and do not punch this Review. This verdict grants no Decision, source integration, scientific WorkSpec, nonce reveal, lease, output, RNG use, scientific execution, result, evidence, empirical finding, EP claim, Living Mind architecture rung, Nursery, device, metrology, safety, or capability credit.

## Exact authority and binding rotation

Relative to the `_003` envelope at the clean Candidate parent, the semantic changes are exactly seven locations:

1. `envelope_id` advances from `_003` to `_004`;
2. `envelope_sha256` advances to the exact new self-digest;
3. `launch_nonce_sha256` advances to the fresh public commitment;
4. the source-authority list replaces the lease-v2 repair authority with Work `lmw2-0f698cbb57f89c589515943b0a29998e`, WorkSpec `4daf84db5b05a7aaaae87e8ddcc1cf70bd775a6172a97e2dd824eb55c7ac34cd`, Decision `f3797e169f584414ecbe3f08dc8889fec25afc1c3dbee928fd0cce59f7c8fd8b`;
5. `model.py` binds `4ce222b0de3da5d84d612b6f0fd41a80c0a174f4836c5c06af18e57de86fb50a`;
6. `validate_results.py` binds `f50a172b4a325566638db070cbcf1bb90f662505452a9121e3c5c612a06e5595`;
7. `tests/test_v4_runner.py` binds `4daab069f0cae0c6572eef8929f69939f912b82a8812f4181e575a92f4bf3f52`.

The exact source Decision is complete, cites the independent PASS Review `8f213781af08d469e120b4d90bf2faf30bc8f8cd5986d368825076d4c83c53f0`, and grants only the lossless JCS-safe u63 receipt-preimage repair. Its integration commit/tree are the exact repair Candidate `82631ecdb8bbb9d14a56eb3f5e2448cb2fefe019` / `8d1c2816fe4d843153929aa30c356a6ba754e31c`. The three new envelope bindings equal the bytes currently present in the Candidate tree.

All other envelope fields are byte-semantic equals of `_003`, including schema, claim ceiling, frozen claim ID, execution and seed-use denial, one-shot flag, exact runtime, environment, freeze/prereg/seed/lock bindings, remaining six implementation bindings, failed-predecessor scar, launch policy, output quota, and the two unchanged required source authorities `a78f7dea…` and `0d5c9240…`.

## Candidate and custody closure

The WorkSpec and Candidate semantic identities recompute to their content-addressed filenames. Candidate commit/tree are the declared `9d2a530d…` / `79db975d…`, a sole-parent child of clean canonical parent `e901b2ae9c09fbd50c645cb34dd613f4a9bef914` / tree `e6055de069fdc7ac5c39a980408f97ad2a76c9d7`. Candidate publication is `b4ce78fb47c0f210d232f7bb597685acf9713b3a`; producer closure is `4f10c35181149834fc84b07867d0f63a55be60a4` / tree `66593a176b878e6399190617080aaf7dd6c55f7c`.

The Candidate inventory is exactly two regular `100644` paths:

| Candidate path | Change | Bytes | SHA-256 |
|---|---|---:|---|
| `experiments/lm_core/reconciliation/v2_receipts/lmw2-b13f8fd522b1a0cb78e4d215df30dff0/MINT_EP_V4_ENGINEERING_AUTHORITY_ENVELOPE_004_EXACT.operational.json` | added | 7,399 | `ecf903f87074f31b2d9484c0bb6861b43a4fb85b1a4deea7c11c762dec81e488` |
| `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json` | modified | 6,662 | `ae824b1baa2aa46dafac32e75ad2406e39520207d083b68ae14fa3d243fe0814` |

The affected-closure object check passes with 50 objects, merge state `clean`, and only the expected pre-Review blocker `missing_review:software`; projection SHA-256 is `62737f90641a833acf62402dd088d9fa877e0ec02e089cf38400b2e2e16c1d7d`.

## Sealed validation evidence and proof boundary

The focused receipt binds `MINT_EP_V4_ENGINEERING_AUTHORITY_ENVELOPE_004_EXACT`, argv SHA-256 `f08f25f0ff6f38c5a0610eaf72679910508dca5af5c82f7dcc063d872b6770b2`, exact environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and PASS.

Sealed stdout is 826 bytes / `e2ca4017cdda5815c4f5b64e4c6edf3f4b806773271a5e7c346417dc29521763`; sealed stderr is 788 bytes / `273cda8169e2d71464ca94952e67f6ec202ca43fe1a1acaa2b2c8edf6795f329`. Together they record the frozen hostile checker at 36/36 and synthetic tests at 20/20, while explicitly reporting `scientific_execution_performed: false`, `execution_performed: false`, and `credit: false`.

The operational run passed, published the exact Candidate, stopped activity, committed its handoff, and reports no lifecycle or cleanup errors. The exact two-path delta creates no lease, result output, seed blob, chunk, RunReceipt, scientific Candidate, or publisher record. The envelope itself remains `engineering_authority_only: true`, `execution_authorized: false`, and `scientific_seed_use_authorized: false`.

This independent Review did not rerun the checker, tests, manifest traversal, launcher, RNG, science, or publisher, and did not access the private reveal.

## Attack ledger

1. **Extra path hidden beside the envelope:** resisted by the exact two-path Candidate delta and inventory seals.
2. **Envelope file or self-digest substitution:** resisted by canonical bytes, file SHA, Git blob, and independent V4-JCS self-digest recomputation.
3. **Stale or unauthorized source repair:** resisted by exact complete Decision `f3797e16…`, its reviewed integration tuple, and matching three postimage bindings.
4. **Unintended drift from `_003`:** resisted by an exhaustive semantic diff containing only ID, self-digest, commitment, source-authority replacement, and three implementation bindings.
5. **Private nonce disclosure:** resisted by auditing only the public commitment and never accessing the reveal.
6. **Envelope self-authorizes execution or seeds:** resisted by the explicit false execution and seed-use fields plus the frozen one-shot launch policy.
7. **Sealed 36/20 evidence is misrepresented as a reviewer rerun:** resisted by treating it only as immutable producer evidence.
8. **Static envelope promoted to science or capability:** resisted by the rung-0 ceiling and explicit denial of lease, output, RNG, execution, result, architecture, and capability credit.

Punches: none.
