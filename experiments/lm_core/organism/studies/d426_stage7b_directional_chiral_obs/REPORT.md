# Stage 7B Confirmatory Report: `d426_stage7b_directional_chiral_obs`

## 1. Executive Summary

Stage 7B (`d426_stage7b_directional_chiral_obs`) empirically evaluates the pure-physics **Zero-(x,y)-GPS `DirectionalChiralOrganism`** directly realizing **Wave 12 `ChiralStrategyAndGaugeComposition.lean` (Theorems 1-3)** and **Wave 11 `EmbodiedCoherenceCapital.lean`**, closing every `d424` failure and Fable 5.2 audit critique (`C1`, `C2`, `C3`, `CC7-1`, `CC7-3`, `CC7-4`) across 6 single-factor confirmatory rungs (`S7B-1..S7B-6`) where ALL 6 primary controls are strictly non-zero:
- **`S7B-1`** (`shortcut_corridor_reloc`, `23` walls, high-dissipation habit regime): Logistic shared-pool `W_seq` efficiency selection (`Wave 12 Thm 1`, `dW/dt = eta (g - 2 lambda W)`) vs matched-cap efficiency-blind `FlatAdditive` (`S1`: capture-bounded path reduction).
- **`S7B-2`** (`multidoor_habit_corridor`, `27` Phase-1 walls, standard `scent_range = 0.28`, high-dissipation regime): **ZERO-CONFOUND** Wave 12 Thm 2 SNR/Hill-novelty arbitration (`snrGatedDrive` vs `uncondBlend`) with 100% identical scent/mapping/PDE pipeline (verified `0.0` bit-exact diff when `W_seq = off`; `S2`: side-doorway capture rate).
- **`S7B-3`** (`multiroom_hidden_reloc`, `18` walls, default low-dissipation regime): Exact 44D pure-sensory Sherman-Morrison 8-ray directional probing `I_t(z_dir_k) = 0.5*log(1 + z_dir_k^T S_t^-1 z_dir_k)` (`grad_ego I_t`) vs bit-exact matched-budget `IsotropicExposureOnly` (identical `exposure_rate`, `fatigue_alpha`, and bit-exact identical curiosity PDE source field; `S3`: discovery ticks saved).
- **`S7B-4`** (`chiral_labyrinth` `20` walls -> `open_arena_interior` `0` walls, default regime): Wave 12 Thm 3 whisker-contact-gated non-reciprocal `ChiralRing` (`sigma != 0`) vs reciprocal ring `SymmetricWhiskerOnly` (`sigma == 0`, identical tactile clearance), plus open-arena release (`S4` vs `FixedBoundaryGlide` + explicit open-arena parity vs `SymmetricWhiskerOnly`).
- **`S7B-5`** (`shifting_banks_foraging`, `20` walls, binding scarce-capital regime `capital_budget_sq = 0.06`): Global shared-pool cross-bank EP capital reallocation vs isolated per-bank clips (`S5`: behavioral obsolete-decoy visits avoided, plus mechanistic `capital_realloc_ratio` and `post_switch_toxin_hits`).
- **`S7B-6`** (`noisy_order_lock_arena`, `20` walls locked, `sigma_reg = 0.58`, `dropout = 0.25`, default regime): Coupled multi-floor chaining vs `NoPortal_SymRestart` at matched `max_floors = 6` + symmetric `R3` byte kill-and-restart (`S6`: pure single-factor `regime_resonator_alpha = 0.18` vs `1.0`).

**Honest Scope & Disclosure:** Zero `(x, y)` world GPS, zero semantic task words (`key`/`door`/`bridge`/`stage`/`corner`/`wall_follow`/`baffle`/`wall_hug`) anywhere in `d426_engine.py`, zero AI/ML libraries, zero discrete graph search, zero pickle, zero dead code, and zero bare `assert`s. Three physical operating regimes are explicitly declared and locked in `PREREG_LOCK.json` (`default_low_dissipation` for `S7B-3, S7B-4, S7B-6`; `high_dissipation_habit_*` for `S7B-1, S7B-2`; `scarce_binding_capital_budget` for `S7B-5`). All 6 primary controls are strictly active and non-zero; note that secondary `S6` (`alpha = 1.0` under heavy `sigma = 0.58, dropout = 0.25` noise) specifically verifies necessity of low-pass resonant filtering by showing unfiltered noise saturates the 6-floor ceiling. The calibrated dimensionless thermodynamic ledger (`W/T_act + sum I_t - (C_T - C_0) >= 0`, all in nats, serialized across `R3` restarts) is an architectural open-system accounting check verified to be genuinely falsifiable when floors are carved without metabolic work.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `42611..42630`, `m = 6` Holm-Bonferroni `alpha = 0.05`):** **`PARTIAL / FAIL (4/6 CONFIRMED)`**

