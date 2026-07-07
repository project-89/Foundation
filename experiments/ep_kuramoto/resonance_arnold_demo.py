#!/usr/bin/env python3
"""RESONANCE-ROUTING SPOT-CHECK — the 2-oscillator Arnold-tongue demo.

Companion numeric spot-check for docs/RESONANCE_ROUTING_PREREG_2026-07-06.md §10.
This is NOT a verdict and NOT the lattice rig.  It proves the MECHANISM is LIVE at the
smallest possible scale: a frequency-matched pair of coupled phase oscillators PHASE-LOCKS
(a transient coherent channel forms, the phase is transported), while a mismatched pair
DRIFTS (no channel) — the Arnold-tongue / communication-through-coherence primitive the
prereg builds a content-addressed router out of.

Standard two-oscillator Kuramoto (Adler reduction), DERIVED-STANDARD:
    d th_A/dt = w_A + K sin(th_B - th_A)
    d th_B/dt = w_B + K sin(th_A - th_B)
=>  phi = th_A - th_B obeys  d phi/dt = Dw - 2K sin(phi),   Dw = w_A - w_B
Locking (a fixed point phi* = arcsin(Dw/2K)) EXISTS iff |Dw| <= 2K  (the Arnold tongue
boundary).  Outside, phi winds at the Adler drift rate sqrt(Dw^2 - (2K)^2).

Three checks, all deterministic (fixed dt, closed integrator — no RNG):
  (1) matched pair (Dw=0)           -> LOCKS  (PLV ~ 1, mean-freq-diff ~ 0)
  (2) mismatched, inside tongue      -> LOCKS  (PLV ~ 1, phi* = arcsin(Dw/2K))
  (3) mismatched, outside tongue     -> DRIFTS (PLV low, mean-freq-diff ~ Adler rate)
  (4) tongue-boundary sweep          -> measured Dw_c matches 2K to within the sweep step
  (5) resonance ROUTING micro-toy    -> a query at w_q locks to (transports the phase of)
                                        ONLY the stored oscillator at matching w; drifts vs
                                        the mismatched one -> content-addressing by resonance.

Run:  python3 resonance_arnold_demo.py
"""
import json
import math
import os

import numpy as np

DT = 0.01                    # integrator step
T_TOTAL = 400.0              # total integrate time
N_STEPS = int(T_TOTAL / DT)
TAIL_FRAC = 0.5              # measure PLV / mean-freq over the last half (post-transient)
PLV_LOCK = 0.95             # PLV above this over the tail == locked
FREQDIFF_LOCK = 1e-2        # |mean d(phi)/dt| below this == frequency-entrained


def integrate_pair(w_A, w_B, K, th0=(0.0, 1.0), dt=DT, n=N_STEPS):
    """RK4 on the symmetric two-oscillator Kuramoto pair.  Returns the phase-difference
    trajectory phi(t) = th_A - th_B and the two phase trajectories."""
    def deriv(th):
        a, b = th
        return np.array([w_A + K * math.sin(b - a),
                         w_B + K * math.sin(a - b)])
    th = np.array(th0, dtype=float)
    phis = np.empty(n)
    tha = np.empty(n)
    for i in range(n):
        k1 = deriv(th)
        k2 = deriv(th + 0.5 * dt * k1)
        k3 = deriv(th + 0.5 * dt * k2)
        k4 = deriv(th + dt * k3)
        th = th + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        phis[i] = th[0] - th[1]
        tha[i] = th[0]
    return phis, tha


def measure(phis, dt=DT, tail_frac=TAIL_FRAC):
    """PLV = |<e^{i phi}>| over the tail (1 == a fixed phase relation == coherent channel);
    mean d(phi)/dt over the tail (0 == frequency-entrained; nonzero == drift/winding)."""
    n = len(phis)
    t0 = int((1.0 - tail_frac) * n)
    tail = phis[t0:]
    plv = float(np.abs(np.mean(np.exp(1j * tail))))
    dphi = np.diff(np.unwrap(phis[t0:]))
    mean_freq = float(np.mean(dphi) / dt)
    return plv, mean_freq


def is_locked(phis):
    plv, mf = measure(phis)
    return (plv >= PLV_LOCK) and (abs(mf) < FREQDIFF_LOCK), plv, mf


