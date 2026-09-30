#!/usr/bin/env python3
"""Multi-pattern substrate test v2 (v1 recall measure was contaminated: C = 0 scored 0.58-0.62 by cue persistence).
Multi-pattern substrate test (theory scratch, 2026-09-29; creditless).
QUESTION (before running): can a substrate ACCUMULATE patterns (retain earlier ones while capturing new ones cheaply),
and what does that take? Prediction: a local lattice holds about one pattern (little accumulation); a dense substrate
holds several; a structured family (shared base) makes capture cheap (transfer) but may blur items (the
pattern-separation trade-off). FALSIFIERS: dense shows no better retention than local; structured shows no transfer.
Substrate: N = 64 phase oscillators z = e^{i theta}, Hermitian complex couplings C (zero diagonal),
dtheta_i/dt = Im(conj(z_i) sum_j C_ij z_j) + noise. 'local' masks C to the 8x8 nearest-neighbour lattice; 'dense' is
all-to-all. EP teacher: an episode starts from a CUE of the target (30% of sites randomized), free settle S steps
(<z_i conj z_j>_F), nudged settle S steps (beta sin(phi_i - theta_i) on all sites; <.>_N);
C += eta (N - F) / beta, projected to Hermitian and masked; |C_ij| capped at CMAX.
Capture criterion: cued recall overlap |mean e^{i(theta - phi)}| >= 0.8 after a free settle from a fresh cue, on 3
consecutive episodes; limit MAXEP. After each capture: cued recall of every earlier pattern (retention).
Families of 8 patterns: 'structured' (shared random base; each item re-draws a random 25% of the sites) and 'unrelated'
(independent random phases)."""
import json, os
import numpy as np

N, SIDE = 64, 8
BETA, ETA, S, DT, TNOISE, CMAX = 1.0, float(os.environ.get("ETA_EP", "0.05")), 100, 0.05, 0.02, 1.0
MAXEP, NPAT = int(os.environ.get("MAXEP", "150")), int(os.environ.get("NPAT", "8"))
xs, ys = np.divmod(np.arange(N), SIDE)
LOCAL = ((np.abs(xs[:, None] - xs[None, :]) + np.abs(ys[:, None] - ys[None, :])) == 1).astype(float)
DENSE = 1.0 - np.eye(N)


def settle(th, C, rng, steps, phi=None):
    for _ in range(steps):
        z = np.exp(1j * th)
        vel = np.imag(np.conj(z) * (C @ z))
        if phi is not None:
            vel = vel + BETA * np.sin(phi - th)
        th = th + DT * vel + np.sqrt(2 * TNOISE * DT) * rng.standard_normal(N)
    return th


def corr(th):
    z = np.exp(1j * th)
    return np.outer(z, np.conj(z))


def cue(phi, rng):
    th = phi.copy(); m = rng.random(N) < 0.3
    th[m] = rng.uniform(-np.pi, np.pi, m.sum())
    return th


def overlap(th, phi):
    return float(np.abs(np.mean(np.exp(1j * (th - phi)))))


def recall(C, phi, rng):
    return overlap(settle(cue(phi, rng), C, rng, 2 * S), phi)



NCUE = 4


def completion(C, phi, rng, dmask=None, ncue=NCUE):
    """Pattern completion: overlap on the cue-RANDOMIZED sites only, after removing the global phase offset fixed by the
    kept sites (U(1) gauge). Pooled over ncue cues. Chance ~ 1/sqrt(pooled sites) ~ 0.1-0.2. With dmask, also the
    overlap on randomized sites that are DISTINCTIVE for this item (item-specific memory; the shared base does not help)."""
    allr, dist = [], []
    for _ in range(ncue):
        th = phi.copy(); m = rng.random(N) < 0.3
        th[m] = rng.uniform(-np.pi, np.pi, m.sum())
        th = settle(th, C, rng, 2 * S)
        c = np.angle(np.mean(np.exp(1j * (th - phi))[~m]))
        d = np.exp(1j * (th - phi - c))
        allr.append(d[m])
        if dmask is not None:
            dist.append(d[m & dmask])
    a = float(np.abs(np.mean(np.concatenate(allr))))
    b = float(np.abs(np.mean(np.concatenate(dist)))) if dmask is not None and sum(len(x) for x in dist) else None
    return a, b


