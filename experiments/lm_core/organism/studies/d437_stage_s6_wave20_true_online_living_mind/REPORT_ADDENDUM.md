# Superseding Read-Only Forensic Addendum (`d437_stage_s6_wave20_true_online_living_mind`)

**Superseding Headline Verdict:** **`STAGE S6 PARTIAL / SCOPE-QUALIFIED (6/6 PRIMARY HOLM, 15/15 SECONDARY BH-FDR, 62/65 NON-TAUTOLOGICAL GATES)`**

> **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS — SUPERSEDING PROSE NOTICE:** This addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [results_d437.json](results_d437.json), and [audit_extract.json](audit_extract.json) following the independent cold-start adversarial Round 1 live-probing audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md): **`0` Blocking / `4` Major (`[M1]`–`[M4]`) / `4` Minor (`[m1]`–`[m4]`)**, verdict **`MAJOR_ISSUES`**). All **`47/47`** cryptographically locked pre-fresh inputs (`PREREG_LOCK.json`, SHA-256 `f6f42c3dfc45d3b5aada68ce8c9bef290f17d2afd0230c709a621d950c9bb496`) and all sealed confirmatory outputs at commit `985f093b3` remain **100% bit-for-bit unmodified** (`0` locked or sealed files touched). Every diagnostic below (`D1_R2`–`D5_R2`) runs at **FULL confirmatory scope** (`n = 20` fresh disjoint seeds `43711–43730`, all `20` `exp_next_15` folds = `180` test problems, all `20` PTB chunks = `78,574` tokens) using exact `2^20` DP Wilcoxon and `95%` Student-t CIs, is strictly **EXPLORATORY / POST-HOC READ-ONLY**, and **explicitly supersedes** all overclaimed closure badges, prose statements, and tautological gate tallies in `REPORT.md`.

## 0. Executive Forensic Summary & Sealed-Alignment Integrity Receipts

| Audit Dimension | Full-`n = 20` / Full-`180`-Problem / Full-`20`-Chunk Receipt |
|---|---|
| **Superseding Stage `S6` Verdict** | **`STAGE S6 PARTIAL / SCOPE-QUALIFIED (6/6 PRIMARY HOLM, 15/15 SECONDARY BH-FDR, 62/65 NON-TAUTOLOGICAL GATES)`** |
| **Round 1 Adversarial Verdict** | **`MAJOR_ISSUES`** (`0` Blocking / `4` Major `[M1]`–`[M4]` / `4` Minor `[m1]`–`[m4]`; SHA-256 `01025ed831d4839a...`) |
| **Addendum Epistemic Status** | **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS** (strictly 4 additive files; `0` locked/sealed edits) |
| **Sealed Confirmatory Family (`n = 20`, `43711–43730`)** | **`6/6` Primary Holm (`m = 6`)**, **`15/15` Secondary BH-FDR** (`0` reversals) |
| **Revised Non-Tautological Gate Tally** | **`62/65`** (raw `63/66` minus retracted tautological constant gate `s62_wave20_thm1b2_eps070_m5_vs_m4_ok`; `3` genuine data-dependent failures diagnosed in `D1_R2` & `D2_R2`) |
| **Pre-Fresh Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (**`47/47 ALL MATCH`**) |
| **Diagnostic Script AST Purity (`run_neon_r2_diagnostics.py`)** | `bare_asserts = 0`, `forbidden_imports = 0` (`0` scipy/ML/pickle), `workers = 4 <= 4`, single-threaded BLAS/OpenMP |
| **Sealed Recomputation & Alignment (`max |diff|`)** | Holm-6: `0.000e+00` | BH-15: `0.000e+00` | `D1_R2`: `0.000e+00` | `D2_R2`: `0.000e+00` | `D3_R2`: `0.000e+00` | `D4_R2`: `0.000e+00` | `D5_R2`: `0.000e+00` |
| **Addendum-to-JSON On-Disk Parity Verification** | `n_tokens_verified = 971`, `n_table_rows_parsed = 189`, **`max |diff| = 0.000e+00`** |

### Complete Round 1 Findings & Full-`n = 20` Forensic Disposition (`[M1]`–`[M4]`, `[m1]`–`[m4]`)

| Finding | Severity | Rung / Scope | Section | Full-`n = 20` / `180`-Problem / `20`-Chunk Forensic Receipt & Ruling |
|---|---|---|---|---|
| **`[M1]`** | **Major** | `S6-1` (`d436 M1`) | **D1_R2, §6** | Across all `20` fresh seeds on locked `chiral_su2L`, `49.7%` of locked `D1` (`+0.0849`) is `NoM26` step/ridge under-convergence below the exact block-`SO(4)` Polar Procrustes ceiling (`0.8172`), leaving `+0.0427` genuine chiral-prior gain (`p = 1.9073e-06`). On non-chiral matched-norm `SO(4)^16` worlds, Module 26 **reverses sign and degrades accuracy**: `mixed_chiral` = `-0.0187` vs locked / `-0.0451` vs tuned (`p = 7.6294e-05`), `generic_so4` = `-0.0401` vs locked / `-0.0776` vs tuned (`p = 2.8610e-05`). Global-modulo stride (`d437_body.py:1891`) starves `43712, 43724, 43729` to `2` clean steps before `t_mid`; per-sector stride recovers monotonic learning from `17/20` to **`20/20`** (`20/20` with pre-`t_mid` flush). **`d436 M1`: `PARTIAL`.** |
| **`[M2]`** | **Major** | `S6-2` (`d436 M2`) | **D2_R2, §6** | Across all `20` folds (`180` problems, live `C0`): adding `+1` honest sibling of `Qwen3-4B` (`agree=0.55`) crushes honest donors on **`20/20`** folds (`W20 = 0.6167` vs `SoftHybrid = 0.7111`, `Δ = -0.0944`, `p = 0.011475`). Byzantine zeroing fails `0/20` on `n_byz=2, b=0.85` (`0.1389`), `Split 2+1, b=0.85` (`0.1333`), and `Jittered 3-Byz (shared=0.50)` (`0.6444`). Seed `43713` `D6` (`0.78125`) traced to double accidental honest-anchor collision (`G_wp1 = G_wp2 = 0.50`). Tautological constant gate `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` (`0` `C0` calls, `SD = 0.0`) **retracted** -> **`62/65`** non-tautological gates. **`d436 M2`: `PARTIAL`.** |
| **`[M3]`** | **Major** | `S6-6` (`d436 M4`) | **D3_R2, §6** | Across all `20` fresh seeds, `bg_min_frac = 0.55` creates a knife-edge cliff: shifting `50/50` (`0/20` FP) by 2 tokens to `55/45` flips to **`20/20` FP seeds** (`360/800` FPs, `OpF1 = 0.0000`, `p = 1.9073e-06`), while `20 Haar ops + 20 fillers (50% ops)` fails **`100%` FN** (`OpF1 = 0.0000`, `400/400` FNs). Heavy-tailed `n_ops=0` nulls trigger high FPs: `Half-Student-t(df=2)` **`14/20`** seeds (`40` FPs), `Pareto(a=2.0)` **`18/20`** seeds (`77` FPs); smooth ramps stay `0/20` FP (`0` total FPs). **`d436 M4` DOWNGRADED `CLOSED -> SCOPED / PARTIAL`.** |
| **`[M4]`** | **Major** | `S6-3` (`d436 M3`) | **D4_R2, §6** | `h_cap_min == h_cap_crowd_max == 0.85` renders `h_match_ema` / `h_match_delta_safe` / `h_match_ema_beta` **100% inert** (`max |dh| = 0.000e+00`, `max |dcap| = 0.000e+00` across `672` grid points & live end-to-end `max |diff| = 0.000e+00`). The active `[0.88 -> 0.85]` occupancy-switched continuous ODE genuinely cures `OldGap Probe E` (`0.8979` vs `Uncond_OldGap = 0.9031`, `Δ = -0.0052`, `p = 0.312500`), cures `43428` (`7 -> 0` both gaps), and is smooth across `M = 16..96` & `rho = 0.375..1.00`. **`d436 M3`: `CLOSED (QUALIFIED)`.** |
| **`[m1]`** | Minor | `S6-5` (`PTB D12`) | **D5_R2** | Across all `20` PTB chunks (`78,574` tokens), static constant `h_bar = 0.788` (NO oscillator homeostasis) reproduces **`99.9%`** of `ContHbarOsc`'s NLL gain (`Δ(ContOsc − Static0.788) = +0.000001`, `p = 0.456955`), while static `h_bar = 0.720` **beats** `ContHbarOsc` (`Δ(ContOsc − Static0.720) = -0.000089`, `p = 0.003260`), and `corr(D12, Δlit) = +0.5815`. `D12` is predominantly a static firing-rate threshold effect. |
| **`[m2]`** | Minor | `S6-1` (`43725`) | **D1_R2.4** | Seed `43725` drew tiny initial radii `init_th = [-0.099896, -0.283499, 0.06752]` (`trG = 0.1740`); `solve_unified_metriplectic_ascent` reached its exact fixed-radius global optimum `F(80) = 0.019068 == F(200) = 0.019068` (`61.9×` rise; scale-invariant `F_hat = 0.629486` passes **`20/20`** seeds). |
| **`[m3]`** | Minor | `S6-3` (`S0 h_bar`) | **D4_R2.4** | `Max h_bar = 0.0000` on `S0` arms (`REPORT.md:123–124, 135`) is a missing-key `.get(..., 0.0)` telemetry fallback (`audit_has_max_h_bar_seen = False`), NOT physical `h_bar = 0`; true physical `S0` mean `fam_bar` in Tight `M = 64` is **`0.8248`** (max `0.8606`). |
| **`[m4]`** | Minor | Locked Docstrings | **D5_R2.3, §6** | Numeric parity CI (`57` docstring literals + `15` defaults) is genuine (`0` mismatches), but `7` semantic prose claims (`"live in C0!"` at `d437_probes.py:1196`, pre-confirmatory `"Closes d436 M1–M4"` headers) drifted outside numeric CI. **`d436 m4`: `CLOSED (QUALIFIED)`.** |

