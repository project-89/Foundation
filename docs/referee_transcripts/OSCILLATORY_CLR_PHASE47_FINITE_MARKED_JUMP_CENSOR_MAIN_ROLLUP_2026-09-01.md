# Oscillatory CLR Phase 47 finite marked jump censor main-rollup referee report

**Date:** 2026-09-01

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `2e93085b3254b0ba94e714fe04911e852fc34221` |
| candidate commit | `03cfc6579f653b066d75e8a7ba9bdfa376a9cee3` |
| candidate tree | `9926296ab4c503525ccda4a7f9795c9dcbb65e6e` |
| review id | `phase47-finite-marked-jump-censor-03cfc657-20260901-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_FINITE_MARKED_JUMP_CENSOR_MAIN_ROLLUP_2026-09-01.md` |

Before invocation, the controller worktree was clean at the exact candidate
commit and tree, `refs/heads/main` was the expected commit, and the candidate
was a descendant of that `main`. The packet was `proposed`; its author was
`codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and all 15 candidate paths plus this reserved report
path were inside packet scope. The controller-format changed-path-list SHA-256
was `f6b8af291d4e8dd74aaf1952f0482d7539d654dc2fd7329a8d12a3a4b20d9bc2`.

The candidate delta contains exactly one Lean source; its compact operational
receipt; the completed Candidate, software Review, and Decision custody
objects and two human-readable reports; four LM-CORE-RIG handoff events; and
the corresponding formal-map and three generated-view updates. The packet
aperture and its handoff were already on the expected `main`, so they are not
part of this 15-path candidate delta.

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.03cfc6579f653b066d75e8a7ba9bdfa376a9cee3.json`,
10,510 bytes, SHA-256
`aaf012da262ab93f8a78dfd2cfc5e30b76a323c7a967844e8125ffe6fed986bb`.
It had `status=green`, `review_eligible=true`, no blockers, and exact bindings
to the candidate, tree, expected main, packet, owner role, controller, changed
paths, and report path.

The seven readiness records were each invocation `1` and exit `0`; their logs
were independently rehashed before and after the fused run:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `24b4523c823e1b9569cbe61ba370bbea37c0c4bc462d22eef6b7098c02df0a27` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `087b770485b5a57c29dc0d8144965ce74b5ec9364c47a6b28bdd084b51e8c5ac` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `925b345b806b3b24540a6698fc105924aa310ef92603f90d25ecb919ae85b0a9` |

No fuse existed for either the review id or candidate before the transaction.

## Sole fused invocation

The review transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase47-finite-marked-jump-censor-03cfc657-20260901-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate 03cfc6579f653b066d75e8a7ba9bdfa376a9cee3 \
  --expected-main 2e93085b3254b0ba94e714fe04911e852fc34221 \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_FINITE_MARKED_JUMP_CENSOR_MAIN_ROLLUP_2026-09-01.md \
  --cache-source /private/tmp/foundation-phase42-independent.A6ThhJ/.lake \
  --output-root /private/tmp/foundation-review-phase47-finite-marked-jump-censor-03cfc657-20260901-v1
