#!/usr/bin/env python3
"""
THE OMEGA-RESTORED VEHICLE TEST — does putting omega back open a harmonic-sector
memory (a marginal circulation) that the omega=0 vehicle lacks?  (2026-07-04)

Implements the FROZEN pre-registration OMEGA_VEHICLE_PREREG_2026-07-04.md (git
committed BEFORE this launch, gate cleared). Reuses the FROZEN ep_vehicle.py
physics primitives (grad_theta / hess_vec / step_of / hessian_free / make_weights /
settle) and mirrors bridge_test.py's carry-map / oracle / JVP machinery, WITHOUT
modifying either file. The ONLY dynamical change (prereg §3.0): add omega to the
free drift  ->  theta <- theta + tau*(omega_free - grad)  and sweep the internal
anchor a_int (a_out=0.25 fixed).

Sweeps (prereg §3.0):  sigma_omega in {0, 0.1, 0.25, 0.5, 1.0, 1.5, 3.0}
                       a_int in {0.25, 0.05, 0},  seeds {42,43,44},  T=0 deterministic.

Predictions measured vs the sigma_omega=0 SAME-ANCHOR baseline (honest gap #3):
  (a) carry-map Jacobian near-UNIT eigenvalue  (M_a = mean|lambda_lead|)
  (b) barrier-free persistence  (T=0 live-current vs frozen-winding; drive vs barrier)
  (c) ||cross||/||diag||  and  cos(forward eligibility, oracle cross)
  (d) NULL falsifier
  SAME-WORD GUARD (PARAMOUNT): modulus-1 precision + rotational-sector alignment +
      NESS-current-content-vanishes-at-omega=0.  Any (a)-PASS is VOID unless it clears.

EMPIRICAL/EXPLORATORY: omega!=0 breaks the E1/FiniteTempEP gradient premises
(EP_KURAMOTO_2026-07-02.md §2.3e) so the kernel no-backprop guarantees do NOT transfer.

Run:  python3 omega_vehicle_test.py            # full grid, 3 seeds
      python3 omega_vehicle_test.py --smoke     # 1 seed, coarse grid
"""

import argparse
import json
import math
import os
import time

import numpy as np

import ep_vehicle as V   # FROZEN — imported, never mutated

# ---- frozen handles (from ep_vehicle) --------------------------------------
N, P = V.N, V.P_DIM
IN, FREE, OUT = V.IN_IDX, V.FREE_IDX, V.OUT_IDX
ANCHOR = V.ANCHOR                       # 0.25
PI_, PJ_ = V.PI_, V.PJ_
FREE_MASK = V.FREE_MASK
cos_sim, rel_err = V.cos_sim, V.rel_err

OSET = set(OUT.tolist())
INT_IDX = np.array([i for i in FREE if i not in OSET])        # global 8..23 (16 internal)
FREE_L = len(FREE)                                            # 24
FREE_LIST = FREE.tolist()
INT_LOCAL = np.array([FREE_LIST.index(i) for i in INT_IDX])   # 0..15 within free block
OUT_LOCAL = np.array([FREE_LIST.index(i) for i in OUT])       # 16..23 within free block


# ============================================================================
# OMEGA-RESTORED PHYSICS — anchor-aware, omega added.  (prereg §3.0, (star))
# ============================================================================
def make_omega(seed, sigma):
    """omega_i ~ N(0, sigma^2), free coords only (IN clamped -> omega=0). Frozen sub-seed."""
    rng = np.random.default_rng(seed + 20260704)
    om = np.zeros(N)
    om[FREE] = rng.normal(0.0, sigma, size=FREE_L) if sigma > 0 else 0.0
    return om


def grad_omega(W, theta, omega, a_int, beta=0.0, psi=None):
    """g_eff = dH/dtheta + anchor_correction - omega, on all coords; IN masked by caller.
    Reuses ep_vehicle.grad_theta verbatim (coupling + 0.25*s*FREE_MASK + beta on OUT),
    then re-tunes the INTERNAL anchor from 0.25 to a_int, then subtracts omega."""
    g = V.grad_theta(W, theta, beta, psi)          # coupling + ANCHOR*s*FREE_MASK (+beta OUT)
    if a_int != ANCHOR:
        s = np.sin(theta)
        g[INT_IDX] += (a_int - ANCHOR) * s[INT_IDX]
    g[IN] = 0.0
    return g - omega                               # omega[IN]=0; (star): thetadot = omega - g


def settle_omega(W, theta0, omega, a_int, n, beta=0.0, psi=None, store=False):
    """omega-restored settle:  theta <- theta - step*(g - omega)  on free coords.
    NOT a gradient descent when omega!=0 (adds the harmonic 1-form). No convergence
    guaranteed; run n fixed steps. Identical step size to ep_vehicle.settle_n."""
    step = V.step_of(W, beta)
    th = theta0.copy()
    traj = [th.copy()] if store else None
    for _ in range(n):
        g = grad_omega(W, th, omega, a_int, beta, psi)
        g[IN] = 0.0
        th = th - step * g
        if store:
            traj.append(th.copy())
    if store:
        return th, np.array(traj), step
    return th, step


def hess_matmul(W, theta, Vmat, a_int):
    """H_FF(theta) @ Vmat, columnwise, anchor-tuned. omega is CONSTANT so it drops out
    of the linearization (dg_eff/dtheta = Hessian, independent of omega). Reuses the
    exact ep_vehicle.hess_vec algebra (matvec form) vectorized over columns."""
    c, s = np.cos(theta), np.sin(theta)
    hdiag = c * (W @ c) + s * (W @ s) + ANCHOR * c * FREE_MASK
    if a_int != ANCHOR:
        corr = np.zeros(N)
        corr[INT_IDX] = (a_int - ANCHOR) * c[INT_IDX]
        hdiag = hdiag + corr
    off = c[:, None] * (W @ (c[:, None] * Vmat)) + s[:, None] * (W @ (s[:, None] * Vmat))
    return hdiag[:, None] * Vmat - off


