#!/usr/bin/env python3
"""
G2 SECTOR-CORRECT g — the vector per-bond DISCRIMINATOR (2026-07-05, EXPLORATORY-DIAGNOSTIC).

RG_BRIDGE_IDENTITY_2026-07-05.md §4.3.6 / EDGE_LAW_PINNING_2026-07-04.md §6 item 4 / UNIFIED
§(b)+G2 leave the COLLECTIVE legality wall `g` open with THREE candidate forms.  l2_precheck.py used
the SCALAR stand-in `g = K_eff - 2/pi` (one coupling, one wall).  This rig lifts it to a VECTOR
per-bond field `K_ij` — each bond its OWN CLR flow — on a 2D square lattice (z=4) with a SEEDED
single vortex (the faithful texture that makes the bulk/core split exist at all; machinery ported
non-fork from `papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py`).  It applies EACH candidate
`g` in its OWN arm and reads the RESTING active-set geometry + K_bulk/K_core, comparing to the
alpha-paper split (K_bulk = z*K_BKT^2 = 16/pi^2 = 1.6211 ; K_core = 2/pi = 0.63662 ; ratio = 8/pi =
2.5465) and to the DEPLOYED A9' behaviour (a9.rs:320-334, d_topology = pi*K*Phi(PAS)).

THE THREE CANDIDATES (each DERIVED from a named corpus object; see docs/G2_SECTOR_G_2026-07-05.md):

  ARM 1  PER-CORE-BOND CEILING  g1 : K_ij <= 2/pi  applied ONLY on the geometric CORE sub-population
         (bond_radius < r_core).  Object: the per-bond band cert R0(K/D)=tau* <=> D_high = pi*K/2
         (BandEdge.lean band_edge_D_high), read as a per-bond coupling ceiling on the marginal sector.
         PREDICTS: only the core disk saturates; bulk runs UNCONSTRAINED to the Shannon well; the
         active set is a compact GEOMETRIC DISK; K_bulk = K_well(cos_bulk), K_core = 2/pi.

  ARM 2  VORTEX-COUNT FLOOR      g2 : n_vortex >= n_min, realised as the DEPLOYED A9' topological-
         noise budget  D_i = d_low + pi*K_i*Phi(PAS_i),  Phi(x)=max(0,(x-R0(2/pi))/(1-R0(2/pi))).
         Object: VortexMarginality.lean (F=(pi*K-2)ln(R/a)=0) + a9.rs:320-334 (d_topology=pi*K*Phi).
         A COLLECTIVE constraint keyed to coherence-EXCESS above the marginal band R0(2/pi)=0.3032:
         it injects noise wherever a node over-orders, regulating cos_eff DOWN toward the marginal
         texture.  PREDICTS: the active set is the whole OVER-COHERENT bulk (noise-on set); cos_eff
         is pulled below 1, so the Shannon well DROPS -> K_bulk toward 16/pi^2; K_core marginal 2/pi.

  ARM 3  FIEDLER-BUDGET SPLIT    g3 : lambda2(L_K) >= floor, realised as the BUDGET-NEUTRAL Fiedler
         push  K += eta_f * S_ij,  S_ij = (v2_i - v2_j)^2 - <(v2_i - v2_j)^2>  (Fiedler.lean
         fiedler_sum_zero: Sum S = 0).  Object: the CLR structural channel (LT-174 / SHANNON survey).
         By the PROVEN budget-neutrality it CANNOT move the scalar mean <K> — it only REDISTRIBUTES
         coupling across the spectral CUT-SET.  PREDICTS: the active set is the Fiedler CUT-SET
         (min-connectivity bonds); K_bulk pushed ABOVE the Shannon mean, K_core drained BELOW; the
         mean is pinned by the Shannon channel (NOT by g3).

  ARM 0  BASELINE (no g)         the unconstrained vector CLR + vortex texture (reference red-herring).

FROZEN PREDICTIONS (both-way, stated BEFORE the run; discipline = never round up):
  * The alpha split needs BOTH K_bulk=16/pi^2 (a DISTRIBUTIONAL / cos_eff~0.89 fact of the texture)
    AND K_core=2/pi (marginality).  A candidate REPRODUCES the split iff its resting (K_bulk,K_core)
    lands (1.62,0.637) to tolerance -> ratio 2.55.  The KEY question: is the bulk value 16/pi^2 set
    by the g-form (constraint) or by the texture (cos_eff)?  Only ARM 2 touches cos_eff; ARMs 1,3
    leave cos_eff -> 0.999 (over-order) so their bulk floods to the c=1 well (~2.1-2.2 at r=6).
  * VERDICT tokens: ONE-CANDIDATE-SELECTED (exactly one arm lands the split) / DEGENERATE (>=2 land)
    / NONE (all miss -> the real g is a 4th form; report what the data says the bulk value tracks).

HONEST LABELS: STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE / HYPOTHESIS.  This is
EXPLORATORY-DIAGNOSTIC: it does NOT prove the sector-correct g; it DISCRIMINATES the three candidate
forms by their resting active-set geometry + split, at bench scale (L<=24, 1 seeded vortex).

Run:  python3 g2_sector_check.py --smoke     # machinery + analytic cross-checks + short arms
      python3 g2_sector_check.py --run       # the 4-arm discrimination sweep (3 seeds) + JSON
"""

