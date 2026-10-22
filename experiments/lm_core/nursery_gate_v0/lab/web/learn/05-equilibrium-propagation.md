# Learning by equilibrium propagation

How can a physical system learn without a separate computer working out its gradients? Equilibrium propagation (EP) answers: let the physics settle twice, once free and once gently pushed toward the answer you want, and compare what each bond saw. For a gradient system at equilibrium that comparison is the gradient. This chapter explains why, how the organism does it, and where it stops being exact.

## The starting point: a gradient system

The organism's drift is minus the gradient of one energy H(w; C), and its noise is matched to its temperature, so its stationary law is Gibbs: p(w) ∝ exp(−H/T) (v05/organism.py). A constant clamp on the senses is part of that energy, a Zeeman term that the Gate lists as EP-legal (GATE_SCOPED_v0.md §6), so the clamped organism is still a gradient system.

## The theorem

Foundation/Rung0_Substrate/FiniteTempEP.lean proves, exactly and at finite temperature, for a finite ensemble:

::: eq
∂_K ⟨L⟩_free  =  −(∂_λ)|₀ ⟨∂_K u⟩_nudged
:::

Here ⟨·⟩ is a Gibbs average, u is the negative energy in the canon's convention, L is the loss, and λ is the strength of the nudge (the organism's code calls it ν). In words: the derivative of the expected loss with respect to a coupling equals minus the response, to a small nudge toward low loss, of the thermal average of that coupling's own term. The file's summary: "Run the physics twice — free and nudged — difference the LOCAL thermal averages of ∂_K u, and you have the EXACT loss gradient." No backpropagation, no adjoint pass.

For this organism the local term is simple. The energy depends on a coupling Cₖⱼ only through its bond, −½ Re(Cₖⱼ w̄ₖ wⱼ) plus its Hermitian partner, so its derivative is, up to a constant, the pair moment wₖ w̄ⱼ: a quantity the bond can measure at its own two ends (`pair_moments` in v05/organism.py).

## The organism's write

The nudge acts on the mouth. Each L unit is driven by (±ν/16) e^{i·target}, toward the rewarded code (+ν) or away from it (−ν). The write is the centred difference of the pair moments in the two windows (explain.js; `_contrast` in v15/minimal_scaffold.py):

::: eq
ΔCₖⱼ = η · ( ⟨wₖ w̄ⱼ⟩(+ν) − ⟨wₖ w̄ⱼ⟩(−ν) ) / 2ν,    ν = 1,  η = 0.05
:::

The write is masked to the engaged register's bonds: its links to P and to L, and the bond inside it. The mask is a harness decision (v15/DESIGN.md 11.39). The result is projected back to a Hermitian matrix with every |C| ≤ 6.

There are two ways to get the two nudged equilibria. Settle-and-read runs them as antithetic settles from one shared state and noise. The living organism has only one trajectory, so it runs them in sequence: an 8-tu window nudged +ν, then one nudged −ν, recording the last 2 tu of each (50 samples; v15/living_scaffold.py). Any slow drift between the windows enters the contrast as bias.

The writes are also finite-time responses. For the nudged settle it models, EPWriteGrowth.lean shows that a write's size is set by how far the outputs move during the window, short of the equilibrium value by the factor 1 − e^{−λt}, with λ = T/a² there the outputs' relaxation rate. Its receipts show the writes slowing as they accumulate, without saturating.

::: callout bio Plasticity locked to a rhythm, and the number that corrected it
In hippocampus the sign of synaptic change is locked to the phase of theta **[supported]**, and oscillating-nudge EP computes exact gradients in theory **[established as theory]**. A theta-cycled EP, with the nudge's sign flipped every half-cycle of a slow rhythm, was tested on the organism (d239) and failed. The mouth follows the nudge slowly, reaching 63% in a median 680 steps, so 200-step half-cycles caught 11% of the signal (sequential EP catches 52%) and learning fell to chance. The lesson stands with a number attached: a rhythm that gates learning must be slow against the dynamics it gates (v15/OSCILLATORY_BIOLOGY.md Lesson 4; DESIGN 11.21).
:::

## Why only near equilibrium

EP's identity is a fact about Gibbs laws. The organism's own dynamics are a gradient flow, so EP is exact there. Detuning, directed couplings, adaptation or a persistent drive that is not part of the energy produce a non-equilibrium steady state with probability currents. EP's local contrast then estimates the score of a Gibbs law the system does not have (DESIGN 11.15). The general identity behind EP, d/dθ E[L] = Cov(L, d/dθ log π_θ), still holds for any smooth family of laws, but its right-hand side is no longer a local pair moment.

So the organism learns in windows. The self-moving organism of chapter 09 freezes its fatigue variables and switches its re-entrant relay off during the two EP windows, "the regime where EP is exact" (`FatigueSubstrate` and `_SelfMoving` in v15/physical_filing.py).

## Supervised teaching and the Gate's bandit

Two protocols use the same write (v15/gate_life.py):

- **Supervised**, the v0.15 mechanism suites: the correct action's code is the target on every trial. A failed read is depressed and then superseded: re-presented and rewritten, up to five times.
- **Bandit**, the Gate: reward only. On success the write goes toward the action the organism took. On failure the register that read is depressed, nothing else is written, and there is no supersede.

The Gate insists on the bandit because the organism must never be shown the answer (GATE_SCOPED_v0.md §2). The formal hook is NullBroadcast.lean: a global scalar multiplying an antisymmetric eligibility trace has zero projection on the reciprocal couplings, while a scalar reward gating a symmetric contrast, as here, is allowed. Since d230 the v0.15 suites had all been supervised; the baseline audit was the first time the physical organism lived the Gate's own protocol (DESIGN 11.39).

**Depress on failure, never "away".** A failed read shrinks the register's answer bonds by half (ρ = 0.5, the W1 rule). The alternative, an "away" contrast, fails for a reason of pure symmetry. MOUTH ignores global rotations, and pushing L away from a code with −ν e^{i·code} is pushing it toward code + π, the same code rotated. In the W1 dev pilot that reinforced the failed action (`depress` in v15/minimal_scaffold.py; DESIGN 11.2).

## Watch it learn

The widget is EP in three oscillators: a clamped sense P, a hidden unit H and a mouth L, with only the H→L coupling plastic. Each cycle is a free window, then the mouth nudged toward the target (+ν) and away from it (−ν), and then the coupling moves by the contrast. Watch the coupling's phase turn until the free-window error falls. Move the target slider and watch it relearn; press "forget" to scramble the coupling and watch it find its way back.

::: widget ep-toy {}

## In the lab

In the Observatory, the timeline marks the learning windows (Learn ±) in gold, and the gold spikes on the mouth in the loom are the nudge itself. Teach · reward runs one bandit episode and Teach · answer one supervised episode; compare what each writes. In the Physics view, "ΔC since the last snapshot" shows that a write lands only on the engaged register's bonds. The Piano view's "How it was tuned" lists a register's episodes, green rewarded and red not.
