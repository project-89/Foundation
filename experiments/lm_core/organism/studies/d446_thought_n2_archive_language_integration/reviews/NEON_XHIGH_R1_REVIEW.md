# HOSTILE SENIOR REFEREE FORENSIC AUDIT — Stage S11 (`d446_thought_n2_archive_language_integration`)

- **VERDICT:** **`MAJOR_REVISIONS`** *(Do **NOT** certify Stage S11 as `PASS`; **REJECT `TNAL-4`** as currently constructed, and require code fixes + fresh re-lock for `TNAL-2`, `TNAL-3`, and `TNAL-4` before any confirmatory sign-off.)*
- **FINDING COUNTS:** **`3 Blockers / 4 Majors / 3 Minors`**
- **WORKTREE INTEGRITY:** Strictly read-only audit confirmed (`git status -s` clean, zero `__pycache__`/`*.pyc` created).

---

## 1. Custody, Lock, Parity, Seed Disjointness & Exact Statistics — **PASS (SPOTLESS)**

1. **Git Custody (`git log -n 3 --stat`):**
   - Lock commit `f253415cbb1b7b28651637c97a481513fd6cb228` sealed all 7 study `.py` files + 5 dev artifacts + `PREREG_LOCK.json` with `fresh_files_present_at_lock: []`.
   - Fresh commit `76ae24ad19eb224e69d391581e80c1bfb25b0f1a` added ONLY `REPORT.md`, `artifacts/py_pyo_parity.json`, `audit_extract.json`, `results_d446.json` — zero post-lock edits to code or dev artifacts.
2. **Pre-Fresh Lock (`run_d446.py --verify-lock`):**
   - `verified: true`, `17/17` SHA-256 verified, `selection_sha256_verified: true` (`f12cf244e03053981b404daf416b27108e31ec8b4464c583ab0cadde23557f53`), `lock_sha256 = 0828b786bfc05e715dc24e39d900a3164f454770778512e74390febc56bd036a`.
3. **Live `python3 == python3 -O` Bit-Exact Parity & Reproducibility (Seed `44611`):**
   - `python3` SHA-256: `ac7ee6aa75c757881562587cc1e81970bfd2814fa3129117ba47e4819e799f83`
   - `python3 -O` SHA-256: `ac7ee6aa75c757881562587cc1e81970bfd2814fa3129117ba47e4819e799f83`
   - Stored `results_d446.json["per_seed"][0]` SHA-256: `ac7ee6aa75c757881562587cc1e81970bfd2814fa3129117ba47e4819e799f83` (`py == pyO == stored: True`).
4. **Seed Disjointness (`artifacts/seed_disjointness.json`):**
   - `DEV_SEEDS = 44601..44605`, `FRESH_SEEDS = 44611..44630`, `self_disjoint: true`, disjoint across `46` prior stages (`d400..d445`), `0` overlaps across `18,172` JSON and `2,222` PY files.
5. **Independent `2^20` DP Wilcoxon + Holm + BH-FDR Recomputation from `results_d446.json`:**
   - All 4 primary contrasts (`20/0/0` W/T/L): `num = 2 / 1,048,576`, `raw p = 1.907e-06`, `Holm p_adj = 7.629e-06` (`max |recomp - stored| = 0.00e+00`):
     - `TNAL-1`: `mean = +0.410625, sd = 0.055942, range = [+0.2875, +0.4875]`
     - `TNAL-2`: `mean = +0.267188, sd = 0.075742, range = [+0.0938, +0.3958]`
     - `TNAL-3`: `mean = +0.105278, sd = 0.016270, range = [+0.0639, +0.1333]`
     - `TNAL-4`: `mean = +0.118490, sd = 0.008395, range = [+0.1076, +0.1319]`
   - All 6 secondary contrasts (`20/0/0` W/T/L): `raw p = 1.907e-06`, `BH q = 1.907e-06` (`max |recomp - stored| = 0.00e+00`).
