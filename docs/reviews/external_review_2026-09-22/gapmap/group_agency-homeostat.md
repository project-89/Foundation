# Gap map: HOMEOSTAT, THOUGHT, AGENCY, PI, ANALOG, plus capability paths/profiles and the coverage frontier

Read-only survey, 2026-09-22. Repo `/Users/parzival/workspace/foundation-main` @ `d6ce82b5`. I did not run `lake build` or `lake env lean`. Every Lean citation below is a file:line that I opened this session.

Abbreviations:
- `LMJ:n` = `program/architecture/living_mind.json` line n.
- `R0/X.lean:n` = `Foundation/Rung0_Substrate/X.lean` line n.
- `NL/` = `<scratchpad>/negentropy_loop/`.

Status vocabulary (from the task):
- **Formal:** PROVED-GENERAL, PROVED-TOY, CONDITIONAL, IDENTITY-ONLY, ABSENT.
- **Empirical:** DEMONSTRATED-VS-NULL, RUNS-BUT-LOSES, NOT-RUN.

---

## 0. Answer for this group

**The owner's belief does not hold for these five organs.** Fair credit first:

1. **Correct general mathematics that constrains these organs.**
   - An undriven reciprocal body settles:
     - `kuramoto_converges_to_PLMs` `R0/KuramotoFlowGlobal.lean:338`;
     - the finite H-theorem `R0/FiniteMarkovThermodynamics.lean:352`.
   - A directed current spends the dissipation budget: `R0/OscillatoryCoherenceCapitalGrowth.lean:206`.
   - A scalar broadcast cannot train reciprocal couplings: `R0/NullBroadcast.lean:107`.
   - Top-one selection is stable under a supplied margin: `R0/TopOneMarginStability.lean:47,66`.
   - Commit/restore/quarantine transaction semantics: `R0/TransactionalGrowthSemantics.lean:22`.
   - A typed EP scheduler: `R0/EngineRuntimeBridge.lean:237-275`.
2. **Toy existence witnesses.**
   - A planar non-settling orbit: `R0/BoundedNonsettling.lean:27-145`.
   - Fin-2 reward-gated credit that beats wrong-event and shuffled-consequence nulls: `R0/RewardCreditControls.lean:300`.
3. **Receipt-parametric "physical realization" bridges.** Their load-bearing facts are structure fields:
   - `R0/OscillatorySystemRealization.lean:228-239`;
   - `R0/CalibratedDeviceLearningBridge.lean:408`;
   - `R0/ThermalEpochCapitalLegality.lean:146-174`.

What is missing:
- No organ in this group has a theorem that the actual oscillator dynamics perform the organ's function.
- All 15 rungs are `open` with `evidence_class: synthesis_only`.
- The evidence ledger has 0 of 71 records touching these organs (checked by grep of `program/living_mind/evidence.json`).
- Four of the five claims have empty `lean_decls`:
  - `program/claims/LM-THOUGHT-CONTINUOUS.json`;
  - `LM-AGENCY-VIABILITY.json`;
  - `LM-DEPLOY-PI.json`;
  - `LM-DEPLOY-ANALOG.json`.
- The five Lean declarations linked to HOMEOSTAT formalize the **retired** single-operating-point doctrine (`LMJ:12`: "the one-critical-point doctrine is retired"). They pin coupling at one wall or one KKT point:
  - `R0/ProjectedAscent.lean:106,401,423`;
  - `R0/VortexMarginality.lean:146`;
  - `R0/Fiedler.lean:26`.

  None formalizes a selector among phases.

**Three structural findings matter most for the "learning + language mind" question.**

1. **Every trainable parameter in this group is `out_of_energy`, and its update law is `frontier`:**
   - `homeostat_controller_policy` `LMJ:2438-2441`;
   - `thought_transition_commit` `LMJ:2750-2753`;
   - `agency_action_policy` `LMJ:3028-3031`.

   Only the in-energy parameters (BODY, EAR, MOUTH) have update-law status `formal_kernel`. Every Lean learning theorem differentiates an **in-energy** parameter:
   - `finiteTempEP` `R0/FiniteTempEP.lean:206` needs `u : ℝ → ι → ℝ` differentiable in K;
   - the scratch F1 `NL/lean/CoherenceContrastKL.lean:283` has the same requirement;
   - the typed update state makes only `energyFast` trainable (`R0/EngineRuntimeBridge.lean:271`).

   **So no formal learning law exists for any controller or policy parameter in this group.** EP does not apply to them by construction.
2. **The language-mind path does not need THOUGHT or AGENCY.**
   - `PATH-CONTINUAL-LANGUAGE` (`LMJ:5925`) omits them.
   - Its profile replaces AGENCY with a packet-frozen external script and constant ALLOW gates (`LMJ:6168`).
   - It **does** include HOMEOSTAT. Of this group, a homeostat is therefore the one organ the language mind needs. PI is the deployment target after LANGUAGE.
3. **ANALOG is not on the critical path** (`LMJ:5879-5896` ends at LANGUAGE, PI). Its formal content is calibration-receipt algebra. `FrozenPhysicalCandidateLaw` is not about physical hardware at all. It is a frozen selection law over transformer "physical-path" features (attention mass at layers 4/9/14, `R0/FrozenPhysicalCandidateLaw.lean:21-52`).

---

## 1. Organs

