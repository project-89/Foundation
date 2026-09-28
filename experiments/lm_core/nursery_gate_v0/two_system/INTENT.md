# Two-system organism: design intent (input to the prior-art sweep; not a design, nothing registered)

**Date:** 2026-09-27. Michael: "let's do the two system organism next. We have had a lot of similar ideas with a K fast
and K slow, with a flash archive memory, etc. Let's dig into it!"

## Why

Two registered runs show each single-memory organism failing in the way the other succeeds.

**W1 (Decision f42c896a): the shared binding organ.**
- What works: it learns from reward alone (R2 5/5) and generalizes the simple factor rule (G1 held-out 0.92).
- What fails: it forgets A while learning B (R4), rarely revises one rule (R5 1/5), and loses capacity at 12 and 24
  cues.
- The G2 addition law is learnable under supervision (noise-free decode 1.0) but is at chance under reward.

**v0.5 and W1 reference arms: the segregated registers.**
- What works: they retain better, as a lookup.
- What fails: they memorize, and on group-structured tasks lookup anti-generalizes below chance. The training
  residual is minus the held-out complement (W1 dev README §4).

**The formal reason.** `RetentionPlasticity.lean`: a single shared carrier cannot both retain losslessly and keep
learning; segregation is the only proven escape. The complementary-learning-systems reading is:
- a fast, segregated, episodic store;
- a slow, shared, structural store;
- consolidation from the first into the second by interleaved replay;
- writes gated by surprise (prediction error), not by raw reward.

## The organism to design

1. **FAST system:** segregated episodic registers or a fast coupling K_fast, one-shot and address-separated.
2. **SLOW system:** a shared structural store (a slow coupling K_slow and/or the triadic binding organ T) that
   extracts rules.
3. **ARCHIVE:** a "flash archive" of experienced episodes (cue, action, outcome), exact, restorable, and never a
   truth channel.
4. **CONSOLIDATION:** offline replay of archived or fast-stored episodes into the slow system, interleaved (so the
   slow system never sees blocked A-then-B training), with pruning or synaptic downscaling ("sleep").
5. **GATING:** reward prediction error or mismatch (novelty) decides what is written, where, and how strongly. It
   must respect NullBroadcast (a scalar gates a symmetric contrast only) and the phase-invariant readout (in a
   phase code, "no" is depression, never anti-alignment).
6. **READ:** how fast and slow contributions combine at action time (arbitration by confidence, familiarity, or
   precision).

## Questions the sweep must answer

1. What the program already has, with results, on K_fast / K_slow two-timescale couplings, flash or archive memory,
   segregated consolidation, replay/sleep/dream phases, reconsolidation, and fast-to-slow transfer. Look in Lean,
   docs, experiments, the Living Mind engine (lattice_engine), and the parent repo, at every date.
2. Which of these were measured, with what verdicts. Which failed, and why.
3. What Lean already proves about fast/slow separation, protected updates, retention, archive recovery, thermal-epoch
   legality, and reward credit, and which proven constraints any design must respect.
4. Which pieces can be PORTED to the Nursery amplitude-phase organism (v0.5 body, v0.6 binding organ, RewardSegEP)
   rather than invented.
5. Earlier preregistrations, intake items or hypotheses that this work would duplicate or should build on.

Context the searchers should not re-derive: `../w1/PREREG_W1.md`, `../w1/artifacts/dev_w1/README.md`,
`../w1/PRIOR_ART_W1_POSTREG.md`, and the W1 Decision
(`experiments/lm_core/reconciliation/v2_receipts/lmw2-79eac60e1c68b1f518725da03543cd61/NURSERY_W1_TOY_DECISION.md`).
