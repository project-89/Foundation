# Superseding Forensic Addendum (`d435_stage_s4_closed_loop_unified_living_mind`)

> **Superseding Notice:** This read-only addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [results_d435.json](results_d435.json), and [audit_extract.json](audit_extract.json) following the clean live-probing adversarial Round 1 audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md): **`0` Blocking / `4` Major (`M1–M4`) / `5` Minor (`m1–m5`)**, verdict **`MAJOR_ISSUES`**). All **`41`** cryptographically locked pre-fresh inputs (`PREREG_LOCK.json`: **`41/41 ALL MATCH`**, SHA-256 `5e969f5fe721f0372994bb5bd2e04f06772fec50516a3abdd4216ba066b91fe1`) and all sealed fresh artifacts at commit `1077b426c` remain **100% unmodified (`0` locked files touched)**. Stage Gate Ruling: **`STAGE S4 EARNED (SCOPE-QUALIFIED — ADDENDUM COMPLETE)`** — explicitly **NOT `LEDGER`-closed** (`ledger_closed = False`; Section 6 supersedes `REPORT.md` §2 and corrects `m1` & `m5`).

## 0. Executive Audit Summary & Sealed-Alignment Integrity Receipts

| Audit Dimension | Full-`n = 20` / Full-`20`-Chunk Receipt |
|---|---|
| **Round 1 Adversarial Verdict** | **`MAJOR_ISSUES`** (`0` Blocking / `4` Major / `5` Minor) |
| **Stage Gate Ruling** | **`STAGE S4 EARNED (SCOPE-QUALIFIED — ADDENDUM COMPLETE)`** (`NOT LEDGER-closed`) |
| **Sealed Confirmatory Family (`n = 20`)** | **`6/6` Primary Holm (`m = 6`)**, **`15/15` Secondary BH-FDR** (`0` reversals), **`48/49` Gates** (Gate #49 diagnosed in `D1.2`) |
| **Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (**`41/41 ALL MATCH`**, `0` locked/sealed files modified) |
| **Expanded Pure-Physics AST Audit** | `clean = True` across **`21`** `.py` files (including `reviews/run_neon_r2_diagnostics.py`): `0` violations, `0` bare `assert`s, `0` `d435_body.py` `argmax`/sort hits |
| **Sealed `results_d435.json` Alignment (`max |diff|`)** | `D1`: `0.000e+00` | `D2`: `0.000e+00` | `D3`: `0.000e+00` | `D4` (`PTB`/`D14`): `0.000e+00` / `0.000e+00` | `D5`: `0.000e+00` |

### Complete Round 1 Findings Closure Matrix (`M1–M4` & `m1–m5`)

| Finding | Severity | Rung / Scope | Section | Full-`n = 20` / Full-`20`-Chunk Forensic Closure Receipt |
|---|---|---|---|---|
| **`M1`** | **Major** | `S4-4`, `S4-6`, Gate #49, §2 | **D1, §6** | `RestingGap` (`r_gap_rest = 0.025, sigma_gap = 0.010`) cuts initial radial CV by **`5.4×`** (`0.5029` -> `0.0931`), explains **`77.5%`** of unmatched `S4 − S0_NoCC_90` (gap-matched residual `+0.008409`, `p = 0.044559`), drives `100%` of fresh Tight `M = 64` `0.150` -> `0.000`, masks `OldGap_DampedSafe`'s **`-0.1193`** `Probe E` collapse (`0.8924` -> `0.7732`), and trips Gate #49 (`+0.002636`, `9/20` negative seeds, `41` vs `49` queries). **Survives cleanly:** `DampedSafeBgHbar` genuinely cured `43428` (`7 -> 0` under `OldGap`) and gap-matched Primary `S4-4` = **`+0.110325`** (`20/0/0`, `p = 1.9073e-06`). |
| **`M2`** | **Major** | `S4-1` (`M3` Claim) | **D2, §7** | Live passive-metadata test across all `20` seeds confirms `crystallized_om4 = None / zeros / random` yields exact **`0.0e+00`** diff on `y_out, body.K, body.V`. 5-Organ Matrix documents honestly that **Organs 2–5** ARE genuinely closed-loop inside one episode, while **Organ 1 (Module 26 `Om_final`)** runs on `proto_body` to generate synthetic `world_ops` and sits as passive metadata in `wire.crystallized_om4` (mandatory Stage `S5` milestone). |
| **`M3`** | **Major** | `S4-2` (`D6`, B1/B2) | **D3, §6** | On real `20`-fold 3-company `exp_next_15` (`270` train / `180` test, `0` overlap), unweighted `EqualPooled` (**`0.7167`**) beats `EquivWeighted` (**`0.6833`**) by **`+3.33 pp`** (`p = 0.185547`), proving cross-company covariance pooling drives `D6` (both beat per-fold oracle `BestSingle = 0.5667`). Exact `n = 20` boundaries mapped: `1/2` Byzantine `B1` anchor collapses to **`0.1797`** (rescued at `m = 4`: `1.0000`); `K = 5` `3`-colluding wrong collapses to **`0.0484`** (Wave 18 Thm 1(c) converse). |
| **`M4`** | **Major** | `S4-5` (`Probe D-PTB`, WT-2) | **D4, §6** | Full **`20`-chunk** (`78,574` tokens) PTB unbundling confirms `RestingGap` (`+0.000001`, `p = 0.927279`) and `DampedSafeBgHbar` (`+0.000006`, `p = 0.957848`; `OldGap DampedSafe − Uncond = +0.000000`) are inert on PTB. `S4 > S0` (`+` vs `S0_NoCC_Sym` `p = 0.017660`; gap-matched `p = 0.001749`) comes from lower `mean_hbar` (`0.7883` vs `S0` `0.8210`) & higher firing (`15.48%` vs `14.49%`). Full WT-2 9th-look `<unk>` NLL reversal (`-0.000266`, `3/0/17`, `p = 2.6703e-05`) disclosed. |
| **`m1`** | Minor | `REPORT.md` §2 | **§6** | `REPORT.md` L26 (`generate_report.py:128`) hardcoded `delta_safe = 0.12` typo is **formally retracted**; locked `S4BodyConfig.h_match_delta_safe` (`PREREG_LOCK.json`) is **`0.11`**. |
| **`m2`** | Minor | `S4-6` (`d435_discovery.py`) | **D5.2, §6** | Full `n = 20` stress confirms **`0` FPs** across ALL isotropic `sigma = 0.00..5.00` on WT-2 & `S^63` and `1.0000` F1 through `1.00 rad` coherent drift (`1.60 rad`: WT-2 `0.8890`, `S^63` `1.0000`; `50%` mixed drift `1.00 rad` WT-2 `1.0000` vs `d434` `0.3750`), while exposing `n_ops = 0` all-filler coherent drift `>= 0.25 rad` (`14.85/40` WT-2, `34.75/40` `S^63` FPs) and small-angle floor (`<= 0.15 rad`: `0.0000`). |
| **`m3`** | Minor | `S4-3` (`Probe B`, `D8`) | **D5.1, §6** | Full `n = 20` Lag-128 `2×2×2` proves `S4-3` is 100% matched (`8.0` live steps on BOTH factored & unfactored, `oracle_vs_disc_diff = 0.000000`, `swap = 0.0%` vs `20.3%`); transparently discloses `process_raw_relational_fact_stream`'s symmetric multi-token lookahead (`t+1` & `while op_flags[k_end]`) and `D8`'s structural near-`0.0000` design. |
| **`m4`** | Minor | `S4-1` (`D1`, Depth Curve) | **D2.2, §6** | Per-depth `S4-1` table shows **`96.0%`** of Primary `S4-1`'s `+0.091667` margin comes from `L = 8` (`L = 2: +0.000000` [`0/20/0`], `L = 4: +0.010937`, `L = 8: +0.264062`), and re-affirms `D1` (`NoModule26Cartan`) is algebraically forced to `0.0000` on `AB != BA`. |
| **`m5`** | Minor | `REPORT.md` §2 (`LEDGER.md`) | **§6** | Section 6 supersedes `REPORT.md` §2 with explicit documentation of `_run_decoupled_gap_ode`'s `r_gap_rest = 0.025, sigma_gap = 0.010` radial resting-ring attractor & `mag <= 1e-12` guard, hard `amp_max = 4.0` radial clamping, and `[-20, 2]` exponent clipping. |

## D1. `[MAJOR M1 & Flagged Gate #49]` Full `n = 20` `RestingGap` vs `OldGap` `2×3` Factorial

- **Sealed Alignment (`results_d435.json`):** `max |diff| = 0.000e+00` (`Probe A`: `0.000e+00`, historical `43428`: `0.000e+00`, fresh Tight `M = 64`: `0.000e+00`, detached `Probe E`: `0.000e+00`).
- **Physical Dispersion Collapse (`_run_decoupled_gap_ode`):** Replacing `d434`'s zero-centered `sigma_gap = 0.12` gap ODE with `d435`'s radial resting-ring attractor (`r_gap_rest = 0.025, sigma_gap = 0.010`) cuts initial radial coefficient of variation (`r_cv`) by **`5.40×`** vs `OldGap` (`5.65×` vs `S0 ClearGap`) and collapses `r_max / r_min` by **`9.65×`** vs `OldGap` (`28.22×` vs `S0 ClearGap`). While physically pure continuous stochastic ODE dynamics (zero `argmax`, prior winner erased to `r = 0.028310`), it converts `C0` into a near-deterministic winner-take-all and was omitted from `REPORT.md` (`0` mentions).

### D1.1 Inter-Cue Gap ODE Initial Radial Dispersion (`M = 128`, Prior Winner `w[0] = 2.0`)

| Gap Mechanism | `r_mean` | `r_sd` | `r_cv = SD/mean` | `r_min` | `r_max` | `r_max / r_min` | `r_prior_winner` | `p_max` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `d435 RestingGap (r=0.025, sigma=0.010)` | `0.025269` | `0.002353` | **`0.093110`** | `0.019519` | `0.030520` | **`1.564`** | `0.028310` | `0.00093147` |
| `d434 OldGap (r=0.0, sigma=0.12)` | `0.036087` | `0.018148` | **`0.502893`** | `0.006088` | `0.091908` | **`15.096`** | `0.040707` | `0.00844702` |
| `d431 S0 ClearGap (init_amp=0.04)` | `0.031823` | `0.016733` | **`0.525832`** | `0.001990` | `0.087821` | **`44.138`** | `0.044584` | `0.00771260` |

### D1.2 `Probe A` (`38,494`-way Honest `strict_vs_anchors` MRR, `n = 20` Fresh Seeds `43511–43530`)

| Arm (`GapMode × BodyRegime`) | `strict_vs_anchors` MRR ± SD | `oov64` Top-1 | `n_act` | `Oracle − Arm` | Seeds `Arm > Or` (`Tie` / `Or > Arm`) | Queries `Live > Or` / `Or > Live` |
|---|---:|---:|---:|---:|---:|---:|
| `OldGap × DampedSafe` | `0.309536 ± 0.072774` | `0.319478` | `63.85` | `+0.048315` | `1/20` (`0` / `19`) | `121 / 308` |
| `OldGap × Uncond` (`d434`) | `0.309536 ± 0.072774` | `0.319478` | `63.85` | `+0.048315` | `1/20` (`0` / `19`) | `121 / 308` |
| `OldGap × BlindFixed` | `0.274302 ± 0.070771` | `0.283664` | `62.10` | `+0.083549` | `2/20` (`0` / `18`) | `135 / 462` |
| **`RestingGap × DampedSafe` (`d435` sealed)** | `0.355214 ± 0.072154` | `0.367837` | `64.10` | `+0.002636` | `9/20` (`2` / `9`) | `41 / 49` |
| `RestingGap × Uncond` | `0.355214 ± 0.072154` | `0.367837` | `64.10` | `+0.002636` | `9/20` (`2` / `9`) | `41 / 49` |
| `RestingGap × BlindFixed` (`D10` sealed) | `0.294266 ± 0.077568` | `0.303867` | `62.50` | `+0.063585` | `6/20` (`1` / `13`) | `88 / 395` |
| `RestingGap × DampedSafe` (`DirectZsym`) | `0.355214 ± 0.072154` | `0.367837` | `64.10` | `+0.002636` | `9/20` (`2` / `9`) | `41 / 49` |
| `ClearGap × S0_NoCC_90` (sealed parity) | `0.317769 ± 0.067418` | `0.329192` | `63.95` | `+0.040081` | `1/20` (`0` / `19`) | `121 / 269` |
| **`RestingGap × S0_NoCC_90` (Gap-Matched)** | `0.346806 ± 0.071928` | `0.359378` | `63.90` | `+0.011045` | `4/20` (`2` / `14`) | `53 / 87` |
| `ClearGap × S0_AsymCC_90` (`S4-4` sealed) | `0.233820 ± 0.079556` | `0.247679` | `63.90` | `+0.124031` | `0/20` (`0` / `20`) | `141 / 589` |
| **`RestingGap × S0_AsymCC_90` (Gap-Matched)** | `0.244889 ± 0.080493` | `0.259327` | `63.75` | `+0.112962` | `0/20` (`0` / `20`) | `138 / 527` |
| `DirectOracle` ceiling | `0.357851 ± 0.073824` | `0.369233` | `—` | `+0.000000` | `—` | `—` |

#### Paired Exact `2^20` DP Wilcoxon Attribution Contrasts on `Probe A` (`n = 20`)

| Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `RestingGap − OldGap` on `DampedSafe` | `+0.045678 ± 0.027152` | `[+0.032971, +0.058386]` | `20/0/0` | `1.9073e-06` |
| `DampedSafe − Uncond` under `RestingGap` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `DampedSafe − Uncond` under `OldGap` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `DampedSafe − BlindFixed` under `RestingGap` (`D10`) | `+0.060948 ± 0.097679` | `[+0.015233, +0.106663]` | `12/5/3` | `0.006714` |
| `DampedSafe − BlindFixed` under `OldGap` | `+0.035234 ± 0.074603` | `[+0.000319, +0.070150]` | `10/3/7` | `0.098373` |
| Unmatched `RestingGap_S4 − ClearGap_S0_NoCC_90` (reported) | `+0.037445 ± 0.020420` | `[+0.027888, +0.047002]` | `19/0/1` | `3.8147e-06` |
| Pure gap mismatch `RestingGap_S0_NoCC_90 − ClearGap_S0_NoCC_90` | `+0.029036 ± 0.025824` | `[+0.016950, +0.041123]` | `18/0/2` | `2.0981e-04` |
| **Gap-Matched `RestingGap_S4 − RestingGap_S0_NoCC_90`** | `+0.008409 ± 0.017177` | `[+0.000370, +0.016448]` | `13/1/6` | `0.044559` |
| `OldGap_S4 − ClearGap_S0_NoCC_90` | `-0.008233 ± 0.032879` | `[-0.023621, +0.007154]` | `8/1/11` | `0.293499` |
| Unmatched `RestingGap_S4 − ClearGap_S0_AsymCC_90` (Primary `S4-4`) | `+0.121394 ± 0.053808` | `[+0.096211, +0.146577]` | `20/0/0` | `1.9073e-06` |
| **Gap-Matched `RestingGap_S4 − RestingGap_S0_AsymCC_90`** | `+0.110325 ± 0.042340` | `[+0.090510, +0.130141]` | `20/0/0` | `1.9073e-06` |
| `OldGap_S4 − ClearGap_S0_AsymCC_90` | `+0.075716 ± 0.053156` | `[+0.050838, +0.100594]` | `19/0/1` | `5.7220e-06` |
| `RestingGap_S4 − DirectZsym` (pullback exactness check) | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |

- **Exact `Probe A` Attribution:** **`77.5%`** (`+0.029036` of `+0.037445`) of `REPORT.md` L109's `S4 vs S0_NoCC_90` edge is pure `RestingGap vs ClearGap` comparator mismatch, leaving a genuine but modest gap-matched edge of **`+0.008409`** (`22.5%`, `13/1/6`, `p = 0.044559`). Under `OldGap`, `OldGap_DampedSafe` is statistically indistinguishable from `ClearGap_S0_NoCC_90` (`-0.008233`, `p = 0.293499`). Crucially, **Primary `S4-4` (`S4 vs S0_AsymCC_90`) survives cleanly** under BOTH matched `RestingGap` (**`+0.110325`**, `20/0/0`, `p = 1.9073e-06`) and `OldGap` (**`+0.075716`**, `19/0/1`, `p = 5.7220e-06`).
- **Exact Flagged Gate #49 Diagnosis (`s44_probe_a_direct_oracle_exceeds_live_c0_mean_gt = +0.002636` vs `> 0.005`):** Zero bypass confirmed: `z_pb_vs_sym_cos = 1.000000` (`min = 1.000000`), `max |RestingGap_S4 − DirectZsym| = 0.000000`, and live `body.K`-mutation drops MRR by **`>= 0.176492`** (mean `0.350928`). Because `RestingGap` raises live `C0` to **`99.26%`** of `DirectOracle`, across `3,564` fresh queries only `49` have `oracle > live` while `41` borderline `DirectOracle` misses are flipped into hits by `C0`'s `0.05 * birth_dir` perturbation (`net +8/3564` queries = `+0.002636`, range `[-0.013812, +0.031390]`, `9` negative / `2` tie / `9` positive seeds). By contrast, under `d434`'s noisy `OldGap`, `Oracle − Live = +0.048315` (`1/20` negative seeds, `121` vs `308` queries), showing the `> 0.005` threshold was an artifact of `OldGap` noise (dev `n = 4` passed at `+0.015958` only because dev seed `43503` had `+0.070946` with `n_act = 63`, while `43502` was already negative at `-0.014925`).

### D1.3 Historical Seed `43428`, Fresh Tight `M = 64` (`n = 20`), & Detached `Probe E` (`n = 20`)

| Regime (`GapMode × h_bar`) | Seed `43428` Starved (`Top-1`, `max h_bar`, `HubRec`) | Fresh Tight `M = 64` Starved (`0`-Starved, `Top-1 ± SD`, `max h_bar`) | Detached `Probe E` `Top-1 ± SD` (`Set A / Set B`, `n_act`) |
|---|---|---|---|
| `OldGap × Uncond` (`d434` exact) | `7` (`0.9023`, `0.9078`, `23`) | `0.150` (`18/20`, `0.9736 ± 0.0205`, `0.8215`) | `0.892448 ± 0.035133` (`0.8812 / 0.9078`, `62.75`) |
| **`OldGap × DampedSafe`** | `0` (`0.9961`, `0.8601`, `16`) | `0.150` (`18/20`, `0.9736 ± 0.0205`, `0.8162`) | `0.773177 ± 0.201318` (`0.7161 / 0.8349`, `54.45`) |
| `OldGap × BlindFixed` | `2` (`0.9648`, `0.8428`, `18`) | `0.150` (`18/20`, `0.9736 ± 0.0205`, `0.8201`) | `—` |
| `RestingGap × Uncond` | `7` (`0.8906`, `0.9068`, `23`) | `0.000` (`20/20`, `0.9828 ± 0.0214`, `0.8207`) | `0.996094 ± 0.006942` (`0.9922 / 1.0000`, `64.10`) |
| **`RestingGap × DampedSafe` (`d435` sealed)** | `0` (`1.0000`, `0.8602`, `16`) | `0.000` (`20/20`, `0.9828 ± 0.0214`, `0.8153`) | `0.996094 ± 0.006942` (`0.9922 / 1.0000`, `64.10`) |
| `RestingGap × BlindFixed` (`d435` sealed) | `0` (`1.0000`, `0.8429`, `16`) | `0.000` (`20/20`, `0.9842 ± 0.0218`, `0.8190`) | `—` |

- **Exact Causal Split (Full `n = 20` Paired Receipts):**
  1. **`DampedSafeBgHbar` genuinely cured historical `43428` (`7 -> 0`)** even under `OldGap` (`all_top1`: `0.9023` -> `0.9961`, `max_h_bar`: `0.9078` -> `0.8601`; `S3_exact` = `7` starved / `0.9023`), whereas `RestingGap` alone left `43428` at `7` starved (`0.8906`).
  2. **On the `20` fresh Tight `M = 64` seeds**, `OldGap_DampedSafe == OldGap_Uncond == OldGap_BlindFixed` (`0.150` starved, `18/20` zero-starved, `Top-1 = 0.973633`), so **`100%`** of fresh Tight `M = 64`'s `0.150 -> 0.000` elimination (`p = 0.500000`) and `+0.009180` Top-1 lift (`16/3/1`, `p = 1.0681e-04`) came from **`RestingGap`**.
  3. **On Detached `Probe E` (`n = 20`), `DampedSafeBgHbar` ALONE caused severe cluster collapse under `OldGap`:** `OldGap_DampedSafe − OldGap_Uncond` = **`-0.119271 ± 0.187515`** (`2/8/10`, `p = 0.003906`, active registers `62.75` -> `54.45`), which was completely masked and lifted to **`0.996094`** (`RestingGap − OldGap` = `+0.222917`, `p = 1.9073e-06`) by **`RestingGap`** (identical to `RestingGap_Uncond`: `+0.000000`, `p = 1.000000`).

## D2. `[MAJOR M2 & MINOR m4]` `S4-1` Organ-Coupling Audit & Per-Depth Table (`n = 20`)

- **Live Passive-Metadata Verification (`n = 20`):** Passing `crystallized_om4 = None`, all zeros, or Gaussian random `(3, 4, 4)` matrices into `MetriplecticGaugeWireS4` during `LivingMindS4Body.run_closed_loop_unified_episode` produces **`max |Δy_out| = 0.0e+00`**, **`max |ΔK| = 0.0e+00`**, **`max |ΔV| = 0.0e+00`** (`zero vs rand`: `0.0e+00` / `0.0e+00` / `0.0e+00`; `crystallized_om4_is_passive_metadata_all_20_seeds = True`). In `eval_s41_closed_loop_unified_mind` (`d435_probes.py:559-582, 732-747`), Module 26 `crystallize_gauge_algebra_live` runs once per seed on a separate `proto_body` to synthesize the environment's ground-truth `world_ops`, which offline polar Procrustes (`d435_discovery.py`) then re-discovers into `sector_op_matrices`; the episode `body` never reads `wire.crystallized_om4` during transport or `C0/C1` dynamics.
- **Honest Scoping (`M2`):** **Organs 2–5** (`d435_discovery` split-half filler separation `op_F1 = 1.0000, fill_F1 = 1.0000` + continuous verifier-free multi-sector `tau_s` [`0.8687` vs `0.1329`] + live multi-sector `wire.transport_step` [`448` live steps/seed, Noether err `1.11e-15`] + `I_outer ⊕ Q_in` zero-`argmax` `C0/C1` [`0.0` outer drift, `1.0000` `body.K`-mutation drop]) **ARE genuinely closed-loop inside ONE `LivingMindS4Body` episode**. Only the claim that Organ 1 (Module 26 `Om_final`) actively drives the episode wire is retracted (`M2`) and promoted to mandatory Stage `S5` milestone (§7).

### D2.1 `S4-1` Per-Depth (`L = 2, 4, 8`) Breakdown & Exact `2^20` DP Wilcoxon Contrasts (`m4`)

| Depth `L` | `FullClosedLoop` Comp / `Q_in` / **Dual** | `UniformSector` Comp / Dual | `NoM26_Cartan` Comp / Dual | `NoFillerSnap` Comp / Dual | `NoIOuter_OWG` Comp / `Q_in` / Dual | `K`-Mut Comp | `Full − Unif` Dual Δ (`W/T/L`, `p`) |
|---|---:|---:|---:|---:|---:|---:|---|
| `L = 2` (`20`) | `1.0000` / `0.9406` / **`0.9703`** | `1.0000` / `0.9703` | `0.0000` / `0.4703` | `1.0000` / `0.9703` | `1.0000` / `0.0047` / `0.5023` | `0.0000` | `+0.000000` (`0/20/0`, `p = 1.000000`) |
| `L = 4` (`40`) | `1.0000` / `0.7656` / **`0.8828`** | `0.9781` / `0.8719` | `0.0000` / `0.3828` | `0.9187` / `0.8422` | `1.0000` / `0.0109` / `0.5055` | `0.0000` | `+0.010937` (`7/13/0`, `p = 0.015625`) |
| `L = 8` (`80`) | `1.0000` / `0.6531` / **`0.8266`** | `0.4719` / `0.5625` | `0.0000` / `0.3281` | `0.3063` / `0.4797` | `1.0000` / `0.0375` / `0.5188` | `0.0000` | `+0.264062` (`20/0/0`, `p = 1.9073e-06`) |
| **Mean `L = 2, 4, 8`** | `1.0000` / `0.7865` / **`0.8932`** | `0.8167` / `0.8016` | `0.0000` / `0.3937` | `0.7417` / `0.7641` | `1.0000` / `0.0177` / `0.5089` | `0.0000` | **`+0.091667`** (`20/0/0`, `p = 1.9073e-06`) |

- **Depth Concentration & Algebraic `D1` Note (`m4`):** **`96.0%`** of Primary `S4-1`'s multi-depth margin is carried by `L = 8` (`L = 4`: `4.0%`; `L = 2`: `0.0%`, exact `0/20/0` tie since short 2-hop products survive uniform-sector noise). `D1` (`lesion_no_module26_cartan`) is algebraically forced to `0.0000` on joint `AB != BA` separation across all depths (`L = 2, 4, 8`); all non-trivial empirical margins are carried by Primary `S4-1`, `D2` (`NoFillerSnap`), `D3` (`NoIOuter_OWG`), and `body.K`-mutation non-bypass.

### D2.2 Honest 5-Organ Closed-Loop Coupling Matrix (`S4-1..S4-6`)

| Rung / Probe | Organ 1: Module 26 `Om_final` | Organ 2: `d435_discovery` (`g_oob`) | Organ 3: Multi-Sector `tau_s` | Organ 4: Live `wire.transport_step` | Organ 5: `I_outer ⊕ Q_in` Live `C0/C1` | Coupled Inside ONE Episode? |
|---|---|---|---|---|---|---|
| **`S4-1`** (Closed-Loop Mind) | **Env Gen + Passive Metadata** (`proto_body` -> `world_ops`; `0.0e+00` runtime effect in `wire.crystallized_om4`) | **Active** (unlabeled 90%-filler stream) | **Active** (continuous verifier-free `K = 3`) | **Active** (`448` live multi-sector steps/seed) | **Active** (`12 + 12`, `0.0` outer drift) | **Organs 2–5 YES; Organ 1 NO (`M2`)** |
| **`S4-2`** (Equivariance & `exp_next_15`) | Inactive | Inactive (per-sector Procrustes) | **Active** (grounded `m = 2`, `K = 5` consensus, `exp_next_15`) | Inactive (sector mats passed to `C0` query) | **Active** (`48 + 0`, live `C0`) | Modular (`tau_s -> C0`) |
| **`S4-3`** (`Probe B` Lag-128) | Inactive | **Active** (warmup binding-op discovery) | Inactive (single clean sector) | **Active** (`8.0` live steps/ep, both arms) | **Active** (`12 + 12`, `leak = 0.30/0.00`) | Organs 2, 4, 5 YES |
| **`S4-4`** (`Probe A` & `M = 64`) | Inactive | Inactive | Inactive | Inactive (`wire = None`) | **Active** (`128+0` / `64+0`, `Pullback W`) | Core Memory Spine |
| **`S4-5`** (`Probe D-PTB` & `D14`) | Inactive | Inactive | Inactive | Inactive (`wire = None`, `80 + 0` fast bank) | **Active** (`80+0` PTB / `64+0` `D14`) | Core Language Fast Bank |
| **`S4-6`** (`Probe E`, `45°`, Guard) | Inactive | **Active** (standalone guard check) | Inactive | Inactive (`wire = None`) | **Active** (`128+0` / `192+0`) | Core Detached Spine |

## D3. `[MAJOR M3]` Full `n = 20` `S4-2` Real `exp_next_15` Attribution & Collapse Boundaries

- **Sealed Alignment:** `max |diff| = 0.000e+00` (`Part A` `m2_clean`: `0.000e+00`, `Part C` `K = 5`: `0.000e+00`).
- **Zero-Leakage Real `exp_next_15` Audit:** `270` train / `180` test problems, `0` overlapping `problem_id`s, `taus_constant_across_all_20_folds = True`. `BestSingleCompany` (`0.5667`) is a **conservative per-fold oracle maximum** across donors (strictly above fixed best donor `Phi-4-mini = 0.4833`, `Qwen3-4B = 0.4556`, `Gemma-3-4B = 0.4056`).
- **Critical Attribution Disclosure (`M3`):** On real `20`-fold `exp_next_15`, **unweighted covariance pooling (`EqualPooled = 0.7167 ± 0.1507`) numerically outperforms `tau_s`-weighted pooling (`EquivWeighted = 0.6833 ± 0.1210`)** by **`+3.33 pp`** (`EquivWeighted − EqualPooled = -0.033333`, `3/10/7`, `p = 0.185547`). Although verifier-free `tau_s` accurately tracks donor fidelity per domain (Table D3.1), aggressively down-weighting the two noisier donors forfeits cross-company **rival-error cancellation** inside `fuse_sector_covariances_polar`, proving **multi-company covariance pooling—not `tau_s` weighting—drives `D6`**!

### D3.1 Real 3-Company `exp_next_15`: Per-Domain Verifier-Free `tau_s` vs True Train Accuracy & `20`-Fold Contrasts

| Domain (`n_train / n_test`) | `Qwen3-4B` `tau_s` (`Step / Final Acc`) | `Phi-4-mini` `tau_s` (`Step / Final Acc`) | `Gemma-3-4B` `tau_s` (`Step / Final Acc`) |
|---|---:|---:|---:|
| `d1_s3_slots` (`90 / 60`) | `0.1557` (`24.6% / 18.9%`) | `0.0291` (`30.5% / 13.3%`) | `0.1838` (`37.9% / 23.3%`) |
| `d2_aff_mod13` (`90 / 60`) | `0.9146` (`97.7% / 97.8%`) | `0.5993` (`86.6% / 85.6%`) | `0.2521` (`44.8% / 35.6%`) |
| `d3_dihedral_d4` (`90 / 60`) | `0.0218` (`21.0% / 17.8%`) | `0.0357` (`27.6% / 15.6%`) | `0.2236` (`58.6% / 47.8%`) |

| Real `exp_next_15` Paired Contrast (`20` Folds, `180` Test Problems) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| **`EquivWeighted − EqualPooled` (Weighting Effect)** | `-0.033333 ± 0.096056` | `[-0.078289, +0.011622]` | `3/10/7` | `0.185547` |
| `EqualPooled − BestSingleCompany` (per-fold oracle) | `+0.150000 ± 0.162322` | `[+0.074031, +0.225969]` | `15/3/2` | `0.001022` |
| `EquivWeighted − BestSingleCompany` (`D6` sealed) | `+0.116667 ± 0.127326` | `[+0.057077, +0.176257]` | `14/4/2` | `8.8501e-04` |
| `EqualPooled − Phi-4-mini` (fixed best donor) | `+0.233334 ± 0.203606` | `[+0.138043, +0.328624]` | `16/2/2` | `7.6294e-05` |
| `EquivWeighted − Phi-4-mini` (fixed best donor) | `+0.200000 ± 0.185925` | `[+0.112985, +0.287016]` | `15/3/2` | `1.0681e-04` |
| `EqualPooled − Qwen3-4B` | `+0.261111 ± 0.145431` | `[+0.193048, +0.329175]` | `19/1/0` | `3.8147e-06` |
| `EquivWeighted − Qwen3-4B` | `+0.227778 ± 0.146322` | `[+0.159297, +0.296259]` | `18/2/0` | `7.6294e-06` |
| `EqualPooled − Gemma-3-4B` | `+0.311111 ± 0.171376` | `[+0.230905, +0.391318]` | `19/1/0` | `3.8147e-06` |
| `EquivWeighted − Gemma-3-4B` | `+0.277778 ± 0.111111` | `[+0.225776, +0.329780]` | `20/0/0` | `1.9073e-06` |

### D3.2 Full `n = 20` Anchor-Corruption Stress (`S4-2` Part A) & `K = 5` Collusion Converse (`S4-2` Part C)

| Anchor Stress Regime (`n = 20` Fresh Seeds, `det_bijective_wrong`) | Live `C0` Traj Top-1 ± SD | Min | `tau_clean` | `tau_wrong_max` |
|---|---:|---:|---:|---:|
| `m_anchor = 1` clean (`sigma = 0.00`) | `0.909375 ± 0.279122` | `0.0625` | `1.000000` | `0.109000` |
| **`m_anchor = 2` clean (`S4-2` sealed)** | `1.000000 ± 0.000000` | `1.0000` | `1.000000` | `0.012625` |
| `m_anchor = 2` spherical noise `sigma = 0.25` | `1.000000 ± 0.000000` | `1.0000` | `0.885813` | `0.022083` |
| `m_anchor = 2` spherical noise `sigma = 0.50` | `1.000000 ± 0.000000` | `1.0000` | `0.640000` | `0.023883` |
| `m_anchor = 2` spherical noise `sigma = 0.75` | `1.000000 ± 0.000000` | `1.0000` | `0.409600` | `0.011716` |
| `m_anchor = 2` spherical noise `sigma = 1.00` (45°) | `1.000000 ± 0.000000` | `1.0000` | `0.250000` | `0.014230` |
| `m_anchor = 2` `1/2` random-wrong anchor | `1.000000 ± 0.000000` | `1.0000` | `0.062500` | `0.010000` |
| **`m_anchor = 2` `1/2` Byzantine `B1`-wrong anchor (COLLAPSE)** | `0.179688 ± 0.285670` | `0.0000` | `0.156250` | `0.109375` |
| `m_anchor = 4` `1/4` Byzantine `B1`-wrong anchor (RESCUED) | `1.000000 ± 0.000000` | `1.0000` | `0.316406` | `0.015250` |

| Zero-Verifier Consensus Regime (`n = 20`, `0` Anchors) | Live `C0` Traj Top-1 ± SD | Min | `tau_clean` | `tau_wrong_max` |
|---|---:|---:|---:|---:|
| **`K = 5` (`2 clean + 3 distinct wrong`, `D5` sealed)** | `1.000000 ± 0.000000` | `1.0000` | `0.499408` | `0.000804` |
| `K = 5` (`2 clean + 2 colluding + 1 distinct`, symmetry tie) | `0.435937 ± 0.467649` | `0.0000` | `0.248894` | `0.250994` |
| **`K = 5` (`2 clean + 3 colluding wrong`, Thm 1(c) converse)** | `0.048438 ± 0.037218` | `0.0000` | `0.026835` | `0.315443` |
| `K = 3` (`1 clean + 2 distinct wrong`, info-theoretic floor) | `0.250000 ± 0.363021` | `0.0000` | `0.329089` | `0.542179` |

- **Exact Adversarial Boundaries (`n = 20`):** Grounded equivariance withstands continuous spherical anchor noise up to `sigma = 1.00` (45°: `1.0000`), but **`1/2` Byzantine `B1`-wrong anchor** crushes `tau_clean` down to `0.1562` vs `tau_wrong_max = 0.1094` and collapses Top-1 by `+0.820312` (`p = 7.6294e-06`) to **`0.1797`** (`0.0885` across the `18/20` seeds where `B1` disagreed with `cayley` on the sampled anchor, tying `tau_clean == tau_B1 == 0.0625`; scaling to `m_anchor = 4` restores `1.0000`, `p = 7.6294e-06`). For zero-verifier consensus, `3` colluding wrong sectors defeat `2` clean sectors (`0.0484`, Δ = `+0.951562`, `p = 1.9073e-06`), empirically matching Wave 18 Theorem 1(c)'s formally proved collusion converse.

## D4. `[MAJOR M4]` Full `20`-Chunk `Probe D-PTB` Unbundling, WT-2 `<unk>` Reversal & `D14` Settling

- **Sealed Alignment & Numerical Hygiene:** `max |diff| = 0.000e+00` across ALL `20` PTB test chunks (`78,574` tokens, 1st-ever look) on ALL `5` shared sealed arms (`max_prob_norm_err = 7.772e-16`), and `max |diff| = 0.000e+00` on `D14` settling across all `20` seeds and `6` `Δ` levels.

### D4.1 Full `20`-Chunk `Probe D-PTB` Attribution Table (`78,574` Tokens, Look #1)

| PTB Arm (`20` Chunks, `78,574` Tokens) | All TW NLL (PPL) | TW Gain vs `NoOsc` | Chunk-Mean NLL | Firing `%` (`All / Queried`) | Exact Mean `h_bar` |
|---|---:|---:|---:|---:|---:|
| `NoOsc` (frozen `zero_nn` mix, sealed) | `5.018638 (151.21)` | `+0.000000` | `5.013259` | `0.00% / 0.00%` | `—` |
| **`RestingGap_S4_DampedSafe` (`d435` sealed)** | `5.017363 (151.01)` | `+0.001274` | `5.011998` | `7.17% / 15.48%` | `0.7883` |
| `OldGap_S4_DampedSafe` | `5.017367 (151.01)` | `+0.001270` | `5.011999` | `7.29% / 15.74%` | `0.7883` |
| `OldGap_S4_Uncond` (`d434`-equiv) | `5.017367 (151.01)` | `+0.001270` | `5.011999` | `7.29% / 15.74%` | `0.7883` |
| `RestingGap_S4_BlindFixed` (sealed) | `5.017370 (151.01)` | `+0.001267` | `5.012004` | `7.10% / 15.34%` | `0.7930` |
| `ClearGap_S0_NoCC_Sym` (sealed) | `5.017455 (151.03)` | `+0.001182` | `5.012088` | `6.71% / 14.49%` | `0.8210` |
| `RestingGap_S0_NoCC_Sym` (Gap-Matched) | `5.017563 (151.04)` | `+0.001075` | `5.012186` | `6.24% / 13.48%` | `0.8206` |
| `ClearGap_S0_AsymCC` (`D13` sealed) | `5.017485 (151.03)` | `+0.001153` | `5.012119` | `6.56% / 14.18%` | `0.8108` |
| `RestingGap_S0_AsymCC` (Gap-Matched) | `5.017542 (151.04)` | `+0.001095` | `5.012165` | `6.11% / 13.21%` | `0.8107` |

### D4.2 Full `20`-Chunk Paired Exact `2^20` DP Wilcoxon Contrasts on PTB (Positive = First Arm Lower NLL)

| PTB Paired Contrast (`20` Chunks) | TW NLL Gain | Chunk-Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---:|---|---:|---:|
| **`RestingGap_S4_DampedSafe` vs `NoOsc` (Primary `S4-5`)** | `+0.001274` | `+0.001261 ± 0.000469` | `[+0.001042, +0.001480]` | `20/0/0` | `1.9073e-06` |
| `RestingGap − OldGap` on `S4_DampedSafe` | `+0.000004` | `+0.000001 ± 0.000120` | `[-0.000056, +0.000057]` | `10/0/10` | `0.927279` |
| `OldGap_DampedSafe` vs `OldGap_Uncond` | `+0.000000` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| **`S4_DampedSafe` vs `S4_BlindFixed` (sealed null check)** | `+0.000007` | `+0.000006 ± 0.000040` | `[-0.000013, +0.000025]` | `9/2/9` | `0.957848` |
| `RestingGap_S4` vs `ClearGap_S0_NoCC_Sym` (sealed) | `+0.000092` | `+0.000090 ± 0.000159` | `[+0.000016, +0.000164]` | `15/0/5` | `0.017660` |
| **Gap-Matched `RestingGap_S4` vs `RestingGap_S0_NoCC_Sym`** | `+0.000200` | `+0.000188 ± 0.000269` | `[+0.000061, +0.000314]` | `18/0/2` | `0.001749` |
| `OldGap_S4` vs `ClearGap_S0_NoCC_Sym` | `+0.000088` | `+0.000089 ± 0.000171` | `[+0.000009, +0.000170]` | `17/0/3` | `0.014973` |
| `RestingGap_S4` vs `ClearGap_S0_AsymCC` (`D13` sealed) | `+0.000121` | `+0.000120 ± 0.000203` | `[+0.000025, +0.000216]` | `16/0/4` | `0.012377` |
| **Gap-Matched `RestingGap_S4` vs `RestingGap_S0_AsymCC`** | `+0.000179` | `+0.000167 ± 0.000258` | `[+0.000046, +0.000287]` | `15/0/5` | `0.006512` |
| `OldGap_S4` vs `ClearGap_S0_AsymCC` | `+0.000117` | `+0.000120 ± 0.000213` | `[+0.000020, +0.000219]` | `17/0/3` | `0.013458` |
| `RestingGap` vs `ClearGap` on `S0_NoCC_Sym` | `-0.000108` | `-0.000098 ± 0.000198` | `[-0.000190, -0.000005]` | `5/0/15` | `0.019234` |
| `RestingGap` vs `ClearGap` on `S0_AsymCC` | `-0.000058` | `-0.000046 ± 0.000251` | `[-0.000164, +0.000072]` | `6/0/14` | `0.205671` |

- **Exact `20`-Chunk PTB Mechanistic Attribution (`M4`):** Both `RestingGap` (`+0.000001`, `10/0/10`, `p = 0.927279`) and `DampedSafeBgHbar` (`S4 vs BlindFixed`: `+0.000006`, `9/2/9`, `p = 0.957848`; `OldGap DampedSafe vs Uncond`: `+0.000000`, `0/20/0`) are **inert on PTB**! `S4`'s real edge over `S0` (unmatched `+0.000090`, `p = 0.017660` vs `S0_NoCC_Sym`, `+0.000120`, `p = 0.012377` vs `S0_AsymCC`; gap-matched widens to `+0.000188` / `+0.000167`) is driven by `S4`'s lower quartic familiarity bar (`mean_query_hbar = 0.7883` vs `S0_NoCC_Sym` `0.8210` / `S0_AsymCC` `0.8108`) and `trace_leak = 0.30` raising episodic firing (`15.48%` vs `14.49%` / `14.18%`). De-bundled live oscillator share on PTB remains modest (`5.15%` on `2-scale`, `3.64%` on `Uni+BiCache`).

### D4.3 Sealed `20`-Chunk PTB Disclosures (`matched_attribution_contrasts`, `oscillator_firing_rates`, All Strata) & WT-2 9th-Look `<unk>` Reversal

#### Locked `audit_extract.json` PTB `matched_attribution_contrasts` & `oscillator_firing_rates` (Omitted From `REPORT.md`)

| Sealed PTB Arm (`audit_extract.json`) | Total Tokens | Total Queries | Total Lit Hits | `%` All Tokens Lit | `%` Queried Lit |
|---|---:|---:|---:|---:|---:|
| `s4_damped_safe_bg` | `78,574` | `36,371` | `5,630` | `7.17%` | `15.48%` |
| `matched_blind_fixed_bg` | `78,574` | `36,371` | `5,580` | `7.10%` | `15.34%` |
| `matched_s0_nocc_sym` | `78,574` | `36,371` | `5,270` | `6.71%` | `14.49%` |
| `matched_s0_asym_cc` | `78,574` | `36,371` | `5,156` | `6.56%` | `14.18%` |

| Sealed PTB `matched_attribution_contrasts` (`audit_extract.json`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `s4_vs_matched_s0_nocc_sym` | `+0.000090 ± 0.000159` | `[+0.000016, +0.000164]` | `15/0/5` | `0.017660` |
| `s4_vs_matched_blind_fixed_bg` | `+0.000006 ± 0.000040` | `[-0.000013, +0.000025]` | `9/2/9` | `0.957848` |

#### Complete PTB All-Strata Disclosure (`audit_extract.json`, `s4_damped_safe_bg_live_osc_mix` vs `no_osc_frozen_zero_nn_mix`, Look #1)

| PTB Stratum (`n` Tokens, Look #1) | `NoOsc` TW NLL | `S4` TW NLL | TW Gain | Chunk-Mean NLL Gain (`W/T/L`, `p`) | Top-1 Δ (`W/T/L`, `p`) | MRR Δ (`W/T/L`, `p`) |
|---|---:|---:|---:|---|---|---|
| `all` (`78,574`) | `5.018638` | `5.017363` | `+0.001275` | `+0.001261` (`20/0/0`, `p = 1.9073e-06`) | `+0.000000` (`2/16/2`, `p = 1.000000`) | `+0.000054` (`16/0/4`, `p = 0.026642`) |
| `in_vocab` (`73,784`) | `5.172892` | `5.171538` | `+0.001354` | `+0.001337` (`20/0/0`, `p = 1.9073e-06`) | `-0.000000` (`2/16/2`, `p = 0.875000`) | `+0.000061` (`17/0/3`, `p = 0.017654`) |
| `repeat_c_gt_0` (`45,503`) | `3.626181` | `3.624878` | `+0.001303` | `+0.001270` (`20/0/0`, `p = 1.9073e-06`) | `+0.000001` (`2/16/2`, `p = 1.000000`) | `+0.000081` (`16/0/4`, `p = 0.043211`) |
| `novel_c_eq_0` (`33,071`) | `6.934544` | `6.933310` | `+0.001234` | `+0.001248` (`20/0/0`, `p = 1.9073e-06`) | `+0.000000` (`0/20/0`, `p = 1.000000`) | `+0.000017` (`19/0/1`, `p = 7.6294e-06`) |
| `novel_in_vocab_content` (`26,188`) | `7.589168` | `7.587932` | `+0.001236` | `+0.001264` (`20/0/0`, `p = 1.9073e-06`) | `+0.000000` (`0/20/0`, `p = 1.000000`) | `+0.000016` (`18/0/2`, `p = 3.4332e-05`) |
| `unk_target` (`4,790`) | `2.642533` | `2.642491` | `+0.000042` | `+0.000016` (`7/0/13`, `p = 0.164957`) | `+0.000000` (`0/20/0`, `p = 1.000000`) | `-0.000058` (`1/16/3`, `p = 0.250000`) |

#### Disclosed Non-Primary WT-2 `Probe D` (9th Look, `231,404` Tokens) All-Strata Table (`<unk>` Reversal)

| WT-2 Stratum (`n` Tokens, 9th Look) | `NoOsc` TW NLL | `S4` TW NLL | TW Gain | Chunk-Mean NLL Gain (`W/T/L`, `p`) | Top-1 Δ (`W/T/L`, `p`) | MRR Δ (`W/T/L`, `p`) |
|---|---:|---:|---:|---|---|---|
| `all` (`231,404`) | `5.291487` | `5.288852` | `+0.002635` | `+0.002648` (`20/0/0`, `p = 1.9073e-06`) | `-0.000012` (`3/12/5`, `p = 0.367188`) | `+0.000026` (`14/0/6`, `p = 0.032768`) |
| `in_vocab` (`220,664`) | `5.375850` | `5.373076` | `+0.002774` | `+0.002778` (`20/0/0`, `p = 1.9073e-06`) | `-0.000012` (`3/12/5`, `p = 0.382812`) | `+0.000028` (`15/0/5`, `p = 0.016685`) |
| `repeat_c_gt_0` (`180,156`) | `4.359879` | `4.357524` | `+0.002355` | `+0.002358` (`20/0/0`, `p = 1.9073e-06`) | `-0.000015` (`3/12/5`, `p = 0.382812`) | `+0.000029` (`13/0/7`, `p = 0.047403`) |
| `novel_c_eq_0` (`51,248`) | `8.566440` | `8.562821` | `+0.003619` | `+0.003654` (`20/0/0`, `p = 1.9073e-06`) | `+0.000000` (`0/20/0`, `p = 1.000000`) | `+0.000016` (`18/0/2`, `p = 0.006104`) |
| `novel_in_vocab_content` (`46,514`) | `8.954379` | `8.950470` | `+0.003909` | `+0.003964` (`20/0/0`, `p = 1.9073e-06`) | `+0.000000` (`0/20/0`, `p = 1.000000`) | `+0.000019` (`19/0/1`, `p = 4.4632e-04`) |
| **`unk_target` (REVERSAL)** (`10,740`) | `3.558164` | `3.558385` | `-0.000221` | `-0.000266` (`3/0/17`, `p = 2.6703e-05`) | `+0.000000` (`0/20/0`, `p = 1.000000`) | `-0.000013` (`3/3/14`, `p = 0.122559`) |

- **WT-2 `<unk>` Disclosure (`M4`):** While WT-2 All NLL stays positive (`+0.002635` TW, `+0.002648` chunk-mean, `p = 1.9073e-06`), the non-primary WT-2 9th-look `<unk>` stratum exhibits a statistically significant NLL reversal (`-0.000221` TW, chunk-mean **`-0.000266`**, `3/0/17`, **`p = 2.6703e-05`**) that was present in `audit_extract.json` but omitted from `REPORT.md` (whereas PTB Look #1 `<unk>` is neutral at `+0.000016`, `p = 0.164957`).

### D4.4 Full `n = 20` `D14` Exact-Constant-`g1_eff` Adaptive Settling: `RestingGap` vs `OldGap`

| Mode (`n = 20` Fresh Seeds) | `|Δg1_eff|` | `Δ=0.60` | `Δ=0.45` | `Δ=0.30` | `Δ=0.20` | `Δ=0.10` | `Δ=0.05` (Top-1) | Span (`0.05 − 0.60`) ± SD | W/T/L (`p`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`RestingGap` (`d435` sealed)** | `1.776e-15` | `16.4105` | `16.4332` | `16.4945` | `16.8809` | `17.9719` | `19.4840` (`0.9996`) | `+3.0734 ± 0.1127` | `20/0/0` (`1.9073e-06`) |
| `OldGap` (`d434` gap ODE) | `1.776e-15` | `16.6871` | `16.6063` | `16.6898` | `17.0086` | `18.1828` | `19.0715` (`0.7648`) | `+2.3844 ± 0.3327` | `20/0/0` (`1.9073e-06`) |

- **Authentic `RestingGap` Physics Benefit on `D14`:** Exact-constant-`g1_eff` rivalry (`g1_eff = 6.343828125`, `max |Δg1_eff| = 1.776e-15`) produces a large positive rivalry span under BOTH gap modes (`RestingGap`: `+3.0734` ticks, `strictly_monotonic_all_6 = True`, `20/0/0`, `p = 1.9073e-06`; `OldGap`: `+2.3844` ticks, `strictly_monotonic_all_6 = False` [noisy dip at `Δ = 0.45`], `20/0/0`, `p = 1.9073e-06`), and `RestingGap` lifts low-margin `Δ = 0.05` Top-1 from **`0.7648`** to **`0.9996`** (Δ = `+0.234766`, `20/0/0`, `p = 1.9073e-06`) while widening the rivalry span by `+0.6891` ticks (`p = 1.9073e-06`).

## D5. `[MINOR m2 & m3]` Full `n = 20` `S4-3` Matched Live-Transport `2×2` & `S4-6` Discovery Stress Boundaries

### D5.1 Full `n = 20` `S4-3` (`Probe B` Lag-128) Matched Live-Transport `2×2×2` Factorial (`m3`)

- **Sealed Alignment & Fairness Receipts:** `max |diff| = 0.000e+00` across all `5` shared sealed Lag-128 arms; `min ||[R_a, R_b]||_F = 11.1180`; `oracle_vs_disc_mask_max_diff_unfac = 0.000000` (`0` asymmetry between oracle and discovered masks!). BOTH factored (`12+12`) and unfactored (`M = 24`) live-transport arms execute identical **`8.0`** live `wire.transport_step` calls/episode.

| Lag-128 Arm (`n = 20`, `320` Episodes/Arm) | 2-Hop Fact Top-1 | `Q_in` Top-1 | Dual-Task Joint ± SD | Live `TransSteps` | Order-Swap Error `%` |
|---|---:|---:|---:|---:|---:|
| **`Fact 12+12 | LiveTrans | leak=0.30` (sealed)** | `0.9875` | `0.7094` | `0.8484 ± 0.0520` | `8.0` | `0.00%` |
| `Unfac M24 | LiveTrans | leak=0.30 | OrMask` (sealed) | `0.4813` | `0.7656` | `0.6234 ± 0.0943` | `8.0` | `20.31%` |
| `Unfac M24 | LiveTrans | leak=0.30 | DiscMask` | `0.4813` | `0.7656` | `0.6234 ± 0.0943` | `8.0` | `20.31%` |
| `Fact 12+12 | NoTrans | leak=0.30` (`D8` sealed) | `0.0000` | `0.7094` | `0.3547 ± 0.0468` | `0.0` | `49.38%` |
| `Unfac M24 | NoTrans | leak=0.30` | `0.0031` | `0.7625` | `0.3828 ± 0.0554` | `0.0` | `50.31%` |
| **`Fact 12+12 | LiveTrans | leak=0.00` (`D7` sealed)** | `0.9906` | `0.3187` | `0.6547 ± 0.0569` | `8.0` | `0.00%` |
| `Unfac M24 | LiveTrans | leak=0.00 | OrMask` (`D7` sealed) | `0.5594` | `0.4781` | `0.5188 ± 0.1264` | `8.0` | `12.19%` |
| `Fact 12+12 | NoTrans | leak=0.00` | `0.0000` | `0.3187` | `0.1594 ± 0.0632` | `0.0` | `49.38%` |
| `Unfac M24 | NoTrans | leak=0.00` | `0.0000` | `0.4719` | `0.2359 ± 0.0869` | `0.0` | `47.81%` |

| `S4-3` Lag-128 Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `LiveTrans, leak=0.30`: `Fact − Unfac` (Primary `S4-3`) | `+0.225000 ± 0.089888` | `[+0.182931, +0.267069]` | `20/0/0` | `1.9073e-06` |
| `LiveTrans, leak=0.00`: `Fact − Unfac` (`D7`) | `+0.135937 ± 0.101020` | `[+0.088659, +0.183216]` | `17/2/1` | `1.5259e-05` |
| `Fact, leak=0.30`: `LiveTrans − NoTrans` (`D8`) | `+0.493750 ± 0.012825` | `[+0.487748, +0.499752]` | `20/0/0` | `1.9073e-06` |
| `Unfac, leak=0.30`: `LiveTrans − NoTrans` | `+0.240625 ± 0.070317` | `[+0.207716, +0.273534]` | `20/0/0` | `1.9073e-06` |
| Interaction `(L30 − L00)` on `(Fact − Unfac)` | `+0.089063 ± 0.068221` | `[+0.057134, +0.120991]` | `17/3/0` | `1.5259e-05` |

- **Transparent `m3` Disclosures:** (i) `process_raw_relational_fact_stream` uses a symmetric multi-token lookahead loop (`t+1` & `while op_flags[k_end]`) across ALL compared arms (disclosed in §6); (ii) `D8` (`NoTransport`) is structurally forced near `0.0000` (`fact_top1 = 0.0000`, swap rate `49.4%`) because `W_in[op_2]` is candidate decoy #4; non-trivial live-transport separation is carried by Primary `S4-3` (`+0.2250`, swap `0.00%` vs `20.31%`) and matched `leak = 0.00` `D7` (`+0.1359`, `p = 1.5259e-05`).

### D5.2 Full `n = 20` `S4-6` `d435_discovery.py` (`g_oob`) Stress Boundaries (`WT-2` & Isotropic `S^63`, `m2`)

- **Sealed `S4-6` Anisotropic WT-2 Guard (`120` Fillers):** `n_ops = 0, sigma = 0.14` `fill_F1 = 1.0000`, `sigma = 0.30` `fill_F1 = 1.0000` (`0` total FPs across `20` seeds), `small-angle 0.25 rad` `op_F1 = 1.0000`.

| Stress Regime (`n = 20` Fresh Seeds, `40` Fillers) | WT-2 `d435` `op_F1 / fill_F1` (`FP`) | WT-2 `d434` `op_F1 / fill_F1` (`FP`) | `S^63` `d435` `op_F1 / fill_F1` (`FP`) | `S^63` `d434` `op_F1 / fill_F1` (`FP`) |
|---|---|---|---|---|
| Isotropic `n_ops = 0`, `sigma = 0.00` | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Isotropic `n_ops = 0`, `sigma = 0.14` | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.8345` (`8.40`) | `1.0000 / 1.0000` (`0.00`) | `0.9500 / 0.9994` (`0.05`) |
| Isotropic `n_ops = 0`, `sigma = 0.30` | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.4823` (`21.95`) | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.9330` (`4.95`) |
| Isotropic `n_ops = 0`, `sigma = 1.00` | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.4914` (`21.80`) | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.4980` (`21.60`) |
| Isotropic `n_ops = 0`, `sigma = 5.00` | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.6677` (`14.45`) | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.5204` (`20.50`) |
| Isotropic `n_ops = 6`, `sigma = 0.00` | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Isotropic `n_ops = 6`, `sigma = 0.14` | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Isotropic `n_ops = 6`, `sigma = 0.30` | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Isotropic `n_ops = 6`, `sigma = 1.00` | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Isotropic `n_ops = 6`, `sigma = 5.00` | `1.0000 / 1.0000` (`0.00`) | `0.9955 / 0.9994` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Coherent drift `theta = 0.50` (`n_ops = 6`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Coherent drift `theta = 1.00` (`n_ops = 6`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Coherent drift `theta = 1.60` (`n_ops = 6`) | `0.8890 / 0.9905` (`0.05`) | `0.8890 / 0.9905` (`0.05`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| Coherent drift `theta = 1.80` (`n_ops = 6`, boundary) | `0.3081 / 0.6851` (`11.65`) | `0.3081 / 0.6851` (`11.65`) | `0.7649 / 0.9773` (`0.00`) | `0.7649 / 0.9773` (`0.00`) |
| **`50%` mixed drift `theta = 1.00` (`n_ops = 6`, win!)** | `1.0000 / 1.0000` (`0.00`) | `0.3750 / 0.6667` (`20.00`) | `1.0000 / 1.0000` (`0.00`) | `0.3750 / 0.6667` (`20.00`) |
| `n_ops = 0` all-filler coherent drift `0.10 rad` | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.7606` (`11.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |
| `n_ops = 0` all-filler coherent drift `0.20 rad` | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.8056` (`10.25`) | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.6618` (`14.80`) |
| **`n_ops = 0` all-filler coherent drift `0.25 rad` (FP BOUNDARY)** | `0.0000 / 0.7701` (`14.85`) | `0.0000 / 0.7259` (`12.30`) | `0.0000 / 0.1992` (`34.75`) | `0.0000 / 0.7110` (`12.50`) |
| `n_ops = 0` all-filler coherent drift `0.50 rad` (FP) | `0.0000 / 0.7552` (`11.55`) | `0.0000 / 0.7552` (`11.55`) | `0.0000 / 0.7628` (`10.70`) | `0.0000 / 0.7628` (`10.70`) |
| `n_ops = 0` all-filler coherent drift `1.00 rad` (FP) | `0.0000 / 0.7540` (`10.90`) | `0.0000 / 0.7540` (`10.90`) | `0.0000 / 0.4844` (`22.20`) | `0.0000 / 0.4844` (`22.20`) |
| Small-angle active ops `0.10 rad` (`sigma = 0.14`) | `0.0000 / 0.9302` (`0.00`) | `0.0000 / 0.0000` (`40.00`) | `0.0000 / 0.9302` (`0.00`) | `0.0000 / 0.9302` (`0.00`) |
| Small-angle active ops `0.15 rad` (below floor) | `0.0000 / 0.9302` (`0.00`) | `0.0000 / 0.0000` (`40.00`) | `0.0000 / 0.9302` (`0.00`) | `0.0000 / 0.9296` (`0.05`) |
| **Small-angle active ops `0.20 rad` (DETECTION FLOOR)** | `0.4133 / 0.9498` (`0.00`) | `0.0000 / 0.1413` (`34.10`) | `0.9955 / 0.9994` (`0.00`) | `0.9500 / 0.9959` (`0.05`) |
| **Small-angle active ops `0.25 rad` (WT-2 RESCUE!)** | `1.0000 / 1.0000` (`0.00`) | `0.0000 / 0.7281` (`10.95`) | `1.0000 / 1.0000` (`0.00`) | `0.9923 / 0.9987` (`0.10`) |
| Small-angle active ops `0.50 rad` | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) | `1.0000 / 1.0000` (`0.00`) |

- **Exact `m2` Phase Boundaries (`n = 20`):** `d435_discovery.py` achieves **`0` total FPs** across ALL isotropic `sigma = 0.00..5.00` on BOTH WT-2 and `S^63` (vs `d434`'s `14.45/40` FPs), maintains `1.0000` F1 through `1.00 rad` coherent drift on BOTH manifolds (`1.60 rad`: WT-2 `0.8890`, `S^63` `1.0000`; `1.80 rad` boundary: WT-2 `0.3081`, `S^63` `0.7649`), beats `d434` on `50%` mixed drift (`1.00 rad`: WT-2 `1.0000` vs `0.3750`), and rescues WT-2 `0.25 rad` ops (`1.0000` vs `d434` `0.0000`). Its two sharp failure boundaries are: (i) **`n_ops = 0` all-filler coherent drift `>= 0.25 rad`** (`14.85/40` WT-2 and `34.75/40` `S^63` FPs because coherent drift passes `g_oob > 0.010 & z_oob > 3.0` and triggers largest-gap bisection of the unimodal drift cluster; `0.00` / `0.00` at `0.20 rad`); and (ii) **small-angle active ops below `~0.20 rad`** (`WT-2 op_F1 = 0.0000` at `0.15 rad`, `0.4133` at `0.20 rad`).

## 6. Corrected & Superseding `LEDGER.md` Mechanism Classification Table (Superseding `REPORT.md` §2)

> **Superseding Corrections (`m1`, `m5`, `M1–M4`):** `d435_body.py` contains **literal `0`** explicit, disguised, or manual `argmax`/sorting operations anywhere in the file (`0` hits across `21` audited `.py` files), and `d435` is explicitly **NOT `LEDGER`-closed** (`ledger_closed = False`). This table formally retracts `REPORT.md` L26's hardcoded `delta_safe = 0.12` typo (locked `S4BodyConfig.h_match_delta_safe = 0.11` [`m1`]), discloses `_run_decoupled_gap_ode`'s `r_gap_rest = 0.025, sigma_gap = 0.010` radial resting-ring attractor & clamps (`M1`, `m5`), and explicitly separates credit between `RestingGap` and `DampedSafeBgHbar`.

| Mechanism | Code Location | Superseding `LEDGER.md` Category | Corrected Scope, Retractions, Credit Split & Failure Boundaries |
|---|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (`C0`, `_integrate_c0_ode`) **`[m5 CORRECTED]`** | `d435_body.py:1076-1195` | **PHYSICS (with numerical stability clamps)** | Continuous exponential rate-step ODE with literal `0` `argmax`/sort; explicitly discloses hard `amp_max = 4.0` radial clamping and `[-20, 2]` exponent clipping (`m5`). |
| Continuous decoupled inter-cue resting-ring gap ODE (`_run_decoupled_gap_ode`) **`[M1, m5 ADDED]`** | `d435_body.py:86-89, 1009-1075` | **PHYSICS / BROADCAST (radial resting-ring attractor + stability guards)** | `dr/dt = -lambda_gap (r - r_gap_rest) + sigma_gap dW` (`gap_steps = 24, lambda_gap = 6.0, r_gap_rest = 0.025, sigma_gap = 0.010`) with `mag <= 1e-12` zero-division guard and `amp_max = 4.0` cap. **Credit (`M1`):** Cuts initial radial CV `5.4×`; drives **`100%`** of `Probe A` `0.3095 -> 0.3552`, **`77.5%`** of unmatched `S4 − S0_NoCC_90`, **`100%`** of fresh Tight `M = 64` `0.150 -> 0.000`, masks `OldGap_DampedSafe`'s `-0.1193` `Probe E` collapse, lifts `D14` `Δ = 0.05` Top-1 `0.7648 -> 0.9996`, and causes benign Gate #49 over-accuracy (`99.26%` of oracle); inert on PTB (`p = 0.927279`). |
| Stored-floor-damped `DampedSafeBgHbar` scalar EMA (`h_match_ema` + `h_match_delta_safe = 0.11`) **`[M1, M4, m1 CORRECTED]`** | `d435_body.py:97-99, 980-1007` | **BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3) | **`m1` Correction:** Locked `h_match_delta_safe = 0.11` (retracting `REPORT.md` L26's hardcoded `0.12`). **Credit Split (`M1`, `M4`):** Genuinely cured historical `43428` (`7 -> 0` under `OldGap`), **BUT** is identical to `Uncond` on `Probe A` (`+0.000000`), inert on fresh Tight `M = 64` under `OldGap` (`0.150`), inert on PTB (`p = 0.957848`), and causes **`-0.1193`** `Probe E` cluster collapse under `OldGap` (masked by `RestingGap`). |
| Wave 16-A Adaptive `loheRHS` Settling (`adaptive_settle=True`) | `d435_body.py` | **PHYSICS / BROADCAST** | Global scalar order-parameter halting verified in `D14` under exact constant `g1_eff` (`|Δg1_eff| = 1.776e-15`) under BOTH `RestingGap` (`+3.0734` ticks) and `OldGap` (`+2.3844` ticks). |
| Amplitude-weighted physical mouth superposition (`_physical_mouth_readout`) | `d435_body.py` | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` across unified `I_outer ⊕ Q_in`. |
| Local lit-only leaky Hebbian trace update (`C1`, `trace_leak = 0.30`, `mu = 0.90`) | `d435_body.py` | **PHYSICS** | Local lit-only exponential relaxation + accumulation; de-confounded at `leak = 0.00` in `D7` (`+0.1359`, `p = 1.5259e-05`), and drives `S4 > S0` on PTB jointly with lower `h_bar = 0.7883`. |
| Single-pass 1st-moment feedforward recall (`query_recall`) | `d435_body.py` | **PHYSICS / BROADCAST** (minor Python `1/N_act` mean) | Strictly single-pass (`0` retry loops, `0` `np.std`). |
| Per-register maturity threshold `in_use_mask = (||T_key|| > 0.20)` & `-12.0` clamp | `d435_body.py` | **QUALIFIED COMPUTED PER-REGISTER THRESHOLD** | Explicit Python boolean mask hard-clamping inactive/spare excitability to `-12.0` per register. |
| Discrete two-phase Python trial branch `if not np.any(lit):` & bank-full branch | `d435_body.py` | **BROADCAST / QUALIFIED COMPUTED CONTROL FLOW** | Python branch launches Phase 1b spare recruitment or quadratic `h^2` full-bank competition when Phase 1 ends zero-lit. |
| Live Space ⊕ Gauge Metriplectic RK4 ODE (`crystallize_gauge_algebra_live`, Module 26) **`[M2 CORRECTED]`** | `d435_body.py`, `d435_probes.py:559-582` | **PHYSICS (Continuous Coupled Riemannian-Symplectic ODE — Env-Gen Scope)** | Pure-NumPy RK4 with exact sphere/skew retraction (`monotone_legal = 20/20`, Jacobi-Noether `1.088e-15`, `|chi| = 1.0`). **`M2` Retraction:** Runs on separate `proto_body` to synthesize benchmark `world_ops`; `wire.crystallized_om4` is passive metadata (`0.0e+00` runtime effect in episode). |
| Active Multi-Sector `O(D)` Gauge Wire (`MetriplecticGaugeWireS4`) & Stream Processors **`[M2, m3, m4 SCOPED]`** | `d435_body.py` | **REVERSIBLE ISOMETRIC FIBER + COMPUTED TOKEN-ID DISPATCH & EXTERNAL BUFFERS** | Executes REAL live multi-sector `tau_s`-weighted `transport_step` in `S4-1` (Organs 2–5 genuinely closed-loop; `L = 8` carries `96.0%` of `S4-1` [`m4`]) and `S4-3` (`8.0` steps/ep on BOTH arms). Discloses dict lookup, external non-ODE `z_work`/`u_depth` buffers, and `process_raw_relational_fact_stream`'s symmetric multi-token lookahead (`t+1` & `while op_flags[k_end]`, `m3`). |
| Offline Split-Half Null-Variance Stream Discovery (`discover_gauge_operators_from_stream_s4`) **`[m2 BOUNDED]`** | `d435_discovery.py` | **OFFLINE CAUSAL ANALYTICAL GEOMETRY + COMPUTED SPLIT-HALF GUARD** | Strictly outside `d435_body.py`; `0` FPs across all isotropic `sigma = 0..5.0` on WT-2 & `S^63`, rescues WT-2 `0.25 rad` ops (`1.0000`). **`m2` Boundaries:** (i) `n_ops = 0` all-filler coherent drift `>= 0.25 rad` triggers `14.85/40` (WT-2) to `34.75/40` (`S^63`) FPs; (ii) small-angle floor `~0.20 rad` (`0.0000` at `<= 0.15 rad`). |
| Unified Grounded (`m_anchor = 2`), Zero-Verifier `K = 5` Consensus & Real `exp_next_15` Equivariance (`tau_s`) **`[M3 SCOPED]`** | `d435_discovery.py` | **OFFLINE CAUSAL ALGEBRAIC GEOMETRY + LIVE `C0` SUPERPOSITION** | Retires majority filter (`D4`); breaks `det_bijective_wrong` (`S4-2`, `D5`). **`M3` Corrections:** (i) On real `exp_next_15`, unweighted `EqualPooled` (`0.7167`) numerically beats `EquivWeighted` (`0.6833`, `p = 0.185547`) — covariance pooling drives `D6`; (ii) `1/2` Byzantine `B1` anchor collapses to `0.1797` (rescued at `m = 4`: `1.0000`); (iii) `K = 5` `3`-colluding wrong collapses to `0.0484` (Wave 18 Thm 1(c) converse). |
| Train-only Pullback `W = G^{-1/2}`, Frozen Zero-NN WT-2 & PTB Ear/Mouth **`[M4, m3, m4 NOTED]`** | `d435_data.py`, `d435_probes.py` | **OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR / BENCHMARK HARNESS** | Strictly train-only (`test_parsed_at_load = False`). Notes: `S4-1` `D1` (`NoM26_Cartan`) & `S4-3` `D8` (`NoTransport`) are algebraically/structurally near `0.0000`; PTB Look #1 live oscillator share is `5.15%` / `3.64%`; non-primary WT-2 9th-look `<unk>` NLL reverses (`-0.000266`, `p = 2.6703e-05`). |

## 7. Mandatory Stage `S5` (`d436`) Handoff Requirements (Directly Informed by `M1–M4` & `m2`)

1. **True Live Organ-1 (`Module 26`) Episode Coupling (`M2`):** Eliminate the separate `proto_body` -> `world_ops` -> passive `wire.crystallized_om4` disconnect by having Module 26's online metriplectic gauge ODE `Om_dot_a` directly parameterize and co-evolve the live episode transport generators `R_a(t) = exp(Om_a(t))` from raw sensory transition residuals inside ONE organism — verified by a non-zero live-perturbation gate on `crystallized_om4`.
2. **De-Confounded Gap Dynamics & Truly Stable `h_bar` Control (`M1`):** Never bundle gap-ODE changes (`r_gap_rest`, `sigma_gap`) silently alongside `h_bar` policy changes; always report matched-gap (`RestingGap` AND `OldGap`) comparators across `Probe A`, Tight `M = 64`, `Probe E`, and `Probe D`, and replace `DampedSafeBgHbar` with a gap-robust familiarity controller that cures `43428` WITHOUT collapsing `Probe E` under `OldGap` (`0.7732`) and calibrate anti-bypass oracle gates (`Gate #49`) using explicit `K`-mutation + pullback-ablation checks rather than noisy-gap ceilings.
3. **Calibrated Cross-Company `tau_s` Fusion & Byzantine Anchor / Collusion Hardening (`M3`):** Temper `tau_s` exponentiation (e.g., adaptive shrinkage / entropy floor) so `EquivWeighted` preserves rival-error cancellation and strictly beats `EqualPooled` on real multi-company traces (`exp_next_15` + held-out corpora), and harden minimal grounding with median/trimmed anchor consensus (`m_anchor >= 4`) to tolerate Byzantine anchor corruption.
4. **Coupled Language Transport Raising Live Oscillator Share & Fixing WT-2 `<unk>` (`M4`):** Couple `MetriplecticGaugeWire` + `I_outer ⊕ Q_in` directly into streaming language evaluation (moving beyond `Probe D`'s `80 + 0` `wire = None` fast bank), pre-register matched-gap / matched-`h_bar` comparators, target a substantive lift above PTB's `3.64%–5.15%` live oscillator share, and eliminate the WT-2 `<unk>` probability-mass leakage (`p = 2.6703e-05`).
5. **Unimodal Drift Null Test in `d435_discovery.py` (`m2`) & Streaming Causal Operator Parsing (`m3`):** Add a unimodality / gap-ratio null guard (rejecting splits when `max_g_oob / median_g_oob` indicates a single unimodal coherent-drift cluster) so `n_ops = 0` all-filler coherent drift `>= 0.25 rad` produces `0` FPs, and replace `process_raw_relational_fact_stream`'s multi-token lookahead loop (`t+1` & `while op_flags[k_end]`) with strictly 1-token causal online streaming.

*Read-only diagnostics runtime: `595.51 s` across `n = 20` fresh disjoint seeds (`43511–43530`) / `20` PTB test chunks (`78,574` tokens), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`), generated at `2026-12-02T05:12:15Z`.*
