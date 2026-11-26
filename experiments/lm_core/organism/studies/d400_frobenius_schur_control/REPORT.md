# Next-Wave Physics Track C (`d400_frobenius_schur_control`): `Dic_n`-vs-`D_{2n}` Transport Crossover & `d395` `C1/C2/C4` Mechanism Audit

> **Provenance & Scope:** All analyses study an energy-based coupled-oscillator dynamical system with couplings adapted via Equilibrium Propagation (EP) from binary reward on finite-group Cayley tables. All numeric tables, statistics, p-values, CIs, and reconciliation diagnostics are computed programmatically by `generate_report.py` from the locked artifacts (`part1_d395_audit.json`, `dev_sweep_fs.json`, `PREREG_LOCK.json`, `results_fs.json`) and algebraic verification helpers in `fs_group_tasks.py`; fixed study-design metadata (such as split specifications, quotient labels, and cap-hit batch selection criteria) are documented alongside them. `generate_report.py` itself is unlocked; its output is reconciled against disk in `provenance_check.log` and `audit_round2_extract.json`. `PREREG_LOCK.json` was local and self-attested (`8s` before fresh run start) and is externally anchored only from promotion commit time forward.

## Executive Verdict & Promotable Claim

**Verdict:** **Preregistered criterion met (4/4 Holm). Dic_n-vs-D_{2n} crossover at orders 12 and 16.**

*Pre-run lock verdict rule (`PREREG_LOCK.json`, preserved verbatim as the decision criterion while narrowing the scientific interpretation below):* `Frobenius-Schur hypothesis CONFIRMED AT BOTH ORDERS if FS1, FS2, FS3, and FS4 ALL reject at Holm alpha=0.05 in the predicted positive direction (SU2 > SO4 on FS=-1 groups Dic3/Q16 relative to FS=+1 groups D6/D8, and SO4 > SU2 on Q16 1-orient z-anti comm_rate); PARTIAL SUPPORT if a proper subset of FS1-FS4 rejects in the predicted direction; FALSIFIED if zero of FS1-FS4 reject in the predicted direction (or if any rejects significantly in the opposite direction).`

### Promotable Claim (`project-89/Foundation`, `d400`)

> In an energy-based coupled-oscillator dynamical system with couplings adapted via Equilibrium Propagation from binary reward on group Cayley tables, the transport family interacts with group type. On the dicyclic groups `Dic3` and `Q16`, whose faithful 2-dim irrep is quaternionic (`FS = -1`) and which embed faithfully in `SU(2)`, `SU(2)`-transport arms outperform `SO(4)`-transport arms by more than on their dihedral partners `D6` and `D8` (`FS = +1`, no non-abelian `SU(2)` image at all), matched on order and central quotient. On `n = 15` fresh seeds (`341–355`, preregistered), the witnessed-split element-accuracy crossover is `+0.90` at order 12 (`FS1`) and `+0.91` at order 16 (`FS2`), and the `sign-given-coset` crossover is `+0.59` at order 16 (`FS3`). All three (`FS1`, `FS2`, `FS3`) are `15/15` seeds, exact tie-corrected permutation `p = 6.10352e-05` (Holm `0.000244141`). The crossover replicates with width-matched arm pairs (`SU2_ch4` vs `SO4_ch4`: `+0.82` at order 12, `+1.11` at order 16) and torus-rank-8 pairs (`SU2_ch8` vs `SO4_ch4`: `+0.43` at order 12, `+0.94` at order 16). Non-Latin random-table controls are consistent with chance (`random_12`: `0.082–0.099` vs `0.083`, min `p = 0.0859375`; `random_16`: `0.064–0.069` vs `0.063`, min `p = 0.506348`).

### Eight Required Qualifications (Must Accompany Any Citation of `d400`)

1. **Scope (`n = 2` pairs from one family):** The group-family evidence rests on two dicyclic-vs-dihedral pairs (`Dic3/D6`, `Q16/D8`). Frobenius–Schur sign (`-1` vs `+1`) is perfectly confounded across these two pairs with faithful `SU(2)`-embeddability, involution count (`1` vs `7`/`9`), intercalate count (`36` vs `252`, `64` vs `576`), Sylow 2-subgroup type, and faithful real Wedderburn block (`H` vs `M_2(R)`). Separating FS sign from `SU(2)`-embeddability requires a next-stage discriminating pair such as the order-32 extraspecial groups `2^{1+4}_+` vs `2^{1+4}_-` (neither embeds in `SU(2)`), plus `Dic5` vs `D10` for breadth within the family.
2. **Fitting AND completion; both arms contribute:** The training-accuracy crossover is significant in `5` of `6` pairings (not significant for Order-12 rank-8: `+0.070`, `t95 [-0.043, 0.183]`, `p = 0.213867`, signs `7/4/4`, where both arms fit at `>= 0.93`; see §4B), and BOTH `SU(2)` and `SO(4)` contribute (`SO4_ch4` scores `0.731` on `Dic3` vs `0.947` on `D6`, and `0.503` on `Q16` vs `0.875` on `D8`, and still underfits `Q16` at width `D_T2 = 16`: train `0.711` vs `0.919` on `D8`).
3. **No arm learned exact group homomorphisms across channels:** Channel-mean optimal-gauge anti-homomorphism residuals sit at `0.370–0.983` across all non-`U(1)` rows against an approximate Haar-random null of `sqrt(1 - 1/N^2) ~= 0.997` (`N=12`) / `0.998` (`N=16`). Best single-channel residuals (`opt_gauge_rel_anti_res_min`) and most-negative single-channel traces (`center_trace_min`, computed independently across channels) are tabulated in §6 alongside channel means.
4. **`FS4` does NOT test Frobenius–Schur type:** `FS4` (`+0.1417`, signs `15/0/0`) is a within-`Q16` arm contrast with no `D8` control: `SO4_ch2`'s `z`-anti commutation rate is nearly identical on `Q16` (`0.161`) and `D8` (`0.169`), so `FS4` is driven by `SU2_ch4`'s `Q16` accuracy (`0.019` vs `0.086` on `D8`). The post-hoc `Q16`-vs-`D8` crossover is positive in all three pairings (Rank-4 `+0.058`, `p = 0.109619`; Rank-8 `+0.106`, `p = 0.0800781`; Width-matched `+0.111`, nominal `p = 0.0269775`), but not significant after Holm adjustment across the three pairings (`min p_Holm = 0.0809326`). The group-type evidence rests on `FS1–FS3` plus the secondary replications.
5. **Confirmatory replication after dev, grid-edge selections, & Rank-4 comparator underfitting at `N=16`:** Dev seeds `101–105` already exhibited the full crossover (`SU2_ch4` `0.933` vs `0.279`; `SO4_ch2` `0.475` vs `0.721`), `5/5` Order-16 arms landed at a grid edge, and `SO4_ch2` underfits at `N = 16` (`train 0.390/0.459`, dev `ho = 0.194` at lock time), making `FS2` `89%` the `Q16` arm (`+0.807` vs `D8` `-0.099`, `p = 0.0603027`).
6. **EP gradient-check coverage & cap hits:** All `50/50` checked rows met the post-hoc reporting threshold (`cos >= 0.999` and `rel_err <= 0.05`; observed `min_cos = 0.99920`, `max_rel = 0.0402`; pre-lock dev gate was `min_cos >= 0.99` on dev seed `101` `FS=-1` models only). Coverage is limited to seed `341` converged end-of-training full-batch states (`10` random tangent directions/block), and ideal-regime checks on adapted models exist only for `Dic3` and `Q16` (not for the worst production row, `SU2_ch4__R_lin` on `trained_D6_wit_s341`). Across all `750` fresh episodes, cap-hit rates span `0.000–0.254` cap hits per 100 sweeps across all 5 arms (`U1_ch4 = 0.000`, non-`U1` `0.144–0.254`, summing free and nudge hits so a sweep hitting both counts twice; `2/750` episodes have an unconverged evaluation residual `>= 1e-6`), and Part 1 `C4` confirms cap-hit sweeps can suffer severe gradient distortion.
7. **Latin-square & intercalate asymmetry (`witnessed` vs `1-orient`):** `witnessed` splits are nearly Latin-determined (`naked-single` forced fractions `1.000`/`1.000` on dicyclic vs `0.914`/`0.983` on dihedral, reflecting built-in intercalate asymmetry `I*(N/2)^2`). Evidence of completion beyond Latin constraints comes only from `1-orient` (`Q16`: `SU2_ch4 = 0.632`, `SU2_ch8 = 0.709` vs Latin uniform `0.381`; `D6`: `SO4_ch4 = 0.575` vs `0.391`; `Dic3`: `SU2_ch4 = 0.445` vs `0.380`, marginal).
8. **Part 1 (`C1`, `C2`, `C4`) is exploratory:** Part 1 replayed `5` `d395` seeds (`326–330`, `160`-cell pools per stratum) and is exploratory; `d395_replay_lib.diff` and `part1_d395_audit.py` document all newly added diagnostic routines.

### Summary of Width/Rank Bracketing Across All Three Arm Pairings

Capacity and width differences **bracket** (rather than isolate) the transport-family effect across three complementary pairings — none gives `SU(2)` fewer hidden dimensions, while in the width-matched pair `SO(4)` has more parameters (`944/1088` vs `800/896`) and double the Lie DOF (`24` vs `12`) and torus rank (`8` vs `4`). Note that `D_T2 = 8` is already below `N` at order 12 as well as order 16 (yet `SO4_ch2` fits `D6` to train `0.824` — `8` hidden dimensions is not a hard geometric limit for 12 or 16 argmax regions — and `SO4_ch4` still underfits `Q16` at `D_T2 = 16`, train `0.711` vs `0.919` on `D8`):
- **Rank-4 matched (`SU2_ch4` vs `SO4_ch2`):** Order 12 `FS1 = +0.8972 +/- 0.4757` (`15/0/0`, Holm `p = 0.000244141`); Order 16 `FS2 = +0.9062 +/- 0.1982` (`15/0/0`, Holm `p = 0.000244141`, `89%` from `Q16` arm).
- **Width-matched (`SU2_ch4` vs `SO4_ch4`, identical `D_T2 = 16, W = 512`; differs in rank `4 vs 8`, Lie dim `12 vs 24`, params `800/896 vs 944/1088`):** Order 12 `+0.8153 +/- 0.4849` (`13/2/0`, `p = 0.000305176`, BH `q = 0.000534058`); Order 16 `+1.1135 +/- 0.4041` (`15/0/0`, `p = 6.10352e-05`, BH `q = 0.000244141`).
- **Rank-8 matched (`SU2_ch8` vs `SO4_ch4`; differs in width `32 vs 16`, params `1600/1792 vs 944/1088`):** Order 12 `+0.4292 +/- 0.5423` (`11/4/0`, `p = 0.00836182`, BH `q = 0.0106423` — weakest replication: `D6` arm `-0.181`, `p = 0.0603027` n.s., `Dic3` arm `7/2/6` with `6` ties near ceiling); Order 16 `+0.9385 +/- 0.5285` (`14/1/0`, `p = 0.000305176`, BH `q = 0.000534058`).

---

## PART 1 (Exploratory): `d395` Mechanism Audit (`C1`, `C2`, `C4` — Seeds `326–330`)

**Bit-for-Bit Replay Verification & Diff Disclosure:** `240/240` replayed episodes (`6` arms x `2` groups x `5` `d395` seeds `326–330` x `4` splits; `160`-cell pools per stratum, exploratory) matched `d395` `results.json` identically (`max_abs_diff = 0.0e+00` across `ho_acc`, `train_acc`, `b_cos_rev_nc_mean`, `free_cap_hits`, `nudge_cap_hits`). This validates the adaptation and free-relaxation paths on seeds `326–330`. Against `d395`'s `ep_rank_control.py`, `d395_replay_lib.diff` has `586` added / `725` removed lines (`Mostly reformatting plus d395 task/split/codebook code inlined from group_tasks.py, together with the 6 new diagnostic symbols`: `_nb_relax_r4_clamped_o0, _nb_relax_u1_clamped_o0, RankControlTransportEP.relax_clamped_o0, RankControlTransportEP.learn_step(..., capture_cap_hit=), compute_c1_diagnostics, run_ep_gradcheck_custom`), and `part1_d395_audit.py` is archived alongside `d395_replay_lib.py` in the study bundle.

