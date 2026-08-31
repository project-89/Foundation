# Oscillatory CLR Phase 43/44/45 main-rollup referee report

**Date:** 2026-08-31

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `fe3e14568a7a29f7fc104a1ee729615f6d9b074d` |
| candidate commit | `db7bddcda0e505c4d0c564b1e68235f1bccac635` |
| candidate tree | `15d1c5e4cab43be4abe64600816c7986bf7b057c` |
| review id | `phase43-phase44-phase45-main-rollup-db7bddcd-20260831-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE43_PHASE44_PHASE45_MAIN_ROLLUP_2026-08-31.md` |

Before invocation, the controller worktree was clean at the candidate commit and
tree, `refs/heads/main` was the expected commit, and the candidate was a
fast-forward descendant of that `main`. The packet was `proposed`; its author
was `codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and both the candidate delta and this reserved report
path were inside packet scope.

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.db7bddcda0e505c4d0c564b1e68235f1bccac635.json`,
SHA-256
`16cfae9d4575345f369feb01406ea27bb8e4b5a8715589822c632b42de559a2e`.
It had `review_eligible=true`, no blockers, and exact bindings to the candidate,
tree, expected main, packet, owner role, controller, and report path.

The seven readiness records were invocation `1`, exit `0`, and their logs
rehash as follows:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `203b0dc87d5c9b2d9690cf8c46f3229fe6605b5f9a8416824c7d0a8ebbc0aef8` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `b1e798899a485beea08cef6cbacfd3ce52110c1efa9a2a55fea15fd03203be44` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `ca38d8c32ca0c6d54591c4b555dbe4cd4097e5d69ed2be398de4538a26bf7573` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `6c1baf2b43eb76cc2b1de69fc9601e6101ffad35b55571f1a89170ffda510962` |

No review fuse existed for either this review id or this candidate before the
transaction.

## Sole fused invocation

The transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase43-phase44-phase45-main-rollup-db7bddcd-20260831-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate HEAD \
  --expected-main refs/heads/main \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE43_PHASE44_PHASE45_MAIN_ROLLUP_2026-08-31.md \
  --cache-source /private/tmp/foundation-phase42-independent.A6ThhJ/.lake \
  --output-root /private/tmp/foundation-review-phase43-phase44-phase45-db7bddcd-20260831-v1
```

The source cache was a plain `.lake` directory with exactly one Foundation
receipt. Its receipt key matched the candidate key:
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
The controller's COW-clone census covered 151742 regular files, 4013
directories, and 3 symlinks. Positive and hostile clone manifests agreed at
`ac8f1b61e2c30d93ab33e5d082dd7bfc30b8c18c574cd8a42910b4b85f7813d1`;
all regular-file inodes were distinct from the source and all bytes and symlink
targets matched.

The offline Lean-cache preflight ran before fuse consumption and returned exit
`0` in `15.259544` seconds. It verified 8492 up-to-date jobs and 8113 Mathlib
artifacts. Its log SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2683.561497 | 112367 | `7dd1424b6228aef0e98ab991ec64893543c79ba6ecdf8afd7be3e040a36e0398` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 825.241837 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 667.781150 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

All four preflight/suite logs were independently rehashed after the transaction
and matched the immutable attestation.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- the Lean build completed successfully with 8696 jobs;
- the Phase 43 finite-record, Phase 44 absorption, and Phase 45 direct-jump,
  asymptotic, continuous-time, and completion modules all compiled;
- GenViews reported 534 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the 219-case Foundation regression corpus completed `OK` with one skip;
- the Living Mind corpus and the remaining formal, numeric, empirical, and
  frozen-verdict certificate gates passed; and
- generated views were current as a pure function of the candidate build and
  program records.

Existing Lean linter warnings were emitted, but no warning was a gate failure.

### Negative gates

The two hostile harnesses behaved as load-bearing traps:

1. `ci/negative_test.sh` injected the proved node
   `Foundation.NegTest.fake_proven`. GenViews turned red because its basis
   contained `sorryAx`, and the harness reported `NEGATIVE TEST PASS`.
2. `ci/rung_negative_test.sh` injected `Foundation.RungNegTest.leaky` at rung
   0 with a dependency on `Foundation.Rung2.bravais_rank_bound` at rung 2.
   GenViews turned red on that upward rung leak, and the harness reported
   `RUNG NEGATIVE TEST PASS`.

Each harness's injected and post-restoration analyzer phases are the protocol's
definition of one invocation; neither was retried. After each suite, the
hostile worktree returned to the exact clean detached candidate identity.

For the preflight and all three suites, repository identity before and after
was commit `db7bddcda0e505c4d0c564b1e68235f1bccac635`, tree
`15d1c5e4cab43be4abe64600816c7986bf7b057c`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Immutable local custody

The fuse was consumed at `2026-08-31T22:24:23.886785+00:00` with
`retry_authorized=false`. The review ran from
`2026-08-31T22:24:23.891922+00:00` through
`2026-08-31T23:35:53.371433+00:00`.

The two candidate/review fuse records are byte-identical, with SHA-256
`7eb1bb702276a514a4b0e7659280aca263015f7ba145f3816a4e53edae44bea6`.
The immutable attestation is
`attestations/phase43-phase44-phase45-main-rollup-db7bddcd-20260831-v1.json`,
SHA-256
`0a354ae534006d72926c72ba69d91ef3588470b41834480315383c8b516fd6d5`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`.

The disposable positive and hostile worktrees were removed after the green
result. The log and telemetry custody root remains
`/private/tmp/foundation-review-phase43-phase44-phase45-db7bddcd-20260831-v1`.

## Referee judgment and boundary

**PASS.** The exact Phase 43/44/45 rollup candidate earned one green fused
review transaction, including both hostile controls, and is eligible for the
separate guarded `review-cutover` transaction. This report does not itself move
`main`; at report preparation time `main` remained
`fe3e14568a7a29f7fc104a1ee729615f6d9b074d`.

The verdict is candidate-exact. It does not widen the scientific claims beyond
their audited scopes: projectivity across budgets, unbounded histories,
optimal/polynomial scaling, arbitrary topologies, path-space/strong-Markov
packaging, continuum limits, runtime byte conformance, and empirical execution
remain outside this rollup. No experiment was run and no scientific result,
opaque-audit artifact, or generated projection was changed by the referee.

The fused suites must not be rerun for this candidate. Any repair or changed
candidate requires a new commit and a new review id.
