#!/usr/bin/env python3
"""
z4_verdict_grid.py  --  ORCHESTRATION DRIVER for the z=4 keystone verdict grid.

===========================================================================================
WHAT THIS IS.  This driver wraps the FROZEN observable engine (z4_capital_cert.py, amended
2026-07-06 per Z4_FREEZE_GATE_REVIEW_2026-07-05.md) and orchestrates it into the full verdict
grid specified by the frozen pre-registration KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md sec 4.4-4.5
(+ AMENDMENTS A.1-A.7).  It DOES NOT reshape the frozen protocol or the frozen observable:
it calls the frozen dynamics + the frozen canon observable functions verbatim, and adds only the
orchestration the prereg mandates (D* bisection, the three legs, two tiers, two panels, 16-seed
pooling, and the 3-sigma verdict rule).  Nothing here is a result; the ORCHESTRATOR fires the
full grid.  This file is checkpoint/resume-safe and ships a --smoke pipeline test.

  >>> The verdict lives at the D* operating point (partial order, NPD>0). <<<
  The pre-flight diagnostic (z4_capital_result.json) confirmed that at the A.7 launch noise
  (D=0.2), leg-1 static-K is FULLY SYNCED (I_phi~0.999, NPD=0) for every geometry -- the
  degenerate / z-monotone regime.  Per sec 4.4 the regime dial D is bisected GEOMETRY-BLIND on the
  POOLED mean I_phi until pooled <I_phi> in [0.65,0.75] (the NPD>0 partial-order window).

===========================================================================================
FROZEN DESIGN DECISIONS, each with its prereg citation.  (Sacred protocol: quoted verbatim.)

LEGS (sec 4.4 "Coupling legs (both run; verdict from leg-1)"):
  - leg-1  [LOCKED sec 9.1; THE VERDICT LEG]: K frozen at K_BKT = 2/pi per bond, static.
             --> eta_K = 0, K_init = 2/pi = 0.6366197723675814.
  - leg-2  [fairness control]: matched per-site budget z*K = 4*(2/pi) for EVERY geometry.
             --> eta_K = 0, K_init = 4*K_BKT / z_nominal (per member), static.  A leg-1/leg-2
                 verdict flip => AMBIGUOUS (sec 4.4 "already-locked normalization-flip rule").
  - leg-3  [reported, NON-verdict]: free-running CLR at shared (eta_K=0.01, lambda=1/r, r=6).
             --> eta_K = 0.01, K_init = 0.5 (cert default).  Equilibrium K is a reported observable.

NOISE / D* (sec 4.4 "Noise (the regime dial, pinned geometry-blind)"):
  Verbatim: "bisect the noise amplitude D on the POOLED mean I_phi across all panel members
  JOINTLY until pooled <I_phi> in [0.65, 0.75] (partial order -- the regime where NPD can be > 0
  ...).  Freeze D* from that bisection (which never sees a per-geometry ranking); measure at D*
  and flanks {0.5*D*, 1.5*D*}.  Verdict at D*; a flank flip => AMBIGUOUS."
  --> The bisection anchors on the POOLED mean over ALL 8 panel members jointly (P1 diamond/srs/
      sc/bcc + P2 octant/tetra/cone/antiprism).  There is NO single "reference lattice"; the pool
      IS the anchor, which is exactly what makes it geometry-blind (a single D* applied to every
      competitor).  A pooled-criterion bisection failure (no D lands the pool in [0.65,0.75])
      => AMBIGUOUS (sec 4.5).

TIERS (sec 4.4 "Sizes: two tiers ... Verdict from tier-2; tier-1 = consistency check"):
  L per tier from the FROZEN competitor_coordinates.json ("tier1_L"/"tier2_L", P2 "tier1_R"/
  "tier2_R").  tier-2 is the verdict tier.  Chat size-stability across tiers = pre-flight check
  (ii), already PASSED (z4_preflight_result.json).

PANELS (sec 4.3 + A.3):
  P1 space-filling {diamond z4, srs z3 (the z<4 bracket; hyperhoneycomb DROPPED-with-report),
     sc z6, bcc z8} -- periodic patches.
  P2 non-antipodal stars {octant_tripod z3, tetrahedron z4, cone_z5 z5, antiprism_z6 z6} --
     grown clusters by the frozen sign-alternating rule; MEASURED ON INTERIOR SHELLS ONLY
     (graph distance <= Rmax-2; sec 4.3).  The tetrahedron regenerates diamond (the P1<->P2 anchor).
  z=4 member: P1="diamond", P2="tetrahedron".

SEEDS (sec 4.4 "Seeds: 16 per (geometry x leg x noise x tier)"; sign-test p = 2^-16 ~ 1.5e-5).

OBSERVABLES (sec 4.2 + A.1/A.4): PRIMARY = intensive time-averaged I_phi.  SECONDARY = intensive
  Chat = <I_phi * rho> with the two forced repairs (B_fb -> signed gap 1-lambda2(P), uniform;
  no double-/N).  Frozen dials (A.1): tau_PLM=0.30320246=R0(K_BKT), tau_PAS=0.5, beta_npd=0.1.
  ALL taken verbatim from the frozen z4_capital_cert.py (imported, not re-implemented).

VERDICT (sec 4.5, applied VERBATIM at leg-1, D*, tier-2, per panel):
  Delta = X(z=4) - max_{g!=4} X(g); sigma_Delta = SEM-combined over converged seeds.
  PASS  <=> Delta > 3 sigma_Delta on PRIMARY (I_phi) AND on SECONDARY (Chat) AND z=4 first in
            EVERY seed on the primary AND no flip at flanks or on leg-2 AND holds on BOTH panels.
  FAIL  <=> some g!=4 has X(g) >= X(z=4) - 3 sigma_Delta on the primary (tie-or-better at 3sigma)
            on EITHER panel.
  AMBIGUOUS <=> anything else (primary/secondary disagreement, leg/flank/panel flips, bisection
            failure, or P2 realization pathologies leaving < 3 measurable competitors).
  Tokens emitted verbatim: "PASS (diamond-first)" / "FAIL" / "AMBIGUOUS".

DISCLOSURE DISCIPLINE (sec 4.1 + A.4b): the 2026-06-20 leak touched ONLY the primary raw-I_phi
  column at the full-sync point (where the secondary fully degenerated, unseen).  Operational rule
  (A.4b, frozen): "the un-leaked SECONDARY Chat carries the decisive blind weight."  Encoded here:
  PASS requires BOTH, but the driver labels Chat(D*) as the DECISIVE blind evidence and surfaces it
  first; a diamond-first primary near the leaked point without the secondary at D* cannot PASS
  (that is a primary/secondary disagreement => AMBIGUOUS by sec 4.5).

ACTIVE-SET DIAGNOSTIC COLUMNS (A.6 + Z4_CONSTRAINED_ASCENT_2026-07-05.md; REPORTED-ONLY, NON-VERDICT):
  K_bulk = z*K_BKT^2 (=16/pi^2 at z=4) and SCHA screening R0(K_bulk) -- carried through from the
  frozen measure().  Plus the ACTIVE-SET signature sign(dChat/dz) across the competitor
  coordinations (finite differences of the verdict-point Chat means; reported, never in the verdict).

===========================================================================================
AMBIGUITIES IN sec 4.4-4.5, AND THE CONSERVATIVE RESOLUTION OF EACH (never the convenient way):

 [AMB-1] TIME-AVERAGING vs THE FROZEN measure().  sec 4.4 mandates "Time-averaging window = the
   final 25% of the converged run" and sec 4.2 defines the secondary as Chat = <I_phi*rho> (angle
   brackets = time-average of the product).  BUT the frozen z4_capital_cert.measure() evaluates a
   SINGLE final snapshot, and the frozen run_dynamics() returns only the final state.  Conflict
   between the written protocol (time-average) and the engine as-shipped (final snapshot).
   RESOLUTION (conservative = obey the written protocol; sec 4.6 step-1 checks "the verdict code
   implements sec 4.5 literally"): the driver TIME-AVERAGES over the final 25% window, realized by
   averaging the FROZEN canon observable functions (compute_I_phase, compute_NPD_canon with the
   frozen taus, compute_rho with frozen beta, compute_coherence_capital) over evenly-spaced phase
   snapshots taken from a dynamics runner that is BYTE-IDENTICAL to the frozen run_dynamics --
   asserted equal to it on a fixed seed at startup (assert_frozen_dynamics_equivalence); if that
   assert ever fails the run ABORTS (protocol-integrity guard), so the trajectory is provably the
   frozen one and snapshotting is non-invasive.  The theta-INDEPENDENT factors (N_active, K_bar,
   B_fb*) are constant over the window (a=ones; static or converged K), so their time-average
   equals the frozen single-shot value exactly -- no approximation, no reshaping.  The single
   final-snapshot value is ALSO recorded (I_phi_final, NPD_final) so a blind re-deriver can check
   the verdict against either.  The one free knob (number of snapshots M, default 20) is a driver
   estimator of the window integral, NOT a protocol dial; disclosed, and set high enough that the
   Monte-Carlo error of the window average is << the seed-to-seed SEM that the verdict uses.

 [AMB-2] BISECTION LEG & TIER.  sec 4.4 does not state which leg/tier the geometry-blind D*
   bisection runs at.  RESOLUTION (conservative = the verdict configuration): bisect at LEG-1
   (the verdict leg, "the living operating point" K=K_BKT) and TIER-2 (the verdict tier), so the
   frozen D* is the one that lands the ACTUAL verdict slice in partial order.  (--bisect-tier /
   --bisect-leg expose this; defaults are the verdict slice.)

 [AMB-3] BISECTION SEED COUNT.  Not pre-registered.  RESOLUTION: the pooled mean is a
   geometry-blind regime locator, not the verdict; the driver estimates it with --bisect-seeds
   (default 4) per member, then FREEZES D* and runs the verdict with the full 16 seeds.  Disclosed.
   D* is written to bisection_result.json and never re-derived on resume.

 [AMB-4] CONVERGENCE AT STATIC-K LEGS.  The frozen run_dynamics convergence flag keys on
   |Delta mean(K)| < 1e-3 over 500-step windows.  At leg-1/leg-2 (eta_K=0) K is constant, so the
   flag is TRIVIALLY true at step 500 -- convergence there is DISTRIBUTIONAL (the phase field
   reaches a stationary distribution under noise; the final-25% window at a 20000-step run is deep
   in it).  RESOLUTION: keep the FROZEN flag as the "converged" gate for pooling (sec 4.5 "SEM-
   combined over converged seeds"); additionally report a stationarity diagnostic (std of per-
   snapshot I_phi across the window), reported-only, never gating.  For leg-3 the flag is the real
   K-settling test; unconverged seeds are excluded from that leg's pool and reported, never relabeled.

 [AMB-5] "FLIP".  sec 4.4/4.5 say a flank or leg flip => AMBIGUOUS without defining "flip".
   RESOLUTION (conservative): a flip = z=4 loses STRICT first place on the PRIMARY mean at that
   condition (0.5*D*, 1.5*D*, or leg-2), at tier-2, per panel.  (This is the strictest reading:
   any loss of first place -- not merely a sign change of Delta at 3sigma -- triggers AMBIGUOUS.)

===========================================================================================
CHECKPOINT / RESUME.  Every atomic cell (panel x member x leg x noise-tag x tier x seed) writes one
JSON under <out_dir>/cells/ the moment it completes; a re-launch skips any cell whose JSON exists,
so a kill loses at most one in-flight cell.  Bisection evaluations cache under <out_dir>/bisect/;
the frozen D* + flanks cache in bisection_result.json.  The final aggregate + verdict is
z4_verdict_grid_result.json.

USAGE (the ORCHESTRATOR fires the full grid; do NOT run it casually):
  python3 z4_verdict_grid.py --out-dir <dir>            # full frozen grid + D* bisection + verdict
  python3 z4_verdict_grid.py --smoke                    # tiny end-to-end pipeline proof
  python3 z4_verdict_grid.py --time-one-cell            # wall-time of one tier-2 leg-1 verdict cell
"""
import os, sys, json, argparse, time, hashlib, math
import numpy as np
import importlib.util
from collections import defaultdict, deque

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Load the FROZEN modules by path (same __file__-relative convention the cert uses,
# so canon_metrics resolves identically).  Importing runs their module-level import of
# canon_metrics; main() is guarded, so nothing executes.
# ---------------------------------------------------------------------------
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

CERT = _load("z4_capital_cert", os.path.join(HERE, "z4_capital_cert.py"))
PRE  = _load("z4_preflight_audit", os.path.join(HERE, "z4_preflight_audit.py"))

# Frozen constants + observable functions, taken VERBATIM from the frozen cert.
K_BKT    = CERT.K_BKT             # 2/pi
TAU_PLM  = CERT.TAU_PLM           # 0.30320246 = R0(K_BKT)
TAU_PAS  = CERT.TAU_PAS           # 0.5
BETA_NPD = CERT.BETA_NPD          # 0.1
TWO_PI   = 2.0 * np.pi
R0       = CERT.R0
measure_frozen        = CERT.measure               # single-snapshot frozen observable vector
build_lattice_frozen  = CERT.build_lattice         # P1 periodic builder (frozen)
build_grown_frozen    = PRE.build_grown_star       # P2 grown-cluster builder (frozen)
compute_I_phase       = CERT.compute_I_phase
compute_NPD_canon     = CERT.compute_NPD_canon
compute_rho           = CERT.compute_rho
compute_coherence_capital = CERT.compute_coherence_capital

# z=4 hypothesis member per panel
Z4_MEMBER = {"P1": "diamond", "P2": "tetrahedron"}


# ===========================================================================
# [AMB-1] BYTE-IDENTICAL copy of the frozen run_dynamics, with non-invasive
# final-25%-window snapshotting.  Verified equal to the frozen function (below).
# The ONLY additions vs CERT.run_dynamics are the snapshot bookkeeping, which
# draws NO random numbers -> the RNG stream and trajectory are bit-identical.
# ===========================================================================
def run_dynamics_snap(src, dst, N, r=6.0, eta_K=0.01, K_init=0.5, n_steps=12000,
                      dt=0.1, substeps=5, noise=0.2, seed=0,
                      snap_frac=0.25, n_snap=20):
    rng = np.random.default_rng(seed)
    theta = rng.uniform(0, TWO_PI, N)
    K = np.full(len(src), float(K_init))
    lam = 1.0 / r
    K_prev = K.mean()
    conv_step = -1
    # window = final snap_frac of steps; pick n_snap evenly spaced step indices in it.
    win_start = int(math.ceil(n_steps * (1.0 - snap_frac)))
    win_start = min(max(win_start, 0), n_steps - 1)
    n_win = n_steps - win_start
    m = max(1, min(n_snap, n_win))
    # step indices (0-based, at the END of a CLR step) at which to snapshot:
    snap_steps = set(int(round(win_start + (k + 1) * n_win / m)) - 1 for k in range(m))
    snap_steps = {min(max(s, win_start), n_steps - 1) for s in snap_steps}
    snapshots = []
    for step in range(n_steps):
        for _ in range(substeps):
            d = theta[dst] - theta[src]
            fb = K * np.sin(d)
            torque = np.zeros(N)
            np.add.at(torque, src, fb)
            np.add.at(torque, dst, -fb)
            if noise > 0:
                torque += noise * rng.standard_normal(N)
            theta = np.mod(theta + dt * torque, TWO_PI)
        cosd = np.cos(theta[dst] - theta[src])
        K = np.maximum(K + eta_K * (R0(K) * cosd - 2.0 * lam * K), 0.0)
        if (step + 1) % 500 == 0:
            if abs(K.mean() - K_prev) < 1e-3 and conv_step < 0:
                conv_step = step + 1
            K_prev = K.mean()
        if step in snap_steps:
            snapshots.append(theta.copy())
    if not snapshots:
        snapshots.append(theta.copy())
    return theta, K, conv_step, snapshots


def assert_frozen_dynamics_equivalence():
    """Protocol-integrity guard: run_dynamics_snap must reproduce the frozen CERT.run_dynamics
    trajectory BIT-EXACTLY (same seed => same RNG stream => same final theta/K).  If the frozen
    engine ever changes, this fails and the run ABORTS rather than silently diverging."""
    pos, src, dst, N, z_exp, zbar = build_lattice_frozen("diamond", 2)  # tiny N=64
    kw = dict(r=6.0, eta_K=0.01, K_init=0.5, n_steps=53, dt=0.1, substeps=5, noise=0.2, seed=0)
    th_f, K_f, cs_f = CERT.run_dynamics(src, dst, N, **kw)
    th_s, K_s, cs_s, _ = run_dynamics_snap(src, dst, N, snap_frac=0.25, n_snap=5, **kw)
    ok = (np.array_equal(th_f, th_s) and np.array_equal(K_f, K_s) and cs_f == cs_s)
    if not ok:
        raise SystemExit("FATAL [AMB-1 guard]: run_dynamics_snap DIVERGED from frozen "
                         "CERT.run_dynamics -- the frozen engine changed. Aborting to protect the "
                         "protocol. (max|dtheta|=%.3e)" % float(np.max(np.abs(th_f - th_s))))
    return True


# ===========================================================================
# Panel realization (frozen builders) + P2 interior-shell restriction (sec 4.3).
# ===========================================================================
def _bfs_dist(src, dst, N, root=0):
    adj = defaultdict(list)
    for a, b in zip(src, dst):
        adj[a].append(b); adj[b].append(a)
    d = -np.ones(N, int); d[root] = 0; q = deque([root])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if d[v] < 0:
                d[v] = d[u] + 1; q.append(v)
    return d


def load_coords():
    with open(os.path.join(HERE, "competitor_coordinates.json")) as f:
        return json.load(f)


def realize(panel, member, tier, coords, smoke=False):
    """Return a realization dict: src,dst,N (FULL graph to run dynamics on),
    interior_idx (nodes to MEASURE), z (nominal), meta.  For P1 interior=all nodes."""
    if panel == "P1":
        Lmap = coords["panels"]["P1_space_filling"]["tiers"]
        L = (Lmap["tier1_L"] if tier == "tier1" else Lmap["tier2_L"])[member]
        if smoke:
            L = {"diamond": 2, "sc": (3 if tier == "tier1" else 4),
                 "bcc": (2 if tier == "tier1" else 3), "srs": 2}[member]
        pos, src, dst, N, z_exp, zbar = build_lattice_frozen(member, L)
        interior = np.ones(N, bool)
        meta = dict(L=int(L), zbar=float(zbar), N=int(N))
        return dict(panel=panel, member=member, tier=tier, src=src, dst=dst, N=N,
                    interior_idx=np.where(interior)[0], z=int(z_exp), meta=meta)
    else:
        P2 = coords["panels"]["P2_nonantipodal_stars"]
        Rmap = P2["tiers"]
        R = Rmap["tier1_R"] if tier == "tier1" else Rmap["tier2_R"]
        cap = 300 if tier == "tier1" else 550
        if smoke:
            R = 3 if tier == "tier1" else 4
            cap = 60 if tier == "tier1" else 120
        star = np.array(P2["competitors"][member]["unit_bond_vectors"], float)
        z = int(P2["competitors"][member]["z"])
        pos, src, dst, N, gm = build_grown_frozen(star, R, n_cap=cap)
        dist = _bfs_dist(src, dst, N, 0)
        Rmax = int(dist.max()) if N > 0 else 0
        interior = dist <= max(0, Rmax - 2)
        meta = dict(N=int(N), Rmax=Rmax, n_interior=int(interior.sum()),
                    surface_frac=float(1.0 - interior.mean()),
                    merges=int(gm.get("merges", 0)), truncated=bool(gm.get("truncated", False)),
                    zbar_interior=float(gm.get("zbar_interior", 0.0)))
        return dict(panel=panel, member=member, tier=tier, src=src, dst=dst, N=N,
                    interior_idx=np.where(interior)[0], z=z, meta=meta)


def _subgraph(src, dst, Kbond, idx, N):
    """Restrict to nodes `idx` (interior); keep only interior-interior bonds; relabel 0..N_int-1."""
    inset = np.zeros(N, bool); inset[idx] = True
    remap = -np.ones(N, int); remap[idx] = np.arange(len(idx))
    keep = inset[src] & inset[dst]
    s2 = remap[src[keep]]; d2 = remap[dst[keep]]
    K2 = np.asarray(Kbond)[keep] if np.ndim(Kbond) else np.full(keep.sum(), float(Kbond))
    return s2, d2, K2, len(idx)


# ===========================================================================
# [AMB-1] Time-averaged observable vector over the final-25% snapshots, built from the
# FROZEN canon functions.  theta-independent factors (N_active, K_bar, B_fb*) are taken from
# the frozen single-shot measure() (constant over the window); theta-dependent factors
# (I_phi, NPD, rho, Chat) are averaged over the window.
# ===========================================================================
def measure_time_averaged(snapshots, K_final_bond, src, dst, N, z_nominal, interior_idx):
    # Restrict every snapshot + the graph to the interior (P1: interior = all).
    s2, d2, K2, Nint = _subgraph(src, dst, K_final_bond, interior_idx, N)
    if Nint < 2 or len(s2) == 0:
        return None  # not measurable
    snaps_int = [th[interior_idx] for th in snapshots]
    # Frozen single-shot vector on the LAST snapshot -> constant factors + diagnostic columns.
    base = measure_frozen(snaps_int[-1], K2, s2, d2, Nint, z_nominal)
    Nact = base["N_active"]; Kbar = base["K_bar"]; Bfb = base["B_fb_signed"]
    # dense adjacency for the frozen NPD (built once; interior N is small)
    adj = np.zeros((Nint, Nint), bool)
    adj[s2, d2] = True; adj[d2, s2] = True
    a = np.ones(Nint)
    Iphis, NPDs, rhos, Chats = [], [], [], []
    for th in snaps_int:
        Iphi_t = float(compute_I_phase(th, a))
        NPD_t, _ = compute_NPD_canon(th, a, adj, tau_PLM=TAU_PLM, tau_PAS=TAU_PAS)
        rho_t = float(compute_rho(Nact, Kbar, Bfb, NPD_t, beta_npd=BETA_NPD))
        Chat_t = float(compute_coherence_capital(Iphi_t, rho_t))
        Iphis.append(Iphi_t); NPDs.append(int(NPD_t)); rhos.append(rho_t); Chats.append(Chat_t)
    Iphis = np.array(Iphis); NPDs = np.array(NPDs, float)
    return dict(
        # --- verdict-bearing, time-averaged (<...> over final-25% window) ---
        I_phi=float(Iphis.mean()),            # PRIMARY
        C_hat=float(np.mean(Chats)),          # SECONDARY = <I_phi*rho>
        rho=float(np.mean(rhos)),
        NPD=float(NPDs.mean()),               # time-averaged (float); partial-order indicator
        NPD_pos_frac=float((NPDs > 0).mean()),
        # --- constant factors (theta-independent; frozen single-shot) ---
        N_active=float(Nact), K_bar=float(Kbar), B_fb_signed=float(Bfb),
        # --- reported-only diagnostic columns (A.6) ---
        K_bulk=float(base["K_bulk"]), R0_K_bulk_scha_screening=float(base["R0_K_bulk_scha_screening"]),
        mean_K_alive=float(base["mean_K_alive"]), frac_alive=float(base["frac_alive"]),
        # --- provenance: single final-snapshot values (for blind re-derivation) ---
        I_phi_final=float(base["I_phi"]), NPD_final=int(base["NPD"]), C_hat_final=float(base["C_hat"]),
        # --- stationarity diagnostic (reported-only; [AMB-4]) ---
        I_phi_window_std=float(Iphis.std()),
        N_measured=int(Nint), n_snapshots=int(len(snaps_int)),
    )


# ===========================================================================
# One atomic CELL (panel x member x leg x D x tier x seed).
# ===========================================================================
LEGS = {
    "leg1": dict(eta_K=0.0,  desc="static K=K_BKT (VERDICT leg, sec 4.4/9.1)"),
    "leg2": dict(eta_K=0.0,  desc="matched per-site budget z*K=4*(2/pi) (fairness control)"),
    "leg3": dict(eta_K=0.01, desc="free-running CLR (reported, non-verdict)"),
}

def leg_kinit(leg, z_nominal):
    if leg == "leg1":
        return K_BKT
    if leg == "leg2":
        return 4.0 * K_BKT / float(z_nominal)     # z*K = 4*(2/pi)
    return 0.5                                     # leg3 cert default


def run_cell(real, leg, D, tier, seed, steps, r, n_snap):
    """Realize -> run frozen-equivalent dynamics on the FULL graph -> time-average on interior."""
    src, dst, N, z = real["src"], real["dst"], real["N"], real["z"]
    eta_K = LEGS[leg]["eta_K"]
    K_init = leg_kinit(leg, z)
    theta, K, conv, snaps = run_dynamics_snap(
        src, dst, N, r=r, eta_K=eta_K, K_init=K_init, n_steps=steps,
        dt=0.1, substeps=5, noise=D, seed=seed, snap_frac=0.25, n_snap=n_snap)
    obs = measure_time_averaged(snaps, K, src, dst, N, z, real["interior_idx"])
    if obs is None:
        return dict(measurable=False, converged=bool(conv >= 0), conv_step=int(conv),
                    z=int(z), meta=real["meta"])
    obs.update(measurable=True, converged=bool(conv >= 0), conv_step=int(conv),
               z=int(z), K_init=float(K_init), eta_K=float(eta_K), meta=real["meta"])
    return obs


# ===========================================================================
# Checkpoint plumbing.
# ===========================================================================
def cell_path(out_dir, panel, member, leg, noise_tag, tier, seed):
    d = os.path.join(out_dir, "cells")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{panel}__{member}__{leg}__{noise_tag}__{tier}__seed{seed}.json")


def load_or_run_cell(out_dir, real, panel, member, leg, D, noise_tag, tier, seed, steps, r, n_snap):
    p = cell_path(out_dir, panel, member, leg, noise_tag, tier, seed)
    if os.path.exists(p):
        try:
            with open(p) as f:
                return json.load(f)
        except Exception:
            pass  # corrupt/partial -> recompute
    obs = run_cell(real, leg, D, tier, seed, steps, r, n_snap)
    obs["_provenance"] = dict(panel=panel, member=member, leg=leg, noise_tag=noise_tag,
                              tier=tier, seed=int(seed), D=float(D), steps=int(steps), r=float(r))
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(_san(obs), f)
    os.replace(tmp, p)   # atomic write -> a kill never leaves a half-cell
    return obs


def _san(o):
    if isinstance(o, dict):
        return {k: _san(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_san(x) for x in o]
    if isinstance(o, np.generic):
        return o.item()
    if isinstance(o, np.ndarray):
        return _san(o.tolist())
    return o


# ===========================================================================
# [AMB-2/3] Geometry-blind D* bisection on the POOLED mean I_phi (sec 4.4).
# ===========================================================================
PANEL_MEMBERS = {
    "P1": [("diamond", 4), ("srs", 3), ("sc", 6), ("bcc", 8)],
    "P2": [("octant_tripod", 3), ("tetrahedron", 4), ("cone_z5", 5), ("antiprism_z6", 6)],
}

def pooled_iphi_at_D(out_dir, coords, D, tier, leg, seeds, steps, r, n_snap, smoke=False, cache=True):
    """POOLED mean time-averaged I_phi over ALL 8 members x `seeds` seeds at noise D.  Geometry-blind
    (a single number; never a per-geometry ranking).  Cached under bisect/ for resume."""
    cdir = os.path.join(out_dir, "bisect"); os.makedirs(cdir, exist_ok=True)
    cpath = os.path.join(cdir, f"eval_D{D:.6f}_{tier}_{leg}_s{seeds}.json")
    if cache and os.path.exists(cpath):
        try:
            with open(cpath) as f:
                return json.load(f)
        except Exception:
            pass
    vals = []
    per_member = {}
    for panel in ("P1", "P2"):
        for member, _z in PANEL_MEMBERS[panel]:
            real = realize(panel, member, tier, coords, smoke=smoke)
            mv = []
            for s in range(seeds):
                obs = run_cell(real, leg, D, tier, s, steps, r, n_snap)
                if obs.get("measurable"):
                    mv.append(obs["I_phi"]); vals.append(obs["I_phi"])
            per_member[f"{panel}/{member}"] = float(np.mean(mv)) if mv else float("nan")
    res = dict(D=float(D), pooled_mean_I_phi=float(np.mean(vals)) if vals else float("nan"),
               n=len(vals), per_member=per_member, tier=tier, leg=leg, seeds=int(seeds))
    if cache:
        with open(cpath, "w") as f:
            json.dump(_san(res), f)
    return res


def bisect_Dstar(out_dir, coords, tier, leg, seeds, steps, r, n_snap,
                 lo_target=0.65, hi_target=0.75, D_start=0.2, max_iter=40, smoke=False):
    """Find D* with pooled <I_phi> in [lo_target, hi_target].  I_phi is monotone-decreasing in D.
    Returns dict(D_star, flanks, trace, success)."""
    mid = 0.5 * (lo_target + hi_target)
    trace = []
    def ev(D):
        r_ = pooled_iphi_at_D(out_dir, coords, D, tier, leg, seeds, steps, r, n_snap, smoke=smoke)
        trace.append(dict(D=D, pooled=r_["pooled_mean_I_phi"]))
        return r_["pooled_mean_I_phi"]

    # Bracket: D_lo with pooled > hi_target (more sync), D_hi with pooled < lo_target (less sync).
    D_lo = D_start
    p_lo = ev(D_lo)
    grow = 0
    while p_lo < hi_target and grow < 12:
        # start already too noisy -> lower D_lo
        D_lo *= 0.5; p_lo = ev(D_lo); grow += 1
    D_hi = max(D_lo * 2.0, D_start * 2.0)
    p_hi = ev(D_hi)
    grow = 0
    while p_hi > lo_target and grow < 16:
        D_hi *= 1.6; p_hi = ev(D_hi); grow += 1
    # Strict bracket: pooled(D_lo) must sit ABOVE the window (>= hi_target) and pooled(D_hi) BELOW
    # it (<= lo_target), so that -- I_phi being monotone-decreasing in D -- the window [lo,hi] is
    # crossed between them.  Either growth cap hit without achieving this => cannot bracket the
    # partial-order window => AMBIGUOUS (sec 4.5 "pooled-criterion bisection failure").
    if not (p_lo >= hi_target and p_hi <= lo_target):
        return dict(success=False, reason="could not bracket the [%.2f,%.2f] pooled-I_phi window "
                    "(D_lo=%.4f->pooled %.4f [need >=%.2f], D_hi=%.4f->pooled %.4f [need <=%.2f])"
                    % (lo_target, hi_target, D_lo, p_lo, hi_target, D_hi, p_hi, lo_target),
                    trace=trace)
    D_star = None
    for _ in range(max_iter):
        Dm = 0.5 * (D_lo + D_hi)
        pm = ev(Dm)
        if lo_target <= pm <= hi_target:
            D_star = Dm; break
        if pm > hi_target:
            D_lo = Dm
        else:
            D_hi = Dm
    if D_star is None:
        # converged bracket but never landed inside (window narrower than resolvable) -> take best
        if abs(D_hi - D_lo) < 1e-6:
            Dm = 0.5 * (D_lo + D_hi); pm = ev(Dm)
            if lo_target <= pm <= hi_target:
                D_star = Dm
    if D_star is None:
        return dict(success=False, reason="bisection did not land pooled <I_phi> in the window "
                    "within %d iters" % max_iter, trace=trace)
    return dict(success=True, D_star=float(D_star), pooled_at_Dstar=float(ev(D_star)),
                flanks={"0.5Dstar": float(0.5 * D_star), "1.5Dstar": float(1.5 * D_star)},
                target_window=[lo_target, hi_target], trace=trace)


# ===========================================================================
# Aggregation + the sec-4.5 verdict.
# ===========================================================================
def _mean_sem(vals):
    v = np.array([x for x in vals if x is not None and not (isinstance(x, float) and math.isnan(x))], float)
    n = len(v)
    if n == 0:
        return float("nan"), float("nan"), 0
    mean = float(v.mean())
    sem = float(v.std(ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    return mean, sem, n


def aggregate_slice(cells_by_member, key):
    """cells_by_member: {member: [obs per seed]}.  Return {member: (mean, sem, n_conv)} over
    CONVERGED, measurable seeds for observable `key`."""
    out = {}
    for member, cells in cells_by_member.items():
        vals = [c.get(key) for c in cells if c.get("measurable") and c.get("converged")]
        out[member] = _mean_sem(vals)
    return out


def panel_delta(agg, z4_member):
    """Delta = X(z4) - max_{g!=4} X(g); sigma_Delta = SEM-combined with the argmax competitor."""
    if z4_member not in agg:
        return None
    m4, s4, n4 = agg[z4_member]
    comps = {g: agg[g] for g in agg if g != z4_member and agg[g][2] > 0 and not math.isnan(agg[g][0])}
    if not comps or math.isnan(m4):
        return None
    gmax = max(comps, key=lambda g: comps[g][0])
    mg, sg, ng = comps[gmax]
    delta = m4 - mg
    sigma = math.sqrt(s4 * s4 + sg * sg)
    return dict(z4=z4_member, z4_mean=m4, z4_sem=s4, z4_n=n4,
                top_competitor=gmax, comp_mean=mg, comp_sem=sg, comp_n=ng,
                delta=delta, sigma_delta=sigma,
                pass_3sigma=bool(delta > 3.0 * sigma), n_competitors=len(comps))


def z4_first_every_seed(cells_by_member, z4_member, key="I_phi"):
    """Per-seed paired check: z4 strictly max on `key` in EVERY seed (sec 4.5)."""
    members = list(cells_by_member.keys())
    if z4_member not in members:
        return dict(holds=False, reason="z4 member absent", n_seeds=0)
    n_seeds = min(len(cells_by_member[m]) for m in members)
    if n_seeds == 0:
        return dict(holds=False, reason="no seeds", n_seeds=0)
    wins = 0
    for s in range(n_seeds):
        vals = {}
        ok = True
        for m in members:
            c = cells_by_member[m][s]
            if not (c.get("measurable") and c.get("converged")):
                ok = False; break
            vals[m] = c.get(key)
        if not ok:
            continue
        if all(vals[z4_member] > vals[g] for g in members if g != z4_member):
            wins += 1
    return dict(holds=bool(wins == n_seeds), wins=wins, n_seeds=int(n_seeds))


def z4_strictly_first_mean(agg, z4_member):
    """[AMB-5] flip test: z4 has strict first place on the mean of `agg`."""
    if z4_member not in agg or math.isnan(agg[z4_member][0]):
        return False
    m4 = agg[z4_member][0]
    return all(m4 > agg[g][0] for g in agg if g != z4_member and not math.isnan(agg[g][0]))


def active_set_signature(agg_chat, members_z):
    """REPORTED-ONLY (A.6 forward hook): sign(dChat/dz) across competitor coordinations, from the
    verdict-point Chat means.  Never enters the verdict."""
    pairs = sorted([(z, m) for m, z in members_z.items()
                    if m in agg_chat and not math.isnan(agg_chat[m][0])], key=lambda t: t[0])
    sig = []
    for i in range(len(pairs) - 1):
        (z0, m0), (z1, m1) = pairs[i], pairs[i + 1]
        dChat = agg_chat[m1][0] - agg_chat[m0][0]
        sig.append(dict(z_from=z0, z_to=z1, dChat=dChat,
                        sign=(1 if dChat > 0 else (-1 if dChat < 0 else 0))))
    return sig


# ===========================================================================
# Full grid orchestration.
# ===========================================================================
NOISE_TAGS = ["Dstar", "0.5Dstar", "1.5Dstar"]

def run_full_grid(out_dir, coords, seeds, steps, r, n_snap, bisect_seeds,
                  bisect_tier, bisect_leg, smoke=False, verbose=True):
    os.makedirs(out_dir, exist_ok=True)
    assert_frozen_dynamics_equivalence()

    # ---- 1) geometry-blind D* bisection (cached in bisection_result.json) ----
    bpath = os.path.join(out_dir, "bisection_result.json")
    if os.path.exists(bpath):
        with open(bpath) as f:
            bis = json.load(f)
        if verbose:
            print(f"[resume] D* from {bpath}: D*={bis.get('D_star')}")
    else:
        if verbose:
            print(f"[bisect] geometry-blind pooled-I_phi bisection: leg={bisect_leg} tier={bisect_tier} "
                  f"seeds={bisect_seeds} target [0.65,0.75] ...")
        bis = bisect_Dstar(out_dir, coords, bisect_tier, bisect_leg, bisect_seeds, steps, r, n_snap,
                           smoke=smoke)
        with open(bpath, "w") as f:
            json.dump(_san(bis), f, indent=2)
    if not bis.get("success"):
        return finalize(out_dir, coords, bis, None, verbose=verbose)

    D_star = bis["D_star"]
    D_by_tag = {"Dstar": D_star, "0.5Dstar": 0.5 * D_star, "1.5Dstar": 1.5 * D_star}
    if verbose:
        print(f"[bisect] D*={D_star:.5f} (pooled I_phi={bis.get('pooled_at_Dstar'):.4f}); "
              f"flanks {D_by_tag['0.5Dstar']:.5f}/{D_by_tag['1.5Dstar']:.5f}")

    # ---- 2) full frozen grid: 8 members x 3 legs x 3 noise x 2 tiers x seeds ----
    tiers = ("tier1", "tier2")
    total = len(NOISE_TAGS) * len(LEGS) * len(tiers) * seeds * sum(len(v) for v in PANEL_MEMBERS.values())
    done = 0
    grid = {}  # (panel,member,leg,noise_tag,tier) -> [obs per seed]
    for panel in ("P1", "P2"):
        for member, _z in PANEL_MEMBERS[panel]:
            for tier in tiers:
                real = realize(panel, member, tier, coords, smoke=smoke)
                for leg in LEGS:
                    for tag in NOISE_TAGS:
                        D = D_by_tag[tag]
                        cells = []
                        for s in range(seeds):
                            obs = load_or_run_cell(out_dir, real, panel, member, leg, D, tag,
                                                   tier, s, steps, r, n_snap)
                            cells.append(obs); done += 1
                        grid[(panel, member, leg, tag, tier)] = cells
                        if verbose:
                            print(f"  [{done:5d}/{total}] {panel}/{member} {leg} {tag} {tier} "
                                  f"(N={real['N']} meas={real['meta'].get('n_interior', real['N'])})")
    return finalize(out_dir, coords, bis, grid, verbose=verbose)


def finalize(out_dir, coords, bis, grid, verbose=True):
    """Apply the sec-4.5 verdict VERBATIM and write z4_verdict_grid_result.json."""
    result = dict(
        frozen=dict(tau_PLM=TAU_PLM, tau_PAS=TAU_PAS, beta_npd=BETA_NPD, K_BKT=K_BKT,
                    B_fb="signed-gap 1-lambda2(P) uniform", secondary="Chat=<I_phi*rho> no /N",
                    time_average="final-25% window (AMB-1); dynamics bit-identical to frozen engine"),
        prereg="KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md sec 4.4-4.5 (+ A.1-A.7)",
        bisection=bis,
    )
    if not bis.get("success") or grid is None:
        result["verdict"] = "AMBIGUOUS"
        result["verdict_reason"] = ("pooled-criterion bisection failure (sec 4.5): "
                                    + str(bis.get("reason", "no grid")))
        _write_result(out_dir, result)
        if verbose:
            print("\nVERDICT: AMBIGUOUS --", result["verdict_reason"])
        return result

    panels_out = {}
    panel_pass = {}
    panel_fail = {}
    for panel in ("P1", "P2"):
        z4 = Z4_MEMBER[panel]
        members_z = {m: z for m, z in PANEL_MEMBERS[panel]}
        # --- verdict slice: leg1 / Dstar / tier2 ---
        cbm = {m: grid[(panel, m, "leg1", "Dstar", "tier2")] for m, _z in PANEL_MEMBERS[panel]}
        # measurable-competitor count (sec 4.5 AMBIGUOUS: P2 pathology < 3 competitors)
        measurable = [m for m in cbm if any(c.get("measurable") and c.get("converged") for c in cbm[m])]
        n_meas_comp = len([m for m in measurable if m != z4])
        agg_iphi = aggregate_slice(cbm, "I_phi")
        agg_chat = aggregate_slice(cbm, "C_hat")
        d_pri = panel_delta(agg_iphi, z4)
        d_sec = panel_delta(agg_chat, z4)
        first = z4_first_every_seed(cbm, z4, key="I_phi")

        # --- flip tests [AMB-5]: flanks (leg1) + leg2 (Dstar), tier2, primary strict-first ---
        flank_lo = z4_strictly_first_mean(
            aggregate_slice({m: grid[(panel, m, "leg1", "0.5Dstar", "tier2")] for m in cbm}, "I_phi"), z4)
        flank_hi = z4_strictly_first_mean(
            aggregate_slice({m: grid[(panel, m, "leg1", "1.5Dstar", "tier2")] for m in cbm}, "I_phi"), z4)
        leg2_first = z4_strictly_first_mean(
            aggregate_slice({m: grid[(panel, m, "leg2", "Dstar", "tier2")] for m in cbm}, "I_phi"), z4)
        no_flank_flip = bool(flank_lo and flank_hi)
        no_leg_flip = bool(leg2_first)

        # --- tier-1 consistency (reported) ---
        agg_iphi_t1 = aggregate_slice({m: grid[(panel, m, "leg1", "Dstar", "tier1")] for m in cbm}, "I_phi")
        tier1_first = z4_strictly_first_mean(agg_iphi_t1, z4)

        pri_ok = bool(d_pri and d_pri["pass_3sigma"])
        sec_ok = bool(d_sec and d_sec["pass_3sigma"])
        # --- three-way panel status (sec 4.5), conservative precedence ---
        #  1) pathology (d_pri uncomputable, or < 3 measurable competitors) => AMBIGUOUS
        #     (sec 4.5 lists "<3 measurable competitors" under AMBIGUOUS; a pathological panel
        #      cannot deliver a clean FAIL either -- the conservative routing).
        #  2) else, tie-or-better on the PRIMARY (Delta<=3sigma) => FAIL.
        #  3) else, all PASS conditions met => PASS.
        #  4) else (secondary disagreement / not-first-every-seed / flank or leg flip) => AMBIGUOUS.
        if (d_pri is None) or (n_meas_comp < 3):
            status = "AMBIGUOUS"
            status_reason = ("pathology: %d measurable competitors (<3)" % n_meas_comp
                             if d_pri is not None else "primary delta uncomputable (no measurable slice)")
        elif not d_pri["pass_3sigma"]:
            status = "FAIL"
            status_reason = ("some g!=4 (%s) ties-or-better z=4 within 3*sigma on the PRIMARY"
                             % d_pri["top_competitor"])
        elif pri_ok and sec_ok and first["holds"] and no_flank_flip and no_leg_flip:
            status = "PASS"
            status_reason = "Delta>3sigma on I_phi AND Chat; z4 first every seed; no leg/flank flip"
        else:
            status = "AMBIGUOUS"
            if not sec_ok:
                status_reason = "secondary Chat not >3sigma (primary/secondary disagreement)"
            elif not first["holds"]:
                status_reason = "z4 not first in every seed on the primary"
            elif not no_flank_flip:
                status_reason = "flank flip (z4 lost strict-first at 0.5D* or 1.5D*)"
            elif not no_leg_flip:
                status_reason = "leg-2 flip (z4 lost strict-first under matched-budget)"
            else:
                status_reason = "not all PASS conditions met"
        panel_pass[panel] = (status == "PASS")
        panel_fail[panel] = (status == "FAIL")

        panels_out[panel] = dict(
            z4_member=z4, n_measurable_competitors=n_meas_comp,
            primary_delta=d_pri, secondary_delta=d_sec,
            z4_first_every_seed=first,
            flip_checks=dict(flank_0p5_first=flank_lo, flank_1p5_first=flank_hi,
                             leg2_first=leg2_first, no_flank_flip=no_flank_flip, no_leg_flip=no_leg_flip),
            tier1_consistency=dict(z4_first_mean=tier1_first),
            panel_status=status, panel_status_reason=status_reason,
            panel_pass=(status == "PASS"), panel_fail=(status == "FAIL"),
            # reported-only:
            active_set_signature_dChat_dz=active_set_signature(agg_chat, members_z),
            diagnostic_columns={m: dict(
                K_bulk=grid[(panel, m, "leg1", "Dstar", "tier2")][0].get("K_bulk"),
                SCHA_screening=grid[(panel, m, "leg1", "Dstar", "tier2")][0].get("R0_K_bulk_scha_screening"),
                z=members_z[m],
                mean_NPD=aggregate_slice(cbm, "NPD")[m][0],
                mean_I_phi=agg_iphi[m][0], mean_C_hat=agg_chat[m][0]) for m in cbm},
            leg3_free_CLR_reported={m: dict(
                mean_I_phi=aggregate_slice({m: grid[(panel, m, "leg3", "Dstar", "tier2")]}, "I_phi")[m][0],
                mean_mean_K_alive=aggregate_slice({m: grid[(panel, m, "leg3", "Dstar", "tier2")]}, "mean_K_alive")[m][0],
                conv_frac=float(np.mean([1.0 if c.get("converged") else 0.0
                                         for c in grid[(panel, m, "leg3", "Dstar", "tier2")]]))) for m in cbm},
        )

    # ---- overall verdict (sec 4.5). FAIL on EITHER panel wins; PASS needs BOTH. ----
    statuses = {p: panels_out[p]["panel_status"] for p in ("P1", "P2")}
    if any(statuses[p] == "FAIL" for p in ("P1", "P2")):
        verdict = "FAIL"
        reason = ("z=4 ties-or-better refuted on "
                  + ", ".join(f"{p} ({panels_out[p]['panel_status_reason']})"
                              for p in ("P1", "P2") if statuses[p] == "FAIL")
                  + " -- Conjecture S local form refuted as posed (sec 4.5 falsifier).")
    elif all(statuses[p] == "PASS" for p in ("P1", "P2")):
        verdict = "PASS (diamond-first)"
        reason = ("Delta>3sigma on I_phi AND Chat, z=4 first every seed, no leg/flank flip, BOTH "
                  "panels (sec 4.5). DECISIVE blind weight = the un-leaked SECONDARY Chat(D*) [A.4b].")
    else:
        verdict = "AMBIGUOUS"
        bits = [f"{p}: {panels_out[p]['panel_status_reason']}"
                for p in ("P1", "P2") if statuses[p] == "AMBIGUOUS"]
        if statuses["P1"] != statuses["P2"]:
            bits.append(f"panel disagreement (P1={statuses['P1']}, P2={statuses['P2']})")
        reason = "; ".join(bits) if bits else "conditions not all met"

    result["panels"] = panels_out
    result["verdict"] = verdict
    result["verdict_reason"] = reason
    result["decisive_evidence_A4b"] = {
        p: dict(secondary_Chat_delta=(panels_out[p]["secondary_delta"] or {}).get("delta"),
                secondary_Chat_sigma=(panels_out[p]["secondary_delta"] or {}).get("sigma_delta"),
                secondary_pass_3sigma=(panels_out[p]["secondary_delta"] or {}).get("pass_3sigma"))
        for p in ("P1", "P2")}
    _write_result(out_dir, result)
    if verbose:
        print("\n" + "=" * 88)
        for p in ("P1", "P2"):
            po = panels_out[p]
            dp = po["primary_delta"]; ds = po["secondary_delta"]
            print(f"[{p}] z4={po['z4_member']}  status={po['panel_status']}  "
                  f"PRIMARY Delta/sig={_fmt(dp)}  SECONDARY(decisive) Delta/sig={_fmt(ds)}  "
                  f"first_every_seed={po['z4_first_every_seed']['holds']}  "
                  f"no_flank_flip={po['flip_checks']['no_flank_flip']} no_leg_flip={po['flip_checks']['no_leg_flip']}  "
                  f"n_comp={po['n_measurable_competitors']}  ({po['panel_status_reason']})")
        print("=" * 88)
        print(f"VERDICT: {verdict}\n  {reason}")
    return result


def _fmt(d):
    if not d:
        return "n/a"
    return f"{d['delta']:.4e}/{d['sigma_delta']:.2e} (>3s={d['pass_3sigma']}, top={d['top_competitor']})"


def _write_result(out_dir, result):
    with open(os.path.join(out_dir, "z4_verdict_grid_result.json"), "w") as f:
        json.dump(_san(result), f, indent=2)


# ===========================================================================
# Timing helper (measure ONE tier-2 leg-1 verdict cell -> runtime projection).
# ===========================================================================
def time_one_cell(coords, steps, r, n_snap, panel="P1", member="diamond", tier="tier2", D=0.9):
    assert_frozen_dynamics_equivalence()
    real = realize(panel, member, tier, coords, smoke=False)
    t0 = time.time()
    obs = run_cell(real, "leg1", D, tier, 0, steps, r, n_snap)
    dt = time.time() - t0
    return dt, real, obs


# ===========================================================================
def main():
    ap = argparse.ArgumentParser(description="z=4 keystone verdict-grid orchestration driver "
                                             "(wraps the frozen z4_capital_cert engine; prereg sec 4.4-4.5).")
    ap.add_argument("--out-dir", default=os.path.join(HERE, "verdict_grid_run"))
    ap.add_argument("--seeds", type=int, default=16, help="verdict seeds (sec 4.4 = 16)")
    ap.add_argument("--steps", type=int, default=20000, help="CLR steps (sec 4.4 = 20000)")
    ap.add_argument("--r", type=float, default=6.0, help="CLR range (sec 4.4 = 6)")
    ap.add_argument("--n-snap", type=int, default=20, dest="n_snap",
                    help="[AMB-1] snapshots averaged over the final-25%% window (estimator, not a protocol dial)")
    ap.add_argument("--bisect-seeds", type=int, default=4, dest="bisect_seeds",
                    help="[AMB-3] seeds for the geometry-blind pooled D* bisection")
    ap.add_argument("--bisect-tier", default="tier2", dest="bisect_tier", choices=["tier1", "tier2"],
                    help="[AMB-2] tier for D* bisection (default = verdict tier)")
    ap.add_argument("--bisect-leg", default="leg1", dest="bisect_leg", choices=["leg1", "leg2", "leg3"],
                    help="[AMB-2] leg for D* bisection (default = verdict leg)")
    ap.add_argument("--smoke", action="store_true", help="tiny end-to-end pipeline proof")
    ap.add_argument("--time-one-cell", action="store_true", dest="time_one_cell",
                    help="measure wall-time of one tier-2 leg-1 verdict cell and print a grid projection")
    args = ap.parse_args()

    coords = load_coords()

    if args.time_one_cell:
        dt, real, obs = time_one_cell(coords, args.steps, args.r, args.n_snap)
        n_cells = len(NOISE_TAGS) * len(LEGS) * 2 * args.seeds * 8   # 3*3*2*16*8
        print(f"one tier-2 leg-1 cell (N={real['N']}, steps={args.steps}, n_snap={args.n_snap}): "
              f"{dt:.2f}s  -> I_phi={obs.get('I_phi'):.4f} NPD={obs.get('NPD'):.2f} "
              f"Chat={obs.get('C_hat'):.4f}")
        print(f"full grid cells = 8 members x 3 legs x 3 noise x 2 tiers x {args.seeds} seeds = {n_cells}")
        print(f"single-core projection (upper bound; tier-1 cells are cheaper): "
              f"{n_cells * dt / 3600.0:.2f} CPU-hours")
        return

    if args.smoke:
        print("=" * 88)
        print("z4_verdict_grid --smoke : tiny end-to-end pipeline proof (NOT a result)")
        print("=" * 88)
        out_dir = os.path.join(HERE, "verdict_grid_smoke")
        # tiny frozen-shaped grid. steps=520 (> the frozen 500-step convergence-check interval, so
        # the static-K convergence flag actually fires and the delta/verdict math is exercised).
        run_full_grid(out_dir, coords, seeds=3, steps=520, r=args.r, n_snap=3,
                      bisect_seeds=2, bisect_tier="tier1", bisect_leg="leg1", smoke=True, verbose=True)
        print(f"\n[smoke] artifacts under {out_dir}/ (cells/, bisect/, bisection_result.json, "
              f"z4_verdict_grid_result.json)")
        return

    # FULL frozen verdict grid (the ORCHESTRATOR fires this).
    print("=" * 88)
    print("z4_verdict_grid : FULL FROZEN VERDICT GRID (prereg sec 4.4-4.5).  This is the keystone run.")
    print("=" * 88)
    run_full_grid(args.out_dir, coords, seeds=args.seeds, steps=args.steps, r=args.r,
                  n_snap=args.n_snap, bisect_seeds=args.bisect_seeds,
                  bisect_tier=args.bisect_tier, bisect_leg=args.bisect_leg, verbose=True)


if __name__ == "__main__":
    main()
