# SH06 independent RESULT review — 2026-09-13

## Verdict and exact target

PASS for the preregistered, finite, ablation-relative causal-memory result only. This is not useful or above-context performance, not transformer reasoning or advantage, and not superiority to strong memory controls. A review that finds nothing is a FAILED review; FATAL was available. The concrete adverse findings below are part of this verdict, not optional caveats.

- Work: `lmw2-1b9640b533bbea6f86a7cb16a5259325`; WorkSpec `06d2991d1f0899462d63bebe3c0f371a2fa9cae3863edca8ac4d9530d1858360`.
- Target native RunReceipt: `85bbc1d40cf714bf55ba1ce9242d83d494f8a1d6e3dd5e711a987d146279a5e3`.
- Actual run: `20260913T010257Z-a5259325-run-sh06-frozen-transfor-742d3b6e`; Candidate `3e20764b23265e6bc1a53dae1059342bb478dcecde09321c271b019e6c98f3ce`.
- Evidence commit `7780cadca1a6a2c4549cbad67b6498df62fa4b25`, tree `d2fc3e0f5d62d262456af42f12ce57615338f5e4`; inspected clean publication `0a17b0ed0b3e1cc7f83d7adc8ca395090327cbde`.
- Executor `foundation-ci`, session `20260913T010300Z-foundation-ci-060a5b49`; reviewer `fresh-lm-core-contract-referee`, native role `result_reviewer`, packet role `referee`, session `20260913T025458Z-fresh-lm-core-contract-referee-8ff4c988`.

The reviewer shares independent context with earlier contract/prereg/software reviews, but did not author, produce, execute, repair, or tune this scientific run. This review independently reads saved evidence and rederives arithmetic; it is not an independent experimental replication. No model inference, learner replay, seed generation, tests, compiler calls, or retry was performed for this review.

## Custody and scope authentication

The run finished exit 0 without timeout, lifecycle error, or truncation, from 01:02:57.893299Z to 02:38:01.931477Z, native duration 5704.037748 seconds, within the unchanged outer 14400-second and internal 14000-second limits. The previous readiness refusal and prior failed engineering/formal attempts remain historical evidence; none was replaced by this success.

I independently hashed all 45 receipt-bound inputs/outputs plus the sealed manifest and matched saved output bytes to the evidence commit. All 32 source pins match authority commit `013efec4a96dbe7515e7b368836f19c86690e9b1`. The publication delta contains only result/claim/receipt/native publication and executor handoff custody, not source changes. The eleven-file corpus is 46,368,932 bytes, regular single-link files sealed 0444, within corpus and per-file bounds. Claim, COMPLETE, output manifest, result, fixed binding, and native receipt identities agree; source/result credit fields remain false pending adjudication.

Evidence locations, relative to the inspected checkout:

- Corpus: `experiments/lm_core/results/sh06_frozen_transformer_hybrid_v1/governed-v1/`.
- Published operational receipt and streams: `experiments/lm_core/reconciliation/v2_receipts/lmw2-1b9640b533bbea6f86a7cb16a5259325/scientific-results/20260913T010257Z-a5259325-run-sh06-frozen-transfor-742d3b6e/`.
- Native target: `program/living_mind/work_objects/lmw2-1b9640b533bbea6f86a7cb16a5259325/run_receipt/85bbc1d40cf714bf55ba1ce9242d83d494f8a1d6e3dd5e711a987d146279a5e3.json`.

Selected independently verified corpus SHA256 identities:

| File | SHA256 |
| --- | --- |
| events.jsonl | ec78890b148209c364869cd820e536dac24c0b90d346dcb0dcf79f69afe5e434 |
| routing.jsonl | 81706ce5f6ac06e527523515ff6eefcc84f06d97b6edef9e39ed877eb6067397 |
| trajectories.jsonl | b6f913864bc4eb850c2f7c10ae6f97161c2e1851c9255fdf39bbb4849d5004f4 |
| inputs.jsonl | 3249b69cc076b3c7ffdff2a034b19587f90d84f164684db3234a108cf3c460ac |
| accounting.json | 2572d7ae9d7deae57166aff30487b69a46b6a2a830450848274d18a4668f83c5 |
| findings.json | e0f220260e18e8598b07acf6651bc892623888d03eb98251051970dfa126aaa5 |
| result.json | 23a5370e6e81e8c1f646a79d328ea9343ea2b99ac021764073c6d6d703756dd2 |

The accounting hash in the table is checked against the actual bytes as part of final report preparation; immutable native receipt bindings, rather than narrative labels, identify the files. Published operational receipt SHA256 is `bd4047191f0e452936d87c2759fd622f221a9a427373b0e77e71f9244976d8b8`; publisher-manifest SHA256 is `aa97a633fe1fc467b323fffeb44bf6a2a0434f38cb2878a2147d36952d69852d`. The published receipt/stdout/stderr equal the raw common-directory archive. All 513 worker stderr files match their accounting entries: 512 memory streams are empty, and the model stream contains only weight-loading progress.

## Independent numerical attack

Independent stdlib-only code used JSON, exact rational arithmetic, address sets, and saved rows; it did not import the author's metrics, result validator, runtime, or model. Truth was reconstructed from the four Boolean worlds and the specified changed-A boundary, not copied from reported correctness. Scores were independently converted to decisions using strict RIGHT-greater-than-LEFT, and all scores were finite. There were no observed abstentions.

The complete unique routing census is 32,256 rows (32 lineages × 9 arms × 14 boundaries × 8 points). The complete trajectory census is 17,280 rows, with actual next cells derived from prior actions, reached-cell/actuator ticks checked, and all denominators retained. All 72 arm/boundary/horizon summaries match independently reconstructed per-hop and all-correct fractions. The 1,600 saved input addresses, declared tape sizes, ASCII address recipes, and row tape hashes match the input inventory; no seed or tape was regenerated.

