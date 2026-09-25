# Gap map — MEMORY group: BINDING, RETENTION, SEPARATION, ARCHIVE (+ 27 memory interfaces, 12 rungs)

Read-only survey, 2026-09-22. No repository was modified. No Lean was run for this report; every Lean
statement below was read at the cited line. Unbuilt-module compile status is taken from the session's
own compile logs (`S/inventory/L2_foundation_lib.md:263-268`, `S/inventory/L1_outside_lib.md:113`).

Path prefixes:
- `F/` = `/Users/parzival/workspace/foundation-main/`
- `R0/` = `F/Foundation/Rung0_Substrate/`
- `LM` = `F/program/architecture/living_mind.json`
- `S/` = `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/`

Formal classes:
- **PROVED-GENERAL**: holds for the oscillator dynamics the architecture actually uses (pairwise Kuramoto, fixed K, frozen amplitude).
- **PROVED-TOY**: holds only for a tiny or designed instance (2 sites, 2 cells, a Z4 grid, a designed gadget chain).
- **CONDITIONAL**: the hard premise is a supplied structure or receipt that no file constructs.
- **IDENTITY-ONLY**: a correct identity or bookkeeping fact that says nothing about whether the mechanism works.
- **ABSENT**: nothing in Lean.

Empirical classes:
- **DEMONSTRATED-VS-NULL**: beat its strongest matched null.
- **RUNS-BUT-LOSES**: ran, but lost to a null or failed.
- **NOT-RUN**: never tested.

---

## 0. Bottom line for this group

**The belief is half right here.** Lean has more memory-shaped content than the program's own map credits:
- The crosswalk links only 8 declarations to these four organs, and none to ARCHIVE (`F/experiments/lm_core/reconciliation/formal_map/formal_declaration_map.tsv:10,201-203,230,241,275,463`).
- The status view counts BINDING 3, RETENTION 2, SEPARATION 3, ARCHIVE 0 (`F/generated/living_mind_status.md:625-632`).
- In fact about 35 files are relevant.

But that content falls into three classes. None of them is what the organs need.

1. **On the real body, Lean proves inference, not memory.**
   - A clamped Kuramoto settle provably goes to the critical set (`R0/RestrictedKuramotoFlow.lean:361`).
   - On a convex branch, the settled state is independent of the initial condition (`R0/BindingContraction.lean:71`). Read plainly, the settle erases free-state history. That is an anti-retention statement for phases.
   - A single shared coupling cannot both keep an overlapping old code and store a new one (`R0/RetentionPlasticity.lean:226`). This is an obstruction.
2. **The positive memory theorems depend on a premise nobody has built.**
   - Unique fixed points, exponential recall into a basin, cue-withdrawal recall and settled-state equality all need `StrictMonoGradOn`/`StrongMonoGradOn` plus forward invariance.
   - A repo-wide grep finds these premises only in the files that define or consume them. They are never discharged for any Kuramoto instance.
   - The basin files are also outside the built umbrella (`StrongPLMBasin`, `CueWithdrawalRecall`, `BindingSettledState`: umbrella=0).
3. **The positive storage theorems are about other carriers.** They are general *for those carriers*:
   - a product-of-wells energy that is not the body's pairwise energy (`R0/MultiwellPhaseMemory.lean:41-53`, unbuilt);
   - orthonormal linear address banks (`R0/AddressedBank.lean:41`);
   - two-cell binary-phase samplers (`R0/ContinualAssociationControls.lean:1026`);
   - designed Z4 gadget chains with a prescribed curriculum (`R0/BoundedDegreeLearningGadgetCascade.lean:450`);
   - a digital Fold tree whose exact recovery holds because the leaves are stored (`R0/FlatFoldRuntime.lean:1-11,723`).

**Nothing in Lean ties a learning rule running on the body's couplings to an addressable, retained basin.** There is also nothing on replay or consolidation, and nothing on role-filler or variable binding (grep finds no occurrence).

**Empirically, every rung in the group is open** (`F/generated/living_mind_status.md:640-699`). Every test that ran lost to its strongest null. Two tests pass their own preregistered, weaker nulls: BINDING-1 against the random reservoir, and SEPARATION-1 against the golden hash.

---

## 1. Credit ledger: what the Lean actually gives this group

