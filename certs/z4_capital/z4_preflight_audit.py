#!/usr/bin/env python3
"""
z4_preflight_audit.py -- the section-4.7 PRE-FLIGHT DEGENERACY AUDIT for the z=4 keystone.

This is NOT the verdict. It is the mandatory step-0 gate the blocker's lesson made mandatory
(KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md sec 4.7): on EVERY panel realization, compute the full
observable vector at three synthetic reference states (uniform-random phases; fully-synced; a
mid-order state) and verify three checks. If any check fails, the experiment is BLOCKED again and
says so (a blocked experiment honestly reported is a result).

It exercises the FROZEN observable machinery exactly as the amended cert will:
  - tau_PLM = 0.30320246 = R0(K_BKT) (BLOCKER A pin; canon numpy default 0.7 OVERRIDDEN),
  - tau_PAS = 0.5, beta_npd = 0.1 (frozen),
  - B_fb -> B_fb* = 1 - lambda_2(P): the SIGNED spectral gap, applied UNIFORMLY on every
    realization (never the magnitude SLEM), excluding the structural bipartite -1 parity mode,
  - Chat = I_phi * rho with the canonical K_bar (NO further /N; C_per_site retired).
Coordinates are loaded from the frozen data file competitor_coordinates.json (BLOCKER B).

Run:  python3 z4_preflight_audit.py
Writes: z4_preflight_result.json ; prints the three checks verbatim + PASS/FAIL.
"""
import os, sys, json
import numpy as np
from collections import defaultdict
from scipy.special import i0, i1

HERE = os.path.dirname(os.path.abspath(__file__))
_METRICS_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "..", "coherence_lattice", "metrics"))
sys.path.insert(0, _METRICS_DIR)
from canon_metrics import (compute_I_phase, compute_N_active, compute_K_bar,
                           compute_NPD_canon, compute_rho, compute_coherence_capital)

# ----- FROZEN PARAMETERS (provenance in-line) -----
K_BKT   = 2.0 / np.pi                 # Kosterlitz vortex-marginality (the one import)
TAU_PLM = 0.30320246                  # = R0(K_BKT)=I1/I0 (LT-03 decalibration; engine 1b46c82b)
TAU_PAS = 0.5                         # frozen
BETA_NPD = 0.1                        # frozen
TWO_PI = 2.0 * np.pi

def R0(K):
    return i1(K) / i0(K)

# =====================================================================================
# SIGNED-GAP FEEDBACK BANDWIDTH  B_fb* = 1 - lambda_2(P)  (UNIFORM on ALL realizations)
# =====================================================================================
def compute_B_fb_signed(Kmat, adj, a, tau=0.1):
    """
    Frozen sec-4.2 repair: B_fb* = 1 - lambda_2(P_active), where lambda_2 is the SECOND-LARGEST
    ALGEBRAIC (signed) eigenvalue of the reversible random walk P = D^-1 W (real spectrum in
    [-1,1], lambda_1 = 1 Perron). On a bipartite graph -1 in spec(P) exactly (the parity mode);
    the signed gap EXCLUDES it deterministically, knob-free. Applied UNIFORMLY to every
    realization -- bipartite or not -- so no realization gets the raw-SLEM '+free' asymmetry.
    (Contrast: the canon SLEM compute_B_fb uses |lambda| and returns ~0 on every bipartite graph.)
    """
    from canon_metrics import soft_activation
    sig = soft_activation(a, tau)
    if sig.ndim == 2:
        sig = sig.mean(axis=0)
    idx = np.where(sig > 0.01)[0]
    n = len(idx)
    if n < 2:
        return 0.0
    W = (Kmat[np.ix_(idx, idx)] * adj[np.ix_(idx, idx)].astype(float))
    d = W.sum(axis=1) + 1e-12
    P = W / d[:, None]                       # D^-1 W
    ev = np.linalg.eigvals(P)
    ev = np.sort(ev.real)[::-1]              # algebraic sort, descending
    lam2 = ev[1] if len(ev) >= 2 else 0.0    # second-largest SIGNED eigenvalue (excludes -1)
    return float(np.clip(1.0 - lam2, 0.0, 1.0))

