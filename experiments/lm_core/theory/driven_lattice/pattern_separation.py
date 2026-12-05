#!/usr/bin/env python3
"""Pattern-separation layer (driven-lattice §7; theory scratch 2026-09-29; creditless).

QUESTION (stated before running): §6 found that a dense associative phase store keeps a structured family's gist but
loses its individuals, and that fast sequential learning overwrites. Does a DG-like separation stage on the RAW cue
(fixed random complex expansion 64 -> M, then k-winners-take-all sparse phasor code) let the store keep individuals and
reduce interference, beyond what expansion alone (same M units, dense code) gives?

Canon constraint honoured: DG-FAILS-INFO-ABSENT (062cd398) -- separation on the SETTLED state fails because settling is a
lossy contraction; so the separation stage here acts on the raw observed cue. No growth (GROWTH-HELPS(coarse)/
PLACEMENT-UNRESOLVED is left for later).

PREDICTION: the sparse DG code (a) lowers pairwise code overlap within the structured family, (b) raises distinctive
recall and identity accuracy for the structured family above direct64 AND above dense256, (c) raises capacity / cuts
sequential interference for unrelated items. Expected cost: gist completion may fall (binding vs separation).
FALSIFIERS: (1) DG no better than dense256 on distinctive recall / identity (units, not sparsity, did it); (2) DG no
better than direct64 on either family; (3) DG does not lower code overlap.

Codes: direct64 (identity, all 64 active = §6), dense256 (expansion, all active, matched units), dg256 (expansion + k-WTA).
Store dynamics on the code units: z = a e^{i theta}; field h = C z + LAMBDA z (+ BETA s_target when nudged);
theta' = Im(e^{-i theta} h) + noise (the self term does not move phases); gated codes recompute a = top-k(|h|) each step
(fast inhibition). LAMBDA only makes current actives persist when recurrent drive is weak.
Learning: hebb (analytic C = g/k sum s s^H), seq (slow EP, sequential), rehearse (slow EP + one oracle replay episode of a
random earlier item per new-item episode). EP: C += eta (z_n z_n^H - z_f z_f^H)/BETA, Hermitian, zero diagonal,
|C_ij| <= 1. eta = ETA0 * 63 / (k - 1): the per-episode field change eta*degree is held at §6's slow value.
Readout (same class for every arm): Gram-corrected linear readout fit on the clean codes of the items stored so far,
c = (S^H S + 1e-3 I)^{-1} S^H z, psi = angle(P c); identity = argmax |c|. direct64 also reports the identity readout
psi = angle(z) (= §6's measure).
Run 2 (seed replication): SEED threads through family, encoder W and all rngs (SEED=7171 reproduces run 1); adds a
readout-free identity (nearest stored code by raw overlap) and a hebbcov arm (Hebbian on mean-subtracted codes, to test
whether plain superposition fails by piling up the shared component).
Measures: completion on cue-randomized sites (offset from kept sites; null ~0.1); distinctive completion on randomized
item-specific sites (structured; null ~0.22); identity accuracy (chance 1/(items stored)); code overlap before storage.
"""
import json, os, sys
from multiprocessing import Pool
import numpy as np

N, NPAT = 64, 8
BETA, S, DT, TNOISE, G_HEBB, CMAX = 1.0, 100, 0.05, 0.02, 2.0, 1.0
LAMBDA = float(os.environ.get("LAMBDA", "0.3"))
ETA0, MAXEP = float(os.environ.get("ETA0", "0.005")), int(os.environ.get("MAXEP", "400"))
M, K_DG, NCUE = int(os.environ.get("M", "256")), int(os.environ.get("K", "26")), 4
_W = {}


def Wm(seed):
    if seed not in _W:
        _W[seed] = (np.random.default_rng([seed, 5]).standard_normal((M, N)) + 1j * np.random.default_rng([seed, 6]).standard_normal((M, N))) / np.sqrt(2 * N)
    return _W[seed]


def family(kind, seed):
    rng = np.random.default_rng([seed, 1 if kind == "structured" else 2])   # identical families to §6
    if kind == "unrelated":
        return [rng.uniform(-np.pi, np.pi, N) for _ in range(NPAT)], [np.ones(N, bool)] * NPAT
    base = rng.uniform(-np.pi, np.pi, N); out, masks = [], []
    for _ in range(NPAT):
        p = base.copy(); m = rng.random(N) < 0.25
        p[m] = rng.uniform(-np.pi, np.pi, m.sum()); out.append(p); masks.append(m)
    return out, masks


