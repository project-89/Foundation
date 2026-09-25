# What the living mind is missing

**For Michael, 2026-09-22.** This is a read-only audit. It answers your question: *"I thought we had
in Lean most of the mechanisms we needed for learning and for our language mind. What are we
missing?"*

**How it was built.**

- Four group audits covered every organ, rung, interface, path and coverage gap in
  `living_mind.json`, 213 rows in all:
  - world, body, learning and ear;
  - memory: binding, retention, separation and archive;
  - language: mouth, wire, N2, temporal and language;
  - homeostat, thought, agency, Pi and analog.
- An adversarial checker then re-opened each audit's sources. Every correction the checker upheld is
  applied here. Appendix A lists the ones that change the picture.
- I re-opened more than 150 of the cited Lean declarations at their cited lines, and all of them
  matched.
- I recomputed the Foundation import closure: 240 files in `Rung0_Substrate`, 22 of them outside
  the build.
- I re-ran the load-bearing greps: no mixing theorem; no trajectory-EP, RHEL or delay-line
  declaration; `zeemanEnergy` used only inside `Zeeman.lean`.
- The per-group reports, with every row, are `gapmap/group_body-learning.md`,
  `group_memory.md`, `group_language.md` and `group_agency-homeostat.md`.

**Path abbreviations.**

| short | full path |
|---|---|
| `R0/X.lean:n` | `/Users/parzival/workspace/foundation-main/Foundation/Rung0_Substrate/X.lean`, line n |
| (unbuilt) | the file is outside the `Foundation.lean` import closure: it compiles on its own, but it is not in the build or the registry |
| `F1:n` | the new candidate `scratchpad/negentropy_loop/lean/CoherenceContrastKL.lean`. It is creditless and outside the repo. It recompiled with exit 0, no `sorryAx`, and axioms {propext, Classical.choice, Quot.sound} (`negentropy_loop/lean/compile.log`, `gapmap/F1_confirm.log`). |
| `LM:n` | `/Users/parzival/workspace/foundation-main/program/architecture/living_mind.json`, line n |
| `S1:n` | `scratchpad/negentropy_loop/results/analysis/STAGE1_RESULTS.md`, line n |
| `F/` | `/Users/parzival/workspace/foundation-main/` |
| `LMEV-nnnn` | a record in `F/program/living_mind/evidence.json` (71 records) |

**Status words.** Formal status comes first, empirical status second.

| formal | meaning |
|---|---|
| PROVED-GENERAL | the theorem applies to the dynamics actually used |
| PROVED-TOY | proved only on a tiny or designed instance: 2–3 cells, binary phases, a 4-point phase grid, or a prescribed curriculum |
| CONDITIONAL | the theorem's hard premise is a supplied certificate or structure that nobody constructs |
| IDENTITY-ONLY | a correct formula, such as a gradient, that says nothing about whether the mechanism performs |
| ABSENT | nothing in Lean |

| empirical | meaning |
|---|---|
| DEMONSTRATED-VS-NULL | beat its strongest matched null |
| RUNS-BUT-LOSES | it ran and lost to a matched baseline or null |
| NOT-RUN | never tested against its nulls |

If by "language mind" you meant the living mind (LM) as a whole, sections 1–4 answer that
question. Section 5 narrows to the language path.

---

## 1. Direct answer

### 1.1 In one paragraph

Your belief is half right, and the half that is right is real work.

**What Lean has.**

- The *equations* the learning mechanism needs:
  - the exact EP / coherence-contrast gradient for every parameter that sits inside the energy;
  - a legal input (the clamp field);
  - the rules for which global signals may and may not train reciprocal couplings;
  - the fact that the undriven body is a gradient system whose limit points are critical.
- More scaffolding than the program's own maps credit:
  - a conditional chain from the gradient identity, through a typed estimator error budget, to a
    strict one-step loss decrease;
  - about a dozen end-to-end learning, credit, retention and control theorems on 2–3 cells or
    designed curricula.

**What Lean does not have.** No theorem shows that any mechanism *works on the body you actually
run*, and no experiment has shown one against its strongest matched null.

**What the missing half is.**

- **The premises.** Does the running body sample the distribution the identity is about? How large
  a step is safe? Does a write keep old basins? Does the identity hold on the continuous torus and
  under the soft clamp?
- **Three things with no formal treatment at all:**
  - credit across settles;
  - a world;
  - any reason the oscillator substrate should beat a matched non-oscillator.

### 1.2 What is genuinely there (credited in full)

| class | what it gives you | where (all opened) | status |
|---|---|---|---|
| Exact learning gradients | The equilibrium contrast is the exact derivative of Gibbs expected loss, for any finite state set and any smooth scalar parameter inside the energy. The instances cover every in-energy organ parameter: ear magnitude and phase, the mouth bond, and the successor carrier. F1 adds the Boltzmann-machine form: the clamped-minus-free cos Δφ contrast is −β times the derivative of KL(data ‖ model visible marginal). This holds on the literal phase grid, and the all-edge rule is a first-order descent direction. | `R0/FiniteTempEP.lean:206`; `R0/Zeeman.lean:170`, `:197`; `R0/Mouth.lean:74`, `:97`; `R0/ReciprocalTwoSlotSuccessorRepresentation.lean:302`; `F1:283`, `:331`, `:506`, `:738` | IDENTITY-ONLY, general on finite spaces |
| Body structure | The Kuramoto field is the gradient of its energy. Every ω-limit point of the flow is critical, for any n and any real K. Only the symmetric part of K enters the gradient. Hard-clamped coherent critical points are strict, with a positive-definite Hessian, for any n. | `R0/Kuramoto.lean:79`; `R0/KuramotoFlowGlobal.lean:338`; `R0/Cancellation.lean:178`; `R0/GroundedLaplacian.lean:349`, `:377` | PROVED-GENERAL for the T=0 deterministic cos-only body |
| Legal input and legal channels | The clamp-driven energy is bounded below for every K, h and φ. A global scalar times the antisymmetric XY trace is null on reciprocal K, but the differenced signal is active, and so is a reward-gated symmetric EP write. A directed flow is −½∇H plus an antisymmetric residual; it has no scalar potential; its exact energy-power ledger has a gain threshold. | `R0/Zeeman.lean:107`; `R0/NullBroadcast.lean:107`, `:135`; `R0/RewardCreditAlignment.lean:124`; `R0/NonreciprocalFlow.lean:110`, `:174`, `:309`, `:555` | PROVED-GENERAL (constraints and legality) |
| Finite stochastic thermodynamics | For the fixed-K noisy grid body: detailed balance, the pointwise H-theorem, the integral fluctuation theorem, and negentropy = KL to Gibbs. F1 adds that the contrast is minus the K-derivative of excess free energy. | `R0/FiniteNoisyOscillatorThermodynamics.lean:183`; `R0/FiniteMarkovThermodynamics.lean:352`, `:500`; `R0/FiniteOscillatorFluctuationTheorem.lean:383`; `R0/FiniteNonequilibriumFreeEnergy.lean:77`; `F1:397` | PROVED-GENERAL for finite state spaces and one fixed kernel |
| Conditional runtime chain | A six-stage estimator error budget. An estimator receipt implies the observed contrast lies within budget of the finiteTempEP gradient. A quadratic upper model plus an estimator error implies strict loss decrease. Uniform strong monotonicity plus forward invariance implies exponential settle and a singleton ω-limit. | `R0/LangevinEstimatorRefinement.lean:106`, `:202`, `:219`; `R0/EstimatorDescentMargin.lean:88` (unbuilt); `R0/StrongPLMBasin.lean:115`, `:151` (unbuilt); `R0/CenteredEPRefinesTwoSlotProtectedUpdate.lean:454` | CONDITIONAL: no file constructs the receipts, the quadratic model or the uniform μ |
| End-to-end learning toys | SH-01: a sampled EP contrast on the actual Kuramoto energy lowers fresh-query risk, with a derived finite-nudge sign, iid variance ≤ 1/n and a probability headline. SH-02: successor learning. SH-04: reward-only delayed credit beats wrong-event and shuffled nulls. SH-05: A→B→revise-A continual learning with an error-gated write. | `R0/BoundedLocalAssociationLearning.lean:1455`, `:235`, `:673`, `:1194`; `R0/ObservedSuccessorAssociationLearning.lean:226`; `R0/RewardCreditControls.lean:300`; `R0/ContinualAssociationControls.lean:1026`, `:84` | PROVED-TOY (2–3 cells, binary phases) |
| Designed learning processes | Local CLR cascades on shared couplings end with every task below its initial residual. Size-parametric star-chain processes reach absorption almost surely, in polynomial time. A continual curriculum reaches every finite prefix and never un-reaches it. A generic state-derived policy with a write gate and a stop. | `R0/BoundedDegreeLearningGadgetCascade.lean:450`; `R0/SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean:1178`; `R0/SquareChainLearningLiveness.lean:938` (unbuilt); `R0/FiniteRecordBudgetAdaptiveProcess.lean:205`, `:407` | PROVED-TOY: the target tables, 4-point phase alphabets and selectors are designed |
| Torus bridges | The grid Gibbs law converges weakly to the torus Gibbs law, and the grid generator converges to the periodic Langevin generator, for any N, K and β > 0. Grid laws are mutually singular with Haar, which blocks any naive transfer of KL. | `R0/TorusHaarGibbsLimit.lean:550`, `:303`; `R0/SparseKuramotoGibbsLimitBinding.lean:376`; `R0/FinitePeriodicGeneratorConvergence.lean:529` | Bridges PROVED-GENERAL; the learning identity on T^N is ABSENT |
| Memory-shaped algebra | The energy is a linear readout of K, so K is literally a linear bank over cos-codes. A rank-one write cannot both keep an old code and store a new one, but a segregated escape exists. A protected write preserves old readouts in any inner-product space. There are 4 strict winding branches with a PD Hessian on the constraint subsystem. An exact twist is the same energy as shifted Kuramoto, which is a one-pattern write. In a multiwell energy, inserting a memory keeps prior patterns stationary. | `R0/RetentionPlasticity.lean:198`, `:226`, `:160`; `R0/ProtectedInnovationUpdate.lean:79`; `R0/CycleWinding.lean:131`, `:221`, `:278`; `R0/GaugeRooting.lean:101`; `R0/MultiwellPhaseMemory.lean:176` (unbuilt); `R0/MultiwellPhaseMemoryCurvature.lean:304` (unbuilt) | Identities PROVED-GENERAL; memory statements CONDITIONAL or pointwise |
| Language-adjacent | The grounded-symbol contract C1–C5, generic and never instantiated. Softmax attention written as a directed Lohe coupling (identity). The substrate composes phases by sum and cannot multiply them. No single linear second-order reader. | `R0/GroundedSymbolContract.lean:63`, `:178`, `:288`; `R0/GeneralizedDirectedLoheField.lean:80`, `:88`; `R0/GaugeRooting.lean:80`; `R0/CharacterLattice.lean:40`; `R0/SU2ReadoutRank.lean:26` | CONDITIONAL, IDENTITY-ONLY, or PROVED-GENERAL boundaries |

