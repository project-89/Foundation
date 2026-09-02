# Oscillatory CLR Phase 48 local-volume rate-stabilization main-rollup referee report

**Date:** 2026-09-02

**Role:** fresh independent formal/software referee

**Actor assignment:** `fresh-runtime-referee`

**Packet:** `FND-LEAN-MIND-BRIDGES`

**Verdict:** **PASS — fused review green and cutover-eligible for the exact candidate below**

## Exact review boundary

| Binding | Exact value |
|---|---|
| expected `main` commit | `0f359ece287a99304826655ac8851d006f968022` |
| expected `main` tree | `7f24d441cffcaaed21ed339733e0f94e08cb6380` |
| candidate commit | `13997a0cf6c2f2589b96a8e5f4ea8474de209b2f` |
| candidate tree | `50228a7bbe5501d05bd60d3c223eb0b8b7c0aac8` |
| review id | `phase48-local-volume-rate-stabilization-13997a0c-20260902-v1` |
| controller source SHA-256 | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |
| reserved report path | `docs/referee_transcripts/OSCILLATORY_CLR_PHASE48_LOCAL_VOLUME_RATE_STABILIZATION_MAIN_ROLLUP_2026-09-02.md` |

Before invocation, the controller worktree was clean at the exact candidate
commit and tree, `refs/heads/main` was the exact expected commit and tree, and
the candidate was a fast-forward descendant of that main. The packet was
`proposed`; its author was `codex-runtime-author`; its independently assigned
referee was `fresh-runtime-referee`; and all 16 candidate paths plus this
reserved report path were inside packet scope. The controller-format
changed-path-list SHA-256 was
`da71c00d8749d5172a80adc1aebf2a7ed0619b5ec29c6ecaaa0cf2db6b402ab2`.

The exact 16-path candidate census was:

1. `Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization.lean`
2. `experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`
3. `experiments/lm_core/reconciliation/v2_receipts/lmw2-12b188dee455cdb25143fcf89accab7a/PHASE48_LOCAL_VOLUME_RATE_STABILIZATION_DECISION_2026-09-02.md`
4. `experiments/lm_core/reconciliation/v2_receipts/lmw2-12b188dee455cdb25143fcf89accab7a/PHASE48_LOCAL_VOLUME_RATE_STABILIZATION_SOFTWARE_REVIEW_2026-09-02.md`
5. `experiments/lm_core/reconciliation/v2_receipts/lmw2-12b188dee455cdb25143fcf89accab7a/QUALIFY_LOCAL_VOLUME_RATE_STABILIZATION_EXACT_V1.g0.be2d4fddfd4a267a55d3cbcf90688ecb467c2d1ea865f7f1b49f78a9fe6793b3.operational.json`
6. `generated/living_mind_inventory.json`
7. `generated/program_graph.json`
8. `generated/program_status.md`
9. `program/events/20260902T071904Z-LM-CORE-RIG-handoff-cf4f8d8fa355.json`
10. `program/events/20260902T080802Z-LM-CORE-RIG-handoff-cc336a275273.json`
11. `program/events/20260902T082750Z-LM-CORE-RIG-handoff-9fb6bba1bbc3.json`
12. `program/events/20260902T090943Z-LM-CORE-RIG-handoff-8d84d1212747.json`
13. `program/events/20260902T091929Z-LM-CORE-RIG-handoff-85cfca169340.json`
14. `program/living_mind/work_objects/lmw2-12b188dee455cdb25143fcf89accab7a/candidate/b28c1ecbe593dfde702505a09cb6fd2401cb4e5dff87b6a22d0d8216013871b1.json`
15. `program/living_mind/work_objects/lmw2-12b188dee455cdb25143fcf89accab7a/decision/81a0350f382448480b751635f7295cf84c9646b5ee0e62c49f3dff46c717273a.json`
16. `program/living_mind/work_objects/lmw2-12b188dee455cdb25143fcf89accab7a/review/0d3f9ea33ab9c73d387410da06d4ee505e57eae3d84ddc51bc08fd36e97fa908.json`

The exact green owner-readiness receipt was
`readiness/FND-LEAN-MIND-BRIDGES.13997a0cf6c2f2589b96a8e5f4ea8474de209b2f.json`,
10,878 bytes, SHA-256
`715328c69727d1e8dc4c9599a69c825d542b3674f035a0b57f2b1c2a27a68f0d`.
It had `status=green`, `review_eligible=true`, no blockers, and exact bindings
to the candidate, tree, expected main, packet, owner role, controller, changed
paths, and report path.