Every boundary/cell metric, acquisition, unconditional revision, pre-change rescoring, retention metric, exposed-arm score, contrast, all 32 lineage vectors, vector ranges, and descriptive flag matches the independently derived exact numerator/denominator and reported float. This is a full finite-census check, not a selected example or a call to the author's acceptance function.

| Exposed arm | Correct / 2944 | Accuracy |
| --- | ---: | ---: |
| treatment / transformer bypass | 1434 | 717/1472 = 48.709239% |
| reset / no-learning | 1402 | 701/1472 = 47.622283% |
| whole-memory scramble | 1382 | 691/1472 = 46.942935% |
| context only | 1472 | 50% |
| lookup / recurrent | 2944 | 100% |
| unchanged-world twin | 1543 | 1543/2944 = 52.411685% |

Treatment acquisition A and B each improve by 1/64 (1.5625 percentage points). Unconditional changed-A revision improves by 9/128 (7.03125 points), from pre-change predictions rescored on the new truth at 57/128 to final 33/64. These are above the frozen 1/128 threshold without conditioning on successful acquisition, mismatch permission, or a favorable history.

Exposed treatment contrasts are +1/92 against each reset/no-learning arm and +13/736 against full-memory scramble. However, they are −19/1472 against context and −755/1472 against lookup/recurrent. The finite per-lineage reset/no-learning contrasts range from −3/46 to 5/46: improvement is not universal. Scramble contrasts range from 0 to 5/46. Strongest-memory contrasts range from −17/23 to −13/46: treatment loses in every lineage. Bypass contrasts are identically zero.

Routing A retention after B is exactly zero loss, all B retention boundaries 4–13 have zero loss, and all boundary-2/current-checkpoint-to-boundary-3 restart decisions agree. These are preservation findings, not high accuracy: final B accuracy is only 15/32.

For treatment at final boundary 13, per-hop/all-correct fractions are 27/64 and 27/64 (horizon 1), 37/64 and 21/64 (2), 151/256 and 3/32 (4), and 273/512 and 0/64 (8). At horizon 8 the context arm succeeds on 24/64 complete trajectories and lookup/recurrent on 64/64. No complete long-trajectory utility is demonstrated by the treatment.

## Event, restart, and frozen-model attack

The separate structural audit covered all 53,888 events and matched all 49,536 routing/trajectory read signatures, including bypass reads sharing treatment state. It checked 256 lineage/arm groups and their complete start/acquire/checkpoint/restart/query/observe/advance/close grammar, read purity, pre-query/observed-outcome separation, counters, coordinate bounds, current five-byte encoding/decoding, and restored control defaults. The checkpoint is the current boundary-2 state, not an old favorable state. All 256 restarts use distinct fresh process identities; all 512 process segments close with exit 0. B coordinates remain protected through the later A-revision interval. No-learning/context memory remains zero.

Permissions match the recorded own prediction versus actual observed outcome. Treatment receives mismatch permission in 16/32 lineages, but the unchanged-world twin also does in 16/32. Therefore this is not a reliable change detector. Recorded saturation rejects 32 treatment proposals and 96 twin proposals; successful retention does not imply unbounded capacity. The audit verified event ordering and exact stored state/counter consistency, not an additional execution of stochastic updates.

The six actual model plant decisions copy every available memory bit. All saved scientific model scores match the corresponding measured plant scores; unavailable context selects RIGHT. Across 961 inference batches (each at most 64), 44,038 decisions plus the close request are accounted for. The actual model loaded and performed inference, with all batches and final checkpoint carrying identical parameter/buffer digest `d010d402e879d3fb8fd1d3110c6f2798ff9af237d712967456abfae5490175df`. Model and all memory subprocesses terminate cleanly. Model inference batch time sums to 5480.097773540998 seconds; this run does not establish a low-latency real-time system.

Concrete metadata limitation: `accounting.runtime_lock` retains provisioning-time `model_loaded:false`, `model_inference:false`, and `scientific_seeds:false`. These are historical provisioning snapshot fields, not current-run status. Actual plant outputs, 44,038 decisions, model process accounting, and raw weight-loading stream establish that this scientific run did load/infer. I did not alter those bytes or misreport them as a no-inference run. Parameter checks are cooperative software evidence under the pinned source/environment, not hostile-process attestation or an independent model replication.

## Interpretation and disposition

The saved finite composite flags for acquisition/revision, three memory ablations, retention, restart, and expected relay are supported. `strongest_memory_comparator_advantage` and `transformer_advantage` are false and must remain false. There is a small measurable causal contribution from evolving external memory relative to its ablations; the transformer faithfully relays that memory without weight updates. The experiment's stronger controls decisively prevent interpreting this as an advantage of oscillatory memory or a useful hybrid architecture.

This remains one fixed two-cell, binary-world, finite seeded census. It does not show new semantic routing, internal hidden-layer coupling, continual natural-language learning, general intelligence, population confidence, hardware dynamics, or universal/infinite learning. The trajectory actuator is software target-and-hold, not evidence of the continuous physical servo theorem. Historical SH01–SH05 formal-reference acceptance and the 399-row translation qualification retain their exact tiers; neither Lean's joint 87/256 probability nor any every-history guarantee is an empirical result of this run.

The exact RunReceipt may proceed to a distinct evidence adjudicator with these positive and contrary results inseparable. This Review itself does not issue a Decision, alter hypothesis/rung/architecture state, merge main, authorize another trial, or declare all of SH06 complete.