**Scale.**

- `Rung0_Substrate` holds 5,627 `theorem`/`lemma` declarations in 240 files.
- `F/generated/registry.yaml` has 560 nodes.

**The two claims your belief rests on.** Among the living-mind claims in `F/program/claims/`,
exactly two are `proven`, and they are proven:

- `LM-EP-LOCAL-LEARNING`, 6 declarations, headed by finiteTempEP;
- `LM-BODY-RECIPROCAL`, 4 declarations.

**Claims with no formal content.**

- Zero linked declarations: `LM-LANGUAGE-CONTINUAL`, `LM-WORLD-ACTION-LOOP`,
  `LM-THOUGHT-CONTINUOUS`, `LM-AGENCY-VIABILITY` and `LM-ARCHIVE-REPLAY`.
- `LM-TEMPORAL-CREDIT` has one linked declaration, finiteTempEP, which is not temporal.

### 1.3 What is missing, in one list (details in §3)

1. **Estimator from the running body.** This means mixing, a spectral gap, and concentration of
   time averages. It is ABSENT: `R0/LangevinEstimatorRefinement.lean:185` says the file "proves no
   mixing", and a repo-wide grep finds no mixing theorem. The identity is about exact Gibbs
   averages; the body gives time averages of chains.
2. **Descent at finite step size, and while running.** This needs L-smoothness of the Gibbs loss
   in κ, to discharge `EstimatorDescentMargin`, and stochastic approximation with Markov noise.
   F1 is explicitly first-order only (`F1:69-86`).
3. **Settle to a certified state at finite depth.** Pointwise positive-definiteness exists
   (`R0/GroundedLaplacian.lean:349`). What is missing is the uniform μ plus forward invariance that
   `R0/StrongPLMBasin.lean` takes as premises (header, lines 1–18).
4. **The identity on the body actually run.** Two versions are missing: the continuous torus
   (F2) and the soft Zeeman clamp (F4). Both are ABSENT.
5. **Retention at the level of basins.** That is, a coupling write that keeps old basins, and an
   interference or capacity law for shared pairwise K. Only energy-level and pointwise pieces exist.
6. **Credit across settles.** Nothing in Lean. The GDU route targeted by `R0/GduPrecondition.lean:95`
   is within-settle, and its own header (lines 5–10) says its steady-state premise is violated here.
7. **Why an exact-gradient local learner does not reach the solution BPTT finds on a static
   task.** This is the ring-gate result. It has no theory and had no row in any map.
8. **Learning laws for the six out-of-energy parameters.** These are WIRE, the temporal trace,
   ARCHIVE, HOMEOSTAT, THOUGHT and AGENCY. Each is declared `out_of_energy`, yet each is given the
   `owner_scoped_centered_contrast_application` law (for example `LM:2441-2450`). An EP contrast
   for a parameter that does not appear in the energy is identically zero.
9. **The organs at the far end of the path.** A world, grounding, variable binding, readout
   winner-selection, calibration, replay and consolidation, a homeostat selector, an agency
   policy, and driven thought.
10. **A causal advantage of the oscillator substrate over matched non-oscillators.** This is
    ABSENT formally (GAP-COHERENCE-CAUSAL-ADVANTAGE). Empirically, stage 1 found periodicity
    decorative (`S1:54`).

### 1.4 Why "we have the theorem" is not "we have the mechanism": stage 1 as the worked example

**What the theorems say.** F1 (`F1:283`, `:738`) and finiteTempEP (`R0/FiniteTempEP.lean:206`)
prove that the rule stage 1 ran is the exact gradient. The clamped-minus-free cos Δφ contrast is −β
times the derivative of KL(data ‖ model marginal), and stepping along it is a first-order descent
direction. That is a real, kernel-checked guarantee.

**What stage 1 found.**

- **The theorem's prediction held.** The rule learned. On T1 it reached 0.420 bits, 62% of the
  0.681 Bayes ceiling (`S1:42-49`). It beat a random-update control at matched heat by +3.09 bits
  (z 5.65), and it beat the same rule on shuffled data and the frozen body.
- **It lost to every strong baseline** (headline table, `S1:83-94`):

  | baseline | T1 | T2 | T3 |
  |---|---|---|---|
  | A1 (the treatment) | 0.420 | 0.130 | 0.000 |
  | backprop (D) | 0.553 | 0.632 | 0.318 |
  | fixed oscillator reservoirs with a trained readout (E) | 0.483 / 0.499 | 0.523 / 0.507 | 0.427 / 0.411 |
  | KV store (F) | 0.643 | 0.554 | ties at ≈0 |

- **The non-periodic twin matched or beat it.** The Gaussian twin C runs the same rule. It tied A1
  on T1 (0.386) and beat it on T2 (0.307 vs 0.130) and T3 (0.260 vs 0.000).
- **It forgot.** After learning B, task A fell to −1.490 bits. Backprop also forgot (−1.412), and
  only KV kept A (+0.445) (`S1:404-420`).
- **It composed nothing.** On held-out combinations A1 scored 0.000, while the fixed reservoir
  scored 0.427 (`S1:515-526`).

