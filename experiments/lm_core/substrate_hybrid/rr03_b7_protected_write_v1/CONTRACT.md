# RR03-B7: protected admission and an explicit history horizon

Prospective contract, 2026-09-15, before implementation or new performance
tapes. User authorized the proposed protected-write/formal/history bundle.
Source base: clean main 89a90f7c793be2ddff4b3e8f032872dee11f583d. Preserve B6
Decision 339ad7f8b444192ecd0fdb0153a3936e86fca622ad268695f8ba46784177c16e,
its 45/56 combined versus 56/56 exact-KV result, history regression, all source
failures and older evidence. This is not a retry or rescore. Architecture
unassigned, LMHYP-0043 instrument/formalize link, maximum rung zero.

Discovery inspected current native Work names, current 68-item unified intake,
RR03 PLAN, accepted B3 residual-formal Decision, registered protected-innovation
and margin source, B6 records and the inherited dated all-ref audit. No B7 was
found in those current sources; this is not a fresh dangling-object audit.

## Question and controls

Does transactionally protecting existing sampled readouts improve retention
without refusing so many observations that learning fails? Does expanding
the admitted-record history horizon restore address availability, and at what
cost to interference and admission? These are distinct questions.

Six fixed arms: base8, guard8, base24, guard24, reject8, kv. Base8 is the B6
combined mechanism. Base24 changes only history slots to 24. Guard arms add
the admission rule below. Reject8 computes the base8 candidate then rejects
every observation: it exposes preservation-by-refusal, not a free control.
KV is unchanged strong exact memory and receives no artificial work padding.
Every arm receives every attempted observation and query; rejected writes and
unavailable history remain scored failures where their answers are incorrect.

All banks keep 128 coordinates, support four, 8192 endpoints/read and the same
primitive writes and B6 checked scheduler (at most eight rounds, checks every
two rounds). Current atoms 0..50 retain coordinates 0..87; history atoms use
88..127. For 24 slots, there are 72 history atoms instead of 24. Preserve the
same atom-specific SHA256 rank/sign domain within each pool. Holding both
pool sizes fixed isolates history-index expansion: more history atoms may
collide more, and no extra per-fact coordinates are granted. No cue search.
All persistent schema/index/state/arm metadata must fit 16384 bytes; canonical
same-process checkpoint roundtrip every operation. No fresh-worker claim.

## Protected transaction (learner-visible information only)

An observation first computes one complete candidate using unchanged B6
checked writes. Charge all candidate work, even if discarded. Keep the
pre-observation checkpoint until acceptance. An admitted transaction commits
the complete candidate; a rejected transaction retains the entire exact old
checkpoint, including clock and history cursor. There is no retry or repair
of a rejected observation. Later timestamps still increase in the public
stream, but memory clock records the last admitted observation.

Protect every previously known atom except the three current bits deliberately
being revised and the three bits of the history slot deliberately being
overwritten. No evaluator cohort selects protected facts. For each protected
atom, compute an absolute read-mean displacement bound D from only the
learner's own before/candidate coordinates and the public integer cutoff:

    D = sum_active 63 * abs(cutoff(-s*after) - cutoff(-s*before)) / (4*64*65536).

This is the B3 structural bound, not an evaluator truth margin or old label.
Its exact rational arithmetic and cutoff evaluations are exposed and charged
separately from stochastic endpoints. If the atom's active coordinates are
unchanged, protection is structural and no guard read is needed. Otherwise
take one fresh paid 8192-endpoint read of the OLD state. Let p be its positive
fraction. Require either p > 1/2 + D + 1/32 or p < 62/128 - D - 1/32.
Abstention or insufficient slack rejects the entire transaction. Evaluate the
whole fixed protection census, without short-circuiting after failure.

Also take six fresh paid candidate reads, one for each current/history target
bit, after all candidate writes. Each must match the current observation with
the stronger 1/32 margin (true positives >4352, false positives <3712).
This checks whole-observation acquisition, not merely each intermediate bit.
No post-check repair, second candidate, outcome-driven parameter change or
hidden exact-label cache. Old predictions used by protection are ephemeral;
preserving a mistaken prediction is possible and earns no truth guarantee.

