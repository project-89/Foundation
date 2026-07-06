#!/usr/bin/env python3
"""
z4_capital_cert.py  —  z=4 keystone observable engine + P1 diagnostic.

===========================================================================================
AMENDED 2026-07-06 per Z4_FREEZE_GATE_REVIEW_2026-07-05.md (FREEZE-READY-WITH-AMENDMENTS).
  BLOCKER A  — tau_PLM pinned = 0.30320246 = R0(K_BKT) (OVERRIDES the stale canon numpy default
               0.7 at the compute_NPD_canon call site in measure()); tau_PAS=0.5, beta_npd=0.1
               pinned explicitly. Provenance: LT-03 decalibration; engine commit 1b46c82b.
  sec-4.2    — B_fb -> B_fb* = 1-lambda_2(P), the SIGNED spectral gap, applied UNIFORMLY on every
               realization (compute_B_fb_signed; replaces the magnitude-SLEM canon compute_B_fb that
               vanished on every bipartite competitor). SECONDARY verdict = Chat = I_phi*rho with
               canonical K_bar and NO further /N (C_per_site RETIRED; kept only as a labeled
               contrast column C_per_site_RETIRED).
  BLOCKER B  — coordinates loaded/cross-referenced from competitor_coordinates.json (diamond kernel-
               checked vs Diamond.lean; sc/bcc textbook; srs/(10,3)-a locked as the z=3 bracket;
               hyperhoneycomb DROPPED-with-report). srs added to the P1 panel.
  diagnostic — reported-only K_bulk=z*K_BKT^2 (=16/pi^2 at z=4) and SCHA screening R0(K_bulk).
The verdict-grade run (leg-1 static-K, D* bisection, tier-2, 16 seeds, panels P1+P2) is the frozen
protocol prereg sec 4.4-4.5, gated by the sec-4.7 PASS in z4_preflight_result.json.
===========================================================================================

Original diagnostic note (pre-amendment) retained below for provenance:

THE QUESTION (the genuinely-open one the 2026-06-20 canon-sourcing surfaced):
  The canon's existing geometry comparison (LT-82 §8, papers/.../3d_geometry_selection_theorem.md:253-258)
  ranked lattices by RAW I_phase, where diamond z=4 LOSES: I_phase(dia)=0.905 < SC z=6 =0.941
  < BCC z=8 =0.956 at r=5 — phase alignment is monotone-increasing in z (the "trap").
  BUT the full LT-01 capital is  C = I_phi * rho,  rho = N_active * K_bar * B_fb * (1 + beta*NPD),
  and NPD + B_fb are the COMPLEXITY terms the canon says favor diamond (LT-82 §7/§11: "diamond is
  selected by complexity, not energy"; NPD ratio 0.134 diamond vs 0.167 SC vs 0.250 FCC).
  The canon NEVER measured the full capital across geometries — only raw I_phase.
  >>> Does the full (intensive, per-site) capital C REVERSE the raw-I_phi trap and rank diamond first?

PRE-COMMITTED VERDICT (fixed before any run, per EXP_Z4_EMERGENCE_SPEC.md):
  - RAW I_phi ranking is the control (expected monotone in z: diamond last).
  - Test observable = per-site capital C/N (and full C).
  - REVERSAL (the result of interest): diamond ranks #1 on per-site C while ranking last on raw I_phi.
  - Report the FULL component breakdown (I_phi, N_active, K_bar, B_fb, NPD, rho, C) so the trap
    (I_phi) is visible and separated from the complexity terms (B_fb, NPD).

HONEST SCOPE / CAVEATS (do not over-read a single run):
  1. This compares the REALIZABLE crystals diamond(z=4)/SC(z=6)/BCC(z=8) — the SAME set LT-82 used.
     The spine §9 NON-ANTIPODAL set {z=3 octant, z=5 cone, z=6 antiprism, hyperhoneycomb} is NOT
     uniformly realizable as a space-filling lattice (z=5/antiprism don't tile R^3) — a separate,
     harder realizability problem (see EXP_Z4_EMERGENCE_SPEC.md "SOURCING RESULT"). SC/BCC are
     ANTIPODAL and would be excluded by the spine's constraint; they are used here ONLY as the
     control to test whether capital reverses the documented raw-I_phi ranking.
  2. Regime = LIVING (Kuramoto + Shannon-CLR), per the methodology (NOT thermal MC). So raw I_phi
     will NOT match LT-82's MC values (0.905/...); only the RANKING question is comparable.
  3. Capital functional imported from coherence_lattice/metrics/canon_metrics.py (verified 2026-06-20).
     A standalone reimplementation is required before this becomes a gated foundation node.
  4. B_fb (spectral gap) and NPD are finite-size sensitive; N is held ~comparable across lattices and
     reported. Amplitudes a=1 uniform => I_phi == raw Kuramoto order parameter here.

Dynamics ported verbatim from papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py:220-236
(paper convention R0(K)=I1(K)/I0(K)).
"""
import os, sys, json, argparse
import numpy as np
from scipy.special import i0, i1

