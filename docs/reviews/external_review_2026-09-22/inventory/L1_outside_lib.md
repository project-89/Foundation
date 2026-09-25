# L1 — Inventory of Lean outside the built library (experiments/ and docs/)

Repo: `/Users/parzival/workspace/foundation-main` @ `d6ce82b5` (main). Toolchain `leanprover/lean4:v4.31.0-rc1`
(`lean-toolchain` unchanged since `5f21c5c4`, 2026-05-30, so every recorded compile below used the current toolchain).
Scope: every index row with `build_status = outside-lib` (694 files, 239 unique contents, 14,849 regex theorems).
Every file:line cited here was opened and read during this pass. Theorem counts are regex counts from
`lean_index.tsv` unless marked "audit" (audit counts come from the repo's own all-owned-declaration auditors,
which also count generated helpers, so they run higher).

---

## 0. Headline finding

**About 98.8% of the "outside-library" theorem mass consists of superseded authoring snapshots. It is not an independent body of mathematics.**

| Bucket | Unique files | Regex theorems | What it is |
|---|---:|---:|---|
| Authoring snapshots (`docs/EP_RUNTIME_BRIDGE_SH0*/attempt/call-NNN/*.lean`, `experiments/lm_core/formalization/phase51_infinite_volume/invocations/NNN/source/...`, `il01_learning_liveness/attempt/invocations/NNN/...`) | ~200 | **14,664** | Per-compiler-call copies of files kept for custody. Each successive call resaved the whole file, so one proof is counted 20–70 times. |
| Genuinely outside-only mathematics (`experiments/lm_core/substrate_hybrid/**.lean`) | 10 | 185 (≈150 after removing the B16 assembly, which re-includes B14) | RR-01 / RR03-B1…B16 conditional bridges, plus the SH-06 oracle |
| Instruments (`axiom_audit.lean`, `combined_audit.lean`, `expected_contract.lean`, fixture, `Tools/*`, umbrella `Foundation.lean`) | ~25 | ~1 | Audit and contract drivers with no mathematical content |

For every snapshot line, the **definitive version is a file in `Foundation/Rung0_Substrate/`**. I checked this by SHA/`cmp` for each line:
- `docs/EP_RUNTIME_BRIDGE_SH01_2026-09-08/attempt/call-026/owner.lean` is byte-identical to `Foundation/Rung0_Substrate/BoundedLocalAssociationLearning.lean`.
- `docs/EP_RUNTIME_BRIDGE_SH02_2026-09-08/attempt/call-005/owner.lean` is byte-identical to `ObservedSuccessorAssociationLearning.lean`.
- `phase51_infinite_volume/invocations/076/source/.../{CountableMarkedLocalClocks,FiniteRangeLineGraphicalProcess,SquareChainInfiniteVolume,SquareChainLocalLearning}.lean` are byte-identical to the library files.
- Library `SquareChainLearningLiveness.lean` has SHA-256 `234537ab…30d4`. This is exactly the "one-conjunct repair" owner recorded in `il01_proof_script_repair_v1/RESULT.md`. The last IL-01 snapshot (inv. 008) is the pre-repair `251e5199…428e`.
- The SH-03/04, SH-04-completion and SH-05 snapshots share basenames with the library files and are dup-identical to them at the final calls (4–29 identical copies per file).

These definitive files therefore belong to the sibling (library) inventory, but they are the end product of this scope's lines of work. §3–§4 summarise them so the lineage story is complete.

---

## 1. Lines of work and their definitive versions

There are 15 distinct mathematical lines of work, plus instruments.

