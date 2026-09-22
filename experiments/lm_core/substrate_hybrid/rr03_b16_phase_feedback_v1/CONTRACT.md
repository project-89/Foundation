# B16: closed-loop phase-feedback learning

Prospective contract, 2026-09-22, before new implementation, proof search,
fixtures or execution. User authorized trying the next closed-loop experiment.
Base main `83e38ebbe644574c0223c90fc7dc210714b4cd6b`.
Dependency: accepted B15 toy Work `lmw2-fa34edcde65f208cc17192286b4321f7`,
Decision `3626f6e830a42f23ed3e4ae4011ea9b78d6d7fcecf9666c5fc245af6673195a6`,
including its accepted qualified reader, conditional formal bridge and B14
finite-precision learner. LMHYP-0043 instrument only; architecture unassigned.

## Question and separation

Can the unchanged numerical phase reader supply the learner's own-score
feedback during fresh chronological acquisitions/revisions, while preserving
retained competence within the declared finite capacity and resource envelope?
This is a digital protected update with phase feedback, not oscillator-native
plasticity, EP/CLR, physical hardware, a transformer or infinite learning.

Use unchanged B15 Rust reader/source/lock/toolchain pins: 36 nodes, learned
dual-rail couplings and cue clamps, output phases initially zero, 512 steps of
dt=1/16, anchor1, zero noise/frequency, unchanged phase/tangent decoder.
Each reader request contains ONLY weights/signs/mode/steps. Observation labels
are available to the supervised update, NEVER to its own-score reader. No
expected score, desired phase, key, truth table or future state enters reader.

The treatment calls that reader on its actual current bank BEFORE updating it.
For each bit, quantize the measured f64 score to fixed scale S=2^24, set
e=desired_bit_score-quantized_measured_score, then apply the protected update.
Never replace the phase score with a digital dot product or a decoded label.
Initial/ambiguous phase answers may be unknown: the continuous scores, including
zero, still drive learning. A typed execution failure is not score zero.

Exact current-bank scores, actual target errors and protected score changes
belong to a post-hoc evaluator. They must not drive admission, alter updates,
retry the reader or select trajectories. This means B14's actual target/delta
certificate diagnostics are moved out of the phase-treatment admission path.
Digital geometry and all resource/coordinate/codec guards remain explicit.

## Digital update and finite precision

Keep B14's 16x3 integer current/history banks, capacity8, history4, first8
current admission policy, no eviction, attempted-time history expiry before
both independent bank attempts, ticks1..32, key/value domain and cue recipe.
Keep its ONE modified Gram-Schmidt sweep, normalized protected direction,
innovation floor S^2/64, checked direction coordinates128*S, and ORIGINAL-cue
certificate tolerances abs(v.c-1)<=1/65536 and abs(v.p)<=1/65536.
Persistent weights stay within +/-32*S; update error within256*S; coordinate
rounding remains nearest/ties away. No new direction iteration, clipping,
precision escalation, desired-label replay, cached target state or outcome gate.

Quantization is a bounded f64-bit decoder, not floating multiplication followed
by an unchecked int conversion. Reject nonfinite or abs(score)>255. Decompose
the 64 bits into sign, at most53-bit significand M and binary exponent e.
Quantize M*2^(e+24): for a negative shift with divisor exponent d>=55, return
zero (M<2^53 makes magnitude<1/4 fixed unit); otherwise use the existing checked
signed128-bit nearest/ties-away integer routine with a power-of-two divisor.
Check all shifts/domains before allocation. Preserve signed-zero and subnormal
cases and conversion traces; no thousand-bit denominator or exact shadow state
inside treatment. Pay float validation/bit conversion separately from B14's
checked integer operations. Quantization error <=1/(2*S) is an explicit bridge
obligation, not an assumed consequence of calling Python float.

One observation-wide100000 checked integer operations covers both bank
attempts, including discarded work. Keep the4096 integer-slot reservation;
separately bound/report phase/JSON/transport memory. Canonical checkpoint must
include feedback-mode/configuration and both banks/metadata, no labels;
32KiB maximum. Resource refusals preserve attempted truths and expiry semantics.

## Mathematical obligation

Let phase score error R<=1/64, feedback quantization Q<=1/(2*S), update error
E<=256, direction defect eta<=1/65536 and coordinate effect d<=2/S.
Reuse B14's exact update identities and generic target/protected bounds:
target error <=R+Q+E*eta+d; protected drift <=E*eta+d. Acquisition/revision
followed by at most31 admitted protected writes gives <=R+Q+32*(E*eta+d).
An evolved phase query adds R. Prove the concrete total
2/64+1/(2*16777216)+32*(256/65536+2/16777216) <1/4 <1/2.
This is conservative finite error composition, not global f32 convergence.
Refused revisions and expired history inherit no attempted-label guarantee.

Freeze exact owned theorem inventory before compilation. Audit the accepted
B14 source plus new focused lemmas in one reversible, marked Mathlib-only stdin
assembly. Preserve upstream bytes/axiom reports; allowed axioms only, no
sorry/admit/unsafe/native_decide, no NodeMeta/registry changes. Prove score-error
composition, target/protected instantiations, finite accumulation/concrete
margin and both threshold decisions; include the bounded conversion case
obligations. Actual phase error on each feedback/query bank remains a runtime
premise independently checked AFTER the full trajectory, never a truth oracle
inside admission. Null feedback arms deliberately violate that premise.

## Frozen qualification census

