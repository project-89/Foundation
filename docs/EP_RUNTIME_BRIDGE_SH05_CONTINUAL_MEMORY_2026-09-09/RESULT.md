# SH-05 same-learner finite memory — author result

2026-09-09. **Source builds and all-owned audit PASS; independent source review
pending at this writing. No integration or release acceptance yet.**
This document reports mathematical source, not a native scientific Decision.
The frozen contract, its original FATAL review, corrected PASS-with-punches
recheck, and every failed compiler diagnostic remain preserved alongside it.

## What object this proves

The learner retains SH01's two integer coupling coordinates, six memory
oscillators, 16384-trial two-branch update proposal and six-step sampler.
An explicit selected-coordinate admission guard rejects proposals outside
the original Initial interval. An additional unit input oscillator and exact
sine-threshold decoder supply noisy, nonorthogonal cues. The student receives
an observed outcome in the SH02 mode. This is richer supervision than SH04's
terminal reward bit: it is NOT a continual extension of the reward-only mode.

One lineage starts at zero, learns A, reinforces A on the nonfresh coordinate,
serializes and restores the CURRENT memory, learns B, makes its own fresh
prediction, receives the changed observed A outcome, and conditionally consumes
one eight-proposal revision permission. There are fourteen fixed state
boundaries; absent permission does not delete the evaluation positions.

The principal theorem is
`ContinualAssociationControls.sh05_same_learner_finite_contract`.
It derives a joint successful-event probability of at least **87/256** under
the literal, history-dependent independent-word product law. On that event,
each learned unrevised relation has balanced fresh expected 0/1 error at most
**1/2 - 1/2048**, and the revised A relation reaches the same criterion.
Every B coordinate and fresh readout law is exactly preserved at every later
boundary. All-path physical safety does not require the successful event.

**87/256 is not prediction accuracy or high-reliability learning.** Neither it
nor the conditional improvements proves unconditional expected learning gain.
Missed detection, bad training draws, saturation, and stochastic false
mismatches remain explicit failure possibilities. The unchanged-world twin
makes no revision on the shared old-correct detection event, not on every draw.

## Proof inventory and anti-oracle checks

| Owner | Named theorems | Principal results |
|---|---:|---|
| `RepeatedAssociationAdmission` | 38 | Guarded all-path Initial invariance; accepted proposal literally unchanged; rejected proposal retains K; local physical support, reciprocal mass-one coupling; derived good signed ticks [3070,11266]; 34-bit bounded-coordinate representation |
| `NoisyOscillatorCueReadout` | 21 | Unit cues at ±pi/6 with overlap 1/2; noisy sine displacement and 3/16 margin; abstention; actual sampler/servo readout and fresh-law refinement |
| `ContinualAssociationLineage` | 33 | State-dependent recursive product law; 29/32 first-three and 3/4 eight-revision good-event bounds; nonempty A reinforcement; restart and B retention; derived eight-step new-target coordinate at least 2028 |
| `ContinualAssociationControls` | 116 | Actual mismatch latch/permission consumption; 87/256 joint event; fourteen actual controller boundaries; all unrevised cohorts; physical-cue acquisition refinement; matched controls, capacity and reference census |

There are 208 explicit named theorems. This source-text count is distinct from
the all-owned environment count, which also includes compiler-generated
declarations. The all-owned audit checks definitions as well as theorems.
It passed 400 new owned theorem declarations (61/34/68/237), plus the 716
unchanged inherited declarations, for 1116 total. Definitions were checked
but are not included in these theorem counts; these are not capability counts.

Relevant source-level connections are not left as numerical coincidences:

- `physical_observed_acquisition` connects the physically decoded observation
  route and current-state restart to the acquisition recurrence.
- `same_coordinate_same_actual_read`, `B_preserves_A_fresh_law`, and
  `every_B_boundary_same_fresh_law` preserve actual readouts/distributions,
  not only one selected error statistic.
- `changed_refines`, `permission_consumed`, `prefix_last`, and `boundary_final`
  connect the real mismatch-driven controller, its prefixes and its last state
  to the eight-step update proof. Pending prediction/outcome/address fields
  clear when permission is consumed or the live state restarts.
- `wire_current_memory` encodes/restores the current bounded coordinates;
  phase and protocol reset theorems do not restore an old checkpoint.
