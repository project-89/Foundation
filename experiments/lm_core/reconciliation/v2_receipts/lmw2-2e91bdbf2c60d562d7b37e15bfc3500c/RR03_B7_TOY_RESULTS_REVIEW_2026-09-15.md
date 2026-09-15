# RR03-B7 six-arm toy SOFTWARE/results review — 2026-09-15

**PASS for faithful, complete negative development evidence; not an efficacy pass for protected admission.** A review that finds nothing is a FAILED review; FATAL remained available. The tested guards largely refused learning, and exact KV outperformed every bank on these fixed cases. Reviewer fresh-lm-core-software-referee is distinct from author/producer, with disclosed shared prior source/formal review context. This review used only saved bytes and independent standard-library arithmetic: no sampler, model, learner replay, tests, compiler, source changes or main movement.

## Binding and completeness

Work `lmw2-2e91bdbf2c60d562d7b37e15bfc3500c`, generation 0 Spec `4d0f3104049b73631395e20330d1583a4ad5d77a7ae8c78517ab8f9549d08781`; Candidate `8c6c2a42f6f7baf217892de6f964341911643866a41a0378a2cb47b5a85f458e`, commit `fb1bf829504d1c67c51ffc0ae83a7a02b2d90b52`, tree `cb4ba797ac5f86d7c070d0bca4b849e5e8a15aa7`. Publication `9ba43da4bcd1c089edc49a1ed283e015d16a66de` precedes closed producer `c767e9922166863bf93e7fae449e9ff3f3cc04fc`, tree `69204ad11265cbe2b6f6f9c3a50239de4aa5ca0f`. Reviewer fast-forwarded to that clean closed ancestry before its narrow lease. Candidate contains exactly three artifact files and one focused receipt; all 151 source pins remain exact. Accepted source/formal Decisions and all earlier failures remain unchanged.

Sole run `20260915T192533Z-bfc3500c-run-rr03-b7-six-arm-prot-826970ff` passed exit 0. Native duration_seconds 1190.887471 (resources.wall_seconds 1190.887481), CPU 1181.911865 seconds, peak RSS 634,257,408 bytes; timeout 5400 seconds, inner soft boundary 5280 seconds, 20 GiB disk floor, 16 MiB streams, 64 MiB artifact cap. No cleanup/lifecycle/truncation errors, no retry, no model calls and no Lean cache operation. Raw receipt is 4,855 bytes, SHA256 `9cc250bbaade0fde42db055f62299bfdc9fc238c2cf8f67a916e6767d08ff153`, internal identity `c250b737cad062935f9cd18f2b7c1f3f0c4994e5f4f67f2bef8aa9bbe85bdbc9`. Full stdout is 38,772 bytes, SHA256 `f6d7b374c7a40a4b0b86b219f84d1a31ab92a6c35a083027109db0a0316b0f7a`; independent parsing matches all 624 consecutive progress identities. Stderr is empty, SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

Artifact prefix: `experiments/lm_core/substrate_hybrid/rr03_b7_protected_write_v1/artifacts/admission_v1/`. Manifest: 216 bytes, SHA256 `3f00104e863407289ccba81dc43850fbbf4209ecba52045d99c356beb0720980`. Rows: 22,788,625 bytes / 62,870 JSON records, SHA256 `ea814135b741c403df9ceaefa72436c88d5f9bea787de2a1ccf2afcbb089c8d0`. Summary: 5,478 bytes, SHA256 `ede7d6f11745d606a72e78c9ecd806863372b4ee57fa214de9fe2946d129c365`. Focused receipt: 2,287 bytes, SHA256 `8f65d92a914c64117f29f09c6f151506bf6be167973956334207bdf4118e5c92`. Hashes, Candidate inventory and manifest agree.

## Independent saved-data reconstruction

The full corpus contains exactly 624 unique started/completed chains: 288 observations and 336 queries across six arms and two cases, each arm/case receiving 24 observations and 28 queries. Independent byte decoding verifies checkpoint hashes, successive chains, query purity, complete candidate commit or byte-identical rollback, admitted clocks and actual ring suffixes. Every operation stays within 16,384 persistent bytes. These are same-process canonical restores, not fresh-worker restarts.

