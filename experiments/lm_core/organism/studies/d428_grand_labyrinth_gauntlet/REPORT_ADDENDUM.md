# Stage 8 (`d428_grand_labyrinth_gauntlet`) — Superseding Cross-Family Adversarial Audit Addendum (R2)

> **SUPERSEDING NOTICE:** This R2 addendum **explicitly supersedes** the prior single-turn `claude-opus-4-6[1m]` review (`reviews/opus46_r1_review.md`, `MINOR_REVISIONS_ADDENDUM_ONLY`) and the R1 `REPORT_ADDENDUM.md`. Both independent cross-family adversarial audits — **`claude-opus-5-5[1m] --effort xhigh`** (`113,407` thinking tokens; `reviews/opus55_r1_review.md`, SHA-256 `d9dbde4725014a9b`: **`MAJOR_ISSUES`**, `2B / 10M / 15m`) and **`gemini-4-neon-xhigh`** (live-probing referee; `reviews/neon_xhigh_r1_review.md`, SHA-256 `06e1d86ac8972e4e`: **`MAJOR_ISSUES`**, `3B / 6M / 8m`) — uncovered blocking methodological confounds (`B1–B3`), vacuous/inflated diagnostics (`B2`, `M1`, `M2`, `M9`), and hand-transcription hallucinations (`B3`) that `opus-4-6[1m]` missed. Original confirmatory artifacts (`PREREG_LOCK.json` `12/12`, `results_d428.json`, `audit_extract.json`, `REPORT.md`, and `reviews/opus46_r1_review.md`) remain **100% unmodified** to preserve complete audit history.

**Overall Cross-Family Audit Verdict:** **`MAJOR_ISSUES`**  
**Preregistered Confirmatory Gate:** `overall_pass = false` (`4/6` primary contrasts confirmed **as coded** under Holm-Bonferroni `m = 6, α = 0.05`: `GL3, GL4, GL5, GL6`; `GL1, GL2` `NOT_CONFIRMED`).  
**Mechanistically Deconfounded Verdict (`D2`):** Only **`2/6`** primary rungs (**`GL4`** and **`GL5`**) survive deconfounded at `α = 0.05` once the `begin_new_life()` respawn-teleportation pose-reset confound (`B1`) is removed from `GL3` (`p = 0.0833`) and `GL6` (`p = 0.0759`), alongside **pure intra-life `52D` SLAM drift reduction (`p = 9.537e-06`)** and **matched-geometry `d426 → d428` scaling remediation (`D4`)**.  
**Cryptographic Lock & Programmatic Receipt:** `PREREG_LOCK.json` **`12/12` ALL MATCH** (SHA-256 `8e0986ddca0c2b6f1eb66a7b8349c39f92d527e01b656d4f9f6227312086333f`), `reviews/crossfamily_r2_diagnostics.json` (SHA-256 `2749c50a456be97c`, replay parity error **`0.0`** across `GL2/GL3/GL4/GL6`), `python3 == python3 -O` bit-exact parity (`b283c5635396b17c...`). Every single number below was rendered programmatically from JSON (`reviews/render_addendum_r2.py`) with zero hand-typed transcription.

---

## 1. Executive Triage: What Genuinely Survives vs. What Is Retracted / Downgraded

### A. What Genuinely Survives Independent Cross-Family Verification
1. **Cryptographic Preregistration, Determinism & Pure-Physics Hygiene:** `12/12` `PREREG_LOCK.json` SHA-256 hashes match bit-for-bit (`git diff 2a3d6dd0e` on all 12 locked files = `0` bytes; `fresh_files_present_at_lock == []`, meaning the four candidate output filenames were absent at lock time), `python3 == python3 -O` bit-exact parity (`b283c5635396b17c...`), `0` bare `assert`s across all `.py` files, `0` AI/ML/pickle/BFS/DFS/A*/queue imports, `0` `(x,y)` GPS leaks in `observe()`, **`0` continuous swept wall crossings across `443,204` verified ticks (`571,476` legs)**, **`0` Ostrowski–Reich projected-SOR Lyapunov violations across `6,529,411` true non-tripled sweeps**, `0.0` Hermitian coupling error, `3.357e-11` 116D forgetting Sherman–Morrison log-det telescoping error (`< 1e-10`), and exact max EP relaxation residual `9.9999527e-09 < 1e-8` (`0` unconverged).
2. **`GL4` (`∇_ego I_t` Corridor-Unblocked 116D Directional SM Novelty — Vindicated by `D5a`):** Confirmed (`+9.1250` cells, `18/0/2`, Holm `p_adj = 2.384e-04`, `d = 1.2343`). Live read-only control `Frozen_P0` (`P_sm` frozen at `P_0` -> static landmark-ray taxis without precision adaptation) performs slightly *worse* than `SM_OFF` (`-1.200` cells, `8/0/12`, `p = 0.3631`), while **`Live_SM - Frozen_P0 = +10.325` cells (`17/1/2`, exact `p = 9.155e-05`, `d = 1.1442`)** — and path-normalized efficiency jumps from `0.5996` / `0.6045` to `1.1082` / `0.9430` unique cells per path unit.
3. **`GL5` (`LiveConductance` vs `FrozenMap` — Plasticity Necessity):** Confirmed (`+1.7058`, `20/0/0`, Holm `p_adj = 1.144e-05`, `d = 1.6989`). Accurately framed as **necessity of post-rewiring tactile bond plasticity** (not standalone proof of Tolman latent re-planning over a freshly wiped map).
4. **Pure Intra-Life `10×10` `52D` SLAM Drift Stabilization (`D2`) & Kidnapped-Robot Relocalization:** After completely removing respawn teleportation (`DeadReckon_PoseReset`), `52D` orthonormal oscillator SLAM reduces pure intra-life mean drift from `0.2974` to `0.1297` (**`+0.1677`, `18/0/2`, exact `p = 9.537e-06`, `d = 1.5600`**; Life-1 alone `+0.2389`, `17/0/3`, `p = 1.678e-04`). It also provides genuine start-landmark kidnapped-robot relocalization (`DeadReckon_PoseReset - DeadReckon_Orig = +0.5269`, `8/10/2`, `p = 0.0098`).
5. **Matched-Geometry `d426 → d428` `10×10` Scaling Remediation (`D4`, `5` seeds `9101..9105`):** Mounted on `d426`'s **exact tighter geometry and sparse landmarks** (`half=0.85, wall=0.010, radius=0.036, 25.6` stride-2 landmarks, `σ_odom=0.004, σ_gyro=0.010`), `d428` (`88×88`, `52D`) improves Life-2 completion from `20.0%` to **`100.0%`**, cuts SLAM drift **`8.1×`** (`0.911 → 0.112`), and cuts post-run drifted doorway pinching **`5.7×`** (`21.64% → 3.77%`), whereas giving `d426` `d428`'s wider corridors and `49` landmarks fails (`21.37%` / `16.79%` pinched, `0.0%` completion at `49` landmarks due to `16D` aliasing and `1344` out-of-atlas ticks).
6. **Hardened Local Observatory (`127.0.0.1:18426`, `D7`):** `10/10` local security & truthfulness controls verified PASS (all `7/7` forbidden ports `18419..18425`, strict active-port `Host` & `Origin` binding blocking cross-port `127.0.0.1:9999`, `Content-Type: application/json` `415` on all 4 mutating POST endpoints, `CSP frame-ancestors 'none'` + `X-Frame-Options: DENY`, `0` XSS sinks across `web/*.js`, and step-0 `/api/snapshot` preserving uninitialized `C_0` until Tick 1).

