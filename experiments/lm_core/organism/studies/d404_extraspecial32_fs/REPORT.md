# Wave 4 Track 4C (`d404_extraspecial32_fs`): Transport-Group × Frobenius–Schur-Type Interaction on the Order-32 Extraspecial Pair (`2^{1+4}_+` vs `2^{1+4}_-`)

> **Provenance & Scope:** All analyses study a classical energy-based coupled-oscillator dynamical system whose compact Lie-group transport couplings (`Sp(2)`, `SO(5)`, `SO(4)`, `SU(4)`, `SU(2)`, `U(1)`) are adapted by **supervised target-nudged two-phase symmetric Equilibrium Propagation (EP)** (`600` full-batch sweeps; note `BinaryRewardOracle` in `es32_group_tasks.py` is unused dead code in the locked files). Every table, statistic, p-value, CI, and reconciliation check below is generated programmatically by unlocked `generate_report.py` from the locked Round-1 artifacts (`dev_sweep_es32.json`, `PREREG_LOCK.json`, `results_es32.json`) and algebraic verifications in `es32_group_tasks.py`. `PREREG_LOCK.json` was local and self-attested (`1s` before fresh run start, externally anchored only from promotion commit time forward) and verified bit-for-bit at both start and end of `--run-fresh`.

## Executive Verdict, Promotable Claim, & Required Qualifications

**Verdict:** **Preregistered criterion met (4/4 Holm). Transport-group × Frobenius–Schur-type interaction on the order-32 extraspecial pair. A full crossover occurs only in the width-matched contrast ES2; ES1 and ES3 are interactions driven by E−, with no E+ advantage for the real-type arm (ES1 on E+: +0.012, p = 0.85).**

*Pre-run lock verdict rule (`PREREG_LOCK.json`, verbatim):* `TRUE FROBENIUS-SCHUR INDICATOR DISSOCIATION CONFIRMED if ES1, ES2, ES3, and ES4 ALL reject at Holm alpha=0.05 in the predicted positive direction (Sp2 > SO5 and Sp2 > SO4 on FS=-1 E_minus relative to FS=+1 E_plus on both element accuracy and sign-given-coset, AND positive control SU4 > abelian U1 across both E_plus and E_minus); PARTIAL SUPPORT if a proper subset of ES1-ES4 rejects in the predicted direction; FALSIFIED if zero of ES1-ES4 reject in the predicted direction (or if any rejects significantly in the opposite direction).`

*Comparator matching scope:* ES1 matches the Lie algebra (sp(2) ≅ so(5); Sp(2) = Spin(5), two-channel total dim 20, rank 4; per channel: dim 10, rank 2) but not the representation: Sp2_ch2 acts on ℝ^16 (W 512, 1600 params), SO5_ch2 on ℝ^10 (W 320, 1216). ES2 matches width (D_T2 = 16) but not Lie dimension or rank (two-channel/four-channel totals: dim 20 vs 24, rank 4 vs 8).

Across `n = 15` fresh seeds (`361–375`), targeting the Frobenius–Schur / squaring-map type `nu_2(chi_4)` (`+1` vs `-1`) on an extraspecial pair where neither `E_+ = 2^{1+4}_+` nor `E_- = 2^{1+4}_-` admits any non-abelian `SU(2)` homomorphism (but see §4C): (1) **Lie-algebra-matched (`sp(2) ≅ so(5)`, two-channel total dim `20`, rank `4`; per channel: dim `10`, rank `2`) interaction (`ES1`)**: `mean = +0.5292` (`t95 [0.3541, 0.7043]`, signs `14/1/0`, exact tie-perm `p = 0.00012207`, Holm `p = 0.000244141`); (2) **Width-matched (`D_T2 = 16`, `W = 512`; two-channel/four-channel totals: dim `20` vs `24`, rank `4` vs `8`) `Sp2_ch2` vs `SO4_ch4` crossover (`ES2`)**: `mean = +0.6156` (`t95 [0.4782, 0.7530]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`); (3) **Width-matched `sign-given-coset` (`z`-antipodal) interaction (`ES3`)**: `mean = +0.3574` (`t95 [0.2571, 0.4577]`, signs `14/1/0`, exact `p = 0.00012207`, Holm `p = 0.000244141`); (4) **Positive vs Abelian control (`ES4`, `SU4_ch2` vs `U1_ch8`)**: `mean = +0.5083` (`t95 [0.4402, 0.5764]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`). The same directions hold on `1-orient` — a secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size (`ES1_1or = +0.5362`, `ES2_1or = +0.7071`, `ES3_1or = +0.3306`, `ES4_1or = +0.5356`). Non-Latin `random_32` leak detectors sit at chance (`0.0276–0.0361` vs `0.03125`, min `p = 0.0753174`).

### Promotable Claim (`d404_extraspecial32_fs`)

> A classical coupled-oscillator dynamical system with compact Lie-group transports, adapted by supervised target-nudged two-phase symmetric Equilibrium Propagation (`600` full-batch sweeps), was tested on held-out Cayley-table cells of `E+ = 2^{1+4}_+` and `E− = 2^{1+4}_-`. The two groups share an identical character table and commutation structure and differ only in the Frobenius–Schur / squaring-map type of their faithful 4-dim irrep (`ν2 = +1` vs `−1`, equivalent to involution count `19` vs `11` and intercalate count `4864` vs `2816`). Across `n = 15` fresh seeds (`361–375`, lock local and self-attested), all four preregistered Holm contrasts rejected in the predicted direction (`Holm p = 2.44e-04` each):
> - **ES2** (width-matched `Sp2_ch2` vs `SO4_ch4`): interaction `+0.616` `[0.478, 0.753]`, `15/15` seeds; a **full crossover** (`SO4` better on `E+` by `0.207`, `0/15`; `Sp2` better on `E−` by `0.408`, `15/15`).
> - **ES1** (Lie-algebra-matched `Sp2_ch2` vs `SO5_ch2`): `+0.529` `[0.354, 0.704]`, `14/15`; driven by `E−` (`+0.541`); no difference on `E+` (`+0.012`, `p = 0.85`).
> - **ES3** (`sign-given-coset` `Sp2_ch2` vs `SO4_ch4`): `+0.357` `[0.257, 0.458]`, `14/15`; driven by `E−`.
> - **ES4** (control `SU4_ch2` vs `U1_ch8`): `+0.508` `[0.440, 0.576]`, `15/15`.
> Same directions hold on the `1-orient` secondary stratum of the same 15-seed cohort (BH `q <= 8.2e-04`). `Sp2_ch2` reached `1.000` held-out on `E−` and learned an approximately faithful homomorphism on one channel in `15/15` seeds (same-channel residual `0.052`, `z`-trace `-0.999`). The real-type arms on `E−`, which admit no faithful homomorphism, used quotient homomorphisms (`z -> +I`) and lost the central sign (`sign-given-coset` `0.56–0.61`; `z`-partner confusions `34–42%` of held-out cells), as representation theory predicts.

### Seven Required Qualifications (Must Accompany Any Citation of `d404_extraspecial32_fs`)