| organ | mechanism the architecture needs | best Lean (file:line — statement — generality) | formal | empirical (evidence) | precisely missing | crit |
|---|---|---|---|---|---|---|
| **HOMEOSTAT** (`LMJ:2290`) | An endogenous C4 controller. It reads body, binding, retention and separation diagnostics. It emits a function-specific phase/noise/coupling schedule with a validity window. It predicts operating points out of sample and switches without erasing learned structure. It is hard-off during EP measurement (`LMJ:10,12`; claim `LM-HOMEOSTAT-MULTIPHASE`). | Claim-linked decls:<br>• `saturated_ascent_tendsto_wall` `R0/ProjectedAscent.lean:106`: a monotone, wall-bounded 1-D trajectory with positive drive converges to the wall. The trajectory properties are hypotheses.<br>• `product_…` `:401`: the decoupled case.<br>• `reduced_l2_converges_and_pinned` `:423`: the same, plus a KKT multiplier.<br>• `edge_law_pinned` `R0/VortexMarginality.lean:146`: a 1-D KKT with a nonvanishing gradient forces the boundary. The nonvanishing-gradient premise comes from a Python cert.<br>• `fiedler_sum_zero` `R0/Fiedler.lean:26`: centered updates sum to 0.<br>Nearest to multiphase:<br>• `ColdReconsolidationReceipt` `R0/ThermalEpochCapitalLegality.lean:146` and `accepted_settles_canonical_transaction` `:367`: a hot-explore/cold-commit gate. `protectedRetention` (`:156`) is a **supplied field**.<br>• `epMeasurementState_safe` `R0/EngineRuntimeBridge.lean:262`: all 7 parameter blocks frozen in measurement (rfl).<br>• `finiteTempEP` `R0/FiniteTempEP.lean:206`: valid at any fixed β. | CONDITIONAL | NOT-RUN. HOMEOSTAT-1..3 are synthesis-only. The phase observations motivating it are real but not packaged: `experiments/ep_kuramoto/falsifier_2dxy_results.json` VERDICT = `ARMS-TIE`, edge locus `OPTIMUM-ELSEWHERE-NO-DRIFT` (K*≈0.35–0.5, not 2/π). The status view shows 0 evidence records. | (1) A typed selector (diagnostics → schedule), and a switching theorem: moving between two Gibbs operating points (β₁,K₁)→(β₂,K₂) preserves a stored basin or readout. Today only the supplied `protectedRetention` field and the conditional StrongPLMBasin exist.<br>(2) A noise/temperature/schedule block in `EPSchedulerState` (`R0/EngineRuntimeBridge.lean:237`), so the C1 exclusion covers homeostat changes. Today β is not a block.<br>(3) A learning law for the out-of-energy `homeostat_controller_policy`.<br>(4) The HOMEOSTAT-2 experiment. | 4 |
| **THOUGHT** (`LMJ:2478`) | With external input off, a **named drive, noise, energy source and stopping law** (`LMJ:13`) drives useful, diverse, causally linked transitions. The transitions write a later-readable state. Counterfactual branches survive language removal (claim `LM-THOUGHT-CONTINUOUS`). | • `rotationOrbit_hasDerivAt`/`rotationDrive_rotationOrbit_ne_zero` `R0/BoundedNonsettling.lean:27,40`: the skew field (−y,x) has a bounded, never-stationary orbit.<br>• `memoryConditionedOrbit_hasDerivAt`/`…depends_on_memory` `:88,133`: phase velocity ω(m) depends on a protected scalar m. m has **zero velocity** (it is read, never written). This is a 2-D toy.<br>• `slFlow_eq_neg_grad_add_residuals` `R0/StuartLandauReciprocalCLR.lean:309`: exact Stuart–Landau split into −∇V + rotation + directed residual. General finite n; identity only.<br>• `slPotentialGrad_inner_slFlow` `R0/StuartLandauEnergyRate.lean:27`: instantaneous energy-rate identity.<br>• `directNonreciprocalFlow_no_scalarPotential` `R0/NonreciprocalFlow.lean:174`.<br>Boundary results (why drive is needed):<br>• `kuramoto_converges_to_PLMs` `R0/KuramotoFlowGlobal.lean:338`;<br>• `relativeEntropyVelocity_eq_neg_entropyProduction` `R0/FiniteMarkovThermodynamics.lean:352`. | PROVED-TOY (persistence only; usefulness ABSENT) | NOT-RUN. The claim's `lean_decls` is empty. `depth_resolved_decode_results.json` token `STILL-RISING` measures within-settle decodability, not input-off thought (the claim scope says so). Rolling-EP has only `rolling_ep_results_smoke.json`. | (1) A theorem that a **driven** version of the actual body has a bounded, non-settling, non-collapsing regime with a named work source and stopping law. The driven versions in view: Stuart–Landau with gain μ>0, or a gain-controlled nonreciprocal flow paid by EX-WORK. GAP-AMPLITUDE-DRIVEN-BODY targets `open-system work identity`, which is absent.<br>(2) A construction in which the trajectory **writes** a slow variable (K or amplitude) that is later read.<br>(3) A learning law for the out-of-energy `thought_transition_commit`.<br>(4) The commit-slot experiment (THOUGHT-2) with undriven/replay/random-drive nulls. | 4 |
| **AGENCY** (`LMJ:2791`) | Internal state selects exactly one tagged Listen/Think/Replay/Learn/Speak/Act decision. The decision gates subordinate organs and archive writes. Viability improves under bounded resources against scripted/random schedulers. AGENCY is the sole decision owner on the actuator route (`LMJ:7229`). | • `topOne_stable_of_winnerMargin`/`topOneSelector_invariant` `R0/TopOneMarginStability.lean:47,66`: a winner with margin > 2δ survives δ-perturbation. Selector-agnostic and general; the margin is supplied.<br>• `frozenDeployment_native_fallback`, `alternativeInterventions_length_le_one`, `selection_and_authorization_stable` `R0/FrozenPhysicalCandidateLaw.lean:829,842,910`: an authorize-or-fallback law with at most one intervention, over transformer path features.<br>• `learned_actual_path_bound` `R0/FiniteSuccessorTrajectories.lean:258`: a measured readout of learned K chooses the next address. H-step all-correct probability ≥ (1025/2048)^H; Fin-2 toy.<br>• `treatment_beats_strongest_null` `R0/RewardCreditControls.lean:300` and `literal_physical_reward_improvement` `:186`: reward-only credit beats wrong-event and shuffled-consequence nulls. Actions are **enumerated and averaged**, not chosen by a policy.<br>• `symUpdate_broadcast_null` `R0/NullBroadcast.lean:107`. | PROVED-TOY (credit/following only; selection policy ABSENT) | NOT-RUN. The claim's `lean_decls` is empty. The rung slots are blocked on design-only work (LMWORK-0016/0030/0031/0035). The grounded-symbol candidate (LMWORK-0032) is built "without executing a qualification or scientific cohort". | (1) A Lean type for the decision union and gate, and a policy map from internal state.<br>(2) A theorem, a Fin-toy is acceptable, that a state-derived gate beats rate-matched random/always gates on a two-action environment with a frozen timing cost. This needs the typed environment transition interface (GAP-GROUNDED-WORLD-ACTION-LOOP) and a permitted-global-signal contract (GAP-VALUE-MODULATOR).<br>(3) A learning law for the out-of-energy `agency_action_policy`.<br>(4) The AGENCY-1 experiment. | 4 |
| **PI** (`LMJ:3254`) | A validated continual workload runs on an actual Raspberry Pi, with all settle, update and I/O energy, RAM and latency counted against a matched CPU baseline (claim `LM-DEPLOY-PI`). | No linked declarations. Nearest are bookkeeping only:<br>• `LearningEnergyLedger`/`EnergyAccountedStep`/`energyChange_le_accumulatedLedger` `R0/EnergyAccountedLearningStep.lean:18,42,64`: telescoping of supplied bounds. The header says "not joules/heat".<br>• `MeteredEnergyBounds.actualTotal_le_conservativeTotal` `R0/CalibratedDeviceLearningBridge.lean:279,291`.<br>• There is no settle-depth or mixing theorem. The EngineRuntimeBridge header says "finite-depth EP parity … remain open" (`R0/EngineRuntimeBridge.lean:27-28`). | ABSENT | NOT-RUN. Kernel throughput was MEASURED on an M1 Max (29–47 M osc-updates/s single-thread). Pi numbers are PROJECTED (`docs/THROUGHPUT_BENCH_2026-07-05.md` §0). The ops spec says "There is no Pi benchmark yet" (`docs/OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:219`). | (1) Run the PI-1 microbenchmark on the Pi.<br>(2) PI-2 and PI-3 are blocked on LANGUAGE.<br>(3) Formal, optional: a finite-depth settle-error bound would replace the "certified bias" projection (the GAP-LEARNING-RUNTIME target). | 2 |
| **ANALOG** (`LMJ:3353`) | A programmable reciprocal oscillator array realizes the settle and the local EP contrast within tolerance of digital predictions. It learns on device, and scales with a dimensionless law and an energy advantage (claim `LM-DEPLOY-ANALOG`). | • `calibratedDeviceBridge_closesCanonicalLeaves` `R0/CalibratedDeviceLearningBridge.lean:408`: a rational calibration gate plus **supplied** write/score/residual/energy/capital enclosures yield the canonical receipts.<br>• `PhysicalLearningBridge` `R0/BoundedPhysicalUpdateRefinement.lean:19`: a data-only interface, "no conformance laws".<br>• `validate_sound` `R0/OscillatorySystemRealization.lean:145`: AND-elimination over six arbitrary predicates. A_lean notes it is never instantiated.<br>• `CLRFiniteTempTaskRealization` `:228` with the CLR = −task-gradient **field** `:239`. It is inhabited only by an engineered Fin-2 task at K=0 (`R0/OscillatoryPrimitiveGeneration.lean:150`) and a zero-drift witness (`R0/ExplicitOscillatorLearningWitness.lean:265`).<br>• The digital prediction an array would be compared against: `finiteTempEP` `R0/FiniteTempEP.lean:206`, and scratch F1 `crossEntropy_hasDerivAt` `NL/lean/CoherenceContrastKL.lean:283` (finite grids; compile log exit 0).<br>• `centeredFiniteEP_decomposition`/`centeredSettleError_abs_le` `R0/EngineRuntimeBridge.lean:164,183`: a residual decomposition and triangle bound. | CONDITIONAL | NOT-RUN. There is no hardware. The spec labels S3 analog "ASPIRATIONAL … no analog device has been built" (`docs/OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md:319`). | (1) A device model, such as a coupled electronic/spintronic oscillator ODE with drift and noise, with a proved refinement bound to the Kuramoto gradient flow and to the EP contrast. None exists.<br>(2) A dimensionless refinement map (GAP-SCALE-SUBSTRATE-TRANSFER).<br>(3) The ANALOG-1 parity bench. | 1 |

