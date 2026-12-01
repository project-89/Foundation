# Independent Live-Probing Adversarial Scientific Referee Audit — `d430_organ4d_theorem_guided_lm` (`Organ 4D`, Round 1)

- **Audited Study:** `d430_organ4d_theorem_guided_lm` (`Organ 4D: Wave-14 Theorem-Guided Full-Vocab 38.4k Zero-NN Fiber-Bundle LM`)
- **Commit Audited:** `2e1ca74e7979ae465df30dbe3f86bad85e710499` (lock commit `cd1f3b1868e99337b1e21352d3ddb12772d38c8e`)
- **Referee:** Independent Live-Probing `gemini-4-neon-xhigh` Adversarial Scientific Referee
- **Audit Mode:** Strictly read-only on all locked study/data files; 5 single-threaded live forensic Python probes executed directly against frozen WikiText-2, Wikidata v4, `d430` source, and `results_d430.json` (`OMP_NUM_THREADS=1`, exact reproduction error `<= 5.0e-7` across all rungs).

---

## Executive Summary

`d430_organ4d_theorem_guided_lm` demonstrates **exemplary cryptographic pre-fresh discipline and statistical integrity**: all `25/25` SHA-256 lock digests match, git history `cd1f3b186..HEAD` touches zero code or lock files, all primary (`TG1–TG6`) and secondary (`S1–S12`) exact `2^20` DP Wilcoxon `p`-values, Holm-Bonferroni (`m=6`), BH (`m=12`), means, SDs, and 95% CIs match raw `results_d430.json` to `<= 5.0e-7`, cross-seed/cross-fold overlap is genuinely `0.00%` (`1,280/1,280` OOVs in `TG1`, `1,761/1,761` entities in `TG5`), and the study honestly reports two confirmatory nulls (`TG2`, `TG5`) without post-lock tampering.

However, **live adversarial probing breaks 2 of the 4 claimed `CONFIRMED` primary rungs (`TG3`, `TG4`)** and uncovers major baseline/reporting weaknesses in `TG6`, `TG4b (S7)`, `TG5`, and secondary BH-FDR reporting (`S9`):

1. **`TG1` (`SymMahalW`) — SURVIVES ALL ADVERSARIAL ATTACKS (Genuine Win):** Across all `n = 20` fresh seeds (`38,494`-way retrieval), two-subspace `SymMahalW` (`0.446116` MRR) beats **all 10 live counter-baselines**, including `NaiveSpawn` (`0.425164`, `19/0/1`), val-tuned `SymMahal_Ridge (lam=0.20)` (`0.416023`, `20/0/0`), `SoftABTT-1` (`0.410237`, `20/0/0`), `PMI`/`SIF`-weighted `NaiveSpawn` (`0.2675`/`0.2301`, `20/0/0`), mean-centering (`0.1292–0.1359`, `20/0/0`), and hard `ABTT-1/10` (`0.1046`/`0.0788`, `20/0/0`).
2. **`TG2` (`CurvatureSNR`) — HONEST NULL VERIFIED:** Single-stage ridge is clean; `DOFMatched_Flat_Rw` beats `CurvatureSNR` both standalone (`20/0/0`, `p = 1.91e-6`) and inside `MKN-3` (`15/0/5`, `p = 0.0172`). Minor note: the SNR gate `tau(w)` is under-calibrated, allowing `68.3/512` (`13.3%`) pure random-noise sector splits.
3. **`TG3` (`TypedDualFiberMultiSlot`) — BROKEN BY LIVE PROBE (BLOCKING `B1`):** The primary control `sal_ema_dual_s` was handicapped with a short-memory decay (`0.94`, half-life ~11 tokens on a 5–30 token LR task) and mismatched `w_ut = 0.45` (vs `0.35` in `MultiSlot`). Simply tuning **the exact same single-slot, non-folding `sal_ema_dual_s`** strictly on `val` (`w_ut = 0.35, dec = 0.985`, zero spans, zero quarantine, zero `R_super`) **BEATS `TypedDualFiberMultiSlot`** across the 20 fresh test chunks (`8.65180` vs `8.67308` TW NLL; `8.76387` vs `8.77944` chunk mean, `Δ = -0.015569`, `MultiSlot` loses `13/20` chunks!). Furthermore, `90.8%` (`+0.0759`) of `TG3`'s `+0.0836` win has zero `R_super`, `6.4%` (`+0.0054`) is a single constant rotation `R_const`, and only **`2.8%` (`+0.00232` nats, `13/0/7`)** comes from word/span-specific associative `R_super` folding!
4. **`TG4` Part A (`UnitNorm Base x SO(20)`) — BROKEN BY ORACLE SUBSPACE QUARANTINE (BLOCKING `B2`):** While `||Z|| = 1` in $\mathbb{R}^{20}$, `d430_tasks.py:1441–1443` applies an **undisclosed oracle noun vs non-noun index split (`[:N_n]` vs `[N_n:]`, including unseen `test_nouns`!)**, placing all non-nouns (`THE, THAT, OP1, OP2, verbs`) strictly inside the 4D complement `P_orth_Y ⊥ P_y` and locking `R_fb` to `SO(16) ⊕ SO(4)`. Consequently, **`||Z_base_tok[N_n:] @ P_y|| == 0.000000` identically** — algebraically recreating `d429`'s zero-norm isolation inside the decoded 16D role space while hiding the unit norm in an un-decoded 4D null-space! Removing `block_preserve` collapses accuracy `0.986 -> 0.002`; removing the oracle split (`P_base` on all tokens) collapses `0.986 -> 0.002`; replacing it with an unsupervised norm split collapses `0.986 -> 0.026` (because `test_nouns` and `non_nouns` norms overlap). Separately, `Base_Commuting_Opt` stalled at `sweeps = 1` on `20/20` seeds (`init_mse == final_mse = 0.1694`) due to `D_lift = 380 > N_cal = 360` (**MAJOR `M3`**), though our fixed `D_lift = 20` (15 sweeps) and oracle additive upper bound confirm Wave 14-B Thm 4's impossibility ceiling (`<= 0.030`).
5. **`TG4` Part B (`S7`, `AffineMidpointInvolution`) — CONFOUNDED RANK-8 vs RANK-1 + ORACLE ROUTING (MAJOR `M2`):** `AffineMidpoint` uses a rank-8 projector + oracle axis ID `m_hat[i]` against rank-1 Householder controls, AND generates `M_true[i] ⊥ E_pol` so $P_{\text{fib}} m_i = 0$. Live probing across all `n = 20` seeds proves a **single global origin-anchored rank-8 reflection** $I - 2\hat{P}_{\text{fib}}$ (zero midpoint shift, zero oracle ID) achieves `0.005235` vs `0.004765` — `99.95%` of `S7`'s `+0.8707` win is rank-8 vs rank-1 Bessel capacity, not midpoint localization.
6. **`TG5` (`Contrastive J+ - alpha J-`) — HONEST NULL VERIFIED + MECHANISTIC AUTOPSY (MAJOR `M5`, `M4`):** Zero fold overlap verified. `alpha = 0.50` is actually *below* the empirical Goldilocks window `(c^2, 1/c^2) = (0.5037, 1.9853)`, while inside the window (`alpha = 0.75–1.50`) AUC collapses below chance (`0.557–0.439`). `V_neg[u]` collapses to a single constant tail centroid (`cos = 0.9979–0.9997`), causing target-bias AUC loss (`-0.2637` on `P27->P150->P47`) while boosting swaps only on 2 `P27` chains (losing `6/10` chains!). Also, `REPORT.md` erroneously counts the significant reversal `S9` (`Contrastive < TransE`, `5/0/15`, `-0.0130`) inside `Secondary BH-FDR: 12/12` (**MAJOR `M4`**).
7. **`TG6` (`Hybrid MKN3+Cache+Geom`) — REAL ORTHOGONAL NOVEL-TOKEN MECHANISM, BUT TIED/BEATEN BY PURE-SYMBOLIC CACHES & TOP-1/MRR REGRESSIONS (MAJOR `M1`):** Live probes prove `TG6`'s `novel c_w = 0` win (`+0.2138` nats) is **100% genuine in-vocab semantic generalization** (content-word Top-1 `+24.6%`, MRR `+16.3%`, NOT `<unk>` or unigram smoothing), local `R_w` contributes `+0.0203` nats (`50.7%`), and geometric context still adds orthogonal gain on top of stronger caches. **However**, across all 20 test chunks, a val-tuned **pure-symbolic 2-scale unigram cache** (`197.28` PPL, zero geometry) statistically **ties** `Hybrid` (`196.97` PPL, `11/0/9`, `p = 0.956`), and a **pure-symbolic Unigram+Bigram cache** (`158.86` PPL) **beats `Hybrid` by `-38.1` PPL on `20/20` chunks**! Moreover, spherical EMA `b_w_sem` *alone* hurts overall NLL (`-0.0061` nats), `94.4%` of the gain comes from local gauge `Q_flat_val` without `b_w_sem`, and additive Gibbs tilting causes significant regressions across `repeat c_w > 0` (`4/0/16`), `<unk>` (`0/0/20`), Top-1 (`1/0/19`, `p = 3.81e-6`), and MRR (`1/0/19`, `p = 2.67e-5`) on stopwords.

