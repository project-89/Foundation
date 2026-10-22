## The Missing Principle Is Recurrence

**1. What's missing: closed-loop dynamics.**

The organism's information flow is P → H → L, full stop. It is a feedforward reflex arc. Everything that makes cognition possible — revision, chaining, composition — requires the trajectory to loop back on itself: P → H → L → P → H → L → …, with each pass transforming the representation. The substrate supports this trivially (Hermitian C[L,P] couplings are legal), but none exist. The harness fills the gap with software (the "hop," the routing logic, the CUSUM gate), which is why the harness keeps growing while the organism stays inert.

The second half of the missing principle: **soft competition**. At λ=4 the hidden layer is a hard winner-take-all — one register on, fifteen off. This forces every memory into a single slot and makes composition impossible by construction. Relax λ so 2–3 registers coexist at graded amplitudes, and the hidden state becomes a mixture, not a lookup.

Together: recurrence + soft competition = an organism that can think in loops through its own physics, with distributed representations that compose.

**2. Why registers-as-slots structurally fails.**

The current design is a 16-entry content-addressable table with continuous-dynamics plumbing. Every result follows:

- **R5 (revision 1/8):** Protection and revision fight because the harness must simultaneously shield mature memories and allow rewriting. With hard WTA and no recurrence, there is no internal competition — the incumbent always wins at test. The physics has no representation of confidence; that lives in the harness's maturity counter.
- **R6 (chaining 1/8):** No C[L,P] means the output pattern literally cannot reach the input through the organism. The harness hop works because it is external recurrence.
- **G2 (0/8, anti-generalization):** Hard WTA files each cue in one register. A novel factor combination activates its nearest neighbor's register and gets that register's answer — which is systematically wrong for (f1+f2) mod 4 when f1 or f2 differs.
- **Capacity ceiling at ~16:** One register per memory, 16 registers. Distributed codes over registers would store exponentially more.
- **R4 (6/8):** Overwriting is the only forgetting mode because each memory occupies a single physical slot. Distributed storage tolerates graceful interference.

The project lead's intuition — memories as whole-network Chladni modes — is correct, but the register architecture actively prevents it.

**3. Concrete mechanism.**

Three changes, all native to the substrate:

**(a)** Add Hermitian C[L,P] couplings. Learn them by EP alongside the existing C[H,P] and C[L,H] — the EP contrast already provides the right local gradient; you just apply it to the new bond set.

**(b)** Lower λ from 4 to ~1.5. This lets 2–3 registers coexist at different amplitudes. Routing becomes a graded resonance, not a binary race. Remove the harness familiar/new test and search resets; let dynamics self-route.

**(c)** Extend the settle window. After the initial P→H→L settle (~100 steps), let the trajectory continue for 2–3 more loops. The L pattern feeds back through C[L,P] to P, which re-drives H, which re-drives L. Read the action from L after the extended settle, not the first pass.

Revision now works because EP failures weaken the active register's C[L,H] bonds continuously — no harness gate needed. After enough failures, that register's output contribution drops below a competitor's. Chaining works because the output pattern of phase A′ (the outcome) reenters P and activates the register holding phase B′ (outcome → action). G2 has a chance because with soft WTA, a two-factor cue activates registers for each factor; for complex oscillators, phases add — superposition of outputs can represent (f1+f2) mod 4 directly.

**4. First experiment.**

Train phase A′ (x → o shown on L) and phase B′ (o on P → action) as currently done, but with C[L,P] couplings active and λ=1.5. At test, present x on P with no harness hop. Allow 300-step settle (3 loops).

**Prediction:** Chaining accuracy ≥ 0.7 (vs. current ~0.25 without hop). The L→P pathway carries the outcome pattern back to the input, and the second pass through H activates the o→action register.

**Falsification:** If accuracy stays below 0.35, the C[L,P] feedback is too weak to redirect routing through the hidden layer — the first-pass winner's incumbency dominates even with reduced λ, and recurrence alone is insufficient. This would mean the obstacle is not missing connectivity but something about the timescale separation between routing and feedback.

**5. One leap.**

Phase velocity as a temporal index. Each register oscillates at a slightly different natural frequency (spread the μ values). A learned sequence x→o→a is stored not as three static patterns but as a phase relationship: register A leads register B by a specific angle that the trajectory naturally traverses. Chaining becomes precession — the system's free dynamics walk through the sequence without any external clock or hop. Planning to depth N is N registers phase-locked in a traveling wave. This is probably wrong because the Langevin noise and coupling forces will wash out small frequency differences. But if it works, sequential reasoning comes free from the oscillator substrate — time does the composition, and the torus the project lead imagines is literally the phase space of the coupled oscillator chain.
