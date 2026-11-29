# Stage 4B Confirmatory Report: `d419_resonant_maze_navigation`

## 1. Executive Summary

Stage 4B (`d419_resonant_maze_navigation`) evaluates continuous 2D maze navigation solved strictly via local coupled-oscillator & screened-Helmholtz standing-wave physics on an internal `24 x 24` place-oscillator conductance lattice paired with a `144`-oscillator coupled Stuart-Landau body and bistable working-context (`wc`) latch — with zero discrete graph-search algorithms (`A*`, `BFS`, `DFS`, `Dijkstra`), zero oracle wall blueprints at birth, zero AI/ML libraries, and zero bare `assert` statements.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `41911..41930`, `m = 5` Holm-Bonferroni `alpha = 0.05`):** **`PASS (5/5 CONFIRMED)`**

### Rung-by-Rung Outcome Summary
- **`MZ1` (`MZ1_UCup_Intact_vs_Reactive`): `CONFIRMED`** — Mean Diff = `+1.0012 +/- 0.1677`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.907e-06`, Holm Adj `p = 9.540e-06`.
- **`MZ2a` (`MZ2a_Labyrinth_Intact_vs_Reactive`): `CONFIRMED`** — Mean Diff = `+0.5912 +/- 0.7018`, Wins/Ties/Losses = `15/0/5`, Exact DP Wilcoxon `p = 0.004368`, Holm Adj `p = 0.006306`.
- **`MZ2b` (`MZ2b_Labyrinth_Intact_vs_FrozenMap`): `CONFIRMED`** — Mean Diff = `+0.5937 +/- 0.7018`, Wins/Ties/Losses = `16/0/4`, Exact DP Wilcoxon `p = 0.003153`, Holm Adj `p = 0.006306`.
- **`MZ3` (`MZ3_Shortcut_Intact_vs_NoRegrowth`): `CONFIRMED`** — Mean Diff = `+9.1021 +/- 1.7036`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.907e-06`, Holm Adj `p = 9.540e-06`.
- **`MZ4` (`MZ4_MemoryTMaze_Intact_vs_WCZero`): `CONFIRMED`** — Mean Diff = `+2.4007 +/- 0.6022`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.907e-06`, Holm Adj `p = 9.540e-06`.

---

## 2. Cryptographic Provenance, Structural Guarantees & Runtime Measurements

### 2.1 Cryptographic Provenance & Hygiene
- **PREREG_LOCK.json SHA-256:** `1f393af523b2a9bf442ca465da8da573a5f4810b68b3a265b94341584146b3a9` (locked `2026-11-29T01:38:49Z`, disk scan `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (9/9)`
- **Seed Disjointness & AST Hygiene (`artifacts/seed_disjointness.json`):** `clean = True` (`17907` external JSON and `2003` external Python files scanned; `0` JSON overlaps, `0` Python overlaps, `0` dev leakage, `0` bare `ast.Assert` files).
- **Pure-Physics / Zero-Graph-Search AST Audit (`d419_maze_engine.py`, `d419_maze_world.py`, `d419_maze_tasks.py`):** `clean = True` (`0` forbidden imports/identifiers).
- **Exact DP Wilcoxon Unit Check:** `verified = True` (`n_nz = 9`, `74/512 = 0.14453125`).
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 41911`):** `identical = True`, `pooled_vs_parity_seed0_exact = True`, SHA-256 = `b71d4edeb2403ad77f04700da4e29c937d5feab8b344eeca8584fc3f5ddd3f10`.

### 2.2 Structural Guarantees vs. Runtime Measurements
- **Structural Guarantees (by code inspection & AST/boundary contract):**
  1. `MazePetriDishWorld.observe()` exposes only proprioceptive `(pos, vel, heading)`, 8 radial local whisker distances/contacts, short-range chemical vectors, unlabeled T-maze chamber coordinates, and transient cue phasors (`verify_zero_oracle_obs` passed on `20/20` fresh seeds across all 4 tasks).
  2. `_nb_relax_body_ep_phase` is structurally C1-pure (excludes FHN adaptation, onset pulses, C4 edges, `wc` dynamics, and thermal noise).
  3. Internal place-oscillator conductances `gx, gy` initialize strictly to `1.0` at `t = 0` with zero reference to `world.walls`.
