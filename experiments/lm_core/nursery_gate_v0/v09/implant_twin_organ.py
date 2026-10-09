#!/usr/bin/env python3
"""Is the organism-vs-twin G2 gap LEARNING or READOUT? Learn the organ with the reward-only digital twin using the
DERIVED cue-balanced consistency threshold (derive_sparsity_threshold.twin_consistency), implant that T (scaled so its
largest entry matches trained organs, 0.15) into a fresh organism body, and read G2 held-out in the body (hidden
disconnected = the gated read; masked sensory units free vs silenced). Compare: the twin's own digital mouth decode, and
the organism's own learned organ (D14 gated, ~0.68)."""
import numpy as np
import derive_sparsity_threshold as D
import probe_d6_churn as D6, body_modes as BM, toy_t3_ideal_organ as T3
from organism_w1 import L, P, decode, init_state, langevin
BM.install()
G = D6.P.G


def twin_T(w, seed):
    codes = w.action_codes
    rng = np.random.default_rng([seed, 7, 50]); rr = np.random.default_rng([seed, 8, 50])
    cues = list(w.cues("train")); idx = {c: i for i, c in enumerate(cues)}
    acc = np.zeros((len(cues), 16, 120), complex); T = np.zeros((16, 120), complex)
    def project():
        live = [i for i in range(len(cues)) if np.abs(acc[i]).sum() > 0]
        if not live:
            return T
        U = acc[live] / np.maximum(np.abs(acc[live]), 1e-300); Cn = np.abs(U.mean(axis=0))
        M = np.mean([acc[i] / max(np.abs(acc[i]).max(), 1e-300) for i in live], axis=0)
        return np.where(Cn > D.rho_star(len(live)), M, 0)
    order = list(np.repeat(cues, 96)); rng.shuffle(order); k = 0
    for c in order:
        n, m = w.present(c, rng, 1); x = D.phi(n, m)[0]
        sc = D.scores(T, x, codes) if np.abs(T).sum() > 0 else np.ones(4)
        p = np.exp(sc / 0.1); p /= p.sum(); a = int(rr.choice(4, p=p))
        if w.reward(c, a):
            acc[idx[c]] += np.exp(1j * codes[a])[:, None] * np.conj(x)[None, :]
        k += 1
        if k % 160 == 0:
            T = project()
    return project()


def body_read(w, seed, body, T, silence):
    org, lr = T3.make(seed, body, 0.1, w); org.T = T * (0.15 / max(np.abs(T).max(), 1e-12))
    rng = np.random.default_rng([G.EVAL_SEED, 1]); dyn = np.random.default_rng([G.EVAL_SEED, 2, 1])
    cues, masks, truth = [], [], []
    for c in w.cues("test"):
        n, m = w.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [w.rule[c]] * G.EVAL_REPS
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    q = np.zeros((cue.shape[0], org.N)); q[:, org.body.hidden] -= lr.quench
    if silence:
        q[:, P] -= 16 * (~mask)
    H = np.arange(org.N)[org.body.hidden]; C = org.C.copy(); C[H, :] = 0; C[:, H] = 0; org.C = C
    ws, _ = langevin(init_state(dyn, cue.shape[0], org.N), org, dyn, org.phys.query_steps, cue, mask, mu_extra=q)
    return float(np.mean(decode(ws[:, L], w.action_codes) == np.array(truth)))


if __name__ == "__main__":
    for seed in (101, 102, 103, 104):
        w = G.make_factor_world(seed, "G2"); T = twin_T(w, seed)
        rng2 = np.random.default_rng([G.EVAL_SEED, 1]); ok = n_ = 0
        for c in w.cues("test"):
            nn, mm = w.present(c, rng2, G.EVAL_REPS)
            for x in D.phi(nn, mm):
                ok += int(D.scores(T, x, w.action_codes).argmax() == w.rule[c]); n_ += 1
        cells = [f"{b} {'silenced' if s else 'free'} {body_read(w, seed, b, T, s):.3f}" for b in ("x16", "x1") for s in (False, True)]
        print(f"seed {seed}: twin digital {ok/n_:.3f} | in-body: " + " | ".join(cells), flush=True)
    print("reference: organism's own learned organ, x16 gated read (D14) 0.785 0.514 0.694 0.722")
