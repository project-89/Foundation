# Stage 5A Confirmatory Report: `d420_egocentric_bells_maze`

## 1. Executive Summary

Stage 5A (`d420_egocentric_bells_maze`) evaluates a strictly **Zero-GPS Egocentric Coherence-Physics Organism** integrating Hermitian-bond Oscillator SLAM (`z_hd`, multi-scale `z_grid`, `C_grid_lm`, `C_hd_lm`), exact Lean-proven Fast/Slow Power-Law Dual-Row Phase Bells (`BellTransport`, `StrikeDepression`, `CenteredReading`, `ContextGain`), a zero-bleed `M = 2 x 44 x 44` Multi-Room Spatial Conductance Atlas, and causal blank-slate `+/-beta` Boltzmann Equilibrium Propagation (`body_C(0) = 0`, `W_bell_arm(0) = 0`) inside mathematically tunnel-proof continuous 2D mazes.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `42011..42030`, `m = 5` Holm-Bonferroni `alpha = 0.05`):** **`PASS (5/5 CONFIRMED)`**

### Rung-by-Rung Outcome Summary
- **`EG1a` (`EG1a_Foraging_Life3_KeepMemory_vs_Wiped`): `CONFIRMED`** — Mean Diff = `+4.7814 +/- 4.8143`, Wins/Ties/Losses = `17/0/3`, Exact DP Wilcoxon `p = 0.000395`, Holm Adj `p = 0.000395`.
- **`EG1b` (`EG1b_Foraging_EP_KeepMemory_vs_EPOff`): `CONFIRMED`** — Mean Diff = `+39.7500 +/- 6.7736`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.907e-06`, Holm Adj `p = 9.540e-06`.
- **`EG2` (`EG2_HermitianSLAM_Intact_vs_DeadReckon`): `CONFIRMED`** — Mean Diff = `+2.4342 +/- 1.2846`, Wins/Ties/Losses = `19/0/1`, Exact DP Wilcoxon `p = 9.537e-06`, Holm Adj `p = 2.861e-05`.
- **`EG3` (`EG3_BellsAtlas_RoomAReturn_Intact_vs_SingleSheet`): `CONFIRMED`** — Mean Diff = `+1.9122 +/- 1.2663`, Wins/Ties/Losses = `17/1/2`, Exact DP Wilcoxon `p = 5.341e-05`, Holm Adj `p = 0.000107`.
- **`EG4` (`EG4_HistoryTMaze_Intact_vs_BellsZero`): `CONFIRMED`** — Mean Diff = `+0.2656 +/- 0.1418`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.907e-06`, Holm Adj `p = 9.540e-06`.

---

## 2. Cryptographic Provenance, Structural Guarantees & Runtime Measurements

