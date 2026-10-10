#!/usr/bin/env python3
"""D19 (dev seeds 101-108, G2 and G1, full budget): EVIDENCE-RICH PHYSICAL CONSISTENCY. D18: the local CGP rule
works on literal drives (G2 0.865 ~ the digital 0.873), but per-stimulus estimates from the archive (~8 pre-commit
samples per cluster) are noisy: rule-entry consistency sits at 0.87-0.92, BELOW rho* = 0.953, so body-measurement noise
(-0.02..-0.03) drops 52 of 64 rule entries. A stimulus's consistency drive is fully determined by its cue phases and
action, so the noise-averaged PROTOTYPE (a running mean over EVERY rewarded presentation, 16 numbers -- physically what
a register key is) gives a near-noiseless block drive.
Learner: TwoSystemV091 with the prototype table updated ONLINE on every rewarded episode (wake; training unchanged:
prototypes are only used at the read and here). At the trained state, one block per prototype (weight = members):
  P_LIT   drive = code(a) (x) conj(phat_j phat_k), phat = unit circular-mean phasor per observed site;
  P_BODY  the prototype REPLAYED THROUGH THE BODY: sensory clamped to arg(phat) on observed sites (others silenced),
          output nudged to code(a), EP contrast of triple moments (organ off, registers quenched + disconnected), B = 4.
Body replays per prototype K in {1, 4, 16} (sampling-noise convergence). Organs: hard (mean of normalized block drives, masked at rho*(N_eff)) and soft CGP (rectified margin), EXACT threshold
(no noise correction). Compared with the registered archive organ. Reads: rule-only gated and arbitrated (familiarity
now from the online prototypes)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v091 as GQ  # noqa: E402
import learners_v08 as LV  # noqa: E402
import probe_d18_physical_consistency as D18  # noqa: E402
import toy_t3_ideal_organ as T3  # noqa: E402
from organism_w1 import IU, JU, P, init_state, langevin, triple_moments  # noqa: E402
L91, G = GQ.L91, GQ.G


class OnlineProto(L91.TwoSystemV091):
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if r and not self.frozen:
            u = L91.unit_obs(cue[0], mask[0]); best, bi = -1.0, -1
            for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
                if pa == a:
                    s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
                    if s > best:
                        best, bi = s, i
            ph = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            if best < L91.THETA_STAR and len(self.P_sum) < L91.N_PROTO_MAX:
                self.P_sum.append(u.copy()); self.P_act.append(a); self.P_mem.append([u]); self.P_ph.append(ph.copy())
            elif bi >= 0:
                self.P_sum[bi] = self.P_sum[bi] + u; self.P_mem[bi].append(u); self.P_ph[bi] = self.P_ph[bi] + ph
        return a, r

    def _absorb(self):                                   # prototypes are online now: only refresh the read state
        P_ = [p / max(np.linalg.norm(p), 1e-12) for p in self.P_sum]
        self.P_unit = np.stack(P_) if P_ else None
        self.theta_fam = np.inf
        if len(P_) >= 2:
            selfm = np.median([abs(np.vdot(P_[b], u)) for b in range(len(P_)) for u in self.P_mem[b][-64:]])
            X = [abs(np.vdot(P_[a], P_[b])) for a in range(len(P_)) for b in range(a + 1, len(P_)) if self.P_act[a] != self.P_act[b]]
            if X:
                self.theta_fam = 0.5 * (selfm + max(X))


def proto_blocks(lr, codes, org=None, body=False, seed=0, K=1):
    blocks = []
    for k, (ph, a, mem) in enumerate(zip(lr.P_ph, lr.P_act, lr.P_mem)):
        seen = np.abs(ph) > 1e-12
        z = np.where(seen, ph / np.maximum(np.abs(ph), 1e-12), 0.0)
        if not body:
            x = np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]
        else:
            e = {"cue": np.angle(z), "mask": seen, "action": a}
            x = np.mean(D18.body_drives([e] * K, codes, org, lr, seed * 100 + k), axis=0)
        blocks.append((x, len(mem)))
    return blocks


def organ(blocks, mode):
    X = np.stack([x for x, _ in blocks]); n = np.array([m for _, m in blocks], float)[:, None, None]
    obs = np.abs(X) > 1e-9 * np.abs(X).max()
    U = np.where(obs, X / np.maximum(np.abs(X), 1e-300), 0)
    W = (n * obs).sum(0); Z = (n * U).sum(0)
    C = np.abs(Z) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(0), 1e-300)
    rho = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
    if mode == "hard":
        T = np.where(C > rho, (X / np.maximum(np.abs(X).reshape(len(X), -1).max(1), 1e-300)[:, None, None]).mean(0), 0)
    else:
        T = np.maximum(0.0, C - rho) * np.exp(1j * np.angle(Z))
    mx = np.abs(T).max()
    return (L91.S_T * T / mx if mx > 0 else T), C


def job(args):
    suite, seed = args
    t0 = time.time()
    world = G.make_factor_world(seed, suite); tag = 50 if suite == "G1" else 60
    org, lr0 = GQ.build(GQ.CAND, "native", seed, tag)
    lr = OnlineProto.__new__(OnlineProto); lr.__dict__.update(lr0.__dict__); lr.P_ph = []
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag]), False)
    codes = world.action_codes
    Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
    pl = proto_blocks(lr, codes)
    V = {"registered_archive": (lr.T_rule, None)}
    sets = [("P_LIT", pl)] + [(f"P_BODY_K{K}", proto_blocks(lr, codes, org, True, seed + 7 * K, K)) for K in (1, 4, 16)]
    for name, bl in sets:
        for mode in ("hard", "soft"):
            V[f"{name}_{mode}"] = organ(bl, mode)
    out = {"suite": suite, "seed": seed, "protos": len(lr.P_sum), "members": [len(m) for m in lr.P_mem], "archive": len(lr.archive)}
    for k, (T, C) in V.items():
        nz = np.abs(T) > 0
        ro, arb = D18.reads(lr, org, world, T)
        out[k] = {"rule_only": round(ro, 3), "arbitrated": round(arb, 3), "ideal_cov": int((nz & sup).sum()), "spurious": int((nz & ~sup).sum())}
        if C is not None:
            out[k]["C_rule_median"] = round(float(np.median(C[sup])), 3)
    out["secs"] = round(time.time() - t0, 1)
    return out


if __name__ == "__main__":
    seeds = [int(a) for a in sys.argv[1:]] or list(range(101, 109))
    jobs = [(s, seed) for s in ("G2", "G1") for seed in seeds]
    rows = []
    path = os.path.join(HERE, "artifacts", "dev", "probe_d19_prototype_replay.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
            json.dump(rows, open(path, "w"), indent=1)
