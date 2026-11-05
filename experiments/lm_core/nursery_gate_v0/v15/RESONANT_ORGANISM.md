# The resonant organism: the picture and the architecture

Michael, 2026-10-23. This is the organizing picture behind DESIGN 11.54 (sections 5b and 5d). It is recorded so it
is not lost. It is a picture to build toward and test, not a result.

## 1. The picture, in Michael's words

- "The power law memory I have always felt is crucial. The substrate has to basically continually ring."
- "All human senses are vibrational, and some like sound are experienced literally as vibration. I don't experience
  things in my self conscious perception as chemical or otherwise. I experience them as vibrational. And those
  vibrations awaken sympathetic things. A smell might awaken a memory. And that memory is experienced by me. Because
  I see my sense of self as a vibration. As resonance from the inside."
- "Power law memory solves our context issue because previous cues or memories or learnings influence the next ones.
  And likely through continuity would influence the learning itself because different cues are learned with the
  presence of different degrees of different power law influences."
- On consciousness: "self referential vibration, almost a loop that continuously triggering itself and retriggering
  itself, circulating constantly ... like phases wrapping around a torus, but with a slight chirality so they don't
  ever fully match up but keep circulating."
- On the substrate: "a constantly accumulating resonance space of interacting vibrations": vibrations that bounce
  around, interact, create overtones, and awaken old resonances.

## 2. The architecture it implies