The seven readiness records were each invocation `1` and exit `0`; their logs
were independently rehashed before and after the fused run:

| Check | Seconds | Bytes | Log SHA-256 |
|---|---:|---:|---|
| `program-strict` | 19.273166 | 82 | `87c91618f45839ae9f99b72f4a2ac4a675f6dc6dd6c3c3d6a5c04eb7a41c7b40` |
| `program-views` | 22.200106 | 22 | `6dd7636ec025a8b64858d94669a76283489ed4e7aa5a799890fd520c58ff3f17` |
| `formal-map` | 19.310563 | 114 | `5569102ae629982e92b7f86b13fdb2816ceb10ab141c4029e637141e8b225cf1` |
| `research-hypotheses` | 8.612934 | 39 | `6997c8f635a36368c99f92c69959dd3eaeac232280a3f084574fe6a6b9a98bbc` |
| `research-backlog` | 0.218559 | 39 | `087b770485b5a57c29dc0d8144965ce74b5ec9364c47a6b28bdd084b51e8c5ac` |
| `living-mind-status` | 0.197510 | 23 | `14f8189162a2a0662cc441f6be7c3baced9073a45358207fcbc6efa2047c442a` |
| `research-intake` | 0.700015 | 104 | `166ad1099043a7ad187097aa5fab8c1957307d8ddafa5fef65a7af63a65cd5e7` |

No fuse existed for either the review id or candidate before the transaction.

## Sole fused invocation

The review transaction was invoked exactly once:

```sh
./foundationctl review-run \
  --review-id phase48-local-volume-rate-stabilization-13997a0c-20260902-v1 \
  --packet FND-LEAN-MIND-BRIDGES \
  --candidate 13997a0cf6c2f2589b96a8e5f4ea8474de209b2f \
  --expected-main 0f359ece287a99304826655ac8851d006f968022 \
  --referee-report docs/referee_transcripts/OSCILLATORY_CLR_PHASE48_LOCAL_VOLUME_RATE_STABILIZATION_MAIN_ROLLUP_2026-09-02.md \
  --cache-source /private/tmp/foundation-phase42-main-cutover.MVGm4Y/worktree/.lake \
  --output-root /private/tmp/foundation-review-phase48-local-volume-rate-stabilization-13997a0c-20260902-v1
```

There was no retry and no parallel independent review or top-level Lake
invocation; Lake's expected compiler-worker fan-out remained beneath the sole
active suite. The source cache was admitted through the controller's offline
cache preflight. Its sole Foundation receipt was 990 bytes with SHA-256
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

The Lean-cache preflight returned exit `0` in `16.947585` seconds, verifying
8,492 up-to-date jobs and 8,113 Mathlib artifacts. Its 161-byte log SHA-256 is
`0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`.

## Exactly-once suite result

| Suite | Exact argv | Invocation | Exit | Seconds | Log bytes | Log SHA-256 |
|---|---|---:|---:|---:|---:|---|
| positive | `bash ci/check.sh` | 1 | 0 | 2847.660828 | 113170 | `a8a96ed07f9236327c59dc5a9eba3658c726212df2a1e204d9e0fe7335825787` |
| negative | `bash ci/negative_test.sh` | 1 | 0 | 944.609905 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | `bash ci/rung_negative_test.sh` | 1 | 0 | 671.063068 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

I independently rehashed the canonical readiness receipt, all seven readiness
logs, the preflight and three suite logs, both fuse indexes, and the canonical
attestation after the transaction; every digest and byte count matched. I also
rechecked the candidate, main, before/after repository identities, suite
invocation counts, cache-clone custody, process death, and disposable-worktree
cleanup. A second read-only sentinel released the SHA-bound post-run custody
with no punch.

### Positive gate

`ci/check.sh` completed `ALL GATES PASS` on the detached exact candidate.
Material observations include:

- strict program/currentness checks passed with 31 claims, 20 packets, 1,768
  events, 18 organs, and 535 Lean nodes;
- the repository umbrella Lean build completed successfully with 8,701 jobs;
- GenViews reported 535 nodes, every `proven` basis inside its allowlist, no
  undeclared `sorry`, and no cross-rung dependency leak;