def topk(h, k):
    if k >= len(h):
        return np.ones(len(h))
    a = np.zeros(len(h)); a[np.argpartition(np.abs(h), -k)[-k:]] = 1.0
    return a


def encode(code, th, seed):
    x = np.exp(1j * th)
    if code == "direct64":
        return x
    h = Wm(seed) @ x
    return topk(h, K_DG if code == "dg256" else M) * np.exp(1j * np.angle(h))


def kof(code):
    return K_DG if code == "dg256" else (N if code == "direct64" else M)


def settle(z, C, k, rng, steps, target=None):
    th, a, n = np.angle(z), np.abs(z), len(z)
    for _ in range(steps):
        zz = a * np.exp(1j * th)
        h = C @ zz + LAMBDA * zz
        if target is not None:
            h = h + BETA * target
        if k < n:
            a = topk(h, k)
        th = th + DT * np.imag(np.exp(-1j * th) * h) + np.sqrt(2 * TNOISE * DT) * rng.standard_normal(n)
    return a * np.exp(1j * th)


def cue(phi, rng):
    th = phi.copy(); m = rng.random(N) < 0.3
    th[m] = rng.uniform(-np.pi, np.pi, m.sum())
    return th, m


def readout(z, Sc, P):
    c = np.linalg.solve(Sc.conj().T @ Sc + 1e-3 * np.eye(Sc.shape[1]), Sc.conj().T @ z)
    return np.angle(P @ c), int(np.argmax(np.abs(c)))


def evaluate(C, code, j, pats, codes, dmask, rng, seed, ncue=NCUE):
    Sc, P = np.stack(codes, 1), np.exp(1j * np.stack(pats[:len(codes)], 1))
    phi, k = pats[j], kof(code)
    allr, dist, ident, idr, inn = [], [], 0, [], 0
    nrm = [np.linalg.norm(s) for s in codes]
    for _ in range(ncue):
        th, m = cue(phi, rng)
        z = settle(encode(code, th, seed), C, k, rng, 2 * S)
        inn += int(np.argmax([abs(np.vdot(s, z)) / (ns * max(np.linalg.norm(z), 1e-12)) for s, ns in zip(codes, nrm)])) == j
        psi, who = readout(z, Sc, P)
        ident += who == j
        for store, ps in ((allr, psi), (idr, np.angle(z) if code == "direct64" else None)):
            if ps is None:
                continue
            c0 = np.angle(np.mean(np.exp(1j * (ps - phi))[~m]))
            d = np.exp(1j * (ps - phi - c0))
            store.append(d[m])
            if store is allr and dmask is not None:
                dist.append(d[m & dmask])
    comp = float(np.abs(np.mean(np.concatenate(allr))))
    dis = float(np.abs(np.mean(np.concatenate(dist)))) if dmask is not None else None
    idc = float(np.abs(np.mean(np.concatenate(idr)))) if idr else None
    return comp, dis, ident / ncue, idc, inn / ncue


def ep_episode(C, phi, code, eta, rng, seed):
    k = kof(code)
    zf = settle(encode(code, cue(phi, rng)[0], seed), C, k, rng, S)
    zn = settle(zf, C, k, rng, S, target=encode(code, phi, seed))
    C = C + eta * (np.outer(zn, zn.conj()) - np.outer(zf, zf.conj())) / BETA
    C = 0.5 * (C + C.conj().T); np.fill_diagonal(C, 0)
    mag = np.abs(C)
    return np.where(mag > CMAX, C * (CMAX / np.maximum(mag, 1e-12)), C)