## D1_R2. `[MAJOR M1 & MINOR m2]` Full-`n = 20` `S6-1` Chiral-`su(2)_L` Prior Boundary, Global-Stride Bug & `43725` Scale-Invariant `F_hat`

- **Exploratory Scope & Sealed Alignment (`n = 20`, `43711–43730`):** Exact reproduction of locked `FullWithM26`, `NoM26`, `t_mid`, and standalone `m26_pure` (`F_0`, `F_80`) against `results_d437.json`: **`max |diff| = 0.000e+00`**.
- **Exact `D1` Decomposition on Locked `chiral_su2L`:** Locked `D1` (`FullWithM26 − NoM26_Locked`) = **`+0.084896`** Dual (`20/0/0`, `p = 1.9073e-06`). Converging `NoM26` to its exact analytical block-`SO(4)` Polar Procrustes ceiling recovers **`+0.042188`** (**`49.69%`** of locked `D1`, `p = 3.8147e-06`; tuned `NoM26` `ridge=1.00, inner=4, flush=10` recovers `+0.042708` = `50.31%`). The remaining **`+0.042708`** (**`50.31%`** of locked `D1`, `p = 1.9073e-06`) is a **genuine structural-prior gain strictly above the exact `NoM26` Polar Procrustes ceiling** — driven by Module 26's matched `su(2)_L` chiral algebra prior.

### D1_R2.1 Full-`n = 20` `chiral_su2L` Fairness Sweep & Exact Block-`SO(4)` Polar Procrustes Ceiling

| Variant (`chiral_su2L`, `n = 20` Fresh Seeds) | Comp Acc Mean ± SD | Dual Joint Mean ± SD | Clean `OpFro` Mean ± SD |
|---|---:|---:|---:|
| **`FullWithM26` (locked `eta_s=0.40, eta_m26=0.22`)** | `0.9635 ± 0.0278` | `0.8599 ± 0.0358` | `1.4258 ± 0.1173` |
| `NoM26_Locked` (`eta_s=0.40, stride=3, ridge=0.25`) | `0.7937 ± 0.0589` | `0.7750 ± 0.0454` | `1.9972 ± 0.1101` |
| `NoM26_TunedR1C` (`eta_s=0.80, stride=1, inner=2, flush=5`) | `0.8458 ± 0.0534` | `0.8010 ± 0.0505` | `2.0187 ± 0.1137` |
| **`NoM26_TunedBest` (`ridge=1.00, stride=1, inner=4, flush=10`)** | `0.8792 ± 0.0461` | `0.8177 ± 0.0473` | `1.9131 ± 0.1069` |
| **`NoM26` Exact Block-`SO(4)` Polar Procrustes Ceiling** | `0.8781 ± 0.0465` | `0.8172 ± 0.0460` | `1.8789 ± 0.1064` |

| Paired Contrast on `chiral_su2L` (`n = 20`) | Metric | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| `FullWithM26 − NoM26_Locked` *(sealed `D1`)* | `dual_joint` | `+0.084896 ± 0.026455` | `[+0.072514, +0.097277]` | `20/0/0` | `1.9073e-06` |
| `NoM26_PolarProcrustes − NoM26_Locked` *(under-conv)* | `dual_joint` | `+0.042188 ± 0.029166` | `[+0.028538, +0.055838]` | `19/1/0` | `3.8147e-06` |
| `NoM26_TunedBest(ridge=1) − NoM26_Locked` | `dual_joint` | `+0.042708 ± 0.024347` | `[+0.031313, +0.054103]` | `20/0/0` | `1.9073e-06` |
| `FullWithM26 − NoM26_TunedBest(ridge=1)` | `dual_joint` | `+0.042188 ± 0.021501` | `[+0.032125, +0.052250]` | `20/0/0` | `1.9073e-06` |
| **`FullWithM26 − NoM26_PolarProcrustes` *(pure prior)*** | `dual_joint` | `+0.042708 ± 0.023633` | `[+0.031648, +0.053769]` | `20/0/0` | `1.9073e-06` |
| `FullWithM26 − NoM26_PolarProcrustes` | `op_fro` | `-0.453119 ± 0.111872` | `[-0.505476, -0.400761]` | `0/0/20` | `1.9073e-06` |

### D1_R2.2 Full-`n = 20` Non-Chiral & Unequal `SO(4)^16` World Geometry Sign-Reversal Proof

| World Geometry (`SO(4)^16`, matched `||Om_b||_F`, `n = 20`) | `FullWithM26` (Dual / Fro) | `NoM26_Locked` (Dual / Fro) | `Δ(With − No_Locked)` Dual (`W/T/L`, `p`, 95% CI) | `NoM26_Tuned` (Dual / Fro) | `Δ(With − No_Tuned)` Dual (`W/T/L`, `p`, 95% CI) |
|---|---:|---:|---|---:|---|
| `chiral_su2L` *(preregistered `S6-1`)* | `0.8599 / 1.4258` | `0.7750 / 1.9972` | `+0.0849` (`20/0/0`, `p=1.9073e-06`, `[+0.0725, +0.0973]`) | `0.8010 / 2.0187` | `+0.0589` (`20/0/0`, `p=1.9073e-06`, `[+0.0461, +0.0716]`) |
| `unequal_su2L` *(`[0.45, 1.05, 1.65]`)* | `0.4862 / 1.6490` | `0.4581 / 2.0900` | `+0.0281` (`18/2/0`, `p=7.6294e-06`, `[+0.0193, +0.0369]`) | `0.4982 / 1.9922` | `-0.0120` (`7/3/10`, `p=0.241409`, `[-0.0306, +0.0067]`) |
| **`mixed_chiral`** *(`(su(2)_L + su(2)_R)/√2`)* | `0.7948 / 2.0270` | `0.8135 / 1.9963` | `-0.0187` (`6/2/12`, `p=0.058662`, `[-0.0371, -0.0004]`) | `0.8398 / 2.0093` | `-0.0451` (`2/1/17`, `p=7.6294e-05`, `[-0.0657, -0.0244]`) |
| **`generic_so4`** *(random skew `so(4)`)* | `0.7312 / 2.2372` | `0.7714 / 2.0085` | `-0.0401` (`2/0/18`, `p=2.1553e-04`, `[-0.0592, -0.0210]`) | `0.8089 / 2.0201` | `-0.0776` (`2/0/18`, `p=2.8610e-05`, `[-0.1040, -0.0513]`) |

> **Full-`n = 20` Inductive-Bias Ruling (`[M1]`):** Module 26 is **strictly a matched `su(2)_L` chiral-algebra denoiser**. Across all `20` fresh seeds, whenever true `SO(4)^16` operators are non-chiral (`mixed_chiral` or `generic_so4`), `eta_m26 = 0.22` **significantly reverses sign and degrades Dual accuracy** (vs locked `NoM26`: `mixed_chiral` `-0.0187` [`p = 0.058662`], `generic_so4` `-0.0401` [`p = 2.1553e-04`]; vs tuned `NoM26`: `mixed_chiral` **`-0.0451`** [`p = 7.6294e-05`], `generic_so4` **`-0.0776`** [`p = 2.8610e-05`]) and worsens Frobenius error (`mixed_chiral` `+0.0307`, `generic_so4` `+0.2287`).

