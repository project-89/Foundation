# Learning in the loop: a thermodynamic test of an oscillator mind

*Design draft, 2026-09-22. Not registered and not preregistered. Written for Michael to amend before any
`researchctl register`. Sources are listed at the end; every repo anchor below was opened when drafting.*

## 0. The claim

**In the program's words.** A living Kuramoto body, with no digital learner anywhere, earns
*predictive* coherence capital only by exporting entropy. It keeps doing so across a growing
curriculum (A, then B, then revise A′) without paying again for what it already holds.

**In standard words.** Take a noisy (T > 0), overdamped phase-oscillator network. Train its couplings
K online by a rule that is local in space and time, using only its own settled statistics. Then:

1. it acquires held-out predictive information ΔI_pred (in bits) about a structured, noisy world;
2. ΔI_pred never exceeds its total entropy production ΔS_tot = Q/T + ΔS_sys (the Goldt–Seifert bound);
3. its learning efficiency η = ΔI_pred / ΔS_tot beats a control that dissipates the same heat;
4. retaining task A while learning task B costs less dissipation than relearning A.

The experiment is built so that each clause can fail independently.

## 1. Why this experiment, and why now

- **The learner stays physical.** Every run since 2026-09-20 used a digital learner, with the
  oscillator as readout (B15) or feedback (B16). That setup can at best tie the digital arm, and B16
  tied it exactly. Here the digital learner is only ever a baseline.
- **Every ingredient already exists, in pieces:**
  - the finite-temperature EP identity (`FiniteTempEP.lean:206`);
  - negentropy defined as KL divergence from Gibbs, with an exact free-energy identity
    (`FiniteNonequilibriumFreeEnergy.lean:64-82`);
  - a validated Langevin-Kuramoto entropy-production (σ̇) instrument
    (`docs/SIGMA_DOT_INSTRUMENT_2026-07-03.md` §0);
  - the soft Zeeman clamp, which keeps the energy bounded below (`Zeeman.lean:78`).
- **The claim is not yet in the literature.** The history search found no entropy-production or
  learning-efficiency measurement for any EP or Kuramoto learner, and no continual-learning study in
  oscillator networks.
- **The learning rule itself is not new.** For units on the circle, the clamped-minus-free coherence
  rule is the directional-unit Boltzmann machine rule (Zemel, Williams & Mozer 1992/1995). EP on
  oscillator networks is Wang, Wanjura & Marquardt 2024. The novel parts are the thermodynamic
  accounting, the continual regime, and the substrate comparison. The rule should be cited as prior art.

## 2. Substrate and learning rules

**Body.** N phase oscillators, overdamped Langevin at temperature T:

  dφᵢ = −∂E/∂φᵢ dt + √(2T) dWᵢ, with
  E = −Σ Kᵢⱼ cos(φᵢ−φⱼ) − Σ Jᵢⱼ cos 2(φᵢ−φⱼ) − Σ hᵢ cos(φᵢ − xᵢ).

- **Ear:** a soft Zeeman clamp on the visible oscillators, with input angles xᵢ.
- **Second harmonic:** the J term is optional; it adds capacity (lesson 5).
- **No ω-drive:** inputs are not injected as natural frequencies, which breaks EP's energy premise.
  Learning ω is left to a later rung.
- **Operating point:** structured couplings in the phase-locked regime, T chosen inside the window
  where learning survives (σ̇ doc §0: survives at T ≤ 0.1, fails at 0.3).

**The rule in the treatment arm, A1: coherence contrast.**

  ΔKᵢⱼ = η (⟨cos Δφᵢⱼ⟩_clamped − ⟨cos Δφᵢⱼ⟩_free) − η λ Kᵢⱼ

The two averages are running means over short alternating windows. This is the exact gradient of the
KL divergence between the world and the body's Gibbs model.

- **Checked numerically:** `contrast_check.py`, with 2 visible and 1 hidden oscillator on a 64³ grid
  quadrature, gives dKL/dKᵢⱼ = −β(⟨cos⟩_clamped − ⟨cos⟩_free). It agrees to 8 digits on
  visible–visible and visible–hidden bonds.
- **Exactness requires conditioning:** it holds when the clamped phase *conditions* on the data,
  meaning the visible phases are held at the sampled data angles while the hidden ones thermalize.
