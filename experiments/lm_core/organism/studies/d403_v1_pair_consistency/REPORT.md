# Wave 4 Track 4B (`d403_v1_pair_consistency`) — Confirmatory Report

> **Preregistered confirmatory study (`n = 15` fresh seeds `271-285`)**, strictly disjoint from `d393` (`221-240`), `d398` (`241-260`), and `d401` (`261-270`). Locked at `2026-11-26T17:50:19Z` against unmodified `v1` core (`792dbbc88011c6610f98845a5b84db19cf8f5f0cc830240247aa04f354156d7d`). All statistics, exact integerized Wilcoxon ranks, Holm-Bonferroni adjustments (`m = 5`), conditional-Poisson 95% CIs, and verdicts are computed mechanically from disk with zero hardcoded observed strings.

## 1. Executive Summary (`P1-P5`, Holm-Bonferroni `m = 5` Family)

| Endpoint | Physical Mechanism Tested | Verdict | Key Observed Result (Mechanically Computed) | Exact Raw p | Holm p |
|---|---|---|---|---:|---:|
| `P1` | `W/c`-freeze causal proof (common-base Fork A2 vs A1) | **PASS** | G2 pre=`0.7190` -> unfrozen=`0.2046` (Δ=`-0.5143`) vs `W/c`-frozen=`0.6995` (Δ=`-0.0194`); Set-A=`0.9444` vs `0.9444` | `0.0009` | `0.0044` |
| `P2` | Cluster-routed multi-readout coexistence (`M2`, zero task IDs) | **PASS** | Set-A ΔG2: `-0.0398` vs `-0.5143`; G2+`G2_B_perm` ΔG2: `+0.0005` vs `-0.3861`, `G2_B_perm`=`0.6236` (distinct banks `14/15`) | `0.0011` | `0.0044` |
| `P3` | `64`-rep uncapped `S9` protection (`M1+M2` vs `baseline_single`) | **PASS** | 64-rep std triggers: `34` (`0.000138`) vs `746` (`0.003035`); 64-rep adv ΔG2: `+0.0000` vs `-0.2032` (sat=`0`) | `0.0453` | `0.0453` |
| `P4` | `U5` (6-cycle) + `U5b` (7-edge frustrated `3x3`) rejection vs `G2` | **FAIL** | `U5` flips: `0/540` (`0.0000`) vs `275/540` (`0.5093`); `U5b` flips: `95/360` (`0.2639`, fact=`360/360`) vs `204/360` (`0.5667`); `G2`=`0.6954` (`10/15` exact) | `0.0221` | `0.0442` |
| `P5` | Non-vacuous live-`v1` `Set-A-Hard` retention (`live_v1_adv`) | **PASS** | `v1` changed `15/15`, trigs `[min,max]=[96, 119]`; Set-A coupled=`0.8968` vs `op_off`=`0.8968` (gap=`+0.0000`, flips=`0`) vs common-base `fixed_J16`=`0.7370` (flips=`204`); post-live `G2`=`0.6542` | `0.0034` | `0.0101` |

## 2. Provenance & Verification Gates (`G1-G6`)

| Gate | Verdict | Observed Evidence |
|---|---|---|
| `G1` Fresh run timeline (`ts` & `mtime` > `locked_utc`) | **PASS** | lock=`2026-11-26T17:50:19Z`, earliest=`2026-11-26T18:09:48Z`, latest=`2026-11-26T20:10:22Z`, ts=`15/15`, mtime=`15/15` |
| `G2` Locked script & embedded run SHAs + `d1244` | **PASS** | all_scripts=`True`, n4_match=`True`, d1244_match=`True`, emb_mismatches=`0` |
| `G3` Pre-stream `max_slots=32` non-saturation | **PASS** | max pre-stream slot bound = `12 < 32` |
| `G4` Unmodified `v1` working tree (`organism/`) | **PASS** | tree=`792dbbc88011c6610f98845a5b84db19cf8f5f0cc830240247aa04f354156d7d`, status=`''`, head_match=`True` |
| `G5` `N4` bit-identity (`I_op=0` & `_force_op_off`) + Bank-0/1 gradchecks | **PASS** | `I_op=0`: `0/11` (`1251==1251`); `_force_op_off`: `0/11`; gradcheck Bank-0 cos=`0.99999472`, Bank-1 cos=`0.99999667` (`zero_leak=True`) |
| `G6` Per-run seed, cohort & config integrity | **PASS** | `15/15` seeds matched, mismatches=`0` |

