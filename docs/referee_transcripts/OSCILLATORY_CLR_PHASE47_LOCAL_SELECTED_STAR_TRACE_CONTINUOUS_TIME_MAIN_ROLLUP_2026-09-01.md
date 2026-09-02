# Oscillatory CLR Phase 47 local selected-star trace continuous-time main-rollup referee report

**Date:** 2026-09-01

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `e35d55a2391fa0a3170162f37c9a7a08fb3aeecc` |
| candidate commit | `047c6f702eca6854268632b38d3d8ea5c8b9922c` |
| candidate tree | `ff98552e58cf424c61743003cee30c0e55118e3c` |
| review id | `phase47-local-selected-star-trace-continuous-time-047c6f70-20260902-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_LOCAL_SELECTED_STAR_TRACE_CONTINUOUS_TIME_MAIN_ROLLUP_2026-09-01.md` |

Before invocation, the controller worktree was clean at the exact candidate
commit and tree, `refs/heads/main` was the expected commit, and the candidate
was a descendant of that `main`. The packet was `proposed`; its author was
`codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and all 16 candidate paths plus this reserved report
path were inside packet scope. The controller-format changed-path-list
SHA-256 was
`9bd1eb3223e39eeea1c914fb8ee09f79d9b48fdfcc26e042ce7ec5f902326c21`.

The candidate delta contains exactly one Lean source; its compact operational
receipt; the completed Candidate, software Review, and Decision custody
objects and two human-readable reports; five LM-CORE-RIG handoff events; and
the corresponding formal-map and three generated-view updates.

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.047c6f702eca6854268632b38d3d8ea5c8b9922c.json`,
10,937 bytes, SHA-256
`2996983d372aec1611463e798385145664fdf09f35260bd312a6bcf2f8294906`.
It had `status=green`, `review_eligible=true`, no blockers, and exact bindings
to the candidate, tree, expected main, packet, owner role, controller, changed
paths, and report path.

The seven readiness records were each invocation `1` and exit `0`; their logs
were independently rehashed before and after the fused run:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `88e904d4043296294668912ca7beed70be6e5608678bab38a578be04b7d92396` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `087b770485b5a57c29dc0d8144965ce74b5ec9364c47a6b28bdd084b51e8c5ac` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `4da2485ae91ddfe8cacb74f0b0f784ab78da948b6d3d7485da5d0799dd6b0c7c` |

No fuse existed for either the review id or candidate before the transaction.

## Sole fused invocation

The review transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase47-local-selected-star-trace-continuous-time-047c6f70-20260902-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate 047c6f702eca6854268632b38d3d8ea5c8b9922c \
  --expected-main e35d55a2391fa0a3170162f37c9a7a08fb3aeecc \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_LOCAL_SELECTED_STAR_TRACE_CONTINUOUS_TIME_MAIN_ROLLUP_2026-09-01.md \
  --cache-source /private/tmp/foundation-phase42-main-cutover.MVGm4Y/worktree/.lake \
  --output-root /private/tmp/foundation-review-phase47-local-selected-star-trace-continuous-time-047c6f70-20260902-v1
