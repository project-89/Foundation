# Wave 4 Track 4F (`d406_octahedral_2T_vs_S4`): Matched-Order-24 3-Diamond Double-Group Universal-Cover Falsifier (`2T ≅ SL(2,3)` vs `S_4 ≅ O`)

> **Provenance & Scope:** All analyses study a classical energy-based coupled-oscillator dynamical system whose compact Lie-group transport couplings (`SU(2)`, `SO(3)`, `SO(4)`, `U(1)`) are adapted by **pure supervised target-nudged two-phase symmetric Equilibrium Propagation (EP)** (`600` full-batch sweeps; zero unused dead code). Every table, statistic, p-value, CI, and reconciliation check below is generated programmatically by unlocked `generate_report.py` from the locked artifacts (`dev_sweep_oct24.json`, `PREREG_LOCK.json`, `results_oct24.json`) and algebraic verifications in `oct24_group_tasks.py`. `PREREG_LOCK.json` was created locally (`4s` before fresh run start, externally anchored from commit time forward) and verified bit-for-bit at both start and end of `--run-fresh`.

## Executive Verdict, Promotable Claim, & Required Qualifications

**Verdict:** **Preregistered criterion met (4/4 Holm). Universal-cover `SU(2)` vs `SO(3)` topological double dissociation on `2T` vs `S_4`. A true full double-dissociation crossover occurs on element accuracy: `SU2_ch4 > SO3_ch4` on `2T` (`+0.174`, exact `p = 0.00201416`) AND `SO3_ch4 > SU2_ch4` on `S_4` (`+0.569`, Holm `p = 0.000244141`).**

*Pre-run lock verdict rule (`PREREG_LOCK.json`, verbatim):* `UNIVERSAL-COVER DOUBLE DISSOCIATION CONFIRMED if OC1, OC2, OC3, and OC4 ALL reject at Holm alpha=0.05 in the predicted positive direction (SU2_ch4 vs SO3_ch4 crossover on 2T vs S_4, SU2_ch4 > SO3_ch4 on 2T spinor sign-given-coset testing LT-116 Center Symmetry Obstruction, SO3_ch4 > SU2_ch4 on S_4 bosonic held-out accuracy establishing a full crossover, AND positive control SO4_ch4 > abelian U1_ch8 across both 2T and S_4); PARTIAL SUPPORT if a proper subset of OC1-OC4 rejects in the predicted direction; FALSIFIED if zero of OC1-OC4 reject in the predicted direction (or if any rejects significantly in the opposite direction).`

*Comparator matching scope:* `SU2_ch4` and `SO3_ch4` match the Lie algebra (`su(2) ≅ so(3)`), Lie dimension (`12` total; `3` per channel), and maximal torus rank (`4` total; `1` per channel) **identically**, differing in global topology (`π1(SO(3)) = Z_2`) AND minimal faithful real representation dimension (`SU2_ch4` acts on `ℝ^16`, `W = 384`, `960` params; `SO3_ch4` acts on `ℝ^12`, `W = 288`, `768` params). Note that `SO3_ch4` has *fewer* readout parameters (`288` vs `384`) yet still dominates `SU2_ch4` on `S_4`, ruling out a simple readout-capacity explanation. `SO4_ch4` (`D_T2 = 16`, `W = 384`) and `U1_ch8` (`D_T2 = 16`, `W = 384`) match `SU2_ch4` on state width `D_T2 = 16`.

