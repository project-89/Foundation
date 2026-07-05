#!/usr/bin/env python3
"""
THE L2 NUMERIC PRE-CHECK — does the constrained CLR loop rest at the 2/pi WALL or at an INTERIOR
point? (2026-07-05, EXPLORATORY-DIAGNOSTIC — feeds the T-PD prereg, NOT a verdict).

Spec: RG_BRIDGE_IDENTITY_2026-07-05.md §4.4 (the "cheapest numerical PRE-CHECK").  A small
three-timescale constrained CLR loop:

  fast    (rate a):  theta Langevin at FIXED (K-field, D_eval), n_fast steps  ->  samples rho_{beta,K}
                     and MEASURES the per-bond thermal coherence c_ij = <cos(dtheta_ij)>.
                     (This is the SCHA thermal average the CENTRAL PHYSICS CANDIDATE is about: the
                      CLR drive writes the FLUCTUATION-AVERAGED alignment into K.)
  slow    (rate b):  per-bond CLR  K_dot = eta[ R0(K) c_ij - 2K/r ]  -  mu   (the ACTUAL rule + dual pull)
  slowest (rate c):  mu <- [ mu + c_dual (K_eff - 2/pi) ]_+          (projected dual ascent)

with the legality band g = K_eff - 2/pi enforced as the A9'-style ceiling, TWO ways:
  * DUAL   : the projected dual ascent above (measures the multiplier mu directly);
  * PROJECT: bang-bang / projection  K_i <- min(K_i, 2/pi)  after the unconstrained drive step
             (the projection FORCE per step = the effective multiplier mu_eff).

THREE NAMED OBJECTS kept distinct (the program's same-value-wrong-object guard):
  [BARE-K]     : the per-bond coupling FIELD K_ij under CLR relaxation (reported as mean/std).
  [EFF-K_eff]  : its OPERATING MEAN = mean surviving-bond K (K>0.1) = the coupling entering g.
  [RENORM-Y]   : NOT measured here (that is the L1 direct check).  This rig is about the DYNAMICS
                 (where does the loop LAND), not the stiffness identity.

BOTH-WAY QUESTION (frozen BEFORE the run):
  Does (K_eff, mu) converge to the BOUNDARY (K_eff -> 2/pi, mu > 0, wall active), or to an INTERIOR
  point / limit cycle / divergence?  Measure asymptotic K_eff/D vs 2/pi, the constraint-activity
  fraction, and the effective mu = the projection-force magnitude (== mu/eta, comparable to the
  repel cert's +0.11921).

FROZEN ANALYTIC EXPECTATION (both directions, stated before launch):
  * The UNCONSTRAINED CLR well K* (repel cert) is 2.7242 at r=6.92 (2.112 at r=5.905) -- BOTH >> 2/pi,
    i.e. the unconstrained attractor is INFEASIBLE (above the ceiling).  So IF the drive at the ceiling
    points UP (positive), the constraint MUST bind => BOUNDARY-ACTIVE.
  * Drive at the ceiling (per eta):  drive_raw(2/pi) = R0(2/pi) c - 2(2/pi)/r.  With cold c ~ 1:
      r=6.92 :  0.30320 - 0.18410 = +0.11910   (== repel cert +0.11921, c=1)
      r=5.905:  0.30320 - 0.21575 = +0.08745
    Both > 0 => cold phase presses the ceiling; mu/eta -> drive_raw(2/pi).
  * BUT c is the MEASURED thermal average c(beta=K/D).  If a NOISE-phase D drives c below
    2(2/pi)/(r R0(2/pi)) (= 0.6072 at r=6.92), drive_raw(2/pi) turns NEGATIVE => the ceiling goes
    INACTIVE (the interior rest K<2/pi becomes feasible).  Cold c-crossing (spin-wave e^{-D/4K}) at
    K=2/pi predicts the flip near D ~ 1.27.  So NOISE-phase D is the arm that can turn the wall off --
    the dynamics analogue of the L1 "NOISE breaks" result.

HONEST LABELS: STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE / HYPOTHESIS.  Never round up.
This is EXPLORATORY-DIAGNOSTIC: it does NOT prove T-PD (G3).  It FALSIFIES the Edge-Law *dynamics* if
the loop rests interior in the cold phase, and it quantifies mu for the T-PD prereg pass-band.

IMPORTS (each named by WHICH OBJECT it is):
  * r* = 6.92     : emergent CLR budget (repel cert; well 2.7242, drift +0.11921 at 2/pi).   [IMPORTED]
  * r* = 5.905    : paper chiral-geometry budget (well 2.112).                                [IMPORTED]
  * K_BKT = 2/pi  : NK universal jump / vortex-marginality (the ceiling value); an IMPORT.     [IMPORTED]
  * R0(K)=I1/I0   : Bessel coherence ratio in the CLR fixed point.                             [STANDARD]

NON-FORK: lattice geometry + DT imported from the FROZEN edge_memory_v2 rig.  The per-bond theta
gradient and R0 mirror l1_direct_check.py.  The ONLY new object is the constrained three-timescale loop.

Run:  python3 l2_precheck.py --smoke     # machinery + analytic FP cross-checks + short loop
      python3 l2_precheck.py --run       # the EXPLORATORY sweep (3 seeds; ~minutes) + results JSON
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edge_memory_v2 as v2   # noqa: E402  (lattice_neighbors, DT — FROZEN geometry, no fork)

try:
    from scipy.special import i0 as _i0, i1 as _i1
    _HAVE_SCIPY = True
except Exception:  # noqa: BLE001
    _HAVE_SCIPY = False


# ============================================================================
# FROZEN CONSTANTS (frozen BEFORE any run)
# ============================================================================
DT = v2.DT                          # 0.01 EM step (IMPORTED convention)
K_BKT = 2.0 / math.pi               # 0.63662 — the ceiling value [IMPORTED: NK jump / vortex marginality]
R_STAR = 6.92                       # [IMPORTED] emergent CLR budget (repel cert; well 2.7242)
R_STAR_PAPER = 5.905                # [IMPORTED] paper chiral-geometry budget (well 2.112)
SURVIVE_THRESH = 0.10               # "surviving bonds K>0.1" (paper mean-over-surviving rule)

# --- the three timescales (frozen; a >> b >> c) ---
N_FAST_BURN = 200                   # fast: theta relaxation at fixed (K,D) before sampling c  (rate a)
N_FAST_SAMPLE = 300                 # fast: c_ij = <cos dtheta> averaged over this window
FAST_SAMPLE_EVERY = 3
ETA_K = 0.020                       # slow: per-bond CLR rate (rate b)
C_DUAL = 0.0040                     # slowest: dual-ascent rate (rate c);  c/b = 0.20 (separation)
N_SLOW = 600                        # number of slow K-steps (each preceded by a fast relaxation)
DUAL_EVERY = 1                      # mu updated every slow step (separation carried by C_DUAL<<ETA_K)

# --- the sweep (frozen) ---
L_MAIN = 16                         # verdict lattice (spec: L=16-32)
L_ROBUST = 24                       # size robustness (cold arm only)
D_ARMS = {"ANNEAL": 0.05, "WARM": 0.50, "NOISE": 1.50}   # [DESIGN, = A9' cold/mid/hot noise]
SEEDS = [301, 302, 303]             # fresh (NOT v1{42..} / v2{101..} / l1{201..})
K_INIT = 0.40                       # start BELOW the ceiling (feasible) so binding is EARNED not imposed

# --- FROZEN both-way tokens / thresholds ---
TOL_KEFF = 0.03                     # |K_eff - 2/pi| <= 0.03 counts as "at the boundary"
ACTIVE_FRAC_MIN = 0.80             # constraint-activity fraction over the tail for "wall ACTIVE"
INTERIOR_MARGIN = 0.05             # K_eff <= 2/pi - 0.05 with mu ~ 0 => INTERIOR rest
MU_SETTLE_TOL = 0.15               # tail |mu_2ndhalf - mu_1sthalf|/(|mu_full|+eps) <= 0.15 => settled
TAIL_FRAC = 0.25                   # last 25% of the trajectory = the "asymptotic" window
MU_PASSBAND_REL = 0.25             # converged mu/eta within 25% of analytic drive_raw(2/pi; c_meas)

# repel-cert reference values (reproduced inline in smoke)
CERT_DRIFT_2PI_C1 = 0.11921        # drive_raw(2/pi) at c=1, r=6.92  (== repel cert)
CERT_WELL_692 = 2.7242
CERT_WELL_5905 = 2.112


# ============================================================================
# R0 — Bessel coherence ratio (CLR fixed-point core) [STANDARD]
# ============================================================================
def R0(K):
    K = np.asarray(K, dtype=float)
    out = np.zeros_like(K)
    pos = K > 1e-12
    if _HAVE_SCIPY:
        out[pos] = _i1(K[pos]) / _i0(K[pos])
    else:
        k = K[pos]; r = np.zeros_like(k)
        for n in range(60, 0, -1):
            r = 1.0 / (2.0 * n / k + r)
        out[pos] = r
    return out if out.ndim else float(out)


def R0_scalar(K):
    if _HAVE_SCIPY:
        return float(_i1(K) / _i0(K)) if K > 1e-12 else 0.0
    return float(R0(np.array([K]))[0])


def grad_H_perbond(theta, PI, PJ, N, Kbond):
    """grad of H = -sum_bonds K_ij cos(th_i-th_j) with a per-bond coupling field (mirrors l1 rig)."""
    s = Kbond * np.sin(theta[PI] - theta[PJ])
    g = np.zeros(N)
    np.add.at(g, PI, s)
    np.add.at(g, PJ, -s)
    return g


# ============================================================================
# FAST LAYER (rate a) — theta Langevin at FIXED (K-field, D); measures per-bond thermal c_ij
# ============================================================================
def fast_relax_and_measure_c(theta, PI, PJ, N, Kbond, D, rng,
                             n_burn=N_FAST_BURN, n_sample=N_FAST_SAMPLE, every=FAST_SAMPLE_EVERY, dt=DT):
    """Warm-started (theta carried across slow steps) short relaxation at fixed (K,D), then measure
    c_ij = <cos(dtheta_ij)> over the sample window.  Returns (theta, c_bond, r_global).
    At D=0 the state is static: c_ij = cos(dtheta_ij) of the current (frozen) config, no averaging."""
    if D <= 0.0:
        d = theta[PI] - theta[PJ]
        c = np.cos(d)
        rbar = float(abs(np.mean(np.exp(1j * theta))))
        return theta, c, rbar
    noise = math.sqrt(2.0 * D * dt)
    for _ in range(n_burn):
        g = grad_H_perbond(theta, PI, PJ, N, Kbond)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    acc = np.zeros(len(PI)); rbar = 0.0; cnt = 0; step = 0
    while cnt < n_sample:
        g = grad_H_perbond(theta, PI, PJ, N, Kbond)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % every == 0:
            acc += np.cos(theta[PI] - theta[PJ])
            rbar += float(abs(np.mean(np.exp(1j * theta))))
            cnt += 1
    return theta, acc / max(cnt, 1), rbar / max(cnt, 1)


# ============================================================================
# THE CONSTRAINED THREE-TIMESCALE LOOP (the new object)
# ============================================================================
def run_loop(L, D, seed, r=R_STAR, enforce="DUAL",
             eta=ETA_K, c_dual=C_DUAL, n_slow=N_SLOW, dual_every=DUAL_EVERY,
             k_init=K_INIT, verbose=False):
    """One constrained CLR loop.  enforce in {DUAL, PROJECT}.
    Returns the trajectory diagnostics + the frozen asymptotics (tail means, activity fraction, mu_eff)."""
    PI, PJ, N = v2.lattice_neighbors(L)
    nb = len(PI)
    rng = np.random.default_rng(seed + 900)
    # coherent ordered patch (bulk sector; the 1-D scalar-g stand-in of G2 -- sector caveat carried)
    theta = 0.01 * rng.standard_normal(N)
    Kbond = np.full(nb, float(k_init))
    mu = 0.0

    K_eff_t, mu_t, c_t, active_t, proj_force_t, r_t = [], [], [], [], [], []
    for it in range(n_slow):
        # --- fast (rate a): relax + measure thermal coherence ---
        theta, c_bond, rbar = fast_relax_and_measure_c(theta, PI, PJ, N, Kbond, D, rng)
        # --- slow (rate b): per-bond CLR drive ---
        drive_raw = R0(Kbond) * c_bond - 2.0 * Kbond / r          # K_dot / eta   (the ACTUAL rule)
        proj_force = 0.0
        if enforce == "DUAL":
            Kbond = Kbond + eta * drive_raw - mu                   # dual pull (uniform; per-bond ceiling)
            Kbond = np.maximum(Kbond, 0.0)
        elif enforce == "PROJECT":
            Kpre = Kbond + eta * drive_raw
            Kpre = np.maximum(Kpre, 0.0)
            Kpost = np.minimum(Kpre, K_BKT)                        # bang-bang ceiling at 2/pi
            proj_force = float(np.mean((Kpre - Kpost)))            # projection force this step (~mu*eta)
            Kbond = Kpost
        else:
            raise ValueError(enforce)

        alive = Kbond > SURVIVE_THRESH
        K_eff = float(np.mean(Kbond[alive])) if alive.any() else 0.0
        g = K_eff - K_BKT
        # --- slowest (rate c): projected dual ascent (DUAL mode only) ---
        if enforce == "DUAL" and (it % dual_every == 0):
            mu = max(0.0, mu + c_dual * g)

        active = (g >= -TOL_KEFF) and (mu > 1e-6 if enforce == "DUAL" else proj_force > 1e-9)
        K_eff_t.append(K_eff); mu_t.append(mu); c_t.append(float(np.mean(c_bond[alive]) if alive.any() else 0.0))
        active_t.append(bool(active)); proj_force_t.append(proj_force); r_t.append(rbar)

    K_eff_t = np.array(K_eff_t); mu_t = np.array(mu_t); c_t = np.array(c_t)
    active_t = np.array(active_t); proj_force_t = np.array(proj_force_t); r_t = np.array(r_t)

    tail = slice(int((1 - TAIL_FRAC) * n_slow), n_slow)
    K_eff_tail = float(np.mean(K_eff_t[tail]))
    c_tail = float(np.mean(c_t[tail]))
    active_frac = float(np.mean(active_t[tail]))
    r_tail = float(np.mean(r_t[tail]))

    # effective mu/eta (comparable to the cert +0.11921):
    if enforce == "DUAL":
        mu_eff_over_eta = float(np.mean(mu_t[tail])) / eta        # mu -> eta*drive_raw at FP => mu/eta
        # settle gate: compare 3rd quarter vs 4th quarter of the mu trajectory
        m1 = float(np.mean(mu_t[int(0.5 * n_slow):int(0.75 * n_slow)]))
        m2 = float(np.mean(mu_t[int(0.75 * n_slow):]))
        settle = abs(m2 - m1) / (abs(0.5 * (m1 + m2)) + 1e-9)
    else:
        mu_eff_over_eta = float(np.mean(proj_force_t[tail])) / eta   # projection force / eta = drive_raw at ceiling
        p1 = float(np.mean(proj_force_t[int(0.5 * n_slow):int(0.75 * n_slow)]))
        p2 = float(np.mean(proj_force_t[int(0.75 * n_slow):]))
        settle = abs(p2 - p1) / (abs(0.5 * (p1 + p2)) + 1e-9)

    # analytic drive at the ceiling using the MEASURED tail coherence (the SCHA point)
    drive_raw_ceiling_cmeas = R0_scalar(K_BKT) * c_tail - 2.0 * K_BKT / r

    return {
        "L": L, "D": D, "seed": seed, "r": r, "enforce": enforce,
        "n_slow": n_slow, "eta": eta, "c_dual": c_dual,
        "K_eff_tail": K_eff_tail, "c_tail": c_tail, "r_tail": r_tail,
        "active_frac_tail": active_frac, "mu_eff_over_eta": mu_eff_over_eta,
        "mu_settle_drift": float(settle),
        "drive_raw_ceiling_cmeas": float(drive_raw_ceiling_cmeas),
        "K_eff_init": float(k_init),
        # sparse trajectory (for the doc): every ~n_slow/40 points
        "traj_K_eff": [float(x) for x in K_eff_t[:: max(1, n_slow // 40)]],
        "traj_mu_over_eta": [float(x / eta) for x in (mu_t if enforce == "DUAL" else proj_force_t)[:: max(1, n_slow // 40)]],
        "traj_active": [bool(x) for x in active_t[:: max(1, n_slow // 40)]],
    }


# ============================================================================
# ADJUDICATION — the frozen both-way token
# ============================================================================
def token_for(res):
    """Frozen both-way classification of a single (D, enforce) result (mean over seeds is classified
    upstream; this classifies an aggregate dict with the same keys)."""
    K_eff = res["K_eff_tail"]; af = res["active_frac_tail"]; mu = res["mu_eff_over_eta"]
    settle = res["mu_settle_drift"]
    at_boundary = abs(K_eff - K_BKT) <= TOL_KEFF
    interior = (K_eff <= K_BKT - INTERIOR_MARGIN)
    if settle > MU_SETTLE_TOL and not at_boundary:
        return "TIMESCALE-INSUFFICIENT", ("neither settled nor at the boundary "
                                          f"(mu drift {settle:.2f} > {MU_SETTLE_TOL})")
    if at_boundary and af >= ACTIVE_FRAC_MIN and mu > 1e-3:
        return "BOUNDARY-ACTIVE", (f"K_eff->2/pi (|d|={abs(K_eff-K_BKT):.3f}); wall active "
                                   f"{af*100:.0f}% of tail; mu/eta={mu:+.4f}>0")
    if interior and mu <= 1e-2 and af < ACTIVE_FRAC_MIN:
        return "INTERIOR-REST", (f"K_eff={K_eff:.3f} < 2/pi with mu/eta={mu:+.4f}~0 -- wall INACTIVE; "
                                 "constraint vacuous (Edge-Law dynamics not exercised here)")
    return "UNRESOLVED", (f"K_eff={K_eff:.3f} mu/eta={mu:+.4f} active_frac={af:.2f} "
                          "-- neither clean boundary nor clean interior")


# ============================================================================
# SMOKE — analytic cross-checks + a short loop
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke"}
    print("=" * 92)
    print("L2 PRE-CHECK [SMOKE] — analytic FP cross-checks + short constrained loop (NOT the sweep)")
    print("=" * 92)

    # [1] R0 + repel-cert reproduction
    r0b = R0_scalar(K_BKT)
    drift_692 = r0b - 2.0 * K_BKT / R_STAR
    drift_5905 = r0b - 2.0 * K_BKT / R_STAR_PAPER
    from scipy.optimize import brentq
    well_692 = brentq(lambda K: R0_scalar(K) - 2 * K / R_STAR, 1.0, 5.0)
    well_5905 = brentq(lambda K: R0_scalar(K) - 2 * K / R_STAR_PAPER, 1.0, 5.0)
    ok1 = (abs(r0b - 0.30320246) < 1e-6 and abs(drift_692 - CERT_DRIFT_2PI_C1) < 1e-3
           and abs(well_692 - CERT_WELL_692) < 1e-2 and abs(well_5905 - CERT_WELL_5905) < 5e-3)
    print(f"\n[1] R0(2/pi)={r0b:.8f}  drift_raw(2/pi;c=1) r=6.92:{drift_692:+.5f} (cert +0.11921)  "
          f"r=5.905:{drift_5905:+.5f}")
    print(f"    well r=6.92: {well_692:.4f} (cert 2.7242)  well r=5.905: {well_5905:.4f} (cert 2.112)  "
          f"BOTH > 2/pi={K_BKT:.4f} => unconstrained attractor INFEASIBLE  {'PASS' if ok1 else 'FAIL'}")
    out["smoke1_cert"] = {"R0_2pi": r0b, "drift_692": drift_692, "drift_5905": drift_5905,
                          "well_692": well_692, "well_5905": well_5905, "pass": bool(ok1)}

    # [2] c-crossing where the ceiling drive flips sign (r=6.92): c* = 2(2/pi)/(r R0)
    c_star = 2.0 * K_BKT / (R_STAR * r0b)
    print(f"\n[2] ceiling-drive sign flip at c* = 2(2/pi)/(r*R0) = {c_star:.4f}  (r=6.92): c>c* presses UP, "
          f"c<c* the wall goes INACTIVE")
    out["smoke2_cstar"] = {"c_star_692": float(c_star)}

    # [3] short DUAL loop, cold (should press the wall) + short NOISE loop
    print("\n[3] SHORT LOOPS (L=12, n_slow=120 — machinery only):")
    r_cold = run_loop(12, D=0.05, seed=301, enforce="DUAL", n_slow=120)
    r_hot = run_loop(12, D=1.50, seed=301, enforce="DUAL", n_slow=120)
    r_proj = run_loop(12, D=0.05, seed=301, enforce="PROJECT", n_slow=120)
    for tag, rr in (("cold-DUAL", r_cold), ("hot-DUAL", r_hot), ("cold-PROJECT", r_proj)):
        tk, why = token_for(rr)
        print(f"    {tag:14s}: K_eff_tail={rr['K_eff_tail']:.4f} c_tail={rr['c_tail']:.3f} "
              f"mu/eta={rr['mu_eff_over_eta']:+.4f} active={rr['active_frac_tail']:.2f} -> {tk}")
    finite = all(math.isfinite(x["K_eff_tail"]) and math.isfinite(x["mu_eff_over_eta"])
                 for x in (r_cold, r_hot, r_proj))
    out["smoke3_loops"] = {"cold": r_cold["K_eff_tail"], "hot": r_hot["K_eff_tail"],
                           "cold_mu": r_cold["mu_eff_over_eta"], "pass": bool(finite)}
    print(f"    -> all loops finite: {'PASS' if finite else 'FAIL'}")

    out["smoke_pass"] = bool(ok1 and finite)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 92)
    print(f"SMOKE: cert_reproduced={ok1} loops_finite={finite} -> {'ALL PASS' if out['smoke_pass'] else 'FAIL'} "
          f"({out['runtime_seconds']}s)")
    print("=" * 92)
    with open(os.path.join(here, "l2_precheck_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# THE EXPLORATORY SWEEP
# ============================================================================
def run_sweep():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 92)
    print("L2 PRE-CHECK [SWEEP] — EXPLORATORY-DIAGNOSTIC (feeds T-PD prereg; NOT a verdict)")
    print("=" * 92)
    results = {"mode": "exploratory-sweep", "label": "EXPLORATORY-DIAGNOSTIC",
               "frozen": frozen_constants(), "runs": [], "aggregates": [], "timescale_sweep": [],
               "r_sweep": [], "size_robust": []}

    def agg_over_seeds(L, D, r, enforce, seeds=SEEDS):
        rows = [run_loop(L, D, seed, r=r, enforce=enforce) for seed in seeds]
        for row in rows:
            results["runs"].append({k: row[k] for k in
                ("L", "D", "seed", "r", "enforce", "K_eff_tail", "c_tail", "r_tail",
                 "active_frac_tail", "mu_eff_over_eta", "mu_settle_drift", "drive_raw_ceiling_cmeas")})
        a = {k: float(np.mean([row[k] for row in rows])) for k in
             ("K_eff_tail", "c_tail", "r_tail", "active_frac_tail", "mu_eff_over_eta",
              "mu_settle_drift", "drive_raw_ceiling_cmeas")}
        a["K_eff_std"] = float(np.std([row["K_eff_tail"] for row in rows]))
        a["mu_std"] = float(np.std([row["mu_eff_over_eta"] for row in rows]))
        a.update({"L": L, "D": D, "r": r, "enforce": enforce, "n_seeds": len(seeds)})
        tk, why = token_for(a)
        a["TOKEN"] = tk; a["why"] = why
        # keep one representative trajectory (seed 0)
        a["traj_K_eff"] = rows[0]["traj_K_eff"]; a["traj_mu_over_eta"] = rows[0]["traj_mu_over_eta"]
        return a

    # --- PRIMARY: the 3 D-arms x 2 enforcements at L_MAIN, r=6.92, 3 seeds ---
    print("\n[PRIMARY] L=16, r=6.92, 3 seeds — the D-arm x enforcement grid:")
    for D_name, D in D_ARMS.items():
        for enforce in ("DUAL", "PROJECT"):
            a = agg_over_seeds(L_MAIN, D, R_STAR, enforce)
            a["D_name"] = D_name
            results["aggregates"].append(a)
            print(f"  {D_name:8s} D={D:.2f} {enforce:8s}: K_eff={a['K_eff_tail']:.4f}+-{a['K_eff_std']:.3f} "
                  f"c={a['c_tail']:.3f} mu/eta={a['mu_eff_over_eta']:+.4f}+-{a['mu_std']:.3f} "
                  f"active={a['active_frac_tail']:.2f} drive_c*={a['drive_raw_ceiling_cmeas']:+.4f} "
                  f"[{a['TOKEN']}]")

    # --- GUARD 1: timescale-separation sweep (cold DUAL, vary c_dual/eta) ---
    print("\n[GUARD-1 timescale separation] cold ANNEAL DUAL, vary c_dual/eta (robust boundary != transient):")
    for cd in (0.0020, 0.0040, 0.0080):
        rows = [run_loop(L_MAIN, 0.05, s, enforce="DUAL", c_dual=cd) for s in SEEDS]
        Ke = float(np.mean([x["K_eff_tail"] for x in rows]))
        mu = float(np.mean([x["mu_eff_over_eta"] for x in rows]))
        af = float(np.mean([x["active_frac_tail"] for x in rows]))
        results["timescale_sweep"].append({"c_dual": cd, "ratio_c_over_b": cd / ETA_K,
                                            "K_eff_tail": Ke, "mu_eff_over_eta": mu, "active_frac": af})
        print(f"  c_dual={cd:.4f} (c/b={cd/ETA_K:.2f}): K_eff={Ke:.4f} mu/eta={mu:+.4f} active={af:.2f}")

    # --- ROBUSTNESS: r=5.905 (cold), and L=24 (cold) ---
    print("\n[ROBUST] r=5.905 cold-DUAL and L=24 cold-DUAL:")
    a_r = agg_over_seeds(L_MAIN, 0.05, R_STAR_PAPER, "DUAL"); a_r["D_name"] = "ANNEAL"
    results["r_sweep"].append(a_r)
    print(f"  r=5.905 L=16: K_eff={a_r['K_eff_tail']:.4f} mu/eta={a_r['mu_eff_over_eta']:+.4f} "
          f"active={a_r['active_frac_tail']:.2f} [{a_r['TOKEN']}] "
          f"(analytic drift@2/pi,c=1 = +0.0875)")
    a_L = agg_over_seeds(L_ROBUST, 0.05, R_STAR, "DUAL"); a_L["D_name"] = "ANNEAL"
    results["size_robust"].append(a_L)
    print(f"  L=24 r=6.92: K_eff={a_L['K_eff_tail']:.4f} mu/eta={a_L['mu_eff_over_eta']:+.4f} "
          f"active={a_L['active_frac_tail']:.2f} [{a_L['TOKEN']}]")

    # --- top-line reading ---
    cold_dual = next(a for a in results["aggregates"] if a["D_name"] == "ANNEAL" and a["enforce"] == "DUAL")
    cold_proj = next(a for a in results["aggregates"] if a["D_name"] == "ANNEAL" and a["enforce"] == "PROJECT")
    noise_dual = next(a for a in results["aggregates"] if a["D_name"] == "NOISE" and a["enforce"] == "DUAL")
    results["headline"] = {
        "cold_ANNEAL_DUAL_token": cold_dual["TOKEN"], "cold_mu_over_eta": cold_dual["mu_eff_over_eta"],
        "cold_PROJECT_mu_over_eta": cold_proj["mu_eff_over_eta"],
        "cert_reference_mu_over_eta": CERT_DRIFT_2PI_C1,
        "noise_NOISE_DUAL_token": noise_dual["TOKEN"], "noise_K_eff": noise_dual["K_eff_tail"],
        "noise_drive_at_ceiling": noise_dual["drive_raw_ceiling_cmeas"],
    }
    results["runtime_seconds"] = round(time.time() - t0, 1)

    print("\n" + "=" * 92)
    print("HEADLINE (EXPLORATORY-DIAGNOSTIC):")
    print(f"  COLD (ANNEAL D=0.05): {cold_dual['TOKEN']}  mu/eta = {cold_dual['mu_eff_over_eta']:+.4f} (DUAL) / "
          f"{cold_proj['mu_eff_over_eta']:+.4f} (PROJECT)  vs cert +0.11921")
    print(f"  NOISE (D=1.50): {noise_dual['TOKEN']}  K_eff={noise_dual['K_eff_tail']:.4f}  "
          f"drive@ceiling(c_meas)={noise_dual['drive_raw_ceiling_cmeas']:+.4f}")
    print(f"  ({results['runtime_seconds']}s)")
    print("=" * 92)
    with open(os.path.join(here, "l2_precheck_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"wrote {os.path.join(here, 'l2_precheck_results.json')}")
    return results


def frozen_constants():
    return {"DT": DT, "K_BKT_role": "ceiling = NK jump / vortex marginality [IMPORTED]", "K_BKT": K_BKT,
            "r_star": R_STAR, "r_star_paper": R_STAR_PAPER, "survive_thresh": SURVIVE_THRESH,
            "n_fast_burn": N_FAST_BURN, "n_fast_sample": N_FAST_SAMPLE, "eta_K": ETA_K, "c_dual": C_DUAL,
            "c_over_b": C_DUAL / ETA_K, "n_slow": N_SLOW, "L_main": L_MAIN, "L_robust": L_ROBUST,
            "D_arms": D_ARMS, "seeds": SEEDS, "k_init": K_INIT,
            "tokens": "BOUNDARY-ACTIVE | INTERIOR-REST | TIMESCALE-INSUFFICIENT | UNRESOLVED",
            "thresholds": {"TOL_KEFF": TOL_KEFF, "ACTIVE_FRAC_MIN": ACTIVE_FRAC_MIN,
                           "INTERIOR_MARGIN": INTERIOR_MARGIN, "MU_SETTLE_TOL": MU_SETTLE_TOL,
                           "TAIL_FRAC": TAIL_FRAC},
            "cert_ref": {"drift_2pi_c1": CERT_DRIFT_2PI_C1, "well_692": CERT_WELL_692,
                         "well_5905": CERT_WELL_5905},
            "label": "EXPLORATORY-DIAGNOSTIC (feeds T-PD prereg; NOT a verdict)"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--run", action="store_true")
    args = ap.parse_args()
    if args.run:
        run_sweep()
    else:
        smoke()


if __name__ == "__main__":
    main()