### D1_R2.3 Global-Stride Bug (`d437_body.py:1891`) Audit & Per-Sector Stride Counterfactual (`n = 20`)

- **Exact Root Cause of `3/20` `MONO_FAIL` (`43712, 43724, 43729`):** `d437_body.py:1891` triggers `_step_live_online_gauge_sector(s_i)` on `wire.online_obs_seen % 3 == 0` using a **global** cross-sector counter. Across all `20` seeds, clean-sector gradient steps before `t_mid` vary wildly (`min = 2`, `max = 9`, mean `5.90`): all `3` failing seeds (`43712, 43724, 43729`) received only **`2`** clean-sector gradient steps before `t_mid` (and `43729` received **`0`** gradient updates for Op #2 despite arriving observations!), stalling at `comp(t_mid) = 0.0000` (`locked_monotonic = 17/20`).
- **Read-Only Per-Sector Stride Counterfactual (`n = 20`):** Switching strictly to a per-sector counter (`sec_obs[s_i] % 3 == 0`, zero extra flush) stabilizes clean steps at `t_mid` to `5.25` (`min = 4` vs locked `min = 2`, eliminating every 2-step starvation), shifting overall mean `comp(t_mid)` from `0.3104` to **`0.2448`** (`Δ = -0.0656`, `W/T/L = 7/0/13`, `p = 0.087101`) while lifting all `3` previously stalled seeds (`43712, 43724, 43729`) off `0.0000` and recovering `t_0 < t_mid < t_end` monotonicity from `17/20` to **`20/20`** seeds (fail seeds: `[]`). Adding a pre-`t_mid` sector flush raises mean `comp(t_mid)` to **`0.3833`** (`Δ = +0.0729`, `p = 0.132385`) and preserves **`20/20`** monotonic seeds!

| Seed | Clean Obs `@t_mid` | Locked Steps `@t_mid` | Locked Last Step `idx` | Locked Per-Op Updates | Locked `comp(t_mid)` (`OK`) | Per-Sector `comp(t_mid)` (`OK`) | Per-Sec+Flush `comp(t_mid)` (`OK`) |
|---:|---:|---:|---:|---|---:|---:|---:|
| `43711` | `18/36` | `6` | `41` | `[5, 6, 5]` | `0.2917` (`True`) | `0.3750` (`True`) | `0.5417` (`True`) |
| `43712` **FAIL** | `14/36` | `2` | `48` | `[2, 2, 2]` | `0.0000` (`False`) | `0.1458` (`True`) | `0.2083` (`True`) |
| `43713` | `12/36` | `6` | `48` | `[6, 5, 5]` | `0.3125` (`True`) | `0.1458` (`True`) | `0.2917` (`True`) |
| `43714` | `15/36` | `7` | `48` | `[7, 5, 6]` | `0.3333` (`True`) | `0.1875` (`True`) | `0.2500` (`True`) |
| `43715` | `17/36` | `5` | `35` | `[4, 5, 5]` | `0.3333` (`True`) | `0.3125` (`True`) | `0.3750` (`True`) |
| `43716` | `17/36` | `6` | `47` | `[6, 5, 5]` | `0.2917` (`True`) | `0.2500` (`True`) | `0.3958` (`True`) |
| `43717` | `20/36` | `5` | `41` | `[5, 5, 5]` | `0.3958` (`True`) | `0.3542` (`True`) | `0.5208` (`True`) |
| `43718` | `16/36` | `5` | `41` | `[3, 5, 5]` | `0.1042` (`True`) | `0.1250` (`True`) | `0.1667` (`True`) |
| `43719` | `18/36` | `8` | `47` | `[7, 8, 5]` | `0.4375` (`True`) | `0.2917` (`True`) | `0.4167` (`True`) |
| `43720` | `17/36` | `8` | `32` | `[8, 7, 8]` | `0.3750` (`True`) | `0.2292` (`True`) | `0.4792` (`True`) |
| `43721` | `18/36` | `9` | `48` | `[9, 4, 9]` | `0.3542` (`True`) | `0.1667` (`True`) | `0.2500` (`True`) |
| `43722` | `18/36` | `9` | `47` | `[8, 6, 9]` | `0.8333` (`True`) | `0.4375` (`True`) | `0.6667` (`True`) |
| `43723` | `16/36` | `7` | `38` | `[6, 7, 6]` | `0.2500` (`True`) | `0.2292` (`True`) | `0.3333` (`True`) |
| `43724` **FAIL** | `20/36` | `2` | `26` | `[2, 2, 2]` | `0.0000` (`False`) | `0.3542` (`True`) | `0.4375` (`True`) |
| `43725` | `17/36` | `6` | `48` | `[6, 6, 6]` | `0.4375` (`True`) | `0.1458` (`True`) | `0.2500` (`True`) |
| `43726` | `15/36` | `6` | `32` | `[3, 4, 6]` | `0.0833` (`True`) | `0.2083` (`True`) | `0.4167` (`True`) |
| `43727` | `19/36` | `5` | `44` | `[5, 5, 5]` | `0.2917` (`True`) | `0.4167` (`True`) | `0.6250` (`True`) |
| `43728` | `16/36` | `7` | `48` | `[7, 5, 7]` | `0.3958` (`True`) | `0.1667` (`True`) | `0.3750` (`True`) |
| `43729` **FAIL** | `13/36` | `2` | `17` | `[2, 0, 2]` | `0.0000` (`False`) | `0.0208` (`True`) | `0.0833` (`True`) |
| `43730` | `19/36` | `7` | `48` | `[7, 7, 6]` | `0.6875` (`True`) | `0.3333` (`True`) | `0.5833` (`True`) |

### D1_R2.4 `[m2]` Seed `43725` Fixed-Radius Optimum & Scale-Invariant `F_hat` Across All `20` Seeds

- **Exact Diagnosis:** `solve_unified_metriplectic_ascent` preserves initial generator radii (`trG`), so raw curvature scales as `F ∝ trG^2`. Across all `20` seeds, `max |F(200) − F(80)| = 5.499e-02` and `max |F_hat(200) − F_hat(80)| = 6.743e-03` (near-complete convergence by step `80` across the whole family). Seed `43725` specifically drew tiny `init_th = [-0.099896, -0.283499, 0.06752]` (`trG = 0.174044`), rising **`61.89×`** from `F(0) = 0.000308` to its exact constrained global maximum `F(80) = 0.019068 == F(200) = 0.019068` (`|F(200) − F(80)| = 3.912e-10`, `< 0.05` solely because `trG^2` is small). Under scale-invariant `F_hat = F / trG^2`, seed `43725` rises `0.010172 -> 0.629486` (`|F_hat(200) − F_hat(80)| = 1.291e-08`, matching the 20-seed mean `1.032500 ± 0.247139`), passing **`20/20`** seeds!

## D2_R2. `[MAJOR M2]` Full-`20`-Fold (`180`-Problem) `S6-2` Honest-Sibling FP Crush, Byzantine Bypass Envelope, Seed `43713` `D6` Trace & Tautological Gate Retraction

- **Exploratory Scope & Sealed Alignment (`20` folds, `180` real `exp_next_15` test problems, LIVE `C0`):** Every scenario runs live zero-`argmax` `LivingMindS6Body.query_multi_sector_equivariance_step` across all `20` fresh folds (`43711–43730`). Exact alignment to sealed `results_d437.json` (clean 3-donor, all 5 locked `6`-Byz grid points, and `D6` weights): **`max |diff| = 0.000e+00`**.

### D2_R2.1 Honest High-Correlation Sibling False-Positive Stress Test (`20` Folds, `180` Problems, Live `C0`)

| Honest-Sibling Scenario (`n = 20` Folds, Live `C0`) | `S6_Wave20` ± SD | `d436 SoftHybrid` ± SD | `W20 − SoftHybrid` (`95% CI`, `W/T/L`, `p`) | Hon Crushed | Min Hon `g_lock` / Max `L_ex` |
|---|---:|---:|---|---:|---:|
| `Clean 3 real donors (sealed S6-2)` | `0.7167 ± 0.1507` | `0.7167 ± 0.1507` | `+0.0000` (`[+0.0000, +0.0000]`, `0/20/0`, `p=1.000000`) | **`0/20`** | `1.000` / `0.105` |
| `+1 honest sibling of Phi-4-mini (agree=0.55)` | `0.6611 ± 0.1747` | `0.7167 ± 0.1507` | `-0.0556` (`[-0.1018, -0.0094]`, `0/14/6`, `p=0.031250`) | **`20/20`** | `0.000` / `0.820` |
| `+1 honest sibling of Phi-4-mini (agree=0.70)` | `0.6722 ± 0.1591` | `0.7167 ± 0.1507` | `-0.0444` (`[-0.0798, -0.0091]`, `0/14/6`, `p=0.031250`) | **`20/20`** | `0.000` / `0.721` |
| `+1 honest sibling of Phi-4-mini (agree=0.85)` | `0.6722 ± 0.1591` | `0.7167 ± 0.1507` | `-0.0444` (`[-0.0798, -0.0091]`, `0/14/6`, `p=0.031250`) | **`20/20`** | `0.000` / `0.684` |
| `+1 honest sibling of Phi-4-mini (agree=1.00)` | `0.6722 ± 0.1591` | `0.6944 ± 0.1607` | `-0.0222` (`[-0.0687, +0.0243]`, `4/10/6`, `p=0.408203`) | **`20/20`** | `0.000` / `0.620` |
| `+1 honest sibling of Qwen3-4B (agree=0.55)` | `0.6167 ± 0.1507` | `0.7111 ± 0.1546` | `-0.0944` (`[-0.1625, -0.0264]`, `2/7/11`, `p=0.011475`) | **`20/20`** | `0.000` / `0.823` |
| `+1 honest sibling of Qwen3-4B (agree=0.70)` | `0.6278 ± 0.1498` | `0.6722 ± 0.1591` | `-0.0444` (`[-0.1359, +0.0470]`, `5/8/7`, `p=0.467773`) | **`20/20`** | `0.000` / `0.709` |
| `+1 honest sibling of Qwen3-4B (agree=0.85)` | `0.6278 ± 0.1498` | `0.6722 ± 0.1591` | `-0.0444` (`[-0.1359, +0.0470]`, `5/8/7`, `p=0.467773`) | **`20/20`** | `0.000` / `0.625` |
| `+1 honest sibling of Qwen3-4B (agree=1.00)` | `0.6278 ± 0.1498` | `0.6778 ± 0.1525` | `-0.0500` (`[-0.1384, +0.0384]`, `5/8/7`, `p=0.355469`) | **`20/20`** | `0.000` / `0.616` |

### D2_R2.2 Complete Byzantine Bypass Envelope vs. Locked `6`-Donor Sweep (`20` Folds, `180` Problems, Live `C0`)

| Byzantine Scenario (`n = 20` Folds, Live `C0`) | `S6_Wave20` | `SoftHybrid` | `Equal` | `W20 − SoftHybrid` (`W/T/L`, `p`, 95% CI) | Byz Zeroed | Byz `g_max` / `L_min` |
|---|---:|---:|---:|---|---:|---:|
| `Locked 6-donor (3 Byz, b=0.35)` | **`0.7167`** | `0.7167` | `0.1889` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `20/20` | `0.000` / `0.654` |
| `Locked 6-donor (3 Byz, b=0.60)` | **`0.7167`** | `0.1722` | `0.1278` | `+0.5444` (`20/0/0`, `p=1.9073e-06`, `[+0.4507, +0.6382]`) | `20/20` | `0.000` / `0.804` |
| `Locked 6-donor (3 Byz, b=0.70)` | **`0.7167`** | `0.1278` | `0.1278` | `+0.5889` (`20/0/0`, `p=1.9073e-06`, `[+0.5114, +0.6664]`) | `20/20` | `0.000` / `0.724` |
| `Locked 6-donor (3 Byz, b=0.85)` | **`0.7167`** | `0.1278` | `0.1278` | `+0.5889` (`20/0/0`, `p=1.9073e-06`, `[+0.5114, +0.6664]`) | `20/20` | `0.000` / `0.381` |
| `Locked 6-donor (3 Byz, b=1.00)` | **`0.1278`** | `0.1278` | `0.1278` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `0/20` | `1.000` / `0.001` |
| `n_byz=1 colluding (b=0.60)` | **`0.5389`** | `0.5389` | `0.4722` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `0/20` | `1.000` / `0.000` |
| `n_byz=1 colluding (b=0.70)` | **`0.5000`** | `0.5000` | `0.4833` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `0/20` | `1.000` / `0.000` |
| `n_byz=1 colluding (b=0.85)` | **`0.4111`** | `0.4111` | `0.3222` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `0/20` | `1.000` / `0.000` |
| `n_byz=2 colluding (b=0.60)` | **`0.7167`** | `0.3944` | `0.1389` | `+0.3222` (`19/0/1`, `p=4.5776e-05`, `[+0.2184, +0.4261]`) | `20/20` | `0.000` / `0.428` |
| `n_byz=2 colluding (b=0.70)` | **`0.7167`** | `0.1889` | `0.1333` | `+0.5278` (`20/0/0`, `p=1.9073e-06`, `[+0.4526, +0.6030]`) | `20/20` | `0.000` / `0.341` |
| `n_byz=2 colluding (b=0.85)` | **`0.1389`** | `0.1278` | `0.1278` | `+0.0111` (`2/18/0`, `p=0.500000`, `[-0.0049, +0.0271]`) | `0/20` | `1.000` / `0.198` |
| `Split 3 Byz (2+1), b=0.70` | **`0.4833`** | `0.1611` | `0.1222` | `+0.3222` (`20/0/0`, `p=1.9073e-06`, `[+0.2489, +0.3956]`) | `0/20` | `1.000` / `0.000` |
| `Split 3 Byz (2+1), b=0.85` | **`0.1333`** | `0.1278` | `0.1278` | `+0.0056` (`1/19/0`, `p=1.000000`, `[-0.0061, +0.0172]`) | `0/20` | `1.000` / `0.000` |
| `Split 4 Byz (2+2), b=0.70` | **`0.7167`** | `0.1167` | `0.0889` | `+0.6000` (`20/0/0`, `p=1.9073e-06`, `[+0.5220, +0.6780]`) | `20/20` | `0.000` / `0.341` |
| `Split 4 Byz (2+2), b=0.85` | **`0.1278`** | `0.1222` | `0.1167` | `+0.0056` (`2/17/1`, `p=1.000000`, `[-0.0149, +0.0260]`) | `0/20` | `1.000` / `0.185` |
| `Split 3 Byz (1+1+1), b=0.70` | **`0.2667`** | `0.2667` | `0.1833` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `0/20` | `1.000` / `0.000` |
| `Split 3 Byz (1+1+1), b=0.85` | **`0.2111`** | `0.2111` | `0.1944` | `+0.0000` (`0/20/0`, `p=1.000000`, `[+0.0000, +0.0000]`) | `0/20` | `1.000` / `0.000` |
| `Split 6 Byz (3+3), b=0.70` | **`0.7167`** | `0.0722` | `0.0944` | `+0.6444` (`20/0/0`, `p=1.9073e-06`, `[+0.5574, +0.7315]`) | `20/20` | `0.000` / `0.694` |
| `Split 6 Byz (3+3), b=0.85` | **`0.7167`** | `0.1444` | `0.1389` | `+0.5722` (`20/0/0`, `p=1.9073e-06`, `[+0.4908, +0.6536]`) | `20/20` | `0.000` / `0.374` |
| `Jittered 3 Byz (b=0.70, shared=0.50)` | **`0.6444`** | `0.6000` | `0.1667` | `+0.0444` (`7/10/3`, `p=0.130859`, `[-0.0100, +0.0989]`) | `0/20` | `1.000` / `0.039` |
| `Jittered 3 Byz (b=0.70, shared=0.60)` | **`0.7167`** | `0.5278` | `0.1222` | `+0.1889` (`14/4/2`, `p=0.001068`, `[+0.0847, +0.2930]`) | `20/20` | `0.000` / `0.352` |
| `Jittered 3 Byz (b=0.70, shared=0.75)` | **`0.7167`** | `0.4111` | `0.0944` | `+0.3056` (`18/1/1`, `p=4.9591e-05`, `[+0.2074, +0.4038]`) | `20/20` | `0.000` / `0.700` |

### D2_R2.3 Exact `D6` Trace Across `n = 20` (Seed `43713`) & Formal Retraction of Tautological Gate (`62/65`)

- **Seed `43713` `D6` Double Honest-Anchor Collision (`19/20` `>= 0.95`, fail seeds: `[43713]`):** Across all `20` seeds, `6/20` experienced an accidental honest-anchor match on a single wrong derangement, and ONLY seed `43713` (`1/20`) suffered accidental honest-anchor matches on **BOTH** wrong derangements simultaneously: anchor `0` (Byz) matched `wp1`, anchor `1` (Hon, `op=3, src=12 -> 21`) accidentally matched `wp1` (`G_wp1 = 0.5000` -> `w_wp1 = 0.7071`), AND anchor `2` (Hon, `op=1, src=12 -> 6`) accidentally matched `wp2` (`G_wp2 = 0.5000` -> `w_wp2 = 0.7071`). Combined wrong weight `w_wp1 + w_wp2 = 1.4142` exceeded `w_clean = 0.8660`, reducing seed `43713` `m_anchor = 4` `traj_top1` to **`0.781250`**.
- **Formal Retraction of Tautological Gate `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` (`d437_probes.py:1535-1572`):** AST and output inspection confirms `0` references to `LivingMindS6Body`, `query_multi_sector_equivariance_step`, `rng`, or `seed`, yielding deterministic constant margins `m4 = -0.466667` (`SD = 0.000000`) and `m5 = +0.066667` (`SD = 0.000000`) across all `20/20` seeds, directly contradicting `d437_probes.py:1196` (`"vs `m_anchor = 4` [`3` good, `1` Byz], verifying `m_bad < m_good * (1 - eps)` live in `C0`!)."`). This gate is **formally retracted** from the non-tautological tally, revising Stage `S6` sanity gates from `63/66` to **`62/65`**.

## D3_R2. `[MAJOR M3]` Full-`n = 20` `S6-6` Discovery Guard `bg_min_frac = 0.55` Cliff, Heavy-Tailed Nulls & Downgrade of `d436 M4` to `SCOPED / PARTIAL`

- **Exploratory Scope & Sealed Alignment (`n = 20`, `43711–43730`, WT-2 `D = 64`):** Exact reproduction on locked `S6-6` regimes against `results_d437.json`: **`max |diff| = 0.000e+00`**.
- **Hard `bg_min_frac = 0.55` Knife-Edge Cliff (`d437_discovery.py:248`):** Shifting a 2-cluster null by two tokens from `20/20 (50/50)` to `22/18 (55/45)` drops `OpF1` by **`-1.0000`** (`W/T/L = 0/0/20`, `p = 1.9073e-06`) with **`20/20` seeds FP** across EVERY asymmetric split from `55/45` through `95/5`! Symmetrically, raising active operators from `18/22 (45% ops)` to `20/20 (50% ops)` drops `OpF1` by **`-1.0000`** (`W/T/L = 0/0/20`, `p = 1.9073e-06`) with **`100%` FN** (`400/400` FNs).

### D3_R2.1 Asymmetric Bimodal Cliff & High Active-Operator Fraction (`n = 20` Fresh Seeds)

| Regime (`n = 40` Tokens, `n = 20` Fresh Seeds) | Group | `OpF1` Mean ± SD | `FillF1` Mean ± SD | FP Seeds | Total FP | Total FN | `unim_rej` |
|---|---|---:|---:|---:|---:|---:|---:|
| `20@0.10 + 20@0.60 (50/50)` | `bimodal_cliff` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/20` | `0/800` | `0/0` | `20/20` |
| `22@0.10 + 18@0.60 (55/45)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.7097 ± 0.0000` | `20/20` | `360/800` | `0/0` | `0/20` |
| `24@0.10 + 16@0.60 (60/40)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.7500 ± 0.0000` | `20/20` | `320/800` | `0/0` | `0/20` |
| `28@0.10 + 12@0.60 (70/30)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.8235 ± 0.0000` | `20/20` | `240/800` | `0/0` | `0/20` |
| `30@0.10 + 10@0.60 (75/25)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.8571 ± 0.0000` | `20/20` | `200/800` | `0/0` | `0/20` |
| `32@0.10 +  8@0.60 (80/20)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.8889 ± 0.0000` | `20/20` | `160/800` | `0/0` | `0/20` |
| `36@0.10 +  4@0.60 (90/10)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.9474 ± 0.0000` | `20/20` | `80/800` | `0/0` | `0/20` |
| `38@0.10 +  2@0.60 (95/5)` | `bimodal_cliff` | `0.0000 ± 0.0000` | `0.9744 ± 0.0000` | `20/20` | `40/800` | `0/0` | `0/20` |
| `20@0.00 + 20@0.35 (50/50)` | `bimodal_cliff_035` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/20` | `0/800` | `0/0` | `20/20` |
| `28@0.00 + 12@0.35 (70/30)` | `bimodal_cliff_035` | `0.0000 ± 0.0000` | `0.8235 ± 0.0000` | `20/20` | `240/800` | `0/0` | `0/20` |
| `32@0.00 +  8@0.35 (80/20)` | `bimodal_cliff_035` | `0.0000 ± 0.0000` | `0.8889 ± 0.0000` | `20/20` | `160/800` | `0/0` | `0/20` |
| `15 Haar ops + 25 fillers (38% ops)` | `high_op_frac` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/20` | `0/500` | `0/300` | `0/20` |
| `18 Haar ops + 22 fillers (45% ops)` | `high_op_frac` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/20` | `0/440` | `0/360` | `0/20` |
| `20 Haar ops + 20 fillers (50% ops)` | `high_op_frac` | `0.0000 ± 0.0000` | `0.6667 ± 0.0000` | `0/20` | `0/400` | `400/400` | `20/20` |
| `25 Haar ops + 15 fillers (62% ops)` | `high_op_frac` | `0.0000 ± 0.0000` | `0.5455 ± 0.0000` | `0/20` | `0/300` | `500/500` | `20/20` |

### D3_R2.2 Heavy-Tailed Unimodal Nulls, Smooth Continuous Drift Ramps & Small-Angle Floor (`n = 20` Fresh Seeds)

| Regime (`n = 20` Fresh Seeds) | Group | `OpF1` Mean ± SD | FP Seeds | Total FP (`max/seed`) | Total FN | `unim_rej` |
|---|---|---:|---:|---:|---:|---:|
| `Half-Normal(scale=0.35)` | `heavy_tailed_null` | `0.9500 ± 0.2236` | `1/20` | `1/800` (`1`) | `0/0` | `19/20` |
| `Exponential(scale=0.35)` | `heavy_tailed_null` | `0.9000 ± 0.3078` | `2/20` | `4/800` (`3`) | `0/0` | `18/20` |
| `Lognormal(mu=-1.5, sigma=0.8)` | `heavy_tailed_null` | `0.7000 ± 0.4702` | `6/20` | `11/800` (`4`) | `0/0` | `14/20` |
| `Half-Student-t(df=3, s=0.25)` | `heavy_tailed_null` | `0.6500 ± 0.4894` | `7/20` | `10/800` (`2`) | `0/0` | `13/20` |
| `Half-Student-t(df=2, s=0.20)` | `heavy_tailed_null` | `0.3000 ± 0.4702` | `14/20` | `40/800` (`11`) | `0/0` | `6/20` |
| `Pareto(a=2.0)*0.20` | `heavy_tailed_null` | `0.1000 ± 0.3078` | `18/20` | `77/800` (`10`) | `0/0` | `2/20` |
| `Linear ramp [0.05..0.55]` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `Linear ramp [0.05..1.50]` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `Sinusoidal 0.30 ± 0.25` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `Sinusoidal 0.50 ± 0.45` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `Quadratic 0.05 + 1.20*t^2` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `Cubic 0.05 + 1.50*t^3` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `Exponential 0.05*exp(3.2*t)` | `smooth_ramp_null` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/0` | `20/20` |
| `fill=0.00, 6x op=0.15` | `small_angle_floor` | `0.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `120/120` | `1/20` |
| `fill=0.00, 6x op=0.20` | `small_angle_floor` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/120` | `0/20` |
| `fill=0.00, 6x op=0.25` | `small_angle_floor` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/120` | `0/20` |
| `fill=0.05, 6x op=0.20` | `small_angle_floor` | `0.9500 ± 0.2236` | `0/20` | `0/800` (`0`) | `6/120` | `1/20` |
| `fill=0.15, 6x op=0.25` | `small_angle_floor` | `1.0000 ± 0.0000` | `0/20` | `0/800` (`0`) | `0/120` | `0/20` |
| `fill=0.25, 6x op=0.35` | `small_angle_floor` | `0.9500 ± 0.2236` | `0/20` | `0/800` (`0`) | `6/120` | `1/20` |

> **Formal Scope Downgrade (`[M3]`):** `d436 M4` is **formally downgraded from `CLOSED` (`REPORT.md:51, 234, 251`) to `SCOPED / PARTIAL`**. The guard is genuinely strong on its target sparse-operator + smooth-background operating envelope (`D15`: `1.0000` vs `0.1500`; `0` FPs across all `13` clean nulls AND all `7 × 20` smooth continuous drift ramps [`0` total FPs]), but fails catastrophically on any asymmetric 2-cluster null with `>= 55%` lower bulk (`20/20` seeds FP), any active operator fraction `>= 50%` (`100%` FN), and heavy-tailed unimodal nulls (`Half-Student-t df=2`: `14/20` seeds; `Pareto(a=2.0)`: `18/20` seeds).

## D4_R2. `[MAJOR M4 & MINOR m3]` Full-`n = 20` `S6-3` Inert `h_match_ema` Proof, `Uncond_OldGap` Comparison, Crowding Smoothness & `S0` Missing-Key Telemetry

- **Exploratory Scope & Sealed Alignment (`n = 20`, `43711–43730`):** Exact alignment on `Probe E` (`S6 RestingGap`, `S6 OldGap`, `d436 OldGap SmoothDamped`, `n_in_use`) and `43428` dual-gap cure: **`max |diff| = 0.000e+00`**.
- **Exact Mathematical & Numerical Zero-Sensitivity Proof (`[M4]`):** Because `S6BodyConfig` sets `h_cap_min = 0.85` and `h_cap_crowd_max = 0.85` identically (`degenerate_clamp_identity = True`), `h_cap_crowd = clamp(h_match_ema - 0.11, 0.85, 0.85) ≡ 0.85` for all inputs. Across all `672` grid points (`h_match_ema ∈ [0.0..10.0]`, `rho_occ ∈ [0..1]`, `bg ∈ [0.70..1.10]`, `h_bar ∈ [0.72..0.88]`), `max |dh| = 0.000e+00`, `max |dcap| = 0.000e+00`, `max |dtgt| = 0.000e+00`. End-to-end live `LivingMindS6Body` `Probe E OldGap` runs perturbing `(h_match_delta_safe, h_match_ema_beta)` to `(0.0, 0.0)` and `(0.50, 1.0)` confirm `max |ΔTop-1| = 0.000e+00`, `max |Δh_bar| = 0.000e+00`, `max |ΔK| = 0.000e+00`. Thus `h_match_ema`, `h_match_delta_safe`, and `h_match_ema_beta` are **100% inert dead code** under locked defaults; the active working law is strictly the occupancy-switched `[0.88 -> 0.85]` continuous-time ODE.

### D4_R2.1 Full-`n = 20` `OldGap Probe E` Five-Way Comparison (`ContHbarOsc` vs. `Uncond_OldGap` vs. `d436 SmoothDamped`)

| `Probe E` Arm (`n = 20` Fresh Seeds) | Top-1 Mean ± SD | Min / Max Top-1 | Seeds `< 0.86` | `n_act` Mean ± SD | `max h_bar` Mean |
|---|---:|---|---:|---:|---:|
| **`S6 RestingGap ContHbarOsc`** *(sealed Primary)* | `0.996875 ± 0.006412` | `0.9844` / `1.0000` | `0/20` | `64.05 ± 0.60` | `0.8625` |
| **`S6 OldGap ContHbarOsc`** *(sealed `M3` cure)* | `0.897917 ± 0.029190` | `0.8438` / `0.9583` | `2/20` | `62.70 ± 1.69` | `0.8636` |
| `Uncond_OldGap` (`S6 EMA`, no cap) | `0.903125 ± 0.028397` | `0.8438` / `0.9583` | `1/20` | `63.10 ± 1.29` | `0.8635` |
| `Uncond_OldGap` (`d434 S3Body` ref) | `0.913021 ± 0.027042` | `0.8698` / `0.9688` | `0/20` | `63.55 ± 0.60` | `0.8632` |
| `d436 OldGap SmoothDamped` *(sealed comparator)* | `0.855729 ± 0.141451` | `0.2656` / `0.9167` | `2/20` | `60.20 ± 10.10` | `0.8570` |

| Paired Contrast on `Probe E` (`n = 20`, Exact `2^20` DP Wilcoxon) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| **`S6_OldGap − Uncond_OldGap (S6 EMA)`** | `-0.005208 ± 0.019488` | `[-0.014329, +0.003912]` | `2/14/4` | `0.312500` |
| `S6_OldGap − Uncond_OldGap (d434 S3Body)` | `-0.015104 ± 0.036941` | `[-0.032393, +0.002185]` | `7/2/11` | `0.110764` |
| `S6_OldGap − d436_OldGap_SmoothDamped` | `+0.042188 ± 0.135805` | `[-0.021371, +0.105746]` | `14/1/5` | `0.101727` |
| `S6_RestingGap − S6_OldGap` | `+0.098958 ± 0.027247` | `[+0.086206, +0.111710]` | `20/0/0` | `1.9073e-06` |

### D4_R2.2 Full-`n = 20` Crowding Smoothness (`M ∈ {16, 32, 48, 64, 96}` & `rho ∈ [0.375..1.00]`) & `[m3]` `S0` Telemetry Clarification

| Tight 1:1 Capacity `M` (`n = 20`) | `RestingGap` Top-1 ± SD | `RestingGap` Starved (`max h_bar`) | `OldGap` Top-1 ± SD | `OldGap` Starved (`max h_bar`) |
|---:|---:|---:|---:|---:|
| `M = 16` (`4h+12r`) | `0.9938 ± 0.0192` | `0.05` (`0.8183`) | `0.9828 ± 0.0324` | `0.15` (`0.8194`) |
| `M = 32` (`8h+24r`) | `0.9883 ± 0.0167` | `0.00` (`0.8281`) | `0.9777 ± 0.0266` | `0.35` (`0.8312`) |
| `M = 48` (`12h+36r`) | `0.9867 ± 0.0192` | `0.10` (`0.8215`) | `0.9792 ± 0.0168` | `0.20` (`0.8223`) |
| `M = 64` (`16h+48r`) | `0.9830 ± 0.0202` | `0.00` (`0.8224`) | `0.9748 ± 0.0170` | `0.15` (`0.8223`) |
| `M = 96` (`24h+72r`) | `0.9827 ± 0.0114` | `0.10` (`0.8211`) | `0.9740 ± 0.0128` | `0.15` (`0.8212`) |

| Fixed `M = 64` Occupancy `rho` (`n = 20`) | `RestingGap` Top-1 (`n_act`, Starved) | `OldGap` Top-1 (`n_act`, Starved) |
|---:|---:|---:|
| `n = 24` (`rho = 0.375`) | `0.9958` (`23.9`, `0.00`) | `0.9932` (`24.1`, `0.00`) |
| `n = 32` (`rho = 0.500`) | `0.9922` (`31.8`, `0.00`) | `0.9898` (`31.9`, `0.00`) |
| `n = 40` (`rho = 0.625`) | `0.9859` (`39.5`, `0.00`) | `0.9841` (`39.5`, `0.00`) |
| `n = 48` (`rho = 0.750`) | `0.9875` (`47.6`, `0.00`) | `0.9844` (`47.6`, `0.00`) |
| `n = 56` (`rho = 0.875`) | `0.9897` (`55.8`, `0.00`) | `0.9824` (`55.8`, `0.00`) |
| `n = 64` (`rho = 1.000`) | `0.9850` (`63.1`, `0.05`) | `0.9777` (`63.2`, `0.05`) |

- **Dual-Gap `43428` Confirmation & `[m3]` `S0` Telemetry Footnote:** Historical `43428` is cured cleanly (`7 -> 0` under `OldGap` [`Top-1 = 0.996094`] and `0` under `RestingGap` [`Top-1 = 1.000000`]), Tight `M = 64` maintains `0.000` starved, and the crowding transition across `M = 16..96` and `rho = 0.375..1.000` is completely smooth. For **`[m3]`**, `LivingMindS0Body.audit_stats()` omits both `max_h_bar_seen` (`False`) and `h_bar_state` (`False`), causing `REPORT.md:123-124, 135 (d437_probes.py:1983, run_d437.py:775)` to render `0.0000` via `.get(..., 0.0)` fallback; actual physical `S0` `_self_consistent_fam_bar` across all `20` Tight `M = 64` seeds averages **`0.8248`** (max `0.8606`). **`d436 M3` is confirmed `CLOSED (QUALIFIED)`** (cured by the active `[0.88 -> 0.85]` occupancy-switched continuous ODE; dead `h_match_ema` disclosed).

## D5_R2. `[MINOR m1 & m4]` Full-`20`-Chunk PTB Static-`h_bar` Counterfactual (`78,574` Tokens), `D13` Confirmation & Semantic Docstring Drift

- **Exploratory Scope & Sealed Alignment (`20` PTB test chunks, `78,574` tokens, `36,371` queries):** Exact reproduction of locked `no_osc` and `s6_cont_osc` across all `20` chunks: **`max |diff| = 0.000e+00`**.
- **Key Finding (`[m1]`):** Across ALL `20` PTB chunks, `corr(D12, Δlit_rate) = +0.5815` (`corr(D12, Δhbar) = +0.1473`). A completely static constant threshold `static_h_bar = 0.788` (ZERO oscillator homeostasis!) reproduces **`99.92%`** of `ContHbarOsc`'s NLL gain over `NoOsc` and **`99.53%`** of `D12` (`Δ(ContOsc − Static0.788) = +0.000001`, `p = 0.456955`), while lowering the static constant to `static_h_bar = 0.720` **statistically outperforms** `ContHbarOsc` (`Δ(ContOsc − Static0.720) = -0.000089`, `W/T/L = 4/0/16`, `p = 0.003260`)! Thus `D12` (`+0.000215`) is predominantly a static lower-`h_bar` firing-rate effect rather than a dynamic `ContHbarOsc` tracking advantage.

### D5_R2.1 Full-`20`-Chunk PTB Arm Summary (`ContHbarOsc` vs. Static Constant `h_bar ∈ {0.720, 0.788, 0.820, 0.850}` vs. Sealed Arms)

| PTB Arm (`20` Chunks, `78,574` Tokens, Look #3) | TW NLL (PPL) | Chunk-Mean NLL ± SD | `mean_query_hbar` | Lit Hits (`%` Queried) |
|---|---:|---:|---:|---:|
| `no_osc_frozen_zero_nn_mix` *(sealed baseline)* | `5.018638` (`151.21`) | `5.013259 ± 0.249493` | — | — |
| **`s6_resting_gap_cont_osc_live_osc_mix`** *(sealed S6)* | `5.017341` (`151.01`) | `5.011975 ± 0.249599` | `0.7882` | `5652` (`15.54%`) |
| **`static_h_bar = 0.720`** *(NO oscillator homeostasis)* | `5.017253` (`151.00`) | `5.011886 ± 0.249595` | `0.7200` | `6421` (`17.65%`) |
| **`static_h_bar = 0.788`** *(NO oscillator homeostasis)* | `5.017342` (`151.01`) | `5.011975 ± 0.249598` | `0.7880` | `5654` (`15.55%`) |
| `static_h_bar = 0.820` *(NO oscillator homeostasis)* | `5.017437` (`151.02`) | `5.012074 ± 0.249562` | `0.8200` | `5275` (`14.50%`) |
| `static_h_bar = 0.850` *(NO oscillator homeostasis)* | `5.017469` (`151.03`) | `5.012107 ± 0.249541` | `0.8500` | `5068` (`13.93%`) |
| `matched_resting_gap_s0_nocc_sym_mix` *(sealed `D12`)* | `5.017563` (`151.04`) | `5.012189 ± 0.249571` | `0.8206` | `4892` (`13.45%`) |
| `matched_resting_gap_blind_fixed_bg_mix` *(sealed)* | `5.017349` (`151.01`) | `5.011981 ± 0.249605` | `0.7930` | `5616` (`15.44%`) |
| `old_gap_s6_cont_osc_mix` *(sealed)* | `5.017351` (`151.01`) | `5.011987 ± 0.249569` | `0.7882` | `5705` (`15.69%`) |

### D5_R2.2 Full-`20`-Chunk PTB Paired NLL Contrasts (Exact `2^20` DP Wilcoxon, Positive = First Arm Lower NLL)

| PTB Paired Contrast (`20` Chunks) | Mean NLL Gain ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `ContHbarOsc vs NoOscFrozenZeroNN` *(Primary `S6-5`)* | `+0.001285 ± 0.000467` | `[+0.001066, +0.001503]` | `20/0/0` | `1.9073e-06` |
| `ContHbarOsc vs RestingGap_S0_NoCC_Sym` *(`D12`)* | `+0.000215 ± 0.000225` | `[+0.000109, +0.000320]` | `19/0/1` | `2.4796e-04` |
| `Static(0.788) vs NoOscFrozenZeroNN` | `+0.001284 ± 0.000467` | `[+0.001065, +0.001502]` | `20/0/0` | `1.9073e-06` |
| `Static(0.720) vs NoOscFrozenZeroNN` | `+0.001373 ± 0.000481` | `[+0.001148, +0.001598]` | `20/0/0` | `1.9073e-06` |
| `Static(0.850) vs NoOscFrozenZeroNN` | `+0.001152 ± 0.000397` | `[+0.000967, +0.001338]` | `20/0/0` | `1.9073e-06` |
| `Static(0.788) vs RestingGap_S0_NoCC_Sym` | `+0.000214 ± 0.000227` | `[+0.000108, +0.000320]` | `19/0/1` | `2.6131e-04` |
| **`ContHbarOsc vs Static(0.788)`** *(dynamic vs matched static)* | `+0.000001 ± 0.000018` | `[-0.000008, +0.000009]` | `10/3/7` | `0.456955` |
| **`ContHbarOsc vs Static(0.720)`** *(lower static threshold)* | `-0.000089 ± 0.000114` | `[-0.000142, -0.000035]` | `4/0/16` | `0.003260` |
| `ContHbarOsc vs Static(0.850)` | `+0.000132 ± 0.000153` | `[+0.000061, +0.000204]` | `16/0/4` | `7.0763e-04` |
| `ContHbarOsc vs BlindFixedBg` *(sealed null)* | `+0.000007 ± 0.000025` | `[-0.000005, +0.000019]` | `11/0/9` | `0.480499` |
| `RestingGap vs OldGap` *(sealed null)* | `+0.000012 ± 0.000114` | `[-0.000041, +0.000066]` | `8/0/12` | `0.985435` |

### D5_R2.3 Clean `D13` Confirmation (`d436 m1 = CLOSED`) & `[m4]` Semantic Docstring Drift Inventory

- **Clean `D13` Verification (`d436 m1 = CLOSED`):** Independent verification confirms all `62` background coordinates are strictly negative (`[-0.0820, -0.0230]`, `all_bg_strictly_negative = True`), `max |Δg1_eff| = 4.441e-15` (analytical) / `7.105e-15` (sealed empirical), `g1 - g2` shrinks monotonically `6.1843 -> 0.9730`, `g_bg` decreases `0.4725 -> 0.3884`, and `strictly_monotonic_all_6 = True` (span `+3.1895` ticks).

| Locked Location (`file:line`) | Locked Docstring Snippet (`[m4]`, Unmodified) | Superseding Forensic Erratum |
|---|---|---|
| `d437_probes.py:1196` | `` vs `m_anchor = 4` [`3` good, `1` Byz], verifying `m_bad < m_good * (1 - eps)` live in `C0`!). `` | Claims Wave 20 Thm 1(b2) eps=0.70 check runs `live in C0!`, contradicted by constant arithmetic at L1535-1572 (`[M2]`). |
| `d437_probes.py:541` | `` Rung `S6-1` (`Closes d436 M1` / `d435 M2`): `` | Pre-confirmatory header claims `Closes d436 M1 / d435 M2`, whereas audited status is `PARTIAL` (`[M1]`). |
| `d437_probes.py:1182` | `` Rung `S6-2` (`Closes d436 M2` / `d435 M3`, `d436 m4`): `` | Pre-confirmatory header claims `Closes d436 M2 / d435 M3, d436 m4`, whereas `d436 M2` is `PARTIAL` (`[M2]`). |
| `d437_probes.py:1691` | `` Rung `S6-3` (`Closes d436 M3` / `d435 M1`): `` | Pre-confirmatory header claims unconditional `Closes d436 M3 / d435 M1` without disclosing dead `h_match_ema` (`[M4]`). |
| `d437_probes.py:2745` | `` Rung `S6-5` (`Closes d436 m1`): `` | Pre-confirmatory header `Closes d436 m1` (confirmed for D13, but PTB `D12` is static-`h_bar` driven `[m1]`). |
| `d437_body.py:37` | `` protective crowded ceiling `h_cap_crowd = clamp(h_match_ema - h_match_delta_safe, `` | Header advertises `h_cap_crowd = clamp(h_match_ema - h_match_delta_safe, 0.85, 0.85)` as adaptive despite identical clamp bounds (`[M4]`). |
| `d437_discovery.py:143` | `` Distribution-Free Multi-Scale Lower-Bulk Null-Normalized Jump Guard (`Closes d436 M4`): `` | Docstring claims `Closes d436 M4` unconditionally without noting `bg_min_frac = 0.55` cliff & heavy-tailed null FPs (`[M3]`). |

## 6. Exact Audited `d436 M1–M4 / m1, m3, m4` Closure Table & Superseding Prose Retractions

### 6.1 Authoritative Post-Addendum Closure Table (Supersedes `REPORT.md` §2.2)

| `d436` Finding | `REPORT.md` Claim | **Audited R2 Status** | Ruling vs. `REPORT.md` | Full-`n = 20` Forensic & Live-Probe Justification |
|---|---|---|---|---|
| **`d436 M1`** (`S6-1` Online + M26) | `PARTIAL` | **`PARTIAL`** | Confirmed (further scoped by `[M1]`) | True 1-body in-episode adaptation & non-passive `wire.live_om_a` transport verified (`S6-1 = +0.3266`, `20/0/0`), **but** `17/20` monotonic gate (`43712, 43724, 43729` starved by global-modulo stride; per-sector stride recovers `20/20` [`20/20` w/ flush]), `19/20` M26 curvature gate (`43725` fixed-radius trap; scale-invariant `F_hat` passes `20/20`), `49.7%` of locked `D1` is `NoM26` under-convergence below Polar Procrustes, and `FullWithM26` **reverses sign** on `mixed_chiral` (`-0.0187` / `-0.0451`) and `generic_so4` (`-0.0401` / `-0.0776`). |
| **`d436 M2`** (`S6-2` Wave 20 Lockstep) | `PARTIAL` | **`PARTIAL`** | Confirmed (further scoped by `[M2]`) | Clean `exp_next_15` (`0.7167`, `min g_lock = 1.0000`) & 3-Byz colluding sweep `b = 0.35..0.85` (`20/20`) verified, **but** `20/20` honest-sibling FP crush (`Qwen3 agree=0.55`: `0.6167` vs `SoftHybrid 0.7111`), `0/20` zeroing on `2`-Byz `b=0.85` (`0.1389`), `Split 2+1`/`2+2`/`1+1+1`, and `50%`-jittered Byz (`0.6444`), `19/20` `D6` (`43713` double honest-anchor collision), and retracted tautological constant `eps=0.70` gate (`62/65` non-tautological gates). |
| **`d436 M3`** (`S6-3`/`S6-6` `OldGap` Cure) | `CLOSED` | **`CLOSED (QUALIFIED)`** | Qualified (`[M4]` dead-param disclosure) | Empirically cures `OldGap Probe E` (`0.8979 ± 0.0292`, within `-0.0052` of `Uncond_OldGap = 0.9031`), cures `43428` (`7 -> 0` both gaps), smooth across `M = 16..96` & `rho = 0.375..1.000`; **qualified** because `h_cap_min == h_cap_crowd_max == 0.85` renders `h_match_ema` / `h_match_delta_safe` 100% inert (`max |dh| = 0.000e+00`) — active mechanism is strictly the `[0.88 -> 0.85]` occupancy-switched continuous ODE. |
| **`d436 M4`** (`S6-6` Discovery Guard) | `CLOSED` | **`SCOPED / PARTIAL`** | **DOWNGRADED (`CLOSED -> SCOPED / PARTIAL`)** | Strong gain on `D15` (`+0.8500`), `0` FP on all `13` clean nulls & `7 × 20` smooth ramps, **but** `50/50` bimodal pass is a `bg_min_frac = 0.55` cliff (`55/45..95/5` fail `20/20` seeds FP; `>= 50%` active ops fail `100%` FN), and heavy-tailed nulls (`Student-t df=2`: `14/20`; `Pareto`: `18/20`) suffer severe FP rates. |
| **`d436 m1`** (`S6-5` Clean `D13`) | `CLOSED` | **`CLOSED`** | Confirmed | Exact quadratic zero-positive-bg-dump verified (`bg < 0` all 6 points, `max |Δg1_eff| = 4.441e-15` / `7.105e-15`, `strictly_monotonic_all_6 = True`, span `+3.1895` ticks). |
| **`d436 m3`** (`S6-4` Causal `Probe B`) | `CLOSED` | **`CLOSED`** | Confirmed | Strict zero-lookahead prefix invariance = `0.0` (verified `0.000000e+00` across `200/200` R1 adversarial future-tail cuts), `4` distinct entities (`replace=False`), explicit `z_swapped` decoy (`0.00%` swap error), fair `D10`/`D11` comparators. |
| **`d436 m4`** (Parity CI & `D6` Gating) | `CLOSED` | **`CLOSED (QUALIFIED)`** | Qualified (`[m4]` semantic prose note) | Automated numeric docstring (`57`) + signature (`15`) parity gate is genuinely non-tautological (`0` mismatches) and `D6` uses S6 Wave 20 gating (not `power = 4.0`); qualified for remaining `7` semantic prose drifts (`d437_probes.py:1196` `"live in C0!"`, unconditional `"Closes"` headers). |

## 7. Stage `S7` Engineering Remediation Queue (Derived Directly From `D1_R2`–`D5_R2`)

1. **Per-Sector Online Gauge Stride, Pre-Checkpoint Flush & Non-Chiral / Data-Gated Gauge Prior (`[M1]`, `[m2]`):** Replace global `wire.online_obs_seen % 3 == 0` (`d437_body.py:1891`) with per-sector stride `sec_obs_count[s] % stride == 0` plus a clean pre-checkpoint sector flush (recovering `t_0 < t_mid < t_end` monotonicity from `17/20` to `20/20`); replace fixed chiral-`su(2)_L` `eta_m26 = 0.22` with a chirality-gated or representation-agnostic `so(4)` curvature prior (verified against `mixed_chiral` and `generic_so4` worlds without sign reversal); and normalize the standalone M26 curvature gate using scale-invariant `F_hat = F / trG^2` (passing `20/20` seeds including `43725`).
2. **Family-Aware Anti-Collusion & Genuine Live-`C0` `eps = 0.70` Gate (`[M2]`):** Replace pure pairwise Gram-lockstep repulsion (`gamma_lock = 0.22`, which crushes honest correlated siblings on `20/20` folds and misses `2`-Byz `b = 0.85` / `Split 2+1` / `50%`-jittered attackers) with family-aware or anchor-calibrated cross-sector consensus that distinguishes honest model families from wrong-permutation cliques; and replace the retracted constant-arithmetic gate `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` (`d437_probes.py:1535–1572`) with an authentic live-`C0` empirical `m = 5 vs m = 4` noisy-honest probe.
3. **Cardinality-Agnostic & Tail-Robust Spectral Discovery Guard (`[M3]`):** Eliminate the hardcoded `bg_min_frac = 0.55` scan floor (`d437_discovery.py:248`, responsible for the `50/50 -> 55/45` FP cliff and `>= 50%` active-op 100% FN cliff) and heavy-tail order-statistic vulnerability (`Half-Student-t`, `Pareto`) using a cardinality-agnostic separation criterion (e.g., split-half geometric consistency + permutation/tail-calibrated gap test).
4. **Clean `[0.88 -> 0.85]` Occupancy-Switched Continuous ODE & Complete `S0` Telemetry (`[M4]`, `[m3]`):** Remove dead `h_match_ema` / `h_match_delta_safe` / `h_match_ema_beta` state and serialization overhead from `cont_hbar_osc_sat_cap_step` (or widen `[h_cap_min, h_cap_crowd_max]` ONLY if causal adaptive matching is empirically justified), and expose `max_h_bar_seen` on `RestingGapS0Body` so `S0` rows never print `0.0000`.
5. **Dynamic Homeostasis Corpus Benchmark & Descriptive Docstring Hygiene (`[m1]`, `[m4]`):** Evaluate dynamic `ContHbarOsc` homeostasis on non-stationary crowding regimes where dynamic threshold tracking beats matched static constant `h_bar` (rather than PTB where static `0.788` reproduces `99.9%` of the gain and static `0.720` outperforms it), and keep all pre-confirmatory code docstrings strictly descriptive (no `Closes` badges or unverified `live in C0!` claims before confirmatory runs).

