#!/usr/bin/env python3
"""D15b (dev 101-104, G2, full budget): D15's consistency sleep emptied the organ (T nonzero 0-3%, all-zero in 3/16
runs). Two corrections, each instrumented (mask size and bucket count per sleep, sleep acceptance):
  cs_clu  the mask is computed over the organism's OWN sleep-time clusters of its archive (v0.8 _clusters, split by
          rewarded action -- every archived entry was rewarded, so different actions mean different stimuli) at the
          DERIVED theta* = (sqrt(pi/4d) + f R0(kappa)^2)/2 = 0.36 (DERIVATION_MAP D2), instead of by register (which
          mixes stimuli on misroutes); EP replay unchanged, T masked each step.
  heb     same cluster buckets; the sleep WRITES the organ directly: T = s_T * mask * mean_b(A_b / max|A_b|) (the
          twin's consolidation; s_T = 0.1, the magnitude trained organs reach, T3), accepted by the same cold commit.
Reads: v0.9 organ (harness value), gated, gated + unobserved sensory units silenced."""
import dataclasses, json, os, sys, time, types
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import probe_d15_consistency_sleep as D15  # noqa: E402
import learners_v08 as LV  # noqa: E402
from organism_w1 import IU, JU, init_state, langevin, project_T, triple_moments  # noqa: E402
GV, G = D15.GV, D15.G
THETA = 0.36
S_T = 0.1


def cluster_buckets(archive):
    out = []
    for a in sorted({e["action"] for e in archive}):
        grp = [e for e in archive if e["action"] == a]
        out += [[grp[i] for i in g] for g in LV._clusters(grp, THETA)]
    return out


def mask_and_mean(buckets, codes):
    if len(buckets) < 2:
        return np.zeros((16, len(IU)), bool), np.zeros((16, len(IU)), complex)
    A, n = [], []
    for g in buckets:
        Z = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in g])
        Y = np.stack([np.exp(1j * codes[e["action"]]) for e in g])
        A.append(Y.T @ np.conj(Z[:, IU] * Z[:, JU])); n.append(len(g))
    A = np.stack(A); n = np.array(n, float)[:, None, None]
    obs = np.abs(A) > 1e-12
    U = np.where(obs, A / np.maximum(np.abs(A), 1e-300), 0)
    W = (n * obs).sum(axis=0)
    C = np.abs((n * U).sum(axis=0)) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(axis=0), 1e-300)
    M = C > np.where(Neff >= 2, D15.rho_star(np.maximum(Neff, 2)), 2.0)
    mean = (A / np.maximum(np.abs(A).reshape(len(A), -1).max(axis=1), 1e-300)[:, None, None]).mean(axis=0)
    return M, mean


def sleep_variant(self, org, world):
    if self.frozen or self.replay == "none" or org.T is None or not self.archive:
        return
    codes = world.action_codes
    before = self.slow_accuracy(org, codes)
    T0 = org.T.copy()
    buckets = cluster_buckets(self.archive)
    MASK, mean = mask_and_mean(buckets, codes)
    if self.variant == "heb":
        Tm = np.where(MASK, mean, 0)
        mx = np.abs(Tm).max()
        org.T = project_T(S_T * Tm / mx if mx > 0 else Tm, org.t_cap, org.t_scope)
    else:
        srng = np.random.default_rng(int(org.rng.integers(2**63)))
        q = np.zeros(org.N); q[org.body.hidden] -= self.quench
        phys, B = org.phys, self.reps
        for _ in range(self.s_replay):
            bucket = buckets[int(srng.integers(len(buckets)))]
            e = bucket[int(srng.integers(len(bucket)))]
            cue_b, mask_b = np.repeat(e["cue"][None, :], B, axis=0), np.repeat(e["mask"][None, :], B, axis=0)
            tgt = np.repeat(codes[e["action"]][None, :], B, axis=0)
            free, _ = langevin(init_state(srng, B, org.N), org, srng, LV._STEPS, cue_b, mask_b, mu_extra=q)
            seed = int(srng.integers(2**63))
            _, s_to = langevin(free, org, np.random.default_rng(seed), LV._STEPS, cue_b, mask_b, tgt, +self.nu,
                               phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=q)
            _, s_aw = langevin(free, org, np.random.default_rng(seed), LV._STEPS, cue_b, mask_b, tgt, -self.nu,
                               phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=q)
            dT = (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * self.nu)
            org.T = project_T((org.T + self.eta_T * dT) * MASK, org.t_cap, org.t_scope)
    after = self.slow_accuracy(org, codes)
    accepted = after >= before - getattr(self, "commit_tol", 0.0)
    if not accepted:
        org.T = T0
    self.sleep_log.append((bool(accepted), before, after, len(self.archive)))
    self.diag.append({"buckets": len(buckets), "mask": int(MASK.sum()), "accepted": bool(accepted),
                      "before": round(before, 3), "after": round(after, 3), "arch": len(self.archive),
                      "regs_in_arch": len({e["reg"] for e in self.archive})})


_LR = {}


def job(args):
    seed, body, variant = args
    G.evaluate = D15.evaluate

    def build(arm, role, s, tag):
        org, lr = D15._BUILD(arm, role, s, tag)
        if body == "x1":
            org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength / GV.CLAMP_MULT)
        lr.variant, lr.diag = variant, []
        lr.sleep = types.MethodType(sleep_variant, lr)
        _LR["lr"] = lr
        return org, lr
    G.build = build
    del D15._SIDE[:]
    t0 = time.time()
    out = G.suite_factor(GV.CAND, "native", seed, G.CFG["per_cue"], "G2")
    return {"seed": seed, "body": body, "variant": variant, "secs": round(time.time() - t0, 1), "out": out,
            "side": list(D15._SIDE), "diag": _LR["lr"].diag}


if __name__ == "__main__":
    jobs = [(seed, b, v) for v in ("heb", "cs_clu") for b in ("x16", "x1") for seed in (101, 102, 103, 104)]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d15b_consistency_buckets.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            te = [e for e in r["side"] if e["which"] == "test"][-1]
            d = r["diag"]
            print(json.dumps({k: r[k] for k in ("seed", "body", "variant", "secs")} |
                             {"test_organ": round(te["organ"], 3), "test_gated": round(te["gated"], 3),
                              "test_gs": round(te["gated_silenced"], 3), "T_nz": round(te["T_frac_nonzero"], 3),
                              "sleeps": len(d), "accepted": sum(x["accepted"] for x in d),
                              "last": d[-1] if d else None}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