- **Runtime Measurements across all `n = 20` Fresh Seeds:**
  1. **Screened-Helmholtz Lyapunov Descent:** `0` monotonicity violations across `3,152,280` checked relaxation substeps (`CFL-bounded dt <= 1.60 / (8*D + max(kappa))`).
  2. **Fixed A&S 9.7.1 Bessel Ratio Accuracy (`kappa in [0, 100]`):** `passed = True`, `max_log_i0_abs_err = 5.294e-13`, `max_ratio_abs_err = 6.015e-14` (worst at `kappa = 18.01`).
  3. **Production EP Convergence & Hermiticity:** `max_ep_relax_res = 1.000e-06`, `max_ep_kappa = 19.63017`, `max_hermiticity_err = 0.000e+00` (Hermitian-symmetrized update `0.5*(U + U^H)`).
  4. **Physical Think/Act Gate Activity:** `both_active_all_seeds = True` (mean intact `Think` ticks = `220.1`, mean intact `Act` ticks = `555.2` per seed).

### 2.3 Centered `+/-beta` von Mises Boltzmann EP Gradcheck (`Seed 41911`, `eps = 1e-06`, `64` real motor-hidden parameters)

| `beta` | Cosine vs Central FD | L2 Error | Rel Error | Max Relax Residual |
|---:|---:|---:|---:|---:|
| `0.004` | `0.999999863` | `2.793825e-04` | `5.296706e-04` | `6.556e-14` |
| `0.002` | `0.999999991` | `6.990689e-05` | `1.325338e-04` | `8.898e-14` |
| `0.001` | `0.999999999` | `1.748087e-05` | `3.314131e-05` | `9.882e-14` |

- **Exact `O(beta^2)` Truncation Ratios:** `3.9965x` (`0.004 -> 0.002`) and `3.9991x` (`0.002 -> 0.001`); Hermiticity error = `0.0e+00`; `passed = True`.

---

## 3. Preregistered Confirmatory Family (`m = 5`, Holm-Bonferroni `alpha = 0.05`, `n = 20` Fresh Seeds `41911..41930`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI (`B=20k`) | Wins/Ties/Losses | Exact DP Wilcoxon `p` (`num/den`) | Holm Adj `p` | Exact Sign `p` | Exact `2^20` Perm `p` | LOO `[min, max]` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| `MZ1` | `MZ1_UCup_Intact_vs_Reactive` | `+1.0012 +/- 0.1677` | `+1.0377 [+0.732, +1.220]` | `[+0.9228, +1.0797]` | `[+0.9288, +1.0720]` | `20/0/0` | `1.907e-06` (`2/1048576`) | `9.540e-06` | `1.910e-06` | `1.910e-06` | `[+0.9897, +1.0154]` | **CONFIRMED** |
| `MZ2a` | `MZ2a_Labyrinth_Intact_vs_Reactive` | `+0.5912 +/- 0.7018` | `+0.5867 [-0.342, +1.922]` | `[+0.2628, +0.9197]` | `[+0.3013, +0.8941]` | `15/0/5` | `0.004368` (`4580/1048576`) | `0.006306` | `0.041389` | `0.001421` | `[+0.5212, +0.6403]` | **CONFIRMED** |
| `MZ2b` | `MZ2b_Labyrinth_Intact_vs_FrozenMap` | `+0.5937 +/- 0.7018` | `+0.5893 [-0.340, +1.925]` | `[+0.2653, +0.9222]` | `[+0.3038, +0.8966]` | `16/0/4` | `0.003153` (`3306/1048576`) | `0.006306` | `0.011818` | `0.001404` | `[+0.5237, +0.6428]` | **CONFIRMED** |
| `MZ3` | `MZ3_Shortcut_Intact_vs_NoRegrowth` | `+9.1021 +/- 1.7036` | `+9.4433 [+4.615, +10.717]` | `[+8.3049, +9.8994]` | `[+8.3105, +9.7746]` | `20/0/0` | `1.907e-06` (`2/1048576`) | `9.540e-06` | `1.910e-06` | `1.910e-06` | `[+9.0171, +9.3383]` | **CONFIRMED** |
| `MZ4` | `MZ4_MemoryTMaze_Intact_vs_WCZero` | `+2.4007 +/- 0.6022` | `+2.3950 [+0.928, +3.965]` | `[+2.1188, +2.6825]` | `[+2.1432, +2.6657]` | `20/0/0` | `1.907e-06` (`2/1048576`) | `9.540e-06` | `1.910e-06` | `1.910e-06` | `[+2.3183, +2.4782]` | **CONFIRMED** |

