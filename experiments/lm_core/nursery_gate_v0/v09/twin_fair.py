#!/usr/bin/env python3
"""FAIR reward-only digital twin (no cue identity): rewarded episodes are bucketed by ONLINE LEADER CLUSTERING of the
observed masked cue phasors (join the best cluster with the same rewarded action if |cos| >= theta, else open a new one;
every archived entry was rewarded, so different actions mean different stimuli -- the organism's cluster_by_action rule),
one Hebbian accumulator per cluster (chosen action code x conj(pair products)); organ = cue-balanced consistency
projection with the DERIVED rho*(N_c), N_c = live clusters. theta: the organism's sleep cluster threshold 0.42 (v0.8),
and the L1-law midpoint (self-match vs other-cue match; reported) for comparison."""
import numpy as np
import derive_sparsity_threshold as D
G = D.G


def run(w, seed, theta, rule_eval="test"):
    codes = w.action_codes
    rng = np.random.default_rng([seed, 7, 50]); rr = np.random.default_rng([seed, 8, 50])
    protos, acts, accs = [], [], []
    T = np.zeros((16, 120), complex); k = 0

    def project():
        live = [i for i in range(len(accs)) if np.abs(accs[i]).sum() > 0]
        if not live:
            return T
        A = np.stack([accs[i] for i in live])
        U = A / np.maximum(np.abs(A), 1e-300); Cn = np.abs(U.mean(axis=0))
        M = np.mean([a / max(np.abs(a).max(), 1e-300) for a in A], axis=0)
        return np.where(Cn > D.rho_star(len(live)), M, 0)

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
                protos.append(u.copy()); acts.append(a); accs.append(np.zeros((16, 120), complex)); bi = len(accs) - 1
            else:
                protos[bi] = protos[bi] + u
            accs[bi] += np.exp(1j * codes[a])[:, None] * np.conj(x)[None, :]
        k += 1
        if k % 160 == 0:
            T = project()
    T = project()
    rng2 = np.random.default_rng([G.EVAL_SEED, 1]); ok = n_ = 0
    for c in w.cues(rule_eval):
        nn, mm = w.present(c, rng2, G.EVAL_REPS)
        for x in D.phi(nn, mm):
            ok += int(D.scores(T, x, codes).argmax() == w.rule[c]); n_ += 1
    return ok / n_, len(accs)


if __name__ == "__main__":
    for theta in (0.42, 0.6):
        for rule in ("G2", "G1"):
            r = [run(G.make_factor_world(s, rule), s, theta) for s in (101, 102, 103, 104)]
            print(f"theta {theta} {rule}: held-out {[round(a, 3) for a, _ in r]} mean {np.mean([a for a, _ in r]):.3f}  clusters {[n for _, n in r]} (true train cues 10)", flush=True)