```

There was no retry and no parallel independent review or top-level Lake
invocation; Lake's expected compiler-worker fan-out remained beneath the sole
active suite. The source cache was admitted through the controller's offline
cache preflight. Its sole
Foundation receipt was 990 bytes with SHA-256
`0ec4bd3c6af0ab01fae3c09b50fa0dba3e2b1823db298d6be09a3936c4eea93c`
and key
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
It bound 8,113 artifacts, 1,767,505,208 artifact bytes, and Lake-metadata
census SHA-256
`629fbde122070e033040e117446f2efdfb11a354c6a7ec5adf49ea1adcf05d6e`.

The copy-on-write clone census covered 151,742 regular files, 4,013
directories, and 3 symlinks. Canonical clone content was bound by manifest
SHA-256
`acad07eb424201e7a4231009a7c951ad1f54e1763eb2ae088e7535b14d9614b1`;
all regular-file inodes were distinct from the source and all bytes and
symlink targets matched.

The Lean-cache preflight returned exit `0` in `15.768821` seconds, verifying
8,492 up-to-date jobs and 8,113 Mathlib artifacts. Its 161-byte log SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2960.415030 | 113684 | `797d7bbcc2494e7fa2250313f07695300d91c3a46dd8146e6bb8794872742fc9` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 1003.916593 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 701.525950 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

The immutable-attestation validator independently accepted the full
readiness, fuse, cache, preflight, suite, log, and repository-identity binding.
I separately rehashed the readiness receipt, all seven readiness logs, all
four preflight/suite logs, both fuse indexes, and the attestation after the
transaction; every digest matched. A second read-only sentinel independently
repeated the custody audit with no punches.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- strict program/currentness checks passed with 31 claims, 20 packets, 1,754
  events, 18 organs, and 535 Lean nodes;
- the repository Lean build completed successfully with 8,701 jobs;
- GenViews reported 535 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the 219-case Foundation corpus completed `OK` with one skip, the 38-case
  reconciliation slice completed `OK`, the 715-case Living Mind corpus
  completed `OK`, and the six quarantined strict-minimum instrument
  regressions completed `OK`; and
- generated-view, formal-map, research, numerical, empirical, and
  frozen-verdict certificate gates remained current.

Existing Lean linter warnings were emitted, but none was a gate failure. The
new selected-star continuous-time module intentionally has no `NodeMeta`
declaration and is not imported by the `Foundation.lean` umbrella in this
candidate. The 8,701-job umbrella build therefore must not be misreported as
a fresh focused elaboration of this standalone file. Its explicit focused
elaboration and ordered 82-declaration axiom audit remain bound by the
registered operational receipt and completed independent software Review;
the fused outer gate validates their exact integration and custody without
inflating that evidence.

### Negative gates

The two hostile harnesses behaved as load-bearing traps:

1. `ci/negative_test.sh` injected the proved node
   `Foundation.NegTest.fake_proven`. GenViews turned red because its basis
   contained `sorryAx`, and the harness reported `NEGATIVE TEST PASS`.
2. `ci/rung_negative_test.sh` injected `Foundation.RungNegTest.leaky` at rung
   0 with a dependency on `Foundation.Rung2.bravais_rank_bound` at rung 2.
   GenViews turned red on that upward rung leak, and the harness reported
   `RUNG NEGATIVE TEST PASS`.

Each harness's injected and post-restoration analyzer phases are the
protocol's definition of one invocation; neither was retried. For the
preflight and all three suites, repository identity before and after was
commit `047c6f702eca6854268632b38d3d8ea5c8b9922c`, tree
`ff98552e58cf424c61743003cee30c0e55118e3c`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Formal custody and hostile semantic review

This candidate closes generation-zero Work
`lmw2-68583fd78eaf19d6731bd5124420f994`, display id
`LMFORMAL_PHASE47_LOCAL_SELECTED_STAR_TRACE_CONTINUOUS_TIME_001`, WorkSpec
`fba57483a419b1c3841e43162e1a77982cbfbfb47a15d69a856fdd4281382fd8`.
Its exact causal objects are:

- Candidate `28efafca3f232dd521bc80912c7b4be513502ab4c2cd24b5f0e916caec542edb`;
- independent software Review
  `f9c5a0ffe31e1cae13a0907a5f1037266dec1e6427ac0fd5e0cac6e6ff0edca0`,
  verdict `PASS`, no punches; and
- independent Decision
  `eb5c38ab8e8bddb8de0b03306fcfaa1a210cca3614ba3a42445e5a651d805f02`,
  disposition `complete`.

The Work depends on the completed LocalSharpGood Decision
`432c3b9a89bab847b31eb9a7fca96c05cf866b00356e152f01802d385008ceb5`
and generic marked-censor Decision
`3fabb9562745d29b574fc449847058e088f3e99b55bb504bfac2ea36d6e87a9f`.
The author was `codex-retention-sensitivity-v12-author`, the producer was
`codex-retention-builder-v1-4`, the software reviewer was
`fresh-lm-core-software-referee`, and the decision maker was
`fresh-lm-core-evidence-adjudicator`. Their actor and session identities
satisfy the WorkSpec's required separations.

The frozen donor commit
`8d4257d90a258f9ce8cd2aeadea9ca53fa8161f5` is a sole-parent child of
`03cfc6579f653b066d75e8a7ba9bdfa376a9cee3`, has tree
`c65f2a977e38fdeaa2ead2f95dac208ab0dbb1f9`, and adds exactly
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime.lean`.
Its binary-delta SHA-256 is
`08403ee3f297c198afb65d50da17bd57dcaf96cecaab25dc611e5fbb96536e68`.
The integrated source is 68,361 bytes and 1,476 newline-terminated lines,
mode `100644`, Git blob `bfcfe90faa8f682e07eaa19f3dff8a68454e9626`, SHA-256
`4a5af2bc663e0d8f8515e3aec514d4b2feca09dd7cf246c96a40c1f1e551ef44`.
Those bytes exactly match the donor and Candidate inventory.