**Why the theorem could not have told you any of this.** The identity says which way to step. It
says nothing about:

- **Rate or model class.** A correct gradient of a weak or badly conditioned model family
  descends to a poor place. Backprop is also an exact gradient, and so is the twin's rule.
- **Comparisons.** No theorem says a phase Boltzmann machine beats a Gaussian one or a reservoir.
  This is the missing causal-advantage item.
- **Sequences of tasks.** Retention is a separate property.
- **Its own premises.** Exact averages, hard clamp, finite grid. Violating them costs bits: eight
  times more chains (B_precise) added +0.063 bits on T1 at z 7.3. But B still loses to D, E and F,
  so premise violation is not the main reason.

**Two more cases from the program's own record.**

- **The EP recurrent vehicle.** The EP gradient matched the implicit gradient at cos 1.0000000 on
  all seeds. EP still reached 0.637 against BPTT's 0.720 on a 12-token grammar. It sits far above
  chance (0.083) and zeroth-order (0.205), so it is real learning, but it lost
  (`F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:20-31`, `:53-66`).
- **The LM-HELLO v4 ring gate.** BPTT reached 0.907.
  - At 60 settle steps, the EP gradcheck *failed* (cos 0.457/0.434). The cause was settle
    under-convergence, which shows a premise biting.
  - At 400 steps, the gradient was faithful (cos 0.961/0.985). The EP learner still sat at chance:
    0.200, against frozen 0.215.
  - With 5× the trust region, the EP-moved couplings read only 0.389 (`F/STATE.md:479-499`).

**The pattern.** Gradient correctness is necessary. It does not make the learner competitive.
Lean holds the necessary half.

### 1.5 Tally over the 213 rows, after corrections

| group | rows | PROVED-GENERAL | PROVED-TOY | CONDITIONAL | IDENTITY-ONLY | ABSENT | DEMONSTRATED-VS-NULL | RUNS-BUT-LOSES | NOT-RUN |
|---|---|---|---|---|---|---|---|---|---|
| world / body / learning / ear | 51 | 2 | 7 | 11 | 10 | 21 | 2 | 18 | 31 |
| memory | 43 | 0 | 3 | 15 | 7 | 18 | 1 (+1 partial) | 23 | 18 |
| language | 46 | 2 | 12 | 12 | 7 | 13 | 0 | 18 | 28 |
| homeostat / thought / agency / Pi / analog | 73 | 0 | 13 | 14 | 16 | 30 | 0 | 9 | 64 |
| **total** | **213** | **4** | **35** | **52** | **40** | **82** | **3 (+1)** | **68** | **141** |

Some interfaces appear in two groups and are counted twice.

**Only 4 rows are PROVED-GENERAL, and all four are structural facts, not mechanisms that perform:**

- the T=0 body is a gradient system (BODY);
- its ω-limit points are critical (BODY-1);
- antisymmetric K is invisible to the reciprocal gradient (WIRE-1);
- the wire field is inert at zero gain, pointwise, in an unbuilt file (IF-WIRE-BODY).

**Only 3 rows are DEMONSTRATED-VS-NULL, and none is a learned mechanism beating its strongest
null:**

- a gradient identity beating a random-sign control (LEARNING-1);
- an instrument tamper control (EX-WORK);
- passive power-law correlation on a fixed lattice (RETENTION-1, development tier, LMEV-0014).

The partial row is SEPARATION-1: an *imported* meaning map beats a golden hash, 0.742 against
0.091, and its phase-scramble null was never run.

---

## 2. The critical path, organ by organ

The critical path is `LM:5879-5897`: WORLD → BODY → LEARNING → EAR → BINDING → RETENTION →
SEPARATION → MOUTH → WIRE → N2 → TEMPORAL → ARCHIVE → HOMEOSTAT → THOUGHT → AGENCY → LANGUAGE →
PI. ANALOG is off the path.

The criticality ranks in §3 are the audit's 1–5 scores.