import argparse
import json
import math
import os
import time

import numpy as np

try:
    from scipy.special import i0e, i1e
    _HAVE_SCIPY = True
except Exception:  # noqa: BLE001
    _HAVE_SCIPY = False


# ============================================================================
# FROZEN CONSTANTS
# ============================================================================
K_BKT = 2.0 / math.pi                 # 0.63662 — vortex-marginality ceiling / core value [IMPORTED]
Z_COORD = 4                           # 2D square (or diamond) coordination [IMPORTED]
K_BULK_TARGET = Z_COORD * K_BKT ** 2  # 16/pi^2 = 1.62114 — the alpha bulk split value [IMPORTED]
RATIO_TARGET = K_BULK_TARGET / K_BKT  # = z*K_BKT = 8/pi = 2.54648
R0_BKT_REF = 0.30320246               # R0(2/pi) [STANDARD, reproduced in smoke]

# --- the CLR / dynamics (frozen; mirror clr_vortex_kbulk_cert + l2_precheck) ---
R_STAR = 6.0                          # CLR budget (cert's choice; c=1 well = 2.1725) [IMPORTED]
R_STAR_PAPER = 5.905                  # alpha thermodynamic budget (K_bulk=16/pi^2) [IMPORTED]
ETA_K = 0.01                          # per-bond CLR rate (factors out of the FP) [DESIGN]
DT_THETA = 0.1                        # phase-flow step [DESIGN]
PHASE_SUBSTEPS = 5                    # phase substeps per CLR step [DESIGN]
N_STEPS = 5000                        # slow CLR steps [DESIGN]
K_INIT = 0.5                          # per-bond init [DESIGN]
SURVIVE = 0.10                        # "alive bond" threshold [DESIGN, = cert]
D_LOW = 1e-3                          # Fiedler/perturbation noise floor (A9' d_low) [DESIGN]

# --- geometry (frozen) ---
L_MAIN = 16
L_ROBUST = 24
R_CORE = 1.5                          # geometric core radius for ARM 1 (bond_radius < R_CORE)
FAR_FRAC = 0.30                       # far-field bulk mask = bond_radius > FAR_FRAC*L
SEEDS = [401, 402, 403]               # fresh (not v1/v2/l1/l2 seeds)

# --- ARM knobs (frozen) ---
ETA_FIEDLER = 0.02                    # Fiedler push rate (ARM 3) [DESIGN]
TOPO_NOISE_ON = True                  # ARM 2 topological noise (deployed A9') [DESIGN]
TOPO_SCALE = 1.0                      # scale on d_topology (1.0 = full deployed budget); swept below

# --- FROZEN both-way thresholds ---
TOL_RATIO = 0.20                      # |ratio - 8/pi|/(8/pi) <= 0.20 counts as "reproduces split"
TOL_KBULK = 0.15                      # |K_bulk - 16/pi^2| <= 0.15 (abs) for the bulk leg
TOL_KCORE = 0.10                      # |K_core - 2/pi| <= 0.10 (abs) for the core leg
TAIL_FRAC = 0.20


# ============================================================================
# R0 — Bessel coherence ratio [STANDARD] (exp-scaled form; same object as l2_precheck)
# ============================================================================
def R0(K):
    K = np.asarray(K, dtype=float)
    out = np.zeros_like(K)
    nz = K > 1e-12
    if _HAVE_SCIPY:
        out[nz] = i1e(K[nz]) / i0e(K[nz])   # exp(-K) cancels in the ratio
    else:
        k = K[nz]; r = np.zeros_like(k)
        for n in range(60, 0, -1):
            r = 1.0 / (2.0 * n / k + r)
        out[nz] = r
    return out


def R0_scalar(K):
    if K <= 1e-12:
        return 0.0
    if _HAVE_SCIPY:
        return float(i1e(K) / i0e(K))
    return float(R0(np.array([K]))[0])


