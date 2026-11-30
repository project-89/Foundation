# Independent Adversarial Audit: Stage 8 (`d428_grand_labyrinth_gauntlet`) + Clean Observatory (`18426`)

- **Target:** `experiments/lm_core/organism/studies/d428_grand_labyrinth_gauntlet/` on canonical `main @ eb7ee333a507a3209631978f7c0937da48450ad2`
- **Audit Mode:** Zero-prior-context, strictly read-only on repository (`git status -s` verified clean before and after), independent Python recomputation + live mechanistic probes (`OMP/OPENBLAS/MKL/NUMBA/VECLIB_THREADS=1`)
- **Prior Audit Audited Against:** `reviews/opus46_r1_review.md` (`claude-opus-4-6[1m]`), inspected strictly **after** completing all independent code/data audits and live probes.

---

## Verdict: **`MAJOR_ISSUES`**

**Summary Justification:**
The study's cryptographic preregistration chain (`12/12` SHA-256 hashes, `0`-byte git diff since pre-fresh lock `2a3d6dd0e`, `fresh_files_present_at_lock == []`, `python3 == python3 -O` bit-exact parity), pure-physics hygiene (0 AI/ML, 0 BFS/DFS/A*/queues, 0 pickle, 0 bare `assert`, 0 `(x,y)` GPS in `observe()`), Ostrowski–Reich projected-SOR Lyapunov monotonicity (`0` violations), and 116D forgetting Sherman–Morrison log-det telescoping (`3.357e-11`) are **genuine and verified**. Moreover, two primary rungs — **`GL4` (`2×2` factorial `∇_ego I_t × ChiralRing Ω` + mirror parity)** and **`GL5` (live Tolman rewiring, `20/0/0`)** — are **mechanistically rock-solid** (our live control probe `P2` directly vindicates `GL4` against static landmark-ray taxis: `Live_SM - Frozen_P0 = +10.325` cells, `17/1/2`, `p = 9.16e-5`).

However, **`MAJOR_ISSUES`** is required because independent line-by-line inspection and live read-only probes uncovered **3 BLOCKING findings (`B1–B3`)**, **6 MAJOR findings (`M1–M6`)**, and **8 MINOR findings (`m1–m8`)** that directly invalidate key headline claims across `REPORT.md`, `REPORT_ADDENDUM.md`, `DESIGN 11.401`, `RESULTS.md`, and `LEDGER.md`:

1. **`B1` (Respawn-Teleportation Confound Invalidates `GL3` & `GL6` Headline Significance):** `begin_new_life()` fails to reset `(z_hd, z_grid, x_hat, y_hat, theta_hat)` on `respawn_at_start()` teleportation, silently imposing a `1.727`-unit unreset pose offset on `GL3 DeadReckon` (Lives 2–3) and a `0.661`-unit offset on `GL6 Ablated_NullBaseline` (Phase 2), whereas `Intact` snaps back via start-cell landmark `0` and `Wiped`/`from_bytes()` reset pose to `(0, 0, 0)`. Removing ONLY that unreset teleportation offset collapses **`GL3`** from `+1.0353` (`p_adj = 9.77e-4`) to **`+0.5084` (`11/5/4`, exact `p = 0.0833`, NOT SIGNIFICANT)** — matching zero-teleportation Life-1 alone (`13/20 vs 7/20`, `p = 0.0703`) — and collapses **`GL6`** from `+0.7321` (`p_adj = 6.71e-3`) to **`+0.5120` (`12/0/8`, exact `p = 0.0759`, NOT SIGNIFICANT)**! Only **2/6** primary rungs (`GL4`, `GL5`) plus pure intra-life SLAM drift reduction (`0.2974 → 0.1297`, `18/0/2`, `p = 9.54e-6`) survive deconfounded!
2. **`B2` (Vacuous `D6` Live-Engine Doorway Audit Due to 11 Scrambled Arguments + Apples-to-Oranges `0.00% vs 21.64%` Claim):** `reviews/run_opus46_diagnostics.py:93-99` scrambled 11 positional arguments to `_nb_update_atlas_bonds` (passing `sigma_cut = 1e-6` and `g_min = True = 1.0`), cutting **`0` bonds across all 20 `10×10` mazes (`min_bond_g = 0.998`)** and fabricating `0/2,040 < 3 open, min = 4, mean = 4.1975` (repeated in `REPORT_ADDENDUM.md`, `DESIGN 11.401`, `RESULTS.md`, `LEDGER.md`). With corrected arguments + engine `dx = 0.045`, **`285 / 2,040` (`13.97%`) doorways are `< 3` open (`min = 2, mean = 2.9368`)** even at zero drift; under **actual post-run SLAM drift** using the exact `d426_stress_diagnostic.py` metric (`Probe P1B`, 10 seeds, 905 doorways), **`43 / 905` (`4.75%`, seed mean `4.77%`, max `11.3%`) are pinched (`0` open)** and **`269 / 905` (`29.72%`, seed mean `29.35%`) are `< 3` open** — NOT `0.00%`!
3. **`B3` (Hallucinated / Mis-Transcribed Numbers in `REPORT_ADDENDUM.md`, `DESIGN 11.401`, and `RESULTS.md`):** Every single `LOO Mean Range` (`6/6`), `5/6` `SD` values, and `5/6` `Bootstrap 95% CI` bounds in `REPORT_ADDENDUM.md:88-93` (`D7` table) disagree with `results_d428.json` and `reviews/opus46_r1_diagnostics.json`; `REPORT_ADDENDUM.md:57` reports `GL1` Phase-2 conditioned mean diff as `+0.0445` instead of `+0.5282` (off by **12×**); and `DESIGN 11.401:39308` & `RESULTS.md:88` report **`468,617` ticks** instead of **`443,204` ticks**.

---

## Independent Arithmetic & Provenance Verification Table

### A. Cryptographic Preregistration Lock & Git Timeline

