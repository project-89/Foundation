# What biology teaches the living substrate, if memory is oscillatory

Michael (2026-10-20): "lets also do a consideration of what biology teaches us if we take as a first principle that the
brain and its cognition and memory is an oscillatory phenomena ultimately. I am sure if we approach this right we can find
solutions."

This note takes that premise seriously. It asks one practical question: **which of the brain's oscillatory solutions
map onto the problems our organism has actually hit?** It is written against the canon. The canon search of 2026-10-20
covered the nursery DESIGN files v09-v15, the driven-lattice branch, the living-mind paper and the parent repo. A
proposal that repeats a recorded failure is marked as such.

Evidence labels for the biology: **[established]** textbook-level and replicated; **[supported]** strong experimental
support with open questions; **[debated]** active controversy; **[mapping]** our translation, not a biological claim.

---

## 0. The premise, and why it fits our organism

The premise has a respectable lineage. Brain rhythms span four orders of magnitude, from slow oscillations below 1 Hz
to ripples near 200 Hz. They are nested into one another and conserved across mammals (Buzsáki & Draguhn 2004; Buzsáki
2006) **[established]**. A population of excitatory and inhibitory neurons near the onset of oscillation reduces to the
Stuart–Landau normal form, which is our unit (Wilson–Cowan populations at a Hopf bifurcation) **[established]**.
Oscillatory associative memory is old theory: phase oscillators store patterns in their couplings by a Hebbian rule on
phase differences and recall by synchronizing into the stored pattern (Hoppensteadt & Izhikevich 1997; Izhikevich 1999)
**[established as theory]**.

So our organism is a minimal brain model of exactly this type:

| organism | brain [mapping] |
|---|---|
| Stuart–Landau unit (amplitude, phase) | a local E–I population near the onset of oscillation (an assembly's rhythm) |
| register (2 units in a module) | an engram cell ensemble |
| couplings C (the K field), written by the EP coherence rule | synapses, written by Hebbian/STDP rules gated by a third factor |
| inhibition between modules (lam) | lateral inhibition by interneurons (PV basket cells) |
| site parameter mu, the excitability quench mu_extra | intrinsic excitability (CREB, cholinergic tone) |
| clamp on P, nudge on L | sensory drive, teaching/error signal |
| temperature T | intrinsic noise |

**Your piano picture is the biological one.** Long-term memory lives in the couplings (the tuning) and is latent until
a cue plays it (Hebb 1949; engram reactivation, Josselyn & Frankland 2018) **[established]**. What biology adds to that
picture is the subject of this note: **rhythms decide when the strings are tuned, which strings, and when they are
merely played.**

## 1. Our problems, stated plainly

From DESIGN 11 (2026-10-20) and d237:

1. **Picking the string (routing / allocation).** The physics' own pick wanders at birth. The W1 addressing (resonance
   plus vigilance plus CRM keys) needs a novelty threshold that does not exist cleanly. A young key matches its own cue
   at a median of 0.49, so the canon's 0.5 files duplicates, and 0.40 lets 7% of other cues in (calibrate_vigilance).
2. **Protecting the other strings (isolation / leak).** When nothing disconnects the other registers, they keep
   sounding into every read and write. Leak is 0.27-0.48 with a quench and 0.7-1.7 with competition alone, against
   0.10-0.15 with the coupling gate. With CRM keys, inhibition at lam 4 brings competition alone down to the gate's
   level (0.56 -> 0.14, derive_filing_switch). The Euler step fails from lam 6, so the integrator caps the remedy.
3. **Similar memories overwrite** (11.4, 11.11; the v0.13 limit). The canon's separation stage failed in the organism
   ("DG-FAILS-INFO-ABSENT").
4. **Learning while living.** EP needs two nudged phases, and done as two sequential windows of one trajectory it is
   weak (11.11).
5. **The ringing (working memory).** Passive persistence is capped: there is a thermal floor at Hopf, and an
   information ceiling of 1/t for any Hermitian linear medium (TraceInformation, d236).
6. **Chaining** (R6 0/4 from one settle).
7. **The phase reference.** The canon's pacemaker problem.

---

## 2. Ten lessons

### Lesson 1 — Filing is a competition, biased by excitability

**Biology.** Which neurons store a new memory is not decided by an address table. It is decided by a competition.
Neurons that happen to be more excitable at the moment of learning (higher CREB, higher intrinsic excitability) are
preferentially recruited into the engram. Lateral inhibition then keeps the engram sparse by suppressing the rest (Han
et al. 2007; Yiu et al. 2014; Rashid et al. 2016; review Josselyn & Frankland 2018) **[supported]**. The bias lasts
hours, so two memories learned close in time share neurons, which links them (Cai et al. 2016) **[supported]**.
Adult-born dentate granule cells add a developmental version of the same bias. For a few weeks after birth they are
hyperexcitable and more plastic (lower LTP threshold), and they are preferentially recruited for new memories (Ge et
al. 2007; Schmidt-Hieber et al. 2004; Aimone, Deng & Gage 2011) **[supported]**.