---

## 2. Capability rungs (15)

| rung | predicate / gate (LMJ) | best Lean | formal | empirical | missing | crit |
|---|---|---|---|---|---|---|
| **HOMEOSTAT-1** | "Different measured functions peak in different phases"; null: one operating point; synthesis only (`LMJ:2315-2325`). | No formal per-function ruler or optimum. `finiteTempEP` `R0/FiniteTempEP.lean:206` holds at every β. The linked decls pin **one** point (`R0/VortexMarginality.lean:146`). | ABSENT | NOT-RUN. The rung is synthesis-only. Related: the `falsifier_2dxy` edge locus `OPTIMUM-ELSEWHERE-NO-DRIFT`; binding null `BINDING-SURVIVES-RESERVOIR` (`binding_reservoir_null_results.json`). | A preregistered multi-function phase map with frozen per-function rulers against the one-point null. | 3 |
| **HOMEOSTAT-2** | A frozen selector predicts useful operating points on held-out tasks and sizes; beats static, oracle and post-hoc (`LMJ:2327-2339`). | None. | ABSENT | NOT-RUN | A selector definition, and a dimensionless operating-point variable that can transfer across sizes (links to GAP-SCALE), plus the experiment. | 4 |
| **HOMEOSTAT-3** | Endogenous switching preserves learned structure; nulls always-cold, always-critical (`LMJ:2341-2353`). | `ColdReconsolidationReceipt.protectedRetention` `R0/ThermalEpochCapitalLegality.lean:146-156` (supplied). `approximateProtectedRetention` `R0/ApproximateProtectedRetention.lean:32`: an ε-close write moves orthonormal protected readouts by ≤ ε‖cue‖. This is a linear bank. `retention_forces_zero_plasticity_kuramoto` `R0/RetentionPlasticity.lean:226`: an impossibility. | CONDITIONAL | NOT-RUN. Context: stage 1 found no retention even at a fixed operating point. "Every oscillator variant forgets task A to below the prior" (`NL/results/analysis/STAGE1_RESULTS.md:56`). | A theorem that a β or K-scale schedule change keeps a stored configuration inside a strong-monotonicity basin, and a utility-plus-forgetting budget test. | 4 |
| **THOUGHT-1** | Depth extension stays useful, not merely decodable; nulls frozen transient, generic reservoir (`LMJ:2509-2520`). | None on utility vs depth. The settle ends at a critical point (`R0/KuramotoFlowGlobal.lean:338`). | ABSENT | NOT-RUN. `STILL-RISING` (depth decode 0.116→0.752) is probe accuracy, which the gate excludes. | A later-utility metric with a generic-reservoir null. | 3 |
| **THOUGHT-2** | With observations off, driven dynamics write a later-readable state; nulls undriven, replay-only, random drive; the gate is a commit-slot intervention (`LMJ:2522-2534`). | `memoryConditionedDrive_depends_on_memory` `R0/BoundedNonsettling.lean:133`: memory is **read** by the drive but has zero velocity, so nothing is written. | ABSENT (write); toy persistence only | NOT-RUN. The claim's `next_obligation` is to build this vehicle. | A driven body in which the trajectory writes K or an amplitude read later, plus an intervention theorem and the experiment. | 4 |
| **THOUGHT-3** | Internal counterfactual branches improve action and survive language removal (`LMJ:2536-2548`). | `groundedSymbol_surface_replacement_transparent` `R0/GroundedSymbolContract.lean:288`. Its conclusion follows from the `surface_invariant` **field**. Nothing about branching. | CONDITIONAL | NOT-RUN | Branch semantics (fork, evaluate, commit) and the language-removal ablation. Depends on the WORLD and AGENCY loops. | 3 |
| **AGENCY-1** | Speak vs Wait chosen at useful times; nulls always, never, random gate; frozen timing cost (`LMJ:2821-2833`). | `R0/TopOneMarginStability.lean:47,97`: stability and abstention given a supplied margin. No timing-cost model. | CONDITIONAL | NOT-RUN | A two-action timing environment, a state-derived gate, and a theorem or experiment against a rate-matched random gate. | 3 |
| **AGENCY-2** | Learn/replay/skip decisions improve viability at matched energy and storage (`LMJ:2835-2846`). | A fixed learn/hold schedule is typed in `epUpdateState` `R0/EngineRuntimeBridge.lean:253,271`, and it is not state-derived. The energy ledger `R0/EnergyAccountedLearningStep.lean:42`. `lookup_strictly_beats_final_sampled` `R0/ContinualAssociationControls.lean:783`: the digital baseline wins. | IDENTITY-ONLY | NOT-RUN | A novelty signal computed before storage, a learn/skip gate, and a matched-budget test. | 3 |
| **AGENCY-3** | A closed autonomous episode uses consequences, not a script; nulls open-loop, observation replay (`LMJ:2848-2860`). | `treatment_beats_strongest_null` `R0/RewardCreditControls.lean:300`: consequence credit beats shuffled-consequence (Fin 2, one episode, actions enumerated). | PROVED-TOY | NOT-RUN. The slot is blocked on LMWORK-0016/0030/0031/0035 (design-only). | An action chosen by learner state inside a closed loop, tested against open-loop replay. | 4 |
| **PI-1** | Kernel settle and two-phase update fit Pi RAM and latency; report throughput, RAM and watts (`LMJ:3282-3292`). | None. There is no settle-depth bound. | ABSENT | NOT-RUN. M1 measured, Pi projected. | Run on a Pi. | 2 |
| **PI-2** | A validated ear-body-mouth task runs 24 h continually (`LMJ:3294-3305`). | None. | ABSENT | NOT-RUN | Blocked: there is no validated loop, and stage 1 shows no retention. | 2 |
| **PI-3** | Resource advantage at matched utility (`LMJ:3307-3318`). | Ledger schema only, `R0/EnergyAccountedLearningStep.lean:64`. | IDENTITY-ONLY | NOT-RUN | Blocked on PI-2 and GAP-RESOURCE-SCALING. | 2 |
| **ANALOG-1** | An 8–32 oscillator array matches digital gradient and settle predictions; centered contrast and root identity agree within frozen tolerance (`LMJ:3377-3388`). | Digital predictions are exact:<br>• `R0/FiniteTempEP.lean:206`;<br>• `NL/lean/CoherenceContrastKL.lean:283,471`.<br>The residual decomposition `R0/EngineRuntimeBridge.lean:164` has supplied errors. Gauge-root conjugacy: `R0/GaugeRooting.lean:151,171` (pointwise). | CONDITIONAL | NOT-RUN | Hardware, a frozen tolerance, and a device-to-model refinement bound. | 1 |
| **ANALOG-2** | A 100-oscillator task learns on device; nulls fixed couplings, off-device optimizer (`LMJ:3390-3401`). | `R0/CalibratedDeviceLearningBridge.lean:408` (supplied enclosures). | CONDITIONAL | NOT-RUN | On-device learning dynamics. | 1 |
| **ANALOG-3** | Scaling to 1000 preserves the dimensionless law and the energy advantage (`LMJ:3403-3414`). | None. `kuramotoGrad_restrict_prolong_pushforward` `R0/KuramotoTopologyTransport.lean:188` is exact lumping, not a scaling law. | ABSENT | NOT-RUN | A dimensionless refinement map and held-out-scale transfer. | 1 |

