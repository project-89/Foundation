"""11.271 (DESIGN 11.271), THE HOLE TEST IN TWO DIMENSIONS: a vortex pair on a lattice whose couplings learn, against
the same lattice with its couplings frozen.

The dynamics, the coupling rule and the start are those of the 12 November reproduction
(foundation-runs/research_2026-11-12/vortex_map/vm_pair_2d.py, a worker's script; R0, kstar, lattice, pair_phase,
count_vortices and the relaxed start are copied from it unchanged). L x L periodic square lattice, phases free:
    dtheta_i = dt * sum_j K_ij sin(theta_j - theta_i) + sqrt(2 T dt) xi_i          (dt 0.05)
The start is a +1 / -1 pair half the lattice apart, relaxed for 6,000 noiseless steps with the cores held.
Arms:
  uniform   every bond at the uniform fixed point K_b = K*(1); never changes (a static lattice without holes)
  holes     uniform, with the bonds the rule's statics kill at the start set to 0 for ever (static, cuts only)
  frozen    the rule's whole fixed-point field at the start, K = K*(cos dtheta_0), never changes (static, the same
            field the living arm starts from)
  living    starts from that field; then dK/dt = eta (R0(K) cos dtheta - 2 K / r), r = 6 (the plain rule; K = 0 absorbs)
  floor     living, with K held at or above 1e-12 so that a cut bond can grow back
New here (measurement only): at every record the cores' positions, their separation and travel, and where the
coupling deficit K_b - K sits: within RHO of the cores now, and within RHO of where the cores started.
numpy only. usage: hole2d.py ARM L T ETA STEPS SEED OUT.json"""
import json
import sys
import time

import numpy as np

RHO, R_RULE, DT, REC = 3.0, 6.0, 0.05, 50


def R0(K):
    """I1(K)/I0(K) by backward continued fraction (numpy only)."""
    K = np.asarray(K, dtype=float)
    x = np.maximum(K, 1e-12)
    f = np.zeros_like(x)
    for n in range(80, 0, -1):
        f = 1.0 / (2.0 * n / x + f)
    return np.where(K > 1e-12, f, 0.0)


def kstar(c, r):
    """Per-bond fixed point K = (r/2) c R0(K); 0 if the K = 0 root is the only stable one."""
    c = np.asarray(c, dtype=float)
    out = np.zeros_like(c)
    for idx in np.ndindex(c.shape):
        cc = c[idx]
        lo, hi = 1e-9, 60.0
        g = lambda K: (r / 2.0) * cc * float(R0(K)) - K  # noqa: E731
        if g(lo) <= 0:
            continue
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if g(mid) > 0:
                lo = mid
            else:
                hi = mid
        out[idx] = 0.5 * (lo + hi)
    return out


def lattice(L):
    idx = np.arange(L * L).reshape(L, L)
    src = np.concatenate([idx.ravel(), idx.ravel()])
    dst = np.concatenate([np.roll(idx, -1, axis=1).ravel(), np.roll(idx, -1, axis=0).ravel()])
    return idx, src, dst


def pair_phase(L):
    sep = L // 2
    i, j = np.divmod(np.arange(L * L), L)
    y, x = i.astype(float), j.astype(float)
    yc = L / 2 - 0.5
    xp, xm = L / 2 - sep / 2 - 0.5, L / 2 + sep / 2 - 0.5
    return np.arctan2(y - yc, x - xp) - np.arctan2(y - yc, x - xm), (yc, xp), (yc, xm)


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def windings(th, L):
    t = th.reshape(L, L)
    a = wrap(np.roll(t, -1, 1) - t)
    b = wrap(np.roll(np.roll(t, -1, 1), -1, 0) - np.roll(t, -1, 1))
    c = wrap(np.roll(t, -1, 0) - np.roll(np.roll(t, -1, 1), -1, 0))
    d = wrap(t - np.roll(t, -1, 0))
    return np.round((a + b + c + d) / (2 * np.pi)).astype(int)


def torus(dy, dx, L):
    dy = (dy + L / 2) % L - L / 2
    dx = (dx + L / 2) % L - L / 2
    return np.sqrt(dy ** 2 + dx ** 2)


def near(by, bx, pts, L):
    """Boolean per bond: its midpoint is within RHO of some point of pts (torus distance)."""
    m = np.zeros(len(by), bool)
    for py, px in pts:
        m |= torus(by - py, bx - px, L) <= RHO
    return m


