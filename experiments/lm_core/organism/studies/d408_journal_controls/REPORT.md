# Wave 5 Track 5E (`d408_journal_controls`): Four Distinct Pre-Registered *Physical Review Research* Journal Controls (`J1–J4`)

> **Provenance & Scope:** Classical Lie-group transport systems on matched `4 × ℝ^4` state width (`D_T2 = 16`, `S^3` inputs) adapted across `600` full-batch sweeps under BOTH supervised target-nudged two-phase symmetric Equilibrium Propagation (`ep`) and an architecture-plus-rule exact feedforward bilinear Riemannian gradient-descent ablation (`ff`, `b = M(h) U(g)`, `o = W b`, zero iterative relaxation). Executed on strictly `1` single-threaded CPU process (`sys.flags.optimize = 0` recorded directly in `results_jcontrols.json`; `PREREG_LOCK.json` created `3s` before fresh cohort start, verified bit-for-bit at start and end). All statistical tables, CIs, exact tie-perm p-values (decimal rounding to 12 places), Holm/BH/BY adjustments, and SHA-256 digests are computed programmatically from the `5` locked artifacts, `PREREG_LOCK.json`, and `results_jcontrols.json`; key interpretive claims are guarded by data-conditional `_require(...)` predicates in `build_report`; the rival table, algebraic constants, calibration history and attestations are human-authored discussion.

## Executive Summary of All Four Distinct Pre-Registered Controls (`J1–J4`, `n = 15` Fresh Seeds `401–415`, Holm `m = 4`)