6. **Code Purity (`d446_body.py`):**
   - Literally `0` bare `assert`s across all executed files; literally `0` `np.linalg`, `0` `argmax`/`argmin`/`argsort`/`sort`, `0` `scipy`/`torch`/`pickle`, and `0` `if arm ==`/`if regime ==` branches in `d446_body.py`. (`np.linalg` is properly quarantined in `d446_vault.py` for spectral checks / comparator fitting; `np.argsort` appears only once in `d446_probes.py:1996` inside the Wilcoxon ranker.)

---

## 2. Forensic Findings (Live Counterfactual Probes on Fresh `n = 20`, Seeds `44611..44630`)

### BLOCKERS (3)

#### **BLOCKER-1 (`TNAL-4`): Construction-Guaranteed Tautologies (`4C` DFA==Regex, `4B-Z2` Constant-True Strawman), Zero Cross-Mechanism Integration, and Non-Falsifiable Gates 7 & 8**
- **Locations:** `d446_probes.py:1154-1160`, `1194-1231`, `1428-1441`, `1529-1568`, `1576-1615`; `run_d446.py:106-107`, `496-503`.
- **1A — `4C` Shared Generator/Scorer Tautology:**
  - At `d446_probes.py:1529-1539`, the `4phase` arm masks decoding using `interrog_step_4phase(ph_4, _TOK_CATS[tid]) is not None`, which IS the exact DFA for the scoring regex `^wh aux subj mainVerb(?: (?:obj|other))*$` (`d446_probes.py:1154`).
  - **Live Probe Output:** Feeding **pure uniform random noise** (`p_noise ~ U(0.01, 1.0)`, zero language model!) through the `4phase` mask yields **`500/500 (100.00%)`** regex pass!
  - Meanwhile, `fact_embs` (`d446_probes.py:1194`) are 8 orthonormal vectors in `R^16` with `cue_noise = 0.68 / sqrt(16) = 0.17` (>5.8σ separation), yielding **`960/960 (100.00%)`** retrieval in `4C` and **`1280/1280 (100.00%)`** retrieval in `4B` across all 20 fresh seeds. Thus `4C` `Full = 1.0000` (zero variance) and `4B-PoE` `Full = 1.0000` (zero variance) are practically deterministic, while `Ablate_BannedMainVerb_Only` is mathematically guaranteed `0.0000` (bans `mainVerb` on a regex requiring `mainVerb`) and `Ablate_UnconstrainedNo4Phase_Only` is restricted to a single position-blind bias on `{aux, mainVerb}` which crashes to `0.0000` for `bias >= 0.7670` (`log(p_wh/p_did)` at Step 0).
- **1B — `4B-Z2` Hardcoded Constant-True Strawman Ablation:**
  - At `d446_probes.py:1224` & `1436-1437`, the `NoZ2` ablation reads `er_overlap ~ Uniform(0.75, 0.98)` (generated completely independent of `same_pol`) and predicts `er_overlap >= 0.50`!
  - **Live Probe Output:** `er_overlap range = [0.7506, 0.9799]` vs `er_thresh = 0.50` -> `pred_same` is **IDENTICALLY `True` on `1,280/1,280` queries**, yielding exact **`0.500000` (`min = 0.500000, max = 0.500000`)** across all 20 fresh seeds! This accounts for `+0.248` of the `+0.4336` `S6` contrast and directly inflates Gate 8 (`vsSG >= 0.25`) and Gate 7 (`minAblMargin >= 0.08`).
