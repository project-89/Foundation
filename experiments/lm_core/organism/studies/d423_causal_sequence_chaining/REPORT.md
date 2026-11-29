# Stage 6B Confirmatory Report: `d423_causal_sequence_chaining`

## 1. Executive Summary

Stage 6B (`d423_causal_sequence_chaining`) empirically evaluates the unified **Zero-(x,y)-GPS Position (egocentric relative geometry + local landmark orientation + anonymous 8D complex `regime_sig`)** pure-physics `GeneralizedSequentialMind` directly realizing Wave 10 `CausalSequenceChaining.lean` Theorems 1-8 across 6 continuous walled 2D sequential-reasoning benchmarks: `SQ1` (4-wing symmetric starfish hub, `24` interior walls locked, Theorem 8), `SQ2` (3-floor `K = 2` deep sequential chain, `25` interior walls locked, Theorem 6), `SQ3` (hazard-chasm neutralization + secret goal relocation to open Floor-0 lobby, `25` interior walls locked, Theorem 4 vs Theorem 7), `SQ4` (long serpentine `6x6` corridor, `25` interior walls, high screening `kappa/D` + elevated drift, Theorems 2 & 3), `SQ5` (long-corridor 2-stage causal maze, `25` interior walls locked, regime-partitioned vs terminal-only `W_seq` flush, Theorem 1), and `SQ6` (generalized order-dependent combination lock `alpha -> beta != beta -> alpha` with dead-end Regime 3 + full `R3` multi-floor byte kill-and-restart, `20` interior walls locked).

**Honest Observation & Architecture Disclosure:** The organism receives ZERO `(x, y)` world GPS coordinates, ZERO semantic labels (`key`/`door`/`bridge`/`stage`), and strictly sanitized consequences `{"outcome_shock", "starved"}`. Its observation contains egocentric noisy odometry, 8 wall-occluded whiskers, 4x8 wall-occluded anonymous chemical receptors, 32D wall-occluded local landmarks (`16` isotropic + `16` local orientation), metabolic scalars, and an anonymous unit-norm 8D complex phase vector `regime_sig`. All paired arms share identically sized `MAX_FLOORS = 6` allocations and bit-identical initial RNG.

**Overall Preregistered Confirmatory Verdict (`n = 20` fresh disjoint seeds `42311..42330`, `m = 6` Holm-Bonferroni `alpha = 0.05`):** **`PASS (6/6 CONFIRMED)`**

### Rung-by-Rung Outcome Summary
- **`SQ1` (`SQ1_Starfish4Wing_CoupledProduct_vs_Myopic`): `CONFIRMED`** — Mean Diff = `+3.2753 +/- 2.2041`, Wins/Ties/Losses = `17/2/1`, Exact DP Wilcoxon `p = 1.5259e-05`, Holm Adj `p = 7.6294e-05`.
- **`SQ2` (`SQ2_Deep3FloorChain_Coupled_vs_Depth1Truncated`): `CONFIRMED`** — Mean Diff = `+1.1225 +/- 1.4988`, Wins/Ties/Losses = `11/8/1`, Exact DP Wilcoxon `p = 0.001465`, Holm Adj `p = 0.002930`.
- **`SQ3` (`SQ3_BridgeRelocationSelfHeal_Coupled_vs_DecoupledMaxPeak`): `CONFIRMED`** — Mean Diff = `+4.1335 +/- 2.7764`, Wins/Ties/Losses = `14/6/0`, Exact DP Wilcoxon `p = 0.000122`, Holm Adj `p = 0.000366`.
- **`SQ4` (`SQ4_LongCorridor_DirectedWSeq_vs_SymmetrizedWSeq`): `CONFIRMED`** — Mean Diff = `+2.7514 +/- 2.0342`, Wins/Ties/Losses = `15/5/0`, Exact DP Wilcoxon `p = 6.1035e-05`, Holm Adj `p = 0.000244`.
- **`SQ5` (`SQ5_CrossRegimeCredit_Partitioned_vs_TerminalFlush`): `CONFIRMED`** — Mean Diff = `+2.2404 +/- 2.9072`, Wins/Ties/Losses = `16/1/3`, Exact DP Wilcoxon `p = 0.002022`, Holm Adj `p = 0.002930`.
- **`SQ6` (`SQ6_OrderLock_CoupledProduct_vs_OrderBlindSingleFloor`): `CONFIRMED`** — Mean Diff = `+4.4455 +/- 1.5169`, Wins/Ties/Losses = `20/0/0`, Exact DP Wilcoxon `p = 1.9073e-06`, Holm Adj `p = 1.1444e-05`.

