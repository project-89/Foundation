"""Synthetic check of measure() and of the report's arithmetic: a key that follows the model exactly."""
import os, sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import key_step as ks
RHO, A, W, HS = 2.572e-5, 1.01, 64, 146.0
rng = np.random.default_rng(7)
cue = rng.uniform(0, 2 * np.pi, W); pat = np.exp(1j * cue); c = np.conj(pat) / np.sqrt(W)
qm = np.linalg.qr(rng.normal(size=(W, 25)) + 1j * rng.normal(size=(W, 25)))[0]
def off_dir():
    v = rng.normal(size=W) + 1j * rng.normal(size=W); v -= np.vdot(c, v) * c
    return v / np.linalg.norm(v)
ints, flts, start, end = [], [], [], []
for h, n in enumerate(np.linspace(2500, 9000, 8)):
    r = A / n + RHO * n
    x = c + np.sqrt(r) * off_dir(); w = n * HS * np.linalg.norm(x)     # along-cue size n hearings
    def tab():
        a, o = ks.split(x, pat); return (h, 20, w / HS, abs(a) ** 2, np.linalg.norm(o) ** 2, np.linalg.norm(o) ** 2 / abs(a) ** 2, 1)
    start.append(tab())
    for k in range(int(sys.argv[3])):
        for kind in (1, 0):
            x0, w0 = x.copy(), w
            if kind == 1:
                x = x + np.sqrt(3 * RHO) * off_dir() * abs(np.vdot(c, x))
            else:
                t = w * x / np.linalg.norm(x); al = np.vdot(c, t)
                t = t + HS * (al / abs(al)) * (c + np.sqrt(A) * off_dir())
                w = np.linalg.norm(t); x = t / w * np.linalg.norm(x0)
            m, _ = ks.measure(x0, x, w0, w, kind, pat, qm, None, None)
            m["n0"], m["n1"] = w0 / HS, w / HS
            m["r0"], m["r1"] = m["o0"] / m["a0"], m["o1"] / m["a1"]
            ints.append((k, kind, h, 20, 20, 1, 1, 1)); flts.append(tuple(m[q] for q in ks.EV_FLT))
    end.append(tab())
np.savez_compressed(sys.argv[2] + ".steps.npz", ints=np.asarray(ints), floats=np.asarray(flts), int_names=np.asarray(ks.EV_INT),
                    float_names=np.asarray(ks.EV_FLT), start=np.asarray(start, float), end=np.asarray(end, float), K=8)