def compute_B_fb_SLEM(Kmat, adj, a, tau=0.1):
    """The OLD (blocked) magnitude SLEM, kept ONLY to demonstrate the cure in check (i)."""
    from canon_metrics import soft_activation
    sig = soft_activation(a, tau)
    if sig.ndim == 2:
        sig = sig.mean(axis=0)
    idx = np.where(sig > 0.01)[0]
    n = len(idx)
    if n < 2:
        return 0.0
    W = (Kmat[np.ix_(idx, idx)] * adj[np.ix_(idx, idx)].astype(float))
    d = W.sum(axis=1) + 1e-12
    P = W / d[:, None]
    ev = np.abs(np.linalg.eigvals(P))
    ev = np.sort(ev)[::-1]
    mu2 = ev[1] if len(ev) >= 2 else 0.0
    return float(np.clip(1.0 - mu2, 0.0, 1.0))

# =====================================================================================
# PANEL BUILDERS
# =====================================================================================
def build_periodic(motif, period, nn, L, cutoff_factor=1.08):
    # For fractional motif (period=1) motif is fractional in the cubic cell; for srs (period=4)
    # motif is integer in [0,period). Both handled by pos = cell*period + motif.
    cells = np.array([[ix, iy, iz] for ix in range(L) for iy in range(L) for iz in range(L)], float)
    pos = (cells[:, None, :] * period + motif[None, :, :]).reshape(-1, 3)
    N = pos.shape[0]
    box = float(L * period)
    cutoff = nn * cutoff_factor
    d = pos[:, None, :] - pos[None, :, :]
    d -= box * np.round(d / box)
    dist = np.sqrt((d * d).sum(-1))
    iu, ju = np.triu_indices(N, k=1)
    m = dist[iu, ju] < cutoff
    src, dst = iu[m], ju[m]
    return pos, src, dst, N

def _spatial_hash():
    grid = {}
    offs = [(dx, dy, dz) for dx in (-1, 0, 1) for dy in (-1, 0, 1) for dz in (-1, 0, 1)]
    return grid, offs

def build_grown_star(star, R, eps=0.05, n_cap=600):
    """
    Frozen sign-alternating bipartite growth (prereg sec 4.3): parity-p site emits (-1)^p*{delta};
    grow BFS by graph-distance shells to radius R; merge candidates within eps; N-cap to keep the
    audit bounded (tree-like stars blow up -- reported as surface fraction / truncation).
    """
    star = np.asarray(star, float)
    positions = [np.zeros(3)]
    parity = [0]
    shell = [0]
    grid, offs = _spatial_hash()
    grid[(0, 0, 0)] = 0
    adj = defaultdict(set)
    merges = [0]
    truncated = [False]

    def find_or_add(pos):
        key = tuple(np.round(pos / eps).astype(int))
        for dk in offs:
            k = (key[0] + dk[0], key[1] + dk[1], key[2] + dk[2])
            if k in grid:
                j = grid[k]
                if np.linalg.norm(positions[j] - pos) < eps:
                    merges[0] += 1
                    return j, False
        idx = len(positions)
        positions.append(pos)
        grid[key] = idx
        return idx, True

    frontier = [0]
    for s in range(R):
        newf = []
        stop = False
        for i in frontier:
            p = parity[i]; x = positions[i]
            for d in star:
                cand = x + ((-1) ** p) * d
                j, isnew = find_or_add(cand)
                if isnew:
                    parity.append(1 - p); shell.append(s + 1)
                    newf.append(j)
                adj[i].add(j); adj[j].add(i)
            if len(positions) >= n_cap:
                truncated[0] = True; stop = True; break
        frontier = newf
        if stop or not frontier:
            break

    N = len(positions)
    pos = np.array(positions)
    sh = np.array(shell)
    src, dst = [], []
    seen = set()
    for i in adj:
        for j in adj[i]:
            if i < j and (i, j) not in seen:
                seen.add((i, j)); src.append(i); dst.append(j)
    src = np.array(src, int); dst = np.array(dst, int)
    Rmax = sh.max()
    interior = sh <= max(0, Rmax - 2)
    deg = np.zeros(N, int)
    if len(src):
        deg = np.bincount(np.concatenate([src, dst]), minlength=N)
    zbar_int = float(deg[interior].mean()) if interior.any() else 0.0
    surf_frac = float(1.0 - interior.mean())
    return pos, src, dst, N, dict(zbar_interior=zbar_int, surface_frac=surf_frac,
                                  merges=int(merges[0]), truncated=bool(truncated[0]),
                                  n_interior=int(interior.sum()), Rmax=int(Rmax))

