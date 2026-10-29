# Context sharing in an oscillator organism: brief for a first-principles panel

## The goal (the project lead's words)
- "My dream was always to make smaller models faster and continuous, and to get the living mind to the point where it
  is a viable alternative to modern transformers."
- The organism should be "a small organism that learns and grows and is alive", with most of its mechanisms in the
  physics, running continuously, thinking in trajectories.
- His picture of memory: "the substrate has to continually ring"; vibrations "awaken sympathetic things. A smell might
  awaken a memory"; "previous cues or memories or learnings influence the next ones", and that is what context is.

## The substrate (the physics)
One continuous Langevin trajectory of complex oscillators (amplitude and phase), never reset (T = 0.05):

    dw_i/dt = (mu_i + g_i |w_i|^2 - s_i |w_i|^4) w_i + sum_j C_ij w_j - inhibition_i + drive_i + noise

- **Senses**: 64 supercritical units; a cue is a phase pattern clamped onto them, with noise and a third of the sites
  masked on each presentation.
- **Mouth**: 64 supercritical units; the action is decoded from the mouth's phase pattern against 4 fixed codes.
- **Registers** (memory slots): 64 or 128 of them, each two bistable hidden oscillators (quiet or lit), competing through
  feedforward and lateral inhibition, so under a cue one register wins (a driven winner-take-all, decided by the
  physics, not ranked by a computer).
- **Couplings C** hold all long-term memory: a register's KEY (couplings from the senses, Hebbian) says which cue lights
  it; its ANSWER (couplings to the mouth, written by equilibrium propagation from reward) says what it says.
- **Each register holds one answer for one cue.** It is a localist slot.

