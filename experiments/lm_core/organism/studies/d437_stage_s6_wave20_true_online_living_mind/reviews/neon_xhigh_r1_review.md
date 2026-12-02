# Stage S6 (`d437_stage_s6_wave20_true_online_living_mind`) — Cold-Start Adversarial Empirical Audit (`gemini-4-neon-xhigh`, Round 1)

**Audit Target:** `/Users/parzival/workspace/oneirocom/project89/wt-d437-stage-s6-wave20-mind` (branch `exp/d437-stage-s6-wave20-mind`, HEAD `985f093b3`, pre-fresh lock commit `184707b3b`)  
**Study Directory:** `experiments/lm_core/organism/studies/d437_stage_s6_wave20_true_online_living_mind/`  
**Repository Integrity:** Strictly read-only (`git status --short` verified `''`, `PYTHONDONTWRITEBYTECODE=1` on every live probe; all probe scripts/outputs isolated in `/tmp/d437_neon_r1_probes/`).

---

## 1. Verdict & Finding Counts

- **Verdict:** **`MAJOR_ISSUES`**
- **Counts:** **`0` Blocking (`B#`)** | **`4` Major (`M1`–`M4`)** | **`4` Minor (`m1`–`m4`)**

### Executive Assessment
Stage `S6` (`d437`) is **forensically clean, cryptographically airtight, statistically exact, and genuinely pure-physics** (`0` Blockers): `47/47` locked files match SHA-256 bit-for-bit, `0` locked files were touched between pre-fresh lock (`184707b3b`) and confirmatory seal (`985f093b3`), `d437_body.py` contains **literal `0`** `argmax`/sorting/ranking operations, `0` forbidden imports or bare `assert`s exist across all `d437` modules, exact `2^20` DP Wilcoxon + Student-t CI + Holm/BH recomputation from raw `results_d437.json` reproduces every reported statistic to **`0.000e+00`**, `S6-4` strict causality holds to **`0.000000e+00`** across `200/200` independent adversarial future-tail cuts, `D13` settling is mathematically clean (`max |Δg1_eff| = 4.441e-15`), and `ContHbarOsc_SatCap` genuinely cures `d436`'s `OldGap Probe E` collapse (`0.8979` vs `Uncond_OldGap = 0.9031`, eliminating `d436`'s `0.2656` collapse on seed `43724`) and cures `43428` (`7 -> 0` both gaps).

**However, ruthless live adversarial probing uncovered `4` Major empirical/algorithmic/qualification defects (`[M1]`–`[M4]`) that require a strictly read-only full-`n = 20` `REPORT_ADDENDUM.md` before merge onto `Foundation/main`** (zero locked/sealed files modified; architectural remedies deferred to Stage `S7`):
1. **`[M1]` (`S6-1`):** Module 26's `+0.0849` `D1` win is a **matched chiral-`su(2)_L` structural prior** (the synthetic `S6-1` world operators were hand-built as equal-angle `su(2)_L` triples, the unique maximizer of Module 26's `C_G(Om)` on `so(4)`). On generic `SO(4)^16` or mixed `su(2)_L + su(2)_R` operators, **Module 26 reverses sign and actively hurts accuracy (`-0.0271` to `-0.0667` Dual)**; additionally, a global-modulo stride scheduling bug (`d437_body.py:1885–1899`) starves the clean sector of gradient steps before `t_mid` on `3/20` seeds (`43712, 43724, 43729`).
2. **`[M2]` (`S6-2`):** Wave 20 linear Gram-lockstep repulsion suffers **`20/20` fold false-positive crushing of honest correlated donors** (adding one sibling of `Qwen3-4B` at `agree = 0.55` drops accuracy **`0.7167 -> 0.6000`**, crushing both `Qwen3-4B` and its sibling to `g_lock = 0.000`), collapses `0/20` against **`2`-donor `b = 0.85`** (`0.1389`), **split-faction `2+1`/`2+2`/`1+1+1`** (`0.1333 / 0.1278 / 0.2111`), and **50%-jittered** (`0.6444`) Byzantine attacks, AND sanity gate `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` (`d437_probes.py:1535–1572`) is a **100% tautological, seed-independent constant arithmetic formula** falsely documented as `"live in C0!"` (`d437_probes.py:1196`).
3. **`[M3]` (`S6-6` / `d436 M4`):** `REPORT.md` overclaims **`d436 M4` as `CLOSED`**. Its `"bimodal 50/50 FPs = 0"` result is purely a hardcoded **`bg_min_frac = 0.55` knife-edge cliff** (`d437_discovery.py:248`): shifting `20/20` by two tokens to `22/18 (55/45)` flips from `0/10` to **`10/10` seeds FP (`180` FPs, `OpF1 = 0.0000`)** — every 2-cluster null from `55/45` to `95/5` fails `10/10` — while real operator sets at `>= 50%` of vocabulary (`20 Haar ops + 20 fillers`) fail with **`100%` FN (`OpF1 = 0.0000`)**. Moreover, heavy-tailed unimodal nulls (`Half-Student-t df=2/3`, `Pareto`) trigger **`40%–90%` seed FP rates**. **`d436 M4` must be downgraded to `SCOPED / PARTIAL`.**
4. **`[M4]` (`S6-3`):** `cont_hbar_osc_sat_cap_step` (`d437_body.py:108–109, 269–274`) sets `h_cap_min == h_cap_crowd_max == 0.85`, clamping `h_cap_crowd = clamp(h_match_ema - h_match_delta_safe, 0.85, 0.85)` to the **identically constant `0.85`** (`max |dh| = 0.000e+00`, `max |dcap| = 0.000e+00` across `h_match_ema ∈ [0.0..10.0]`). Thus `h_match_ema`, `h_match_delta_safe = 0.11`, and `h_match_ema_beta = 0.35` — updated on every write (`d437_body.py:1610–1613`), R3-serialized (`d437_body.py:2256`), and advertised in `REPORT.md:24` — are **100% dead code** under locked defaults.

---

## 2. Track 1 — Cold Forensics & Statistical Integrity Receipts

