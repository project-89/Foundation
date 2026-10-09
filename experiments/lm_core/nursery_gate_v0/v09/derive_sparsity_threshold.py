#!/usr/bin/env python3
"""Derivation (sparsity threshold, no fitted parameter, no knowledge of the rule). A coherent (rule-consistent) entry
of a site-resolved correlation estimate has the full magnitude M on every training cue; a spurious entry is
inconsistent on at least one of the N_c training cues, and with Z4-valued phases its magnitude is at most
sqrt((N_c - 1)^2 + 1) / N_c * M. The consistency threshold sits between: rho*(N_c) = (1 + sqrt((N_c-1)^2+1)/N_c) / 2 of
the row maximum (row max = the coherent magnitude). N_c = number of distinct training cues (G2: 10; the organism can
estimate it from its committed-register count). Test on the reward-only digital twin (G2 and G1, dev seeds 101-104)
against the empirical lambda grid (row-MEAN relative: 2, 3, 5)."""
import numpy as np
import gate_v09 as GV, baselines_v091 as BL
G = GV.G
IU, JU = BL.IU, BL.JU


def rho_star(n_c):
    return 0.5 * (1.0 + np.sqrt((n_c - 1) ** 2 + 1) / n_c)


def phi(cue, mask):
    z = np.where(mask, np.exp(1j * cue), 0.0); return z[:, IU] * z[:, JU]


def scores(T, x, codes):
    d = T @ x; return np.abs(np.mean(np.exp(1j * (np.angle(d)[None, :] - codes)), axis=1))


def soft_mean(T, lam):
    thr = lam * np.abs(T).mean(axis=1, keepdims=True); mag = np.abs(T)
    return np.where(mag > thr, T * (1 - thr / np.maximum(mag, 1e-300)), 0)


def soft_max(T, r):
    thr = r * np.abs(T).max(axis=1, keepdims=True); mag = np.abs(T)
    return np.where(mag > thr, T * (1 - thr / np.maximum(mag, 1e-300)), 0)


def twin(w, seed, proj):
    codes = w.action_codes
    rng = np.random.default_rng([seed, 7, 50]); rr = np.random.default_rng([seed, 8, 50])
    T = np.zeros((16, 120), complex); acc = np.zeros_like(T); k = 0
    order = list(np.repeat(w.cues("train"), 96)); rng.shuffle(order)
    for c in order:
        n, m = w.present(c, rng, 1); x = phi(n, m)[0]
        sc = scores(T, x, codes) if np.abs(T).sum() > 0 else np.ones(4)
        p = np.exp(sc / 0.1); p /= p.sum(); a = int(rr.choice(4, p=p))
        if w.reward(c, a):
            acc += np.exp(1j * codes[a])[:, None] * np.conj(x)[None, :]
        k += 1
        if k % 160 == 0:
            T = proj(acc / k)
    T = proj(acc / k)
    rng2 = np.random.default_rng([G.EVAL_SEED, 1]); ok = n_ = 0
    for c in w.cues("test"):
        nn, mm = w.present(c, rng2, G.EVAL_REPS)
        for x in phi(nn, mm):
            ok += int(scores(T, x, codes).argmax() == w.rule[c]); n_ += 1
    return ok / n_


if __name__ == "__main__":
    for rule in ("G2", "G1"):
        n_c = 10
        rs = rho_star(n_c)
        print(f"{rule}: N_c = {n_c}, derived rho* = {rs:.4f} of the row max (spurious bound {np.sqrt((n_c-1)**2+1)/n_c:.4f})")
        rows = {"derived rho*": lambda T: soft_max(T, rs), "lam=2 (mean)": lambda T: soft_mean(T, 2.0),
                "lam=3 (mean)": lambda T: soft_mean(T, 3.0), "lam=5 (mean)": lambda T: soft_mean(T, 5.0),
                "no threshold": lambda T: T}
        for name, proj in rows.items():
            accs = [twin(G.make_factor_world(s, rule), s, proj) for s in (101, 102, 103, 104)]
            print(f"   {name:14s} held-out {np.round(accs, 3).tolist()} mean {np.mean(accs):.3f}")


def twin_consistency(w, seed, n_c=None):
    """Cue-balanced CONSISTENCY threshold: per-cue accumulators acc_c (the organism's archive is bucketed by register,
    about one per cue); per entry C = |mean_c acc_c/|acc_c||; keep entries with C > rho*(N_c), N_c = number of cues with a
    nonzero accumulator (the organism's analogue: committed registers). Weight kept entries by the cue-balanced mean."""
    codes = w.action_codes
    rng = np.random.default_rng([seed, 7, 50]); rr = np.random.default_rng([seed, 8, 50])
    cues = list(w.cues("train")); idx = {c: i for i, c in enumerate(cues)}
    acc = np.zeros((len(cues), 16, 120), complex); T = np.zeros((16, 120), complex); k = 0
    order = list(np.repeat(cues, 96)); rng.shuffle(order)

    def project():
        live = [i for i in range(len(cues)) if np.abs(acc[i]).sum() > 0]
        if not live:
            return T
        U = acc[live] / np.maximum(np.abs(acc[live]), 1e-300)
        C = np.abs(U.mean(axis=0)); rs = rho_star(len(live)) if n_c is None else rho_star(n_c)
        M = np.mean([acc[i] / max(np.abs(acc[i]).max(), 1e-300) for i in live], axis=0)
        return np.where(C > rs, M, 0)

    for c in order:
        n, m = w.present(c, rng, 1); x = phi(n, m)[0]
        sc = scores(T, x, codes) if np.abs(T).sum() > 0 else np.ones(4)
        p = np.exp(sc / 0.1); p /= p.sum(); a = int(rr.choice(4, p=p))
        if w.reward(c, a):
            acc[idx[c]] += np.exp(1j * codes[a])[:, None] * np.conj(x)[None, :]
        k += 1
        if k % 160 == 0:
            T = project()
    T = project()
    rng2 = np.random.default_rng([G.EVAL_SEED, 1]); ok = n_ = 0
    for c in w.cues("test"):
        nn, mm = w.present(c, rng2, G.EVAL_REPS)
        for x in phi(nn, mm):
            ok += int(scores(T, x, codes).argmax() == w.rule[c]); n_ += 1
    return ok / n_


if __name__ == "__main__":
    print("\ncue-balanced CONSISTENCY threshold rho*(N_c), N_c = live cue accumulators (no lambda, no rule knowledge):")
    for rule in ("G2", "G1"):
        accs = [twin_consistency(G.make_factor_world(s, rule), s) for s in (101, 102, 103, 104)]
        print(f"   {rule}: held-out {np.round(accs, 3).tolist()} mean {np.mean(accs):.3f}")