| organ (LM lines) | what it needs | Lean status | empirical status | main missing piece |
|---|---|---|---|---|
| **WORLD** (LM:55-147) | An external environment with a frozen transition law, a single-writer action input, and observation and outcome outputs. | **ABSENT.** The claim links 0 declarations. The only near miss: `R0/GroundedSymbolContract.lean:89` defines a `GroundedReturn` structure whose correctness is a field. A bandit-like toy, in which reward-only feedback improves a fixed objective, exists at `R0/RewardCreditAlignment.lean:124` and `R0/RewardGatedSuccessorCredit.lean:282`. | **NOT-RUN.** The stage-1 "worlds" are iid generators with no action channel. | An environment kernel type (state, action, observation, outcome), an interventional-effect definition, a single-writer invariant, and a two-action demo against open-loop-replay and action-permutation nulls. |
| **BODY** (LM:149-378) | A finite reciprocal energy body with a certified finite-depth settle. | **PROVED-GENERAL for the T=0 cos-only body:** `R0/Kuramoto.lean:79`, `R0/KuramotoFlowGlobal.lean:338`, `R0/Cancellation.lean:178`.<br>For the stage-1 body (T=1 Langevin, K cos + L sin bonds + bias, hard clamp), only the energy structure is covered (`R0/BondTwistAlgebra.lean:91`, `R0/BondQuadrature.lean:94`), plus a fixed-K grid chain (`R0/FiniteNoisyOscillatorThermodynamics.lean:183`).<br>The settle rate is CONDITIONAL: `R0/StrongPLMBasin.lean:115` (unbuilt). | **RUNS-BUT-LOSES.** Fixed reservoirs E beat the learned body on all three tasks (`S1:88`). LMEV-0006 is energy-descent consistency only, with no task. | A nonempty ω-limit and point convergence; uniform μ with forward invariance (G1, §4); a stationary law and convergence for the Langevin body on the torus; a settle-depth error bound. |
| **LEARNING** (LM:380-526) | A runtime local learning law on the C1 clock, taking free and nudged statistics and emitting a bounded, owner-scoped delta. | **CONDITIONAL.** The full chain is present, but its premises are supplied:<br>• identity: `R0/FiniteTempEP.lean:206`, `F1:283`, `F1:738`;<br>• estimator budget: `R0/LangevinEstimatorRefinement.lean:106`, `:219`;<br>• one-step descent: `R0/EstimatorDescentMargin.lean:88` (unbuilt).<br>End to end it is proved only for the SH-01 toy (`R0/BoundedLocalAssociationLearning.lean:1455`). | **RUNS-BUT-LOSES.**<br>• Stage 1: learns 0.420 bits and beats its heat-matched, shuffled and frozen controls, but loses to D and E on every task, to F on T1 and T2, and to C on T2 and T3.<br>• EP vehicle: 0.637 against BPTT 0.720.<br>• Ring gate: at chance. | T-MIX, T-SMOOTH, T-SA, T-NUDGE, F2 and F4 (§3a), and a win over D, E and C. |
| **EAR** (LM:528-760) | A trainable soft-Zeeman map whose drives keep semantically equivalent inputs close, learned locally and generalizing to held-out paraphrases. | **IDENTITY-ONLY.**<br>• Legality: `R0/Zeeman.lean:107`.<br>• EP trainability: `:170`, `:197`.<br>• No semantic statement exists.<br>• `zeemanEnergy` feeds no other file (grep), so no driven flow or driven Gibbs law uses it. | **NOT-RUN.** LMEV-0035 is void, with BPTT at 0.233 below chance 0.25. LMEV-0036 records two FATAL built-rig reviews. The fixed M-1 map scores 0.742 against a golden hash at 0.091, but its meaning is imported. | Settled-state sensitivity to (h, φ) (T-SENS); a soft-clamp bias bound (F4); a learned-ear demo against hash, random-projection and same-substrate-oracle nulls. |
| **BINDING** (LM:765-927) | One joint relaxation that produces a non-factorized joint-satisfaction state. | **CONDITIONAL.**<br>• Convergence to the critical set is general: `R0/RestrictedKuramotoFlow.lean:361`.<br>• Uniqueness (`R0/BindingRelaxation.lean:148`, `R0/BindingContraction.lean:71`) needs StrictMono/StrongMonoGradOn. A repo-wide grep shows no Kuramoto instance ever discharges it.<br>• There is no role-filler object. | **RUNS-BUT-LOSES.** It passes against a random reservoir (S−R 0.120), but the base verdict is AMBIGUOUS against sequential relaxation: JOINT_LIFT is 0.133 against a 0.15 margin, and a greedy order solves every instance (g = 0) (`F/experiments/ep_kuramoto/binding_by_relaxation_results.json`). | G1 (uniqueness holds within a winding sector only, see Appendix A); a soft-drive flow; a variable-binding object; stronger nulls. |
| **RETENTION** (LM:927-1039) | A task-readable trace with age and confidence, surviving learning. | **CONDITIONAL.**<br>• No-go for rank-one writes: `R0/RetentionPlasticity.lean:226`; escape: `:160`.<br>• K is a linear bank (`:198`), so `R0/ProtectedInnovationUpdate.lean:79` gives energy-level retention on the real couplings. The instance is unwritten.<br>• SH-05 toy: `R0/ContinualAssociationControls.lean:1026`.<br>• Designed cascade: `R0/BoundedDegreeLearningGadgetCascade.lean:450`. | **RUNS-BUT-LOSES.**<br>• Passive correlation is confirmed (LMEV-0014).<br>• Task carry fails. Stage-1 T2: every oscillator arm forgets A below the prior, and D forgets too; KV keeps +0.445.<br>• The K carrier shows development-tier positives with reset and corruption controls (LMEV-0046, LMEV-0050); the governed cohorts were void or negative (LMEV-0066, LMEV-0068). | A basin-level retention and interference bound for shared pairwise K, or an obstruction (G2/G3); a TaskReadabilityBridge instance (`R0/SpatialTemporalMemoryBridge.lean:186`). |
| **SEPARATION** (LM:1040-1170) | Distinct meanings stay apart and paraphrases stay close after the settle, including on unseen styles. | **PROVED-TOY + CONDITIONAL.**<br>• A 2-site differentiation toy: `R0/Growth.lean:235`.<br>• Distinct fixed points given a witness: `R0/BindingContraction.lean:105`, `:119`.<br>• The readout is Lipschitz: `R0/ModeMap.lean:101`. | **RUNS-BUT-LOSES** for learned maps: the grown encoder scores 0.136 on unseen inputs, and stage-1 A1 scores 0.000 on T3. The fixed imported map keeps 0.742 of an unsettled 0.984 ceiling (`drive_maps_verdict_results.json`). | Margin transfer from drive to settled state (G4, needs G1); any learned-separation theorem or obstruction. |
| **MOUTH** (LM:1202-1420) | A learned in-energy readout that converts the settled state into held-out task symbols. | **PROVED-TOY + IDENTITY-ONLY.**<br>• SH-01 is a sampled-EP readout-risk decrease on the actual Kuramoto energy: `R0/BoundedLocalAssociationLearning.lean:1455`.<br>• General identities only: `R0/Mouth.lean:74`, `:97`.<br>• Winner-selection dynamics is declared OPEN (`R0/Mouth.lean:45`, `:55`). | **NOT-RUN** as an adjudicated test. The mouth coupling does train and its gradcheck is exact, but every vehicle was void, twice with BPTT below chance (`F/docs/HANDOFF_JUDGMENT_2026-07-06.md:750-752`). | A readout-efficacy statement on the settled body (needs T-MIX); winner selection; calibration; an informative vehicle actually fired. |
| **WIRE** (LM:1422-1600) | An out-of-energy directed force, active on C2 only, that moves the body from a certified root across a separatrix. | **PROVED-TOY + general legality.**<br>• Legality: `R0/Cancellation.lean:178`, `R0/NonreciprocalFlow.lean:110`, `:174`, `:309`, `:555`.<br>• Actuation only as a scalar servo: `R0/BoundedSuccessorActuation.lean:1-4`, whose header says "Not an autonomous Kuramoto flow".<br>• No-leak is pointwise only: `R0/EPAlternation.lean:114` (unbuilt). | **RUNS-BUT-LOSES.** State-derived routing fails (LMEV-0018, LMEV-0054). The positives use supplied keys. | A basin-to-basin actuation theorem on the gain-controlled flow; trajectory-level no-leak; a directional learning law. |
| **N2** (LM:1609-1855) | A reciprocal predictor of the next target root that drives the wire. | **CONDITIONAL.**<br>• Constraint subsystem only: `R0/CycleWinding.lean:80`, `:221`. Its header (lines 17–22) says it "proves no critical point".<br>• Barrier given a supplied enclosure: `R0/CycleBarrier.lean:77`.<br>• Toy predictor: `R0/ObservedSuccessorAssociationLearning.lean:226`. | **RUNS-BUT-LOSES.** v2.4 is void and the cycle vehicle FATAL. LMEV-0039 reaches 8 basins only with a full-state write. The ring gate's EP learner sits at chance. | A certified strict-minimum vehicle (validated roots and barriers); a theorem that EP learns the transition kernel; beating the matrix predictor. |
| **TEMPORAL** (LM:1856-2060) | Forward-only credit across successive settles to the causing event. | **PROVED-TOY.**<br>• Reward-only delayed credit up to 8 ticks, on 2 cells, conditional on SmallErrors: `R0/RewardCreditControls.lean:186`, `:300`.<br>• Forward score = reverse-mode derivative, toy: `R0/RewardCreditAlignment.lean:61`.<br>• `R0/DelayedSuccessorEligibility.lean:1-4` is buffering and says so.<br>• No cross-settle theorem exists (grep). | **RUNS-BUT-LOSES.** EP 0.637 against BPTT 0.720. The carried state accounts for about two thirds of the gap: resetting it shrinks the gap from 0.083 to 0.028. | A cross-window credit theorem (§4, target 5); a TEMPORAL-2 run at delays 1/4/16/64 against BPTT. |
| **ARCHIVE** (LM:2073-2250) | Durable meaning-keyed storage, retrieval across sessions, and replay that improves later behavior. | **IDENTITY-ONLY.**<br>• A digital Fold tree with exact recovery by storage: `R0/FlatFoldRuntime.lean:868`.<br>• Semantic selection sits on a never-constructed witness: `R0/FoldRuntimeNPDComposition.lean:156`.<br>• No replay and no consolidation. | **RUNS-BUT-LOSES.** Fold content addressing is NULL (LMEV-0053). The substrate key scores 0.088 against chance 0.125. The projected bank recalls 1400/1824 against KV's 1824/1824 (`SYNTHESIS_2026-09-21.md:51-52`). | Noisy-key retrieval with a margin (seeds: `R0/AddressedBankRobustness.lean:15`, `R0/TopOneMarginStability.lean:47`); replay efficacy; consolidation. |
| **HOMEOSTAT** (LM:2290-2476) | An endogenous per-function operating-point selector, hard-off during EP. | **CONDITIONAL.**<br>• Four of the five linked declarations encode the retired one-point doctrine (e.g. `R0/ProjectedAscent.lean:106`).<br>• Operating-point dial identities exist: `R0/GibbsEntropy.lean:72`, `R0/R0Monotone.lean:215`.<br>• `EPParameterBlock` has no β, noise or schedule block (`R0/EngineRuntimeBridge.lean:220`). | **RUNS-BUT-LOSES** for the hand-designed multiphase schedule: SCHEDULE-NO-GAIN, with margins −0.011, −0.033 and −0.149 at L = 8, 16 and 32 (`falsifier_2dxy_results.json`). The endogenous controller is NOT-RUN. | A selector type; a schedule block, with a theorem that the contrast needs one fixed β across phases; basin preservation under a change of operating point; HOMEOSTAT-2. |
| **THOUGHT** (LM:2478-2789) | With input off, a named drive produces useful, causally linked transitions that write state readable later. | **PROVED-TOY** persistence: a 2-D orbit whose memory is read and never written (`R0/BoundedNonsettling.lean:133`).<br>General driven-flow identities: `R0/NonreciprocalFlow.lean:309`, `R0/StuartLandauReciprocalCLR.lean:560`.<br>Usefulness: ABSENT. | **NOT-RUN.** 0 evidence records. | A bounded, non-collapsing driven regime on the actual body, with a stopping law, that writes a slow variable read later. |
| **AGENCY** (LM:2791-3066) | Internal state selects one tagged decision, gates organs, and improves viability against scripted and random schedulers. | **PROVED-TOY.**<br>• Generic state-derived policy, write gate and stop: `R0/FiniteRecordBudgetAdaptiveProcess.lean:205`, `:407`.<br>• Designed closed-loop instances: `R0/SizeParametricStarChainJointAdaptiveProcessAbsorption.lean:1409`.<br>• Error-gated learn/skip: `R0/ContinualAssociationControls.lean:84`.<br>• No decision type, no world, no viability objective. | **NOT-RUN.** 0 evidence records. | A decision-union type; a two-action timing environment; a gate tested against a rate-matched random gate; a policy learning law. |
| **LANGUAGE** (LM:3069-3230) | A composite interface that learns and generates held-out language continually without backprop while retaining prior competence. | **CONDITIONAL**, with 0 linked declarations.<br>• Grounded-symbol C1–C5, never instantiated: `R0/GroundedSymbolContract.lean:63`, `:178`, `:249`, `:288`.<br>• SH-05 toy.<br>• Unlinked transformer ↔ Lohe identities. | **RUNS-BUT-LOSES.**<br>• EP grammar: 0.637 against BPTT 0.720.<br>• SH-06 hybrid: 48.7%, below context-only 50% and lookup 100%.<br>• Ring gate: at chance.<br>• The semantic packet never fired. | See §5. |
| **PI** (LM:3254-3351) | A validated workload on real Pi hardware with full resource accounting. | **ABSENT.** | **NOT-RUN.** "There is no Pi benchmark yet" (`F/docs/OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:219`). | The PI-1 microbenchmark, which is cheap and independent of everything else. |
| *ANALOG* (off path, LM:3353-3489) | Hardware parity of the settle and the update. | **CONDITIONAL:** receipts only. | **NOT-RUN.** No device exists. | A device model with a refinement bound. |

