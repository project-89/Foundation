"""d182: mixed nudge alpha scan. (1) single-cue growth: 4 registers of lean_bandit_107 s3, cleared, 6 writes each;
(2) shared register: capacity-103 lockstep register 4, cues 12/2 in order 12,2,12,2,12,12. Run from v09, PYTHONPATH=../v15."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import functools, pickle, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
V09 = os.getcwd()
sys.path[:0] = [V09, os.path.join(os.path.dirname(V09), "v15")]
import learner_v015  # noqa: E402,F401
from learner_v015 import STEPS, init_state, organ_off, settle_gated, pair_moments, project, decode, L  # noqa: E402
import organism_w1 as ow  # noqa: E402
import relnudge as RN  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
SP = os.path.join(V09, "artifacts", "v015_states", "lockstep")  # lockstep states (local, gitignored)
LX = np.arange(16, 32)


def ep_write(lr, org, free, units, cue_b, mask_b, target, mu, settle):
    phys = org.phys
    tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
    sd = int(org.rng.integers(2 ** 63))
    _, s_to = settle(free, org, np.random.default_rng(sd), STEPS, cue_b, mask_b, tgt, +lr.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu)
    _, s_aw = settle(free, org, np.random.default_rng(sd), STEPS, cue_b, mask_b, tgt, -lr.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu)
    contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * lr.nu)
    W = np.zeros((org.N, org.N), dtype=bool)
    W[np.ix_(units, np.arange(0, 32))] = True; W[np.ix_(np.arange(0, 32), units)] = True; W[np.ix_(units, units)] = True
    org.C = project(np.where(W, org.C + lr.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)


def run(org, lr, world, reg, order, settle, rng):
    codes = world.action_codes; cexp = np.exp(1j * codes)
    units = lr._regs(org)[reg]
    if settle == "regref":
        settle = functools.partial(RN.settle_gated_regref, ref_units=units)
    elif settle == "regref1":
        settle = functools.partial(RN.settle_gated_regref, ref_units=units[:1])
    C = org.C.copy(); C[np.ix_(units, LX)] = 0; C[np.ix_(LX, units)] = 0; org.C = C
    out = []
    for c in order:
        t = int(world.rule[c])
        cue, mask = world.present(c, rng, 1)
        B = lr.reps
        cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
        mu = lr.engage(org, lr._regs(org), reg)
        with organ_off(org):
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
            ep_write(lr, org, free, units, cue_b, mask_b, codes[t], mu, settle)
        v = org.C[np.ix_(LX, units)]
        out.append(float((np.linalg.norm(np.conj(cexp) @ v, axis=1) / 4)[t]))
    return out


b1 = pickle.load(open(os.path.join(V09, "artifacts/v015_states/eval_capture/lean_bandit_107/s3.pkl"), "rb"))
w1 = pickle.loads(b1["world"])
b2 = pickle.load(open(os.path.join(SP, "lockstep2_103/pre_0.pkl"), "rb")); b2 = pickle.loads(b2) if isinstance(b2, bytes) else b2
w2 = make_bandit_world(103, n_a=24)
for alpha in sys.argv[1:] and [float(x) if not x.startswith('regref') else x for x in sys.argv[1:]] or (0.0, 0.2, 0.35, 1.0):
    settle = alpha if isinstance(alpha, str) else (settle_gated if alpha == 1.0 else functools.partial(RN.settle_gated_rel, alpha=alpha))
    curves = []
    for reg in (0, 1, 2, 3):
        org = ow.Organism.from_checkpoint(b1["org"]); lr = pickle.loads(b1["lr"])
        c = int(lr.owner[reg])
        curves.append(run(org, lr, w1, reg, [c] * 6, settle, np.random.default_rng([183, reg])))
    org = ow.Organism.from_checkpoint(b2["org"]); lr = pickle.loads(b2["lr"])
    sh = run(org, lr, w2, 4, [12, 2, 12, 2, 12, 12], settle, np.random.default_rng([183, 99]))
    print(f"alpha {alpha}: single-cue mean act after 1-6 writes {np.round(np.mean(curves, axis=0), 3).tolist()} | shared 12,2,12,2,12,12: {np.round(sh, 3).tolist()}", flush=True)
