# Independent Hostile-Yet-Fair Adversarial Audit: `d429_organ4c_fullvocab_50k_lm`

**Target Study:** `d429_organ4c_fullvocab_50k_lm` (Organ 4C: Full-Vocabulary `V = 38,430` Zero-NN Curved Fiber-Bundle Language Engine)  
**Canonical Repo / Commit:** `coherence-lattice/foundation @ eb7ee333a507a3209631978f7c0937da48450ad2` (pre-fresh lock commit `98e93c8b2`, fresh run commit `3d79093f2`, merge `273547d67`)  
**Audit Mode:** Strictly read-only on all git repositories; zero-prior-context (`reviews/opus46_r1_review.md` and `reviews/opus46_r1_diagnostics.json` unread until AFTER full source-code inspection, cryptographic/statistical recomputation, and live read-only empirical falsification probes 1A, 1B, 2, 2B, 3, 3B, 4, 5, 6, 6B).

---

## Executive Verdict

### **Verdict: `MAJOR_ISSUES`**

| Severity | Count | Summary |
|---|---:|---|
| **BLOCKING (`B`)** | **3** | `B1` (`FV6` collapses `43x–67x` under real full-vocab `38,494`-way retrieval; `NaiveSpawn` beats it `39x–58x`; `Direct_SparseCC` is null/loses), `B2` (`FV2` & `S3` curved `R_w(s)` completely reverse sign under val-tuned `lam_stat=2` with `3.4x` fewer DOF OR DOF-matched flat `K_op=1749`, and random sectors reproduce `40–75%` of the gain), `B3` (`FV3` suffers a severe `W_in` vs `U_out` fiber mismatch so every arm loses `-0.25..-0.47` nats to zero-recurrence `u_a[t-1]`, loses `-0.12..-0.18` nats to a trivial salient EMA, excludes its strongest control `NPD_NoRSuper` on `19/20` seeds from `BestControl`, and `R_const` captures `73–100%` of `S9`) |
| **MAJOR (`M`)** | **4** | `M1` (`FV1` untuned single-discount KN inflates gap by `33–48%` vs 3-discount Modified KN, `40%` achievable with zero geometry via `0.90*log(P_kn3)+0.10*log_uni`, `83%` bundled in `StaticAtlas+KN3`), `M2` (`FV5` `D10` Nadeau–Bengio "conservative" proof is mathematically wrong under fixed-base 50/50 `fresh_test` splits with `50.1%` test / `80.3%` cal overlap + `33` shared hubs; canonical query-weighted `FiberBundle = 0.5297` loses to `Identity_Baseline = 0.5344` and `TransE = 0.5380` without prose disclosure), `M3` (`FV4` leaks `test_nouns` into `41–48%` of supervised `cal_d0 -> cal_fit` sentences contradicting `D7`, and `SO(2)^120` is an algebraic tautology `max_swap_state_diff ~ 2e-16` due to `Z_tok[OP1]=Z_tok[OP2]=0`), `M4` (`REPORT_ADDENDUM.md` `D6/D13` & `DESIGN 11.402` misreport `781` eligible test OOVs instead of the actual `1,449` in `results_d429.json`, plus non-independent cross-seed OOV reuse in `FV6`) |
| **MINOR (`m`)** | **6** | `m1` (ephemeral worktree path hardcoded in `PREREG_LOCK.json:291`), `m2` (`FV1`/`FV2` DOF accounting omits `R_glob`, `R_glob_sec`, fallback `R_stat`, and per-seed `n_curv_cells_fit` variance), `m3` (`P_kn3c = P_kn2c` aliasing & raw-count vs continuation-count KN discounts), `m4` (`<unk>` excluded from `K_op=512` despite 25,438 occurrences), `m5` (overstatement in `DESIGN 11.402` / `RESULTS.md` / `LEDGER.md`), `m6` (dead variable `hv` in `d429_tasks.py:517` & unused re-exports in `d429_engine.py`) |

**Fair Calibration of What IS Genuine (Why `MAJOR_ISSUES`, Not `REJECT`):**
1. **Zero Fabrication / Clean Provenance / Genuine Zero-NN Code:** Cryptographic SHA-256 locking (`24/24` exact match), pre-fresh commit ordering (`PREREG_LOCK` `10:25:10Z` -> commit `98e93c8b2` `10:25:56Z` -> fresh run finished `10:44:54Z` after `1104.51s`), zero git diff on all locked files from `98e93c8b2..eb7ee333a`, zero bare `ast.Assert`s and zero forbidden AI/ML/graph-search/pickle imports across all `12` executed `.py` files, bit-exact `python3 == python3 -O` parity (`cbc2d810…`), and `0.00e+00` raw-to-table arithmetic error between `results_d429.json` and `REPORT.md` are **all independently verified clean**.
2. **`FV1`'s Core Full-Vocab Hybrid LM Gain Is Scientifically Real:** Even after stripping away `<unk>` target positions (`+0.0969` nats vs `+0.0941` with `<unk>` on chunk 0), replacing log-linear product-of-experts with standard linear probability mixing (`253.97` vs `280.11` PPL on chunk 0), and upgrading the baseline to full 3-discount Chen–Goodman **Modified Kneser-Ney (`MKN-3 = 291.882` PPL, `MKN-4 = 285.300` PPL across all 20 chunks)**, the zero-NN `SparseDirectedCoherenceCapital` + `KN-3`/`KN-4` hybrid (`272.847` / `267.399` PPL) genuinely beats `MKN-3` and `MKN-4` by **`-19.0` PPL / `-17.9` PPL**!
3. **Why `PASS (6/6 CONFIRMED)` Cannot Stand:** Three of the six primary rungs (`FV2`, `FV3`, `FV6`) collapse or completely reverse sign under elementary, fair read-only falsification controls (`B1–B3`), while `FV1`, `FV4`, and `FV5` have substantive methodological, statistical, and disclosure defects (`M1–M4`) that `claude-opus-4-6 --effort max` missed completely because it ran no live code and committed 15+ factual hallucinations.

---

## 1. Independent Arithmetic, Statistics, AST & Provenance Verification Table

All values below were recomputed directly from raw `results_d429.json` per-seed arm fields (never trusting `audit_extract.json` or `r["contrasts"]`), raw `PREREG_LOCK.json`, git history, and raw `.py` ASTs.

### 1.1 Cryptographic Lock, Git Provenance & AST Hygiene

| Check | Recomputed Value | Reported Value | Status |
|---|---|---|---|
| `PREREG_LOCK.json` SHA-256 | `321b50e55cec93aac88924e3b311f8613606a05597a3405f7d0b06d291f7e5c2` | Matches `REPORT.md:24` | **EXACT MATCH** |
| `results_d429.json` SHA-256 | `b59d269a1431f6f6e5423eb74c336a4c68ed73fd9b0340249f0566fa70b4a7cd` | Matches `REPORT.md:26` | **EXACT MATCH** |
| `audit_extract.json` SHA-256 | `fe3dba846ee2f3580c1769e7b4fc2c33a8809726535740895c26a318f72caad9` | Matches `REPORT.md:26` | **EXACT MATCH** |
| All 24 locked files SHA-256 | `24/24` exact match (`7` d429 + `5` ext + `9` data + `3` dev) | `24/24 ALL MATCH` | **MATCH** (see `m1` worktree path fragility) |
| Git diff `98e93c8b2..eb7ee333a` on locked files & `d425_data.py` | Empty (`""`) | Empty | **VERIFIED** |
| Temporal lock ordering (UTC) | dev `09:35:23Z` -> lock `10:25:10Z` -> git `98e93c8b2` `10:25:56Z` -> fresh start `~10:26:30Z` -> fresh end `10:44:54Z` (`1104.51s`) -> parity `10:49:58Z` -> git `3d79093f2` `11:14:58Z` | Pre-fresh lock verified | **VERIFIED** |
| Independent AST audit (all 12 executed `.py`) | `0` bare `ast.Assert`, `0` forbidden AI/ML/graph-search/pickle imports or calls | `0` bare asserts, `pure_physics_ast_clean = True` | **VERIFIED** |
| `FV6` eligible test OOV count | **`1,449`** (`1,098 = 75.78%` `train==0`, `351 = 24.22%` hapax) | `results_d429.json`: `1,449`; **`REPORT_ADDENDUM.md:57,76` & `DESIGN 11.402`: `781` (`601 = 76.95%` / `180 = 23.05%`)** | **MISMATCH (`M4`)** |

