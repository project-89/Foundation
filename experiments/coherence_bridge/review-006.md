---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-006-001
version: 1.0.0
last_updated: 2026-12-18
status: active
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-006-001
    relationship: reviews
child_docs: []
related_docs: []

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: [CB-006, adversarial review, Astra, spatial curvature, PPN gamma, living inertia, physical ruler, Tolman active coupling]

# SYNCHRONIZATION
last_sync: 2026-12-18
sync_notes: CB-006 design review and pre-run adversarial audit log.
---

# CB-006 Adversarial Design & Pre-Run Review Log

## Stage 0 — Pre-Implementation Physics & Design Review (Astra)

- **Verdict:** Conditional GO (`4 P0`, `5 P1`, `P2` runtime/formalization notes).
- **Dispositions implemented before pre-run R1 audit:**
  - **P0.1 (Local dispersion vs weighted Klein-Gordon operator & necessity scope):** Separated explicitly in `SpatialMetric.lean` (`local_dispersion_metric_dictionary`, `gamma_one_iff_exponent_balance`, `reciprocal_inertia_unique_fixed_rung_linear_bond`, `weighted_klein_gordon_identity`, `dual_and_lapse_scalar_weights` with $Z_{\rm dual} = s, Z_{\rm lapse} = \sqrt{s}$) and locked into `SCOPE_LABELS` in `metric_score.py` and `cb-006.md`.
  - **P0.2 (Exact discrete dual tangent replacing legacy doubled-bond Born):** Implemented `run_tangent_unified` in `metric_engine.py` differentiating the exact discrete KDK dual map (including kinetic drift $\dot q = s p$ and exact discrete Poynting flux $J = -\frac{1}{2} K_x \sin\Delta q (v_i + v_j)$), verified to `< 2.4e-10` against centered finite differences of the full nonlinear simulator in `G1`. Kept all three comparators (`Born_dual`, `Born_lapse`, `Born_legacy_2b`) separately.
  - **P0.3 (H4 opposite-sign massive transit flip):** Disjoint pilot on a real `t_near = 1.04` living bowl confirmed Astra's finding that `(0.60, 0.80)` was fragile and that `mass_heavy` (`kx = 1.13, mu = 1.57`, window `[-58, 84]`, `b = 3.4`) gives rock-solid opposite signs (`lapse < 0`, `dual > 0`) at BOTH exit planes (`+12` and `+18`), under extended window (`t1 = 96`), and under halved timestep (`dt = 0.025`), while also serving as the heavy matched-speed partner (`vg = 0.453080`) for `mass_light` (`mu = 1.30`).
  - **P0.4 (Kinetic-flow momentum residual $\Delta P_B$ in G9):** Proved `flow_B_spectral_momentum_residual_exact` and `flow_B_leibniz_wrapping_form` in `SpatialMetric.lean`, added exact per-stage $R_B$ tracking alongside $R_V$ inside `run_closed_dual_y4`, tracked all four spectral occupancies `(q, p, ΔK, Π)` separately, and added a dedicated positive kinetic-aliasing control (`m_p = 9, m_K = 6`) in `G9`.
  - **P1.1 (Exact Hamiltonian, jump work, & 3-flow Yoshida-4):** Verified exact `g_e = (V_bond + (p_i^2 + p_j^2)/12)/K_eq` with `p` passed into `matter_accum_g_and_energy_L`, verified exact jump-work `< 1e-12`, and implemented exact 3-flow $S_2(h) = V(h/2) T_K(h/2) T_m(h) T_K(h/2) V(h/2)$ Yoshida-4 (piloted at `16.18×` order-4 convergence and `< 1e-14` time-reversal).
  - **P1.2 (Independent physical Yukawa-screening ruler for H7):** Replaced algebraic cancellation with exact 3D CG static equilibrium of an independent massive Yukawa species ($\mu_r = 0.30$ uniform + $\mu_r = 0.60$ real living bowl) combined with independent time-domain rest-clock and massless-wave measurements, zero modification to the propagation Hamiltonian.
  - **P1.3 (Bound + wall-free Tolman active sources for H8):** Kept matched-eigenvector bound Clocks A/B (scaled to `E0 = 0.012`, `< 38%` of `max_rest` at `t = 1.04`) AND added compact zero-defect wall-free massless vs heavy-resting packets (`sigma = 2.0`) with matched no-feedback subtraction and honest `TOLMAN_LIKE_MATTER_SECTOR_ACTIVE_COUPLING` scope label.
  - **P1.4 (Operating point, directional helicity, & separated verdicts):** Locked `t_near = 1.04, t_far = 1.25` with bracketing `t_lo = 1.00, t_hi = 1.08`, separate directional currents $J_x, J_y, J_z$, and pillar-specific gate coupling for `V1, V2, V3`.
  - **P1.5 (Mixed-composition closed two-body control):** Kept equal-composition `2:1` pair as primary and added mixed-composition radiation-rich vs dust-rich pair checking independent momentum closure, non-trivial matter imbalance (`> 1e-6`), and separation without forcing a raw `2:1` centroid ratio.

