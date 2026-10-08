#!/usr/bin/env python3
"""Meter dev series M (dev seeds 101-103; NOT registered). Question: is there a coupling-level capital signal that is
not a world-rule-supervised readout of EP? (SSC Decisions 2d860ac3 / 00c74a0c narrowings P2-1, P2-3.)

v0.3 organism, set A, registered config (eta 0.05, 96 episodes per cue, init 0.1), all 6 bodies. Arms:
  native     EP on the true rule                         wrongmap  EP on rule'(c) = rule(c)+1 mod 4 (consistent, wrong)
  shuffled   EP on a fresh random consequence per episode (NO consistent mapping: the non-relabeling null)
  frozen     no learning
  hebbX      clamped Hebbian (ssc_controls.HebbClamp) at eta_h = X (registered control used 0.01 and barely learned)
  rhX        three-factor reward-modulated Hebbian (RewardHebb below; non-EP, free settle only), eta_rh = X
  wpnullX    the same update with the sign of the reward difference randomized (random-walk null for wpX)
  wpX        reward-only antithetic weight perturbation (energy-free, no clamp, no contrast): xi ~ N(0,1) on the
             coupling mask (Hermitian/real as the body), respond to the episode presentation under C +/- sigma*xi,
             reward = cosine of the decoded output phasor to the consequence code, C += eta_wp (r+ - r-)/(2 sigma) xi
Checkpoints: pre and after every BLOCK (16 episodes per cue). At each checkpoint:
  acc_true, acc_wrong; I_beh = mutual information (bits) between cue and the organism's answer on the held-out
  evaluation (label-free BEHAVIOURAL learning); the full energy table E[c, o, rep] (ssc.py protocol: clean cue, nudge
  16x clamp, common random numbers [seed, 61]) and from it
    SSC_true  ssc.py's statistic (label-supervised)
    SSC_int   LABEL-FREE interaction capital: double-centre the rep-mean table over cues and outcomes (removes any
              cue-only and outcome-only energy terms), then split-half cross-validation over reps: each cue's
              preferred outcome = argmin of the double-centred table on one half; gap (mean of the other three minus
              the preferred) measured on the other half; averaged over both halves and SPLITS random splits.
              Zero in expectation for couplings with no cue x outcome interaction; invariant to any consistent
              relabelling of outcomes."""
import os, sys, json, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import dataclasses
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
SSC = os.path.dirname(HERE)
V03 = os.path.join(SSC, "..", "nursery_gate_v0", "v03")
sys.path[:0] = [V03, SSC]
import numpy as np  # noqa: E402
import gate as g3  # noqa: E402
import organism as om  # noqa: E402
from learners import EPShared  # noqa: E402
import ssc as S  # noqa: E402
import ssc_controls as SC  # noqa: E402

SPLITS = 16
OUT = os.path.join(HERE, "m_series.json")


class HebbX(SC.HebbClamp):
    def __init__(self, eta_h, **k):
        super().__init__(**k)
        self.eta_h = eta_h

    def episode(self, org, cue_idx, cue, mask, consequence, world):
        old, SC.ETA_H = SC.ETA_H, self.eta_h
        try:
            super().episode(org, cue_idx, cue, mask, consequence, world)
        finally:
            SC.ETA_H = old


class WeightPerturb(EPShared):
    def __init__(self, eta_wp, sigma, null=False, **k):
        super().__init__(**k)
        self.eta_wp, self.sigma, self.null = eta_wp, sigma, null

    def _reward(self, org, C, cue_b, mask_b, consequence, seed):
        th = om.wrap(np.random.default_rng(seed).standard_normal((cue_b.shape[0], org.N)))
        fin, _ = om.langevin(th, C, np.random.default_rng(seed + 1), org.phys.query_steps, org.phys, cue_b, mask_b)
        return float(np.mean(np.cos(fin[:, om.L] - consequence[None, :])))

    def episode(self, org, cue_idx, cue, mask, consequence, world):
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        xi = org.rng.standard_normal(org.C.shape)
        if org.body.hermitian:
            xi = (xi + 1j * org.rng.standard_normal(org.C.shape)) / np.sqrt(2)
            xi = (xi + xi.conj().T) / 2
        else:
            xi = (xi + xi.T) / 2
        xi = np.where(org.mask, xi, 0)
        seed = int(org.rng.integers(2**62))                       # common random numbers for the antithetic pair
        rp = self._reward(org, org.C + self.sigma * xi, cue_b, mask_b, consequence, seed)
        rm = self._reward(org, org.C - self.sigma * xi, cue_b, mask_b, consequence, seed)
        g = (rp - rm) / (2 * self.sigma)
        if self.null:                                             # random-walk null: same |g|, sign unrelated to reward
            g = abs(g) * (1.0 if org.rng.random() < 0.5 else -1.0)
        org.C = om.project(org.C + self.eta_wp * g * xi - self.eta_wp * self.decay * org.C, org.mask,
                           org.body.hermitian, org.phys.entry_cap)


