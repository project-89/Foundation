"""Circulation check (pure mathematics; no organism). DESIGN 11.221.

A finite set of states, jump rates q_ij > 0 off the diagonal, a strictly positive distribution p.
a_ij = p_i q_ij (activity), s = (a + a^T)/2 (shared activity), A = (a - a^T)/2 (circulation), J = 2A (current).
The parts follow expectations.md (written before this file was run).
usage: python3 circ_check.py"""
import numpy as np

rng = np.random.default_rng(20261110)
TOL = 1e-12


def random_rates(m, spread=1.5):
    q = np.exp(rng.uniform(-spread, spread, size=(m, m)))
    np.fill_diagonal(q, 0.0)
    return q


def generator(q):
    """(L g)_i = sum_j q_ij (g_j - g_i)."""
    L = q.copy()
    np.fill_diagonal(L, -q.sum(axis=1))
    return L


def stationary(q):
    m = len(q)
    M = np.vstack([generator(q).T, np.ones(m)])
    b = np.zeros(m + 1)
    b[-1] = 1.0
    return np.linalg.lstsq(M, b, rcond=None)[0]


def random_dist(m):
    p = rng.dirichlet(np.ones(m) * 2.0)
    return np.maximum(p, 1e-3) / np.maximum(p, 1e-3).sum()


def velocity(q, p):
    a = p[:, None] * q
    return a.sum(axis=0) - a.sum(axis=1)


def split(q, p):
    a = p[:, None] * q
    return (a + a.T) / 2.0, (a - a.T) / 2.0


def offdiag(m):
    return [(i, j) for i in range(m) for j in range(m) if i != j]


def entropy_production(q, p):
    a = p[:, None] * q
    return 0.5 * sum((a[i, j] - a[j, i]) * (np.log(a[i, j]) - np.log(a[j, i])) for i, j in offdiag(len(q)))


def rel_entropy_velocity(q, p, ref):
    return float(velocity(q, p) @ np.log(p / ref))


def housekeeping(q, p, ref):
    return sum(p[i] * q[i, j] * np.log((ref[i] * q[i, j]) / (ref[j] * q[j, i])) for i, j in offdiag(len(q)))


def lag_rate(q, p, f, g):
    return float((p * f) @ (generator(q) @ g))


def part_a():
    print("A. A STATE AT REST SPLITS IN TWO (random strict rates, 200 draws for each size)")
    print("   size  A1 row sums of A   A2 rest of the reversible part   A4 row sums + velocity/2 (p not at rest)")
    for m in range(2, 9):
        w1 = w2 = w4 = 0.0
        amax = 0.0
        for _ in range(200):
            q = random_rates(m)
            pi = stationary(q)
            s, A = split(q, pi)
            w1 = max(w1, np.abs(A.sum(axis=1)).max())
            qr = s / pi[:, None]
            w2 = max(w2, np.abs(velocity(qr, pi)).max(), np.abs(pi[:, None] * qr - (pi[:, None] * qr).T).max())
            p = random_dist(m)
            _, Ap = split(q, p)
            w4 = max(w4, np.abs(Ap.sum(axis=1) + velocity(q, p) / 2.0).max())
            amax = max(amax, np.abs(A).max())
        print(f"   {m}     {w1:.1e}            {w2:.1e}                          {w4:.1e}"
              f"        largest |A| {amax:.1e}")
    print("   A3: the size-2 row's largest |A| is the two-state claim (no circulation on two states).")


