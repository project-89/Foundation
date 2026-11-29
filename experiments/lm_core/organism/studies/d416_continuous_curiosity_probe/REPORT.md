# Stage 3A (`d416_continuous_curiosity_probe`): Menu-Free Continuous-Space Curiosity Synthesis, Unconfounded Internal-`q̂` Phase-Boundary Gating, & 3-Geometry Capacity Decomposition

> **Provenance & Pure-Physics Scope:** Pure coupled-oscillator & analytical-geometry experiment (ZERO neural networks, ZERO ML libraries). **Parts A & B** operate in a menu-free continuous 2D anisotropic-noise petri dish `D^2` (`600` prior 1-step interactions per hypothesis, internally partitioned `2/3` map-building + `1/3` Gauss-Markov self-calibration, ZERO oracle leak; `1,000` High-Stakes and `1,000` **statistically independent** Low-Stakes episodes per seed at strictly constant `c_probe = 0.35`). **Part C** adapts `120` shared-frame Lie-group coupled-oscillator bodies (`D_T2 = 16`: `Sp2_ch2` 8D `ℍ`, `SO8_ch2` 8D `ℝ`, `SO4_ch4` 4D `ℝ`) across `E_-` and `E_+` on `n = 20` fresh disjoint seeds `41611–41630` (dev calibration strictly on disjoint seeds `[41601, 41602, 41603]`, runtime `1328.84s`, `max_workers = 2` single-threaded workers). All `8` scripts + dev artifacts were hashed into `PREREG_LOCK.json` prior to fresh execution (`sys.flags.optimize = 0`). Gradchecks: continuous `2/2` PASS (`J_SNR` rel `1.20e-10`, `J_Bare` rel `6.37e-11`), Lie EP `24/24` PASS (`2` stationary-zero); ODE polish violations: `0/38400000` (Parts A/B), `0/1872000` (Part C `E_plan`); cap hits: `0`; `max_eval_res = 9.998e-08`; `NaN/Inf`: `0/20074` floats.

## Executive Summary (`CC1–CC4`, Holm-Bonferroni `m = 4`, `n = 20` Fresh Seeds `41611–41630`)

**Pre-registered Holm-Bonferroni (`α = 0.05`, family size `m = 4`, exact two-sided `2^20` DP Wilcoxon signed-rank test):** **`4/4` primary confirmatory contrasts reject**.
- **`CC1` (Menu-free `Cont_SNR_Curiosity − Blind_Rush` (`R=1, L=3, c=0.35`; null `= -0.35`)):** `+0.7234 ± 0.0975`, `t95 [+0.6778, +0.7690]`, signs `20/0/0`, exact DP `p = 1.90735e-06`, Holm `p = 7.62939e-06`, Reject=`YES`.
- **`CC2` (Menu-free `Cont_SNR_Curiosity − Cont_BareDelta_Curiosity` under anisotropic noise (`c=0.35`; null `= 0.00`)):** `+0.7874 ± 0.1446`, `t95 [+0.7197, +0.8551]`, signs `20/0/0`, exact DP `p = 1.90735e-06`, Holm `p = 7.62939e-06`, Reject=`YES`.
- **`CC3` (Constant-`c=0.35` internal-`q̂` phase boundary `V_comb(Gate) − max(Always_Blind, Always_Probe)` (null `≤ 0.00`)):** `+0.0426 ± 0.0118`, `t95 [+0.0371, +0.0481]`, signs `20/0/0`, exact DP `p = 1.90735e-06`, Holm `p = 7.62939e-06`, Reject=`YES`.
- **`CC4` (3-Geometry joint obstruction bypass `min([SO8−SO4]_{E_-}, [SO8−Sp2]_{E_+})`):** `+0.5963 ± 0.3211`, `t95 [+0.4460, +0.7465]`, signs `19/1/0`, exact DP `p = 3.81470e-06`, Holm `p = 7.62939e-06`, Reject=`YES`.

### Honest Scope, Closed-Form Null Bounds, & Architectural Disclosures