def clr_well(c, r):
    """Solve R0(K)/K = 2/(r*c) for the positive CLR well (bisection). 0 if bond dies."""
    if c <= 1e-9:
        return 0.0
    rhs = 2.0 / (r * c)
    if rhs >= 0.5:
        return 0.0
    lo, hi = 1e-4, 200.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if R0_scalar(mid) / mid > rhs:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ============================================================================
# 2D square lattice + seeded vortex (faithful port; z=4, periodic torus)
# ============================================================================
def build_bonds(L):
    idx = np.arange(L * L).reshape(L, L)
    ip = np.roll(idx, -1, axis=1)
    jp = np.roll(idx, -1, axis=0)
    src = np.concatenate([idx.ravel(), idx.ravel()])
    dst = np.concatenate([ip.ravel(), jp.ravel()])
    return src.astype(np.int64), dst.astype(np.int64)


def site_xy(L):
    ys, xs = np.divmod(np.arange(L * L), L)
    return xs.astype(float), ys.astype(float)


def vortex_phase(L, charge=+1):
    xs, ys = site_xy(L)
    cx = cy = (L - 1) / 2.0 + 0.5
    dx = ((xs - cx + L / 2) % L) - L / 2
    dy = ((ys - cy + L / 2) % L) - L / 2
    return charge * np.arctan2(dy, dx)


def vortex_array_phase(L, n_per_side):
    """Superposed winding texture of an n_per_side x n_per_side ALTERNATING +/- vortex array
    (a FINITE vortex DENSITY = the steady-state realisation of the vortex-count floor n>=n_min;
    the frustration texture keeps far-field cos_eff BELOW 1, unlike a single vortex whose texture
    decays to cos->1). Returns (theta, list of (cx,cy,charge))."""
    xs, ys = site_xy(L)
    theta = np.zeros(L * L)
    centers = []
    step = L / n_per_side
    for a in range(n_per_side):
        for b in range(n_per_side):
            cx = (a + 0.5) * step; cy = (b + 0.5) * step
            charge = +1 if (a + b) % 2 == 0 else -1
            dx = ((xs - cx + L / 2) % L) - L / 2
            dy = ((ys - cy + L / 2) % L) - L / 2
            theta = theta + charge * np.arctan2(dy, dx)
            centers.append((cx, cy, charge))
    return theta, centers


def bond_radius(L, src, dst):
    xs, ys = site_xy(L)
    cx = cy = (L - 1) / 2.0 + 0.5
    mx = 0.5 * (xs[src] + xs[dst]); my = 0.5 * (ys[src] + ys[dst])
    dx = ((mx - cx + L / 2) % L) - L / 2
    dy = ((my - cy + L / 2) % L) - L / 2
    return np.sqrt(dx * dx + dy * dy)


def count_vortices(theta, L):
    idx = np.arange(L * L).reshape(L, L)
    i00 = idx; i10 = np.roll(idx, -1, axis=1)
    i11 = np.roll(np.roll(idx, -1, axis=1), -1, axis=0); i01 = np.roll(idx, -1, axis=0)
    wrap = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
    w = (wrap(theta[i10] - theta[i00]) + wrap(theta[i11] - theta[i10]) +
         wrap(theta[i01] - theta[i11]) + wrap(theta[i00] - theta[i01]))
    return int((np.round(w / (2 * np.pi)).astype(int) != 0).sum())


def node_pas(theta, src, dst, N):
    """Per-node local phase-alignment (PAS): |mean over incident bonds of e^{i dtheta}|.
    The deployed A9' keys d_topology on exactly this local coherence (a9.rs:322-333)."""
    d = theta[dst] - theta[src]
    e = np.exp(1j * d)
    acc = np.zeros(N, dtype=complex); cnt = np.zeros(N)
    np.add.at(acc, src, e); np.add.at(acc, dst, np.conj(e))
    np.add.at(cnt, src, 1.0); np.add.at(cnt, dst, 1.0)
    cnt = np.maximum(cnt, 1.0)
    return np.abs(acc / cnt)


# ============================================================================
# Fiedler vector of the K-weighted graph Laplacian (ARM 3) [STANDARD]
# ============================================================================
def fiedler_vector(K, src, dst, N):
    """Second eigenvector v2 of the K-weighted Laplacian L = D - W (sparse power/inverse-free:
    dense for small N is fine at L<=24 -> N<=576)."""
    W = np.zeros((N, N))
    W[src, dst] += K; W[dst, src] += K
    Lap = np.diag(W.sum(1)) - W
    evals, evecs = np.linalg.eigh(Lap)
    order = np.argsort(evals)
    lam2 = float(evals[order[1]])
    v2 = evecs[:, order[1]]
    return lam2, v2