**Effective Unconfounded Confirmatory Score:** `1/6` unconditionally confirmed (`TG1`), `1/6` qualified/mechanism-confirmed (`TG6`, real novel-token orthogonality but overall PPL tied/beaten by symbolic caches with Top-1/MRR regressions), `2/6` honest nulls (`TG2`, `TG5`), and **`2/6` invalidated by Blocking experimental confounds (`TG3`, `TG4`)**.

---

## Detailed Forensic Findings & Live Probe Receipts

### 1. Pre-Fresh Lock, Git, AST, Purity & Statistical Audit (Probe 1 & Probe 4)

| Audit Check | Expected / Reported | Live Independent Probe Result | Status |
|---|---|---|---|
| `PREREG_LOCK.json` SHA-256 | `75943a3a...95d490` (`25/25`) | `75943a3a...95d490` (**`25/25` EXACT MATCH**: 7 `d430`, 6 external `.py`, 9 frozen datasets, 3 dev artifacts) | **PASS** |
| Pre-lock split hygiene | `fresh_files=[]`, `test_parsed=False`, `fresh_test=False` | Verified exact in `PREREG_LOCK.json` and commit `cd1f3b186` | **PASS** |
| `git log --stat cd1f3b186..HEAD` | Confirmatory results only | Single commit `2e1ca74e7` adding ONLY `REPORT.md`, `audit_extract.json`, `results_d430.json`, `artifacts/py_pyo_parity.json` | **PASS** |
| Bare `ast.Assert` across 13 executed `.py` | `0` | **`0`** across all 7 `d430` + 6 external `.py` files | **PASS** |
| Forbidden ML/autograd/opt/search/pickle AST imports | `0` | **`0`** across all 13 executed `.py` files | **PASS** |
| Max numerical discrepancy (`TG1–TG6`, `S1–S12`) | `< 1e-6` | **`5.000e-07`** (exact 6-decimal rounding only; all exact `2^20` DP Wilcoxon `p`, Holm, BH match to `0.00e+00`) | **PASS** |
| `TG1` cross-seed OOV overlap | `0.00%` (`1,280/1,280`) | `1,280` drawn, `1,280` unique, **`0` reused** | **PASS** |
| `TG5` cross-fold entity overlap | `0.00%` (`1,761/1,761`) | `1,761` evaluated, `1,761` unique, **`0` reused** | **PASS** |

#### **[MAJOR — M4] Secondary BH-FDR Headline (`12/12`) & Table Misreport Significant Reversal `S9` as `YES`**
- **Location:** `generate_report.py:195, 279`; `REPORT.md:3, 37`.
- **Finding:** `S9_TG5_Contrastive_vs_TransE_DisjointAUC` has `mean_diff = -0.012973 ± 0.025300`, `W/T/L = 5/0/15`, `p = 0.039989`, `bh_q = 0.039989`, and **`direction_matched = false`** (Contrastive *significantly loses* to TransE!). Unlike primary confirmation (`run_d430.py:185`, which requires `direction_matched and significant_at_0_05`), `generate_report.py:195` omits `direction_matched`, reporting `Secondary BH-FDR (q = 0.05): 12/12` in the headline and `**YES**` in Table 3. True directional secondary confirmation is **`11/12`** (with **`1/12` significant reversal**).