| # | Line | Outside files (all / unique drafts) | Draft regex thms (superseded) | Definitive version | Status | Def. lines / regex thms | Registry headline nodes |
|---|---|---|---:|---|---|---:|---:|
| 1 | SH-01 bounded local 2-cell association learner | 26 / 24 | 2,224 | `BoundedLocalAssociationLearning.lean` | built | 1,721 / 173 | 1 |
| 2 | SH-02 observed-successor acquisition | 5 / 2 | 71 | `ObservedSuccessorAssociationLearning.lean` | built | 456 / 51 | 1 |
| 3 | SH-03/04 actuation, trajectories, delayed eligibility | 69 / ~45 | 460 | `BoundedSuccessorActuation`, `FiniteSuccessorTrajectories`, `DelayedSuccessorEligibility` | built | 910 / 90 | 5 |
| 4 | SH-04 completion: reward-gated credit | 79 / ~43 | 409 | `RewardGatedSuccessorCredit`, `RewardCreditControls`, `RewardCreditAlignment`, `SuccessorTrajectoryPushforward` | built | 1,064 / 101 | 8 |
| 5 | SH-05 same-learner continual memory | 108 / ~29 | 1,445 | `ContinualAssociationControls`, `ContinualAssociationLineage`, `NoisyOscillatorCueReadout`, `RepeatedAssociationAdmission` | built | 1,803 / 208 | 8 |
| 6 | Phase50 bounded-degree topology | receipts only | 0 | `BoundedDegreeLearningGadgets`, `…Cascade`, `…Process`, `TwoSquareLocalLearning` | built | 1,696 / 133 | 1 (capstone) |
| 7 | Phase51 infinite volume | 363 / 124 | 9,745 | `SquareChainLocalLearning`, `CountableMarkedLocalClocks`, `FiniteRangeLineGraphicalProcess`, `SquareChainInfiniteVolume` | built | 9,471 / 608 (audit: 1,310 owned) | 1 (capstone) |
| 8 | IV-03/04/05 star-chain local-volume compatibility | receipts only | 0 | `SizeParametricStarChainJointAdaptiveProcessLocalFixedBudget{CoreUpdateCompatibility,SharpGood,CountCoreGeneratorCompatibility}` | **lib-unbuilt** | 1,238 / 53 | 0 |
| 9 | IL-01 learning liveness ("infinite learning") | 13 / 10 | 310 | `SquareChainLearningLiveness.lean` | **lib-unbuilt** | 970 / 71 (audit: 144 owned) | 0 |
| 10 | RR-01 reliable readout | 1 | – | `substrate_hybrid/reliable_readout_v1/Reliability.lean` | outside | 160 / 17 | 0 |
| 11 | RR03 B1→B3→B7 bank controller / read margin / protected admission | 3 | – | `BankController.lean`, `ReadMargin.lean`, `ProtectedAdmission.lean` | outside | 602 / 53 | 0 |
| 12 | RR03 B13 projected learner | 1 | – | `ProjectedLearner.lean` | outside | 207 / 24 | 0 |
| 13 | RR03 B14→B16 finite-precision and phase-feedback bridge | 3 (incl. assembly) | – | `FinitePrecisionBridge.lean` + `PhaseFeedbackBridge.lean` | outside | 363 / 35 | 0 |
| 14 | RR03 B15 oscillator phase readout | 1 | – | `PhaseReadoutBridge.lean` | outside | 185 / 18 | 0 |
| 15 | SH-06 translation oracle | 1 | – | `substrate_hybrid/sh06_translation/Oracle.lean` | outside | 192 / 2 | 0 |

**Deduplicated total for the definitive versions:** 1,488 regex theorems in library files (lines 1–9, of which 124 sit in unbuilt files), plus about 149 genuinely outside theorems (lines 10–15). Against the index's 14,849 "outside" theorems, that is **about 1.64k real, of which about 0.15k is outside the library**.

Lineage notes:
- **IL-01 chain.**
  1. `il01_learning_liveness` (builds; the final audit failed on an auditor alias defect; RESULT.md "INCOMPLETE").
  2. `il01_frozen_source_validation_v1` (preflight failure).
  3. `il01_frozen_source_validation_v2`. Build passed; the audit failed on the generated helper `RingActive.eq_1`, which was judged a namespace escape (RESULT.md).
  4. `il01_verifier_repair_v1/v2` (preregistrations).
  5. `il01_proof_script_repair_v1`: a strict local PASS, `IL01_ALL_OWNED_AXIOM_AUDIT_OK theorems=144 forbidden=0 required=6`. A canonical re-run followed (`canonical/output/*.json`, 2026-09-06, both steps exit 0).

  The file is still not imported by `Foundation.lean` and has no registry node.
- **IV-03/04/05.** Developer PASS plus an independent exact-source review PASS (`iv03_core_update/RESULT.md`, `iv04_iv05_bundle/RESULT.md`). The authoring Works were then withdrawn. The code was never adopted into the umbrella, and nothing imports it except its own audits. Phase51 took the square-chain route instead.
- **RR03.** B3's stdin is B1+B3. B7's is B1+B3+B7. B16's assembly is B14+B16 (`rr03_b16_phase_feedback_v1/artifacts/qualification_v1/assembly.lean`, namespaces at :8 and :405).

