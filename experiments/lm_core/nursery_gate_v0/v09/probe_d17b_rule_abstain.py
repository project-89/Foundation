#!/usr/bin/env python3
"""D17b = D17 + RULE ABSTENTION: a presentation routed to the rule system is answered by T_dense instead when the rule
organ gives it no drive (T_rule empty, or every rule entry touching it unobserved). D17 (dev 101-104, full budget, G2 G1 bandit ladder, clamp x16): COMPLEMENTARY LEARNING SYSTEMS by ARBITRATION.
Two separate organs: T_dense = v0.9's EP-learned organ (unchanged v0.9 sleep; the memorizer; org.T holds it during
training) and T_rule = the derived consistency organ (learners_v091; scale S_T, no cold commit). A persistent PROTOTYPE
table (sleep-time: rewarded archived cues absorbed into the best same-action prototype at |cos| >= theta*, else a new
one; never evicted) gives familiarity. At the read each presentation is FAMILIAR iff its best prototype match >=
theta_fam = (median member-to-own-prototype match + max match between prototypes of DIFFERENT actions) / 2 (archive-
derived, no parameter; validated on the fair twin): familiar -> gated read with T_dense coupled; novel -> T_rule.
The read never touches the archive (prototypes are sleep-time state; their bytes are reported)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v09 as GV  # noqa: E402
import learners_v08 as LV  # noqa: E402
import learners_v091 as L91  # noqa: E402
from organism_w1 import IU, JU, init_state  # noqa: E402
G = GV.G
_SIDE = []
_EVAL, _BUILD = G.evaluate, G.build


def unit_obs(cue, mask):
    u = np.where(mask, np.exp(1j * cue), 0.0)
    return u / max(np.linalg.norm(u), 1e-12)


class FamGated(L91.TwoSystemV091):
    def _absorb(self):
        for e in self.archive:
            if e.get("_abs"):
                continue
            e["_abs"] = True
            u = unit_obs(e["cue"], e["mask"]); a = e["action"]
            best, bi = -1.0, -1
            for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
                if pa == a:
                    s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
                    if s > best:
                        best, bi = s, i
            if best < L91.THETA_STAR:
                self.P_sum.append(u.copy()); self.P_act.append(a); self.P_mem.append([u])
            else:
                self.P_sum[bi] = self.P_sum[bi] + u; self.P_mem[bi].append(u)
        P = [p / max(np.linalg.norm(p), 1e-12) for p in self.P_sum]
        self.P_unit = np.stack(P) if P else None
        if len(P) >= 2:
            selfm = np.median([abs(np.vdot(P[b], u)) for b in range(len(P)) for u in self.P_mem[b]])
            X = [abs(np.vdot(P[a], P[b])) for a in range(len(P)) for b in range(a + 1, len(P)) if self.P_act[a] != self.P_act[b]]
            self.theta_fam = 0.5 * (selfm + max(X)) if X else np.inf
        else:
            self.theta_fam = np.inf

    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        LV._sleep_v08(self, org, world)                      # v0.9's EP sleep: org.T is T_dense
        self._absorb()
        mask, mean = L91.consistency_organ(L91.cluster_buckets(self.archive), world.action_codes)
        Tm = np.where(mask, mean, 0); mx = np.abs(Tm).max()
        self.T_rule = L91.S_T * Tm / mx if mx > 0 else Tm
        self.diag = getattr(self, "diag", []) + [{"mask": int(mask.sum()), "protos": len(self.P_sum), "theta_fam": round(float(self.theta_fam), 3)}]

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        codes = world.action_codes
        rng = org.rng if rng is None else rng
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0); mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        n = cue_r.shape[0]
        w0 = init_state(rng, n, org.N)
        fam = np.zeros(n, bool)
        if getattr(self, "P_unit", None) is not None:
            U = np.stack([unit_obs(cue_r[i], mask_r[i]) for i in range(n)])
            fam = np.abs(U @ self.P_unit.conj().T).max(axis=1) >= self.theta_fam
        T_rule = getattr(self, "T_rule", None)
        if T_rule is None or not np.abs(T_rule).any():
            fam[:] = True                                       # no rule held: the rule system abstains
        else:
            Z = np.where(mask_r, np.exp(1j * cue_r), 0.0)
            drive = np.abs((Z[:, IU] * Z[:, JU]) @ T_rule.T).sum(axis=1)
            fam |= drive <= 1e-12                               # no rule entry observed for this presentation
        out = np.zeros(n, int)
        T_dense = org.T
        try:
            for sel, T in ((fam, T_dense), (~fam, T_rule if T_rule is not None else T_dense)):
                rows = np.flatnonzero(sel)
                if rows.size:
                    org.T = T
                    fin = self._gated_settle(org, rng, w0[rows], cue_r[rows], mask_r[rows])
                    out[rows] = LV._mouth_scores(fin, codes).argmax(axis=1)
        finally:
            org.T = T_dense
        self.fam_log = getattr(self, "fam_log", []) + [float(fam.mean())]
        return out


def evaluate(learner, org, world, which, key=0):
    base = _EVAL(learner, org, world, which, key)
    _SIDE.append({"which": which, "key": key, "acc": base[0], "fam_frac": (learner.fam_log[-1] if getattr(learner, "fam_log", None) else None)})
    return base


_LR = {}


def job(args):
    suite, seed = args
    G.evaluate = evaluate

    def build(arm, role, s, tag):
        org, lr0 = _BUILD(arm, role, s, tag)
        lr = FamGated.__new__(FamGated); lr.__dict__.update(lr0.__dict__)
        lr.read_policy, lr.cold_commit = "organ_gated", False
        lr.P_sum, lr.P_act, lr.P_mem, lr.P_unit, lr.theta_fam = [], [], [], None, np.inf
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
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE),
            "diag": getattr(_LR.get("lr"), "diag", [])}


if __name__ == "__main__":
    jobs = [(s, seed) for s in ("ladder", "bandit", "G2", "G1") for seed in (101, 102, 103, 104)]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d17b_rule_abstain.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "9"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "secs")} |
                             {"side": [(e["which"], round(e["acc"], 3), e["fam_frac"] and round(e["fam_frac"], 3)) for e in r["side"]],
                              "last": r["diag"][-1] if r["diag"] else None}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