### 2.1 Git History, Pre-Fresh Cryptographic Lock & Transitive Dependency Coverage
- **Git History Verification (`git log -n 4 --stat`, `git diff --name-status 184707b3b HEAD`):**
  - Commit 1 (`184707b3b`, `2026-12-02 11:26:11 -0700`): Added `8` `d437` scripts, `4` dev artifacts, and `PREREG_LOCK.json` (`fresh_files_present_at_lock == []`, `test_parsed_at_load == False` at top level and across `ptb_prelock_provenance`, `wikitext2_prelock_provenance`, `exp_next_15_prelock_provenance`, and `artifacts/results_dev.json`).
  - Commit 2 (`985f093b3`, `2026-12-02 11:49:01 -0700`): Strictly additive (`A` status only) on `6` fresh outputs (`REPORT.md`, `audit_extract.json`, `results_d437.json`, `stage_s6_baseline_ledger.json`, `artifacts/probe_e_isolated_fresh.json`, `artifacts/py_pyo_parity.json`). **`0` locked files modified.**
- **Independent 47-File SHA-256 Recomputation (`/tmp/d437_neon_r1_probes/track1_forensics.py`):**
  - `PREREG_LOCK.json` SHA-256 = `f6f42c3dfc45d3b5aada68ce8c9bef290f17d2afd0230c709a621d950c9bb496`.
  - **`47/47` files matched (`0` mismatches):** `8` `d437` `.py` files (`0` unlocked `.py` files in study dir), `19` external read-only modules/references, `16` frozen datasets, `4` dev artifacts.
  - **Transitive Runtime Import Coverage (`/tmp/d437_neon_r1_probes/verify_report_prose.py`):** Fresh subprocess importing all `d437` modules loaded `19` non-stdlib workspace `.py` modules; **`0` unlocked workspace `.py` dependencies**.
- **Independent Seed Disjointness (`d431`–`d436` vs `d437`):**
  - `d437` seeds: dev `[43701–43704]`, fresh `[43711–43730]` (`self_disjoint = True`).
  - Independent JSON + regex scan across all `d431`–`d436` `.py`, `.json`, and `.md` files found **`0` overlaps** (`[]`).

### 2.2 Pure-Physics Body & Expanded AST Audit
- **AST Scan across ALL `8` `d437` `.py` files (`__init__.py`, `check_seed_disjointness.py`, `d437_body.py`, `d437_data.py`, `d437_discovery.py`, `d437_probes.py`, `generate_report.py`, `run_d437.py`):**
  - **`0` bare `ast.Assert`** statements across all `8` files.
  - **`0` forbidden imports** (`scipy`, `torch`, `tensorflow`, `keras`, `jax`, `sklearn`, `pickle`, `dill`, `joblib`, `statsmodels`, etc.).
- **Line-by-Line Audit of `d437_body.py` (`2,701` lines):**
  - **Literal `0`** explicit, disguised (`max(..., key=)`, `max(<gen>)`), or manual `argmax` / `argmin` / `argsort` / `argpartition` / `sorted` / `sort` / ranking loops anywhere in `d437_body.py`.
  - All `45` AST hits on `{max, min, where, nonzero}` were manually inspected: exclusively numerical stability clamps (`amp_max = 4.0`, `[-20.0, 2.0]` exp clip, `mag <= 1e-12` zero-div guard), physical boolean masks (`in_use_bank`, `lit_write`), and read-only diagnostics (`max_abs_state_diff`, `max_gap_residual_power`, `compute_bank_geometry_metrics`).
- **Docstring/Signature Hyperparameter Parity Gate (`check_seed_disjointness.py:254–392`):**
  - Verified **non-tautological for numeric constants**: genuinely parses live AST docstrings across all `d437` `.py` files via regex (`57` citations checked + `2` `Oracle - Live >= -0.05` citations) and inspects live function signatures via `inspect.signature` (`15` kwargs) against `D437Config()` and `S6BodyConfig()`.
  - **Limitation (`[m4]`):** Checks numeric literals only; does not catch semantic prose contradictions such as `d437_probes.py:1196` (`"live in C0!"`) or unconditional `"Closes d436 M1–M4"` headers.

### 2.3 Independent Exact `2^20` DP Wilcoxon, Student-t CI, Holm & BH-FDR Recomputation
Using `/tmp/d437_neon_r1_probes/track1_stats.py` directly on raw arm metrics inside `results_d437.json` (`per_seed`, `n = 20`, exact numerical Student-t critical value `t_{0.975, 19} = 2.093024054408` via Simpson integration + bisection, and independent integer-sum `2^20` DP Wilcoxon):
- `audit_extract.json == results_d437.json (minus per_seed)`: **`True`**
- `stage_s6_baseline_ledger.json` rung summaries == `audit_extract.json`: **`True`**
- `max |raw_recomputed - stored per_seed contrast|` across all `20 × 21 = 420` paired seed diffs: **`0.000e+00`**
- **Primary Family (`m = 6`, Holm-Bonferroni `alpha = 0.05`):** **`6/6` CONFIRMED**; W/T/L `100%` match; **`max |diff| = 0.0e+00`** on `mean`, `sd`, `ci_lo`, `ci_hi`, `exact_wilcoxon_p`, and `holm_adj_p`:
  - `S6-1`: `+0.326563 ± 0.103301` (`20/0/0`, `p = 2/1048576 = 1.90735e-06`, `p_holm = 1.14441e-05`)
  - `S6-2`: `+0.150000 ± 0.162322` (`15/3/2`, `p = 134/131072 = 0.00102234`, `p_holm = 0.00102234`)
  - `S6-3`: `+0.069791 ± 0.037022` (`20/0/0`, `p = 2/1048576 = 1.90735e-06`, `p_holm = 1.14441e-05`)
  - `S6-4`: `+0.234375 ± 0.086922` (`20/0/0`, `p = 2/1048576 = 1.90735e-06`, `p_holm = 1.14441e-05`)
  - `S6-5`: `+0.001285 ± 0.000467` (`20/0/0`, `p = 2/1048576 = 1.90735e-06`, `p_holm = 1.14441e-05`)
  - `S6-6`: `+0.888542 ± 0.021534` (`20/0/0`, `p = 2/1048576 = 1.90735e-06`, `p_holm = 1.14441e-05`)
