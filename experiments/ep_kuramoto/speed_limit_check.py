#!/usr/bin/env python3
"""
THE SPEED-LIMIT CHECK — empirical test of the T4 speed-limit theorem
(docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md Part 2) against the EXISTING
sigma_dot_results.json T4-scoping trajectories, reconstructed bit-exactly.

THE BOUND UNDER TEST (Theorem B of the companion doc). For overdamped Langevin
at fixed (clamp, K, T) on the free torus, with L any C^1 observable:

    |d<L>/dt|  <=  sqrt( <|v|^2>  *  <|grad_theta L|^2> ),
    <|v|^2>  =  T * sigma_dot_TOT,     v = -grad U - T grad ln rho.

Integrated over a span S at fixed parameters (Cauchy-Schwarz in time):

    |Delta<L>|_S  <=  sqrt( (Q_S + T*DeltaS_sys,S) * X_S ),
    X_S = int_S <|grad_theta L|^2> dt,     Q_S = heat into bath over S.

MEDIUM form (what the sigma-dot instrument measures): drop T*DeltaS_sys under
the ORDERING hypothesis DeltaS_sys <= 0:

    |Delta<L>|_S  <=  sqrt( Q_S * X_S )          [medium form, CONDITIONAL]

The medium form is conditional: a violation is EITHER discretization/derivation
error OR a genuine DeltaS_sys > 0 span (system Shannon entropy increased). The
T=0 check has no such escape: at T=0, <|v|^2> = Q_dot EXACTLY (v = -grad U,
Q_dot = |grad U|^2), so the bound is unconditional Cauchy-Schwarz along the
deterministic path -> any violation beyond O(dt) discretization is an ERROR.

WHAT IS RUN
  PART 0   Bit-exact reconstruction of all 7 scoping arms (same seeds
           1000+i, same rng draw order as sigma_dot_instrument.train_arm),
           with supplementary per-epoch per-pattern recorders the frozen JSON
           lacks: X_full / X_meas (int |grad_theta C|^2 dt over the full
           segment / the measure window), Q_meas (measure-window heat),
           C_end (endpoint cost), half-window cost means (fluctuation proxy),
           int C dt (for the |grad C|^2 <= 2C invariant).
           ANCHOR GATE (SV1): reconstructed ledgers (loss, Q_free, Q_plus,
           Q_minus, W_K, W_switch, gnorm2, closure_max) match the stored JSON
           to <= 1e-12 relative. Only then do the new recorders describe THE
           EXISTING data rather than a new run.
  CHECK-1  (SV2) invariant X_full <= 2 * int C dt (pointwise |grad C|^2 <= 2C:
           sin^2(d) = 2(1-cos d) - (1-cos d)^2 <= 2(1-cos d), summed over
           outputs; exact up to float).
  CHECK-2  (SV3) T=0 endpoint Cauchy-Schwarz, per epoch x pattern:
           |C_end[e]-C_end[e-1]| <= sqrt(Q_full[e] * X_full[e]).
           Span = exactly segment e (the K-quench at epoch start moves no
           theta and C is K-independent). HARD GATE: max ratio <= 1 + TOL_DT.
  CHECK-3  (SV4) all T, window-mean span check (companion doc Cor. B3: the
           difference of consecutive measure-window averages is majorized by
           the span integral with weight <= 1; span = measure window of e-1
           plus full segment of e):
             batch:      |lossbar[e]-lossbar[e-1]|
                           <= (1/P) sqrt( max(Q_span,0) * X_span ),
             per-pattern analogue with per-pattern spans.
           Violations counted and attributed against a half-window-split
           fluctuation proxy (single-trajectory data: the ensemble <.> is
           proxied by the time average — stated limitation).
  CHECK-4  (SV5) block corollary on the scoping's own 10-epoch blocks:
           -DeltaL_block <= (1/P) sqrt(Q_span_block * X_span_block), and the
           eta-form eta_block = -dL/Q_tot <= RHS/Q_tot — including the
           max-block arm T=0.01 (stored max_block_ratio 0.668).
  CHECK-5  (SV6) SUPPLEMENTARY ENSEMBLE ARMS (new trajectories, labeled so):
           closed-loop EP training with M clones per pattern at T in ENS_T to
           generate a K schedule, then an OPEN-LOOP fresh-seed ensemble pass
           under the frozen K schedule -> true ensemble averages on both
           sides (the theorem's <.> is real here, not a time-average proxy);
           endpoint epoch + block checks with 3-SE attribution.

Everything in this script is EMPIRICAL; the theorem it checks is paper-level
(companion doc). Run:  python3 speed_limit_check.py   (from this directory)
Writes speed_limit_results.json next to itself. EXITS 0 iff SV1-SV3 PASS and
SV4-SV6 contain no unattributable violation.
"""

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import sigma_dot_instrument as sdi  # noqa: E402  (module-level: rebuilds the exact task)