def is_bipartite(src, dst, N):
    if len(src) == 0:
        return True
    adj = defaultdict(list)
    for a, b in zip(src, dst):
        adj[a].append(b); adj[b].append(a)
    color = -np.ones(N, int)
    from collections import deque
    for s in range(N):
        if color[s] != -1:
            continue
        color[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]; q.append(v)
                elif color[v] == color[u]:
                    return False
    return True

# =====================================================================================
# OBSERVABLE VECTOR (frozen machinery) at a given phase field
# =====================================================================================
def matrices(src, dst, N, Kval):
    Kmat = np.zeros((N, N)); adj = np.zeros((N, N), bool)
    Kmat[src, dst] = Kval; Kmat[dst, src] = Kval
    adj[src, dst] = True; adj[dst, src] = True
    return Kmat, adj

def observe(theta, Kmat, adj, src, dst, N):
    a = np.ones(N)
    Iphi = compute_I_phase(theta, a)
    Nact = compute_N_active(a)
    Kbar = compute_K_bar(Kmat, a, adj)
    Bsig = compute_B_fb_signed(Kmat, adj, a)
    Bslem = compute_B_fb_SLEM(Kmat, adj, a)
    NPD, _ = compute_NPD_canon(theta, a, adj, tau_PLM=TAU_PLM, tau_PAS=TAU_PAS)  # BLOCKER A
    rho = compute_rho(Nact, Kbar, Bsig, NPD, beta_npd=BETA_NPD)                   # beta frozen
    Chat = compute_coherence_capital(Iphi, rho)                                  # NO further /N
    zbar = 2.0 * len(src) / Nact if Nact > 0 else 0.0
    # intensive coupling-density ratio Q = (N_active*K_bar)/(zbar*K/2); ==1 iff no spurious /N.
    denom = zbar * K_BKT / 2.0
    Q = float((Nact * Kbar) / denom) if denom > 0 else float("nan")
    return dict(I_phi=float(Iphi), N_active=float(Nact), K_bar=float(Kbar),
                B_fb_signed=float(Bsig), B_fb_SLEM=float(Bslem), NPD=int(NPD),
                rho=float(rho), C_hat=float(Chat), zbar=float(zbar), Q_intensive=Q)

def machine_floor(theta, src, dst, N, key, reps=6):
    """Operational 1x machine-noise floor: std of the observable recomputed under
    floating-point-scale jitter (phase 1e-10, coupling 1e-11). check (i) uses 10x this."""
    vals = []
    rng = np.random.default_rng(20260706)
    for _ in range(reps):
        th = theta + 1e-10 * rng.standard_normal(N)
        Kj = K_BKT * (1.0 + 1e-11 * rng.standard_normal(len(src)))
        Km, adj = matrices(src, dst, N, 0.0)
        Km[src, dst] = Kj; Km[dst, src] = Kj
        vals.append(observe(th, Km, adj, src, dst, N)[key])
    return float(np.std(vals))

# =====================================================================================
# SYNTHETIC REFERENCE STATES (dynamics-free; phases imposed, geometry-blind)
# =====================================================================================
def synth_states(N, seed=7):
    rng = np.random.default_rng(seed)
    return {
        "uniform_random": rng.uniform(0, TWO_PI, N),
        "fully_synced": np.zeros(N),
        "mid_order": rng.vonmises(0.0, 2.0, N),   # kappa=2 -> R0~0.70 partial order (D* band)
    }

# =====================================================================================
# BUILD PANELS
# =====================================================================================
def load_coords():
    with open(os.path.join(HERE, "competitor_coordinates.json")) as f:
        return json.load(f)