def part_b():
    print("B. THE PRICE AT REST")
    print("   size  B1 |sigma - sum 4 A artanh(A/s)|   B2 least sigma / sum J^2/s   draws below 1")
    for m in range(3, 9):
        w1, least, bad = 0.0, np.inf, 0
        for _ in range(200):
            q = random_rates(m)
            pi = stationary(q)
            s, A = split(q, pi)
            sig = entropy_production(q, pi)
            pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
            exact = sum(4.0 * A[i, j] * np.arctanh(A[i, j] / s[i, j]) for i, j in pairs)
            bound = sum((2.0 * A[i, j]) ** 2 / s[i, j] for i, j in pairs)
            w1 = max(w1, abs(sig - exact))
            least = min(least, sig / bound)
            bad += sig < bound * (1.0 - 1e-12)
        print(f"   {m}     {w1:.1e}                         {least:.6f}                     {bad}")
    print("   B2 scaling: same rest state and shared activity, circulation scaled by c (size 5, one draw)")
    q = random_rates(5)
    pi = stationary(q)
    s, A = split(q, pi)
    for c in (1.0, 0.3, 0.1, 0.03, 0.01):
        qc = (s + c * A) / pi[:, None]
        sc, Ac = split(qc, pi)
        sig = entropy_production(qc, pi)
        bound = sum((2.0 * Ac[i, j]) ** 2 / sc[i, j] for i in range(5) for j in range(i + 1, 5))
        print(f"      c = {c:<5}: rest kept {np.abs(velocity(qc, pi)).max():.1e}; sigma {sig:.6e}; bound {bound:.6e};"
              f" ratio {sig / bound:.6f}")


def h(x):
    return x - 1.0 - np.log(x)


def part_c():
    print("C. THE FALL TO REST WITH A CURRENT (random strict rates, random p, 200 draws for each size)")
    print("   size  C1 identity   C2 largest velocity   C3 split (any reference)   C4 least excess / least housekeeping"
          "   at rest: excess, |hk - sigma|")
    for m in range(2, 9):
        w1, top, w3, lo_ex, lo_hk, rest_ex, rest_hk = 0.0, -np.inf, 0.0, np.inf, np.inf, 0.0, 0.0
        for _ in range(200):
            q = random_rates(m)
            pi = stationary(q)
            p = random_dist(m)
            R = rel_entropy_velocity(q, p, pi)
            formula = -sum(p[j] * q[j, i] * h((p[i] * pi[j]) / (pi[i] * p[j])) for i, j in offdiag(m))
            w1 = max(w1, abs(R - formula))
            top = max(top, R)
            ref = random_dist(m)
            sig = entropy_production(q, p)
            w3 = max(w3, abs(sig - (-rel_entropy_velocity(q, p, ref) + housekeeping(q, p, ref))))
            lo_ex = min(lo_ex, -R)
            lo_hk = min(lo_hk, housekeeping(q, p, pi))
            rest_ex = max(rest_ex, abs(rel_entropy_velocity(q, pi, pi)))
            rest_hk = max(rest_hk, abs(housekeeping(q, pi, pi) - entropy_production(q, pi)))
        print(f"   {m}     {w1:.1e}       {top:+.3e}            {w3:.1e}                    {lo_ex:.3e} / {lo_hk:.3e}"
              f"            {rest_ex:.1e}, {rest_hk:.1e}")
    neg = 0
    for _ in range(200):
        q = random_rates(5)
        p, ref = random_dist(5), random_dist(5)
        neg += (-rel_entropy_velocity(q, p, ref) < 0) or (housekeeping(q, p, ref) < 0)
    print(f"   C4 control: with a reference that is NOT at rest, draws with a negative part: {neg} of 200 (size 5)")
    w5 = 0.0
    for _ in range(200):
        m = 5
        pi = random_dist(m)
        s = np.exp(rng.uniform(-1.5, 1.5, size=(m, m)))
        s = (s + s.T) / 2.0
        np.fill_diagonal(s, 0.0)
        w5 = max(w5, abs(housekeeping(s / pi[:, None], random_dist(m), pi)))
    print(f"   C5 detailed balance: largest |housekeeping| over 200 draws {w5:.1e}")
    w6a = w6b = 0.0
    for _ in range(200):
        m = 5
        q = random_rates(m)
        pi = stationary(q)
        s, A = split(q, pi)
        p = random_dist(m)
        hh = p / pi
        form = -sum(s[i, j] * (hh[i] - hh[j]) ** 2 for i, j in offdiag(m))
        chi_v = lambda qq: float(2.0 * ((p - pi) / pi) @ velocity(qq, p))
        w6a = max(w6a, abs(chi_v(q) - form))
        w6b = max(w6b, abs(chi_v(q) - chi_v((s + 0.3 * A) / pi[:, None])), abs(chi_v(q) - chi_v(s / pi[:, None])))
    print(f"   C6 second-moment distance: |velocity + sum s (h_i - h_j)^2| {w6a:.1e};"
          f" change when A is scaled to 0.3 or 0: {w6b:.1e}")