W0 = sdi.W0
INPUTS, TARGETS, THETA_INITS = sdi.INPUTS, sdi.TARGETS, sdi.THETA_INITS
FREE_MASK = sdi.FREE_MASK
IN_IDX, OUT_IDX = sdi.IN_IDX, sdi.OUT_IDX
PI_, PJ_ = sdi.PI_, sdi.PJ_
N = sdi.N
P = sdi.N_PATTERNS
N_OUT = len(OUT_IDX)

EPOCHS = sdi.TRAIN_EPOCHS          # 150
BETA = sdi.TRAIN_BETA              # 0.1
LR = sdi.TRAIN_LR                  # 0.05
DT = sdi.TRAIN_DT                  # 0.01
N_SETTLE, N_MEAS = sdi.N_SETTLE, sdi.N_MEAS   # 1000, 1000
T_SWEEP = sdi.T_SWEEP
BLOCK = sdi.BLOCK                  # 10
TAU_SEG = (N_SETTLE + N_MEAS) * DT             # 20.0
TAU_MEAS = N_MEAS * DT                          # 10.0

TOL_DT = 0.05          # O(dt) discretization headroom for the T=0 hard gate
ANCHOR_RTOL = 1e-12    # bit-exactness gate (0.0 expected)

ENS_T = [0.01, 0.3]
ENS_M = 24             # clones per pattern
ENS_EPOCHS = 50
ENS_SEED_CLOSED = 555000
ENS_SEED_OPEN = 777000


# ----------------------------------------------------------------------------
# Instrumented Langevin segment: IDENTICAL rng consumption and float ops for
# theta/Q as sdi.langevin_segment (one standard_normal(theta.shape) per step
# iff T>0; dth, gmid, Q, theta updated with the same expressions in the same
# order), plus recorders that touch no rng and never feed back into theta.
# ----------------------------------------------------------------------------
def langevin_segment_x(theta, u_fn, g_fn, T, dt, n_steps, free_mask, rng,
                       targets, n_meas):
    B = theta.shape[0]
    theta = theta.copy()
    Q = np.zeros(B)
    U0 = u_fn(theta)
    acc, n_acc = None, 0
    noise_scale = np.sqrt(2.0 * T * dt) if T > 0 else 0.0

    Q_meas = np.zeros(B)
    X_full = np.zeros(B)
    X_meas = np.zeros(B)
    C_int = np.zeros(B)
    half = n_meas // 2
    c_h1 = np.zeros(B)
    c_h2 = np.zeros(B)
    n_h1 = n_h2 = 0

    for step in range(n_steps):
        g = g_fn(theta) * free_mask
        dth = -g * dt
        if T > 0:
            dth = dth + noise_scale * (rng.standard_normal(theta.shape) * free_mask)
        gmid = g_fn(theta + 0.5 * dth)
        dq = -np.sum(gmid * dth, axis=-1)
        Q += dq
        theta = theta + dth
        in_meas = step >= n_steps - n_meas
        # ---- identical-to-stored measurement accumulation (bit-exact path) --
        if in_meas:
            m = np.concatenate(
                [sdi.net_cost(theta, targets)[:, None], sdi.net_dHdW(theta)], axis=1)
            acc = m if acc is None else acc + m
            n_acc += 1
        # ---- supplementary recorders (no rng, no feedback) ------------------
        s2 = np.sum(np.sin(theta[:, OUT_IDX] - targets) ** 2, axis=1)
        c = np.sum(1.0 - np.cos(theta[:, OUT_IDX] - targets), axis=1)
        X_full += s2 * dt
        C_int += c * dt
        if in_meas:
            Q_meas += dq
            X_meas += s2 * dt
            k = step - (n_steps - n_meas)
            if k < half:
                c_h1 += c
                n_h1 += 1
            else:
                c_h2 += c
                n_h2 += 1

    out = {
        "theta": theta, "Q": Q, "closure": (u_fn(theta) - U0) + Q,
        "meas": acc / max(n_acc, 1),
        "Q_meas": Q_meas, "X_full": X_full, "X_meas": X_meas, "C_int": C_int,
        "C_end": np.sum(1.0 - np.cos(theta[:, OUT_IDX] - targets), axis=1),
        "c_half1": c_h1 / max(n_h1, 1), "c_half2": c_h2 / max(n_h2, 1),
    }
    return out