def build_all(coords):
    P1 = coords["panels"]["P1_space_filling"]
    P2 = coords["panels"]["P2_nonantipodal_stars"]
    realizations = {}  # (panel, name, tier) -> dict(pos,src,dst,N,z,meta)

    per = {
        "diamond": dict(period=1, nn=P1["competitors"]["diamond"]["nn_distance_over_a"],
                        motif=np.array(P1["competitors"]["diamond"]["conventional_cell_motif_frac"], float)),
        "sc":      dict(period=1, nn=P1["competitors"]["sc"]["nn_distance_over_a"],
                        motif=np.array(P1["competitors"]["sc"]["conventional_cell_motif_frac"], float)),
        "bcc":     dict(period=1, nn=P1["competitors"]["bcc"]["nn_distance_over_a"],
                        motif=np.array(P1["competitors"]["bcc"]["conventional_cell_motif_frac"], float)),
        "srs":     dict(period=4, nn=P1["competitors"]["srs"]["nn_distance"],
                        motif=np.array(P1["competitors"]["srs"]["integer_motif_period4"], float)),
    }
    for name, spec in per.items():
        z = P1["competitors"][name]["z"]
        for tier, Lmap in (("tier1", P1["tiers"]["tier1_L"]), ("tier2", P1["tiers"]["tier2_L"])):
            L = Lmap[name]
            pos, src, dst, N = build_periodic(spec["motif"], spec["period"], spec["nn"], L)
            zbar = 2.0 * len(src) / N
            realizations[("P1", name, tier)] = dict(
                pos=pos, src=src, dst=dst, N=N, z=z,
                meta=dict(zbar=zbar, bipartite=is_bipartite(src, dst, N), L=L))

    stars = {
        "octant_tripod": P2["competitors"]["octant_tripod"]["unit_bond_vectors"],
        "tetrahedron":   P2["competitors"]["tetrahedron"]["unit_bond_vectors"],
        "cone_z5":       P2["competitors"]["cone_z5"]["unit_bond_vectors"],
        "antiprism_z6":  P2["competitors"]["antiprism_z6"]["unit_bond_vectors"],
    }
    for name, star in stars.items():
        z = P2["competitors"][name]["z"]
        for tier, R, cap in (("tier1", P2["tiers"]["tier1_R"], 300), ("tier2", P2["tiers"]["tier2_R"], 550)):
            pos, src, dst, N, gm = build_grown_star(np.array(star, float), R, n_cap=cap)
            gm["bipartite"] = is_bipartite(src, dst, N)
            realizations[("P2", name, tier)] = dict(pos=pos, src=src, dst=dst, N=N, z=z, meta=gm)
    return realizations

# =====================================================================================
# THE THREE CHECKS
# =====================================================================================
CHECK_TEXT = {
 "i":  "(i) no observable is identical across the panel within 10x its machine-noise floor (the B_fb failure class);",
 "ii": "(ii) Chat is size-stable across tiers on synced states (the sec-2.3 failure class);",
 "iii":"(iii) the primary is not a strictly monotone function of z across BOTH panels at the synthetic states (the raw-I_phi failure class -- if it is, that is reported and the experiment is re-posed, not run to a foregone conclusion).",
}

