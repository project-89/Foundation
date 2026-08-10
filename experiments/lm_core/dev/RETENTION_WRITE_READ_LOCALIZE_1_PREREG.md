# RETENTION-WRITE-READ-LOCALIZE-1 preregistration

Status: frozen development protocol; no runner, qualification result, scoring
result, or scientific number exists at this commit.

Authority: development only. This protocol grants no claim, packet,
capability, rung, integration, production, or independent-validation credit.

## 1. Question and inherited result

RETENTION v1.7 ended with the mandatory token
`INCONCLUSIVE_NONCONVERGENCE`: each functional arm failed to converge on
119--120 of 120 trials per seed. Its direct K reader scored 66/360 and the
theta control 59/360 against descriptive chance 60/360. The exact result is
bound by commit `7ce843e4462398f5ea8f3e6de6104cde813f937b`, result-receipt SHA-256
`93c102fbe3e6be809b9e6122c72594847532c236552bfd0174f94acb1198c7e9`,
and review commit `37ea7faa6606da7ba2a847f264599ee918abea03`.

K was byte-static throughout that experiment. The D=200 BODY phase evolution
therefore could neither erase nor maintain K, and every K-plus-cue reader saw
the same object it would have seen at D=0. This experiment removes that
irrelevant delay and localizes the failure between the write and the reader.

The question is:

> Does the frozen bounded sparse Hebbian write create a cue-conditional energy
> signal in K, and if so can either already-frozen lawful reader extract it?

## 2. Frozen cohort and inherited arithmetic

Scoring root seeds are exactly `[32452843, 49979687, 67867967]` in that order.
Qualification seed `86028121` is burned and may never score the hypothesis.
No replacement, resampling, early stopping, or seed-conditioned change is
allowed.

Each seed uses the existing v1.6 deterministic input generator unchanged:

- 24 phase sites;
- six random phase patterns;
- 120 balanced trials, twenty per class;
- eight cue sites and sixteen unseen scoring sites;
- one target-independent mask of exactly 55 unordered pairs;
- the existing reciprocal nonnegative K0;
- the existing normalized correct and wrong-content Hebbian proposals; and
- the existing common dose, Frobenius, entrywise, support, and nonnegativity
  bounds in `retention_inputs.construct_carriers`.

The lawful functional and direct readers are the exact implementations in
`retention_reader.py`. They receive only K plus the declared cue. They never
receive the pattern bank, class label, unseen mask, candidate completion, or
score.

## 3. Reader-positive instrument control

Before an actual cell can be interpreted, both readers and the diagnostic
oracle must pass a deliberately easy synthetic control.

The synthetic bank has six constant-phase patterns, with phases exactly
`[-0.75, -0.45, -0.15, 0.15, 0.45, 0.75]` radians on all 24 sites. Its carrier
is the complete reciprocal graph with off-diagonal weight 1.0 and zero
diagonal. It uses the same 120 class/cue schedule as the actual cell.

For every scoring seed:

- synthetic direct reader success is exactly 120/120;
- synthetic functional reader success is exactly 120/120;
- synthetic functional nonconvergence is exactly 0/120; and
- synthetic oracle success is exactly 120/120.

Failure of any clause emits `READER_INSTRUMENT_INVALID` before the scientific
tokens. The qualification seed must pass the same clauses before scoring is
authorized.

## 4. Truth-separated energy oracle

The oracle is diagnostic instrumentation, never a mechanism or capability.
For trial class mu and cue-site set C, it constructs six hypothetical full
states. Every hypothesis uses the actual cue values from class mu on C;
hypothesis nu uses pattern nu only on the sixteen unseen sites. Thus all six
hypotheses have byte-identical cue coordinates and candidate selection cannot
be performed from cue similarity.

For carrier A in `{K, K0, Kw}`, the oracle computes the exact finite Kuramoto
energy

`H_A(theta) = -sum_{i<j} A_ij cos(theta_i - theta_j)`