---

## 2. Cryptographic Provenance, Runtime Organ Activations & Invariants

- **PREREG_LOCK.json SHA-256:** `11faa04af15251b79a364f650d67743ca6e0b715a3cae1bfd961543f7df48f2b` (locked `2026-11-29T20:33:25Z`, disk scan `fresh_files_present_at_lock = []`)
- **Locked Code & Dev Artifact Integrity:** `ALL MATCH (10/10)`
- **Seed Disjointness & Pure-Physics AST Hygiene:** `clean = True` (`17943` JSON / `2045` Python scanned; `0` overlaps; `0` bare asserts; pure-physics AST clean = `True`).
- **Strict Zero-(x,y)-GPS Observation & Sanitized Consequence Checks:** `201,040` obs checks and `201,040` sanitized cons checks across `201,040` unique ticks (`all_ok = True`).
- **Tunnel-Proof Per-Leg Wall Integrity:** `0` crossings across `201,040` unique ticks and `197,047` individual movement legs.
- **Coupled Multi-Floor Product-Graph Lyapunov Descent:** `0` violations across `5,929,994` total relaxation substeps (`3,364,784` multi-floor product-graph substeps).
- **EP Convergence, Hermiticity & Capital Budget:** `max_ep_relax_res = 1.000e-08`, `ep_unconverged_count = 0`, `max_hermiticity_err = 0.0e+00`, `max_capital_sq_observed = 0.240059 <= 0.96`.
- **15-Term A&S 9.7.1 Bessel Accuracy (`kappa in [0, 100]`):** `max_log_i0_abs_err = 2.303e-16`, `max_i1_i0_abs_err = 5.551e-16` (`passed = True`).
- **Exact `+/-beta` Boltzmann EP Gradcheck (`Seed 42311`):** `body_C` cosine = `1.0000000000`, `O(beta^2)` = `4.0x / 4.0001x`.
- **Runtime-Exact Pillar Invariants (`Seed 0`):** `passed = True`, zero-bleed attenuation = `1.30e+06x` (`gx=0` exact `[0.0, 0.0]`), 3-floor product-graph Lyapunov viol = `0` (dead-end Floor 3 = `0.0`), relocation Thm 7 flux = `-8.623e-02`, matched init RNG max diff = `0.0e+00`, `ChiralRing` `min I_chiral = 0.81986 > 0`, all Triggers/Pads direct reward = `0.0`, `S7` `R3` multi-floor byte round-trip err = `0.0e+00`.
- **Non-Zero Runtime Organ Activations (Summed Across `20` Fresh Seeds):** `floors_carved = 151`, `portals_learned = 524`, `intact_product_graph_substeps = 1,370,116`, `SQ3` surprise openings = `35` (local `W_seq` depressions = `15`), `SQ4` `W_seq` updates = `50`, `SQ5` Floor-0 `W_seq` updates = `58` (`TerminalFlushOnly` Floor-0 norm sum = `0.0e+00`).
- **Bit-Exact `python3` vs `python3 -O` Parity (`Seed 42311`):** `identical = True`, `pooled_vs_parity_seed0_exact = True`, SHA-256 = `b316f5443d316b18ef485fd833c840e88df342cccb5e0694dd36c29b0e459274`.

---

## 3. Preregistered Confirmatory Family (`m = 6`, Holm-Bonferroni `alpha = 0.05`)