---

## 3. Interfaces (34 touching the group)

All interfaces share the preconditions "source receipt is valid / target budget is available". The architecture says "This map closes declared data/control contracts only" (`LMJ:7195`). No interface in this group has an empirical test; every row is **NOT-RUN**.

"Consumer semantics absent" means no Lean object consumes this payload.

| interface (LMJ line) | payload / gate | best Lean | formal | missing | crit |
|---|---|---|---|---|---|
| IF-BODY-HOMEOSTAT (4856) | Coherence, curvature, retention, utility and resource diagnostics. | Observables with exact rates:<br>• `oscillatorCapital_gradientFlow_hasDerivAt` `R0/OscillatoryCoherenceCapitalGrowth.lean:87`;<br>• the λ₂ edge derivative given a supplied branch, `R0/FiedlerEdgeIntegrity.lean:153`. | IDENTITY-ONLY | Online estimators with error bounds, and a consumer. | 4 |
| IF-BINDING-HOMEOSTAT (4887) | Binding satisfaction receipt. | `binding_omegaLimit_subset_critical` `R0/BindingRelaxation.lean:120` (given flow). `binding_omegaLimit_indep_of_init` `R0/BindingContraction.lean:71` (basin premise supplied). | CONDITIONAL | A receipt definition and a consumer. | 3 |
| IF-RETENTION-HOMEOSTAT (4918) | Retained trace with age and confidence. | `qlro_amplitude` `R0/VortexMarginality.lean:175`; `band_edge_is_KBKT` `R0/BandEdge.lean:52` (2/π imported); `R0/PowerLawMemoryHorizon.lean:61`. | IDENTITY-ONLY | A task-readable trace. The RETENTION v1.7 cohort was void (LMEV-0066), and the sparse-Hebbian write was negative (LMEV-0068). | 3 |
| IF-SEPARATION-HOMEOSTAT (4949) | Semantic margin vector. | `differentiation_separates` `R0/Growth.lean:235` (2-site); `clamps_separate_of_nondegen` `R0/BindingContraction.lean:119`. | PROVED-TOY | Semantic margins on real inputs. | 3 |
| IF-LEARNING-HOMEOSTAT (4980) | Owner-scoped delta with legality receipt, for an **out-of-energy** policy. | The typed update state trains only `energyFast` (`R0/EngineRuntimeBridge.lean:271`). The legality gate `R0/CertifiedCoherenceGrowth.lean:56` is monotone by construction. | ABSENT | A learning law for out-of-energy controller parameters, and owner scoping. | 4 |
| IF-HOMEOSTAT-BODY (3709) | Schedule; gate: "applies outside forbidden contrast phases". | `epMeasurementState_safe` `R0/EngineRuntimeBridge.lean:262` freezes the 7 `EPParameterBlock`s (`:220`), and **no noise/β/schedule block exists**. `alternation_no_leak` `R0/EPAlternation.lean:114` (unbuilt) covers directed gain only. | IDENTITY-ONLY | Add a schedule block and prove measurement slots freeze it. Also prove the EP identity fails if β changes between free and nudged phases. | 4 |
| IF-HOMEOSTAT-THOUGHT (5197) | Schedule. | None. | ABSENT | Consumer semantics. | 3 |
| IF-HOMEOSTAT-AGENCY (5445) | Energy and phase budget. | None. | ABSENT | Consumer semantics. | 3 |
| IF-HOMEOSTAT-LANGUAGE (5693) | Function-specific schedule. | None. | ABSENT | Consumer semantics. **This is the one group interface on the language path.** | 4 |
| IF-BINDING-THOUGHT (5011) | Joint role-filler state. | As for IF-BINDING-HOMEOSTAT. | CONDITIONAL | A consumer. | 3 |
| IF-N2-THOUGHT (5042) | Target-root distribution. | N2 geometry: `positiveLowerEscapeBarrier_of_ballQuadraticLower` `R0/CycleBarrier.lean:77`; `isolationBoundary_of_globalQuadraticLower` `R0/CycleWinding.lean:427`. No distribution object. | IDENTITY-ONLY | A predictive distribution. N2 evidence is mixed or negative (LMEV-0037/0038/0039). | 3 |
| IF-RETENTION-THOUGHT (5073) | Working-context trace. | As for IF-RETENTION-HOMEOSTAT. | IDENTITY-ONLY | GAP-WORKING-CONTEXT. | 4 |
| IF-MOUTH-THOUGHT (5104) | Confidence with calibration receipt. | `physicalSelector_eq_ideal_of_stateError` `R0/MarginStablePhysicalSelection.lean:35`; `selection_margin` `R0/NoisyOscillatorCueReadout.lean:49`. | CONDITIONAL | A calibrated confidence. MOUTH readouts sit at a learned-linear ceiling (LMEV-0033). | 3 |
| IF-TEMPORAL-THOUGHT (5135) | Eligibility trace. | `delayed_improvement_probability` `R0/DelayedSuccessorEligibility.lean:126` (Fin-2). | PROVED-TOY | A trace on the actual body. | 3 |
| IF-ARCHIVE-THOUGHT (5166) | Retrieved episode. | None. The ARCHIVE claim has empty `lean_decls`. | ABSENT | Retrieval semantics. | 3 |
| IF-AGENCY-THOUGHT (5228) | Think/commit gate; gate ablation must change the trajectory, not the sensory history. | The typed outcome `OutcomeKind` `R0/TransactionalGrowthSemantics.lean:22` (commit/restore/quarantine). | IDENTITY-ONLY | A gate sourced from AGENCY, and an ablation theorem. | 3 |
| IF-LEARNING-THOUGHT (5259) | Out-of-energy delta. | None; see IF-LEARNING-HOMEOSTAT. | ABSENT | A learning law. | 4 |
| IF-THOUGHT-RETENTION (4019) | Write event; the gate is "write intervention changes later trace at fixed body history". | None. BoundedNonsettling memory is never written. | ABSENT | A write/read contract. | 4 |
| IF-THOUGHT-AGENCY (5321) | Candidate trajectory with causal trace. | `learned_actual_path_bound` `R0/FiniteSuccessorTrajectories.lean:258` (a frozen-K Fin-2 run). | PROVED-TOY | Trajectories generated by THOUGHT. | 3 |
| IF-THOUGHT-AGENCY-UNCERTAINTY (5352) | Calibrated uncertainty vector. | None beyond margin/abstention, `R0/TopOneMarginStability.lean:97`. | ABSENT | An uncertainty estimator. | 3 |
| IF-WORLD-AGENCY (5290) | Timestamped observation. | `GroundedEffect` `R0/GroundedSymbolContract.lean:21` (generic types). WORLD claim `lean_decls` is empty. | ABSENT | A typed environment transition (GAP-GROUNDED-WORLD-ACTION-LOOP). | 4 |
| IF-ARCHIVE-AGENCY (5383) | Retrieval confidence and novelty. | None. | ABSENT | Novelty computed before storage. | 3 |
| IF-MOUTH-AGENCY (5414) | Action feasibility and confidence. | As for IF-MOUTH-THOUGHT. | CONDITIONAL | Calibration. | 3 |
| IF-LEARNING-AGENCY (5476) | Out-of-energy delta. | None. | ABSENT | A learning law. `symUpdate_broadcast_null` `R0/NullBroadcast.lean:107` rules out the naive reciprocal three-factor variant. | 4 |
| IF-AGENCY-LEARNING (3616) | Learn/hold gate; ablation must change updates, not observations. | `parameterAccess` frozen/trainable `R0/EngineRuntimeBridge.lean:237-275` (fixed schedule, rfl). | IDENTITY-ONLY | An AGENCY-sourced gate and an ablation theorem. | 3 |
| IF-AGENCY-EAR (3864) | Listen gate. | None. | ABSENT | Gate semantics. | 2 |
| IF-AGENCY-MOUTH (4205) | One arbitrated action. | `alternativeInterventions_length_le_one` `R0/FrozenPhysicalCandidateLaw.lean:842`: at most one intervention, on transformer candidates. | CONDITIONAL | A decision-to-render link. | 3 |
| IF-AGENCY-TEMPORAL (4639) | Gate. | None. | ABSENT | Gate semantics. | 2 |
| IF-AGENCY-ARCHIVE (4825) | Writer-bound archive selection. | Owner-checked commit: `tryCommit` `R0/NurseryTransactionLifecycle.lean:58`; `beginConsequence_owner_unique` `R0/NurseryTransactionInvariants.lean:80`. | IDENTITY-ONLY | A selection policy. | 3 |
| IF-AGENCY-MOUTH-DECISION (5848) | Tagged Listen/Think/Replay/Learn/Speak/Act union. | **No Lean type.** | ABSENT | The decision type, plus the identity-matching precondition with IF-AGENCY-MOUTH. | 4 |
| IF-LANGUAGE-PI (5724) | Validated workload. | None. | ABSENT | Blocked on LANGUAGE. | 2 |
| IF-BODY-ANALOG (5755) | Phase vector with settle and root-identity receipt. | `EngineEnergySnapshot` `R0/EngineRuntimeBridge.lean:47`: a decoding boundary with non-negativity as a field. `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad` `:108`. | CONDITIONAL | A device decoding. | 1 |
| IF-EAR-ANALOG (5786) | Input transduction. | `drivenEnergy_bddBelow` `R0/Zeeman.lean:107`: the phase-clamp field keeps energy bounded below, so it is EP-compatible. `zeemanEarPhaseEP` `:197`. | PROVED-GENERAL (for the model field) | A device transducer. | 1 |
| IF-MOUTH-ANALOG (5817) | Device readout with calibration. | B15 (outside the library): `network_drift_identity`, `equilibrium_decoder`, `equilibrium_negative_linearization` `experiments/lm_core/substrate_hybrid/rr03_b15_oscillator_readout_v1/PhaseReadoutBridge.lean:78,116,127`. This is a continuous-phase readout with local stability and no convergence. Also `CalibratedScalarMeasurement` `R0/CalibratedDeviceLearningBridge.lean:117`. | PROVED-TOY | A device. The B15/B16 **simulated** readout tied the digital arm and lost to KV (`review/C_learning.md:15`). | 1 |

