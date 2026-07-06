#!/usr/bin/env python3
# ============================================================================
# T-MEM CAPACITY CHECK (2026-07-05) — numeric verification of the T-MEM
# Capacity Theorem (docs/TMEM_CAPACITY_2026-07-05.md).
#
# CLAIM UNDER TEST (the temporal analogue of FiniteTempEP — time lives in the
# MEDIUM, the readout stays LOCAL/linear): for a stationary reservoir with
# autocorrelation kernel C(t), a linear/local readout's memory is GOVERNED BY C.
#
#   N2 (persistence / integrated horizon):  tau_int(T) = sum_{k=1..T} C(k)
#       - exponential  C(k)=e^{-k/tau}    -> tau_int(T) SATURATES  ~ tau      (BOUNDED)
#       - power-law    C(k)~k^{-alpha}<1  -> tau_int(T) ~ T^{1-alpha}         (DIVERGES)
#
#   N1 (Jaeger past-input reconstruction): MC_k = corr^2(state, u(t-k))
#       - exponential  -> MC_k CLIFF  (e^{-2k/tau});  horizon H_eps ~ tau*ln(1/eps)
#       - power-law    -> MC_k TAIL   (k^{-(1+alpha)}); horizon H_eps ~ eps^{-1/(1+alpha)}
#       - HONEST CEILING (Jaeger 2002; Dambre 2012): sum_k MC_k <= N for BOTH.
#         The power-law medium REALLOCATES the same N units over a longer
#         horizon (thinner per lag); it does not MANUFACTURE capacity.
#
# This is NOT a gated substrate-verdict rig: it makes no new physics claim.
# It (a) verifies the elementary summation scalings, and (b) reproduces the
# already-certified edge_memory_v2 QLRO alpha's and their horizon exponents.
# Everything is deterministic (fixed seeds). Both-way falsifiers are explicit.
#
# Run:  python3 tmem_capacity_check.py            # full check + JSON
#       python3 tmem_capacity_check.py --smoke     # fast machine check
# ============================================================================
import argparse
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
V2_RESULTS = os.path.join(HERE, "edge_memory_v2_results.json")

# ---------------------------------------------------------------------------
# Frozen tolerances (label: DERIVED-check; never round up — report raw fits).
# ---------------------------------------------------------------------------
TOL_HORIZON_SLOPE = 0.06   # |slope(tau_int vs T) - (1-alpha)| must be <= this (both ways)
TOL_ACF_SLOPE     = 0.06   # |slope(C vs tau) - (-alpha)| must be <= this (generator/estimator sane)
EXP_PLATEAU_TOL   = 0.03   # exp tau_int(T) must be within this of tau_int(inf) by T=12*tau
EXP_GROW_MAX      = 0.15   # exp tau_int log-log slope over [2tau, 12tau] must be <= this (NOT power)
POW_GROW_MIN      = 0.55   # power tau_int log-log slope must be >= this (NOT bounded)
JAEGER_TOL        = 1e-6   # sum_k MC_k must be <= N + this (the honest ceiling)


# ===========================================================================
# KERNELS / GENERATORS  (matched variance: normalized C(0) = 1)
# ===========================================================================
def ar1_acf(rho, kmax):
    """Exponential kernel: C(k) = rho^k = e^{-k/tau_c}, tau_c = -1/ln rho."""
    k = np.arange(kmax + 1)
    return rho ** k


def ar1_series(rho, n, rng, burn=2000):
    """AR(1): z_t = rho z_{t-1} + sqrt(1-rho^2) u_t, u ~ N(0,1). Var(z)=1 (matched)."""
    innov = math.sqrt(1.0 - rho * rho)
    u = rng.standard_normal(n + burn)
    z = np.empty(n + burn)
    z[0] = u[0]
    for t in range(1, n + burn):
        z[t] = rho * z[t - 1] + innov * u[t]
    return z[burn:], u[burn:]