def jvp_matrix(W, traj, step, V0, a_int):
    """Tangent-linear FORWARD propagation of a bundle of FREE perturbations through the
    stored trajectory:  V <- V - step*H_FF(theta^(k)) V,  V[IN]=0.  Pure forward physics."""
    Vm = V0.copy()
    Vm[IN, :] = 0.0
    n = traj.shape[0] - 1
    for k in range(n):
        Hv = hess_matmul(W, traj[k], Vm, a_int)
        Hv[IN, :] = 0.0
        Vm = Vm - step * Hv
        Vm[IN, :] = 0.0
    return Vm


def carry_jacobian(W, traj, step, a_int):
    """J_carry (FREE_L x FREE_L) = d(state after window)/d(state at window start), via
    forward JVP columns (mirrors bridge_test.window_jacobian, omega in the settle)."""
    V0 = np.zeros((N, FREE_L))
    for j, d in enumerate(FREE):
        V0[d, j] = 1.0
    Phi = jvp_matrix(W, traj, step, V0, a_int)[FREE, :]
    return Phi


# ============================================================================
# GRAPH CYCLE-SPACE (Hodge) — divergence-free projector on free-free subgraph.
# prereg §2.1-2.3:  K24 free graph, beta_1=253; internal-only K16, beta_1=105.
# ============================================================================
def build_incidence(vertices_global):
    """Complete graph on the given global vertex indices. Returns (edges, D, VtoL).
    D is V x E incidence (edge (u,v), u<v: +1 head v, -1 tail u)."""
    Vn = len(vertices_global)
    VtoL = {g: k for k, g in enumerate(vertices_global)}
    edges = [(vertices_global[a], vertices_global[b])
             for a in range(Vn) for b in range(a + 1, Vn)]
    E = len(edges)
    D = np.zeros((Vn, E))
    for e, (gu, gv) in enumerate(edges):
        D[VtoL[gu], e] = -1.0
        D[VtoL[gv], e] = +1.0
    return edges, D, VtoL


def bond_currents(W, theta, edges):
    """J_e = W_ij sin(theta_j - theta_i), orientation tail->head (i=u, j=v)."""
    J = np.empty(len(edges))
    for e, (gu, gv) in enumerate(edges):
        J[e] = W[gu, gv] * math.sin(theta[gv] - theta[gu])
    return J


def divfree_fraction(D, J):
    """||P_ker(partial) J|| / ||J||: fraction of the bond-current in the cycle space
    (divergence-free / harmonic sector). J_harm = J - D^T x, D D^T x = D J."""
    nJ = np.linalg.norm(J)
    if nJ < 1e-300:
        return 0.0, 0.0
    L = D @ D.T                       # graph Laplacian, rank V-1
    x, *_ = np.linalg.lstsq(L, D @ J, rcond=None)
    J_harm = J - D.T @ x
    return float(np.linalg.norm(J_harm) / nJ), float(np.linalg.norm(J_harm))


def loop_circulations(W, theta, cycle_edges_list):
    """C_k = sum_{e in z_k} sigma * W_e sin(dtheta_e) for a list of oriented cycles."""
    out = []
    for cyc in cycle_edges_list:
        c = 0.0
        for (gu, gv, sgn) in cyc:
            c += sgn * W[gu, gv] * math.sin(theta[gv] - theta[gu])
        out.append(c)
    return np.array(out)


# internal-only cycle basis: triangles (INT[0],INT[k],INT[k+1]) — a fan of independent loops.
def internal_triangle_basis():
    cys = []
    a0 = int(INT_IDX[0])
    for k in range(1, len(INT_IDX) - 1):
        b, c = int(INT_IDX[k]), int(INT_IDX[k + 1])
        # oriented triangle a0->b->c->a0
        cys.append([(a0, b, +1.0), (b, c, +1.0), (a0, c, -1.0)])
    return cys


# ============================================================================
# REGIME CLASSIFICATION (prereg §3.0):  PINNED / LOCKED / DRIFT.
# ============================================================================
def classify_regime(W, omega, a_int, tok, burn, meas):
    """Settle omega-restored from a fixed init; over the last `meas` steps estimate
    per-oscillator mean frequency Omega_i (= mean thetadot = mean(-g_eff)). Classify:
      PINNED : max|Omega_free| ~ 0 (fixed point).
      LOCKED : internal cluster shares a common rotation (nonzero mean, low spread).
      DRIFT  : internal frequencies desynchronized (high spread)."""
    s0 = V.init_state(np.random.default_rng(4242))
    s0[IN] = V.PHI_IN[tok]
    s, step = settle_omega(W, s0, omega, a_int, burn)
    # measurement window: track per-step increments
    th = s.copy()
    incr = np.zeros(N)
    for _ in range(meas):
        g = grad_omega(W, th, omega, a_int)
        g[IN] = 0.0
        d = -step * g
        incr += d
        th = th + d
    Omega = incr / (meas * step)                       # mean thetadot per coord
    Om_int = Omega[INT_IDX]
    Om_out = Omega[OUT]
    max_int = float(np.max(np.abs(Om_int)))
    mean_int = float(np.mean(Om_int))
    std_int = float(np.std(Om_int))
    # order parameter of internal cluster at the end
    r_int = float(np.abs(np.mean(np.exp(1j * th[INT_IDX]))))
    scale = max(abs(mean_int), 1e-9)
    pin_tol = 1e-3
    if max_int < pin_tol:
        regime = "PINNED"
    elif std_int <= 0.5 * max(abs(mean_int), 0.05) and abs(mean_int) > pin_tol:
        regime = "LOCKED"
    else:
        # partial lock: is a majority of internal at a common nonzero freq?
        # count fraction within 25% of the median nonzero frequency
        med = np.median(Om_int)
        frac_common = float(np.mean(np.abs(Om_int - med) <= 0.25 * max(abs(med), 0.05)))
        regime = "LOCKED" if (frac_common >= 0.6 and abs(med) > pin_tol) else "DRIFT"
    return {"regime": regime, "max_abs_Omega_int": max_int,
            "mean_Omega_int": mean_int, "std_Omega_int": std_int,
            "max_abs_Omega_out": float(np.max(np.abs(Om_out))),
            "order_param_int": r_int,
            "s_end": th, "s_attractor": s}