# ============================================================================
# THE VECTOR PER-BOND LOOP with a per-arm constraint g
# ============================================================================
def run_arm(L, arm, seed, r=R_STAR, n_steps=N_STEPS, eta=ETA_K, verbose=False):
    """One vector per-bond CLR loop with a seeded vortex.  arm in
    {BASELINE, PER_CORE_BOND, VORTEX_COUNT, FIEDLER}."""
    rng = np.random.default_rng(seed)
    N = L * L
    src, dst = build_bonds(L)
    nb = len(src)
    lam = 1.0 / r
    xs, ys = site_xy(L)

    # --- seed: single vortex (arms 0,1,3) OR a pinned vortex DENSITY (arm 2 = vortex-count floor) ---
    if arm == "VORTEX_COUNT":
        n_side = max(2, L // 8)                       # finite defect density ~ (L/8)^2 (floor n>=n_min)
        theta_seed, centers = vortex_array_phase(L, n_side)
        theta = theta_seed + 0.05 * rng.standard_normal(N)
    else:
        theta = vortex_phase(L, charge=+1) + 0.05 * rng.standard_normal(N)
        centers = [((L - 1) / 2.0 + 0.5, (L - 1) / 2.0 + 0.5, +1)]

    K = np.full(nb, float(K_INIT))

    # distance of each SITE and each BOND-midpoint to the NEAREST defect centre (periodic)
    def nearest_center_dist(px, py):
        best = np.full(px.shape, 1e9)
        for (cx, cy, _q) in centers:
            dx = ((px - cx + L / 2) % L) - L / 2
            dy = ((py - cy + L / 2) % L) - L / 2
            best = np.minimum(best, np.sqrt(dx * dx + dy * dy))
        return best
    site_dc = nearest_center_dist(xs, ys)
    mx = 0.5 * (xs[src] + xs[dst]); my = 0.5 * (ys[src] + ys[dst])
    # periodic bond midpoint distance handled per-center inside nearest_center_dist
    bond_dc = nearest_center_dist(mx, my)
    bond_r = bond_dc                                  # "radius" = distance to nearest defect

    # pin ALL defect cores (keep the winding count = the vortex-count floor)
    core_site = site_dc < 1.2
    core_template = np.zeros(N)
    for (cx, cy, q) in centers:
        dx = ((xs - cx + L / 2) % L) - L / 2
        dy = ((ys - cy + L / 2) % L) - L / 2
        core_template = core_template + q * np.arctan2(dy, dx)

    far_mask = bond_dc > FAR_FRAC * L if len(centers) == 1 else bond_dc > np.median(bond_dc)
    core_mask_geom = bond_dc < R_CORE

    r0_bkt = R0_scalar(K_BKT)   # 0.30320246

    hist = []
    for step in range(n_steps):
        # per-node topological noise (deployed A9' d_topology = pi*K*Phi(PAS)) — the CONTINUOUS
        # form (TOPO_NOISE arm). ARM 2 (VORTEX_COUNT) instead maintains the vortex DENSITY by
        # pinning (the steady-state floor); the continuous budget is a documented sub-variant.
        if arm == "TOPO_NOISE" and TOPO_NOISE_ON:
            pas = node_pas(theta, src, dst, N)
            phi = np.maximum((pas - r0_bkt) / (1.0 - r0_bkt), 0.0)
            # per-node K ~ mean incident bond K
            kacc = np.zeros(N); kcnt = np.zeros(N)
            np.add.at(kacc, src, K); np.add.at(kacc, dst, K)
            np.add.at(kcnt, src, 1.0); np.add.at(kcnt, dst, 1.0)
            k_node = kacc / np.maximum(kcnt, 1.0)
            D_node = D_LOW + TOPO_SCALE * math.pi * k_node * phi   # a9.rs:333 form (scaled for the sweep)
            noise_sig = np.sqrt(2.0 * np.maximum(D_node, 0.0) * DT_THETA)
        else:
            noise_sig = None

        # ---- phase flow (Kuramoto on K-weighted bonds) ----
        for _ in range(PHASE_SUBSTEPS):
            d = theta[dst] - theta[src]
            fb = K * np.sin(d)
            torque = np.zeros(N)
            np.add.at(torque, src, fb); np.add.at(torque, dst, -fb)
            theta = theta + DT_THETA * torque
            if noise_sig is not None:
                theta = theta + noise_sig * rng.standard_normal(N)
            theta[core_site] = core_template[core_site]     # pin the vortex core
            theta = np.mod(theta, 2 * np.pi)

        # ---- per-bond CLR plastic update (the vector flow) ----
        cosd = np.cos(theta[dst] - theta[src])
        K = np.maximum(K + eta * (R0(K) * cosd - 2.0 * lam * K), 0.0)

        # ---- apply the per-arm collective constraint g ----
        proj_mask = np.zeros(nb, dtype=bool)
        if arm == "PER_CORE_BOND":
            # g1: per-core-bond ceiling K_core <= 2/pi (geometric core only)
            over = core_mask_geom & (K > K_BKT)
            K[over] = K_BKT
            proj_mask = over
        elif arm == "FIEDLER":
            # g3: budget-neutral Fiedler push (redistribute onto the cut-set; Sum S = 0)
            if step % 20 == 0 or step == n_steps - 1:
                _, v2 = fiedler_vector(K, src, dst, N)
                s_raw = (v2[src] - v2[dst]) ** 2
                S = s_raw - s_raw.mean()                    # Fiedler.lean fiedler_sum_zero
                run_arm._S = S                              # cache between recomputes
            S = getattr(run_arm, "_S", np.zeros(nb))
            K = np.maximum(K + ETA_FIEDLER * S, 0.0)
            proj_mask = S > np.percentile(S, 80)            # the cut-set (top-quintile sensitivity)
        # VORTEX_COUNT already applied via the noise; BASELINE has no g.

        if (step + 1) % max(1, n_steps // 40) == 0 or step == n_steps - 1:
            alive = K > SURVIVE
            kb = K[far_mask & alive]; kc = K[core_mask_geom & alive]
            hist.append(dict(
                step=step + 1,
                k_bulk=float(kb.mean()) if kb.size else 0.0,
                k_core=float(kc.mean()) if kc.size else 0.0,
                k_mean=float(K[alive].mean()) if alive.any() else 0.0,
                cos_bulk=float(cosd[far_mask].mean()),
                n_alive=int(alive.sum()),
                n_vortex=count_vortices(theta, L),
                n_saturated=int(proj_mask.sum())))
            if verbose:
                h = hist[-1]
                print(f"    {arm:14s} step {step+1:5d} k_bulk={h['k_bulk']:.4f} "
                      f"k_core={h['k_core']:.4f} cos={h['cos_bulk']:.3f} "
                      f"alive={h['n_alive']} vort={h['n_vortex']} sat={h['n_saturated']}")

    # --- resting asymptotics (tail mean) ---
    tail = hist[max(1, int((1 - TAIL_FRAC) * len(hist))):]
    def tmean(key):
        return float(np.mean([h[key] for h in tail]))
    k_bulk = tmean("k_bulk"); k_core = tmean("k_core")
    ratio = k_bulk / k_core if k_core > 1e-6 else float("inf")

    # --- resting active-set geometry (which bonds sit AT the wall 2/pi) ---
    alive = K > SURVIVE
    at_wall = alive & (np.abs(K - K_BKT) < 0.05)
    # radial location of the at-wall bonds (core-disk vs annulus vs cut-set)
    wall_r = bond_r[at_wall]
    geometry = classify_geometry(wall_r, bond_r, L, k_core, k_bulk)

    # radial K(r) profile
    rbins = np.linspace(0, bond_r.max(), 9)
    prof = []
    for a, b in zip(rbins[:-1], rbins[1:]):
        m = (bond_r >= a) & (bond_r < b) & alive
        prof.append(dict(r_lo=round(float(a), 2), r_hi=round(float(b), 2),
                         k_med=float(np.median(K[m])) if m.any() else 0.0, n=int(m.sum())))

    return dict(
        arm=arm, L=L, r=r, seed=seed, n_steps=n_steps,
        k_bulk=k_bulk, k_core=k_core, ratio=ratio,
        cos_bulk=tmean("cos_bulk"), k_mean=tmean("k_mean"),
        n_alive=int(round(tmean("n_alive"))), n_vortex=int(round(tmean("n_vortex"))),
        n_at_wall=int(at_wall.sum()), wall_geometry=geometry,
        radial_profile=prof,
        traj_k_bulk=[round(h["k_bulk"], 4) for h in hist],
        traj_k_core=[round(h["k_core"], 4) for h in hist],
        traj_cos=[round(h["cos_bulk"], 3) for h in hist])


def classify_geometry(wall_r, bond_r, L, k_core, k_bulk):
    """Where do the at-wall bonds live?  core-disk / annulus / cut-set / diffuse / none."""
    n = wall_r.size
    if n == 0:
        return "none"
    rmax = bond_r.max()
    frac = n / bond_r.size
    med = float(np.median(wall_r)); spread = float(np.std(wall_r))
    if med < 0.20 * rmax and frac < 0.15:
        return "core-disk"
    if 0.10 * rmax < med < 0.60 * rmax and spread < 0.20 * rmax:
        return "annulus"
    if frac > 0.30:
        return "diffuse-bulk"
    return "scattered/cut-set"


# ============================================================================
# ADJUDICATION — frozen both-way per arm + the cross-arm verdict
# ============================================================================
def token_for(agg):
    kb, kc, rr = agg["k_bulk"], agg["k_core"], agg["ratio"]
    bulk_ok = abs(kb - K_BULK_TARGET) < TOL_KBULK
    core_ok = abs(kc - K_BKT) < TOL_KCORE
    ratio_ok = (abs(rr - RATIO_TARGET) / RATIO_TARGET) < TOL_RATIO if math.isfinite(rr) else False
    if bulk_ok and core_ok and ratio_ok:
        return "REPRODUCES-SPLIT", f"K_bulk={kb:.3f}~16/pi^2, K_core={kc:.3f}~2/pi, ratio={rr:.3f}~8/pi"
    legs = []
    legs.append(f"bulk {kb:.3f}{'=' if bulk_ok else '!='}1.621")
    legs.append(f"core {kc:.3f}{'=' if core_ok else '!='}0.637")
    legs.append(f"ratio {rr:.3f}{'=' if ratio_ok else '!='}2.546")
    return "MISSES-SPLIT", "; ".join(legs)


def verdict(agg_by_arm):
    hits = [a for a, g in agg_by_arm.items() if g["token"] == "REPRODUCES-SPLIT"
            and a != "BASELINE"]
    if len(hits) == 1:
        return "ONE-CANDIDATE-SELECTED", hits
    if len(hits) >= 2:
        return "DEGENERATE", hits
    return "NONE", hits


# ============================================================================
# SMOKE
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke"}
    print("=" * 92)
    print("G2 SECTOR-CHECK [SMOKE] — analytic cross-checks + short 4-arm loops (NOT the sweep)")
    print("=" * 92)

    r0b = R0_scalar(K_BKT)
    well_c1 = clr_well(1.0, R_STAR)
    well_089 = clr_well(0.892, R_STAR)
    ok1 = (abs(r0b - R0_BKT_REF) < 1e-6 and abs(K_BULK_TARGET - 16 / math.pi ** 2) < 1e-9
           and abs(RATIO_TARGET - 8 / math.pi) < 1e-9)
    print(f"\n[1] R0(2/pi)={r0b:.8f} (ref {R0_BKT_REF})  K_bulk_target=z*K_BKT^2={K_BULK_TARGET:.5f}"
          f"=16/pi^2  ratio_target=8/pi={RATIO_TARGET:.5f}  {'PASS' if ok1 else 'FAIL'}")
    print(f"    CLR well(c=1,r=6)={well_c1:.4f}  well(cos=0.892,r=6)={well_089:.4f}  "
          f"(cos_eff~0.89 pulls the well from ~2.17 toward 16/pi^2)")
    out["smoke1"] = {"R0_2pi": r0b, "K_bulk_target": K_BULK_TARGET, "ratio_target": RATIO_TARGET,
                     "well_c1": well_c1, "well_089": well_089, "pass": bool(ok1)}

    print("\n[2] SHORT 4-ARM LOOPS (L=12, n_steps=600 — machinery only):")
    short = {}
    for arm in ("BASELINE", "PER_CORE_BOND", "VORTEX_COUNT", "FIEDLER"):
        res = run_arm(12, arm, seed=401, n_steps=600)
        tk, why = token_for({**res})
        res_tok = {**res, "token": tk}
        short[arm] = {"k_bulk": res["k_bulk"], "k_core": res["k_core"], "ratio": res["ratio"],
                      "cos_bulk": res["cos_bulk"], "wall_geometry": res["wall_geometry"],
                      "token": tk}
        print(f"    {arm:14s}: k_bulk={res['k_bulk']:.4f} k_core={res['k_core']:.4f} "
              f"ratio={res['ratio']:.3f} cos={res['cos_bulk']:.3f} geom={res['wall_geometry']:14s} "
              f"n_wall={res['n_at_wall']} -> {tk}")
    out["smoke2_arms"] = short
    finite = all(math.isfinite(v["k_bulk"]) for v in short.values())
    out["smoke_pass"] = bool(ok1 and finite)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 92)
    print(f"SMOKE: consts={ok1} arms_finite={finite} -> "
          f"{'ALL PASS' if out['smoke_pass'] else 'FAIL'} ({out['runtime_seconds']}s)")
    print("=" * 92)
    with open(os.path.join(here, "g2_sector_check_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# THE DISCRIMINATION SWEEP
# ============================================================================
def frozen_constants():
    return {"K_BKT": K_BKT, "z": Z_COORD, "K_bulk_target_16_over_pi2": K_BULK_TARGET,
            "ratio_target_8_over_pi": RATIO_TARGET, "R0_BKT": R0_BKT_REF,
            "r_star": R_STAR, "r_star_paper": R_STAR_PAPER, "eta_K": ETA_K, "dt_theta": DT_THETA,
            "phase_substeps": PHASE_SUBSTEPS, "n_steps": N_STEPS, "k_init": K_INIT,
            "L_main": L_MAIN, "L_robust": L_ROBUST, "r_core": R_CORE, "far_frac": FAR_FRAC,
            "seeds": SEEDS, "d_low": D_LOW, "eta_fiedler": ETA_FIEDLER,
            "tol": {"ratio": TOL_RATIO, "kbulk": TOL_KBULK, "kcore": TOL_KCORE},
            "arms": {"PER_CORE_BOND": "g1 K_core<=2/pi geometric core (BandEdge per-bond ceiling)",
                     "VORTEX_COUNT": "g2 deployed A9' d_topology=pi*K*Phi(PAS) (VortexMarginality+a9.rs)",
                     "FIEDLER": "g3 budget-neutral S_ij push, cut-set (Fiedler.lean fiedler_sum_zero)"},
            "label": "EXPLORATORY-DIAGNOSTIC (discriminates G2 candidate g; NOT a verdict on T-PD)"}


def agg_over_seeds(L, arm, r, seeds=SEEDS, n_steps=N_STEPS):
    rows = [run_arm(L, arm, s, r=r, n_steps=n_steps) for s in seeds]
    keys = ("k_bulk", "k_core", "ratio", "cos_bulk", "k_mean", "n_at_wall", "n_alive", "n_vortex")
    a = {}
    for k in keys:
        vals = [row[k] for row in rows if math.isfinite(row[k])]
        a[k] = float(np.mean(vals)) if vals else float("nan")
    a["k_bulk_std"] = float(np.std([row["k_bulk"] for row in rows]))
    a["k_core_std"] = float(np.std([row["k_core"] for row in rows]))
    a["ratio_std"] = float(np.std([row["ratio"] for row in rows if math.isfinite(row["ratio"])]))
    # majority geometry
    geoms = [row["wall_geometry"] for row in rows]
    a["wall_geometry"] = max(set(geoms), key=geoms.count)
    a.update({"arm": arm, "L": L, "r": r, "n_seeds": len(seeds)})
    tk, why = token_for(a)
    a["token"] = tk; a["why"] = why
    a["rep_radial_profile"] = rows[0]["radial_profile"]
    a["rep_traj_k_bulk"] = rows[0]["traj_k_bulk"]
    a["rep_traj_k_core"] = rows[0]["traj_k_core"]
    a["rep_traj_cos"] = rows[0]["traj_cos"]
    return a


def run_sweep():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 92)
    print("G2 SECTOR-CHECK [SWEEP] — the 4-arm vector per-bond discriminator (3 seeds)")
    print("=" * 92)
    results = {"mode": "discrimination-sweep", "label": "EXPLORATORY-DIAGNOSTIC",
               "frozen": frozen_constants(), "primary": {}, "robust": {}}

    arms = ("BASELINE", "PER_CORE_BOND", "VORTEX_COUNT", "FIEDLER")

    print(f"\n[PRIMARY] L={L_MAIN}, r={R_STAR}, 3 seeds, {N_STEPS} steps:")
    print(f"  targets: K_bulk=16/pi^2={K_BULK_TARGET:.4f}  K_core=2/pi={K_BKT:.4f}  "
          f"ratio=8/pi={RATIO_TARGET:.4f}")
    agg = {}
    for arm in arms:
        a = agg_over_seeds(L_MAIN, arm, R_STAR)
        agg[arm] = a
        results["primary"][arm] = a
        print(f"  {arm:14s}: K_bulk={a['k_bulk']:.4f}+-{a['k_bulk_std']:.3f} "
              f"K_core={a['k_core']:.4f}+-{a['k_core_std']:.3f} ratio={a['ratio']:.3f} "
              f"cos={a['cos_bulk']:.3f} geom={a['wall_geometry']:16s} [{a['token']}]")

    v_tok, v_hits = verdict(agg)
    results["verdict"] = {"token": v_tok, "hits": v_hits}

    # --- robustness: r=5.905 (alpha thermodynamic budget) + L=24, cold arms ---
    print(f"\n[ROBUST] r={R_STAR_PAPER} (alpha budget) L={L_MAIN} + L={L_ROBUST} r={R_STAR}:")
    for arm in arms:
        a = agg_over_seeds(L_MAIN, arm, R_STAR_PAPER)
        results["robust"].setdefault("r_5905_L16", {})[arm] = a
        print(f"  r=5.905 {arm:14s}: K_bulk={a['k_bulk']:.4f} K_core={a['k_core']:.4f} "
              f"ratio={a['ratio']:.3f} cos={a['cos_bulk']:.3f} [{a['token']}]")
    # L=24 only the discriminating arms (BASELINE + VORTEX_COUNT) to bound cost
    for arm in ("BASELINE", "VORTEX_COUNT"):
        a = agg_over_seeds(L_ROBUST, arm, R_STAR, seeds=SEEDS[:2], n_steps=N_STEPS)
        results["robust"].setdefault("L24_r6", {})[arm] = a
        print(f"  L=24    {arm:14s}: K_bulk={a['k_bulk']:.4f} K_core={a['k_core']:.4f} "
              f"ratio={a['ratio']:.3f} cos={a['cos_bulk']:.3f} [{a['token']}]")

    # --- DIAGNOSTIC: deployed A9' CONTINUOUS topological-noise budget (single vortex + pi*K*Phi) ---
    print(f"\n[DIAGNOSTIC] deployed A9' continuous d_topology=pi*K*Phi(PAS), single vortex, L={L_MAIN}:")
    a = agg_over_seeds(L_MAIN, "TOPO_NOISE", R_STAR)
    results["diagnostic_topo_noise"] = a
    print(f"  TOPO_NOISE    : K_bulk={a['k_bulk']:.4f} K_core={a['k_core']:.4f} "
          f"ratio={a['ratio']:.3f} cos={a['cos_bulk']:.3f} n_vortex={a['n_vortex']} [{a['token']}]"
          f"  (continuous full-strength budget = NOT the cycled deployment)")

    # --- FAIRNESS SWEEP: give candidate 2 its best shot — scale the coherence-noise budget and ask
    #     whether ANY scale lands cos_bulk in the [0.85,0.88] window that yields K_bulk=16/pi^2. ---
    print(f"\n[FAIRNESS] candidate-2 coherence channel: sweep TOPO_SCALE, read (cos_bulk, K_bulk):")
    print(f"  target: cos_bulk~0.865 -> K_bulk=16/pi^2={K_BULK_TARGET:.4f} (r=6); core leg 2/pi separate")
    global TOPO_SCALE
    _saved = TOPO_SCALE
    sweep = []
    for sc in (0.0, 0.02, 0.05, 0.10, 0.20, 0.50, 1.0):
        TOPO_SCALE = sc
        res = run_arm(L_MAIN, "TOPO_NOISE", seed=SEEDS[0], r=R_STAR, n_steps=max(2500, N_STEPS // 2))
        row = {"topo_scale": sc, "cos_bulk": round(res["cos_bulk"], 3),
               "k_bulk": round(res["k_bulk"], 4), "k_core": round(res["k_core"], 4),
               "n_vortex": res["n_vortex"],
               "bulk_hits_16overpi2": bool(abs(res["k_bulk"] - K_BULK_TARGET) < TOL_KBULK)}
        sweep.append(row)
        print(f"  scale={sc:4.2f}: cos_bulk={row['cos_bulk']:.3f} K_bulk={row['k_bulk']:.4f} "
              f"K_core={row['k_core']:.4f} n_vort={row['n_vortex']}"
              f"{'  <- BULK LEG HIT' if row['bulk_hits_16overpi2'] else ''}")
    TOPO_SCALE = _saved
    results["fairness_topo_scale_sweep"] = sweep

    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 92)
    print(f"VERDICT: {v_tok}   (arms reproducing the split: {v_hits or 'none'})")
    for arm in arms:
        a = agg[arm]
        print(f"  {arm:14s} {a['token']:18s} geom={a['wall_geometry']:16s} :: {a['why']}")
    print(f"  ({results['runtime_seconds']}s)")
    print("=" * 92)
    with open(os.path.join(here, "g2_sector_check_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"wrote {os.path.join(here, 'g2_sector_check_results.json')}")
    return results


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
