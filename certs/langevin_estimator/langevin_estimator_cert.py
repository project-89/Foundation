#!/usr/bin/env python3
"""
STOCHASTIC ESTIMATOR CERTIFICATION — toy validation of the Langevin thermal-average
estimator theorem (EP ledger Appendix C item 2).

Companion doc: foundation/docs/STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md (the paper-level
chain LSI -> exponential mixing -> certified estimator -> composition with FiniteTempEP).
This script is the EMPIRICAL half. FRAME (load-bearing, discovered by the first run of
this cert): the ep_toy landscape has TWO clamped minima and theta* is the METASTABLE
(higher) one, 0.7703 above the other; at T = 0.05 basin hopping occurs on O(10^2-10^3)
time units. The theorem's low-T frame is therefore the BASIN-CONDITIONED one
(doc secs 2.4, 4.4: H-loc / pi_B), and all GATES here live in that frame: replicas that
ever leave the theta* basin (running escape mask, wrapped max-abs free-coordinate
distance > R_ESC, once-escaped-always-masked, final states settle-checked) are excluded
from gated statistics and counted. UNCONDITIONED columns are reported alongside — they
MEASURE the local/global split (doc sec 2.2) rather than contaminate the gates.

  PART A (mixing rate): common-random-numbers coupling (displaced vs stationary copy,
     IDENTICAL noise; the batch-mean difference is an unbiased estimator of the <A>_t
     relaxation with the shared noise cancelled), conditioned on never-escaped pairs.
     - corpus rate bound (LT-18 sec 7.3, alpha_LS >= lambda_1(L_K)/(1+beta*K*d_max),
       instantiated: bias rate nu_corpus = T*lambda_1/(1 + d_w/T), lambda_1 = both
       lambda_min(clamped Hessian H*) and lambda_1(grounded L_|W|)) must LOWER-bound the
       measured conditioned rate -> holds-with-slack row (V1).
     - local sharpness: nu ~ mu = lambda_min(H*), T-independent (V2) + dt-halving control.
     - the UNCONDITIONED trace at T >= 0.1 estimates the GLOBAL (inter-basin) rate:
       reported against the corpus bound's global reading (no gate; doc sec 5).
  PART B (variance): Var(A_hat_Ta) ~ 1/Ta (V3) and the spectral/Green-Kubo bound
     Var <= 2 Var_pi(A)/(nu Ta) (V4), both over never-escaped replicas; unconditioned
     columns reported (they BREAK the local bound — the split, measured).
  PART C (composed budget): two-phase +/-lambda contrast at (lambda=0.1, t_b=12,
     T_avg=50, T=0.05) from a WARM (near-theta*) start — the certified protocol: the
     ledger's coherence-gate decision (EP_GAP_LEDGER Appendix C item 1) makes EP
     measurements conditional on settling coherent; a cold-start context arm (no gate)
     measures the E1-trajectory face (basin splitting from a far start). Gates: per-
     (trial,edge) 3-sigma budget containment vs a much tighter reference (V5), vector
     budget (V6), vs the KNOWN exact deterministic gradient with the measured finite-T
     basin shift separated (V7), valid-trial count (V8).

Conventions: identical to sigma_dot_instrument.py (overdamped Langevin, unit mobility,
Euler-Maruyama, ep_toy energy/cost; pattern 0 throughout). Machinery imported from
sigma_dot_instrument (which itself bit-reproduces the ep_toy task instance).

Run:  python3 langevin_estimator_cert.py     (~3-5 min, numpy only)
Writes langevin_estimator_results.json next to itself.  EXITS 0 iff all verdicts PASS.
"""

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EPK = os.path.normpath(os.path.join(HERE, "..", "..", "experiments", "ep_kuramoto"))
sys.path.insert(0, EPK)

import ep_toy                       # noqa: E402  (task + deterministic machinery)
import sigma_dot_instrument as sdi  # noqa: E402  (bit-exact task regen + batched nets)

W0 = sdi.W0
N = sdi.N
IN_IDX, FREE_IDX, OUT_IDX = sdi.IN_IDX, sdi.FREE_IDX, sdi.OUT_IDX
PI_, PJ_ = sdi.PI_, sdi.PJ_
FREE_MASK = sdi.FREE_MASK
TARGET0 = sdi.TARGETS[0]            # (4,) broadcasts against (B, n_out)
INPUT0 = sdi.INPUTS[0]
THETA_INIT0 = sdi.THETA_INITS[0]
N_EDGES = len(PI_)                  # 175 trainable pairs

# ------------------------------- knobs (pre-set) -----------------------------
DT = 0.01
DELTA = 0.3                         # slow-mode displacement for Part A
T_MIX_SWEEP = [0.02, 0.05, 0.1, 0.2]
T_OP = 0.05                         # operating temperature (task-specified "viable T")
LAM = ep_toy.TRAIN_BETA             # 0.1  nudge strength (rig calls it beta)
TB, TAVG = 12.0, 50.0               # test-estimator burn-in / averaging window
TB_REF, TAVG_REF = 15.0, 120.0      # reference-estimator knobs
B_MIX, B_VAR, B_REF, B_TEST = 512, 512, 320, 48
TA_GRID = [2.5, 5.0, 10.0, 20.0, 40.0, 80.0, 160.0]
CHUNK = 2.5                         # accumulation chunk (time units) for Part B
VAR_TAU = 320.0                     # Part B total stationary time
VAR_BURN = 60.0
N_RESTARTS = 160                    # multimin census
ESC_EVERY = 25                      # escape-mask update cadence (steps)
WARM_BLOB = 0.1                     # warm-start blob std (Part C certified protocol)


