# Pre-Registration — Stage S14 (`d453_continuous_language_organism`): Pure-Physics Zero-Harness `50,257`-Token Continuous Language on the Unified `128D` Living Mind Organism

> **Status:** Pre-registered before first read of sealed `WikiText-103 test` (`data/2`, `286,178` tokens; `test_parsed_at_lock = false`).  
> **Cryptographic Lock:** `PREREG_LOCK.json` (hashes every local Python module, external `FoldCoreArchive v0.2.2` module, tokenizer, corpus archive, `MKN-4` cache, `$O(128)$` fiber cache, `Weld 2` regime cache, and this pre-registration file).  
> **Core Philosophy:** *"No AI, No Neural Networks, All Physics / Math / Geometry."*

---

## 1. Scientific Objective & Cured `d440` Failure Modes

Stage S14 (`d453`) tests whether the unified `128D` Living Mind organism (`BODY` + `WIRE` + `HOMEOSTAT` + `ARCHIVE` + `50,257`-token Fiber-Bundle `EAR`/`MOUTH`) generates continuous, multi-sentence, factually faithful, polarity-conserving, role-ordered English prose **strictly from pure physics and analytical geometry**, permanently curing every `d440` negative-custody Blocker (`B1–B5`) and Major (`M1–M6`):

1. **Zero Bit-Packed Integers / Exact Gate 18 `O(128)` Equivariance (Cures `d440 M1`):** Every cold episode page in `FoldCoreArchive v0.2.2` stores strictly `24` real vectors in $\mathbb{R}^{128}$:
   - Row `0`: `K[0] = k_topic`, `V[0] = v_topic`
   - Rows `1..21`: `K[1+j] = 0.80 * k_topic + 0.60 * Phi_seq[j]`, `V[1+j] = U_out[w_j]`, where `Phi_seq[j] = (R_tok)^{t_j} phi_0` is the live `SO(128)` true-time phase anchor (zero integers, zero English verb-splitter!)
   - Row `22`: `K[22] = 0.80 * k_topic`, `V[22] = s_pol * e_pol` (covariant `$Z_2$` polarity)
   - Row `23`: `K[23] = 0.80 * k_topic`, `V[23] = v_next` (next-sentence geometric link)
   Under arbitrary random Mezzadri–Haar cross-mind orthogonal rotation `Q ∈ O(128)`, both unfolded `(V_seq, Phi_seq)` vectors (`< 1e-13`) AND end-to-end spoken sentences transfer identically across frames.
2. **Zero Linguistic Harness in Ear & Mouth (AST-Enforced!):**
   - **Zero `ClauseChargeGauge` boolean grammar veto rules** and **zero English POS/stopword/negation dictionaries** anywhere in `FiberBundleOrganismVoice50K` (machine-verified by AST check `voice_pos_harness_hits == []` in `run_d453.py`; POS masks remain strictly inside the *independent external auditor* `compute_independent_prose_metrics`).
   - **Zero beam search (`beam_width` eliminated):** Every emitted token is selected via strictly 1-step causal continuous-time **`C0` Stuart–Landau lateral-inhibition vocal-tract oscillator competition** (`LivingMindS14Body.run_vocal_tract_c0_competition`, literal `0` `argmax`/sort in `d453_body.py`).
   - **Zero separate `generate_question()` decoder:** One unified physical vocal tract emits both declarative sentences and interrogatives (`interrogative=True` excites the geometric Wh-pole `e_wh` and terminal `?`).
   - **Pure geometric syntax & semantics:** Open/closed partitioning uses strictly corpus Shannon self-information $I(w) = -\log P_{\mathrm{train}}(w)$; syntactic compatibility uses the exact centered incoming hyperplane $\gamma_{\mathrm{syn}}(w|h) = \langle W_{\mathrm{cent}}[w], s_{\mathrm{slot}}(h)\rangle$; syntax-marginal conservation uses **Wave 25 Theorem 1** ($-\log(Z_{\mathrm{open}}(\beta)/Z_{\mathrm{open}}(0))$); polarity uses the `$O(128)$`-covariant joint coherence $(U_{\mathrm{out}}\cdot e_{\mathrm{pol}} \cdot W_{\mathrm{in}}\cdot e_{\mathrm{pol,in}})^{12}$; clause closure uses pure `MKN-4` boundary probability; and anti-repetition uses continuous exponential Pauli decay.