def arfima_acf(d, kmax):
    """EXACT ARFIMA(0,d,0) autocorrelation (Hosking 1981):
       rho(0)=1, rho(k)=rho(k-1)*(k-1+d)/(k-d).  rho(k) ~ k^{2d-1} = k^{-alpha}, alpha=1-2d."""
    rho = np.empty(kmax + 1)
    rho[0] = 1.0
    for k in range(1, kmax + 1):
        rho[k] = rho[k - 1] * (k - 1.0 + d) / (k - d)
    return rho


def arfima_psi(d, S):
    """MA(inf) weights of (1-L)^{-d}: psi_0=1, psi_j = psi_{j-1}*(j-1+d)/j ~ j^{d-1}/Gamma(d).
       Normalized so sum psi^2 = 1  =>  Var(z)=1 with unit-variance white input (matched)."""
    psi = np.empty(S)
    psi[0] = 1.0
    for j in range(1, S):
        psi[j] = psi[j - 1] * (j - 1.0 + d) / j
    psi = psi / math.sqrt(float(np.sum(psi * psi)))
    return psi


def arfima_series(d, n, rng, S=None, burn=None):
    """ARFIMA(0,d,0) = causal convolution of white u with psi; returns (z, u) aligned so
       z[t] = sum_{s>=0} psi[s] u[t-s].  Power-law ACF C(k)~k^{-(1-2d)}. Var(z)=1."""
    if S is None:
        S = min(n, 1 << 16)
    if burn is None:
        burn = S
    psi = arfima_psi(d, S)
    u_full = rng.standard_normal(n + burn)
    # causal FIR filter via FFT convolution, then keep the aligned tail
    z_full = np.convolve(u_full, psi, mode="full")[: n + burn]
    return z_full[burn:], u_full[burn:]


# ===========================================================================
# ESTIMATOR — unbiased ACF (the edge_memory_v2 /(N-t) convention, mirrored)
# ===========================================================================
def acf_unbiased(x, kmax):
    """Normalized unbiased autocorrelation, divide lag-t autocovariance by its own (n-t)
       term count (edge_memory_v2.autocorr_unbiased_scalar convention)."""
    x = np.asarray(x, float)
    x = x - x.mean()
    n = len(x)
    nf = 1 << (2 * n - 1).bit_length()
    f = np.fft.rfft(x, nf)
    acf = np.fft.irfft(f * np.conj(f), nf)[:n]
    a_biased = acf / acf[0]
    counts = (n - np.arange(n)).astype(float)
    a_unb = a_biased * (n / np.maximum(counts, 1.0))
    return a_unb[: kmax + 1]


