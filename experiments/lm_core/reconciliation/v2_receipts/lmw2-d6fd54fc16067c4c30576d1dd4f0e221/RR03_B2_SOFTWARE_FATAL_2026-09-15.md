# RR03-B2 engineering SOFTWARE review — FATAL

Reviewer fresh-lm-core-software-referee, packet built_rig_referee / native
software_reviewer. A review that finds nothing is a FAILED review; FATAL was
available and is warranted. Prior RR03 and prospective B2 context is shared,
but reviewer did not author source or execute tests/compiler/model/experiments.
Read-only saved-data parsing is not a replay or additional attempt.

## Exact target and execution

Work `lmw2-d6fd54fc16067c4c30576d1dd4f0e221`, generation 0; Spec
`256a9bd99928327ce2bf597277c746b89ecf0ba4248d19e9a3e4bf0d2994de11`;
Candidate `816bf3b17540a6d243ba6a6dab64018886804107d46155d6cbdfbd8c14834513`.
Candidate commit/tree `e04eba6556573036482228c46efc1866d2900dfa` /
`bcf4d9456a2411e0c2bc7534758efbdac21fc795`, registered main
`1334c988dadacda8191ae13622cffbfd4263e4e4`; closed producer
`0b4fd73df04c302b4dda2f9973c5d40301718ba5`. No active sessions preceded review.

Run `20260915T040702Z-d4f0e221-check-rr03-b2-semantic-m-54bcd6b6`, operational
identity `b3efb53f9391dd8470560214107580cb1d757bb67208cf31134ee592af69419b`.
Raw archive: Git-common `foundation-coordination-v1/research-runtime-v1/runs/<Work>/<Run>/`.
Raw receipt SHA256 `4df07f1a58053be07563cbbb6f0f166b4851276178fea351ce3b8e406882bbeb`.
Stdout 43,241 bytes SHA256 `c422dc8420924720af1b96ad68a2f948a1a653c52eb1880621588f84ee32a52f`;
stderr 7,538 bytes SHA256 `61193b0393059e3ae25fcc292b37a299843f23c3cad4fbd9bd49d157a7ce55a8`.
Complete stderr was read; the complete concatenated stdout JSON corpus was
independently decoded, with returned checkpoint byte/hash checks and census.
Spec/Candidate canonical digests, actual/registered command and environment,
all 13 inventory entries and all 12 source bytes against donor
`35289e304bf13dbb54ed42a76f3e26ce9bf391b8` authenticated.

Exact source inventory under `experiments/lm_core/substrate_hybrid/rr03_b2_semantic_memory_v1/`:
CONTRACT.md, README.md, client.py, grammar.py, memory.py, mission_bridge.py,
schema.py, semantics.py, test_memory.py, test_semantics.py,
test_worker_mission.py, worker.py. The additional 3,812-byte focused receipt is
`CHECK_RR03_B2_SEMANTIC_MEMORY_SOURCE_V1.g0.<Spec>.operational.json` in this Work
receipt root, SHA256 `fcfed4011bacbdc96156c8acacce881e43baf29746da6db9f9cd844d90d00b9d`.
Author-only engineering_manifest.json is not a qualified source postimage.

Native command failed exit 1 in 36.504452 seconds, peak RSS 625,344,512 bytes;
no truncation or native lifecycle/cleanup errors. Semantics 12 tests passed in
0.006s; memory 12 passed in 2.176s; worker/mission 11 methods ran in 8.486s with
three subtest errors in one closed-loop method. Thus 35 methods ran, not 111
passing fixtures. The 76 inherited regressions were never reached. Actual
stdout contains 27 worker responses with distinct PIDs and 28 group closures,
all two-empty-census/no-TERM/no-KILL: 27 exit 0 and one deliberately induced
future-reference failure exit 1. That traceback belongs to a passing negative
fixture; it is not the three action-codec errors. The paid disabled-bank worker
actually charged 8 proposals and retained its checkpoint; this positive subset
does not accept the whole engineering package.

## Blocking findings and bounded correction recommendation

**P0 ACTION_CODEC — Actual integration failure.** `semantics.Resolver.plan`
emits `pick` with target=item and `deliver` with target=recipient. Unchanged A
`world.Action` requires an empty target for every non-move action; item/recipient
are already separate B1 Mission fields. Raw worker PIDs 55102, 55138 and 55158
returned `pick/parcel`; Bridge rejected each at Action construction, matching
the three kv/retrieval/attention test errors. The analogous deliver mismatch is
static source evidence, not an additional observed runtime failure. Emit the
canonical empty target for pick/deliver; preserve the inherited action ABI and
add direct planner-to-Action compatibility coverage. Reviewer preparation
identified the separate census defect below but missed this ABI mismatch until
the actual qualification exposed it.

**P0 FAILURE_CENSUS — Independent static defect, not exercised by the failed
closed-loop run.** `Bridge.deliver` marks a mission used before the first client
call but creates no record until an action executes. First-worker or action
validation failure therefore loses the mission denominator. It also records
sensed feedback before awaiting `client.call(sensed)` and records no delivery
acknowledgement/failure state. Feedback failure after a terminal delivery or the
last planned step can leave a record accepted by completed-run replay. The
existing interrupted-prefix test covers only a nonterminal short prefix;
`len(steps)<slots and not terminal` cannot protect the other boundaries.

Recommended single bounded correction scope: semantics.py action encoding;
mission_bridge.py invocation-start record (zero reached steps permitted),
explicit protocol running/failed/completed status and failure stage, per-feedback
acknowledgement, and fail-closed completed-run replay; corresponding targeted
test_worker_mission.py coverage and documentation corrections only. Preserve
physical action completion separately from protocol completion. Cover first
goal failure, invalid returned action, terminal-delivery feedback failure and
final-slot nonterminal feedback failure, plus valid completion and tampering.
No change to learner, memory rules, thresholds, PRG, inherited code or original
failed evidence is justified. This review recommends correction for distinct
adjudication; it does not itself authorize edits or rerun.

## Retained nonblocking limits and disposition

Typed unknown/false decoding, invalid sampled-code abstention, explicit-history
versus current addressing, paid schema/key/time/knownness and actual softmax/
recurrent update paths were inspected. They remain finite engineering choices,
not measured memory superiority. Retrieval has exact typed-key occupancy and
literal lexical matching; public schema/topology and common BFS are symbolic
aids. Fresh process checkpoint-only transport is a trusted same-user boundary,
not filesystem/network isolation; sampled RSS is not an instantaneous ceiling.
Fixed-tape fixtures and PRG samples do not establish independent-law premises.
No full sampled-bank learned-value mission, transformer, formal refinement,
language necessity or RR03-B/scientific completion follows.

FATAL blocks exact source acceptance/activation now. Preserve this Candidate,
raw failure and all earlier accepted/negative evidence. Distinct adjudication
may bind one bounded correction/recheck under the existing budget; no automatic
retry, broad source placement, model/pilot launch, registry/hypothesis/rung
promotion, source or main mutation was performed by this reviewer.
