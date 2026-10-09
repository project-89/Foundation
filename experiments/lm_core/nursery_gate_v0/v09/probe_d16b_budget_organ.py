#!/usr/bin/env python3
"""D16b = D16 with the rule organ given the SAME COUPLING BUDGET per output site as the dense organ (each T_rule row
scaled to the L1 norm of that T_dense row; rows the mask leaves empty stay zero; t_cap projection as always).
D16 (dev 101-104, full budget, G2 G1 bandit ladder, clamp x16): COMPLEMENTARY SUPERPOSED ORGAN. The organism keeps
v0.9's dense EP-learned organ T_dense (unchanged EP replay + kappa_T, the memorizer) AND the derived consistency organ
T_rule (learners_v091: action-split clusters at theta*, rho*(N_eff), written fresh from the archive at each sleep, no
cold commit); the body carries T = T_dense + w_rule * T_rule. w_rule = 1 (no tuning). EP replay sees the full T and
updates only T_dense. Reads: organ_gated (harness value). Compare D14 (v0.9 = T_dense only) and D15c (T_rule only)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v09 as GV  # noqa: E402
import learners_v08 as LV  # noqa: E402
import learners_v091 as L91  # noqa: E402
from organism_w1 import project_T  # noqa: E402
G = GV.G
_SIDE = []
_LR = {}
_EVAL, _BUILD = G.evaluate, G.build


class SumOrgan(L91.TwoSystemV091):
    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        Tr = getattr(self, "T_rule", np.zeros_like(org.T))
        LV._sleep_v08(self, org, world)                       # v0.9's EP sleep on the full T (incl. its cold commit)
        T_dense = org.T - Tr                                  # EP updates belong to the dense organ
        buckets = L91.cluster_buckets(self.archive)
        mask, mean = L91.consistency_organ(buckets, world.action_codes)
        Tm = np.where(mask, mean, 0); mx = np.abs(Tm).max()
        l1d = np.abs(T_dense).sum(axis=1, keepdims=True); l1r = np.abs(Tm).sum(axis=1, keepdims=True)
        self.T_rule = np.where(l1r > 0, Tm * l1d / np.maximum(l1r, 1e-300), 0)
        org.T = project_T(T_dense + self.T_rule, org.t_cap, org.t_scope)
        self.diag = getattr(self, "diag", []) + [{"mask": int(mask.sum()), "dense_nz": float((np.abs(T_dense) > 0).mean()), "rule_max": float(np.abs(self.T_rule).max()), "dense_max": float(np.abs(T_dense).max())}]


def evaluate(learner, org, world, which, key=0):
    base = _EVAL(learner, org, world, which, key)
    _SIDE.append({"which": which, "key": key, "organ_gated": base[0]})
    return base


def job(args):
    suite, seed = args
    G.evaluate = evaluate

    def build(arm, role, s, tag):
        org, lr0 = _BUILD(arm, role, s, tag)
        lr = SumOrgan.__new__(SumOrgan); lr.__dict__.update(lr0.__dict__)
        lr.read_policy, lr.cold_commit = "organ_gated", False
        _LR["lr"] = lr
        return org, lr
    G.build = build
    del _SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = G.suite_ladder(GV.CAND, "native", seed, G.CFG["per_cue"])
    elif suite == "bandit":
        out = G.suite_bandit(GV.CAND, "native", seed, G.CFG["per_cue"])
    else:
        out = G.suite_factor(GV.CAND, "native", seed, G.CFG["per_cue"], suite)
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE), "diag": getattr(_LR.get("lr"), "diag", [])}


if __name__ == "__main__":
    jobs = [(s, seed) for s in ("ladder", "bandit", "G2", "G1") for seed in (101, 102, 103, 104)]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d16b_budget_organ.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "secs")} |
                             {"side": [(e["which"], round(e["organ_gated"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