### B. What Is Retracted, Downgraded, or Corrected
1. **`GL3` Score Confirmation & `C1` "Intra-Life Drift Stabilization" Claim (`B1` — RETRACTED / DOWNGRADED):** `begin_new_life()` defaults `reset_spatial_map=False`, leaving `(z_hd, z_grid, x_hat, y_hat, theta_hat)` at the previous life's terminal coordinates after `respawn_at_start()` teleports the body to Start (`DeadReckon` eval tick-0/tick-1 pose offset = **`1.6911`** mean, **`2.4526`** max; `Intact` snaps from `2.0092` to `0.0163` via start-cell landmark `0`, and `DeadReckon` also loses the `W_seq` waypoint channel because `C_grid_lm` is never trained). Resetting **only** pose on respawn (`DeadReckon_PoseReset`) raises `DeadReckon` score `7.0×` (`0.0880 → 0.6149`, completion `5.0% → 32.5%`) and collapses **`Intact - DeadReckon_PoseReset` to `+0.5084` (`11/5/4`, exact `p = 0.0833` — NOT SIGNIFICANT)**. Zero-teleportation Life-1 discovery is likewise non-significant (`13/20` vs `7/20`, discordant `7/1`, exact McNemar **`p = 0.0703`**), and `Wiped_DeadReckon` reaches `50.0%` (`Intact - Wiped_DeadReckon = +0.1822`, `p = 0.2842`, NS). Moreover, **`83.49%`** of `S8`'s `+1.0158` drift reduction was respawn teleportation.
2. **`GL6` Score Confirmation (`B1` + 6× Bundling — DOWNGRADED):** Between Phase 0 and Phase 1, `from_bytes()` resets pose to `(0, 0, 0)` on both arms; between Phase 1 and Phase 2, `begin_new_life()` does **not**, imposing a `0.6608` mean (`1.2697` max) unreset pose error on `Ablated_NullBaseline`. Resetting Phase-2 pose (`Ablated_P2PoseReset`) collapses **`Intact - Ablated_P2PoseReset` to `+0.5120` (`12/0/8`, exact `p = 0.0759` — NOT SIGNIFICANT)**. By phase: Phase 1 (matched `R3` pose) is `+0.6316` (`17/0/3`, `p = 0.0022`, exploratory, still 6-factor bundled), while Phase 2 deconfounded is `-0.1196` (`6/1/13`, `p = 0.4592`). Single-factor `S7` (`EP shared_pool`) is non-significant both headroom-matched (`+0.3332`, `p = 0.1362`, confounded by `4×` total capacity `0.32` vs `0.08`) AND total-capacity-matched `b_tot/4 = 0.02`/bank (`D6`: **`+0.5605`, `12/0/8`, exact `p = 0.0759`**).
3. **`0/2,040 < 3` / `0.00%` Pinched Doorway Remediation Claim (`B2` — RETRACTED):** R1 `reviews/run_opus46_diagnostics.py:93-99` scrambled 11 positional arguments to `_nb_update_atlas_bonds` (passing `g_min = True = 1.0`, cutting **`0` bonds**, `min_bond_g = 0.998`) and fabricated `0/2,040 < 3, min = 4, mean = 4.1975`. With corrected arguments and engine `dx = 0.045`, zero-drift live-kernel auditing cuts `16,440` bonds and yields `0/2,040` pinched, **`285/2,040` (`13.97%`) `< 3` open**, `min = 2`, `mean = 2.9368`. On **all 20 fresh post-run drifted `GL3 Intact` atlases** (`1,826` explored doorways, exact `d426_stress_diagnostic.py` 2-bond + exposure-gated criterion), **`102/1,826` (`5.59%` pooled, `5.86%` seed mean; range `0.98%–17.39%`) are pinched (`0` open)** and **`546/1,826` (`29.90%` pooled, `30.14%` seed mean) are `< 3` open** (`mean = 3.031`; first-10-seed subset reproduces `43/905 = 4.75%` pinched, `269/905 = 29.72% < 3`, `mean = 3.077`).
4. **`GL4` `ChiralRing` Peierls/Aharonov–Bohm Attribution, "Positive Synergy", `S5` BH Robustness, and Behavioral Parity TOST (`D5`, `D1` — RETRACTED / QUALIFIED):**
   - "Positive synergy" (`REPORT.md:67`) is **RETRACTED** (`SM × Chiral +0.55` interaction = `+4.15`, `p = 0.1847`; mirror `-0.55` = `+2.75`, `p = 0.4962`).
   - `S5` (`ChiralHall -0.55`) BH confirmation depends on padding the `m = 8` family with near-guaranteed `S2` and `S8`: excluding `S2` & `S8` (`m = 6`) leaves `S4` confirmed (`q = 0.0323`) but drops **`S5` to `q = 0.0560` (NOT CONFIRMED)**.
   - Behavioral mirror-parity TOST (`D5b`) is **underpowered at `n = 20`**: `main_pos - main_neg` mean `+0.50` cells, 90% CI `[-3.16, +4.16]`, failing equivalence at all `Δ <= 4.0` (`Δ_min = 4.16` cells; `u11 - u1m` `Δ_min = 6.78`; `u01 - u0m` `Δ_min = 5.89`). Parity is established algebraically at the kernel (`0.0` error), NOT via behavioral TOST.
   - **Constant-`α` wall-follow control (`D5c`):** Removing `ChiralRing` and applying a static fixed deflection angle `α = mean(|α_hall|_contact)` (`0.1813 rad` at `SM=ON`, `0.1944 rad` at `SM=OFF`) already yields **`+3.40` cells vs `Ω = 0` (`14/1/5`, `p = 0.0409`)** and `25.05` cells at `SM=ON` vs `ChiralRing`'s `24.30`. **`ChiralRing - ConstantAlpha_contact` is non-significant (`+1.025` factorial main, `12/0/8`, `p = 0.4035`; `-0.75` at `SM=ON`, `p = 0.8517`)**, and `ChiralRing - ConstantAlpha_all` is likewise non-significant (`+3.20`, `p = 0.0616`). Thus `S4`/`S5` cannot be attributed to dynamic Peierls ring currents over a static wall-deflection angle.
