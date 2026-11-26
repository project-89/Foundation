# Living Mind Physics Experiment 1: Rank-Matched Lie-Group Control (`nonabelian_rank_control/`)

> **Provenance & Reconciliation Scope:** All tables, headline numbers, sensitivity statistics, z-partner exclusion counts, Latin-square baselines, and antipodality metrics are generated programmatically by `generate_report.py` from the locked fresh-cohort artifacts (`results.json`, `dev_sweep.json`, `PREREG_LOCK.json`), with the subsets listed in `provenance_check.log` reconciled from `raw_runs` against `REPORT.md` on disk (same codebase/libraries — reconciliation, not independent verification). `generate_report.py`, the BH-FDR adjustment (`m = 28`), the sensitivity suite, the z-partner table, the width-matched contrast, and the 8-pair element-accuracy crossover are post-hoc diagnostic/reporting analyses and are not locked in `PREREG_LOCK.json`.

## Executive Verdict & Promotable Claim

**Verdict:** **Rank does not explain the SU(2)/SO(4) difference; transport-group identity (specifically SU(2) transport) does, with mechanism open.**

*(Disclosure — T1: The prior automated verdict rule in `generate_report.py` that promoted any `R4` rejection to a co-equal headline finding was not preregistered and has been replaced with this scoped verdict.)*

### Promotable Claim (`project-89/Foundation`, `d395`)

> **d395 — rank-matched transport control (prereg Holm `m = 4`, `n = 15` fresh seeds `326-340`).** In a binary-reward EP transport learner on 8x8 group-completion tasks, the SU(2)-vs-SO(4) difference in held-out swapped-order behaviour (`d392`) is **not explained by maximal-torus rank**. On the 12-pair Q8 held-out design, SO(4) transport predicts the trained twin's label on `64.7%` (rank 4) and `100.0%` (rank 8) of held-out non-commuting cells, versus `0.0%` and `4.4%` for SU(2) at the same rank and right-transport Lie dimension (`R1`, `R2`: `15/15` seeds, Holm `p = 0.0002441`). Abelian U(1) at rank 4 behaves like SO(4) (`72.8%`). The distinguishing factor is therefore SU(2) transport specifically, not rank and not non-commutativity. On 8-pair splits at rank 4, SU(2) vs SO(4) shows a Q8/D4 crossover in sign-given-coset accuracy (`R3`: `+0.66`, `14/15`, Holm `p = 0.0002441`) and in element accuracy (overall `+0.65`, `15/15`, exploratory; 8-pair `+0.77`, `14/15`, post-hoc exploratory; rank-8 sign-given-coset replication `+0.84`, `15/15`). The direction matches Q8 subset SU(2) and D4 having no faithful image in SU(2).

**Seven Required Qualifications (must accompany any citation of `d395`):**

1. **Difference in how arms fail, not in how well they generalize (T3, T4):** On 12-pair Q8 at rank 4, **element accuracy is tied**: `SU2_ch4` = `0.144` vs `SO4_ch2` = `0.160` (`Delta = -0.017`, exact tie-perm `p = 0.729`, Wilcoxon `p = 0.761`), and **all 6 arms fall below the `0.500` Latin-completion baseline**. `SU2_ch4` predicts the central z-partner (`-y`) on **`0/960`** held-out Q8 items (vs `427/960` for `SO4_ch2`); that single exclusion mechanically produces `comm = 0.000`, 12-pair `sign|coset = 1.000` (`69/69`, resting on only `10/15` seeds because `5/15` seeds have zero coset-correct items), and the Q8 half of `R3` (`1.000`). Its 12-pair Q8 coset accuracy (`0.144`, t95 `[0.035, 0.252]`) is **not above `0.25` quotient chance** (matching `1/7 = 0.143` from excluding `z*y` and guessing among the other 7 labels), and on D4 12-pair it predicts the true label **`0/480`** times. At rank 8, `SU2_ch8` has a real 12-pair Q8 element-accuracy edge over `SO4_ch4` (`0.200` vs `0.010`, `15/0/0`, `p = 6.104e-05`), still far below `0.500`. *(Notable exploratory finding: on D4 12-pair, `SO4_ch4` scores **`0.756` [0.621, 0.891]**, the only 12-pair cell whose t95 CI exceeds the `0.500` Latin uniform-candidate baseline. `SO4_ch4` mostly adopts the group completion on D4 (`363` correct vs `115` z-partner of `480`) and the z-twisted completion on Q8 (`475/480` z-partner).)*
2. **Single 12-pair combinatorial design, no two-orientation NC witnesses on 12-pair, and coherent global z-twist (T7):** `R1`, `R2`, and `R4` rest on **one combinatorial design** (exact `2` transposed masks on both Q8 and D4, verified bit-for-bit via `mask_uint64`). Dev tuning used the exact same two 12-pair masks (`fresh` means fresh initialization and codebook, not fresh held-out design), and on the 12-pair design training never contains any non-commuting pair in both orientations (8-pair splits hold out 8 of 12 unordered NC pairs, so training can include both orientations for the remaining 4). The **non-tautological corroboration** is the held-out `2x2` center block (no trained twin): center flips are `SO4_ch4 = 115/120`, `U1_ch8 = 118/120`, `U1_ch4 = 92/120`, `SO4_ch2 = 74/120` vs `SU2_ch4 = 0/120`, `SU2_ch8 = 6/120`, demonstrating that SO(4) and U(1) adopt a coherent globally z-twisted Latin completion (no identity row, not a group table), rather than merely copying each twin.
3. **Capacity scaling (all internal dims x2), floor/ceiling coupling, and R4 fragility (T2, T5):** Doubling channels within a family doubles **rank, R Lie-dim, D_T2, U DOF, and W together** (all internal dims x2; mouth dim stays 32 — capacity scaling, not isolated rank). It substantially increases twin-matched collapse in `SO(4)` (`+0.353`, `13/0/2`, BH `q = 0.0003798`) and `U(1)` (`+0.261`, `13/0/2`, BH `q = 0.0003798`), but barely moves `SU(2)` (`R4 = +0.0444`, `16/360` items, `9/15` zero ties -> `6` effective seeds, nominal Holm `p = 0.03125` which is the floor for `n=6`, **fragile leave-one-out worst `p = 0.0625`** across any of `6` non-zero seeds). Because `SU2_ch4 comm = 0.000` on `15/15` seeds and `SO4_ch4 comm = 1.000` on `15/15` seeds, `R1` is identically `SO4_ch2`'s comm vector and **`R2 = 1 - R4` seed-by-seed** (identical `SD = 0.0658`).
4. **Mechanism is unidentified (T6):** No arm learned a group representation or anti-representation: optimal-gauge relative residuals are `0.50-0.96` across all SU(2)/SO(4) rows, and `SU(2)` center traces on Q8 are `~0` (`-0.060` to `+0.075`) rather than `-1` (required for the faithful spin representation of Q8). Hidden-state `cos(b(g,h), b(h,g))` is a **readout-coupled correlate** (`f_b` contains `W^T o`; `b_cos` and `o_cos` agree within `<= 0.069` across all 24 rows; `rev_nc == all_nc` identically on 12-pair splits; commuting-pair cosine is trivially high). 8-pair Q8 shows perfect z-partner exclusion with only weak mean antipodality (`b_cos = -0.157`; `44%` of channels `< -0.5`). Because the mean is dominated by correctly answered items, this argues against antipodality being necessary but does not settle it (`C1`/`C2`).
5. **2x width/readout/U-DOF difference at matched rank, bracketed by width-matched pair & monotonicity (T9), plus dev-grid / underfitting caveats (T7):** At matched rank, `D_T2`, `U DOF`, and `W` differ 2x; however, within-family capacity scaling monotonically increases collapse (`SO(4) ch2->ch4: +0.353`, `U(1) ch4->ch8: +0.261`), so `SO4_ch2`'s smaller width cannot cause its higher collapse, and the **width-matched exploratory pair** `SU2_ch4` vs `SO4_ch4` (both `D_T2 = 16`, `W = 512`) gives `0.000` vs `1.000` (`Delta = +1.0000`, `15/0/0`, exact tie-perm `p = 6.104e-05`, `[POST-HOC EXPLORATORY]`; trades rank matching for width matching — rank 4 vs 8, R Lie dim 12 vs 24, operator DOF 192 vs 288; the rank change within SU(2) is bracketed by `R4 = +0.044`; floor vs ceiling, so the test is degenerate, `p =` the `n = 15` floor). Dev grids were 1-D diagonals (`SO4_ch2` selected at min edge `cfg 0`, its least-collapsing config `0.667`; `SO4_ch4`/`U1_ch4` at max edge); `SO4_ch2` underfits (`Q8` mean train `0.914`, 12-pair seed min `0.594`, ep min `0.333`, Q8 held-out rising from `0.212` at sw300 to `0.318` at sw600); and `U(1)` uses 2-dim rather than 4-dim mouth quartic blocks.
6. **EP gradcheck scope & cap-hit disclosure (T8):** EP gradchecks were run on **seed `326` only, one batch per checkpoint, `12` random directions per block**. On those checked batches, production finite-beta (`beta = 0.01, tol = 1e-6`) gave `min_cos >= 0.99907`, `max_rel_err <= 0.0432` (`SO4_ch2` sw600 `R_tan = 0.0432`), vs ideal regime (`beta = 1e-3, tol = 1e-12`) `cos >= 0.9999999`, `rel_err <= 0.00039` (prod/ideal ratio `112-118x` across blocks — consistent with `O(beta^2)` finite-beta bias at a soft-mode checkpoint, though tolerance error is not ruled out). Batches hitting the relaxation step cap were **never gradchecked** (`SO4_ch2`: `80` free / `145` nudge cap hits out of `108,000` sweeps, `0.13%`, max residual `6.2e-03`).
7. **Local-only preregistration lock (T12):** The lock was local only. That it preceded the fresh run is self-attested and cannot be proven after the fact. The promotion commit anchors these artifacts' contents only from commit time forward.

## 1. Exact Rank-Matched & Right-Transport Lie-Dimension-Matched 2x2 Design

