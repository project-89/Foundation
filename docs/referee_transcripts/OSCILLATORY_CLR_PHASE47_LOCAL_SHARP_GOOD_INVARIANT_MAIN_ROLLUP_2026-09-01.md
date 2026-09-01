# Oscillatory CLR Phase 47 local sharp-good invariant main-rollup referee report

**Date:** 2026-09-01

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` | `10f1add5080c4eedb3848375f69f335600d57090` |
| candidate commit | `58d0e0304832d9b77268f789915555b9987de2b7` |
| candidate tree | `b0e7e217951597fd84862b0d31e977438e30c407` |
| review id | `phase47-local-sharp-good-invariant-58d0e030-20260901-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_LOCAL_SHARP_GOOD_INVARIANT_MAIN_ROLLUP_2026-09-01.md` |

Before invocation, the controller worktree was clean at the exact candidate
commit and tree, `refs/heads/main` was the expected commit, and the candidate
was a descendant of that `main`. The packet was `proposed`; its author was
`codex-runtime-author`; its independently assigned referee was
`fresh-runtime-referee`; and all 15 candidate paths plus this reserved report
path were inside packet scope. The changed-path list SHA-256 was
`6144c42e2efe18ac057e3c912a3a7a43199325e3e3dcf5e5314306d7a4fe8a90`.

The candidate delta contains exactly one Lean source, its focused operational
receipt, the completed Candidate/Review/Decision custody objects and reports,
four handoff events, and the corresponding formal-map and generated-view
updates. No generic censor or continuous-time selected-star source is present.

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.58d0e0304832d9b77268f789915555b9987de2b7.json`,
10,559 bytes, SHA-256
`f27f837cd258fa3f9c73e600c6d8e100b29a7d9ff5f586f6bcce85d6dbf396e4`.
It had `status=green`, `review_eligible=true`, no blockers, and exact bindings
to the candidate, tree, expected main, packet, owner role, controller, changed
paths, and report path.

The seven readiness records were each invocation `1` and exit `0`:

| Check | Log SHA-256 |
|---|---|
| `program-strict` | `1a04208f161c0db543849dc78aa4b3e0962c7f3e6a7c566a74814ad2eae337ed` |
| `program-views` | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | `087b770485b5a57c29dc0d8144965ce74b5ec9364c47a6b28bdd084b51e8c5ac` |
| `living-mind-status` | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | `6b43073ee747eedeef5fa763ed31c33c7ee406641d4505ba675d3a4fb626689d` |

## Sole fused invocation

The review transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase47-local-sharp-good-invariant-58d0e030-20260901-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate 58d0e0304832d9b77268f789915555b9987de2b7 \
  --expected-main 10f1add5080c4eedb3848375f69f335600d57090 \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE47_LOCAL_SHARP_GOOD_INVARIANT_MAIN_ROLLUP_2026-09-01.md \
  --owner-role author \
  --cache-source /private/tmp/foundation-phase42-independent.A6ThhJ/.lake \
  --python /Users/parzival/.pyenv/versions/3.11.2/bin/python3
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

The Lean-cache preflight returned exit `0` in `14.678933` seconds, verifying
8,492 up-to-date jobs and 8,113 Mathlib artifacts. Its 161-byte log SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2808.457936 | 113134 | `fcdead6fc658cf7712be73bfb30e4c44b4ae3b2ff1d0b01e89f0eddb8d8967f4` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 947.122327 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 666.039874 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

The immutable-attestation validator independently rehashed every readiness,
preflight, suite, and fuse artifact after the transaction and accepted the
complete binding.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- strict program/currentness checks passed with 31 claims, 20 packets, 1,741
  events, 18 organs, and 535 Lean nodes;
- the repository Lean build completed successfully with 8,701 jobs;
- GenViews reported 535 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the 219-case Foundation regression corpus, 38-case reconciliation slice,
  715-case Living Mind corpus, and six quarantined strict-minimum instrument
  regressions completed successfully; and
- generated-view, formal-map, research, numerical, empirical, and
  frozen-verdict certificate gates remained current.

Existing Lean linter warnings were emitted, but none was a gate failure. The
new selected-star module intentionally has no `NodeMeta` and is not added to
the `Foundation.lean` umbrella in this candidate. Its focused elaboration and
45-declaration axiom audit therefore remain bound by the registered operational
receipt and completed independent software Review; the full repository build
does not inflate that evidence into umbrella or registry integration.

### Negative gates

The two hostile harnesses behaved as load-bearing traps:

1. `ci/negative_test.sh` injected the proved node
   `Foundation.NegTest.fake_proven`. GenViews turned red because its basis
   contained `sorryAx`, and the harness reported `NEGATIVE TEST PASS`.
2. `ci/rung_negative_test.sh` injected `Foundation.RungNegTest.leaky` at rung
   0 with a dependency on `Foundation.Rung2.bravais_rank_bound` at rung 2.
   GenViews turned red on that upward rung leak, and the harness reported
   `RUNG NEGATIVE TEST PASS`.

Each harness's injected and restoration phases are the protocol's definition
of one invocation; neither was retried. For the preflight and all three suites,
repository identity before and after was commit
`58d0e0304832d9b77268f789915555b9987de2b7`, tree
`b0e7e217951597fd84862b0d31e977438e30c407`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Formal custody and scientific boundary

