# Lean ↔ organism correspondence (2026-10-15)

**Question.** Does the organism code produce what each organism-relevant Lean theorem says?

**Answer.** For 102 of 180 checked statements, yes, numerically and through the organism's own code. 44 hold only
partly, because a Lean hypothesis is not met by the code. 24 have no organism counterpart. 8 cannot be tested
meaningfully. 2 are mismatches: both are real model gaps, and neither is a Lean error.

- **Suite.** `experiments/lm_core/nursery_gate_v0/lean_correspondence/` (51 tests in five groups).
  - Run: `python lean_correspondence/run_all.py` with the project venv.
  - A verdict that changes against `expected_verdicts.json` fails the run. So a code change that breaks a MATCH is
    detected.
- **Audit.** Eight agents built the suite. An independent verifier re-ran every test and reproduced all 180 verdicts,
  and it ran seven mutation probes. Its corrections are applied (section 4).

## 1. Totals

| group | Lean scope | rows | MATCH | PARTIAL | NOT_IMPL. | NOT_TESTABLE | MISMATCH |
|---|---|---:|---:|---:|---:|---:|---:|
| G1 evidence gate | EvidenceGatedRevision, EvidenceGatedScaling, OrganismEvidenceGate | 21 | 13 | 7 | 1 | 0 | 0 |
| G2 statistics | CoherenceGatedPlasticity, ConsistencyThreshold, OrganismStatisticalTests, PrototypeCentroidLaw, SpineFamiliarity | 27 | 18 | 6 | 2 | 0 | 1 |
| G3 memory | addressed banks, protected retention, CyclicLRUThrash, multiwell, nested address count, online/sequential learning | 13 | 5 | 6 | 2 | 0 | 0 |
| G4 body and EP | Spine, SpineDrive, SpineEP, Stuart–Landau (CLR, no-potential, energy rate), Zeeman, back-action, Cancellation, FiniteTempEP, EP bridges | 58 | 40 | 11 | 5 | 2 | 0 |
| G5 successor and credit | successor actuation and trajectories, reward credit, continual-association controls, nursery transactions, growth | 61 | 26 | 14 | 14 | 6 | 1 |
| **total** (as built, before the section 4 relabels) | | **180** | **102** | **44** | **24** | **8** | **2** |

### Per module

| group | module | MATCH | PARTIAL | NOT_IMPL. | NOT_TESTABLE | MISMATCH |
|---|---|---:|---:|---:|---:|---:|
| G1 | `EvidenceGatedRevision` | 6 | 1 | 1 | 0 | 0 |
| G1 | `EvidenceGatedScaling` | 3 | 2 | 0 | 0 | 0 |
| G1 | `OrganismEvidenceGate` | 4 | 4 | 0 | 0 | 0 |
| G2 | `CoherenceGatedPlasticity` | 3 | 0 | 1 | 0 | 0 |
| G2 | `ConsistencyThreshold` | 3 | 1 | 0 | 0 | 0 |
| G2 | `OrganismStatisticalTests` | 5 | 1 | 0 | 0 | 1 |
| G2 | `PrototypeCentroidLaw` | 4 | 4 | 0 | 0 | 0 |
| G2 | `SpineFamiliarity` | 3 | 0 | 1 | 0 | 0 |
| G3 | `AddressedBank` | 0 | 1 | 0 | 0 | 0 |
| G3 | `AddressedBankInterference` | 1 | 0 | 0 | 0 | 0 |
| G3 | `AddressedBankRobustness` | 1 | 0 | 0 | 0 | 0 |
| G3 | `ApproximateProtectedRetention` | 1 | 0 | 0 | 0 | 0 |
| G3 | `CyclicLRUThrash` | 1 | 0 | 0 | 0 | 0 |
| G3 | `MultiwellPhaseMemory` | 0 | 0 | 1 | 0 | 0 |
| G3 | `NestedAddressCount` | 0 | 1 | 0 | 0 | 0 |
| G3 | `NonorthogonalAddressedLearning` | 0 | 1 | 0 | 0 | 0 |
| G3 | `OnlineAddressedLearning` | 0 | 1 | 0 | 0 | 0 |
| G3 | `ProtectedInnovationUpdate` | 0 | 0 | 1 | 0 | 0 |
| G3 | `RegularizedProtectedInnovation` | 0 | 1 | 0 | 0 | 0 |
| G3 | `RetentionPlasticity` | 1 | 0 | 0 | 0 | 0 |
| G3 | `SequentialAddressedLearning` | 0 | 1 | 0 | 0 | 0 |
| G4 | `AmplitudeJointCoherenceAscent` | 3 | 0 | 1 | 0 | 0 |
| G4 | `CLR` | 3 | 0 | 1 | 0 | 0 |
| G4 | `Cancellation` | 3 | 0 | 0 | 0 | 0 |
| G4 | `CenteredEPRefinesTwoSlotProtectedUpdate` | 2 | 0 | 1 | 0 | 0 |
| G4 | `EngineRuntimeBridge` | 2 | 1 | 0 | 0 | 0 |
| G4 | `FiniteTempEP` | 6 | 1 | 0 | 0 | 0 |
| G4 | `LangevinEstimatorRefinement` | 1 | 2 | 0 | 1 | 0 |
| G4 | `NullBroadcast` | 2 | 0 | 0 | 0 | 0 |
| G4 | `ReciprocalBackAction` | 3 | 0 | 0 | 1 | 0 |
| G4 | `Spine` | 2 | 2 | 2 | 0 | 0 |
| G4 | `SpineDrive` | 1 | 1 | 0 | 0 | 0 |
| G4 | `SpineEP` | 1 | 1 | 0 | 0 | 0 |
| G4 | `StuartLandauEnergyRate` | 3 | 0 | 0 | 0 | 0 |
| G4 | `StuartLandauNoPotential` | 3 | 0 | 0 | 0 | 0 |
| G4 | `StuartLandauReciprocalCLR` | 4 | 1 | 0 | 0 | 0 |
| G4 | `Zeeman` | 1 | 2 | 0 | 0 | 0 |
| G5 | `BoundedSuccessorActuation` | 0 | 2 | 2 | 0 | 0 |
| G5 | `ContinualAssociationControls` | 4 | 3 | 1 | 0 | 0 |
| G5 | `CurrentMemorySeparation` | 3 | 0 | 1 | 1 | 0 |
| G5 | `DelayedSuccessorEligibility` | 0 | 1 | 1 | 1 | 0 |
| G5 | `GroundedSymbolContract` | 0 | 1 | 0 | 1 | 0 |
| G5 | `NurseryTransactionLifecycle` | 1 | 1 | 1 | 0 | 0 |
| G5 | `ObservedSuccessorAssociationLearning` | 4 | 1 | 1 | 0 | 0 |
| G5 | `PhysicalNurseryGrowthRefinement` | 2 | 1 | 1 | 1 | 0 |
| G5 | `ReciprocalTwoSlotSuccessorRepresentation` | 3 | 0 | 0 | 1 | 0 |
| G5 | `RewardCreditAlignment` | 2 | 1 | 1 | 0 | 0 |
| G5 | `RewardCreditControls` | 3 | 0 | 1 | 1 | 0 |
| G5 | `RewardGatedSuccessorCredit` | 2 | 1 | 1 | 0 | 1 |
| G5 | `SuccessorTrajectoryPushforward` | 1 | 1 | 1 | 0 | 0 |
| G5 | `ThermalEpochCapitalLegality` | 1 | 1 | 2 | 0 | 0 |