# ----------------------------------------------------------------------------
# Bit-exact re-run of sdi.train_arm with the instrumented free segment.
# Draw order per epoch: free segment, then +beta, then -beta (as stored).
# ----------------------------------------------------------------------------
def train_arm_x(T, seed, epochs=EPOCHS, theta0=None, inputs=None, targets=None,
                collect_W=False, lr=LR):
    rng = np.random.default_rng(seed)
    W = W0.copy()
    if theta0 is None:
        theta = THETA_INITS.copy()
        theta[:, IN_IDX] = INPUTS
        targets = TARGETS
    else:
        theta = theta0.copy()
        theta[:, IN_IDX] = inputs
    n_steps = N_SETTLE + N_MEAS

    keys_led = ("loss", "Q_free", "Q_plus", "Q_minus", "W_K", "W_switch",
                "gnorm2", "closure_max")
    led = {k: [] for k in keys_led}
    extra = {k: [] for k in ("loss_pat", "Q_full_pat", "Q_meas_pat",
                             "X_full_pat", "X_meas_pat", "C_int_pat",
                             "C_end_pat", "c_h1_pat", "c_h2_pat")}
    W_list = []
    g_prev = None
    for epoch in range(epochs):
        W_K = 0.0
        if g_prev is not None:
            dW = np.zeros((N, N))
            dW[PI_, PJ_] = -lr * g_prev
            dW[PJ_, PI_] = -lr * g_prev
            U_before = sdi.net_U(theta, W, 0.0, None)
            W = W + dW
            W_K = float(np.sum(sdi.net_U(theta, W, 0.0, None) - U_before))
        if collect_W:
            W_list.append(W.copy())

        seg_f = langevin_segment_x(theta, lambda t: sdi.net_U(t, W, 0.0, None),
                                   lambda t: sdi.net_gradU(t, W, 0.0, None),
                                   T, DT, n_steps, FREE_MASK, rng,
                                   targets, N_MEAS)
        theta = seg_f["theta"]
        loss = float(np.mean(seg_f["meas"][:, 0]))
        clos = [float(np.max(np.abs(seg_f["closure"])))]

        avg_dHdW = {}
        W_sw = 0.0
        for s in (+1.0, -1.0):
            b = s * BETA
            W_sw += float(np.sum(b * sdi.net_cost(theta, targets)))
            seg_n = sdi.langevin_segment(theta.copy(),
                                         lambda t: sdi.net_U(t, W, b, targets),
                                         lambda t: sdi.net_gradU(t, W, b, targets),
                                         T, DT, n_steps, FREE_MASK, rng,
                                         measure_fn=lambda t: sdi.net_dHdW(t),
                                         n_meas=N_MEAS)
            avg_dHdW[s] = seg_n["meas"]
            clos.append(float(np.max(np.abs(seg_n["closure"]))))
            if s > 0:
                Q_plus = float(np.sum(seg_n["Q"]))
            else:
                Q_minus = float(np.sum(seg_n["Q"]))

        g_pat = (avg_dHdW[+1.0] - avg_dHdW[-1.0]) / (2.0 * BETA)
        g_prev = np.mean(g_pat, axis=0)

        led["loss"].append(loss)
        led["Q_free"].append(float(np.sum(seg_f["Q"])))
        led["Q_plus"].append(Q_plus)
        led["Q_minus"].append(Q_minus)
        led["W_K"].append(W_K)
        led["W_switch"].append(W_sw)
        led["gnorm2"].append(float(np.dot(g_prev, g_prev)))
        led["closure_max"].append(max(clos))

        extra["loss_pat"].append(seg_f["meas"][:, 0].copy())
        extra["Q_full_pat"].append(seg_f["Q"].copy())
        extra["Q_meas_pat"].append(seg_f["Q_meas"].copy())
        extra["X_full_pat"].append(seg_f["X_full"].copy())
        extra["X_meas_pat"].append(seg_f["X_meas"].copy())
        extra["C_int_pat"].append(seg_f["C_int"].copy())
        extra["C_end_pat"].append(seg_f["C_end"].copy())
        extra["c_h1_pat"].append(seg_f["c_half1"].copy())
        extra["c_h2_pat"].append(seg_f["c_half2"].copy())
    extra = {k: np.array(v) for k, v in extra.items()}
    return led, extra, W_list


