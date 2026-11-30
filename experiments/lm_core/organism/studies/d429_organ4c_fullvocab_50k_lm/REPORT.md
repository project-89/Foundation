# Organ 4C Full-Vocabulary Zero-NN Fiber-Bundle LM Report: `d429_organ4c_fullvocab_50k_lm`

## 1. Executive Summary, Honest Methodological Scope & Split-Reuse Disclosure

Study `d429_organ4c_fullvocab_50k_lm` evaluates **Organ 4C**, a pure-physics geometric full-vocabulary (`V = 38,430` token types: `38,429` train words with `min_count = 2` plus `<unk>` absorbing the `25,438` train singletons — strictly larger than Merity et al.'s `33,278`-word WikiText-2 vocabulary and `19.2x` larger than `d427`'s `2,000`-word closed vocabulary) compositional language engine built with **zero neural networks, zero autograd frameworks, zero SGD, and zero learned activation layers**. Per `d427` audit hygiene (`m8`), we explicitly enumerate all non-learned geometric nonlinearities and analytical solvers used: unit-sphere L2 projection `x / ||x||_2`, tempered Boltzmann full-vocab log-softmax normalization (`sum_v p(v) = 1.0 +/- 1e-9` across all `38,430` words), Wave 12 Thm 2 Hill novelty / archive-sparsity gating with clipping, closed-form SVD Orthogonal Procrustes polar projections onto `O(d)`, closed-form Tikhonov resolvents with SVD spectral contraction (`||P_base||_2 <= 0.95 < 1`), analytical centered spectral orthant sectorization, hand-coded linear adjoints `b <- b R^T` with projected Procrustes Gauss-Seidel updates, and exact `O(d^2)` Sherman-Morrison precision updates.

