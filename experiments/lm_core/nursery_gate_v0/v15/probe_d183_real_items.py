"""d183: the store refit on the learner's own sleep items. On U3's captured capacity end states, refit T from
lr._ls_items() (the archive + protected + consolidated examples the sleep refit uses) with the learner's ridge LS
(lambda 1) and with the correlation rule (store_arms.HebbRefitV4._ls_T), then read every A24 cue with the store alone
(fresh presentations). Reports accuracy on all 24 cues and on the cues no committed register owns.
Run from v09, PYTHONPATH=../v15. argv: capture_subs..."""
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
import store_arms as SA  # noqa: E402
tot = {"ls": [], "hebb": [], "cur": [], "ls_un": [], "hebb_un": [], "cur_un": []}
for sub in sys.argv[1:]:
    d = os.path.join(V09, "artifacts", "v015_states", "eval_capture", sub)
    idx = json.load(open(os.path.join(d, "index.json"))); k = max(e["k"] for e in idx)
    blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
    org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
    codes = world.action_codes
    items = lr._ls_items()
    owner = getattr(lr, "owner", {})
    owned = {int(owner.get(int(w), -1)) for w in np.flatnonzero(lr.carved & lr.committed)} - {-1}
    pool = world.cue_codes[:24]
    cnt = Counter(int(np.abs(np.exp(-1j * pool) @ np.where(m, np.exp(1j * c), 0)).argmax()) for c, m, _a in items)
    rng = np.random.default_rng(186)
    C, M, Y, Ci = [], [], [], []
    for c in range(24):
        n, mk = world.present(c, rng, 10)
        C.append(n); M.append(mk); Y += [int(world.rule[c])] * 10; Ci += [c] * 10
    C, M, Y, Ci = np.concatenate(C), np.concatenate(M), np.array(Y), np.array(Ci)
    un = np.array([c not in owned for c in Ci])
    T_cur = org.T.copy()
    res = {}
    for name, T in (("cur", T_cur), ("ls", lr._ls_T(org, items, codes)), ("hebb", SA.HebbRefitV4._ls_T(lr, org, items, codes))):
        org.T = T
        r2 = np.random.default_rng([186, 1])
        w, _ = lr._settle_store_only(init_state(r2, C.shape[0], org.N), org, r2, org.phys.query_steps, C, M)
        ok = decode(w[:, L], codes) == Y
        res[name] = (float(ok.mean()), float(ok[un].mean()) if un.any() else float("nan"))
        tot[name].append(res[name][0]); tot[name + "_un"].append(res[name][1])
    print(f"{sub}: items {len(items)} over {len(cnt)} cues (per cue min {min(cnt.values())} max {max(cnt.values())}); owned {len(owned)} | "
          f"store on all 24 / on unowned: current T {res['cur'][0]:.3f} / {res['cur'][1]:.3f}, LS refit {res['ls'][0]:.3f} / {res['ls'][1]:.3f}, "
          f"correlation refit {res['hebb'][0]:.3f} / {res['hebb'][1]:.3f}", flush=True)
print("mean over states: " + ", ".join(f"{k} {np.nanmean(v):.3f}" for k, v in tot.items()))
