# Wave 5 Track 5D (`d407_v1_true_holonomy`) — Confirmatory Report

**Preregistered Lock:** `2026-11-27T02:52:17Z` | **Fresh Seeds:** `286–300` (`n = 15`, disjoint from `221–285`) | **v1 Core Tree:** `792dbbc88011c661...`

All statistics use exact brute-force $2^m$ conditional sign-flip Wilcoxon p-values over doubled integer midranks (zeros dropped; zero asymptotic fallback) with Holm-Bonferroni FWER control (`m = 5`, $\alpha = 0.05$) and IUT conjunctions.

## 1. Verification & Provenance Gates (`G1–G6`)

| Gate | Check | Status | Key Evidence |
|---|---|---|---|
| G1 | Post-lock timeline (`start_utc`, `finish_utc`, `mtime > locked_utc`) | PASS | min start `2026-11-27T02:52:30Z`, 15/15 after lock |
| G2 | Locked script/N4/d1244 SHA-256 + 0 bare asserts | PASS | asserts={'true_holonomy_organ.py': 0, 'run_d407.py': 0, 'lock_prereg.py': 0, 'generate_report.py': 0}, emb_bad=0 |
| G3 | Pre-stream `< 32` & uncapped (`4096`) 0 saturation | PASS | max pre-stream=13, uncapped sat=0 |
| G4 | Live `v1` core unmodified & clean across all runs | PASS | tree=`792dbbc88011`, clean=True |
| G5 | Multi-seed N4 (`101`,`102`), cross-commit d401 & Bank-0/1 shared-slot gradchecks | PASS | bank0 cos=0.999996, bank1_shared zero_leak=True |
| G6 | H2 non-vacuity (`v1` digest changed & triggers `> 0` on 15/15 all 4 cells) | PASS | v1_chg=True, trigs_gt0=True |

## 2. Preregistered Confirmatory Summary (`H1–H5`, Holm `m = 5`)

| Endpoint | Description | Raw Exact $p$ | Holm $p$ | Verdict |
|---|---|---|---|---|
| **H1** | True holonomy (`U5b`, `U5c`, `U5`) vs `d403` + `G2`/`G2B` | `0.1630` | `0.3259` | **FAIL** |
| **H2** | `P5'` unconfounded 2x2 factorial (`F3>F4` & `F1>F4`) | `0.0001` | `0.0005` | **PASS** |
| **H3** | `M2'` shared-factor (`G2_B_shared`) & `SetA_bridge2` vs `d403` | `0.0027` | `0.0081` | **PASS** |
| **H4** | `P3b'` common-base 64-rep stream loss (learned `G2 >= 0.90`) | `0.2188` | `0.3259` | **FAIL** |
| **H5** | 64-rep uncapped false-trigger reduction (CB & E2E) + drift | `3.05e-05` | `0.0002` | **PASS** |

## 3. H1 — True Label-Free Plaquette Holonomy (`M1'`) & `U5_add6` FN Control

| Benchmark (64 reps/cue) | `M1'` (`plaquette_holonomy`) | `d403` (`plaquette_flatness`) | Exact Sign-Flip $p$ |
|---|---|---|---|
| `U5b` (7-edge frustrated) | `0/360` (`0.0000`) | `80/360` (`0.2222`) | `0.0312` (`1/32`, pos/neg/tie=5/0/10) |
| `U5c` (impossible, `cancel==1`) | `0/360` (`0.0000`) | `23/360` (`0.0639`) | — |
| `U5` (6-cycle arbitrary) | `0/540` (`0.0000`, fact=`0`) | — | — |
| `U5_add6` (FN control, `C4`-free $Z_4$) | factored `0/540`, flips `0/540` (FN=`1.0000`) | — | Specificity trade-off documented |
| `G2` pre-test / `G2_B_perm` disjoint | `G2=0.4509`, `G2B=0.0713` (`G2_post=0.4519`) | — | `G2 > 0.25`: `0.1630` (`5340/32768`) |

## 4. H2 — `P5'` Unconfounded 2x2 Common-Base Factorial (`live_v1_adv`)