- **1C — Zero Integration Across `4A`/`4B`/`4C` (and Zero Cross-Organ Runtime Integration Across `TNAL-1..4`):**
  - `4A` (20-D Gaussian classification), `4B-PoE` (5-step hardcoded toy transition table), `4B-Z2` (4-D quaternion dot-product sign), and `4C` (5-step DFA mask) share **ZERO state, ZERO `SO(64)` wire, ZERO `Pacemaker`, and ZERO `FoldCoreArchive`**. `evaluate_tnal4_seed` (`d446_probes.py:1599-1615`) literally copy-pastes unchanged scalar subscores into `_pack(a, b, c) = (a + b + c) / 3.0`.
  - Furthermore, in `4A`, our live probe confirmed **`7,680/7,680 (100.00%)`** exact prediction agreement between `spd_lohe_polysemy_decide` and textbook closed-form regularized Fisher LDA `sign(q^T (Sigma_w + lam I)^{-1}(m_1 - m_0))` (`SPD = 0.9467`, standard linear ridge `= 0.9444`, Euclidean centroid `= 0.5910`, diag whitening `= 0.6033`).
  - Across `evaluate_single_seed` (`d446_probes.py:1915-1918`), `TNAL-1..4` are 4 disconnected benchmark suites with no shared live organism state.

---

#### **BLOCKER-2 (`TNAL-3`): Missing Equal-Budget Online Whitening Awake Comparator Shatters Gate 5 (`vsAwakeMerge >= 0.08`), Plus Byte-Accounting Discrepancy & Wire-Free Unsupervised Tie**
- **Locations:** `d446_probes.py:852-1070` (`893-898`, `957`, `985-986`, `1021`, `1037`); `run_d446.py:104`, `488-491`.
- **2A — Sleep vs Awake Margin Collapses from `+10.9 pp` to `+2.9..+3.2 pp` Under Equal-Budget Online Whitening:**
  - Notice in the author's own table (`REPORT.md:69-71`): `Sleep_NoOrth_Ablation` (`0.7817`) actually **LOSES** to flat `AwakeOnlineMerge_EqualCap72` (`0.7843`)! The entire `+10.89 pp` reported gain of `Sleep_OrthDenoise_Archive` (`0.8932`) came from giving Newton-Schulz whitening (`offline_sleep_orth_page_ns`) ONLY to `Sleep`, while denying ANY whitening to `AwakeOnlineMerge_EqualCap72`!
  - **Live Probe Output (pure-physics `newton_schulz_inv_sqrt`, flat 72 slots, ZERO sleep, ZERO day labels, ZERO pages, hyperparameters strictly tuned on `DEV_SEEDS 44601..44605`, evaluated on all 20 fresh seeds `44611..44630`):**
    - `AwakeOnlineMerge` + online `48x48` covariance whitening `K_w = K @ (K^T K + 0.15 I_48)^{-1}` (online Sherman-Morrison rank-1 updateable!) inside the EXACT same `c0_associative_recall_lohe` (`w_ctx = 0.5`): **`0.8608`** (`D1=0.861, D2=0.865, D3=0.866, D4=0.852`) -> `Sleep - Awake` drops from **`+0.1089`** to **`+0.0324`** (`18/20` wins) — **FAILING Empirical Gate 5 (`vsAwakeMerge >= 0.08`) by 2.5×!**
    - Same online `48D` whitener + smooth online context gate (`lam = 0.15, wc = 2.0`): **`0.8644`** (`D1=0.866, D2=0.865, D3=0.871, D4=0.857`) -> `Sleep - Awake = +0.0288` (`17/20` wins)!
    - *(Genuine residual finding: `Sleep_OrthDenoise_Archive` DOES retain a real `+2.9 to +3.2 pp` sub-dimensional page-orthogonalization advantage because `18 < 48 < 72`, allowing exact biorthogonal duals `K_orth K^T ≈ I_18` per 18-slot page whereas 72 flat keys in `R^48` are overcomplete. That real effect is `~+3 pp`, NOT `+10.9 pp`.)*
- **2B — Wire-Free, Day-Label-Free Unsupervised Clustering Exactly Ties `Sleep_OrthDenoise_Archive` (`0.8932`):**
  - **Live Probe Output:** Deterministic 4-means clustering on raw noisy `c_mean` (`72 x 48`, ZERO day labels, ZERO `c0`, ZERO `SO(64)` wire!) followed by per-cluster `offline_sleep_orth_page_ns` achieves **`0.8932`** (`D1=0.886, D2=0.888, D3=0.902, D4=0.897`) — **exact tie to 4 decimal places** with `Sleep_OrthDenoise_Archive`! Thus `S4` (`+0.6649` wire-frozen drop) exists solely because `Sleep_OrthDenoise_Archive` ignores `c_mean` and hard-routes exclusively via `c_hat = wire(c0)`.