- `point_cue_injective`, `evaluation_not_training`, physical cohort
  disjointness, and sizes 2/2/4 establish the eight exact held-out cue points.
  No evaluation answer returns to the continuing learner.

The mathematical environment supplies the two relation bits as observed
outcomes at fixed exposure times. The decoder receives the oscillator, not
its latent identity. The mismatch grant receives only that decoded port, the
student's own prediction, and the subsequently observed outcome. Readout
receives no target bit. Correct-address sensing is derived under the declared
phase-noise assumption, not learned autonomously.

Permission consumption is protocol-local. The Lean record is not an
unforgeable or affine capability: arbitrary callers constructing another
Control value, retaining an earlier copy, interleaving episodes, or bypassing
the prescribed entry points are not certified by this finite controller
theorem. No deployed scheduler or episode-authentication claim follows.

## Controls that can hurt the claim

All arms have zero operating-point selection and the same maximum reference
resource allowance. Unused proposal computation may be discarded to match
costs; no empirical timing comparison is asserted.

- No-write discards proposals throughout the lineage and has chance balanced
  readout from zero. Carrier-reset clears BOTH coordinates and transients
  immediately before each isolated scored query; it does not claim that later
  training cannot relearn.
- Full shuffle uses ONE independent uniform surrogate two-bit relation map
  for the complete acquisition, repeat, B, mismatch and complemented-revision
  outcomes. `full_shuffle_chance` proves true-task-average chance risk for
  every fixed training/query word realization, not merely zero mean K.
- Planted correct, opposite and abstaining answers have losses 0, 1 and 1.
- The lookup control stores the observed relation bits, uses the same physical
  noisy decoder and bounded actuator, preserves them across restart, and
  revises only from the permitted observed mismatch. Its observed-relation
  error is exactly zero. `lookup_strictly_beats_final_sampled` proves it
  strictly beats the sampled learner at every final cohort point, on every
  word realization. The learner's error is at least 1/4 in the admitted domain.

Thus this result establishes a finite sampled learning mechanism, **not an
oscillator advantage over a digital lookup memory**. The strongest comparator
is allowed to win and does win on these observed relations.

## Capacity and resource boundary

The state has two fixed sensing/address classes and 65537^2 durable values,
encoded within 34 bits. It has six memory oscillators plus one externally
supplied cue oscillator, with seven ideal real phase coordinates explicitly
separate from digital storage. There is no geometric growth or new cell.

`collision_cannot_both_learn` gives a physically distinct third cue that
collides with B's class: incompatible target risks sum to one and cannot both
fall below chance. The neutral cue abstains with loss one.
`saturation_has_positive_mass` exhibits legal raw sampler words that propose
65536 from an Initial endpoint of 32768; the guard retains the old state.
This is a real possible stall, not additional capacity or a successful write.

Typed protocol fields have concrete bounds fitting 107 used bits, plus 21
fixed padding bits. Ordered sampler arithmetic and atomic intermediates are
bounded using the actual current Initial state, not an arbitrary reordered
machine expression. The declared reference buffers allocate sixteen 256-bit
registers, both branch-output arrays, one full training block, one balanced
query block, and three current-K representations. Total: **3379533 bits /
422442 packed bytes**, within the fixed 512 KiB per-arm allowance. Durable
payload alone occupies five packed bytes. These are reference representation
and ordered-circuit counts, NOT Lean heap usage, actual serializer size,
physical analog precision, device energy or measured runtime.

The complete eleven-proposal ceiling is **2162688 sampler steps** and
**36765696 random bits**, with rejected proposals charged. The fourteen
boundaries times eight points plus the actual mismatch query give **113**
balanced queries, **11639 random bits**, and **1017** reset/sampler/servo ticks.
Eleven training resets/commit decisions and one checkpoint round trip are
additional separately charged operations. Attempted and accepted cumulative
displacement have bounds linear in proposal count. B interference is exactly
zero at every revision prefix. Uniformly bounded state does not bound total
work over an infinite stream.

