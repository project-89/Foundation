# Stage 2B (`d415_active_questioning_curiosity`): Geometric Active Questioning & Channel-Geometry Polarity Commutator Discrimination in Lie-Transport Oscillator Bodies

> **Provenance & Scope:** Classical coupled-oscillator Lie-transport bodies (`D_T2 = 16`: `Sp2_ch2_tied` on `2 × ℍ^2 ≅ 2 × ℝ^8`, `SO4_ch4_tied` on `4 × ℝ^4`, no neural networks) adapted strictly on 1-hop (`L_word = 2`) pairs (`640/1024` held-in pairs per balanced HiGHS MILP `k = 12` split, `550` sweeps of local two-phase symmetric `±β` Boltzmann-contrast Equilibrium Propagation — symmetric-`β` EP estimate with `O(β^2)` bias, non-stationary finite-`β` rel err `3.80e-06–1.01e-03` vs ideal `1.65e-07–1.94e-05` — at `τ = 2.0`, `β = 0.004`, `PROD_TOL = 1e-07`). Dev calibration (`dev_sweep_d415.py`) selected `(lr_u, lr_r)` on `dev seeds [101, 102]` strictly by 1-hop unseen-pair accuracy; separately, unlocked prototype `proto_dev_d415.py` ran Parts A, B, and C on dev seed `101` so task regimes were designed with sight of dev-101 outcomes (strictly disjoint from fresh seeds `701–720`). All `6` pre-fresh files were hashed into `PREREG_LOCK.json` prior to executing `n = 20` fresh disjoint seeds `701–720` (`80` adapted bodies, `1753.7s`; Python/NumPy/Numba pinned to 1 thread via `OMP/OPENBLAS/MKL/NUMBA/VECLIB=1`, while SciPy HiGHS MILP manages its own internal solver threads during split generation; `sys.flags.optimize = 0`). **Post-hoc audit update (`D1–D2`):** Following independent Opus 5.5 adversarial audits, **`AQ4` is withdrawn as a confirmatory claim** because varying `c_probe` (`0.40` vs `0.80`) shifts its uninformed `q = 0.5` null to `+0.40`; Holm `m = 4` is retained conservatively for the `3` valid confirmatory primaries (`AQ1–AQ3`, **`3/3` reject** at Holm `p = 7.62939e-06`). None of the `5` execution/dev artifacts or `results_d415.json` was modified (`generate_report.py` post-hoc patch archived with pre-fresh copy + unified diff). Gradchecks: `16/16` PASS (`14` non-stationary directional + `2` stationary-zero on seed `701`); cap hits: `0`; `max_eval_res = 9.996e-08` (`< 1e-07`); `E_plan` fixed-`T_lo` polish violations: `0/2496000`; `NaN/Inf` scan: `0/32675` floats.

## Executive Summary (`AQ1–AQ3` Valid Confirmatory Primaries; `AQ4` Withdrawn; `n = 20` Fresh Seeds `701–720`, Holm `m = 4`)

**Pre-registered Holm-Bonferroni (`α = 0.05`, family size `m = 4` retained conservatively after withdrawing `AQ4`; Holm-Bonferroni is valid under arbitrary dependence across tests, while each exact two-sided Wilcoxon signed-rank test assumes independent paired seed differences symmetric under `H_0`):** **`3/3` valid confirmatory primaries (`AQ1–AQ3`) reject** at the exact `n = 20` permutation floor (`2/1048576 = 1.90735e-06`, Holm `m = 4` floor `7.62939e-06`; because all `20/20` seeds share the same sign, Wilcoxon, sign test, and LOO saturate at the floor — primary statistical content is unanimous `20/20` sign plus effect magnitudes and mechanistic decomposition).
- **`AQ1` (Active Questioning vs. Blind Rushing, High-Penalty Regime `R=1.0, L=3.0, c_probe=0.4` — VALID CONFIRMATORY):** `+1.5670 ± 0.1639`, `t95 [+1.4903, +1.6437]`, signs `20/0/0`, exact DP `p = 1.90735e-06`, Holm `p = 7.62939e-06`, Reject=`YES` (proper uninformed `q = 0.5` null `= -0.40 < 0`; near the `p = q = 1` ceiling `+1.600`).
- **`AQ2` (Max-Divergence Question vs. Random Probe at Matched `c_probe=0.4` — VALID CONFIRMATORY, Narrowed Scope):** `+1.3220 ± 0.1103`, `t95 [+1.2704, +1.3736]`, signs `20/0/0`, exact DP `p = 1.90735e-06`, Holm `p = 7.62939e-06`, Reject=`YES` (proper uninformed `q = 0.5` null `= 0.000`; near the `4:2` probe-mix ceiling `+1.333`). *Qualification (`M2, N2`):* Because 4 of 6 scripted probes have `op_1 == op_2` (`Q ≡ 0` identically for any transport), rejecting dummy probes is structural; `AQ2` measures the payoff of learned transport on the chosen informative probe versus random 4:2 dilution. Among pre-registered contrasts, learning-dependent separation between antipodal (`Q ≈ 4`) and coset (`Q ≈ 2`) probes appears only in the deterministic worst-case `AdvNoise` step (`+0.8775`, `18/2/0`, `q_BY = 2.78818e-05`, not realistic isotropic noise), while exploratory 1-seed stressed isotropic noise (§10D) shows a `≤ 2.5` pp gap vs. random-among-`Q>0` (`+6.0–7.0` pp vs. `Coset-Only`) without a formal test.
- **`AQ3` (`Sp2_ch2` 8D `ℍ`-Linear vs. `SO4_ch4` 4D Real Channel-Geometry Polarity Commutator Viability on `E_- = 2^{1+4}_-` — VALID CONFIRMATORY):** `+1.6325 ± 0.3143`, `t95 [+1.4854, +1.7796]`, signs `20/0/0`, exact DP `p = 1.90735e-06`, Holm `p = 7.62939e-06`, Reject=`YES`. On matched `E_+ = 2^{1+4}_+` (`FS = +1`), the viability difference favors `SO4_ch4` (`SO4 − Sp2 = +0.4882`, `q_BY = 0.00136457`), yielding a **disordinal crossover (opposite signs on E_- [Holm p < 0.05] and E_+ [q_BY < 0.05])** (`+2.1208` on viability; `+0.5527`, disordinal crossover (opposite signs on E_- and E_+, both q_BY < 0.05), on pure pre-planning polarity-ID). *Notable structural strengths:* (i) dev tuning worked *against* this crossover (each arm was saturated on its matched group and effectively tuned on the group where it loses); (ii) within `E_-`, `SO4_ch4` achieves high Part A 1-hop ID (`0.987`) yet collapses on Part B 2-step commutator polarity-ID (`0.652`); (iii) under model-free oracle planning, pure polarity-ID accounts for `+1.3900` of the gap, while actual Part B toxin-hit rates (§10C) show `E_-/SO4_ch4` planning errors also land on the antipodal toxin `z·g_hat`. *Qualifications (`M6, M7`):* `AQ3` is an end-to-end architectural capacity effect pairing a dimension-`< 8` real obstruction on `E_-` against a quaternionic commutant obstruction on `E_+` (no `SO8_ch2` arm is included).
- **`AQ4` (Act-vs-Probe Phase Boundary Interaction — WITHDRAWN AS CONFIRMATORY [`D1`/`C1`]):** Raw locked value `+1.7769 ± 0.1145` (`20/0/0`, nominal Holm `p = 7.62939e-06`), **WITHDRAWN from confirmatory claims** because varying `c_probe` between regimes (`0.40` vs `0.80`) makes the uninformed `q = 0.5` null equal `+0.40 > 0` (empirically verified on untrained `sw=0` and `R`-shuffled bodies in §10B) and algebraically forces `Gate − Always_Probe ≥ +0.20` in the low regime for every possible agent (`+0.80` for an uninformed agent). Moreover, `Act_vs_Probe_Gate` evaluates supplied task constants `(R, L, c_probe, p_0)` rather than an internally estimated reliability `q̂`.