5. **Thermodynamic Ledger & `S2` Bookkeeping Framing (`M1`/`M3` — DOWNGRADED):** Expanding `margin(t) = W/T_act + (1 - I_φ)I_total + C_0 - I_φ ln(n_carved)` proves `margin(t) >= 0` holds **algebraically by construction** whenever `n_carved == 1` — which covers 100% of `GL1, GL3, GL4, GL5` (`302,841 / 443,204` = **`68.33%`** of all ticks, and `73.28%` of filtered ticks). Over non-trivial `n_carved >= 2` ticks (`110,356` filtered ticks, `26.72%`), clean zero-noise `GL6` filtered `α = 0.18` dipped to **`+0.00425` nats** (`< 0.5` tick from failing). In `GL2 α = 1.00`, violations occur exclusively on early ticks `t <= 138` (`128` pre-`R3`, `0` post-`R3`). This is an **early-tick floor-carving bookkeeping inequality**, NOT a general 2nd-Law test.
6. **Aggregation Bugs, Dead Audit Code, and Transcription Hallucinations (`B3`, `M1`, `M2`, `M8`, `M9` — CORRECTED):**
   - **`GL2 α = 1.00` thermo violations:** True count = **`128`** (`19/20` seeds), NOT `256` (exact `2×` double-count from `from_bytes()` restoring `per_tick_thermo_violations` + `_merge_org_stats()` summing).
   - **Ostrowski–Reich SOR sweeps:** True non-tripled count = **`6,529,411`** (`0` violations), NOT `7,573,212` (`GL3` `Intact` `422,819` vs `885,853` and `DeadReckon` `513,849` vs `1,094,616` added **`1,043,801`** phantom sweeps via cumulative 3-life snapshots).
   - **Total ticks:** **`443,204`** (`22,930` think + `420,274` act; `571,476` legs), NOT `468,617` (erroneously written into `DESIGN 11.401` and `RESULTS.md`).
   - **R1 `REPORT_ADDENDUM.md` transcription hallucinations:** All 6 `D7` LOO ranges, 5/6 SDs, 5/6 bootstrap CIs, and `GL1` Phase-2 conditioned mean diff (`+0.0445` vs true **`+0.5282`**, a `12×` error; `p1>=2` `+0.4959` vs **`+0.4983`**) were hand-transcribed wrong despite `reviews/opus46_r1_diagnostics.json` containing the exact values.
   - **Dead trigger-direct-reward counter (`d428_tasks.py:357`):** Checks `"pad_alpha"/"pad_beta"` while `d428_world.py` emits `"switch_a"/"switch_b"`; zero trigger reward is actually enforced by `_require(float(e["value"]) == 0.0)` in `d428_world.py:2005`.
   - **Post-lock renderer & undeclared overrides (`M8`, `m1`, `m4–m6`):** Locked `generate_report.py` was not executed before locking (line 252 `.items()` crash + wrong `d426` schema keys); unlocked `render_report_postlock.py` hard-coded verdicts and prose literals. Harness overrides `starvation_enabled=False` on `GL1–GL5`, random rotations, and per-rung respawn jitter (`0.010/0.012/0.0`) were not listed in `RUNG_CONFIG_OVERRIDES`. Hygiene gates are lexical (`d428_engine.py` contains `food_conf`/`food_surp`, world-calibrated shock/scent thresholds, and stale `96x96`/`32D`/`76D` docstrings; landmark orientation provides an allocentric heading compass and `regime_sig` encodes door state).

---

## 2. Archived Audit Lineage & Critique of Superseded `claude-opus-4-6[1m]` Review

