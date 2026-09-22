# B16 fresh phase-feedback toy: failed execution, preserved numerical evidence

**Native SOFTWARE Review: FATAL for this Candidate's successful qualification.** The official sole execution exited 1. The complete saved numerical corpus remains inspectable and supports the bounded observations below, but its `completed_unadjudicated`, `all_gates: true`, and `errors: []` fields are not an execution-success receipt. No repair, rerun, retrospective success relabel, or promotion is authorized by this Review.

## Binding and custody

- Work `lmw2-a7252ca2f732e80f02ab403783bff7e0`, generation 0; Spec `e21721ab227e7b85cee22436ba92e0680dc72703540a7d9f725530a587cbcabe`.
- Candidate `5f009ddb79d65c2cddcfb25875a2ca00b9d4b9c3ba8d8ccdadbcbc1f4ac3332c`, candidate commit `190e17e1fccd073b277ab9016a18f44af1d97560`, publication `1714c462b3d0f5240a3d8a8fcc3cdb9c4b302807`.
- Authority `81fd736ab8266741f827eeb05af5b6532100a741`; sole run `20260922T162346Z-83bff7e0-run-rr03-b16-fresh-phase-40879d8b`; exact CLOSED producer `48dc7955fd0076787c49ded93bef4508b972d6f7`.
- Producer actor/session `codex-retention-builder-v1-4` / `20260922T162349Z-codex-retention-builder-v1-4-b5999cda` are distinct from reviewer `fresh-lm-core-software-referee` / `20260922T163106Z-fresh-lm-core-software-referee-cee58972`.
- The clean reviewer checkout was fast-forwarded to that exact CLOSED tip before acquiring the two-path receipt/native-review write lease. No owner code, phase reader, learner, fixture, compiler, proposal solver or trajectory was executed by the reviewer. `saved_check.py` uses only standard-library checking of sealed bytes and arithmetic.

The accepted qualification Decision `cb96fcf7ba14990a08e6bd6dbe0301c7749ffe70851619c31cd25ede7af77f00` is a dependency, not evidence that this separate full command exits successfully. Earlier design/source HOLDs, the terminal budget-chain HOLD and the explicitly user-authorized narrow successor remain preserved in their existing records.

## Fatal finding: final cleanup is not executed successfully

`experiment.py:98` stores `(pc.FREE_BYTES, pc.RSS_BYTES)` in `old`. The unchanged-truth loop at line 150 later assigns integer keys to the same local name (`for old in truth`). At line 205 in `finally`, `pc.FREE_BYTES,pc.RSS_BYTES=old` consequently raises `TypeError: cannot unpack non-iterable int object`. The native traceback identifies exactly that line and failure. The official receipt records `exit_code: 1`, `command_outcome: failed`, `outcome: failed`, and no credit.

Ordering matters: the `finally` block writes the summary, invokes `artifacts.finish()` to write the inventory and close artifact streams, and restores signal handlers before the failing assignment. The exception arises outside the preceding `except` body, so it is absent from `summary.errors`. The final success-style stdout print is not reached. Thus the saved `errors: []` and gate values describe pre-cleanup computation only; they cannot override the outer receipt. The native supervisor separately completed its cleanup and custody successfully, which is not equivalent to application cleanup succeeding.

This defect escaped static source review and the 26-fixture qualification because those fixtures did not execute the complete evaluation driver's terminal path. That coverage gap is preserved, not explained away by the favorable numerical results. Any subsequent code change or new attempt requires separate adjudication/authority; there is no repair in this review.

## What the saved evidence does establish

Authenticated all 239 source pins (unchanged manifest SHA `e15b3d5dd3b88543255c3c58adcbf7c1f0580c12ae28c96c4c26a520aecd85a4`), every artifact-manifest entry, and all 23 Candidate inventory records. Artifacts total 80425267 bytes; individual files are below 32 MiB and the corpus below 192 MiB. All six arms contain 128 started rows, 128 observation rows, 1936 performance queries and eight restores. Independent saved checks reproduce all 768 observations, 11616 performance queries, 48 adapter restores and 576 separate restore queries. Each arm retains the full 912 known-current / 112 unknown-current / 488 in-window-history / 424 expired-history denominator.

Independently checked all saved before/after checkpoint digests and continuity, zero initialization per lineage, tick ordering, attempted-world truth/revision flags and query truth/cohort labels, plus saved restore hashes and answer equality. Digital/B14 inner states match at all 128 checkpoints; frozen/severed inner states also match. Restores are same-process learner/adapter reconstructions with fresh phase-reader child processes, not 48 fresh learner-process restarts.

For all 6752 saved request/response pairs, independently checked the request-field firewall, request/state identity, final f32 phase bits, signed-angle interpretation, tan decode, two-ULP linkage to the actual consumed binary64 score, exact bank-score error, all saved error-audit values and threshold answers. Every evolved response meets 1/64 consumed and reconstructed error limits. Intentional frozen/severed feedback responses are zero; their large exact-score errors are not silently treated as evolved-reader accuracy.

