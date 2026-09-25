# Gap map, group BODY-LEARNING: WORLD, BODY, LEARNING, EAR (plus clocks and learning interfaces)

Read-only survey, 2026-09-22. Foundation repo `/Users/parzival/workspace/foundation-main` @ `d6ce82b5`
(working tree clean after this pass). Question under test (the owner's belief): *"we had in Lean most of
the mechanisms we needed for learning … and for our language mind."* This file answers it for the
WORLD / BODY / LEARNING / EAR slice of `living_mind.json`, its six clocks, its 13 inbound interfaces
and the 11 LEARNING fan-out interfaces.

## 0. How to read this

**Path prefixes.** `F/` = `/Users/parzival/workspace/foundation-main/`. `R0/` =
`F/Foundation/Rung0_Substrate/`. `LM:n` = line n of `F/program/architecture/living_mind.json`.
`SP/` = `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/`.
`F1` = the creditless candidate `SP/negentropy_loop/lean/CoherenceContrastKL.lean` (not in the repo, not
registered). `STAGE1` = `SP/negentropy_loop/results/analysis/STAGE1_RESULTS.md`.

**Verification.** I opened every Lean `file:line` cited below in this session, either by printing the
statement or by grepping the declaration line and reading its context. **UNBUILT** marks a file outside the
`Foundation.lean` import closure: I grepped `F/Foundation.lean` for the module name and found 0 hits. Those
files compile only when compiled alone and are not checked by CI. I compiled F1 once, as a byte copy at
`SP/gapmap/F1_confirm.lean` (sha256 `b9987e6b…92a1`, identical to the current F1). `lake env lean` exited 0
in 49 s. It reported 41 `#print axioms` lines, 0 `sorryAx` and 0 errors (`SP/gapmap/F1_confirm.log`). The
older `SP/negentropy_loop/lean/compile.log` was for a previous sha (`b3fe…`).

**Formal status**, one per row. I assign it from the strongest Lean result that bears on the mechanism the
architecture names:

| status | meaning |
|---|---|
| PROVED-GENERAL | Applies to the object the architecture names. |
| PROVED-TOY | Fin 2, 4-point grids, designed families, or any finite phase grid when the object is the continuous-torus body. The body actually run in stage 1 is a continuous-torus Euler–Maruyama Langevin body (`SP/negentropy_loop/ARCHITECTURE.md` §2). |
| CONDITIONAL | The load-bearing premise is a supplied receipt, field or hypothesis that nothing constructs, or a specification proved by `rfl` with no refinement to a runtime. |
| IDENTITY-ONLY | A correct identity, such as a gradient formula, that says nothing about whether the mechanism performs. |
| ABSENT | No Lean result bears on the mechanism. |

**Empirical status.**

- DEMONSTRATED-VS-NULL: the row's *own* listed nulls, or stronger ones, were run and beaten. Gradient
  checks count only at identity level, and I say so wherever I use them.
- RUNS-BUT-LOSES: the mechanism ran and did not beat its strongest matched null.
- NOT-RUN: no valid verdict exists. Void and infeasible runs count as NOT-RUN, and partial positives
  appear in the evidence text.

**Criticality** runs from 1 to 5 and measures how much the critical path (`LM` `critical_path`, and
PATH-MINIMAL-ADAPTIVE / PATH-CONTINUAL-LANGUAGE) depends on the row.

---

## 1. Short answer for this group

**Credit: what really is in Lean, and it is real.**

1. **The body is a genuine gradient system (PROVED-GENERAL).** This covers the deterministic,
   frozen-amplitude, fixed-coupling Kuramoto flow on any finite graph.
   - The gradient: `R0/Kuramoto.lean:79`.
   - Every ω-limit point is critical: `R0/KuramotoFlowGlobal.lean:338`.
   - A directed coupling cannot act inside the energy: `R0/Cancellation.lean:178`.
2. **The exact learning gradient exists, at finite-state generality (IDENTITY-ONLY, but correct and general).**
   - Finite-temperature EP: `R0/FiniteTempEP.lean:206`.
   - F1 adds three things. The clamped-minus-free coherence contrast is exactly −β⁻¹·∂KL(data‖model marginal)
     on any finite visible × hidden space (`F1:283`). It holds on the literal Kuramoto phase grid (`F1:506`).
     And the *simultaneous all-edge* contrast rule with weight decay is a first-order descent direction of
     the regularized KL (`F1:738`).
   - This is the Boltzmann-machine / directional-unit-BM rule (Ackley–Hinton–Sejnowski 1985; Zemel et al.
     1992/95), and finite-T EP is Scellier–Bengio 2017 App. C in finite form. Both are classical, now
     kernel-checked against Foundation conventions.
3. **The input channel is legal (PROVED-GENERAL).** The soft Zeeman clamp keeps the driven energy bounded
   below for every K, h, φ (`R0/Zeeman.lean:107`). Its force is diagonal per site (`:129`). Both h and φ are
   EP-trainable (`:170`, `:197`).
4. **Finite stochastic thermodynamics of a fixed-K noisy Kuramoto grid chain.**
   - Gibbs detailed balance: `R0/FiniteNoisyOscillatorThermodynamics.lean:183`.
   - A trajectory H-theorem, dKL/dt = −σ: `R0/FiniteMarkovThermodynamics.lean:458`.
   - An integral fluctuation theorem (IFT): `R0/FiniteOscillatorFluctuationTheorem.lean:588`.
   - Negentropy = KL to Gibbs: `R0/FiniteNonequilibriumFreeEnergy.lean:64,77`.
   - F1 ties the learning contrast to the K-derivative of the excess free energy (`F1:397`).
5. **Sharp negative design results (PROVED-GENERAL).**
   - A global scalar reward on the XY eligibility trace is null on the reciprocal couplings (`R0/NullBroadcast.lean:107,176`).
   - Bare CLR cannot serve two targets (`R0/CLRCouplingFieldDynamics.lean:161`).
   - A shared-coupling write cannot both retain and store (`R0/RetentionPlasticity.lean:226`).
6. **End-to-end learning theorems exist only for toys or designed families.**
   - SH-01 is sampled finite-nudge EP on 2 cells with binary phases. It improves risk with probability ≥ 31/32
     (`R0/BoundedLocalAssociationLearning.lean:1455`).
   - A designed CLR joint phase/coupling jump process finishes its curriculum almost surely in polynomial
     time (`R0/SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean:1178`).

**What is missing**, ranked by criticality. Each item is a *theorem or construction*; §4 gives precise
statements.

1. **The estimator from the running dynamics (ABSENT).** Nothing proves the body's own chain mixes or
   converges to Gibbs. There is no spectral gap, no ergodic average and no concentration of time-averaged
   bond cosines. There is only the pointwise H-theorem. So nothing connects "run the body" to "you now hold
   the averages the identity needs".
2. **Descent while running (PROVED-TOY only).** There is no two-timescale / stochastic-approximation
   theorem for the joint (θ, K) dynamics. There is no finite-step descent (L-smoothness) either: F1 is
   first-order only (`F1:77`).
3. **The continuous torus (PROVED-TOY).** All learning identities are `Fintype`. Grid laws converge weakly
   to the torus Gibbs law (`R0/TorusHaarGibbsLimit.lean:550`), but they are mutually singular with Haar
   (`:303`), so the derivative identity is not transported.
4. **The finite nudge.** It is a doc note in general (`R0/FiniteTempEP.lean:195-201`), and proved only for
   the SH-01 toy (`R0/BoundedLocalAssociationLearning.lean:235`).
5. **The soft-clamp bias (ABSENT).** F1's "clamped" average is hard conditioning (`F1:80`). The
   soft-Zeeman-to-hard bias bound (F4) does not exist.
6. **A learning law for the six out-of-energy parameters routed through LEARNING (ABSENT).** These are
   WIRE, TEMPORAL, ARCHIVE, HOMEOSTAT, THOUGHT and AGENCY. `living_mind.json` labels all six
   "centered contrast" (e.g. `LM:1571-1581`). That contrast is identically zero for a parameter outside the
   energy.
7. **Temporal credit, retention and basin preservation for coupling learning.** Toy results and no-go
   results exist; there is no positive theorem.
8. **WORLD and the semantics of the EAR: nothing.**
9. **A learning-thermodynamics inequality (ABSENT).** There is no bits-per-entropy-production result, and
   no fluctuation theorem with a protocol at coupling updates: the one IFT uses a single fixed kernel
   (`R0/FiniteOscillatorFluctuationTheorem.lean:383`).

**Empirically, no rung in the group is closed** (`F/generated/living_mind_status.md` "Architecture rungs":
all open). The one place the actual body learns by a local rule is stage 1. There the contrast rule learns:

- A1_replica reaches 0.420 bits on T1, 62% of Bayes.
- It beats random updates at matched heat, the same rule on shuffled data, and the frozen body.

But it **loses** on every task to backprop (D), to fixed oscillator reservoirs with a trained readout (E)
and to a KV store (F). On T3 it ties full KV at about 0 bits. A non-periodic Gaussian twin (C) running the
same rule ties it on T1 and beats it on T2/T3. Every oscillator variant forgets task A below the prior
(`STAGE1` §1, §3.3, §3.5, §4.1).

**Verdict on the belief, for this group.** It is half right. Lean holds the **gradient formulas and
legality conditions** the learning mechanism needs, at finite-state generality, and they are real theorems.
But it holds **none of the runtime theorems** that would make them a mechanism for the body we actually run:

- the body's own dynamics deliver the averages;
- updates made while it runs descend;
- this holds on the continuous torus with a soft clamp;
- learned structure is kept.

Lean also has nothing for WORLD, EAR semantics, or learning laws for out-of-energy parameters. Only 4 of 51
rows are PROVED-GENERAL, all structural (the body's gradient structure, clamp legality). The learning core
is IDENTITY-ONLY, and 20 of 51 rows are ABSENT. Four rows are empirically DEMONSTRATED-VS-NULL, and all four
are identity- or instrument-level checks, not capability.

---

## 2. Summary table (51 rows)

| # | row | formal | empirical | crit |
|---|---|---|---|---|
| 1 | WORLD (organ) | ABSENT | NOT-RUN | 4 |
| 2 | BODY (organ) | PROVED-GENERAL | RUNS-BUT-LOSES | 5 |
| 3 | LEARNING (organ) | IDENTITY-ONLY | RUNS-BUT-LOSES | 5 |
| 4 | EAR (organ) | IDENTITY-ONLY | NOT-RUN | 5 |
| 5 | C0 fast settle | CONDITIONAL | RUNS-BUT-LOSES | 5 |
| 6 | C1 two-phase learning update | CONDITIONAL | RUNS-BUT-LOSES | 5 |
| 7 | C2 directed step (exclusion from C1) | CONDITIONAL | NOT-RUN | 3 |
| 8 | C3 replay into EAR | ABSENT | NOT-RUN | 2 |
| 9 | C4 homeostatic schedule (exclusion) | ABSENT | NOT-RUN | 3 |
| 10 | C5 world action/consequence | ABSENT | NOT-RUN | 4 |
| 11 | IF-MOUTH-WORLD | ABSENT | NOT-RUN | 3 |
| 12 | IF-WORLD-EAR | ABSENT | NOT-RUN | 4 |
| 13 | IF-BODY-LEARNING | IDENTITY-ONLY | RUNS-BUT-LOSES | 5 |
| 14 | IF-TEMPORAL-LEARNING | PROVED-TOY | RUNS-BUT-LOSES | 4 |
| 15 | IF-AGENCY-LEARNING | ABSENT | NOT-RUN | 2 |
| 16 | IF-LEARNING-BODY | CONDITIONAL | RUNS-BUT-LOSES | 5 |
| 17 | IF-EAR-BODY | PROVED-GENERAL | NOT-RUN | 5 |
| 18 | IF-HOMEOSTAT-BODY | ABSENT | NOT-RUN | 3 |
| 19 | IF-WIRE-BODY | CONDITIONAL | NOT-RUN | 3 |
| 20 | IF-BODY-EAR | ABSENT | NOT-RUN | 2 |
| 21 | IF-LEARNING-EAR | IDENTITY-ONLY | NOT-RUN | 4 |
| 22 | IF-ARCHIVE-EAR | ABSENT | NOT-RUN | 2 |
| 23 | IF-AGENCY-EAR | ABSENT | NOT-RUN | 1 |
| 24 | IF-LEARNING-MOUTH | IDENTITY-ONLY | NOT-RUN | 4 |
| 25 | IF-LEARNING-{BINDING, SEPARATION, N2} (in-energy) | IDENTITY-ONLY | RUNS-BUT-LOSES | 4 |
| 26 | IF-LEARNING-{WIRE, TEMPORAL-PARAM, ARCHIVE, HOMEOSTAT, THOUGHT, AGENCY} (out-of-energy) | ABSENT | NOT-RUN | 4 |
| 27 | IF-LEARNING-TEMPORAL (eligibility receipt) | PROVED-TOY | NOT-RUN | 3 |
| 28 | WORLD-1 | ABSENT | NOT-RUN | 4 |
| 29 | WORLD-2 | ABSENT | NOT-RUN | 3 |
| 30 | BODY-1 | PROVED-GENERAL | DEMONSTRATED-VS-NULL (consistency only) | 5 |
| 31 | BODY-2 | CONDITIONAL | RUNS-BUT-LOSES | 5 |
| 32 | BODY-3 | ABSENT | RUNS-BUT-LOSES | 4 |
| 33 | LEARNING-1 | IDENTITY-ONLY | DEMONSTRATED-VS-NULL (identity only) | 5 |
| 34 | LEARNING-2 | CONDITIONAL | NOT-RUN | 5 |
| 35 | LEARNING-3 | PROVED-TOY | RUNS-BUT-LOSES | 5 |
| 36 | EAR-1 | ABSENT | NOT-RUN | 4 |
| 37 | EAR-2 | IDENTITY-ONLY | NOT-RUN | 5 |
| 38 | EAR-3 | ABSENT | NOT-RUN | 4 |
| 39 | M: EP / contrast as the *running* rule | IDENTITY-ONLY | RUNS-BUT-LOSES | 5 |
| 40 | M: coherence contrast = exact KL gradient (F1) | IDENTITY-ONLY | RUNS-BUT-LOSES | 5 |
| 41 | M: finite grid vs continuous torus (F2) | PROVED-TOY | DEMONSTRATED-VS-NULL (identity only) | 4 |
| 42 | M: finite nudge | PROVED-TOY | RUNS-BUT-LOSES | 4 |
| 43 | M: mixing / convergence to Gibbs | ABSENT | RUNS-BUT-LOSES | 5 |
| 44 | M: two-timescale joint (θ, K) convergence | PROVED-TOY | RUNS-BUT-LOSES | 5 |
| 45 | M: native CLR as a learning rule | CONDITIONAL | RUNS-BUT-LOSES | 3 |
| 46 | M: clamp / Zeeman input (soft vs hard, F4) | PROVED-GENERAL | NOT-RUN | 4 |
| 47 | M: ω-drive legality | ABSENT | RUNS-BUT-LOSES | 3 |
| 48 | M: Stuart–Landau amplitudes | IDENTITY-ONLY | NOT-RUN | 2 |
| 49 | M: growth (Nursery Growth Gate, bounded degree, spawn/prune) | PROVED-TOY | NOT-RUN | 3 |
| 50 | M: learning thermodynamics (negentropy, EP per learned bit) | IDENTITY-ONLY | NOT-RUN | 2 |
| 51 | M: BODY bath_and_work / first-law accounting (EX-WORK) | ABSENT | DEMONSTRATED-VS-NULL (instrument only) | 2 |

**Counts.**

- Formal: PROVED-GENERAL 4, PROVED-TOY 7, CONDITIONAL 8, IDENTITY-ONLY 12, ABSENT 20.
- Empirical: DEMONSTRATED-VS-NULL 4 (identity or instrument level only), RUNS-BUT-LOSES 18, NOT-RUN 29.
- Criticality 5: 18 rows. Only BODY-1 and LEARNING-1 have a demonstrated result, and both are formal
  consistency checks, not capability.

---

## 3. Row details

### 3.1 Organs

**1. WORLD — external world and viability boundary** (`LM:55-147`; claim LM-WORLD-ACTION-LOOP).

- *Needed:* a frozen environment transition law. It needs a single-producer `action` input (C5),
  `observation` and `outcome` outputs (C5), and causal action interventions against a predeclared
  viability signal. GAP-GROUNDED-WORLD-ACTION-LOOP (`LM:6515`) names the Lean target: "typed environment
  transition interface".
- *Lean:* none. `F/program/claims/LM-WORLD-ACTION-LOOP.json` has `formalization.lean_decls: []`. Two nearby
  objects are not it:
  - `R0/GroundedSymbolContract.lean:22` (`GroundedEffect` with WorldPath/SensorPath/Consequence) and `:63`
    are generic and conditional ("does not assert that any current carrier … realizes the premises",
    header `:1-7`).
  - `R0/TwoActualJumpAdaptiveProcess.lean:108` (`Law`) has an `Action` type, but it is the coupling-write
    actuator (`actuator : Coupling → Action → Phase → Phase → Coupling`), not a world.
- *Formal:* ABSENT. *Empirical:* NOT-RUN. WORLD-1 and WORLD-2 are open with no packet. The stage-1
  "worlds" are iid prototype data generators with no action channel.
- *Missing:*
  - Lean: an environment kernel type (state, action, observation, outcome); an interventional-effect
    definition; a single-writer invariant for the action port.
  - Demo: a two-action environment with open-loop-replay and action-permutation nulls.

**2. BODY — reciprocal energy body** (`LM:149-378`; state "formal-core-closed_behavior-mixed").

- *Needed:* a finite reciprocal body with a certified finite-depth settle. Outputs: phase_state,
  free/nudged local_statistics, root_identity and diagnostics. Inputs: sensory_drive, parameter_update,
  bath_and_work, homeostatic_schedule and directed_force.
- *Lean, PROVED-GENERAL for the object LM-BODY-RECIPROCAL names:*
  - `R0/Kuramoto.lean:36`: `kuramotoEnergy`, frozen amplitude, H = −Σ K cos Δφ.
  - `:51`: bounded below.
  - `:79`: `kuramoto_hasGradientAt`.
  - `R0/KuramotoFlowGlobal.lean:338`: `kuramoto_converges_to_PLMs`, the ω-limit ⊆ {∇H = 0}. It holds for any
    n and any real K, built on a global Flow and the generic Hilbert-space LaSalle (`R0/LaSalle.lean:149`).
  - `R0/Cancellation.lean:178`: only symPart K enters the gradient.
  - `R0/EngineRuntimeBridge.lean:108`: the runtime drift normalization under reciprocity.
- *Noisy body:* only finite phase-grid chains at fixed K are covered. They are Gibbs detailed balance
  (`R0/FiniteNoisyOscillatorThermodynamics.lean:183`) and sparse single-site stationary
  (`R0/SparseNoisyOscillatorThermodynamics.lean:579`). The IFT file disclaims "a continuum Langevin limit,
  stochastic differential equation well-posedness" (`R0/FiniteOscillatorFluctuationTheorem.lean:13-16`).
- *Formal:* PROVED-GENERAL for the deterministic T = 0 flow, with caveats:
  - the ω-limit is not shown nonempty and trajectories are not shown to converge to a point (the flow lives
    on ℝⁿ, and there is no Łojasiewicz argument);
  - there is nothing for the T > 0 Langevin body that stage 1 actually runs, with its complex K + L
    couplings (`SP/negentropy_loop/ARCHITECTURE.md` §2).
- *Empirical:* RUNS-BUT-LOSES.
  - LMEV-0006 is a development-tier result: energy non-increasing and forgeries rejected, n = 8, no task.
  - On function (BODY-3), stage-1 fixed reservoirs E_pos / E_signed beat the learned body on T1/T2/T3
    (`STAGE1` §1 table, §3.5).
- *Missing:*
  - A Langevin-on-torus body: existence and uniqueness of the stationary Gibbs law of the SDE, and
    convergence to it.
  - Local exponential settle near nondegenerate PLMs (row 5).
  - The amplitude refinement (row 48).

**3. LEARNING — runtime local learning law** (`LM:380-526`; state "exact-gibbs-theorem_runtime-open").

- *Needed:* it reads free/nudged local statistics, the task nudge, temporal credit and the agency gate on
  C1. It emits owner-scoped deltas and a scheduler receipt. Assumptions: a finite Gibbs ensemble, a legal
  nudge, overlay and homeostat frozen.
- *Lean:*
  - `R0/FiniteTempEP.lean:206` `finiteTempEP`: ∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged, for any finite ι and scalar
    K. The K-face is `:150`.
  - `F1:283` `crossEntropy_hasDerivAt`: d/dK CE = −β(Σ q⟨u'⟩_clamped − ⟨u'⟩_free).
  - `F1:738` `kuramoto_contrastRule_descent`: the all-edge rule is a first-order descent direction of
    KL + (βλ/2)‖κ‖².
  - The toy end-to-end result is `R0/BoundedLocalAssociationLearning.lean:1455`, and the designed-process
    capstone is `R0/SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean:1178`.
  - Negative results: `R0/CLRCouplingFieldDynamics.lean:161`, `R0/NullBroadcast.lean:107`,
    `R0/RetentionPlasticity.lean:226`.
- *Formal:* IDENTITY-ONLY.
- *Empirical:* RUNS-BUT-LOSES.
  - Stage 1: A1 learns 0.420 bits on T1 but loses to D, E and F on every task, and C ties or beats it
    (`STAGE1` §1, §3.3, §3.5).
  - EP vehicle: 0.637 against BPTT 0.720 (`F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:23`).
  - Ring-gate: EP 0.200 ≈ frozen 0.215 ≈ chance with a faithful gradient (`F/STATE.md:492-496`).
- *Missing:* the runtime chain in rows 39–44 and 16, plus any win over D, E and C.

**4. EAR — semantic and sensory ear** (`LM:528-760`; state "formal-trainability-closed_semantics-open").

- *Needed:* a trainable in-energy soft-Zeeman map (`LM:724`) that outputs a bounded U(1)-covariant phase
  drive and a semantic key. Semantically equivalent inputs must give nearby useful drives, the map must be
  learned locally, and it must generalize to held-out paraphrases.
- *Lean:*
  - `R0/Zeeman.lean:69` defines `zeemanEnergy`; `:78` proves it is bounded below.
  - `:107` `drivenEnergy_bddBelow` holds for any K, h, φ and n.
  - `:129` gives the diagonal per-site gradient.
  - `:170` `zeemanEarMagEP` and `:197` `zeemanEarPhaseEP` are `finiteTempEP` instantiations.
  - The claim itself says "Lean proves soft-Zeeman field legality and EP trainability, not semantic
    invariance" (`F/program/claims/LM-EAR-SEMANTIC.json` scope).
- *Formal:* IDENTITY-ONLY. Legality is general; trainability is the identity; semantics are absent.
- *Empirical:* NOT-RUN. No valid learned-ear verdict exists:
  - LMEV-0035 is a void EP ear-mouth vehicle (BPTT ceiling 0.2333 below chance 0.25);
  - LMEV-0036 records two FATAL built-rig reviews;
  - semantic ear-mouth v1–v1.6 never fired.
  - *Partial:* a fixed meaning-aware map M-1 reaches 0.742 against the golden hash's 0.091 (chance 0.125),
    at verdict scale over 3 seeds (`F/experiments/ep_kuramoto/drive_maps_verdict_results.json`, `means`).
- *Missing:*
  - Lean: a sensitivity theorem, i.e. that the settled state is C¹ / Lipschitz in (h, φ) at a
    nondegenerate minimum.
  - Lean: the soft-clamp bias bound (F4).
  - Demo: a learned ear against hash, random projection and a same-substrate oracle on disjoint
    paraphrases.

### 3.2 Clocks

**5. C0 — fast physical settle** (`LM:23`).

- *Needed:* settle to the certified equilibrium within a declared error at finite depth (BODY-2).
- *Lean:*
  - ω-limit inclusion only: `R0/KuramotoFlowGlobal.lean:338`, and for the clamped flow
    `R0/RestrictedKuramotoFlow.lean:361`.
  - The rate is conditional: `R0/StrongPLMBasin.lean:115` (exponential contraction) and `:151` (singleton
    ω-limit). Both assume uniform strong monotonicity μ on a forward-invariant set. **UNBUILT**
    (imported only by the also-unbuilt CueWithdrawalRecall).
- *Formal:* CONDITIONAL.
- *Empirical:* RUNS-BUT-LOSES. The settle runs (LMEV-0006), and a Fiedler-deflated settle was 2.42× faster.
  But critical slowing needs N* ≈ 1899–2776 steps, and Nursery write estimates at 856 and 1712 steps
  agreed only at cos 0.145 / 0.408. The Nursery token is WRITE_ESTIMATOR_SETTLING_BOTTLENECK. All of these
  come via `SP/inventory/H_history.md` Era C and Era D (the Aug 25 row).
- *Missing:*
  - Local exponential convergence at a nondegenerate PLM for the Kuramoto flow, i.e. discharging the
    StrongPLMBasin premises from Hessian positive-definiteness near the point.
  - An Euler / f32 discretization error bound.

**6. C1 — local two-phase learning update** (`LM:28`).

- *Needed:* free and ±nudge measurements with overlay and homeostat frozen, then one owner-scoped write.
- *Lean:*
  - `finiteTempEP` (`R0/FiniteTempEP.lean:206`).
  - The scheduler specification: `R0/EngineRuntimeBridge.lean:262` `epMeasurementState_safe` (proved by
    `rfl`) and `:271` `epUpdateState_trainable_iff` (only `energyFast` is trainable).
  - Block enum `:220`: energyFast, energySlow, directedOverlay, successor, naturalFrequency,
    clampAndTarget, readout. There is **no noise or temperature block**.
  - `R0/EPAlternation.lean:71,114` (**UNBUILT**).
  - The file itself says "No theorem here claims the Rust scheduler refines this specification"
    (`R0/EngineRuntimeBridge.lean:24-26`).
- *Formal:* CONDITIONAL. *Empirical:* RUNS-BUT-LOSES (stage 1).
- *Missing:* a refinement proof for the runtime scheduler; noise/temperature as a frozen block; the
  multi-epoch effect of C1 writes (row 44).

**7. C2 — directed transition, as seen by BODY/LEARNING** (`LM:33`; global invariant `LM:10`).

- *Needed:* the directed force acts only on C2 and is hard-off during C1.
- *Lean:*
  - `R0/Cancellation.lean:178`: the antisymmetric K is invisible to the energy gradient.
  - `R0/NonreciprocalFlow.lean:110`: directed flow = −½∇H(symPart) + an antisymmetric residual.
  - `R0/EPAlternation.lean:114` (**UNBUILT**): pointwise field equality in measurement slots. It "does not
    infer trajectory equality".
- *Formal:* CONDITIONAL.
- *Empirical:* NOT-RUN. PROFILE-MINIMAL-ADAPTIVE hard-wires `zero_wire` into BODY `directed_force`
  (binding BIND-MINIMAL-BODY-ZERO-WIRE), and the overlay learning law is an open problem.
- *Missing:*
  - Trajectory no-leak: field equality plus ODE uniqueness gives trajectory equality.
  - A bound on how a C2 epoch's warm start biases the next C1 contrast.

**8. C3 — replay into the EAR** (`LM:38`).

- *Needed:* a bounded replay drive into EAR (IF-ARCHIVE-EAR).
- *Lean:* none in this group. *Formal:* ABSENT.
- *Empirical:* NOT-RUN. Replay is bound hard-off in the minimal, continual-language, Pi and analog
  profiles (BIND-*-EAR-REPLAY-OFF).
- *Missing:* everything; this is low priority for this group.

**9. C4 — homeostatic schedule, as seen by BODY/LEARNING** (`LM:43`).

- *Needed:* the schedule (phase, noise, coupling) is applied only outside forbidden contrast phases.
- *Lean:* none. `EPParameterBlock` (`R0/EngineRuntimeBridge.lean:220`) cannot even express "temperature
  frozen during contrast".
- *Formal:* ABSENT.
- *Empirical:* NOT-RUN in the loop. The minimal profile binds `frozen_schedule`. There is a toy
  band-intersection finding that EP learns at T = 0.1 and fails at T = 0.3 (via H_history Era C).
- *Missing:*
  - A schedule-legality specification.
  - A bound on the contrast bias when β changes between windows, e.g. warm-start from a
    different-temperature state.

**10. C5 — world action and consequence** (`LM:48`).

- *Needed:* the action → world → observation/outcome epoch.
- *Lean:* none. *Formal:* ABSENT. *Empirical:* NOT-RUN.
- *Missing:* the same as row 1.

### 3.3 Inbound interfaces

**11. IF-MOUTH-WORLD** (`LM:3492`).

- *Needed:* only the rendered action mutates the world; parallel writers are rejected.
- *Formal:* ABSENT. *Empirical:* NOT-RUN.
- *Missing:* a single-writer state-machine lemma and the WORLD-1 demo.

**12. IF-WORLD-EAR** (`LM:3523`).

- *Needed:* grounded observations with provenance, delivered next epoch (C5 → C0).
- *Formal:* ABSENT.
- *Empirical:* NOT-RUN. Stage 1 injects iid data by hard clamp; there is no action-conditioned stream.

**13. IF-BODY-LEARNING** (`LM:3554`).

- *Needed:* free/nudged *local* sufficient statistics with a scheduler receipt.
- *Lean:*
  - The statistic for edge e is exactly that edge's cos Δφ: `F1:471` (any finite edge set, one edge at a
    time) and `F1:506` (the literal phase grid).
  - The general u' form is `R0/FiniteTempEP.lean:206`.
  - Locality holds by the form of the energy.
  - *Nothing* proves these averages can be estimated from the running body (row 43).
- *Formal:* IDENTITY-ONLY.
- *Empirical:* RUNS-BUT-LOSES.
  - The stage-1 persistent / CD-k statistics drive learning.
  - 8× more chains (B_precise) add +0.063 bits on T1 (z 7.3), so estimator noise costs bits.
  - The learner still loses to D, E and C (`STAGE1` §3.4–3.5).
  - The Nursery write estimator did not converge.
- *Missing:*
  - A variance bound for time-averaged bond cosines under the grid chain (via spectral gap).
  - The bias of persistent and CD-k chains.

**14. IF-TEMPORAL-LEARNING** (`LM:3585`).

- *Needed:* delayed credit causally changes the owner-scoped delta.
- *Lean:*
  - `R0/NullBroadcast.lean:107` `symUpdate_broadcast_null` and `:176`
    `traceLaw_globalScalar_kuramotoGrad_null`: a global scalar times the XY-torque trace is null on
    reciprocal K and exerts zero force. This is general.
  - `:135`: the differenced δᵢ − δⱼ channel is non-null, shown by a Fin 2 witness.
  - SH-04b reward-gated credit on the SH-01 2-cell Boolean learner
    (`R0/RewardGatedSuccessorCredit.lean:1-6`; `R0/RewardCreditAlignment.lean:79,131`;
    `R0/DelayedSuccessorEligibility.lean:105`).
- *Formal:* PROVED-TOY.
- *Empirical:* RUNS-BUT-LOSES. In the EP vehicle, EP scores 0.637 and BPTT 0.720, and the deficit is the
  cross-window carry (`F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:8-33`).
- *Missing:*
  - A physical local source of the differenced per-site error.
  - A trajectory-EP / RHEL-type identity for a reciprocal body.
  - A demo against BPTT.

**15. IF-AGENCY-LEARNING** (`LM:3616`).

- *Needed:* the learn/hold gate changes updates, not observations.
- *Formal:* ABSENT. Nursery transaction lemmas such as `R0/NurseryTransactionLifecycle.lean:69` are commit
  bookkeeping, not this.
- *Empirical:* NOT-RUN. The profiles bind a constant ALLOW (BIND-MINIMAL-LEARNING-ALLOW and others).

**16. IF-LEARNING-BODY** (`LM:3647`; parameter `LM:340`, bounds ±declared_max).

- *Needed:* an owner-scoped, bounded, symmetric delta with a legality receipt, applied on C1.
- *Lean:*
  - `R0/EngineRuntimeBridge.lean:271`: only `energyFast` is writable.
  - `R0/CLRCouplingFieldDynamics.lean:62`: a reciprocal Euler write, operator-split (header `:9-13`).
  - `F1:738`: the direction of the write.
  - There is **no bounded-update invariant**, even though GAP-STABILITY-PLASTICITY (`LM:6490`) names it as
    a Lean target.
- *Formal:* CONDITIONAL.
- *Empirical:* RUNS-BUT-LOSES. Deltas are applied in stage 1, and the loop loses.
- *Missing:*
  - Box projection keeps first-order descent.
  - Symmetric projection keeps reciprocity.
  - A bounded-update invariant across epochs.

**17. IF-EAR-BODY** (`LM:3678`).

- *Needed:* a bounded, U(1)-covariant phase field. Drive-off and channel scramble must isolate the path.
- *Lean:* `R0/Zeeman.lean:107` (the driven energy is bounded below for all K, h, φ) and `:129` (diagonal
  force).
- *Formal:* PROVED-GENERAL for legality.
- *Empirical:* NOT-RUN as gated. Partial results:
  - DRIVE-CHANNEL verdict CHANNELS-EQUIVALENT: clamp 0.742 against ω 0.736, |diff| 0.0065 < margin 0.0716
    (`drive_maps_verdict_results.json` adjudication).
  - M-1 far above the golden hash.
  - Drive-off and scramble were not run at verdict scale.
- *Missing:*
  - A settled-state sensitivity theorem (implicit function theorem at a nondegenerate minimum,
    Lipschitz constant ~ 1/λ_min).
  - F4 (row 46).

**18. IF-HOMEOSTAT-BODY** (`LM:3709`).

- *Formal:* ABSENT. *Empirical:* NOT-RUN (the minimal profile binds `frozen_schedule`).
- *Missing:* see row 9.

**19. IF-WIRE-BODY** (`LM:3740`).

- *Formal:* CONDITIONAL, from the same results as row 7.
- *Empirical:* NOT-RUN for this gate. Routing failures belong to WIRE's own mechanism.
- *Missing:* see row 7.

**20. IF-BODY-EAR** (`LM:3771`).

- *Needed:* body context for causal transduction.
- *Formal:* ABSENT. *Empirical:* NOT-RUN.

**21. IF-LEARNING-EAR** (`LM:3802`).

- *Needed:* deltas to the soft-Zeeman map.
- *Lean:* `R0/Zeeman.lean:170,197`.
- *Formal:* IDENTITY-ONLY.
- *Empirical:* NOT-RUN. The ear-mouth EP runs were void (LMEV-0035); LM-HELLO v1/v2 were FAIL or VOID
  (via H_history Era C).
- *Missing:* EAR-2 demo; torus + soft clamp versions (rows 41, 46).

**22. IF-ARCHIVE-EAR** (`LM:3833`).

- *Formal:* ABSENT. *Empirical:* NOT-RUN (replay-off bindings).

**23. IF-AGENCY-EAR** (`LM:3864`).

- *Formal:* ABSENT. *Empirical:* NOT-RUN (constant ALLOW).

### 3.4 LEARNING fan-out interfaces

**24. IF-LEARNING-MOUTH** (`LM:4174`; in-energy `mouth_periodic_readout` `LM:1382`).

- *Lean:* `R0/Mouth.lean:74` (`mouthCouplingEP` = `finiteTempEP`) and `:97` (the affine bond).
- *Formal:* IDENTITY-ONLY.
- *Empirical:* NOT-RUN. MOUTH-2 was void (LMEV-0035), and the deployed mouth was MOUTH-INERT
  (`F/docs/EAR_MOUTH_TRAINING_SPEC_2026-07-10.md:8-16`).

**25. IF-LEARNING-BINDING / -SEPARATION / -N2** (`LM:3957`, `:4112`, `:4546`; in-energy parameters, update-law status "frontier").

- *Lean:* the same identity as the body couplings (`R0/FiniteTempEP.lean:206`; `F1:738`), which applies
  to any in-energy scalar parameter of a finite Gibbs ensemble. N2 content-K EP legality exists only as
  prose (LMEV-0040: "not in the Lean kernel").
- *Formal:* IDENTITY-ONLY.
- *Empirical:* RUNS-BUT-LOSES. Ring-gate EP ≈ frozen ≈ chance where BPTT reaches 0.907
  (`F/STATE.md:484-497`). Dynamical-K Hebbian gave zero certified basins (LMEV-0038).

**26. IF-LEARNING-WIRE / -TEMPORAL-PARAM / -ARCHIVE / -HOMEOSTAT / -THOUGHT / -AGENCY** (`LM:4329`, `:4670`, `:4794`, `:4980`, `:5259`, `:5476`).

- *Needed:* a learning law for six **out_of_energy** parameters (`LM:1571`, `:2035`, `:2252`, `:2441`,
  `:2753`, `:3031`). Each declares `update_law.id = owner_scoped_centered_contrast_application`
  (e.g. `LM:1577-1581`).
- *Lean:* nothing supports this, and some results cut against it.
  - The EP identity needs the parameter inside u (LM-EP-LOCAL-LEARNING assumption "The trained parameter
    is inside the energy").
  - `R0/Cancellation.lean:178` shows an antisymmetric K contributes nothing to the energy gradient.
  - `R0/EngineRuntimeBridge.lean:271` freezes directedOverlay, successor, naturalFrequency and readout.
  - One opening: `R0/NullBroadcast.lean:107` kills only the *symmetric* projection. A global scalar times
    the antisymmetric trace is a nonzero *antisymmetric* update, which is a candidate three-factor law for
    a directed WIRE. No descent theorem exists for it.
- *Formal:* ABSENT.
- *Empirical:* NOT-RUN. The overlay learning law is a named open problem.
- *Missing:*
  - One named law per parameter (three-factor/e-prop, non-reciprocal EP, RHEL, or an explicit
    "benchmark-only" status) with at least a first-order property.
  - An architecture fix so these parameters stop claiming "centered contrast".

**27. IF-LEARNING-TEMPORAL — eligibility receipt** (`LM:4577`).

- *Lean:* `R0/NullBroadcast.lean:83` (the leaky XY-torque trace is antisymmetric; general) and
  `R0/DelayedSuccessorEligibility.lean:105` (toy).
- *Formal:* PROVED-TOY. *Empirical:* NOT-RUN.

### 3.5 Capability rungs

**28. WORLD-1** (`LM:77`, "Actions change later observations under intervention").

- *Formal:* ABSENT. *Empirical:* NOT-RUN. Crit 4.

**29. WORLD-2** (`LM:90`, "Feedback improves a frozen viability objective").

- *Formal:* ABSENT. *Empirical:* NOT-RUN. Crit 3.

**30. BODY-1** (`LM:172`).

- *Predicate:* the gradient field, and the ω-limit is critical. Nulls: an off-allowlist axiom, and a
  directed in-energy coupling.
- *Lean:* `R0/Kuramoto.lean:79` and `R0/KuramotoFlowGlobal.lean:338`. The axiom basis is the blessed three
  (`SP/review/A_lean.md` §1.2), and the directed null is `R0/Cancellation.lean:178`. The rung's own
  promotion gate therefore appears met in substance; it is open only administratively.
- *Formal:* PROVED-GENERAL.
- *Empirical:* DEMONSTRATED-VS-NULL at consistency level only (LMEV-0006: energy non-increasing, six
  forgery classes rejected, development tier, n = 8).
- *Missing:* a nonempty ω-limit and point convergence (a Łojasiewicz inequality for the analytic H); a
  torus and noisy version.

**31. BODY-2** (`LM:185`, "Finite settle approximates the certified equilibrium within a declared error").

- *Lean:*
  - `R0/EngineRuntimeBridge.lean:183` `centeredSettleError_abs_le` is a triangle inequality over supplied
    errors.
  - `:164` is `ring` over residuals defined as differences.
  - `R0/StrongPLMBasin.lean:115` is conditional (**UNBUILT**).
- *Formal:* CONDITIONAL. *Empirical:* RUNS-BUT-LOSES (row 5).
- *Missing:* the finite-depth error theorem named in GAP-LEARNING-RUNTIME `lean_targets` (`LM:6463`).

**32. BODY-3** (`LM:198`, "Learned reciprocal structure beats random and generic energy reservoirs").

- *Formal:* ABSENT.
- *Empirical:* RUNS-BUT-LOSES. Stage-1 E_pos and E_signed (fixed oscillator reservoirs with a trained
  readout) beat A1 by 0.063–0.427 bits across tasks, and the C twin beats A1 on T2/T3 (`STAGE1` §3.3, §3.5).

**33. LEARNING-1** (`LM:403`).

- *Predicate:* the centered finite-T EP contrast equals the exact derivative. Gate: a Lean theorem plus a
  finite-difference gradient check. Nulls: sign mutation, uncentered estimator.
- *Lean:* `R0/FiniteTempEP.lean:206` gives the λ → 0 form. "Centered" (±λ) is only by definition of the
  derivative (`:195-201`); `R0/EngineRuntimeBridge.lean:164` is `ring`.
- *Formal:* IDENTITY-ONLY.
- *Empirical:* DEMONSTRATED-VS-NULL at identity level:
  - the EP toy gives cos 0.99999995 against a random-sign control (via H_history Era C, 07-02);
  - stage-1 test (a): finite difference against contrast to 8 digits, 12-parameter complex body, all
    |z| ≤ 3 (`SP/negentropy_loop/ARCHITECTURE.md` §7a);
  - the F1 referee mutants (`SP/negentropy_loop/lean/referee/Mutants.lean`).
- *Missing:* an O(λ²) bias theorem for the symmetric finite difference, plus registry closure.

**34. LEARNING-2** (`LM:416`).

- *Predicate:* engine finite-depth updates match the centered gradient with forbidden channels off. Nulls:
  overlay-on mutation, homeostat-during-nudge mutation.
- *Lean:* specification-level only (`R0/EngineRuntimeBridge.lean:262,271`, both `rfl` or `simp`), plus
  **UNBUILT** `R0/EPAlternation.lean:71`.
- *Formal:* CONDITIONAL.
- *Empirical:* NOT-RUN as gated. The mutation nulls were not run. *Partial:* Rust EP port parity cos 0.99987
  with ω zeroed (via H_history Era C, 07-06).
- *Missing:* the finite-depth EP error theorem and the scheduler state-machine refinement (`LM:6463`
  `lean_targets`).

**35. LEARNING-3** (`LM:429`).

- *Predicate:* continual updates keep old competence. Nulls: no learning, replay-only, a BPTT oracle.
- *Lean:*
  - A no-go: `R0/RetentionPlasticity.lean:226`.
  - Linear-bank retention: `R0/ApproximateProtectedRetention.lean:32`,
    `R0/RegularizedProtectedInnovation.lean:85` and `R0/ProtectedSubspaceGrowth.lean:120`. These are
    general, but for an addressed linear bank, not Kuramoto couplings.
  - Designed curricula: `R0/BoundedDegreeLearningGadgetCascade.lean:450` and **UNBUILT**
    `R0/SquareChainLearningLiveness.lean:938`.
  - Supplied wells: **UNBUILT** `R0/MultiwellPhaseMemory.lean:176`.
- *Formal:* PROVED-TOY.
- *Empirical:* RUNS-BUT-LOSES. On T2 every oscillator variant ends task A below the prior (A after B:
  −1.490 for A1_replica). Only KV keeps A, at +0.445 (`STAGE1` §4.1).
- *Missing:* a basin-preservation theorem for coupling updates (`LM:6490` `lean_targets`), and a retention
  demo.

**36. EAR-1** (`LM:554`, "A fixed meaning-aware map transmits M-1 semantic geometry"; nulls: golden hash, scrambled map).

- *Formal:* ABSENT (legality only).
- *Empirical:* NOT-RUN as gated. *Partial:* M-1 0.742 against golden 0.091 at verdict scale. The scrambled
  map was run only in a smoke test. M-1 imports its meaning from outside (claim scope).

**37. EAR-2** (`LM:567`).

- *Predicate:* a locally learned soft-Zeeman map generalizes across paraphrases.
- *Lean:* `R0/Zeeman.lean:170,197`.
- *Formal:* IDENTITY-ONLY.
- *Empirical:* NOT-RUN (LMEV-0035 void, LMEV-0036 FATAL×2).

**38. EAR-3** (`LM:581`, new meanings without erasing old ones).

- *Formal:* ABSENT for the ear. The adjacent linear-bank theorems are as in row 35.
- *Empirical:* NOT-RUN.

### 3.6 Mechanisms the task asked for explicitly

**39. EP / contrast as the *running* learning rule.**

- *Lean:* the identity only (row 3).
- *Formal:* IDENTITY-ONLY.
- *Empirical:* RUNS-BUT-LOSES (stage 1; the EP vehicle; ring-gate).
- *Missing:* rows 43, 44 and 42 as theorems; a win over D, E and C as a demo.

**40. Coherence contrast = exact KL gradient (F1).**

- *Lean:* `F1:283`, `:331`, `:397`, `:420`, `:471`, `:506`, `:614`, `:738`.
- *Scope boundaries,* stated in the file (`F1:69-86`): finite state spaces only, first order only, hard
  conditioning only, nothing about sampling, nothing about information against dissipation. Real (cos)
  couplings only for the Kuramoto corollaries (`F1:94`). The complex L sin Δφ bonds that stage 1 uses are
  covered only through the general `F1:420` with c = sin Δφ, on a grid.
- *Formal:* IDENTITY-ONLY. Creditless and outside the repo.
- *Empirical:* RUNS-BUT-LOSES (`STAGE1` §1).

**41. Finite grid vs continuous torus (F2).**

- *Lean:*
  - All learning identities are `Fintype`.
  - `R0/TorusHaarGibbsLimit.lean:550`: grid Gibbs laws converge weakly to the torus Gibbs law.
  - `:303`: grid laws are mutually singular with Haar, so KL cannot be transported naively.
  - `R0/SparseKuramotoGibbsLimitBinding.lean:376`: the equilibria of the actual sparse chains converge.
  - `R0/OscillatorProcessLimit.lean:59`: the process limit is a certificate structure (`:45`) that is
    never instantiated.
- *Formal:* PROVED-TOY.
- *Empirical:* DEMONSTRATED-VS-NULL at identity level. Stage-1 test (a) is a finite-difference check on
  the continuous-torus Euler–Maruyama body, with a sign-discriminating comparison.
- *Missing:* `crossEntropy_hasDerivAt` on 𝕋^N with the Haar reference, by differentiation under the
  integral on a compact domain.

**42. Finite nudge.**

- *Lean:* a doc note in general (`R0/FiniteTempEP.lean:195-201`). The toy is
  `R0/BoundedLocalAssociationLearning.lean:235` (`finite_nudge_alignment`, |d| ≤ 1/4, binary tanh).
- *Formal:* PROVED-TOY.
- *Empirical:* RUNS-BUT-LOSES. A one-sided nudge at truncated settle was destroyed (cos 0.006), and β = 0.1
  branch-hops (via H_history Era C and §3.2 E2).
- *Missing:* either an O(λ²) bias bound for ±λ, or Litman's exact finite-λ free-energy-difference identity
  obtained by integrating `gibbsTilt_hasDerivAt` (`R0/FiniteTempEP.lean:103`).

**43. Mixing / convergence to Gibbs.**

- *Lean:*
  - `R0/FiniteMarkovThermodynamics.lean:352`: dKL/dt = −σ.
  - `:458`: the same along trajectories.
  - `:500`: strictly negative off balance.
  - Grep for mixing, spectral gap, ergodic or Tendsto in the thermodynamics files returns nothing. The
    count of `Tendsto` in FiniteMarkovThermodynamics, FiniteNoisy and SparseNoisy is 0.
- *Formal:* ABSENT.
- *Empirical:* RUNS-BUT-LOSES. The Nursery write estimator was not settled. Stage-1 post-hoc R-hat was
  1.029, which is fine, but PCD mode-mixing is a named risk (`ARCHITECTURE.md` §9).
- *Missing:*
  - KL(p_t‖π) → 0 for the finite noisy chain.
  - A spectral gap and relaxation time.
  - A Markov-chain variance / concentration bound for time averages.

**44. Two-timescale joint (θ, K) convergence.**

- *Lean:*
  - Continuous joint dynamics: none. The CLR write is operator-split (`R0/CLRCouplingFieldDynamics.lean:9-13`).
  - The generic joint jump `Law` (`R0/TwoActualJumpAdaptiveProcess.lean:108`) proves well-posedness only.
  - The designed-family capstone is `R0/SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.lean:1178`
    (4-point alphabet, fixed target table, global selector).
  - `R0/SquareChainLearningLiveness.lean:938` is **UNBUILT**.
- *Formal:* PROVED-TOY.
- *Empirical:* RUNS-BUT-LOSES (stage-1 persistent chains are exactly this regime).
- *Missing:* a stochastic-approximation theorem with Markovian noise, and L-smoothness of KL in κ.

**45. Native CLR as a learning rule.**

- *Lean:*
  - `R0/CLR.lean:43`: a scalar gradient flow of the von Mises potential, target-free.
  - `R0/OscillatorySystemRealization.lean:239`: CLR = −task gradient is a *supplied field*.
  - `R0/CLRCouplingFieldDynamics.lean:161` and `R0/ExplicitCLRCouplingLearningWitness.lean:662`: the
    no-gos.
- *Formal:* CONDITIONAL.
- *Empirical:* RUNS-BUT-LOSES. H_native_clr scores within 0.002 of the uniform predictor on T1/T2
  (`STAGE1` §3.2).

**46. Clamp / Zeeman input: soft vs hard (F4).**

- *Lean:* legality `R0/Zeeman.lean:78,107,129`. F1 uses hard conditioning (`F1:80`).
- *Formal:* PROVED-GENERAL (legality).
- *Empirical:* NOT-RUN in the learning loop. Stage 1 used a hard clamp, and its F4 gate was not run
  (`STAGE1` §2). The July soft-Zeeman ear runs were void. Channel separation was CHANNELS-EQUIVALENT.
- *Missing:* a bias bound |⟨A⟩_soft,h − ⟨A⟩_hard| → 0 as h → ∞, using von Mises concentration.

**47. ω-drive legality.**

- *Lean:*
  - Prose only in `R0/Zeeman.lean:4-10`, which says the ω-tilt is unbounded below. No theorem states it.
  - `R0/StuartLandauNoPotential.lean:115`: one-site rotation has no C² potential (Cartesian SL).
  - `R0/EngineRuntimeBridge.lean:271` freezes `naturalFrequency`.
- *Formal:* ABSENT. There is no finite-T ω legality statement, and nothing for zero-T locked-regime ω
  learning (Ahmadi 2026).
- *Empirical:* RUNS-BUT-LOSES. The ω-restored vehicle's "harmonic MEMORY" was REFUTED (via H_history Era C,
  07-04). ω ties the clamp on separation.
- *Missing:* a locked-regime zero-T ω-EP identity, or a formal no-Gibbs statement for the tilt.

**48. Stuart–Landau amplitudes.**

- *Lean:*
  - `R0/StuartLandauReciprocalCLR.lean:309`: flow = −∇V + rotation + directed residual. The header
    (`:1-8`) disclaims convergence, stability and learning.
  - `R0/StuartLandauEnergyRate.lean:37,58`: pointwise rate, nonpositive under a supplied premise.
  - `R0/StuartLandauNoPotential.lean:46`.
- *Formal:* IDENTITY-ONLY.
- *Empirical:* NOT-RUN. Amplitude is `frozen_or_external` for BODY (`LM:160-162`), and GAP-AMPLITUDE-DRIVEN-BODY
  (`LM:6582`) is open.

**49. Growth: Nursery Growth Gate, bounded degree, spawn/prune.**

- *Lean:*
  - `R0/Growth.lean:114`: spawn at consensus minimizes the local energy.
  - `:189`: prune is an exact restriction.
  - `:277`: differentiation lowers energy.
  - `R0/KuramotoTopologyTransport.lean:188`: exact lumping.
  - `R0/BoundedDegreeLearningGadgets.lean:22` and `R0/BoundedDegreeLearningGadgetCascade.lean:450`:
    bounded-degree designed cascades.
  - `R0/PhysicalNurseryGrowthRefinement.lean:1046` is linear-bank; `:475` is conditional.
  - `R0/CertifiedCoherenceGrowth.lean:56` is monotone by construction.
  - Nothing adds nodes or edges *during* the dynamics.
- *Formal:* PROVED-TOY.
- *Empirical:* NOT-RUN. The Nursery Growth Gate is an intake proposal with status
  "queued_for_human_scoping" (`F/program/living_mind/intake.json:213`, text `:100`); its record says "Growth
  has been demonstrated only in fragments" (`:37`).

**50. Learning thermodynamics: negentropy, entropy production per learned bit.**

- *Lean:*
  - Negentropy = KL to Gibbs: `R0/FiniteNonequilibriumFreeEnergy.lean:64,77`.
  - `F1:384,397`: the contrast = −(d/dK of the excess free energy of the data in the model's visible
    landscape).
  - The capital–negentropy link is a supplied calibration (`R0/CoherenceCapitalThermodynamics.lean:183`).
  - `R0/EnergyAccountedLearningStep.lean:64` is explicitly "not heat … or Landauer cost".
  - The IFT uses a single fixed kernel (`R0/FiniteOscillatorFluctuationTheorem.lean:383`).
- *Formal:* IDENTITY-ONLY.
- *Empirical:* NOT-RUN.
  - Goldt–Seifert η cannot be computed: about 95% of the heat is data injection, and the couplings have no
    heat channel (`STAGE1` §5.1, §5.4).
  - Rule 5, "heat alone ≠ information", passed, but it is a low bar (§3.1).
- *Missing:*
  - A bipartite X × 𝒦 master equation with the learning-rate inequality l_𝒦 ≤ dS_𝒦/dt + σ_𝒦.
  - A protocol fluctuation theorem with work at coupling updates.
  - A physical heat channel for the K updates.

**51. BODY bath_and_work / first-law accounting (EX-WORK `LM:7001`).**

- *Lean:* none for a driven open system (GAP-THERMODYNAMIC-ACCOUNTING target "external-work and first-law
  identity", `LM:6625`).
- *Formal:* ABSENT.
- *Empirical:* DEMONSTRATED-VS-NULL at instrument level. First-law closure ≤ 2.35e-3, and the tamper
  control detected an unbooked jump (`STAGE1` §2; `ARCHITECTURE.md` §7b).

---

## 4. The precise missing pieces, ranked

### 4.1 Theorems

Each is stated on existing definitions where one exists.

1. **T-MIX (crit 5).** For the fixed-K finite noisy Kuramoto chain:
   - it is irreducible (strictly positive attempts), and KL(p_t‖π) → 0;
   - a spectral gap γ > 0;
   - for any bond observable, Var((1/T)∫₀ᵀ cos Δφ dt) ≤ 2·Var_π(cos Δφ)/(γT).

   Footholds: `R0/FiniteMarkovThermodynamics.lean:458` and `:242` (`entropyProduction_eq_zero_iff_edgeBalance`).
   This single result turns the identities into an estimator claim.
2. **T-SA (crit 5).** A projected stochastic-approximation theorem for K_{n+1} = Π_box(K_n − η_n ĝ_n),
   where ĝ_n comes from the chain at K_n (Markov noise, bias controlled by T-MIX), with Σ η = ∞ and
   Σ η² < ∞. Conclusion: liminf ‖∇(KL + reg)‖ = 0 on finite grids.
   - Prerequisite: L-smoothness of KL(q‖p_κ) in κ. The second derivative is β²(Var_free − E_q Var_clamped)
     of the edge statistics, bounded by β²|E| on grids.
   - F1 is first-order only (`F1:77`).
3. **T-BASIN (crit 5).** Basin preservation (`LM:6490` target). If ‖ΔK‖·C < λ_min(∇²H at a stored PLM),
   the PLM persists as a nondegenerate minimum within distance O(‖ΔK‖/λ_min), by the implicit function
   theorem. The same argument discharges `R0/StrongPLMBasin.lean` premises locally and gives the settle
   rate for C0/BODY-2.
4. **T-TORUS (crit 4).** F1's `crossEntropy_hasDerivAt` on 𝕋^N with the Haar reference, by direct
   differentiation under the integral. Do not route it through the grid limit (`R0/TorusHaarGibbsLimit.lean:303`
   blocks that).
5. **T-NUDGE (crit 4).**
   - Symmetric ±λ: |(⟨u'⟩_{−λ} − ⟨u'⟩_{+λ})/2λ − ∂_K⟨L⟩| ≤ C β³‖L‖∞²‖u'‖∞ λ², via the third cumulant.
   - Or Litman's exact finite-λ form.
6. **T-F4 (crit 4).** Soft-to-hard clamp bias → 0 as the clamp gain h → ∞, with an explicit rate from
   von Mises concentration.
7. **T-SENS (crit 4).** The settled state is C¹ in (h, φ, K) at a nondegenerate minimum, with Lipschitz
   constant ≤ ‖∂²H/∂θ∂param‖/λ_min. This is the minimal formal content behind "nearby inputs give nearby
   drives and states" (EAR, IF-EAR-BODY).
8. **T-OUT (crit 4).** For each out-of-energy parameter (row 26): a named update law and a first-order
   property, or an explicit "no certificate, benchmark-only" status recorded in `living_mind.json`.
9. **T-CREDIT (crit 4).** A local physical realization of the differenced per-site error δᵢ − δⱼ, the only
   non-null channel (`R0/NullBroadcast.lean:135`); or a trajectory-EP / RHEL identity for a reciprocal body.
10. **T-WORLD (crit 4).** A typed environment kernel, an interventional effect functional, and a
    single-writer invariant for `action`.
11. **T-THERMO (crit 2).**
    - A bipartite phase × coupling master equation with the learning-rate bound (Horowitz–Esposito /
      Goldt–Seifert).
    - A protocol IFT with work booked at coupling updates, giving ⟨W⟩ ≥ ΔF.

### 4.2 Demonstrations

1. **LEARNING / BODY-3 (crit 5).** A contrast learner in the body that beats D, E, F *and* the
   non-periodic twin C on a task where lookup is not optimal. At the current scale, stage 1 met its own
   refutation clause on T1 and T2 (`STAGE1` §1).
2. **LEARNING-3 (crit 5).** Retention of A while learning B, against no-replay and random-replay nulls.
   Every oscillator arm currently forgets below the prior.
3. **EAR-2 (crit 5).** A learned soft-Zeeman ear on disjoint paraphrases against hash, random projection
   and a same-substrate oracle. It has never fired.
4. **LEARNING-2 (crit 5).** Engine finite-depth parity with overlay-on and homeostat-during-nudge mutation
   nulls.
5. **WORLD-1/2 (crit 4).** A two-action causal environment with viability feedback.
6. **Thermodynamics (crit 2).** A heat channel for coupling updates, so the learning ledger measures
   learning rather than data injection.

---

## 5. Notes

- **Unbuilt but cited:** `EPAlternation`, `StrongPLMBasin`, `SquareChainLearningLiveness` and
  `MultiwellPhaseMemory` each have 0 hits in `F/Foundation.lean`. Each compiles alone (per
  `SP/inventory/L2_foundation_lib.md` §2 for three of them), but none is CI-checked or in the registry.
- **"proven" in the generated organ table** (`F/generated/living_mind_status.md` "Organ evidence map": BODY
  proven, LEARNING proven) means the claim-linked declarations are kernel-checked. For LEARNING that is
  the λ → 0 identity and the scheduler specification. It is not a runtime learning result, and the organ
  state strings say so ("exact-gibbs-theorem_runtime-open", "formal-core-closed_behavior-mixed").
- **F1** is creditless and outside the repo. It is correct, and I recompiled it cleanly (see §0). It is
  classical content, and it moves the learning core from "EP needs a nudge" to "the clamped/free
  Boltzmann rule is the exact KL gradient". It does not change any formal status above IDENTITY-ONLY.
- Non-Lean numbers labelled "via H_history" come from `SP/inventory/H_history.md`, which cites its own
  sources. I re-opened directly only the EP-vehicle verdict (`F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:8-33`),
  the ring-gate passage (`F/STATE.md:484-497`), the drive-maps verdict JSON, the evidence records, the
  claims and the stage-1 report.
