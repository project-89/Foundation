**The missing principle: a generative loop, with prediction error as the force.**

The organism is a feedforward classifier in recurrent clothing. P→H→L settles once and reads out; everything that resembles cognition — routing, merging, eviction, evidence-gating, the R6 "hop" — lives in the harness, not the physics. The honest summary of the baseline is *a Hermitian hash map with a Python brain around it*. Three of your failures are one failure seen from three sides.

The principle I'd add: the organism should continuously **predict its own input and let the mismatch do the work** — of learning, of exploration, and of sequencing. Close the loop H/L→P so the settled state drives a top-down prediction onto the sensory layer, and let P carry the *residual* between what is sensed and what is predicted (predictive coding). One mechanism, four payoffs:

- **Chaining (R6)** *is* the loop. You already proved it: the harness hop is an L→P copy. Make it physics and composition happens inside the trajectory — which is also the lead's stated final goal. That the hop is necessary is the smoking gun that the loop is missing, not that chaining is hard.
- **Revision (R5)** is prediction error raising local temperature. You have a Langevin thermostat — use it. A persistent residual (or reward 0) should inject noise into the routed register, melting the incumbent attractor so EP re-settles. That replaces CUSUM and quench-race with a thermodynamic quantity the system already carries. Under reward-only there is nothing to explore *with*; surprise is that signal (result 4).
- **Generalization (G2)** needs a factored generative model, not per-cue filing.

**Why the slot design structurally can't generalize.** Registers + keys + answers *is* a lookup table; its inductive bias is nearest-neighbor. A never-seen combination is therefore answered by its closest stored cue — exactly result 6 (below chance), the A24 capacity cliff, and the near-copy fragility. A table cannot extrapolate, only collide. G1 passes only because held-out two-factor cues still sit near a stored exemplar; G2's mod-4 target has no near exemplar, so the table actively misleads.

And the substrate-specific scandal: **G2 is phase addition.** (f1+f2) mod 4 is e^{i(θ1+θ2)} — the one thing a field of complex oscillators does for free. If the answer were read as the *product* (phase sum) of two co-active factor modes rather than a stored pattern, mod-4 generalization would be nearly automatic. Your inhibition (lam 4) spends energy specifically to prevent the co-activation and superposition that would make this trivial. You are suppressing the substrate's native talent to protect a filing system.

This also contradicts the lead's own best instinct. A Chladni mode is global, distributed, superposable; registers are local, orthogonalized, one-per-slot. Memory-as-mode is right; the register implementation is its opposite.

**Concrete mechanism in this substrate:**
1. Add a plastic top-down projection H/L→P. Keep EP by making P's clamp a mix of sensory drive and top-down prediction, and learn on the residual; P units now encode prediction error.
2. Soften inhibition from hard WTA to *divisive/graded* so 2–3 registers co-engage. Read L as the phase-product of co-active registers, not one stored code.
3. Error→temperature: scale local Langevin noise in a register by its residual, so settled-but-wrong states anneal out. This is revision and search-reset, as physics.
4. Let keys learn to *predict* P, not merely match it — the running-mean key writer already has the right shape; change its target to the top-down-predicted P.

**First experiment.** R6 with the harness hop *deleted* and replaced by the L→P loop (step 1 only, everything else baseline). Prediction: x→a(o(x)) reaches the 0.6–0.98 the hop gave, across all 8 seeds, with no software copy, and R1–R4 are unchanged. Falsifier: the recurrent settle decoheres — the phase pattern blurs under feedback and chaining stays at the phase-A'-only level. Then the loop is unstable or the principle is wrong, and composition genuinely needs discrete steps. Cheap companion: G2 with phase-product readout and softened inhibition; prediction = held-out combinations move from below-chance to above-chance.

**The leap (probably wrong).** That *none* of the long-term memory should live in C. The brief treats "restart from saved couplings loses nothing" as a virtue — I think it's the core mistake, and it quietly contradicts "never reset, continuous, alive." If the organism is truly alive, its identity is in the ongoing trajectory: memory as reverberation / fast weights / a sculpted limit-cycle landscape the dynamics inhabit, where learning adds winding circles to a torus (the nested-phase intuition taken literally) rather than editing bonds. If so, a clean restart *should* cost something; Hermitian energy-symmetry becomes a liability, because it forbids the directed, history-dependent flow that makes a trajectory mean anything; and the key/answer/C framing is a local optimum that will keep demanding harness patches forever. Probably wrong — it threatens persistence and reproducibility. But if right, it's the difference between a memory and a mind.

---

*(A note on process: this is a review question with no codebase to explore, so I answered it directly rather than running the exploration/planning workflow — there's nothing to implement here. Happy to turn any of the four mechanism steps into an actual implementation plan if you want to pursue one.)*