All non-Abelian arms share the neutral unconstrained linear readout `R_lin` and the unified Numba `R^4` damped inertial oscillator relaxation kernel (`tol = 1e-6`, `beta = 0.01`, exact embedding-Gram normalized tangent updates). Abelian `U(1)` arms use `U1_lin` and `R^2`-pair quartic blocks (note: `U(1)`'s 2-dim vs 4-dim mouth quartic differs from the `R^4` arms and affects only `U(1)` contrasts). Matching BOTH maximal-torus rank AND right-transport Lie-algebra dimension (`R(g)` DOF) between `SU(2)` and `SO(4)` gives 2x larger `D_T2`, `U` DOF, and `W` params in `SU(2)` at matched rank (logged below and bracketed in §5B via the width-matched `SU2_ch4` vs `SO4_ch4` contrast + within-family monotonicity).

| Arm | Transport | Channels | Torus Rank | R(g) Lie Dim | U(g) DOF/sym | D_T2 | op DOF Total | W Params | Total Params | Gram_R |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2_ch4__R_lin` | SU2 | 4 | 4 | 12 | 12 | 16 | 192 | 512 | 704 | 4.0 |
| `SO4_ch2__R_lin` | SO4 | 2 | 4 | 12 | 6 | 8 | 144 | 256 | 400 | 1.0 |
| `U1_ch4` | U1 | 4 | 4 | 4 | 4 | 8 | 64 | 128 | 192 | 1.0 |
| `SU2_ch8__R_lin` | SU2 | 8 | 8 | 24 | 24 | 32 | 384 | 1024 | 1408 | 4.0 |
| `SO4_ch4__R_lin` | SO4 | 4 | 8 | 24 | 12 | 16 | 288 | 512 | 800 | 1.0 |
| `U1_ch8` | U1 | 8 | 8 | 8 | 8 | 16 | 128 | 256 | 384 | 1.0 |

## 2. Dev Hyperparameter Tuning & Sensitivity (Dev Seeds 101-105 ONLY)

Hyperparameters were selected strictly on Q8 dev seeds `101-105` (Stage 1: `101-103`, Top-2 -> Stage 2: `104-105`, 1x 8-pair + 1x 12-pair per seed) by balanced Q8 held-out accuracy among configs passing `dev101_12p_min_cos >= 0.99`. D4 dev sensitivity (seeds `101-102`) was archived separately and never used for selection. **Grid-shape disclosure (T7):** Each grid is a 1-D diagonal sweep through `(lr_W, lr_op, wd_W)`. `SO4_ch2` won at the min-edge (`cfg 0`), which is also its least-collapsing dev config (`comm12 = 0.667` in Stage 1 / `0.717` in Dev-5); `SO4_ch4` and `U1_ch4` won at the max-edge. Also note that Q8 dev splits used the exact same two transposed 12-pair masks as the fresh cohort.

### 2A. Selected Frozen Hyperparameters & Q8 Dev-5 Summary

| Arm | Sel Cfg | Boundary? | lr_W | lr_op | wd_W | temp | Dev5 Q8 ho | Dev5 8p | Dev5 12p | Dev5 comm12 | Dev5 train | dev101 min_cos | dev101 max_rel_err |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2_ch4__R_lin` | 2 | interior | 0.12 | 3.20 | 0.075 | 0.10 | 0.362 | 0.675 | 0.050 | 0.000 | 0.956 | 1.00000 | 0.0017 |
| `SO4_ch2__R_lin` | 0 | min-edge (cfg 0) | 0.18 | 1.20 | 0.040 | 0.10 | 0.394 | 0.650 | 0.138 | 0.717 | 0.881 | 1.00000 | 0.0015 |
| `U1_ch4` | 4 | max-edge (cfg 4) | 0.07 | 2.60 | 0.135 | 0.10 | 0.312 | 0.600 | 0.025 | 0.683 | 0.865 | 1.00000 | 0.0036 |
| `SU2_ch8__R_lin` | 1 | interior | 0.15 | 2.20 | 0.055 | 0.12 | 0.431 | 0.600 | 0.263 | 0.067 | 1.000 | 1.00000 | 0.0019 |
| `SO4_ch4__R_lin` | 5 | max-edge (cfg 5) | 0.06 | 6.40 | 0.120 | 0.10 | 0.375 | 0.750 | 0.000 | 1.000 | 1.000 | 1.00000 | 0.0019 |
| `U1_ch8` | 3 | interior | 0.09 | 2.10 | 0.110 | 0.10 | 0.406 | 0.762 | 0.050 | 0.917 | 0.994 | 1.00000 | 0.0027 |

### 2B. Complete Stage-1 Q8 Dev Grid Sensitivity (All 6 Arms, Dev Seeds 101-103)

| Arm | Cfg | lr_W | lr_op | wd_W | Q8 ho | Q8 8p | Q8 12p | Q8 comm12 | Q8 train | dev101 min_cos | dev101 max_rel | Selected? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `SU2_ch4__R_lin` | 0 | 0.18 | 1.20 | 0.040 | 0.490 | 0.750 | 0.229 | 0.000 | 0.958 | 0.99971 | 0.0252 | no |
| `SU2_ch4__R_lin` | 1 | 0.15 | 2.20 | 0.055 | 0.490 | 0.958 | 0.021 | 0.000 | 1.000 | 1.00000 | 0.0011 | no |
| `SU2_ch4__R_lin` | 2 | 0.12 | 3.20 | 0.075 | 0.490 | 0.896 | 0.083 | 0.000 | 1.000 | 1.00000 | 0.0017 | **YES** |
| `SU2_ch4__R_lin` | 3 | 0.10 | 4.40 | 0.090 | 0.417 | 0.771 | 0.062 | 0.000 | 1.000 | 1.00000 | 0.0021 | no |
| `SU2_ch4__R_lin` | 4 | 0.08 | 5.40 | 0.100 | 0.479 | 0.938 | 0.021 | 0.000 | 1.000 | 1.00000 | 0.0023 | no |
| `SU2_ch4__R_lin` | 5 | 0.06 | 6.40 | 0.120 | 0.479 | 0.958 | 0.000 | 0.000 | 1.000 | 1.00000 | 0.0026 | no |
| `SO4_ch2__R_lin` | 0 | 0.18 | 1.20 | 0.040 | 0.458 | 0.708 | 0.208 | 0.667 | 0.885 | 1.00000 | 0.0015 | **YES** |
| `SO4_ch2__R_lin` | 1 | 0.15 | 2.20 | 0.055 | 0.292 | 0.562 | 0.021 | 0.944 | 0.979 | 1.00000 | 0.0022 | no |
| `SO4_ch2__R_lin` | 2 | 0.12 | 3.20 | 0.075 | 0.250 | 0.500 | 0.000 | 0.806 | 0.976 | 1.00000 | 0.0018 | no |
| `SO4_ch2__R_lin` | 3 | 0.10 | 4.40 | 0.090 | 0.177 | 0.354 | 0.000 | 0.972 | 0.979 | 1.00000 | 0.0021 | no |
| `SO4_ch2__R_lin` | 4 | 0.08 | 5.40 | 0.100 | 0.156 | 0.271 | 0.042 | 0.806 | 0.997 | 1.00000 | 0.0017 | no |
| `SO4_ch2__R_lin` | 5 | 0.06 | 6.40 | 0.120 | 0.229 | 0.396 | 0.062 | 0.722 | 0.986 | 0.99997 | 0.0119 | no |
| `U1_ch4` | 0 | 0.18 | 0.80 | 0.040 | 0.104 | 0.208 | 0.000 | 0.667 | 0.806 | 1.00000 | 0.0022 | no |
| `U1_ch4` | 1 | 0.14 | 1.20 | 0.060 | 0.188 | 0.333 | 0.042 | 0.778 | 0.830 | 1.00000 | 0.0031 | no |
| `U1_ch4` | 2 | 0.11 | 1.60 | 0.085 | 0.240 | 0.479 | 0.000 | 0.889 | 0.892 | 1.00000 | 0.0023 | no |
| `U1_ch4` | 3 | 0.09 | 2.10 | 0.110 | 0.312 | 0.625 | 0.000 | 0.917 | 0.889 | 1.00000 | 0.0027 | no |
| `U1_ch4` | 4 | 0.07 | 2.60 | 0.135 | 0.323 | 0.646 | 0.000 | 0.722 | 0.872 | 1.00000 | 0.0036 | **YES** |
| `SU2_ch8__R_lin` | 0 | 0.18 | 1.20 | 0.040 | 0.312 | 0.542 | 0.083 | 0.194 | 1.000 | 1.00000 | 0.0014 | no |
| `SU2_ch8__R_lin` | 1 | 0.15 | 2.20 | 0.055 | 0.354 | 0.542 | 0.167 | 0.111 | 1.000 | 1.00000 | 0.0019 | **YES** |
| `SU2_ch8__R_lin` | 2 | 0.12 | 3.20 | 0.075 | 0.354 | 0.500 | 0.208 | 0.083 | 1.000 | 1.00000 | 0.0015 | no |
| `SU2_ch8__R_lin` | 3 | 0.10 | 4.40 | 0.090 | 0.260 | 0.375 | 0.146 | 0.000 | 1.000 | 1.00000 | 0.0016 | no |
| `SU2_ch8__R_lin` | 4 | 0.08 | 5.40 | 0.100 | 0.312 | 0.396 | 0.229 | 0.000 | 1.000 | 1.00000 | 0.0020 | no |
| `SU2_ch8__R_lin` | 5 | 0.06 | 6.40 | 0.120 | 0.354 | 0.688 | 0.021 | 0.000 | 1.000 | 1.00000 | 0.0015 | no |
| `SO4_ch4__R_lin` | 0 | 0.18 | 1.20 | 0.040 | 0.250 | 0.479 | 0.021 | 0.944 | 0.986 | 1.00000 | 0.0006 | no |
| `SO4_ch4__R_lin` | 1 | 0.15 | 2.20 | 0.055 | 0.250 | 0.500 | 0.000 | 1.000 | 1.000 | 1.00000 | 0.0009 | no |
| `SO4_ch4__R_lin` | 2 | 0.12 | 3.20 | 0.075 | 0.312 | 0.625 | 0.000 | 0.944 | 1.000 | 1.00000 | 0.0012 | no |
| `SO4_ch4__R_lin` | 3 | 0.10 | 4.40 | 0.090 | 0.312 | 0.625 | 0.000 | 1.000 | 1.000 | 1.00000 | 0.0028 | no |
| `SO4_ch4__R_lin` | 4 | 0.08 | 5.40 | 0.100 | 0.385 | 0.771 | 0.000 | 1.000 | 1.000 | 1.00000 | 0.0018 | no |
| `SO4_ch4__R_lin` | 5 | 0.06 | 6.40 | 0.120 | 0.438 | 0.875 | 0.000 | 1.000 | 1.000 | 1.00000 | 0.0019 | **YES** |
| `U1_ch8` | 0 | 0.18 | 0.80 | 0.040 | 0.323 | 0.646 | 0.000 | 1.000 | 0.993 | 0.99997 | 0.0077 | no |
| `U1_ch8` | 1 | 0.14 | 1.20 | 0.060 | 0.458 | 0.812 | 0.104 | 0.889 | 0.997 | 1.00000 | 0.0028 | no |
| `U1_ch8` | 2 | 0.11 | 1.60 | 0.085 | 0.385 | 0.771 | 0.000 | 1.000 | 0.993 | 1.00000 | 0.0044 | no |
| `U1_ch8` | 3 | 0.09 | 2.10 | 0.110 | 0.500 | 0.917 | 0.083 | 0.861 | 1.000 | 1.00000 | 0.0027 | **YES** |
| `U1_ch8` | 4 | 0.07 | 2.60 | 0.135 | 0.396 | 0.792 | 0.000 | 1.000 | 1.000 | 1.00000 | 0.0022 | no |

### 2C. Archived D4 Dev Sensitivity (Dev Seeds 101-102, Never Used for Selection)

| Arm | Cfg | Q8 Winner? | D4 ho | D4 8p | D4 12p | D4 8p sign-given-coset | D4 train |
|---|---:|---|---:|---:|---:|---:|---:|
| `SU2_ch4__R_lin` | 0 | no | 0.062 | 0.125 | 0.000 | 0.500 | 0.974 |
| `SU2_ch4__R_lin` | 2 | **YES** | 0.000 | 0.000 | 0.000 | 0.000 | 0.979 |
| `SU2_ch4__R_lin` | 5 | no | 0.016 | 0.031 | 0.000 | 0.125 | 0.990 |
| `SO4_ch2__R_lin` | 0 | **YES** | 0.422 | 0.531 | 0.312 | 0.850 | 0.844 |
| `SO4_ch2__R_lin` | 5 | no | 0.391 | 0.688 | 0.094 | 1.000 | 0.969 |
| `U1_ch4` | 0 | no | 0.188 | 0.344 | 0.031 | 0.524 | 0.745 |
| `U1_ch4` | 4 | **YES** | 0.375 | 0.562 | 0.188 | 0.818 | 0.922 |
| `SU2_ch8__R_lin` | 0 | no | 0.094 | 0.156 | 0.031 | 0.625 | 1.000 |
| `SU2_ch8__R_lin` | 1 | **YES** | 0.062 | 0.062 | 0.062 | 0.286 | 1.000 |
| `SU2_ch8__R_lin` | 5 | no | 0.062 | 0.125 | 0.000 | 0.400 | 1.000 |
| `SO4_ch4__R_lin` | 0 | no | 0.719 | 0.938 | 0.500 | 1.000 | 1.000 |
| `SO4_ch4__R_lin` | 5 | **YES** | 0.797 | 0.938 | 0.656 | 1.000 | 1.000 |
| `U1_ch8` | 0 | no | 0.312 | 0.594 | 0.031 | 0.704 | 0.953 |
| `U1_ch8` | 3 | **YES** | 0.328 | 0.656 | 0.000 | 0.808 | 0.990 |
| `U1_ch8` | 4 | no | 0.422 | 0.844 | 0.000 | 0.931 | 1.000 |

## 3. EP Gradient Fidelity (Seed 326, 1 Batch/Checkpoint, 12 Directions) & Convergence

**Coverage qualification (T8):** Finite-difference EP gradchecks were run on **seed `326` only, one batch per checkpoint (`init`, `Q8 sw200`, `Q8 sw600`, `D4 sw600`), and `12` random tangent directions per block**. Across all 36 checked arm x checkpoint x regime evaluations, production finite-beta (`beta = 0.01`, `tol = 1e-6`) achieved `min_cos >= 0.99907` and `max_rel_err <= 0.0432` (ideal regime `beta = 1e-3, tol = 1e-12`: `min_cos >= 0.9999999`, `max_rel_err <= 0.00039`). 

**Diagnostic of `SO4_ch2__R_lin` sw600 (`rel_err = 0.0432`):** On the exact same checkpoint and batch in the ideal regime, `cos = 0.99999993` and `rel_err = 0.00039` (consistent with no gradient-formula error above ~4e-4 on this batch). The production/ideal error ratio is `118.2x` (`W`), `114.5x` (`U_tan`), `111.7x` (`R_tan`), matching the `~100x` `O(beta^2)` scaling for `10x` larger `beta` at a soft-mode checkpoint (ideal relaxation took `1128/807/907` steps and production `+/-` took `145/435` steps), though tolerance error (`res / (lambda_min * 2 * beta)`) is not ruled out without follow-up test `C4`. Batches where relaxation hit the `2500`-step cap were **not gradchecked** (see §3B: `SO4_ch2` hit `80` free / `145` nudge cap hits, `0.13%` of sweeps, max residual `6.2e-03`).

| Arm | Checkpoint | Regime | Batch | W cos (rel_err) | U_tan cos (rel_err) | R_tan cos (rel_err) | max_res | min_SO4_det |
|---|---|---|---|---|---|---|---|---|
| `SU2_ch4__R_lin` | `init` | `ideal` | `synthetic_16` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | n/a |
| `SU2_ch4__R_lin` | `init` | `finite_beta_prod` | `synthetic_16` | 1.00000 (0.0009) | 1.00000 (0.0010) | 1.00000 (0.0012) | 1.0e-06 | n/a |
| `SU2_ch4__R_lin` | `trained_q8_12p_s326_sw200` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0013) | 1.00000 (0.0027) | 1.00000 (0.0020) | 1.0e-06 | n/a |
| `SU2_ch4__R_lin` | `trained_q8_12p_s326_sw600` | `ideal` | `real_train_batch_48` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | n/a |
| `SU2_ch4__R_lin` | `trained_q8_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0025) | 1.00000 (0.0018) | 1.00000 (0.0019) | 1.0e-06 | n/a |
| `SU2_ch4__R_lin` | `trained_d4_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0016) | 1.00000 (0.0021) | 1.00000 (0.0029) | 1.0e-06 | n/a |
| `SO4_ch4__R_lin` | `init` | `ideal` | `synthetic_16` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | 1.000000 |
| `SO4_ch4__R_lin` | `init` | `finite_beta_prod` | `synthetic_16` | 1.00000 (0.0006) | 1.00000 (0.0019) | 1.00000 (0.0011) | 1.0e-06 | 1.000000 |
| `SO4_ch4__R_lin` | `trained_q8_12p_s326_sw200` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0009) | 1.00000 (0.0018) | 1.00000 (0.0015) | 1.0e-06 | 1.000000 |
| `SO4_ch4__R_lin` | `trained_q8_12p_s326_sw600` | `ideal` | `real_train_batch_48` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | 1.000000 |
| `SO4_ch4__R_lin` | `trained_q8_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0004) | 1.00000 (0.0010) | 1.00000 (0.0009) | 1.0e-06 | 1.000000 |
| `SO4_ch4__R_lin` | `trained_d4_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0012) | 1.00000 (0.0015) | 1.00000 (0.0010) | 1.0e-06 | 1.000000 |
| `U1_ch4` | `init` | `ideal` | `synthetic_16` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | n/a |
| `U1_ch4` | `init` | `finite_beta_prod` | `synthetic_16` | 1.00000 (0.0005) | 1.00000 (0.0006) | 1.00000 (0.0006) | 1.0e-06 | n/a |
| `U1_ch4` | `trained_q8_12p_s326_sw200` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0008) | 1.00000 (0.0016) | 1.00000 (0.0010) | 1.0e-06 | n/a |
| `U1_ch4` | `trained_q8_12p_s326_sw600` | `ideal` | `real_train_batch_48` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | n/a |
| `U1_ch4` | `trained_q8_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0039) | 1.00000 (0.0038) | 1.00000 (0.0037) | 1.0e-06 | n/a |
| `U1_ch4` | `trained_d4_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0035) | 1.00000 (0.0025) | 1.00000 (0.0027) | 1.0e-06 | n/a |
| `SU2_ch8__R_lin` | `init` | `ideal` | `synthetic_16` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 9.9e-13 | n/a |
| `SU2_ch8__R_lin` | `init` | `finite_beta_prod` | `synthetic_16` | 1.00000 (0.0008) | 1.00000 (0.0013) | 1.00000 (0.0005) | 1.0e-06 | n/a |
| `SU2_ch8__R_lin` | `trained_q8_12p_s326_sw200` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0015) | 1.00000 (0.0009) | 1.00000 (0.0022) | 1.0e-06 | n/a |
| `SU2_ch8__R_lin` | `trained_q8_12p_s326_sw600` | `ideal` | `real_train_batch_48` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | n/a |
| `SU2_ch8__R_lin` | `trained_q8_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0009) | 1.00000 (0.0012) | 1.00000 (0.0009) | 1.0e-06 | n/a |
| `SU2_ch8__R_lin` | `trained_d4_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0009) | 1.00000 (0.0014) | 1.00000 (0.0021) | 1.0e-06 | n/a |
| `SO4_ch2__R_lin` | `init` | `ideal` | `synthetic_16` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 9.9e-13 | 1.000000 |
| `SO4_ch2__R_lin` | `init` | `finite_beta_prod` | `synthetic_16` | 1.00000 (0.0015) | 1.00000 (0.0027) | 1.00000 (0.0025) | 9.9e-07 | 1.000000 |
| `SO4_ch2__R_lin` | `trained_q8_12p_s326_sw200` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0017) | 0.99999 (0.0040) | 0.99999 (0.0053) | 1.0e-06 | 1.000000 |
| `SO4_ch2__R_lin` | `trained_q8_12p_s326_sw600` | `ideal` | `real_train_batch_48` | 1.00000 (0.0001) | 1.00000 (0.0003) | 1.00000 (0.0004) | 1.0e-12 | 1.000000 |
| `SO4_ch2__R_lin` | `trained_q8_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 0.99994 (0.0114) | 0.99958 (0.0304) | 0.99907 (0.0432) | 1.0e-06 | 1.000000 |
| `SO4_ch2__R_lin` | `trained_d4_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0039) | 0.99999 (0.0066) | 0.99999 (0.0049) | 1.0e-06 | 1.000000 |
| `U1_ch8` | `init` | `ideal` | `synthetic_16` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 9.8e-13 | n/a |
| `U1_ch8` | `init` | `finite_beta_prod` | `synthetic_16` | 1.00000 (0.0006) | 1.00000 (0.0010) | 1.00000 (0.0007) | 1.0e-06 | n/a |
| `U1_ch8` | `trained_q8_12p_s326_sw200` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0018) | 1.00000 (0.0009) | 1.00000 (0.0029) | 1.0e-06 | n/a |
| `U1_ch8` | `trained_q8_12p_s326_sw600` | `ideal` | `real_train_batch_48` | 1.00000 (0.0001) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | n/a |
| `U1_ch8` | `trained_q8_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 0.99998 (0.0060) | 1.00000 (0.0029) | 1.00000 (0.0026) | 1.0e-06 | n/a |
| `U1_ch8` | `trained_d4_12p_s326_sw600` | `finite_beta_prod` | `real_train_batch_48` | 1.00000 (0.0009) | 1.00000 (0.0014) | 1.00000 (0.0014) | 1.0e-06 | n/a |

### 3B. Fresh-Cohort Relaxation Convergence & Cap-Hit Telemetry (180 Episodes = 108,000 Sweeps/Arm)

| Arm | Med Free Steps | Med Nudge Steps | Max Free Res | Max Nudge Res | Free Cap Hits | Nudge Cap Hits (% sweeps) | Max Eval Res | Max Eval Steps |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2_ch4__R_lin` | 170.5 | 108.5 | 1.9e-03 | 1.3e-03 | 28 | 54 (0.050%) | 1.0e-06 | 1385 |
| `SO4_ch2__R_lin` | 177.0 | 123.0 | 5.6e-03 | 6.2e-03 | 80 | 145 (0.134%) | 1.0e-06 | 2594 |
| `U1_ch4` | 133.0 | 89.0 | 1.0e-06 | 4.2e-05 | 0 | 1 (0.001%) | 1.0e-06 | 178 |
| `SU2_ch8__R_lin` | 163.0 | 96.0 | 2.3e-05 | 6.9e-04 | 3 | 14 (0.013%) | 1.0e-06 | 831 |
| `SO4_ch4__R_lin` | 148.0 | 91.0 | 1.0e-06 | 1.0e-06 | 0 | 0 (0.000%) | 1.0e-06 | 299 |
| `U1_ch8` | 142.0 | 95.0 | 1.0e-06 | 1.5e-05 | 0 | 2 (0.002%) | 1.0e-06 | 384 |