### P1-A. `C1` Forward Transport at Inference vs Clamped-Output (`o = 0`) Identity vs Free-Relaxed State

**Exact Mathematical Identity (Code Cross-Check, Not Independent Evidence):** With `o == 0` clamped, orthogonal `M in O(4)` (and `|U| = |R| = 1` for `U(1)`), and unit `|u_c| = 1`, starting from `(a, b) = (0, 0)` preserves the form `a_c(t) = alpha(t) u_c`, `b_c(t) = beta(t) M_c u_c` at every iteration (including momentum restart, whose dot product is identical across channels). The relaxation dynamics follow the channel- and cell-independent scalar forces `F_alpha = (mu + g alpha^2) alpha + K1 + K2 beta` and `F_beta = (mu + g beta^2) beta + K2 alpha` (with fixed-point conditions `F_alpha = 0`, `F_beta = 0`). Because `alpha(t)` and `beta(t)` are identical for every channel and every cell `(g, h)`, `b_{o=0}(g, h; t) = beta(t) M(R(h)) U(g)` cell by cell at every step, so `ff_cos == b_o0_cos` is an exact mathematical identity (maximum numerical difference `3.3e-16` across all `24` rows, serving purely as a cross-check of the feedforward and clamped-relaxation implementations).

**Inference-Time Finding (Scoped Strictly to Inference):** On `Q8 12-pair`, antipodality is **present in the learned forward transport at inference** (`SU2_ch4`: `ff_cos = -0.756`, linear drive `W b_{o=0} = -0.872`, `b_free = -0.804`, `cos(b_{o=0}, b_free) = +0.944`), whereas rank-matched `SO4_ch2` (`ff_cos = +0.676`), width-matched `SO4_ch4` (`+0.900`), and `U(1)` arms are aligned. Because `(U, R)` were adapted coupled with `W` during EP dynamics, this does **not** establish causal independence from `W` during adaptation — only that the antipodal structure sits in `(U, R)` at inference time, with `W^T o` acting as a small perturbation.

| Group | Stratum | Arm | Feedforward `M(R(h))U(g)` cos | Clamped `b_{o=0}` cos | Linear `W b_{o=0}` cos | Free `b_free` cos | Free `o_free` cos | `cos(b_{o=0}, b_free)` |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Q8 | 12-pair | `SU2_ch4__R_lin` | -0.756 | -0.756 | -0.872 | -0.804 | -0.844 | +0.944 |
| Q8 | 12-pair | `SO4_ch2__R_lin` | +0.676 | +0.676 | +0.709 | +0.689 | +0.688 | +0.923 |
| Q8 | 12-pair | `U1_ch4` | +0.822 | +0.822 | +0.773 | +0.743 | +0.659 | +0.991 |
| Q8 | 12-pair | `SU2_ch8__R_lin` | -0.218 | -0.218 | -0.317 | -0.265 | -0.317 | +0.895 |
| Q8 | 12-pair | `SO4_ch4__R_lin` | +0.900 | +0.900 | +0.982 | +0.957 | +0.976 | +0.971 |
| Q8 | 12-pair | `U1_ch8` | +0.879 | +0.879 | +0.897 | +0.863 | +0.851 | +0.984 |
| Q8 | 8-pair | `SU2_ch4__R_lin` | -0.268 | -0.268 | -0.371 | -0.153 | -0.183 | +0.909 |
| Q8 | 8-pair | `SO4_ch2__R_lin` | +0.245 | +0.245 | +0.247 | +0.353 | +0.370 | +0.866 |
| Q8 | 8-pair | `U1_ch4` | +0.361 | +0.361 | +0.371 | +0.345 | +0.337 | +0.991 |
| Q8 | 8-pair | `SU2_ch8__R_lin` | -0.144 | -0.144 | -0.241 | -0.175 | -0.207 | +0.897 |
| Q8 | 8-pair | `SO4_ch4__R_lin` | +0.335 | +0.335 | +0.521 | +0.408 | +0.435 | +0.917 |
| Q8 | 8-pair | `U1_ch8` | +0.301 | +0.301 | +0.373 | +0.276 | +0.292 | +0.982 |
| D4 | 12-pair | `SU2_ch4__R_lin` | +0.058 | +0.058 | +0.009 | +0.065 | -0.007 | +0.953 |
| D4 | 12-pair | `SO4_ch2__R_lin` | +0.301 | +0.301 | +0.272 | +0.213 | +0.177 | +0.907 |
| D4 | 12-pair | `U1_ch4` | +0.778 | +0.778 | +0.757 | +0.745 | +0.714 | +0.993 |
| D4 | 12-pair | `SU2_ch8__R_lin` | -0.022 | -0.022 | -0.027 | -0.029 | -0.045 | +0.900 |
| D4 | 12-pair | `SO4_ch4__R_lin` | +0.251 | +0.251 | +0.361 | +0.306 | +0.320 | +0.942 |
| D4 | 12-pair | `U1_ch8` | +0.938 | +0.938 | +0.955 | +0.927 | +0.928 | +0.987 |
| D4 | 8-pair | `SU2_ch4__R_lin` | +0.000 | +0.000 | -0.032 | -0.036 | -0.071 | +0.900 |
| D4 | 8-pair | `SO4_ch2__R_lin` | +0.039 | +0.039 | +0.091 | +0.119 | +0.121 | +0.930 |
| D4 | 8-pair | `U1_ch4` | +0.302 | +0.302 | +0.315 | +0.305 | +0.301 | +0.993 |
| D4 | 8-pair | `SU2_ch8__R_lin` | +0.018 | +0.018 | +0.089 | +0.035 | +0.053 | +0.891 |
| D4 | 8-pair | `SO4_ch4__R_lin` | +0.068 | +0.068 | +0.069 | +0.072 | +0.055 | +0.949 |
| D4 | 8-pair | `U1_ch8` | +0.258 | +0.258 | +0.336 | +0.234 | +0.250 | +0.979 |

### P1-B. `C2` Per-Cell Exclusion, Pure-Feedforward Readout, & Energy-Rank Analysis (`Q8` & `D4`, Exploratory)

Free-equilibrium energy rank `0` is the lowest mouth energy (predicted label) and `7` is the highest energy. On `Q8`, `SU2_ch4` places `z*y` at mean rank `6.85/7.0` (`12-pair`, `z`-partner hits `0/160` in free and `0/160` in `W b_{o=0}`, `P(rank_true < rank_z) = 1.000`). **Q8 readout geometry:** if the transport carries the central sign (`v_{zy} = -v_y`), the least-squares linear readout onto orthogonal codewords is `W v_y = (c_y - c_{zy})/2`, which places `c_{zy}` at maximum energy for every cell labelled `y` regardless of whether it has a twin (testable via `cos(o, c_y - c_{zy})` on training cells). Notably, inference-time feedback actually **hurts** `SU2_ch4` on `Q8`: pure feedforward `W b_{o=0}` beats the free equilibrium on both `12-pair` (`58/160` vs `36/160`) and `8-pair` (`145/160` vs `130/160`). **D4 remains unexplained:** on `D4 12-pair`, `SU2_ch4` places `y_true` at mean rank `6.97/7.0` (`0/160` correct in free and `0/160` in `W b_{o=0}`; `center x center` subset rank `6.97/7.0`, `0/40` correct) alongside `rank_z = 3.26/7.0` (`P(rank_true < rank_z) = 0.031`), which rules out a simple sign flip or twin-copy (either would put `rank_z ~= 0`).

| Group | Stratum | Arm | Free Correct | Free z-Partner | `W b_{o=0}` Correct | `W b_{o=0}` z-Partner | Free == `W b_{o=0}` | Mean Rank `y_true` (free) | Mean Rank `z*y` (free) | `P(rank_true < rank_z)` (free) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8 | 12-pair | `SU2_ch4__R_lin` | 36/160 | 0/160 | 58/160 | 0/160 | 75/160 | 2.41 | 6.85 | 1.000 |
| Q8 | 12-pair | `SO4_ch2__R_lin` | 22/160 | 108/160 | 18/160 | 125/160 | 138/160 | 3.23 | 0.78 | 0.194 |
| Q8 | 12-pair | `U1_ch4` | 27/160 | 123/160 | 10/160 | 135/160 | 142/160 | 3.03 | 0.55 | 0.175 |
| Q8 | 12-pair | `SU2_ch8__R_lin` | 23/160 | 10/160 | 23/160 | 16/160 | 111/160 | 3.73 | 4.96 | 0.694 |
| Q8 | 12-pair | `SO4_ch4__R_lin` | 0/160 | 160/160 | 0/160 | 160/160 | 160/160 | 4.69 | 0.00 | 0.000 |
| Q8 | 12-pair | `U1_ch8` | 2/160 | 156/160 | 0/160 | 160/160 | 156/160 | 3.98 | 0.04 | 0.013 |
| Q8 | 8-pair | `SU2_ch4__R_lin` | 130/160 | 0/160 | 145/160 | 0/160 | 142/160 | 0.45 | 4.99 | 1.000 |
| Q8 | 8-pair | `SO4_ch2__R_lin` | 82/160 | 34/160 | 92/160 | 38/160 | 128/160 | 1.53 | 2.42 | 0.637 |
| Q8 | 8-pair | `U1_ch4` | 85/160 | 42/160 | 84/160 | 44/160 | 148/160 | 1.59 | 2.17 | 0.637 |
| Q8 | 8-pair | `SU2_ch8__R_lin` | 76/160 | 6/160 | 83/160 | 9/160 | 132/160 | 1.52 | 4.92 | 0.875 |
| Q8 | 8-pair | `SO4_ch4__R_lin` | 77/160 | 63/160 | 78/160 | 70/160 | 144/160 | 1.67 | 1.50 | 0.519 |
| Q8 | 8-pair | `U1_ch8` | 116/160 | 27/160 | 113/160 | 30/160 | 151/160 | 0.63 | 1.61 | 0.781 |
| D4 | 12-pair | `SU2_ch4__R_lin` | 0/160 | 20/160 | 0/160 | 46/160 | 68/160 | 6.97 | 3.26 | 0.031 |
| D4 | 12-pair | `SO4_ch2__R_lin` | 58/160 | 57/160 | 75/160 | 57/160 | 130/160 | 2.29 | 2.64 | 0.512 |
| D4 | 12-pair | `U1_ch4` | 4/160 | 134/160 | 3/160 | 136/160 | 156/160 | 4.14 | 0.60 | 0.069 |
| D4 | 12-pair | `SU2_ch8__R_lin` | 3/160 | 34/160 | 2/160 | 47/160 | 117/160 | 5.80 | 2.93 | 0.206 |
| D4 | 12-pair | `SO4_ch4__R_lin` | 122/160 | 36/160 | 122/160 | 35/160 | 155/160 | 0.32 | 1.31 | 0.762 |
| D4 | 12-pair | `U1_ch8` | 0/160 | 160/160 | 0/160 | 160/160 | 160/160 | 3.51 | 0.00 | 0.000 |
| D4 | 8-pair | `SU2_ch4__R_lin` | 63/160 | 14/160 | 58/160 | 23/160 | 139/160 | 3.20 | 3.54 | 0.525 |
| D4 | 8-pair | `SO4_ch2__R_lin` | 121/160 | 16/160 | 121/160 | 15/160 | 141/160 | 0.81 | 2.76 | 0.812 |
| D4 | 8-pair | `U1_ch4` | 101/160 | 42/160 | 102/160 | 38/160 | 147/160 | 0.98 | 2.31 | 0.662 |
| D4 | 8-pair | `SU2_ch8__R_lin` | 30/160 | 28/160 | 29/160 | 26/160 | 133/160 | 3.17 | 3.22 | 0.525 |
| D4 | 8-pair | `SO4_ch4__R_lin` | 152/160 | 2/160 | 154/160 | 3/160 | 157/160 | 0.11 | 3.50 | 0.969 |
| D4 | 8-pair | `U1_ch8` | 97/160 | 45/160 | 106/160 | 42/160 | 150/160 | 0.87 | 1.66 | 0.681 |