# ----------------------------------------------------------------------------
# Checks
# ----------------------------------------------------------------------------
def anchor_compare(led, stored_led):
    keys = ("loss", "Q_free", "Q_plus", "Q_minus", "W_K", "W_switch",
            "gnorm2", "closure_max")
    worst = 0.0
    n_exact = 0
    n_tot = 0
    for k in keys:
        a = np.array(led[k])
        b = np.array(stored_led[k])
        n_tot += a.size
        n_exact += int(np.sum(a == b))
        denom = np.maximum(np.abs(b), 1e-300)
        rel = np.max(np.abs(a - b) / denom) if a.size else 0.0
        worst = max(worst, float(rel))
    return worst, n_exact, n_tot


def check_t0_endpoint(extra):
    """T=0: |C_end[e]-C_end[e-1]| <= sqrt(Q_full[e] * X_full[e]), per pattern."""
    C_end = extra["C_end_pat"]      # (E, P)
    Q = extra["Q_full_pat"]
    X = extra["X_full_pat"]
    rows = []
    max_ratio = 0.0
    n_checked = n_viol = 0
    for e in range(1, C_end.shape[0]):
        for p in range(P):
            lhs = abs(C_end[e, p] - C_end[e - 1, p])
            rhs = np.sqrt(max(Q[e, p], 0.0) * X[e, p])
            if rhs < 1e-14:
                if lhs > 1e-12:
                    n_viol += 1
                    rows.append({"epoch": e, "pattern": p, "lhs": lhs,
                                 "rhs": rhs, "ratio": None})
                continue
            r = lhs / rhs
            n_checked += 1
            if r > max_ratio:
                max_ratio = r
                argmax = {"epoch": e, "pattern": p, "lhs": float(lhs),
                          "rhs": float(rhs), "ratio": float(r)}
            if r > 1.0 + TOL_DT:
                n_viol += 1
                rows.append({"epoch": e, "pattern": p, "lhs": float(lhs),
                             "rhs": float(rhs), "ratio": float(r)})
    return {"n_checked": n_checked, "n_violations_beyond_tol": n_viol,
            "max_ratio": float(max_ratio), "max_ratio_at": argmax,
            "tol": 1.0 + TOL_DT, "violations": rows[:20]}


def span_quantities(extra, e):
    """Span for |lossbar[e]-lossbar[e-1]|: measure window of e-1 + full seg e."""
    Q_span_pat = extra["Q_meas_pat"][e - 1] + extra["Q_full_pat"][e]
    X_span_pat = extra["X_meas_pat"][e - 1] + extra["X_full_pat"][e]
    return Q_span_pat, X_span_pat