#### **[MINOR — m3] Purity & Live `sys.modules` Audit Nuances**
- **Hand-coded reverse-mode linear adjoints (BPTT):** Expanded AST scan identified three backward-time loops in `d430_engine.py`: `L959` (`fit_dual_fiber_so_rsuper_ops`), `L1069` (`fit_fiber_procrustes_seq`), and `L1210` (`fit_dof_matched_commuting_torus_honest`). While `REPORT.md:5` honestly discloses `"hand-coded linear adjoints b <- b R^T"`, `L1207–1219` is specifically reverse-mode MSE-residual backpropagation (`b_vec = (y - h_full @ W_out) @ W_out.T`) through a linear recurrent layer + linear readout (used solely for the `Base_Commuting_Opt` baseline, followed by circle projection). No ML/autograd framework or SGD is used.
- **Transitive `scipy.stats` import:** `check_seed_disjointness.py:228–269` audits `import d430_engine` (`hits = []`), whereas Probe 4 confirms `import d430_tasks` transitively loads `scipy.optimize` and `scipy.sparse.csgraph` into `sys.modules` solely via `from scipy.stats import t as student_t` (`d430_tasks.py:34`, used only for `student_t.ppf` 95% CIs, never called for optimization).

---

### 2. `TG1` — Symmetric Mahalanobis `W = G^{-1/2}` Full `38,494`-Way OOV Retrieval (Probe 3A & Probe 3B)

- **Exact Algebraic Equivalence Verified (`Frob err = 2.58e-14`):** Two-subspace `SymMahalW` (`G = kappa P_dom + (I - P_dom)`, `r_dom = 10, kappa = 1.8`) is algebraically identical to **soft top-10-PC damping** $W = I - (1 - \kappa^{-1/2}) P_{\text{dom}} = I - 0.254644 P_{\text{dom}}$ on the train-only frequency covariance `C_freq`. Zero test-OOV leakage into `G`, `r_dom`, or `kappa` was verified (`d430_engine.py:201–215`).
- **Live Probe 3B (`n = 20` Fresh Seeds `43011–43030`, `1,280` Disjoint OOVs, `3,514` Queries, Reproduction Error `4.97e-7`):**

| `TG1` Arm (`38,494`-Way Full Vocab, `n = 20` Fresh Seeds) | Mean MRR | `SymMahalW − Arm` ± SD | W / T / L | Exact `2^20` Wilcoxon `p` |
|---|---:|---:|---:|---:|
| **`sym_mahal_w` (`r_dom=10, kappa=1.8`, d430)** | **`0.446116`** | `+0.000000 ± 0.000000` | `0/20/0` | `1.0000e+00` |
| `naive_spawn_unwhitened` (`W = I`, d430) | `0.425164` | `+0.020952 ± 0.012497` | `19/0/1` | `3.8147e-06` |
| `sym_mahal_ridge_lam02` (val-tuned `lam = 0.20`) | `0.416023` | `+0.030094 ± 0.010489` | `20/0/0` | `1.9073e-06` |
| `soft_abtt_r1_k18` (soft top-1 PC damping, `kappa=1.8`) | `0.410237` | `+0.035879 ± 0.014158` | `20/0/0` | `1.9073e-06` |
| `soft_abtt_r1_k30` (soft top-1 PC damping, `kappa=3.0`) | `0.372119` | `+0.073998 ± 0.023179` | `20/0/0` | `1.9073e-06` |
| `naive_spawn_pmi` (PMI-weighted context, `W = I`) | `0.267455` | `+0.178661 ± 0.053485` | `20/0/0` | `1.9073e-06` |
| `naive_spawn_sif` (SIF-weighted context, `W = I`) | `0.230085` | `+0.216031 ± 0.045713` | `20/0/0` | `1.9073e-06` |
| `sym_mahal_w_plus_sif` (SIF context + `SymMahalW`) | `0.226708` | `+0.219409 ± 0.047749` | `20/0/0` | `1.9073e-06` |
| `naive_centered_same` (freq mean-centered, same space) | `0.135911` | `+0.310205 ± 0.069185` | `20/0/0` | `1.9073e-06` |
| `naive_centered_dual` (freq mean-centered, dual space) | `0.129242` | `+0.316874 ± 0.067687` | `20/0/0` | `1.9073e-06` |
| `naive_abtt1_hard` (hard top-1 PC removal, `kappa=inf`) | `0.104555` | `+0.341562 ± 0.069879` | `20/0/0` | `1.9073e-06` |
| `naive_abtt10_hard` (hard top-10 PC removal, `kappa=inf`) | `0.078791` | `+0.367325 ± 0.075049` | `20/0/0` | `1.9073e-06` |

- **Why `TG1` Holds Up:** Hard ABTT (`0.0788–0.1046`), mean-centering (`0.1292–0.1359`), and even rank-1 soft damping (`0.4102`) degrade full-vocab directed `U_out / W_in` retrieval because the top-1 mode carries cross-sphere alignment between OOV context pulls (`W_in`) and frozen anchors (`U_out`). Gentle two-subspace Mahalanobis damping (`r_dom = 10, kappa = 1.8`) balances all 10 dominant hub modes relative to the 54 semantic modes and beats **every** comparator tested.

#### **[MINOR — m1] `SymMahal_Ridge` Comparator (`lam_ridge = 0.80`) Was Over-Regularized (`51.2×` Mean Eigenvalue)**
- Probe 3A measured $\operatorname{tr}(C_{\text{freq}}) = 1.000$ (`mean_eval = 1/64 = 0.0156`, `top-1 = 0.2838`, `median = 0.00695`). Setting `lam_ridge = 0.80` (`d430_tasks.py:125`) made `G_ridge = C_freq + 0.80 I` nearly isotropic (`0.425051` vs `NaiveSpawn` `0.425164`). However, even val-tuning `lam_ridge` across `{0.001..0.8}` (val peak `lam = 0.20`, val MRR `0.3234` vs `SymMahalW` `0.3401`) still yields `0.416023` on fresh test (`20/0/0` win for two-subspace `SymMahalW`). **Verdict on `TG1`: GENUINELY CONFIRMED.**

---

### 3. `TG2` — Curvature-SNR-Gated `R_w(s)` vs Single-Stage Flat `R_w` (Probe 1, Probe 3A, Probe 4)

- **Honest Null Confirmed:** Single-stage shrinkage to `R_glob` (`d430_engine.py:737, 760`) cleanly removes `d429`'s two-stage shrinkage artifact (`cont_ungated_2stage_d429` loses to `ValTuned_Flat_Rw` by `-0.013918`, `20/0/0`, `p = 1.91e-6`).
- **DOF Allocation Result (Probe 1 on raw `results_d430.json`):** `DOFMatched_Flat_Rw` (spending the exact same `746.5` operator cells on more flat words rather than 4-sector splits) significantly beats `CurvatureSNR` **both standalone** (`+0.010118 ± 0.003041`, `20/0/0`, `p = 1.91e-6`, `519.37` vs `524.67` PPL) **and inside `MKN-3`** (`+0.000266 ± 0.000448`, `15/0/5`, `p = 0.0172`, `273.233` vs `273.303` PPL), tempering `S4`'s tiny `+0.000370` nats gain over `ValTuned_Flat_Rw`.