class RewardHebb(EPShared):
    """Three-factor (reward-modulated Hebbian) learner, NOT EP: one FREE settle of the presentation (no outcome clamp,
    no nudge, no energy contrast), B parallel samples; reward r_b = the decoder's own score for the consequence code
    minus its mean score for the other codes (global-phase invariant, as the mouth); baseline = mean r over the B
    samples of the same presentation (no cue identity); C += eta_rh * sum_b (r_b - rbar) <z z^H>_b / B."""
    def __init__(self, eta_rh, reps=8, **k):
        super().__init__(reps=reps, **k)
        self.eta_rh = eta_rh

    def episode(self, org, cue_idx, cue, mask, consequence, world):
        B, phys = self.reps, org.phys
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        th0 = om.wrap(org.rng.standard_normal((B, org.N)))
        fin, smp = om.langevin(th0, org.C, org.rng, phys.query_steps, phys, cue_b, mask_b,
                               burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride)
        codes = world.outcome_codes
        sc = np.abs(np.mean(np.exp(1j * (fin[:, None, om.L] - codes[None, :, :])), axis=2))
        k = int(np.argmin(np.abs(np.angle(np.exp(1j * (codes - consequence[None, :])))).sum(axis=1)))
        r = sc[:, k] - np.delete(sc, k, axis=1).mean(axis=1)
        G = sum((r[b] - r.mean()) * om.pair_moments(smp[:, b, :]) for b in range(B)) / B
        if not org.body.hermitian:
            G = np.real(G)
        org.C = om.project(org.C + self.eta_rh * G - self.eta_rh * self.decay * org.C, org.mask,
                           org.body.hermitian, phys.entry_cap)


def energy_table(org, world, seed):
    rng = np.random.default_rng([seed, 61])
    cues, n_out, who, cue, tgt = S._batch(world)
    th0 = rng.uniform(-np.pi, np.pi, (len(who), org.N))
    th, _ = om.langevin(th0, org.C, rng, org.phys.query_steps, org.phys, cue=cue,
                        cue_mask=np.ones_like(cue, dtype=bool), target=tgt,
                        nudge=S.NUDGE_PER_CLAMP * org.phys.clamp_strength)
    E = np.asarray(om.energy(th, org.C), dtype=float).reshape(len(cues), n_out, S.REPS)
    return cues, E


def ssc_true(E, cues, rule):
    m = E.mean(axis=2)
    return float(np.mean([np.delete(m[i], rule[c]).mean() - m[i, rule[c]] for i, c in enumerate(cues)]))


def _dc(m):
    return m - m.mean(axis=0, keepdims=True) - m.mean(axis=1, keepdims=True) + m.mean()