---

## 4. Capability paths and profiles (cross-cutting)

| path / profile | what it requires of this group | best Lean | formal | empirical | missing | crit |
|---|---|---|---|---|---|---|
| **PATH-MINIMAL-ADAPTIVE** / PROFILE-MINIMAL-ADAPTIVE (`LMJ:5900,6039`) | Nothing. The homeostatic schedule is a frozen constant, the WIRE is zero, and an external script supplies decisions and writes. | SH-01…05 give an end-to-end Fin-2 instance: `sh01_learning_probability` `R0/BoundedLocalAssociationLearning.lean:1455`; `sh05_same_learner_finite_contract` `R0/ContinualAssociationControls.lean:1026`. | PROVED-TOY | RUNS-BUT-LOSES. Stage 1 (dev, unregistered): the local contrast rule learns T1 (0.420 bits) against heat-matched, shuffled and frozen controls, but loses to backprop, reservoir and KV on every task. There is no retention (`NL/results/analysis/STAGE1_RESULTS.md:40-75`). | LEARNING-runtime and retention gaps. Nothing from this group. | 5 |
| **PATH-CONTINUAL-LANGUAGE** / PROFILE-CONTINUAL-LANGUAGE (`LMJ:5925,6168`) | HOMEOSTAT is included and not frozen. AGENCY is replaced by constant ALLOW gates plus scripted decisions and retention writes. | LANGUAGE claim `lean_decls` is empty. HOMEOSTAT has only retired-doctrine decls. | ABSENT (group share) | NOT-RUN as rungs. Historically, EP on a 12-token grammar reached 0.637 against BPTT 0.720: "EP UNDERPERFORMS" (`docs/EP_VEHICLE_VERDICT_2026-07-04.md:8-33`). | The homeostat (selector + non-destructive switching), plus everything upstream. | 5 |
| **PATH-AUTONOMOUS-MIND** / PROFILE-AUTONOMOUS-NONLINGUISTIC (`LMJ:5956,6254`) | All of HOMEOSTAT, THOUGHT and AGENCY. Only EX-GOAL/OUTCOME/WORK are allowed. Language is removable (`LMJ:7198`). | See the organ rows. The C5 surface replacement is conditional (`R0/GroundedSymbolContract.lean:288`). | ABSENT (policy); PROVED-TOY (pieces) | NOT-RUN | Every AGENCY/THOUGHT row above. | 5 |
| **PATH-PI-PRODUCT** / PROFILE-PI-PRODUCT (`LMJ:5988,6269`) | PI, with an explicitly external scripted loop. | Ledger only. | ABSENT | NOT-RUN (no Pi run) | PI-1, then LANGUAGE. | 2 |
| **PATH-ANALOG** / PROFILE-ANALOG (`LMJ:6017,6355`) | ANALOG. The observation, temporal credit and decisions are bench-scripted, and the schedule is frozen. | Calibration bridge `R0/CalibratedDeviceLearningBridge.lean:408`. | CONDITIONAL | NOT-RUN | A device model and hardware. | 1 |