Held-out phase jitter is transfer of already observed relations, not novel-task
competence. `unseen_two_world_average` and
`unseen_independent_relation_chance` retain the independent-label obstruction.
This finite SH05 result cannot close all IL03 aims, establish infinite learning,
prove a living mind, or validate the transformer hybrid or a physical universe.
No native hypothesis, WorkSpec, capability, or Decision is promoted here.

## Exact verification custody

The single attempt began at Unix **1788938935.346894**, after the independently
reviewed contract and driver were frozen. The four-hour authoring stop is
**1788953335.346894** (2026-09-09 11:28:55 UTC), earlier than the absolute
15:00 UTC morning stop. The frozen contract/driver/auditor were not edited.
All nine inherited source and cache fingerprints were checked at each call.

Final source builds: admission call 004, cue call 007, lineage call 011,
controls call 031. Calls 001–031 include ten green builds, eighteen failed
builds and three failed audits, with exact source snapshots, diagnostics and
results preserved. Failed
elaboration and simplification attempts are not mathematical refutations;
none was erased or reclassified as successful. Calls 012/013 encountered
deterministic proof-reduction heartbeat limits; structural induction replaced
that reduction-heavy candidate. Compiler-generated error placeholders in
failed diagnostic snapshots are not accepted declarations in the final source.

Audits 024 and 027 stopped at newly generated helper declarations under the
inherited SH01 namespace (`extremeRaw.eq_1` and `trialProductMeasure.eq_1`).
They did not finish the census. The repair replaces equation-generating
simplification/rewrite steps with definitional unfolding and the existing
`List.ofFn_const`/`write_selected` lemmas. No definition, theorem statement,
distribution, guard, frozen file, or ownership/axiom rule changes. The repair
also avoids the same mechanism in the related training and step measures and
training-output wrappers. Call 025's missing explicit list-length argument
remains a failed repair build; 026, 028 and 029 compile the subsequent steps.
Audit 030 later stopped at `ContinualAssociationLineage.restart.congr_simp`.
Call 031 gives the definitionally identical restart operation the local name
`currentRestart` and its direct equality theorem, so the proof-dependent
congruence helper belongs to the current owner. This adds one named theorem;
it changes no restart behavior or mathematical statement. The earlier
207-theorem compiled candidate remains in its call snapshots.

Source SHA256 fingerprints for the exact final compiled candidate:

- admission: `5f30919e1b3d4f21f7634cc55e5f098590120a1dd9db10be3ca4c45c60538a47`
- cue: `13313484552926d840df2cae37e1dd9adeb68da49ff7bd93e1d0783cdee872e9`
- lineage: `5166e484d8b14701658453add428c0ffcca98c3e3065cfd93537ed2527628ea0`
- controls: `5edec7579a03f65148fb6fad3370338f5a51ad7ecbf195c09e794f54472fc47c`

All-owned audit 032 passed with exit 0 in 488.4383268356323 seconds, ending at
Unix 1788943594.3260238 (2026-09-09 08:46:34 UTC), 4658.97912979126 seconds
after the single begin. All thirteen owners passed ownership/namespace checks
and transitive axiom checks of every owned declaration, including definitions,
under exactly `propext`, `Classical.choice`, and `Quot.sound`. Counts are
304/76/68/57/37/31/85/41/17/61/34/68/237. The final controls build retains two
nonblocking style/deprecation warnings; neither is a proof placeholder.

Audit raw-log SHA256:
`607d9653c349cc7dca6dd1a680215459a168a14bdc960045288d84564eaea86f`.
Audit result SHA256:
`31bf4b5fb6a6c404cf0347ec5d3cf104ed320efacb3d7cb317982c7fb0563cad`.
Begin SHA256:
`b8ace088000f85152a93dcaf69d94bae23b5dd216120c0fe4776f0ae6e95f228`.
The auditor imports authenticated compiled modules at its frozen trust setting;
this is source/build/axiom custody, not independent recompilation or runtime
conformance. All 32 calls are retained: ten green builds, eighteen failed
builds, three failed audits, and the final green audit. No recorded resource
stop occurred. Its final resource sample is 7539774 artifact bytes and
31380361216 free bytes, above the 20 GiB reserve.

Independent source review, registration/projection integration, readiness,
independent integration review, and one new fused full release remain separate
required steps. Canonical main remains
`f4e438ebc43559c512b3bdf192ec1d302c982838` at this author checkpoint.
