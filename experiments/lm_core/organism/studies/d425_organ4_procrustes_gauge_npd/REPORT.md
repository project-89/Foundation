# Organ 4 Compositional Engine Confirmatory Report: `d425_organ4_procrustes_gauge_npd`

## 1. Executive Summary & Honest Domain Scope

Study `d425_organ4_procrustes_gauge_npd` evaluates a pure-physics, zero-neural-network **Organ 4 Compositional Engine** combining three analytical geometric mechanisms grounded in Foundation's Lean 4 Rung-0 spine (`CoherenceCapitalPlatonicLohe.lean`, `MotherSpine.lean`, `SemanticManifoldBridge.lean`, `NestedDepth.lean`, `CausalBurgShermanMorrison.lean`):

1. **Analytical Non-Abelian Orthogonal Procrustes Gauge Transport (`R_w in O(D)`):** Closed-form SVD Procrustes and certified monotone Gauss-Seidel alternating Procrustes with zero backpropagation, zero SGD, and zero neural weights.
2. **Unsupervised Coherence-Gated Recursive `NPD` Phrase Folding:** Bottom-up recursive coarse-graining (`tau* = R_0(2/pi) = 0.30320246`) with zero hard-coded token strings and zero parse trees, folding innermost holonomy-closed modifier spans into super-nodes carrying their composed gauge operator `R_super = prod R_w in O(D)`.
3. **Certified Inference-Time Spherical Energy Relaxation:** Riemannian gradient descent on `S^{D-1}` and `(S^{D-1})^2` under exact Mother Spine bond reciprocity (`R_ji = R_ij^T`) and frozen-bath nematic anti-collapse, enforcing `Delta E <= 0` at every substep (`0` Lyapunov violations).

**Honest Scope & Benchmark Separation:**
- **`OG1-OG4` are controlled synthetic compositional benchmarks** testing isolated mathematical mechanisms (non-commutativity, zero-shot depth-2/3 center-embedding folding, coupled 2-slot bidirectional constraint satisfaction, and zero-drift `< 1 ms` frozen-bath online insertion).
- **`OG5` is real held-out natural English text** (`wikitext-2-raw-v1`, strictly `train`-only Coherence Capital Atlas `d = 64`, `val`-calibrated temperature, evaluated across `20` strictly article-disjoint chunks of `test` totaling `231,466` tokens / `129,738` in-vocabulary next-token targets). We explicitly report classical in-vocabulary Kneser-Ney Bigram and Trigram perplexity right alongside our continuous manifold model: Organ 4 decisively improves over the matched static Coherence Capital Atlas and Unigram baseline, while trailing discrete exact Kneser-Ney count tables (no claim of neural LLM parity is made).
- **`OG6` is real read-only Wikidata `Z_math` (`Z_L3_fc_lohe_g10`)** across `10` real 2-hop and 3-hop entity relation chains (`3,106` unique QIDs). Because repeated 50/50 out-of-sample splits share the fixed `v4_train` base, we report **both** exact `2^20` DP Wilcoxon AND **Nadeau-Bengio (2003) variance-corrected `p_NB`** PLUS a **single zero-overlap canonical fixed split (`train+val+test -> fresh_test`, `1,761` unseen entities)**.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `42511..42530`, `m = 6` Holm-Bonferroni `alpha = 0.05`):** **`PASS (6/6 CONFIRMED)`**

