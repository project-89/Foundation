#!/usr/bin/env python3
"""
z4_capital_cert.py  —  EXPLORATORY DIAGNOSTIC (not yet a locked foundation cert).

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

def R0(K):
    """von Mises order parameter R0(K)=I1(K)/I0(K) (paper convention)."""
    return i1(K) / i0(K)

# ---------------------------------------------------------------------------
# Lattice construction (periodic, minimum-image nearest-neighbor bonds)
# ---------------------------------------------------------------------------
MOTIFS = {
    # kind: (fractional motif coords in a cubic cell a=1, NN distance, expected z)
    "sc":      (np.array([[0, 0, 0]], float), 1.0, 6),
    "bcc":     (np.array([[0, 0, 0], [0.5, 0.5, 0.5]], float), np.sqrt(3) / 2, 8),
    "diamond": (np.array([[0, 0, 0], [0.25, 0.25, 0.25],
                          [0.0, 0.5, 0.5], [0.25, 0.75, 0.75],
                          [0.5, 0.0, 0.5], [0.75, 0.25, 0.75],
                          [0.5, 0.5, 0.0], [0.75, 0.75, 0.25]], float),
                np.sqrt(3) / 4, 4),
}

def build_lattice(kind, L):
    motif, nn, z_exp = MOTIFS[kind]
    cells = np.array([[ix, iy, iz] for ix in range(L) for iy in range(L) for iz in range(L)], float)
    pos = (cells[:, None, :] + motif[None, :, :]).reshape(-1, 3)  # (N,3)
    N = pos.shape[0]
    box = float(L)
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

def measure(theta, Kbond, src, dst, N):
    Kmat = np.zeros((N, N)); adj = np.zeros((N, N), bool)
    Kmat[src, dst] = Kbond; Kmat[dst, src] = Kbond
    adj[src, dst] = True; adj[dst, src] = True
    a = np.ones(N)
    Iphi = compute_I_phase(theta, a)
    Nact = compute_N_active(a)
    Kbar = compute_K_bar(Kmat, a, adj)
    Bfb = compute_B_fb(Kmat, adj, a)
    NPD, _ = compute_NPD_canon(theta, a, adj)
    rho = compute_rho(Nact, Kbar, Bfb, NPD)
    C = compute_coherence_capital(Iphi, rho)
    alive = Kbond > 0.1
    return dict(I_phi=Iphi, N_active=Nact, K_bar=Kbar, B_fb=Bfb, NPD=int(NPD),
                rho=rho, C=C, C_per_site=C / N, N=N,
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
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "z4_capital_result.json"))
    args = ap.parse_args()

    # L chosen so N is comparable across lattices (~216-250)
    lattices = [("diamond", 3), ("sc", 6), ("bcc", 5)]
    results = {}
    print(f"# z4_capital diagnostic | seeds={args.seeds} steps={args.steps} "
          f"noise={args.noise} r={args.r}\n")
    for kind, L in lattices:
        pos, src, dst, N, z_exp, zbar = build_lattice(kind, L)
        assert abs(zbar - z_exp) < 1e-6, f"{kind}: mean degree {zbar} != z={z_exp}"
        runs = []
        for s in range(args.seeds):
            theta, K, conv = run_dynamics(src, dst, N, r=args.r, n_steps=args.steps,
                                          noise=args.noise, seed=s)
            runs.append(measure(theta, K, src, dst, N))
        results[kind] = dict(z=z_exp, N=N, n_bonds=int(len(src)),
                             **{k: agg(runs, k) for k in
                                ("I_phi", "K_bar", "B_fb", "NPD", "rho", "C",
                                 "C_per_site", "mean_K_alive", "frac_alive")})
        m = results[kind]
        print(f"{kind:8s} z={z_exp} N={N:4d}  I_phi={m['I_phi'][0]:.4f}  "
              f"B_fb={m['B_fb'][0]:.4f}  NPD={m['NPD'][0]:.2f}  "
              f"rho={m['rho'][0]:.2f}  C={m['C'][0]:.3f}  C/N={m['C_per_site'][0]:.5f}")

    # ---- pre-committed verdict ----
    order_iphi = sorted(results, key=lambda k: results[k]["I_phi"][0])      # ascending
    order_cps  = sorted(results, key=lambda k: results[k]["C_per_site"][0])  # ascending
    iphi_rank = {k: i for i, k in enumerate(order_iphi)}    # 0 = lowest
    cps_rank  = {k: i for i, k in enumerate(order_cps)}
    dia_iphi_last = iphi_rank["diamond"] == 0
    dia_cps_first = cps_rank["diamond"] == len(results) - 1
    reversal = dia_iphi_last and dia_cps_first
    # Degeneracy guard: if rho/C collapsed to ~0 for all lattices, NO capital ranking is meaningful
    # (sorting equal zeros yields a spurious order). This is the bipartite-B_fb degeneracy.
    cps_max = max(results[k]["C_per_site"][0] for k in results)
    bfb_max = max(results[k]["B_fb"][0] for k in results)
    degenerate = cps_max < 1e-9
    print("\n# raw I_phi ranking (low->high):   ", " < ".join(order_iphi))
    print("# per-site C ranking (low->high):   ", " < ".join(order_cps),
          "  <-- IGNORE if degenerate" if degenerate else "")
    if degenerate:
        reversal = False
        verdict = (f"DEGENERATE / EXPERIMENT BLOCKED: rho=C~0 for ALL lattices (max C/N={cps_max:.2e}, "
                   f"max B_fb={bfb_max:.2e}). Cause: B_fb=1-mu_2 vanishes on BIPARTITE graphs (the "
                   "random walk's -1 eigenvalue gives mu_2=1 => B_fb=0), and the whole candidate set is "
                   "bipartite (Dirac requirement); NPD=0 additionally because full sync leaves no nested "
                   "PLM structure. The full-capital comparison CANNOT run until (a) B_fb is redefined to "
                   "not vanish on bipartite Dirac lattices (e.g. lazy walk P=(I+D^-1 W)/2, or SLEM "
                   "excluding the -1 mode) AND (b) the regime yields partial order (NPD>0). Only the raw "
                   "I_phi ranking above is a valid signal from this run.")
    elif reversal:
        verdict = "REVERSAL: diamond LAST on raw I_phi but FIRST on per-site capital — the complexity-bearing rho reverses the trap (supports native-capital selecting z=4)."
    elif dia_cps_first:
        verdict = "PARTIAL: diamond #1 on per-site capital, but did NOT rank last on raw I_phi here (regime differs from LT-82 MC) — capital still favors diamond."
    elif dia_iphi_last:
        verdict = "NO-REVERSAL: diamond stays disfavored under per-site capital too — complexity terms (B_fb,NPD) do NOT overturn the I_phi trap on this set/regime; native-capital-maximization does NOT select z=4 here."
    else:
        verdict = "INCONCLUSIVE on this set/regime."
    print("\nVERDICT:", verdict)
    print("(Diagnostic on the realizable antipodal control set; the spine non-antipodal set is a separate realizability problem. Single regime/size — not yet multi-seed-FSS or normalization-swept.)")

    out = dict(params=vars(args), lattices=results,
               order_I_phi_low_to_high=order_iphi, order_C_per_site_low_to_high=order_cps,
               reversal=bool(reversal), verdict=verdict)
    with open(args.out, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {args.out}")

if __name__ == "__main__":
    main()
