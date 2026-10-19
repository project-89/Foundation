"""d189: why a split register never wins routing (R5 seed 102). The d184 exact replay of the bandit suite's revision
episodes from U3's captured pre-revision state (V4's training is identical; d187b's too on the bandit suite, where no
register is recycled), logging inside address__V014a every split comparison: the own centroid's match and S(n_own),
each split centroid's match and S(n_split), the free-register count, and the routing outcome. Then, from the state after
the 10 episodes, the V4 read's view of the revised cue: per register drive, own count, excess, committed flag.
Run from v09, PYTHONPATH=../v15. argv: seed real_json out_json"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import gated_read as GR  # noqa: E402
seed, real, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
blob = pickle.load(open(os.path.join(V09, "artifacts", "v015_states", "eval_capture", f"lean_bandit_{seed}", "s2.pkl"), "rb"))
org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
assert lr.clock == 1152, lr.clock
rng = np.random.default_rng([seed, 7])
for which in ("A", "B"):
    cues = world.cues(which)
    for day in range(6):
        order = [c for c in cues for _ in range(16)]
        rng.shuffle(order)
        for c in order:
            world.present(c, rng, 1)
crng = np.random.default_rng([seed, 9])
c_star = int(crng.choice(world.cues("A")))
new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
w2 = world.revise(c_star, new_a)
real_curve = json.load(open(real))["result"]["revision"]["train_success_curve"]
routes, conf = [], []
orig_addr, orig_conf = type(lr).address__V014a, type(lr)._confirm_change


def addr(self, org_, cue, mask, regs):
    w0, fam0 = self.address__V010b(org_, cue, mask, regs)
    rec = {"clock": int(self.clock), "w0": int(w0), "fam0": bool(fam0)}
    sp = getattr(self, 'splits', {}).get(int(w0)) if fam0 and w0 >= 0 else None
    if sp:
        own = getattr(self, 'own_list', {}).get(int(w0), [])
        u = LV.unit_obs(cue[0], mask[0])
        c = np.sum(own, axis=0)
        c = c / max(np.linalg.norm(c), 1e-12)
        sn = getattr(self, 'split_n', {}).get(int(w0), [])
        rec.update(n_own=len(own), m_own=float(abs(np.vdot(c, u))), S_own=float(LV.S_law(max(len(own), 1))),
                   m_split=[float(abs(np.vdot(s, u))) for s in sp], n_split=[int(x) for x in sn],
                   S_split=[float(LV.S_law(sn[i] if i < len(sn) else self.K_REV)) for i in range(len(sp))],
                   free=int((~self.carved).sum()), split_reg={f"{k[0]},{k[1]}": int(v) for k, v in getattr(self, 'split_reg', {}).items()})
    self._addr_rec = rec
    w, fam = orig_addr(self, org_, cue, mask, regs)
    rec.update(w=int(w), fam=bool(fam))
    routes.append(rec)
    return w, fam


def logged(self, w):
    r = orig_conf(self, w)
    conf.append((int(self.clock), int(w), bool(r)))
    return r


type(lr).address__V014a = addr
type(lr)._confirm_change = logged
curve, eps = [], []
for e in range(10):
    n, m = w2.present(c_star, rng, 1)
    nr = len(routes)
    a, r = lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
    curve.append(int(r))
    eps.append({"ep": e, "reg": int(getattr(lr, '_last_w', -1)), "a": int(a), "r": int(r), "routes": routes[nr:],
                "cus": {str(k): float(v) for k, v in lr.cus.items()}, "auth": sorted(int(x) for x in getattr(lr, 'authority', set())),
                "committed": [int(x) for x in np.flatnonzero(np.asarray(lr.committed, bool))] if lr.committed is not None else [],
                "log": str(lr.log[-1])})
    print(json.dumps(eps[-1])[:900])
# the V4 read's view of the revised cue after the 10 episodes: 40 fresh presentations
P = [w2.present(c_star, np.random.default_rng([seed, 77, i]), 1) for i in range(40)]
C = np.stack([p[0][0] for p in P])
M = np.stack([p[1][0] for p in P])
drv = GR.register_drive(org, lr, C, M)
own = getattr(lr, "own_list", {}) or {}
cnt = [len(own.get(w, []) or []) or int(lr.n_acc[w]) for w in range(drv.shape[1])]
bias = [float(LV.S_law(max(int(x), 1))) for x in cnt]
com = (np.asarray(lr.carved, bool) & np.asarray(lr.committed, bool)).tolist()
top = np.argsort(-drv.mean(0))[:5]
view = [{"reg": int(w), "drive_mean": float(drv[:, w].mean()), "drive_sd": float(drv[:, w].std()), "own": int(cnt[w]),
         "bias": bias[w], "excess_mean": float(drv[:, w].mean() - bias[w]), "committed": bool(com[w]),
         "mem_action": (lr.mem_action.get(int(w)) if isinstance(getattr(lr, 'mem_action', None), dict) else None)} for w in top]
res = {"seed": seed, "cue": c_star, "old": int(world.rule[c_star]), "new": new_a, "curve": curve, "real_curve": real_curve,
       "exact": curve == real_curve, "episodes": eps, "confirms": conf, "read_view": view,
       "splits": {str(k): len(v) for k, v in getattr(lr, "splits", {}).items()}, "split_routes": int(getattr(lr, "split_routes", 0)),
       "sep_checks": [list(map(lambda z: z if isinstance(z, (int, float, bool)) else str(z), x)) for x in getattr(lr, "sep_checks", [])][-8:],
       "near_checks": [list(map(lambda z: z if isinstance(z, (int, float, bool)) else str(z), x)) for x in getattr(lr, "near_checks", [])][-8:]}
json.dump(res, open(out, "w"), indent=1, default=str)
print("curve", curve, "real", real_curve, "EXACT" if curve == real_curve else "DIFFERS")
print(json.dumps(view, default=str))