def check_window_span(led, extra):
    """CHECK-3: batch + per-pattern medium-form window checks, all epochs."""
    loss = np.array(led["loss"])
    loss_pat = extra["loss_pat"]
    noise = 0.5 * np.abs(np.mean(extra["c_h1_pat"], axis=1)
                         - np.mean(extra["c_h2_pat"], axis=1))   # batch proxy
    E = len(loss)
    out = {"batch": {"n_hold": 0, "n_viol": 0, "n_na_Qneg": 0,
                     "max_ratio": 0.0, "violations": []},
           "per_pattern": {"n_hold": 0, "n_viol": 0, "n_na_Qneg": 0,
                           "max_ratio": 0.0, "n_viol_unattributable": 0,
                           "violations": []},
           "epoch_table": []}
    for e in range(1, E):
        Q_sp, X_sp = span_quantities(extra, e)
        # batch form
        lhs = abs(loss[e] - loss[e - 1])
        Qb, Xb = float(np.sum(Q_sp)), float(np.sum(X_sp))
        noise3 = 3.0 * float(np.sqrt(noise[e] ** 2 + noise[e - 1] ** 2))
        if Qb <= 0.0:
            out["batch"]["n_na_Qneg"] += 1
            out["epoch_table"].append({"epoch": e, "lhs": lhs, "rhs": None,
                                       "Q_span": Qb, "status": "NA_Qneg"})
        else:
            rhs = np.sqrt(Qb * Xb) / P
            r = lhs / rhs if rhs > 0 else np.inf
            out["batch"]["max_ratio"] = max(out["batch"]["max_ratio"], float(r))
            status = "hold" if r <= 1.0 else "VIOL"
            if r <= 1.0:
                out["batch"]["n_hold"] += 1
            else:
                out["batch"]["n_viol"] += 1
                out["batch"]["violations"].append(
                    {"epoch": e, "lhs": float(lhs), "rhs": float(rhs),
                     "ratio": float(r), "noise3": noise3,
                     "attributable_to_noise": bool(lhs - rhs <= noise3)})
            out["epoch_table"].append({"epoch": e, "lhs": float(lhs),
                                       "rhs": float(rhs), "ratio": float(r),
                                       "Q_span": Qb, "X_span": Xb,
                                       "status": status})
        # per-pattern form
        for p in range(P):
            lhs_p = abs(loss_pat[e, p] - loss_pat[e - 1, p])
            if Q_sp[p] <= 0.0:
                out["per_pattern"]["n_na_Qneg"] += 1
                continue
            rhs_p = np.sqrt(Q_sp[p] * X_sp[p])
            r = lhs_p / rhs_p if rhs_p > 0 else np.inf
            out["per_pattern"]["max_ratio"] = max(out["per_pattern"]["max_ratio"],
                                                  float(r))
            if r <= 1.0:
                out["per_pattern"]["n_hold"] += 1
            else:
                out["per_pattern"]["n_viol"] += 1
                nz = 0.5 * abs(extra["c_h1_pat"][e, p] - extra["c_h2_pat"][e, p])
                nz0 = 0.5 * abs(extra["c_h1_pat"][e - 1, p]
                                - extra["c_h2_pat"][e - 1, p])
                noise3p = 3.0 * float(np.sqrt(nz ** 2 + nz0 ** 2))
                attributable = bool(lhs_p - rhs_p <= noise3p)
                if not attributable:
                    out["per_pattern"]["n_viol_unattributable"] += 1
                out["per_pattern"]["violations"].append(
                    {"epoch": e, "pattern": p, "lhs": float(lhs_p),
                     "rhs": float(rhs_p), "ratio": float(r),
                     "noise3": noise3p, "attributable_to_noise": attributable})
    out["per_pattern"]["violations"] = out["per_pattern"]["violations"][:40]
    out["batch"]["violations"] = out["batch"]["violations"][:40]
    return out


def check_blocks(led, extra, stored_arm):
    """CHECK-4: block corollary against the scoping's own 10-epoch blocks."""
    loss = np.array(led["loss"])
    E = len(loss)
    nb = (E - 1) // BLOCK
    rows = []
    for b in range(nb):
        lo, hi = b * BLOCK, min((b + 1) * BLOCK, E - 1)
        lhs = abs(loss[hi] - loss[lo])
        Q_sp = float(np.sum(extra["Q_meas_pat"][lo])
                     + np.sum(extra["Q_full_pat"][lo + 1:hi + 1]))
        X_sp = float(np.sum(extra["X_meas_pat"][lo])
                     + np.sum(extra["X_full_pat"][lo + 1:hi + 1]))
        rhs = np.sqrt(max(Q_sp, 0.0) * X_sp) / P
        stored_blk = stored_arm["blocks"][b]
        eta_stored = stored_blk["ratio"]
        Q_tot_blk = stored_blk["Q_diss"]
        rows.append({
            "epochs": [lo, hi], "lhs_absdL": float(lhs), "rhs": float(rhs),
            "ratio": float(lhs / rhs) if rhs > 0 else None,
            "Q_span_free": Q_sp, "X_span": X_sp,
            "eta_stored_totalQ": eta_stored,
            "eta_bound_totalQ": float(rhs / Q_tot_blk) if Q_tot_blk > 0 else None,
            "holds": bool(lhs <= rhs) if rhs > 0 else None,
        })
    return rows


