#!/usr/bin/env python3
"""Derivation step 3 (dev): is the soft-phase consolidation block a FINITE-NUDGE EP BIAS? Canon FiniteTempEP: the
two-phase contrast is the EXACT gradient of the free-ensemble expected nudge loss for ANY energy (soft clamps included)
in the infinitesimal-nudge, equilibrium limit; EP_BOUNDS: finite nudge beta adds bias ~ beta^2, set by the SOFTEST
nudged Hessian mode. In the amp16 body every replay sleep LOWERS slow accuracy (diag_amp16_sleep.log).
Here, per body (x1, x16, amp16, phase16), at a FIXED organ T (the T a x1 organism learns on G2 in 48 per cue, seed 101,
so every body is probed at the same couplings) and the same replay batch (archived train presentations with their
rewarded actions, as _sleep_v08 replays them, hidden layer quenched):
  g_EP(nu)  = the sleep's EP estimate (triple_moments(s_to) - triple_moments(s_aw)) / (2 nu), for nu in {1.0, 0.1}
  true dir. derivatives of the free-ensemble nudge loss  Lfree(T) = < -Re sum_L conj(w_L) e^{i target} / 16 >
            along K random Hermitian-free complex directions D, by central differences with common random numbers
  alignment = Pearson corr over directions between <g_EP, D> (with the sign convention of the T update) and -dLfree/dD
If alignment at nu = 1 is poor in amp16 but restored at nu = 0.1, the block is finite-nudge bias (EP_BOUNDS regime) and
the required phase stiffness is derivable from the nudged Hessian spectrum."""
import dataclasses, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d6_churn as D6  # noqa: E402
import body_modes as BM  # noqa: E402
import organism_w1 as ow  # noqa: E402
from learners_v08 import triple_moments, _STEPS  # noqa: E402
BM.install()
P_ = D6.P
K_DIRS, EPS, REPS = 24, 0.01, 8


def body(org, name):
    if name == "x16":
        org.phys = dataclasses.replace(org.phys, clamp_strength=96.0)
    elif name in ("amp16", "phase16"):
        org.body_mode, org.body_mult = ("amp" if name == "amp16" else "phase"), 16
    return org


def free_loss(org, T, cue_b, mask_b, tgt, q, seed):
    rng = np.random.default_rng(seed)
    saved = org.T; org.T = T
    w, s = BM.langevin(ow.init_state(rng, cue_b.shape[0], org.N), org, rng, _STEPS, cue_b, mask_b, mu_extra=q,
                       burn_in=org.phys.ep_burn_in, samples=org.phys.ep_samples, stride=org.phys.ep_stride)
    org.T = saved
    zL = s[:, :, ow.L]
    return float(np.mean(-np.real(np.sum(np.conj(zL) * np.exp(1j * tgt)[None], axis=2)) / 16.0))


def ep_estimate(org, cue_b, mask_b, tgt, q, nu, seed):
    rng = np.random.default_rng(seed)
    free, _ = BM.langevin(ow.init_state(rng, cue_b.shape[0], org.N), org, rng, _STEPS, cue_b, mask_b, mu_extra=q)
    ph = org.phys
    _, s_to = BM.langevin(free, org, np.random.default_rng(seed + 1), _STEPS, cue_b, mask_b, tgt, +nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
    _, s_aw = BM.langevin(free, org, np.random.default_rng(seed + 1), _STEPS, cue_b, mask_b, tgt, -nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride, mu_extra=q)
    return (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * nu)


if __name__ == "__main__":
    # the fixed operating point: a x1 organism's learned T and archive on G2
    org0, lr0 = D6.make_build("none")("d6-none", "native", 101, 60)
    world = P_.G.make_factor_world(101, "G2")
    P_.G2.train(lr0, org0, world, world.cues("train"), 48, np.random.default_rng([101, 7, 60]), np.random.default_rng([101, 8, 60]), False)
    T0 = org0.T.copy()
    arch = lr0.archive[:12]
    codes = world.action_codes
    cue = np.repeat(np.stack([e["cue"] for e in arch]), REPS, axis=0)
    mask = np.repeat(np.stack([e["mask"] for e in arch]), REPS, axis=0)
    tgt = np.repeat(np.stack([codes[e["action"]] for e in arch]), REPS, axis=0)
    drng = np.random.default_rng(99)
    dirs = [(drng.standard_normal(T0.shape) + 1j * drng.standard_normal(T0.shape)) for _ in range(K_DIRS)]
    dirs = [d / np.linalg.norm(d) for d in dirs]
    out = {}
    for name in ("x1", "x16", "amp16", "phase16"):
        org, lr = D6.make_build("none")("d6-none", "native", 101, 60)
        org = body(org, name); org.T = T0.copy()
        q = np.zeros(org.N); q[org.body.hidden] -= lr.quench
        true = []
        for k, D in enumerate(dirs):
            lp = free_loss(org, T0 + EPS * D, cue, mask, tgt, q, 5000 + k)
            lm = free_loss(org, T0 - EPS * D, cue, mask, tgt, q, 5000 + k)
            true.append(-(lp - lm) / (2 * EPS))           # descent direction projection
        res = {"true_dirderiv_rms": float(np.sqrt(np.mean(np.square(true))))}
        for nu in (1.0, 0.1):
            g = np.mean([ep_estimate(org, cue, mask, tgt, q, nu, 7000 + r) for r in range(3)], axis=0)
            # the sleep update is T += eta_T * dT with dT = g; d(-H)/d conj(T) = X/2 (organism_w1 docstring) -> project
            proj = [float(np.real(np.vdot(D, g))) for D in dirs]
            res[f"align_nu{nu:g}"] = float(np.corrcoef(proj, true)[0, 1])
        out[name] = res
        print(name, json.dumps({k: round(v, 3) for k, v in res.items()}), flush=True)
    json.dump(out, open(os.path.join(HERE, "artifacts", "dev", "derive_ep_alignment.json"), "w"), indent=1)