def run():
    out = {"params": {"DT": DT, "T_TOTAL": T_TOTAL, "PLV_LOCK": PLV_LOCK,
                      "FREQDIFF_LOCK": FREQDIFF_LOCK}}
    K = 0.5
    two_K = 2.0 * K
    print("=" * 78)
    print(f"RESONANCE-ROUTING SPOT-CHECK  (2-oscillator Arnold tongue, K={K}, 2K={two_K})")
    print("=" * 78)

    # (1) matched pair Dw = 0 -> locks
    phis, _ = integrate_pair(1.0, 1.0, K)
    lock1, plv1, mf1 = is_locked(phis)
    print(f"(1) MATCHED   Dw=0.00 (<=2K): locked={lock1}  PLV={plv1:.4f}  mean_freqdiff={mf1:+.2e}")

    # (2) mismatched inside the tongue Dw = 0.6 < 2K=1.0 -> locks, phi* = arcsin(Dw/2K)
    Dw_in = 0.6
    phis, _ = integrate_pair(1.0 + Dw_in / 2, 1.0 - Dw_in / 2, K)
    lock2, plv2, mf2 = is_locked(phis)
    phi_star_pred = math.asin(Dw_in / two_K)
    phi_star_meas = float(np.arctan2(np.mean(np.sin(phis[len(phis)//2:])),
                                     np.mean(np.cos(phis[len(phis)//2:]))))
    print(f"(2) INSIDE    Dw={Dw_in:.2f} (<2K): locked={lock2}  PLV={plv2:.4f}  "
          f"phi*_meas={phi_star_meas:+.4f} vs arcsin(Dw/2K)={phi_star_pred:+.4f}")

    # (3) mismatched outside the tongue Dw = 1.6 > 2K=1.0 -> drifts, rate ~ sqrt(Dw^2-(2K)^2)
    Dw_out = 1.6
    phis, _ = integrate_pair(1.0 + Dw_out / 2, 1.0 - Dw_out / 2, K)
    lock3, plv3, mf3 = is_locked(phis)
    adler_rate = math.sqrt(max(Dw_out**2 - two_K**2, 0.0))
    print(f"(3) OUTSIDE   Dw={Dw_out:.2f} (>2K): locked={lock3}  PLV={plv3:.4f}  "
          f"drift_meas={abs(mf3):.4f} vs Adler sqrt(Dw^2-4K^2)={adler_rate:.4f}")

    # (4) tongue boundary: sweep Dw, find the largest Dw that still locks; compare to 2K
    grid = np.round(np.arange(0.0, 2.0 * two_K, 0.05), 4)
    last_locked = 0.0
    first_drift = None
    for Dw in grid:
        phis, _ = integrate_pair(1.0 + Dw / 2, 1.0 - Dw / 2, K)
        lk, _, _ = is_locked(phis)
        if lk:
            last_locked = float(Dw)
        elif first_drift is None:
            first_drift = float(Dw)
    Dw_c_meas = 0.5 * (last_locked + (first_drift if first_drift is not None else last_locked))
    print(f"(4) TONGUE    measured Dw_c in [{last_locked:.3f},{first_drift}]  "
          f"midpoint={Dw_c_meas:.3f}  vs 2K={two_K:.3f}  (err={abs(Dw_c_meas-two_K):.3f}, step 0.05)")

    # (5) resonance ROUTING micro-toy: a QUERY oscillator (w_q) weakly coupled to TWO stored
    #     oscillators — one at MATCHING frequency (w_q), one MISMATCHED (w_q + big) — each
    #     carrying a distinct "value" phase.  The query LOCKS TO (transports the phase of) the
    #     matched store and DRIFTS relative to the mismatched one: content-addressing by resonance.
    #     The stored oscillators are driven at their own frequency (a rotating clamp), the query
    #     is driven at w_q; coupling is the ONLY link, so any selection FORMS through the dynamics.
    Kr = 0.35
    w_q = 1.00
    w_match = 1.00           # matched key
    w_mis = 1.00 + 3.0 * (2 * Kr)   # mismatched key, far outside the tongue
    val_match = 2.0          # "value" phase carried by the matched store
    val_mis = -2.0
    # query coupled to both; stores are strong self-driven (approximate rotating clamps)
    def route_deriv(th):
        q, sm, ss = th
        dq = w_q + Kr * math.sin(sm - q) + Kr * math.sin(ss - q)
        dsm = w_match + 0.02 * math.sin(q - sm)      # store nearly rigidly driven at its freq
        dss = w_mis + 0.02 * math.sin(q - ss)
        return np.array([dq, dsm, dss])
    th = np.array([0.0, val_match, val_mis], dtype=float)
    n = N_STEPS
    q_minus_m = np.empty(n); q_minus_s = np.empty(n)
    for i in range(n):
        k1 = route_deriv(th); k2 = route_deriv(th + 0.5 * DT * k1)
        k3 = route_deriv(th + 0.5 * DT * k2); k4 = route_deriv(th + DT * k3)
        th = th + (DT / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        q_minus_m[i] = th[0] - th[1]
        q_minus_s[i] = th[0] - th[2]
    plv_qm, mf_qm = measure(q_minus_m)
    plv_qs, mf_qs = measure(q_minus_s)
    routes = (plv_qm >= PLV_LOCK and abs(mf_qm) < FREQDIFF_LOCK) and (plv_qs < 0.5)
    print(f"(5) ROUTING   query->MATCHED store: PLV={plv_qm:.4f} (coherent, transports phase) | "
          f"query->MISMATCHED store: PLV={plv_qs:.4f} (incoherent)  => routes-by-resonance={routes}")

    out["checks"] = {
        "matched_locks": {"locked": lock1, "plv": plv1, "mean_freqdiff": mf1},
        "inside_tongue_locks": {"locked": lock2, "plv": plv2,
                                "phi_star_meas": phi_star_meas, "phi_star_pred": phi_star_pred},
        "outside_tongue_drifts": {"locked": lock3, "plv": plv3,
                                  "drift_meas": abs(mf3), "adler_rate": adler_rate},
        "tongue_boundary": {"last_locked_Dw": last_locked, "first_drift_Dw": first_drift,
                            "Dw_c_meas": Dw_c_meas, "two_K": two_K,
                            "err": abs(Dw_c_meas - two_K)},
        "resonance_routing": {"plv_query_matched": plv_qm, "plv_query_mismatched": plv_qs,
                              "routes_by_resonance": bool(routes)},
    }
    all_pass = bool(lock1 and lock2 and (not lock3) and
                    abs(Dw_c_meas - two_K) <= 0.10 and routes)
    out["ALL_PASS"] = all_pass
    print("-" * 78)
    print(f"SPOT-CHECK ALL_PASS = {all_pass}  (mechanism LIVE: matched locks, mismatched drifts, "
          f"tongue==2K, resonance routes)")
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "resonance_arnold_demo_results.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"wrote {os.path.join(here, 'resonance_arnold_demo_results.json')}")
    return all_pass


if __name__ == "__main__":
    run()