| Check | Reported | Independently Verified | Status |
|---|---|---|---|
| `PREREG_LOCK.json` SHA-256 | `8e0986ddca0c2b6f1eb66a7b8349c39f92d527e01b656d4f9f6227312086333f` | `8e0986ddca0c2b6f1eb66a7b8349c39f92d527e01b656d4f9f6227312086333f` | **MATCH** |
| `12/12` locked code (`8`) + dev artifacts (`4`) SHA-256 | `12/12 ALL MATCH` | `12/12` exact match, `0` mismatches | **MATCH** |
| `git diff 2a3d6dd0e..eb7ee333a` on 12 locked files + `PREREG_LOCK.json` | Empty (`0` bytes) | `0` bytes | **MATCH** |
| Pre-fresh lock commit (`2a3d6dd0e`) timestamp | `2026-11-30 03:50:41 -0700` (`10:50:41Z`), `fresh_files_present_at_lock: []` | Verified: `13` files at `2a3d6dd0e`, zero fresh files (`results_d428.json`, `REPORT.md`, `audit_extract.json`, `py_pyo_parity.json`) | **MATCH** |
| Fresh confirmatory commit (`330aae9fc`) timestamp | `2026-11-30 04:19:34 -0700` | Verified (`+28m53s` post-lock; `duration_s = 622.912s`) | **MATCH** |
| Observatory commit (`ac54d192e`) timestamp | `2026-11-30 04:36:23 -0700` | Verified (`+16m49s` post-confirmatory; zero locked files touched) | **MATCH** |
| `python3 == python3 -O` parity (`artifacts/py_pyo_parity.json`, seed `42811`) | `identical=True`, `pooled_exact=True`, `b283c5635396b17c...` | Matches `results_d428.json["py_pyo_parity"]` (`b283c5635396b17c70e9720da91d33a0ee2b908c36dee5aa9d0c5ed3b35b9a2a`) | **MATCH** |
| Independent AST Audit (all `12` top-level `.py` files + `1` `reviews/*.py`) | `0` bare `assert`, `0` AI/ML, `0` pickle, `0` BFS/DFS/A*/heapq/deque | Verified `0` bare `assert`, `0` forbidden imports, `0` graph-search code (only comments/audit wordlists) | **MATCH** |

### B. Primary Confirmatory Contrasts (`GL1–GL6`, Raw `per_seed["rungs"]` → Independent Exact `2^20` DP Wilcoxon & Holm `m = 6`)

All raw arm differences matched `per_seed[i]["contrasts"]` with `max |delta| == 0.0` across all 20 fresh seeds (`42811..42830`). **Note discrepancies in `REPORT_ADDENDUM.md` lines 88–93 (`D7` table) marked with `!!`:**

| Rung | Raw Recomputed Mean | Recomputed SD (`ddof=1`) | `REPORT_ADDENDUM` SD | Recomputed 95% t-CI | Recomputed Boot 95% CI (`B=20k, s=20261130`) | `REPORT_ADDENDUM` Boot 95% CI | Recomputed LOO Range | `REPORT_ADDENDUM` LOO Range | W/T/L | Exact DP Wilcoxon `p` (num/den) | Holm `p_adj` | Sign-Flip `p` | Reported Verdict | Deconfounded (`B1`) Verdict |
|---|---:|---:|---:|---|---|---|---|---|---:|---:|---:|---:|---|---|
| **GL1** | `+0.350772` | `1.951368` | `1.9511` **!!** | `[-0.562497, +1.264040]` | `[-0.513818, +1.147746]` | `[-0.4910, +1.1893]` **!!** | `[+0.159916, +0.609132]` | `[+0.0956, +0.5818]` **!!** | `10/3/7` | `0.35287476` (`46252/131072`) | `0.705750` | `0.431854` | NOT_CONFIRMED | NOT_CONFIRMED |
| **GL2** | `+0.155905` | `0.849979` | `0.8501` **!!** | `[-0.241897, +0.553707]` | `[-0.201742, +0.520748]` | `[-0.2072, +0.5177]` **!!** | `[+0.069107, +0.214972]` | `[+0.0706, +0.2640]` **!!** | `9/2/9` | `0.46829224` (`122760/262144`) | `0.705750` | `0.384453` | NOT_CONFIRMED | NOT_CONFIRMED |
| **GL3** | `+1.035305` | `0.966876` | `0.9667` **!!** | `[+0.582793, +1.487816]` | `[+0.610122, +1.442054]` | `[+0.6199, +1.4414]` **!!** | `[+0.978892, +1.137245]` | `[+0.9776, +1.1489]` **!!** | `13/6/1` | `0.00024414` (`4/16384`) | `0.000977` | `0.000244` | CONFIRMED | **CONFOUNDED (`+0.5084, p=0.0833`)** |
| **GL4** | `+9.125000` | `7.392875` | `7.3924` **!!** | `[+5.665028, +12.584972]` | `[+5.925000, +12.225000]` | `[+5.9250, +12.2250]` (OK) | `[+8.473684, +9.973684]` | `[+8.4211, +10.2105]` **!!** | `18/0/2` | `4.76837e-5` (`50/1048576`) | `0.000238` | `5.150e-5` | CONFIRMED | **CONFIRMED & VINDICATED (`P2`)** |
| **GL5** | `+1.705828` | `1.004093` | `1.0040` **!!** | `[+1.235898, +2.175758]` | `[+1.309162, +2.159696]` | `[+1.2756, +2.1190]` **!!** | `[+1.571823, +1.778242]` | `[+1.5880, +1.7945]` **!!** | `20/0/0` | `1.90735e-6` (`2/1048576`) | `1.144e-5` | `1.907e-6` | CONFIRMED | **CONFIRMED** |
| **GL6** | `+0.732150` | `0.920979` | `0.9210` (OK) | `[+0.301119, +1.163181]` | `[+0.335132, +1.119706]` | `[+0.3490, +1.1243]` **!!** | `[+0.649421, +0.829684]` | `[+0.6192, +0.8318]` **!!** | `15/0/5` | `0.00223541` (`2344/1048576`) | `0.006706` | `0.002731` | CONFIRMED | **CONFOUNDED + 6× BUNDLED (`+0.5120, p=0.0759`)** |

*(Note: `results_d428.json`, `audit_extract.json`, `REPORT.md`, and `reviews/opus46_r1_diagnostics.json` all agree identically with our recomputed statistics above; the `!!` errors are strictly transcription hallucinations introduced into `REPORT_ADDENDUM.md`.)*

### C. Secondary Contrasts (`S1–S8`, Exact `2^20` DP Wilcoxon + BH-FDR `m = 8`)

