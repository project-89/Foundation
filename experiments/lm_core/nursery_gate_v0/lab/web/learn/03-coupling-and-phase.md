# Coupling and phase

Alone, a unit's phase means nothing: there is no clock to compare it with. Phase becomes information through couplings, which reward particular phase differences. This chapter takes one bond, then many.

## One bond

The bond part of the organism's energy is (v05/organism.py):

::: eq
H_bond = −½ Re Σₖⱼ Cₖⱼ w̄ₖ wⱼ = − Σ over pairs of |Cₖⱼ| aₖ aⱼ cos(θₖ − θⱼ − arg Cₖⱼ)
:::

C is Hermitian, Cⱼₖ = C̄ₖⱼ. That keeps the energy real and the dynamics a gradient flow; after every write the code projects C back onto Hermitian matrices, caps each |Cₖⱼ| at 6 and keeps the diagonal at zero (`project` in v05/organism.py). Each bond is one complex number with two meanings:

- its size |Cₖⱼ| is how much the bond cares;
- its phase arg Cₖⱼ is the phase difference it asks for.

The bond is satisfied, its energy lowest, when θₖ − θⱼ = arg Cₖⱼ. The lab calls cₖⱼ = cos(θₖ − θⱼ − arg Cₖⱼ) the bond's alignment (lab/engine/observables.py). A real coupling could only ask two units to agree or to oppose. A complex one can ask for any offset, and that is what lets a register's answer bonds hold a code's whole pattern of phases on the mouth.

Two more facts carry a lot of weight.

- **The bond scales with both amplitudes.** A quiet register's bonds barely act on anything. They are also barely written, because the learning rule's pair moments ⟨wₖ w̄ⱼ⟩ scale with amplitude too. This read gating and write gating is what the amplitude bought over the phase-only bodies (v05/organism.py).
- **The bond pulls with a torque.** The force on θₖ is proportional to |Cₖⱼ| aₖ aⱼ sin(θⱼ − θₖ + arg Cₖⱼ), zero when the bond is satisfied. The lab draws it as pulses along a thread: a satisfied bond is still, and tension flows (explain.js).

Freeze the amplitudes and make C real, and the organism reduces to the phase dynamics of its Kuramoto ancestors, the bodies of v0.2–v0.4 (v05/organism.py; README.md).

Try one bond between two oscillators. Drag arg C and the phase difference follows the gold line. Lower |C| toward 0, or raise T, and the lock loosens until the difference wanders.

::: widget two-coupled {}

## The U(1) symmetry and the gauge

The energy depends only on phase differences. Rotate every phase by the same angle and nothing physical changes: a U(1) symmetry. MOUTH respects it as well, scoring codes up to a global rotation (explain.js, "Gauge").

Two consequences follow.

- **There is always a free direction.** The global phase is a neutral mode: nothing restores it, so it diffuses. In the free organism at birth there are 17 neutral modes, the global phase and the 16 mouth phases that nothing couples yet (v15/DESIGN.md 11.14).
- **The cue breaks the symmetry.** The clamp drives absolute phases, so while it holds, the frame is fixed.

Because the global phase drifts, a raw picture spins. The lab subtracts the senses' mean phase ψ = arg Σ w over P, the frame `living_substrate.features` uses. That is a choice of gauge, not physics (explain.js).

::: callout canon Phases add, they do not multiply
The U(1) substrate is an abelian-group calculator: phases compose by sum (GaugeRooting.lean, as summarized in w1/organism_w1.py). A pairwise bond moves one phase toward another plus an offset. It cannot place the sum of two input phases on an output. W1's G2 rule, action = (f1 + f2) mod 4, is exactly such a sum (w1/PREREG_W1.md). v0.6's triadic organ was built for it. In the v0.15 scaffold its write was unmasked, so every cue's write landed in one shared channel, and it is now off by default (DESIGN 11.2). Whether it ever had a fair test is an open review item (DESIGN 11.40). The physical organism answers G2's held-out combinations below chance (DESIGN 11.39).
:::

## Many oscillators: the order parameter

For a group of n units, the Kuramoto order parameter

::: eq
R = | (1/n) Σₖ e^{iθₖ} |
:::

is 1 when all phases agree and about 1/√n when they are random. It is what the lab calls coherence (explain.js; `measure_coherence` in v15/minimal_scaffold.py).

The classic picture is Kuramoto's: oscillators with a spread of natural frequencies, coupled with strength K. Below a critical coupling each runs at its own pace and R stays small; above it a locked cluster forms. In the widget the disorder is the frequency spread. In the organism every unit shares one frequency and the disorder is thermal noise, so what counts is coupling against T. The near-criticality study gauges a medium by β_eff = K⟨aᵢaⱼ⟩/T (DESIGN 11.17).

With the default coupling, below the onset printed under the widget, R hovers near 1/√32 ≈ 0.18. Raise K past the onset and a locked cluster forms. Widen the spread σ and the onset moves up with it.

::: widget kuramoto {"n": 32}

::: callout bio Rhythms carry processes, not contents
Frequency bands separate directions and operations, and communication between areas is gated by coherence **[supported; debated in detail]**. Item identity is carried by which cells are active and when, not by giving each item its own frequency **[supported]**. The program's record agrees: routing by frequency keys failed, and detuning breaks EP's justification **[mapping]** (v15/OSCILLATORY_BIOLOGY.md Lesson 7).
:::

## How long a phase remembers

A free phase forgets by diffusion. Its coherence decays as e^{−Dt} with D = T/a² (Foundation/Rung0_Substrate/MemoryKernel.lean, `gaussian_phase_coherence`; the value of D is a named receipt). For a sensory unit at amplitude 1, D = 0.05 per tu, so 95% survives the 1-tu gap between presentations (DESIGN 11.36). Measured, the ring is shorter still: after release the sensory phase coherence decays at 0.11–0.18 per tu, 4–7 times faster than diffusion alone, because P relaxes through the birth keys (DESIGN 11.14).

MemoryKernel.lean also proves the general limit. Finitely many relaxing modes give a bounded memory horizon, and long memory needs a closing gap: no finite substrate with a spectral gap has a memory kernel that dominates a power law with exponent α ≤ 1 (`gapped_cannot_dominate_powerLaw`). The organism is far from critical, so its passive memory is bounded (DESIGN 11.14).

## In the lab

In the Physics view, the coupling matrix draws |C| as light and arg C as hue. At birth only the keys are lit, and each learned answer appears as a band of coloured cells between a register and L; "ΔC since the last snapshot" shows where a write landed. The phasor constellation is gauge-fixed, and the relaxation spectrum (Compute now) shows the neutral modes at rate near 0; in a free state the global rotation is always among them. In the Observatory, the gauge button switches the loom between gauge-fixed and raw phases. With it off, the whole organism slowly turns.
