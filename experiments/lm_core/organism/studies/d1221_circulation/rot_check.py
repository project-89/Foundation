"""Part I of the circulation check: the rotated pull (pure mathematics; no organism).

The extra drift is v = c J drift, with J a constant table that changes sign when its indices are swapped. Expectations
were written in expectations.md (part I) before this file was written or run.
usage: python3 rot_check.py"""
import numpy as np

from circ_check import drift, energy, fp_residual

rng = np.random.default_rng(20261111)
T = 0.7
STEP = 1e-6


def draw(n):
    K = rng.normal(size=(n, n))
    np.fill_diagonal(K, 0.0)
    a = rng.uniform(0.5, 1.5, size=n)
    J = rng.normal(size=(n, n))
    J = J - J.T
    M = rng.normal(size=(n, n))
    M = M + M.T
    np.fill_diagonal(M, 0.0)
    return K, a, J, M, rng.uniform(0.0, 2.0 * np.pi, size=n)


def divergence(vfun, phi):
    tot = 0.0
    for i in range(len(phi)):
        up, dn = phi.copy(), phi.copy()
        up[i] += STEP
        dn[i] -= STEP
        tot += (vfun(up)[i] - vfun(dn)[i]) / (2 * STEP)
    return tot


def main():
    print("I. THE ROTATED PULL (v = c J drift; 100 draws for each size; T = 0.7; step 1e-6)")
    print("   worst value over the draws and the three strengths, each divided by its stated tolerance (a hit is <= 1)")
    print("   size  I1 power   I2 divergence   I3 residual   I7a 1 - least singular value   I7b fall")
    rows = []
    for n in range(2, 7):
        w1 = w2 = w3 = w7a = w7b = 0.0
        r4, r5, r6p, r6r, same = [], [], [], [], 0.0
        for _ in range(100):
            K, a, J, M, phi = draw(n)
            dr = drift(K, a, phi)
            rho = np.exp(-energy(K, a, phi) / T)
            for c in (0.1, 1.0, 10.0):
                vfun = lambda x, c=c: c * (J @ drift(K, a, x))
                v = vfun(phi)
                l1 = np.abs(v).sum()
                w1 = max(w1, abs(v @ dr) / (1e-12 * (1 + l1 * np.abs(dr).sum())))
                w2 = max(w2, abs(divergence(vfun, phi)) / (1e-6 * (1 + l1)))
                w3 = max(w3, abs(fp_residual(vfun, K, a, phi, T, eps=STEP)) / (1e-6 * rho * (1 + l1)))
                sv = np.linalg.svd(np.eye(n) + c * J, compute_uv=False).min()
                w7a = max(w7a, (1.0 - sv) / 1e-12)
                w7b = max(w7b, abs(dr @ (dr + v) - dr @ dr) / (1e-12 * (dr @ dr)))
            v = J @ dr
            r4.append(np.linalg.norm(v) / np.linalg.norm(dr))
            r5.append(np.linalg.norm(v - v.mean()) / np.linalg.norm(v))
            same = max(same, np.abs(v - v.mean()).max())
            mfun = lambda x: M @ drift(K, a, x)
            r6p.append(abs((M @ dr) @ dr))
            r6r.append(abs(fp_residual(mfun, K, a, phi, T, eps=STEP)) / rho)
        print(f"   {n}     {w1:.2e}   {w2:.2e}        {w3:.2e}      {w7a:.2e}                     {w7b:.2e}")
        rows.append((n, np.median(r4), np.median(r5), same, np.median(r6p), np.median(r6r)))
    print("   size  I4 median |J drift| / |drift|   I5 median |v - mean v| / |v| (largest |v_i - mean v|)"
          "   I6 control: median |power|, median |residual| / rho")
    for n, m4, m5, same, m6p, m6r in rows:
        print(f"   {n}     {m4:.3f}                         {m5:.3e} ({same:.1e})"
              f"                              {m6p:.3f}, {m6r:.3f}")


if __name__ == "__main__":
    main()