- **J1 (`REJECT (Holm alpha=0.05)`):** Nested-class inductive-bias & FS/power-map crossover (`SU(2) ⊂ U(2)`): `(SU2 - U2)_{E-} - (SU2 - U2)_{E+}` (EP) -> `mean = +0.3826 +/- 0.3920`, `t95 [0.1656, 0.5997]`, `boot95 [0.1849, 0.5707]`, signs `13/2/0`, exact tie-perm `p = 0.00427246`, **Holm `p = 0.00427246`**.
- **J2 (`REJECT (Holm alpha=0.05)`):** Matched state-width & param-count (`D=16, W=384, 960` params) covering crossover: `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (EP) -> `mean = +0.7642 +/- 0.1913`, `t95 [0.6583, 0.8701]`, `boot95 [0.6818, 0.8679]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**.
- **J3 (`REJECT (Holm alpha=0.05)`):** Group tasks vs single fixed unstructured random loop (`quasigroup_24`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` (EP) -> `mean = +0.9276 +/- 0.0460`, `t95 [0.9021, 0.9531]`, `boot95 [0.9023, 0.9465]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**.
- **J4 (`REJECT (Holm alpha=0.05)`):** Architecture-plus-rule feedforward bilinear Riemannian-GD ablation (zero EP relaxation): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (FF) -> `mean = +0.7367 +/- 0.2571`, `t95 [0.5943, 0.8791]`, `boot95 [0.6086, 0.8549]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**.

**Core mechanistic takeaway (data-conditional summary; full exploratory diagnostics in §2B–§2D):** Because `SU(2) ⊂ U(2) ⊂ SO(4)` as exact real `4×4` matrices with shared `U` and `W`, `SU2_ch4`'s function class is a **strict subset** of `U2_ch4`'s. Yet in `J1`, the subgroup `SU2_ch4` beats its own supergroup `U2_ch4` on `E_-` (post-hoc simple effect `+0.2240`, signs `14/1/0`, exact `p = 0.000610352`) while trailing on `E_+` (`-0.1587`, `3/12/0`, exact `p = 0.0180664`) — an **optimization / implicit geometric inductive-bias effect** where roughly half the interaction comes from exact central-sign resolution (`ho_sign_given_coset = 1.000` on `14/15` EP seeds and `15/15` FF seeds on `E_-`). Across the three-arm chain, `SU2_ch4` differs from both `U2_ch4` and `SO4_ch4`, whereas `U2_ch4` vs. `SO4_ch4` is unresolved (EP `q_BH = 0.0788923`, `q_BY = 0.312544`).

### Required Qualifications

1. **Matched state width & parameter count vs. effective `h`-modulated width (`J2`/`J4`) and nested classes (`J1`):** In `J2`/`J4`, `SU2_ch4` and `SO3pad1_ch4` match on state width (`D_T2 = 16`), readout `W` (`384`), `U` DOF (`12`/sym), Lie dim (`12`), rank (`4`), and total parameter count (`960` vs. `960`). However, `diag(R, 1)` leaves the 4th coordinate of each channel unmodulated by `h`, so `SO(3)` transports `3` of `4` coordinates per channel (effective `h`-modulated width `12` vs. `16`, unavoidable since every faithful 4D real representation of `SO(3)` decomposes as `3 ⊕ 1`). `J2` confirms embeddability theory at matched state width (`2T ⊂ SU(2)`, `S_4 ⊂ SO(3)`), not `H_type`. In `J1`, `SU(2) ⊂ U(2) ⊂ SO(4)` is an exact set-theoretic subgroup chain on `ℝ^4` (`W = 512` matched; Lie dims `12 < 16 < 24`): `SU(2)` and `U(2)` are matched on non-embeddability (zero non-abelian homomorphism from `E_±`, verified via irrep spectrum `1^16 + 4^1`), while the `SO4` (`ℝ`) leg is already predicted by faithful embeddability `H_emb` (`E_+ ↪ SO(4)`, `E_- ⊄ SO(4)`).
2. **`H_type` vs. `H_pow` equivalence on `E_±` & non-homomorphic `SU2` mechanism:** Within the isoclinic, character-table-identical pair `E_±`, Frobenius–Schur sign (`FS = ±1`), involution count (`19` vs. `11`), square roots of `z` (`12` vs. `20`), and intercalate count (`4,864` vs. `2,816`) are **one mathematical invariant**; therefore `H_type` (Frobenius–Schur / power-map compatibility via commutant geometry) and `H_pow` (global power-map / involution scarcity) cannot be separated by `E_±` group-level comparisons alone. Moreover, `SU2_ch4`'s `E_-` win is non-homomorphic (best-channel `opt_res = 0.854` EP / `0.867` FF; range `0.848–0.867` across `E_±`), so parameter-space homomorphism diagnostics cannot explain it; the mechanism acts in function space.
3. **`J3` scope & `J4` architecture-plus-rule scope:** `J3` compares two groups against a **single fixed unstructured random loop** (`quasigroup_24`, never seen during dev tuning, inheriting `2T`/`S_4` hyperparameters) — testing algebraic structure vs. no structure rather than associativity in isolation. `J4` is an **architecture-plus-rule ablation** (removing quartic wells, `a/b` split, and `W^T o` feedback as well as iterative EP relaxation), demonstrating that the interaction lives in bilinear group-transport geometry rather than crediting `J1–J3` to EP dynamics. Under FF, the `J4` interaction (`+0.7367`, `15/0/0`) is strong, whereas its `2T` simple effect (`+0.1478`, `11/4/0`, `q_BH = 0.0594727`, `q_BY = 0.23561`) does not clear FDR (unlike EP `J2`, which clears both legs). Paired `EP − FF` CIs across the three crossover `EP − FF` contrasts indicate no detectable difference, NOT equivalence (e.g., `EP − FF` on `J1` is `+0.1392`, `t95 [-0.0795, 0.3580]`).
4. **Dev calibration history, grid edges, shrinkage, & non-independence:** Symmetric dev calibration on seeds `101–102` used Stage-1 screening on single seed `101` along non-factorial 1D-path grids (`6` EP configs; FF grid was expanded once via `--refresh-ff` from `7` configs `cfg 0–6` to `9` configs `cfg 0–8` strictly on dev seeds `101–102` prior to locking `PREREG_LOCK.json` because `6/6` FF arms initially hit `cfg 6`). Final selections put `0/6` EP arms and `2/6` FF arms on a grid edge (`es32_ff/SO4_ch4` (cfg 8: max lr_W, max lr_op, max wd_W); `oct24_ff/SU2_ch4` (cfg 8: max lr_W, max lr_op, max wd_W) — note that under-tuning `SU2_ch4` on `oct24_ff` could inflate the dominant `S_4` leg, though interior EP `J2` replicates). Marginally interior selections do not certify full 3D-grid interiority, and `U2_ch4` exhibits notable dev-to-fresh shrinkage (`-0.158` EP `E_+`, `-0.135` FF `E_+`, `-0.108` FF `E_-`). The four primary controls share seeds and splits (four distinct controls; Holm remains valid under arbitrary dependence). Secondary contrasts include algebraic identities (`ho = coset - zpr`, `EP - FF`), so §4 reports BOTH `q_BH` and arbitrary-dependence Benjamini–Yekutieli `q_BY`; percentile bootstrap CIs at `n = 15` are anti-conservative relative to `t95`.
5. **Self-attested lock, determinism scope, & `47/48` gradcheck stationary-point caveat:** `PREREG_LOCK.json` is locally self-attested (`3s` before fresh start; zero aborted confirmatory runs). `results_jcontrols.json` records `sys.flags.optimize = 0` and all modules use explicit `_require(...)` checks (zero bare `assert`s); the `python3` vs. `python3 -O` determinism check verifies `generate_report.py` (training itself was not bitwise-replayed). In §7, `47/48` gradchecks pass (`32/32` EP + `15/16` FF; passing `min_cos = 0.999998`, `max_rel = 0.00195`). The sole failing row (`SO4_ch4 | ff | adapted_ff_E_plus_s401 | ff_exact`) has `W` exact (`cos = 1.000000`, `rel_err = 7.38e-09`), while `U_tan`/`R_tan` show degenerate ratios (`cos = -9.54e-14` / `+2.12e-13`, `rel_err = 1.00000` / `1.00000`). That episode converged to `train_acc = 1.000`, `ho_acc = 1.000`, `ho_acc_mid = 1.000`, `opt_res_best_ch = 0.0000`: unregularized `U`/`R` tangent gradients vanish to machine zero at the stationary point while `W` stays balanced against `wd_W`; this account is consistent with the serialized values (`W` exact, `train_acc = ho_acc = 1.000`, `opt_res_best_ch = 0.0000`) but not directly demonstrated, since tangent-gradient norms were not logged (future releases should log analytic/FD norms, use a mixed absolute/relative tolerance, and include a non-stationary checkpoint).

## 1. Pre-Registered Primary Holm-Bonferroni Family (`J1–J4`, `n = 15` Fresh Seeds `401–415`)

| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |
|---|---|---:|---|---|---|---|---:|---:|---|
| **J1** | Nested-class inductive-bias & FS/power-map crossover (`SU(2) ⊂ U(2)`): `(SU2 - U2)_{E-} - (SU2 - U2)_{E+}` (EP) | +0.3826 +/- 0.3920 | [0.1656, 0.5997] | [0.1849, 0.5707] | +0.3229 [0.2695, 0.5117] | 13/2/0 | 140/32768 (0.00427246) | 0.00427246 | YES |
| **J2** | Matched state-width & param-count (`D=16, W=384, 960` params) covering crossover: `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (EP) | +0.7642 +/- 0.1913 | [0.6583, 0.8701] | [0.6818, 0.8679] | +0.7037 [0.6597, 0.8056] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **J3** | Group tasks vs single fixed unstructured random loop (`quasigroup_24`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` (EP) | +0.9276 +/- 0.0460 | [0.9021, 0.9531] | [0.9023, 0.9465] | +0.9375 [0.9282, 0.9525] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **J4** | Architecture-plus-rule feedforward bilinear Riemannian-GD ablation (zero EP relaxation): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (FF) | +0.7367 +/- 0.2571 | [0.5943, 0.8791] | [0.6086, 0.8549] | +0.8148 [0.5972, 0.9028] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

*Note (F5):* Contrast descriptions were revised in Round 2 for accuracy; locked keys, contrasts, data, and tests are unchanged. Pre-registered `J1` label: 'Prospective Dyson commutant (`H` vs `C`) at matched non-embeddability'. `J1`'s direction was predicted prospectively; its mechanistic reading (§2B–§2D) is post hoc.

### 1B. Post-Hoc Sensitivity & Leave-One-Seed-Out (LOO) Robustness (`J1–J4`)

| ID | Exact Tie-Perm `p` (decimal 12-place) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---:|---|
| **J1** | 0.00427246 | 0.00427246 | 0.00738525 | 0.00427246 (exact) | 0.0020257 | 0.00854492 (`any of 4 seeds (401..)`) |
| **J2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000653311 (norm-approx) | 3.37779e-10 | 0.00012207 (`any of all 15 seeds`) |
| **J3** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000646749 (norm-approx) | 6.99606e-20 | 0.00012207 (`any of all 15 seeds`) |
| **J4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 2.53409e-08 | 0.00012207 (`any of all 15 seeds`) |

## 2. Control `J1` & Exploratory `M7` Diagnostics (`E_+` vs. `E_-`)

**Algebraic verification of `E_+` and `E_-`:** Complete irrep spectrum `1^16 + 4^1` verified (`16*1^2 + 4^2 = 32`), proving ZERO 2D irreps exist -> every homomorphism `E_± → U(2)` (and `SU(2)`) splits into two 1D characters killing `G' = Z = {0, 16}`. Exact ordered cell-type counts: `E_+` has `48` `Q8_nc`, `432` `D4_nc`, `544` `comm` (`19` involutions, `12` order-4, `4,864` intercalates); `E_-` has `240` `Q8_nc`, `240` `D4_nc`, `544` `comm` (`11` involutions, `20` order-4, `2,816` intercalates).

| Mode | Group | Arm | Commutant | Held-Out Acc | `Q8_nc` Acc (`zpr`) | `D4_nc` Acc (`zpr`) | `comm` Acc (`zpr`) | Mean `dist(R_hat(inv), +-I)` | Mean `dist(R_hat(ord4), +-I)` |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| `ep` | `E_plus` | `SU2_ch4` | `H` | 0.487 | 0.532 (0.084) | 0.497 (0.101) | 0.478 (0.110) | 0.842 | 0.938 |
| `ep` | `E_plus` | `U2_ch4` | `C` | 0.646 | 0.683 (0.090) | 0.657 (0.093) | 0.636 (0.098) | 1.066 | 1.047 |
| `ep` | `E_plus` | `SO4_ch4` | `R` | 0.898 | 0.905 (0.091) | 0.896 (0.082) | 0.898 (0.086) | 1.236 | 1.204 |
| `ep` | `E_minus` | `SU2_ch4` | `H` | 0.833 | 0.840 (0.004) | 0.824 (0.002) | 0.833 (0.001) | 0.870 | 1.091 |
| `ep` | `E_minus` | `U2_ch4` | `C` | 0.609 | 0.635 (0.165) | 0.608 (0.199) | 0.600 (0.185) | 1.036 | 1.017 |
| `ep` | `E_minus` | `SO4_ch4` | `R` | 0.687 | 0.708 (0.280) | 0.670 (0.308) | 0.686 (0.297) | 1.154 | 1.215 |
| `ff` | `E_plus` | `SU2_ch4` | `H` | 0.517 | 0.599 (0.057) | 0.538 (0.119) | 0.498 (0.133) | 0.864 | 0.950 |
| `ff` | `E_plus` | `U2_ch4` | `C` | 0.639 | 0.686 (0.083) | 0.651 (0.099) | 0.627 (0.090) | 1.034 | 1.074 |
| `ff` | `E_plus` | `SO4_ch4` | `R` | 0.930 | 0.922 (0.046) | 0.942 (0.041) | 0.923 (0.060) | 1.225 | 1.175 |
| `ff` | `E_minus` | `SU2_ch4` | `H` | 0.755 | 0.769 (0.000) | 0.756 (0.000) | 0.749 (0.000) | 0.845 | 1.074 |
| `ff` | `E_minus` | `U2_ch4` | `C` | 0.632 | 0.660 (0.111) | 0.642 (0.093) | 0.619 (0.089) | 1.071 | 1.057 |
| `ff` | `E_minus` | `SO4_ch4` | `R` | 0.665 | 0.699 (0.301) | 0.664 (0.336) | 0.653 (0.347) | 1.177 | 1.184 |

### 2B. Post-Hoc `J1` Simple Effects & Exact `ho = coset − zpr` Decomposition (`SU2_ch4` vs. `U2_ch4`)

Because `SU(2) ⊂ U(2) ⊂ SO(4)` as exact real `4×4` matrices with shared `U` and `W` (and EP energy depends on `M` only), `SU2_ch4`'s function class is a strict subset of `U2_ch4`'s. On `E_±`, held-out accuracy satisfies the exact identity `ho = coset − zpr` on every seed, so `J1 = J1_coset + (−J1_zpr)`. On `E_-`, `SU2_ch4` reaches `ho_sign_given_coset = 1.000` on **`14/15` EP seeds** (`min = 0.9632`, `mean = 0.9975`) and **`15/15` FF seeds** (`min = 1.0000`). Seed-mean `z`-partner rates (EP): `SU2/E_- = 0.002`, `U2/E_- = 0.184`, `SU2/E_+ = 0.105`, `U2/E_+ = 0.095`. Leg-by-leg, the two halves are asymmetric: on `E_-`, `+0.224 = coset (+0.042) + sign (+0.182)`, whereas on `E_+`, `-0.159 = coset (-0.149) + sign (-0.010)` — `SU2_ch4` wins `E_-` almost entirely on the central sign and loses `E_+` almost entirely on the `(Z_2)^4` quotient (`SU2` coset `0.593 → 0.835` vs. `U2` `0.741 → 0.793`, even though `E_+/Z ≅ E_-/Z ≅ (Z_2)^4`; split differences between `E_+` and `E_-` could contribute).

| Mode | Post-Hoc Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` |
|---|---|---:|---|---|---|---:|
| `ep` | Simple effect `(SU2 - U2)` on `E_-` (`ho`) | +0.2240 +/- 0.1989 | [0.1138, 0.3341] | [0.1292, 0.3257] | 14/1/0 | 20/32768 (0.000610352) |
| `ep` | Simple effect `(SU2 - U2)` on `E_+` (`ho`) | -0.1587 +/- 0.2261 | [-0.2839, -0.0334] | [-0.2646, -0.0429] | 3/12/0 | 592/32768 (0.0180664) |
| `ep` | Decomposition: `J1_coset` component | +0.1911 +/- 0.4095 | [-0.0356, 0.4179] | [-0.0005, 0.3957] | 10/4/1 | 1286/16384 (0.0784912) |
| `ep` | Decomposition: `-J1_zpr` (central-sign) component | +0.1915 +/- 0.2273 | [0.0656, 0.3174] | [0.0745, 0.3000] | 12/3/0 | 274/32768 (0.00836182) |
| `ff` | Simple effect `(SU2 - U2)` on `E_-` (`ho`) | +0.1220 +/- 0.1748 | [0.0253, 0.2188] | [0.0387, 0.2101] | 10/5/0 | 952/32768 (0.0290527) |
| `ff` | Simple effect `(SU2 - U2)` on `E_+` (`ho`) | -0.1214 +/- 0.2276 | [-0.2474, 0.0047] | [-0.2309, -0.0085] | 4/11/0 | 2006/32768 (0.0612183) |
| `ff` | Decomposition: `J1_coset` component | +0.1175 +/- 0.3566 | [-0.0799, 0.3150] | [-0.0545, 0.2873] | 9/6/0 | 6808/32768 (0.207764) |
| `ff` | Decomposition: `-J1_zpr` (central-sign) component | +0.1259 +/- 0.2920 | [-0.0359, 0.2876] | [-0.0179, 0.2677] | 12/3/0 | 2640/32768 (0.0805664) |

### 2C. Exploratory Involution-vs.-Order-4 Distance Audit Against Sweep-0 & Haar Baselines (Unregistered)

**Haar reference values:** For `R = L_q ∈ SU(2)` with `q_0 = cos θ`, `min_± ||R ∓ I||_F / 2 = 2 min(sin(θ/2), cos(θ/2))`, giving analytical Haar expectation `(8/π) ∫_0^(π/2) sin(θ/2) sin^2(θ) dθ = 1.0357` (max `√2 ≈ 1.4142` on the pure-quaternion 2-sphere). Deterministic Monte Carlo Haar baselines (`N = 20,000` draws): `SU2_ch4 = 1.0386`, `U2_ch4 = 1.1876`, `SO4_ch4 = 1.2726`. Paired sweep-0 baselines below are reconstructed from the `run_jcontrols.py` seed formula (`sys_seed = seed*1000 + 3200 + g_tag*17 + m_tag`; not checked against a stored init fingerprint) across seeds `401–415`.

| Mode | Group | Arm | Haar Base | Sw-0 (`inv` / `ord4`) | Adapted `inv` (`min–max` ch) | Adapted `ord4` (`min–max` ch) | `Δ(inv − sw0)` (`p`) | `Δ(ord4 − sw0)` (`p`) | Paired `inv − ord4` (`<0/>0`, exact `p`) |
|---|---|---|---:|---|---|---|---|---|---|
| `ep` | `E_plus` | `SU2_ch4` | 1.036 | 1.050 / 1.059 | 0.842 (0.705–0.987) | 0.938 (0.692–1.131) | -0.207 (6.10352e-05) | -0.122 (0.00836182) | -0.095 (13/2, 0.0215454) |
| `ep` | `E_plus` | `U2_ch4` | 1.188 | 1.186 / 1.193 | 1.066 (0.930–1.203) | 1.047 (0.839–1.228) | -0.120 (6.10352e-05) | -0.146 (0.000183105) | +0.019 (7/8, 0.524475) |
| `ep` | `E_plus` | `SO4_ch4` | 1.273 | 1.274 / 1.274 | 1.236 (1.118–1.352) | 1.204 (1.078–1.327) | -0.038 (0.00671387) | -0.070 (0.00537109) | +0.032 (4/11, 0.135376) |
| `ep` | `E_minus` | `SU2_ch4` | 1.036 | 1.027 / 1.043 | 0.870 (0.739–1.001) | 1.091 (0.833–1.249) | -0.157 (6.10352e-05) | +0.048 (0.302795) | -0.221 (14/1, 0.00152588) |
| `ep` | `E_minus` | `U2_ch4` | 1.188 | 1.177 / 1.200 | 1.036 (0.844–1.244) | 1.017 (0.876–1.173) | -0.142 (6.10352e-05) | -0.184 (6.10352e-05) | +0.019 (5/10, 0.330261) |
| `ep` | `E_minus` | `SO4_ch4` | 1.273 | 1.270 / 1.277 | 1.154 (0.952–1.335) | 1.215 (1.122–1.291) | -0.116 (6.10352e-05) | -0.062 (0.00012207) | -0.061 (10/5, 0.0301514) |
| `ff` | `E_plus` | `SU2_ch4` | 1.036 | 1.043 / 1.037 | 0.864 (0.683–0.998) | 0.950 (0.651–1.208) | -0.178 (6.10352e-05) | -0.087 (0.0301514) | -0.086 (11/4, 0.0479126) |
| `ff` | `E_plus` | `U2_ch4` | 1.188 | 1.182 / 1.182 | 1.034 (0.886–1.178) | 1.074 (0.899–1.227) | -0.148 (0.00012207) | -0.108 (0.000305176) | -0.040 (12/3, 0.083252) |
| `ff` | `E_plus` | `SO4_ch4` | 1.273 | 1.264 / 1.267 | 1.225 (1.128–1.336) | 1.175 (1.041–1.344) | -0.039 (0.0353394) | -0.092 (0.000610352) | +0.050 (5/10, 0.207764) |
| `ff` | `E_minus` | `SU2_ch4` | 1.036 | 1.030 / 1.030 | 0.845 (0.663–0.986) | 1.074 (0.801–1.238) | -0.185 (6.10352e-05) | +0.044 (0.135376) | -0.229 (14/1, 0.000610352) |
| `ff` | `E_minus` | `U2_ch4` | 1.188 | 1.184 / 1.184 | 1.071 (0.859–1.306) | 1.057 (0.926–1.202) | -0.114 (0.000305176) | -0.127 (6.10352e-05) | +0.014 (6/9, 0.846924) |
| `ff` | `E_minus` | `SO4_ch4` | 1.273 | 1.281 / 1.278 | 1.177 (1.030–1.353) | 1.184 (1.104–1.263) | -0.104 (0.000610352) | -0.094 (6.10352e-05) | -0.007 (9/6, 0.719727) |

### 2D. Exploratory Mechanism Interpretation & Rival Separation (No Pre-Registered Decision Rule)

- **Partial power-map-compatible geometry on `SU2_ch4` (NOT absence of collapse):** Relative to the analytical `SU(2)` Haar baseline (`1.036`) and reconstructed sweep-0 baselines (`1.050` / `1.027`), `SU2_ch4` pulls non-central involutions **below** sweep-0/Haar toward `±I` in *both* groups (`E_+`: `0.842`, `Δ_sw0 = -0.207`, `p = 6.10352e-05`; `E_-`: `0.870`, `Δ_sw0 = -0.157`, `p = 6.10352e-05`), while leaving order-4 elements uncontracted in `E_-` (`Δ_sw0 = +0.048`, `p = 0.30`; FF `+0.044`, `p = 0.14`), the only arm × group cell in either mode where order-4 distances do not fall, and contracting them in `E_+` (`0.938`, `Δ_sw0 = -0.122`). Involution contraction occurs in all 12 cells; §2C p-values are nominal over 36 tests, and only the `E_-` `inv − ord4` gaps survive Holm-36 (`EP` `p = 0.00152588`, Holm-36 `0.027`; `FF` `p = 0.000610352`, Holm-36 `0.013`). This is consistent with partial power-map geometry in `SU(2)` (`q^2 = +1` only at `±1`, `q^2 = -1` on the whole pure-quaternion 2-sphere).
- **Pair-local `H_loc` largely disfavored (not cleanly refuted):** Across `E_- − E_+` holding pair type fixed, `SU2_ch4` (EP) jumps uniformly on all three strata (`D4_nc`: `+0.3270`, `q_BH = 0.00728832`, `q_BY = 0.0288738`; `Q8_nc`: `+0.3086`, `q_BH = 0.00389404`; `comm`: `+0.3551`, `q_BH = 0.000953087`), even though `D_4` does not embed in `SU(2)`. Within-group `Q8_nc − D4_nc` contrasts are null (`E_+`: `+0.0345`, `t95 [-0.072, 0.141]`, `p = 0.524475`; `E_-`: `+0.0162`, `t95 [-0.034, 0.066]`, `p = 0.714844`), but `E_+` has only `17.2` mean held-out `Q8_nc` cells/seed (wide CI up to `+0.14` on `E_+` and `+0.07` on `E_-`), so a null is not equivalence and global `Q_8`-abundance variants remain untouched.
- **Three-arm chain (`SU2` vs. `U2` vs. `SO4`) — no monotonic-ordering claim:** `SU2_ch4` differs from both `U2_ch4` (`J1`: Holm `p = 0.00427246`) and `SO4_ch4` (`+0.5566`, `q_BH = 0.000354004`, `q_BY = 0.00140244`), whereas `U2_ch4` vs. `SO4_ch4` is **unresolved** (`+0.1740`, `q_BH = 0.0788923`, `q_BY = 0.312544`, `t95 [-0.0005, 0.3485]` includes `0` while anti-conservative percentile `boot95 [0.0147, 0.3179]` excludes `0`; FF `U2` vs. `SO4` was not a pre-specified secondary test).

| Rival Account | Separated by `d408`? | Scope & Exact Basis |
|---|---|---|
| **`H_emb`** (faithful embeddability) | **Yes for `SU2` vs. `U2`; No for `SO4` leg** | Neither `SU(2)` nor `U(2)` admits a non-abelian homomorphism from `E_±` (`1^16 + 4^1`). The `SO4` (`ℝ`) leg is already predicted by `E_+ ↪ SO(4)`, `E_- ⊄ SO(4)`. |
| **`H_cap`** (Lie dim `12/16/24`, rank `4/8/8`) | **Yes for `SU2 > U2` on `E_-`; No for `U2 > SU2` on `E_+`** | Exact nesting `SU(2) ⊂ U(2)` makes `SU2_ch4` a strict function-class subset of `U2_ch4`; a subgroup beating its supergroup on `E_-` rules out capacity on that leg. |
| **`H_loc`** (pair-local `Q_8`) | **Largely disfavored (not cleanly refuted)** | Cross-group jumps are equal on `D4_nc`, `Q8_nc`, and `comm` (`D_4 ⊄ SU(2)`), but `E_+` `Q8_nc` averages only `17.2` cells/seed (wide CI) and global `Q_8`-abundance variants remain untested. |
| **`H_pow`** (global power map / involution scarcity) | **No (impossible within `E_±`)** | `E_+` and `E_-` are isoclinic with identical character tables: `FS = ±1 ⇔ 19 vs. 11` involutions `⇔ 12 vs. 20` square roots of `z ⇔ 4,864 vs. 2,816` intercalates (one invariant). §2C shows partial power-map geometry in `SU(2)`. |
| **Hyperparameter × group interaction** | **Not addressed** | Arms use distinct dev-selected configs; symmetric pair-mean tuning can still tilt toward one group. |

## 3. Controls `J2`, `J3`, & `J4`: Matched-Width `SU2_ch4` vs. `SO3pad1_ch4`, Unstructured Loop `quasigroup_24`, & Feedforward Ablation

**`quasigroup_24` algebraic non-isotopy certificate (`J3`):** Normalized order-`24` Latin loop (`table_sha256 = 480f5f99d4fda479...`, cross-checked against locked `results_jcontrols.json`). By **Albert's theorem**, any loop isotopic to a group is isomorphic to it, so non-associativity (`nonid_assoc = 590/12167 = 4.85%`) alone proves non-isotopy; the **Brandt/Frolov quadrangle criterion** provides a redundant direct certificate (`243628/256036 = 95.15%` failed quadrangles at `r1=0`; `118` intercalates). **`J3` chance-reference precision:** `SO4_ch4` EP (`0.036`) lies *below* (BH only) `1/24 = 0.0417` (`J3s_EP_SO4_Q24_minus_chance24`: `mean = -0.0059`, `q_BH = 0.0380088`, `q_BY = 0.150578`), while `SO4_ch4` FF (`0.054`, `t95 [0.048, 0.060]`) sits slightly *above* `1/24` (note that `1/24` is not the pure Latin-exclusion null, since memorizing training rows/columns scores `0` on held-out cells). Crucially, the weak naked-singles Latin solver scores `0.3307` on `quasigroup_24`, showing that all transport arms exploit zero naked-single Latin propagation on the unstructured loop (meanwhile, `SU2_ch4` on `S_4` — `0.358` EP / `0.384` FF — sits barely above the `S_4` naked-singles reference `0.3362`, placing the dominant `S_4` leg of `J2`/`J4` near a Latin-propagation floor).

### 3A. Weak Naked-Singles Latin Reference Baselines Across All Five Tasks (`n = 15` Fresh Splits)

| Task | Order `N` | Unique Split Masks | Forced-Cell Acc | Uniform-Candidate Latin Acc | Uniform Chance `1/N` |
|---|---:|---|---:|---:|---:|
| `E_plus` | 32 | 15/15 | 0.0030 | 0.2355 | 0.0312 |
| `E_minus` | 32 | 15/15 | 0.0040 | 0.2365 | 0.0312 |
| `2T` | 24 | 15/15 | 0.0247 | 0.3282 | 0.0417 |
| `S_4` | 24 | 15/15 | 0.0309 | 0.3362 | 0.0417 |
| `quasigroup_24` | 24 | 15/15 | 0.0244 | 0.3307 | 0.0417 |

### 3B. Held-Out & Central-Sign Performance (`2T`, `S_4`, `quasigroup_24`; EP vs. Feedforward)

| Mode | Task | Arm | Train Acc | Held-Out Acc `[t95]` | `2T/Z ≅ A_4` Coset (Train / HO) | `sgc` Seed-Mean (Train / HO) | `z`-Partner Rate (Train / HO) |
|---|---|---|---:|---|---|---|---|
| `ep` | `2T` | `SU2_ch4` | 0.995 | 0.905 [0.866, 0.945] | 0.995 / 0.905 | 1.000 / 1.000 | 0.000 / 0.000 |
| `ep` | `2T` | `SO3pad1_ch4` | 0.943 | 0.736 [0.652, 0.820] | 0.992 / 0.938 | 0.951 / 0.796 | 0.049 / 0.202 |
| `ep` | `2T` | `SO4_ch4` | 0.998 | 0.972 [0.919, 1.000]* | 1.000 / 0.997 | 0.998 / 0.975 | 0.002 / 0.025 |
| `ep` | `S_4` | `SU2_ch4` | 0.880 | 0.358 [0.317, 0.400] | n/a | n/a | n/a |
| `ep` | `S_4` | `SO3pad1_ch4` | 0.998 | 0.953 [0.930, 0.977] | n/a | n/a | n/a |
| `ep` | `S_4` | `SO4_ch4` | 0.999 | 0.955 [0.932, 0.978] | n/a | n/a | n/a |
| `ep` | `quasigroup_24` | `SU2_ch4` | 0.788 | 0.052 [0.041, 0.062] | n/a | n/a | n/a |
| `ep` | `quasigroup_24` | `SO3pad1_ch4` | 0.741 | 0.038 [0.029, 0.048] | n/a | n/a | n/a |
| `ep` | `quasigroup_24` | `SO4_ch4` | 0.896 | 0.036 [0.031, 0.041] | n/a | n/a | n/a |
| `ff` | `2T` | `SU2_ch4` | 0.986 | 0.864 [0.779, 0.950] | 0.987 / 0.869 | 0.999 / 0.992 | 0.001 / 0.005 |
| `ff` | `2T` | `SO3pad1_ch4` | 0.943 | 0.716 [0.625, 0.808] | 0.990 / 0.925 | 0.953 / 0.787 | 0.047 / 0.209 |
| `ff` | `2T` | `SO4_ch4` | 1.000 | 0.997 [0.994, 1.000]* | 1.000 / 0.997 | 1.000 / 1.000 | 0.000 / 0.000 |
| `ff` | `S_4` | `SU2_ch4` | 0.855 | 0.384 [0.335, 0.433] | n/a | n/a | n/a |
| `ff` | `S_4` | `SO3pad1_ch4` | 0.997 | 0.973 [0.941, 1.000]* | n/a | n/a | n/a |
| `ff` | `S_4` | `SO4_ch4` | 0.999 | 0.975 [0.940, 1.000]* | n/a | n/a | n/a |
| `ff` | `quasigroup_24` | `SU2_ch4` | 0.776 | 0.050 [0.042, 0.057] | n/a | n/a | n/a |
| `ff` | `quasigroup_24` | `SO3pad1_ch4` | 0.737 | 0.038 [0.031, 0.045] | n/a | n/a | n/a |
| `ff` | `quasigroup_24` | `SO4_ch4` | 0.879 | 0.054 [0.048, 0.060] | n/a | n/a | n/a |

## 4. Pre-Specified Secondary Contrasts (`q_BH` and Arbitrary-Dependence `q_BY`)

*Dependence note:* Secondary contrasts include algebraic identities (`ho = coset − zpr`, `EP − FF`) with mixed-sign correlations; `q_BY` (Benjamini–Yekutieli) is valid under arbitrary dependence. At `n = 15`, percentile `boot95` is anti-conservative relative to `t95`. Under `q_BY`, exactly two BH rejections do not survive: `J4s_FF_SU2_vs_U2_Eminus_vs_Eplus` (the FF replication of `J1`, `q_BY = 0.065`) and `J3s_EP_SO4_Q24_minus_chance24` (`q_BY = 0.151`).

| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q_BH` | BY-FDR `q_BY` |
|---|---:|---|---|---|---:|---:|---:|
| `J1s_EP_SU2_vs_SO4_Eminus_vs_Eplus` | +0.5566 +/- 0.3306 | [0.3735, 0.7397] | [0.3891, 0.7094] | 14/1/0 | 0.00012207 | 0.000354004 | 0.00140244 |
| `J1s_EP_U2_vs_SO4_Eminus_vs_Eplus` | +0.1740 +/- 0.3151 | [-0.0005, 0.3485] | [0.0147, 0.3179] | 11/4/0 | 0.0571289 | 0.0788923 | 0.312544 |
| `J1s_EP_SU2_within_Eminus_minus_Eplus` | +0.3457 +/- 0.2376 | [0.2141, 0.4772] | [0.2201, 0.4505] | 14/1/0 | 0.000854492 | 0.00177002 | 0.0070122 |
| `J1s_EP_U2_within_Eminus_minus_Eplus` | -0.0370 +/- 0.2162 | [-0.1567, 0.0827] | [-0.1429, 0.0665] | 8/7/0 | 0.772095 | 0.79967 | 1 |
| `J1s_EP_SO4_within_Eminus_minus_Eplus` | -0.2109 +/- 0.1971 | [-0.3201, -0.1018] | [-0.3049, -0.1113] | 2/12/1 | 0.00231934 | 0.0042038 | 0.016654 |
| `M7_EP_SU2_Eminus_minus_Eplus_on_D4_nc` | +0.3270 +/- 0.2765 | [0.1738, 0.4801] | [0.1751, 0.4458] | 14/1/0 | 0.00427246 | 0.00728832 | 0.0288738 |
| `M7_EP_SU2_Eminus_minus_Eplus_on_Q8_nc` | +0.3086 +/- 0.3320 | [0.1248, 0.4925] | [0.1451, 0.4708] | 13/2/0 | 0.00201416 | 0.00389404 | 0.0154269 |
| `M7_EP_SU2_Eminus_minus_Eplus_on_comm` | +0.3551 +/- 0.2229 | [0.2316, 0.4785] | [0.2378, 0.4545] | 14/1/0 | 0.000427246 | 0.000953087 | 0.0037758 |
| `M7_EP_SU2_within_Eplus_Q8nc_minus_D4nc` | +0.0345 +/- 0.1926 | [-0.0722, 0.1412] | [-0.0595, 0.1287] | 8/7/0 | 0.524475 | 0.608391 | 1 |
| `M7_EP_SU2_within_Eminus_Q8nc_minus_D4nc` | +0.0162 +/- 0.0906 | [-0.0340, 0.0663] | [-0.0272, 0.0605] | 7/7/1 | 0.714844 | 0.767795 | 1 |
| `J2s_EP_2T_SU2_vs_SO3pad1_ho` | +0.1691 +/- 0.1651 | [0.0777, 0.2605] | [0.0978, 0.2574] | 14/1/0 | 0.000183105 | 0.000482733 | 0.00191242 |
| `J2s_EP_S4_SO3pad1_vs_SU2_ho` | +0.5951 +/- 0.0934 | [0.5433, 0.6468] | [0.5478, 0.6401] | 15/0/0 | 6.10352e-05 | 0.000295003 | 0.0011687 |
| `J2s_EP_2T_SU2_vs_SO3pad1_sgc` | +0.2045 +/- 0.1651 | [0.1130, 0.2959] | [0.1353, 0.2935] | 14/0/1 | 0.00012207 | 0.000354004 | 0.00140244 |
| `J2s_EP_2T_SO3pad1_vs_SU2_ho_zpr` | +0.2019 +/- 0.1667 | [0.1096, 0.2942] | [0.1318, 0.2917] | 14/0/1 | 0.00012207 | 0.000354004 | 0.00140244 |
| `J2s_EP_2T_SO3pad1_vs_SU2_train_zpr` | +0.0491 +/- 0.0776 | [0.0061, 0.0920] | [0.0206, 0.0919] | 13/0/2 | 0.000244141 | 0.000590007 | 0.0023374 |
| `J2s_EP_2T_SU2_vs_SO3pad1_coset` | -0.0327 +/- 0.1564 | [-0.1193, 0.0539] | [-0.1003, 0.0522] | 2/13/0 | 0.0710449 | 0.0936501 | 0.371009 |
| `J3s_EP_SU2_2T_minus_Q24` | +0.8537 +/- 0.0700 | [0.8150, 0.8925] | [0.8176, 0.8858] | 15/0/0 | 6.10352e-05 | 0.000295003 | 0.0011687 |
| `J3s_EP_SO3pad1_S4_minus_Q24` | +0.9151 +/- 0.0468 | [0.8892, 0.9410] | [0.8914, 0.9367] | 15/0/0 | 6.10352e-05 | 0.000295003 | 0.0011687 |
| `J3s_EP_SO4_Q24_minus_chance24` | -0.0059 +/- 0.0090 | [-0.0108, -0.0009] | [-0.0102, -0.0015] | 3/10/2 | 0.0249023 | 0.0380088 | 0.150578 |
| `J4s_FF_SU2_vs_U2_Eminus_vs_Eplus` | +0.2434 +/- 0.2676 | [0.0952, 0.3916] | [0.1115, 0.3736] | 11/4/0 | 0.0102539 | 0.0165202 | 0.0654472 |
| `J4s_FF_SU2_vs_SO4_Eminus_vs_Eplus` | +0.5028 +/- 0.2599 | [0.3588, 0.6467] | [0.3707, 0.6240] | 14/1/0 | 0.00012207 | 0.000354004 | 0.00140244 |
| `J4s_FF_SO4_mean2TS4_minus_Q24` | +0.9323 +/- 0.0352 | [0.9128, 0.9517] | [0.9133, 0.9463] | 15/0/0 | 6.10352e-05 | 0.000295003 | 0.0011687 |
| `J4s_FF_2T_SU2_vs_SO3pad1_ho` | +0.1478 +/- 0.2447 | [0.0123, 0.2833] | [0.0355, 0.2738] | 11/4/0 | 0.0410156 | 0.0594727 | 0.23561 |
| `J4s_FF_S4_SO3pad1_vs_SU2_ho` | +0.5889 +/- 0.1197 | [0.5226, 0.6552] | [0.5272, 0.6438] | 15/0/0 | 6.10352e-05 | 0.000295003 | 0.0011687 |
| `J4s_FF_2T_SU2_vs_SO3pad1_sgc` | +0.2057 +/- 0.1795 | [0.1062, 0.3051] | [0.1340, 0.3045] | 15/0/0 | 6.10352e-05 | 0.000295003 | 0.0011687 |
| `J4s_EP_minus_FF_J2_2T_S4_crossover` | +0.0275 +/- 0.2977 | [-0.1374, 0.1923] | [-0.1086, 0.1796] | 8/7/0 | 0.835693 | 0.835693 | 1 |
| `J4s_EP_minus_FF_J1_SU2_U2_crossover` | +0.1392 +/- 0.3951 | [-0.0795, 0.3580] | [-0.0590, 0.3252] | 10/5/0 | 0.16449 | 0.198758 | 0.787412 |
| `J4s_EP_minus_FF_SU2_SO4_E_crossover` | +0.0538 +/- 0.3745 | [-0.1536, 0.2612] | [-0.1290, 0.2387] | 8/7/0 | 0.638672 | 0.712365 | 1 |
| `J4s_EP_minus_FF_SO4_2T_S4_mean` | -0.0228 +/- 0.0616 | [-0.0570, 0.0113] | [-0.0545, 0.0052] | 3/12/0 | 0.103821 | 0.130904 | 0.518598 |

## 5. Joint Same-Channel Approximate Homomorphism Diagnostics (`opt_res < 0.25`, Uncalibrated Against Null)

*Complete structural-impossibility marking (`†`):* Every cell where an **exact** homomorphism of the indicated type is algebraically impossible is marked `†`: (i) faithful lifts for `SU2_ch4` and `U2_ch4` on `E_±` (`1^16 + 4^1` has no 2D irrep), `SO4_ch4` on `E_-` (no 4D real irrep), `SO3pad1_ch4` on `2T` (`Tr(diag(R,1))/4 >= 0.0 > -0.50` for all `R ∈ SO(3)`), and `SU2_ch4` on `S_4` (all `S_4 → SU(2)` factor through `{±1}`); (ii) non-abelian quotients for **all arms** on `E_±` (`E_±/Z ≅ (Z_2)^4` is abelian), and for `SU2_ch4` on `2T` (every `A_4 → SU(2)` kills `V_4` and factors through `Z_3`) and `S_4`. **Threshold false-positive disclosure (`‡`):** `SO4_ch4` on `E_plus` (`ep`, seed `415`, ch `3`) triggers `1/15†‡` non-abelian quotient (`opt_res = 0.234 < 0.25`, `comm_norm = 0.625 > 0.50`, `z_trace = +0.976`), which is an **algebraically impossible threshold false positive** demonstrating diagnostic looseness. Furthermore, `SU2_ch4` on `E_-` has best-channel `opt_res = 0.854` (EP) / `0.867` (FF) (non-homomorphic), confirming its `E_-` win operates in function space rather than as a parameter-space homomorphism.

| Mode | Group | Arm | Opt-Gauge Anti Res (All-Ch / Best-Ch) | Best-Ch Witness (`z_trace` / `v4_dev`) | Best-Ch `comm_norm` | Faithful Lifts (Same-Ch) | Quotient Homs (All / Non-Abelian) |
|---|---|---|---:|---:|---:|---:|---:|
| `ep` | `E_plus` | `SU2_ch4` | 0.911 / 0.852 | +0.773 | 0.608 | 0/15† | 0/15 (0/15†) |
| `ep` | `E_plus` | `U2_ch4` | 0.770 / 0.614 | +0.697 | 0.911 | 0/15† | 0/15 (0/15†) |
| `ep` | `E_plus` | `SO4_ch4` | 0.415 / 0.110 | +0.194 | 0.993 | 8/15 | 11/15 (1/15†‡) |
| `ep` | `E_minus` | `SU2_ch4` | 0.867 / 0.854 | +0.065 | 1.064 | 0/15† | 0/15 (0/15†) |
| `ep` | `E_minus` | `U2_ch4` | 0.752 / 0.576 | +0.911 | 0.831 | 0/15† | 0/15 (0/15†) |
| `ep` | `E_minus` | `SO4_ch4` | 0.519 / 0.173 | +0.991 | 0.404 | 0/15† | 11/15 (0/15†) |
| `ep` | `2T` | `SU2_ch4` | 0.644 / 0.131 | -0.998 | 2.077 | 14/15 | 0/15 (0/15†) |
| `ep` | `2T` | `SO3pad1_ch4` | 0.418 / 0.116 | +0.931 | 1.900 | 0/15† | 14/15 (14/15) |
| `ep` | `2T` | `SO4_ch4` | 0.234 / 0.075 | +0.199 | 1.990 | 14/15 | 15/15 (15/15) |
| `ep` | `S_4` | `SU2_ch4` | 0.943 / 0.903 | 0.590 | 1.274 | 0/15† | 0/15 (0/15†) |
| `ep` | `S_4` | `SO3pad1_ch4` | 0.398 / 0.063 | 0.765 | 1.695 | 13/15 | 11/15 (11/15) |
| `ep` | `S_4` | `SO4_ch4` | 0.388 / 0.178 | 1.364 | 2.096 | 12/15 | 0/15 (0/15) |
| `ff` | `E_plus` | `SU2_ch4` | 0.913 / 0.848 | +0.703 | 0.648 | 0/15† | 0/15 (0/15†) |
| `ff` | `E_plus` | `U2_ch4` | 0.706 / 0.525 | +0.891 | 0.724 | 0/15† | 0/15 (0/15†) |
| `ff` | `E_plus` | `SO4_ch4` | 0.463 / 0.184 | +0.181 | 1.054 | 7/15 | 8/15 (0/15†) |
| `ff` | `E_minus` | `SU2_ch4` | 0.873 / 0.867 | +0.733 | 0.367 | 0/15† | 0/15 (0/15†) |
| `ff` | `E_minus` | `U2_ch4` | 0.721 / 0.557 | +0.748 | 0.810 | 0/15† | 0/15 (0/15†) |
| `ff` | `E_minus` | `SO4_ch4` | 0.454 / 0.118 | +0.984 | 0.262 | 0/15† | 11/15 (0/15†) |
| `ff` | `2T` | `SU2_ch4` | 0.667 / 0.102 | -0.870 | 1.996 | 13/15 | 0/15 (0/15†) |
| `ff` | `2T` | `SO3pad1_ch4` | 0.395 / 0.036 | +0.995 | 1.830 | 0/15† | 14/15 (14/15) |
| `ff` | `2T` | `SO4_ch4` | 0.243 / 0.005 | -0.600 | 2.021 | 15/15 | 13/15 (13/15) |
| `ff` | `S_4` | `SU2_ch4` | 0.934 / 0.895 | 0.373 | 1.431 | 0/15† | 0/15 (0/15†) |
| `ff` | `S_4` | `SO3pad1_ch4` | 0.357 / 0.005 | 0.944 | 1.777 | 11/15 | 12/15 (12/15) |
| `ff` | `S_4` | `SO4_ch4` | 0.370 / 0.085 | 1.301 | 2.036 | 13/15 | 1/15 (1/15) |

## 6. Symmetric Dev Calibration (`101–102`), Grid-Edge Audit (incl. `wd_W`), & Dev-vs-Fresh Shrinkage

*Calibration disclosure:* Stage 1 screened on single seed `101` along non-factorial 1D-path grids (`6` EP configs; `9` FF configs after one pre-lock `--refresh-ff` expansion from `cfg 0–6` to `cfg 0–8` strictly on dev seeds `101–102`); `marginally interior` indicates interiority along the tested path, not full 3D factorial interiority. `quasigroup_24` was never seen during dev calibration.

| Suite | Arm | Selected Cfg (`lr_W, lr_op, wd_W`) | Grid Edge | Dev `g1` / `g2` | Fresh `g1` `[t95]` (`Delta`) | Fresh `g2` `[t95]` (`Delta`) |
|---|---|---|---|---|---|---|
| `es32_ep` | `SU2_ch4` | cfg 4 (`0.38, 16.0, 0.018`) | `marginally interior` | 0.510 / 0.811 | 0.487 [0.410, 0.564] (-0.023) | 0.833 [0.751, 0.915] (+0.022) |
| `es32_ep` | `U2_ch4` | cfg 1 (`0.32, 12.0, 0.014`) | `marginally interior` | 0.803 / 0.612 | 0.646 [0.568, 0.724] (-0.158) | 0.609 [0.531, 0.687] (-0.003) |
| `es32_ep` | `SO4_ch4` | cfg 4 (`0.38, 16.0, 0.018`) | `marginally interior` | 0.815 / 0.646 | 0.898 [0.818, 0.978] (+0.083) | 0.687 [0.589, 0.785] (+0.041) |
| `oct24_ep` | `SU2_ch4` | cfg 4 (`0.38, 16.0, 0.018`) | `marginally interior` | 0.921 / 0.359 | 0.905 [0.866, 0.945] (-0.016) | 0.358 [0.317, 0.400] (-0.000) |
| `oct24_ep` | `SO3pad1_ch4` | cfg 3 (`0.50, 14.0, 0.016`) | `marginally interior` | 0.646 / 1.000 | 0.736 [0.652, 0.820] (+0.090) | 0.953 [0.930, 0.977] (-0.047) |
| `oct24_ep` | `SO4_ch4` | cfg 1 (`0.32, 12.0, 0.014`) | `marginally interior` | 0.808 / 0.961 | 0.972 [0.919, 1.000]* (+0.164) | 0.955 [0.932, 0.978] (-0.006) |
| `es32_ff` | `SU2_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `marginally interior` | 0.527 / 0.831 | 0.517 [0.437, 0.598] (-0.010) | 0.755 [0.693, 0.816] (-0.076) |
| `es32_ff` | `U2_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `marginally interior` | 0.773 / 0.741 | 0.639 [0.529, 0.748] (-0.135) | 0.632 [0.551, 0.714] (-0.108) |
| `es32_ff` | `SO4_ch4` | cfg 8 (`1.80, 36.0, 0.065`) | `max lr_W, max lr_op, max wd_W` | 0.961 / 0.658 | 0.930 [0.876, 0.985] (-0.031) | 0.665 [0.542, 0.788] (+0.007) |
| `oct24_ff` | `SU2_ch4` | cfg 8 (`1.80, 36.0, 0.065`) | `max lr_W, max lr_op, max wd_W` | 0.903 / 0.359 | 0.864 [0.779, 0.950] (-0.039) | 0.384 [0.335, 0.433] (+0.025) |
| `oct24_ff` | `SO3pad1_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `marginally interior` | 0.796 / 0.958 | 0.716 [0.625, 0.808] (-0.080) | 0.973 [0.941, 1.000]* (+0.015) |
| `oct24_ff` | `SO4_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `marginally interior` | 1.000 / 1.000 | 0.997 [0.994, 1.000]* (-0.003) | 0.975 [0.940, 1.000]* (-0.025) |

## 7. EP & Feedforward Gradient Fidelity, Manifold Integrity, & Cap-Hit Audit

**Summary:** `47/48` gradcheck rows (`32/32` EP + `15/16` FF) satisfy `cos >= 0.9999` and `rel_err <= 0.015` (across the `47` passing rows: `min_cos = 0.999998`, `max_rel = 0.00195`). The sole failing row (`SO4_ch4 | ff | adapted_ff_E_plus_s401 | ff_exact`) has `W` exact (`cos = 1.000000`, `rel_err = 7.38e-09`), while `U_tan`/`R_tan` exhibit a stationary-point `0 / FD-roundoff` degeneracy because that episode converged to `train_acc = 1.000`, `ho_acc = 1.000`, `opt_res_best_ch = 0.0000` where unregularized `U`/`R` tangent gradients vanish to machine zero; this account is consistent with the serialized values (`W` exact, `train_acc = ho_acc = 1.000`, `opt_res_best_ch = 0.0000`) but not directly demonstrated, since tangent-gradient norms were not logged. Across ALL `450` fresh episodes (`225` EP + `225` FF; `135,000` EP sweeps): **`0` EP cap hits**, `0/225` unconverged EP eval episodes (`max_ep_eval_res = 4.9999978e-07` vs `EVAL_TOL = 5e-07`), `max_orth_err = 2.665e-15`, `max_det_err = 3.775e-15`, `max_u_norm_err = 3.331e-16`, `max_u2_unitary_err = 1.998e-15`, `max_so3pad1_pad_err = 0.000e+00`.

| Arm | Mode | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Check |
|---|---|---|---|---|---|---|---|
| `SU2_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00030) | 1.000000 (0.00063) | 1.000000 (0.00075) | PASS |
| `SU2_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `U2_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `U2_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00020) | 1.000000 (0.00033) | 1.000000 (0.00040) | PASS |
| `U2_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO3pad1_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SO3pad1_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00009) | 1.000000 (0.00057) | 1.000000 (0.00045) | PASS |
| `SO3pad1_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00001) | PASS |
| `SO4_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00069) | 1.000000 (0.00048) | PASS |
| `SO4_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00058) | 1.000000 (0.00040) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `finite_beta_prod` | 1.000000 (0.00043) | 1.000000 (0.00032) | 1.000000 (0.00087) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00001) | 1.000000 (0.00002) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_plus_s401` | `finite_beta_prod` | 1.000000 (0.00082) | 0.999999 (0.00101) | 0.999999 (0.00125) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_plus_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00003) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `finite_beta_prod` | 1.000000 (0.00050) | 1.000000 (0.00052) | 0.999998 (0.00195) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00006) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `finite_beta_prod` | 1.000000 (0.00066) | 1.000000 (0.00077) | 1.000000 (0.00056) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.000000 (0.00002) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_minus_s401` | `finite_beta_prod` | 1.000000 (0.00061) | 1.000000 (0.00071) | 0.999999 (0.00123) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_minus_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.000000 (0.00006) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_2T_s401` | `finite_beta_prod` | 1.000000 (0.00038) | 1.000000 (0.00080) | 0.999999 (0.00121) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_2T_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00002) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_2T_s401` | `finite_beta_prod` | 1.000000 (0.00023) | 0.999999 (0.00109) | 0.999999 (0.00132) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_2T_s401` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00003) | 1.000000 (0.00002) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_2T_s401` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00091) | 1.000000 (0.00066) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_2T_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_S_4_s401` | `finite_beta_prod` | 1.000000 (0.00049) | 1.000000 (0.00082) | 0.999999 (0.00116) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_S_4_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.000000 (0.00004) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_S_4_s401` | `finite_beta_prod` | 1.000000 (0.00023) | 1.000000 (0.00040) | 0.999999 (0.00142) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_S_4_s401` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00007) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_S_4_s401` | `finite_beta_prod` | 1.000000 (0.00027) | 0.999999 (0.00145) | 1.000000 (0.00079) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_S_4_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00006) | 1.000000 (0.00005) | PASS |
| `SU2_ch4` | `ff` | `adapted_ff_E_plus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `U2_ch4` | `ff` | `adapted_ff_E_plus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_E_plus_s401` | `ff_exact` | 1.000000 (0.00000) | -0.000000 (1.00000) | 0.000000 (1.00000) | FAIL |
| `SU2_ch4` | `ff` | `adapted_ff_E_minus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |
| `U2_ch4` | `ff` | `adapted_ff_E_minus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_E_minus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ff` | `adapted_ff_2T_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO3pad1_ch4` | `ff` | `adapted_ff_2T_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_2T_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ff` | `adapted_ff_S_4_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO3pad1_ch4` | `ff` | `adapted_ff_S_4_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_S_4_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |

## 8. Preregistration Lock & SHA-256 Provenance Digests (`hashlib.sha256`)

- **Preregistration locked (UTC):** `2026-11-27T04:03:47Z` (`3s` before fresh start; locally self-attested)
- **Fresh cohort (UTC):** `2026-11-27T04:03:50Z` to `2026-11-27T05:23:19Z` (`4769.0s`, `sys.flags.optimize = 0`)
- **Environment:** Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`
- **Pinned archive verification:** `PREREG_LOCK.json` and `results_jcontrols.json` bit-identical to Round-1 locked digests; regenerated `quasigroup_24` `table_sha256` (`480f5f99d4fda47985097da3e78e6040c6d5a57d502f87e46acc370a42183ab0`) matches `results_jcontrols.json` bit-for-bit.

```text
e6bb7d326f9fe57e7575d2f21d697052061c201af7991bdcbc7723fc046e67bb  jcontrols_tasks.py
4ebfaced7ede011ed94875340fcd9d1f81e01ebce743b250be47b9708840f9a1  jcontrols_engine.py
1293b4b31601d8c774343e0a983f666c86fcd8a6c5b29d7e08a7d1c592f2164b  dev_sweep_jcontrols.py
eb30c2f8df7f121f589a6996559248cf9094d6721a38b96359b012ba125ed025  run_jcontrols.py
73ab1e481021f1b6d0dae1937070353dea9ad438aeb5d01afc3f7d3c1b43564e  dev_sweep_jcontrols.json
3146b33fe0c3d4c22d50db6e6c222ec06441b7698e07659249e923c03c39f79e  PREREG_LOCK.json
1020ad2e91aa66cf249b25cb69b876fde2950db7c25025eff17365a20ab9e3e6  results_jcontrols.json
f04d991a1a49b1d0853f7ac5dd9e64e5790560f97160c2a777fb03488fc25ed6  audit_extract.json
193b315951fa4b46a3e7937b034a022ddd83f325e32ec57b33be8e0a91289bb2  generate_report.py
```