# ============================================================================
# (a) CARRY-MAP near-unit eigenvalue + (guard) MONODROMY + same-word prongs.
# ============================================================================
def carry_map_Ma(W, omega, a_int, tok, L_win):
    """M_a leg: leading |lambda| of the FULL-WINDOW carry-map Jacobian from a fixed init.
    omega=0 -> converges to fixed point, Phi->0 (E1-null, |lambda|~0). LOCKED -> lands on
    the limit cycle, along-cycle marginal mode -> |lambda|~1."""
    s0 = V.init_state(np.random.default_rng(4242))
    s0[IN] = V.PHI_IN[tok]
    _, traj, step = settle_omega(W, s0, omega, a_int, L_win, store=True)
    Phi = carry_jacobian(W, traj, step, a_int)
    ev = np.linalg.eigvals(Phi)
    mod = np.abs(ev)
    order = np.argsort(mod)[::-1]
    lead = mod[order[0]]
    lam2 = mod[order[1]] if len(order) > 1 else 0.0
    return {"M_a": float(lead), "lambda2_mod": float(lam2),
            "gap": float(lead - lam2),
            "top5_mod": [float(x) for x in mod[order[:5]]],
            "phi_fro": float(np.linalg.norm(Phi))}


def detect_period(W, omega, a_int, s_attr, step, max_T=6000):
    """Estimate the limit-cycle period (in steps) from the internal collective rotation
    frequency, then refine by phase-return recurrence of the internal centroid."""
    # collective internal frequency
    g = grad_omega(W, s_attr, omega, a_int); g[IN] = 0.0
    thd = (-g)[INT_IDX]
    Omega = float(np.mean(thd))
    if abs(Omega) < 1e-4:
        return None, Omega
    T0 = int(round(2.0 * math.pi / (abs(Omega) * step)))
    T0 = max(5, min(T0, max_T))
    return T0, Omega


def monodromy_analysis(W, omega, a_int, s_attr, step, T_steps):
    """Guard machinery: integrate the variational equation over ONE period on the
    attractor -> monodromy M (FREE_L x FREE_L). Return leading eigenpair + tangent."""
    # run one period storing trajectory from s_attr
    th = s_attr.copy()
    traj = [th.copy()]
    for _ in range(T_steps):
        g = grad_omega(W, th, omega, a_int); g[IN] = 0.0
        th = th - step * g
        traj.append(th.copy())
    traj = np.array(traj)
    M = carry_jacobian(W, traj, step, a_int)
    ev, evec = np.linalg.eig(M)
    mod = np.abs(ev)
    li = int(np.argmax(mod))
    lam_lead = ev[li]
    v_lead = np.real(evec[:, li])
    nv = np.linalg.norm(v_lead)
    if nv > 0:
        v_lead = v_lead / nv
    # cycle tangent f(theta*) = thetadot = -g_eff at s_attr, free block
    g0 = grad_omega(W, s_attr, omega, a_int); g0[IN] = 0.0
    f_tan = (-g0)[FREE]
    return {"lambda_lead_mod": float(np.abs(lam_lead)),
            "lambda_lead_re": float(np.real(lam_lead)),
            "lambda_lead_im": float(np.imag(lam_lead)),
            "monodromy_top5_mod": [float(x) for x in np.sort(mod)[::-1][:5]],
            "v_lead": v_lead, "f_tangent": f_tan, "T_steps": int(T_steps)}


def omega0_softmode(W, a_int, tok):
    """u_soft = softest eigenvector of the omega=0 free Hessian at the pinned fixed point
    (prereg §3.5 prong 2 reference)."""
    s0 = V.init_state(np.random.default_rng(4242))
    s0[IN] = V.PHI_IN[tok]
    # settle omega=0 to a fixed point (gradient flow)
    s, _ = settle_omega(W, s0, np.zeros(N), a_int, 8000)
    # anchor-tuned free Hessian
    Hd = V.hessian_free(W, s, 0.0, None)               # default anchor free block
    if a_int != ANCHOR:
        cvec = np.cos(s)
        for lk in INT_LOCAL:
            gk = FREE_LIST[lk]
            Hd[lk, lk] += (a_int - ANCHOR) * cvec[gk]
    w, vv = np.linalg.eigh(Hd)
    u_soft = vv[:, 0]                                  # softest
    return u_soft, float(w[0]), s