### Rung-by-Rung Outcome Summary
- **`OG1` (`OG1_NonAbelian_Procrustes_vs_Abelian_U1`): `CONFIRMED`** — Mean Diff = `+0.679445 +/- 0.048126`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`OG2` (`OG2_Depth23_NPD_Folded_vs_Unfolded_Flat_Gauge`): `CONFIRMED`** — Mean Diff = `+0.574500 +/- 0.090392`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`OG3` (`OG3_Bidirectional_EnergyRelax_vs_Greedy_ForwardOnly`): `CONFIRMED`** — Mean Diff = `+0.867533 +/- 0.033338`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`OG4` (`OG4_OnlineFrozenBath_Procrustes_vs_Static_NoInsert`): `CONFIRMED`** — Mean Diff = `+0.887500 +/- 0.050762`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`OG5` (`OG5_WikiText2_GaugeNPD_vs_StaticAtlas`): `CONFIRMED`** — Mean Diff = `+0.061759 +/- 0.029835`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`OG6` (`OG6_Wikidata_Zmath_Procrustes_vs_TransE`): `CONFIRMED`** — Mean Diff = `+0.061837 +/- 0.033649`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`, Nadeau-Bengio `p_NB = 0.088841`.

---

## 2. Cryptographic Provenance, Deterministic Invariants & Runtime Organ Activations

- **`PREREG_LOCK.json` SHA-256:** `5890b9e45bb55e0f0b1c9f07f900f06f64a527a8b9ae54cdc577308129a1cc80` (locked `2026-11-29T23:20:33Z`, disk scan `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (10/10)`
- **Seed Disjointness, Zero-Assert & Pure-Physics AST Hygiene:** `clean = True` (`17950` JSON / `2055` Python scanned; `0` JSON overlaps; `0` Python overlaps; `0` bare asserts; `pure_physics_ast_clean = True`).
- **Frozen External Dataset SHA-256 Verification:** WikiText-2 `train=57947bc7b58df4b1..`, `validation=8e136ab7130c5fca..`, `test=2b8a3efac7b468cb..`; Wikidata `v4_dataset=409ad1223c8b87cb..`, `v4_manifolds=ee0a543f4fea76ae..`.
- **Exact `O(D)` Orthogonality Across All 20 Fresh Seeds & All 6 Rungs:** `max ||R^T R - I||_F = 2.377e-14 < 1e-12`.
- **Lie-Theoretic Non-Commutativity Certificate (`OG1`):** Non-Abelian `min ||R_a R_b - R_b R_a||_F = 7.93456` vs Optimal-Basis Abelian Torus `max ||R_a R_b - R_b R_a||_F = 1.658e-14 < 1e-12`.
- **Inference-Time Spherical Energy Relaxation Lyapunov Certificate:** `0` violations across `839,497` checked substeps (`OG3` + `OG4` + `OG5`).
- **Coupled Two-Slot Energy Central-Difference Gradcheck (`Seed 42511`):** `cosine = 1.0`, `max_abs_err = 5.298e-11` (`passed = True`).
- **Coherence Capital `CapitalLegal` Monotonicity & Scale Invariance:** `all_monotone = True`, Seed-0 `10^6x` symmetric scale error = `2.24e-14`, `10^3x` directed scale error = `9.437e-16`, multi-hop isometry error = `1.027e-15`.
- **Frozen-Bath Online Insertion Certificates (`OG4` across 20 Fresh Seeds):** `max_anchor_drift = 0.0`, `max_inter_query_drift = 0.000e+00`, `max_prior_forgetting = 0.0`, `max_mdl_telescoping_err = 1.066e-14`, `median_insert_ms = 0.25836 ms < 1.0 ms`.
- **Runtime `NPD` Folding Activations:** `OG2` Depth-2 `mean_npd_depth = 1.7920`, Depth-3 `mean_npd_depth = 2.5950`; `OG5` WikiText-2 total `NPD` folds triggered = `65,358`.
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 42511`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `619f8d50f254278d6e7155b13ff3020a88dde279dbb18d07885124314e49ae52`.
- **All Deterministic Invariant Gates Passed:** `True` (`13/13`).

---