| Cell (`arb_mode`, `comp_gate`) | `acc_coupled` | `acc_op_off` | `gap` | `mean g_v1` | `mean g_comp` | `mean J_eff` | Flips (help/hurt/neut) | Bridge/Block Trigs |
|---|---|---|---|---|---|---|---|---|
| `F1_full_hol` | `0.9074` | `0.9074` | `+0.0000` | `0.0505` | `0.0000` | `0.0000` | `0/1440` (`0/0/0`) | `0/1440` |
| `F2_full_none` | `0.9060` | `0.9074` | `-0.0014` | `0.0505` | `1.0000` | `0.0650` | `68/1440` (`18/20/30`) | `0/1440` |
| `F3_fixed_hol` | `0.9074` | `0.9074` | `+0.0000` | `1.0000` | `0.0000` | `0.0001` | `0/1440` (`0/0/0`) | `0/1440` |
| `F4_fixed_none` | `0.6514` | `0.9111` | `-0.2597` | `1.0000` | `1.0000` | `1.6000` | `707/1440` (`114/476/117`) | `0/1440` |

- **Unconfounded pure `M1'` holonomy main effect (`F3_fixed_hol > F4_fixed_none`, `g_v1 == 1.0`):** `diff = +0.2560`, pos/neg/tie = `13/2/0`, exact `p = 0.0001` (`4/32768`).
- **Full `M1' + g_v1` (`F1_full_hol > F4_fixed_none`):** `diff = +0.2560`, pos/neg/tie = `13/2/0`, exact `p = 0.0001` (`4/32768`).
- **Pure `g_v1` main effect (`F2_full_none > F4_fixed_none`):** `diff = +0.2546`, exact `p = 9.16e-05` (`3/32768`).
- **Incremental `M1'` over `g_v1` (`F1_full_hol > F2_full_none`):** `diff = +0.0014`, exact `p = 0.5000` (`2/4`).

## 5. H3 — `M2'` Shared-Factor (`G2_B_shared`) & Multi-Bridge (`SetA_bridge2`) Merge Stress Tests

| Stress Test | `M2'` (`settled_edge_multi`) `ΔG2` | `d403 M2` (`cluster_multi`) `ΔG2` | pos/neg/tie | Exact $p$ | Extra |
|---|---|---|---|---|---|
| `H3a`: `G2_B_shared` (`f1=0` shared) | `+0.0213` | `-0.3505` | `10/2/3` | `0.0027` (`11/4096`) | distinct banks `M2'=12/15` vs `d403=0/15`; `SH_acc=0.277/0.396` |
| `H3b`: `SetA_bridge2` (2 core partners/half) | `+0.0431` | `-0.4829` | `11/1/3` | `0.0005` (`2/4096`) | 8-cue double-bridge stress |

## 6. H4 & H5 — Clean Common-Base `P3b'` Stream Protection & 64-Rep Uncapped Trigger Reduction

- **H4 (`P3b'` pre-treatment learned-`G2 >= 0.90` subset, `n = 6` seeds `[286, 287, 288, 293, 299, 300]`):** `mean loss(A4_baseline) = 0.3785` vs `mean loss(A4_M1M2prime) = 0.1655`, pos/neg/tie = `4/1/1`, exact `p = 0.2188` (`7/32`).
- **H4 (all `n = 15` seeds):** `mean loss(A4_baseline) = 0.1681` vs `mean loss(A4_M1M2prime) = 0.0662`, pos/neg/tie = `7/1/7`, exact `p = 0.0742` (`19/256`). Pre-stream `G2` baseline=`0.4722`, post-switch `M1'+M2'`=`0.3102`.
- **H5 (64-rep std triggers, `total presentations = 245760`):** `A4_baseline = 926` (`0.003768`) vs `A4_cb_M1M2prime = 23` (`0.000094`, exact `p = 3.05e-05`, cond-Poisson RR=`40.26087` CI95 `[26.6663, 63.8333]`) vs `B5_M1M2prime = 23` (`0.000094`, exact `p = 3.05e-05`, cond-Poisson RR=`40.26087` CI95 `[26.6663, 63.8333]`). *(Note: conditional-Poisson CIs treat presentations as i.i.d. and understate uncertainty under within-seed clustering; paired per-seed exact sign-flip tests govern inference.)*
- **H5 (`B5` 64-rep adv `ΔG2`):** `+0.00463`; adv-64 trigger buckets: `A4={'both_G2': 1, 'mixed': 0, 'SetA': 0, 'both_new': 925}`, `CB={'both_G2': 1, 'mixed': 0, 'SetA': 0, 'both_new': 22}`, `B5={'both_G2': 1, 'mixed': 0, 'SetA': 0, 'both_new': 22}`.

