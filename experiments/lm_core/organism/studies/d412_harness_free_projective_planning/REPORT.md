# Stage 1A (`d412_harness_free_projective_planning`): Harness-Free Shared-Frame Multi-Hop Composition & Continuous Bidirectional Energy-Resonance Projective Planning

> **Provenance & Scope:** Classical quartic-well Lie-group transport systems (`D_T2 = 16`: `Sp2_ch2` on `2 × ℍ^2` with `ℍ^2 ≅ ℝ^8` per channel, `SO4_ch4` on `4 × ℝ^4`) adapted **strictly on length-2 (`L = 2`) 1-hop pairs** across `550` full-batch local symmetric `±β` finite-`β` Boltzmann-contrast EP sweeps — with **zero** adaptation exposure to length `≥ 3` words or planning queries. `dev_sweep_d412.py` selected `(lr_u, lr_r)` along a 5-point ray at fixed `τ = 2.0` and `550` sweeps (chosen during dev-101 prototyping) on `dev seeds 101–102` strictly by 1-hop unseen-pair accuracy with zero multi-hop or planning evaluation; separately, unlocked exploratory prototypes (`proto_dev_d412.py`, `proto_anneal_d412.py`) and `d412_engine.py`'s `__main__` benchmark evaluated multi-hop and planning on `dev seed 101` to select the fixed planner annealing schedule (SHA-256 hashes archived in §9). Executed on strictly `1` single-threaded CPU process for Python/NumPy/Numba (`sys.flags.optimize = 0`; note SciPy HiGHS MILP split generation manages its own internal threading outside `OMP_*`); locally self-attested `PREREG_LOCK.json` locks all `5` execution + dev files bit-for-bit across `150` fresh episodes and `105` resonance-planning episodes in `2796.9s`. **Pre-registered gradcheck criterion: `33/37` pass (`adapted_sw550` `finite_beta_prod`: `5/9`); the `'core'` grouping (`28/28`) was defined after the fact.** All empirical numbers, CIs, exact `2^15` tie-perm p-values, Holm/BH/BY adjustments, LOO checks, and SHA-256 digests are computed programmatically from `results_d412.json` and locked artifacts (see Protocol-Deviations Register below).

## Executive Summary (`HF1–HF4`, `n = 15` Fresh Seeds `521–535`, Holm `m = 4`)

**Pre-registered Holm-Bonferroni (`α = 0.05`, two-sided, valid under arbitrary dependence): `4/4` primary contrasts reject.** (Inferential note: every primary contrast sits at the exact `n = 15` permutation floor `2/2^15 = 6.10e-5`, Holm floor `2.44e-4`; when all `15/15` seeds share the same sign, LOO, sign test, and Pratt agree by construction — the primary statistical content is `15/15` unanimous sign plus effect sizes.)
- **`HF1` (`+0.9033 ± 0.0391`, `t95 [0.8816, 0.9250]`, `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`, Reject=`YES`):** Manipulation check confirming that tying the readout frame to the input manifold (`V ≡ U`, ZERO `W`, ZERO `M(e)^T`, ZERO symbolic `e`, `vec_normalize` omitted) lifts raw unnormalized `L ∈ {3,4,6,8}` accuracy from `0.062` to `1.000` on `E_-/Sp2_ch2`, from `0.040` to `0.907` on `2T/SO4_ch4`, and from `0.070` to `0.974` on `S_4/SO4_ch4` (while untied controls learned the 1-hop tasks at `1.000` / `0.996` / `0.996` and recover to `0.902` / `0.960` / `0.923` under the `M(e)^T` harness; exploratory §10A shows shared-frame raw chaining is at overall parity with untied chaining plus the `M(e)^T` harness — `Δ = +0.098` on `E_-`, `-0.053` on `2T`, `+0.052` on `S_4`).
- **`HF2` (`+1.0836 ± 0.1546`, `t95 [0.9980, 1.1692]`, `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`, Reject=`YES`):** Disordinal crossover (E_-: +0.407; E_+: -0.676, both q_BY<0.05). On `E_-`, Shared-Frame `Sp2_ch2` reaches `1.000` (`L=8` unseen-hop-only = `1.000`) vs. `SO4_ch4` `0.593`; on `E_+`, `SO4_ch4` reaches `0.941` vs. `Sp2_ch2` `0.265`.
- **`HF3` (`+0.7201 ± 0.1875`, `t95 [0.6163, 0.8239]`, `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`, Reject=`YES`):** Disordinal crossover (E_-: +0.350; E_+: -0.370, both q_BY<0.05) (`Pearson r(HF2, HF3) = 0.7268` across the same adapted bodies). Using **one trajectory, no selection (`R = 1`, ZERO word enumeration)** of the annealed mean-field flow on `K = 4` generators (`4^d ∈ {16, 64, 256}` words), `Sp2_ch2/E_-` reaches `0.831` (vs. `goalOFF = 0.086`, `bwdOFF = 0.347`), and `SO4_ch4/E_+` reaches `0.697` (vs. `goalOFF = 0.058`, `bwdOFF = 0.249`). With `R = 4` trajectories selected by minimum `E_plan(T_lo, γ_max)`, `Sp2_ch2/E_-` reaches `0.980` vs. best of `4` uniformly random words chosen by endpoint alignment `0.282` (Jensen best-of-4 oracle upper bound `0.282`, `Δ = +0.698`); `SO4_ch4/E_+` reaches `0.903` vs. `0.244` (`Δ = +0.658`).
- **`HF4` (`+0.6920 ± 0.0378`, `t95 [0.6711, 0.7130]`, `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`, Reject=`YES`):** Groups (`2T`, `S_4`) vs. one fixed non-group loop instance (`quasigroup_24`, confounded by 1-hop failure) on `SO4_ch4` Shared-Frame: `2T`/`S_4` reach `0.907` / `0.974` raw multi-hop and `0.704` / `0.722` `R=1` planning, vs. `quasigroup_24` held-in 1-hop fit `0.960`, unseen 1-hop `0.094` (uniform `0.042`; Latin `0.351`), raw multi-hop `0.066`, and `R=1` planning `0.203` (chance `0.157`, `bwdOFF = 0.174`, backward-wave gain small but positive (`+0.029`, `13/2/0`, `q_BY = 0.00269196`)).

### Protocol-Deviations Register (`D1–D3`)

- **`D1` (Post-hoc patch to `generate_report.py` gradcheck guard):** The pre-fresh locked `generate_report.py` (`b79824ac96b224a228081270962b0b5f06570faf9c5630073257f12a881450cb`, archived verbatim at `reviews/generate_report_locked_b79824ac.py`) enforced `all(g['all_passed'])` across all `37` gradchecks and halted on `results_d412.json` because `4` converged `adapted_sw550` `finite_beta_prod` `U_tan` blocks missed the pre-registered threshold (`33/37` passed; clean unmodified temp-dir halt reproduction archived at `reviews/locked_generator_halt.log`). `generate_report.py` was patched post-hoc to report the exact `33/37` pass count and incorporate Round-1 & Round-2 adversarial audit repairs (`reviews/generate_report_locked_to_r1.diff` and `reviews/generate_report_locked_to_r2.diff`). None of the `5` execution or dev artifacts (`d412_tasks.py`, `d412_engine.py`, `dev_sweep_d412.py`, `run_d412.py`, `dev_sweep_d412.json`) or `results_d412.json` was modified.
- **`D2` (Lock prose vs. binding sweep parameter):** `PREREG_LOCK.json` secondary prose mentions `sw100`, whereas the binding locked parameter `gradcheck_thresholds.nonstationary_checkpoint_sweep` and `run_d412.py` implement `sw = 50`.
- **`D3` (`R4_rand_energy` description in lock vs. code):** `PREREG_LOCK.json` describes `R4_rand_energy` as `'4 uniform random words scored by exact physical energy'`, whereas `d412_engine.py` scores endpoint alignment `Σ_c ⟨M(w)U(x), U(y)⟩_c` of linearly propagated states (no radial well, entropy, or WTA terms; not `E_plan`).

