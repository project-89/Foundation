# Independent software and persisted-results review

Verdict: **PASS**, only at the registered TOY/development tier. The frozen
terminal `TARGET_NEUTRAL_CUE_RECALL_SUPPORTED_DEVELOPMENT` is reproduced from
the persisted endpoint arrays. No FATAL defect was identified. This Review
does not adjudicate scientific acceptance, grant capability credit, or replicate
the dynamics. A separate Decision remains required.

Reviewer: `fresh-lm-core-software-referee`, session
`20260905T191816Z-fresh-lm-core-software-referee-63e14f11`, distinct from author
and producer. FATAL was available; a review without real attacks/findings was
explicitly disallowed. Interpretation findings below are substantive limits,
not manufactured assay defects or invitations to tune this run.

## Exact custody

- Work: `lmw2-9caa181b97d22e2c0f7f33107d031dad`.
- WorkSpec: `ad8020cb8d3ed797e06ee8b3162ee784bf2ef21c35c7fc2fc7edc918cc487e85`.
- Candidate: `c62760ef5563babe2269f564af8b555d08db5fe3e26ec2e7418f1e19270fd511`.
- Candidate commit/tree: `1c5d7217f0eccc7172d9c8bc34db167da30df5f0` /
  `46e4133cc63c5bc66238d84e3b2a8ef38db615bc`.
- Clean producer-handoff tip: `32d69836de0ab0f92f90700c8cd3f0253db05302`.
- Source/authority commit: `da3bd8b2d7884edac424b2bcd7c355b346f675bd`.
- Result: `experiments/lm_core/nursery_target_neutral_cue_v1/artifacts/result.json`,
  5,789,453 bytes, SHA-256
  `30f77a1ee584a60ad0d4db28378c3c6543f6b174a78663e0a48d426fc7d5183b`.
- Candidate focused receipt SHA-256:
  `2e9c14fff1448a8c96f9a77b5bb3aa9086bf24335bdbf7bc4fef88a9f6318841`.
  It records exit 0, the exact registered argv/environment, 341 stdout bytes,
  and zero stderr bytes. Operational success alone was not accepted as evidence
  of the scientific/behavioral outcome.

The pre-run `SOURCE_REVIEW.md` and author qualification are inherited at their
explicit scope. Source hashes for 74 files match both current bytes and exact
source-commit Git blobs. The implementation/protocol diff from reviewed
`a79c2d2f9ee5388f61c2a1344311325d086229b2` to Candidate is empty.

## Independent checks actually performed

`recompute_persisted_results.py` independently implements the pairwise circular
error/ranking arithmetic without importing experiment models. It completed
with exit 0. It checks 1,600 records and all 3,200 cue/release endpoint receipts,
including all full/output address distances, tie margins, nearest addresses,
requested ranks, correctness, finite arrays, and exact phase hashes. Distance
comparison tolerance is 1e-13 absolute; per-target summaries match exactly.

It checks the exact 400-row Cartesian census per seed; each initial hash against
the stored `(16,14)` bank; each bank hash and phase range; every no-cue endpoint
byte-identical across requested labels; and every cyclic wrong-cue endpoint
byte-identical to its corresponding correct-cue trajectory. It checks trained
matrix digest/training receipt, one 20-presentation training schedule, all
per-target error/accuracy/drop booleans, all per-seed comparator gates, oracle
priority and the frozen terminal. Accuracy gains are checked as integer correct
count differences of at least 24 out of 80, avoiding float-margin ambiguity.

Source inspection confirms target-independent RNG input, byte-paired starts,
zero no-cue vector/strength, source-only cue, no inference output teacher,
unchanged trained A for nonablated arms, and literal carrier-only P5 release.
No seed replay, RNG, training, evolution, experiment or author qualification
rerun was performed. This is independent arithmetic inspection, not a second
physical/dynamics replication. Generator distribution is supported by inspected
source and custody, not inferred merely from sample histograms.

## Recomputed result

Counts below use 80 paired requested-target trials per seed and arm.

| Seed | Learned cue/release | No-cue cue/release | Untrained cue/release | Oracle cue/release | Wrong cue/release |
|---|---:|---:|---:|---:|---:|
| 2026090511 | 80 / 80 | 16 / 16 | 19 / 15 | 80 / 80 | 0 / 0 |
| 2026090512 | 80 / 80 | 16 / 16 | 20 / 19 | 80 / 80 | 0 / 0 |
| 2026090513 | 80 / 80 | 16 / 16 | 12 / 11 | 80 / 80 | 0 / 0 |
| 2026090514 | 80 / 80 | 16 / 16 | 15 / 15 | 80 / 80 | 0 / 0 |

Learned correct: 320/320 at both endpoints; **all 320 same cue-correct trials
remain correct after carrier-only release**, with zero losses or compensating
new successes. Every seed/target has 16/16 correctness. Maximum learned
per-target median output error is approximately 2.845e-14 at either endpoint;
this is numerical endpoint convergence, not certified physical precision.
Oracle is 320/320 at both endpoints; its largest per-target median error is
approximately .002146 at cue and .00002261 at release, within frozen gates.
Every seed's learned gain is .80 against no-cue; minimum gains against untrained
are .75 at cue and .7625 at release. Every frozen gate passes without pooling.

## Real findings: limits on a positive reading

1. **Structured copy-compatible completion, not arbitrary association.** V2
   `node_color(node)=node%7` and `harmonic_state` make the seven-node desired
   output template exactly the same as the source template. The independent
   script confirms equality. A fixed-copy or norm-matched alternative mapping
   control was not run. Thus the observed cue information transfer is real for
   this supplied harmonic task, but does not establish arbitrary cue/content
   remapping, learning-rule superiority, general associative recall, or any
   necessity of oscillator dynamics over simpler copy-compatible alternatives.
2. **Only 64 independent initial draws and one trained map.** The 320
   state-by-target trials are paired repeated uses, not independent starts;
   four banks are not four training replications. No inferential significance
   claim based on 320 independent samples is warranted.
3. **Wrong-cue and no-cue gates carry structural dependencies.** Wrong-cue is
   exactly a relabeled correct-cue trajectory, not extra independent evidence.
   No-cue's balanced-target ceiling is mechanically 1/5; observed 64/320 meets
   it. This distinguishes information removed from the request, not whether
   random starts occupy attraction basins. Untrained addresses the carrier/cue
   sufficiency account but is not an equal-norm competing learned mapping.
4. **Aggregate retention alone can hide turnover; here we checked it.** No-cue
   keeps the same aggregate 64 correct yet only 53 are the same trials: 11 are
   lost and 11 newly correct. Untrained has 54 retained, 12 lost and 6 newly
   correct (66 cue / 60 release). This is a concrete counterexample to reading
   equal aggregate accuracy as same-trial memory. Learned has zero such
   turnover in this corpus. The n=16 accuracy quantum .0625 still means frozen
   drop<=.05 tolerates zero net loss, not a resolved five-point decrement.
5. **Finite release and supplied carrier only.** Success covers one fixed
   20-second pulse plus 20-second carrier-only release, supplied P5 memories,
   fixed precision and the registered initial distribution. It establishes no
   new carrier write, EP, restart, continual learning, physical implementation,
   architecture integration, autonomy, mind or capability rung.

The source review's interrupted-run raw-custody limit remains valid generally;
it does not remove bytes from this successful complete corpus. No new assay,
threshold change, resampling, repair or expanded credit is requested. Preserve
this exact development positive and its limits in a separate zero-credit
Decision.