---

## 2. How this Lean is checked

- **`formal_candidate_checker.py` is not the live checker.** Its docstring (lines 1–8) says it is a "future checker-image entry point … intentionally not executable … until a separately built and reviewed Lean+Mathlib image is registered."
- **Library lines (1–9)** are checked with per-line all-owned auditors, e.g. `docs/EP_RUNTIME_BRIDGE_SH01_2026-09-08/axiom_audit.lean`. Each auditor walks every constant owned by the module and rejects:
  - namespace escapes;
  - any new `axiomInfo`;
  - any transitive axiom outside {`propext`, `Classical.choice`, `Quot.sound`}.

  They run through `check.sh`, `check.py` or `run_focused.py`, with a receipt per call. Recorded passes:
  - SH-01 and SH-02: `docs/…SH02…/RESULT.md` (304 SH-01 + 76 SH-02 declarations, forbidden 0).
  - SH-03/04: 542 declarations (`…SH03_SH04…/RESULT.md`).
  - SH-04 and SH-05 integration: `BUILD.log` ends "Build completed successfully (8719/8723 jobs)".
  - Phase50: audits of 32/93/26/86 theorems, forbidden 0.
  - Phase51: the combined checker PASS at invocation 74, 1,310 owned theorems. The supplementary umbrella build timed out at 8707/8709; the later adoption into the built umbrella superseded it.
  - IV: 29/0/8 and 19/0/7.
  - IL-01: see §1.

  Lines 1–7 are now in the built umbrella, so CI keeps them green. Lines 8–9 are not.
- **substrate_hybrid (lines 10–15)** is checked by a per-block `formal_check.py`. It regex-bans `sorry|admit|native_decide|sorryAx` and `axiom|opaque|unsafe|partial` (e.g. `rr03_b14…/formal_check.py:42`), requires an exact `#print axioms` inventory, and runs `lake env lean --stdin` on the reversible assembly under a cache/RSS/time budget. Adjudication happens in native Works; outcomes are recorded in `program/events/*.json`:

  | Block | Outcome in `program/events` |
  |---|---|
  | RR-01 | COMPLETE: 21 owned axiom results after one 4 GiB memory BLOCK. 8 GiB rerun, event `20260913T194735Z…1ab2a0191a64`. |
  | B1 | FATAL (alloc) then **COMPLETE** V2, 16 results (`20260915T023507Z`) |
  | B3 | FATAL (4 `sorryAx`) then residual **COMPLETE**, 37 results (`20260915T085318Z`) |
  | B7 | **COMPLETE**, 53 (`20260915T192010Z`) |
  | B13 | FATAL (10 `sorryAx`) then corrected **PASS/accepted**, 24 (`20260920T224245Z`) |
  | B14 | FATAL (8 `sorryAx`) then corrected **PASS/accepted**, 23 (`20260921T065629Z`) |
  | B15 | FATAL (2 `sorryAx`) then corrected **PASS**, 18 (`20260922T081602Z`) |
  | B16 | qualification **PASS**, 35 (`20260922T161715Z`) |

  Every block has a successful compile recorded at the current toolchain. **No block has a registry node or CI coverage.**
- **Structural fragility.** RR-01, B1, B3, B7 and SH-06 import `Foundation.Rung0_Substrate.ExecutableAssociationKernel` or `…Controller`. Both are **lib-unbuilt**, so these blocks can only be re-checked from a restored "77-file supplement" cache, never from a normal build.

### Spot-compiles (5 of 6 allowed; each started only after `pgrep` showed no lake process)

