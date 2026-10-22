**The missing principle: the organism has no self-generated motion in state space.** Look at the equation. Hermitian C, real amplitude coefficients, no intrinsic frequency term. That is a gradient flow on a scalar energy, and Langevin noise at T=0.05 just samples the Boltzmann distribution around its minima. The organism can relax to the nearest minimum of an energy the harness curates. It cannot do anything else. Every behaviour that requires the state to *move* after settling was therefore exported to software: exploration, revision, chaining, novelty, allocation. The harness is not scaffolding around the organism. It is the organism's cognition, and the physics is its lookup table.

The lead's intuition is right and the architecture contradicts it. "A memory is a mode across the whole network" describes a distributed attractor. Sixteen registers with inter-register inhibition is a localist slot table, and a slot table needs exactly the management the harness performs: familiar/new tests, merging, eviction, vigilance, protection gates. Those are not patches. They are the price of slots.

**What structurally follows from the current design**

- **R6 fails** because a gradient system stays where it settles. The "hop" is the harness supplying the one thing a gradient flow cannot: a second step. Also, showing the outcome on L is a category error. An outcome is a sensation. It belongs on P, as the next thing seen.
- **R5 fails** because reward enters the physics only as "depress," and the CUSUM gate exists because a slot that is rewritten is a slot lost. The gate forbids rewriting, so the harness makes a copy, and the two slots then fight at test with incumbency deciding. In a distributed memory there is no copy to make. The same pattern simply gets a new answer.
- **A24 and the R4 misses** follow from a hard ceiling of 16, plus eviction and vigilance deciding which cue is denied a slot.
- **G2 anti-generalizes** because per-cue filing can only answer with the nearest neighbour. G1 passes only because factor 1 dominates key overlap.
- **Result 7, incumbency cutting both ways**, is the tell. The ringing of P with the last key is the only mechanism in the system that carries information across time, and it is accidental. Erasing it removes the only trace of temporal dynamics you have.

**Concrete mechanism in this substrate**

Three changes, all physics, all local.

1. **Transient drive, not clamp.** Present the cue at strength near the internal coupling scale for a short window, then release. Everything after release is the organism's own trajectory.
2. **Slow adaptation on hidden units.** Add per-unit a_i with da_i/dt = (|w_i|² − a_i)/τ_a, τ_a around 5 to 10, and let the effective mu_i = −0.2 − β a_i. An engaged register fatigues and lets go. Your own mean field gives the threshold: β must cut the incumbent's effective drive by more than 1/1.33, about 25 percent, or the rival never takes over. Below that, nothing latches. That is a quantitative prediction, not a tuning knob.
3. **Eligibility-trace key writer.** The key writer uses P's running average with time constant spanning one inter-item interval, so a register's P-rows carry both what it saw and what came next. This is the Hopfield sequence trick done with Hermitian weights plus fatigue. After x releases, P rings with register X's key, which now leans toward o. X fatigues, O wins, L shows a(o). Chaining becomes latching dynamics through the organism's own trajectory.

For revision, delete the gate. Scale the EP nudge by the contrast magnitude itself, which is already the surprise, and let a failure raise the routed register's local temperature. Exploration emerges from L's own phase noise once the answer bond is weakened. Protection emerges from bond amplitude: a long-rewarded answer takes several failures to flip, a young one flips at once.

For growth, replace 16 registers of 2 with 32 units under global k-winners inhibition, k near 4. Sparse distributed codes give combinatorial capacity, graded interference instead of collisions, and automatic merging through overlap.

**First experiment**

Run R6 with the outcome o shown on P as the next item after x, with changes 1 to 3 and no hop. Record the full post-release trajectory of H and L.

Prediction: two distinct engagement plateaus after release. The first decodes to the register for x. The second decodes on L to a(o) with score at or above the hop's 0.61, on at least 6 of 8 seeds. Dwell time of the first plateau scales with τ_a.

Falsified if: the state never leaves the first plateau at any β below the point where R2 recognition collapses, or the second plateau decodes at chance (0.25) across seeds, or the eligibility trace drops R2 and R4 below 8/8 because keys contaminated by o lose x. Any of those means the latching route is not available in this substrate.

**The leap**

Pairwise complex coupling can only copy a phase with a constant offset. G2 is phase addition mod 4, and complex oscillators multiply natively: the phase of w_j w_k is θ_j + θ_k. Add a cubic energy term, −Re(K_ijk conj(w_i) w_j w_k), learned by EP as a contrast of triple correlations. That is holographic binding on the substrate's own currency. Chaining becomes unbinding, composition becomes multiplication, G2 becomes trivial, and a memory stops being a slot and becomes a product of phases across the whole plate, which is the lead's picture exactly. It is probably wrong: cubic energies are unbounded without the sextic term holding them, and 64 units may be too few to learn a tensor from noisy triples. If it is right, it replaces the harness, the registers, and the keys-plus-answers split in one move.