### Protocol-Deviations Register (`D1–D2`)

- **`D1` (Withdrawal of `AQ4` from confirmatory claims & post-hoc repair of `generate_report.py`):** Pre-fresh locked `generate_report.py` (`e804f7049325df12...`, archived verbatim at `reviews/generate_report_locked_e804f704.py`) presented `AQ4` as a confirmed primary rejection. Opus 5.5 Round-1 audit (`C1`) showed that shifting `c_probe` (`0.40` vs `0.80`) shifts `AQ4`'s uninformed `q = 0.5` null to `+0.40` and forces low-regime `Gate − Always_Probe ≥ +0.20` for any agent. `generate_report.py` was patched post-hoc (`reviews/generate_report_locked_to_final.diff`) to withdraw `AQ4` as confirmatory while retaining Holm `m = 4` for `AQ1–AQ3`, tighten all scope disclosures (`M1–M10`, `m1–m12`, `N1–N7`), and add §10 exploratory read-only diagnostics. None of the `5` execution/dev files or `results_d415.json` was modified.
- **`D2` (Docstring & trace-logging discrepancies in locked files):** (a) Locked `d415_tasks.py` docstrings retain an earlier unnormalized scale note (`Q ≈ 4.0 / 8.0`) whereas locked `d415_engine.py` evaluates on the unit sphere `S^{15}` (`Q_max = 4.0`, `Q_coset ≈ 2.0`), plus an unedited draft remark in `make_part_b_polarity_episodes`; (b) locked `dev_sweep_d415.py`'s docstring mentions both `finite_beta_prod` and `ideal` dev gradchecks, whereas the locked code runs `finite_beta_prod` only (at `sw = 50` and final `sw = 550`, seed `101`); (c) `d415_engine.py::eval_part_b_polarity` logged raw `R_all[z_idx]` traces while `compute_homomorphism_diagnostics` computed gauge-fixed `R_c(0)^T R_c(z)` traces; §3 reports gauge-fixed `z_trace_mean` and `z_trace_min` consistently from `homomorphism.per_channel`.

### Honest Physical Scope, Closed-Form Payoff Algebra, & Remaining-Scaffold Disclosures

1. **Closed-form Part A payoff structure (`C1`, `M1`):** With paired draws, misses scoring `0`, probe ID accuracy `q`, and planning accuracy `p`, Part A contrasts follow closed-form linear functions of `p(q − 0.5)`: `AQ1 ≈ 4.0p(q − 0.5) − 0.4` (`q=0.5` null `-0.4`, ceiling `+1.600`), `AQ2 ≈ (8/3)p(q − 0.5)` (`q=0.5` null `0.0`, ceiling `+1.333`), `AQ4 ≈ 2.8p(q − 0.5) + 0.4` (`q=0.5` null **`+0.4`**, invalid!), and low-regime `Gate − Always_Probe ≈ 0.8 − 1.2p(q − 0.5)` (`≥ +0.20` for every agent, `+0.80` for uninformed). Thus on `E_-/Sp2_ch2` (`p = 0.996, q = 1.000`), `AQ1` and `AQ2` reflect near-exact learned 1-hop transport rather than independent behavioral primitives.
2. **Exact algebraic transport at evaluation vs. oscillator dynamics (`M3`, `n5`):** Quartic-well coupled-oscillator relaxation (`_nb_relax_boltz_ep`) is used for 1-hop symmetric-`β` EP adaptation (`O(β^2)` bias, non-stationary finite-`β` rel err `3.80e-06–1.01e-03` vs ideal `1.65e-07–1.94e-05`, without explicit computational-graph backprop) and 1-hop accuracy readout; continuous ODE annealing (`E_plan`, `R = 1`) is used for depth-`2` planning. Parts A, B, and C probe predictions and `classifyHyp` evaluate exact orthogonal Lie-transport matrix action `M(g) û(x)` on the unit sphere `S^{15}` (`û(g) = U(g)/√n_ch`, `‖û‖₂ = 1.000`). The sensory observation `obs = û(y_true) + η·dir` lives in the learner's own learned coordinates (modeling sensory transduction matching Lean's `euclidDist obs (z y_true) ≤ η`, not an independent external sensor), and isotropic noise `η = 0.85` in `ℝ^{16}` projects only `~η/4 ≈ 0.21` onto the decision axis (`≪ 0.707` coset margin), so noise barely stresses primary Part A ID (stressed isotropic noise is explored in §10D).
3. **Channel-dimension vs. commutant mechanisms in `AQ3` (`M6`, `M10`):** On `E_- = 2^{1+4}_-`, `SO4_ch4` (`d_ch = 4 < 8`) is blocked by the Lean dimension-`< 8` real obstruction (`extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv`), whereas an `SO(8)` real 8D channel can embed `E_-`; on `E_+ = 2^{1+4}_+`, `Sp2_ch2` is blocked by its quaternionic (`ℍ`) commutant. The `E_-`/`E_+` crossover therefore pairs a channel-dimension obstruction with a commutant obstruction (an `SO8_ch2` arm is future work). Moreover, the Lean real-obstruction theorem governs exact homomorphisms (`Q = 0`); adapted `E_-/SO4_ch4` is non-homomorphic (`Q_comm = 0.542`, `Q_anti = 0.766`), empirically failing via high transport error (`ε_1hop = 0.564`) and collapsed commutator discrimination (`Q_gap = +0.223`, `polID = 0.652`).
4. **Partial multi-channel lifts (`M5`):** `has_faithful_lift` counts a seed if *any* channel lifts (`any(...)`). Across `20` seeds, `E_-/Sp2_ch2` achieves `20/20` any-channel faithful lifts and **`18/20` all-channel (`2/2`) faithful lifts** (partial-lift seeds `[702, 705]` lift on 1 of 2 channels, yielding `Q_anti = 2.0` and `Δ = √2`; programmatically verified via `_require` to equal both the negative `AdvNoise` seeds `[702, 705]` and the `2` lowest `Q`-gap seeds `[702, 705]`); `E_+/SO4_ch4` achieves `13/20` any-channel and `0/20` all-channel (`4/4`) faithful lifts (mean `0.75/4` faithful channels). `Q_max = 4.0` is the sphere theoretical ceiling, attained only when all channels lift faithfully.
5. **Part C Lean certificate status (`M8`):** The `0 / 80993` error count inside `η + L·ε_path < Δ/2` is a **numerical consistency / unit-check verification** of the kernel-checked Euclidean triangle inequality under orthogonal transport (`max_orth_err = 2.66e-15`), not an empirical test that could falsify the theorem; likewise the boundary-aligned curve uses the exact worst-case direction `adv_dir`. The genuine empirical content of Part C is the measured `ε_1hop` reduction across adaptation (`0.493 -> 0.0009`), the architectural gap (`0.0009` vs `0.564`), and the resulting depth-dependent accuracy curves.
6. **Remaining outer-loop & protocol scaffold (`N4`, `m7–m9`, `n4`, `n6`):** (a) Probes are selected by an outer-loop `argmax Q(a)` over a scripted `6`-probe menu (`4` dummy `op_1 == op_2`, `1` coset, `1` antipodal in Part A; `4` commuting, `2` anticommuting in Part B), and planning uses fixed depth `d = 2` over `K = 4` generators `(1, 2, 4, 8)` via single-trajectory (`R = 1`) `E_plan` (zero word enumeration, zero replicas); (b) tie-breaking sends exact `|d1 − d2| ≤ 1e-12` ties to `blind_choice` in Parts A/B (sharing `blind_choice` with `Blind_Act`, which reduces `AQ2` variance on dummy probes) and uses `d1 < d2` in Part C/replay; (c) `E_-` and `E_+` share initial body RNG draws per `(arm, seed)` (paired, not independent); (d) `artifacts/d415_curiosity_replay.jsonl` is an **illustrative visual replay** (separate planner seed tag `41590`, sinusoidal mental-simulation blend, synthetic `energy = -Q`, hard-coded `ep_invariant_ok = True`), verified against `d414`'s `normalize_frame_record`; (e) `max_eval_res < 1e-07` holds by solver stopping rule, and polish checks cover the `39` fixed-`T_lo` steps per trajectory; (f) `PREREG_LOCK.json` is locally self-attested prior to running fresh seeds `701–720`.

