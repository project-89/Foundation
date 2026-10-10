#!/usr/bin/env python3
"""D21 (dev): D20 with two corrections. (1) ONE STIMULUS, ONE VOTE: each prototype's vote on organ entry (i, jk) is
weighted by the RELIABILITY of its phase estimate, w = r_j r_k, r_j = reliability of the circular mean at site j from
its own n_j observations (unbiased resultant rho_j^2 = (n_j R_j^2 - 1)/(n_j - 1); r_j = 1 - (1 - rho_j^2)/(2 n_j rho_j^2),
clipped to [0, 1]; n_j < 2 -> 0), instead of the member COUNT (D20 seed 107: counts 1..94 made N_eff ~ 4.9 and 156
spurious entries passed). (2) The sleep-time body replays draw seeds from their own stream, not org.rng, so training
is identical to D17b/D19. At the final state both weightings are also computed side by side on the same state."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v091 as GQ  # noqa: E402
import learners_v08 as LV  # noqa: E402
import probe_d19_prototype_replay as D19  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import probe_d20_v092_suites as D20  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU  # noqa: E402
L91, G = GQ.L91, GQ.G
K_REPLAY = 4


def site_reliability(ph, cnt):
    R = np.abs(ph) / np.maximum(cnt, 1)
    rho2 = np.where(cnt >= 2, np.clip((cnt * R ** 2 - 1) / np.maximum(cnt - 1, 1), 0, 1), 0.0)
    return np.where(rho2 > 0, np.clip(1 - (1 - rho2) / (2 * np.maximum(cnt, 1) * np.maximum(rho2, 1e-12)), 0, 1), 0.0)


def organ_w(drives, weights, mode="soft"):
    X = np.stack(drives); Wb = np.stack(weights)                          # (B, 16, 120) each
    obs = (np.abs(X) > 1e-9 * np.abs(X).max()) & (Wb > 0)
    U = np.where(obs, X / np.maximum(np.abs(X), 1e-300), 0); w = np.where(obs, Wb, 0)
    W = w.sum(0); Z = (w * U).sum(0)
    C = np.abs(Z) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((w ** 2).sum(0), 1e-300)
    rho = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
    T = np.maximum(0.0, C - rho) * np.exp(1j * np.angle(Z)) if mode == "soft" else \
        np.where(C > rho, (X / np.maximum(np.abs(X).reshape(len(X), -1).max(1), 1e-300)[:, None, None]).mean(0), 0)
    mx = np.abs(T).max()
    return L91.S_T * T / mx if mx > 0 else T


class TwoSystemV092b(D19.OnlineProto):
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        n0 = len(self.P_sum); before = [p.copy() for p in self.P_ph]
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if r and not self.frozen:
            if len(self.P_sum) > n0:
                self.P_cnt.append(mask[0].astype(int).copy())
            else:
                for i in range(n0):
                    if not np.array_equal(before[i], self.P_ph[i]):
                        self.P_cnt[i] = self.P_cnt[i] + mask[0].astype(int); break
        return a, r

    def blocks(self, codes, org, body, seed):
        drives, wts = [], []
        for k, (ph, a, cnt) in enumerate(zip(self.P_ph, self.P_act, self.P_cnt)):
            seen = cnt > 0
            z = np.where(seen, ph / np.maximum(np.abs(ph), 1e-12), 0.0)
            if body:
                x = np.mean(D18.body_drives([{"cue": np.angle(z), "mask": seen, "action": a}] * K_REPLAY, codes, org, self, seed * 1000 + k), axis=0)
            else:
                x = np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]
            r = site_reliability(ph, cnt)
            drives.append(x); wts.append(np.broadcast_to((r[IU] * r[JU])[None, :], x.shape).copy())
        return drives, wts

    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        LV._sleep_v08(self, org, world)
        self._absorb()
        if not self.P_ph:
            return
        self._n_sleep = getattr(self, "_n_sleep", 0) + 1
        d, w = self.blocks(world.action_codes, org, True, 7919 * self._n_sleep + self._seed_base)
        if self.replay == "random":
            rng = np.random.default_rng([self._seed_base, self._n_sleep, 5])
            d = [x * np.exp(1j * rng.uniform(0, 2 * np.pi)) for x in d]
        self.T_rule = organ_w(d, w)
        self.diag.append({"protos": len(self.P_sum), "rule_nz": int((np.abs(self.T_rule) > 0).sum())})


_EXTRA = {}


def job(args):
    suite, seed = args
    G.evaluate = D20.evaluate

    def build(arm, role, s, tag):
        org, lr0 = GQ.build(GQ.CAND, role, s, tag)
        lr = TwoSystemV092b.__new__(TwoSystemV092b); lr.__dict__.update(lr0.__dict__); lr.P_ph, lr.P_cnt = [], []
        lr._seed_base = s * 100 + tag; _EXTRA["lr"], _EXTRA["org"] = lr, org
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
    res = {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(D20._SIDE), "diag": _EXTRA["lr"].diag}
    if suite in ("G1", "G2"):                                   # side by side on the final state: count vs reliability weights
        lr, org = _EXTRA["lr"], _EXTRA["org"]; world = G.make_factor_world(seed, suite)
        Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
        d, w = lr.blocks(world.action_codes, org, False, 0)
        cnt_w = [np.full(x.shape, float(len(m))) for x, m in zip(d, lr.P_mem)]
        for name, T in (("lit_reliability", organ_w(d, w)), ("lit_count", organ_w(d, cnt_w))):
            nz = np.abs(T) > 0; ro, arb = D18.reads(lr, org, world, T)
            res[name] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "cov": int((nz & sup).sum()), "spur": int((nz & ~sup).sum())}
        res["members"] = [len(m) for m in lr.P_mem]
    return res


if __name__ == "__main__":
    jobs = [(s, seed) for s in ("ladder", "bandit") for seed in (101, 102, 103, 104)] + [(s, seed) for s in ("G2", "G1") for seed in range(101, 109)]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d21_reliability_weights.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "secs")} | {"side": [(e["which"], round(e["arb"], 3), e["rule_only"] and round(e["rule_only"], 3)) for e in r["side"]]} | {k: r[k] for k in ("lit_reliability", "lit_count") if k in r}), flush=True)
            json.dump(rows, open(path, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
