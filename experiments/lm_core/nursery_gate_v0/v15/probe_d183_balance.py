"""d183: archive balance. On U3's capacity end states, take the learner's sleep items' per-cue counts; build two item
sets of the same total size from fresh presentations: (a) the learner's per-cue proportions, (b) balanced across the
same cues; refit with the learner's ridge LS (lambda 1) and read every cue with the store alone. Run from v09,
PYTHONPATH=../v15. argv: capture_subs..."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys  # noqa: E401,E402
from collections import Counter  # noqa: E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
from learner_v015 import init_state, decode, L  # noqa: E402
import organism_w1 as ow  # noqa: E402
acc = {"learner": [], "balanced": []}
for sub in sys.argv[1:]:
    d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
    k = max(e["k"] for e in json.load(open(os.path.join(d, "index.json"))))
    blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
    org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
    codes = world.action_codes; pool = world.cue_codes[:24]
    cnt = Counter(int(np.abs(np.exp(-1j * pool) @ np.where(m, np.exp(1j * c), 0)).argmax()) for c, m, _a in lr._ls_items())
    N = sum(cnt.values()); cues = sorted(cnt)
    bal = {c: N // len(cues) + (1 if i < N % len(cues) else 0) for i, c in enumerate(cues)}
    rng = np.random.default_rng([188, k])
    C, M, Y = [], [], []
    for c in range(24):
        n, mk = world.present(c, rng, 10); C.append(n); M.append(mk); Y += [int(world.rule[c])] * 10
    C, M, Y = np.concatenate(C), np.concatenate(M), np.array(Y)
    res = {}
    for name, counts in (("learner", cnt), ("balanced", bal)):
        vals = []
        for rep in range(3):
            r = np.random.default_rng([188, k, rep, len(name)])
            items = []
            for c, nc in counts.items():
                n, mk = world.present(c, r, nc)
                items += [(n[i], mk[i], int(world.rule[c])) for i in range(nc)]
            org.T = lr._ls_T(org, items, codes)
            r2 = np.random.default_rng([188, 2])
            w, _ = lr._settle_store_only(init_state(r2, C.shape[0], org.N), org, r2, org.phys.query_steps, C, M)
            vals.append(float(np.mean(decode(w[:, L], codes) == Y)))
        res[name] = float(np.mean(vals)); acc[name].append(res[name])
    print(f"{sub}: N {N} over {len(cues)} cues (min {min(cnt.values())}, max {max(cnt.values())}); store on 24 cues: learner proportions {res['learner']:.3f}, balanced {res['balanced']:.3f}", flush=True)
print("mean: " + ", ".join(f"{k} {np.mean(v):.3f}" for k, v in acc.items()))