- **The soft Zeeman clamp approximates that conditioning,** with its strength h as the error dial.
  Report the gradient bias against h as a gate.
- **Lesson 2 still stands:** it warned against hard clamps inside *deterministic* EP settling. Holding
  visible phases fixed during *Langevin sampling* is a different operation. "Learning" therefore literally means
reducing the body's excess free energy relative to the world. For one isolated bond, the free-phase
term is ⟨cos⟩_free = R₀(βK). That is the program's own R₀, now entering as a term subtracted from the
clamped coherence instead of multiplying it.

**Variants, run only after A1 works:**
- **A2:** centred ±β EP, for discriminative readout through the mouth.
- **A3:** a holomorphic, oscillating teaching signal (Laborieux & Zenke 2022). This gives exact
  gradients from the first Fourier coefficient with no separate clamped and free phases, which is the
  real-time form.

## 3. Tasks, staged; stop at the first stage that fails

- **T0: feasibility screen, run first.** BPTT-through-settle and a reservoir oracle run on each task.
  Both must leave headroom; if not, change the task, not the learner (lesson 1).
- **T1: associative and generative.** The world is a mixture of P prototype phase patterns over
  6–8 visible oscillators, each blurred by von Mises noise.
  - Train on a stream of samples; test completion from partial, noisy cues.
  - N is small enough that KL(world‖model) can be computed exactly by quadrature, in bits.
  - Noise and partial cues make exact-match lookup suboptimal by design.
- **T2: continual curriculum.** Prototypes of A arrive, then B, then a revised A′ (Nursery rungs 1–4).
  - One always-on stream: no epochs, no resets, no stored replay.
- **T3: held-out composition.** Patterns are products of sub-patterns. Test on combinations never seen
  in training.

## 4. Arms

