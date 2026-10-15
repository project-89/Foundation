#!/usr/bin/env python3
"""D96 (v0.14 dev): WHERE do the A24 cues that the CLS learners never learn get lost? Trains A24 exactly as
suites_v014.suite_capacity does (same world, builder and streams) with a tracing subclass of the named learner, then
writes, per cue: presentations by path (no register / familiar register / novel register, T proposed or explored),
reward rate on each path, the first day the cue was rewarded, whether a consolidated memory covers it, the final pooled
accuracy and slow-store-only accuracy; and, per day (sleep): committed / carved / released / refused / recycled /
consolidated counts and the LS acceptance entry.
argv: CLASS_SPEC SEED [PER_CUE]   (CLASS_SPEC as in run_v014_dev, e.g. learners_v014_dev:V014v)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_v014_dev as R  # noqa: E402  (installs the v0.13 harness hooks)
import suites_v014 as S14  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
G = S14.G


def traced(cls):
    class Trace(cls):
        def _instrument(self, cue_idx, w, familiar, cue, mask):
            self._tr_w, self._tr_fam = int(w), bool(familiar)
            return super()._instrument(cue_idx, w, familiar, cue, mask)

        def episode(self, org, cue_idx, cue, mask, world, reward_fn):
            e0, p0 = getattr(self, "explored", 0), getattr(self, "proposed", 0)
            self._tr_w, self._tr_fam = -9, False
            a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
            de, dp = getattr(self, "explored", 0) - e0, getattr(self, "proposed", 0) - p0
            self.trace = getattr(self, "trace", []) + [(int(cue_idx), int(self._tr_w), int(self._tr_fam), int(de > 0),
                                                        int(dp > 0), int(r), int(self.committed.sum()),
                                                        int(getattr(self, "_sleep_epoch", 0)))]
            return a, r

        def sleep(self, org, world):
            out = super().sleep(org, world)
            self.days = getattr(self, "days", []) + [{
                "committed": int((self.carved & self.committed).sum()), "carved": int(self.carved.sum()),
                "released": int(getattr(self, "released", 0)), "refused": int(getattr(self, "refused_evict", 0)),
                "recycled": int(getattr(self, "recycled", 0)), "consolidated": len(getattr(self, "consol", {}) or {}),
                "ls": list(getattr(self, "ls_log", [])[-1]) if getattr(self, "ls_log", None) else None}]
            return out
    Trace.__name__ = "Trace" + cls.__name__
    return Trace


def main():
    spec, seed = sys.argv[1], int(sys.argv[2])
    per_cue = int(sys.argv[3]) if len(sys.argv) > 3 else 96
    n_a = 24
    cls = traced(R.load_class(spec))
    org, lr0 = R.G13.G11._V092_BUILD(R.G13.GR.CAND, "native", seed, 80)
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed, n_a=n_a)
    rng, rr = np.random.default_rng([seed, 7, n_a]), np.random.default_rng([seed, 8, n_a])
    T0 = None if org.T is None else org.T.copy()
    Tr0 = getattr(lr, "T_rule", None); Tr0 = None if Tr0 is None else np.array(Tr0, copy=True)
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    os.makedirs(os.path.join(HERE, "artifacts", "dev"), exist_ok=True)
    raw = os.path.join(HERE, "artifacts", "dev", f"probe_d96_raw_{spec.split(':')[1]}_{seed}.json")
    json.dump({"trace": lr.trace, "days": lr.days, "log": [list(map(int, e)) for e in lr.log]}, open(raw + ".tmp", "w"))
    os.replace(raw + ".tmp", raw)                                 # raw trace first: the analysis below cannot lose it
    acc, per = S14._pooled_world(lr, org, world, "A")
    lr_s, org_s = S14.S12._ablated(lr, org, list(range(len(lr.carved))), False, T0, Tr0)
    slow, slow_per = S14._pooled_world(lr_s, org_s, world, "A")
    cues = world.cues("A")
    codes = {c: np.exp(1j * world.cue_codes[c]) / np.sqrt(len(world.cue_codes[c])) for c in cues}
    cons_cue = {}
    for k, d in (getattr(lr, "consol", {}) or {}).items():
        c = d.get("centroid")
        if c is not None:
            best = max(cues, key=lambda q: abs(np.vdot(codes[q], c)))
            cons_cue[int(best)] = cons_cue.get(int(best), 0) + 1
    tr = np.array(lr.trace)
    per_cue_out = {}
    for c in cues:
        t = tr[tr[:, 0] == c]
        noreg, fam = t[:, 1] < 0, (t[:, 1] >= 0) & (t[:, 2] == 1)
        nov = (t[:, 1] >= 0) & (t[:, 2] == 0)
        prop, expl = nov & (t[:, 4] == 1), nov & (t[:, 3] == 1)
        rew_days = t[t[:, 5] == 1][:, 7]

        def rate(m):
            return [int(m.sum()), round(float(t[m, 5].mean()), 3) if m.any() else None]
        per_cue_out[int(c)] = {"acc": round(per[c], 3), "slow": round(slow_per[c], 3), "consolidated": cons_cue.get(int(c), 0),
                               "noreg": rate(noreg), "familiar": rate(fam), "novel_proposed": rate(prop),
                               "novel_explored": rate(expl), "first_reward_day": int(rew_days.min()) if rew_days.size else None,
                               "last_day_reward_rate": round(float(t[t[:, 7] == t[:, 7].max(), 5].mean()), 3)}
    out = {"spec": spec, "seed": seed, "per_cue": per_cue, "A": acc, "slow_only": slow, "days": lr.days,
           "per_cue_trace": per_cue_out, "counters": {k: int(getattr(lr, k, 0) or 0) for k in
                                                       ("explored", "proposed", "released", "refused_evict", "recycled",
                                                        "consol_hits", "release_refused")}}
    os.makedirs(os.path.join(HERE, "artifacts", "dev"), exist_ok=True)
    path = os.path.join(HERE, "artifacts", "dev", f"probe_d96_trace_{spec.split(':')[1]}_{seed}.json")
    json.dump(out, open(path + ".tmp", "w"), indent=1, default=float)
    os.replace(path + ".tmp", path)
    print(json.dumps({"done": path, "A": acc, "slow": slow}))


if __name__ == "__main__":
    main()