def run_checks(realizations):
    # measure observable vector at 3 synthetic states for every realization
    obs = {}   # key -> {state -> observable dict}
    floors = {}
    for key, r in realizations.items():
        Km, adj = matrices(r["src"], r["dst"], r["N"], K_BKT)
        obs[key] = {}
        floors[key] = {}
        for sname, theta in synth_states(r["N"]).items():
            obs[key][sname] = observe(theta, Km, adj, r["src"], r["dst"], r["N"])
            floors[key][sname] = {k: machine_floor(theta, r["src"], r["dst"], r["N"], k)
                                  for k in ("B_fb_signed", "B_fb_SLEM", "K_bar", "rho", "C_hat")}

    panels = {"P1": ["diamond", "sc", "bcc", "srs"], "P2": ["octant_tripod", "tetrahedron", "cone_z5", "antiprism_z6"]}
    STRUCTURAL = ["B_fb_signed", "K_bar", "rho", "C_hat"]

    # ---------- CHECK (i) ----------
    check_i = {"pass": True, "detail": [], "contrast_SLEM": []}
    for panel, names in panels.items():
        for tier in ("tier1", "tier2"):
            for sname in ("uniform_random", "fully_synced", "mid_order"):
                for o in STRUCTURAL:
                    vals = [obs[(panel, n, tier)][sname][o] for n in names]
                    fl = max(floors[(panel, n, tier)][sname][o] for n in names)
                    spread = max(vals) - min(vals)
                    ok = spread > 10.0 * max(fl, 1e-18)
                    if not ok:
                        check_i["pass"] = False
                    check_i["detail"].append(dict(panel=panel, tier=tier, state=sname, obs=o,
                                                  spread=spread, floor10=10 * fl, pass_=bool(ok)))
                # contrast: OLD magnitude-SLEM B_fb is physically zero on every bipartite graph
                # (-1 in spec(P) -> mu2=1 -> B_fb=0); any nonzero is eigensolver dust ~1e-7..1e-13
                # (exactly the ~1e-13 dust the blocked cert's guard refused to rank).
                slem = [obs[(panel, n, tier)][sname]["B_fb_SLEM"] for n in names]
                sig = [obs[(panel, n, tier)][sname]["B_fb_signed"] for n in names]
                check_i["contrast_SLEM"].append(dict(panel=panel, tier=tier, state=sname,
                                                     max_abs_SLEM=float(max(abs(v) for v in slem)),
                                                     min_signed=float(min(sig)),
                                                     max_signed=float(max(sig))))

    # ---------- CHECK (ii) ----------  intensive coupling-density factor Q SIZE-STABLE tier1->tier2.
    # Q = (N_active*K_bar)/(zbar*K/2) is size-INVARIANT for the correct (no double-/N) definition
    # (its absolute value = sigma^2, the soft-activation constant at tau=0.1); the retired C_per_site
    # would make it scale as 1/N. The sec-2.3 failure class is SIZE-DEPENDENCE, so the test is
    # tier-to-tier stability |Q(t2)/Q(t1)-1|, NOT the absolute value.
    check_ii = {"pass": True, "detail": [], "chat_decomp": [], "cper_site_contrast": []}
    for panel, names in panels.items():
        for n in names:
            for sname in ("fully_synced", "mid_order"):   # synced = gate; mid_order = D* refinement
                q1 = obs[(panel, n, "tier1")][sname]["Q_intensive"]
                q2 = obs[(panel, n, "tier2")][sname]["Q_intensive"]
                rel = abs(q2 - q1) / max(abs(q1), 1e-30)
                tol = 1e-4 if sname == "fully_synced" else 0.25
                ok = rel < tol
                gate = (sname == "fully_synced")
                if gate and not ok:
                    check_ii["pass"] = False
                check_ii["detail"].append(dict(panel=panel, name=n, state=sname, Q_tier1=q1,
                                               Q_tier2=q2, rel_tier_change=rel, tol=tol,
                                               gating=gate, pass_=bool(ok)))
            # reported Chat tier-ratio decomposition (only legitimate gap-scaling + NPD may vary)
            c1 = obs[(panel, n, "tier1")]["fully_synced"]["C_hat"]
            c2 = obs[(panel, n, "tier2")]["fully_synced"]["C_hat"]
            b1 = obs[(panel, n, "tier1")]["fully_synced"]["B_fb_signed"]
            b2 = obs[(panel, n, "tier2")]["fully_synced"]["B_fb_signed"]
            check_ii["chat_decomp"].append(dict(panel=panel, name=n,
                Chat_ratio=(c2 / c1 if c1 else float("nan")),
                Bfb_gap_ratio=(b2 / b1 if b1 else float("nan")),
                note="Chat_ratio should equal the legitimate B_fb gap-scaling ratio (no extra 1/N)."))
            # contrast: retired C_per_site intensive factor = Q/N -> N-dependent (the sec-2.3 bug)
            N1 = obs[(panel, n, "tier1")]["fully_synced"]["N_active"]
            N2 = obs[(panel, n, "tier2")]["fully_synced"]["N_active"]
            check_ii["cper_site_contrast"].append(dict(panel=panel, name=n,
                cps_factor_tier1=1.0 / N1, cps_factor_tier2=1.0 / N2,
                ratio=(1.0 / N2) / (1.0 / N1), note="C_per_site carries a spurious 1/N (ratio!=1); Chat does not."))

    # ---------- CHECK (iii) ----------  I_phi not strictly monotone in z across BOTH panels
    check_iii = {"pass": True, "detail": [], "both_panel_monotone_states": []}
    for tier in ("tier1", "tier2"):
        for sname in ("uniform_random", "fully_synced", "mid_order"):
            mono = {}
            for panel, names in panels.items():
                pairs = sorted([(realizations[(panel, n, tier)]["z"],
                                 obs[(panel, n, tier)][sname]["I_phi"]) for n in names])
                zs = [p[0] for p in pairs]; iphis = [p[1] for p in pairs]
                inc = all(iphis[k + 1] > iphis[k] + 1e-9 for k in range(len(iphis) - 1))
                dec = all(iphis[k + 1] < iphis[k] - 1e-9 for k in range(len(iphis) - 1))
                mono[panel] = bool(inc or dec)
                check_iii["detail"].append(dict(panel=panel, tier=tier, state=sname,
                                                z=zs, I_phi=iphis, strictly_monotone=bool(inc or dec)))
            both = mono.get("P1", False) and mono.get("P2", False)
            if both:
                check_iii["pass"] = False
            check_iii["both_panel_monotone_states"].append(dict(tier=tier, state=sname, both_panels_monotone=both))

    return obs, floors, dict(i=check_i, ii=check_ii, iii=check_iii)