- **Secondary Family (`m = 15`, Directional BH-FDR `q = 0.05`):** **`15/15` CONFIRMED_DIRECTIONAL** (`0` reversals); W/T/L `100%` match; **`max |diff| = 0.0e+00`** on `mean`, `sd`, `ci_lo`, `ci_hi`, `exact_wilcoxon_p`, and `bh_q`.

### 2.4 Sanity Gates (`63/66`) & Conditional Prose Audit
- **Tautological Gate Caught:** `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` (`d437_probes.py:1535–1572`, `run_d437.py:1129–1132`) is **100% tautological**: deterministic arithmetic on hardcoded constants `eps_n = 0.70`, `gamma_anc = 0.22` with a hard binary step `(mean_anc >= 0.22)`, zero seed dependence, zero `C0` execution, contradicting `d437_probes.py:1196`. All other `65` gates are genuinely data/execution-dependent (though `s61_m26_pure_curvature_growth_all_seeds` has a scale-unnormalized threshold bug — see `[m2]`).
- **3 Failed Gates Audited:**
  1. `s61_m26_pure_curvature_growth_all_seeds` (`19/20`, seed `43725`: `F: 0.000308 -> 0.019068`) — **unnormalized `+0.05` threshold bug on tiny initial radii** (`[m2]`).
  2. `s61_online_monotonic_learning_curve_all_seeds` (`17/20`, seeds `43712, 43724, 43729`: `comp(tmid) = 0.0000`) — **global-modulo stride bug starving clean sector updates before `t_mid`** (`[M1]`).
  3. `s62_byz_anchor_m4_rescued_all_seeds` (`19/20`, seed `43713`: `m4 = 0.78125`, `tau_c = 0.866025`, `tau_w = 0.707107`) — **accidental honest-anchor collision giving BOTH wrong sectors `G_s = 0.50 -> w_s = 0.7071` (`1.4142 > 0.8660`)** (`[M2]`).
- **`REPORT.md` Conditional Prose:** `generate_report.py` is genuinely programmatic and zero-hardcode for verdicts/numbers; it honestly outputs `PARTIAL / GATE-FLAGGED OUTCOME` and computes `d436 M1 = PARTIAL`, `d436 M2 = PARTIAL`. However, its programmatic closure criteria over-credit `d436 M4 = CLOSED` (missing the `bg_min_frac = 0.55` cliff and heavy-tailed FPs), omit the dead `h_match_ema` parameter in `M3`, and report `Max h_bar = 0.0000` for `S0` arms due to a missing-dict-key fallback (`[m3]`).

---

## 3. Track 2 — Live Adversarial Empirical Probe Results (`/tmp/d437_neon_r1_probes/`)

