# A small oscillator organism: brief for a first-principles review

## The goal (the project lead's words)
- "A solid baseline across all mechanisms: a small organism that learns and grows and is alive, and then we can scale it up."
- "This is a unified organism we are building ... continuous thinking and computation through trajectories is the final
  goal, not small individual call-response mechanisms."
- His intuition about memory: a memory is a pattern across the whole network, like a Chladni-plate mode. Nested phase
  dynamics add circles to a torus, giving more effective dimensions.

## The substrate (the physics)
The organism is 64 complex oscillators w_i on ONE continuous Langevin trajectory, never reset (dt 0.01, temperature
T = 0.05):

    dw_i/dt = (mu_i + g_i |w_i|^2 - s_i |w_i|^4) w_i + sum_j C_ij w_j - 2 lam (power of the other registers) w_i + drive_i + noise

- **P, 16 sensory units.** Supercritical (mu 1, g -1, amplitude ~1). A cue is a 16-site phase pattern clamped onto P
  (strength 6). Each presentation masks 5 of the 16 sites and adds von Mises noise (kappa 4).
- **L, 16 output units.** Supercritical. The action is read by decoding L's phase pattern against 4 fixed phase codes
  (global-phase invariant).
- **H, 32 hidden units in 16 registers of 2.** Bistable sextic units (mu -0.2, g = s = 1: quiet or engaged), with
  inhibition between registers (lam 4). Together they form a driven winner-take-all.
- **Couplings C are Hermitian** (an energy-based system). Keys are C[H,P]; answers are C[L,H]. ALL long-term memory
  is in C: restarting from saved couplings with fresh dynamics loses nothing.

## Learning, and the software harness around it
- **Key writer.** When a register accepts a presentation, its P->H rows move to the normalized running mean of the
  settled hidden x sensory correlation.
- **Answer writes.** Equilibrium propagation: two nudged settles toward and away from the action's code on L, then a
  local contrast of pair correlations, applied only to the routed register's bonds. A failure shrinks that register's
  output bonds ("depress").
- **The harness is software, not physics.** It runs:
  - the familiar/new test (key match against bars), maturity counts and vigilance bars;
  - search resets (quench a rejected winner, race again);
  - merging of duplicate registers and eviction of stale young ones;
  - an evidence gate (a CUSUM over failures before a mature memory may be rewritten);
  - the write masks, the teaching signal and the presentation schedule.
- **Encoding mode** (L<->H couplings off during the routing race) is a global broadcast.

## The world and the test (the "Gate")
Learning is reward-only (a bandit): one presentation, one action, reward 1/0, 4 actions, 96 presentations per cue.
- **R1:** the internal state identifies the cue.
- **R2:** it learns 6 cues (set A).
- **R3:** it keeps A through a delay plus kill-and-restart.
- **R4:** it learns 6 more (set B) without losing A.
- **R5 revision:** one A cue's action changes. It must flip within 10 episodes, the others must stay put, and the old
  answer must not return after a restart.
- **R6 chaining:**
  - Phase A' reveals x -> o: the outcome o, a phase pattern, is shown on the OUTPUT layer.
  - Phase B' learns o, presented as a cue on the input layer, -> its action.
  - The test is x -> a(o(x)), which was never trained.
- **Also measured:**
  - capacity: 12 and 24 cues on 16 registers;
  - generalization G1: two-factor cues, action = factor 1, tested on held-out combinations;
  - generalization G2: action = (factor 1 + factor 2) mod 4;
  - near-copy cues.

## Baseline result (8 fresh seeds; a rung needs all of them)

| R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|
| 8/8 | 8/8 | 8/8 (perfect restart) | 6/8 (B not learned on 2) | 1/8 | 1/8 |

- **R6 in detail:** with a HARNESS "hop" that copies L's settled pattern back onto P and reads again, chaining scores
  0.61-0.98. Without it, x's own settle gives only what phase A' alone gives.
- **Capacity:** A12 8/8; A24 0.33-0.73 (16 registers).
- **Generalization:** G1 7/8. G2 0/8, with held-out combinations answered BELOW chance (0.01-0.15).

## What ~20 experiments established
1. **Forgetting is overwriting, not fading.** A memory persists in the couplings until a collision (another cue
   accepted into its register) writes over it.
2. **Routing is a driven, bistable winner-take-all.** Whichever register is engaged when a cue arrives keeps it, unless
   a rival's drive exceeds its own by ~1.33x (derived from mean field, measured 1.33). Incumbency has two carriers:
   - the engaged register;
   - the sensory phases, which ring with the last winner's key pattern through the Hermitian back-coupling.
3. **One presentation has an information floor** (16 sites, 1/3 masked, kappa 4).
   - Ranking the best key errs ~0.14%, but any absolute familiar/new threshold costs >= ~3%.
   - Pooling two presentations cuts that ~20x.
   - Young keys are contaminated by other cues. Oracle-pure keys raise 24-cue capacity by ~0.15-0.19.
4. **Revision fails because protection and revision conflict.** A mature memory's failures are held as possible
   collisions, and under reward-only learning nothing then explores, so the old answer persists. During practice,
   incumbency lets a freshly made copy win, but the old register wins at test.
5. **Chaining fails because nothing carries the output pattern back into the input** within the organism's own
   trajectory. A harness hop does it.
6. **G2 anti-generalizes.** Per-cue filing answers a novel combination with its nearest stored neighbour's answer.
7. **Incumbency cuts both ways.** Erasing it with a between-item reset removed both its harm and its stabilizing
   benefit.

## The question
Think from first principles, ignoring how we got here. We suspect a missing principle, not a missing patch.
1. What is the most likely missing principle or architectural idea? It should let ONE organism of this kind do all of
   this with the physics doing the work and a minimal harness:
   - learn from consequences;
   - keep and revise what it knows;
   - compose and chain it through its own continuous dynamics;
   - grow;
   - generalize.
2. Why does the current design (registers as slots, keys plus answers, harness gating) structurally fall short of it?
   Name which results above follow from that.
3. Give a concrete mechanism in THIS substrate (oscillators, Hermitian couplings, Langevin dynamics, EP learning,
   inhibition), precise enough to implement.
4. Give the first experiment that would test it on this Gate, its prediction, and the result that would falsify it.
5. Give one leap: an idea you think is probably wrong but would change everything if right.

Under ~900 words. Be direct, and disagree with the framing wherever you think it is wrong.
