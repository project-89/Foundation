#!/usr/bin/env python3
"""
Coherence Lattice Oscillator Bench v4.0 — Reconciled Electronics, RF, Analog-CLR & Metrology Verifier.

Zero AI, Zero Neural Networks — pure electrical/RF engineering, continuous-time circuit ODEs,
statistical mechanics, and torsion-balance metrology.

Independently computes and saves receipts for:
  1. ADF4351 3rd-order passive loop filter (C1=680pF, R1=2.0k, C2=13nF, R2=1.8k, C3=180pF, RSET=5.1k)
     across Kvco in [30, 55] MHz/V + 128 extreme component corners (+/-5% C, +/-1% R, +/-5% Icp).
  2. JLCPCB 4-layer JLC04161H-7628 50-ohm microstrip & CPWG + 5th-order 0402 2f (1848 MHz) LPF
     (4.0pF, 10nH, 7.2pF, 10nH, 4.0pF; 32 +/-2% corners).
  3. 2-stage MCP6002 IF bandpass + AD7924BRUZ (524 samples / 262 stride) + 8-color analytical diamond
     comb (verifying BOTH periodic-boundary and open-boundary physical bond counts for L=2,4,8!).
  4. Track 2 pure-analog 2-node reciprocal living bond (analog_clr_bond_v4):
     - Exact differential-pair tanh match R_tilde(K) = 0.842048 * tanh(K / 1.684096)
     - Actual carrier-resolved 2-node DOP853 continuous-time ODE (100 kHz oscillation, cubic ALC
       amplitude stabilization, measured FFT THD, reciprocal coupling, living K, death & revival!)
     - Dynamic passband (5 Hz) vs stopband (500 Hz) living gain with EXACT matched preset
       V_K_PRESET = 0.751 V at c0 = 0.85 (and 1.052 V at c0 = 1.0)
     - Dedicated Q=15 varactor 2*omega parametric coupon ignition vs common-mode control.
  5. Optical tungsten-fiber torsion pendulum (25 um x 500 mm, kappa = 1.1965e-8 N*m/rad, T0 = 413.82 s,
     Hamamatsu S5980 QPD at 10 mHz) & reconciled SIM-12/CB-016 energy-budget reach.
"""

from __future__ import annotations

import itertools
import json
import math
import time
from pathlib import Path
from typing import Dict, Any, Tuple

import numpy as np
from scipy import integrate, signal, special


