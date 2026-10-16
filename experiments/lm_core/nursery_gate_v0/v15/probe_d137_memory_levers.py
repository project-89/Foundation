#!/usr/bin/env python3
"""d137 probe on a saved trained state: what limits the PHYSICAL memory, and which physical levers close the gap to the
controller's records? (Michael 2026-10-16: close the gaps first.)

Part 1, the slow store T (a linear map from the 120 sensory pair products w_j w_k to the 16 output phasors):
  read = the slow store alone (every register disconnected and quenched, organ on), fresh presentations of every
  trained cue, accuracy against the rule. T variants, all rescaled to max|T| = t_cap, projected and row-capped as the
  learner does (_ls_T):
    current     org.T as trained (U3: the sleep's ridge least-squares refit on the learner's exemplar items)
    ls_items    ridge LS refit on the same items now (_ls_items: archive + <= 8 exemplars per committed/consolidated
                memory) - should reproduce 'current' up to drift since the last sleep
    ls_all      ridge LS on EVERY labelled presentation the controller holds (the sleep prototype table P_mem with its
                actions, plus the items): INFORMATION test - if this approaches the notebook, the gap is what the
                controller feeds the store, not the store's capacity
    hebb_items  Hebbian (local) write: T = sum_i Y_i conj(X_i) over the items (a triple-moment outer product, what an
                EP contrast estimates in the clamped limit): PHYSICAL write quality
    hebb_all    the same over every labelled presentation
  each read with the masked sensory units free (as now) and SILENCED (mu -16 on unobserved sites, the v0.9.2 body-drive
  convention): the free-running masked units inject phase noise into the pair products.
Part 2, the full physical read (one free settle, no register choice, organ on): organ gain g x lam x silencing x
  settle length, to find the fast/slow balance a physical read needs.
Output: v09/artifacts/dev/probe_d137_<state>.json
argv: STATE_PKL [N_OBS (default 8)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import suites_v013 as S13  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
from twin_notebook import NotebookTwinU3  # noqa: E402

SILENCE = 16.0
IU, JU = ow.IU, ow.JU


def finish_T(lr, org, T):
    T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
    return lr._cap_T_rows(ow.project_T(T, org.t_cap, org.t_scope))


def feats(items):
    W = np.stack([np.where(m, np.exp(1j * c), 0.0) for c, m, _a in items])
    return W[:, IU] * W[:, JU]


def fit_ls(lr, org, items, codes):
    X = feats(items)
    Y = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
    T = np.linalg.solve(X.conj().T @ X + lr.LS_LAMBDA * np.eye(X.shape[1]), X.conj().T @ Y).T
    return finish_T(lr, org, T)


def fit_hebb(lr, org, items, codes):
    X = feats(items)
    Y = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
    return finish_T(lr, org, (Y.T @ X.conj()) / len(items))


def fit_lms(lr, org, items, codes, epochs, eta=0.01, seed=0):
    """Delta rule (LMS), the local error-driven write: each presentation, T += eta (y - T x) conj(x)^T. Converges to
    the least-squares solution; its physical form is output error at L times the input pair product (EP contrast)."""
    X = feats(items)
    Y = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
    T = np.zeros((Y.shape[1], X.shape[1]), complex)
    order = np.random.default_rng([seed, 1373])
    for _ in range(epochs):
        for i in order.permutation(len(items)):
            e = Y[i] - T @ X[i]
            T += eta * np.outer(e, X[i].conj())
    return finish_T(lr, org, T)


def proto_items(lr):
    """Every labelled presentation in the sleep prototype table, as (phase, mask, action): P_mem holds unit_obs vectors."""
    out = []
    for a, mem in zip(getattr(lr, "P_act", []) or [], getattr(lr, "P_mem", []) or []):
        for u in mem:
            m = np.abs(u) > 1e-12
            out.append((np.where(m, np.angle(u), 0.0), m, int(a)))
    return out


def settle(org, C_, T_, cue, mask, rng, steps, B, mu_extra, lam=None):
    o = replace(org, C=C_, T=T_, body=(org.body if lam is None else replace(org.body, lam=lam)))
    fin, _ = LV.settle_raw(LV.init_state(rng, cue.shape[0] * B, org.N), o, rng, steps, np.repeat(cue, B, 0),
                           np.repeat(mask, B, 0), mu_extra=mu_extra)
    return fin


def main():
    path = sys.argv[1]
    n_obs = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    if suite == "capacity":
        world = make_bandit_world(seed, n_a=24)
        trained = world.cues("A")
    else:
        world, _ = S13.similar_world(seed, 0.8)
        trained = world.cues("A") + world.cues("S")
    codes, B, N, steps = world.action_codes, lr.reps, org.N, org.phys.query_steps
    rng = np.random.default_rng([seed, 1370])
    cues, masks, truth, ids = [], [], [], []
    for c in trained:
        n, m = world.present(c, rng, n_obs)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * n_obs; ids += [c] * n_obs
    C, M, Tr = np.concatenate(cues), np.concatenate(masks), np.array(truth)
    rows = C.shape[0]
    H = np.arange(N)[org.body.hidden]
    Cdis = org.C.copy(); Cdis[H, :] = 0; Cdis[:, H] = 0                     # every register disconnected
    q_store = np.zeros((rows * B, N)); q_store[:, H] -= lr.quench
    q_sil = q_store.copy()
    q_sil[:, :16] -= SILENCE * (~np.repeat(M, B, 0))                       # unobserved sensory units silenced
    items = lr._ls_items()
    allit = items + proto_items(lr)
    t0 = time.time()
    Tv = {"current": org.T, "ls_items": fit_ls(lr, org, items, codes), "ls_all": fit_ls(lr, org, allit, codes),
          "hebb_items": fit_hebb(lr, org, items, codes), "hebb_all": fit_hebb(lr, org, allit, codes),
          "lms_all_e1": fit_lms(lr, org, allit, codes, 1), "lms_all_e5": fit_lms(lr, org, allit, codes, 5),
          "lms_all_e1_eta0.02": fit_lms(lr, org, allit, codes, 1, eta=0.02),
          "lms_all_e1_eta0.004": fit_lms(lr, org, allit, codes, 1, eta=0.004)}
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed, "n_obs": n_obs, "n_items": len(items),
           "n_all_items": len(allit), "slow_store": {}}
    for name, T in Tv.items():
        for sil in (False, True):
            r2 = np.random.default_rng([seed, 1371])
            fin = settle(org, Cdis, T, C, M, r2, steps, B, q_sil if sil else q_store)
            ans = LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1)
            out["slow_store"][f"{name}{'_silenced' if sil else ''}"] = round(float((ans == Tr).mean()), 4)
    # Part 2: the full physical read (no register choice, organ on) under organ gain, lam, silencing, settle length
    q0 = np.zeros((rows * B, N))
    qs = q0.copy(); qs[:, :16] -= SILENCE * (~np.repeat(M, B, 0))
    fr = {}
    for g in (0.5, 1.0, 1.5, 2.0):
        for lam in (2.0, 3.0):
            for sil in (False, True):
                for st in (steps,) if (g != 1.0 or lam != 3.0) else (steps, 2 * steps):
                    r2 = np.random.default_rng([seed, 1372])
                    fin = settle(org, org.C, org.T * g, C, M, r2, st, B, qs if sil else q0, lam=lam)
                    ans = LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1)
                    fr[f"g{g:g}_lam{lam:g}{'_silenced' if sil else ''}{'_long' if st != steps else ''}"] = round(float((ans == Tr).mean()), 4)
    for name in ("ls_all", "lms_all_e1", "lms_all_e5", "hebb_all", "lms_all_e1_eta0.02", "lms_all_e1_eta0.004", "current"):
        for g in (0.5, 1.0):
            r2 = np.random.default_rng([seed, 1372])
            fin = settle(org, org.C, Tv[name] * g, C, M, r2, steps, B, q0, lam=3.0)
            ans = LV.mouth_scores(fin, codes).reshape(rows, B, -1).mean(1).argmax(1)
            fr[f"T_{name}_g{g:g}_lam3"] = round(float((ans == Tr).mean()), 4)
    out["free_read"] = fr
    nb = [NotebookTwinU3._nb_centroids(lr)]
    mem = nb[0]
    U = np.stack([LV.unit_obs(C[i], M[i]) for i in range(rows)])
    X = np.stack([x[0] for x in mem]); A = np.array([x[2] for x in mem])
    sc = np.abs(U @ X.conj().T) - np.array([LV.S_law(x[1]) for x in mem])[None, :]
    out["notebook"] = round(float((A[sc.argmax(1)] == Tr).mean()), 4)
    out["secs"] = round(time.time() - t0, 1)
    dst = os.path.join(V09, "artifacts", "dev", f"probe_d137_{os.path.basename(path).replace('.pkl', '')}.json")
    json.dump(out, open(dst, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
