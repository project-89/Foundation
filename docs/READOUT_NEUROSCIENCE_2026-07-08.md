# R3 — Neuroscience of Population Readout: How the Brain Converts Continuous Activity into Discrete Output

*2026-07-08. Literature synthesis + mapping onto the Living Mind readout/Mouth frontier. No new
experiments run here — this is a reading, tiered STANDARD-lit (published, external, taken from
training knowledge and cross-checked by web search where noted) vs OUR-MAPPING (how it bears on our
architecture, always labeled HYPOTHESIS unless we have a measured verdict on file). Every internal
citation below was re-read on disk before being cited (INTEGRITY SCAR discipline); every external
citation was checked against a live search this session (dates/journals/DOIs as returned; treat as
best-effort bibliographic accuracy, not a guarantee against the search engine's own errors).*

**Discipline note (per orchestrator brief):** this doc is a new file; it does not touch
`experiments/ep_kuramoto/rolling_ep.py` or `docs/ROLLING_EP_PREREG_2026-07-08.md`, both of which are
being live-edited by another agent this session and were only *read*, never written, to source the
citations in §5.

---

## 0. The question

A population of continuously-varying units (firing rates, membrane phases, whatever the substrate's
native variable is) has to become a **discrete symbol**: a word, a saccade target, a lever press, a
binary choice. This is exactly our problem — the Living Mind's phase-oscillator lattice settles to a
continuous state $\theta^*$, and something has to turn that into a token. The brain solved this problem
long before anyone built a Kuramoto lattice, and it did not solve it by reading off a population
*mean*. Four literatures below give four different mechanisms; a fifth line asks why the naive
mean-readout the brain (mostly) doesn't use is the wrong tool, which is the same question our own
cancellation theorem asks of `last_phase_delta`.

---

## 1. The motor-cortex population vector (Georgopoulos) — discrete act from a population mean

**STANDARD-lit.** Georgopoulos, Schwartz & Kettner, "Neuronal Population Coding of Movement
Direction," *Science* 233(4771):1416–1419 (1986); extended in Georgopoulos, Kettner & Schwartz,
"Primate motor cortex and free arm movements to visual targets in three-dimensional space. II. Coding
of the direction of movement by a neuronal population," *J. Neurosci.* 8(8) (1988). Individual M1
neurons are broadly cosine-tuned to reach direction — no single neuron encodes direction precisely —
but the **vector sum** of each neuron's preferred-direction unit vector, weighted by its firing rate,
points accurately along the executed reach direction. This is the textbook case of a discrete motor
act extracted from a population by a *linear, weighted-mean* readout.

Caveat carried in the literature itself: Georgopoulos's own population-vector readout has been
challenged as possibly an "epiphenomenon" rather than the code the brain itself uses downstream (see
the population-vector-critique literature, e.g. the ResearchGate-indexed "Population vectors and motor
cortex: neural coding or epiphenomenon?"). The mean-readout is a **decoder that works**, not proof that
downstream motor circuits literally compute a vector sum.

**OUR-MAPPING [HYPOTHESIS].** The population vector is the closest existing biological analogue to a
*linear readout on a coherent population*, and it is telling that it works specifically because M1
activity is **narrowly, unimodally tuned around the executed direction** at the moment of readout — i.e.
the population is already in a near-consensus (low-circular-variance) state by the time the vector sum
is taken. This is analogous to reading `last_phase_delta` (or a mean phase) off our lattice only
*after* it has committed to a synchronized cluster — which is close to what our Mouth already attempts.
The Georgopoulos case is reassuring in one sense (mean-readout of a synchronized population is a real,
validated brain mechanism) and a warning in another: it works in a low-entropy regime (a small number of
possible reach directions, strong unimodal tuning), which is a much easier separation problem than
picking a discrete *token* out of a combinatorially large vocabulary from a population that is not
narrowly tuned around it. The failure mode our indictment (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:130`,
row 18: 2-layer MLP on `last_phase_delta`, HYPOTHESIS-bottleneck, 0.510 win rate) may be diagnosing is
exactly this scale mismatch — a mean-style readout ported from a low-cardinality decision (reach
direction, ~360°) onto a high-cardinality one (vocabulary tokens) without the narrow-tuning precondition
that makes the population vector work in motor cortex.

---

## 2. Phase-of-firing / phase codes — theta phase precession

**STANDARD-lit.** O'Keefe & Recce, "Phase relationship between hippocampal place units and the EEG
theta rhythm," *Hippocampus* 3(3):317–330 (1993). As a rat runs through a place cell's firing field, the
cell's spikes occur at progressively **earlier phases** of the ongoing hippocampal theta oscillation on
each successive cycle — phase correlates with distance-into-field, not with time or firing rate alone.
Later work (e.g. Skaggs et al. 1996, *Hippocampus* 6(2):149–172, "Theta phase precession in hippocampal
neuronal populations and the compression of temporal sequences") showed this compresses behavioral-
timescale sequences (seconds) into theta-cycle-scale sequences (~120 ms), giving downstream circuits
access to an ordered replay of upcoming positions within a single oscillation cycle.

The key structural fact: information here is carried **not by rate, but by timing relative to a
population-wide oscillatory reference** — the phase code is a second, independent coding channel
layered on top of the rate code, and it is specifically the oscillation (theta) that supplies the clock
against which "when" is measured.

**OUR-MAPPING [HYPOTHESIS].** This is the most direct biological precedent for a **phase-lattice
readout as such** — the brain already runs a working example of "position in a population's phase
relative to a reference oscillation carries information a rate/mean readout would discard." Two
implications for us:

1. Our `last_phase_delta` readout throws away exactly the kind of information phase precession proves
   is usable: not the phase itself, but the phase **relative to a moving reference** (here, the
   theta cycle; in our lattice, potentially the mean-field phase $\bar\theta$ or a slow envelope). A
   readout keyed on raw phase or phase-difference-from-mean, sampled *within* the theta (settle) cycle
   rather than only at its endpoint, is untested by us and is the literature's clearest positive
   existence proof that phase-relative-to-oscillation readout works in a real nervous system.
2. Phase precession is a **sequence-compression** mechanism — an entire upcoming trajectory is
   telescoped into one cycle. Our own settle-timecourse result (`38d8d39`,
   `docs/STATE.md:core routing matrix row 7`: info present and routable at the *input drive*, d′=10.85,
   but absent from the L1 reservoir at every settle depth) is structurally the mirror image: the
   information exists at one end of a temporal process (theta cycle in the brain, settle drive in ours)
   and the question is whether it is preserved, compressed, or lost by the time a downstream reader
   samples it. Phase precession is the brain's demonstration that this transfer *can* be lossless and
   even information-*amplifying* (compression, not cancellation) when the readout is phase-relative
   rather than mean/rate-based. This is a HYPOTHESIS-tier lead for the next readout redesign, not a
   result — we have not run a phase-relative-to-reference readout probe.

---

## 3. Attractor decision-making — settle-to-a-basin as the choice

**STANDARD-lit.** Wang, "Probabilistic Decision Making by Slow Reverberation in Cortical Circuits,"
*Neuron* 36(5):955–968 (2002); reviewed in Wang, "Decision Making in Recurrent Neuronal Circuits,"
*Neuron* 60(2):215–234 (2008). A biophysically constrained recurrent network with slow NMDA-mediated
reverberatory excitation and feedback inhibition implements a **winner-take-all attractor**: two
competing neural populations, each ramping activity in favor of one of two choices, race until one
population's activity attractor captures the state and the other is suppressed. The discrete decision
**is** the attractor basin the network falls into: there is no separate "readout" step distinct from
the settling dynamics itself — the basin identity *is* the choice.

Separately, ring/continuous attractor models (Zhang, "Representation of spatial orientation by the
intrinsic dynamics of the head-direction cell ensemble: a theory," *J. Neurosci.* 16(6):2112–2126,
1996) show the same basin-identity-is-the-readout principle for a continuous variable (heading angle):
local excitation + surround inhibition ("Mexican hat" coupling) collapses population activity to a
single bump whose *location* on the ring, not a separate decoding stage, is the represented value.

**OUR-MAPPING [HYPOTHESIS, directly load-bearing].** This is the single closest biological match to
our architecture's actual mechanics, closer than the population vector or the phase code, because our
substrate is *also* a coupled-oscillator/attractor medium that is read out **after settling**
(`KuramotoFlowGlobal.lean:338`, ω-limit ⊆ {∇H=0}, PROVEN-KERNEL, unconditional convergence to
phase-locked modes). The attractor-decision literature says: **the discrete output should be read as
"which basin," not "what is the mean state within whichever basin was reached."** Our current Mouth
(2-layer MLP on `last_phase_delta`) is closer to the latter — it reads a scalar feature of the settled
state, not a basin-identity classification. This reframes the bottleneck: if our lattice's basin
structure at settle time is high-multiplicity (many microscopically different settle configurations map
to "the same" intended token) and our readout is sensitive to which microstate was reached rather than
which basin it belongs to, that is a textbook attractor-decision failure mode the Wang/Zhang models
avoid by construction (their readout literally *is* "which population won," a discrete, basin-level
quantity, not a continuous functional of the winning population's exact rate).

This also connects directly to two of our own frozen verdicts: `SUBSTRATE-NOT-READOUT` (`9b9b6d9`,
best *structured* readout of a static settle misses margin by Δ+0.036≪0.15,
`docs/HANDOFF_JUDGMENT_2026-07-06.md:253-254`) and the routing-matrix thesis that "the medium is a
memory MEDIUM, not a wire" (`docs/STATE.md`, ★ LATEST). Both are consistent with: **our lattice may not
yet be organized into well-separated, low-multiplicity basins at the token level** — i.e. the attractor
structure the Wang/Zhang readout exploits (few, deep, well-separated basins, one per discrete output)
may simply not exist yet in our trained coupling $K$, which would make *any* readout — structured,
manifold-aware, or otherwise — under-informative at L1, matching `DG-FAILS-INFO-ABSENT` (`062cd39`: even
the *supervised* upper bound cannot lift d′ off ~1.0, `docs/HANDOFF_JUDGMENT_2026-07-06.md:247`). This
is a testable reframe of the readout problem as possibly a **basin-formation** problem upstream of the
readout, not (only) a readout-architecture problem — flagged here as a candidate next probe, not
claimed as a result.

---

## 4. The readout neuron / perceptron-from-a-reservoir (liquid-state machine)

**STANDARD-lit.** Maass, Natschläger & Markram, "Real-Time Computing Without Stable States: A New
Framework for Neural Computation Based on Perturbations," *Neural Computation* 14(11):2531–2560
(2002). Reviewed for the cortical/biological interpretation in Buonomano & Maass, "State-Dependent
Computations: Spatiotemporal Processing in Cortical Networks," *Nature Reviews Neuroscience*
10(2):113–125 (2009).

The liquid state machine (LSM) framework formalizes exactly our situation: a recurrent, generally
untrained, high-dimensional dynamical "liquid" (reservoir) is driven by an input stream; a **separate,
simple (in the canonical formulation, linear) readout is trained** to map the liquid's instantaneous or
time-windowed state to the desired output, at potentially many different readout times, for many
different tasks, off the *same* liquid. Crucially the liquid itself is never required to reach a stable
attractor — computation happens in **transient trajectories**, and the framework's foundational claim is
that stability at the reservoir level is not required for computational richness, only for the *readout*
to be well-defined and separable.

The formal engine behind this is two named, jointly necessary properties (per the follow-on LSM
analysis literature, e.g. the *separation-property* papers building on Maass et al., such as Legenstein
& Maass, "Edge of Chaos and Prediction of Computational Performance for Neural Circuit Models," and
subsequent "Use of the separation property to derive Liquid State Machines with enhanced classification
performance," *Neurocomputing* 2013):

- **Separation property (SP)** — a property *of the liquid*: sufficiently different input
  histories/streams must drive the liquid to sufficiently different (separable) high-dimensional
  states. This is what the recurrent, nonlinear, high-dimensional dynamics buys — it is a **kernel
  expansion** in the SVM sense: project a low-dimensional, temporally entangled input into a
  high-dimensional space where classes that were not linearly separable in input space become
  linearly separable in liquid-state space.
- **Approximation property (AP)** — a property *of the readout class*: given a separated
  representation, is the readout function class (in the canonical case, linear-threshold units) rich
  enough to implement the needed input-output map on top of it? Both properties are individually
  necessary and neither alone suffices — separation without a sufficiently expressive but still trained
  (not hand-designed) readout is wasted, and a rich readout on a non-separating liquid has nothing
  distinct to read.

The reservoir needs no task-specific tuning; **all of the task-specific learning is concentrated in the
readout weights.** Biologically, Buonomano & Maass frame this as the working model for how cortex can
support many different tasks off one recurrently-connected local circuit: the circuit supplies a
generic, rich, separating substrate; a comparatively simple, fast-learning downstream readout
(hypothesized to correspond to plastic synapses onto downstream/readout neurons) specializes per task.

**OUR-MAPPING [HYPOTHESIS — this is the closest formal analogue to our own architecture, and the most
actionable import].** Our substrate — the fixed-K Kuramoto lattice settling under EP — **is a liquid
state machine almost by definition**: a recurrent, non-task-specific medium (the reservoir/liquid) with
a trained linear-ish readout (the 2-layer MLP Mouth) bolted on top. This gives us a *precise, formal
vocabulary for diagnosing the bottleneck*, and it sharpens the question considerably: **is our failure a
separation-property failure (the liquid, at settle time, does not put different intended-tokens into
separable regions of state space) or an approximation-property failure (the liquid separates them fine,
but our 2-layer MLP readout class is the wrong function class to exploit the separation)?**

This maps cleanly onto our existing frozen evidence and *disambiguates* between two of our verdicts that
otherwise look like they're saying the same thing:

- `DG-FAILS-INFO-ABSENT` (`062cd39`) is, in LSM terms, a **separation-property failure test**: it used
  the strongest possible readout — a *supervised*, discriminatively-trained encoder (LDA, an explicit
  attempt to maximize AP) — and still could not lift d′ off ~1.0. In LSM language: even with AP
  maximized (by construction — LDA is close to an optimal linear discriminant given the data), d′ stayed
  at chance-adjacent, which under the LSM framework's own logic means the liquid state itself is **not
  separating** the relevant classes at L1 — an SP failure, not an AP failure. This is a stronger and more
  specific statement than "the readout is the bottleneck": it says the *liquid* is the bottleneck, and
  the readout is exonerated (within the tested function class, which does not itself imply no
  readout could ever work, only that the ones tried, up to and including a supervised upper bound,
  could not).
- The rolling-EP smoke result (`experiments/ep_kuramoto/rolling_ep.py:571-575`, read-only, committed
  `e9b33aa`; see §5 below for the exact numbers and honesty caveats) is closer to an **AP-side**
  signature: an MLP head trained directly on the substrate state reads substantially above the
  substrate's own emergent decode. That is consistent with SP being at least partially satisfied (there
  is more separable information present than the emergent pathway extracts) but the *emergent*,
  substrate-native decode mechanism under-using it — an AP-shaped gap layered on top of, or instead of,
  an SP-shaped one, and the two verdicts should not be treated as redundant.

The other half of the LSM lesson, less discussed in our docs so far: **in the biological framing, the
liquid is explicitly not required to be at a stable attractor, and SP is evaluated over the whole
transient trajectory, not just an endpoint.** Our current readout (`last_phase_delta` at settle
end, or the rolling-EP q3 emergent decode at roll end) samples the liquid/substrate at (or near) one
timepoint. The LSM formalism's SP is a property of the reservoir's **state at the readout time given the
full input history**, and there is no requirement in the theory that the *most separable* readout time
is the settle endpoint. This is consistent with, and gives a formal name to, our own settle-timecourse
finding (`38d8d39`: info present at drive, absent from reservoir at *every* settle depth tested — i.e.
we already checked multiple readout times and SP still failed at L1, which is a stronger negative than
"we only checked the wrong timepoint" — but it leaves open whether SP could be rescued by reading a
*different quantity* of the liquid state (e.g. phase-relative-to-reference per §2, or a manifold
coordinate per WORLD_I / `reference_l0_manifold_world_i`) rather than a different *time*.

**The one clean, literature-licensed thing we have not yet tried and should name explicitly:** the LSM
formalism's readout is canonically linear (or linear-threshold) precisely *because* all the nonlinear
work is supposed to already be done by the liquid via SP — a nonlinear readout (our 2-layer MLP) is, in
LSM terms, evidence we suspect SP is not fully satisfied and are trying to compensate for it in the
readout, which the framework predicts will be a losing trade if SP is genuinely absent (no readout
function class, however expressive, recovers information that was never separated). This gives a
falsifiable frame for future work: **fit a strictly linear readout and compare to the 2-layer MLP's
0.510 win-rate result** (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:130`); if linear ≈ MLP, that is
evidence the deficit is SP (liquid-side), consistent with `DG-FAILS-INFO-ABSENT`; if MLP ≫ linear, that
is evidence of genuine AP-side headroom the current Mouth is only partially exploiting. This is proposed
here as a candidate cheap next probe, not run.

---

## 5. How the brain avoids "cancellation" — sparse/local readout vs. global mean

This is the piece most directly relevant to our own **first-principles cancellation theorem**
(`docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:34-35`, S2 at line 2209: "the cancellation theorem:
attention-asymmetry and EP-hostility are the same object," DERIVED — a global-mean-style readout
provably cannot express the asymmetric, content-dependent routing that discrete symbol selection out of
a large vocabulary needs, because that asymmetry cannot live inside a single scalar energy the way a
symmetric coupling can).

**STANDARD-lit.** Averbeck, Latham & Pouget, "Neural Correlations, Population Coding and Computation,"
*Nature Reviews Neuroscience* 7(5):358–366 (2006). The central result relevant here: correlated
(shared) trial-to-trial noise across a population can be **catastrophic for a global mean/pooled
readout** — if noise correlations align with the signal direction in population-activity space, pooling
(averaging) across the whole population does *not* average the noise away, because the noise has the
same geometric structure as the signal ("information-limiting correlations"). A large, unstructured
population mean is precisely the failure mode: it does not distinguish signal-aligned correlated noise
from a genuine population-level signal, and can wash out or corrupt fine discriminations that a more
selective readout would preserve.

The complementary positive result is Rigotti, Barak, Warden, Wang, Daw, Miller & Fusi, "The Importance
of Mixed Selectivity in Complex Cognitive Tasks," *Nature* 497(7451):585–590 (2013): PFC neurons with
**mixed, heterogeneous, non-linear selectivity** to combinations of task variables provide a
*high-dimensional* representation from which a **simple (linear) but well-chosen, sparse-weighted
readout** can implement many different input-output mappings, whereas neurons with only "pure,"
homogeneous single-variable selectivity cannot support this — the representational dimensionality of
the *population*, not the tuning purity of individual cells, is what makes flexible discrete readout
possible. This is the population-coding cousin of the LSM's separation property (§4): high-dimensional,
mixed, heterogeneous population geometry is what makes many different linear readouts simultaneously
implementable off one substrate.

Put together, the brain's answer to "how do you avoid cancellation" is **not** "use a smarter global
pooling rule" — it is: (a) keep the population representation high-dimensional and heterogeneously
(mixed-selectivity) tuned so that different task-relevant directions in state space are geometrically
separated (the Rigotti/Fusi mechanism, structurally = LSM separation property), and (b) read out with
weights that are **sparse and selective**, picking out the population directions that carry the signal
and are orthogonal to the correlated-noise directions, rather than pooling everything with a flat/mean
weighting that is blind to which directions are signal vs. noise (the Averbeck/Latham/Pouget lesson).
The two mechanisms are the same solution seen from the geometry side (Rigotti/Fusi: make more separable
directions exist) and the readout side (Averbeck et al.: don't destroy the separation you have by
averaging across it).

**OUR-MAPPING [HYPOTHESIS, tightly coupled to the cancellation theorem].** This is direct outside
confirmation, from a completely different formalism (rate-coding population geometry, not phase
oscillators), of the structural claim already DERIVED in our own cancellation theorem: a
**symmetric/global/mean-style readout is not merely suboptimal but structurally blind** to exactly the
asymmetric, content-selective information a discrete-token decision needs, whether the underlying
substrate is a spiking population with correlated noise (Averbeck et al.) or our coupling-energy
lattice whose readout is provably restricted to what a symmetric energy can express (S2). The brain's
two-part fix — **high-dimensional mixed-selectivity geometry** upstream + **sparse, direction-selective
weights** in the readout, not a flat mean — gives a concrete, literature-backed shape for what the
"fast, non-gradient, content-dependent overlay" our own two-timescale-architecture argument already
concludes is *forced* (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:2317,2460`) should look like: not just
"any nonlinear readout," but specifically one with **sparse, selective weighting onto a
high-dimensional, mixed (not just phase-mean) representation of the settled state** — closer in spirit
to a sparse linear-threshold readout on an expanded/kernelized state (LSM-style, §4) than to the current
2-layer dense MLP on the single scalar `last_phase_delta`.

**Numbers from the live rolling-EP smoke test, cited with an explicit disclosure caveat.** Per this
task's brief and confirmed by reading (read-only) `experiments/ep_kuramoto/rolling_ep.py:571-575`
(build-time disclosure comment, committed at `e9b33aa`): build-time probes found the exact-gradient BPTT
ceiling caps at approximately 0.6–0.7 accuracy on the rolling-EP toy grammar, and specifically "the MLP
head reads 0.825 at Δ=1 where emergent decode reads 0.70" — i.e. a dense MLP trained directly on
substrate state outperforms the substrate's own native/emergent decode pathway at the same task and
gap. This is the third independent line of evidence (after `DG-FAILS-INFO-ABSENT` and
`SUBSTRATE-NOT-READOUT`) that **information the substrate carries is not the information the current
readout mechanism extracts** — precisely the cancellation-avoidance failure mode Averbeck et al. and
Rigotti et al. describe, now observed a third time from the temporal-credit-assignment angle rather than
the static-routing angle. The orchestrator brief additionally cites an "exact-BPTT ceiling (FD-verified
9.5e-9)" figure; I could not locate this exact numeral (`9.5e-9`) in `rolling_ep.py` or
`docs/ROLLING_EP_PREREG_2026-07-08.md` as of this read (both files are under live edit by another agent
this session per the stated collision, so the number may exist in a state not yet committed, or in a log
not checked here) — I report it as **stated by the task brief, not independently re-verified on disk**,
per the INTEGRITY SCAR rule (never cite what you haven't read). What I *did* verify on disk: the
0.825/0.70 pair and the "~0.6–0.7" BPTT-ceiling language, both at `rolling_ep.py:571-575`, and the
`e9b33aa` commit message itself ("VERDICT HELD by its own INFORMATIVENESS GATE... the reason is THE
READOUT — third independent confirmation").

---

## 6. Synthesis: what each mechanism implies for our readout, ranked by actionability

| # | Mechanism | What it says the readout should do | What it implies is currently missing/wrong in the Mouth |
|---|---|---|---|
| 1 | Population vector (Georgopoulos) | Linear/mean readout works — *given* a narrowly-tuned, low-cardinality, consensus population | Our token vocabulary is high-cardinality and the settled lattice is not obviously narrowly-tuned around one token the way M1 is around one reach direction — a scale mismatch, not just an architecture mismatch |
| 2 | Phase precession (O'Keefe/Recce) | Read phase **relative to a moving reference**, not raw phase/rate, and read it across the cycle, not only at the end | We read `last_phase_delta` at (or near) settle end; a reference-relative, within-settle-cycle readout is untested |
| 3 | Attractor decision (Wang, Zhang) | The discrete output is **which basin** was reached, not a continuous functional of the winning state | Our readout is closer to "functional of the settled state" than "basin-identity classifier"; may be masking a prior, more basic problem — the basins may not yet be well-separated at the token level |
| 4 | Liquid-state machine (Maass; Buonomano & Maass) | Decompose the failure into **separation** (liquid/substrate) vs. **approximation** (readout class); a nonlinear readout is a tell that SP is suspected absent | `DG-FAILS-INFO-ABSENT` reads as an SP failure (even a supervised upper-bound readout fails); the rolling-EP MLP-vs-emergent gap (0.825 vs 0.70) reads as an AP-shaped residual on top of that — the two verdicts are not redundant, they diagnose different halves of the SP/AP split |
| 5 | Cancellation avoidance (Averbeck/Latham/Pouget; Rigotti/Fusi) | **High-dimensional, mixed-selectivity geometry** + **sparse, direction-selective (not flat/mean) readout weights** | Direct outside confirmation of our own DERIVED cancellation theorem; the Mouth is a dense (not sparse-selective) readout on a low-dimensional scalar feature, structurally the thing both literatures independently identify as the failure mode |

**The single most actionable import, per the brief's instruction to dig into the separation
property:** the LSM's SP/AP split (§4) gives us a **falsifiable disambiguation test we do not yet have
on file** — fit a linear readout alongside the existing 2-layer MLP and compare. If they tie, the
deficit is upstream (separation/substrate, matching `DG-FAILS-INFO-ABSENT`); if the MLP wins clearly,
there is real approximation-side headroom, and the next design move should follow §5's prescription
(sparse, direction-selective, high-dimensional-aware readout) rather than further widening/deepening the
current dense MLP. This is proposed as a candidate next probe; it was not run as part of this literature
task.

---

## 7. Tier summary of everything asserted above

- **STANDARD-lit** (external, published, tiered as ordinary literature citations — not our claims):
  §1 (Georgopoulos 1986/1988), §2 (O'Keefe & Recce 1993; Skaggs et al. 1996), §3 (Wang 2002/2008; Zhang
  1996), §4 (Maass, Natschläger & Markram 2002; Buonomano & Maass 2009; Legenstein & Maass /
  separation-property follow-ons), §5 (Averbeck, Latham & Pouget 2006; Rigotti et al. 2013).
- **OUR-MAPPING [HYPOTHESIS]** throughout §1–6: every "implies for our readout" statement is a proposed
  reframe/lead, not a measured result, unless it explicitly cites a frozen verdict token (e.g.
  `DG-FAILS-INFO-ABSENT`, `SUBSTRATE-NOT-READOUT`, the rolling-EP `e9b33aa` smoke numbers), in which
  case the underlying number is MEASURED (per its own prereg/gate) and only the *neuroscience mapping
  onto it* is HYPOTHESIS.
- **Verified-on-disk internal citations:** `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:34-35,130,193,
  2209,2317,2460` · `docs/STATE.md` (routing matrix table, rows 1–9, and the ★ LATEST section) ·
  `docs/HANDOFF_JUDGMENT_2026-07-06.md:130-135,244-254` · `experiments/ep_kuramoto/rolling_ep.py:
  571-575` (read-only) · commit `e9b33aa` (message read via `git log`).
- **Not independently verified:** the "FD-verified 9.5e-9" exact-BPTT-ceiling figure cited in the task
  brief — reported as stated, flagged as unconfirmed on the files read this session (see §5).