- **2C — Inaccurate `key_bytes` Accounting (`36,864 B` Receipt):**
  - `AwakeOnlineMerge_EqualCap72` actually holds `k_act (72x48)` + `c_act (72x48)` = `96 float64/slot = 55,296 bytes`, yet `d446_probes.py:1021` hardcodes `key_bytes = n_hot * cfg.dim * 8 = 36,864 B`. Conversely, `Sleep_OrthDenoise_Archive` folds `(keys64, keys64)` (duplicate values in `FoldCoreArchive`) + `4x48` `c_hat` anchors + `symbolic_fiber` JSON while reporting `36,864 B`. (Also verified `use_real_vault=True` vs `False`: `diff = 0.00e+00`; `gamma_lat=0.0` vs `0.012`: `Sleep_Orth` `0.8933` vs `0.8932`, `AwakeMerge` `0.7586` vs `0.7843` — `gamma_lat` actually *helped* `AwakeMerge` by `+2.6 pp`!)

---

#### **BLOCKER-3 (`TNAL-2`): Zero-Skew Involution Bug in `fit_optimal_commuting_so_pair` Cripples `AbelianCommutingWire_Null` by `-27 to -31 pp`, Breaking Empirical Gate 4**
- **Locations:** `d446_vault.py:168-251` (specifically line `195`); `d446_probes.py:670-683`; `run_d446.py:103`, `484-487`.
- **Root Cause:** `fit_optimal_commuting_so_pair` extracts the joint torus eigenframe `U_c` strictly from the skew combination `k_comb = 0.5*(ra - ra.T) + 0.37*(rb - rb.T) + 1e-4*k_brk`. In `D_4`, reflection `R_f` is an **involution** (`R_f^2 = I => R_f = R_f^T`), so its true skew part is **IDENTICALLY ZERO** (`||R_true_f - R_true_f^T||_F = 1.6368e-15`)! The learned `||R_hat_f - R_hat_f^T||_F = 8.8983` is pure noise from the 40-D complement, so `fit_optimal_commuting_so_pair` ignores the symmetric eigenspaces of `R_f` (`tr_align = 47.99`), crippling `AbelianCommutingWire_Null` to `all = 0.3375, L34 = 0.3492`.
- **Live Probe Outputs (20 fresh seeds `44611..44630`, exact `SO(48)` commuting wires `||[R_a, R_b]||_F <= 2.2e-14`, `||R - I||_F > 8.5`):**
  - `Main StrictMin_NonAbelian_N2_Steerer`: `all = 0.8286` (`L2=0.6219, L3=0.9141, L4=0.9500, L34=0.9320`)
  - `Orig AbelianCommutingWire_Null`: `all = 0.3375`, `L34 = 0.3492` (`tr_align = 47.99`)
  - **Learned Alternating-Procrustes Commuting `SO(48)`** (fit from the EXACT same `(ops_main[0], ops_main[1])`, ZERO oracle!): **`all = 0.6089`** (`+27.14 pp`!), **`L34 = 0.6562`** (`+30.70 pp`!, `tr_align = 67.01`) -> cuts `L34_vs_Abelian` from `+0.5828` to **`+0.2758 < 0.30` — FAILING Empirical Gate 4 (`L34_vs_Abelian >= 0.30`)!**
  - **Learned 8D-Commuting `SO(48)`** (using `e_basis`, which all arms receive): `all = 0.5703, L34 = 0.6273` (`comm = 4.56e-15`).
  - **Oracle `Z_4 x Z_2` Commuting `SO(48)`** (exact commuting Abelian group on the 8 states): **`all = 0.7255, L34 = 0.8164`** (shrinking the non-Abelian `L34` gap to just **`+0.1156`**!), proving closed-loop per-hop replanning lets commuting wires recover from reflection mismatches on `D_4`.
  - **Unprojected Linear Ridge (no `SO`):** `all = 0.6620, L34 = 0.7086`.
  - **8x8 Tabular Ridge in `e_basis` (no `SO(48)` wire):** **`all = 0.7984, L4 = 0.9578`** (beats `Main` `0.9500` on `L=4`!), `L34 = 0.9062`.