## Context: the slow bank and the rows
- **The bells.** Every register has its own row of 6 slow linear oscillators ("bells") with log-spaced decay rates
  (1, 1/3, 1/9, 1/27, 1/81, 1/243 per presentation). While a register is lit, a lit-gated channel strikes its bells
  (moves them about a quarter of the way toward a ceiling, at the register's phase); otherwise they ring down. So the
  bank holds "which memories rang, and how long ago", over a power-law-like span of time.
- **The reading.** At each cue's onset, the bells' envelopes relative to their own slow averages (adaptation: what is
  different now), weighted toward the fast bells, normalized: a vector a over all bells.
- **The rows.** Each register m has a row W_m over the bells (its own bells excluded), its learned coupling FROM the
  bank. The match r_m = W_m . a sets the register's input gain for this presentation: above a bar (0.15) the register
  is lifted (gain up to 1.4: "I have been right here"), below minus the bar it is dropped toward a floor ("I have been
  wrong here"; floor 0.1 or 0.6 in the two main arms), neutral (0.85) in between. Rows learn by a delta rule: a reward
  moves r toward +1 at this reading, a failure toward -1.
- **Slow units per register**: confidence (rises with rewards), surprise (rises with failures), and a reward trace
  (struck at a reward, leaking in time). A surprise crossing reopens a register (it may revise its answer).
- **The sibling search** (new this week). A register SURE of its answer (confidence >= 0.4) that fails where its row
  has not proven the context (r below the bar), while it has been rewarded recently, does not revise: its row marks
  the context foreign (toward -1), and a recruitment race runs without it; another register for the same cue that
  lights takes the trial, or a spare register is born into this context. A failure without a recent reward is taken
  as a changed rule and revises the answer (needed for a revision test).

## The world that exposes the problem
**The K-context world.** K context cues (each with its own action) and 2 target cues. Trials come in pairs: a context
cue, then a target cue. Contexts fall into 4 classes (k mod 4), and a target's correct action depends only on the class,
through that target's own permutation of the 4 actions. The class is hidden: contexts 2, 6, 10, ... are random,
unrelated phase patterns that are "the same" only because the targets want the same actions after them.

What the organism does now (results this week):
- With the sibling search, the target's registers FOLD: at K = 32 each target ends with 5-13 registers, each owning
  the 8 contexts of one class (purity 1.00), targets 0.87-0.99 correct (4 seeds, best arm), controls with the bank
  scrambled or frozen at chance (0.25). Before this, nothing learned K = 32 at all (one register per context, 32 per
  target, collapse). A Lean proof says the ideal search keeps at most 4 registers per target, whatever K, with at most
  3 wrong tries per context.
- The bank's context signal is clean: different contexts' readings overlap little (p99 about 0.05), and a context's
  own reading is the closest to itself 97-100% of the time.
- Cost: every target cue discovers the classes ON ITS OWN. Its registers must each be tried, fail, and be marked in
  every context of every other class. Context cues also leave duplicate registers (2-3 per context cue), which fills
  the bank of registers.

**The transfer test (built this week).** Target A is trained after every context; target B only after HALF the
contexts of each class (K = 8: one context per class), and tested after the other half. Context cues' own answers carry
no class information. A control world gives B a different partition of the contexts into classes, one that mixes A's
classes, so nothing trained predicts B's held-out answers (a learner that carries A's classes over to B is pushed BELOW
chance there).

Results:
- A memory-per-context learner: B held out near chance (0.23-0.33), control the same (difference +0.04).
- The sibling-search organisms: by the preregistered line (0.40) no transfer either, BUT on every seed B held out is
  higher in the shared-class world than in the control (one arm +0.17, +0.13, +0.09, +0.05; another arm 0.40 and 0.42
  against 0.30 and 0.10, the 0.10 being below chance, the signature of carrying A's classes over). Unexplained.
- A first mechanism attempt, "awakening" (before each onset read, every register whose row matches the bells now
  strikes its own bells, so the owners of a context ring into that context's reading and contexts with the same owners
  should come to read alike): at full strength learning COLLAPSED (target A 0.33 instead of 0.99). The awakened bells
  swamped the reading the rows learn from.

## Constraints and what the program has learned
- **Physics first.** A mechanism should be oscillator dynamics, couplings and local plasticity, or a global broadcast
  scalar (reward, a phase or clock, a neuromodulator-like gain). Digital bookkeeping in the learner (counts, lists,
  tables, sorting) is scaffolding to be replaced, and a stage of the program only closes when its primary mechanisms
  are physics or broadcast.
- **Rhythms carry processes, not contents.** Giving each item its own frequency failed as an address (and biology
  agrees). Frequency bands do help as a second key dimension. Resonance works by shape (which oscillators move together,
  with what phase offsets), not by pitch.
- **Equilibrium propagation is exact only at equilibrium**; circulation and drive during writes break it.
- **Long memory must be memory of the INPUT**, and ringing below the noise cannot be revived; what must last must be
  written into couplings.
- **Earlier negatives**: a two-level filing tree on random cues found the cue's register less often than flat
  selection (nesting only helps when the cues share structure the groups can mirror); dense distributed learners
  anti-generalized on two-factor worlds; replay saturates and more of it hurts; merging duplicate memories into one
  turned specialists back into generalists.
- **The brain's answer as we understand it** (for you to accept or reject): extinction-like context-bound siblings
  (what we built) are the hippocampal half; sharing across cues is acquired equivalence (stimuli that lead to the same
  outcomes come to be treated as equivalent), task-state maps (orbitofrontal cortex), schemas, and integrative encoding
  (recalling an overlapping memory while learning a new one links them).

## The question
How should context SHARING arise in this organism, so that what one cue learns about which contexts belong together
carries over to every other cue, and learning costs about (contexts + cues) rather than (contexts x cues)? Think from
first principles: the physics of coupled oscillators, learning theory, and how brains might do it. We want insight and
well-reasoned leaps, not a summary of this brief.

Please give:
1. **Diagnosis.** Why per-register rows over the bank cannot share across cues as built, and the minimal missing
   ingredient. Is the missing thing a representation (a state layer, distributed codes), a dynamic (reinstatement,
   synchronization, clustering), a learning rule, or something else?
2. **Two or three mechanisms**, ranked. For each: its physical form in this substrate (which oscillators, couplings,
   plasticity or broadcast); why it gives transfer; what it predicts in the transfer test (B held out in the shared
   world AND in the control world, and why); how it could fail (the awakening collapse is a warning); and the cheapest
   decisive test.
3. **The puzzle.** What could make the sibling-search organisms already lean toward transfer (shared world above the
   control on every seed, one control seed below chance)? Name the mechanism you would trace first, and how.
4. **Scale.** What does the mechanism look like at hundreds of contexts and cues, and how does it relate to what makes
   transformers powerful (shared weights, attention as content-addressed binding of a query to stored keys)?
Be concrete and honest about uncertainty. If you think the whole framing is wrong, say so and say why.