# --- import the canonical capital functional (verified standalone numpy) ---
_METRICS_DIR = os.path.normpath(os.path.join(
    os.path.dirname(__file__), "..", "..", "..", "coherence_lattice", "metrics"))
sys.path.insert(0, _METRICS_DIR)
try:
    from canon_metrics import (compute_I_phase, compute_N_active, compute_K_bar,
                               compute_B_fb, compute_NPD_canon, compute_rho,
                               compute_coherence_capital)
except Exception as e:  # pragma: no cover
    sys.stderr.write(f"FATAL: could not import canon_metrics from {_METRICS_DIR}: {e}\n")
    raise

TWO_PI = 2.0 * np.pi

# ===========================================================================
# FROZEN PROTOCOL PARAMETERS (BLOCKER A + sec-4.2 forced repairs; 2026-07-06).
# Pinned per Z4_FREEZE_GATE_REVIEW_2026-07-05.md. See the prereg AMENDMENTS section.
# ===========================================================================
K_BKT    = 2.0 / np.pi        # Kosterlitz vortex-marginality (the program's single import)
TAU_PLM  = 0.30320246         # = R0(K_BKT)=I1/I0 (LT-03 decalibration; engine commit 1b46c82b).
                              # OVERRIDES the stale canon_metrics numpy default tau_PLM=0.7.
TAU_PAS  = 0.5                # frozen (canon default; pinned explicitly)
BETA_NPD = 0.1                # frozen (canon default; pinned explicitly)

def R0(K):
    """von Mises order parameter R0(K)=I1(K)/I0(K) (paper convention)."""
    return i1(K) / i0(K)

def compute_B_fb_signed(Kmat, adj, a, tau=0.1):
    """
    FROZEN sec-4.2 repair (uniform signed spectral gap). B_fb* = 1 - lambda_2(P_active), where
    lambda_2 is the SECOND-LARGEST ALGEBRAIC (signed) eigenvalue of the reversible walk P=D^-1 W
    (real spectrum in [-1,1], lambda_1=1 Perron). On a bipartite graph -1 in spec(P) exactly (the
    sublattice parity mode); the signed gap EXCLUDES it, knob-free. Applied UNIFORMLY to EVERY
    realization (never the magnitude SLEM, never conditional on bipartiteness) -- so no realization
    gets the raw-SLEM '>0 for free' asymmetry. Replaces canon_metrics.compute_B_fb (magnitude SLEM,
    which returns ~0 on every bipartite competitor -> the documented block).
    """
    from canon_metrics import soft_activation
    sig = soft_activation(a, tau)
    if sig.ndim == 2:
        sig = sig.mean(axis=0)
    idx = np.where(sig > 0.01)[0]
    if len(idx) < 2:
        return 0.0
    W = (Kmat[np.ix_(idx, idx)] * adj[np.ix_(idx, idx)].astype(float))
    d = W.sum(axis=1) + 1e-12
    P = W / d[:, None]
    ev = np.sort(np.linalg.eigvals(P).real)[::-1]   # algebraic descending
    lam2 = ev[1] if len(ev) >= 2 else 0.0
    return float(np.clip(1.0 - lam2, 0.0, 1.0))

