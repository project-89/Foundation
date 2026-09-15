# RR03-B3: actual sampled-read interference and conditional retention

Prospective contract, 2026-09-15, before proof scripts or execution. User:
"Ok. Do that now." Base c928f960a92f28ddc9274e95e4323cc268a8615a.
Architecture unassigned, LMHYP-0043 instrument/formalize, maximum rung 0.
Dependencies: accepted B1 source and focused formal V2, and B2 generation 1.
Their original failures, ties, cache provenance and remaining limits stay intact.

## Mathematical object and statements fixed before proof search

Use the exact B1 finite integer Bank, Cue, guarded proposal, step and run.
Each read has 8192 slots, each selecting a bank coordinate and Boolean sign.
An explicit round-robin constructor indexes an ordered nonempty active list by
j modulo its width. The Python support-divides-8192 and distinct/order checks
remain caller/runtime conditions, not a claimed whole-code refinement.
The more general slot schedule theorem includes those admissible schedules.

An individual positive is NOT the inherited endpoint at argument -sign*k.
Its population mean is the actual six-step law, with true initial state and
independent uniform lazy/uint16 innovations, not a linear coordinate score.
It equals (63/64)*(1-cutoff(-sign*k)/65536). The read population mean is the
arithmetic average of all 8192 individual marginal means. Connecting that mean
to a real tape generator needs its marginal law; concentration needs stronger
fresh-law assumptions and is NOT derived here. The sample-error premise below
is explicit, not relabeled an unconditional probabilistic guarantee.

Planned theorem census (helper definitions may be added, not assumptions):

1. argument_bound: B1 bounds imply the sampler argument bound.
2. positive_sample_refines: the actual complemented endpoint equals the
   inherited Boolean loss readout.
3. positive_mean_formula: derive the exact quantized six-step positive mean.
4. positive_mean_is_actual_readout: its integral identity under inherited
   six-step product law, using the exact executable endpoint.
5. coordinate_cutoff_displacement: absolute mean difference is precisely
   63/(64*65536) times absolute integer-cutoff displacement.
6. mean_displacement_bound: the 8192-slot population-mean drift is bounded by
   the average of those exact cutoff displacements.
7. same_coordinates_same_mean: reader-coordinate equality preserves mean.
8. disjoint_proposal_mean: a B1 write disjoint from reader slots preserves mean.
9. proposal_overlap_displacement: the bound reduces to reader slots overlapping
   writer support, with no contribution from untouched coordinates.
10. step_mean_displacement: enabled/disabled B1 step obeys the exact bound.
11. run_mean_displacement: finite B1 run drift is at most the sum of successive
    exact cutoff-displacement budgets along its actual states.
12. cumulative_nonnegative: this cumulative budget is nonnegative.
13. same_tape_cutoff_identity: equal per-slot cutoffs preserve every endpoint
    on the SAME supplied tape; this is not a fresh-sample guarantee.
14. zero_mean: zero bank has the actual 63/128 center, not one half.
15. classify_true_iff and 16. classify_false_iff: exact strict integer
    classifier branches, 128*p > 64*8192 and 128*p < 62*8192.
17. true_margin_preserved and 18. false_margin_preserved: initial mean beyond
    the appropriate strict boundary by more than drift plus sample error
    implies the final actual count's branch; threshold equality does not pass.
19. run_true_margin_preserved and 20. run_false_margin_preserved: specialize
    to the derived cumulative budget for a finite B1 run.
21. identical_population_opposite_margin_obstruction: the same read mean cannot
    simultaneously have true and false margins. This is not a general capacity
    theorem or an impossibility of different outcomes on independent tapes.

Every named theorem must emit exactly one transitive axiom report; allow only
propext, Classical.choice and Quot.sound. No added axioms, proof escapes,
native-decide trust, theorem deletion or claim inflation. Initial truth margin,
sample error, independent laws and runtime correspondence remain explicit
conditions/limits. No probability, learning performance, semantic-codec,
whole-controller, physical, real-time, unlimited-capacity or infinite-learning
claim. No claim that these conditional statements imply finite arbitrary
retention or establish the bank's superiority over any B2 control.

## Source and formal execution boundary

One source-only engineering qualification of CONTRACT.md, ReadMargin.lean,
formal_check.py, test_source.py and README.md through the accepted exact-donor
transaction. Its eight planted source/axiom-parser/assembly tests may not run
Lean, workers, sampler, model, cache restore or scientific data. A distinct
SOFTWARE reviewer and adjudicator may place this UNCOMPILED candidate and its
checker in local main. Preserve failures; one adjudicated correction/recheck.

After exact source placement, register one focused formal Work, not an old B1
retry. Its stdin is the exact accepted B1 file followed by ReadMargin.lean with
only its redundant first import removed. The B1 source is pinned and all its
16 axiom outputs are checked along with all 21 B3 outputs. Fixed declaration
markers go only to stderr; removing them exactly recovers that assembly.
One native COW-cache preparation, unchanged authenticated RR01 supplement,
one no-build EAK preflight, one serial Lean stdin command. No dependency build,
canonical-cache mutation, network, physical-copy fallback or full CI.
Use 16384 MiB Lean, one thread, async elaboration off, immediate stderr;
24 GiB cooperative supervisor RSS ceiling, 20 GiB disk floor, 16 MiB streams,
870 seconds shared checker budget and 900 seconds outer. The exact stdin and
all command/source/helper identities must be frozen before launch. New source
does not inherit B1 proof success. One explicitly adjudicated proof-script
correction/recheck may be authorized; no automatic retry or budget reset.

An independent SOFTWARE/formal Review and distinct Decision decide what the
actual complete compiler output earns. A partial census is not a PASS. No
Foundation, NodeMeta, registry, hypothesis, architecture or rung change.
The later development transformer pilot needs separately frozen source, census,
prompts, budgets, controls and authority. Neither engineering nor formal B3
acceptance launches it. User authorization is not a substitute for that freeze.
