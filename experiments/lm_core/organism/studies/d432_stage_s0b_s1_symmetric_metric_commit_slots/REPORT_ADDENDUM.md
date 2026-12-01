# Superseding Forensic Addendum (`d432_stage_s0b_s1_symmetric_metric_commit_slots`)

> **Superseding Notice:** This read-only addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json) following the adversarial Round 1 audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md)). All locked pre-fresh inputs (`PREREG_LOCK.json`: **`27/27 ALL MATCH`**) and sealed fresh artifacts at commit `f45454f4d` remain **100% unmodified**. This addendum **explicitly supersedes** the uncalibrated `6/6 PRIMARY HOLM CONFIRMED` and unqualified `0 COMPUTED mechanisms` headlines in `REPORT.md` with the calibrated full-`n = 20` scoreboard below.

## 0. Calibrated Executive Scoreboard (Superseding `REPORT.md` Headlines)

- **Stage `S0B` Core (`S1-1` honest `strict_vs_anchors`, `S1-2` tight `M = 64` + `h_bar` fix, `S1-5` de-bundled live-oscillator WT-2 lift, `S1-6` detached `Probe E` & `45°` stress):** **EARNED (scope-calibrated)** — `18/20` non-tautological sanity gates pass, `0/18` arithmetic discrepancies, and **substantially `LEDGER`-cleaned** (NOT unqualified `0 COMPUTED`; discrete per-trial scalar EMA `_step_homeostatic_h_bar`, bank-full drive-law branch, and offline causal bath `eigh` `U_dom` are explicitly qualified).
- **Stage `S1` Organ 1 (`S1-3` / `D6-D8`, `Probe B` `I_outer (+) Q_in`):** **BLOCKED (`B1`) as a single-task `Fact`-only claim under oracle `commit_broadcast`** (oracle-gated single banks score `0.9969` / `1.0000` / `0.9875` vs `S1_Factored`'s `0.9969`; removing the oracle via causal rarity `w0 >= 2500` drops `S1_Factored` to `0.5625`; and on real WT-2 `Probe D`, removing `I_outer` (`80+0` vs `56+24`) yields NLL gain `+0.000229`, W/T/L `16/0/4`). **Architectural Separation Established for Stage `S1B/S2`:** On the matched **Dual-Task (`0.5 * Fact + 0.5 * Q_in`)** objective at `L = 128`, `S1_Factored` (`0.6813` = `0.9969` Fact + `0.3656` `Q_in`) beats EVERY oracle-gated single bank (`0.4984` / `0.5000` / `0.4938`, which blind `Q_in` to `0.0000`) **`20/0/0` (`p = 1.9073e-06`)**.
- **`S1-4` (`Probe C`):** **DOWNGRADED (M4): degenerate L = 1 2-transition directed bigram check against order-invariant multiset controls; L >= 2 remains 0.0000 for Stage S2**.

| Rung | Sealed `REPORT.md` Headline | Calibrated Superseding Verdict | Key Full-`n = 20` Quantitative Evidence |
|---|---|---|---|
| **`S1-1`** (`Probe A`) | CONFIRMED (`full38494_mouth` `+0.056868` vs `S0_CC`) | **EARNED on honest `strict_vs_anchors` (`M1` retracts `full38494_mouth` vs Oracle)** | `strict_vs_anchors` MRR: `S1_Sym` `0.300630` vs `S0_CC_70` `0.236599` (`+0.064030`, `19/0/1`), vs `Unw` `0.273352` (`+0.027277`, `19/0/1`). |
| **`S1-2`** (`Tight M=64`) | CONFIRMED (`S1_Sym` `0.9121` vs `S0_CC` `0.6447`; `D5` `+0.0287`) | **EARNED (`S0` collapse cured); `M2` `h_bar` fix lifts `S1_Sym` to `0.9779` & shrinks `D5` by `74.1%`** | `static_h_bar=0.80`: `0.9779` (`0.00` starved); pure-physics `FixedBgHbar`: `0.9758` (`0.00` starved); residual `D5` at `static_h_bar=0.80` = `+0.007422` (`p = 0.036194`). |
| **`S1-3`** (`Probe B`) | CONFIRMED (`+0.6375` Fact-only; `D6-D8`) | **BLOCKED (`B1`) on Fact-only; Dual-Task (`Fact + Q_in`) separation verified (`20/0/0`)** | Oracle-gated `S0B_M12`/`S1_UnfacM24` Fact Top-1 = `0.9969`/`1.0000` (`Q_in` = `0.0000`); `S1_Factored` Dual-Task = `0.6813`; causal rarity Fact Top-1 = `0.5625`. |
| **`S1-4`** (`Probe C`) | CONFIRMED (`L = 1` `+1.0000` vs Abelian) | **DOWNGRADED (`M4`) to degenerate `L = 1` 2-transition bigram check** | `L = 1` `1.0000` vs algebraically `0.0000` multiset controls; `L = 2, 3, 4, 8` main-clause joint = `0.0000`. |
| **`S1-5`** (`Probe D` WT-2) | CONFIRMED (`+0.002483` All NLL; `D10` `+0.001040`) | **EARNED (small genuine live-osc lift); `D10` `80.0%` budget-confounded & `I_outer` null/negative (`M3`)** | `S1_80_0_70_Sym` (no `I_outer`) `5.288800` vs `S1_56_24_70_Sym` `5.289028`; `S0_80_70_NoCC` recovers `98.9%`; `<unk>` NLL `1/0/19`; Top-1 `0/16/4`. |
| **`S1-6`** (`Probe E` & `45°`) | CONFIRMED (`+0.797396` detached; `D12` `+0.912153`) | **EARNED (bulletproof survivor; `m3` minor notes disclosed)** | Detached `Set A - Set B` = `-0.014063` (`7/5/8`); Core `45° - Oracle` = `-0.010069` (`[-0.024306, +0.010417]`). |

## D1. Lock Integrity, Purity, `0/18` Arithmetic, Non-Tautological Gates (`M5`, `m1-m4`) & Honest `LEDGER.md` Table

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`27/27 ALL MATCH`**, `0` mismatches, SHA-256 `9d7fe63bd63b96edd6bcb824fc338170b5c4dca9a22465b34779dbe53c0d32da`).
- **Expanded AST Purity (`audit_pure_physics_ast()`):** `clean = True` across **`14`** `.py` files (including `d432/reviews/run_neon_r2_diagnostics.py`): `0` forbidden import/symbol violations, `0` bare `assert`s, `0` explicit/disguised `argmax` hits in `d432_body.py`.
- **Live Subprocess `sys.modules` + `sys.setprofile` Purity:** `clean = True`, `strict_banned_sys_modules_hits = []`, `pickle_added_by_imports = []`, `banned_runtime_calls_traced = 0`.
- **Exact `0/18` Arithmetic Recomputation:** **`0/18`** discrepancies across all 6 primary Holm + 12 secondary directional BH-FDR contrasts recomputed from raw per-arm values in `results_d432.json` (independent Simpson quadrature `t_{0.975,19} = 2.093024054408340` vs sealed `2.093024054408263`, diff `7.683e-14`).
- **Non-Tautological Sanity Gates (`M5`):** AST audit of `d432_body.py` confirms `self.recall_retries` is initialized to `0` at line(s) `[242]`, restored verbatim during `from_bytes` deserialization at line(s) `[831]`, with `0` increments and `0` runtime mutations anywhere in `d432_body.py` (`is_dead_code_tautology = True`; genuine single-pass feedforward design in `query_recall` confirmed by inspection). Excluding this dead-code `0 == 0` tautology reduces non-tautological sanity gates from `19/21` to **`18/20` PASS**, with 2 benign threshold misses:
  1. `probe_a_live_c0_not_equal_direct_oracle_gt` (`seed 43221`): `|0.393564 - 0.394420| = 0.000856 <= 0.005`, while `body.K`-mutation drop = `0.281849 > 0.05` (proving genuine non-bypass; caused by `M1` apples-to-oranges scoring of attractor-snapped `Y_out` vs raw query `DirectOracle`).
  2. `probe_b_initial_encoding_zero_lit_exact_zero` (`m2`): **`2/11,520` (`0.0174%`)** initial spare-recruitment presentations across all 20 seeds (max per-seed rate `0.001736`): `seed=43218, lag=64, ti=12, arm=S0B_M12_NoGate, fact_idx=3 ('useful'), max_spare_h=0.0652, max_p=0.2429` (`0.0071` below `theta_lit=0.25`, queried=`True`); `seed=43220, lag=64, ti=4, arm=S1_Factored_OracleCB, fact_idx=3 ('elements'), max_spare_h=0.0588, max_p=0.2460` (`0.0040` below `theta_lit=0.25`, queried=`True`).