---

### MAJORS (4)

#### **MAJOR-1 (`TNAL-2`): `StrictMinPotentialS1x3` Hessian Is Operational Only for a Post-Hoc `<0.05` Radius Filter, NOT Multi-Hop State Retention**
- **Locations:** `d446_probes.py:614`, `636-640`.
- At every hop, discrete `s_cur = d4_group_apply(a_exec, s_cur)` carries state, and `theta_pert` is freshly teleported to `pot.root_thetas[s_cur] + ep["hop_perts"][hop]` (`[-0.16, +0.16]^3`).
- **Live Probe Output (20 fresh seeds):**
  - `normal` (`24` RK4 steps): `basin(<0.05) = 0.8286`, `discrete(s_cur == sg) = 0.8286`, `max(1 - phi[s_cur]) = 0.0000`.
  - `no_relax` (`0` RK4 steps — deleting `relax_rk4` completely!): `discrete(s_cur == sg) = 0.8281` (**`-0.0005`**, literally 1 episode in 1,920!), `max(1 - phi[s_cur]) = 0.0180`; only `basin(<0.05)` drops (`0.0161`) because raw `hop_perts` has radius ~0.16.
  - `saddle` (`alpha_2 = -1.0`, making all 8 roots unstable maxima/saddles with `lambda_min(H) < 0`): STILL achieves **`0.7443`** discrete steering (`s_cur == sg`)!

#### **MAJOR-2 (`TNAL-1`): `PacemakerOscillator` Is Unablated & Structurally Decoupled from the Loop (Bit-Exact Identical to a Constant Boolean)**
- **Locations:** `d446_probes.py:348-396` (specifically `361`, `371`).
- **Live Probe Output (20 fresh seeds):**
  - Replacing `PacemakerOscillator` with a dummy boolean `(gate_t0=True, gate_k=False)` (zero ODE) is **bit-for-bit identical** (`0.994375`, `max abs diff = 0.00e+00` across 20 seeds).
  - No arm in `TNAL-1` ablates the pacemaker (our live counterfactuals confirm `GateAlwaysOpen = 0.4897` and `Subthreshold rho=0.20 = 0.4897`).
  - Manual `pm.reset_onset()` inside `for b_idx in (0, 1):` (`d446_probes.py:361`) prevents autonomous phase wraparound: without that manual per-branch reset, `pm` fires at step 1 of branch 1 (`8 + 1 = 9` ticks = `2π`) and wipes `I_outer` with `x_off = 0`, dropping accuracy to `0.9628`.
  - Scope note: once `(R_hat_A, R_hat_B, M_hat)` are learned from 1-step pairs, the 8-step counterfactual comparison reduces mathematically to a fixed bilinear form `sign(x_outer^T M_hat^T (W0_hat - W1_hat) s0)` (an oracle-labeled 80/80 bilinear classifier hits `1.0000`, while stateless linear fails at `0.5069`).