### Rung-by-Rung Outcome Summary
- **`S7B-1` (`S7B_1_HabitPruning_LogisticPool_vs_FlatAdditive`): `CONFIRMED`** — Mean Diff = `+5.3368 +/- 4.2710`, Wins/Ties/Losses = `19/0/1`, Exact DP Wilcoxon `p = 9.5367e-06`, Holm Adj `p = 4.7684e-05`.
- **`S7B-2` (`S7B_2_Arbitration_SNRHill_vs_UnconditionalWSeq`): `CONFIRMED`** — Mean Diff = `+9.8616 +/- 2.4125`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`S7B-3` (`S7B_3_DirectionalNovelty_GradSM_vs_IsotropicExposure`): `NOT_CONFIRMED`** — Mean Diff = `+0.5720 +/- 3.1791`, Wins/Ties/Losses = `10/1/9`, Exact DP Wilcoxon `p = 0.650749`, Holm Adj `p = 1.000000`.
- **`S7B-4` (`S7B_4_ChiralContactGated_vs_SymmetricWhisker`): `NOT_CONFIRMED`** — Mean Diff = `+0.2243 +/- 1.9796`, Wins/Ties/Losses = `11/0/9`, Exact DP Wilcoxon `p = 0.602186`, Holm Adj `p = 1.000000`.
- **`S7B-5` (`S7B_5_CrossBankCapital_SharedPool_vs_IsolatedClips`): `CONFIRMED`** — Mean Diff = `+4.9183 +/- 5.7518`, Wins/Ties/Losses = `18/0/2`, Exact DP Wilcoxon `p = 0.001209`, Holm Adj `p = 0.003628`.
- **`S7B-6` (`S7B_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart`): `CONFIRMED`** — Mean Diff = `+2.8130 +/- 2.4440`, Wins/Ties/Losses = `18/0/2`, Exact DP Wilcoxon `p = 5.9128e-05`, Holm Adj `p = 0.000237`.

---

## 2. Cryptographic Provenance, Wave-12 Invariants & Runtime Organ Activations