## 1. Pre-Registered Primary Holm-Bonferroni Family (`AQ1–AQ3` Valid; `AQ4` Withdrawn; `n = 20` Fresh Seeds `701–720`)

| ID | Status | Contrast | Mean ± SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact `2^{n_nz}` DP `p` | Holm `p` (`m=4`) | Confirmatory Decision |
|---|---|---|---:|---|---|---|---:|---:|---:|---|
| **AQ1** | Valid | Active questioning vs. blind rushing (`E_-/Sp2`, `R=1.0, L=3.0, c=0.4`) | +1.5670 ± 0.1639 | [+1.4903, +1.6437] | [+1.5008, +1.6380] | +1.5500 [+1.4350, +1.6600] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | REJECT (YES) |
| **AQ2** | Valid (see Exec Summary & Scope §1) | Max-`Q(a)` vs. random probe at matched `c=0.4` (`E_-/Sp2`, 4:2 mix) | +1.3220 ± 0.1103 | [+1.2704, +1.3736] | [+1.2750, +1.3700] | +1.3200 [+1.2750, +1.3800] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | REJECT (YES) |
| **AQ3** | Valid (end-to-end) | `Sp2_ch2` (8D `ℍ`) vs. `SO4_ch4` (4D `ℝ`) polarity viability (`E_-`) | +1.6325 ± 0.3143 | [+1.4854, +1.7796] | [+1.5017, +1.7675] | +1.6000 [+1.4213, +1.8675] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | REJECT (YES) |
| **AQ4** | **WITHDRAWN (`D1`/`C1`)** | Phase interaction (`c=0.4` vs `c=0.8`; invalid `q=0.5` null `+0.40`) | +1.7769 ± 0.1145 | [+1.7233, +1.8305] | [+1.7307, +1.8266] | +1.7650 [+1.6845, +1.8420] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | WITHDRAWN (C1) |

### 1B. Sensitivity Tests & Leave-One-Seed-Out (LOO) Robustness (`AQ1–AQ4`)

*Note (`n1–n3`):* Primary decision rule is the exact `2^{n_nz}` DP Wilcoxon signed-rank test; sign test, Pratt Wilcoxon (`pratt_method` is inferred from tie/zero presence), and paired-`t` are sensitivity checks. Bootstrap 95% percentile CIs reuse RNG seed `20261128` across contrasts (`10,000` resamples).

| ID | Confirmatory Status | Exact `2^{n_nz}` DP `p` | Exact Sign-Test `p` | Pratt Wilcoxon `p` (Inferred Method) | Paired-`t` `p` | Worst LOO `2^{n_nz-1}` `p` (Dropped Seed) |
|---|---|---:|---:|---:|---:|---|
| **AQ1** | Valid | 1.90735e-06 | 1.90735e-06 | 8.79488e-05 (norm-approx) | 2.37596e-20 | 3.8147e-06 (`any of all 20 seeds`) |
| **AQ2** | Valid (see Exec Summary & Scope §1) | 1.90735e-06 | 1.90735e-06 | 8.58463e-05 (norm-approx) | 3.34371e-22 | 3.8147e-06 (`any of all 20 seeds`) |
| **AQ3** | Valid (end-to-end) | 1.90735e-06 | 1.90735e-06 | 8.84492e-05 (norm-approx) | 2.06654e-15 | 3.8147e-06 (`any of all 20 seeds`) |
| **AQ4** | **WITHDRAWN (`D1`/`C1`)** | 1.90735e-06 | 1.90735e-06 | 8.7824e-05 (norm-approx) | 2.52557e-24 | 3.8147e-06 (`any of all 20 seeds`) |

## 2. Part A: Hidden-Hypothesis Probe Discrimination & Viability Across All 4 Cells

| Cell (`Group / Arm`) | 1-Hop Unseen | `Q` (Uninf / Coset / Anti) | Sel Informative (Anti) | ID Acc (Cur / Rand / Blind) | Adv-Noise ID (Anti / Coset) | `E_plan` `R=1` | High Viab (Cur / Rand / Blind) | Low Viab (Cur / Blind) |
|---|---:|---|---:|---|---|---:|---|---|
| `E_minus / Sp2_ch2` | 1.000 | 0.00 / 2.00 / 3.80 | 1.000 (0.966) | 1.000 / 0.668 / 0.506 | 0.900 / 0.022 | 0.996 | +0.594 / -0.728 / -0.973 | +0.197 / +0.406 |
| `E_minus / SO4_ch4` | 0.876 | 0.00 / 2.08 / 1.11 | 1.000 (0.042) | 0.987 / 0.649 / 0.506 | 0.000 / 0.044 | 0.771 | +0.297 / -0.721 / -0.756 | -0.043 / +0.322 |
| `E_plus / SO4_ch4` | 0.992 | 0.00 / 2.08 / 1.34 | 1.000 (0.117) | 0.997 / 0.680 / 0.507 | 0.000 / 0.070 | 0.887 | +0.451 / -0.672 / -0.874 | +0.080 / +0.366 |
| `E_plus / Sp2_ch2` | 0.664 | 0.00 / 2.03 / 2.95 | 1.000 (0.767) | 0.974 / 0.662 / 0.507 | 0.088 / 0.031 | 0.598 | -0.003 / -0.728 / -0.667 | -0.235 / +0.256 |