## Stage 1 — Disjoint 2-Block Pre-Lock Rehearsal (`stages 90..95`) & Pre-Run Adversarial Audit (R1)

- **Disjoint 2-block rehearsal (`metric_rehearse.py`, stages `90..95`, zero confirmatory stream contact):**
  - **Runtime:** `330.2s` (`5m30s`) total (`primitives 0.07s`, `setup_and_flats 11.01s`, `calibration 29.84s`, `living_bowls 18.93s`, `blocks_pillars 215.19s`, `controls_and_static 53.96s`) -> projected 16-block confirmatory runtime on 8 cores: **`~10–12 minutes`**.
  - **Integrity gates:** **`9/9 PASS`** (`G1..G9` all `True`, `verify_receipts` + `audit_receipts` `AUDIT_OK`):
    - `G1`: Bessel `7.8e-16`, `U_loc` `1.1e-17`, slice `2.3e-3`, adjoint `0.0`, `U_CLR` grad `4.1e-11`, `D_y` FFT `6.3e-16`, dual kin grad `4.8e-9`, tangent FD dual `2.3e-10` / lapse `4.8e-11`, 2-sheet `0.0`.
    - `G2`: `min_K_all = 1.3969 / 1.4025`, static `8/8` `min_K = 1.4047` (zero collapses!), `bowl_stationarity = 0.086 / 0.026`, `site_mean_err = 1.1e-15`.
    - `G3`: `val_iso = 2.67% / 2.56%`, `val_aniso = 0.40%`, `helicity_isotropy = 0.14% / 0.12%`, static `core_err = 0.11%`, `shell_1_err = 1.64%`.
    - `G4`: `active_euler = 7.7e-14 / 9.5e-14`, `active_jump = 2.5e-14 / 2.8e-14`, `active_stationarity = 0.104 / 0.175`.
    - `G5`: `fly_H = 2.3e-8`, `fly_Hmod = 8.0e-13`, `flux ∈ [1.00005, 1.00085]`, `anti_bowl = 0.23% / 0.33%`, `dt_half_daP = 4.4e-6`, `dt_half_signs = True`, `ext_window_signs = True`, live continuing-CLR passage `null` (`daP=-4.10e-5, dT18=+3.61e-5`) and `mass_heavy` (`daP=-6.42e-5, dT18=+1.65e-6`, `jump_err = 1.2e-14`, `min_K_live = 1.4077`).
    - `G6`: `clock_rayleigh = 0.12%`, `ruler_cg = 6.0e-14`, `L32_ruler_slope = 0.4963036` vs `L24 = 0.496303`.
    - `G7`: `fb_off = -1.36e-10` vs `fb_on = +0.0745`, `amp_scaling 1x/0.5x = 2.0092`.
    - `G8`: `y4_dH = 3.37e-7`, `order4 = 16.040×`, `time_reversal = 5.11e-15`, `reflection_parity = 7.98e-10`, `overlap = 3.35e-4`.
    - `G9`: `stage_mom_res = 1.03e-17 / 1.25e-17`, `nyq = 7.6e-9`, `q_hi = 3.2e-4`, `p_hi = 4.3e-4`, `dK_hi = 3.38%`, `Pi = 0.75%`; positive kinetic-aliasing control `|R_B| = 0.0345`, `exact_res = 3.48e-15`, `occ_p_hi = 1.0`.
  - **Rehearsal physical observables (`2` blocks, disjoint stages `90..95`):**
    - `H1`: `delta_XY = +0.3920 [0.3850, 0.3990]` (`2/2`).
    - `H2`: `null dual/lapse = 1.594×`, `Born_dual err = 0.11%`, `dT18 dual/lapse = 4.93×` (`2/2`).
    - `H3`: `wep_fly = 3.58%`, `Born_dual err = 0.16%`, `dual/Born_lapse = 1.267×` (`2/2`).
    - `H4`: `mass_heavy` `lapse dT12=-2.34e-5, dT18=-2.27e-5` (EARLY) vs `dual dT12=+6.70e-6, dT18=+7.57e-6` (LATE) (`2/2`).
    - `H5`: `ff_wep_dual = 1.10%`, `dual_vs_lapse = 2.04%` (`2/2`).
    - `H6`: `clk_dual_split = 1.3941` (vs exact `1.3992`), `clk_lapse_split = 1.0490` (`2/2`).
    - `H7`: `ruler_slope_dual = +0.496303` (vs `-2.9e-14` lapse), `c_local_slope = +0.00363` (`0.73%` of fixed shift), `bowl_dual = -4.25e-4 < bowl_lapse = -3.73e-4 < 0` (`2/2`).
    - `H8`: bound clocks `dual = 1.4033` vs `lapse = 0.9965`; wall-free packets `dual = 1.9196` (exact `1.9172`) vs `lapse = 0.9995` (`2/2`).
    - `H9`: collapse-free `t_near = 1.04` vs `t_far = 1.25` amplification `2.153×` (`loc = 1.690×`) (`2/2`).
    - `H10`: `equal_comp` `recoil_ratio = 1.9998`, `vel_ratio = 2.0002`, `gain = 16,917×`, `norm_res = 3.01e-8`; `mixed_comp` `gain = 3.20e6×`, `norm_res = 1.23e-7` (post-rehearsal denominator-guard calibration aligned to `t = 1.04` scale: `|P_ind| > 1e-7`, `|P_mat| > 1e-11` equal / `> 1e-8` mixed -> `2/2` on identical rehearsal data).