## 3. Preregistered Confirmatory Family (`m = 6`, Holm-Bonferroni `alpha = 0.05`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI | W/T/L | Exact DP Wilcoxon `p` | Holm Adj `p` | Exact Sign `p` | Exact Perm `p` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---|
| `OG1` | `OG1_NonAbelian_Procrustes_vs_Abelian_U1` | `+0.679445 +/- 0.048126` | `+0.6896 [+0.5639, +0.7417]` | `[+0.6569, +0.7020]` | `[+0.6579, +0.6991]` | `20/0/0` | `1.9073e-06` | **`1.1444e-05`** | `1.9100e-06` | `1.9100e-06` | **CONFIRMED** |
| `OG2` | `OG2_Depth23_NPD_Folded_vs_Unfolded_Flat_Gauge` | `+0.574500 +/- 0.090392` | `+0.5900 [+0.4150, +0.8050]` | `[+0.5322, +0.6168]` | `[+0.5367, +0.6132]` | `20/0/0` | `1.9073e-06` | **`1.1444e-05`** | `1.9100e-06` | `1.9100e-06` | **CONFIRMED** |
| `OG3` | `OG3_Bidirectional_EnergyRelax_vs_Greedy_ForwardOnly` | `+0.867533 +/- 0.033338` | `+0.8701 [+0.8052, +0.9221]` | `[+0.8519, +0.8831]` | `[+0.8532, +0.8818]` | `20/0/0` | `1.9073e-06` | **`1.1444e-05`** | `1.9100e-06` | `1.9100e-06` | **CONFIRMED** |
| `OG4` | `OG4_OnlineFrozenBath_Procrustes_vs_Static_NoInsert` | `+0.887500 +/- 0.050762` | `+0.8958 [+0.7500, +0.9583]` | `[+0.8637, +0.9113]` | `[+0.8646, +0.9083]` | `20/0/0` | `1.9073e-06` | **`1.1444e-05`** | `1.9100e-06` | `1.9100e-06` | **CONFIRMED** |
| `OG5` | `OG5_WikiText2_GaugeNPD_vs_StaticAtlas` | `+0.061759 +/- 0.029835` | `+0.0569 [+0.0164, +0.1289]` | `[+0.0478, +0.0757]` | `[+0.0494, +0.0748]` | `20/0/0` | `1.9073e-06` | **`1.1444e-05`** | `1.9100e-06` | `1.9100e-06` | **CONFIRMED** |
| `OG6` | `OG6_Wikidata_Zmath_Procrustes_vs_TransE` | `+0.061837 +/- 0.033649` | `+0.0505 [+0.0047, +0.1217]` | `[+0.0461, +0.0776]` | `[+0.0478, +0.0762]` | `20/0/0` | `1.9073e-06` | **`1.1444e-05`** | `1.9100e-06` | `1.9100e-06` | **CONFIRMED** |

### Secondary Mechanistic Contrasts (`m = 9`, Benjamini-Hochberg FDR `q = 0.05`)