3. **Mathematical Backing in `Foundation` Lean 4:**
   - Grounded in `Foundation/main` (`2,641` nodes, `0 sorry`, blessed axioms only: `SpineStuartLandau`, `PacemakerCycle`, `RestingRingWinnerTakeAllAndRivalCancellation`, Wave 14 `MetricCompatibilityAndShrinkage` & `ContinuousCurveFiberSymbolicTransport`, Module 31 `OrthogonalTensorBindingPoEAndConvexEM`, Wave 22–24 `UnifiedOrganIntegrationAndGroundingLaws`, `LearningMouthAndAdaptiveHaltingLaws`, `PathHazardThoughtTransitiveConsolidationAndPolarityLaws`) plus **Wave 25** (`ContinuousLanguageConservationAndEquivarianceLaws.lean`, 4 `loheRHS`/`slCanonFlow`-rooted theorems covering Within-Class Syntax-Marginal Conservation, Pure-Geometric `O(D)` Equivariance vs. Bit-Packed Destruction, Class-Lifted Wall Clearance & `$Z_2$` Polarity Barriers, and `Weld 2` Dynamic Context-Conditioned `O(D)` Routing Strict Gain). Two newly discovered `V5` geometric mechanisms (affine key-phase recovery and centered incoming hyperplane cone removal) are explicitly noted for follow-on Wave 25-B formalization.

---

## 2. Frozen Dataset Partition & Seed Design

- **Development & Calibration Split (Used ONLY before Lock):** `WikiText-103 train` (`data/0`, `119,085,169` tokens) for all static analytical geometry (`MKN-4`, `128D` Directed Coherence Capital `U_out/W_in/U_cent/W_cent/U_key`, `2,000` shrunk `$O(128)$` fiber operators, `K = 16` `Weld 2` spherical regimes) + `WikiText-103 val` (`data/1`, `249,750` tokens, `60` articles) on dev seeds `45301..45303`.
- **Confirmatory Split (Strictly Sealed until `--mode fresh`):** `WikiText-103 test` (`data/2`, `286,178` tokens), `n = 20` fresh seeds `45311..45330` (disjoint random article partitions per seed: `16` stored articles = `64` cold pages, `12` unfiltered unseen OOD articles, `8` background distractor pages).
- **Inference Engine:** Exact `2^n` dynamic-programming two-sided Wilcoxon signed-rank test (zero `scipy`), Holm–Bonferroni across the `m = 5` primary contrasts (`alpha = 0.05`), and directional Benjamini–Hochberg FDR across the `8` secondary mechanistic contrasts (`q = 0.05`).

---

## 3. Pre-Registered Primary Confirmatory Family (`CLG-1..CLG-5`, Holm `m = 5`, `alpha = 0.05`)