| Audit Round | Auditor / Artifact | Verdict | Archive Path & SHA-256 | Status |
|---|---|---|---|---|
| R1 (Superseded) | `claude-opus-4-6[1m]` (static `--tools ""`, 13 files, excluded Observatory/server) | `MINOR_REVISIONS_ADDENDUM_ONLY` | `reviews/opus46_r1_review.md` (`0b8b813cc702ef3c`) | **SUPERSEDED** |
| R2 Cross-Family A | `claude-opus-5-5[1m] --effort xhigh` (`113,407` thinking tokens, all 17 files) | **`MAJOR_ISSUES`** (`2B / 10M / 15m`) | `reviews/opus55_r1_review.md` (`d9dbde4725014a9b`) | **ACTIVE** |
| R2 Cross-Family B | `gemini-4-neon-xhigh` (zero-prior live-probing referee) | **`MAJOR_ISSUES`** (`3B / 6M / 8m`) | `reviews/neon_xhigh_r1_review.md` (`06e1d86ac8972e4e`) | **ACTIVE** |
| R2 Diagnostics | Consolidated Read-Only `D1–D6` Verification (`--workers 2`, `0.0` replay diff) | `12/12` Lock Match | `reviews/crossfamily_r2_diagnostics.json` (`2749c50a456be97c`) | **VERIFIED** |

**Why `opus-4-6[1m]` Is Superseded:** Operating without execution or live probing, `opus-4-6[1m]` missed `B1` (`GL3`/`GL6` stale-pose respawn confound, affirmatively misattributing `GL3` in `C1` to online intra-life drift), `B2` (non-comparable `d426` vs `d428` doorway/geometry baselines and the broken R1 `D6` script that scrambled 11 arguments), `B3` (R1 Addendum transcription errors), `M1`/`M9` (`256 → 128` double-counting and `GL3` 3× SOR sweep inflation), `M2` (dead trigger-reward counter), `M3` (tautological single-floor ledger), `M3b/M5a` (constant-`α` wall-follow control & `S7` `4×` capacity confound), and `M10` (excluded Observatory/server files). It also introduced two direct factual errors: claiming `GL4`'s `SM × Chiral` interaction was significant (`p = 0.1847`) and claiming neither `GL2` arm detected transitions (`95%` solved Life 1).

---

## 3. Programmatically Verified Statistical & Invariant Tables (`D1`)

### 3.1 Primary Confirmatory Contrasts (`GL1–GL6`, `n = 20` Fresh Seeds `42811..42830`, Exact `2^n_nz` DP Wilcoxon, Holm `m = 6`, Bootstrap `B = 20,000`, Seed `20261130`)

| Rung | Mean Diff | SD (`ddof=1`) | Cohen's `d` | 95% Student-t CI | 95% Bootstrap CI | LOO Mean Range | W/T/L | Exact DP Wilcoxon `p` (num/den) | Holm `p_adj` | Coded Verdict | Deconfounded Audit Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **GL1** | `+0.3508` | `1.9514` | `+0.1798` | `[-0.5625, +1.2640]` | `[-0.5138, +1.1477]` | `[+0.1599, +0.6091]` | `10/3/7` | `0.3529` (`46252/131072`) | `0.7057` | **NOT_CONFIRMED** | NOT_CONFIRMED (honest underpowered null) |
| **GL2** | `+0.1559` | `0.8500` | `+0.1834` | `[-0.2419, +0.5537]` | `[-0.2017, +0.5207]` | `[+0.0691, +0.2150]` | `9/2/9` | `0.4683` (`122760/262144`) | `0.7057` | **NOT_CONFIRMED** | NOT_CONFIRMED (honest null; 95% Life-1 solve) |
| **GL3** | `+1.0353` | `0.9669` | `+1.0708` | `[+0.5828, +1.4878]` | `[+0.6101, +1.4421]` | `[+0.9789, +1.1372]` | `13/6/1` | `2.441e-04` (`4/16384`) | `9.766e-04` | **CONFIRMED** | **CONFOUNDED (`B1`)**: PoseReset `+0.5084`, `11/5/4`, `p = 0.0833` (NS); pure intra-life drift survives (`p = 9.537e-06`) |
| **GL4** | `+9.1250` | `7.3929` | `+1.2343` | `[+5.6650, +12.5850]` | `[+5.9250, +12.2250]` | `[+8.4737, +9.9737]` | `18/0/2` | `4.768e-05` (`50/1048576`) | `2.384e-04` | **CONFIRMED** | **CONFIRMED & VINDICATED (`D5a`)**: vs `Frozen_P0` `+10.325` cells, `17/1/2`, `p = 9.155e-05` |
| **GL5** | `+1.7058` | `1.0041` | `+1.6989` | `[+1.2359, +2.1758]` | `[+1.3092, +2.1597]` | `[+1.5718, +1.7782]` | `20/0/0` | `1.907e-06` (`2/1048576`) | `1.144e-05` | **CONFIRMED** | **CONFIRMED** (post-rewiring bond-plasticity necessity) |
| **GL6** | `+0.7321` | `0.9210` | `+0.7950` | `[+0.3011, +1.1632]` | `[+0.3351, +1.1197]` | `[+0.6494, +0.8297]` | `15/0/5` | `0.0022` (`2344/1048576`) | `0.0067` | **CONFIRMED** | **CONFOUNDED (`B1`) + 6× BUNDLED**: P2PoseReset `+0.5120`, `12/0/8`, `p = 0.0759` (NS) |

### 3.2 Secondary Contrasts (`S1–S8`, BH-FDR `m = 8` vs. Sensitivity `m = 6` Excluding Near-Guaranteed `S2` & `S8`)

