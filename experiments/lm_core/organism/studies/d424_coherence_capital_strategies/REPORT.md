# Stage 7 Confirmatory Report: `d424_coherence_capital_strategies`

## 1. Executive Summary

Stage 7 (`d424_coherence_capital_strategies`) empirically evaluates the pure-physics **Zero-(x,y)-GPS `CoherenceCapitalOrganism`** directly realizing `DESIGN 11.394` and Wave 11 `EmbodiedCoherenceCapital.lean` (Theorems 1-6) across 6 single-factor, gain-matched, cap-matched, restart-matched confirmatory rungs (`CC7-1..CC7-6`) with ZERO controls pinned at the `0.0000` idle floor:
- **`CC7-1`** (`shortcut_corridor_reloc`, `28` interior walls): Shared-pool metabolic-efficiency `W_seq` habit pruning (`Wave 11 Thm 6`) vs matched-cap flat additive `W_seq`.
- **`CC7-2`** (`multidoor_habit_corridor`, `27` Phase-1 interior walls): Free-energy / field-SNR arbitration (`psi` vs `W_seq` vs `I_t`) vs matched-gain unconditional `W_seq`.
- **`CC7-3`** (`multiroom_hidden_reloc`, `22` interior walls): Active Sherman-Morrison geometric information gain `I_t` (`Wave 11 Thm 5`) vs matched-budget isotropic exposure.
- **`CC7-4`** (`chiral_labyrinth` `20` walls -> `open_arena_interior` `0` walls): Emergent whisker-coupled chiral sensorimotor modes (`ChiralRing` + `BudgetRule`) vs symmetric whiskers (`S4`: dense-to-open context switching vs fixed wall-hugging).
- **`CC7-5`** (`shifting_banks_foraging`, `20` interior walls, active toxin + 2 bank switches under binding cap `0.06`): Global shared-pool cross-bank EP capital reallocation (`Wave 11 Thm 6`, resolving `d421 C6`) vs isolated per-bank clips.
- **`CC7-6`** (`noisy_order_lock_arena`, `20` interior walls locked, `sigma_reg = 0.58`, `dropout = 0.25`): Continuous phase-lock complex regime resonator multi-floor chaining with `max_floors = 6` and symmetric `R3` byte kill-and-restart on ALL arms (`S6`: single-factor `phase_resonator` vs `raw_unfiltered`, resolving `d423 N2` & `N3`).

**Honest Scope & Disclosure:** Zero `(x, y)` world GPS, zero semantic task words (`key`/`door`/`bridge`/`stage`/`corner`/`wall_follow`) inside `d424_engine.py`, zero AI/ML libraries, zero discrete graph search, zero pickle, and zero bare `assert`s. Cut conductance bonds floor at `g_min = 1e-6` (exact zero-bleed holds for the gradient stencil at `gx = 0`, with `> 1e5x` attenuation at `g_min`). Note that runtime EP `max_ep_kappa` stays below the `26.0` asymptotic Bessel switch point (the asymptotic branch is verified to `< 1e-15` across `kappa in [0, 100]` in `verify_bessel_accuracy`).

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `42441..42460`, `m = 6` Holm-Bonferroni `alpha = 0.05`):** **`PARTIAL / FAIL (3/6 CONFIRMED)`**

### Rung-by-Rung Outcome Summary
- **`CC7-1` (`CC7_1_HabitPruning_SharedPool_vs_FlatAdditive`): `NOT_CONFIRMED`** — Mean Diff = `+1.8542 +/- 3.9093`, Wins/Ties/Losses = `13/0/7`, Exact DP Wilcoxon `p = 0.105398`, Holm Adj `p = 0.316195`.
- **`CC7-2` (`CC7_2_Arbitration_SNR_vs_UnconditionalWSeq`): `CONFIRMED`** — Mean Diff = `+8.8586 +/- 2.5014`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.
- **`CC7-3` (`CC7_3_InfoGain_SM_vs_IsotropicExposure`): `NOT_CONFIRMED`** — Mean Diff = `-0.1486 +/- 2.0538`, Wins/Ties/Losses = `11/0/9`, Exact DP Wilcoxon `p = 0.898317`, Holm Adj `p = 0.898317`.
- **`CC7-4` (`CC7_4_ChiralModes_SharedPool_vs_SymmetricWhisker`): `NOT_CONFIRMED`** — Mean Diff = `+0.2039 +/- 1.6788`, Wins/Ties/Losses = `14/0/6`, Exact DP Wilcoxon `p = 0.230513`, Holm Adj `p = 0.461025`.
- **`CC7-5` (`CC7_5_CrossBankCapital_SharedPool_vs_IsolatedClips`): `CONFIRMED`** — Mean Diff = `+4.4239 +/- 3.1304`, Wins/Ties/Losses = `19/0/1`, Exact DP Wilcoxon `p = 1.3351e-05`, Holm Adj `p = 6.6757e-05`.
- **`CC7-6` (`CC7_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart`): `CONFIRMED`** — Mean Diff = `+1.3087 +/- 1.8349`, Wins/Ties/Losses = `14/4/2`, Exact DP Wilcoxon `p = 0.001678`, Holm Adj `p = 0.006714`.