def r_esc(T):
    """Escape threshold (wrapped max-abs free-coord distance to theta*). Census:
    other-basin settled states sit >= 2.32 away; thermal max-coord excursions at
    T=0.2 reach ~1.3, so the threshold widens there (bite acknowledged in doc)."""
    return 2.0 if T >= 0.15 else 1.5


# gates (pre-set; rationale in companion doc sec 5)
GATE_RATE_MATCH = 0.10              # |nu_meas/mu - 1| at T = 0.02, 0.05 (conditioned)
GATE_DT = 0.05                      # dt-halving stability of nu_meas at T_OP
GATE_SLOPE_MED = (-1.15, -0.85)     # Var ~ Ta^slope, median over edges (conditioned)
GATE_SLOPE_EACH = (-1.30, -0.70)
GATE_VAR_TOL = 1.2                  # covers ~3x the ~7% SE of a ~400-sample variance
GATE_Z_FRAC = 0.01                  # fraction of (trial,edge) allowed beyond 3 sigma
GATE_VALID_MIN = 36                 # of 48 warm-start trials valid (expected loss ~17%
                                    # at the measured T_OP hazard; see doc sec 5.5)


def wrap(x):
    return (x + np.pi) % (2.0 * np.pi) - np.pi


# ----------------------------------------------------------------------------
# Langevin loops (Euler-Maruyama, free coords only; same convention as
# sigma_dot_instrument.langevin_segment but without heat bookkeeping)
# ----------------------------------------------------------------------------


def grad(theta, lam_signed):
    return sdi.net_gradU(theta, W0, lam_signed, TARGET0) * FREE_MASK


def dist_to(theta, th_ref):
    return np.max(np.abs(wrap(theta[:, FREE_IDX] - th_ref[FREE_IDX])), axis=1)


def em_steps(theta, lam_signed, T, dt, n_steps, rng,
             win_from=None, varpi=False, esc_ref=None, resc=1.5):
    """Run n_steps. Optional per-replica window average of the full dHdW readout
    over steps >= win_from; optional PER-REPLICA instantaneous sum/sumsq of dHdW
    over the same window (so Var_pi can be aggregated over any survivor subset);
    optional escape mask vs esc_ref (once escaped, always masked)."""
    theta = theta.copy()
    B = theta.shape[0]
    ns = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
    acc = None
    n_acc = 0
    s1 = s2 = None
    alive = np.ones(B, dtype=bool)
    for step in range(n_steps):
        g = grad(theta, lam_signed)
        dth = -g * dt
        if T > 0:
            dth = dth + ns * (rng.standard_normal(theta.shape) * FREE_MASK)
        theta = theta + dth
        if esc_ref is not None and step % ESC_EVERY == 0:
            alive &= dist_to(theta, esc_ref) < resc
        if win_from is not None and step >= win_from:
            a = sdi.net_dHdW(theta)                      # (B, 175)
            acc = a if acc is None else acc + a
            n_acc += 1
            if varpi:
                if s1 is None:
                    s1 = np.zeros_like(a)
                    s2 = np.zeros_like(a)
                s1 += a
                s2 += a * a
    out = {"theta": theta, "alive": alive}
    if acc is not None:
        out["win_mean"] = acc / n_acc                    # (B, 175)
    if varpi and s1 is not None:
        out["varpi_s1"], out["varpi_s2"], out["varpi_n"] = s1, s2, n_acc
    return out


def varpi_over(subset_mask, s1, s2, n_steps):
    """Pooled instantaneous mean/var of dHdW over a replica subset."""
    n = int(np.sum(subset_mask)) * n_steps
    m = s1[subset_mask].sum(axis=0) / n
    v = s2[subset_mask].sum(axis=0) / n - m * m
    return m, v


def settle_dist(theta_row, theta_star):
    """Deterministically settle one state; wrapped max-abs distance to theta_star."""
    th, _, ok = ep_toy.settle(W0, theta_row.copy(), 0.0, TARGET0, tol=1e-9)
    return float(np.max(np.abs(wrap(th[FREE_IDX] - theta_star[FREE_IDX])))), ok


def coupled_relax(theta_disp, theta_stat, T, dt, n_steps, rng, pi_sel, pj_sel,
                  th_star, v_min):
    """Common-random-numbers coupling: two copies driven by IDENTICAL noise.
    The batch-mean difference of an observable over never-escaped pairs is the
    basin-conditioned <A>_t relaxation with the shared noise cancelled (unbiased
    for the difference of conditioned means; the conditioning-on-survival frame
    is stated in the doc). Returns:
      trace_cond   (n_steps, 1+n_sel)  masked-pair mean differences
      trace_uncond (n_steps, 1+n_sel)  all-pair mean differences (global frame)
      alive        (B,) final never-escaped-pair mask
      theta_disp_end
    """
    a, b = theta_disp.copy(), theta_stat.copy()
    B = a.shape[0]
    ns = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
    resc = r_esc(T)
    raw = np.empty((n_steps, B, 1 + len(pi_sel)), dtype=np.float32)
    alive = np.ones(B, dtype=bool)
    for step in range(n_steps):
        xi = rng.standard_normal(a.shape) * FREE_MASK
        a = a + (-grad(a, 0.0) * dt + ns * xi)
        b = b + (-grad(b, 0.0) * dt + ns * xi)
        if step % ESC_EVERY == 0:
            alive &= (dist_to(a, th_star) < resc) & (dist_to(b, th_star) < resc)
        raw[step, :, 0] = (a[:, FREE_IDX] - b[:, FREE_IDX]) @ v_min
        raw[step, :, 1:] = (-np.cos(a[:, pi_sel] - a[:, pj_sel])
                            + np.cos(b[:, pi_sel] - b[:, pj_sel]))
    trace_cond = raw[:, alive, :].mean(axis=1) if alive.any() else None
    trace_uncond = raw.mean(axis=1)
    return trace_cond, trace_uncond, alive, a