| Secondary Contrast | Mean Diff | SD | `d` | 95% Bootstrap CI | LOO Range | W/T/L | Exact `p` | BH `q` (`m=8`) | BH `q` (`m=6`) | Audit Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `S1_GL1_OldGoalIntrusions_Saved` | `+0.0500` | `0.3099` | `+0.1613` | `[-0.0875, +0.1750]` | `[+0.0263, +0.0921]` | `5/13/2` | `0.6094` | `0.6094` | `0.6094` (NO) | NOT_CONFIRMED |
| `S2_GL2_ThermoFalsification_Alpha018_vs_Alpha100_MinMargin` | `+1.1787` | `0.3008` | `+3.9182` | `[+1.0471, +1.3039]` | `[+1.1490, +1.2097]` | `20/0/0` | `1.907e-06` | `7.629e-06` | `excluded` | Bookkeeping early-carving discriminator (`M1`/`M3`); `128` true viol. (NOT `256`), all `t <= 138` |
| `S3_GL3_10x10_SLAM_vs_Wiped` | `+0.1003` | `0.8831` | `+0.1136` | `[-0.2828, +0.4641]` | `[+0.0410, +0.2057]` | `11/2/7` | `0.5226` | `0.5973` | `0.6094` (NO) | NOT_CONFIRMED (weak inter-life transfer on 10×10) |
| `S4_GL4_ChiralHall_Pos055_FactorialMain` | `+4.4250` | `6.5660` | `+0.6739` | `[+1.6250, +7.2000]` | `[+3.8421, +4.9737]` | `14/0/6` | `0.0054` | `0.0144` | `0.0323` (YES) | CONFIRMED (`m=6` `q = 0.0323`), **but NS vs constant-`α` wall-follow (`D5c`: `+1.025`, `p = 0.4035`)** |
| `S5_GL4_ChiralHall_Neg055_MirrorParityMain` | `+3.9250` | `6.9496` | `+0.5648` | `[+0.8494, +6.8000]` | `[+3.3158, +4.7895]` | `16/0/4` | `0.0187` | `0.0374` | `0.0560` (NO) | **FRAGILE**: `m=8` `q = 0.0374` -> **`m=6` `q = 0.0560` (NOT CONFIRMED excl. `S2`/`S8`)** |
| `S6_GL5_TolmanRewiring_LiveMap_vs_FlatAdditive` | `+0.1415` | `0.5757` | `+0.2458` | `[-0.1274, +0.3636]` | `[+0.0934, +0.2407]` | `14/1/5` | `0.0602` | `0.0963` | `0.1204` (NO) | NOT_CONFIRMED |
| `S7_GL6_SingleFactor_SharedPool_vs_IsolatedHeadroomMatched` | `+0.3332` | `1.0078` | `+0.3306` | `[-0.0948, +0.7510]` | `[+0.2485, +0.4307]` | `12/1/7` | `0.1362` | `0.1816` | `0.2043` (NO) | NOT_CONFIRMED (`4×` total-capacity confound `0.32` vs `0.08`); `b_tot/4` matched (`D6`): `+0.5605`, `12/0/8`, `p = 0.0759` (still NS) |
| `S8_GL3_10x10_SLAM_DriftReduction` | `+1.0158` | `0.2646` | `+3.8384` | `[+0.9065, +1.1338]` | `[+0.9828, +1.0328]` | `20/0/0` | `1.907e-06` | `7.629e-06` | `excluded` | `83.49%` inflated by `B1` teleportation; **pure intra-life survives**: `+0.1677`, `18/0/2`, `p = 9.537e-06` |

