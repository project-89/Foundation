# B13 — bounded projected learner, prospective contract

2026-09-20. Continuing user milestone; parent plan is
`realizable_learning_milestone_v1/PLAN.md`. Source base
`162858d73106391ccc07e5da0edb8f12369b5989`. B12 Work
`lmw2-197818b3052d97163e650f6a3768ca47`, Decision
`72a876ae7be3d6bb2fd4e6b2b40ca3f4ce705ded356ff6f1dccbb3ac381f45fc`.
This contract precedes implementation, proof search and performance execution.
Architecture unassigned; LMHYP-0043 stays open.

## Question and honest change of object

Can an executable, finite shared-coordinate learner acquire and revise eight
overlapping three-bit associations, retaining useful current competence and
attempted observations within four tick positions, without an answer table in
its reader? On the consecutive-tick workload these are the last four attempts.

B12 established a history-only obstruction to one original joint gate. Its
current-only witness damaged five current protections. Splitting commit alone
is not a sufficient repair. This successor changes BOTH update and readout:
exact rational linear readout and interference-cancelling projected correction.
It is an algorithmic reference, NOT unchanged SH06, EP, oscillator dynamics,
physical realization or proof that the intended oscillator hybrid works.
The oscillator realization bridge remains an explicit subsequent obligation.
Even a complete positive B13 pipeline cannot by itself close the broader
oscillator-learning milestone or grant scientific/architecture/rung credit.

## One learner, no search

Two separate banks: current capacity eight keys and history capacity four
chronological slots. Each bank has sixteen shared coordinates for each of three
output bits (96 rational coordinates total). A cue has sixteen entries +/-1/4,
derived label-blind from SHA256 of a fixed version domain, lineage, bank kind,
and key (current) or slot (history). Every cue uses every bank coordinate.
Do not screen, retry or choose cue seeds using rank, labels or outcomes.
Record all cue inner products and innovation energies, including zero values.
Projection must use a genuinely orthogonal basis, not the original overlapping
cues as if they were orthogonal. No unique private coordinate per association.

For an observation of key k with value in 0..7, the desired bit targets are
+/-1. Readout is the actual paid rational dot product of cue and learned state;
it is not an oracle for the old nonlinear sampler. No answer-bearing replay,
desired-bank snapshot, target codebook, saved labels or global target-state
feasibility solve may be used. Persistent metadata contains only key identities,
history key/tick tags, clock, configuration and the learned rational state.
The caller supplies only the current allowed observation, not evaluator truth.

Construct an unnormalized orthogonal basis by exact rational Gram-Schmidt of
all currently protected cues in canonical key/slot order. Dependent basis
vectors are skipped; no square root or supplied orthonormality assumption.
Exclude the current key being revised, or the history slot being overwritten.
Project the proposed cue off that basis to obtain v0. If its squared norm is
below 1/64, refuse this bank write. Otherwise set v=v0/<c,v0>, check exactly
<c,v>=1 and <p,v>=0 for EVERY protected cue, then for each bit perform
w'=w+(observed_target-<c,w>)*v. One construction and one candidate only.
Any certificate failure is an implementation error, not a new proposal attempt.
Zero energy or a protected alias is a genuine capacity/compatibility refusal.
The exact correction uses no ridge (lambda=0); division is licensed only by the
explicit innovation floor. There is no clipping, rounding or fallback solver.

Reject a candidate bank if any coordinate exceeds absolute32, any rational
numerator/positive denominator exceeds128 bits, or the operation/persistent
budget is exceeded. Rejection preserves that bank's values. A rational operation
uses checked128-bit inputs; pre-reduction binary arithmetic may use up to257
bits (products256, sum of products257), not an unbounded precision claim.
At most50,000 counted rational arithmetic/comparison operations per observation
across both banks, and at most4,096 simultaneously represented rational slots
in the declared algorithmic workspace. Instrument actual counts; separately
measure Python process RSS rather than calling representation bytes total RAM.
Canonical complete persistent checkpoint ceiling32KiB includes configuration,
both matrices, keys, tags and every rational numerator/denominator. Projection
basis is recomputed and charged; no uncharged persistent inverse or label cache.

