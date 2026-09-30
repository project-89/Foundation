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

## 6. Multi-pattern substrate (`multi_pattern.py`; logs `multi_pattern.log`, `multi_pattern_slow.log`)

**Question:** can a substrate ACCUMULATE, keeping earlier patterns while capturing new ones?

**Prediction (stated before running):**
- A local lattice holds about one pattern.
- A dense substrate holds several.
- A structured family transfers but blurs.

**Falsifiers:** dense retains no better than local; structured shows no transfer.

**Setup.**
- Substrate: 64 phase oscillators with Hermitian complex couplings, either local (8×8 nearest-neighbour) or dense
  (all-to-all).
- Families of 8 patterns:
  - **structured:** a shared base, with each item re-drawing 25% of the sites;
  - **unrelated:** independent patterns.
- Arms:
  - **seq:** sequential EP;
  - **rehearse:** oracle interleaving, one replay episode per new-item episode, cost counted;
  - **hebb:** analytic superposition C = g/deg Σ z zᴴ, a capacity reference with no learning.

**Measure.** Cued pattern COMPLETION, scored only on the 30% of sites the cue randomizes. The global phase offset is
removed using the kept sites, and results are pooled over 4 cues.
- Null (C = 0): completion 0.08–0.10.
- For the structured family, a second "distinctive" score uses only the sites that are item-specific. Null 0.22.
- v1 scored all sites, where the null is 0.58–0.62 from cue persistence alone. That log is kept as
  `multi_pattern_v1_CONTAMINATED.*`, and its retention numbers are not evidence.

**Results.** η = 0.05 unless noted. Completion values are for earlier items after all 8 have been learned.

| Arm | Local, unrelated | Dense, unrelated | Structured (both substrates) |
|---|---|---|---|
| hebb (capacity) | fails at 2 items (0.1–0.4) | 5 items ≥ 0.90; degrades at 6–8 (≈ 0.08 N) | gist kept (0.7–0.85), individuals lost (distinctive 0.1–0.5) |
| seq, η 0.05 | catastrophic: old items ≈ null | catastrophic: old items ≈ null | gist kept, individuals fade (distinctive 0.1–0.4) |
| rehearse, η 0.05 | thrashes: capture often fails (300 episodes) | thrashes (1 fail); no retention gain | little gain; ~10× cost |
| seq, η 0.005 (dense) | — | GRACEFUL: recency gradient, last ~4 at 0.65–0.93, oldest 0.14 | similar to fast |
| rehearse, η 0.005 (dense) | — | ACCUMULATES: 4 items at ≥ 0.88; 5 of 8 at ≥ 0.73 after 8; ~10 episodes/item | best separation: distinctive 0.4–0.9 (better than hebb) |

**Readings (hypotheses).**
1. **A local lattice has no multi-item capacity,** even with ideal storage. Dense connectivity does (≈ 0.08 N). This is
   the predicted substrate result; the first falsifier did not fire.
2. **The rule, not the substrate, caused the forgetting.** At η 0.05 one EP episode in the dense net changes each
   unit's field by about η·deg·2 ≈ 6, against a stored field of about 2. The contrastive term also unlearns whichever
   attractor the cue falls into.
   - Slow learning plus interleaving reaches near-capacity accumulation.
   - This is the complementary-learning-systems split: a fast learner overwrites, a slow interleaved learner
     accumulates. The organism's two-system design rests on the same split.
3. **Shared structure is transfer and blur at once.** Every arm keeps the family gist and loses the individuals, ideal
   superposition included.
   - Error-driven interleaved EP separates items better than Hebbian superposition, but not fully.
   - Remedy suggested: pattern separation before storage (DG-like sparse expansion; the v0.9 idea).
   - Transfer in capture COST was weak here (structured ≈ unrelated, ~5 episodes each). The second falsifier fired
     for this family, unlike the vortex family in §5.
4. **The multi-pattern test re-derives the organism's two open problems** from first principles: consolidation (a slow,
   interleaved store) and pattern separation (distinct codes for similar items).