### 1a. On the actual body (pairwise Kuramoto, fixed K, T=0, ω=0, frozen amplitude, hard clamp)

| declaration | file:line | statement | class |
|---|---|---|---|
| `restrictedKuramotoFlow_velocity` | `R0/RestrictedKuramotoFlow.lean:355` | constructed clamped flow has velocity −L†∇H(e₀+Ly) (discharges `hflow`) | PROVED-GENERAL |
| `restrictedKuramoto_omegaLimit_subset_critical` | `R0/RestrictedKuramotoFlow.lean:361` | every ω-limit point of the clamped flow is restricted-critical; title at :391 says it gives no nonemptiness, point convergence, uniqueness or WTA | PROVED-GENERAL (inclusion only) |
| `kuramoto_converges_to_PLMs` | `R0/KuramotoFlowGlobal.lean:338` | same for the unclamped flow | PROVED-GENERAL (inclusion only) |
| `restrictedEnergy_hasGradientAt`, `binding_omegaLimit_subset_critical`, `kuramoto_binding_omegaLimit_subset_critical` | `R0/BindingRelaxation.lean:90,120,164` | clamping commutes with the gradient; LaSalle on the restricted energy | PROVED-GENERAL |
| `retention_forces_zero_plasticity_kuramoto` | `R0/RetentionPlasticity.lean:226` | a rank-one cos-code coupling write that preserves an overlapping prior configuration's energy stores zero energy on the new configuration | PROVED-GENERAL obstruction |
| `kuramotoEnergy_eq_neg_inner` | `R0/RetentionPlasticity.lean:198` | H(K,φ) = −⟨vec K, cosCode φ⟩ (energy is a linear K-readout) | IDENTITY |
| `drivenEnergy_bddBelow` | `R0/Zeeman.lean:107` | Kuramoto plus soft Zeeman ear is bounded below; no driven flow is constructed | IDENTITY |
| `forgetConnectedTaskSignal_not_injective` | `R0/SpatialTemporalMemoryBridge.lean:267` | carrier coordinates (η, z, α, horizon, NPD, rank) do not determine a task signal | PROVED-GENERAL obstruction |

### 1b. Conditional on premises never constructed

| declaration | file:line | undischarged premise | build |
|---|---|---|---|
| `binding_unique_critical_of_strictMonoGrad` | `R0/BindingRelaxation.lean:148` | `StrictMonoGradOn gS C` | built |
| `binding_omegaLimit_indep_of_init` | `R0/BindingContraction.lean:71` | `hmono`, plus the into-C memberships `hC₁` and `hC₂` | built |
| `restrictedKuramoto_omegaLimit_indep_of_init` | `R0/RestrictedKuramotoFlow.lean:369` | `hmono`, `hC₁`, `hC₂` | built |
| `restrictedKuramoto_settledState_indep_of_init` | `R0/BindingSettledState.lean:117` | `hmono`, `hsub`, and ω-limit nonemptiness `hne` | unbuilt |
| `StrongPLMBasin.dist_to_center_le_exp` / `tendsto_center` / `omegaLimit_eq_singleton` | `R0/StrongPLMBasin.lean:115,136,151` | uniform modulus μ and forward invariance (structure fields at :50-57) | unbuilt; compiles per `S/inventory/L2_foundation_lib.md:267` |
| `restrictedKuramotoStrongPLMBasin_of` | `R0/StrongPLMBasin.lean:196` | discharges only the velocity premise; `hmono` and `hforward` remain | unbuilt |
| `cueWithdrawal_tendsto_plm`, `cueWithdrawal_readout_closer_than_wrong` | `R0/CueWithdrawalRecall.lean:77,142` | a `StrongPLMBasin`, a `CueEntryReceipt` (:26) and a decoder margin | unbuilt |
| `fixedpoints_ne_of_nondegen`, `clamps_separate_of_nondegen` | `R0/BindingContraction.lean:105,119` | witness `gSB yA ≠ 0`; the unconditional form is false (header :20-27) | built |
| `joint_scaling_yields_unbounded_connectedTaskSignalHorizon` | `R0/SpatialTemporalMemoryBridge.lean:186` | the `SpatialDynamicTemporalLaw`, `PowerLawTemporalReceipt` and `TaskReadabilityBridge` receipts | built |
| `spatialCorrelation_le_power` | `R0/FiniteTorusPowerEnvelope.lean:294` | `GreenLogBandReceipt` and `SpatialCorrelationGreenReceipt` | built |
| `selectedPath_twoStageRecovery_exact`, `physicalWinner_preserved_by_bound_hierarchy` | `R0/FoldRuntimeNPDComposition.lean:326,352` | `FoldRuntimeNPDCompositionWitness` (:156); it is used only as a field in `R0/OscillatorySystemRealization.lean:352` and `R0/OscillatoryStructuralCapitalGrowth.lean:59` and is never constructed | built |