- **PREREG_LOCK.json SHA-256:** `bb2b5296045473ca96aca93188cc964b64f741ce51f22fee733669a88d2614dc` (locked `2026-11-29T06:18:53Z`, disk scan `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (9/9)`
- **Seed Disjointness & AST Hygiene:** `clean = True` (`17917` JSON / `2014` Python scanned; `0` overlaps; `0` bare asserts; pure-physics AST clean = `True`).
- **Strict Zero-GPS Egocentric Observation Checks:** `139,823` tick-by-tick checks passed (`all_ok = True`).
- **Mathematically Tunnel-Proof Wall Integrity:** `0` crossings across `147,023` verified ticks.
- **Screened-Helmholtz Lyapunov Descent:** `0` violations across `6,130,419` relaxation substeps.
- **15-Term A&S 9.7.1 Bessel Accuracy (`kappa in [0, 100]`):** `max_log_i0_abs_err = 2.303e-16`, `max_i1_i0_abs_err = 5.551e-16` (`passed = True`).
- **Exact `+/-beta` Boltzmann EP Gradcheck (`Seed 42011`):** `beta=0.001` cosine = `1.0000000000`, `O(beta^2)` ratios = `3.9993x / 3.9997x`, Hermiticity = `0.0e+00`.
- **Dual-Row Phase Bells / Strike Depression / Context Gain / Zero-Bleed:** `passed = True`, zero-bleed cut-wall grad = `[0.0, 0.0]`, `bell_phase_turn_err = 0.000e+00`.
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 42011`):** `identical = True`, `pooled_vs_parity_seed0_exact = True`, SHA-256 = `68d645967dee6d950a7cf51dd51a52d38cdad69a888f1ff93d89c46c4927f575`.

---

## 3. Preregistered Confirmatory Family (`m = 5`, Holm-Bonferroni `alpha = 0.05`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI | Wins/Ties/Losses | Exact DP Wilcoxon `p` | Holm Adj `p` | Exact Sign `p` | Exact Perm `p` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---|
| `EG1a` | `EG1a_Foraging_Life3_KeepMemory_vs_Wiped` | `+4.7814 +/- 4.8143` | `+4.6328` `[-5.2456, +13.5511]` | `[+2.5283, +7.0346]` | `[+2.7117, +6.8521]` | `17/0/3` | `0.000395` (`414/1048576`) | `0.000395` | `0.002577` | `0.000324` | **`CONFIRMED`** |
| `EG1b` | `EG1b_Foraging_EP_KeepMemory_vs_EPOff` | `+39.7500 +/- 6.7736` | `+39.5000` `[+24.0000, +54.0000]` | `[+36.5799, +42.9201]` | `[+36.8500, +42.6500]` | `20/0/0` | `1.907e-06` (`2/1048576`) | `9.540e-06` | `1.910e-06` | `1.910e-06` | **`CONFIRMED`** |
| `EG2` | `EG2_HermitianSLAM_Intact_vs_DeadReckon` | `+2.4342 +/- 1.2846` | `+2.4945` `[-1.2364, +3.6545]` | `[+1.8330, +3.0354]` | `[+1.8480, +2.9405]` | `19/0/1` | `9.537e-06` (`10/1048576`) | `2.861e-05` | `4.005e-05` | `7.630e-06` | **`CONFIRMED`** |
| `EG3` | `EG3_BellsAtlas_RoomAReturn_Intact_vs_SingleSheet` | `+1.9122 +/- 1.2663` | `+2.2517` `[-1.6414, +3.5328]` | `[+1.3196, +2.5049]` | `[+1.3372, +2.4106]` | `17/1/2` | `5.341e-05` (`28/524288`) | `0.000107` | `0.000729` | `4.578e-05` | **`CONFIRMED`** |
| `EG4` | `EG4_HistoryTMaze_Intact_vs_BellsZero` | `+0.2656 +/- 0.1418` | `+0.2500` `[+0.0625, +0.5000]` | `[+0.1993, +0.3320]` | `[+0.2062, +0.3250]` | `20/0/0` | `1.907e-06` (`2/1048576`) | `9.540e-06` | `1.910e-06` | `1.910e-06` | **`CONFIRMED`** |

---

## 4. Secondary & Mechanistic Ablation Contrasts (BH-FDR `q = 0.05`)

| Contrast | Mean Diff +/- SD | Wins/Ties/Losses | Exact DP Wilcoxon `p` | BH `q` |
|---|---:|---:|---:|---:|
| `S1_EG1a_Life3Goals_KeepMemory_vs_Wiped` | `+1.6000 +/- 2.0622` | `16/0/4` | `0.003246` | `0.005101` |
| `S2_EG1b_Lives23Goals_Intact_vs_EPOff` | `+6.7000 +/- 2.7928` | `20/0/0` | `1.907e-06` | `6.990e-06` |
| `S3_EG2_Trials24Goals_Intact_vs_DeadReckon` | `+2.0500 +/- 1.0990` | `18/1/1` | `1.526e-05` | `3.357e-05` |
| `S4_EG2_SLAMPoseErrReduction_DeadReckon_minus_Intact` | `+1.0883 +/- 0.2096` | `20/0/0` | `1.907e-06` | `6.990e-06` |
| `S5_EG3_RoomAReturnGoals_Intact_vs_SingleSheet` | `+1.3000 +/- 0.8645` | `17/2/1` | `6.866e-05` | `0.000126` |
| `S6_EG3_RoomAReturn_Intact_vs_NoCentering` | `+0.0802 +/- 0.7991` | `4/14/2` | `0.562500` | `0.618750` |
| `S7_EG3_RoomAReturn_Intact_vs_NoDepression` | `-0.0004 +/- 0.0019` | `0/19/1` | `1.000000` | `1.000000` |
| `S8_EG4_BalancedAcc_Intact_vs_EPOff` | `+0.2562 +/- 0.1389` | `19/1/0` | `3.815e-06` | `1.049e-05` |
| `S9_EG4_BalancedAcc_Intact_vs_NoCentering` | `+0.2406 +/- 0.0913` | `20/0/0` | `1.907e-06` | `6.990e-06` |
| `S10_EG4_BalancedAcc_Intact_vs_NoDepression` | `+0.0406 +/- 0.1116` | `14/0/6` | `0.141727` | `0.173222` |
| `S11_Sdyn_ShortcutPolarityFlip_Intact_vs_Static` | `+1.2750 +/- 2.0614` | `15/3/2` | `0.010361` | `0.014246` |