## 2. The two mismatches

1. **`OrganismStatisticalTests` (identity test, G2).**
   - The registered identity test (V012e) defers genuine reopens 2.4–15 % of the time, against its own 1 % design α.
     Young memories are worst (n = 3: 8–15 %), and n = 32 gives 2.4–3.9 %.
   - The Lean bound assumes known μ, σ and independent deviations. The organism estimates μ, σ from n presentations
     by leave-one-out and scores all k failures against one shared centroid. So the Lean guarantee does not transfer.
   - Verdict after relabel: PARTIAL ("DESIGN GAP"). The finding stands, and it drove the v0.14 replacement: a
     two-class permutation test certified by `PermutationTest.lean`. D100 shows the organism's new test MATCHES that
     guarantee.
2. **`RewardGatedSuccessorCredit` (G5).**
   - On failure the organism writes, with max |ΔC| = 0.083: it depresses output bonds by exactly (1 − ρ) and
     refreshes the key bonds. The Lean credit model has no failure branch ("a failed episode writes nothing").
   - This is by design: the mouth readout is global-phase invariant, so an "away" nudge is useless.
   - Suggested Lean: the depression step is a monotone contraction of |K_HL| that preserves the sign pattern.

## 3. Organism gaps the tests surfaced (the code departs from a Lean hypothesis)

- **Other-action evidence** uses the pre-v0.11 prior (f + 1)/(t + 2). It is up to 3× weaker than a failure. Route it
  through `_run_eps`.
- **ε̂ ≥ 1/2 liveness hole.** The Laplace estimate can exceed 1/2. Such a memory never reopens under regular spacing,
  and takes 10²–10⁴ failures under irregular spacing.
- **Per-memory α breaks the family-wise budget.** 16 memories × 1600 windows at α = 0.01 gives about 4.4 false
  reopens per run.
  - `population_gate_le_alpha` prescribes α/(N·T). That doubles revision latency.
- **Liveness needs D = the MAXIMUM interval, but τ is set from the EMA mean.** This is violated in 27–96 % of
  irregular runs (all of which still opened).
- **Failures are bursty, not iid.** A lag-1 correlation of 0.5 raises the false-open rate 5.7×.
- **The EP estimator under-reports the gradient** by about 13 % (one-signed), with B = 4 sampling sd 14–17 %.
- **θ_fam in-sample bias.** 70 % of fresh presentations of a 6-member prototype are called familiar, vs 89 % with
  leave-one-out. θ_merge is about 0.02 low.
