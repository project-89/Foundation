# RR-01: reliable substrate readout and revision

Status: prospective engineering/formal development; no result or execution yet.
User-authorized successor investigation after the completed SH06 experiment.
Architecture assignment: explicitly unassigned. No hypothesis or capability credit.
Baseline: 22cba033b3f842d156e6d4ddb4f8f59d5b2db2a3.
Preserve SH06 Work lmw2-1b9640b533bbea6f86a7cb16a5259325 and
Decision1537c140eb8cd2df0c5cdba055a92ee812e54f825cd2debb23a000b12643871d
verbatim. This is not a retry, amendment or re-scoring of its frozen result.

## Question and separation

Can an explicit bias-corrected sampled readout and confidence-based revision
gate expose the information learned by the unchanged SH01/SH05 integer update
without borrowing direct access to its signed coordinate as the production
decision? Can that readout's finite error contract compose through eight steps?

RR-01 is a bounded substrate-only engineering/development plus focused Lean
milestone. RR-02 is a separately preregistered actual frozen-transformer
experiment, conditional on accepted RR-01 and a new exact scientific contract.
RR-02 must make the transformer combine retrieved information with an
instruction, rather than merely copy a supplied answer. Nothing in this file
starts RR-02 or grants a scientific verdict. No change to SH06 source or corpus.

Read-only post-hoc SH06 motivation: both memory-coordinate signs are correct
after acquisition in all32lineages; final changed-A sign is correct exactly in
the16lineages granted revision, and unchanged-B remains correct. These are
diagnostics, not replacement SH06 scores or held-out evidence for RR-01.

## Frozen first engineering candidate

Keep the existing integer cutoff, six-step lazy endpoint, two-cell sensor,
16384-trials-per-branch proposal, +/-32768 guard and current five-byte codec
unchanged, importing the accepted SH06 runtime. No direct sign access in the
sampled readout or its revision gate.

Each reliable read uses8192 independent endpoint tapes of18bytes each, generated
under a new disjoint development namespace. At cue=false, the true-bit mean is
(63/64)*(1-cutoff(-k)/65536). Its zero-coordinate center is63/128,
not1/2: six lazy steps initialize at true, and their final result is one sample,
not six independent votes.

Let C count true reads among8192. Return true iff128*C >64*N;
false iff128*C <62*N; otherwise abstain. This is the corrected mean centered
at63/128 with half-width1/128, strict boundaries, and no fitted threshold.
Readouts carry count,N and decision only, no evaluator label or memory sign.
The direct-coordinate-sign arm is a disclosed diagnostic comparator, not a
physical oscillator readout or the selected solution.

The revised gate takes its own aggregate pre-observation prediction, then the
same later supplied observation as every control. It permits the original
eight guarded revision ticks only on a confident disagreement at cellA.
An abstention causes no grant, is counted as a failed decision/detection, and
does not obtain an extra observation, hidden oracle, replay or retry. All
evaluation reads are pure; no control can use future task truth. CellB must be
bit-exactly unchanged during A revision. No saturation repair in this candidate:
rejected proposals and missed/false permissions remain visible.

## Controlled development benchmark

One deterministic32lineage census: four Boolean worlds x eight replicates,
independent of SH06's domain. Same A,A,B acquisition, current-memory restart,
changed-A and unchanged-world twin, eight revision ticks, two sensed cells,
held-out offsets[-1024,1024,-2048,2048], and reached trajectories of horizon8.
Evaluation at acquisition-complete and revision-complete boundaries. Score every
row; abstention ends motion and preserves all remaining failures in denominators.
No best seed, optional repeat, fitted operating point or evaluation selection.

Factorial mechanism controls: old one-sample read+old gate; aggregate read+old
gate; old read+aggregate gate; aggregate read+aggregate gate. Also zeroed-memory
reads, no-learning writes, full-history surrogate-label scramble, last-observation
lookup, bounded recurrence, direct-sign diagnostic, and unchanged-world twin.
All arms receive the same observed information, training words, fresh endpoint
tapes and observation timing. Cheap controls are not padded with fake compute.
Record real proposal/sample/update costs separately; larger read budgets are
disclosed treatment costs, not claimed efficiency. Baselines have zero selection.
The frozen reference remains50%context and perfect strong controls on the old
task; it is not a score to beat by changing its denominator.

Development targets (not native scientific credit): aggregate+aggregate >=99%
acquisition routing and >=99% postrevision routing; >=90% complete final8-step
trajectories; unchanged memory exact; all restarts current; compare every factorial
arm, false/missed permission and saturation. Record targets as pass/fail; failure
does not change them. Strong-control superiority is not expected or required:
lookup can be perfect here, and tying it is not oscillator advantage.

