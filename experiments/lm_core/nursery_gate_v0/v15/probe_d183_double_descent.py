"""d183: is the store's load curve an interpolation-threshold (double-descent) effect? Fit T by the learner's refit
(ridge LS lambda 1, 120 pair features per output row) to m cues x n_ex presentations (N = m n_ex examples) and read
with the store alone, for N below, at and above D = 120. Run from v09, PYTHONPATH=../v15. argv: capture_sub"""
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
sub = sys.argv[1]
d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
idx = json.load(open(os.path.join(d, "index.json"))); k = max(e["k"] for e in idx)
blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
codes = world.action_codes
for m in (8, 12, 24):
    row = []
    for N in (48, 96, 120, 144, 240, 480):
        n_ex = max(1, round(N / m))
        accs = []
        for rep in range(3):
            rng = np.random.default_rng([185, m, N, rep])
            items = []
            for c in range(m):
                n, mk = world.present(c, rng, n_ex)
                items += [(n[i], mk[i], int(world.rule[c])) for i in range(n_ex)]
            org.T = lr._ls_T(org, items, codes)
            C, M, Y = [], [], []
            for c in range(m):
                n, mk = world.present(c, rng, 10)
                C.append(n); M.append(mk); Y += [int(world.rule[c])] * 10
            C, M = np.concatenate(C), np.concatenate(M)
            w, _ = lr._settle_store_only(init_state(rng, C.shape[0], org.N), org, rng, org.phys.query_steps, C, M)
            accs.append(float(np.mean(decode(w[:, L], codes) == np.array(Y))))
        row.append((m * n_ex, round(float(np.mean(accs)), 3)))
    print(f"m {m:2d}: (N, store accuracy):", row, flush=True)
