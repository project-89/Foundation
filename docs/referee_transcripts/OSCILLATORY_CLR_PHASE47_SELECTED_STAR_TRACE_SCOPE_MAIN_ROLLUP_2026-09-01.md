# Oscillatory CLR Phase 47 selected-star trace packet-scope main-rollup referee report

**Date:** 2026-09-01

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `68d5f41bb079b3cac7f4afa717b00a1924cb3fbe` |
| candidate commit | `80f6e785e156c33b61bc9edce6f78a3e425d8793` |
| candidate tree | `a25b91808f4b2c124e3a70d8c1fc0edd58d050e4` |
| review id | `phase47-selected-star-trace-scope-80f6e785-20260901-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_SELECTED_STAR_TRACE_SCOPE_MAIN_ROLLUP_2026-09-01.md` |

Before invocation, the controller worktree was clean at the candidate commit and
tree, `refs/heads/main` was the expected commit, and the candidate was a
fast-forward descendant of that `main`. The packet was `proposed`; its author
was `codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and all 17 candidate paths plus this reserved report
path were inside packet scope. The changed-path list SHA-256 was
`df2ab7b51ed0237a50d7a768aad449ad5ae9198ee617b3465dec42e44b955525`.

The exact candidate delta was:

1. `experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-9053d54e3b9a110062ea30811e95b944/AMEND_PHASE47_SELECTED_STAR_TRACE_SCOPE.g0.8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b.operational.json`
3. `experiments/lm_core/reconciliation/v2_receipts/lmw2-9053d54e3b9a110062ea30811e95b944/PHASE47_SELECTED_STAR_TRACE_PACKET_SCOPE_DECISION_2026-09-01.md`
4. `experiments/lm_core/reconciliation/v2_receipts/lmw2-9053d54e3b9a110062ea30811e95b944/PHASE47_SELECTED_STAR_TRACE_PACKET_SCOPE_SOFTWARE_REVIEW_2026-09-01.md`
5. `generated/living_mind_inventory.json`
6. `generated/program_graph.json`
7. `generated/program_status.md`
8. `program/events/20260901T075033Z-LM-CORE-RIG-handoff-d96071097508.json`
9. `program/events/20260901T075855Z-LM-CORE-RIG-handoff-f91a61ab65e5.json`
10. `program/events/20260901T080543Z-LM-CORE-RIG-handoff-373993733b1a.json`
11. `program/events/20260901T080601Z-LM-CORE-RIG-handoff-c5721c4bede9.json`
12. `program/events/20260901T081808Z-LM-CORE-RIG-handoff-3945de58b9ea.json`
13. `program/events/20260901T081831Z-LM-CORE-RIG-handoff-f6395a8f833a.json`
14. `program/living_mind/work_objects/lmw2-9053d54e3b9a110062ea30811e95b944/candidate/2fae2369c528377fb84643f95886b3455998c271d96c6d0e93975b322f3086e2.json`
15. `program/living_mind/work_objects/lmw2-9053d54e3b9a110062ea30811e95b944/decision/1788a709477a5cf953d6f35ef0161a78942b6088d4520c239794df27948bcb17.json`
16. `program/living_mind/work_objects/lmw2-9053d54e3b9a110062ea30811e95b944/review/e9e28aa8e3af08b6d78cf7a0d806f9b1747d0bfb6d10c53d5a5fa235df0db38c.json`
17. `program/packets/LM-CORE-RIG.json`

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.80f6e785e156c33b61bc9edce6f78a3e425d8793.json`,
SHA-256
`951580f20ccf962acd25b25c257e56ff6cd105993a3f17a975da61621c4872ae`.
It had `review_eligible=true`, no blockers, and exact bindings to the candidate,
tree, expected main, packet, owner role, controller, changed paths, and report
path.