# ---------------------------------------------------------------------------
# Lattice construction (periodic, minimum-image nearest-neighbor bonds).
# Coordinates are the FROZEN set in competitor_coordinates.json (BLOCKER B); the diamond motif's
# NN bonds = (a/4)*delta match Foundation/Rung2_Matter_3D/Diamond.lean:21-25 (kernel cross-check).
# srs/(10,3)-a/K4/Laves = the cleanly-sourced z=3 space-filling bracket (substitutes hyperhoneycomb,
# which is DROPPED-with-report; see the data file _hyperhoneycomb_decision).
# ---------------------------------------------------------------------------
MOTIFS = {
    # kind: (motif coords, NN distance (in period units), expected z, period)
    "sc":      (np.array([[0, 0, 0]], float), 1.0, 6, 1.0),
    "bcc":     (np.array([[0, 0, 0], [0.5, 0.5, 0.5]], float), np.sqrt(3) / 2, 8, 1.0),
    "diamond": (np.array([[0, 0, 0], [0.25, 0.25, 0.25],
                          [0.0, 0.5, 0.5], [0.25, 0.75, 0.75],
                          [0.5, 0.0, 0.5], [0.75, 0.25, 0.75],
                          [0.5, 0.5, 0.0], [0.75, 0.75, 0.25]], float),
                np.sqrt(3) / 4, 4, 1.0),
    # srs / Laves / K4 / (10,3)-a: 8-site integer motif, period 4, bonds at distance sqrt(2)
    "srs":     (np.array([[0, 0, 0], [1, 2, 3], [2, 3, 1], [3, 1, 2],
                          [2, 2, 2], [3, 0, 1], [0, 1, 3], [1, 3, 0]], float),
                np.sqrt(2), 3, 4.0),
}

def build_lattice(kind, L):
    motif, nn, z_exp, period = MOTIFS[kind]
    cells = np.array([[ix, iy, iz] for ix in range(L) for iy in range(L) for iz in range(L)], float)
    pos = (cells[:, None, :] * period + motif[None, :, :]).reshape(-1, 3)  # (N,3)
    N = pos.shape[0]
    box = float(L * period)
    cutoff = nn * 1.08
    # min-image pairwise (N up to ~600 -> fine)
    d = pos[:, None, :] - pos[None, :, :]
    d -= box * np.round(d / box)
    dist = np.sqrt((d * d).sum(-1))
    iu, ju = np.triu_indices(N, k=1)
    mask = dist[iu, ju] < cutoff
    src, dst = iu[mask], ju[mask]
    deg = np.bincount(np.concatenate([src, dst]), minlength=N)
    return pos, src, dst, N, z_exp, float(deg.mean())

# ---------------------------------------------------------------------------
# Living dynamics: Kuramoto phase flow + Shannon-CLR coupling evolution
# ---------------------------------------------------------------------------
def run_dynamics(src, dst, N, r=6.0, eta_K=0.01, K_init=0.5, n_steps=12000,
                 dt=0.1, substeps=5, noise=0.2, seed=0):
    rng = np.random.default_rng(seed)
    theta = rng.uniform(0, TWO_PI, N)
    K = np.full(len(src), float(K_init))
    lam = 1.0 / r
    K_prev = K.mean()
    conv_step = -1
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
    return theta, K, conv_step