The committed compact operational receipt is 26,118 bytes, Git blob
`a5365919145ca9dd1f9ad797636897f752a4a201`, SHA-256
`b9f60ec2db05d2c6232d5f7eadb209ac552f0347613c3d87e21d6f4b1f766551`.
It binds command
`QUALIFY_PHASE47_SELECTED_STAR_TRACE_CONTINUOUS_TIME_EXACT_V1`, exact argv
SHA-256
`1fdbe33f66658f4583989688712efcc5604a7f8c28ef39877c7246859ff4b80f`,
environment SHA-256
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`,
exit zero, 7,545-byte stdout SHA-256
`8794e25d4b8668482d9ce6c8fc65424327743608aa70ac297b67d58a53ee5bfa`,
and empty stderr. The external operational receipt is 29,095 bytes with raw
SHA-256
`ea2b26c7a4f8823027a9e4abd7dab90a89eea22a9c1f9612235e53daa88623fe`
and canonical self-digest
`cb90355dc42f7aa11f9aaf0a69715415bfc1450169e2289fad810f5e8b6eff1c`.

The focused qualification bound one source target and the exact ordered set
of 82 public declarations: 2 `abbrev`, 16 `def`, and 64 `theorem`, with one
named local instance explicitly excluded. It rejected whole-word `sorry`,
`admit`, `axiom`, `unsafe`, and `opaque`, rejected `sorryAx`, and allowed only
the registered axiom basis. The narrow finite-volume `tsum` exception was
audited as exactly one Unicode `∑'`, one whole-word `tsum`, and one
`tsum_eq_single`.

The software Review independently resisted ten attack classes: Work,
dependency, or successor substitution; donor, build-closure, or Candidate
substitution; source, declaration, or proof-token substitution; eight-edge
rate or true-row laundering; support-aware occupation substitution; rank,
hitting, or stopping-time inflation; physical-arrival or clock substitution;
asymptotic or `ENNReal` cancellation inflation; command, receipt, actor, or
stream laundering; and scope, stage, or verdict laundering. Its 19,594-byte
report has SHA-256
`7a5932521b6844dc31a089276bf468c120b392b132017eeb6e8dff642a1cb4b8`.
The completed Decision report is 7,995 bytes with SHA-256
`72589834bc9b14d53dbd33e21ad28754507478ed939302199a0bd20febae27ae`.

## Exact Rung-0 scientific boundary

The accepted fixed-finite-budget and finite-volume source establishes only:

1. the eight complete source/destination selected-star edges obtained from
   the `Fin 4 × Bool` neighbor indexing, with injectivity and full-neighbor
   reindexing rather than an unproved global selector locality claim;
2. active `LocalSharpGood` selected pushed-rate bounds, true full-row marked
   mass bounds, stopped zero mass, and an explicitly uncapped `RowUpper`
   comparison constant that need not be a probability;
3. support-aware marked-flow and all-time `ENNReal` occupation comparisons
   against the genuine raw completion clock, preserving zero-mass cases and
   possible infinite expectations;