- **Pre-run R1 adversarial audit (Astra):** Returned `HOLD` (`2 P0`, `5 P1`, `4 P2`). Exact findings recorded verbatim for audit traceability:
  - **P0.1 (Closed two-body spectral occupancy under-sampling & merged `Pi`):** R1 `run_closed_dual_y4` only evaluated spectral occupancies at steps `{0, mid, end}` and merged `Pi_nyq` with `Pi_hi`; independent full-step audit on the R1 `sigma = 1.80, y = (7, 16)` states uncovered transient peaks `dK_hi = 0.0933` (step 210) and `Pi_hi = 0.0530` (step 231), exceeding the `0.05` cap.
  - **P0.2 (Launch separation metric):** R1 `G8` checked `q^2 * q^2` overlap (`3.35e-4`) rather than true flat-Hamiltonian energy-density overlap; on the R1 `sigma = 1.80, y = (7, 16)` `mixed_comp` pair, true energy-density overlap was `0.001032 > 0.001`.
  - **P1.1 (Launch energy cancellation):** Python `1 - cos(d)` in `_normalize_flat_nonlinear_state` differed from C99 `2*sin(0.5*d)^2` by `3e-12..1.7e-11` (`> 1e-12`).
  - **P1.2 (Tautological two-sheet check in G1):** `G1`'s two-sheet check compared identical calls; nonlinear two-sheet equivalence should not be claimed beyond the small-amplitude quadratic limit.
  - **P1.3 (H1 fixed-`beta` vs equilibrium-path helicity derivative):** R1 `H1` computed `d ln(Ups/K) / d ln(K)` along the equilibrium path (varying both `K` and `beta`), differing from the fixed-`beta` living-bowl derivative `d ln(Ups/K) / d ln(t)`.
  - **P1.4 (Complete-trajectory stability, `wf_null` auditing, & transient wall-free schedule alignment):** `min_K_tail` omitted pre-discard epochs; `wf_null` was not audited in `G2/G4`; `cb-006.md` did not explicitly separate transient wall-free scheduling/stationarity from equilibrium bound clocks.
  - **P1.5 (Cross-process determinism & replay purity):** `scipy.sparse.linalg.eigsh` used a random default `v0` across processes, and `checks.json` embedded wall-clock `timings_sec`, breaking byte-exact replay.
  - **P2.1–P2.4:** Nonlinear tangent FD check (`linear_mode = 0`), Lean scope notes, explicit `H5` `lapse` check on both light & heavy drops, and preserving R1 findings in this audit log.