def expm_apply(L, g, tau, terms=30):
    out, term = g.copy(), g.copy()
    for k in range(1, terms):
        term = tau * (L @ term) / k
        out = out + term
    return out


def part_d():
    print("D. THE TWO READINGS (random strict rates, random f and g, 200 draws for each size)")
    print("   size  D1 lag rate vs finite difference   D2 antisymmetric part (any p)   D3 symmetric part at rest"
          "   D3 control (p not at rest), median gap")
    for m in range(2, 9):
        w1 = w2 = w3 = 0.0
        gaps = []
        for _ in range(200):
            q = random_rates(m)
            pi = stationary(q)
            f, g = rng.normal(size=m), rng.normal(size=m)
            L = generator(q)
            tau = 1e-4
            fd = ((pi * f) @ expm_apply(L, g, tau) - (pi * f) @ expm_apply(L, g, -tau)) / (2.0 * tau)
            w1 = max(w1, abs(fd - lag_rate(q, pi, f, g)))
            p = random_dist(m)
            sp, Ap = split(q, p)
            anti = sum(2.0 * Ap[i, j] * f[i] * g[j] for i, j in offdiag(m))
            w2 = max(w2, abs(lag_rate(q, p, f, g) - lag_rate(q, p, g, f) - anti))
            s, A = split(q, pi)
            sym = -sum(s[i, j] * (f[i] - f[j]) * (g[i] - g[j]) for i, j in offdiag(m))
            w3 = max(w3, abs(lag_rate(q, pi, f, g) + lag_rate(q, pi, g, f) - sym))
            symp = -sum(sp[i, j] * (f[i] - f[j]) * (g[i] - g[j]) for i, j in offdiag(m))
            gaps.append(abs(lag_rate(q, p, f, g) + lag_rate(q, p, g, f) - symp))
        print(f"   {m}     {w1:.1e}                            {w2:.1e}                         {w3:.1e}"
              f"                     {np.median(gaps):.1e}")


def tri_loop(m, r, k, l):
    t = np.zeros((m, m))
    for a, b in ((r, k), (k, l), (l, r)):
        t[a, b] += 1.0
        t[b, a] -= 1.0
    return t


def random_circulation(m):
    c = np.zeros((m, m))
    for k in range(1, m):
        for l in range(k + 1, m):
            c += rng.normal() * tri_loop(m, 0, k, l)
    return c


def gibbs_base(m):
    pi = np.exp(-rng.uniform(0.0, 3.0, size=m))
    pi /= pi.sum()
    base = np.exp(rng.uniform(-1.5, 1.5, size=(m, m)))
    base = (base + base.T) / 2.0
    np.fill_diagonal(base, 0.0)
    C = random_circulation(m)
    mask = ~np.eye(m, dtype=bool)
    C /= np.max(np.abs(C[mask]) / base[mask])
    return pi, base, C