```

There was no retry and no parallel Lean or Lake invocation. The source cache
was admitted through the controller's offline cache preflight. Its Foundation
receipt key was
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
The copy-on-write clone census covered 151,742 regular files, 4,013
directories, and 3 symlinks. Canonical clone content was bound by manifest
SHA-256
`ac8f1b61e2c30d93ab33e5d082dd7bfc30b8c18c574cd8a42910b4b85f7813d1`;
all regular-file inodes were distinct from the source and all bytes and
symlink targets matched.

The Lean-cache preflight returned exit `0` in `16.129858` seconds, verifying
8,492 up-to-date jobs and 8,113 Mathlib artifacts. Its 161-byte log SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2862.362934 | 113225 | `36dfd3d4cdc5c9803e089de8c2bc6ffbce2cbf91a6d8c2d1f7859419d979ceb9` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 968.723414 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 669.623566 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

The immutable-attestation validator independently accepted the full
readiness, fuse, cache, preflight, suite, log, and repository-identity binding.
I separately rehashed the readiness receipt, all seven readiness logs, all
four preflight/suite logs, both fuse indexes, and the attestation after the
transaction; every digest matched.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- strict program/currentness checks passed with 31 claims, 20 packets, 1,747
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
new generic module intentionally has no `NodeMeta` declaration and is not
imported by the `Foundation.lean` umbrella in this candidate. The 8,701-job
umbrella build therefore must not be misreported as a fresh focused
elaboration of this standalone file. Its elaboration and 80-declaration axiom
audit remain bound by the registered operational receipt and completed
independent software Review; the fused outer gate validates their exact
integration and custody without inflating that evidence.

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
commit `03cfc6579f653b066d75e8a7ba9bdfa376a9cee3`, tree
`9926296ab4c503525ccda4a7f9795c9dcbb65e6e`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Formal custody and hostile semantic review

This candidate closes generation-zero Work
`lmw2-7d8b61526e3808976ada124f227061c3`, display id
`LMFORMAL_PHASE47_FINITE_MARKED_JUMP_CENSOR_001`, WorkSpec
`58d7284e23dccdf1537f12a6353ace82c44dbc165a0fc22f94ee2d074b0498a6`.
Its exact causal objects are:

- Candidate `bd3866499dea244c2a060a10f1d9c321113a6bd8e4a60b110b9105cd777688d1`;
- independent software Review
  `408c4ee51709639ecd149737a0af2a9263db940e8d6af3a335dc297d2618c0b4`,
  verdict `PASS`, no punches; and
- independent Decision
  `3fabb9562745d29b574fc449847058e088f3e99b55bb504bfac2ea36d6e87a9f`,
  disposition `complete`.

The author was `codex-retention-sensitivity-v12-author`, the producer was
`codex-retention-builder-v1-4`, the software reviewer was
`fresh-lm-core-software-referee`, and the decision maker was
`fresh-lm-core-evidence-adjudicator`. Their actor and session identities
satisfy the WorkSpec's required separations.

The frozen donor commit
`63c656663001407f319b1fb1b9195e8a181e76d5` is a sole-parent child of
`58d0e0304832d9b77268f789915555b9987de2b7` and adds exactly
`Foundation/Rung0_Substrate/FiniteMarkedJumpCensor.lean`. Its binary-delta
SHA-256 is
`6309f43385ce2c1515f0f943ac717be1edaa0d2f29a03760a90e4eeb909d7e73`.
The integrated source is 55,482 bytes and 1,208 newline-terminated lines,
mode `100644`, Git blob `3c967ea7e18b2ca7611f9aa0b3f187cf8e2ec6c7`, SHA-256
`3fe58454c589a51247dd938dfa016b5610827495d479f480b1739b6c5a83b8ee`.
Those bytes exactly match the donor and Candidate inventory.

The committed compact operational receipt is 11,812 bytes, Git blob
`a8f62b5181b90146de9fe9ac5156e21076496fcd`, SHA-256
`9c499c4e7fe03166d2b846dec5bae3e30c66fb77e01382504b8f30ac638f91bc`.
It binds command
`QUALIFY_PHASE47_FINITE_MARKED_JUMP_CENSOR_EXACT_V1`, exact argv SHA-256
`653beac5588e19ca7eb1df35e0acd296bbf3c451764773acfa0f50f3f2c84031`,
environment SHA-256
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`,
exit zero, 1,825-byte stdout SHA-256
`bc579b09ec8bf6980c56d09434d7627dc27d00163a65c76b013b44e5ea749adb`,
and empty stderr. The external operational receipt's canonical self-digest is
`1808e279b0df00a9e7c9531f398bfcc50b20793bbf06f315af0603293e5f0b52`.

The focused qualification bound one source target and the exact ordered set
of 80 public declarations. It rejected whole-word `sorry`, `admit`, `axiom`,
`unsafe`, and `opaque`, rejected `sorryAx`, and allowed only
`Classical.choice`, `Quot.sound`, and `propext`. Literal `tsum` was expressly
permitted and audited rather than treated as a forbidden token.

The software Review independently resisted nine attack classes: Work-object
or successor substitution; lineage or Git-state substitution;
donor/source/declaration substitution; semantic or claim-ceiling inflation;
command/actor/environment substitution; receipt or stream laundering;
Candidate-scope substitution; session/handoff/close-tip substitution; and
review-stage or verdict laundering. Its 18,854-byte report has SHA-256
`db03c98984d48417e52a15b473d8a7713a931dc13c55bde4df980eb8bcfa8458`.