- **PREREG_LOCK.json SHA-256:** `1be7810a4b17867f8847fc1126c55556c67794cc0089f9469fecf2e3daa54256` (locked `2026-11-30T03:11:19Z`, disk scan `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (10/10)` (with `results_dev.json` cryptographically bound to locked code SHA-256s).
- **Seed Disjointness, Zero-Semantic Engine & Pure-Physics AST Hygiene:** `clean = True` (`17966` JSON / `2069` Python scanned; `0` overlaps; `0` bare asserts; engine semantic hits = `{}`; pure-physics AST clean = `True`).
- **Strict Zero-(x,y)-GPS Observation & Sanitized Consequence Checks:** `214,832` obs checks and `214,832` sanitized cons checks across `214,832` unique ticks (`all_ok = True`).
- **Tunnel-Proof Per-Leg Wall Integrity:** `0` crossings across `214,832` unique ticks and `195,076` individual movement legs.
- **Coupled Multi-Floor & Single-Floor Lyapunov Descent:** `0` violations across `6,584,328` total relaxation substeps (strictly multi-floor `n_carved >= 2` substeps: `1,530,240`; total PDE substeps: `6,584,328`).
- **Exact 44D Pure-Sensory Sherman-Morrison Gaussian MI & Calibrated Dimensionless Thermo Ledger (`Wave 11 Thm 5`):** `max |0.5*(log det S_T - log det S_0) - sum I_t| = 1.805e-12 < 1e-10`; calibrated dimensionless ledger `min(W/T_act + sum I_t - Delta_C) = +4.3143 nats >= 0` (falsifiability probe at `W=0, K=6` yields `-1.7918 nats < 0`).
- **Wave 12 Theorems 1-3 Runtime-Exact Unit Invariants (`Seed 42611`):** `passed = True`, Thm 1 logistic ODE rel err = `4.44e-04` (sphere cons err `1.78e-15`), **Thm 2 Zero-Confound `W_seq=off` bit-exact `max_diff = 0.0e+00`**, Thm 3 non-reciprocal vs reciprocal `ChiralRing` = `[0.984746, 0.0]`, contact-gated capital `[wall, open_transit, release]` = `[0.9392, 0.9392, 0.027]`, directional `grad_x I_t` away from East = `-0.9599`, matched init RNG max diff = `0.0e+00`, `S7` `R3` full-state byte round-trip err = `0.0e+00`.
- **EP Convergence & Hermiticity:** `max_ep_relax_res = 1.000e-08`, `ep_unconverged_count = 0`, `max_hermiticity_err = 0.0e+00`, runtime `max_ep_kappa = 8.074`.
- **15-Term A&S 9.7.1 Bessel Accuracy (`kappa in [0, 100]`):** `max_log_i0_abs_err = 2.303e-16`, `max_i1_i0_abs_err = 5.551e-16` (`passed = True`).
- **Exact `+/-beta` Boltzmann EP Gradcheck (`Seed 42611`):** `body_C` cosine = `1.0000000000`, `O(beta^2)` = `3.999x / 3.9988x`.
- **Active Dynamic `ChiralRing` & Non-Zero Pillar Activations (Summed Across `20` Fresh Seeds):** `I_chiral` range `[min, max] = [0.80669, 1.09195]` (span `0.28526 > 0`), `wseq_pruning_events = 449`, `snr_habit_suppressions = 9,346`, `sm_total_info_gain = 4697.58 nats`, `mode_contact_updates = 38,477`, `ep_lambda_sum = 15.175`, `metabolic_work_tracked = 226.62`, `S7B-5` toxins encountered = `23`, `S7B-6` pads direct reward = `0.0`.
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 42611`):** `identical = True`, `pooled_vs_parity_seed0_exact = True`, SHA-256 = `d58e08e36b4e32f70a7e3b4afa62446c0d242c73326f7d55b79985312b6249ee`.

---

## 3. Preregistered Confirmatory Family (`m = 6`, Holm-Bonferroni `alpha = 0.05`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI | Wins/Ties/Losses | Exact DP Wilcoxon `p` | Holm Adj `p` | Exact Sign `p` | Exact Perm `p` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---|
| `S7B-1` | `S7B_1_HabitPruning_LogisticPool_vs_FlatAdditive` | `+5.3368 +/- 4.2710` | `+5.5682` `[-0.4184, +11.1909]` | `[+3.3379, +7.3357]` | `[+3.5401, +7.2037]` | `19/0/1` | `9.5367e-06` (`10/1048576`) | `4.7684e-05` | `4.0050e-05` | `7.6300e-06` | **`CONFIRMED`** |
| `S7B-2` | `S7B_2_Arbitration_SNRHill_vs_UnconditionalWSeq` | `+9.8616 +/- 2.4125` | `+11.1642` `[+5.9967, +12.8007]` | `[+8.7325, +10.9907]` | `[+8.8431, +10.8720]` | `20/0/0` | `1.9073e-06` (`2/1048576`) | `1.1444e-05` | `1.9100e-06` | `1.9100e-06` | **`CONFIRMED`** |
| `S7B-3` | `S7B_3_DirectionalNovelty_GradSM_vs_IsotropicExposure` | `+0.5720 +/- 3.1791` | `+0.0728` `[-4.0944, +6.2040]` | `[-0.9158, +2.0599]` | `[-0.7499, +1.9570]` | `10/1/9` | `0.650749` (`341180/524288`) | `1.000000` | `1.000000` | `0.443058` | **`NOT_CONFIRMED`** |
| `S7B-4` | `S7B_4_ChiralContactGated_vs_SymmetricWhisker` | `+0.2243 +/- 1.9796` | `+0.0177` `[-3.6845, +5.5298]` | `[-0.7021, +1.1508]` | `[-0.6108, +1.0977]` | `11/0/9` | `0.602186` (`631438/1048576`) | `1.000000` | `0.823803` | `0.677471` | **`NOT_CONFIRMED`** |
| `S7B-5` | `S7B_5_CrossBankCapital_SharedPool_vs_IsolatedClips` | `+4.9183 +/- 5.7518` | `+4.4789` `[-9.3344, +15.3694]` | `[+2.2264, +7.6103]` | `[+2.4193, +7.2917]` | `18/0/2` | `0.001209` (`1268/1048576`) | `0.003628` | `0.000402` | `0.001438` | **`CONFIRMED`** |
| `S7B-6` | `S7B_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart` | `+2.8130 +/- 2.4440` | `+3.0679` `[-1.7203, +5.7912]` | `[+1.6692, +3.9568]` | `[+1.7324, +3.8326]` | `18/0/2` | `5.9128e-05` (`62/1048576`) | `0.000237` | `0.000402` | `0.000124` | **`CONFIRMED`** |

---

## 4. Per-Arm Absolute Performance (Fair Non-Zero Matched Primary Controls)

| Rung | Intact Arm (Mean +/- SD [Min, Max]) | Primary Control (Mean +/- SD [Min, Max]) | Mechanistic / Secondary Readout |
|---|---:|---:|---|
| `S7B-1` | `+10.3970 +/- 1.1349` `[5.981, 11.191]` | FlatAdditive: `+5.0602 +/- 4.3981` `[0.000, 10.834]` | Goals: `80/80` vs `41/80`; Bounded Path: `1.226` vs `10.794`; Detour: `0.025` vs `0.500` |
| `S7B-2` | `+15.3892 +/- 2.3836` `[11.562, 18.257]` | UnconditionalWSeq: `+5.5276 +/- 0.0638` `[5.429, 5.632]` | Side-Door Rate: `1.000` vs `0.000` (`Uncond` Far Goals: `60/60`; `scent_range = 0.28`) |
| `S7B-3` | `+2.6042 +/- 1.9493` `[0.000, 6.204]` | IsotropicExposure: `+2.0322 +/- 2.0608` `[0.000, 6.071]` | Goals: `27/60` vs `21/60`; Discovery Ticks: `193.1` vs `204.8` |
| `S7B-4` | `+4.1479 +/- 1.2808` `[1.718, 5.530]` | SymmetricWhisker: `+3.9235 +/- 1.3728` `[0.000, 5.633]` | Open Arena: Intact `+3.847` vs Sym `+3.417` vs Fixed `+1.918`; Chiral Cap Dense->Open: `0.877` -> `0.862` |
| `S7B-5` | `+15.0920 +/- 2.3737` `[8.008, 19.303]` | IsolatedPerBank: `+10.1737 +/- 4.7540` `[2.764, 17.439]` | Decoys: `20` vs `95`; Realloc Ratio: `0.842` vs `0.417`; Post-Switch Toxins: `0` vs `0` |
| `S7B-6` | `+4.3207 +/- 1.9549` `[0.000, 5.837]` | NoPortalSymRestart: `+1.5077 +/- 1.1732` `[0.000, 3.528]` | Single-Factor `alpha=1.0`: `+0.000` (Floors: `4.10` vs `6.00`); Order Rate: `0.800` vs `0.383` |

---

## 5. Distinct Non-Duplicate Secondary & Mechanistic Contrasts (BH-FDR `q = 0.05`)

| Contrast | Mean Diff +/- SD | Wins/Ties/Losses | Exact DP Wilcoxon `p` | BH `q` |
|---|---:|---:|---:|---:|
| `S1_S7B_1_CaptureBoundedPathReduction` | `+9.5684 +/- 8.1288` | `19/0/1` | `5.7220e-06` | `1.1444e-05` |
| `S2_S7B_2_SideDoorwayCaptureRate` | `+1.0000 +/- 0.0000` | `20/0/0` | `1.9073e-06` | `1.1444e-05` |
| `S3_S7B_3_DiscoveryTicksSaved` | `+11.8000 +/- 84.2963` | `10/1/9` | `0.798252` | `0.798252` |
| `S4_S7B_4_OpenArena_Release_vs_FixedBoundaryGlide` | `+1.9290 +/- 3.5852` | `13/2/5` | `0.038490` | `0.046188` |
| `S5_S7B_5_ObsoleteDecoysAvoided` | `+3.7500 +/- 4.8545` | `15/3/2` | `0.001007` | `0.001511` |
| `S6_S7B_6_SingleFactorResonator_Alpha018_vs_Alpha100` | `+4.3207 +/- 1.9549` | `19/1/0` | `3.8147e-06` | `1.1444e-05` |
| `S7_R3_FullState_ByteRoundtripExact` (exact invariant across 16 arrays + thermo accumulators, all 3 arms) | `max_err = 0.0e+00` | `20/0/0 exact` | `N/A (exact)` | `PASS` |

---

## 6. Per-Seed Primary Contrast Table

| Seed | `S7B-1` | `S7B-2` | `S7B-3` | `S7B-4` | `S7B-5` | `S7B-6` | Crossings | Lyap Viol | SM `logdet` Err |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `42611` | `+10.716` | `+12.801` | `-0.320` | `+1.508` | `-9.334` | `-1.720` | `0` | `0` | `6.04e-13` |
| `42612` | `+5.981` | `+7.276` | `-2.154` | `+1.760` | `+1.252` | `+5.733` | `0` | `0` | `1.00e-12` |
| `42613` | `+1.252` | `+11.211` | `+2.063` | `-0.340` | `+15.369` | `+1.980` | `0` | `0` | `6.47e-13` |
| `42614` | `+11.155` | `+12.776` | `+0.000` | `-3.673` | `+6.232` | `+1.980` | `0` | `0` | `9.24e-13` |
| `42615` | `+7.312` | `+7.570` | `+6.204` | `-1.869` | `+11.437` | `+5.765` | `0` | `0` | `5.83e-13` |
| `42616` | `+2.518` | `+11.118` | `+1.889` | `+0.089` | `+2.468` | `+5.791` | `0` | `0` | `9.52e-13` |
| `42617` | `+10.707` | `+7.525` | `+6.175` | `+1.742` | `+11.146` | `+0.117` | `0` | `0` | `6.79e-13` |
| `42618` | `+0.985` | `+11.569` | `-4.094` | `-3.685` | `+9.971` | `+2.273` | `0` | `0` | `4.12e-13` |
| `42619` | `+2.497` | `+7.272` | `+2.112` | `-0.089` | `+2.519` | `+0.065` | `0` | `0` | `4.90e-13` |
| `42620` | `+11.191` | `+12.136` | `+3.834` | `+0.189` | `+9.708` | `+5.755` | `0` | `0` | `6.04e-13` |
| `42621` | `+10.188` | `+11.699` | `+1.701` | `-0.050` | `+2.433` | `+3.785` | `0` | `0` | `1.81e-12` |
| `42622` | `+5.616` | `+12.383` | `-0.465` | `+1.745` | `+10.225` | `+2.136` | `0` | `0` | `7.10e-13` |
| `42623` | `+11.094` | `+7.484` | `+5.762` | `+0.027` | `+2.726` | `+5.759` | `0` | `0` | `1.14e-12` |
| `42624` | `+5.727` | `+7.544` | `-3.764` | `-0.009` | `+0.917` | `+4.204` | `0` | `0` | `4.55e-13` |
| `42625` | `+0.977` | `+11.819` | `-3.832` | `-0.121` | `+7.302` | `+2.390` | `0` | `0` | `6.22e-13` |
| `42626` | `-0.418` | `+11.955` | `-0.073` | `+0.207` | `-2.915` | `+3.746` | `0` | `0` | `4.44e-13` |
| `42627` | `+5.520` | `+11.846` | `-1.941` | `-0.106` | `+7.441` | `-1.525` | `0` | `0` | `6.04e-13` |
| `42628` | `+3.114` | `+7.757` | `+0.146` | `+5.530` | `+2.720` | `+3.869` | `0` | `0` | `5.33e-13` |
| `42629` | `+0.202` | `+5.997` | `+0.296` | `+0.009` | `+6.647` | `+4.026` | `0` | `0` | `4.76e-13` |
| `42630` | `+0.402` | `+7.497` | `-2.099` | `+1.624` | `+0.104` | `+0.130` | `0` | `0` | `5.54e-13` |