def fit_rate(tgrid, m):
    """Fit ln|m - tail| ~ -nu t on the window [first z <= 0.6 z0, first
    z <= max(0.05 z0, 5 floor)] — first-decade decay, tail-subtracted,
    plateau- and floor-protected."""
    n = len(m)
    tail = m[int(0.9 * n):]
    m_inf = float(np.mean(tail))
    floor = 3.0 * float(np.std(tail)) + 1e-12
    z = np.abs(m - m_inf)
    z0 = float(np.mean(z[:5]))
    cut = max(0.05 * z0, 5.0 * floor)
    if z0 <= 4.0 * cut:
        return None                                       # no fittable range
    i0_c = np.nonzero(z <= 0.6 * z0)[0]
    i0 = int(i0_c[0]) if len(i0_c) else 5
    below = np.nonzero(z[i0:] <= cut)[0]
    i1 = i0 + int(below[0]) if len(below) else n
    if i1 - i0 < 40:
        return None
    tt, yy = tgrid[i0:i1], np.log(z[i0:i1] + 1e-300)
    A = np.vstack([tt, np.ones_like(tt)]).T
    coef, _, _, _ = np.linalg.lstsq(A, yy, rcond=None)
    nu = -float(coef[0])
    return {"nu": nu, "t_window": [float(tgrid[i0]), float(tgrid[i1 - 1])],
            "n_points": int(i1 - i0), "floor": floor, "amp_initial": z0,
            "m_inf": m_inf,
            "tail_over_initial": float(np.mean(np.abs(tail)) / max(z0, 1e-300))}