### Probe 1 — `S6-1` True Online Sensory Adaptation, `D1` Fairness & Inductive-Bias Reversal (`probe1_s61_online_m26.py`)
- **Code & Architecture Audit (`d437_probes.py:539–1174`, `d437_body.py:1773–1985`):** Confirmed **ZERO** discarded `body_adapt`, **ZERO** `enable_live_module26=False`, **ZERO** ground-truth/oracle leakage during the streaming episode, and genuine evaluation of **ONE persistent `LivingMindS6Body`** at `t_0` (`live_om_a == 0`), `t_mid`, and `t_end` (`reset_working_registers_keep_gauge` preserves `wire.live_om_a`, `M_online`, `G_online`).
- **Part A — Exact Root Cause of `3/20` `MONO_FAIL` & Seed `43725` `M26_CURV_FAIL`:**
  - `d437_body.py:1891` triggers `_step_live_online_gauge_sector(s_i)` on `wire.online_obs_seen % 3 == 0` using a **global** counter across all `3` sectors, updating ONLY sector `s_i`:
    - `Seed 43711` (pass): `clean_obs@tmid = 18/36`, `clean_grad_steps@tmid = 6` (`last_step_idx = 41`, ops seen `[6, 4, 6]`).
    - `Seed 43712` (FAIL): `clean_obs@tmid = 14/36`, **`clean_grad_steps@tmid = 2`** (`last_step_idx = 48`, ops `[2, 6, 6]`).
    - `Seed 43724` (FAIL): `clean_obs@tmid = 20/36`, **`clean_grad_steps@tmid = 2`** (`last_step_idx = 26` — 22 tokens with 0 clean updates!).
    - `Seed 43729` (FAIL): `clean_obs@tmid = 13/36`, **`clean_grad_steps@tmid = 2`** (`last_step_idx = 17`, ops **`[4, 0, 4]`** — Op #2 had **0 gradient updates** by `t_mid` despite 3 arriving observations!).
  - `Seed 43725` `m26_pure_so4_check`: `init_th = [-0.0999, -0.2835, 0.0675]`; `F(0) = 0.000308 -> F(80) = 0.019068 -> F(200) = 0.019068` (62× growth to exact fixed-radius global max `< 0.05`!).
- **Part B — `D1` `NoM26` Hyperparameter & Analytical-Ceiling Sweep (`seeds 43711–43715`, `chiral_su2L`):**

| Variant (`seeds 43711–43715`, preregistered `chiral_su2L`) | Comp Acc | Dual Joint | Clean `OpFro` |
|---|---:|---:|---:|
| **`FullWithM26` (locked `eta_s=0.40, eta_m26=0.22`)** | **`0.9500`** | **`0.8521`** | **`1.4447`** |
| `NoM26` (`0.5x`: `eta_s = 0.20`) | `0.4167` | `0.5854` | `2.1601` |
| `NoM26` (`1.0x`: locked `eta_s = 0.40`) | `0.7875` | `0.7708` | `2.0460` |
| `NoM26` (`2.0x`: `eta_s = 0.80`) | `0.8083` | `0.7812` | `2.0714` |
| `NoM26` (`4.0x`: `eta_s = 1.60`) | `0.8292` | `0.7917` | `2.0638` |
| `NoM26` (`stride=1, inner=4, flush=10`, converged Riem) | `0.8333` | `0.7937` | `2.0547` |
| `NoM26` (`ridge=1.00, inner=4, flush=10`) | `0.8583` | `0.8063` | `1.9381` |
| **`NoM26` Exact Block-`SO(4)` Polar Procrustes Ceiling** | **`0.8583`** | **`0.8063`** | **`1.8887`** |

  - `FullWithM26` genuinely beats even the exact `NoM26` block-`SO(4)` Polar Procrustes analytical ceiling on `chiral_su2L` (`+0.0458` Dual, `-0.4440` OpFro), while `~44%` of the locked `+0.0812` gap (`0.7708 -> 0.8063`) is `NoM26` under-convergence/ridge choice.
- **Part C — Inductive-Bias Stress Test (Non-Chiral / Mixed / Unequal `SO(4)^16` World Operators, `seeds 43711–43715`):**

| World Operator Geometry (`SO(4)^16`, matched `||Om_b||_F`) | `FullWithM26` (Comp / Dual / Fro) | `NoM26` Locked (Comp / Dual / Fro) | `Δ(With − No_locked)` Dual / Fro | `NoM26` Tuned (Comp / Dual / Fro) | `Δ(With − No_tuned)` Dual |
|---|---|---|---|---|---|
| `chiral_su2L` *(preregistered `S6-1`)* | `0.9500 / 0.8521 / 1.4447` | `0.7875 / 0.7708 / 2.0460` | `+0.0812 / -0.6013` | `0.8333 / 0.7937 / 2.0548` | **`+0.0584`** |
| `unequal_su2L` *(chiral, `[0.45, 1.05, 1.65]`)* | `0.2375 / 0.5010 / 1.6301` | `0.1750 / 0.4698 / 2.1124` | `+0.0312 / -0.4823` | `0.2500 / 0.5073 / 1.9795` | **`-0.0063`** |
| **`mixed_chiral`** *(`(su(2)_L + su(2)_R)/√2`)* | `0.8083 / 0.7813 / 2.0835` | **`0.8750 / 0.8146 / 2.0448`** | **`-0.0333 / +0.0387`** | **`0.9333 / 0.8438 / 2.0040`** | **`-0.0625`** |
| **`generic_so4`** *(random skew `so(4)`)* | `0.7208 / 0.7375 / 2.2462` | **`0.7750 / 0.7646 / 2.0463`** | **`-0.0271 / +0.1999`** | **`0.8542 / 0.8042 / 2.0604`** | **`-0.0667`** |

  - **Key Proof:** Module 26 is **strictly a matched `su(2)_L` chiral-algebra denoiser**; whenever true `SO(4)^16` operators are non-chiral or generic, `eta_m26 = 0.22` **degrades both accuracy and Frobenius error**!

### Probe 2 — `S6-2` Wave 20 Lockstep Hybrid Stress Tests on REAL `exp_next_15` (`probe2_s62_wave20_lockstep.py`, `probe2b_s62_split_jitter_fixed.py`)
- **Zero Test-Fold Leakage Verified:** `n_train = 270`, `n_test = 180`, `overlap = 0`; all `3` donors' `traces_train` have `0` overlap with `test_ids`; all lockstep/soft-gate weights are computed strictly from `dp_tr` without peeking at `dp_ev`.
- **Adversarial Stress Matrix (ALL `20` Fresh Folds, `180` Test Problems, Live `C0`):**

| Adversarial Scenario (`n = 20` folds, `180` real problems) | `S6_Wave20` | `SoftHybrid` | `Equal` | Byz Zeroed | Hon Crushed | Key Mechanism (`dom0 fold0`) |
|---|---:|---:|---:|---:|---:|---|
| `n_byz = 3`, `b = 0.60 / 0.70 / 0.85` *(in-grid)* | **`0.7167`** | `0.1944 / 0.1389 / 0.1278` | `0.1222–0.1278` | `20/20` | `0/20` | `L_min = 0.864 / 0.700 / 0.390 > 0.22` |
| **`n_byz = 2`, `b = 0.85`** | **`0.1389`** | `0.1278` | `0.1278` | **`0/20`** | `0/20` | **`L_min = 0.198 < 0.22` (`g_lock = 1.0`)!** |
| **`n_byz = 1`, `b = 0.60 / 0.70 / 0.85`** | **`0.5389 / 0.5000 / 0.4111`** | same | `0.47–0.32` | **`0/20`** | `0/20` | Lone Byz has `L_ex = 0.000` (`g_lock = 1.0`) |
| **`Split 3 Byz (2+1)`, `b = 0.70`** | **`0.4833`** | `0.1611` | `0.1222` | **`0/20`** | `0/20` | `2`-clique zeroed (`L=0.38`), lone Byz passes (`w=0.765`) |
| **`Split 3 Byz (2+1)`, `b = 0.85`** | **`0.1333`** | `0.1278` | `0.1278` | **`0/20`** | `0/20` | **`L_ex = [0.217, 0.217, 0.0]` -> ALL 3 pass (`g=1.0`)!** |
| **`Split 4 Byz (2+2)`, `b = 0.85`** | **`0.1278`** | `0.1222` | `0.1167` | **`0/20`** | `0/20` | Both `2`-cliques `L_ex = 0.217–0.232` -> bypasses! |
| **`Split 3 Byz (1+1+1)`, `b = 0.70 / 0.85`** | **`0.2667 / 0.2111`** | same | `0.18 / 0.19` | **`0/20`** | `0/20` | Independent Byz have `L_ex = 0.000` |
| `Split 6 Byz (3+3)`, `b = 0.70 / 0.85` | **`0.7167 / 0.7167`** | `0.07 / 0.14` | `0.09 / 0.14` | `20/20` | `0/20` | `3`-cliques still caught (`L_min = 0.694 / 0.374`) |
| `Jittered 3 Byz (b=0.70, shared=0.60/0.75)` | **`0.7167 / 0.7167`** | `0.53 / 0.41` | `0.12 / 0.09` | `20/20` | `0/20` | Caught (`L_min = 0.352 / 0.700`) |
| **`Jittered 3 Byz (b=0.70, shared=0.50)`** | **`0.6444`** | `0.6000` | `0.1667` | **`0/20`** | `0/20` | **`L_ex = [0.213, 0.218, 0.141]` -> ALL 3 pass!** |
| **`Honest +1 sibling of Phi-4 (agree=0.70..1.00)`** | **`0.6722`** | **`0.7167–0.6944`** | `0.6944` | — | **`20/20`** | **`g_lock = 0.000` on BOTH real Phi-4 & sibling (`L=0.52..0.59`)!** |
| **`Honest +1 sibling of Qwen3 (agree=0.55)`** | **`0.6000`** | **`0.7167`** | `0.6889` | — | **`20/20`** | **`g_lock = 0.000` on BOTH real Qwen3 & sibling (`L=0.40`, `-0.1167` acc)!** |
| **`Honest +1 sibling of Qwen3 (agree=0.90/1.00)`** | **`0.6278 / 0.6278`** | **`0.6722 / 0.6778`** | `0.6722` | — | **`20/20`** | **`g_lock = 0.000` on BOTH Qwen3 & sibling (`L=0.37`)!** |

- **`D6` Audit:** Confirmed `d437_probes.py:1479–1492` genuinely calls `estimate_wave20_grounded_lockstep_precision` (NOT `power = 4.0`). Seed `43713` (`0.78125`) traced to exact accidental honest-anchor matches: anchor 1 (`op=3, src=12 -> 21`) matched `wp1` AND anchor 2 (`op=1, src=12 -> 6`) matched `wp2`, yielding `G_wp1 = G_wp2 = 0.50 -> w = 0.7071` each (`1.4142 > w_clean = 0.8660`).

### Probe 3 — `S6-3` Continuous-Time `ContHbarOsc_SatCap` & Crowding Edge Cases (`probe3_s63_cont_hbar_osc.py`)
- **Genuine Continuous-Time ODE & Zero Mode-Cheating Verified:** `d437_body.py:277–278` integrates exact exponential relaxation `h_new = h_tgt + (h_bar - h_tgt) * exp(-kappa * dt_step)` (`kappa = 0.18`), using pure bank occupancy `rho_occ = self.n_in_use() / self.M` with zero task/gap label leakage.
- **Dead-Parameter Proof (`[M4]`):** Across `h_match_ema ∈ {0.0, 0.50, 0.80, 0.96, 1.07, 10.0}`, `rho ∈ [0..1]`, `bg ∈ [0.70..1.10]`, `max |dh| = 0.000e+00`, `max |dcap| = 0.000e+00` because `h_cap_min == h_cap_crowd_max == 0.85`.
- **Live `OldGap Probe E` Comparison vs `Uncond_OldGap` Ceiling (ALL `20` Fresh Seeds):**
  - `S6 RestingGap ContHbarOsc`: `0.996875 ± 0.006412` (`min = 0.9844`)
  - **`S6 OldGap ContHbarOsc`**: **`0.897917 ± 0.029190`** (`min = 0.8438`, `n_act = 62.70`) — zero collapses!
  - `d436 OldGap SmoothDamped`: `0.855729 ± 0.141451` (`min = 0.2656` collapse on seed `43724`, `n_act = 60.20`)
  - `Uncond_OldGap (S6 EMA, no cap)`: `0.903125 ± 0.028397` (`min = 0.8438`, `n_act = 63.10`)
  - `Uncond_OldGap (d434 S3Body)`: `0.913021 ± 0.027042` (`min = 0.8698`)
  - Paired `S6_OldGap − Uncond_OldGap (S6 EMA)` = **`-0.005208`** (`2/14/4`) — within `0.5%` of the unconstrained ceiling!
- **Crowding Transition Stress Probe (`seeds 43711–43715`):**
  - Tight 1:1 capacity `M ∈ {16, 32, 48, 64, 96}`: **smooth, zero collapse** (`RestingGap` Top-1 = `0.9708–0.9938`, `mean_starved = 0.00–0.20`; `OldGap` Top-1 = `0.9656–0.9812`, `mean_starved = 0.00–0.40`).
  - Intermediate occupancy `rho ∈ {0.38, 0.50, 0.62, 0.75, 0.88, 1.00}` (`M = 64`): **zero brittle cliff** (`RestingGap` Top-1 `0.9777–1.0000`, `OldGap` Top-1 `0.9679–0.9984`, `starved = 0.00` for all `rho <= 0.88`).
- **Historical `43428` Dual-Gap Cure Independently Verified:** `d434_old_gap_uncond` = `7` starved (`0.902344`) -> `d437_old_gap_cont_osc` = **`0` starved (`0.996094`)** AND `d437_resting_gap_cont_osc` = **`0` starved (`1.000000`)**.

### Probe 4 — `S6-4` Strictly Causal Streaming `Probe B` Lag-128 (`probe4_s64_causal_probe_b.py`)
- **Independent 200-Cut Future-Tail Causality Test (`seeds 43711–43715`, cuts `1..40`, adversarial mixed op+filler `+50`-token future tails):**
  - **GLOBAL MAX STATE DIFF = `0.000000e+00`** across all `200/200` cuts, with **bit-exact `to_bytes()` equality** (`True` on `200/200`).
- **Comparator Fairness (`D10`, `D11`):** Verified on seed `43711` Lag-128: `Factored 12+12` and `Unfac M=24 NoGate` (both `leak = 0.30` and `leak = 0.00`) execute identical `4` fact writes, `127` filler writes, and `8` live transport steps (zero hidden handicap); `Unfac M=24 OracleWriteGate` (`D11`) skips all `127` filler writes (`fill_w = 0`, `in_use = 4`), confirming the dual-task trade-off.

### Probe 5 — `S6-5` Clean Exact-`g1_eff` `D13` Settling & PTB Look #3 Attribution (`probe5_s65_ptb_and_d13.py`)
- **Clean `D13` Verification:** Independent recomputation confirms `bg ∈ [-0.0820, -0.0230]` (strictly `< 0`, zero positive background dump), `max |Δg1_eff| = 4.441e-15` (theoretical) / `7.105e-15` (empirical), `g1 - g2` shrinks strictly monotonically (`6.184 -> 0.973`), and `g_bg` decreases (`+0.472 -> +0.388`, acting *against* artificial slowing). **`d436 m1` is cleanly closed.**
- **PTB Look #3 Forensic Attribution (`20` chunks + live static-`h_bar` control on chunks `0..4`):**
  - Across `20` chunks: `corr(D12, Δlit) = +0.5815` (`S6` fires `15.54%` at `mean_query_hbar = 0.7882` vs `S0_NoCC_Sym` `13.45%` at `0.8206`); `S6 vs BlindFixedBg = +0.000007` (`11/0/9`, `p = 0.4805`); `RestingGap vs OldGap = +0.000012` (`8/0/12`, `p = 0.9854`). Seed `43726` (chunk 15) `D12` loss (`-0.000280`) is a benign document-level noise fluctuation (`14.33%` vs `13.30%` lit).
  - **Live Control (chunks `0..4`, seeds `43711–43715`):**
    - `no_osc`: `4.920775`
    - `s6_cont_osc`: `4.919395` (`+0.001380` vs `no_osc`, `lit = 16.89%`)
    - **`static_h_bar = 0.788` (NO oscillator homeostasis!)**: **`4.919400`** (`+0.001376` vs `no_osc`, **`99.7%` identical to `ContHbarOsc`**, `Δ = -0.000005`, `lit = 16.93%`)
    - **`static_h_bar = 0.720`**: **`4.919322`** (`+0.001453` vs `no_osc`, **beats `ContHbarOsc` by `+0.000072`**, `lit = 19.19%`)
  - Proves `D12` (`+0.000215`) is primarily a lower-threshold firing-rate effect, not dynamic `ContHbarOsc` tracking (`[m1]`).

### Probe 6 — `S6-6` Scale-Free Multi-Scale Discovery Guard Out-of-Grid Stress (`probe6_s66_discovery_guard.py`)
- **Code Audit (`d437_discovery.py:128–338`):** Confirmed zero division by global `sd_coh`, zero peeking at `n_ops` or ground-truth angle scales; pure lower-bulk order-statistic ratios (`bg_min_frac = 0.55`, `jump_z_thresh = 4.5`, `gap_vs_inner_min = 2.2`).
- **Out-of-Grid Live Stress Results (`10` fresh seeds each, `n_toks = 40`):**
  - **(a) Smooth Continuous Drift Ramps (`7/7` regimes):** **`0/10` FP seeds (`0` total FPs)** across linear `[0.05..0.55]`, linear `[0.05..1.50]`, sinusoidal (`0.30±0.25`, `0.50±0.45`), quadratic, cubic, and exponential ramps — plus `Half-Normal(0.35)` (`0/10` FP).
  - **(b) Heavy-Tailed `n_ops = 0` Nulls (VULNERABLE):**
    - `Half-Student-t(df=3, scale=0.25)`: **`4/10` FP seeds (`5` FPs)**
    - `Half-Student-t(df=2, scale=0.20)`: **`9/10` FP seeds (`25` FPs, max `11`/seed)**
    - `Pareto(a=2.0) * 0.20`: **`9/10` FP seeds (`57` FPs, max `10`/seed)**
    - `Exponential(scale=0.35)`: **`2/10` FP seeds (`4` FPs)**; `Lognormal(-1.5, 0.8)`: `1/10` (`2` FPs).
  - **(c) Hard `bg_min_frac = 0.55` Knife-Edge Cliff:**
    - `20@0.10 + 20@0.60 (50/50)`: `0/10` FP (`OpF1 = 1.0000`) -> **`22@0.10 + 18@0.60 (55/45)`**: **`10/10` FP (`180` FPs, `OpF1 = 0.0000`)**! Every 2-cluster null split from `55/45` through `95/5` (and `70/30`, `80/20` at `0.00+0.35`) fails on **`10/10` seeds**!
    - Real active operators: `18 Haar ops + 22 fillers (45% ops)` -> `OpF1 = 1.0000` (`0` FN) -> **`20 Haar ops + 20 fillers (50% ops)`**: **`OpF1 = 0.0000` (`200` FNs, 100% miss!)**; `25/15 (62% ops)` -> `OpF1 = 0.0000` (`250` FNs).
  - **(d) Small-Angle Detection Floor (`6` ops, `40` fillers, `sigma_f = 0.14`):** `theta <= 0.15` fails (`OpF1 = 0.0000`); `fill=0.00/op=0.20` = `0.9000`; `fill=0.05/op=0.20` = `1.0000`; `fill=0.15/op=0.25` = `1.0000`; `fill=0.25/op=0.35` = `1.0000`.
  - **(e) Isolated `Probe E` Subprocess Verification (`seed 43711`):** `wt2_empty = True`, `ptb_empty = True`, `top1 = 1.0`, `old_top1 = 0.859375` (exact match).

---

## 4. Itemized Findings (`B#`, `M#`, `m#`) & Required Remediation Path

| ID | Severity | Location (`file:line`) | Exact Failure Mechanism & Live Numerical Proof | Required Action (`REPORT_ADDENDUM.md` vs Stage `S7`) |
|---|---|---|---|---|
| **`[M1]`** | **Major** | `d437_probes.py:579–588`, `d437_body.py:1885–1899` | **Chiral-`su(2)_L` Inductive-Bias Reversal & Global-Stride Bug (`S6-1`):** Synthetic world ops are hand-constructed as equal-angle orthogonal `su(2)_L` triples (exact maximizer of Module 26 `C_G(Om)`). On `mixed_chiral` (`(su(2)_L+su(2)_R)/√2`) and `generic_so4`, `FullWithM26` **reverses sign** (`-0.0333` / `-0.0271` Dual vs locked `NoM26`; **`-0.0625` / `-0.0667` Dual** vs tuned `NoM26`, `OpFro` worsens `+0.0387` / `+0.1999`), and `~44%` of locked `chiral_su2L` `D1` is `NoM26` step/ridge under-convergence. Additionally, `wire.online_obs_seen % 3 == 0` uses a global cross-sector counter, starving the clean sector to `2` gradient steps before `t_mid` on `3/20` seeds (`43712, 43724, 43729`; `0` updates for Op #2 on `43729`). | **Now (`REPORT_ADDENDUM.md`):** Run read-only full-`n = 20` diagnostic quantifying `NoM26` converged/polar ceiling, `generic_so4`/`mixed_chiral` reversal, and clean-sector step starvation; explicitly scope `D1` as a chiral-`su(2)_L` fiber prior. **Stage `S7`:** Switch to per-sector stride + pre-checkpoint flush; design/test non-chiral or data-gated gauge regularization. |
| **`[M2]`** | **Major** | `d437_discovery.py:476–491`, `d437_probes.py:1195–1196, 1465–1466, 1535–1572` | **Wave 20 Lockstep Honest-Sibling Crush, Split/Small-Clique Bypass & Tautological Constant Gate (`S6-2`):** (1) Adding `+1` honest sibling (`Phi-4-mini` `agree=0.70..1.00`, `Qwen3-4B` `agree=0.40..1.00`) crushes BOTH honest donors (`g_lock=0.000`) on **`20/20` folds** (`Qwen3 agree=0.55`: **`0.6000` vs `SoftHybrid 0.7167`**). (2) `0/20` Byzantine zeroing on `2`-Byz `b=0.85` (`0.1389`), `1`-Byz (`0.4111–0.5389`), `Split 2+1` `b=0.85` (`0.1333`), `Split 2+2` `b=0.85` (`0.1278`), `Split 1+1+1` (`0.2111–0.2667`), and `50%`-jittered `3`-Byz (`0.6444`). (3) Seed `43713` `D6` miss (`0.78125`) from double honest-anchor collision (`G_wp1=G_wp2=0.50`). (4) Gate `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` is a **100% tautological constant-arithmetic check** (`eps=0.70, gamma=0.22`) falsely documented as `"live in C0!"`. | **Now (`REPORT_ADDENDUM.md`):** Document full-`20`-fold honest-sibling FP and split/2-donor bypass tables; formally retract the `"live in C0!"` / non-tautological claim for `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` (effective non-tautological gates = `62/65`). **Stage `S7`:** Replace constant-arithmetic gate with genuine live-`C0` `m=5 vs m=4` empirical probe; explore pairwise/anchor-calibrated anti-collusion that tolerates honest model families. |
| **`[M3]`** | **Major** | `d437_discovery.py:248–283`, `REPORT.md:51, 234, 251` | **`d436 M4` Overclaimed as `CLOSED` — Hard `bg_min_frac = 0.55` Cliff & Heavy-Tailed Null FPs (`S6-6`):** `"bimodal 50/50 FPs = 0"` is a pure `k_min = ceil(0.55*n)-1` cliff artifact: `22/18 (55/45)` through `38/2 (95/5)` fail **`10/10` seeds (`100%` FP)**, while real active operators at `>= 50%` of vocab (`20/20`) fail **`100%` FN (`OpF1 = 0.0000`)**. Heavy-tailed unimodal nulls trigger high FPs: `Half-Student-t(df=3)` (`4/10` seeds), `Half-Student-t(df=2)` (`9/10`, `25` FPs), `Pareto(a=2.0)` (`9/10`, `57` FPs). | **Now (`REPORT_ADDENDUM.md`):** Formally **downgrade `d436 M4` from `CLOSED` to `SCOPED / PARTIAL`** with full-`n = 20` read-only cliff + heavy-tail stress receipts. **Stage `S7`:** Replace fixed `bg_min_frac = 0.55` scan with cardinality-aware / tail-robust spectral separation. |
| **`[M4]`** | **Major** | `d437_body.py:36–38, 108–109, 269–274, 1610–1613`, `REPORT.md:24` | **Dead-Parameter Degeneration in `cont_hbar_osc_sat_cap_step` (`S6-3`):** Because `h_cap_min = 0.85` and `h_cap_crowd_max = 0.85` are identical in `S6BodyConfig`, `clamp(h_match_ema - h_match_delta_safe, 0.85, 0.85) ≡ 0.85` identically (`dh = 0.000e+00`, `dcap = 0.000e+00` for `h_match_ema ∈ [0.0..10.0]`). The advertised `h_match_ema` / `h_match_delta_safe = 0.11` / `h_match_ema_beta = 0.35` adaptive safety-margin mechanism is **100% dead code** (actual active law is a fixed `[0.88 -> 0.85]` occupancy smoothstep + continuous ODE). | **Now (`REPORT_ADDENDUM.md`):** Explicitly disclose that `h_match_ema` / `h_match_delta_safe` are inactive under locked defaults and qualify `d436 M3` as cured by the occupancy-switched `[0.88 -> 0.85]` continuous ODE (plus include full-`n = 20` `Uncond_OldGap = 0.9031` comparison). **Stage `S7`:** Either widen `[h_cap_min, h_cap_crowd_max]` so `h_match_ema` is causally active or remove the dead EMA state/params. |
| **`[m1]`** | Minor | `d437_probes.py:2380–2531`, `REPORT.md:178–198` | **PTB Look #3 `D12` Driven by Static Firing Rate:** On PTB chunks `0..4`, static constant `h_bar = 0.788` (`4.919400`) reproduces `99.7%` of `ContHbarOsc` (`4.919395`, `Δ = -0.000005`), and static `h_bar = 0.720` (`4.919322`) **beats `ContHbarOsc` by `+0.000072`** (`corr(D12, Δlit) = +0.5815`). `S6 vs BlindFixedBg` (`p = 0.4805`) and `RestingGap vs OldGap` (`p = 0.9854`, `8/0/12`) remain null; live oscillator accounts for `3.7%–5.0%` of total geometric NLL gain with `0.000000` Top-1 Δ. | **Now (`REPORT_ADDENDUM.md`):** Disclose full-`20`-chunk static-`h_bar` control so `D12` is not attributed to dynamic `ContHbarOsc` homeostasis. **Stage `S7`:** Test dynamic homeostasis on corpora/regimes where threshold adaptation outperforms static `h_bar`. |
| **`[m2]`** | Minor | `d437_probes.py:691–701, 1154` | **Scale-Unnormalized `F_final > F_init + 0.05` Gate Bug (`seed 43725`):** `solve_unified_metriplectic_ascent` preserves initial generator radii; seed `43725` drew tiny `init_th = [-0.0999, -0.2835, 0.0675]` whose theoretical `F_max ∝ th^4` is `0.019068 < 0.05` (`F(80) == F(200) == 0.019068`, a 62× rise to exact constrained optimum!). | **Now (`REPORT_ADDENDUM.md`):** Document seed `43725` fixed-radius scale diagnosis (`F_hat` reached optimum). **Stage `S7`:** Gate scale-invariant `F_hat = F / trG^2` or normalize initial generator radii. |
| **`[m3]`** | Minor | `run_d437.py:775`, `d437_probes.py:1983`, `REPORT.md:123–124, 135` | **`Max h_bar = 0.0000` Missing-Key Telemetry Artifact on `S0` Arms:** `LivingMindS0Body.audit_stats()` omits `max_h_bar_seen`, so `audit.get("max_h_bar_seen", 0.0)` prints `0.0000` for `S0` in `Probe A` and `Tight M = 64` even though `S0` actually operates around `h_bar ≈ 0.81–0.82` (as seen in PTB). | **Now (`REPORT_ADDENDUM.md`):** Log footnote clarifying `0.0000` is N/A (`LivingMindS0Body` telemetry gap). **Stage `S7`:** Track `max_h_bar_seen` on `RestingGapS0Body` or print `—`. |
| **`[m4]`** | Minor | `d437_probes.py:541, 1182, 1196, 1691, 2049, 2745` | **Semantic Docstring Drift Outside Numeric Parity CI Gate:** `audit_docstring_hyperparam_parity()` catches numeric drift (`57` citations + `15` defaults) cleanly, but does not audit semantic claims (`"live in C0!"` at L1196, unconditional `"Closes d436 M1–M4"` headers). | **Now (`REPORT_ADDENDUM.md`):** Note semantic docstring errata (read-only; do not edit locked `.py` files). **Stage `S7`:** Keep docstrings strictly descriptive (no pre-confirmatory `"Closes"` claims). |

---

## 5. Exact Audited Closure Table for `d436 M1–M4 / m1, m3, m4`

| `d436` Finding | `REPORT.md` Claim | **Audited R1 Status** | Ruling vs `REPORT.md` | Exact Forensic & Live-Probe Justification |
|---|---|---|---|---|
| **`d436 M1`** (`S6-1` Online + M26) | `PARTIAL` | **`PARTIAL`** | Confirmed (further scoped by `[M1]`) | True 1-body in-episode adaptation & non-passive `wire.live_om_a` transport genuinely verified (`S6-1 = +0.3266`, `20/0/0`), **but** `17/20` monotonic gate (`43712, 43724, 43729` starved by global-modulo stride bug), `19/20` M26 curvature gate (`43725` radius trap), and `D1` (`+0.0849`) is a matched chiral-`su(2)_L` prior that **reverses sign** on `mixed_chiral` (`-0.0333`/`-0.0625` Dual) and `generic_so4` (`-0.0271`/`-0.0667` Dual). |
| **`d436 M2`** (`S6-2` Wave 20 Lockstep) | `PARTIAL` | **`PARTIAL`** | Confirmed (further scoped by `[M2]`) | Clean `exp_next_15` (`0.7167`, `min g_lock = 1.0000`) & 3-Byz colluding sweep `b = 0.35..0.85` (`20/20`) verified, **but** `20/20` honest-sibling FP crush (`0.6000` vs `0.7167` at `agree=0.55`), `0/20` zeroing on `2`-Byz `b=0.85` (`0.1389`), `Split 2+1`/`2+2`/`1+1+1`, and `50%`-jittered Byz, `19/20` `D6` (`43713` anchor collision), and tautological constant `eps=0.70` gate. |
| **`d436 M3`** (`S6-3`/`S6-6` `OldGap` Cure) | `CLOSED` | **`CLOSED (QUALIFIED)`** | Qualified (`[M4]` dead-param disclosure) | Empirically cures `OldGap Probe E` (`0.8979 ± 0.0292`, min `0.8438`, within `-0.0052` of `Uncond_OldGap = 0.9031`, eliminating `d436`'s `0.2656` collapse), cures `43428` (`7 -> 0` both gaps), smooth across `M = 16..96` & `rho = 0.38..1.00`; **qualified** because `h_cap_min == h_cap_crowd_max == 0.85` renders `h_match_ema` / `h_match_delta_safe` dead (`dh = 0.000e+00`) — the working mechanism is strictly the occupancy-switched `[0.88 -> 0.85]` continuous-time ODE. |
| **`d436 M4`** (`S6-6` Discovery Guard) | `CLOSED` | **`SCOPED / PARTIAL`** | **DOWNGRADED (`CLOSED -> SCOPED / PARTIAL`)** | Strong gain on `D15` (`1.0000` vs `0.1500`), `0` FP on all `13` clean nulls and `7` smooth continuous ramps, **but** `50/50` bimodal pass is a `bg_min_frac = 0.55` cliff artifact (`55/45..95/5` fail `10/10` FP; `>= 50%` active ops fail `100%` FN), and heavy-tailed nulls (`Student-t df=2/3`, `Pareto`) suffer `40%–90%` seed FP rates. |
| **`d436 m1`** (`S6-5` Clean `D13`) | `CLOSED` | **`CLOSED`** | Confirmed | Exact quadratic zero-positive-bg-dump verified (`bg < 0` all 6 points, `max |Δg1_eff| = 4.441e-15` / `7.105e-15`, `g_bg` decreases monotonically, `strictly_monotonic_all_6 = True`, span `+3.1895` ticks). |
| **`d436 m3`** (`S6-4` Causal `Probe B`) | `CLOSED` | **`CLOSED`** | Confirmed | Independent `200`-cut adversarial future-tail causality test (`seeds 43711–43715`, cuts `1..40`) = exact `0.000000e+00` & byte-exact `to_bytes()`; `4` distinct entities (`replace=False`), explicit `z_swapped` decoy (`0.00%` swap error), fair `D10`/`D11` comparators. |
| **`d436 m4`** (Parity CI & `D6` Gating) | `CLOSED` | **`CLOSED (QUALIFIED)`** | Qualified (`[m4]` semantic prose note) | Automated numeric docstring (`57`) + signature (`15`) parity gate is genuinely non-tautological (`0` mismatches) and `D6` genuinely uses S6 Wave 20 gating (not `power = 4.0`); qualified for remaining semantic prose drift (`d437_probes.py:1196` `"live in C0!"`, unconditional `"Closes"` headers). |
