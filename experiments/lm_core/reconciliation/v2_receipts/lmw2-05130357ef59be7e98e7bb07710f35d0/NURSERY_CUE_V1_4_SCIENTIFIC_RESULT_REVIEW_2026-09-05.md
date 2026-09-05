# Nursery cue association V1.4 — independent result review

## Verdict and conspicuous scope finding

PASS for the integrity and frozen interpretation of the one sealed result:
`SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5`.

**This is NOT an accuracy advantage over learned-no-cue. Both learned-correct
and learned-no-cue are 160/160 requested-target correct at cue end and release
end.** The measured incremental benefit is smaller numerical output-distance
residual under sustained cue, with an already target-bearing mixed initial
source state and a retained learned association in the no-cue control. The
experiment does not establish target recovery from a target-absent initial state.
This restriction is load-bearing, not optional fine print.

The hostile mandate was: **a review that finds nothing is a FAILED review**.
FATAL was available for genuine invalid evidence. The actual attacks found
important interpretation limits (below), not a reason to fabricate a broken
assay or retune a successful/unsuccessful outcome. No source repair, threshold
change, seed conversion, RNG, scientific run, qualification suite, or dynamics
replay was performed by this reviewer.

## Identity and independence

- Work: `lmw2-05130357ef59be7e98e7bb07710f35d0`.
- WorkSpec: `4ab28b821e625205353967eb4e982fa9a75e9eab12df7e5b2c52c16530fc9484`.
- Candidate: `a49511507d69e027b5188e078419913cb99d38543ad105b33d2fa12b32e4478f`.
- RunReceipt: `b099c8348125c31de6bee09f1f62d9830dfbb834a13536131e8ea05b5091f4e3`.
- Run: `20260905T182154Z-710f35d0-run-nursery-cue-associat-ebcd4821`.
- Reviewed clean starting HEAD: `44b1d6b972e9bae58be4636e740a9a28e2e641cf`;
  tree `cc86d51c72251dd3d5e4a8a301da654ab2b82d56`.
- Corpus evidence commit: `3772a8a03c80f232330c6ffdf1f62427a41d24c0`;
  tree `87d97714798277b0ad402bd4f02326a205c541f6`.
- Reviewer actor: `fresh-lm-core-contract-referee`; native role `result_reviewer`;
  new session `20260905T183308Z-fresh-lm-core-contract-referee-fac06b0f`.
- Executor: `foundation-ci`, session
  `20260905T182156Z-foundation-ci-84e201b0`.

This fresh reviewer context did not author the scientific source or execute the
assay. Preparation was read-only and result-blind before publication. WorkSpec
separations require executor/result-reviewer and result-reviewer/decision-maker
separation, not separation between prereg and result referee actor identities.
The packet's assigned referee actor and prior native V2 result Review
`f31666f6bf38e0800bffaf1ba19a022931a807a2dba3a27d6551d372d5cd0ef2`
confirm this route. Publisher and terminal adjudicator remain distinct custody.

## Method: recompute the persisted evidence, not another assay

The accompanying `independent_result_recompute.py` uses only Python standard
library JSON, hashing, arithmetic, statistics and read-only Git ancestry calls.
It imports no model, runner, validator, NumPy or random library. It reads the
fixed four-seed textual commitments without converting them to scientific seeds.
Its final execution exited zero. Running the script reproduces the numbers here
without rewriting any corpus or running any evolution/training.

I independently rebuilt closest addresses, requested ranks, second-place margins,
uniqueness at the frozen `1e-12` tie tolerance, requested correctness, and exact
equality of output-requested-error to the requested output-distance vector element
for all **2,296 endpoints** (164 pairs including four P1 checksum pairs, seven arms,
two endpoints). No epsilon was allowed for that error binding.

For each ordered distractor set I recomputed cue/release correctness fractions,
median output errors, each median of paired scores, entry, release and retained
entry. Non-oracle comparisons used literally
`1 - max(L, 1e-15) / max(C, 1e-15)`; learned, half and dropout required both
no-cue and untrained comparisons at least 0.30. Oracle gates used only absolute
fidelity/error and release-drop conditions. Oracle relative advantage stayed
diagnostic. Direct-control arithmetic, wrong-cue release specificity, target
conjunctions, prefix conjunctions, unit conjunctions, degraded diagnostic vectors
and final cohort vectors were recomputed. No pooled result rescued a failed
target or seed; P1 was excluded from the frontier.

The script checks configuration, five training-receipt census/order/schedules,
association digest binding on every pair, preserved-carrier flags, exact arm,
target, distractor and prefix coverage, cross-prefix paired perturbation digests,
and shared direct perturbation digests. It does not pretend the digest is the
discarded state itself.

## Custody attack

The RunReceipt self-hash reproduced. All 84 bound inputs, seven bound outputs,
the publisher manifest, all 52 result source-manifest entries and all four corpus
files matched their SHA-256 and declared byte lengths. No corpus file was a
symlink. The exact four-file inventory and output-manifest/completion chain
matched; the journal is covered transitively by both manifests. The independently
recomputed stable-JSON corpus Merkle was
`1cbce9369fc41069d9ad54fefe7ad302bd5e960f5ebb39298dc339e5d7f17474`.
Corpus bytes: **3,954,814**, below the frozen 5,000,000-byte ceiling.

Principal hashes:

| Artifact | SHA-256 |
|---|---|
| result.json | `2911b3784617d6d08ae00433b3390da8b377e02af59fee104151b8d09e6ddd20` |
| EXPERIMENT_JOURNAL.md | `5fd3b4be5276d1f2dcb497bcab6a7cee88ac5b1c8939b9cf49913dc42737ca67` |
| output-manifest.json | `d76b689d5e8a347b21e760f404974c8cf8e71af44aa6f2d4a0ff3f00847a0690` |
| COMPLETE.json | `9a285fdf805a2fae5f02464277e51822b6c405f220ce62eec54c83ee618eabde` |
| publisher-manifest.json | `82d99603a9be75833952fccc343dec8a41c62ca8e241f37f7e69b180a760190c` |
| preregistration | `78a1220679af65ef03af6289df40130373f0d0dadd01aab96c36083759731390` |