def same_word_guard(W, omega, a_int, tok, regime_info, L_win):
    """The PARAMOUNT guard (prereg §3.5). Returns per-prong pass + numbers."""
    s_attr = regime_info["s_attractor"]
    step = V.step_of(W, 0.0)
    T_steps, Omega = detect_period(W, omega, a_int, s_attr, step)
    if T_steps is None:
        return {"applicable": False, "reason": "no rotation (Omega~0); not a limit cycle"}
    mono = monodromy_analysis(W, omega, a_int, s_attr, step, T_steps)
    u_soft, mu_soft, s_fix = omega0_softmode(W, a_int, tok)

    v_lead = mono["v_lead"]
    f_tan = mono["f_tangent"]
    # prong 1: modulus-1 precision on the ONE-PERIOD monodromy (the true return map)
    p1_val = abs(1.0 - mono["lambda_lead_mod"])
    prong1 = bool(p1_val <= 1e-3)
    # prong 2: rotational-sector alignment
    cos_f = abs(cos_sim(v_lead, f_tan))
    cos_u = abs(cos_sim(v_lead, u_soft))
    prong2 = bool(cos_f >= 0.9 and cos_u <= 0.3)
    # prong 3: NESS-current content — divfree fraction on internal K16 at omega!=0,
    #          must collapse at omega=0 (same anchor, same token fixed point).
    edges_int, D_int, _ = build_incidence(list(INT_IDX))
    J_on = bond_currents(W, s_attr, edges_int)
    df_on, _ = divfree_fraction(D_int, J_on)
    J_off = bond_currents(W, s_fix, edges_int)          # omega=0 fixed point
    df_off, _ = divfree_fraction(D_int, J_off)
    # transport corroboration: sustained state velocity (live current) vs frozen
    g_on = grad_omega(W, s_attr, omega, a_int); g_on[IN] = 0.0
    vel_on = float(np.sqrt(np.mean(((-g_on)[INT_IDX]) ** 2)))
    g_off = grad_omega(W, s_fix, np.zeros(N), a_int); g_off[IN] = 0.0
    vel_off = float(np.sqrt(np.mean(((-g_off)[INT_IDX]) ** 2)))
    # LITERAL prong 3 (prereg §3.5): divfree fraction of the bond flux, must collapse at
    # omega=0. NOTE: on the near-complete free graph the cycle space (beta1) dominates the
    # edge count by dimension, so df ~ 0.9 for ANY current -> this literal metric is
    # dimension-confounded and cannot collapse. Recorded as-is (not relabeled).
    prong3_literal = bool(df_on >= 0.3 and df_off <= 0.5 * df_on)
    # OPERATIVE NESS discriminator: sustained state velocity (live current) must be nonzero
    # at omega!=0 and collapse to ~0 at omega=0 (fixed point). This is the true T=0
    # equilibrium-no-current test (prereg §2.6), free of the dimension confound.
    ness_velocity = bool(vel_on >= 1e-2 and vel_off <= 0.1 * max(vel_on, 1e-9))

    return {"applicable": True, "T_steps": int(T_steps), "Omega_int": float(Omega),
            "prong1_modulus1": {"pass": prong1, "abs_1_minus_lead": float(p1_val),
                                "lambda_lead_mod": mono["lambda_lead_mod"],
                                "lambda_lead_re": mono["lambda_lead_re"],
                                "lambda_lead_im": mono["lambda_lead_im"],
                                "monodromy_top5_mod": mono["monodromy_top5_mod"]},
            "prong2_rotational": {"pass": prong2, "cos_vlead_ftangent": float(cos_f),
                                  "abs_cos_vlead_usoft": float(cos_u),
                                  "mu_soft_omega0": mu_soft},
            "prong3_ness": {"pass": prong3_literal, "divfree_frac_omega_on": float(df_on),
                            "divfree_frac_omega0": float(df_off),
                            "divfree_dimension_confounded": True,
                            "ness_velocity_pass": ness_velocity,
                            "state_velocity_on": vel_on,
                            "state_velocity_omega0": vel_off},
            "all_prongs_clear": bool(prong1 and prong2 and prong3_literal)}