## 7. Pattern-separation layer (`pattern_separation.py`; logs `pattern_separation_run1_s7171.*`, `pattern_separation_seeds.*`)

**Question.** §6 left a structured family's individuals blurred into its gist. Does a DG-like separation stage fix
that? The stage is a fixed random complex expansion of the RAW cue from 64 to 256 units, then k-winners-take-all
(k = 26), giving a sparse phasor code. The test is whether it keeps individuals and cuts interference BEYOND what
expansion alone gives.

**Canon constraint honoured:** DG-FAILS-INFO-ABSENT (062cd398). Separation applied to the settled state fails, so here
it acts on the raw cue. No growth yet.

**Prediction (before running):** the DG code lowers code overlap, raises distinctive recall and identity above both
direct64 and dense256, and raises capacity.

**Falsifiers:**
1. DG is no better than dense256, meaning units rather than sparsity did it.
2. DG is no better than direct64.
3. DG does not lower overlap.

**Setup.**
- **Codes:**
  - **direct64:** identity, the same as §6.
  - **dense256:** expansion with every unit active. This is the matched-units control.
  - **dg256:** expansion plus k-WTA; the active set is recomputed from |field| every step (fast inhibition).
- **Store:** dense Hermitian couplings on the code units, with the same phase dynamics as §6.
- **Learning:**
  - **hebb;**
  - **hebbcov:** Hebbian on mean-subtracted codes;
  - **seq:** slow EP, sequential;
  - **rehearse:** slow EP plus oracle replay.
  - EP rate: η·(k−1) is held at §6's slow value.
- **Readout:** the same class for every arm. A Gram-corrected linear readout is fit on the clean codes stored so far.
  Identity is argmax of the readout coefficients. `identity_nn` (nearest stored code by raw overlap, no readout)
  agrees with it to within 0.01 in every dg256 arm, and to within 0.11 elsewhere (largest gap dense256/hebbcov, 0.45
  vs 0.56), so the readout does not drive the DG effect.
- **Seeds:** 4 (family, encoder and dynamics). Seed 7171 reproduces run 1 exactly (18 jobs, 0 mismatches).

**Code overlap before storage (structured / unrelated):**

| Code | Structured | Unrelated |
|---|---|---|
| direct64 | 0.56 | 0.12 |
| dense256 | 0.47 | 0.11 |
| dg256 | **0.25** | **0.06** |

**Results after 8 items: IDENTITY, mean [min–max] over 4 seeds.** Chance is 0.125. The number after the slash is
distinctive recall (null 0.22).

| Learning | Family | direct64 | dense256 | dg256 |
|---|---|---|---|---|
| hebb | structured | 0.12 / 0.34 | 0.12 / 0.32 | 0.22 / 0.36 |
| hebbcov | structured | 0.45 / 0.62 | 0.45 / 0.60 | **0.75 [0.66–0.94] / 0.70** |
| seq (slow EP) | structured | 0.16 / 0.43 | 0.12 / 0.39 | **0.55 [0.34–0.88] / 0.59** |
| rehearse | structured | 0.55 / 0.57 | 0.55 [0.38–0.69] / 0.64 | **0.67 [0.62–0.72] / 0.68** |
| hebb | unrelated | 0.60 | 0.67 | **0.99** |
| seq (slow EP) | unrelated | 0.70 | 0.83 | **0.91** |
| rehearse | unrelated | 0.86 | **0.99** | 0.94 |

**Readings (hypotheses).**
1. **Separation works at the code level.** Sparse expansion halves within-family overlap (0.47 → 0.25 at matched units).
   Falsifier 3 did not fire.
2. **Separation needs a storage rule that does not pile up the shared part.**
   - Plain Hebbian superposition collapses the structured family into one prototype attractor in EVERY code, because
     8 codes with residual overlap 0.25 still sum to a dominant shared component.
   - Subtracting the mean (hebbcov) confirms the mechanism: identity 0.45 in direct/dense and 0.75 in DG.
   - Error-driven EP does this implicitly (it learns only what is wrong).
   - So DG × error-driven (or mean-subtracted) storage is the working pair. Either alone is weaker.
