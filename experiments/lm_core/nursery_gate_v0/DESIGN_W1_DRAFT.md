# World W1: a Gate that can tell a mind from a cache (draft, step 2)

**Status:** superseded for the first registered run by `w1/PREREG_W1.md` (2026-09-27). Dev findings that changed this
draft are in `w1/artifacts/dev_w1/README.md`. In particular, the "away" nudge default below was REJECTED: MOUTH is
global-phase invariant, so a sign-flipped contrast reinforces the failed action. Failure now depresses the register's
output bonds instead.

**Sources.** W1 implements the program's own Gate as written:

- `experiments/lm_core/intake/NURSERY_GROWTH_GATE_PROPOSAL_2026-08-10.md` (steps 1–10 and the controls);
- `GATE_SCOPED_v0.md` §2 (distinction sets, R5, R6, action-contingent consequences) and §5 (comparison arms).

It adds two conditions the reflection asked for: a capacity ladder and compositional generalization.

**Why.** W0 simplified the Gate into "predict the consequence pattern of 12 cues". A KV store at equal memory
bytes essentially solves it (plumbing smoke: A 0.94, A after B 0.90), so W0 cannot show anything a cache
cannot. W1 restores the parts of the Gate that a cache cannot pass trivially.

## Changes from W0

1. **Action-contingent consequences, with no answer labels** (proposal step 3; §2).
   - The organism acts: MOUTH decodes one of 4 action codes from L.
   - The world returns success or failure for (cue, action), plus the consequence pattern the action caused.
   - The organism is never shown the correct action.
   - Learning signal (the §2 design rule): a reward that gates a *symmetric* contrast. The nudge is toward
     the taken action's code on success and away from it on failure. It is never a broadcast times an
     antisymmetric trace (NullBroadcast).
   - Exploration comes from the Langevin noise itself.
   - This is a per-cue bandit; W0 was a regression.
2. **R5 revision** (§3; proposal steps 8–9).
   - After A and B, one A cue's rewarded action changes.
   - Pass: the changed rule flips within 10 episodes; the other rules move by less than 10%; the old rule is
     not resurrected after delay and restart.
   - Control: plasticity frozen must not revise.
3. **R6 transfer by chaining** (§2 recombination; proposal step 10).
   - A teaches cue x → outcome state o.
   - B teaches outcome state o (presented as a cue) → preferred action a.
   - Test: present x and score whether the organism acts a. x → a is never trained.
   - Pass: chained success ≥ 0.50, and at least +0.15 over the A-only and B-only organisms. Controls: A-reset
     and B-reset.
   - **This requires an internal chaining path.** The organism's own outcome state must be able to drive
     action selection, which is a recurrence organ the current body does not have. We expect it to fail
     until that organ exists. That is the point of the test.
4. **Capacity ladder** (new).
   - Set A is learned at 6, 12 and 24 cues (with 4 actions).
   - Report R2 accuracy and R4 retention as functions of set size, against the KV store at equal bytes.
5. **Compositional generalization** (new; "transfer beyond the exact training episodes" in the proposal).
   - Each cue is two factor codes on disjoint halves of P (f1, f2 ∈ {0..3}), giving 16 combinations.
   - Training uses 10 combinations; testing uses the 6 held-out combinations.
   - Rule G1: the action is f1 alone. Nearest-neighbour recall can partly solve this, so it is the easy
     control.
   - Rule G2: the action is (f1 + f2) mod 4. Neither a lookup table nor a linear readout generalizes this.
   - Report held-out accuracy for every arm.

## Arms

These carry over from the v0.5 checkpoint:

- **the current organism** (rung candidate);
- **the Gaussian twin;**
- **the KV store at equal bytes,** now storing (cue, action, reward) and choosing the best-rewarded action of
  the nearest stored cue, with random exploration when it has none;
- **the reservoir,** now with a reward-weighted readout update;
- **the canon controls.**

The deferred arms (backprop upper bound, heat accounting) remain follow-ups.

## Decisions for Michael

| Decision | Draft default |
|---|---|
| Reward on failure: "away" nudge from the taken action, or no update | away nudge (symmetric reward-gated contrast) |
| Capacity ladder sizes | 6 / 12 / 24 |
| Generalization rules | G1 (f1 only) and G2 ((f1 + f2) mod 4); the split is 10 train / 6 test |
| R6 architecture | test the current body as is (an expected fail), and scope a chaining/recurrence organ as the next organ |
| Episode budgets | 96 per cue for A and B; revision up to 30 episodes |

The rung thresholds R2–R6 are unchanged from GATE_SCOPED_v0 §3.
