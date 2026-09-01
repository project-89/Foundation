# Oscillatory CLR Phase 47 physical-learning-frontier intake main-rollup referee report

**Date:** 2026-09-01

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `6d30b5bfbef6e03004dc6683de512f140e2b58eb` |
| candidate commit | `4c793660fdda8ed3fd53d9b4f3ba0798e751991f` |
| candidate tree | `5273cf635d365743b294a0612392331f9a7b4427` |
| review id | `phase47-physical-learning-frontier-intake-4c793660-20260901-v2` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_PHYSICAL_LEARNING_FRONTIER_INTAKE_MAIN_ROLLUP_2026-08-31.md` |

Before invocation, the controller worktree was clean at the candidate commit and
tree, `refs/heads/main` was the expected commit, and the candidate was a
fast-forward descendant of that `main`. The packet was `proposed`; its author
was `codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and all nine candidate paths plus this reserved report
path were inside packet scope. The changed-path list SHA-256 was
`6377fbcb8a8888dc3bf6da9c2acf4f23f63d03b01441025b583c71e1b08ef9b4`.

The exact candidate delta was:

1. `experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`
2. `experiments/lm_core/research_manifests/lmw2-9053d54e3b9a110062ea30811e95b944.json`
3. `generated/living_mind_inventory.json`
4. `generated/program_graph.json`
5. `generated/program_status.md`
6. `program/events/20260901T050511Z-LM-CORE-RIG-handoff-c7165619f282.json`
7. `program/living_mind/work_objects/lmw2-9053d54e3b9a110062ea30811e95b944/work_spec/8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b.json`
8. `program/research_backlog/RSCH-d28a12a88853f3a40633.json`
9. `program/research_backlog/RSCH-da622ed4f0e74fd717e3.json`

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.4c793660fdda8ed3fd53d9b4f3ba0798e751991f.json`,
SHA-256
`dec77946ee8da30b9623dd09750593bd1042410cf44a0cd97fc58d39dd401995`.
It had `review_eligible=true`, no blockers, and exact bindings to the candidate,
tree, expected main, packet, owner role, controller, changed paths, and report
path.

The seven readiness records were invocation `1`, exit `0`, and their logs
rehash as follows:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `8a0b006c14f18518ce5b0dcb553a53af4fed58a6a8b90a811313452d2a1aa5e1` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `087b770485b5a57c29dc0d8144965ce74b5ec9364c47a6b28bdd084b51e8c5ac` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `69b3e11ae65851b76a2e665a0561e0d5ed1bdf34a59169374910e09636f480ab` |

## Recovery lineage

The first Phase 47 intake review candidate,
`41a2436be5d808a4d14eca358dbd773eb294eba0`, was consumed by review id
`phase47-physical-learning-frontier-intake-41a2436b-20260901-v1` and ended red.
Its positive suite reached the Living Mind publisher tests, where disk-space
guards replaced the expected fixture errors with `insufficient free disk for
content-addressed corpus promotion`. That red attestation is immutable at
SHA-256
`00d0f16b3ffb9aed35a402da046fa4257f1953ec6cbd17403e0622d792a43ecb`.
The consumed candidate was not retried.

After environmental cleanup, the author created the distinct correction commit
`4c793660fdda8ed3fd53d9b4f3ba0798e751991f` as the sole-parent child of
`41a2436be5d808a4d14eca358dbd773eb294eba0`. Both commits have the identical
tree `5273cf635d365743b294a0612392331f9a7b4427`; the correction changes candidate
identity without changing intake bytes. It received a new readiness receipt,
new review id, and new single-use fuse. This report judges only that correction
candidate and the successful second transaction.

## Sole fused invocation

The recovery transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase47-physical-learning-frontier-intake-4c793660-20260901-v2 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate 4c793660fdda8ed3fd53d9b4f3ba0798e751991f \
  --expected-main 6d30b5bfbef6e03004dc6683de512f140e2b58eb \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_PHYSICAL_LEARNING_FRONTIER_INTAKE_MAIN_ROLLUP_2026-08-31.md \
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

The offline Lean-cache preflight returned exit `0` in `14.998887` seconds. It
verified 8492 up-to-date jobs and 8113 Mathlib artifacts. Its 161-byte log
SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2861.762247 | 113140 | `abfb90167e8151a1c333ef3d4dd7eaaf32178c779b758329996be4f2a9c7ca26` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 981.157351 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 669.511422 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

All four preflight/suite logs rehash to the values sealed in the immutable
attestation.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- the strict program/currentness preflight passed with 31 claims, 20 packets,
  1729 events, 18 organs, 535 Lean nodes, 35 valid research hypotheses, and 43
  valid backlog records;
- the Lean build completed successfully with 8701 jobs;
- GenViews reported 535 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the 219-case Foundation regression corpus completed `OK` with one skip;
- the 715-case Living Mind regression corpus completed `OK`;
- the six quarantined N2 strict-minimum instrument regressions completed `OK`;
  and
- generated-view, formal, numeric, empirical, and frozen-verdict certificate
  gates passed.

Existing Lean linter warnings were emitted, but no warning was a gate failure.
The candidate adds no Lean source; this full build protects repository
currentness and governance integrity and does not convert the intake records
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
was commit `4c793660fdda8ed3fd53d9b4f3ba0798e751991f`, tree
`5273cf635d365743b294a0612392331f9a7b4427`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Intake judgment and claim boundary

The two added backlog records are valid, explicitly creditless, non-executing
agent proposals in `queued_for_scoping` status:

- `RSCH-d28a12a88853f3a40633` is the P0 Phase 47 reachable-causal-locality and
  selected-star-trace proposal. It requires later scoping, proof or refutation
  of the reachable `LocalSharpGood` invariant, an ambient adaptedness
  counterexample, exact marked-event correspondence, and honest two-sided
  jump-clock and physical-time bounds.
- `RSCH-da622ed4f0e74fd717e3` is the P1 Phase 48--54 closure spine. It orders
  cadlag/strong-Markov packaging, robustness, topology abstraction,
  infinite-volume construction, oscillator coarse-graining, energy accounting,
  and a preregistered device protocol without claiming any of them complete.

The candidate also registers Living Mind v2 work object
`lmw2-9053d54e3b9a110062ea30811e95b944`, object SHA-256
`8ee368ef2822947d08324205d8c579733fe74653e7a4f2d07bf3914a2358917b`,
with its companion research manifest and author handoff event. Its sole command
is a future engineering precursor that, after separate producer execution and
software review, may append exactly these three paths to `LM-CORE-RIG`:

1. `Foundation/Rung0_Substrate/FiniteMarkedJumpCensor.lean`
2. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace.lean`
3. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTraceContinuousTime.lean`

The command binds the packet preimage to 9859 bytes, SHA-256
`87bab37f85c4424cb843ce94c5c62c001f31d37d846a7f7ccac9d2e96e2e95e7`,
and blob `ec6346d1511e81ab0cf85044b354ad0d594b25df`; it binds the planned
postimage to 10145 bytes, SHA-256
`e16ee666189a89625d730143c3390c4a19127b2cc303ee8caa7213e38e131420`,
and blob `a5ea6c4185568bc84fdf71c1d3f416088e6c7960`.

That packet amendment has not been executed by this candidate or this referee.
The WorkSpec grants only future path authority. It creates no Lean file and
grants no invariant, censor, selected-star, jump-clock, physical-time,
asymptotic, theorem, scientific, empirical, integration, capability, or Living
Mind rung credit. Phase 47 science still requires the later normal producer,
software-review, decision, integration, and theorem-review chain.

## Immutable local custody

The fuse was consumed at `2026-09-01T06:25:15.905407+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-01T06:25:15.906110+00:00` through
`2026-09-01T07:42:27.312326+00:00`.

The candidate and review fuse records are byte-identical, with SHA-256
`c08189aec729ce3bb7111112716104f4d7f5ec802dc447ada3ba52da9d58f483`.
The immutable attestation is
`attestations/phase47-physical-learning-frontier-intake-4c793660-20260901-v2.json`,
SHA-256
`0093256f1c9846f010967a2c97c1490bf4f7f5a4a27e4ee982372c5c3f7ce128`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`.

The disposable positive and hostile worktrees were removed after the green
result. The attestation retains the exact log and telemetry custody root for
the completed transaction.

## Referee judgment and cutover boundary

**PASS.** The exact Phase 47 physical-learning-frontier intake candidate earned
one green fused review transaction, including both hostile controls, and is
eligible for the separate guarded `review-cutover` transaction. This report
does not itself move `main`; at report preparation time `main` remained
`6d30b5bfbef6e03004dc6683de512f140e2b58eb`.

The verdict is candidate-exact and administrative/scoping-exact. It validates
the two creditless intake records, the registered creditless packet-scope
WorkSpec, its handoff, and the current generated projections. It does not
validate a Phase 47 theorem, selected-star invariant, marked censor, sharp
constant, continuous-time result, infinite-volume process, physical
realization, runtime witness, experiment, or device claim.

No experiment was run and no scientific result or Lean source was changed by
the referee. The fused suites must not be rerun for this candidate. Any repair
or changed candidate requires a new commit and a new review id. The cutover
target is candidate `4c793660fdda8ed3fd53d9b4f3ba0798e751991f`, never the
report-only child commit.