## 4. Pre-Registered Primary Holm-Bonferroni Family (R1-R4, n=15 Fresh Seeds 326-340)

**Statistical & Dependency Notes (T2, T5, T11):** (i) Exact tie-corrected permutation `p` (with `round(12)` rational tie-rounding) is the exact non-parametric p-value in the presence of ties (`scipy.wilcoxon(method='exact')` uses the untied null distribution; both agree identically on `R1-R4` here). (ii) `*` Locked JSON key `R4_pure_rank_SU2_Q8_12p_comm_ch8_vs_ch4` is relabelled **Capacity Scaling (all internal dims x2)** because `ch4 -> ch8` doubles rank, R-dim, `D_T2`, `U DOF`, and `W` together (mouth dim stays 32). (iii) **Floor/ceiling coupling (T5):** `SU2_ch4 comm = 0.000` on `15/15` seeds and `SO4_ch4 comm = 1.000` on `15/15` seeds, so `R1` equals `SO4_ch2`'s comm vector and **`R2 = 1 - R4` seed-by-seed** (identical `SD = 0.0658`).

| ID | Contrast | n | Mean +/- SD | Median [IQR] | t95 CI | Signs (+/-/0) | W | Exact Tie-Perm p | Holm Tie-Perm p | Exact Wilcoxon p | Holm Wilcoxon p | Reject (0.05) |
|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **R1** | Rank-4 Transport Contrast: `comm(SO4_ch2) - comm(SU2_ch4)` (12-pair Q8) | 15 | +0.6472 +/- 0.2303 | +0.6667 [+0.5208, +0.7917] | [0.5197, 0.7748] | 15/0/0 | 0.0 | 2/32768 (6.10352e-05) | 0.000244141 | 6.10352e-05 | 0.000244141 | **YES** |
| **R2** | Rank-8 Transport Contrast: `comm(SO4_ch4) - comm(SU2_ch8)` (12-pair Q8) | 15 | +0.9556 +/- 0.0658 | +1.0000 [+0.9167, +1.0000] | [0.9191, 0.9920] | 15/0/0 | 0.0 | 2/32768 (6.10352e-05) | 0.000244141 | 6.10352e-05 | 0.000244141 | **YES** |
| **R3** | Rank-4 Crossover: `[(SU2_ch4 - SO4_ch2)_Q8] - [(SU2_ch4 - SO4_ch2)_D4]` (8-pair sign-given-coset) | 15 | +0.6552 +/- 0.4099 | +0.4881 [+0.4565, +0.8755] | [0.4282, 0.8822] | 14/1/0 | 1.0 | 4/32768 (0.00012207) | 0.000244141 | 0.00012207 | 0.000244141 | **YES** |
| **R4** | Capacity Scaling in SU(2) (all internal dims x2): `comm(SU2_ch8) - comm(SU2_ch4)` (12-pair Q8)* | 15 | +0.0444 +/- 0.0658 | +0.0000 [+0.0000, +0.0833] | [0.0080, 0.0809] | 6/0/9 | 0.0 | 2/64 (0.03125) | 0.03125 | 0.03125 | 0.03125 | **YES** |