1. **No faithful-embedding claim:** `SU2_ch4` embeds neither group globally yet shows the largest within-arm `E− − E+` difference (`+0.395` wit / `+0.398` 1-or; see §4C). `SO5_ch2` has the `E+` embedding available but learned it in only `1/15` fresh seeds (`wit`); moreover, on dev seed `101`, `SO5_ch2` on `E+` learned the faithful `4 ⊕ 1` lift (residual `0.08–0.14`, `z`-trace `-0.598`) in `6/6` configs yet still scored only `0.64–0.76`, strengthening "not sufficient". The ordering by real/complex/quaternionic commutant type (`§4C`) is post-hoc.
2. **Two cells are unexplained:** `Sp2/E+` (`0.728` wit / `0.593` 1-or) and `SU2/E−` (`0.817` wit / `0.773` 1-or) have no identified mechanism (see §6B).
3. **No contrast matches everything:** ES1 matches the Lie algebra (sp(2) ≅ so(5); Sp(2) = Spin(5), two-channel total dim 20, rank 4; per channel: dim 10, rank 2) but not the representation: Sp2_ch2 acts on ℝ^16 (W 512, 1600 params), SO5_ch2 on ℝ^10 (W 320, 1216). ES2 matches width (D_T2 = 16) but not Lie dimension or rank (two-channel/four-channel totals: dim 20 vs 24, rank 4 vs 8).
4. **FS is not separable from squaring-map invariants here:** `E+` and `E−` share identical character tables, so FS sign (`+1` vs `−1`) is algebraically identical to involution count (`19` vs `11`) and intercalate count = `256 × involution count` (`4864` vs `2816`); claims therefore refer to FS/squaring-map type as a whole.
5. **Dev-informed design & grid edges:** `ES1–ES4` and the `2×` tier were fixed after dev seeds `101–102` already showed the predicted direction, `Sp2/E+` dropped from `0.978` (dev) to `0.728` (fresh, consistent with winner's curse when `E−` is pinned at `1.000`), and `5/6` arms sit on a grid edge (including `wd_W`; see §2B).
6. **Self-attested provenance:** `PREREG_LOCK.json` is local (`1s` before fresh start) and externally anchored only at promotion commit time; `generate_report.py` is unlocked.
7. **Narrow scope:** One coupled-oscillator architecture, one supervised target-nudged EP protocol, order 32, `600` sweeps; `1-orient` is a secondary stratum of the same 15-seed cohort (confounding orientation-witnessing with training-set size).

## 1. Representation Theory, Group Algebra (`E_+` vs `E_-`), & Balanced Splits

> **Embedding & Character-Table Note:** Positive embeddings constructed and checked numerically; non-embeddings follow from the computed invariant-form type plus standard arguments (unique faithful 4-dim irrep; 8-dim realification for `E−`; `D4` witness for `SU(2)`). Crucially, **`E+` and `E−` have identical character tables** (and bit-identical non-commuting masks under the shared coset indexing, balancing transpose shortcuts). Their only distinguishing algebraic invariant is the **FS/squaring-map type**, for which `FS sign (+1 vs -1) ≡ involution count (19 vs 11)`, with `intercalate count = 256 × involution count (4864 vs 2816)`.

| Group | Order | Center `Z = G'` | Quotient `G/Z` | Conj. Classes | Irrep Degrees | Order 1 / 2 / 4 | Non-Comm / `z`-Anti (Unord) | Intercalates | FS `nu_2(chi_4)` | Unique Bilinear Form | Faithful Embeddings (`SO4 / SO5 / Sp2 / SU4 / SU2 / U1`) |
|---|---:|---|---|---:|---|---|---:|---:|---:|---|---|
| `E_plus` | 32 | `[0, 16]` | `Z_2^4 (abelian, order 16)` | 17 | `1^16, 4^1` | `1 / 19 / 12` | `240 / 240` | 4864 | `+1` | `symmetric` | `YES / YES / no / YES / no / no` |
| `E_minus` | 32 | `[0, 16]` | `Z_2^4 (abelian, order 16)` | 17 | `1^16, 4^1` | `1 / 11 / 20` | `240 / 240` | 2816 | `-1` | `skew-symmetric` | `no / no / YES / YES / no / no` |

**Latin-Square Baselines & Split Mask Diversity (Exact Balanced HiGHS MILP Splits, Seeds `361–375`):** `1-orient` is a secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size. *Replication note:* Because HiGHS MILP uses a `5.0s` `time_limit`, fresh MILP solving can be machine-dependent; independent replicators should replay the lossless `mask_hex` strings archived in `results_es32.json` rather than re-solving MILPs.

| Group | Stratum | Unique Masks | Train / Held-Out | `rev_nc` (`z`-anti) | Latin Forced Acc | Latin Uniform Cand Acc |
|---|---|---:|---|---:|---:|---:|
| `E_plus` | `witnessed` | 15/15 | 640 / 384 (k=12) | 160/240 | 0.0047 | 0.2373 |
| `E_plus` | `1-orient` | 15/15 | 576 / 448 (k=14) | 240/240 | 0.0000 | 0.1706 |
| `E_minus` | `witnessed` | 15/15 | 640 / 384 (k=12) | 160/240 | 0.0033 | 0.2369 |
| `E_minus` | `1-orient` | 15/15 | 576 / 448 (k=14) | 240/240 | 0.0003 | 0.1714 |

## 2. Lie-Group Arm Geometry, Parameter Counts, & Symmetric Dev Sweep (`101–102`)

**Dev & Tier History Disclosure:** `ES1–ES4` and the `2×` channel tier (`PRIMARY_ARMS`) were fixed after dev calibration (`101–102`) already showed the predicted direction (`Sp2/E− = 1.000`, `SO4/E+ = 0.997` vs `SO4/E− = 0.612`). Although `ARM_SPECS` in `ep_es32_engine.py` defines `1×`, `2×`, and `4×` tiers, only `1×` (`D_T2 = 5–8`, where `SO5_ch1` underfit `E+`) was probed on dev seed `101` before selecting the `2×` tier; the `4×` tier was never run on any seed, and **zero fresh seeds (`361–375`) were ever run on any tier other than the locked `2×` tier**. Grid-edge flags below are **post-hoc descriptive** and check `lr_W`, `lr_op`, AND `wd_W`: `5/6` arms sit on a grid edge (including `cfg 5` at both `max lr_op` and `max wd_W` for `SO5_ch2`, `SU4_ch2`, `U1_ch8`).

| Arm | Transport | `n_ch` | `d_ch` | State `D_T2` | Lie Dim (`R`) | Torus Rank | `gram_R` | `W` Params | Total Params | Dev Selected Config (`lr_W, lr_op, wd_W`) | Grid Edge (Post-Hoc, incl. `wd_W`) | Dev `E+` / `E-` `ho_acc` | Dev101 `min_cos` (`max_rel`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `Sp2_ch2` | `Sp2` | 2 | 8 | 16 | 20 | 4 | 2.0 | 512 | 1600 | cfg 3 (`0.30, 11.5, 0.015`) | `min lr_W` | 0.978 / 1.000 | 0.99999 (0.0050) |
| `SO5_ch2` | `SO5` | 2 | 5 | 10 | 20 | 4 | 1.0 | 320 | 1216 | cfg 5 (`0.42, 14.0, 0.018`) | `max lr_op, max wd_W` | 0.577 / 0.376 | 1.00000 (0.0016) |
| `SO4_ch4` | `SO4` | 4 | 4 | 16 | 24 | 8 | 1.0 | 512 | 1664 | cfg 2 (`0.50, 11.0, 0.012`) | `interior` | 0.997 / 0.612 | 1.00000 (0.0013) |
| `SU4_ch2` | `SU4` | 2 | 8 | 16 | 30 | 6 | 2.0 | 512 | 1920 | cfg 5 (`0.42, 14.0, 0.018`) | `max lr_op, max wd_W` | 0.961 / 1.000 | 1.00000 (0.0010) |
| `SU2_ch4` | `SU2` | 4 | 4 | 16 | 12 | 4 | 4.0 | 512 | 1280 | cfg 3 (`0.30, 11.5, 0.015`) | `min lr_W` | 0.296 / 0.697 | 1.00000 (0.0010) |
| `U1_ch8` | `U1` | 8 | 2 | 16 | 8 | 8 | 2.0 | 512 | 1024 | cfg 5 (`0.42, 14.0, 0.018`) | `max lr_op, max wd_W` | 0.298 / 0.408 | 1.00000 (0.0019) |

### 2B. Per-Arm Dev (`101–102`) vs Fresh (`361–375`) Witnessed Comparison & Stage-1 `Sp2_ch2` Selection

Comparing dev (`n = 2`) against fresh (`n = 15`), `Sp2_ch2` on `E+` drops from `0.978` to `0.728` `[0.646, 0.810]` (`Delta = -0.250`). In dev stage 1 (`seed 101`, full per-config table archived in `audit_extract.json['dev_stage1_tables']`), `Sp2/E−` is already pinned at `0.995–1.000` across all four passing configs (`cfg 0, 1, 3, 5`), so selecting on `(E+ + E−)/2` effectively selected on `E+` (making winner's curse a plausible contributor to the dev-to-fresh drop). *Stage-1 tie note:* `Sp2_ch2` `cfg 3` and `cfg 5` tied identically at stage 1 on `mean_ho = 0.98307` (ranked by secondary key `mean_tr`: `cfg 5` `0.9969` vs `cfg 3` `0.9953`); both advanced as Top 2 to stage 2 (`dev 101–102`), which broke the tie cleanly in favor of `cfg 3` (`mean_ho = 0.989` vs `0.975` for `cfg 5`).

| Arm | Selected Cfg | Dev `E+` `ho` | Fresh `E+` `ho` `[t95]` | `Fresh - Dev (E+)` | Dev `E-` `ho` | Fresh `E-` `ho` `[t95]` | `Fresh - Dev (E-)` |
|---|---:|---:|---|---:|---:|---|---:|
| `Sp2_ch2` | 3 | 0.978 | 0.728 [0.646, 0.810] | -0.250 | 1.000 | 1.000 [1.000, 1.000] | +0.000 |
| `SO5_ch2` | 5 | 0.577 | 0.716 [0.603, 0.829] | +0.139 | 0.376 | 0.459 [0.404, 0.513] | +0.082 |
| `SO4_ch4` | 2 | 0.997 | 0.936 [0.895, 0.977] | -0.062 | 0.612 | 0.592 [0.523, 0.660] | -0.020 |
| `SU4_ch2` | 5 | 0.961 | 0.908 [0.806, 1.010] | -0.053 | 1.000 | 0.944 [0.848, 1.041] | -0.056 |
| `SU2_ch4` | 3 | 0.296 | 0.422 [0.355, 0.488] | +0.126 | 0.697 | 0.817 [0.745, 0.889] | +0.120 |
| `U1_ch8` | 5 | 0.298 | 0.421 [0.374, 0.468] | +0.123 | 0.408 | 0.415 [0.366, 0.463] | +0.007 |

**Dev Stage-1 `Sp2_ch2` Per-Configuration Breakdown (Seed `101`, `witnessed`):**

| Cfg | `lr_W` | `lr_op` | `wd_W` | `E+` `ho_acc` | `E+` `opt_res_min` | `E+` `best_ch_z_trace` | `E-` `ho_acc` | `E-` `opt_res_min` | `E-` `best_ch_z_trace` | Dev101 `min_cos` (`max_rel`) | Pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 0 | 0.30 | 5.5 | 0.008 | 0.6276 | 0.8873 | -0.8968 | 0.9948 | 0.0687 | -0.9976 | 0.99997 (0.0083) | YES |
| 1 | 0.40 | 8.0 | 0.010 | 0.8750 | 0.8685 | -0.9540 | 1.0000 | 0.0587 | -0.9979 | 1.00000 (0.0013) | YES |
| 2 | 0.50 | 11.0 | 0.012 | 0.1302 | 0.8702 | -0.9825 | 0.2656 | 0.1049 | -0.9728 | 0.56200 (1.4118) | NO |
| 3 | 0.30 | 11.5 | 0.015 | 0.9661 | 0.8698 | -0.9837 | 1.0000 | 0.0570 | -0.9992 | 0.99999 (0.0050) | YES |
| 4 | 0.55 | 6.5 | 0.006 | 0.7057 | 0.8773 | -0.9307 | 0.2370 | 0.1201 | -0.9936 | 0.99773 (0.0850) | NO |
| 5 | 0.42 | 14.0 | 0.018 | 0.9661 | 0.8701 | -0.9569 | 1.0000 | 0.0505 | -0.9991 | 1.00000 (0.0015) | YES |

## 3. Pre-Registered Primary Holm-Bonferroni Family (`ES1–ES4`, `n = 15` Fresh Seeds `361–375`)

| ID | Contrast (Locked Keys Unchanged) | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` (Two-Sided) | Reject `0.05` |
|---|---|---:|---|---|---|---:|---:|---|
| **ES1** | Lie-algebra-matched (`sp(2) ≅ so(5)`, two-channel total dim 20, rank 4; per channel: dim 10, rank 2) witnessed elem acc interaction: `(Sp2_ch2 - SO5_ch2)_{E-} - (Sp2_ch2 - SO5_ch2)_{E+}` | +0.5292 +/- 0.3162 | [0.3541, 0.7043] | +0.6250 [0.3125, 0.7617] | 14/1/0 | 4/32768 (0.00012207) | 0.000244141 | YES |
| **ES2** | Width-matched (`D_T2=16, W=512`; two-channel/four-channel totals: dim 20 vs 24, rank 4 vs 8) witnessed elem acc crossover: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}` | +0.6156 +/- 0.2482 | [0.4782, 0.7530] | +0.5391 [0.4648, 0.7552] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **ES3** | Width-matched (`D_T2=16`) witnessed `sign-given-coset` interaction: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}` | +0.3574 +/- 0.1811 | [0.2571, 0.4577] | +0.3879 [0.2393, 0.4734] | 14/1/0 | 4/32768 (0.00012207) | 0.000244141 | YES |
| **ES4** | Positive vs Abelian control mean witnessed acc across BOTH groups: `0.5*(E+ + E-)(SU4_ch2) - 0.5*(E+ + E-)(U1_ch8)` | +0.5083 +/- 0.1230 | [0.4402, 0.5764] | +0.5352 [0.4694, 0.6042] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

### 3B. Post-Hoc Descriptive Sensitivity & Leave-One-Seed-Out (LOO) Robustness for `ES1–ES4`

*Post-hoc descriptive disclosure:* The sign test, Pratt Wilcoxon, paired-`t`, and LOO diagnostics below are defined in unlocked `generate_report.py` and are post-hoc descriptive checks alongside the locked primary exact tie-corrected permutation test.

| ID | Exact Tie-Perm `p` (Primary) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` | Paired-`t` `p` | Worst LOO Tie-Perm `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---:|---|
| **ES1** | 0.00012207 | 0.00012207 | 0.000976562 | 0.00012207 | 1.4456e-05 | 0.000244141 (`any of the 14 positive seeds (all but 367)`) |
| **ES2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 1.52894e-07 | 0.00012207 (`any of all 15 seeds`) |
| **ES3** | 0.00012207 | 0.00012207 | 0.000976562 | 0.00012207 | 2.31994e-06 | 0.000244141 (`any of the 14 positive seeds (all but 367)`) |
| **ES4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 2.14862e-10 | 0.00012207 (`any of all 15 seeds`) |

## 4. Pre-Specified Secondary Contrasts (Substantive BH-FDR; `random_32` Split Out)

*Note on dependence & `1-orient` stratum:* The locked BH-FDR family includes arithmetic identities (`gengap = train - ho`) and floor-level indicator tests (`faithful_hom_lift`), which are not independent evidence. All `1-orient` rows come from a secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size.

| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q` |
|---|---:|---|---|---:|---:|
| `1or_LieAlgMatched_Sp2_vs_SO5_ho_crossover` | +0.5362 +/- 0.2341 | [0.4065, 0.6658] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `1or_WidthMatched_Sp2_vs_SO4_ho_crossover` | +0.7071 +/- 0.2723 | [0.5564, 0.8579] | 14/1/0 | 0.00012207 | 0.000189887 |
| `1or_WidthMatched_Sp2_vs_SO4_sgc_crossover` | +0.3306 +/- 0.2158 | [0.2111, 0.4501] | 14/1/0 | 0.000610352 | 0.000813802 |
| `1or_PositiveControl_SU4_vs_U1_mean_ho` | +0.5356 +/- 0.1346 | [0.4611, 0.6102] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `wit_LieAlgMatched_Sp2_vs_SO5_sgc_crossover` | +0.2458 +/- 0.2854 | [0.0878, 0.4039] | 12/3/0 | 0.00537109 | 0.00653872 |
| `1or_LieAlgMatched_Sp2_vs_SO5_sgc_crossover` | +0.1690 +/- 0.2073 | [0.0542, 0.2838] | 13/2/0 | 0.00671387 | 0.00783285 |
| `1or_za_comm_crossover_SO4_vs_Sp2` | +0.3589 +/- 0.2148 | [0.2400, 0.4778] | 14/1/0 | 0.000305176 | 0.000427246 |
| `1or_za_comm_crossover_SO5_vs_Sp2` | +0.1556 +/- 0.3706 | [-0.0497, 0.3608] | 12/3/0 | 0.0861816 | 0.0893736 |
| `wit_SU4_vs_SU2_mean_ho` | +0.3069 +/- 0.1443 | [0.2270, 0.3869] | 14/1/0 | 0.000183105 | 0.00026984 |
| `wit_SU4_vs_SU2_E_plus` | +0.4863 +/- 0.1819 | [0.3855, 0.5870] | 14/1/0 | 0.00012207 | 0.000189887 |
| `wit_SU4_vs_SU2_E_minus` | +0.1276 +/- 0.1784 | [0.0288, 0.2264] | 13/2/0 | 0.00836182 | 0.00936523 |
| `wit_SU4_vs_U1_E_plus` | +0.4870 +/- 0.2193 | [0.3656, 0.6084] | 14/1/0 | 0.00012207 | 0.000189887 |
| `wit_SU4_vs_U1_E_minus` | +0.5297 +/- 0.1793 | [0.4304, 0.6290] | 14/1/0 | 0.00012207 | 0.000189887 |
| `arm_E_minus_wit_Sp2_vs_SO5` | +0.5415 +/- 0.0991 | [0.4866, 0.5964] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_Sp2_vs_SO5` | +0.0123 +/- 0.2627 | [-0.1331, 0.1578] | 5/10/0 | 0.846924 | 0.846924 |
| `arm_E_minus_wit_Sp2_vs_SO4` | +0.4082 +/- 0.1238 | [0.3396, 0.4767] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_Sp2_vs_SO4` | -0.2075 +/- 0.1587 | [-0.2954, -0.1196] | 0/15/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_minus_wit_Sp2_vs_SU2` | +0.1832 +/- 0.1302 | [0.1111, 0.2553] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_SO4_vs_SU2` | +0.5142 +/- 0.1335 | [0.4403, 0.5882] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_SO5_vs_SU2` | +0.2944 +/- 0.2338 | [0.1650, 0.4239] | 12/3/0 | 0.000854492 | 0.00108754 |
| `train_ES1_Sp2_vs_SO5_wit_crossover` | +0.1565 +/- 0.2021 | [0.0445, 0.2684] | 12/3/0 | 0.0227661 | 0.0245174 |
| `gengap_ES1_Sp2_vs_SO5_wit_crossover` | -0.3727 +/- 0.1709 | [-0.4674, -0.2780] | 0/15/0 | 6.10352e-05 | 0.00012207 |
| `train_ES2_Sp2_vs_SO4_wit_crossover` | +0.1260 +/- 0.0778 | [0.0830, 0.1691] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `gengap_ES2_Sp2_vs_SO4_wit_crossover` | -0.4896 +/- 0.2077 | [-0.6046, -0.3746] | 0/15/0 | 6.10352e-05 | 0.00012207 |
| `hom_opt_res_Sp2_E_plus_minus_E_minus` | +0.8318 +/- 0.0155 | [0.8232, 0.8403] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `faithful_hom_lift_Sp2_vs_SO4_wit_crossover` | +1.6000 +/- 0.5071 | [1.3192, 1.8808] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `faithful_hom_lift_Sp2_vs_SO5_wit_crossover` | +1.0667 +/- 0.2582 | [0.9237, 1.2097] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `c1_ff_1or_za_SO4_vs_Sp2_crossover` | +1.0979 +/- 0.3609 | [0.8980, 1.2978] | 15/0/0 | 6.10352e-05 | 0.00012207 |

### 4B. Training-Accuracy & Generalization-Gap (`train_acc - ho_acc`) Decomposition (Gap Share Is Post-Hoc Descriptive)

| Pairing & Stratum | Held-Out Interaction | Train Interaction `[t95]` | Train `p` | Gen-Gap Interaction `[t95]` | Gen-Gap `p` | Gap Share (Post-Hoc) |
|---|---:|---|---:|---|---:|---:|
| `LieAlgMatched_Sp2_vs_SO5_witnessed` | +0.5292 | +0.1565 [0.045, 0.268] | 0.0227661 | -0.3727 [-0.467, -0.278] | 6.10352e-05 | 70.4% |
| `LieAlgMatched_Sp2_vs_SO5_1-orient` | +0.5362 | +0.0898 [-0.009, 0.188] | 0.0811157 | -0.4463 [-0.575, -0.318] | 6.10352e-05 | 83.2% |
| `WidthMatched_Sp2_vs_SO4_witnessed` | +0.6156 | +0.1260 [0.083, 0.169] | 6.10352e-05 | -0.4896 [-0.605, -0.375] | 6.10352e-05 | 79.5% |
| `WidthMatched_Sp2_vs_SO4_1-orient` | +0.7071 | +0.1089 [0.053, 0.164] | 0.00836182 | -0.5982 [-0.700, -0.496] | 6.10352e-05 | 84.6% |

### 4C. Post-Hoc Exploratory Analysis (Outside BH-FDR): Dyson Commutant-Field Ordering (`ℍ / ℂ / ℝ`) & `SU2_ch4` Contrasts

The preregistered negative-embedding control SU2_ch4 shows the largest within-arm E−−E+ difference. Faithful embeddability is neither necessary (SU2/E−) nor sufficient (SO5/E+: available, learned 1/15, no advantage over Sp2). Because SU(2) ⊂ SO(4), anything SU2_ch4 can represent, SO4_ch4 can represent too — so SU2_ch4's advantage over SO4_ch4 on E− comes from optimization / geometric inductive bias rather than representational capacity. Exploratory; requires its own preregistration.

| Arm | Commutant Field | `E+` Held-Out (`wit`) | `E-` Held-Out (`wit`) | `E- - E+` (`wit`) | `E+` Held-Out (`1-or`) | `E-` Held-Out (`1-or`) | `E- - E+` (`1-or`) |
|---|---|---:|---:|---:|---:|---:|---:|
| `Sp2_ch2` | `ℍ` | 0.728 | 1.000 | +0.272 | 0.593 | 0.999 | +0.406 |
| `SU2_ch4` | `ℍ` | 0.422 | 0.817 | +0.395 | 0.375 | 0.773 | +0.398 |
| `SU4_ch2` | `ℂ` | 0.908 | 0.944 | +0.037 | 0.927 | 0.903 | -0.024 |
| `U1_ch8` | `ℂ (abelian)` | 0.421 | 0.415 | -0.006 | 0.372 | 0.386 | +0.014 |
| `SO5_ch2` | `ℝ` | 0.716 | 0.459 | -0.257 | 0.619 | 0.489 | -0.130 |
| `SO4_ch4` | `ℝ` | 0.936 | 0.592 | -0.344 | 0.861 | 0.559 | -0.301 |

**Post-Hoc `SU2_ch4` Within-Arm & Geometry-Matched `SU2_ch4` vs `SO4_ch4` (`4 × ℝ^4`, `W = 512`, `SU(2) ⊂ SO(4)`) Contrasts (Outside BH-FDR):**

| Post-Hoc Contrast | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` |
|---|---:|---|---|---|---:|
| `posthoc_SU2_within_arm_Eminus_minus_Eplus_wit` | +0.3953 +/- 0.2165 | [0.2754, 0.5152] | +0.4271 [0.1536, 0.5859] | 15/0/0 | 2/32768 (6.10352e-05) |
| `posthoc_SU2_within_arm_Eminus_minus_Eplus_1or` | +0.3976 +/- 0.2305 | [0.2699, 0.5253] | +0.4107 [0.2712, 0.5201] | 14/1/0 | 4/32768 (0.00012207) |
| `posthoc_SU2_vs_SO4_geom_matched_crossover_wit` | +0.7392 +/- 0.2357 | [0.6087, 0.8698] | +0.6536 [0.5781, 0.9674] | 15/0/0 | 2/32768 (6.10352e-05) |
| `posthoc_SU2_vs_SO4_geom_matched_crossover_1or` | +0.6988 +/- 0.2750 | [0.5465, 0.8511] | +0.7054 [0.5692, 0.8281] | 15/0/0 | 2/32768 (6.10352e-05) |

## 5. Complete `Group x Stratum x Arm` Performance Breakdown (`n = 15` Fresh Seeds)

| Group | Stratum | Arm | Train Acc | Held-Out Acc `[t95]` | Coset (`G/Z`) Acc `[t95]` | `sign-given-coset` (Pooled) | `z`-Partner Errs | `z`-Anti `comm_rate` (`swap_rate`) | `cxc` `z`-Flips |
|---|---|---|---:|---|---|---:|---:|---:|---:|
| `E_plus` | `witnessed` | `Sp2_ch2` | 0.955 | 0.728 [0.646, 0.810] | 0.741 [0.672, 0.809] | 0.983 (4195/4266) | 71/5760 (0.012) | 0.013 (0.011) | 3/30 |
| `E_plus` | `witnessed` | `SO5_ch2` | 0.894 | 0.716 [0.603, 0.829] | 0.872 [0.798, 0.946] | 0.821 (4124/5022) | 898/5760 (0.156) | 0.182 (0.160) | 6/30 |
| `E_plus` | `witnessed` | `SO4_ch4` | 0.992 | 0.936 [0.895, 0.977] | 0.984 [0.973, 0.995] | 0.951 (5390/5668) | 278/5760 (0.048) | 0.053 (0.046) | 1/30 |
| `E_plus` | `witnessed` | `SU4_ch2` | 0.965 | 0.908 [0.806, 1.010] | 0.956 [0.907, 1.005] | 0.949 (5229/5508) | 279/5760 (0.048) | 0.050 (0.049) | 3/30 |
| `E_plus` | `witnessed` | `SU2_ch4` | 0.794 | 0.422 [0.355, 0.488] | 0.496 [0.411, 0.581] | 0.849 (2428/2859) | 431/5760 (0.075) | 0.096 (0.075) | 9/30 |
| `E_plus` | `witnessed` | `U1_ch8` | 0.807 | 0.421 [0.374, 0.468] | 0.722 [0.612, 0.832] | 0.583 (2424/4158) | 1734/5760 (0.301) | 0.315 (0.294) | 15/30 |
| `E_plus` | `1-orient` | `Sp2_ch2` | 0.944 | 0.593 [0.485, 0.700] | 0.597 [0.492, 0.702] | 0.993 (3983/4010) | 27/6720 (0.004) | 0.007 (0.004) | 0/30 |
| `E_plus` | `1-orient` | `SO5_ch2` | 0.858 | 0.619 [0.514, 0.724] | 0.852 [0.753, 0.951] | 0.726 (4159/5725) | 1566/6720 (0.233) | 0.297 (0.237) | 6/30 |
| `E_plus` | `1-orient` | `SO4_ch4` | 0.964 | 0.861 [0.757, 0.964] | 0.965 [0.931, 1.000] | 0.891 (5783/6488) | 705/6720 (0.105) | 0.109 (0.103) | 3/30 |
| `E_plus` | `1-orient` | `SU4_ch2` | 0.993 | 0.927 [0.852, 1.001] | 0.940 [0.879, 1.000] | 0.986 (6229/6315) | 86/6720 (0.013) | 0.016 (0.014) | 1/30 |
| `E_plus` | `1-orient` | `SU2_ch4` | 0.819 | 0.375 [0.287, 0.463] | 0.528 [0.380, 0.677] | 0.710 (2522/3551) | 1029/6720 (0.153) | 0.185 (0.152) | 1/30 |
| `E_plus` | `1-orient` | `U1_ch8` | 0.791 | 0.372 [0.324, 0.421] | 0.645 [0.530, 0.760] | 0.577 (2502/4333) | 1831/6720 (0.272) | 0.319 (0.272) | 11/30 |
| `E_minus` | `witnessed` | `Sp2_ch2` | 1.000 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 (5760/5760) | 0/5760 (0.000) | 0.000 (0.000) | 0/30 |
| `E_minus` | `witnessed` | `SO5_ch2` | 0.782 | 0.459 [0.404, 0.513] | 0.802 [0.681, 0.922] | 0.572 (2641/4617) | 1976/5760 (0.343) | 0.374 (0.334) | 10/30 |
| `E_minus` | `witnessed` | `SO4_ch4` | 0.911 | 0.592 [0.523, 0.660] | 0.964 [0.939, 0.988] | 0.614 (3409/5551) | 2142/5760 (0.372) | 0.386 (0.370) | 12/30 |
| `E_minus` | `witnessed` | `SU4_ch2` | 0.973 | 0.944 [0.848, 1.041] | 0.990 [0.980, 1.000] | 0.954 (5440/5703) | 263/5760 (0.046) | 0.041 (0.046) | 2/30 |
| `E_minus` | `witnessed` | `SU2_ch4` | 0.944 | 0.817 [0.745, 0.889] | 0.819 [0.749, 0.890] | 0.997 (4705/4720) | 15/5760 (0.003) | 0.013 (0.002) | 0/30 |
| `E_minus` | `witnessed` | `U1_ch8` | 0.806 | 0.415 [0.366, 0.463] | 0.750 [0.652, 0.849] | 0.553 (2389/4322) | 1933/5760 (0.336) | 0.346 (0.320) | 15/30 |
| `E_minus` | `1-orient` | `Sp2_ch2` | 1.000 | 0.999 [0.996, 1.002] | 0.999 [0.996, 1.002] | 1.000 (6711/6711) | 0/6720 (0.000) | 0.000 (0.000) | 0/30 |
| `E_minus` | `1-orient` | `SO5_ch2` | 0.824 | 0.489 [0.438, 0.540] | 0.869 [0.780, 0.958] | 0.562 (3284/5842) | 2558/6720 (0.381) | 0.445 (0.388) | 14/30 |
| `E_minus` | `1-orient` | `SO4_ch4` | 0.911 | 0.559 [0.503, 0.616] | 0.982 [0.960, 1.003] | 0.570 (3759/6596) | 2837/6720 (0.422) | 0.461 (0.428) | 10/30 |
| `E_minus` | `1-orient` | `SU4_ch2` | 0.989 | 0.903 [0.799, 1.008] | 0.941 [0.881, 1.000] | 0.960 (6069/6322) | 253/6720 (0.038) | 0.039 (0.037) | 0/30 |
| `E_minus` | `1-orient` | `SU2_ch4` | 0.944 | 0.773 [0.700, 0.846] | 0.775 [0.702, 0.848] | 0.997 (5194/5209) | 15/6720 (0.002) | 0.008 (0.004) | 0/30 |
| `E_minus` | `1-orient` | `U1_ch8` | 0.828 | 0.386 [0.336, 0.437] | 0.627 [0.522, 0.733] | 0.616 (2597/4216) | 1619/6720 (0.241) | 0.284 (0.247) | 2/30 |

## 6. Joint Per-Channel Homomorphism Diagnostics (Same-Channel `(opt_res, z_trace)`) & `C1` Antipodality

`Best-Ch Opt Res` and `Same-Ch z-Trace` below are recorded on the **exact same best-homomorphism channel `c*`** per seed. The **Faithful Homomorphism Lift** criterion (`opt_gauge_rel_anti_res < 0.25` AND `center_trace < -0.50` on the same channel) is locked in `run_es32_falsifier.py` (`fhl_w`; caveat: for `SO5`, the exact faithful target `z_trace = -3/5 = -0.600` sits `0.10` inside `-0.50`). The **Quotient Homomorphism** column (`opt < 0.25` AND `center_trace > +0.50`, i.e. `z -> +I` abelian quotient `Z_2^4` only) is **post-hoc descriptive**. **Why `b_o0` equals `ff` antipodality:** Rotating channel coordinates by `a' = M·a` makes the clamped (`o == 0`) equilibrium depend only on `ff = M·u`, yielding `b = γ·ff` with an identical scalar `γ` for every cell (so `b_o0` cosines identically equal `ff` cosines and are redundant as a separate secondary; the same rotation proves `o` is an odd function of `ff`).

| Group | Stratum | Arm | `z`-Anti `ff_cos` (`== b_o0`) | `z`-Anti `b_free_cos` | Opt-Gauge Anti Res (All-Ch Mean / Best-Ch Mean) | Same-Ch `z`-Trace (Best Ch) | All-Ch `z`-Trace Mean | Faithful Lifts (Locked: `opt<0.25 & z<-0.5`) | Quotient Homs (Post-Hoc: `opt<0.25 & z>+0.5`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `E_plus` | `witnessed` | `Sp2_ch2` | -0.149 | -0.169 | 0.902 / 0.884 | -0.683 | -0.411 | 0/15 | 0/15 |
| `E_plus` | `witnessed` | `SO5_ch2` | +0.469 | +0.421 | 0.522 / 0.393 | +0.405 | +0.306 | 1/15 | 6/15 |
| `E_plus` | `witnessed` | `SO4_ch4` | +0.427 | +0.405 | 0.458 / 0.130 | -0.074 | +0.150 | 9/15 | 11/15 |
| `E_plus` | `witnessed` | `SU4_ch2` | -0.363 | -0.330 | 0.459 / 0.253 | -0.540 | -0.299 | 11/15 | 0/15 |
| `E_plus` | `witnessed` | `SU2_ch4` | +0.161 | +0.212 | 0.916 / 0.843 | +0.706 | -0.121 | 0/15 | 0/15 |
| `E_plus` | `witnessed` | `U1_ch8` | +0.515 | +0.535 | 0.659 / 0.443 | +0.945 | +0.367 | 0/15 | 0/15 |
| `E_plus` | `1-orient` | `Sp2_ch2` | -0.130 | -0.124 | 0.914 / 0.901 | -0.559 | -0.349 | 0/15 | 0/15 |
| `E_plus` | `1-orient` | `SO5_ch2` | +0.639 | +0.607 | 0.522 / 0.380 | +0.567 | +0.392 | 2/15 | 4/15 |
| `E_plus` | `1-orient` | `SO4_ch4` | +0.464 | +0.434 | 0.492 / 0.232 | -0.005 | +0.203 | 8/15 | 10/15 |
| `E_plus` | `1-orient` | `SU4_ch2` | -0.435 | -0.414 | 0.392 / 0.236 | -0.675 | -0.366 | 12/15 | 0/15 |
| `E_plus` | `1-orient` | `SU2_ch4` | +0.251 | +0.326 | 0.904 / 0.839 | +0.781 | +0.219 | 0/15 | 0/15 |
| `E_plus` | `1-orient` | `U1_ch8` | +0.521 | +0.539 | 0.672 / 0.464 | +0.890 | +0.330 | 0/15 | 0/15 |
| `E_minus` | `witnessed` | `Sp2_ch2` | -0.956 | -0.959 | 0.081 / 0.052 | -0.999 | -0.965 | 15/15 | 0/15 |
| `E_minus` | `witnessed` | `SO5_ch2` | +0.759 | +0.740 | 0.539 / 0.341 | +0.845 | +0.487 | 0/15 | 6/15 |
| `E_minus` | `witnessed` | `SO4_ch4` | +0.737 | +0.736 | 0.594 / 0.289 | +0.945 | +0.387 | 0/15 | 7/15 |
| `E_minus` | `witnessed` | `SU4_ch2` | -0.407 | -0.384 | 0.395 / 0.159 | -0.799 | -0.358 | 13/15 | 0/15 |
| `E_minus` | `witnessed` | `SU2_ch4` | -0.092 | -0.056 | 0.858 / 0.832 | +0.566 | -0.253 | 0/15 | 0/15 |
| `E_minus` | `witnessed` | `U1_ch8` | +0.565 | +0.585 | 0.640 / 0.441 | +0.940 | +0.409 | 0/15 | 0/15 |
| `E_minus` | `1-orient` | `Sp2_ch2` | -0.915 | -0.919 | 0.118 / 0.064 | -0.999 | -0.932 | 15/15 | 0/15 |
| `E_minus` | `1-orient` | `SO5_ch2` | +0.791 | +0.768 | 0.525 / 0.327 | +0.843 | +0.493 | 0/15 | 9/15 |
| `E_minus` | `1-orient` | `SO4_ch4` | +0.777 | +0.768 | 0.565 / 0.284 | +0.912 | +0.461 | 0/15 | 8/15 |
| `E_minus` | `1-orient` | `SU4_ch2` | -0.395 | -0.353 | 0.439 / 0.237 | -0.627 | -0.325 | 12/15 | 0/15 |
| `E_minus` | `1-orient` | `SU2_ch4` | -0.121 | -0.084 | 0.863 / 0.829 | +0.543 | -0.321 | 0/15 | 0/15 |
| `E_minus` | `1-orient` | `U1_ch8` | +0.475 | +0.493 | 0.684 / 0.458 | +0.914 | +0.266 | 0/15 | 0/15 |

### 6B. Unexplained Cells (`Sp2/E+` and `SU2/E−`), Failure-Mode Asymmetry, & Per-Seed `Sp2/E+` Table

**Plain statement of unexplained cells:** Two non-embeddable cells — `Sp2_ch2` on `E+` (`0.728` wit / `0.593` 1-or) and `SU2_ch4` on `E−` (`0.817` wit / `0.773` 1-or, best-channel residual `0.832`) — achieve high held-out accuracy with `0/15` faithful homomorphisms and **currently have no identified mechanism**.

**Failure-mode asymmetry:** Real-type arms (`SO4_ch4`, `SO5_ch2`) on `E−` fail exactly as representation theory predicts (`z -> +I` quotient homomorphisms in `6–9/15` seeds, `z`-partner confusions on `34–42%` of held-out cells, `sign-given-coset` `0.56–0.61`). By contrast, `Sp2_ch2` on `E+` never takes the quotient route (`0/15` quotient homomorphisms, `z`-partner error `1.2%`, pooled `sign-given-coset = 0.983`); its errors are coset errors.

**Twisted-lift projective cocycle hypothesis — Tested in Round 2:** The accuracy-ceiling and arbitrary-decode predictions of the single-channel twisted-lift construction (`σ(g) = i^{ε_t(g)} ρ(g) ∈ Sp(2)`, predicted `opt_res = √3/2 ≈ 0.866`, `ho ≈ 0.75`) are **refuted** (`8/15` witnessed and `4/15` `1-orient` seeds exceed `0.75`, plus dev `0.978`; `0` `z`-partner errors among `1,140` errors in the `13` witnessed seeds with a `z ≈ −1` channel, all `71` `z`-partner errors coming from seeds `373 and 374`); the `≈√3/2`, `z ≈ −1` transport attractor persists (`13/15` seeds; `1-orient` min `0.8564`) but does not track accuracy (`0.13–0.97` across dev/fresh; `ff_cos = -0.149`). Testing the underlying transport structure requires a dedicated cocycle-fit diagnostic in a follow-up study.

**Per-Seed `Sp2_ch2 / E_plus` Held-Out Accuracy Paired with Best-Channel Homomorphism Residual & Same-Channel `z`-Trace:**

| Seed | `wit` `ho_acc` | `wit` `>0.75` | `wit` `best_ch_opt_res` | `wit` `same_ch_z_trace` | `1-or` `ho_acc` | `1-or` `>0.75` | `1-or` `best_ch_opt_res` | `1-or` `same_ch_z_trace` |
|---:|---:|---|---:|---:|---:|---|---:|---:|
| 361 | 0.6771 | no | 0.8750 | -0.9914 | 0.4754 | no | 0.8812 | -0.9652 |
| 362 | 0.8568 | YES | 0.8764 | -0.9863 | 0.9129 | YES | 0.8908 | -0.9191 |
| 363 | 0.8724 | YES | 0.8675 | -0.9987 | 0.4598 | no | 0.8877 | -0.9103 |
| 364 | 0.7604 | YES | 0.8789 | -0.9806 | 0.7634 | YES | 0.8840 | -0.9821 |
| 365 | 0.8594 | YES | 0.8772 | -0.9354 | 0.6228 | no | 0.9251 | -0.9247 |
| 366 | 0.6042 | no | 0.8884 | -0.9133 | 0.5357 | no | 0.8955 | +0.3218 |
| 367 | 0.8932 | YES | 0.8768 | +0.9902 | 0.6763 | no | 0.9026 | -0.9344 |
| 368 | 0.6224 | no | 0.8816 | -0.9859 | 0.2902 | no | 0.9226 | +0.6486 |
| 369 | 0.8099 | YES | 0.8991 | -0.8630 | 0.4196 | no | 0.9252 | +0.9654 |
| 370 | 0.7734 | YES | 0.8973 | -0.9072 | 0.8326 | YES | 0.8564 | -0.9860 |
| 371 | 0.6901 | no | 0.8764 | -0.9829 | 0.3929 | no | 0.9412 | +0.0559 |
| 372 | 0.8802 | YES | 0.8664 | -0.9954 | 0.7076 | no | 0.8978 | -0.9495 |
| 373 | 0.4141 | no | 0.9037 | +0.1366 | 0.6830 | no | 0.8984 | -0.9239 |
| 374 | 0.4792 | no | 0.9085 | +0.1644 | 0.7946 | YES | 0.8883 | -0.9286 |
| 375 | 0.7318 | no | 0.8845 | -0.9994 | 0.3237 | no | 0.9137 | -0.9593 |

**Seed `367` note (weakest seed on both `ES1` and `ES2`):** `Sp2_ch2` reached its highest fresh `E+` score (`0.893` vs `E− = 1.000`), `SO4_ch4` had an unusually strong `E−` run (`0.865`, `sgc = 0.962` vs `E+ = 0.917`), and `SO5_ch2` underfit `E+` (`tr = 0.602`, `ho = 0.354` vs `E− = 0.490`).

## 7. Separately Reported Non-Latin Random-Table Leak Detectors (`random_32`, Chance = `1/32 = 0.03125`)

| Leak Detector | Chance | Arm | Mean Held-Out `[t95]` | `Delta` vs Chance | Exact Tie-Perm `p` |
|---|---:|---|---:|---:|---:|
| `random_32` | 0.03125 | `Sp2_ch2` | 0.0361 [0.0303, 0.0419] | +0.0049 | 0.116089 |
| `random_32` | 0.03125 | `SO5_ch2` | 0.0304 [0.0263, 0.0345] | -0.0009 | 0.71051 |
| `random_32` | 0.03125 | `SO4_ch4` | 0.0299 [0.0259, 0.0338] | -0.0014 | 0.381348 |
| `random_32` | 0.03125 | `SU4_ch2` | 0.0300 [0.0261, 0.0339] | -0.0012 | 0.120605 |
| `random_32` | 0.03125 | `SU2_ch4` | 0.0311 [0.0271, 0.0350] | -0.0002 | 0.967285 |
| `random_32` | 0.03125 | `U1_ch8` | 0.0276 [0.0227, 0.0325] | -0.0036 | 0.0753174 |

## 8. EP Gradient Fidelity (Init & Adapted, Both `ideal` and `finite_beta_prod` on Both `E_+` & `E_-`) & Cap-Hit Breakdown

> **Threshold Erratum (Locked Files Untouched):** The `selection_rule` metadata string and docstrings in locked `dev_sweep_es32.py` / `dev_sweep_es32.json` write `max_rel <= 0.01`, whereas the executable constant `MAX_GRADCHECK_REL` in `dev_sweep_es32.py` checks `0.015`. Only one dev stage-1 configuration falls in `(0.01, 0.015]`: `SU2_ch4 cfg 0` (`max_rel = 0.0139`, unselected; selected `cfg 3`). The maximum observed `rel_err` among selected dev winners is `0.0050` and across all `36` fresh gradcheck rows is `0.00190` (both well below `0.01`).

**Gradcheck & All-450-Episode Manifold / C1 Residual Summary:** `36/36` checked rows satisfy `cos >= 0.9999` and `rel_err <= 0.015` (observed `min_cos = 0.999998`, `max_rel = 0.00190`). Across **ALL `450` fresh episodes** (not only gradcheck checkpoints): `max_orth_err = 2.887e-15`, `max_u_norm_err = 3.331e-16`, `min_det_real = 0.999999999999993`, `max_sp2_symp_err = 1.003e-15`, `max_su4_det_err = 3.779e-15`. Across **ALL `360` C1 diagnostic episodes**: `max_clamped_o0_res = 4.9998509e-07`, `max_free_res = 4.9999992e-07` (`0/360` unconverged vs `EVAL_TOL = 5e-07`).

| Arm | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Max Res | Check |
|---|---|---|---|---|---|---:|---|
| `Sp2_ch2` | `init_N32` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00006) | 1.000000 (0.00003) | 9.9e-13 | PASS |
| `Sp2_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00097) | 1.000000 (0.00051) | 5.0e-07 | PASS |
| `Sp2_ch2` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00039) | 1.000000 (0.00069) | 1.000000 (0.00101) | 5.0e-07 | PASS |
| `Sp2_ch2` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00007) | 1.000000 (0.00006) | 1.0e-12 | PASS |
| `Sp2_ch2` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00026) | 1.000000 (0.00060) | 0.999998 (0.00190) | 5.0e-07 | PASS |
| `Sp2_ch2` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00005) | 1.0e-12 | PASS |
| `SO5_ch2` | `init_N32` | `ideal` | 1.000000 (0.00004) | 1.000000 (0.00008) | 1.000000 (0.00004) | 9.9e-13 | PASS |
| `SO5_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00068) | 1.000000 (0.00105) | 1.000000 (0.00060) | 5.0e-07 | PASS |
| `SO5_ch2` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00087) | 1.000000 (0.00073) | 0.999999 (0.00161) | 5.0e-07 | PASS |
| `SO5_ch2` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00005) | 1.000000 (0.00003) | 1.000000 (0.00007) | 1.0e-12 | PASS |
| `SO5_ch2` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00044) | 1.000000 (0.00076) | 0.999999 (0.00152) | 5.0e-07 | PASS |
| `SO5_ch2` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00007) | 1.0e-12 | PASS |
| `U1_ch8` | `init_N32` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00002) | 9.9e-13 | PASS |
| `U1_ch8` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00025) | 1.000000 (0.00078) | 1.000000 (0.00051) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00047) | 1.000000 (0.00077) | 1.000000 (0.00047) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.0e-12 | PASS |
| `U1_ch8` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00041) | 0.999999 (0.00117) | 1.000000 (0.00063) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SU4_ch2` | `init_N32` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | 9.9e-13 | PASS |
| `SU4_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00031) | 1.000000 (0.00042) | 1.000000 (0.00040) | 4.9e-07 | PASS |
| `SU4_ch2` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00016) | 1.000000 (0.00050) | 1.000000 (0.00075) | 5.0e-07 | PASS |
| `SU4_ch2` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU4_ch2` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00044) | 0.999999 (0.00176) | 0.999999 (0.00142) | 5.0e-07 | PASS |
| `SU4_ch2` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00010) | 1.000000 (0.00009) | 1.0e-12 | PASS |
| `SO4_ch4` | `init_N32` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO4_ch4` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00016) | 1.000000 (0.00074) | 1.000000 (0.00022) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00027) | 1.000000 (0.00099) | 1.000000 (0.00075) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO4_ch4` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00026) | 1.000000 (0.00062) | 1.000000 (0.00093) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU2_ch4` | `init_N32` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | 9.8e-13 | PASS |
| `SU2_ch4` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00035) | 1.000000 (0.00034) | 1.000000 (0.00042) | 4.9e-07 | PASS |
| `SU2_ch4` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00044) | 1.000000 (0.00071) | 1.000000 (0.00078) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU2_ch4` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00052) | 0.999999 (0.00162) | 1.000000 (0.00059) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00004) | 1.000000 (0.00005) | 1.000000 (0.00003) | 1.0e-12 | PASS |

### 8B. Cap-Hit & Evaluation-Residual Breakdown by `Arm x Group x Stratum` (`0/450` Unconverged Eval Episodes vs `EVAL_TOL = 5e-07`)

*Metric note:* `Cap Hits / 100 Sweeps` = `100 * (free_cap_hits + nudge_cap_hits) / total_sweeps`. Per-arm totals: `Sp2_ch2` = `0.000`, `SO5_ch2` = `0.000`, `SO4_ch4` = `0.000`, `SU4_ch2` = `0.000`, `SU2_ch4` = `0.000`, `U1_ch8` = `0.000`. Unconverged evaluation episodes are counted strictly against `EVAL_TOL = 5e-07` (max observed across all 450 runs = `4.9999992e-07`; converged cells formatted as `<5e-7`).

| Arm | Group | Stratum | Sweeps | Free Cap Hits | Nudge Cap Hits | Cap Hits / 100 Sweeps | Max Free/Nudge Res | Unconv Eval (`>=5e-07`) | Max Eval Res |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Sp2_ch2` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `Sp2_ch2` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `Sp2_ch2` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `Sp2_ch2` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `Sp2_ch2` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO5_ch2` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO5_ch2` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO5_ch2` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO5_ch2` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO5_ch2` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SO4_ch4` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU4_ch2` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU4_ch2` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU4_ch2` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU4_ch2` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU4_ch2` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `SU2_ch4` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |
| `U1_ch8` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <5e-7 |

## 9. Preregistration Lock, Replication Note, & External `shasum -a 256` Provenance Digests

- **Preregistration locked at (UTC):** `2026-11-26T17:10:25Z` (local and self-attested; `1s` before fresh run start)
- **Fresh cohort started (UTC):** `2026-11-26T17:10:26Z` | **Finished (UTC):** `2026-11-26T19:09:43Z` (`7157.5s`)
- **Environment:** Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`
- **Replication note:** Because HiGHS MILP uses `time_limit = 5.0s`, independent replicators should replay the archived `mask_hex` split bitmasks in `results_es32.json` rather than re-solving MILPs from scratch.
- **Audit bundle contents:** All 7 locked Round-1 files (`es32_group_tasks.py`, `ep_es32_engine.py`, `dev_sweep_es32.py`, `run_es32_falsifier.py`, `dev_sweep_es32.json`, `PREREG_LOCK.json`, `results_es32.json`) remain 100% bit-identical; `audit_extract.json` exports `ES1–ES4` `seed_diffs`, per-seed arrays for all 24 `(arm × group × stratum)` cells and `random_32`, `§4C` post-hoc contrasts, dev stage-1 per-config tables, per-seed `Sp2/E+` accuracy & homomorphism pairs, seed-367 breakdown, and all-450 manifold/C1 residual maxima.

```text
b01cda0281d9958d16b50acdf90b6a091588812941a9a10246fa32bda49445a4  es32_group_tasks.py
46e9a8fa119b6331969a12ff124cdf17b110e7e4d9727326f18567fbabfbce22  ep_es32_engine.py
a76b5a2c5d906a685cf89d785bb33f37bd38e90a01e6927148d81aa51a2ff4db  dev_sweep_es32.py
e97381b18e11c680edbe8cb891a4334ed1298ce7deb6643f720b36ebfab89def  run_es32_falsifier.py
94704c11714aff015ee63d7a7c6b3336a76b1054e3e3276d7694e35f70d9c2cf  dev_sweep_es32.json
8b1ae54907c9c4b2d772b7b93085d458ff20fe063dec8e0844f4ec1ffdc1be18  PREREG_LOCK.json
2eab11ecf38e64c6ad8891b3bb02a54a793bb851807f3b30ed10690ce181eada  results_es32.json
5cb63c42bcb50435ec6127ac03a019b61480414fb06362978c9e48493622af2d  audit_extract.json
5090787a27141b824bbe247437b3c912c770ffba8c990dd576d16161d3a40221  generate_report.py
```