#### **[MINOR — m2] Miscalibrated SNR Gate `tau(w)` Allows `68.3` Random-Sector False Splits (`13.3%`)**
- Probe 3A & Probe 4 confirm: `n_real_eligible = 302.9` (only ~303/512 words have `min_k n_k >= 60` in unbalanced spectral orthants), passing `78.15` (`25.8%` of eligible), whereas random 4-way splits have `n_rand_eligible = 512`, passing **`68.30` words (`13.3%`)** under the exact same `tau(w)` (`c_snr_op = 0.75`, `mean_delta_pass = 11.47` vs `mean_tau_pass = 2.21`). Because pure noise sectors trigger `68.3` false splits (degrading `RandSec_SNR` by `0.0035` nats below `ValTuned_Flat_Rw`), `S3` (`CurvatureSNR vs RandSecSNR`, `+0.003814`, `17/0/3`) reflects random-split overfitting as much as real sector signal.

---

### 4. `TG3` — Dual-Fiber `SO(d)` Multi-Slot Folding on Real WT2 `5–30` Token LR (Probe 1 & Probe 3B)

#### **[BLOCKING — B1] `TG3` Primary Confirmation (`+0.0836` nats) Reverses Completely Under a Val-Tuned Single-Slot Non-Folding Control (`-0.0156` nats, `7/0/13`), and `97.2%` of the Headline Win Does Not Come From `R_super` Folding**
- **Location:** `d430_tasks.py:1175–1250, 1307`; `REPORT.md:20, 77–91`.
- **Root Cause (Code Inspection):**
  1. `TypedDualFiberMultiSlot` (`L1240–1242`) blends `0.35 * ut + 0.30 * ho_n + 0.20 * es_n + 0.15 * bf_n` (`0.65` history weight), where `h_outer` (`L1190–1191`) is an **event-triggered salience EMA** (`a_out = 0.18` updated *only* on tokens with `sal[t] >= tau_sal`, with **zero decay across non-salient tokens** -> ~3× longer effective memory across 5–30 tokens!).
  2. In contrast, the supposedly "strongest val-locked non-folding control" `sal_ema_dual_s` (`L1249`) was hardcoded to `0.45 * ut + 0.55 * es_n` — simultaneously giving it **more** short-range weight (`0.45` vs `0.35`) and **only** a fast token-level decay (`dec = 0.94`, half-life `11.2` tokens on a `5–30` token LR task!).
- **Live Probe 3B — Strict Val-Only Tuning (`val_chunks_20[:4]`, ZERO test touched) -> Full `n = 20` Fresh Test Chunks (`4,970` LR targets, reproduction error `4.55e-7`):**
  - Strictly on `val`, tuning just `(w_ut, dec)` of single-slot non-folding `sal_ema_dual_s` selected `w_ut = 0.35, dec = 0.985` (`val NLL = 8.641930`).

| `TG3` Arm (`20` Disjoint WT2 `test` Chunks, `4,970` LR Pos) | TW NLL | Chunk Mean NLL | `Arm − MultiSlot` ± SD (`+` = MS wins) | W / T / L | Exact `2^20` `p` |
|---|---:|---:|---:|---:|---:|
| **`fair_ema_val_tuned` (`0.35 ut + 0.65 ema(0.985)`, NO spans/folding!)** | **`8.65180`** | **`8.76387`** | **`-0.015569 ± 0.047044`** | **`7/0/13`** | `7.5851e-02` |
| `fair_2scale_ema_no_spans` (`0.35 ut + 0.45 ema(.985) + 0.20 ema(.94)`) | `8.65770` | `8.76764` | `-0.011796 ± 0.037152` | `6/0/14` | `8.2550e-02` |
| **`typed_dualfiber_multislot` (`d430` primary arm)** | **`8.67308`** | **`8.77944`** | `+0.000000 ± 0.000000` | `0/20/0` | `1.0000e+00` |
| `fair_event_ema_no_spans_w65` (`0.35 ut + 0.65 h_event`, NO spans!) | `8.67344` | `8.77980` | `+0.000365 ± 0.036373` | `8/0/12` | `8.4082e-01` |
| `multislot_no_bf_only_quarantine` (`0.35 ut + 0.45 ho + 0.20 es`, NO `bf`) | `8.67507` | `8.78306` | `+0.003627 ± 0.012980` | `11/0/9` | `3.4881e-01` |
| `typed_dualfiber_rconst` (`d430` constant `R_const`) | `8.67539` | `8.78176` | `+0.002320 ± 0.003159` | `13/0/7` | `5.5809e-03` |
| `typed_dualfiber_no_rsuper` (`d430` `R_super = I`) | `8.68031` | `8.78714` | `+0.007704 ± 0.004152` | `20/0/0` | `1.9073e-06` |
| `fair_event_plus_ema_no_spans` (`0.35 ut + 0.45 h_event + 0.20 es`) | `8.68638` | `8.79186` | `+0.012425 ± 0.033994` | `15/0/5` | `5.3169e-02` |
| `multislot_no_quarantine_with_rsuper` (`h_event` + `bf_fold`, NO quarantine) | `8.68704` | `8.79074` | `+0.011303 ± 0.029993` | `14/0/6` | `5.3169e-02` |
| `fair_ema_w35_dec94` (`0.35 ut + 0.65 ema(0.94)`) | `8.75250` | `8.85458` | `+0.075144 ± 0.041503` | `19/0/1` | `3.8147e-06` |
| `sal_ema_dual_s` (`d430` handicapped control: `0.45 ut + 0.55 ema(0.94)`) | `8.76192` | `8.86306` | `+0.083626 ± 0.064904` | `20/0/0` | `1.9073e-06` |