## Causal revision, history and capacity policy

Inputs are strictly increasing ticks1..65535 and key integers0..65535. Values
are three-bit integers, not booleans masquerading as integers. Current keys
are admitted in observation order up to eight; a ninth new key is refused,
while revisions of admitted keys remain eligible. No current-key eviction.
An absent current key reads unknown even if its incidental dot product matches.

At every valid observation, expire ALL tags with tick-source_tick>=4 and the
history slot (tick-1) mod4 BEFORE its new history attempt, regardless of current
or history admission. The slot then
receives a tag only if its history write succeeds. History includes attempted
observations independently of current admission; time and expiry advance on a
valid refused write. Current and history commits are independent and each is
reported. Query by exact observation tick and key, not nearest stored event.
Invalid input changes nothing. Current rejection is not whole-checkpoint
rollback because clock/expiry/history can advance. Never cite B7 admitted-only
suffix semantics as a proof of this different attempted-time policy.

Linear bit decoding is true at score>1/2, false at score<-1/2, unknown otherwise;
all three bits must decode. No metadata path may return the observed value.
The experiment's latest attempted truth includes every refused observation.
Expired-history queries stay in the overall accuracy denominator; the fixed
within-window subscore is separately named, not a retrospective exclusion.

## Pipeline and review budget

1. Engineering source Work: learner, bounded checks, canonical checkpoint and
   fresh-process reader, fixtures, experiment driver, formal source and audit
   runner. Only planted source fixtures may execute here, no evaluation lineage,
   sampler-performance run or compiler. Native300s, soft270s,5GiB disk floor,
   16MiB streams. Independent FATAL-capable source review and distinct Decision.
2. Separate formal Work: one focused serial Lean audit after source acceptance,
   <=900s aggregate including at most one explicitly adjudicated correction;
   870s subordinate budget, Lean16384MiB/cooperative RSS24GiB,5GiB disk floor,
   authenticated inherited no-build cache only. No cache rebuild/download,
   network, full CI, concurrent Lean or unregistered compiler probes. If the
   inherited cache is unavailable, preserve a bounded blocked receipt rather
   than silently assembling an unreviewed toolchain. Formal review and Decision.
3. Separate one-shot toy after both acceptances: exact frozen full census below,
   native7200s/soft7080s,5GiB floor,16MiB native streams,128MiB new artifacts,
   peak process RSS2GiB (cooperative measurement, not OS containment). No retry,
   reduced census, tuning, performance-conditioned fixture/metric change or model.
   Authenticate all sources before import; preserve partial failures, raw costs,
   receipts and adverse results. Independent results Review and distinct Decision.
4. Exact clean local integration and milestone synthesis. Full scientific credit,
   compiled-registry promotion and oscillator realization remain separate.

A review that finds nothing is a FAILED review; FATAL must remain available.
One initial attack and at most one corrected recheck per review kind. A failed
run is evidence, not permission to create another Work for the same attempt.
All B3/B6/B8/B11/B12 failures, corrections and custody scars stay immutable.

## Frozen toy census, controls and success gates

Four fixed evaluation lineages0..3, domain `RR03-B13-evaluation-v1`; source tests
use the disjoint `RR03-B13-fixture-v1` domain. No development sweep or selection
for any arm. Thirty-two observations per lineage: four passes over keys0..7,
order on pass e is (3*j+e) mod8 for j0..7. Initial value for each key is its
label-domain SHA256 first byte modulo8; pass e adds3*e modulo8. Thus each
lineage contains eight acquisitions and24 actual changed-value revisions.
No claims of blind held-out validation: seeds are prospectively fixed, unscreened
development lineages, not independent external replication.