### 4B. Primary Sensitivity Suite (Post-Hoc: Sign Test, Exact Tie-Perm, Pratt, Paired-t, Leave-One-Out)

*(Note: In `scipy.stats.wilcoxon(zero_method='pratt')`, R3 uses the exact distribution while R1, R2, and R4 fall back to the normal approximation due to ties/zeros.)*

| ID | Sign Test p | Exact Tie-Perm (round 12) | Pratt Wilcoxon p (R3 exact; R1/R2/R4 normal approx) | Paired-t p | LOO Worst Tie-Perm p | LOO Worst Tied Seeds |
|---|---:|---|---:|---:|---:|---|
| **R1** | 6.10352e-05 | 2/32768 (6.10352e-05) | 0.000648385 | 3.2397e-08 | 0.00012207 | any of 15 seeds (326..) |
| **R2** | 6.10352e-05 | 2/32768 (6.10352e-05) | 0.000473072 | 6.79259e-18 | 0.00012207 | any of 15 seeds (326..) |
| **R3** | 0.000976562 | 4/32768 (0.00012207) | 0.00012207 | 2.35127e-05 | 0.000244141 | any of 14 seeds (327..) |
| **R4** | 0.03125 | 2/64 (0.03125) | 0.0151467 | 0.0203623 | 0.0625 | any of 6 seeds (327..) |

### 4C. R3 Companion Diagnostics: Per-Seed 8-Pair Coset Denominators & Robust Crossover Companions (T10)

`sign | coset` conditions on coset-correct subsets that vary across arms (`SU2_ch4` D4 denominators drop as low as `3/32`, median `10.0/32`), and its Q8 half (`1.000`) is a ceiling from `0/960` z-partner exclusion. Three unconditioned/replicated crossover companions all agree in direction and magnitude:

- **Overall element-accuracy crossover (`SU2_ch4 vs SO4_ch2`, Q8 vs D4, pre-specified exploratory):** `+0.6500 +/- 0.2776`, `t95 = [0.4963, 0.8037]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05` (BH `q = 0.00013146`).
- **8-pair element-accuracy crossover (`SU2_ch4 vs SO4_ch2`, Q8 vs D4, `[POST-HOC EXPLORATORY]`):** `+0.7708 +/- 0.4309`, `t95 = [0.5322, 1.0094]`, signs `14/1/0`, exact tie-perm `p = 0.00012207`.
- **Rank-8 `sign | coset` crossover replication (`SU2_ch8 vs SO4_ch4`, Q8 vs D4, pre-specified exploratory):** `+0.8395 +/- 0.2124`, `t95 = [0.7218, 0.9571]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05` (BH `q = 0.00013146`).

| Group | Arm | 8-Pair Seed Coset Denom Min / Med / Max (of 32) | Zero-Denom Seeds | Seed sign-given-coset | Pooled sign-given-coset |
|---|---|---:|---:|---:|---:|
| Q8 | `SU2_ch4__R_lin` | 18 / 28.0 / 32 | 0/15 | 1.000 | 1.000 |
| Q8 | `SO4_ch2__R_lin` | 17 / 25.0 / 28 | 0/15 | 0.647 | 0.653 |
| Q8 | `U1_ch4` | 13 / 25.0 / 32 | 0/15 | 0.658 | 0.652 |
| Q8 | `SU2_ch8__R_lin` | 5 / 19.0 / 26 | 0/15 | 0.950 | 0.952 |
| Q8 | `SO4_ch4__R_lin` | 17 / 27.0 / 32 | 0/15 | 0.585 | 0.595 |
| Q8 | `U1_ch8` | 18 / 32.0 / 32 | 0/15 | 0.753 | 0.758 |
| D4 | `SU2_ch4__R_lin` | 3 / 10.0 / 32 | 0/15 | 0.625 | 0.731 |
| D4 | `SO4_ch2__R_lin` | 13 / 24.0 / 32 | 0/15 | 0.928 | 0.929 |
| D4 | `U1_ch4` | 18 / 27.0 / 31 | 0/15 | 0.592 | 0.592 |
| D4 | `SU2_ch8__R_lin` | 4 / 10.0 / 19 | 0/15 | 0.508 | 0.525 |
| D4 | `SO4_ch4__R_lin` | 27 / 32.0 / 32 | 0/15 | 0.982 | 0.983 |
| D4 | `U1_ch8` | 20 / 29.0 / 32 | 0/15 | 0.728 | 0.726 |