4. a top-capable anticipative zero-based selected-star raw rank, its complete
   source/destination Option edge, measurable physical arrival immediately
   after a finite raw edge, and completion-forced finiteness only for the
   first `m` ranks;
5. the one-sided uniform finite-budget inequalities
   `C_raw * m * (m + 1) <= E[raw completion]` and
   `C_phys * m <= E[physical completion]`, where
   `C_raw = ofReal(localDirectRateLower / (2 * localDirectRateUpper))` and
   `C_phys = ofReal(localDirectRateLower /
   (8 * localDirectRateUpper^2))` are separately positive and finite; and
6. exact zero-budget and unit-budget regressions for the clock, marked
   occupation, first rank, and physical lower-bound seams.

The selected-star raw rank reads the raw edge destination and is therefore
anticipative. Its ambient measurability is not a natural-filtration
stopping-time theorem. The Option-valued rank edge receives no measurability
credit. The physical-arrival theorem uses the genuine full-process arrival at
`n + 1`, not a selected-edge holding law or projected clock.

Completion grants no selector locality for global `selectUniqueHot`,
Option-edge trace measurability, selected-rank hitting beyond the first `m`
ranks, projected or censored transition kernel, new homogeneous selected-edge
chain, first-mark resolvent, linear marked-count upper bound, matching upper
or two-sided Theta theorem, iid/geometric/renewal gap law, new cadlag or
strong-Markov theorem, cross-budget projectivity, process limit or
infinite-volume result, actual `NodeMeta`, `Foundation.lean` umbrella or
registry integration, empirical or scientific result, runtime or device
capability, Living Mind capability, safety claim, integration credit, or
architecture-rung credit. This remains a partial instrument for
`RSCH-d28a12a88853f3a40633`; it does not close that intake record's two-sided
Theta success criterion.

## Immutable local custody

The fuse was consumed at `2026-09-02T00:20:32.567756+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-02T00:20:32.568468+00:00` through
`2026-09-02T01:40:07.065494+00:00`.

The candidate and review fuse paths are the same immutable inode and contain
the same 1,373 bytes, SHA-256
`8bacf4330e57cd1a2aa9d349f9822aa9e629ca89c40483642923fec1c37ec78b`.
The immutable attestation is
`attestations/phase47-local-selected-star-trace-continuous-time-047c6f70-20260902-v1.json`,
6,600 bytes, SHA-256
`ec0f460f10e8cb85bc2e1641f44328b0cf112b6ae8c6b4cadcf4a832d3d2b288`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`; the full
validator recomputes green after the run.

The disposable positive and hostile worktrees were removed after the green
result. The immutable log and telemetry custody root remains
`/private/tmp/foundation-review-phase47-local-selected-star-trace-continuous-time-047c6f70-20260902-v1`.
Two ignored Python bytecode files that predated the review were independently
identified and removed after attestation; both were regenerable local residue,
not tracked or attested evidence. The final candidate hygiene census was zero
`.pyc` files, zero `__pycache__` directories, and an empty Git status.

## Referee judgment and cutover boundary

**PASS.** The exact Phase 47 local selected-star trace continuous-time
candidate earned one green fused review transaction, including both hostile
controls, and is eligible for the separate guarded `review-cutover`
transaction. This report does not move `main`; at report preparation time
`main` remained `e35d55a2391fa0a3170162f37c9a7a08fb3aeecc` and review status
reported `cutover=null`.

The verdict is candidate-exact and claim-ceiling-exact. It integrates the
creditless fixed-finite-volume selected-star edge enumeration, true-row rate
control, support-aware occupation, honest anticipative indexing, genuine
physical arrival, and one-sided finite-budget raw-quadratic and
physical-linear lower bounds under the completed custody chain. It does not
certify the next matching upper bound, two-sided Theta theorem,
natural-filtration or strong-Markov structure, projective family, process
limit, or infinite volume.

No experiment was run, and the referee changed no scientific source,
governance object, generated projection, or cache. The fused suites must not
be rerun for this candidate. Any repair or changed candidate requires a new
commit and a new review id. The cutover target is candidate
`047c6f702eca6854268632b38d3d8ea5c8b9922c`, never the report-only child
commit.
