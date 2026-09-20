# B11 independent SOFTWARE/results review — 2026-09-20

PASS for complete finite development evidence, including an adverse overall comparison. A review that finds nothing is a FAILED review; FATAL remained available. Aligning the proposal moves the first rejection from tick 5 to tick 6 and admits more writes, but does not improve total query accuracy. Reviewer fresh-lm-core-software-referee is distinct from author/producer and performed the disclosed pre-run source review. No solver, test, sampler, primitive learner, model or compiler was rerun for results review.

## Exact custody and audit

Work `lmw2-e8399e8cf9dd3edda61d251a161c97d6`, generation 0 Spec `02f217a4d49181b662cc037b2842f15ccad5449d9989b50a811fc67c72a9b5fb`; Candidate `d8f7851dd0c2a7e78bf6ad9f9aca0020ad864760cb5a4fff866c91e3d19ddd18`, commit `87fcafe13c9944a2aa7fcf564cf4581bc856f153`, tree `eb8afe61c3c54568b34811d05bc2673f2bb1987b`. Clean reviewer checkout fast-forwarded to closed producer `9c8fee74291a124855df943fe6f307a5a4371aea` before session `20260920T064331Z-fresh-lm-core-software-referee-1fb8fb37`, leasing both this receipt directory and the native Review namespace.

Contract `ae8f1cb9` precedes initial implementation `0cd37593`. Independent static review found a blocking fixture error: it expected initial clock 0 although unchanged inherited memory initializes at -1. Commit `8a7d0842` changes only that test expectation to `(-1,0,0)`; no runtime or scientific parameter changed and no tests/solver had run. The bounded corrected recheck passed. Original source history, B9 metadata refusal and B8 custody deviation remain intact. All 174 pins match; pin-manifest SHA `86fe7cac25c24f417b180df46d600f2f388239e029ece4a997120283736d9f6c`.

The sole run `20260920T063743Z-161c97d6-run-rr03-b11-aligned-tra-223ac008` exited 0 with 32/32 fixtures, 10 fresh streams, 240 observations, 280 queries, 520 operations and 192 bank solves. Native duration 273.801057 seconds, driver 248.9097039590124 seconds, peak RSS 626540544 bytes. No cleanup/lifecycle errors or stream truncations. Raw receipt 4976 bytes SHA `89e0ef1989145da393a41e7bb45b95b151456022ee5661e2c3747d115481ec87`; focused receipt SHA `8340dd5a5c85815f67bac8bd7f593fec4d0d1d9e05a3f91977ec4eea7410bae6`. Stdout 31278 bytes SHA `e9d7a02ade990d8a2a50d20ca3fd5f1f5f12a980eee792a4497b633fab376961` covers 52 consecutive operations in each stream; stderr 5057 bytes SHA `06984732e7c73aff71f348e5839b7f0110382a06011ed1822dcc20f1980f8c4e` records passing fixtures.

Artifact prefix `experiments/lm_core/substrate_hybrid/rr03_b11_aligned_trajectories_v1/artifacts/trajectories_v1/`: rows 3290660 bytes SHA `8e8f00b3bde64644dce6416cf27b3766ae11981ebd99dda701a8b9bf5c554a0c`; summary 10454 bytes SHA `3e08e4de929e559a281e5bf8968f86bb2180d0f73b9bb18c79fc084b7715dc57`; manifest 255 bytes SHA `5b8be31cd66583acacbd1d53fb8ab074d6174c1cd8a8c64d3caee3dd73545dae`. Manifest, Candidate inventory and saved hashes agree.

Independent saved-only arithmetic reconstructs the full exact constraint matrices from every actual checkpoint, using independently written cutoff/cue/system logic rather than the B11/B10 compiler or solver. All 192 canonical constraint hashes and certificates validate: 6473 primal rows and 14962 dual rows, then 414 target checks and 1581 protected-atom checks on rounded candidates. The full integer response domain/even-error bounds, exact nearest-response ties and unchanged original B9 gate were independently verified. All 520 operation chains start from canonical empty memory; full commits, rejection rollback, knownness, admitted ring suffixes, query purity and 669 available bank-read bits match. KV records and complete attempted-world scoring match. All 18 B9 historical summaries are separately reconstructed from authenticated saved rows and remain labeled historical; fresh KV agrees semantically. No saved B10 witness initializes a fresh trajectory.

