"""Physics invariants for the v0.5 amplitude body. Run: python3 smoke_physics.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(1, os.path.dirname(HERE))
import numpy as np
from organism import Body, Organism, drift, energy, mu_g_vectors, project

rng = np.random.default_rng(0)
for body in (Body(), Body(g_h=1.0, s6_h=1.0, lam=0.3), Body(mu_h=0.5, lam=1.0), Body(gaussian=True, lam=0.0)):
    org = Organism.grow(body, [1], [1])
    N = body.n
    C = project(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)), org.mask, True, 6.0) * 0.3
    mu, g, s = mu_g_vectors(body); mi = body.module_index()
    w = (rng.normal(size=(1, N)) + 1j * rng.normal(size=(1, N))) * 0.7
    E = lambda v: energy(v, C, mu, g, s, body.lam, mi, body.modules)[0]
    h = 1e-6
    num = np.array([-((E(w + h * e) - E(w - h * e)) + 1j * (E(w + 1j * h * e) - E(w - 1j * h * e))) / (2 * h)
                    for e in np.eye(N)[:, None, :]])
    assert np.allclose(drift(w, C, mu, g, s, body.lam, mi, body.modules)[0], num, atol=1e-5), "drift != -2 dH/dconj(w)"
    v = w.copy(); e0 = E(v)
    for _ in range(200):
        v = v + 0.005 * drift(v, C, mu, g, s, body.lam, mi, body.modules)
    assert E(v) <= e0 + 1e-9, "noiseless flow raised the energy"
    print(body.g_h, body.lam, "gradient ok; energy", round(e0, 3), "->", round(E(v), 3))
print("PHYSICS OK")