3. **Sparsity, not unit count, does it.** dense256 ≈ direct64 on the structured family in every learning arm, while
   dg256 beats both. Falsifier 1 did not fire for hebbcov, seq and rehearse; it fired only for plain hebb, where
   nothing works. The rehearse margin is modest: 0.67 vs 0.55, with ranges touching.
4. **Separation substitutes for rehearsal.**
   - DG with plain sequential slow EP reaches identity 0.55 in 33 episodes. direct64 needs ORACLE rehearsal for
     0.55, in 76 episodes.
   - For unrelated items, DG Hebbian storage holds all 8 (0.99 vs 0.60-0.67), and DG cuts sequential interference
     (0.91 vs 0.83 vs 0.70).
5. **No free lunch.**
   - DG learning costs more episodes under rehearsal (86-92 vs 64-76).
   - With rehearsal on unrelated items, dense256 is as good or better.
   - Identity on the structured family tops out at 0.55-0.75 with 25% distinctive sites: separation is partial.
   - The gist is kept in the DG arms (completion 0.76-0.85). It is LOST in direct/dense hebbcov (0.49-0.50), which is
     the binding-vs-separation trade (`docs/BINDING_VS_SEPARATION_2026-07-08.md`).
6. **For the organism (v0.9):**
   - A sparse expansion on the RAW cue, feeding an error-driven slow store, is the combination this probe supports.
   - The sweep and the next probes to run:
     - k/M sweep;
     - generative (non-oracle) replay;
     - growth of expansion units (GROWTH-HELPS(coarse)/PLACEMENT-UNRESOLVED).

## 8. k/M sweep (`sep_sweep.py`; `sep_sweep.log`, `sep_sweep.json`)

Shared machinery for §8-10 is `sep_lib.py`. `sep_lib_regression.py` checks that it reproduces §7 exactly (seed 7171,
dg256/dense256 × seq/hebbcov × both families: 0 mismatches).

**Setup.**
- 16-item families.
- M ∈ {128, 256, 512, 1024}; k/M ∈ {1/32, 1/16, 1/8, 1/4, dense}.
- Rules: hebbcov and seq (slow EP).
- 4 seeds; 336 jobs.

**Prediction:**
- an interior optimum in k/M;
- larger M helps;
- the dense column stays near direct64.

**Falsifiers:** the dense column improves with M as much as the sparse ones; no interior optimum.

**Results.** Identity after 16 items, mean over 4 seeds. Chance is 1/16.

| Rule / family | M | 1/32 | 1/16 | **1/8** | 1/4 | dense |
|---|---|---|---|---|---|---|
| hebbcov / structured (direct64 0.18) | 256 | 0.34 | 0.54 | **0.74** | 0.64 | 0.41 |
| | 512 | 0.61 | 0.83 | **0.91** | 0.81 | 0.46 |
| | 1024 | 0.81 | 0.92 | **0.95** | 0.88 | 0.46 |
| hebbcov / unrelated (direct64 0.29) | 256 | 0.76 | 0.91 | 0.96 | 0.96 | 0.33 |
| | 1024 | 0.99 | 1.00 | 1.00 | 1.00 | 0.56 |
| seq / structured (direct64 0.07) | 256 | 0.10 | 0.26 | **0.44** | 0.26 | 0.06 |
| | 512 | 0.26 | 0.59 | **0.61** | 0.27 | 0.07 |
| | 1024 | 0.48 | 0.53 | 0.49 | 0.32 | 0.06 |
| seq / unrelated (direct64 0.42) | 512 | 0.80 | 0.93 | 0.98 | 0.99 | 0.77 |

**Readings (hypotheses).**
1. **Neither falsifier fired.**
   - There is an interior sparsity optimum near k/M = 1/8, at every M ≥ 256 and for both rules on the structured
     family.
   - Too sparse (1/32) carries too few active units; too dense (1/4 and up) loses separation.
   - The dense column is nearly flat in M (hebbcov structured 0.25 → 0.46) while the sparse optimum climbs to 0.95.
     Sparsity, not unit count, again.
