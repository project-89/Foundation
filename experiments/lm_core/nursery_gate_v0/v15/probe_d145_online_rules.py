#!/usr/bin/env python3
"""d145 probe: ONE-PASS local rules for the online slow store, against the least-squares reference (d137).

d137 (8 U3 states): the free physical read with the slow store written by the delta rule in one online pass reads
0.885 on average, with least squares on the same presentations 0.943 (notebook 0.966). One pass of LMS at a fixed
rate stops short of the least-squares solution. Candidates, all one pass, all local to a synapse:
  lms        T += eta (y - T x) conj(x), eta 0.01 (the d138 arm)
  lms_decay  eta_t = eta0 / (1 + t / tau) (Robbins-Monro: the step shrinks as evidence accumulates)
  lms_avg    two-timescale synapse: the fast weight learns by LMS at a larger rate, the slow weight (the one the organ
             uses) is the running average of the fast weight over the pass (Polyak averaging; converges at the
             least-squares rate in one pass). Physically a fast and a slow component per synapse.
  lms_ema    the slow weight as an exponential moving average of the fast weight (time constant tau_s), the form a
             physical slow variable takes.
Presentations: every labelled presentation the controller holds (the d137 'all' set), shuffled once.
Reads: the slow store alone and the free physical read (lam 3, slow-store gain 0.5), as in d137.
argv: STATE_PKL [N_OBS (default 8)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "v09"), HERE]
import probe_d137_memory_levers as P  # noqa: E402

LV, ow = P.LV, P.ow


def one_pass(X, Y, order, rule, **kw):
    T = np.zeros((Y.shape[1], X.shape[1]), complex)
    S = np.zeros_like(T)
    for t, i in enumerate(order):
        if rule == "lms":
            eta = kw["eta"]
        elif rule == "lms_decay":
            eta = kw["eta0"] / (1.0 + t / kw["tau"])
        else:
            eta = kw["eta"]
        T = T + eta * np.outer(Y[i] - T @ X[i], X[i].conj())
        if rule == "lms_avg":
            S = S + (T - S) / (t + 1)
        elif rule == "lms_ema":
            S = S + (T - S) / kw["tau_s"]
    return S if rule in ("lms_avg", "lms_ema") else T


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    if suite == "capacity":
        world = P.make_bandit_world(seed, n_a=24)
        trained = world.cues("A")
    else:
        world, _ = P.S13.similar_world(seed, 0.8)
        trained = world.cues("A") + world.cues("S")
    codes, B, N, steps = world.action_codes, lr.reps, org.N, org.phys.query_steps
    rng = np.random.default_rng([seed, 1370])                    # the d137 presentations
    cues, masks, truth = [], [], []
    for c in trained:
        n, m = world.present(c, rng, n_obs)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * n_obs
    C, M, Tr = np.concatenate(cues), np.concatenate(masks), np.array(truth)
    rows = C.shape[0]
    H = np.arange(N)[org.body.hidden]
    Cdis = org.C.copy(); Cdis[H, :] = 0; Cdis[:, H] = 0
    q_store = np.zeros((rows * B, N)); q_store[:, H] -= lr.quench
    q0 = np.zeros((rows * B, N))
    allit = lr._ls_items() + P.proto_items(lr)
    X = P.feats(allit)
    Y = np.exp(1j * codes[np.array([a for _c, _m, a in allit])])
    order = np.random.default_rng([0, 1373]).permutation(len(allit))
    t0 = time.time()
    variants = {"ls_all": P.fit_ls(lr, org, allit, codes),
                "lms_eta0.01": P.finish_T(lr, org, one_pass(X, Y, order, "lms", eta=0.01)),
                "lms_decay_0.02_t300": P.finish_T(lr, org, one_pass(X, Y, order, "lms_decay", eta0=0.02, tau=300)),
                "lms_decay_0.04_t100": P.finish_T(lr, org, one_pass(X, Y, order, "lms_decay", eta0=0.04, tau=100)),
                "lms_avg_0.01": P.finish_T(lr, org, one_pass(X, Y, order, "lms_avg", eta=0.01)),
                "lms_avg_0.02": P.finish_T(lr, org, one_pass(X, Y, order, "lms_avg", eta=0.02)),
                "lms_ema_0.02_s200": P.finish_T(lr, org, one_pass(X, Y, order, "lms_ema", eta=0.02, tau_s=200)),
                "lms_ema_0.02_s600": P.finish_T(lr, org, one_pass(X, Y, order, "lms_ema", eta=0.02, tau_s=600))}
    out = {"state": os.path.basename(path), "n_items": len(allit), "store": {}, "free_read": {}}
    for name, T in variants.items():
        r2 = np.random.default_rng([seed, 1371])
        fin = P.settle(org, Cdis, T, C, M, r2, steps, B, q_store)
        out["store"][name] = round(float((LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1) == Tr).mean()), 4)
        r2 = np.random.default_rng([seed, 1372])
        fin = P.settle(org, org.C, T * 0.5, C, M, r2, steps, B, q0, lam=3.0)
        out["free_read"][name] = round(float((LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1) == Tr).mean()), 4)
    out["secs"] = round(time.time() - t0, 1)
    dst = os.path.join(os.path.dirname(HERE), "v09", "artifacts", "dev", f"probe_d145_{os.path.basename(path).replace('.pkl', '')}.json")
    json.dump(out, open(dst, "w"), indent=1)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