## 3. Part B: Hidden-Polarity Commutator Questioning (`E_-` & `E_+` Disordinal Crossover)

*Note (`M5, m11`):* Both `Any-Ch` and `All-Ch` faithful lift counts are reported, and `z`-traces are gauge-fixed (`R_c(0)^T R_c(z)`) consistently from `homomorphism.per_channel`. On `E_-/Sp2_ch2`, `18/20` seeds lift faithfully on both channels (`Q_anti = 4.0`, `Δ = 2.0`), while partial-lift seeds `[702, 705]` lift on 1 of 2 channels (`Q_anti = 2.0`, `Δ = √2`). On obstructed `E_-/SO4_ch4`, probing reduces viability (`-1.038` vs. Blind `-0.874`).

| Cell (`Group / Arm`) | Faithful Seeds (`Any` / `All` / Mean Ch) | Gauge-Fixed `z`-Trace (Mean / Min) | `Q` (Comm / Anti) | `Q` Gap | Sel Anti-Comm | Polarity-ID (Cur / Rand) | `E_plan` `R=1` | Net Viability (Cur / Rand / Blind) |
|---|---|---|---:|---:|---:|---|---:|---|
| `E_minus / Sp2_ch2` | 20/20 / 18/20 / 1.90/2 | -0.900 / -1.000 | 0.000 / 3.800 | +3.800 | 1.000 | 1.000 / 0.658 | 0.994 | +0.594 / -0.767 / -0.953 |
| `E_minus / SO4_ch4` | 0/20 / 0/20 / 0.00/4 | +0.035 / -0.617 | 0.542 / 0.766 | +0.223 | 0.517 | 0.652 / 0.569 | 0.656 | -1.038 / -1.153 / -0.874 |
| `E_plus / SO4_ch4` | 13/20 / 0/20 / 0.75/4 | -0.049 / -0.711 | 0.276 / 1.206 | +0.931 | 0.908 | 0.925 / 0.639 | 0.828 | -0.022 / -0.879 / -0.916 |
| `E_plus / Sp2_ch2` | 0/20 / 0/20 / 0.00/2 | -0.508 / -0.857 | 1.029 / 1.851 | +0.822 | 0.525 | 0.719 / 0.626 | 0.576 | -0.510 / -0.745 / -0.629 |

## 4. Part C: Multi-Step Transport Error & Probe Horizon Diagnostics (`η + L·ε < Δ/2`)

Numerical consistency check of `ActiveQuestioningHorizon.multihop_question_identifies_with_approx_transport`: across all `80` final adapted bodies plus `20` mid-adaptation (`sw = 50`) `E_-/Sp2_ch2` snapshots, trials satisfying `η + L·ε_path < Δ/2` achieved `100.0%` accuracy (`0 / 80993` errors; as disclosed in Scope §5, this is a numerical unit check of the triangle inequality under orthogonal transport, whereas the empirical measurements are `ε_1hop`, `Δ`, and the depth-dependent accuracy curves below).

| Body Snapshot | Mean `ε_1hop` (p95) | Depth `L` | True `Δ` | Mean Lean `η* = Δ/2 − L·ε` | Boundary-Aligned Acc (`η = 0.50 / 0.85 / 0.95 / 1.00 / 1.05`) | Isotropic Acc (`η = 0.85 / 1.25 / 2.20`) |
|---|---:|---:|---:|---:|---|---|
| `E_-/Sp2 (final sw=550)` | 0.0009 (0.0021) | 1 | 1.941 | +0.970 | 1.00 / 0.90 / 0.90 / 0.20 / 0.00 | 1.00 / 1.00 / 0.96 |
| `E_-/Sp2 (final sw=550)` | 0.0009 (0.0021) | 2 | 1.941 | +0.968 | 1.00 / 0.90 / 0.90 / 0.17 / 0.00 | 1.00 / 1.00 / 0.96 |
| `E_-/Sp2 (final sw=550)` | 0.0009 (0.0021) | 3 | 1.941 | +0.966 | 1.00 / 0.90 / 0.90 / 0.16 / 0.00 | 1.00 / 1.00 / 0.96 |
| `E_-/Sp2 (final sw=550)` | 0.0009 (0.0021) | 4 | 1.941 | +0.963 | 1.00 / 0.90 / 0.90 / 0.17 / 0.00 | 1.00 / 1.00 / 0.96 |
| `E_-/Sp2 (mid sw=50)` | 0.4930 (0.8047) | 1 | 1.883 | +0.360 | 0.97 / 0.73 / 0.53 / 0.02 / 0.00 | 0.99 / 0.98 / 0.93 |
| `E_-/Sp2 (mid sw=50)` | 0.4930 (0.8047) | 2 | 1.883 | -0.352 | 0.94 / 0.56 / 0.18 / 0.01 / 0.00 | 0.99 / 0.97 / 0.91 |
| `E_-/Sp2 (mid sw=50)` | 0.4930 (0.8047) | 3 | 1.883 | -1.136 | 0.91 / 0.37 / 0.05 / 0.00 / 0.00 | 0.98 / 0.96 / 0.87 |
| `E_-/Sp2 (mid sw=50)` | 0.4930 (0.8047) | 4 | 1.883 | -1.955 | 0.87 / 0.24 / 0.02 / 0.00 / 0.00 | 0.97 / 0.95 / 0.87 |
| `E_minus__SO4_ch4 (sw=550)` | 0.5642 (0.8249) | 1 | 1.145 | -0.067 | 0.13 / 0.00 / 0.00 / 0.00 / 0.00 | 0.90 / 0.81 / 0.69 |
| `E_minus__SO4_ch4 (sw=550)` | 0.5642 (0.8249) | 2 | 1.146 | -0.846 | 0.07 / 0.00 / 0.00 / 0.00 / 0.00 | 0.72 / 0.69 / 0.61 |
| `E_minus__SO4_ch4 (sw=550)` | 0.5642 (0.8249) | 3 | 1.145 | -1.685 | 0.05 / 0.00 / 0.00 / 0.00 / 0.00 | 0.62 / 0.60 / 0.57 |
| `E_minus__SO4_ch4 (sw=550)` | 0.5642 (0.8249) | 4 | 1.145 | -2.525 | 0.03 / 0.00 / 0.00 / 0.00 / 0.00 | 0.57 / 0.56 / 0.54 |
| `E_plus__SO4_ch4 (sw=550)` | 0.3508 (0.5652) | 1 | 1.213 | +0.180 | 0.74 / 0.00 / 0.00 / 0.00 / 0.00 | 0.99 / 0.95 / 0.81 |
| `E_plus__SO4_ch4 (sw=550)` | 0.3508 (0.5652) | 2 | 1.213 | -0.344 | 0.53 / 0.00 / 0.00 / 0.00 / 0.00 | 0.94 / 0.89 / 0.77 |
| `E_plus__SO4_ch4 (sw=550)` | 0.3508 (0.5652) | 3 | 1.212 | -0.926 | 0.45 / 0.00 / 0.00 / 0.00 / 0.00 | 0.90 / 0.85 / 0.73 |
| `E_plus__SO4_ch4 (sw=550)` | 0.3508 (0.5652) | 4 | 1.211 | -1.512 | 0.42 / 0.00 / 0.00 / 0.00 / 0.00 | 0.87 / 0.83 / 0.73 |
| `E_plus__Sp2_ch2 (sw=550)` | 0.7368 (1.1060) | 1 | 1.713 | +0.028 | 0.72 / 0.09 / 0.01 / 0.00 / 0.00 | 0.96 / 0.92 / 0.82 |
| `E_plus__Sp2_ch2 (sw=550)` | 0.7368 (1.1060) | 2 | 1.714 | -1.033 | 0.40 / 0.04 / 0.02 / 0.00 / 0.00 | 0.83 / 0.79 / 0.70 |
| `E_plus__Sp2_ch2 (sw=550)` | 0.7368 (1.1060) | 3 | 1.713 | -2.115 | 0.27 / 0.02 / 0.00 / 0.00 / 0.00 | 0.71 / 0.68 / 0.62 |
| `E_plus__Sp2_ch2 (sw=550)` | 0.7368 (1.1060) | 4 | 1.713 | -3.276 | 0.19 / 0.00 / 0.00 / 0.00 / 0.00 | 0.66 / 0.64 / 0.58 |

