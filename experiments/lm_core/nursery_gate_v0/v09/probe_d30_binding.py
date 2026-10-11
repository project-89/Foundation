#!/usr/bin/env python3
"""D30 (dev, item 3): REGISTER BINDING. Addressing routes a presentation to the best carved register when its key match
>= theta_new = 0.5; factor-sharing cues match ~0.5-0.6, so presentations are MISROUTED (contaminating keys and action
labels: D25/D28). Derived binding threshold (as theta_fam): theta_bind = (median match of each register's own archived
presentations to its key + max key-key match between registers whose archived actions differ) / 2, recomputed at every
sleep from the organism's own keys (theta_new before the first sleep; never below it). Pacemaker eps 10 + quench 40
(D27). Arms: binding off / on; dev seeds 101-104, G2. Measures: G2 test, misroute rate (instrumentation: familiar
presentations whose register owner != cue), action-label errors, the REGISTER-ONLY rule organ (two-stage replay, D27)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import pacemaker as PM  # noqa: E402
import learners_v092 as L2  # noqa: E402
import learners_v08 as LV  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import P, init_state  # noqa: E402
G = GR.G


def key_vec(org, units):
    K = org.C[np.ix_(units, np.arange(16))]
    return K / np.maximum(np.linalg.norm(K, axis=1, keepdims=True), 1e-12)


class Bound(L2.TwoSystemV092):
    def address(self, org, cue, mask, regs):
        th = getattr(self, "_theta_bind", None)
        if th is None:
            return super().address(org, cue, mask, regs)
        saved = self.theta_new
        self.theta_new = max(saved, th)
        try:
            return super().address(org, cue, mask, regs)
        finally:
            self.theta_new = saved

    def sleep(self, org, world):
        super().sleep(org, world)
        if self.frozen or not self.archive:
            return
        regs = self._regs(org)
        carved = [int(w) for w in np.flatnonzero(self.carved)]
        selfm, acts = [], {}
        for e in self.archive:
            if e["reg"] >= 0 and self.carved[e["reg"]]:
                selfm.append(self.key_match(org, e["cue"][None], e["mask"][None], regs[e["reg"]]))
                acts.setdefault(e["reg"], []).append(e["action"])
        maj = {w: int(np.bincount(a).argmax()) for w, a in acts.items()}
        X = []
        for i, a in enumerate(carved):
            for b in carved[i + 1:]:
                if a in maj and b in maj and maj[a] != maj[b]:
                    ka, kb = key_vec(org, regs[a]), key_vec(org, regs[b])
                    X.append(float(np.mean(np.abs(np.sum(ka * np.conj(kb), axis=1)))))
        if selfm and X:
            self._theta_bind = 0.5 * (float(np.median(selfm)) + max(X))
        self.bind_log = getattr(self, "bind_log", []) + [getattr(self, "_theta_bind", None)]


def register_organ(lr, org, world, seed):
    regs = lr._regs(org); codes = world.action_codes; ph = org.phys
    sup = np.abs(T3.ideal_T(world, 1.0)) > 0
    T0 = org.T; org.T = np.zeros_like(T0); X = []; label_err = 0; n = 0
    try:
        for w in np.flatnonzero(lr.carved):
            acts = [e["action"] for e in lr.archive if e["reg"] == w]
            if lr.n_acc[w] < 2 or not acts:
                continue
            a = int(np.bincount(acts).argmax()); owner = lr.owner.get(int(w), -1)
            n += 1; label_err += int(owner >= 0 and int(world.rule[owner]) != a)
            q = lr.engage(org, regs, w).copy(); q[regs[w]] += 3.0; q[P] -= 1.5
            r0 = np.random.default_rng([seed, 101, int(w)])
            free, _ = PM.langevin(init_state(r0, 8, org.N), org, r0, LV._STEPS, None, None, mu_extra=q)
            _, smp = PM.langevin(free, org, r0, LV._STEPS, None, None, None, 0.0, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
            m_ = np.exp(1j * np.angle(smp[..., P].reshape(-1, 16))).mean(0); mask = np.abs(m_) > 0.5
            if mask.sum() >= 2:
                X.append(L2.body_drive(org, lr, np.angle(m_), mask, codes[a], seed * 1000 + int(w), 4))
    finally:
        org.T = T0
    out = {"label_errors": label_err, "n_regs": n}
    if len(X) >= 2:
        T = L2.cgp_organ(X, [np.ones_like(x, dtype=float) for x in X]); nz = np.abs(T) > 0
        ro, arb = D18.reads(lr, org, world, T)
        out.update({"reg_organ_rule_only": round(ro, 3), "reg_organ_cov": int((nz & sup).sum()), "reg_organ_spur": int((nz & ~sup).sum())})
    return out


def job(args):
    arm, seed = args
    PM.install()
    t0 = time.time()
    world = G.make_factor_world(seed, "G2")
    org, lr0 = GR.build(GR.CAND, "native", seed, 60); org.pacemaker_eps = 10.0
    cls = Bound if arm == "bind_on" else L2.TwoSystemV092
    lr = cls.__new__(cls); lr.__dict__.update(lr0.__dict__); lr.quench = 40.0
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    te = G.evaluate(lr, org, world, "test", 1)[0]
    s = lr.addressing_summary()
    out = {"arm": arm, "seed": seed, "G2_test": round(te, 3), "misroute_rate": s["misroute_rate"], "registers_carved": s["registers_carved"],
           "theta_bind": [round(x, 3) if x is not None else None for x in getattr(lr, "bind_log", [])]}
    out.update(register_organ(lr, org, world, seed)); out["secs"] = round(time.time() - t0, 1)
    return out


if __name__ == "__main__":
    jobs = [(a, s) for s in (101, 102, 103, 104) for a in ("bind_off", "bind_on")]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d30_binding.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)