## Stage 2 — R1 Fix Dispositions & Updated 2-Block Pre-Lock Rehearsal (`stages 90..95`)

- **All R1 findings resolved in code and `cb-006.md` (`SpatialMetric.lean` & `receipts/lean-006.log` unchanged):**
  - **P0.1 -> FIXED:** Expanded `run_closed_dual_y4` to 22 columns (`occ_Pi_nyq` and `occ_Pi_hi` tracked separately), evaluated all 8 spectral occupancies at **every** recorded measurement step (`TB_MEAS_STRIDE = 25` + final step), separated `max_Pi_hi_occ < 0.05` and folded `occ_Pi_nyq` into `max_nyq_occ < 1e-6` in `metric_ledger.py` and `metric_study.py` (`G9`), and widened/separated the two-body Gaussian packets to `TB_SIGMA = 2.20`, `TB_Y_A = 7, TB_Y_B = 17` (`d_sep = 10` on `L = 24`). All-step rehearsal peaks dropped to `max_nyq_occ <= 7.79e-9`, `q_hi <= 9.93e-5`, `p_hi <= 1.41e-4`, `dK_hi <= 1.80%`, `Pi_hi <= 1.36%` (`> 2.7×` headroom below `5%`).
  - **P0.2 -> FIXED:** Replaced `q^2` proxy with exact symmetric flat-Hamiltonian energy-density overlap `_sym_flat_energy_density` in `metric_controls.py` and checked both `twobody_overlap_eq` (`4.68e-5`) and `twobody_overlap_mix` (`1.14e-4`) `< 1e-3` in `G8`.
  - **P1.1 -> FIXED:** Replaced `1 - cos(d)` with cancellation-free `2 * sin(0.5 * d)^2` in `_normalize_flat_nonlinear_state`; direct verification against compiled C99 step-0 energy across all 8 active states and both two-body pairs gives `max_C99_step0_err = 1.29e-15 << 1e-12` (Python norm residual `<= 3.47e-16`).
  - **P1.2 -> FIXED:** Removed tautological two-sheet check and nonlinear two-sheet equivalence claim from `cb-006.md` and `metric_engine.py`; replaced in `G1` with exact nonlinear discrete dual Poynting energy continuity (`dual_poynting_continuity_rel_err = 2.70e-16 < 1e-13`).
  - **P1.3 -> FIXED:** Switched primary `H1` observable to exact fixed-`beta` secant `delta_XY_fixed_beta = d ln(Ups/K) / d ln(t)` (`+0.2841` in rehearsal, inside `(0.10, 0.60)`) while keeping equilibrium-path `delta_XY_eq_path` (`+0.3920`) as a secondary diagnostic.
  - **P1.4 -> FIXED:** Added whole-trajectory `min_K_all` across all epochs (`0..n_epochs-1`) in `run_living_3d_sim` and `validate_uclr_weak_static_source`, returned and audited `wf_null` in `G2` and `G4`, and updated `cb-006.md` to match the transient wall-free (`n_eq = 0, n_prod = 24, n_mat = 16`) vs equilibrium bound-clock schedules verbatim.
  - **P1.5 -> FIXED:** Passed deterministic Gaussian `v0` to `eigsh` in `build_bound_clock_eigenvector()` (cross-process SHA-256 verified bit-exact identical: `1f1406efea48cb455c417b8fc145cc7a266a4488b20c9f96d84718ac3088d3ce`, `exact_dual_split_ratio = 1.3991625529849265`), and moved wall-clock `timings_sec` out of `checks.json` into non-manifest sidecar `timings.json`.
  - **P2.1–P2.4 -> FIXED:** Added nonlinear (`linear_mode = 0`) tangent FD checks to `G1` (`2.19e-8` dual, `3.60e-8` lapse `< 1e-7`), tightened `cb-006.md` Lean scope disclosures, checked both `m1` and `m2` against `lapse` in `H5`, and preserved the complete R1 findings above.

