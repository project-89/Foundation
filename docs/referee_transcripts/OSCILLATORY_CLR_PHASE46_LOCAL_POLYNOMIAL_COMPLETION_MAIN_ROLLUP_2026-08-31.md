# Oscillatory CLR Phase 46 local-polynomial-completion main-rollup referee report

**Date:** 2026-08-31

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `ba3be6e8227406a66d9c4f177093dc0841256d20` |
| candidate commit | `d56a5c1a96600cd618ef45fef3d5c206924f5fdd` |
| candidate tree | `6b9da3623a334512a93f2a15f66cbc284d46b120` |
| review id | `phase46-local-polynomial-main-rollup-d56a5c1a-20260831-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE46_LOCAL_POLYNOMIAL_COMPLETION_MAIN_ROLLUP_2026-08-31.md` |

Before invocation, the controller worktree was clean at the candidate commit and
tree, `refs/heads/main` was the expected commit, and the candidate was a
fast-forward descendant of that `main`. The packet was `proposed`; its author
was `codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and both the 20-path candidate delta and this reserved
report path were inside packet scope.

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.d56a5c1a96600cd618ef45fef3d5c206924f5fdd.json`,
SHA-256
`c249427e89f7e1b14e885d32bff818b03ae9a34828415a1758cede34e8de54ec`.
It had `review_eligible=true`, no blockers, and exact bindings to the candidate,
tree, expected main, packet, owner role, controller, and report path.

The seven readiness records were invocation `1`, exit `0`, and their logs
rehash as follows:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `2a693918936bbe7f083975ec22aca16ac5947fd711290dbc5e1756fe9d789381` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `ca38d8c32ca0c6d54591c4b555dbe4cd4097e5d69ed2be398de4538a26bf7573` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `194a9c2b3cb7eae5cc0d0c1b16f88e4d96b126f7bd1b9a207f1906f0cf8b0a9f` |

No review fuse existed for either this review id or this candidate before the
transaction.

## Sole fused invocation

The transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase46-local-polynomial-main-rollup-d56a5c1a-20260831-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate d56a5c1a96600cd618ef45fef3d5c206924f5fdd \
  --expected-main ba3be6e8227406a66d9c4f177093dc0841256d20 \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE46_LOCAL_POLYNOMIAL_COMPLETION_MAIN_ROLLUP_2026-08-31.md \
  --cache-source /private/tmp/foundation-phase42-independent.A6ThhJ/.lake \
  --output-root /private/tmp/foundation-review-phase46-local-polynomial-d56a5c1a-20260831-v1
```

The source cache was admitted through the controller's cache preflight. Its
Foundation receipt key was
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
The controller's clone census covered 151742 regular files, 4013 directories,
and 3 symlinks. Canonical clone content was bound by manifest SHA-256
`ac8f1b61e2c30d93ab33e5d082dd7bfc30b8c18c574cd8a42910b4b85f7813d1`;
all regular-file inodes were distinct from the source and all bytes and symlink
targets matched.

The offline Lean-cache preflight returned exit `0` in `14.837905` seconds. It
verified 8492 up-to-date jobs and 8113 Mathlib artifacts. Its 161-byte log
SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2870.653968 | 113206 | `478b19b3e65176a9f0e829b33906637a7770de4df3f7c449e6d9852fba5aa206` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 964.469121 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 685.388691 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

All four preflight/suite logs were independently rehashed after the transaction
and matched the immutable attestation.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- the Lean build completed successfully with 8701 jobs;
- the generic finite ranked-progress absorption theorem and the Phase 46
  phase-local law, direct-jump, direct-absorption, and continuous-time
  completion modules all compiled;
- GenViews reported 535 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the 219-case Foundation regression corpus completed `OK` with one skip;
- the Phase 46 opaque audit and its historical Phase 43--45 binding guards
  remained sealed; and
- the Living Mind corpus and the remaining formal, numeric, empirical, and
  frozen-verdict certificate gates passed with generated views current.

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
was commit `d56a5c1a96600cd618ef45fef3d5c206924f5fdd`, tree
`6b9da3623a334512a93f2a15f66cbc284d46b120`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Immutable local custody

The fuse was consumed at `2026-09-01T03:00:31.032642+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-01T03:00:31.033175+00:00` through
`2026-09-01T04:17:47.308005+00:00`.

The two candidate/review fuse records are byte-identical, with SHA-256
`a677097402996ee6ea9dd454a8d16fdf66963cae5d1f7b45ce0347c70b995bf1`.
The immutable attestation is
`attestations/phase46-local-polynomial-main-rollup-d56a5c1a-20260831-v1.json`,
SHA-256
`2e39b0af219311e6e7c956bfc2562858dddea3e2268ffc9243f2f123b119b87d`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`.

The disposable positive and hostile worktrees were removed after the green
result. The log and telemetry custody root remains
`/private/tmp/foundation-review-phase46-local-polynomial-d56a5c1a-20260831-v1`.

## Referee judgment and boundary

**PASS.** The exact Phase 46 local-polynomial-completion candidate earned one
green fused review transaction, including both hostile controls, and is
eligible for the separate guarded `review-cutover` transaction. This report
does not itself move `main`; at report preparation time `main` remained
`ba3be6e8227406a66d9c4f177093dc0841256d20`.

The verdict is candidate-exact. For each fixed finite raw-record budget, the
reviewed package proves the strictly weaker phase-local sibling while retaining
the global selector, a genuine selected-star route with cap four, ranked
almost-sure absorption with expected jump count `O((m+1)^5)`, and finite
physical completion with expectation `O((m+1)^4)`. It does not widen those
claims to optimal exponents, sharp constants, cross-budget projectivity,
unbounded histories, arbitrary topologies, cadlag/semigroup/strong-Markov
packaging, infinite-volume or continuum limits, runtime conformance, or
empirical execution.

No experiment was run and no scientific result, opaque-audit artifact, or
generated projection was changed by the referee. The separate creditless
Phase 47/48--54 research-intake commit was not applied and is outside this
candidate and verdict.

The fused suites must not be rerun for this candidate. Any repair or changed
candidate requires a new commit and a new review id.