---

## 2. Cryptographic Provenance, Wave-11 Invariants & Runtime Organ Activations

- **PREREG_LOCK.json SHA-256:** `67472a7d9fe079006c8f1f55e0ff67bd09902eb58dbb3d4d77a78478fd8e3b15` (locked `2026-11-30T00:18:29Z`, disk scan `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (10/10)`
- **Seed Disjointness, Zero-Semantic Engine & Pure-Physics AST Hygiene:** `clean = True` (`17950` JSON / `2055` Python scanned; `0` overlaps; `0` bare asserts; engine semantic hits = `{}`; pure-physics AST clean = `True`).
- **Strict Zero-(x,y)-GPS Observation & Sanitized Consequence Checks:** `225,312` obs checks and `225,312` sanitized cons checks across `225,312` unique ticks (`all_ok = True`).
- **Tunnel-Proof Per-Leg Wall Integrity:** `0` crossings across `225,312` unique ticks and `209,389` individual movement legs.
- **Coupled Multi-Floor & Single-Floor Lyapunov Descent:** `0` violations across `7,220,570` total relaxation substeps (strictly multi-floor `n_carved >= 2` substeps: `1,546,156`; total PDE substeps: `7,220,570`).
- **Exact Sherman-Morrison Matrix Determinant Lemma (`Wave 11 Thm 5`):** `max |log det S_T - log det S_0 - sum I_t| = 3.794e-12 < 1e-10`; open-system thermodynamic ledger `min(beta W + sum I_t - scale Delta_C) = +27.4002 >= 0`.
- **EP Convergence & Hermiticity:** `max_ep_relax_res = 1.000e-08`, `ep_unconverged_count = 0`, `max_hermiticity_err = 0.0e+00`, runtime `max_ep_kappa = 8.070`.
- **15-Term A&S 9.7.1 Bessel Accuracy (`kappa in [0, 100]`):** `max_log_i0_abs_err = 2.303e-16`, `max_i1_i0_abs_err = 5.551e-16` (`passed = True`).
- **Exact `+/-beta` Boltzmann EP Gradcheck (`Seed 42441`):** `body_C` cosine = `1.0000000000`, `O(beta^2)` = `3.9993x / 4.0005x`.
- **Runtime-Exact Pillar Invariants (`Seed 42441`):** `passed = True`, zero-bleed attenuation = `7.75e+05x`, `depth1_isolation = True`, SM `logdet_err = 2.842e-14`, shared-pool `lambda = 0.4189` (Bank 2 drained `0.32 -> 0.1448` vs isolated `0.3200`), SNR lat steer `[0.8533, 0.2416]`, matched init RNG max diff = `0.0e+00`, `S7` `R3` full-state byte round-trip err = `0.0e+00`.
- **Active Dynamic `ChiralRing` & Non-Zero Pillar Activations (Summed Across `20` Fresh Seeds):** `I_chiral` range `[min, max] = [0.82361, 1.08477]` (dynamic span `0.26116 > 0`), `wseq_pruning_events = 30,878`, `snr_habit_suppressions = 12,563`, `sm_total_info_gain = 9435.38`, `mode_updates = 79,391`, `ep_lambda_sum = 13.719`, `metabolic_work_tracked = 258.07`, `CC7-5` toxins encountered = `25`, `CC7-6` triggers/pads direct reward = `0.0`.
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 42441`):** `identical = True`, `pooled_vs_parity_seed0_exact = True`, SHA-256 = `ab0f1335de207e1065b6e952c9e8ea42363839983c037ae557cae38274934768`.

---

## 3. Preregistered Confirmatory Family (`m = 6`, Holm-Bonferroni `alpha = 0.05`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI | Wins/Ties/Losses | Exact DP Wilcoxon `p` | Holm Adj `p` | Exact Sign `p` | Exact Perm `p` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---|
| `CC7-1` | `CC7_1_HabitPruning_SharedPool_vs_FlatAdditive` | `+1.8542 +/- 3.9093` | `+0.8969` `[-2.4397, +10.4253]` | `[+0.0246, +3.6838]` | `[+0.2580, +3.5943]` | `13/0/7` | `0.105398` (`110518/1048576`) | `0.316195` | `0.263176` | `0.046698` | **`NOT_CONFIRMED`** |
| `CC7-2` | `CC7_2_Arbitration_SNR_vs_UnconditionalWSeq` | `+8.8586 +/- 2.5014` | `+9.6257` `[+0.2150, +10.6348]` | `[+7.6879, +10.0293]` | `[+7.6764, +9.7913]` | `20/0/0` | `1.9073e-06` (`2/1048576`) | `1.1444e-05` | `1.9100e-06` | `1.9100e-06` | **`CONFIRMED`** |
| `CC7-3` | `CC7_3_InfoGain_SM_vs_IsotropicExposure` | `-0.1486 +/- 2.0538` | `+0.1593` `[-4.0856, +3.3105]` | `[-1.1098, +0.8126]` | `[-1.0432, +0.7190]` | `11/0/9` | `0.898317` (`941954/1048576`) | `0.898317` | `0.823803` | `0.751438` | **`NOT_CONFIRMED`** |
| `CC7-4` | `CC7_4_ChiralModes_SharedPool_vs_SymmetricWhisker` | `+0.2039 +/- 1.6788` | `+0.1855` `[-3.6875, +4.1750]` | `[-0.5818, +0.9896]` | `[-0.5061, +0.9224]` | `14/0/6` | `0.230513` (`241710/1048576`) | `0.461025` | `0.115318` | `0.604023` | **`NOT_CONFIRMED`** |
| `CC7-5` | `CC7_5_CrossBankCapital_SharedPool_vs_IsolatedClips` | `+4.4239 +/- 3.1304` | `+4.4212` `[-2.3698, +10.7262]` | `[+2.9588, +5.8889]` | `[+3.0819, +5.7491]` | `19/0/1` | `1.3351e-05` (`14/1048576`) | `6.6757e-05` | `4.0050e-05` | `1.5260e-05` | **`CONFIRMED`** |
| `CC7-6` | `CC7_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart` | `+1.3087 +/- 1.8349` | `+1.1575` `[-1.9380, +4.0125]` | `[+0.4500, +2.1675]` | `[+0.5363, +2.0937]` | `14/4/2` | `0.001678` (`110/65536`) | `0.006714` | `0.004181` | `0.004425` | **`CONFIRMED`** |

---

## 4. Per-Arm Absolute Performance (Fair Non-Zero Matched Controls)

| Rung | Intact Arm (Mean +/- SD [Min, Max]) | Primary Control (Mean +/- SD [Min, Max]) | Mechanistic / Secondary Readout |
|---|---:|---:|---|
| `CC7-1` | `+6.1365 +/- 3.7342` `[0.593, 11.807]` | FlatAdditive: `+4.2823 +/- 3.5552` `[0.000, 10.545]` | Path: `6.119` vs `10.894`; Detour rate: `0.487` vs `0.613` |
| `CC7-2` | `+15.3362 +/- 0.9457` `[14.078, 16.250]` | UnconditionalWSeq: `+6.4776 +/- 2.0063` `[5.604, 14.361]` | Side-Door Rate: `1.000` vs `0.133` (`Uncond` Far Goals: `52/60`) |
| `CC7-3` | `+4.7417 +/- 1.5832` `[1.827, 6.355]` | IsotropicExposure: `+4.8903 +/- 1.3288` `[2.167, 6.418]` | Mean Discovery Ticks: `198.6` vs `168.2` |
| `CC7-4` | `+4.5279 +/- 1.2984` `[1.719, 5.935]` | SymmetricWhisker: `+4.3240 +/- 1.6338` `[0.000, 5.797]` | Open Arena: Intact `+3.688` vs FixedWall `+1.038`; Chiral Cap Dense->Open: `0.164` -> `0.051` |
| `CC7-5` | `+12.9101 +/- 1.9311` `[8.560, 16.250]` | IsolatedPerBank: `+8.4862 +/- 2.9077` `[5.256, 16.250]` | Capital Realloc Ratio: `0.827` vs `0.416`; Decoys: `27` vs `99`; Toxins: `0` vs `2` |
| `CC7-6` | `+3.6806 +/- 1.9352` `[0.000, 5.928]` | NoPortalSymRestart: `+2.3718 +/- 1.4671` `[0.000, 5.645]` | UnfilteredRaw: `+0.000` (Floors: `4.05` vs `6.00`); Order Rate: `0.667` vs `0.483` |

---

## 5. Distinct Non-Duplicate Secondary & Mechanistic Contrasts (BH-FDR `q = 0.05`)

| Contrast | Mean Diff +/- SD | Wins/Ties/Losses | Exact DP Wilcoxon `p` | BH `q` |
|---|---:|---:|---:|---:|
| `S1_CC7_1_PathLengthReduction` | `+4.7751 +/- 5.7344` | `16/0/4` | `0.001986` | `0.002978` |
| `S2_CC7_2_SideDoorwayCaptureRate` | `+0.8667 +/- 0.2513` | `19/1/0` | `3.8147e-06` | `1.1444e-05` |
| `S3_CC7_3_DiscoveryTicksSaved` | `-30.4833 +/- 86.6560` | `9/0/11` | `0.311794` | `0.311794` |
| `S4_CC7_4_OpenArena_Switching_vs_FixedWallHug` | `+2.6505 +/- 3.4348` | `14/3/3` | `0.003159` | `0.003790` |
| `S5_CC7_5_CapitalReallocRatio` | `+0.4108 +/- 0.0450` | `20/0/0` | `1.9073e-06` | `1.1444e-05` |
| `S6_CC7_6_PhaseResonator_vs_UnfilteredRawNoisy` | `+3.6806 +/- 1.9352` | `18/2/0` | `7.6294e-06` | `1.5259e-05` |
| `S7_R3_FullState_ByteRoundtripExact` (exact invariant across 17 arrays, all 3 arms) | `max_err = 0.0e+00` | `20/0/0 exact` | `N/A (exact)` | `PASS` |

---

## 6. Per-Seed Primary Contrast Table

| Seed | `CC7-1` | `CC7-2` | `CC7-3` | `CC7-4` | `CC7-5` | `CC7-6` | Crossings | Lyap Viol | SM `logdet` Err |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `42441` | `-2.266` | `+6.263` | `-0.045` | `-1.884` | `+3.385` | `-1.681` | `0` | `0` | `1.32e-12` |
| `42442` | `-1.076` | `+8.720` | `-1.865` | `+0.393` | `+8.445` | `+0.000` | `0` | `0` | `2.60e-12` |
| `42443` | `+0.135` | `+10.632` | `+1.800` | `+0.228` | `+2.996` | `+0.000` | `0` | `0` | `1.05e-12` |
| `42444` | `-1.875` | `+8.742` | `+0.182` | `+2.028` | `+8.092` | `+0.292` | `0` | `0` | `2.24e-12` |
| `42445` | `+4.192` | `+8.836` | `-2.598` | `+1.976` | `+5.003` | `+2.152` | `0` | `0` | `1.35e-12` |
| `42446` | `+6.159` | `+7.351` | `+1.530` | `+0.108` | `+3.375` | `+3.925` | `0` | `0` | `1.22e-12` |
| `42447` | `-2.440` | `+10.477` | `-0.028` | `+0.306` | `+0.170` | `+2.052` | `0` | `0` | `1.56e-12` |
| `42448` | `+7.220` | `+10.436` | `+1.670` | `+0.274` | `+5.085` | `+0.000` | `0` | `0` | `1.86e-12` |
| `42449` | `+1.083` | `+10.475` | `-0.439` | `+4.175` | `+5.610` | `+4.013` | `0` | `0` | `2.07e-12` |
| `42450` | `+10.425` | `+10.578` | `+0.137` | `+1.600` | `+5.253` | `+2.022` | `0` | `0` | `8.67e-13` |
| `42451` | `+0.711` | `+10.619` | `+0.236` | `-1.513` | `-2.370` | `+0.257` | `0` | `0` | `1.32e-12` |
| `42452` | `+5.623` | `+6.412` | `-2.463` | `+0.041` | `+0.505` | `+0.000` | `0` | `0` | `1.58e-12` |
| `42453` | `-1.568` | `+10.415` | `+1.984` | `-0.257` | `+10.726` | `+2.517` | `0` | `0` | `1.11e-12` |
| `42454` | `-2.429` | `+0.215` | `-3.761` | `+1.719` | `+1.819` | `+0.101` | `0` | `0` | `4.40e-13` |
| `42455` | `+1.163` | `+10.524` | `+1.938` | `+0.144` | `+5.825` | `+2.084` | `0` | `0` | `1.02e-12` |
| `42456` | `+0.196` | `+10.598` | `-2.052` | `-0.087` | `+7.382` | `+0.192` | `0` | `0` | `1.10e-12` |
| `42457` | `+2.503` | `+8.739` | `+0.205` | `+0.303` | `+3.839` | `+2.325` | `0` | `0` | `1.52e-12` |
| `42458` | `-2.036` | `+8.039` | `-4.086` | `+0.057` | `+7.298` | `-1.938` | `0` | `0` | `3.79e-12` |
| `42459` | `+7.803` | `+10.635` | `+3.311` | `-1.844` | `+3.249` | `+4.013` | `0` | `0` | `3.16e-12` |
| `42460` | `+3.562` | `+8.465` | `+1.373` | `-3.688` | `+2.788` | `+3.850` | `0` | `0` | `2.57e-12` |