- the configured Foundation discovery reported 219 tests `OK` with one skip,
  the configured reconciliation slice reported 38 tests `OK`, the configured
  Living Mind discovery reported 715 tests `OK`, and the six quarantined N2
  strict-minimum instrument regressions reported `OK`; and
- generated-view, formal-map, research, numerical, empirical, and
  frozen-verdict certificate gates remained current.

Those counts describe the configured suites that ran; they are not a claim
that every possible repository test was discovered or executed. The
creditless diagnostic telemetry run summary is 19,666 bytes, SHA-256
`d91958380b2c4d4334da7c8c46bc592fa4ef3498ce444d64e201ea14a86c730a`.
It records 21 ordered positive gates, 11 with exact process accounting and 10
with explicitly approved lower-bound accounting. Its global process-accounting
flag is false and its own semantics say unknowns remain incomplete. In
particular, telemetry attributed subprocess evidence to 118 of the 219
Foundation tests and 211 of the 715 Living Mind tests. These diagnostic
receipts support only their stated exact-or-lower-bound observations; they are
nonexhaustive and grant no execution-review, integration, or scientific
credit.

Existing Lean linter warnings were emitted, but none was a gate failure. The
new local-volume stabilization module intentionally has no `NodeMeta`
declaration and is not imported by the `Foundation.lean` umbrella in this
candidate. The 8,701-job umbrella build therefore must not be misreported as a
fresh focused elaboration of this standalone file. Its explicit focused
elaboration and ordered 27-declaration axiom audit remain bound by the compact
operational receipt and completed independent software Review; the fused
outer gate validates their exact integration and custody without inflating
that evidence.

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
commit `13997a0cf6c2f2589b96a8e5f4ea8474de209b2f`, tree
`50228a7bbe5501d05bd60d3c223eb0b8b7c0aac8`, detached and clean, with empty
status SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Formal custody and hostile semantic review

This candidate closes generation-zero Work
`lmw2-12b188dee455cdb25143fcf89accab7a`, display id
`LMFORMAL_LOCAL_VOLUME_RATE_STABILIZATION_001`, WorkSpec
`be2d4fddfd4a267a55d3cbcf90688ecb467c2d1ea865f7f1b49f78a9fe6793b3`.
Its exact causal objects are:

- Candidate `b28c1ecbe593dfde702505a09cb6fd2401cb4e5dff87b6a22d0d8216013871b1`;
- independent software Review
  `0d3f9ea33ab9c73d387410da06d4ee505e57eae3d84ddc51bc08fd36e97fa908`,
  verdict `PASS`, no punches; and
- independent Decision
  `81a0350f382448480b751635f7295cf84c9646b5ee0e62c49f3dff46c717273a`,
  disposition `complete`.

The Work depends on completed LocalSelectedStarTrace Decision
`432c3b9a89bab847b31eb9a7fca96c05cf866b00356e152f01802d385008ceb5`
and completed local-volume-rate packet-path-authority Decision
`592d95222b23cc7c5271c55649588e71cd13b762923868704ca5171d0327b5e4`.
The author was `codex-retention-sensitivity-v12-author`, the producer was
`codex-retention-builder-v1-4`, the software reviewer was
`fresh-lm-core-software-referee`, and the decision maker was
`fresh-lm-core-evidence-adjudicator`. Their actor and session identities
satisfy the WorkSpec's required separations.