### P1-C. `C4` `SO4_ch2__R_lin` Sw600 3x2 Grid Attribution & Actual Cap-Hit Batches (Exploratory)

#### Four Cells of a `3 (beta) x 2 (tol)` Grid on Exact `d395` `SO4_ch2` `Q8 12-pair s326 sp2 sw600` Batch (`12` directions/block)

Protocol note: the `tol = 1e-12` cells use `IDEAL_DT = 0.08` and step cap `12000` (vs `PROD_DT = 0.10`, cap `2500` for `tol = 1e-6`). Tightening `tol` at fixed `beta = 0.01` shifts `R_tan rel_err` from `0.04320` to `0.04417` (**negligible tolerance error**, slightly higher at tighter `tol`). Reducing `beta` from `0.01` to `0.003` at fixed `tol = 1e-6` cuts error by `18.4x` (`W`), `26.8x` (`U_tan`), and `33.1x` (`R_tan`) — steeper than the `11.1x` predicted by pure `O(beta^2)` scaling. Decomposing the two `tol = 1e-6` points into `a beta^2 + b beta^4` (a 2-point algebraic decomposition with `0` degrees of freedom, not a statistical test) gives `0.0315` in the `beta^4` term vs `0.0117` in the `beta^2` term for `R_tan` at `beta = 0.01`, **consistent with beyond-asymptotic finite-`beta` bias at a soft mode** (with the `beta = 0.001` point near the finite-difference floor).

| Regime Label | `beta` | `tol` | Cap (logged) / `dt` (protocol) | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Steps (`0/+/-`) | Max Res |
|---|---:|---:|---|---|---|---|---|---:|
| `prod_beta0.01_tol1e-6` | 0.01 | 1e-06 | 2500 / 0.10 | 0.999938 (0.01142) | 0.999581 (0.03043) | 0.999068 (0.04320) | 323/145/435 | 9.99e-07 |
| `attr_beta0.01_tol1e-12` | 0.01 | 1e-12 | 12000 / 0.08 | 0.999935 (0.01168) | 0.999565 (0.03102) | 0.999026 (0.04417) | 1128/615/2095 | 9.99e-13 |
| `attr_beta0.003_tol1e-6` | 0.003 | 1e-06 | 2500 / 0.10 | 1.000000 (0.00062) | 1.000000 (0.00113) | 0.999999 (0.00131) | 323/161/211 | 9.98e-07 |
| `ideal_beta0.001_tol1e-12` | 0.001 | 1e-12 | 12000 / 0.08 | 1.000000 (0.00010) | 1.000000 (0.00027) | 1.000000 (0.00039) | 1128/807/907 | 9.97e-13 |

#### Actual Cap-Hit Training Batches (`SO4_ch2__R_lin`, Production vs Ideal Regime)

**Batch selection & replay scope disclosure (`part1_d395_audit.py`):** Three episodes were selected from all `120` `Q8 + D4` fresh episodes of `SO4_ch2__R_lin` in `d395` `results.json` (`15` seeds `326–340` x `2` groups x `4` splits): `D4 s326 sp0` (seed-326 nudge cap hit, inside the `326–330` bit-for-bit replay set), `Q8 s333 sp3` (highest total cap-hit count among `Q8 12-pair` episodes in `d395`), and `D4 s335 sp2` (largest `max_free_res = 5.58e-03` across all `120` `Q8 + D4` `SO4_ch2` episodes in `d395`), capturing up to the first 3 cap-hit sweeps per episode and gradchecking the worst-residual captured sweep. Note that `s333` and `s335` lie **outside** the `240/240` `326–330` automated bit-for-bit replay check in `part1_d395_audit.py` (their replays were not programmatically verified for `ho_acc` against `d395`, though their captured cap-hit residuals `1.64e-04` and `5.58e-03` match `d395` `results.json`). **Findings:** (i) `D4 s326 sp0 sw152` (nudge cap hit, `res = 4.39e-04`) shows **severe gradient distortion** (`R_tan cos = 0.687, rel_err = 2.67; U_tan rel_err = 2.88` — error larger than the gradient itself, while ideal converges with `cos >= 0.999999, rel_err <= 0.0014`); (ii) `Q8 s333 sp3 sw355` (free cap hit) has **`13.4–22.6%` production-regime error (`W cos = 0.977`)** AND retains **`4.2–6.2%` ideal-regime error (`cos 0.9982–0.9997`)**, pointing to a near-degenerate equilibrium or finite-difference basin jump; (iii) `D4 s335 sp2 sw197` (worst free residual `5.58e-03`) was benign (`prod cos >= 0.99976, rel_err <= 0.022`).

| Episode & Sweep | Regime | Cap Hit (`free/nudge`) | Max Res | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) |
|---|---|---|---:|---|---|---|
| `D4 s326 sp0 (8-pair) sw152` | prod (`beta=0.01, tol=1e-6`) | 0/1 | 4.39e-04 | 0.765753 (1.17762) | 0.816756 (2.88403) | 0.687301 (2.67191) |
| `D4 s326 sp0 (8-pair) sw152` | ideal (`beta=0.001, tol=1e-12`) | 0/0 | 9.99e-13 | 1.000000 (0.00054) | 0.999999 (0.00138) | 1.000000 (0.00111) |
| `Q8 s333 sp3 (12-pair) sw355` | prod (`beta=0.01, tol=1e-6`) | 1/0 | 1.64e-04 | 0.976756 (0.22570) | 0.996122 (0.15551) | 0.998091 (0.13366) |
| `Q8 s333 sp3 (12-pair) sw355` | ideal (`beta=0.001, tol=1e-12`) | 0/0 | 1.00e-12 | 0.998170 (0.06189) | 0.999730 (0.04219) | 0.999605 (0.05489) |
| `D4 s335 sp2 (12-pair) sw197` | prod (`beta=0.01, tol=1e-6`) | 1/0 | 5.58e-03 | 0.999984 (0.00561) | 0.999758 (0.02230) | 0.999904 (0.01418) |
| `D4 s335 sp2 (12-pair) sw197` | ideal (`beta=0.001, tol=1e-12`) | 0/0 | 1.00e-12 | 1.000000 (0.00006) | 1.000000 (0.00023) | 1.000000 (0.00015) |

---

## PART 2: Preregistered `Dic_n`-vs-`D_{2n}` Crossover (`n = 15` Fresh Seeds `341–355`)

### 1. Verified Group Algebra, Odd-Plex Parity Obstruction, Intercalate Asymmetry, & Arm Budgets

| Group | Order `N` | FS (`2D` irrep) | Faithful `SU(2)`? | Center `Z` | Involutions `I` | Intercalates `I(N/2)^2` | Unord NC | Unord `z`-Anti | Quotient `G/Z` | `witnessed` Split (design) | `1-orient` Split (design) |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| `Dic3` | 12 | `-1` (quaternionic) | **YES** | `{0, 3}` | 1 | 36 | 36 | 0 | `D3 ~= S3` | `k=4, 96/48, 24 NC (cxc=2)` | `k=6, 72/72, 36 NC (cxc=4)` |
| `D6` | 12 | `+1` (real) | **NO** (max image ord 2) | `{0, 3}` | 7 | 252 | 36 | 0 | `D3 ~= S3` | `k=4, 96/48, 24 NC (cxc=2)` | `k=6, 72/72, 36 NC (cxc=4)` |
| `Q16` | 16 | `-1` (quaternionic) | **YES** | `{0, 4}` | 1 | 64 | 72 | 24 | `D4` | `k=4, 192/64, 40 NC (12 za, cxc=2)` | `k=7, 144/112, 72 NC (24 za, cxc=4)` |
| `D8` | 16 | `+1` (real) | **NO** (max image ord 2) | `{0, 4}` | 9 | 576 | 72 | 24 | `D4` | `k=4, 192/64, 40 NC (12 za, cxc=2)` | `k=7, 144/112, 72 NC (24 za, cxc=4)` |

*Algebraic & combinatorial disclosures:* (i) **Stronger `SU(2)` obstruction on `D6`/`D8`:** every homomorphism from `D6` or `D8` into `SU(2)` has image of order at most `2` (their quotients `D3`, `D4`, `Z2 x Z2` each contain more than one involution), so `D6` and `D8` have **no non-abelian `SU(2)` image at all** — any above-chance `SU(2)` completion on `D6`/`D8` (e.g. `SU2_ch8` `0.767` on `D6`) is necessarily non-homomorphic. (ii) **Odd-plex parity obstruction (Wanless 2002, *A generalisation of transversals for Latin squares*, Electronic J. Combinatorics 9(1), R12):** direct abelianization proof — `Dic3 / [Dic3, Dic3] ~= Z4` has element sum `3*(0+1+2+3) == 2 (mod 4)`, so in any `k`-plex where every element appears `k` times as row, column, and symbol (`symbol = row * col`), the sum constraint gives `k(2 + 2 - 2) = 2k == 0 (mod 4)`, forcing `k` to be even; whereas `D6`, `Q16`, and `D8` have abelianization `Z2 x Z2` with element sum `0`, allowing odd `k` (e.g., `k = 7` at order 16). Even `k = 4, 6` yield exact row/col/class-balanced splits on both `Dic3` and `D6` (`15/15` unique masks per stratum). (iii) **Built-in intercalate / Latin-square asymmetry:** `2x2` Latin subsquares (intercalates) count as `I * (N/2)^2`, giving `Dic3 = 36 vs D6 = 252` and `Q16 = 64 vs D8 = 576` — a structural property that covaries with group type and yields lower naked-single Latin forced fractions on dihedral witnessed splits (`D6 = 0.914`, `D8 = 0.983` vs `1.000`/`1.000` on dicyclic). (iv) **Order-12 has zero `z`-anti-commuting pairs** (`z = r^3 not in [G,G] = <r^2>`, verified `0` unordered pairs), separating the `Dic3/D6` crossover from `gh = z(hg)` anti-commutation.

#### Arm Parameter Budgets (`N = 12` and `N = 16`, Shared `R^32` Orthonormal Codebook)

| Arm | Transport | Channels | Torus Rank | `R(g)` Lie Dim | `D_T2` | `W` Params | Total Params (`N=12`) | Total Params (`N=16`) | `Gram_R` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `SU2_ch4__R_lin` | SU2 | 4 | 4 | 12 | 16 | 512 | 800 | 896 | 4.0 |
| `SO4_ch2__R_lin` | SO4 | 2 | 4 | 12 | 8 | 256 | 472 | 544 | 1.0 |
| `U1_ch4` | U1 | 4 | 4 | 4 | 8 | 128 | 224 | 256 | 1.0 |
| `SU2_ch8__R_lin` | SU2 | 8 | 8 | 24 | 32 | 1024 | 1600 | 1792 | 4.0 |
| `SO4_ch4__R_lin` | SO4 | 4 | 8 | 24 | 16 | 512 | 944 | 1088 | 1.0 |

### 2. Symmetric Dev Hyperparameter Selection & Disclosures (Dev Seeds `101–105` ONLY)

**Dev protocol disclosures:** (i) Selection was symmetric per order on `witnessed` mean held-out accuracy across `(Dic3 + D6)` for `N=12` and `(Q16 + D8)` for `N=16`. (ii) **Dev already showed the full crossover** (`SU2_ch4` `0.933 vs 0.279` at `N=12`, `0.834 vs 0.169` at `N=16`; `SO4_ch2` `0.475 vs 0.721` at `N=12`), so the fresh cohort (`341–355`) is a **confirmatory replication** of an effect already visible in dev, not a blind prediction. (iii) **`5/5` Order-16 arms landed at a grid edge** (flagged below). (iv) Stage-1 screening used only **2 dev seeds (`101–102`)** before expanding Top-2 to `101–105`. (v) `neg_scale` (`0.22` at `N=12`, `0.16` at `N=16`) was scaled via `(N-1) * neg_scale ~= 2.4` to match `d395`'s `7 * 0.35 = 2.45` negative/positive reward ratio at random initialization, and `sweeps` (`700` at `N=12`, `850` at `N=16`) were set after dev-seed-101 convergence checks. (vi) The pre-lock dev gradient-fidelity gate (`dev101 min_cos >= 0.99`) ran **only on the `FS = -1` group (`Dic3`, `Q16`)**, not on `D6`/`D8`.