---

## 5. Coverage frontier (10 gaps, `LMJ:6461-6690`)

| gap | lean_targets (LMJ) | best Lean | formal | empirical | missing | crit |
|---|---|---|---|---|---|---|
| **GAP-LEARNING-RUNTIME** (6463) | Finite-depth EP error; EP scheduler state machine. | The scheduler: `R0/EngineRuntimeBridge.lean:262,271` (rfl); `R0/EPAlternation.lean:114` (unbuilt). The settle error is only a triangle bound with supplied residuals (`:183`). Gradient identities: `R0/FiniteTempEP.lean:206`; scratch F1 `NL/lean/CoherenceContrastKL.lean:283,738`. | IDENTITY-ONLY | RUNS-BUT-LOSES (stage 1) | A finite-depth or mixing bound. There is no convergence-to-equilibrium or mixing theorem (`R0/LangevinEstimatorRefinement.lean:185`: "proves no mixing"). | 5 |
| **GAP-STABILITY-PLASTICITY** (6490) | Basin-preservation condition; bounded update invariant. | `R0/ApproximateProtectedRetention.lean:32` (a linear bank); `R0/RetentionPlasticity.lean:226` (an impossibility); `R0/ThermalEpochCapitalLegality.lean:156` (a field). | CONDITIONAL | RUNS-BUT-LOSES. Stage 1: all oscillator arms forget A below the prior (`STAGE1_RESULTS.md:56`). | A basin-preservation theorem for a coupling update on the actual energy. | 5 |
| **GAP-GROUNDED-WORLD-ACTION-LOOP** (6515) | Typed environment transition interface. | `R0/GroundedSymbolContract.lean:21,63` (generic, conditional). `R0/RewardGatedSuccessorCredit.lean:2-4`: an explicit Fin-2 reward environment ("reward environment is explicit and informative"). | PROVED-TOY | NOT-RUN | An environment type with a transition law, an action type and viability. | 4 |
| **GAP-VALUE-MODULATOR** (6537) | Permitted-global-signal contract. | `symUpdate_broadcast_null` `R0/NullBroadcast.lean:107` (general negative); `null_broadcast_preserved` `R0/RewardCreditAlignment.lean:131`. | PROVED-GENERAL (negative constraint only) | NOT-RUN | A positive contract: which global signal is legal, where it enters, and its locality. | 4 |
| **GAP-WORKING-CONTEXT** (6560) | Typed write/read state contract. | Memory-conditioned drive toy `R0/BoundedNonsettling.lean:133`. | PROVED-TOY (read only) | RUNS-BUT-LOSES (adjacent: LMEV-0068 negative, LMEV-0066 void) | A write/read contract on the driven carrier. | 4 |
| **GAP-AMPLITUDE-DRIVEN-BODY** (6582) | Open-system work identity; amplitude-state refinement. | `R0/StuartLandauReciprocalCLR.lean:309` (exact split); `R0/StuartLandauEnergyRate.lean:27,58` (instantaneous; rate ≤ 0 if the residual power is bounded); `R0/OscillatoryCoherenceCapitalGrowth.lean:206`. | IDENTITY-ONLY | NOT-RUN | A work identity W = ΔE + Q for driven Stuart–Landau, and an amplitude refinement to phase-only. | 3 |
| **GAP-COHERENCE-CAUSAL-ADVANTAGE** (6603) | Intervention/object identity schema. | None. | ABSENT | RUNS-BUT-LOSES. Stage 1: the non-periodic Gaussian twin ties or beats A1, so "periodicity is decorative" (`STAGE1_RESULTS.md:54,141`). | An intervention schema and a matched-null verdict. | 3 |
| **GAP-THERMODYNAMIC-ACCOUNTING** (6625) | External-work and first-law identity. | IFT for one uniformized jump kernel with no work protocol: `R0/FiniteOscillatorFluctuationTheorem.lean:3-16,316`. The "single time-homogeneous kernel" reading is from `inventory/L2_foundation_lib.md:362`. `freeEnergy_sub_equilibrium_eq_relativeEntropy` `R0/FiniteNonequilibriumFreeEnergy.lean:77`. Capital second law with supplied ledgers: `R0/CoherenceCapitalThermodynamics.lean:116`. **New, scratch:** F1 ties the EP contrast to the KL/excess-free-energy gradient, `excessFreeEnergy_hasDerivAt` `NL/lean/CoherenceContrastKL.lean:397`, on finite grids. | IDENTITY-ONLY | RUNS-BUT-LOSES. The stage-1 heat ledger closes to 0.24%, but about 95% of the heat is data injection. The learned couplings have no heat channel, so η cannot be computed (`STAGE1_RESULTS.md:59-61`). | A time-inhomogeneous (protocol) fluctuation theorem with work at coupling updates, and a bipartite learning-rate bound (T3/T4 in `inventory/L2_foundation_lib.md:437-454`). | 2 |
| **GAP-SCALE-SUBSTRATE-TRANSFER** (6645) | Dimensionless refinement map. | Exact lumping `R0/KuramotoTopologyTransport.lean:188`. `gridLaw_mutuallySingular_haar` `R0/TorusHaarGibbsLimit.lean:303` is a boundary result. | ABSENT | NOT-RUN | The map and a transfer protocol. | 1 |
| **GAP-RESOURCE-SCALING** (6667) | Resource-accounting schema. | `R0/EnergyAccountedLearningStep.lean:18,64`; `R0/CalibratedDeviceLearningBridge.lean:279`. | IDENTITY-ONLY | NOT-RUN (M1 kernel only) | A task-normalized energy-delay-memory protocol and a Pi run. | 2 |