**For us [mapping].** Our resonance winner is this competition. What we lack is the bias. In biology, novelty is
handled by excitable spare capacity: an unfamiliar input finds no strongly matching mature ensemble, and the young,
excitable ones win by default. That is a physical novelty test with no computed match score. In our organism it means
giving uncarved registers a small excitability offset delta_mu > 0 that fades as a register matures, replacing the
controller's vigilance computation. delta_mu can be derived from the measured drive distributions:
- A mature register's own-cue drive must beat a young register's birth-key drive plus delta_mu.
- A novel cue's best mature-register drive must lose to it.

The calibration data of d237 already contain the distributions needed. **Canon:** PhysAddrU3b (v15 7.13) recruits
"the free register with the most power" once the winner's power falls below a threshold. That is the same idea,
done with a threshold read by the controller. The excitability bias would make the threshold physical.

### Lesson 2 — Isolation needs hard competition and a threshold on the output

**Biology.** Fast perisomatic inhibition from PV basket cells paces gamma (30-80 Hz). Within each gamma cycle only the
cells whose excitation lies within a few percent of the maximum fire before the inhibition returns. This is an "E%-max"
winner-take-all, renewed every ~20 ms (de Almeida, Idiart & Lisman 2009) **[supported]**. Crucially, cells that do not
fire send nothing downstream. The spike threshold is a hard output nonlinearity, so subthreshold depolarization
contributes zero leak **[established]**. Alpha-band activity similarly gates task-irrelevant regions by pulsed inhibition
(Jensen & Mazaheri 2010) **[supported]**.

**For us [mapping].** Our units are smooth. A loser register sits at a small linear response, and every bit of it
reaches L through its output bonds: that is the leak. Biology's two answers translate into two derived steps:
- **Stronger, faster competition.** With the canon's CRM keys, raising lam from 1 to 4 takes the competition-only
  leak from 0.56 to 0.14, the coupling gate's level, with routing 0.89 -> 0.93 (derive_filing_switch). From lam 6 the
  Euler integration at dt 0.01 fails, so the integrator caps how strong inhibition can be. Gamma-like *pulsed*
  inhibition (lam modulated by a fast rhythm) is a way to get strong inhibition in brief windows without a stiff
  constant term. d238 tests lam 4 on the full suites.
- **An amplitude-gated output.** The drive a register sends to L should vanish when the register is quiet, as a spike
  threshold does. In a gradient system this can be a symmetric higher-order coupling, e.g. an energy term C_ij
  conj(w_i) w_j weighted by a saturating function of both amplitudes. That keeps EP legal. This is new to the canon.

### Lesson 3 — Rhythms separate *operations* in time: encode on one phase, recall on the other

**Biology.** In hippocampus, the theta rhythm (4-10 Hz) alternates two regimes **[supported]**:
- In one half-cycle entorhinal input (the new information) is strong, recurrent CA3 input is weak, and synapses
  potentiate.
- In the other half recurrent recall dominates, and potentiation is weak or reversed.

Stimulation timed to the theta peak induces LTP; at the trough it induces LTD or depotentiation (Pavlides et al. 1988;
Huerta & Lisman 1993, 1995; Hölscher, Anwyl & Rowan 1997). Hasselmo, Bodelón & Wyble (2002) showed this separation
lets a network learn new associations without its old recall corrupting the write. Acetylcholine sets the overall mode:
high ACh means encoding (recurrent synapses presynaptically suppressed, afferents and plasticity enhanced); low ACh, as
in slow-wave sleep, means consolidation and replay (Hasselmo 1999, 2006) **[supported]**.

**For us [mapping].** This is the biological form of three things our scaffold does in software:
- The learn/read switch.
- Part of isolation: during encoding, old recall paths are suppressed, so they cannot corrupt the write.
- The two phases of EP.

A slow global rhythm that modulates the cue drive and plasticity in one half-cycle, and recurrent and output gain in the
other, is a broadcast in the substrate vision's sense. That makes it admissible, unlike a register-specific software
gate. **Canon:** "theta-phase separation of encoding and retrieval as a built mechanism" was searched for and is absent.
v14's "encoding-mode keys (Hasselmo analogy)" cut keys from a second settle and recorded no measured effect; that was a
different thing.

### Lesson 4 — Learning in a living system rides on a rhythm (lock-in learning)

**Biology + theory.** The same theta-phase plasticity above means the sign of synaptic change is locked to the phase of
an ongoing oscillation **[supported]**. On the machine-learning side, Laborieux & Zenke (2022) showed that
equilibrium propagation computes exact gradients when the teaching signal *oscillates* and the weight update is the
phase-locked (first Fourier) component of the correlation, "holomorphic EP" **[established as theory]**. That is a
lock-in amplifier.

**For us [mapping], and the most concrete proposal here.** 11.11 found sequential EP on the living substrate weak: one
+nu window, then one -nu window, 800 steps apart. Any slow drift between the two windows enters the contrast as bias,
because the collective phase frame drifts (11.1). A theta-cycled EP fixes that:
- The nudge on L alternates sign every half-cycle of a slow rhythm.
- Pair moments are accumulated with the sign of the current phase.
- Drift cancels to first order, as in a chopper-stabilized amplifier.

