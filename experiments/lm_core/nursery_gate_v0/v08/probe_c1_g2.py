#!/usr/bin/env python3
"""v0.8 dev probe C1 (dev seeds 101-104): WHY does sleep consolidation not learn the G2 addition law?
Candidate: v0.8 so far (v0.7 two-system, own replay, coupling keys theta 0.50, reconsolidation gate 0.70). Arms differ ONLY
in what the sleep replays and whether the cold commit applies (DIAGNOSTIC; the oracle arms read the world's truth):
  actual        the organism's own archive (v0.7 sleep, balanced over registers)
  oracle        each replay = a FRESH noisy presentation of a training combination drawn uniformly, with its correct action
  oracle_nocc   oracle without the cold commit (every sleep accepted)
Instrumentation after every sleep: accepted?, archive size and combination coverage (per true cue id; diagnostic),
|T| mean, and ORGAN-ONLY accuracy (registers quenched) on fresh presentations of the train and held-out combinations."""
import json, os, sys, time
import multiprocessing as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import probe_a3_bandit as P  # noqa: E402
import organism_w1 as ow  # noqa: E402
from learners_v08 import TwoSystemV08  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402
_BUILT = []


class C1Learner(TwoSystemV08):
    def __init__(self, sleep_mode="actual", **kw):
        super().__init__(**kw)
        self.sleep_mode, self.c1_log, self._world = sleep_mode, [], None

    def _organ_only(self, org, world, which):
        rng = np.random.default_rng([4242, len(self.c1_log), {"train": 1, "test": 2}[which]])   # (C2 note: hash() was per-process random)
        cues, masks, truth = [], [], []
        for c in world.cues(which):
            n, m = world.present(c, rng, 24); cues.append(n); masks.append(m); truth += [world.rule[c]] * 24
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        w, _ = langevin(init_state(rng, len(truth), org.N), org, rng, org.phys.query_steps, np.concatenate(cues),
                        np.concatenate(masks), mu_extra=q)
        return float(np.mean(decode(w[:, L], world.action_codes) == np.array(truth)))

    def sleep(self, org, world):
        if self.sleep_mode != "actual" and self.archive:
            real = self.archive
            rng = np.random.default_rng([919, len(self.sleep_log)])
            tr = world.cues("train")
            if self.sleep_mode == "oracle_partial":                  # coverage matched to the organism: only combos
                tr = sorted({e["cue_idx"] for e in real if e.get("cue_idx", -1) >= 0}) or tr   # already in its archive
            fake = []
            for _ in range(max(len(real), 64)):
                c = int(tr[int(rng.integers(len(tr)))]); n, m = world.present(c, rng, 1)
                fake.append({"cue": n[0], "mask": m[0], "action": int(world.rule[c]), "reg": c})   # reg = combo: balanced per combo
            self.archive = fake
            if self.sleep_mode == "oracle_nocc":
                self.slow_accuracy = lambda org, codes: 0.0                                        # accept every sleep
            super().sleep(org, world)
            self.archive = real
        else:
            super().sleep(org, world)
        if org.T is not None and self.sleep_log:
            cov = sorted({int(e.get("cue_idx", -1)) for e in self.archive})
            purity, n_cl = None, None
            if getattr(self, "replay_balance", "register") in ("cluster", "prototype") and self.archive:
                from learners_v08 import _sleep_clusters
                cl = _sleep_clusters(self)
                n_cl = len(cl)
                purity = round(sum(max(np.bincount([max(e.get("cue_idx", 0), 0) for e in g])) for g in cl) / len(self.archive), 3)
            self.c1_log.append({"purity": purity, "n_clusters": n_cl,
                                "sleep": len(self.sleep_log), "accepted": bool(self.sleep_log[-1][0]),
                                "before": round(self.sleep_log[-1][1], 3), "after": round(self.sleep_log[-1][2], 3),
                                "archive": len(self.archive), "T_absmean": round(float(np.abs(org.T).mean()), 5),
                                "organ_train": round(self._organ_only(org, world, "train"), 3),
                                "organ_test": round(self._organ_only(org, world, "test"), 3)})

    def _archive(self, cue, mask, a, w):
        super()._archive(cue, mask, a, w)
        if self.archive and getattr(self, "_cur_cue", None) is not None:
            self.archive[-1]["cue_idx"] = self._cur_cue

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._cur_cue = cue_idx
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)


def build(arm, role, seed, tag):
    mode = arm.split("-", 1)[1]
    rid = P.G2.ROLES.index(role)
    org = ow.Organism.grow(ow.Body(**P.G.BODY), [seed, 101], [seed, 202, rid, tag], triad=True, t_cap=P.G.T_CAP)
    kw = {k: v for k, v in P.G.LEARNER.items() if k not in ("vigilance",)}
    kw.update(P.G2.V07); kw.update(replay="own", arbitrate=True, theta_new=0.50)
    lr = C1Learner(sleep_mode=mode, frozen=(role == "frozen"), theta_protect=0.70, **kw)
    _BUILT.append(lr)
    return org, lr


def job(args):
    mode, seed = args
    P.G.build = build
    P.G.ARMS["c1-" + mode] = dict(kind="osc", triad=True, roles=("native",))
    t0 = time.time()
    out = P.G.suite_factor("c1-" + mode, "native", seed, P.G.CFG["per_cue"], "G2")
    lr = _BUILT[-1]
    arch_cov = sorted({e.get("cue_idx", -1) for e in lr.archive})
    return {"mode": mode, "seed": seed, "secs": round(time.time() - t0, 1), "G2_train": out["train_after"],
            "G2_test": out["test_after"], "T_absmean": out.get("T_absmean"), "archive_cues": arch_cov,
            "sleeps": lr.c1_log}


if __name__ == "__main__":
    jobs = [(m, s) for s in range(101, 105) for m in ("actual", "oracle", "oracle_nocc")]
    rows = []
    with mp.get_context("spawn").Pool(6) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_c1_g2.json"), "w"), indent=1)
    for m in ("actual", "oracle", "oracle_nocc"):
        rs = sorted([r for r in rows if r["mode"] == m], key=lambda r: r["seed"])
        last = [r["sleeps"][-1] for r in rs if r["sleeps"]]
        print(f"{m:12s} suite G2 test {np.round([r['G2_test'] for r in rs], 3).tolist()} | organ-only test (last sleep) "
              f"{[l['organ_test'] for l in last]} train {[l['organ_train'] for l in last]} | accepted "
              f"{[sum(s['accepted'] for s in r['sleeps'])/max(1,len(r['sleeps'])) for r in rs]} | |T| {[l['T_absmean'] for l in last]}")
