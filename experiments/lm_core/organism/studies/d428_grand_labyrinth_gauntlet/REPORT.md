# Stage 8 (`d428_grand_labyrinth_gauntlet`) — Grand Procedural Labyrinth Gauntlet Report

**Overall Verdict:** PARTIAL / MIXED (`4/6` Holm-Bonferroni confirmed: `GL3`, `GL4`, `GL5`, `GL6` CONFIRMED; `GL1`, `GL2` NOT_CONFIRMED; ALL deterministic invariants, `py == pyO` parity & `12/12` `PREREG_LOCK` hashes PASS)  
**Fresh Disjoint Cohort:** `n = 20` seeds (`42811..42830`), runtime `622.9s` (`--workers 3`)  
**PREREG_LOCK SHA-256:** `8e0986ddca0c2b6f1eb66a7b8349c39f92d527e01b656d4f9f6227312086333f` (`12/12` locked files **ALL MATCH**)  
**Bit-Exact `python3 == python3 -O` Parity (seed `42811`):** `identical=True`, `pooled_exact=True`, SHA-256 `b283c5635396b17c...`  
**Pure-Physics & Seed-Disjointness Audit:** `clean=True` (0 AI/ML, 0 discrete graph search/BFS/DFS/A*, 0 pickle, 0 bare `assert`, 0 engine task semantics, 0 unused config fields)

> **Provenance Note on Report Rendering:** Locked `generate_report.py` built and saved `audit_extract.json` and verified `12/12` `PREREG_LOCK.json` hashes, then hit a schema-type bug on line 252 (`d426_sc.items()` on a list of scenario dicts). To keep every file listed in `PREREG_LOCK.json` strictly immutable (`12/12 ALL MATCH`), `generate_report.py` was left unmodified and `REPORT.md` was rendered read-only via unlocked `render_report_postlock.py`.

---

## 1. Empirical Baseline Motivation: Unmodified `d426` Scaling Stress Diagnostic

Before engineering `d428`, unmodified `d426` (`56x56` atlas, `16D` landmarks, explicit Euler diffusion, `in_wall_contact`-gated `grad_ego I_t`) was benchmarked on Kruskal union-find braided procedural mazes (`artifacts/d426_scaling_stress_diagnostic.json`, 5 seeds × 2 lives per scenario):

| Unmodified `d426` Scenario | Walls | Overall Comp. | Life-2 Comp. | Life-2 Steps | SLAM Mean / Max | Doorways Pinched (`0` open) | Doorways `< 3` Open | Mean Open Cells | `psi` Washout | `grad_ego I_t` Muted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `rand_7x7_braided` | 34 | 100.0% | 100.0% | 194.4 | 0.088 / 0.301 | 4.54% | 67.13% | 2.245 | 1/5 (med `6.35e-10`) | 95.60% |
| `rand_8x8_braided` | 48 | 30.0% | 40.0% | 684.0 | 0.491 / 3.630 | 19.00% | 69.27% | 1.845 | 3/5 (med `4.70e-16`) | 97.96% |
| `rand_10x10_grand_braided` | 78 | 10.0% | 20.0% | 1051.8 | 0.911 / 3.757 | 21.64% | 66.33% | 1.747 | 3/5 (med `1.03e-15`) | 99.33% |
| `rand_8x8_multidoor_causal_quest` | 49 | 70.0% | 80.0% | 638.6 | 0.304 / 4.013 | 13.75% | 66.03% | 2.093 | 2/5 (med `1.77e-09`) | 98.31% |

**Direct `d428` Scaling Remediation Measured on Fresh `n = 20` Cohort:**
- **`10x10` (~78-wall) Conductance Doorway Openness (`88x88`, `dx = 0.045`):** `0` pinched doorways (`0.00%` vs `d426` `21.64%`), `0` doorways `< 3` open (`0.00%` vs `d426` `66.33%`), mean open cells = `3.45` (vs `d426` `1.747`).
- **`10x10` Zero-GPS `52D` Orthonormal Oscillator SLAM (`GL3` Intact vs DeadReckon):** post-discovery completion `57.5%` (vs `d426` `20.0%` and `DeadReckon` `5.0%`), SLAM drift mean/max = `0.1297 / 0.5828` (vs `d426` `0.911 / 3.757` and `DeadReckon` `1.1455 / 4.0604`).
- **Corridor-Unblocked `116D` Forgetting `grad_ego I_t` (`GL4`):** engaged on `39.0%` of act ticks in `(1,+0.55)` and `51.0%` in `(1,0)` (vs `d426` muted `95.60%–99.33%`).
- **Active Zero-Dead-Array State (`_persisted_arrays_dict`):** exact `15` dynamically counted active arrays (`I_field` removed).

---

