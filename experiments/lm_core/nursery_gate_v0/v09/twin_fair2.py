#!/usr/bin/env python3
"""twin_fair.py with the consistency projection corrected for MISSING DATA (a cluster that never observed an entry
ABSTAINS rather than dissents). Variants, all parameter-free:
  abstain   C = |sum_b u_b| / N_obs, keep C > rho*(N_obs), N_obs >= 2 (u_b = unit phasor of cluster b's accumulator)
  weighted  C = |sum_b n_b u_b| / sum_{b obs} n_b (n_b = rewarded episodes in cluster b: inverse-variance weights),
            keep C > rho*(N_eff), N_eff = (sum n_b)^2 / sum n_b^2 over observing clusters."""
import sys
import numpy as np
import derive_sparsity_threshold as D
G = D.G
MODE = "abstain"


def project(accs, ns, T):
    live = [i for i in range(len(accs)) if np.abs(accs[i]).sum() > 0]
    if len(live) < 2:
        return T
    A = np.stack([accs[i] for i in live]); n = np.array([ns[i] for i in live], float)[:, None, None]
    obs = np.abs(A) > 0
    U = np.where(obs, A / np.maximum(np.abs(A), 1e-300), 0)
    if MODE == "abstain":
        No = obs.sum(axis=0); C = np.abs(U.sum(axis=0)) / np.maximum(No, 1)
        thr = np.where(No >= 2, D.rho_star(np.maximum(No, 2)), 2.0)
    else:
        W = (n * obs).sum(axis=0); C = np.abs((n * U).sum(axis=0)) / np.maximum(W, 1e-300)
        Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(axis=0), 1e-300)
        thr = np.where(Neff >= 2, D.rho_star(np.maximum(Neff, 2)), 2.0)
    M = (A / np.maximum(np.abs(A).reshape(len(live), -1).max(axis=1), 1e-300)[:, None, None]).mean(axis=0)
    return np.where(C > thr, M, 0)


def run(w, seed, theta):
    codes = w.action_codes
    rng = np.random.default_rng([seed, 7, 50]); rr = np.random.default_rng([seed, 8, 50])
    protos, acts, accs, ns = [], [], [], []
    T = np.zeros((16, 120), complex); k = 0
    order = list(np.repeat(w.cues("train"), 96)); rng.shuffle(order)
    for c in order:
        n, m = w.present(c, rng, 1); x = D.phi(n, m)[0]
        sc = D.scores(T, x, codes) if np.abs(T).sum() > 0 else np.ones(4)
        p = np.exp(sc / 0.1); p /= p.sum(); a = int(rr.choice(4, p=p))
        if w.reward(c, a):
            u = np.where(m[0], np.exp(1j * n[0]), 0); u = u / max(np.linalg.norm(u), 1e-12)
            best, bi = -1.0, -1
            for i, (pv, ac) in enumerate(zip(protos, acts)):
                if ac == a:
                    s = abs(np.vdot(pv / max(np.linalg.norm(pv), 1e-12), u))
                    if s > best:
                        best, bi = s, i
            if best < theta:
                protos.append(u.copy()); acts.append(a); accs.append(np.zeros((16, 120), complex)); ns.append(0); bi = len(accs) - 1
            else:
                protos[bi] = protos[bi] + u
            accs[bi] += np.exp(1j * codes[a])[:, None] * np.conj(x)[None, :]; ns[bi] += 1
        k += 1
        if k % 160 == 0:
            T = project(accs, ns, T)
    T = project(accs, ns, T)
    rng2 = np.random.default_rng([G.EVAL_SEED, 1]); ok = n_ = 0
    for c in w.cues("test"):
        nn, mm = w.present(c, rng2, G.EVAL_REPS)
        for x in D.phi(nn, mm):
            ok += int(D.scores(T, x, codes).argmax() == w.rule[c]); n_ += 1
    return ok / n_, len(accs)


if __name__ == "__main__":
    for MODE in ("abstain", "weighted"):
        globals()["MODE"] = MODE
        for theta in (0.42, 0.6):
            for rule in ("G2", "G1"):
                r = [run(G.make_factor_world(s, rule), s, theta) for s in (101, 102, 103, 104)]
                print(f"{MODE:8s} theta {theta} {rule}: held-out {[round(a, 3) for a, _ in r]} mean {np.mean([a for a, _ in r]):.3f}  clusters {[n for _, n in r]}", flush=True)