**Cross-cutting learning mechanisms.** These are the rows that decide whether LEARNING works at
all.

| mechanism | Lean | empirical | missing |
|---|---|---|---|
| Estimator from dynamics (mixing) | **ABSENT.** The pieces are:<br>• a pointwise H-theorem (`R0/FiniteMarkovThermodynamics.lean:352`, `:500`);<br>• an iid variance bound, ≤ 1/n (`R0/BoundedLocalAssociationLearning.lean:673`);<br>• typed burn-in and sampling slots (`R0/LangevinEstimatorRefinement.lean:53`). | Ring gate: the gradcheck failed at 60 settle steps and passed at 400. The Nursery write estimator never settled. Stage 1 post-hoc R-hat was 1.029, which is fine (`S1:129`). | T-MIX |
| Finite-step descent | **CONDITIONAL.** `R0/EstimatorDescentMargin.lean:88` (unbuilt). The quadratic upper model is never discharged. F1 is first-order only. | Stage-1 steps descend. | T-SMOOTH |
| Joint (θ, K) descent while running | **PROVED-TOY / designed.** `R0/SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean:1178`; `R0/OscillatorProcessLearningBinding.lean:533` is conditional. | Stage-1 persistent chains are exactly this regime. They learn, and they lose. | T-SA |
| Continuous torus (F2) | **ABSENT** for the identity. The bridges are general (see §1.2). | Stage-1 test (a) is a finite-difference gradcheck on the torus body with all \|z\| ≤ 3. It is a validation gate, not a null. | F2 |
| Finite nudge | **PROVED-TOY:** `R0/BoundedLocalAssociationLearning.lean:235`. The general case is a doc note (`R0/FiniteTempEP.lean:195-201`). | A one-sided truncated nudge was destroyed (cos 0.006). | T-NUDGE |
| Soft vs hard clamp (F4) | **ABSENT.** `F1:80` says "HARD CONDITIONING ONLY". | The F4 gate was not run in stage 1 (`S1:126`). | F4 |
| Out-of-energy parameter laws (6 parameters) | **ABSENT.** The declared law cannot move a parameter that is not in the energy. There are partial in-energy routes: a static global gain or β through finiteTempEP, and directed *content* through an antisymmetric twist (`R0/BondTwistAlgebra.lean:91`, `R0/BondQuadrature.lean:100`). | Never run. | One named law per parameter; fix the architecture labels. |
| Credit across settles | **ABSENT** (grep). | Carry wall: 0.083 of the EP–BPTT gap goes to 0.028 when the carry is reset. | §4, target 5 |
| Static EP learner reaching BPTT's solution | **ABSENT.** No row in any map until this audit. | Ring gate: EP 0.200 against BPTT 0.907, with a faithful gradient. | A diagnosis first (§3c) |
| Coherence causal advantage | **ABSENT.** | Stage 1: periodicity decorative, since the non-periodic twin ties or beats. | Any separation result, formal or empirical |
| Learning thermodynamics | **IDENTITY-ONLY.** `F1:397`, `R0/FiniteNonequilibriumFreeEnergy.lean:77`. The only fluctuation theorem has one fixed kernel (`R0/FiniteOscillatorFluctuationTheorem.lean:383`). | Untestable with the stage-1 ledger: about 95% of the heat is data injection, and the couplings have no heat channel (`S1:58-61`). | A protocol fluctuation theorem; a physical heat channel for K updates |

---

## 3. Missing pieces, ranked by criticality

Criticality is the audit's 5–1 scale: 5 blocks the minimal adaptive path, 1 is off-path.

### 3a. Missing theorems (nothing in Lean states them)

