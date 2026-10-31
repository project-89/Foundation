# Long-range memory in an oscillator organism: a brief for a first-principles review

## The project lead's first principle, and his picture
- First principle: "intelligence is a physical force which acts through oscillation."
- His picture of the substrate:
  - Memory should follow a power law: "the substrate has to basically continually ring."
  - Context is what is still ringing when the next cue arrives.
  - Each cue is learned in the presence of what still rings.
  - A sensation can awaken a sympathetic resonance, the way a smell awakens a memory.
- Tonight's goal:
  - far longer contexts: sequences where the deciding item lies D presentations back;
  - ideally power-law memory;
  - eventually millions of simulated oscillators on ordinary hardware.

## The organism (the physics as built)
- **Memory slots ("registers").**
  - Groups of bistable complex oscillators.
  - Each has a key (couplings from the senses) and an answer (couplings to the output).
  - In each presentation the slots race in a driven winner-take-all; the winner answers.
  - Long-term memory lives in couplings. Couplings are Hermitian (an energy-based system; answers are learned by equilibrium propagation).
- **The bank ("bells").**
  - Each slot owns 6 bells: complex damped oscillators with log-spaced decay rates 1, 1/3, 1/9, 1/27, 1/81 and 1/243 per presentation.
  - While a slot is lit (its power above a threshold), a one-way channel drives each of its bells toward the slot's current phase at a ceiling amplitude: a "strike". Nothing flows back from the bells to the slot.
  - Every bell has thermal (Langevin) noise.
  - 64 slots x 6 rates = 384 bells.
- **The reading ("context").**
  - At each cue's onset, a = w_r * (|z| - m), normalized to unit length over all 384 bells (divisive normalization).
  - |z| is each bell's amplitude, and m its slow running average (time constant 100 presentations).
  - w_r is a fixed per-rate read weight, the bell's loss channel: 1, 0.45, 0.17, 0.058, 0.020 and 0.0065 for the six rates (fast loud, slow soft).
- **The rows.**
  - Each slot m has a learned row W_m of 384 weights. Its own bells are zeroed.
  - match_m = W_m . a sets the slot's input gain for the presentation through a fold: above a bar the slot is lifted, below minus the bar it is dropped. So the bank decides which memories can win.
  - Rows learn by a delta rule with a fixed step of 0.5, from the onset reading: toward +1 on a reward, toward -1 on a failure.
  - A cue can hold several context-specific memories ("siblings"). A new sibling is recruited when the failures look like a new context.
- **The write gate (scaffold, tested tonight).**
  - Each slot keeps a successor estimate T[prev, m], learned at rate 0.2.
  - Its channel into the bank conducts 1 - T[prev, m], where prev is the last presentation's winner, so predictable items do not strike.
  - Its physical form would be expectation suppression: a learned coupling from the most recent strike to each slot's channel.

## The task (the lead's sequences)
- **Each trial:** a context cue (one of K = 8), then D - 1 filler cues, then a target cue (one of 2).
  - The fillers are the same items in the same order on every trial, each with its own rewarded action.
  - The target's rewarded action depends on the context D presentations back.
- **Learning and chance:** reward only; 4 actions, so chance is 0.25.
- **Nulls:** at the target, the bank state is replaced by another trial's (SHUFFLED) or by the mean (FROZEN). Both stay near 0.25 in every run.

## Results so far (exact simulation)
- **Accuracy by depth.** Targets, mean of 4 seeds:

  | depth | accuracy |
  |---|---|
  | 2 | 0.97 |
  | 4 | 0.93 |
  | 6 | 0.89 (with a recency window measured in the cue's own time) |
  | 8 | 0.52 |

- **Without the write gate**, the fillers' strikes crowd the reading: the deciding item's share of the reading's power is about 2% at depth 8.
- **With the learned write gate**, the fillers' channels close to about 0.07.
  - Depth 8, full training: 0.72, 0.89, 0.54, 0.62 over 4 seeds (mean 0.69).
  - It learns about 4x faster: a quarter of the training gives the same mean.
- **Depth 16 and 32:** nothing learns (0.22-0.29, chance), with or without the gate, with or without doubling the bells.
- **Trace at depth 16 with the gate** (one seed, a quarter of the training):
  - The fillers are silent: their channel is 0.06.
  - The context home's bells at the target's onset, against the other slots' mean (and their max):

    | rate | context home | others' mean | others' max |
    |---|---|---|---|
    | 1/9 | 1.6 | 0.32 | |
    | 1/27 | 3.2 | 0.6 | 3.2 |
    | 1/81 | 5.1 | 1.4 | 6.3 |
    | 1/243 | 8.1 | 3.0 | 10.2 |

    So earlier trials' contexts still ring in the slow bells about as loudly as the current one.
  - The reading's power by band: 70% in the fastest and 19% in the 1/3 band, which hold only noise since nothing struck them recently. Then 8% in 1/9, 3% in 1/27 and 0.5% in 1/81. The context home's own bells hold 3.5% of the total.
  - Decoding the context from the reading (nearest class mean, leave one out, 8 classes, chance 0.125):

    | input | decoding |
    |---|---|
    | the whole reading, as the rows get it | 0.44 |
    | the 1/9 band alone | 0.74 |
    | the 1/27 band alone | 0.79 |
    | the whole reading, entries below 3 band-spreads set to zero | 0.89 |

  - The target home's row matches the reading at only +0.10, rising to +0.28 over training. The best other slot's row matches it at +1.1.
- **Proven in the project's Lean canon:**
  - No energy-conserving linear medium beats a 1/t reach per unit of input power.
  - A noisy oscillator memory's reach is at most linear in the number of oscillators.
  - Copies of a log-spaced bank reach about N/log N, but only once crowding is removed.
  - A fixed-step delta row has a capped signal-to-noise ratio (about 3 s^2/sigma^2 at step 1/2) whatever the training.
  - Averaging rows (step 1/n) failed in practice, because the sibling search keeps moving their targets.
- **Constraints:**
  - Couplings Hermitian.
  - Mechanisms should be physical (the oscillator substrate) or a broadcast.
  - Software scaffold is allowed for a test, but a stage "closes" only when its mechanisms are physical.
- **The write gate also broke one memory-revision test** on 1 of 4 seeds.
  - The test: one cue's rule changes, then 10 consecutive trials of that cue.
  - Those trials show the new answer learned after three misses (0001111111 in all arms).
  - The frozen test afterwards answers the old rule (0.50, against 1.00 without the gate), and more practice does not mend it.
  - Excluding self-succession from the gate does not fix it (0.33).

## Questions (answer from first principles; be concrete)
1. What limits the depth? Is our diagnosis right and complete? It has three parts:
   - the thermal noise of idle bells dominates a normalized reading;
   - earlier contexts interfere in the slow bells;
   - fixed-step rows cannot learn a small share.
2. Which physical mechanisms would carry a context across 16, 64 or 1000 presentations and let the organism use it? Consider, among others:
   - reading only above-thermal energy;
   - normalization per band;
   - cascaded bells, each driven by another (lag-tuned "time cells", gamma or Laplace memory);
   - traveling waves in graded resonator chains;
   - resonant or phase-coherent reading;
   - inhibition between bells.

   Which is most principled? What would each predict for the trace numbers above?
3. How should the rows learn to read a sparse, depth-dependent signal across long gaps, physically?
4. How does this scale to millions of oscillators while staying power-law in time?
5. What is your best hypothesis for the gate's revision failure?
6. Is anything in our conclusions a likely false negative or false positive?

Give mechanisms as equations or update rules, with the measurement each predicts and the cheapest test.