- **Minor Disclosures (`m1`, `m3`, `m4`):**
  - **`m1`:** `PREREG_LOCK.json` and `run_d432.py` describe `20` gates while defining **`21`** (`20` non-tautological after removing `M5`).
  - **`m3` (`Probe E`):** Detached `Set A` (`0.904167`) vs `Set B` (`0.918229`): Δ = `-0.014063 ± 0.047828`, W/T/L `7/5/8`, `p = 0.246948`; Core `45°` (`0.982986`) vs `ComputedArgmax_Oracle` (`0.993056`): Δ = `-0.010069 ± 0.009351`, W/T/L `1/4/15`, `p = 0.000427`.
  - **`m4`:** `Probe A` overrides `h_bar_max = 0.96` (default `0.92`); `Probe B` `S1_Factored_OracleCB` `query_recall` RNG sensitivity across `n = 20` seeds: `L = 64` sealed `0.993750` vs alt RNG `0.993750` (mean |Δ| = `0.000000`, max = `0.000000`), `L = 128` sealed `0.996875` vs alt RNG `0.993750` (mean |Δ| = `0.003125`, max = `0.062500`).

### Honest `LEDGER.md` Mechanism Table (`Stage S0B EARNED & substantially LEDGER-cleaned (NOT unqualified 0-COMPUTED); Stage S1 BLOCKED (B1) until fair dual-task / causal-salience evaluation`)

| Mechanism | Code Location | Honest `LEDGER` Verdict | Qualification & Forensic Evidence |
|---|---|---|---|
| Stuart-Landau + lit-only lateral inhibition ODE (`C0`, `_integrate_c0_ode`) | `d432_body.py:355-421` | **PHYSICS** | Genuine continuous exponential rate-step ODE; `0` explicit/disguised `argmax` or index routing. |
| Amplitude-weighted physical mouth superposition (`_physical_mouth_readout`) | `d432_body.py:423-435` | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` over unified `I_outer (+) Q_in`. |
| Local lit-only Hebbian trace update (`C1`, `T_key`, `T_val`) | `d432_body.py:546-559` | **PHYSICS** | Strictly local lit-only accumulation; exact `0.0` drift on unlit/gated registers. |
| Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`) | `d432_body.py:306-353` | **PHYSICS / BROADCAST** | Eliminates `d431` hard `self.w` reset (`GapClearance.lean`); max residual power `0.027784 < 0.05`. |
| Single-pass pure 1st-moment feedforward recall (`query_recall`) | `d432_body.py:568-648` | **PHYSICS / BROADCAST** (minor Python `1/N_act` mean) | Genuine single-pass ODE (`0` retry loops in code; removes `np.std` and 2-pass retry). Note: `zero_recall_retries_all_s1_bodies` gate is a dead-code `0 == 0` tautology (`M5`). |
| Shared causal symmetric pullback `W = G^{-1/2}` (`SymmetricMetricPullback`) | `d432_data.py:91-204, 284-319` | **OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR** | Train-only bath `eigh` (`U_dom`, zero test leakage, `||W^2 G - I||_F = 1.736e-14`); exact `O(r D)` linear map inside body replacing `d431` CC backtracking, but precomputed offline rather than online oscillator dynamics. |
| Per-trial clamped scalar homeostatic EMA (`_step_homeostatic_h_bar`) | `d432_body.py:289-304, 478-484` | **BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3 L93) | Replaces `d431` `O(M D^2)` Frobenius norm, but remains a discrete per-trial clamped Python scalar EMA (`LEDGER.md` §3 gray zone) AND contains the `M2` self-match hub-fragmentation bug. |
| Bank-full drive-law branch (`if np.any(spares_bank)` in `present_and_learn`) | `d432_body.py:502-521` | **BROADCAST / QUALIFIED COMPUTED CONTROL FLOW** | Python branch checks exact bank exhaustion and switches ODE drive law from linear `h` (`g=8.0`) to quadratic `h^2` (`g=14.0`). |
| Organ 1 `I_outer (+) Q_in` global scalar `commit_broadcast` gate | `d432_body.py:467-533`; `d432_probes.py:899-921` | **PHYSICS MASK / BLOCKED EXOGENOUS ORACLE (`B1`)** | Anatomical bank mask is physically clean (`0.0` drift), but `Probe B` supplied an external oracle target/distractor classifier exclusively active in `S1_Factored`; causal rarity (`w0 >= 2500`) fails on `Probe B` and hurts on `Probe D`. |