| Order | Arm | Sel Cfg | Grid Boundary | `lr_W` | `lr_op` | `wd_W` | Dev5 Mean ho | Dev5 `FS=-1` ho | Dev5 `FS=+1` ho | Dev5 train | `dev101` (`FS=-1`) min_cos (max_rel) |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | `SU2_ch4__R_lin` | 2 | interior | 0.22 | 6.50 | 0.035 | 0.606 | 0.933 | 0.279 | 0.884 | 1.00000 (0.0031) |
| 12 | `SO4_ch2__R_lin` | 4 | max lr_W | 0.35 | 7.50 | 0.020 | 0.598 | 0.475 | 0.721 | 0.793 | 0.99998 (0.0068) |
| 12 | `U1_ch4` | 2 | interior | 0.18 | 5.00 | 0.050 | 0.319 | 0.321 | 0.317 | 0.492 | 1.00000 (0.0014) |
| 12 | `SU2_ch8__R_lin` | 4 | max lr_W | 0.35 | 7.50 | 0.020 | 0.923 | 1.000 | 0.846 | 0.970 | 1.00000 (0.0015) |
| 12 | `SO4_ch4__R_lin` | 2 | interior | 0.22 | 6.50 | 0.035 | 0.779 | 0.583 | 0.975 | 0.970 | 0.99940 (0.0416) |
| 16 | `SU2_ch4__R_lin` | 5 | min lr_W, max lr_op | 0.12 | 8.50 | 0.065 | 0.502 | 0.834 | 0.169 | 0.729 | 0.99994 (0.0127) |
| 16 | `SO4_ch2__R_lin` | 5 | min lr_W, max lr_op | 0.12 | 8.50 | 0.065 | 0.194 | 0.144 | 0.244 | 0.426 | 0.99998 (0.0071) |
| 16 | `U1_ch4` | 0 | max lr_W, min lr_op | 0.35 | 2.00 | 0.015 | 0.072 | 0.075 | 0.069 | 0.195 | 1.00000 (0.0028) |
| 16 | `SU2_ch8__R_lin` | 4 | max lr_W | 0.35 | 7.50 | 0.020 | 0.661 | 0.959 | 0.362 | 0.901 | 1.00000 (0.0015) |
| 16 | `SO4_ch4__R_lin` | 4 | max lr_W | 0.35 | 7.50 | 0.020 | 0.662 | 0.631 | 0.694 | 0.807 | 0.99995 (0.0105) |

### 3. Preregistered Primary Holm-Bonferroni Family (`FS1–FS4`, `n = 15` Fresh Seeds `341–355`)

| ID | Contrast | `n` | Mean +/- SD | Median [IQR] | `t95` CI | Signs (`+/-/0`) | `W` | Exact Tie-Perm `p` | Holm Tie-Perm `p` | Exact Wilcoxon `p` | Holm Wilcoxon `p` | Reject (`0.05`) |
|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **FS1** | Order-12 (`Dic3` vs `D6`) witnessed elem acc: `(SU2_ch4 - SO4_ch2)_Dic3 - (SU2_ch4 - SO4_ch2)_D6` | 15 | +0.8972 +/- 0.4757 | +1.1250 [0.4479, 1.2188] | [0.6338, 1.1607] | 15/0/0 | 0.0 | 2/32768 (6.10352e-05) | 0.000244141 | 6.10352e-05 | 0.000244141 | **YES** |
| **FS2** | Order-16 (`Q16` vs `D8`) witnessed elem acc: `(SU2_ch4 - SO4_ch2)_Q16 - (SU2_ch4 - SO4_ch2)_D8` | 15 | +0.9062 +/- 0.1982 | +0.9375 [0.7812, 1.0391] | [0.7965, 1.0160] | 15/0/0 | 0.0 | 2/32768 (6.10352e-05) | 0.000244141 | 6.10352e-05 | 0.000244141 | **YES** |
| **FS3** | Order-16 (`Q16` vs `D8`) witnessed `sign-given-coset`: `(SU2_ch4 - SO4_ch2)_Q16 - (SU2_ch4 - SO4_ch2)_D8` | 15 | +0.5910 +/- 0.3723 | +0.4881 [0.3860, 0.6438] | [0.3848, 0.7971] | 15/0/0 | 0.0 | 2/32768 (6.10352e-05) | 0.000244141 | 6.10352e-05 | 0.000244141 | **YES** |
| **FS4** | Order-16 `Q16` `1-orient` z-anti `comm_rate` (within-`Q16` arm contrast, no `D8` control): `SO4_ch2 - SU2_ch4` | 15 | +0.1417 +/- 0.0752 | +0.1250 [0.1042, 0.1667] | [0.1000, 0.1833] | 15/0/0 | 0.0 | 2/32768 (6.10352e-05) | 0.000244141 | 6.10352e-05 | 0.000244141 | **YES** |

#### 3B. Primary Sensitivity Suite (Sign Test, Exact Tie-Perm `round 12`, Pratt Wilcoxon, Paired-t, Leave-One-Out)

| ID | Sign Test `p` | Exact Tie-Perm (`round 12`) | Pratt Wilcoxon `p` | Paired-`t` `p` | LOO Worst Tie-Perm `p` | LOO Worst Seed(s) |
|---|---:|---|---:|---:|---:|---|
| **FS1** | 6.10352e-05 | 2/32768 (6.10352e-05) | 6.10352e-05 | 3.87944e-06 | 0.00012207 | any of 15 seeds (341..) |
| **FS2** | 6.10352e-05 | 2/32768 (6.10352e-05) | 0.000651666 | 5.54647e-11 | 0.00012207 | any of 15 seeds (341..) |
| **FS3** | 6.10352e-05 | 2/32768 (6.10352e-05) | 6.10352e-05 | 2.52652e-05 | 0.00012207 | any of 15 seeds (341..) |
| **FS4** | 6.10352e-05 | 2/32768 (6.10352e-05) | 0.000603644 | 3.93162e-06 | 0.00012207 | any of 15 seeds (341..) |

#### 3C. Post-Hoc `FS4` Control Against `D8` (Why `FS4` Does NOT Test Group Type)

`FS4` contrasts `SO4_ch2 - SU2_ch4` inside `Q16` alone without a `D8` control. `SO4_ch2`'s `1-orient` `z`-anti commutation rate is virtually identical on `Q16` (`0.161`) and `D8` (`0.169`), so `FS4` is driven by `SU2_ch4` (`0.019` on `Q16` vs `0.086` on `D8`, where any accurate non-commuting prediction necessarily has zero commutation with its twin). Across all three arm pairings, the post-hoc `Q16 - D8` crossover is positive (`+0.058`, `+0.106`, `+0.111`), nominally significant only for width-matched (`p = 0.0269775`), and not significant after Holm adjustment across the 3 pairings (`min p_Holm = 0.0809326`):

| Post-Hoc `D8`-Controlled Contrast (`1-orient` `z`-anti `comm_rate`) | `Q16` Arm Diff | `D8` Arm Diff | `Q16 - D8` Crossover Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm-3 `p` | Exact Wilcoxon `p` |
|---|---:|---:|---|---|---:|---:|---:|---:|
| `rank4_FS4_Q16_vs_D8_posthoc` (`SO4_ch2__R_lin - SU2_ch4__R_lin`) | +0.1417 | +0.0833 | +0.0583 +/- 0.1258 | [-0.0113, 0.1280] | 10/3/2 | 898/8192 (0.109619) | 0.160156 | 0.127197 |
| `rank8_FS4_Q16_vs_D8_posthoc` (`SO4_ch4__R_lin - SU2_ch8__R_lin`) | +0.1361 | +0.0306 | +0.1056 +/- 0.2130 | [-0.0124, 0.2235] | 9/3/3 | 328/4096 (0.0800781) | 0.160156 | 0.0922852 |
| `width_FS4_Q16_vs_D8_posthoc` (`SO4_ch4__R_lin - SU2_ch4__R_lin`) | +0.1222 | +0.0111 | +0.1111 +/- 0.1686 | [0.0177, 0.2045] | 12/3/0 | 884/32768 (0.0269775) | 0.0809326 | 0.0301514 |

### 4. Pre-Specified Substantive Secondary Contrasts (`m = 28`, BH-FDR; Leak Detectors Split Out)

| Contrast Key | `n` | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | Exact Wilcoxon `p` | BH-FDR `q` |
|---|---:|---|---|---:|---:|---:|---:|
| `rank8_O12_wit_ho_crossover` | 15 | +0.4292 +/- 0.5423 | [0.129, 0.729] | 11/4/0 | 0.00836182 | 0.00836182 | 0.0106423 |
| `rank8_O16_wit_ho_crossover` | 15 | +0.9385 +/- 0.5285 | [0.646, 1.231] | 14/1/0 | 0.000305176 | 0.000305176 | 0.000534058 |
| `rank8_O16_wit_sgc_crossover` | 15 | +0.3798 +/- 0.1992 | [0.270, 0.490] | 14/1/0 | 0.00012207 | 0.00012207 | 0.000379774 |
| `rank8_Q16_1or_zanti_comm_SO4_vs_SU2` | 15 | +0.1361 +/- 0.0925 | [0.085, 0.187] | 13/1/1 | 0.000488281 | 0.000366211 | 0.000759549 |
| `width_O12_wit_ho_crossover` | 15 | +0.8153 +/- 0.4849 | [0.547, 1.084] | 13/2/0 | 0.000305176 | 0.000305176 | 0.000534058 |
| `width_O16_wit_ho_crossover` | 15 | +1.1135 +/- 0.4041 | [0.890, 1.337] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `width_O16_wit_sgc_crossover` | 15 | +0.5140 +/- 0.3104 | [0.342, 0.686] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `width_Q16_1or_zanti_comm_SO4_vs_SU2` | 15 | +0.1222 +/- 0.0763 | [0.080, 0.164] | 13/0/2 | 0.000244141 | 0.000244141 | 0.000525841 |
| `rank4_O12_wit_sgc_crossover` | 15 | +0.5056 +/- 0.3664 | [0.303, 0.708] | 13/1/1 | 0.000244141 | 0.000244141 | 0.000525841 |
| `rank8_O12_wit_sgc_crossover` | 15 | +0.1338 +/- 0.2025 | [0.022, 0.246] | 10/1/4 | 0.0185547 | 0.0185547 | 0.0225883 |
| `width_O12_wit_sgc_crossover` | 15 | +0.3669 +/- 0.2374 | [0.235, 0.498] | 14/1/0 | 0.000305176 | 0.000305176 | 0.000534058 |
| `rank4_Q16_1or_zanti_swap_SO4_vs_SU2` | 15 | +0.0917 +/- 0.0742 | [0.051, 0.133] | 13/0/2 | 0.000244141 | 0.000244141 | 0.000525841 |
| `rank8_Q16_1or_zanti_swap_SO4_vs_SU2` | 15 | +0.1083 +/- 0.0718 | [0.069, 0.148] | 13/1/1 | 0.000366211 | 0.000366211 | 0.000603171 |
| `rank8_Dic3_1or_allnc_comm_SO4_vs_SU2` | 15 | +0.0389 +/- 0.0890 | [-0.010, 0.088] | 9/4/2 | 0.13501 | 0.146484 | 0.14001 |
| `abelian_O12_wit_ho_crossover_SU2_vs_U1` | 15 | +0.5500 +/- 0.3155 | [0.375, 0.725] | 14/1/0 | 0.000183105 | 0.000183105 | 0.000512695 |
| `abelian_O16_wit_ho_crossover_SU2_vs_U1` | 15 | +0.7458 +/- 0.2167 | [0.626, 0.866] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `abelian_Q16_1or_zanti_comm_U1_vs_SU2` | 15 | +0.1361 +/- 0.0810 | [0.091, 0.181] | 14/0/1 | 0.00012207 | 0.00012207 | 0.000379774 |
| `arm_Dic3_wit_ho_SU2ch4_vs_SO4ch2` | 15 | +0.5167 +/- 0.3373 | [0.330, 0.703] | 13/2/0 | 0.000610352 | 0.000610352 | 0.000899465 |
| `arm_D6_wit_ho_SU2ch4_vs_SO4ch2` | 15 | -0.3806 +/- 0.3293 | [-0.563, -0.198] | 2/13/0 | 0.000793457 | 0.000854492 | 0.00111084 |
| `arm_Q16_wit_ho_SU2ch4_vs_SO4ch2` | 15 | +0.8073 +/- 0.1234 | [0.739, 0.876] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `arm_D8_wit_ho_SU2ch4_vs_SO4ch2` | 15 | -0.0990 +/- 0.1798 | [-0.199, 0.001] | 3/11/1 | 0.0603027 | 0.067627 | 0.0649414 |
| `arm_Dic3_wit_ho_SU2ch8_vs_SO4ch4` | 15 | +0.2486 +/- 0.2999 | [0.083, 0.415] | 7/2/6 | 0.0195312 | 0.0195312 | 0.0227865 |
| `arm_D6_wit_ho_SU2ch8_vs_SO4ch4` | 15 | -0.1806 +/- 0.3547 | [-0.377, 0.016] | 4/9/2 | 0.0603027 | 0.0681152 | 0.0649414 |
| `arm_Q16_wit_ho_SU2ch8_vs_SO4ch4` | 15 | +0.4885 +/- 0.2519 | [0.349, 0.628] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `arm_D8_wit_ho_SU2ch8_vs_SO4ch4` | 15 | -0.4500 +/- 0.4723 | [-0.712, -0.188] | 3/12/0 | 0.0045166 | 0.00537109 | 0.00602214 |
| `c1_ff_Q16_1or_zanti_SO4ch2_vs_SU2ch4` | 15 | +0.4687 +/- 0.2119 | [0.351, 0.586] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `c1_ff_Q16_1or_zanti_SO4ch4_vs_SU2ch8` | 15 | +0.3965 +/- 0.1712 | [0.302, 0.491] | 15/0/0 | 6.10352e-05 | 6.10352e-05 | 0.000244141 |
| `c1_ff_Dic3_1or_allnc_SO4ch4_vs_SU2ch8` | 15 | +0.0253 +/- 0.0870 | [-0.023, 0.074] | 8/7/0 | 0.276855 | 0.276855 | 0.276855 |