| File | Result |
|---|---|
| `substrate_hybrid/rr03_b13_projected_learner_v1/ProjectedLearner.lean` | exit 0, 39 s. 24/24 axiom reports: 18 `[propext, Classical.choice, Quot.sound]`, 3 `[propext, Quot.sound]`, 2 no axioms. One unused-simp-arg warning at :155. |
| `substrate_hybrid/rr03_b15_oscillator_readout_v1/PhaseReadoutBridge.lean` | exit 0, 19 s. 18/18 reports, all on the standard three axioms. 2 linter warnings. |
| `substrate_hybrid/rr03_b16_phase_feedback_v1/artifacts/qualification_v1/assembly.lean` (B14+B16) | exit 0, 17 s. 35/35 reports, all standard. 6 linter warnings. |
| `substrate_hybrid/reliable_readout_v1/Reliability.lean` | **exit 1, 1 s**: `object file …/ExecutableAssociationKernel.olean … does not exist`. This is a dependency-availability failure, not a proof failure; see the fragility note above. |
| `Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean` (IL-01 definitive; lib-unbuilt) | exit 0, 17 s, linter warnings only. Compiled against the local `SquareChainInfiniteVolume.olean`, dated 2026-09-03. |

Logs: `scratchpad/inventory/L1_cc_*.log`.

### Forbidden-construct scan

I scanned all 239 unique outside-lib files after stripping comments and strings.
- `experiments/` and `docs/` contain **0** of `sorry`, `admit`, `axiom`, `opaque`, `native_decide`, `implemented_by`, `extern` and `unsafe`.
- The only hits are in `Tools/GenViews.lean`: `unsafe def` at :41, :45 and :124 for metaprogramming, and `sorryAx` detection at :55. This is registry-gate tooling, which is legitimate.

---

## 3. Content classification and strongest theorems

Legend:
- (a) substantive mathematics about dynamics, stochastic processes, learning rules or topology;
- (b) finite bookkeeping, certificates or controls;
- (c) conditional bridge whose key premises are left undischarged.

### Lines 1–5 (SH line; definitive versions in the library): mostly (a) at finite size, with (b) controls

Model: 2 cells × 3-oscillator motifs with **binary phases {0, π}**. The couplings are integer ticks `k` (`BoundedLocalAssociationLearning.lean:21-28`, `:91`). Learning is a two-phase free/nudged EP contrast estimated by a finite-temperature Gibbs sampler: 16,384 trials × 6 lazy steps, logistic probability approximated by a degree-12 polynomial.

**SH-01**
- `sh01_learning_probability` (`BoundedLocalAssociationLearning.lean:1455`). For every initial state with |k| ≤ 32768, every task and polarity, one local update, with probability ≥ 31/32 over the actual sampler product measure:
  - lowers the selected cell's expected fresh prediction risk by ≥ 1/2048 for both cues;
  - leaves the other cell unchanged;
  - lowers bank risk by ≥ 1/4096.

  There are no success premises.
- `local_energy` (`:73`): the Kuramoto energy of the motif equals −d·sign c·sign s.
- `finite_nudge_alignment` (`:235`) and `ideal_risk_improves` (`:250`): a finite-nudge (±1/4) tanh contrast has the correct sign with margin 1/4, and an EP step of at least 1/256 lowers equilibrium risk by 1/1024.
- `sampler_error` (`:374`): the integer sampler is within 1/32768 of the Gibbs logistic.

**SH-02**
- `sh02_observed_successor_probability` (`ObservedSuccessorAssociationLearning.lean:226`): with probability ≥ 15/16, successor tasks are learned from observed transitions, all four queries improve by ≥ 1/2048, and bank risk is ≤ 1/2 − 1/2048.

**SH-03/04**
- `learned_physical_error_improves` (`BoundedSuccessorActuation.lean:265`): under `SmallErrors`, the physical phase hop inherits the improvement.
- `learned_actual_path_bound` (`FiniteSuccessorTrajectories.lean:258`): an H-step all-correct probability ≥ (1025/2048)^H, compared with (1/2)^H untrained.
- `delayed_improvement_probability` (`DelayedSuccessorEligibility.lean:126`).

**SH-04 completion**
- `literal_physical_reward_improvement` (`RewardCreditControls.lean:186`): with probability ≥ 7/8, reward-only credit reaches risk ≤ 1/2 − 1/8192.
- `treatment_beats_strongest_null` (`:300`).
- `null_broadcast_preserved` (`RewardCreditAlignment.lean:131`), a notable **negative structural result**: reward × eligibility of the XY torque sin(θi − θj) has zero symmetric part. A global scalar cannot give reciprocal coupling credit.