### Required Physical, Mechanistic, & Remaining-Scaffold Qualifications

1. **What was eliminated vs. what remains as physical/evaluation scaffold:** **Eliminated compared to `d409`:** (a) untied readout matrix `W` (replaced by self-tied `V ≡ U`), (b) symbolic identity supply `e` and external gauge-return matrix `M(e)^T` between hops (note: `HF1` compares `tied` vs. `untied` raw chaining as a manipulation check; on `oct24` the arms use different dev-selected configs `cfg 1` vs. `cfg 3`, and `untied` adds `+33–41%` parameters for `V`), (c) `vec_normalize` is omitted between hops — **this is a structural no-op by symmetry (up to relaxation tolerance)**: all channels start at unit norm and share one identical radial map `r_b(||u_c||)` under orthogonal `M_c`, so renormalizing rescales all readout scores by a common positive scalar and `raw_unnorm − raw_norm = +0.0000` (`0/0/15`, `p = 1`) holds by construction; analytically, the radial contraction (`r_∞ ≈ 0.932`, contraction `≈ 0.09`/hop) keeps chained states inside the unique-equilibrium regime (`||u_c|| > u* ≈ 0.379`), and (d) external `for`-loop enumeration + `argmin` over candidate generator words (replaced at `R = 1` by one trajectory of an annealed mean-field flow ending in a local minimum of `E_plan(T_lo, γ_max)`). **Remaining outer protocol structure (explicitly disclosed):** (i) planning queries specify horizon length `d ∈ {2, 3, 4}` (depth-agnostic continuous planning without revealing `e` remains future work), (ii) the generator subset `G_gen` (`K=4` on `E_±`, `K=2` on `2T/S_4/quasigroup_24`) is supplied as the action alphabet, (iii) final readout decodes discrete action `argmax_m α_{t,m}` (minimum `R1_on` mean latch sharpness across all `105` planning episodes = `1.0000`), (iv) secondary `R = 4` annealing selects the lowest-`E_plan(T_lo, γ_max)` trajectory across `4` random initializations (primary `HF3` uses `R = 1`: one trajectory, no selection), (v) `E_plan` (unit-norm well `κ = 1.5`, entropy + WTA terms, annealing schedule) is a separate hand-designed energy system inheriting only the adapted `(U, R)` (not the transport unit's own relaxation), and (vi) `R1_bwdOFF` is a different, non-gradient dynamical system (`x_t` for `t < d` omits `x_{t+1}`), not `E_plan` with one term removed; its polish is not energy-monotone and is excluded from the `28,080,000` gradient-flow polish count (actual `R1_bwdOFF` violation count reported in §10B). Moreover, requiring backward state coupling to carry goal information to early hops is generic to any two-point boundary-value planner, not specific evidence of `'resonance'`.
2. **Exact coupled-well physics & shared-frame transport mechanism (analytic derivations):** The per-node potential `V(x) = 0.175||x||^2 + 0.25||x||^4` (`μ = -0.35, g = -1.0`) is convex, whereas the coupled free-phase energy `E_int(a, b)` is non-convex (analytically, its Hessian at the origin has eigenvalues `0.35 ± K_2 = +1.35, -0.65`). For any `u_c ≠ 0`, every stationary point satisfies `a_c ∥ u_c` and `b_c ∥ M_c a_c`, yielding a unique aligned equilibrium whenever `||u_c|| > u* ≈ 0.379` (analytic radial derivation); at `u_c = 0`, the origin is a saddle surrounded by a ring of nonzero equilibria, and `u = 0` is an exact fixed point (occupied by `mid_zero`). With `V ≡ U`, correct 1-hop outputs land in the input frame and can be fed straight back into the next hop; `M(e) ≈ I` on `span{U}` follows from fitting the `(g, e)` pairs rather than acting as an independent locking mechanism. Measured mean `||M(e) − I||`: `0.000` (`Sp2/E_-`), `0.022` (`Sp2/E_+`), `0.058`–`0.196` (`SO4` tied cells); untied: `1.376`–`1.414 ≈ √2` (analytically expected for an unconstrained Haar rotation).
3. **Negative control interpretation (`HF4` / `quasigroup_24`):** `quasigroup_24` is a single fixed random normalized Latin loop (`seed=20261127`, `4.85%` non-identity associativity; `n = 15` generalizes over splits/inits, not loop instances; splits omit the reverse-witness constraint). Held-in 1-hop fit is `0.960`; unseen 1-hop accuracy is `0.094` (uniform `0.042`; naked-singles Latin `0.351`). `R=1` planning is `0.203` against chance `0.157`, with backward-wave gain small but positive (`+0.029`, `13/2/0`, `q_BY = 0.00269196`). Thus `HF4` compares groups against one fixed non-group loop instance, confounded by 1-hop representation failure rather than isolating associativity (see §10C for all-held-in-hop composition accuracy on `quasigroup_24`).
4. **Provenance, dev-prototyping disclosure, & convergence:** `dev_sweep_d412.py` selected `(lr_u, lr_r)` along a 5-point ray at fixed `τ = 2.0` and `550` sweeps on `dev seeds 101–102` strictly by 1-hop accuracy (`τ = 2.0` and `550` sweeps were fixed from dev-101 prototyping). Separately, unlocked prototypes (`proto_dev_d412.py`, `proto_anneal_d412.py`, with `proto_anneal_d412.py` tuning the planner annealing schedule on `E_-/Sp2_ch2` seed `101` before evaluating across all 5 tasks) and `d412_engine.py`'s `__main__` benchmark evaluated multi-hop and planning on `dev seed 101` (hashes in §9). `PREREG_LOCK.json` is locally self-attested in an untracked working directory (commit hash to be recorded at promotion). The authors attest that no other confirmatory run of fresh seeds `521–535` was executed, whether complete, partial, or aborted; after confirmatory results were archived, seed `521` was deterministically re-executed for `run_d412.py --verify-seed 521` (`python3` vs. `python3 -O`, `max_abs_diff = 0.0`, log at `reviews/verify_seed_521.log`) and for the read-only §10E `N3` tolerance-isolation diagnostic (`reviews/n3_tol_vs_beta_isolation.json`). Across all `150` fresh episodes (ALL diagnostics included), cap hits = `0/0`, `max_eval_res = 4.999988e-07` (`< 5e-07`), manifold errors `orth <= 2.66e-15`, `det <= 3.89e-15`, `u <= 3.33e-16`, `v <= 3.33e-16`, and deterministic polish energy-monotonicity violations on the gradient-flow modes (`R1_on, R1_goalOFF, R4_on, R4_goalOFF`) = `0 / 28,080,000` (expected in continuous time at fixed `(T_lo, γ_max)` once `α` is latched; `R1_bwdOFF` excluded).

## 1. Pre-Registered Primary Holm-Bonferroni Family (`HF1–HF4`, `n = 15` Fresh Seeds `521–535`)

| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |
|---|---|---:|---|---|---|---|---:|---:|---|
| **HF1** | Gauge-harness removal (raw unnorm `L ∈ {3,4,6,8}`, ZERO `M(e)^T`): mean `tied − untied` across `Sp2/E_-, SO4/2T, SO4/S_4` | +0.9033 +/- 0.0391 | [0.8816, 0.9250] | [0.8825, 0.9207] | +0.9132 [0.8927, 0.9230] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **HF2** | Harness-free multi-hop FS crossover (`L ∈ {3,4,6,8}`, ZERO `M(e)^T`, Shared-Frame): `(Sp2 − SO4)_{E_-} − (Sp2 − SO4)_{E_+}` | +1.0836 +/- 0.1546 | [0.9980, 1.1692] | [1.0059, 1.1561] | +1.1005 [1.0505, 1.1803] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **HF3** | Single-trajectory (`R=1`) bidirectional resonance planning FS crossover (`d ∈ {2,3,4}`, `K=4`, ZERO word enum): `(Sp2 − SO4)_{E_-} − (Sp2 − SO4)_{E_+}` | +0.7201 +/- 0.1875 | [0.6163, 0.8239] | [0.6306, 0.8152] | +0.7164 [0.5910, 0.8676] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **HF4** | Negative control on `SO4_ch4` Shared-Frame (`2T, S_4` minus single non-group loop `quasigroup_24`, confounded by 1-hop failure): `0.5 Δraw_mh + 0.5 ΔR1_plan` | +0.6920 +/- 0.0378 | [0.6711, 0.7130] | [0.6728, 0.7095] | +0.7020 [0.6702, 0.7138] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

### 1B. Sensitivity, Leave-One-Seed-Out (LOO), & Interaction Structure (`HF1–HF4`)

| ID | Exact Tie-Perm `p` | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) | Structure |
|---|---:|---:|---:|---:|---:|---|---|
| **HF1** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 1.04595e-20 | 0.00012207 (`any of all 15 seeds`) | 3/3 FS-realizable arms positive (`q_BY<0.05`; `E_-`: +0.938, `2T`: +0.867, `S_4`: +0.905) |
| **HF2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 1.64792e-13 | 0.00012207 (`any of all 15 seeds`) | Disordinal crossover (E_-: +0.407; E_+: -0.676, both q_BY<0.05) |
| **HF3** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 5.67462e-10 | 0.00012207 (`any of all 15 seeds`) | Disordinal crossover (E_-: +0.350; E_+: -0.370, both q_BY<0.05); `r(HF2,HF3)=0.727` |
| **HF4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 2.70313e-19 | 0.00012207 (`any of all 15 seeds`) | Negative control (`Δraw_mh=+0.874`, `ΔR1=+0.510`) |