- **Exact 3-Way Attribution of `TG3`'s Claimed `+0.083626` Win:**
  1. `sal_ema_dual_s -> no_rsuper` (longer memory via `h_outer` + `w_ut = 0.35`, **zero `R_super`**): `+0.075922` (**90.8%** of total win).
  2. `no_rsuper -> rconst` (single span-independent constant rotation `R_const`): `+0.005384` (**6.4%**).
  3. `rconst -> multislot` (genuine word/span-specific associative `R_super` folding): **`+0.002320` (2.8% of total win; `13/0/7`, `p = 0.00558`)** — and completely removing the folded buffer `bf_n` (`multislot_no_bf_only_quarantine`) is statistically indistinguishable from `MultiSlot` (`+0.003627`, `11/0/9`, `p = 0.3488`)!
  4. Worse, once `sal_ema_dual_s`'s decay is tuned on `val` (`dec = 0.985`), **plain single-slot non-folding EMA beats `TypedDualFiberMultiSlot` on 13/20 test chunks (`-0.0156` nats)**! **`TG3` CANNOT STAND AS `CONFIRMED`.**

---

### 5. `TG4` — Unit-Norm `Base x SO(20)` XOR (Part A) & Polarity Involution (Part B / `S7`) (Probe 2 & Probe 4)

#### **[BLOCKING — B2] `TG4` Part A Relies on an Undisclosed Oracle Lexical-Class Split (`[:N_n]` vs `[N_n:]`) Including Unseen `test_nouns`, Making Unit-Norm Non-Nouns Identically `0.0` Inside the Decoded 16D Role Space `P_y`**
- **Location:** `d430_tasks.py:1434–1444`; `d430_engine.py:1028–1040, 1075–1089`.
- **Root Cause (Code Inspection):** `d430` claims to fix `d429`'s zero-norm `Z[OP1]=Z[OP2]=0` degeneracy by enforcing `||Z|| = 1` for all `V_tot = 40` tokens. Yet `d430_tasks.py:1441–1443` executes:
  ```python
  Z_base_tok[:N_n] = row_l2_normalize((Z_tok[:N_n] @ P_base) @ Q_B.T)
  Z_base_tok[N_n:] = row_l2_normalize(Z_tok[N_n:] @ P_orth_Y)
  ```
  This injects **two decisive structural shortcuts**:
  1. **Oracle lexical-class routing on unseen test tokens:** `[:N_n]` contains BOTH `cal_nouns` AND unseen `test_nouns`, routing every unseen test noun to `Q_B ⊂ P_y` and every non-noun (`verbs, THE, THAT, OP1, OP2`) to `P_orth_Y ⊥ P_y` using ground-truth vocabulary indices!
  2. **Algebraic zero-norm isolation inside `P_y`:** Because `R_fb[k]` is hardcoded to block-diagonal `SO(16) ⊕ SO(4)` in the `Q_y` basis (`block_preserve=True`), `Z_base_tok[N_n:]` has **`max ||Z_base_tok[N_n:] @ P_y|| = 0.000000`** across all seeds and NEVER enters the 16D decoded role space `P_y` (`_dec(h)` only reads `h @ P_slot[s].T ⊂ P_y`)! Thus non-noun tokens remain **identically zero** in the active role dynamics while storing their unit norm in an un-decoded 4D orthogonal carrier.
- **Live Probe 2 (`seeds 43011–43015`) & Probe 4:**

| `TG4` Part A Ablation / Control (`seeds 43011–43015`) | Joint 4-Role MinPair Mean | Per-Seed Values (`43011–43015`) | Notes |
|---|---:|---|---|
| `fb_orig` (`d430` oracle `[:N_n]`/`[N_n:]` + `block_preserve`) | **`0.986000`** | `[0.99, 1.00, 0.98, 0.98, 0.98]` | `max ||Z[N_n:] @ P_y|| = 0.000000` |
| **`fb_no_block_preserve`** (same `Z_base_tok`, full `SO(20)`) | **`0.002000`** | `[0.00, 0.00, 0.00, 0.00, 0.01]` | Collapses when carrier isn't quarantined! |
| **`fb_no_oracle_split_pbase_all`** (`P_base @ Q_B.T` on ALL tokens) | **`0.002000`** | `[0.00, 0.00, 0.00, 0.00, 0.01]` | Collapses without oracle `[:N_n]/[N_n:]`! |
| **`fb_unsupervised_pos_split`** (norm threshold from `cal_raw` only) | **`0.026000`** | `[0.01, 0.00, 0.09, 0.00, 0.03]` | `test_nouns` (`0.381–0.526`) & `non_nouns` (`0.118–0.469`) overlap! |
| `rig_orig` / `rig_block_preserve` (`Rigid_O(20)`) | `0.000000` / `0.000000` | `[0.00, 0.00, 0.00, 0.00, 0.00]` | Fails even with `block_preserve=True` |
| `comm_orig_d380` (`d430` `D_lift=380, reg=1e-2`) | `0.008000` | `[0.02, 0.00, 0.00, 0.01, 0.01]` | Stalled at `sweeps=1` (`init=final=0.1694`) |
| `comm_d20_reg1e-2` (fixed `D_lift=20 < 360`, 15 sweeps) | `0.030000` | `[0.07, 0.00, 0.03, 0.02, 0.03]` | Genuine optimization (`mse 0.396->0.195`) |
| `comm_oracle_ls_upper_bound` (additive linear upper bound) | `0.014000` | `[0.00, 0.00, 0.05, 0.02, 0.00]` | Confirms Wave 14-B Thm 4 obstruction! |

- **Note on `P_Y` SVD construction:** `P_y = Vt_y[:16].T @ Vt_y[:16]` is computed strictly from calibration targets `Y_cal_m` (no oracle `Q_role` leakage, `0` `test_noun` leaks into `cal_raw`). The blocking issue is specifically the **oracle `[:N_n]` vs `[N_n:]` split** combined with zero-projection quarantine into `P_orth_Y`.

#### **[MAJOR — M3] `Base_Commuting_Opt` Numerically Stalled at `sweeps = 1` Across All `20/20` Seeds (`init_mse == final_mse`)**
- Because `D_lift = 380 > N_cal = 360` with `readout_reg = 1e-2` (`d430_engine.py:1136, 1151`), ridge regression on the random initial lifted states immediately saturates the achievable additive linear MSE (`0.169368 -> 0.169368`, `|prev - cur_mse| < 1e-7` after Sweep 1 on `20/20` seeds), leaving angles untrained. When fixed (`D_lift = 20 < 360`), `15` full sweeps genuinely drop train MSE (`0.3957 -> 0.1953`) and raise test Joint MinPair from `0.008` to `0.030`, still confirming the theoretical impossibility of commuting linear recurrences (`oracle_ls_upper_bound = 0.014`).