---

## 4. Mechanistic Diagnostics & Secondary Contrasts (BH-FDR `q = 0.05`)

### 4.1 `MZ1` U-Cup Dead-End Trap Escape (`T_max = 180`, Real Starvation)

| Arm | Terminal Viability | Goal Capture Rate | Steps to Goal (or Timeout) | Starved Rate |
|---|---:|---:|---:|---:|
| **`Intact_WaveMaze`** | **`1.0012 +/- 0.1677`** | **`1.000`** | **`58.5 +/- 8.0`** | **`0.000`** |
| `Reactive_NoWave` | `0.0000 +/- 0.0000` | `0.000` | `180.0 +/- 0.0` | `1.000` |

### 4.2 `MZ2` Multi-Turn Continuous Labyrinth (`T_max = 360`, Real Starvation)

| Arm | Unclamped Net Viability | Goal Captures | Survival Ticks (`/360`) |
|---|---:|---:|---:|
| **`Intact_WaveMaze`** | **`-0.5608 +/- 0.7018`** | **`3.95 +/- 1.79`** | **`289.9`** |
| `Reactive_NoWave` | `-1.1520 +/- 0.0000` | `0.00 +/- 0.00` | `96.0` |
| `FrozenMap_NoWallLearning` | `-1.1545 +/- 0.0000` | `0.00 +/- 0.00` | `97.0` |
| `NoFatigue_Wave` (Exploratory) | `-0.7941 +/- 0.4488` | `4.00 +/- 1.69` | `309.6` |

### 4.3 `MZ3` Tolman Dynamic Shortcut Insight (Twin-Fork Post-Phase-1, `T_p2 = 200`)

- Shared Phase 1 (closed central gate): mean captures = `2.00`, mean detour path per capture = `2.963`.

| Phase-2 Arm | Phase-2 Net Viability | Phase-2 Goal Captures | Mean Path / Capture | Bond Regrowth L1 |
|---|---:|---:|---:|---:|
| **`Intact_DynamicMap`** | **`+10.1908 +/- 1.0488`** | **`30.60 +/- 2.68`** | **`0.400 +/- 0.048`** | **`61.99`** |
| `NoRegrowth_StaticMap` | `+1.0886 +/- 1.3936` | `6.05 +/- 4.32` | `2.810 +/- 0.944` | `0.00` |

### 4.4 `MZ4` Delayed-Match-to-Sample Memory T-Maze (`6` Balanced Trials / Seed)

| Arm | 6-Trial Net Viability | Correct-Arm Accuracy |
|---|---:|---:|
| **`Intact_WC_Latch`** | **`+0.8121 +/- 0.0471`** | **`1.000 +/- 0.000`** |
| `MidCorridor_WCZero` | `-1.5886 +/- 0.5969` | `0.500 +/- 0.132` |
| `Passive_NoLatch` (Secondary) | `-3.0464 +/- 0.8746` | `0.167 +/- 0.202` |

### 4.5 Secondary Contrasts Summary (BH-FDR `q = 0.05`)