| Rung | Contrast | Mean Diff +/- SD | Median [Min, Max] | Student-t 95% CI | Bootstrap 95% CI | Wins/Ties/Losses | Exact DP Wilcoxon `p` | Holm Adj `p` | Exact Sign `p` | Exact Perm `p` | Verdict |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---|
| `SQ1` | `SQ1_Starfish4Wing_CoupledProduct_vs_Myopic` | `+3.2753 +/- 2.2041` | `+3.1348` `[-0.0226, +6.0435]` | `[+2.2437, +4.3068]` | `[+2.3258, +4.2042]` | `17/2/1` | `1.5259e-05` (`4/262144`) | `7.6294e-05` | `0.000145` | `1.5260e-05` | **`CONFIRMED`** |
| `SQ2` | `SQ2_Deep3FloorChain_Coupled_vs_Depth1Truncated` | `+1.1225 +/- 1.4988` | `+0.8130` `[-1.6104, +3.8136]` | `[+0.4211, +1.8239]` | `[+0.4897, +1.7699]` | `11/8/1` | `0.001465` (`6/4096`) | `0.002930` | `0.006348` | `0.001465` | **`CONFIRMED`** |
| `SQ3` | `SQ3_BridgeRelocationSelfHeal_Coupled_vs_DecoupledMaxPeak` | `+4.1335 +/- 2.7764` | `+5.8942` `[+0.0000, +5.9483]` | `[+2.8341, +5.4329]` | `[+2.9503, +5.3134]` | `14/6/0` | `0.000122` (`2/16384`) | `0.000366` | `0.000122` | `0.000122` | **`CONFIRMED`** |
| `SQ4` | `SQ4_LongCorridor_DirectedWSeq_vs_SymmetrizedWSeq` | `+2.7514 +/- 2.0342` | `+3.5228` `[+0.0000, +5.4851]` | `[+1.7994, +3.7034]` | `[+1.8684, +3.6116]` | `15/5/0` | `6.1035e-05` (`2/32768`) | `0.000244` | `6.1040e-05` | `6.1040e-05` | **`CONFIRMED`** |
| `SQ5` | `SQ5_CrossRegimeCredit_Partitioned_vs_TerminalFlush` | `+2.2404 +/- 2.9072` | `+2.2779` `[-3.6903, +5.8251]` | `[+0.8798, +3.6010]` | `[+0.9596, +3.4483]` | `16/1/3` | `0.002022` (`1060/524288`) | `0.002930` | `0.004425` | `0.003616` | **`CONFIRMED`** |
| `SQ6` | `SQ6_OrderLock_CoupledProduct_vs_OrderBlindSingleFloor` | `+4.4455 +/- 1.5169` | `+4.7527` `[+0.2097, +5.8316]` | `[+3.7356, +5.1554]` | `[+3.7573, +5.0502]` | `20/0/0` | `1.9073e-06` (`2/1048576`) | `1.1444e-05` | `1.9100e-06` | `1.9100e-06` | **`CONFIRMED`** |

---

## 4. Per-Arm Absolute Performance (Intact Arms Strictly Above `0.0` Idle Floor)

| Rung | Intact Arm (Mean +/- SD) | Primary Control (Mean +/- SD) | Additional Control / Mechanistic Metric |
|---|---:|---:|---|
| `SQ1` | `+5.1375 +/- 1.9812` | Myopic: `+1.8623 +/- 1.8134` | First-Wing Hub Acc: Intact `0.850` vs Myopic `0.217` |
| `SQ2` | `+2.0769 +/- 2.2468` | Depth1: `+0.9544 +/- 1.3223` | Myopic: `+0.2559`, Carved Floors: `3.00` |
| `SQ3` | `+4.1335 +/- 2.7764` | DecoupledMaxPeak: `+0.0000 +/- 0.0000` | Wasted Detours (Lives 3-5): Intact `0.90` vs Decoupled `3.00` |
| `SQ4` | `+2.7514 +/- 2.0342` | Symmetrized: `+0.0000 +/- 0.0000` | NoWSeq: `+1.4511 +/- 1.6852` |
| `SQ5` | `+3.5572 +/- 2.1158` | TerminalFlush: `+1.3168 +/- 1.6112` | `||W_seq[0]||_F`: Intact `4.535` vs Terminal `0.000` |
| `SQ6` | `+5.4825 +/- 0.6137` | OrderBlind: `+1.0370 +/- 1.2937` | Correct Order Rate: Intact `0.983` vs Blind `0.383` (Floors: `3.55`) |

---

## 5. Secondary & Mechanistic Ablation Contrasts (BH-FDR `q = 0.05`)

