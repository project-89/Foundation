# Nursery Cue-Association Frontier V1.2 — independent RESULT Review

Verdict: `PASS` for a valid preregistered negative result.

Scientific support: `DENIED`.

Terminal: `CUE_ASSOCIATION_ORACLE_NO_ENTRY`.

Reviewer: `fresh-lm-core-contract-referee` / `result_reviewer`, fresh session
`20260828T040422Z-fresh-lm-core-contract-referee-1b1bab62`.

Method: static audit of committed authority, custody, corpus, and recorded
arithmetic only. I ran one read-only affected-Work object check. I did not run a
test, source checker, result validator, runner, dynamics, RNG, seed conversion,
scientific command, publisher, recovery, retry, Decision, or canonical-main
mutation.

## Exact authority and independent custody

- Work: `lmw2-ac1383d300a12efc587be5473469137f`.
- generation-zero WorkSpec:
  `002aa2d4eb741d0125db343c5c2defc155223e67eef573e61b9729ebe2511e3b`.
- Candidate:
  `c0dbd43da4a93995ac6e8bb256e258952792dd764f0e14a730e0968c90572043`.
- CONTRACT Review `PASS`:
  `eaf8a89f7e76a5b9adcc6b286113bcaec2e841c770a604af1b8f021108be1277`,
  report SHA-256
  `9971eee3424276c49cd09cb9cbaea2e99395dc82d90cae64a46d3fbef1219333`.
- PREREG Review `PASS`:
  `2e08b74a987ac81fae6447cd2a69eeff11ab3b665d863f6d48e780fa9112d723`,
  report SHA-256
  `f75d19d6e61b3332964a061c537e21f1c2aaa1a8b79cdedc2346c6ddebb22118`.
- SOFTWARE Review `PASS`:
  `c8d0c00ad82ea6edecf52304e8f2b22f9d03e2e6322fcec0ce72b56e4d07315f`,
  report SHA-256
  `4fd3c190a9bbc7a0f91f7043e152c7bc5cb2c5a177b4a379e00f0679861819fa`.
- RunReceipt:
  `c992db38b155e9d592477f16688b3fd5f5d5940f32c5912607d7c281006ab74d`.
- Executor: `foundation-ci`, session
  `20260827T145218Z-foundation-ci-19690421`, execution
  `20260827T145215Z-3469137f-run-nursery-cue-associat-0cc64e69`.

The result reviewer actor and fresh session differ from the executor actor and
session, as the scientific WorkSpec requires. The Candidate producer is
`codex-retention-builder-v1-4`, also distinct. This Review grants no
decision-maker identity.

The read-only affected-Work check authenticated 126 authority objects and all
eight exact COMPLETE dependency bindings. Before this Review, the projection
was clean at `receipt_submitted`; its only blocker was `missing_review:result`,
and its next role was `result_reviewer`. The authenticated causal set was the
WorkSpec, Candidate, three readiness Reviews, and this RunReceipt—no Decision or
other result Review was present.

## Linear publication topology

The scientific result lineage is a single-parent chain:

1. execution authority/closed SOFTWARE tip
   `32b66aa0d22d3db5fad32852ce264369f76724ec` / tree
   `f1d1233489a33d5ca909b3efc1fb280f647052fe`;
2. executor custody closure
   `2c11a6674cf609e132df82511b5ed8536c3d0066` / tree
   `863a92cdf3ece8c1b8931193e86361743a675e9b`, adding only the executor
   handoff event;
3. sealed corpus commit
   `09be60c9a0d4d7db92988af78c9f9600ad878cc8` / tree
   `43c9b37846393686417d7e11421782b5003fbd3e`, adding the exact lease,
   four-file result corpus, operational receipt, streams, and publisher
   manifest;
4. RunReceipt publication
   `2dcb2cd490b6953eef0e23bc2867705c72083e70` / tree
   `40776aaeb6eebb81fbe9ef49ef08bdc842f78c93`, adding only RunReceipt
   `c992db38...`.