def ssc_int(E, seed):
    rng = np.random.default_rng([seed, 63])
    R, vals = E.shape[2], []
    for _ in range(SPLITS):
        p = rng.permutation(R)
        for a, b in ((p[:R // 2], p[R // 2:]), (p[R // 2:], p[:R // 2])):
            ma, mb = _dc(E[:, :, a].mean(axis=2)), _dc(E[:, :, b].mean(axis=2))
            pref = ma.argmin(axis=1)
            vals.append(np.mean([np.delete(mb[i], pref[i]).mean() - mb[i, pref[i]] for i in range(len(pref))]))
    return float(np.mean(vals))


def mi_bits(cues_rep, answers, n_out=4):
    J = np.zeros((max(cues_rep) + 1, n_out))
    for c, a in zip(cues_rep, answers):
        J[c, a] += 1
    J = J[J.sum(axis=1) > 0]
    P = J / J.sum()
    pc, pa = P.sum(axis=1, keepdims=True), P.sum(axis=0, keepdims=True)
    nz = P > 0
    return float((P[nz] * np.log2(P[nz] / (pc @ pa)[nz])).sum())


def checkpoint(org, world, wrong, seed):
    acc, ans = g3.evaluate(org, world, "A")
    cues_rep = [c for c in world.cues("A") for _ in range(g3.EVAL_REPS)]
    cues, E = energy_table(org, world, seed)
    return {"acc_true": acc, "acc_wrong": g3.evaluate(org, wrong, "A")[0], "I_beh": mi_bits(cues_rep, ans),
            "SSC_true": ssc_true(E, cues, world.rule), "SSC_int": ssc_int(E, seed),
            "mass": float(np.abs(org.C)[org.mask].sum() / 2)}


def make(arm, cfg):
    if arm.startswith("hebb"):
        return HebbX(float(arm[4:]), eta=cfg["eta"])
    if arm.startswith("rh"):
        return RewardHebb(float(arm[2:]), eta=cfg["eta"])
    if arm.startswith("wpnull"):
        eta_wp, sigma = (float(x) for x in arm[6:].split("_"))
        return WeightPerturb(eta_wp, sigma, null=True, eta=cfg["eta"])
    if arm.startswith("wp"):
        eta_wp, sigma = (float(x) for x in arm[2:].split("_"))
        return WeightPerturb(eta_wp, sigma, eta=cfg["eta"])
    return EPShared(eta=cfg["eta"], shuffle=(arm == "shuffled"), frozen=(arm == "frozen"))


def job(args):
    body_name, arm, seed = args
    cfg = json.load(open(os.path.join(V03, "artifacts", "v03_registered", "result.json")))["config"]
    world = g3.make_world(seed)
    wrong = dataclasses.replace(world, rule={c: (r + 1) % 4 for c, r in world.rule.items()})
    train_world = wrong if arm == "wrongmap" else world
    learner = make(arm, cfg)
    org = om.Organism.grow(g3.make_body(body_name, cfg["init_scale"]), structure_seed=[seed, 101], rng_seed=[seed, 202, 0])
    rng = np.random.default_rng([seed, 7])
    t0 = time.time()
    curve = [checkpoint(org, world, wrong, seed)]
    for _ in range(cfg["episodes_per_cue"] // g3.BLOCK):
        g3.train_block(learner, org, train_world, "A", rng, g3.BLOCK)
        curve.append(checkpoint(org, world, wrong, seed))
    return {"body": body_name, "arm": arm, "seed": seed, "secs": round(time.time() - t0, 1), "curve": curve}


if __name__ == "__main__":
    arms = os.environ.get("ARMS", "native wrongmap shuffled frozen hebb0.001 hebb0.003 hebb0.01 wp0.5_0.05 wp2_0.05 wpnull2_0.05").split()
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103").split()]
    bodies = os.environ.get("BODIES", " ".join(g3.BODIES)).split()
    jobs = [(b, a, s) for s in seeds for a in arms for b in bodies]
    out = os.environ.get("OUT", OUT)
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "2"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            a, z = r["curve"][0], r["curve"][-1]
            print(f"{r['body']:13s} {r['arm']:11s} s{r['seed']} {r['secs']:6.0f}s | acc {a['acc_true']:.2f}->{z['acc_true']:.2f}"
                  f" wrong {a['acc_wrong']:.2f}->{z['acc_wrong']:.2f} | I_beh {a['I_beh']:.2f}->{z['I_beh']:.2f} | SSC_true"
                  f" {a['SSC_true']:+.2f}->{z['SSC_true']:+.2f} | SSC_int {a['SSC_int']:+.2f}->{z['SSC_int']:+.2f}", flush=True)
            json.dump(rows, open(out, "w"), indent=1)
