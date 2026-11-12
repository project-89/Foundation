# Outstanding points in the Foundation Lean system (2026-10-15)

The ranked audit (26 items: 2 critical, 10 major, 11 moderate, 3 minor; snapshot 6c59770d, 637 nodes) follows
unchanged. The preface records what moved on 2026-10-15. The addendum gives each correspondence group's
theorem-level gaps.

**The kernel is clean.**
- A sweep of 793,422 constants found 0 axiom declarations.
- It found 0 Foundation constants depending on anything beyond {propext, Classical.choice, Quot.sound}, across 11,531
  theorem constants.
- Rigor is limited by coverage, linkage and vacuity, not by axioms.

## Status on 2026-10-15 (after this audit)

| # | item | what moved |
|---|---|---|
| 1 | organism dynamics outside every rooted theorem | **Partly addressed.** The four spine extensions landed (commit c743ffa7):<br>• `SpineNoise`: the Langevin noise law for A_φ;<br>• `SpineStuartLandau`: the second amplitude law;<br>• `SpineSU2`: the second primitive;<br>• `SpineGauge`: bond twists as a gauge connection.<br>That is 170 theorems and 74 rooting lemmas; 77 objects were added to the gate's spine-rooted set, and 89 nodes were reflagged.<br>Still owed:<br>• the organism-body legality theorem: the smooth Landau + Hermitian pair + inhibition + triad energy is bounded below, so overdamped Langevin has a Gibbs law and EP is legal;<br>• continuum/Langevin EP for the Stuart–Landau sector;<br>• a settle-to-basin lemma (item 13). |
| 2 | nothing machine-links the running code to the Lean | **Partly addressed.** The correspondence suite (`experiments/lm_core/nursery_gate_v0/lean_correspondence/`; 51 tests, 180 rows) runs the organism's own code against each organism-relevant theorem. It has a verdict-regression runner, so a code change that breaks a MATCH fails the run. It is not yet a CI step (runtime about 1–2 h). |
| 8 | organism statistics gaps | Confirmed by the suite:<br>• the identity test as implemented falsely blocks 2.4–15 % of genuine reopens (design α 1 %);<br>• the per-memory α breaks the family-wise budget (about 4.4 false reopens per run).<br>`PermutationTest.lean` certifies the replacement two-class test, used in v0.14 dev. |
| 17 | rooting gate one-directional / permissive | Confirmed. The gate still caught 2 wrong reflags in the spine integration (`flatHolonomy_append`, `normalizedAlignment_unitVec`; both reverted to unrooted). |
| 19 | the four pending organism experiments have no Lean for their regimes | `PermutationTest` covers the split rule's false-protect rate. `CyclicLRUThrash` covers the eviction gate (now adopted in V014u). The capacity bound is still vacuous at d = 16. |
| 21 | `String.trim` deprecation in `Tools/GenViews.lean` | Open. Confirmed again in the 2026-10-15 build log. |
| 23 | `ci/lean_cache.py verify` exits 42 in fresh worktrees | Open. The negative tests need `FOUNDATION_LEAN_BUILD_MODE=forensic-rebuild` (seen again this session). |

### Short list: what most limits "rock solid"

1. **Coverage of the dynamics actually run.** Write the body-legality theorem first. Every EP/Gibbs claim about the
   organism rests on it, and today the claim lives in a docstring.
2. **Linkage.** Put the correspondence suite (or a fast subset) in CI. Make the 48 organism-bridge/spine nodes citable
   by program claims.
3. **Vacuity.** 15 of the 19 receipt types behind the 21 receipt-premise nodes are never constructed. Construct one
   witness per type, or mark the nodes conditional in every view.
4. **Overclaim of the central law.** `kuramoto_converges_to_PLMs` is an ω-limit inclusion, not point convergence.
   Correct the 8+ places that call it unconditional.
5. **Import accounting.** K_BKT = 2/π and plain-Prop premises are not flagged as imports.
6. **Closure coverage.** 39 % of user-level theorems (2,681) and 27 modules are outside every node closure, so the
   axiom gate never sees them.
7. **Organism statistics.** Theorems for the tests AS IMPLEMENTED:
   - estimated ε;
   - estimated μ, σ;
   - shared centroid;
   - run-wide α with its latency cost;
   - the Rayleigh/modulus tail;
   - a non-vacuous capacity statement at d = 16.

---

# LEAN_OUTSTANDING: major outstanding points of the Foundation Lean system

Snapshot: `/Users/parzival/workspace/foundation-corr` = commit 6c59770d (rooting pass merged, 637 nodes).
Date: 2026-10-15. Reviewer: read-only subagent. Ranked by severity (critical, major, moderate, minor), most severe first.
All paths are relative to the snapshot unless they start with `/` or `review_scratch/`.

## 0. How this was produced (and what was NOT done)

- Read: ROOTING_STATUS, `generated/registry.yaml`, AXIOM_ALLOWLIST, `Foundation.lean`, `Meta.lean`, `FrozenRootFlags.lean`,
  `Tools/GenViews.lean`, `ci/*`, both workflows, the canon (§3, §5, §8), `docs/*LEAN*`, `program/claims`, `program/packets`,
  the 09-22 hostile Lean audit (`docs/reviews/external_review_2026-09-22/foundations/A_lean.md`), and the nursery body sources.
- Ran (read-only) Lean 4.31.0-rc1 against the already-built oleans of `/Users/parzival/workspace/foundation-lean-check`
  (same commit). Probes and raw outputs are in `review_scratch/lean_corr/outstanding/probe/`:
  `axiom_sweep` (axiom basis of every constant, node-closure coverage), `receipt_scan` (who constructs a receipt),
  `root_crosstab` (root flag x "statement reaches the spine"), `print_types`, `closure_check`; plus a compile-only run of
  `Tools/GenViews.lean` and `Tools/OpaqueDefinitionAudit.lean`, and `py_checks.py` (registry, imports, claims, inventory and
  module counts; output in `py_checks.out`).
- Did NOT run: `lake build`, `ci/check.sh`, any foundationctl test (they call git and write files).
- Not diagnosed by execution: why three of the five foundationctl tests fail (see item 11).
- Deviation, disclosed: early on I ran ONE `git log -1 --format=%H` in the snapshot (read-only, printed 6c59770d). No other git
  command was run and nothing was modified. Separately, 17 `.pyc` files appeared under
  `experiments/lm_core/nursery_gate_v0/**/__pycache__` after the review started; they come from a sibling worker importing the
  organism, not from me (git-ignored).

## 1. Bottom line

1. Kernel hygiene is excellent and now verified for the WHOLE environment, not just the 637 node closures: of 793,422 constants
   scanned (Mathlib included), the 11,531 theorem constants and 6,277 definitions in `Foundation.*` have 0 axiom declarations and
   0 constants with an axiom basis outside {propext, Classical.choice, Quot.sound}. No sorry, no native_decide, no partial/unsafe
   defs in `Foundation/`.
2. What limits rigor is not the kernel. It is (a) premises that are never shown satisfiable, (b) a statement-to-claim layer that
   is unenforced (imports flags, kinds, claims, titles), and (c) a few central results stated more strongly than the theorem.