For the treatment's 256 bank updates / 768 bit updates, independently reconstructed the saved cue hashes, checked immediate pre-update bank/request mapping, direction and protected-direction certificates, consumed binary64 identity and nearest-ties-away conversion, integer update/rounding residuals, final saved bank coordinates and target/protected error inequalities. Checked recorded zero-origin 192-operation starts and cross-bank/final endpoint chaining; this bounded review does not independently replay every primitive's operation count. Maximum treatment evolved-score error is `25981044470351/18014398509481984` (about 0.001442), maximum immediate target error `48393/33554432`, maximum protected per-update drift `35/33554432`, and maximum retained correct-label score error `96811/67108864`. Each is within its corresponding frozen finite premise. These checks establish consistency of the saved mechanism observations without executing the mechanism again.

The independently recounted saved answers are:

| Arm | Current / 912 | Window / 488 | Unknown / 112 | Expired / 424 | Full / 1936 |
|---|---:|---:|---:|---:|---:|
| Phase feedback | 912 | 488 | 112 | 0 | 1512 |
| Digital feedback + phase queries | 912 | 488 | 112 | 0 | 1512 |
| Frozen feedback + evolved queries | 225 | 154 | 112 | 0 | 491 |
| Severed feedback + evolved queries | 225 | 154 | 112 | 0 | 491 |
| B14 digital | 912 | 488 | 112 | 0 | 1512 |
| Full-budget KV | 912 | 488 | 112 | 424 | 1936 |

Thus the saved treatment answers are 1400/1400 on current plus in-window history versus 379/1400 for either zero-feedback control, but 1512/1936 on the full census. Frozen and severed are one numerical ablation implemented two ways, not two independent competing learning mechanisms. Their preserved wrong answers can produce zero unchanged-correct loss; that alone is not competence. The saved summary reports all 128 current/history admissions, 32 correct acquisitions, 96 correct revisions and 784 unchanged-correct retentions with zero losses for treatment. Those summary transition aggregates were not separately recomputed in this deliberately bounded terminal review; the raw answers and full census were.

## Resources and accounting limits

Native duration is 357.330253 seconds; conservative resource wall is 357.330265 seconds under 1800. Internal time is 324.09615279198624 seconds under 1680. Native peak RSS is 650690560 bytes; driver observed peak is 743587840 bytes, distinct measurement scopes. Offline target is 90211891 bytes and the reader binary retains the qualified SHA `8d78675a6f42e70a7f88c4c2b65f7d48c506c99084d4a307b06765812e734840`. No Lean/cache build was required. Native streams are untruncated; 1314 child-group quiescence records show zero child return codes and two empty censuses, including the build/version supervision and 1312 reader children. This does not nullify the parent Python exit 1.

Saved posthoc accounting reports verified/reported equality for all 6752 reader records and zero unknown/unverified records. This review authenticates those records and source accounting boundaries but does not independently reconstruct every Rust cost counter, all control update primitives, all transport offsets or every failure-path reservation. No efficiency conclusion is licensed. Evaluator snapshot codec/CPU operations remain explicitly outside primitive counters and inside observed wall/RSS/byte costs. There were no learner refusals in the saved summary; this trajectory does not stress all refusal or external-failure paths.

Strong KV remains the strongest null: it matches all current/window answers, also retains all 424 expired answers, and uses at most 452 checkpoint bytes versus treatment 1152 plus up to 6392 bytes of serialized phase state and paid child execution. No advantage over KV or digital feedback follows.

## Raw evidence preservation and disposition

Byte-identical copies under this receipt root:

- `toy.native.stdout.txt`: 339180 bytes, SHA `5896246a8dd20db7833e1be5d1e1274f03c59b1151adf63d11baeba8726ff58d`.
- `toy.native.stderr.txt`: 1454 bytes, SHA `a0de6c24b1455454b0255fe9e4dfc93b93d3c4f52f78be2e06b9dde18f6d2930`.
- `toy.native.receipt.json`: 4974 bytes, SHA `dbe7d2efeac838afe4f4ff3b2201c6063e85313a36760199b826873dccb24d88`.

The saved observations are consistent with phase-measured feedback driving fresh supervised protected digital updates on this known development corpus. They are not a clean qualified run or independent generalization result. Digital geometry, projection, coupling encoding, clamps and decoding remain; there is no native oscillator plasticity, EP/CLR, physical hardware, transformer, general convergence, infinite learning, scientific/hypothesis/rung/registry/architecture or milestone credit. Conditional Lean results do not certify the failed Python lifecycle.

Recommendation: retain this immutable failed Candidate and its complete numerical evidence; publish a distinct Decision that preserves exit 1 and the above limits. FATAL blocks clean qualification. No new experiment, operational relabel or correction is implied.