- **Credit is written immediately but read only after sleep.**
- **No CAS/stale/owner guard.** This matters only under concurrency.
- **Gram-law near-copy misroute at ρ = 0.8.** key_match is 0.80, above θ_new = 0.5. This is the pattern-separation
  problem the v0.14 leg addresses.

## 4. Verifier corrections applied in the integrated suite

- **Overclaiming labels:**
  - `ApproximateProtectedRetention`: MATCH rests on Cauchy–Schwarz facts that hold for any write → PARTIAL.
  - `EngineRuntimeBridge` row 1, `CenteredEPRefinesTwoSlotProtectedUpdate` row 0, `LangevinEstimatorRefinement`
    row 0: telescoping or triangle-inequality ledgers that cannot fail → NOT_TESTABLE.
  - `OrganismStatisticalTests` row 1: near-vacuous → NOT_TESTABLE.
- **Hygiene:** three `lean_decls` names corrected (`fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad`,
  `mismatch_opens`, `matchedEpisode`).
- **Provenance:** two row notes said the Lean "motivated" the ×16 clamp and the CUSUM gate. Both were found
  empirically (v09 C1–C4; v10 D36–D39), and the Lean explains them after the fact.
- **Weak evidence kept with its label, disclosed here:**
  - `Cancellation` row 2 passes even without Hermitian symmetrization.
  - Several rows are algebraic corollaries.
  - `AddressedBank` is hard-coded never to be MATCH.
  - Loose tolerances: `ProtectedInnovationUpdate` N6; `ObservedSuccessorAssociationLearning`.
  - `RewardCreditControls` row 1 is single-seed.
  - `BoundedSuccessorActuation` passes narrowly (0.333 vs 0.30).

## 5. Teeth (mutation probes by the verifier)

- A factor-2 slip (2·C inside `langevin`) turns Spine rows 0–3 and StuartLandauReciprocalCLR rows 0–2 to MISMATCH.
- A halved clamp turns Zeeman row 0 to MISMATCH.
- Removing the Hermitian projection fails NoPotential row 0 and Cancellation row 1.
- G1 carries built-in negative controls: V010z3 (the pre-fix gate) and τ × 1.2.

## 6. What the suite does NOT show

- **Many G1/G5 rows run the organism's real gate and learner code with the oscillator settle stubbed.** These verify
  the controller arithmetic, not the physics. The G1 Light driver is checked bit-identical to the real episode chain
  over 6000 steps.
- **Physics rows use small chains and toy ensembles, not trained organisms.**
- **The suite is not in CI** (runtime about 1–2 h under load).
- **The suite does not cover the v0.14 dev learners**, except D100 (`v09/probe_d100_permtest_validity.py`).

## 7. Latest run of the integrated suite (2026-10-15 12:23–13:05 PDT; HEAD 20626094; machine load about 160–220)

- **Outcome.** All 51 tests completed and all 180 rows matched `expected_verdicts.json`. Verdict changes 0, missing
  rows 0, new rows 0, crashes 0. `run_all.py` exited 0. Wall time 2535 s; the slowest tests were CyclicLRUThrash,
  RewardCreditControls and FiniteTempEP, at 180–196 s each.

| group | rows | MATCH | PARTIAL | NOT_IMPL. | NOT_TESTABLE | MISMATCH |
|---|---:|---:|---:|---:|---:|---:|
| G1 evidence gate | 21 | 13 | 7 | 1 | 0 | 0 |
| G2 statistics | 27 | 17 | 7 | 2 | 1 | 0 |
| G3 memory | 13 | 4 | 7 | 2 | 0 | 0 |
| G4 body and EP | 58 | 37 | 11 | 5 | 5 | 0 |
| G5 successor and credit | 61 | 26 | 14 | 14 | 6 | 1 |
| **total, after the section 4 relabels** | **180** | **97** | **46** | **24** | **12** | **1** |

- **The relabels move 102 / 44 / 24 / 8 / 2 to 97 / 46 / 24 / 12 / 1.** The one MISMATCH left is
  `RewardGatedSuccessorCredit`'s failure branch. It is by design, and the model gap is named in section 2.
- **The regression contract was itself tested on an isolated copy.**
  - A flipped expected verdict exits 1, with a CHANGED line.
  - A crashing test exits 1, with a CRASHED line.
  - `--update-expected` is refused after a crash.
- **Where provenance is authoritative.** Some test notes still carry Lean→organism provenance claims. Those include
  G1 EvidenceGatedRevision (the V010z4 correction, which the audit supports as E02), G2 ConsistencyThreshold, G3
  RegularizedProtectedInnovation, and several G5 notes. The authoritative attribution is
  `LEAN_TO_ORGANISM_EDGES_2026-10-15.md`. Where a note and that document differ, the document governs.