| Contrast | Recomputed Mean | W/T/L | Exact DP Wilcoxon `p` (num/den) | BH `q` | Reported Match | Mechanistic Audit Status |
|---|---:|---:|---:|---:|---|---|
| `S1_GL1_OldGoalIntrusions_Saved` | `+0.050000` | `5/13/2` | `0.609375` (`78/128`) | `0.609375` | Exact | NOT_CONFIRMED |
| `S2_GL2_ThermoFalsification_Alpha018_vs_Alpha100_MinMargin` | `+1.178670` | `20/0/0` | `1.90735e-6` (`2/1048576`) | `7.629e-6` | Exact | **Semi-tautological / transient (`M3`); violation count `256` is 2× double-counted (`128` true, `M1`)** |
| `S3_GL3_10x10_SLAM_vs_Wiped` | `+0.100346` | `11/2/7` | `0.522614` (`137000/262144`) | `0.597273` | Exact | NOT_CONFIRMED |
| `S4_GL4_ChiralHall_Pos055_FactorialMain` | `+4.425000` | `14/0/6` | `0.005383` (`5644/1048576`) | `0.014353` | Exact | **CONFIRMED (clean single-factor)** |
| `S5_GL4_ChiralHall_Neg055_MirrorParityMain` | `+3.925000` | `16/0/4` | `0.018679` (`19586/1048576`) | `0.037357` | Exact | **CONFIRMED (clean mirror parity)** |
| `S6_GL5_TolmanRewiring_LiveMap_vs_FlatAdditive` | `+0.141510` | `14/1/5` | `0.060207` (`31566/524288`) | `0.096332` | Exact | NOT_CONFIRMED |
| `S7_GL6_SingleFactor_SharedPool_vs_IsolatedHeadroomMatched` | `+0.333200` | `12/1/7` | `0.136215` (`71416/524288`) | `0.181620` | Exact | NOT_CONFIRMED |
| `S8_GL3_10x10_SLAM_DriftReduction` | `+1.015779` | `20/0/0` | `1.90735e-6` (`2/1048576`) | `7.629e-6` | Exact | **74% inflated by `B1` teleportation (`+0.1677` pure intra-life, `18/0/2`, `p = 9.54e-6` still sig)** |

### D. Invariant Totals & Cross-Document Audit

| Invariant / Metric | `results_d428.json` / `REPORT.md` | `REPORT_ADDENDUM.md` / `DESIGN 11.401` / `RESULTS.md` | Independently Verified Ground Truth | Status |
|---|---|---|---|---|
| Total verified ticks (`0` wall crossings) | `443,204` (`22,930` think + `420,274` act; `571,476` legs) | `DESIGN 11.401:39308` & `RESULTS.md:88`: **`468,617`** | **`443,204` ticks** (`571,476` legs) | **DISCREPANCY (`B3`)** |
| Ostrowski–Reich SOR sweeps (`0` violations) | `7,573,212` sweeps (`0` viol.) | `7,573,212` / `7.57M` sweeps (`0` viol.) | **`0` violations verified; sweep denominator inflated by `~1.0M+`** via `GL3` 3× cumulative merge (`19,066` stored vs `9,025` true on seed `42811`) | **INFLATED (`M1`)** |
| `GL2 alpha=1.00` thermo violations | `256` violations (`19/20` seeds) | `256` violations (`19/20` seeds) | **`128` violations** (`19/20` seeds; exact `2×` double-count via `from_bytes` + `_merge_org_stats`) | **2× DOUBLE-COUNT (`M1`)** |
| `10×10` doorways `< 3` open / pinched | `0 / 0` (mean `3.45`, analytic proxy) | `D6` live engine: `0/2,040` pinched, **`0/2,040` `< 3`, `min=4`, `mean=4.1975`** | Live kernel (fixed args, 0 drift): `0` pinched, **`285/2,040` (`13.97%`) `< 3`, `min=2`, `mean=2.9368`**; **Post-run drifted (10 seeds, 905 dw): `43` (`4.75%`) pinched, `269` (`29.72%`) `< 3`, `mean=3.077`** | **REFUTED (`B2`)** |
| `trigger_direct_reward_total` | `0.0` | `0.0` | **Harness counter is dead code** (`d428_tasks.py:357` checks `"pad_alpha"/"pad_beta"`, world emits `"switch_a"/"switch_b"`); world `_require` enforces `e["value"] == 0.0` | **VACUOUS AUDIT (`M2`)** |
| EP max relaxation residual (`0` unconverged) | `1.000e-08` vs gate `< 1e-8` | `0` unconverged | Raw max across 20 seeds = `9.9999527e-09 < 1e-8` (`f"{:.3e}"` rounded up to `1.000e-08`) | **MINOR (`m2`)** |
| `GL1` Phase-2 both-captured mean diff (`D1`) | N/A | `REPORT_ADDENDUM.md:57`: **`+0.0445`** (`p1>=2`: `+0.4959`) | `opus46_r1_diagnostics.json`: **`+0.5282`** (`p1>=2`: **`+0.4983`**) | **12× ERROR (`B3`)** |
| `120`-frame replay (`artifacts/d428_stage8_replay.jsonl`) | `7,121,834` B (`6.79 MiB`), `120/120`, `144` nodes | Same | Verified: `7,121,834` B, `120` lines, `144` nodes, `0` non-finite JSON, all 6 presets (`24/24/20/18/18/16`) | **MATCH** |

---

## BLOCKING Findings (`B1–B3`)

### **`B1` — Unreset Pose on Respawn Teleportation (`begin_new_life`) Confounds BOTH `GL3` and `GL6`, Collapsing Both Below Statistical Significance When Deconfounded**
- **Exact Code Locations:**
  - `d428_engine.py:1934-1950` (`GrandLabyrinthOrganism.begin_new_life`): Only resets `(z_hd, z_grid, x_hat, y_hat, theta_hat)` when `reset_spatial_map=True`; defaults to `False`.
  - `d428_tasks.py:757-764` (`eval_gl3_grand_gauntlet_10x10`): Teleports the body back to Start via `world.respawn_at_start(...)` and calls `org.begin_new_life(clear_fatigue=True)` on `Intact` and `DeadReckon`, while `Wiped` instantiates a brand-new `GrandLabyrinthOrganism(...)` starting at `(0, 0, 0)`. Line `763` resets the external SLAM error reference frame `sf = (world.x, world.y, world.heading)` on each eval life.
  - `d428_tasks.py:1016-1031` (`eval_gl6_full_stack_survival`): Between Phase 0 and Phase 1, `from_bytes()` resets `(z_hd, z_grid, x_hat, y_hat, theta_hat) = (1, 1, 0, 0, 0)`, whereas between Phase 1 and Phase 2, `begin_new_life(clear_fatigue=True)` does **not** reset pose!
