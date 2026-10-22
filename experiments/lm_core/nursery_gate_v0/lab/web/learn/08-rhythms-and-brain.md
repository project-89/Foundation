# Rhythms and the brain

Michael asked what biology teaches "if we take as a first principle that the brain and its cognition and memory is an oscillatory phenomena ultimately" (v15/OSCILLATORY_BIOLOGY.md). The note that answers is written against the program's own record, and it labels every claim: **[established]** for textbook-level and replicated; **[supported]** for strong experimental support with open questions; **[debated]** for active controversy; **[mapping]** for the program's own translation, which is not a biological claim. A few claims carry combined or weaker labels, such as **[established as theory]** or **[speculative]**. This chapter keeps every label as the note gives it. Where an organism result appears, it is the program's measurement, not biology's.

## A minimal brain model

The premise has a respectable lineage. A population of excitatory and inhibitory neurons near the onset of oscillation reduces to the Stuart–Landau normal form, the organism's unit **[established]**, and phase oscillators can store patterns in their couplings and recall them by synchronizing **[established as theory]**. So the note reads the organism as a minimal brain model, and the whole table is **[mapping]**:

| organism | brain |
|---|---|
| Stuart–Landau unit (amplitude, phase) | a local E–I population near the onset of oscillation (an assembly's rhythm) |
| register (2 units in a module) | an engram cell ensemble |
| couplings C (the K field), written by the EP coherence rule | synapses, written by Hebbian/STDP rules gated by a third factor |
| inhibition between modules (λ) | lateral inhibition by interneurons (PV basket cells) |
| site parameter μ, the excitability quench | intrinsic excitability (CREB, cholinergic tone) |
| clamp on P, nudge on L | sensory drive, teaching or error signal |
| temperature T | intrinsic noise |

The note's summary of the piano picture: long-term memory lives in the couplings and is latent until a cue plays it **[established]**, and "rhythms decide when the strings are tuned, which strings, and when they are merely played."

## Lessons that held up in the organism

- **Hard competition isolates (Lesson 2).** PV basket cells pace gamma, and in each cycle only the most excited cells fire before inhibition returns **[supported]**; cells that do not fire send nothing downstream **[established]**. The organism's units are smooth, so its losers leak. Derived stronger inhibition, λ∗ = 4, brought the leak down to the software gate's level **[mapping]** (v15/DESIGN.md 11.20; chapter 04).
- **Encode on one phase, recall on the other (Lesson 3).** Theta alternates a regime where new input is strong and synapses potentiate with one where recurrent recall dominates **[supported]**. Acetylcholine sets the mode: high ACh suppresses recurrent recall and favours encoding **[supported]**. The organism's encoding mode turns the mouth-to-memory couplings to zero while the cue picks a register, then recalls with them on **[mapping]**. It helped new memories (the second set learned at 0.85 against 0.77, revisions 8 of 8) but did not reduce duplicates (DESIGN 11.28).
- **An error on a strong match updates, on a weak match it starts anew (Lesson 11).** Extinction writes a new memory instead of erasing the old one **[established]**, and a retrieved memory is updated in place (reconsolidation) only when retrieval carries a prediction error **[supported]**. The organism's match tracking, and later its evidence gate, are this rule **[mapping]**. Match tracking alone raised old-memory retention from 0.49 to 0.76 (DESIGN 11.23).
- **Consolidated memories raise their own bar (Lesson 12).** In BCM theory the threshold for modifying a synapse slides up with its history **[established as theory; supported]**. The organism's maturity vigilance accepts only cues typical of a mature register's own **[mapping]**, and it kept old memories on every seed set tested (DESIGN 11.24).

## Lessons that did not transfer, and why

- **Allocation to excitable neurons (Lesson 1).** Memories are preferentially stored in neurons that are more excitable at the moment of learning (CREB; young dentate granule cells) **[supported]**. An excitability bonus on spare registers moved novel cues to them only 1.0–1.3% of the time. The organism's competition is decided by drive differences far larger than any offset its quiet state tolerates: biology's bias works on neurons near threshold, and under the clamp these units sit far above it (DESIGN 11.25).
- **Plasticity locked to theta (Lesson 4).** The sign of synaptic change is locked to the phase of theta **[supported]**, and oscillating-nudge EP is exact in theory **[established as theory]**. On the organism it failed: the mouth follows the nudge in about 680 steps, so 200-step half-cycles averaged the teaching signal away. The corrected lesson: a rhythm that gates learning must be slow against the dynamics it gates (DESIGN 11.21; chapter 05).

## Lessons still ahead

- **Working memory is active (Lesson 5).** The brain refreshes items in nested theta and gamma cycles, holds them in short-term synaptic facilitation, or sustains attractors with NMDA-dependent excitation **[supported; their relative roles debated]**. The organism's passive ringing is bounded, by a thermal floor near the Hopf point and a 1/t information ceiling for Hermitian linear media (DESIGN 11.17). So its working memory will have to be active: refresh, fast weights, or a cooperative excitation that deepens only the engaged state, "the NMDA trick, in our primitive set" **[mapping]**.
- **Global broadcasts are biology (Lesson 6).** Diffuse neuromodulators (acetylcholine, dopamine, noradrenaline, serotonin) gate plasticity and set modes **[established]**, and learning rules are three-factor **[supported]**. The classification that follows is **[mapping]**: a global scalar that gates or sets a mode is legitimate, and an item-specific decision made outside the physics is not. By that test the scaffold's supervised target is the least biological piece, and the W1 learner's reward-gated symmetric contrast is the biological one, as NullBroadcast.lean formalizes.
- **Criticality buys sensitivity, not storage (Lesson 8).** Cortex shows signatures of near-critical operation, with proposed benefits in dynamic range and transmission **[debated]**. The organism agrees: near-criticality gave long memory of its own state and no memory of past inputs (DESIGN 11.17).
- **Similar memories need sparseness and context (Lesson 9).** The dentate gyrus separates by expansion, sparse activity and young neurons, and episodes are bound to a slowly drifting context **[supported]**. Separation cannot create a difference the cue does not carry, which is why the canon's separation stage failed; using the substrate's own slow drift as context is **[speculative]**.
- **Consolidation is nested and selective (Lesson 10).** Sleep replay nests ripples in spindles in slow oscillations and supports memory transfer **[supported]**; tagging and downscaling are **[supported / debated]**. The canon's replay saturated, so tagged replay waits until filing works.
- **Reafference.** The brain cancels the expected sensory consequence of its own commands, so only news reaches perception **[established]**. The self-moving organism's cancelled beat is built on it (DESIGN 11.42–11.43; chapter 09).

## Where the analogy breaks

The note is explicit about its limits (§4):

- **Spikes against amplitudes.** Many biological solutions rely on all-or-none spikes. A threshold built into smooth units may cost EP's legality unless it is written as an energy term.
- **Symmetric against directed connections.** EP needs Hermitian couplings, while biology's sequences lean on asymmetric connections and timing.
- **Sparse against dense.** An engram has thousands of neurons at a few percent activity; the organism has 16 registers of 2 units. Capacity arguments do not transfer.
- **Timescales.** Every rhythm has to be derived in the organism's own units, not copied in hertz.

The biology is "a source of hypotheses with a good prior, not evidence about our organism." Each proposal still has to pass the organism's own controls (chapter 10).

## In the lab

The Experiments view holds the biology note in full, with its references, beside the DESIGN entries that tested each lesson. In the Observatory, the race phase of an encoding-mode organism (the FE arms, FEMSG among them) runs with the mouth-to-memory couplings at zero while the cue picks a register; the recall window then switches them back on. The Piano view is the note's central picture: registers as strings, tuned by learning, played by cues.
