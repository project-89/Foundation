# Independent software and retained-results Review

Verdict: **PASS for software and retained-result integrity at the registered
TOY/development tier.** Preserve the exact frozen terminal
`LEARNED_ARBITRARY_ASSOCIATION_WITHOUT_RELEASE_RETENTION`.

The two taught associations work at cue end and all 320 learned output labels
remain correct after release. Nevertheless, 28 of 40 learned release groups
fail the frozen output-pair median-error limit. This is not full retention
success, and it is not classification loss. No FATAL implementation or corpus
defect was found. FATAL was available; real findings below narrow the result
rather than manufacture defects. A separate zero-credit Decision is required.

Reviewer: `fresh-lm-core-software-referee`, session
`20260905T221404Z-fresh-lm-core-software-referee-783fc287`, distinct from author
and producer. This is an independent arithmetic/source review, not independent
training/dynamics replication or scientific validation.

## Exact custody

- Work: `lmw2-8efe8f4366ed04e18fc907a7e7af7dde`, generation 0.
- WorkSpec: `dc1cd90b69166053badfd4a32ccf7247e22b6805e72b3c0a7e27ead9d70ca03e`.
- Candidate: `f44a71daa60d6da6e44266d8b81d423ce0a281ec87c469687882b77e47529fd2`.
- Candidate commit/tree: `ce9e335ed68c217a74ea22c11330113846f32c73` /
  `46f71be3f42c24c240916f931236a89066b4281c`.
- Clean producer-handoff HEAD: `45ac6636bbe7f1be1c193ec506afa0989c10e555`.
- Source/authority commit: `0d8099f47e93fea50b0a3cc79da48b3bd34c391d`.
- Result: `experiments/lm_core/nursery_arbitrary_association_v1/artifacts/result.json`,
  7,435,937 bytes; SHA-256
  `d02d1fe95adb6947ad212c6cd2a3b59e8b83703c9ec66e679a754fb81c715f9c`.
- Native Candidate focused receipt SHA-256:
  `87fd2e75e7a1200fd0b4dcbe21d7ec2b0ca8b78814c790b7d394aa1f01c02809`.
  It records the exact registered argv, matching expected/actual environment
  digests, exit 0, 341 stdout bytes and zero stderr bytes. This is the focused
  receipt contained in the Candidate, not an outer runtime-attempt receipt.

The independent script authenticates WorkSpec/Candidate object digests and all
13 Candidate inventory files against retained bytes, sizes, SHA-256s, Git blobs
and Candidate-commit contents. All 75 source hashes match current bytes and
source-commit Git blobs. The experiment folder and inherited V1.2 trainer have
no changes from reviewed handoff `5cfb3b9c4b3286a7f5fe207e36f89da0c7edeced`
to source authority. The protocol freeze is an ancestor. Attempt metadata,
progressive training/input/bank files and their final-result copies agree.

## Independent work actually performed

One invocation of `recompute_persisted_results.py` under the exact research
Python completed with exit 0. It imports only standard-library modules and
NumPy: no experiment model, training code, RNG, or evolution. It independently
recomputes all **1,920 trial rows and 3,840 endpoint receipts**, using 91 full
phase pairs and 21 output phase pairs against the five harmonic templates.
It verifies every distance, tie margin, ranking, requested error, correctness
flag and little-endian phase digest with 1e-13 absolute numeric tolerance.

It verifies the exact 480-row Cartesian census per bank and 320 rows per arm;
each row's initial hash matches its bank/start across all arms, cues and
histories. No-cue endpoints are byte-identical across cue labels within each
history/start. Untrained endpoints are byte-identical across histories for the
same cue/start. Full random bases and both history-scaled null matrices match
their receipts; fixed identity and random-phase scaling reconstruct to 1e-13.

Both zero-initialized A chains contain exactly 20 presentations in the frozen
4-by-5 schedule. All zero training initial vectors, taught labels, transient
and completed arrays, and before/after matrix hashes are checked. Each of the
40 stored CNLMS updates is independently reconstructed from its prior matrix
and completed phases; maximum elementwise difference is **0.0** in this
arithmetic reconstruction. Post-update interpolation residuals meet 1e-12.
This verifies update algebra, not the unreplicated dynamics that produced the
completed phase arrays.

Every bank/history/cue summary, paired-history score and same-trial turnover
count is reconstructed from recomputed receipts. Gates use integer correct
counts: at least 6/8 absolute or paired successes, at least 12/40 advantage,
and no net correct-count drop under the quantized .05 rule. All seven gate
values and terminal priority reproduce exactly. Confusion tables are emitted
with source cues as rows and output labels 1..5 plus a nonunique column.
Follow-up `jq` extraction only formats already-verified retained fields; no
second recomputation or assay was performed.

## Verified development result

