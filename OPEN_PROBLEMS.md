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

1. **Mute Homes — Confirmatory `unit0_phasor` Rescue (`PASS`) & Remaining Live-Context Boundary (`DESIGN 11.356–11.360`, `d402_mute_home_partB`).**
   - *Lean-proved identity (`11.360`, `SpineOrganismBridge.lean`):* for a 2-unit
     home, the monopole sum vanishes (`w₀ + w₁ = 0`) if and only if its
     internal ferromagnetic bond energy hits `+½ registerPower`
     (`mute_home_iff_bond_max`).
   - *Confirmatory resolution (`d402_mute_home_partB`, `PASS`, Opus 5.5 R1+R2
     upheld):* replacing the monopole readout with the phase-preserving
     single-unit phasor `unit0_phasor` eliminated anti-phase slow-bell collapse
     on fresh seeds (`0/9` OL and `0/11` CL-all collapses vs `7/9` under
     `monopole`) while maintaining Fresh Gate (`n = 16`) and 32-back
     non-inferiority and keeping live $|w_0|$ bounded away from `0`
     (`frac_lt_025 = 0.000000` across all `8` candidate lives).
   - *Remaining scope boundary:* live closed-loop `pos==0` band context homes
     (`B1(i-CL-ctx)`) passed as a defect guard (`0/2`), but because `m = 2 < 3`
     that sub-claim remains withheld as descriptive only; higher-exposure
     live closed-loop replication and multi-depth (64–256-back) checks remain
     open.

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

   **PROVEN (Lean 4) under explicit assumptions.** A
   [directed two-context model](Foundation/Rung0_Substrate/DirectedMultiAttractorLearning.lean)
   learns distinct binary transition probabilities while a detuned oscillator
   pair in each context keeps turning. A triadic sign selects the active
   memory. With exact conditional means, recurrent visits and an initial
   state in the specified disk, squared error falls by a factor of at most
   5/8 per visit. From the smaller disk, switching laws after any finite
   prefix permits renewed convergence without resetting the state.

   **PROVEN (Lean 4) for individual observations.** With recurrent visible
   cues, the learner estimates signed outcomes and eventually recovers the
   predictive grouping when exactly two distinct mean levels occur in the
   admissible interval. Sample means must converge. Pairwise independent,
   identically distributed observations per cue suffice almost surely.
   The update ascends a clamped quadratic capital rooted in the Clifford
   Mother energy. Changes in the observation and the extra bulk maintenance
   enter the [exact work balance](docs/DIRECTED_CONTEXT_HANDOFF.md).

   **PROVEN (Lean 4) for deterministic binary streams.** Without a cue
   list or state count, the minimum consistent history length converges
   whenever a finite deterministic order exists. On an exactly repeating
   stream, after two periods the catalogue keys distinguish all future
   continuations with the minimum state count for an exact autonomous
   deterministic generator. The rotating register alone can lose that
   distinction even when the next bit is correct. The learner receives
   no period. On a return, replay agrees with one local living update.
   The [construction and limits](docs/DIRECTED_CONTEXT_HANDOFF.md#forming-predictive-states-from-a-single-stream)
   include a sharp split price for opposite answers and an obstruction to
   deciding from a quiet prefix when the catalogue is complete.

   **PROVEN (Lean 4) for multi-horizon memory valuation and living CLR gating.**
   In `DirectedMultiAttractorLearning.Valuation`, a horizon-`H` living bank
   lives on one composite Clifford Mother `BondGraph (3*H) (2*H)` (matching
   `JointCoherenceAscent.freeCapital` at unit horizon weights). For arbitrary
   positive encounter weights and admissible profiles, an exact variance-weighted
   split-value law (`sepVal`) separates memories whose immediate next answers
   match when a positively weighted later lag diverges (resolving the `pulse`
   register collision at `H = 2`), caps centered quadratic split value at
   `(min p q / 8) * ∑ γ`, and exhibits a strict collision hierarchy on
   `metronome (H + 2)` for every finite `H ≥ 1` (while `Formation.count_mono`
   proves exact catalogue-size monotonicity across depth increases). Under
   diverging clocks, convergent relative encounter frequencies, and admissible
   limiting means (with `empVal = 0` when a cue has zero visits), the empirical
   live-oscillator valuation converges (almost surely for deterministic clocks
   and per-`(cue, lag)` pairwise-independent, identically distributed
   integrable streams) and recovers post-switch regimes without reset. Coupling
   the empirical surplus through a prescribed physical phase-gap map into a
   living Bessel CLR gate bond (`Spine.clr`, `r > 4`, `0 < 2η < r`, `β > 0`,
   `k₀ > 0`) yields finite-time crossing and eternal persistence above an
   explicit positive floor above slot price, geometric dissolution to zero
   below price, and end-to-end switched-stream crossings in both directions
   without reset. Additive finite-budget allocation
   (`physical_budget_allocation_optimal` for independent splits, requiring
   feasibility plus either a full slot cap or inclusion of every profitable
   split) and `myopic_vs_horizon_witness` separate a genuine budget-1
   myopic-vs-horizon-2 purchase reversal (at `c = 1/256`) from
   independent-gate upward Bessel CLR ignition vs. dissolution and frozen-bond
   immobility on that non-fixed-point transition (at `c = 3/256` from seed
   `1/100`) on deterministic binary `±1` streams.

   **PROVEN (Lean 4) for noisy raw-stream split scoring, driven Adler phase
   locking, and shared-cost CLR competition (three separate constructions).**
   In `DirectedMultiAttractorLearning.Autonomy`:
   (i) Causal raw-stream suffix scoring (`splitScore_causal`,
   `raw_childCell_consistent`, `noisy_tree_consistency`) converges to `sepVal`
   on clipped conditional profiles directly from one unlabelled binary stream
   for a supplied suffix and depth. On `noisyOrder1` (a zero-density
   perturbation of a 50-bit cycle whose one- and two-bit transitions match an
   order-1 law at `±1/5`, unclipped at depths 0–1), exact `Formation.depth`
   diverges while shallow `splitScore` yields an eventual depth-1 greedy
   stopping pattern (`noisy_stream_beats_exact_depth`, disclosing deeper 3-bit
   structure at depth 2 with limiting score `3/100`). Horizon-2 lookahead breaks
   the myopic depth-0 trap on `pulse` (`pulse_horizon_escapes_depth0_trap`),
   while the balanced 12-bit parity cycle `xor12` drives both `H = 1` and
   `H = 2` root `splitScore` to `0` asymptotically while both depth-1 splits
   converge to `1/32` (`hidden_parity_greedy_obstruction`, disclosing clipping
   of `±1/3` to `±1/4` and restricting the obstruction to eventual positive-price
   root decisions at `H ∈ {1, 2}`).
   (ii) Discrete Adler dynamics rooted on `Spine.canonPhaseFlow` at fixed `Kφ`
   (`adler_on_spine`, `adler_locks`, under `r > 4`, `0 < Kφ`, `0 < τ`,
   `2 Kφ τ ≤ 1`, `θ₀ ∈ [0, arccos(2/r)]`, convergent valuation `v → V`, and
   explicit surplus-to-detuning transducer `dynDetune`) lock one-way into
   `Spine.clr` at the live angle `θ_n` (`coupled_phase_clr_on_spine`,
   `coupled_phase_clr_gate`, requiring `0 < η`, `2η < r`, `0 < β`, `0 < k₀`,
   without `arccos` in the bond law and without bond-to-phase `k → Kφ`
   feedback), with phase-slip (`Kφ ≥ 0`, `τ > 0`, `Δω > 2 Kφ`,
   `adler_unlocked_drift`) and anti-aligned fixed-point (`π - arccos a`,
   `adler_unstable_equilibrium`) controls.
   (iii) Shared-cost `Spine.clr` maintenance (`lam_shared = lam₀ + μ ∑_e k_e`,
   `comp_is_spine_clr`, `comp_invariant`) mediates global winner-take-all
   exclusion across any finite candidate family (`0 < η ≤ 1`, `0 < lam₀ < 1/4`,
   `0 < μ`, nonnegative cosines `Real.cos (θ n e) → c e`, positive seeds with
   `∑ k₀ ≤ compCap`, `4 lam₀ < c eStar`, and strict Bessel curvature margin
   `c e < c eStar * (1 - compCap^2 / 4)`), driving weaker individually
   profitable rivals to `0` while `eStar` eventually persists inside
   `[compWinFloor, compCap]` and reverses dominance without reset
   (`comp_winner_takes_all`, `comp_reversible_takeover`). Conversely,
   `comp_abundant_coexistence` (`μ = 0`, `0 < η`, `0 < lam₀ < 1/4`,
   `2 η lam₀ < 1`, nonnegative convergent cosines, positive seeds) yields
   simultaneous persistence of all profitable candidates, and
   `comp_near_tie_coexistence` exhibits an exact stationary coexistence
   equilibrium of strictly ranked profitable rivals inside the excluded Bessel
   curvature band. Two driven cascade witnesses (`unified_autonomous_witness`
   and `comp_switched_takeover_witness`) compose empirical valuation from
   supplied candidate-indexed deterministic `±1` streams → `dynDetune` →
   Adler locking → competitive `Spine.clr` (contrasted with abundant-budget and
   frozen-bond controls; they do not consume raw-stream `splitScore`).

   **Open.** Composing raw-stream candidate discovery (`splitScore`) into
   competitive physical gates, oscillator-driven candidate discovery, reciprocal
   bond-to-phase (`k → Kφ`) feedback, unforced oscillator synthesis of the
   surplus-to-detuning transducer `dynDetune`, non-greedy multi-bit search over
   noisy raw streams (beyond balanced-parity obstructions like `xor12` and
   deeper structure like depth-2 of `base50`), physical multi-slot (`K > 1`)
   competitive equilibria and general near-tie dynamics inside the Bessel
   curvature band, adaptive closed-loop sampling, autonomous multi-hop control,
   and continuous-time barrier-crossing rates remain open.

7. **Matched External Baselines.**
   Compare the small Resonant Organism head-to-head on its own reward-only
   continual-memory, revision, and 32/64-back worlds against matched classical
   and recurrent baselines under identical trial/reward budgets.

---

## 2. Lean 4 Derivation Spine Consolidation

1. **Connect Remaining Modules and Islands to `MotherSpine`.**
   In `generated/registry.yaml` (current registry, 2026-12-26), `2,909` of
   `3,919` nodes (`74.2%`) sit in `mathematics` (`2,599`) or `unrooted` (`310`),
   vs `841` (`21.5%`) in `spine` (`241`) and `rooted` (`600`; including `62`
   Rung-2 rooted). The `40` EFT-interface bridges split `37` rooted + `3`
   mathematics (`36` Rung-2 + `1` Rung-3 rooted; `3` Rung-2 mathematics). The
   `626` `.lean` files include `555` node-bearing files, and Rung-2 has `367`
   nodes across `76` modules. Audit which remaining modules carry load-bearing
   organism, acoustic, GoC/BCI, or physics theorems and bridge them cleanly
   into `MotherSpine`.

   *Historical snapshot (2026-12-05; superseded):* `2,269` of `3,022` nodes
   (`75.1%`) sat in `mathematics` (`1,959`) or `unrooted` (`310`), vs `584`
   (`19.3%`) in `spine` (`144`) and `rooted` (`440`; including `11` `.rooted`
   Rung-2 bridges landed via Modules 46–47, plus `130` `controller` and `39`
   `scaffold`). Across `530` content modules, **181** transitively reached a
   `Primitives`/`Spine*`/`Mother*` module while **147** had zero internal
   `Foundation.*` imports.

2. **Runtime Refinement Bridges (`FND-LEAN-MIND-BRIDGES` & Organism Refinement).**
   - *Rust engine (`FND-LEAN-MIND-BRIDGES`, `proposed` in `program/`):* Tier-2
     finite-Gibbs and projected-pair adapter contracts (`EngineProjectedPairAdapterV2`,
     `FiniteGibbsEPReference`, `EngineRuntimeBridge`) are formally proved,
     while sparse/float32 Rust trace refinement for the projected reciprocal
     `K_fast` update, clamp-grounded Hessian correction, and typed settle exits
     remain open.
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

## 4. Broader Oscillator Physics, Emergent Gravity & Candidate Dynamical Markers

1. **3D/4D Lattice Physics & Emergent Gravity — Candidate Framework Frontiers (`experiments/lattice_physics/`, `EXP-LP-001`–`045`, Modules `28, 29A, 29B, 32–47`, `PHY-ALPHA-CHAIN`).**
   *Honest status: Candidate Framework, NOT "Solved Quantum Gravity." Anchored
   strictly in zero-free-parameter `MotherPrimitive` + `Spine.clr` (`CLR`) +
   `Coherence Capital` + Living Dynamic Vacuum (Nov 2025 `CGAT` retired).*
   - *Explicitly retired (`Tier D`, kept visible):* legacy `1/137.036`
     scalar-BKT derivation (`11.257`, `EXP-LP-033/034/035`), `[H-STIFF]`, rigid
     `334 fm` / `3D×1D` / fixed periodic 4D crystal gravity (`A_4/B_4/F_4`
     `5–34%` graviton birefringence, `EXP-LP-037/042/043`, Module 47), SPARC
     soliton EOS & `cH_0/6` (`EXP-LP-038`), 5D bulk gauge & rep-split Route D′
     (`EXP-LP-040/042`), and classical local hidden-variable Bell models
     (Modules 36 & 40).
   - *Explicit open theoretical problems:*
     1. **Non-perturbative 4D dynamical triangulations phase transition** —
        whether zero-knob `CLR` + `Capital` fluidized living-vacuum ensembles
        (`EXP-LP-045`) exhibit a genuine continuum second-order 4D gravitational
        phase transition at large volume.
     2. **Nonlinear spin-2 diffeomorphism Ward identity right at $\Lambda a \sim 1$** —
        extending the $O((\Lambda_{\text{PV}} a)^2)$ linearized Ward anatomy
        (`EXP-LP-044`) to full nonlinear diffeomorphism covariance at the
        cutoff scale.
     3. **Lorentzian 4D path integral & black-hole entropy** — analytic
        continuation from OS-positive Euclidean dynamics (Module 45/46) and
        microscopic horizon entropy counting.
     4. **Standard Model supertrace $\mathrm{Str}[1] = -62$ & gauge-coupling split** —
        closing matter-content cancellation and electroweak/strong coupling
        splitting from first principles without retired rep-split shortcuts.
   - *Tier A hardware & Tier B observational frontiers:*
     - **Tier A:** physically fabricate and bench-test the 4 watertight
       3D-printable Zero-Kleinman analog-GR acoustic metamaterial `.STL` models
       (`EXP-LP-025`, [`docs/PHASE3_ZERO_KLEINMAN_ANALOG_GR_HARDWARE_SPEC_2026-12-03.md`](docs/PHASE3_ZERO_KLEINMAN_ANALOG_GR_HARDWARE_SPEC_2026-12-03.md)).
     - **Tier B:** continue real-data falsification audits across DESI/Stage-IV
       lensing ($F(K)R$), LIGO O5 (`11.8%` Boltzmann echo window), and LiteBIRD
       (`0.61–0.63` `E=12, N=0` cosmic birefringence). Both positive
       constructions and sharp no-go theorems are welcome.

2. **Candidate Dynamical Markers on Scaled Oscillator Substrates ([stewardship](docs/governance/STEWARDSHIP.md), untested hypothesis).**
   Once scaled continuous organisms exist, implement passive, non-invasive
   instruments measuring candidate shape/trajectory observables—loop closure,
   holonomy/curvature, proximity to structural transitions, and causal
   self-modeling—validated on synthetic positive controls (tori, coupled rings)
   and matched nulls (Gaussian/shuffled phase flows).