---

## 6. Global invariants that bind this group

| invariant (LMJ line) | best Lean | formal | missing |
|---|---|---|---|
| "Asymmetric overlay and every homeostatic parameter change are hard-off during EP measurements" (10) | `R0/EngineRuntimeBridge.lean:262`. The overlay and K_succ are off, and 7 blocks are frozen. Homeostatic β/noise/schedule is **not a block**. | IDENTITY-ONLY (partial) | A schedule block, and a theorem that EP needs a fixed β across the three measurements. |
| "Each function has a preregistered operating-point selector" (12) | None. The linked decls encode the retired single point. | ABSENT | The selector object. |
| "External-input-off is not undriven: … drive, noise, energy source and stopping law" (13) | Drive decomposition `R0/StuartLandauReciprocalCLR.lean:309`; toy orbit `R0/BoundedNonsettling.lean:27`. No stopping law. The nearest analogue is the absorption-time bound for a *learning* process, `R0/FiniteRankedProgressAbsorption.lean:683`. | PROVED-TOY | A stopping law and a paid drive for thought. |
| "Language ear and mouth are removable while internal planning … remain causally testable" (14) | `R0/GroundedSymbolContract.lean:288`. The invariance is a field. | CONDITIONAL | A causal test on the actual body. |

---

## 7. What "physical realization" in Lean actually is

