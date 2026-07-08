"""
DRESSED-McBRYAN-SPENCER SPOT-CHECK (B2 research-direction numeric; NO lake).

QUESTION (docs/DRESSED_MS_2026-07-08.md): the textbook MS upper bound gives the
decay exponent eta_MS = 1/(2*pi*K) controlled by the BARE coupling K.  The task:
can re-choosing the complex-translation shift profile a_j AGAINST the vortex-DRESSED
effective coupling (rather than the uniform bare K) sharpen the exponent toward the
RENORMALIZED value 1/(2*pi*K_R)?

THE MS EXPONENT IS AN EFFECTIVE-RESISTANCE.  In the quadratic (small-gradient) regime
the MS bound exponent, minimized over the shift a, is
    exponent(0,x) = -(1/2) * R_eff(0,x)         [derivation: DRESSED_MS_2026-07-08.md sec.2]
where R_eff(0,x) = (e_0-e_x)^T L_c^+ (e_0-e_x) is the effective resistance between 0 and x
in the network whose bond CONDUCTANCES c_ij are exactly the couplings appearing in the
Boltzmann WEIGHT's cosh-cost.  For a uniform conductance c on the 2D lattice,
R_eff(0,x) -> (1/(pi c)) ln|x|, so eta = (1/2) d R_eff/d ln|x| = 1/(2 pi c) -- recovering
the standard MS exponent and VALIDATING the method.

So "dressing the shift" == replacing the uniform conductance c=K_bar by the INHOMOGENEOUS
conductance the substrate actually carries, and reading the exponent off R_eff of THAT
network.  We compare three conductance fields on the SAME deterministic frozen-vortex lattice:
  (bare)   c_ij = K_bar (mean alive-x coupling)             -> eta_bare  = 1/(2 pi K_bar)
  (field)  c_ij = K*_ij  (the inhomogeneous CLR frozen field itself; static bond-disorder)
  (dress)  c_ij = K*_ij cos(Dtheta*_ij)  (the VORTEX-DRESSED diamagnetic bond weight --
                                          the "vortex-dressed effective coupling" of the task)
and against the L1-measured RENORMALIZED target eta_R = 1/(2 pi Upsilon),
Upsilon = K_bar (1 - x_sw - x_vortex - x_para)  [L1_LEMMA_2026-07-05.md].

VERDICT LOGIC: dressed-MS can only re-weight the shift against the WEIGHT's bond
conductances (a STATIC / geometric object).  It CANNOT see the fluctuation
renormalization (x_sw spin-wave Debye-Waller, x_para vortex paramagnon) that softens
K_bar -> K_R, because those are integrated-out fluctuations, invisible to the
first-moment (annealed) MS bound.  So we expect eta_dress to close only the STATIC
x_vortex fraction of the (eta_R - eta_bare) gap, leaving the fluctuation fraction open.

Reuses build_frozen_vortex (l1_direct_check.py) and the L1-lemma term predictions
(x_sw_pred, x_vortex_pred, x_para_pred) verbatim.  Deterministic; no Langevin.
"""
import json
import math
import sys

import numpy as np

import l1_direct_check as ldc
from l1_lemma_check import x_sw_pred, x_para_pred, ARM_D


def build_conductances(state):
    """Extract the three per-bond conductance fields from a frozen-vortex state, restricted
    to ALIVE bonds (K* > SURVIVE_THRESH -- the helicity's own bond set, apples-to-apples with
    the L1 lemma's K_eff_all)."""
    PI = state["PI"]; PJ = state["PJ"]; Kb = state["Kbond"]; theta = state["theta"]
    alive = state["alive"]
    dth = theta[PI] - theta[PJ]
    cosb = np.cos(dth)
    # K_eff_all = mean over alive bonds (same object the L1 lemma normalizes by)
    Kbar = float(np.mean(Kb[alive]))
    diamag_bond = Kb * cosb            # K* cos(Dtheta*)  (>=0 on alive bonds; K*=0 where cos<=0)
    diamag0 = float(np.mean(diamag_bond[alive]))     # <K* cos>_alive  == L1 diamag0
    x_vortex = 1.0 - diamag0 / Kbar                  # L1 x_vortex(core), exact-from-profile
    cond = {
        "bare":  np.where(alive, Kbar, 0.0),
        "field": np.where(alive, Kb, 0.0),
        "dress": np.where(alive, np.maximum(diamag_bond, 0.0), 0.0),
    }
    return cond, Kbar, diamag0, x_vortex, (PI, PJ)


def weighted_laplacian(N, PI, PJ, cond):
    """Dense weighted graph Laplacian L_c for conductances cond (per bond)."""
    Lap = np.zeros((N, N))
    for a, b, c in zip(PI, PJ, cond):
        if c <= 0.0:
            continue
        Lap[a, a] += c
        Lap[b, b] += c
        Lap[a, b] -= c
        Lap[b, a] -= c
    return Lap


def eff_resistance_matrix(Lap):
    """Moore-Penrose pseudoinverse of the (singular, torus) Laplacian; R_eff(s,t) = Lp[s,s]+Lp[t,t]-2Lp[s,t]."""
    return np.linalg.pinv(Lap, hermitian=True)