def ep_episode(C, phi, mask, rng):
    th = settle(cue(phi, rng), C, rng, S)
    F = corr(th); thn = th.copy(); energy = 0.0
    for _ in range(S):
        z = np.exp(1j * thn)
        vel = np.imag(np.conj(z) * (C @ z)); push = BETA * np.sin(phi - thn)
        energy += float(np.sum(push * (vel + push))) * DT
        thn = thn + DT * (vel + push) + np.sqrt(2 * TNOISE * DT) * rng.standard_normal(N)
    C = C + ETA * (corr(thn) - F) / BETA
    C = 0.5 * (C + np.conj(C.T)) * mask
    mag = np.abs(C); C = np.where(mag > CMAX, C * (CMAX / np.maximum(mag, 1e-12)), C)
    return C, energy


def capture(C, phi, mask, rng, rehearse=()):
    """EP until completion >= 0.8 on 3 consecutive checks. rehearse: earlier targets; after each new-item episode one EP
    episode on a random earlier target (ORACLE rehearsal = interleaved training; its cost is counted)."""
    streak, energy, eps = 0, 0.0, 0
    for ep in range(1, MAXEP + 1):
        C, e = ep_episode(C, phi, mask, rng); energy += e; eps += 1
        if rehearse:
            C, e = ep_episode(C, rehearse[rng.integers(len(rehearse))], mask, rng); energy += e; eps += 1
        streak = streak + 1 if completion(C, phi, rng, ncue=2)[0] >= 0.8 else 0
        if streak >= 3:
            return C, eps, round(energy, 1), True
    return C, eps, round(energy, 1), False


def family(kind, rng):
    if kind == "unrelated":
        return [rng.uniform(-np.pi, np.pi, N) for _ in range(NPAT)], [np.ones(N, bool)] * NPAT
    base = rng.uniform(-np.pi, np.pi, N)
    out, masks = [], []
    for _ in range(NPAT):
        p = base.copy(); m = rng.random(N) < 0.25
        p[m] = rng.uniform(-np.pi, np.pi, m.sum()); out.append(p); masks.append(m)
    return out, masks


def hebb(pats, mask, g=2.0):
    """Analytic superposition (phase Hopfield / Aoyagi-type): C = g/deg * sum_k z_k z_k^H, masked. No learning cost."""
    deg = mask.sum(1, keepdims=True)
    C = sum(np.outer(np.exp(1j * p), np.exp(-1j * p)) for p in pats)
    return g * C * mask / deg


def run(sub, fam, arm):
    mask = LOCAL if sub == "local" else DENSE
    pats, dm = family(fam, np.random.default_rng([7171, 1 if fam == "structured" else 2]))
    C = np.zeros((N, N), complex); rows = []
    for n, phi in enumerate(pats):
        if arm == "hebb":
            C, ep, e, ok = hebb(pats[:n + 1], mask), 0, 0.0, None
        else:
            C, ep, e, ok = capture(C, phi, mask, np.random.default_rng([7171, 3, n]), tuple(pats[:n]) if arm == "rehearse" else ())
        ret = [completion(C, pats[j], np.random.default_rng([7171, 4, n, j]), dm[j] if fam == "structured" else None) for j in range(n + 1)]
        allc = [round(a, 2) for a, _ in ret]; dist = [round(b, 2) for _, b in ret] if fam == "structured" else None
        rows.append({"item": n, "episodes": ep, "energy": e, "captured": ok, "completion": allc, "distinctive": dist})
        print(f"  item {n}: ep={ep:3d} E={e:7.1f} {ok} | completion 0..{n}: {allc}" + (f" | distinctive: {dist}" if dist else ""), flush=True)
    return rows


if __name__ == "__main__":
    out = {}
    Z = np.zeros((N, N), complex)
    for fam in ["structured", "unrelated"]:
        pats, dm = family(fam, np.random.default_rng([7171, 1 if fam == "structured" else 2]))
        nb = [completion(Z, p, np.random.default_rng([9, i]), dm[i] if fam == "structured" else None) for i, p in enumerate(pats)]
        print(f"NULL (C=0) {fam}: completion {np.mean([a for a, _ in nb]):.2f}" + (f" distinctive {np.mean([b for _, b in nb]):.2f}" if fam == "structured" else ""), flush=True)
    for arm in os.environ.get("ARMS", "seq,rehearse,hebb").split(","):
        for sub in os.environ.get("SUBS", "local,dense").split(","):
            for fam in os.environ.get("FAMS", "structured,unrelated").split(","):
                print(f"== arm={arm} substrate={sub} family={fam}", flush=True)
                out[f"{arm}/{sub}/{fam}"] = run(sub, fam, arm)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("OUT", "multi_pattern.json")), "w"), indent=1)