| Secondary Contrast | Mean Diff +/- SD | Wins/Ties/Losses | Exact Wilcoxon `p` | BH `q` | Sig (`q<=0.05`) |
|---|---:|---:|---:|---:|---|
| `S1_MZ1_CaptureRate_Intact_vs_Reactive` | `+1.0000 +/- 0.0000` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S2_MZ1_StepsSaved_Reactive_minus_Intact` | `+121.4500 +/- 7.9768` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S3_MZ2_GoalCaptures_Intact_vs_Reactive` | `+3.9500 +/- 1.7911` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S4_MZ2_GoalCaptures_Intact_vs_FrozenMap` | `+3.9500 +/- 1.7911` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S5_MZ2_NetV_Intact_vs_NoFatigue` | `+0.2333 +/- 0.6419` | `12/0/8` | `0.316259` | `0.316259` | `NO` |
| `S6_MZ3_GoalCaptures_Intact_vs_NoRegrowth` | `+24.5500 +/- 4.9041` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S7_MZ3_PathReduction_NoRegrowth_minus_Intact` | `+2.4096 +/- 0.9418` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S8_MZ4_Accuracy_Intact_vs_WCZero` | `+0.5000 +/- 0.1325` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S9_MZ4_NetV_Intact_vs_PassiveNoLatch` | `+3.8585 +/- 0.8994` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |
| `S10_MZ4_Accuracy_Intact_vs_PassiveNoLatch` | `+0.8333 +/- 0.2023` | `20/0/0` | `1.907e-06` | `2.120e-06` | `YES` |

---

## 5. Complete Per-Seed Ledger (`n = 20` Fresh Seeds `41911..41930`)

| Seed | `MZ1` ΔV | `MZ1` Cap (I/R) | `MZ2a` ΔV | `MZ2b` ΔV | `MZ2` Goals (I/R/F/NF) | `MZ3` ΔV | `MZ3` Path (I/NR) | `MZ4` ΔV | `MZ4` Acc (I/WC0/Pas) | Lyap Viol | Think/Act |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `41911` | `+0.791` | `1/0` | `+1.922` | `+1.925` | `5/0/0/5` | `+10.327` | `0.37/3.07` | `+1.681` | `1.00/0.67/0.00` | `0` | `207/620` |
| `41912` | `+1.139` | `1/0` | `+0.059` | `+0.061` | `3/0/0/2` | `+10.318` | `0.37/3.55` | `+2.421` | `1.00/0.50/0.00` | `0` | `198/493` |
| `41913` | `+0.938` | `1/0` | `+1.164` | `+1.167` | `6/0/0/1` | `+8.969` | `0.41/2.45` | `+2.426` | `1.00/0.50/0.00` | `0` | `212/609` |
| `41914` | `+1.098` | `1/0` | `+1.466` | `+1.469` | `5/0/0/6` | `+8.299` | `0.42/2.64` | `+2.424` | `1.00/0.50/0.33` | `0` | `236/604` |
| `41915` | `+1.165` | `1/0` | `+1.063` | `+1.065` | `5/0/0/3` | `+9.398` | `0.38/1.71` | `+2.428` | `1.00/0.50/0.00` | `0` | `224/614` |
| `41916` | `+1.220` | `1/0` | `-0.231` | `-0.228` | `2/0/0/5` | `+4.615` | `0.45/0.87` | `+2.421` | `1.00/0.50/0.33` | `0` | `226/461` |
| `41917` | `+1.167` | `1/0` | `-0.001` | `+0.002` | `1/0/0/2` | `+8.613` | `0.44/3.47` | `+3.127` | `1.00/0.33/0.00` | `0` | `163/442` |
| `41918` | `+0.978` | `1/0` | `+1.457` | `+1.460` | `5/0/0/2` | `+10.680` | `0.37/3.46` | `+2.331` | `1.00/0.50/0.50` | `0` | `259/618` |
| `41919` | `+0.734` | `1/0` | `-0.117` | `-0.115` | `3/0/0/3` | `+8.200` | `0.37/1.07` | `+2.377` | `1.00/0.50/0.00` | `0` | `232/524` |
| `41920` | `+1.131` | `1/0` | `+1.044` | `+1.046` | `5/0/0/5` | `+6.874` | `0.57/3.49` | `+2.391` | `1.00/0.50/0.33` | `0` | `245/628` |
| `41921` | `+0.934` | `1/0` | `+0.001` | `+0.003` | `3/0/0/5` | `+8.661` | `0.44/3.43` | `+0.928` | `1.00/0.83/0.17` | `0` | `228/522` |
| `41922` | `+0.732` | `1/0` | `-0.342` | `-0.340` | `2/0/0/3` | `+10.355` | `0.38/3.37` | `+1.656` | `1.00/0.67/0.00` | `0` | `192/469` |
| `41923` | `+0.873` | `1/0` | `+0.186` | `+0.189` | `4/0/0/2` | `+10.299` | `0.38/3.43` | `+2.399` | `1.00/0.50/0.00` | `0` | `235/592` |
| `41924` | `+1.218` | `1/0` | `+1.387` | `+1.389` | `6/0/0/6` | `+10.318` | `0.38/3.27` | `+2.421` | `1.00/0.50/0.50` | `0` | `248/617` |
| `41925` | `+0.882` | `1/0` | `-0.327` | `-0.324` | `1/0/0/4` | `+10.698` | `0.37/3.40` | `+2.346` | `1.00/0.50/0.33` | `0` | `188/399` |
| `41926` | `+1.153` | `1/0` | `+1.060` | `+1.062` | `6/0/0/6` | `+10.327` | `0.37/3.28` | `+2.322` | `1.00/0.50/0.50` | `0` | `212/626` |
| `41927` | `+1.101` | `1/0` | `+0.859` | `+0.862` | `5/0/0/3` | `+5.742` | `0.37/0.71` | `+3.965` | `1.00/0.17/0.00` | `0` | `211/613` |
| `41928` | `+0.815` | `1/0` | `+0.001` | `+0.004` | `1/0/0/6` | `+10.717` | `0.37/3.34` | `+2.386` | `1.00/0.50/0.00` | `0` | `202/431` |
| `41929` | `+1.124` | `1/0` | `+0.632` | `+0.635` | `6/0/0/6` | `+9.489` | `0.40/3.37` | `+3.209` | `1.00/0.33/0.00` | `0` | `238/616` |
| `41930` | `+0.832` | `1/0` | `+0.541` | `+0.543` | `5/0/0/5` | `+9.146` | `0.38/2.83` | `+2.353` | `1.00/0.50/0.33` | `0` | `246/606` |

---

## 6. Interactive Darkfield Particle-Life Maze Observatory & Replay Verification

- **Replay File:** `/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/studies/d419_resonant_maze_navigation/artifacts/d419_maze_replay.jsonl` (`120` frames: U-Cup detour -> Labyrinth -> Tolman Shortcut -> Memory T-Maze).
- **Read-Only `d414` Schema Compatibility (`normalize_frame_record`):** `all_frames_valid = True`.
- **Live Server Smoke Test (`d419_server.py`, port `18419`):** `http_ok = True`, `ws_ok = True`, `chrome_console_errors = 0`, `chrome_webgl_errors = 0`.
- **Headless Chrome Screenshot:** `/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/studies/d419_resonant_maze_navigation/artifacts/d419_observatory_ucup.png`.
- **Launch Command:** `python3 /Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/studies/d419_resonant_maze_navigation/d419_server.py --port 18419 --seed 41911`

---

## 7. Honest Scope Boundaries & Mechanistic Disclosure

1. **Spatial Coordinates & Local Sensors:** The organism receives proprioceptive `(pos, vel, heading)` in the Petri Dish frame, 8 local radial proximity whiskers (`r_whisk = 0.22`), short-range chemical toxin/nutrient offsets (`r_chem = 0.26`), and goal beacon coordinates (except in `MZ4`, where the rewarded arm is strictly hidden and only unlabeled chamber coordinates plus a transient entrance cue are exposed). It NEVER receives wall segments or maze blueprints.
2. **What Each Physical Subsystem Does:** Detour navigation around unmapped walls is performed strictly by the `24 x 24` local conductance lattice (`gx, gy`), continuous-time screened-Helmholtz waves (`psi`, `phi`), FHN visit-fatigue (`h_u`), and bond-weighted `grad(log(psi))` flux. Memory T-maze retention is performed by the bistable double-well `wc` oscillator latch modulating the wave source weights. Tactile whisker wall-slide clearance and short-range chemical avoidance act identically across all compared arms. The `144`-oscillator Stuart-Landau body integrates sensory, wave-readout, working-context, and motor phases and updates its Hermitian `body_C` via exact C1-pure centered `+/-beta` von Mises Boltzmann EP on lived metabolic outcomes.
3. **Domain Scope:** Findings apply to continuous 2D bounded-corridor maze navigation within this `24 x 24` lattice + `144`-oscillator substrate; no claim is made regarding arbitrary 3D environments, SLAM without proprioceptive coordinates, or general-purpose planning beyond the tested geometries.