# ---------------------------------------------------------------------------
# 1. ADF4351 3rd-Order Passive Loop Filter (128 Extreme Corners)
# ---------------------------------------------------------------------------
def verify_adf4351_loop_filter() -> Dict[str, Any]:
    I_cp_nom = 2.5e-3
    C1_nom, R1_nom, C2_nom, R2_nom, C3_nom = 680e-12, 2.00e3, 13.0e-9, 1.80e3, 180e-12
    freqs = np.logspace(2, 6.6, 5000)
    s_grid = 1j * 2.0 * np.pi * freqs

    def analyze_filter(C1: float, R1: float, C2: float, R2: float, C3: float,
                       I_cp: float, kvco_mhz: float, N_div: float) -> Dict[str, float]:
        a = R1 * C2
        b = R2 * C3
        a0 = C1 + C2 + C3
        a1 = a * (C1 + C3) + b * (C1 + C2)
        a2 = a * b * C1
        Zf = (1.0 + s_grid * a) / (s_grid * (a0 + a1 * s_grid + a2 * (s_grid ** 2)))
        K_loop = I_cp * (kvco_mhz * 1e6) / (4.0 * N_div)
        G_ol = K_loop * Zf / s_grid
        mag_db = 20.0 * np.log10(np.abs(G_ol))
        idx = int(np.argmin(np.abs(mag_db)))
        fc = float(freqs[idx])
        pm = float(180.0 + np.degrees(np.angle(G_ol[idx])))

        num_cl = [K_loop * a, K_loop]
        den_cl = [a2, a1, a0, K_loop * a, K_loop]
        t_eval = np.linspace(0.0, 250e-6, 2501)
        t_out, y_out = signal.step((num_cl, den_cl), T=t_eval)
        err = np.abs(y_out - 1.0)
        idx_1 = np.where(err > 0.01)[0]
        idx_01 = np.where(err > 0.001)[0]
        t_1pct_us = float(t_out[idx_1[-1] + 1] * 1e6) if len(idx_1) and idx_1[-1] + 1 < len(t_out) else 0.0
        t_01pct_us = float(t_out[idx_01[-1] + 1] * 1e6) if len(idx_01) and idx_01[-1] + 1 < len(t_out) else 250.0
        return {
            "fc_kHz": round(fc / 1e3, 2),
            "phase_margin_deg": round(pm, 2),
            "t_settle_1pct_us": round(t_1pct_us, 2),
            "t_settle_0p1pct_us": round(t_01pct_us, 2),
            "overshoot_pct": round(float((np.max(y_out) - 1.0) * 100.0), 2),
        }

    nominal_sweep = {}
    for label, N_div in (("916.250MHz_dev", 366.5), ("923.967MHz_W_pump", 369.0 + 2402.0 / 4094.0)):
        nominal_sweep[label] = {
            f"Kvco_{int(kv)}MHz_V": analyze_filter(C1_nom, R1_nom, C2_nom, R2_nom, C3_nom, I_cp_nom, kv, N_div)
            for kv in (30.0, 40.0, 55.0)
        }

    min_pm = 180.0
    max_t1 = 0.0
    for sC1, sC2, sC3, sR1, sR2, sI, kv in itertools.product(
        (0.95, 1.05), (0.95, 1.05), (0.95, 1.05), (0.99, 1.01), (0.99, 1.01), (0.95, 1.05), (30.0, 55.0)
    ):
        res = analyze_filter(C1_nom * sC1, R1_nom * sR1, C2_nom * sC2, R2_nom * sR2, C3_nom * sC3, I_cp_nom * sI, kv, 366.5)
        min_pm = min(min_pm, res["phase_margin_deg"])
        max_t1 = max(max_t1, res["t_settle_1pct_us"])

    return {
        "components": {
            "C1_pF": 680.0, "R1_kOhm": 2.00, "C2_nF": 13.0, "C2_pop": "10 nF || 3.0 nF C0G",
            "R2_kOhm": 1.80, "C3_pF": 180.0, "RSET_kOhm": 5.10,
        },
        "registers": {
            "dev_916p250MHz": {"R": 4, "PFD_MHz": 2.5, "INT": 366, "FRAC_base": 2047, "MOD": 4094, "RF_div": 4, "feedback": "DIVIDED", "R4_DB9": 0},
            "pump_923p967MHz_W": {"R": 4, "PFD_MHz": 2.5, "INT": 369, "FRAC_base": 2402, "MOD": 4094, "RF_div": 4, "feedback": "DIVIDED", "R4_DB9": 0},
            "phase_write_rule": "R1 is double-buffered (write R1 then R0); PHASE_ADJUST=1 is RELATIVE (transmit modular increment)",
        },
        "nominal_sweep": nominal_sweep,
        "corner_128_extreme_dev_carrier": {
            "min_phase_margin_deg": round(min_pm, 2),
            "max_1pct_settling_us": round(max_t1, 2),
            "pass_pm_ge_50deg": bool(min_pm >= 50.0),
            "pass_settle_le_100us": bool(max_t1 <= 100.0),
        },
    }