## 3. Exact Statistical Contrasts (Integerized Paired Wilcoxon, Sign Test & Common-Base Sensitivity)

| Contrast | Scale | Mean A | Mean B | Mean Diff [95% CI] | Pos/Neg/Tie | W | Wilcoxon p | Sign p |
|---|---:|---:|---:|---|---|---:|---:|---:|
| P1: `W/c`-frozen > unfrozen G2 post-Set-A (common-base A2 vs A1) | ×144 | 0.69954 | 0.20463 | +0.49491 [+0.27918, +0.71064] | 13/2/0 | 115.0 | `0.0009` | `0.0037` |
| P2a: Multi-readout > baseline ΔG2 after Set-A-Hard (B1 vs A1) | ×144 | -0.03982 | -0.51435 | +0.47454 [+0.24255, +0.70652] | 12/3/0 | 114.0 | `0.0011` | `0.0176` |
| P2b: Multi-readout > baseline ΔG2 after `G2_B_perm` (B2 vs A3) | ×144 | 0.00046 | -0.38611 | +0.38657 [+0.22121, +0.55194] | 12/0/3 | 78.0 | `0.0011` | `0.0002` |
| P3a: Baseline > `M1+M2` 64-rep std triggers (A4 vs B3) | ×1 | 49.73333 | 2.26667 | +47.46667 [+33.89076, +61.04257] | 14/0/1 | 105.0 | `0.0005` | `6.10e-05` |
| P3b: `M1+M2` > baseline 64-rep adv ΔG2 (B3 vs A4) | ×144 | 0.00000 | -0.20324 | +0.20324 [-0.00988, +0.41636] | 7/4/4 | 52.0 | `0.0453` | `0.2744` |
| P3 sensitivity (common-base A4): baseline > M1M2 64-rep std triggers | ×1 | 49.73333 | 2.26667 | +47.46667 [+33.89076, +61.04257] | 14/0/1 | 105.0 | `0.0005` | `6.10e-05` |
| P3 sensitivity (common-base A4): M1M2 > baseline 64-rep adv ΔG2 | ×144 | -0.02315 | -0.20324 | +0.18009 [-0.04007, +0.40025] | 6/5/4 | 48.5 | `0.0838` | `0.5000` |
| P4a: Baseline > `M1+M2` `U5` (6-cycle) held-out flips (A5 vs B4) | ×1 | 18.33333 | 0.00000 | +18.33333 [+14.09686, +22.56981] | 15/0/0 | 120.0 | `0.0003` | `3.05e-05` |
| P4b: Baseline > `M1+M2` `U5b` (7-edge frustrated) flips (A5 vs B4) | ×1 | 13.60000 | 6.33333 | +7.26667 [+0.82052, +13.71282] | 11/3/1 | 84.5 | `0.0221` | `0.0287` |
| P4c: `M1+M2` `G2` pre > 0.25 chance (Base B) | ×144 | 0.69537 | 0.25000 | +0.44537 [+0.20754, +0.68320] | 12/3/0 | 108.0 | `0.0028` | `0.0176` |
| P5: `M1+M2` > common-base `fixed_J16` Set-A-Hard acc (`live_v1_adv`) | ×144 | 0.89676 | 0.73704 | +0.15972 [+0.06422, +0.25523] | 9/1/5 | 54.0 | `0.0034` | `0.0107` |
| P5: Common-base `fixed_J16` > `M1+M2` Set-A-Hard flips (`live_v1_adv`) | ×1 | 13.60000 | 0.00000 | +13.60000 [+10.29847, +16.90153] | 15/0/0 | 120.0 | `0.0003` | `3.05e-05` |

## 4. Exposure Ratios & Conditional-Poisson 95% CIs (`P3`, Unclustered Caveat)