Candidate, WorkSpec and receipt prepublication commits are ancestors of the
reviewed tip and their declared trees matched Git. Receipt argv/cwd/environment
matched the WorkSpec. Exit was zero, signal null, timeout false, wall time
300.970032 seconds, CPU 292.707039 seconds, peak RSS 608,124,928 bytes. Streams were
152 stdout bytes and zero stderr bytes. The source-bound receipt and publisher
records remain credit-false; this review does not itself grant authority or credit.

## Recomputed result

All four units independently have entry `[true,true,true,true]` and retained entry
`[true,true,true,true]` for P2–P5. Every hard control passes in every unit. Across
all four seeds there are 56 target gates and 160 ordered frontier pairs.

| Arm/control | Cue requested-target correct | Release requested-target correct | Retained target gates P2–P5 |
|---|---:|---:|---:|
| learned-correct | 160/160 | 160/160 | 56/56 |
| learned-no-cue | 160/160 | 160/160 | Comparator, not scored learned gate |
| untrained-correct | 16/160 | 8/160 | 0/56 |
| target-specific oracle | 160/160 | 160/160 | 56/56 |
| learned-wrong | 0/160 | 0/160 | All specificity controls pass |
| learned-half-strength | 160/160 | 160/160 | 56/56, diagnostic |
| learned-dropout | 152/160 | 152/160 | 6/56, diagnostic |

Learned and oracle target gates pass 8/8 at P2, 12/12 at P3, 16/16 at P4 and
20/20 at P5. Direct controls pass all 60 seed/prefix/target rows including P1,
with 960/960 persisted correct trials (reused cross-prefix perturbations do not
make these 960 independent replications). Dropout retained target passes are
0/8, 2/12, 0/16 and 4/20; its cohort retained vector is all false. Half-strength's
cohort retained vector is all true. Neither diagnostic may veto or rescue science.

The smallest learned target-level median paired advantage is
**0.9999994244978941 versus no-cue** and
**0.9999999999997533 versus untrained**, both above 0.30. Zero of the 160 learned
versus no-cue pairs have both errors at/below the numerical floor. Every learned
cue error is above `1e-15` (range `7.764156157667038e-15` to
`2.961984828155015e-14`), so the positive terminal cannot be attributed to
one-sided floor manipulation in these persisted pairs.

Oracle target-median cue errors range `3.6327619557931224e-5` to
`2.833053979683177e-4`; release medians range `5.6976673641414845e-8` to
`2.9992303890172537e-6`. Absolute gates all pass. Its diagnostic no-cue relative
advantage ranges **-5201.021674453767 to 0.8164820961057115**. Smuggling this
retired relative diagnostic back into oracle eligibility would change the
instrument after freezing; it is neither an applicable veto nor concealed evidence.

All four hard-control vetoes are false; both frontier vectors are monotone and
fully true; no-entry and no-retention branches are false. The frozen 11-token
priority therefore uniquely returns `SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5`.

## Findings and mandatory interpretation limits

1. **P2 — no-cue accuracy inflation rejected.** Both arms already reach the right
   target on every scored pair. Their pooled cue-error medians are
   `1.3218649345014569e-14` learned versus `3.548542088303701e-6` no-cue; release
   medians are `1.3218649345014569e-14` versus `1.1751181454953782e-8`. These pooled
   values describe scale only; they did not adjudicate the token. The benefit is
   numerical convergence/residual reduction under the stated initialized control,
   not newly gained target correctness, arbitrary associative recall, or proof
   that the cue supplies missing target information.
2. **P2 — numerical precision is not physical accuracy.** The learned residuals
   sit near floating-point numerical scales. The inherited `1e-15` floor is a
   scoring convention, not a certified physical resolution, integration-error
   bound, or hardware tolerance. No dynamics-resolve, dt sweep or new physical
   interpretation is licensed by this review. This limit narrows wording without
   changing any frozen gate or demanding a retry.
3. **P3 — retained evidence is not a dynamics replication.** The corpus retains
   endpoint distances and state hashes, not full trajectories, state arrays,
   association arrays or checkpoints. Endpoint rank/error arithmetic is independently
   reproducible; physical state-to-distance recomputation and new dynamics replay
   are not available from this corpus. The authenticated inherited runner passes
   the literal pulse-terminal array into `_base_batch` for the 20-unit release
   under the shared carrier; cue and association drives are absent on that path.
   Source/custody binding supports that finite execution account, not a newly
   proved basin membership, asymptotic attractor claim or independent replication.
4. **P3 — partial-cue robustness cannot be generalized.** Half-strength survives
   its diagnostics but source dropout does not survive the all-target gate.
   Reporting only half-strength would erase a genuine fragility observation.

Accepted wording: **In one frozen four-seed finite 14-node oscillator assay using
the literal complex NLMS trainer, learned sustained cue passed all frozen entry,
release-retention and specificity gates through P5, including paired residual
improvement over target-bearing initialized learned-no-cue and untrained controls.
There was no target-accuracy advantage over learned-no-cue.**

No EP-learning, arbitrary cue-learning, restart-learning replication, continual
language, whole mind, hardware, integration, architecture, safety, promotion,
capability credit, or rung closure follows. Negative predecessor outcomes remain
their own evidence and were not pooled as support. The next authority step is
the distinct terminal adjudicator's Decision on this exact RunReceipt and Review.