The original software-reviewer session failed closed at handoff because its
report-only lease omitted the immutable Review-object path. It expired without
rewriting or replacing the report or Review. A settlement-only successor
closed from the exact Review publication tip and added only its recovery
handoff. This procedural scar grants no theorem credit and does not alter the
accepted object.

## Exact Rung-0 scientific boundary

The accepted generic full-state source establishes only:

1. exact raw adjacent-edge PMF marginals, source-conditioned row mass,
   marked flow, complement normalization, and zero-mass consequences;
2. finite prefix counts and occupations, with zero-based anticipative
   marked-rank indices, the honest `horizon + 1` boundary, fail-closed
   infinity, global non-strict monotonicity, and strictness only when the later
   rank is finite;
3. exact skeleton adjacent-edge laws derived from prefix-next factorization,
   plus finite and all-time nonnegative `ENNReal` occupation/Tonelli
   identities whose values may be infinite;
4. almost-sure direct-row support, zero stopped mismatch flow, stopped-state
   persistence under the proved simultaneous premise, and only the explicitly
   freeze-gated converse from active coordinates to first-stop indices;
5. an exact first-stopped-index layer cake equating its `ENNReal` integral to
   all-time expected active-coordinate occupation; and
6. conditional lower and upper marked-flow occupation comparisons of the form
   `lower * expectedActiveOccupation <= expectedMarkedOccupation <= upper *
   expectedActiveOccupation`, with no cancellation, division, positivity, or
   finiteness smuggled into either constant or expectation.

The marked observation reads the destination at raw edge `n`, so the marked
rank index is anticipative. Ambient measurability through the declared
constant filtration is not a natural-filtration stopping-time theorem.

Completion grants no projected or censored Markov kernel, new homogeneous
marked chain, iid/geometric/renewal gap law, finite or positive expectation or
comparison constant, strong Markov property, continuous-time theorem,
asymptotic or Theta bound, selected-star instantiation or controller claim,
cross-volume projectivity or infinite-volume result, actual `NodeMeta`,
`Foundation.lean` umbrella or registry integration, empirical or scientific
result, runtime or device capability, Living Mind capability, safety claim,
integration credit, or architecture-rung credit.

## Immutable local custody

The fuse was consumed at `2026-09-01T17:34:45.382897+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-01T17:34:45.383792+00:00` through
`2026-09-01T18:51:33.512444+00:00`.

The candidate and review fuse paths are the same immutable inode and contain
the same 1,325 bytes, SHA-256
`301094cac615d7d6f73fab02f658d827804fa5745420ee2d2f1d30d22accbca5`.
The immutable attestation is
`attestations/phase47-finite-marked-jump-censor-03cfc657-20260901-v1.json`,
6,425 bytes, SHA-256
`195c1607d6f698ec53c02bce4b00b07108106def62dafe4d357066434cd280e0`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`; the full
validator recomputes green after the run.

The disposable positive and hostile worktrees were removed after the green
result. The immutable log and telemetry custody root remains
`/private/tmp/foundation-review-phase47-finite-marked-jump-censor-03cfc657-20260901-v1`.

## Referee judgment and cutover boundary

**PASS.** The exact Phase 47 finite marked jump censor candidate earned one
green fused review transaction, including both hostile controls, and is
eligible for the separate guarded `review-cutover` transaction. This report
does not move `main`; at report preparation time `main` remained
`2e93085b3254b0ba94e714fe04911e852fc34221`.

The verdict is candidate-exact and claim-ceiling-exact. It integrates the
generic full-state raw-edge law, marked-flow bookkeeping, honest anticipative
indexing, infinity-preserving occupation identities, stopped persistence,
first-stop layer cake, and conditional marked-mass bounds under the completed
creditless v2 custody chain. It does not certify the next selected-star
specialization, natural stopping-time or strong-Markov structure, continuous
time, asymptotics, projective families, or infinite volume.

No experiment was run, and the referee changed no scientific source,
governance object, generated projection, or cache. The fused suites must not
be rerun for this candidate. Any repair or changed candidate requires a new
commit and a new review id. The cutover target is candidate
`03cfc6579f653b066d75e8a7ba9bdfa376a9cee3`, never the report-only child
commit.
