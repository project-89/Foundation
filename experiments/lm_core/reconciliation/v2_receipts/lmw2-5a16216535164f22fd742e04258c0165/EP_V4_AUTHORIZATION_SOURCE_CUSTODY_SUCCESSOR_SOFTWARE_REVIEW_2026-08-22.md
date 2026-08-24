# EP V4 authorization-source custody successor — independent software Review

Verdict: **PASS**

- Work: `lmw2-5a16216535164f22fd742e04258c0165`
- WorkSpec: `9668e0d19aeaeb2ab300b7907e693f2a159cf6e8d24472cddefd41241421f039`
- Candidate: `cc7063060b77223b781618c7a25b04105d76393ae460102a5ff34e991b14f08e`
- Required runner-repair Decision: `e0c63b8f577f656244224c46cc6b9dbacff2bbde8273e204fcd15365dd1c0e82`
- Producer: `codex-retention-builder-v1-4`, session `20260822T104434Z-codex-retention-builder-v1-4-6e906e65`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T104946Z-fresh-lm-core-software-referee-ad531d4b`

## Ruling

The exact receipt-only Candidate satisfies the WorkSpec's rung-0 source-custody claim. It introduces no scientific source change and binds exactly these five governed authorization-source postimages:

| Governed path | SHA-256 | Bytes |
|---|---|---:|
| `experiments/lm_core/two_slot_delay_covariance_v4/README.md` | `8019c1a06a3cdf58070b0b594ae0dcaaba8a6a9352551162b103b755cf14d692` | 7,103 |
| `experiments/lm_core/two_slot_delay_covariance_v4/common.py` | `af6edcd7d804d9d923b86265b45fc8cd4608dd0e0b64d9635bc8b34785443e04` | 65,984 |
| `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json` | `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e` | 7,404 |
| `experiments/lm_core/two_slot_delay_covariance_v4/runner.py` | `ed1c939f7dc6bc2438577d33d80a1fefd8d8b313250be870dc01927b5d1ccc4b` | 55,476 |
| `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py` | `0354b754abe7c4d77359d52044a6a82a5053f14835ddf1faf776827d2b19ccda` | 27,257 |

Each file is a regular, single-link, nonsymlink mode-`100644` file. Every byte identity is equal at exact clean Candidate parent `1b1e4b19e480df2761f832cd4fca9de887a33a5d`, Candidate commit `bbe795c52595aa3e3e731f8db57f990cbf165fbe`, and closed tip `40121425bdb760c1231a749086f5c109ed671ae7`. The source delta is exactly zero.

No P0 evidence-integrity or claim-invalidating defect was found. Under the assigned hard stopping rule, lesser P1/P2 refinements are backlog and do not punch this Review. This verdict grants no Decision, source integration, engineering-envelope replacement, lease, execution, seed use, scientific result, empirical conclusion, safety, Nursery, Living Mind, architecture-rung, or capability credit.

## Mandatory later-Decision scope

A later Decision may grant this Work only if both its narrowed write scope and its claim-grant write scope preserve the WorkSpec's exact source-custody boundary. Excluding the required receipt directory, the source-path subset must be **exactly** the five paths listed above: no omission, no substitution, and no additional source path. In concrete terms, its write scope must retain the receipt root `experiments/lm_core/reconciliation/v2_receipts/lmw2-5a16216535164f22fd742e04258c0165` plus exactly `README.md`, `common.py`, `execution_authorization.schema.json`, `runner.py`, and `tests/test_v4_runner.py` under the V4 source directory.

In particular, inheriting the predecessor Decision's narrower runner-only write scope would fail this successor claim. The purpose of this Work is to qualify the complete five-file loader boundary, not merely the repaired runner.

## Candidate and closure custody

WorkSpec and Candidate semantic digests recompute to their content-addressed filenames. Candidate commit/tree are `bbe795c52595aa3e3e731f8db57f990cbf165fbe` / `af3c5c261e3523d2470d31c41ccaf52dd2c11c53`, a sole-parent child of clean canonical parent `1b1e4b19e480df2761f832cd4fca9de887a33a5d` / tree `e9a743329cb71e20ab6b4d22fc04b942f1434b80`.

The Candidate changes exactly one path: the focused operational receipt. Its sole content-inventory row matches exact mode `100644`, blob `1388e52db3320d25915f9129ea2fe93ac943aa94`, 4,259 bytes, and SHA-256 `0699dbc8f114934ec0549e4d8d994fb2050626f79ad2a19015b8e34734b614f9`. None of the five source paths appears in the Candidate delta.

Publication and closure are linear: Candidate `bbe795c52595aa3e3e731f8db57f990cbf165fbe`, Candidate-object publication `8cad498a2e5329e0bad06d95ddf23e60232b24b9`, then clean producer handoff at `40121425bdb760c1231a749086f5c109ed671ae7` / tree `6c4e081f526963f90f621e2e166bbf45adf901ad`. Handoff `20260822T104542Z-LM-CORE-RIG-handoff-6359a5f51d2d` binds content SHA-256 `6359a5f51d2d9b5fb2c57ec5f10fb07dfc84fa372b35f43c7cf0b245dee25b5d` and reports no dirty paths.

Affected-closure validation passes with 30 objects, exact dependency binding to runner-repair Decision `e0c63b8f577f656244224c46cc6b9dbacff2bbde8273e204fcd15365dd1c0e82`, merge state `clean`, and only the expected pre-Review blocker `missing_review:software`. Next role is `software_reviewer`; projection SHA-256 is `c6d100db6073e48c5837c1596e43b05935aeedab61e26157277d244b478d0aad`.

## Predecessor authority

The predecessor Decision recomputes to its content-addressed identity. It is complete for Work `lmw2-58dd74f4dfc9e50b0dd00170f890c105` / WorkSpec `7cb537fc8248d440d59a7ea559ba8983cab6fea6571c5dfe55a183bf294dbfa5`, and integrates exact runner Candidate commit/tree `c43f645775cd3497270d1b5248f46c2bb1cf06e0` / `c1d98e3bd1c0933ffbf3a33a57e02730477362bb`. That integration is ancestral to this Work's clean parent. The successor WorkSpec binds this predecessor tuple exactly.

The predecessor Decision qualifies the reviewed seven-line local-import bootstrap only. Its runner-only write scope is valid for that predecessor but is deliberately insufficient for this five-file successor, hence the mandatory later-Decision scope rule above.

## Sealed execution evidence

The focused receipt is 4,259 bytes / `0699dbc8f114934ec0549e4d8d994fb2050626f79ad2a19015b8e34734b614f9`. It binds command `VERIFY_EP_V4_AUTHORIZATION_SOURCE_CUSTODY_SUCCESSOR_EXACT`, argv SHA-256 `cd15f1e07b5db8c6b507f1452efd97e930b13b28ef9e033688cf9f996ac5243b`, environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and `passed: true`.

The retained operational receipt has semantic SHA-256 `0ff8208870cd6f1ccafcaf94b73c197e0c21df231529e28fd7274e4a1bcf2e2a`; its exact file is 6,763 bytes / `4e648a22fb70893e5d842331e1986dcb77ad4635b2b358a65dbccbb3c3d85c31`. Terminal state is 700 bytes / `5a55c581374741447185fbc756cf847adcc5d4140f48ddcce2633e34c805760f`. Outcome and command outcome are `passed`; Git status, lifecycle errors, and cleanup errors are empty; activity stopped, handoff committed, and `credit` is false.

Captured stdout is 151 bytes / `d5753a218fbe833c9736b341a6d3a09dde71a49dade0f57fd42f4902a4561147`. Captured stderr is empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; both streams are untruncated.

The sealed command required all five exact file identities, the complete predecessor Decision, 28,824 manifest rows with digest `b824ff567100f4bb357c3b88c3c184fb7f62eca4d950bd9b0c10107b52ab7af3`, 36 hostile mutants rejected, `scientific_seed_instantiated: false`, and the frozen 18-test runner suite passing. It then required a clean repository and absent V4 output and lease roots. This Review did not rerun the command, static checker, hostile matrix, tests, launcher, science, RNG, or any seed.

The entire output root `experiments/lm_core/results/two_slot_delay_covariance_v4` and lease root `experiments/lm_core/execution_leases/two_slot_delay_covariance_v4` remain absent in the closed worktree and Git tree. The scientific execution Work still has no Candidate object. No evidence path records an RNG instantiation, output, lease, result, or scientific credit.

## Attack ledger

1. **Receipt-only Candidate hides a source mutation:** resisted by the exact one-path Candidate delta and zero diff over all five source paths.
2. **Five-file byte substitution:** resisted by parent/Candidate/tip SHA-256, bytes, mode, regular-file, nonsymlink, and single-link checks.
3. **Predecessor authority substitution:** resisted by exact Decision digest, Work/WorkSpec tuple, complete disposition, integration commit/tree, and ancestry.
4. **Receipt or custody substitution:** resisted by focused and retained receipt seals, semantic digest, linear ancestry, untruncated streams, and clean handoff.
5. **Sealed 36/18 evidence promoted to a rerun:** resisted by treating it only as immutable producer evidence; the independent Review executed no test or scientific command.
6. **Source custody narrowed back to runner-only:** resisted by the explicit later-Decision requirement that the source subset remain exactly all five governed paths.
7. **Engineering custody promoted to science:** resisted by absent output root, lease root, scientific Candidate, RNG, seed execution, result, and credit.

Punches: none.