for the six hybrids and chooses the lowest energy, breaking exact ties by the
smallest class index. The true margin is the lowest distractor energy minus
the true-completion energy. Pattern-bank access is confined to this oracle and
the terminal evaluator. Oracle output can diagnose representation but can
never satisfy a lawful-reader bar.

A cue-only oracle is also evaluated by assigning every hypothesis energy 0;
the balanced schedule requires exactly 20/120 successes.

## 5. Actual arms and per-seed summaries

Every one of the same 120 trials is evaluated under:

1. correct K, energy oracle;
2. K0, energy oracle;
3. wrong-content Kw, energy oracle;
4. cue-only tied oracle;
5. correct K, lawful direct reader; and
6. correct K, lawful functional reader.

The result retains per-trial predictions, true margins, reader convergence,
applied-step counts, and terminal successes. No pooled p-value or IID claim is
made.

The write-signal bar passes a seed only when all of the following hold:

- correct-K oracle successes are at least 60/120;
- K0 oracle successes are at most 30/120;
- Kw oracle successes are at most 30/120; and
- correct-K oracle successes exceed both control counts by at least 18/120.

A lawful reader passes a seed when either:

- direct successes are at least 60/120; or
- functional successes are at least 60/120 and functional nonconvergence is
  below 7/120.

The same signal and reader conditions must pass separately on all three
scoring seeds. A pooled total cannot rescue a failed seed.

## 6. Total outcome precedence

Exactly one token is emitted by strict first match:

1. `RUN_INVALID` -- source, manifest, seed, finite arithmetic, dimensions,
   bounds, output sealing, deterministic replay, or truth-separation fails.
2. `READER_INSTRUMENT_INVALID` -- any synthetic-control clause fails.
3. `WRITE_SIGNAL_ABSENT` -- the write-signal bar fails on any scoring seed.
4. `SIGNAL_PRESENT_READER_FAIL` -- the signal bar passes every seed but no
   lawful reader passes every seed.
5. `WRITE_READ_PASS` -- the signal bar and at least one named lawful reader
   pass every seed.

Reader-specific flags report direct and functional status without changing the
token. `WRITE_SIGNAL_ABSENT` is limited to this write, budget, task, and oracle;
it is not an impossibility theorem. `SIGNAL_PRESENT_READER_FAIL` is limited to
the two frozen reader classes. `WRITE_READ_PASS` is bounded associative
write/read evidence only.

## 7. Qualification, execution, and custody

The implementation must be committed and clean before qualification. A
manifest must bind this preregistration, every imported source, the runner,
tests, exact interpreter and NumPy versions, scoring-seed tuple, and the one
authorized command.

Qualification uses only seed `86028121` and must prove:

- the complete synthetic positive control;
- cue coordinates are byte-identical across all oracle hypotheses;
- the lawful reader request contains only constants, decoder, coupling, and
  cue;
- altering or withholding the oracle bank cannot alter a lawful-reader output;
- K, K0, and Kw satisfy the inherited exact write bounds;
- cue-only oracle success is exactly 20/120; and
- malformed, nonfinite, duplicate-key, wrong-seed, wrong-source, reused-output,
  and unsealed-output fixtures are rejected.

After a distinct read-only built review passes, the three scoring seeds execute
exactly once into one previously absent output directory. Output files are
mode 0444 and directories 0555 before the unique terminal is published. A
missing or non-completed terminal is `RUN_INVALID`; there is no retry.

## 8. Scope firewall

This experiment does not test delay-dependent forgetting, active K change,
maintenance, rehearsal, working memory, winding, SU(2), holonomy, sequence or
plan storage, routing, learning, language, action, or an integrated Living
Mind. It changes no Lean theorem and proves no mathematical necessity.

If the result is `WRITE_SIGNAL_ABSENT`, repair or replace the write geometry
before adding dynamics. If it is `SIGNAL_PRESENT_READER_FAIL`, build the reader
the represented energy geometry requires. Only `WRITE_READ_PASS` may unlock a
separate preregistration with a real K-changing stressor and strictly local
maintenance.
