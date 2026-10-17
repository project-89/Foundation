#!/usr/bin/env python3
"""d165: why the drive read loses revision in the CLS arm (d161 R5 2/4 with training identical to d151, whose routed
read passes 4/4). On the captured bandit evaluation states (capture_eval; cls_bandit_<seed> for the CLS arm, bandit_<seed>
for U3), for the revised cue c* at the revision state and at the last post-sleep state, per presentation (the suite's
presentation streams):
  routed   the learner's own read and its final writer (probe_d164 instrumentation: layer, kind, register)
  drive    the drive-gated read (theta 0.55, store 0.25, rule organ 2, store off when familiar): branch, winning register,
           its drive and n_acc, and the action that register remembers (mem_action)
  parts    every presentation through each branch configuration: registers only (familiar branch), the novel branch
           (0.25 T + 2 T_rule, registers off), the dense store alone and the rule organ alone (registers off)
Output: v09/artifacts/dev/probe_d165_<capture>.json
argv: CAPTURE_SUBDIR [WAIT_FOR (a file that marks the capture complete; polled every 30 s)]   (run from v09 with
PYTHONPATH=../v15)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import collections, json, pickle, sys, time  # noqa: E401,E402
from dataclasses import replace  # noqa: E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import run_v014_dev as R  # noqa: E402,F401  (loads the harness chain, so pickled learners resolve)
import learner_v015 as LV  # noqa: E402
import organism_w1 as ow  # noqa: E402
import gated_read as GR2  # noqa: E402
import capture_eval  # noqa: E402,F401
import probe_d164_routed_writer as P164  # noqa: E402
from probe_d158_capture_reads import CAP, GW, present  # noqa: E402


def load(sub, k):
    d = pickle.load(open(os.path.join(CAP, sub, f"s{k}.pkl"), "rb"))
    return ow.Organism.from_checkpoint(d["org"]), pickle.loads(d["lr"]), pickle.loads(d["world"])


def branch_answers(org, lr, C, M, codes, rng, T, regs_out):
    B, N = lr.reps, org.N
    Cc = np.array(org.C, copy=True)
    if regs_out:
        h = np.arange(N)[org.body.hidden]
        Cc[h, :] = 0.0; Cc[:, h] = 0.0
    o = replace(org, C=Cc, T=T, body=replace(org.body, lam=3.0))
    fin, _ = LV.settle_raw(LV.init_state(rng, C.shape[0] * B, N), o, rng, org.phys.query_steps, np.repeat(C, B, 0),
                           np.repeat(M, B, 0))
    return LV.mouth_scores(fin, codes).reshape(C.shape[0], B, -1).mean(1).argmax(1)


def main():
    sub = sys.argv[1]
    if len(sys.argv) > 2:
        while not os.path.exists(sys.argv[2]):
            time.sleep(30)
    index = json.load(open(os.path.join(CAP, sub, "index.json")))
    orig = index[0]["rule"]
    rev = min(e["k"] for e in index if e["rule"] != orig)
    c_star = int(next(c for c in orig if index[rev]["rule"][c] != orig[c]))
    olds = [e["k"] for e in index if e["k"] > rev and e["rule"] == orig]
    news = [e["k"] for e in index if e["k"] >= rev and e["rule"] != orig]
    out = {"capture": sub, "c_star": c_star, "old_action": int(orig[str(c_star)]), "new_action": int(index[rev]["rule"][str(c_star)]),
           "states": {}}
    for k in sorted(set([rev, max(news)] + ([max(olds)] if olds else []))):
        org, lr, world = load(sub, k)
        which = "A" if c_star in [int(c) for c in world.cues("A")] else "B"
        keys = sorted({kk for w, kk in index[k]["evals"] if w == which})
        P164.instrument(lr)
        Tr = getattr(lr, "T_rule", None)
        Tr = np.zeros_like(org.T) if Tr is None else Tr
        regs_mem = getattr(lr, "mem_action", {}) or {}
        n_acc = np.asarray(lr.n_acc, dtype=int)
        rec = collections.defaultdict(list)
        for key in keys:
            C, M, truth, ids = present(world, which, key)
            j = ids.index(c_star) if c_star in ids else [int(c) for c in ids].index(c_star)
            sl = slice(j * GW.EVAL_REPS, (j + 1) * GW.EVAL_REPS)
            del P164.LOG[:]
            a_r = np.asarray(lr.respond(org, None, C, M, world, rng=np.random.default_rng([GW.EVAL_SEED, 1, key])))
            last = {}
            for layer, i, kind, w in P164.LOG:
                if i is not None:
                    last[i] = (layer, kind, w)
            C1, M1, t1 = C[sl], M[sl], truth[sl]
            a_d, _, fam = GR2.drive_gated_read(org, lr, C1, M1, world.action_codes, np.random.default_rng([GW.EVAL_SEED, 2, key]),
                                               0.55, 0.25)
            drv = GR2.register_drive(org, lr, C1, M1)
            w_d = drv.argmax(1)
            r3 = np.random.default_rng([GW.EVAL_SEED, 3, key])
            parts = {"regs_only": branch_answers(org, lr, C1, M1, world.action_codes, r3, 2.0 * Tr, False),
                     "novel_branch": branch_answers(org, lr, C1, M1, world.action_codes, r3, 0.25 * org.T + 2.0 * Tr, True),
                     "store_alone": branch_answers(org, lr, C1, M1, world.action_codes, r3, org.T, True),
                     "rule_alone": branch_answers(org, lr, C1, M1, world.action_codes, r3, Tr, True)}
            rec["routed"] += (a_r[sl] == t1).tolist()
            rec["routed_writer"] += [":".join(str(x) for x in last.get(i, ("none", "none", -1))) for i in range(sl.start, sl.stop)]
            rec["drive"] += (a_d == t1).tolist()
            rec["drive_ans"] += a_d.tolist()
            rec["familiar"] += (fam >= 0.55).tolist()
            rec["w_d"] += w_d.tolist()
            rec["fam"] += np.round(fam, 3).tolist()
            rec["w_d_mem_action"] += [regs_mem.get(int(w)) for w in w_d]
            rec["w_d_n_acc"] += n_acc[w_d].tolist()
            for name, a in parts.items():
                rec[name] += (a == t1).tolist()
                rec[name + "_ans"] += a.tolist()
        summ = {kk: float(np.mean(v)) for kk, v in rec.items() if kk in ("routed", "drive", "familiar", "regs_only", "novel_branch",
                                                                         "store_alone", "rule_alone")}
        summ["routed_writers"] = dict(collections.Counter(rec["routed_writer"]))
        summ["w_d"] = dict(collections.Counter(int(w) for w in rec["w_d"]))
        summ["w_d_mem_action"] = dict(collections.Counter(str(a) for a in rec["w_d_mem_action"]))
        summ["drive_ans"] = dict(collections.Counter(int(a) for a in rec["drive_ans"]))
        for name in ("regs_only", "novel_branch", "store_alone", "rule_alone"):
            summ[name + "_ans"] = dict(collections.Counter(int(a) for a in rec[name + "_ans"]))
        summ["fam_mean"] = float(np.mean(rec["fam"]))
        summ["authority"] = sorted(int(x) for x in (getattr(lr, "authority", set()) or []))
        summ["committed"] = np.flatnonzero(np.asarray(lr.committed, bool)).tolist() if lr.committed is not None else []
        summ["rule_now"] = int(index[k]["rule"][str(c_star)])
        out["states"][f"s{k}"] = summ
    dst = os.path.join(V09, "artifacts", "dev", f"probe_d165_{sub}.json")
    json.dump(out, open(dst + ".tmp", "w"), indent=1)
    os.replace(dst + ".tmp", dst)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
