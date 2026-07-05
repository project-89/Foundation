#!/usr/bin/env python3
"""
THE L1 DIRECT CHECK — [H-STIFF] measured directly (2026-07-05).  Does the CLR-frozen local coupling
K_eff of a single-vortex PLM equal the RENORMALIZED helicity stiffness Upsilon of that SAME frozen
state?  This is the ONE decisive bench measurement of prize link L1 (paper.tex:773 [H-STIFF]),
spec'd verbatim in L1_STIFFNESS_SCOPING_2026-07-05.md §4.4 (3 arms, 4 guards) — implemented here.

WHY IT MATTERS.  The alpha derivation's part-(iii) (paper.tex:753-765) evaluates the vortex free
energy F(R)=(pi*K_eff-2)ln(R/a) at the CLR-frozen local coupling K_eff and reads marginality at
K_eff=2/pi.  But the K that governs the CONTINUUM vortex free energy in the source (Kosterlitz)
physics is the RENORMALIZED (spin-wave-and-pair-dressed) stiffness Upsilon/D, not the bare local
mean.  [H-STIFF] is the claim they coincide up to O(x).  This rig measures the ratio rho and the
dressing x on a real CLR-frozen vortex state — converting L1 from an unproven identification into a
pre-committed measured number.

THE THREE NAMED OBJECTS stay distinct throughout (the program's 4th "same-value-wrong-object" guard):
  * [BARE-K]     : the frozen per-bond coupling FIELD K_ij (from the CLR fixed point on the vortex
                   phase profile).  Reported as a field (mean/std/alive-fraction), never collapsed.
  * [EFF-K_eff]  : its OPERATING MEAN = mean surviving-bond K_ij (K>0.1).  The object the alpha proof
                   plugs into F(R).  (Also the core-bond mean, reported.)
  * [RENORM-Y]   : the measured helicity modulus Upsilon of that SAME frozen state (v2 estimator,
                   imported), dimensionless K_R = Upsilon/D.  The object the NK universal jump is about.
  rho := K_R / [EFF-K_eff].  [H-STIFF] predicts rho ~ 1 (cold).  dressing x := 1 - rho.

THE 3 ARMS (L1_STIFFNESS_SCOPING §2.1/§4.4; x_sw = D/(4K), K~2):
  CONSOLIDATE  D_eval = 0.00   x_sw = 0      predict rho in [0.98,1.02]  (no thermal dressing)
  ANNEAL       D_eval = 0.05   x_sw ~ 0.006  predict rho in [0.98,1.02]  (cold; dressing negligible)
  NOISE        D_eval = 1.5    x_sw ~ 0.19   predict rho DEPARTS O(1)     (hot; the pivotal §2.3 arm)
  CONTROL C    frozen-J thermal lattice, bare beta=2/pi, NO CLR   predict rho ~ 0.5-0.6 (NEG-CONTROL:
               the estimator must DETECT renormalization when it is really present)

THE 4 GUARDS (L1_STIFFNESS_SCOPING §4.4) + a STATIONARITY GATE:
  G1 THETA-VARIANCE   : measure <(Dtheta)^2_nn> directly in each arm (= 2*x_sw) — the physical readout
                        of whether NOISE keeps the local bonds cold (the §2.3 band-selectivity test).
  G2 NO-RETHERMALIZE  : measure Upsilon on the FROZEN config with at most a SINGLE short relaxation at
                        D_eval, K held FROZEN.  A fresh thermal equilibration would BE arm C.
  G3 SIZE-ROBUST      : report rho at L in {16,24,32}.  rho~1 is size-robust (unlike the jump LOCATION,
                        which needs Weber-Minnhagen FSS — NOT claimed here; that is Column B / v3).
  G4 FROZEN-DISCIPLINE: prereg + rig git-committed BEFORE launch (the v2 gate, copied verbatim in
                        prereg_committed()).  --run REFUSES until then.
  G5 STATIONARITY     : split the sampling window in half; require <cos>/diamag stable + winding
                        preserved.  A drifting arm has re-thermalized (G2 breach) => its rho is flagged.

BOTH-WAY FROZEN TOKENS (frozen BEFORE any run):
  H-STIFF-VERIFIED-COLD : rho within tol in BOTH cold arms AND breaks hot (rho_NOISE departs O(1)) AND
                          the control renormalizes (rho_C low).  The dressing physics confirmed BOTH
                          directions — L1 holds at the operating (cold/consolidate) point.
  H-STIFF-VIOLATED      : rho OFF cold (|rho-1|>tol in CONSOLIDATE or ANNEAL).  The bridge L1 span
                          FAILS at the operating point; alpha's 2/pi read carries the burden.  Plainly.
  UNRESOLVED            : anything else (incl. the interesting band-selective §2.3 hold, and the case
                          where the control fails to renormalize so the null cannot be trusted).  The
                          sub-field NOISE_REGIME records the §2.3 discrimination regardless.

HONEST LABELS (mandatory): STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE / HYPOTHESIS.
Never round up.  A NULL is a result.  IMPORTS carried, each named by WHICH OBJECT it is:
  * r* = 5.905                : the CLR parameter (paper.tex:779 table, L=16).                [IMPORTED]
  * K_BKT = 2/pi = 0.63662    : the NK UNIVERSAL JUMP = renormalized stiffness (NOT a bare coupling).  [IMPORTED]
  * K_eq(uncon) = 2.112       : unconstrained CLR max at r* (paper.tex part-i).               [IMPORTED]
  * K_bulk = 16/pi^2 = 1.621  : bulk coupling.                                                [IMPORTED]
  * R0(K)=I1(K)/I0(K)         : the Bessel coherence ratio in the CLR fixed point.            [STANDARD]

Run:  python3 l1_direct_check.py --smoke     # construction (winding=1) + estimator-equivalence + arms run
      python3 l1_direct_check.py --run --confirm-verdict   # GATED verdict (prereg committed BEFORE launch)

DELIBERATE NON-FORK: the helicity estimator, Langevin sampler, lattice geometry and the git gate are
IMPORTED from edge_memory_v2 (FROZEN).  The ONLY additions here are (a) the per-bond generalization of
the scalar-K estimator (verified to REDUCE to the v2 scalar estimator at uniform K — SMOKE 4), and
(b) the CLR-frozen-vortex CONSTRUCTION (which v2 does not have).  See §"IMPORTS" above.
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

# --- IMPORT the FROZEN v2 rig (estimator primitives, Langevin sampler, geometry, gate) — DO NOT FORK ---
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edge_memory_v2 as v2   # noqa: E402  (lattice_neighbors, x_bonds, grad_H_bonds, generic_weights, DT, D_FIXED)

try:
    from scipy.special import i0 as _i0, i1 as _i1   # Bessel I0, I1 for R0
    _HAVE_SCIPY = True
except Exception:  # noqa: BLE001  (pragma: no cover)
    _HAVE_SCIPY = False


# ============================================================================
# FROZEN CONSTANTS (this prereg §3) — every import named by WHICH OBJECT it is
# ============================================================================
DT = v2.DT                       # 0.01 Euler-Maruyama step (IMPORTED from v2, one convention)
R_STAR = 5.905                   # [IMPORTED] the CLR parameter r* (paper.tex:779 table, L=16)
K_BKT = 2.0 / math.pi            # [IMPORTED] NK UNIVERSAL JUMP = renormalized stiffness (NOT a bare coupling)
K_EQ_UNCON = 2.112               # [IMPORTED] unconstrained CLR max at r* (paper part-i); overshoots BKT by 30%
K_BULK = 16.0 / (math.pi ** 2)   # [IMPORTED] 1.62114... bulk coupling
SURVIVE_THRESH = 0.10            # [IMPORTED] "surviving bonds K>0.1" (paper.tex:779 mean-over-surviving rule)

# --- the 3 arms + control: evaluation noise D_eval (L1_STIFFNESS_SCOPING §2.1: D=0/0.05/1.5) ---
ARM_D = {"CONSOLIDATE": 0.00, "ANNEAL": 0.05, "NOISE": 1.50}   # [DESIGN, = scoping A9' phases]
CONTROL_BETA = 2.0 / math.pi     # [DESIGN] arm C: frozen-J thermal lattice at BARE beta=2/pi, NO CLR
CONTROL_D = 1.0                  # arm C temperature (D=1 => K=beta=2/pi, matches v2 D_FIXED convention)

# --- vortex construction (frozen) ---
L_MAIN = 32                      # [DESIGN] verdict lattice (L1_STIFFNESS_SCOPING §4.4: "L=16-32")
L_FSS = [16, 24, 32]             # [DESIGN] G3 size-robustness (rho is size-robust; NOT a jump-location claim)
VAV_FRAC = 0.25                  # v-antivortex pair at (x=+/-VAV_FRAC*L about centre) — torus-legal net-0 winding,
                                 #   the + core "isolated" as far as a torus permits (separation = L/2).
CORE_RING = 2                    # bonds within CORE_RING of a core count as "core bonds" (reported separately)
N_KFP_ITERS = 60                 # per-bond CLR fixed-point iterations K <- (r/2)cos(Dtheta)R0(K)

# --- guard-2 helicity measurement (frozen): SHORT single relaxation, K FROZEN, from the FROZEN state ---
N_MEAS_BURN = 4_000              # [DESIGN] SHORT burn at D_eval from the frozen config (guard-2: a single
                                 #   short relaxation, NOT a re-anneal — a long burn would BE arm C).
N_MEAS_SAMPLES = 12_000          # fluctuation samples for the paramagnetic <Upsilon> moments (online); the
                                 #   sampling window IS the "single relaxation" of G2, gated by G5 drift.
MEAS_SAMPLE_EVERY = 5            # decorrelation stride between helicity samples
SEEDS = [201, 202, 203]          # [DESIGN] fresh seeds (NOT v2's {101,102,103}, NOT v1's {42,43,44})

# --- control arm (frozen-J thermal, imported v2 scalar path) — DELIBERATELY thermalizes (it IS arm C) ---
N_CTRL_ANNEAL = 25_000           # arm C thermalizes freely (the thing G2 forbids for the FROZEN arms)
N_CTRL_BURN = 25_000
N_CTRL_SAMPLES = 12_000

# --- FROZEN adjudication thresholds (the both-way falsifier; frozen BEFORE any run) ---
TOL_COLD = 0.02                  # cold pass band |rho-1| <= 0.02  (scoping arm A: rho in [0.98,1.02])
NOISE_BREAK_MAX = 0.85           # rho_NOISE <= 0.85 counts as "breaks hot O(1)" (x_sw~0.19 => rho~0.81)
NOISE_BANDSEL_MIN = 0.95         # rho_NOISE >= 0.95 => §2.3 band-selective (local bonds kept cold)
CONTROL_RENORM_MAX = 0.80        # rho_C <= 0.80 confirms the estimator DETECTS renormalization
STATION_DRIFT_MAX = 0.05         # G5: |diamag_2ndhalf - diamag_1sthalf| / diamag_full <= 0.05 (stationary)

PREREG = "docs/L1_DIRECT_CHECK_PREREG_2026-07-05.md"


# ============================================================================
# R0 — Bessel coherence ratio (the CLR fixed point core) [STANDARD]
# ============================================================================
def R0(K):
    """R0(K) = I1(K)/I0(K), the von-Mises resultant length.  Monotone increasing on [0,inf), R0(0)=0,
    R0->1.  scipy path exact; the fallback is the standard continued-fraction ratio (large-K stable)."""
    K = np.asarray(K, dtype=float)
    out = np.zeros_like(K)
    pos = K > 1e-12
    if _HAVE_SCIPY:
        out[pos] = _i1(K[pos]) / _i0(K[pos])
    else:  # continued-fraction I1/I0 (Gauss); accurate for K>0
        k = K[pos]
        # backward recurrence approximation to I_{n}/I_{n-1}; enough terms for K<=~30
        r = np.zeros_like(k)
        for n in range(60, 0, -1):
            r = 1.0 / (2.0 * n / k + r)
        out[pos] = r
    return out if out.ndim else float(out)


def clr_kstar_uniform(cos_bond, r=R_STAR, n_iter=N_KFP_ITERS):
    """Solve the per-bond CLR fixed point  K* = (r/2) cos(Dtheta) R0(K*)  by damped iteration.
    cos_bond may be an array (one per bond).  Bonds with cos<=0 => K*=0 (dead).  Returns K* field."""
    cb = np.asarray(cos_bond, dtype=float)
    K = np.where(cb > 0, 0.5 * r * cb * 0.5, 0.0)   # warm start ~ (r/2)cos * R0(~0.5-ish)
    for _ in range(n_iter):
        Knew = 0.5 * r * cb * R0(K)
        Knew = np.where(cb > 0, np.maximum(Knew, 0.0), 0.0)
        K = 0.5 * (K + Knew)                         # damped (contraction is safe; damping = extra margin)
    return K


# ============================================================================
# PER-BOND PHYSICS — the ONLY genuine addition (v2's grad_H_bonds is scalar-K).
# Verified to REDUCE to the v2 scalar estimator at uniform K in SMOKE 4.
# ============================================================================
def grad_H_perbond(theta, PI, PJ, N, Kbond):
    """grad of H = -sum_bonds K_ij cos(th_i-th_j) with a per-bond coupling FIELD Kbond.
    Structurally identical to v2.grad_H_bonds; the ONLY change is K scalar -> Kbond array."""
    s = Kbond * np.sin(theta[PI] - theta[PJ])
    g = np.zeros(N)
    np.add.at(g, PI, s)
    np.add.at(g, PJ, -s)
    return g


def winding_field(theta, L):
    """Signed winding (1/2pi * sum of wrapped bond diffs) around every unit plaquette; returns an
    (L,L) integer-ish field.  A unit vortex plaquette reads +1, an antivortex -1."""
    th = theta.reshape(L, L)
    def wrap(d):
        return (d + math.pi) % (2 * math.pi) - math.pi
    # plaquette (r,c): sites (r,c)->(r,c+1)->(r+1,c+1)->(r+1,c)->(r,c)
    d1 = wrap(np.roll(th, -1, axis=1) - th)                       # (r,c)->(r,c+1)
    d2 = wrap(np.roll(np.roll(th, -1, axis=0), -1, axis=1) - np.roll(th, -1, axis=1))  # (r,c+1)->(r+1,c+1)
    d3 = wrap(np.roll(th, -1, axis=0) - np.roll(np.roll(th, -1, axis=0), -1, axis=1))  # (r+1,c+1)->(r+1,c)
    d4 = wrap(th - np.roll(th, -1, axis=0))                       # (r+1,c)->(r,c)
    w = (d1 + d2 + d3 + d4) / (2 * math.pi)
    return w


def imprint_vortex_pair(L, seed=0):
    """Imprint a vortex(+1) / antivortex(-1) pair separated by L/2 on the torus (net winding 0, so
    torus-legal).  theta_i = atan2 about the + core minus atan2 about the - core (the harmonic
    continuum vortex profile — DIRECT, no image averaging: averaging over periodic images cancels the
    winding).  The + core is the 'isolated unit-charge vortex' of paper.tex:757 as far as a torus
    permits (partner L/2 away).  Core plaquettes are LOCATED post-hoc as the +1/-1 winding plaquettes
    (a continuous singularity at (cx,cy) lands in a definite plaquette; rounding the centre misses it)."""
    xs = (np.arange(L) + 0.5)
    X, Y = np.meshgrid(xs, xs, indexing="xy")
    cx_p, cy_p = (0.5 - VAV_FRAC) * L, 0.5 * L
    cx_m, cy_m = (0.5 + VAV_FRAC) * L, 0.5 * L
    theta = (np.arctan2(Y - cy_p, X - cx_p) - np.arctan2(Y - cy_m, X - cx_m)).reshape(-1)
    w = winding_field(theta, L)                 # exactly one +1 and one -1 plaquette
    core_p = np.unravel_index(int(np.argmax(w)), w.shape)   # the +1 vortex plaquette
    core_m = np.unravel_index(int(np.argmin(w)), w.shape)   # the -1 antivortex plaquette
    return theta, (int(core_p[0]), int(core_p[1])), (int(core_m[0]), int(core_m[1]))


def build_frozen_vortex(L, seed, r=R_STAR, verbose=False):
    """Construct a CLR-frozen single-vortex PLM (lem:plm-freezing, paper.tex:730):
      (1) imprint the harmonic v/av phase profile theta* (winding +/-1);
      (2) FREEZE phases at theta* (the frozen-PLM phase config: with frozen phase differences the CLR
          K-equation reduces to the per-bond ODE) and RELAX K to its per-bond CLR fixed point
          K_ij=(r/2)cos(Dtheta*_ij)R0(K_ij) (clr_kstar_uniform).  No theta dynamics: steepest descent
          at D=0 would let the L/2-separated v/av pair migrate together and ANNIHILATE the winding —
          the imprinted harmonic profile IS the continuum-stationary vortex phase config.
    Returns the frozen state + the three named objects [BARE-K field] / [EFF-K_eff] and the winding
    check (the located core plaquettes read +1/-1)."""
    PI, PJ, N = v2.lattice_neighbors(L)
    theta, core_p, core_m = imprint_vortex_pair(L, seed)

    w0 = winding_field(theta, L)
    wind_p0 = float(w0[core_p]); wind_m0 = float(w0[core_m])

    # (2) freeze phases at theta*; relax K to the per-bond CLR fixed point on cos(Dtheta*)
    dth = theta[PI] - theta[PJ]
    cos_b = np.cos(dth)
    Kbond = clr_kstar_uniform(cos_b, r=r)
    alive = Kbond > SURVIVE_THRESH
    if verbose:
        print(f"    frozen: mean_surv_K={float(np.mean(Kbond[alive])) if alive.any() else 0.0:.4f} "
              f"alive={alive.mean():.3f} cos_min={cos_b.min():.3f}")

    w1 = w0                                     # theta unchanged => winding identical (topological freeze)
    wind_p1 = float(w1[core_p]); wind_m1 = float(w1[core_m])

    # [EFF-K_eff]: mean surviving-bond K; also core-bond mean (bonds touching either core plaquette)
    eff_keff = float(np.mean(Kbond[alive])) if alive.any() else 0.0
    # core-bond mask: bonds whose either endpoint is within CORE_RING (Chebyshev) of a core site
    rc_p = np.array(core_p); rc_m = np.array(core_m)
    rows = np.arange(N) // L; cols = np.arange(N) % L
    def near_core(rc):
        dr = np.minimum((rows - rc[0]) % L, (rc[0] - rows) % L)
        dc = np.minimum((cols - rc[1]) % L, (rc[1] - cols) % L)
        return np.maximum(dr, dc) <= CORE_RING
    core_site = near_core(rc_p) | near_core(rc_m)
    core_bond = core_site[PI] | core_site[PJ]
    core_keff = float(np.mean(Kbond[alive & core_bond])) if (alive & core_bond).any() else 0.0

    return {
        "L": L, "N": N, "theta": theta, "Kbond": Kbond, "PI": PI, "PJ": PJ,
        "alive": alive, "core_bond": core_bond, "core_p": core_p, "core_m": core_m,
        # [BARE-K] field stats (never collapsed to a single number silently):
        "bareK_mean_all": float(np.mean(Kbond)), "bareK_std_all": float(np.std(Kbond)),
        "bareK_mean_surviving": eff_keff, "alive_frac": float(alive.mean()),
        # [EFF-K_eff]:
        "eff_keff": eff_keff, "core_keff": core_keff,
        # winding check (G-smoke: winding=1 preserved):
        "wind_p_before": wind_p0, "wind_m_before": wind_m0,
        "wind_p_after": wind_p1, "wind_m_after": wind_m1,
        "winding_ok": bool(round(wind_p1) == 1 and round(wind_m1) == -1),
    }


# ============================================================================
# [RENORM-Y] — the helicity modulus of the FROZEN state, guard-2 compliant.
# Dimensionless K_R (= Upsilon/D in the v2 D=1 convention).  Per-bond generalization of the
# imported v2 K-reduced estimator; reduces to it at uniform K (SMOKE 4).
# ============================================================================
def _x_bond_couplings(Kbond):
    """The x-direction bonds are the EVEN indices of the lattice_neighbors ordering (per site: right
    (x) then down (y)).  Returns Kbond restricted to x-bonds, aligned with x_bonds(L)."""
    return Kbond[0::2]


def measure_helicity_frozen(state, D_eval, seed, n_burn=N_MEAS_BURN, n_samples=N_MEAS_SAMPLES,
                            sample_every=MEAS_SAMPLE_EVERY, dt=DT):
    """G2: measure Upsilon on the FROZEN (theta*, K) with a SINGLE short relaxation at D_eval, K FROZEN.
    NOT a re-anneal from random.  Online moments (configs not stored), split-half for the G5
    stationarity gate, and G1 <(Dtheta)^2_nn> over surviving bonds.

    Dimensionless renormalized stiffness (per-bond generalization of v2's beta*Upsilon_tilde):
        K_R = (1/N) sum_x K_ij cos(Dtheta_ij)  -  (1/(N*D_eval)) Var( sum_x K_ij sin(Dtheta_ij) )
    At D_eval=0 the frozen state has NO dynamics (Var=0): K_R = diamagnetic term only (the exact
    T=0 helicity of the frozen config).  This is the division-safe form of K_R=Upsilon/D_eval:
    rho = K_R/[EFF-K_eff] = (Upsilon/D)/(K/D) = Upsilon/K, D cancels — so D=0 is well defined."""
    L = state["L"]; N = state["N"]; PI = state["PI"]; PJ = state["PJ"]
    Kbond = state["Kbond"].copy()                     # FROZEN — never mutated below
    Kx = _x_bond_couplings(Kbond)                     # x-bond couplings for the current
    theta = state["theta"].copy()
    alive = state["alive"]
    rng = np.random.default_rng(seed + 4200)

    # x-bond index pairs (aligned with Kx)
    PIx = PI[0::2]; PJx = PJ[0::2]

    def diamag_and_current(th):
        dx = th[PIx] - th[PJx]
        diam = float(np.sum(Kx * np.cos(dx)))         # sum_x K cos
        Ix = float(np.sum(Kx * np.sin(dx)))           # sum_x K sin  (x-current)
        return diam, Ix

    def theta_var_nn(th):
        d = th[PI[alive]] - th[PJ[alive]]
        d = (d + math.pi) % (2 * math.pi) - math.pi   # wrap
        return float(np.mean(d * d))                  # <(Dtheta)^2_nn> over surviving bonds (=2*x_sw)

    if D_eval <= 0.0:
        # CONSOLIDATE: static frozen state, no fluctuations. K_R = diamag/N only.
        diam0, _ = diamag_and_current(theta)
        K_R = diam0 / N
        w = winding_field(theta, L)
        return {
            "D_eval": 0.0, "K_R": float(K_R), "diamag_over_N": float(diam0 / N),
            "param_over_N": 0.0, "theta_var_nn": theta_var_nn(theta),
            "x_sw_measured": 0.5 * theta_var_nn(theta), "x_sw_predicted": 0.0,
            "n_samples": 0, "stationary": True, "station_drift": 0.0,
            "wind_p": float(w[state["core_p"]]), "wind_m": float(w[state["core_m"]]),
            "note": "D=0: diamagnetic-only (T=0 helicity); overestimates rho vs D->0+ by the "
                    "spin-wave zero-point term — ANNEAL(D=0.05) supplies the true-limit cold check",
        }

    noise = math.sqrt(2.0 * D_eval * dt)
    # SINGLE short relaxation (burn) at D_eval, K FROZEN
    for _ in range(n_burn):
        g = grad_H_perbond(theta, PI, PJ, N, Kbond)
        theta = theta - g * dt + noise * rng.standard_normal(N)

    # online moments, split into two halves for the G5 stationarity gate
    half = n_samples // 2
    acc = [{"s_cos": 0.0, "s_I": 0.0, "s_I2": 0.0, "s_tv": 0.0, "cnt": 0} for _ in range(2)]
    step = 0; taken = 0
    while taken < n_samples:
        g = grad_H_perbond(theta, PI, PJ, N, Kbond)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            diam, Ix = diamag_and_current(theta)
            h = 0 if taken < half else 1
            a = acc[h]
            a["s_cos"] += diam; a["s_I"] += Ix; a["s_I2"] += Ix * Ix
            a["s_tv"] += theta_var_nn(theta); a["cnt"] += 1
            taken += 1

    def reduce_acc(a):
        c = max(a["cnt"], 1)
        diam = (a["s_cos"] / c) / N
        meanI = a["s_I"] / c
        varI = a["s_I2"] / c - meanI * meanI
        param = (varI) / (N * D_eval)                 # (1/(N D)) Var(sum_x K sin)
        return diam, param, (a["s_tv"] / c)

    d1, p1, tv1 = reduce_acc(acc[0])
    d2, p2, tv2 = reduce_acc(acc[1])
    diam = 0.5 * (d1 + d2); param = 0.5 * (p1 + p2); tv = 0.5 * (tv1 + tv2)
    K_R = diam - param
    station_drift = abs(d2 - d1) / (abs(diam) + 1e-12)
    stationary = bool(station_drift <= STATION_DRIFT_MAX)
    w = winding_field(theta, L)

    # bulk mean coupling K for the x_sw = D/(4K) prediction
    K_for_pred = float(np.mean(Kbond[alive])) if alive.any() else 1.0
    return {
        "D_eval": float(D_eval), "K_R": float(K_R), "diamag_over_N": float(diam),
        "param_over_N": float(param), "theta_var_nn": float(tv), "x_sw_measured": float(0.5 * tv),
        "x_sw_predicted": float(D_eval / (4.0 * K_for_pred)),
        "n_samples": int(n_samples), "stationary": stationary, "station_drift": float(station_drift),
        "wind_p": float(w[state["core_p"]]), "wind_m": float(w[state["core_m"]]),
        "note": "single short relaxation at D_eval, K FROZEN (G2); split-half stationarity (G5)",
    }


# ============================================================================
# CONTROL ARM C — frozen-J thermal lattice at bare beta=2/pi, NO CLR (imported v2 scalar path).
# The estimator MUST detect the O(1) renormalization here (NEG-CONTROL).
# ============================================================================
def measure_control_thermal(L, seed, beta=CONTROL_BETA, D=CONTROL_D,
                            n_anneal=N_CTRL_ANNEAL, n_burn=N_CTRL_BURN, n_samples=N_CTRL_SAMPLES,
                            sample_every=MEAS_SAMPLE_EVERY, dt=DT):
    """Arm C: a UNIFORM-K thermal XY lattice at bare beta=2/pi, thermalized from random (this is the
    thing G2 FORBIDS for the frozen arms — here it is BY DESIGN, the negative control).  Uses v2's
    imported scalar grad_H_bonds + anneal.  [EFF-K_eff]=beta (uniform); rho_C = K_R/beta."""
    PI, PJ, N = v2.lattice_neighbors(L)
    PIx = PI[0::2]; PJx = PJ[0::2]
    K = beta                                          # D=1 => K=beta (v2 convention)
    rng = np.random.default_rng(seed + 8600)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    theta = v2.anneal_lattice(theta, PI, PJ, N, beta, n_anneal, rng, dt)   # IMPORTED anneal
    noise = math.sqrt(2.0 * D * dt)
    for _ in range(n_burn):
        g = v2.grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    s_cos = 0.0; s_I = 0.0; s_I2 = 0.0; s_r = 0.0; cnt = 0; step = 0
    while cnt < n_samples:
        g = v2.grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            dx = theta[PIx] - theta[PJx]
            s_cos += float(np.sum(K * np.cos(dx)))
            Ix = float(np.sum(K * np.sin(dx)))
            s_I += Ix; s_I2 += Ix * Ix
            s_r += abs(np.mean(np.exp(1j * theta)))
            cnt += 1
    diam = (s_cos / cnt) / N
    meanI = s_I / cnt
    varI = s_I2 / cnt - meanI * meanI
    K_R = diam - varI / (N * D)
    return {"L": L, "beta": beta, "D": D, "eff_keff": float(beta), "K_R": float(K_R),
            "rho": float(K_R / beta), "r_mean": float(s_r / cnt), "diamag_over_N": float(diam),
            "param_over_N": float(varI / (N * D))}


# ============================================================================
# ADJUDICATION — the frozen both-way tokens (frozen BEFORE any run)
# ============================================================================
def adjudicate(arms_agg, control_rho, station_flags):
    """arms_agg: {arm: rho_mean} for CONSOLIDATE/ANNEAL/NOISE.  Frozen 3-way primary token +
    the guard-1 NOISE_REGIME sub-result (§2.3 discrimination, recorded regardless)."""
    rc = arms_agg["CONSOLIDATE"]; ra = arms_agg["ANNEAL"]; rn = arms_agg["NOISE"]
    cold_intact = (abs(rc - 1.0) <= TOL_COLD) and (abs(ra - 1.0) <= TOL_COLD)
    hot_breaks = (rn <= NOISE_BREAK_MAX)
    ctrl_ok = (control_rho <= CONTROL_RENORM_MAX)

    if not cold_intact:
        token = "H-STIFF-VIOLATED"
        plain = ("rho departs from 1 in a COLD arm (CONSOLIDATE/ANNEAL): the frozen-PLM local coupling "
                 "K_eff is NOT the renormalized vortex stiffness even at the consolidate operating point. "
                 "The L1 bridge span FAILS; alpha's 2/pi read carries the burden.")
    elif cold_intact and hot_breaks and ctrl_ok:
        token = "H-STIFF-VERIFIED-COLD"
        plain = ("rho ~ 1 in BOTH cold arms AND departs O(1) under NOISE AND the control renormalizes: "
                 "the dressing physics is confirmed in both directions.  L1 holds at the cold/consolidate "
                 "operating point (~1%); the alpha part-(iii) evaluation is legitimate there.")
    else:
        token = "UNRESOLVED"
        plain = ("cold intact but the both-directions criterion is not met "
                 f"(hot_breaks={hot_breaks}, control_renormalizes={ctrl_ok}).  See NOISE_REGIME.")

    if rn <= NOISE_BREAK_MAX:
        noise_regime = "LOCAL-THERMALIZED (NOISE dresses the local bonds; naive prediction)"
    elif rn >= NOISE_BANDSEL_MIN:
        noise_regime = ("BAND-SELECTIVE-COLD (§2.3 escape: NOISE keeps local bonds cold => L1 holds "
                        "across the WHOLE A9' cycle, not only cold)")
    else:
        noise_regime = "INTERMEDIATE (neither clean local-thermalization nor clean band-selective)"

    return {
        "PRIMARY_TOKEN": token, "plain_language": plain, "NOISE_REGIME": noise_regime,
        "rho_consolidate": float(rc), "rho_anneal": float(ra), "rho_noise": float(rn),
        "rho_control": float(control_rho),
        "cold_intact": bool(cold_intact), "hot_breaks": bool(hot_breaks), "control_renormalizes": bool(ctrl_ok),
        "stationarity_flags": station_flags,
        "thresholds": {"TOL_COLD": TOL_COLD, "NOISE_BREAK_MAX": NOISE_BREAK_MAX,
                       "NOISE_BANDSEL_MIN": NOISE_BANDSEL_MIN, "CONTROL_RENORM_MAX": CONTROL_RENORM_MAX,
                       "STATION_DRIFT_MAX": STATION_DRIFT_MAX},
    }


# ============================================================================
# THE GIT GATE — copied verbatim from v2.prereg_committed (pointed at THIS prereg)
# ============================================================================
def prereg_committed():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
        # also gate on the RIG itself being committed clean (fresh-runs discipline, G4)
        rig = "experiments/ep_kuramoto/l1_direct_check.py"
        rig_dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", rig],
                                   cwd=root, capture_output=True, text=True)
        rig_tracked = subprocess.run(["git", "ls-files", "--error-unmatch", rig],
                                     cwd=root, capture_output=True, text=True)
        if rig_tracked.returncode != 0:
            return False, f"{rig} is not git-tracked (commit it BEFORE launch)"
        if rig_dirty.stdout.strip():
            return False, f"{rig} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based) — reported by the smoke
# ============================================================================
def project_runtime():
    PI, PJ, N = v2.lattice_neighbors(L_MAIN)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    Kbond = np.full(len(PI), 1.0)
    noise = math.sqrt(2.0 * 1.0 * DT)
    for _ in range(20):
        g = grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * DT + noise * rng.standard_normal(N)
    t0 = time.time()
    nb = 120
    for _ in range(nb):
        g = grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * DT + noise * rng.standard_normal(N)
    sec_per_step_Lmain = (time.time() - t0) / nb      # per full-lattice step at L_MAIN

    # frozen verdict step budget (build is now the CHEAP per-bond K fixed point, no theta dynamics):
    #  * frozen build per (L,seed): ~ N_KFP_ITERS bond-array ops (negligible next to the samplers)
    #  * ANNEAL + NOISE dynamic per (L,seed): (n_burn + n_samples*sample_every) each; CONSOLIDATE D=0 free
    #  * control per (L,seed): n_anneal + n_burn + n_samples*sample_every
    #  * G3 size-robustness (seed[0] only): build + ANNEAL dynamic at each L in L_FSS (CONSOLIDATE free)
    build = N_KFP_ITERS
    arm_dyn = N_MEAS_BURN + N_MEAS_SAMPLES * MEAS_SAMPLE_EVERY
    ctrl = N_CTRL_ANNEAL + N_CTRL_BURN + N_CTRL_SAMPLES * MEAS_SAMPLE_EVERY
    total_steps = float(len(SEEDS) * (build + 2 * arm_dyn + ctrl))   # (i) main verdict, all seeds
    for L in L_FSS:                                                  # (ii) G3 size-robustness, seed[0]
        scale = (L * L) / (L_MAIN * L_MAIN)                         # step cost ~ N; benchmark at L_MAIN
        total_steps += (build + arm_dyn) * scale
    total_sec = total_steps * sec_per_step_Lmain
    return {"sec_per_step_Lmain": sec_per_step_Lmain, "projected_total_sec": float(total_sec),
            "projected_total_min": float(total_sec / 60.0), "seeds": len(SEEDS), "L_grid": L_FSS}


# ============================================================================
# SMOKE — construction (winding=1) + estimator-equivalence + arms mechanically run
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 90)
    print("L1 DIRECT CHECK [SMOKE] — construction + estimator-equivalence + arms (NOT the verdict)")
    print("=" * 90)

    # --- SMOKE 1: R0 sanity ---
    r0_bkt = float(R0(np.array([K_BKT]))[0]) if np.ndim(R0(np.array([K_BKT]))) else float(R0(K_BKT))
    r0_vals = R0(np.array([0.2, 0.6366, 1.0, 2.0, 3.0]))
    r0_mono = bool(np.all(np.diff(r0_vals) > 0)) and bool(np.all(r0_vals < 1.0))
    r0_ok = abs(r0_bkt - 0.303202) < 1e-4 and r0_mono
    print(f"\n[1] R0 sanity: R0(2/pi)={r0_bkt:.6f} (expect 0.303202) monotone<1={r0_mono}  "
          f"{'PASS' if r0_ok else 'FAIL'}")
    out["smoke1_R0"] = {"R0_2overpi": r0_bkt, "monotone_lt1": r0_mono, "pass": r0_ok}

    # --- SMOKE 2: CLR fixed point recovers the unconstrained K_eq=2.112 at cos=1 (paper part-i) ---
    keq = float(clr_kstar_uniform(np.array([1.0]), r=R_STAR)[0])
    keq_ok = abs(keq - K_EQ_UNCON) < 0.02
    print(f"[2] CLR fixed point at cos=1, r*={R_STAR}: K*={keq:.4f} (expect K_eq={K_EQ_UNCON})  "
          f"{'PASS' if keq_ok else 'FAIL'}")
    out["smoke2_clr_fp"] = {"K_star_cos1": keq, "expect": K_EQ_UNCON, "pass": keq_ok}

    # --- SMOKE 3: vortex construction — winding=+/-1 preserved before AND after freeze ---
    print("\n[3] FROZEN-VORTEX CONSTRUCTION (L=16): winding preserved + alive bonds:")
    st = build_frozen_vortex(16, seed=201, verbose=True)
    print(f"    winding + core: before={st['wind_p_before']:+.3f} after={st['wind_p_after']:+.3f}  "
          f"- core: before={st['wind_m_before']:+.3f} after={st['wind_m_after']:+.3f}")
    print(f"    [BARE-K] mean_all={st['bareK_mean_all']:.4f} std={st['bareK_std_all']:.4f} "
          f"alive={st['alive_frac']:.3f}  [EFF-K_eff] surviving={st['eff_keff']:.4f} core={st['core_keff']:.4f}")
    build_ok = st["winding_ok"] and st["alive_frac"] > 0.2 and st["eff_keff"] > SURVIVE_THRESH
    print(f"    -> winding=+1/-1 preserved AND alive>0.2 AND eff_keff>{SURVIVE_THRESH}: "
          f"{'PASS' if build_ok else 'FAIL'}")
    out["smoke3_construction"] = {k: st[k] for k in
        ("winding_ok", "wind_p_after", "wind_m_after", "bareK_mean_all", "bareK_std_all",
         "alive_frac", "eff_keff", "core_keff")}
    out["smoke3_construction"]["pass"] = bool(build_ok)

    # --- SMOKE 4: estimator EQUIVALENCE — per-bond estimator reduces to v2's scalar estimator ---
    #     Both estimators accumulated on the SAME trajectory / SAME sampled configs, so at uniform
    #     Kbond=beta, D=1 they agree to MACHINE PRECISION (the per-bond form IS the scalar form with
    #     K factored out): diam = (1/N)sum K cos = beta*e1 ; varIb = Var(sum K sin) = beta^2*varI.
    print("\n[4] ESTIMATOR EQUIVALENCE (import-not-fork proof): per-bond K_R == v2 scalar beta*Upsilon_tilde"
          " at UNIFORM K, SAME trajectory:")
    L = 24; beta = 1.30; D = 1.0
    PI, PJ, N = v2.lattice_neighbors(L)
    PIx = PI[0::2]; PJx = PJ[0::2]
    Kbond = np.full(len(PI), beta); Kx = _x_bond_couplings(Kbond)
    rng = np.random.default_rng(7)
    theta = rng.uniform(-math.pi, math.pi, N)
    theta = v2.anneal_lattice(theta, PI, PJ, N, beta, 4000, rng, DT)
    noise = math.sqrt(2.0 * D * DT)
    for _ in range(4000):
        g = v2.grad_H_bonds(theta, PI, PJ, N, beta); theta = theta - g * DT + noise * rng.standard_normal(N)
    # accumulate BOTH estimators on the SAME sampled configs
    s_cos = s_I = s_I2 = 0.0          # v2 scalar (cos-only; K factored out analytically)
    s_dm = s_Jb = s_J2 = 0.0          # per-bond (K-weighted)
    cnt = 0; step = 0
    while cnt < 2000:
        g = grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * DT + noise * rng.standard_normal(N)
        step += 1
        if step % 5 == 0:
            dx = theta[PIx] - theta[PJx]
            c = np.cos(dx); s = np.sin(dx)
            s_cos += float(np.sum(c)); Ix = float(np.sum(s)); s_I += Ix; s_I2 += Ix * Ix
            dm = float(np.sum(Kx * c)); Jx = float(np.sum(Kx * s))
            s_dm += dm; s_Jb += Jx; s_J2 += Jx * Jx
            cnt += 1
    e1 = (s_cos / cnt) / N; meanI = s_I / cnt; varI = s_I2 / cnt - meanI * meanI
    v2_scalar_KR = beta * e1 - beta * beta * varI / N                    # beta*Upsilon_tilde (v2 formula)
    diam = (s_dm / cnt) / N; meanJ = s_Jb / cnt; varJ = s_J2 / cnt - meanJ * meanJ
    perbond_KR = diam - varJ / (N * D)                                   # per-bond K_R
    algebra_ok = abs(perbond_KR - v2_scalar_KR) < 1e-9                   # EXACT (same configs, K factored)
    print(f"    v2 scalar beta*Upsilon_tilde={v2_scalar_KR:+.6f}  per-bond K_R={perbond_KR:+.6f}  "
          f"|diff|={abs(perbond_KR - v2_scalar_KR):.2e}")
    equiv_ok = algebra_ok
    print(f"    -> per-bond estimator reduces to the imported v2 scalar estimator (machine precision): "
          f"{'PASS' if equiv_ok else 'FAIL'}")
    out["smoke4_equivalence"] = {"v2_scalar_KR": v2_scalar_KR, "perbond_KR": perbond_KR,
                                 "abs_diff": abs(perbond_KR - v2_scalar_KR), "pass": bool(equiv_ok)}

    # --- SMOKE 5: all arms + control mechanically run on a tiny L (finiteness + machinery only) ---
    print("\n[5] ARMS MECHANICALLY RUN (L=16, short budgets — machinery only, NOT physics):")
    st16 = build_frozen_vortex(16, seed=201)
    arm_rhos = {}
    for arm, D_eval in ARM_D.items():
        h = measure_helicity_frozen(st16, D_eval, seed=201,
                                    n_burn=800, n_samples=1200, sample_every=5)
        rho = h["K_R"] / st16["eff_keff"]
        arm_rhos[arm] = rho
        print(f"    {arm:12s} D={D_eval:.2f}: K_R={h['K_R']:+.4f} rho={rho:+.4f} "
              f"x_sw(meas)={h['x_sw_measured']:.4f} x_sw(pred)={h['x_sw_predicted']:.4f} "
              f"station={h['stationary']} wind+={h['wind_p']:+.2f}")
    ctrl = measure_control_thermal(16, seed=201, n_anneal=3000, n_burn=3000, n_samples=1200)
    print(f"    CONTROL(beta=2/pi thermal) rho={ctrl['rho']:+.4f} r_mean={ctrl['r_mean']:.3f} "
          f"(NEG-CONTROL: estimator should read renormalization)")
    arms_finite = all(math.isfinite(r) for r in arm_rhos.values()) and math.isfinite(ctrl["rho"])
    print(f"    -> all arms + control produced finite rho: {'PASS' if arms_finite else 'FAIL'}")
    out["smoke5_arms"] = {"arm_rhos": arm_rhos, "control_rho": ctrl["rho"], "pass": bool(arms_finite)}

    # --- SMOKE 6: adjudicator + stationarity gate return a token on the smoke numbers ---
    adj = adjudicate(arm_rhos, ctrl["rho"], station_flags={"smoke": "not-a-verdict"})
    print(f"\n[6] ADJUDICATOR (on SMOKE numbers — NOT a verdict): token={adj['PRIMARY_TOKEN']} "
          f"NOISE_REGIME={adj['NOISE_REGIME'].split('(')[0].strip()}")
    out["smoke6_adjudicator"] = {"token": adj["PRIMARY_TOKEN"], "noise_regime": adj["NOISE_REGIME"],
                                 "pass": True}

    # --- SMOKE 7: the git gate ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[7] GATE: prereg '{PREREG}' committed-clean = {ok} ({why})")

    # --- SMOKE 8: honest runtime projection ---
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"\n[8] RUNTIME PROJECTION (micro-benchmark x frozen verdict budget): "
          f"~{proj['projected_total_min']:.1f} min  (target <45 min; {proj['seeds']} seeds, L={proj['L_grid']})")

    out["smoke_pass"] = bool(r0_ok and keq_ok and build_ok and equiv_ok and arms_finite)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print(f"SMOKE SUMMARY: R0={r0_ok} clr_fp={keq_ok} construction={build_ok} estimator_equiv={equiv_ok} "
          f"arms_run={arms_finite}  =>  {'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} + the rig being git-committed BEFORE launch.")
    print("=" * 90)
    print("\nLAUNCH COMMAND (after git-committing the prereg + this rig):")
    print("    python3 l1_direct_check.py --run --confirm-verdict")
    with open(os.path.join(here, "l1_direct_check_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def frozen_constants():
    return {"DT": DT, "r_star_IMPORTED": R_STAR, "K_BKT_ROLE": "NK universal jump (renormalized, NOT bare)",
            "K_BKT": K_BKT, "K_eq_uncon_IMPORTED": K_EQ_UNCON, "K_bulk_IMPORTED": K_BULK,
            "survive_thresh": SURVIVE_THRESH, "arm_D": ARM_D, "control_beta": CONTROL_BETA,
            "control_D": CONTROL_D, "L_main": L_MAIN, "L_fss": L_FSS, "vav_frac": VAV_FRAC,
            "core_ring": CORE_RING, "n_kfp_iters": N_KFP_ITERS,
            "n_meas_burn": N_MEAS_BURN, "n_meas_samples": N_MEAS_SAMPLES,
            "meas_sample_every": MEAS_SAMPLE_EVERY, "seeds": SEEDS,
            "n_ctrl_anneal": N_CTRL_ANNEAL, "n_ctrl_burn": N_CTRL_BURN, "n_ctrl_samples": N_CTRL_SAMPLES,
            "TOL_COLD": TOL_COLD, "NOISE_BREAK_MAX": NOISE_BREAK_MAX, "NOISE_BANDSEL_MIN": NOISE_BANDSEL_MIN,
            "CONTROL_RENORM_MAX": CONTROL_RENORM_MAX, "STATION_DRIFT_MAX": STATION_DRIFT_MAX,
            "three_objects": "[BARE-K] frozen field | [EFF-K_eff] mean surviving | [RENORM-Y] measured Upsilon/D",
            "tokens": "H-STIFF-VERIFIED-COLD | H-STIFF-VIOLATED | UNRESOLVED"}


# ============================================================================
# VERDICT RUN (GATED — prereg + rig committed BEFORE launch)
# ============================================================================
def run_verdict():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 90)
    print("L1 DIRECT CHECK [VERDICT] — the frozen [H-STIFF] measurement (this IS the pre-registered run)")
    print("=" * 90)
    results = {"mode": "verdict", "frozen_constants": frozen_constants(),
               "states": [], "arms": [], "control": [], "size_robustness": []}

    # --- (i) main verdict at L_MAIN, all seeds: build frozen vortex, run 3 arms, control ---
    per_seed = {arm: [] for arm in ARM_D}
    ctrl_rhos = []
    station_flags = {}
    for seed in SEEDS:
        st = build_frozen_vortex(L_MAIN, seed)
        results["states"].append({"seed": seed, "L": L_MAIN, "winding_ok": st["winding_ok"],
                                  "eff_keff": st["eff_keff"], "core_keff": st["core_keff"],
                                  "bareK_mean_all": st["bareK_mean_all"], "alive_frac": st["alive_frac"]})
        print(f"\n[state seed{seed}] winding_ok={st['winding_ok']} [EFF-K_eff]={st['eff_keff']:.4f} "
              f"core={st['core_keff']:.4f} [BARE-K] mean={st['bareK_mean_all']:.4f} alive={st['alive_frac']:.3f}")
        for arm, D_eval in ARM_D.items():
            h = measure_helicity_frozen(st, D_eval, seed)
            rho = h["K_R"] / st["eff_keff"]
            per_seed[arm].append(rho)
            station_flags.setdefault(arm, []).append(bool(h["stationary"]))
            results["arms"].append({"seed": seed, "arm": arm, "D_eval": D_eval, "rho": float(rho),
                                    "K_R": h["K_R"], "eff_keff": st["eff_keff"],
                                    "x_sw_measured": h["x_sw_measured"], "x_sw_predicted": h["x_sw_predicted"],
                                    "stationary": h["stationary"], "station_drift": h["station_drift"],
                                    "wind_p": h["wind_p"]})
            print(f"    {arm:12s} D={D_eval:.2f}: rho={rho:+.4f} K_R={h['K_R']:+.4f} "
                  f"x_sw meas={h['x_sw_measured']:.4f}/pred={h['x_sw_predicted']:.4f} "
                  f"station={h['stationary']}(drift {h['station_drift']:.3f})")
        c = measure_control_thermal(L_MAIN, seed)
        ctrl_rhos.append(c["rho"])
        results["control"].append({"seed": seed, **c})
        print(f"    CONTROL(beta=2/pi thermal) rho={c['rho']:+.4f} r_mean={c['r_mean']:.3f}")

    arms_agg = {arm: float(np.mean(per_seed[arm])) for arm in ARM_D}
    control_rho = float(np.mean(ctrl_rhos))

    # --- (ii) G3 size-robustness: cold arms (CONSOLIDATE + ANNEAL) at each L in L_FSS, seed[0] ---
    for L in L_FSS:
        st = build_frozen_vortex(L, SEEDS[0])
        row = {"L": L, "eff_keff": st["eff_keff"]}
        for arm in ("CONSOLIDATE", "ANNEAL"):
            h = measure_helicity_frozen(st, ARM_D[arm], SEEDS[0])
            row[f"rho_{arm}"] = float(h["K_R"] / st["eff_keff"])
        results["size_robustness"].append(row)
        print(f"  [G3 size L={L}] rho_CONSOLIDATE={row['rho_CONSOLIDATE']:+.4f} "
              f"rho_ANNEAL={row['rho_ANNEAL']:+.4f}")

    adj = adjudicate(arms_agg, control_rho, station_flags)
    results["arms_aggregate"] = arms_agg
    results["control_rho_aggregate"] = control_rho
    results["VERDICT"] = adj
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print(f"FROZEN VERDICT — PRIMARY TOKEN: {adj['PRIMARY_TOKEN']}")
    print(f"  rho: CONSOLIDATE={arms_agg['CONSOLIDATE']:.4f} ANNEAL={arms_agg['ANNEAL']:.4f} "
          f"NOISE={arms_agg['NOISE']:.4f} | CONTROL={control_rho:.4f}")
    print(f"  NOISE_REGIME: {adj['NOISE_REGIME']}")
    print(f"  {adj['plain_language']}")
    print("=" * 90)
    with open(os.path.join(here, "l1_direct_check_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="construction + estimator-equiv + arms (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen [H-STIFF] verdict (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) + this rig git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