def job(spec):
    code, arm, fam, seed = spec
    pats, dm = family(fam, seed)
    codes_all = [encode(code, p, seed) for p in pats]
    k = kof(code); n_units = len(codes_all[0]); eta = ETA0 * 63 / (k - 1)
    C = np.zeros((n_units, n_units), complex); rows = []
    for n, phi in enumerate(pats):
        ep = 0
        if arm in ("hebb", "hebbcov"):
            st = codes_all[:n + 1]
            if arm == "hebbcov":
                mu = np.mean(st, 0); st = [s - mu for s in st] if n else st
            C = G_HEBB / k * sum(np.outer(s, s.conj()) for s in st); np.fill_diagonal(C, 0)
            ok = None
        else:
            rng = np.random.default_rng([seed, 3, n]); streak, ok = 0, False
            while ep < MAXEP:
                C = ep_episode(C, phi, code, eta, rng, seed); ep += 1
                if arm == "rehearse" and n:
                    C = ep_episode(C, pats[rng.integers(n)], code, eta, rng, seed); ep += 1
                streak = streak + 1 if evaluate(C, code, n, pats, codes_all[:n + 1], None, rng, seed, ncue=2)[0] >= 0.8 else 0
                if streak >= 3:
                    ok = True; break
        ev = [evaluate(C, code, j, pats, codes_all[:n + 1], dm[j] if fam == "structured" else None,
                       np.random.default_rng([seed, 4, n, j]), seed) for j in range(n + 1)]
        rows.append({"item": n, "episodes": ep, "captured": ok,
                     "completion": [round(e[0], 2) for e in ev],
                     "distinctive": [round(e[1], 2) for e in ev] if fam == "structured" else None,
                     "identity": [round(e[2], 2) for e in ev],
                     "identity_nn": [round(e[4], 2) for e in ev],
                     "completion_identity_readout": [round(e[3], 2) for e in ev] if code == "direct64" else None})
    return f"{code}/{arm}/{fam}/{seed}", rows


def overlaps(code, fam, seed):
    pats, _ = family(fam, seed)
    cs = [encode(code, p, seed) for p in pats]
    return float(np.mean([abs(np.vdot(cs[a], cs[b])) / (np.linalg.norm(cs[a]) * np.linalg.norm(cs[b]))
                          for a in range(NPAT) for b in range(a + 1, NPAT)]))


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    seeds = [int(s) for s in os.environ.get("SEEDS", "7171,7172,7173,7174").split(",")]
    print(f"M={M} K={K_DG} LAMBDA={LAMBDA} ETA0={ETA0} MAXEP={MAXEP} seeds={seeds}", flush=True)
    for fam in ["structured", "unrelated"]:
        print(f"code overlap ({fam}), mean over seeds: " + ", ".join(
            f"{c} {np.mean([overlaps(c, fam, s) for s in seeds]):.2f}" for c in ["direct64", "dense256", "dg256"]), flush=True)
    arms = os.environ.get("ARMS", "hebb,hebbcov,seq,rehearse").split(",")
    codes = os.environ.get("CODES", "direct64,dense256,dg256").split(",")
    specs = [(c, a, f, s) for a in arms for c in codes for f in ["structured", "unrelated"] for s in seeds]
    out = {}
    with Pool(min(len(specs), max(1, (os.cpu_count() or 4) - 2))) as pool:
        for key, rows in pool.imap_unordered(job, specs):
            out[key] = rows
            print(f"done {key} ({len(out)}/{len(specs)})", flush=True)
    json.dump(out, open(os.path.join(here, os.environ.get("OUT", "pattern_separation_seeds.json")), "w"), indent=1)
    print("\nFinal state after 8 items; per-seed mean over items, then mean [min-max] over seeds.")
    print(f"{'code/arm/family':30s} {'completion':>18s} {'distinctive':>18s} {'identity':>18s} {'identity_nn':>18s} {'episodes':>9s}")
    f = lambda v: f"{np.mean(v):.2f} [{min(v):.2f}-{max(v):.2f}]"
    for a in arms:
        for fam in ["structured", "unrelated"]:
            for c in codes:
                rs = [out[f"{c}/{a}/{fam}/{s}"] for s in seeds]
                last = [r[-1] for r in rs]
                comp = [np.mean(l["completion"]) for l in last]; idn = [np.mean(l["identity"]) for l in last]
                inn = [np.mean(l["identity_nn"]) for l in last]; eps = np.mean([sum(x["episodes"] for x in r) for r in rs])
                dis = f([np.mean(l["distinctive"]) for l in last]) if fam == "structured" else "-"
                print(f"{c + '/' + a + '/' + fam:30s} {f(comp):>18s} {dis:>18s} {f(idn):>18s} {f(inn):>18s} {eps:9.0f}", flush=True)
    print("DONE", flush=True)