| crit | theorem | what already exists to build on |
|---|---|---|
| 5 | **T-MIX.** For the fixed-K noisy grid chain: a spectral gap γ > 0, KL(p_t ‖ π) → 0, and Var(time average) ≤ 2·Var_π/(γT). | The pointwise H-theorem, `R0/FiniteMarkovThermodynamics.lean:352`; iid variance, `R0/BoundedLocalAssociationLearning.lean:673`; detailed balance, `R0/FiniteNoisyOscillatorThermodynamics.lean:183`. |
| 5 | **Cross-window temporal credit.** A bias bound for the leaky eligibility trace relative to exact RTRL, or a commit-slot reduction to static EP read from a retained trace. The NullBroadcast header (lines 23–27) says the alignment was only *measured*, at cos_S = +0.344, and that truncation is open. | `R0/NullBroadcast.lean:83` (the trace is antisymmetric); `R0/RewardCreditAlignment.lean:61` (toy forward score = BPTT). |
| 5 | **Basin-level retention and interference for coupling writes** (GAP-STABILITY-PLASTICITY). A write keeps old basins, with a capacity or interference law for shared pairwise K, or an obstruction. | `R0/RetentionPlasticity.lean:198`, `:226`, `:160`; `R0/ProtectedInnovationUpdate.lean:79`; `R0/NonorthogonalAddressedLearning.lean:30`; `R0/MultiwellPhaseMemoryCurvature.lean:304` (unbuilt). |
| 5 | **T-SMOOTH.** L-smoothness of the finite Gibbs KL or loss in κ. This discharges the quadratic upper model and gives a safe step size. | `R0/FiniteTempEP.lean:103` (tilt derivative); `R0/GibbsEntropy.lean:72` (d⟨u⟩/dβ = Var); `F1:283`. |
| 5 | **T-SA.** Projected stochastic approximation with Markov noise, for slow K and fast θ. | Designed toys only, plus the one-step `R0/EstimatorDescentMargin.lean:88`. |
| 4 | **F2.** `crossEntropy_hasDerivAt` on T^N with the Haar reference, proved directly by differentiating under the integral. | `F1:283` (finite); the bridges `R0/TorusHaarGibbsLimit.lean:550` and `R0/FinitePeriodicGeneratorConvergence.lean:529`. `:303` forbids the naive grid route. |
| 4 | **F4.** The soft-to-hard clamp bias goes to 0 as the gain h → ∞, with a rate from von Mises concentration. | `R0/Zeeman.lean:107`, `:129`. |
| 4 | **T-NUDGE.** An O(λ²) bias bound for the symmetric finite nudge, or the exact finite-λ free-energy-difference form obtained by integrating the tilt derivative. | `R0/FiniteTempEP.lean:103`; the toy `R0/BoundedLocalAssociationLearning.lean:235`. |
| 4 | **T-SENS / G4.** Settled-state sensitivity to the drive: Lipschitz and bi-Lipschitz margin transfer at a nondegenerate minimum. | PD Hessian `R0/GroundedLaplacian.lean:349`; `R0/TopOneMarginStability.lean:47`; `R0/MarginStablePhysicalSelection.lean:35`; `R0/ModeMap.lean:101`. |
| 4 | **Learning laws for the six out-of-energy parameters,** each with at least a first-order property. | The twist carrier `R0/BondTwistAlgebra.lean:91`; the differenced channel `R0/NullBroadcast.lean:135`. |
| 4 | **WORLD.** An environment kernel type, an interventional effect, and a single-writer invariant. | `R0/GroundedSymbolContract.lean:89` (abstract `GroundedReturn`). |
| 4 | **Variable binding.** A role-filler state and a composition theorem, respecting the proved boundary that the substrate adds phases and cannot multiply them. | `R0/GroundedSymbolContract.lean:178` (conditional); `R0/GaugeRooting.lean:80`; `R0/CharacterLattice.lean:40`. |
| 4 | **Soft-drive binding flow.** Instantiate the bounded autonomous field with Kuramoto + Zeeman, then apply LaSalle. | `R0/RestrictedKuramotoFlow.lean:13`; `R0/LaSalle.lean:149`. |
| 3 | **Homeostat legality.** A schedule block, and a theorem that the EP identity needs one fixed β across the free and ± phases. | `R0/EngineRuntimeBridge.lean:220`, `:262`. |
| 3 | **Driven thought.** A bounded, non-settling, non-collapsing regime of the driven body, with a stopping law. | `R0/NonreciprocalFlow.lean:309`, `:555`; `R0/StuartLandauReciprocalCLR.lean:560`. |
| 3 | **Mouth winner-selection dynamics and calibration.** | Algebra only, `R0/Mouth.lean:105-148`. The dynamics leg is declared OPEN at `:55`. |
| 3 | **Replay efficacy and consolidation.** | None. `R0/SequentialAddressedLearning.lean:35` covers orthogonal updates only. |
| 2 | **Learning thermodynamics.** A protocol fluctuation theorem with work at coupling updates, and a bipartite learning-rate bound. | `R0/FiniteOscillatorFluctuationTheorem.lean:383` (single kernel); `F1:397`. |

### 3b. Missing constructions that would discharge conditional theorems already in Lean

These are the cheapest way to turn existing work into guarantees. The theorem is already there;
only its premise needs building.

| crit | construction | discharges |
|---|---|---|
| 5 | **G1, a cohesive basin.** For K ≥ 0 and anchored connectivity, the set S_ρ = {\|Δφ_e\| ≤ ρ < π/2} is convex in the lift and has uniform μ = cos ρ · λ_min(grounded Laplacian). An energy sublevel set inside S_ρ is forward invariant. Uniqueness holds only within one winding sector (`R0/CycleWinding.lean:131`). | `R0/StrongPLMBasin.lean:115`, `:151` (settle rate, singleton ω-limit); `R0/BindingRelaxation.lean:148`; `R0/BindingContraction.lean:71`, `:105`; `R0/CueWithdrawalRecall.lean:142`; ω-limit nonemptiness. It also supplies the μ that T-SENS needs. |
| 5 | An estimator receipt built from dynamics (needs T-MIX). | `R0/LangevinEstimatorRefinement.lean:202`, `:219`, `:243` |
| 5 | The quadratic upper model for the Gibbs loss (from T-SMOOTH), plus adding `EstimatorDescentMargin` to the build. | `R0/EstimatorDescentMargin.lean:88` |
| 4 | The few-line instance of `ProtectedInnovationUpdate` on V = EuclideanSpace ℝ (Fin n × Fin n) through `kuramotoEnergy_eq_neg_inner`. | Energy-level retention on the real couplings, from `R0/ProtectedInnovationUpdate.lean:79`, `:97`. It does not give basin-level retention. |
| 4 | A TaskReadabilityBridge instance on the body: which state carries the trace (θ, K or winding index) and how it is read. | `R0/SpatialTemporalMemoryBridge.lean:186` |
| 4 | A `CueEntryReceipt`. The multiwell v2 run failed exactly at cue entry. | `R0/CueWithdrawalRecall.lean:26`, `:142` |
| 4 | A grounded-symbol carrier, with `surface_invariant` proved rather than assumed. | `R0/GroundedSymbolContract.lean:63`, `:178`, `:249`, `:288` (fields at `:281`) |
| 4 | Certified full-energy strict minima, with root and barrier enclosures, for N2. | `R0/CycleBarrier.lean:77`; `R0/CycleWinding.lean:221` |
| 3 | A Fold/NPD composition witness built from runtime data. | `R0/FoldRuntimeNPDComposition.lean:156` onward |
| 3 | A weak-process-limit certificate, plus path tightness. | `R0/OscillatorProcessLimit.lean:45`, `:59` |
| 2 | Build and register the unbuilt files. There are 22; the load-bearing ones are EPAlternation, StrongPLMBasin, EstimatorDescentMargin, MultiwellPhaseMemory(+Curvature) and SquareChainLearningLiveness. | Moves proven content into the registry. |

### 3c. Missing demonstrations (experiments against strongest matched nulls)

| crit | demonstration | why it matters |
|---|---|---|
| 5 | **A local in-substrate learner that beats its strongest matched null on any task.** The nulls are backprop, a fixed reservoir with a trained readout, KV, and the non-periodic twin. | Nothing in the program has done this. Stage 1 met its own refutation clause on T1 and T2 (`S1:72-75`). |
| 5 | **Fire an informative learned ear/mouth vehicle** (LM-SEMANTIC-EAR-MOUTH), with an oracle/BPTT informativeness gate first. | The ear and mouth have never had a valid test: void twice and FATAL twice. The block is process, not Lean. |
| 5 | **TEMPORAL-2 commit-slot credit** at delays 1, 4, 16 and 64, against passive carry, wrong-event eligibility and BPTT. | The carry wall is the one measured temporal failure. |
| 5 | **Basin-level continual retention**, A→B, against KV and replay under a forgetting budget. | Every oscillator arm forgets. So does backprop; only per-address storage keeps A. |
| 4 | **A diagnosis of the ring gate.** Is BPTT's 0.907 solution present as a stable equilibrium of the ridge-mouth EP objective at all, or does it live in the finite-depth transient that BPTT trains through and EP cannot see? | This decides whether the fix is a theorem, a different objective, or a different carrier. The GDU header's remark that "transient-borne competence" violates the steady-state clause (`R0/GduPrecondition.lean:5-10`) points at the second reading. That is my inference, not a result. |
| 4 | **WORLD-1**: a two-action environment against open-loop-replay and action-permutation nulls. | No world loop exists in any rig. |
| 3 | **Stronger nulls for the one-time positives.** BINDING-1 against a greedy propagator and a zero or positive-weight medium; SEPARATION-1's phase-scramble null. | Both "positives" currently lean on their weakest null. |
| 3 | **HOMEOSTAT-2**: an out-of-sample operating-point selector. | The one preregistered schedule test lost to the best static point. |
| 2 | **The stage-1 F4 gate and a soft-clamp arm.** | Cheap. It is needed before any soft-Zeeman ear. |
| 2 | **PI-1** on real hardware. | Cheap and independent. |

---

## 4. The smallest next formal targets that would matter most

Difficulty scale:

- **S**: days.
- **M**: one to four weeks.
- **L**: one to three months.
- **R**: research-open; it may close as an obstruction.

These are rough estimates for this Lean codebase with its current Mathlib.

