"""d183: the slow store's intrinsic load curve. Fit the triad organ T by the learner's least-squares refit
(_ls_T__V014t: ridge LS on masked cue pair products -> code phasors, scaled to t_cap, entry cap, row cap T_ROW_CAP) to m
cues of the capacity world (n_ex presentations each), then read each cue with the store alone (_settle_store_only,
hidden units disconnected, query_steps) on fresh presentations. Variants: row cap on/off. Run from v09, PYTHONPATH=../v15.
argv: capture_sub [n_ex] [n_test]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
from learner_v015 import init_state, decode, L  # noqa: E402
import organism_w1 as ow  # noqa: E402
sub = sys.argv[1]; n_ex = int(sys.argv[2]) if len(sys.argv) > 2 else 6; n_test = int(sys.argv[3]) if len(sys.argv) > 3 else 12
d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
idx = json.load(open(os.path.join(d, "index.json"))); k = max(e["k"] for e in idx)
blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
codes = world.action_codes
rng = np.random.default_rng(183)
print(f"{sub}: t_cap {org.t_cap} T_ROW_CAP {lr.T_ROW_CAP} LS_LAMBDA {lr.LS_LAMBDA} t_scope {org.t_scope}")
lam0, cap0 = lr.LS_LAMBDA, lr.T_ROW_CAP
variants = [(cap0, lam0)] + [(cap0, float(x)) for x in os.environ.get("LAMS", "").split(",") if x]  # "inf": Hebbian X^H Y
for rowcap, lam in variants:
    lr.T_ROW_CAP = rowcap; lr.LS_LAMBDA = lam
    res = []
    for m in (4, 8, 12, 16, 20, 24):
        cues = list(range(m))
        items = []
        for c in cues:
            n, mk = world.present(c, rng, n_ex)
            items += [(n[i], mk[i], int(world.rule[c])) for i in range(n_ex)]
        if lam == float("inf"):
            from learner_v015 import project_T
            from organism_w1 import IU, JU
            W = np.stack([np.where(mm, np.exp(1j * cc), 0.0) for cc, mm, _a in items])
            X = W[:, IU] * W[:, JU]
            Yc = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
            T = (X.conj().T @ Yc).T
            T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
            org.T = lr._cap_T_rows(project_T(T, org.t_cap, org.t_scope))
        else:
            org.T = lr._ls_T(org, items, codes)
        C, M, Y = [], [], []
        for c in cues:
            n, mk = world.present(c, rng, n_test)
            C.append(n); M.append(mk); Y += [int(world.rule[c])] * n_test
        C, M = np.concatenate(C), np.concatenate(M)
        r2 = np.random.default_rng([183, m])
        w, _ = lr._settle_store_only(init_state(r2, C.shape[0], org.N), org, r2, org.phys.query_steps, C, M)
        acc = float(np.mean(decode(w[:, L], codes) == np.array(Y)))
        rs = float(np.abs(org.T).sum(axis=1).mean())
        res.append((m, round(acc, 3), round(rs, 3)))
    print(f"  row cap {rowcap} lambda {lam} n_ex {n_ex}: (m, accuracy, row sum):", res, flush=True)
