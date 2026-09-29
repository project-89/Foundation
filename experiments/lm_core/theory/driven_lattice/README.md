# Driven lattices: does a drive build structure, and does the CLR keep it? (theory scratch, 2026-09-29; creditless)

**Motivation.** The joint-ascent theorems (LMHYP-0044/0045/0046) are relaxation laws. Vortex loops and knots die in
them, and the driven capital balance says capital can exceed its relaxation bound only through drive power. Michael's
thesis is that intelligence is a negentropic force that does work. So: can a DRIVE build and hold structure that the
undriven dynamics lose?

All runs are small (one seed, 16×16 or 24×24 lattices) and are exploratory. None is registered.

## 1. Phase current / two temperatures + the spine CLR (`driven_lattice.py`, `driven_lattice.log`)

| Arm | Drive on | Drive off |
|---|---|---|
| equilibrium | capital 1439 | unchanged |
| current, fixed couplings | power ≈ 25 flows; capital FALLS to 1008 (strain, phase slips) | relaxes back to 1439, no memory |
| current + CLR | the CLR prunes the stressed bonds (4%); drive power → 0 | scars remain: cuts and 5 frozen vortices |
| two temperatures + CLR | hot-strip couplings die (23% pruned) | stay dead: k = 0 is absorbing |

**Finding: the agreement-based CLR is DRIVE-AVOIDANT.** It cuts the bonds a drive stresses and disconnects from the
source.

`driven_flux.log` records the throughput-reward variants:
- The naive term `μ|k sin Δφ|` runs away. It is linear in k and rewards noise; that was a bug.
- A net-flux (time-averaged) version does nothing. A phase-driven oscillator lattice carries AC Josephson current in
  the dissipative regime, so there is no DC flux to reinforce.

## 2. Rhythmic source in a heterogeneous lattice (`rhythm_lattice.py`; logs `rhythm_*`)

Setup: natural frequencies ~ N(0, σ); the left column is forced at Ω = 0.3.

- **σ = 0.5:** the lattice self-synchronizes with no source, and then resists the source.
- **σ = 1-2:** the source locks only its own column plus 10-25% of the next. The CLR adds nothing, because it cannot
  strengthen bonds that are not already aligned.

**With frequency adaptation** (ω follows the pull it feels, ε = 0.1; restoring toward the intrinsic frequency, γ):

| γ | Fixed couplings, source on | After source off | With CLR |
|---|---|---|---|
| 0 | whole lattice locked (100%) | locking stays 100% (MEMORY) | 29%: the front stalls; the CLR prunes a third of the bonds before the front arrives |
| 0.02 | 94% locked | locking to Ω → 0 while bonds stay 100% coherent | 19% |

- **Control:** frequency adaptation alone self-synchronizes the lattice with no source (100% coherent). So coherence
  is cheap (relaxation). What the drive adds is WHICH rhythm.
- **Slower CLR** (η = 0.05, 0.01): the lattice first self-organizes (97-100% coherent), then ignores the source (4-5%
  locked).
- **Finding:** the CLR makes the lattice self-referential and rigid. This is the stability extreme of the
  stability-plasticity dilemma.

## 3. EP-taught lattice: a world-coupled plasticity channel (`ep_lattice.py`; `ep_lattice.log`, `ep_lattice_strong.log`)

Setup:
- Complex couplings `k e^{iψ}`.
- The target is a single vortex.
- An equilibrium-propagation teacher nudges half the sites toward the vortex. The (k cos ψ, k sin ψ) parts learn from
  nudged-minus-free correlations, with the CLR acting on k.

| Arm | During teaching | After the teacher stops (200 episodes) |
|---|---|---|
| CLR only, starting AT a perfect vortex | — | dies: fidelity 0.99 → 0.03 |
| EP teacher | fidelity 0.93, one vortex | HELD: fidelity 0.94, the vortex persists (memory) |
| EP teacher with forgetting (ψ decays) | fidelity 0.97, one vortex | DISSOLVES: fidelity 0.007 (a dissipative structure, maintained only while the teacher supplies power ≈ 8/step) |

**Gauge-invariant check.** The learned offsets carry exactly one quantized flux: circulation 1.015 × 2π in a single
plaquette, one cell from the target centre. Everywhere else it is small. The vortex is stored as a flux quantum in the
couplings, as an Abrikosov vortex is held by a magnetic flux quantum.

## What this says (hypotheses for registered work, not results)

1. **Coherence alone is cheap.** Relaxation produces it: the CLR, frequency adaptation.
2. **The CLR as proven is agreement-seeking.** Under a drive it is drive-avoidant (it cuts stressed bonds) and
   self-referential (it locks into its own rhythm and resists outside patterning).
3. **A world-coupled plasticity channel (EP) is what builds and HOLDS structure.** It stores the pattern in the
   couplings, which makes the structure the lattice's own resting state (memory). With forgetting, the same channel
   gives a dissipative structure that lives only while the drive pays for it.
4. **The organisms already have that channel (EP); the physics lattices do not.** The frame (proton) sector has no
   plasticity at all (`proton_mass.rs`: "No CLR operates on the phase coupling K").
   - Candidate for the vortex, knot and skyrmion question: learned gauge flux fed by a world-coupled channel.
   - Candidate for the thesis's "negentropic force": plasticity that stores drive-supplied structure. Its capital gain
     is bounded by drive work (the driven balance).