## 5. Pre-Registered Secondary Contrasts (`m = 17` Locked Family + Deduplicated `m = 9` Subset)

*Note (`m1, m2`):* `q_BY` is valid under arbitrary dependence across tests; `Exact 2^{n_nz} DP p` uses `n_nz = n_pos + n_neg` (e.g., `2^19` for `Eplus_PolarityViab` due to 1 zero tie). Exact algebraic identities, `M2`/`N2` scope caveats, and `C1`-affected contrasts are explicitly tagged; `Dedup q_BY` reports BY on the `9` non-redundant, non-`C1` secondary contrasts alone.

| Secondary Contrast | Mean ± SD | `t95` CI | Signs (`+/-/0`) | Exact `2^{n_nz}` DP `p` | Full `m=17` `q_BY` | Dedup `m=9` `q_BY` |
|---|---:|---|---:|---:|---:|---:|
| `AQ2s_Eminus_Sp2_ID_CuriosityMinusRandom` [4:2 probe-mix ceiling 1/3 (M2)] | +0.3315 ± 0.0256 | [+0.3195, +0.3435] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | 8.09374e-06 |
| `AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset` [deterministic worst-case step (N2)] | +0.8775 ± 0.3773 | [+0.7009, +1.0541] | 18/2/0 | 7.62939e-06 | 2.78818e-05 | 2.42812e-05 |
| `AQ3s_Eminus_PolarityID_Sp2MinusSO4` | +0.3475 ± 0.0933 | [+0.3038, +0.3912] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | 8.09374e-06 |
| `AQ3s_Eminus_Qgap_Sp2MinusSO4` | +3.5766 ± 0.6173 | [+3.2877, +3.8655] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | 8.09374e-06 |
| `AQ3s_Eminus_PlanAcc_Sp2MinusSO4` | +0.3379 ± 0.1278 | [+0.2781, +0.3977] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | 8.09374e-06 |
| `AQ3s_Eplus_PolarityViab_SO4MinusSp2` | +0.4882 ± 0.4873 | [+0.2602, +0.7163] | 17/2/1 | 0.000396729 | 0.00136457 | 0.00112233 |
| `AQ3s_Eplus_PolarityID_SO4MinusSp2` | +0.2053 ± 0.1184 | [+0.1498, +0.2607] | 19/1/0 | 5.72205e-06 | 2.23054e-05 | 2.08125e-05 |
| `AQ3s_Full_FS_Crossover_PolarityViab` [= AQ3 + E_+ reversal] | +2.1208 ± 0.4931 | [+1.8900, +2.3515] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ3s_Full_FS_Crossover_PolarityID` [= E_- ID gap + E_+ ID gap] | +0.5527 ± 0.1248 | [+0.4943, +0.6112] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ4s_Eminus_GateMinusAlwaysProbe_LowPenalty` [forced >= +0.20 for any agent (C1)] | +0.2099 ± 0.0494 | [+0.1868, +0.2330] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ4s_Eminus_GateMinusAlwaysBlind_HighPenalty` [= AQ1 identity] | +1.5670 ± 0.1639 | [+1.4903, +1.6437] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ4s_Eminus_GateMinusAlwaysProbe_Combined` [= 0.5 * Low-Penalty Gate identity; forced >= +0.10] | +0.1050 ± 0.0247 | [+0.0934, +0.1165] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ4s_Eminus_GateMinusAlwaysBlind_Combined` [= 0.5 * AQ1 identity] | +0.7835 ± 0.0820 | [+0.7451, +0.8219] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ1s_Eplus_SO4_CuriosityMinusBlind_High` | +1.3245 ± 0.1852 | [+1.2378, +1.4112] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | 8.09374e-06 |
| `AQ2s_Eplus_SO4_CuriosityMinusRandom_High` | +1.1230 ± 0.1537 | [+1.0511, +1.1949] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | 8.09374e-06 |
| `AQ4s_Eplus_SO4_PhaseBoundaryInteraction` [shifted q=0.5 null = +0.40 (C1)] | +1.6103 ± 0.1296 | [+1.5497, +1.6709] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |
| `AQ4s_Eplus_SO4_GateMinusAlwaysProbe_Low` [forced >= +0.20 for any agent (C1)] | +0.2858 ± 0.0599 | [+0.2577, +0.3139] | 20/0/0 | 1.90735e-06 | 7.96623e-06 | excluded (dup/C1) |

## 6. Dev Calibration (`dev seeds [101, 102]`, 3-Point Pre-Registered Ray at Fixed `τ = 2.0`, `550` Sweeps, `PROD_TOL = 1e-07`)

| Arm | Selected Cfg | `(lr_u, lr_r, tau)` | Pre-Reg Grid Status | `cfg 0` (`E_-/E_+`) | `cfg 1` (`E_-/E_+`) | `cfg 2` (`E_-/E_+`) |
|---|---:|---|---|---|---|---|
| `Sp2_ch2` | cfg 1 | `(5.5, 15.0, 2.0)` | `strict_interior` | 1.000/0.716 | 1.000/0.747 | 1.000/0.736 |
| `SO4_ch4` | cfg 0 | `(3.5, 10.0, 2.0)` | `edge_cfg0` | 0.846/1.000 | 0.833/1.000 | 0.841/1.000 |