def part_e():
    print("E. ADDING A CIRCULATION TO A STATE AT REST (Gibbs state, detailed-balance rates, plus c times a loop table)")
    print("   size  E1 rest kept   E3 |s - base|, |A - cC|   E4 draws slower than the reversible part   slowest rate / gap")
    for m in range(3, 9):
        w1 = w3 = 0.0
        viol, speed = 0, []
        for _ in range(60):
            pi, base, C = gibbs_base(m)
            sym = base / np.sqrt(np.outer(pi, pi))
            np.fill_diagonal(sym, -(base / pi[:, None]).sum(axis=1))
            gap = np.sort(-np.linalg.eigvalsh(sym))[1]
            for c in (0.8, 0.4, 0.2):
                qc = (base + c * C) / pi[:, None]
                w1 = max(w1, np.abs(velocity(qc, pi)).max())
                sc, Ac = split(qc, pi)
                w3 = max(w3, np.abs(sc - base).max(), np.abs(Ac - c * C).max())
                ev = np.linalg.eigvals(generator(qc))
                ev = np.delete(ev, np.argmin(np.abs(ev)))
                slowest = -ev.real.max()
                viol += slowest < gap * (1.0 - 1e-9)
                speed.append(slowest / gap)
        print(f"   {m}     {w1:.1e}       {w3:.1e}                 {viol} of 180                                   "
              f"{min(speed):.4f} .. {max(speed):.4f}")
    print("   E2: the price grows as the square of the circulation (size 5, one draw)")
    pi, base, C = gibbs_base(5)
    prev = None
    for c in (0.4, 0.2, 0.1, 0.05, 0.025):
        sig = entropy_production((base + c * C) / pi[:, None], pi)
        note = "" if prev is None else f"; previous / this = {prev / sig:.4f}"
        print(f"      c = {c:<6}: sigma {sig:.6e}{note}")
        prev = sig


def part_f():
    print("F. COUNTING")
    print("   size  F1 dimension of the circulations   (m - 1)(m - 2)/2   F2 worst error of the triangle-loop sum, every root")
    for m in range(2, 9):
        pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
        cons = np.zeros((m, len(pairs)))
        for c, (i, j) in enumerate(pairs):
            cons[i, c], cons[j, c] = 1.0, -1.0
        dim = len(pairs) - np.linalg.matrix_rank(cons)
        worst = 0.0
        for _ in range(50):
            q = random_rates(m)
            _, A = split(q, stationary(q))
            for r in range(m):
                recon = sum((A[k, l] / 2.0) * tri_loop(m, r, k, l) for k in range(m) for l in range(m))
                worst = max(worst, np.abs(recon - A).max())
        print(f"   {m}     {dim:<3}                                {(m - 1) * (m - 2) // 2:<3}                {worst:.1e}")


def part_g():
    print("G. THE SMALLEST MOVING THING: three states, uniform rest, clockwise rate 2, counter-clockwise rate 1")
    q = np.array([[0.0, 2.0, 1.0], [1.0, 0.0, 2.0], [2.0, 1.0, 0.0]])
    pi = np.ones(3) / 3.0
    s, A = split(q, pi)
    print(f"   G1 velocity at uniform {np.abs(velocity(q, pi)).max():.1e}; A01, A12, A20 = {A[0, 1]:.6f}, {A[1, 2]:.6f},"
          f" {A[2, 0]:.6f} (1/6 = {1 / 6:.6f}); shared activity {s[0, 1]:.6f}")
    sig = entropy_production(q, pi)
    bound = sum((2.0 * A[i, j]) ** 2 / s[i, j] for i in range(3) for j in range(i + 1, 3))
    print(f"   G2 sigma {sig:.6f} (log 2 = {np.log(2.0):.6f}); bound {bound:.6f} (2/3 = {2 / 3:.6f})")


def osc(n):
    K = rng.normal(size=(n, n))
    np.fill_diagonal(K, 0.0)
    a = rng.uniform(0.5, 1.5, size=n)
    Ka = rng.normal(size=(n, n))
    Ka = Ka - Ka.T
    return K, a, Ka


def energy(K, a, phi):
    d = phi[:, None] - phi[None, :]
    return -float((K * np.outer(a, a) * np.cos(d)).sum())


def drift(K, a, phi):
    d = phi[:, None] - phi[None, :]
    return -((K + K.T) * np.outer(a, a) * np.sin(d)).sum(axis=1)


