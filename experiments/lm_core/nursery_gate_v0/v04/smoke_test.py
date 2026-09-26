"""Invariants for organism v0.4 (about half a minute). Run: python3 smoke_test.py"""
import hashlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))

import numpy as np  # noqa: E402

from instrument import CANON_SHA256, measure  # noqa: E402
from learners import GatedEP, r0  # noqa: E402
from organism import Body, Organism, decode, drift, energy, project  # noqa: E402
from world import make_world  # noqa: E402

# 1. vendored canon instrument is byte-identical to the recorded source
assert hashlib.sha256(open(os.path.join(HERE, "canon_metrics.py"), "rb").read()).hexdigest() == CANON_SHA256

# 2. R0 = I1/I0: canonical tau* = R0(2/pi) = 0.30320246, R0(0) = 0, R0(K) ~ K/2 for small K
assert abs(r0(np.array(2 / np.pi)) - 0.30320246) < 1e-8
assert r0(np.array(0.0)) == 0.0 and abs(r0(np.array(1e-4)) - 5e-5) < 1e-9
assert abs(r0(np.array(6.0)) - 0.9126) < 1e-3

# 3. Hermitian drift is still -dH/dtheta (body code unchanged apart from the P-L switch)
rng = np.random.default_rng(0)
N = 40
C = project(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)), ~np.eye(N, dtype=bool), True, 6.0)
th = rng.uniform(-np.pi, np.pi, (1, N))
num = np.array([(energy(th + e, C) - energy(th - e, C))[0] / 2e-6 for e in np.eye(N)[:, None, :] * 1e-6])
assert np.allclose(drift(th, C)[0], -num, atol=1e-5)

# 4. no-direct-P-L body: no P-L bonds, exact checkpoint round trip
body = Body(n_hidden=32, modules=4, hermitian=True, direct_pl=False)
org = Organism.grow(body, [1, 2], [1, 3])
assert not org.mask[0:16, 16:32].any() and not org.mask[16:32, 0:16].any()
raw = org.checkpoint_bytes()
assert Organism.from_checkpoint(raw).checkpoint_bytes() == raw

# 5. a gated write touches only bonds between the addressed module and P, L or itself
w = make_world(1)
n, m = w.present(0, np.random.default_rng(1), 1)
lr = GatedEP(mismatch=False)
before = org.C.copy()
lr.episode(org, 0, n, m, w.consequence(0), w)
cue, mod, wrote = lr.log[-1]
assert wrote == 1
changed = np.abs(org.C - before) > 0
allowed = lr.write_mask(org, mod)
assert changed.any() and not (changed & ~allowed).any(), "gated write escaped its module scope"
assert not changed[0:16, 0:16].any() and not changed[16:32, 16:32].any()
print(f"gated write: module {mod}, {int(changed.sum())} bonds changed, all inside scope")

# 6. mismatch gate: when the organism already answers with the observed consequence, nothing is written
org2 = Organism.grow(body, [4], [4, 1])
clone = Organism.from_checkpoint(org2.checkpoint_bytes())
g = GatedEP(mismatch=True)
free, *_ = g._phases(clone, n, m, w.consequence(0))
pred = int(np.bincount(decode(free[:, 16:32], w.outcome_codes), minlength=4).argmax())
before2 = org2.C.copy()
g.episode(org2, 0, n, m, w.outcome_codes[pred], w)
assert g.log[-1][2] == 0 and np.array_equal(org2.C, before2), "mismatch gate wrote on a correct answer"

# 7. CLR on a real bond is exactly the canonical per-bond law  dK = eta_c (<cos(dphi)> R0(K) - 2K/r)
o3 = Organism.grow(Body(n_hidden=8, modules=2, hermitian=False, direct_pl=False), [5], [5, 1])
g3 = GatedEP(clr=True, eta_clr=0.1, r_clr=6.0)
s_to = np.random.default_rng(3).uniform(-np.pi, np.pi, (16, 2, o3.N))
W = g3.write_mask(o3, 0)
new = g3.clr_step(o3, s_to, W)
i, j = np.argwhere(W & (np.abs(o3.C) > 1e-9))[0]
K = float(np.real(o3.C[i, j]))
th = s_to.reshape(-1, o3.N)
cosd = float(np.mean(np.cos(th[:, j] - th[:, i]))) * np.sign(K)
expect = abs(K) + 0.1 * (cosd * r0(np.array(abs(K))) - 2 * abs(K) / 6.0)
assert abs(abs(new[i, j]) - expect) < 1e-10 and abs(np.imag(new[i, j])) < 1e-12

# 8. instrument (incl. hidden NPD and lock radius) runs; timing
t = time.time(); cap = measure(org, w, 1, 0); t_meas = time.time() - t
assert "NPD_hidden" in cap["cue_hidden"] and "lock_radius" in cap["rest_hidden"]
t = time.time(); GatedEP(clr=True).episode(org, 0, n, m, w.consequence(0), w); t_ep = time.time() - t
print(f"gated+clr episode {t_ep:.2f}s, readout {t_meas:.2f}s; rest hidden {cap['rest_hidden']}")
print("SMOKE OK")