> **Cross-Study Split Reuse Disclosure (`d427 D8`):** The frozen `wikitext-2-raw-v1` `test` corpus (62 articles) and frozen Wikidata `Z_math` `fresh_test` split (`1,761` entities) were previously evaluated in confirmatory studies `d425` and `d427`. Architectural choices in `d429` (scaling from closed-vocab `2k` to full-vocab `38,430`, introducing balanced-orthant curved connections `R_{w, k}`, replacing `d427`'s non-continuation KN bigram backoff with TRUE interpolated continuation-count `KN-3` and `KN-4`, removing the `d427 m6` parity confound in `FV4`, and evaluating zero-dev-overlap `fresh_test`-only splits in `FV5`) were informed by prior audits and calibrated strictly on WikiText-2 `validation` and Wikidata `val+test` during dev (zero parsing of `wikitext-test.arrow` prior to lock!). Accordingly, `FV1`, `FV2`, `FV3`, `FV5`, and `FV6` are sequentially confirmatory on frozen corpora rather than freshly harvested corpora.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `42911..42930`, `m = 6` Holm-Bonferroni `alpha = 0.05`):** **`PASS (6/6 CONFIRMED)`** (Deterministic algebraic gates: `19/19`, Runtime `< 1 ms` targets: whitened=`0.06826 ms` (`True`), direct `insert_online_sparse_directed_coherence_capital`=`0.58925 ms/tok` (`True`)).

### Rung-by-Rung Outcome Summary

- **`FV1` (`FV1_FullVocab_HybridCurvedGauge_vs_TrueInterpKN3`): `CONFIRMED`** — Mean Diff = `+0.100139 +/- 0.018631`, W/T/L = `20/0/0`, Primary `p` (`wilcoxon`) = `1.9073e-06`, Holm Adj `p` = `1.1444e-05`.
- **`FV2` (`FV2_CurvedGauge_Rws_vs_StaticRw_Standalone`): `CONFIRMED`** — Mean Diff = `+0.007783 +/- 0.004351`, W/T/L = `20/0/0`, Primary `p` (`wilcoxon`) = `1.9073e-06`, Holm Adj `p` = `1.1444e-05`.
- **`FV3` (`FV3_UnsupervisedNPD_RSuper_vs_BestControl`): `CONFIRMED`** — Mean Diff = `+0.029460 +/- 0.012494`, W/T/L = `20/0/0`, Primary `p` (`wilcoxon`) = `1.9073e-06`, Holm Adj `p` = `1.1444e-05`.
- **`FV4` (`FV4_JointBaseFiber_vs_BestSingleFactorControl`): `CONFIRMED`** — Mean Diff = `+0.997000 +/- 0.006569`, W/T/L = `20/0/0`, Primary `p` (`wilcoxon`) = `1.9073e-06`, Holm Adj `p` = `1.1444e-05`.
- **`FV5` (`FV5_Wikidata_ZeroDevOverlap_FiberBundle_vs_RigidProcrustes`): `CONFIRMED`** — Mean Diff = `+0.063250 +/- 0.016547`, W/T/L = `20/0/0`, Primary `p` (`nadeau_bengio`) = `0.001418`, Holm Adj `p` = `0.001418`, Canonical `fresh_test` (`n = 1,761`) Diff = `+0.0675`, Exact McNemar `p = 2.8927e-12`, Entity-Boot 95% CI = `[+0.0250, +0.1103]`, Hub-Boot 95% CI = `[+0.0000, +0.1377]`, Two-Way Hub+Tail CI = `[-0.0503, +0.1838]`.
- **`FV6` (`FV6_FullVocab_WhitenedOnlineInsert_vs_NaiveSpawn`): `CONFIRMED`** — Mean Diff = `+0.046503 +/- 0.026989`, W/T/L = `20/0/0`, Primary `p` (`wilcoxon`) = `1.9073e-06`, Holm Adj `p` = `1.1444e-05`.

---

## 2. Cryptographic Provenance, Deterministic Algebraic Gates & Runtime Targets

- **`PREREG_LOCK.json` SHA-256:** `321b50e55cec93aac88924e3b311f8613606a05597a3405f7d0b06d291f7e5c2` (locked `2026-11-30T10:25:10Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_lock = False`).
- **Full Lock Integrity (Closing `d427 B1`):** **`ALL MATCH (24/24)`** (`7` d429 `.py` + `5` read-only external `.py` + `9` frozen dataset files + `3` dev artifacts).
- **Confirmatory Output Digests:** `results_d429.json` = `b59d269a1431f6f6e5423eb74c336a4c68ed73fd9b0340249f0566fa70b4a7cd`, `audit_extract.json` = `fe3dba846ee2f3580c1769e7b4fc2c33a8809726535740895c26a318f72caad9`.
- **Seed Disjointness, Zero-Assert & Pure-Physics AST Audit (All Executed Files):** `clean = True` (`17982` JSON / `2086` Python scanned; `0` JSON overlaps; `0` Python overlaps; `12` executed Python files audited including all 5 read-only external modules; `0` bare asserts; `pure_physics_ast_clean = True`).
- **Full-Vocab Probability Normalization (`V = 38,430`):** `max |sum_v p(v) - 1.0| = 1.110e-15 < 1e-9` across all KN-3, KN-4, continuous, and hybrid batches.
- **Exact `O(d)` Orthogonality & Gauge Curvature:** `max ||R^T R - I||_F = 3.121e-13 < 1e-12`; `FV2` mean within-word curvature `||R_{w, k1} - R_{w, k2}||_F = 0.31721`; `FV3` explicit `R_super` applications = `19,090`.
- **Joint `Base x Fiber` & Wikidata Bundle Invariants:** `FV4` `dof_exact_match = True` (`120 == 120` DOF/op, exact matched `35` sweeps), `FV4` commuting `max ||[A_i, A_j]||_F = 8.986e-16`, non-abelian `min_seed max ||[R_i, R_j]||_F = 5.57239`, `FV4` `max_unique_noun_clusters = 1` (zero parity confound!), `FV4` `max ||P_base||_2 = 0.950000`; `FV5` `max orth_split_err = 1.076e-14`, `max ||P_base||_2 = 0.950000`.
- **Full-Vocab Online Insertion Invariants (`FV6`, `V = 38,430`):** `max_anchor_drift = 0.0`, `max_inter_query_drift = 0.0`, `max_mdl_telescoping_err = 1.421e-13 < 1e-12`, `lyapunov_violations = 0`.
- **Wall-Clock Performance Targets (Strictly Separated from Deterministic Algebraic Gates):** Mean `38,430`-word `SparseDirectedCC` build = `8.096 s`; `FV6` whitened single-token median latency = `0.06826 ms` (`< 1 ms`: `True`); `FV6` direct `insert_online_sparse_directed_coherence_capital` amortized latency = `0.58925 ms/tok` (`< 1 ms`: `True`).
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 42911`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `cbc2d81019f2d04714f98816ecde27582df2f61078c777ae5ebbcc71b6218c39`.
- **Deterministic Algebraic Gates Passed:** `True` (`19/19`).

---

## 3. Preregistered Confirmatory Family (`m = 6`, Holm-Bonferroni `alpha = 0.05`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | 95% CI (t / NB for FV5) | W/T/L | Method | Primary `p` | Holm Adj `p` | Exact Sign `p` | Verdict |
|---|---|---:|---:|---|---:|---|---:|---:|---:|---|
| `FV1` | `FV1_FullVocab_HybridCurvedGauge_vs_TrueInterpKN3` | `+0.100139 +/- 0.018631` | `+0.1003 [+0.0464, +0.1295]` | `[+0.0914, +0.1089]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | **`1.1444e-05`** | `1.9073e-06` | **CONFIRMED** |
| `FV2` | `FV2_CurvedGauge_Rws_vs_StaticRw_Standalone` | `+0.007783 +/- 0.004351` | `+0.0070 [+0.0006, +0.0187]` | `[+0.0057, +0.0098]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | **`1.1444e-05`** | `1.9073e-06` | **CONFIRMED** |
| `FV3` | `FV3_UnsupervisedNPD_RSuper_vs_BestControl` | `+0.029460 +/- 0.012494` | `+0.0287 [+0.0070, +0.0638]` | `[+0.0236, +0.0353]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | **`1.1444e-05`** | `1.9073e-06` | **CONFIRMED** |
| `FV4` | `FV4_JointBaseFiber_vs_BestSingleFactorControl` | `+0.997000 +/- 0.006569` | `+1.0000 [+0.9800, +1.0000]` | `[+0.9939, +1.0001]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | **`1.1444e-05`** | `1.9073e-06` | **CONFIRMED** |
| `FV5` | `FV5_Wikidata_ZeroDevOverlap_FiberBundle_vs_RigidProcrustes` | `+0.063250 +/- 0.016547` | `+0.0616 [+0.0312, +0.0988]` | NB `[+0.0278, +0.0987]` | `20/0/0` | `nadeau_bengio` | `0.001418` | **`0.001418`** | `1.9073e-06` | **CONFIRMED** |
| `FV6` | `FV6_FullVocab_WhitenedOnlineInsert_vs_NaiveSpawn` | `+0.046503 +/- 0.026989` | `+0.0388 [+0.0117, +0.1062]` | `[+0.0339, +0.0591]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | **`1.1444e-05`** | `1.9073e-06` | **CONFIRMED** |

### Secondary Mechanistic & Ablation Contrasts (`m = 12` Strictly Distinct Tests, BH FDR `q = 0.05`)

| Secondary Contrast | Mean Diff +/- SD | Bootstrap 95% CI | W/T/L | Method | Raw `p` | BH `q` | Sig (`q<=0.05`) |
|---|---:|---|---:|---|---:|---:|---|
| `S1_FV1_HybridCurvedKN3_vs_TrueInterpKN4` | `+0.085682 +/- 0.026771` | `[+0.0733, +0.0962]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S2_FV1_HybridCurvedKN4_vs_TrueInterpKN4` | `+0.105410 +/- 0.018395` | `[+0.0969, +0.1127]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S3_FV2_HybridCurvedKN3_vs_HybridStaticRwKN3` | `+0.000916 +/- 0.000587` | `[+0.0007, +0.0012]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S4_FV2_HybridCurvedKN3_vs_HybridReqIKN3` | `+0.012536 +/- 0.002847` | `[+0.0113, +0.0137]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S5_FV2_HybridCurvedKN3_vs_HybridStaticAtlasKN3` | `+0.015023 +/- 0.003442` | `[+0.0135, +0.0165]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S6_FV3_UnsupervisedNPD_vs_FlatRecurrent` | `+0.210257 +/- 0.063918` | `[+0.1838, +0.2385]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S7_FV6_WhitenedUnrelaxed_vs_WhitenedNematicRelaxed` | `+0.027938 +/- 0.023134` | `[+0.0181, +0.0380]` | `17/0/3` | `wilcoxon` | `6.2943e-05` | `7.5531e-05` | `YES` |
| `S8_FV3_UnsupervisedNPD_vs_RandomBoundary` | `+0.149636 +/- 0.063281` | `[+0.1239, +0.1774]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |
| `S9_FV3_UnsupervisedNPD_vs_NPDNoRSuper` | `+0.015885 +/- 0.009948` | `[+0.0120, +0.0204]` | `19/0/1` | `wilcoxon` | `3.8147e-06` | `5.0863e-06` | `YES` |
| `S10_FV5_Wikidata_FiberBundle_vs_TransE` | `+0.125550 +/- 0.034428` | `[+0.1115, +0.1406]` | `20/0/0` | `nadeau_bengio` | `0.002096` | `0.002286` | `YES` |
| `S11_FV5_Wikidata_FiberBundle_vs_UnconstrainedRidge` | `-0.000087 +/- 0.004317` | `[-0.0020, +0.0017]` | `9/0/11` | `nadeau_bengio` | `0.984424` | `0.984424` | `NO` |
| `S12_FV6_FullVocab_WhitenedOnline_vs_NearestAnchor` | `+0.257090 +/- 0.071342` | `[+0.2272, +0.2882]` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `YES` |

---

## 4. Detailed Rung-by-Rung Breakdowns (`n = 20` Fresh Seeds)

### 4.1 `FV1` & `FV2` — Full-Vocabulary (`V = 38,430`) WikiText-2 `test` LM & Curved Gauge Connection `R_w(s)`

Evaluated on `100.0%` of continuation transitions across all `20/20` strictly article-disjoint held-out `wikitext-2-raw-v1` `test` chunks (`231,404` evaluated positions out of `231,466` total tokens; full vocabulary `V = 38,430` = `38,429` words + `<unk>`, exact probability normalization `max_err = 1.110e-15`). Analytical Chen-Goodman Ney-Essen discounts (train-only): `D2 = 0.70729`, `D3 = 0.84355`, `D4 = 0.92378`. Storage: continuous atlas = `4,919,040` floats, static `R_w` = `1,032,192` skew DOF, curved `R_{w, k}` = `3,525,984` skew DOF, exact KN archive = `609,495` bigrams / `1,375,793` trigrams / `1,764,201` 4-grams.

| Full-Vocab Arm (`V = 38,430`, Token-Weighted WikiText-2 `test`) | NLL (nats) | PPL | Top-1 | Top-5 | MRR |
|---|---:|---:|---:|---:|---:|
| Pure-Physics Curved `R_w(s)` + TRUE `KN-4` (SM-Gated) | **`5.588742`** | **`267.399`** | **`0.195671`** | **`0.386368`** | **`0.285582`** |
| TRUE Interpolated Continuation `KN-4` | `5.693481` | `296.925` | `0.191980` | `0.381398` | `0.281712` |
| Pure-Physics Curved `R_w(s)` + TRUE `KN-3` (SM-Gated, FV1 Intact) | `5.608912` | `272.847` | `0.192451` | `0.382638` | `0.282090` |
| Pure-Physics Curved `R_w(s)` + TRUE `KN-3` (Fixed `w=0.22`) | **`5.607601`** | **`272.490`** | `0.192248` | `0.382098` | `0.281825` |
| Flat Word-Only `Static R_w` + TRUE `KN-3` (SM-Gated) | `5.609854` | `273.104` | `0.192330` | `0.382353` | `0.281965` |
| Identity Connection `R = I` + TRUE `KN-3` (SM-Gated) | `5.621540` | `276.315` | `0.192404` | `0.381977` | `0.281850` |
| StaticAtlas (`w=0.20` val-tuned) + TRUE `KN-3` | `5.623920` | `276.973` | `0.192045` | `0.381549` | `0.281547` |
| TRUE Interpolated Continuation `KN-3` (FV1 Primary Control) | `5.708399` | `301.388` | `0.189625` | `0.378693` | `0.278968` |
| Standalone Pure Continuous Curved `R_w(s)` (`K=4`) | `6.276386` | `531.863` | `0.132150` | `0.275924` | `0.205156` |
| Standalone Pure Continuous Flat `Static R_w` (`K=1`) | `6.284451` | `536.170` | `0.130819` | `0.274118` | `0.203675` |
| Standalone StaticAtlas (`U_out` only) | `6.428920` | `619.505` | `0.109358` | `0.241482` | `0.180044` |
| Standalone Identity Connection `R = I` | `6.536317` | `689.741` | `0.098347` | `0.243237` | `0.172025` |
| Unigram Prior | `6.861589` | `954.883` | `—` | `—` | `—` |

- **Honest `FV1` & `FV2` Attribution:** Across `20/20` strictly article-disjoint `test` chunks, `Hybrid_Curved_Rws_KN3_SM` achieves `272.847` PPL vs `301.388` PPL for `TRUE_Interp_KN3` (`-28.541` PPL) and `296.925` PPL for `TRUE_Interp_KN4` (`-24.078` PPL); coupling with `TRUE_Interp_KN4` reaches `267.399` PPL. Paired vs `TRUE_Interp_KN3` on rank metrics: Top-1 diff = `+0.002912` (`15/0/5`, Wilcoxon `p = 0.004221`), MRR diff = `+0.003193` (`16/0/4`, `p = 4.8256e-04`). On `d427 D5` (`R_w(s)` vs `R = I` and `Static R_w` inside the `KN-3` hybrid): `Curved R_w(s) + KN3` vs `R = I + KN3` (`S4`) = `+0.012536` nats (`20/0/0`, BH `q = 2.8610e-06`); `Curved R_w(s) + KN3` vs `Static R_w + KN3` (`S3`) = `+0.000916` nats (`20/0/0`, BH `q = 2.8610e-06`); `Curved R_w(s) + KN3` vs val-tuned `StaticAtlas + KN3` (`S5`) = `+0.015023` nats (`20/0/0`, BH `q = 2.8610e-06`). Mean within-word gauge curvature `||R_{w, k1} - R_{w, k2}||_F = 0.31721`.

### 4.2 `FV3` — Unsupervised Coherence-Dip / SM-Surprise `NPD` `R_super` Folding on Real `5–30` Token WikiText-2 Dependencies

Evaluated on `4,970` objective real WikiText-2 `test` long-range (`5–30` token) trigram-blind content dependencies across `20/20` chunks (mean folded span length = `6.29` tokens, total `R_super` applications = `19,090`, `RandomBoundary` fold-rate match ratio = `1.0000`).

| Arm (`FV3` Real `5–30` Token Long-Range WikiText-2 `test` Dependencies) | Mean NLL +/- SD | Mean MRR +/- SD | Mean Median-Rank |
|---|---:|---:|---:|
| `Unsupervised_NPD_RSuper` (Intact: `h_pre @ R_super` + salient `z_super`) | `10.1180 +/- 0.3985` | `0.0025 +/- 0.0009` | `1890.1` |
| `NPD_NoRSuper` (`R_super = I` ablation, isolating `R_super`) | `10.1339 +/- 0.3965` | `0.0025 +/- 0.0009` | `1894.9` |
| `SpanDeletion` (drops `R_super` and `z_super`, `h_pre` only) | `10.1474 +/- 0.3980` | `0.0025 +/- 0.0010` | `1912.0` |
| `RandomBoundary_RSuper` (exact fold-rate & span-length matched) | `10.2676 +/- 0.4136` | `0.0023 +/- 0.0009` | `1972.1` |
| `Flat_Recurrent` (no folding, exponential span decay) | `10.3282 +/- 0.4165` | `0.0023 +/- 0.0010` | `2026.9` |

### 4.3 `FV4` — Joint `Base x Fiber` Benchmark (Many-to-One Synonym Collapse x Non-Commutative `O(16)`, Zero Parity Confound)

All arms trained at **exact matched `35` sweeps** (`120 == 120` DOF/op between `O(16)` and lifted `SO(2)^{120}`). Zero `d427 m6` parity confound verified: mean `|corr(x%2, kind)| = 0.0633`, unsupervised Organ 1 `unique_noun_clusters = 1` across all 20 seeds. Held-out unseen-synonym category grounding cosine: `Contractive_Base` = `0.9646 +/- 0.0154` vs `Rigid_O(16)` = `0.4025 +/- 0.0626`.

| Arm (`FV4` Held-Out Unseen-Synonym Minimal Pairs) | Joint 4-Role Pair Exact | Emb MinPair Exact | Main-Clause Exact | 4-Role Acc |
|---|---:|---:|---:|---:|
| `FiberBundle` (Contractive Base `P_base` x Non-Abelian `O(16)`) | `0.9985 +/- 0.0049` | `0.9990 +/- 0.0045` | `0.9992 +/- 0.0024` | `0.9997 +/- 0.0011` |
| `Base + DOFMatched_SO(2)^120` (120 DOF/op, 35 sweeps) | `0.0000 +/- 0.0000` | `0.0000 +/- 0.0000` | `1.0000 +/- 0.0000` | `0.7179 +/- 0.0118` |
| `Rigid_O(16)_Only` (no contractive base, 35 sweeps) | `0.0015 +/- 0.0049` | `0.0250 +/- 0.0302` | `0.1472 +/- 0.0634` | `0.3684 +/- 0.0550` |
| `Base_Only_Contractive` (no non-abelian fiber) | `0.0000 +/- 0.0000` | `0.0000 +/- 0.0000` | `0.0415 +/- 0.0157` | `0.3297 +/- 0.0144` |

### 4.4 `FV5` — Frozen Real Wikidata `Z_math` (Strictly Zero-Dev-Overlap 20-Split + Canonical `fresh_test`)

Every confirmatory test entity in the 20 repeated splits is drawn strictly from `fresh_test` (`0` dev `val+test` entities in test; realized `n_test / n_cal = 0.3960`, while primary `p_NB` uses the conservative `test_frac = 0.50` variance correction). DOF accounting per relation: `FiberBundle` = `3,192`, `Rigid_O(64)` = `2,016`, `Unconstrained_Ridge` = `4,096`.

| Arm (`FV5` Real Wikidata `Z_math`, 10 Chains) | Zero-Dev-Overlap 20-Split Unweighted | 20-Split Query-Weighted | Canonical `fresh_test` Unweighted | Canonical Query-Weighted |
|---|---:|---:|---:|---:|
| `FiberBundle` (`B_48 + O(16)`) | `0.6497 +/- 0.0327` | `0.6262 +/- 0.0426` | `0.5933` | `0.5297` |
| `Rigid_O(64)_Procrustes` (Primary Control) | `0.5865 +/- 0.0263` | `0.5572 +/- 0.0319` | `0.5258` | `0.4819` |
| `Base_Only_Contractive` (`gamma_f = 0`) | `0.6502 +/- 0.0331` | `0.6272 +/- 0.0429` | `0.5938` | `0.5316` |
| `Unconstrained_Ridge` | `0.6498 +/- 0.0328` | `0.6239 +/- 0.0437` | `0.5920` | `0.5245` |
| `Additive_TransE` | `0.5242 +/- 0.0163` | `0.5376 +/- 0.0166` | `0.5317` | `0.5380` |
| `Identity_Baseline` | `0.5245 +/- 0.0168` | `0.5367 +/- 0.0168` | `0.5292` | `0.5344` |
| `Permuted_Edge_FiberBundle` | `0.5005 +/- 0.0275` | `0.4980 +/- 0.0261` | `0.4625` | `0.4718` |
| `Z_NULL_Haar` | `0.4942 +/- 0.0135` | `0.5011 +/- 0.0150` | `0.5160` | `0.5237` |
| `Constant_Prior` | `0.5000 +/- 0.0000` | `0.5000 +/- 0.0000` | `0.5000` | `0.5000` |

- **Honest `FV5` Mechanism & Fragility Disclosure (`d427 M1/M2`):** On frozen Wikidata `Z_math` (purely many-to-one hub relations), `FiberBundle - Base_Only` averages `-0.000437` across 20 splits (canonical McNemar `p = 0.864166`), confirming that on this hub-routed KG the improvement over `Rigid_O(64)` comes from the contractive base while the isometric fiber is near-inert (motivating `FV4`'s joint `Base x Fiber` demonstration). `FiberBundle` is **statistically indistinguishable from** `Unconstrained_Ridge` (`20`-split diff = `-0.000087`, `p_NB = 0.984424`; canonical McNemar `p = 0.709323`) with `22.1%` fewer relation parameters (`3,192` vs `4,096`). Canonical chain concentration: `P495` chains mean diff = `+0.1588` vs non-`P495` chains = `+0.0067`; Canonical `fresh_test` cluster bootstrap 95% CIs (`FB - Proc`): entity (`n=830`) `[+0.0250, +0.1103]`, hub (`n=33`) `[+0.0000, +0.1377]`, two-way hub+tail `[-0.0503, +0.1838]`. Order disambiguation (`n = 574`): `FB = 0.7091` vs `shuffled_query_null = 0.7265` (paired McNemar `p = 0.386573`).

### 4.5 `FV6` — `< 1 ms` Zero-Drift Full-Vocab (`V = 38,430`) Online Unseen OOV Insertion

Inserts `M = 64` genuine unseen WikiText-2 `test` OOV words per seed (`3,639` held-out later-occurrence contextual retrieval queries total across 20 seeds) directly into the frozen `38,430`-word `SparseDirectedCoherenceCapitalBath`. Reports BOTH unrelaxed `P_0 = (C_freq + eps0 I)^{-1}` whitening AND nematic-relaxed whitening (`d427 D4`), alongside direct read-only `insert_online_sparse_directed_coherence_capital`.

| Arm (`FV6` Real Unseen WikiText-2 `test` OOV Words at `V = 38,430`) | Mean Top-1 +/- SD | Mean Top-5 +/- SD | Mean MRR +/- SD |
|---|---:|---:|---:|
| `Whitened_Cfreq_Unrelaxed` (`P_0` whitening, `nematic=0`, FV6 Intact) | `0.3825 +/- 0.0882` | `0.6137 +/- 0.0757` | `0.4969 +/- 0.0776` |
| `Whitened_Cfreq_NematicRelaxed` (`P_0` + frozen-bath nematic) | `0.3549 +/- 0.0820` | `0.5838 +/- 0.0677` | `0.4689 +/- 0.0720` |
| `Direct_SparseCC_FrozenBath` (`insert_online_sparse_directed_coherence_capital`, PMI q) | `0.3218 +/- 0.0702` | `0.5923 +/- 0.0756` | `0.4509 +/- 0.0655` |
| `Direct_SparseCC_FrozenBath` (raw q) | `0.2732 +/- 0.0763` | `0.5661 +/- 0.0802` | `0.4115 +/- 0.0686` |
| `NaiveSpawn_Unwhitened` (FV6 Primary Control) | `0.3326 +/- 0.0864` | `0.5690 +/- 0.0854` | `0.4503 +/- 0.0771` |
| `NearestAnchor_Unwhitened` (nearest vocab anchor snap) | `0.1436 +/- 0.0338` | `0.3018 +/- 0.0541` | `0.2398 +/- 0.0376` |
| `Random_OOV_Null` | `0.0132 +/- 0.0110` | `0.0825 +/- 0.0380` | `0.0740 +/- 0.0172` |

- **Zero-Drift, Nematic-Relaxation (`d427 D4`) & Latency Receipts:** `Whitened_Cfreq_Unrelaxed` vs `Whitened_Cfreq_NematicRelaxed` (`S7`) = `+0.027938` MRR (`17/0/3`, BH `q = 7.5531e-05`); `max_anchor_drift = 0.0` across all `38,430` frozen vocabulary rows, `max_inter_query_drift = 0.0`, `max_mdl_telescoping_err = 1.421e-13`, median single-token whitened latency = `0.06826 ms`, direct `insert_online_sparse_directed_coherence_capital` amortized latency = `0.58925 ms/tok`.