2. **Capacity with separation scales with M.** hebbcov holds 16 structured items at 0.95 with M = 1024, k = 128.
3. **Sequential slow EP saturates, then worsens at M = 1024** (0.61 → 0.49).
   - A likely cause is the η scaling rule (η ∝ 1/(k−1)): at k = 128 each episode moves little and capture stops early,
     leaving shallow memories (§9). Not tested.
   - Error-driven sequential learning without replay stays well below the Hebbian-reference capacity at 16 items.
4. **Design numbers for v0.9's separation stage:** an expansion of 8–16× the input with k/M ≈ 1/8. A slow store needs
   either a mean-subtracted Hebbian consolidation or replay to approach that capacity.

## 9. Replay without an oracle (`sep_replay.py`; `sep_replay.log`, `sep_replay.json`)

**Question.** §6-7's rehearsal replayed the TRUE earlier patterns. What can an organism do with only its own
resources?

**Setup.**
- The world is noisy: each presentation is φ plus von Mises (κ 4) jitter per site. The free phase starts from a cue of
  that observation, and the nudge target is its code.
- Arms (one replay episode per new-item episode, cost counted):
  - **seq:** no replay;
  - **oracle:** clean patterns;
  - **archive_literal:** a stored noisy observation;
  - **archive_proto:** the circular mean of a block's stored observations;
  - **generative:** dreams, i.e. settle random inputs and keep high-recurrent-energy states;
  - **unlearn:** Crick–Mitchison anti-Hebbian on the state reached from noise.
- Codes: dg256 and dense256. 8 items, 4 seeds.
- **Amendment before the full run, disclosed in the file:** the unlearn arm was added after the smoke run showed junk
  dreams alongside a high identity.

**Results.** Identity after 8 items, mean [range] over 4 seeds. Chance is 0.125.

| Arm | dg256 structured | dense256 structured | dg256 unrelated | dense256 unrelated |
|---|---|---|---|---|
| seq | **0.73** [0.66–0.78] | 0.20 | 0.97 | 0.80 |
| oracle | 0.79 | 0.66 | 0.97 | 0.96 |
| archive_literal | 0.70 | 0.51 | 0.95 | 0.95 |
| archive_proto | 0.67 [0.38–0.81] | 0.54 | 0.96 | 0.97 |
| generative (dreams) | 0.49 [0.16–0.72] | 0.44 | 0.95 | 0.91 |
| unlearn | 0.67 | 0.25 | 0.97 | 0.92 |

**Readings (hypotheses).**
1. **With separation, replay is nearly unnecessary at this load.**
   - dg256 with plain sequential learning (0.73) beats every replay source the organism could actually have. Only the
     oracle edges it (0.79).
   - Falsifier 1 fired for dg256: archive_proto (0.67) is no better than seq.
   - The prediction "oracle ≥ proto > literal > seq" holds only for the dense code: 0.66 > 0.54 > 0.51 > 0.20.
2. **Without separation, the organism's own archive recovers most of the oracle's value:** dense structured goes from
   0.20 to 0.51–0.54, against the oracle's 0.66. On unrelated items the archive matches the oracle. Prototype ≈
   literal.
3. **Dreaming from noise fails in an EP-learned store, because EP memories are SHALLOW.**
   - Error-driven learning stops once cued recall works.
   - The mean field on a stored item's active units is 0.26–0.28, against 1.0–1.8 for a hebbcov store.
   - A 70% cue finds these memories; a random start does not. Genuine dreams: 0/24 in dg256 and about 1/21 in dense256.
   - The same random-start settles reach real items 10–24/24 times in a hebbcov store.
   - Replaying junk dreams HURTS the separated code (0.49 vs 0.73) and helps the dense one (0.44 vs 0.20). The mechanism
     is unresolved.
4. **Unlearning alone does little.** It unlearned only spurious states (0% real items), and moved identity by
   −0.06 (dg) and +0.05 (dense). The smoke-run hypothesis that unlearning rescues individuals is NOT supported.