This is physically honest: no cloned states, no shared noise. It is derivable: a half-cycle must exceed L's relaxation
time (~1/mu_L = 1 time unit), and the number of cycles is set by the noise in the contrast. It is testable on the
living substrate against sequential EP with the same total write time. It is also biologically the most direct
translation we have: **plasticity locked to the phase of a rhythm.**

**CORRECTION (d239, 2026-10-21): tested, and it failed for a reason this paragraph got wrong.** L does not follow the
nudge at 1/mu_L. L units are oscillators on their limit cycle, and the weak nudge turns their *phases* against the pull
of the engaged register. That relaxes in a median 680 steps (6.8 time units), not 100 (derive_lockin_bandwidth.py).
With 200-step half-cycles the lock-in caught 11% of the learning signal (sequential EP catches 52%), and memorize fell to
chance (0.33). The biological lesson stands, and it now has a number attached: **a rhythm that gates learning must be
slow against the dynamics it gates.** Theta (~125 ms) is several times longer than the membrane and synaptic
integration it modulates. In our body the equivalent would be half-cycles of ~2000+ steps, more time than the
current EP budget.

### Lesson 5 — Working memory is *active*: refresh, not ring

**Biology.** The brain does not hold a phone number by letting activity coast. Three mechanisms are recognized
**[supported; their relative roles debated]**:
- **Nested refresh.** Items are reactivated one per gamma subcycle within each theta cycle. A slow after-depolarization
  re-triggers each item on the next cycle, which gives a capacity of about 7±2 (Lisman & Idiart 1995; Lisman & Jensen
  2013).
- **Activity-silent storage.** The item is held in short-term synaptic facilitation and reactivated by brief bursts
  (Mongillo, Barak & Tsodyks 2008). Prefrontal recordings show working memory carried in brief gamma bursts, with beta
  bursts signalling control and clearing (Lundqvist et al. 2016).
- **Persistent attractor activity.** It is stabilized by slow, voltage-gated NMDA recurrent excitation. A
  coincidence-gated excitation acts only when the postsynaptic cell is already active (Wang 1999, 2001).

**For us [mapping].** Our results agree with biology's choice. Passive ringing is bounded:
- Thermal floor at Hopf (d236 P1).
- 1/t information ceiling for Hermitian linear media (TraceInformation).
- A critical medium remembers itself, not its inputs (d236 P3).

The three biological routes all sit outside the ceiling's assumptions, because they are nonlinear, driven or plastic:
- **Refresh.** A slow pacemaker re-kicks registers tagged by recent activity. The tag can be a short-lived excitability
  increase, the ADP analogue.
- **Fast weights.** A fast, decaying component of the K field, the activity-silent trace. This is the canon's K_fast,
  so far only an analogy.
- **Cooperative excitation for latching.** The coincidence-gated form is the one that works:
  - Linear excitation inside a register is just a shift toward Hopf (derive_filing_switch, part 1). It brings back the
    hair trigger.
  - Excitation that scales with the partner's amplitude (energy -J_c |w1|^2 |w2|^2) leaves the quiet state untouched
    and deepens only the engaged one: +0.48 to +5.7 on the engaged unit's site parameter for J_c 0.25-1.
  - This is the NMDA trick, in our primitive set: the inhibition term with the opposite sign, inside a module.

**Canon:** a theta-gamma ordinal-slot idea is listed as an "untested hypothesis" (ROUTING_IDEATION_SWARM). The July
multiband test (frequency addressing across bands) was negative, but that test was not refresh.

### Lesson 6 — Global scalar broadcasts are biology, not cheating

**Biology.** A small set of diffuse neuromodulatory signals gates plasticity and sets modes across whole regions
**[established]**:
- acetylcholine: encode vs consolidate;
- dopamine: reward prediction error, novelty;
- noradrenaline: arousal, surprise;
- serotonin.

Learning rules in the brain are "three-factor": a local Hebbian eligibility multiplied by a global signal (Gerstner et
al. 2018; behavioural-timescale plasticity, Bittner et al. 2017) **[supported]**.

**For us [mapping] — a classification rule.** The substrate vision sorts mechanisms into substrate, broadcast and
scaffold. Biology says a *global scalar* that gates or sets a mode is legitimate: reward, learn/read mode, novelty, a
pacemaker rhythm. What biology does *not* have is an item-specific decision made outside the physics: a lookup table
choosing the register, a gate disconnecting particular registers, a controller choosing which register to quench.
Those are exactly the pieces d237 is replacing. Seen this way, the scaffold's supervised target is the least
biological piece. The canon's W1 reward-gated symmetric contrast is the biological one, as NullBroadcast.lean
formalizes.

### Lesson 7 — Rhythms carry *processes*, not *contents*