## 5. Pre-Specified Substantive Secondary Contrasts (`m = 28`, BH-FDR) & Width-Matched Bracketing

*(T11: The 6 random-table leak-detector null tests are split OUT of the substantive BH-FDR family and reported separately in §8. BH-FDR `q`-values below are computed over the `m = 28` substantive secondary contrasts using `round(12)` exact tie-corrected permutation `p`-values. Within-family `ch4 vs ch8` / `ch2 vs ch4` contrasts are labelled **capacity scaling (all internal dims x2)** — T2, N11.)*

| Contrast (Locked Key) | Description | n | Mean +/- SD | t95 CI | Signs (+/-/0) | Exact Tie-Perm p | Exact Wilcoxon p | BH-FDR q (m=28) |
|---|---|---:|---|---|---:|---:|---:|---:|
| `rank_SO4_Q8_12p_comm_ch4_vs_ch2` | Capacity scaling (all internal dims x2) in SO(4): Q8 12p comm `ch4 - ch2` | 15 | +0.3528 +/- 0.2303 | [0.225, 0.480] | 13/0/2 | 0.000244141 | 0.000244141 | 0.000379774 |
| `rank_U1_Q8_12p_comm_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in U(1): Q8 12p comm `ch8 - ch4` | 15 | +0.2611 +/- 0.1866 | [0.158, 0.364] | 13/0/2 | 0.000244141 | 0.000244141 | 0.000379774 |
| `rank_SU2_Q8_12p_ho_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in SU(2): Q8 12p elem acc `ch8 - ch4` | 15 | +0.0563 +/- 0.2798 | [-0.099, 0.211] | 10/4/1 | 0.417114 | 0.42627 | 0.432563 |
| `rank_SO4_Q8_12p_ho_ch4_vs_ch2` | Capacity scaling (all internal dims x2) in SO(4): Q8 12p elem acc `ch4 - ch2` | 15 | -0.1500 +/- 0.1650 | [-0.241, -0.059] | 0/14/1 | 0.00012207 | 0.00012207 | 0.000227865 |
| `rank_U1_Q8_12p_ho_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in U(1): Q8 12p elem acc `ch8 - ch4` | 15 | -0.0979 +/- 0.0898 | [-0.148, -0.048] | 0/12/3 | 0.000488281 | 0.000488281 | 0.000719572 |
| `rank_SU2_Q8_12p_coset_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in SU(2): Q8 12p coset acc `ch8 - ch4` | 15 | +0.1021 +/- 0.2882 | [-0.058, 0.262] | 11/4/0 | 0.235046 | 0.25238 | 0.253127 |
| `rank_U1_Q8_12p_coset_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in U(1): Q8 12p coset acc `ch8 - ch4` | 15 | +0.1521 +/- 0.1484 | [0.070, 0.234] | 13/0/2 | 0.000244141 | 0.000244141 | 0.000379774 |
| `rank8_8p_sgc_crossover_SU2_ch8_vs_SO4_ch4` | Rank-8 8p sign-given-coset crossover: `SU2_ch8 vs SO4_ch4` (Q8 vs D4) | 15 | +0.8395 +/- 0.2124 | [0.722, 0.957] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `R3_arm_Q8_8p_sgc_SU2_ch4_vs_SO4_ch2` | R3 arm Q8 8p sign-given-coset: `SU2_ch4 - SO4_ch2` | 15 | +0.3531 +/- 0.2007 | [0.242, 0.464] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `R3_arm_D4_8p_sgc_SU2_ch4_vs_SO4_ch2` | R3 arm D4 8p sign-given-coset: `SU2_ch4 - SO4_ch2` | 15 | -0.3021 +/- 0.3184 | [-0.478, -0.126] | 3/11/1 | 0.00170898 | 0.00170898 | 0.00227865 |
| `rank8_arm_Q8_8p_sgc_SU2_ch8_vs_SO4_ch4` | Rank-8 arm Q8 8p sign-given-coset: `SU2_ch8 - SO4_ch4` | 15 | +0.3657 +/- 0.1492 | [0.283, 0.448] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `rank8_arm_D4_8p_sgc_SU2_ch8_vs_SO4_ch4` | Rank-8 arm D4 8p sign-given-coset: `SU2_ch8 - SO4_ch4` | 15 | -0.4738 +/- 0.1822 | [-0.575, -0.373] | 0/15/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `rank4_overall_ho_crossover_SU2_ch4_vs_SO4_ch2` | Rank-4 overall element-acc crossover: `SU2_ch4 vs SO4_ch2` (Q8 vs D4) | 15 | +0.6500 +/- 0.2776 | [0.496, 0.804] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `rank8_overall_ho_crossover_SU2_ch8_vs_SO4_ch4` | Rank-8 overall element-acc crossover: `SU2_ch8 vs SO4_ch4` (Q8 vs D4) | 15 | +0.8573 +/- 0.1962 | [0.749, 0.966] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `rank4_Q8_12p_ho_SU2_ch4_vs_SO4_ch2` | Rank-4 Q8 12p element accuracy: `SU2_ch4 - SO4_ch2` | 15 | -0.0167 +/- 0.2716 | [-0.167, 0.134] | 5/9/1 | 0.72876 | 0.760864 | 0.72876 |
| `rank8_Q8_12p_ho_SU2_ch8_vs_SO4_ch4` | Rank-8 Q8 12p element accuracy: `SU2_ch8 - SO4_ch4` | 15 | +0.1896 +/- 0.1395 | [0.112, 0.267] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `rank4_Q8_12p_comm_U1_ch4_vs_SU2_ch4` | Rank-4 Q8 12p comm: `U1_ch4 - SU2_ch4` | 15 | +0.7278 +/- 0.1947 | [0.620, 0.836] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `rank8_Q8_12p_comm_U1_ch8_vs_SU2_ch8` | Rank-8 Q8 12p comm: `U1_ch8 - SU2_ch8` | 15 | +0.9444 +/- 0.0750 | [0.903, 0.986] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `antipodality_bcos_rank4_SO4_ch2_vs_SU2_ch4` | Readout-coupled `b_cos` Q8 12p: `SO4_ch2 - SU2_ch4` | 15 | +1.4782 +/- 0.3565 | [1.281, 1.676] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `antipodality_bcos_rank8_SO4_ch4_vs_SU2_ch8` | Readout-coupled `b_cos` Q8 12p: `SO4_ch4 - SU2_ch8` | 15 | +1.2678 +/- 0.2318 | [1.139, 1.396] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `antipodality_bcos_pure_rank_SU2_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in SU(2): Q8 12p `b_cos` `ch8 - ch4` | 15 | +0.5109 +/- 0.2645 | [0.364, 0.657] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |
| `antipodality_bcos_pure_rank_U1_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in U(1): Q8 12p `b_cos` `ch8 - ch4` | 15 | +0.1173 +/- 0.2421 | [-0.017, 0.251] | 10/5/0 | 0.0353394 | 0.0353394 | 0.0395801 |
| `Abelian_rank4_SO4_ch2_vs_SU2_ch4` | Abelian Z4xZ2 Rank-4: `SO4_ch2 - SU2_ch4` | 15 | -0.1021 +/- 0.2325 | [-0.231, 0.027] | 3/12/0 | 0.0303955 | 0.0353394 | 0.0354614 |
| `Abelian_rank8_SO4_ch4_vs_SU2_ch8` | Abelian Z4xZ2 Rank-8: `SO4_ch4 - SU2_ch8` | 15 | +0.4500 +/- 0.2936 | [0.287, 0.613] | 14/0/1 | 0.00012207 | 0.00012207 | 0.000227865 |
| `Abelian_pure_rank_SU2_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in SU(2): Z4xZ2 `ch8 - ch4` | 15 | -0.2250 +/- 0.2254 | [-0.350, -0.100] | 1/14/0 | 0.00476074 | 0.00537109 | 0.00605913 |
| `Abelian_pure_rank_U1_ch8_vs_ch4` | Capacity scaling (all internal dims x2) in U(1): Z4xZ2 `ch8 - ch4` | 15 | +0.0729 +/- 0.1203 | [0.006, 0.140] | 8/0/7 | 0.0078125 | 0.0078125 | 0.00951087 |
| `Abelian_rank4_U1_ch4_vs_SU2_ch4` | Abelian Z4xZ2 Rank-4: `U1_ch4 - SU2_ch4` | 15 | +0.2604 +/- 0.2215 | [0.138, 0.383] | 14/1/0 | 0.000610352 | 0.000610352 | 0.000854492 |
| `Abelian_rank8_U1_ch8_vs_SU2_ch8` | Abelian Z4xZ2 Rank-8: `U1_ch8 - SU2_ch8` | 15 | +0.5583 +/- 0.2323 | [0.430, 0.687] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.00013146 |

### 5B. Width-Matched Exploratory Pair & Monotonicity Bracketing (T9, Post-Hoc Exploratory)

