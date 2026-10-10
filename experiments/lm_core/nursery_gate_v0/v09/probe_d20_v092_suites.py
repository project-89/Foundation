#!/usr/bin/env python3
"""D20 (dev): the PHYSICAL-CONSISTENCY learner as a whole organism, all suites. TwoSystemV092 = v0.9.1 (v0.9 body and
dense EP memorizer, familiarity arbitration with rule abstention, gated read) with the rule organ produced at EVERY
sleep by: online prototypes (every rewarded presentation, wake) -> each prototype REPLAYED THROUGH THE BODY (K = 4,
sensory clamped to its phases, output nudged to its action, EP contrast of triple moments) -> LOCAL coherence-gated
plasticity (soft, exact rho*(N_eff)) -> T_rule. Nothing digital touches the organ values; the prototype table and the
familiarity gate remain learner-side. Suites: G2, G1 on dev 101-108; bandit, ladder on dev 101-104. Reads at every
evaluation: arbitrated (harness value) and rule-only (side)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v091 as GQ  # noqa: E402
import learners_v08 as LV  # noqa: E402
import probe_d19_prototype_replay as D19  # noqa: E402
L91, G = GQ.L91, GQ.G
K_REPLAY = 4
_SIDE = []
_EVAL = G.evaluate


class TwoSystemV092(D19.OnlineProto):
    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        LV._sleep_v08(self, org, world)                                   # the dense memorizer: v0.9, unchanged
        self._absorb()
        if not self.P_ph:
            return
        self._n_sleep = getattr(self, "_n_sleep", 0) + 1
        blocks = D19.proto_blocks(self, world.action_codes, org, True, 7919 * self._n_sleep + int(org.rng.integers(1 << 30)), K_REPLAY)
        if self.replay == "random":
            rng = np.random.default_rng(int(org.rng.integers(2**63)))
            blocks = [(x * np.exp(1j * rng.uniform(0, 2 * np.pi)), n) for x, n in blocks]
        self.T_rule, C = D19.organ(blocks, "soft")
        self.diag.append({"protos": len(self.P_sum), "rule_nz": int((np.abs(self.T_rule) > 0).sum()), "theta_fam": round(float(self.theta_fam), 4)})


def rule_only(lr, org, world, which, key):
    rng = np.random.default_rng([G.EVAL_SEED, key]); cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * G.EVAL_REPS
    if lr.T_rule is None or not np.abs(lr.T_rule).any():
        return None
    cue, mask, truth = np.concatenate(cues), np.concatenate(masks), np.array(truth)
    T0 = org.T; org.T = lr.T_rule
    try:
        fin = lr._gated_settle(org, np.random.default_rng([G.EVAL_SEED, 2, key]), D19.init_state(np.random.default_rng(5), cue.shape[0], org.N), cue, mask)
    finally:
        org.T = T0
    return float(np.mean(LV._mouth_scores(fin, world.action_codes).argmax(1) == truth))


def evaluate(learner, org, world, which, key=0):
    st = org.rng.bit_generator.state if org is not None else None
    base = _EVAL(learner, org, world, which, key)
    ro = rule_only(learner, org, world, which, key) if org is not None else None
    if st is not None:
        org.rng.bit_generator.state = org.rng.bit_generator.state     # (rule_only uses its own rngs)
    _SIDE.append({"which": which, "key": key, "arb": base[0], "rule_only": ro})
    return base


def job(args):
    suite, seed = args
    G.evaluate = evaluate

    def build(arm, role, s, tag):
        org, lr0 = GQ.build(GQ.CAND, role, s, tag)
        lr = TwoSystemV092.__new__(TwoSystemV092); lr.__dict__.update(lr0.__dict__); lr.P_ph = []
        return org, lr
    G.build = build
    del _SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = G.suite_ladder(GQ.CAND, "native", seed, G.CFG["per_cue"])
    elif suite == "bandit":
        out = G.suite_bandit(GQ.CAND, "native", seed, G.CFG["per_cue"])
    else:
        out = G.suite_factor(GQ.CAND, "native", seed, G.CFG["per_cue"], suite)
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE)}


if __name__ == "__main__":
    jobs = [(s, seed) for s in ("ladder", "bandit") for seed in (101, 102, 103, 104)] + [(s, seed) for s in ("G2", "G1") for seed in range(101, 109)]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d20_v092_suites.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "secs")} | {"side": [(e["which"], round(e["arb"], 3), e["rule_only"] and round(e["rule_only"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(path, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