- **`OscillatorySystemRealization.lean`**
  - The six-layer validator (`:41-169`) is logic over arbitrary predicates.
  - `OscillatorySubstrateRealization` (`:180-210`) reuses the exact drift identity.
  - The only scientific bridge is the `clr_is_negative_taskGradient` **field** (`:239`). The file's own docstring says: "Neither theorem identifies those two gradients for an arbitrary runtime" (`:13-16`).
  - The inhabitants are an engineered Fin-2 task and a zero-drift witness:
    - the Fin-2 task defines the loss as −drift·sign (`R0/OscillatoryPrimitiveGeneration.lean:147-165`);
    - the zero-drift witness is `R0/ExplicitOscillatorLearningWitness.lean:265`.
- **`FrozenPhysicalCandidateLaw.lean`**
  - It is not hardware. It is a deterministic selection-and-authorization law, sealed before measurement R35, over transformer "physical-path" features at owner layers 4/9/14 (`:21-52`), with min/max normalization.
  - It adds native fallback (`:829`), at most one intervention (`:842`) and error-slack stability (`:910`).
  - It is a real, general, small selection law. Of this group it is relevant only to AGENCY.
- **`CalibratedDeviceLearningBridge.lean`**
  - It provides a decidable rational calibration gate (`:29-55`) and conservative energy metering (`:279-316`). Its capstone (`:408`) turns **supplied** channel enclosures into canonical receipts.
  - The node title itself says "empirical conformance remains external" (`:449-451`).
- **`ThermalEpochCapitalLegality.lean`**
  - It is a hot-explore/cold-commit transaction layer. Retention, estimator accuracy, entropy accounting and escape hazard are all receipt fields (`:146-174`).
  - The header says: "does not prove Langevin mixing, a barrier-to-rate law, total-entropy metrology, calibration truth, or any device bridge" (`:17-18`).

**Net:** the physical-realization layer is honest engineering scaffolding for *how a device result would be admitted*. It proves nothing about any device, and it has no device model.

---

## 8. Precise missing pieces, prioritized for the language mind

1. **A learning law for out-of-energy parameters** (homeostat, thought, agency; also WIRE/TEMPORAL/ARCHIVE).
   - EP-type identities cannot supply it.
   - Needed: a locality-respecting rule plus a descent or improvement theorem, at least on a finite toy.
   - It must respect the proven null-broadcast constraint.
2. **A homeostat.** Needed pieces:
   - a typed selector;
   - a schedule block in the EP scheduler, with a theorem that β/noise is frozen across free/±nudge;
   - a basin/readout-preservation theorem under an operating-point change;
   - the HOMEOSTAT-1/2 experiments.
3. **Driven internal dynamics on the actual body.**
   - A Stuart–Landau or gain-controlled nonreciprocal version with a paid work source, a noncollapse window and a stopping law.
   - A write-to-slow-variable construction.
   - Today there is only a 2-D rotation toy and the proof that the undriven body settles.
4. **Agency primitives.** A decision-union type, an environment transition type, a permitted value-modulator contract, and a two-action gate test.
5. **Deployment.** One actual Pi microbenchmark (PI-1). ANALOG stays roadmap until there is a device model and hardware.

## Sources opened this session

- `LMJ:2290-3489` (organs), `LMJ:3492-5877` (interfaces as listed), `LMJ:5879-7243` (critical path, paths, profiles, frontier, invariants, ablation, actuation).
- `generated/living_mind_status.md:615-863`.
- `program/claims/{LM-HOMEOSTAT-MULTIPHASE, LM-THOUGHT-CONTINUOUS, LM-AGENCY-VIABILITY, LM-DEPLOY-PI, LM-DEPLOY-ANALOG, LM-WORLD-ACTION-LOOP, PHY-NEGENTROPY-ACCOUNTING, LM-RESOURCE-ADVANTAGE, FND-SCALE-SUBSTRATE-INVARIANCE, …}.json`.
- `program/living_mind/work_registry.json` (LMFORMAL-0002/0011/0016, LMWORK-0016/0018/0019/0024/0027/0029/0030/0031/0032/0035/0044).
- `experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`.
- `experiments/lm_core/formalization/LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md`.
- The Lean files cited above.
- The scratch F1 `NL/lean/CoherenceContrastKL.lean` (header and declaration list; `compile.log` exit 0).
- `NL/results/analysis/STAGE1_RESULTS.md:1-120` and the cited lines.
- `docs/THROUGHPUT_BENCH_2026-07-05.md`, `docs/OPERATIONAL_SPEC_PI_DEMO_2026-07-05.md`, `docs/EP_VEHICLE_VERDICT_2026-07-04.md`.
- The prior inventories `inventory/L1_outside_lib.md`, `inventory/L2_foundation_lib.md`, `inventory/H_history.md`, `review/A_lean.md`, and the grep of `review/C_learning.md`.