Seven arms: projected; matched unprotected normalized delta (same linear cue,
unit-norm cue correction, one step, budgets and policy); projected zero-write;
projected reset (clear complete memory after observation16, before its queries);
projected mismatched-observation (value XOR1 on every observation); unchanged
SH06/B1 primitive/policy instantiated on the matched input wrapper; strong exact
KV using its full32KiB budget, without artificially restricting it to eight keys
or four history records. SH06 uses128 bounded integer coordinates, old B1 SHA
support4 cues,75atoms, current key*3+bit and history51+slot*3+bit, eight-round B1
policy and8192-endpoint readout. Its wrapper shares attempted-time expiry and
independent current/history semantics, but does not acquire a projection law.
The original primitive/readout/policy source must remain byte-identical. This
is a matched new wrapper, not a rerun or unchanged whole B6/B11 controller.
Do not replace actual SH06 endpoint samples with conditional means. PRG tapes
are paid; record nonce/domain/counters/hash chain and generated versus consumed
bytes separately. No coupling or equal-compute claim across unlike algorithms.

After every observation, query all eight current keys and each existing source
tick at delays0..7. Score known current facts, unknown-current abstentions,
in-window history (delay0..3), expired history and overall attempted-truth accuracy
separately. Report per-key, per-lineage and full-trajectory denominators; never
report only accepted writes or final accuracy. Record before/after competence of
unchanged current facts, acquisition and actual revision success, bank-specific
admission, refusals, protected residuals, headroom and every resource counter.
Each arm receives128 observations; all seven have896 observations in total.
Per lineage/arm there are256 current queries (228 known,28 unknown) and228
history queries (122 in-window,106 expired):484 queries. Thus each arm has1936
queries and the seven-arm total is13552. Answerable attempted-truth queries per
arm are1824, including expired history; unknown-current abstentions are112.

Fresh-process restore/read checks at ticks16 and32 for every lineage/arm must
receive only that current checkpoint and read requests (plus fixed query tape
innovation for SH06), never observation replay. Compare canonical checkpoint and
all requested answers against the same-checkpoint in-process reader. Reset is
intentional at16 and cannot be passed off as successful retention.

Positive finite linear competence requires projected:128/128 current and
128/128 history acquisitions/revisions admitted; every known-current and every
within-window query correct; zero unchanged correct-fact losses; all fresh
restores exact; all declared budgets respected. In every lineage, at least half
the28 current cue pairs must have NONZERO dot product and every cue must have a
nonorthogonal neighbour; otherwise report geometry failure, no reseeding.
Projection-attributed benefit additionally requires fewer unchanged-current
losses AND higher known-current accuracy than the matched unprotected arm.
Observation dependence additionally requires strictly higher known-current
accuracy than zero-write, reset and mismatch arms. KV may tie or beat projected;
a tie demonstrates function, never substrate advantage or efficient storage.

Separate planted hostility controls, never counted as learner competence:
ninth-key overload; opposite labels at distinct keys with an identical cue;
revision while mistakenly protecting itself; below-floor innovation; finite
coordinate/bit/operation budget refusal; unknown key; expired history; malformed
or noncanonical checkpoint. Expected rejection is correctness of a boundary,
not successful learning. Preserve failures to acquire incompatible observations.

## Finite Lean obligations and limits

Use finite rational dot products and the actual affine update. Prove its exact
target and collateral identities, exact certified-direction correction and
retention, positive-error progress, coordinate-headroom bound, zero-direction
no-op and incompatible same-cue labels. Prove the one-step latest-observation
truth relation (revised key excluded, unchanged keys retained), and attempted-time
window/expiry facts. Provide an explicit all-shared nonorthogonal two-cue witness
with constructive dual directions and bounded state for arbitrary +/-1 labels.
This supplies nonvacuity, not a theorem that every eight-key hash family fits.

The runtime must construct and check every actual direction certificate and
budget from its own state. Do not smuggle target correctness or orthogonality
into an unchecked Python premise. The Lean certificate-consumer theorem is not
whole-Python/Fraction/Gram-Schmidt refinement or a proof of fresh sampling laws.
Exact rational arithmetic avoids an unquantified rounding/clipping residual;
any later floating, integer-oscillator or sampled realization needs a new bridge.
Compile all owned declarations with axioms limited to propext, Classical.choice
and Quot.sound; no sorry/admit/opaque/unsafe/native_decide escape or NodeMeta
promotion. Freeze exact theorem inventory and source hashes before registration.
