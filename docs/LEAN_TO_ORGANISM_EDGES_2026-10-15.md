# Lean → organism edges (2026-10-15)

This is the audit of every place a Lean derivation touched the nursery organism. For each edge it asks whether the
change was VERIFIED by organism results. The full audit (29 edges, recomputed from raw artifacts) follows the preface
unchanged.
- An independent verifier cross-checked its provenance claims against the organism code and the DESIGN records (the
  correspondence suite, `docs/LEAN_ORGANISM_CORRESPONDENCE_2026-10-15.md`).
- The v0.14 dev edges were added afterwards (§P3).

## P1. Where the Lean actually improved the organism

These edges are where the Lean gains legitimacy from verified organism results. They are ranked by strength of evidence.

**Verified by registered results or a clean one-factor ablation:**

| edge | Lean | organism change | evidence | direction |
|---|---|---|---|---|
| E01 | `EvidenceGatedRevision` (`one_mismatch_window`, `opens_iff_run`) | α-budget reset-CUSUM evidence gate replaces the canon one-mismatch gate | G2 +0.119 / retention +0.175 (v0.10), +0.171 (v0.12); the α = 1 ablation loses retention in 17/20 paired seed differences across 4 registered runs | co-derived: the CUSUM came from Wald's SPRT in dev D39, and the Lean supplies the α-budget semantics and predicts the old gate's failure |
| E17 | `RetentionPlasticity` (`retention_forces_zero_plasticity`, `segregated_escape`) | segregated registers instead of a shared carrier | A-after-B 0.858 vs 0.251; shared designs R4 0/30, 0/5 | Lean → organism |
| E22 | `Cancellation`, `NonreciprocalFlow` | Hermitian bond phase offset instead of real symmetric K | registered v0.3 R2 5/5 vs 2/5, 0/5, 3/5 | Lean → organism |
| E29 | `BoundedSuccessorActuation.safeHop` | guarded re-addressing hop (R6) | chain 0.258 → 1.000 on 4/4 dev seeds; HOP_CAUSES_R6 5/5 in three registered runs | pedigree nominal (the admission criterion is the organism's own) |

**Code corrections made by reading a theorem against the code** (supported; not isolated in a registered contrast):
- **E02.** `EvidenceGatedRevision`'s constant-increment hypothesis exposed two departures in V010z3. Fixed in V010z4 (ε
  frozen per run; another action's reward counts as evidence).
  - A memory whose rule changes right after commit now reopens at exactly the Lean k = 7. Before the fix it never
    reopened within 40 failures.
  - Dev seed 110: R5 new rule 0.0 → 0.958.
- **E03.** `EvidenceGatedScaling` liveness gives C_τ = 6.13 (V011a).
  - The correspondence suite shows it is tight: a 10 % stronger leak freezes the ε̂ = 0.49 memory forever.

**A zero-parameter derivation that matched the tuned optimum:**
- **E06.** `ConsistencyThreshold` ρ*(N_eff) replaces the hand-set κ_T.
  - Registered v0.9.2 twin-rule 0.9389 = twin-l1 0.9389, per seed within 0.007.
  - The hand-set family is knife-edge: λ = 2 gives 0.625, λ = 5 gives 0.292.

**Lean predictions confirmed by independent organism data** (legitimacy for the Lean, not code changes):
- **`one_mismatch_window`.** The k = 1 gate breaks the α budget.
- **ReciprocalBackAction (C).** The back-action edge scales exactly with clamp stiffness (0.25 / 1 / 4 at ×1 / ×4 / ×16).
- **`retention_forces_zero_plasticity`.** Shared-carrier organs fail R4.

## P2. Honesty notes (independent verifier, 2026-10-15)

- **Direction.** Most nursery-named Lean modules are post-hoc formalizations whose headers say "Empirical source:
  nursery vX dev": ConsistencyThreshold, CoherenceGatedPlasticity, EvidenceGatedRevision, CyclicLRUThrash,
  ReciprocalBackAction. OrganismEvidenceGate, OrganismStatisticalTests and PrototypeCentroidLaw are bridges written on
  2026-10-14, after v0.13 was registered. They add legitimacy to the organism's derivations (the mathematics is right);
  they did not change organism code.
- **Two correspondence-test notes over-credited direction**, and both are corrected in the integrated suite:
  - the ×16 clamp was found empirically (v09 DESIGN C1–C4), and ReciprocalBackAction explains it after the fact;
  - the CUSUM gate was derived empirically (v10 DESIGN D36–D39), and `one_mismatch_window` explains the old gate's
    failure after the fact.
- **Honest negatives** (Lean-derived and worse when tested):
  - orthogonalized keys (E13);
  - the quantitative clamp rules (E21);
  - the noise-corrected consistency threshold (E08);
  - fixed-θ_join familiarity (E10).
- **Non-effects:** committed-memory acceptance (E12), coherent familiarity (E11), more registers (E16), Zeeman vs the
  ω-tilt (E19).
- **The LRU eviction guard (E15)** was recorded as a non-effect because it was never adopted. §P3 updates it.

## P3. New edges from the v0.14 dev leg (2026-10-15; dev seeds 101–104, NOT registered)

| edge | Lean | organism change | dev evidence | status |
|---|---|---|---|---|
| E30 | `PermutationTest.perm_pvalue_le_alpha` (new: P(p ≤ α) ≤ α under exchangeability); the G2 correspondence MISMATCH for `OrganismStatisticalTests` | the registered one-sided identity test (whose Lean guarantee does not transfer: it falsely blocks 2.4–15 % of genuine reopens against its own 1 % design α, and it can never conclude "different") is replaced by a two-class permutation test that SPLITS on p ≤ α (V014a+), revision only at k ≥ 6 (V014c), contested authority (V014g) | similar cues (ρ = 0.8 nominal), A kept after S: V013d mean 0.01 (17 supersedes over 4 seeds) → V014g mean 0.72 (2 supersedes); R5 (genuine revision) unchanged against V013d's D81 reference | co-derived (the organism's D85 power study came first); the Lean certifies the false-protect rate, and the organism's own test MATCHES it on W1 presentations (D100: P(p ≤ α) ≤ α in all 15 cells, worst +1.33 SE; a broken-tie control exceeds α). Registration pending |
| E31 | `CyclicLRUThrash` (`lru_zero_hits`, `admit_hit_iff`: LRU over a cyclic working set larger than the bank has zero hits; admission is optimal) | a WORKING eviction gate (V014u): refuse to evict a still-learning register unless it is stale; release consolidated registers first | one-factor ablation V014u vs V014t (identical except the gate, which was inert in V014t): A24 0.743 vs 0.632 (dev seeds 101/103/104 +0.09/+0.18/+0.21, 102 −0.03) | Lean → organism (E15's unadopted lever, adopted). Registration pending; a refused-presentation starvation channel (D97) must be closed first |

The v0.14 design record (`experiments/lm_core/nursery_gate_v0/v14/DESIGN.md`) holds the tables.

---

# Lean to organism edges: which Lean derivations changed the nursery organism, and was each change verified?

Snapshot audited (read-only): a worktree of this repository at 6c59770d. Prepared 2026-10-15.
Path shorthand used below:
- `NG` = `experiments/lm_core/nursery_gate_v0`; `V09` = `NG/v09` (dev learners, DERIVATION_MAP, dev logs, registered artifacts)
- `RC` = `experiments/lm_core/reconciliation/v2_receipts`
- `L` = `Foundation/Rung0_Substrate`
- Registered numbers were recomputed from `V09/artifacts/*_registered/analysis.json` and `V09/artifacts/dev/*.log`, not copied from prose.

## 0. Custody and method notes

- Sources read in full or in the relevant parts: DERIVATION_MAP; v08, v09, v10, v11, v12, v13, two_system, w1 dev records; every PREREG_V0*;
  the Decisions V03, V05CK, W1, V07, V08, V09, V091, V092, V010, V011, V012 and their Reviews where needed; the Lean docstrings and
  declaration lines of every module named below; `docs/ROOTING_STATUS_2026-10-14.md`; the July 2026 ear/channel verdict logs.
- **The v0.13 Decision (1d8dcc19) and Review (ad8075a4) are NOT in the snapshot** (6c59770d predates their integration). They were read
  from `/Users/parzival/workspace/review_scratch/v013_decision/V013_DECISION.md` and `/Users/parzival/workspace/review_scratch/v013/V013_REVIEW.md`
  (read-only). v0.13 registered data are therefore cited to those files, not to `RC`.
- Recomputed from raw artifacts: D53 paired differences; v0.10 registered candidate-minus-one-mismatch per seed; seed 110 before and after V010z4
  (D50 vs D51 logs); v0.9.2 twin-rule versus twin-l1 per seed; V012c versus V012e blocked revisions (D67 vs D71 summaries); HOP_CAUSES_R6 per seed
  (v0.11, v0.12); W1 organ versus no-organ per seed; the k, d and tau constants quoted in section 5.
- One stray temporary file (`/tmp/lean_org_files.txt`) was created at the start of the audit, outside the permitted directory, and removed at once.
  Nothing else was written outside `.../lean_corr/edges/`. No git commands were run.

## 1. Headlines

1. **29 edges audited: 4 VERIFIED_IMPROVEMENT, 9 SUPPORTED, 9 NO_MEASURED_EFFECT, 4 NEGATIVE, 3 UNTESTED.**
2. **The four verified improvements** are E01 (α-budget evidence gate beats the canon one-mismatch gate), E17 (segregated registers beat a shared
   carrier on retention), E22 (Hermitian bond phase offset beats real symmetric K), and E29 (guarded re-addressing hop; Lean pedigree is nominal).
3. **Direction matters for legitimacy.** Most nursery-named Lean modules are POST-HOC formalizations of dev findings. Their headers say "Empirical
   source: nursery vX dev" (ConsistencyThreshold, CoherenceGatedPlasticity, EvidenceGatedRevision, CyclicLRUThrash, ReciprocalBackAction), and
   OrganismEvidenceGate, OrganismStatisticalTests and PrototypeCentroidLaw are 2026-10-14 bridges written after v0.13 was registered. These add
   legitimacy to the organism's derivations (the mathematics is right); they did not improve organism code. The genuine Lean-to-organism flows are:
   RetentionPlasticity and NonorthogonalAddressedLearning (v0.4 segregation), NullBroadcast (W1 learner constraint), Cancellation, NonreciprocalFlow
   and FiniteTempEP (Hermitian bonds, v0.3), GaugeRooting (triadic organ, v0.6), ContinualAssociationControls (gates, v0.5 to v0.8), and two
   code corrections made by reading a theorem against the code: E02 (EvidenceGatedRevision to V010z4, D50b/c to D51) and E03 (EvidenceGatedScaling
   liveness to C_tau = 6.13 in V011a).
4. **Lean predictions that were confirmed by independent organism data** (the cleanest legitimacy results):
   - `one_mismatch_window`: the k=1 canon gate breaks the α budget. The α=1 ablation then loses retention in 17 of 20 paired seed differences across
     four registered runs (one-sided sign test p about 0.001; descriptive, since the organism changed between runs).
   - `retention_forces_zero_plasticity`: shared-carrier organs fail R4 (0/30 native rows in v0.3; 0/5 in W1; A-after-B 0.251 in v0.8 vs 0.858 for
     the segregated two-system), and T-depression on a shared carrier collapses G1 from 0.85 to 0.03 to 0.30 (W1 dev).
   - ReciprocalBackAction (C): the back-action edge scales with clamp stiffness exactly (0.25, 1, 4 at x1, x4, x16).
   - ConsistencyThreshold: the zero-parameter ρ*(N_eff) rule reproduces the tuned optimum: registered v0.9.2 twin-rule 0.9389 equals twin-l1 0.9389,
     per seed within 0.007; the hand-set family is knife-edge (λ=2 gives 0.625, λ=5 gives 0.292, λ=3 gives 0.938).
5. **Lean-derived items that failed when tested** (honest negatives): orthogonalized keys (E13), the quantitative clamp rules (E21), the
   noise-corrected consistency threshold (E08), fixed-θ_join familiarity (E10). Plus several non-effects: committed-memory acceptance and coherent
   familiarity (both registered tokens FAILED), the LRU eviction guard, more registers, Zeeman versus the ω-tilt, the finite-nudge EP bias.
6. **Lean-predicted improvements not applied** (section 5): population-scaled k, max-interval τ, √(2 log(1/α)) in place of z_α, a confidence-bound ε̂,
   a Hoeffding margin on sleep acceptance, d about 88 sites for 24 cues, the admission-policy bound for A24. The population bound would have
   predicted both registered false reopens (v0.10 seed 54, v0.11 seed 61), but raising k collides with the 10-episode revision budget (D58).
7. **Corrections to the candidate list** are in section 6. Biggest: CyclicLRUThrash contains no replay-budget theorem and its eviction guard was never
   adopted; the v0.10 "protected-innovation write" was planned but never built; EngineRuntimeBridge's factor of two changed no nursery code; the
   NullBroadcast "exact bug" claim in PRIOR_ART_W1_POSTREG is imprecise.

## 2. Legend

Verdicts (as specified): VERIFIED_IMPROVEMENT = a registered result or a clean one-factor dev ablation shows the Lean-derived version beats the
alternative. SUPPORTED = evidence positive but bundled or not isolated. NO_MEASURED_EFFECT. NEGATIVE = made things worse. UNTESTED.

Attribution tags (added so the table cannot over-credit the Lean):
- **L>O**: the Lean statement chose or corrected the organism design before the evidence.
- **M+L**: derived on paper or numerically in the dev log and proven in Lean before registration; the Lean certifies, it did not drive.
- **O>L**: post-hoc Lean formalization of existing organism behaviour (no code change).
- **PATTERN**: the Lean is cited as precedent or inspiration; no theorem covers the organism object.

## 3. Summary table

| ID | Lean (module: decls) | Organism change | Attr. | Verdict | Headline evidence |
|---|---|---|---|---|---|
| E01 | EvidenceGatedRevision: gate_window_le_alpha, one_mismatch_window, opens_iff_run, liveness | α=0.01 reset-CUSUM reopen gate replacing the canon one-mismatch gate (V010s, D39; kept to v0.13) | M+L | VERIFIED_IMPROVEMENT | Registered vs α=1: v0.10 G2 +0.119, retention +0.175 (credited); v0.12 +0.171 (credited); v0.11 +0.054 and v0.13 +0.076 met but not credited. 17/20 seed diffs positive. Dev D53: reopens 0 vs 6 to 20 per stable run; A kept 0.944 vs 0.777 |
| E02 | EvidenceGatedRevision (constant increment) | V010z4: freeze ε per failure run; other-action reward adds the increment (D50b/c to D51) | L>O | SUPPORTED | Seed 110 R5 new-rule 0.0 to 0.958, the only seed that changed class; R4/R5/retention 16/16. Fix was motivated by seed 110; alpha=1 also passes R5 at registration |
| E03 | EvidenceGatedScaling: leaky_eventually_opens, leaky_never_opens; OrganismEvidenceGate: floor_forces_kmin | V011a: leaky CUSUM τ = 6.13·iv, ε floor α^½ (k≥2), own-stimulus evidence | L>O (C_tau), O>L (floor) | SUPPORTED | Dev bundle: robust R4 5/5 vs 4/5 on spent seeds (seed 54 0.784 to 0.974); registered v0.11 gate token +0.054, CI spans 0; leak and k≥2 not credited; seed 61 false reopen recurred |
| E04 | EvidenceGatedRevision: unanimous_pass, unreliable_pass_le | Reliable rewrite: write until all B=4 settles decode the new action (V010v D42; integrated read V010y D45) | O>L | SUPPORTED | R5 core 5/8 to 6/8 (D42), 8/8 (D45); no registered ablation |
| E05 | PrototypeCentroidLaw: in_sample_bias_pos; OrganismStatisticalTests: identity_test_false_block_le | V012e leave-one-out own statistics in the identity test (D72/D73) | O>L | SUPPORTED | Dev R5 per-cue 18/21 (V012c in-sample) to 20/21 (V012e); genuine revisions 107, 113 unblocked. Registered IDENTITY token +0.088 met, not credited (seed 73 only) |
| E06 | ConsistencyThreshold: z4_resultant_le, split_le_of_dissent, dissent_bound_lt_full, count_bound | ρ*(N_eff) consistency threshold replacing hand-set κ_T shrinkage (v0.9.1, D1/D15c) | M+L | SUPPORTED | Derived = tuned optimum: dev 0.932 vs 0.938; registered twin-rule 0.9389 = twin-l1 0.9389. Rule organ +0.20 G2 (4/5, v0.9.1), +0.41 (5/5, v0.9.2); v0.9.1 vs v0.9 +0.249 (4/5). Threshold-vs-handset not isolated at registration |
| E07 | CoherenceGatedPlasticity: locked_projection, drift_pos_iff, noisy_unanimous_resultant_ge | v0.9.2 local plasticity on body-measured drives (cgp_organ) | M+L | NO_MEASURED_EFFECT | Equivalence verified (body 0.928 vs literal 0.927; 0.865 vs digital 0.873) but no gain; Decision 3673ac70: step is a digital closed form, physical measurement not shown necessary; v0.9.2 below v0.9.1 on 4/5 seeds |
| E08 | ConsistencyThreshold and CoherenceGatedPlasticity noisy-vote extension (drift sign has ρ·C_max) | Post-hoc noise-corrected threshold ρ*·C_max (dev only) | M | NEGATIVE | D18: G2 0.762 (min 0.250) vs exact ρ* 0.865; candidate withdrawn |
| E09 | Bessel / ChannelCapacity R0 (canon), via the L1 law; PrototypeCentroidLaw S_law_eq (post-hoc) | θ*, θ_join(n), θ_merge, P95_OTHER thresholds; identity-level retire/merge (V010g/h, V011b) | M (+O>L) | SUPPORTED | Law matches A6/A2 within 0.01 to 0.06. θ* plateau (G2 0.929 to 0.932 for θ in [0.15, 0.42], 0.858 at 0.50 ≈ S(1)). V011a to V011b (identity-level retire): per-cue R5 1/5 to 3/5 spent; 12/16 to 13/16 dev. Registered v0.11: merge −0.044 retention |
| E10 | PrototypeCentroidLaw: S_law_eq, fresh_match_sq | V013b: per-prototype familiarity at fixed θ_join(n_b) | M (+O>L) | NEGATIVE | D75: G2 0.667 min / 0.763 mean vs V012e 0.876 (ROBUST_G2 would fail); rejected |
| E11 | PrototypeCentroidLaw (θ_join(n)); OrganismStatisticalTests: chance_pair_coheres_le | V013d: coherent-prototype filter with θ_join(n) criterion; data-driven θ_fam kept | M (+O>L) | NO_MEASURED_EFFECT | Registered COHERENT_FAMILIARITY +0.013, 4/5: FAILED; V013a passes R3 15/15; θ_fam .6275 vs .6273. Dev: G2 = V012e |
| E12 | RegularizedProtectedInnovation (cited as canon rationale) | V013a: committed-memory sleep acceptance (an acceptance test, not the Lean projection) | PATTERN | NO_MEASURED_EFFECT | Dev: failing draws 2/36 to 1/36 (V013a) to 0/36 (V013b), seed 73 sleeps all rejected. Registered COMMITTED_ACCEPTANCE +0.062, 3/5 (seeds 84, 85 exactly 0): FAILED; R3 15/15 not attributable |
| E13 | ProtectedInnovationUpdate (protectedInnovation) | v0.8 A1 probe: orthogonalized register keys (PRIOR_ART primary addressing candidate) | L>O | NEGATIVE | Self-match 0.73 to 0.58 (12 cues), 0.34 (24); wrong best-match 18%/57% vs 0.15%/0.31% plain. Rejected on the substrate |
| E14 | ThermalEpochCapitalLegality: ColdReconsolidationReceipt (shape only) | Cold commit: accept a sleep iff archive accuracy does not fall (v0.7 on) | PATTERN | NO_MEASURED_EFFECT | D9: accept-every-sleep A24 0.388 vs 0.407 (non-binding); C4: costs 0.02 to 0.04 G2; D15c removed it for the rule organ; v0.12 R3 failure came through it (seed 73 0.836) |
| E15 | CyclicLRUThrash: lru_every_access_misses, hits_per_window_le, admit_hits_per_window | Eviction guard staleonly (D6/D7) | O>L | NO_MEASURED_EFFECT | Recycles 1000 to 200 (5x, as predicted) but A24 0.407 to 0.422; +0.05 with cluster replay (3/4). Never in a registered candidate |
| E16 | AddressedBank: orthonormal_address_capacity_le_finrank; AddressedBankInterference | 16 registers; recruitment and structural growth probes (D2/D5) | PATTERN | NO_MEASURED_EFFECT | 32 registers worse than 16 (A12 0.707 to 0.469, A24 0.407 to 0.263); growth A24 0.252. Rank ceiling not the binding constraint (addressing noise is) |
| E17 | RetentionPlasticity: retention_forces_zero_plasticity, segregated_escape; NonorthogonalAddressedLearning; ContinualAssociationControls: B_preserves_A_fresh_law | v0.4 to v0.8: segregated registers plus slow organ (two-system), read and write gating | L>O | VERIFIED_IMPROVEMENT | Registered v0.8 (seeds 11-15): A-after-B 0.858 two-system vs 0.251 shared-carrier v06-organ; W1 v06-organ R4 0/5; v0.3 R4 0/30; v0.5 shared-read gain −0.028. Caveat: Lean covers write-sharing only; v0.4 write-only gating failed in dev |
| E18 | ContinualAssociationControls: collision_cannot_both_learn (MultiwellPhaseMemory duplicates it) | v0.8 reconsolidation gate θ_protect 0.70 | L>O | SUPPORTED | Dev A3: A-after-B +0.075, misroutes −40%, revision 0.47 to 0.32. Registered V08_IMPROVES_RETENTION 4/5 (+0.129; bundle with vote_fam read; costs R5 0/5). Superseded by E01 (D38) |
| E19 | Zeeman: zeemanEnergy_bddBelow, drivenEnergy_bddBelow, zeemanEarPhaseEP | EAR phase clamp on P (all nursery bodies) | L>O | NO_MEASURED_EFFECT | July verdict-scale test: CHANNELS-EQUIVALENT (clamp 0.7422 vs ω-tilt 0.7357, difference 0.0065 < margin 0.0716). Nursery never ran an ω arm; the benefit is EP legality only |
| E20 | ReciprocalBackAction: torque_reciprocal, pair_fidelity_of_clamp, certifiedSignal_opt | Cue clamp x16 (clamp_strength 6 to 96) in v0.9 and after | O>L | SUPPORTED | C5: back-action edge 0.25/1/4 as predicted. D10: G2 0.24 to 0.50 (organ 0.60), A24 0.41 to 0.57. D13: phase-only x16 G2 +0.17, amp-only harms (G1 0.88 to 0.42). Registered v0.9 body effect G2 +0.118 (3/5), G1 +0.146 (5/5), confounded; no reciprocity claim |
| E21 | ReciprocalBackAction (fidelity floor, capture law) as design rules | Corruption-matching κ*, capture-fraction collapse, optimal organ cap g* (dev) | L>O | NEGATIVE | κ* predicts x1 suffices (refuted); collapse Spearman +0.17 vs required ≤ −0.8; D12 small cap no gain; C5 argmax unmoved. "W1 over-coupled" wrong for trained organisms |
| E22 | Cancellation, NonreciprocalFlow, FiniteTempEP (general energy; docs/DELTA_QUESTION), Zeeman phase EP | Hermitian bond phase offset C = \|C\|e^{iδ} instead of real or directed K (v0.3, kept) | L>O | VERIFIED_IMPROVEMENT | Registered v0.3 3x2: R2 5/5 in all three Hermitian bodies vs 2/5, 0/5, 3/5 real; A 0.801/0.778/0.835 vs 0.688/0.625/0.732. Creditless at the claim ceiling (no Hermitian-advantage claim) |
| E23 | GaugeRooting: no_substrate_bond_phasor_product | Triadic binding organ T (v0.6, W1) | L>O | SUPPORTED | Registered W1: G1 held-out 0.839 with organ vs 0.326 without (5/5 seeds, +0.38 to +0.62); A 0.843 vs 0.453. But G2 (phase addition, the Lean motivation) 0.24 ≈ chance until the consistency organ (E06) |
| E24 | NullBroadcast: symUpdate_broadcast_null, symUpdate_globalScalar_null, symUpdate_differenced_active | Reward gates a symmetric EP contrast, never an antisymmetric trace (W1 learner) | L>O | UNTESTED | Complied with by construction (`learners_w1.py:5,12`); the null counterfactual was never run (Lean proves it is identically zero) |
| E25 | FiniteTempEP: finiteTempEP, gibbsTilt_hasDerivAt | Two-settle EP contrast, sign convention; finite-nudge bias hypothesis | L>O | NO_MEASURED_EFFECT | Sign: seed organism's opposite sign "still passed". EP bias refuted: alignment same at ν=1 and 0.1. D15b: direct Hebbian write 0.863 > EP-gated 0.833 |
| E26 | EngineRuntimeBridge: factor-two normalization, epUpdateState_trainable_iff | None in the nursery | n/a | UNTESTED | Convention K_Lean = K_runtime/2 belongs to the Rust engine and the spine; nursery body has its own Wirtinger factor, smoke-tested |
| E27 | NestedAddressCount, NestedDepth | Modular hidden body (v0.3) | PATTERN | NO_MEASURED_EFFECT | A 0.835/0.778/0.801 modular/dense/flat (Hermitian); NPD ≡ 0 at every learning checkpoint; R4 0/30 |
| E28 | MultiwellPhaseMemory | None | n/a | UNTESTED | No organism code. Pre-organism multiwell carrier (Aug): MULTIWELL_OVERWRITE_CONTROL_FAILED, cue/withdrawal fidelity 0.0 |
| E29 | BoundedSuccessorActuation / FiniteSuccessorTrajectories (safeHop, physical_hop_prediction) | Output-to-cue re-addressing hop, guarded (V010 D34/D34b) | PATTERN | VERIFIED_IMPROVEMENT | HOP_CAUSES_R6 5/5 in v0.11 and v0.12 (chain 0.78 to 1.0 vs no-hop 0.12 to 0.41); dev 0.258 to 1.000 (4/4). Lean covers a toy successor tape, not the organism's hop |

## 4. Edge records

### E01. Evidence gate: α-budget reset-CUSUM versus the canon one-mismatch gate. VERIFIED_IMPROVEMENT (M+L)
- **Lean:** `L/EvidenceGatedRevision.lean` `opens_iff_run` :84, `liveness` :106, `window_all_fail` :129, `one_mismatch_window` :135 (canon
  `ContinualAssociationControls.mismatch_opens` is k=1, false-open probability ε per trial, above the α budget whenever ε>α), `gate_window_le_alpha` :151
  (ε^⌈h/inc⌉ ≤ α), `example_latency` :161. Header: "Empirical source: nursery v0.10 dev D36 to D44".
- **Derived:** rule: reopen when the run of remembered-action failures reaches k = ⌈log(1/α)/log(1/ε)⌉, α=0.01 (convention), inc = log(1/ε). The Lean
  also checks itself against dev data: mature memories with ε̂ = 1/56 and 1/30 reopened on exactly their 2nd routed failure (D39b, seed 103).
- **Organism change:** `V09/learners_v010_dev.py` `V010s` :643 to 707 (ALPHA :652, reopen test :703); retained through V010z4 :1202, V011a, V012e, V013d.
  Ablation arm `V010OneMismatch(V010z4, ALPHA=1.0)` at `V09/gate_v010.py:46-52` (also `ablations_v012.py:23`, `ablations_v013.py:29`, `gate_v011.py:59`).
- **When:** churn found D36 (about 106 identity reopens per stable run, G2 0.895 to 0.832); CUSUM D39 (2026-10-11); Lean file after D44; registered in
  v0.10 (lmw2-4f692e30), v0.11 (lmw2-f5b6436b), v0.12 (lmw2-e8c7e94a), v0.13 (lmw2-b60db136).
- **Evidence (recomputed):**
  - Dev D53 (8 seeds, 101 to 108): G2 0.879 vs 0.814 (paired +0.064, sd 0.079, 6/8 positive); gain kept 0.944 vs 0.777 (+0.166, 8/8 positive); seeds with
    A kept < 0.80: 0/8 vs 4/8; CUSUM reopens per stable G2 run 0 to 1 vs 6 to 20.
  - Registered, candidate minus α=1 ablation: v0.10 G2 +0.1194 (per seed 0.146, 0.111, 0.000, 0.118, 0.222) and retention +0.1752 (0.130, 0.221, 0.320,
    0.271, −0.066), both credited "vs alpha=1 only" (Decision 0d5d013a). v0.11 +0.0537 (4/5 positive, CI [−0.04, +0.15], met by 0.0037, NOT credited as a gate
    effect, eb79f978). v0.12 +0.1707 (5/5 positive, +0.015 to +0.440; without seed 73 +0.103), credited (49644a30). v0.13 +0.0755 (4/5 positive;
    +0.296 on seed 82, +0.020 without it), met, NOT credited (1d8dcc19).
  - Pooled sign count 17/20 positive (p about 0.001, descriptive).
  - The Lean-predicted degeneration occurred: a mature memory with ε̂ ≤ 0.01 has k=1 (v0.10 Review P2-2; seed 54 lost cue 1, 24/24 to 3/24).
- **Caveats:** the ablation tests "no accumulation", not CUSUM versus a fixed-k rule (v0.10 P2-3); R5 and R6 pass without the gate; ε is estimated
  (Laplace), not known; misroutes are outside the model (OrganismEvidenceGate SCOPE).
- **Citations:** `NG/v10/DESIGN.md:189-234, 355-370, 532-545, 588-617`; `RC/lmw2-4f692e3040bb2efdfd2947b59201d211/V010_TOY_DECISION.md:28-29`;
  `RC/lmw2-e8c7e94af4608308faa5d3d1f4c046c1/V012_TOY_DECISION.md:34`; `RC/lmw2-f5b6436bcacd9964e34fd9a321f19016/V011_TOY_DECISION.md:31`;
  `V09/artifacts/v010_registered/analysis.json` (v010.EVIDENCE_GATE_PROTECTS_G2_mean_diff, ..._RETENTION_mean_diff); `v011_registered`, `v012_registered` likewise;
  `/Users/parzival/workspace/review_scratch/v013_decision/V013_DECISION.md:40`; `V09/artifacts/dev/probe_d51_v010z4.log`, `probe_d53_one_mismatch.log`.

### E02. Constant-increment alignment (V010z4). SUPPORTED (L>O)
- **Lean:** the same theorems as E01: the proven gate has a CONSTANT increment log(1/ε) and a success resets.
- **Derived/changed:** two departures of the code from the proven gate were found by reading it against the theorem (D50b/c): (a) ε was re-estimated inside the
  failure run, shrinking later increments; (b) a reward for a DIFFERENT action reset the statistic. Fix: ε frozen at the start of each run; an other-action
  reward ADDS the increment and supersedes at log(1/α). Code: `V09/learners_v010_dev.py:1202-1260` (docstring :1203-1211 cites EvidenceGatedRevision explicitly).
  Post-hoc Lean support: `OrganismEvidenceGate.stable_no_other_reward` :217 (a stable memory can never see an other-action reward, so the added rule cannot cause a false opening).
- **When:** D50 (untuned seeds 109 to 116) to D51 (2026-10-11); registered in v0.10.
- **Evidence (recomputed from D50/D51 logs):** seed 110 R5 new-rule accuracy 0.0 (V010z3) to 0.958 (V010z4, `other_success_grants` = 1, the only seed using that path);
  seed 114 0.875 to 0.958; all other seeds equal or within 0.015. D51: R4 16/16, R5 16/16, retention 16/16, G2 0.881 (dev + untuned). Stable-world gate opened once in 16 G2 runs.
- **Caveats:** the fix was motivated by seed 110, so that seed is no longer clean (PREREG_V010 disclosure 1); at registration the α=1 arm also passes R5 5/5 (Decision P2-3), so R5 is not
  attributable. V011a re-broke seed 110 (young memory, k=7) and V011c re-fixed it (D58).
- **Citations:** `NG/v10/DESIGN.md:498-531`; `V09/PREREG_V010.md:100-106`; `V09/learners_v011_dev.py:116-134`; `L/OrganismEvidenceGate.lean:210-218`.

### E03. Leaky gate and k>=2 floor (V011a). SUPPORTED (L>O for C_tau; O>L for the floor)
- **Lean:** `L/EvidenceGatedScaling.lean` `leaky_never_opens` :187, `leaky_eventually_opens` :200 (design rule 1−λ < inc/h); post-hoc `OrganismEvidenceGate.tau_design_rule` :147,
  `floor_forces_kmin` :194.
- **Derived:** C_tau = 1/(−ln(1 − ln2/ln(1/α))) = 6.130 for α=0.01 (weakest increment log 2); ε floored at α^½ so k≥2.
- **Organism change:** `V09/learners_v011_dev.py` `c_tau` :11-15 (comment cites the Lean), `V011a` :18-78 (`_tau` :29-35, `_floor_eps` :53-54, own-stimulus evidence at θ_join :63-64).
- **When:** D55 to D58 (2026-10-12); registered in v0.11 as part of the bundle.
- **Evidence:** dev D57a (spent seeds 51 to 55, worst of 5 draws): robust R4 5/5 vs 4/5 (seed 54 0.784 to 0.974); D55 dev 101 to 116: 15/16 vs 14/16; but R5 mean criterion 14/16 to 13/16 and
  seed 110 regressed to 0.0 (fixed by V011c). Registered v0.11: gate token +0.0537; Decision lists "Gate, k>=2, leaky CUSUM, merge, elimination, gated writes" as NOT credited; Review P2-1: seed 61 cue 3
  went 1.00 to 0.23 after 2 CUSUM reopens, so the false reopen the leak and floor were meant to remove recurred.
- **Caveats:** no ablation isolates the leak from the floor and the own-stimulus evidence. τ uses the EMA mean interval, not the maximum (see section 5).
- **Citations:** `NG/v11/DESIGN.md:9-19, 69-112, 204-235`; `V09/PREREG_V011.md:14-27`; `RC/lmw2-f5b6436bcacd9964e34fd9a321f19016/V011_TOY_DECISION.md:32,38`.

### E04. Unanimity verification and reliable rewrite. SUPPORTED (O>L)
- **Lean:** `L/EvidenceGatedRevision.lean` `unanimous_pass` :201, `unreliable_pass_le` :206 (B settles all decode with probability p^B).
- **Organism:** V010v reliable rewrite (D42) and V010y integrated authority read (D45); `V09/learners_v010_dev.py:802-895, 1018-1060`. The mechanism preceded the Lean statement.
- **Evidence:** D42 R5 core 5/8 to 6/8 (seed 102 0.667 to 0.875; 103 0.625 to 1.0); D45 8/8 (new rule 0.833 to 1.0). No registered ablation exists (v0.10 P2-3: bundle effect).
- **Citations:** `NG/v10/DESIGN.md:267-315, 376-385`.

### E05. Leave-one-out identity test. SUPPORTED (O>L)
- **Lean:** post-hoc `L/PrototypeCentroidLaw.lean` `in_sample_bias_pos` :105 (in-sample squared match exceeds fresh by (1−c)(1+(2n−1)c)/(n(1+(n−1)c))), `fresh_match_sq` :77;
  `L/OrganismStatisticalTests.lean` `identity_test_false_block_le` :52, `identity_test_alpha` :65.
- **Derived:** D72 found the in-sample bias (about +0.025 at n=32) empirically; V012e scores each own presentation against the centroid of the others.
- **Organism change:** `V09/learners_v012_dev.py` `V012e` :241 on (LOO statistics), threshold from `V012c._z` :117-119 and :132 (normal quantile z_α·σ/√k).
- **Evidence:** D67 vs D71 (21 seeds, worst of 5 draws): R5 per-cue 18/21 (V012c) to 20/21 (V012e); blocked genuine revisions 107, 112, 113 (new = 0) reduced to 112 only; D73: 113 to 1.00, 107 to 0.958.
  Registered v0.12 IDENTITY token +0.088 (met; NOT credited, seed 73 +0.285 and +0.039 without it; the PREREG prior 0.20 said inert). Review: the check is not inert under interference (no-identity r3x 0.87 vs 0.958).
- **Caveat:** D74: no unbiased test separates a genuinely similar stimulus within 2 to 3 failures (needs k about 20); this is the pattern-separation limit.
- **Citations:** `NG/v12/DESIGN.md:193-222, 251-261`; `V09/artifacts/dev/probe_d67_v012c.summary.txt`, `probe_d71_v012e.summary.txt`;
  `RC/lmw2-e8c7e94af4608308faa5d3d1f4c046c1/V012_TOY_DECISION.md:36`.

### E06. Consistency threshold ρ*(N_eff). SUPPORTED (M+L)
- **Lean:** `L/ConsistencyThreshold.lean` `z4_resultant_le` :33, `split_le_of_dissent` :38, `dissent_bound_lt_full` :46, `unanimous_resultant` :43, `count_bound` :60. Header: "the bound that replaces" the hand-set κ_T.
- **Derived:** ρ*(N) = (1 + √((N−1)²+1)/N)/2 (0.953 at N=10), evidence-weighted with N_eff = (Σn)²/Σn², unobserved entries abstain.
- **Organism change:** `V09/learners_v091.py` docstring :1-12, `rho_star` :28-29, mask :56 (cites "DERIVATION_MAP D1; Lean ConsistencyThreshold"); reused in `learners_v092.py:44`. Replaced the hand-set κ_T shrinkage (`two_system/learners_2s.py:268`).
- **When:** D1 (2026-10-10), D15c; registered v0.9.1 (lmw2-8839f3af, Decision d1524249) and v0.9.2 (lmw2-2d521353, Decision 3673ac70).
- **Evidence (recomputed):**
  - Dev (`twin_fair*.log`, `derive_sparsity_threshold.log`): hand-set λ=3 G2 0.938 / G1 1.000; λ=2 0.625; λ=5 0.292; derived pooled (not cue-balanced) 0.443; derived, fair clusters, evidence-weighted 0.932 / 1.000.
  - Registered v0.9.2 seeds 41 to 45: twin-rule G2 [0.944, 0.931, 0.951, 0.910, 0.958] vs twin-l1 (tuned λ) [0.944, 0.931, 0.944, 0.910, 0.965]; both mean 0.9389, G1 1.0.
  - Rule organ vs same-state no-rule: v0.9.1 [0.465, 0.112, 0.195, −0.202, 0.424], mean +0.199 (RULE_ORGAN_EFFECT_G2 4/5, credited); v0.9.2 mean +0.413 (5/5, credited). v0.9.1 G2 0.810 vs v0.9 0.561 (V091_IMPROVES_G2 4/5, +0.249).
- **Caveats:** the registered ablation removes the whole organ, not the threshold; the Decisions call the ability "algorithmic" and "zero fitted" means zero tuned (θ* uses W1 constants); the Lean bound is for exact Z4 votes only.
- **Citations:** `V09/DERIVATION_MAP.md:481-553`; `V09/PREREG_V091.md:10-40, 112-135`; `RC/lmw2-8839f3aff5bdf8df2d61fe727a05af6a/V091_TOY_DECISION.md:17-31`;
  `RC/lmw2-2d52135324546602c1ecabd529b9907a/V092_TOY_DECISION.md:17-30`; `V09/artifacts/v092_registered/analysis.json` (arms.twin-rule, arms.twin-l1).

### E07. Coherence-gated plasticity on body-measured drives. NO_MEASURED_EFFECT (M+L)
- **Lean:** `L/CoherenceGatedPlasticity.lean` `projection_le_resultant` :35, `locked_projection` :48, `drift_pos_iff` :59, `noisy_unanimous_resultant_ge` :64.
- **Organism change:** `V09/learners_v092.py` docstring :11-14 and `cgp_organ` :36-48 (closed-form fixed point of the local rule), `body_drive` :50 on.
- **Evidence:** D18 literal drives + local rule 0.865 vs digital organ 0.873; D19 prototypes through the body 0.928 (min 0.903) vs literal 0.927; body-drive vs literal drive agreement R=0.998.
  Registered v0.9.2 PRIMARY passed, but Decision 3673ac70 P2-4: only the DRIVES are physical, the plasticity step is a digital closed form, and "physical measurement not shown necessary"; v0.9.2 is below v0.9.1 on 4/5 seeds;
  credit goes to the bundle of online prototypes, reliability weights and the rule. The legitimacy gained is the equivalence, not an accuracy improvement.
- **Citations:** `V09/DERIVATION_MAP.md:630-715, 851-880`; `RC/.../V092_TOY_DECISION.md:36-40`.

### E08. Noise-corrected threshold. NEGATIVE (M)
- **Idea:** keep the Lean drift form with ρ·C_max (C_max below 1 for noisy votes) to rescue sparse-evidence seeds (post-hoc seed 34 diagnosis).
- **Evidence:** D18: noise-corrected literal G2 0.762 (min 0.250, 64 kept / 94 spurious entries), body 0.743 (min 0.194), vs exact ρ* 0.865. "The v0.9.2 candidate as drafted is withdrawn"; the fix is more evidence per stimulus (D19), not a lower threshold. CoherenceGatedPlasticity's SCOPE records that the exact ρ* must stay.
- **Citations:** `V09/DERIVATION_MAP.md:604-628, 666-691`; `L/CoherenceGatedPlasticity.lean` header SCOPE.

### E09. Bessel R0 to the L1 law constants. SUPPORTED (M, with post-hoc O>L for S(n))
- **Lean:** canon `L/Bessel.lean` / `ChannelCapacity.lean` (R0 = I1/I0); post-hoc `L/PrototypeCentroidLaw.lean` `S_law_eq` :93, `S_law_mono` :116, `S_law_lt_sqrt_c` :129 (S(n) exact in the equicorrelated model).
  The Rayleigh other-cue tail P95_OTHER = √(ln20/d) = 0.433 and every midpoint threshold have NO Lean.
- **Organism change:** `V09/learners_v091.py:24` THETA_STAR = (√(π/4d) + f·R0²)/2 = 0.359 (R0 via `scipy_free_bessel.iv_ratio`, not the Lean definition); `V09/learners_v010_dev.py:430-438` `theta_join(n)`, `:1133-1151` `theta_merge`; identity-level retire in `learners_v011_dev.py:81-113` (V011b).
- **Evidence:** law vs measured (`law_l1_separability.log`): self mean 0.513/0.644/0.696/0.706 vs A6 0.536/0.657/0.706/0.717 (n=1/4/16/32); other p95 0.433 vs 0.420 to 0.438; best-of-11 p95 0.579 vs 0.56 to 0.58; false-familiar at θ=0.5: 0.184/0.346 vs 0.15/0.29. Self p05 is 0.04 to 0.06 low (delta method).
  θ* plateau: G2 0.929 to 0.932 over θ in [0.15, 0.42], 0.858 at 0.50 (predicted break at S(1)=0.497). V011a to V011b (one change: gist-level to identity-level retirement at θ_join / θ_merge): per-cue R5 1/5 to 3/5 on spent seeds, post-sleep 1/5 to 4/5, worst unchanged-cue drop 0.08 to 0.38 reduced to 0.08 to 0.25; dev 12/16 to 13/16.
  Merge at commit: in dev the familiar read alone gave B ≥ 0.70 on 5/8 seeds (D47zr), merging at θ_join gave 8/8 but with false merges of similar same-action stimuli (D47), and the L1-derived key-vs-key θ_merge gave 7/8 with R4 7/8 (D48). Registered v0.11 ablations: no-merge retention +0.044 and B +0.002, i.e. merge slightly hurts retention and does not help B at registration.
- **Caveat:** thresholds embed W1 constants (κ=4, f=2/3, d=16); applying θ_join globally regressed G2 (E10, and V010g: G2 0.66, G1 0.79).
- **Citations:** `V09/DESIGN.md:193-232`; `V09/DERIVATION_MAP.md:519-529`; `NG/v10/DESIGN.md:138-148, 427-460`; `NG/v11/DESIGN.md:56-67, 100-112`; `RC/.../V011_TOY_DECISION.md:40`.

### E10. Fixed per-prototype θ_join familiarity (V013b). NEGATIVE (M, post-hoc Lean)
- **Lean:** `L/PrototypeCentroidLaw.lean` `S_law_eq` :93 (equicorrelated model only).
- **Organism:** `V09/learners_v013_dev.py:73-105` V013b: familiar iff a confirmed prototype matches at its own θ_join(n_b).
- **Evidence:** D75: G2 per seed 0.792/0.667/0.785/0.750/0.826/0.785/0.736/0.764, min 0.667, mean 0.763 vs V012e 0.876 (ROBUST_G2 would fail). Mechanism: G2 combinations are related stimuli, not equicorrelated random cues, so the fixed boundary calls them familiar. Rejected (V013c local margins 0.757 also rejected).
- **Lean gap:** no centroid law beyond the equicorrelated model (block or factor structure).
- **Citations:** `NG/v13/DESIGN.md:99-139`; `V09/PREREG_V013.md:34-37`.

### E11. Coherent-prototype familiarity (V013d). NO_MEASURED_EFFECT (M, post-hoc Lean)
- **Lean:** `L/OrganismStatisticalTests.lean` `chance_pair_coheres_le` :99, `example_w1_chance_pair` :106 (a chance pair passes with probability up to exp(−2) = 0.135 at d=16, θ=1/2: the filter reduces noise prototypes, does not exclude them).
- **Organism:** `V09/learners_v013_dev.py:119-170` (`_coherent`: mean LOO match ≥ θ_join(n), K_MIN members; θ_fam stays the data-driven v0.9.2 rule).
- **Evidence:** dev G2 0.806 min / 0.874 mean = V012e, R3 0/30 failing draws. Registered v0.13: COHERENT_FAMILIARITY per seed [0.0127, 0, 0.0037, 0.0164, 0.0332], mean +0.0132, 4/5: FAILED (PREREG prior 0.25); V013a without the filter passes R3 15/15; θ_fam .6275 with vs .6273 without (Review spy).
- **Citations:** `/Users/parzival/workspace/review_scratch/v013/V013_REVIEW.md:29-31, 41, 53`; `/Users/parzival/workspace/review_scratch/v013_decision/V013_DECISION.md:41-42`; `V09/PREREG_V013.md:89, 119`.

### E12. Committed-memory sleep acceptance (V013a). NO_MEASURED_EFFECT (PATTERN)
- **Lean:** cited rationale `L/RegularizedProtectedInnovation.lean` (protected linear readouts preserved exactly; header :1-12) and `RetentionPlasticity`. The organism does NOT implement the projection: it validates the dense sleep on the committed memories' own recent presentations. Post-hoc: `OrganismStatisticalTests.degrading_sleep_accept_le` :130, `mean_dev_le` :141, `example_acceptance` :160.
- **Organism:** `V09/learners_v013_dev.py:7-70` (docstring, `PROT_KEEP = 8`, `_protected_set`, `slow_accuracy` :50).
- **Evidence:** D76 (R3 over 6 distractor draws, spent 73 + dev 101 to 105): failing draws 2/36 (V012e) to 1/36 (V013a) to 0/36 (V013b); on seed 73 V012e accepted dense sleeps in exactly its failing draws (keys 21, 25, 26) and V013b rejected every one.
  Registered v0.13: COMMITTED_ACCEPTANCE per seed [0.029, 0.2185, 0.0641, 0, 0], mean +0.0623, 3/5: FAILED (seeds 84, 85 exactly 0); only draw 82/21 was vulnerable; R3 15/15 (worst .9946) not attributable (Review P2-2).
- **Caveat:** the Review spy shows the protected set holds 27 to 35 presentations (not 96), post-commit, with 2 of 35 slots holding misrouted distractors.
- **Citations:** `NG/v13/DESIGN.md:71-86`; `/Users/parzival/workspace/review_scratch/v013/V013_REVIEW.md:29, 36-44, 49-54`.

### E13. Orthogonalized (protected-innovation) keys. NEGATIVE (L>O)
- **Lean:** `L/ProtectedInnovationUpdate.lean` (`protectedInnovation`, header :1-12; hostile control: a cue already in the protected span has zero innovation).
- **Organism:** probe only: `NG/v08/probe_a1_addressing.py:9` (complex Gram-Schmidt keys); PRIOR_ART_v08 had named it the primary addressing candidate (`NG/v08/PRIOR_ART.md:127-128`).
- **Evidence:** self-match 0.73 to 0.58 (12 cues) and 0.34 (24 cues); best-matching key wrong 18% / 57% vs 0.15% / 0.31% for plain keys (12 / 24 cues). "The Lean caveat (zero when the cue is already in the protected span) binds here." Rejected; v0.8 used the reconsolidation gate instead (E18).
- **Citations:** `NG/v08/DESIGN.md:7-14`.

### E14. Cold commit shaped on ColdReconsolidationReceipt. NO_MEASURED_EFFECT (PATTERN)
- **Lean:** `L/ThermalEpochCapitalLegality.lean` `ColdReconsolidationReceipt` :146 (requires endpoint capital legality, protected retention, estimator accuracy, energy and entropy accounting, escape-risk budget, a committed disposition). The organism checks only archive accuracy ("shape from").
- **Organism:** `NG/two_system/DESIGN.md:79-86` (accept iff the measure does not decrease, else exact rollback); in `learners_2s.py` sleep.
- **Evidence:** D9 accept-every-sleep: A12 0.714 vs 0.707, A24 0.388 vs 0.407 ("acceptance is not binding"); v0.8 C4: the cold commit costs 0.02 to 0.04 held-out; D15c removed it for the rule organ; v0.12 R3 failure (seed 73 0.836) = dense sleep accepted against the flushed 128-entry FIFO archive (Review P2-2), repaired by E12 (token failed).
- **Citations:** `V09/DESIGN.md:274-296`; `NG/v08/DESIGN.md:196-209`; `V09/DERIVATION_MAP.md:545-546`; `NG/v12/DESIGN.md:295-304`.

### E15. LRU thrash theorem and the eviction guard. NO_MEASURED_EFFECT (O>L)
- **Lean:** `L/CyclicLRUThrash.lean` `lru_every_access_misses` :74, `lru_zero_hits` :81, `admit_hit_iff` :111, `hits_per_window_le` :171 (any bank policy gets at most R hits per window of n cyclic accesses), `admit_hits_per_window` :222 (admission attains R). Header: "Empirical source: nursery v0.9 dev D2/D5/D6".
- **Organism:** the D6 `staleonly` guard (`V09/learners_churn.py:1-12, 104-110`) preceded the Lean. It is NOT in any registered candidate: `V09/learners_v09.py:7` keeps LRU recycling of the uncommitted register.
- **Evidence:** D6: A24 recycles about 1,000 to about 200 (5x, the predicted mechanism) but A24 0.407 to 0.422 (+0.015), A12 0.707 to 0.732; D7 staleonly + cluster replay A12 0.760, A24 0.461 (+0.05, 3/4 seeds). "Churn is a symptom"; with eviction blocked only 5 to 8 of 16 registers commit at A24.
- **Correction:** the file contains NO replay-budget theorem; n_arch=128 and s_replay=288 are hand-set (DERIVATION_MAP row "T").
- **Citations:** `V09/DESIGN.md:121-173, 234-254`; `V09/DERIVATION_MAP.md:57`.

### E16. Addressed-bank capacity and register count. NO_MEASURED_EFFECT (PATTERN)
- **Lean:** `L/AddressedBank.lean` `orthonormal_address_capacity_le_finrank` :50; `AddressedBankInterference` (Gram crosstalk, `addressedBank_readout_eq_payload_add_crosstalk` :44; header says NO capacity theorem exists for non-orthonormal or noisy cues).
- **Organism:** 16 registers; D2 pre-allocated 32, D5 structural growth.
- **Evidence:** fixed16 vs fixed32: A12 0.707 vs 0.469, A24 0.407 vs 0.263; D5 growth: A12 0.540, A24 0.252 (chance). The rank ceiling (16 < 24 cues) is not what binds; register churn from the single-presentation addressing floor does (L1 law: K enters as ln K). Registered A24 stays 0.50 to 0.72 (v0.9.x to v0.10), fails R2 on 4/5 seeds in v0.13.
- **Citations:** `V09/DESIGN.md:52-109, 193-232`.

### E17. Segregation: shared carriers cannot retain; registers can. VERIFIED_IMPROVEMENT (L>O)
- **Lean:** `L/RetentionPlasticity.lean` `retention_forces_zero_plasticity` :114, `segregated_escape` :160; `NonorthogonalAddressedLearning.addressedDeltaUpdate_order_defect` :44; `ContinualAssociationControls.B_preserves_A_fresh_law` :925; `Cancellation` (routing must be a non-gradient overlay: a two-timescale split "as a theorem").
- **Organism change:** v0.4 design harvest (`NG/v04/DESIGN.md:14-20`, `v04/learners.py:12`, `v05/learners.py:121`): per-item content only in segregated registers, read and write gated; `NG/two_system/DESIGN.md:6-12` (v0.7: "per-item content lives only in the segregated FAST store").
- **Evidence:**
  - Registered failures of the shared-carrier designs the Lean excludes: v0.3 shared-matrix R4 0/30 native rows; v0.5 shared-read control (no winner-take-all read gating) gain −0.028, R3 1/5; W1 v06-organ (one shared triadic carrier) R4 0/5, A-after-B 0.301. (The v0.5 no-hold control, which never freezes a committed register, keeps less of its gain than the candidate, 0.333 vs 0.461: a hold ablation, listed for completeness.)
  - Registered success for the segregated design on identical seeds 11 to 15 (v0.8 Decision): A-after-B 0.858 (v0.8), 0.729 (v0.7) vs 0.251 (shared-carrier v06-organ); later v0.10 to v0.13 R4 5/5.
  - Dev: W1 T-depression on the shared carrier flips R5 but collapses G1 0.85 to 0.03 to 0.30 and A-after-B 0.56 to 0.09 to 0.34 (`learners_w1.py:22-24`).
- **Caveats:** multi-factor (registers + gate + sleep + read policy). The Lean covers write-sharing only: v0.4 write-only gating FAILED in dev even with oracle addressing ("every module takes part in every read"); read gating (amplitude dynamics, v0.5; disconnection, v0.11) was found empirically. The segregated design still failed R4 until v0.10. The two-system costs G1/G2/B/A24 versus the single organ (v0.8 Decision).
- **Citations:** `NG/v04/DESIGN.md:70-84`; `RC/lmw2-a2c0beb35478ee9a85147580ff3ffdb9/NURSERY_V05CK_TOY_DECISION.md:38-45, 95-98`; `RC/lmw2-9ffaf12f8d0f7ddd53129401dd541bac/NURSERY_V03_TOY_DECISION.md:28-45`;
  `RC/lmw2-79eac60e1c68b1f518725da03543cd61/NURSERY_W1_TOY_DECISION.md:49-55`; `RC/lmw2-dd13f68e39a0398edbe81e930772303a/V08_TOY_DECISION.md:16-24, 56`.

### E18. Collision rule to the reconsolidation gate (v0.8). SUPPORTED (L>O)
- **Lean:** `L/ContinualAssociationControls.lean` `collision_cannot_both_learn` :702 (and `MultiwellPhaseMemory` :200-244 duplicates it per PRIOR_ART_v08), `mismatch_opens` :84.
- **Organism:** θ_protect = 0.70 gate in `learners_v08.TwoSystemV08` ("This is the Lean rule that a collision must not be written", `NG/v08/DESIGN.md:26-32`).
- **Evidence:** dev A3 (8 seeds): A-after-B 0.628 to 0.703 (+0.075), misroutes −40%, revision 0.47 to 0.32. Registered v0.8 (lmw2-dd13f68e): V08_IMPROVES_RETENTION 4/5, +0.129 vs v0.7, credited "renamed: interference", costs R5 0/5 and revision 0.38 vs 0.53; seed 13 misses by 0.0014.
  Superseded in v0.10: D38 "no single match threshold serves both rungs" led to E01.
- **Citations:** `NG/v08/DESIGN.md:24-60, 89-95`; `RC/.../V08_TOY_DECISION.md:37`.

### E19. Phase clamp (Zeeman) as the input channel. NO_MEASURED_EFFECT (L>O)
- **Lean:** `L/Zeeman.lean` `zeemanEnergy_bddBelow` :78, `drivenEnergy_bddBelow` :107, `zeeman_hasGradientAt` :129, `zeemanEarPhaseEP` :197. Header: the ω-tilt `−Σ ωθ` is unbounded below on the cover (no Gibbs ensemble, EP's premise gone); the clamp is periodic and bounded; "the fork dissolves".
- **Organism:** every nursery body: `NG/organism.py:6`, `README.md:15`, `v03/organism.py:15`, `w1/organism_w1.py:101-102` (`drive[:, P] = clamp_strength * exp(i cue)`); the spine now roots it (`SpineDrive.energy_clamp_eq_driven`).
- **Evidence:** the only head-to-head is the July 2026 verdict-scale rig, not the nursery: VERDICT = CHANNELS-EQUIVALENT, m1_clamp 0.7422 vs m1_omega 0.7357, difference 0.0065 < margin 0.0716. The nursery never ran an ω-tilt arm. The Lean's value is EP legality of learning, a structural property, not accuracy.
- **Citations:** `experiments/ep_kuramoto/out_verdicts_2026-07-09/drive_channel.log` (tail); `docs/EAR_MOUTH_TRAINING_SPEC_2026-07-10.md:215-224`; `docs/DRIVE_CHANNEL_VERDICT_PREREG_2026-07-09.md:26-44`.

### E20. Reciprocal back-action to the stiff clamp. SUPPORTED (O>L, with a Lean prediction confirmed in C5)
- **Lean:** `L/ReciprocalBackAction.lean` `stationary_sin_le` :46, `pair_fidelity_of_clamp` :82, `torque_reciprocal` :107, `deltaStar_stationary` :130, `aligned_drive_ge` :185, `certifiedSignal_opt` :218. Header: "Empirical source: nursery v0.9 dev C1 to C4"; states the DIRECTION of the mechanism, not the organism's accuracy.
- **Organism change:** clamp x16 (`clamp_strength` 6 to 96) in the v0.9 body (`V09/gate_v09.py:5-8`, `PREREG_V09.md:11-23` cite the Lean as "Formal").
- **Evidence:** C5 (implanted, 24 cues): back-action edge 0.25 / 1 / 4 at x1 / x4 / x16, exactly as (C) predicts; capture law (B) matches brute-force minimisation to 5 decimals at six settings. D10 (4 seeds): x16 vs x1 G2 0.24 to 0.497 (organ-only 0.599), A24 0.407 to 0.567. D11b: x4 loses G2 (0.292/0.368). D13 clean dissection: phase-stiffness-only x16 G2 0.349 / 0.413 organ, G1 0.934, A12 0.823, A24 0.519; amplitude-only x16 harms (G1 0.439, G2 0.127); full x16 best (G2 0.497 / 0.599).
  Registered v0.9 (lmw2-c244997f): body effect G2 +0.118 (3/5), G1 +0.146 (5/5) but confounded with sensory amplitude (2.07 to 4.67, Review P2-5); Decision e0a2673d: "No reciprocity ... claim"; the clean registered effect is the READ contrast +0.133 (not Lean-related).
- **Caveats:** C4 to C6 implants were off-regime (amplitude saturated at the amp_max guard); "W1 was over-coupled" is wrong for trained organisms; D13 is dev-only (tuning seeds).
- **Citations:** `V09/DESIGN.md:305-353, 360-377, 485-572, 574-595`; `RC/lmw2-c244997feefea0ee160556dba461716f/V09_TOY_DECISION.md:40, 50`.

### E21. Reciprocal back-action quantitative design rules. NEGATIVE (L>O)
- **Tested:** corruption-matching clamp κ* = B√(2/(1−R0²)) using the Lean fidelity floor 1 − 2(B/κ)²; capture-fraction collapse c = B/(κ_t+B); the optimal organ cap g* = κ/(b√6).
- **Evidence:** measured B in trained organisms gives κ* about 4.1 to 4.9 (x1 clamp 6 already "sufficient"), yet stiffening doubles G2: REFUTED. Spearman(c, G2) over 18 points +0.17 vs the pre-stated ≤ −0.8: REFUTED. D12 trained small cap (0.0625, 0.125) gives no gain (G2 0.151 / 0.234 vs 0.24); C5 argmax cap does not move (noise-limited low edge). amp16 body never learns (T ≡ 0) for a different reason (consolidation block).
- **Citations:** `V09/DERIVATION_MAP.md:115-168`; `V09/DESIGN.md:454-466`; `V09/artifacts/dev/derive_clamp_kappa.log`, `derive_capture_collapse.log`.

### E22. Hermitian bond phase offset. VERIFIED_IMPROVEMENT (L>O)
- **Lean:** `L/Cancellation.lean` `kuramotoEnergy_antisym_eq_zero` :122 (a real antisymmetric coupling part is invisible to the energy), `L/NonreciprocalFlow.lean` (a directed real K has no scalar potential); `Zeeman.zeemanEarPhaseEP` :197 and `FiniteTempEP.finiteTempEP` :206 (a phase inside a cosine is EP-trainable; docs/DELTA_QUESTION_2026-07-08.md refuted the mis-application of Cancellation to Hermitian twists).
- **Organism change:** v0.3 body `H = −½ Σ Re(C_kj conj(z_k) z_j)` with Hermitian complex C (`NG/v03/organism.py:4-15`, `v03/DESIGN.md:31`), kept in every later body.
- **Evidence (registered v0.3, lmw2-9ffaf12f, 5 seeds, one-factor real vs Hermitian at three body families):**

  | body family | A real | A Hermitian | difference | R2 real | R2 Hermitian |
  |---|---|---|---|---|---|
  | flat | 0.688 | 0.801 | +0.113 | 2/5 | 5/5 |
  | dense hidden | 0.625 | 0.778 | +0.153 | 0/5 | 5/5 |
  | modular hidden | 0.732 | 0.835 | +0.103 | 3/5 | 5/5 |

- **Caveat:** the Decision grants no Hermitian-advantage claim (claim ceiling); R4 failed in all six bodies; no later registered run ablates Hermitian C.
- **Citations:** `RC/lmw2-9ffaf12f8d0f7ddd53129401dd541bac/NURSERY_V03_TOY_DECISION.md:28-45`; `docs/DELTA_QUESTION_2026-07-08.md:1-40`.

### E23. Gauge rooting to the triadic binding organ. SUPPORTED (L>O)
- **Lean:** `L/GaugeRooting.lean` `no_substrate_bond_phasor_product` :80 (substrate phasors realize all of U(1): no variable-angle product), `bondH_twist_periodic` :54.
- **Organism change:** `H_T = −Re Σ T_ijk conj(w_i) w_j w_k` (`NG/w1/organism_w1.py:9-23`: "phases compose by SUM, never by product ... T does exactly that"; the frame choice is "declared, not derived"); `w1/PREREG_W1.md:16-21`.
- **Evidence (registered W1, seeds 1 to 5, v05-reward = same learner, no organ):** G1 held-out [0.417, 0.236, 0.243, 0.354, 0.382] (mean 0.326) vs v06-bind (body + organ) [0.861, 0.792, 0.826, 0.847, 0.868] (0.839) vs organ-only 0.915; A 0.453 vs 0.843 vs 0.917; descriptive arms without frozen or shuffled controls.
  The motivating capability, phase-addition generalization G2, stayed at chance (0.164 / 0.240 / 0.269 vs chance 0.25; GEN_G2 0/5) and was achieved only by the consistency organ (E06, G2 0.81 to 0.87).
- **Caveat:** the Lean is a no-go for pairwise bonds; it does not predict the G1 gain; the triadic term itself came from an intake proposal.
- **Citations:** `RC/lmw2-79eac60e1c68b1f518725da03543cd61/NURSERY_W1_TOY_DECISION.md:49-55`; `NG/w1/artifacts/w1_registered/analysis.json`.

### E24. Null broadcast. UNTESTED (L>O, compliance by construction)
- **Lean:** `L/NullBroadcast.lean` `symUpdate_broadcast_null` :107, `symUpdate_globalScalar_null` :117, `symUpdate_differenced_active` :135 (non-vacuity), `eligibility_antisym` :83.
- **Organism:** reward gates one SYMMETRIC EP contrast; it never multiplies an antisymmetric trace (`NG/w1/learners_w1.py:5,12`; `GATE_SCOPED_v0.md:65-72`: design rule).
- **Evidence:** none by comparison: the broadcast-times-antisymmetric variant was never run because the Lean proves its force is identically zero. Correction: `w1/PRIOR_ART_W1_POSTREG.md:11` says the dev pilot "hit the exact bug"; the dev README section 2 documents a different failure (a sign-flipped contrast rotates the code under a global-phase-invariant MOUTH).
- **Citations:** `NG/w1/artifacts/dev_w1/README.md` (section 2).

### E25. Finite-temperature EP. NO_MEASURED_EFFECT (L>O)
- **Lean:** `L/FiniteTempEP.lean` `gibbsTilt_hasDerivAt` :103, `gibbsLossGrad_hasDerivAt` :150, `finiteTempEP` :206.
- **Organism:** the two-settle EP contrast ΔK = +η(⟨cos⟩toward − ⟨cos⟩away)/(2ν) with the F1/Boltzmann sign (`NG/README.md:31-33`; the seed organism used the opposite sign and "still passed" because the decoder ignores a global phase, learning anti-phase maps).
- **Evidence:** (i) the sign fix has no measurable accuracy effect. (ii) EP_BOUNDS-style hypothesis that a finite nudge biases consolidation (bias ∝ ν²): REFUTED, EP alignment with finite-difference gradients is identical at ν=1 and ν=0.1 (x1 0.84/0.84; x16 1.00/1.00; amp16 0.94/0.94; phase16 0.61/0.61). (iii) D15b: writing the rule organ directly by a Hebbian mask beat gating EP (0.863 vs 0.833) and was about 7x faster; EP survives only in the dense memorizer. No receipt supplies the Lean's six estimator budgets for the nursery.
- **Citations:** `V09/DERIVATION_MAP.md:187-219, 531-553`; `V09/artifacts/dev/derive_ep_alignment.log`.

### E26. Engine runtime bridge and the factor of two. UNTESTED (n/a)
- **Lean:** `L/EngineRuntimeBridge.lean` (frozen packet): factor-two normalization `runtimeKuramotoDriftAt_eq_neg_kuramotoGrad`; `epUpdateState_trainable_iff` (only K_fast certified trainable). Spine: `canonPhaseFlow_symm_eq_half_phaseDrift` (K_Lean = K_runtime/2).
- **Organism:** no nursery code was changed by it. The nursery Python body carries its own Wirtinger factor 2 (`dw = −2 dH/dconj(w) dt + √(2T dt)(ξx + iξy)`, `v05/organism.py` docstring) giving a Gibbs law, checked numerically in `smoke_physics.py`. Stuart-Landau rooting is a spine decision owed (ROOTING_STATUS).
- **Note:** the two-system design records that K_slow has no certified write path (`two_system/PRIOR_ART.md:46`); the slow organ T is uncertified new ground.
- **Citations:** `docs/ROOTING_STATUS_2026-10-14.md:99, 132-144`; `L/EngineRuntimeBridge.lean:1-30`.

### E27. Nested address count and modular bodies. NO_MEASURED_EFFECT (PATTERN)
- **Lean:** `L/NestedAddressCount.lean` (representational ceiling M^d only), `NestedDepth`.
- **Organism:** v0.3 modular hidden body (4 modules of 8) versus dense hidden versus flat (`NG/v03/DESIGN.md:30`).
- **Evidence:** registered v0.3: A (Hermitian) modular 0.835, dense 0.778, flat 0.801; R4 0/30; canonical NPD exactly 0 at every learning checkpoint in all six bodies; modules' intra-coupling eroded. The August NPD capacity surface source contract is credit-false negative. The modular body was dropped in v0.5.
- **Citations:** `RC/.../NURSERY_V03_TOY_DECISION.md:79-100`.

### E28. Multiwell phase memory. UNTESTED in the organism (n/a)
- **Lean:** `L/MultiwellPhaseMemory.lean` (stationarity of prior patterns under insertion; explicitly no basin or addressability claim).
- **Organism:** no code. PRIOR_ART_v08 lists it as a duplicate of the collision rule. The pre-organism August carrier experiments ended `MULTIWELL_OVERWRITE_CONTROL_FAILED` with cue and withdrawal fidelity 0.0 at all five addresses (exact direct return and nonerasure held).
- **Citations:** `RC/lmw2-0f845171e9ed11b4153ac7a9d373ae79/NURSERY_MULTIWELL_APPEND_RECALL_V2_NEGATIVE_RESULT_DECISION_2026-08-26.md`.

### E29. Guarded re-addressing hop (R6). VERIFIED_IMPROVEMENT (PATTERN: pedigree nominal)
- **Lean:** `L/FiniteSuccessorTrajectories.lean` `safeHop` :36; `L/BoundedSuccessorActuation.lean` `physical_hop_prediction` :242 (a six-cell toy successor tape with margin admission). The v0.10 design states "No learned-composition theorem exists".
- **Organism:** settle on x, read the output pattern, re-present it as a cue when the cue is unfamiliar and its recalled consequence is familiar (D34b guard): `V09/learners_v010_dev.py:1-10`.
- **Evidence:** dev D34: chain x to a 0.258 to 1.000 (4/4), D34b guarded 0.958 to 1.000 with o-to-a preserved 0.93 to 0.99. Registered HOP_CAUSES_R6 5/5 in v0.11 (chain [0.99, 0.99, 0.781, 0.948, 0.99] vs no-hop [0.115, 0.292, 0.188, 0.167, 0.177]) and v0.12 ([1.0, 1.0, 0.99, 1.0, 0.958] vs [0.229, 0.323, 0.25, 0.406, 0.177]); credited, narrowed ("the hop is learner-side digital"), also v0.13.
- **Caveat:** the improvement is real, the Lean attribution is not: no theorem covers the organism's hop.
- **Citations:** `NG/v10/DESIGN.md:34-41, 60-72`; `RC/.../V011_TOY_DECISION.md:28`; `V09/artifacts/v011_registered/analysis.json`, `v012_registered/analysis.json`.

## 5. Lean-predicted improvements NOT yet applied to the organism

| # | Lean statement | Organism site and gap | Predicted effect or risk | Status |
|---|---|---|---|---|
| N1 | `OrganismStatisticalTests.identity_test_alpha` :65, `sqrt_two_log_hundred_gt` :76: distribution-free false-block bound needs t = σ√(2 log(1/α)/k); √(2 ln 100) = 3.035 | `learners_v012_dev.py:117-119, 132` uses the normal quantile z_0.01 = 2.326 (ratio 1.30) | Lower floor, fewer false blocks of genuine revisions, but more similar-stimulus supersedes (pattern separation); sign of net effect unknown | UNTESTED |
| N2 | `OrganismEvidenceGate.tau_design_rule` :147: liveness holds if τ > D·C_tau with D the MAXIMUM interval in the failure run | `learners_v011_dev.py:29-35, 71-76` sets τ = C_tau·(EMA mean interval); the sufficient condition D/τ < 0.163 holds only if no interval in the run exceeds the mean | Revision latency not guaranteed for irregularly routed memories | UNTESTED |
| N3 | `EvidenceGatedScaling.population_gate_le_alpha` :75: run-wide false-reopen probability ≤ α needs k ≥ log(N·T/α)/log(1/ε) | k is per-window (α budget) with a K_MIN=2 floor (`learners_v011_dev.py:27, 53-54`). For N=16, T=500 to 2,304, α=0.01: k = 6 to 7 at ε=0.1, 4 at ε=1/56, vs k=2 | The bound explains both registered false reopens (v0.10 seed 54, v0.11 seed 61). Raising k collides with the 10-episode revision budget (D58: k=7 never revised); `liveness` :106 makes the trade-off exact | UNTESTED |
| N4 | `OrganismEvidenceGate.safety_under_overestimate` :188: ε^k ≤ α needs ε̂ to OVERestimate ε | Laplace (fails+1)/(trials+streak+2) is not an upper bound (`learners_v011_dev.py:125-134`) | An upper confidence bound would make the α rule a theorem; slower revision for young memories | UNTESTED |
| N5 | `OrganismStatisticalTests.mean_dev_le` :141, `degrading_sleep_accept_le` :130, `example_acceptance` :160: Hoeffding m=96, δ=0.15 gives <0.014 per side | V013a validates on 27 to 35 presentations (`PROT_KEEP = 8` per register); at m=30 the bound is exp(−2·30·0.15²) = 0.26 per side; acceptance has zero tolerance margin | More validation per register or an explicit margin; token already failed, low priority | UNTESTED |
| N6 | `EvidenceGatedScaling.capacity_dimension` :124, `overlap_tail` :102: d ≥ 2 log(P/α)/t² | W1 has d=16. For 24 cues P=552, α=0.01, t=1/2: d ≥ 88 (real-part Hoeffding; the organism's Rayleigh modulus law needs d of roughly 48 to 64 for one-presentation separation from 23 competitors; my interpolation of the law's self p05 against the best-of-23 p95). More registers hurt (E16) | Route to 24-cue capacity is more independent evidence per key (sites or pooled presentations), not more registers. World is fixed, so this is a world-level change | UNTESTED |
| N7 | `CyclicLRUThrash.hits_per_window_le` :171, `admit_hits_per_window` :222: any policy has at most R=16 hits per window of 24 cyclic accesses | Register-answered A24 is capped near 16/24 = 0.667 under cyclic order; registered v0.10 A24 mean 0.659. Eviction guard (D6) approximates admission and gave +0.015 | The remaining 8 cues must come from the dense organ (capacity about 0.45, D9); the bound frames the 24-cue item | PARTIAL (D6/D7) |
| N8 | `OrganismStatisticalTests.chance_pair_coheres_le` :99: chance pairs pass the coherence filter with probability up to 0.135 at d=16, θ=1/2 | `learners_v013_dev.py:119-128` K_MIN=2 members | Stronger confirmation (K_MIN ≥ 3 or θ above θ_join) would cut noise prototypes; E11 shows the filter barely matters | UNTESTED |
| N9 | `RegularizedProtectedInnovation` / `ProtectedInnovationUpdate`: a write along the innovation preserves protected linear readouts exactly; gain λ/(energy+λ) | Planned for the dense organ's EP write in v0.10 (`v10/DESIGN.md:48`) but never built; V013a uses an acceptance test instead. For ρ=0.8 cues the innovation energy is 1−ρ² = 0.36 | A projected dense write is the Lean-clean lever for similar cues in the dense store; does not by itself stop the register-level supersede (the actual ρ=0.8 failure) | UNTESTED |
| N10 | `EvidenceGatedRevision.barrier_gate_correspondence` :176: barrier B ≥ T·log(A·H/α) keeps escape ≤ α (conditional on the canon Kramers receipt) | CUSUM is a digital scaffold (substrate ledger, `v10/DESIGN.md:277-299`); R3 cannot fail by decay because memory is structural | The Lean-licensed way to make maintenance matter: realize memories as finite barriers with thermal escape, maintenance = barrier re-deepening; also the physical form of the α gate | UNTESTED |
| N11 | `FiniteTempEP.finiteTempEP` + `LangevinEstimatorRefinement` budgets (settle, nudge, sampling, burn-in) | DERIVATION_MAP rows query_steps, ep_burn_in, samples, ν are status P (pending); no receipt exists. D8: longer settles hurt G2 (0.31 to 0.19); step 3: ν irrelevant | Low expected gain; closes the "receipt fields never derived" gap rather than improving accuracy | UNTESTED |
| N12 | `BandEdge` edge law D = πK_eff/2 | T = 0.05 hand-set (DERIVATION_MAP row T); needs K_eff of the Stuart-Landau body | Derives the operating temperature; tied to the spine amplitude decision | UNTESTED |

## 6. Corrections to the candidate edge list and to earlier notes

1. **CyclicLRUThrash to replay budget:** no replay-budget theorem exists in the file; its bounds are about register hits. The replay budget is hand-set. The eviction guard it explains was never in a registered candidate (E15).
2. **Protected-innovation write (v0.10 R4):** planned (`v10/DESIGN.md:48`), never implemented. R4 was solved by the familiar read, merge at commit and elimination (D46 to D49). The only protected-innovation code is the rejected A1 probe (E13) and V013a's acceptance test, which is not the Lean projection (E12).
3. **NullBroadcast "exact bug":** the dev pilot did not hit the null; it hit a sign-flip failure. Compliance was by design (E24).
4. **EngineRuntimeBridge factor of two:** a convention of the Rust engine and the spine; no nursery code changed (E26).
5. **Zeeman:** the Lean resolved THE FORK structurally (EP legality); the only performance measurement is CHANNELS-EQUIVALENT (E19). It is not an organism improvement.
6. **"The L1-law thresholds have NO Lean" (2026-10-14 audit) is partly out of date:** `PrototypeCentroidLaw` now proves S(n) exactly in the equicorrelated model (:77, :93). P95_OTHER (Rayleigh), θ*, the midpoint forms of θ_join and θ_merge, and θ_fam still have no Lean. The identity test, coherence filter and committed acceptance now have tail bounds (`OrganismStatisticalTests`), under independence and sub-Gaussian assumptions.
7. **"Not built by CI" (2026-10-14 audit) is stale at 6c59770d:** `Foundation.lean` now imports EvidenceGatedRevision (:223), EvidenceGatedScaling, ConsistencyThreshold, CoherenceGatedPlasticity, CyclicLRUThrash, OrganismEvidenceGate (:245), OrganismStatisticalTests and PrototypeCentroidLaw. The v0.10 to v0.12 Decisions' "EvidenceGated*.lean not citable: dev, not imported" described their time and remains the credit boundary of those Decisions.
8. **Directionality:** where the candidate list says "X changed code Y", E01, E04 to E07, E09 to E11, E15 and E20 are co-derived or post-hoc (the Lean certifies or explains); E12, E14, E16, E27 and E29 are pattern citations only; the Lean-first edges are E02, E03 (C_tau), E13, E17 to E19 and E21 to E25.
9. **Hop pedigree:** PRIOR_ART cites `BoundedSuccessorActuation.lean:242` and `safeHop` as precedent; the theorems are about a toy tape (E29).

## 7. Lean gaps exposed from the organism side (pointers for the outstanding-points workflow)

- Read-time gating and crosstalk (quench versus disconnect, amplitude gating): RetentionPlasticity covers write sharing only; the organism needed read gating twice (v0.5, v0.11).
- Learned composition and the re-addressing hop (R6): no theorem.
- Pattern separation: no power or minimum-evidence theorem for the group-identity test (OrganismStatisticalTests bounds the false-block side only; D74 puts the evidence needed at k about 20 for ρ about 0.6 versus 0.67).
- Prototype laws beyond the equicorrelated model (block or factor structure), needed to explain E10.
- The estimated-ε gate (confidence-bound safety) and a population-bound-versus-liveness trade-off theorem (N3, N4).
- A decay or barrier model for memory, so that an R3 stress can be derived rather than designed (N10).
- Stuart-Landau body to spine (decision owed): the organism's actual body is not the spine's A_a.