All arms use the same N and the same edge set. Parameter counts are matched where possible.
Hyperparameters are chosen by symmetric nested cross-validation with the same budget for every arm
(Directive #0).

| Arm | What it is | What it isolates |
|---|---|---|
| A1 | oscillator body + coherence-contrast rule (treatment) | the thesis |
| B | same energy, exact KL gradient computed numerically | is the local rule the bottleneck? |
| C | non-periodic twin: Gaussian Boltzmann machine, same contrast rule | is periodicity doing work? |
| D | matched backprop denoiser, trained online on the same stream | the digital competitor |
| E | reservoir: fixed K (positive and signed) with a trained readout | does learning K matter? |
| F | KV / nearest prototype with noise-aware matching, same memory | the strongest memory null |
| G | heat-matched random-update control (shuffled nudge, same Q) | negentropy ≠ intelligence? |
| H | the native CLR, K̇ = η[R₀(K) cos Δφ − 2λK] | does the program's own rule capture prediction? |
| I | frozen K; shuffled data | floors |

## 5. Endpoints

- **Task:** held-out completion accuracy and log-likelihood; KL(world‖model) in bits (exact in T1).
- **Continual:** forgetting of A after B, and recovery on A′. Compare against D trained online.
- **Thermodynamic:**
  - ΔI_pred in bits;
  - Q/T from the σ̇ instrument (Stratonovich midpoint scoring), in k_BT;
  - η = ΔI_pred/ΔS_tot;
  - marginal dissipation for B, with and without A already held.
- **Real-time cost:** settle steps and wall time per sample.

## 6. Decision rules

These are fixed before any run, and each can go either way.

1. **Instrument gate.** η ≤ 1 must hold for every arm. A violation means an accounting bug: stop and
   fix the instrument before reading any result.
2. **Periodicity.** If A1 does not beat C by the preregistered margin, periodicity is decorative on
   this task.
3. **Local rule.** If B beats A1 by a wide margin, the rule is the bottleneck; if they are close, the
   substrate is.
4. **Substrate value.** The claim needs A1 ≥ D and A1 > F and E on T1 noise or T3 composition. A1
   losing to D, E and F on every task refutes the thesis at this scale; record that as a finding.
5. **Negentropy thesis.** A1's η must exceed G's by the margin, and G must store coherence without
   predictive information (the lesson of exp17). If G stores as much, then "negentropy =
   intelligence" fails here.
6. **Continual.** A1's forgetting must be below D's, and the marginal dissipation for B must be below
   relearn-A.
7. **H verdict.** If H stores coherence but no predictive information, the product-form CLR is a
   coherence rule, not a learning rule. That would be a precise and useful finding about the program's
   own primitive.

## 7. Scale and cost

- **Stage 1:** 6–8 visible and 8–24 hidden oscillators; 10 seeds; numpy plus the σ̇ instrument.
  Expected to take hours on a laptop.
- **Stage 2 (only if stage 1 passes):** 64–256 oscillators, then a Stuart–Landau amplitude rung, then
  learned ω.
- **Stage 2T — the transformer-transfer test (only if stage 1 passes):**
  - **The idea.** A trained transformer is the *product* of learning in a coupled system: its
    attention is a Gibbs readout over memory sites, and RoPE is a phase code. The fold work found that
    decision-relevant structure lives in *geometry-aligned nonlinear response modes*. On Qwen3-8B,
    median attention-output error was 7.6% for the nonlinear aligned representation, against 24.7%
    linear aligned, 30.5% random-mode nonlinear and 31.4% constant (FOLD_SCALE_STAGE1_READOUT
    2026-09-13, currently uncommitted and being verified).
  - **World.** Build it from real key/query/value geometry of a few Qwen3-8B heads. Examples: queries
    as cues, attention-weighted value directions as targets, phases from RoPE-frame angles.
  - **Question.** Does the oscillator body, learning *only* by the local contrast rule, acquire the
    same geometry-aligned nonlinear response?
  - **Measure.** The body's response modes are its linear-response or susceptibility matrix: the
    change in clamped-target statistics under small query pushes. Compare their overlap with the
    transformer's aligned modes against random-mode and linear-only controls, using the fold readout's
    own error metric. Report bits learned per entropy dissipated as in stage 1.
  - **Reading.**
    - A match means a physical local process learns what backprop learned, with its thermodynamic cost
      measured.
    - A mismatch localizes exactly what local learning cannot reach.
  - **Boundary.** THESIS-TRANSFORMER is respected: resemblance is tested by intervention on held-out
    queries, never asserted from geometry alone.
  - **Gate before 2T, added after the compression reviews (2026-09-22).**
    - **The fidelity ordering is confounded.** The 7.6%-vs-24.7% ordering compared a per-token
      nonlinear arm with a *block-level* linear arm.
    - **It is also not a compression win.** A reviewer probe on SmolLM development captures found plain
      int8 K+V at 0.53× bytes beats the best summary (0.68% vs 4.42%, 759/864 rows).
    - **What 2T therefore uses.** The transformer finding is only a *mechanism* hypothesis about which
      response modes carry decisions, not a compression result.
    - **What must run first.** 2T runs only after a resolution-matched linear control on the existing
      Qwen captures shows that nonlinearity, not per-token resolution, carries the gap. If it doesn't,
      2T targets whichever response structure survives that control.

## 8. Formal companion (Lean)

**Already in the library (anchors opened):**

| Result | Where | Role here |
|---|---|---|
| Exact finite-temperature EP identity | `FiniteTempEP.lean:206` | nudge form of the rule (arm A2) |
| dF/dK = −⟨∂ₖu⟩_Gibbs | `HellmannFeynman.lean:46` | building block for F1 |
| F − F_eq = β⁻¹·KL | `FiniteNonequilibriumFreeEnergy.lean:77` | defines negentropy in the ledger |
| H-theorem: dKL/dt = −entropy production | `FiniteMarkovThermodynamics.lean:352` | base for F3 |
| Grid Gibbs laws → torus Gibbs law (weak) | `SparseKuramotoGibbsLimitBinding.lean:376` | route to F2 |
| Bare CLR is target-blind | `CLRCouplingFieldDynamics.lean:161` | **formal prediction for arm H** |

**The arm H prediction.** `one_drift_forbids_two_distinct_targets` says a target-independent drift
cannot move toward two different targets. Arm H should therefore gain coherence without gaining
predictive information. The experiment tests a prediction that is already kernel-checked.

**New theorems, smallest first:**

- **F1 — coherence contrast = KL gradient, finite version.**
  - Setup: take ι = visible × hidden, finite.
  - Statement: d/dK KL(q ‖ marginalᵥ Gibbs_K) = −β(⟨∂ₖ(−E)⟩_clamped − ⟨∂ₖ(−E)⟩_free).
  - Proof route: apply `gibbsFree_hasDerivAt` twice, once for the full partition function and once for
    the conditional one, plus marginal plumbing.
  - Kuramoto instance on the phase grid: ∂E/∂Kᵢⱼ = −cos Δφᵢⱼ.
  - Numerically checked by `contrast_check.py`. This is the missing formal bridge from learning to
    negentropy (inventory L2 §5).
- **F2 — the continuous-torus version.** Two routes:
  - pass F1 through the weak limit `SparseKuramotoGibbsLimitBinding.lean:376`, with the bond
    statistic cos Δφ bounded and continuous;
  - or prove it directly with Haar integrals on the compact torus.

  This closes the finite-only gap in `Zeeman.lean:73-77`.
- **F3 — learning–dissipation inequality.**
  - Setup: bipartite (phase, coupling) Markov dynamics.
  - Statement: the information flow into K is at most the entropy production (Horowitz–Esposito
    bipartite flows; Goldt–Seifert).
  - Built on `FiniteMarkovThermodynamics`.
  - This is the formal statement behind endpoint η ≤ 1.
- **F4 (later) — soft-clamp bias bound:** ‖∇_soft − ∇_exact‖ ≤ f(h).

**Proved nowhere, so measured instead.** Nothing in the library proves mixing or convergence to Gibbs
for the Langevin sampler. The experiment must therefore gate on empirical equilibration diagnostics:
autocorrelation time, and agreement of R-hat across chains.

## 9. Process: the light lane

- **Scope of paperwork:** one preregistration naming the strongest null (F for memory, G for the
  thermodynamic claim), one registered `researchctl` run per stage, and one role-separated review.
- **No custody ceremony** until a positive result seeks credit.
- **Governance budget:** capped at a small fixed number of commits per stage (lesson 9).

## 9a. Where this sits in the architecture (`program/architecture/living_mind.json`)

- **Organs.** The experiment exercises BODY → LEARNING → RETENTION, with EAR as the soft clamp and
  WORLD as the task generator. On the critical path that is WORLD, BODY, LEARNING, EAR, then
  RETENTION. MOUTH is used only in arm A2.
- **Thesis boundaries.** It tests `THESIS-NEGENTROPY` (claim `PHY-NEGENTROPY-ACCOUNTING`, frontier)
  directly. It also provides the intervention evidence that `THESIS-COHERENCE` requires.
- **Invariant: entropy kinds are never synonyms.** Predictive information (bits), thermodynamic entropy
  production (k_B) and phase coherence are measured separately. The claim is an *inequality* between
  them, never an identity.
- **Invariant: every learned parameter declares four things.**
  - Kᵢⱼ is a member of the energy.
  - Its local information set is bond coherence in the clamped and free windows.
  - Its update law is the contrast rule.
  - It runs on the slow clock, with phases on the fast clock.
- **Invariant: coherence credit only by intervention.**
  - The arms already cover the EBM null (Gaussian twin C), the capacity null (KV, F) and the recurrent
    null (reservoir, E).
  - To add: a spectrum null (K with a matched eigenvalue spectrum but shuffled eigenvectors) and a
    time-constant null (matched relaxation times, no learned structure).
- **Invariant: asymmetric overlay and homeostasis off.** Both stay hard-off during every contrast
  measurement.

## 10. What this does not test

Temporal credit assignment, language, growth of the graph itself, and physical hardware. Each is a
later rung, gated on this one.

## Sources

- Zemel, Williams & Mozer, *Directional-Unit Boltzmann Machines* (NeurIPS 1992); *Neural Networks*
  8(4) 1995.
- Laborieux & Zenke, *Holomorphic Equilibrium Propagation* (NeurIPS 2022, arXiv:2209.00530).
- Ernoult et al., *EP with Continual Weight Updates* (arXiv:2005.04168).
- Goldt & Seifert, *Stochastic Thermodynamics of Learning*, PRL 118, 010601 (2017).
- Wang, Wanjura & Marquardt 2024 (EP on oscillator networks); Ahmadi 2026 (arXiv:2604.10272);
  Scurria et al. 2026 (arXiv:2602.03670). These three were verified by the history search and should
  be re-read before citing.