| Arm | Cue correct /320 | Release correct /320 | Same trials retained | Lost / gained |
|---|---:|---:|---:|---:|
| Learned | 320 | 320 | 320 | 0 / 0 |
| No cue | 64 | 64 | 55 | 9 / 9 |
| Disabled learning | 67 | 59 | 53 | 14 / 6 |
| Norm-matched fixed copy | 0 | 0 | 0 | 0 / 0 |
| Norm-matched random phase | 32 | 62 | 15 | 17 / 47 |
| Teacher oracle | 320 | 320 | 320 | 0 / 0 |

Every learned bank/history/cue group is 8/8 correct at both endpoints. For
every cue, all 32 shared starts select H1's taught target under H1 and H2's
different taught target under H2, at both endpoints. The learned confusion
tables exactly follow H1 `[3,5,2,1,4]` and H2 `[4,3,5,2,1]`; the fixed-copy
control instead follows `[1,2,3,4,5]` at both endpoints in both histories.
This directly defeats the earlier identity-copy explanation for this toy.

Maximum learned cue group median error is approximately .213498, below .25;
maximum oracle cue group median error is approximately .0787444. Both entry
gates pass. Minimum learned balanced accuracy gain across all bank/history/null
comparisons is **.60 at cue** and **.525 at release**, both above .30. The
strongest observed null on those respective comparisons is the random-phase
map in bank 2026090523/H1 (.40 cue, .475 release). No pooled rescue is used.

### Why the stronger retention gate fails

In **every one of the four banks**, the following groups exceed the .25 release
median output-pair error limit. Rounded values below are represented by bank
2026090521; all four banks have the same failure membership. The seven groups
times four banks account for all **28/40** failed learned groups and the same
**28/40** failed oracle groups. Each group still has 8/8 correct output labels
and zero accuracy drop.

| History | Source cue -> taught output | Learned release median error | Oracle release median error |
|---|---|---:|---:|
| H1 | 2 -> 5 | .456982 | .458216 |
| H1 | 4 -> 1 | .457141 | .458216 |
| H1 | 5 -> 4 | .745798 | .745988 |
| H2 | 1 -> 4 | .339764 | .337867 |
| H2 | 3 -> 5 | .600209 | .578620 |
| H2 | 4 -> 2 | .325257 | .320132 |
| H2 | 5 -> 1 | .447936 | .447899 |

`oracle_entry`, `learned_entry`, `entry_advantage`, `entry_experience`,
`release_advantage`, and `release_experience` are true.
`release_absolute_and_drop` is false solely because of the median-error
criterion, not the accuracy or drop components. Oracle release is diagnostic
by the frozen protocol; its analogous failure does not invalidate the passed
entry result. It also does not license removal of the learned error gate.

## Real findings and limits

1. **Label persistence is not geometric retention.** The exact result contains
   both 320/320 same-label persistence and failure of the stronger frozen
   retention criterion. Calling it total forgetting would erase the positive;
   calling it full retained association would erase the negative. Errors of
   approximately .325 to .746 are geometric mismatch, not floating-point
   roundoff or a near-threshold precision accident. Preserve the exact token.
2. **The oracle narrows, but does not prove, a mechanism diagnosis.** The same
   seven group failures also occur after direct teaching. Together with the
   supplied full-state carrier's copy-compatible geometry, this is consistent
   with a finite carrier-release compatibility limitation rather than uniquely
   failed association acquisition. No trajectory rerun, asymptotic stability
   analysis or vehicle-wide impossibility proof was conducted; neither .25 nor
   the 20-unit release may be changed to rescue this result.
3. **The copying limitation is repaired at a bounded scope.** Independent
   histories cause different correct outputs for identical cues/starts, and
   the explicit copy map actually copies, scoring 0/320 against the frozen
   derangements. The experiment supports these two finite supervised
   remappings, not arbitrary unseen bijections, a general associative capacity,
   CNLMS superiority/necessity, or an oscillator advantage over direct linear
   readout. Frobenius matching is not spectral-gain matching.
4. **Thirty-two starts, not 320 independent replications.** The table crosses
   repeated initial states with five cues and two deterministic learned maps.
   No-cue's balanced ceiling is structurally 1/5 and is reached here. Its equal
   64/320 endpoint counts hide nine losses and nine gains; random-phase counts
   improve despite 17 previously correct trials being lost. Only retained
   paired rows justify same-trial persistence statements.
5. **Supervised supplied-pattern association only.** The training teacher trace
   remains at half amplitude after completion; this is not teacher-free
   learning. The five harmonic patterns are already supplied by P5, and output
   classification/error is not global 14-node state matching. The positive is
   association learning in A, not new carrier-memory writing, EP, restart,
   continual learning, physical validation, language, autonomy, or a mind.
   The primary hypothesis's `discriminate` link remains zero-credit and does
   not expand its definition or update its state.

The pre-run qualification-coverage and interrupted-current-bank limitations
remain general limits; this complete corpus loses no required finished-bank
bytes. No retry, new random draw, training run, dynamics replay, source repair,
threshold change, or credit expansion is requested or authorized by this
Review. Preserve the bounded association-entry positive and the exact
retention negative in a distinct zero-credit Decision.