#### 4B. Post-Hoc Training-Accuracy & Generalization-Gap (`train - ho`) Crossovers (Fitting vs Completion; Both Arms Contribute)

The training-accuracy crossover is significant in **`5` of `6` pairings** — it is **not** significant for `O12_rank8_wit` (`+0.0701`, `t95 [-0.043, 0.183]`, `p = 0.213867`, signs `7/4/4`, where both `SU2_ch8` and `SO4_ch4` fit at `>= 0.93`). **Sign convention & algebraic identity:** with `gap = train_acc - ho_acc`, `ho_crossover = train_crossover - gap_crossover` is an exact algebraic identity (not an independent test), so a **negative** gap crossover means the held-out crossover exceeds the fitting crossover; across the 6 pairings, `39%–84%` of each held-out crossover is not explained by the fitting difference. **Both `SU(2)` and `SO(4)` contribute:** `SO4_ch4` prefers the dihedral partner within each order (`Dic3 0.731 < D6 0.947`; `Q16 0.503 < D8 0.875`). A candidate algebraic account for the `SO(4)` side (untested here; testable via left/right isoclinic decomposition of `SO(4)`): `Q16`'s abelianization is `Z2 x Z2` (`z in [Q16, Q16]`) and every irrep with `z -> -I` is quaternionic, so any faithful `SO(4)` channel for `Q16` must conjugate into the thin `SU(2)_L` or `SU(2)_R` subgroup, whereas `Dic3` admits an alternative faithful real 4-dim rep (`Z4` character plus 2-dim `D3` irrep) and `D6`/`D8` admit many — predicting `Q16 < Dic3` and dicyclic below dihedral within each order (it does not predict `D8 < D6` across orders).

| Pairing & Order (`witnessed`) | `SU2` Train (`FS=-1 / +1`) | `SO4` Train (`FS=-1 / +1`) | Train Crossover `[t95]` | Train Tie-Perm `p` | Gen-Gap Crossover (`train-ho`) `[t95]` | Gen-Gap Tie-Perm `p` | Gap Share of HO Xover |
|---|---:|---:|---|---:|---|---:|---:|
| `O12_rank4_wit` (`SU2_ch4__R_lin` vs `SO4_ch2__R_lin`) | 0.974 / 0.773 | 0.653 / 0.824 | +0.3722 [0.239, 0.505] | 0.000183105 | -0.5250 [-0.708, -0.342] | 0.000183105 | 59% |
| `O12_rank8_wit` (`SU2_ch8__R_lin` vs `SO4_ch4__R_lin`) | 0.985 / 0.932 | 0.978 / 0.995 | +0.0701 [-0.043, 0.183] | 0.213867 | -0.3590 [-0.623, -0.095] | 0.00500488 | 84% |
| `O12_width_wit` (`SU2_ch4__R_lin` vs `SO4_ch4__R_lin`) | 0.974 / 0.773 | 0.978 / 0.995 | +0.2181 [0.157, 0.279] | 0.00012207 | -0.5972 [-0.825, -0.370] | 0.000427246 | 73% |
| `O16_rank4_wit` (`SU2_ch4__R_lin` vs `SO4_ch2__R_lin`) | 0.962 / 0.495 | 0.390 / 0.459 | +0.5368 [0.481, 0.592] | 6.10352e-05 | -0.3694 [-0.444, -0.295] | 6.10352e-05 | 41% |
| `O16_rank8_wit` (`SU2_ch8__R_lin` vs `SO4_ch4__R_lin`) | 0.992 / 0.818 | 0.711 / 0.919 | +0.3816 [0.257, 0.506] | 0.000244141 | -0.5569 [-0.739, -0.374] | 0.000305176 | 59% |
| `O16_width_wit` (`SU2_ch4__R_lin` vs `SO4_ch4__R_lin`) | 0.962 / 0.495 | 0.711 / 0.919 | +0.6750 [0.564, 0.786] | 6.10352e-05 | -0.4385 [-0.558, -0.319] | 6.10352e-05 | 39% |

### 5. Deterministic Split-Mask / Latin-Square Baselines & Full 40-Row Decomposition

| Group | Stratum | Splits | Unique Masks | Latin Forced Mean (Naked Singles) | Latin Uniform Cand Mean |
|---|---|---:|---:|---:|---:|
| `Dic3` | `witnessed` | 15 | 15 | 1.000 | 1.000 |
| `Dic3` | `1-orient` | 15 | 15 | 0.036 | 0.380 |
| `D6` | `witnessed` | 15 | 15 | 0.914 | 0.957 |
| `D6` | `1-orient` | 15 | 15 | 0.044 | 0.391 |
| `Q16` | `witnessed` | 15 | 15 | 1.000 | 1.000 |
| `Q16` | `1-orient` | 15 | 15 | 0.047 | 0.381 |
| `D8` | `witnessed` | 15 | 15 | 0.983 | 0.992 |
| `D8` | `1-orient` | 15 | 15 | 0.039 | 0.375 |

#### 5B. Complete 40-Row Decomposition (`5 Arms x 4 Groups x 2 Strata`, Pooled Counts & Seed-Level `t95` CIs)