3. What limits coverage is the spine: only 112 of 637 nodes (17.6%) are spine/rooted, 217 (34.1%) are unrooted, and the organism's
   own body (Stuart-Landau units, Langevin noise, Hermitian complex coupling, module inhibition, triadic term) is covered by no
   rooted theorem. 114 unrooted nodes wait on the four spine decisions being built now.
4. What limits the connection to the organism is that nothing machine-links code to Lean: the 48 organism-bridge/spine nodes are
   cited by 0 of 31 program claims and are absent from the Living Mind inventory.
5. What limits the connection to the canon is drift: the canon still calls Conjecture S "never run" (it failed 2026-07-06), lists A_a
   among honest axioms (Lean proves the original law collapses), and calls CLR repulsion PROVEN (Lean says cert-only).

## 2. Ranked list

Effort tags: S = hours, M = days, L = weeks.

### 1. [CRITICAL] The dynamics the organism actually runs are outside every rooted theorem
- Item: Lean's body theorems are noiseless, unit-amplitude, real-phase Kuramoto (only the symmetric part of K enters). The organism body is Stuart-Landau
  units (cubic/quintic Landau terms), Euler-Maruyama Langevin noise at temperature T, Hermitian complex pairwise coupling, quartic
  between-register inhibition and an optional triadic T_ijk term, read out by nonlinear settles. The spine has no law for noise,
  SL amplitude, complex/gauge coupling, non-abelian state, signed (inhibitory) or higher-order coupling. Of the seven law
  definitions in `Spine.lean` only A_H (`energy`), A_phi (`phaseDrift`) and A_K (`clr`) have a downstream consumer:
  `ampDrift`, `originalAmpDrift` (A_a), `withinCapacity` (A_bound) and `canonPhaseFlow` are used by no other file (grep over
  `Foundation/`); Axiom G has no definition.