- **Updated 2-block disjoint rehearsal (`metric_rehearse.py`, stages `90..95`, zero confirmatory stream contact):**
  - **Runtime:** `358.92s` (`6m0s`) total (`primitives 0.08s`, `setup_and_flats 10.55s`, `calibration 29.01s`, `living_bowls 18.06s`, `blocks_pillars 225.86s`, `controls_and_static 74.17s`); projected 16-block runtime on 8 cores: `~11–13 minutes`.
  - **Integrity gates:** **`9/9 PASS`** (`G1..G9` all `True`, `verify_receipts` + `audit_receipts` `AUDIT_OK`, `7` manifest files excluding non-manifest `timings.json`):
    - `G1`: Bessel `7.77e-16`, `U_loc` `1.13e-17`, slice `2.28e-3`, adjoint `0.0`, `U_CLR` grad `4.13e-11`, `D_y` FFT `6.31e-16`, dual kin grad `4.79e-9`, tangent FD linear `2.28e-10 / 4.78e-11` & nonlinear `2.19e-8 / 3.60e-8`, nonlinear dual Poynting continuity `2.70e-16`.
    - `G2`: `min_K_all = 1.3969 / 1.3965` (whole trajectory incl. pre-discard & `wf_null`), static `8/8` `min_K_overall = 1.4047` (zero collapses), `bowl_stationarity = 0.0861 / 0.0261`, `site_mean_err = 1.11e-15 / 1.22e-15`.
    - `G3`: `val_iso = 2.67% / 2.56%`, `val_aniso = 0.40% / 0.41%`, `helicity_isotropy = 0.14% / 0.12%`, static `core_err = 0.11%`, `shell_1_err = 1.64%`.
    - `G4`: `active_launch_norm_err = 1.45e-16` (`C99 step-0 <= 2.48e-16`), `active_euler = 7.59e-14 / 9.58e-14`, `active_jump = 2.45e-14 / 2.83e-14` (incl. `wf_null`), `active_stationarity = 0.1043 / 0.1753`.
    - `G5`: `fly_H = 2.27e-8 / 2.16e-8`, `fly_Hmod = 7.94e-13 / 8.04e-13`, `flux ∈ [1.00005, 1.00085]`, `anti_bowl = 0.23% / 0.33%`, `dt_half_daP = 4.45e-6`, `dt_half_signs = True`, `ext_window_signs = True`, live continuing-CLR passage `null` (`daP=-4.10e-5, dT18=+3.61e-5, jump=7.75e-15, min_K=1.4078`) and `mass_heavy` (`daP=-6.42e-5, dT18=+1.65e-6, jump=1.17e-14, min_K=1.4077`).
    - `G6`: `clock_rayleigh = 0.123%`, `ruler_cg = 5.97e-14`, `L32_ruler_slope = 0.4963036` vs `L24 = 0.496303`.
    - `G7`: `fb_off = -1.36e-10` vs `fb_on = +0.07452`, `amp_scaling 1x/0.5x = 2.0092`.
    - `G8`: `twobody_launch_norm_err = 3.47e-16` (`C99 step-0 <= 1.29e-15`), exact flat-Hamiltonian launch overlaps `eq = 4.68e-5`, `mix = 1.14e-4`, `y4_dH = 3.23e-7`, `order4 = 15.925×`, `time_reversal = 4.00e-15`, `reflection_parity = 5.69e-9`.
    - `G9`: `stage_mom_res = 1.58e-17 / 1.49e-17`, all-step `nyq = 7.50e-9 / 7.79e-9`, `q_hi = 9.93e-5`, `p_hi = 1.41e-4`, `dK_hi = 1.70% / 1.80%`, `Pi_hi = 1.33% / 1.36%`; positive kinetic-aliasing control `|R_B| = 0.0345`, `exact_res = 3.48e-15`, `occ_p_hi = 1.0`.
  - **Updated rehearsal observables (`2/2` on ALL `10/10` hypotheses `H1..H10`):**
    - `H1`: `delta_XY_fixed_beta = +0.2841 [+0.2777, +0.2905]` (`delta_XY_eq_path = +0.3920` diagnostic) (`2/2`).
    - `H2`: `null dual/lapse = 1.5943×`, `Born_dual err = 0.115%`, `dT18 dual/lapse = 4.93×` (`2/2`).
    - `H3`: `wep_fly = 3.58%`, `Born_dual err = 0.159%`, `dual/Born_lapse = 1.267×` (`2/2`).
    - `H4`: `mass_heavy` `lapse dT12=-2.34e-5, dT18=-2.27e-5` (EARLY) vs `dual dT12=+6.70e-6, dT18=+7.57e-6` (LATE) (`2/2`).
    - `H5`: `ff_wep_dual = 1.10%`, `dual_vs_lapse = 2.04%` (both `m1` & `m2` `< 3%`) (`2/2`).
    - `H6`: `clk_dual_split = 1.3941` (vs exact `1.3992`), `clk_lapse_split = 1.0490` (`2/2`).
    - `H7`: `ruler_slope_dual = +0.496303` (vs `-2.94e-14` lapse), `c_local_slope = +0.00363` (`0.73%` of fixed shift), `bowl_dual = -4.25e-4 < bowl_lapse = -3.73e-4 < 0` (`2/2`).
    - `H8`: bound clocks `dual = 1.4033` vs `lapse = 0.9965`; wall-free packets `dual = 1.9196` (exact `1.9172`) vs `lapse = 0.9995` (`2/2`).
    - `H9`: collapse-free `t_near = 1.04` vs `t_far = 1.25` amplification `2.153×` (`loc = 1.690×`) (`2/2`).
    - `H10`: `equal_comp` `recoil_ratio = 2.00007`, `gain = 84,342×`, `norm_res = 8.96e-9`; `mixed_comp` `gain = 2.63e7×`, `norm_res = 1.17e-8` (`2/2`).
