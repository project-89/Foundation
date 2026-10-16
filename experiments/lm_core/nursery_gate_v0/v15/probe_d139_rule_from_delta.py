#!/usr/bin/env python3
"""d139 probe: can the ONLINE delta-rule slow store (d138, OnlineSlowStoreU3) also learn the compositional rule, so that
one organ with one local rule does both memory and generalization?

U3's generalization (G1/G2 held-out combinations) runs through T_rule, written in sleep by cgp_organ, a closed-form
coherence-gated formula over the controller's prototype phase sums (a scaffold write). G2's rule, action =
(f1 + f2) mod 4 as phase addition, is linear in the sensory pair products w_j w_k, which is exactly what the triad
organ maps to L. Here, for each seed and rule: presentations of the 10 TRAINED combinations (per_cue each, the suite's
count), labelled with their rewarded action, are fed once each, in shuffled order, to the delta rule
T += eta (y - T x) conj(x) (and, for reference, a ridge least-squares fit); the organ is then read alone (registers
disconnected and quenched, as the learner's slow-store read) on fresh presentations of trained and HELD-OUT
combinations. A fresh U3 body supplies the physics; nothing learned by a learner is used.
Output: v09/artifacts/dev/probe_d139.json
argv: [PER_CUE (default 96)] [N_TEST (default 24)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import run_v014_dev as R  # noqa: E402
from world1 import make_factor_world  # noqa: E402

IU, JU = ow.IU, ow.JU


def feats(C, M):
    W = np.where(M, np.exp(1j * C), 0.0)
    return W[:, IU] * W[:, JU]


def finish(lr, org, T):
    return lr._cap_T_rows(ow.project_T(T, org.t_cap, org.t_scope))


def read(org, lr, T, C, M, rng):
    B, N = lr.reps, org.N
    H = np.arange(N)[org.body.hidden]
    Cd = org.C.copy(); Cd[H, :] = 0; Cd[:, H] = 0
    q = np.zeros((C.shape[0] * B, N)); q[:, H] -= lr.quench
    o = replace(org, C=Cd, T=T)
    fin, _ = LV.settle_raw(LV.init_state(rng, C.shape[0] * B, N), o, rng, org.phys.query_steps, np.repeat(C, B, 0),
                           np.repeat(M, B, 0), mu_extra=q)
    return fin


def main():
    per_cue = int(sys.argv[1]) if len(sys.argv) > 1 else 96
    n_test = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    out, t0 = {}, time.time()
    for seed in (101, 102, 103, 104):
        org, lr = R.make_build("learner_v015:NurseryV015U3")(seed)
        for rule in ("G1", "G2"):
            world = make_factor_world(seed, rule)
            codes = world.action_codes
            rng = np.random.default_rng([seed, 1390, 1 if rule == "G1" else 2])
            tr = world.cues("train")
            C, M, A = [], [], []
            for c in tr:
                n, m = world.present(c, rng, per_cue)
                C.append(n); M.append(m); A += [world.rule[c]] * per_cue
            C, M, A = np.concatenate(C), np.concatenate(M), np.array(A)
            X, Y = feats(C, M), np.exp(1j * codes[A])
            res = {}
            for eta in (0.01, 0.003):
                T = np.zeros((16, X.shape[1]), complex)
                for i in rng.permutation(len(A)):
                    T += eta * np.outer(Y[i] - T @ X[i], X[i].conj())
                res[f"delta_eta{eta:g}"] = finish(lr, org, T)
            T = np.linalg.solve(X.conj().T @ X + 1.0 * np.eye(X.shape[1]), X.conj().T @ Y).T
            res["ls"] = finish(lr, org, T * (org.t_cap / max(np.abs(T).max(), 1e-12)))
            row = {}
            for which in ("train", "test"):
                cs = world.cues(which)
                Ct, Mt, At = [], [], []
                for c in cs:
                    n, m = world.present(c, rng, n_test)
                    Ct.append(n); Mt.append(m); At += [world.rule[c]] * n_test
                Ct, Mt, At = np.concatenate(Ct), np.concatenate(Mt), np.array(At)
                for name, T in res.items():
                    fin = read(org, lr, T, Ct, Mt, np.random.default_rng([seed, 1391]))
                    ans = LV.mouth_scores(fin, codes).reshape(len(At), lr.reps, -1).mean(1).argmax(1)
                    row[f"{name}_{which}"] = round(float((ans == At).mean()), 4)
            out[f"{rule}_{seed}"] = row
            print(rule, seed, row, flush=True)
    out["secs"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(V09, "artifacts", "dev", "probe_d139.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