The seven readiness records were invocation `1`, exit `0`, and their logs
rehash as follows:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `9f5fb646d70e8e2112720c2649eae8700cc8af945f7b0d481489fa4da9d1421a` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `087b770485b5a57c29dc0d8144965ce74b5ec9364c47a6b28bdd084b51e8c5ac` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `eb26ba267250b80cac12de37917ea3ccb535f264d727ab5aa134603fcb257921` |

## Sole fused invocation

The review transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase47-selected-star-trace-scope-80f6e785-20260901-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate 80f6e785e156c33b61bc9edce6f78a3e425d8793 \
  --expected-main 68d5f41bb079b3cac7f4afa717b00a1924cb3fbe \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_SELECTED_STAR_TRACE_SCOPE_MAIN_ROLLUP_2026-09-01.md \
  --owner-role author \
  --cache-source /private/tmp/foundation-phase42-independent.A6ThhJ/.lake \
  --python /Users/parzival/.pyenv/versions/3.11.2/bin/python3
```

The source cache was admitted through the controller's cache preflight. Its
Foundation receipt key was
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
The controller's clone census covered 151742 regular files, 4013 directories,
and 3 symlinks. Canonical clone content was bound by manifest SHA-256
`ac8f1b61e2c30d93ab33e5d082dd7bfc30b8c18c574cd8a42910b4b85f7813d1`;
all regular-file inodes were distinct from the source and all bytes and symlink
targets matched.

The offline Lean-cache preflight returned exit `0` in `14.56314` seconds. It
verified 8492 up-to-date jobs and 8113 Mathlib artifacts. Its 161-byte log
SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2811.284161 | 113098 | `49252acc28d278612094662473a0bb6c3adad3cfb82fd4b8583dcadcc3fd0d59` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 949.055006 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 664.424606 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

All four preflight/suite logs rehash to the values sealed in the immutable
attestation.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- the strict program/currentness preflight passed with 31 claims, 20 packets,
  1735 events, 18 organs, 535 Lean nodes, 35 valid research hypotheses, and 43
  valid backlog records;
- the Lean build completed successfully with 8701 jobs;
- GenViews reported 535 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the 219-case Foundation regression corpus completed `OK` with one skip;
- the 715-case Living Mind regression corpus completed `OK`;
- the 38-case reconciliation regression slice and six quarantined N2
  strict-minimum instrument regressions completed `OK`; and
- generated-view, formal, numeric, empirical, and frozen-verdict certificate
  gates passed.

Existing Lean linter warnings were emitted, but no warning was a gate failure.
The candidate adds no Lean source. This full build protects repository
currentness and governance integrity and does not convert packet path authority
into a reviewed theorem.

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
was commit `80f6e785e156c33b61bc9edce6f78a3e425d8793`, tree
`a25b91808f4b2c124e3a70d8c1fc0edd58d050e4`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Packet-scope closure judgment

This candidate closes the registered Living Mind v2 engineering precursor
`lmw2-9053d54e3b9a110062ea30811e95b944`, display id
`LMFORMAL_PHASE47_SELECTED_STAR_TRACE_SCOPE_001`, generation 0, WorkSpec
SHA-256
`8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b`.
The exact causal objects are:

- Candidate `2fae2369c528377fb84643f95886b3455998c271d96c6d0e93975b322f3086e2`;
- independent software Review
  `e9e28aa8e3af08b6d78cf7a0d806f9b1747d0bfb6d10c53d5a5fa235df0db38c`,
  verdict `PASS`, no punches; and
- independent Decision
  `1788a709477a5cf953d6f35ef0161a78942b6088d4520c239794df27948bcb17`,
  disposition `complete`.

The producer was `codex-retention-builder-v1-4`; the software reviewer was
`fresh-lm-core-software-referee`; and the decision maker was
`fresh-lm-core-evidence-adjudicator`. Their actor/session identities are
distinct from the author and from one another where the WorkSpec requires
separation.

The packet preimage of `program/packets/LM-CORE-RIG.json` was canonical stable
JSON with 98 unique `write_scope` entries, 9859 bytes, SHA-256
`87bab37f85c4424cb843ce94c5c62c001f31d37d846a7f7ccac9d2e96e2e95e7`,
and Git blob `ec6346d1511e81ab0cf85044b354ad0d594b25df`. The exact postimage has
101 unique entries, 10145 bytes, SHA-256
`e16ee666189a89625d730143c3390c4a19127b2cc303ee8caa7213e38e131420`,
and Git blob `a5ea6c4185568bc84fdf71c1d3f416088e6c7960`.

Every non-`write_scope` field is unchanged. The exact prior 98-entry sequence
is preserved, followed once each and in this exact order by:

1. `Foundation/Rung0_Substrate/FiniteMarkedJumpCensor.lean`
2. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace.lean`
3. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime.lean`

The focused operational receipt is 3673 bytes, SHA-256
`4a34c26a530d12f5d53beb475fe39d7dd6eda02a81231d695cb0c8b3eaf2676b`,
and Git blob `b3e36042f09576af11b464f705d32fcc0e14fbe6`. It binds the registered
command and environment, exit zero, the exact packet postimage, a 246-byte
stdout stream with SHA-256
`54de34ff755704d1481f0b741fb1d2cacd0d479202176bfd51b492d9c5688cfd`,
and empty stderr.

The independent software report is 9397 bytes, SHA-256
`9c52e44a14458eea4d078246fc3f7f73a5191f92316250244649119952e52c59`.
It resisted object/actor substitution, fourth-path injection, path reorder or
duplication, other-field drift, argv/environment/stream substitution,
Candidate-seal transplant, lineage transplant, Lean-source smuggling, and
claim laundering. The integration and Decision lineage retains these exact
bindings.

No candidate path ends in `.lean`, and all three newly authorized Lean paths
remain absent from the reviewed candidate tree. Completion grants only the
rung-0 authority fact that these names now belong to the future write scope of
`LM-CORE-RIG`.

It does not create, inspect, execute, validate, qualify, adjudicate, activate,
or integrate Lean source. It grants no invariant, censor, selected-star,
jump-clock, physical-time, asymptotic, theorem, proof, formal, scientific,
empirical, Living Mind capability, integration, safety, or architecture-rung
credit. Every such claim requires its own later registered causal closure.

## Immutable local custody

The fuse was consumed at `2026-09-01T08:41:20.540978+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-01T08:41:20.541679+00:00` through
`2026-09-01T09:56:55.130088+00:00`.

The candidate and review fuse records are byte-identical, each 1370 bytes,
with SHA-256
`c35a17aaa57acadc5c2b8e5d5f143d6b3ed22f6039daa3264220949068627a0a`.
The immutable attestation is
`attestations/phase47-selected-star-trace-scope-80f6e785-20260901-v1.json`,
6683 bytes, SHA-256
`eef71a2485832067c3984c414c639c05328f8f1b666011d95fa66eec5d8ae298`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`.

The attestation retains the exact log and telemetry custody root for the
completed transaction.

## Referee judgment and cutover boundary

**PASS.** The exact Phase 47 selected-star trace packet-scope closure candidate
earned one green fused review transaction, including both hostile controls,
and is eligible for the separate guarded `review-cutover` transaction. This
report does not itself move `main`; at report preparation time `main` remained
`68d5f41bb079b3cac7f4afa717b00a1924cb3fbe`.

The verdict is candidate-exact and packet-authority-exact. It validates the
creditless 98-to-101 path-scope amendment and its completed v2 custody chain.
It does not validate a Phase 47 theorem, reachable `LocalSharpGood` invariant,
marked-jump censor, selected-star correspondence, sharp constant,
continuous-time result, infinite-volume process, physical realization,
runtime witness, experiment, or device claim.

No experiment was run and no scientific result or Lean source was changed by
the referee. The fused suites must not be rerun for this candidate. Any repair
or changed candidate requires a new commit and a new review id. The cutover
target is candidate `80f6e785e156c33b61bc9edce6f78a3e425d8793`, never the
report-only child commit.