# ----------------------------------------------------------------------------
# Ensemble arms (CHECK-5): closed-loop generator + open-loop verifier
# ----------------------------------------------------------------------------
def ensemble_closed(T, seed):
    theta0 = np.tile(THETA_INITS, (ENS_M, 1))
    inputs = np.tile(INPUTS, (ENS_M, 1))
    targets = np.tile(TARGETS, (ENS_M, 1))
    led, extra, W_list = train_arm_x(T, seed, epochs=ENS_EPOCHS, theta0=theta0,
                                     inputs=inputs, targets=targets,
                                     collect_W=True)
    return led, extra, W_list


def ensemble_open(T, seed, W_list):
    """Open-loop pass: fresh clones, frozen K schedule, free segments only."""
    rng = np.random.default_rng(seed)
    theta = np.tile(THETA_INITS, (ENS_M, 1))
    theta[:, IN_IDX] = np.tile(INPUTS, (ENS_M, 1))
    targets = np.tile(TARGETS, (ENS_M, 1))
    n_steps = N_SETTLE + N_MEAS
    recs = {k: [] for k in ("loss_pat", "Q_full_pat", "Q_meas_pat",
                            "X_full_pat", "X_meas_pat", "C_end_pat")}
    for e in range(ENS_EPOCHS):
        W = W_list[e]
        seg = langevin_segment_x(theta, lambda t: sdi.net_U(t, W, 0.0, None),
                                 lambda t: sdi.net_gradU(t, W, 0.0, None),
                                 T, DT, n_steps, FREE_MASK, rng,
                                 targets, N_MEAS)
        theta = seg["theta"]
        recs["loss_pat"].append(seg["meas"][:, 0].copy())
        recs["Q_full_pat"].append(seg["Q"].copy())
        recs["Q_meas_pat"].append(seg["Q_meas"].copy())
        recs["X_full_pat"].append(seg["X_full"].copy())
        recs["X_meas_pat"].append(seg["X_meas"].copy())
        recs["C_end_pat"].append(seg["C_end"].copy())
    return {k: np.array(v).reshape(ENS_EPOCHS, ENS_M, P) for k, v in recs.items()}


def check_ensemble(rec):
    """Endpoint per-epoch and per-block ensemble checks with 3-SE attribution."""
    Cend = rec["C_end_pat"]                     # (E, M, P)
    Cm = Cend.mean(axis=1)                      # (E, P)
    Cs = Cend.std(axis=1, ddof=1) / np.sqrt(ENS_M)
    Qm = rec["Q_full_pat"].mean(axis=1)
    Xm = rec["X_full_pat"].mean(axis=1)
    E = Cm.shape[0]
    ep = {"n_hold": 0, "n_viol": 0, "n_na_Qneg": 0,
          "n_viol_beyond_3se": 0, "max_ratio": 0.0, "violations": []}
    for e in range(1, E):
        for p in range(P):
            lhs = abs(Cm[e, p] - Cm[e - 1, p])
            se3 = 3.0 * float(np.sqrt(Cs[e, p] ** 2 + Cs[e - 1, p] ** 2))
            if Qm[e, p] <= 0.0:
                ep["n_na_Qneg"] += 1
                continue
            rhs = float(np.sqrt(Qm[e, p] * Xm[e, p]))
            r = lhs / rhs if rhs > 0 else np.inf
            ep["max_ratio"] = max(ep["max_ratio"], float(r))
            if lhs <= rhs:
                ep["n_hold"] += 1
            else:
                ep["n_viol"] += 1
                beyond = bool(lhs - rhs > se3)
                if beyond:
                    ep["n_viol_beyond_3se"] += 1
                ep["violations"].append({"epoch": e, "pattern": p,
                                         "lhs": float(lhs), "rhs": rhs,
                                         "ratio": float(r), "se3": se3,
                                         "beyond_3se": beyond})
    ep["violations"] = ep["violations"][:40]
    # blocks of 10 epochs, endpoint form; span heat/X additive over segments
    blocks = []
    for lo in range(0, E - 1, BLOCK):
        hi = min(lo + BLOCK, E - 1)
        for p in range(P):
            lhs = abs(Cm[hi, p] - Cm[lo, p])
            Q_sp = float(np.sum(Qm[lo + 1:hi + 1, p]))
            X_sp = float(np.sum(Xm[lo + 1:hi + 1, p]))
            se3 = 3.0 * float(np.sqrt(Cs[hi, p] ** 2 + Cs[lo, p] ** 2))
            if Q_sp <= 0:
                blocks.append({"epochs": [lo, hi], "pattern": p, "status": "NA_Qneg"})
                continue
            rhs = float(np.sqrt(Q_sp * X_sp))
            blocks.append({"epochs": [lo, hi], "pattern": p, "lhs": float(lhs),
                           "rhs": rhs, "ratio": float(lhs / rhs) if rhs > 0 else None,
                           "holds": bool(lhs <= rhs),
                           "beyond_3se": bool(lhs - rhs > se3)})
    return ep, blocks