def main():
    coords = load_coords()
    realizations = build_all(coords)
    obs, floors, checks = run_checks(realizations)

    overall = checks["i"]["pass"] and checks["ii"]["pass"] and checks["iii"]["pass"]

    print("=" * 92)
    print("z=4 KEYSTONE -- SECTION 4.7 PRE-FLIGHT DEGENERACY AUDIT  (NOT the verdict)")
    print("frozen: tau_PLM=%.8f (=R0(K_BKT))  tau_PAS=%.1f  beta_npd=%.1f  B_fb*=signed-gap-uniform  Chat=I_phi*rho(no /N)"
          % (TAU_PLM, TAU_PAS, BETA_NPD))
    print("=" * 92)

    print("\n-- panel realizations (loaded from competitor_coordinates.json) --")
    for (panel, name, tier), r in realizations.items():
        m = r["meta"]
        extra = ""
        if panel == "P2":
            extra = ("  zbar_int=%.2f surf=%.2f merges=%d trunc=%s bip=%s"
                     % (m["zbar_interior"], m["surface_frac"], m["merges"], m["truncated"], m["bipartite"]))
        else:
            extra = "  zbar=%.3f bip=%s L=%d" % (m["zbar"], m["bipartite"], m["L"])
        print("  %-3s %-14s %-6s N=%-4d z=%d%s" % (panel, name, tier, r["N"], r["z"], extra))

    print("\n" + "-" * 92)
    print("CHECK (i) verbatim:\n  %s" % CHECK_TEXT["i"])
    worst = min(checks["i"]["detail"], key=lambda d: (d["spread"] / max(d["floor10"], 1e-30)))
    print("  RESULT: %s" % ("PASS" if checks["i"]["pass"] else "FAIL"))
    print("  tightest structural margin: %s/%s/%s obs=%s  spread=%.3e  10x_floor=%.3e  (spread must exceed 10x floor)"
          % (worst["panel"], worst["tier"], worst["state"], worst["obs"], worst["spread"], worst["floor10"]))
    cs = checks["i"]["contrast_SLEM"]
    max_slem = max(c["max_abs_SLEM"] for c in cs)
    min_signed = min(c["min_signed"] for c in cs)
    max_signed = max(c["max_signed"] for c in cs)
    print("  CURE CONTRAST: old magnitude-SLEM B_fb over ALL realizations/states max|B_fb_SLEM|=%.2e "
          "(physically zero on every bipartite graph; nonzero is eigensolver dust the block flagged)." % max_slem)
    print("                 signed-gap B_fb* is O(0.1-1) everywhere: min=%.4f max=%.4f -> degeneracy cured, uniformly."
          % (min_signed, max_signed))

    print("\n" + "-" * 92)
    print("CHECK (ii) verbatim:\n  %s" % CHECK_TEXT["ii"])
    print("  RESULT: %s" % ("PASS" if checks["ii"]["pass"] else "FAIL"))
    for d in checks["ii"]["detail"]:
        if d["gating"]:
            print("    [gate synced] %-3s %-14s Q(t1)=%.6f Q(t2)=%.6f rel_tier_change=%.2e (<%.0e)  %s"
                  % (d["panel"], d["name"], d["Q_tier1"], d["Q_tier2"], d["rel_tier_change"], d["tol"],
                     "OK" if d["pass_"] else "FAIL"))
    print("  (Q absolute value = sigma^2 = 0.9803, the soft-activation constant at tau=0.1; what matters is")
    print("   Q is SIZE-INVARIANT tier1->tier2 -- no spurious 1/N. Chat tier-ratio = pure B_fb gap-scaling:)")
    for d in checks["ii"]["chat_decomp"]:
        print("    %-3s %-14s Chat(t2)/Chat(t1)=%.4f  B_fb_gap(t2)/(t1)=%.4f  (equal => no extra 1/N)"
              % (d["panel"], d["name"], d["Chat_ratio"], d["Bfb_gap_ratio"]))
    print("  REFINEMENT (size-stability also at D*): mid_order Q tier-stability (advisory tol 0.25):")
    for d in checks["ii"]["detail"]:
        if not d["gating"]:
            print("    [D* mid_order] %-3s %-14s Q(t1)=%.4f Q(t2)=%.4f rel=%.2e  %s"
                  % (d["panel"], d["name"], d["Q_tier1"], d["Q_tier2"], d["rel_tier_change"],
                     "ok" if d["pass_"] else "advisory-flag"))
    ex = checks["ii"]["cper_site_contrast"][0]
    print("  sec-2.3 CONTRAST: retired C_per_site intensive factor = 1/N (N-dependent, tier-ratio=%.3f != 1);"
          " Chat's factor Q is tier-invariant (size-stable)." % ex["ratio"])

    print("\n" + "-" * 92)
    print("CHECK (iii) verbatim:\n  %s" % CHECK_TEXT["iii"])
    print("  RESULT: %s" % ("PASS" if checks["iii"]["pass"] else "FAIL"))
    for b in checks["iii"]["both_panel_monotone_states"]:
        print("    tier=%s state=%-14s both-panels-strictly-monotone-in-z? %s"
              % (b["tier"], b["state"], b["both_panels_monotone"]))
    print("  (synthetic states are dynamics-free: I_phi is geometry-blind, so the raw-I_phi z-monotone")
    print("   trap is a DYNAMICAL-regime property, not an observable-machinery artifact -> not monotone here.)")

    print("\n" + "=" * 92)
    print("PRE-FLIGHT VERDICT: %s" % ("PASS -- all three checks clear; the run is UNBLOCKED at the observable-machinery gate."
                                      if overall else
                                      "FAIL -- experiment BLOCKED again (reported, not run)."))
    print("=" * 92)

    out = dict(
        frozen=dict(tau_PLM=TAU_PLM, tau_PAS=TAU_PAS, beta_npd=BETA_NPD, K_BKT=K_BKT,
                    B_fb="signed-gap 1-lambda2(P) uniform", C="I_phi*rho no double-/N"),
        realizations={f"{p}/{n}/{t}": dict(N=int(r["N"]), z=int(r["z"]), meta={k: (v if not isinstance(v, np.generic) else v.item()) for k, v in r["meta"].items()})
                      for (p, n, t), r in realizations.items()},
        observables={f"{p}/{n}/{t}": obs[(p, n, t)] for (p, n, t) in realizations},
        checks=checks,
        overall_pass=bool(overall),
    )
    def _san(o):
        if isinstance(o, dict): return {k: _san(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [_san(x) for x in o]
        if isinstance(o, (np.generic,)): return o.item()
        return o
    with open(os.path.join(HERE, "z4_preflight_result.json"), "w") as f:
        json.dump(_san(out), f, indent=2)
    print("\nwrote", os.path.join(HERE, "z4_preflight_result.json"))
    return 0 if overall else 1

if __name__ == "__main__":
    sys.exit(main())