| Rung | Contrast ID | Metric | Directional Hypothesis |
|---|---|---|---|
| `CLG-1` | `CLG_1_FullOrganism_vs_SeveredBody_LexIDFF1` | Independent IDF-weighted open-class F1 on 3-sentence paragraphs | `Full_Organism > Severed_Body` |
| `CLG-2` | `CLG_2_FullZ2Organism_vs_NoZ2Ablation_PolarityPairAcc` | Joint `(+1 no-neg ∧ -1 neg)` polarity-pair accuracy in populated 9-page archive | `Full_Z2 > No_Z2_Ablation` |
| `CLG-3` | `CLG_3_PhysicalC0Gate_vs_FairAlwaysAssert_NeutralEpistemicUtil` | Neutral-abstention epistemic utility (`+1` ID hit, `0` abstain, `-1` hallucination/miss) where `Fair_AlwaysAssert` uses ungated recall (`h_bar=0`) with full ID credit | `Physical_C0_Gate > Fair_AlwaysAssert` |
| `CLG-4` | `CLG_4_Weld2DynamicO128_vs_StaticGlobalO128_CausalGibbsNLLGain` | Strictly causal exact 50,257-way Gibbs NLL reduction (`Static - Dynamic`) | `Weld2_Dynamic_O128 < Static_Global_O128` |
| `CLG-5` | `CLG_5_SleepFoldCoreM16_vs_StayAwakeM16_Days1to3RecallCos` | Days 1–3 recall cosine after 4-day `48`-fact (`3x M_fast`) stream at fixed `M_fast = 16` RAM | `Sleep_FoldCore_M16 > StayAwake_M16` |

---

## 4. Pre-Registered Secondary Mechanistic Family (`S1..S8`, Directional BH-FDR `q = 0.05`)

1. `S1_CLG1_FullOrganism_vs_WrongPageSwap_LexIDFF1`: Matched 3-sentence paragraph grounding vs. deranged wrong-article memory swap (`Full > Wrong`).
2. `S2_CLG1_Wave25WithinClass_vs_UnnormAdditivePoE_FluencyNLLReduction`: Wave 25 Theorem 1 fluency (`MKN-4 NLL`) improvement over unnormalized additive PoE (`Unnorm NLL - Conserved NLL > 0`).
3. `S3_CLG2_LiveSO128PhaseClock_vs_FrozenFlatPhase_PositionalSwapMargin`: Strict 4-slot positional swap margin on unprompted `(early, late) <-> (late, early)` pure-geometric trajectories (`Live SO(128) Phase Clock > Frozen Flat Phase`).
4. `S4_CLG3_Wave24SPDSense_vs_DiagonalCosine_ContextMargin`: Wave 24 SPD Mahalanobis contextual sense target-minus-confounder margin vs. diagonal cosine (`SPD > Diagonal`).
5. `S5_CLG4_Weld2DynamicO128_vs_StaticGlobalO128_CausalCosAlignment`: Strictly causal cosine alignment lift of `Weld 2` dynamic `$O(128)` routing over static global `$O(128)`.
6. `S6_CLG4_EpisodicReturn_LiveMindGeom_vs_SeveredGeom_NLLGain`: Pure-geometry causal NLL gain on episodic return across `L = 6` distractor articles (`Severed_Geom - LiveMind_Geom > 0`).
7. `S7_CLG4_EpisodicReturn_LiveMindEqCache_vs_SeveredEqCache_NLLGain`: Strictly equal-cache episodic return NLL gain where BOTH arms receive the IDENTICAL causal `GlobalIDFCache` (`Severed_EqCache - LiveMind_EqCache > 0`).
8. `S8_CLG5_NonAbelianSO128_vs_FairCommutingO2_OrderSeparation`: Non-Abelian `SO(128)` operator order separation vs. fair commuting `O(2)^64` (`det = ±1`).

---

## 5. Pre-Registered Non-Tautological Sanity & Physical-Law Gates (`22` Hard Gates)

