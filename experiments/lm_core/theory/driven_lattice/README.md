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

## 4. Capture-feedback test (`capture_feedback.py`, `capture_feedback.log`)

**Hypothesis, stated before running.** With world-coupled plasticity plus a growth law, three things grow together:
coupled surfaces (the fraction of the lattice locked to the drive), absorbed drive power, and stored structure. There
is no hand-picked target: the drive itself is the nudge (ON-vs-OFF contrast).

**v1 was INVALID.** Its phase-coherence lock test used windows too short to tell frequencies apart, and its high
contrast rate learned noise; the no-drive control matched the driven arms. It is kept as
`capture_feedback_v1_INVALID_short_windows.log`.

**v2 fixes:**
- windows 10× longer;
- locking judged by mean frequency within 0.03 of Ω;
- contrast rate 5× lower.

| Arm | Locked to drive (early → late) | Power | After drive off |
|---|---|---|---|
| CLR only | 5% → 3% | 5.9 → 6.5 | 2% |
| CLR + frequency adaptation | 9% → 7% | 4.9 → 4.5 | 2% |
| world-coupled + growth | 9% → 7% | 4.9 → 4.3 | 1% |
| world-coupled, no growth | 9% → 8% | 4.9 → 4.3 | 1% |
| no-drive control | 0.3% | 0 | 0.7% |

- **VERDICT: the "no co-growth" falsifier fired.** Locking stays at the source column (4% of sites) plus neighbours.
- The world-coupled channel and the growth law add nothing: the drive's influence dies within 1-2 sites, so the
  ON/OFF contrast is ~0 elsewhere. The chicken-and-egg problem again.
- `psi_rms` is dominated by pruned bonds (the angle of a near-zero vector) and is not informative.

**Power vs structure, where spreading does happen** (section 2, fixed couplings + frequency adaptation, γ = 0):
- Power is high while the entrainment front builds structure (5-11).
- Power falls to 1-2 once the whole lattice is locked.
- So power does not grow with surfaces. It PAYS TO BUILD. Upkeep costs only the leak: with forgetting (γ = 0.02) a
  steady ~8.6 was needed.

**Refined picture (a hypothesis):**
- Drive power builds stored structure (learning), and maintenance costs the storage leak rate. That is the driven
  balance read as a thermodynamics of memory.
- Open-ended growth of stored structure is then bounded by the NOVELTY the drive keeps supplying, not by its power.
- A "complexity compounding" loop would need stored structure to make capturing NEW structure cheaper or faster
  (learning to learn).
- The next test: a drive presenting a sequence of new rhythms or patterns, measuring capture cost and speed for later
  patterns against earlier ones.

## 5. Learning to learn (`learning_to_learn.py`)

**Hypothesis, stated before running.** Stored structure makes capturing NEW structure faster or cheaper than capturing
the same item on a fresh lattice. **Falsifier:** no speedup, or slowdown from interference.

**B. Pattern sequence** (EP teacher; `learning_to_learn.log`, `learning_to_learn_v1.json`). Episodes (teacher energy),
sequence vs fresh:

| Item | Vortices (shared structure) | Smooth random fields (unrelated) |
|---|---|---|
| 2 | **3 (100) vs 31 (1596)** | 84 (3620) vs 31 (1543) |
| 3 | **11 (549) vs 36 (1972)** | FAIL (200) vs 99 |
| 4 | **4 (166) vs 22 (1276)** | FAIL (200) vs 68 |

- **Vortices:** positive transfer, 3-10× faster and 3-16× cheaper. The stored flux quantum and its surroundings just
  move.
- **Smooth fields:** interference.

**A. Rhythm sequence** (frequency adaptation, fixed couplings).
- The strict frequency-lock criterion (≥ 90% or 80% of sites within 0.03 or 0.05 of Ω) was never met, in the sequence
  or fresh. The collective frequency oscillates around Ω, and the site spread is sd 0.07-0.1. Logged as `..._A_relaxed`;
  inconclusive.
- **With phase-coherence capture** (≥ 80% of sites with EMA coherence to Ω > 0.8; `..._A_phase.log`):

| Condition | Sequence vs fresh (time units) |
|---|---|
| γ = 0 | 156 vs 82, 264 vs 199, 201 vs 43 |
| γ = 0.02 | about equal |

  With γ = 0 the sequence is SLOWER: interference from the old tuning, which is an unrelated family. With γ = 0.02
  forgetting erases the old tuning.

**VERDICT.** Learning-to-learn appears only when successive items SHARE STRUCTURE. Unrelated items interfere. The
substrate stores one pattern at a time as its resting state, so what compounds here is transfer, not accumulation.
Retention of earlier items was not measured.

**Reading (a hypothesis).** Compounding growth of stored structure needs two things:
1. **A lawful, structured world**, so that new items share structure with old ones.
2. **A substrate that holds many items without interference:** capacity with segregation. This is the organism's
   retention problem.
   - The organism's G2 (transfer to held-out combinations of a rule) is this compounding test in miniature.