| The picture | In the substrate | Status |
|---|---|---|
| Tuned strings: what was learned | The couplings (the K field). A carved register is a resonator tuned to one pattern; learning carves new ones, and they accumulate. | Built. 384 memories at 1,024 oscillators (11.52) |
| Continual ringing | Activity that never fully goes quiet, fading as a POWER LAW: a bank of slow units with log-spaced relaxation rates, so recent things ring strongly and old things faintly, never cut off. The fast units may be cleared between items; the slow bank is not. | To build (11.54 section 5b). Today the organism rings about 5 time units, exponentially |
| Sympathetic awakening | Recall: an input that matches a register's tuning makes it ring. Priming: an input that overlaps something still faintly ringing pushes it back over threshold. | Recall built. Priming exists as the incumbency of 11.35, which so far was treated as a fault |
| A smell awakens a memory | Reinstatement: a cue that was ringing when a memory was formed re-awakens it. | Follows from the next row |
| Learning shaped by what is ringing | The ringing present during a write is bound into the memory: keys over the item AND the context bank. The same cue learned in a different context is a different memory, and a reinstated context brings it back (encoding specificity, in psychology's terms). | To build: conjunctive keys (11.54 section 5b) |
| Context | What is still ringing biases which resonator the next input awakens. | To build (5b) |
| Thought as movement | An awakened memory's ringing becomes the next drive: the routed beat. One input unfolds into a sequence. | One hop built (11.50); multi-hop is 11.54 section 5a |
| The self: a loop that keeps retriggering itself | One-way re-entry gives the chirality. The fast loop through memories and the slow drift of the context bank are the torus's two angles. At incommensurate rates the path never closes and never stops. | 11.54 section 5d |

## 3. What the canon already gives, and its cautions

**Power-law memory.**
- docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md: power-law autocorrelation at the lattice's QLRO edge.
- docs/TMEM_CAPACITY_2026-07-05.md:
  - an exponential memory has a bounded horizon, while a power law's horizon grows without bound;
  - a power law is a superposition of exponentials over a scale-free spectrum of relaxation times, and a leaky
    integrator bank realizes it.
- Lean: PowerLawMemoryHorizon.lean, MemoryKernel.lean (gapped_cannot_dominate_powerLaw), SpatialTemporalMemoryBridge.lean.

**Never settling.**
- NonreciprocalFlow.lean: a directed coupling has no scalar potential, so the flow need not settle.
- BoundedNonsettling.lean: a bounded current that never settles.
- CycleWinding.lean: phases wrapping a ring with a set twist.

**Cautions.**
- **Long memory must be memory OF THE INPUT.** In d236 a critical medium remembered its own state for a long time
  but not what it was shown, and each input overwrote the last. The bank's read-in must add each input, not reset
  the bank.
- **Ringing below the noise cannot be revived.** Information about one input fades at least as 1/t
  (TraceInformation.lean). Whatever must last longer must be written into the tuning (the couplings).
- **A power law buys reach back in time, not unlimited content.** Reconstruction is bounded by the number of units
  (TMEM_CAPACITY section 3.3).
- **Sympathy is by shape, not pitch.** It is which oscillators move together and with what phase offsets.
  OSCILLATORY_BIOLOGY Lesson 7: use rhythms for operations, not contents.
- **EP learning is exact at equilibrium; circulation is not.** Learn in the rhythm's settled phases, circulate
  between them (11.54 section 4), until a learning rule for directed flow is derived.

## 4. The tests, in the order they become possible

1. **Priming curve.** Show A, wait, then give a weak cue overlapping A; measure how much faster A's memory re-lights.
   Today's organism: an exponential fade, about 5 time units. With the bank: a power law.
2. **Learning in context.**
   1. Learn a cue while context X rings; test with X ringing, with Y, and with none.
   2. Reinstate X alone and see what it awakens.
   3. Check that generalization survives: the cue alone should still mostly work.
3. **Sequences.** A->B->C->D, Z->A->B->Y and X->B->C->E: predict the next item from history. An order-1 learner must
   fail the ambiguous continuations. A frozen or shuffled bank is the null.
4. **Self-sequence.** Give A alone; does A->B->C->D play out by itself?
5. **Circulation.**
   - A cycle current through memory transitions above a dose-matched noise null. Detailed balance makes many
     transitions with zero current, so counting transitions is not evidence.
   - Bounded and never settling.
   - Not exactly repeating.
   - Carrying content: which memories are visited depends on what was learned and seen.

## 5. The roadmap (Michael, 2026-11-05)

1. **Close stage 2 with deep context understood.** Far context and how the organism learns it, with each mechanism's
   exact behaviour modelled in Lean. Now: per-band slow averages and phase bells in the organism (DESIGN 11.197 (c),
   11.198 (b)); the 64-back fresh-seed claim in the vocabulary world; the Lean of what went wrong and what works
   (BoundedPhaseBank, RecurrenceSilence, and more as findings land).
2. **Continuous operation.** A substrate that keeps ringing: a pacemaker rhythm in place of the episode clock (the two
   learning windows are the known obstacle, d239), and the self-loop a persistent limit cycle (test 5 above). The
   society level needs this too: only an organism with a rhythm of its own reduces to one oscillator.
3. **Paper and open release.** Write up the organism and its Lean, and release the code, the proofs and the record
   openly, in Benjamin Franklin's spirit: no patents. The license is chosen before release (DESIGN 11.199).
4. **Speed.** First in the current code: stop each window once its outcome is settled, and fast float32 noise, each
   validated against exact runs. Then a Rust kernel ported bit-faithfully (the twin suite and identical-noise checks
   as the oracle), then a larger stable step, then many organisms batched on the GPU.
5. **Scaling and the society level.** Many modest organisms rather than one huge one: selection gets less reliable
   with more competitors, and flat banks pay at least depth squared (hierarchy: ChunkReach). Organisms couple two ways:
   content (one organism's mouth drives another's senses) and coordination (a shared phase field). An organism with a
   rhythm reduces, under weak coupling, to one phase oscillator with a natural frequency and a phase response curve
   (phase reduction), and near its onset to one Stuart-Landau oscillator, the law its own units follow, so the
   hierarchy is self-similar; a population of them is the Foundation's Kuramoto lattice (R0Monotone;
   StuartLandauReciprocalCLR's projection onto phases). The reduction keeps timing, not content: content travels by
   the mouth, or by a few collective modes per organism. First tests: two of today's organisms, one telling the other
   the context (no new physics); then an organism's phase response curve; then a society model in a standalone probe;
   and the Lean of the reduction.