def anti_flow(Ka, a, phi):
    d = phi[None, :] - phi[:, None]
    return (Ka * np.outer(a, a) * np.sin(d)).sum(axis=1)


def fp_residual(vfun, K, a, phi, T, eps=1e-5):
    """sum_i d_i (v_i rho) by central differences."""
    tot = 0.0
    for i in range(len(phi)):
        up, dn = phi.copy(), phi.copy()
        up[i] += eps
        dn[i] -= eps
        tot += (vfun(up)[i] * np.exp(-energy(K, a, up) / T) - vfun(dn)[i] * np.exp(-energy(K, a, dn) / T)) / (2 * eps)
    return tot


def part_h():
    print("H. THE OSCILLATOR MEDIUM (continuum noise law; random couplings, amplitudes, phases; 100 draws for each size)")
    print("   size  H1 sum of drifts   H2 worst relative error   H3 common frequency: residual / rho"
          "   H4 unequal: median   H5 div, median power / |R||drift|")
    T = 0.7
    for n in range(2, 7):
        w1 = w2 = w3 = w5d = 0.0
        r4, r5 = [], []
        for _ in range(100):
            K, a, Ka = osc(n)
            phi = rng.uniform(0.0, 2.0 * np.pi, size=n)
            rho = np.exp(-energy(K, a, phi) / T)
            dr = drift(K, a, phi)
            w1 = max(w1, abs(dr.sum()))
            om = rng.normal(size=n)
            for v, vfun, divv in ((om, lambda x: om, 0.0),
                                  (anti_flow(Ka, a, phi), lambda x: anti_flow(Ka, a, x), 0.0)):
                fd = fp_residual(vfun, K, a, phi, T)
                want = rho * (divv + v @ dr / T)
                w2 = max(w2, abs(fd - want) / (abs(want) + rho))
            common = np.full(n, 1.3)
            w3 = max(w3, abs(fp_residual(lambda x: common, K, a, phi, T)) / rho)
            r4.append(abs(om @ dr / T))
            R = anti_flow(Ka, a, phi)
            eps = 1e-5
            div = 0.0
            for i in range(n):
                up, dn = phi.copy(), phi.copy()
                up[i] += eps
                dn[i] -= eps
                div += (anti_flow(Ka, a, up)[i] - anti_flow(Ka, a, dn)[i]) / (2 * eps)
            w5d = max(w5d, abs(div))
            r5.append(abs(R @ dr) / (np.linalg.norm(R) * np.linalg.norm(dr)))
        print(f"   {n}     {w1:.1e}            {w2:.1e}                   {w3:.1e}                              "
              f"{np.median(r4):.3f}                {w5d:.1e}, {np.median(r5):.3e}")


def part_d1_followup():
    """Added after the first run. D1 missed its stated tolerance (1e-6) at sizes 3 to 8 (1.2e-6 to 5.1e-6).
    If the gap is the central difference's own error it must fall as the square of the step."""
    print("D1 FOLLOW-UP (added after the first run): the finite difference's gap against the step (100 draws for each size)")
    print("   size  step 1e-4   step 1e-5   ratio (a second-order difference gives 100)")
    for m in range(2, 9):
        gaps = {1e-4: [], 1e-5: []}
        for _ in range(100):
            q = random_rates(m)
            pi = stationary(q)
            f, g = rng.normal(size=m), rng.normal(size=m)
            L = generator(q)
            for tau in gaps:
                fd = ((pi * f) @ expm_apply(L, g, tau) - (pi * f) @ expm_apply(L, g, -tau)) / (2.0 * tau)
                gaps[tau].append(abs(fd - lag_rate(q, pi, f, g)))
        a, b = max(gaps[1e-4]), max(gaps[1e-5])
        print(f"   {m}     {a:.1e}     {b:.1e}     {a / b:.0f}")


if __name__ == "__main__":
    for part in (part_a, part_b, part_c, part_d, part_e, part_f, part_g, part_h, part_d1_followup):
        part()
        print()