Independent arithmetic reproduced 1,440 saved bit-write means and signed changes, 4,643 read classifications/residuals (including the knownness gate), 6,768 post-observation state means, all 320 structural damage fractions and guard decisions, all 576 final target thresholds, and 352 unchanged-support protections. The full known non-target protection census and six targets are present without short-circuiting. Checked feedback schedules, endpoint/proposal/byte costs, generated-tape counters, all cost totals and all cohort summaries agree. Truth is reconstructed from the public saved observation history; evaluator means do not enter the bound admission code. No random tape or learner transition was regenerated.

## Complete outcomes

Each arm has 56 scored queries and 48 attempted observations. “Current” below includes the eight immediate queries plus 32 later non-box current queries; protected box and historical queries retain separate denominators.

| Arm | All /56 | Current /40 | Protected /8 | History /8 | Admitted /48 | Endpoints | Max checkpoint bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| base8 | 37 | 33 | 3 | 1 | 48 | 90,415,104 | 836 |
| guard8 | 4 | 4 | 0 | 0 | 3 | 86,106,112 | 836 |
| base24 | 44 | 36 | 6 | 2 | 48 | 94,568,448 | 939 |
| guard24 | 0 | 0 | 0 | 0 | 4 | 92,135,424 | 939 |
| reject8 | 0 | 0 | 0 | 0 | 0 | 81,395,712 | 836 |
| exact KV | 56 | 40 | 8 | 8 | 48 | 0 | 518 |

Per-case all-query scores are base8 22/28 and 15/28; guard8 0/28 and 4/28; base24 21/28 and 23/28; guard24 and reject8 0/28 in each; KV 28/28 in each. Descriptive factorial contrasts: guard8−base8 = −33 correct answers; guard24−base24 = −44; base24−base8 = +7; guard24−guard8 = −4. These are fixed-case outcomes with independent unequal random work, not population estimates or a matched-randomness experiment.

## Findings that constrain acceptance

**P1 — protected admission failed to acquire useful memory in this trial.** Guard8 admitted only 3/48, guard24 4/48. Guard8 rejected 9 observations for targets alone, 13 for protection alone, and 23 for both; guard24 rejected 8 for targets alone, 21 for protection alone, and 15 for both. Thus neither “protection alone caused every refusal” nor “all writes failed to learn their own bits” is supported. All 89 rejected guarded observations nevertheless had positive exact truth margins immediately after each individual bit write; whole-candidate target slack and protection remain different requirements. Rejection preserves state, but preserving nearly empty state is not successful learning. Paid reject8 makes that failure mode explicit.

**P1 — a larger address horizon does not ensure readable history.** Base8 historical queries comprise 1 correct, 3 available-but-wrong and 4 evicted. Base24 has all eight addresses available but only 2 correct and 6 wrong. Each guard and reject8 has eight historical misses because the relevant observation was never admitted, not because it was evicted. Actual decoded admitted-slot histories establish this distinction. The inherited cost field `record_evictions` is zero even for base8 ring replacement; it is not an actual ring-eviction census and must not override the decoded evidence.

**P2 — the formal error premise is not universal observed runtime evidence.** Independent exact-mean comparisons find 0/320 old-state guard reads but 2/576 final target reads with absolute sample error greater than 1/64. The fixed two-error reserve therefore cannot be described as an empirically universal confidence guarantee. Conditional mean arithmetic is not a validated PRG law, independence proof or optional-stopping bound. The accepted B7 theorem remains conditional and does not promise truth or sustained progress.

**P2 — rejected work is real, and generated bytes are not consumption.** All candidate work remains charged when discarded. Primitive `admitted_proposals`/`changed_coordinates` count candidate-level activity, not transaction commits. In arm order base8/guard8/base24/guard24/reject8/KV, generated bytes are 5,548,621,824 / 5,603,180,544 / 5,552,603,136 / 5,617,336,320 / 5,541,986,304 / 0; used training bytes are 1,514,668,032 / 1,382,547,456 / 1,585,446,912 / 1,476,919,296 / 1,358,954,496 / 0. Summed compute-plus-trace seconds are approximately 234.343 / 230.277 / 238.507 / 235.623 / 224.332 / 0.046, not isolated learner latency or equalized compute. Each bank also pays fixed training envelopes and arithmetic/hash/audit overhead; KV is not artificially padded. Checkpoint metadata and the larger history index are charged.

Accept only the complete adverse finite development record and these bounded diagnoses. No bank superiority, reliable continual learning, general capacity, transformer result, scientific/registry/rung/hypothesis-state promotion or full RR03-B completion is established. No next trial, repair, changed threshold, tuning or source modification is authorized by this Review; a distinct Decision closes the present Work.