### 1.2 Primary Confirmatory Family (`m = 6`, Holm–Bonferroni `alpha = 0.05`)

| Rung | Contrast | Recomputed Mean ± SD | Reported Mean ± SD | W/T/L | Recomputed Primary `p` | Recomputed Holm Adj `p` | Reported Holm Adj `p` | Arithmetic Status | Scientific Status |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| `FV1` | `HybridCurvedGauge_vs_TrueInterpKN3` | `+0.100139 ± 0.018631` | `+0.100139 ± 0.018631` | `20/0/0` | `1.907349e-06` (exact DP Wilc) | `1.144409e-05` | `1.1444e-05` | **EXACT (`0.00e+00`)** | Real, overstated (`M1`) |
| `FV2` | `CurvedGauge_Rws_vs_StaticRw_Standalone` | `+0.007783 ± 0.004351` | `+0.007783 ± 0.004351` | `20/0/0` | `1.907349e-06` (exact DP Wilc) | `1.144409e-05` | `1.1444e-05` | **EXACT (`0.00e+00`)** | **REFUTED (`B2`)** |
| `FV3` | `UnsupervisedNPD_RSuper_vs_BestControl` | `+0.029460 ± 0.012494` | `+0.029460 ± 0.012494` | `20/0/0` | `1.907349e-06` (exact DP Wilc) | `1.144409e-05` | `1.1444e-05` | **EXACT (`0.00e+00`)** | **REFUTED (`B3`)** |
| `FV4` | `JointBaseFiber_vs_BestSingleFactorControl` | `+0.997000 ± 0.006569` | `+0.997000 ± 0.006569` | `20/0/0` | `1.907349e-06` (exact DP Wilc) | `1.144409e-05` | `1.1444e-05` | **EXACT (`0.00e+00`)** | Leak + Tautology (`M3`) |
| `FV5` | `Wikidata_ZeroDevOverlap_FB_vs_Proc` | `+0.063250 ± 0.016547` | `+0.063250 ± 0.016547` | `20/0/0` | `1.418204e-03` (NB `tf=0.50`) | `1.418204e-03` | `0.001418` | **EXACT (`0.00e+00`)** | NB & Canonical flaw (`M2`) |
| `FV6` | `FullVocab_WhitenedOnlineInsert_vs_NaiveSpawn` | `+0.046503 ± 0.026989` | `+0.046503 ± 0.026989` | `20/0/0` | `1.907349e-06` (exact DP Wilc) | `1.144409e-05` | `1.1444e-05` | **EXACT (`0.00e+00`)** | **REFUTED (`B1`)** |

### 1.3 Secondary Family (`m = 12`, BH-FDR `q = 0.05`) & Canonical `FV5` McNemar

| ID | Contrast | Recomputed Mean | W/T/L | Method | Recomputed Raw `p` | Recomputed BH `q` | Reported BH `q` | Status |
|---|---|---:|---:|---|---:|---:|---:|---|
| `S1` | `HybridCurvedKN3_vs_TrueInterpKN4` | `+0.085682` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT |
| `S2` | `HybridCurvedKN4_vs_TrueInterpKN4` | `+0.105410` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT |
| `S3` | `HybridCurvedKN3_vs_HybridStaticRwKN3` | `+0.000916` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT (reverses in `B2`) |
| `S4` | `HybridCurvedKN3_vs_HybridReqIKN3` | `+0.012536` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT |
| `S5` | `HybridCurvedKN3_vs_HybridStaticAtlasKN3` | `+0.015023` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT |
| `S6` | `UnsupervisedNPD_vs_FlatRecurrent` | `+0.210257` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT (broken in `B3`) |
| `S7` | `WhitenedUnrelaxed_vs_NematicRelaxed` | `+0.027938` | `17/0/3` | `wilcoxon` | `6.2943e-05` | `7.5531e-05` | `7.5531e-05` | EXACT (nematic hurts) |
| `S8` | `UnsupervisedNPD_vs_RandomBoundary` | `+0.149636` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT (broken in `B3`) |
| `S9` | `UnsupervisedNPD_vs_NPDNoRSuper` | `+0.015885` | `19/0/1` | `wilcoxon` | `3.8147e-06` | `5.0863e-06` | `5.0863e-06` | EXACT (omitted from `BestControl`!) |
| `S10` | `Wikidata_FiberBundle_vs_TransE` | `+0.125550` | `20/0/0` | `nadeau_bengio` | `2.0955e-03` | `2.2860e-03` | `2.2860e-03` | EXACT |
| `S11` | `Wikidata_FiberBundle_vs_UnconstrainedRidge` | `-0.000087` | `9/0/11` | `nadeau_bengio` | `9.8442e-01` | `9.8442e-01` | `9.8442e-01` | EXACT (`NO`, `11/12` sig) |
| `S12` | `WhitenedOnline_vs_NearestAnchor` | `+0.257090` | `20/0/0` | `wilcoxon` | `1.9073e-06` | `2.8610e-06` | `2.8610e-06` | EXACT (64-way only) |

- **Token-Weighted `FV1` Table (`231,404` eval positions / `231,466` tokens):** `max_abs_diff = 0.00e+00` across all 12 arms.
- **Canonical `FV5` Exact McNemar (`scipy.stats.binomtest`):**
  - `FB vs Proc` (`b=881, c=611`): `2.892677e-12` (diff `2.5e-24`, **EXACT**)
  - `FB vs TransE` (`b=1047, c=801`): `1.147431e-08` (**EXACT**)
  - `FB vs Ridge` (`b=60, c=55`): `0.709323` (**EXACT**)
  - `FB vs Base_Only` (`b=16, c=18`): `0.864166` (**EXACT**)
  - `OrderDisamb vs ShuffledNull` (`b=49, c=59`): `0.386573` (**EXACT**)
- **20-Split `FV5` `FB - Base_Only`:** exact mean `-0.0004375`, SD `0.001390`, W/T/L `7/1/12` (**EXACT**).

---

## 2. BLOCKING Findings (`B1`–`B3`)

### `B1` — `FV6` Full-Vocabulary Online Insertion Collapses `43×–67×` Under True Full-Vocab (`38,494`-Way) Retrieval, While `NaiveSpawn` Beats It `39×–58×` (`d429_tasks.py:1769-1805`, `d429_engine.py:974-1108`)