5. **Noisy experience did not hurt, and may help.**
   - dg256 seq in this noisy world (0.73) is above §7's clean-world seq (0.55). dense seq: 0.20 vs 0.12.
   - That comparison crosses probes (only the presentation noise differs). Treat it as a lead: noise may act as a
     regularizer.
6. **For the organism:**
   - Separation first.
   - Replay from the literal archive where codes still overlap.
   - Free recall ("dreaming") needs DEEP attractors. That suggests a consolidation step that deepens what EP captured
     shallowly, a candidate role for the slow store.

## 10. Growth of expansion units (`sep_growth.py`; `sep_growth.log`, `sep_growth.json`)

**Canon context.** GROWTH_DIFFERENTIATION_PREREG (2026-07-08) ended GROWTH-HELPS-BUT-DOF-ONLY. It was relabelled
GROWTH-HELPS(coarse)/PLACEMENT-UNRESOLVED (ERRATA 2026-07-09): the ruler was quantized at 0.0625, and a finer ruler had
placement ahead in 3/3 seeds.

**Same discipline here:**
- collision-spawn vs UNIFORM growth with a matched count (asserted);
- scored on a HELD-OUT family the spawn rule never saw;
- finer rulers: identity over 32 cued recalls, distinctive recall, continuous code overlap;
- 8 seeds with paired signs.

**Setup.**
- The encoder starts at 128 random rows, with k = 0.1 M.
- Family A is presented for 3 noisy passes.
- On a code collision with another A item (overlap > 0.15), 8 rows are spawned on the new item's distinctive support
  (sites differing from the collider by > π/3). This is the canon §2b rule "couple to one member's support".
- Budget M ≤ 256. All seeds reached 256 in 16 events.
- Controls: uniform_sparse (8 random sites, random phases, same norm) and uniform_dense (Gaussian rows).
- Scoring: hebbcov storage.
- Worlds:
  - **lawful:** every family's items differ on the same 16 feature sites V;
  - **structured:** each item re-draws random sites.

**Prediction (before running):**
- In-sample: spawn > uniform.
- Held-out: spawn > uniform ONLY in the lawful world.

**Falsifiers:**
- lawful held-out spawn ≤ uniform_sparse;
- in-sample spawn ≤ uniform_sparse.

**Results.** Identity, mean over 8 seeds.

| World | Split | fixed128 | uniform_dense | uniform_sparse | spawn | spawn − uniform_sparse |
|---|---|---|---|---|---|---|
| lawful | A in-sample | 0.30 | 0.54 | 0.53 | **0.87** | +0.34 (8/8 seeds) |
| lawful | **B held-out** | 0.29 | 0.50 | 0.53 | **0.77** | **+0.24 (8/8)**; distinctive +0.24 (8/8) |
| structured | A in-sample | 0.53 | 0.78 | 0.80 | **0.93** | +0.13 (8/8) |
| structured | B held-out | 0.61 | 0.81 | 0.84 | 0.84 | +0.004 (3/8 positive, 2 tied): NULL |

- Code overlap on held-out B: in the lawful world, spawn 0.30 vs uniform 0.41; in the structured world, 0.23 vs 0.24.

**Readings (hypotheses).**
1. **The prediction held and neither falsifier fired.**
   - Growth itself buys capacity: uniform beats fixed by +0.2–0.3 everywhere, the canon's GROWTH-HELPS.
   - Collision-directed PLACEMENT always helps the items it was grown on.
   - It GENERALIZES to unseen similar items only when the world is lawful, i.e. when variation lives on shared axes.
2. **This resolves PLACEMENT-UNRESOLVED in this toy, and explains why the canon rig could not resolve it.** Placement
   is invisible on held-out items in a world without shared axes of variation.
3. **Integrity checks:**
   - An independent read-only referee (Sonnet) found no truth leakage and no measurement bug.
   - It reproduced the per-seed spread. The 1-seed smoke result (structured held-out +0.156) is sampling noise:
     another seed shows the mirror image, −0.156.
   - Spawned and control rows have identical norm and support.
4. **For the organism:** grow separation units where memories collide. The gain transfers to new experience in
   proportion to how lawful the world is. This is §5's lawful-world condition, now for separation.