# ----------------------------------------------------------------------------
def main():
    t0 = time.time()
    stored = json.load(open(os.path.join(HERE, "sigma_dot_results.json")))
    stored_arms = stored["scoping_T4"]["arms"]

    results = {"provenance": {
        "reference_json": "sigma_dot_results.json (frozen scoping run)",
        "reconstruction": "bit-exact re-run of sigma_dot_instrument.train_arm "
                          "(same seeds 1000+i, same rng draw order) with "
                          "supplementary recorders X=int|grad_theta C|^2 dt, "
                          "Q_meas, C_end, int C dt, half-window means",
        "bound": "|Delta<L>|_S <= sqrt(Q_S * X_S)  [medium form; total form "
                 "adds T*DeltaS_sys — see ADIABATIC_SPEEDLIMIT_2026-07-04.md]",
        "config": {"epochs": EPOCHS, "beta": BETA, "lr": LR, "dt": DT,
                   "n_settle": N_SETTLE, "n_meas": N_MEAS, "T_sweep": T_SWEEP,
                   "tol_dt": TOL_DT, "ens_T": ENS_T, "ens_M": ENS_M,
                   "ens_epochs": ENS_EPOCHS},
    }, "arms": {}}

    print("=" * 78)
    print("PART 0 + CHECKS 1-4: bit-exact reconstruction of the 7 scoping arms")
    print("=" * 78)
    anchor_worst_all = 0.0
    inv_ok_all = True
    for i, T in enumerate(T_SWEEP):
        ta = time.time()
        led, extra, _ = train_arm_x(T, seed=1000 + i)
        worst, n_exact, n_tot = anchor_compare(led, stored_arms[str(T)]["ledger"])
        anchor_worst_all = max(anchor_worst_all, worst)
        # CHECK-1 invariant
        inv_margin = float(np.max(extra["X_full_pat"] - 2.0 * extra["C_int_pat"]))
        inv_ok = bool(np.all(extra["X_full_pat"]
                             <= 2.0 * extra["C_int_pat"] * (1 + 1e-9) + 1e-12))
        inv_ok_all = inv_ok_all and inv_ok
        arm_out = {
            "T": T,
            "anchor": {"max_rel_diff": worst, "n_exact": n_exact, "n_total": n_tot},
            "invariant_X_le_2Cint": {"ok": inv_ok, "max_margin": inv_margin},
            "window_span_check": check_window_span(led, extra),
            "blocks_check": check_blocks(led, extra, stored_arms[str(T)]),
        }
        if T == 0.0:
            arm_out["t0_endpoint_check"] = check_t0_endpoint(extra)
            # keep the T=0 per-pattern arrays for full reproducibility
            arm_out["t0_arrays"] = {
                "C_end_pat": extra["C_end_pat"].tolist(),
                "Q_full_pat": extra["Q_full_pat"].tolist(),
                "X_full_pat": extra["X_full_pat"].tolist(),
            }
        results["arms"][str(T)] = arm_out
        w = arm_out["window_span_check"]["batch"]
        print(f"  T={T:<6}: anchor max-rel {worst:.1e} ({n_exact}/{n_tot} exact)  "
              f"batch window: {w['n_hold']} hold / {w['n_viol']} viol / "
              f"{w['n_na_Qneg']} NA(Q<0), max ratio {w['max_ratio']:.4f}  "
              f"[{time.time() - ta:.0f}s]")
        if T == 0.0:
            t0c = arm_out["t0_endpoint_check"]
            print(f"           T=0 endpoint C-S: {t0c['n_checked']} checked, "
                  f"max ratio {t0c['max_ratio']:.6f}, "
                  f"violations beyond {t0c['tol']}: {t0c['n_violations_beyond_tol']}")

    print("\n" + "=" * 78)
    print(f"CHECK-5: ensemble arms (supplementary NEW runs; M={ENS_M} clones, "
          f"{ENS_EPOCHS} epochs, T in {ENS_T})")
    print("=" * 78)
    results["ensemble"] = {}
    for j, T in enumerate(ENS_T):
        ta = time.time()
        led_c, extra_c, W_list = ensemble_closed(T, ENS_SEED_CLOSED + j)
        rec = ensemble_open(T, ENS_SEED_OPEN + j, W_list)
        ep, blocks = check_ensemble(rec)
        results["ensemble"][str(T)] = {
            "T": T, "M": ENS_M, "epochs": ENS_EPOCHS,
            "closed_loop_loss": [float(x) for x in led_c["loss"]],
            "open_loop_epoch_check": ep,
            "open_loop_block_check": blocks,
        }
        nb_viol = sum(1 for b in blocks if b.get("holds") is False)
        nb_beyond = sum(1 for b in blocks if b.get("beyond_3se"))
        print(f"  T={T:<5}: closed-loop loss {led_c['loss'][0]:.4f} -> "
              f"{led_c['loss'][-1]:.4f}; open-loop epoch check: {ep['n_hold']} hold "
              f"/ {ep['n_viol']} viol ({ep['n_viol_beyond_3se']} beyond 3SE) / "
              f"{ep['n_na_Qneg']} NA; max ratio {ep['max_ratio']:.4f}; "
              f"blocks: {nb_viol} viol ({nb_beyond} beyond 3SE)  "
              f"[{time.time() - ta:.0f}s]")

    # ------------------------------------------------------------------ verdicts
    print("\n" + "=" * 78)
    print("VERDICTS")
    print("=" * 78)
    t0arm = results["arms"]["0.0"]
    sv1 = bool(anchor_worst_all <= ANCHOR_RTOL)
    sv2 = bool(inv_ok_all)
    sv3 = bool(t0arm["t0_endpoint_check"]["n_violations_beyond_tol"] == 0)
    # SV4: every trajectory-proxy violation (batch or per-pattern) attributable
    sv4 = True
    sv4_detail = []
    for T in T_SWEEP:
        w = results["arms"][str(T)]["window_span_check"]
        for v in w["batch"]["violations"]:
            if not v["attributable_to_noise"]:
                sv4 = False
                sv4_detail.append(("batch", T, v))
        if w["per_pattern"]["n_viol_unattributable"] > 0:
            sv4 = False
            sv4_detail.append(("per_pattern", T,
                               w["per_pattern"]["n_viol_unattributable"]))
    # SV5: block corollary holds on every block with Q_span > 0
    sv5 = True
    for T in T_SWEEP:
        for b in results["arms"][str(T)]["blocks_check"]:
            if b["holds"] is False:
                sv5 = False
    # SV6: ensemble open-loop — no violation beyond 3 SE
    sv6 = True
    for T in ENS_T:
        e = results["ensemble"][str(T)]
        if e["open_loop_epoch_check"]["n_viol_beyond_3se"] > 0:
            sv6 = False
        if any(b.get("beyond_3se") for b in e["open_loop_block_check"]):
            sv6 = False

    vd = {
        "SV1_anchor_bitexact_reconstruction": sv1,
        "SV1_detail": f"max rel diff across 7 arms x 8 ledger arrays = "
                      f"{anchor_worst_all:.3e} (gate {ANCHOR_RTOL})",
        "SV2_invariant_gradL2_le_2C": sv2,
        "SV3_T0_endpoint_cauchy_schwarz": sv3,
        "SV3_detail": f"max ratio {t0arm['t0_endpoint_check']['max_ratio']:.6f} "
                      f"(gate {1 + TOL_DT}); a violation here = discretization "
                      f"or derivation error",
        "SV4_medium_form_window_all_T_no_unattributable_violation": sv4,
        "SV5_block_corollary_all_blocks": sv5,
        "SV6_ensemble_no_violation_beyond_3SE": sv6,
    }
    for k, v in vd.items():
        if k.endswith("_detail"):
            print(f"      {v}")
        else:
            print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    results["verdicts"] = vd
    results["runtime_seconds"] = round(time.time() - t0, 1)

    out = os.path.join(HERE, "speed_limit_results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=1)
    print(f"\nresults written to {out} ({results['runtime_seconds']} s)")
    all_pass = all(v for k, v in vd.items() if not k.endswith("_detail"))
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