# ----------------------------------------------------------------------------
def main():
    t0 = time.time()
    results = {"config": {
        "dt": DT, "delta": DELTA, "T_mix_sweep": T_MIX_SWEEP, "T_op": T_OP,
        "lambda_nudge": LAM, "t_b": TB, "T_avg": TAVG,
        "t_b_ref": TB_REF, "T_avg_ref": TAVG_REF,
        "B": {"mix": B_MIX, "var": B_VAR, "ref": B_REF, "test": B_TEST},
        "Ta_grid": TA_GRID, "var_tau": VAR_TAU, "var_burn": VAR_BURN,
        "n_restarts": N_RESTARTS, "esc_every": ESC_EVERY,
        "r_esc": {"T<0.15": 1.5, "T>=0.15": 2.0}, "warm_blob": WARM_BLOB,
        "gates": {"rate_match": GATE_RATE_MATCH, "dt": GATE_DT,
                  "slope_med": GATE_SLOPE_MED, "slope_each": GATE_SLOPE_EACH,
                  "var_tol": GATE_VAR_TOL, "z_frac": GATE_Z_FRAC,
                  "valid_min": GATE_VALID_MIN},
        "frame": "gates in the basin-conditioned (H-loc / pi_B) frame; "
                 "unconditioned columns reported, not gated",
    }}
    master = np.random.default_rng(77)
    seeds = {k: int(master.integers(2**31)) for k in
             ("mix", "dt", "var", "cold", "ref", "test", "multi")}

    # ---------------- Part 0: setup, task identity, spectral constants -------
    print("=" * 78)
    print("PART 0 - setup: settled minimum, clamped Hessian, corpus-bound constants")
    print("=" * 78)
    th_star, iters, ok = ep_toy.settle(
        W0, np.concatenate([INPUT0, THETA_INIT0[ep_toy.N_IN:]]), 0.0, TARGET0)
    assert ok
    Hstar = ep_toy.hessian_free(W0, th_star, 0.0, TARGET0)
    evals, evecs = np.linalg.eigh(Hstar)
    mu = float(evals[0])
    v_min = evecs[:, 0]
    v_ext = np.zeros(N)
    v_ext[FREE_IDX] = v_min
    g_det = ep_toy.true_grad_implicit(W0, th_star, TARGET0)

    ref = json.load(open(os.path.join(EPK, "ep_toy_results.json")))
    mu_ref = ref["hessian_min_eigs_clamped"][0]
    task_match = bool(abs(mu - mu_ref) < 1e-9)
    print(f"  pattern-0 clamped Hessian min-eig mu = {mu:.12f} "
          f"(ep_toy stored {mu_ref:.12f}, match={task_match})")

    # grounded |W|-weighted Laplacian (corpus L_K alternative instantiation)
    absW = np.abs(W0)
    Labs = -absW[np.ix_(FREE_IDX, FREE_IDX)].copy()
    for k, i in enumerate(FREE_IDX):
        Labs[k, k] = float(absW[i, :].sum())
    lam1_abs = float(np.linalg.eigvalsh(Labs)[0])
    d_w = float(np.max(np.abs(W0[FREE_IDX, :]).sum(axis=1)))   # max weighted degree
    corpus = {}
    for Tm in sorted(set(T_MIX_SWEEP + [T_OP])):
        row = {}
        for name, lam1 in (("Hstar", mu), ("absW", lam1_abs)):
            als = lam1 / (1.0 + d_w / Tm)
            row[name] = {"alpha_LS_bound": als, "kl_rate": 2.0 * Tm * als,
                         "bias_rate": Tm * als}
        corpus[str(Tm)] = row
    results["setup"] = {
        "mu": mu, "hessian_evals": [float(e) for e in evals],
        "task_identity_match": task_match, "settle_iters": int(iters),
        "lambda1_grounded_absW_laplacian": lam1_abs, "d_w_max_free": d_w,
        "corpus_bound_rates": corpus, "g_det_norm": float(np.linalg.norm(g_det)),
    }
    print(f"  lambda_1(grounded L_|W|) = {lam1_abs:.6f}, d_w = {d_w:.4f}")
    for Tm in T_MIX_SWEEP:
        r = corpus[str(Tm)]
        print(f"  corpus bias-rate bound at T={Tm}: Hstar {r['Hstar']['bias_rate']:.3e}, "
              f"absW {r['absW']['bias_rate']:.3e}")

    # edge selection (deterministic rule): top-3 slow-mode response, top-|g_det|,
    # 2 seeded-random; dedupe, keep <= 6
    resp = np.abs(np.sin(th_star[PI_] - th_star[PJ_]) * (v_ext[PI_] - v_ext[PJ_]))
    sel = list(np.argsort(resp)[::-1][:3]) + [int(np.argmax(np.abs(g_det)))]
    sel += list(np.random.default_rng(7).choice(N_EDGES, 2, replace=False))
    SEL = sorted(set(int(e) for e in sel))[:6]
    results["setup"]["selected_edges"] = SEL
    print(f"  selected edges (index into PAIRS): {SEL}")

    # ---------------- multimin census (metastability context) ----------------
    print("\n" + "=" * 78)
    print("PART 0b - deterministic minima census (random restarts)")
    print("=" * 78)
    rngm = np.random.default_rng(seeds["multi"])
    energies, states = [], []
    for _ in range(N_RESTARTS):
        th0 = rngm.uniform(-np.pi, np.pi, N)
        th0[IN_IDX] = INPUT0
        th, _, okr = ep_toy.settle(W0, th0, 0.0, TARGET0, tol=1e-9)
        if okr:
            energies.append(ep_toy.energy(W0, th))
            states.append(th)
    energies = np.array(energies)
    uniq = sorted(set(np.round(energies, 4)))
    d_star = [float(np.max(np.abs(wrap(s[FREE_IDX] - th_star[FREE_IDX]))))
              for s in states]
    in_star = [d < 0.5 for d in d_star]
    results["multimin"] = {
        "n_restarts": N_RESTARTS, "n_converged": len(energies),
        "n_distinct_minima_energy_1e-4": len(uniq),
        "energy_min": float(energies.min()), "energy_max": float(energies.max()),
        "energy_of_theta_star": float(ep_toy.energy(W0, th_star)),
        "theta_star_is_metastable": bool(
            ep_toy.energy(W0, th_star) > energies.min() + 1e-6),
        "depth_gap": float(ep_toy.energy(W0, th_star) - energies.min()),
        "frac_in_theta_star_basin": float(np.mean(in_star)),
        "min_dist_of_out_of_basin_states": float(min(
            [d for d, f in zip(d_star, in_star) if not f], default=float("nan"))),
    }
    print(f"  {len(uniq)} distinct minima from {len(energies)} converged restarts; "
          f"{100 * np.mean(in_star):.0f}% land in the theta* basin; theta* is "
          f"METASTABLE (higher by {results['multimin']['depth_gap']:.4f})")

    # ---------------- Part A: mixing rate ------------------------------------
    print("\n" + "=" * 78)
    print("PART A - mixing rate, displaced-vs-stationary CRN coupling, "
          "basin-conditioned (V1, V2)")
    print("=" * 78)
    rngA = np.random.default_rng(seeds["mix"])
    tgrid = (np.arange(int(40.0 / DT)) + 1) * DT
    pi_sel, pj_sel = PI_[SEL], PJ_[SEL]

    partA = {}
    for Tm in T_MIX_SWEEP:
        # stationary copy: burn 30 t.u. from theta*; displaced: theta* + delta v
        th_b = em_steps(np.tile(th_star, (B_MIX, 1)), 0.0, Tm, DT,
                        int(30.0 / DT), rngA)["theta"]
        th_a = np.tile(th_star, (B_MIX, 1))
        th_a[:, FREE_IDX] += DELTA * v_min
        tr_c, tr_u, alive, th_end = coupled_relax(
            th_a, th_b, Tm, DT, len(tgrid), rngA, pi_sel, pj_sel, th_star, v_min)
        fits, fits_u = {}, {}
        if tr_c is not None:
            f_s = fit_rate(tgrid, tr_c[:, 0].astype(np.float64))
            if f_s:
                fits["slow_mode"] = f_s
            for k, e in enumerate(SEL):
                f_e = fit_rate(tgrid, tr_c[:, 1 + k].astype(np.float64))
                if f_e:
                    fits[f"edge_{e}"] = f_e
        f_su = fit_rate(tgrid, tr_u[:, 0].astype(np.float64))
        if f_su:
            fits_u["slow_mode"] = f_su
        # basin check on a subsample of displaced-copy end states (settle-confirm)
        dists = [settle_dist(th_end[i], th_star)[0] for i in range(0, 64, 4)]
        nus = {k: f["nu"] for k, f in fits.items()}
        nu_min = min(nus.values()) if nus else float("nan")
        nu_s = nus.get("slow_mode", float("nan"))
        cb = corpus[str(Tm)]
        cb_max = max(cb["Hstar"]["bias_rate"], cb["absW"]["bias_rate"])
        partA[str(Tm)] = {
            "fits_conditioned": fits, "fits_unconditioned": fits_u,
            "pair_survival_frac": float(np.mean(alive)),
            "nu_min_over_observables": nu_min, "nu_slow_mode": nu_s,
            "corpus_bias_rate_bound_max": cb_max,
            "slack_vs_corpus": nu_min / cb_max,
            "nu_global_unconditioned": (fits_u.get("slow_mode") or {}).get("nu"),
            "basin_check_dists_settled": [float(d) for d in dists],
            "frac_in_basin_settled_subsample": float(
                np.mean([d < 0.5 for d in dists])),
            "trace_cond_ds10": (tr_c[::10].astype(float).tolist()
                                if tr_c is not None else None),
            "trace_uncond_ds10": tr_u[::10].astype(float).tolist(),
        }
        nug = partA[str(Tm)]["nu_global_unconditioned"]
        print(f"  T={Tm}: conditioned nu(slow)={nu_s:.4f} (mu ratio {nu_s / mu:.3f}), "
              f"nu_min={nu_min:.4f} vs corpus bound {cb_max:.3e} "
              f"(slack {nu_min / cb_max:.0f}x); pairs surviving "
              f"{100 * np.mean(alive):.0f}%; global (uncond) nu="
              f"{'None' if nug is None else format(nug, '.4f')}")
    # dt control at T_OP
    rngD = np.random.default_rng(seeds["dt"])
    th_b = em_steps(np.tile(th_star, (B_MIX, 1)), 0.0, T_OP, 0.005,
                    int(30.0 / 0.005), rngD)["theta"]
    th_a = np.tile(th_star, (B_MIX, 1))
    th_a[:, FREE_IDX] += DELTA * v_min
    tgrid5 = (np.arange(int(40.0 / 0.005)) + 1) * 0.005
    tr5, _, _, _ = coupled_relax(th_a, th_b, T_OP, 0.005, len(tgrid5), rngD,
                                 pi_sel, pj_sel, th_star, v_min)
    f5 = fit_rate(tgrid5, tr5[:, 0].astype(np.float64)) if tr5 is not None else None
    nu_dt5 = f5["nu"] if f5 else float("nan")
    nu_dt10 = partA[str(T_OP)]["nu_slow_mode"]
    partA["dt_control"] = {"nu_dt_0.01": nu_dt10, "nu_dt_0.005": nu_dt5,
                           "rel_change": abs(nu_dt5 / nu_dt10 - 1.0)}
    print(f"  dt control at T={T_OP}: nu(0.01)={nu_dt10:.4f} "
          f"nu(0.005)={nu_dt5:.4f} (rel change "
          f"{100 * partA['dt_control']['rel_change']:.2f}%)")
    results["partA_mixing"] = partA

    # ---------------- Part B: variance of the time-average -------------------
    print("\n" + "=" * 78)
    print("PART B - Var(A_hat_Ta) vs 1/Ta and the Poincare/Green-Kubo bound "
          "(conditioned; V3, V4)")
    print("=" * 78)
    rngB = np.random.default_rng(seeds["var"])
    th0 = np.tile(th_star, (B_VAR, 1))
    burn = em_steps(th0, 0.0, T_OP, DT, int(VAR_BURN / DT), rngB,
                    esc_ref=th_star, resc=r_esc(T_OP))
    n_chunks = int(VAR_TAU / CHUNK)
    cs = int(CHUNK / DT)
    theta = burn["theta"]
    alive = burn["alive"].copy()
    chunks = np.empty((n_chunks, B_VAR, len(SEL)))
    s1 = np.zeros((B_VAR, len(SEL)))
    s2 = np.zeros((B_VAR, len(SEL)))
    surv_curve = []
    ns = np.sqrt(2.0 * T_OP * DT)
    resc_op = r_esc(T_OP)
    for c in range(n_chunks):
        acc = np.zeros((B_VAR, len(SEL)))
        for k in range(cs):
            g = grad(theta, 0.0)
            theta = theta + (-g * DT
                             + ns * rngB.standard_normal(theta.shape) * FREE_MASK)
            if k % ESC_EVERY == 0:
                alive &= dist_to(theta, th_star) < resc_op
            a = -np.cos(theta[:, pi_sel] - theta[:, pj_sel])
            acc += a
            s1 += a
            s2 += a * a
        chunks[c] = acc / cs
        surv_curve.append(float(np.mean(alive)))
    n_surv = int(np.sum(alive))
    n_tot_steps = n_chunks * cs
    mpi_c = s1[alive].sum(axis=0) / (n_surv * n_tot_steps)
    varpi_c = s2[alive].sum(axis=0) / (n_surv * n_tot_steps) - mpi_c ** 2
    mpi_u = s1.sum(axis=0) / (B_VAR * n_tot_steps)
    varpi_u = s2.sum(axis=0) / (B_VAR * n_tot_steps) - mpi_u ** 2
    nu_op = partA[str(T_OP)]["nu_slow_mode"]
    var_table = []
    for Ta in TA_GRID:
        k = int(round(Ta / CHUNK))
        n_win = n_chunks // k
        w = chunks[:n_win * k].reshape(n_win, k, B_VAR, len(SEL)).mean(axis=1)
        wc = w[:, alive, :]
        var_pooled_c = wc.reshape(n_win * n_surv, len(SEL)).var(axis=0, ddof=1)
        var_pooled_u = w.reshape(n_win * B_VAR, len(SEL)).var(axis=0, ddof=1)
        bound = 2.0 * varpi_c / (nu_op * Ta)
        var_table.append({
            "Ta": Ta, "n_windows": int(n_win),
            "var_pooled_conditioned": var_pooled_c.tolist(),
            "var_pooled_unconditioned": var_pooled_u.tolist(),
            "bound_2varpi_over_nuTa": bound.tolist(),
            "margin_conditioned": (var_pooled_c / bound).tolist(),
            "margin_unconditioned": (var_pooled_u / bound).tolist(),
        })
    slopes, slopes_u = [], []
    big = [r for r in var_table if r["Ta"] >= 20.0]
    for k in range(len(SEL)):
        x = np.log([r["Ta"] for r in big])
        slopes.append(float(np.polyfit(
            x, np.log([r["var_pooled_conditioned"][k] for r in big]), 1)[0]))
        slopes_u.append(float(np.polyfit(
            x, np.log([r["var_pooled_unconditioned"][k] for r in big]), 1)[0]))
    worst = max(m for r in var_table if r["Ta"] >= 10.0
                for m in r["margin_conditioned"])
    worst_u = max(m for r in var_table if r["Ta"] >= 10.0
                  for m in r["margin_unconditioned"])
    results["partB_variance"] = {
        "n_survivors": n_surv, "survival_curve_per_chunk": surv_curve,
        "varpi_conditioned": varpi_c.tolist(),
        "varpi_unconditioned": varpi_u.tolist(),
        "nu_used": nu_op, "table": var_table,
        "slopes_conditioned": slopes, "slope_median": float(np.median(slopes)),
        "slopes_unconditioned": slopes_u,
        "worst_margin_conditioned": worst,
        "worst_margin_unconditioned": worst_u,
    }
    print(f"  survivors {n_surv}/{B_VAR} over tau={VAR_TAU} "
          f"(hazard ~{-np.log(max(n_surv, 1) / B_VAR) / VAR_TAU:.2e}/t.u.)")
    print(f"  Var_pi conditioned: {np.round(varpi_c, 5).tolist()}")
    print(f"  conditioned slopes (Ta>=20): {np.round(slopes, 3).tolist()}, "
          f"median {np.median(slopes):.3f}; unconditioned median "
          f"{np.median(slopes_u):.3f}")
    print(f"  worst Var/bound margin (Ta>=10): conditioned {worst:.3f} "
          f"(gate <= {GATE_VAR_TOL}), unconditioned {worst_u:.3f} (reported)")

    # ---------------- Part C: composed EP-gradient error budget --------------
    print("\n" + "=" * 78)
    print("PART C - composed two-phase EP-gradient error budget at "
          f"(lambda={LAM}, t_b={TB}, T_avg={TAVG}, T={T_OP}) — warm-start "
          "certified protocol (V5-V8) + cold-start context arm")
    print("=" * 78)
    rngC = np.random.default_rng(seeds["cold"])
    rngR = np.random.default_rng(seeds["ref"])
    rngT = np.random.default_rng(seeds["test"])
    resc_op = r_esc(T_OP)

    # cold-start context arm (E1-trajectory face; REPORTED, no gate)
    th0 = np.tile(THETA_INIT0, (32, 1))
    th0[:, IN_IDX] = INPUT0
    cold = em_steps(th0, 0.0, T_OP, DT, int((TB + TAVG) / DT), rngC)
    cold_in = [settle_dist(cold["theta"][i], th_star)[0] < 0.5 for i in range(32)]
    print(f"  cold-start context: {int(np.sum(cold_in))}/32 trials end in the "
          f"theta* basin (basin splitting from a far start — E1 trajectory face)")

    def warm_tile(B, rng):
        th = np.tile(th_star, (B, 1))
        th[:, FREE_IDX] += WARM_BLOB * rng.standard_normal((B, len(FREE_IDX)))
        return th

    # reference: warm free stationarization -> +/- nudged (burn TRACED for the
    # test-t_b envelope, window with per-replica varpi sums, escape-masked)
    ref_free = em_steps(warm_tile(B_REF, rngR), 0.0, T_OP, DT, int(TB_REF / DT),
                        rngR, esc_ref=th_star, resc=resc_op)
    ref_nudged = {}
    for s in (+1.0, -1.0):
        # burn segment traced at batch level for the envelope
        thn = ref_free["theta"].copy()
        n_burn = int(TB_REF / DT)
        tr = np.empty((n_burn, N_EDGES))
        al = ref_free["alive"].copy()
        nsl = np.sqrt(2.0 * T_OP * DT)
        for step in range(n_burn):
            g = grad(thn, s * LAM)
            thn = thn + (-g * DT
                         + nsl * rngR.standard_normal(thn.shape) * FREE_MASK)
            if step % ESC_EVERY == 0:
                al &= dist_to(thn, th_star) < resc_op
            tr[step] = sdi.net_dHdW(thn).mean(axis=0)
        seg = em_steps(thn, s * LAM, T_OP, DT, int(TAVG_REF / DT), rngR,
                       win_from=0, varpi=True, esc_ref=th_star, resc=resc_op)
        al &= seg["alive"]
        ref_nudged[s] = {"win_mean": seg["win_mean"], "alive": al,
                         "burn_trace": tr,
                         "varpi_s1": seg["varpi_s1"], "varpi_s2": seg["varpi_s2"],
                         "varpi_n": seg["varpi_n"]}
    al_ref = ref_nudged[+1.0]["alive"] & ref_nudged[-1.0]["alive"]
    n_ref = int(np.sum(al_ref))
    A_ref, se_ref_pm, varpi_pm = {}, {}, {}
    for s in (+1.0, -1.0):
        wm = ref_nudged[s]["win_mean"][al_ref]
        A_ref[s] = wm.mean(axis=0)
        se_ref_pm[s] = wm.std(axis=0, ddof=1) / np.sqrt(n_ref)
        _, varpi_pm[s] = varpi_over(al_ref, ref_nudged[s]["varpi_s1"],
                                    ref_nudged[s]["varpi_s2"],
                                    ref_nudged[s]["varpi_n"])
    g_ref = (A_ref[+1.0] - A_ref[-1.0]) / (2.0 * LAM)
    sig_ref = np.sqrt(se_ref_pm[+1.0] ** 2 + se_ref_pm[-1.0] ** 2) / (2.0 * LAM)

    # nudged-phase mixing-bias envelope at the TEST burn t_b (smoothed +/-0.5 t.u.)
    itb = int(TB / DT)
    sm = slice(itb - 50, itb + 50)
    b_env = {}
    for s in (+1.0, -1.0):
        b_raw = np.abs(ref_nudged[s]["burn_trace"][sm].mean(axis=0) - A_ref[s])
        # SE floor of the smoothed batch-mean envelope: the 1-t.u. smoothing is
        # shorter than the ~1/nu autocorrelation time, so no time-averaging gain.
        floor = 2.0 * np.sqrt(varpi_pm[s] / B_REF)
        b_env[s] = np.maximum(b_raw, floor)
    nu_op = partA[str(T_OP)]["nu_slow_mode"]
    damp = (1.0 - np.exp(-nu_op * TAVG)) / (nu_op * TAVG)
    b_mix = (b_env[+1.0] + b_env[-1.0]) * damp / (2.0 * LAM)

    # sampling-std budget per edge (Poincare-bound form, measured Var_pi and nu)
    sig_bound = np.sqrt(2.0 * (varpi_pm[+1.0] + varpi_pm[-1.0])
                        / (nu_op * TAVG)) / (2.0 * LAM)
    nu_cert = corpus[str(T_OP)]["Hstar"]["bias_rate"]
    sig_bound_cert = np.sqrt(2.0 * (varpi_pm[+1.0] + varpi_pm[-1.0])
                             / (nu_cert * TAVG)) / (2.0 * LAM)

    # test estimator: 48 iid warm-start trials
    tst_free = em_steps(warm_tile(B_TEST, rngT), 0.0, T_OP, DT,
                        int((TB + TAVG) / DT), rngT, win_from=int(TB / DT),
                        esc_ref=th_star, resc=resc_op)
    tst = {}
    valid = tst_free["alive"].copy()
    for s in (+1.0, -1.0):
        tn = em_steps(tst_free["theta"].copy(), s * LAM, T_OP, DT,
                      int((TB + TAVG) / DT), rngT, win_from=int(TB / DT),
                      esc_ref=th_star, resc=resc_op)
        tst[s] = tn["win_mean"]
        valid &= tn["alive"]
    # settle-confirm validity on the free end states
    for i in range(B_TEST):
        if valid[i]:
            valid[i] = settle_dist(tst_free["theta"][i], th_star)[0] < 0.5
    n_valid = int(np.sum(valid))
    g_hat = ((tst[+1.0] - tst[-1.0]) / (2.0 * LAM))[valid]     # (n_valid, 175)

    # budget checks (valid trials only)
    sig_tot = np.sqrt(sig_bound ** 2 + b_mix ** 2 + sig_ref ** 2)   # (175,)
    err = g_hat - g_ref
    z = err / sig_tot
    frac_beyond3 = float(np.mean(np.abs(z) > 3.0))
    mean_err2 = float(np.mean(np.sum(err ** 2, axis=1)))
    budget2 = float(np.sum(sig_bound ** 2 + b_mix ** 2 + sig_ref ** 2))

    # vs the exact deterministic gradient
    g_mean = g_hat.mean(axis=0)
    shift = float(np.linalg.norm(g_ref - g_det))
    sig_mean_norm = float(np.sqrt(np.sum(sig_bound ** 2) / max(n_valid, 1)))
    b_mix_norm = float(np.linalg.norm(b_mix))
    lhs_det = float(np.linalg.norm(g_mean - g_det))
    rhs_det = shift + 3.0 * sig_mean_norm + b_mix_norm
    C2_rel = 0.20    # ep_toy deterministic symmetric-bias anchor (rel err / lambda^2)
    b_nudge_norm = C2_rel * LAM ** 2 * float(np.linalg.norm(g_det))

    results["partC_budget"] = {
        "knobs": {"lambda": LAM, "t_b": TB, "T_avg": TAVG, "T": T_OP,
                  "n_trials": B_TEST, "protocol": "warm-start (coherence-gated)"},
        "cold_start_context": {"n": 32, "n_in_basin": int(np.sum(cold_in))},
        "nu_used": nu_op, "window_damp_factor": damp,
        "n_valid_trials": n_valid, "n_ref_survivors": n_ref,
        "g_det_norm": float(np.linalg.norm(g_det)),
        "g_ref_vs_g_det_shift_norm": shift,
        "budget_norms": {"sampling": float(np.sqrt(np.sum(sig_bound ** 2))),
                         "mixing": b_mix_norm,
                         "nudge_bias_anchor": b_nudge_norm,
                         "reference": float(np.linalg.norm(sig_ref)),
                         "sampling_certified_rate": float(
                             np.sqrt(np.sum(sig_bound_cert ** 2)))},
        "frac_z_beyond_3": frac_beyond3,
        "mean_err2_vs_ref": mean_err2, "budget_err2": budget2,
        "err2_margin": mean_err2 / budget2,
        "err_norm_mean_vs_det": lhs_det, "budget_vs_det": rhs_det,
        "cos_gmean_gdet": float(np.dot(g_mean, g_det)
                                / (np.linalg.norm(g_mean) * np.linalg.norm(g_det))),
        "cos_gref_gdet": float(np.dot(g_ref, g_det)
                               / (np.linalg.norm(g_ref) * np.linalg.norm(g_det))),
        "free_loss_context": float(np.mean(
            sdi.net_cost(tst_free["theta"][valid], TARGET0))),
    }
    c = results["partC_budget"]
    print(f"  reference survivors {n_ref}/{B_REF}; valid test trials "
          f"{n_valid}/{B_TEST}")
    print(f"  ||g_det|| = {c['g_det_norm']:.4f}; basin finite-T shift "
          f"||g_ref - g_det|| = {shift:.4f}; cos(g_ref, g_det) = "
          f"{c['cos_gref_gdet']:.4f}")
    print(f"  budget norms: sampling {c['budget_norms']['sampling']:.4f} "
          f"(certified-rate column {c['budget_norms']['sampling_certified_rate']:.1f}), "
          f"mixing {b_mix_norm:.4f}, nudge-anchor {b_nudge_norm:.5f}, "
          f"reference {c['budget_norms']['reference']:.4f}")
    print(f"  per-(trial,edge): {100 * frac_beyond3:.3f}% beyond 3 sigma "
          f"(gate <= {100 * GATE_Z_FRAC}%)")
    print(f"  vector: mean||err||^2 = {mean_err2:.4f} vs budget {budget2:.4f} "
          f"(margin {mean_err2 / budget2:.3f})")
    print(f"  vs exact: ||mean g_hat - g_det|| = {lhs_det:.4f} vs "
          f"shift+3SE+mix = {rhs_det:.4f}; cos(mean g_hat, g_det) = "
          f"{c['cos_gmean_gdet']:.4f}")

    # ---------------- verdicts ------------------------------------------------
    print("\n" + "=" * 78)
    print("VERDICTS (gates in the basin-conditioned frame)")
    print("=" * 78)
    v = {}
    v["V0_task_identity"] = task_match
    v["V0_detail"] = f"mu = {mu:.12f} vs stored {mu_ref:.12f}"
    ok1 = all(partA[str(Tm)]["nu_min_over_observables"]
              > partA[str(Tm)]["corpus_bias_rate_bound_max"] for Tm in T_MIX_SWEEP)
    v["V1_corpus_rate_bound_holds_all_T"] = bool(ok1)
    v["V1_detail"] = "; ".join(
        f"T={Tm}: nu_min {partA[str(Tm)]['nu_min_over_observables']:.4f} vs bound "
        f"{partA[str(Tm)]['corpus_bias_rate_bound_max']:.2e} "
        f"(slack {partA[str(Tm)]['slack_vs_corpus']:.0f}x)" for Tm in T_MIX_SWEEP)
    ok2 = all(abs(partA[str(Tm)]["nu_slow_mode"] / mu - 1.0) <= GATE_RATE_MATCH
              for Tm in (0.02, 0.05))
    ok2d = partA["dt_control"]["rel_change"] <= GATE_DT
    v["V2_local_rate_matches_mu"] = bool(ok2 and ok2d)
    v["V2_detail"] = (f"nu/mu at T=0.02: {partA['0.02']['nu_slow_mode'] / mu:.3f}, "
                      f"T=0.05: {partA['0.05']['nu_slow_mode'] / mu:.3f} "
                      f"(gate 1+/-{GATE_RATE_MATCH}); dt-halving "
                      f"{100 * partA['dt_control']['rel_change']:.2f}% "
                      f"(gate {100 * GATE_DT}%)")
    med = results["partB_variance"]["slope_median"]
    ok3 = (GATE_SLOPE_MED[0] <= med <= GATE_SLOPE_MED[1]
           and all(GATE_SLOPE_EACH[0] <= s <= GATE_SLOPE_EACH[1] for s in slopes))
    v["V3_variance_scales_1_over_Ta"] = bool(ok3)
    v["V3_detail"] = (f"median slope {med:.3f} (gate {GATE_SLOPE_MED}); per-edge "
                      f"{[round(s, 3) for s in slopes]} (gate {GATE_SLOPE_EACH}); "
                      f"unconditioned median {float(np.median(slopes_u)):.3f} "
                      f"(reported)")
    ok4 = worst <= GATE_VAR_TOL
    v["V4_poincare_variance_bound_holds"] = bool(ok4)
    v["V4_detail"] = (f"worst conditioned Var/bound margin (Ta>=10) = {worst:.3f} "
                      f"(gate <= {GATE_VAR_TOL}); unconditioned worst = "
                      f"{worst_u:.3f} (reported — the local/global split)")
    ok5 = frac_beyond3 <= GATE_Z_FRAC
    v["V5_composed_per_edge_within_3sigma_budget"] = bool(ok5)
    v["V5_detail"] = (f"{100 * frac_beyond3:.3f}% of {n_valid * N_EDGES} "
                      f"(trial,edge) samples beyond 3 sigma (gate "
                      f"{100 * GATE_Z_FRAC}%)")
    ok6 = mean_err2 <= budget2
    v["V6_composed_vector_budget_holds"] = bool(ok6)
    v["V6_detail"] = (f"mean||g_hat - g_ref||^2 = {mean_err2:.4f} <= budget "
                      f"{budget2:.4f} (margin {mean_err2 / budget2:.3f})")
    ok7 = lhs_det <= rhs_det
    v["V7_vs_exact_gradient_within_shift_plus_budget"] = bool(ok7)
    v["V7_detail"] = (f"||mean g_hat - g_det|| = {lhs_det:.4f} <= "
                      f"shift {shift:.4f} + 3SE {3 * sig_mean_norm:.4f} + "
                      f"mix {b_mix_norm:.4f} = {rhs_det:.4f}; "
                      f"cos(mean g_hat, g_det) = {c['cos_gmean_gdet']:.4f}")
    ok8 = n_valid >= GATE_VALID_MIN
    v["V8_valid_trial_count"] = bool(ok8)
    v["V8_detail"] = (f"{n_valid}/{B_TEST} warm-start trials valid (gate >= "
                      f"{GATE_VALID_MIN}); cold-start context "
                      f"{int(np.sum(cold_in))}/32 in-basin (reported, no gate)")
    for k in sorted(v):
        if k.endswith("_detail"):
            print(f"      {v[k]}")
        else:
            print(f"  [{'PASS' if v[k] else 'FAIL'}] {k}")
    results["verdicts"] = v
    all_pass = all(val for k, val in v.items() if not k.endswith("_detail"))
    print(f"\n  OVERALL: {'ALL PASS (exit 0)' if all_pass else 'FAIL (exit 1)'}")

    results["runtime_seconds"] = round(time.time() - t0, 1)
    out = os.path.join(HERE, "langevin_estimator_results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"results written to {out} ({results['runtime_seconds']} s)")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