Because matching torus rank and `R(g)` Lie-dim gives 2x different state width (`D_T2`), `U` DOF, and `W` params (`SU2_ch4` vs `SO4_ch2`, `SU2_ch8` vs `SO4_ch4`), we bracket the width confound two ways: (1) **Within-family monotonicity:** doubling internal capacity (`ch2 -> ch4` in `SO(4)` raises 12-pair Q8 `comm` by `+0.353`; `ch4 -> ch8` in `U(1)` raises it by `+0.261`), so `SO4_ch2`'s smaller width cannot explain its elevated collapse over `SU2_ch4`. (2) **Width-matched pair in this exact cohort (`SU2_ch4__R_lin` vs `SO4_ch4__R_lin`, identical `D_T2 = 16`, `U DOF = 12/sym`, `W = 512`):** `comm = 0.000` vs `1.000`, `Delta = +1.0000 +/- 0.0000`, signs `15/0/0`, exact tie-perm `p = 2/32768 (6.10352e-05)` (`[POST-HOC EXPLORATORY]`). Note (N4): this pair trades rank matching for width matching (rank 4 vs 8, R Lie dim 12 vs 24, operator DOF 192 vs 288); the rank change within SU(2) is bracketed by `R4 = +0.044`; floor vs ceiling, so the test is degenerate (`p =` the `n = 15` floor).

## 6. Full Element / Coset / Sign-Given-Coset / Center-Flip / z-Partner Decomposition & Latin Baselines

### 6A. Deterministic Split-Mask & Latin-Square Baselines (Bit-for-Bit Verified Against Stored `mask_uint64`)

| Group | Stratum | Splits | Unique Masks | Per-Seed Unique | Transpose Pair? | Latin 100% Cosets? | Row/Col Mem | Latin Forced Mean [min, max] | Latin Uniform Cand |
|---|---|---:|---:|---|---|---|---:|---|---:|
| Q8 | 8-pair | 30 | 30 | [2] | n/a | YES | 0.000 | 1.000 [1.000, 1.000] | 1.000 |
| Q8 | 12-pair | 30 | 2 | [2] | YES | YES | 0.000 | 0.000 [0.000, 0.000] | 0.500 |
| D4 | 8-pair | 30 | 29 | [2] | n/a | YES | 0.000 | 0.975 [0.750, 1.000] | 0.988 |
| D4 | 12-pair | 30 | 2 | [2] | YES | YES | 0.000 | 0.000 [0.000, 0.000] | 0.500 |

### 6B. Complete 36-Row Decomposition (`6 Arms x 3 Strata x 2 Groups`)

On 12-pair splits, the flip column counts exact `center x center` block flips (`1*1 = -1` on Q8, `e*e = r2` on D4; `120` items total, zero trained twins); on 8-pair and overall strata it counts all items whose true label is central (`Central-label`).

| Group | Stratum | Arm | Train | Elem Acc [t95] | Coset Acc [t95] | Pooled sign-given-coset | Seed sign-given-coset (n) | NC Comm Rate [t95] | NC Partition (corr/swap/other) | Center / Central-Label Flips |
|---|---|---|---:|---|---|---|---|---|---|---|
| Q8 | 12-pair | `SU2_ch4__R_lin` | 0.997 | 0.144 [0.035, 0.252] | 0.144 [0.035, 0.252] | 1.000 (69/69) | 1.000 (10) | 0.000 [0.000, 0.000] | 50/0/310 (360) | 0/120 |
| Q8 | 12-pair | `SO4_ch2__R_lin` | 0.926 | 0.160 [0.070, 0.251] | 0.798 [0.711, 0.885] | 0.201 (77/383) | 0.212 (15) | 0.647 [0.520, 0.775] | 57/232/71 (360) | 74/120 |
| Q8 | 12-pair | `U1_ch4` | 0.956 | 0.106 [0.055, 0.157] | 0.844 [0.763, 0.924] | 0.126 (51/405) | 0.129 (15) | 0.728 [0.620, 0.836] | 45/262/53 (360) | 92/120 |
| Q8 | 12-pair | `SU2_ch8__R_lin` | 1.000 | 0.200 [0.119, 0.281] | 0.246 [0.152, 0.340] | 0.814 (96/118) | 0.817 (15) | 0.044 [0.008, 0.081] | 70/16/274 (360) | 6/120 |
| Q8 | 12-pair | `SO4_ch4__R_lin` | 1.000 | 0.010 [-0.008, 0.029] | 1.000 [1.000, 1.000] | 0.010 (5/480) | 0.010 (15) | 1.000 [1.000, 1.000] | 0/360/0 (360) | 115/120 |
| Q8 | 12-pair | `U1_ch8` | 1.000 | 0.008 [-0.004, 0.021] | 0.996 [0.987, 1.005] | 0.008 (4/478) | 0.009 (15) | 0.989 [0.973, 1.005] | 2/356/2 (360) | 118/120 |
| Q8 | 8-pair | `SU2_ch4__R_lin` | 1.000 | 0.852 [0.778, 0.926] | 0.852 [0.778, 0.926] | 1.000 (409/409) | 1.000 (15) | 0.000 [0.000, 0.000] | 204/0/36 (240) | 0/120 |
| Q8 | 8-pair | `SO4_ch2__R_lin` | 0.902 | 0.475 [0.374, 0.576] | 0.727 [0.665, 0.789] | 0.653 (228/349) | 0.647 (15) | 0.287 [0.181, 0.394] | 117/68/55 (240) | 28/120 |
| Q8 | 8-pair | `U1_ch4` | 0.783 | 0.515 [0.458, 0.572] | 0.790 [0.702, 0.877] | 0.652 (247/379) | 0.658 (15) | 0.388 [0.299, 0.476] | 109/78/53 (240) | 23/120 |
| Q8 | 8-pair | `SU2_ch8__R_lin` | 1.000 | 0.494 [0.386, 0.602] | 0.519 [0.410, 0.627] | 0.952 (237/249) | 0.950 (15) | 0.042 [0.011, 0.073] | 122/10/108 (240) | 1/120 |
| Q8 | 8-pair | `SO4_ch4__R_lin` | 0.999 | 0.483 [0.387, 0.579] | 0.812 [0.741, 0.884] | 0.595 (232/390) | 0.585 (15) | 0.392 [0.288, 0.495] | 101/94/45 (240) | 36/120 |
| Q8 | 8-pair | `U1_ch8` | 0.978 | 0.683 [0.579, 0.787] | 0.902 [0.815, 0.989] | 0.758 (328/433) | 0.753 (15) | 0.196 [0.120, 0.272] | 170/46/24 (240) | 35/120 |
| Q8 | overall | `SU2_ch4__R_lin` | 0.999 | 0.498 [0.433, 0.563] | 0.498 [0.433, 0.563] | 1.000 (478/478) | 1.000 (15) | 0.000 [0.000, 0.000] | 254/0/346 (600) | 0/240 |
| Q8 | overall | `SO4_ch2__R_lin` | 0.914 | 0.318 [0.247, 0.389] | 0.762 [0.714, 0.811] | 0.417 (305/732) | 0.419 (15) | 0.467 [0.389, 0.546] | 174/300/126 (600) | 102/240 |
| Q8 | overall | `U1_ch4` | 0.869 | 0.310 [0.269, 0.352] | 0.817 [0.749, 0.884] | 0.380 (298/784) | 0.379 (15) | 0.558 [0.488, 0.627] | 154/340/106 (600) | 115/240 |
| Q8 | overall | `SU2_ch8__R_lin` | 1.000 | 0.347 [0.276, 0.418] | 0.382 [0.314, 0.451] | 0.907 (333/367) | 0.896 (15) | 0.043 [0.021, 0.065] | 192/26/382 (600) | 7/240 |
| Q8 | overall | `SO4_ch4__R_lin` | 1.000 | 0.247 [0.200, 0.294] | 0.906 [0.871, 0.942] | 0.272 (237/870) | 0.270 (15) | 0.696 [0.644, 0.748] | 101/454/45 (600) | 151/240 |
| Q8 | overall | `U1_ch8` | 0.989 | 0.346 [0.292, 0.399] | 0.949 [0.906, 0.992] | 0.364 (332/911) | 0.361 (15) | 0.592 [0.550, 0.635] | 172/402/26 (600) | 153/240 |
| D4 | 12-pair | `SU2_ch4__R_lin` | 1.000 | 0.000 [0.000, 0.000] | 0.119 [0.057, 0.181] | 0.000 (0/57) | 0.000 (10) | 0.108 [0.055, 0.161] | 0/39/321 (360) | 18/120 |
| D4 | 12-pair | `SO4_ch2__R_lin` | 0.875 | 0.546 [0.398, 0.693] | 0.794 [0.719, 0.869] | 0.688 (262/381) | 0.679 (15) | 0.314 [0.174, 0.453] | 204/99/57 (360) | 20/120 |
| D4 | 12-pair | `U1_ch4` | 0.949 | 0.023 [0.005, 0.041] | 0.875 [0.806, 0.944] | 0.026 (11/420) | 0.028 (15) | 0.842 [0.746, 0.937] | 10/302/48 (360) | 107/120 |
| D4 | 12-pair | `SU2_ch8__R_lin` | 1.000 | 0.017 [0.004, 0.030] | 0.215 [0.125, 0.304] | 0.078 (8/103) | 0.163 (14) | 0.200 [0.112, 0.288] | 5/72/283 (360) | 23/120 |
| D4 | 12-pair | `SO4_ch4__R_lin` | 1.000 | 0.756 [0.621, 0.891] | 0.996 [0.987, 1.005] | 0.759 (363/478) | 0.759 (15) | 0.242 [0.105, 0.379] | 271/87/2 (360) | 28/120 |
| D4 | 12-pair | `U1_ch8` | 1.000 | 0.033 [-0.017, 0.084] | 0.996 [0.987, 1.005] | 0.033 (16/478) | 0.034 (15) | 0.950 [0.876, 1.024] | 16/342/2 (360) | 120/120 |
| D4 | 8-pair | `SU2_ch4__R_lin` | 0.975 | 0.283 [0.146, 0.421] | 0.388 [0.266, 0.509] | 0.731 (136/186) | 0.625 (15) | 0.096 [0.062, 0.130] | 71/24/145 (240) | 16/120 |
| D4 | 8-pair | `SO4_ch2__R_lin` | 0.862 | 0.677 [0.581, 0.773] | 0.729 [0.637, 0.821] | 0.929 (325/350) | 0.928 (15) | 0.083 [0.039, 0.128] | 164/11/65 (240) | 8/120 |
| D4 | 8-pair | `U1_ch4` | 0.785 | 0.487 [0.415, 0.560] | 0.823 [0.762, 0.884] | 0.592 (234/395) | 0.592 (15) | 0.329 [0.226, 0.433] | 113/84/43 (240) | 39/120 |
| D4 | 8-pair | `SU2_ch8__R_lin` | 1.000 | 0.177 [0.130, 0.224] | 0.338 [0.267, 0.408] | 0.525 (85/162) | 0.508 (15) | 0.142 [0.077, 0.206] | 40/34/166 (240) | 21/120 |
| D4 | 8-pair | `SO4_ch4__R_lin` | 1.000 | 0.952 [0.916, 0.988] | 0.969 [0.943, 0.994] | 0.983 (457/465) | 0.982 (15) | 0.017 [-0.004, 0.037] | 230/4/6 (240) | 4/120 |
| D4 | 8-pair | `U1_ch8` | 0.975 | 0.646 [0.574, 0.718] | 0.890 [0.832, 0.947] | 0.726 (310/427) | 0.728 (15) | 0.242 [0.129, 0.354] | 158/54/28 (240) | 36/120 |
| D4 | overall | `SU2_ch4__R_lin` | 0.988 | 0.142 [0.073, 0.210] | 0.253 [0.185, 0.322] | 0.560 (136/243) | 0.509 (15) | 0.102 [0.073, 0.131] | 71/63/466 (600) | 34/240 |
| D4 | overall | `SO4_ch2__R_lin` | 0.868 | 0.611 [0.539, 0.684] | 0.761 [0.718, 0.805] | 0.803 (587/731) | 0.806 (15) | 0.199 [0.124, 0.273] | 368/110/122 (600) | 28/240 |
| D4 | overall | `U1_ch4` | 0.867 | 0.255 [0.218, 0.292] | 0.849 [0.803, 0.895] | 0.301 (245/815) | 0.302 (15) | 0.585 [0.509, 0.662] | 123/386/91 (600) | 146/240 |
| D4 | overall | `SU2_ch8__R_lin` | 1.000 | 0.097 [0.073, 0.121] | 0.276 [0.213, 0.339] | 0.351 (93/265) | 0.370 (15) | 0.171 [0.115, 0.226] | 45/106/449 (600) | 44/240 |
| D4 | overall | `SO4_ch4__R_lin` | 1.000 | 0.854 [0.777, 0.932] | 0.982 [0.970, 0.995] | 0.870 (820/943) | 0.868 (15) | 0.129 [0.054, 0.204] | 501/91/8 (600) | 32/240 |
| D4 | overall | `U1_ch8` | 0.988 | 0.340 [0.290, 0.390] | 0.943 [0.912, 0.973] | 0.360 (326/905) | 0.360 (15) | 0.596 [0.521, 0.671] | 174/396/30 (600) | 156/240 |