1. `ast_purity_zero_violations_and_zero_argmax_in_body == True` (`0` bare `assert`, `0` ML/`scipy`/`pickle`/`allow_pickle=True`, `0` `argmax`/`sort` in `d453_body.py`, `0` POS harness attributes in `FiberBundleOrganismVoice50K`).
2. `py_vs_pyo_bit_exact_parity == True` (`python3` == `python3 -O` SHA-256 identical on Seed `45311`).
3. `g18_unit_haar_o128_max_vec_err_lt_1e13 < 1e-13`.
4. `g18_live_64page_haar_o128_max_vec_err_lt_1e13 < 1e-13` (across all 20 seeds, covering `V_seq` AND `Phi_seq`).
5. `g18_live_64page_haar_o128_pol_match_all_seeds == True`.
6. `g18_live_64page_haar_o128_exact_speech_match_ge_90pct >= 0.90` (end-to-end identical spoken English sentence across random Haar `O(128)` rotated Mind B!).
7. `clg1_cold_index_pr_gt_15 > 15.0`.
8. `clg1_zero_det_verb_glitches_all_seeds == 0` (independent external non-pronominal `Det -> FiniteVerb/Aux` auditor).
9. `clg1_rep4_rate_lt_005 < 0.05`.
10. `clg1_src6g_verbatim_copy_lt_008 < 0.08`.
11. `clg2_polarity_full_acc_ge_090 >= 0.90`.
12. `clg3_unfiltered_ood_auroc_ge_090 >= 0.90` (ZERO cosine pre-filter!).
13. `clg3_question_mean_mkn4_ppl_lt_90 < 90.0` (unified single-Mouth interrogative mode).
14. `clg4_all_arms_simplex_norm_err_lt_1e12 < 1e-12` (exact full-50,257-way normalization).
15. `clg4_causal_prefix_invariance_exact_zero == 0.0` (genuine future-mutated streaming causality!).
16. `clg4_causal_future_mutated_final_diff_gt_005 > 0.05`.
17. `clg5_sleep_3nights_outer_drift_exact_zero == 0.0`.
18. `clg5_nonabelian_commutator_gt_2 > 2.0`.
19. `clg5_commuting_o2_commutator_lt_1e12 < 1e-12`.
20. `clg5_noether_norm_err_lt_1e12 < 1e-12`.
21. `clg5_r3_mid_paragraph_body_wire_diff_exact_zero == 0.0` (genuine mid-paragraph reboot between Sentence 1 and Sentences 2–3!).
22. `clg5_r3_mid_paragraph_exact_strings_all_seeds == True`.

---

## 6. Explicit Honest Disclosures & Scope Boundaries (Zero Overclaiming)

- **Honest Non-Oscillator Parity Disclosure (`CLG-1`):** `Argmax_kNN_Same_Voice` is evaluated alongside `Full_Organism` and reported candidly; in the crisp low-noise recall regime, `C0` Stuart–Landau oscillators match `Argmax_kNN` without any digital `argmax` instruction, rather than claiming super-`argmax` recall accuracy.
- **Honest Equal-Total-Capacity Disclosure (`CLG-5`):** `StayAwake_EqualTotalCapacity (M_fast = 48)` is evaluated alongside `Sleep_FoldCore (M_fast = 16)` and `StayAwake (M_fast = 16)`; `Sleep_FoldCore` demonstrates virtual-memory consolidation achieving `3x`-larger hot-capacity retention inside fixed `M_fast = 16` RAM with exact `0.0` `I_outer` drift, not superiority over an unconstrained `M_fast = 48` hot bank.
- **Honest Paging & Active-Basin Fast-Path Disclosure:** Before mounting pages onto `C0` memory oscillators, `FoldCoreArchive` uses Cold-Index Coherence Capital radar (`top_k = 3`) for virtual-memory paging; before running `C0` vocal-tract Stuart–Landau competition, `d453_voice.py` gathers the ~300-token sparse local candidate pool (`MKN-4` continuations + geometric neighbors) to skip simulating ~50,000 dead `h < 10^-5` modes.
- **Domain Scope:** `d453` is bounded to single-domain `WikiText-103` encyclopedia prose (`50,257` GPT-2 BPE tokens). Multi-domain broad-corpus upgrade, periodic Procrustes atlas re-basing, multi-turn conversational `LANGUAGE-3` (Learn → Think → Speak), and unified `project-89/living-mind v0.1` runtime cutover belong strictly to Phase 5 after Dual-Family `d453` sign-off.