The RunReceipt is exact Foundation stable JSON. Recomputing its content address
after removing `object_sha256` yields the stored digest. It binds the Candidate,
WorkSpec, exact argv/cwd/environment, independent executor, authority commit,
exit 0, no timeout, and 277.507597 wall seconds. Its execution interval is
`2026-08-27T14:52:15.745311Z` through
`2026-08-27T14:56:53.167715Z`, within the frozen 480-second internal and
600-second external walls.

## Exact evidence, corpus, and validator custody

The corpus contains exactly four regular result paths and 3,951,415 bytes,
below the frozen 5,000,000-byte ceiling:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `result.json` | 3,949,928 | `772bc86d63a098815a9b2a0927d59095332404e97badc8dccd3f5a116ba89241` |
| `EXPERIMENT_JOURNAL.md` | 510 | `2ec849d93720740f6661fa6b396d773ba0d2bc2e89fa7272d600edc17158f035` |
| `output-manifest.json` | 652 | `3eac78c673aec2f1e793a28376b00dffd7e6bdfd5fbe8110b5ac31b33ea8053c` |
| `COMPLETE.json` | 325 | `097c5d22ad79e6c6d1093c45ec0607c9d0eaa841b4f7fa92cf05888fb5ec96c7` |

The publisher inventory has Merkle SHA-256
`817d6c8baa410f071591fad334d35372d6c9052ccf8bfab33d3d6bd543b378f9`.
`output-manifest.json` binds the result and journal; `COMPLETE.json` binds the
same result, output manifest, false credit, and terminal token. The sealed
publisher manifest is 16,945 bytes, SHA-256
`0618b1978bd253805ee5f2c84c2f26159ad29d750a72ee72c684f6c164001dce`.
The copied operational receipt is 4,165 bytes, SHA-256
`525684074087705991303969270be7d340731ed0d84b2325a93821b1b226110f`.
The execution lease is 575 bytes, SHA-256
`1698a9bcdc066dd8a344898fb0f30b80f766d6c029102dc01be944e7a7bae0c2`.
Stdout is the exact 139-byte result/terminal binding, SHA-256
`eecb20c02e2fd94fefb8ae7eb5719bd8a81e6cd30c77ba367504749c5672d181`;
stderr is empty.

The frozen V1.2 preregistration is 11,143 bytes, SHA-256
`da463421903642e4dcab56caaa4d28553e2dea5ca40c84b38b0a820d8f8b4a52`.
The publisher manifest seals the direct V1.2 validator at SHA-256
`b34682cbe581d47e46fffb9b8f3c9000399b023df20a6355164228027d6316c2`
and its shared numerical validator at
`5f8d6fda2cc8e4d93e919ee886a2920694099e8d83836ef06d08e675b0a6664a`.
The direct protocol adapter is
`NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED`; publication could proceed
only after its isolated `validate_corpus(..., governed=True)` recomputed the
corpus and returned a value equal to the stored result. I authenticated that
sealed publication path and source binding; I did not rerun the validator.

All four fresh textual seeds and commitments, P1 checksum, P2–P5 frontier,
eight arms, 40 ordered pairs per seed, source manifest, carrier guards,
training receipts, and credit-false claim ceiling remain present. No bulk
state, trajectory, noise array, association array, or checkpoint was retained.

## Frozen result versus physical observation

The stored result and frozen arithmetic say all of the following at once:

| Prefix | Targets | learned entry | learned retained | oracle relative entry | oracle absolute cue/release | Ordered pairs |
|---|---:|---:|---:|---:|---:|---:|
| P2 | 8 | 8/8 | 8/8 | 0/8 | 8/8, 8/8 | 8 |
| P3 | 12 | 12/12 | 12/12 | 0/12 | 12/12, 12/12 | 24 |
| P4 | 16 | 16/16 | 16/16 | 0/16 | 16/16, 16/16 | 48 |
| P5 | 20 | 20/20 | 20/20 | 2/20 | 20/20, 20/20 | 80 |

Across all P2–P5 targets, the learned mechanism passes target-level entry and
retained entry 56/56. At pair level its correct-cue and released-cue endpoints
select the requested target 160/160 and 160/160. Every frozen frontier vector is
`[true, true, true, true]`. Wrong-cue specificity also passes 56/56 target
summaries; direct basin control is globally true. Half-strength retention is
true through P2–P5, while dropout retention is false throughout; these degraded
cues are diagnostic and do not alter the terminal.