Across `n = 15` brand-new fresh seeds (`381–395`, disjoint from `326–375`), comparing the universal-cover pair `SU(2)` vs `SO(3)` (identical Lie algebra `su(2) ≅ so(3)`, Lie dim `12`, rank `4`, differing ONLY by `π1(SO(3)) = Z_2`) on the matched-order-24 pair `2T` vs `S_4`: (1) **Universal-cover element-accuracy crossover (`OC1`)**: `mean = +0.7435` (`t95 [0.6393, 0.8477]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, Holm `p = 0.000244141`); (2) **`2T` spinor `sign-given-coset` (`OC2`, LT-116 Center Symmetry Obstruction)**: `mean = +0.1918` (`t95 [0.1016, 0.2821]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`); (3) **`S_4` bosonic arm (`OC3`, `SO3_ch4 - SU2_ch4`)**: `mean = +0.5694` (`t95 [0.4940, 0.6449]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`); (4) **Positive vs Abelian width-matched control (`OC4`, `SO4_ch4` vs `U1_ch8`)**: `mean = +0.5668` (`t95 [0.5136, 0.6200]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`). The same directions hold on `1-orient` — a secondary stratum of the same 15-seed cohort (k = 12: 288 held-out / 288 train; not an independent replication; stratum differences confound orientation-witnessing with training-set size) (`OC1_1or = +0.9183`, `OC2_1or = +0.1984`, `OC3_1or = +0.6921`, `OC4_1or = +0.5381`, all BH `q <= 1.1e-03`). Non-Latin `random_24` leak detectors sit at chance (`0.0361–0.0423` vs `0.04167`, min `p = 0.0996094`).

### Promotable Claim (`d406_octahedral_2T_vs_S4`)

> A classical coupled-oscillator dynamical system with compact Lie-group transports, adapted by pure supervised target-nudged two-phase symmetric Equilibrium Propagation (`600` full-batch sweeps), was tested on held-out Cayley-table cells of the matched-order-24 pair `2T ≅ SL(2,3)` (binary tetrahedral spinor group, unique central involution `z = -1`, embeds faithfully in `SU(2)` but NOT `SO(3)`) and `S_4 ≅ O` (octahedral bosonic group, trivial center, `9` involutions, embeds faithfully in `SO(3)` but admits ZERO non-abelian `SU(2)` homomorphism). Across `n = 15` fresh seeds (`381–395`, local self-attested lock), `4/4` preregistered Holm contrasts rejected in the predicted direction:
> - **OC1** (Universal-cover `SU2_ch4` vs `SO3_ch4` crossover on `2T` vs `S_4`): `+0.744` `[0.639, 0.848]`, `15/15` seeds (`Holm p = 0.000244141`); a full crossover (`SU2 > SO3` on `2T`: `0.890` vs `0.716`, `+0.174`, `12/15`; `SO3 > SU2` on `S_4`: `0.952` vs `0.382`, `+0.569`, `15/15`).
> - **OC2** (`2T` spinor `sign-given-coset`, LT-116 Center Symmetry Obstruction): `+0.192` `[0.102, 0.282]`, `15/15` seeds (`Holm p = 0.000244141`). `SO3_ch4` recovers the `2T/Z ≅ A_4` coset at `0.898` yet loses the central spinor sign (`sgc = 0.808` vs `SU2_ch4` `1.000`; `z`-partner errors `18.2%` vs `0.0%`).
> - **OC3** (`S_4` bosonic arm `SO3_ch4 - SU2_ch4`): `+0.569` `[0.494, 0.645]`, `15/15` seeds (`Holm p = 0.000244141`).
> - **OC4** (Width-matched positive `SO4_ch4` vs abelian `U1_ch8` control): `+0.567` `[0.514, 0.620]`, `15/15` seeds (`Holm p = 0.000244141`).
> Joint same-channel homomorphism diagnostics confirm exact geometric mechanism: `SU2_ch4` discovers a faithful `2T` spinor lift (`opt < 0.25 & z_trace < -0.50`) in `12/15` seeds (`0/15` on `S_4`), `SO3_ch4` discovers a faithful `S_4` octahedral lift (`opt < 0.25 & v4_dev > 0.50`) in `13/15` seeds (`0/15` faithful on `2T`, instead landing on a non-abelian `A_4` quotient homomorphism `z -> +I` in `15/15` seeds!), and width-matched positive control `SO4_ch4` discovers faithful lifts on BOTH `2T` (`15/15`) and `S_4` (`12/15`).

### Required Qualifications

1. **Comparator geometry:** `SU2_ch4` and `SO3_ch4` match the Lie algebra (`su(2) ≅ so(3)`), Lie dimension (`12` total; `3` per channel), and maximal torus rank (`4` total; `1` per channel) **identically**, differing in global topology (`π1(SO(3)) = Z_2`) AND minimal faithful real representation dimension (`SU2_ch4` acts on `ℝ^16`, `W = 384`, `960` params; `SO3_ch4` acts on `ℝ^12`, `W = 288`, `768` params). Note that `SO3_ch4` has *fewer* readout parameters (`288` vs `384`) yet still dominates `SU2_ch4` on `S_4`, ruling out a simple readout-capacity explanation. `SO4_ch4` (`D_T2 = 16`, `W = 384`) and `U1_ch8` (`D_T2 = 16`, `W = 384`) match `SU2_ch4` on state width `D_T2 = 16`.
2. **Group-level structural differences beyond `π1`:** `2T` and `S_4` have matched order `24`, but are non-isomorphic groups with distinct element-order distributions (`1` vs `9` involutions; `144` vs `1296` intercalates; `204` vs `228` unordered NC pairs; `2T` has non-trivial center `Z = Z_2` while `S_4` is centerless). The falsification rests on the **double-dissociation crossover** (each arm excels on the group that faithfully embeds in it and degrades on the obstructed group), NOT a single-group main effect.
3. **Dev calibration & grid edges:** Hyperparameters were selected symmetrically on dev seeds `101–102` (`0/4` arms sit on a grid edge across `lr_W, lr_op, wd_W`).
4. **Self-attested provenance:** `PREREG_LOCK.json` is local (`4s` before fresh start) and externally anchored only at commit time; `generate_report.py` is unlocked.
5. **Secondary `1-orient` stratum & scope:** `1-orient` (`k = 12`: `288` held-out / `288` train) is a secondary stratum of the same 15-seed cohort (confounding orientation-witnessing with training-set size). Scope is one coupled-oscillator architecture, pure target-nudged EP, order `24`, `600` sweeps.
6. **Single finite-`beta` gradcheck excursion on abelian control:** `12/12` `ideal` gradchecks and `18/18` rows across all three non-abelian arms (`SU2_ch4`, `SO3_ch4`, `SO4_ch4`) pass cleanly (`cos >= 0.999995`, `rel_err <= 0.00331`). One `finite_beta_prod` row on the abelian negative control exceeds the `0.015` threshold (`U1_ch8` `adapted_2T_wit_s381` `finite_beta_prod` (`min_cos=0.999822`, `max_rel=0.01892`)), while its paired `ideal` check passes (`cos = 1.000000`, `rel_err <= 0.00038`), confirming exact EP gradients with modest finite-`beta`/tolerance curvature on the frustrated abelian control.

## 1. Group Algebra (`2T` vs `S_4`), Topological Obstructions (`LT-45` / `LT-116`), & Balanced MILP Splits

| Group | Order | Center `Z` | `ord(G')` | Conj. Classes | Irrep Degrees | Element Orders (`1/2/3/4/6`) | Unord NC (`z`-Anti) | Intercalates | Faithful Embeddings (`SU2 / SO3 / SO4 / U1`) |
|---|---:|---|---:|---:|---|---|---:|---:|---|
| `2T` | 24 | `[0, 12]` | 8 | 7 | `1^3, 2^3, 3^1` | `1/1/8/6/8` | `204 (12)` | 144 | `YES / no / YES / no` |
| `S_4` | 24 | `[0]` | 12 | 5 | `1^2, 2^1, 3^2` | `1/9/8/6/0` | `228 (0)` | 1296 | `no / YES / YES / no` |

**Latin-Square Baselines & Split Mask Diversity (Exact Balanced HiGHS MILP Splits, Seeds `381–395`):** *Replication note:* replay archived `mask_hex` strings in `results_oct24.json` rather than re-solving MILPs.

| Group | Stratum | Unique Masks | Train / Held-Out | `rev_nc` Held Out | Latin Forced Acc | Latin Uniform Cand Acc |
|---|---|---:|---|---:|---:|---:|
| `2T` | `witnessed` | 15/15 | 360 / 216 (k=9) | 136/204 | 0.0321 | 0.3329 |
| `2T` | `1-orient` | 15/15 | 288 / 288 (k=12) | 204/204 | 0.0002 | 0.1756 |
| `S_4` | `witnessed` | 15/15 | 360 / 216 (k=9) | 152/228 | 0.0259 | 0.3295 |
| `S_4` | `1-orient` | 15/15 | 288 / 288 (k=12) | 228/228 | 0.0000 | 0.1741 |

## 2. Lie-Group Arm Geometry, Parameter Counts, & Symmetric Dev Sweep (`101–102`)

**Dev Selection Disclosure:** All `4` arms were calibrated symmetrically on dev seeds `101–102` using the 8-config bracketed grid (tie-break: `(mean_ho, mean_tr, -total_cap_hits, -cfg_idx) descending`; gradcheck gate `min_cos >= 0.9999`, `max_rel <= 0.015` — identical in code, docstrings, and metadata). Grid-edge audit (checking `lr_W`, `lr_op`, AND `wd_W`): **`0/4` arms sit on a grid edge**.

| Arm | Transport | `n_ch` | `d_ch` | State `D_T2` | Lie Dim (`R`) | Torus Rank | `gram_R` | `W` Params | Total Params | Dev Selected Config (`lr_W, lr_op, wd_W`) | Grid Edge (incl. `wd_W`) | Dev `2T` / `S_4` `ho_acc` | Dev101 `min_cos` (`max_rel`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `SU2_ch4` | `SU2` | 4 | 4 | 16 | 12 | 4 | 4.0 | 384 | 960 | cfg 4 (`0.32, 13.0, 0.014`) | `interior` | 0.914 / 0.454 | 1.00000 (0.0019) |
| `SO3_ch4` | `SO3` | 4 | 3 | 12 | 12 | 4 | 1.0 | 288 | 768 | cfg 3 (`0.55, 14.0, 0.016`) | `interior` | 0.762 / 0.981 | 1.00000 (0.0018) |
| `SO4_ch4` | `SO4` | 4 | 4 | 16 | 24 | 8 | 1.0 | 384 | 1248 | cfg 4 (`0.32, 13.0, 0.014`) | `interior` | 1.000 / 0.995 | 1.00000 (0.0017) |
| `U1_ch8` | `U1` | 8 | 2 | 16 | 8 | 8 | 2.0 | 384 | 768 | cfg 6 (`0.45, 17.0, 0.018`) | `interior` | 0.549 / 0.366 | 0.99996 (0.0088) |

### 2B. Dev (`101–102`) vs Fresh (`381–395`) Witnessed Calibration Check

| Arm | Selected Cfg | Dev `2T` `ho` | Fresh `2T` `ho` `[t95]` | `Fresh - Dev (2T)` | Dev `S_4` `ho` | Fresh `S_4` `ho` `[t95]` | `Fresh - Dev (S_4)` |
|---|---:|---:|---|---:|---:|---|---:|
| `SU2_ch4` | 4 | 0.914 | 0.890 [0.817, 0.963] | -0.024 | 0.454 | 0.382 [0.329, 0.436] | -0.071 |
| `SO3_ch4` | 3 | 0.762 | 0.716 [0.643, 0.789] | -0.046 | 0.981 | 0.952 [0.920, 0.983] | -0.030 |
| `SO4_ch4` | 4 | 1.000 | 0.996 [0.989, 1.003] | -0.004 | 0.995 | 0.964 [0.938, 0.989] | -0.032 |
| `U1_ch8` | 6 | 0.549 | 0.534 [0.463, 0.605] | -0.015 | 0.366 | 0.292 [0.247, 0.337] | -0.074 |

## 3. Pre-Registered Primary Holm-Bonferroni Family (`OC1–OC4`, `n = 15` Fresh Seeds `381–395`)

| ID | Contrast (Locked Keys Unchanged) | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` (Two-Sided) | Reject `0.05` |
|---|---|---:|---|---|---|---:|---:|---|
| **OC1** | Universal-cover (`su(2) ≅ so(3)`, 4-channel total Lie dim `12`, rank `4`) witnessed elem acc crossover: `(SU2_ch4 - SO3_ch4)_{2T} - (SU2_ch4 - SO3_ch4)_{S_4}` | +0.7435 +/- 0.1882 | [0.6393, 0.8477] | +0.7269 [0.6296, 0.8542] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **OC2** | 2T spinor `sign-given-coset` (LT-116 Center Symmetry Obstruction): `sgc(SU2_ch4, 2T) - sgc(SO3_ch4, 2T)` on witnessed | +0.1918 +/- 0.1630 | [0.1016, 0.2821] | +0.1520 [0.0925, 0.2257] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **OC3** | S_4 bosonic arm witnessed elem acc: `ho_acc(SO3_ch4, S_4) - ho_acc(SU2_ch4, S_4)` | +0.5694 +/- 0.1362 | [0.4940, 0.6449] | +0.5694 [0.5046, 0.6667] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **OC4** | Positive vs Abelian width-matched control (`D_T2=16`) mean witnessed acc across BOTH groups: `0.5*(2T + S_4)(SO4_ch4) - 0.5*(2T + S_4)(U1_ch8)` | +0.5668 +/- 0.0961 | [0.5136, 0.6200] | +0.5856 [0.4896, 0.6343] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

### 3B. Post-Hoc Descriptive Sensitivity & Leave-One-Seed-Out (LOO) Robustness for `OC1–OC4`

| ID | Exact Tie-Perm `p` (Primary) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` | Paired-`t` `p` | Worst LOO Tie-Perm `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---:|---|
| **OC1** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 3.90128e-10 | 0.00012207 (`any of all 15 seeds`) |
| **OC2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000653311 | 0.000446715 | 0.00012207 (`any of all 15 seeds`) |
| **OC3** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000646749 | 1.84713e-10 | 0.00012207 (`any of all 15 seeds`) |
| **OC4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000653311 | 1.75949e-12 | 0.00012207 (`any of all 15 seeds`) |

## 4. Pre-Specified Secondary Contrasts (Substantive BH-FDR; `random_24` Split Out)

*Note on dependence & `1-orient` stratum:* The locked BH-FDR family includes arithmetic identities (`gengap = train - ho`) and indicator contrasts. All `1-orient` rows come from a secondary stratum of the same 15-seed cohort (k = 12: 288 held-out / 288 train; not an independent replication).

| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q` |
|---|---:|---|---|---:|---:|
| `1or_UniversalCover_SU2_vs_SO3_ho_crossover` | +0.9183 +/- 0.2885 | [0.7585, 1.0781] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `1or_2T_Spinor_SU2_vs_SO3_sgc` | +0.1984 +/- 0.1741 | [0.1019, 0.2948] | 14/1/0 | 0.000854492 | 0.00106812 |
| `1or_S4_Bosonic_SO3_vs_SU2_ho` | +0.6921 +/- 0.1422 | [0.6134, 0.7709] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `1or_PositiveControl_SO4_vs_U1_mean_ho` | +0.5381 +/- 0.1342 | [0.4638, 0.6124] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `arm_2T_wit_SU2_vs_SO3_ho` | +0.1741 +/- 0.1789 | [0.0750, 0.2731] | 12/3/0 | 0.00201416 | 0.00239781 |
| `arm_2T_1or_SU2_vs_SO3_ho` | +0.2262 +/- 0.1951 | [0.1181, 0.3342] | 14/1/0 | 0.000183105 | 0.000269273 |
| `wit_2T_coset_SU2_vs_SO3` | -0.0077 +/- 0.1581 | [-0.0953, 0.0798] | 7/8/0 | 1 | 1 |
| `1or_2T_coset_SU2_vs_SO3` | +0.0528 +/- 0.2478 | [-0.0845, 0.1900] | 7/7/1 | 0.501587 | 0.522486 |
| `wit_2T_z_partner_SO3_vs_SU2` | +0.1818 +/- 0.1668 | [0.0894, 0.2742] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `1or_2T_z_partner_SO3_vs_SU2` | +0.1734 +/- 0.1450 | [0.0931, 0.2537] | 14/1/0 | 0.000549316 | 0.000722785 |
| `wit_SO4_vs_SO3_2T_ho` | +0.2799 +/- 0.1315 | [0.2071, 0.3527] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `wit_SO4_vs_SU2_S4_ho` | +0.5812 +/- 0.1157 | [0.5171, 0.6453] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `wit_SO4_vs_U1_2T_ho` | +0.4620 +/- 0.1354 | [0.3870, 0.5370] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `wit_SO4_vs_U1_S4_ho` | +0.6716 +/- 0.0984 | [0.6171, 0.7261] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `wit_SU2_vs_U1_S4_ho` | +0.0904 +/- 0.0884 | [0.0415, 0.1394] | 12/3/0 | 0.00366211 | 0.00416149 |
| `wit_SO3_vs_U1_2T_ho` | +0.1821 +/- 0.2137 | [0.0637, 0.3005] | 12/3/0 | 0.00872803 | 0.00948699 |
| `train_OC1_SU2_vs_SO3_wit_crossover` | +0.1820 +/- 0.1209 | [0.1151, 0.2490] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `gengap_OC1_SU2_vs_SO3_wit_crossover` | -0.5615 +/- 0.1506 | [-0.6449, -0.4781] | 0/15/0 | 6.10352e-05 | 0.000108991 |
| `train_OC1_SU2_vs_SO3_1or_crossover` | +0.1451 +/- 0.0483 | [0.1184, 0.1719] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `gengap_OC1_SU2_vs_SO3_1or_crossover` | -0.7731 +/- 0.2744 | [-0.9251, -0.6212] | 0/15/0 | 6.10352e-05 | 0.000108991 |
| `faithful_hom_lift_OC1_SU2_vs_SO3_wit_crossover` | +1.6667 +/- 0.4880 | [1.3964, 1.9369] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `nonab_quotient_hom_2T_SO3_vs_SU2_wit` | +1.0000 +/- 0.0000 | [1.0000, 1.0000] | 15/0/0 | 6.10352e-05 | 0.000108991 |
| `1or_za_comm_2T_SO3_vs_SU2` | +0.1944 +/- 0.1657 | [0.1027, 0.2862] | 14/0/1 | 0.00012207 | 0.000203451 |
| `1or_nc_comm_S4_SU2_vs_SO3` | +0.0365 +/- 0.0283 | [0.0209, 0.0522] | 13/2/0 | 0.000488281 | 0.000678168 |
| `c1_ff_1or_za_2T_SO3_vs_SU2` | +0.7651 +/- 0.4253 | [0.5296, 1.0006] | 14/1/0 | 0.000183105 | 0.000269273 |

### 4B. Training-Accuracy & Generalization-Gap (`train_acc - ho_acc`) Decomposition (Gap Share Is Post-Hoc Descriptive)

| Stratum | Held-Out Crossover | Train Crossover `[t95]` | Train `p` | Gen-Gap Crossover `[t95]` | Gen-Gap `p` | Gap Share (Post-Hoc) |
|---|---:|---|---:|---|---:|---:|
| `UniversalCover_SU2_vs_SO3_witnessed` | +0.7435 | +0.1820 [0.115, 0.249] | 6.10352e-05 | -0.5615 [-0.645, -0.478] | 6.10352e-05 | 75.5% |
| `UniversalCover_SU2_vs_SO3_1-orient` | +0.9183 | +0.1451 [0.118, 0.172] | 6.10352e-05 | -0.7731 [-0.925, -0.621] | 6.10352e-05 | 84.2% |

## 5. Complete `Group x Stratum x Arm` Performance Breakdown (`n = 15` Fresh Seeds)

| Group | Stratum | Arm | Train Acc | Held-Out Acc `[t95]` | Coset (`2T/Z ≅ A_4`) Acc `[t95]` | `sign-given-coset` (Pooled) | `z`-Partner Errs | NC `comm_rate` (`swap_rate`) | `z`-Anti `comm_rate` |
|---|---|---|---:|---|---|---:|---:|---:|---:|
| `2T` | `witnessed` | `SU2_ch4` | 0.993 | 0.890 [0.817, 0.963] | 0.890 [0.817, 0.963] | 1.000 (2884/2884) | 0/3240 (0.000) | 0.005 (0.004) | 0.000 |
| `2T` | `witnessed` | `SO3_ch4` | 0.910 | 0.716 [0.643, 0.789] | 0.898 [0.838, 0.958] | 0.798 (2320/2909) | 589/3240 (0.182) | 0.024 (0.020) | 0.228 |
| `2T` | `witnessed` | `SO4_ch4` | 1.000 | 0.996 [0.989, 1.003] | 0.996 [0.989, 1.003] | 1.000 (3227/3227) | 0/3240 (0.000) | 0.000 (0.000) | 0.000 |
| `2T` | `witnessed` | `U1_ch8` | 0.883 | 0.534 [0.463, 0.605] | 0.557 [0.483, 0.631] | 0.958 (1730/1805) | 75/3240 (0.023) | 0.028 (0.018) | 0.007 |
| `2T` | `1-orient` | `SU2_ch4` | 0.991 | 0.796 [0.712, 0.879] | 0.801 [0.726, 0.876] | 0.993 (3437/3460) | 23/4320 (0.005) | 0.020 (0.020) | 0.000 |
| `2T` | `1-orient` | `SO3_ch4` | 0.924 | 0.569 [0.456, 0.683] | 0.748 [0.592, 0.904] | 0.761 (2460/3232) | 772/4320 (0.179) | 0.025 (0.025) | 0.194 |
| `2T` | `1-orient` | `SO4_ch4` | 0.981 | 0.749 [0.612, 0.887] | 0.923 [0.855, 0.991] | 0.812 (3236/3986) | 750/4320 (0.174) | 0.015 (0.015) | 0.156 |
| `2T` | `1-orient` | `U1_ch8` | 0.913 | 0.381 [0.306, 0.455] | 0.426 [0.349, 0.503] | 0.894 (1644/1839) | 195/4320 (0.045) | 0.070 (0.063) | 0.044 |
| `S_4` | `witnessed` | `SU2_ch4` | 0.893 | 0.382 [0.329, 0.436] | n/a | n/a | n/a | 0.031 (0.022) | n/a |
| `S_4` | `witnessed` | `SO3_ch4` | 0.993 | 0.952 [0.920, 0.983] | n/a | n/a | n/a | 0.006 (0.005) | n/a |
| `S_4` | `witnessed` | `SO4_ch4` | 1.000 | 0.964 [0.938, 0.989] | n/a | n/a | n/a | 0.001 (0.001) | n/a |
| `S_4` | `witnessed` | `U1_ch8` | 0.822 | 0.292 [0.247, 0.337] | n/a | n/a | n/a | 0.049 (0.043) | n/a |
| `S_4` | `1-orient` | `SU2_ch4` | 0.909 | 0.169 [0.124, 0.213] | n/a | n/a | n/a | 0.049 (0.045) | n/a |
| `S_4` | `1-orient` | `SO3_ch4` | 0.986 | 0.861 [0.778, 0.943] | n/a | n/a | n/a | 0.012 (0.011) | n/a |
| `S_4` | `1-orient` | `SO4_ch4` | 1.000 | 0.895 [0.847, 0.943] | n/a | n/a | n/a | 0.006 (0.006) | n/a |
| `S_4` | `1-orient` | `U1_ch8` | 0.857 | 0.188 [0.168, 0.207] | n/a | n/a | n/a | 0.052 (0.049) | n/a |

## 6. Joint Same-Channel Homomorphism Diagnostics (Faithful Lifts & Quotients) & `C1` Antipodality

All faithfulness and quotient diagnostics are evaluated jointly on the **EXACT SAME channel `c`** per seed: on `2T`, **Faithful Lift** = `opt_res < 0.25 & z_trace < -0.50` (`z -> -I`), **Non-Abelian `A_4` Quotient Hom** = `opt_res < 0.25 & z_trace > +0.50 & comm_norm > 0.50` (`z -> +I`, LT-116 obstruction signature!); on `S_4`, **Faithful Lift** = `opt_res < 0.25 & v4_dev_norm > 0.50` (`ker = {e}` since `V_4` is the unique minimal normal subgroup of `S_4`), **Quotient Hom** = `opt_res < 0.25 & v4_dev_norm <= 0.50`.

| Group | Stratum | Arm | `z`-Anti / NC `ff_cos` | Opt-Gauge Anti Res (All-Ch / Best-Ch) | Best-Ch Witness (`z_trace` on `2T`; `v4_dev` on `S_4`) | Best-Ch `comm_norm` | Faithful Lifts (Same-Ch) | Quotient Homs (All / Non-Abelian) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `2T` | `witnessed` | `SU2_ch4` | -0.182 | 0.657 / 0.189 | -0.734 | 1.928 | 12/15 | 0/15 (0/15) |
| `2T` | `witnessed` | `SO3_ch4` | +0.541 | 0.474 / 0.078 | +0.998 | 1.557 | 0/15 | 15/15 (15/15) |
| `2T` | `witnessed` | `SO4_ch4` | +0.222 | 0.237 / 0.079 | -0.200 | 2.013 | 15/15 | 14/15 (14/15) |
| `2T` | `witnessed` | `U1_ch8` | +0.081 | 0.856 / 0.388 | +0.314 | 0.000 | 0/15 | 8/15 (0/15) |
| `2T` | `1-orient` | `SU2_ch4` | -0.329 | 0.664 / 0.146 | -0.869 | 2.025 | 14/15 | 0/15 (0/15) |
| `2T` | `1-orient` | `SO3_ch4` | +0.437 | 0.597 / 0.202 | +0.827 | 1.773 | 0/15 | 13/15 (13/15) |
| `2T` | `1-orient` | `SO4_ch4` | +0.462 | 0.502 / 0.189 | +0.176 | 2.053 | 8/15 | 11/15 (11/15) |
| `2T` | `1-orient` | `U1_ch8` | +0.124 | 0.844 / 0.194 | +0.992 | 0.000 | 0/15 | 12/15 (0/15) |
| `S_4` | `witnessed` | `SU2_ch4` | +0.071 | 0.929 / 0.861 | 0.329 | 1.120 | 0/15 | 0/15 (0/15) |
| `S_4` | `witnessed` | `SO3_ch4` | +0.081 | 0.453 / 0.071 | 1.208 | 1.858 | 13/15 | 10/15 (10/15) |
| `S_4` | `witnessed` | `SO4_ch4` | +0.057 | 0.415 / 0.150 | 1.413 | 2.101 | 12/15 | 0/15 (0/15) |
| `S_4` | `witnessed` | `U1_ch8` | +0.143 | 0.895 / 0.603 | 0.145 | 0.000 | 0/15 | 0/15 (0/15) |
| `S_4` | `1-orient` | `SU2_ch4` | +0.050 | 0.958 / 0.907 | 0.446 | 1.340 | 0/15 | 0/15 (0/15) |
| `S_4` | `1-orient` | `SO3_ch4` | +0.114 | 0.495 / 0.149 | 0.937 | 1.735 | 11/15 | 10/15 (10/15) |
| `S_4` | `1-orient` | `SO4_ch4` | +0.077 | 0.516 / 0.192 | 1.151 | 1.977 | 10/15 | 3/15 (3/15) |
| `S_4` | `1-orient` | `U1_ch8` | +0.096 | 0.927 / 0.703 | 0.137 | 0.000 | 0/15 | 0/15 (0/15) |

### 6B. Mechanistic Notes on Obstruction Signatures

- **Why `SO3_ch4` on `2T` achieves `sgc ≈ 0.81` rather than `0.50`:** `SO3_ch4` discovers the exact non-abelian `2T/Z ≅ A_4` quotient homomorphism (`z -> +I`, `opt_res = 0.078`, `z_trace = +0.998`) in **`15/15` witnessed seeds** (recovering `A_4` cosets at `0.898`, statistically indistinguishable from `SU2_ch4`'s `0.890`, `p = 1`). While the transport operator `R(h) ∈ SO(3)` cannot distinguish `h` from `z·h`, the unconstrained input vectors `U(g) ∈ (S^2)^4` can still encode the sign of the *left* factor `g`, lifting `sign-given-coset` above `0.50` while still producing `18.2%` `z`-partner errors (vs `0.0%` for `SU2_ch4` and `SO4_ch4`).
- **Why `SU2_ch4` collapses completely on `S_4`:** Because every homomorphism `S_4 -> SU(2)` kills `A_4` (and `V_4`) and factors through `sgn: S_4 -> {+I, -I}`, `SU2_ch4` finds `0/15` faithful lifts and `0/15` quotient homomorphisms (`best_ch_opt_res = 0.861` wit / `0.907` 1-or), collapsing to `ho_acc = 0.382` (`wit`) and `0.169` (`1-orient`, below the `0.174` Latin-uniform baseline!).
- **Multi-channel specialization in `SO4_ch4` (`1-orient` `2T`):** Because `SO(4)` contains BOTH `SU(2)` (spinor) and `SO(3)` (bosonic `A_4` quotient), on `witnessed` `2T` `SO4_ch4` discovers faithful lifts in `15/15` seeds (`ho = 0.996`, `sgc = 1.000`). On the harder `1-orient` `2T` stratum (zero two-orientation NC witnesses), `SO4_ch4` finds faithful lifts in `8/15` seeds and `A_4` quotient channels in `11/15` (`sgc = 0.810`), whereas `SU2_ch4` — which has ONLY the spinor cover and cannot cheat via `A_4 ⊂ SO(3)` — maintains `14/15` faithful lifts and `sgc = 0.993`!

## 7. Separately Reported Non-Latin Random-Table Leak Detectors (`random_24`, Chance = `1/24 = 0.04167`)

| Leak Detector | Chance | Arm | Mean Held-Out `[t95]` | `Delta` vs Chance | Exact Tie-Perm `p` |
|---|---:|---|---:|---:|---:|
| `random_24` | 0.04167 | `SU2_ch4` | 0.0423 [0.0332, 0.0514] | +0.0006 | 0.844727 |
| `random_24` | 0.04167 | `SO3_ch4` | 0.0361 [0.0298, 0.0424] | -0.0056 | 0.0996094 |
| `random_24` | 0.04167 | `SO4_ch4` | 0.0423 [0.0379, 0.0467] | +0.0006 | 0.840332 |
| `random_24` | 0.04167 | `U1_ch8` | 0.0373 [0.0296, 0.0451] | -0.0043 | 0.304138 |

## 8. EP Gradient Fidelity (Init & Adapted, Both `ideal` and `finite_beta_prod` on Both `2T` & `S_4`) & Cap-Hit Breakdown

**Gradcheck & All-300-Episode Manifold / C1 Residual Summary:** `23/24` checked rows satisfy `cos >= 0.9999` and `rel_err <= 0.015` (consistent across code, docstrings, dev filter, and report; observed `min_cos = 0.999822`, `max_rel = 0.01892`; dev winner `max_rel = 0.0088`). Across **ALL `300` fresh episodes**: `max_orth_err = 2.220e-15`, `max_det_err = 2.887e-15`, `min_det_real = 0.999999999999998`, `max_u_norm_err = 3.331e-16`, total cap hits = `0`. Across **ALL `240` C1 diagnostic episodes**: `max_clamped_o0_res = 3.4795442e-07`, `max_free_res = 4.9999856e-07` (`0/240` unconverged vs `EVAL_TOL = 5e-07`).

| Arm | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Max Res | Check |
|---|---|---|---|---|---|---:|---|
| `SU2_ch4` | `init_N24` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | 9.9e-13 | PASS |
| `SU2_ch4` | `init_N24` | `finite_beta_prod` | 1.000000 (0.00039) | 1.000000 (0.00034) | 1.000000 (0.00022) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_2T_wit_s381` | `finite_beta_prod` | 1.000000 (0.00020) | 0.999999 (0.00135) | 1.000000 (0.00046) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_2T_wit_s381` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU2_ch4` | `adapted_S_4_wit_s381` | `finite_beta_prod` | 1.000000 (0.00072) | 1.000000 (0.00076) | 0.999995 (0.00331) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_S_4_wit_s381` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00002) | 1.000000 (0.00007) | 1.0e-12 | PASS |
| `U1_ch8` | `init_N24` | `ideal` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `U1_ch8` | `init_N24` | `finite_beta_prod` | 1.000000 (0.00011) | 1.000000 (0.00030) | 1.000000 (0.00064) | 4.9e-07 | PASS |
| `U1_ch8` | `adapted_2T_wit_s381` | `finite_beta_prod` | 0.999978 (0.00774) | 0.999822 (0.01892) | 0.999959 (0.00904) | 5.0e-07 | FAIL |
| `U1_ch8` | `adapted_2T_wit_s381` | `ideal` | 1.000000 (0.00038) | 1.000000 (0.00017) | 1.000000 (0.00022) | 1.0e-12 | PASS |
| `U1_ch8` | `adapted_S_4_wit_s381` | `finite_beta_prod` | 1.000000 (0.00057) | 0.999998 (0.00204) | 0.999999 (0.00135) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_S_4_wit_s381` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00004) | 1.000000 (0.00002) | 1.0e-12 | PASS |
| `SO3_ch4` | `init_N24` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO3_ch4` | `init_N24` | `finite_beta_prod` | 1.000000 (0.00045) | 1.000000 (0.00026) | 1.000000 (0.00041) | 5.0e-07 | PASS |
| `SO3_ch4` | `adapted_2T_wit_s381` | `finite_beta_prod` | 1.000000 (0.00027) | 0.999999 (0.00101) | 1.000000 (0.00054) | 5.0e-07 | PASS |
| `SO3_ch4` | `adapted_2T_wit_s381` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.0e-12 | PASS |
| `SO3_ch4` | `adapted_S_4_wit_s381` | `finite_beta_prod` | 1.000000 (0.00029) | 0.999999 (0.00166) | 0.999999 (0.00139) | 5.0e-07 | PASS |
| `SO3_ch4` | `adapted_S_4_wit_s381` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO4_ch4` | `init_N24` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO4_ch4` | `init_N24` | `finite_beta_prod` | 1.000000 (0.00026) | 1.000000 (0.00031) | 1.000000 (0.00055) | 4.9e-07 | PASS |
| `SO4_ch4` | `adapted_2T_wit_s381` | `finite_beta_prod` | 1.000000 (0.00036) | 0.999998 (0.00190) | 1.000000 (0.00065) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_2T_wit_s381` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00004) | 1.000000 (0.00005) | 1.0e-12 | PASS |
| `SO4_ch4` | `adapted_S_4_wit_s381` | `finite_beta_prod` | 1.000000 (0.00024) | 1.000000 (0.00066) | 0.999999 (0.00115) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_S_4_wit_s381` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.0e-12 | PASS |

### 8B. Cap-Hit & Evaluation-Residual Breakdown by `Arm x Group x Stratum` (`0/300` Unconverged Eval Episodes vs `EVAL_TOL = 5e-07`)

*Metric note:* `Cap Hits / 100 Sweeps` = `100 * (free_cap_hits + nudge_cap_hits) / total_sweeps`. Per-arm totals: `SU2_ch4` = `0.000`, `SO3_ch4` = `0.000`, `SO4_ch4` = `0.000`, `U1_ch8` = `0.000`. Max eval residual across all `300` fresh episodes = `4.9999900e-07` (counted strictly vs `EVAL_TOL = 5e-07`).

| Arm | Group | Stratum | Sweeps | Free Cap Hits | Nudge Cap Hits | Cap Hits / 100 Sweeps | Max Free/Nudge Res | Unconv Eval (`>=5e-07`) | Max Eval Res |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `SU2_ch4` | `2T` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `2T` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `S_4` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `S_4` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `random_24` | `random_24` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO3_ch4` | `2T` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO3_ch4` | `2T` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO3_ch4` | `S_4` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO3_ch4` | `S_4` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO3_ch4` | `random_24` | `random_24` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `2T` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `2T` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `S_4` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `S_4` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `random_24` | `random_24` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `2T` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `2T` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `S_4` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `S_4` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `random_24` | `random_24` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |

## 9. Preregistration Lock, Replication Note, & External `shasum -a 256` Provenance Digests

- **Preregistration locked at (UTC):** `2026-11-26T21:00:52Z` (local and self-attested; `4s` before fresh run start)
- **Fresh cohort started (UTC):** `2026-11-26T21:00:56Z` | **Finished (UTC):** `2026-11-26T21:35:53Z` (`2097.2s`)
- **Environment:** Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`
- **Replication note:** Independent replicators should replay the archived `mask_hex` split bitmasks in `results_oct24.json` rather than re-solving HiGHS MILPs from scratch.
- **Audit bundle contents:** All 7 locked artifacts (`oct24_group_tasks.py`, `ep_oct24_engine.py`, `dev_sweep_oct24.py`, `run_oct24_falsifier.py`, `dev_sweep_oct24.json`, `PREREG_LOCK.json`, `results_oct24.json`) are hashed below; `audit_extract.json` exports `OC1–OC4` `seed_diffs`, per-seed arrays for all 16 `(group × stratum × arm)` cells and `random_24`, dev stage-1 per-config tables, per-seed obstructed-cell diagnostics, and all-300 manifold/C1 residual maxima.

```text
a56d456a623209ea426c44e9301115bc1f7f481cf0df32befee8158643000d18  oct24_group_tasks.py
54391b2f9903e1b2c7b1485be89291ff04c7495dae49605173683b82baea37dd  ep_oct24_engine.py
c13fe21486272652c10189639839cb5a6328aa99d433220367d4499532938e98  dev_sweep_oct24.py
68f573a2374026f58b24a9b774ddd3fbcc4f16a5983d1f681ca4096091886692  run_oct24_falsifier.py
4469f22063dd8039f42882a5431959e2c302d4a2e79680a45437a4a8d8546a8f  dev_sweep_oct24.json
0e6f2b435e7ef79a3e812d3531dc95db504e2af098d231fb02ff9952fb899211  PREREG_LOCK.json
4af62543d7fe72ec5a2e223060ebdcbb18c77dcfdd3387a7ab6fc6ee8060cd6c  results_oct24.json
4e1a10bd042777407977f94d14f6d932164e8bafaee4313ef51bfdfd0564b16b  audit_extract.json
1be710ffbc5b376c3b4f4c6de2676f56148ad2427103189785e1ea3b95d98386  generate_report.py
```
