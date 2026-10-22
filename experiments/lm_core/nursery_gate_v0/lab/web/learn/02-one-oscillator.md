# One oscillator

Every unit of the organism is the same kind of object: a Stuart–Landau oscillator, a complex number w = a e^{iθ} with an amplitude a and a phase θ. This chapter takes one unit alone, with no couplings, and asks what its three parameters and its noise do.

## The equation and its potential

::: eq
dw/dt = (μ + g|w|² − s|w|⁴) w + √(2T) ξ
:::

For the amplitude, the deterministic part reads da/dt = (μ + g a² − s a⁴) a, and that is a slope. The amplitude rolls downhill on the Landau potential (v05/organism.py):

::: eq
V(a) = −(μ/2) a² − (g/4) a⁴ + (s/6) a⁶,    da/dt = −dV/da
:::

μ is the excitability, the growth rate of a small amplitude. g and s shape V at larger amplitudes.

The phase has no deterministic motion at all, because the code has no frequency term. (A frequency shared by every unit and every drive would change nothing physical: it disappears in a frame that turns with it. The optional detuning ω in v15/living_substrate.py gives units frequencies of their own; it breaks the gradient structure and is off.) The phase moves only by noise. It is the unit's neutral direction, and chapter 03 shows why that matters for memory.

## The senses and the mouth: supercritical

P and L units have μ = 1, g = −1, s = 0, so V(a) = −a²/2 + a⁴/4: a hill at a = 0 and a circular valley at a = 1. The unit always oscillates. Its amplitude is held near 1, and its phase wanders freely along the valley floor until a clamp or a coupling tells it where to go.

Try it. On the left the white dot sits at the bottom of the valley; on the right the trail wanders around a ring of radius 1: amplitude held, phase drifting. Raise T and the phase wanders faster. Push μ below 0 and the valley disappears; the unit falls quiet.

::: widget stuart-landau {"preset": "P"}

## The memory units: bistable, derived

H units have μ = −0.2, g = 1, s = 1 (`W1_BODY`, v15/minimal_scaffold.py). Their rest points solve (μ + g a² − s a⁴) a = 0. One is a = 0. For the others put x = a²:

::: eq
x² − x + 0.2 = 0   ⇒   x = (1 ± √0.2)/2 = 0.276 or 0.724   ⇒   a = 0.526 or 0.851
:::

The radial gain factors as −(x − 0.276)(x − 0.724) (Foundation/Rung0_Substrate/LatchWindow.lean, `landauGain_factor`). It is negative below 0.276 and above 0.724, and positive between, so:

- a = 0 is stable: the **quiet** state, where small amplitudes decay at rate 0.2;
- a = 0.526 is unstable: the **threshold** at the top of the barrier;
- a = 0.851 is stable: the **engaged** state.

These are the numbers the program records for the W1 unit: "quiet, or engaged at |w| = 0.851 behind a barrier at 0.526" (v15/DESIGN.md 11.2). The barrier is 0.0121 high seen from quiet and 0.0075 seen from engaged (DESIGN 11.18, 11.13), so the engaged valley sits slightly above the quiet one.

Bistability needs the discriminant g² + 4μs to be positive, which here means μ > −g²/(4s) = −0.25 (DESIGN 11.10). The W1 unit sits only 0.05 from that fold. An inhibitory load that lowers its μ by more than 0.05 deletes the engaged state (CompetitiveLatch.lean `coexistence_room`; LatchWindow.lean `erased_iff`). Chapter 04 shows why this narrow room does not limit filing.

## Noise and the Gibbs law

The noise has strength √(2T·dt) per step, and with exactly this strength the stationary law of the dynamics is the Gibbs law exp(−H/T) (v05/organism.py). For one unit the density over the complex plane is proportional to exp(−V/T), so the amplitude is distributed as a·exp(−V(a)/T), the extra a being the plane's area element. A state holds only if its barrier is several T high.

Here T = 0.05, and the memory unit's barriers are 0.24 T (from quiet) and 0.15 T (from engaged). The unit is "bistable on paper and thermally washed out": an isolated unit started engaged falls quiet within 8–14 tu (DESIGN 11.13). This is why the untrained hidden layer holds nothing of its own (DESIGN 11.8).

::: callout canon How deep a latch must be
Scaling the potential by a depth k multiplies every barrier and every force by k without moving the states (LatchWindow.lean, `barrier_scale`). The file turns five requirements into bounds on k: the latch must hold for a horizon, stay bistable under another register's inhibition, be erasable by a quench, switch on for its own cue, and refuse the others. A window of depths exists only if the matched drive exceeds the unmatched one (`window_needs_selectivity`). For the W1 body the window is empty: key selectivity, not depth, is the bottleneck (DESIGN 11.13).
:::

## A drive tilts the landscape

A constant drive u adds −Re(ū w) to the energy and tilts V toward the drive's phase. For the memory unit, a drive above 0.036, the largest restoring force below the barrier, leaves no quiet state at all: the unit must switch on (DESIGN 11.13; LatchWindow.lean `switch_forced`). Under the cue clamp every register is driven far above this (DESIGN 11.20), so routing is a driven competition, not a race between latches (chapter 04).

Now the memory unit. It starts engaged, and at T = 0.05 it soon falls quiet and wanders between the two basins: the barrier is a fraction of T. Set T to 0 and it stays where it is; use "kick it" to land it on either side of the threshold at 0.526. Then, from the quiet side, raise the drive past 0.04 and watch the quiet state vanish.

::: widget stuart-landau {"preset": "H"}

## In the lab

In the Physics view, the phasor constellation plots every unit as a point w = a e^{iθ}: quiet hidden units near the centre, an engaged register out at its amplitude, the senses and the mouth on their ring. In the Observatory the piano roll's brightness is amplitude, so a register switching on is a bright band. The Temperature slider under Physics (canon 0.05) lets you watch quiet registers flicker as T rises.