## 2. Mechanism 1: Harness-Free Raw Unnormalized Multi-Hop Chaining (`L ∈ {3, 4, 6, 8}`, ZERO `M(e)^T`, `vec_normalize` Omitted)

| Task | Arm (`tied`/`untied`) | 1-Hop Fit | `L=2` Unseen | `L=3` | `L=4` | `L=6` | `L=8` (`unseen-hop`) | Mean `L ∈ {3,4,6,8}` `[boot95]` | Raw Norm | `M(e)^T` Diag | `||M(e)-I||` | Mid-Scramble (`4..8`) |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `E_minus` | `Sp2_ch2_tied` | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (1.000) | 1.000 [1.000, 1.000] | 1.000 | 1.000 | 0.000 | 0.034 |
| `E_minus` | `SO4_ch4_tied` | 1.000 | 0.821 | 0.734 | 0.616 | 0.533 | 0.487 (0.486) | 0.593 [0.569, 0.617] | 0.593 | 0.592 | 0.058 | 0.032 |
| `E_minus` | `Sp2_ch2_untied` | 1.000 | 1.000 | 0.014 | 0.131 | 0.057 | 0.043 (0.043) | 0.062 [0.049, 0.075] | 0.062 | 0.902 | 1.376 | 0.032 |
| `E_plus` | `Sp2_ch2_tied` | 0.895 | 0.658 | 0.454 | 0.314 | 0.170 | 0.122 (0.121) | 0.265 [0.230, 0.300] | 0.265 | 0.264 | 0.022 | 0.032 |
| `E_plus` | `SO4_ch4_tied` | 1.000 | 0.997 | 0.983 | 0.954 | 0.921 | 0.907 (0.907) | 0.941 [0.882, 1.000] | 0.941 | 0.941 | 0.131 | 0.032 |
| `2T` | `SO4_ch4_tied` | 1.000 | 0.985 | 0.979 | 0.950 | 0.883 | 0.816 (0.815) | 0.907 [0.857, 0.945] | 0.907 | 0.883 | 0.145 | 0.042 |
| `2T` | `SO4_ch4_untied` | 1.000 | 0.996 | 0.026 | 0.045 | 0.044 | 0.045 (0.045) | 0.040 [0.030, 0.052] | 0.040 | 0.960 | 1.409 | 0.042 |
| `S_4` | `SO4_ch4_tied` | 1.000 | 0.998 | 0.996 | 0.991 | 0.968 | 0.942 (0.941) | 0.974 [0.951, 0.990] | 0.974 | 0.941 | 0.196 | 0.041 |
| `S_4` | `SO4_ch4_untied` | 1.000 | 0.996 | 0.044 | 0.117 | 0.065 | 0.053 (0.054) | 0.070 [0.060, 0.080] | 0.070 | 0.923 | 1.414 | 0.042 |
| `quasigroup_24` | `SO4_ch4_tied` | 0.960 | 0.094 | 0.117 | 0.059 | 0.048 | 0.041 (0.041) | 0.066 [0.064, 0.069] | 0.066 | 0.067 | 0.090 | 0.041 |

## 3. Mechanism 2: Continuous Bidirectional Energy-Resonance Projective Planning (ZERO Word Enumeration)

*Control note:* `Best-of-4 Rand-Align` (`R4_rand_energy` in locked JSON) draws `4` uniformly random length-`d` words (with replacement) and picks the one maximizing endpoint alignment `Σ_c ⟨M(w)U(x), U(y)⟩_c` (not `E_plan`; matched only in final candidate count). `Best-of-4 Upper Bound` is the Jensen oracle upper bound `mean_d [1 − (1 − c̄_d)^4]`: `Best-of-4 Rand-Align` sits at this bound within `~1 SE` on the 3 faithful high-accuracy cells (`E_-/Sp2`, `2T`, `S_4`) and falls below it on the other 4 cells where representation errors degrade alignment selection. `Polish Viol` counts violations across the 4 gradient-flow modes (`R1_on, R1_goalOFF, R4_on, R4_goalOFF`; non-gradient `R1_bwdOFF` is reported in §10B).

| Task (`K` gens, `Q` queries) | Arm | Chance (Best-of-4 Upper Bound) | `R=1` `d=2` | `R=1` `d=3` | `R=1` `d=4` | **`R=1` Macro `[boot95]`** | `R=1` `bwdOFF` | `R=1` `goalOFF` | `R=4` Macro `[boot95]` | Best-of-4 Rand-Align | Polish Viol |
|---|---|---:|---:|---:|---:|---|---:|---:|---|---:|---:|
| `E_minus` (`K=4`, `Q=864`) | `Sp2_ch2_tied` | 0.080 (0.282) | 0.982 | 0.846 | 0.664 | **0.831** [0.793, 0.855] | 0.347 | 0.086 | 0.980 [0.970, 0.987] | 0.282 | 0 |
| `E_minus` (`K=4`, `Q=864`) | `SO4_ch4_tied` | 0.080 (0.282) | 0.732 | 0.414 | 0.294 | **0.480** [0.452, 0.511] | 0.314 | 0.077 | 0.663 [0.638, 0.691] | 0.265 | 0 |
| `E_plus` (`K=4`, `Q=864`) | `Sp2_ch2_tied` | 0.071 (0.252) | 0.544 | 0.280 | 0.159 | **0.328** [0.280, 0.372] | 0.212 | 0.063 | 0.448 [0.386, 0.507] | 0.202 | 0 |
| `E_plus` (`K=4`, `Q=864`) | `SO4_ch4_tied` | 0.071 (0.252) | 0.914 | 0.668 | 0.510 | **0.697** [0.636, 0.754] | 0.249 | 0.058 | 0.903 [0.846, 0.951] | 0.244 | 0 |
| `2T` (`K=2`, `Q=456`) | `SO4_ch4_tied` | 0.148 (0.449) | 0.990 | 0.776 | 0.345 | **0.704** [0.674, 0.730] | 0.290 | 0.149 | 0.905 [0.876, 0.926] | 0.452 | 0 |
| `S_4` (`K=2`, `Q=456`) | `SO4_ch4_tied` | 0.146 (0.442) | 0.992 | 0.795 | 0.378 | **0.722** [0.688, 0.756] | 0.292 | 0.145 | 0.913 [0.883, 0.940] | 0.446 | 0 |
| `quasigroup_24` (`K=2`, `Q=432`) | `SO4_ch4_tied` | 0.157 (0.474) | 0.378 | 0.148 | 0.082 | **0.203** [0.191, 0.215] | 0.174 | 0.161 | 0.221 [0.209, 0.234] | 0.199 | 0 |