- **Pre-run R2 narrow verification (Astra):** Returned **`GO`** (`0 P0`, `0 P1`, all 11 R1 findings `P0.1–P0.2`, `P1.1–P1.5`, `P2.1–P2.4` verified `PASS` with independent numerical reproduction). All four reviewed candidate pins matched verbatim (`BUNDLE_SHA256 = 70a3856e088f57caf498d6093014951e391a539602365b885fa3dec8e2ecbdec`, `C99_SHA256 = 9e5cdfdcb72fc4c64439779420eecaa7011a0036346b3edabeb649b9e6318a98`, `LEAN_SHA256 = 753d7edf3a7340108957f9b16ef2a23b8aeb3b495f8166fef514d267f7998927`, `LEANLOG_SHA256 = 909fb1e72ba8272cba93677fdc8fc50690f2c0f00490038f4a179e7230d17156`). All code files, `cb-006.md`, `SpatialMetric.lean`, and `receipts/lean-006.log` are locked byte-unchanged from this reviewed candidate; only this R2 `GO` disposition note is recorded before committing `LOCK_HEAD_006`.
  - **Environment note for bit-exact replay:** Project Python `3.11.7` / NumPy `2.4.6` / SciPy `1.17.1` / mpmath `1.3.0` (`eigsh` deterministic clock eigenvector SHA-256 `1f1406efea48cb455c417b8fc145cc7a266a4488b20c9f96d84718ac3088d3ce`, `exact_dual_split_ratio = 1.3991625529849265`).
  - **Non-blocking editorial notes archived (code untouched to preserve `C99_SHA256`):** C99 recorder header comment mentions 21 columns while implementation allocates/populates all 22 columns; G2 collapse flag tests `< 1.25` (strict `min_K_all = 1.3965+` in rehearsal).