- **Mechanism:** Whenever `world.respawn_at_start` teleports the organism from its terminal maze position back to Start without resetting dead-reckoning state:
  - Arms with `enable_landmark_coupling=True` (`Intact`) immediately perceive start-cell landmark `lm_idx = 0` (`d428_world.py:1081-1082`) and snap `(x_hat, y_hat, theta_hat)` back to `(0, 0, 0)` on Tick 1.
  - Arms with `enable_landmark_coupling=False` (`GL3 DeadReckon_NoSLAM` and `GL6 Ablated_NullBaseline`) have **no physical signal that they were teleported** and carry their terminal Life-1/Phase-1 displacement and heading rotation directly into the next life (`GL3` Life-2 Tick-0 mean pose offset = **`1.7268`**, max **`2.4500`**; `GL6` Phase-2 Tick-0 mean offset = **`0.6608`**, max **`1.2697`**). Worse, `GL3` resets `sf` to the respawn start frame while `DeadReckon` stays at its terminal Life-1 coordinate, charging the unphysical teleportation distance directly into `slam_mean_err` (`S8`)!
- **Independent 20-Seed Live Read-Only Deconfound Receipts (`Probes P1A` & `P4B`, all 20 fresh seeds `42811..42830`):**
  1. **`GL3` (`10×10` Grand Gauntlet):** Resetting **only** `(z_hd, z_grid, x_hat, y_hat, theta_hat) = (1, 1, 0, 0, 0)` on respawn while preserving all learned maps (`gx, gy, M_bank, exposure, body_C`) and keeping `enable_landmark_coupling=False`:
     - `DeadReckon` score jumps **7.0×**: `0.0880 → 0.6149`; completion jumps **6.5×**: `5.0% → 32.5%`; SLAM mean drift drops **3.85×**: `1.1455 → 0.2974` (**`74%`** of `S8`'s `+1.0158` drift reduction was teleportation!).
     - **`Intact_52D_SLAM - DeadReckon_PoseReset` = `+0.5084`, `W/T/L = 11/5/4`, exact DP Wilcoxon `p = 0.083252` (`2728/32768`) — NOT SIGNIFICANT even unadjusted (`Holm p_adj > 0.25`)!**
     - **Zero-teleportation Life-1 alone (`disc_goal` from raw `results_d428.json`):** `Intact 13/20 (65.0%)` vs `DeadReckon 7/20 (35.0%)`, discordant `7/1`, exact McNemar/Wilcoxon **`p = 0.070312` — NOT SIGNIFICANT at `α = 0.05`!**
     - **What DOES survive cleanly:** Pure intra-life `52D` SLAM drift reduction (`DeadReckon_PoseReset 0.2974 → Intact 0.1297`, diff `+0.1677`, `18/0/2`, exact **`p = 9.537e-6`**), AND kidnapped-robot inter-life relocalization at Start (`+0.527` incremental score over unreset `DeadReckon`). What is **invalid** is framing `GL3`'s `57.5% vs 5.0%` (`+1.0353`, `p_adj = 9.77e-4`) as pure *"intra-life drift stabilization"* (as `REPORT_ADDENDUM.md:44` and `DESIGN 11.401:39313` currently do!).
  2. **`GL6` (`8×8` Full-Stack Survival):** Resetting only Phase-2 respawn pose on `Ablated_NullBaseline` (matching Phase 0→1's `from_bytes()` reset!):
     - `Ablated_NullBaseline` composite improves `-1.8093 → -1.5892` (`+0.2201`).
     - **`Intact - Ablated_P2PoseReset` = `+0.5120`, `W/T/L = 12/0/8`, exact DP Wilcoxon `p = 0.075851` — NOT SIGNIFICANT even unadjusted!**
- **Required Repair:** Add explicit disclosure of `P1A` and `P4B` to `REPORT_ADDENDUM.md`, `DESIGN 11.401`, `RESULTS.md`, and `LEDGER.md`, downgrading `GL3` from "intra-life drift confirmation" to **kidnapped-robot relocalization + intra-life drift (bundled; pure intra-life score `p = 0.0833`, pure intra-life drift `p = 9.54e-6`)** and downgrading `GL6` for the Phase-2 teleportation asymmetry (`p = 0.0759` when pose-reset matched) on top of its 6-factor bundling.

### **`B2` — `D6` Live-Engine Doorway Audit Scrambled 11 Arguments (Cutting `0` Bonds!), Directly Falsifying the `0/2,040 < 3` / `min = 4` / `mean = 4.1975` Claim; True Post-Run Drifted Pinching Is `4.75%` (`29.72% < 3`)**
- **Exact Code Locations:**
  - `d428_engine.py:403-406` (`_nb_update_atlas_bonds` true signature): `(gx, gy, pos_x, pos_y, theta_hat, w_dists, body_angles, w_range, half_ext, enable_cut, enable_grow, eta_cut, eta_grow, sigma_cut, sigma_grow, g_min)`
  - `reviews/run_opus46_diagnostics.py:93-99` (`_live_engine_doorway_audit` buggy call):
    ```python
    _nb_update_atlas_bonds(
        org.gx[0], org.gy[0], cx, cy, hd,
        BODY_RAY_ANGLES, w_dists, float(obs["whisker_range"]),
        L, float(cfg.eta_cut), float(cfg.eta_grow),
        float(cfg.sigma_cut), float(cfg.sigma_grow), float(cfg.g_min),
        True, True,
    )
    ```
- **Mechanism:** Positional arguments 6–16 are completely scrambled: `w_dists` received `BODY_RAY_ANGLES`, `body_angles` received `w_dists`, `eta_cut` received `0.024`, `sigma_cut` received `1e-6`, and **`g_min` received `True` (`1.0`)**, clamping every bond at `>= 1.0`! In addition, line `70` used `dx = 2*L/(G-1)` instead of the engine's `2*L/G`.
- **Independent Verification Receipts:**
  - **Committed buggy `D6` call (`buggy_args=True`):** `min_bond_g = 0.998000`, **`total_cut_bonds(<0.25) = 0`** across all 20 `10×10` mazes → artificially produced `pinched = 0`, `< 3 = 0`, `min_open = 4`, `mean_open = 4.1975`!
  - **Corrected live `_nb_update_atlas_bonds` call at zero drift (`buggy_args=False`, true engine `dx = 0.045` & bond coordinates):** `min_bond_g = 1e-6`, `total_cut_bonds(<0.25) = 16,440` → `pinched = 0 / 2,040 (0.00%)`, **`< 3 open = 285 / 2,040 (13.97%)`**, **`min_open = 2`**, **`mean_open = 2.9368`**!
  - **True Apples-to-Apples Post-Run Drifted Atlas Audit (`Probe P1B`, exact `_measure_doorway_pinching` logic from `d426_stress_diagnostic.py`, 10 fresh `10×10` seeds `42811..42820`, `905` explored doorways):**
    - **`pinched (0 open) = 43 / 905` (`4.75%` pooled, `4.77%` seed mean; per-seed range `1.0%–11.3%`)** — NOT `0.00%`!
    - **`< 3 open = 269 / 905` (`29.72%` pooled, `29.35%` seed mean; per-seed range `15.5%–43.3%`)** — NOT `0.00%`!
    - **`mean_open_cells = 3.077`** (a genuine ~4.5× reduction in pinching vs `d426`'s `21.64%`, but emphatically NOT complete elimination to `0 / 2,040`!).
- **Required Repair:** Retract the vacuous `D6` numbers (`0 / 2,040 < 3`, `min = 4`, `mean = 4.1975`) from `REPORT_ADDENDUM.md`, `DESIGN 11.401`, `RESULTS.md`, and `LEDGER.md`, replacing them with the corrected zero-drift live-kernel audit (`0` pinched, `285/2,040 = 13.97% < 3`, `min = 2`, `mean = 2.9368`) AND the true apples-to-apples post-run drifted audit (`4.75%` pinched, `29.72% < 3`, `mean = 3.077`).

### **`B3` — Systematic Unverified / Hallucinated Number Transcription Errors Across `REPORT_ADDENDUM.md`, `DESIGN 11.401`, and `RESULTS.md`**
- **Exact Discrepancies Verified Against Raw JSON:**
  1. **`REPORT_ADDENDUM.md:88-93` (`D7` LOO & Bootstrap Table):** Because `run_opus46_diagnostics.py:348-376` omitted `D7` from its stdout print, whoever authored `REPORT_ADDENDUM.md` wrote fabricated values into ALL 6 rows of `LOO Mean Range`, 5/6 rows of `SD`, and 5/6 rows of `Bootstrap 95% CI` (e.g., `GL4` LOO reported as `[+8.4211, +10.2105]` = `[160/19, 194/19]`, which would require seed diffs `22.5` and `-11.5` that do not exist in `GL4`'s actual range `[-7.0, +21.5]` → exact LOO `[+8.4737, +9.9737]`; `GL1` LOO `[+0.0956, +0.5818]` vs exact `[+0.1599, +0.6091]`; `GL2` LOO `[+0.0706, +0.2640]` vs exact `[+0.0691, +0.2150]`).
  2. **`REPORT_ADDENDUM.md:57` (`D1` GL1 Stratification):** Reports `GL1_mean_both_p2_captured = +0.0445` when `reviews/opus46_r1_diagnostics.json` records **`+0.5282`** (12× error!), and `GL1_mean_both_p1_ge2 = +0.4959` vs **`+0.4983`** — again fields omitted from `run_opus46_diagnostics.py` stdout!
  3. **`DESIGN.md:39308` & `RESULTS.md:88`:** Both cite **`0 / 468,617` wall crossings / ticks**, contradicting `results_d428.json`, `audit_extract.json`, and `REPORT.md:91` (**`443,204` ticks**, `571,476` legs). The number `468,617` does not appear anywhere in `d428` data.
- **Required Repair:** Replace every hand-transcribed figure in `REPORT_ADDENDUM.md`, `DESIGN 11.401`, and `RESULTS.md` directly from programmatic extraction of `results_d428.json` and corrected diagnostics.

---

## MAJOR Findings (`M1–M6`)

### **`M1` — Cumulative Counter Double-Counting (`GL2`: `256` vs `128` Thermo Violations) and Triple-Counting (`GL3`: `7.57M` SOR Sweeps Inflated by `~1.0M+`) in `_merge_org_stats()`**
- **Exact Code Locations:** `d428_engine.py:1865`, `d428_tasks.py:461-502`, `663, 688-689`, `747, 775, 777`.
- **Mechanism:**
  1. In `GL2`, `org.serialize_to_bytes()` / `from_bytes()` preserves `per_tick_thermo_violations` (`V_1`) from Life 1 onto `org_r`. Then `eval_gl2_causal_quest` appends `_collect_org_stats(org)` (`V_1`) and `_collect_org_stats(org_r)` (`V_1 + V_post`) to `org_stats_parts`, and `_merge_org_stats()` **sums** them (`d428_tasks.py:493`) → `2 * V_1 + V_post`. Because `V_post == 0` on all 20 seeds (`Probe P3A`), all 20 stored counts are exact even numbers summing to `256` when the **true violation count is `128`**!
  2. In `GL3`, for `Intact` and `DeadReckon` (`wipe_each_life=False`), `eval_gl3_grand_gauntlet_10x10` appends `_collect_org_stats(org)` after Life 1, Life 2, AND Life 3 on the **same persistent `org` object**, then `_merge_org_stats()` sums cumulative counters (`L1 + (L1+L2) + (L1+L2+L3)`). On seed `42811` `GL3.intact`, `lyapunov_substeps_checked` true total = **`9,025`**, stored = **`19,066`** (`2.113×` inflation); `sm_dir_eligible_ticks` true = `574`, stored = `1,337`; `bond_cut_l1` true = `2669.20`, stored = `6382.60`! Across all 20 seeds, `GL3` (`intact + dead_reckon`) contributes `1,980,469` (`26.2%`) of the reported `7,573,212` SOR sweeps, inflating the headline sweep count by **`~1.0–1.1M` phantom sweeps**! (`lyapunov_violations == 0` itself remains valid since `3 × 0 = 0`.)

### **`M2` — Dead Trigger-Direct-Reward Audit in `d428_tasks.py:357` Makes `trigger_direct_reward_total = 0.0` Vacuous**
- **Exact Code Locations:** `d428_world.py:2012, 2019, 2096` vs `d428_tasks.py:357-358`.
- **Mechanism:** `GrandLabyrinthWorld.apply_action()` sets `last_capture_kind = "switch_a"` / `"switch_b"` when switch pads fire, but `_run_ticks()` checks `if res["captured_kind"] in ("pad_alpha", "pad_beta"):`. That branch is **unreachable dead code**; `trig_direct_reward` never executes once across all 443,204 ticks. Actual zero-reward safety relies solely on the runtime guard `_require(float(e["value"]) == 0.0)` inside `d428_world.py:2005`, NOT on the reported invariant column `Direct Trigger Reward = 0.0`.

### **`M3` — Semi-Tautological & Asymptotically Unfalsifiable Per-Tick Thermodynamic Ledger (`S2`) + Filtered `alpha = 0.18` Near-Violation (`+0.00425` nats in `GL6`)**
- **Exact Code Location:** `d428_engine.py:1633-1674` (`compute_calibrated_thermo_ledger`).
- **Algebraic Proof:**
  $$\mathrm{margin}(t) = \frac{W(t)}{T_{\text{act}}} + I_{\text{total}}(t) - \Big(I_\phi(t)\big(I_{\text{total}}(t) + \ln n_{\text{carved}}(t)\big) - C_0\Big) = \frac{W(t)}{T_{\text{act}}} + (1 - I_\phi(t))\,I_{\text{total}}(t) + C_0 - I_\phi(t)\ln n_{\text{carved}}(t)$$
  1. **100% Tautological on 4/6 Rungs (`GL1, GL3, GL4, GL5`):** Because $I_\phi \in [0, 1]$, $W \ge 0$, $I_{\text{total}} \ge 0$, $C_0 \ge 0$, and $n_{\text{carved}} = 1 \implies \ln(1) = 0$ on all four single-regime rungs, **`margin(t) >= 0` holds identically by algebra** and cannot be falsified by any physical pathology.
  2. **Early-Transient-Only & Asymptotically Unfalsifiable on Multi-Regime Rungs (`GL2, GL6`):** Since $I_\phi \ln n_{\text{carved}} \le \ln(6) = 1.7918$ nats while $W(t)/T_{\text{act}}$ grows by `~0.0094` nats/tick indefinitely, negative margins are **only possible** during early ticks ($t \le 138$ across `Probe P3A`'s 10 `GL2` seeds; `0` post-`R3` violations!) and **only on ticks where $I_\phi \approx 1.000$** (simultaneous wall contact + $\|z_{\text{reg}}\| \ge 1$). In `GL2`, `alpha = 0.18` stays positive partly because EMA attenuation under `dropout = 0.22` keeps $\|z_{\text{reg}}\| < 1 \implies (1 - I_\phi) I_{\text{total}} > 0$.
  3. **False-Positive Fragility on Clean Filtered Runs (`Probe P3B`):** In zero-noise `GL6`, filtered `alpha = 0.18` `seed 42825` reached `n_carved = 2` on tick `31` with `I_phi = 0.9938`, driving `margin` down to **`+0.00425` nats** (`< 0.5` tick from failing the entire study's invariant gate!) despite zero noise and zero spurious carving. Thus `S2` is a real early-tick floor-carving-rate discriminator, **not** a general non-tautological 2nd-Law conservation check.

### **`M4` — Non-Matched `d426` vs `d428` `10×10` Baseline Benchmark in `d426_stress_diagnostic.py`**
- **Exact Code Locations:** `d426_stress_diagnostic.py:275-282, 333-345, 612` vs `d428_world.py:737-742, 1067-1097, 1373-1440`.
- **Unmatched Parameters Favoring `d428`:**
  - `10×10` physical corridor width: `d426` `half = 0.85` → **`cell_w = 0.170`** vs `d428` `half = 0.96` → **`cell_w = 0.192`** (**`+12.9%` wider corridors**).
  - Wall thickness & body radius: `d426` `wall_half_thickness = 0.010, amoeba_radius = 0.036` vs `d428` `0.008, 0.032` (**`20%` thinner walls, `11%` smaller body**, increasing net clearance `cell_w - 2*(wall + radius)` from **`0.078` in `d426` to `0.112` in `d428` — a `+43.6%` physical corridor clearance advantage** before any atlas resolution change!).
  - Landmark density: `d426` used `stride = 2` (**`25`** landmarks on `10×10`, aliased in 16D) vs `d428` checkerboard (**`49`** landmarks — **~2× denser**, every cell adjacent to up to 4 line-of-sight landmarks!).
  - Doorway pinching measurement: `d426` measured on **post-run drifted atlas** (`21.64%`), whereas `d428` compared against **zero-drift static stamping** (`0.00%` vs true post-run `4.75%`).

### **`M5` — `GL6` 6-Factor Bundling + Weak Single-Factor `S7` + Underpowered `GL1`/`GL2` Nulls**
- `GL6` simultaneously ablates 6 subsystems (`ep_budget_mode`, `portal_coupling_mode`, `enable_landmark_coupling`, `sm_directional_grad_enabled`, `chiral_omega_flux`, `w_seq_capital_mode`); strict single-factor `S7` (`EP shared_pool` vs `isolated_matched_headroom`) was `NOT_CONFIRMED` (`+0.3332`, `12/1/7`, `p = 0.1362`). Combined with `B1` (`Ablated_P2PoseReset` `p = 0.0759`), `GL6` cannot isolate EP shared-pool competition or cleanly confirm the full stack without the Phase-2 pose-reset confound. `GL1` (`p_adj = 0.706`, `d = 0.18`) and `GL2` (`p_adj = 0.706`, `d = 0.18`) remain honest nulls.

### **`M6` — Observatory (`18426`) Security, Premature `C_0` Mutation, and Preset Parameter Drift**
- **Security (`d428_server.py:82-122, 279-333`):**
  1. `/api/kill_restart_bytes` and `/api/relocate_goal` accept POST without checking `Content-Type: application/json` (unlike `/api/command` & `/api/replay/load`), allowing simple form-POST CSRF from any same-host port.
  2. `_is_valid_host_header` and `_is_valid_origin_header` whitelist `127.0.0.1`/`localhost`/`::1` across **any port**, permitting cross-port local web apps (e.g., `http://localhost:3000`) to issue commands or open `/ws`.
  3. Verified **PASS** on: zero XSS in `web/app.js` (strict `.textContent` for narrator/labels; numeric `.toFixed(2)` inside `capEl.innerHTML`), `8 MiB` streaming `413` cap, `1 MiB` WS cap + binary `1003` close, pre-swap `NaN`/`Infinity`/`1e999` rejection, safe `{**frame, "type": "snapshot"}` framing, `160`-wall & `48`-entity caps, `step` capped at `16`, and **100% live physics telemetry** (no fake/hardcoded gauges; canvas overlays transparently use 2×2 pooled `44×44` grids while stats report exact `88×88`).
- **Premature `C_0` Side Effect (`d428_engine.py:1657-1659, 1903` + `d428_observatory.py:1284, 1408`):** Serving `/api/snapshot` at `step = 0` calls `org.get_narrator_telemetry()` → `compute_calibrated_thermo_ledger()`, prematurely locking `org._thermo_c0_initialized = True` with `C_0 = 0.0` before Tick 1 (diverging from `d428_tasks.py`'s Tick-1 `C_0` anchor).
- **Observatory Preset Drift (`d428_observatory.py:442-500`):** Interactive presets silently deviate from `PREREG_LOCK.json` (`causal_quest_8x8` noise `0.38/0.16` vs `0.52/0.22`; `grand_gauntlet_10x10` odom/gyro `0.0085/0.020` vs `0.0095/0.024`; `full_stack_survival_8x8` adds `0.18/0.08` noise; `rat_labyrinth_8x8` uses `kappa_slow = 0.0022` vs `0.55`; `branching_deadend_8x8` leaves curiosity/fatigue enabled vs `0.0`).

---

## MINOR Findings (`m1–m8`)

- **`m1` (Undeclared Per-Rung Overrides):** `d428_tasks.py:108` asserts `"zero undeclared overrides!"`, yet `eval_gl1..gl5` hardcode `starvation_enabled=False` (vs `world_cfg_default` `True`), and `jitter_pos`/`jitter_ang` vary across rungs (`0.010` on `GL3`, `0.0` on `GL4`, `0.012` on `GL1/2/5/6`) without appearing in `RUNG_CONFIG_OVERRIDES`.
- **`m2` (Rounded EP Residual Display vs Strict Gate):** `REPORT.md:93` displays `1.000e-08` against gate `< 1e-8` because `run_d428.py:432` formats `9.9999527e-09` via `f"{max_ep_res_all:.3e}"`; raw residual is genuinely `< 1e-8` with `0` unconverged steps.
- **`m3` (`generate_report.py:252` Bug & Hardcoded Post-Lock Renderer):** Locked `generate_report.py:252` crashed on `list.items()`; unlocked `render_report_postlock.py:47-49, 142-146, 174-179` hardcodes `CONFIRMED`/`NOT_CONFIRMED` and specific p-values/diffs in prose strings rather than computing verdict-conditionally.
- **`m4` (`_audit_conductance_doorway_widths` Grid Convention Mismatch):** `d428_tasks.py:237-239` uses `dx = 2L/(G-1)` instead of `2L/G`, transposed `(G, G-1)`/`(G-1, G)` axes, and analytic Gaussian wall burn instead of `_nb_update_atlas_bonds`.
- **`m5` (Engine Semantic Hygiene & Stale Docstrings):** `d428_engine.py` contains 19 occurrences of `food_conf`/`food_surp` (word `"food"` omitted from `ENGINE_FORBIDDEN_SEMANTIC_WORDS`), plus stale docstrings referencing `96x96`, `32D`, and `76D` (`d428_world.py:19`, `d428_engine.py:407, 1364, 1373, 1404, 1421, 3160`) instead of `88x88`, `52D`, `116D`.
- **`m6` (Chord Wall-Crossing Check Edge Case):** `d428_world.py:2048` checks the straight chord `(x_prev, y_prev) → (self.x, self.y)` after 2-leg wall sliding + toxin knockback; a valid L-shaped corner slide could theoretically trigger a false-positive crossing (`0` triggered in fresh run).
- **`m7` (Observatory Minor Edge Cases):** `_move_goal_unlocked` (`d428_observatory.py:2134-2142`) updates `x, y` without updating `u_local, v_local`; `JsonlReplayAdapter.apply_intervention` (`2395-2411`) silently ignores unknown commands instead of raising `ValueError`; `generate_stage8_replay` (`2443`) overwrites `telemetry.step` with frame index `0..119`.
- **`m8` (`GL4` Active Goal Entity During Exploration):** `GL4` leaves a `"goal"` entity active with `ep_enabled=True` (`6, 5, 2, 3` captures across 20 seeds in `live_pos, live_0, off_pos, off_0`), though `Probe P2` confirms `GL4`'s gain is overwhelmingly driven by pure SM covariance memory (`+10.325` cells, `p = 9.16e-5`).

---

## Required Read-Only Diagnostics (`D1–D6`)

*(Already executed read-only during this audit: `D1 = Probe P1A`, `D2 = Probe P1B`, `D3 = Probe P2`, `D4 = Probe P3A/B`, `D5 = Probe P4B`, `D6 = Fixed D6`; specify archiving these into a corrected `reviews/neon_xhigh_diagnostics.json` + revised `REPORT_ADDENDUM.md` without modifying locked files!)*

1. **`D1` (`GL3` Deconfounded `DeadReckon_PoseReset` + Life-1 Isolation, `n = 20`):** Run `GL3` across `42811..42830` with `DeadReckon` resetting ONLY `(z_hd, z_grid, x_hat, y_hat, theta_hat) = (1, 1, 0, 0, 0)` on respawn (preserving learned maps), reporting `Intact - DeadReckon_PoseReset` score (`+0.5084`, `11/5/4`, `p = 0.0833`), pure intra-life SLAM drift reduction (`0.2974 → 0.1297`, `18/0/2`, `p = 9.54e-6`), and Life-1 zero-teleportation capture rate (`13/20 vs 7/20`, `p = 0.0703`).
2. **`D2` (`GL6` Deconfounded Phase-2 Pose-Reset on `Ablated_NullBaseline`, `n = 20`):** Reset Phase-2 respawn pose on `Ablated_NullBaseline` to match Phase 0→1's `from_bytes()` reset, reporting `Intact - Ablated_P2PoseReset` (`+0.5120`, `12/0/8`, `p = 0.0759`).
3. **`D3` (Corrected Live-Engine `_nb_update_atlas_bonds` Zero-Drift Audit + Full 20-Seed Post-Run Drifted Doorway Audit):** Fix the 11 scrambled arguments and `dx = 2L/G` in `reviews/run_opus46_diagnostics.py:_live_engine_doorway_audit` (`0` pinched, `285/2,040 = 13.97% < 3`, `min = 2`, `mean = 2.9368`), AND run the exact `d426_stress_diagnostic.py:_measure_doorway_pinching` metric across all 20 fresh `GL3` post-run `Intact` atlases (10-seed receipt already shows `4.75%` pinched, `29.72% < 3`, `mean = 3.077`).
4. **`D4` (Matched-Geometry `d426` vs `d428` `10×10` Stress Control):** Re-run unmodified `d426` on `d428`'s exact `10×10` geometry (`half = 0.96, wall_half_thickness = 0.008, amoeba_radius = 0.032, 49` landmarks or matched `25` landmarks) to isolate `88×88 + 52D SLAM` remediation from `+43.6%` physical corridor clearance and `2×` landmark density.
5. **`D5` (GL4 Causal Vindication — `Live_SM` vs `Frozen_P0` Static Ray-Taxis Control, `n = 20`):** Archive `Probe P2` showing static ray-taxis alone hurts exploration (`Frozen_P0 - SM_OFF = -1.20` cells, `p = 0.363`), while live SM precision adaptation yields **`+10.325` cells (`17/1/2`, `p = 9.16e-5`)**, cleanly vindicating `GL4`.
6. **`D6` (Exact Re-Extraction of True Non-Double-Counted Counters & `D7`/`D1` Tables):** Recompute true non-multiplied `lyapunov_substeps_checked` across all 20 seeds (dropping `GL3` L1/L2 intermediate snapshots), record true `GL2 alpha=1.00` thermo violations (`128`, not `256`), true ticks (`443,204`, not `468,617`), and programmatically render `D7` and `D1` tables in `REPORT_ADDENDUM.md` directly from JSON so zero hand-transcription errors remain.

---

## Exact Critique of Prior `claude-opus-4-6[1m]` Audit Gaps (`reviews/opus46_r1_review.md`)

`claude-opus-4-6[1m]` issued **`MINOR_REVISIONS_ADDENDUM_ONLY`** after a single-turn (`--tools ""`) static read. Because it ran no live code probes and accepted surface summaries at face value, it missed **every single blocking defect** and introduced factual errors of its own:

1. **Missed `B1` (`GL3` & `GL6` Respawn-Teleportation Confound) AND Mischaracterized `GL3` in `C1`:** Opus 4.6 flagged `S3` (`Intact vs Wiped` null) in `C1`, and then **affirmatively concluded** that `GL3` (`57.5% vs 5.0%`, `+1.0353`) *"measures intra-life path integration / online drift correction."* It completely failed to check `begin_new_life()` vs `Wiped` and missed that `DeadReckon` never gets its pose reset after respawn teleportation (`1.73`-unit offset!), nor that `GL6 Ablated_NullBaseline` suffers the same bug between Phase 1 and Phase 2 (`0.66`-unit offset!).
2. **Missed `B2` (Apples-to-Oranges `d426` vs `d428` Doorway Pinching & Geometry Asymmetry) + Unchecked Broken `D6` Fix:** Opus 4.6 treated the doorway audit as a minor nit (`M1`), failed to notice `d426` was measured post-run with SLAM drift on narrower `half = 0.85` corridors while `d428` was measured at zero drift on `half = 0.96`, and was never re-run to inspect `run_opus46_diagnostics.py:93-99`, which scrambled 11 arguments and cut `0` bonds!
3. **Missed `M1` (2× Double-Counting of `256 → 128` Thermo Violations & 3× Triple-Counting of `GL3` SOR Sweeps):** Never traced `from_bytes()` + `_merge_org_stats()` across `GL2` and `GL3`.
4. **Missed `M2` (Dead Trigger-Reward Audit in `d428_tasks.py:357`):** Never cross-checked `world.last_capture_kind` (`"switch_a"/"switch_b"`) against `d428_tasks.py:357` (`"pad_alpha"/"pad_beta"`).
5. **Missed `M3` (Algebraic Tautology & Fragility of the Per-Tick Thermodynamic Ledger):** Marked Section `1.9` **`PASS`** without expanding `beta_work + (1 - I_phi)*I_total + C_0 - I_phi*ln(n_carved)`, missing both the 4-rung tautology (`n_carved == 1`), post-`t=138` unfalsifiability, and `GL6 seed 42825`'s `+0.00425` near-violation on filtered `alpha = 0.18`.
6. **Factual Errors Inside `opus46_r1_review.md` Itself:**
   - **Line 188 (`M5`):** Falsely called the `+4.15` `SM × Chiral` interaction **"significant"** even though it had not been tested — and `D4` subsequently proved it is **non-significant (`p = 0.1847`)**!
   - **Line 71 (`M4`):** Claimed *"neither arm reliably detects transitions"* in `GL2` to explain `9/2/9`, when `D2` proved **`95%` (`19/20`) of BOTH arms** solved the full Switch A → Door A → Switch B → Vault chain on Life 1!
   - **Throughout:** Cited approximate/inaccurate line numbers off by hundreds of lines (`~2308`, `~484`, `~112`, `~628`), never verified `GL4` against static landmark-ray taxis (`P2`), missed all `B3` hand-transcription hallucinations in `REPORT_ADDENDUM.md`/`DESIGN 11.401`/`RESULTS.md`, and did not audit Observatory `18426` (`ac54d192e`).