#### **[MAJOR — M2] `TG4` Part B (`S7`) Confounds Rank-8 vs Rank-1 Capacity With Midpoint Localization & Routes by Oracle Axis ID `m_hat[i]` on Orthogonal Midpoints (`M_true ⊥ E_pol`)**
- **Location:** `d430_tasks.py:1599, 1641–1652`; `ContinuousCurveFiberSymbolicTransport.lean:217–222`.
- **Finding:** `ContinuousCurve` Thm 4 explicitly scopes Part (b) as `k` per-pair-midpoint affine maps `affineReflect(m_i, P)` requiring provided `(m_i, P)`. In `d430_tasks.py:1641`, `AffineMidpointInvolution` receives **both** an 8-dimensional projector `P_fib_hat` **and** the ground-truth axis ID `i -> m_hat[i]`, whereas `OriginHouseholder` and `CenteredRank1_Householder` are restricted to a **single global rank-1** map (`I - 2 q q^T`). Worse, `L1599` generates `M_true[i] ∈ span(E_neu) ⊥ E_pol`, forcing $P_{\text{fib}} m_i = 0$!
- **Live Probe 2 (`n = 20` Fresh Seeds):**

| `TG4` Part B Comparator (`n = 20` Fresh Seeds, `k = 8`, `D = 32`) | Mean Norm Swap Err | Mean Neutral Drift | Single Global Map? |
|---|---:|---:|---|
| `OriginHouseholder` (rank-1, `d430`) | `0.875441` | `0.017154` | Yes (rank-1) |
| **`OriginRankK` (`I - 2 P_fib_hat`, origin-anchored, ZERO `m_i`!)** | **`0.005235`** | `0.085017` | **Yes (rank-8, `m = 0`)** |
| `GlobMeanRankK` (`affineReflect(m_glob, P_fib_hat)`) | `0.005183` | — | **Yes (rank-8, single `m̄`)** |
| `AffineMidpoint` (non-oracle nearest `m_hat[j]`) | `0.004765` | `0.074367` | No (nearest `m_j`) |
| `AffineMidpoint` (`d430`, **oracle axis ID `m_hat[i]`**) | `0.004765` | `0.074367` | No (**oracle `i`**) |
| *[Sanity check: generic `M_i ⊄ E_neu` (not `⊥ E_pol`), 5 seeds]* | *`AffineOracle = 0.000000` vs `OriginRankK = 0.348786`* | — | *Midpoint only matters here!* |

Thus **`99.95%`** of `S7`'s `+0.870676` delta is rank-8 vs rank-1 Bessel ceiling (`0.8754 -> 0.0052`), NOT origin-anchoring vs affine midpoint localization (`0.0052 -> 0.0048`), because `M_true ⊥ E_pol` rendered the affine midpoint term nearly vacuous!

---

### 6. `TG5` — Strictly-Disjoint Contrastive `J+ - alpha J-` Multi-Hop `Z_math` (Probe 2 & Probe 4)

- **Honest Null & Disjointness Verified:** `0.00%` cross-fold overlap (`1,761/1,761` unique entities), `Contrastive` loses AUC on `20/20` folds (`-0.048039`, `p = 1.91e-6`), and `S10` Swap Win (`+0.065602`, `19/0/1`, `p = 4.77e-5`) reproduces identically.

#### **[MAJOR — M5] `TG5` Goldilocks Window Mischaracterization, `V_neg` Centroid Collapse, and Two-Chain Concentration of `S10`**
1. **Goldilocks Window Claim vs Reality (Probe 2):** `d430_tasks.py:197` labels `alpha = 0.50` `"val-locked inside Goldilocks (c^2, 1/c^2)!"`, yet empirical `c = 0.70972 -> c^2 = 0.50370 > 0.50` (`alpha = 0.50` is actually *below* the window!). Worse, **inside** `(c^2, 1/c^2)`, AUC collapses *below random chance `0.50`*:

| `alpha` | Dev `QW_AUC` | Dev `Unw_AUC` | Dev `QW_Swap` | Fresh `QW_AUC` | Fresh `Unw_AUC` | Fresh `QW_Swap` | Fresh `Unw_Swap` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.00` (`PosOnly`) | `0.717776` | `0.729227` | `0.670771` | **`0.723720`** | **`0.741928`** | `0.523799` | `0.599988` |
| `0.10` | `0.721207` | `0.730145` | `0.653632` | `0.722126` | `0.739762` | `0.530612` | `0.602414` |
| `0.25` | `0.727835` | `0.730499` | `0.623862` | `0.714290` | `0.734705` | `0.553139` | `0.605513` |
| `0.50` (locked, `< c^2`) | `0.751869` | `0.727663` | `0.707671` | `0.674537` | `0.707691` | **`0.588416`** | **`0.609516`** |
| `0.75` (inside Goldilocks) | `0.449254` | `0.542929` | `0.569880` | `0.556951` | `0.625790` | `0.555969` | `0.591360` |
| `1.00` (inside Goldilocks) | `0.332676` | `0.445658` | `0.618405` | `0.448944` | `0.522130` | `0.581466` | `0.595782` |
| `1.50` (inside Goldilocks) | `0.325507` | `0.410745` | `0.653218` | `0.439490` | `0.503139` | `0.560200` | `0.595445` |

2. **`V_neg[u]` Collapses to a Constant Centroid:** Because `d430_tasks.py:1803` averages *all* non-target tails in `t_pool`, `mean cos(V_neg[u], global_centroid)` is **`0.9979–0.9997`** across 7 of 9 relations (`P27: 0.9993`, `P17: 0.9994`, `P47: 0.9997`, `P495: 0.9979`). Subtracting $\alpha \bar{v}_p$ removes baseline tail popularity (inducing `ContinuousCurve Thm 5b`'s target bias past `z_pos` and crashing `P27->P150->P47` AUC by **`-0.2637`**!), while acting as mean-centering in pairwise swaps.
3. **`S10` Swap Win Is Two-Chain Concentrated:** On canonical `fresh_test`, Contrastive **loses Swap Accuracy on 6 of 10 chains** (`Unw Swap` is only `+0.0095`: `0.6095` vs `0.6000`). `S10`'s `+0.0656` QW win comes almost exclusively from two `P27` (citizenship, 17 country hubs) chains (`P27->P150`: `+0.1321`, `n_q=456`; `P27->P47->P150`: `+0.1756`, `n_q=530`, together `45.3%` of query weight), matching the hub-cluster bootstrap CI crossing zero (`[-0.146, +0.058]`).

---

### 7. `TG6` — Full-Vocab `38.4k` Geometric Context + Burstiness Cache Hybrid (Probe 1, Probe 3A, Probe 3C)

#### **[MAJOR — M1] Pure-Symbolic Multi-Scale & Bigram Caches Tie or Obliterate `Hybrid` Overall, Spherical EMA Alone Hurts NLL, and Gibbs Tilting Regresses Top-1/MRR/Repeat/`<unk>` — Despite Genuine Novel In-Vocab Generalization**

1. **Live Probe 3C Part 1 — Pure-Symbolic Val-Tuned Caches Across ALL `20` Fresh Test Chunks (`231,404` Positions, Zero Geometry, Zero Test Tuning):**

| `TG6` Model (`V = 38,430`, ALL 20 Test Chunks) | TW All NLL (PPL) | Novel `c_w=0` NLL (PPL) | `Model − Hybrid` (`+` = Hybrid wins) | W / T / L | Exact `2^20` `p` |
|---|---:|---:|---:|---:|---:|
| `mkn3` (no cache) | `5.676348 (291.882)` | `8.469832 (4768.715)` | — | — | — |
| `d430_unicache` (`dec=0.995, lam=0.20`) | `5.317181 (203.809)` | `8.692976 (5960.894)` | `+0.034052 ± 0.011336` | `20/0/0` | `1.9073e-06` |
| `d430_unicache_plus_unimix` (`0.06 P_uni`, smoothing check) | `5.330332 (206.507)` | `8.680926 (5889.496)` | `+0.047005 ± 0.013537` | `20/0/0` | `1.9073e-06` |
| `val_tuned_unicache` (`dec=0.998, lam=0.22`) | `5.303524 (201.044)` | `8.718294 (6113.737)` | `+0.020541 ± 0.015110` | `18/0/2` | `2.6703e-05` |
| **`val_2scale_unicache` (`0.08@0.98 + 0.16@1.0`, PURE SYMBOLIC!)** | **`5.284608 (197.277)`** | `8.744269 (6274.625)` | **`+0.000883 ± 0.015116`** | **`11/0/9`** | **`9.5633e-01`** |
| **`d430_hybrid_mkn3_cache_geom_context`** | **`5.283044 (196.969)`** | **`8.480066 (4817.766)`** | `+0.000000 ± 0.000000` | `0/20/0` | `1.0000e+00` |
| **`val_uni_plus_bicache` (`0.15 uni + 0.20 bi`, PURE SYMBOLIC!)** | **`5.068007 (158.857)`** | `8.826618 (6813.209)` | **`-0.216759 ± 0.072628`** | **`0/0/20`** | **`1.9073e-06`** |

2. **Live Probe 3C Part 2 — 9-Arm Geometric Component Ablation (`5` Fresh Test Chunks `43011–43015`, `n = 64,974`, exact reproduction err `<= 3.35e-7`):**

| `TG6` Component Ablation (`n = 64,974`) | All NLL | `ΔNLL` vs Base | PPL | Top-1 | MRR | `Rep>0` NLL | `Nov=0` NLL | `Nov_InVoc` | `Nov_<unk>` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `mkn3_unigram_cache` (baseline) | `5.25892` | `+0.00000` | `192.273` | `0.19505` | `0.28613` | `4.3830` | `8.5599` | `8.5653` | `3.6406` |
| **`hybrid_full_repro` (`d430` exact)** | **`5.21899`** | **`+0.03993`** | **`184.747`** | `0.19205` | `0.28418` | `4.3891` | **`8.3466`** | **`8.3515`** | `3.9365` |
| `abl_unigram_mix_only` (`P_uni` mix, 0 geom) | `5.27382` | `-0.01491` | `195.161` | `0.19411` | `0.28472` | `4.4043` | `8.5507` | `8.5561` | `3.6593` |
| **`abl_ema_bw_only` (`b_w_sem` ONLY, no local gauge)** | **`5.26501`** | **`-0.00610`** | **`193.449`** | `0.19366` | `0.28536` | `4.4322` | `8.4035` | `8.4087` | `3.7201` |
| **`abl_local_gauge_only` (`Q_flat_val` ONLY, NO `b_w_sem`!)** | **`5.22122`** | **`+0.03770` (94.4%)** | **`185.159`** | `0.19379` | `0.28547` | **`4.3568`** | `8.4791` | `8.4841` | `3.8708` |
| `abl_static_atlas_only` (`u_cur @ W_in.T` ONLY) | `5.23614` | `+0.02277` (57.0%) | `187.944` | `0.19211` | `0.28371` | `4.3862` | `8.4394` | `8.4444` | `3.8732` |
| `abl_local_no_rw_identity` (`b_w_sem` + `c_ctx`, `R_w = I`) | `5.23923` | `+0.01968` (49.3%) | `188.525` | `0.19109` | `0.28303` | `4.4161` | `8.3416` | `8.3465` | `3.9139` |
| `abl_tilt_only_no_pgeom` (`lam_g = 0`) | `5.23219` | `+0.02672` (66.9%) | `187.203` | `0.19200` | `0.28396` | `4.3823` | `8.4352` | `8.4402` | `3.8897` |
| **`abl_pgeom_mix_only_no_tilt` (`b_bw=b_f=0`)** | `5.23324` | `+0.02568` (64.3%) | `187.398` | **`0.19505`** | **`0.28633`** | `4.3832` | `8.4367` | `8.4419` | `3.6941` |
| **`hybrid_on_2scale_unicache` (orthogonality check!)** | **`5.19462`** | **`+0.06430`** | **`180.299`** | `0.19165` | `0.28378` | **`4.3454`** | `8.3950` | `8.3999` | `3.9904` |

3. **Key Mechanistic Conclusions on `TG6`:**
   - **What IS Genuinely Real:** (i) The `c_w = 0` win (`+0.2138` nats on `novel_in_vocab`, `n = 13,610`) is **100% genuine in-vocab semantic generalization** (`novel_<unk>` degrades `-0.296` nats; `abl_unigram_mix_only` hurts overall PPL); (ii) `R_w` Procrustes operators genuinely contribute `+0.02025` nats (`50.7%` of the gain: `5.2190` vs `5.2392` at `R_w = I`); (iii) Geometric context IS genuinely orthogonal to stronger caches (`hybrid_on_2scale_unicache` improves to `180.30` PPL vs `184.75`!).
   - **What Breaks the Unqualified Claim:** (i) A pure-symbolic 2-scale unigram cache already ties `Hybrid` overall (`197.28` vs `196.97` PPL, `p = 0.956`), and a classic pure-symbolic Unigram+Bigram cache beats it by `-38.1` PPL (`20/20`); (ii) ContinuousCurve Thm 2 spherical EMA `b_w_sem` *alone* **hurts** overall NLL (`-0.0061` nats), while local gauge `Q_flat_val` without `b_w_sem` captures **`94.4%`** of the win; (iii) Across all 20 chunks (Probe 1), `Hybrid` **significantly regresses** `repeat c_w > 0` (`-0.0180` nats, `4/0/16`, `p = 2.61e-4`), `<unk>` (`-0.1280` nats, `0/0/20`, `p = 1.91e-6`), Top-1 (`-0.00385`, `1/0/19`, `p = 3.81e-6`), MRR (`-0.00281`, `1/0/19`, `p = 2.67e-5`), and Top-5 (`-0.00128`, `4/0/16`, `p = 0.040`). Probe 3C shows 100% of this Top-1/MRR regression is caused by additive Gibbs tilting perturbing top-100 stopwords (`Top-1 0.3457 -> 0.3311`, `NLL 3.191 -> 3.301`), while content words (`w >= 100`) strongly improve (`NLL 7.484 -> 7.279`, Top-1 `+24.6%`, MRR `+16.3%`). Using mixture-only (`abl_pgeom_mix_only_no_tilt`) eliminates the Top-1/MRR regression completely (`0.19505 / 0.28633`).

---

## Issue Register & Mandatory Remediation Checklist

| ID | Severity | Rung / Component | Summary | Required Fix Before Acceptance |
|---|---|---|---|---|
| **B1** | **BLOCKING** | `TG3` | Val-tuned single-slot non-folding `sal_ema_dual_s` (`w_ut=0.35, dec=0.985`) **beats** `TypedDualFiberMultiSlot` (`8.6518` vs `8.6731`, `7/0/13`); `97.2%` of `+0.0836` win is non-`R_super`. | Re-design & re-lock `TG3` against val-tuned single/multi-scale non-folding EMA and event-EMA controls, and make `MultiSlot vs R_const` (or vs matched-timescale non-folding EMA) the primary contrast. |
| **B2** | **BLOCKING** | `TG4` Part A | Oracle `[:N_n]/[N_n:]` split (applied to unseen `test_nouns`) + `SO(16)⊕SO(4)` quarantine makes all unit-norm non-nouns identically `0.0` inside `P_y`; removing either collapses `0.986 -> 0.002–0.026`. | Remove oracle `[:N_n]/[N_n:]` routing completely (use purely unsupervised/calibration-only token representation or non-zero projection into `P_y`) and re-run under new pre-fresh lock. |
| **M1** | **MAJOR** | `TG6` | Pure-symbolic 2-scale unigram cache ties `Hybrid` (`p=0.956`) & Uni+Bi cache beats it `-38.1` PPL (`0/0/20`); `b_w_sem` alone hurts overall NLL (`-0.0061`); Gibbs tilt significantly regresses Top-1/MRR (`1/0/19`) on stopwords. | Add 2-scale & Uni+Bi symbolic caches as baselines, test geometric orthogonality *on top of* them, include component ablations (`local_gauge_only`, `ema_only`, `mix_only`), and report Top-1/MRR/stopword vs content-word tradeoffs honestly. |
| **M2** | **MAJOR** | `TG4` Part B (`S7`) | Rank-8 + oracle `m_hat[i]` compared vs rank-1 global reflection on `M_true ⊥ E_pol`; single global origin rank-8 `I - 2 P_fib` gets `0.0052` vs `0.0048` (`99.95%` is rank, not midpoint). | Include `OriginRankK` (`I - 2 P_fib_hat`) and non-oracle midpoint routing as controls, and test generic non-orthogonal `M_true ⊄ E_neu` to isolate midpoint localization from rank. |
| **M3** | **MAJOR** | `TG4` Part A | `Base_Commuting_Opt` (`D_lift=380 > N_cal=360`) stalled at `sweeps=1` (`init_mse == final_mse`) on `20/20` seeds. | Use `D_lift < N_cal` (or increased `N_cal`) so `Base_Commuting_Opt` genuinely optimizes angles across sweeps. |
| **M4** | **MAJOR** | `REPORT.md` / `S9` | Headline `Secondary BH-FDR: 12/12` and table `YES` count significant reversal `S9` (`5/0/15`, `-0.0130`, `direction_matched=False`) as positive. | Filter secondary confirmation count by `direction_matched and significant_at_q_0_05` (`11/12` confirmed, `1/12` significant reversal). |
| **M5** | **MAJOR** | `TG5` | `alpha=0.50` is below `c^2 = 0.5037` (not inside Goldilocks; inside window AUC `< 0.50`); `V_neg` collapses to constant centroid (`cos=0.999`); `S10` loses `6/10` chains and relies on 2 `P27` chains. | Report exact `alpha < c^2` boundary, per-chain `S10` heterogeneity, and use entity-specific hard negatives rather than full-pool tail mean if re-testing Thm 5. |
| **m1** | **MINOR** | `TG1` | `SymMahal_Ridge` `lam=0.80` is `51.2×` mean eigenvalue (though val-tuned `lam=0.20` still loses `20/0/0` to `SymMahalW`); note exact equivalence to soft top-10-PC damping. | Tune `lam_ridge` on `val` and state the exact `W = I - (1 - kappa^{-1/2}) P_dom` identity explicitly. |
| **m2** | **MINOR** | `TG2` | `tau(w)` allows `68.3/512` random-sector splits; `DOFMatched_Flat_Rw` also beats `CurvatureSNR` inside `MKN-3` (`15/0/5`, `p=0.0172`). | Disclose `DOFMatched` win inside `MKN-3` and random-sector false-pass rate (`13.3%`). |
| **m3** | **MINOR** | Purity / AST | Disclose MSE-residual BPTT in `Base_Commuting_Opt` (`d430_engine.py:1207–1219`) and transitive `scipy.stats -> scipy.optimize` import in `d430_tasks.py`. | Document explicitly in scope/hygiene notes (or compute Student-t critical value analytically for `df=19` to keep `sys.modules` 100% free of `scipy.optimize`). |

---

VERDICT: MAJOR_ISSUES | 2 Blocking, 5 Major, 3 Minor