#### **MAJOR-3 (Hyperparameter Hygiene): False `all_core_hyperparams_strictly_interior = True` via Leftmost Tie-Breaking on Flat Right-Boundary Plateaus**
- **Locations:** `d446_probes.py:1651-1668`, `1839`, `1857-1884`; `artifacts/dev_selected_hyperparams.json:232-242`, `370-377`, `560-564`.
- `_pick_best_grid` uses strict `>` (`sc > best_val + 1e-12`), selecting the leftmost index of a flat right-boundary tie and flagging it `strictly_interior = True`:
  1. `tnal2_main`: `lam_trans = 10.0 == 50.0 == 400.0 == 0.85625` on dev! Since `polar(Y^T X (X^T X + lam I)^{-1}) -> polar(Y^T X)` as `lam -> +inf`, our live fresh sweep confirmed `lam = 0.0 (pure polar(Y^T X)): 0.8276`, `10.0: 0.8286`, `50.0: 0.8276`, `400.0: 0.8281`, `10^5: 0.8276`. This is a right-boundary plateau at `lam -> +inf`.
  2. `tnal2_cc`: `50.0 == 400.0 == 0.5875` on dev (and `d446_probes.py:1839` overrides `50.0` with `10.0`; fresh `0.5359` vs `0.5365`).
  3. `tnal4_sg` (`sg_theta`): On `seq_len = 5`, `g_cnt/5 in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}`, so `0.88 == 0.96 == 1.00 == 0.665625` identically on dev (confirmed live)!

#### **MAJOR-4 (`TNAL-4B`): `SentenceThresholdGate` Throttled by Arbitrary `n_samples = 4` Budget + `"the"` Shift Confound**
- **Locations:** `d446_probes.py:202`, `1317`, `1405-1422`.
- **Live Probe Output (20 fresh seeds, `theta = 0.88`):**
  - `temp=0.6, n_samp=4`: `poe_acc = 0.6289` (`rejected = 0.2883`, `passed_but_no_obj = 0.0828`).
  - `temp=0.6, n_samp=64`: `poe_acc = 0.8852` (`rejected = 0.0000`, `passed_but_no_obj = 0.1148` solely because Step 0 emits `"the"`, shifting `obj` past `seq_len=5` while still passing `allowed_mask`).
  - `temp=0.3, n_samp=64`: **`poe_acc = 0.9602`** (`leak = 0.0000`, `rejected = 0.0336`, `passed_but_no_obj = 0.0063`). Thus `PerTokenPoE` vs `SentenceGate` is a 1-pass vs multi-sample efficiency comparison, not a hard grounding separation.

---

### MINORS (3)

1. **MINOR-1 (`d446_body.py:546`):** `readout_threshold_lit` uses `float(p[idx]) > 0.5` with zero deadband. In `TNAL-1 AbelianCommutingWire_Diag`, `||W0_ab - W1_ab||_F = 1.16e-14` yields `max |v0 - v1| = 7.77e-16`, yet `160/160` ties are "resolved" by floating-point residue instead of `rng_tie` (still ~random `0.5238`).
2. **MINOR-2 (`d446_probes.py:878-885`):** `Sleep_OrthDenoise_Archive` also offline-orthogonalizes hot Day 4 (`d = 3`). Keeping hot Day 4 raw (`Sleep_Orth_ColdOnly_Day4Raw`) yields `4-day = 0.8692` (`Day 4 = 0.801`, barely above `minDay >= 0.80`). Report should state clearly that all 4 days received sleep orthogonalization before Day 4 was retained hot.
3. **MINOR-3 (`d446_probes.py:1166-1190, 1266-1300`):** `TNAL-4A` is `100.00%` prediction-identical to textbook Fisher LDA (`7680/7680`) on synthetic Gaussians engineered with `42.25×` nuisance-to-signal variance ratio (`2.60^2 / 0.40^2`); valid pure-physics Newton-Schulz realization of LDA, but trivially expected over unwhitened Euclidean centroids (`0.5910`).

---

## 3. Empirical Gate Falsifiability Audit (All 8 Pre-Registered Gates)

