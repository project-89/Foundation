# A living organism of oscillators

The program is growing one organism and asking one question of it. The Gate states the threshold: the Living Mind "becomes capable of growth at the first point where experience leaves a persistent, useful, self-owned change that improves what it can do later" (GATE_SCOPED_v0.md §0). Michael put the mental model plainly: "a living intelligent oscillatory substrate where the physics does the learning" (v15/DESIGN.md 11). The building rule is just as plain. There is one organism, grown rather than rebuilt; a new mechanism enters as a module of it, and every version reruns the Gate (README.md).

This chapter introduces the body, the single trajectory it lives on, the two places it keeps memories, and the picture the lab draws of it.

## Why oscillators

::: callout bio The premise
Brain rhythms span four orders of magnitude, nest inside one another and are conserved across mammals **[established]**. A population of excitatory and inhibitory neurons near the onset of oscillation reduces to the Stuart–Landau normal form, which is the organism's unit **[established]**. Oscillatory associative memory is old theory: oscillators store patterns in their couplings and recall them by synchronizing into them **[established as theory]** (v15/OSCILLATORY_BIOLOGY.md §0).
:::

There is also a reason from physics. The organism is a gradient system: its noisy dynamics run downhill on one energy, so their stationary law is the Gibbs law exp(−H/T). That is what makes equilibrium propagation legal here, a learning rule that reads the gradient off two nearby equilibria of the physics itself (v05/organism.py; chapter 05).

Each unit has an amplitude as well as a phase, and that choice came from a measured failure. In the phase-only bodies before v0.5, every module took part in every read, so gating the writes alone could not protect old memories. With an amplitude, a module that is not engaged can be quiet. It is then read weakly and written weakly, because the learning rule's pair moments scale with amplitude (v05/organism.py).

## The body

| layer | units | the unit | role |
|---|---|---|---|
| P, the senses | 16 | supercritical: μ = 1, g = −1; always oscillating, amplitude near 1 | the world clamps them to the cue's phases (strength 6, on 11 of the 16 sites) |
| H, memory | 32, as 16 registers of 2 | bistable: μ = −0.2, g = s = 1 | a register is quiet or engaged |
| L, the mouth | 16 | supercritical, like P | MOUTH reads its phase pattern as one of 4 actions |

(explain.js; `W1_BODY` in v15/minimal_scaffold.py.) The whole body obeys one equation (v05/organism.py):

::: eq
dwₖ/dt = (μₖ + gₖ|wₖ|² − sₖ|wₖ|⁴) wₖ + Σⱼ Cₖⱼ wⱼ − 2λ Oₖ wₖ + uₖ + √(2T) ξₖ
Oₖ = the summed power |w|² of every register except the one unit k belongs to (zero for P and L)
:::

The first term is the unit's own physics (chapter 02), the second the couplings (chapter 03), the third the inhibition between registers (chapter 04). uₖ is a drive: the clamp 6·e^{i·cue} on the senses, and during learning a small nudge on the mouth (chapter 05). The last term is thermal noise. The organism runs at T = 0.05 with steps of dt = 0.01, so 100 steps make one time unit (tu), and the inhibition is λ = 4 (DESIGN 11.20).

Everything the organism remembers long-term lives in the complex, Hermitian couplings C. **Keys**, the couplings from P to a register, decide which register a cue engages. **Answers**, the couplings from a register to L, decide what an engaged register makes the mouth say. P and L are never coupled directly. At birth the keys are random (standard deviation 0.3) and every other bond touching H is zero, so the mouth hears nothing until learning writes an answer (v05/organism.py `build_structure`; DESIGN 11.1).

The world is W1 (world1.py). A cue is a random pattern of 16 phases. Every presentation is noisy (von Mises κ = 4 on each site) and has a third of its sites masked. The four actions are Fourier phase codes on L, exactly orthogonal under MOUTH, which scores each code by m = |(1/16) Σⱼ e^{i(θⱼ − codeⱼ)}| and ignores any global rotation. The organism is never shown the right action. It acts, and the world says success or failure (GATE_SCOPED_v0.md §2).

## One trajectory, never reset

The organism lives on one continuous noisy trajectory (v15/living_substrate.py). An input is the clamp held on P for a stretch of steps; releasing it leaves the senses free. Evaluation is experience too: it advances the same trajectory, with no writes (v15/living_scaffold.py). One presentation in the standing organism, FEMSG, is a 1-tu free gap, a race in which one register wins the cue, a recall window in which that register drives the mouth, and two learning windows (explain.js).

Kill-and-restart separates memory from mere state. The Gate's R3 serializes the organism to bytes and rebuilds it with a fresh dynamical state: the couplings come back, the trajectory does not. In the baseline audit, the first memory set was identical after restart on all 8 fresh seeds (DESIGN 11.39).

## Two layers of memory

- **Couplings, the K field: long-term memory.** Keys and answers, written by learning, latent until a cue plays them. Chapter 06 calls this the living piano.
- **Activity: working memory.** The state w itself, and in this body it is short. The last input rings in the sensory phases for about 5 tu, the hidden units hold nothing of their own beyond about 1 tu, and a later full-strength input erases the trace (DESIGN 11.8). Tuning toward criticality lengthened the medium's memory of itself, not its memory of past inputs (DESIGN 11.17).

The layers interact. Activity carried over from one presentation to the next is what makes routing sticky (DESIGN 11.35; chapter 04).

## Who does what

Not everything the organism does is physics yet. The baseline audit keeps a ledger (DESIGN 11.39):

| done by | what |
|---|---|
| the substrate | which register takes a cue (a driven winner-take-all race), isolation of the read, the memories in the couplings, carry-over between presentations, the settle and the read |
| substrate dynamics, applied by the harness | the answer writes (the EP contrast between two nudged windows) |
| the harness, digitally | familiarity and vigilance bars, maturity counts, search resets, the key writer, the write mask, depression on failure, the evidence gate, merging, eviction, the schedule |
| one broadcast | encoding mode (a single global gain on the L–H couplings while routing) |
| the world | reward |

Each harness piece is motivated and some have Lean correspondences, "but all run digitally" (DESIGN 11.36). The program's direction is to move work from the lower rows into the physics.

## Reading the loom

The lab draws the organism as three columns, with information flowing left to right from the senses through the memory registers to the mouth (explain.js, "Reading the loom"). A unit's place in its column means nothing: no unit is coupled to the units beside it. The only wiring is the table above (every sense unit to every register, every register to every mouth unit, and one bond inside each register), so there are no rings or neighbourhoods in this body, only the drawing's columns.

- hue is phase, shown relative to the senses' mean phase so the picture does not spin with the global phase (chapter 03);
- size and glow are amplitude: a quiet register is a faint point, an engaged one a bright pair;
- threads are couplings, bright when strong and active at both ends, reddening when a bond falls below the CLR survival line (chapter 07);
- pulses along a thread are the torque the bond exerts; spikes on the senses are the cue's clamp; gold spikes on the mouth are the teaching nudge.

## In the lab

The Observatory is this chapter in motion. It opens in a simple view: the loom, a caption saying what the organism is doing right now, a scoreboard, and a few buttons. Pick a cue and press Teach once for one Gate episode (reward only), Ask me to be the world yourself, Practice ×12 for a dozen lessons, or Test it for frozen reads with no writes. Show all instruments adds the timeline (each presentation's phases: gap, race, recall, beat, learn ±, rest), the piano roll of all 64 units over time, the race, and every control: Look, Teach · answer (supervised), and Restart, which kills and restarts the organism (the couplings survive, the state starts fresh).