def loglog_slope(x, y):
    """OLS slope of log y vs log x over strictly-positive entries; returns (slope, r2, npts)."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    m = (x > 0) & (y > 0)
    if m.sum() < 4:
        return float("nan"), float("nan"), int(m.sum())
    lx, ly = np.log(x[m]), np.log(y[m])
    A = np.vstack([np.ones_like(lx), lx]).T
    coef, *_ = np.linalg.lstsq(A, ly, rcond=None)
    pred = A @ coef
    ss = float(((ly - ly.mean()) ** 2).sum())
    r2 = 1.0 - float(((ly - pred) ** 2).sum()) / ss if ss > 0 else 0.0
    return float(coef[1]), float(r2), int(m.sum())


# ===========================================================================
# PART A  (N2) — persistence horizon tau_int(T) = sum_{k=1..T} C(k) is governed by C
# ===========================================================================
def part_A_theoretical(alpha_list, rho_list, T_grid):
    """Exact (closed-form ACF) integrated horizon. No estimation noise — the clean claim."""
    out = {"exponential": [], "power_law": []}
    kmax = int(T_grid[-1])

    # exponential: tau_int(T) saturates ~ tau_c
    for rho in rho_list:
        C = ar1_acf(rho, kmax)
        tau_c = -1.0 / math.log(rho)
        tint = np.cumsum(C[1:])                       # sum_{k=1..T}
        tint_T = np.array([tint[T - 1] for T in T_grid])
        tint_inf = rho / (1.0 - rho)                  # sum_{k>=1} rho^k
        # growth slope on the tail window [2 tau_c, 12 tau_c] — should be ~0 (bounded)
        lo = max(2, int(2 * tau_c)); hi = min(kmax, int(12 * tau_c))
        Tw = np.arange(lo, hi + 1)
        slope, r2, _ = loglog_slope(Tw, tint[Tw - 1]) if hi > lo + 3 else (0.0, 1.0, 0)
        reached = tint[min(hi, kmax) - 1]
        plateau_gap = abs(reached / tint_inf - 1.0)
        out["exponential"].append({
            "rho": rho, "tau_c": tau_c, "tau_int_inf": tint_inf,
            "tau_int_at_T": {str(T): float(tint[T - 1]) for T in T_grid},
            "tail_loglog_slope": slope, "plateau_gap_at_12tau": float(plateau_gap),
            "bounded_ok": bool(plateau_gap <= EXP_PLATEAU_TOL and abs(slope) <= EXP_GROW_MAX),
        })

    # power-law: tau_int(T) ~ T^{1-alpha}
    for alpha in alpha_list:
        d = 0.5 * (1.0 - alpha)                       # alpha = 1 - 2d
        C = arfima_acf(d, kmax)
        acf_slope, acf_r2, _ = loglog_slope(np.arange(1, kmax + 1), C[1:])
        tint = np.cumsum(C[1:])
        # horizon growth slope over the well-sampled decade [T/50, T]
        lo = max(4, int(T_grid[-1] / 50)); hi = int(T_grid[-1])
        Tw = np.arange(lo, hi + 1)
        h_slope, h_r2, _ = loglog_slope(Tw, tint[Tw - 1])
        out["power_law"].append({
            "alpha": alpha, "d": d,
            "acf_loglog_slope": acf_slope, "acf_slope_target_-alpha": -alpha,
            "acf_slope_err": abs(acf_slope - (-alpha)), "acf_r2": acf_r2,
            "tau_int_at_T": {str(T): float(tint[T - 1]) for T in T_grid},
            "horizon_loglog_slope": h_slope, "horizon_slope_target_1-alpha": 1.0 - alpha,
            "horizon_slope_err": abs(h_slope - (1.0 - alpha)), "horizon_r2": h_r2,
            "diverges_ok": bool(h_slope >= POW_GROW_MIN
                                and abs(h_slope - (1.0 - alpha)) <= TOL_HORIZON_SLOPE),
            "acf_ok": bool(abs(acf_slope - (-alpha)) <= TOL_ACF_SLOPE),
        })
    return out


def part_A_empirical(alpha_list, rho_list, n, seeds, kmax):
    """Generate finite series, estimate C with the unbiased estimator, confirm the
       generator+estimator reproduce the theoretical scalings (rhymes with G2 calibration)."""
    out = {"exponential": [], "power_law": []}
    for rho in rho_list:
        slopes = []
        for s in seeds:
            z, _ = ar1_series(rho, n, np.random.default_rng(1000 + s))
            C = acf_unbiased(z, kmax)
            tau_c = -1.0 / math.log(rho)
            lo = max(2, int(2 * tau_c)); hi = min(kmax, int(10 * tau_c))
            tint = np.cumsum(C[1: hi + 1])
            Tw = np.arange(lo, hi)
            sl, _, _ = loglog_slope(Tw, tint[Tw - 1]) if hi > lo + 4 else (0.0, 1.0, 0)
            slopes.append(sl)
        out["exponential"].append({"rho": rho, "tau_c": tau_c,
                                    "emp_tail_slope_mean": float(np.mean(slopes)),
                                    "emp_tail_slope_sd": float(np.std(slopes))})
    for alpha in alpha_list:
        d = 0.5 * (1.0 - alpha)
        acf_sl, hor_sl = [], []
        for s in seeds:
            z, _ = arfima_series(d, n, np.random.default_rng(2000 + s))
            C = acf_unbiased(z, kmax)
            a_sl, _, _ = loglog_slope(np.arange(1, kmax + 1), np.maximum(C[1:], 1e-9))
            tint = np.cumsum(np.maximum(C[1:], 0.0))
            lo = max(4, int(kmax / 50))
            Tw = np.arange(lo, kmax)
            h_sl, _, _ = loglog_slope(Tw, tint[Tw - 1])
            acf_sl.append(a_sl); hor_sl.append(h_sl)
        out["power_law"].append({
            "alpha": alpha,
            "emp_acf_slope_mean": float(np.mean(acf_sl)), "emp_acf_slope_sd": float(np.std(acf_sl)),
            "acf_target_-alpha": -alpha,
            "emp_horizon_slope_mean": float(np.mean(hor_sl)), "emp_horizon_slope_sd": float(np.std(hor_sl)),
            "horizon_target_1-alpha": 1.0 - alpha,
        })
    return out


# ===========================================================================
# PART B  (N1) — Jaeger reconstruction MC_k: cliff vs tail + the honest ceiling
# ===========================================================================
def scalar_mc_curve(psi_or_acf_kind, param, kmax):
    """Scalar-observable memory function MC_k = corr^2(z(t), u(t-k)) = psi_k^2 (unit-var z).
       exp: psi_k = sqrt(1-rho^2) rho^k -> MC_k=(1-rho^2)rho^{2k}. arfima: MC_k=psi_k^2."""
    if psi_or_acf_kind == "exp":
        rho = param
        k = np.arange(kmax + 1)
        psi = math.sqrt(1.0 - rho * rho) * rho ** k
    else:
        d = param
        psi = arfima_psi(d, kmax + 1)
    return psi ** 2                                    # = MC_k, and sum <= 1 (scalar Jaeger)


def leaky_bank_MC(taus, kmax, ridge):
    """N leaky integrators x_i(t)=a_i x_i(t-1)+u(t), a_i=exp(-1/tau_i), white u.
       EXACT p_k[i]=a_i^k, R_ij=1/(1-a_i a_j) (Cauchy).  MC_k = p_k^T (R+ridge I)^{-1} p_k.
       Ridge = finite-readout-precision floor (resolution eps). Returns MC_k array + sum."""
    a = np.exp(-1.0 / np.asarray(taus, float))
    N = len(a)
    R = 1.0 / (1.0 - np.outer(a, a))                   # Cauchy covariance
    Rr = R + ridge * np.eye(N)
    Rinv = np.linalg.inv(Rr)
    ks = np.arange(1, kmax + 1)
    P = a[None, :] ** ks[:, None]                      # (kmax, N), p_k
    MC = np.einsum("ki,ij,kj->k", P, Rinv, P)
    MC = np.clip(MC, 0.0, 1.0)
    return MC, float(MC.sum()), N


def horizon_at_eps(MC_k, eps):
    """Largest lag k (1-indexed) with MC_k >= eps (the eps-resolution recoverable horizon)."""
    idx = np.where(np.asarray(MC_k) >= eps)[0]
    return int(idx[-1] + 1) if len(idx) else 0


def part_B(alpha_probe, rho_probe, kmax, ridge):
    out = {}
    # --- scalar reconstruction memory function: cliff vs tail (exact) ---
    MC_exp = scalar_mc_curve("exp", rho_probe, kmax)
    d = 0.5 * (1.0 - alpha_probe)
    MC_pow = scalar_mc_curve("arfima", d, kmax)
    # fit tails
    ks = np.arange(1, kmax + 1)
    # exp: log MC vs k (should be linear, slope -2/tau_c)
    m = MC_exp[1:] > 1e-14
    exp_lin_slope = float(np.polyfit(ks[m], np.log(MC_exp[1:][m]), 1)[0]) if m.sum() > 4 else float("nan")
    # power: log MC vs log k (should be ~ -(1+alpha))
    pw_slope, pw_r2, _ = loglog_slope(ks, MC_pow[1:])
    out["scalar_reconstruction"] = {
        "rho": rho_probe, "tau_c": -1.0 / math.log(rho_probe),
        "exp_logMC_slope": exp_lin_slope, "exp_slope_target_-2/tau": 2.0 * math.log(rho_probe),
        "alpha": alpha_probe,
        "pow_loglog_slope": pw_slope, "pow_slope_target_-(1+alpha)": -(1.0 + alpha_probe),
        "pow_slope_err": abs(pw_slope - (-(1.0 + alpha_probe))),
        "sum_MC_exp": float(MC_exp.sum()), "sum_MC_pow": float(MC_pow.sum()),
        "note": "scalar Jaeger ceiling = 1; power tail k^{-(1+alpha)} is STEEPER than ACF k^{-alpha} "
                "=> total reconstruction capacity BOUNDED even in the power regime.",
    }
    # eps-horizons (fixed readout resolution eps): power >> exp, and grows as power-of-1/eps
    horizons = {}
    for eps in (1e-2, 1e-3, 1e-4):
        horizons[f"eps={eps:g}"] = {
            "exp_H": horizon_at_eps(MC_exp, eps),
            "pow_H": horizon_at_eps(MC_pow, eps),
        }
    out["scalar_reconstruction"]["eps_horizons"] = horizons

    # --- N-node leaky bank: the honest ceiling (sum MC_k <= N) + reallocation ---
    rng = np.random.default_rng(7)
    N = 60
    # exponential bank: single scale (narrow band of tau ~ tau0) -> memory ~ tau0, CLIFF
    tau0 = 8.0
    taus_exp = tau0 * np.exp(0.05 * rng.standard_normal(N))          # tight cluster (one scale)
    # power-law bank: scale-free relaxation spectrum p(tau) ~ tau^{-(1+alpha)} on [tau_min, tau_max]
    #   (a critical medium has excitations at ALL timescales) -> aggregate power-law C(t), heavy MC tail
    tmin, tmax = 1.0, 5000.0
    U = rng.random(N)
    ap = alpha_probe
    taus_pow = (tmin ** (-ap) + U * (tmax ** (-ap) - tmin ** (-ap))) ** (-1.0 / ap)  # inverse-CDF
    MC_e, sum_e, _ = leaky_bank_MC(taus_exp, kmax, ridge)
    MC_p, sum_p, _ = leaky_bank_MC(taus_pow, kmax, ridge)
    out["leaky_bank"] = {
        "N": N, "ridge_eps": ridge,
        "sum_MC_exp_bank": sum_e, "sum_MC_pow_bank": sum_p,
        "jaeger_ceiling_N": N,
        "ceiling_ok": bool(sum_e <= N + JAEGER_TOL and sum_p <= N + JAEGER_TOL),
        "H_exp_bank_at_1e-3": horizon_at_eps(MC_e, 1e-3),
        "H_pow_bank_at_1e-3": horizon_at_eps(MC_p, 1e-3),
        "note": "Both banks bounded by N (Jaeger/Dambre). The power bank spreads the SAME budget "
                "over a far longer horizon (thinner per lag) — reallocation, not manufacture.",
    }
    # confirm the power bank's aggregate ACF is itself power-law (superposition of exponentials
    # with a scale-free timescale spectrum -> power-law envelope), exponent ~ alpha
    kk = np.arange(1, kmax + 1)
    a_e = np.exp(-1.0 / taus_exp); a_p = np.exp(-1.0 / taus_pow)
    C_bank_pow = (a_p[None, :] ** kk[:, None]).sum(1); C_bank_pow /= C_bank_pow[0] if C_bank_pow[0] else 1
    lo = max(2, int(tmin * 3)); hi = min(kmax, int(tmax / 3))
    sl, r2, _ = loglog_slope(kk[lo:hi], np.maximum(C_bank_pow[lo:hi], 1e-12))
    out["leaky_bank"]["pow_bank_ACF_loglog_slope"] = sl
    out["leaky_bank"]["pow_bank_ACF_slope_target_-alpha"] = -alpha_probe
    out["leaky_bank"]["pow_bank_ACF_r2"] = r2
    return out


# ===========================================================================
# PART C — connect to the MEASURED edge_memory_v2 QLRO plateau
# ===========================================================================
MEASURED_FALLBACK = {   # from edge_memory_v2_results.json (2026-07-05), if file absent
    "lattice_plateau": [
        {"beta": 1.0,  "alpha": [0.3467, 0.2439, 0.2290], "tau_e": [14.33, 18.14, 17.35]},
        {"beta": 1.12, "alpha": [0.1428, 0.1200, 0.1171], "tau_e": [96.03, 164.18, 178.12]},
        {"beta": 1.3,  "alpha": [0.0892, 0.0838, 0.0919], "tau_e": [672.85, 2000.0, 415.14]},
        {"beta": 1.6,  "alpha": [0.0604, 0.0601, 0.0601], "tau_e": [2000.0, 2000.0, 2000.0]},
        {"beta": 2.0,  "alpha": [0.0455, 0.0450, 0.0492], "tau_e": [2000.0, 2000.0, 1272.3]},
        {"beta": 3.0,  "alpha": [0.0278, 0.0271, 0.0288], "tau_e": [2000.0, 2000.0, 2000.0]},
    ],
    "bulk_ref": [
        {"beta": 0.2, "alpha": [2.819, 2.734, 2.820], "tau_e": [0.531, 0.510, 0.528]},
        {"beta": 0.8, "alpha": [1.585, 1.512, 1.550], "tau_e": [1.850, 2.050, 1.989]},
    ],
}


def read_measured():
    if not os.path.exists(V2_RESULTS):
        return MEASURED_FALLBACK, "fallback(hardcoded from results 2026-07-05)"
    try:
        d = json.load(open(V2_RESULTS))
        cells = d.get("lattice", {}).get("cells", [])
        by_beta = {}
        for c in cells:
            b = round(float(c["beta"]), 5)
            by_beta.setdefault(b, {"alpha": [], "tau_e": []})
            by_beta[b]["alpha"].append(float(c["fit"]["alpha"]))
            by_beta[b]["tau_e"].append(float(c["lambda_mem"]["tau_e_time"]))
        plateau = [{"beta": b, "alpha": v["alpha"], "tau_e": v["tau_e"]}
                   for b, v in sorted(by_beta.items()) if b >= 1.0]
        bulk = [{"beta": b, "alpha": v["alpha"], "tau_e": v["tau_e"]}
                for b, v in sorted(by_beta.items()) if b in (0.2, 0.8)]
        return {"lattice_plateau": plateau, "bulk_ref": bulk}, f"read({V2_RESULTS})"
    except Exception as e:  # noqa: BLE001
        return MEASURED_FALLBACK, f"fallback(read-failed:{e})"


def part_C(T_windows=(100, 1000, 2000)):
    meas, prov = read_measured()
    rows = []
    for cell in meas["lattice_plateau"]:
        beta = cell["beta"]
        amean = float(np.mean(cell["alpha"]))
        tau_e_mean = float(np.mean(cell["tau_e"]))
        alpha_hyp = 1.0 / (4.0 * math.pi * beta)          # edge_memory_v2.py:45 hypothesis band
        d = 0.5 * (1.0 - amean) if amean < 1.0 else float("nan")
        horizons = {}
        if amean < 1.0:
            kmax = max(T_windows)
            C = arfima_acf(d, kmax)
            tint = np.cumsum(C[1:])
            horizons = {str(T): float(tint[T - 1]) for T in T_windows}
        rows.append({
            "beta": beta, "alpha_measured_mean": amean,
            "alpha_hypothesis_1/(4pi beta)": alpha_hyp,
            "alpha_hyp_err": abs(amean - alpha_hyp),
            "horizon_exponent_1-alpha": (1.0 - amean) if amean < 1.0 else None,
            "tau_e_measured_mean_timeunits": tau_e_mean,
            "tau_int(T)_from_alpha": horizons,
            "regime": "QLRO power-marginal (divergent horizon)" if amean < 1.0
                       else "bulk exponential (bounded)",
        })
    bulk_rows = []
    for cell in meas["bulk_ref"]:
        bulk_rows.append({"beta": cell["beta"], "alpha_mean": float(np.mean(cell["alpha"])),
                          "tau_e_mean": float(np.mean(cell["tau_e"])),
                          "regime": "bulk exponential (steep ACF, tau_e ~ O(1))"})
    return {"provenance": prov, "qlro_plateau": rows, "bulk_reference": bulk_rows,
            "interpretation": "The measured 1/e memory time tau_e EXPLODES (O(1) bulk -> 96..2000 "
            "QLRO, censored at the record length) exactly as alpha->0: the persistence horizon "
            "tau_int(T)~T^{1-alpha} diverges. tau_e is the empirical horizon proxy; 1-alpha is its "
            "growth exponent."}


# ===========================================================================
# DRIVER
# ===========================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="fast machine check")
    args = ap.parse_args()

    t0 = time.time()
    smoke = args.smoke

    # alpha probes matched to the measured QLRO plateau (beta 1.12/1.30/1.60) + a steep one
    alpha_list = [0.06, 0.088, 0.127, 0.30]
    rho_list = [0.5, 0.9, 0.99]         # tau_c ~ 1.44, 9.49, 99.5
    kmax = 300 if smoke else 20000
    T_grid = [10, 30, 100] if smoke else [10, 50, 200, 1000, 5000, 20000]
    T_grid = [T for T in T_grid if T <= kmax]
    n_series = 20000 if smoke else 300000
    seeds = [0, 1] if smoke else [0, 1, 2]

    results = {"mode": "smoke" if smoke else "full",
               "tolerances": {"TOL_HORIZON_SLOPE": TOL_HORIZON_SLOPE, "TOL_ACF_SLOPE": TOL_ACF_SLOPE,
                              "EXP_PLATEAU_TOL": EXP_PLATEAU_TOL, "POW_GROW_MIN": POW_GROW_MIN,
                              "JAEGER_TOL": JAEGER_TOL}}

    print("=" * 78)
    print("PART A (N2) — persistence horizon tau_int(T) governed by C  [theoretical + empirical]")
    print("=" * 78)
    A_th = part_A_theoretical(alpha_list, rho_list, T_grid)
    A_emp = part_A_empirical(alpha_list, rho_list, n_series, seeds, min(kmax, 8000 if not smoke else 200))
    results["part_A_theoretical"] = A_th
    results["part_A_empirical"] = A_emp
    for e in A_th["exponential"]:
        print(f"  EXP  rho={e['rho']:.2f} tau_c={e['tau_c']:6.2f} "
              f"tau_int(inf)={e['tau_int_inf']:8.2f}  tail_slope={e['tail_loglog_slope']:+.3f} "
              f"plateau_gap={e['plateau_gap_at_12tau']:.3f}  BOUNDED={e['bounded_ok']}")
    for p in A_th["power_law"]:
        print(f"  POW  alpha={p['alpha']:.3f}  ACF slope={p['acf_loglog_slope']:+.3f} "
              f"(tgt {-p['alpha']:+.3f}, err {p['acf_slope_err']:.3f})  "
              f"HORIZON slope={p['horizon_loglog_slope']:+.3f} (tgt {1-p['alpha']:+.3f}, "
              f"err {p['horizon_slope_err']:.3f})  DIVERGES={p['diverges_ok']}")

    print()
    print("=" * 78)
    print("PART B (N1) — Jaeger reconstruction MC_k: cliff vs tail + honest ceiling")
    print("=" * 78)
    B = part_B(alpha_probe=0.127, rho_probe=0.9, kmax=min(kmax, 4000 if not smoke else 200),
               ridge=1e-6)
    results["part_B"] = B
    sr = B["scalar_reconstruction"]
    print(f"  scalar MC_k EXP: logMC slope={sr['exp_logMC_slope']:+.4f} "
          f"(tgt {sr['exp_slope_target_-2/tau']:+.4f})  sum_MC={sr['sum_MC_exp']:.4f} (<=1)")
    print(f"  scalar MC_k POW: loglog slope={sr['pow_loglog_slope']:+.3f} "
          f"(tgt {sr['pow_slope_target_-(1+alpha)']:+.3f}, err {sr['pow_slope_err']:.3f})  "
          f"sum_MC={sr['sum_MC_pow']:.4f} (<=1)")
    for k, v in sr["eps_horizons"].items():
        print(f"    horizon@{k}:  exp H={v['exp_H']:4d}   power H={v['pow_H']:6d}")
    lb = B["leaky_bank"]
    print(f"  leaky bank N={lb['N']}: sum_MC exp={lb['sum_MC_exp_bank']:.3f} "
          f"pow={lb['sum_MC_pow_bank']:.3f}  (Jaeger ceiling N={lb['N']}) CEILING_OK={lb['ceiling_ok']}")
    print(f"    H@1e-3: exp bank={lb['H_exp_bank_at_1e-3']}  pow bank={lb['H_pow_bank_at_1e-3']}  "
          f"pow-bank ACF slope={lb['pow_bank_ACF_loglog_slope']:+.3f} (tgt {-0.127:+.3f})")

    print()
    print("=" * 78)
    print("PART C — connect to the MEASURED edge_memory_v2 QLRO plateau")
    print("=" * 78)
    C = part_C(T_windows=(100, 1000, 2000))
    results["part_C"] = C
    print(f"  provenance: {C['provenance']}")
    print(f"  {'beta':>5} {'alpha_meas':>10} {'1/(4pi b)':>10} {'1-alpha':>8} {'tau_e(meas)':>12} "
          f"{'tau_int(2000)':>13}")
    for r in C["qlro_plateau"]:
        he = r["horizon_exponent_1-alpha"]
        ti = r["tau_int(T)_from_alpha"].get("2000")
        print(f"  {r['beta']:>5.2f} {r['alpha_measured_mean']:>10.4f} "
              f"{r['alpha_hypothesis_1/(4pi beta)']:>10.4f} "
              f"{(he if he else float('nan')):>8.3f} {r['tau_e_measured_mean_timeunits']:>12.1f} "
              f"{(ti if ti else float('nan')):>13.1f}")
    for r in C["bulk_reference"]:
        print(f"  {r['beta']:>5.2f} {r['alpha_mean']:>10.4f} {'--':>10} {'--':>8} "
              f"{r['tau_e_mean']:>12.3f}  (BULK exp)")

    # ---------------- VERDICT (both-way falsifiers) ----------------
    checks = {}
    checks["A_exp_bounded"] = all(e["bounded_ok"] for e in A_th["exponential"])
    checks["A_pow_diverges_T^(1-alpha)"] = all(p["diverges_ok"] for p in A_th["power_law"])
    checks["A_pow_acf_slope_-alpha"] = all(p["acf_ok"] for p in A_th["power_law"])
    checks["B_scalar_pow_tail_-(1+alpha)"] = bool(sr["pow_slope_err"] <= 0.08)
    checks["B_scalar_totals_bounded_<=1"] = bool(sr["sum_MC_exp"] <= 1 + 1e-9
                                                 and sr["sum_MC_pow"] <= 1 + 1e-9)
    checks["B_jaeger_ceiling_<=N"] = lb["ceiling_ok"]
    checks["B_pow_horizon_gt_exp"] = bool(
        sr["eps_horizons"]["eps=0.001"]["pow_H"] > sr["eps_horizons"]["eps=0.001"]["exp_H"])
    checks["C_tau_e_explodes_with_qlro"] = bool(
        np.mean([np.mean(c["tau_e"]) for c in read_measured()[0]["lattice_plateau"] if c["beta"] >= 1.3])
        > 50.0 * np.mean([np.mean(c["tau_e"]) for c in read_measured()[0]["bulk_ref"]]))

    verdict = "PASS" if all(checks.values()) else "FAIL"
    results["checks"] = checks
    results["verdict"] = verdict
    results["runtime_s"] = round(time.time() - t0, 2)

    print()
    print("=" * 78)
    print("VERDICT (both-way falsifiers):")
    for k, v in checks.items():
        print(f"   [{'PASS' if v else 'FAIL'}]  {k}")
    print(f"  ==> {verdict}   ({results['runtime_s']} s)")
    print("=" * 78)

    out_path = os.path.join(HERE, "tmem_capacity_check_results" + ("_smoke" if smoke else "") + ".json")
    json.dump(results, open(out_path, "w"), indent=2)
    print(f"  wrote {out_path}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