*Note (`M9`):* On the locked 3-point ray, `SO4_ch4` landed at `edge_cfg0`. Section 10E reports a post-hoc dev-only lower-LR extension (`cfg -2`, `cfg -1` on dev seeds `101–102` only) showing a flat plateau from `cfg -1` to `cfg 2` and confirming `SO4_ch4`'s `E_-` deficit is not a learning-rate calibration artifact.

## 7. Complete EP Finite-Difference Gradchecks (`16/16` PASS; `2` Stationary-Zero Rows; Seed `701` Only)

*Note (`m5`):* All adapted-body gradchecks are evaluated on fresh seed `701` only. `2` converged `E_-/Sp2_ch2` rows pass on `R_tan` via the pre-registered stationary-point zero rule (`‖ep‖ ≤ 1e-6`, `‖fd‖ ≤ 1e-6`, `abs_err ≤ 1e-6`), while all `14` remaining rows pass non-stationary directional checks (`min cos = 1.000000`, `max rel = 1.014e-03`).

| Arm | Checkpoint | Regime | `U_tan` cos / rel (`‖ep‖`, `‖fd‖`) | `R_tan` cos / rel (`‖ep‖`, `‖fd‖`) | Stat-Zero? | Pass |
|---|---|---|---|---|---|---|
| `Sp2_ch2` | `init_N32_Sp2_ch2_tied` | `ideal` | 1.000000 / 6.37e-06 (`1.3e-01`, `1.3e-01`) | 1.000000 / 6.45e-06 (`5.4e-02`, `5.4e-02`) | no | PASS |
| `Sp2_ch2` | `init_N32_Sp2_ch2_tied` | `finite_beta_prod` | 1.000000 / 1.05e-04 (`1.3e-01`, `1.3e-01`) | 1.000000 / 1.04e-04 (`5.4e-02`, `5.4e-02`) | no | PASS |
| `SO4_ch4` | `init_N32_SO4_ch4_tied` | `ideal` | 1.000000 / 1.73e-05 (`1.7e-01`, `1.7e-01`) | 1.000000 / 1.17e-05 (`7.0e-02`, `7.0e-02`) | no | PASS |
| `SO4_ch4` | `init_N32_SO4_ch4_tied` | `finite_beta_prod` | 1.000000 / 2.81e-04 (`1.7e-01`, `1.7e-01`) | 1.000000 / 1.86e-04 (`7.0e-02`, `7.0e-02`) | no | PASS |
| `Sp2_ch2` | `mid_sw50_E_minus_Sp2_ch2_s701` | `finite_beta_prod` | 1.000000 / 1.43e-04 (`3.2e-02`, `3.2e-02`) | 1.000000 / 1.52e-04 (`1.1e-02`, `1.1e-02`) | no | PASS |
| `Sp2_ch2` | `adapted_sw550_E_minus_Sp2_ch2_s701` | `finite_beta_prod` | 1.000000 / 3.80e-06 (`2.9e-03`, `2.9e-03`) | 0.000001 / 9.57e-01 (`1.8e-11`, `1.4e-10`) | R_tan | PASS |
| `Sp2_ch2` | `adapted_sw550_E_minus_Sp2_ch2_s701` | `ideal` | 1.000000 / 2.52e-07 (`2.9e-03`, `2.9e-03`) | 0.000001 / 9.50e-01 (`2.2e-11`, `1.4e-10`) | R_tan | PASS |
| `SO4_ch4` | `mid_sw50_E_minus_SO4_ch4_s701` | `finite_beta_prod` | 1.000000 / 2.84e-04 (`5.1e-02`, `5.1e-02`) | 1.000000 / 3.56e-04 (`2.1e-02`, `2.1e-02`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_minus_SO4_ch4_s701` | `finite_beta_prod` | 1.000000 / 3.17e-04 (`3.3e-02`, `3.3e-02`) | 1.000000 / 1.97e-04 (`7.8e-03`, `7.8e-03`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_minus_SO4_ch4_s701` | `ideal` | 1.000000 / 1.94e-05 (`3.3e-02`, `3.3e-02`) | 1.000000 / 1.42e-05 (`7.8e-03`, `7.8e-03`) | no | PASS |
| `SO4_ch4` | `mid_sw50_E_plus_SO4_ch4_s701` | `finite_beta_prod` | 1.000000 / 2.96e-04 (`5.5e-02`, `5.5e-02`) | 1.000000 / 3.58e-04 (`1.6e-02`, `1.6e-02`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_plus_SO4_ch4_s701` | `finite_beta_prod` | 1.000000 / 1.01e-03 (`2.3e-03`, `2.3e-03`) | 1.000000 / 7.20e-04 (`5.4e-04`, `5.4e-04`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_plus_SO4_ch4_s701` | `ideal` | 1.000000 / 1.65e-07 (`2.3e-03`, `2.3e-03`) | 1.000000 / 1.71e-07 (`5.4e-04`, `5.4e-04`) | no | PASS |
| `Sp2_ch2` | `mid_sw50_E_plus_Sp2_ch2_s701` | `finite_beta_prod` | 1.000000 / 1.52e-04 (`4.6e-02`, `4.6e-02`) | 1.000000 / 8.61e-05 (`2.9e-02`, `2.9e-02`) | no | PASS |
| `Sp2_ch2` | `adapted_sw550_E_plus_Sp2_ch2_s701` | `finite_beta_prod` | 1.000000 / 1.49e-04 (`5.4e-02`, `5.4e-02`) | 1.000000 / 6.59e-05 (`4.7e-02`, `4.7e-02`) | no | PASS |
| `Sp2_ch2` | `adapted_sw550_E_plus_Sp2_ch2_s701` | `ideal` | 1.000000 / 8.85e-06 (`5.4e-02`, `5.4e-02`) | 1.000000 / 4.27e-06 (`4.7e-02`, `4.7e-02`) | no | PASS |

## 8. Complete Per-Seed Primary Contrasts (`n = 20` Fresh Seeds `701–720`)

| Seed | `AQ1` (`Cur − Blind`, High) | `AQ2` (`Cur − Rand`, High) | `AQ3` (`Sp2 − SO4`, `E_-` Polarity) | `AQ4` (`WITHDRAWN`) | `E_+` Polarity (`SO4 − Sp2`) |
|---:|---:|---:|---:|---:|---:|
| 701 | +1.8600 | +1.6000 | +1.8600 | +1.9820 | +0.3600 |
| 702 | +1.5650 | +1.2600 | +2.1050 | +1.7720 | +0.0650 |
| 703 | +1.4400 | +1.2400 | +2.1900 | +1.6880 | +0.9200 |
| 704 | +1.7600 | +1.3800 | +1.9600 | +1.9120 | +0.5850 |
| 705 | +1.3350 | +1.0800 | +1.2150 | +1.6180 | +0.9400 |
| 706 | +1.6600 | +1.3800 | +1.3500 | +1.8420 | +0.6850 |
| 707 | +1.5600 | +1.3200 | +1.4450 | +1.7720 | -0.4400 |
| 708 | +1.7600 | +1.4400 | +2.0000 | +1.9120 | +0.1500 |
| 709 | +1.3800 | +1.2800 | +1.4650 | +1.6460 | +1.0450 |
| 710 | +1.5000 | +1.2600 | +1.4650 | +1.7300 | +0.1500 |
| 711 | +1.6600 | +1.3200 | +1.8200 | +1.8420 | -0.5300 |
| 712 | +1.4000 | +1.3000 | +1.0400 | +1.6600 | +0.9850 |
| 713 | +1.4200 | +1.1200 | +1.7750 | +1.6740 | +0.5100 |
| 714 | +1.5000 | +1.3200 | +1.5100 | +1.7300 | +0.0000 |
| 715 | +1.5800 | +1.3400 | +1.3100 | +1.7860 | +0.7400 |
| 716 | +1.5800 | +1.3800 | +1.3350 | +1.7860 | +0.8250 |
| 717 | +1.4800 | +1.3200 | +1.7150 | +1.7160 | +0.7650 |
| 718 | +1.9400 | +1.3800 | +1.8900 | +2.0380 | +0.0600 |
| 719 | +1.5400 | +1.4200 | +1.5150 | +1.7580 | +0.8250 |
| 720 | +1.4200 | +1.3000 | +1.6850 | +1.6740 | +1.1250 |

## 9. Illustrative Observatory Replay Artifact & Cryptographic Provenance

- **Illustrative Observatory Replay (`artifacts/d415_curiosity_replay.jsonl`):** `60` frames (seed `701`, `E_- / Sp2_ch2_tied`, episode `0`, separate planner seed tag `41590`, sinusoidal visual blend during mental simulation, synthetic `energy = -Q`, hard-coded `ep_invariant_ok = True`), verified against `d414` `observatory_adapter.normalize_frame_record` (`max_Q = 4.0000`, `id_correct = True`, `reached_true_goal = True`, SHA-256 `001fa9cf9ae386db...`).
- `PREREG_LOCK.json` timestamp (locally self-attested): `2026-11-28T08:05:28Z`
- Fresh cohort UTC: `2026-11-28T08:05:29Z` -> `2026-11-28T08:34:42Z` (runtime `1753.7s`)
- Verified integrity: `NaN/Inf = 0/32675`, `max_eval_res = 9.996e-08` (`< 1e-07`), `caps = 0`, `polish_viol = 0/2496000`, `max_orth_err = 2.665e-15`, `max_det_err = 3.775e-15`, `max_u_norm_err = 3.331e-16`
- `sys.flags.optimize`: lock=`0`, fresh=`0`
- Libraries: Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`

| Artifact | Status | SHA-256 Digest |
|---|---|---|
| `d415_tasks.py` | Locked (pre-fresh, bit-exact) | `3b03ad18307c2ef19aee27c3c28c432e595c0cf3a3325990b69361938b632bfc` |
| `d415_engine.py` | Locked (pre-fresh, bit-exact) | `9841db2cf502eaece58f4717a610514d021c46b4a3a00579869aadb6d1fbd864` |
| `dev_sweep_d415.py` | Locked (pre-fresh, bit-exact) | `9199162711b2694b21ea9cc28e4ff59d2a309692c966369d0dbcd24678800efe` |
| `run_d415.py` | Locked (pre-fresh, bit-exact) | `0e4125caf138cc4cc9ac8b1a85cb1b9c65baecff87c3a77088786c0b79be5062` |
| `generate_report.py` | Post-hoc repaired (locked archive: `e804f7049325...`) | `6027e275d7a6d3f6778a967c98c3ffc1d5558f1bb6bc395d5b9d701dba8b301b` |
| `dev_sweep_d415.json` | Locked (pre-fresh, bit-exact) | `72b1334deb4566befbf58e19128e99b28678332e3104e5ad2851f3f000b27279` |
| `PREREG_LOCK.json` | Lock manifest | `4ec1aa8c02fb92a27d49e3f08892b63811d03d6ca737ca6c98b58567dc84e1bd` |
| `results_d415.json` | Confirmatory output (unmodified) | `29b1efa75abbcf9e34f71562ce78870daeb6783e185b4bdf3c6d9958a3b2968d` |
| `proto_dev_d415.py` | Unlocked dev-101 prototype (archived) | `f32e5551e5cd6f9881803c900fecb9f75b092ca7206657f4d6d515c643335702` |
| `reviews/run_r1_diagnostics.py` | Post-hoc read-only diagnostic artifact | `435e1237594e02cc1c482da4b62efd2fc7c2db335838157164399813f3896733` |
| `reviews/r1_audit_diagnostics.json` | Post-hoc read-only diagnostic artifact | `421f32832ce0049944df2d2c689a3124194005462be0170cab6a9c154ee711fd` |
| `artifacts/d415_curiosity_replay.jsonl` | Illustrative observatory replay JSONL | `001fa9cf9ae386dbb6886f7ddf04f0c84ad6adc89c38a088c6e98b56e16260e4` |

## 10. Exploratory Post-Hoc Audit Diagnostics (Strictly Separated from Confirmatory Contrasts)

All metrics below come from read-only post-hoc script `reviews/run_r1_diagnostics.py` (`reviews/r1_audit_diagnostics.json`), which imports the locked `d415_engine.py` and `d415_tasks.py` and leaves `results_d415.json` and all 5 locked execution/dev files completely untouched.

### 10A. Exploratory Fixed-`c_probe` Rescoring (`C1, N3`, `R=1.0, c_probe=0.6` Fixed, `L=3.0` vs `0.0`)

Rescoring the stored `E_-/Sp2_ch2` hit/toxin rates across all `20` fresh seeds at fixed `c_probe = 0.60` (`L_high = 3.0` vs `L_low = 0.0`, where any uninformed `q = 0.5` agent scores `0.000` on the interaction): High `Cur − Blind = +1.3670` (`20/0/0`), Low `Cur − Blind = -0.1082` (`0/20/0`), Fixed-`c` Interaction `= +1.4752 ± 0.1227` (`20/0/0`). *Caveat (`N3`):* Even at fixed `c_probe = 0.60` and `L_low = 0.0`, `Low Cur − Blind ≤ 0.50 − 0.60 = -0.10` is algebraically forced for every agent (so `0/20/0` carries no statistical information), and the fixed-`c` interaction reduces algebraically to `3.0 × (toxin_blind − toxin_cur)` — i.e., the toxin-avoidance component of `AQ1`, not an independent phase-boundary capability. Testing an adaptive act-vs-probe phase boundary requires a new locked cohort with an internally estimated reliability gate `q̂` near the threshold.

### 10B. Read-Only Negative Controls on Seed `701` (`M1`, Empirical Confirmation of `C1`)

| Negative Control (`E_-/Sp2_ch2`, Seed 701) | Part A `AQ1` (`Cur−Blind`) | Part A `AQ2` (`Cur−Rand`) | Locked `AQ4` (`Spurious Null +0.40`) | Part A ID (`Cur`) | Part A `E_plan` | Part B Pol-ID | Part B Viab |
|---|---:|---:|---:|---:|---:|---:|---:|
| Untrained (`sw = 0`) | -0.415 | -0.025 | +0.386 | 0.505 | 0.100 | 0.490 | -0.470 |
| `R`-Shuffled (trained `U`, permuted `R`) | -0.390 | +0.015 | +0.400 | 0.515 | 0.260 | 0.440 | -0.805 |

### 10C. Part B Outcome Rates & Counterfactual Apportionment of `AQ3` (`M7, N1`, All `20` Fresh Seeds)

| Cell (`E_-`) | Policy | Mean Hit True (`+1`) | Mean Hit Toxin (`−3`) | Mean Miss (`0`) | Mean Net Viability |
|---|---|---:|---:|---:|---:|
| `E_- / Sp2_ch2` | `Curiosity_Probe` | 0.995 | 0.000 | 0.005 | +0.594 |
| `E_- / Sp2_ch2` | `Random_Probe` | 0.654 | 0.341 | 0.006 | -0.767 |
| `E_- / Sp2_ch2` | `Blind_Act` | 0.506 | 0.486 | 0.007 | -0.953 |
| `E_- / SO4_ch4` | `Curiosity_Probe` | 0.519 | 0.386 | 0.096 | -1.038 |
| `E_- / SO4_ch4` | `Random_Probe` | 0.493 | 0.416 | 0.091 | -1.153 |
| `E_- / SO4_ch4` | `Blind_Act` | 0.458 | 0.444 | 0.098 | -0.874 |

- **Model-free headline (oracle planning, `p = 1`, no misses):** Holding planning perfect eliminates misses, so the pure polarity-ID viability gap is identically `(1 + 3) × ΔpolID =` **`+1.3900 ± 0.3733`** (`20/0/0`) out of the actual `+1.6325` `AQ3` gap.
- **Model-dependent planning term & antipodal-toxin spillover (`N1`):** Under a *misses-score-0* approximation (`V_oracleID = p·R − c`), the pure planning term equals `Δplan_acc =` `+0.3379 ± 0.1278` (`20/0/0`) and the residual is `-0.0954`. However, as the stored outcome table above shows, the misses-score-0 model understates `E_-/SO4_ch4`'s planning penalty: under `Blind_Act`, `E_-/SO4_ch4` reaches `hit_true = 0.458` and `hit_toxin = 0.444` (`miss = 0.098`, whereas `1 − p_SO4 = 0.344`), meaning approximately **`71.6%`** of planning errors land directly on the central antipode `z·(intended target)` (which is the toxin whenever polarity-ID was correct, pushing `Curiosity_Probe` `hit_toxin` to `0.386` and shifting the coupling residual from the misses-score-0 prediction `-0.478` to `-0.095`). Thus on `E_-/SO4_ch4`, the dimension-`< 8` obstruction drives both polarity-ID failure and antipodal planning spillover jointly.

### 10D. Held-In vs. Held-Out Stratification (`M4`) & Exploratory 1-Seed Stressed Isotropic Noise (`M2, M3, N2`, Seed `701`)

- **Held-In (`640`) vs. Strictly Unseen Held-Out (`384`) 1-Hop Transport Error (`M4`, Seed `701`):** `E_-/Sp2_ch2`: `ε_heldin = 3.03e-10`, `ε_heldout = 4.28e-10` (`max = 6.71e-09`); Part A held-in (`n=126`): `ID = 1.000`, `Q = 4.000` vs. strictly unseen held-out (`n=74`): `ID = 1.000`, `Q = 4.000`. `E_-/SO4_ch4`: `ε_heldin = 0.5659` vs. `ε_heldout = 0.7400`.
- **Exploratory 1-seed stressed isotropic noise sweep (seed `701`, no formal hypothesis test):** compares `Curiosity` (`argmax Q`, antipodal) against `Random-among-Q>0` (50/50 antipodal/coset) and `Coset-Only` (`Q ≈ 2`). At deployed `η = 0.85`, the three policies score `1.000 / 1.000 / 1.000`; at `η = 2.0–3.5`, `Curiosity` exceeds `Random-among-Q>0` by at most `2.5` pp (`+6.0–7.0` pp vs `Coset-Only`).

| Isotropic `η` (on `S^{15}`, Seed 701 `E_-/Sp2`) | `Curiosity` (`argmax Q`, Anti) | `Random-among-Q>0` (50/50 Anti/Coset) | `Coset-Only` (`Q ≈ 2`) |
|---:|---:|---:|---:|
| 0.85 | 1.000 | 1.000 | 1.000 |
| 1.50 | 1.000 | 0.985 | 0.975 |
| 2.00 | 0.985 | 0.960 | 0.915 |
| 2.50 | 0.945 | 0.940 | 0.885 |
| 3.00 | 0.910 | 0.895 | 0.840 |
| 3.50 | 0.865 | 0.845 | 0.800 |

### 10E. Dev-Only Lower-LR Extension for `SO4_ch4` (`M9`) & Lean 4 Source Verification (`M10`)

- **Full 5-point dev-only `SO4_ch4` ray (`dev seeds [101, 102]` only):** cfg -2 `(1.2, 3.3)`: `E_-=0.783`, `E_+=1.000`, mean=`0.8913`; cfg -1 `(2.2, 6.0)`: `E_-=0.829`, `E_+=1.000`, mean=`0.9147`; cfg 0 `(3.5, 10.0)`: `E_-=0.846`, `E_+=1.000`, mean=`0.9232`; cfg 1 `(5.5, 15.0)`: `E_-=0.833`, `E_+=1.000`, mean=`0.9167`; cfg 2 `(7.5, 20.0)`: `E_-=0.841`, `E_+=1.000`, mean=`0.9206`. The profile is flat across `cfg -1` through `cfg 2` (`0.915–0.923`), and `SO4_ch4`'s `E_-` unseen accuracy remains `0.783–0.846` at every learning rate, confirming its deficit on `E_-` is not a learning-rate artifact along this ray (`τ`, sweeps, and `lr` ratio fixed).
- **Lean 4 Source & Pre-Built `.olean` Verification (`M10`, read-only text & `.olean` presence check; no `lake build` executed to preserve disjoint write scope):**
  - `ActiveQuestioningAgency.lean`: SHA-256 `20c97ec26a4b73cd...`, `.olean` built=`True` (`mtime >= .lean`: `True`), `no_sorry=True`, `no_custom_axiom=True`, `all_cited_decls_found=True`.
  - `ActiveQuestioningHorizon.lean`: SHA-256 `2e84c89effc6cd23...`, `.olean` built=`True` (`mtime >= .lean`: `True`), `no_sorry=True`, `no_custom_axiom=True`, `all_cited_decls_found=True`.
  - `SpinorPolarityDoubleCover.lean`: SHA-256 `b4e83ff3badef4b8...`, `.olean` built=`True` (`mtime >= .lean`: `True`), `no_sorry=True`, `no_custom_axiom=True`, `all_cited_decls_found=True`.