| # | target | statement sketch | what it unlocks | difficulty | honest note |
|---|---|---|---|---|---|
| 1 | **G1: the cohesive basin for the clamped body** | On S_ρ, the clamped Hessian is at least cos ρ · (grounded Laplacian), so the energy is μ-strongly convex there. A sublevel set trapped inside S_ρ is forward invariant. Therefore settle is exponential and the limit is unique within the sector. | It discharges five conditional theorems at once (§3b, first row): the BODY-2 settle rate, binding uniqueness, cue recall, ω-limit nonemptiness, and the μ needed for T-SENS/G4. | **M.** The pointwise PD result `R0/GroundedLaplacian.lean:349` is the core; the new work is making it uniform on S_ρ plus the trapping argument. | This is the keystone for the memory and settle side. It does *not* give multi-memory capacity: one cohesive state per clamp per winding sector. |
| 2 | **T-SMOOTH plus a finite-step descent theorem** | For a finite grid, \|d²KL/dκ²\| ≤ β²·C, with C set by the number of edges since \|cos\| ≤ 1. With η < 2/L, one exact contrast step strictly lowers KL. | It closes F1's "first order only" limit and makes the conditional LEARNING chain real except for sampling. It also gives a step-size law you can use in stage 2. | **S–M.** It reuses the tilt derivative (`R0/FiniteTempEP.lean:103`) and `R0/EstimatorDescentMargin.lean:88`. | It cannot explain the stage-1 loss, because a correct small step still descends toward a poor solution. |
| 3 | **T-MIX for the fixed-K noisy grid chain** | The chain is reversible and irreducible, so γ > 0 and the time-average variance is at most 2·Var_π/(γT). Then build the `StagedEstimatorReceipt` sampling slot from it. | It turns "the identity" into "an estimator the running body computes". It is the premise that visibly failed in practice: the ring-gate under-convergence and the unsettled Nursery estimator. | **M** for the qualitative γ > 0 and the variance bound, via the Dirichlet form on a finite space. **R** for explicit rates in N and β. | My inference: rates are probably exponentially small in β·(barrier) at low temperature. That is exactly where EP is viable ("EP dies hot", `F/docs/BAND_INTERSECTION_2026-07-04.md:9-16`). If proved, that tension is itself a useful result. |
| 4 | **Retention: first the energy-level instance, then basin-level interference** | Step (a): instantiate `ProtectedInnovationUpdate` on K. Step (b): bound how much a bounded K write moves the basins of stored cohesive patterns (needs G1), or prove an obstruction for shared pairwise K. | It answers whether in-substrate continual memory is possible at all, or whether memory must live in addressed banks. Stage 1 says only KV keeps A. | **(a) S. (b) L–R.** | Step (b) is the real question. An obstruction would be as valuable as a positive result. |
| 5 | **Temporal credit, the right target** | **Not GDU.** GDU is a within-settle, static-input equivalence of EP and BPTT, and its steady-state premise is violated here (`R0/GduPrecondition.lean:5-10`, `:19-23`). Instead, either (a) bound the bias of the leaky eligibility trace against exact RTRL for the reciprocal body, or (b) prove a commit-slot reduction: a retained trace plus static EP at outcome time gives the delayed gradient. | It addresses the only measured temporal failure, the carry wall. | **L–R.** | Run TEMPORAL-2 first, since it will say which formal route is worth taking. Route (b) depends on retention (target 4). |
| 6 | **F2: the identity on the continuous torus** | Prove `crossEntropy_hasDerivAt` on T^N directly, by dominated differentiation under the Haar integral. The integrand is smooth and bounded on a compact space. | Formal fidelity to the body actually run; a prerequisite for any KL or thermodynamic statement about it. | **S–M.** Mathlib has the parametric-integral derivative lemmas. | Cheap closure but low information: the stage-1 gradcheck already agrees numerically, and F2 will not change any verdict. |
| 7 | **F4: soft-clamp bias** | As h → ∞, the soft-clamped marginal tends to hard conditioning, with an O(1/h) rate from von Mises concentration. | It licenses the soft-Zeeman ear the architecture specifies (LM:724). | **M.** | It matters only once an ear is trained. |
| 8 | **T-SA: two-timescale (θ, K) convergence** | Projected stochastic approximation with Markov noise converges to the stationary points of the Gibbs loss. | The "learning while running" guarantee. | **L.** Mathlib has no ODE-method infrastructure. | Defer. Targets 2 and 3 give most of the value first, and the experiments already run in this regime. |
| 9 | **Out-of-energy laws and the architecture labels** | (a) Relabel the six out-of-energy parameters, which currently claim a centered contrast that is identically zero for them. (b) For WIRE content, use the in-energy antisymmetric twist, which is EP-legal (`R0/BondTwistAlgebra.lean:91`, `R0/BondQuadrature.lean:100`). (c) For control, name a three-factor law and prove a first-order property. | It removes an internal inconsistency and gives each organ a legal law. | **(a) S. (b) S–M. (c) M.** | Mostly a design decision. |

**If you do only three:** target 1 (G1), target 2 (T-SMOOTH plus the step), and target 4a (the
energy-level retention instance). Each is S–M, and together they convert about eight existing
conditional theorems into guarantees about the body. Then run the TEMPORAL-2 and ring-gate
diagnoses before committing to targets 3, 5 or 8.

**What formal work cannot do.** None of these theorems will make the stage-1 learner beat backprop,
the reservoir, KV or the Gaussian twin. That is a design and demonstration question.

The one formal result that would bear on it is a *separation* result: a task the periodic
substrate provably solves with a local rule and a matched non-periodic or reservoir system cannot.
Nothing like that exists, and the stage-1 evidence points the other way at this scale.

---

## 5. What the language mind specifically lacks

**What the language path needs.** `PATH-CONTINUAL-LANGUAGE` (`LM:5925`) requires 13 organs:
WORLD, BODY, LEARNING, EAR, BINDING, RETENTION, SEPARATION, MOUTH, WIRE, N2, TEMPORAL, HOMEOSTAT
and LANGUAGE.

- LANGUAGE itself has no trainable parameters; it is the composition of the others.
- AGENCY and THOUGHT are replaced by an external script and ALLOW constants.
- HOMEOSTAT is live, so it is on the language path.

**The language claim.** `LM-LANGUAGE-CONTINUAL` links 0 Lean declarations.