This candidate closes generation-zero Work
`lmw2-2a8d316a09bfb20113a1a81cfa43c2ed`, display id
`LMFORMAL_PHASE47_LOCAL_SHARP_GOOD_INVARIANT_001`, WorkSpec
`a6452955919bdca19d7f191e1997bdd72064f2c4526c42dacb3f9cf3c999411f`.
Its exact causal objects are:

- Candidate `7bca4808c24096d6e7e5a5c0cb00e0f7fc27284cbfbd742e986da5de0bd0f252`;
- independent software Review
  `b0fbd581af83a72c48a2fd92fa27fe3a2072b2a7d5e15d7888c42045fdc18ef0`,
  verdict `PASS`, no punches; and
- independent Decision
  `432c3b9a89bab847b31eb9a7fca96c05cf866b00356e152f01802d385008ceb5`,
  disposition `complete`.

The author was `codex-retention-sensitivity-v12-author`, the producer was
`codex-retention-builder-v1-4`, the software reviewer was
`fresh-lm-core-software-referee`, and the decision maker was
`fresh-lm-core-evidence-adjudicator`. Their actor and session identities satisfy
the WorkSpec's separation requirements.

The exact source
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace.lean`
is 38,233 bytes and 848 newline-terminated lines, Git blob
`56850c1178fd2cbcb04d762c3dcb1f0cada9b447`, SHA-256
`70f9bc3dedbb333661c1a52e5b65ab542082ec7a19fe59678a04e2f3f656c9ec`.
Those bytes match the frozen donor and the v2 Candidate. The committed focused
operational receipt is 10,921 bytes, SHA-256
`657a4b09889373b1aa214e76f492e2eb69f7caf0c9279c066a52f0c262578245`.

The positive registered execution was the explicit copy-on-write retry
`20260901T105732Z-fa43c2ed-qualify-phase47-local-sh-a2088707`, runtime-receipt
self-digest
`8d515bc5ff74ca02f2827107d31a80ff023e1e49ea8da113ba460945348cde76`.
It returned exit zero, empty stderr, and the exact Candidate seal. The earlier
launch
`20260901T105514Z-fa43c2ed-qualify-phase47-local-sh-dbea0f0c` is retained only
as a cache-custody scar: it had no command exit or output streams, an
unprepared canonical cache, and Candidate status `not_attempted`. It supplies
no positive theorem evidence.

The focused receipt binds all 45 registered public declarations and permits
only `Classical.choice`, `Quot.sound`, and `propext`; `sorryAx` is rejected.
The completed software Review independently resisted donor/source transplant,
scope smuggling, cache-scar laundering, command or stream substitution,
declaration/axiom drift, locality inflation, reachability/ambient confusion,
and credit laundering.

The accepted credit-false Rung-0 surface establishes only:

1. `LocalSharpGood`, canonical initial goodness, adjacent-task
   incompatibility, deterministic move closure, positive direct-row closure,
   finite-skeleton support closure, and almost-everywhere all-coordinate
   reachable goodness;
2. accepted writes from sharp-good sources as source-relative
   `LocalPhaseMove` selected-star transitions;
3. exact history and source-current star-profile preservation for positive
   unmarked transitions; and
4. an explicit `m >= 2` adapted ambient outside-star accepted-write
   counterexample, proved not sharp-good and not selected-star.

“Local” is source-relative phase-edge locality. The global `selectUniqueHot`
controller is not proved spatially local, and the ambient counterexample is not
a reachable-goodness result.

Completion grants no marked censor, literal `tsum` or occupation identity,
expectation or asymptotic bound, jump-count or physical-time completion
theorem, continuous-time selected-star trace, cadlag or strong-Markov theorem,
cross-budget projectivity, infinite-volume theorem, `NodeMeta`, umbrella or
registry integration, empirical or scientific result, runtime or device
capability, Living Mind capability, safety claim, or architecture-rung credit.

## Immutable local custody

The fuse was consumed at `2026-09-01T11:58:33.181850+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-01T11:58:33.182552+00:00` through
`2026-09-01T13:14:08.048492+00:00`.

The candidate and review fuse paths are the same immutable inode and contain
the same 1,372 bytes, SHA-256
`a2f9641e86bcc03fa106ccb7c2422e4c9d56789391732f17d08e0b1f8b08b407`.
The immutable attestation is
`attestations/phase47-local-sharp-good-invariant-58d0e030-20260901-v1.json`,
6,694 bytes, SHA-256
`3ced7a98f8305bb43f3b137a777f89fb6e16f563b135a7058236f3bcff239100`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`, and its
full validator recomputes green after the run.

The attestation retains the exact log and telemetry custody root for the
completed transaction.

## Referee judgment and cutover boundary

**PASS.** The exact Phase 47 local sharp-good invariant candidate earned one
green fused review transaction, including both hostile controls, and is
eligible for the separate guarded `review-cutover` transaction. This report
does not move `main`; at report preparation time `main` remained
`10f1add5080c4eedb3848375f69f335600d57090`.

The verdict is candidate-exact and claim-ceiling-exact. It integrates the
finite reachable invariant, source-relative selected-star marking, unmarked
inertness, and explicit ambient counterexample under the completed creditless
v2 custody chain. It does not certify the generic marked-jump censor, selected
occupation or expectation formulas, sharp asymptotics, continuous time,
strong Markov structure, projective families, or infinite volume.

No experiment was run, and the referee changed no scientific source,
governance object, generated projection, or cache. The fused suites must not be
rerun for this candidate. Any repair or changed candidate requires a new commit
and a new review id. The cutover target is candidate
`58d0e0304832d9b77268f789915555b9987de2b7`, never the report-only child
commit.