# ============================================================================
# (b) BARRIER-FREE PERSISTENCE — T=0 primary (live vs frozen) + marginal decay.
# ============================================================================
def marginal_persistence(W, omega, a_int, s_attr, step, T_steps, horizon_periods=8):
    """Perturb along the cycle tangent f(theta*) and TRANSVERSE to it; evolve; measure
    how the two perturbations decay. Floquet-1 along-cycle => marginal (persists,
    barrier-free); transverse => contract. Returns decay rates gamma (per step)."""
    g0 = grad_omega(W, s_attr, omega, a_int); g0[IN] = 0.0
    f_tan = (-g0)
    f_tan[IN] = 0.0
    nf = np.linalg.norm(f_tan[FREE])
    if nf < 1e-12:
        return None
    f_hat = f_tan / nf
    # transverse random unit vector orthogonalized to f_hat on the free block
    rng = np.random.default_rng(7)
    tr = np.zeros(N); tr[FREE] = rng.normal(size=FREE_L)
    tr[FREE] -= (tr[FREE] @ f_hat[FREE]) * f_hat[FREE]
    tr[IN] = 0.0
    tr = tr / np.linalg.norm(tr[FREE])
    eps = 1e-3
    H = min(T_steps * horizon_periods, 40000)

    def track(pert):
        base = s_attr.copy()
        pt = s_attr.copy(); pt[FREE] += eps * pert[FREE]
        seps = []
        for t in range(H):
            gb = grad_omega(W, base, omega, a_int); gb[IN] = 0.0
            gp = grad_omega(W, pt, omega, a_int); gp[IN] = 0.0
            base = base - step * gb
            pt = pt - step * gp
            if t % max(1, H // 200) == 0:
                d = np.angle(np.exp(1j * (pt[FREE] - base[FREE])))
                seps.append(float(np.linalg.norm(d)))
        return np.array(seps)

    sep_along = track(f_hat)
    sep_trans = track(tr)
    # decay rate gamma = -d log(sep)/dt over the horizon (per step)
    def gamma_of(sep):
        s = sep[sep > 1e-14]
        if len(s) < 5:
            return float("nan")
        ts = np.linspace(0, H, len(sep))[:len(s)]
        y = np.log(s)
        A = np.vstack([ts, np.ones_like(ts)]).T
        slope = np.linalg.lstsq(A, y, rcond=None)[0][0]
        return float(-slope)                             # positive = decaying
    return {"gamma_along_perstep": gamma_of(sep_along),
            "gamma_trans_perstep": gamma_of(sep_trans),
            "sep_along_first": float(sep_along[0]) if len(sep_along) else float("nan"),
            "sep_along_last": float(sep_along[-1]) if len(sep_along) else float("nan"),
            "sep_trans_first": float(sep_trans[0]) if len(sep_trans) else float("nan"),
            "sep_trans_last": float(sep_trans[-1]) if len(sep_trans) else float("nan"),
            "horizon_steps": int(H)}


def live_vs_frozen(W, omega, a_int, tok, burn, meas):
    """T=0 PRIMARY discriminator (prereg §3.2): sustained live current (omega!=0:
    thetadot!=0, C_k oscillating/steady-nonzero, winding advances) vs frozen (omega=0:
    thetadot->0, static). Measures the internal-cluster sustained velocity and the
    winding-advance rate (net phase transported around loops per step)."""
    s0 = V.init_state(np.random.default_rng(4242)); s0[IN] = V.PHI_IN[tok]
    s, step = settle_omega(W, s0, omega, a_int, burn)
    # sustained internal velocity (the NESS current magnitude)
    g = grad_omega(W, s, omega, a_int); g[IN] = 0.0
    vel = float(np.sqrt(np.mean(((-g)[INT_IDX]) ** 2)))
    # loop circulation C_k time series over meas steps
    cyc = internal_triangle_basis()
    th = s.copy()
    C_series = []
    wind_prev = None
    wind_advance = 0.0
    for t in range(meas):
        if t % max(1, meas // 100) == 0:
            C_series.append(loop_circulations(W, th, cyc))
        gg = grad_omega(W, th, omega, a_int); gg[IN] = 0.0
        th = th - step * gg
    C_series = np.array(C_series)                        # (samples, ncyc)
    C_mean = np.mean(np.abs(C_series), axis=0)
    C_rms_time = np.std(C_series, axis=0)                # temporal variation of circulation
    return {"sustained_internal_velocity": vel,
            "C_abs_mean_over_cycles": float(np.mean(C_mean)),
            "C_temporal_std_over_cycles": float(np.mean(C_rms_time)),
            "n_cycles_probed": len(cyc)}


# ============================================================================
# (c) CROSS-BLOCK CREDIT — omega-restored oracle (BPTT) + forward eligibility.
#     Mirrors bridge_test.oracle_gradients / window_reverse, omega + anchor tuned.
# ============================================================================
def omega_run_chain(W, s_init, toks, t0, M, omega, a_int, L_win):
    """Deployed causal carry over M fixed-depth omega-restored windows."""
    windows = []
    carry = s_init.copy()
    for a in range(M):
        t = t0 + a
        tok, tokn = int(toks[t]), int(toks[t + 1])
        cin = carry.copy(); cin[IN] = V.PHI_IN[tok]
        s, traj, step = settle_omega(W, cin, omega, a_int, L_win, store=True)
        psi = V.PSI_OUT[tokn]
        g = np.zeros(N); g[OUT] = np.sin(s[OUT] - psi)
        windows.append({"t": t, "tok": tok, "tokn": tokn, "carried_in": cin,
                        "s": s, "traj": traj, "step": step, "psi": psi, "g": g})
        carry = s.copy()
    return windows


def omega_window_reverse(W, traj, step, lam_end, a_int):
    """Reverse co-state through one omega-restored window (omega drops out of the
    linearization; anchor tuned). Returns (gW = B^T lam_end, lam_start = Phi^T lam_end)."""
    n = traj.shape[0] - 1
    lam = lam_end.copy(); lam[IN] = 0.0
    gW = np.zeros(P)
    for k in range(n - 1, -1, -1):
        thk = traj[k]
        s = np.sin(thk[PI_] - thk[PJ_])
        gW += (-step) * s * (lam[PI_] - lam[PJ_])
        Hl = hess_matmul(W, thk, lam[:, None], a_int)[:, 0]; Hl[IN] = 0.0
        lam = lam - step * Hl; lam[IN] = 0.0
    return gW, lam


def omega_oracle(W, windows, a_int):
    """diag = sum B_a^T g_a ; full = carry-threaded ; cross = full - diag."""
    M = len(windows)
    gW_diag = np.zeros(P)
    for w in windows:
        gWi, _ = omega_window_reverse(W, w["traj"], w["step"], w["g"], a_int)
        gW_diag += gWi
    gW_full = np.zeros(P); carry_lam = np.zeros(N)
    for a in range(M - 1, -1, -1):
        w = windows[a]
        lam_end = w["g"].copy(); lam_end[FREE] += carry_lam[FREE]
        gWi, lam_start = omega_window_reverse(W, w["traj"], w["step"], lam_end, a_int)
        gW_full += gWi; carry_lam = lam_start
    return {"diag": gW_diag, "full": gW_full, "cross": gW_full - gW_diag}


def omega_forward_transport(W, windows, a, b, a_int):
    """Forward JVP transport of g_b through windows a+1..b (no cross-window adjoint)."""
    v = windows[b]["g"].copy()
    for k in range(a + 1, b + 1):
        v = jvp_matrix(W, windows[k]["traj"], windows[k]["step"], v[:, None], a_int)[:, 0]
    out = np.zeros(N); out[FREE] = v[FREE]
    return out


def omega_forward_cross(W, windows, a_int):
    """Forward-eligibility cross estimate: eta_a = sum_{b>a} forward-transport(g_b),
    then B_a^T eta_a (within-window scoring), sum over a. cos vs oracle cross = c2."""
    M = len(windows)
    gW = np.zeros(P)
    for a in range(M):
        eta = np.zeros(N)
        for b in range(a + 1, M):
            eta += omega_forward_transport(W, windows, a, b, a_int)
        if np.linalg.norm(eta) > 0:
            # B_a^T eta via one reverse through window a's own settle (fixed linear map)
            gWa, _ = omega_window_reverse(W, windows[a]["traj"], windows[a]["step"], eta, a_int)
            gW += gWa
    return gW


def credit_cell(W, omega, a_int, toks, M, L_win, seed):
    s_init = V.init_state(np.random.default_rng(seed + 500))
    windows = omega_run_chain(W, s_init, toks, 0, M, omega, a_int, L_win)
    orc = omega_oracle(W, windows, a_int)
    diag, cross = orc["diag"], orc["cross"]
    nd = np.linalg.norm(diag)
    ratio = float(np.linalg.norm(cross) / nd) if nd > 1e-300 else float("nan")
    fwd_cross = omega_forward_cross(W, windows, a_int)
    c2 = cos_sim(fwd_cross, cross) if np.linalg.norm(fwd_cross) > 0 else float("nan")
    # phi norm on the first window (is the E1-null broken? cheap representative)
    Phi0 = carry_jacobian(W, windows[0]["traj"], windows[0]["step"], a_int)
    phis = [float(np.linalg.norm(Phi0, 2))]
    return {"cross_over_diag": ratio, "c2_cos_fwd_elig_vs_oracle_cross": float(c2)
            if not (isinstance(c2, float) and math.isnan(c2)) else float("nan"),
            "norm_diag": float(nd), "norm_cross": float(np.linalg.norm(cross)),
            "phi_spectral_norm_median": float(np.median(phis)),
            "phi_spectral_norms": phis}


# ============================================================================
# SWEEP + VERDICT
# ============================================================================
def run(seeds, sig_list, aint_list, L_win, burn, meas, M_chain, credit_rows):
    toks = V.sample_stream(2048, np.random.default_rng(V.TRAIN_STREAM_SEED))
    tok0 = int(toks[0])
    results = {"config": {"seeds": seeds, "sigma_omega": sig_list, "a_int": aint_list,
                          "L_win": L_win, "burn": burn, "meas": meas, "M_chain": M_chain,
                          "tok_fixed": tok0, "beta1_K24": 253, "beta1_K16": 105,
                          "K_eff_est": float(V.W_SCALE * math.sqrt(FREE_L)), "anchor_out": ANCHOR,
                          "prereg": "OMEGA_VEHICLE_PREREG_2026-07-04.md (committed 62841d3)"},
               "cells": {}, "credit": {}}
    for seed in seeds:
        W = V.make_weights(np.random.default_rng(seed))
        for a_int in aint_list:
            for sig in sig_list:
                key = f"seed{seed}_sig{sig}_aint{a_int}"
                omega = make_omega(seed, sig)
                reg = classify_regime(W, omega, a_int, tok0, burn, meas)
                ma = carry_map_Ma(W, omega, a_int, tok0, L_win)
                cell = {"seed": seed, "sigma_omega": sig, "a_int": a_int,
                        "regime": reg["regime"],
                        "max_abs_Omega_int": reg["max_abs_Omega_int"],
                        "mean_Omega_int": reg["mean_Omega_int"],
                        "std_Omega_int": reg["std_Omega_int"],
                        "max_abs_Omega_out": reg["max_abs_Omega_out"],
                        "order_param_int": reg["order_param_int"],
                        "M_a": ma["M_a"], "lambda2_mod": ma["lambda2_mod"],
                        "carry_top5_mod": ma["top5_mod"]}
                cell["chaotic_carry_map"] = bool(ma["M_a"] > 1.05)   # Lyapunov-unstable window
                # guard on any cell whose carry map has a >=0.98 modulus AND some rotation
                # (its JOB is to VOID chaotic/gradient impostors; runs on DRIFT too, for record)
                if ma["M_a"] >= 0.98 and sig > 0 and reg["max_abs_Omega_int"] > 1e-3:
                    guard = same_word_guard(W, omega, a_int, tok0, reg, L_win)
                    cell["guard"] = _strip(guard)
                    # (b) marginal persistence ONLY on a genuine LOCKED limit cycle
                    # (meaningless in chaotic DRIFT); expensive, so gated.
                    if guard.get("applicable") and reg["regime"] == "LOCKED":
                        step = V.step_of(W, 0.0)
                        Tsteps, _ = detect_period(W, omega, a_int, reg["s_attractor"], step)
                        if Tsteps:
                            mp = marginal_persistence(W, omega, a_int, reg["s_attractor"],
                                                      step, Tsteps)
                            cell["marginal_persistence"] = mp
                # live-vs-frozen (b primary) on every cell (cheap)
                cell["live_vs_frozen"] = live_vs_frozen(W, omega, a_int, tok0, burn, meas)
                results["cells"][key] = cell
    # (c) credit on selected anchor rows
    for seed in seeds:
        W = V.make_weights(np.random.default_rng(seed))
        for a_int in credit_rows:
            for sig in sig_list:
                omega = make_omega(seed, sig)
                key = f"seed{seed}_sig{sig}_aint{a_int}"
                results["credit"][key] = credit_cell(W, omega, a_int, toks, M_chain, L_win, seed)
    results["verdict"] = adjudicate(results)
    return results


def _strip(g):
    """drop large arrays from guard dict for JSON."""
    out = {}
    for k, v in g.items():
        if k in ("v_lead", "f_tangent"):
            continue
        out[k] = v
    return out


def adjudicate(results):
    cells = results["cells"]
    sig_list = results["config"]["sigma_omega"]
    seeds = results["config"]["seeds"]
    aint_list = results["config"]["a_int"]

    # (a): baseline M_a (sigma=0) per anchor row, and best LOCKED-cell M_a
    baseline_Ma = []
    for seed in seeds:
        for a_int in aint_list:
            k = f"seed{seed}_sig0_aint{a_int}"
            if k in cells:
                baseline_Ma.append(cells[k]["M_a"])
    base_max = max(baseline_Ma) if baseline_Ma else float("nan")

    # Classify carry-map eigenvalue outcomes.
    #   near_unit_locked  : LOCKED regime AND M_a in [0.98, 1.05]  = genuine marginal candidate
    #   chaotic_drift     : M_a > 1.05                             = Lyapunov-unstable window (impostor)
    #   guard-cleared     : all 3 literal prongs pass              = the real object
    cleared = []
    near_unit_locked = []
    near_unit_any = []
    chaotic_cells = []
    for k, c in cells.items():
        if c["sigma_omega"] > 0 and c["M_a"] >= 0.98:
            near_unit_any.append(k)
            if 0.98 <= c["M_a"] <= 1.05 and c["regime"] == "LOCKED":
                near_unit_locked.append(k)
        if c["M_a"] > 1.05 and c["sigma_omega"] > 0:
            chaotic_cells.append(k)
        g = c.get("guard")
        if g and g.get("applicable") and g.get("all_prongs_clear") and c["regime"] == "LOCKED":
            cleared.append(k)

    # (a) verdict (prereg §3.1): PASS needs a LOCKED-band cell M_a>=0.98 with baseline<=0.05,
    # PROVISIONAL until the guard clears. A chaotic M_a>>1 is NOT a near-unit marginal mode.
    a_pass_provisional = bool(len(near_unit_locked) > 0 and base_max <= 0.05)
    a_null = bool(all(c["M_a"] <= 0.05 for c in cells.values()))
    a_guard_pass = bool(len(cleared) > 0 and base_max <= 0.05)
    a_ambiguous = bool(not a_pass_provisional and not a_null and
                       (len(chaotic_cells) > 0 or any(0.05 < c["M_a"] < 0.98
                                                      for c in cells.values())))

    # guard prong tallies on all near-unit (>=0.98) cells, marginal or chaotic
    prong_summary = []
    for k in near_unit_any:
        g = cells[k].get("guard", {})
        if g.get("applicable"):
            prong_summary.append({
                "cell": k, "regime": cells[k]["regime"], "M_a": cells[k]["M_a"],
                "p1": g["prong1_modulus1"]["pass"],
                "p1_abs_1_minus_lead": g["prong1_modulus1"]["abs_1_minus_lead"],
                "p2": g["prong2_rotational"]["pass"],
                "cos_f": g["prong2_rotational"]["cos_vlead_ftangent"],
                "cos_u": g["prong2_rotational"]["abs_cos_vlead_usoft"],
                "p3_literal": g["prong3_ness"]["pass"],
                "p3_ness_velocity": g["prong3_ness"]["ness_velocity_pass"],
                "df_on": g["prong3_ness"]["divfree_frac_omega_on"],
                "df_off": g["prong3_ness"]["divfree_frac_omega0"],
                "vel_on": g["prong3_ness"]["state_velocity_on"],
                "vel_off": g["prong3_ness"]["state_velocity_omega0"],
                "all": g["all_prongs_clear"]})

    # (b) T=0 primary: live current (sustained internal velocity) omega!=0 vs omega=0
    b_primary = []
    for seed in seeds:
        for a_int in aint_list:
            v0 = cells.get(f"seed{seed}_sig0_aint{a_int}", {}).get(
                "live_vs_frozen", {}).get("sustained_internal_velocity", float("nan"))
            for sig in sig_list:
                if sig == 0:
                    continue
                c = cells.get(f"seed{seed}_sig{sig}_aint{a_int}")
                if not c:
                    continue
                von = c["live_vs_frozen"]["sustained_internal_velocity"]
                b_primary.append({"seed": seed, "a_int": a_int, "sigma": sig,
                                  "vel_on": von, "vel_omega0": v0,
                                  "regime": c["regime"]})
    # a "live current" exists where LOCKED and vel_on >> vel_omega0
    live_exists = any(x["regime"] == "LOCKED" and x["vel_on"] > 1e-2 and
                      x["vel_on"] > 10 * max(x["vel_omega0"], 1e-9) for x in b_primary)

    # (c) credit
    credit = results["credit"]
    c_base = [v["cross_over_diag"] for k, v in credit.items() if "_sig0_" in k]
    c_base_med = float(np.median(c_base)) if c_base else float("nan")
    c_locked = []
    for k, v in credit.items():
        # find matching cell regime
        cc = cells.get(k)
        if cc and cc["regime"] == "LOCKED":
            c_locked.append(v["cross_over_diag"])
    c_locked_max = float(np.max(c_locked)) if c_locked else float("nan")
    c1_pass = bool(not math.isnan(c_locked_max) and c_locked_max >= 1e-2)
    c1_null = bool(all(v["cross_over_diag"] <= 1e-4 for v in credit.values()))
    # c2
    c2_locked = []
    for k, v in credit.items():
        cc = cells.get(k)
        if cc and cc["regime"] == "LOCKED" and not math.isnan(v["c2_cos_fwd_elig_vs_oracle_cross"]):
            c2_locked.append(v["c2_cos_fwd_elig_vs_oracle_cross"])
    c2_med = float(np.median(c2_locked)) if c2_locked else float("nan")

    # (d) NULL falsifier
    d_fires = bool(a_null and (not live_exists) and c1_null)

    # overall verdict
    if a_guard_pass and live_exists and c1_pass:
        verdict = "CLIFF-DISSOLVES (harmonic memory confirmed)"
    elif d_fires:
        verdict = "NULL (tension stands)"
    else:
        verdict = "PARTIAL"

    return {"verdict_frozen": verdict,
            "a_baseline_Ma_max": base_max,
            "a_near_unit_locked_cells": near_unit_locked,
            "a_near_unit_any_cells": near_unit_any,
            "a_chaotic_drift_cells": chaotic_cells,
            "a_pass_provisional": a_pass_provisional,
            "a_guard_cleared_cells": cleared,
            "a_guard_pass": a_guard_pass,
            "a_null": a_null, "a_ambiguous": a_ambiguous,
            "guard_prong_summary": prong_summary,
            "b_live_current_exists": live_exists,
            "b_primary_rows": b_primary,
            "c1_cross_over_diag_baseline_median": c_base_med,
            "c1_cross_over_diag_locked_max": c_locked_max,
            "c1_pass": c1_pass, "c1_null": c1_null,
            "c2_fwd_elig_cos_locked_median": c2_med,
            "d_null_falsifier_fires": d_fires}


def explore_internal_only():
    """EXPLORATORY (BEYOND-PREREG, labeled). Best-shot for a clean internal limit cycle:
    omega on the 16 INTERNAL only (outputs get omega=0, stay anchor-pinned), a_int=0 --
    the K16 clean-rig the prereg §2.1 names (currents entirely off the pinned outputs).
    Does ANY omega-placement produce a guard-cleared marginal circulation, or is the
    PINNED->chaos (no-racetrack) outcome robust?  Not part of the frozen test."""
    toks = V.sample_stream(2048, np.random.default_rng(V.TRAIN_STREAM_SEED))
    tok0 = int(toks[0])
    sig_list = [0.3, 0.5, 0.8, 1.2, 2.0]
    out = {"label": "EXPLORATORY beyond-prereg: omega on internal-only, a_int=0, outputs pinned",
           "cells": {}}
    for seed in [42, 43]:
        W = V.make_weights(np.random.default_rng(seed))
        for sig in sig_list:
            rng = np.random.default_rng(seed + 20260704)
            om = np.zeros(N)
            om[INT_IDX] = rng.normal(0.0, sig, size=len(INT_IDX))     # internal-only
            reg = classify_regime(W, om, 0.0, tok0, 4000, 2000)
            ma = carry_map_Ma(W, om, 0.0, tok0, 8000)
            cell = {"seed": seed, "sigma_omega": sig, "regime": reg["regime"],
                    "M_a": ma["M_a"], "mean_Omega_int": reg["mean_Omega_int"],
                    "std_Omega_int": reg["std_Omega_int"], "guard_cleared": False}
            if ma["M_a"] >= 0.98 and reg["max_abs_Omega_int"] > 1e-3:
                g = same_word_guard(W, om, 0.0, tok0, reg, 8000)
                cell["guard"] = _strip(g)
                cell["guard_cleared"] = bool(g.get("all_prongs_clear"))
            out["cells"][f"seed{seed}_sig{sig}"] = cell
    out["any_guard_cleared"] = any(c.get("guard_cleared") for c in out["cells"].values())
    out["any_LOCKED"] = any(c["regime"] == "LOCKED" for c in out["cells"].values())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--explore", action="store_true")
    args = ap.parse_args()

    if args.explore:
        here = os.path.dirname(os.path.abspath(__file__))
        res = explore_internal_only()
        print("EXPLORATORY (beyond-prereg): omega on internal-only, a_int=0, outputs pinned")
        print(f"{'cell':<22}{'regime':<9}{'M_a':>14}{'Om_int':>9}{'std':>8}{'cleared':>9}")
        for k in sorted(res["cells"]):
            c = res["cells"][k]
            print(f"{k:<22}{c['regime']:<9}{c['M_a']:>14.3e}{c['mean_Omega_int']:>9.3f}"
                  f"{c['std_Omega_int']:>8.3f}{str(c['guard_cleared']):>9}")
        print(f"\nANY guard-cleared marginal circulation: {res['any_guard_cleared']}")
        print(f"ANY clean LOCKED cell: {res['any_LOCKED']}")
        with open(os.path.join(here, "omega_vehicle_explore.json"), "w") as f:
            json.dump(res, f, indent=2, default=float)
        return

    here = os.path.dirname(os.path.abspath(__file__))
    t0 = time.time()
    if args.smoke:
        seeds = [42]
        sig_list = [0, 0.5, 1.5, 3.0]
        aint_list = [0.25, 0.0]
        L_win, burn, meas, M_chain = 1500, 800, 800, 4
        credit_rows = [0.0]
    else:
        seeds = [42, 43, 44]
        sig_list = [0, 0.1, 0.25, 0.5, 1.0, 1.5, 3.0]
        aint_list = [0.25, 0.05, 0.0]
        L_win, burn, meas, M_chain = 8000, 4000, 2000, 5
        credit_rows = [0.25, 0.0]

    print("=" * 80)
    print(f"OMEGA-RESTORED VEHICLE TEST {'[SMOKE]' if args.smoke else ''} — "
          f"seeds {seeds}, sigma_omega {sig_list}, a_int {aint_list}")
    print(f"L_win={L_win} burn={burn} meas={meas} M_chain={M_chain} "
          f"K_eff~{V.W_SCALE*math.sqrt(FREE_L):.2f} anchor_out={ANCHOR}")
    print("=" * 80)

    res = run(seeds, sig_list, aint_list, L_win, burn, meas, M_chain, credit_rows)

    # print a compact regime/M_a table
    print("\nregime + M_a table (M_a = mean|lambda_lead| of the carry-map Jacobian):")
    print(f"{'cell':<28}{'regime':<9}{'M_a':>9}{'Om_int':>9}{'std':>8}{'guard':>8}")
    for k in sorted(res["cells"].keys()):
        c = res["cells"][k]
        g = c.get("guard", {})
        gs = ("clear" if g.get("all_prongs_clear") else
              ("p%d" % sum([g.get("prong1_modulus1", {}).get("pass", False),
                            g.get("prong2_rotational", {}).get("pass", False),
                            g.get("prong3_ness", {}).get("pass", False)])
               if g.get("applicable") else "-"))
        print(f"{k:<28}{c['regime']:<9}{c['M_a']:>9.4f}{c['mean_Omega_int']:>9.3f}"
              f"{c['std_Omega_int']:>8.3f}{gs:>8}")

    v = res["verdict"]
    print("\n" + "=" * 80)
    print("FROZEN VERDICT:", v["verdict_frozen"])
    print(f"  (a) baseline M_a max = {v['a_baseline_Ma_max']:.4f}  | near-unit LOCKED: "
          f"{len(v['a_near_unit_locked_cells'])}  | chaotic-DRIFT: "
          f"{len(v['a_chaotic_drift_cells'])}  | guard-cleared: "
          f"{len(v['a_guard_cleared_cells'])}")
    print(f"  (b) live current exists (LOCKED, sustained): {v['b_live_current_exists']}")
    print(f"  (c) cross/diag baseline med = {v['c1_cross_over_diag_baseline_median']:.2e}  "
          f"LOCKED max = {v['c1_cross_over_diag_locked_max']:.2e}  | c2 med = "
          f"{v['c2_fwd_elig_cos_locked_median']}")
    print(f"  (d) NULL falsifier fires: {v['d_null_falsifier_fires']}")
    if v["guard_prong_summary"]:
        print("  GUARD prongs on near-unit (M_a>=0.98) cells:")
        for ps in v["guard_prong_summary"]:
            print(f"    {ps['cell']:<24}[{ps['regime'][:5]}] p1={int(ps['p1'])}"
                  f"({ps['p1_abs_1_minus_lead']:.1e}) "
                  f"p2={int(ps['p2'])}(cf={ps['cos_f']:.2f},cu={ps['cos_u']:.2f}) "
                  f"p3lit={int(ps['p3_literal'])} p3vel={int(ps['p3_ness_velocity'])}"
                  f"(von={ps['vel_on']:.2f},voff={ps['vel_off']:.0e}) all={int(ps['all'])}")

    res["runtime_seconds"] = round(time.time() - t0, 1)
    out = os.path.join(here, "omega_vehicle_results" + ("_smoke" if args.smoke else "") + ".json")
    with open(out, "w") as f:
        json.dump(res, f, indent=2, default=float)
    print(f"\nresults -> {out} ({res['runtime_seconds']}s)")


if __name__ == "__main__":
    main()
