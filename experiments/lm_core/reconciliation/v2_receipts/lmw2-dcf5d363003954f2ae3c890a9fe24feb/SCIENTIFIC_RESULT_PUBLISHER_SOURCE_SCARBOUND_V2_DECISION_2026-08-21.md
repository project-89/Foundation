# Scientific-result publisher source qualification — Decision

Disposition: **COMPLETE**, bounded receipt-only qualification

Work: `lmw2-dcf5d363003954f2ae3c890a9fe24feb`  
WorkSpec: `8898aba4921f6105b67f50d6be60a8975b025bc0ac3f572491128a0d79ccacb8`  
Candidate: `f31c76d53f5742dc23d426528e72c6b412b1804fe3b6cff3d2ff29fae5b03740`  
Software Review: `0d06fe7c6f052f33f67a88118d541cc48abeb2089ceb9097a295586394c12f68`

## Ruling

The exact Candidate earns the WorkSpec's single rung-0 claim: receipt-only source qualification of donor commit `c2946ec063d1c5b648d5a72056d3856a9bfaf788` / tree `4125044a66243eaecc1761572410ae9bb840dd90`. The donor is the direct child of `f0664611d7a13fc813ef6283f8686b74ad063e6e` / tree `1eae176314cbaf915fe9b32f0d7cbc7963e413e1`, changes exactly twelve registered regular files, and reconstructs to compact-inventory SHA-256 `c6f1be1e8aff8a6ffdf042b9de70bd51a540097104a8b404f9c5fef24ae2c98d`.

This Decision does not install that donor. The Candidate's integration identity is only its one-path operational-receipt commit `3b31cf3296a8c98033291bc9e2b94b5748b4a8d9` / tree `c09f38e5caa6048e7cd30184e59e7a669f455123`. Canonical publisher source remains at the registered preimages, and both donor additions remain absent.

## Sealed evidence

The WorkSpec, Candidate, and PASS Review independently recompute to their embedded object SHA-256 identities. The Review branch is closed cleanly at `f54f82cc8df652baae256f9a15f43e3e42f5744e` / tree `4aab3114cf13756256309d9abec6372fa97447dd`; object validation reports three causal objects, `decision_pending`, no blockers, and exact causal digests.

The Candidate changes only `QUALIFY_SCIENTIFIC_RESULT_PUBLISHER_SOURCE_EXACT_SCARBOUND_V2.operational.json`, 8,683 bytes / SHA-256 `6f0f5d8eea263e37e811f0f2f4d5bb78531ef28dde5a5ed6c4824108a2475252`. It binds environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit 0, and `passed: true`.

The retained operational record has semantic SHA-256 `cb6f356f68cf211d319dffb69d661d849bdf29461d562c620f99cd4ae8b8e05d`; its on-disk receipt is 10,683 bytes / `70da9de185cf6c991a9f8704c3561244e389398d0e7a79a1f127d2fa5b302e35`, and terminal state is 704 bytes / `6cedd6f845617406cf35abc89b666afba185e5d1461e8dfbfef15168ad8264d3`. Outcome and command outcome are `passed`; lifecycle and cleanup errors are empty; custody handoff is committed; final Git state is clean; `credit` is false.

Captured stdout is 898 bytes / `b9e8cac1677a440c10be51e711251e1da97a09def1e6a2b6c49d9ef7a2a0ed89`. Captured stderr is 18,516 bytes / `1a252ddeca52c7769055f70ff70e173ed1cdf73762a6d61346dbf8b04496fb39`. Both are untruncated. The sealed transcript contains exactly 92 `... ok` records and terminates with `Ran 92 tests` and `OK`. No test, suite, experiment, or scientific seed was rerun during Review or Decision.

The exact donor postimages, all mode `100644`, are:

| Path | SHA-256 | Bytes |
|---|---|---:|
| `experiments/lm_core/RESEARCH_RUNTIME.md` | `ac70852108a087ec80c4121760d5a0f4baeb576ee94eb418684429de73688b3f` | 9,770 |
| `experiments/lm_core/command_center/research_executor.py` | `0944c4a06bbc8c8ce8f4bbffe2f7682e0a244aaf2e58cac346e0e125aebcb341` | 44,695 |
| `experiments/lm_core/command_center/research_registration.py` | `54ff8ccaf7f21bb12649550c0b9b0bbf81c87b16093579e58c4b65c7c8454abe` | 17,469 |
| `experiments/lm_core/command_center/research_runtime.py` | `e34c98a34801b53eb79cdcb92d21cd5fda8ff1f111aabb5c04f17c44d7188b6c` | 36,951 |
| `experiments/lm_core/command_center/scientific_result_publisher.py` | `011c2df3fc8cabf313f3e5f274cbfb0d778f0162999c479a223085ec3960a059` | 118,404 |
| `experiments/lm_core/command_center/work_objects.py` | `19e4b8ad4aa9d4116396416cad2b6f97c3de78b0a393c9aa8d6cdd97fa72b7a9` | 122,322 |
| `experiments/lm_core/tests/fixtures/work_objects/run_receipt.valid.json` | `050d17de803b58e6c4432c0cf80709409e0651a58934366ee584bcb6a75c9d53` | 2,766 |
| `experiments/lm_core/tests/test_research_executor.py` | `a520cec52d4e012d4b46780ef486d7685626ff45446affd983960a62c84b1055` | 17,054 |
| `experiments/lm_core/tests/test_research_runtime.py` | `64e31ab18d811589de69a2f314e2f3913dddc31addb4ed8ca8e6e594d8e227d5` | 32,931 |
| `experiments/lm_core/tests/test_scientific_result_publisher.py` | `88508e72b695968e8838bd66fb1ae19effc84e9b130a8d4b12fb9ea329f51380` | 43,105 |
| `experiments/lm_core/tests/test_work_objects.py` | `54a93f32ad309fcff7428e0273d856bad4593949a895636ddf1f2880f9c2e11c` | 62,244 |
| `program/living_mind/run_receipt.schema.json` | `a228da5a34a707b1f55835e7b03949053f5afef0fb1ca09df0d233825dc11715` | 8,261 |

## Scar and stopping rule

The failed predecessor is preserved rather than retried: Work `lmw2-79c0c4b9e2be8ffbea29c38ff75e659d`, WorkSpec `a5d0c1b4c3f1b939d673b7cc25d613f5eb2c87d024eff1b6fe66e5d6b23f4953`, run `20260821T143635Z-f75e659d-qualify-scientific-resul-3d873b6c`, semantic receipt `e34805838e552074606c269a1ab4e30a50c3a565663309ff8fdf0665dd7aac7a`, and closed tip/tree `d19c410ade4368090ef23ae271bf82116e9891e8` / `40b06da4748560055d40356a3f8d327adcf71c41`. That attempt failed before session or command with `custody_error` / `launch_error`, Candidate `not_attempted`, and null exit code. The successor used the packet-authorized builder `codex-retention-builder-v1-4` in a genuinely new Work.

Under the fixed stopping rule, only P0 evidence-integrity or claim-invalidating flaws punch this Decision. Independent software Review and Decision audit found none. Any lower-priority hardening or source-integration work stays outside this closure.

## Explicit ceiling

This Decision grants no canonical source install, activation, cutover, source-authority mutation, scientific execution, official scientific RunReceipt, seed instantiation, result, EP authorization, experiment, empirical conclusion, safety claim, promotion, integration, Nursery claim, Living Mind claim, architecture-rung claim, or capability credit. It does not certify the donor for production use beyond the exact receipt-only qualification above.

A distinct activation-aware Work, independent Review, and Decision consuming this Decision are required before canonical source can move. Scientific execution and result publication remain separately governed after that.
