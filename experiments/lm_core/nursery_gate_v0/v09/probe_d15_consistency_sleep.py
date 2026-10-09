#!/usr/bin/env python3
"""v0.9.1 dev probe D15 (dev seeds 101-104, full budget): the organism's hand-set organ shrinkage (kappa_T = 0.04 soft
threshold relative to the row mean, every replay step) REPLACED by the DERIVED cue-balanced consistency mask
(derive_sparsity_threshold.py, twin_fair2.py "weighted"): at the start of each sleep, the archive is bucketed by the
organism's own REGISTER (as its replay already is; unassigned reg -1 entries excluded), each bucket b accumulates the
Hebbian target correlation A_b = sum_e code(a_e) (x) conj(z_j z_k) over its literal archived cues (masked sites = 0:
an unobserved pair abstains), and an organ entry is ALLOWED iff its evidence-weighted cross-bucket phase coherence
C = |sum_b n_b u_b| / sum_{b obs} n_b exceeds rho*(N_eff) = (1 + sqrt((N_eff-1)^2+1)/N_eff)/2, N_eff = (sum n_b)^2 /
sum n_b^2. EP replay updates are unchanged; each step's T is multiplied by the mask instead of soft-thresholded. No new
parameter; kappa_T removed. Bodies: x16 (v0.9 clamp) and x1 (W1 clamp). Reads recorded at every evaluation: v0.9 organ
read (the harness value), the GATED read (D14), and gated + unobserved sensory units silenced (mu -16 on masked P)."""
import dataclasses, json, os, sys, time, types
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v09 as GV  # noqa: E402
import learners_v08 as LV  # noqa: E402
from organism_w1 import IU, JU, L, P, decode, init_state, langevin, project_T, triple_moments  # noqa: E402
G = GV.G
_SIDE = []


def rho_star(n):
    return 0.5 * (1.0 + np.sqrt((n - 1) ** 2 + 1) / n)


def consistency_mask(archive, codes):
    by = {}
    for e in archive:
        if e["reg"] >= 0:
            by.setdefault(e["reg"], []).append(e)
    if len(by) < 2:
        return np.zeros((16, len(IU)), bool), 0.0
    A, n = [], []
    for g in by.values():
        Z = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in g])
        X = Z[:, IU] * Z[:, JU]
        Y = np.stack([np.exp(1j * codes[e["action"]]) for e in g])
        A.append(Y.T @ np.conj(X)); n.append(len(g))
    A = np.stack(A); n = np.array(n, float)[:, None, None]
    obs = np.abs(A) > 1e-12
    U = np.where(obs, A / np.maximum(np.abs(A), 1e-300), 0)
    W = (n * obs).sum(axis=0)
    C = np.abs((n * U).sum(axis=0)) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(axis=0), 1e-300)
    thr = np.where(Neff >= 2, rho_star(np.maximum(Neff, 2)), 2.0)
    M = C > thr
    return M, float(M.mean())


def sleep_cs(self, org, world):
    if self.frozen or self.replay == "none" or org.T is None or not self.archive:
        return
    codes = world.action_codes
    before = self.slow_accuracy(org, codes)
    T0 = org.T.copy()
    srng = np.random.default_rng(int(org.rng.integers(2**63)))
    q = np.zeros(org.N); q[org.body.hidden] -= self.quench
    phys, B = org.phys, self.reps
    MASK, frac = consistency_mask(self.archive, codes)
    by_reg = {}
    for e in self.archive:
        by_reg.setdefault(e["reg"], []).append(e)
    buckets = [by_reg[k] for k in sorted(by_reg)]
    for _ in range(self.s_replay):
        bucket = buckets[int(srng.integers(len(buckets)))]
        e = bucket[int(srng.integers(len(bucket)))]
        act = e["action"] if self.replay == "own" else int(srng.integers(4))
        cue_b, mask_b = np.repeat(e["cue"][None, :], B, axis=0), np.repeat(e["mask"][None, :], B, axis=0)
        tgt = np.repeat(codes[act][None, :], B, axis=0)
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
    self.mask_log = getattr(self, "mask_log", []) + [(round(frac, 4), len(by_reg))]


def read(learner, org, world, which, key, silence):
    rng = np.random.default_rng([G.EVAL_SEED, key]); dyn = np.random.default_rng([G.EVAL_SEED, 2, key])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * G.EVAL_REPS
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    H = np.arange(org.N)[org.body.hidden]
    q = np.zeros((cue.shape[0], org.N)); q[:, H] -= learner.quench
    if silence:
        q[:, P] -= 16.0 * (~mask)
    C0 = org.C; C = org.C.copy(); C[H, :] = 0; C[:, H] = 0; org.C = C
    try:
        w, _ = langevin(init_state(dyn, cue.shape[0], org.N), org, dyn, org.phys.query_steps, cue, mask, mu_extra=q)
    finally:
        org.C = C0
    return float(np.mean(decode(w[:, L], world.action_codes) == np.array(truth)))


_EVAL, _BUILD = G.evaluate, G.build


def evaluate(learner, org, world, which, key=0):
    base = _EVAL(learner, org, world, which, key)
    _SIDE.append({"which": which, "key": key, "organ": base[0], "gated": read(learner, org, world, which, key, False),
                  "gated_silenced": read(learner, org, world, which, key, True),
                  "T_frac_nonzero": float((np.abs(org.T) > 0).mean())})
    return base


def job(args):
    suite, seed, body, sleep = args
    G.evaluate = evaluate

    def build(arm, role, s, tag):
        org, lr = _BUILD(arm, role, s, tag)
        if body == "x1":
            org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength / GV.CLAMP_MULT)
        if sleep == "cs":
            lr.sleep = types.MethodType(sleep_cs, lr)
        return org, lr
    G.build = build
    del _SIDE[:]
    t0 = time.time()
    out = G.suite_factor(GV.CAND, "native", seed, G.CFG["per_cue"], suite)
    return {"suite": suite, "seed": seed, "body": body, "sleep": sleep, "secs": round(time.time() - t0, 1), "out": out,
            "side": list(_SIDE)}


if __name__ == "__main__":
    jobs = [(s, seed, b, "cs") for b in ("x16", "x1") for s in ("G2", "G1") for seed in (101, 102, 103, 104)]
    jobs += [(s, seed, "x1", "kappa") for s in ("G2",) for seed in (101, 102, 103, 104)]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d15_consistency_sleep.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({k: r[k] for k in ("suite", "seed", "body", "sleep", "secs")} |
                             {"side": [(e["which"], round(e["organ"], 3), round(e["gated"], 3), round(e["gated_silenced"], 3), round(e["T_frac_nonzero"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