## 2. Primary Confirmatory Results (`GL1–GL6`, Holm-Bonferroni `m = 6`, `alpha = 0.05`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Design Type | Mean Diff | 95% Student-t CI | W / T / L | Exact DP Wilcoxon `p` | Holm `p_adj` | Sign-Flip `p` | LOO Dir | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| **GL1** | `GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive` | `single_factor` | +0.3508 | [-0.5625, +1.2640] | 10/3/7 | `0.352875` (`46252/131072`) | `0.705750` | `0.431854` | YES | **NOT_CONFIRMED** |
| **GL2** | `GL2_8x8_CausalQuest_Coupled_vs_NoPortalSymR3` | `single_factor` | +0.1559 | [-0.2419, +0.5537] | 9/2/9 | `0.468292` (`122760/262144`) | `0.705750` | `0.384453` | YES | **NOT_CONFIRMED** |
| **GL3** | `GL3_10x10_GrandGauntlet_SLAM_vs_DeadReckon` | `single_factor` | +1.0353 | [+0.5828, +1.4878] | 13/6/1 | `0.000244` (`4/16384`) | `0.000977` | `0.000244` | YES | **CONFIRMED** |
| **GL4** | `GL4_8x8_BranchingMaze_GradSM_FactorialMain` | `single_factor_2x2_factorial` | +9.1250 | [+5.6650, +12.5850] | 18/0/2 | `4.768e-05` (`50/1048576`) | `0.000238` | `5.150e-05` | YES | **CONFIRMED** |
| **GL5** | `GL5_8x8_TolmanRewiring_LiveMap_vs_FrozenMap` | `single_factor` | +1.7058 | [+1.2359, +2.1758] | 20/0/0 | `1.907e-06` (`2/1048576`) | `1.144e-05` | `1.910e-06` | YES | **CONFIRMED** |
| **GL6** | `GL6_8x8_FullStackSurvival_Intact_vs_Ablated` | `full_stack_integration_plus_single_factor_secondary` | +0.7321 | [+0.3011, +1.1632] | 15/0/5 | `0.002235` (`2344/1048576`) | `0.006706` | `0.002731` | YES | **CONFIRMED** |

### Per-Rung Arm Means (Fresh `n = 20` Procedural Random Mazes)

- **GL1 (`rat_labyrinth_8x8` Habit Pruning — `NOT_CONFIRMED`):** `Intact_SharedPool` eff=`2.6511` (steps=`148.7`, old-goal=`16.2%`, `||W_seq||_F=4.00`) vs `FlatAdditive` eff=`2.3004` (steps=`164.5`, old-goal=`21.2%`, `||W_seq||_F=6.30`). Directionally positive (`+0.3508`, `10/3/7`) but non-significant (`p = 0.3529`, `p_adj = 0.7058`).
- **GL2 (`causal_quest_8x8` Noisy Regime + Sym `R3` — `NOT_CONFIRMED`):** `Coupled (alpha=0.18)` score=`1.0491` (floors=`3.05`, min per-tick thermo=`+0.3448`) vs `NoPortal_SymR3` score=`0.8932` (`+0.1559`, `9/2/9`, `p = 0.4683`, `p_adj = 0.7058`). Meanwhile `Unfiltered (alpha=1.00)` collapsed to score=`0.0000` (floors=`6.00`, min per-tick thermo=`-0.7534`, `256` violations across `19/20` seeds).
- **GL3 (`grand_gauntlet_10x10` ~78 Walls — `CONFIRMED`):** `Intact_52D_SLAM` score=`1.1233` (comp=`57.5%`, steps=`329.9`, SLAM=`0.1297/0.5828`) vs `DeadReckon` score=`0.0880` (comp=`5.0%`, SLAM=`1.1455/4.0604`) vs `Wiped` score=`1.0230` (comp=`52.5%`; `S3` `Intact vs Wiped` `+0.1003`, `11/2/7`, `NOT_CONFIRMED`).
- **GL5 (`tolman_rewiring_8x8` Live Plasticity — `CONFIRMED` `20/0/0`):** `Intact_LiveConductance` eff=`2.2268` (steps=`128.0`) vs `FrozenMap_Phase2` eff=`0.5209` (steps=`245.4`) vs `FlatAdditive` eff=`2.0852` (steps=`138.9`).
- **GL6 (`full_stack_survival_8x8` + Sym `R3` — `CONFIRMED` integration):** `Intact_FullStack` composite=`-1.0772` (goals=`1.80`, toxins=`0.85`) vs `Ablated_NullBaseline` composite=`-1.8093` (goals=`1.40`, toxins=`1.85`). Strict single-factor secondary `S7` (`Intact` vs `SingleFactor_IsolatedBank_HeadroomMatched` composite=`-1.4103`, goals=`1.60`) was directionally positive (`+0.3332`, `12/1/7`, `p = 0.1362`, `NOT_CONFIRMED`).

---

## 3. `GL4` Unbundled `2x2` Factorial & Mirror-Parity Decomposition (`branching_deadend_8x8`, Local Sensory Mode)