def main():
    arm, L, T, eta, steps, seed, out = (sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]),
                                        int(sys.argv[5]), int(sys.argv[6]), sys.argv[7])
    assert arm in ("uniform", "holes", "frozen", "living", "floor")
    rng = np.random.default_rng(seed)
    idx, src, dst = lattice(L)
    N = L * L
    th, plus0, minus0 = pair_phase(L)
    ii, jj = np.divmod(np.arange(N), L)
    clamp = (((np.abs(ii - plus0[0]) < 1) & (np.abs(jj - plus0[1]) < 1))
             | ((np.abs(ii - minus0[0]) < 1) & (np.abs(jj - minus0[1]) < 1)))
    tmpl = th.copy()
    for _ in range(6000):                                  # the reproduction's relaxed start
        f = np.sin(th[dst] - th[src])
        vel = np.zeros(N)
        np.add.at(vel, src, f)
        np.add.at(vel, dst, -f)
        th = th + 0.1 * vel
        th[clamp] = tmpl[clamp]
    th = th + 0.01 * rng.standard_normal(N)
    c0 = np.cos(th[dst] - th[src])
    Kb = float(kstar(np.array([1.0]), R_RULE)[0])
    field0 = kstar(c0, R_RULE)
    if arm == "uniform":
        K = np.full(len(src), Kb)
    elif arm == "holes":
        K = np.full(len(src), Kb)
        K[field0 < 1e-6] = 0.0
    else:
        K = field0.copy()
    if arm == "floor":
        K = np.maximum(K, 1e-8)
    # bond midpoints: the first N bonds run along x (to column j + 1), the next N along y (to row i + 1)
    by = np.concatenate([ii.astype(float), ii + 0.5])
    bx = np.concatenate([jj + 0.5, jj.astype(float)])
    start_pts = [plus0, minus0]
    near0 = near(by, bx, start_pts, L)
    learns = arm in ("living", "floor")
    rec, first_zero, half_at = [], None, None
    sep0 = float(torus(plus0[0] - minus0[0], plus0[1] - minus0[1], L))
    t0 = time.time()
    for step in range(steps + 1):
        if step % REC == 0:
            w = windings(th, L)
            pp, mm = np.argwhere(w > 0), np.argwhere(w < 0)
            row = dict(step=step, n_plus=int(len(pp)), n_minus=int(len(mm)), K_mean=float(K.mean()),
                       n_dead=int(np.sum(K < 1e-6)), dead_near_start=int(np.sum((K < 1e-6) & near0)))
            if len(pp) == 1 and len(mm) == 1:               # one clean pair: its geometry and its dress
                p, m = (pp[0][0] + 0.5, pp[0][1] + 0.5), (mm[0][0] + 0.5, mm[0][1] + 0.5)
                # a plaquette (i, j) has its centre at (i + 1/2, j + 1/2); the start's cores sit at such centres
                sep = float(torus(p[0] - m[0], p[1] - m[1], L))
                trav = (float(torus(p[0] - plus0[0], p[1] - plus0[1], L)), float(torus(m[0] - minus0[0], m[1] - minus0[1], L)))
                now = near(by, bx, [p, m], L)
                live = K >= 1e-6
                deficit = np.maximum(Kb - K, 0.0)
                tot_live = float(deficit[live].sum())
                row.update(sep=sep, travel_plus=trav[0], travel_minus=trav[1],
                           dead_near_now=int(np.sum((K < 1e-6) & now)),
                           live_deficit=tot_live,
                           live_share_now=float(deficit[live & now].sum() / tot_live) if tot_live > 0 else None,
                           live_share_start=float(deficit[live & near0].sum() / tot_live) if tot_live > 0 else None,
                           mean_K_now=float(K[now].mean()), mean_K_start=float(K[near0].mean()),
                           # added after the first development table (11.271): the live bonds alone, against the
                           # lattice's median coupling; "behind" = near a start and no longer near a core
                           K_median=float(np.median(K)),
                           live_K_now=float(K[live & now].mean()) if (live & now).any() else None,
                           live_K_behind=float(K[live & near0 & ~now].mean()) if (live & near0 & ~now).any() else None,
                           dead_behind=int(np.sum(~live & near0 & ~now)), bonds_behind=int((near0 & ~now).sum()),
                           bonds_now=int(now.sum()), bonds_start=int(near0.sum()),
                           overlap=int((now & near0).sum()))
                if half_at is None and sep <= sep0 / 2.0:
                    half_at = step
            if len(pp) + len(mm) == 0 and first_zero is None:
                first_zero = step
            rec.append(row)
        d = th[dst] - th[src]
        f = K * np.sin(d)
        vel = np.zeros(N)
        np.add.at(vel, src, f)
        np.add.at(vel, dst, -f)
        th = th + DT * vel + np.sqrt(2 * T * DT) * rng.standard_normal(N)
        if learns:
            c = np.cos(th[dst] - th[src])
            K = np.clip(K + DT * eta * (R0(K) * c - 2.0 * K / R_RULE), 1e-12 if arm == "floor" else 0.0, 100.0)
    res = dict(arm=arm, L=L, T=T, eta=eta, steps=steps, seed=seed, K_uniform=Kb, sep0=sep0, rho=RHO,
               dead0=int(np.sum(field0 < 1e-6)), zero_at_step=first_zero, half_at_step=half_at,
               final=rec[-1], wall_s=round(time.time() - t0, 1), records=rec)
    with open(out, "w") as fh:
        json.dump(res, fh)
    print(f"{arm} L {L} T {T} eta {eta} seed {seed}: dead at start {res['dead0']}, half separation at {half_at}, "
          f"no winding from {first_zero}, wall {res['wall_s']} s")


if __name__ == "__main__":
    main()