1. **Well-specified polynomial physics in Parts A & B:** Ground-truth dish fields `f_H(p)` (degree 3) and `log(σ^2(p))` (degree 2) live in the same harmonic polynomial basis estimated by the organism from its own `1,200` noisy prior 1-step interactions (`600`/hypothesis, ZERO oracle access to `f_H`, `σ`, or dish orientation `ψ_s`). This cleanly isolates continuous-manifold probe synthesis and anisotropic noise estimation without neural networks; generalizing to non-polynomial / higher-dimensional sensory manifolds is left for future work.
2. **Exact algebraic proof that `CC3` has `≤ 0` uninformed null (fixing `d415`'s `AQ4` `C1` & `N3` flaws):** With strictly constant `c_probe = 0.35` across High-Stakes `(R=1, L=3)` and independent Low-Stakes `(R=1, L=0)`, any fixed single policy (`Always_Blind` or `Always_Probe`) achieves `V_comb(π) − max(V_comb(Blind), V_comb(Probe)) ≤ 0`. For an uninformed agent (`q = 0.5`), probing loses `-0.35` in both regimes, so `E[CC3_uninformed] ≤ 0` for *every* possible gate (`= 0.000` when the gate skips probing, `< 0` if an overconfident gate probes). Moreover, unlike `d415`'s forced low-regime gap (`N3`), `Low: Probe < Blind` is **not** algebraically forced at `R=1.0, L=0.0, c=0.35` (the break-even threshold is `q_crit,Low = 0.85`, while `q_crit,High = 0.5875`). A naive `q=1` threshold gate (`0.5*(R+L) > c`) wrongly probes in Low-Stakes; succeeding on `CC3` requires estimating internal `q̂(u*) ∈ (0.5875, 0.8500)` from the organism's own disjoint self-calibration interactions.
3. **Part C parameter-count disclosure (`SO8_ch2` vs `Sp2_ch2` vs `SO4_ch4`):** All three Lie-transport geometries share the identical `D_T2 = 16` state space (`S^{15}` unit sphere), identical 1-hop EP adaptation, and identical single-trajectory `R=1` `E_plan` planner, but differ in Lie algebra degrees of freedom per symbol: `Sp2_ch2 = 20` (`2 × 10`), `SO4_ch4 = 24` (`4 × 6`), `SO8_ch2 = 56` (`2 × 28`). Because `Sp2_ch2` has *fewer* parameters than `SO4_ch4` yet decisively beats `SO4_ch4` on `E_-`, the `E_-` collapse of `SO4_ch4` cannot be attributed to raw parameter count (`d_ch < 8` real obstruction); simultaneously, `SO8_ch2` vs `Sp2_ch2` on `E_+` holds channel dimension fixed at `d_ch = 8` while removing the quaternionic (`ℍ`) commutant obstruction (with higher real `SO(8)` Lie dimension `28` vs `10` per channel explicitly noted).
4. **Part C evaluation physics vs. oscillator dynamics:** As in `d415`, quartic-well coupled-oscillator relaxation (`_nb_relax_boltz_ep`) drives 1-hop symmetric-`±β` EP adaptation and 1-hop readout, continuous ODE annealing (`E_plan`, `R=1`) drives depth-2 planning, and Part C commutator probe predictions apply exact orthogonal Lie-transport matrices `M(g) û(x)` on `S^{15}` (with sensory noise `η = 0.85` in the learner's coordinates).
5. **Replay & provenance disclosure:** `artifacts/d416_continuous_curiosity_replay.jsonl` is an illustrative 80-frame observatory replay of fresh seed `41611` episode `0` tracing the real ODE flow `u(t)`, validated frame-by-frame against `d414` `observatory_adapter.normalize_frame_record` (`energy = -J_snr`, `ep_invariant_ok = True` visual telemetry). `PREREG_LOCK.json` is locally self-attested prior to running fresh seeds `41611–41630`.

## 1. Pre-Registered Primary Holm-Bonferroni Family (`CC1–CC4`, `m = 4`, `n = 20` Fresh Seeds)

| ID | Contrast | Mean ± SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact `2^{n_nz}` DP `p` | Holm `p` (`m=4`) | Reject |
|---|---|---:|---|---|---|---:|---:|---:|---|
| **CC1** | Menu-free `Cont_SNR_Curiosity − Blind_Rush` (`R=1, L=3, c=0.35`; null `= -0.35`) | +0.7234 ± 0.0975 | [+0.6778, +0.7690] | [+0.6814, +0.7648] | +0.7300 [+0.6440, +0.7790] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | YES |
| **CC2** | Menu-free `Cont_SNR_Curiosity − Cont_BareDelta_Curiosity` under anisotropic noise (`c=0.35`; null `= 0.00`) | +0.7874 ± 0.1446 | [+0.7197, +0.8551] | [+0.7216, +0.8470] | +0.8060 [+0.6730, +0.8990] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | YES |
| **CC3** | Constant-`c=0.35` internal-`q̂` phase boundary `V_comb(Gate) − max(Always_Blind, Always_Probe)` (null `≤ 0.00`) | +0.0426 ± 0.0118 | [+0.0371, +0.0481] | [+0.0378, +0.0480] | +0.0400 [+0.0370, +0.0462] | 20/0/0 | 2/1048576 (1.90735e-06) | 7.62939e-06 | YES |
| **CC4** | 3-Geometry joint obstruction bypass `min([SO8−SO4]_{E_-}, [SO8−Sp2]_{E_+})` | +0.5963 ± 0.3211 | [+0.4460, +0.7465] | [+0.4627, +0.7325] | +0.6475 [+0.3312, +0.8037] | 19/1/0 | 4/1048576 (3.81470e-06) | 7.62939e-06 | YES |

### 1B. Sensitivity Tests & Leave-One-Seed-Out (LOO) Robustness (`CC1–CC4`)

| ID | Exact `2^{n_nz}` DP `p` | Exact Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---|
| **CC1** | 1.90735e-06 | 1.90735e-06 | 8.79488e-05 (norm-approx) | 2.75502e-18 | 3.81470e-06 (`any of all 20 seeds`) |
| **CC2** | 1.90735e-06 | 1.90735e-06 | 1.90735e-06 (exact) | 8.66770e-16 | 3.81470e-06 (`any of all 20 seeds`) |
| **CC3** | 1.90735e-06 | 1.90735e-06 | 8.83239e-05 (norm-approx) | 1.47241e-12 | 3.81470e-06 (`any of all 20 seeds`) |
| **CC4** | 3.81470e-06 | 4.00543e-05 | 3.81470e-06 (exact) | 9.58548e-08 | 7.62939e-06 (`19 seeds (e.g. 41611..41630)`) |

## 2. Parts A & B: Continuous-Space Probe Synthesis, Anisotropic Geometry, `q̂` Calibration & Negative Controls

### 2A. High-Stakes (`R=1.0, L=3.0, c_probe=0.35`) & Independent Low-Stakes (`R=1.0, L=0.0, c_probe=0.35`) Arm Summary

| Regime / Policy | Mean Viability | Probe ID Acc | Probe Rate | Mean `‖u‖` | True `‖Δ‖` | True `σ(p)` | Quiet-Seam `|cos(p, e_2)|` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `High / Cont_SNR_Curiosity` | -0.2874 | 0.766 | 1.000 | 0.619 | 1.347 | 0.919 | 0.754 |
| `High / Cont_BareDelta_Curiosity` | -1.0748 | 0.569 | 1.000 | 1.004 | 2.945 | 9.657 | 0.332 |
| `High / Cont_Random_Probe (matched ‖u‖)` | -0.5324 | 0.704 | 1.000 | 0.616 | 1.558 | 1.764 | 0.636 |
| `High / Blind_Rush` | -1.0108 | 0.766 | 0.000 | 0.619 | 1.347 | 0.919 | 0.754 |
| `High / Internal_qhat_Gate` | -0.2874 | 0.766 | 1.000 | 0.619 | 1.347 | 0.919 | 0.754 |
| `Low  / Internal_qhat_Gate` | +0.5010 | 0.766 | 0.000 | 0.622 | 1.347 | 0.918 | 0.754 |
| `Low  / Naive_q1_Gate (d415-style)` | +0.4159 | 0.766 | 1.000 | 0.622 | 1.347 | 0.918 | 0.754 |
| `Low  / Cont_SNR_Curiosity (Always_Probe)` | +0.4159 | 0.766 | 1.000 | 0.622 | 1.347 | 0.918 | 0.754 |
| `Low  / Blind_Rush (Always_Blind)` | +0.5010 | 0.766 | 0.000 | 0.622 | 1.347 | 0.918 | 0.754 |

### 2B. Internal `q̂` Calibration & Empirical Negative Controls Across All `20` Fresh Seeds

- **Adapted body calibration:** mean internal `q̂_high = 0.7374` vs. empirical realized `ID_high = 0.7657` (mean calibration error `-0.0282`); mean `q̂_low = 0.7374`; internal gate probe rate = **`1.000`** (High-Stakes) vs. **`0.000`** (Low-Stakes).
- **Shuffled-label control internal `q̂`:** mean `q̂ = 0.5180`, gate probe rate = `0.085` (High) / `0.000` (Low).

| Negative Control Metric (`n = 20` Fresh Seeds) | Mean ± SD | Median `[IQR]` | Signs (`+/-/0`) | Expected Null |
|---|---:|---|---:|---|
| `Untrained_CC1` | -0.3500 ± 0.0000 | -0.3500 [-0.3500, -0.3500] | 0/20/0 | `-0.350 < 0` |
| `Untrained_CC2` | +0.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 0/0/20 | `0.000` |
| `Untrained_CC3` | +0.0000 ± 0.0000 | +0.0000 [+0.0000, +0.0000] | 0/0/20 | `<= 0.000` (identically `0`) |
| `Shuffled_CC1` | -0.2932 ± 0.6849 | -0.1760 [-0.9950, +0.2280] | 8/12/0 | `-0.350 < 0` |
| `Shuffled_CC2` | +0.0004 ± 0.6930 | +0.0880 [-0.6550, +0.7080] | 12/8/0 | `0.000` |
| `Shuffled_CC3` | -0.0370 ± 0.0993 | +0.0000 [+0.0000, +0.0000] | 2/4/14 | `<= 0.000` |

## 3. Part C: 3-Geometry Capacity Decomposition (`Sp2_ch2` 8D `ℍ` vs. `SO8_ch2` 8D `ℝ` vs. `SO4_ch4` 4D `ℝ`)

| Cell (`Group / Arm`) | Lie Dim / Sym | 1-Hop Unseen | Faithful (`Any` / `All` / `NonTriv-z`) | Gauge-Fixed `z`-Trace (Mean / Min) | `Q` (Comm / Anti) | `Q` Gap | Polarity-ID (Cur / Rand) | `E_plan` `R=1` | Net Viability (Cur / Rand / Blind) |
|---|---:|---:|---|---|---|---:|---|---:|---|
| `E_minus / Sp2_ch2` | 20 | 1.000 | 20/20 / 18/20 / 20/20 | -0.900 / -1.000 | 0.000 / 3.800 | +3.800 | 1.000 / 0.675 | 0.983 | +0.583 / -0.693 / -0.944 |
| `E_minus / SO8_ch2` | 56 | 0.898 | 2/20 / 0/20 / 2/20 | -0.139 / -0.499 | 0.383 / 1.020 | +0.636 | 0.836 / 0.633 | 0.790 | -0.393 / -0.970 / -0.887 |
| `E_minus / SO4_ch4` | 24 | 0.876 | 0/20 / 0/20 / 0/20 | +0.006 / -0.579 | 0.532 / 0.739 | +0.207 | 0.628 / 0.566 | 0.614 | -1.031 / -1.166 / -0.869 |
| `E_plus / SO8_ch2` | 56 | 0.999 | 0/20 / 0/20 / 4/20 | -0.078 / -0.309 | 0.008 / 2.048 | +2.040 | 1.000 / 0.663 | 0.966 | +0.548 / -0.749 / -0.964 |
| `E_plus / SO4_ch4` | 24 | 0.991 | 15/20 / 0/20 / 15/20 | -0.071 / -0.756 | 0.227 / 1.276 | +1.049 | 0.943 / 0.645 | 0.858 | +0.166 / -0.813 / -0.899 |
| `E_plus / Sp2_ch2` | 20 | 0.642 | 0/20 / 0/20 / 0/20 | -0.433 / -0.855 | 0.968 / 1.730 | +0.762 | 0.710 / 0.619 | 0.578 | -0.524 / -0.727 / -0.620 |

## 4. Pre-Registered Secondary Contrasts (`m = 12`, BH & BY FDR)

| Secondary Contrast | Mean ± SD | `t95` CI | Signs (`+/-/0`) | Exact `2^{n_nz}` DP `p` | `q_BH` | `q_BY` |
|---|---:|---|---:|---:|---:|---:|
| `CC2s_ContSNR_Minus_Random_HighStakes` | +0.2450 ± 0.0746 | [+0.2101, +0.2799] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC2s_ContSNR_Minus_BareDelta_IDAcc` | +0.1969 ± 0.0362 | [+0.1799, +0.2138] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC2s_ContSNR_Minus_Random_IDAcc` | +0.0613 ± 0.0187 | [+0.0525, +0.0700] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC3s_Gate_Minus_AlwaysBlind_HighStakes` | +0.7234 ± 0.0975 | [+0.6778, +0.7690] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC3s_Gate_Minus_AlwaysProbe_LowStakes` | +0.0852 ± 0.0236 | [+0.0742, +0.0962] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC3s_InternalQhatGate_Minus_NaiveQ1Gate_LowStakes` | +0.0852 ± 0.0236 | [+0.0742, +0.0962] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC4s_Eminus_SO8_Minus_SO4_PolarityViab` | +0.6378 ± 0.3849 | [+0.4576, +0.8179] | 19/1/0 | 3.81470e-06 | 4.16149e-06 | 1.29140e-05 |
| `CC4s_Eminus_SO8_Minus_SO4_PolarityID` | +0.2078 ± 0.0755 | [+0.1724, +0.2431] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC4s_Eplus_SO8_Minus_Sp2_PolarityViab` | +1.0725 ± 0.2421 | [+0.9592, +1.1858] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC4s_Eplus_SO8_Minus_Sp2_PolarityID` | +0.2905 ± 0.0720 | [+0.2568, +0.3242] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC4s_Eminus_Sp2_Minus_SO4_PolarityViab` | +1.6140 ± 0.2560 | [+1.4942, +1.7338] | 20/0/0 | 1.90735e-06 | 2.28882e-06 | 7.10269e-06 |
| `CC4s_Eplus_SO4_Minus_Sp2_PolarityViab` | +0.6900 ± 0.5063 | [+0.4531, +0.9269] | 18/2/0 | 3.62396e-05 | 3.62396e-05 | 1.12459e-04 |

## 5. Dev Calibration (`DEV_SEEDS = [41601, 41602, 41603]`, 4-Point Ray at Fixed `τ = 2.0`, `550` Sweeps)

| Arm | Selected Cfg | `(lr_u, lr_r, τ)` | Grid Status | `cfg 0` (`E_-/E_+`) | `cfg 1` (`E_-/E_+`) | `cfg 2` (`E_-/E_+`) | `cfg 3` (`E_-/E_+`) |
|---|---:|---|---|---|---|---|---|
| `Sp2_ch2` | cfg 3 | `(8.5, 22.0, 2.0)` | `edge_cfg3` | 1.000/0.609 | 1.000/0.609 | 1.000/0.589 | 1.000/0.615 |
| `SO8_ch2` | cfg 1 | `(3.8, 10.5, 2.0)` | `interior_plateau` | 0.869/1.000 | 0.902/1.000 | 0.916/1.000 | 0.919/1.000 |
| `SO4_ch4` | cfg 3 | `(8.5, 22.0, 2.0)` | `edge_cfg3` | 0.924/1.000 | 0.947/1.000 | 0.968/1.000 | 0.980/1.000 |

## 6. Complete Finite-Difference Gradchecks (Continuous `2/2` PASS; Lie EP `24/24` PASS)

- **Parts A & B Continuous ODE Tension Potentials (Fresh Seed `41611`):** `J_SNR` cos=`1.000000000`, rel=`1.20e-10`, PASS=`True`; `J_Bare` cos=`1.000000000`, rel=`6.37e-11`, PASS=`True`.

| Arm | Checkpoint | Regime | `U_tan` cos / rel (`‖ep‖`, `‖fd‖`) | `R_tan` cos / rel (`‖ep‖`, `‖fd‖`) | Stat-Zero? | Pass |
|---|---|---|---|---|---|---|
| `Sp2_ch2` | `init_N32_Sp2_ch2_tied` | `ideal` | 1.000000 / 6.27e-06 (`1.2e-01`, `1.2e-01`) | 1.000000 / 5.88e-06 (`4.6e-02`, `4.6e-02`) | no | PASS |
| `Sp2_ch2` | `init_N32_Sp2_ch2_tied` | `finite_beta_prod` | 1.000000 / 9.92e-05 (`1.2e-01`, `1.2e-01`) | 1.000000 / 9.02e-05 (`4.6e-02`, `4.6e-02`) | no | PASS |
| `SO8_ch2` | `init_N32_SO8_ch2_tied` | `ideal` | 1.000000 / 3.76e-06 (`1.3e-01`, `1.3e-01`) | 1.000000 / 4.80e-06 (`3.9e-02`, `3.9e-02`) | no | PASS |
| `SO8_ch2` | `init_N32_SO8_ch2_tied` | `finite_beta_prod` | 1.000000 / 6.24e-05 (`1.3e-01`, `1.3e-01`) | 1.000000 / 8.10e-05 (`3.9e-02`, `3.9e-02`) | no | PASS |
| `SO4_ch4` | `init_N32_SO4_ch4_tied` | `ideal` | 1.000000 / 2.22e-05 (`1.1e-01`, `1.1e-01`) | 1.000000 / 1.07e-05 (`9.3e-02`, `9.3e-02`) | no | PASS |
| `SO4_ch4` | `init_N32_SO4_ch4_tied` | `finite_beta_prod` | 1.000000 / 3.57e-04 (`1.1e-01`, `1.1e-01`) | 1.000000 / 1.73e-04 (`9.3e-02`, `9.3e-02`) | no | PASS |
| `Sp2_ch2` | `mid_sw50_E_minus_Sp2_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.63e-04 (`7.8e-03`, `7.8e-03`) | 1.000000 / 1.62e-04 (`3.7e-03`, `3.7e-03`) | no | PASS |
| `Sp2_ch2` | `adapted_sw550_E_minus_Sp2_ch2_s41611` | `finite_beta_prod` | 1.000000 / 3.82e-06 (`3.6e-03`, `3.6e-03`) | 0.000000 / 1.00e+00 (`2.6e-15`, `1.8e-10`) | R_tan(stat0) | PASS |
| `Sp2_ch2` | `adapted_sw550_E_minus_Sp2_ch2_s41611` | `ideal` | 1.000000 / 2.65e-07 (`3.6e-03`, `3.6e-03`) | 0.000000 / 1.00e+00 (`4.1e-15`, `1.8e-10`) | R_tan(stat0) | PASS |
| `SO8_ch2` | `mid_sw50_E_minus_SO8_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.49e-04 (`4.2e-02`, `4.2e-02`) | 1.000000 / 1.10e-04 (`1.2e-02`, `1.2e-02`) | no | PASS |
| `SO8_ch2` | `adapted_sw550_E_minus_SO8_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.76e-04 (`9.9e-03`, `9.9e-03`) | 1.000000 / 1.13e-04 (`5.8e-03`, `5.8e-03`) | no | PASS |
| `SO8_ch2` | `adapted_sw550_E_minus_SO8_ch2_s41611` | `ideal` | 1.000000 / 1.01e-05 (`9.9e-03`, `9.9e-03`) | 1.000000 / 6.31e-06 (`5.8e-03`, `5.8e-03`) | no | PASS |
| `SO4_ch4` | `mid_sw50_E_minus_SO4_ch4_s41611` | `finite_beta_prod` | 1.000000 / 6.19e-04 (`1.6e-02`, `1.6e-02`) | 1.000000 / 3.90e-04 (`8.3e-03`, `8.3e-03`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_minus_SO4_ch4_s41611` | `finite_beta_prod` | 1.000000 / 2.51e-04 (`2.6e-02`, `2.6e-02`) | 1.000000 / 3.39e-04 (`7.9e-03`, `7.9e-03`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_minus_SO4_ch4_s41611` | `ideal` | 1.000000 / 1.53e-05 (`2.6e-02`, `2.6e-02`) | 1.000000 / 2.16e-05 (`7.9e-03`, `7.9e-03`) | no | PASS |
| `Sp2_ch2` | `mid_sw50_E_plus_Sp2_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.93e-04 (`4.1e-02`, `4.1e-02`) | 1.000000 / 9.19e-05 (`2.6e-02`, `2.6e-02`) | no | PASS |
| `Sp2_ch2` | `adapted_sw550_E_plus_Sp2_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.71e-04 (`5.2e-02`, `5.2e-02`) | 1.000000 / 8.72e-05 (`2.4e-02`, `2.4e-02`) | no | PASS |
| `Sp2_ch2` | `adapted_sw550_E_plus_Sp2_ch2_s41611` | `ideal` | 1.000000 / 9.71e-06 (`5.2e-02`, `5.2e-02`) | 1.000000 / 5.59e-06 (`2.4e-02`, `2.4e-02`) | no | PASS |
| `SO8_ch2` | `mid_sw50_E_plus_SO8_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.67e-04 (`3.2e-02`, `3.2e-02`) | 1.000000 / 1.42e-04 (`5.3e-03`, `5.3e-03`) | no | PASS |
| `SO8_ch2` | `adapted_sw550_E_plus_SO8_ch2_s41611` | `finite_beta_prod` | 1.000000 / 1.54e-04 (`4.7e-03`, `4.7e-03`) | 1.000000 / 3.95e-04 (`4.8e-04`, `4.7e-04`) | no | PASS |
| `SO8_ch2` | `adapted_sw550_E_plus_SO8_ch2_s41611` | `ideal` | 1.000000 / 1.87e-06 (`4.7e-03`, `4.7e-03`) | 1.000000 / 3.87e-06 (`4.7e-04`, `4.7e-04`) | no | PASS |
| `SO4_ch4` | `mid_sw50_E_plus_SO4_ch4_s41611` | `finite_beta_prod` | 1.000000 / 1.24e-04 (`1.5e-02`, `1.5e-02`) | 1.000000 / 1.08e-04 (`6.1e-03`, `6.1e-03`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_plus_SO4_ch4_s41611` | `finite_beta_prod` | 1.000000 / 5.62e-04 (`1.9e-03`, `1.9e-03`) | 1.000000 / 3.97e-04 (`8.0e-04`, `8.0e-04`) | no | PASS |
| `SO4_ch4` | `adapted_sw550_E_plus_SO4_ch4_s41611` | `ideal` | 1.000000 / 3.37e-07 (`1.9e-03`, `1.9e-03`) | 1.000000 / 2.59e-07 (`8.0e-04`, `8.0e-04`) | no | PASS |

## 7. Complete Per-Seed Primary Contrasts (`n = 20` Fresh Seeds `41611–41630`)

| Seed | `CC1` (`SNR−Blind`) | `CC2` (`SNR−Bare`) | `CC3` (`Gate−BestFixed`) | `CC4` (`min SO8 Bypass`) | `[SO8−SO4]_{E_-}` | `[SO8−Sp2]_{E_+}` |
|---:|---:|---:|---:|---:|---:|---:|
| 41611 | +0.7740 | +0.9280 | +0.0400 | +0.2700 | +0.2700 | +1.0950 |
| 41612 | +0.7540 | +0.8200 | +0.0525 | +0.2000 | +0.2000 | +0.8600 |
| 41613 | +0.8140 | +0.9080 | +0.0455 | +0.4000 | +0.4000 | +1.2800 |
| 41614 | +0.6380 | +0.9800 | +0.0390 | +0.3500 | +0.3500 | +1.0450 |
| 41615 | +0.7060 | +0.6520 | +0.0345 | +1.1450 | +1.4250 | +1.1450 |
| 41616 | +0.5660 | +0.6760 | +0.0385 | +0.7550 | +0.8850 | +0.7550 |
| 41617 | +0.7260 | +0.4120 | +0.0390 | +0.3600 | +0.3600 | +0.8050 |
| 41618 | +0.7260 | +0.8960 | +0.0350 | +0.9750 | +1.3100 | +0.9750 |
| 41619 | +0.7780 | +0.8560 | +0.0180 | -0.0050 | -0.0050 | +1.5900 |
| 41620 | +0.6820 | +0.8000 | +0.0495 | +0.7850 | +0.7850 | +1.0000 |
| 41621 | +0.6380 | +0.9560 | +0.0470 | +0.9400 | +0.9400 | +1.2150 |
| 41622 | +0.7340 | +0.6960 | +0.0565 | +0.2500 | +0.2500 | +0.9200 |
| 41623 | +0.8820 | +0.6640 | +0.0435 | +0.6000 | +0.6000 | +1.2400 |
| 41624 | +0.8900 | +0.7520 | +0.0460 | +0.7900 | +0.7900 | +1.6250 |
| 41625 | +0.6460 | +0.7720 | +0.0415 | +0.6950 | +0.6950 | +0.9500 |
| 41626 | +0.6380 | +0.8120 | +0.0400 | +0.5000 | +0.5000 | +1.1500 |
| 41627 | +0.7820 | +0.9760 | +0.0375 | +0.2750 | +0.2750 | +0.8150 |
| 41628 | +0.5140 | +0.6600 | +0.0790 | +0.7700 | +0.7700 | +0.7800 |
| 41629 | +0.8220 | +0.6440 | +0.0340 | +0.8450 | +0.8450 | +1.1800 |
| 41630 | +0.7580 | +0.8880 | +0.0355 | +1.0250 | +1.1100 | +1.0250 |

## 8. Observatory Replay Validation & Cryptographic Provenance

- **Observatory Replay (`artifacts/d416_continuous_curiosity_replay.jsonl`):** `80` frames (fresh seed `41611`, episode `0`, High-Stakes `q̂=0.7167` -> `gate_probes=True`, `id_correct=True`; Low-Stakes `q̂=0.7165` -> `gate_probes=False`). Validated read-only with `d414` `observatory_adapter.normalize_frame_record`: **`80/80` frames PASS**, modes `['ambiguous', 'ode_probe_flow', 'high_stakes_probe', 'low_stakes_gate_skip']`, SHA-256 `a226b48213203ce4...`.
- **Seed Disjointness & Hygiene Audit (`artifacts/seed_disjointness.json`):** `clean = True` (scanned `4396` external JSON + `743` external PY files: `0` overlaps, `0` bare asserts, `0` forbidden ML imports).
- `PREREG_LOCK.json` timestamp: `2026-11-28T21:31:50Z`
- Fresh cohort UTC: `2026-11-28T21:31:51Z` -> `2026-11-28T21:54:00Z` (runtime `1328.84s`)
- Verified integrity: `NaN/Inf = 0/20074`, Parts A/B ODE polish violations = `0/38400000` (`max_drop = 3.91e-14`), Part C `E_plan` polish violations = `0/1872000`, cap hits = `0`, `max_eval_res = 9.998e-08`, `max_orth_err = 3.775e-15`, `max_det_err = 8.882e-15`, `max_u_norm_err = 3.331e-16`.
- Libraries: Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`; `sys.flags.optimize`: lock=`0`, fresh=`0`.

| Artifact | Status | SHA-256 Digest |
|---|---|---|
| `d416_tasks.py` | Locked (pre-fresh, bit-exact) | `8c5951210ada880472a7c0cb3fd15e1d38f227320030e636b450b6284476cb3b` |
| `d416_continuous_engine.py` | Locked (pre-fresh, bit-exact) | `6626eb6bd85d819452093ae67dcd90749be2ddeb360868fa93ca66527b84c123` |
| `d416_lie_engine.py` | Locked (pre-fresh, bit-exact) | `5ef7ff16ea126ec7b13340a0dbf5f53e84ae18fc72699190137f628ad52effce` |
| `check_seed_disjointness.py` | Locked (pre-fresh, bit-exact) | `165e3d3cdb721e3bea6ca18a545470dbdb08e4060430641fb5769c696011739b` |
| `dev_sweep_d416.py` | Locked (pre-fresh, bit-exact) | `b96832c1487bc1c9aad2d1c31d56f2bbb44c4c34a4106f6aca1cb2f615989ded` |
| `run_d416.py` | Locked (pre-fresh, bit-exact) | `9d91449e892e91e11bcec234330c7bd322af8a4adb259f461f21b0ded0ac3833` |
| `generate_report.py` | Locked (pre-fresh, bit-exact) | `d38ccba9ecd61801723fbe6d5ec63a06319ae508d745a443fff5ae947ef7ee09` |
| `dev_sweep_d416.json` | Locked (pre-fresh, bit-exact) | `02634879ef3830c7c32fb0d9afe333517a1736f55a2be1ee958d6467e7f4c1b7` |
| `PREREG_LOCK.json` | Lock manifest | `8f0f82fa9fc485cf0d32433fba2f5434b30e090425c58264daa6f9a98c3d6d6a` |
| `results_d416.json` | Confirmatory output | `1cc9bfc4ba5dcab8e7d379eb357e1dbd617ac6e4a724a6a44a33f92aaf5e1cbf` |
| `artifacts/d416_continuous_curiosity_replay.jsonl` | Observatory replay JSONL | `a226b48213203ce48704f73f18aff2b7085c896662eabab8ca315e29ff4cf7f6` |
| `artifacts/seed_disjointness.json` | Seed disjointness & hygiene audit | `94f5199d333541919a544454b811e05b5e68777d79c5aa0d183e6fc4a186cc92` |