**SH-05**
- `sh05_same_learner_finite_contract` (`ContinualAssociationControls.lean:1026`): one lineage learns A, then B, then revises A, across 14 boundaries. Joint success probability is ≥ 87/256, B is exactly preserved at every later boundary, and every learned relation has risk ≤ 1/2 − 1/2048.
- `collision_cannot_both_learn` (`:702`), a capacity obstruction.
- `lookup_strictly_beats_final_sampled` (`:783`): the program proves that its own digital lookup baseline beats the sampled learner. This is honest.
- `selection_margin` (`NoisyOscillatorCueReadout.lean:49`).

Classification: genuine finite-temperature EP learning theorems with explicit constants (a), wrapped in many (b) controls. The gains are tiny by design (1/2048), and the size is Fin 2.

### Line 6: Phase50 bounded-degree topology (a, finite)

Couplings use the real CLR drift `clrDrift η r c K = η(c·R0(K) − 2K/r)` (`CLR.lean:37`), applied edge by edge (`BoundedDegreeLearningGadgets.lean:165-172`) on a **Z4 phase grid** (`GadgetPhase`, `:40`).

- `cascade_terminal_retention` (`BoundedDegreeLearningGadgetCascade.lean:450`): for any chain geometry with q ≥ 3 masks, the local CLR cascade drives every residual strictly below its initial value and below the hot threshold.
- `twoSquare_phase50_capstone` (`TwoSquareLocalLearning.lean:568`). A conjunction that includes:
  - the mask Gram structure;
  - cascade = schedule;
  - sharp-good closure under positive policy rows;
  - a concrete **non-star** 6-site/7-edge degree-≤3 witness with positive two-step path probability;
  - ablation controls.

### Line 7: Phase51 infinite volume (a; the deepest stochastic-process content in scope)

- `markedClock_localFinite` (`CountableMarkedLocalClocks.lean:253`): an explicitly constructed countable product clock measure (`:58`, `Measure.infinitePi`) is almost surely locally finite.
- `graphicalProcess_local_unique` (`FiniteRangeLineGraphicalProcess.lean:1293`): for **any** radius-one rule on ℕ, with good clocks, the local clock solution is unique. This is a reusable, generic graphical-construction theorem.
- `finiteStoppedLaw_cylinder_convergence` (`SquareChainInfiniteVolume.lean:2472`): finite-volume stopped laws of the unchanged Phase50 learner converge on every measurable cylinder to the infinite-volume law.
- The capstone `squareChain_phase51_capstone` (`:2679`) bundles: measurability and probability law; almost-sure càdlàg local solution; the good front bounded; finitely many writes on bounded horizons; finite-law agreement (`:2413`); and cylinder convergence.

Scope limits: a q = 4 **half-line** square chain, a Z4 phase grid, and a single learning front.

### Line 8: IV-03/04/05 (c)

- `localVolumeCountCoreRawGenerator_compatible` (`…CountCoreGeneratorCompatibility.lean:100`): generator equality across inner and outer volumes, given matched counts, sharp goodness and phase restriction as **premises**.
- `localVolumeSharpGood_unsupportedProposal_counterexample` (`…SharpGood.lean:317`), a real control.

The headers are explicit: "no normalized-kernel, path-law … infinite-volume conclusion" (`…CountCoreGeneratorCompatibility.lean` header).

### Line 9: IL-01 liveness (a, qualitative)

- `every_finite_prefix_reached_ae` (`SquareChainLearningLiveness.lean:938`): for every fixed good initial state, almost surely the infinite-volume process eventually writes **every finite prescribed curriculum prefix**, with a bounded front and finitely many writes per horizon.
- It uses `reached_all_prefixes` (`:908`), whose induction step fires on recurrent forcing events, and `local_forcing_word_progress` (`:893`), an 84-update forcing word.

There is no rate, no expected time, and no retention beyond the prefix definition (`Reached`, `:21`).

### Lines 10–15: substrate_hybrid (mostly c and b; everything outside the library and unregistered)

**RR-01, `Reliability.lean` (c)**
- `positive_read_failure_bound` (`:109`): if the 8192 truth-oriented errors are **assumed** independent and 1/4-sub-Gaussian (`iIndepFun`, `HasSubgaussianMGF` premises), then the mean-threshold misread probability is < 1/80.
- It relies on `finite_one_sided_tail` (`:84`), a real Hoeffding-type bound via Mathlib, and `bounded_centered_subgaussian` (`:79`).
- `eight_step_failure_bound` (`:152`): a union bound.

