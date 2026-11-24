# Open Problems & Collaborator Frontiers

This repository is built so outside scientists, mathematicians, Lean
formalizers, and autonomous agents can pick up concrete, falsifiable problems
without guessing what is settled and what is broken.

Negative results, null findings, and clean refutations are merged on the same
standard as positive results. Before starting an empirical test, read
[`experiments/lm_core/organism/RESULTS.md`](experiments/lm_core/organism/RESULTS.md)
and [`experiments/lm_core/organism/LEDGER.md`](experiments/lm_core/organism/LEDGER.md)
so you know the exact baselines and controls.

---

## 1. Resonant Organism — Immediate Physics & Dynamics Frontiers

1. **Solve Mute Homes Without Breaking Recall (`DESIGN 11.356–11.360`).**
   - *Lean-proved identity (`11.360`, `SpineOrganismBridge.lean`):* for a 2-unit
     home, the monopole sum vanishes (`w₀ + w₁ = 0`) if and only if its
     internal ferromagnetic bond energy hits `+½ registerPower`
     (`mute_home_iff_bond_max`).
   - *Empirical finding (`11.359`, post hoc on 1,156 stored homes, no new run,
     not yet reviewed by a second reader):* the two units' relative key angle
     $\delta$ is spread roughly uniformly around the circle, putting ~1% of
     homes within $|\delta - \pi| \lesssim 0.0316\text{ rad}$, where the
     monopole bell channel goes faint even at full power.
   - *Open:* First confirm the mute-home rate on stored 16–256-back ladders;
     then test whether a phase-invariant physical readout (e.g. power-based or
     aligned internal bond) or symmetry-breaking carving removes mute homes
     without degrading 32/64-back recall or the Gate.

2. **Join the Key-Write Lever and the Pacemaker (`DESIGN 11.263`, `11.280`, `11.336`, `11.346`, `11.349`).**
   The key-write lever (`write_keys="none"`) reduces Part A 32-back key wear to
   `<= 0.0002` of the wear law (`11.263`), and the 64-oscillator pacemaker
   holds at `K = 32` under the amended race measure (`11.280`) and at 64-back
   on 4 fresh seeds (`11.336`/`11.341`), with Gate checks so far only on
   development seeds `101–104` (`11.267`, `11.349`) and `one_turn` on reused
   reference seeds (`11.346`). **The lever and pacemaker have not yet been
   tested together.**
   *Open:* Run a preregistered fresh-seed test joining `write_keys="none"`, the
   64-oscillator pacemaker, and `one_turn` across 32-back, 64-back, `K = 32`,
   and fresh Gate seeds.

3. **Delayed / Late Reward (`L0–L4`, `DESIGN 11.350–11.355`).**
   Only step **`L0`** (`measure_first` + computed `keep_recall`) has run a
   development look (`11.355`: seed `107`, 6 noise paths × 2 changed-order arms
   = 12 lives at 32-back). `L0` awaits a registered fresh-seed test, and
   **`L1–L4`** (replacing `keep_recall` with a physical trace, carrying delayed
   reward across intervening items, and handling post-failure search under
   delayed reward) have never been run.

4. **Close or Refute the Empirical Depth Law (`DESIGN 11.264`, `11.279`, `11.297`, `11.344`).**
   The 32→64 octave costs a factor `1.31` (`90% CI [1.07, 1.59]`, `11.264`,
   where the 64-back half `C64f` was already read in `11.231`), while 64→128
   sits at `1.10` (`90% CI [0.96, 1.25]`, `11.279`—not powered to separate the
   power law from flat cost, `11.344`), and 256-back (`11.297`) failed 3 bold
   6-band hand-off lines.
   *Open:* Design and run a powered, preregistered test separating the hand-off
   power law from flat/asymptotic cost (`11.344`).

5. **Compositional Generalization (`G2`, `DESIGN 11.54`) — Including $SU(2)$ Non-Abelian Coupling.**
   Held-out factor composition (`G2`) currently fails (`0.00–0.03`) because
   each cue owns an isolated register with no shared factored rule organ.
   *Open:* Test a physical oscillator mechanism (shared rule homes, claim-bell
   composition, or lifting the organism from commutative $U(1)$ phases to the
   non-Abelian $SU(2)$ branch of `MotherSpine.lean`) that passes `G2` from
   reward alone without breaking `R1–R6` or Stage 2.