The fixed 1/32 reserve is two error allowances of 1/64, not a proved runtime
confidence interval. Mathematical correctness remains conditional on those
observation-error bounds. No PRG law, independence or optional-stopping
concentration theorem is claimed. Evaluator truth/means never enter admission.
The evaluator may recompute exact means to test the premise and diagnose
failures, but cannot rescue decisions.

## Lean scope and historical contract

Build additively on unchanged accepted B1+B3 source. Prove sampled-before plus
bounded structural displacement and sampled-after error imply preservation
under the admission inequality; rejection preserves state exactly; a finite
sequence pays cumulative damage; feasible positive slack allows admission,
not unconditional learning or a claim obtained by rejecting every write.
Prove the explicit finite suffix-history specification has length at most H
and does not evict any admitted record while the admitted count is at most H.
Source fixtures independently compare actual ring behavior with this bounded
reference. This is not a full Python/bytecode refinement theorem.

History horizon means the last H ADMITTED observations. It is not H distinct
keys, arbitrary elapsed time or infinite memory. With at most 24 attempted
observations, H=24 prevents eviction of an admitted event in this toy; rejected
events were never stored and must remain missing. Extra slots cannot by
themselves guarantee their values remain readable. H=8 intentionally exposes
eviction. Report rejection, eviction/address absence and readout corruption
separately while preserving all query denominators.

## Fresh development census

Reuse B6's public four-room/two-person/three-item/eight-edge schema and exact
24-observation/28-query schedule, but not its assignments. At ticks13..17,
assign alix,boris,box,chart,seal respectively:

| Lineage | alix | boris | box | chart | seal |
|---|---|---|---|---|---|
|0|bay|court|dock|atrium|bay|
|1|court|bay|atrium|dock|court|

Tick18 alix becomes court/bay;19 closes bay→atrium;20 boris becomes bay/court;
21 chart repeats its original value;22 court becomes restricted;23 seal becomes
atrium/dock;24 chart becomes dock/atrium. Box is never refreshed after15.
All other initialization and query timings equal B6: immediate13..16 and all
five current entities plus alix@13 at17,18,22,24. Two fixed complementary
development lineages, not independent replicates or sealed evaluation.
Total 288 attempted observations +336 queries =624 operations. Zero selection,
tuning or sweep budget for every arm. Independent per-operation fresh tapes,
not matched random numbers; report descriptive contrasts and actual unequal
compute, never population confidence or superiority.

## Execution, custody and stop rules

First one registered source-only engineering gate using planted/fake transitions
and complete fake-driver census. Real endpoint/train/random/model/compiler
operations forbidden in that source gate. Aggregate source budget 300seconds,
initial plus at most one explicitly adjudicated correction/recheck. Independent
FATAL-capable SOFTWARE Review and distinct Decision before later registration.

Then separately register one focused formal command: exact unchanged B1+B3 plus
B7 assembly, authenticated inherited supplement/COW, no-build preflight, one
owned serial Lean invocation with 16384MiB Lean/24GiB cooperative RSS ceiling,
20GiB disk,16MiB streams. Aggregate formal command budget900seconds including
at most one adjudicated correction/recheck; require complete named axiom census
within {propext,Classical.choice,Quot.sound} and exit zero. No full CI/build,
network/cache rebuild, fallback compiler or unregistered proof probes.

After accepted source and formal evidence, separately freeze/register exactly
one toy:5400seconds outer,5280shared soft checked before operations,20GiBdisk,
16MiB native streams and64MiB artifacts. No automatic retry, source repair,
reduced census or tuned follow-up. Preserve partial failure and known costs
plus unknown remainder; sealing is best effort and requires native success.
Log all proposal/guard/checkpoint/outcome records, cutoffs, samples, costs,
admitted/rejected observations, temporal availability, all cohorts and adverse
results. A separate independent results Review and Decision closes the toy.

No model, network, downloads, deletion, authority-kernel change, registry/rung/
hypothesis-state promotion, physical refinement, general capacity, reliable
runtime sampling, infinite learning or transformer claim. A later transformer
comparison needs its own scope. This contract grants no relaunch of old Work.