**B1 `BankController.lean` (b)**
- `run_bounded` (`:89`), `disjoint_active_coordinates` (`:47`) and `one_hot_positive_refinement` (`:56`): locality and boundedness of a bank of SH-01 cells.

**B3 `ReadMargin.lean` (b/c)**
- `run_mean_displacement` (`:161`): the drift of a bank-mean readout over a run is bounded by accumulated cutoff displacement.
- `positive_mean_is_actual_readout` (`:80`) ties the mean to the actual 6-step product-measure readout.
- `run_true_margin_preserved` (`:249`) holds given an error bound as a premise.

**B7 `ProtectedAdmission.lean` (c)**
- `all_protected_preserved` (`:74`): given premises bounding before-error, damage and after-error, guarded admission preserves every protected label.
- `incompatible_guard_labels` (`:87`).

**B13 `ProjectedLearner.lean` (b)**
- Exact rational delta-rule algebra on ℚ^n:
  - `certified_target` (`:36`);
  - `certified_retention` (`:41`);
  - `latest_truth_step` (`:57`): one update with a dual certificate fits the new key and exactly retains all known keys;
  - `two_state_revision` (`:171`).

**B14 `FinitePrecisionBridge.lean` (c)**
- `target_bound` (`:80`) and `protected_bound` (`:91`): error composition for the update under rounding and readout error.
- `thirty_two_with_reader` (`:192`): ≤ 31 accumulated steps plus a reader stay within 1/4.

**B16 `PhaseFeedbackBridge.lean` (c)**
- `phase_target_bound` (`:60`) and `phase_episode_margin` (`:78`): the B14 budget still closes with a 1/64 phase-readout error fed back.

**B15 `PhaseReadoutBridge.lean` (a, small)**
- For a **continuous-phase** readout oscillator:
  - `network_drift_identity` (`:78`): dual-rail sin coupling reduces exactly to dθ/dt = (z/128)cos θ − sin θ;
  - `equilibrium_drift` (`:111`) and `equilibrium_decoder` (`:116`): the equilibrium is θ* = arctan(z/128), and the decoder 128·tan recovers z;
  - `equilibrium_negative_linearization` (`:127`): the linearisation there is strictly negative, i.e. local stability.
- There is no convergence theorem.

**SH-06 `Oracle.lean` (b)**
- A Lean executable translation oracle: `acquisition_refines` (`:21`, `rfl`) and `embed_default_fields` (`:42`). The header (:1) says "Uncompiled translation instrument candidate."

---

## 4. Special focus: the oscillator mind goal

**(i) Local learning rules acting on K during the oscillator's own dynamics**
- **SH-01 to SH-05.** A true local EP rule updates the coupling from two sampled phases (free, then nudged by ±1/4). The finite-nudge sign bound is `finite_nudge_alignment:235` and the probability bound with actual sampling is `sh01…:1455`. The generality is Fin 2 cells, binary phases {0, π}, discrete-time Glauber-type sampling (`lazyStep`, `:429`), and integer K.
- **Phase50/51/IL-01.** The real Bessel-ratio CLR drift acts on K during a continuous-time jump process on a Z4 phase grid over a countable half-line chain. This is the closest thing to "learning during the substrate's own dynamics in infinite volume".
- **Negative result.** `null_broadcast_preserved` (`RewardCreditAlignment.lean:131`) rules out naive three-factor credit on the XY torque.
- **substrate_hybrid.** B13, B14 and B16 learning is **digital**, not on the oscillator. B15 RESULTS.md says so explicitly: "does not establish oscillator-native plasticity".
- **Gap.** Nothing in scope covers continuous-state EP on the torus 𝕋^n with continuous-time Langevin phases, or a finite-nudge bias bound for a continuous flow. The dynamics are either binary/Z4 phases or a digital learner.

**(ii) Stuart–Landau / amplitude dynamics**
- Nothing outside the library. `experiments/lm_core/formalization/STUART_LANDAU_CLR_SEAM_PREREG_V1.md` is a preregistration ("NOT A RESULT"). The corresponding proofs live in the library (`StuartLandauEnergyRate`, `StuartLandauNoPotential`, `StuartLandauReciprocalCLR`); see the sibling report.
- B15 uses a fixed-amplitude phase-only readout.