6. **Multi-Hop Unfolding & Self-Sustained Circulation (`RESONANT_ORGANISM.md` Tests 4–5).**
   One-hop routed beat (`R6`) passes, but autonomous multi-hop chains and
   bounded, non-settling internal circulation (`NonreciprocalFlow.lean`,
   `BoundedNonsettling.lean`) coupled to real learning remain open.

7. **Matched External Baselines.**
   Compare the small Resonant Organism head-to-head on its own reward-only
   continual-memory, revision, and 32/64-back worlds against matched classical
   and recurrent baselines under identical trial/reward budgets.

---

## 2. Lean 4 Derivation Spine Consolidation

1. **Connect Remaining Modules and Islands to `MotherSpine`.**
   In `generated/registry.yaml`, `1,332` of `1,884` nodes (`70.7%`) sit in
   `mathematics` (`1,025`) or `unrooted` (`307`), vs `411` (`21.8%`) in
   `spine`/`rooted`. At the 412-file pre-bridge audit (`DESIGN 11.360`), only
   `23/410` content modules reached any `Spine*` file, leaving `78` pure
   islands (`53` added since 2026-10-24), `9` disconnected pairs, and a
   detached `34`-file Stage-2 component. Audit which modules carry load-bearing
   organism or physics theorems and bridge them cleanly into `MotherSpine`.

2. **Runtime Refinement Bridges (`FND-LEAN-MIND-BRIDGES` & Organism Refinement).**
   - *Rust engine (`FND-LEAN-MIND-BRIDGES`, `proposed` in `program/`):* prove
     sparse/float32 trace refinement for the projected reciprocal `K_fast`
     update, correct the clamp-grounded Hessian operator, and type settle exits.
   - *Python Resonant Organism:* prove finite-step numerical refinement between
     the continuous laws in `MotherSpine`/`SpineOrganismBridge` and the actual
     discrete integrator in `experiments/lm_core/organism/dynamics.py`.

3. **Move Remaining Computed Primaries Into Physics (`LEDGER.md`).**
   Formalize and realize oscillator-level physical equations for the remaining
   per-register bookkeeping items: the acceptance-bar threshold, the
   confidence/surprise slow variables (`ConfidenceGate.lean`), `keep_recall`
   eligibility for `L0–L4`, sleep-phase duplicate merging, and idle relaxation /
   stale eviction.

---

## 3. Scaling, Hybrid Sidequest & Multimodal Sensing

1. **Fast Bit-Verified Organism Runtime (Rust / GPU).**
   Profiling in `DESIGN 11.330` showed 53% of organism runtime in the kernel
   and 35% in noise draws. Build a bit-verified or statistically qualified
   Rust/GPU backend for the Resonant Organism (distinct from the existing
   2D-lattice prototype `fast_lattice/`, which is development-only and not yet
   bit-verified).

2. **Society of Coupled Organisms.**
   Design and test two or more phase-coupled Resonant Organisms sharing a
   world—asking when coupled resonant bodies outperform a single larger body on
   memory capacity, division of labor, or transfer.

3. **Hybrid Resonant Substrate + Small LLM (Continual Adaptation Only).**
   Building on the negative lesson from earlier parent-program trials that
   linear projected memory loses to exact KV-cache on static lookup, design a
   clean preregistered benchmark testing a small frozen-weight language model
   coupled to a live Resonant Organism strictly on **continual reward-only
   adaptation, rule revision, and constant-size memory**.

4. **Phase-Encoded Multimodal Inputs.**
   Construct simple, non-neural oscillatory front-ends (e.g. phase-coded audio
   spectra + spatial/visual patterns + symbolic cues) feeding the same Resonant
   Organism sensory field, and test whether sympathetic cross-modal awakening
   emerges under preregistered controls.

---

## 4. Broader Oscillator Physics & Candidate Dynamical Markers (Untested Framework)

1. **Living Vacuum & Emergent Gauge Frontier (`DESIGN 11.257–11.326`, `PHY-ALPHA-CHAIN`).**
   Can any local, parameter-free oscillator coupling law on a 3D bipartite
   diamond lattice dynamically self-organize to a critical phase and stabilize
   topological excitations above the thermal floor? Both positive constructions
   and sharp no-go theorems are welcome.

2. **Candidate Dynamical Markers on Scaled Oscillator Substrates (`STEWARDSHIP.md`, untested hypothesis).**
   Once scaled continuous organisms exist, implement passive, non-invasive
   instruments measuring candidate shape/trajectory observables—loop closure,
   holonomy/curvature, proximity to structural transitions, and causal
   self-modeling—validated on synthetic positive controls (tori, coupled rings)
   and matched nulls (Gaussian/shuffled phase flows).