The frozen donor commit
`fc6f2249736491d65537761795f6e64ca4ed8c59` is a sole-parent child of
`9cc13220cfbb1b3b56e72a9a82448566cb636677`, has tree
`da070b962e7f35a1327ea5791dfb09957c267296`, and adds exactly
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalVolumeRateStabilization.lean`.
Its binary-delta SHA-256 is
`e786eba714c69d73b9b727e17b5c87a261cb18d11292f8daf3d52410cd29398e`.
The same source entered Candidate content commit
`64cbc02be17926d9a376b0b1736815439b5bdb01` / tree
`0d052e144c03968bcd2aa9489a98f2ebcddc3ab6` and survives unchanged in the
reviewed outer candidate. The integrated source is 21,525 bytes and 495
newline-terminated lines, mode `100644`, Git blob
`096432aa80ec280e00171f31030dddf4a076d0e6`, SHA-256
`03ce59cdbc6c427a74c818e70d79a9e49e18dc576c70e13a27d80c1407ce907f`.

The committed compact operational receipt is 24,228 bytes, Git blob
`3d1399b0f6d6a9a0a55d76b2a4d0410343f4ea93`, SHA-256
`51595214bc5692a188e7f555a89d6f9623ab509f203f0ce5178e62634c1f6cac`.
It binds command `QUALIFY_LOCAL_VOLUME_RATE_STABILIZATION_EXACT_V1`, exact
argv SHA-256
`08431e09c8ae11079b6f550ce6a84a04f44bd880849302723280a7fbcdb8624d`,
environment SHA-256
`4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`,
exit zero, 7,992-byte stdout SHA-256
`92a286ede2cd8254ed47fcca25b85a070d62c1132ebc00c5fc141aec08e07e83`,
and empty stderr. This compact receipt is Candidate payload evidence, not a
Living Mind v2 RunReceipt authority object; the WorkSpec requires neither an
immutable RunReceipt nor a separate executor.

The bounded qualification used one explicit `lakefile.toml`, reconfiguration,
rehashing, and no-cache focused target under a 300-second internal wall. It
bound the exact ordered set of 27 public declarations: one `abbrev`, four
`def`, six `noncomputable def`, and sixteen `theorem`. It rejected whole-word
`sorry`, `admit`, `axiom`, `opaque`, `unsafe`, and `native_decide`, rejected
`sorryAx`, admitted only `Classical.choice`, `Quot.sound`, and `propext`, and
found no command directive, `set_option`, `NodeMeta`, or local instance.
That evidence is conditional on the trusted formal runner/toolchain boundary
and sanitized Python startup recorded by the WorkSpec. It does not attest
Python, Git, Lake, or Lean executable bytes, individual `.olean` bytes, an
arbitrary cache, or a hermetic fresh-source rebuild.

The software Review resisted five registered attack classes: object-lineage
or evidence substitution; source, declaration, or proof-token substitution;
arbitrary rate-stability or selector-locality inflation; phase-marginal or
projectivity inflation; and process-limit or credit inflation. Its 9,920-byte
report has SHA-256
`0373ab38afddc34ecdb146d642efd307b2e61f8aa539790b5738d741f2a81b9f`.
The completed Decision report is 10,657 bytes with SHA-256
`1b57cb165a3aff28ba50a1e1a74ed3b67f86299c1142dd3ec663ed688796d108`.

### Review observations retained as scope fences

The PASS software Review has no punches, but its three observations remain
attached to this completion:

1. **Name width.** “Rate stabilization” is wider than the proof. Only the
   initial-coupling, zero-phase, left-boundary-forward clock is proved
   volume-stable. General addressed positivity and a thermal formula do not
   make the rate stable under changes of field, phase, site, direction,
   history, controller, or volume.
2. **Parameter separation.** Physical volume and record budget are separated
   only by `LocalVolumeBudgetState`; the negative theorem returns to the
   diagonal family and increments both. It supplies no fixed-budget
   comparison, full-joint nonprojectivity, kernel or generator incompatibility,
   or general projectivity theorem in either direction.
3. **Execution boundary.** The compact receipt seals repository, dependency,
   build-control, and cache-census identities under its stated trusted runner
   boundary, but not executable bytes, individual `.olean` bytes, arbitrary
   cache contents, or a hermetic fresh-source rebuild.

These observations are walls around the accepted claim, not source defects.

## Exact Rung-0 scientific boundary

The accepted fixed-finite-volume source establishes only:

1. a carrier abbreviation separating physical volume from raw-record budget,
   together with an order-preserving old-site embedding, prefix restriction of
   phase words, and one explicit fresh site in the next volume;
2. strict positivity and the exact thermal formula for a raw rate at a general
   explicit finite-volume field, phase, site, and direction address, plus its
   recovery from the existing proposal wrapper only on an active diagonal
   state;
3. at exactly `initialCoupling`, `zeroPhase`, `leftBoundary`, and forward
   direction, energy increment `2*a`, raw rate
   `phaseRatePrefactor * Real.exp (-a)`, and equality of that one scalar clock
   across every pair of finite volumes;
4. positive fresh-site forward mass in volume `m+1` that collapses to old-phase
   self mass under prefix restriction, while an active smaller-volume direct
   phase marginal has zero phase-self mass;
5. for every `m > 0`, inequality only between the adjacent canonical
   normalized direct **phase marginals** of the diagonal volume=budget family;
   and
6. the exact `m=1` to `m=2` regression of that phase-marginal obstruction.

The nonprojectivity result is a no-go theorem for that adjacent canonical
diagonal phase-marginal comparison. It is not a construction of a projective
family and not a full-joint or fixed-budget result. The raw-rate result is a
single boundary-clock stability theorem, not global, selected, learned-field,
or statewise rate stabilization.

Completion grants no selector or selector locality, selector existence,
current-task compatibility, arbitrary-site, arbitrary-direction,
arbitrary-phase, arbitrary-field, learned-field, statewise, or fixed-budget
rate-stability theorem. It grants no compatible generator, generator
convergence, projectively compatible PMF family or transition kernel,
full-joint restriction, fixed-budget projectivity, or general projectivity.
It grants no process construction, Markov or strong-Markov law, cadlag, Feller,
tightness, nonexplosion or uniform nonexplosion, cylinder-event or other
convergence, infinite-volume existence, thermodynamic limit, or learning
limit. It grants no `NodeMeta`, `Foundation.lean` umbrella or formal registry
integration, empirical or scientific result, runtime or device capability,
Living Mind capability, safety, integration, or architecture-rung credit.

This remains a credit-false Rung-0 source qualification for
`local-volume-rate-stabilization-source-qualification-only-v1` under protocol
owner `RSCH-da622ed4f0e74fd717e3`. It closes neither that intake's Phase48
cadlag/strong-Markov criterion nor its Phase51 infinite-volume criterion.

## Immutable local custody

The fuse was consumed at `2026-09-02T10:23:12.744188+00:00` with
`retry_authorized=false`. The review ran from
`2026-09-02T10:23:12.744885+00:00` through
`2026-09-02T11:39:21.364609+00:00`.

The candidate and review fuse paths are the same immutable inode and contain
the same 1,343 bytes, SHA-256
`4fbc329ad71a0446b451e9fb5164cb7823c63a132a1b8b5b882596d66f80346f`.
The immutable attestation is
`attestations/phase48-local-volume-rate-stabilization-13997a0c-20260902-v1.json`,
6,491 bytes, SHA-256
`3aac4360fc428d482b18f90a5e3a73e6dbe992ea9bc405c789732636105324a4`.
It records `outcome=green`, `cutover_eligible=true`, and `error=null`.

The disposable positive and hostile worktrees were removed after the green
result. The immutable log and telemetry custody root remains
`/private/tmp/foundation-review-phase48-local-volume-rate-stabilization-13997a0c-20260902-v1`.
The persistent `.active.json` is only the controller-defined diagnostic record
for the exact review and its now-dead controller PID; the control lock has no
opener and no review, controller, suite, Lean, or Lake process remains.

Two ignored Python bytecode files were identified after attestation and
removed exactly, together with their two then-empty `__pycache__` directories.
They were regenerable local residue, not tracked or attested evidence. The
final candidate hygiene census was zero `.pyc` files, zero `__pycache__`
directories, and an empty Git status.

No cutover receipt exists. The main branch remained
`0f359ece287a99304826655ac8851d006f968022`, tree
`7f24d441cffcaaed21ed339733e0f94e08cb6380`, throughout this report's
preparation.

## Referee judgment and cutover boundary

**PASS.** The exact Phase 48 local-volume rate-stabilization candidate earned
one green fused review transaction, including both hostile controls, and is
eligible for the separate guarded `review-cutover` transaction. This report
does not move `main`.

The verdict is candidate-exact and claim-ceiling-exact. It integrates a
creditless, fixed-finite-volume Rung-0 source proving one explicit boundary
raw clock stable across finite volumes and proving an adjacent canonical
diagonal phase-marginal obstruction. It does not certify a selector, wider
rate stability, a compatible projective kernel or family, a stochastic
process construction, cadlag or strong-Markov structure, convergence, or an
infinite-volume or thermodynamic limit.

The referee changed no scientific source, governance object, generated
projection, or Lean cache. The fused suites must not be rerun for this candidate.
Any repair or changed candidate requires a new commit and a new review id. The
cutover target is candidate
`13997a0cf6c2f2589b96a8e5f4ea8474de209b2f`, never the report-only child
commit.