One combined qualification Work (formal/resource formalization) may run one
focused Lean audit plus exactly26 adapter/source fixtures, not evaluation
lineages. Both parts must pass before the separately registered toy. This
bundles review custody, not scientific credit or a partial-pass fallback.
Freeze source/pins, fixture identities and theorem inventory before this run.

Pure fixtures1–24: positive/negative quantization ties; signed zeros;
subnormal/tiny exponent branch; finite score endpoints; nonfinite rejection;
out-of-range rejection; bounded conversion widths; rounding certificate;
callback sees only bank/cue, not observation label; prohibit digital own-score
fallback; zero-score still yields a supervised update; alternate callback
score changes update; no actual-score admission oracle; protected-direction
certificate rejection; innovation-floor refusal; revision excludes own key;
coordinate refusal; operation-budget refusal with partial trace; ninth current
key refusal with independent history attempt; expiry before refused writes;
invalid-input atomicity; canonical checkpoint/config roundtrip; malformed or
oversize checkpoint rejection; query does not mutate persistent state.

Fixture25: actual evolved feedback on fixture-domain lineage0, observations
(key0,value3,tick1),(key1,value5,tick2),(key0,value6,tick3), followed by the two
current and three corresponding in-window history queries. Exactly6 feedback
and5 query requests. Fixture26: fixed bank with first coordinate4*S in each
bit row, other coordinates0, signs all+1; evolved/frozen/severed once each.
Exactly14 actual reader requests overall, no evaluation-domain data. Require
correct retained answers in25 and exact-error<=1/64/zero-null behavior in26.
Record every raw response and every failure; no tuning on these fixtures.

## Full fresh-learning toy, only after qualification acceptance

Reuse the complete B13/B14 deterministic known-development workload: four
lineages,32 observations each, unchanged key/revision/label/query chronology.
Fresh learner state for every arm; no saved learned checkpoint as initialization.
Six arms, zero outcome-selection budget each:

1. phase-feedback + evolved phase queries (treatment);
2. digital fixed-point feedback + evolved phase queries (matched adapter control);
3. frozen-phase feedback + evolved phase queries;
4. severed-learned-coupling feedback + evolved phase queries;
5. unchanged B14 projected digital learner + digital queries;
6. unchanged full32KiB strong KV.

Only feedback is ablated in3/4: query phases MUST evolve with learned couplings,
so failed retrieval is not manufactured by disabling the final reader. Report
geometry, admissions/refusals, acquisitions/revisions and unchanged-current
competence loss for every arm. Reuse preceding-tick query outcomes solely in
the evaluator to measure unchanged-current retention; no label/cache in learner.
Preserve all768 observations and11616 performance queries: per arm912 known
current,112 unknown current,488 in-window history,424 expired history.
At ticks16/32 of each lineage, restore each current checkpoint into a fresh
adapter and read all8current/4history requests:48 restore checks,576 queries
outside performance denominators. Phase restore queries use fresh reader
processes; no observation replay. Current metadata remains digital.

Full treatment success requires128 current/history admissions,32 acquisitions,
96 revisions,912 current+488 window correct, zero unchanged-correct losses,
8 fresh restores, and all error/resource certificates. Digital adapter and
unchanged B14 must agree on all checkpoint bank/metadata values and decisions;
score/transport/serialization costs may differ. Require treatment current+window
accuracy strictly exceed BOTH feedback ablations; ties defeat a causal-feedback
claim even if treatment competence succeeds. Retain KV's possible history and
storage advantages; no efficiency or superiority threshold is asserted.

Post-hoc auditor reconstructs EVERY phase feedback input from the immediately
preceding bank, every quantized score/error and exact update, all phase query
scores, all protected drifts and accepted-target bounds. Every evolved feedback
or query score must have error<=1/64; frozen/severed feedback is exempt from
accuracy but must be zero, with all observed errors reported. Do not apply the
treatment's target-learning bound to intentional false-feedback controls.
Keep all refused/expired attempted truths in denominators. No gate adjustment,
rerun, smaller census or outcome-based selection after any result.

## Transport, resource envelope and acceptance

Reuse B15's unchanged bounded process-group supervisor and raw pipe-to-artifact
capture. Feedback requests may each use a fresh reader child; query batches
share one child per tick. No new persistent interactive process protocol.
Charge process launches/cleanup as real work. Every request, response, stderr,
phase/coupling/trace and cost report is retained with event/byte-offset mapping.
Do not echo raw reader output into native streams. Separate verified, reported,
partial and unknown work; preserve partial raw data on any failure. Per-child
stdout buffer<=16MiB; artifact files<=32MiB and fulltoy artifacts<=192MiB;
native stdout/stderr<=16MiB each. No output truncation accepted as success.

Combined qualification:900s native/870s internal initially, at most one explicit
adjudicated same-Work correction within900s aggregate; no compiler probes.
Lean16384MiB/one thread, cooperative24GiBRSS during Lean; fixtures/offline Rust
build2GiBRSS,512MiBbuildtree,64MiB artifacts. Inherited verified COW/no-build
Mathlib only. Fulltoy1800s native/1680s internal,2GiBRSS,512MiBbuildtree.
Both need5GiBfree; source/toolchain/cached-crate authentication and one offline
build per execution. No network/download/install/cache rebuild/fullCI.

One independent FATAL-capable design attack plus at most one clarification;
one source attack plus at most one adjudicated correction/recheck. Independent
native SOFTWARE Review and distinct Decision after qualification and after
toy, followed by exact integration and scoped synthesis. Failed attempts remain.
No runtime retry without new explicit adjudication; no scientific, hypothesis,
architecture/rung, registry, native-plasticity, transformer or milestone credit.