### 3.3 Exact Stratified & Power Receipts (`GL1`, `GL2`, `GL3 C1`, `GL4` Exploratory Post-Hoc Tests)
- **`GL1` (`rat_labyrinth_8x8`):** `d = 0.1798`, observed power (descriptive transform of `p`) = `12.3%` (`α=0.05`, `N_80 = 255`) / `3.2%` (Holm, `N_80 = 393`). Conditioned on both arms `phase1_goals >= 2` (`n = 15`): **`+0.4983`**. Conditioned on both arms capturing in Phase-2 eval (`n = 15`): **`+0.5282`** (correcting R1 Addendum's `12×` transcription error `+0.0445`).
- **`GL2` (`causal_quest_8x8`):** `d = 0.1834`, `N_80 = 245` / `377`. Life-1 discovery rate = `95.0%` (`19/20`) on BOTH `Coupled` and `NoPortal` (`n = 19` both-discovered diff = `+0.1641`, `9/1/9`). *(Note: `portals_learned_count` increments on switch-triggered regime transitions and is therefore a success proxy; R1's causal correlation framing is withdrawn.)*
- **`GL3` `S3` (`Intact` vs `Wiped`, exploratory):** Conditioned on Life-1 discovery (`n = 13`): `+0.2892`, `9/0/4`, exact `p = 0.1465` (NS); Life-1 miss (`n = 7`): `-0.2503`.
- **`GL4` Exploratory Simple Effects & Interactions (unadjusted):** `SM × Chiral (+0.55)` = `+4.15` (`p = 0.1847`, NS); `SM × Chiral (-0.55)` = `+2.75` (`p = 0.4962`, NS); simple `GradSM` at `Ω = 0` = `+7.05` (`p = 0.0075`); simple `Chiral +0.55` at `SM = ON` = `+6.50` (`p = 0.0097`); at `SM = OFF` = `+2.35` (`p = 0.4105`).

### 3.4 Non-Double-Counted Counters & Multi-Floor Thermodynamic Ledger Breakdown (`D1`)
- **True Verified Ticks & Legs:** `443,204` ticks (`22,930` think + `420,274` act), `571,476` legs, `0` wall crossings.
- **True Non-Tripled Ostrowski–Reich SOR Sweeps:** **`6,529,411`** sweeps (`0` violations) vs `7,573,212` stored (`1,043,801` phantom sweeps from `GL3`'s 3-life cumulative snapshots).
- **True Non-Doubled `GL2 α = 1.00` Thermo Violations:** **`128`** (`128` pre-`R3` + `0` post-`R3`, across `19/20` seeds, all at tick `t <= 138`) vs `256` double-counted.
- **Exact Max EP Relaxation Residual:** `9.9999527e-09 < 1e-8` (`0` unconverged; `REPORT.md` printed `1.000e-08` via `:.3e` rounding).
- **Tautological (`n_carved == 1`) vs. Non-Trivial (`n_carved >= 2`) Thermo Ticks:** Across all arms, `302,841/443,204` (**`68.33%`**) have `n_carved == 1` (`margin >= 0` by algebra); `140,363` (`31.67%`) have `n_carved >= 2`. Across filtered `α = 0.18` arms (`413,083` ticks), `110,356` (**`26.72%`**) are non-trivial (`n_carved >= 2`, `0` violations):

| Multi-Floor Arm (`GL1, GL3, GL4, GL5` = `0%` `n_carved >= 2`) | `n_carved == 1` Ticks | `n_carved >= 2` Ticks | Total Ticks | Non-Trivial Fraction | Min Margin (`n_carved >= 2` Only) |
|---|---:|---:|---:|---:|---:|
| `GL2.intact` | `1,625` | `20,725` | `22,350` | `92.73%` | `+0.34475` |
| `GL2.no_portal` | `1,625` | `21,653` | `23,278` | `93.02%` | `+0.34475` |
| `GL2.unfiltered_alpha100` | `114` | `30,007` | `30,121` | `99.62%` | `-0.75345` |
| `GL6.intact` | `5,162` | `21,801` | `26,963` | `80.86%` | `+0.00425` |
| `GL6.single_factor_iso_match` | `5,209` | `21,924` | `27,133` | `80.80%` | `+0.00425` |
| `GL6.ablated_null` | `2,750` | `24,253` | `27,003` | `89.82%` | `+3.96269` |

---

## 4. Live Mechanistic Deconfound & Control Receipts (`D2–D6`)

### 4.1 `D2` (`B1`): Full 20-Seed Respawn Pose-Reset Deconfound (`GL3` & `GL6`)

| Rung / Arm | Score / Composite | Completion | Mean SLAM Err | Respawn Tick-0 -> Tick-1 Err | Contrast vs `Intact` (W/T/L, Exact `p`) |
|---|---:|---:|---:|---:|---|
| `GL3` `Intact_52D_SLAM` | `1.1233` | `57.5%` | `0.1297` | `2.0092 -> 0.0163` | Reference |
| `GL3` `DeadReckon_Orig` (stale pose) | `0.0880` | `5.0%` | `1.1455` | `1.6911 -> 1.6911` (max `2.4526`) | `+1.0353` (`13/6/1`, `p = 2.441e-4`, **CONFOUNDED**) |
| `GL3` **`DeadReckon_PoseReset`** | **`0.6149`** | **`32.5%`** | **`0.2974`** | `0.0000 -> 0.0000` | **`+0.5084`** (`11/5/4`, **`p = 0.0833` NS**) |
| `GL3` **`Wiped_DeadReckon`** | **`0.9411`** | **`50.0%`** | `0.2937` | `0.0000 -> 0.0000` | `+0.1822` (`10/3/7`, `p = 0.2842` NS) |
| `GL6` `Intact_FullStack` | `-1.0772` | — | — | P2 `0.6493 -> 0.0285` | Reference |
| `GL6` `Ablated_Orig` (P2 stale pose) | `-1.8093` | — | — | P2 `0.6608 -> 0.6608` (max `1.2697`) | `+0.7321` (`15/0/5`, `p = 0.0022`, **CONFOUNDED**) |
| `GL6` **`Ablated_P2PoseReset`** | **`-1.5892`** | — | — | P2 `0.0000 -> 0.0000` | **`+0.5120`** (`12/0/8`, **`p = 0.0759` NS**) |

- **GL3 Life-1 Zero-Teleportation Discovery:** `Intact` `13/20` (`65.0%`) vs `DeadReckon` `7/20` (`35.0%`), discordant `7/1`, exact McNemar `p = 0.0703` (NS).
- **GL3 Pure Intra-Life SLAM Drift Reduction:** `DeadReckon_PoseReset - Intact = +0.1677` (`18/0/2`, exact **`p = 9.537e-06`**, `d = 1.5600` — cleanly survives!).
- **GL6 Phase Split:** Phase 1 (matched `R3` pose) `+0.6316` (`17/0/3`, `p = 0.0022`); Phase 2 original `+0.1006` (`10/0/10`, `p = 0.6543`); Phase 2 pose-reset `-0.1196` (`6/1/13`, `p = 0.4592`).

### 4.2 `D3` (`B2`): Corrected Live-Kernel Zero-Drift & Full 20-Seed Post-Run Drifted Doorway Audit

| Doorway Audit Method (`10×10` Procedural Mazes) | Seeds / Doorways | Cut Bonds `<0.25` | Pinched (`0` open) | `< 3` Open | Mean Open Cells | Min Open | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| R1 Buggy `D6` (11 scrambled args, `g_min=True`) | `20` / `2,040` | **`0`** | `0` (`0.00%`) | `0` (`0.00%`) | `4.1975` | `4` | **RETRACTED (vacuous)** |
| **Corrected Zero-Drift Live Kernel (`dx=0.045`)** | `20` / `2,040` | `16,440` | `0` (`0.00%`) | **`285` (`13.97%`)** | `2.9368` | `2` | Synthetic zero-drift |
| **Post-Run Drifted `GL3 Intact` (10-seed check)** | `10` / `905` | Live atlas | **`43` (`4.75%` / `4.77%` mean)** | **`269` (`29.72%`)** | `3.077` | `0` | Matches referee `P1B` |
| **Post-Run Drifted `GL3 Intact` (ALL 20 SEEDS)** | `20` / `1,826` | Live atlas | **`102` (`5.59%` / `5.86%` mean; max `17.39%`)** | **`546` (`29.90%` / `30.14%` mean)** | `3.031` | `0` | **GROUND TRUTH** |

### 4.3 `D4`: Matched-Geometry `d426` vs. `d428` `10×10` Stress Check (`5` Seeds `9101..9105`, `2` Lives × `1,100` Steps)

| Engine | Maze Geometry & Landmarks (`σ=0.004/0.010`) | LM | Overall Comp. | Life-2 Comp. | Life-2 Steps | SLAM Mean / Max | Out-of-Atlas Ticks | Pinched Seed Mean (Pooled) | `< 3` Open | Mean Open |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Unmodified `d426` (`56×56`, `16D`) | `d426` (`half=0.85, w=0.010, r=0.036`, stride-2) | `25.6` | `10.0%` | `20.0%` | `1051.8` | `0.911 / 3.757` | `0` | `21.64%` (`20.87%`) | `66.33%` | `1.747` |
| Unmodified `d426` (`56×56`, `16D`) | `d428` (`half=0.96, w=0.008, r=0.032`, stride-2) | `25.6` | `20.0%` | `40.0%` | `993.0` | `1.010 / 4.214` | `1067` | `21.37%` (`21.05%`) | `68.80%` | `1.752` |
| Unmodified `d426` (`56×56`, `16D`) | `d428` (`half=0.96, w=0.008, r=0.032`, checker `49`) | `49.0` | `0.0%` | `0.0%` | `1100.0` | `0.857 / 3.585` | `1344` | `16.79%` (`15.94%`) | `56.93%` | `2.099` |
| `d428` (`88×88`, `52D` SLAM) | `d426` (`half=0.85, w=0.010, r=0.036`, stride-2) | `25.6` | `100.0%` | `100.0%` | `195.0` | `0.112 / 0.381` | `0` | `3.77%` (`3.76%`) | `33.41%` | `2.904` |
| `d428` (`88×88`, `52D` SLAM) | `d428` (`half=0.96, w=0.008, r=0.032`, checker `49`) | `49.0` | `100.0%` | `100.0%` | `206.2` | `0.130 / 0.398` | `0` | `4.06%` (`3.99%`) | `26.08%` | `3.120` |

### 4.4 `D5`: `GL4` Mechanistic Controls (`Frozen_P0`, Constant-`α` Wall-Follow, Mirror-Parity TOST & Path Metrics, `n = 20`)
- **Causal Vindication of `∇_ego I_t` (`D5a`):** `Frozen_P0` cell means = `11.55` (`Ω=+0.55`) / `9.90` (`Ω=0`). `Frozen_P0 - SM_OFF` = `-1.200` (`8/0/12`, `p = 0.3631`). **`Live_SM - Frozen_P0` factorial main = `+10.325` cells (`17/1/2`, exact `p = 9.155e-05`, `d = 1.1442`)**; simple at `Ω = 0`: `+7.90` (`16/0/4`, `p = 0.0075`); simple at `Ω = +0.55`: `+12.75` (`18/0/2`, `p = 6.866e-05`).
- **Constant-`α` Wall-Follow Control (`D5c`):** Mean live `|α_hall|` = `0.1813 rad` (contact) / `0.1793 rad` (all) at `SM=ON`, and `0.1944 rad` (contact) / `0.1936 rad` (all) at `SM=OFF`. Static `const_alpha_contact` reaches `25.05` (`SM=ON`) / `10.30` (`SM=OFF`), beating `Ω = 0` by `+3.40` (`14/1/5`, `p = 0.0409`). **`ChiralRing - const_alpha_contact` = `+1.025` (`12/0/8`, `p = 0.4035` NS; `-0.75` at `SM=ON`, `p = 0.8517`; `+2.80` at `SM=OFF`, `p = 0.2686`)**. Using all-ticks `const_alpha_all` (`20.05` / `10.95`): `ChiralRing - const_alpha_all` = `+3.20` (`12/1/7`, `p = 0.0616` NS; `const_alpha_all - Zero` = `+1.225`, `p = 0.4461`).
- **Mirror-Parity TOST (`D5b`):** `u11 - u1m` mean `+1.20` (90% CI `[-4.38, +6.78]`, `p_wilc = 0.5892`, `Δ_min = 6.78`); `u01 - u0m` mean `-0.20` (90% CI `[-5.89, +5.49]`, `p_wilc = 0.8478`, `Δ_min = 5.89`); `main_pos - main_neg` mean `+0.50` (90% CI `[-3.16, +4.16]`, `p_wilc = 0.8623`, `Δ_min = 4.16`, fails TOST at `Δ = 4.0` with `p = 0.0575`).

| `GL4` Cell | Mean Unique Cells | Mean Path Length | Cells / Path Unit | Act Ticks / Cell |
|---|---:|---:|---:|---:|
| `sm1_ch_pos` | `24.30` | `21.832` | `1.1082` | `18.00` |
| `sm1_ch_zero` | `17.80` | `19.315` | `0.9430` | `32.18` |
| `sm1_ch_neg` | `23.10` | `21.973` | `1.0418` | `21.18` |
| `sm0_ch_pos` | `13.10` | `21.523` | `0.5996` | `53.54` |
| `sm0_ch_zero` | `10.75` | `17.143` | `0.6045` | `56.72` |
| `sm0_ch_neg` | `13.30` | `21.367` | `0.6213` | `51.18` |

### 4.5 `D6`: `S7` Total-Capacity-Matched Isolated-Bank Control (`b_tot / 4 = 0.02`/Bank on `GL6`, `n = 20`)
- `Intact_SharedPool` (total `<= 0.08`): composite **`-1.0772`**
- `Isolated_HeadroomMatched` (per-bank `<= 0.08`, total observed **`0.32`** — `4×` capacity confound): composite **`-1.4103`** (`S7` diff `+0.3332`, `p = 0.1362` NS)
- **`Isolated_CapMatched_b4`** (per-bank `<= 0.02`, total observed **`0.08`** — exact total-capacity match): composite **`-1.6377`** -> **`Intact - Isolated_CapMatched_b4 = +0.5605` (`12/0/8`, exact `p = 0.0759`, `d = 0.4719` — still NOT SIGNIFICANT at `α = 0.05`)**; headroom-vs-`b_tot/4` difference = `+0.2273` (`p = 0.3118`).

---

## 5. Stage 8 Clean Grand Labyrinth Observatory (`127.0.0.1:18426`) Hardening & Honest Disclosure (`D7`)

### 5.1 R2 Hardening Receipts (Unlocked Files Only — `12/12` Locked Files Untouched)

| Hardening Control (`test_d428_server_security.py --port 18426`) | Verified Receipt |
|---|---|
| `PREREG_LOCK.json` Immutability | **`12/12`** before & **`12/12`** after |
| AST Hygiene (All `15` `.py` files) | **`0` bare `assert`s**, **`0` forbidden imports** |
| Security & Truthfulness Suite | **`10/10` PASS** (self-verified local suite) |
| Loopback CLI & All `7/7` Forbidden Ports | `0.0.0.0` rejected; ports `[18419, 18420, 18421, 18422, 18423, 18424, 18425]` ALL rejected |
| Active-Port `Host` & `Origin` Binding | Cross-port `Host: 127.0.0.1:9999`, `Origin: http://127.0.0.1:9999`, `http://localhost:9999`, `http://127.0.0.1`, `http://[`, and `null` ALL rejected (`HTTP 403`; WS rejected with HTTP `403` at handshake / close `1008`) |
| Strict `Content-Type: application/json` (`415`) | Missing or `text/plain` `Content-Type` rejected with HTTP `415` on `/api/kill_restart_bytes`, `/api/relocate_goal`, `/api/command`, and `/api/replay/load` |
| Clickjacking & MIME-Sniffing Headers | `Content-Security-Policy: frame-ancestors 'none'`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff` verified on `/` and `/api/health` |
| Frontend `web/*.js` XSS Sink Audit | `['app.js', 'petri.js']`: **`0` matches** for `innerHTML` / `outerHTML` / `insertAdjacentHTML` / `document.write` (replaced `app.js:342` numeric `.innerHTML` with `replaceChildren`) |
| Pre-Tick-1 `C_0` Immutability Fix (`d428_observatory.py`) | `/api/snapshot` at `step == 0` leaves `_thermo_c0_initialized = False`; Tick-1 `step(1)` anchors `C_0 = 0.438288` nats |
| `d414` Replay & `R3` Zero-Pickle Byte Restart | `120/120` frames (`7,121,834` B `< 8 MiB`, `200 OK`); `/api/kill_restart_bytes` `784,266` B (`sha=6ec1b01b59f7`), exact `0.0` round-trip error |

### 5.2 Honest Observatory & Snapshot Interface Disclosures (`M10`, `m2`, `m7`, `m14`)
- **Interactive Preset Parameter Drift vs. `PREREG_LOCK.json`:** Interactive Observatory presets intentionally tune visibility/dynamics differently from the locked confirmatory rungs and MUST NOT be cited as identical confirmatory replays: `causal_quest_8x8` uses regime noise `0.38 / dropout 0.16` (study: `0.52 / 0.22`); `grand_gauntlet_10x10` uses `σ = 0.0085 / 0.020` (study: `0.0095 / 0.024`); `full_stack_survival_8x8` adds `0.18 / 0.08` regime noise (study: `0.0`); `rat_labyrinth_8x8` uses `κ_slow = 0.0022, ε = 1e-12` (study `GL1`: `0.55, 1e-2`); `branching_deadend_8x8` keeps curiosity/fatigue enabled (study `GL4`: `0.0`).
- **Live Interactive Mutations & Snapshot Caveats:** Interactive toggles mutate config mid-life (resetting `chiral_p` and running a 36-sweep re-equilibration on portal toggles). In locked `d428_world.py`, `load_snapshot()` replaces wall dicts without rebinding `_shortcut_wall` / `_tolman_*_wall` or restoring `_initial_entities`/RNG state. In locked `d428_engine.py`, `from_bytes()` restores all 15 persistent memory arrays and ledger scalars (`0.0` exact error) while re-initializing pose, chiral ring, regime resonator, `active_floor`, `z_body`, and RNG.
- **Local Threat Model:** The Observatory is a single-user loopback tool (no auth token, synchronous intervention/replay handling on the asyncio event loop, no strict per-frame schema beyond finite-number checks); port-bound `Host`/`Origin`, `Content-Type: application/json`, `CSP frame-ancestors 'none'`, `0` XSS sinks, and `8 MiB`/`1 MiB` caps mitigate local cross-port CSRF/CSWSH, clickjacking, and oversized/NaN payloads.

---

## 6. Required Upstream Ledger Repairs (`DESIGN 11.401`, `RESULTS.md`, `LEDGER.md`)

Locked `REPORT.md` is intentionally left unmodified for historical provenance. Upstream repository summaries (`DESIGN 11.401`, `RESULTS.md`, `LEDGER.md`) MUST be synchronized with this R2 addendum:
1. Replace erroneous `468,617` ticks with **`443,204` ticks (`571,476` legs)**, `7,573,212` SOR sweeps with **`6,529,411` true non-tripled sweeps**, and `256` `GL2 α=1.00` violations with **`128` true violations**.
2. Retract `0/2,040 < 3` / `0.00%` pinched doorway claims; report corrected zero-drift `285/2,040` (`13.97% < 3`) and 20-seed post-run drifted **`5.59%` pinched / `29.90% < 3`** alongside matched-geometry `D4` (`21.64% → 3.77%`).
3. Downgrade `GL3` (`p = 0.0833` pose-reset; pure intra-life drift `p = 9.537e-06` survives) and `GL6` (`p = 0.0759` P2 pose-reset; `S7` `b_tot/4` `p = 0.0759`), recording **`2/6` deconfounded primary confirmations (`GL4`, `GL5`)**.
4. Retract `GL4` "positive synergy" (`p = 0.1847`), note `S5` BH fragility (`q = 0.0560` excl. `S2`/`S8`), and qualify `ChiralRing` against the constant-`α` wall-follow control (`p = 0.4035`).