| Group | Stratum | Arm | Train | Elem Acc `[t95]` | Coset Acc `[t95]` | Pooled `sign-given-coset` | `z`-Partner Hits | NC `comm_rate` | `z`-Anti `comm_rate` (swap) | `cxc` Flips |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|
| `Dic3` | `witnessed` | `SU2_ch4__R_lin` | 0.974 | 0.896 [0.790, 1.001] | 0.897 [0.794, 1.000] | 0.998 (645/646) | 1/720 (0.001) | 0.028 | n/a (0 za) | 0/30 |
| `Dic3` | `witnessed` | `SO4_ch2__R_lin` | 0.653 | 0.379 [0.231, 0.528] | 0.506 [0.394, 0.617] | 0.750 (273/364) | 91/720 (0.126) | 0.114 | n/a (0 za) | 6/30 |
| `Dic3` | `witnessed` | `U1_ch4` | 0.503 | 0.240 [0.168, 0.312] | 0.286 [0.222, 0.350] | 0.840 (173/206) | 33/720 (0.046) | 0.172 | n/a (0 za) | 0/30 |
| `Dic3` | `witnessed` | `SU2_ch8__R_lin` | 0.985 | 0.979 [0.954, 1.004] | 0.979 [0.954, 1.004] | 1.000 (705/705) | 0/720 (0.000) | 0.006 | n/a (0 za) | 0/30 |
| `Dic3` | `witnessed` | `SO4_ch4__R_lin` | 0.978 | 0.731 [0.569, 0.892] | 0.817 [0.698, 0.935] | 0.895 (526/588) | 62/720 (0.086) | 0.017 | n/a (0 za) | 5/30 |
| `Dic3` | `1-orient` | `SU2_ch4__R_lin` | 0.952 | 0.445 [0.322, 0.569] | 0.457 [0.342, 0.573] | 0.974 (481/494) | 13/1080 (0.012) | 0.050 | n/a (0 za) | 1/60 |
| `Dic3` | `1-orient` | `SO4_ch2__R_lin` | 0.644 | 0.130 [0.091, 0.168] | 0.221 [0.180, 0.263] | 0.586 (140/239) | 99/1080 (0.092) | 0.144 | n/a (0 za) | 3/60 |
| `Dic3` | `1-orient` | `U1_ch4` | 0.537 | 0.167 [0.128, 0.205] | 0.223 [0.185, 0.262] | 0.747 (180/241) | 61/1080 (0.056) | 0.174 | n/a (0 za) | 5/60 |
| `Dic3` | `1-orient` | `SU2_ch8__R_lin` | 0.992 | 0.554 [0.420, 0.687] | 0.555 [0.421, 0.688] | 0.998 (598/599) | 1/1080 (0.001) | 0.048 | n/a (0 za) | 0/60 |
| `Dic3` | `1-orient` | `SO4_ch4__R_lin` | 0.973 | 0.218 [0.144, 0.292] | 0.350 [0.265, 0.435] | 0.622 (235/378) | 143/1080 (0.132) | 0.087 | n/a (0 za) | 9/60 |
| `D6` | `witnessed` | `SU2_ch4__R_lin` | 0.773 | 0.297 [0.188, 0.406] | 0.368 [0.264, 0.472] | 0.808 (214/265) | 51/720 (0.071) | 0.089 | n/a (0 za) | 3/30 |
| `D6` | `witnessed` | `SO4_ch2__R_lin` | 0.824 | 0.678 [0.527, 0.829] | 0.704 [0.563, 0.845] | 0.963 (488/507) | 19/720 (0.026) | 0.072 | n/a (0 za) | 3/30 |
| `D6` | `witnessed` | `U1_ch4` | 0.461 | 0.192 [0.121, 0.262] | 0.285 [0.230, 0.340] | 0.673 (138/205) | 67/720 (0.093) | 0.247 | n/a (0 za) | 5/30 |
| `D6` | `witnessed` | `SU2_ch8__R_lin` | 0.932 | 0.767 [0.606, 0.927] | 0.775 [0.617, 0.933] | 0.989 (552/558) | 6/720 (0.008) | 0.106 | n/a (0 za) | 0/30 |
| `D6` | `witnessed` | `SO4_ch4__R_lin` | 0.995 | 0.947 [0.864, 1.030] | 0.958 [0.890, 1.026] | 0.988 (682/690) | 8/720 (0.011) | 0.006 | n/a (0 za) | 1/30 |
| `D6` | `1-orient` | `SU2_ch4__R_lin` | 0.831 | 0.135 [0.107, 0.163] | 0.225 [0.192, 0.258] | 0.601 (146/243) | 97/1080 (0.090) | 0.106 | n/a (0 za) | 7/60 |
| `D6` | `1-orient` | `SO4_ch2__R_lin` | 0.661 | 0.237 [0.192, 0.282] | 0.317 [0.268, 0.365] | 0.749 (256/342) | 86/1080 (0.080) | 0.113 | n/a (0 za) | 7/60 |
| `D6` | `1-orient` | `U1_ch4` | 0.524 | 0.160 [0.102, 0.218] | 0.231 [0.178, 0.283] | 0.695 (173/249) | 76/1080 (0.070) | 0.156 | n/a (0 za) | 4/60 |
| `D6` | `1-orient` | `SU2_ch8__R_lin` | 0.921 | 0.170 [0.127, 0.214] | 0.259 [0.203, 0.316] | 0.657 (184/280) | 96/1080 (0.089) | 0.143 | n/a (0 za) | 8/60 |
| `D6` | `1-orient` | `SO4_ch4__R_lin` | 0.993 | 0.575 [0.403, 0.747] | 0.628 [0.475, 0.781] | 0.916 (621/678) | 57/1080 (0.053) | 0.050 | n/a (0 za) | 3/60 |
| `Q16` | `witnessed` | `SU2_ch4__R_lin` | 0.962 | 0.912 [0.853, 0.972] | 0.912 [0.853, 0.972] | 1.000 (876/876) | 0/960 (0.000) | 0.010 | 0.000 (0.000) | 0/30 |
| `Q16` | `witnessed` | `SO4_ch2__R_lin` | 0.390 | 0.105 [0.081, 0.130] | 0.230 [0.187, 0.274] | 0.457 (101/221) | 120/960 (0.125) | 0.147 | 0.200 (0.150) | 3/30 |
| `Q16` | `witnessed` | `U1_ch4` | 0.206 | 0.065 [0.047, 0.082] | 0.130 [0.104, 0.156] | 0.496 (62/125) | 63/960 (0.066) | 0.103 | 0.094 (0.094) | 2/30 |
| `Q16` | `witnessed` | `SU2_ch8__R_lin` | 0.992 | 0.992 [0.974, 1.010] | 0.992 [0.974, 1.010] | 1.000 (952/952) | 0/960 (0.000) | 0.000 | 0.000 (0.000) | 0/30 |
| `Q16` | `witnessed` | `SO4_ch4__R_lin` | 0.711 | 0.503 [0.361, 0.646] | 0.653 [0.508, 0.799] | 0.770 (483/627) | 144/960 (0.150) | 0.132 | 0.272 (0.150) | 3/30 |
| `Q16` | `1-orient` | `SU2_ch4__R_lin` | 0.818 | 0.632 [0.445, 0.819] | 0.638 [0.456, 0.820] | 0.991 (1062/1072) | 10/1680 (0.006) | 0.021 | 0.019 (0.011) | 0/60 |
| `Q16` | `1-orient` | `SO4_ch2__R_lin` | 0.431 | 0.101 [0.074, 0.129] | 0.186 [0.156, 0.217] | 0.543 (170/313) | 143/1680 (0.085) | 0.139 | 0.161 (0.103) | 5/60 |
| `Q16` | `1-orient` | `U1_ch4` | 0.251 | 0.070 [0.057, 0.084] | 0.134 [0.117, 0.151] | 0.524 (118/225) | 107/1680 (0.064) | 0.131 | 0.156 (0.064) | 4/60 |
| `Q16` | `1-orient` | `SU2_ch8__R_lin` | 0.962 | 0.709 [0.535, 0.883] | 0.715 [0.547, 0.882] | 0.992 (1191/1201) | 10/1680 (0.006) | 0.020 | 0.006 (0.003) | 0/60 |
| `Q16` | `1-orient` | `SO4_ch4__R_lin` | 0.691 | 0.238 [0.107, 0.369] | 0.369 [0.250, 0.488] | 0.645 (400/620) | 220/1680 (0.131) | 0.115 | 0.142 (0.111) | 13/60 |
| `D8` | `witnessed` | `SU2_ch4__R_lin` | 0.495 | 0.171 [0.075, 0.266] | 0.223 [0.122, 0.324] | 0.766 (164/214) | 50/960 (0.052) | 0.150 | 0.133 (0.067) | 1/30 |
| `D8` | `witnessed` | `SO4_ch2__R_lin` | 0.459 | 0.270 [0.189, 0.351] | 0.335 [0.268, 0.403] | 0.804 (259/322) | 63/960 (0.066) | 0.118 | 0.150 (0.078) | 2/30 |
| `D8` | `witnessed` | `U1_ch4` | 0.189 | 0.069 [0.057, 0.080] | 0.128 [0.110, 0.147] | 0.537 (66/123) | 57/960 (0.059) | 0.135 | 0.150 (0.061) | 1/30 |
| `D8` | `witnessed` | `SU2_ch8__R_lin` | 0.818 | 0.425 [0.222, 0.628] | 0.456 [0.261, 0.651] | 0.932 (408/438) | 30/960 (0.031) | 0.050 | 0.039 (0.039) | 2/30 |
| `D8` | `witnessed` | `SO4_ch4__R_lin` | 0.919 | 0.875 [0.772, 0.978] | 0.887 [0.793, 0.982] | 0.986 (840/852) | 12/960 (0.013) | 0.023 | 0.022 (0.017) | 0/30 |
| `D8` | `1-orient` | `SU2_ch4__R_lin` | 0.567 | 0.097 [0.067, 0.127] | 0.146 [0.119, 0.173] | 0.663 (163/246) | 83/1680 (0.049) | 0.090 | 0.086 (0.050) | 5/60 |
| `D8` | `1-orient` | `SO4_ch2__R_lin` | 0.443 | 0.114 [0.080, 0.148] | 0.189 [0.158, 0.219] | 0.603 (191/317) | 126/1680 (0.075) | 0.150 | 0.169 (0.083) | 4/60 |
| `D8` | `1-orient` | `U1_ch4` | 0.242 | 0.065 [0.053, 0.077] | 0.124 [0.108, 0.141] | 0.522 (109/209) | 100/1680 (0.060) | 0.125 | 0.100 (0.061) | 2/60 |
| `D8` | `1-orient` | `SU2_ch8__R_lin` | 0.808 | 0.092 [0.071, 0.113] | 0.162 [0.128, 0.196] | 0.570 (155/272) | 117/1680 (0.070) | 0.073 | 0.067 (0.061) | 5/60 |
| `D8` | `1-orient` | `SO4_ch4__R_lin` | 0.721 | 0.315 [0.196, 0.433] | 0.383 [0.278, 0.488] | 0.823 (529/643) | 114/1680 (0.068) | 0.093 | 0.097 (0.061) | 4/60 |

### 6. Part 2 Operator Representation Diagnostics (Homomorphism Null & Per-Channel Best) & `C1` Forward Transport

**Homomorphism null & per-channel structure:** Because `K = R(h) kron R(g)^T` is orthogonal, the optimal-gauge anti-homomorphism twist is closed-form `G* = mean_{g,h} R(h)^T R(gh) R(g)^T` with relative residual `sqrt(1 - ||G*||_F^2 / 4)`. Haar-random operators give an approximate null residual of `sqrt(1 - 1/N^2) ~= 0.997` (`N=12`) and `0.998` (`N=16`), while an exact twisted anti-homomorphism gives `0`. **No arm learned an exact group homomorphism across all channels** (channel means `0.370–0.983`). Per-channel minimums (`opt_min`, `ztr_min` below, averaged across `15` seeds; **note: `opt_min` and `ztr_min` are computed independently across channels and may come from different channels**, so they do not by themselves prove a single channel achieves both simultaneously) show a clear channel-level split: `SU(2)` on `D6`/`D8` remains **far from homomorphic** even in its best channel (`opt_min = 0.764–0.966`; `D6` and `D8` do possess exact central `SU(2)` homomorphisms into `{+I, -I}`, which the adapted channels do not select, and have no non-abelian `SU(2)` image), whereas `SU2_ch4` and `SU2_ch8` on `Q16 witnessed` reach low single-channel residuals (`opt_min = 0.053` / `0.075`) and strongly negative minimum channel traces (`ztr_min = -0.999` / `-0.999`), `Dic3 witnessed` reaches `opt_min = 0.158` / `0.192` (`ztr_min = -0.963` / `-0.987`), and `SO4_ch4` reaches `opt_min = 0.160` on `D6` and `0.211` on `D8`.

| Group | Stratum | Arm | NC `ff_cos` (`== b_o0`) | NC `b_free_cos` | `z`-Anti `ff_cos` | Opt-Gauge Anti Res (Mean / Best Ch) | Center Trace `Tr(R_hat(z))/4` (Mean / Min Ch) |
|---|---|---|---:|---:|---:|---:|---:|
| `Dic3` | `witnessed` | `SU2_ch4__R_lin` | +0.021 | -0.000 | n/a | 0.634 / 0.158 | -0.031 / -0.963 |
| `Dic3` | `witnessed` | `SO4_ch2__R_lin` | -0.035 | -0.024 | n/a | 0.774 / 0.699 | +0.041 / -0.392 |
| `Dic3` | `witnessed` | `U1_ch4` | +0.076 | +0.082 | n/a | n/a (U1) | -0.142 / -0.803 |
| `Dic3` | `witnessed` | `SU2_ch8__R_lin` | +0.074 | +0.076 | n/a | 0.638 / 0.192 | +0.122 / -0.987 |
| `Dic3` | `witnessed` | `SO4_ch4__R_lin` | +0.062 | +0.057 | n/a | 0.658 / 0.425 | +0.064 / -0.611 |
| `Dic3` | `1-orient` | `SU2_ch4__R_lin` | -0.037 | -0.045 | n/a | 0.775 / 0.338 | -0.069 / -0.923 |
| `Dic3` | `1-orient` | `SO4_ch2__R_lin` | +0.000 | -0.003 | n/a | 0.964 / 0.955 | -0.010 / -0.135 |
| `Dic3` | `1-orient` | `U1_ch4` | +0.127 | +0.129 | n/a | n/a (U1) | -0.152 / -0.956 |
| `Dic3` | `1-orient` | `SU2_ch8__R_lin` | +0.024 | +0.033 | n/a | 0.842 / 0.502 | -0.012 / -0.923 |
| `Dic3` | `1-orient` | `SO4_ch4__R_lin` | +0.050 | +0.044 | n/a | 0.945 / 0.905 | +0.027 / -0.333 |
| `D6` | `witnessed` | `SU2_ch4__R_lin` | -0.019 | -0.021 | n/a | 0.957 / 0.932 | -0.068 / -0.774 |
| `D6` | `witnessed` | `SO4_ch2__R_lin` | -0.094 | -0.062 | n/a | 0.448 / 0.326 | -0.114 / -0.279 |
| `D6` | `witnessed` | `U1_ch4` | +0.067 | +0.067 | n/a | n/a (U1) | +0.006 / -0.871 |
| `D6` | `witnessed` | `SU2_ch8__R_lin` | +0.108 | +0.145 | n/a | 0.875 / 0.764 | -0.026 / -0.965 |
| `D6` | `witnessed` | `SO4_ch4__R_lin` | +0.060 | +0.056 | n/a | 0.427 / 0.160 | -0.024 / -0.448 |
| `D6` | `1-orient` | `SU2_ch4__R_lin` | -0.022 | -0.022 | n/a | 0.978 / 0.963 | +0.018 / -0.556 |
| `D6` | `1-orient` | `SO4_ch2__R_lin` | +0.035 | +0.026 | n/a | 0.918 / 0.895 | -0.074 / -0.171 |
| `D6` | `1-orient` | `U1_ch4` | +0.070 | +0.066 | n/a | n/a (U1) | -0.208 / -0.838 |
| `D6` | `1-orient` | `SU2_ch8__R_lin` | +0.053 | +0.078 | n/a | 0.961 / 0.884 | -0.007 / -0.842 |
| `D6` | `1-orient` | `SO4_ch4__R_lin` | +0.023 | +0.010 | n/a | 0.834 / 0.648 | +0.003 / -0.398 |
| `Q16` | `witnessed` | `SU2_ch4__R_lin` | -0.177 | -0.199 | -0.446 | 0.460 / 0.053 | -0.253 / -0.999 |
| `Q16` | `witnessed` | `SO4_ch2__R_lin` | +0.017 | +0.018 | +0.102 | 0.960 / 0.949 | +0.131 / -0.092 |
| `Q16` | `witnessed` | `U1_ch4` | -0.003 | -0.002 | -0.029 | n/a (U1) | +0.039 / -0.853 |
| `Q16` | `witnessed` | `SU2_ch8__R_lin` | +0.001 | +0.040 | -0.120 | 0.624 / 0.075 | +0.217 / -0.999 |
| `Q16` | `witnessed` | `SO4_ch4__R_lin` | +0.097 | +0.092 | +0.251 | 0.796 / 0.587 | +0.030 / -0.471 |
| `Q16` | `1-orient` | `SU2_ch4__R_lin` | -0.149 | -0.146 | -0.381 | 0.646 / 0.330 | -0.261 / -0.931 |
| `Q16` | `1-orient` | `SO4_ch2__R_lin` | +0.029 | +0.032 | +0.088 | 0.974 / 0.969 | +0.023 / -0.126 |
| `Q16` | `1-orient` | `U1_ch4` | +0.010 | +0.010 | +0.037 | n/a (U1) | -0.027 / -0.682 |
| `Q16` | `1-orient` | `SU2_ch8__R_lin` | -0.065 | -0.071 | -0.203 | 0.794 / 0.262 | +0.095 / -0.927 |
| `Q16` | `1-orient` | `SO4_ch4__R_lin` | +0.103 | +0.106 | +0.193 | 0.923 / 0.863 | +0.040 / -0.370 |
| `D8` | `witnessed` | `SU2_ch4__R_lin` | +0.003 | +0.009 | -0.013 | 0.965 / 0.946 | -0.070 / -0.653 |
| `D8` | `witnessed` | `SO4_ch2__R_lin` | -0.023 | -0.024 | +0.016 | 0.831 / 0.781 | +0.051 / -0.235 |
| `D8` | `witnessed` | `U1_ch4` | +0.033 | +0.034 | +0.051 | n/a (U1) | -0.086 / -0.836 |
| `D8` | `witnessed` | `SU2_ch8__R_lin` | +0.004 | -0.011 | -0.032 | 0.942 / 0.898 | -0.102 / -0.957 |
| `D8` | `witnessed` | `SO4_ch4__R_lin` | +0.014 | +0.007 | +0.037 | 0.370 / 0.211 | +0.046 / -0.449 |
| `D8` | `1-orient` | `SU2_ch4__R_lin` | -0.030 | -0.038 | -0.033 | 0.981 / 0.966 | -0.104 / -0.711 |
| `D8` | `1-orient` | `SO4_ch2__R_lin` | +0.010 | +0.017 | +0.044 | 0.970 / 0.962 | +0.012 / -0.100 |
| `D8` | `1-orient` | `U1_ch4` | -0.007 | -0.007 | +0.004 | n/a (U1) | -0.034 / -0.800 |
| `D8` | `1-orient` | `SU2_ch8__R_lin` | -0.007 | -0.007 | -0.015 | 0.983 / 0.951 | -0.010 / -0.778 |
| `D8` | `1-orient` | `SO4_ch4__R_lin` | +0.026 | +0.028 | +0.020 | 0.903 / 0.810 | -0.026 / -0.349 |

