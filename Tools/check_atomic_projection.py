"""Independent numerical cross-checks for the saved atomic transfer diagnostic.

Use real/imaginary amplitudes and project by spherical quadrature instead of pair
differences, spherical Bessel functions or the analytic tensor norm. Reads only.
"""
import json

import numpy as np
from scipy.special import i0, i1

import atomic_residue_transfer as audit


def check_projections(raw):
    q, factors = audit.load_factors()
    np.testing.assert_array_equal(q, raw["q_inv_angstrom"])
    z, w = np.polynomial.legendre.leggauss(80)
    phi = np.arange(160) * np.pi / 80
    rho = np.sqrt(1 - z*z)
    u = np.stack([np.outer(rho, np.cos(phi)), np.outer(rho, np.sin(phi)),
                  np.outer(z, np.ones(160))], axis=-1).reshape(-1, 3)
    w = w.repeat(160) / 320
    p = (u[:, :, None] * u[:, None, :] - np.eye(3)/3).reshape(-1, 9)
    largest, count = 0., 0
    for target in audit.PANEL:
        for row, (site, res, atoms, pos) in zip(raw["sites"][target], audit.sites(target), strict=True):
            audit.require((row["site"], row["residue"], row["count"]) == (site, res, len(atoms)),
                          "site identity mismatch")
            if len(atoms) < 2:
                continue
            weights = np.stack([factors[e] for e in atoms], axis=-1)
            phase = u @ pos.T
            saved = np.array(row["loss"])
            for j, k in enumerate(q):
                f = weights[:, j, :]
                a = np.cos(k*phase) @ f.T
                b = np.sin(k*phase) @ f.T
                intensity = a*a + b*b
                contrast = intensity / (w @ intensity) - 1.
                # Orthogonal projection onto the five traceless quadratic modes.
                pred = 7.5 * (p @ (p.T @ (contrast*w[:, None])))
                ref = contrast[:, 0]
                losses = np.r_[w @ ref**2, w @ (ref[:, None] - pred)**2,
                               w @ (ref**2 + pred[:, 1]**2)]
                np.testing.assert_allclose(losses, saved[:, j], rtol=0, atol=1e-8)
                largest = max(largest, float(np.max(abs(losses - saved[:, j]))))
                count += 1
    print(f"{count} site/momentum combinations, maximum absolute loss discrepancy {largest:.4g}")


def check_cross_response():
    # Two abstract hidden states, with a common, opposite or indifferent preference.
    beta, eta, K, L, A, B, r = 1.7, 0.8, 1.4, 2.3, 0.9, 1.2, 6.
    a = np.array([0.2, 0.9])
    for b in (a, a[::-1], np.full(2, 0.5)):
        def velocity(l):
            e = (np.array([0., 0.3]) + A*(K*K/r - a*np.log(i0(K)))
                 + B*(l*l/r - b*np.log(i0(l))))
            w = np.exp(-beta*e)
            p = w/w.sum()
            return eta*((p@a)*i1(K)/i0(K) - 2*K/r), p

        h = 1e-5
        finite = (velocity(L+h)[0] - velocity(L-h)[0]) / (2*h)
        _, p = velocity(L)
        cov = (p[0]*p[1])*(a[1]-a[0])*(b[1]-b[0])
        expected = eta*beta*B*(i1(K)/i0(K))*(i1(L)/i0(L))*cov
        np.testing.assert_allclose(finite, expected, rtol=0, atol=1e-9)
        print(f"Cross derivative {finite:.8g}, expected {expected:.8g}")


if __name__ == "__main__":
    check_cross_response()
    check_projections(json.loads((audit.DOC / "transfer.json").read_bytes())["raw"])