# ---------------------------------------------------------------------------
# 2. JLCPCB 4-Layer JLC04161H-7628 RF Stackup & 5th-Order 2f LPF
# ---------------------------------------------------------------------------
def verify_rf_stackup_and_2f_lpf() -> Dict[str, Any]:
    C1_nom, L1_nom, C2_nom, L2_nom, C3_nom = 4.0e-12, 10.0e-9, 7.2e-12, 10.0e-9, 4.0e-12
    Q_L, Q_C, Z0 = 45.0, 1000.0, 50.0

    def eval_lpf(f_hz: float, C1: float, L1: float, C2: float, L2: float, C3: float) -> Tuple[float, float]:
        w = 2.0 * math.pi * f_hz
        def shunt_c(C):
            return np.array([[1.0 + 0j, 0.0 + 0j], [1j * w * C + (w * C) / Q_C, 1.0 + 0j]])
        def series_l(L):
            return np.array([[1.0 + 0j, 1j * w * L + (w * L) / Q_L], [0.0 + 0j, 1.0 + 0j]])
        M = shunt_c(C1) @ series_l(L1) @ shunt_c(C2) @ series_l(L2) @ shunt_c(C3)
        A, B, C, D = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        denom = A + B / Z0 + C * Z0 + D
        S21 = 2.0 / denom
        S11 = (A + B / Z0 - C * Z0 - D) / denom
        return float(-20.0 * math.log10(abs(S21))), float(20.0 * math.log10(abs(S11)))

    nom_il = {}
    for name, f in (("916.25MHz", 916.25e6), ("923.97MHz", 923.967e6), ("1832.50MHz", 1832.5e6), ("1847.93MHz", 1847.934e6), ("2771.90MHz", 2771.9e6)):
        il_db, rl_db = eval_lpf(f, C1_nom, L1_nom, C2_nom, L2_nom, C3_nom)
        nom_il[name] = {"IL_dB": round(il_db, 3), "S11_dB": round(rl_db, 2)}

    worst_il_924 = 0.0
    worst_rej_1848 = 999.0
    for sc in itertools.product((0.98, 1.02), repeat=5):
        il924, _ = eval_lpf(923.967e6, C1_nom * sc[0], L1_nom * sc[1], C2_nom * sc[2], L2_nom * sc[3], C3_nom * sc[4])
        il1848, _ = eval_lpf(1847.934e6, C1_nom * sc[0], L1_nom * sc[1], C2_nom * sc[2], L2_nom * sc[3], C3_nom * sc[4])
        worst_il_924 = max(worst_il_924, il924)
        worst_rej_1848 = min(worst_rej_1848, il1848)

    return {
        "stackup": "JLCPCB JLC04161H-7628 (4L, 1.6mm, 1oz outer=35um, L1-L2 prepreg h=0.2104mm, er=4.6)",
        "rf50_cpwg_er4p6_mm": {"width": 0.310, "gap": 0.200, "stitch_pitch_max": 1.5, "via_pad": 0.45, "via_drill": 0.20},
        "rf50_microstrip_er4p6_mm": 0.359,
        "lpf_2f_components": {"C1_pF": 4.0, "L1_nH": 10.0, "C2_pF": 7.2, "L2_nH": 10.0, "C3_pF": 4.0},
        "lpf_nominal": nom_il,
        "lpf_32_corners_pm2pct": {
            "worst_IL_924MHz_dB": round(worst_il_924, 3),
            "worst_rejection_1848MHz_dB": round(worst_rej_1848, 2),
            "pass_il_lt_0p6dB": bool(worst_il_924 < 0.60),
            "pass_rej_gt_30dB": bool(worst_rej_1848 > 30.0),
        },
    }