def reff(Lp, s, t):
    return float(Lp[s, s] + Lp[t, t] - 2.0 * Lp[s, t])


def core_sites(state, L, ring=3):
    """Sites within Chebyshev `ring` of either core plaquette (to be avoided as source/sink)."""
    N = state["N"]
    rows = np.arange(N) // L
    cols = np.arange(N) % L
    bad = np.zeros(N, dtype=bool)
    for (cr, cc) in (state["core_p"], state["core_m"]):
        dr = np.minimum((rows - cr) % L, (cr - rows) % L)
        dc = np.minimum((cols - cc) % L, (cc - cols) % L)
        bad |= (np.maximum(dr, dc) <= ring)
    return bad


def measure_exponents(state, L, seps=None, n_pairs=64, seed=0):
    """For each conductance field, average R_eff over horizontal pairs at separations `seps`
    (offsets chosen away from cores), fit R_eff vs ln(sep) -> slope; eta = slope/2.
    Also return the fixed-separation (d=L//4) mean R_eff ratio vs the bare field."""
    cond, Kbar, diamag0, x_vortex, (PI, PJ) = build_conductances(state)
    N = state["N"]
    if seps is None:
        seps = [d for d in (2, 3, 4, 6, 8, L // 4, L // 3) if 2 <= d <= L // 2]
        seps = sorted(set(seps))
    Lps = {name: eff_resistance_matrix(weighted_laplacian(N, PI, PJ, c)) for name, c in cond.items()}
    bad = core_sites(state, L, ring=3)
    rows = np.arange(N) // L
    cols = np.arange(N) % L
    rng = np.random.default_rng(seed + 99)

    # choose source rows (avoid the core row band); horizontal pair (r,c)->(r,(c+d)%L)
    good_rows = [r for r in range(L)
                 if not bad[r * L: r * L + L].any()]
    if len(good_rows) < 4:                      # fall back: any rows, just skip bad endpoints
        good_rows = list(range(L))

    curves = {name: [] for name in cond}
    for d in seps:
        acc = {name: [] for name in cond}
        # sample columns/rows
        trials = 0
        picks = 0
        while picks < n_pairs and trials < n_pairs * 20:
            trials += 1
            r = good_rows[rng.integers(len(good_rows))]
            c0 = int(rng.integers(L))
            s = r * L + c0
            t = r * L + (c0 + d) % L
            if bad[s] or bad[t]:
                continue
            picks += 1
            for name in cond:
                acc[name].append(reff(Lps[name], s, t))
        for name in cond:
            curves[name].append(float(np.mean(acc[name])) if acc[name] else float("nan"))

    lns = np.log(np.array(seps, dtype=float))
    out = {"L": L, "seps": seps, "Kbar": Kbar, "diamag0": diamag0, "x_vortex": x_vortex}
    for name in cond:
        y = np.array(curves[name])
        A = np.vstack([lns, np.ones_like(lns)]).T
        slope, _ = np.linalg.lstsq(A, y, rcond=None)[0]
        eta = 0.5 * slope
        out[name] = {
            "reff_curve": [float(v) for v in y],
            "slope": float(slope),
            "eta": float(eta),
            "c_eff": float(1.0 / (math.pi * slope)) if slope > 0 else float("nan"),
        }
    # fixed-separation ratio at d = L//4 (robust, geometry-cancelling)
    d_ref = L // 4
    idx = seps.index(d_ref) if d_ref in seps else len(seps) // 2
    rb = curves["bare"][idx]
    out["ratio_dress_over_bare_at_Lq"] = float(curves["dress"][idx] / rb) if rb else float("nan")
    out["ratio_field_over_bare_at_Lq"] = float(curves["field"][idx] / rb) if rb else float("nan")
    out["d_ref"] = d_ref
    return out


def l1_renormalized(L, Kbar, x_vortex):
    """L1 renormalized stiffness Upsilon = Kbar (1 - x_sw - x_vortex - x_para) at the cold ANNEAL point,
    using the DERIVED/anchored L1 term predictions (x_sw, x_para from l1_lemma_check verbatim)."""
    D = ARM_D["ANNEAL"]
    xsw = x_sw_pred(D, Kbar)
    xpa = x_para_pred(L)
    Ups = Kbar * (1.0 - xsw - x_vortex - xpa)
    return {"D": D, "x_sw": xsw, "x_vortex": x_vortex, "x_para": xpa,
            "Upsilon": Ups, "eta_R": 1.0 / (2.0 * math.pi * Ups)}


def run(sizes=(16, 24, 32), seed=201):
    rows = []
    for L in sizes:
        st = ldc.build_frozen_vortex(L, seed)
        ex = measure_exponents(st, L, seed=seed)
        ren = l1_renormalized(L, ex["Kbar"], ex["x_vortex"])
        eta_bare = 1.0 / (2.0 * math.pi * ex["Kbar"])
        eta_dress_fit = ex["dress"]["eta"]
        # dressed exponent from the robust fixed-sep ratio (primary): eta_dress = eta_bare * ratio
        eta_dress_ratio = eta_bare * ex["ratio_dress_over_bare_at_Lq"]
        eta_field_ratio = eta_bare * ex["ratio_field_over_bare_at_Lq"]
        eta_R = ren["eta_R"]
        gap_total = eta_R - eta_bare
        gap_closed_dress = eta_dress_ratio - eta_bare
        frac = gap_closed_dress / gap_total if gap_total else float("nan")
        row = {
            "L": L,
            "Kbar": ex["Kbar"],
            "diamag0": ex["diamag0"],
            "x_sw": ren["x_sw"], "x_vortex": ren["x_vortex"], "x_para": ren["x_para"],
            "Upsilon": ren["Upsilon"],
            "eta_bare": eta_bare,
            "eta_dress_ratio": eta_dress_ratio,
            "eta_field_ratio": eta_field_ratio,
            "eta_dress_fit": eta_dress_fit,
            "eta_bare_fit": ex["bare"]["eta"],
            "eta_R": eta_R,
            "ratio_dress_over_bare": ex["ratio_dress_over_bare_at_Lq"],
            "ratio_field_over_bare": ex["ratio_field_over_bare_at_Lq"],
            "gap_total_eta": gap_total,
            "gap_closed_by_dress": gap_closed_dress,
            "frac_gap_closed": frac,
            "d_ref": ex["d_ref"],
            "method_validation_eta_bare_fit_vs_analytic": {
                "analytic": eta_bare, "fit": ex["bare"]["eta"],
                "rel_err": abs(ex["bare"]["eta"] - eta_bare) / eta_bare},
        }
        rows.append(row)
        print(f"\nL={L}  Kbar={ex['Kbar']:.4f}  diamag0={ex['diamag0']:.4f}")
        print(f"  L1 dressing:  x_sw={ren['x_sw']:.5f}  x_vortex={ren['x_vortex']:.5f}  "
              f"x_para={ren['x_para']:.5f}  ->  Upsilon={ren['Upsilon']:.4f}")
        print(f"  METHOD CHECK (uniform net): eta_bare_analytic={eta_bare:.5f}  "
              f"eta_bare_fit={ex['bare']['eta']:.5f}  "
              f"rel_err={row['method_validation_eta_bare_fit_vs_analytic']['rel_err']*100:.2f}%")
        print(f"  eta_bare            = 1/(2pi Kbar)          = {eta_bare:.5f}")
        print(f"  eta_dress (ratio)   = eta_bare * Reff-ratio = {eta_dress_ratio:.5f}   "
              f"(Reff_dress/Reff_bare = {ex['ratio_dress_over_bare_at_Lq']:.4f})")
        print(f"  eta_field (ratio)   = eta_bare * Reff-ratio = {eta_field_ratio:.5f}   "
              f"(Reff_field/Reff_bare = {ex['ratio_field_over_bare_at_Lq']:.4f})")
        print(f"  eta_R    = 1/(2pi Upsilon) [TRUE target]    = {eta_R:.5f}")
        print(f"  GAP eta_R - eta_bare = {gap_total:+.5f} ;  dressed closes {gap_closed_dress:+.5f} "
              f"=> {frac*100:.1f}% of the gap")
    return rows


if __name__ == "__main__":
    sizes = (16, 24, 32)
    if "--quick" in sys.argv:
        sizes = (16, 24)
    rows = run(sizes)
    # cold-vs-critical framing constant (from EDGE_MEMORY_V2 / helicity_v3)
    beta_c_bare = 1.12          # Hasenbusch square-lattice bare BKT [IMPORTED]
    K_R_crit = 2.0 / math.pi    # NK renormalized jump
    crit_fluct_gap = beta_c_bare / K_R_crit
    summary = {
        "rows": rows,
        "critical_regime_note": {
            "beta_c_bare_IMPORTED": beta_c_bare,
            "K_R_crit_2overpi": K_R_crit,
            "K_bare_over_K_R_at_criticality": crit_fluct_gap,
            "eta_bare_at_crit": 1.0 / (2 * math.pi * beta_c_bare),
            "eta_R_at_crit": 1.0 / (2 * math.pi * K_R_crit),
        },
    }
    with open("dressed_ms_spotcheck_results.json", "w") as f:
        json.dump(summary, f, indent=2)
    print("\n[critical-regime framing] at T_c: K_bare~1.12, K_R=2/pi=0.6366 => fluctuation")
    print(f"  renorm K_bare/K_R = {crit_fluct_gap:.3f} (a {100*(crit_fluct_gap-1):.0f}% softening);")
    print(f"  eta_bare(T_c)=1/(2pi*1.12)={1.0/(2*math.pi*beta_c_bare):.4f}  vs  "
          f"eta_R(T_c)=1/4={1.0/(2*math.pi*K_R_crit):.4f}  -- the STATIC dressing (few %) "
          f"cannot bridge this.")
    print("\nwrote dressed_ms_spotcheck_results.json")