1. **Undisclosed 64-Way OOV-Only Evaluation:** `REPORT.md:133-147` and `DESIGN 11.402:39332` present `FV6` as `"< 1 ms Zero-Drift Full-Vocab (V = 38,430) Online Unseen OOV Insertion"` achieving `MRR = 0.4969` (`+0.0465` over `NaiveSpawn_Unwhitened`). Inspecting `d429_tasks.py:1783-1784` reveals that `FV6` **never retrieves against the `38,430`-word frozen vocabulary**:
   ```python
   sc = (Ub @ qr) + (Wb @ ql)   # Ub, Wb have shape (M, d) = (64, 64), NOT (38494, 64)!
   rank = int(np.sum(sc > sc[oi]))
   ```
   Retrieval is strictly **64-way among the 64 inserted OOVs** (hence `Random_OOV_Null` gets `Top-1 = 0.0132 ≈ 1/64` and `MRR = 0.0740 ≈ H_64/64`). Nowhere in `REPORT.md`, `REPORT_ADDENDUM.md`, or `DESIGN 11.402` is this 64-way-only restriction disclosed.
2. **Catastrophic `43×–67×` Out-of-Distribution Collapse Against the Full `38,494`-Word Vocabulary (Live Probes 6 & 6B):**
   `SparseWhitenedBathInserter` (`d429_engine.py:1010-1047`) applies `P_0 = (C_freq + 0.005 I)^{-1}` **only** to the 64 inserted OOV embeddings while leaving all `38,430` frozen bath rows (`U_out`, `W_in`) and context queries (`ql`, `qr`) unwhitened. Multiplying by `P_0` amplifies the smallest-eigenvalue directions of `C_freq` by `~200×`, pushing every inserted OOV vector **orthogonal to the dominant spectrum of the `38,430`-word bath**. Ranking the exact same `FV6` queries against all `38,430 + 64 = 38,494` vocabulary vectors yields a catastrophic collapse:

   | Seed | Arm | 64-Way OOV-Only (Top-1 / Top-5 / MRR) | **True Full-Vocab `38,494`-Way (Top-1 / Top-5 / MRR)** | Collapse Factor |
   |---|---|---:|---:|---:|
   | `42911` | **`Whitened_Cfreq_Unrelaxed` (FV6 Intact)** | `0.4695 / 0.6585 / 0.5654` | **`0.0122 / 0.0122 / 0.0131`** | **`43.2×` COLLAPSE** |
   | `42911` | `NaiveSpawn_Unwhitened` (Control) | `0.4268 / 0.6098 / 0.5247` | **`0.4207 / 0.5976 / 0.5131`** | `1.02×` (`39.2×` BETTER than Intact!) |
   | `42913` | **`Whitened_Cfreq_Unrelaxed` (FV6 Intact)** | `0.2599 / 0.5141 / 0.3914` | **`0.0056 / 0.0056 / 0.0058`** | **`67.5×` COLLAPSE** |
   | `42913` | `Whitened_Cfreq_NematicRelaxed` | `0.2034 / 0.4859 / 0.3376` | **`0.0056 / 0.0056 / 0.0058`** | **`58.2×` COLLAPSE** |
   | `42913` | `Direct_SparseCC_FrozenBath (PMIq)` | `0.3051 / 0.5254 / 0.4172` | `0.0226 / 0.0734 / 0.0459` | `9.1×` collapse |
   | `42913` | `Direct_SparseCC_FrozenBath (rawq)` | `0.2373 / 0.4633 / 0.3610` | `0.0169 / 0.0339 / 0.0300` | `12.0×` collapse |
   | `42913` | `NaiveSpawn_Unwhitened` (Control) | `0.2090 / 0.5028 / 0.3506` | **`0.2090 / 0.4802 / 0.3344`** | `1.05×` (`57.7×` BETTER than Intact!) |

3. **`insert_online_sparse_directed_coherence_capital` Fails Against `NaiveSpawn` & Nematic Relaxation Hurts:**
   Across all 20 fresh seeds in `results_d429.json`, the actual Organ 4C Coherence Capital inserter (`Direct_SparseCC_FrozenBath`, `0.589 ms/tok`) is statistically indistinguishable from `NaiveSpawn_Unwhitened` even with PMI queries (`+0.000514` MRR, `9/0/11`, exact Wilcoxon `p = 0.9854`) and **significantly loses** with raw queries (`-0.038869` MRR, `3/0/17`, `p = 2.33e-3`). Meanwhile, enabling nematic relaxation on `SparseWhitenedBathInserter` (`S7`) **significantly degrades** MRR (`-0.027938`, `3/0/17` wins for relaxation, `q = 7.55e-5`). The winning arm (`Whitened_Cfreq_Unrelaxed`, `nematic_steps = 0`) is merely a one-line linear multiply `P_0 @ pull` + L2-normalize that destroys full-vocab alignment!
4. **Tautological Zero-Drift & Lyapunov Gates (`d429_engine.py:997-1095`):**
   - `max_anchor_drift = 0.0` and `max_inter_query_drift = 0.0` are algebraically tautological because `U_out`, `W_in`, `P0_u`, `P0_w` are `write=False` and never touched by `insert_single_sparse` (which updates `self.P_sm` only as unused side-telemetry for `mdl_telescoping_error`, never affecting `u_q`/`w_q`).
   - `lyapunov_violations = 0` is tautological both because the intact arm runs `nematic_steps = 0` (`return z, 0`, line 1049) and because the relaxed arm's backtracking loop (`if ec <= e_cur`, line 1071) rejects any non-decreasing step by construction.

---

### `B2` — `FV2` and `S3` Curved Connection `R_w(s)` Superiority Completely Reverses Sign Under Matched Regularization OR Matched DOF, and `40–75%` of the Claimed Gain Is Reproduced by Random Noise Sectors (`d429_engine.py:416-518`, `d429_tasks.py:345-395`)

`d429` claims `FV2` (`+0.007783` nats standalone, `20/0/0`) and `S3` (`+0.000916` nats inside `KN-3`, `20/0/0`) establish that curved context-dependent connections `R_{w, k}` beat flat word-only `Static R_w` and "close `d427 D5`." Live Probes 1B, 2, and 2B expose **three fatal confounds**:

1. **Two-Stage Shrinkage Confound (`40–75%` Reproduced by Random Sectors):**
   In `fit_curved_gauge_connections` (`d429_engine.py:484, 492`):
   - `R_stat[w] = Procrustes(M_w + 35.0 * R_glob)` (heavily shrunk toward `R_glob` with `lam_stat = 35.0`),
   - `R_curv[w, k] = Procrustes(M_{w, k} + 55.0 * R_stat[w])` (shrunk toward `R_stat[w]`, **re-adding** `w`'s own statistics on top of `R_stat[w]` and weakening the over-strong `lam_stat = 35` bias toward `R_glob`!).
   Replacing the `s_long` spectral orthant partition with a **100% uniform random 4-way sector assignment (`rand_sec`, zero context information!)** still beats `Static R_w (lam=35)` on **5/5 disjoint test chunks** by `+0.00273` to `+0.00460` nats (`33–75%` of `FV2`'s entire claimed gain!).
2. **Over-Regularized `Static R_w` Baseline (`lam_stat = 35.0` vs Validation-Tuned `lam_stat = 2.0`, `3.4×` Fewer Parameters):**
   Tuning `lam_stat` for flat `Static R_w` (`K_op = 512`, `1.03M` DOF — `3.4×` fewer parameters than `Curved R_w(s)` and **zero curvature!**) strictly on WikiText-2 `validation` (`val_chunks_20[:4]`) shows monotone improvement from `lam_stat = 35.0` (`6.2797`) down to **`lam_stat = 2.0` (`6.2581`)**. On **5/5 held-out disjoint test chunks**, `Static R_w (lam_stat = 2.0)` **crushes `Curved R_w(s)` by `-0.00805` to `-0.02213` nats (mean `-0.01480` nats, ~`8` PPL better!)** AND beats `Curved R_w(s)` inside the `KN-3` hybrid (`5.783326` vs `5.783914` on chunk 2, **reversing `S3`**)!
3. **Unmatched `3.4×` Parameter Budget (`3.53M` vs `1.03M` Skew DOF):**
   `Curved R_w(s)` fits `1,742–1,751` `O(d)` matrices (`3.53M` DOF) plus `4` global sector matrices, whereas `Static R_w` is capped at `512` matrices (`1.03M` DOF). Giving flat word-only `Static R_w` (`K = 1`, **zero curvature!**) the exact same parameter budget (`K_op = 1,749` at identical `lam_stat = 35.0`) **crushes `Curved R_w(s)` on 5/5 disjoint test chunks by `-0.00619` to `-0.01799` nats (mean `-0.01140` nats)** AND beats `Curved R_w(s)` inside `KN-3` on both chunk 0 (`5.5404` vs `5.5411`, `-0.00065` nats) and chunk 2 (`5.783568` vs `5.783914`, `-0.00035` nats, **reversing `S3`**)!

| Disjoint Test Chunk (Seed `42911` Bath) | `Curved R_w(s)` (`K_op=512, K=4`, `3.53M` DOF) | `Random-Sector` (`K_op=512, K=4`, noise!) | `Static R_w (lam=35)` (`d429` ctrl, `1.03M` DOF) | **`Static R_w (val lam=2)` (`1.03M` DOF, `3.4×` fewer!)** | **`DOF-Matched Flat R_w` (`K_op=1749, lam=35`, `3.53M` DOF)** |
|---|---:|---:|---:|---:|---:|
| Chunk 0 | `6.25946` | `6.26612` (`+0.00391` over `stat35`) | `6.27003` | **`6.24403` (`-0.01543` vs `curv`!)** | **`6.24457` (`-0.01489` vs `curv`!)** |
| Chunk 4 | `6.30028` | `6.30786` (`+0.00460` over `stat35`) | `6.31246` | **`6.27815` (`-0.02213` vs `curv`!)** | **`6.29409` (`-0.00619` vs `curv`!)** |
| Chunk 8 | `6.36707` | `6.37138` (`+0.00354` over `stat35`) | `6.37492` | **`6.35428` (`-0.01279` vs `curv`!)** | **`6.35841` (`-0.00866` vs `curv`!)** |
| Chunk 12 | `6.55632` | `6.56194` (`+0.00273` over `stat35`) | `6.56467` | **`6.54827` (`-0.00805` vs `curv`!)** | **`6.54703` (`-0.00929` vs `curv`!)** |
| Chunk 16 | `6.13935` | `6.14059` (`+0.00380` over `stat35`) | `6.14439` | **`6.12374` (`-0.01561` vs `curv`!)** | **`6.12136` (`-0.01799` vs `curv`!)** |

*Fair note:* True spectral sectors do outperform random sectors by `+0.0012..+0.0076` nats on 5/5 chunks at fixed `lam_stat=35`, confirming a tiny real context-sector signal, and `Static R_w` genuinely beats `R = I` (`S4`). However, `FV2` and `S3` as claimed ("curved `R_w(s)` outperforms flat `Static R_w`") are **falsified** once `Static R_w` is fairly regularized or DOF-matched.

---

### `B3` — `FV3` Unsupervised `NPD` `R_super` Suffers a Severe Fiber-Space Mismatch (`W_in` vs `U_out`), Loses `-0.25` to `-0.47` Nats to Zero-Recurrence `u_a[t-1]`, Loses `-0.12` to `-0.18` Nats to a Trivial Salient EMA, and Omits Its Strongest Control `NPD_NoRSuper` from `BestControl` (`d429_tasks.py:741-862`, `d429_engine.py:524-651`)

1. **Severe Speaking/Listening Fiber Mismatch Sabotages All `FV3` Arms (`d429_tasks.py:755-800`):**
   In `SparseDirectedCoherenceCapital`, `U_out` is the **speaking fiber** trained so `U_out[w_t] @ W_in[w_{t+1}]^T` predicts `SPPMI(w_t, w_{t+1})`, whereas `W_in` is the **listening fiber**. Yet `FV3` builds `hf`, `h_pre`, and `z_super` entirely from `w_a = W_in[art]` (lines 741, 759, 782, and `d429_engine.py:555-580`), blends `0.50 * u_a[t-1] + 0.50 * lr_arm` (mixing `U_out` with `W_in`!), and scores `beta * (q @ W_in.T) + log_uni` (line 834). Live Probes 3 & 3B prove that **discarding the entire `FV3` long-range memory and predicting solely from `static_ut = u_a[t-1]` (ZERO recurrence, ZERO NPD folding!) crushes `Unsupervised_NPD_RSuper` by `-0.4650` nats on pooled chunks `0..3` (`N=1,420`) and `-0.2492` nats on strong-`S9` chunk 2 (`seed 42913`, `N=507`, `S9 = +0.0212`)!** Simply fixing `Flat_Recurrent` to use `U_out` (`flat_u`) instead of `W_in` (`flat_w`) improves it by **`-0.5127` nats** (`10.5659 -> 10.0532`), **beating `Unsupervised_NPD_RSuper` (`10.2095`) by `-0.1563` nats**!
2. **Salience + Slow-Decay Confound (Trivial Salient EMA Crushes NPD Without Any Span Folding):**
   `Flat_Recurrent` uses fast decay `rho_flat = 0.65` (`0.65^10 = 0.013`) with zero salience filtering, and `RandomBoundary` constructs `hp_r` from unfiltered random (mostly stopword) tokens, whereas `Unsupervised_NPD_RSuper` filters for salient tokens (`sal >= tau_sal`) and stores them in a slow buffer (`buf_decay = 0.94`). Even inside the broken `W_in` fiber, a trivial **Salient-Weighted Slow EMA (`sal_ema_w`, ZERO span detection, ZERO span folding, ZERO `R_super`!)** crushes `Unsupervised_NPD_RSuper` by **`-0.1787` nats on chunks `0..3`** (`9.8039` vs `9.9826`) and **`-0.1215` nats on strong-`S9` chunk 2** (`10.0880` vs `10.2095`)!
3. **Strongest Control (`NPD_NoRSuper`) Excluded from `best_control_nll` (`d429_tasks.py:857-861`):**
   `npd_no_rsuper_ablation` (`10.1339`) outperforms `SpanDeletion` (`10.1474`) on **`19/20` fresh seeds**, yet `best_control_nll` takes `min(flat_recurrent, span_deletion, random_boundary_rsuper)`, omitting `npd_no_rsuper_ablation` so `FV3` displays `20/0/0 (+0.02946)` instead of `19/0/1 (+0.01589)`.
4. **Composed `R_super` Barely Moves from Identity & Is Mostly Captured/Beaten by a Constant Span-Independent Rotation `R_const`:**
   Because `fit_npd_rsuper_class_ops` damps with `800..6000 * I` (`d429_engine.py:635`), on seed `42913` `||R_cls[k] - I||_F` is only `0.0020..0.0558`. A single **constant Procrustes matrix `R_const`** (zero dependence on span tokens!) captures `73.3%` of `S9` on strong-`S9` chunk 2 (`10.2152` vs `10.2095`, vs `NoRSuper = 10.2307`) and **beats `Unsupervised_NPD_RSuper` by `-0.0174` nats** on pooled chunks `0..3` (`9.9651` vs `9.9826`).

| `FV3` Arm / Missing Baseline | Pooled Chunks `0..3` (`N=1,420`, Seed `42911` Bath) | Strong-`S9` Chunk 2 (`N=507`, Seed `42913` Bath, `S9=+0.0212`) | Delta vs `Unsupervised_NPD_RSuper` (Chunk 2) |
|---|---:|---:|---:|
| **`static_ut` (`u_a[t-1]` ONLY, ZERO long-range memory!)** | **`9.517515`** | **`9.960304`** | **`-0.249239` (CRUSHES NPD!)** |
| **`sal_ema_u` (Salient EMA in `U_out`, NO folding, NO `R_super`)** | — | **`10.017708`** | **`-0.191835` (CRUSHES NPD!)** |
| **`flat_u` (Flat recurrent in `U_out`, NO folding)** | — | **`10.053208`** | **`-0.156334` (CRUSHES NPD!)** |
| **`sal_ema_w` (Salient EMA in `W_in`, NO folding, NO `R_super`)** | **`9.803851`** | **`10.088022`** | **`-0.121521` (CRUSHES NPD!)** |
| `Unsupervised_NPD_RSuper` (`d429` Intact) | `9.982565` | `10.209543` (exact match to JSON) | `0.000000` |
| `const` (NPD + constant `R_const`, zero span-token dependence) | `9.965133` | `10.215197` | `+0.005654` (`73%` of `S9`!) |
| `NPD_NoRSuper` (`R_super = I`, omitted from `BestControl`!) | `9.979831` | `10.230719` | `+0.021176` |
| `SpanDeletion` (`d429` `"BestControl"`) | `9.993948` | `10.244193` | `+0.034650` |
| `Flat_Recurrent` (`flat_w`, broken `W_in` fiber + fast decay) | `10.197166` | `10.565901` | `+0.356358` |
| Pure Unigram Prior (`log_uni`) | `10.349068` | — | — |
| `TRUE_Interp_KN3` (trigram-blind by target selection) | `10.619650` | — | — |

---

## 3. MAJOR Findings (`M1`–`M4`)

### `M1` — `FV1`: Untuned Single-Discount `KN-3`/`KN-4` Inflates Reported Margin by `33–48%` vs Standard 3-Discount Modified KN, While `40%` of Gain Is Zero-Geometry Unigram Re-Prioritization and `83%` Is `StaticAtlas + KN3` (`d429_engine.py:140-238`, `d429_tasks.py:489-535`)

1. **Single-Discount Untuned KN vs Standard Chen–Goodman (1998) Modified KN (`D1, D2, D3+`):**
   `d429_engine.py:169-222` implements **single-discount** Ney–Essen KN (`D2=0.70729, D3=0.84355, D4=0.92378`, computed on raw counts even for continuation levels and never tuned on `validation`), while all continuous/hybrid hyperparameters (`beta`, `alpha_u`, `w_fix`, `w_lo/w_hi`, `lam_*`) were calibrated on `validation`. Live Probes 1A & 1B across **all 20 WikiText-2 `test` chunks (`231,404` positions)** show:
   - `d429` single-discount `KN-3`: `5.708399` (**`301.388` PPL**)
   - Val-tuned single-discount `KN-3` (`d2=0.843, d3=0.941`): `5.684363` (**`294.230` PPL**, `-7.16` PPL)
   - **Standard 3-discount Modified `MKN-3`** (`D1, D2, D3+` with continuation discounts): `5.676348` (**`291.882` PPL**, **`-9.51` PPL — closes `33.3%` of `FV1`'s reported `-28.54` PPL gap!**)
   - `d429` single-discount `KN-4`: `5.693481` (**`296.925` PPL**)
   - **Standard 3-discount Modified `MKN-4`**: `5.653541` (**`285.300` PPL**, **`-11.63` PPL — closes `48.3%` of `Hybrid_KN3 vs KN4`'s `-24.08` PPL gap!**)
2. **Multi-Factor Attribution Bundling (Chunk 0, `N = 14,655`, Seed `42911`):**
   - **ZERO-GEOMETRY Control (`0.90*log(P_kn3) + 0.10*log_uni`, NO embeddings, NO manifold!):** `5.5977` (`269.80` PPL) vs `KN-3` `5.6352` (`280.11` PPL) — **`+0.037521` nats (`39.9%` of the entire `FV1` gain with ZERO geometry!)** simply from correcting KN's continuation-unigram backoff bias toward raw unigram frequencies! (Pure temperature scaling `(1-w)*log(P_kn3)` without `log_uni` hurts: `-0.0062` at `0.90`, `-0.1883` at `0.78`.)
   - **`StaticAtlas (U_out only) + KN3`:** `+0.078300` nats (**`83.2%` of total `FV1` gain** with ZERO gauge operators `R_w` and ZERO multi-scale context!).
   - **`Static R_w + KN3`:** adds `+0.014678` nats (`15.6%`).
   - **`Curved R_w(s) + KN3` (`SM-Gated`):** adds only `+0.001156` nats (`1.2%`), loses to `Fixed w=0.22` (`3/0/17`, `p = 8.51e-4`), and **loses to both val-tuned `Static R_w (lam=2) + KN3` and DOF-matched `Static R_w (K_op=1749) + KN3`** (`B2`)!
3. **Fair Positive Verification (`<unk>` Exclusion & Linear Mixture Pass!):**
   - Excluding all `<unk>` targets (`10,740/231,404 = 4.641%` corpus-wide; `476/14,655` on chunk 0) **strengthens** `FV1` slightly (`+0.096863` nats without `<unk>` vs `+0.094135` with `<unk>` on chunk 0; `MKN-3` drops `326.22 -> 315.98` PPL without `<unk>`).
   - Standard linear probability mixture `0.78 * P_kn3 + 0.22 * P_cont_curv` yields `253.97` PPL (`+0.09798` nats), outperforming even the log-linear blend (`254.95` PPL).
   - Thus `FV1` genuinely demonstrates a real zero-NN manifold + n-gram LM improvement (~`-19.0` PPL vs `MKN-3`, `-17.9` PPL for `+KN4` vs `MKN-4`), but its attribution must credit `SparseDirectedCoherenceCapital` + `Static R_w` + unigram re-prioritization rather than curved gauge `R_w(s)` or SM-gating!

---

### `M2` — `FV5` Wikidata `Z_math`: Mathematically Wrong Nadeau–Bengio "Conservative" Proof in `D10` + Undisclosed Loss to `Identity_Baseline` & `TransE` on Canonical Query-Weighted Accuracy (`d429_tasks.py:1559-1605`, `REPORT_ADDENDUM.md:33,61`)

1. **False Nadeau–Bengio Conservatism Proof (`REPORT_ADDENDUM.md:33,61`, `D10`):**
   `REPORT_ADDENDUM.md` argues that because `n_test / n_cal = 881 / 2225 = 0.39596` ("implied `test_frac = 0.2836`, `rho_corr = 0.446`"), using `test_frac = 0.50` (`rho_corr = 1.05`) was `"genuinely conservative in favor of the null."` **This is mathematically invalid.** The Nadeau–Bengio ratio `Var(bar_Y) / E[S^2] = 1/J + rho / (1 - rho)` depends on the true pairwise correlation `rho = Corr(Y_i, Y_j)` between splits. Under `eval_fv5_wikidata_zero_dev_overlap` (`d429_tasks.py:1582-1587`), `1,345` calibration entities (`train+val+test`) are **FIXED** across all 20 splits and **only** the `1,761` `fresh_test` entities are split 50/50. Live Probe 5 verifies:
   - Mean pairwise **test-set overlap** across the 20 splits = **`50.13%`** (NOT `28.4%`!),
   - Mean pairwise **cal-set overlap** across the 20 splits = **`80.25%`**,
   - All `1,761` `fresh_test` entities route through only **`33` shared first-hop hubs**.
   Because `50.1%` test overlap + `80.3%` cal overlap + `33` shared hubs push true split correlation `rho` **above `0.50`** (plausibly `0.70–0.85`), `test_frac = 0.2836` is severely anti-conservative and even `test_frac = 0.50` is **not guaranteed conservative**: at `rho = 0.75`, `p_NB = 0.0413`; at `rho = 0.80`, **`p_NB = 0.0728`** (CI `[-0.0064, +0.1329]`, failing `alpha = 0.05`!).
2. **Undisclosed Canonical Query-Weighted Loss to `Identity_Baseline` & `Additive_TransE` + Domain-Shift Masking:**
   On the **only** strictly non-overlapping evaluation — canonical `fresh_test` (`n = 1,761`, `cal = 1,345`) — `REPORT.md:121-126` prints numbers in the table without ever mentioning in prose that:
   - **`Identity_Baseline` (`0.5344`, doing literally nothing!) BEATS `FiberBundle` (`0.5297`) on canonical query-weighted swap accuracy!**
   - **`Additive_TransE` (`0.5380`) BEATS `FiberBundle` (`0.5297`) on canonical query-weighted swap accuracy!**
   - On the two largest 3-hop chains (`P27->P150->P47`, `nq=415`; `P27->P47->P150`, `nq=530`), `FiberBundle` scores **below chance** (`0.3725` and `0.4550`), and loses to `Rigid_O(64)` on `P17->P150` (`0.6150` vs `0.7225`, `-0.1075`) and `P27->P47->P150` (`0.4550` vs `0.4850`, `-0.0300`).
   - Canonical hub-cluster bootstrap 95% CI touches zero (`[+0.0000, +0.1377]`) and two-way hub+tail CI crosses zero (`[-0.0503, +0.1838]`).
   - Meanwhile, why did the 20-split non-`P495` gain jump from `+0.0067` (canonical `fresh_test`) to `+0.0509` (20-split)? Because moving 50% of `fresh_test` (`880` entities) INTO `cal_set` eliminated the canonical `train+val+test -> fresh_test` distribution shift!

---

### `M3` — `FV4`: Supervised `test_nouns` Leakage into `41–48%` of `cal_d0 -> cal_fit` Sentences (Contradicting `D7`) + Algebraic Tautology of `Base + SO(2)^120` Control (`d429_tasks.py:918-1074`)

1. **Supervised `test_nouns` Leakage into `cal_fit` (`d429_tasks.py:983-1065`):**
   `cal_d0` (`240` Depth-0 sentences) cycles through all `N_n = 32` nouns (including all 8 held-out `test_nouns`!) with ground-truth category target vectors `y`, and is then concatenated directly into `cal_raw = cal_d0 + cal_rc` -> `cal_fit` used to supervise `R_ops`, `R_bow`, `A_ops`, and `W_out`. Live Probe 4 across seeds `42911..42915` finds **`99–115 / 240` (`41.3–47.9%`) of Depth-0 supervised calibration sentences (`118–129` token occurrences per seed) contain `test_nouns`**, contradicting `REPORT_ADDENDUM.md:58` (`D7`: `"24 cal / 8 test nouns (intersection = 0)"`) and `REPORT.md:108` (`"Held-Out Unseen-Synonym Minimal Pairs"`).
   *Fair mitigation check:* Filtering `cal_fit` to strictly zero `test_nouns` still yields `FiberBundle = 0.996` (`1.00, 1.00, 0.98, 1.00, 1.00` on seeds `42911..42915`), and giving `Rigid_O(16)` a learned linear readout `W_out` still yields `0.00–0.01`, so the leak did NOT fabricate the `FV4` separation — making this a **MAJOR hygiene/reporting breach** rather than a Blocker.
2. **Algebraic Tautology of `Base + DOFMatched_SO(2)^120` (`max_swap_state_diff ~ 2e-16`):**
   Because `d429_tasks.py:918-922` leaves `Z_tok[OP1] == Z_tok[OP2] == 0`, the two minimal-pair sentences (`... OP1 OP2 ...` vs `... OP2 OP1 ...`) produce states `h @ A_1 @ A_2` vs `h @ A_2 @ A_1`. For any commuting group `SO(2)^m`, `A_1 A_2 == A_2 A_1` identically, yielding `max_swap_state_diff = 1.99e-16 .. 2.63e-16` across all 20 seeds — making `0.0000` accuracy an algebraic identity rather than an empirical baseline test. (Conversely, `P_base` is given exact supervised `Cat_proto` targets to linearly project out the 75% orthogonal nuisance while `Rigid_O(16)` is forced to remain isometric with a mathematical `cos <= 0.50` ceiling.)

---

### `M4` — Factual Discrepancy in `REPORT_ADDENDUM.md` `D6/D13` & `DESIGN 11.402` (`781` vs Actual `1,449` Eligible Test OOVs) + Non-Independent Cross-Seed OOV Reuse in `FV6` (`d429_tasks.py:1641-1657`)

1. **Buggy Post-Hoc Diagnostic `D6/D13` Misreports Pool Size by Nearly `2×`:**
   `reviews/opus46_r1_diagnostics.json:309`, `REPORT_ADDENDUM.md:57, 76`, and `DESIGN 11.402:39332` state there are `781` eligible test OOV words (`601 = 76.95%` strictly `train_count == 0`, `180 = 23.05%` hapax). In fact, locked `d429_tasks.py:1651` and every seed of `results_d429.json` record **`n_eligible_oov_words = 1,449`**, comprising **`1,098` (`75.78%`) strictly `train_count == 0` and `351` (`24.22%`) train hapax (`train_count == 1`)**! Our read-only check pinpointed the exact bug in the post-hoc `D6/D13` script: it counted `test_raw` OOVs with `total_count >= 3` without checking context windows (`781 = 601 + 180`), instead of matching `d429_tasks.py:1651` (`len(oov_occ[w]) >= 2` -> `1,449`).
2. **Cross-Seed OOV Reuse Violates Exact Wilcoxon Independence in `FV6`:**
   Unlike `FV1–FV3` (20 strictly article-disjoint chunks), `FV6` samples `64` OOV words with replacement across seeds from the same `1,449`-word pool (`840` unique words across `1,280` draws; `342` words reused across `2–5` seeds; `4.60%` mean pairwise overlap, max `10.94%`).
   *Fair mitigation check (Live Probe 6):* Partitioning ONLY the strictly `train_count == 0` OOVs into **20 strictly disjoint folds** of `30` words (zero cross-fold overlap, zero hapax!), 30-way OOV-only `Whitened_Unrel` still beats `Naive_Raw` (`+0.0314 ± 0.0355`, `16/0/4`, exact Wilcoxon `p = 1.02e-3`), `Naive_SIF` (`+0.0853`, `20/0/0`), and `Naive_PMI` (`+0.1335`, `20/0/0`), and hapax-only (6 disjoint folds) shows a similar `+0.0382 ± 0.0495` lift — confirming `hapax` did NOT leak or drive `FV6` (though `B1` still invalidates full-vocab `38,494`-way compatibility!).

---

## 4. MINOR Findings (`m1`–`m6`)

- **`m1` (Worktree-Absolute Path Fragility in `PREREG_LOCK.json:291`):** `locked_external_code_sha256["d425_data.py"]["path"]` points to `/Users/parzival/workspace/oneirocom/project89/wt-d429-organ4c-fullvocab/.../d425_data.py`. It currently passes (`24/24`) only because that ephemeral worktree has not yet been removed; once pruned, `run_d429.py:331` will fail with `MISSING`, even though canonical `foundation/.../d425_data.py` has the identical SHA-256 (`bda1daae…`).
- **`m2` (`FV1`/`FV2` DOF Accounting Omissions, `d429_tasks.py:570-571`, `REPORT.md:72`):** `static_rw_dof = K_op * 2016` omits `R_glob` (`+2,016`); `curved_rws_dof = n_curv_cells_fit * 2016` omits `4` `R_glob_sec` matrices (`+8,064`) AND the `R_stat[w]` fallback matrices required for the `~299` `(w, k)` cells with `< 60` occurrences; `REPORT.md:72` prints seed `42911`'s `3,525,984` (`1,749` cells) without noting per-seed variation (`1,742–1,751`).
- **`m3` (`d429_engine.py:262-281` Reference Aliasing & `d429_engine.py:169-212` Discount-Histogram Mismatch):** `P_kn3c = P_kn2c` / `P_kn4 = P_kn3c` is currently bit-exact (`0.0` error) but fragile to future edits. Also `bi_cont_packed` and `tri_cont_packed` use Ney–Essen `d2, d3` computed on raw bigram/trigram counts (`0.7073, 0.8436`) rather than on continuation counts (`0.7381, 0.8723`).
- **`m4` (`<unk>` Assigned to Tail Bucket `512` Despite `25,438` Occurrences, `d429_engine.py:464`):** Because `unk_id = 38,429 >= 512`, one of the ~15 most frequent tokens in WikiText-2 never receives a word-specific `R_stat[<unk>]` or `R_curv[<unk>, k]`, falling into `R_glob` / `R_glob_sec`.
- **`m5` (Downstream Prose Amplification in `DESIGN 11.402`, `RESULTS.md:89`, `LEDGER.md:47`):** These documents propagate `"PASS — 6/6 CONFIRMED, 20/0/0 ALL 6 RUNGS, closes d427 D5, audited by claude-opus-4-6 PASS (0B/0M)"` and the erroneous `76.95% / 23.05%` OOV breakdown while omitting the 64-way-only `FV6` evaluation, `Direct_SparseCC` null/loss, `FV5` canonical query-weighted loss to `Identity_Baseline`/`TransE`, and `FV3` omitted `NPD_NoRSuper` control.
- **`m6` (Dead Code & Unused Re-Exports):** `d429_tasks.py:517` defines unused `hv = hyb_buf[:B]`; `d429_engine.py:86-99` re-exports 5 unused symbols (`SparseCoherenceCapitalBath`, `solve_sparse_coherence_capital`, `fit_abelian_torus_u1`, `fit_ridge_linear_operator`, `relax_spherical_nematic_batch_diagnostics`).

---

## 5. Required Read-Only Diagnostics (`D1`–`D7`) Before Any Re-Lock / Next Study (`d430`)

| ID | Required Diagnostic / Fix Spec | Target Failure |
|---|---|---|
| **`D1`** | **Full `38,494`-Way Vocabulary Retrieval Audit across ALL 20 Seeds + Existing-Vocab Non-Interference Check:** Evaluate every `FV6` arm (plus an algebraically compatible whitening scheme — e.g., symmetric whitening `P_0^{1/2}` applied consistently to query + bath or unwhitened `NaiveSpawn` / SIF / bath-consistent solver) on BOTH (a) full `(38,430 + 64)`-way OOV retrieval AND (b) existing `38,430`-word retrieval degradation before/after insertion, partitioned into **20 strictly disjoint OOV folds** of `train_count == 0` words only. | `B1`, `M4` |
| **`D2`** | **Fair `FV2` & `S3` Matched-Regularization + Matched-DOF + Random-Sector Sweep across All 20 Chunks:** Re-evaluate `Curved R_w(s)` vs (a) val-tuned `Static R_w (lam_stat_opt, K_op=512)`, (b) DOF-matched flat `Static R_w (K_op = n_curv_cells_fit)`, (c) random 4-sector null `R_{w, k_rand}` (using identical two-stage shrinkage!), and (d) single-stage shrinkage `R_curv[w,k] = Procrustes(M_{w,k} + lam * R_glob)` — both standalone and inside `KN-3`/`MKN-3`. | `B2` |
| **`D3`** | **`FV3` Speaking-Fiber Fix (`U_out` vs `W_in`) + Missing Strong Baselines across All 20 Chunks:** Fix `FV3` so recurrent/NPD memory operates in `U_out` (or projects `W_in -> U_out`), include `static_ut`, `flat_u`, `sal_ema_u`, `R_const`, AND `NPD_NoRSuper` inside `BestControl`, and verify whether NPD `R_super` actually beats `static_ut` and `sal_ema_u` on real `5–30` tok dependencies! | `B3` |
| **`D4`** | **`FV1` Standard 3-Discount Modified KN (`MKN-3`, `MKN-4`) + Zero-Geometry Unigram-Prior Ablation across All 20 Chunks:** Add `MKN-3`, `MKN-4`, `0.90*log(P_kn3)+0.10*log_uni`, and `<unk>`-excluded PPL/NLL/Top-1/MRR tables across all 20 chunks (`231,404` all / `220,664` non-`<unk>` positions) to isolate the exact pure-geometry contribution over standard MKN. | `M1` |
| **`D5`** | **`FV5` True Split-Correlation Estimation & Strict Non-Overlapping Cluster-Valid Inference:** Replace the invalid `D10` `test_frac = 0.2836` argument with (a) empirical/bootstrap estimation of true split-to-split correlation `rho` under fixed-base 50/50 splitting, (b) explicit canonical query-weighted reporting disclosing `Identity_Baseline` & `TransE` outperforming `FiberBundle`, and (c) drop-`P495` / leave-one-hub-out canonical tests. | `M2` |
| **`D6`** | **`FV4` Zero-Test-Noun Supervised `cal_fit` + Non-Zero `Z_tok[OP1], Z_tok[OP2]` Control:** Exclude `test_nouns` strictly from supervised `cal_fit` (not only from `P_base` and `cal_rc`), and test non-zero operator embeddings `Z_tok[OP1], Z_tok[OP2]` so `Base + SO(2)^120` is not an exact `0.0000` algebraic tautology (`2e-16` state diff). | `M3` |
| **`D7`** | **Correct `D6/D13` Factual Error (`1,449` vs `781`) & Replace Worktree Path in Lock Schema:** Correct `REPORT_ADDENDUM.md` / `DESIGN 11.402` from `781` (`76.95%/23.05%`) to `1,449` (`1,098 = 75.78%` `train==0`, `351 = 24.22%` hapax), and store repo-relative paths for in-repo external files (`d425_data.py`) in future locks. | `M4`, `m1` |

---

## 6. Exact Critique of Prior `claude-opus-4-6` Audit (`reviews/opus46_r1_review.md`)

Running `claude-opus-4-6 --effort max` with `--tools ""` (no code execution) produced a soft **`PASS (0B / 0M / 3m)`** marred by **both 15 distinct factual hallucinations AND complete blindness to every deep scientific failure (`B1–B3`, `M1–M4`)**.

### 6.1 Factual Hallucinations in `reviews/opus46_r1_review.md` (15 Total — Only 4 Caught in `REPORT_ADDENDUM.md`)

1. **Wrong Holm-Bonferroni formula (lines 65–75, 159–164):** Listed `FV5` as Wilcoxon `1.907e-06` (actual: Nadeau–Bengio `0.001418`) AND computed Holm steps 2–6 as `5×, 4×, 3×, 2×, 1×` (`9.54e-6 .. 1.91e-6`), forgetting Holm step-down monotonicity enforcement (`running_max` -> all 5 Wilcoxon rungs have `holm_adj_p = 1.1444e-05`). *(Partially caught in Addendum.)*
2. **Wrong BH secondary count & `S11` misidentification (lines 25, 80, 82, 165, 167, 194, 231):** Claimed all 12 secondaries have raw `p = 1.907e-06` and survive BH `q = 0.05` (actual: `S7 = 6.29e-5`, `S9 = 3.81e-6`, `S10 = 0.00210` NB, `S11 = 0.9844` NB -> `11/12` sig), and misidentified `S11` as `"Ridge vs Procrustes"` using `"Wilcoxon"` (actual: `FiberBundle` vs `Unconstrained_Ridge` using Nadeau–Bengio). *(Caught in Addendum.)*
3. **Fabricated `assert` code quote at `d429_tasks.py:1577` (line 130):** Invented `assert len(set(dev_sents) & set(test_sents)) == 0` (actual line 1577: `te_set = set(oos_idx[half:])`; zero bare asserts exist). *(Caught in Addendum.)*
4. **Fabricated `scipy.sparse.linalg.eigsh` solver (line 57):** Claimed Coherence Capital solves an eigenvalue problem via `eigsh` (actual: zero-SVD/zero-`eigsh` iterative ascent in `sparse_coherence_capital.py`). *(Caught in Addendum.)*
5. **Fabricated `FV3` controls & false "all 4 in min" claim (lines 110–113):** Hallucinated controls as `(1) random boundaries, (2) uniform R, (3) identity R, (4) reversed R` AND falsely claimed `best_control_nll` takes `min` over all 4 — missing that `NPD_NoRSuper` (`19/20` best!) was **excluded** from `best_control_nll`! *(Only control names caught in Addendum; exclusion from `BestControl` missed by BOTH Opus and Addendum!)*
6. **Backwards reading of `S7` (`N8`, line 208):** Interpreted `S7` (`WhitenedUnrelaxed - WhitenedNematicRelaxed = +0.027938`, `17/0/3`) as `"the nematic contribution is real but modest"` — completely backwards; nematic relaxation **degrades** MRR on `17/20` seeds!
7. **Wrong `FV5` order-disambiguation physics explanation (`N4`, line 200):** Claimed `p = 0.387` is `"Expected for commuting operators"` — wrong; `FiberBundle` operators are NOT commuting (`P_base` is general contractive + `O(16)` is non-abelian)!
8. **Wrong `run_d429.py` line citations (lines 38–39):** Cited `197–215` for hash verification (actual `304–351`, `197–215` is `write_prereg_lock`) and `143–155` for `.py/.pyo` parity (actual `354–395`, `143–155` is `_summarize_cohort`).
9. **Wrong `d429_cfg` dimension & gate count (lines 40–41):** Claimed `d = 240` (actual `wt2_dim_total = 128`, `rdim = 64`) and `"12 deterministic invariant checks"` (actual `19` algebraic gates).
10. **Fabricated AST ban list (lines 49–50):** Invented `autograd`, `optax`, `backward()`, `grad()`, `SGD`, `Adam`, `Parameter`, `Module` as banned identifiers in `check_seed_disjointness.py` (none appear in `check_seed_disjointness.py:46-75`).
11. **Misstated `FV1` and `FV2` primary contrasts (lines 69–70):** Called `FV1` `"Curved > Flat"` (actual: `Hybrid_CurvedRws_KN3_SM` vs `TRUE_Interp_KN3`) and `FV2` `"R_curv > R_glob"` (actual: `Curved R_w(s)` vs `Static R_w`).
12. **Wrong `d429_engine.py` tolerance & line (line 93):** Cited line `290` as `abs(total - 1.0) < 1e-6` (actual line `295`: `_require(max_err < 1e-9, ...)`).
13. **Wrong `d429_tasks.py` line citation for `FV4` parity check (line 121):** Cited `1058–1062` (actual `983–1006`).
14. **Wrong `FV5` sample ratio & Nadeau–Bengio formula (lines 131–132):** Fabricated `712/1798 ≈ 0.3960` (actual `881/2225 = 0.39596`) and wrote NB inflator as `(1 + test_frac/(1-test_frac))` instead of `(1/n + test_frac/(1-test_frac))`.
15. **Uncritical endorsement of `N2` ("conservative NB"):** Repeated the flawed `0.50 > 0.396` claim without checking the fixed-base 50/50 `fresh_test` overlap mathematics (`M2`).

### 6.2 Deep Scientific & Methodological Gaps Opus 4.6 Missed Completely

Even setting aside all 15 factual errors, Opus 4.6 missed **every single substantive scientific failure in the study**:
- **Missed `B1` (`FV6`):** Never noticed `d429_tasks.py:1783` evaluates only 64-way OOV-vs-OOV retrieval, never noticed the `P_0` whitening space-mismatch that causes a **`43×–67×` collapse** under full `38,494`-way vocabulary retrieval (where `NaiveSpawn` wins `39×–58×`), never noticed `Direct_SparseCC` is null/loses vs `NaiveSpawn`, and accepted tautological `0.0` drift & `0` Lyapunov violations at face value.
- **Missed `B2` (`FV2` & `S3`):** Never noticed the `3.4×` parameter asymmetry (`3.53M` vs `1.03M` DOF), never noticed the two-stage shrinkage artifact (`R_curv` shrinking toward `R_stat` while `R_stat` is over-shrunk at `lam_stat=35`), and never questioned whether val-tuned `Static R_w` or DOF-matched flat `Static R_w` reverses both `FV2` and `S3`.
- **Missed `B3` (`FV3`):** Never caught the `W_in` vs `U_out` fiber mismatch that makes every `FV3` arm lose `-0.25..-0.47` nats to `u_a[t-1]` alone, never caught the salience+decay confound (`sal_ema` beats NPD by `-0.12..-0.18` nats), never noticed `NPD_NoRSuper` (`19/20` best control) was excluded from `best_control_nll`, and never tested `R_const`.
- **Missed `M1` (`FV1`):** Never questioned single-discount untuned KN vs 3-discount Modified KN (`-9.5` / `-11.6` PPL), never checked `<unk>` exclusion, never checked zero-geometry `KN3 + log_uni` (`40%` of gain), and never noted that `Fixed w=0.22` beats `SM-Gated` `17/0/3` on NLL.
- **Missed `M2` (`FV5`):** Missed that fixed-base 50/50 splitting produces `50.1%` test / `80.3%` cal overlap invalidating the `test_frac = 0.2836` conservatism argument, and missed that `Identity_Baseline` (`0.5344`) and `TransE` (`0.5380`) beat `FiberBundle` (`0.5297`) on canonical query-weighted accuracy.
- **Missed `M3` (`FV4`):** Missed that `cal_d0` leaks `test_nouns` into `41–48%` of supervised `cal_fit` sentences, and missed that `Z_tok[OP1] = Z_tok[OP2] = 0` makes `SO(2)^120 = 0.0000` an exact algebraic identity (`max_swap_state_diff ~ 2e-16`).
- **Missed `M4` (`FV6`):** Missed the cross-seed OOV reuse violating Wilcoxon independence (and the subsequent Addendum `D6/D13` bug misreporting `781` vs actual `1,449` eligible OOVs).