Initial engineering command: one exact-source qualification of unit tests,
analytic/negative fixtures and this complete development census. One initial
SOFTWARE review, at most one expressly adjudicated defect correction and recheck.
1800second ceiling,16MiBstreams,20GiBdiskfloor; no model import/inference.
All code and these targets committed before this command. Development outcomes
cannot become held-out scientific evidence. No automatic new WorkID budget reset.

## Lean obligations and honest boundary

1. Derive/instantiate the reader's63/128 zero center and deterministic count
   thresholds; distinguish endpoint mixing from averaging independent endpoints.
2. Prove a confidence decision is correct when the actual Bernoulli mean is
   separated from the center by1/40 and empirical error is strictly below11/640.
3. Derive a finite concentration bound under explicitly independent, bounded
   endpoint draws; state every law/margin assumption and connect to the actual
   reader. For N8192 the one-sided Hoeffding exponent is121/25. Do not present
   deterministic SHAKE words as a theorem about independent random draws.
   Use the one-sided wrong-OR-abstaining tail directly: the two-sided absolute
   deviation bound would be twice as large and does not establish1/80 here.
   The mean margin must be aligned with task truth, conditional on every reached
   history and fresh draw law. Confidently wrong memory is not a correct margin.
4. Prove confident-disagreement revision permission and bit-exact other-cell
   retention; no assumption of successful acquisition may be called universal.
5. Prove an eight-step union-bound composition from per-step error budgets,
   without smuggling independence between trajectory steps or assuming all
   actual reachable states satisfy the margin. <=1/80 per step gives <=1/10
   total failure. Establishing the reachable margin is a separate premise/check.

Focused proof file outside the production registry, with explicit all-owned
axiom audit; no sorry, axioms or native_decide. No inherited Lean/registry change.
Uncompiled source is unverified. Existing physical-device, infinite-learning,
generalization, language and real-time frontiers remain open.

## Successor transformer gate

Only after accepted source/development and focused formal evidence: freeze a
fresh evaluation domain, compositional instruction task, complete denominators,
strong controls (lookup, recurrence and appropriate attention/associative-memory
baseline), matched information and declared selection/resource budgets. Hold
transformer weights fixed. Review the actual model's instruction instrument
before scoring; failure is vehicle infeasibility, not license to swap models or
prompts until green. Keep substrate contribution and transformer contribution
separate with both bypass interventions. Use one separately executed scientific
run, immutable publication, independent numeric RESULT and distinct Decision.
No guarantee of success, physical oscillator realization or comparative advantage.

## Exact first-candidate census and control matrix

Read mode / gate mode / writes:

| Arm | Scored read | Pre-observation gate read | Writes |
| --- | --- | --- | --- |
| original | first endpoint | first endpoint | original guarded |
| read_only | aggregate | first endpoint | original guarded |
| gate_only | first endpoint | aggregate | original guarded |
| treatment | aggregate | aggregate | original guarded |
| reset | aggregate from zero copy | aggregate from live state | original guarded |
| no_learning | aggregate | aggregate | compute guarded, discard memory change |
| scramble | aggregate | aggregate | guarded, surrogate label for whole history |
| lookup | last label | last label | immediate observation write |
| recurrent | coordinate sign | coordinate sign | original bounded recurrence |
| direct_sign | coordinate sign | coordinate sign | original guarded |
| unchanged_world_twin | aggregate | aggregate | guarded, A label does not flip |

All baseline write rules, zero-state decisions and sample costs are explicit in
source. First-endpoint arms take bytes0..17 of the identical8192-endpoint tape;
no different noise is selected for those arms. All relevant no-learning,
scramble and twin interfaces equal the treatment's. Reset affects only scored
read memory, not live learner/gate state. Zero sign and inconclusive aggregate
are abstentions; recurrent's historical strict >0 returns false at zero.

Domain SH06_RR01|development-v1; address ASCII domain|world|replicate|purpose|ordinal.
World0..3,replicate0..7, purposes training(0..10),heldout(0..7),detection(0),
trajectory(0..15),scramble(0). Each tape masks every third byte's low bit and
retains two little-endian word bytes, exactly as inherited primitive input.
Both scoring boundaries reuse the same heldout/trajectory tapes per address.
Trajectory ordinal=8*start+step, start0/1,step0..7. Actual action chooses nextcell;
sample=center[nextcell]+offset[step%4]. No teacher forcing.
Exactly5632 routing rows=32*11*2*8;11264 trajectory rows=32*11*2*2*8, including
every abstention tail. Each arm has512 routing rows and128 complete trajectories,
64 at each boundary. Final trajectory target uses all64 per arm. No optional
subset, every-lineage selection or margin filtering of the scored census.
State-margin/permission diagnostics remain descriptive and never remove a row.
This clarification incorporates the independent preimplementation review's
three scope findings before any command, tape or experimental execution.
