# EP V4 JCS u63 receipt repair — independent software Review

Verdict: **PASS**

- Work: `lmw2-0f698cbb57f89c589515943b0a29998e`
- WorkSpec: `4daf84db5b05a7aaaae87e8ddcc1cf70bd775a6172a97e2dd824eb55c7ac34cd`
- Candidate: `07536b2102a91112d31a7da5f0b44ae72c1c186f0426438b8d7ee65887834eae`
- Required envelope Decision: `4732a2816ccbfbd8df6a54b88f0addb3c9cd1cfc1560e9324919c88067fd0e06`
- Producer: `codex-retention-builder-v1-4`, session `20260822T173620Z-codex-retention-builder-v1-4-30319ccd`
- Reviewer: `fresh-lm-core-software-referee`, session `20260822T174600Z-fresh-lm-core-software-referee-be620127`

## Ruling

The exact Candidate satisfies the WorkSpec's rung-0, credit-false source-repair claim. It preserves the exact ten-file spent `_003` failed-run scar, adds one focused operational receipt, and changes exactly three source paths:

| Source postimage | SHA-256 | Bytes | Git blob |
|---|---|---:|---|
| `experiments/lm_core/two_slot_delay_covariance_v4/model.py` | `4ce222b0de3da5d84d612b6f0fd41a80c0a174f4836c5c06af18e57de86fb50a` | 25,449 | `2aa29a8dbd0316722248acf23198d8a4b5fd17d9` |
| `experiments/lm_core/two_slot_delay_covariance_v4/validate_results.py` | `f50a172b4a325566638db070cbcf1bb90f662505452a9121e3c5c612a06e5595` | 98,928 | `0dc9586b96270e8d04b050a991e82e31852c16ae` |
| `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py` | `4daab069f0cae0c6572eef8929f69939f912b82a8812f4181e575a92f4bf3f52` | 32,598 | `7cd9fd2040f8e599d49891a2f233c8c4e2a0a51d` |

All three are regular mode-`100644` postimages and are byte-identical to donor commit `09533a02b690d02eb7643049fb21a552499a6523`. No other V4 source, launcher, runner, publisher, authority envelope, preregistration, claim, or seed-manifest path changes.

No P0 evidence-integrity or claim-invalidating defect was found. The assigned stopping rule sends lesser P1/P2 refinements to backlog and does not punch this Review. This verdict grants no Decision, integration, replacement envelope, fresh nonce, lease, scientific retry or execution, result, evidence, EP finding, architecture, Nursery, device, metrology, safety, or capability credit.

## Lossless receipt boundary

`seed_row_receipt_preimage` admits `u63` only when it is an integer but not a Boolean and lies in the closed range `0 <= u63 < 2**63`. It copies the manifest row and replaces only `u63` with Python's canonical base-10 representation of that same nonnegative integer. Thus values above JCS's exact binary64 integer ceiling do not enter the JCS receipt preimage as numbers, while all other row fields remain unchanged. `seed_row_receipt_sha256` hashes that closed preimage through the existing JCS implementation.

The repair does not change RNG input. `ScientificSeedBank.draw` still constructs `PCG64(row["u63"])` from the original manifest integer; only the later `row_sha256` receipt field uses the decimal-string preimage. The independent validator likewise replays `PCG64(row["u63"])` and now verifies the receipt through the same closed digest helper. The source therefore changes receipt representation without changing the manifest value, generator seed, draw count, distribution, state transition, or raw array.

The focused test proves exact integer round trip across all 28,824 frozen rows, includes at least one row beyond the exact binary64 range, and rejects float, string, Boolean, negative, and `2**63` inputs. These statements are audit of sealed producer evidence, not a reviewer rerun.

## Candidate and custody closure

The WorkSpec and Candidate semantic identities recompute to their content-addressed filenames. Candidate commit/tree are `82631ecdb8bbb9d14a56eb3f5e2448cb2fefe019` / `8d1c2816fe4d843153929aa30c356a6ba754e31c`, a sole-parent child of clean canonical parent `bea069bab6a82a68507a018a3b5bf5c4b9bb12ff` / tree `4461790e3ad0464b8e2ce62907d00caf5f18c988`. Publication and producer closure are linear through `13d79252f57475276f109ee8170221bab0cc51f3` to closed tip `804c095a25c55b43091c2414ee092eab78f9023a` / tree `7eb366536ba3463579e02dfba253f94f9b7ad1e4`.

