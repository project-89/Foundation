#!/usr/bin/env python3
"""C1 (dev, theory check): is the triadic organ's ~0.45 ceiling at 24 cues REPRESENTATIONAL or a LEARNING limit?

The organ T (organism_w1.py) drives each output unit i by sum_{j<k} T[i, jk] w_j w_k: a complex linear map from the
120 pairwise products of the sensory phasors (phi_jk = w_j w_k, zero where a site is masked) onto the 16 L units, with
|T_ijk| <= t_cap = 0.5. Treating the organ's answer as the phase pattern of that drive (decoded like the mouth:
global-phase-invariant best match over the action codes), compare on W1's own cues and noise (kappa 4, 1/3 masked):
  LS     optimal linear readout: ridge least squares on noisy training presentations, rescaled into the cap
  HEBB   correlation (outer-product) memory T = sum_c code_{a(c)} conj(mean phi_c), rescaled into the cap
  (a first version also printed an analytic crosstalk LAW column; its normalization was wrong (predicted ~1.0
  everywhere) and it was removed; `law()` is kept only for the record)
  LAW    correlation-memory crosstalk prediction from canon R0: per-cue feature signal f^2 R0^2 (pair present iff both
         sites observed and noise-attenuated), crosstalk from the other M-1 stored keys ~ Gram entries of random
         120-dim phasor keys (AddressedBankInterference: readout = payload + Gram-weighted crosstalk)
against the organism's measured organ-only accuracy (D9 base: 0.825 at 12 cues, 0.395 at 24; registered v0.6 organ
A24 0.473). If LS is near 1 where the organism is near 0.45, the ceiling is the LEARNING RULE, not the organ."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "w1"), os.path.dirname(HERE)]
from world1 import make_bandit_world  # noqa: E402
from scipy_free_bessel import iv_ratio  # noqa: E402

IU, JU = np.triu_indices(16, 1)
T_CAP = 0.5
TRAIN_PER_CUE, TEST_PER_CUE = 96, 48     # W1 per_cue 96 training presentations; held-out fresh presentations


def feats(world, cues, rng, n):
    X, y = [], []
    for c in cues:
        noisy, mask = world.present(c, rng, n)
        w = np.where(mask, np.exp(1j * noisy), 0.0)
        X.append(w[:, IU] * w[:, JU]); y += [world.rule[c]] * n
    return np.concatenate(X), np.array(y)


def decode(drive, codes):
    th = np.angle(drive)
    return np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).argmax(axis=1)


def capped(T):
    return T * min(1.0, T_CAP / np.abs(T).max())


def run(seed, M, rng):
    world = make_bandit_world(seed, n_a=M)
    cues = world.cues("A"); codes = world.action_codes
    Xtr, ytr = feats(world, cues, rng, TRAIN_PER_CUE)
    Xte, yte = feats(world, cues, rng, TEST_PER_CUE)
    Y = np.exp(1j * codes[ytr])                                   # targets: the action code phasors on L
    lam = 1.0
    T_ls = np.linalg.solve(Xtr.conj().T @ Xtr + lam * np.eye(Xtr.shape[1]), Xtr.conj().T @ Y).T   # (16, 120)
    T_hb = sum(np.exp(1j * codes[world.rule[c]])[:, None] * np.conj(Xtr[ytr == world.rule[c]][:0].sum(0) +
               Xtr[np.repeat(cues, TRAIN_PER_CUE) == c].mean(0))[None, :] for c in cues)
    acc = {}
    for name, T in (("LS", T_ls), ("HEBB", T_hb)):
        acc[name] = float(np.mean(decode(Xte @ capped(T).T, codes) == yte))
    return acc


def law(M, d_feat=120, f=11 / 16, R0=None, n_codes=4, trials=20000, rng=None):
    """Monte-Carlo of the correlation-memory crosstalk law with canon attenuation: query features of the correct key
    carry signal a = f^2 R0^2 per pair; each of the other M-1 stored keys adds a random-phase Gram term of scale
    sqrt(f^2/d) relative to the stored key norm; query noise adds variance f^2 (1 - R0^4) per pair. Decoding over
    n_codes random 16-site codes by global-phase-invariant match."""
    a = f**2 * R0**2
    codes = rng.uniform(-np.pi, np.pi, (n_codes, 16))
    ok = 0
    for _ in range(trials // 200):
        B = 200
        lab = rng.integers(n_codes, size=B)
        others = rng.integers(n_codes, size=(B, M - 1))
        sig = a * np.exp(1j * codes[lab])                                    # (B, 16)
        g = (rng.standard_normal((B, M - 1)) + 1j * rng.standard_normal((B, M - 1))) * np.sqrt(f**2 * a / (2 * d_feat))
        cross = np.einsum("bm,bmi->bi", g, np.exp(1j * codes[others]))
        qn = (rng.standard_normal((B, 16)) + 1j * rng.standard_normal((B, 16))) * np.sqrt(f**2 * (1 - R0**4) * a / (2 * d_feat))
        ok += np.sum(decode(sig + cross + qn, codes) == lab)
    return ok / (trials // 200 * 200)


if __name__ == "__main__":
    rng = np.random.default_rng(20261008)
    R0 = iv_ratio(1, 4.0)
    print(f"{'M':>3s} | {'LS (optimal linear, capped)':>28s} | {'HEBB (correlation)':>18s} | organism organ-only")
    meas = {12: "0.825 (D9 base)", 24: "0.395 (D9 base) / 0.473 (v0.6 organ, registered)"}
    for M in (6, 12, 18, 24):                       # W1's ladder pool caps at 24 cues
        res = [run(s, M, rng) for s in (101, 102, 103, 104)]
        ls, hb = np.mean([r["LS"] for r in res]), np.mean([r["HEBB"] for r in res])
        print(f"{M:3d} | {ls:28.3f} | {hb:18.3f} | {meas.get(M, '')}")
