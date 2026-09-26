"""Invariants for organism v0.3 (about a minute). Run: python3 smoke_test.py"""
import hashlib
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))

import numpy as np  # noqa: E402

from instrument import CANON_SHA256, measure  # noqa: E402
from learners import EPShared  # noqa: E402
from organism import Body, Organism, drift, energy, project  # noqa: E402
from world import make_world  # noqa: E402

# 1. vendored canon instrument is byte-identical to the recorded source
assert hashlib.sha256(open(os.path.join(HERE, "canon_metrics.py"), "rb").read()).hexdigest() == CANON_SHA256

# 2. Hermitian drift is exactly -dH/dtheta
rng = np.random.default_rng(0)
N = 40
C = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
C = project(C, ~np.eye(N, dtype=bool), True, 6.0)
th = rng.uniform(-np.pi, np.pi, (1, N))
num = np.array([(energy(th + e, C) - energy(th - e, C))[0] / 2e-6 for e in np.eye(N)[:, None, :] * 1e-6])
assert np.allclose(drift(th, C)[0], -num, atol=1e-5), "drift != -dH/dtheta (Hermitian)"

# 3. a real coupling reproduces the v0.2 drift and energy exactly
spec = importlib.util.spec_from_file_location("organism_v02", os.path.join(os.path.dirname(HERE), "organism.py"))
v02 = importlib.util.module_from_spec(spec)
sys.modules["organism_v02"] = v02
spec.loader.exec_module(v02)
K = rng.normal(size=(32, 32)); K = (K + K.T) / 2; np.fill_diagonal(K, 0)
th = rng.uniform(-np.pi, np.pi, (3, 32))
assert np.allclose(drift(th, K.astype(complex)), v02.drift(th, K), atol=1e-12), "real case != v0.2 drift"
H02 = -0.5 * np.sum(K * np.cos(th[0][:, None] - th[0][None, :]))
assert abs(energy(th[:1], K.astype(complex))[0] - H02) < 1e-10, "real case != v0.2 energy"

# 4. structure invariants and exact checkpoint round trip for every body
for body in (Body(), Body(hermitian=True), Body(n_hidden=32), Body(n_hidden=32, hermitian=True),
             Body(n_hidden=32, modules=4), Body(n_hidden=32, modules=4, hermitian=True)):
    org = Organism.grow(body, [1, 2], [1, 3])
    assert (org.mask == org.mask.T).all() and not org.mask.diagonal().any()
    assert np.allclose(org.C, np.conj(org.C.T)) and not np.any(org.C[~org.mask])
    if not body.hermitian:
        assert not np.any(np.imag(org.C))
    raw = org.checkpoint_bytes()
    assert Organism.from_checkpoint(raw).checkpoint_bytes() == raw, f"checkpoint not byte-exact: {body.name()}"
mod = Organism.grow(Body(n_hidden=32, modules=4), [1, 2], [1, 3])
hh = mod.mask[32:, 32:]
between = sum(hh[a, b] for a in range(32) for b in range(32) if a // 8 != b // 8) // 2
assert 1 <= between <= 12 and hh[:8, :8].sum() == 56, "modular mask wrong"

# 5. the real update is exactly the real part of the Hermitian update (same state, same noise)
w = make_world(1)
n, m = w.present(0, np.random.default_rng(1), 1)
o_r = Organism.grow(Body(n_hidden=8), [5, 5], [5, 6])
o_h = Organism(body=Body(n_hidden=8, hermitian=True), C=o_r.C.copy(), mask=o_r.mask.copy(),
               rng=np.random.default_rng([5, 6]))
EPShared().episode(o_r, 0, n, m, w.consequence(0), w)
EPShared().episode(o_h, 0, n, m, w.consequence(0), w)
assert np.allclose(np.real(o_h.C), o_r.C, atol=1e-12) and np.abs(np.imag(o_h.C)).max() > 0

# 6. EP learns one association on the flat real and flat Hermitian bodies
for body in (Body(), Body(hermitian=True)):
    org = Organism.grow(body, [9], [9, 1]); lr = EPShared(); r = np.random.default_rng(1)
    for _ in range(12):
        n, m = w.present(0, r, 1); lr.episode(org, 0, n, m, w.consequence(0), w)
    n, m = w.present(0, r, 32)
    acc = float(np.mean(lr.respond(org, 0, n, m, w) == w.rule[0]))
    print(f"{body.name()}: single-cue acc after 12 EP episodes = {acc:.2f}")
    assert acc > 0.6, "EP did not learn one association"

# 7. the instrument runs, and timing for the operating plan
org = Organism.grow(Body(n_hidden=32, modules=4, hermitian=True), [2], [2, 1])
t = time.time(); cap = measure(org, w, 1, 0); t_meas = time.time() - t
assert np.isfinite(cap["cue"]["C"]) and np.isfinite(cap["rest"]["C"])
t = time.time(); EPShared().episode(org, 0, n[:1], m[:1], w.consequence(0), w); t_ep = time.time() - t
print(f"modular-herm: one EP episode {t_ep:.2f}s, one capital readout {t_meas:.2f}s; readout {cap['rest']}")
print("SMOKE OK")