| Gate | Falsifiable? | Live Stress-Test Status |
|---|---|---|
| 1. `tnal1_freeroll_acc_and_wire_ablate_causality` | **Yes** | **HOLDS** (`k=0..7` all `<=0.571`, `k=8: 0.994`, unit norms, honest Bayes-optimal myopic `0.570`) |
| 2. `tnal1_non_myopic_beats_all_5_comparators` | **Yes** | **HOLDS** (`+0.411`, `20/20` wins; scope caveat on pacemaker decoupling & bilinear structure) |
| 3. `tnal2_multihop_n2_steering_and_wire_causality` | **Yes** | **HOLDS** vs `CycleCut`/`WireFrozen`, **but** `StrictMinPotential` is not carrying multi-hop state |
| 4. `tnal2_nonabelian_deep_hop_separation` | **Yes, but BROKEN by comparator bug** | **FAILS** against fair learned `AltOpt` commuting `SO(48)` (`L34_vs_Ab = +0.276 < 0.30`; oracle `Z_4 x Z_2`: `+0.116`) |
| 5. `tnal3_sleep_orth_beats_equalcap72_awake_all_4_days` | **Yes, but BROKEN by missing online whitening** | **FAILS** against dev-tuned flat online `48D` whitened Awake (`+0.032 < 0.08`; soft-gated `+0.029 < 0.08`) |
| 6. `tnal3_offline_orth_and_active_so64_wire_causality` | **Partially** | `orthGain = +0.112` genuine; `wireDrop = +0.665` avoidable (unsupervised 4-means on `c_mean` ties `0.8932` wire-free) |
| 7. `tnal4_unified_lang_beats_all_single_factor_ablations` | **NO (Partially Construction-Guaranteed)** | `4C` `Full = 1.000` (tautology) vs `BannedMainVerb = 0.000`, `4B-Z2` ablation hardcoded `0.500`, `4A/4B/4C` disjoint copy-paste |
| 8. `tnal4_spd_polysemy_and_poe_z2_empirical_rescue` | **NO (Half Strawman)** | `4B` `vsSG = +0.434` driven by constant-`True` `Z_2` strawman (`+0.248`) + `n_samples=4` cap (`temp=0.3, n=64 -> 0.960`) |

---

## 4. Exact Per-Rung Scoping Assessment

- **`TNAL-1` (`THOUGHT`):** **KEEP WITH SCOPING + MINOR REVISION.** Genuine zero-shot 8-step non-Abelian `(AB)^4` vs `(BA)^4` counterfactual composition (`k_steps = 0..7` sweep confirms `0.490..0.571` vs `k=8: 0.9944`, zero `Q^T Q` self-inverse, fair Bayes-optimal myopic null `0.5697`). Must add explicit pacemaker ablation arm (`GateAlwaysOpen` / `Subthreshold`) and eliminate manual per-branch `pm.reset_onset()` if claiming autonomous `PacemakerCycle` control.
- **`TNAL-2` (`N2`):** **REVISE BEFORE CERTIFICATION.** Fix `fit_optimal_commuting_so_pair` to optimize over BOTH symmetric and skew parts (so involutive `R_f` is not zeroed out), re-verify Gate 4 (or increase non-Abelian depth/group complexity where `Z_4 x Z_2` cannot reach `0.816` `L34`), make `theta_cur` carry continuous multi-hop state instead of discrete `s_cur` teleportation, and fix the `lam_trans -> +inf` right-boundary plateau.
- **`TNAL-3` (`ARCHIVE`):** **REVISE + RESCOPE BEFORE CERTIFICATION.** Add flat online `48D` Newton-Schulz/Sherman-Morrison whitened `Awake` comparator, fix `key_bytes` accounting to count exact stored arrays (`k_act` + `c_act` vs `keys` + `vals` + `c_hat`), and rescope the empirical claim to the genuine **`+3 pp` sub-dimensional page-orthogonalization advantage (`18 < 48 < 72`)** (or raise concept count `M >> D` where global `48D` whitening degrades further).
- **`TNAL-4` (`LANGUAGE`):** **REJECT AS DESIGNED — REBUILD FROM SCRATCH.** Eliminate the `4C` DFA==regex tautology, replace the constant-`True` `4B-Z2` strawman with a real non-trivial polarity-blind comparator on real cues, raise cue noise so memory retrieval is genuinely empirical (not `2,240/2,240 = 100.00%`), fix the `sg_theta` flat plateau and `n_samples` budget fairness, and couple `4A+4B+4C` through a real shared state/oscillator pipeline rather than averaging 3 independent micro-benchmarks.