### 7. Separately Reported Non-Latin Random-Table Leak Detectors (Pipeline Hygiene Controls)

*Note:* These balanced random tables are **not** Latin squares; they test pipeline hygiene and absence of target leakage (not group structure vs Latin structure).

| Leak Detector | Chance | Arm | Mean Held-Out `[t95]` | `Delta` vs Chance | Exact Tie-Perm `p` |
|---|---:|---|---:|---:|---:|
| `random_12` | 0.0833 | `SU2_ch4__R_lin` | 0.0847 [0.0623, 0.1072] | +0.0014 | 0.922363 |
| `random_12` | 0.0833 | `SO4_ch2__R_lin` | 0.0986 [0.0815, 0.1158] | +0.0153 | 0.0859375 |
| `random_12` | 0.0833 | `U1_ch4` | 0.0861 [0.0639, 0.1083] | +0.0028 | 0.77417 |
| `random_12` | 0.0833 | `SU2_ch8__R_lin` | 0.0819 [0.0637, 0.1002] | -0.0014 | 0.980469 |
| `random_12` | 0.0833 | `SO4_ch4__R_lin` | 0.0889 [0.0692, 0.1086] | +0.0056 | 0.739014 |
| `random_16` | 0.0625 | `SU2_ch4__R_lin` | 0.0688 [0.0479, 0.0896] | +0.0063 | 0.693848 |
| `random_16` | 0.0625 | `SO4_ch2__R_lin` | 0.0677 [0.0518, 0.0836] | +0.0052 | 0.506348 |
| `random_16` | 0.0625 | `U1_ch4` | 0.0688 [0.0518, 0.0857] | +0.0063 | 0.520264 |
| `random_16` | 0.0625 | `SU2_ch8__R_lin` | 0.0635 [0.0491, 0.0780] | +0.0010 | 1 |
| `random_16` | 0.0625 | `SO4_ch4__R_lin` | 0.0677 [0.0474, 0.0880] | +0.0052 | 0.773438 |

### 8. EP Gradient Fidelity & `Arm x Group x Stratum` Cap-Hit / Eval-Residual Breakdown

**Post-Hoc Reporting Threshold & Coverage Scope:** The reporting threshold `cosine >= 0.999` and `rel_err <= 0.05` was set **post hoc** (sitting just above the observed maximum relative error `0.0402`); the pre-lock dev gate was `min cosine >= 0.99` on dev seed `101` (`FS = -1` models only). **`50/50`** checked rows satisfy the post-hoc reporting threshold (`min_cos = 0.99920`, `max_rel = 0.0402`, `min_SO4_det = 1.000000`). Coverage is restricted to init and seed `341` converged end-of-training full-batch states (`10` random tangent directions/block). Ideal-regime checks on adapted models were run **only for `Dic3` and `Q16`**, so the worst production row (`SU2_ch4__R_lin` on `trained_D6_wit_s341`, `rel_err = 0.0402`) has **no ideal-regime counterpart**. Cap-hit sweeps are not gradchecked in Part 2 (see Part 1 `C4`).