## Fresh outcomes

Each bank row below covers two known cases: 48 attempted observations, 56 queries. KV is run once per case, not duplicated by horizon.

| Operator / horizon | Admitted /48 | Correct /56 | Historical /8 | First rejection, both cases |
|---|---:|---:|---:|---|
| Aligned /8 | 21 | 28 | 7 | 6 |
| Aligned /24 | 16 | 24 | 8 | 6 |
| Nominal /8 | 16 | 28 | 8 | 5 |
| Nominal /24 | 16 | 28 | 8 | 5 |
| Exact KV /0 | 48 | 56 | 8 | None |

Across both horizons, aligned admits 37/96 and answers 52/112 correctly; nominal admits 32/96 and answers 56/112 correctly. Aligned versus nominal cohort counts are current 21/64 versus 22/64, immediate 8/16 versus 10/16, protected 8/16 versus 8/16, and historical 15/16 versus 16/16. Per-case correct counts are aligned H8 17/28,11/28; aligned H24 13/28,11/28; nominal either horizon 18/28,10/28. Max checkpoint bytes: H8 836, H24 939, KV 518.

All 69 feasible LPs produce original-gate accepted integer candidates. All 123 other bank attempts have exact auxiliary-infeasibility certificates: aligned 59, nominal 64. There are no bounded-unresolved statuses or rounded-original-gate failures. Candidate-only target/protection failure counters are zero; they do not erase the 123 no-candidate rejections. ALL 69 accepted rounded candidates miss at least one padded auxiliary linear constraint but pass the ORIGINAL strict gate, as prospectively permitted and independently checked. This is not a claim that quantization preserves auxiliary feasibility.

## Findings and limitations

**P1 — local repair did not produce global accuracy improvement.** All four aligned streams accept through the formerly blocked tick 5, then first reject tick 6. More admitted writes nevertheless yield four fewer correct answers overall. Larger history horizon does not monotonically improve this comparison: aligned H24 scores below H8. First differing queries occur at tick 15 (box): case 0 favors nominal, case 1 favors aligned, in both horizons. Opposite case effects and trajectory-dependent state invalidate an inference from write count to accuracy. Exact KV remains decisively better on the full task.

**P1 — new certificates concern auxiliary systems only.** The 123 contradictions exclude the conservative aligned or stronger nominal proposals at their own states, not the original B9 admissible set. B11 contains no OUTER original-impossibility certificates. B10's selected original-feasibility witness cannot be carried over to these different trajectory states or later blocked writes.

**P2 — perfect protected checks are conditional on producing a candidate.** Refusal preserves existing state, including possibly wrong answers, but fails to acquire many attempted facts. The single aligned historical miss is H8 case 0 at tick 24, querying alix at time 13. That observation was admitted; its loss is ring eviction, not a never-admitted record. History success, write acceptance and current factual accuracy remain different measurements.

**P2 — historical context is not fresh replication.** The 18 archived B9 streams are separately labeled, not additional B11 trials or matched internal states. These are known development cases, and horizon/case repeats are not independent scientific replications. Exact response access and global rational construction are privileged mechanisms, not sampled primitive EP, transformer learning, physical realization or compute superiority. Same-process restoration is not a fresh-worker persistence experiment. The stored-tableau bit guard is not a bound on every transient arithmetic operation.

Accept the complete finite evidence and these narrowed conclusions, not an overall efficacy success. No Lean theorem, scientific/architecture/hypothesis-state/registry/rung promotion, full RR03-B completion or infinite-learning claim follows. This Review authorizes no further experiment, solver retry, geometry change or learner repair. A distinct Decision must adjudicate this exact Candidate and Review.
