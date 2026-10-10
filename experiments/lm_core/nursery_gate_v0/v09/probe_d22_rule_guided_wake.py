#!/usr/bin/env python3
"""D22 (dev): D21 (physical consistency, reliability-weighted votes) + RULE-GUIDED WAKE. In v0.9's episode the slow
system PROPOSES for a novel (unfamiliar) cue when confident (tau_conf), otherwise the organism explores; the proposal
settle couples org.T. Here the proposal couples the RULE organ whenever it holds drive for the cue (else the dense
organ): the generalizer guides behaviour on novel inputs (complementary learning systems; as the digital twin acts with
its organ), so hard cues earn rewards and the evidence for consistency stays rich (D20 seed 107: wake reward 0.40, six
cues with 0-10 rewards, rule organ 0.41). Rewards gate every write, so evidence stays correct-only. The EP sleep and
registers are unchanged; org.T always holds the dense organ outside the proposal settle."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import probe_d21_reliability_weights as D21  # noqa: E402
import probe_d20_v092_suites as D20  # noqa: E402
from organism_w1 import IU, JU  # noqa: E402
GQ, G = D21.GQ, D21.G


class TwoSystemV092c(D21.TwoSystemV092b):
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        Tr = getattr(self, "T_rule", None)
        use = False
        if Tr is not None and np.abs(Tr).any():
            z = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            use = np.abs((z[IU] * z[JU]) @ Tr.T).sum() > 1e-12
        if not use:
            self.wake_rule_log = getattr(self, "wake_rule_log", []) + [0]
            return super().episode(org, cue_idx, cue, mask, world, reward_fn)
        T_dense = org.T
        org.T = Tr
        try:
            out = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        finally:
            org.T = T_dense
        self.wake_rule_log = getattr(self, "wake_rule_log", []) + [1]
        return out


def job(args):
    suite, seed = args
    G.evaluate = D20.evaluate

    def build(arm, role, s, tag):
        org, lr0 = GQ.build(GQ.CAND, role, s, tag)
        lr = TwoSystemV092c.__new__(TwoSystemV092c); lr.__dict__.update(lr0.__dict__); lr.P_ph, lr.P_cnt = [], []
        lr._seed_base = s * 100 + tag; D21._EXTRA["lr"], D21._EXTRA["org"] = lr, org
        return org, lr
    G.build = build
    del D20._SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = G.suite_ladder(GQ.CAND, "native", seed, G.CFG["per_cue"])
    elif suite == "bandit":
        out = G.suite_bandit(GQ.CAND, "native", seed, G.CFG["per_cue"])
    else:
        out = G.suite_factor(GQ.CAND, "native", seed, G.CFG["per_cue"], suite)
    lr = D21._EXTRA["lr"]
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(D20._SIDE), "diag": lr.diag,
            "wake_rule_frac": float(np.mean(getattr(lr, "wake_rule_log", [0]))), "members": [len(m) for m in lr.P_mem]}


if __name__ == "__main__":
    jobs = [(s, seed) for s in ("ladder", "bandit") for seed in (101, 102, 103, 104)] + [(s, seed) for s in ("G2", "G1") for seed in range(101, 109)]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d22_rule_guided_wake.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "secs", "wake_rule_frac")} | {"train_success": round(r["out"].get("train_success", r["out"].get("train_success_A", 0)) if isinstance(r["out"], dict) else 0, 3)} | {"side": [(e["which"], round(e["arb"], 3), e["rule_only"] and round(e["rule_only"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(path, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