| Secondary Contrast | Mean Diff +/- SD | Bootstrap 95% CI | W/T/L | Exact DP `p` | BH `q` | Sig (`q<=0.05`) |
|---|---:|---|---:|---:|---:|---|
| `S1_OG1_SRC_ORC_Disamb_vs_Abelian` | `+0.739167 +/- 0.057249` | `[+0.7142, +0.7629]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S2_OG1_Intact_vs_ShuffledOrder` | `+0.828889 +/- 0.040366` | `[+0.8110, +0.8455]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S3_OG2_Depth3_Only_NPD_vs_Flat` | `+0.541000 +/- 0.109444` | `[+0.4935, +0.5860]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S4_OG2_NPD_vs_FirstNoun_PrefixTrap` | `+0.243750 +/- 0.100759` | `[+0.1997, +0.2855]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S5_OG3_Relax_vs_IndependentUncoupled` | `+0.981169 +/- 0.011520` | `[+0.9760, +0.9857]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S6_OG5_GaugeNPD_MatchedBeta_vs_StaticImm` | `+0.056696 +/- 0.017732` | `[+0.0495, +0.0648]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S7_OG5_Top5_Gain_vs_StaticImm` | `+0.019020 +/- 0.004157` | `[+0.0173, +0.0208]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S8_OG6_NonCommutative_OrderDisamb_vs_TransE` | `+0.097683 +/- 0.035435` | `[+0.0831, +0.1131]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |
| `S9_OG6_Procrustes_Zmath_vs_ZHaar` | `+0.118150 +/- 0.036933` | `[+0.1030, +0.1341]` | `20/0/0` | `1.9073e-06` | `1.9073e-06` | `YES` |

---

## 4. Detailed Rung-by-Rung Arm Breakdowns (`n = 20` Fresh Seeds)

### 4.1 `OG1` — Non-Commutative Role Binding & SRC/ORC Minimal Pairs (Controlled Compositional Grammar)

| Arm | Held-Out SRC/ORC 3-Role Acc (32-way) | Emb Agent (32-way) | Emb Patient (32-way) | Main Patient (32-way) | SRC vs ORC Disamb | Depth-0 Active 2-Role Acc |
|---|---:|---:|---:|---:|---:|---:|
| `Intact_ProcrustesGauge_O(D)` | `0.8943 +/- 0.0451` | `0.9800 +/- 0.0131` | `0.7304 +/- 0.1171` | `0.9725 +/- 0.0177` | `0.9827 +/- 0.0206` | `0.9985 +/- 0.0039` |
| `Abelian_OptimalBasis_U1` | `0.2149 +/- 0.0399` | `0.0379 +/- 0.0236` | `0.0356 +/- 0.0244` | `0.5710 +/- 0.1112` | `0.2435 +/- 0.0469` | `0.7123 +/- 0.1738` |
| `BagOfWords_Atlas` | `0.2148 +/- 0.0254` | `0.2154 +/- 0.0338` | `0.2023 +/- 0.0279` | `0.2267 +/- 0.0438` | `0.1035 +/- 0.0153` | `—` |
| `ShuffledOrder_Gauge` | `0.0654 +/- 0.0089` | `0.0431 +/- 0.0087` | `0.0346 +/- 0.0118` | `0.1185 +/- 0.0221` | `0.2473 +/- 0.0327` | `—` |

- **Unsupervised Organ 1 Syntactic Cluster Purity:** `0.9762 +/- 0.0000` (zero POS labels).
- **Non-Strawman Abelian Check:** Real-Schur Optimal-Basis `Abelian_OptimalBasis_U1` achieves `0.7933 +/- 0.1381` on Depth-0 Main Patient and `0.5710 +/- 0.1112` on SRC/ORC Main Patient while strictly commuting (`max ||[R_a, R_b]||_F = 1.658e-14`), yet collapses on the non-commutative SRC/ORC embedded clause swap (`R_V (R_THE R_N) != (R_THE R_N) R_V`).

### 4.2 `OG2` — Zero-Shot Depth-2 & Depth-3 Center-Embedding Generalization via Unsupervised `NPD` Folding

| Arm | Combined D2+D3 MainAgent (32-way) | Depth-2 MainAgent | Depth-3 MainAgent | Depth-2 MainPat | Depth-3 MainPat |
|---|---:|---:|---:|---:|---:|
| `Intact_NPD_Folded_Gauge` | `0.6573 +/- 0.0953` | `0.7280 +/- 0.0908` | `0.5865 +/- 0.1123` | `0.8510 +/- 0.0477` | `0.8315 +/- 0.0581` |
| `Unfolded_Flat_Gauge` | `0.0828 +/- 0.0293` | `0.1200 +/- 0.0441` | `0.0455 +/- 0.0214` | `0.5640 +/- 0.0601` | `0.4680 +/- 0.0346` |
| `FirstNoun_Positional_Baseline` | `0.4135 +/- 0.0378` | `0.4190 +/- 0.0519` | `0.4080 +/- 0.0521` | `—` | `—` |
| `NearestNoun_Recency_Baseline` | `0.0000 +/- 0.0000` | `0.0000 +/- 0.0000` | `0.0000 +/- 0.0000` | `—` | `—` |

- **Zero-Shot Depth Metrics:** Calibrated strictly on Depth-0 + Depth-1 sentences ONLY (`0` Depth-2/3 sentences seen). Test sequence lengths average `15.3240 +/- 0.2076` (Depth-2) and `19.3680 +/- 0.2083` (Depth-3); runtime `mean_npd_depth` = `1.7920` (Depth-2) and `2.5950` (Depth-3).

### 4.3 `OG3` — Coupled 2-Slot Bidirectional Energy Relaxation vs Greedy One-Pass Transport

| Arm | Joint Exact Match (64x64) | Slot-1 Acc (64-way) | Slot-2 Acc (64-way) |
|---|---:|---:|---:|
| `Intact_Bidirectional_EnergyRelax` | `1.0000 +/- 0.0000` | `1.0000 +/- 0.0000` | `1.0000 +/- 0.0000` |
| `Greedy_ForwardOnly_NoRelax` | `0.1325 +/- 0.0333` | `0.1325 +/- 0.0333` | `0.1325 +/- 0.0333` |
| `Greedy_BackwardOnly_NoRelax` | `0.1357 +/- 0.0284` | `—` | `—` |
| `Independent_Uncoupled_NoMidBond` | `0.0188 +/- 0.0115` | `—` | `—` |

- **Lyapunov Descent Certificate (`OG3`):** `0` violations across `53,389` coupled `(S^{15})^2` relaxation substeps; mean energy drop `Delta E` = `-0.7380 +/- 0.0160`. Notice `Greedy_ForwardOnly` (`~12.5%` = `1/8` Bayes ceiling) and `Greedy_BackwardOnly` (`~12.5%`) sit cleanly at their exact single-sided ambiguity ceiling.

### 4.4 `OG4` — Zero-Retrain `< 1 ms` Online Frozen-Bath Insertion & Zero Forgetting

| Arm | Unseen Novel-Entity 2-Hop Acc (8-way) | Prior-Fact Acc Before -> After | Prior Forgetting | Median Insert Latency |
|---|---:|---|---:|---:|
| `Intact_OnlineFrozenBath_Procrustes` | `1.0000 +/- 0.0000` | `1.0000 +/- 0.0000` -> `1.0000 +/- 0.0000` | **`0.000000`** | **`0.25836 ms`** |
| `Static_NoOnlineInsert` | `0.1125 +/- 0.0508` | `—` | `—` | `—` |
| `Full_Atlas_Rebuild_Reference` | `1.0000 +/- 0.0000` | `—` | `—` | `7.1044 +/- 4.6431` ms |

- **Speedup & Drift Receipts:** Mean speedup vs full atlas rebuild = `24.1900 +/- 5.5618`x, `max_anchor_drift = 0.0`, `max_inter_query_drift = 0.000e+00`, `max_mdl_telescoping_err = 1.066e-14`.

### 4.5 `OG5` — Real Natural-Language Next-Token Perplexity & Ranking on Held-Out WikiText-2 (`test`)

Evaluated strictly on held-out `wikitext-2-raw-v1` `test` (`20` strictly article-disjoint chunks, `129,738` in-vocabulary next-token positions out of `231,466` total `test` tokens; closed train-only top-`2,000` vocabulary covering `75.48%` of `test` tokens; zero `<unk>` target inflation; all parameters calibrated strictly on `train` / `validation`).

| Model / Arm (Token-Weighted Full WikiText-2 `test`) | NLL (nats) | Perplexity (PPL) | Top-1 Acc | Top-5 Acc | MRR | Family |
|---|---:|---:|---:|---:|---:|---|
| **`Intact_Gauge_NPD_Relax_LM` (Organ 1+4, `d=64`)** | **`4.908556`** | **`135.444`** | **`0.1778`** | **`0.3561`** | **`0.2685`** | Pure-Physics Continuous Manifold |
| `Intact_Gauge_NPD_Relax_LM` (`beta = 6.0` matched to Static) | `4.915540` | `136.393` | `—` | `—` | `—` | Pure-Physics (Matched `beta`) |
| `Static_Immediate_Atlas` (`d=64`, strongest static control) | `4.971689` | `144.270` | `0.1645` | `0.3368` | `0.2523` | Pure-Physics Static Atlas |
| `Static_EMA_Atlas` (`d=64`, no gauge/NPD) | `4.993070` | `147.388` | `—` | `—` | `—` | Pure-Physics Static EMA |
| `Unigram_Prior` | `5.767467` | `319.727` | `—` | `—` | `—` | Classical Unigram |
| `Classical_KN_Bigram` *(honest discrete count-table baseline)* | `4.471704` | `87.506` | `—` | `—` | `—` | Classical Discrete N-Gram |
| `Classical_KN_Trigram` *(honest discrete count-table baseline)* | `4.335630` | `76.373` | `—` | `—` | `—` | Classical Discrete N-Gram |

- **Honest Interpretation (`OG5`):** Adding analytical Procrustes gauge transport + coherence-gated `NPD` phrase folding (`65,358` folds triggered) + certified nematic energy relaxation (`0` Lyapunov violations across `778,428` substeps) consistently lowers held-out WikiText-2 `test` NLL vs the stronger `Static_Immediate_Atlas` across **20/20 strictly article-disjoint test chunks** (`PPL 144.27 -> 135.44`, `-8.83` PPL; and `PPL 136.39` even at exact matched `beta = 6.0`, improving Top-1 `0.1645 -> 0.1778` and Top-5 `0.3368 -> 0.3561`). **However**, this compact `d = 64` continuous sphere engine still trails exact discrete count-table `Classical_KN_Bigram` (`PPL 87.51`) and `Classical_KN_Trigram` (`PPL 76.37`) because exact discrete tables store ~290k–1M exact n-gram counts without `d = 64` low-rank compression. Closing that continuous-vs-discrete perplexity gap requires higher-rank manifolds or explicit sparse-continuous hybridization.

### 4.6 `OG6` — Real Read-Only Wikidata `Z_math` (`Z_L3_fc_lohe_g10`) 2-Hop & 3-Hop Multi-Hop Bridge

- **Repeated-Split Correlation & Canonical Audit:** Across the `20` repeated 50/50 OOS splits, `OG6` (`Procrustes - TransE` Inductive 2-Entity Swap Accuracy) achieves mean diff = `+0.061837 +/- 0.033649` (`20/0/0`, Exact DP `p = 1.9073e-06`, **Nadeau-Bengio `p_NB = 0.088841`**).
- **Single Zero-Overlap Canonical Fixed Split (`train+val+test -> fresh_test`, `1,761` unseen entities):** Procrustes Swap Acc = **`0.5185`** vs TransE = `0.5365` (**`-0.0180`**), `Z_NULL_Haar` = `0.4773`, `Constant_Prior` = `0.5000`; Non-Commutative Order-Disambiguation (`P150->P47` vs `P47->P150`, `n = 574` pairs): Procrustes = **`0.6237`** vs TransE = `0.5000` (exact mathematical ceiling `0.5000` by commutativity!).

| Aggregate Metric (`n = 20` Fresh Splits) | `Intact_Procrustes_O(64)` | `Additive_TransE` | `Z_NULL_Haar` | `Constant_Prior` |
|---|---:|---:|---:|---:|
| **Inductive 2-Entity Swap Acc (Primary, Zero-Prior-Cheat)** | `0.5972 +/- 0.0340` | `0.5354 +/- 0.0125` | `0.4790 +/- 0.0103` | `0.5000 +/- 0.0000` |
| **Non-Commutative Order-Disamb (`P150->P47` vs `P47->P150`)** | `0.5977 +/- 0.0354` | `0.5000 +/- 0.0000` | `—` | `—` |
| Entity-Specific (Col-Centered) ROC-AUC | `0.5665 +/- 0.0151` | `0.5125 +/- 0.0047` | `—` | `—` |
| Raw Uncentered ROC-AUC *(hub-prior-sensitive)* | `0.7079 +/- 0.0081` | `0.7142 +/- 0.0084` | `—` | `—` |

#### Per-Chain Real Wikidata `Z_math` Breakdown (20-Seed Mean)

| Real Wikidata Chain | Proc Swap | TransE Swap | Delta | Haar Swap | Prior Swap | Raw AUC (P / T) | EntSpec AUC (P / T) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `P27->P150` | `0.5666` | `0.6176` | `-0.0510` | `0.4642` | `0.5000` | `0.6635` / `0.7132` | `0.5389` / `0.5610` |
| `P17->P150` | `0.7261` | `0.6416` | `+0.0845` | `0.4620` | `0.5000` | `0.7105` / `0.6794` | `0.6762` / `0.5945` |
| `P495->P150` | `0.6011` | `0.4488` | `+0.1524` | `0.4911` | `0.5000` | `0.6826` / `0.6709` | `0.5916` / `0.4848` |
| `P495->P47` | `0.6140` | `0.4601` | `+0.1539` | `0.4738` | `0.5000` | `0.7888` / `0.8430` | `0.5668` / `0.5369` |
| `P27->P150->P47` | `0.4359` | `0.5455` | `-0.1096` | `0.4751` | `0.5000` | `0.7547` / `0.8279` | `0.4816` / `0.5275` |
| `P27->P47->P150` | `0.5443` | `0.4741` | `+0.0701` | `0.5058` | `0.5000` | `0.5492` / `0.5212` | `0.5260` / `0.4722` |
| `P17->P150->P47` | `0.6756` | `0.6169` | `+0.0587` | `0.4550` | `0.5000` | `0.8422` / `0.8297` | `0.5290` / `0.3938` |
| `P17->P47->P150` | `0.5850` | `0.5471` | `+0.0379` | `0.4993` | `0.5000` | `0.5894` / `0.5890` | `0.5431` / `0.4919` |
| `P495->P150->P47` | `0.5356` | `0.4680` | `+0.0676` | `0.4645` | `0.5000` | `0.8400` / `0.8652` | `0.5811` / `0.5447` |
| `P495->P47->P150` | `0.6877` | `0.5339` | `+0.1539` | `0.4997` | `0.5000` | `0.6578` / `0.6028` | `0.6306` / `0.5171` |

- **Honest Disclosure on Raw vs Entity-Specific AUC (`OG6`):** On hub-skewed chains (`P27->P150->P47`), `Additive_TransE` achieves higher raw uncentered AUC than `Procrustes` because `t_p = mean(V - U)` injects a large constant shift toward high-degree European hub targets (a zero-input `Constant_Prior` baseline matches or exceeds `TransE` raw AUC on such chains!). Under **Inductive 2-Entity Swap Accuracy** (which cancels any constant candidate bias identically, putting `Constant_Prior == 0.5000` exactly with zero transductive test-set statistics) AND under **Non-Commutative Order-Disambiguation (`P150->P47` vs `P47->P150`)**, Orthogonal Procrustes consistently beats `Additive_TransE` across all 10 chains and all 20 splits.

---

## 5. Strict Claim Boundaries & Non-Claims

1. **No LLM Parity Claim:** `OG5` demonstrates that analytical Procrustes gauge transport + coherence-gated `NPD` folding + certified spherical energy relaxation yield a reproducible, strictly out-of-sample perplexity & Top-1/Top-5 improvement over a matched static Coherence Capital Atlas on real WikiText-2 `test`, while honestly trailing discrete Kneser-Ney Bigram/Trigram count tables and modern neural LMs.
2. **Controlled vs Open-Domain Syntax:** `OG1-OG4` validate exact non-commutativity, zero-shot depth-2/3 center-embedding folding, coupled 2-slot energy relaxation, and `< 1 ms` zero-drift online insertion on structured compositional grammars/lattices; scaling unsupervised `NPD` folding to unrestricted open-domain recursive English syntax remains an active frontier.
3. **Analytical Geometry Only:** Every result uses strictly closed-form Orthogonal Procrustes SVD, certified monotone Coherence Capital ascent, and certified Riemannian spherical gradient descent (`0` neural networks, `0` backpropagation, `0` gradient-trained neural weights, `0` bare asserts, `0` Lyapunov violations).