### 6C. Central z-Partner Exclusion Table (T4 — Computed Directly from Stored `confusion_matrices`)

For each held-out item with true label `y`, `z*y` is its unique central partner (`-y` in Q8, `r2*y` in D4). Notice `SU2_ch4__R_lin` predicts `z*y` on **`0/960`** held-out Q8 items (`0/480` on 12-pair + `0/480` on 8-pair) and predicts the *true* label `y` on **`0/480`** D4 12-pair items — consistent with a label-level sign-exclusion pattern (cell-level rule untested; `C2`).

| Group | Stratum | Arm | True Label (y) | z-Partner (z*y) | Other Cosets | Total | z-Partner Rate |
|---|---|---|---:|---:|---:|---:|---:|
| Q8 | 12-pair | `SU2_ch4__R_lin` | 69 | 0 | 411 | 480 | 0.0000 |
| Q8 | 12-pair | `SO4_ch2__R_lin` | 77 | 306 | 97 | 480 | 0.6375 |
| Q8 | 12-pair | `U1_ch4` | 51 | 354 | 75 | 480 | 0.7375 |
| Q8 | 12-pair | `SU2_ch8__R_lin` | 96 | 22 | 362 | 480 | 0.0458 |
| Q8 | 12-pair | `SO4_ch4__R_lin` | 5 | 475 | 0 | 480 | 0.9896 |
| Q8 | 12-pair | `U1_ch8` | 4 | 474 | 2 | 480 | 0.9875 |
| Q8 | 8-pair | `SU2_ch4__R_lin` | 409 | 0 | 71 | 480 | 0.0000 |
| Q8 | 8-pair | `SO4_ch2__R_lin` | 228 | 121 | 131 | 480 | 0.2521 |
| Q8 | 8-pair | `U1_ch4` | 247 | 132 | 101 | 480 | 0.2750 |
| Q8 | 8-pair | `SU2_ch8__R_lin` | 237 | 12 | 231 | 480 | 0.0250 |
| Q8 | 8-pair | `SO4_ch4__R_lin` | 232 | 158 | 90 | 480 | 0.3292 |
| Q8 | 8-pair | `U1_ch8` | 328 | 105 | 47 | 480 | 0.2188 |
| Q8 | overall | `SU2_ch4__R_lin` | 478 | 0 | 482 | 960 | 0.0000 |
| Q8 | overall | `SO4_ch2__R_lin` | 305 | 427 | 228 | 960 | 0.4448 |
| Q8 | overall | `U1_ch4` | 298 | 486 | 176 | 960 | 0.5062 |
| Q8 | overall | `SU2_ch8__R_lin` | 333 | 34 | 593 | 960 | 0.0354 |
| Q8 | overall | `SO4_ch4__R_lin` | 237 | 633 | 90 | 960 | 0.6594 |
| Q8 | overall | `U1_ch8` | 332 | 579 | 49 | 960 | 0.6031 |
| D4 | 12-pair | `SU2_ch4__R_lin` | 0 | 57 | 423 | 480 | 0.1187 |
| D4 | 12-pair | `SO4_ch2__R_lin` | 262 | 119 | 99 | 480 | 0.2479 |
| D4 | 12-pair | `U1_ch4` | 11 | 409 | 60 | 480 | 0.8521 |
| D4 | 12-pair | `SU2_ch8__R_lin` | 8 | 95 | 377 | 480 | 0.1979 |
| D4 | 12-pair | `SO4_ch4__R_lin` | 363 | 115 | 2 | 480 | 0.2396 |
| D4 | 12-pair | `U1_ch8` | 16 | 462 | 2 | 480 | 0.9625 |
| D4 | 8-pair | `SU2_ch4__R_lin` | 136 | 50 | 294 | 480 | 0.1042 |
| D4 | 8-pair | `SO4_ch2__R_lin` | 325 | 25 | 130 | 480 | 0.0521 |
| D4 | 8-pair | `U1_ch4` | 234 | 161 | 85 | 480 | 0.3354 |
| D4 | 8-pair | `SU2_ch8__R_lin` | 85 | 77 | 318 | 480 | 0.1604 |
| D4 | 8-pair | `SO4_ch4__R_lin` | 457 | 8 | 15 | 480 | 0.0167 |
| D4 | 8-pair | `U1_ch8` | 310 | 117 | 53 | 480 | 0.2437 |
| D4 | overall | `SU2_ch4__R_lin` | 136 | 107 | 717 | 960 | 0.1115 |
| D4 | overall | `SO4_ch2__R_lin` | 587 | 144 | 229 | 960 | 0.1500 |
| D4 | overall | `U1_ch4` | 245 | 570 | 145 | 960 | 0.5938 |
| D4 | overall | `SU2_ch8__R_lin` | 93 | 172 | 695 | 960 | 0.1792 |
| D4 | overall | `SO4_ch4__R_lin` | 820 | 123 | 17 | 960 | 0.1281 |
| D4 | overall | `U1_ch8` | 326 | 579 | 55 | 960 | 0.6031 |

## 7. Operator Diagnostics & Readout-Coupled State Cosine Correlate (Mechanism Open — T6)

**Important mechanistic caveat (T6):** 1. **Operator diagnostics are negative:** Optimal-gauge relative anti-homomorphism residuals are `0.50-0.96` across all SU(2)/SO(4) rows, and `SU(2)` center traces on Q8 are `~0` (`-0.060` to `+0.075`) rather than `-1` (expected if `R(g)` formed a faithful spin representation of Q8). Thus no arm learned a group representation or anti-representation; the effect is behavioural and its internal mechanism remains open. 2. **`cos(b(g,h), b(h,g))` is a readout-coupled correlate, NOT an independent mechanism measure:** Because `f_b` contains `W^T o`, `b` already reflects the predicted output state (`|b_cos - o_cos| <= 0.069` across all 24 rows). On 12-pair splits, `rev_nc` equals `all_nc` identically by construction, and commuting-pair cosine is trivially high because identical labels share the same output state. 8-pair Q8 shows perfect z-partner exclusion with only weak mean antipodality (`b_cos = -0.157`; `44%` of channels `< -0.5`). Because the mean is dominated by correctly answered items, this argues against antipodality being necessary but does not settle it (`C1`/`C2`). Testing feedforward/clamped (`o = 0`) hidden states (`C1`) is required before claiming any antipodality mechanism.