| Comparison | Count 1 / Pres 1 | Count 2 / Pres 2 | Rate Ratio | Cond-Poisson 95% CI |
|---|---:|---:|---:|---|
| `baseline_single` 64-rep vs 16-rep std | `746/245760` | `6/61440` | `31.083333` | `[14.2135, 84.972]` |
| `pair_consistency_multi` 64-rep vs 16-rep std | `34/245760` | `0/61440` | `None` | `[2.1815, None]` |
| `baseline_single` vs `pair_consistency_multi` (64-rep std) | `746/245760` | `34/245760` | `21.941176` | `[15.5612, 31.924]` |

## 5. Per-Seed Table (`271-285`, All `n = 15` Fresh Seeds)

| Seed | A:G2 pre | A1:unfr | A2:frz | A4:64tr | A4:64advG2 | A5:U5/U5b | B:G2 pre | B1:postSA | B2:G2/G2B | B3:64tr | B3:64advG2 | B4:U5/U5b | P5:Coup/Off/Fix |
|---:|---:|---:|---:|---:|---:|---|---:|---:|---|---:|---:|---|---|
| 271 | 0.333 | 0.021 | 0.333 | 59 | 0.333 | 23/7 | 0.333 | 0.333 | 0.333/0.993 | 0 | 0.333 | 0/0 | 0.944/0.944/0.750 |
| 272 | 0.806 | 0.438 | 0.500 | 37 | 0.812 | 34/8 | 0.806 | 0.271 | 0.806/1.000 | 0 | 0.806 | 0/0 | 0.944/0.944/0.986 |
| 273 | 1.000 | 0.104 | 1.000 | 31 | 1.000 | 14/9 | 1.000 | 1.000 | 1.000/1.000 | 0 | 1.000 | 0/0 | 0.792/0.792/0.792 |
| 274 | 1.000 | 0.333 | 1.000 | 25 | 1.000 | 18/24 | 1.000 | 1.000 | 1.000/0.194 | 0 | 1.000 | 0/22 | 0.785/0.785/0.785 |
| 275 | 1.000 | 0.333 | 1.000 | 88 | 0.000 | 15/24 | 1.000 | 1.000 | 1.000/0.000 | 22 | 1.000 | 0/24 | 0.812/0.812/0.812 |
| 276 | 1.000 | 0.000 | 1.000 | 60 | 0.333 | 18/10 | 1.000 | 1.000 | 1.000/1.000 | 7 | 1.000 | 0/8 | 0.819/0.819/0.819 |
| 277 | 0.021 | 0.167 | 0.090 | 40 | 0.236 | 15/24 | 1.000 | 1.000 | 1.000/0.000 | 0 | 1.000 | 0/0 | 0.944/0.944/0.778 |
| 278 | 1.000 | 0.403 | 1.000 | 109 | 0.333 | 22/17 | 0.000 | 0.000 | 0.000/1.000 | 0 | 0.000 | 0/5 | 0.896/0.896/0.743 |
| 279 | 0.000 | 0.104 | 0.000 | 67 | 0.417 | 13/13 | 0.000 | 0.000 | 0.000/1.000 | 0 | 0.000 | 0/0 | 0.924/0.924/0.604 |
| 280 | 1.000 | 0.000 | 1.000 | 49 | 1.000 | 13/0 | 1.000 | 1.000 | 1.000/1.000 | 0 | 1.000 | 0/14 | 0.958/0.958/0.479 |
| 281 | 0.333 | 0.167 | 0.340 | 44 | 0.167 | 15/5 | 0.000 | 0.007 | 0.000/0.000 | 0 | 0.000 | 0/14 | 0.931/0.931/0.764 |
| 282 | 0.993 | 0.333 | 0.993 | 47 | 0.465 | 17/24 | 0.993 | 0.993 | 0.993/0.000 | 0 | 0.993 | 0/0 | 0.951/0.951/0.493 |
| 283 | 1.000 | 0.000 | 1.000 | 27 | 0.833 | 13/3 | 1.000 | 1.000 | 1.000/0.167 | 0 | 1.000 | 0/8 | 0.819/0.819/0.819 |
| 284 | 0.299 | 0.000 | 0.236 | 0 | 0.306 | 36/24 | 0.299 | 0.229 | 0.306/1.000 | 0 | 0.299 | 0/0 | 0.965/0.965/0.632 |
| 285 | 1.000 | 0.667 | 1.000 | 63 | 0.500 | 9/12 | 1.000 | 1.000 | 1.000/1.000 | 5 | 1.000 | 0/0 | 0.965/0.965/0.799 |