| Arm | `N` | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Max Res | Post-Hoc Check |
|---|---:|---|---|---|---|---|---:|---|
| `SU2_ch4__R_lin` | 12 | `init_N12` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SU2_ch4__R_lin` | 12 | `init_N12` | `finite_beta_prod` | 1.00000 (0.0011) | 1.00000 (0.0013) | 1.00000 (0.0008) | 1.0e-06 | PASS |
| `SU2_ch4__R_lin` | 16 | `init_N16` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 9.9e-13 | PASS |
| `SU2_ch4__R_lin` | 16 | `init_N16` | `finite_beta_prod` | 1.00000 (0.0011) | 1.00000 (0.0014) | 1.00000 (0.0010) | 1.0e-06 | PASS |
| `SU2_ch4__R_lin` | 12 | `trained_Dic3_wit_s341` | `finite_beta_prod` | 0.99997 (0.0076) | 0.99995 (0.0104) | 0.99996 (0.0091) | 1.0e-06 | PASS |
| `SU2_ch4__R_lin` | 12 | `trained_Dic3_wit_s341` | `ideal` | 1.00000 (0.0001) | 1.00000 (0.0001) | 1.00000 (0.0001) | 1.0e-12 | PASS |
| `SU2_ch4__R_lin` | 12 | `trained_D6_wit_s341` | `finite_beta_prod` | 0.99996 (0.0114) | 0.99920 (0.0402) | 0.99952 (0.0376) | 1.0e-06 | PASS |
| `SU2_ch4__R_lin` | 16 | `trained_Q16_wit_s341` | `finite_beta_prod` | 0.99998 (0.0059) | 0.99999 (0.0055) | 0.99995 (0.0098) | 1.0e-06 | PASS |
| `SU2_ch4__R_lin` | 16 | `trained_Q16_wit_s341` | `ideal` | 1.00000 (0.0001) | 1.00000 (0.0001) | 1.00000 (0.0001) | 1.0e-12 | PASS |
| `SU2_ch4__R_lin` | 16 | `trained_D8_wit_s341` | `finite_beta_prod` | 1.00000 (0.0022) | 1.00000 (0.0029) | 1.00000 (0.0033) | 1.0e-06 | PASS |
| `SO4_ch4__R_lin` | 12 | `init_N12` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 9.9e-13 | PASS |
| `SO4_ch4__R_lin` | 12 | `init_N12` | `finite_beta_prod` | 1.00000 (0.0014) | 1.00000 (0.0007) | 1.00000 (0.0016) | 1.0e-06 | PASS |
| `SO4_ch4__R_lin` | 16 | `init_N16` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 9.9e-13 | PASS |
| `SO4_ch4__R_lin` | 16 | `init_N16` | `finite_beta_prod` | 1.00000 (0.0006) | 1.00000 (0.0007) | 1.00000 (0.0007) | 1.0e-06 | PASS |
| `SO4_ch4__R_lin` | 12 | `trained_Dic3_wit_s341` | `finite_beta_prod` | 1.00000 (0.0017) | 1.00000 (0.0028) | 1.00000 (0.0029) | 1.0e-06 | PASS |
| `SO4_ch4__R_lin` | 12 | `trained_Dic3_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SO4_ch4__R_lin` | 12 | `trained_D6_wit_s341` | `finite_beta_prod` | 1.00000 (0.0011) | 1.00000 (0.0018) | 1.00000 (0.0023) | 1.0e-06 | PASS |
| `SO4_ch4__R_lin` | 16 | `trained_Q16_wit_s341` | `finite_beta_prod` | 1.00000 (0.0015) | 1.00000 (0.0019) | 1.00000 (0.0016) | 1.0e-06 | PASS |
| `SO4_ch4__R_lin` | 16 | `trained_Q16_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SO4_ch4__R_lin` | 16 | `trained_D8_wit_s341` | `finite_beta_prod` | 1.00000 (0.0027) | 1.00000 (0.0026) | 0.99999 (0.0055) | 1.0e-06 | PASS |
| `U1_ch4` | 12 | `init_N12` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `U1_ch4` | 12 | `init_N12` | `finite_beta_prod` | 1.00000 (0.0007) | 1.00000 (0.0006) | 1.00000 (0.0010) | 1.0e-06 | PASS |
| `U1_ch4` | 16 | `init_N16` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `U1_ch4` | 16 | `init_N16` | `finite_beta_prod` | 1.00000 (0.0006) | 1.00000 (0.0014) | 1.00000 (0.0016) | 1.0e-06 | PASS |
| `U1_ch4` | 12 | `trained_Dic3_wit_s341` | `finite_beta_prod` | 1.00000 (0.0016) | 0.99999 (0.0037) | 1.00000 (0.0023) | 1.0e-06 | PASS |
| `U1_ch4` | 12 | `trained_Dic3_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `U1_ch4` | 12 | `trained_D6_wit_s341` | `finite_beta_prod` | 1.00000 (0.0023) | 1.00000 (0.0010) | 1.00000 (0.0013) | 1.0e-06 | PASS |
| `U1_ch4` | 16 | `trained_Q16_wit_s341` | `finite_beta_prod` | 1.00000 (0.0014) | 1.00000 (0.0031) | 1.00000 (0.0016) | 1.0e-06 | PASS |
| `U1_ch4` | 16 | `trained_Q16_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `U1_ch4` | 16 | `trained_D8_wit_s341` | `finite_beta_prod` | 1.00000 (0.0010) | 1.00000 (0.0045) | 1.00000 (0.0021) | 1.0e-06 | PASS |
| `SU2_ch8__R_lin` | 12 | `init_N12` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SU2_ch8__R_lin` | 12 | `init_N12` | `finite_beta_prod` | 1.00000 (0.0004) | 1.00000 (0.0010) | 1.00000 (0.0009) | 1.0e-06 | PASS |
| `SU2_ch8__R_lin` | 16 | `init_N16` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SU2_ch8__R_lin` | 16 | `init_N16` | `finite_beta_prod` | 1.00000 (0.0006) | 1.00000 (0.0008) | 1.00000 (0.0011) | 9.9e-07 | PASS |
| `SU2_ch8__R_lin` | 12 | `trained_Dic3_wit_s341` | `finite_beta_prod` | 1.00000 (0.0005) | 1.00000 (0.0019) | 1.00000 (0.0012) | 1.0e-06 | PASS |
| `SU2_ch8__R_lin` | 12 | `trained_Dic3_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SU2_ch8__R_lin` | 12 | `trained_D6_wit_s341` | `finite_beta_prod` | 1.00000 (0.0011) | 1.00000 (0.0010) | 1.00000 (0.0010) | 1.0e-06 | PASS |
| `SU2_ch8__R_lin` | 16 | `trained_Q16_wit_s341` | `finite_beta_prod` | 1.00000 (0.0010) | 1.00000 (0.0010) | 1.00000 (0.0015) | 1.0e-06 | PASS |
| `SU2_ch8__R_lin` | 16 | `trained_Q16_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SU2_ch8__R_lin` | 16 | `trained_D8_wit_s341` | `finite_beta_prod` | 1.00000 (0.0008) | 1.00000 (0.0007) | 1.00000 (0.0009) | 1.0e-06 | PASS |
| `SO4_ch2__R_lin` | 12 | `init_N12` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0001) | 1.0e-12 | PASS |
| `SO4_ch2__R_lin` | 12 | `init_N12` | `finite_beta_prod` | 0.99999 (0.0037) | 1.00000 (0.0041) | 0.99999 (0.0050) | 1.0e-06 | PASS |
| `SO4_ch2__R_lin` | 16 | `init_N16` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SO4_ch2__R_lin` | 16 | `init_N16` | `finite_beta_prod` | 1.00000 (0.0016) | 1.00000 (0.0018) | 1.00000 (0.0012) | 9.9e-07 | PASS |
| `SO4_ch2__R_lin` | 12 | `trained_Dic3_wit_s341` | `finite_beta_prod` | 0.99999 (0.0048) | 0.99999 (0.0062) | 0.99999 (0.0052) | 1.0e-06 | PASS |
| `SO4_ch2__R_lin` | 12 | `trained_Dic3_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0001) | 1.00000 (0.0001) | 1.0e-12 | PASS |
| `SO4_ch2__R_lin` | 12 | `trained_D6_wit_s341` | `finite_beta_prod` | 1.00000 (0.0019) | 1.00000 (0.0019) | 1.00000 (0.0018) | 1.0e-06 | PASS |
| `SO4_ch2__R_lin` | 16 | `trained_Q16_wit_s341` | `finite_beta_prod` | 1.00000 (0.0011) | 0.99999 (0.0047) | 1.00000 (0.0025) | 1.0e-06 | PASS |
| `SO4_ch2__R_lin` | 16 | `trained_Q16_wit_s341` | `ideal` | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.00000 (0.0000) | 1.0e-12 | PASS |
| `SO4_ch2__R_lin` | 16 | `trained_D8_wit_s341` | `finite_beta_prod` | 1.00000 (0.0016) | 1.00000 (0.0016) | 1.00000 (0.0030) | 1.0e-06 | PASS |

#### 8B. Cap-Hit & Unconverged Evaluation Breakdown by `Arm x Group x Stratum` (`2/750` Episodes with `eval_res >= 1e-6`)

*Metric note:* `Cap Hits / 100 Sweeps` sums free and nudge cap hits (`100 * (free + nudge) / sweeps`, so a sweep hitting both caps counts twice). Across all 5 arms: `SU2_ch4__R_lin` = `0.157`, `SO4_ch2__R_lin` = `0.144`, `U1_ch4` = `0.000`, `SU2_ch8__R_lin` = `0.254`, `SO4_ch4__R_lin` = `0.215`. Converged evaluation residuals (`< 1e-6`) are formatted as `<1e-6`.

| Arm | Group | Stratum | Sweeps | Free Cap Hits | Nudge Cap Hits | Cap Hits / 100 Sweeps | Max Free/Nudge Res | Unconv Eval (`>=1e-6`) | Max Eval Res |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `SU2_ch4__R_lin` | `Dic3` | `witnessed` | 10500 | 5 | 8 | 0.124 | 5.8e-04 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `Dic3` | `1-orient` | 10500 | 7 | 13 | 0.190 | 3.4e-03 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `D6` | `witnessed` | 10500 | 7 | 14 | 0.200 | 4.4e-04 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `D6` | `1-orient` | 10500 | 11 | 11 | 0.210 | 2.0e-03 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `Q16` | `witnessed` | 12750 | 0 | 1 | 0.008 | 6.2e-06 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `Q16` | `1-orient` | 12750 | 3 | 3 | 0.047 | 1.0e-05 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `D8` | `witnessed` | 12750 | 8 | 6 | 0.110 | 3.4e-05 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `D8` | `1-orient` | 12750 | 4 | 10 | 0.110 | 1.0e-03 | 1/15 | 9.10e-06 |
| `SU2_ch4__R_lin` | `random_12` | `random_12` | 10500 | 16 | 28 | 0.419 | 9.6e-04 | 0/15 | <1e-6 |
| `SU2_ch4__R_lin` | `random_16` | `random_16` | 12750 | 10 | 17 | 0.212 | 3.9e-04 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `Dic3` | `witnessed` | 10500 | 18 | 15 | 0.314 | 3.5e-04 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `Dic3` | `1-orient` | 10500 | 14 | 13 | 0.257 | 2.4e-03 | 1/15 | 7.99e-05 |
| `SO4_ch2__R_lin` | `D6` | `witnessed` | 10500 | 12 | 19 | 0.295 | 4.4e-04 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `D6` | `1-orient` | 10500 | 8 | 14 | 0.210 | 4.9e-04 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `Q16` | `witnessed` | 12750 | 0 | 3 | 0.024 | 1.3e-04 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `Q16` | `1-orient` | 12750 | 2 | 2 | 0.031 | 5.0e-06 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `D8` | `witnessed` | 12750 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `D8` | `1-orient` | 12750 | 2 | 2 | 0.031 | 1.2e-03 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `random_12` | `random_12` | 10500 | 13 | 26 | 0.371 | 4.1e-04 | 0/15 | <1e-6 |
| `SO4_ch2__R_lin` | `random_16` | `random_16` | 12750 | 2 | 2 | 0.031 | 1.7e-05 | 0/15 | <1e-6 |
| `U1_ch4` | `Dic3` | `witnessed` | 10500 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `Dic3` | `1-orient` | 10500 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `D6` | `witnessed` | 10500 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `D6` | `1-orient` | 10500 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `Q16` | `witnessed` | 12750 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `Q16` | `1-orient` | 12750 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `D8` | `witnessed` | 12750 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `D8` | `1-orient` | 12750 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `random_12` | `random_12` | 10500 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `U1_ch4` | `random_16` | `random_16` | 12750 | 0 | 0 | 0.000 | 1.0e-06 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `Dic3` | `witnessed` | 10500 | 8 | 16 | 0.229 | 1.6e-03 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `Dic3` | `1-orient` | 10500 | 12 | 10 | 0.210 | 8.7e-04 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `D6` | `witnessed` | 10500 | 19 | 13 | 0.305 | 3.2e-04 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `D6` | `1-orient` | 10500 | 13 | 17 | 0.286 | 9.9e-04 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `Q16` | `witnessed` | 12750 | 8 | 5 | 0.102 | 8.7e-04 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `Q16` | `1-orient` | 12750 | 6 | 14 | 0.157 | 1.4e-03 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `D8` | `witnessed` | 12750 | 19 | 22 | 0.322 | 2.3e-03 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `D8` | `1-orient` | 12750 | 9 | 13 | 0.173 | 6.3e-04 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `random_12` | `random_12` | 10500 | 17 | 38 | 0.524 | 2.4e-03 | 0/15 | <1e-6 |
| `SU2_ch8__R_lin` | `random_16` | `random_16` | 12750 | 9 | 27 | 0.282 | 6.8e-04 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `Dic3` | `witnessed` | 10500 | 3 | 1 | 0.038 | 3.1e-06 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `Dic3` | `1-orient` | 10500 | 5 | 2 | 0.067 | 6.5e-05 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `D6` | `witnessed` | 10500 | 3 | 9 | 0.114 | 8.7e-04 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `D6` | `1-orient` | 10500 | 3 | 5 | 0.076 | 2.0e-03 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `Q16` | `witnessed` | 12750 | 25 | 30 | 0.431 | 2.7e-04 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `Q16` | `1-orient` | 12750 | 9 | 19 | 0.220 | 2.4e-04 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `D8` | `witnessed` | 12750 | 13 | 20 | 0.259 | 5.8e-04 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `D8` | `1-orient` | 12750 | 8 | 10 | 0.141 | 9.3e-05 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `random_12` | `random_12` | 10500 | 3 | 7 | 0.095 | 4.4e-05 | 0/15 | <1e-6 |
| `SO4_ch4__R_lin` | `random_16` | `random_16` | 12750 | 28 | 47 | 0.588 | 4.4e-04 | 0/15 | <1e-6 |

### 9. Preregistration Lock (Self-Attested) & External `shasum -a 256` Provenance Digests

- **Preregistration locked at (UTC):** `2026-11-26T04:34:51Z` *(local and self-attested — `8s` before run start, unlocked `generate_report.py`; externally anchored only from promotion commit time forward)*
- **Fresh cohort started (UTC):** `2026-11-26T04:34:59Z` | **Finished (UTC):** `2026-11-26T05:30:49Z` (`3350.0s`)
- **Environment:** Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`
- **Full bundle:** `results_fs.json` (including full `raw_runs`), `d395_replay_lib.py` + `d395_replay_lib.diff`, `part1_d395_audit.py`, `part1_d395_audit.json`, `dev_sweep_fs.json`, `PREREG_LOCK.json`, `audit_round2_extract.json`, `REPORT.md`, and `provenance_check.log`.

```text
4b781d8add1bf33b4165c782e7554c9ff5a95335ca0c091f73dc66d0a3317d0b  d395_replay_lib.py
24c5a9cb75eea833b15472a2edafb3f44fc8c44e7accd5584d22f143842f520d  d395_replay_lib.diff
a94f66b044d9ca28ffe773e69ae43cf793b56625cda994d0bd6b93d01c2e9400  part1_d395_audit.py
deb5f1e4818f3c07556a8297d58bf884c10bef91e06b9e3ad9f6db581693a7db  part1_d395_audit.json
613e68ef7ad4cda88d3c8dd4dec443e77b0852e328749940428f5b269e09d08d  fs_group_tasks.py
ccaec026585ba6c11c249ea265ed57630ff0a54d38468a1417400945093d3d6a  ep_fs_engine.py
92f62f8d2b66e85f73c026daee7bcd42f04c4b6e30fb6fb0a74269bb16379e91  dev_sweep_fs.py
af1d4e6d8d40de3b49f1881ca977554fc6f8fe1abcae129e627b71820c103dec  run_fs_falsifier.py
e3404f44ef7e0c322461cdb05242a0705138e2736a5771b3b7efd56b481c5e32  dev_sweep_fs.json
1c65373c0fd5e14ebe629e89b65c9eb8692f34d0b0b412bb5b045358d68d5cf0  PREREG_LOCK.json
33c8f3cff1309ef7949a27dcd1c3cd26ca85573a53dcffaef4b91a3cf5cbd269  results_fs.json
1bdb8f8bdfef76f10916e18ae7f7e6a13fa886719cc0bc017c4f728421cff3eb  audit_round2_extract.json
0fc8b96066756587e2ac2b05add48a48cf92b8db45dc5c34b6d32d50020bd0cb  generate_report.py
```
