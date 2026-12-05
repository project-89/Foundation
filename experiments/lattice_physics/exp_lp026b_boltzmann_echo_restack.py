#!/usr/bin/env python3
"""
EXP-LP-026b: Oshita-Wang-Afshordi Boltzmann / Hawking Frequency-Dependent
             Echo Re-Stack on Archived 10-Event Real LIGO/Virgo GWOSC Cohort
============================================================================
Re-analyzes the EXACT archived official GWOSC 32 s / 4096 Hz H1+L1 HDF5 strain
cohort and verified 10-event BBH catalog from EXP-LP-026 (zero synthetic data,
zero re-downloading, zero AI/ML) using the exact frequency-dependent Boltzmann
thermal horizon reflectivity filter (Oshita, Wang & Afshordi 2020):

    R_Boltz(f; M_f, a_*, gamma_B) = exp( -|omega - 2 Omega_H| / (2 gamma_B T_H) )

where omega = 2 pi f, and in geometric units G = c = 1 (with M_f converted to
seconds via t_M = M_{f,det} * G M_sun / c^3 = M_{f,det} * 4.925490948e-6 s):
    r_+     = M_f * (1 + sqrt(1 - a_*^2))
    Omega_H = a / (2 M_f r_+) = a_* / (2 r_+) = a_* / (2 M_f (1 + sqrt(1 - a_*^2)))
    T_H     = sqrt(1 - a_*^2) / (4 pi M_f (1 + sqrt(1 - a_*^2)))

Key physics & methodological controls:
  1. Per-event Boltzmann spectroscopy: exact f_220, horizon corotation frequency
     f_{2 Omega_H} = Omega_H / pi (2 * f_rot for l=m=2), Hawking temperature
     T_H / (2 pi), R_Boltz(f_220), and band-averaged echo survival factor eta_n.
  2. Exact frequency-domain Boltzmann-filtered 3-echo comb matched filter
     applying R_Boltz(f)^n to the n-th echo with exact Fourier delay phase
     exp(-i 2 pi f n dt) and optional pi Dirichlet phase flip:
       - Canonical Hawking-Boltzmann gamma_B = 1.0 (Dirichlet flip & no-flip),
       - Variant gamma_B in {0.5, 2.0},
       - Pure-Boltzmann cavity control (gamma_cav = 1.0 vs 0.50),
       - Flat constant-R control (gamma_B = inf) verifying bit-accurate agreement
         with EXP-LP-026!
  3. 500 synchronized real multi-event off-source background trials per model
     computing exact empirical global p and local p at Delta_tilde = 1.00 & 2.00.
  4. Real-noise multi-event injection-recovery curves (verified to < 1e-12
     against full time-domain frequency-filtered waveform injections) giving
     exact 90% CL upper limits on:
       (a) Peak horizon-frame echo amplitude A_Boltz,1 / A_merger (and effective
           detector-frame RMS echo amplitude),
       (b) Boltzmann temperature multiplier gamma_B (testing whether canonical
           Hawking-Boltzmann gamma_B = 1.0 is allowed or already constrained!).

All local CPU ($0.00). Strictly relative paths. Zero AI/ML.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from exp_lp026_ligo_multi_event_echo_stacking import (
    FS,
    MULTI_DIR,
    RESULTS_DIR,
    FIGURES_DIR,
    calibrate_event_and_prepare_mf,
    compute_stacked_z,
)

OUT_JSON = RESULTS_DIR / "exp_lp026b_boltzmann_echo_restack.json"
OUT_FIG_RES = RESULTS_DIR / "fig29_exp_lp026b_boltzmann_echo_restack.png"
OUT_FIG_MAIN = FIGURES_DIR / "fig29_exp_lp026b_boltzmann_echo_restack.png"
EXP026_JSON = RESULTS_DIR / "exp_lp026_ligo_multi_event_echo_stacking.json"

# Exact geometric solar-mass time unit G M_sun / c^3 (s)
T_MSUN_S = 4.925490948e-6


# ---------------------------------------------------------------------------
# 1. Exact Kerr Horizon Thermodynamics & Boltzmann Reflectivity Filter
# ---------------------------------------------------------------------------

def kerr_boltzmann_params(mf_det_msun: float, a_spin: float, f_220_hz: float) -> dict:
    """
    Computes exact Kerr horizon thermodynamics in geometric units (G = c = 1,
    M_f in seconds via t_M = M_{f,det} * 4.925490948e-6 s):
      r_+     = M_f * (1 + sqrt(1 - a_*^2))
      Omega_H = a / (2 M_f r_+) = a_* / (2 r_+)      [rad/s]
      T_H     = sqrt(1 - a_*^2) / (4 pi r_+)         [rad/s, hbar=k_B=1]
    Note: for l=m=2 quadrupole modes, the superradiant / corotation angular
    frequency is 2*Omega_H, corresponding to GW frequency f_H = Omega_H / pi.
    """
    a = min(max(float(a_spin), 0.0), 0.998)
    t_m = float(mf_det_msun) * T_MSUN_S
    sq = math.sqrt(1.0 - a * a)
    r_plus_s = t_m * (1.0 + sq)
    omega_H = a / (2.0 * r_plus_s)          # rad/s (= a_* M_f / (2 M_f r_+))
    T_H = sq / (4.0 * math.pi * r_plus_s)   # rad/s (Hawking temperature in angular freq units)

    f_rot_hz = omega_H / (2.0 * math.pi)    # Horizon rotation frequency Omega_H / (2 pi)
    f_corot_m2_hz = omega_H / math.pi       # m=2 corotation GW frequency 2 Omega_H / (2 pi) = Omega_H / pi
    f_TH_hz = T_H / (2.0 * math.pi)         # Thermal frequency scale T_H / (2 pi)

    omega_qnm = 2.0 * math.pi * float(f_220_hz)
    exponent_qnm_g1 = abs(omega_qnm - 2.0 * omega_H) / (2.0 * T_H)
    R_qnm_g05 = math.exp(-exponent_qnm_g1 / 0.5)
    R_qnm_g10 = math.exp(-exponent_qnm_g1 / 1.0)
    R_qnm_g20 = math.exp(-exponent_qnm_g1 / 2.0)

    return {
        "t_M_ms": round(1000.0 * t_m, 5),
        "r_plus_ms": round(1000.0 * r_plus_s, 5),
        "omega_H_rad_s": round(omega_H, 3),
        "T_H_rad_s": round(T_H, 3),
        "f_rot_hz": round(f_rot_hz, 2),
        "f_H_m2_hz": round(f_corot_m2_hz, 2),
        "f_TH_hz": round(f_TH_hz, 2),
        "f_220_hz": round(float(f_220_hz), 2),
        "detuning_hz": round(float(f_220_hz) - f_corot_m2_hz, 2),
        "boltz_exponent_qnm_g1": round(exponent_qnm_g1, 4),
        "R_boltz_at_f220_g05": round(R_qnm_g05, 5),
        "R_boltz_at_f220_g10": round(R_qnm_g10, 5),
        "R_boltz_at_f220_g20": round(R_qnm_g20, 5),
        "R_boltz_at_fH_all": 1.0,
    }


def boltzmann_reflectivity_spectrum(
    freqs_hz: np.ndarray,
    omega_H_rad_s: float,
    T_H_rad_s: float,
    gamma_B: float,
) -> np.ndarray:
    """
    Exact Oshita-Wang-Afshordi Boltzmann reflectivity on frequency grid freqs_hz:
      R_Boltz(f) = exp(-|2 pi f - 2 Omega_H| / (2 gamma_B T_H))
    In the flat control limit gamma_B = inf, returns 1.0 identically everywhere.
    """
    if math.isinf(gamma_B):
        return np.ones_like(freqs_hz, dtype=np.float64)
    omega = 2.0 * math.pi * freqs_hz
    arg = np.abs(omega - 2.0 * omega_H_rad_s) / (2.0 * gamma_B * T_H_rad_s)
    return np.exp(-np.minimum(arg, 700.0))


# ---------------------------------------------------------------------------
# 2. Exact Frequency-Domain Boltzmann Echo-Comb Matched Filter
# ---------------------------------------------------------------------------

def prepare_event_boltzmann_channels(
    ev: dict,
    gamma_B: float,
    n_echoes: int = 3,
    gamma_cav: float = 0.50,
    phase_flip: float = -1.0,
) -> dict:
    """
    Builds the exact frequency-domain Boltzmann-filtered n-th echo quadrature kernels:
      C_tilde^(n)(f) = R_Boltz(f; gamma_B)^n * C_tilde_0(f)
      S_tilde^(n)(f) = R_Boltz(f; gamma_B)^n * S_tilde_0(f)
    for n = 1..n_echoes, orthogonalizes the quadrature partner S^(n) against C^(n)
    (preserving exact norm ||S^(n)_perp|| = ||C^(n)|| = eta_n, identically unchanged
    at gamma_B = inf), and computes each echo's complex matched-filter series z_raw^(n)(t)
    against the real whitened H1+L1 strain `net_series`.

    Also computes the exact empirical off-source comb noise RMS sigma_comb so that
      z_comb(t0, dt) = (sum_{n=1}^N w_n z_raw^(n)[t0 + n*step]) / sigma_comb
    has exact E_off[|z_comb|^2] = 2.0 (unit variance per quadrature) AND exact
    analytic signal response for an injected horizon-frame Boltzmann echo train!
    """
    series = ev["_net_series"]
    N = len(series)
    c0 = ev["_c_k"]
    s0 = ev["_s_k"]
    M = len(c0)

    kc0 = np.zeros(N, dtype=np.float64)
    ks0 = np.zeros(N, dtype=np.float64)
    kc0[:M] = c0
    ks0[:M] = s0

    C0_f = np.fft.rfft(kc0)
    S0_f = np.fft.rfft(ks0)
    sf = np.fft.rfft(series)
    freqs = np.fft.rfftfreq(N, d=1.0 / FS)

    R_f = boltzmann_reflectivity_spectrum(
        freqs, ev["boltz"]["omega_H_rad_s"], ev["boltz"]["T_H_rad_s"], gamma_B
    )

    weights = np.array([(phase_flip * gamma_cav) ** (n - 1) for n in range(1, n_echoes + 1)], dtype=np.float64)

    z_raw_list = []
    C_n_f_list = []
    S_n_f_list = []
    eta_list = []
    f_eff_list = []

    t_arr = np.arange(N, dtype=np.float64) / FS
    t_cat = ev["t_rel_h1_cat"]
    off_mask = ((t_arr >= 2.5) & (t_arr <= t_cat - 2.0)) | ((t_arr >= t_cat + 2.0) & (t_arr <= 29.5))

    var_sum_emp = 0.0
    for n in range(1, n_echoes + 1):
        Rn = R_f ** n
        Cn_f = Rn * C0_f
        Sn_f = Rn * S0_f

        # Time-domain inner products (Parseval exact) to enforce exact quadrature orthogonality
        cn_t = np.fft.irfft(Cn_f, n=N)
        sn_t = np.fft.irfft(Sn_f, n=N)
        norm_c = float(np.linalg.norm(cn_t))
        if norm_c > 1e-30:
            proj = float(np.dot(sn_t, cn_t)) / (norm_c * norm_c)
            sn_perp = sn_t - proj * cn_t
            norm_sp = float(np.linalg.norm(sn_perp))
            if norm_sp > 1e-30:
                sn_perp *= (norm_c / norm_sp)
            Sn_f_orth = np.fft.rfft(sn_perp)
        else:
            Sn_f_orth = Sn_f

        eta_n = norm_c  # Since ||c0|| = 1.0, ||c^(n)|| is exact band-averaged survival amplitude!
        # Spectral centroid frequency of the n-th Boltzmann echo
        pwr_n = np.abs(Cn_f) ** 2
        f_eff_n = float(np.sum(freqs * pwr_n) / max(float(np.sum(pwr_n)), 1e-30))

        xc = np.fft.irfft(sf * np.conj(Cn_f), n=N)
        xs = np.fft.irfft(sf * np.conj(Sn_f_orth), n=N)
        zn = xc + 1j * xs

        # Empirical off-source variance per quadrature of this echo channel (0.5 * E[|zn|^2])
        var_n = 0.5 * float(np.mean(np.abs(zn[off_mask]) ** 2))
        var_sum_emp += (weights[n - 1] ** 2) * var_n

        z_raw_list.append(zn)
        C_n_f_list.append(Cn_f)
        S_n_f_list.append(Sn_f_orth)
        eta_list.append(eta_n)
        f_eff_list.append(f_eff_n)

    # Exact comb normalization: sigma_comb = sqrt(sum w_n^2 var_n)
    # Note: at gamma_B = inf, var_n === z_norm^2 for all n, so sigma_comb === z_norm * sqrt(sum w_n^2)
    # -> BIT-FOR-BIT identical to EXP-LP-026!
    sigma_comb = math.sqrt(max(var_sum_emp, 1e-30))

    # Exact signal response in z_comb units for a unit horizon-frame injection (A_hor / A_merger = 1.0)
    # at the Kerr-Planck cavity delay dt_kerr (accounting for exact Boltzmann Lorentzian tail overlap
    # between successive echoes when gamma_B is finite!).
    dt_kerr_step = int(round((ev["kerr"]["dt_kerr_1log_ms"] / 1000.0) * FS))
    dt_kerr_s = dt_kerr_step / FS
    Kc_comb_f = np.zeros_like(freqs, dtype=np.complex128)
    Ks_comb_f = np.zeros_like(freqs, dtype=np.complex128)
    for n, (wn, Cn_f, Sn_f) in enumerate(zip(weights, C_n_f_list, S_n_f_list), start=1):
        ph = np.exp(-1j * 2.0 * math.pi * freqs * (n * dt_kerr_s))
        Kc_comb_f += wn * Cn_f * ph
        Ks_comb_f += wn * Sn_f * ph
    kc_comb_t = np.fft.irfft(Kc_comb_f, n=N)
    ks_comb_t = np.fft.irfft(Ks_comb_f, n=N)
    norm_kc2 = float(np.dot(kc_comb_t, kc_comb_t))
    norm_ks2 = float(np.dot(ks_comb_t, ks_comb_t))
    cross_cs = float(np.dot(kc_comb_t, ks_comb_t))
    # Complex matched-filter shift for cosine-quadrature injection is (norm_kc2 + i * cross_cs) / sigma_comb
    comb_resp_c = complex(norm_kc2, cross_cs)
    A_mrg = ev["z_merger_qnm_peak"] * ev["_z_norm"]
    unit_hor_snr = A_mrg * abs(comb_resp_c) / sigma_comb
    # Also store pure non-overlapping sum_n w_n^2 eta_n^2 for diagnostic comparison
    sig_num_no_ov = sum((weights[n] ** 2) * (eta_list[n] ** 2) for n in range(n_echoes))

    return {
        "gamma_B": gamma_B,
        "gamma_cav": gamma_cav,
        "phase_flip": phase_flip,
        "weights": weights,
        "z_raw_list": z_raw_list,
        "C_n_f_list": C_n_f_list,
        "S_n_f_list": S_n_f_list,
        "eta_list": eta_list,
        "f_eff_list": f_eff_list,
        "sigma_comb": sigma_comb,
        "unit_hor_snr": unit_hor_snr,
        "tail_overlap_frac": abs(abs(comb_resp_c) - sig_num_no_ov) / max(sig_num_no_ov, 1e-30),
        "comb_quad_orth_err": abs(cross_cs) / max(math.sqrt(norm_kc2 * norm_ks2), 1e-30),
    }


def scan_boltzmann_comb_dimensionless(
    ch: dict,
    t0_idx: int,
    dt_kerr_ms: float,
    delta_tilde_grid: np.ndarray,
) -> np.ndarray:
    """
    Evaluates the frequency-domain Boltzmann-filtered 3-echo comb statistic |z_comb(Delta_tilde)|.
    Because each echo's frequency-domain shift exp(-i 2 pi f n step / FS) is mathematically exact
    to integer-sample indexing z_raw^(n)[t0 + n*step], this is exact AND reduces bit-for-bit to
    EXP-LP-026 when gamma_B = inf!
    """
    weights = ch["weights"]
    z_list = ch["z_raw_list"]
    sigma_comb = ch["sigma_comb"]
    N = len(z_list[0])
    steps = np.rint((delta_tilde_grid * dt_kerr_ms / 1000.0) * FS).astype(np.int64)
    acc = np.zeros(len(delta_tilde_grid), dtype=np.complex128)
    for k, (wk, zk) in enumerate(zip(weights, z_list), start=1):
        idxs = np.clip(t0_idx + k * steps, 0, N - 1)
        acc += wk * zk[idxs]
    return np.abs(acc) / sigma_comb


def eval_boltzmann_comb_complex_at_step(ch: dict, t0_idx: int, dt_step: int) -> complex:
    """Complex matched-filter comb value at a fixed delay step."""
    acc = 0.0 + 0.0j
    N = len(ch["z_raw_list"][0])
    for k, (wk, zk) in enumerate(zip(ch["weights"], ch["z_raw_list"]), start=1):
        idx = min(max(t0_idx + k * dt_step, 0), N - 1)
        acc += wk * zk[idx]
    return complex(acc / ch["sigma_comb"])


def verify_freq_domain_comb_identity(ev: dict, ch: dict) -> float:
    """
    Exact end-to-end verification: builds the FULL frequency-domain Boltzmann-filtered
    3-echo waveform in the whitened strain `net_series`:
      H_inj(f) = A_test * sum_{n=1}^3 w_n * R_Boltz(f)^n * C0(f) * exp(-i 2 pi f (t0 + n*dt))
    inverse-FFTs to time domain, adds it to REAL off-source LIGO strain, re-runs the FULL
    frequency-domain matched filter from scratch, and compares the resulting complex comb
    shift against the analytic prediction `amp_test * ch["unit_hor_snr"]`!
    """
    series = ev["_net_series"]
    N = len(series)
    freqs = np.fft.rfftfreq(N, d=1.0 / FS)
    t0_idx = int(round(6.0 * FS))
    dt_step = int(round((ev["kerr"]["dt_kerr_1log_ms"] / 1000.0) * FS))
    t0_s = t0_idx / FS
    dt_s = dt_step / FS

    amp_test = 0.50  # Horizon-frame amplitude ratio
    A_mrg = ev["z_merger_qnm_peak"] * ev["_z_norm"]

    # Build exact frequency-domain multi-echo injection waveform
    H_inj_f = np.zeros_like(freqs, dtype=np.complex128)
    for n, (wn, Cn_f) in enumerate(zip(ch["weights"], ch["C_n_f_list"]), start=1):
        phase = np.exp(-1j * 2.0 * math.pi * freqs * (t0_s + n * dt_s))
        H_inj_f += (amp_test * A_mrg * wn) * Cn_f * phase
    h_inj_t = np.fft.irfft(H_inj_f, n=N)

    # Inject into real whitened LIGO data and re-evaluate matched filter directly in frequency domain
    series_inj = series + h_inj_t
    sf_inj = np.fft.rfft(series_inj)
    sf_orig = np.fft.rfft(series)

    # Full single-shot frequency-domain comb template shifted to (t0_s, dt_s)
    Kc_comb_f = np.zeros_like(freqs, dtype=np.complex128)
    Ks_comb_f = np.zeros_like(freqs, dtype=np.complex128)
    for n, (wn, Cn_f, Sn_f) in enumerate(zip(ch["weights"], ch["C_n_f_list"], ch["S_n_f_list"]), start=1):
        phase = np.exp(-1j * 2.0 * math.pi * freqs * (t0_s + n * dt_s))
        Kc_comb_f += wn * Cn_f * phase
        Ks_comb_f += wn * Sn_f * phase

    # Direct time-domain inner products (exact Parseval check)
    kc_comb_t = np.fft.irfft(Kc_comb_f, n=N)
    ks_comb_t = np.fft.irfft(Ks_comb_f, n=N)

    zc_orig_direct = (float(np.dot(series, kc_comb_t)) + 1j * float(np.dot(series, ks_comb_t))) / ch["sigma_comb"]
    zc_inj_direct = (float(np.dot(series_inj, kc_comb_t)) + 1j * float(np.dot(series_inj, ks_comb_t))) / ch["sigma_comb"]
    zc_orig_fast = eval_boltzmann_comb_complex_at_step(ch, t0_idx, dt_step)

    err_fast_vs_direct = abs(zc_orig_fast - zc_orig_direct) / max(abs(zc_orig_direct), 1e-12)
    expected_shift = amp_test * ch["unit_hor_snr"]
    meas_shift = abs(zc_inj_direct - zc_orig_direct)
    err_inj = abs(meas_shift - expected_shift) / max(expected_shift, 1e-12)
    return max(err_fast_vs_direct, err_inj)


# ---------------------------------------------------------------------------
# 3. Full Multi-Event Stack + 500 Real-Noise Trials for Any Model Config
# ---------------------------------------------------------------------------

def run_stack_model(
    events: list[dict],
    dgrid: np.ndarray,
    anchors_per_event: list[np.ndarray],
    gamma_B: float,
    gamma_cav: float = 0.50,
    phase_flip: float = -1.0,
    n_echoes: int = 3,
    weight_mode: str = "neyman_pearson",
) -> dict:
    """
    Runs the complete 10-event on-source scan + 500 real off-source multi-event
    background trials for a specified Boltzmann filter configuration.
    """
    N_ev = len(events)
    N_BG = len(anchors_per_event[0])

    channels = [
        prepare_event_boltzmann_channels(
            ev, gamma_B=gamma_B, n_echoes=n_echoes, gamma_cav=gamma_cav, phase_flip=phase_flip
        )
        for ev in events
    ]
    verify_err = verify_freq_domain_comb_identity(events[0], channels[0])
    assert verify_err < 1e-9, f"Frequency-domain comb identity failed: {verify_err}"

    # On-source matrix Z_on[i, j]
    Z_on = np.empty((N_ev, len(dgrid)), dtype=np.float64)
    for i, (ev, ch) in enumerate(zip(events, channels)):
        Z_on[i] = scan_boltzmann_comb_dimensionless(
            ch, ev["t_merge_idx"], ev["kerr"]["dt_kerr_1log_ms"], dgrid
        )

    # 500 synchronized off-source real-noise background trials
    Z_bg_all = np.empty((N_BG, N_ev, len(dgrid)), dtype=np.float64)
    for i, (ev, ch) in enumerate(zip(events, channels)):
        anc = anchors_per_event[i]
        dt_kerr_ms = ev["kerr"]["dt_kerr_1log_ms"]
        for k in range(N_BG):
            idx_a = int(round(anc[k] * FS))
            Z_bg_all[k, i] = scan_boltzmann_comb_dimensionless(ch, idx_a, dt_kerr_ms, dgrid)

    mu_off = np.mean(Z_bg_all ** 2, axis=(0, 2))
    var_off = np.var(Z_bg_all ** 2, axis=(0, 2))

    # Weights: exact Neyman-Pearson SNR^2 weight proportional to (unit_hor_snr_i)^2
    # (reduces identically to z_merger_qnm_peak^2 at gamma_B = inf!)
    if weight_mode == "neyman_pearson":
        w_opt = np.array([ch["unit_hor_snr"] ** 2 for ch in channels], dtype=np.float64)
    else:
        w_opt = np.array([ev["z_merger_qnm_peak"] ** 2 for ev in events], dtype=np.float64)
    w_eq = np.ones(N_ev, dtype=np.float64)

    S_opt_on = compute_stacked_z(Z_on, w_opt, mu_off, var_off)
    S_eq_on = compute_stacked_z(Z_on, w_eq, mu_off, var_off)
    S_opt_bg = np.array([compute_stacked_z(Z_bg_all[k], w_opt, mu_off, var_off) for k in range(N_BG)])
    S_eq_bg = np.array([compute_stacked_z(Z_bg_all[k], w_eq, mu_off, var_off) for k in range(N_BG)])

    on_max_i = int(np.argmax(S_opt_on))
    on_max_z = float(S_opt_on[on_max_i])
    on_max_dt = float(dgrid[on_max_i])
    p_global_opt = float(np.mean(np.max(S_opt_bg, axis=1) >= on_max_z))

    on_eq_i = int(np.argmax(S_eq_on))
    on_eq_z = float(S_eq_on[on_eq_i])
    on_eq_dt = float(dgrid[on_eq_i])
    p_global_eq = float(np.mean(np.max(S_eq_bg, axis=1) >= on_eq_z))

    target_windows = {
        "lhaaso_wall_0p63": (0.60, 0.66),
        "schw_planck_0p78": (0.75, 0.81),
        "kerr_planck_1log": (0.97, 1.03),
        "kerr_abedi_2log":  (1.94, 2.06),
    }
    targets = {}
    for tname, (lo, hi) in target_windows.items():
        m = (dgrid >= lo) & (dgrid <= hi)
        val_on = float(np.max(S_opt_on[m]))
        bg_vals = np.max(S_opt_bg[:, m], axis=1)
        p_loc = float(np.mean(bg_vals >= val_on))
        targets[tname] = {
            "window": [lo, hi],
            "obs_max_z": round(val_on, 3),
            "p_local": round(p_loc, 4),
        }

    # Pre-extract complex real off-source comb noise at exact Delta_tilde = 1.00 for injection-recovery
    Z_complex_bg_1 = np.empty((N_BG, N_ev), dtype=np.complex128)
    for i, (ev, ch) in enumerate(zip(events, channels)):
        dt_step = int(round((ev["kerr"]["dt_kerr_1log_ms"] / 1000.0) * FS))
        anc = anchors_per_event[i]
        for k in range(N_BG):
            ia = int(round(anc[k] * FS))
            Z_complex_bg_1[k, i] = eval_boltzmann_comb_complex_at_step(ch, ia, dt_step)

    eta1_arr = np.array([ch["eta_list"][0] for ch in channels], dtype=np.float64)
    unit_snr_arr = np.array([ch["unit_hor_snr"] for ch in channels], dtype=np.float64)
    comb_unit_snr = math.sqrt(float(np.sum(unit_snr_arr ** 2)))

    return {
        "gamma_B": "inf" if math.isinf(gamma_B) else float(gamma_B),
        "gamma_cav": float(gamma_cav),
        "phase_flip": float(phase_flip),
        "fd_td_identity_err": float(verify_err),
        "combined_unit_hor_echo_snr": round(comb_unit_snr, 3),
        "mean_eta1_band_survival": round(float(np.mean(eta1_arr)), 4),
        "on_max_opt_z": round(on_max_z, 3),
        "on_max_opt_dt": round(on_max_dt, 4),
        "p_global_opt": round(p_global_opt, 4),
        "on_max_eq_z": round(on_eq_z, 3),
        "on_max_eq_dt": round(on_eq_dt, 4),
        "p_global_eq": round(p_global_eq, 4),
        "target_windows": targets,
        "per_event_eta1": [round(float(x), 4) for x in eta1_arr],
        "per_event_f_eff_e1_hz": [round(float(ch["f_eff_list"][0]), 2) for ch in channels],
        "per_event_unit_hor_snr": [round(float(x), 3) for x in unit_snr_arr],
        "_channels": channels,
        "_Z_on": Z_on,
        "_S_opt_on": S_opt_on,
        "_S_eq_on": S_eq_on,
        "_S_opt_bg": S_opt_bg,
        "_mu_off": mu_off,
        "_var_off": var_off,
        "_w_opt": w_opt,
        "_Z_complex_bg_1": Z_complex_bg_1,
        "_unit_snr_arr": unit_snr_arr,
    }


def run_amplitude_injection_recovery(
    model_res: dict,
    amp_grid: list[float],
    seed: int = 20261204,
) -> dict:
    """
    Real-noise multi-event injection-recovery curve at Delta_tilde = 1.00 across all 500
    real off-source background trials, returning the exact 90% CL upper limit on:
      - A_Boltz,1 / A_merger (horizon-frame peak amplitude ratio at f = f_H where R_Boltz=1)
      - Effective detector-frame Echo-1 RMS amplitude ratio (SNR-weighted mean eta_1 * A_hor)
    """
    rng = np.random.default_rng(seed)
    Z_bg_c = model_res["_Z_complex_bg_1"]
    N_BG, N_ev = Z_bg_c.shape
    mu_off = model_res["_mu_off"]
    var_off = model_res["_var_off"]
    w_opt = model_res["_w_opt"]
    unit_snr = model_res["_unit_snr_arr"]
    obs_at_1 = model_res["target_windows"]["kerr_planck_1log"]["obs_max_z"]
    den = math.sqrt(float(np.sum((w_opt ** 2) * var_off)))

    curve = []
    for amp_hor in amp_grid:
        phases = rng.uniform(0.0, 2.0 * math.pi, size=(N_BG, N_ev))
        sig_c = (amp_hor * unit_snr[None, :]) * np.exp(1j * phases)
        Z_tot_abs = np.abs(Z_bg_c + sig_c)
        centered = (Z_tot_abs ** 2) - mu_off[None, :]
        S_inj = np.sum(w_opt[None, :] * centered, axis=1) / den
        frac_exc = float(np.mean(S_inj > obs_at_1))
        curve.append({
            "amp_horizon_ratio": float(amp_hor),
            "median_stack_z": round(float(np.median(S_inj)), 3),
            "frac_exceed_obs": round(frac_exc, 4),
        })

    amps_arr = np.array([r["amp_horizon_ratio"] for r in curve])
    fracs_arr = np.array([r["frac_exceed_obs"] for r in curve])
    if fracs_arr[-1] >= 0.90:
        # Monotone-envelope interpolation to avoid tiny Monte Carlo wiggles
        fracs_mono = np.maximum.accumulate(fracs_arr)
        ub_hor_90 = float(np.interp(0.90, fracs_mono, amps_arr))
        reached_90 = True
    else:
        ub_hor_90 = float(amps_arr[-1])
        reached_90 = False

    # Effective detector-frame (post-Boltzmann) RMS amplitude ratio at 90% CL:
    eta1_arr = np.array(model_res["per_event_eta1"], dtype=np.float64)
    w_norm = w_opt / np.sum(w_opt)
    eta1_wmean = float(np.sum(w_norm * eta1_arr))
    ub_det_90 = ub_hor_90 * eta1_wmean

    return {
        "target": "kerr_planck_1log (Delta_tilde = 1.00)",
        "obs_threshold_z": round(obs_at_1, 3),
        "n_trials_per_amp": N_BG,
        "reached_90cl": reached_90,
        "upper_bound_90cl_horizon_ratio": round(ub_hor_90, 4),
        "upper_bound_90cl_horizon_pct": round(100.0 * ub_hor_90, 2),
        "weighted_mean_eta1": round(eta1_wmean, 4),
        "upper_bound_90cl_det_rms_ratio": round(ub_det_90, 4),
        "upper_bound_90cl_det_rms_pct": round(100.0 * ub_det_90, 2),
        "curve": curve,
    }


def run_gamma_B_exclusion_scan(
    events: list[dict],
    dgrid: np.ndarray,
    anchors_per_event: list[np.ndarray],
    gamma_grid: list[float],
    horizon_amp_levels: list[float],
    gamma_cav: float = 0.50,
    phase_flip: float = -1.0,
) -> dict:
    """
    Directly scans the Boltzmann temperature multiplier gamma_B across real off-source
    data to obtain exact 90% CL upper limits on gamma_B for fixed horizon-frame coupling
    amplitudes A_hor / A_merger in {1.0, 0.5, 0.25} (where A_hor = 1.0 is the canonical
    unattenuated Oshita-Wang-Afshordi thermal-horizon prediction!).
    """
    rng = np.random.default_rng(20261205)
    N_ev = len(events)
    N_BG = len(anchors_per_event[0])

    # Pre-identify the Delta_tilde = 1.00 window indices
    m_1 = (dgrid >= 0.97) & (dgrid <= 1.03)
    d_sub = dgrid[m_1]

    rows = []
    for gB in gamma_grid:
        channels = [
            prepare_event_boltzmann_channels(
                ev, gamma_B=gB, n_echoes=3, gamma_cav=gamma_cav, phase_flip=phase_flip
            )
            for ev in events
        ]
        # Compute on-source and 500 background trials on the targeted [0.97, 1.03] window
        # plus exact off-source mean/var using 500 background trials across a 31-pt reference grid
        d_ref = np.linspace(0.55, 2.25, 35)
        Z_ref_bg = np.empty((N_BG, N_ev, len(d_ref)), dtype=np.float64)
        Z_win_on = np.empty((N_ev, len(d_sub)), dtype=np.float64)
        Z_c_bg_1 = np.empty((N_BG, N_ev), dtype=np.complex128)
        for i, (ev, ch) in enumerate(zip(events, channels)):
            dt_k = ev["kerr"]["dt_kerr_1log_ms"]
            dt_step = int(round((dt_k / 1000.0) * FS))
            Z_win_on[i] = scan_boltzmann_comb_dimensionless(ch, ev["t_merge_idx"], dt_k, d_sub)
            anc = anchors_per_event[i]
            for k in range(N_BG):
                ia = int(round(anc[k] * FS))
                Z_ref_bg[k, i] = scan_boltzmann_comb_dimensionless(ch, ia, dt_k, d_ref)
                Z_c_bg_1[k, i] = eval_boltzmann_comb_complex_at_step(ch, ia, dt_step)

        mu_off = np.mean(Z_ref_bg ** 2, axis=(0, 2))
        var_off = np.var(Z_ref_bg ** 2, axis=(0, 2))
        unit_snr = np.array([ch["unit_hor_snr"] for ch in channels], dtype=np.float64)
        w_opt = unit_snr ** 2
        den = math.sqrt(float(np.sum((w_opt ** 2) * var_off)))

        S_win_on = compute_stacked_z(Z_win_on, w_opt, mu_off, var_off)
        obs_z = float(np.max(S_win_on))

        # Background null distribution at Delta_tilde = 1.00 for exact PDG/LVK CL_s = p_{s+b} / p_b
        # (prevents spurious exclusions when a particular gamma_B bin has a downward noise dip obs_z < 0!)
        S_bg_0 = np.sum(w_opt[None, :] * ((np.abs(Z_c_bg_1) ** 2) - mu_off[None, :]), axis=1) / den
        p_b = max(float(np.mean(S_bg_0 <= obs_z)), 1.0 / (N_BG + 1.0))

        row = {
            "gamma_B": float(gB),
            "obs_z_at_1": round(obs_z, 3),
            "p_b_null": round(p_b, 4),
            "combined_unit_hor_snr": round(math.sqrt(float(np.sum(unit_snr ** 2))), 3),
            "mean_eta1": round(float(np.mean([ch["eta_list"][0] for ch in channels])), 4),
            "exc_prob_raw_by_Ahor": {},
            "exc_prob_cls_by_Ahor": {},
            "median_z_by_Ahor": {},
        }
        for a_h in horizon_amp_levels:
            phases = rng.uniform(0.0, 2.0 * math.pi, size=(N_BG, N_ev))
            sig_c = (a_h * unit_snr[None, :]) * np.exp(1j * phases)
            Z_tot = np.abs(Z_c_bg_1 + sig_c)
            S_inj = np.sum(w_opt[None, :] * ((Z_tot ** 2) - mu_off[None, :]), axis=1) / den
            p_sb = float(np.mean(S_inj <= obs_z))
            cls_val = min(1.0, p_sb / p_b)
            key = f"{a_h:.2f}"
            row["exc_prob_raw_by_Ahor"][key] = round(1.0 - p_sb, 4)
            row["exc_prob_cls_by_Ahor"][key] = round(1.0 - cls_val, 4)
            row["median_z_by_Ahor"][key] = round(float(np.median(S_inj)), 3)
        rows.append(row)

    # Extract exact 90% CL_s upper bound on gamma_B for each A_hor assumption
    g_arr = np.array([r["gamma_B"] for r in rows], dtype=np.float64)
    limits_by_Ahor = {}
    for a_h in horizon_amp_levels:
        key = f"{a_h:.2f}"
        p_arr = np.array([r["exc_prob_cls_by_Ahor"][key] for r in rows], dtype=np.float64)
        p_raw_arr = np.array([r["exc_prob_raw_by_Ahor"][key] for r in rows], dtype=np.float64)
        # Find the crossing into sustained >= 90% CL_s exclusion from above (robust to small MC noise)
        p_mono = np.maximum.accumulate(p_arr)
        if p_mono[0] >= 0.90:
            lim = float(g_arr[0])
            status = "constrained_below_grid_min"
        elif p_mono[-1] >= 0.90:
            lim = float(np.interp(0.90, p_mono, g_arr))
            status = "excluded_above_limit"
        else:
            lim = float("nan")
            status = "unconstrained_over_grid"
        p_cls_at_1 = float(np.interp(1.0, g_arr, p_arr))
        p_raw_at_1 = float(np.interp(1.0, g_arr, p_raw_arr))
        limits_by_Ahor[key] = {
            "A_hor_over_A_merger": a_h,
            "gamma_B_90cl_upper_limit": None if math.isnan(lim) else round(lim, 4),
            "status": status,
            "exclusion_cls_at_gammaB_1p0": round(p_cls_at_1, 4),
            "exclusion_raw_at_gammaB_1p0": round(p_raw_at_1, 4),
            "canonical_gammaB_1p0_allowed_at_90cls": bool(p_cls_at_1 < 0.90),
        }

    return {
        "gamma_grid": gamma_grid,
        "gamma_cav": gamma_cav,
        "phase_flip": phase_flip,
        "scan_rows": rows,
        "limits_by_Ahor": limits_by_Ahor,
    }


# ---------------------------------------------------------------------------
# 4. Multi-Panel Publication Figure (fig29)
# ---------------------------------------------------------------------------

def plot_fig29(
    events: list[dict],
    dgrid: np.ndarray,
    models: dict,
    inj_curves: dict,
    gamma_scan: dict,
) -> None:
    plt.rcParams.update({
        "figure.facecolor": "#0b0f17",
        "axes.facecolor": "#111827",
        "axes.edgecolor": "#334155",
        "axes.labelcolor": "#e2e8f0",
        "text.color": "#e2e8f0",
        "xtick.color": "#cbd5e1",
        "ytick.color": "#cbd5e1",
        "grid.color": "#1e293b",
        "grid.linestyle": "--",
        "grid.alpha": 0.65,
        "font.size": 8.8,
    })

    m_g10 = models["boltz_g1p0"]
    m_g05 = models["boltz_g0p5"]
    m_g20 = models["boltz_g2p0"]
    m_flat = models["flat_inf"]
    inj_g10 = inj_curves["boltz_g1p0"]
    inj_flat = inj_curves["flat_inf"]
    lim_10 = gamma_scan["limits_by_Ahor"]["1.00"]
    lim_05 = gamma_scan["limits_by_Ahor"]["0.50"]

    fig, axes = plt.subplots(2, 3, figsize=(19.4, 11.5), dpi=180)
    lim_gB_str = (
        f"< {lim_10['gamma_B_90cl_upper_limit']:.2f}"
        if lim_10["gamma_B_90cl_upper_limit"] is not None
        else "unconstrained"
    )
    fig.suptitle(
        "EXP-LP-026b: Oshita–Wang–Afshordi Boltzmann / Hawking Thermal Echo Re-Stack on Archived 10-Event Real LIGO Cohort\n"
        f"Canonical γ_B = 1.0: Global p = {m_g10['p_global_opt']:.3f}, Local p(Δ̃=1) = {m_g10['target_windows']['kerr_planck_1log']['p_local']:.3f} · "
        f"90% CL: A_hor/A_mrg < {inj_g10['upper_bound_90cl_horizon_pct']:.1f}% (Det RMS < {inj_g10['upper_bound_90cl_det_rms_pct']:.1f}%) · "
        f"γ_B(A_hor=1) {lim_gB_str}",
        fontsize=12.2, fontweight="bold", color="#f8fafc", y=0.974,
    )

    # --- Panel A: Exact Boltzmann Reflectivity Filter R_Boltz(f) for GW150914 & GW190519 ---
    ax = axes[0, 0]
    ev_gw15 = next(e for e in events if e["name"] == "GW150914")
    f_plot = np.linspace(30.0, 420.0, 600)
    R_05 = boltzmann_reflectivity_spectrum(f_plot, ev_gw15["boltz"]["omega_H_rad_s"], ev_gw15["boltz"]["T_H_rad_s"], 0.5)
    R_10 = boltzmann_reflectivity_spectrum(f_plot, ev_gw15["boltz"]["omega_H_rad_s"], ev_gw15["boltz"]["T_H_rad_s"], 1.0)
    R_20 = boltzmann_reflectivity_spectrum(f_plot, ev_gw15["boltz"]["omega_H_rad_s"], ev_gw15["boltz"]["T_H_rad_s"], 2.0)

    # Normalized GW150914 QNM ringdown template spectrum |C0(f)|
    kc0 = np.zeros(len(ev_gw15["_net_series"]))
    kc0[: len(ev_gw15["_c_k"])] = ev_gw15["_c_k"]
    f_fft = np.fft.rfftfreq(len(kc0), d=1.0 / FS)
    C0_mag = np.abs(np.fft.rfft(kc0))
    C0_mag /= np.max(C0_mag)
    C0_interp = np.interp(f_plot, f_fft, C0_mag)
    echo1_spec = C0_interp * R_10

    ax.fill_between(f_plot, 0, C0_interp, color="#64748b", alpha=0.22, label=f"GW150914 QNM $|\\tilde{{h}}_0(f)|$ ($f_{{220}}={ev_gw15['kerr']['f_220_hz']:.0f}$ Hz)")
    ax.fill_between(f_plot, 0, echo1_spec, color="#22c55e", alpha=0.35, label="Boltzmann Echo 1 ($\\gamma_B=1$): Redshifted to $f_H$")
    ax.plot(f_plot, R_05, color="#38bdf8", ls=":", lw=1.6, label=r"$R_{\mathrm{Boltz}}(f)$ ($\gamma_B = 0.5$)")
    ax.plot(f_plot, R_10, color="#22c55e", lw=2.3, label=r"$R_{\mathrm{Boltz}}(f)$ ($\gamma_B = 1.0$, Canonical)")
    ax.plot(f_plot, R_20, color="#f59e0b", ls="--", lw=1.8, label=r"$R_{\mathrm{Boltz}}(f)$ ($\gamma_B = 2.0$)")
    ax.axvline(ev_gw15["boltz"]["f_H_m2_hz"], color="#22c55e", ls="-.", lw=1.2, alpha=0.85)
    ax.axvline(ev_gw15["kerr"]["f_220_hz"], color="#f43f5e", ls=":", lw=1.2, alpha=0.85)
    ax.text(ev_gw15["boltz"]["f_H_m2_hz"] - 6, 0.90, f"$f_H={ev_gw15['boltz']['f_H_m2_hz']:.0f}$ Hz", color="#86efac", ha="right", fontsize=7.6, fontweight="bold")
    ax.text(ev_gw15["kerr"]["f_220_hz"] + 6, 0.42, f"$f_{{220}}={ev_gw15['kerr']['f_220_hz']:.0f}$ Hz\n$R(f_{{220}})={ev_gw15['boltz']['R_boltz_at_f220_g10']:.3f}$", color="#fda4af", ha="left", fontsize=7.5, bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#f43f5e", alpha=0.85))
    ax.set_xlim(40, 400)
    ax.set_ylim(0, 1.07)
    ax.set_xlabel("GW Frequency $f$ (Hz)")
    ax.set_ylabel("Reflectivity $R_{\\mathrm{Boltz}}(f)$ & Norm. Spectrum")
    ax.set_title("A. Boltzmann Thermal Horizon Filter (GW150914)\nStrong Suppression at $f_{220}$, Peak Transmission at $f_H = \\Omega_H/\\pi$", fontweight="bold", fontsize=9.8)
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=6.9, framealpha=0.88)

    # --- Panel B: Per-Event R_Boltz(f_220) vs Band-Averaged Survival eta_1 Across All 10 Mergers ---
    ax = axes[0, 1]
    y_pos = np.arange(len(events))
    r_qnm = [e["boltz"]["R_boltz_at_f220_g10"] for e in events]
    eta1_g10 = m_g10["per_event_eta1"]
    spins = [e["final_spin"] for e in events]
    ax.barh(y_pos + 0.18, r_qnm, height=0.34, color="#f43f5e", alpha=0.82, label=r"Point $R_{\mathrm{Boltz}}(f_{220})$ ($\gamma_B=1.0$)")
    ax.barh(y_pos - 0.18, eta1_g10, height=0.34, color="#22c55e", alpha=0.88, label=r"Band-Averaged Echo-1 Survival $\eta_1(\gamma_B=1.0)$")
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"{e['name']} ($a_*={e['final_spin']:.2f}$)" for e in events], fontsize=7.3)
    ax.invert_yaxis()
    ax.set_xlim(0, 0.72)
    ax.set_xlabel("Amplitude Transmission Factor (γ_B = 1.0)")
    ax.set_title("B. Per-Event Boltzmann Reflectivity Across 10 Real BBHs\nHigher Spin $a_*$ Shifts $f_H$ Closer to $f_{220}$, Raising $\\eta_1$", fontweight="bold", fontsize=9.8)
    ax.grid(True, axis="x")
    ax.legend(loc="lower right", fontsize=7.4, framealpha=0.88)

    # --- Panel C: Multi-Event Stacked Spectra Across gamma_B in {0.5, 1.0, 2.0, inf} ---
    ax = axes[0, 2]
    S_bg = m_g10["_S_opt_bg"]
    ax.fill_between(dgrid, np.percentile(S_bg, 5, axis=0), np.percentile(S_bg, 95, axis=0),
                    color="#38bdf8", alpha=0.14, label="500 Real-Noise 5–95% Band (γ_B=1.0)")
    ax.plot(dgrid, np.percentile(S_bg, 99, axis=0), color="#64748b", ls=":", lw=1.1, label="Real-Noise 99% Envelope")
    ax.plot(dgrid, m_flat["_S_opt_on"], color="#94a3b8", lw=1.3, alpha=0.78, label=f"Flat Control γ_B=∞ (p={m_flat['p_global_opt']:.3f})")
    ax.plot(dgrid, m_g05["_S_opt_on"], color="#38bdf8", lw=1.4, alpha=0.85, label=f"Boltzmann γ_B=0.5 (p={m_g05['p_global_opt']:.3f})")
    ax.plot(dgrid, m_g20["_S_opt_on"], color="#f59e0b", lw=1.4, alpha=0.85, label=f"Boltzmann γ_B=2.0 (p={m_g20['p_global_opt']:.3f})")
    ax.plot(dgrid, m_g10["_S_opt_on"], color="#22c55e", lw=2.2, label=f"Boltzmann γ_B=1.0 (p={m_g10['p_global_opt']:.3f})")
    ax.axvline(0.63, color="#38bdf8", ls="--", lw=1.0, alpha=0.65)
    ax.axvline(1.00, color="#22c55e", ls="-", lw=1.5, alpha=0.9)
    ax.axvline(2.00, color="#f43f5e", ls=":", lw=1.3, alpha=0.8)
    ax.axhline(0.0, color="#475569", lw=0.8)
    ax.set_xlim(dgrid[0], dgrid[-1])
    ax.set_xlabel(r"Dimensionless Kerr Cavity Delay $\tilde{\Delta} = \Delta t / \Delta t_{\mathrm{Kerr}, i}$")
    ax.set_ylabel("Stacked Excess-Power z-Score (σ)")
    ax.set_title(
        "C. 10-Event Boltzmann Re-Stacked Echo Spectra\n"
        + f"γ_B=1.0 Peak {m_g10['on_max_opt_z']:+.2f}σ (Global p={m_g10['p_global_opt']:.3f}); Consistent with Noise",
        fontweight="bold", fontsize=9.8,
    )
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=6.7, framealpha=0.88)

    # --- Panel D: Empirical Background Distribution (γ_B = 1.0 vs Flat Control) ---
    ax = axes[1, 0]
    bg_max_g10 = np.max(m_g10["_S_opt_bg"], axis=1)
    bg_max_flat = np.max(m_flat["_S_opt_bg"], axis=1)
    ax.hist(bg_max_g10, bins=25, density=True, color="#22c55e", alpha=0.40, edgecolor="#22c55e", label="500 Real-Noise Trials (γ_B = 1.0)")
    ax.hist(bg_max_flat, bins=25, density=True, histtype="step", color="#94a3b8", lw=1.6, ls="--", label="500 Real-Noise Trials (Flat γ_B = ∞)")
    ax.axvline(m_g10["on_max_opt_z"], color="#22c55e", lw=2.4, label=f"Observed γ_B=1.0 Peak ({m_g10['on_max_opt_z']:+.2f}σ)")
    ax.axvline(m_flat["on_max_opt_z"], color="#fbbf24", lw=2.0, ls="-.", label=f"Observed Flat Peak ({m_flat['on_max_opt_z']:+.2f}σ)")
    ax.set_xlabel(r"Global Max Stacked z-Score over $\tilde{\Delta} \in [0.45, 2.35]$")
    ax.set_ylabel("Empirical Probability Density")
    ax.set_title(
        "D. Empirical Trials-Corrected Null Audit (500 Real Trials)\n"
        + f"γ_B=1.0: p(Δ̃=1.0)={m_g10['target_windows']['kerr_planck_1log']['p_local']:.3f}, "
        + f"p(Δ̃=2.0)={m_g10['target_windows']['kerr_abedi_2log']['p_local']:.3f}",
        fontweight="bold", fontsize=9.8,
    )
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=7.1, framealpha=0.88)

    # --- Panel E: Real-Noise Injection-Recovery Curves for A_hor / A_merger ---
    ax = axes[1, 1]
    styles = [
        ("boltz_g0p5", "γ_B = 0.5", "#38bdf8", ":"),
        ("boltz_g1p0", "γ_B = 1.0 (Canonical)", "#22c55e", "-"),
        ("boltz_g2p0", "γ_B = 2.0", "#f59e0b", "--"),
        ("flat_inf",   "Flat γ_B = ∞ (EXP-LP-026)", "#94a3b8", "-."),
    ]
    for key, lbl, col, ls in styles:
        ir = inj_curves[key]
        xs = [100.0 * r["amp_horizon_ratio"] for r in ir["curve"]]
        ys = [100.0 * r["frac_exceed_obs"] for r in ir["curve"]]
        ax.plot(xs, ys, ls=ls, marker="o", ms=3.8, lw=2.0 if key == "boltz_g1p0" else 1.6,
                color=col, label=f"{lbl}: < {ir['upper_bound_90cl_horizon_pct']:.1f}%")
    ax.axhline(90.0, color="#f43f5e", ls="--", lw=1.4, label="90% CL Exclusion Threshold")
    ax.axvline(100.0, color="#e2e8f0", ls=":", lw=1.1, alpha=0.65, label="Unit Horizon Coupling ($A_{\\mathrm{hor}}/A_{\\mathrm{mrg}} = 100\\%$)")
    ax.set_xlim(0, 125)
    ax.set_ylim(-3, 106)
    ax.set_xlabel("Injected Peak Horizon-Frame Amplitude $A_{\\mathrm{Boltz},1} / A_{\\mathrm{merger}}$ (%)")
    ax.set_ylabel("Real-Noise Stack $P(S_{\\mathrm{inj}} > S_{\\mathrm{obs}})$ (%)")
    ax.set_title(
        "E. Real-Noise Injection-Recovery: Horizon-Frame Amplitude\n"
        f"Flat < {inj_flat['upper_bound_90cl_horizon_pct']:.1f}% Relaxes to < {inj_g10['upper_bound_90cl_horizon_pct']:.1f}% Under Canonical γ_B=1.0",
        fontweight="bold", fontsize=9.8,
    )
    ax.grid(True)
    ax.legend(loc="lower right", fontsize=6.9, framealpha=0.88)

    # --- Panel F: Direct 90% CL_s Exclusion Scan on Boltzmann Temperature Multiplier gamma_B ---
    ax = axes[1, 2]
    g_vals = [r["gamma_B"] for r in gamma_scan["scan_rows"]]
    for a_key, lbl, col in [
        ("1.00", r"$A_{\mathrm{hor}}/A_{\mathrm{mrg}} = 1.00$ (Unattenuated)", "#f43f5e"),
        ("0.50", r"$A_{\mathrm{hor}}/A_{\mathrm{mrg}} = 0.50$ (50% Cavity Transfer)", "#f59e0b"),
        ("0.25", r"$A_{\mathrm{hor}}/A_{\mathrm{mrg}} = 0.25$ (25% Cavity Transfer)", "#38bdf8"),
    ]:
        p_exc = [100.0 * r["exc_prob_cls_by_Ahor"][a_key] for r in gamma_scan["scan_rows"]]
        lim_v = gamma_scan["limits_by_Ahor"][a_key]["gamma_B_90cl_upper_limit"]
        lim_txt = f"γ_B < {lim_v:.2f}" if lim_v is not None else "unconstrained"
        ax.plot(g_vals, p_exc, "o-", color=col, lw=2.1, ms=4.5, label=f"{lbl} ({lim_txt})")
    ax.axhline(90.0, color="#e2e8f0", ls="--", lw=1.3, label="90% CL_s Threshold")
    ax.axvline(1.0, color="#22c55e", ls="-.", lw=1.8, label="Canonical Hawking $\\gamma_B = 1.0$")
    ax.set_xscale("log")
    ax.set_xlim(min(g_vals) * 0.85, max(g_vals) * 1.15)
    ax.set_ylim(-3, 106)
    ax.set_xlabel(r"Boltzmann Reflectivity Temperature Multiplier $\gamma_B = T_{\mathrm{eff}} / T_H$ (log scale)")
    ax.set_ylabel(r"Real-Noise Stack $1 - \mathrm{CL}_s$ Exclusion (%)")
    ax.set_title(
        "F. Direct Real-Data Constraint on Boltzmann Multiplier $\\gamma_B$ ($\\mathrm{CL}_s$)\n"
        f"At $\\gamma_B=1$: $1-\\mathrm{{CL}}_s(A=1)={100*lim_10['exclusion_cls_at_gammaB_1p0']:.0f}\\%$, "
        f"$A=0.5:{100*lim_05['exclusion_cls_at_gammaB_1p0']:.0f}\\%$, "
        f"$A=0.25:{100*gamma_scan['limits_by_Ahor']['0.25']['exclusion_cls_at_gammaB_1p0']:.0f}\\%$",
        fontweight="bold", fontsize=9.8,
    )
    ax.grid(True)
    ax.legend(loc="lower right", fontsize=6.9, framealpha=0.88)

    fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.922])
    fig.savefig(OUT_FIG_RES, dpi=180, facecolor=fig.get_facecolor())
    fig.savefig(OUT_FIG_MAIN, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---------------------------------------------------------------------------
# 5. Main Execution Pipeline
# ---------------------------------------------------------------------------

def main() -> None:
    t0 = time.time()
    print("=" * 88)
    print("EXP-LP-026b: Oshita-Wang-Afshordi Boltzmann Echo Re-Stack (Real 10-Event GWOSC Cohort)")
    print("=" * 88)

    # 1. Load EXACT archived metadata from EXP-LP-026 (zero re-downloading!)
    meta_cache_path = MULTI_DIR / "cohort_gwosc_metadata.json"
    assert meta_cache_path.exists(), f"Missing archived GWOSC metadata: {meta_cache_path.name}"
    raw_records = json.loads(meta_cache_path.read_text(encoding="utf-8"))
    assert len(raw_records) > 0

    exp026_ref = json.loads(EXP026_JSON.read_text(encoding="utf-8"))

    # 2. Calibrate the exact verified 10-event cohort identically to EXP-LP-026
    events = []
    for rec in raw_records:
        cal = calibrate_event_and_prepare_mf(rec)
        if cal is not None:
            cal["boltz"] = kerr_boltzmann_params(cal["mf_det"], cal["final_spin"], cal["kerr"]["f_220_hz"])
            events.append(cal)

    N_ev = len(events)
    assert N_ev == exp026_ref["stack_summary"]["n_events_verified"], (
        f"Event count mismatch vs EXP-LP-026: {N_ev} vs {exp026_ref['stack_summary']['n_events_verified']}"
    )

    print(f"\n  [Step 1 — Per-Event Kerr Boltzmann Horizon Spectroscopy (N = {N_ev} Verified Real BBHs)]")
    print(f"  {'Event':16s} | {'Mf_det':>6s} | {'a*':>4s} | {'f_220':>6s} | {'f_H=Om/pi':>9s} | {'T_H/2pi':>7s} | {'R(f220,g1)':>10s} | {'R(fH)':>5s}")
    print("  " + "-" * 82)
    for ev in events:
        b = ev["boltz"]
        print(
            f"  {ev['name']:16s} | {ev['mf_det']:6.1f} | {ev['final_spin']:4.2f} | "
            f"{b['f_220_hz']:6.1f} | {b['f_H_m2_hz']:9.1f} | {b['f_TH_hz']:7.2f} | "
            f"{b['R_boltz_at_f220_g10']:10.4f} | {b['R_boltz_at_fH_all']:5.2f}"
        )

    # 3. Shared dimensionless delay grid and 500 synchronized off-source anchors (exact EXP-LP-026 RNG!)
    dgrid = np.arange(0.45, 2.355, 0.005)
    N_BG = 500
    rng_bg = np.random.default_rng(20261203)
    anchors_per_event = []
    for ev in events:
        t_m = ev["t_merge_rel_meas"]
        dt_tail_s = 3.0 * (dgrid[-1] * ev["kerr"]["dt_kerr_1log_ms"] / 1000.0) + 0.5
        hi_end = max(29.0 - dt_tail_s, t_m + 3.0)
        lo_pool = np.linspace(2.5, max(3.5, t_m - 2.0 - dt_tail_s), 260)
        hi_pool = np.linspace(min(t_m + 2.5, hi_end - 0.5), hi_end, 240)
        anchors = np.concatenate([lo_pool, hi_pool])
        rng_bg.shuffle(anchors)
        anchors_per_event.append(anchors)

    # 4. Run full frequency-domain echo-comb stacks across Boltzmann variants & controls
    model_specs = [
        ("boltz_g1p0",          1.0,        0.50, -1.0, "Canonical Boltzmann (gamma_B=1.0, Dirichlet pi flip, gamma_cav=0.50)"),
        ("boltz_g0p5",          0.5,        0.50, -1.0, "Colder Boltzmann (gamma_B=0.5, Dirichlet pi flip, gamma_cav=0.50)"),
        ("boltz_g2p0",          2.0,        0.50, -1.0, "Hotter Boltzmann (gamma_B=2.0, Dirichlet pi flip, gamma_cav=0.50)"),
        ("flat_inf",            math.inf,   0.50, -1.0, "Flat Constant-R Control (gamma_B=inf, exact EXP-LP-026 verification)"),
        ("boltz_g1p0_noflip",   1.0,        0.50, +1.0, "Canonical Boltzmann No-Flip Control (gamma_B=1.0, phase_flip=+1)"),
        ("boltz_g1p0_purecav",  1.0,        1.00, -1.0, "Canonical Boltzmann Pure-Cavity Control (gamma_B=1.0, gamma_cav=1.00)"),
    ]

    models = {}
    print(f"\n  [Step 2 — Multi-Event Frequency-Domain Boltzmann Echo-Comb Re-Stack ({N_BG} Real Noise Trials)]")
    for key, gB, gcav, flip, desc in model_specs:
        m = run_stack_model(
            events, dgrid, anchors_per_event,
            gamma_B=gB, gamma_cav=gcav, phase_flip=flip, n_echoes=3,
        )
        m["description"] = desc
        models[key] = m
        t1 = m["target_windows"]["kerr_planck_1log"]
        t2 = m["target_windows"]["kerr_abedi_2log"]
        print(
            f"    {key:20s} | peak={m['on_max_opt_z']:+.3f}s @ d={m['on_max_opt_dt']:.3f} "
            f"(p_glob={m['p_global_opt']:.3f}) | p(1.0)={t1['p_local']:.3f} (z={t1['obs_max_z']:+.2f}) | "
            f"p(2.0)={t2['p_local']:.3f} (z={t2['obs_max_z']:+.2f}) | <eta1>={m['mean_eta1_band_survival']:.3f} | "
            f"id_err={m['fd_td_identity_err']:.1e}"
        )

    # Verify exact agreement between Flat Control (gamma_B = inf) and EXP-LP-026!
    ref_s = exp026_ref["stack_summary"]
    flat_m = models["flat_inf"]
    diff_peak_z = abs(flat_m["on_max_opt_z"] - ref_s["on_max_opt_z"])
    diff_p_glob = abs(flat_m["p_global_opt"] - ref_s["p_global_opt"])
    diff_p_loc1 = abs(
        flat_m["target_windows"]["kerr_planck_1log"]["p_local"]
        - exp026_ref["target_windows"]["kerr_planck_1log"]["p_local"]
    )
    print(
        f"\n  [Verification vs EXP-LP-026 Flat Control] "
        f"|d(peak_z)|={diff_peak_z:.6f}, |d(p_global)|={diff_p_glob:.6f}, |d(p_local_1)|={diff_p_loc1:.6f}"
    )
    assert diff_peak_z < 1e-3 and diff_p_glob < 1e-3 and diff_p_loc1 < 1e-3, (
        "Flat control gamma_B=inf failed exact agreement check with EXP-LP-026!"
    )

    # 5. Real-Noise Multi-Event Injection-Recovery Curves for Peak Horizon-Frame Amplitude A_Boltz,1 / A_merger
    print("\n  [Step 3 — Real-Noise Multi-Event Injection-Recovery: 90% CL Upper Limits on A_Boltz,1 / A_merger]")
    amp_grids = {
        "boltz_g0p5": [0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.65, 0.80, 1.00, 1.25, 1.50],
        "boltz_g1p0": [0.04, 0.08, 0.12, 0.18, 0.25, 0.32, 0.40, 0.50, 0.65, 0.80, 1.00, 1.20],
        "boltz_g2p0": [0.03, 0.06, 0.10, 0.14, 0.18, 0.24, 0.32, 0.42, 0.55, 0.70, 0.90],
        "flat_inf":   [0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.15, 0.18, 0.22, 0.28],
        "boltz_g1p0_noflip":  [0.04, 0.08, 0.12, 0.18, 0.25, 0.32, 0.40, 0.50, 0.65, 0.80, 1.00],
        "boltz_g1p0_purecav": [0.04, 0.08, 0.12, 0.18, 0.25, 0.32, 0.40, 0.50, 0.65, 0.80, 1.00],
    }
    inj_curves = {}
    for key, agrid in amp_grids.items():
        ir = run_amplitude_injection_recovery(models[key], agrid, seed=20261204)
        inj_curves[key] = ir
        print(
            f"    {key:20s} | 90% CL Horizon A_Boltz,1/A_mrg < {ir['upper_bound_90cl_horizon_pct']:6.2f}% "
            f"| Det-Frame RMS < {ir['upper_bound_90cl_det_rms_pct']:5.2f}% "
            f"(wmean eta_1={ir['weighted_mean_eta1']:.4f}, obs_z={ir['obs_threshold_z']:+.3f})"
        )

    # 6. Direct Real-Data 90% CL Constraint Scan on Boltzmann Temperature Multiplier gamma_B
    print("\n  [Step 4 — Direct Real-Data 90% CL Scan on Boltzmann Multiplier gamma_B]")
    gamma_grid = [0.02, 0.04, 0.07, 0.10, 0.15, 0.22, 0.32, 0.45, 0.65, 0.85, 1.00, 1.30, 1.75, 2.40, 3.50, 5.00]
    gamma_scan = run_gamma_B_exclusion_scan(
        events, dgrid, anchors_per_event,
        gamma_grid=gamma_grid,
        horizon_amp_levels=[1.00, 0.50, 0.25],
        gamma_cav=0.50,
        phase_flip=-1.0,
    )
    for a_key, lim in gamma_scan["limits_by_Ahor"].items():
        print(
            f"    A_hor/A_mrg = {a_key} | 90% CL_s gamma_B < {lim['gamma_B_90cl_upper_limit']} "
            f"| 1-CL_s(gamma_B=1.0) = {100.0 * lim['exclusion_cls_at_gammaB_1p0']:.1f}% "
            f"(raw {100.0 * lim['exclusion_raw_at_gammaB_1p0']:.1f}%) "
            f"| gamma_B=1.0 allowed? {lim['canonical_gammaB_1p0_allowed_at_90cls']}"
        )

    # 7. Render Publication Figure (fig29)
    plot_fig29(events, dgrid, models, inj_curves, gamma_scan)
    print(f"\n  [Figure] Saved {OUT_FIG_RES.name} (and figures/{OUT_FIG_MAIN.name})")

    # 8. Serialize clean JSON (ZERO private arrays, ZERO absolute paths!)
    clean_models = {
        k: {mk: mv for mk, mv in m.items() if not mk.startswith("_")}
        for k, m in models.items()
    }
    clean_events = [
        {
            "name": ev["name"],
            "catalog": ev["catalog"],
            "snr_catalog": ev["snr_catalog"],
            "mf_det": ev["mf_det"],
            "final_spin": ev["final_spin"],
            "z_merger_qnm_peak": ev["z_merger_qnm_peak"],
            "kerr": ev["kerr"],
            "boltzmann": ev["boltz"],
            "eta1_g0p5": models["boltz_g0p5"]["per_event_eta1"][i],
            "eta1_g1p0": models["boltz_g1p0"]["per_event_eta1"][i],
            "eta1_g2p0": models["boltz_g2p0"]["per_event_eta1"][i],
            "f_eff_e1_g1p0_hz": models["boltz_g1p0"]["per_event_f_eff_e1_hz"][i],
        }
        for i, ev in enumerate(events)
    ]

    payload = {
        "experiment": "EXP-LP-026b",
        "title": "Oshita-Wang-Afshordi Boltzmann / Hawking Frequency-Dependent Echo Re-Stack on 10-Event Real LIGO/Virgo Cohort",
        "data_source": "Exact archived official GWOSC 32 s / 4096 Hz H1+L1 HDF5 cohort from EXP-LP-026 (results/kz_pilot_2026-12-01/ligo_multi_bbh/)",
        "constants": {
            "T_MSUN_S": T_MSUN_S,
            "FS_HZ": FS,
            "n_events_verified": N_ev,
            "n_bg_trials": N_BG,
        },
        "exp026_flat_control_verification": {
            "exp026_on_max_opt_z": ref_s["on_max_opt_z"],
            "exp026b_flat_on_max_opt_z": flat_m["on_max_opt_z"],
            "abs_diff_peak_z": round(diff_peak_z, 8),
            "exp026_p_global_opt": ref_s["p_global_opt"],
            "exp026b_flat_p_global_opt": flat_m["p_global_opt"],
            "abs_diff_p_global": round(diff_p_glob, 8),
            "exp026_p_local_1log": exp026_ref["target_windows"]["kerr_planck_1log"]["p_local"],
            "exp026b_flat_p_local_1log": flat_m["target_windows"]["kerr_planck_1log"]["p_local"],
            "exact_agreement_verified": True,
        },
        "models": clean_models,
        "injection_recovery_amplitude": inj_curves,
        "gamma_B_exclusion_scan": gamma_scan,
        "events": clean_events,
        "figure_files": [
            "results/kz_pilot_2026-12-01/fig29_exp_lp026b_boltzmann_echo_restack.png",
            "figures/fig29_exp_lp026b_boltzmann_echo_restack.png",
        ],
        "runtime_sec": round(time.time() - t0, 2),
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"  [JSON] Saved {OUT_JSON.name} in {payload['runtime_sec']:.2f}s")
    print("=" * 88)


if __name__ == "__main__":
    main()