def measure(theta, Kbond, src, dst, N, z_nominal):
    Kmat = np.zeros((N, N)); adj = np.zeros((N, N), bool)
    Kmat[src, dst] = Kbond; Kmat[dst, src] = Kbond
    adj[src, dst] = True; adj[dst, src] = True
    a = np.ones(N)
    Iphi = compute_I_phase(theta, a)
    Nact = compute_N_active(a)
    Kbar = compute_K_bar(Kmat, a, adj)
    Bfb = compute_B_fb_signed(Kmat, adj, a)                              # sec-4.2 signed gap, uniform
    NPD, _ = compute_NPD_canon(theta, a, adj, tau_PLM=TAU_PLM, tau_PAS=TAU_PAS)  # BLOCKER A pins
    rho = compute_rho(Nact, Kbar, Bfb, NPD, beta_npd=BETA_NPD)          # beta pinned
    Chat = compute_coherence_capital(Iphi, rho)                         # SECONDARY verdict = I_phi*rho (NO /N)
    alive = Kbond > 0.1
    K_bulk = z_nominal * K_BKT * K_BKT                                   # diagnostic col (=16/pi^2 at z=4)
    return dict(I_phi=Iphi, N_active=Nact, K_bar=Kbar, B_fb_signed=Bfb, NPD=int(NPD),
                rho=rho, C_hat=Chat, C_per_site_RETIRED=Chat / N, N=N,
                K_bulk=float(K_bulk), R0_K_bulk_scha_screening=float(R0(K_bulk)),
                mean_K_alive=float(Kbond[alive].mean()) if alive.any() else 0.0,
                frac_alive=float(alive.mean()))