- Evidence: `experiments/lm_core/nursery_gate_v0/v05/organism.py:1-16,53` (SL units, Hermitian C, H_inh; amp_max is "a numerical
  guard"); `w1/organism_w1.py:1-23,56-82,97-116` (triad, inhibition, noise `scale`, clip); `Foundation/Rung0_Substrate/Spine.lean:39-44`
  (noise/drive/omega omitted, r_i undefined, Axiom G undefined), `:152-195` (A_a, A_bound); `Primitives.lean:31`
  (`Coupling` is NNReal) vs `docs/LEAN_QUEUE_2026-07-08.md` T3 (WTA inhibition = negative couplings); `EngineRuntimeBridge.lean:58`
  (`amp := 1`); registry root counts (spine 16, rooted 96, controller 62, mathematics 207, scaffold 39, unrooted 217);
  `docs/ROOTING_STATUS_2026-10-14.md` worklist (NOISE 49 + NON-ABELIAN 44 + AMPLITUDE 13 + GAUGE 8 = 114 decision-owed;
  A_H/A_phi 6 + A_K 30 + DIRECTED 41 = 77 rootable now).
- Action: (M) land the four extensions in `review_scratch/spine_ext`, then write the rooting lemmas for the 77 "rootable now" nodes
  first; (M) prove the organism-body LEGALITY theorem, the one statement the organism code asserts only in a docstring
  (`organism_w1.py:18-19`, `v05/organism.py:8`): smooth Landau + Hermitian-pair + inhibition + triad energy, bounded below by the confining quintic, so
  overdamped Langevin has a Gibbs stationary law and EP is legal; (S) decide how signed/inhibitory and higher-order couplings enter
  the spine (K >= 0 excludes both); (S) replace the hand list `spineRootedObjects` (`Tools/GenViews.lean:135-153`) by an attribute
  so new spine laws register themselves.

### 2. [CRITICAL] Nothing links the running code to the Lean, and the model gaps are gated by prose only
- Item: Every organism-facing node states its model gap as an `imports` string (MODEL/SCOPE/ASSUMPTION), but no CI step checks that
  the sim satisfies or measures the gap. The 48 organism-bridge/spine nodes are attached to no claim, and the nursery is not an
  object in the program graph at all.
- Evidence: `EngineRuntimeBridge.lean:1-30` ("a CONTRACT, not Rust conformance"); gap strings at `OrganismEvidenceGate.lean:29-36`,
  `EvidenceGatedScaling.lean:40-47`, `ConsistencyThreshold.lean:23-24`, `CoherenceGatedPlasticity.lean:21-26`, `SpineEP.lean:17-21`,
  `PrototypeCentroidLaw.lean:25-34`, `OrganismStatisticalTests.lean:32-38`; claims: 48 nodes in EvidenceGated*, OrganismEvidenceGate,
  OrganismStatisticalTests, PrototypeCentroidLaw, ConsistencyThreshold, CoherenceGatedPlasticity, CyclicLRUThrash, Spine* are cited
  by 0 of 31 `program/claims/*.json`; `program/architecture/living_mind.json` has 0 occurrences of "nursery"; exactly these 48 nodes
  are missing from `generated/living_mind_inventory.json` (`probe/py_checks.out`); `STATE.md:30-33` (2026-07-17 snapshot, re-verify):
  Rust `ep_grounded_lambda2` returns the full active-graph Fiedler value (1) instead of the clamped free-Hessian minimum (0.382
  on a 3-node chain), while `GroundedLaplacian.lean` has the correct quantity.
- Action: (M) add `corresponds : List String` (code symbol, test id) and `gap_id` to `NodeMeta`; make CI fail if a node with a
  MODEL/SCOPE import has no gap test (the G1-G5 correspondence suite is the seed); (M) give each organism mechanism with Lean an
  executable Lean reference model plus golden vectors checked against the Python; (S) add an organism claim (for example
  LM-NURSERY-ASSOC) so the 48 nodes attach to evidence; (S) fix `ep_grounded_lambda2` using the grounded-Laplacian theorem.

### 3. [MAJOR] Conditional theorems whose premises are never shown satisfiable (vacuity risk)
- Item: Of the 19 receipt/certificate structure types behind the 21 `receipt:` nodes, 15 are never constructed anywhere (kernel
  scan), 2 have a genuine construction, 2 are only converted from a sibling receipt. Non-receipt premises are in the same state.
  The tree has only 2 real `example` declarations (`Mouth.lean:111,117`), neither inhabits a receipt.
- Evidence: `probe/receipt_scan.out`. Constructed: `LocalGeneratorConsistencyCertificate`
  (`PeriodicPhaseGridRemainder.lean:453 analyticConsistencyCertificate`), `FiniteThermodynamicLedger`
  (`ContinuumThermodynamicLimitTransfer.lean:198 SparseFiniteGibbsSnapshot.ledger`). Converted only: `GreenLogBandReceipt`
  (`FiniteTorusPowerEnvelope.lean:181`), `WeakProcessLimitCertificate` (`OscillatorPathTightness.lean:251`). Never constructed:
  StagedEstimatorReceipt, ConstantHazardRateReceipt, TightIdentifiedUniqueCertificate, EmittedNativeScoreReceipt,
  EmittedPhysicalScoreReceipt, CompensatedRichnessReceipt, CoherenceIntervalCertificate, LearningEnergyLedger, ValidCalibration,
  DeliveredWriteCalibration, CalibratedScoreChannel, CalibratedScalarMeasurement, PowerLawTemporalReceipt,
  AttentionResidualJacobianReceipt, CenteredEPScalarTelemetry. Other undischarged premises: `StrictMonoGradOn`/`StrongMonoGradOn`
  (used by BindingContraction, BindingRelaxation, BindingSettledState, RestrictedKuramotoFlow, StrongPLMBasin; no concrete
  instance anywhere), `CueEntryReceipt` (`CueWithdrawalRecall.lean:26`), McBryan-Spencer `hshift` (`McBryanSpencer.lean:152`),
  `hceil : z < 6` (`CoherenceSelection.lean:496-501`), `deriv f Kstar != 0` discharged only by a Python cert
  (`VortexMarginality.lean:146 edge_law_pinned`).
- Action: (M) one toy witness per receipt type, registered as a node (non-vacuity), following the pattern of
  `analyticConsistencyCertificate`; (M) one concrete end-to-end instance of the basin chain (2-site Kuramoto: uniform modulus,
  forward invariance, `StrongPLMBasin`, `CueEntryReceipt`); (S) add a gate that every `structure ... Receipt|Certificate|Ledger`
  type has a registered witness or an explicit "no witness yet" waiver.

### 4. [MAJOR] The central law's "convergence" is only an omega-limit inclusion, but is claimed in at least 8 places
- Item: `kuramoto_converges_to_PLMs` proves `forall y in omegaLimit atTop (kuramotoFlow K) {x}, kuramotoGrad K y = 0` on the
  non-compact `EuclideanSpace R (Fin n)`. It proves neither that the omega-limit is nonempty nor point convergence (the phases can
  drift on the R-lift; `docs/LEAN_QUEUE_2026-07-08.md` "What remains" #1 records this obstruction; `BindingSettledState` carries
  `hne` as a hypothesis). The statement is true for this analytic energy (Lojasiewicz) but not proven.
- Evidence: kernel type (`probe/print_types.out`); docstrings "fully kernel-certified with NO hypotheses"
  (`KuramotoFlowGlobal.lean:23,334-337`), "fully kernel-certified" (`Kuramoto.lean:125`, `KuramotoFlow.lean:22`), "UNCONDITIONAL"
  (`KuramotoFlowGlobal.lean:19,334`, `Ascent.lean:22`, `Capital.lean:23`); canon `docs/COHERENCE_FIRST_FOUNDATION.md:206,401` ("converges to PLMs unconditionally");
  claim `LM-BODY-RECIPROCAL` (status `proven`, statement "converge toward phase-locked critical states").
- Action: (S) reword the 8 places and the claim scope now; (M) prove omega-limit nonemptiness on the torus quotient (compactness
  mod 2 pi); (L) point convergence via Lojasiewicz (not in Mathlib) or via a local basin lemma (item 13).

### 5. [MAJOR] The `imports` flags miss the program's own #1 import and every plain-Prop premise
- Item: The flags were derived from premise TYPES named *Receipt/*Certificate/*Ledger plus hand-written MODEL/SCOPE strings.
  They do not record that `K_BKT = 2/pi` enters rung-0 theorems as a literal, nor premises such as `z < 6`, `hshift`, `hflow`-style
  or numeric-cert witnesses. Frozen-module nodes cannot carry imports at all.
- Evidence: 31 of 32 nodes whose title mentions 2/pi, K_BKT or BKT have `imports: []` (e.g. `band_edge_is_KBKT`,
  `R0_two_div_pi_bound`, `inv_R0_pow4_skeleton`, `vortex_marginality`, all `nk_*`); `K_BKT` is a `def` referenced by no other file
  and the value enters as the literal in `VortexMarginality.lean:54 vortexFreeEnergy := (pi*K - 2) * log(R/a)`; 78 of 81 nodes
  whose titles say conditional/premise/frontier/carried have no imports flag; `Foundation/FrozenRootFlags.lean:23` maps node to
  `Root` only, so the 23 nodes of EngineRuntimeBridge/CycleWinding/CycleBarrier/FluidPacket (several explicitly conditional) cannot
  carry imports; the `forallTelescope` premise audit exists only as prose in `docs/ROOTING_STATUS_2026-10-14.md` (no script in the
  repo); the doc says 28 flagged nodes, the registry has 45 (21 receipt, 15 MODEL, 6 SCOPE, 1 RECEIPT, 1 MODEL+SCOPE,
  1 ASSUMPTION).
- Action: (M) commit the premise audit as `Tools/PremiseAudit.lean` and run it in CI: every non-instance Prop hypothesis whose type
  is a Foundation Prop-valued def/structure, or that mentions a constant tagged `@[import_value]` (start with `K_BKT`), needs an
  `imports` entry or an explicit waiver; (S) route the literal 2/pi through `K_BKT` (`def` + rfl lemma) so dependence is visible
  to the gate; (S) extend `frozenRootFlags` to `(Name x Root x List String)`; (S) fix the doc counts.

### 6. [MAJOR] The gate sees 61% of the theorems; 39% (2,681) and 27 whole modules are invisible to registry, claims and status views
- Item: gen_views checks only the closure of registered nodes. 81 of 273 modules have no node. 27 modules (23 of them among the 28
  connected on 2026-10-14) are outside the import closure of every node-bearing module. They compile, but no registry row,
  rung check, root flag, claim or Living Mind row can see them. The nursery-relevant ones are here.
- Evidence: kernel sweep (`probe/axiom_sweep.out`): 6,882 user-level theorems, 4,201 in the closure of some node, 2,681 outside
  (39%); module walk: 27 modules / 647 theorems outside any node closure, e.g. `CueWithdrawalRecall`, `ReciprocalBackAction`,
  `EPAlternation`, `StrongPLMBasin`, `BindingSettledState`, `MultiwellPhaseMemory(+Curvature)`, `EndpointArrowBlind`,
  `EstimatorDescentMargin`, `NestedAddressCount`, `ExecutableAssociationController/Kernel`; the kernel refutation of the canon's
  capital-ascent inference `positive_capital_does_not_force_nonnegative_derivative`
  (`UniversalCoherenceProduction.lean:215`) is unregistered although canon §4 cites it by name; claims cite 51 of 637 nodes;
  16 of 31 claims have zero Lean declarations; `generated/living_mind_status.md:15-16` counts 589 declarations / 622 rows vs
  637 registry nodes; `formal_declaration_map.json` counts 560 / 593 (item 11).
- Action: (M) register the headline theorem(s) of each nodeless module with root/imports flags (about 40-60 nodes); (S) gate
  "every module has a node or a `-- NODELESS: reason` line"; (S) make gen_views run the whole-environment axiom sweep (my probe
  takes about 2 minutes) so a sorry/axiom in an unregistered theorem fails CI; (S) print the dark-theorem count in the gen_views
  summary line.

### 7. [MAJOR] Canon and docs state things the Lean or later verdicts contradict
- Item and evidence:
  - Conjecture S: canon `:270` "OPEN, the keystone" and `:506` "never run", but `docs/Z4_KEYSTONE_VERDICT_2026-07-06.md:3-5`
    records a frozen FAIL: z=4 is not the capital maximizer (capital is monotone in z). Lean has no statement of S; it has the
    conditional selector `coherent_spanning_corridor_forces_z4` (needs `z < 6`) and the counterexample
    `weightedFiveStar_counterexample`.
  - A_a: canon `:405` lists A_a among honest AXIOMS; `Spine.lean:156-174 original_A_a_collapses` proves the original law cannot
    grow the mean amplitude and canon `:87-95` already retires it; the licensed `ampDrift` is undefined without r_i.
  - CLR repulsion: canon `:165` "PROVEN", `Critical.lean:7-8` "provably repels", but `CLR.lean:13-20` says numeric cert, c=1 slice
    only, not a kernel theorem.
  - "AXIOMS" in canon `:405,407` vs the 2026-10-14 decision that spine laws are definitions (no axiom exists in the tree).
  - Rung placement and physics: canon `:340-347` says alpha is read out at Rung 2; Lean has only 118.1 < R0(2/pi)^-4 < 118.6.
  - Navigation docs: `AGENT.md:187,199,301` still say "189 nodes"; `README.md` Layout lists `Rung3_Strong_Frame/`,
    `Rung4_Gravity_DynK/`, `Frontier/` which do not exist; `SCAFFOLD_STATUS.md` last updated 2026-06-20 (22 nodes);
    `docs/OPEN_DERIVATIONS.md` still lists the R0(2/pi) interval as open (it landed: `R0Interval.lean:253`).
- Action: (M) one reconciliation pass, then generate `docs/CANON_LEAN_LEDGER.md` from registry + claims: each canon statement ->
  {Lean node | refuted-by | open | imported}; (S) add a CI check that node counts quoted in AGENT.md, README.md, STATE.md and the
  ROOTING_STATUS doc match `registry.yaml`, or replace the numbers by a pointer to the generated file.

### 8. [MAJOR] Organism statistics: six closable gaps between Lean's model and the sim
- Item: The organism-bridge theorems hold in idealized models. Each gap below has a concrete Lean-able repair.
- Evidence and action, per gap:
  1. epsilon is estimated, not known: `safety_under_overestimate` (`OrganismEvidenceGate.lean:188`) needs eps <= eps_hat, "not
     proven for its Laplace estimate" (`:29-33`). Action (M): prove an upper-confidence estimator (Hoeffding/Clopper-Pearson) is
     an overestimate with probability >= 1-delta and compose with the gate.
  2. Run-wide alpha exists in Lean (`EvidenceGatedScaling.lean:75 population_gate_le_alpha`, k >= log(NT/alpha)/log(1/eps)) but the
     sim does not size k from it. Action (S, sim side): use the theorem.
  3. Similar or structured cues: `overlap_tail` (`:102`) needs independent MEAN-ZERO terms; similar cues (rho = 0.8) and factor
     worlds break both. Action (M): Hoeffding for independent terms with mean m (`P(sum >= d(m+t)) <= exp(-d t^2/2)`) and a
     two-class block-Gram version of `S_law_eq`; this yields d >= 2 log(P/alpha)/(theta - m)^2.
  4. The sim matches on the MODULUS; the Lean bounds the real part and says the modulus tail "is not formalized"
     (`EvidenceGatedScaling.lean:44-47`; `OrganismStatisticalTests.lean:32-38`). Action (S): two-component union bound.
  5. `ConsistencyThreshold` is exact-Z4 only (`:23-24`); `noisy_unanimous_resultant_ge` (`CoherenceGatedPlasticity.lean`) gives a
     lower bound only and `drift_pos_iff` (`:59`) is a one-line rearrangement, so the threshold rho* is not shown to separate
     noisy unanimous from dissenting entries. Action (M): von Mises/sub-Gaussian concentration for noisy votes.
  6. Tau is set from the MEAN interval while `tau_design_rule` (`OrganismEvidenceGate.lean:147`) needs the MAX
     (`:29-36`); L1 thresholds theta_join, P95_OTHER, theta* have no Lean (`PrototypeCentroidLaw.lean:2` names theta_join but proves
     only S(n)). Action (S-M): probabilistic tau rule or change the sim; derive theta_join from `S_law_eq` and the tails.

### 9. [MAJOR] EP/learning bridge: estimator budgets are assumed, not derived
- Item: `StagedEstimatorReceipt.observed_error_le_total` is the triangle inequality over six caller-supplied budgets (burn-in,
  sampling, discretization, nudge, settle, device). `centeredFiniteEP_decomposition` defines the error terms as residuals;
  `centeredSettleError_abs_le` is the triangle inequality. The only EP identity proven is the lambda -> 0 finite-Gibbs derivative
  (`finiteTempEP`, `SpineEP` on one scalar coupling-strength parameter on a finite grid). Claim `LM-EP-LOCAL-LEARNING` is `proven`
  on 1 textbook identity + 4 bookkeeping nodes.
- Evidence: `LangevinEstimatorRefinement.lean:82-125`; `EngineRuntimeBridge.lean:164,183`; `SpineEP.lean:17-21`;
  `program/claims/LM-EP-LOCAL-LEARNING.json`; `docs/reviews/.../A_lean.md` §3.10.
- Action: (S) nudge error: Taylor bound O(lambda^2 sup|u'''|); (M) sampling error: reuse the Hoeffding machinery of
  `OrganismStatisticalTests`; (M) settle error: exponential rate from `StrongPLMBasin` once instantiated (item 3); (L) discretization
  (Euler-Maruyama weak error) and burn-in (spectral gap); (M) EP identity on the continuous torus via `TorusHaarGibbsLimit`.
  Pattern to copy: `analyticConsistencyCertificate`, where a receipt's fields are DERIVED.

### 10. [MAJOR] Canon physics coverage stops at substrate algebra; open mathematics is invisible in the kernel ledger
- Item: Rung 1 has 2 nodes (`K_BKT` def, `pi*K_BKT = 2`); Rung 2 has 26 finite-dimensional facts with physics names; Rungs 3 and 4
  are empty. There are zero Lean occurrences of Maxwell, photon, Koide, Yang-Mills, gravity, 137, K_cross, Schwinger. Axiom G and
  Conjecture S have no Lean statement (mentioned only in comments of `Spine.lean`, `Primitives.lean`). The registry has 636
  `proven`, 1 `assumed`, 0 `frontier`, 0 `empirical`, 0 `numeric` nodes, so nothing in the kernel ledger says what is open.
- Evidence: `generated/registry.yaml` (kinds, rungs 609/2/26/0/0); `Foundation/` dir listing (no Rung3/Rung4/Frontier/Certificates);
  `ARCHITECTURE.md:149-168` promises those directories and `:64-79` the five kinds; `docs/OPEN_DERIVATIONS.md` Kind A list
  (alpha_BKT = 137.032, K_cross ratios, Bessel roots) still cert-only.
- Action: (S) add `frontier` nodes as `def Statement : Prop` with `kind := .frontier`, gated to be a Prop-valued def with no
  proof term; seed with Conjecture S (local form refuted), Axiom G, the canon capital form dC/dt >= 0, K_bulk -> 16/pi^2;
  (M) Kind-A constants as `numeric` nodes with interval proofs (all ingredients exist: `R0_two_div_pi_bound`, `BesselDeriv`
  R0'); (S) the cheapest: N-CLR-REPEL at the c=1, r=6.92 slice, since `R0'(2/pi)` is now bounded.

### 11. [MAJOR] CI is red on five foundationctl tests; two have a diagnosable Lean-adjacent cause
- Item: `ci/check.sh:116` runs `unittest discover -s tests -p 'test_foundationctl*.py'` under `set -euo pipefail` (`:5`). If the five
  failures reproduce on the CI runner, gates after it (n2 regressions `:123`, generated-diff `:126-132`, numeric certs `:142-154`)
  never execute. (The Lean gates `:108,:113` run earlier.) I did not run the tests.
- Evidence: `test_living_mind_formal_declaration_map_is_current` and `test_A30_generated_surfaces_are_byte_current`
  (`tests/test_foundationctl.py:783,10366`) both call `build_formal_declaration_map.py --check`. The committed map says 560
  registered declarations / 593 rows; `generated/living_mind_status.md:15-16` says 589 / 622; the registry has 637; 77 registry
  nodes are absent from the map and 48 from the inventory. Gate 7 (`ci/check.sh:126-132`) diffs registry, program views and the
  inventory but NOT `experiments/lm_core/reconciliation/formal_map/*`. The other three
  (`test_clean_parent_import_records_git_root_path_and_blob`, `test_adversarial_session_lifecycle_freeze_and_import_guards`,
  `test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update`) build temp repos with `git clone --shared`, `git worktree
  add` and `git init`, so they look environment-dependent (inference, not verified).
- Action: (S) run `./foundationctl render` then `build_formal_declaration_map.py --write` and commit; (S) add the formal map to Gate 7;
  (M) reproduce the three git-fixture tests on a CI-like runner and make them hermetic; (S) move cheap structural gates ahead of
  the long test corpora or run them with `|| true` plus a final summary so one red gate does not hide the rest.

### 12. [MAJOR] "If it drifts, it doesn't compile" does not hold for four hand-maintained lists
- Item: Four lists are maintained by hand and nothing fails when they rot: (a) the import list in `Foundation.lean` (28 modules were
  unbuilt until 2026-10-14; 22 of them were already flagged by the 09-22 audit, §0 and §4.5); (b) `spineRootedObjects`
  (`Tools/GenViews.lean:135-153`); (c) the frozen-module table (`FrozenRootFlags.lean:23-51`); (d) `imports` strings.
- Evidence: all 273 modules are reachable from `Foundation` today (my import walk), but `lakefile.toml:18-19` (`[[lean_lib]]`) has
  no `globs`, there is no orphan check in `ci/*` or either workflow, and `ci/*negative_test.sh` cover only the sorry, rung-leak and
  false-rooted cases (no test for the frozen-table gates `GenViews.lean:174-177`).
- Action: (S) `globs = ["Foundation.+"]` in the `lean_lib` plus a script asserting file set == import closure of `Foundation`;
  (S) negative tests for the frozen-table errors and for an unflagged node; (S) generate (b) from an attribute; (S) forensic
  workflow also runs `root_negative_test.sh` (`.github/workflows/foundation-forensic.yml:46-54` has only the axiom and rung
  controls; `foundation-ci.yml:62-63` has the root control).

### 13. [MODERATE] No local basin lemma: nothing says a settle reaches the intended basin or at what rate
- Item: `GroundedLaplacian` gives pointwise positive-definite Hessians at a clamped critical point; `StrongPLMBasin` needs a UNIFORM
  modulus and forward invariance on a set; no theorem bridges them, and `StrongPLMBasin`, `CueWithdrawalRecall`,
  `BindingSettledState` have zero nodes. WTA selection ("the settle lands in the winner basin") is open
  (`docs/LEAN_QUEUE_2026-07-08.md` "What remains" #4). Four nodes still advertise "only hflow frontier" though `hflow` is
  discharged (`restrictedKuramotoFlow_velocity`).
- Evidence: `StrongPLMBasin.lean:1-14,38-60`; `probe/closure_check.out`; titles of `kuramoto_lasalle`,
  `kuramoto_binding_omegaLimit_subset_critical`, `binding_omegaLimit_subset_critical`, `binding_omegaLimit_indep_of_init`.
- Action: (M) local basin lemma: C^2 energy + pointwise PD Hessian at a critical point => a ball with uniform mu and forward
  invariance (descent); then instantiate `StrongPLMBasin` and register `dist_to_center_le_exp`; (S) refresh the four titles.

### 14. [MODERATE] Node kinds are enforced only for `proven`; the taxonomy is mostly dead
- Item: gen_views fails only `proven` nodes (`GenViews.lean:211`). `assumed` is the single `K_BKT` def (no axiom, so the
  "honest axiom on the allowlist" definition at `Meta.lean:23` is not what it is); `empirical`, `numeric`, `frontier` are unused;
  `NodeMeta.cert` and `.script` are never set; a node can dodge the axiom gate by choosing another kind. The `claims` gate
  (`foundationctl:7286-7296`) only checks that each `lean_decls` entry exists and, for `proven` claims, is `proven`. It checks no
  root flag, no imports, no statement match.
- Evidence: `grep` over `Foundation/` for `cert :=`, `script :=`, `kind := .numeric|.empirical|.frontier` (no hits);
  `Critical.lean:20,31-34`; claims `LM-BODY-RECIPROCAL` and `LM-EP-LOCAL-LEARNING` pass the gate on nodes that are conditional or
  bookkeeping; certs `langevin_estimator`, `t5_amplitude_precision`, `z4_capital` are not run by `ci/check.sh`.
- Action: (S) gate every kind (assumed => in allowlist or a `def` marked import; frontier => Prop-valued def with no proof;
  numeric/empirical => cert path exists and is in the CI list); (S) strengthen the proven-claim gate: no `unrooted`/`scaffold` node
  and no node with `imports` unless the claim lists a `premises_discharged` entry.

### 15. [MODERATE] Rung structure is declarative and mis-assigned
- Item: 609 of 637 nodes are rung 0. About 25 two-dimensional BKT results (vortex energy and entropy, marginality, all `nk_*`,
  McBryan-Spencer, QLRO amplitude, the 2D lattice symbol) are rung 0 although the canon puts BKT at Rung 1 and defines Rung 0 as
  dimension-agnostic. The rung gate only checks monotonicity of the declared order, so it cannot catch this.
- Evidence: registry rungs for `Rung0.vortex_*`, `Rung0.nk_*`, `Rung0.mcbryan_spencer_*`, `Rung0.latticeSymbol_*`;
  canon `:326-334` vs `:320-324`; `ARCHITECTURE.md:170-177`.
- Action: (S) add a `dim` tag (any, 2D, 3D) to `NodeMeta`; gate "a node tagged any may not depend on a 2D-only node"; (S) re-rung
  the 2D family to 1 and let `K_BKT` sit beneath it.

### 16. [MODERATE] The spine is incomplete in ways that matter for rooting
- Item: A_a needs the local coherence r_i, which is an undefined input (`Spine.lean:41`); Axiom G is undefined; A_bound is a bare
  predicate; every rooting lemma is at unit amplitude and K >= 0; `SpineEP` covers one scalar coupling-strength parameter along a
  fixed pattern on a finite grid, not per-bond EP.
- Evidence: `Spine.lean:39-44,176-195`; `SpineEP.lean:17-21`; `SpineDrive.lean:17-22` (h >= 0, references held by the controller).
- Action: (M) define r_i from the field (the canon product C = I_phi * rho it would also unlock is retired, 2026-11-11); (S) state A_bound as an invariant a flow
  must satisfy and prove the SL quintic keeps it; (M) per-bond EP on the spine.

### 17. [MODERATE] The rooting gate is one-directional and permissive; the classification is not reproducible
- Item: `reachesSpine` accepts any mention of one of 22 listed constants anywhere in the statement type; the gate guards only the
  spine/rooted direction (`GenViews.lean:156-186`). The other four flags and the imports come from scripts that are not in the
  repo (`rooting_audit2.lean`, `modclass.py`, ...). My crosstab: 0 mathematics and 0 scaffold nodes reach the spine, but 42 unrooted
  and 5 controller nodes do (the doc says 39).
- Evidence: `probe/root_crosstab.out`; `docs/ROOTING_STATUS_2026-10-14.md:161-163,172-176`.
- Action: (S) commit the audit as `Tools/RootingAudit.lean`; (S) CI ratchet: unrooted count may not rise and a node flagged
  mathematics/scaffold that starts reaching the spine must be re-flagged; (M) require a `rooted` node's PROOF to use a named
  rooting lemma, so "rooted" means "about" and not "mentions".

### 18. [MODERATE] Registry titles and substance
- Item: Titles are the machine-readable summary but vary from stale to overclaiming. The 09-22 audit's substance estimate over
  560 nodes was about 125 substantive, 255 routine, 115 conditional, 60 process (not re-derived here).
- Evidence: `band_edge_is_KBKT` holds for any constant, the edge is defined as R0(2/pi) (`BandEdge.lean:52`);
  `nk_jump_value` title says "DERIVED (not assumed)" while its hypotheses are the imported physics and F is built from (pi K - 2)
  (`VortexMarginality.lean:54`); `diamond_equiangular : (3:R) + 3*(-1) = 0` (`Simplex.lean:149`); `R0_eq_exp_neg_massGap` and
  `channelCapacity_eq_entropy_deficit` are definitional; `centeredFiniteEP_decomposition` is `ring` on residuals.
- Action: (S) add `substance : definitional | routine | substantive | conditional | process` to `NodeMeta` and show the split in the
  gen_views summary; (S) retitle the worst offenders to state the formal content.

### 19. [MODERATE] The four pending organism experiments have no Lean for their regimes
- Item: Pattern separation for similar cues, the R3 stress with maintenance off, the composed sequence A -> restart -> B -> restart ->
  retest, and 24-cue capacity. Grep finds no Lean for "pattern separation", "similar", "supersede", "rehearsal".
- Evidence and what Lean already predicts: at W1's d = 16, theta = 1/2 the chance-pair bound is e^-2 ~ 0.135
  (`OrganismStatisticalTests` `example_w1_chance_pair`); over C(24,2) = 276 pairs the union bound is 276 * 0.135 ~ 37 >> 1, so
  `capacity_dimension` gives NO separation guarantee at 24 random cues at d = 16 (it needs d >= 2 ln(276/alpha)/t^2, about 69 for
  alpha = 0.05, t = 0.5). That is an upper bound, not a forecast. For maintenance-off: A_K without drive is K' = -2 eta lambda K,
  an explicit decay time (trivial lemma). For restarts: `NurseryTransactionLifecycle` covers the scaffold bank only.
- Action: (M) item 8.3 (mean-m Hoeffding + block-Gram) for ρ = 0.8; (S) decay-time lemma for the R3 stress threshold; (M) lineage
  theorem for sequential restart on the oscillator register (the scaffold version is `ContinualAssociationLineage`, outside the
  node closure).

### 20. [MODERATE] Non-abelian sector and Mathlib-blocked frontiers
- Item: The concrete Matrix(Frobenius) `InnerProductSpace` instance is missing, so the Lohe flow is closed only on `E` and on
  H ~ R^4. Named frontiers not ported: matrix-manifold gradient flow (#5b), Pontryagin classification (#1b), ContentKFlow,
  BCH remainder, learning-law (B)/(D2). 44 nodes wait on the SU(2) primitive decision.
- Evidence: `BridgeLohe.lean:64-77`; `docs/LEAN_PORT_2026-07-21.md` "Named frontiers deliberately NOT ported";
  `docs/MOTHER_PRIMITIVE_LEAN_2026-07-21.md` Target 5.
- Action: (M) provide the Frobenius instance (local `WithLp 2` wrapper or upstream) and restate bridges 1-3 at Matrix coordinates;
  (S) track the two `Foundation/Upstream` modules as Mathlib PR candidates.

### 21. [MODERATE] Deprecated APIs and toolchain pin
- Item: Compiler-verified: `Tools/GenViews.lean:26` uses `String.trim` (deprecated, replacement returns `String.Slice`, so it is not a
  rename; the gen_views gate stops compiling when it is removed). The last build log shows 7 more deprecations in 5 modules and
  about 270 warnings overall (107 unused simp args, 83 unused section variables). Toolchain and Mathlib are pinned to
  `v4.31.0-rc1`, a release candidate.
- Evidence: `probe/genviews_compile.out`; traces in `foundation-lean-check/.lake/build/lib/lean/Foundation/**.trace`:
  `Kuramoto.lean:43` (`continuous_finset_sum` -> `continuous_finsetSum`, 2x), `ContinualAssociationControls.lean:244` and
  `ContinualAssociationLineage.lean:109` (`mul_le_mul_left'`), `ExecutableAssociationKernel.lean:160,169`
  (`Int.ofNat_eq_coe` -> `Int.ofNat_eq_natCast`), `SquareChainLocalLearning.lean:1275` (`push_neg` -> `push Not`).
  None of these files has a packet hash (only 4 modules are frozen).
- Action: (S) fix the 8 sites (`line.trimAscii.copy` for GenViews); (S) add a CI step that fails when the `lake build` output contains
  "has been deprecated"; (S) re-pin to the stable 4.31 tag when released.

### 22. [MODERATE] Lean outside the gated library
- Item: Seven candidate modules in namespace `Foundation.Rung0.RR03*` live under `experiments/lm_core/substrate_hybrid/rr03_*`
  (ReadMargin, ProtectedAdmission, ProjectedLearner, FinitePrecisionBridge, PhaseReadoutBridge, PhaseFeedbackBridge,
  BankController), plus `reliable_readout_v1/Reliability.lean` (namespace `RR01`), `sh06_translation/Oracle.lean`, the F1 candidate
  `coherence_contrast_kl/CoherenceContrastKL.lean` and pre-integration copies `nursery_gate_v0/v10/EvidenceGated{Revision,Scaling}.lean`.
  None is built by `lake build` or scanned by gen_views. B15 and B16 (oscillator readout, phase feedback) are the pieces that
  would address the "nonlinear readout" gap; recent commit subjects in the primary checkout ("Publish terminal blocked B16 toy
  Decision", "Preserve integrated failed B16 attempt without success promotion") say B16 ended as a failed attempt (not checked in
  the snapshot).
- Evidence: `find` over the snapshot; `diff` of the v10 copies vs `Foundation/` (differ only by the import and node records, 46 and 40
  diff lines); `docs/reviews/external_review_2026-09-22/README.md` ("not imported into Foundation.lean or registered").
- Action: (S) delete or mark the v10 duplicates; (M) a CI job that compiles each candidate against Foundation (the 09-22 audit did
  this for F1) and prints PASS/FAIL without promoting.

### 23. [MODERATE] CI portability and test coverage of the gates
- Item: `ci/lean_cache.py verify` needs `.lake/foundation-cache/<key>.json` and exact package checkouts, which only `acquire`
  (network) writes, so `ci/check.sh` and all three negative tests exit 42 in any fresh worktree (this snapshot has no `.lake`).
  Sibling worktrees currently borrow packages by setting LEAN_PATH by hand. No unit tests exist for GenViews logic beyond the three
  shell negative tests; CI installs elan with `curl | sh` and unpinned actions.
- Evidence: `ci/lean_cache.py:26,198,255-300`; `ci/check.sh:49`; build traces show LEAN_PATH into `foundation-main`.
- Action: (S) `acquire --link-from <worktree>` that symlinks `.lake/packages` and writes the receipt after a no-build preflight;
  (S) pin elan and actions by digest.

### 24. [MINOR] Status and policy files are stale
- Item and evidence: `AXIOM_ALLOWLIST.txt:10-17` lists six "planned" spine axioms under `Foundation.Substrate.*` that never landed
  and now cannot (spine = definitions); line 3 says "protect via CODEOWNERS" but there is no CODEOWNERS file; `lakefile.toml:2`,
  `Foundation.lean:3`, `Foundation/Meta.lean:13` still say "unverified-pending-build"; `docs/ROOTING_STATUS_2026-10-14.md:38`
  (28 vs 45 imports), `:161-163` (39 vs 47 partially rooted by gate semantics); `generated/` lacks the promised
  `dependency_graph.dot`, `rung_index.md`, `paper_map.md` (`ARCHITECTURE.md:161-165`).
- Action: (S) replace the planned-axiom block with "no axioms beyond the blessed three"; make CI fail if any other active line
  appears; (S) add `.github/CODEOWNERS` for the allowlist, `Tools/`, `ci/`; (S) refresh the stale comments and counts.

### 25. [MINOR] No independent kernel replay; warnings never fail the build
- Item: CI relies on `lake build` plus `collectAxioms`. There is no independent re-check (lean4checker-style replay of the oleans);
  `lakefile.toml` sets no warning-as-error option; 13 stray `#check/#print` commands print into every build.
- Evidence: `ci/check.sh:108-113`; `lakefile.toml:6-8` (only `autoImplicit` and `relaxedAutoImplicit` are set).
- Action: (S) add a replay job (weekly forensic is the natural place); (S) after item 21, fail CI on new deprecation warnings (and later on all warnings).

### 26. [MINOR] `Tools/OpaqueDefinitionAudit.lean` is not built or run in CI
- Item: It compiles today (compile-only run, exit 0) but is "intentionally not a Lake/CI target yet" and imports Lean internals
  (`Lean.Linter.EnvLinter.Basic`, `Lean.Meta.Constructions.CtorIdx`), so it will rot silently on a toolchain bump. The `lean_exe
  gen_views` target in `lakefile.toml:21-23` is also never built (CI interprets the file).
- Evidence: `Tools/OpaqueDefinitionAudit.lean:1-18`; `probe/opaque_compile.out`; `ci/check.sh:113`.
- Action: (S) add `lake env lean Tools/OpaqueDefinitionAudit.lean` (compile only) and `lake build gen_views` to the gate list.

## 3. Check of the orchestrator's facts

| Fact | Verdict | Note |
|---|---|---|
| 1a evidence gate iid Bernoulli, known eps | verified | `OrganismEvidenceGate.lean:29-36` |
| 1b no run-wide alpha bound | partly wrong | Lean HAS it (`EvidenceGatedScaling.lean:75`); the gap is that the sim does not size k from it |
| 1c leaky gate constant lambda | superseded | `OrganismEvidenceGate` `vstat_le_run`, `vopens_needs_run` (`:82`) cover variable lambda in [0,1]; residual: tau from mean interval (`:147`) |
| 1d overlap tail independent uniform phases | verified | `overlap_tail` `:102`; modulus not formalized |
| 1e ConsistencyThreshold exact Z4 | verified | `:23-24`; noisy lower bound only in `CoherenceGatedPlasticity` |
| 1f CoherenceGatedPlasticity averaged | verified | content is algebra (`:59`) |
| 1g FiniteTempEP finite-state, lambda -> 0 | verified | `SpineEP.lean:17-21` |
| 1h body theorems frozen-amplitude | verified | item 1; `EngineRuntimeBridge.lean:58` fixes `amp := 1`; the organism's `amp_max` clip is called a numerical guard, the real mismatch is the SL law itself |
| 1i protected innovation linear readouts | verified | `ProtectedInnovationUpdate.lean:1-14` |
| 1j L1 thresholds no Lean | verified, except S(n) | theta_join, P95_OTHER, theta* have no Lean; S(n) now has `PrototypeCentroidLaw.lean:93 S_law_eq` (equicorrelated model) |
| 1k identity test, coherence filter, committed acceptance, prototype table | now covered in the idealized model | `OrganismStatisticalTests`, `PrototypeCentroidLaw` |
| 1l merge, hop, familiar read | familiar read covered; hop and merge not | familiar read: `SpineFamiliarity.familiarity_is_min_energy`; hop: only a scaffold analogue (`BoundedSuccessorActuation.lean:234 physicalHop`, module has 0 nodes); merge: no organism-level Lean |
| 2 five failing foundationctl tests | partly diagnosed | item 11 |
| 3 lean_cache needs a manifest | verified | item 23 |
| 4 spine extensions in parallel | verified | `review_scratch/spine_ext/{noise,amplitude,su2,gauge}` |
| 5 217 unrooted, 39 scaffold, 21 receipt nodes | verified | but see item 3 for which receipts are ever constructed |
| 6 GenViews uses `String.trim` | verified by compiler | `GenViews.lean:26:18` warning, item 21 |

## 4. Counts used

- Registry: 637 nodes = 636 proven + 1 assumed; roots spine 16, rooted 96, controller 62, mathematics 207, scaffold 39, unrooted 217;
  rungs 609 / 2 / 26 / 0 / 0; imports on 45 nodes; no duplicate decl; every `proven` node's decl is a `theorem`.
- Kernel sweep over the environment built at 6c59770d: 793,422 constants; Foundation: 11,531 theorem constants (6,882 user-level),
  6,277 definitions, 0 axiom declarations, 0 constants with a non-blessed axiom basis.
- Modules: 273 under `Foundation/`, all reachable from `Foundation`; 190 node-bearing, 81 nodeless (excl. Meta, FrozenRootFlags), 27
  outside every node closure (647 theorems).
- Claims: 31 (26 frontier, 3 proven, 2 empirical); 51 distinct Lean declarations cited; 16 claims cite none.
- Build log (foundation-lean-check, same commit): about 270 warnings, 7 deprecations, 0 sorry in the tree.

## 5. Probe artifacts

`review_scratch/lean_corr/outstanding/probe/`: `receipt_scan.{lean,out}`, `axiom_sweep.{lean,out}`, `closure_check.{lean,out}`,
`root_crosstab.{lean,out}`, `print_types.{lean,out}`, `py_checks.{py,out}`, `genviews_compile.out`, `opaque_compile.out`,
`leanpath.txt` (the LEAN_PATH used).
Run with `PATH=<toolchain>/bin:$PATH LEAN_PATH=$(cat leanpath.txt) lean --run <file>.lean`; they only read oleans.

---

## Addendum: theorem-level gaps found by the correspondence groups (2026-10-15)

**G1 evidence gate.** 1 generalize vstat / vstat_le_run / vopens_needs_run to per-step increments (lam_i, inc_i): the organism satisfies that exactly and the single-inc form only at the floor; 2 a theorem for the ESTIMATED rate (Laplace with commitment prior, or a Beta upper confidence bound) to replace the safety_under_overestimate hypothesis, plus the early-life and population versions; 3 liveness in terms of the EMA interval (lam_i >= exp(-1/(0.2 C_tau)) = 0.442) and an explicit dead-zone statement for eps_hat >= 1/2; 4 a non-iid (misroute) failure model and the V012e identity test (monotone: it can only defer); 5 average run length / horizon union and the N*T dependence of ALPHA with its latency cost; 6 the modulus (Rayleigh/CLT) overlap tail and a non-vacuous capacity statement at d = 16; 7 other-action evidence stated with the same estimator as a failure; 8 float-tie conventions (>= h - eps); 9 the barrier correspondence stays conditional on an external receipt with no organism realization.

**G2 statistics.** (a) a theorem for the identity test as implemented (estimated mu, sigma; shared centroid; skewed proxy / Bernstein form). (b) the two-group law S(n1)S(n2)/c used by theta_merge is not in PrototypeCentroidLaw, and register keys exceed it by 0.03-0.08. (c) the exact lone-dissenter tolerance d_crit (0.32-0.49 of m; a ~60-63 degree angular reading) and unguaranteed sub-m weighted dissent (312 kept entries); dissent can also hide by abstention. (d) a Rayleigh/modulus chance-pair bound exp(-d theta^2) (the real-part bound is ~10x loose and the organism uses the modulus). (e) acceptance: m = 48 in the A-only phase gives 0.23 not 0.03 (PROT_KEEP underived), exact-binomial/Bernstein sharpening, frozen-seed semantics. (f) constants: f = 2/3 vs the actual 11/16 and modulus mean-field make S(n) underestimate the realized fresh match by 0.02-0.03. (g) localSpawnEnergy has no nursery counterpart (NOT_IMPLEMENTED) and the local CGP integrator dynamics exist only in dev (LocalCGP); registered empirical claims (e.g. G2 rule-only 0.928) were not re-run.

**G3 memory.** OUTSTANDING LEAN POINTS (from these rows). (1) Complex/projective gap: organism carriers are complex Hermitian with phase-invariant |<,>| matching, while the bank/interference/protected family is real-linear (capacity 16 complex vs 32 real); no complexified lemma. (2) Rooting: only 2 of the 33 registered nodes in these modules are rooted (RetentionPlasticity's Kuramoto bridge; 24 scaffold, 5 mathematics, 2 controller) and MultiwellPhaseMemory (9 theorems) and NestedAddressCount (3) register none; the T-bank (H_T linear in T over pair features), pair-moment M(w) and register keys have no Lean instantiation. (3) No Lean for what actually enforces retention (support-disjoint registers + gating, validate-and-rollback acceptance, success-gate idempotence) nor for the EP write: a susceptibility-modulated lock-in rule (overturning a converged association takes 10 writes vs 2 from scratch, first four error ratios ~1.0 vs the delta rule's 0.77; no expansion at 16x the step, so the proven eta fence does not bind). (4) Capacity: only a worst-case crosstalk bound (8x loose) and no random-code/noisy-cue law; resolvable-vs-representable count (4 of 16 factor cues at theta_new), the hybrid pinned-LRU corollary, shuffled-cycle hit rates and noisy-addressing hit theory are missing. (5) Pattern separation: Lean gives only the identical-cue endpoint; the rho-overlap trade-off against own-cue noise (the L1 law) has no Lean.

**G4 body and EP.** state A_phi with the SL (Wirtinger) metric or fence it at unit amplitude; a bounded-below theorem for the full SL + clamp + triad energy (EP's Gibbs premise); a continuum/Langevin EP theorem for the SL sector and a settle-length certificate producer; a theorem for project() (idempotent, = symPart, drift o project = energy gradient); instance of driven_joint_balance for H_inh + H_T + Hermitian C; sextic-Landau SL potential and complex-C potential; a two-parameter (a, kappa) back-action certificate; EngineEnergySnapshot for signed complex couplings and a scheduler contract that covers the slow organ; a link from the empirical committed-memory guard to the protected-retention bounds. HYGIENE: the snapshot was not modified by the suite (sys.dont_write_bytecode is set before any organism import); pre-existing __pycache__ directories dated 09:14 in the snapshot may stem from an early profiling import of mine before that guard (bytecode only, no source touched).

**G5 successor and credit.** failure-depression lemma (monotone contraction of |K_HL|, sign pattern preserved; the one MISMATCH); Hermitian null-broadcast (scalar x anti-Hermitian trace; the organism's imaginary channel carries 33-55% of ||dC||^2); CUSUM statement with leak, non-constant increment and epsilon refresh (k=3 vs opens_iff_run k=2); credit-to-readout latency theorem (familiarity table built at sleep); measured contrast-write error bound to instantiate refinement.writeError (the capstone cannot be instantiated without it); absolute-phase readLabel vs gauge-invariant MOUTH; guarded-hop theorem (familiarity admission, fallback semantics, two-hop composition is measured not derived); the zero-mean shuffled-write exception on 4 action-invariant sites; capital legality is checked by an accuracy proxy that accepts ties, not the capital observable; CAS/ownership/stale-commit absent (hostile controls: a stale dense organ is reassigned unrefused and a nested episode completes; matters only under concurrency); merge-at-commit retirement and LRU register-recycle thrash have no Lean statement; cross-cutting: Lean couplings are real symmetric, the organism's are complex Hermitian.