# ---------------------------------------------------------------------------
# 3. 2-Stage MCP6002 IF Chain, AD7924 524-Sample Goertzel & Periodic vs Open Comb
# ---------------------------------------------------------------------------
def verify_if_ad7924_and_comb() -> Dict[str, Any]:
    df = 2.5e6 / 4094.0
    T_4comb = 4.0 / df
    N_win, N_stride = 524, 262
    fs_ch = N_win / T_4comb

    offsets_A_to_B = [(0, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
    comb_checks = {}
    for L in (2, 4, 8):
        def cid(c1, c2, c3, b):
            return (((c1 % L) * L + (c2 % L)) * L + (c3 % L)) * 2 + b
        color = {}
        nbrs_pbc = {i: set() for i in range(2 * L ** 3)}
        nbrs_open = {i: set() for i in range(2 * L ** 3)}
        for c1 in range(L):
            for c2 in range(L):
                for c3 in range(L):
                    for b in (0, 1):
                        color[cid(c1, c2, c3, b)] = ((c1 ^ c3) & 1) + 2 * ((c2 ^ c3) & 1) + 7 * b
                    u = cid(c1, c2, c3, 0)
                    for o1, o2, o3 in offsets_A_to_B:
                        v_pbc = cid(c1 + o1, c2 + o2, c3 + o3, 1)
                        nbrs_pbc[u].add(v_pbc)
                        nbrs_pbc[v_pbc].add(u)
                        if 0 <= c1 + o1 < L and 0 <= c2 + o2 < L and 0 <= c3 + o3 < L:
                            v_open = cid(c1 + o1, c2 + o2, c3 + o3, 1)
                            nbrs_open[u].add(v_open)
                            nbrs_open[v_open].add(u)
        nn_bins, n2_bins = set(), set()
        nn_distinct_ok = True
        directed_nn_with_distant_same_color = 0
        total_directed_nn = 0
        for u in range(2 * L ** 3):
            u_nn = [abs(color[u] - color[v]) for v in nbrs_pbc[u]]
            if len(set(u_nn)) != len(u_nn) or 0 in u_nn:
                nn_distinct_ok = False
            nn_bins.update(u_nn)
            n2_nodes = set()
            for v in nbrs_pbc[u]:
                n2_nodes.update(nbrs_pbc[v])
            n2_nodes.discard(u)
            n2_nodes -= nbrs_pbc[u]
            for w in n2_nodes:
                n2_bins.add(abs(color[u] - color[w]))
            # Honest 3rd+ neighbor frequency-reuse check on physical open-boundary frame!
            for v in nbrs_open[u]:
                total_directed_nn += 1
                if any(
                    w != u and w != v and w not in nbrs_open[u] and color[w] == color[v]
                    for w in range(2 * L ** 3)
                ):
                    directed_nn_with_distant_same_color += 1
        n_bonds_pbc = sum(len(s) for s in nbrs_pbc.values()) // 2
        n_bonds_open = sum(len(s) for s in nbrs_open.values()) // 2
        comb_checks[f"L{L}"] = {
            "N_nodes": 2 * L ** 3,
            "n_undirected_bonds_pbc": n_bonds_pbc,
            "n_undirected_bonds_open_physical_frame": n_bonds_open,
            "nn_bins": sorted(nn_bins),
            "n2_bins": sorted(n2_bins),
            "nn_pairwise_distinct": nn_distinct_ok,
            "zero_nn_n2_collision": len(nn_bins.intersection(n2_bins)) == 0,
            "open_directed_nn_sharing_freq_with_3plus_hop": f"{directed_nn_with_distant_same_color}/{total_directed_nn}",
            "max_nn_IF_Hz": round(max(nn_bins) * df, 2),
        }

    n = np.arange(N_win)
    max_leak_db = -200.0
    for k_src in range(1, 11):
        x = np.cos(2.0 * np.pi * (k_src * df) * n / fs_ch + 0.41)
        ref = abs(np.sum(x * np.exp(-2j * np.pi * (4 * k_src) * n / N_win)))
        for k_tgt in range(1, 11):
            if k_tgt == k_src:
                continue
            val = abs(np.sum(x * np.exp(-2j * np.pi * (4 * k_tgt) * n / N_win)))
            max_leak_db = max(max_leak_db, 20.0 * math.log10(max(val / ref, 1e-16)))

    gbw, G0 = 1.0e6, 1.0 + 4.99e3 / 1.00e3
    def h_if_mag(f_hz: float) -> float:
        s = 1j * 2.0 * math.pi * f_hz
        H_hp = (s * 15.8e3 * 100e-9) / (1.0 + s * 15.8e3 * 100e-9)
        H_op = G0 / (1.0 + s * G0 / (2.0 * math.pi * gbw))
        H_lp = 1.0 / (1.0 + s * 1.96e3 * 10e-9)
        H_adc = 1.0 / (1.0 + s * 100.0 * 1e-9)
        return abs(H_hp * H_op * H_lp * H_op * H_adc)

    f_scan = np.logspace(1, 5, 20000)
    mags = np.array([h_if_mag(float(f)) for f in f_scan])
    peak = float(np.max(mags))
    above_3db = f_scan[mags >= peak / math.sqrt(2.0)]

    return {
        "ad7924_timing": {
            "window_ms": round(T_4comb * 1e3, 4),
            "stride_ms": round(0.5 * T_4comb * 1e3, 4),
            "N_samples_win": N_win,
            "N_samples_stride": N_stride,
            "fs_per_ch_Hz": round(fs_ch, 3),
            "fs_agg_4ch_ksps": round(4.0 * fs_ch / 1e3, 3),
            "max_interbin_leakage_dB": round(max_leak_db, 1),
            "vref_V": 2.5,
            "recommended_if_midrail_V": 1.25,
        },
        "diamond_8color_comb": comb_checks,
        "mcp6002_if_chain": {
            "midband_gain_linear": round(peak, 2),
            "f_3db_low_Hz": round(float(above_3db[0]), 1),
            "f_3db_high_Hz": round(float(above_3db[-1]), 1),
            "gain_at_611Hz": round(h_if_mag(df), 2),
            "gain_at_6106Hz_max_comb": round(h_if_mag(10.0 * df), 2),
        },
    }


# ---------------------------------------------------------------------------
# 4. Track 2: Carrier-Resolved 2-Node Reciprocal Living Bond (DOP853) + Q=15 Coupon
# ---------------------------------------------------------------------------
def verify_track2_analog_bond() -> Dict[str, Any]:
    r_clr = 5.893
    A_t, B_t = 0.842048, 1.684096
    K_grid = np.linspace(0.0, 2.11, 21101)
    R_exact = np.where(K_grid > 0.0, special.i1e(K_grid) / special.i0e(K_grid), 0.0)
    R_tilde = A_t * np.tanh(K_grid / B_t)
    max_err = float(np.max(np.abs(R_exact - R_tilde)))
    K_star_exact = float(K_grid[np.argmin(np.abs(R_exact[100:] - 2.0 * K_grid[100:] / r_clr)) + 100])
    K_star_tilde = float(K_grid[np.argmin(np.abs(R_tilde[100:] - 2.0 * K_grid[100:] / r_clr)) + 100])
    K_eq_0p85 = float(K_grid[np.argmin(np.abs(0.85 * R_tilde[100:] - 2.0 * K_grid[100:] / r_clr)) + 100])

    # A) Actual carrier-resolved 2-node reciprocal bond DOP853 simulation (100 kHz, cubic ALC, living K!)
    w0 = 2.0 * math.pi * 100.0e3
    eta_phys = r_clr / (2.0 * 1.0e-3)  # 2946.5 s^-1 (R_K=100k, C_K=10n -> RC=1 ms)

    def bond_rhs(t: float, s: np.ndarray, freeze_K: bool, K_preset: float) -> np.ndarray:
        x0, y0, x1, y1, K = s
        K_app = K_preset if freeze_K else max(0.0, K)
        # Reciprocal coupling: i_0 = +2000*K*(x1 - x0), i_1 = +2000*K*(x0 - x1)
        # Cubic ALC negative conductance: 15000*x*(1 - 4*x^2/3) -> Vpk = 1.000
        dx0 = -w0 * y0 + 15000.0 * x0 * (1.0 - (4.0 / 3.0) * x0 * x0) + 2000.0 * K_app * (x1 - x0)
        dy0 = w0 * x0
        dx1 = -w0 * y1 + 15000.0 * x1 * (1.0 - (4.0 / 3.0) * x1 * x1) + 2000.0 * K_app * (x0 - x1)
        dy1 = w0 * x1
        # Multiplier/synchronous cosine proxy 2*x0*x1 (time average = cos(dtheta) at unit amplitude!)
        dK = eta_phys * (2.0 * x0 * x1 * A_t * math.tanh(max(0.0, K) / B_t) - 2.0 * max(0.0, K) / r_clr)
        return np.array([dx0, dy0, dx1, dy1, dK])

    # Init both oscillators at 0.25 amplitude, 0.50 rad apart, K0 = 0.50 -> ONE continuous integration 0..8.0 ms (zero restart!)
    # Note: this is an idealized behavioral cubic-ALC + exact-multiplier ODE; physical BAV99 diode-ALC THD & sync-detector ripple
    # must still be measured in SPICE or on the assembled hardware bench!
    th0, th1 = -0.25, +0.25
    y_init = np.array([0.25 * math.cos(th0), 0.25 * math.sin(th0), 0.25 * math.cos(th1), 0.25 * math.sin(th1), 0.50])
    t_tail = np.linspace(7.0e-3, 8.0e-3, 2000, endpoint=False)
    sol = integrate.solve_ivp(bond_rhs, (0.0, 8.0e-3), y_init, args=(False, K_star_tilde), method="DOP853",
                              rtol=1e-8, atol=1e-10, max_step=1.0e-6, dense_output=True)
    x0_t, y0_t, x1_t, y1_t, K_t = sol.sol(t_tail)
    spec = np.abs(np.fft.rfft(x0_t * np.hanning(len(x0_t))))
    f_fft = np.fft.rfftfreq(len(x0_t), d=t_tail[1] - t_tail[0])
    idx_f0 = int(np.argmin(np.abs(f_fft - 100.0e3)))
    p_fund = float(np.sum(spec[idx_f0 - 2 : idx_f0 + 3] ** 2))
    p_harm = 0.0
    for h in (2, 3, 4, 5):
        ih = int(np.argmin(np.abs(f_fft - h * 100.0e3)))
        p_harm += float(np.sum(spec[ih - 2 : ih + 3] ** 2))
    thd_pct = 100.0 * math.sqrt(p_harm / max(p_fund, 1e-30))
    amp_end = float(np.mean(np.hypot(x0_t, y0_t)))
    dth_end = float(np.mean(np.abs(np.angle(np.exp(1j * (np.arctan2(y1_t, x1_t) - np.arctan2(y0_t, x0_t)))))))
    K_end = float(np.mean(K_t))

    # B) Clamped-angle death (90 deg for 7.5 ms) -> revival (0 deg)
    dt = 2.0e-6
    K = K_star_tilde
    t_death_us, t_revive_us, K_at_switch = None, None, None
    for st in range(20000):
        t = st * dt
        c = 0.0 if t < 7.5e-3 else 1.0
        K = max(0.0, K + dt * eta_phys * (c * A_t * math.tanh(K / B_t) - 2.0 * K / r_clr))
        if t < 7.5e-3 and t_death_us is None and K <= 0.01:
            t_death_us = t * 1e6
        if abs(t - 7.5e-3) < 0.5 * dt:
            K_at_switch = K
        if t >= 7.5e-3 and t_revive_us is None and K >= 0.99 * K_star_tilde:
            t_revive_us = (t - 7.5e-3) * 1e6

    # C) Living vs matched buffered-preset FREEZE_K (V_K_PRESET = 0.5 * K_eq(0.85) = 0.751 V!)
    def run_dyn_mod(f_mod_hz: float, freeze_K: bool) -> float:
        K_loc = K_eq_0p85
        T_cyc = 1.0 / f_mod_hz
        n_steps = max(4000, int(round(6.0 * T_cyc / dt)))
        dt_m = (6.0 * T_cyc) / n_steps
        ts = np.arange(n_steps) * dt_m
        s_trace = np.empty(n_steps)
        for i in range(n_steps):
            c_t = 0.85 + 0.06 * math.cos(2.0 * math.pi * f_mod_hz * ts[i])
            if not freeze_K:
                K_loc = max(0.0, K_loc + dt_m * eta_phys * (c_t * A_t * math.tanh(K_loc / B_t) - 2.0 * K_loc / r_clr))
            s_trace[i] = (K_eq_0p85 if freeze_K else K_loc) * c_t
        sl = slice(n_steps // 2, n_steps)
        I_c = 2.0 * np.mean(s_trace[sl] * np.cos(2.0 * math.pi * f_mod_hz * ts[sl]))
        Q_s = 2.0 * np.mean(s_trace[sl] * np.sin(2.0 * math.pi * f_mod_hz * ts[sl]))
        return float(math.hypot(I_c, Q_s) / (K_eq_0p85 * 0.85))

    A_slow_live, A_slow_frz = run_dyn_mod(5.0, False), run_dyn_mod(5.0, True)
    A_fast_live, A_fast_frz = run_dyn_mod(500.0, False), run_dyn_mod(500.0, True)

    # D) Dedicated Q=15 varactor 2*omega parametric coupon (normalized tau = w0*t, 50 periods)
    Q_p = 15.0
    def run_param_coupon(h_p: float, common_mode: bool = False) -> float:
        dt_tau = 2.0 * math.pi / 80.0
        x, y = 1.0e-6, 0.0
        E0 = 0.5 * (x * x + y * y)
        for st in range(50 * 80):
            tau = st * dt_tau
            def deriv(xv, yv, tv):
                at = 1.0 + h_p * math.cos(2.0 * tv)
                bt = at if common_mode else 1.0
                return bt * yv - (1.0 / Q_p + 0.1 * xv * xv) * at * xv, -at * xv
            k1x, k1y = deriv(x, y, tau)
            k2x, k2y = deriv(x + 0.5 * dt_tau * k1x, y + 0.5 * dt_tau * k1y, tau + 0.5 * dt_tau)
            k3x, k3y = deriv(x + 0.5 * dt_tau * k2x, y + 0.5 * dt_tau * k2y, tau + 0.5 * dt_tau)
            k4x, k4y = deriv(x + dt_tau * k3x, y + dt_tau * k3y, tau + dt_tau)
            x += (dt_tau / 6.0) * (k1x + 2 * k2x + 2 * k3x + k4x)
            y += (dt_tau / 6.0) * (k1y + 2 * k2y + 2 * k3y + k4y)
        return float(0.5 * (x * x + y * y) / E0)

    return {
        "analog_clr_law": {
            "R_tilde": "0.842048 * tanh(K / 1.684096)",
            "K_star_exact_c1": round(K_star_exact, 6),
            "K_star_analog_c1": round(K_star_tilde, 6),
            "K_eq_c0p85": round(K_eq_0p85, 6),
            "V_K_aligned_c1_V": round(0.5 * K_star_tilde, 4),
            "V_K_matched_c0p85_V": round(0.5 * K_eq_0p85, 4),
            "max_abs_error_0_to_2p11": round(max_err, 5),
            "death_angle_deg": round(math.degrees(math.acos(4.0 / r_clr)), 4),
            "eta_phys_s_inv": round(eta_phys, 1),
        },
        "behavioral_cubic_alc_2node_dop853": {
            "model_scope": "Idealized behavioral cubic-ALC & exact-multiplier ODE (physical BAV99/4053 THD requires SPICE/bench check)",
            "f0_kHz": 100.0,
            "window_ms": [7.0, 8.0],
            "final_norm_amp": round(amp_end, 5),
            "final_phase_diff_rad": float(f"{dth_end:.3e}"),
            "mean_living_K_7to8ms": round(K_end, 5),
            "behavioral_fft_thd_pct": round(thd_pct, 3),
        },
        "single_bond_death_revival": {
            "death_90deg_to_0p01_us": round(t_death_us, 1) if t_death_us else None,
            "K_at_7p5ms_switch": round(K_at_switch, 6) if K_at_switch else None,
            "revival_0deg_to_99pct_us": round(t_revive_us, 1) if t_revive_us else None,
        },
        "dynamic_passband_vs_stopband_matched_preset": {
            "preset_V_K_V": round(0.5 * K_eq_0p85, 4),
            "A_slow_5Hz_live": round(A_slow_live, 4),
            "A_slow_5Hz_frozen": round(A_slow_frz, 4),
            "R_dyn_slow": round(A_slow_live / A_slow_frz, 4),
            "A_fast_500Hz_live": round(A_fast_live, 4),
            "A_fast_500Hz_frozen": round(A_fast_frz, 4),
            "R_dyn_fast": round(A_fast_live / A_fast_frz, 4),
        },
        "parametric_Q15_coupon_50_periods": {
            "h_th_2_over_Q": round(2.0 / Q_p, 5),
            "gain_h_0p1747_living": round(run_param_coupon(0.1747, False), 2),
            "gain_h_0p1113_frozen": round(run_param_coupon(0.1113, False), 5),
            "gain_h_0p01191_fast": float(f"{run_param_coupon(0.01191, False):.3e}"),
            "gain_common_mode_h_0p1747": float(f"{run_param_coupon(0.1747, True):.3e}"),
        },
    }


# ---------------------------------------------------------------------------
# 5. Reconciled Optical Torsion Pendulum & Systematics Budget
# ---------------------------------------------------------------------------
def verify_torsion_metrology() -> Dict[str, Any]:
    kB, T, G = 1.380649e-23, 295.0, 6.67430e-11
    d_w, L_w, G_W = 25.0e-6, 0.50, 156.0e9
    kappa = math.pi * G_W * (d_w ** 4) / (32.0 * L_w)
    m_end, r_arm, m_bar = 0.010, 0.050, 0.00198
    I_tot = m_bar * (0.10 ** 2) / 12.0 + 2.0 * m_end * (r_arm ** 2 + 0.5 * (0.005 ** 2))
    T0_s = 2.0 * math.pi / math.sqrt(kappa / I_tot)
    Q_m, w_mod, D_opt = 1000.0, 2.0 * math.pi * 0.010, 1.0
    dF_dx = abs(kappa * (1.0 + 1j / Q_m) - I_tot * (w_mod ** 2)) / (2.0 * D_opt * r_arm)
    S_F_therm = math.sqrt(4.0 * kB * T * kappa / (Q_m * w_mod)) / r_arm
    a_det = 1.0e-8
    a_cell = 4.0 * 0.050 / math.sqrt(3.0)
    V_cell = (a_cell ** 3) / 8.0

    scales = {}
    for name, L in (("L2_16nodes", 2), ("L4_128nodes", 4), ("L8_1024nodes", 8)):
        N = 2 * (L ** 3)
        U_em = 3.10e-10 * (N / 1024.0)
        V_arr = N * V_cell
        scales[name] = {
            "N_nodes": N,
            "U_em_SIM12_J": float(f"{U_em:.3e}"),
            "V_array_L": round(V_arr * 1e3, 2),
            "eta_floor_1L_at_1e_10N": round((3.0 * (a_det ** 2) * 1.0e-3 / (8.0 * math.pi * G)) / U_em, 3),
            "eta_floor_Varr_at_1e_10N": round((3.0 * (a_det ** 2) * V_arr / (8.0 * math.pi * G)) / U_em, 2),
        }
    return {
        "pendulum": {
            "kappa_Nm_rad": float(f"{kappa:.4e}"),
            "I_tot_kg_m2": float(f"{I_tot:.5e}"),
            "T0_s": round(T0_s, 2),
            "dF_dx_at_10mHz_N_per_m": float(f"{dF_dx:.3e}"),
            "spot_disp_for_1e_10N_um": round((1e-10 / dF_dx) * 1e6, 2),
            "thermal_noise_10mHz_N_rtHz": float(f"{S_F_therm:.3e}"),
            "commissioned_target_1000s_N": "1e-10 to 1e-9 (in-situ powered sham)",
        },
        "reconciled_energy_budget_scales": scales,
    }


def main() -> None:
    t0 = time.perf_counter()
    results = {
        "schema": "coherence-lattice-bench-v4.0-reconciled-verification-r2",
        "pll_loop_filter": verify_adf4351_loop_filter(),
        "rf_stackup_and_2f_lpf": verify_rf_stackup_and_2f_lpf(),
        "if_ad7924_and_comb": verify_if_ad7924_and_comb(),
        "track2_analog_bond": verify_track2_analog_bond(),
        "torsion_metrology": verify_torsion_metrology(),
        "elapsed_sec": round(time.perf_counter() - t0, 3),
    }
    out_path = Path(__file__).parent / "receipts" / "electronics_verification_v4.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