**(iii) Thermodynamics of learning**
- **None in scope.** A grep for entropy, Landauer, dissipation or free energy over all line 1–9 definitive files and the substrate_hybrid files found only energy and control-cost bookkeeping:
  - `BoundedSuccessorActuation.lean:129` `controlCost` ≤ 361/512;
  - `:154` motif Kuramoto energy, |E| ≤ 1;
  - `SuccessorTrajectoryPushforward.lean:94`, accumulated cost ≤ n·361/512.
- SH-01's sampler targets a Gibbs law (`sampler_error:374`), but no entropy production, fluctuation theorem or information-capture accounting is tied to any learning step here. The library's thermodynamics files (`FiniteOscillatorFluctuationTheorem`, `FiniteNonequilibriumFreeEnergy`, …) are not connected to lines 1–15.

**(iv) Continual learning / retention / "infinite learning"**
- SH-05 `:1026`: finite continual learning A→B→A-revision with exact preservation of B, probability ≥ 87/256.
- B13 `latest_truth_step:57`: exact retention under a dual certificate.
- B7 `all_protected_preserved:74`: retention given error premises.
- IL-01 `:938`: a.s. eventual acquisition of every finite prefix.
- Gap: no rates, no interference bound for unscreened (nonorthogonal) key families, no capacity scaling, and no retention statement for the infinite-volume process beyond `Reached`. The IL02/IL03 scope files in `infinite_learning_successors/` are markdown only.

**(v) Graph growth / bounded degree / infinite volume**
- Phase50: bounded degree ≤ 3 on non-star masks (`TwoSquareLocalLearning.lean:568`).
- Phase51: an infinite half-line square chain with a generic graphical construction (`FiniteRangeLineGraphicalProcess.lean:1293`) and a finite→infinite cylinder limit (`SquareChainInfiniteVolume.lean:2472`).
- Gap: no graph *growth* (the topology is fixed; nothing adds nodes or edges during the dynamics), a 1-D quasi-line only, and a single front.

---

## 5. What the program actually has formally (in this scope)

The outside-library folders are mainly a **custody archive**. Every compiler call during a timed authoring attempt resaved the full source, so a 1,560-line proof appears 74 times. The index's "~14.8k theorems outside the library" is therefore a measure of how much proof-search effort was spent, not a count of undocumented mathematics. The definitive products of that effort were adopted, byte-for-byte, into `Foundation/Rung0_Substrate/`. This work was never lost.

Two of these library-adopted results are real and uncommon:

1. **SH-01 to SH-05.** A fully probabilistic, success-premise-free theorem that a finite-temperature, two-phase EP rule with finite nudge, run through an explicit integer sampler, improves expected fresh prediction. The line extends to successor learning, reward-only credit and a finite continual-memory lineage. It is scrupulously honest. It proves its own lookup baseline wins (`:783`) and proves a naive reward broadcast is null (`:131`).
2. **Phase51 plus IL-01.** A from-scratch construction of an infinite-volume continuous-time interacting particle system with marked Poisson-type clocks, covering uniqueness, càdlàg paths, finite-to-infinite cylinder convergence and almost-sure eventual learning of every finite curriculum prefix. The learning rule is the actual Bessel-ratio CLR.

The registry sees these only through about 25 capstone or headline nodes over roughly 1.5k theorems. **IL-01 and IV-03/04/05 are kernel-checked (IL-01 has a canonical PASS) but are not in the umbrella and have no nodes.**

The **only formal work that is truly outside the library** is the substrate_hybrid RR-01/RR03 chain: about 150 theorems in 8 modules. Every module has a recorded COMPLETE or PASS formal decision at the current toolchain. None has registry or CI coverage, and five depend on unbuilt library modules. The chain is mostly conditional error-budget and certificate algebra. It is useful for engineering a digital learner with an oscillator readout, but it is not oscillator-native learning. Its most "physical" piece is B15's exact reduction of dual-rail sine coupling to a stable arctan equilibrium.

**Main gaps relative to the goal:**
- nothing on continuous-torus EP or finite-nudge bias for continuous flows;
- nothing tying entropy production or negentropy to any learning step;
- no rates for infinite learning;
- no growing graph.