## 7. Full Per-Seed Audit Table (`s286–s300`)

| Seed | `G2_pre` | `U5b B/D` | `U5c B/D` | `H2 F1/F2/F3/F4` | `H3a ΔG2 B/D` | `H3b ΔG2 B/D` | `H4 A_pre / loss A/CB` | `H5 tr64 A/CB/B` |
|---|---|---|---|---|---|---|---|---|
| `286` | `0.986` | `0/0` | `0/0` | `0.951/0.951/0.951/0.958` | `+0.000/-0.993` | `-0.014/-0.826` | `0.993` / `0.111/0.993` | `47/5/5` |
| `287` | `1.000` | `0/0` | `0/0` | `0.972/0.972/0.972/0.819` | `+0.000/-0.799` | `+0.000/-0.660` | `1.000` / `0.000/0.000` | `30/0/0` |
| `288` | `0.000` | `0/0` | `0/0` | `0.965/0.965/0.965/0.528` | `+0.000/-0.424` | `+0.146/-0.833` | `1.000` / `0.333/0.000` | `114/0/0` |
| `289` | `0.000` | `0/0` | `0/14` | `0.951/0.951/0.951/0.785` | `+0.118/+0.118` | `+0.007/+0.007` | `0.167` / `0.000/0.000` | `47/0/0` |
| `290` | `0.000` | `0/0` | `0/0` | `0.812/0.750/0.812/0.312` | `+0.000/+0.000` | `+0.146/+0.000` | `0.167` / `0.000/0.000` | `46/15/15` |
| `291` | `0.181` | `0/11` | `0/0` | `0.951/0.951/0.951/0.799` | `+0.076/-0.333` | `-0.028/+0.000` | `0.250` / `0.076/0.000` | `47/3/3` |
| `292` | `1.000` | `0/20` | `0/0` | `0.931/0.931/0.931/0.625` | `+0.000/-0.500` | `+0.000/-0.833` | `0.000` / `0.000/0.000` | `60/0/0` |
| `293` | `0.431` | `0/21` | `0/0` | `0.910/0.910/0.910/0.750` | `-0.007/-0.333` | `+0.076/-0.972` | `1.000` / `0.160/0.000` | `37/0/0` |
| `294` | `0.000` | `0/0` | `0/0` | `0.951/0.951/0.951/0.271` | `+0.021/+0.021` | `+0.146/+0.146` | `0.326` / `0.167/0.000` | `57/0/0` |
| `295` | `0.167` | `0/0` | `0/0` | `0.938/0.938/0.938/0.785` | `+0.000/+0.167` | `+0.000/+0.000` | `0.167` / `0.000/0.000` | `119/0/0` |
| `296` | `1.000` | `0/12` | `0/0` | `0.965/0.965/0.965/0.632` | `+0.000/-0.167` | `+0.000/-0.674` | `0.000` / `0.000/0.000` | `24/0/0` |
| `297` | `0.000` | `0/0` | `0/0` | `0.639/0.681/0.639/0.674` | `+0.111/+0.493` | `+0.118/+0.049` | `0.014` / `0.007/0.000` | `62/0/0` |
| `298` | `0.000` | `0/16` | `0/0` | `0.826/0.826/0.826/0.493` | `+0.000/-1.000` | `+0.049/-0.771` | `0.000` / `0.000/0.000` | `12/0/0` |
| `299` | `1.000` | `0/0` | `0/9` | `0.931/0.931/0.931/0.778` | `+0.000/-0.840` | `+0.000/-0.938` | `1.000` / `0.667/0.000` | `97/0/0` |
| `300` | `1.000` | `0/0` | `0/0` | `0.917/0.917/0.917/0.562` | `+0.000/-0.667` | `+0.000/-0.938` | `1.000` / `1.000/0.000` | `127/0/0` |