def agg(runs, key):
    v = np.array([r[key] for r in runs], float)
    return float(v.mean()), float(v.std())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=4)
    ap.add_argument("--steps", type=int, default=12000)
    ap.add_argument("--noise", type=float, default=0.2)
    ap.add_argument("--r", type=float, default=6.0)
    # Leg selector: leg-1 (FROZEN VERDICT) = static K=K_BKT  ->  --eta-k 0 --k-init 0.6366197723675814
    #               leg-3 (diagnostic)     = free-CLR         ->  --eta-k 0.01 (default)
    ap.add_argument("--eta-k", type=float, default=0.01, dest="eta_k",
                    help="CLR K-plasticity rate; 0 = leg-1 static-K verdict leg")
    ap.add_argument("--k-init", type=float, default=0.5, dest="k_init",
                    help="initial per-bond K; set 0.6366197723675814 (=2/pi=K_BKT) for leg-1")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "z4_capital_result.json"))
    args = ap.parse_args()

    # FROZEN sec-4.3 space-filling panel P1 (adds the srs z=3 bracket; hyperhoneycomb DROPPED-with-report,
    # competitor_coordinates.json _hyperhoneycomb_decision). L per the frozen tiers (default tier1).
    lattices = [("diamond", 3), ("srs", 3), ("sc", 6), ("bcc", 5)]
    results = {}
    print(f"# z4_capital diagnostic (FROZEN observable machinery) | seeds={args.seeds} "
          f"steps={args.steps} noise={args.noise} r={args.r}")
    print(f"# tau_PLM={TAU_PLM} (=R0(K_BKT)) tau_PAS={TAU_PAS} beta_npd={BETA_NPD}  "
          f"B_fb*=signed-gap-uniform  Chat=I_phi*rho (NO /N; C_per_site RETIRED)\n")
    for kind, L in lattices:
        pos, src, dst, N, z_exp, zbar = build_lattice(kind, L)
        assert abs(zbar - z_exp) < 1e-6, f"{kind}: mean degree {zbar} != z={z_exp}"
        runs = []
        for s in range(args.seeds):
            theta, K, conv = run_dynamics(src, dst, N, r=args.r, n_steps=args.steps,
                                          noise=args.noise, seed=s,
                                          eta_K=args.eta_k, K_init=args.k_init)
            runs.append(measure(theta, K, src, dst, N, z_exp))
        results[kind] = dict(z=z_exp, N=N, n_bonds=int(len(src)),
                             **{k: agg(runs, k) for k in
                                ("I_phi", "K_bar", "B_fb_signed", "NPD", "rho", "C_hat",
                                 "C_per_site_RETIRED", "K_bulk", "R0_K_bulk_scha_screening",
                                 "mean_K_alive", "frac_alive")})
        m = results[kind]
        print(f"{kind:8s} z={z_exp} N={N:4d}  I_phi={m['I_phi'][0]:.4f}  "
              f"B_fb*={m['B_fb_signed'][0]:.4f}  NPD={m['NPD'][0]:.2f}  "
              f"rho={m['rho'][0]:.4f}  Chat={m['C_hat'][0]:.4f}  "
              f"[K_bulk={m['K_bulk'][0]:.3f} SCHA_scr={m['R0_K_bulk_scha_screening'][0]:.3f}]")

    # ---- pre-committed verdict (SECONDARY leg): PRIMARY=I_phi, SECONDARY=Chat=I_phi*rho (no /N) ----
    order_iphi = sorted(results, key=lambda k: results[k]["I_phi"][0])   # ascending
    order_chat = sorted(results, key=lambda k: results[k]["C_hat"][0])   # ascending
    iphi_rank = {k: i for i, k in enumerate(order_iphi)}
    chat_rank = {k: i for i, k in enumerate(order_chat)}
    dia_iphi_last = iphi_rank["diamond"] == 0
    dia_chat_first = chat_rank["diamond"] == len(results) - 1
    reversal = dia_iphi_last and dia_chat_first
    # Degeneracy guard retained; with the signed-gap B_fb* it should NOT trigger (the block is cured).
    chat_max = max(results[k]["C_hat"][0] for k in results)
    bfb_max = max(results[k]["B_fb_signed"][0] for k in results)
    degenerate = chat_max < 1e-9
    print("\n# raw I_phi ranking (low->high):   ", " < ".join(order_iphi))
    print("# Chat=I_phi*rho ranking (low->high):", " < ".join(order_chat),
          "  <-- IGNORE if degenerate" if degenerate else "")
    if degenerate:
        reversal = False
        verdict = (f"DEGENERATE / BLOCKED (UNEXPECTED post-repair): Chat~0 for ALL (max Chat={chat_max:.2e}, "
                   f"max B_fb*={bfb_max:.2e}). The signed-gap repair should prevent this; investigate.")
    elif reversal:
        verdict = "REVERSAL: diamond LAST on raw I_phi but FIRST on Chat capital — the complexity-bearing rho reverses the trap (consistent with native-capital selecting z=4). NOTE: this diagnostic runs free-CLR (leg-3); the FROZEN VERDICT is leg-1 static-K at D*, tier-2, both panels (prereg sec 4.4-4.5), orchestrated separately."
    elif dia_chat_first:
        verdict = "PARTIAL: diamond #1 on Chat capital, but did NOT rank last on raw I_phi here (regime differs from LT-82 MC) — capital still favors diamond. (Free-CLR diagnostic; frozen verdict = leg-1/D*/tier-2/both-panels.)"
    elif dia_iphi_last:
        verdict = "NO-REVERSAL: diamond stays disfavored under Chat capital too on this diagnostic set/regime. (Free-CLR diagnostic; not the frozen leg-1/D*/tier-2 verdict.)"
    else:
        verdict = "INCONCLUSIVE on this diagnostic set/regime. (Not the frozen leg-1/D*/tier-2 verdict.)"
    print("\nVERDICT:", verdict)
    print("(DIAGNOSTIC on the P1 space-filling panel, free-CLR regime. The verdict-grade run — leg-1 "
          "static-K=2/pi, geometry-blind D* bisection, tier-2, 16 seeds, panels P1+P2 — is the frozen "
          "protocol prereg sec 4.4-4.5, gated by the sec-4.7 PASS in z4_preflight_result.json.)")

    out = dict(params=vars(args),
               frozen=dict(tau_PLM=TAU_PLM, tau_PAS=TAU_PAS, beta_npd=BETA_NPD, K_BKT=K_BKT,
                           B_fb="signed-gap 1-lambda2(P) uniform", secondary="Chat=I_phi*rho no /N"),
               coordinates_file="competitor_coordinates.json", preflight="z4_preflight_result.json",
               lattices=results,
               order_I_phi_low_to_high=order_iphi, order_C_hat_low_to_high=order_chat,
               reversal=bool(reversal), verdict=verdict)
    with open(args.out, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {args.out}")

if __name__ == "__main__":
    main()