| Factorial Cell | `grad_ego I_t` | `ChiralRing` Flux `Omega` | Mean Unique Cells (380 steps) | `grad_ego I_t` Engaged | `I_chiral` Range |
|---|---|---:|---:|---:|---:|
| `sm1_ch_pos` | ON | `+0.55` | 24.30 | 39.0% | `[+0.0788, +0.7563]` |
| `sm1_ch_zero` | ON | `0.00` | 17.80 | 51.0% | `[+0.0000, +0.0000]` |
| `sm1_ch_neg` | ON | `-0.55 (mirror)` | 23.10 | 43.4% | `[-0.7544, -0.0819]` |
| `sm0_ch_pos` | OFF | `+0.55` | 13.10 | 0.0% | `[+0.0842, +0.7541]` |
| `sm0_ch_zero` | OFF | `0.00` | 10.75 | 0.0% | `[+0.0000, +0.0000]` |
| `sm0_ch_neg` | OFF | `-0.55 (mirror)` | 13.30 | 0.0% | `[-0.7558, -0.0882]` |

- **Main Effect `grad_ego I_t` (Primary `GL4` — `CONFIRMED`):** `+9.12` cells (simple at `Omega=+0.55`: `+11.20`; simple at `Omega=0`: `+7.05`)
- **Main Effect `ChiralRing` Hall `Omega=+0.55` (`S4` — `CONFIRMED`):** `+4.42` cells (simple at `SM=ON`: `+6.50`; simple at `SM=OFF`: `+2.35`)
- **Mirror-Parity Main Effect `ChiralRing` Hall `Omega=-0.55` (`S5` — `CONFIRMED`):** `+3.92` cells
- **`A x B` Interaction (`SM x Chiral`):** `+4.15` cells (positive synergy between directional novelty and chiral symmetry breaking)

---

## 4. Secondary Mechanistic Contrasts (`S1–S8`, BH-FDR `q = 0.05`)

| Secondary Contrast | Mean Diff | W / T / L | Exact DP Wilcoxon `p` | BH `q` | Verdict |
|---|---:|---:|---:|---:|---|
| `S1_GL1_OldGoalIntrusions_Saved` | +0.0500 | 5/13/2 | `0.609375` | `0.609375` | **NOT_CONFIRMED** |
| `S2_GL2_ThermoFalsification_Alpha018_vs_Alpha100_MinMargin` | +1.1787 | 20/0/0 | `1.907e-06` | `7.629e-06` | **CONFIRMED** |
| `S3_GL3_10x10_SLAM_vs_Wiped` | +0.1003 | 11/2/7 | `0.522614` | `0.597273` | **NOT_CONFIRMED** |
| `S4_GL4_ChiralHall_Pos055_FactorialMain` | +4.4250 | 14/0/6 | `0.005383` | `0.014353` | **CONFIRMED** |
| `S5_GL4_ChiralHall_Neg055_MirrorParityMain` | +3.9250 | 16/0/4 | `0.018679` | `0.037357` | **CONFIRMED** |
| `S6_GL5_TolmanRewiring_LiveMap_vs_FlatAdditive` | +0.1415 | 14/1/5 | `0.060207` | `0.096332` | **NOT_CONFIRMED** |
| `S7_GL6_SingleFactor_SharedPool_vs_IsolatedHeadroomMatched` | +0.3332 | 12/1/7 | `0.136215` | `0.181620` | **NOT_CONFIRMED** |
| `S8_GL3_10x10_SLAM_DriftReduction` | +1.0158 | 20/0/0 | `1.907e-06` | `7.629e-06` | **CONFIRMED** |

---

## 5. Deterministic Physical & Mathematical Invariant Ledger

| Invariant | Measured Value | Gate | Status |
|---|---:|---|---|
| Zero-(x,y)-GPS Egocentric Obs & Sanitized Cons | `True` | `True` every tick | PASS |
| Continuous Swept Wall Crossings | `0` (`443,204` ticks, `571,476` legs) | `0` | PASS |
| Ostrowski-Reich SOR Lyapunov Violations | `0` / `7,573,212` sweeps | `0` | PASS |
| Boltzmann EP Unconverged / Max Residual | `0` / `1.000e-08` | `0` / `< 1e-8` | PASS |
| Hermitian Coupling Error | `0.000e+00` | `<= 1e-12` | PASS |
| 116D Forgetting SM Log-Det Telescoping Error | `3.357e-11` | `< 1e-10` | PASS |
| Per-Tick Thermo Ledger (Filtered `alpha=0.18`) | min `+0.00425` nats, `0` violations | `>= 0` / `0` | PASS |
| Per-Tick Thermo Falsification (`alpha=1.00` control) | min `-0.75345` nats, `256` viol. (`19/20` seeds) | Dynamic violation observed | FALSIFIED_AS_PREDICTED |
| `10x10` 88x88 Conductance Doorways Pinched / `<3` | `0` / `0` (mean `3.45`) | `0` / `0` | PASS |
| Zero-Pickle R3 Byte Round-Trip Error (`15` arrays) | `0.0` | `0.0` | PASS |
| Direct Trigger Reward | `0.0` | `0.0` | PASS |
| `ChiralRing` Reciprocal Zero (`Omega=0`) | `0.0` | `0.0` | PASS |
| `PREREG_LOCK` File Verification | `12/12` | All Match | PASS |
| `python3 == python3 -O` Bit-Exact Parity | `True` (pooled `True`) | `True` | PASS |