## D2. `[BLOCKING B1]` Full `n = 20` `Probe B` Oracle-Gated Comparators, Dual-Task (`Fact + Q_in`) Scoreboard & Causal/Noisy `commit_broadcast`

- **Bit-Exact Sealed Verification:** Re-evaluated `S1_Factored_OracleCB`, `S0B_M12_NoGate`, and `S1_UnfacM24_NoGate` match `results_d432.json` Fact Top-1 with max |diff| = **`0.0e+00`** across all `20` seeds × `3` lags (`320` episodes/lag). Under `Probe D`'s causal rarity rule (`w0 >= 2500`), **`53.49%`** of target facts and **`18.44%`** of WT-2 distractors trigger `commit_broadcast = 1.0`.

### D2.1 Full `n = 20` Arm Table Across `L = 16, 64, 128` (`320` Episodes/Lag)

| Lag `L` | Arm | Fact Top-1 ± SD | `Q_in` 48-Way Top-1 ± SD (`Cos`) | Dual-Task Joint (`0.5*Fact + 0.5*Q_in`) ± SD | `OutWr` | `MaxDrift` |
|---|---|---:|---:|---:|---:|---:|
| `L = 16` | `S1_Factored_OracleCB` | `0.9969 ± 0.0140` | `0.8406 ± 0.1023` (`0.8432`) | `0.9187 ± 0.0521` | `4.00` | `0.0000` |
| `L = 16` | `S0B_M12_OracleWriteGate` | `1.0000 ± 0.0000` | `0.0000 ± 0.0000` (`0.1850`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 16` | `S1_UnfacM24_OracleWriteGate` | `1.0000 ± 0.0000` | `0.0000 ± 0.0000` (`0.1938`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 16` | `Hebbian_OracleWriteGate` | `0.9969 ± 0.0140` | `0.0000 ± 0.0000` (`0.2567`) | `0.4984 ± 0.0070` | `4.00` | `0.0000` |
| `L = 16` | `S1_UnfacM24_NoGate` | `0.9969 ± 0.0140` | `1.0000 ± 0.0000` (`0.9861`) | `0.9984 ± 0.0070` | `0.00` | `0.0000` |
| `L = 16` | `S0B_M12_NoGate` | `0.8562 ± 0.0839` | `0.8812 ± 0.0991` (`0.8610`) | `0.8688 ± 0.0482` | `0.00` | `0.0000` |
| `L = 16` | `S1_Factored_CausalRarity` | `0.9812 ± 0.0294` | `0.9031 ± 0.0823` (`0.9008`) | `0.9422 ± 0.0409` | `4.69` | `0.7078` |
| `L = 16` | `S1_Factored_NoisyCB_FP10` | `0.9938 ± 0.0192` | `0.8500 ± 0.0685` (`0.8661`) | `0.9219 ± 0.0329` | `5.49` | `0.6567` |
| `L = 16` | `S1_Factored_NoisyCB_FP25` | `0.9969 ± 0.0140` | `0.9219 ± 0.0728` (`0.9285`) | `0.9594 ± 0.0394` | `7.46` | `0.7022` |
| `L = 64` | `S1_Factored_OracleCB` | `0.9938 ± 0.0192` | `0.4531 ± 0.1163` (`0.6421`) | `0.7234 ± 0.0594` | `4.00` | `0.0000` |
| `L = 64` | `S0B_M12_OracleWriteGate` | `0.9938 ± 0.0192` | `0.0031 ± 0.0140` (`0.1798`) | `0.4984 ± 0.0123` | `0.00` | `0.0000` |
| `L = 64` | `S1_UnfacM24_OracleWriteGate` | `0.9969 ± 0.0140` | `0.0031 ± 0.0140` (`0.1732`) | `0.5000 ± 0.0101` | `0.00` | `0.0000` |
| `L = 64` | `Hebbian_OracleWriteGate` | `1.0000 ± 0.0000` | `0.0031 ± 0.0140` (`0.2348`) | `0.5016 ± 0.0070` | `4.00` | `0.0000` |
| `L = 64` | `S1_UnfacM24_NoGate` | `0.7250 ± 0.0916` | `0.6750 ± 0.1065` (`0.7550`) | `0.7000 ± 0.0603` | `0.00` | `0.0000` |
| `L = 64` | `S0B_M12_NoGate` | `0.4469 ± 0.1238` | `0.4437 ± 0.1328` (`0.6410`) | `0.4453 ± 0.0771` | `0.00` | `0.0000` |
| `L = 64` | `S1_Factored_CausalRarity` | `0.7344 ± 0.1090` | `0.5250 ± 0.1240` (`0.6970`) | `0.6297 ± 0.0740` | `12.39` | `0.7398` |
| `L = 64` | `S1_Factored_NoisyCB_FP10` | `0.9844 ± 0.0278` | `0.5219 ± 0.1019` (`0.6531`) | `0.7531 ± 0.0506` | `9.65` | `0.8369` |
| `L = 64` | `S1_Factored_NoisyCB_FP25` | `0.8906 ± 0.0604` | `0.5750 ± 0.1227` (`0.6879`) | `0.7328 ± 0.0684` | `17.35` | `0.6932` |
| `L = 128` | `S1_Factored_OracleCB` | `0.9969 ± 0.0140` | `0.3656 ± 0.1255` (`0.6082`) | `0.6813 ± 0.0622` | `4.00` | `0.0000` |
| `L = 128` | `S0B_M12_OracleWriteGate` | `0.9969 ± 0.0140` | `0.0000 ± 0.0000` (`0.1599`) | `0.4984 ± 0.0070` | `0.00` | `0.0000` |
| `L = 128` | `S1_UnfacM24_OracleWriteGate` | `1.0000 ± 0.0000` | `0.0000 ± 0.0000` (`0.1644`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 128` | `Hebbian_OracleWriteGate` | `0.9875 ± 0.0256` | `0.0000 ± 0.0000` (`0.2339`) | `0.4938 ± 0.0128` | `4.00` | `0.0000` |
| `L = 128` | `S1_UnfacM24_NoGate` | `0.5344 ± 0.1138` | `0.5281 ± 0.1225` (`0.6678`) | `0.5312 ± 0.0759` | `0.00` | `0.0000` |
| `L = 128` | `S0B_M12_NoGate` | `0.3594 ± 0.1145` | `0.3500 ± 0.1223` (`0.6051`) | `0.3547 ± 0.0979` | `0.00` | `0.0000` |
| `L = 128` | `S1_Factored_CausalRarity` | `0.5625 ± 0.1390` | `0.5125 ± 0.1498` (`0.6729`) | `0.5375 ± 0.1012` | `22.52` | `0.7755` |
| `L = 128` | `S1_Factored_NoisyCB_FP10` | `0.9469 ± 0.0618` | `0.4219 ± 0.1280` (`0.6128`) | `0.6844 ± 0.0709` | `14.74` | `0.7352` |
| `L = 128` | `S1_Factored_NoisyCB_FP25` | `0.6719 ± 0.1280` | `0.4688 ± 0.1383` (`0.6149`) | `0.5703 ± 0.1033` | `31.39` | `0.7356` |

### D2.2 Full `n = 20` Paired Wilcoxon Contrasts (`L = 128` Primary & `L = 64` Supporting)

| Lag | Contrast Family | Contrast (`A - B`) | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---|---|---:|---|---:|---:|
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate` | `-0.003125 ± 0.013975` | `[-0.009666, +0.003416]` | `0/19/1` | `1.000000` |
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate` | `+0.009375 ± 0.030585` | `[-0.004939, +0.023689]` | `4/15/1` | `0.375000` |
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_CausalRarity_vs_S1_Factored_OracleCB` | `-0.434375 ± 0.136743` | `[-0.498373, -0.370377]` | `0/0/20` | `1.9073e-06` |
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate` | `+0.028125 ± 0.111941` | `[-0.024265, +0.080515]` | `8/5/7` | `0.373657` |
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_NoisyCB_FP10_vs_S1_Factored_OracleCB` | `-0.050000 ± 0.059466` | `[-0.077831, -0.022169]` | `0/10/10` | `0.001953` |
| `L = 128` | Fact-Only (`B1` Retraction) | `S1_Factored_NoisyCB_FP25_vs_S1_Factored_OracleCB` | `-0.325000 ± 0.127604` | `[-0.384721, -0.265279]` | `0/0/20` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate` | `+0.182812 ± 0.062726` | `[+0.153456, +0.212169]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate` | `+0.181250 ± 0.062170` | `[+0.152153, +0.210347]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate` | `+0.187500 ± 0.064124` | `[+0.157489, +0.217511]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_NoGate` | `+0.150000 ± 0.065394` | `[+0.119395, +0.180605]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S0B_M12_NoGate` | `+0.326562 ± 0.090386` | `[+0.284260, +0.368865]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_NoisyCB_FP10_vs_S1_UnfacM24_OracleWriteGate` | `+0.184375 ± 0.070899` | `[+0.151193, +0.217557]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate` | `+0.006250 ± 0.080857` | `[-0.031592, +0.044092]` | `6/6/8` | `0.944214` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `QinTop1_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate` | `+0.365625 ± 0.125451` | `[+0.306912, +0.424338]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `QinTop1_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate` | `+0.365625 ± 0.125451` | `[+0.306912, +0.424338]` | `20/0/0` | `1.9073e-06` |
| `L = 128` | Dual-Task / `Q_in` (`S1B/S2`) | `QinTop1_S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate` | `+0.365625 ± 0.125451` | `[+0.306912, +0.424338]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate` | `+0.000000 ± 0.028677` | `[-0.013421, +0.013421]` | `2/16/2` | `1.000000` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate` | `-0.003125 ± 0.013975` | `[-0.009666, +0.003416]` | `0/19/1` | `1.000000` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate` | `-0.006250 ± 0.019237` | `[-0.015253, +0.002753]` | `0/18/2` | `0.500000` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_CausalRarity_vs_S1_Factored_OracleCB` | `-0.259375 ± 0.105901` | `[-0.308938, -0.209812]` | `0/0/20` | `1.9073e-06` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate` | `+0.009375 ± 0.105901` | `[-0.040188, +0.058938]` | `7/6/7` | `0.716431` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_NoisyCB_FP10_vs_S1_Factored_OracleCB` | `-0.009375 ± 0.022897` | `[-0.020091, +0.001341]` | `0/17/3` | `0.250000` |
| `L = 64` | Fact-Only (`B1` Retraction) | `S1_Factored_NoisyCB_FP25_vs_S1_Factored_OracleCB` | `-0.103125 ± 0.058331` | `[-0.130425, -0.075825]` | `0/2/18` | `7.6294e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate` | `+0.225000 ± 0.062991` | `[+0.195519, +0.254481]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate` | `+0.223438 ± 0.063540` | `[+0.193700, +0.253175]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate` | `+0.221875 ± 0.062418` | `[+0.192663, +0.251087]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S1_UnfacM24_NoGate` | `+0.023438 ± 0.095582` | `[-0.021296, +0.068171]` | `10/4/6` | `0.287598` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_OracleCB_vs_S0B_M12_NoGate` | `+0.278125 ± 0.097723` | `[+0.232389, +0.323861]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_NoisyCB_FP10_vs_S1_UnfacM24_OracleWriteGate` | `+0.253125 ± 0.052585` | `[+0.228514, +0.277736]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `DualJoint_S1_Factored_CausalRarity_vs_S1_UnfacM24_NoGate` | `-0.070312 ± 0.084752` | `[-0.109978, -0.030647]` | `3/1/16` | `0.001789` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `QinTop1_S1_Factored_OracleCB_vs_S0B_M12_OracleWriteGate` | `+0.450000 ± 0.120988` | `[+0.393376, +0.506624]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `QinTop1_S1_Factored_OracleCB_vs_S1_UnfacM24_OracleWriteGate` | `+0.450000 ± 0.120988` | `[+0.393376, +0.506624]` | `20/0/0` | `1.9073e-06` |
| `L = 64` | Dual-Task / `Q_in` (`S1B/S2`) | `QinTop1_S1_Factored_OracleCB_vs_Hebbian_OracleWriteGate` | `+0.450000 ± 0.120988` | `[+0.393376, +0.506624]` | `20/0/0` | `1.9073e-06` |

**Exact `B1` Verdict:** (1) **Single-task Fact-only (`S1-3/D6/D7/D8`) is RETRACTED as proof of `I_outer (+) Q_in` under oracle `commit_broadcast`:** giving `S0B_M12`, `S1_UnfacM24`, or `Hebbian` the exact same oracle write gate yields Lag-128 Fact Top-1 = `0.9969` / `1.0000` / `0.9875` vs `S1_Factored`'s `0.9969` (Δ vs `S1_UnfacM24_OracleWriteGate` = `-0.003125`, W/T/L `0/19/1`), while removing the oracle via causal rarity (`w0 >= 2500`) drops `S1_Factored` by `-0.434375` to `0.5625` (`+0.028125` over `S1_UnfacM24_NoGate`, `p = 0.373657`). (2) **Genuine Dual-Task (`Fact + Q_in`) Architectural Separation:** Oracle-gated single banks completely blind `Q_in` (`0.0000` / `0.0000` / `0.0000`), whereas `S1_Factored` preserves BOTH `0.9969` Fact Top-1 AND `0.3656` live `Q_in` 48-way Top-1, beating EVERY oracle-gated comparator **`20/0/0` (`p = 1.9073e-06`)** on Dual-Task Joint Mean (and surviving up to `FP = 10%`: Dual-Task `0.6844` vs `0.5000`, `20/0/0`).

## D3. `[MAJOR M1]` Full `n = 20` `Probe A` Attractor-Snapping Autopsy & Honest `strict_vs_anchors` Scoreboard

- **20/20-Seed Attractor-Snapping Receipt (`3,328` queries; sealed alignment max |diff| = `0.0e+00`):** For EVERY oscillator arm, `hitAnchorBeat == 0` across **`20/20` seeds (`0 / 3,328` queries)** and `full38494_mouth.top1 == oov64.top1` across **`20/20` seeds** (max |diff| = `0.000000`), whereas raw-query `DirectOracle` has `54` anchor-beaten OOV hits. This apples-to-oranges scoring allows `S0_NoCC_90` to exceed `DirectOracle` on `full38494_mouth` MRR on seed(s) `[43225]` and causes `S1_SymMetric_LiveC0` to approach `DirectOracle` within `0.000856` on `seed 43221`. On honest `strict_vs_anchors` MRR, `DirectOracle` (`0.339607`) cleanly exceeds `S1_SymMetric_LiveC0` (`0.300630`) on **`20/0/0` seeds** (`S1_Sym > Oracle` on `0/20` seeds; `S0_NoCC_90` edges single-sample `DirectOracle` on `2` seeds `[43214, 43229]` via multi-OOV register centroid denoising). We therefore retract apples-to-oranges `full38494_mouth` vs `DirectOracle` comparisons and promote `strict_vs_anchors` as the canonical 38,494-way metric.

| `Probe A` Arm (`n = 20`, `3,328` Queries) | `strict_vs_anchors` Top-1 / MRR | `full38494_mouth` Top-1 / MRR | `oov64` Top-1 / MRR | `hitAnchorBeat` (`0`-Seeds) | `fullT1 == oov64T1` Seeds |
|---|---:|---:|---:|---:|---:|
| `S1_SymMetric_LiveC0` | `0.296890 / 0.300630` | `0.309821 / 0.396408` | `0.309821 / 0.399139` | `0` (`20/20`) | `20/20` |
| `S0_AsymCC_LiveC0` | `0.232804 / 0.236599` | `0.246997 / 0.339540` | `0.246997 / 0.343091` | `0` (`20/20`) | `20/20` |
| `S0_AsymCC_90` | `0.241072 / 0.244055` | `0.254572 / 0.346202` | `0.254572 / 0.349717` | `0` (`20/20`) | `20/20` |
| `Unwhitened_LiveC0` | `0.270069 / 0.273352` | `0.279899 / 0.372589` | `0.279899 / 0.374664` | `0` (`20/20`) | `20/20` |
| `S0_NoCC_90` | `0.304525 / 0.308038` | `0.319293 / 0.403072` | `0.319293 / 0.405943` | `0` (`20/20`) | `20/20` |
| `DirectOracle` | `0.335522 / 0.339607` | `0.335522 / 0.438717` | `0.350682 / 0.461307` | `54` (`3/20`) | `3/20` |

| Honest `strict_vs_anchors` Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `strict_mrr_S1_Sym_vs_S0_AsymCC_70` | `+0.064030 ± 0.029103` | `[+0.050409, +0.077651]` | `19/0/1` | `3.8147e-06` |
| `strict_top1_S1_Sym_vs_S0_AsymCC_70` | `+0.064085 ± 0.027790` | `[+0.051080, +0.077091]` | `19/0/1` | `3.8147e-06` |
| `strict_mrr_S1_Sym_vs_S0_AsymCC_90` | `+0.056574 ± 0.026466` | `[+0.044188, +0.068960]` | `20/0/0` | `1.9073e-06` |
| `strict_top1_S1_Sym_vs_S0_AsymCC_90` | `+0.055818 ± 0.025839` | `[+0.043725, +0.067911]` | `19/1/0` | `3.8147e-06` |
| `strict_mrr_S1_Sym_vs_Unwhitened` | `+0.027277 ± 0.020585` | `[+0.017643, +0.036911]` | `19/0/1` | `4.7684e-05` |
| `strict_top1_S1_Sym_vs_Unwhitened` | `+0.026820 ± 0.021200` | `[+0.016898, +0.036742]` | `18/1/1` | `7.2479e-05` |
| `strict_mrr_S1_Sym_vs_S0_NoCC_90` | `-0.007409 ± 0.021670` | `[-0.017551, +0.002733]` | `8/0/12` | `0.164957` |
| `strict_top1_S1_Sym_vs_S0_NoCC_90` | `-0.007636 ± 0.020701` | `[-0.017324, +0.002053]` | `8/0/12` | `0.123093` |
| `strict_mrr_DirectOracle_vs_S1_Sym` | `+0.038977 ± 0.020670` | `[+0.029303, +0.048651]` | `20/0/0` | `1.9073e-06` |
| `strict_top1_DirectOracle_vs_S1_Sym` | `+0.038632 ± 0.020769` | `[+0.028912, +0.048353]` | `20/0/0` | `1.9073e-06` |

## D4. `[MAJOR M2]` Full `n = 20` Tight `M = 64` `_step_homeostatic_h_bar` Self-Fragmentation Fix

- **Root Cause & Full-`n = 20` Cure (sealed alignment max |diff| = `0.0e+00`):** In sealed `d432`, `mean(max(0, h[in_use_bank])^4)` includes the self-matching hub register, spiking `h_bar_state` (mean max `0.8719` on `S1_Sym`, `0.8943` on `S1_Unw`), causing `21.15` hub recruits (ideal `16`) and `4.05` starved rares (`0.912109` All Top-1). Fixing `h_bar` via `static_h_bar = 0.80` lifts `S1_Sym` to **`0.977930`** (`+0.065820`, `19/1/0`, `0.00` starved rares), and the pure-physics zero-`argmax` non-lit background update (`NonSelfMatchHbarBody`: `bg_mask = in_use_bank & (~lit_phase1)`) lifts `S1_Sym` to **`0.975781`** (`+0.063672`, `0.00` starved rares). Crucially, fixing `h_bar` shrinks `D5` (`Sym` vs `Unw`) by **`74.1%`** under `static_h_bar = 0.80` (`+0.028711` -> `+0.007422`, `p = 0.036194`) and by **`73.5%`** under `FixedBgHbar` (`+0.007617`, `p = 0.123199`).

| Tight `M = 64` Arm (`n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Starved Rares | Max / Final `h_bar` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `S1_Sym_SealedDynHbar` | `0.912109 ± 0.068243` | `0.961719` | `0.894531` | `21.15` | `42.80` | `4.05` | `0.8719 / 0.8173` |
| `S1_Unw_SealedDynHbar` | `0.883398 ± 0.073662` | `0.958594` | `0.860938` | `22.95` | `41.05` | `5.90` | `0.8943 / 0.8340` |
| `S0_AsymCC_Sealed` | `0.644727 ± 0.087882` | `0.957812` | `0.538802` | `43.65` | `20.35` | `27.30` | `—` |
| `S0_NoCC_PRbarOff` | `0.969141 ± 0.019006` | `0.935156` | `0.978125` | `15.50` | `47.25` | `0.00` | `—` |
| `S1_Sym_StaticHbar080` | `0.977930 ± 0.015117` | `0.956250` | `0.983854` | `15.60` | `47.35` | `0.00` | `0.8000 / 0.8000` |
| `S1_Unw_StaticHbar080` | `0.970508 ± 0.023658` | `0.941406` | `0.981510` | `15.40` | `47.20` | `0.00` | `0.8000 / 0.8000` |
| `S1_Sym_FixedBgHbar` | `0.975781 ± 0.018304` | `0.955469` | `0.983073` | `15.70` | `47.25` | `0.00` | `0.8220 / 0.7935` |
| `S1_Unw_FixedBgHbar` | `0.968164 ± 0.027600` | `0.948438` | `0.975261` | `16.20` | `46.95` | `0.50` | `0.8533 / 0.8054` |

| Tight `M = 64` Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `S1_Sym_Static080_vs_S1_Sym_SealedDyn_AllTop1` | `+0.065820 ± 0.063130` | `[+0.036275, +0.095366]` | `19/1/0` | `3.8147e-06` |
| `S1_Sym_Static080_vs_S1_Sym_SealedDyn_RareTop1` | `+0.089323 ± 0.085034` | `[+0.049526, +0.129120]` | `20/0/0` | `1.9073e-06` |
| `S1_Sym_FixedBgHbar_vs_S1_Sym_SealedDyn_AllTop1` | `+0.063672 ± 0.061190` | `[+0.035034, +0.092310]` | `19/1/0` | `3.8147e-06` |
| `S1_Sym_FixedBgHbar_vs_S1_Sym_SealedDyn_RareTop1` | `+0.088542 ± 0.083778` | `[+0.049333, +0.127751]` | `20/0/0` | `1.9073e-06` |
| `S1_Unw_Static080_vs_S1_Unw_SealedDyn_AllTop1` | `+0.087109 ± 0.072329` | `[+0.053258, +0.120960]` | `18/1/1` | `1.1444e-05` |
| `D5_SealedDyn_Sym_vs_Unw_AllTop1` | `+0.028711 ± 0.043466` | `[+0.008368, +0.049054]` | `14/1/5` | `0.009670` |
| `D5_Static080_Sym_vs_Unw_AllTop1` | `+0.007422 ± 0.014277` | `[+0.000740, +0.014104]` | `13/2/5` | `0.036194` |
| `D5_FixedBgHbar_Sym_vs_Unw_AllTop1` | `+0.007617 ± 0.020018` | `[-0.001751, +0.016986]` | `10/3/7` | `0.123199` |
| `S1_Sym_Static080_vs_S0_AsymCC_AllTop1` | `+0.333203 ± 0.092396` | `[+0.289960, +0.376446]` | `20/0/0` | `1.9073e-06` |
| `S1_Sym_Static080_vs_S0_NoCC_PRbarOff_AllTop1` | `+0.008789 ± 0.015149` | `[+0.001699, +0.015879]` | `12/3/5` | `0.023819` |
| `S1_Sym_FixedBgHbar_vs_S1_Sym_Static080_AllTop1` | `-0.002148 ± 0.006270` | `[-0.005083, +0.000786]` | `0/16/4` | `0.125000` |

## D5. `[MAJOR M3]` Full `20` Disjoint WT-2 Chunks (`231,404` Tokens): Budget-Matched `S0_80_70`, No-`I_outer` `80+0`, Frozen-Mix Shares & All-Strata Disclosures

- **Alignment & Sequential-Look Disclosure:** Recomputed `NoOsc` matches sealed `results_d432.json` across all `20` chunks × `6` strata (max |diff| = **`0.0e+00`**). WT-2 `test` is on its **`6th` sequential look**. Matching `S0`'s budget (`M = 64, steps = 45` -> `M = 80, steps = 70`) accounts for **`80.0%`** (TW) / **`80.9%`** (chunk-mean) of `D10`; `S0_80_70_NoCC` recovers **`98.9%`** of `S1`'s TW NLL lift over `NoOsc`; and removing `I_outer` (`S1_80_0_70_Sym` vs sealed `S1_56_24_70_Sym`) yields Δ NLL = **`+0.000229`** (W/T/L `16/0/4`, `p = 0.000483`), confirming Organ 1 commit slots add null/negative lift on real WT-2 text!

### D5.1 Full `20`-Chunk Parameter-Matched & De-Bundled Oscillator Ablation (`231,404` Tokens)

| `Probe D` Arm (`20` WT-2 Chunks) | All TW NLL | TW PPL | TW Gain vs `NoOsc` | TW Top-1 / Top-5 / MRR | Osc Lit `%` All Tokens (`%` Queried) |
|---|---:|---:|---:|---:|---:|
| `NoOsc` | `5.291487` | `198.639` | `+0.000000` | `0.191622 / 0.383153 / 0.283338` | `0.00%` (`0.00%`) |
| `S0_64_45_AsymCC` | `5.290075` | `198.358` | `+0.001412` | `0.191604 / 0.383161 / 0.283343` | `5.27%` (`11.18%`) |
| `S0_80_70_AsymCC` | `5.289237` | `198.192` | `+0.002250` | `0.191604 / 0.383187 / 0.283354` | `9.87%` (`20.92%`) |
| `S0_80_70_NoCC` | `5.289056` | `198.156` | `+0.002431` | `0.191604 / 0.383191 / 0.283359` | `11.37%` (`24.12%`) |
| `S1_80_0_70_Sym` | `5.288800` | `198.106` | `+0.002687` | `0.191600 / 0.383196 / 0.283354` | `12.81%` (`27.17%`) |
| `S1_56_24_70_Unw` | `5.289023` | `198.150` | `+0.002464` | `0.191617 / 0.383178 / 0.283369` | `12.14%` (`25.74%`) |
| `S1_56_24_70_Sym` | `5.289028` | `198.151` | `+0.002459` | `0.191604 / 0.383187 / 0.283359` | `12.29%` (`26.05%`) |

| `Probe D` `20`-Chunk Paired NLL Contrast (Positive = First Better) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `S1_56_24_70_Sym_vs_NoOsc_AllNLL` | `+0.002483 ± 0.001037` | `[+0.001997, +0.002968]` | `20/0/0` | `1.9073e-06` |
| `S1_80_0_70_Sym_vs_NoOsc_AllNLL` | `+0.002711 ± 0.001052` | `[+0.002219, +0.003203]` | `20/0/0` | `1.9073e-06` |
| `S0_80_70_NoCC_vs_NoOsc_AllNLL` | `+0.002448 ± 0.000926` | `[+0.002015, +0.002881]` | `20/0/0` | `1.9073e-06` |
| `D10_Sealed_S1_56_24_70_vs_S0_64_45_AllNLL` | `+0.001040 ± 0.000757` | `[+0.000686, +0.001394]` | `19/0/1` | `9.5367e-06` |
| `D10_BudgetMatched_S1_56_24_70_vs_S0_80_70_AsymCC_AllNLL` | `+0.000199 ± 0.000332` | `[+0.000043, +0.000355]` | `14/0/6` | `0.019770` |
| `BudgetMatched_S1_56_24_70_vs_S0_80_70_NoCC_AllNLL` | `+0.000035 ± 0.000275` | `[-0.000094, +0.000163]` | `11/0/9` | `0.515331` |
| `NoOuter_S1_80_0_70_vs_Sealed_S1_56_24_70_AllNLL` | `+0.000229 ± 0.000253` | `[+0.000110, +0.000347]` | `16/0/4` | `0.000483` |
| `Whitening_S1_56_24_70_Sym_vs_Unw_AllNLL` | `+0.000006 ± 0.000240` | `[-0.000107, +0.000118]` | `10/0/10` | `0.935089` |

### D5.2 De-Bundled `2-Scale` & `Uni+BiCache` Frozen `zero_nn` Share (`20` Chunks, `231,404` Tokens)

| Cache Family | Symbolic Base TW NLL (PPL) | `+ NoOsc Frozen zero_nn` TW NLL (PPL) | `+ Live S1 Osc` TW NLL (PPL) | Frozen `zero_nn` Share `%` | Live `S1` Osc Share `%` | Live `S1` vs `NoOsc` W/T/L (`p`) |
|---|---:|---:|---:|---:|---:|---|
| `2scale_unicache` | `5.284608 (197.28)` | `5.265819 (193.60)` | `5.263617 (193.18)` | **`89.5%`** (`+0.018789`) | `10.5%` (`+0.002202`) | `20/0/0` (`1.9073e-06`) |
| `uni_plus_bicache` | `5.073554 (159.74)` | `5.045454 (155.31)` | `5.043840 (155.06)` | **`94.6%`** (`+0.028100`) | `5.4%` (`+0.001614`) | `20/0/0` (`1.9073e-06`) |

### D5.3 Complete All-Strata Disclosure (`S1_56_24_70_Sym` vs `NoOsc`, All `6` Strata × `4` Metrics)

- **Oscillator Firing Rate:** `S1_56_24_70_Sym` queries `109127/231404` tokens (`47.16%`) and fires on **`28430` tokens (`12.29%` of all tokens**, `26.05%` of queried; `7040` outer-slot hits + `21392` fast-bank hits). Transparent regressions: **`unk_target` NLL regresses `1/0/19` (`p = 3.8147e-06`)** and **`all` Top-1 regresses `0/16/4` (`p = 0.125000`)**.

| Stratum (`n` Tokens) | `NoOsc` TW NLL (PPL) | `S1` TW NLL (PPL) | NLL Gain W/T/L (`p`) | Top-1 (`NoOsc -> S1`) W/T/L (`p`) | Top-5 (`NoOsc -> S1`) W/T/L (`p`) | MRR (`NoOsc -> S1`) W/T/L (`p`) |
|---|---:|---:|---|---|---|---|
| `all` (`231404`) | `5.291487 (198.64)` | `5.289028 (198.15)` | `+0.002483` `20/0/0` (`1.9073e-06`) | `0.191622 -> 0.191604` `0/16/4` (`0.125000`) | `0.383153 -> 0.383187` `9/7/4` (`0.032715`) | `0.283338 -> 0.283359` `15/0/5` (`0.005341`) |
| `in_vocab` (`220664`) | `5.375850 (216.12)` | `5.373259 (215.56)` | `+0.002608` `20/0/0` (`1.9073e-06`) | `0.192116 -> 0.192098` `0/16/4` (`0.125000`) | `0.367704 -> 0.367745` `10/6/4` (`0.031006`) | `0.277939 -> 0.277961` `16/1/3` (`0.009125`) |
| `repeat_c_gt_0` (`180156`) | `4.359879 (78.25)` | `4.357630 (78.07)` | `+0.002259` `20/0/0` (`1.9073e-06`) | `0.234708 -> 0.234685` `0/16/4` (`0.125000`) | `0.468061 -> 0.468100` `8/8/4` (`0.052246`) | `0.345064 -> 0.345086` `14/0/6` (`0.014818`) |
| `novel_c_eq_0` (`51248`) | `8.566440 (5252.40)` | `8.563242 (5235.63)` | `+0.003209` `20/0/0` (`1.9073e-06`) | `0.040158 -> 0.040158` `0/20/0` (`1.000000`) | `0.084667 -> 0.084686` `1/19/0` (`1.000000`) | `0.066345 -> 0.066364` `18/0/2` (`0.004036`) |
| `novel_in_vocab_content` (`46514`) | `8.954379 (7741.72)` | `8.950929 (7715.06)` | `+0.003495` `20/0/0` (`1.9073e-06`) | `0.028508 -> 0.028508` `0/20/0` (`1.000000`) | `0.060928 -> 0.060949` `1/19/0` (`1.000000`) | `0.048458 -> 0.048480` `19/0/1` (`0.000460`) |
| `unk_target` (`10740`) | `3.558164 (35.10)` | `3.558417 (35.11)` | `-0.000295` `1/0/19` (`3.8147e-06`) | `0.181471 -> 0.181471` `0/20/0` (`1.000000`) | `0.700559 -> 0.700466` `0/19/1` (`1.000000`) | `0.394257 -> 0.394270` `5/4/11` (`0.553314`) |

## D6. `[MAJOR M4]` `Probe C` Full `n = 20` `L = 1` vs `L = 2, 3, 4, 8` Honest Calibration

- **Formal Downgrade:** `DOWNGRADED (M4): degenerate L = 1 2-transition directed bigram check against order-invariant multiset controls; L >= 2 remains 0.0000 for Stage S2` (`abelian_max_commutator_max = 5.408e-16`). At `L = 1`, `seq_1 = [A, verb, B]` stores just 2 transitions `(verb -> A)` and `(B -> verb)` in a `48`-register bank against order-invariant multiset controls whose joint accuracy on `AB` vs `BA` is algebraically forced to `0.0000`. At all compositional depths `L >= 2`, main-clause joint AND single-role accuracy are `0.0000` (strictly below `S1_SymmetricBag` and `Commuting_Abelian` on single-role accuracy because querying `verb_0` deterministically retrieves the adjacent embedded object `ents[2L-1]`), and the `L = 8` embedded `lv = 1` collapse (`0.0016`) is a `verb_ids[lv % 4]` vocabulary wrap-around collision (`lv = 1` overwritten by `lv = 5`).

| Depth `L` | Pairs | `S1_DirectedBody` Main Joint / Role (`Emb lv=1`) | `S1_SymmetricBag` Joint / Role | `Commuting_Abelian` Joint / Role | `Directed - Abelian` Joint Δ ± SD | W / T / L | Exact Wilcoxon `p` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `L = 1` | `640` | `1.0000 / 1.0000` (`—`) | `0.0000 / 0.5000` | `0.0000 / 0.5000` | `+1.000000 ± 0.000000` | `20/0/0` | `1.9073e-06` |
| `L = 2` | `640` | `0.0000 / 0.0000` (`0.9984`) | `0.0016 / 0.2680` | `0.0000 / 0.2680` | `+0.000000 ± 0.000000` | `0/20/0` | `1.000000` |
| `L = 3` | `640` | `0.0000 / 0.0000` (`1.0000`) | `0.0000 / 0.1555` | `0.0000 / 0.1531` | `+0.000000 ± 0.000000` | `0/20/0` | `1.000000` |
| `L = 4` | `640` | `0.0000 / 0.0000` (`1.0000`) | `0.0000 / 0.1266` | `0.0000 / 0.1172` | `+0.000000 ± 0.000000` | `0/20/0` | `1.000000` |
| `L = 8` | `640` | `0.0000 / 0.0000` (`0.0016`) | `0.0000 / 0.0602` | `0.0000 / 0.0586` | `+0.000000 ± 0.000000` | `0/20/0` | `1.000000` |

## D7. Diagnostic Provenance & Immutability Receipts

- **Generated (UTC):** `2026-12-01T15:35:56Z` | **Total Wall Time:** `1381.271 s` (`4` workers, `OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).
- **Artifacts:** [neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md), [run_neon_r2_diagnostics.py](reviews/run_neon_r2_diagnostics.py), [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [REPORT_ADDENDUM.md](REPORT_ADDENDUM.md).
- **Immutability Confirmed:** `PREREG_LOCK.json` = **`27/27 ALL MATCH`**, `audit_pure_physics_ast()` = **`True`** (`14` files), live `sys.modules` + `sys.setprofile` = **`True`**.