## 4. Pre-Specified Secondary Contrasts (`m = 41`, `q_BH` and Arbitrary-Dependence `q_BY`)

| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q_BH` | BY-FDR `q_BY` |
|---|---:|---|---|---|---:|---:|---:|
| `HF1s_Eminus_Sp2_tied_minus_untied_rawMH` | +0.9384 +/- 0.0266 | [0.9237, 0.9531] | [0.9252, 0.9512] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF1s_2T_SO4_tied_minus_untied_rawMH` | +0.8669 +/- 0.1057 | [0.8083, 0.9254] | [0.8080, 0.9102] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF1s_S4_SO4_tied_minus_untied_rawMH` | +0.9046 +/- 0.0496 | [0.8771, 0.9321] | [0.8771, 0.9250] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF1s_Eminus_Sp2_untied_minus_tied_idErr` `[structural check]` | +1.3756 +/- 0.1221 | [1.3079, 1.4432] | [1.3183, 1.4365] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF1s_Eminus_Sp2_untied_gaugeRet_minus_rawMH` | +0.8406 +/- 0.1565 | [0.7539, 0.9272] | [0.7582, 0.9108] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF1s_Eminus_Sp2_tied_unnorm_minus_norm` `[structural check]` | +0.0000 +/- 0.0000 | [0.0000, 0.0000] | [0.0000, 0.0000] | 0/0/15 | 1 | 1 | 1 |
| `HF2s_Eminus_Sp2_minus_SO4_rawMH` | +0.4074 +/- 0.0496 | [0.3800, 0.4349] | [0.3830, 0.4312] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_Eplus_SO4_minus_Sp2_rawMH` | +0.6762 +/- 0.1486 | [0.5939, 0.7585] | [0.6007, 0.7449] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_Eplus_Sp2_1hop_minus_rawMH_collapse` | +0.3931 +/- 0.0980 | [0.3389, 0.4474] | [0.3427, 0.4381] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_L8_unseenHopOnly_FS_crossover` | +1.3002 +/- 0.2084 | [1.1848, 1.4156] | [1.1927, 1.3930] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eminus_Sp2_minus_SO4_R1plan` | +0.3503 +/- 0.0768 | [0.3077, 0.3928] | [0.3103, 0.3856] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eplus_SO4_minus_Sp2_R1plan` | +0.3698 +/- 0.1779 | [0.2713, 0.4683] | [0.2820, 0.4553] | 14/1/0 | 0.00012207 | 0.00012833 | 0.000552197 |
| `HF3s_Eminus_Sp2_R1_goalGain` | +0.7450 +/- 0.0664 | [0.7083, 0.7818] | [0.7077, 0.7703] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eplus_SO4_R1_goalGain` | +0.6390 +/- 0.1180 | [0.5736, 0.7043] | [0.5799, 0.6937] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_2T_SO4_R1_goalGain` | +0.5543 +/- 0.0574 | [0.5226, 0.5861] | [0.5251, 0.5809] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_S4_SO4_R1_goalGain` | +0.5772 +/- 0.0674 | [0.5399, 0.6146] | [0.5444, 0.6095] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eminus_Sp2_R1_bwdWaveGain` | +0.4838 +/- 0.0642 | [0.4482, 0.5194] | [0.4479, 0.5082] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eplus_SO4_R1_bwdWaveGain` | +0.4479 +/- 0.1168 | [0.3833, 0.5126] | [0.3914, 0.5035] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_2T_SO4_R1_bwdWaveGain` | +0.4133 +/- 0.0569 | [0.3818, 0.4448] | [0.3844, 0.4400] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_S4_SO4_R1_bwdWaveGain` | +0.4301 +/- 0.0665 | [0.3933, 0.4669] | [0.3983, 0.4635] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Q24_SO4_R1_bwdWaveGain` | +0.0289 +/- 0.0265 | [0.0142, 0.0436] | [0.0160, 0.0419] | 13/2/0 | 0.000610352 | 0.00062561 | 0.00269196 |
| `HF3s_R4_FS_Crossover` | +0.7718 +/- 0.1795 | [0.6724, 0.8712] | [0.6864, 0.8614] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eminus_Sp2_R4_minus_MatchedRandEnergy` `[best-of-4 rand-align]` | +0.6983 +/- 0.0271 | [0.6833, 0.7133] | [0.6845, 0.7109] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_Eplus_SO4_R4_minus_MatchedRandEnergy` `[best-of-4 rand-align]` | +0.6584 +/- 0.1129 | [0.5958, 0.7209] | [0.5994, 0.7086] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_2T_SO4_R4_minus_MatchedRandEnergy` `[best-of-4 rand-align]` | +0.4522 +/- 0.0483 | [0.4254, 0.4789] | [0.4274, 0.4749] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_S4_SO4_R4_minus_MatchedRandEnergy` `[best-of-4 rand-align]` | +0.4676 +/- 0.0635 | [0.4325, 0.5028] | [0.4347, 0.4957] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF4s_SO4_GroupsMinusQ24_rawMH` | +0.8741 +/- 0.0469 | [0.8482, 0.9001] | [0.8495, 0.8954] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF4s_SO4_GroupsMinusQ24_R1plan` | +0.5099 +/- 0.0466 | [0.4841, 0.5357] | [0.4873, 0.5323] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF4s_SO4_GroupsMinusQ24_R4plan` | +0.6879 +/- 0.0453 | [0.6628, 0.7130] | [0.6649, 0.7090] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF4s_SO4_GroupsMinusQ24_bwdWaveGain` | +0.3928 +/- 0.0489 | [0.3657, 0.4199] | [0.3687, 0.4159] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `C_ScrambleDrop468_Eminus_Sp2` | +0.9663 +/- 0.0051 | [0.9635, 0.9691] | [0.9638, 0.9688] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `C_ScrambleDrop468_Eplus_SO4` | +0.8958 +/- 0.1501 | [0.8127, 0.9789] | [0.8221, 0.9672] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `C_ScrambleDrop468_2T_SO4` | +0.8409 +/- 0.1082 | [0.7810, 0.9009] | [0.7822, 0.8875] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `C_ScrambleDrop468_S4_SO4` | +0.9266 +/- 0.0500 | [0.8989, 0.9543] | [0.8990, 0.9457] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_L3_rawMH_FS_crossover` | +0.7952 +/- 0.1450 | [0.7149, 0.8755] | [0.7271, 0.8697] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_L4_rawMH_FS_crossover` | +1.0239 +/- 0.1428 | [0.9448, 1.1029] | [0.9564, 1.0940] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_L6_rawMH_FS_crossover` | +1.2181 +/- 0.1907 | [1.1125, 1.3238] | [1.1205, 1.3045] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF2s_L8_rawMH_FS_crossover` | +1.2972 +/- 0.2069 | [1.1826, 1.4118] | [1.1904, 1.3895] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_d2_R1plan_FS_crossover` | +0.6192 +/- 0.1719 | [0.5240, 0.7144] | [0.5412, 0.7086] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_d3_R1plan_FS_crossover` | +0.8205 +/- 0.2385 | [0.6884, 0.9526] | [0.7036, 0.9384] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |
| `HF3s_d4_R1plan_FS_crossover` | +0.7205 +/- 0.1863 | [0.6173, 0.8237] | [0.6295, 0.8101] | 15/0/0 | 6.10352e-05 | 6.58537e-05 | 0.000283364 |

## 5. Homomorphism Structure, Emergent Identity Norm, & Latin Reference Baselines

*Note:* `†` marks mathematically impossible faithful embeddings (`E_+ ⊄ Sp(2)`, `E_- ⊄ SO(4)`). All 5 Cayley tables are verified to have identity at index `0` matching `identity_from_heldin = 0`. On `S_4 / SO4_ch4_tied`, only `6/15` seeds have a faithful lift (min-channel residual `< 0.25`; mean `0.278`), yet raw multi-hop is `0.974`. Two untested alternatives could explain this gap: the post-hoc `< 0.25` single-channel threshold is too strict for `S_4`, or the structure is distributed across channels (a joint all-channel residual would distinguish them).

| Group | Arm | Mean `||M(e)-I||` | Min `||M(e)-I||` | Raw Anti-Hom Res (Min Ch) | Opt-Gauge Anti-Hom (Min Ch) | Faithful-Lift Seeds | Quotient-Hom Seeds |
|---|---|---:|---:|---:|---:|---|---|
| `E_minus` | `Sp2_ch2_tied` | 0.0002 | 0.0000 | 0.0000 | 0.0000 | 15/15 | 2/15 |
| `E_minus` | `SO4_ch4_tied` | 0.0582 | 0.0233 | 0.7579 | 0.5897 | 0/15† | 3/15 |
| `E_minus` | `Sp2_ch2_untied` | 1.3758 | 1.2482 | 1.2500 | 0.0060 | 15/15 | 1/15 |
| `E_plus` | `Sp2_ch2_tied` | 0.0217 | 0.0120 | 0.4828 | 0.4302 | 0/15† | 7/15 |
| `E_plus` | `SO4_ch4_tied` | 0.1312 | 0.0081 | 0.1880 | 0.1585 | 12/15 | 1/15 |
| `2T` | `SO4_ch4_tied` | 0.1455 | 0.0368 | 0.1322 | 0.1280 | 10/15 | 6/15 |
| `2T` | `SO4_ch4_untied` | 1.4088 | 1.2294 | 1.2480 | 0.0759 | 14/15 | 13/15 |
| `S_4` | `SO4_ch4_tied` | 0.1961 | 0.0472 | 0.2874 | 0.2781 | 6/15 | 0/15 |
| `S_4` | `SO4_ch4_untied` | 1.4142 | 1.2513 | 1.2569 | 0.1814 | 13/15 | 0/15 |

### 5B. Naked-Singles Latin Reference Baselines (`n = 15` Fresh Splits)

| Task | Order `N` | Unique Masks | Forced-Cell Acc | Uniform-Cand Latin Acc | Uniform Chance `1/N` | Table SHA-256 (prefix) |
|---|---:|---|---:|---:|---:|---|
| `E_minus` | 32 | 15/15 | 0.0033 | 0.2342 | 0.0312 | `2acfa81e03c1acb8...` |
| `E_plus` | 32 | 15/15 | 0.0036 | 0.2360 | 0.0312 | `72a82504a3fcb79a...` |
| `2T` | 24 | 15/15 | 0.0225 | 0.3267 | 0.0417 | `42465c788b5389d3...` |
| `S_4` | 24 | 15/15 | 0.0367 | 0.3425 | 0.0417 | `bcd31f5e5a403ea2...` |
| `quasigroup_24` | 24 | 15/15 | 0.0448 | 0.3514 | 0.0417 | `480f5f99d4fda479...` |

## 6. Dev Calibration (`dev seeds 101–102`, 5-Point `(lr_u, lr_r)` Ray at Fixed `τ = 2.0`, `550` Sweeps), Grid Status, & Parameter Counts

| Suite | Arm Key | Selected Cfg | `(lr_u, lr_r, tau)` | Grid Status | Dev 1-Hop Unseen | Total Params (`op` + `V`) |
|---|---|---:|---|---|---:|---|
| `es32` | `Sp2_ch2_tied` | cfg 3 | `(5.5, 15.0, 2.0)` | YES (strict interior) | 0.875 | 1088 (`op=1088`, `V=0`, `D=16`) |
| `es32` | `SO4_ch4_tied` | cfg 3 | `(5.5, 15.0, 2.0)` | YES (strict interior) | 0.895 | 1152 (`op=1152`, `V=0`, `D=16`) |
| `es32` | `Sp2_ch2_untied` | cfg 3 | `(5.5, 15.0, 2.0)` | EDGE (higher-acc cfg rejected by gradcheck) | 0.837 | 1536 (`op=1088`, `V=448`, `D=16`) |
| `oct24` | `SO4_ch4_tied` | cfg 1 | `(2.2, 6.0, 2.0)` | TIE (4 cfgs tied at ceiling 1.000) | 1.000 | 864 (`op=864`, `V=0`, `D=16`) |
| `oct24` | `SO4_ch4_untied` | cfg 3 | `(5.5, 15.0, 2.0)` | TIE (2 cfgs tied at ceiling 1.000) | 1.000 | 1152 (`op=864`, `V=288`, `D=16`) |

### 6B. Full Per-Group Dev Grid (`dev seeds 101–102`, 1-Hop Unseen-Pair Accuracy; `*` = gradcheck fail)

| Suite | Arm Key | `cfg 0` | `cfg 1` | `cfg 2` | `cfg 3` | `cfg 4` |
|---|---|---|---|---|---|---|
| `es32` (`E_plus/E_minus`) | `Sp2_ch2_tied` | 0.628/1.000 | 0.725/1.000 | 0.725/1.000 | **0.750/1.000** | 0.569/0.781* |
| `es32` (`E_plus/E_minus`) | `SO4_ch4_tied` | 0.898/0.604 | 0.975/0.714 | 1.000/0.751 | **1.000/0.789** | 1.000/0.754 |
| `es32` (`E_plus/E_minus`) | `Sp2_ch2_untied` | 0.227/1.000 | 0.604/1.000 | 0.645/1.000 | **0.673/1.000** | 0.698/1.000* |
| `oct24` (`2T/S_4`) | `SO4_ch4_tied` | 0.942/0.979 | **1.000/1.000** | 1.000/1.000 | 1.000/1.000 | 1.000/1.000 |
| `oct24` (`2T/S_4`) | `SO4_ch4_untied` | 0.201/0.718 | 0.822/0.970 | 0.970/0.998 | **1.000/1.000** | 1.000/1.000 |

## 7. Complete EP Finite-Difference Gradchecks (`33/37` Pass Pre-Registered Criterion; `adapted_sw550` `finite_beta_prod`: `5/9`)

Pass criterion per parameter block: `(cos >= 0.9999 and rel_err <= 0.015)` OR stationary-point zero `(ep_norm <= 1e-06 and fd_norm <= 1e-06 and abs_err <= 1e-06)`. Breakdown by checkpoint class (post-hoc partition): init `10/10` (init checks in locked `run_d412.py` instantiated at `tau = 2.5` vs. deployed `2.0`), non-stationary `mid_sw50` `finite_beta_prod` `9/9`, final `adapted_sw550` `ideal` `9/9` (`1` row passes vacuously via stationary-zero), final `adapted_sw550` `finite_beta_prod` `5/9` (`1` row passes vacuously via stationary-zero; max stationary-zero norm `9.61e-11`). All `4` failures occur on converged `adapted_sw550` `finite_beta_prod` `U_tan` blocks (`fd_norm = 5.16e-05–1.87e-04`, `abs_err = 1.05e-06–2.88e-06`, `cos = 0.999616–0.999888`), while all `4` `ideal` twins at the identical `sw=550` states pass (`min_cos = 0.99999986`, `max_rel = 5.78e-04`). Because `ideal` differs in `β`, `tol`, `dt`, and step cap, §10E reports an exact read-only isolation diagnostic at production `β = 0.004` with tight `tol = 1e-12` on those 4 seed-521 states.

| Arm | Tied | Checkpoint | Regime | `U_tan` cos / rel (`||ep||`, `||fd||`) | `R_tan` cos / rel (`||ep||`, `||fd||`) | `V_tan` cos / rel | Stat-Zero? | Pass |
|---|---|---|---|---|---|---|---|---|
| `Sp2_ch2` | `True` | `init_N32_Sp2_ch2_tied` | `ideal` | 1.000000 / 1.14e-05 (`1.6e-01`, `1.6e-01`) | 1.000000 / 7.44e-06 (`6.8e-02`, `6.8e-02`) | n/a (tied) | no | PASS |
| `Sp2_ch2` | `True` | `init_N32_Sp2_ch2_tied` | `finite_beta_prod` | 1.000000 / 1.91e-04 (`1.6e-01`, `1.6e-01`) | 1.000000 / 1.18e-04 (`6.8e-02`, `6.8e-02`) | n/a (tied) | no | PASS |
| `Sp2_ch2` | `False` | `init_N32_Sp2_ch2_untied` | `ideal` | 1.000000 / 9.89e-06 (`1.5e-01`, `1.5e-01`) | 1.000000 / 9.90e-06 (`5.0e-02`, `5.0e-02`) | 1.000000 / 9.96e-06 | no | PASS |
| `Sp2_ch2` | `False` | `init_N32_Sp2_ch2_untied` | `finite_beta_prod` | 1.000000 / 1.56e-04 (`1.5e-01`, `1.5e-01`) | 1.000000 / 1.57e-04 (`5.0e-02`, `5.0e-02`) | 1.000000 / 1.59e-04 | no | PASS |
| `SO4_ch4` | `True` | `init_N32_SO4_ch4_tied` | `ideal` | 1.000000 / 5.95e-05 (`2.0e-01`, `2.0e-01`) | 1.000000 / 3.59e-05 (`7.6e-02`, `7.6e-02`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `init_N32_SO4_ch4_tied` | `finite_beta_prod` | 1.000000 / 9.28e-04 (`2.0e-01`, `2.0e-01`) | 1.000000 / 5.52e-04 (`7.6e-02`, `7.6e-02`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `init_N24_SO4_ch4_tied` | `ideal` | 1.000000 / 2.74e-05 (`3.0e-01`, `3.0e-01`) | 1.000000 / 2.68e-05 (`9.2e-02`, `9.2e-02`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `init_N24_SO4_ch4_tied` | `finite_beta_prod` | 1.000000 / 4.30e-04 (`3.0e-01`, `3.0e-01`) | 1.000000 / 4.38e-04 (`9.2e-02`, `9.2e-02`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `False` | `init_N24_SO4_ch4_untied` | `ideal` | 1.000000 / 4.74e-05 (`1.5e-01`, `1.5e-01`) | 1.000000 / 3.10e-05 (`1.1e-01`, `1.1e-01`) | 1.000000 / 3.38e-05 | no | PASS |
| `SO4_ch4` | `False` | `init_N24_SO4_ch4_untied` | `finite_beta_prod` | 1.000000 / 7.99e-04 (`1.5e-01`, `1.5e-01`) | 1.000000 / 4.86e-04 (`1.1e-01`, `1.1e-01`) | 1.000000 / 5.41e-04 | no | PASS |
| `Sp2_ch2` | `True` | `mid_sw50_E_minus_Sp2_ch2_tied_s521` | `finite_beta_prod` | 1.000000 / 5.49e-04 (`3.7e-03`, `3.7e-03`) | 1.000000 / 8.81e-05 (`8.3e-03`, `8.3e-03`) | n/a (tied) | no | PASS |
| `Sp2_ch2` | `True` | `adapted_sw550_E_minus_Sp2_ch2_tied_s521` | `finite_beta_prod` | -0.000000 / 1.00e+00 (`3.0e-12`, `9.6e-11`) | 0.000000 / 2.06e+04 (`2.1e-11`, `0.0e+00`) | n/a (tied) | U_tan,R_tan | PASS |
| `Sp2_ch2` | `True` | `adapted_sw550_E_minus_Sp2_ch2_tied_s521` | `ideal` | 0.000000 / 9.81e-01 (`4.8e-12`, `9.6e-11`) | 0.000000 / 2.58e+04 (`2.6e-11`, `0.0e+00`) | n/a (tied) | U_tan,R_tan | PASS |
| `SO4_ch4` | `True` | `mid_sw50_E_minus_SO4_ch4_tied_s521` | `finite_beta_prod` | 1.000000 / 5.43e-04 (`7.8e-03`, `7.8e-03`) | 1.000000 / 2.26e-04 (`3.0e-03`, `3.0e-03`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_E_minus_SO4_ch4_tied_s521` | `finite_beta_prod` | 0.999988 / 4.81e-03 (`2.7e-04`, `2.7e-04`) | 0.999997 / 2.91e-03 (`1.4e-04`, `1.3e-04`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_E_minus_SO4_ch4_tied_s521` | `ideal` | 1.000000 / 1.94e-04 (`2.7e-04`, `2.7e-04`) | 1.000000 / 1.22e-04 (`1.3e-04`, `1.3e-04`) | n/a (tied) | no | PASS |
| `Sp2_ch2` | `False` | `mid_sw50_E_minus_Sp2_ch2_untied_s521` | `finite_beta_prod` | 1.000000 / 7.63e-04 (`3.0e-03`, `3.0e-03`) | 1.000000 / 1.59e-04 (`4.4e-03`, `4.4e-03`) | 1.000000 / 5.39e-04 | no | PASS |
| `Sp2_ch2` | `False` | `adapted_sw550_E_minus_Sp2_ch2_untied_s521` | `finite_beta_prod` | 0.999616 / 3.20e-02 (`6.3e-05`, `6.2e-05`) | 0.999946 / 1.16e-02 (`4.0e-05`, `4.0e-05`) | 0.999983 / 5.87e-03 | no | FAIL |
| `Sp2_ch2` | `False` | `adapted_sw550_E_minus_Sp2_ch2_untied_s521` | `ideal` | 1.000000 / 6.38e-05 (`6.2e-05`, `6.2e-05`) | 1.000000 / 6.51e-06 (`4.0e-05`, `4.0e-05`) | 1.000000 / 3.66e-04 | no | PASS |
| `Sp2_ch2` | `True` | `mid_sw50_E_plus_Sp2_ch2_tied_s521` | `finite_beta_prod` | 1.000000 / 8.69e-04 (`1.2e-03`, `1.2e-03`) | 1.000000 / 8.64e-05 (`4.6e-03`, `4.6e-03`) | n/a (tied) | no | PASS |
| `Sp2_ch2` | `True` | `adapted_sw550_E_plus_Sp2_ch2_tied_s521` | `finite_beta_prod` | 0.999834 / 2.03e-02 (`5.2e-05`, `5.2e-05`) | 0.999994 / 3.47e-03 (`7.4e-05`, `7.4e-05`) | n/a (tied) | no | FAIL |
| `Sp2_ch2` | `True` | `adapted_sw550_E_plus_Sp2_ch2_tied_s521` | `ideal` | 1.000000 / 5.78e-04 (`5.2e-05`, `5.2e-05`) | 1.000000 / 2.86e-04 (`7.4e-05`, `7.4e-05`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `mid_sw50_E_plus_SO4_ch4_tied_s521` | `finite_beta_prod` | 1.000000 / 8.73e-04 (`3.3e-03`, `3.3e-03`) | 1.000000 / 2.77e-04 (`3.0e-03`, `3.0e-03`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_E_plus_SO4_ch4_tied_s521` | `finite_beta_prod` | 0.999909 / 1.37e-02 (`9.1e-05`, `9.1e-05`) | 0.999993 / 3.67e-03 (`9.1e-05`, `9.1e-05`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_E_plus_SO4_ch4_tied_s521` | `ideal` | 1.000000 / 1.79e-05 (`9.1e-05`, `9.1e-05`) | 1.000000 / 2.07e-06 (`9.1e-05`, `9.1e-05`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `mid_sw50_2T_SO4_ch4_tied_s521` | `finite_beta_prod` | 1.000000 / 8.24e-04 (`1.0e-02`, `1.0e-02`) | 1.000000 / 8.14e-04 (`5.0e-03`, `5.0e-03`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_2T_SO4_ch4_tied_s521` | `finite_beta_prod` | 0.999991 / 4.35e-03 (`5.4e-04`, `5.4e-04`) | 0.999999 / 1.47e-03 (`4.2e-04`, `4.2e-04`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_2T_SO4_ch4_tied_s521` | `ideal` | 1.000000 / 3.43e-06 (`5.4e-04`, `5.4e-04`) | 1.000000 / 2.62e-06 (`4.2e-04`, `4.2e-04`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `False` | `mid_sw50_2T_SO4_ch4_untied_s521` | `finite_beta_prod` | 0.999999 / 1.45e-03 (`2.9e-03`, `2.9e-03`) | 1.000000 / 8.39e-04 (`1.4e-03`, `1.4e-03`) | 0.999998 / 1.80e-03 | no | PASS |
| `SO4_ch4` | `False` | `adapted_sw550_2T_SO4_ch4_untied_s521` | `finite_beta_prod` | 0.999888 / 1.52e-02 (`1.9e-04`, `1.9e-04`) | 0.999991 / 4.26e-03 (`1.5e-04`, `1.5e-04`) | 1.000000 / 4.57e-05 | no | FAIL |
| `SO4_ch4` | `False` | `adapted_sw550_2T_SO4_ch4_untied_s521` | `ideal` | 1.000000 / 1.54e-06 (`1.9e-04`, `1.9e-04`) | 1.000000 / 1.62e-06 (`1.5e-04`, `1.5e-04`) | 1.000000 / 2.83e-06 | no | PASS |
| `SO4_ch4` | `True` | `mid_sw50_S_4_SO4_ch4_tied_s521` | `finite_beta_prod` | 1.000000 / 9.47e-04 (`1.2e-02`, `1.2e-02`) | 1.000000 / 4.89e-04 (`8.6e-03`, `8.6e-03`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_S_4_SO4_ch4_tied_s521` | `finite_beta_prod` | 0.999987 / 7.24e-03 (`3.6e-04`, `3.6e-04`) | 0.999996 / 2.74e-03 (`3.1e-04`, `3.1e-04`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `True` | `adapted_sw550_S_4_SO4_ch4_tied_s521` | `ideal` | 1.000000 / 2.29e-06 (`3.6e-04`, `3.6e-04`) | 1.000000 / 9.97e-07 (`3.1e-04`, `3.1e-04`) | n/a (tied) | no | PASS |
| `SO4_ch4` | `False` | `mid_sw50_S_4_SO4_ch4_untied_s521` | `finite_beta_prod` | 1.000000 / 5.15e-04 (`3.3e-03`, `3.3e-03`) | 1.000000 / 5.64e-04 (`1.9e-03`, `1.9e-03`) | 1.000000 / 5.24e-04 | no | PASS |
| `SO4_ch4` | `False` | `adapted_sw550_S_4_SO4_ch4_untied_s521` | `finite_beta_prod` | 0.999779 / 2.57e-02 (`1.1e-04`, `1.1e-04`) | 0.999977 / 8.12e-03 (`8.9e-05`, `8.8e-05`) | 1.000000 / 3.02e-06 | no | FAIL |
| `SO4_ch4` | `False` | `adapted_sw550_S_4_SO4_ch4_untied_s521` | `ideal` | 1.000000 / 4.95e-07 (`1.1e-04`, `1.1e-04`) | 1.000000 / 3.40e-07 (`8.8e-05`, `8.8e-05`) | 1.000000 / 2.22e-07 | no | PASS |

## 8. Complete Per-Seed Primary Contrasts (`n = 15` Fresh Seeds `521–535`)

| Seed | `HF1` (Gauge Removal) | `HF2` (Raw MH FS) | `HF3` (`R=1` Plan FS) | `HF4` (Groups − Q24) |
|---:|---:|---:|---:|---:|
| 521 | +0.8978 | +1.0380 | +0.7164 | +0.6887 |
| 522 | +0.9132 | +1.2375 | +0.8840 | +0.7096 |
| 523 | +0.9145 | +1.0630 | +0.8513 | +0.7040 |
| 524 | +0.9242 | +1.1120 | +0.7098 | +0.7309 |
| 525 | +0.9028 | +0.8870 | +0.5122 | +0.6820 |
| 526 | +0.9540 | +1.2565 | +0.7865 | +0.7044 |
| 527 | +0.9337 | +1.1490 | +0.7326 | +0.7463 |
| 528 | +0.8875 | +1.1005 | +1.0182 | +0.6433 |
| 529 | +0.9485 | +0.7695 | +0.3793 | +0.7402 |
| 530 | +0.8822 | +1.3110 | +0.9624 | +0.6963 |
| 531 | +0.9147 | +0.8280 | +0.6050 | +0.7020 |
| 532 | +0.9218 | +1.2115 | +0.9407 | +0.7180 |
| 533 | +0.9077 | +1.0795 | +0.5159 | +0.6584 |
| 534 | +0.7983 | +1.0800 | +0.6097 | +0.6255 |
| 535 | +0.8485 | +1.1310 | +0.5770 | +0.6302 |

## 9. Cryptographic Provenance & Pre-Registration Lock Verification

- `PREREG_LOCK.json` timestamp (locally self-attested in untracked dir): `2026-11-27T20:47:34Z`
- Fresh cohort start / finish UTC: `2026-11-27T20:47:42Z` -> `2026-11-27T21:34:19Z` (runtime `2796.9s`)
- Verified residuals & energy monotonicity: `max_eval_res = 4.999988e-07` (`150` episodes, ALL diagnostics included), cap hits `free = 0`, `nudge = 0`, polish energy violations on gradient-flow modes (`R1_on, R1_goalOFF, R4_on, R4_goalOFF`) = `0/28080000` (`105` planning episodes)
- Manifold integrity: `max_orth_err = 2.665e-15`, `max_det_err = 3.886e-15`, `max_u_norm_err = 3.331e-16`, `max_v_norm_err = 3.331e-16`
- `sys.flags.optimize`: lock=`0`, fresh=`0`
- Libraries: Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`

| Artifact | Status | SHA-256 Digest |
|---|---|---|
| `d412_tasks.py` | Locked (pre-fresh, bit-exact) | `c6e46e57a67a2382afff44072e9c9c3cd3d374a26562d2b6d3c7f38ec8ebee0b` |
| `d412_engine.py` | Locked (pre-fresh, bit-exact) | `d53389e7e69709715a2609f2b0a92eb9e0b9fce13f1743069a9334cdb2b13bf7` |
| `dev_sweep_d412.py` | Locked (pre-fresh, bit-exact) | `b1d633a2e7ce406a46ea5d7f41bb4cb8ad4f77c7e51e18d0c12034bbe57ab322` |
| `run_d412.py` | Locked (pre-fresh, bit-exact) | `6c85f941a8e5ec6ae7c1e034fcbb0e608ad3eb8fb03ee69e6061f02f5e15765c` |
| `generate_report.py` | Post-hoc repaired (pre-fresh locked: `b79824ac96b224a2...`) | `44e691f8ab0b6ce8de4384f1211183c1ada03ada2fd279b7853869cf14a43b81` |
| `dev_sweep_d412.json` | Locked (pre-fresh, bit-exact) | `f796ea8597905deec913ae482f64f6469ff48c19afd9d08ebec9a21cfb4dedc6` |
| `PREREG_LOCK.json` | Lock manifest | `4b1ac33137ea9dd4afef27cc31c63bf71081e33a719b0eae403ab96b71aacde2` |
| `results_d412.json` | Confirmatory output | `df3964c24a88359181b92a69dfac5033cb8723b31e8f675855591a56210c3983` |
| `proto_dev_d412.py` | Unlocked dev-101 prototype (archived) | `1093a3fac668fa47d9258a67ee8f0d2ebd4cf393e24a6c4dfd74606299b4be23` |
| `proto_anneal_d412.py` | Unlocked dev-101 prototype (archived) | `518bb26eb7c6b3c920cfaf429f5585afd59b822bb3dfde6442230c6362344f01` |

## 10. Exploratory / Post-Hoc Diagnostics (Clearly Separated from Pre-Registered Contrasts)

### 10A. Shared-Frame Raw Chaining vs. Untied Harnessed (`M(e)^T`) Chaining (`N1`)

| Group | Tied Raw `L ∈ {3,4,6,8}` | Untied + `M(e)^T` Harness | Δ (`TiedRaw − UntiedHarness`) | Signs (`+/-/0`) | Exact Tie-Perm `p` |
|---|---:|---:|---:|---|---:|
| `E_minus` | 1.000 | 0.902 | +0.0978 | 5/0/10 | 2/32 (0.0625) |
| `2T` | 0.907 | 0.960 | -0.0529 | 3/12/0 | 1862/32768 (0.0568237) |
| `S_4` | 0.974 | 0.923 | +0.0517 | 8/7/0 | 22576/32768 (0.688965) |

### 10B. Cost of Dropping Enumeration, `R4_goalOFF`, & Non-Gradient `R1_bwdOFF` Polish Count (`N2, N5, N13`)

- On `E_-/Sp2_ch2_tied` (where raw `L ∈ {3,4,6,8}` accuracy is `1.000`, so an exhaustive enumeration oracle over all `K^d ≤ 256` words is **expected** — not directly measured — to reach `~1.000`), dropping word enumeration costs an expected `0.169` macro at `R = 1` (`0.336` at `d = 4`: `0.664` vs. expected `~1.000`), shrinking to `0.020` macro at `R = 4` (`0.980`).
- Non-gradient `R1_bwdOFF` polish energy-rise events (excluded from §3/`28,080,000` gradient-flow count): **`166092 / 2808000`** (`5.91%`, nonzero energy rises consistent with non-gradient dynamics).

| Task | Arm | `R4_on` Macro | `R4_goalOFF` Macro | `R1_bwdOFF` Polish Violations |
|---|---|---:|---:|---:|
| `E_minus` | `Sp2_ch2_tied` | 0.980 | 0.084 | 71980/505440 |
| `E_minus` | `SO4_ch4_tied` | 0.663 | 0.080 | 7125/505440 |
| `E_plus` | `Sp2_ch2_tied` | 0.448 | 0.062 | 76885/505440 |
| `E_plus` | `SO4_ch4_tied` | 0.903 | 0.059 | 6129/505440 |
| `2T` | `SO4_ch4_tied` | 0.905 | 0.153 | 1434/266760 |
| `S_4` | `SO4_ch4_tied` | 0.913 | 0.144 | 1175/266760 |
| `quasigroup_24` | `SO4_ch4_tied` | 0.221 | 0.166 | 1364/252720 |

### 10C. Unseen-Hop Stratification (`n_has_unseen_hop`), `quasigroup_24` All-Held-In Composition Control, & `mid_zero` (`N12, N13`)

| Task | Arm | `L=3` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `L=4` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `L=6` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `L=8` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `mid_zero` (`4..8`) |
|---|---|---|---|---|---|---:|
| `E_minus` | `Sp2_ch2_tied` | 313/500 (1.000/1.000) | 382/500 (1.000/1.000) | 457/500 (1.000/1.000) | 481/500 (1.000/1.000) | 0.031 |
| `E_plus` | `SO4_ch4_tied` | 306/500 (0.996/0.975) | 378/500 (0.966/0.950) | 449/500 (0.942/0.919) | 480/500 (0.896/0.907) | 0.031 |
| `2T` | `SO4_ch4_tied` | 303/500 (0.994/0.968) | 376/500 (0.976/0.941) | 454/500 (0.905/0.881) | 480/500 (0.852/0.815) | 0.041 |
| `S_4` | `SO4_ch4_tied` | 305/500 (1.000/0.993) | 380/500 (0.996/0.989) | 450/500 (0.992/0.966) | 480/500 (0.969/0.941) | 0.039 |
| `quasigroup_24` | `SO4_ch4_tied` | 303/500 (0.227/0.046) | 381/500 (0.111/0.043) | 454/500 (0.060/0.047) | 481/500 (0.056/0.041) | 0.045 |

*Notes:* `mid_zero` sits on the exact `u = 0` fixed point, so readout always picks index `0` (`~1/N`). On `quasigroup_24`, all-held-in accuracy is already `0.227` at `L = 3` (against `0.92` expected from `0.960` 1-hop held-in fit), showing composition collapse immediately at the second hop. On untied arms (`§2`), `L = 4` exceeds `L = 3` before falling at `L = 6, 8` (`E_-`: `0.014 → 0.131 → 0.057 → 0.043`; `S_4`: `0.044 → 0.117 → 0.065 → 0.053`); this non-monotonic bump at `L = 4` remains unexplained.

### 10D. `E_+/SO4_ch4_tied` Seed Heterogeneity (`N6`)

Across the `15` fresh seeds on `E_+/SO4_ch4_tied`, `12/15` seeds find a faithful lift (`< 0.25` min-channel residual, `z`-trace `< -0.50`) with mean raw multi-hop `1.000` and `R=1` planning `0.750`, whereas `3/15` seeds (`[525, 529, 531]`) remain non-faithful with mean raw multi-hop `0.707` and `R=1` planning `0.488` (negative seed(s) in `HF3s_Eplus_SO4_minus_Sp2_R1plan`: `[529]`).

### 10E. Read-Only `N3` Isolation Diagnostic (Production `β = 0.004`, Tight `tol = 1e-12` on Re-Derived `sw=550` Seed-521 States)

| Cell (`seed 521`, `sw = 550`, `U_tan`) | `β = 0.004, tol = 5e-7` (Table §7) | `β = 0.004, tol = 1e-12` (Isolated) | Error Reduction | Pass (`β=0.004, tol=1e-12`) |
|---|---|---|---:|---|
| `E_minus/Sp2_ch2_untied` | cos=`0.999616`, rel=`3.20e-02`, abs=`1.99e-06` | cos=`0.9999995`, rel=`1.03e-03`, abs=`6.40e-08` | `31.1×` | PASS |
| `E_plus/Sp2_ch2_tied` | cos=`0.999834`, rel=`2.03e-02`, abs=`1.05e-06` | cos=`0.9999627`, rel=`9.30e-03`, abs=`4.80e-07` | `2.2×` | PASS |
| `2T/SO4_ch4_untied` | cos=`0.999888`, rel=`1.52e-02`, abs=`2.84e-06` | cos=`1.0000000`, rel=`2.50e-05`, abs=`4.69e-09` | `606.2×` | PASS |
| `S_4/SO4_ch4_untied` | cos=`0.999779`, rel=`2.57e-02`, abs=`2.88e-06` | cos=`1.0000000`, rel=`4.46e-06`, abs=`5.01e-10` | `5752.5×` | PASS |

Tightening `tol` from `5e-07` to `1e-12` at the **same production `β = 0.004`** passes `4/4` states (per-cell relative-error reductions: `E_-/Sp2_untied` `31.1×`, `2T/SO4_untied` `606×`, `S_4/SO4_untied` `5752×`, vs. `E_+/Sp2_tied` `2.2×` where tolerance noise and finite-`β` curvature contribute comparably; full provenance metadata in `reviews/n3_tol_vs_beta_isolation.json`).