The Candidate delta is exactly fourteen paths: three source modifications, one focused receipt addition, and ten scar additions. The affected-closure object check passes with 46 objects, merge state `clean`, and only the expected pre-Review blocker `missing_review:software`; projection SHA-256 is `e21996c0401533c45beb89c978d3fe55a43eb50d64df1e2def9d71828d409922`.

## Ten-file `_003` scar

The scar contains exactly these immutable files and seals:

| Scar member | Bytes | SHA-256 |
|---|---:|---|
| consumed lease | 1,077 | `800155d7b9b6f757a59718d22847b44f6f6df2ac67a18ce4fb96c0106d760b50` |
| empty chunk index | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| execution start | 630 | `7844b54fd56ecf97ac302dbf9187665ae99ea60eab94c38213089448344e90f0` |
| failed-run scar | 4,128 | `b09d319ac33c9ab8dbff4839e7a5f799aab540c1f2c338c7196829d90add6477` |
| failed runtime receipt | 4,990 | `65d98dc8f033f15c8db9a1cd5d1769719ec8482ff81c5a3159bcfdcf63336776` |
| failed runtime state | 669 | `4445f0a94f30c4994c084dd91e91062cb4eba4a3e9199cba64b12bd1e4d92cce` |
| failed stderr | 161 | `a6f0c73f12694a1692925daf77738430a61dfb72b0d4c4c976b9d7df64d5b098` |
| failed stdout | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| first seed blob | 32 | `575c7d59b42d0b9e418adecd9e7d130fde330015e9d5b6b41cfc6aec85b998cc` |
| failed handoff event | 911 | `f8af40879b4bc79d471818c7b6845702af83f741b452cb23ac84d3daf7c776be` |

The failed-run scar binds the original credit-false `_003` run, its Work/WorkSpec/Candidate and three pre-execution Reviews, closed tip/tree, embedded runtime-receipt identity, spent lease, execution start, empty index, and first materialized 32-byte seed blob. Its proof boundary is exact: one RNG draw was materialized; no chunk receipt, complete corpus, publisher invocation, evidence commit, or RunReceipt exists; scientific credit is false. The repair creates no replacement lease, fresh nonce, result corpus, envelope, or publisher record.

## Sealed validation evidence

The focused receipt is 9,486 bytes / `9c8617d2509f580c5a56f2120d6bb6654629b3d40405db1cddc11002e0f800b5`. It binds `PRESERVE_FAILED_EP_V4_RUN_AND_REPAIR_JCS_U63_RECEIPTS`, argv SHA-256 `9c6ce2aef6f6b1e41e8094b870b89ef3d3104afa62a5794112363ddf5a58aded`, exact environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, and PASS.

Sealed stdout is 945 bytes / `2a7a1daa84bb33717a321e5f26e973c21fe2f186e6d0189e2a1d421e3199bf86`; sealed stderr is 886 bytes / `7e658bd0a3d065ac8d278646ca699355d57f53bd83a331b06fae6fa15ffee58a`. Together they record the focused lossless-boundary test at 1/1, the synthetic suite at 20/20, and the frozen hostile checker at 36/36, with `scientific_execution_performed: false` and `credit: false`. The operational run passed, published the exact Candidate, stopped its activity, committed its handoff, and reported no lifecycle or cleanup errors.

This independent Review did not rerun the checker, tests, manifest traversal, RNG, launcher, science, envelope generation, or publisher.

## Attack ledger

1. **Extra source path hidden beside the repair:** resisted by the exact fourteen-path Candidate delta and exact three-file source split.
2. **Donor or postimage substitution:** resisted by equality to donor `09533a02`, plus exact SHA-256, byte, blob, and mode identities.
3. **Large u63 rounded by JCS:** resisted by converting the validated integer to canonical decimal text only within the receipt-digest preimage.
4. **Receipt conversion changes RNG:** resisted by unchanged direct `PCG64(row["u63"])` calls in both producer and validator paths.
5. **Unsafe type or range enters the helper:** resisted by the non-Boolean integer and unsigned-63-bit gate plus sealed hostile cases.
6. **Producer and validator disagree on the digest domain:** resisted by their shared imported `seed_row_receipt_sha256` helper.
7. **Spent partial run is disguised as evidence:** resisted by the exact ten-file scar, empty index, single first blob, absent corpus/publisher/RunReceipt, and false credit boundary.
8. **Sealed 1/20/36 evidence is misrepresented as a reviewer rerun:** resisted by treating it only as immutable producer evidence.
9. **Source repair promoted to science or authority:** resisted by the explicit credit ceiling and denial of nonce, lease, envelope, execution, result, architecture, and capability credit.

Punches: none.