A grep for `StrongMonoGradOn|StrictMonoGradOn|IsForwardInvariant` over `F/Foundation` finds hits only in `StrongPLMBasin`, `BindingRelaxation`, `BindingContraction`, `BindingSettledState` and `RestrictedKuramotoFlow`. No instance exists anywhere.

### 1c. Proved in general, but for a carrier the body does not have

| declaration | file:line | carrier | build |
|---|---|---|---|
| `multiwellPhasePotential_line_hasDerivAt_zero`, `…insert_preserves_prior_stationarity` | `R0/MultiwellPhaseMemory.lean:160,176` | energy Σₑ stiffness·∏ₐ(1 − cos(gap − storedGapₐ)); its harmonic order grows with the number of memories (:10-13) | unbuilt; compiles |
| `multiwellStoredCurvatureWeight_insert`, `…_eq_zero_of_cos_eq_one` | `R0/MultiwellPhaseMemory.lean:218,234` | inserting a memory multiplies prior curvature by (1 − cos Δgap); curvature can vanish | unbuilt |
| `multiwellPhasePotential_line_secondDeriv`, `…_pos_of_discrimination` | `R0/MultiwellPhaseMemoryCurvature.lean:234,304` | pointwise Hessian only; no neighbourhood, basin or recall (:13-14) | unbuilt |
| `cue_conditioned_linear_addressing`, `orthonormal_address_capacity_le_finrank` | `R0/AddressedBank.lean:41,50` | linear bank with orthonormal cues; "no learning, settle, noisy/partial-cue correction" (:13-19) | built |
| `abs_addressedBankCrosstalk_le` | `R0/AddressedBankInterference.lean:85` | crosstalk ≤ (#others)·A·μ for coherence μ; deterministic, linear | built |
| `protectedInnovationUpdate_preserves_readout`, `addressedTargetError_after_regularizedProtectedInnovation` | `R0/ProtectedInnovationUpdate.lean:79`; `R0/RegularizedProtectedInnovation.lean:85` | Gram-Schmidt protected delta rule; exact retention of orthonormal cues | built |
| `approximateProtectedRetention` | `R0/ApproximateProtectedRetention.lean:32` | a write ε-close to the ideal update forgets ≤ ε‖cue‖; ε is a premise (:4-5) | built |
| `extendedProtectedSpan_finrank_eq_succ`, `extendedProtectedCue_card_le_finrank` | `R0/ProtectedSubspaceGrowth.lean:120,160` | rank grows by one per novel cue, capped at finrank | built |
| `applyAddressedCorrections_recovers_all` | `R0/SequentialAddressedLearning.lean:165` | a finite schedule over orthonormal cues recovers all targets; the header disclaims replay and consolidation (:16-20) | built |
| `exists_minimumNorm_supportedKuramotoCorrection`, `no_bounded_supportedKuramotoCorrection_of_radius_lt_minimum` | `R0/SupportedKuramotoStationarity.lean:99,137` | real sin-drift edge map; the least-norm ΔK that makes a pattern stationary. First order only: no basin (:10-12) | unbuilt |
| `recursiveUnfold_eq_leaves`, `unfold_refold_verifiedView`, `validReceipt_recursive_unfold_exact` | `R0/FlatFoldRuntime.lean:723,791,868` | digital Fold tree; exact recovery from the retained cold archive, never from summaries (:4-7) | built |
| `frontierInsertion_carryCount_le_log`, `validFrontierReceipt_inherits_bounds` | `R0/FlatFoldRuntime.lean:620,892` | binary-carry frontier; occupied levels ≤ log₂T + 1 | built |
| `powerLaw_memoryHorizon_tendsto_atTop` | `R0/PowerLawMemoryHorizon.lean:86` | Σ k^(−α) diverges for α ≤ 1; "persistence statement only" (:84-85) | built |
| `qlro_amplitude` | `R0/VortexMarginality.lean:175` | Gaussian characteristic function = exp(−v/2); the header :171-172 says the log-divergence stays paper-level | built |
| `band_edge_is_KBKT` | `R0/BandEdge.lean:52` | R₀(K/D) = R₀(2/π) ⇔ K/D = 2/π, with 2/π imported | built |
| `plmFingerprint_lipschitz` | `R0/ModeMap.lean:101` | mode fingerprint is k·2δ-Lipschitz in cluster phases | built |
| `tryCommit_wrongOwner`, `tryCommit_stale`, `begin_abort_roundtrip` | `R0/NurseryTransactionLifecycle.lean:137,130,117` | pure transaction reference machine; no runtime refinement (:13-14) | built |

### 1d. PROVED-TOY

| declaration | file:line | instance |
|---|---|---|
| `differentiation_separates`, `differentiation_energy` | `R0/Growth.lean:235,277` | 2 collided sites plus 1 discriminator; arg(a + b·e^{iψ}) ∈ (0, π) |
| `sh05_same_learner_finite_contract` | `R0/ContinualAssociationControls.lean:1026` | 2 cells with binary phases; A→B→A′ over 14 boundaries; P ≥ 87/256; risk ≤ 1/2 − 1/2048 |
| `collision_cannot_both_learn`, `lookup_strictly_beats_final_sampled` | `R0/ContinualAssociationControls.lean:702,783` | capacity obstruction; the digital lookup provably beats the sampled learner |
| `cascade_terminal_retention` | `R0/BoundedDegreeLearningGadgetCascade.lean:450` | designed Z4 gadget, q ≥ 3 masks; final residuals below initial |
| `every_finite_prefix_reached_ae` | `R0/SquareChainLearningLiveness.lean:938` | designed half-line chain, prescribed curriculum; at some time the first n tasks are simultaneously correct; no persistence and no rate (unbuilt; compiles per `S/inventory/L1_outside_lib.md:113`) |
| `delayed_improvement_probability` | `R0/DelayedSuccessorEligibility.lean:126` | the delayed trace is a digital eligibility token with a `Fin 9` lifetime |

### 1e. Learning-law identities that feed the organ parameters (IDENTITY-ONLY)

- `finiteTempEP` (`R0/FiniteTempEP.lean:206`).
- `zeemanEarMagEP` and `zeemanEarPhaseEP` (`R0/Zeeman.lean:170,197`).
- The scratch candidate `S/negentropy_loop/lean/CoherenceContrastKL.lean`:
  - `crossEntropy_hasDerivAt` (:283);
  - `kuramoto_bond_contrast_hasDerivAt` (:471);
  - `kuramoto_contrastRule_descent` (:738), which says the all-edge contrast rule is a first-order descent direction of KL + L2 on a finite grid.
  - Its own scope list (:77-95) excludes finite steps, sampling and convergence. Nothing in it covers retention across tasks.
- Negative constraints on the rule:
  - `one_drift_forbids_two_distinct_targets` (`R0/CLRCouplingFieldDynamics.lean:161`);
  - `symUpdate_broadcast_null` (`R0/NullBroadcast.lean:107`).

---

## 2. What is missing, ranked by how much of the group it unblocks

**G1. A phase-cohesive basin theorem for the real clamped flow.** This is the single highest-leverage missing theorem.

The theorem would state the following. Let K ≥ 0 be symmetric, with every free site anchored-connected to a clamp. Let S_ρ = {y : |φᵢ − φⱼ| ≤ ρ on every edge with Kᵢⱼ > 0}, with ρ < π/2. Then:
- S_ρ is convex in free coordinates.
- ∇²H_S ⪰ cos ρ · L_g(K), where L_g(K) is the grounded Laplacian. Hence `StrongMonoGradOn (cos ρ · λ_min L_g(K)) (restrictedGrad (kuramotoGrad K) e₀ L) S_ρ`.
- A sublevel component {H_S < c} ⊆ S_ρ is forward invariant.
- Together these give `RestrictedKuramotoStrongPLMBasin` (`R0/StrongPLMBasin.lean:189-212`). S_ρ is bounded once clamps are fixed, so the same argument discharges ω-limit nonemptiness (`hne`).

The ingredients already exist:
- `grounded_quadform_posDef` (`R0/GroundedLaplacian.lean:85`);
- `anchoredUniformCycleHessian_posDef` (`R0/CycleWinding.lean:80`);
- `positiveLowerEscapeBarrier_of_ballQuadraticLower` (`R0/CycleBarrier.lean:77`);
- LaSalle (`R0/LaSalle.lean:149`).

What is missing:
- the Hessian of `kuramotoEnergy` as a derivative, not just the quadratic form;
- the integration step from a Hessian lower bound to strong monotonicity;
- the invariance argument.

Proving G1 would at once make all of these unconditional for a real instance:
- the uniqueness leg (`R0/BindingRelaxation.lean:148`);
- initial-condition erasure (`R0/BindingContraction.lean:71`);
- `R0/BindingSettledState.lean:117`;
- exponential recall (`R0/StrongPLMBasin.lean:115`);
- cue-withdrawal recall (`R0/CueWithdrawalRecall.lean:77`).

*Consequence to face (my inference, not a proven theorem):* with K ≥ 0 and first-harmonic coupling, H_S is strictly convex on S_ρ. So each clamp has at most one cohesive fixed point. On the attractive pairwise body, the cohesive "memory" per clamp is 1. The settle is a function of the drive, not a store. Stored content must then live in K, or in frustrated or second-harmonic couplings, or in separate addressed banks. That is exactly where the positive theorems in 1c and the experiments in §3 place it.

**G2. A theorem that a write creates a basin, plus an interference bound, for pairwise K.** Two parts are needed:
- *Creation:* a bounded local write by the rule that actually runs (contrast/EP, or CLR) makes a target pattern a strict minimum with an explicit margin. Today only first-order, minimum-norm stationarity exists (`R0/SupportedKuramotoStationarity.lean:99`).
- *Interference:* a perturbation bound saying a write ‖ΔK‖ ≤ δ moves each prior basin centre by O(δ/μ) and keeps its basin while δ < c·μ·r. This is the pairwise analogue of `R0/MultiwellPhaseMemory.lean:218`, and the GAP-STABILITY-PLASTICITY Lean target "basin-preservation condition" (`LM:6490`).

For pure first-harmonic Hebbian Kuramoto memory, the literature expects near-zero error-free capacity (Nishikawa–Lai–Hoppensteadt 2004, cited in `S/inventory/H_history.md:294`). So this may come out as an obstruction. That would be worth knowing.

**G3. Continual retention under the running rule.** No Lean statement bounds forgetting of task A while the contrast rule learns task B on shared K. None bounds it with interleaved replay either. The empirical answer so far is total forgetting (§3).

**G4. Quantitative separation through the settle.** On a cohesive branch, the implicit-function bound needed is:

  ‖y*(e_A) − y*(e_B)‖ ≥ ‖L†(g(ι_B y) − g(ι_A y))‖ / ‖∇²H_S‖

It needs a matching upper bound with 1/μ. This would turn the witness-conditional `R0/BindingContraction.lean:105-123` into a margin-transfer theorem from drive margins to settled margins. Beyond that, a learned-map separation or generalization statement does not exist at all.

**G5. Archive and replay.** Four pieces are absent:
- a retrieval-correctness theorem for a meaning-preserving key under noise, with a margin. The generic decoder lemma `R0/CueWithdrawalRecall.lean:123` is the only seed;
- a replay-efficacy theorem, for example that rehearsal of stored episodes bounds forgetting in G3;
- a consolidation law under a fixed budget;
- a construction of `FoldRuntimeNPDCompositionWitness` from the runtime.

**G6. Soft-ear driven binding.** A small missing piece: instantiate `FiniteBoundedAutonomousField` (`R0/RestrictedKuramotoFlow.lean:13`) with the Kuramoto + Zeeman field, then apply LaSalle (`R0/LaSalle.lean:149`). The binding theorems today are all hard-clamp (`clampEmbed`, `R0/BindingRelaxation.lean:69`). The ear port is a soft field.

**G7. Role-filler and variable binding.** There is no Lean at all; a grep for `role.?filler|variable binding|compositional` returns nothing. The only related result is the linear-reader dimension obstruction `no_single_secondOrder_reader_6_to_3` (`R0/SU2ReadoutRank.lean:26`).

**G8. Task-readable retention.** Two things are needed:
- an instance of `TaskReadabilityBridge` for the body (`R0/SpatialTemporalMemoryBridge.lean:186`);
- the typed write/read state contract that GAP-WORKING-CONTEXT names as its Lean target (`LM:6560`).

---

## 3. Empirical ledger for the group (verified sources)

| test | result | null | class |
|---|---|---|---|
| Binding reservoir null | `F/experiments/ep_kuramoto/binding_reservoir_null_results.json` VERDICT BINDING-SURVIVES-RESERVOIR: S 0.133, R 0.0125, S−R 0.120, leave-one-out 3/3 | random signed reservoir (3 draws) | passes its preregistered null |
| Binding base run | `F/experiments/ep_kuramoto/binding_by_relaxation_results.json`: VERDICT AMBIGUOUS; J at critical 0.556, ordered 0.074, disordered 0.958; `g_reported` 0.0; seed 101 disordered G0/G2/G3 J_joint = J_seq = 1.0 | disordered medium and greedy order | loses on absolute J; a greedy digital order solves every instance |
| Edge memory v2 | `F/docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md:8-10`: power-marginal memory CONFIRMED on 3/3 seeds; β = 2/π itself is BULK | exponential, stretched exponential and spin-glass decoys | DEMONSTRATED-VS-NULL (passive correlation only, dev tier; LMEV-0014 reviewed with narrowing) |
| Critical carry | `F/docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:1609-1614`: AMBIGUOUS, EP/BPTT = 0.900, "edge is temporally inert" | BPTT, carry reset | loses |
| EP recurrent vehicle | `F/docs/EP_VEHICLE_VERDICT_2026-07-04.md:8-24`: BRANCH 4, EP 0.637 < BPTT 0.720 | BPTT | loses |
| Static-K write/delay/read | LMEV-0066: INCONCLUSIVE_NONCONVERGENCE, 359/360 trials unconverged. LMEV-0068: WRITE_SIGNAL_ABSENT; correct-K 21/9/20 of 120 vs K0 21/8/20 (`F/program/living_mind/evidence.json`) | K0, wrong content | loses |
| Negentropy stage 1, T2 | `S/negentropy_loop/results/analysis/STAGE1_RESULTS.md:404-419,425-437`: every oscillator learner ends task A below the prior (A1_replica −1.490); retention fraction r 0.135 vs KV 0.932 | backprop, reservoir, KV | loses |
| Negentropy stage 1, T3 | `STAGE1_RESULTS.md:515-526`: held-out composition A1 0.000 bits vs E 0.427, D 0.318, C 0.260 | D, E, C, F | loses (ties the full KV memorizer at about 0) |
| Multiwell append/recall v2 | `F/experiments/lm_core/reconciliation/v2_receipts/lmw2-0f845171e9ed11b4153ac7a9d373ae79/NURSERY_MULTIWELL_APPEND_RECALL_V2_NEGATIVE_RESULT_DECISION_2026-08-26.md:21-25`: `MULTIWELL_OVERWRITE_CONTROL_FAILED`; shared-carrier cue and withdrawal fidelity 0.0 for all 5 addresses in 4 seeds; zero old-fidelity drop through append | overwrite, scramble | fails own gate |
| EP associative commit | `F/experiments/lm_core/results/nursery_ep_associative_commit_v1/governed-v1/EXPERIMENT_JOURNAL.md:9-17`: fidelity 1.0 new and retained vs no-write 0.242. The shared-matrix control in `result.json` falls to 0.933 / 0.967 / 0.800 / 1.000 by the fifth write. The treatment commits per-address proposals computed from zero (`F/experiments/lm_core/nursery_ep_associative_commit_v1/runner.py:349-388`) | no-write | beats no-write only because the addresses are separate stores; no KV null |
| Drive maps (SEPARATION-1) | `F/experiments/ep_kuramoto/drive_maps_verdict_results.json` means: M-1 clamp 0.742 vs golden hash 0.091 (chance 0.125); drive ceiling 0.984 | golden hash | DEMONSTRATED-VS-NULL; the M-1 map's meaning is imported, and the settle loses to the unsettled drive |
| Learned separation | `F/experiments/ep_kuramoto/grown_encoder_results.json`: PARTIAL, unseen×unseen 0.136. `w2_intervention_results.json`: W2-STANDS (recovery 0.053 vs anchor 0.026). LMEV-0025 DG-FAILS; LMEV-0036 packet void (FATAL ×2) | random projection, anchor | loses |
| Archive keys | `F/experiments/ep_kuramoto/flash_routing_results.json`: FLASH-ROUTES-BUT-TRIVIAL, substrate fingerprint 0.088 < chance 0.125, identity key 1.0. LMEV-0053: fold content addressing NULL | exact ID | loses |
| Digital banks (RR03) | `F/experiments/lm_core/substrate_hybrid/realizable_learning_milestone_v1/SYNTHESIS_2026-09-21.md:51-52`: projected 1400/1824 vs KV 1824/1824 | KV | loses (and is not oscillator learning) |
| Compositional binding (LM-HELLO) | `F/STATE.md:296-297` FAIL (full 0.418 ≈ shuffle 0.408); :316 VOID-INFEASIBLE; :454 `N2GATE-FAIL-INFEASIBLE` on BIND3; :492-497 V4-RING-LEARNER-FAIL (EP 0.200 ≈ chance vs BPTT 0.907) | shuffle, frozen, BPTT | loses |
| Replay and consolidation | none. The minimal profile hard-binds replay off (`LM:6057`) | — | NOT-RUN |

BINDING has zero records in `F/program/living_mind/evidence.json`. The one clean positive lives only in `F/experiments/ep_kuramoto/`.

---

## 4. Row table (the same rows as the structured output)

Formal status / empirical status / criticality (1–5).

| item | LM line | formal | empirical | crit | the precise missing piece |
|---|---|---|---|---|---|
| BINDING organ | 765 | CONDITIONAL | RUNS-BUT-LOSES | 4 | G1, G6, G7; stronger nulls |
| RETENTION organ | 927 | CONDITIONAL | RUNS-BUT-LOSES | 5 | G2, G3, G8 |
| SEPARATION organ | 1040 | PROVED-TOY | RUNS-BUT-LOSES | 4 | G4, G1; learned-map theory |
| ARCHIVE organ | 2073 | IDENTITY-ONLY | RUNS-BUT-LOSES | 3 | G5 |
| BINDING-1 | 788 | CONDITIONAL | DEMONSTRATED-VS-NULL (own null only) | 4 | adjudication, stronger nulls, G1 |
| BINDING-2 | 801 | ABSENT | NOT-RUN | 2 | FSS law and run |
| BINDING-3 | 814 | ABSENT | RUNS-BUT-LOSES | 4 | G7, G6 |
| RETENTION-1 | 950 | CONDITIONAL | DEMONSTRATED-VS-NULL (passive, dev tier) | 2 | interacting-XY lower bound, `hshift`, temporal law |
| RETENTION-2 | 964 | CONDITIONAL | RUNS-BUT-LOSES | 5 | G8, temporal credit |
| RETENTION-3 | 978 | PROVED-TOY | RUNS-BUT-LOSES | 5 | G2, G3 |
| SEPARATION-1 | 1062 | CONDITIONAL | DEMONSTRATED-VS-NULL | 3 | G4 |
| SEPARATION-2 | 1075 | IDENTITY-ONLY | RUNS-BUT-LOSES | 5 | learned separation, a fired packet |
| SEPARATION-3 | 1089 | ABSENT | RUNS-BUT-LOSES | 4 | G7 |
| ARCHIVE-1 | 2099 | CONDITIONAL | RUNS-BUT-LOSES | 3 | G5 key retrieval |
| ARCHIVE-2 | 2112 | ABSENT | NOT-RUN | 3 | G5 replay |
| ARCHIVE-3 | 2125 | ABSENT | NOT-RUN | 3 | G5 consolidation |
| IF-EAR-BINDING | 3895 | CONDITIONAL | RUNS-BUT-LOSES | 4 | G6 |
| IF-BODY-BINDING | 3926 | PROVED-GENERAL (inclusion) | NOT-RUN | 4 | gauge quotient, `hne`, mutation test |
| IF-LEARNING-BINDING | 3957 | IDENTITY-ONLY | RUNS-BUT-LOSES | 4 | G2 |
| IF-BODY-RETENTION | 3988 | IDENTITY-ONLY | RUNS-BUT-LOSES | 4 | G8, and which state carries the trace |
| IF-THOUGHT-RETENTION | 4019 | ABSENT | NOT-RUN | 3 | write-event → trace law |
| IF-EAR-SEPARATION | 4050 | CONDITIONAL | RUNS-BUT-LOSES | 4 | G4, G6 |
| IF-BODY-SEPARATION | 4081 | CONDITIONAL | RUNS-BUT-LOSES | 4 | G1, G4 |
| IF-LEARNING-SEPARATION | 4112 | IDENTITY-ONLY | RUNS-BUT-LOSES | 5 | learned separation |
| IF-SEPARATION-WIRE | 4267 | ABSENT | RUNS-BUT-LOSES | 3 | margin object and consumer |
| IF-BINDING-N2 | 4391 | ABSENT | RUNS-BUT-LOSES | 3 | binding-state → steering |
| IF-SEPARATION-N2 | 4515 | ABSENT | NOT-RUN | 3 | — |
| IF-RETENTION-TEMPORAL | 4608 | PROVED-TOY | RUNS-BUT-LOSES | 5 | physical trace → credit |
| IF-EAR-ARCHIVE | 4701 | ABSENT | RUNS-BUT-LOSES | 3 | semantic key |
| IF-SEPARATION-ARCHIVE | 4732 | CONDITIONAL | NOT-RUN | 3 | witness construction |
| IF-TEMPORAL-ARCHIVE | 4763 | ABSENT | NOT-RUN | 2 | consolidation command law |
| IF-LEARNING-ARCHIVE | 4794 | ABSENT | NOT-RUN | 2 | out-of-energy update law |
| IF-AGENCY-ARCHIVE | 4825 | IDENTITY-ONLY | NOT-RUN | 2 | autonomous selection |
| IF-BINDING-HOMEOSTAT | 4887 | ABSENT | NOT-RUN | 2 | — |
| IF-RETENTION-HOMEOSTAT | 4918 | ABSENT | NOT-RUN | 2 | — |
| IF-SEPARATION-HOMEOSTAT | 4949 | ABSENT | NOT-RUN | 2 | — |
| IF-BINDING-THOUGHT | 5011 | ABSENT | NOT-RUN | 3 | — |
| IF-RETENTION-THOUGHT | 5073 | IDENTITY-ONLY | NOT-RUN | 3 | G8 |
| IF-ARCHIVE-THOUGHT | 5166 | ABSENT | NOT-RUN | 2 | G5 |
| IF-ARCHIVE-AGENCY | 5383 | ABSENT | NOT-RUN | 2 | G5 |
| IF-BINDING-LANGUAGE | 5538 | ABSENT | RUNS-BUT-LOSES | 4 | G7 |
| IF-SEPARATION-LANGUAGE | 5569 | ABSENT | RUNS-BUT-LOSES | 4 | G4, learned separation |
| IF-ARCHIVE-EAR | 3833 | ABSENT | NOT-RUN | 2 | G5 replay |

---

## 5. Fair verdict on "we had most of the mechanisms in Lean" for this group

**Credit where it is due.** The kernel really contains:
- a constructed clamped Kuramoto flow with LaSalle convergence to the critical set;
- clean conditional basin, contraction and recall theorems, with honestly named premises;
- a genuine retention–plasticity no-go on the real couplings;
- a well-built multiwell stationarity and curvature-insertion law;
- the full linear-bank retention algebra (protected innovation, ridge contraction, approximate retention);
- a correct digital archive data structure with log-bounded frontier and exact recovery.

It is kernel-clean and unusually candid about scope.

**What it does not contain is the mechanism layer the organs need:**
- a real instance of any basin premise (G1);
- a write-to-basin or interference law for the body's pairwise couplings (G2);
- any continual-retention statement under the running rule (G3);
- quantitative or learned separation (G4);
- semantic retrieval, replay or consolidation (G5);
- soft-ear binding (G6);
- variable binding (G7);
- task-readable retention (G8).

Most of the "memory" Lean lives on carriers the body does not have. On the body itself the strongest facts are obstructions. The experiments agree: every run where memory had to be carried by the shared oscillator substrate lost to KV, backprop, a reservoir, or a weaker medium. The only retention successes (associative commit 1.0; the RR03 projected bank) came from per-address or digital storage.
