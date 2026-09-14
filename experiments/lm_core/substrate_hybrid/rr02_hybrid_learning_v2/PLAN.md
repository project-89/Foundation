# RR02 V2: inventory-format repair and one fresh bounded attempt

Fresh user authority, 2026-09-14: "ok fix it", accepting the request to fix the
inventory check, add its regression, and register one fresh scientific attempt.
Base clean main: a89c2fae3f3d3202f30d8f9ac409661e4bf4dd2b.
Commit this PLAN alone before repair implementation or qualification.

## Preserve the failure, change only the broken launch seam

V1 Work lmw2-3bcd6060ca1191de88e0c4fffe43d31d, Spec
92caf9ad802fb07eb005adcc415f1e37fc6ac44eb1870fc2d847845ccf5f77c5,
spent actual run 20260914T182110Z-fe43d31d-run-rr02-qwen-hybrid-lea-973dd9c6
and BLOCKED Decision079d72bea2e93f557420b8106a9fbdf58f9316df1e5338e1835ad61208d0dc27
remain immutable. No same-Work retry, generation trick, deletion, cache reseal,
claim reset, or reinterpretation as scientific evidence. Its final SOFTWARE
FATAL3aaedad2fcfdc930b6d458050ac8a08da011e4c16543ec719644606d24dbb773
and preceding PASS Reviews remain. The author and reviewer missed a real defect.

The accepted inventory has3462 indented JSON bytes, SHA256
636db2da97f88eaf8aaadab22a9a27ff02993fc13fcf9bc3822ade7bab3a669e.
Its parsed contents match the accepted provision record. V1 instead required
equality to3006 compact bytes. Repair by keeping the original raw byte/hash
seal check and comparing canonicalized parsed contents, not two different
serializations of the same object. Do not relax the byte/hash seal.

Use a small new rr02_hybrid_learning_v2 launch/custody capsule, not a copy or
redesign of the learner. The V1 artifacts/backend/experiment/protocol/memory/
metrics/model workers/replay are imported unchanged. Copied runner has the
inventory repair plus the new execution import only. New execution/publication
identity and fixed binding use a fresh protocol/command/output/exclusive claim.
Old V1 source remains unchanged. Two narrow registrar/publisher routes admit V2;
no kernel, schema, certificate, fence or generic override changes.

## Scientific invariants

Inherit ../rr02_hybrid_learning_v1/PLAN.md and REVIEW_SCOPE.md with all scientific
controls, thresholds, costs and limitations intact. New protocol identity:
RR02_QWEN_HYBRID_LEARNING_V2. New command RUN_RR02_QWEN_HYBRID_LEARNING_V2;
output experiments/lm_core/results/rr02_qwen_hybrid_learning_v2/governed-v1;
claim experiments/lm_core/execution_leases/rr02_qwen_hybrid_learning_v2/governed-v1.json.
The runner lives in this V2 capsule. Corpus schema version1 stays unchanged.

The exact V1 data domains, worlds, offsets/order, tapes, arm order, model,
74 plants, greedy primary, reached four-step paths, ordinary-memory controls,
all thresholds, and eight-lineage census remain fixed. V1 never generated its
evaluation tapes or loaded a model; reuse is explicit, not a new independent
sample claim. No scientific bytes generated before the new separate executor.
No favorable selection or threshold/prompt/model/learner change is authorized.
Retain the weak partial-information symbolic bypass caveat: advantage over it
would not prove advantage over the strongest partial-information reasoner.

Same four accepted formal/learner/process/Qwen prerequisite Decisions. The
blocked V1 record is adverse provenance, not an accepting dependency. Exact new
engineering acceptance is separately authenticated by scientific launch Reviews
and main/source lineage, without a circular future Decision hash.

## Qualification and custody

One registered exact-donor engineering qualification, no author smoke/tests.
Run unchanged V1 ruler, mechanism and custody fixtures, plus V2 binding/custody
checks and inventory regressions. Original V1 binding test remains historical:
its pins include shared routing bytes, which the new explicit routes change.
New binding seals the actual closure and imports; do not edit old pins.

Regressions must establish accepted indented bytes pass the repaired check,
the old compact equality rejects them, wrong size/hash/corruption remains
rejected, semantically changed or Boolean/integer-aliased contents are rejected,
and full actual read-only locate returns the authenticated existing runtime and
Qwen directory. That locate check may read the existing runtime/cache inventory,
but performs no package install, model load/inference, download, cache write,
evaluation tape generation or scientific run. Unchanged model initialization
still authenticates all model payload files before inference.

The same qualification may request exact protected source placement through
one independent SOFTWARE Review and distinct Decision. No activation sequel.
Then fresh scientific registration, inert producer refusal before claim/model/
tapes, three launch Reviews and separate foundation-ci executor. Actual run
remains one-shot: outer14400/internal14000 seconds,32GiB sampled total/model RSS,
256MiB memory process,20GiB disk floor,16MiB worker streams,64MiB corpus,
900s model/120s memory response. No automatic retry or budget extension.

Completed raw corpus requires fixed native publication, independent RESULT
review and distinct Decision. Any failure preserves partial evidence and stops.
A review that finds nothing is a FAILED review; FATAL is available, without
inventing defects or hiding historical misses. No Lean, full CI, cleanup,
remote push, hypothesis-state, architecture/rung/registry, physical oscillator,
infinite-learning, intelligence, consciousness or universe credit.