| Contrast | Mean Diff +/- SD | Wins/Ties/Losses | Exact DP Wilcoxon `p` | BH `q` |
|---|---:|---:|---:|---:|
| `S1_SQ1_FirstWingHubAccuracy` | `+0.6333 +/- 0.3403` | `17/3/0` | `1.5259e-05` | `3.0518e-05` |
| `S2_SQ2_Deep3Floor_vs_Myopic` | `+1.8210 +/- 2.2198` | `11/8/1` | `0.002441` | `0.002930` |
| `S3_SQ3_WastedTriggerDetours_Decoupled_minus_Coupled` | `+2.1000 +/- 1.4105` | `14/6/0` | `0.000122` | `0.000183` |
| `S4_SQ4_DirectedWSeq_vs_NoWSeq` | `+1.3003 +/- 1.9666` | `15/3/2` | `0.005569` | `0.005569` |
| `S5_SQ5_Floor0_WSeqNorm_Partitioned_vs_Terminal` | `+4.5349 +/- 1.4174` | `20/0/0` | `1.9073e-06` | `1.1444e-05` |
| `S6_SQ6_CorrectOrderRate` | `+0.6000 +/- 0.2981` | `18/2/0` | `7.6294e-06` | `2.2888e-05` |
| `S7_R3_MultiFloor_ByteRoundtripExact` (exact invariant) | `max_err = 0.0e+00` | `20/0/0 exact` | `N/A (exact)` | `PASS` |

---

## 6. Per-Seed Primary Contrast Table

| Seed | `SQ1` | `SQ2` | `SQ3` | `SQ4` | `SQ5` | `SQ6` | Crossings | Lyap Viol |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `42311` | `+5.868` | `+0.000` | `+0.000` | `+0.000` | `+3.720` | `+3.988` | `0` | `0` |
| `42312` | `+5.817` | `+1.621` | `+5.905` | `+3.578` | `+2.150` | `+2.305` | `0` | `0` |
| `42313` | `+3.901` | `+0.000` | `+0.000` | `+0.000` | `+5.825` | `+5.765` | `0` | `0` |
| `42314` | `+6.010` | `+0.000` | `+5.905` | `+5.472` | `-1.585` | `+5.773` | `0` | `0` |
| `42315` | `+0.367` | `-1.610` | `+5.840` | `+0.000` | `-3.404` | `+3.938` | `0` | `0` |
| `42316` | `+2.210` | `+1.959` | `+5.883` | `+3.591` | `+1.760` | `+5.530` | `0` | `0` |
| `42317` | `+0.000` | `+1.626` | `+5.927` | `+3.661` | `+5.673` | `+3.821` | `0` | `0` |
| `42318` | `+2.278` | `+0.000` | `+0.000` | `+1.758` | `+1.942` | `+5.375` | `0` | `0` |
| `42319` | `+5.795` | `+2.089` | `+0.000` | `+5.222` | `+2.406` | `+5.647` | `0` | `0` |
| `42320` | `+6.043` | `+0.000` | `+0.000` | `+3.652` | `+3.694` | `+3.955` | `0` | `0` |
| `42321` | `+6.043` | `+2.146` | `+5.905` | `+0.000` | `+0.093` | `+5.832` | `0` | `0` |
| `42322` | `+2.058` | `+0.000` | `+0.000` | `+3.670` | `+0.357` | `+3.875` | `0` | `0` |
| `42323` | `-0.023` | `+1.735` | `+5.927` | `+5.090` | `+3.698` | `+5.609` | `0` | `0` |
| `42324` | `+4.121` | `+3.814` | `+5.883` | `+1.798` | `+5.498` | `+5.756` | `0` | `0` |
| `42325` | `+2.092` | `+3.564` | `+5.948` | `+1.806` | `+5.491` | `+0.210` | `0` | `0` |
| `42326` | `+2.346` | `+0.000` | `+5.905` | `+1.609` | `+0.000` | `+5.576` | `0` | `0` |
| `42327` | `+2.369` | `+3.704` | `+5.927` | `+3.468` | `+1.897` | `+3.754` | `0` | `0` |
| `42328` | `+4.093` | `+0.005` | `+5.883` | `+0.000` | `+5.502` | `+4.131` | `0` | `0` |
| `42329` | `+0.000` | `+1.798` | `+5.905` | `+5.485` | `-3.690` | `+5.710` | `0` | `0` |
| `42330` | `+4.116` | `+0.000` | `+5.927` | `+5.169` | `+3.783` | `+2.363` | `0` | `0` |
