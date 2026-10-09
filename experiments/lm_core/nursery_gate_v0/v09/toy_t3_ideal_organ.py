#!/usr/bin/env python3
"""T3-ideal (theory first): the body's own G2 CEILING with the EXACT phase-addition organ.
For W1's factor world (G2: action = (f1 + f2) mod 4) the ideal triad needs no learning and no fitted parameter: output
site i (quarter q_i, action code gamma_i + a q_i pi/2) reads the 4 cross-half sensory pairs (j in half 1, k in half 2,
PAIR[j] = PAIR[k] = q_i) with T[i, jk] = s e^{i(gamma_i - alpha_j - alpha_k)}, so its drive is
    4 s a^2 e^{i code_i((f1 + f2) mod 4)}        (alpha = cue code base, gamma = action code base, from world1).
Implant it at strength s (trained organs reach |T| ~ 0.1, far below W1's cap 0.5: no clip regime) into a FRESH body and
read G2 held-out + train accuracy organ-only (registers quenched) on noisy masked presentations, for the six bodies
x1, x4, x16, x32 (amp_max raised to 30), phase16, amp16, s in {0.025, 0.05, 0.1, 0.2}, dev seeds 101-103.
Reading: a body-INDEPENDENT high ceiling => bodies differ in LEARNING the organ; a body-DEPENDENT ceiling => the body
limits the READOUT itself. Compare with trained G2 (derive_capture_collapse: x1 .26, x4 .28, x16 .63, x32 .43, phase16
.375, amp16 .13)."""
import dataclasses, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d6_churn as D6  # noqa: E402
import body_modes as BM  # noqa: E402
import probe_d10_clamp as D10  # noqa: E402
from organism_w1 import IU, JU  # noqa: E402
from world1 import QUARTER, PAIR  # noqa: E402
BM.install()
P_ = D6.P
BODIES = {"x1": ("full", 1), "x4": ("full", 4), "x16": ("full", 16), "x32": ("full", 32), "phase16": ("phase", 16), "amp16": ("amp", 16)}
SCALES = (0.025, 0.05, 0.1, 0.2)


def ideal_T(world, s):
    alpha = world.cue_codes[0]            # combination f1 = f2 = 0: the cue code base
    gamma = world.action_codes[0]         # action 0: the action code base
    T = np.zeros((16, len(IU)), complex)
    for p, (j, k) in enumerate(zip(IU, JU)):
        if j < 8 <= k and PAIR[j] == PAIR[k]:
            for i in range(16):
                if QUARTER[i] == PAIR[j]:
                    T[i, p] = s * np.exp(1j * (gamma[i] - alpha[j] - alpha[k]))
    return T


def make(seed, body, s, world):
    org, lr = D6.make_build("none")("d6-none", "native", seed, 60)
    kind, m = BODIES[body]
    if kind == "full":
        org.phys = dataclasses.replace(org.phys, clamp_strength=6.0 * m, amp_max=30.0)
    else:
        org.body_mode, org.body_mult = kind, m
        org.phys = dataclasses.replace(org.phys, amp_max=30.0)
    org.t_cap = 10.0
    org.T = ideal_T(world, s)
    return org, lr


if __name__ == "__main__":
    # sanity: the ideal drive decodes the rule exactly on CLEAN cues
    w = P_.G.make_factor_world(101, "G2")
    T = ideal_T(w, 1.0)
    ok = 0
    for c in range(16):
        z = np.exp(1j * w.cue_codes[c]); drive = (z[IU] * z[JU]) @ T.T
        sc = np.abs(np.mean(np.exp(1j * (np.angle(drive)[None, :] - w.action_codes)), axis=1))
        ok += int(np.argmax(sc) == w.rule[c])
    print(f"sanity: ideal drive decodes the G2 rule on clean cues for {ok}/16 combinations", flush=True)
    res = {}
    for seed in (101, 102, 103):
        world = P_.G.make_factor_world(seed, "G2")
        for body in BODIES:
            for s in SCALES:
                org, lr = make(seed, body, s, world)
                te = D10.organ_eval(lr, org, world, "test", 1)
                tr = D10.organ_eval(lr, org, world, "train", 0)
                res.setdefault((body, s), []).append((te, tr))
        print("seed", seed, "done", flush=True)
    print(f"\n{'body':8s} " + " ".join(f"{'s=' + str(s):>15s}" for s in SCALES) + "   (held-out / train, mean over 3 seeds)")
    out = {}
    for body in BODIES:
        cells = []
        for s in SCALES:
            a = np.array(res[(body, s)]); out[f"{body}/{s}"] = {"test": float(a[:, 0].mean()), "train": float(a[:, 1].mean())}
            cells.append(f"{a[:, 0].mean():.3f}/{a[:, 1].mean():.3f}")
        print(f"{body:8s} " + " ".join(f"{c:>15s}" for c in cells))
    json.dump(out, open(os.path.join(HERE, "artifacts", "dev", "toy_t3_ideal_organ.json"), "w"), indent=1)