| capability | what exists (Lean and evidence) | what is missing |
|---|---|---|
| **Sequence / next-symbol learning** | **Lean:** nothing sequential. F1 is a static joint over a finite window (`F1:283`). A conditional-likelihood form of F1 is near-trivial and low-value, because the gradient is already exact per settle.<br>**Evidence:** EP on a recurrent Kuramoto network learned a 12-token grammar to 0.637, against chance 0.083 and zeroth-order 0.205. That is the best native language-ish result the program has, and it still lost to BPTT at 0.720. | A local learner that carries sequence state across settles. This depends on temporal credit. |
| **Temporal credit** | **Lean:** Fin-2 toys only (`R0/RewardCreditControls.lean:300`; `R0/RewardCreditAlignment.lean:61`). GDU is a precondition only, and the wrong target.<br>**Evidence:** the carry wall, two thirds of the EP–BPTT gap. | §4, target 5, and TEMPORAL-2. |
| **A local learner that reaches the solution BPTT finds, even on a static task** | **Lean:** nothing.<br>**Evidence:** ring gate, EP 0.200 against BPTT 0.907 with a faithful gradient. | A diagnosis (§3c), then theory. This is a separate wall from the carry. |
| **Composition and binding** | **Lean:**<br>• the conditional ordered-composition contract `R0/GroundedSymbolContract.lean:178`;<br>• the proved boundary that phases add and never multiply (`R0/GaugeRooting.lean:80`, `R0/CharacterLattice.lean:40`), which the ring-gate probes confirmed: mean-field and linear reads cannot add phases, while a fixed twist ladder does (`F/STATE.md:484-487`);<br>• the reader no-go `R0/SU2ReadoutRank.lean:26`.<br>**Evidence:** the fixed oscillator reservoir *does* compose held-out combinations when read by a trained digital readout (T3: 0.427 bits); the in-substrate learner composes 0.000. | A variable-binding object; a local learner that exploits the representational capacity the reservoir shows. |
| **Grounding** (symbols tied to a world; language removable) | **Lean:** C1–C5 contract, never instantiated. Removability (`R0/GroundedSymbolContract.lean:288`) follows from the structure fields at `:281`, so it is assumed, not derived.<br>**Evidence:** the grounded-symbol v1.2 implementation was ruled FATAL; there is no world. | A world, a carrier that realizes the contract, and a language-removal ablation. |
| **Readout (mouth)** | **Lean:** SH-01 toy readout learning; general EP identities; winner selection OPEN.<br>**Evidence:** no valid learned-mouth test; forced readouts sit at the shuffle-null level, while an external linear map reaches 0.95–1.00 (LMEV-0033). | Readout efficacy on the settled body, winner-selection dynamics, calibration, and an informative vehicle. |
| **Semantic ear** | **Lean:** legality and EP identities only.<br>**Evidence:** the fixed imported map survives the settle at 0.742; no learned-ear verdict. | T-SENS, F4, and a learned-ear demo. |
| **Memory for language** (retention, archive) | **Lean:** energy-level and toy pieces (§2).<br>**Evidence:** KV wins language-memory comparisons: 1400/1824 against 1824/1824. SH-06 treatment scored 48.7%, below context-only at 50%. | Basin-level retention, noisy-key retrieval, and replay. |
| **Transformer ↔ oscillator bridge** (possibly part of what you remember as the "language mind" Lean) | **Lean:**<br>• the single-head attention write *is* a directed matrix / Lohe coupling (`R0/GeneralizedDirectedLoheField.lean:80`, `:88`, identity);<br>• a conditional continuous-depth limit (`R0/LoheContinuousDepthLimit.lean:252`);<br>• a conditional Jacobian bridge (`R0/AttentionResidualJacobianBridge.lean:41`).<br>All are claim-orphaned (`F/generated/living_mind_status.md:313-314`). | Any learning or performance content. These are directed, non-reciprocal couplings, so they sit outside EP. The architecture keeps the transformer–oscillator identity as a frontier claim (LM thesis boundary THESIS-TRANSFORMER). |
| **Homeostat for language** | **Lean:** dial identities only.<br>**Evidence:** the hand schedule lost. | A selector, and a schedule block that is legal during EP. |

**Bottom line for the language mind.** Lean has correct gradients for every in-energy
language-facing parameter: ear, mouth, successor carrier and couplings. It has the channel rules
and a set of 2-cell toys covering successor learning, reward credit and continual revision. The
language mind lacks three things that no identity supplies:

1. A way to learn *across time*: temporal credit and sequence carry.
2. A local learner that reaches good solutions even when its gradient is exact: the ring-gate wall.
3. Grounding in a world, through a symbol carrier that is actually instantiated.

It also lacks any demonstration that the native learner, rather than a trained digital readout on
a fixed oscillator reservoir, does something its matched baselines cannot.

---

## Appendix A. Checker corrections applied (the ones that change the picture)

1. **LEARNING, EP-as-running-rule and IF-BODY-LEARNING move from IDENTITY-ONLY to CONDITIONAL.**
   The estimator-budget and descent chain exists (`R0/LangevinEstimatorRefinement.lean:106`,
   `:219`; `R0/EstimatorDescentMargin.lean:88`). This credits your belief.
2. **MOUTH and MOUTH-3 move to PROVED-TOY.** SH-01 is a sampled-EP readout-risk decrease
   (`R0/BoundedLocalAssociationLearning.lean:1455`).
3. **AGENCY-2 and IF-AGENCY-LEARNING move to PROVED-TOY** for the state-derived gates
   (`R0/ContinualAssociationControls.lean:84`; `R0/FiniteRecordBudgetAdaptiveProcess.lean:407`).
   HOMEOSTAT-1 moves to IDENTITY-ONLY (`R0/GibbsEntropy.lean:72`). LANGUAGE-3 moves to PROVED-TOY
   (`R0/SquareChainLearningLiveness.lean:938`, unbuilt, not language). BINDING-3, SEPARATION-3 and
   IF-BINDING-LANGUAGE move from ABSENT to CONDITIONAL (`R0/GroundedSymbolContract.lean:178`).
4. **Over-credits removed.**
   - The clamp/F4 row and IF-EAR-BODY are not PROVED-GENERAL. Only the legality lemmas are
     general, and `zeemanEnergy` feeds no other theorem.
   - F2 is ABSENT for the identity, although its bridges are general.
   - AGENCY-1, IF-AGENCY-MOUTH, IF-EAR-ANALOG and IF-MOUTH-ANALOG move down.
   - IF-BODY-BINDING is inclusion-only, so effectively CONDITIONAL.
5. **Empirical over-credits removed.**
   - BODY-1, F2, MOUTH-1 and TEMPORAL-1 are consistency or parity checks with no null run.
   - LMEV-0050 beat only internal ablations.
   - BINDING-1 is AMBIGUOUS against sequential relaxation.
   - SEPARATION-1 never ran its phase-scramble null.
6. **Empirical under-credits added.**
   - The fixed reservoir E composes 0.427 on T3, so the 0.000 is the contrast rule's alone.
   - EP learned a grammar to 0.637.
   - The K carrier has development positives with reset and corruption controls.
   - The hand multiphase schedule was run, and lost.
   - Backprop also forgets task A (−1.412), so forgetting is not oscillator-specific.
7. **Framing fixes.**
   - GDU is not a cross-settle credit route.
   - The ring-gate failure is a separate wall from the carry wall.
   - "One cohesive state per clamp" holds only within a winding sector
     (`R0/CycleWinding.lean:131`, `:278`).
   - The RetentionPlasticity no-go covers rank-one writes only (`R0/RetentionPlasticity.lean:226`,
     with the escape at `:160`).
   - `forgetConnectedTaskSignal_not_injective` (`R0/SpatialTemporalMemoryBridge.lean:267`) is about
     a record type, not the dynamics.
   - The null-broadcast no-go kills only modulators multiplying the antisymmetric trace
     (`R0/NullBroadcast.lean:107`, `:135`).

## Appendix B. Verification and housekeeping

- **Re-opened declarations.** I re-opened more than 150 cited declarations at their cited lines,
  in three batches. All matched. A few mapper citations were off by one to three lines, and those
  are corrected here.
- **Build closure.** Recomputed from `F/Foundation.lean`: 240 files, 22 unbuilt. The unbuilt list
  includes BindingSettledState, CueWithdrawalRecall, EPAlternation, EndpointArrowBlind,
  EstimatorDescentMargin, ExecutableAssociationController and ExecutableAssociationKernel,
  MultiwellPhaseMemory and MultiwellPhaseMemoryCurvature, SquareChainLearningLiveness,
  StrongPLMBasin, SupportedKuramotoStationarity, and 7 SizeParametricStarChainJointAdaptiveProcessLocal* files.
  - BoundedDegreeLearningGadgetCascade is built. Its import chain is Foundation →
    SquareChainInfiniteVolume → SquareChainLocalLearning → TwoSquareLocalLearning →
    BoundedDegreeLearningGadgetProcess → BoundedDegreeLearningGadgetCascade. This corrects the
    memory checker's "outside the umbrella".
  - The local `.lake` is stale (184 oleans), so build status here comes from import closure, not
    artifacts.
- **Greps.** No mixing, spectral-gap or ergodic theorem for the noisy chain. The only hits are an
  unrelated decoder-operator gap (`R0/FoldCurrentIntegrity.lean:9`), a structure field
  (`R0/PersistenceQualifiedRichness.lean:38`) and prose (`R0/ModeMap.lean:33`). No RHEL,
  Lagrangian-EP, trajectory-EP or delay-line declaration. `StrictMonoGradOn` and
  `StrongMonoGradOn` appear only in the five files that define or consume them.
- **Scope of the evidence.** All stage-1 numbers are from one world seed and three learner seeds,
  in a creditless development run (`S1:1-30`). F1 is creditless and outside the repo.