| Group | Stratum | Arm | `cos(b(g,h),b(h,g))` rev_nc | `cos(o(g,h),o(h,g))` rev_nc | `cos(b)` comm ctrl | Ch Frac < -0.5 | Ch Frac > +0.5 | opt_anti (minCh) | orth_anti | opt_comm | Center Trace |
|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| Q8 | 12-pair | `SU2_ch4__R_lin` | -0.841 | -0.878 | +0.958 | 0.888 | 0.024 | 0.636 (0.262) | 1.161 | 0.705 | -0.048 |
| Q8 | 12-pair | `SO4_ch2__R_lin` | +0.638 | +0.627 | +0.880 | 0.085 | 0.754 | 0.747 (0.706) | 1.428 | 0.307 | -0.034 |
| Q8 | 12-pair | `U1_ch4` | +0.715 | +0.663 | +0.895 | 0.038 | 0.804 | n/a | 0.561* | 0.000 | -0.117 |
| Q8 | 12-pair | `SU2_ch8__R_lin` | -0.330 | -0.399 | +0.781 | 0.511 | 0.141 | 0.890 (0.672) | 1.859 | 0.401 | -0.014 |
| Q8 | 12-pair | `SO4_ch4__R_lin` | +0.938 | +0.965 | +0.985 | 0.000 | 0.987 | 0.806 (0.695) | 1.635 | 0.304 | +0.001 |
| Q8 | 12-pair | `U1_ch8` | +0.833 | +0.817 | +0.967 | 0.038 | 0.877 | n/a | 0.462* | 0.000 | -0.067 |
| Q8 | 8-pair | `SU2_ch4__R_lin` | -0.157 | -0.218 | +0.789 | 0.440 | 0.325 | 0.657 (0.243) | 1.210 | 0.567 | +0.075 |
| Q8 | 8-pair | `SO4_ch2__R_lin` | +0.265 | +0.258 | +0.668 | 0.194 | 0.483 | 0.670 (0.635) | 1.395 | 0.523 | +0.004 |
| Q8 | 8-pair | `U1_ch4` | +0.342 | +0.343 | +0.673 | 0.236 | 0.594 | n/a | 0.550* | 0.000 | +0.075 |
| Q8 | 8-pair | `SU2_ch8__R_lin` | -0.165 | -0.194 | +0.567 | 0.405 | 0.217 | 0.881 (0.677) | 1.846 | 0.413 | -0.060 |
| Q8 | 8-pair | `SO4_ch4__R_lin` | +0.385 | +0.398 | +0.742 | 0.145 | 0.561 | 0.836 (0.724) | 1.782 | 0.451 | +0.002 |
| Q8 | 8-pair | `U1_ch8` | +0.279 | +0.291 | +0.634 | 0.248 | 0.525 | n/a | 0.584* | 0.000 | -0.042 |
| D4 | 12-pair | `SU2_ch4__R_lin` | +0.012 | -0.040 | +0.968 | 0.433 | 0.474 | 0.955 (0.930) | 1.696 | 0.243 | -0.080 |
| D4 | 12-pair | `SO4_ch2__R_lin` | +0.184 | +0.192 | +0.874 | 0.168 | 0.361 | 0.502 (0.438) | 0.989 | 0.648 | -0.004 |
| D4 | 12-pair | `U1_ch4` | +0.800 | +0.767 | +0.925 | 0.042 | 0.885 | n/a | 0.534* | 0.000 | -0.133 |
| D4 | 12-pair | `SU2_ch8__R_lin` | -0.036 | -0.050 | +0.769 | 0.322 | 0.286 | 0.956 (0.909) | 2.015 | 0.246 | -0.018 |
| D4 | 12-pair | `SO4_ch4__R_lin` | +0.307 | +0.322 | +0.978 | 0.202 | 0.529 | 0.663 (0.493) | 1.299 | 0.554 | -0.000 |
| D4 | 12-pair | `U1_ch8` | +0.856 | +0.831 | +0.970 | 0.032 | 0.895 | n/a | 0.433* | 0.000 | -0.025 |
| D4 | 8-pair | `SU2_ch4__R_lin` | -0.059 | -0.082 | +0.496 | 0.304 | 0.245 | 0.935 (0.909) | 1.869 | 0.277 | -0.033 |
| D4 | 8-pair | `SO4_ch2__R_lin` | +0.027 | +0.026 | +0.750 | 0.237 | 0.292 | 0.534 (0.501) | 1.004 | 0.673 | +0.008 |
| D4 | 8-pair | `U1_ch4` | +0.345 | +0.349 | +0.595 | 0.242 | 0.601 | n/a | 0.534* | 0.000 | +0.037 |
| D4 | 8-pair | `SU2_ch8__R_lin` | +0.027 | +0.046 | +0.466 | 0.237 | 0.260 | 0.951 (0.896) | 2.024 | 0.249 | +0.007 |
| D4 | 8-pair | `SO4_ch4__R_lin` | +0.091 | +0.087 | +0.929 | 0.275 | 0.367 | 0.642 (0.460) | 1.289 | 0.654 | -0.011 |
| D4 | 8-pair | `U1_ch8` | +0.298 | +0.335 | +0.647 | 0.244 | 0.530 | n/a | 0.573* | 0.000 | +0.009 |

`*` Note: For `U1`, `orth_anti` is the complex unit-circle identity-gauge mean-absolute residual (incomparable metric space to 4x4 Frobenius norm); `opt_anti` is `n/a`. On 12-pair splits, `cos(b)` over `all_nc` equals `rev_nc` identically by construction (omitted as redundant).

## 8. Abelian `Z4 x Z2` Control & Random 8x8 Table Leak Detector (Separate Null Checks)

The 6 random-table leak-detector null checks (`2` independent balanced splits/seed = `30` splits/arm) are reported separately from the `m = 28` substantive BH-FDR family (T11). All 6 arms sit cleanly at `0.125` chance (all exact tie-perm `p >= 0.28`).

| Arm | Z4xZ2 Train | Z4xZ2 Held-Out [t95] | Random Table Train | Random Table Held-Out [t95] | vs 0.125 Exact Tie-Perm p | vs 0.125 Wilcoxon p |
|---|---:|---|---:|---|---:|---:|
| `SU2_ch4__R_lin` | 0.990 | 0.667 [0.554, 0.779] | 0.982 | 0.148 [0.107, 0.189] | 0.2804 | 0.2958 |
| `SO4_ch2__R_lin` | 0.931 | 0.565 [0.471, 0.659] | 0.824 | 0.121 [0.082, 0.159] | 0.7070 | 0.7646 |
| `U1_ch4` | 0.967 | 0.927 [0.860, 0.994] | 0.681 | 0.142 [0.113, 0.171] | 0.3008 | 0.2783 |
| `SU2_ch8__R_lin` | 1.000 | 0.442 [0.313, 0.570] | 0.996 | 0.119 [0.085, 0.153] | 0.7292 | 0.7354 |
| `SO4_ch4__R_lin` | 1.000 | 0.892 [0.813, 0.971] | 0.997 | 0.135 [0.103, 0.168] | 0.6382 | 0.6221 |
| `U1_ch8` | 1.000 | 1.000 [1.000, 1.000] | 0.894 | 0.129 [0.096, 0.162] | 0.7241 | 0.7334 |

## 9. Open Next-Study Falsifiers (`C1-C6` — Required Only for Mechanism / Generality Claims)

The following follow-up experiments are NOT needed to support the narrow `d395` claim above, but are required to establish an internal mechanism or generalize beyond Q8/D4:

- **C1 (Feedforward & clamped-`o=0` antipodality test):** Deterministically regenerate checkpoints from locked code/seeds and compute `cos(M(R(h))U(g), M(R(g))U(h))` per channel plus `b` with mouth clamped at `o = 0` to separate transport geometry from readout feedback `W^T o`.
- **C2 (Cell-level prediction logging):** Log per-cell `(g, h)` predictions (not just aggregated confusion matrices) to test whether `SU(2)`'s z-partner exclusion follows a fixed cell-level sign rule and explain its `0/480` inversion on D4 12-pair.
- **C3 (2D / extended hyperparameter grids):** Push `SO4_ch2` below `cfg 0`, add off-diagonal `(lr_W, lr_op, wd_W)` points, and extend `SO4_ch4` and `U1_ch4` beyond their max edges to test whether any `SO(4)` configuration approaches `SU(2)`'s low twin-label rate.
- **C4 (Gradcheck error attribution):** On `SO4_ch2` sw600, separate finite-`beta` bias from tolerance error via `(beta=0.01, tol=1e-12)` and `(beta=0.003, tol=1e-6)`, and gradcheck at least one batch that hit the `2500`-step cap.
- **C5 (Frobenius-Schur generality falsifier):** Test new ambiguous held-out designs and higher-order groups (`Q_16 / Dic_n` vs `D_n`). The Frobenius-Schur hypothesis (quaternionic `-1` vs real `+1` faithful irrep indicator) predicts `SU(2)` resists twisted collapse on `Q_16 / Dic_n` and inverts on `D_n`, with `SO(4)` showing the reverse — treated strictly as an untested hypothesis until run.
- **C6 (Training-length sensitivity for `SO4_ch2`):** Run `1200` sweeps on dev seeds to confirm convergence beyond `SO4_ch2`'s `0.914` train fit at `600` sweeps.

## 10. Verbatim SHA-256 Provenance & Local Lock Disclosure (T12)

> **External Anchor Disclosure (T12):** The lock was local only. That it preceded the fresh run is self-attested and cannot be proven after the fact. The promotion commit anchors these artifacts' contents only from commit time forward.

- **Lock UTC (local):** `2026-11-25T23:31:39Z`
- **Fresh Run Start UTC:** `2026-11-25T23:34:18Z`
- **Fresh Run End UTC:** `2026-11-25T23:54:38Z` (`1220.1s`)
- **Lock Verified at Start & End:** `True` / `True`

```text
20f31183fa27f5dfcc64448ad10907edb6009f41198b73a9f46bf59ad52f758c  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/group_tasks.py
8914c00390d6bf3da578d60e0c1461d807b07415c98fdca2c6f0a2ead6e5f0cf  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/ep_rank_control.py
f6c1ed9632606ef5540636433e9c94f200d71a9a907a30950a7fc57435b042d5  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/dev_sweep.py
f508f533562254fc2a19b5393ebb41af94700fbf761f6b6ce4b67b400c0274c7  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/run_rank_control.py
b2a0fd6e17e5cd5529cc23e24dc53e04651453300d77fe46352f4feb433dfafd  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/dev_sweep.json
fdd8bec51199deca066c6c8c35bc2456b0e006e6b2125cfd92f460b229ae554a  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/PREREG_LOCK.json
bc1e31aad307938c82700b2e4cb654bcfa12c8b76518456e29ea1cf51685dea8  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/results.json
e7aa483ac08882d216d754aff9f9c8777d0bb3b9cd9112731d1b905af2059f84  /Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/generate_report.py
```