**Biology.** Frequency bands separate *directions and operations*: feedforward signals in gamma, feedback in alpha/beta
(Bastos et al. 2015), encoding vs retrieval in theta phase. Communication between areas is gated by coherence (Fries
2005, 2015) **[supported; debated in detail]**. Item identity is carried by *which cells are active and when*: spatial
patterns and phase within a cycle, as in phase precession (O'Keefe & Recce 1993). It is not carried by giving each
item its own frequency **[supported]**. Single neurons do resonate (Hutcheon & Yarom 2000), but frequency preference
is a filter for *rhythms*, not an address book.

**For us [mapping].** This explains a recorded negative. Resonance routing by frequency keys failed in July
(RESONANCE-FAILS; multiband negative), and detuning also breaks EP's justification in the living substrate (11.7).
Biology suggests not retrying frequency *addressing* for items. Use rhythms to separate *operations* (Lessons 3-5),
and keep contents in spatial patterns of phase and amplitude, and in the couplings.

### Lesson 8 — Criticality buys sensitivity, not storage

**Biology.** Cortex shows signatures of operating near a critical point: neuronal avalanches (Beggs & Plenz 2003). The
proposed benefits are dynamic range and information *transmission* (Shew & Plenz 2013) **[debated]**. Memory itself is
attributed to plasticity and attractors, not to critical slowing.

**For us.** This matches d236 exactly: near-criticality gave long *own-state* memory and better holding of the
*present* input, but no memory of past inputs (horizon, not capacity). Criticality is worth keeping as an operating
regime for responsiveness. It is not a memory mechanism.

### Lesson 9 — Similar memories are separated by sparseness *and context*

**Biology.** The dentate gyrus separates similar inputs by expansion (several times more granule cells than entorhinal
inputs), very sparse activity (a few percent active) under strong inhibition, and the young-neuron bias of Lesson 1
(Sahay et al. 2011; Nakashiba et al. 2012) **[supported]**. Separation also uses *context*. Episodic memories bind the
item to a slowly drifting temporal and spatial context, so two similar items learned at different times get different
context tags (temporal context model: Howard & Kahana 2002) **[supported]**.

**For us [mapping].**
- **What already failed in the canon.** The DG stage in the organism failed for a principled reason
  ("DG-FAILS-INFO-ABSENT"): separation cannot create a difference the cue does not carry. Biology agrees, and that is
  why it adds context.
- **Context for us** could be the substrate's own slow drift. d236's critical medium had long-lived slow modes that do
  not remember inputs but do drift. That is a clock. Binding a memory to the current slow state would give near-copies
  learned at different times different addresses. **[speculative]**
- **A canon-ready fix: ART's match tracking.** On a failed read in an accepted register, raise vigilance just above
  the current match and search again, so the similar-but-different cue gets its own register instead of overwriting
  (Carpenter, Grossberg & Reynolds 1991). Our W1 addressing is adaptive resonance theory in all but name (Grossberg
  2013), resonance plus vigilance plus reset, and match tracking is ART's own answer to this failure. The canon's V2
  "split on failure" was a cousin; it failed for recycling reasons (11.4), not for the idea.

### Lesson 10 — Consolidation is nested and selective; indexing does most of the work

**Biology.** During sleep, hippocampal sharp-wave ripples replay recent experience (Wilson & McNaughton 1994). They
nest inside thalamocortical spindles, which nest inside cortical slow oscillations. The triple nesting predicts and
causally supports memory transfer (Staresina et al. 2015; Latchoumane et al. 2017; ripple disruption impairs memory,
Girardeau et al. 2009) **[supported]**. Synapses that mattered are tagged for capture (Frey & Morris 1997); global
downscaling restores headroom (Tononi & Cirelli 2014) **[supported / debated]**. Complementary learning systems: a fast,
sparse hippocampal index plus a slow interleaved cortex (McClelland, McNaughton & O'Reilly 1995) **[established as
theory]**.

**For us.** The canon has tested replay hard. It saturates, more of it hurts, and segregation rather than replay
carries retention (two_system; v09). Biology is consistent: the hippocampal *index* (separated, sparse) protects
memories, and replay is selective (tagged) and phase-nested, not bulk. If replay returns, it should be tagged
(registers whose recent writes were rewarded) and nested in a pacemaker rhythm. That also needs the phase reference
the canon is missing, the pacemaker problem. Low priority until filing works.

---

## 3. What to test, in order

All within the substrate's primitive set (oscillators, couplings, inhibition, excitability, global broadcasts), each with
a derivation before a run, matched controls and dev seeds 101-108:

1. **Hard isolation (d238): DONE, works.** Inhibition at lam* = 4, derived as the least lam that brings the
   competition-only leak to the coupling gate's level under the integrator's stiffness cap, with the canon's CRM keys.
   Leak 0.12 on the full suites; memorize 0.91-0.98. Small birth keys were tried in the derivation and route badly at
   depth 1. The amplitude-gated output (Lesson 2) is not needed for filing single memories.
2. **Theta-cycled EP on the living substrate** (Lesson 4): DONE, fails at this budget (section 5). The living arm's
   weakness was read carry-over instead.
2b. **Match tracking for retention** (Lesson 11; d241): DONE, halves the forgetting but does not pass. Added after
   d240 found that forgetting is collision.
2c. **Maturity vigilance** (Lesson 12; d243): DONE, protects old memories on every seed. Allocation of new ones is the
   remaining gap.
3. (revised) **Excitability-biased allocation** (Lesson 1): DONE, no effect within the stable range (section 5).
   **Encoding-mode feedback suppression** (Lesson 3) is the next allocation test.
3. **Excitability-biased allocation** (Lesson 1): a young-register delta_mu derived from drive distributions, replacing
   the computed vigilance match. This is the physical novelty test our calibration says we need: a young key's own-cue
   match overlaps other cues' matches.
4. **Match tracking for similar cues** (Lesson 9): the ART repair of the overwrite limit, on the similar suite.
5. **Theta-phase encode/recall separation** (Lesson 3): the broadcast form of the learn/read switch and of isolation
   during writes.
6. **Active working memory** (Lesson 5): pacemaker refresh of tagged registers, cooperative (NMDA-like) excitation for
   holding. This is the route to the "overtone" the d231-d236 series could not get by passive ringing.

## 4. Where the analogy breaks (so we do not over-import)

- **Spikes vs amplitudes.** Many biological solutions (the E%-max WTA, zero leak below threshold) rely on all-or-none
  spikes. Our units are continuous, so a threshold must be built (Lesson 2), and it may cost EP legality unless it is
  written as an energy term.
- **Symmetric vs directed connections.** EP requires a gradient system, hence Hermitian couplings. Biology's sequence
  learning and chaining lean on asymmetric connections and timing-dependent plasticity. A rhythm can make symmetric
  couplings act directionally in time (phase lags, travelling waves), but that is unproven here. Chaining (R6) may need
  the non-equilibrium learning the canon has only scoped (11.15).
- **Sparse vs dense.** Biology uses thousands of neurons per engram at a few percent activity. We use 16 registers of 2
  units. Capacity arguments do not transfer.
- **Timescales.** Biology's encode/recall split is ~100 ms against plasticity over seconds to hours. Our dt, relaxation
  times and write windows set different ratios, so every rhythm has to be derived in our units, not copied in Hz.
- **Status.** The biology above is the mainstream reading, with debated items marked. It is a source of *hypotheses
  with a good prior*, not evidence about our organism. Each proposal still has to pass our own controls.

## 5. What the first night of tests taught (2026-10-21; DESIGN 11.19-11.23)

Four runs on dev seeds 101-108, each with predictions committed before it ran.

**Hard isolation works (Lesson 2, d238).** With inhibition at the derived lam* = 4, competition alone keeps the other
strings quiet as well as the scaffold's software gate (leak 0.12 vs 0.07-0.15). The physics then files a single memory
on its own: 0.91-0.98 on 6 cues, 0.78-0.83 on 12. Biology's gamma-style hard competition carries over directly.

**Learning locked to a fast rhythm fails here (Lesson 4, d239), for a measurable reason.** The output units take ~680
steps to follow the teaching signal, so a 200-step half-cycle averages it away (11% of the signal reaches the
couplings). The lesson is biology's own, with a number attached: a gating rhythm must be slow compared with what it
gates.

**Continuous life costs only a timing detail (d239).** On the living substrate, reading a cue only after it has held for
a while removes the carry-over from the previous cue: memorize 0.70 -> 0.86. The same fix lets the living organism keep
its old memories through a second set on 5 of 8 seeds (old memory kept 0.91), the first time a living-substrate arm has
done so on most seeds. Brains do the same: retrieval waits for the network to settle into the new input; a stale
assembly is not read.

**Forgetting here is overwriting, not fading (d240).** When the physics chooses the slots, a quarter of the second set's
cues get filed into the first set's slots, and the correction rule erases the old answer. Restore those slots' couplings
and the first memory returns in full. So the piano holds its tune; what we lacked was a rule that keeps a new song off
strings that already carry one.

### Lesson 11 — An error on a weak match makes a new memory; an error on a strong match updates the old one

**Biology.** Extinction does not erase a conditioned memory. It writes a new, competing one, and the old memory
returns with time or a change of context (spontaneous recovery, renewal; Bouton 2004) **[established]**. The hippocampus
signals match against mismatch: a familiar configuration with a novel element drives it as novelty (Kumaran & Maguire
2007), and novelty gates new encoding through the dopamine loop (Lisman & Grace 2005) **[supported]**. A retrieved memory
becomes labile and is updated in place (reconsolidation; Nader, Schafe & LeDoux 2000) only when retrieval carries a
prediction error (Sevenster, Beckers & Kindt 2013) **[supported]**. Silent engrams persist after amnesia and can be
reactivated (Ryan et al. 2015) **[supported]**. Put together: **old traces are protected by default; an error with a
good match updates the trace, an error with a poor match makes a new trace.**

**For us [mapping] (d241, pre-registered).** This is ART's match tracking (Lesson 9), and the calibration already holds
the two numbers it needs. Once a key is mature (8 presentations), its own cue matches it at >= 0.55 95% of the time and
other cues reach 0.50 only 1% of the time. So a failed read is a *revision* when the match is >= 0.540 (correct in
place) and a *collision* when it is below (undo the key update, quench that register, search for another). The test is
whether the physics then keeps old memories (retain >= 5/8 on the competition-only living arm, against 1/8).

**Why this is the right repair and not a patch.** The scaffold's table arms collide too (0-4 times in 144), and each
collision costs them up to a fifth of the first set. The rule is not about physical addressing. It is about what an
error means.

**Result (d241).** Old-memory retention rose from 0.49 to 0.76 (and 0.28 -> 0.66, 0.12 -> 0.64 in the other arms),
with no cost to new learning. But it passed the full retention test on only 3 of 8 seeds. A write log showed why. Most
of the remaining damage arrives *without* an error: a new cue that happens to share the old memory's answer is written
into the old register as a success, and that slowly drags the register's key toward the new cue.

### Lesson 12 — Consolidated memories raise their own bar for change

**Biology.** The threshold for modifying a synapse is not fixed. In BCM theory it slides upward with the neuron's
history of activity (Bienenstock, Cooper & Munro 1982) **[established as theory; supported]**. Prior activity changes
how easily later plasticity is induced (metaplasticity; Abraham & Bear 1996) **[supported]**. Models in which synapses
move into progressively more stable internal states explain how memories can last while the system keeps learning
(Fusi, Drew & Abbott 2005; Benna & Fusi 2016) **[theory]**.

**For us [mapping] (d243, pre-registered).** Once a register is mature (8 presentations), it accepts only cues that
match its key strongly (0.540, or 0.583 in a stricter arm, both from the calibration), *whatever the outcome*. Weaker
matches look elsewhere. This closes the success path that match tracking left open. It does not close strong-match
collisions, which only better keys can prevent.

**Result (d243 + fresh-seed replication).** At the strict bar (a match typical of the register's own cue), the old
memory survives the new set on every seed tested, dev and fresh: kept 0.96 and 0.91, never below 0.79, against 0.37-0.49
without the rule. The full retention test passed 6/8 on dev seeds and 4/8 on fresh seeds (it needed 5). The failures
are now on the other side: the *new* memories are under-learned, because novel cues cannot find a free register in
time. Protection is solved in principle. Allocation is the next problem.

### What the allocation tests said about Lessons 1 and 3 (2026-10-21)

- **Lesson 1, excitable spare capacity: no effect at the doses the physics allows.** An excitability bonus on unused
  registers, up to the point where they would start oscillating on their own, moved novel cues to spare registers 1%
  of the time. In our body the competition is decided by drive differences far larger than any excitability offset.
  Biology's excitability bias works on neurons near threshold. Our units sit far above it under the cue clamp.
- **Lesson 3, encoding suppresses recall: confirmed in part.** Trained registers receive a constant drive from the
  output units through their learned output bonds, which spare registers lack. Turning that feedback down during
  routing (a single global signal, as acetylcholine does) made familiar cues route home almost perfectly (0.92 ->
  0.995), and sent novel cues to better-matching registers. Novel cues still mostly land in trained registers (91%), so
  something in the trained keys themselves favours them. Our candidate is that a trained register's two units respond
  in lockstep, which widens its response spread, and a winner-take-all picks extremes.
- **Where the spare capacity goes (d245-d246).** Letting the search try every register did not help. Neither did a bar
  that rises smoothly with each register's age. The spare registers are used up before the second set arrives: the
  first six memories take 9-11 of the 16 registers. The duplicates are not made by young memories refusing their own
  cue. They come from routing errors: a familiar cue's competition is won by the wrong register, that register
  correctly refuses it, and the next winner is a spare register, which takes the cue as if it were new. So the fix for
  allocation is better routing of *familiar* cues. Lesson 3's encoding mode does exactly that (0.92 -> 0.995 in the
  measurement), and it was the last test of the night (d247).
- **Encoding mode in the organism (d247).** Routing with recall feedback off, then recalling, helped the *new*
  memories. The second set was learned better (0.85 against 0.77), revisions passed 8/8, and the full retention test
  passed 5/8 on fresh seeds with the old memory kept at 0.94. But it did not reduce duplicates (more, not fewer). An
  organism that learns in encoding mode forms its keys differently, so the routing gain measured on a normally
  trained organism did not carry over.

**Where this leaves the biology question.** Three of the brain's oscillatory-era solutions held up in our substrate:
- hard competition for isolation (Lesson 2);
- consolidated memories raising their own bar (Lesson 12), which protects old memories on every seed set;
- separating input-driven routing from recall (Lesson 3), which helps new learning.

Two did not transfer at our scale:
- fast rhythmic plasticity (Lesson 4), too fast for our units;
- excitability-biased allocation (Lesson 1), because our units are driven far above threshold.

The remaining gap is capacity: 16 registers against duplicates. Biology closes it with sheer numbers and with
consolidation that merges traces, which is the next thing to build.

### Lesson 13 — Novelty decides between a new trace and an old one, and the decision is only as sharp as familiarity (2026-10-21, d248)

**Biology.**
- The hippocampus compares input with what it predicts, and a mismatch (novelty) drives the entry of new information
  into memory (Lisman & Grace 2005; Kumaran & Maguire 2007) **[supported]**.
- ART searches its committed categories before it commits a new one (Grossberg 2013) **[theory]**.
- Familiarity is a graded signal, so the gate inherits its errors.

**For us [mapping] (d248, pre-registered).** Filing runs in two levels. A cue that some used register would accept is
familiar: it searches only the used registers, and it can never take a spare. A new cue searches only the spares and is
filed at once. Familiarity is a threshold on the current a register's units receive (FamiliarityGate.lean).

**Result.**
- New cues were filed at once while spares lasted: failed searches fell from a third of novel presentations to none.
- Duplicates rose (10.1 registers for 6 cues, against 8.9), because every own presentation that falls below its
  register's bar now goes straight to a spare.
- All 16 registers were used in every run, and the full test passed 3/8 (4/8 on fresh seeds).
- With encoding mode added it passed 6/8 and 5/8, no better than encoding mode alone.
- The lesson is in the second half of the title. A novelty gate needs a familiarity signal that separates a cue's own
  matches from other cues' matches. With 2 units per register and 16 cue sites, ours overlap, so any single bar either
  admits strangers or turns away some of a cue's own presentations.
- Biology separates them with numbers: sparse codes over many cells make own and other matches far apart (Lesson 9).

**Nesting as an address (the NPD question).** A tree of register groups (pick a group, then a register in it) was
scored with ideal key-match scores. It found a cue's register less often than flat selection did: 0.84-0.94 against
0.96. The cues here are random, so a group shares no content. The July deep-substrate test found the same on the XY
lattice: routing did not improve with nesting depth. Nesting can only help addressing when the world's cues share
structure that the groups can mirror.

## References

Cited from the author's knowledge, not re-fetched tonight. The works are standard, but check volume and page numbers before
any external use.

- Aimone JB, Deng W, Gage FH (2011). Resolving new memories: a critical look at the dentate gyrus, adult neurogenesis,
  and pattern separation. *Neuron* 70:589.
- Bastos AM et al. (2015). Visual areas exert feedforward and feedback influences through distinct frequency channels.
  *Neuron* 85:390.
- Bouton ME (2004). Context and behavioral processes in extinction. *Learn Mem* 11:485.
- Abraham WC, Bear MF (1996). Metaplasticity: the plasticity of synaptic plasticity. *TINS* 19:126.
- Beggs JM, Plenz D (2003). Neuronal avalanches in neocortical circuits. *J Neurosci* 23:11167.
- Benna MK, Fusi S (2016). Computational principles of synaptic memory consolidation. *Nat Neurosci* 19:1697.
- Bienenstock EL, Cooper LN, Munro PW (1982). Theory for the development of neuron selectivity: orientation
  specificity and binocular interaction in visual cortex. *J Neurosci* 2:32.
- Bittner KC et al. (2017). Behavioral time scale synaptic plasticity underlies CA1 place fields. *Science* 357:1033.
- Buzsáki G (2006). *Rhythms of the Brain*. Oxford UP. Buzsáki G, Draguhn A (2004). Neuronal oscillations in cortical
  networks. *Science* 304:1926.
- Cai DJ et al. (2016). A shared neural ensemble links distinct contextual memories encoded close in time. *Nature*
  534:115.
- Carpenter GA, Grossberg S, Reynolds JH (1991). ARTMAP: supervised real-time learning and classification of
  nonstationary data by a self-organizing neural network. *Neural Networks* 4:565.
- de Almeida L, Idiart M, Lisman JE (2009). A second function of gamma frequency oscillations: an E%-max
  winner-take-all mechanism selects which cells fire. *J Neurosci* 29:7497.
- Frey U, Morris RGM (1997). Synaptic tagging and long-term potentiation. *Nature* 385:533.
- Fusi S, Drew PJ, Abbott LF (2005). Cascade models of synaptically stored memories. *Neuron* 45:599.
- Fries P (2005). A mechanism for cognitive dynamics: neuronal communication through neuronal coherence. *TICS* 9:474.
  Fries P (2015). Rhythms for cognition: communication through coherence. *Neuron* 88:220.
- Ge S et al. (2007). A critical period for enhanced synaptic plasticity in newly generated neurons of the adult brain.
  *Neuron* 54:559.
- Gerstner W et al. (2018). Eligibility traces and plasticity on behavioral time scales. *Front Neural Circuits* 12:53.
- Girardeau G et al. (2009). Selective suppression of hippocampal ripples impairs spatial memory. *Nat Neurosci* 12:1222.
- Grossberg S (2013). Adaptive Resonance Theory. *Neural Networks* 37:1.
- Han J-H et al. (2007). Neuronal competition and selection during memory formation. *Science* 316:457.
- Hasselmo ME (1999). Neuromodulation: acetylcholine and memory consolidation. *TICS* 3:351. Hasselmo ME (2006). The
  role of acetylcholine in learning and memory. *Curr Opin Neurobiol* 16:710.
- Hasselmo ME, Bodelón C, Wyble BP (2002). A proposed function for hippocampal theta rhythm: separate phases of
  encoding and retrieval enhance reversal of prior learning. *Neural Comput* 14:793.
- Hebb DO (1949). *The Organization of Behavior*. Wiley.
- Hölscher C, Anwyl R, Rowan MJ (1997). Stimulation on the positive phase of hippocampal theta rhythm induces LTP...
  *J Neurosci* 17:6470.
- Hoppensteadt FC, Izhikevich EM (1997). *Weakly Connected Neural Networks*. Springer. Izhikevich EM (1999). Weakly
  pulse-coupled oscillators, FM interactions, synchronization, and oscillatory associative memory. *IEEE TNN* 10:508.
- Howard MW, Kahana MJ (2002). A distributed representation of temporal context. *J Math Psychol* 46:269.
- Huerta PT, Lisman JE (1993). Heightened synaptic plasticity of hippocampal CA1 neurons during a cholinergically
  induced rhythmic state. *Nature* 364:723. (1995) Bidirectional synaptic plasticity induced by a single burst during
  cholinergic theta oscillation in CA1 in vitro. *Neuron* 15:1053.
- Hutcheon B, Yarom Y (2000). Resonance, oscillation and the intrinsic frequency preferences of neurons. *TINS* 23:216.
- Jensen O, Mazaheri A (2010). Shaping functional architecture by oscillatory alpha activity: gating by inhibition.
  *Front Hum Neurosci* 4:186.
- Josselyn SA, Frankland PW (2018). Memory allocation: mechanisms and function. *Annu Rev Neurosci* 41:389.
- Kumaran D, Maguire EA (2007). Match-mismatch processes underlie human hippocampal responses to associative novelty.
  *J Neurosci* 27:8517.
- Laborieux A, Zenke F (2022). Holomorphic equilibrium propagation computes exact gradients through finite size
  oscillations. *NeurIPS 2022*.
- Latchoumane C-FV et al. (2017). Thalamic spindles promote memory formation during sleep through triple phase-locking
  of cortical, thalamic, and hippocampal rhythms. *Neuron* 95:424.
- Lisman JE, Grace AA (2005). The hippocampal-VTA loop: controlling the entry of information into long-term memory.
  *Neuron* 46:703.
- Lisman JE, Idiart MAP (1995). Storage of 7 ± 2 short-term memories in oscillatory subcycles. *Science* 267:1512.
  Lisman JE, Jensen O (2013). The theta-gamma neural code. *Neuron* 77:1002.
- Lundqvist M et al. (2016). Gamma and beta bursts underlie working memory. *Neuron* 90:152.
- McClelland JL, McNaughton BL, O'Reilly RC (1995). Why there are complementary learning systems in the hippocampus and
  neocortex. *Psychol Rev* 102:419.
- Mongillo G, Barak O, Tsodyks M (2008). Synaptic theory of working memory. *Science* 319:1543.
- Nader K, Schafe GE, LeDoux JE (2000). Fear memories require protein synthesis in the amygdala for reconsolidation
  after retrieval. *Nature* 406:722.
- Nakashiba T et al. (2012). Young dentate granule cells mediate pattern separation, whereas old granule cells
  facilitate pattern completion. *Cell* 149:188.
- O'Keefe J, Recce ML (1993). Phase relationship between hippocampal place units and the EEG theta rhythm.
  *Hippocampus* 3:317.
- Pavlides C, Greenstein YJ, Grudman M, Winson J (1988). Long-term potentiation in the dentate gyrus is induced
  preferentially on the positive phase of theta-rhythm. *Brain Res* 439:383.
- Rashid AJ et al. (2016). Competition between engrams influences fear memory formation and recall. *Science* 353:383.
- Ryan TJ, Roy DS, Pignatelli M, Arons A, Tonegawa S (2015). Engram cells retain memory under retrograde amnesia.
  *Science* 348:1007.
- Sahay A et al. (2011). Increasing adult hippocampal neurogenesis is sufficient to improve pattern separation.
  *Nature* 472:466.
- Sevenster D, Beckers T, Kindt M (2013). Prediction error governs pharmacologically induced amnesia for learned fear.
  *Science* 339:830.
- Schmidt-Hieber C, Jonas P, Bischofberger J (2004). Enhanced synaptic plasticity in newly generated granule cells of
  the adult hippocampus. *Nature* 429:184.
- Shew WL, Plenz D (2013). The functional benefits of criticality in the cortex. *Neuroscientist* 19:88.
- Staresina BP et al. (2015). Hierarchical nesting of slow oscillations, spindles and ripples in the human hippocampus
  during sleep. *Nat Neurosci* 18:1679.
- Tononi G, Cirelli C (2014). Sleep and the price of plasticity. *Neuron* 81:12.
- Wang X-J (1999). Synaptic basis of cortical persistent activity: the importance of NMDA receptors to working memory.
  *J Neurosci* 19:9587. Wang X-J (2001). Synaptic reverberation underlying mnemonic persistent activity. *TINS* 24:455.
- Wilson MA, McNaughton BL (1994). Reactivation of hippocampal ensemble memories during sleep. *Science* 265:676.
- Yiu AP et al. (2014). Neurons are recruited to a memory trace based on relative neuronal excitability immediately
  before training. *Neuron* 83:722.
