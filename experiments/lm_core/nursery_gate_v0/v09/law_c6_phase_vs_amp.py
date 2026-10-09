#!/usr/bin/env python3
"""C6 (dev): separate PHASE STIFFNESS (back-action protection, the reciprocity theorem) from SENSORY AMPLITUDE (organ
signal strength) as the cause of the stiff-clamp gain (v0.9 Review P2-5). Implanted least-squares organ (C2/C4
protocol, cap 0.5), organ-only accuracy at 12 and 24 cues, in four bodies:
  x1      W1's clamp
  full16  clamp x16 (both effects)
  phase16 W1's clamp + tangential-only force: phase stiffness x16, amplitude at W1's level
  amp16   W1's clamp + radial-only force: amplitude as x16, phase stiffness at W1's level
plus the mean observed-site amplitude |w_P| and the mean observed-site phase deviation from the cue at the end of an
organ-only settle (to confirm each manipulation does what it claims).
Prediction if BACK-ACTION is the mechanism: phase16 ~ full16 >> amp16 ~ x1. If SIGNAL AMPLITUDE: amp16 ~ full16 >>
phase16 ~ x1."""
import dataclasses, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import law_c1_organ_capacity as C1  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
import probe_d9_organ as D9  # noqa: E402
import body_modes as BM  # noqa: E402
from organism_w1 import project_T, init_state, P  # noqa: E402
BM.install()
BODIES = {"x1": (None, 1), "full16": ("full", 16), "phase16": ("phase", 16), "amp16": ("amp", 16)}


def make(seed, M, body, T):
    org, lr = D6.make_build("none")("d6-none", "native", seed, M)
    kind, m = BODIES[body]
    if kind == "full":
        org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * m)
    elif kind is not None:
        org.body_mode, org.body_mult = kind, m
    org.T = project_T(T * (0.5 / np.abs(T).max()), 0.5, org.t_scope)
    return org, lr


def sensory_state(org, lr, world, seed):
    rng = np.random.default_rng([seed, 993])
    cues, masks = [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, 8); cues.append(n); masks.append(m)
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    q = np.zeros(org.N); q[org.body.hidden] -= lr.quench
    w, _ = BM.langevin(init_state(rng, cue.shape[0], org.N), org, rng, org.phys.query_steps, cue, mask, mu_extra=q)
    wp = w[:, P]
    amp = float(np.abs(wp)[mask].mean())
    dev = float(np.abs(np.angle(wp * np.exp(-1j * cue)))[mask].mean())
    return amp, dev


if __name__ == "__main__":
    rng = np.random.default_rng(20261013)
    res = {}
    for M in (12, 24):
        for seed in (101, 102, 103, 104):
            world = D6.P.G.make_bandit_world(seed, n_a=M); cues = world.cues("A"); codes = world.action_codes
            Xtr, ytr = C1.feats(world, cues, rng, C1.TRAIN_PER_CUE)
            T = np.linalg.solve(Xtr.conj().T @ Xtr + np.eye(120), Xtr.conj().T @ np.exp(1j * codes[ytr])).T
            for body in BODIES:
                org, lr = make(seed, M, body, T)
                acc = D9.organ_only(lr, org, world, seed)
                amp, dev = sensory_state(org, lr, world, seed)
                res.setdefault((M, body), []).append((acc, amp, dev))
            print("M", M, "seed", seed, "done", flush=True)
    out = {}
    for (M, body), v in res.items():
        a = np.array(v)
        out[f"{M}/{body}"] = {"acc": round(float(a[:, 0].mean()), 3), "amp_P": round(float(a[:, 1].mean()), 3),
                              "phase_dev_rad": round(float(a[:, 2].mean()), 3), "acc_per_seed": [round(x, 3) for x in a[:, 0]]}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "artifacts", "dev", "law_c6_phase_vs_amp.json"), "w"), indent=1)