The target-specific oracle is not physically unable to address the carrier.
Its cue and release endpoints select the requested target 160/160 and 160/160.
Ignoring only the relative comparator, every target summary clears the frozen
absolute cue fidelity/error gate 56/56 and absolute release
fidelity/error/drop gate 56/56.

The terminal nevertheless remains the preregistered
`CUE_ASSOCIATION_ORACLE_NO_ENTRY`, because `transport_summary` applies the same
paired `learned_no_cue` relative-advantage gate to the oracle. The activated
learner made that no-cue arm extremely accurate in absolute terms. The oracle's
relative advantage spans approximately -3007.57 to 0.66882 and reaches the
frozen 0.30 threshold for only 2/56 target summaries (P5 target 3 in seeds 0 and
2). All-target/all-seed aggregation therefore makes oracle entry and retention
false at every frontier prefix, and the failure-first terminal order stops
there before the learned-support tokens.

This is a protocol-control coupling mismatch, not physical oracle failure. The
oracle control intended to answer whether an externally correct address can
enter and retain a carrier mode, but its pass bit is coupled to a comparator
whose quality changed with the learned mechanism. An absolute oracle gate or a
mechanism-independent neutral comparator would answer that control question
directly. That repair belongs in a fresh preregistered successor; it cannot be
applied retrospectively to this result.

## Scientific interpretation and claim ceiling

The Review therefore makes two distinct judgments:

1. `PASS`: the execution, corpus, validator route, arithmetic, and terminal are
   authentic and conform to the frozen protocol. This is a valid negative
   protocol result.
2. `NO SUPPORT / credit false`: the conspicuous learned success cannot be
   promoted post hoc because the preregistered positive-control gate failed
   first. Conversely, the terminal is not evidence that the learned mechanism
   failed, because learned entry/retention succeeded and the physical oracle
   succeeded absolutely. The result exposes an adjudication/control defect and
   leaves the mechanism's scientific credit unresolved rather than granted.

No seed pooling, retry, rerun, new threshold, terminal reordering, comparator
replacement, or selective target rescue is permitted. The next honest assay is
the same frozen science with fresh seeds and only an independently
preregistered absolute-oracle adjudication change. This Review does not
authorize or execute it.

The claim ceiling remains finite simulated Rung 0 for this exact supplied-mode
carrier and fixed trace-plus-CNLMS mechanism. No Lean `CueEntryReceipt`,
certified `StrongPLMBasin`, asymptotic recall, learned-memory-write claim,
arbitrary-cue generalization, capacity, generic NPD, topology invariance,
growth, biology, biological memory, Nursery, Living Mind, architecture,
safety, promotion, or capability credit follows.

## Hostile disposition

1. Authority, dependency, Candidate, or role substitution — resisted by exact
   objects, all eight COMPLETE bindings, the affected-Work projection, and
   executor/result-reviewer separation.
2. Corpus, stream, receipt, or publication-topology tampering — resisted by the
   linear commits/trees, exact inventories, hashes, Merkle seal, completion
   chain, and content-addressed RunReceipt.
3. Legacy-validator or cross-version relabeling — resisted by the direct V1.2
   adapter and sealed V1.2/shared validator source identities.
4. Learned-success laundering — resisted: 56/56 learned target entry/retention
   is reported, but cannot skip the frozen oracle-first terminal or earn credit.
5. Physical-oracle-failure laundering — resisted: the report separately exposes
   160/160 cue/release selection and 56/56 absolute target gate success.
6. Post-hoc oracle repair or terminal reorder — resisted: the coupling is
   diagnosed, not rewritten; a successor must preregister the repair.
7. Retry, seed pooling, target selection, or later-prefix rescue — resisted by
   the exact four-seed/160-pair corpus and frozen all-target/all-seed rule.
8. Generalization, biology, or capability inflation — resisted by false credit
   and the explicit claim ceiling.

Punches: none.

## Verdict

`PASS` — valid preregistered negative result, terminal
`CUE_ASSOCIATION_ORACLE_NO_ENTRY`, scientific credit `false`. The palace's
control gauge was wired to the machine it was supposed to measure; the reading
is authentic, but it is not a verdict against the engine.
